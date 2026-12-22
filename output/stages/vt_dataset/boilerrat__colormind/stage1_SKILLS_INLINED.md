---
name: colormind
description: Generate color palettes and get color suggestions via the Colormind.io API (list models, generate palettes with optional locked colors).
version: 1.1.1
metadata: {"clawdbot":{"emoji":"🎨","requires":{"bins":["node","python3","convert"],"env":[]}}}
---

# Colormind (Color Palette Generator)

⚠️ **Privacy & Security Notice:**
- This skill sends color data to an external service (colormind.io)
- The API uses **unencrypted HTTP** (HTTPS has a self-signed certificate)
- When using `image_to_palette.sh`, derived color data from your images is sent externally
- **Do not use with sensitive/private images** unless you accept this data sharing
- Consider running in a sandbox when processing untrusted images (ImageMagick safety)

Colormind exposes a simple API:
- `POST http://colormind.io/api/` → generate a palette (optionally with locked colors)
- `GET  http://colormind.io/list/` → list available models

## List models

```bash
node {baseDir}/scripts/list_models.mjs
```

## Generate a random palette

```bash
node {baseDir}/scripts/generate_palette.mjs --model default
node {baseDir}/scripts/generate_palette.mjs --model ui
```

## Generate a palette with locked colors

Provide 5 slots. Use:
- an RGB triple: `"r,g,b"` (locks that slot)
- `N` (free slot)

Examples:

```bash
# lock 2 colors, let colormind fill the rest
node {baseDir}/scripts/generate_palette.mjs --model default \
  --input "44,43,44" "90,83,82" N N N

# lock a brand color, keep a free gradient
node {baseDir}/scripts/generate_palette.mjs --model ui \
  --input "0,122,255" N N N N
```

Output:
- always prints JSON
- if `--pretty` is set, also prints a small Markdown block (hex + RGB)

```bash
node {baseDir}/scripts/generate_palette.mjs --model default --pretty
```

## Sample an image → get a palette

Requires ImageMagick (`convert`). This samples a small palette from an image, picks the most frequent color as the "base", then generates a Colormind palette from it.

```bash
# returns JSON with sampled colors + a generated Colormind palette
bash {baseDir}/scripts/image_to_palette.sh /path/to/image.jpg --model ui
bash {baseDir}/scripts/image_to_palette.sh /path/to/image.jpg --model default
```

Notes:
- Colormind may slightly adjust locked colors.
- Models refresh daily (UTC+8).

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## [1.1.1] - 2026-02-18

### Fixed
- **Added python3 to required binaries** in metadata (was missing, causing runtime errors)

### Security & Documentation
- **Added prominent privacy warning** to SKILL.md about external data sharing
- **Documented HTTP limitation** - colormind.io doesn't support proper HTTPS
- **Enhanced SECURITY.md** with detailed privacy considerations and mitigation strategies
- Added recommendations for production use and sensitive data handling
- Clarified ImageMagick safety requirements

### Changed
- Improved documentation clarity around when NOT to use this skill
- Added explicit warnings about unencrypted transport

## [1.1.0] - 2026-02-18

### Security
- **Refactored image_to_palette.sh** to reduce false positive security scanner flags
- Replaced inline Python with separate `.py` scripts
- Data now passed via temporary JSON files instead of heredocs
- Added SECURITY.md explaining architecture and safety

### Changed
- `parse_histogram.py` - Extracts color parsing logic into standalone script
- `get_base_rgb.py` - Extracts base color extraction into standalone script  
- `combine_results.py` - Extracts result merging into standalone script
- `image_to_palette.sh` - Now orchestrates separate scripts with clean temp file handling

### Technical
- Removed inline `python3 -c` commands
- Removed heredoc variable substitution (`<<PY` with `$VAR`)
- Added automatic temp directory cleanup with trap
- Improved code readability and maintainability

## [1.0.0] - 2026-02-16

### Added
- Initial release
- List Colormind models
- Generate random color palettes
- Generate palettes with locked colors
- Sample colors from images via ImageMagick

### SECURITY.md

# Security Notes

## What This Skill Does

The Colormind skill generates color palettes using the Colormind.io API. It has two main functions:

1. **Generate random palettes** - Makes HTTP requests to colormind.io API
2. **Sample colors from images** - Uses ImageMagick to extract dominant colors from an image, then generates a harmonious palette

## Why Security Scanners May Flag This

The `image_to_palette.sh` script may trigger false positives because it:

- Uses **ImageMagick `convert`** command (historically had CVEs, but we use safe operations only)
- Creates **temporary files** for data passing between scripts
- Uses **Python scripts** to parse color data

## What It Does NOT Do

- ❌ Download or execute external code
- ❌ Access credentials or environment variables
- ❌ Write outside the workspace
- ❌ Make network calls except to colormind.io API
- ❌ Execute user-provided code
- ❌ Access sensitive files

## Architecture (Refactored 2026-02-18)

Previously used inline Python with heredocs, which triggered security scanners. Now uses:

