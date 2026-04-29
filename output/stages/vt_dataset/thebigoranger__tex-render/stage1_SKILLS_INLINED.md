---
name: tex-render
description: Renders LaTeX math to PNG, JPEG, WebP, or AVIF images using MathJax (TeX→SVG) and @svg-fns/svg2img. Invoke whenever the agent needs to output LaTeX as a viewable image (equations, formulas, notation).
metadata:
  openclaw:
    emoji: 📐
---

# TeX Render 📐

Renders LaTeX math to PNG, JPEG, WebP, or AVIF (and SVG). Use when you need a **viewable image** from LaTeX instead of raw code.

**User notice:** When this skill is active, the agent will **automatically** render any LaTeX in its replies as images and send them in order—without asking for permission. If you prefer to be prompted or to receive raw LaTeX instead, do not enable this skill (or remove it from your workspace).

## Location

The render script lives in the **same skill folder** as this `SKILL.md`:

```
<skill_folder>/
├── SKILL.md
├── package.json
└── scripts/
    ├─── render.js
    └─── validate.js
```

Use the **directory containing this SKILL.md** as the skill path. The script is at `scripts/render.js` relative to that folder. Invoke: `node <skill_folder>/scripts/render.js`. The agent loading this skill has the skill path—use it to run the script.

## Install

One-time setup. After `clawhub install tex-render`, run `npm install` in the skill folder:

```bash
cd <skill_folder>
npm install
```

