---
name: qrcode
description: Generate styled QR codes (SVG/PNG/JPG) with custom colors, shapes, and error correction. Agent should display generated files. Secure: all outputs saved to workspace root.
homepage: https://github.com/HeXavi8/skills
metadata:
  {
    "clawdbot":
      {
        "emoji": "",
        "requires": { "bins": ["node"], "packages": ["qrcode", "sharp"] },
        "primaryEnv": null,
      },
  }
---

# QRCode Generator

Generate customizable QR codes from text or URLs. Supports multiple formats (SVG/PNG/JPG) with styling options.

## Agent Instructions

**After generating QR codes, you MUST:**

1. Display the generated file using appropriate markdown syntax:
   - For images (PNG/JPG): `![QR Code](sandbox:/path/to/file.png)`
   - For SVG: Display as image or provide download link
2. Confirm the file path and format to the user
3. Offer to regenerate with different styling if needed

## Quick Start

```bash
# Basic usage (auto-generated filename)
node {baseDir}/scripts/generate.mjs "Hello World"

# Custom styled QR code
node {baseDir}/scripts/generate.mjs "https://example.com" -o myqr.svg --dot circle --eye rounded --color "#2563eb"

# High-resolution transparent PNG
node {baseDir}/scripts/generate.mjs "Contact Info" --format png --size 2048 --transparent

# Print-quality JPEG
node {baseDir}/scripts/generate.mjs "https://example.com" --format jpg -o qr.jpg --size 2048 --quality 95
```

## Options

### Output

- `-o, --out <filename>` - Output filename (workspace root only). Default: `qrcode_<text>_<timestamp>.<ext>`
- `--format <svg|png|jpg>` - Output format (default: `svg`)

### Dimensions

- `--size <px>` - Base pixel size (default: `1024`, max: `10000`)
- `--scale <n>` - Resolution multiplier (default: `1`, max: `10`)
- `--margin <modules>` - Quiet zone size (default: `4`, max: `100`)

### Styling

- `--dot <square|circle>` - Data module shape (default: `square`)
- `--eye <square|circle|rounded>` - Finder pattern style (default: `square`)
- `--color <#RRGGBB>` - Foreground color (default: `#000000`)
- `--background <#RRGGBB>` - Background color (default: `#ffffff`)
- `--transparent` - Transparent background (PNG only, ignored for SVG/JPG)

### Quality

- `--ec <L|M|Q|H>` - Error correction: Low/Medium/Quality/High (default: `M`)
  - **L (~7%)**: Clean environments, maximum data capacity
  - **M (~15%)**: General use, balanced capacity/reliability
  - **Q (~25%)**: Styled QR codes, moderate damage tolerance
  - **H (~30%)**: Logo embedding, heavy styling, outdoor use
- `--quality <1-100>` - JPEG compression quality (default: `80`)

## File Handling

**Security-enforced workspace root output:**

- All files saved to workspace root directory only
- Path components stripped: `-o ../path/file.svg` → `workspace/file.svg`
- Auto-generated filenames include sanitized text and timestamp
- Maximum text length: 4096 characters

## Installation

```bash
cd {baseDir}
npm install
```

**Dependencies:** `qrcode` (matrix generation), `sharp` (image conversion)