```
image_to_palette.sh
  ├─> ImageMagick (extract histogram)
  ├─> parse_histogram.py (parse colors)
  ├─> get_base_rgb.py (extract base color)
  ├─> generate_palette.mjs (call Colormind API)
  └─> combine_results.py (merge results)
```

All data is passed via temporary JSON files in a secure temp directory that's cleaned up on exit.

## Verification

You can audit the code yourself:
- All scripts are in `scripts/`
- No obfuscation, no eval, no remote code execution
- Simple, readable Python and bash

## Dependencies

- **Node.js** (18+) - for HTTP requests to Colormind API
- **ImageMagick** (`convert`) - for image color sampling (use recent patched version)
- **Python 3** - for JSON parsing

All are standard development tools.

## Known Limitations & Privacy Considerations

### 1. Unencrypted Transport
The Colormind.io API only supports **plain HTTP** (their HTTPS endpoint has a self-signed certificate). This means:
- Color palette data is sent unencrypted
- Network observers can see what colors you're generating
- **Mitigation:** Don't use with sensitive color schemes or proprietary brand colors

### 2. External Data Sharing
When using `image_to_palette.sh`:
- The script extracts dominant colors from your local images
- These RGB values are sent to colormind.io to generate a harmonious palette
- **Do not use with:**
  - Private photos
  - Sensitive documents
  - Proprietary designs
  - Any image you wouldn't want color data extracted from

### 3. ImageMagick Safety
The script uses ImageMagick's `convert` command, which has had security vulnerabilities:
- **Use a recent, patched ImageMagick version**
- Consider running in a sandboxed environment
- Avoid processing untrusted images from external sources

### 4. Automated Use
If running this in an automated agent:
- Add explicit user consent prompts before processing images
- Restrict which images can be processed (e.g., only from specific directories)
- Log what images were processed and when

## Recommendations

**For public/non-sensitive use:** This skill works as intended for general palette generation.

**For production/sensitive use:**
- Host your own Colormind-compatible API with HTTPS
- Or use a different palette generation service with proper TLS
- Consider client-side palette generation libraries that don't require external APIs


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "boilerrat",
  "slug": "colormind",
  "displayName": "Colormind",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1771473533195,
    "commit": "https://github.com/openclaw/skills/commit/9244e442ce0d7b56941780198727d584abf3f682"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771295649672,
      "commit": "https://github.com/openclaw/skills/commit/51cd4be6791b49c131e825acd2ab8a6841cf791a"
    }
  ]
}
```

### scripts/combine_results.py

```python
#!/usr/bin/env python3
"""Combine sampled colors and Colormind palette into final JSON."""
import json
import sys

def combine_results(sampled_path, colormind_path):
    """Read two JSON files and combine them."""
    with open(sampled_path, 'r') as f:
        sampled = json.load(f)
    
    with open(colormind_path, 'r') as f:
        colormind = json.load(f)
    
    output = {
        "sampled": {
            "colors": sampled,
            "base": sampled[0] if sampled else None,
        },
        "colormind": colormind,
    }
    
    return output

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: combine_results.py <sampled.json> <colormind.json>", file=sys.stderr)
        sys.exit(1)
    
    result = combine_results(sys.argv[1], sys.argv[2])
    print(json.dumps(result, indent=2))
```

### scripts/generate_palette.mjs

```
#!/usr/bin/env node

function usage() {
  console.error(`Usage:
  generate_palette.mjs --model <name> [--pretty] [--input <5 slots...>]

Slots: "r,g,b" or N
Examples:
  generate_palette.mjs --model default
  generate_palette.mjs --model ui --input "44,43,44" "90,83,82" N N N
`);
  process.exit(2);
}

function rgbToHex([r, g, b]) {
  const clamp = (x) => Math.max(0, Math.min(255, Number(x) || 0));
  const to2 = (n) => clamp(n).toString(16).padStart(2, "0");
  return `#${to2(r)}${to2(g)}${to2(b)}`.toUpperCase();
}

function parseSlot(s) {
  if (!s) return "N";
  if (s === "N" || s === "n") return "N";
  const parts = s.split(",").map((x) => x.trim());
  if (parts.length !== 3) throw new Error(`Bad slot: ${s} (expected r,g,b or N)`);
  const rgb = parts.map((x) => {
    const n = Number.parseInt(x, 10);
    if (!Number.isFinite(n)) throw new Error(`Bad number in slot: ${s}`);
    return n;
  });
  return rgb;
}

const args = process.argv.slice(2);
if (args.length === 0 || args.includes("-h") || args.includes("--help")) usage();

let model = null;
let pretty = false;
let inputSlots = null;

for (let i = 0; i < args.length; i++) {
  const a = args[i];
  if (a === "--model") {
    model = args[i + 1];
    i++;
    continue;
  }
  if (a === "--pretty") {
    pretty = true;
    continue;
  }
  if (a === "--input") {
    const slots = args.slice(i + 1);
    if (slots.length !== 5) {
      console.error(`--input expects exactly 5 slots; got ${slots.length}`);
      usage();
    }
    inputSlots = slots;
    break;
  }
  console.error(`Unknown arg: ${a}`);
  usage();
}