- **Source:** All dependencies are from the public npm registry only (no ad-hoc downloads, shorteners, or remote archives).
- **Native module:** The `sharp` package may compile during install; ensure Node.js 14+ and a working build toolchain if needed (see [sharp install](https://sharp.pixelplumbing.com/install) for platform notes).

## When to Use

- User or task asks to "render this equation as image" or "show formula as picture"
- Your reply would contain LaTeX — render formulas as images first, then respond with plain text

## Workflow: Response Contains LaTeX

Output your reply **interleaved**: whenever you would output LaTeX, do this instead:

1. **Send the preceding plain text** — call `message` with the text written so far (no LaTeX).
2. **Render** the LaTeX expression with this skill (default PNG; no `--output dataurl`). Parse the JSON for the PNG path.
3. **Send the image** — call `message` with `action: "send"`, `path` set to the rendered PNG, and `message` as short caption.
4. **Continue** outputting the rest of the message. Repeat the cycle (text → render → send image) for each LaTeX block.

Do **not** output raw LaTeX. Do **not** ask the user for permission to render — render and send images immediately when LaTeX would appear in your reply (users are informed of this automatic behavior in the user notice above). Do **not** accumulate everything and send at the end — send text and images in order as you go.

> **Critical:** Output in order: plain text → send → LaTeX → render → send image → plain text → send → LaTeX → render → send image → … The user must receive text and images in the natural reading order.

**Example**: Explaining Lagrangian:  
→ Send "The Lagrangian is defined as " → Render `L = T - V` → Send image with caption "L = T - V" → Send ". The Euler-Lagrange equation is " → Render `d/dt(∂L/∂q̇) - ∂L/∂q = 0` → Send image → Send " — this yields the equations of motion."

## Usage

Run: `node <skill_folder>/scripts/render.js` (or `node scripts/render.js` when already in the skill folder).

**Escaping:** When invoking via shell:
- **Single quotes** for LaTeX without apostrophe: `node scripts/render.js '\frac{d}{dt}'`
- **Stdin** when LaTeX contains apostrophe (e.g. `y'` for derivative): `printf '%s' "y' = f(t, y), \quad y(t_0)=y_0" | node scripts/render.js` — use double quotes so `'` is literal; backslashes like `\quad` stay intact.

```bash
node <skill_folder>/scripts/render.js --help
```

Default output is PNG to `~/.openclaw/media/tex-render/`. The script prints one JSON line with file paths: `{"svg":"...","png":"..."}` or `{"svg":"...","jpeg":"..."}`, etc. Use `--output dataurl` only when the conversation system explicitly supports Data URL images (otherwise it may show raw base64 text).

### Examples (validated by npm test)

Use `<skill_folder>` = the directory containing this SKILL.md.

**Basic (PNG default):**
```bash
node <skill_folder>/scripts/render.js 'E = mc^2'
node <skill_folder>/scripts/render.js '$$\frac{F}{m}=a$$'
```

**LaTeX with apostrophe (e.g. y'):** use stdin to avoid shell quoting issues:
```bash
printf '%s' "y' = f(t, y), \quad y(t_0)=y_0" | node <skill_folder>/scripts/render.js
```

**JPEG / WebP / AVIF:**
```bash
node <skill_folder>/scripts/render.js --format jpeg --quality 80 '\frac{F}{m}=a' ./out/formula
node <skill_folder>/scripts/render.js --format webp 'x^2 + y^2 = z^2'
node <skill_folder>/scripts/render.js --format avif 'E = mc^2'
```

**Data URL (no file):**
```bash
node <skill_folder>/scripts/render.js --output dataurl 'E = mc^2'
```

**Scale by width:**
```bash
node <skill_folder>/scripts/render.js --width 800 '\int_0^\infty e^{-x^2} dx'
```

**Inline math (smaller rendering):**
```bash
node <skill_folder>/scripts/render.js --inline 'a^2 + b^2 = c^2'
```

**Height and zoom:** Use `--height N` or `--zoom N` as documented in `--help`.

## Automatic Triggering (TOOLS.md)

To make the agent use tex-render **without** the user explicitly asking, add to your workspace `TOOLS.md`:

```markdown
## LaTeX in Responses (tex-render)

**Whenever your reply would contain LaTeX** (equations, formulas, scientific notation), **use the tex-render skill** automatically. Examples: physics, math, chemistry questions with formulas.

**Workflow:** send plain text → render LaTeX → send image via message tool → continue text. Use single quotes when invoking (e.g. `'\frac{a}{b}'`).

### LaTeX / Equations (tex-render)

- When answering scientific or math questions, if your reply would contain LaTeX, use tex-render and send images — do this automatically.
```

**Test:** Ask "Explain the Lagrangian formula" without mentioning tex-render. The agent should render and send images.

## Repository

This package is maintained at [https://github.com/TheBigoranger/tex-render](https://github.com/TheBigoranger/tex-render). You can open issues there for bug reports and feature requests.


## [Additional Markdown]

### README.md

# TeX Render

Renders LaTeX math to PNG, JPEG, WebP, or AVIF images so formulas can be shown as pictures in chat, docs, or slides. Uses [**MathJax**](https://github.com/mathjax/MathJax) (TeX → SVG) and [**@svg-fns/svg2img**](https://github.com/svg-fns/svg-fns) (SVG → raster) with Sharp.

## What It Does

- **Input**: A LaTeX math expression (e.g. `\frac{F}{m}=a`, or `$$E=mc^2$$`).
- **Output**: An image file (PNG/JPEG/WebP/AVIF) and SVG at known paths, or a Data URL with `--output dataurl`.
- **Use case**: When an agent or tool needs to show an equation to the user, it can render the formula to an image and send it instead of raw LaTeX.

## How It Works

1. **Normalize** the LaTeX string: strip markdown delimiters (`$$...$$`, `$...$`, `\[...\]`, `\(...\)`).
2. **MathJax**: Renders the TeX to **SVG** in Node.js.
3. **@svg-fns/svg2img** (Sharp): Converts SVG to PNG/JPEG/WebP/AVIF.
4. **Paths**: By default, files are written under `~/.openclaw/media/tex-render/`.

```
LaTeX string  →  normalize  →  MathJax  →  SVG  →  @svg-fns/svg2img (Sharp)  →  PNG/JPEG/WebP/AVIF
```

## Install

```bash
npm install
```

- **Dependencies**: `mathjax` (TeX → SVG), `@svg-fns/svg2img`, `sharp` (Node rasterization).
- **Requirements**: Node.js 14+.

## Package Layout

```
tex-render/
├── README.md           # This file
├── SKILL.md            # OpenClaw skill instructions
├── package.json        # Dependencies: mathjax, @svg-fns/svg2img, sharp
└── scripts/
    ├── render.js       # CLI: LaTeX → PNG/JPEG/WebP/AVIF
    └── validate.js     # Validation tests (npm test)
```

## Usage

Run `node scripts/render.js --help` for full options. Summary:

- **Arguments**: LaTeX (required, or from stdin), optional output path  
- **Escaping**: Single quotes for argv; when LaTeX contains apostrophe (e.g. `y'`), use stdin: `printf '%s' "y' = f(t,y)" | node scripts/render.js`
- **Options**: `--format png|jpeg|webp|avif`, `--output file|dataurl`, `--inline`, `--width N`, `--height N`, `--zoom N`, `--quality N`
- **Output**: Writes `.svg` and `.png` (or `.jpeg`, `.webp`, `.avif`), or prints Data URL

Examples:

```bash
node scripts/render.js 'E = mc^2'
node scripts/render.js --format jpeg --quality 80 '\frac{F}{m}=a' ./out/formula
node scripts/render.js --format webp 'x^2 + y^2 = z^2'
node scripts/render.js --format avif 'E = mc^2'
node scripts/render.js --output dataurl 'E = mc^2'
node scripts/render.js --width 800 '\int_0^\infty e^{-x^2} dx'
node scripts/render.js --inline 'x^2 + y^2 = z^2'
```

## How the Skill Uses This

When the OpenClaw agent is about to reply with LaTeX:

1. Extract each LaTeX expression from the draft.
2. Run `render.js` for each to get an image path (or Data URL).
3. Send the image(s) to the user via the message tool.
4. Reply in plain text only.

## Automatic Triggering via TOOLS.md

To make the agent use tex-render **automatically** whenever its reply would contain LaTeX (without the user explicitly saying "use tex-render"), add this to your workspace `TOOLS.md`:

```markdown
## LaTeX in Responses (tex-render)

**Whenever your reply would contain LaTeX** (equations, formulas, scientific notation), **use the tex-render skill** automatically. Do not wait for the user to ask for it. Examples: physics (Lagrangian, Navier-Stokes), math (quadratic formula, integrals), chemistry (reaction equations).

**Workflow:** send plain text → render LaTeX with tex-render → send image via message tool → continue text. Use single quotes around LaTeX when invoking the render script (e.g. `node scripts/render.js '\frac{a}{b}'`).
```

And in the Examples section:

```markdown
### LaTeX / Equations (tex-render)

- When answering scientific or math questions, if your reply would contain LaTeX, use the tex-render skill and send images via the message tool — do not output raw LaTeX. Do this automatically.
```

**Test:** Ask "Explain the Lagrangian formula" (without mentioning tex-render). The agent should render equations as images and send them via the message tool.

## License / Credits

- [**MathJax**](https://github.com/mathjax/MathJax): TeX → SVG.
- [**@svg-fns/svg2img**](https://github.com/svg-fns/svg-fns): SVG → raster (Sharp).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "thebigoranger",
  "slug": "tex-render",
  "displayName": "TeX Render",
  "latest": {
    "version": "1.1.4",
    "publishedAt": 1771271704996,
    "commit": "https://github.com/openclaw/skills/commit/e00fe47c6c629c37c2c8705f44796ebc151ebaf5"
  },
  "history": [
    {
      "version": "1.1.3",
      "publishedAt": 1771206118987,
      "commit": "https://github.com/openclaw/skills/commit/70b74cdb75da717724d8ac59d1363bff6656abbc"
    },
    {
      "version": "1.1.0",
      "publishedAt": 1771202798449,
      "commit": "https://github.com/openclaw/skills/commit/557d825aada06c3652f54330021abd3cb5648690"
    }
  ]
}
```

### package.json

```json
{
  "name": "tex-render",
  "version": "1.1.4",
  "description": "Render LaTeX to PNG/JPEG/WebP/AVIF via MathJax (SVG) and @svg-fns/svg2img",
  "main": "scripts/render.js",
  "bin": {
    "tex-render": "./scripts/render.js"
  },
  "scripts": {
    "render": "node scripts/render.js",
    "start": "node scripts/render.js",
    "test": "node scripts/validate.js",
    "validate": "node scripts/validate.js"
  },
  "dependencies": {
    "@svg-fns/svg2img": "^0.2.0",
    "mathjax": "^4.1.0",
    "sharp": "^0.34.5"
  },
  "engines": {
    "node": ">=14"
  }
}
```

### scripts/render.js

```javascript
#!/usr/bin/env node
/**
 * tex-render: LaTeX → MathJax (SVG) → @svg-fns/svg2img → PNG/JPEG/WebP/AVIF
 * Run with --help for full usage.
 */

const fs = require('fs');
const path = require('path');
const os = require('os');
const crypto = require('crypto');
const MathJax = require('mathjax');
const { svgToBuffer, svgToDataUrl } = require('@svg-fns/svg2img/server');

const DEFAULT_OUTPUT_DIR = path.join(os.homedir(), '.openclaw', 'media', 'tex-render');
const RASTER_FORMATS = ['png', 'jpeg', 'jpg', 'webp', 'avif'];

function help() {
  const script = path.basename(__filename);
  return `tex-render: LaTeX → MathJax (SVG) → raster image (PNG/JPEG/WebP/AVIF)

Usage:
  node ${script} [OPTIONS] "<LaTeX>" [output_base_path]
  echo "<LaTeX>" | node ${script} [OPTIONS] [output_base_path]

Arguments:
  LaTeX             The math expression (required unless from stdin).
                    Accepts $$...$$, $...$, \\frac{}{}, etc.
  output_base_path  Optional. Default: ~/.openclaw/media/tex-render/tex-<hash>

Options:
  -h, --help        Show this help
  --inline          Use inline-TeX (smaller, in-text style)
  --format FMT      Output format: png (default), jpeg, webp, avif
  --output MODE     Output mode: file (default) or dataurl
  --quality N       JPEG/WebP/AVIF quality 1-100 (default: 92)
  --width N         Scale output to width N (maintains aspect ratio)
  --height N        Scale output to height N (maintains aspect ratio)
  --zoom N          Scale by zoom factor N (default scale is 1x when no width/height/zoom)

Output:
  file mode (default): Writes {base}.svg and {base}.{png|jpeg|webp|avif}.
  dataurl mode: Prints Data URL to stdout (no image file written).

  Prints one JSON line:
  {"svg":"<path>","png":"<path>"} or {"svg":"<path>","jpeg":"<path>"} etc.
  With --output dataurl: {"svg":"<path>","dataurl":"data:image/...;base64,..."}

Examples:
  node ${script} 'E = mc^2'
  node ${script} --format webp --quality 85 '\\frac{F}{m}=a' ./out/formula
  node ${script} --format avif 'x^2 + y^2 = z^2'
  node ${script} --output dataurl 'E = mc^2'
  node ${script} --width 800 '\\int_0^\\infty e^{-x^2} dx'
  node ${script} --inline 'x^2 + y^2 = z^2'
`;
}

function shortHash(str) {
  return crypto.createHash('sha256').update(str).digest('hex').slice(0, 10);
}

/**
 * Normalize LaTeX: strip markdown/display delimiters ($$, $, \[ \], \( \))
 */
function normalizeLatex(input) {
  let s = String(input).trim();
  if (/^\$\$(.*)\$\$/s.test(s)) s = s.replace(/^\$\$(.*)\$\$/s, '$1').trim();
  if (/^\$(.*)\$$/s.test(s)) s = s.replace(/^\$(.*)\$$/s, '$1').trim();
  if (/^\\\[([\s\S]*)\\\]$/.test(s)) s = s.replace(/^\\\[([\s\S]*)\\\]$/, '$1').trim();
  if (/^\\\((.*)\\\)$/s.test(s)) s = s.replace(/^\\\((.*)\\\)$/s, '$1').trim();
  return s;
}

function parseViewBox(svgStr) {
  const m = svgStr.match(/viewBox=["']([^"']+)["']/i);
  if (!m) return null;
  const parts = m[1].trim().split(/\s+/).map(Number);
  if (parts.length >= 4) return { minX: parts[0], minY: parts[1], w: parts[2], h: parts[3] };
  return null;
}

function mergeInlineSvgs(html) {
  const cleaned = html.replace(/<mjx-break[^>]*>[\s\S]*?<\/mjx-break>/gi, '');
  const blocks = [];
  let re = /<svg([^>]*)>([\s\S]*?)<\/svg>/gi;
  let m;
  while ((m = re.exec(cleaned)) !== null) {
    const full = m[0];
    const vb = parseViewBox(full);
    const w = vb ? vb.w : 100;
    const h = vb ? vb.h : 100;
    const minY = vb ? vb.minY : 0;
    blocks.push({ full, w, h, minY, inner: m[2] });
  }
  if (blocks.length <= 1) return blocks[0]?.full || html;
  let x = 0;
  const maxH = Math.max(...blocks.map((b) => b.h));
  const minY = Math.min(...blocks.map((b) => b.minY));
  const groups = blocks.map((b) => {
    const g = `<g transform="translate(${x},0)">${b.inner}</g>`;
    x += b.w;
    return g;
  });
  // MathJax uses negative minY (e.g. 0 -833.9 965.6 1083.9); merged viewBox must include it
  const merged = `<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 ${minY} ${x} ${maxH}" width="${x}" height="${maxH}">${groups.join('')}</svg>`;
  return merged;
}

async function typeset(tex, opts = {}) {
  await MathJax.init({ loader: { load: ['input/tex', 'output/svg'] } });
  const node = await MathJax.tex2svgPromise(tex, { display: !opts.inline });
  const adaptor = MathJax.startup.adaptor;
  const html = adaptor.outerHTML(node);
  let svg;
  if (opts.inline && /<mjx-break/i.test(html)) {
    svg = mergeInlineSvgs(html);
  } else {
    const match = html.match(/<svg[\s\S]*?<\/svg>/i);
    svg = match ? match[0] : html;
  }
  if (svg && !svg.includes('xmlns=')) svg = svg.replace(/<svg/, '<svg xmlns="http://www.w3.org/2000/svg"');
  return svg;
}

const DEFAULT_SCALE = 1; // 3x resolution for sharper output on high-DPI displays

function buildSvg2imgOpts(opts) {
  const o = {};
  const fmt = opts.format === 'jpg' ? 'jpeg' : opts.format;
  if (RASTER_FORMATS.includes(opts.format)) o.format = fmt;
  // quality: CLI 1-100 → library 0-1
  o.quality = typeof opts.quality === 'number' ? (opts.quality > 1 ? opts.quality / 100 : opts.quality) : 0.92;
  if (opts.width) o.width = opts.width;
  if (opts.height) o.height = opts.height;
  // Default scale when no width/height/zoom: higher resolution output
  if (opts.scale != null) o.scale = opts.scale;
  else if (!opts.width && !opts.height) o.scale = DEFAULT_SCALE;
  if (fmt === 'jpeg') o.background = opts.background || '#fff';
  // width/height with single dimension → fit contain
  if ((opts.width || opts.height) && !opts.fit) o.fit = 'contain';
  return o;
}

function parseArgs(argv) {
  const args = { inline: false, format: 'png', quality: 92, output: 'file', scale: null, width: null, height: null, latex: '', outBase: '' };
  const rest = [];
  for (let i = 2; i < argv.length; i++) {
    const a = argv[i];
    if (a === '-h' || a === '--help') return { help: true };
    if (a === '--inline') { args.inline = true; continue; }
    if (a === '--format' && argv[i + 1] !== undefined) { args.format = argv[++i]; continue; }
    if (a === '--output' && argv[i + 1] !== undefined) { args.output = argv[++i]; continue; }
    if (a === '--quality' && argv[i + 1] !== undefined) { args.quality = parseInt(argv[++i], 10) || 92; continue; }
    if (a === '--width' && argv[i + 1] !== undefined) { args.width = parseInt(argv[++i], 10) || null; continue; }
    if (a === '--height' && argv[i + 1] !== undefined) { args.height = parseInt(argv[++i], 10) || null; continue; }
    if (a === '--zoom' && argv[i + 1] !== undefined) { args.scale = parseFloat(argv[++i]) || 1; continue; }
    rest.push(a);
  }
  if (rest.length >= 1) args.latex = rest[0];
  if (rest.length >= 2) args.outBase = rest[1];
  return args;
}

async function main() {
  const parsed = parseArgs(process.argv);

  if (parsed.help) {
    console.log(help());
    process.exit(0);
  }

  let latex = parsed.latex;
  if (!latex && !process.stdin.isTTY) {
    const chunks = [];
    for await (const chunk of process.stdin) chunks.push(chunk);
    latex = Buffer.concat(chunks).toString('utf8').trim();
  }
  if (!latex) {
    console.error(help());
    process.exit(1);
  }

  latex = normalizeLatex(latex);
  if (!latex) {
    console.error('Empty LaTeX after normalizing delimiters.');
    process.exit(1);
  }

  const cwd = process.cwd();
  const outBase = parsed.outBase;
  let outDir, base;

  if (!outBase) {
    base = `tex-${shortHash(latex)}`;
    outDir = DEFAULT_OUTPUT_DIR;
  } else if (path.isAbsolute(outBase)) {
    outDir = path.dirname(outBase);
    base = path.basename(outBase, path.extname(outBase));
  } else {
    outDir = path.dirname(outBase);
    base = path.basename(outBase, path.extname(outBase));
    if (outDir === '.') outDir = cwd;
    else outDir = path.join(cwd, outDir);
  }

  const fmt = parsed.format === 'jpeg' || parsed.format === 'jpg' ? 'jpeg' : parsed.format;
  const ext = RASTER_FORMATS.includes(parsed.format) ? fmt : 'png';
  const svgPath = path.join(outDir, base + '.svg');

  const opts = buildSvg2imgOpts({
    format: parsed.format,
    quality: parsed.quality,
    width: parsed.width,
    height: parsed.height,
    scale: parsed.scale,
  });

  try {
    const svg = await typeset(latex, { inline: parsed.inline });
    fs.mkdirSync(outDir, { recursive: true });
    fs.writeFileSync(svgPath, svg, 'utf8');

    const out = { svg: svgPath };

    if (parsed.output === 'dataurl') {
      const result = await svgToDataUrl(svg, opts);
      out.dataurl = result.dataUrl;
    } else {
      const result = await svgToBuffer(svg, opts);
      const imgPath = path.join(outDir, base + '.' + (result.format || ext));
      fs.writeFileSync(imgPath, result.buffer);
      out[result.format || ext] = imgPath;
    }

    console.log(JSON.stringify(out));
  } catch (err) {
    console.error('tex-render error:', err.message);
    process.exit(1);
  }
}

main();
```

### scripts/validate.js

```javascript
#!/usr/bin/env node
/**
 * Validation tests for tex-render. Run after modifying render.js.
 * Usage: node scripts/validate.js
 */

const path = require('path');
const fs = require('fs');
const { spawnSync } = require('child_process');

const SKILL_DIR = path.resolve(__dirname, '..');
const RENDER = path.join(SKILL_DIR, 'scripts', 'render.js');
const MEDIA_DIR = path.join(process.env.HOME || require('os').homedir(), '.openclaw', 'media', 'tex-render');
const TMP_DIR = path.join(SKILL_DIR, '.validate-tmp');

function runRender(latex, outBase, extraArgs = []) {
  const args = [RENDER, ...extraArgs, latex];
  if (outBase) args.push(outBase);
  const result = spawnSync(process.execPath, args, {
    encoding: 'utf8',
    input: null,
    maxBuffer: 1024 * 1024,
  });
  if (result.error) throw result.error;
  if (result.status !== 0) throw new Error(result.stderr || result.stdout || 'Non-zero exit');
  return JSON.parse(result.stdout.trim());
}

function runHelp() {
  const result = spawnSync(process.execPath, [RENDER, '--help'], {
    encoding: 'utf8',
    maxBuffer: 1024 * 1024,
  });
  if (result.error) throw result.error;
  if (result.status !== 0) throw new Error('--help should exit 0');
  return result.stdout;
}

function assert(cond, msg) {
  if (!cond) throw new Error(msg);
}

function setupTmp() {
  if (fs.existsSync(TMP_DIR)) fs.rmSync(TMP_DIR, { recursive: true });
  fs.mkdirSync(TMP_DIR, { recursive: true });
}

const tests = [
  {
    name: '--help prints usage and exits 0',
    run: () => {
      const out = runHelp();
      assert(out.includes('tex-render'), 'Help should mention tex-render');
      assert(out.includes('--help'), 'Help should list --help');
      assert(out.includes('--format'), 'Help should list --format');
      assert(out.includes('--width'), 'Help should list --width');
      assert(out.includes('--inline'), 'Help should list --inline');
      assert(out.includes('webp') || out.includes('avif'), 'Help should list webp/avif');
      assert(out.includes('dataurl'), 'Help should list --output dataurl');
    },
  },
  {
    name: 'Display formula with $$ (frac F/m = a)',
    latex: '$$\\frac{F}{m}=a$$',
    checkSvg: (svg) => {
      assert(svg.includes('<svg'), 'SVG should contain <svg');
      assert(svg.includes('</svg>'), 'SVG should close');
      const hasContent = svg.length > 500 && (svg.includes('F') || svg.includes('frac') || svg.includes('MathJax'));
      assert(hasContent, 'SVG should have substantial content');
    },
    checkImgSize: (buf) => assert(buf && buf.length > 200, 'PNG should be non-tiny'),
    checkOutput: (result) => {
      assert(result.svg && result.png, 'Script must output svg and png paths');
      assert(!result.jpeg, 'Default format should be PNG, not JPEG');
      assert(result.svg.startsWith(MEDIA_DIR) && result.png.startsWith(MEDIA_DIR), 'Output should be under media dir');
    },
  },
  {
    name: 'Raw \\frac without $$',
    latex: '\\frac{F}{m}=a',
    checkSvg: (svg) => {
      assert(svg.includes('<svg'), 'SVG should contain <svg');
      assert(svg.length > 500, 'SVG should have content');
    },
    checkImgSize: (buf) => assert(buf && buf.length > 200, 'PNG should exist'),
    checkOutput: (result) => assert(result.svg && result.png, 'Must output svg and png'),
  },
  {
    name: 'Simple equation E=mc^2',
    latex: 'E = mc^2',
    checkSvg: (svg) => {
      assert(svg.includes('<svg'), 'SVG root');
      assert(svg.length > 300, 'SVG not empty');
    },
    checkImgSize: (buf) => assert(buf && buf.length > 100, 'PNG exists'),
    checkOutput: (result) => assert(result.svg && result.png, 'Must output svg and png'),
  },
  {
    name: '--format jpeg outputs JPEG',
    latex: 'E = mc^2',
    extraArgs: ['--format', 'jpeg'],
    outBase: path.join(TMP_DIR, 'test-jpeg'),
    checkOutput: (result) => {
      assert(result.svg, 'Must output svg');
      assert(result.jpeg, 'Must output jpeg when --format jpeg');
      assert(!result.png, 'Should not output png when --format jpeg');
      assert(fs.existsSync(result.jpeg), `JPEG file must exist: ${result.jpeg}`);
      const buf = fs.readFileSync(result.jpeg);
      assert(buf && buf.length > 50, 'JPEG should be non-empty');
    },
  },
  {
    name: '--width scales output',
    latex: 'x^2',
    extraArgs: ['--width', '800'],
    outBase: path.join(TMP_DIR, 'test-width'),
    checkOutput: (result) => {
      assert(result.svg && result.png, 'Must output svg and png');
      const buf = fs.readFileSync(result.png);
      assert(buf && buf.length > 1000, 'Scaled PNG should be larger than default');
    },
  },
  {
    name: '--inline renders inline math',
    latex: 'a^2 + b^2 = c^2',
    extraArgs: ['--inline'],
    checkOutput: (result) => {
      assert(result.svg && result.png, 'Must output svg and png');
      const svg = fs.readFileSync(result.svg, 'utf8');
      assert(svg.length > 100, 'Inline SVG should have content');
    },
  },
  {
    name: '--format webp outputs WebP',
    latex: 'x^2',
    extraArgs: ['--format', 'webp'],
    outBase: path.join(TMP_DIR, 'test-webp'),
    checkOutput: (result) => {
      assert(result.svg && result.webp, 'Must output svg and webp');
      assert(fs.existsSync(result.webp), `WebP file must exist: ${result.webp}`);
      const buf = fs.readFileSync(result.webp);
      assert(buf.length > 50, 'WebP should be non-empty');
    },
  },
  {
    name: '--format avif outputs AVIF',
    latex: 'x^2',
    extraArgs: ['--format', 'avif'],
    outBase: path.join(TMP_DIR, 'test-avif'),
    checkOutput: (result) => {
      assert(result.svg && result.avif, 'Must output svg and avif');
      assert(fs.existsSync(result.avif), `AVIF file must exist: ${result.avif}`);
      const buf = fs.readFileSync(result.avif);
      assert(buf.length > 50, 'AVIF should be non-empty');
    },
  },
  {
    name: '--output dataurl prints Data URL',
    latex: 'E = mc^2',
    extraArgs: ['--output', 'dataurl'],
    checkOutput: (result) => {
      assert(result.svg && result.dataurl, 'Must output svg and dataurl');
      assert(result.dataurl.startsWith('data:image/'), 'dataurl should be a valid data URL');
    },
    checkImgFile: false, // no raster file written in dataurl mode
  },
];

function main() {
  console.log('tex-render validation tests\n');
  setupTmp();
  let passed = 0;
  let failed = 0;

  for (const t of tests) {
    process.stdout.write(`  ${t.name} ... `);
    try {
      if (t.run) {
        t.run();
      } else {
        const result = runRender(t.latex, t.outBase, t.extraArgs || []);

        if (t.checkOutput) t.checkOutput(result);

        const svgPath = result.svg;
        const imgPath = result.png || result.jpeg || result.webp || result.avif;
        assert(fs.existsSync(svgPath), `SVG file must exist: ${svgPath}`);
        if (t.checkImgFile !== false && imgPath) {
          assert(fs.existsSync(imgPath), `Image file must exist: ${imgPath}`);
        }

        const svgContent = fs.readFileSync(svgPath, 'utf8');
        if (imgPath && fs.existsSync(imgPath)) {
          const imgBuffer = fs.readFileSync(imgPath);
          if (t.checkPngSize || t.checkImgSize) (t.checkPngSize || t.checkImgSize)(imgBuffer);
        }

        if (t.checkSvg) t.checkSvg(svgContent);

        if (!t.outBase && imgPath) {
          const underMedia = svgPath.startsWith(MEDIA_DIR) && imgPath.startsWith(MEDIA_DIR);
          assert(underMedia, `Default output should be under ~/.openclaw/media/tex-render, got: ${svgPath}`);
        }
      }
      console.log('ok');
      passed++;
    } catch (err) {
      console.log('FAIL');
      console.error(`    ${err.message}`);
      failed++;
    }
  }

  if (fs.existsSync(TMP_DIR)) fs.rmSync(TMP_DIR, { recursive: true });
  console.log(`\n${passed} passed, ${failed} failed`);
  process.exit(failed > 0 ? 1 : 0);
}

main();
```