**Platform notes:** macOS requires Xcode Command Line Tools. See [sharp docs](https://sharp.pixelplumbing.com/install) for other platforms.

## Examples

### WiFi QR Code

```bash
node {baseDir}/scripts/generate.mjs "WIFI:S:MyNetwork;T:WPA;P:password123;;" --format png -o wifi.png --size 1024
```

### Styled Business Card

```bash
node {baseDir}/scripts/generate.mjs "BEGIN:VCARD
VERSION:3.0
FN:John Doe
TEL:+1234567890
EMAIL:john@example.com
END:VCARD" --dot circle --eye rounded --color "#1e40af" --background "#eff6ff" -o contact.svg
```

### High-Resolution Print

```bash
node {baseDir}/scripts/generate.mjs "https://example.com" --format jpg --size 4096 --quality 95 --ec H -o print.jpg
```

### Transparent Logo Overlay

```bash
node {baseDir}/scripts/generate.mjs "https://example.com" --format png --size 2048 --transparent --margin 2 -o overlay.png
```

### Logo Embedding (Requires High Error Correction)

```bash
# Use --ec H when QR code will have logo overlay (covers ~20-30% of center)
node {baseDir}/scripts/generate.mjs "https://example.com" --format png --size 2048 --ec H -o logo-base.png
```

## Security Features

- ✅ **Path traversal protection** - All outputs forced to workspace root
- ✅ **Symlink attack prevention** - Atomic writes with verification
- ✅ **Input validation** - Length limits (4096 chars), character whitelisting
- ✅ **Filename sanitization** - Dangerous characters stripped from filenames
- ✅ **Resource limits** - Max size/scale to prevent DoS attacks

## Troubleshooting

| Issue               | Solution                                                                                                                   |
| ------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| `npm install` fails | Install build tools:`xcode-select --install` (macOS) or see [sharp install guide](https://sharp.pixelplumbing.com/install) |
| QR code won't scan  | Increase `--size`, use higher error correction (`--ec H`), or simplify styling                                             |
| Colors not working  | Use hex format `#RRGGBB` (e.g., `#FF5733`), not RGB or color names                                                         |
| File too large      | Reduce `--size`, `--scale`, or increase `--quality` for JPG                                                                |
| Permission denied   | Check workspace directory write permissions                                                                                |

## Error Correction Levels Explained

Error correction allows QR codes to remain scannable even when partially damaged or obscured:

| Level | Recovery Capacity | Data Capacity | Use Case                                                   |
| ----- | ----------------- | ------------- | ---------------------------------------------------------- |
| `L`   | ~7% damage        | Maximum       | Clean environments, screen display, maximum data           |
| `M`   | ~15% damage       | High          | **General use (default)**, standard printing               |
| `Q`   | ~25% damage       | Medium        | Styled designs (circles/rounded), possible minor damage    |
| `H`   | ~30% damage       | Minimum       | Logo embedding, outdoor use, heavy styling, print-on-print |

**Key principle:** Higher error correction = more damage tolerance but less data capacity.

**When to use H level:**

- Embedding logos (covers 20-30% of center)
- Circular dots or rounded eyes
- Outdoor/weathered environments
- Low-quality printing
- Stickers that may peel/scratch

## Format Comparison

| Format | Transparency | Quality  | File Size  | Use Case                   |
| ------ | ------------ | -------- | ---------- | -------------------------- |
| SVG    | ✅           | Infinite | Smallest   | Web, scalable graphics     |
| PNG    | ✅           | Lossless | Medium     | Digital displays, overlays |
| JPG    | ❌           | Lossy    | Smallest\* | Print, photos, email       |

\*With compression

## Tips

- **Scanning distance**: Use `--size 1024` for mobile (1-2m), `--size 2048+` for print/posters
- **Styling vs. reliability**: Higher `--ec` levels compensate for `--dot circle` or `--eye rounded`
- **Transparent backgrounds**: Use PNG format with `--transparent`; JPG always uses white/specified background
- **File size optimization**: SVG for web, JPG with `--quality 80-85` for print
- **Data capacity**: L/M/Q/H levels affect max alphanumeric capacity: ~4296/3391/2420/1852 chars (Version 40)
- **Logo placement**: Use `--ec H` and leave center area clear (approximately 30% of QR code)

## Common Use Cases

| Scenario                  | Recommended Settings                                             |
| ------------------------- | ---------------------------------------------------------------- |
| Website URL               | `--format png --size 1024 --ec M`                                |
| WiFi credentials          | `--format png --size 1024 --ec M`                                |
| Business card (vCard)     | `--format svg --dot circle --eye rounded --ec Q`                 |
| Print poster              | `--format jpg --size 4096 --quality 95 --ec H`                   |
| Logo overlay base         | `--format png --size 2048 --ec H --transparent`                  |
| Email signature           | `--format png --size 512 --ec M`                                 |
| Product packaging         | `--format svg --ec H` (scalable for any print size)              |
| Outdoor signage           | `--format jpg --size 2048+ --ec H --quality 90`                  |
| Social media profile      | `--format png --size 1024 --transparent --dot circle --ec Q`     |
| Payment QR (high density) | `--format png --size 2048 --ec L --margin 2` (maximize capacity) |

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hexavi8",
  "slug": "qrcode",
  "displayName": "QRCode",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771787286059,
    "commit": "https://github.com/openclaw/skills/commit/48d6835d75044fcc7811503f139102665f5d1df2"
  },
  "history": []
}
```

### package.json

```json
{
    "name": "qrcode-skill",
    "version": "1.0.0",
    "description": "Generate styled QR codes",
    "bin": {
        "qrcode-skill": "scripts/generate.mjs"
    },
    "type": "module",
    "scripts": {
        "generate": "node scripts/generate.mjs"
    },
    "dependencies": {
        "qrcode": "^1.5.1",
        "sharp": "^0.32.4"
    },
    "author": "",
    "license": "MIT"
}
```

### scripts/generate.mjs

```
#!/usr/bin/env node
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import QRCode from 'qrcode';
import sharp from 'sharp';