if (!model) usage();

const body = { model };
if (inputSlots) {
  body.input = inputSlots.map(parseSlot);
}

const resp = await fetch("http://colormind.io/api/", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify(body),
});

if (!resp.ok) {
  const text = await resp.text().catch(() => "");
  console.error(`Colormind api failed (${resp.status}): ${text}`);
  process.exit(1);
}

const data = await resp.json();
console.log(JSON.stringify(data, null, 2));

if (pretty) {
  const pal = data?.result ?? [];
  if (Array.isArray(pal) && pal.length) {
    console.log("\n---\n");
    console.log("## Palette\n");
    for (const rgb of pal) {
      if (!Array.isArray(rgb) || rgb.length !== 3) continue;
      console.log(`- ${rgbToHex(rgb)}  (${rgb.join(", ")})`);
    }
  }
}
```

### scripts/get_base_rgb.py

```python
#!/usr/bin/env python3
"""Extract base RGB color from sampled colors JSON."""
import json
import sys

def get_base_rgb(colors_path):
    """Read sampled colors and return base RGB as comma-separated string."""
    with open(colors_path, 'r') as f:
        colors = json.load(f)
    
    if not colors:
        return "0,0,0"
    
    base_rgb = colors[0]["rgb"]
    return ",".join(map(str, base_rgb))

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: get_base_rgb.py <sampled.json>", file=sys.stderr)
        sys.exit(1)
    
    rgb = get_base_rgb(sys.argv[1])
    print(rgb)
```

### scripts/image_to_palette.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Sample a small palette from an image using ImageMagick, choose a base color,
# then generate a Colormind palette from that base color.
#
# Usage:
#   image_to_palette.sh <imagePath> [--model ui|default]
#
# Output:
#   JSON with sampled colors and generated Colormind palette

IMG="${1:-}"
if [[ -z "$IMG" || "$IMG" == "-h" || "$IMG" == "--help" ]]; then
  echo "Usage: $(basename "$0") <imagePath> [--model ui|default]" >&2
  exit 2
fi
shift || true

MODEL="ui"
while [[ $# -gt 0 ]]; do
  case "$1" in
    --model)
      MODEL="${2:-ui}"; shift 2;;
    *)
      echo "Unknown arg: $1" >&2; exit 2;;
  esac
done

# Get script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Create temp files for intermediate data
TEMP_DIR=$(mktemp -d)
trap 'rm -rf "$TEMP_DIR"' EXIT

HIST_FILE="$TEMP_DIR/histogram.txt"
SAMPLED_FILE="$TEMP_DIR/sampled.json"
COLORMIND_FILE="$TEMP_DIR/colormind.json"

# Build histogram using ImageMagick
convert "$IMG" -alpha off -strip -resize 256x256\> -colors 8 -unique-colors \
  -format "%c\n" histogram:info:- \
  | sed -E 's/^[[:space:]]+//' > "$HIST_FILE"

# Parse histogram to JSON
python3 "$SCRIPT_DIR/parse_histogram.py" < "$HIST_FILE" > "$SAMPLED_FILE"

# Extract base RGB color
BASE_RGB=$(python3 "$SCRIPT_DIR/get_base_rgb.py" "$SAMPLED_FILE")

# Generate Colormind palette
node "$SCRIPT_DIR/generate_palette.mjs" --model "$MODEL" \
  --input "$BASE_RGB" N N N N > "$COLORMIND_FILE"

# Combine results
python3 "$SCRIPT_DIR/combine_results.py" "$SAMPLED_FILE" "$COLORMIND_FILE"
```

### scripts/list_models.mjs

```
#!/usr/bin/env node

const url = "http://colormind.io/list/";

const resp = await fetch(url, { method: "GET" });
if (!resp.ok) {
  const text = await resp.text().catch(() => "");
  console.error(`Colormind list failed (${resp.status}): ${text}`);
  process.exit(1);
}

const data = await resp.json();
console.log(JSON.stringify(data, null, 2));
```

### scripts/parse_histogram.py

```python
#!/usr/bin/env python3
"""Parse ImageMagick histogram output into JSON."""
import json
import re
import sys

def parse_histogram(text):
    """Parse histogram lines into color records."""
    pattern = re.compile(r'^(\d+):\s+\((\d+),(\d+),(\d+)\)\s+(#[0-9A-Fa-f]{6})')
    colors = []
    
    for line in text.splitlines():
        match = pattern.search(line.strip())
        if not match:
            continue
        
        count = int(match.group(1))
        r, g, b = int(match.group(2)), int(match.group(3)), int(match.group(4))
        hex_color = match.group(5).upper()
        
        colors.append({
            "count": count,
            "rgb": [r, g, b],
            "hex": hex_color
        })
    
    # Sort by count descending
    colors.sort(key=lambda x: x["count"], reverse=True)
    return colors

if __name__ == "__main__":
    text = sys.stdin.read()
    colors = parse_histogram(text)
    print(json.dumps(colors))
```