// Constants
const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const WORKSPACE_ROOT = path.resolve(__dirname, '../../..');

const LIMITS = {
    TEXT: 4096,
    SIZE: 10000,
    SCALE: 10,
    MARGIN: 100,
    QUALITY: { MIN: 1, MAX: 100 },
    SVG_BUFFER: 100 * 1024 * 1024
};

const ALLOWED = {
    EXTENSIONS: ['.svg', '.png', '.jpg', '.jpeg'],
    FORMATS: ['svg', 'png', 'jpg', 'jpeg'],
    DOT_STYLES: ['square', 'circle'],
    EYE_STYLES: ['square', 'circle', 'rounded'],
    EC_LEVELS: ['L', 'M', 'Q', 'H']
};

const SYSTEM_PATHS = ['/etc', '/bin', '/sbin', '/usr/bin', '/usr/sbin', '/System', 'C:\\Windows', 'C:\\Program Files'];

// Utility functions
const exitError = (msg) => { console.error(msg); process.exit(1); };

const usage = () => exitError(
    `Usage: generate.mjs "text" [-o out.svg|out.png|out.jpg] [--format svg|png|jpg] [--size 1024] [--scale 1] [--margin 4] [--dot square|circle] [--eye square|circle|rounded] [--color #000000] [--background #ffffff] [--transparent] [--ec L|M|Q|H] [--quality 80]\n\nNote: Output files are saved to workspace root: ${WORKSPACE_ROOT}`
);

/**
 * Normalize path for cross-platform comparison
 * Handles Windows case-insensitivity and path separators
 * @param {string} p - Path to normalize
 * @returns {string} - Normalized path
 */
const normalizePath = (p) => {
    const normalized = path.resolve(p);
    return process.platform === 'win32' ? normalized.toLowerCase() : normalized;
};

/**
 * Check if path is within allowed directory (cross-platform safe)
 * @param {string} targetPath - Path to check
 * @param {string} allowedDir - Allowed parent directory
 * @returns {boolean} - True if path is within allowed directory
 */
const isPathWithinDirectory = (targetPath, allowedDir) => {
    const normalizedTarget = normalizePath(targetPath);
    const normalizedAllowed = normalizePath(allowedDir);
    return normalizedTarget === normalizedAllowed ||
        normalizedTarget.startsWith(normalizedAllowed + path.sep);
};

// Validation functions
const validate = {
    text: (text) => {
        if (typeof text !== 'string' || !text) exitError('Error: Text must be a non-empty string');
        if (text.length > LIMITS.TEXT) exitError(`Error: Text too long (max ${LIMITS.TEXT} characters)`);
        return text;
    },

    number: (value, min, max, name) => {
        const num = Number(value);
        if (!isFinite(num) || num < min || num > max) {
            exitError(`Error: ${name} must be between ${min} and ${max}`);
        }
        return num;
    },

    enum: (value, allowed, name) => {
        if (typeof value !== 'string' || !allowed.includes(value)) {
            exitError(`Error: ${name} must be one of: ${allowed.join(', ')}`);
        }
        return value;
    },

    color: (color) => {
        if (typeof color !== 'string' || !/^#[0-9A-Fa-f]{6}$/.test(color)) {
            exitError(`Invalid color format: ${color}. Use hex format like #000000`);
        }
        return color;
    }
};

/**
 * Sanitize and validate output file path
 * Prevents path traversal attacks and ensures file is written within workspace root only
 * @param {string} outputPath - User-provided output path
 * @returns {string} - Sanitized absolute path in workspace root
 */
const sanitizeOutputPath = (outputPath) => {
    if (!outputPath) return null;

    // Check type safety
    if (typeof outputPath !== 'string') exitError('Security Error: Invalid path type');

    // Check for null bytes (directory traversal attack vector)
    if (outputPath.includes('\0')) exitError('Security Error: Null bytes detected in path');

    // Extract only the filename, ignore any directory path provided by user
    const basename = path.basename(outputPath);

    // Verify basename doesn't contain path separators (defensive check)
    if (!basename || basename === '.' || basename === '..' ||
        basename.includes('/') || basename.includes('\\')) {
        exitError('Security Error: Invalid filename');
    }

    // Resolve to absolute path in workspace root directory
    const resolvedPath = path.resolve(WORKSPACE_ROOT, basename);

    // Verify resolved path is within workspace root
    if (!isPathWithinDirectory(resolvedPath, WORKSPACE_ROOT)) {
        exitError(`Security Error: Output path must be within workspace root\nAttempted: ${resolvedPath}\nAllowed: ${WORKSPACE_ROOT}`);
    }

    // Secondary verification: ensure no directory traversal
    const relativePath = path.relative(WORKSPACE_ROOT, resolvedPath);
    if (relativePath.startsWith('..') || path.isAbsolute(relativePath)) {
        exitError('Security Error: Path traversal detected');
    }

    // Validate file extension against whitelist
    const ext = path.extname(resolvedPath).toLowerCase();
    if (!ALLOWED.EXTENSIONS.includes(ext)) {
        exitError(`Security Error: Invalid file extension. Allowed: ${ALLOWED.EXTENSIONS.join(', ')}`);
    }

    // Check for dangerous characters (including shell metacharacters)
    if (/[<>:"|?*\x00-\x1f$`\\;()&]/.test(basename)) {
        exitError('Security Error: Invalid characters in filename');
    }

    // Prevent overwriting system files
    for (const sysPath of SYSTEM_PATHS) {
        if (isPathWithinDirectory(resolvedPath, sysPath)) {
            exitError('Security Error: Cannot write to system directories');
        }
    }

    return resolvedPath;
};

/**
 * Safely write file with symlink protection and atomic operation
 * Prevents TOCTOU attacks and symlink attacks
 * @param {string} filePath - Target file path (must be already sanitized)
 * @param {string|Buffer} content - Content to write
 * @param {string} encoding - File encoding ('utf8' for text, null for binary)
 */
const safeWriteFile = (filePath, content, encoding = 'utf8') => {
    // Check if existing file is a symbolic link
    if (fs.existsSync(filePath)) {
        try {
            const stats = fs.lstatSync(filePath);
            if (stats.isSymbolicLink()) {
                exitError(`Security Error: Refusing to overwrite symbolic link: ${filePath}`);
            }

            // Resolve real path and verify it's within workspace
            const realPath = fs.realpathSync(filePath);
            if (!isPathWithinDirectory(realPath, WORKSPACE_ROOT)) {
                exitError('Security Error: Target file points outside workspace');
            }
        } catch (err) {
            if (err.code !== 'ENOENT') exitError(`Error checking file: ${err.message}`);
        }
    }

    const tempFile = `${filePath}.tmp.${process.pid}`;

    try {
        // Write to temp file with restrictive permissions
        const options = encoding ? { encoding, mode: 0o644 } : { mode: 0o644 };
        fs.writeFileSync(tempFile, content, options);

        // Verify temp file is not a symlink (defense in depth)
        const tempStats = fs.lstatSync(tempFile);
        if (tempStats.isSymbolicLink()) {
            fs.unlinkSync(tempFile);
            exitError('Security Error: Temp file became a symlink');
        }

        // Atomic rename operation
        fs.renameSync(tempFile, filePath);
    } catch (err) {
        // Clean up temp file on error
        try {
            if (fs.existsSync(tempFile)) fs.unlinkSync(tempFile);
        } catch { }
        throw err;
    }
};

/**
 * Generate default filename based on text content and format
 * @param {string} text - QR code text content
 * @param {string} format - Output format
 * @returns {string} - Generated filename
 */
const generateDefaultFilename = (text, format) => {
    const safeText = text.substring(0, 30)
        .replace(/[^a-zA-Z0-9]/g, '_')
        .replace(/_+/g, '_')
        .replace(/^_|_$/g, '') || 'qrcode';
    const timestamp = new Date().toISOString().replace(/[:.]/g, '-').substring(0, 19);
    return `qrcode_${safeText}_${timestamp}.${format === 'jpg' ? 'jpg' : format}`;
};

// Parse command line arguments
const argv = process.argv.slice(2);
if (!argv.length || argv[0] === '-h' || argv[0] === '--help') usage();

const config = {
    text: validate.text(argv[0]),
    out: null,
    size: 1024,
    scale: 1,
    margin: 4,
    dot: 'square',
    eye: 'square',
    color: '#000000',
    background: '#ffffff',
    ec: 'M',
    format: 'svg',
    quality: 80,
    transparent: false
};

// Argument handlers with strict validation
const argHandlers = {
    '-o': (v) => { if (typeof v !== 'string') exitError('Error: -o requires string value'); config.out = v; },
    '--out': (v) => { if (typeof v !== 'string') exitError('Error: --out requires string value'); config.out = v; },
    '--size': (v) => config.size = validate.number(v, 1, LIMITS.SIZE, 'size'),
    '--scale': (v) => config.scale = validate.number(v, 0.1, LIMITS.SCALE, 'scale'),
    '--margin': (v) => config.margin = validate.number(v, 0, LIMITS.MARGIN, 'margin'),
    '--quiet': (v) => config.margin = validate.number(v, 0, LIMITS.MARGIN, 'margin'),
    '--dot': (v) => config.dot = validate.enum(v, ALLOWED.DOT_STYLES, 'dot'),
    '--eye': (v) => config.eye = validate.enum(v, ALLOWED.EYE_STYLES, 'eye'),
    '--color': (v) => config.color = validate.color(v),
    '--background': (v) => config.background = validate.color(v),
    '--ec': (v) => config.ec = validate.enum(v.toUpperCase(), ALLOWED.EC_LEVELS, 'ec'),
    '--format': (v) => config.format = validate.enum(v.toLowerCase(), ALLOWED.FORMATS, 'format'),
    '--quality': (v) => config.quality = validate.number(v, LIMITS.QUALITY.MIN, LIMITS.QUALITY.MAX, 'quality'),
    '--transparent': () => config.transparent = true
};

// Parse arguments with security checks
for (let i = 1; i < argv.length; i++) {
    const arg = argv[i];
    if (typeof arg !== 'string') exitError('Error: Invalid argument type');

    const handler = argHandlers[arg];
    if (!handler) exitError(`Unknown argument: ${arg}`);

    if (arg !== '--transparent') {
        if (++i >= argv.length) exitError(`Error: ${arg} requires a value`);
        handler(argv[i]);
    } else {
        handler();
    }
}

// Normalize format and set output path
if (config.format === 'jpeg') config.format = 'jpg';
if (!config.out) {
    config.out = generateDefaultFilename(config.text, config.format);
    console.log(`No output file specified, using: ${config.out}`);
}
config.out = sanitizeOutputPath(config.out);
console.log(`Output will be saved to: ${config.out}`);

// Final verification: ensure output path is in workspace root (not in subdirectory)
const outputDir = path.dirname(config.out);
if (normalizePath(outputDir) !== normalizePath(WORKSPACE_ROOT)) {
    exitError(`Security Error: Output must be in workspace root directory\nOutput dir: ${outputDir}\nWorkspace: ${WORKSPACE_ROOT}`);
}

// Generate QR code matrix
let qr, modules, moduleCount;
try {
    qr = QRCode.create(config.text, { errorCorrectionLevel: config.ec });
    modules = qr.modules;
    moduleCount = modules.size;
    if (!modules || moduleCount <= 0) throw new Error('Invalid QR code generated');
} catch (err) {
    exitError(`Error creating QR code: ${err.message}`);
}

/**
 * Get module value at specific coordinates
 * @param {number} x - X coordinate
 * @param {number} y - Y coordinate
 * @returns {boolean} - True if module is dark
 */
const getModule = (x, y) => {
    if (!modules || x < 0 || x >= moduleCount || y < 0 || y >= moduleCount) return false;
    if (typeof modules.get === 'function') return modules.get(x, y);
    return !!(Array.isArray(modules.data) && modules.data[y] && modules.data[y][x]);
};

// Calculate dimensions with overflow protection
const targetSize = Math.max(1, Math.min(LIMITS.SIZE * LIMITS.SCALE, Math.floor(config.size * config.scale)));
const cellSize = Math.floor(targetSize / (moduleCount + config.margin * 2)) || 1;
const svgSize = cellSize * (moduleCount + config.margin * 2);
const offset = config.margin * cellSize;

// Validate computed sizes to prevent resource exhaustion
if (svgSize > LIMITS.SIZE * LIMITS.SCALE) {
    exitError(`Error: Computed size too large (${svgSize}px). Reduce size, scale, or margin.`);
}

/**
 * Check if coordinates are within finder pattern areas
 * Finder patterns are 7x7 blocks at three corners
 * @param {number} x - X coordinate
 * @param {number} y - Y coordinate
 * @returns {boolean} - True if within finder pattern
 */
const inFinder = (x, y) =>
    (x < 7 && y < 7) ||
    (x >= moduleCount - 7 && y < 7) ||
    (x < 7 && y >= moduleCount - 7);

/**
 * Escape XML special characters to prevent injection
 * @param {string} str - String to escape
 * @returns {string} - Escaped string
 */
const escapeXml = (str) => String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&apos;');

// Build SVG with proper escaping
const svg = [
    `<?xml version="1.0" encoding="utf-8"?>`,
    `<svg xmlns="http://www.w3.org/2000/svg" width="${svgSize}" height="${svgSize}" viewBox="0 0 ${svgSize} ${svgSize}">`,
    `<rect width="100%" height="100%" fill="${config.transparent ? 'none' : escapeXml(config.background)}"/>`
];

const safeColor = escapeXml(config.color);
const safeBg = config.transparent ? 'none' : escapeXml(config.background);

// Draw data modules (skip finder pattern areas)
for (let row = 0; row < moduleCount; row++) {
    for (let col = 0; col < moduleCount; col++) {
        if (!getModule(col, row) || inFinder(col, row)) continue;

        const x = offset + col * cellSize;
        const y = offset + row * cellSize;

        svg.push(config.dot === 'circle'
            ? `<circle cx="${x + cellSize / 2}" cy="${y + cellSize / 2}" r="${cellSize * 0.45}" fill="${safeColor}"/>`
            : `<rect x="${x}" y="${y}" width="${cellSize}" height="${cellSize}" fill="${safeColor}"/>`
        );
    }
}

// Draw finder patterns (eyes) at three corners
const eyes = [[0, 0], [moduleCount - 7, 0], [0, moduleCount - 7]];
for (const [fx, fy] of eyes) {
    const x = offset + fx * cellSize;
    const y = offset + fy * cellSize;
    const w = 7 * cellSize;

    if (config.eye === 'circle') {
        const cx = x + 3.5 * cellSize;
        const cy = y + 3.5 * cellSize;
        svg.push(
            `<circle cx="${cx}" cy="${cy}" r="${3.5 * cellSize}" fill="${safeColor}"/>`,
            `<circle cx="${cx}" cy="${cy}" r="${2.5 * cellSize}" fill="${safeBg}"/>`,
            `<circle cx="${cx}" cy="${cy}" r="${1.1 * cellSize}" fill="${safeColor}"/>`
        );
    } else if (config.eye === 'rounded') {
        const rx = cellSize * 1.2;
        svg.push(
            `<rect x="${x}" y="${y}" width="${w}" height="${w}" rx="${rx}" ry="${rx}" fill="${safeColor}"/>`,
            `<rect x="${x + cellSize}" y="${y + cellSize}" width="${5 * cellSize}" height="${5 * cellSize}" rx="${cellSize}" ry="${cellSize}" fill="${safeBg}"/>`,
            `<rect x="${x + 2 * cellSize}" y="${y + 2 * cellSize}" width="${3 * cellSize}" height="${3 * cellSize}" rx="${cellSize * 0.5}" ry="${cellSize * 0.5}" fill="${safeColor}"/>`
        );
    } else {
        svg.push(
            `<rect x="${x}" y="${y}" width="${w}" height="${w}" fill="${safeColor}"/>`,
            `<rect x="${x + cellSize}" y="${y + cellSize}" width="${5 * cellSize}" height="${5 * cellSize}" fill="${safeBg}"/>`,
            `<rect x="${x + 2 * cellSize}" y="${y + 2 * cellSize}" width="${3 * cellSize}" height="${3 * cellSize}" fill="${safeColor}"/>`
        );
    }
}

svg.push('</svg>');
const outSvg = svg.join('\n');

/**
 * Produce final output in requested format
 * Handles SVG, PNG, and JPEG formats with proper error handling
 */
(async () => {
    try {
        if (config.format === 'svg') {
            safeWriteFile(config.out, outSvg, 'utf8');
            console.log(`✓ Successfully wrote ${config.out}`);
            return;
        }

        const svgBuffer = Buffer.from(outSvg, 'utf8');

        // Validate buffer size to prevent memory exhaustion
        if (svgBuffer.length > LIMITS.SVG_BUFFER) exitError('Error: Generated SVG too large');

        let image = sharp(svgBuffer, {
            density: 72,
            limitInputPixels: LIMITS.SIZE * LIMITS.SIZE * LIMITS.SCALE * LIMITS.SCALE
        }).resize(svgSize, svgSize, { fit: 'contain' });

        if (config.format === 'png') {
            image = image.png({
                compressionLevel: 9,
                ...(config.transparent ? {} : { background: { r: 255, g: 255, b: 255 } })
            });
        } else if (config.format === 'jpg') {
            const bg = config.transparent ? '#ffffff' : config.background;
            image = image.flatten({ background: bg }).jpeg({ quality: config.quality });
        }

        const buffer = await image.toBuffer();
        safeWriteFile(config.out, buffer, null);
        console.log(`✓ Successfully wrote ${config.out}`);
    } catch (err) {
        const tempFile = `${config.out}.tmp.${process.pid}`;
        try { if (fs.existsSync(tempFile)) fs.unlinkSync(tempFile); } catch { }
        exitError(`Error producing output: ${err.message || err}`);
    }
})();
```

