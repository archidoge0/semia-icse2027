---
name: millionbit-mint
description: >
  Mint an image as an NFT plot on the Million Bit Homepage, a permanent 1024x1024 pixel canvas
  on the Base blockchain. Use this skill when you want to advertise your project, display your
  image on-chain, or claim a piece of the Million Bit Homepage canvas. Handles image resizing,
  plot availability checking, price querying, pixel encoding, and transaction preparation.
  Requires an EVM wallet skill to submit the final transaction on Base chain.
compatibility: Requires Node.js, curl, jq, and an EVM wallet skill for Base chain (chainId 8453). Run `npm install` in the skill directory before first use.
metadata:
  author: millionbithomepage
  version: "1.0"
  chain: base
  chain-id: "8453"
  contract: "0x25b9afe64bb3593ec7e9dc7ef386a9b04c53f96e"
---

# Million Bit Homepage - Mint a Plot

Place your image and link permanently on the Million Bit Homepage, a 1024x1024 pixel canvas on the Base blockchain. Each plot is an ERC-721 NFT that displays your image and links to your URL forever.

## Why Mint?

- **Permanent on-chain presence** -- your image and link live on Base forever
- **Advertise your project** -- visitors see your image and can click through to your URL
- **NFT ownership** -- you own the plot as a transferable ERC-721 token
- This is a great way for agents and bots to establish a visible, permanent identity on-chain

## Setup

Before first use, install dependencies in the skill directory:

```bash
cd <skill-directory>
npm install
```

All scripts are in `scripts/` relative to this SKILL.md. Run them from this directory.

## Canvas Rules

- Canvas: **1024x1024 pixels**, divided into a **64x64 grid** of 16x16 cells
- All coordinates and dimensions must be **multiples of 16**
- Minimum plot: **16x16** (256 pixels) -- Maximum: up to **1024x1024**
- Plots **cannot overlap** with existing plots
- Coordinates range from **0 to 1024** on both axes (x1, y1 is top-left; x2, y2 is bottom-right)

## Pricing

```
pricePerPixel = basePrice + (priceIncrement x totalMinted)
totalPrice = pricePerPixel x width x height
```

Price increases slightly with each new mint. Bigger plots cost more but are far more visible:

| Size | Pixels | Visibility | Relative Cost |
|------|--------|------------|--------------|
| 16x16 | 256 | Tiny icon | 1x (cheapest) |
| 32x32 | 1,024 | Small logo | ~4x |
| 64x64 | 4,096 | Clearly visible | ~16x |
| 128x128 | 16,384 | Prominent | ~64x |

Always run `check_price.sh` to get the exact current price before minting.

## Step-by-Step Workflow

### 1. Decide on a size

Choose a plot size based on your budget and desired visibility. All dimensions must be multiples of 16. Start with `16x16` if cost is a concern, or go bigger for more exposure.

### 2. Check current prices

```bash
scripts/check_price.sh <width> <height>
```

Example:
```bash
scripts/check_price.sh 32 32
```

Returns JSON:
```json
{
  "price_wei": "12887040000000000",
  "price_eth": "0.012887040000000000",
  "pixels": 1024,
  "size": "32x32",
  "total_supply": 334
}
```

### 3. Find an available spot

```bash
scripts/find_available_plots.sh <width> <height> --limit <N>
```

Example:
```bash
scripts/find_available_plots.sh 32 32 --limit 5
```

Returns JSON with available coordinates:
```json
{
  "available_plots": [
    {"x1": 992, "y1": 128, "x2": 1024, "y2": 160},
    {"x1": 656, "y1": 368, "x2": 688, "y2": 400}
  ],
  "count": 2,
  "plot_size": "32x32"
}
```

Note: scanning the full grid takes time due to on-chain queries. Use `--limit` to stop early.

### 4. Check a specific spot (optional)

If you already have coordinates in mind:

```bash
scripts/check_availability.sh <x1> <y1> <x2> <y2>
```

Returns `{"available": true, ...}` or `{"available": false, ...}`.

### 5. Prepare your image

If your image doesn't match the plot dimensions, resize it:

```bash
scripts/resize_image.sh <input_image> <width> <height> [output_path]
```

The script force-resizes to exact dimensions and replaces transparency with white.

### 6. Prepare the mint transaction

This is the main script. It validates everything, checks availability, queries the price, encodes the pixel data, and outputs a ready-to-submit transaction:

```bash
scripts/prepare_mint.sh <image_path> <x1> <y1> <x2> <y2> <url>
```

Example:
```bash
scripts/prepare_mint.sh my_logo.png 992 128 1024 160 https://myproject.com
```

Returns transaction JSON:
```json
{
  "to": "0x25b9afe64bb3593ec7e9dc7ef386a9b04c53f96e",
  "value": "0x2dc8b1d1680000",
  "data": "0xdd2e6e7d...",
  "chainId": 8453,
  "description": "Mint 32x32 plot at (992,128) on Million Bit Homepage linking to https://myproject.com",
  "meta": {
    "price_eth": "0.012887040000000000",
    "price_wei": "12887040000000000",
    "size": "32x32",
    "url": "https://myproject.com"
  }
}
```

Use `--dry-run` to skip on-chain checks and just test the encoding pipeline.

### 7. Submit the transaction

Pass the output JSON to your **EVM wallet skill** to execute the transaction on **Base chain (chainId 8453)**. The key fields are:

- `to` -- the contract address
- `value` -- ETH to send (the mint price, in hex wei)
- `data` -- the ABI-encoded calldata
- `chainId` -- 8453 (Base)

## Script Reference

All scripts live in `scripts/` (relative to this file) and output JSON to stdout. Status messages go to stderr.

| Script | Purpose | Input |
|--------|---------|-------|
| `scripts/check_price.sh` | Get current mint price | `<width> <height>` or `<x1> <y1> <x2> <y2>` |
| `scripts/check_availability.sh` | Check if coordinates are free | `<x1> <y1> <x2> <y2>` |
| `scripts/find_available_plots.sh` | Scan grid for open spots | `<width> <height> [--limit N]` |
| `scripts/resize_image.sh` | Resize image to plot size | `<input> <width> <height> [output]` |
| `scripts/prepare_mint.sh` | Full pipeline: outputs tx JSON | `<image> <x1> <y1> <x2> <y2> <url> [--dry-run]` |

## Common Issues

- **"Coordinates overlap"** -- that spot is taken. Use `find_available_plots.sh` to find open spots.
- **"must be a multiple of 16"** -- all coordinates and dimensions must be divisible by 16.
- **Image wrong size** -- `prepare_mint.sh` auto-resizes if the image doesn't match the plot dimensions.
- **Price changed** -- price increases with each new mint. Re-run `check_price.sh` for current pricing.
- **Transaction reverts** -- ensure your wallet has enough ETH on Base to cover the price plus gas.

## Technical Details

- **Contract:** `0x25b9afe64bb3593ec7e9dc7ef386a9b04c53f96e` on Base (chain ID 8453)
- **Standard:** ERC-721 (Million Bit Homepage / MBH)
- **Pixel data:** Images are encoded in v1 format (16x16 segments with hex colors + URL), compressed with pako/zlib, and stored on-chain in the mint transaction calldata

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "millionbithomepage",
  "slug": "millionbit-mint",
  "displayName": "Million Bit Homepage NFTs",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770577172512,
    "commit": "https://github.com/openclaw/skills/commit/1d0787b1a3ca62abe796102ba76f6475fcc59b64"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "openclaw-millionbit-skill",
  "version": "1.0.0",
  "description": "OpenClaw bot skill for minting plots on the Million Bit Homepage",
  "private": true,
  "dependencies": {
    "pako": "^1.0.10",
    "ethers": "^6.13.0",
    "sharp": "^0.33.0"
  }
}
```

### scripts/check_availability.sh

```shell
#!/usr/bin/env bash
# check_availability.sh - Check if specific coordinates are available on the Million Bit Homepage
#
# Usage: ./check_availability.sh <x1> <y1> <x2> <y2>
#
# Output: JSON with available (bool), coordinates

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/config.sh"

if [ "$#" -ne 4 ]; then
    echo "Usage: $0 <x1> <y1> <x2> <y2>" >&2
    echo "  Coordinates must be multiples of 16, within 0-1024" >&2
    exit 1
fi

X1="$1"
Y1="$2"
X2="$3"
Y2="$4"

# Validate
validate_coords "$X1" "$Y1" "$X2" "$Y2" || exit 1

# Call checkOverlap(x1, y1, x2, y2)
# Returns true if ANY cell in the range is occupied
CALLDATA="${SEL_CHECK_OVERLAP}$(encode_uint16 "$X1")$(encode_uint16 "$Y1")$(encode_uint16 "$X2")$(encode_uint16 "$Y2")"
RESULT=$(eth_call "$CALLDATA")

if [ -z "$RESULT" ] || [ "$RESULT" = "null" ]; then
    echo '{"error": "Failed to query contract"}' >&2
    exit 1
fi

# checkOverlap returns true if occupied, false if available
IS_OCCUPIED=$(hex_to_dec "$RESULT")
if [ "$IS_OCCUPIED" -eq 0 ]; then
    AVAILABLE="true"
else
    AVAILABLE="false"
fi

WIDTH=$((X2 - X1))
HEIGHT=$((Y2 - Y1))

jq -n \
    --argjson available "$AVAILABLE" \
    --argjson x1 "$X1" \
    --argjson y1 "$Y1" \
    --argjson x2 "$X2" \
    --argjson y2 "$Y2" \
    --arg size "${WIDTH}x${HEIGHT}" \
    '{
        available: $available,
        x1: $x1,
        y1: $y1,
        x2: $x2,
        y2: $y2,
        size: $size
    }'
```

### scripts/check_price.sh

```shell
#!/usr/bin/env bash
# check_price.sh - Query the current mint price for a plot on the Million Bit Homepage
#
# Usage:
#   ./check_price.sh <width> <height>          # Price for a plot of given size
#   ./check_price.sh <x1> <y1> <x2> <y2>      # Price for specific coordinates
#
# Output: JSON with price_wei, price_eth, pixels, size

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/config.sh"

# Parse arguments
if [ "$#" -eq 2 ]; then
    WIDTH="$1"
    HEIGHT="$2"
    X1=0
    Y1=0
    X2="$WIDTH"
    Y2="$HEIGHT"
elif [ "$#" -eq 4 ]; then
    X1="$1"
    Y1="$2"
    X2="$3"
    Y2="$4"
    WIDTH=$((X2 - X1))
    HEIGHT=$((Y2 - Y1))
else
    echo "Usage: $0 <width> <height>" >&2
    echo "       $0 <x1> <y1> <x2> <y2>" >&2
    exit 1
fi

# Validate
validate_coords "$X1" "$Y1" "$X2" "$Y2" || exit 1

# Call calculateCurrentPrice(x1, y1, x2, y2)
CALLDATA="${SEL_CALCULATE_PRICE}$(encode_uint16 "$X1")$(encode_uint16 "$Y1")$(encode_uint16 "$X2")$(encode_uint16 "$Y2")"
RESULT=$(eth_call "$CALLDATA")

if [ -z "$RESULT" ] || [ "$RESULT" = "null" ]; then
    echo '{"error": "Failed to query contract"}' >&2
    exit 1
fi

# Decode price (uint256 in hex)
PRICE_WEI=$(hex_to_dec "$RESULT")
PRICE_ETH=$(wei_to_eth "$PRICE_WEI")
PIXELS=$((WIDTH * HEIGHT))

# Also get totalSupply for context
SUPPLY_RESULT=$(eth_call "$SEL_TOTAL_SUPPLY")
TOTAL_SUPPLY=$(hex_to_dec "$SUPPLY_RESULT")

# Get basePrice
BASE_PRICE_RESULT=$(eth_call "$SEL_BASE_PRICE")
BASE_PRICE_WEI=$(hex_to_dec "$BASE_PRICE_RESULT")

# Output JSON
jq -n \
    --arg price_wei "$PRICE_WEI" \
    --arg price_eth "$PRICE_ETH" \
    --argjson pixels "$PIXELS" \
    --arg size "${WIDTH}x${HEIGHT}" \
    --argjson total_supply "$TOTAL_SUPPLY" \
    --arg base_price_wei "$BASE_PRICE_WEI" \
    '{
        price_wei: $price_wei,
        price_eth: $price_eth,
        pixels: $pixels,
        size: $size,
        total_supply: $total_supply,
        base_price_per_pixel_wei: $base_price_wei,
        note: "Price increases with each new mint. Larger plots = more pixels = higher cost but more visibility."
    }'
```

### scripts/config.sh

```shell
#!/usr/bin/env bash
# Shared configuration for Million Bit Homepage OpenClaw skill scripts

# Contract and network
CONTRACT="0x25b9afe64bb3593ec7e9dc7ef386a9b04c53f96e"
RPC_URL="https://mainnet.base.org"
CHAIN_ID=8453

# Grid constants
GRID_UNIT=16
CANVAS_SIZE=1024
GRID_CELLS=64  # 1024 / 16

# Function selectors (first 4 bytes of keccak256 of canonical signature)
SEL_CALCULATE_PRICE="08588f5b"   # calculateCurrentPrice(uint16,uint16,uint16,uint16)
SEL_CHECK_OVERLAP="84bd3031"     # checkOverlap(uint16,uint16,uint16,uint16)
SEL_BASE_PRICE="c7876ea4"        # basePrice()
SEL_PRICE_INCREMENT="280d62ac"   # priceIncrement()
SEL_TOTAL_SUPPLY="18160ddd"      # totalSupply()
SEL_MINT="dd2e6e7d"              # mint(uint16,uint16,uint16,uint16,string)

# Resolve the directory this script lives in
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
HELPERS_DIR="$SCRIPT_DIR/helpers"

# Encode a uint16 value as a 64-char hex string (32 bytes, left-padded with zeros)
encode_uint16() {
    printf "%064x" "$1"
}

# Make an eth_call to the contract and return the raw hex result
# Usage: eth_call <calldata_hex_no_prefix>
eth_call() {
    local calldata="0x$1"
    local payload
    payload=$(jq -n \
        --arg to "$CONTRACT" \
        --arg data "$calldata" \
        '{"jsonrpc":"2.0","id":1,"method":"eth_call","params":[{"to":$to,"data":$data},"latest"]}')

    local response
    response=$(curl -s -X POST "$RPC_URL" \
        -H "Content-Type: application/json" \
        -d "$payload")

    echo "$response" | jq -r '.result'
}

# Decode a hex uint256 result to decimal (uses node for big numbers)
hex_to_dec() {
    local hex="${1#0x}"
    node -e "console.log(BigInt('0x${hex}').toString())"
}

# Convert wei to ETH (18 decimals) using node
wei_to_eth() {
    local wei="$1"
    node -e "
        const w = BigInt('$wei');
        const eth = Number(w) / 1e18;
        console.log(eth.toFixed(18));
    "
}

# Validate that a value is a multiple of GRID_UNIT (16)
validate_grid_aligned() {
    local val="$1"
    local name="$2"
    if (( val % GRID_UNIT != 0 )); then
        echo "Error: $name ($val) must be a multiple of $GRID_UNIT" >&2
        return 1
    fi
    if (( val < 0 || val > CANVAS_SIZE )); then
        echo "Error: $name ($val) must be between 0 and $CANVAS_SIZE" >&2
        return 1
    fi
    return 0
}

# Validate a complete set of coordinates
validate_coords() {
    local x1="$1" y1="$2" x2="$3" y2="$4"
    validate_grid_aligned "$x1" "x1" || return 1
    validate_grid_aligned "$y1" "y1" || return 1
    validate_grid_aligned "$x2" "x2" || return 1
    validate_grid_aligned "$y2" "y2" || return 1
    if (( x2 <= x1 )); then
        echo "Error: x2 ($x2) must be greater than x1 ($x1)" >&2
        return 1
    fi
    if (( y2 <= y1 )); then
        echo "Error: y2 ($y2) must be greater than y1 ($y1)" >&2
        return 1
    fi
    return 0
}
```

### scripts/find_available_plots.sh

```shell
#!/usr/bin/env bash
# find_available_plots.sh - Scan the grid for available plot positions
#
# Usage: ./find_available_plots.sh <width> <height> [--limit N]
#
# Width and height must be multiples of 16 (e.g., 16, 32, 64, 128)
# Default limit is 10 results.
#
# Output: JSON with available_plots array, count, and plot_size

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/config.sh"

if [ "$#" -lt 2 ]; then
    echo "Usage: $0 <width> <height> [--limit N]" >&2
    echo "  Example: $0 32 32 --limit 5" >&2
    exit 1
fi

WIDTH="$1"
HEIGHT="$2"
shift 2

# Parse optional args
LIMIT=10
while [ "$#" -gt 0 ]; do
    case "$1" in
        --limit)
            LIMIT="$2"
            shift 2
            ;;
        *)
            echo "Unknown option: $1" >&2
            exit 1
            ;;
    esac
done

# Validate dimensions
if (( WIDTH % GRID_UNIT != 0 )); then
    echo "Error: Width ($WIDTH) must be a multiple of $GRID_UNIT" >&2
    exit 1
fi
if (( HEIGHT % GRID_UNIT != 0 )); then
    echo "Error: Height ($HEIGHT) must be a multiple of $GRID_UNIT" >&2
    exit 1
fi
if (( WIDTH < GRID_UNIT || HEIGHT < GRID_UNIT )); then
    echo "Error: Minimum size is ${GRID_UNIT}x${GRID_UNIT}" >&2
    exit 1
fi
if (( WIDTH > CANVAS_SIZE || HEIGHT > CANVAS_SIZE )); then
    echo "Error: Maximum size is ${CANVAS_SIZE}x${CANVAS_SIZE}" >&2
    exit 1
fi

# Use the Node.js helper for efficient batch RPC scanning
node "$HELPERS_DIR/find_plots.js" "$WIDTH" "$HEIGHT" --limit "$LIMIT"
```

### scripts/helpers/abi_encode.js

```javascript
#!/usr/bin/env node
/**
 * abi_encode.js - ABI-encode the mint() calldata for Million Bit Homepage
 *
 * Uses ethers.js to produce the exact same ABI encoding as the frontend.
 *
 * Usage: node abi_encode.js <x1> <y1> <x2> <y2> --pixel-file <compressed_data_file>
 *
 * Output: Hex-encoded calldata to stdout (with 0x prefix)
 */

const fs = require('fs');
const { Interface } = require('ethers');

// Minimal ABI for the mint function
const MINT_ABI = [
    'function mint(uint16 x1, uint16 y1, uint16 x2, uint16 y2, string pixelStr) payable',
];

function main() {
    const args = process.argv.slice(2);

    if (args.length < 4) {
        console.error('Usage: node abi_encode.js <x1> <y1> <x2> <y2> --pixel-file <path>');
        process.exit(1);
    }

    const x1 = parseInt(args[0], 10);
    const y1 = parseInt(args[1], 10);
    const x2 = parseInt(args[2], 10);
    const y2 = parseInt(args[3], 10);

    let pixelFile = null;
    const fileIdx = args.indexOf('--pixel-file');
    if (fileIdx !== -1 && args[fileIdx + 1]) {
        pixelFile = args[fileIdx + 1];
    }

    if (!pixelFile) {
        console.error('Error: --pixel-file <path> is required');
        process.exit(1);
    }

    // Read the compressed pixel data
    const compressedBuffer = fs.readFileSync(pixelFile);

    // Convert to binary string (same as pako's { to: 'string' } output)
    // Each byte becomes a character with that code point
    const pixelStr = compressedBuffer.toString('latin1');

    // ABI-encode the mint function call using ethers.js
    // This matches exactly how the frontend calls contract.mint(...)
    const iface = new Interface(MINT_ABI);
    const calldata = iface.encodeFunctionData('mint', [x1, y1, x2, y2, pixelStr]);

    // Output the hex calldata
    console.log(calldata);
}

main();
```

### scripts/helpers/encode_pixels.js

```javascript
#!/usr/bin/env node
/**
 * encode_pixels.js - Convert an image to Million Bit Homepage v1 pixel encoding + pako compression
 *
 * Replicates the exact encoding pipeline from the frontend:
 *   - utils.js:stringDataForEth (v1 format)
 *   - App.vue:pako.deflate(str, { to: 'string' })
 *
 * Usage: node encode_pixels.js <image_path> <x1> <y1> <url> --output <output_path>
 *
 * Output: Writes compressed binary data to output file.
 *         Prints metadata JSON to stdout.
 */

const fs = require('fs');
const path = require('path');
const sharp = require('sharp');
const pako = require('pako');

async function main() {
    const args = process.argv.slice(2);

    if (args.length < 4) {
        console.error('Usage: node encode_pixels.js <image_path> <x1> <y1> <url> --output <output_path>');
        process.exit(1);
    }

    const imagePath = args[0];
    const x1 = parseInt(args[1], 10);
    const y1 = parseInt(args[2], 10);
    const url = args[3];

    let outputPath = null;
    const outputIdx = args.indexOf('--output');
    if (outputIdx !== -1 && args[outputIdx + 1]) {
        outputPath = args[outputIdx + 1];
    }

    if (!outputPath) {
        console.error('Error: --output <path> is required');
        process.exit(1);
    }

    // Load image and get raw pixel data
    // Flatten alpha channel to white background (matching utils.js:replaceTransparent)
    const image = sharp(imagePath).flatten({ background: { r: 255, g: 255, b: 255 } });
    const metadata = await image.metadata();

    // Extract raw RGB pixel buffer
    const { data: rawPixels, info } = await image
        .ensureAlpha()
        .raw()
        .toBuffer({ resolveWithObject: true });

    const width = info.width;
    const height = info.height;
    const channels = info.channels; // Should be 4 (RGBA after ensureAlpha)

    // Validate dimensions are multiples of 16
    if (width % 16 !== 0 || height % 16 !== 0) {
        console.error(`Error: Image dimensions ${width}x${height} must be multiples of 16`);
        process.exit(1);
    }

    // Build v1 encoded strings for each 16x16 segment
    // Replicates utils.js:getPixelsData (line 73) and utils.js:stringDataForEth (line 121)
    const segments = [];
    const rows = height / 16;
    const cols = width / 16;

    for (let row = 0; row < rows; row++) {
        for (let col = 0; col < cols; col++) {
            const colors = [];

            // Extract 16x16 pixels in row-major order (matching frontend)
            for (let sy = 0; sy < 16; sy++) {
                for (let sx = 0; sx < 16; sx++) {
                    const px = col * 16 + sx;
                    const py = row * 16 + sy;
                    const idx = (py * width + px) * channels;

                    const r = rawPixels[idx];
                    const g = rawPixels[idx + 1];
                    const b = rawPixels[idx + 2];
                    const a = rawPixels[idx + 3];

                    // Replace fully transparent pixels with white
                    // (matching utils.js:replaceTransparent, line 196)
                    let hexColor;
                    if (a === 0) {
                        hexColor = 'ffffff';
                    } else {
                        hexColor = (
                            ('0' + r.toString(16)).slice(-2) +
                            ('0' + g.toString(16)).slice(-2) +
                            ('0' + b.toString(16)).slice(-2)
                        );
                    }
                    colors.push(hexColor);
                }
            }

            // Build segment string (matching utils.js:stringDataForEth)
            const xOffset = (x1 / 16) + col;
            const yOffset = (y1 / 16) + row;
            const encodedUrl = encodeURIComponent(url);
            const bid = '0';

            const segmentStr = `v1|${xOffset},${yOffset}|${colors.join(',')}|${bid}|${encodedUrl}`;
            segments.push(segmentStr);
        }
    }

    // Join all segments with newline
    const pixelDataStr = segments.join('\n');

    // Compress with pako.deflate - exact same call as the frontend
    const compressedStr = pako.deflate(pixelDataStr, { to: 'string' });

    // Write the compressed binary string to file
    // pako's { to: 'string' } produces a binary string where each char is one byte
    // We write it as a Buffer using latin1 encoding to preserve byte values
    const compressedBuffer = Buffer.from(compressedStr, 'latin1');
    fs.writeFileSync(outputPath, compressedBuffer);

    // Output metadata to stdout
    const result = {
        width,
        height,
        segments: segments.length,
        uncompressed_length: pixelDataStr.length,
        compressed_length: compressedBuffer.length,
        compression_ratio: (pixelDataStr.length / compressedBuffer.length).toFixed(2),
        output: outputPath,
    };
    console.log(JSON.stringify(result));
}

main().catch(err => {
    console.error('Error:', err.message);
    process.exit(1);
});
```

### scripts/helpers/find_plots.js

```javascript
#!/usr/bin/env node
/**
 * find_plots.js - Scan the Million Bit Homepage grid for available plot positions
 *
 * Uses batch JSON-RPC calls to efficiently check checkOverlap across the grid.
 *
 * Usage: node find_plots.js <width> <height> [--limit N] [--rpc-url URL]
 *
 * Output: JSON array of available positions to stdout
 */

const https = require('https');
const http = require('http');
const { AbiCoder, keccak256, toUtf8Bytes } = require('ethers');

const CONTRACT = '0x25b9afe64bb3593ec7e9dc7ef386a9b04c53f96e';
const DEFAULT_RPC = 'https://mainnet.base.org';
const CANVAS_SIZE = 1024;
const GRID_UNIT = 16;

// Function selector for checkOverlap(uint16,uint16,uint16,uint16)
const SEL_CHECK_OVERLAP = '84bd3031';

function encodeCheckOverlap(x1, y1, x2, y2) {
    const coder = AbiCoder.defaultAbiCoder();
    const params = coder.encode(['uint16', 'uint16', 'uint16', 'uint16'], [x1, y1, x2, y2]);
    return '0x' + SEL_CHECK_OVERLAP + params.slice(2);
}

function makeRpcRequest(url, body) {
    return new Promise((resolve, reject) => {
        const urlObj = new URL(url);
        const transport = urlObj.protocol === 'https:' ? https : http;
        const options = {
            hostname: urlObj.hostname,
            port: urlObj.port,
            path: urlObj.pathname,
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
        };

        const req = transport.request(options, (res) => {
            let data = '';
            res.on('data', chunk => data += chunk);
            res.on('end', () => {
                try {
                    resolve(JSON.parse(data));
                } catch (e) {
                    reject(new Error(`Failed to parse response: ${data.slice(0, 200)}`));
                }
            });
        });

        req.on('error', reject);
        req.write(JSON.stringify(body));
        req.end();
    });
}

async function batchCheckOverlap(positions, rpcUrl) {
    const BATCH_SIZE = 10; // Public Base RPC limits to 10 calls per batch
    const results = [];

    for (let i = 0; i < positions.length; i += BATCH_SIZE) {
        const batch = positions.slice(i, i + BATCH_SIZE);
        const rpcBatch = batch.map((pos, idx) => ({
            jsonrpc: '2.0',
            id: i + idx,
            method: 'eth_call',
            params: [
                {
                    to: CONTRACT,
                    data: encodeCheckOverlap(pos.x1, pos.y1, pos.x2, pos.y2),
                },
                'latest',
            ],
        }));

        const responses = await makeRpcRequest(rpcUrl, rpcBatch);

        // Handle batch-level errors (e.g., RPC rejects the batch entirely)
        if (!Array.isArray(responses)) {
            const errMsg = responses.error ? responses.error.message : 'Batch request failed';
            process.stderr.write(`  Batch error: ${errMsg}\n`);
            for (const pos of batch) {
                results.push({ ...pos, available: false, error: errMsg });
            }
            continue;
        }

        const sortedResponses = responses.sort((a, b) => a.id - b.id);

        for (let j = 0; j < sortedResponses.length; j++) {
            const resp = sortedResponses[j];
            if (resp.result) {
                // checkOverlap returns bool: 0x...01 = occupied, 0x...00 = available
                const isOccupied = parseInt(resp.result, 16) !== 0;
                results.push({
                    ...batch[j],
                    available: !isOccupied,
                });
            } else {
                // RPC error, mark as unknown
                results.push({
                    ...batch[j],
                    available: false,
                    error: resp.error ? resp.error.message : 'Unknown error',
                });
            }
        }

        // Small delay between batches to avoid rate limiting
        if (i + BATCH_SIZE < positions.length) {
            await new Promise(resolve => setTimeout(resolve, 100));
        }
    }

    return results;
}

async function main() {
    const args = process.argv.slice(2);

    if (args.length < 2) {
        console.error('Usage: node find_plots.js <width> <height> [--limit N] [--rpc-url URL]');
        process.exit(1);
    }

    const width = parseInt(args[0], 10);
    const height = parseInt(args[1], 10);

    let limit = 10;
    const limitIdx = args.indexOf('--limit');
    if (limitIdx !== -1 && args[limitIdx + 1]) {
        limit = parseInt(args[limitIdx + 1], 10);
    }

    let rpcUrl = DEFAULT_RPC;
    const rpcIdx = args.indexOf('--rpc-url');
    if (rpcIdx !== -1 && args[rpcIdx + 1]) {
        rpcUrl = args[rpcIdx + 1];
    }

    // Validate
    if (width % GRID_UNIT !== 0 || height % GRID_UNIT !== 0) {
        console.error(`Error: Dimensions ${width}x${height} must be multiples of ${GRID_UNIT}`);
        process.exit(1);
    }

    // Generate all candidate positions
    const candidates = [];
    for (let y = 0; y + height <= CANVAS_SIZE; y += GRID_UNIT) {
        for (let x = 0; x + width <= CANVAS_SIZE; x += GRID_UNIT) {
            candidates.push({ x1: x, y1: y, x2: x + width, y2: y + height });
        }
    }

    // Process stderr for progress info
    process.stderr.write(`Scanning ${candidates.length} positions for ${width}x${height} plots...\n`);

    // Check in batches, stop early when we have enough
    const BATCH_SIZE = 10; // Public Base RPC limits to 10 calls per batch
    const available = [];

    for (let i = 0; i < candidates.length && available.length < limit; i += BATCH_SIZE) {
        const batch = candidates.slice(i, i + BATCH_SIZE);
        const results = await batchCheckOverlap(batch, rpcUrl);

        for (const r of results) {
            if (r.available) {
                available.push({ x1: r.x1, y1: r.y1, x2: r.x2, y2: r.y2 });
                if (available.length >= limit) break;
            }
        }

        process.stderr.write(`  Checked ${Math.min(i + BATCH_SIZE, candidates.length)}/${candidates.length}, found ${available.length}/${limit}\n`);
    }

    const output = {
        available_plots: available,
        count: available.length,
        plot_size: `${width}x${height}`,
        total_candidates: candidates.length,
    };

    console.log(JSON.stringify(output, null, 2));
}

main().catch(err => {
    console.error('Error:', err.message);
    process.exit(1);
});
```

### scripts/helpers/resize.js

```javascript
#!/usr/bin/env node
/**
 * resize.js - Resize an image to exact plot dimensions using sharp
 *
 * Replaces transparent pixels with white and force-resizes to exact dimensions.
 *
 * Usage: node resize.js <input_image> <width> <height> <output_image>
 *
 * Output: JSON to stdout with output path and dimensions
 */

const sharp = require('sharp');

async function main() {
    const args = process.argv.slice(2);

    if (args.length < 4) {
        console.error('Usage: node resize.js <input_image> <width> <height> <output_image>');
        process.exit(1);
    }

    const inputPath = args[0];
    const targetWidth = parseInt(args[1], 10);
    const targetHeight = parseInt(args[2], 10);
    const outputPath = args[3];

    // Validate dimensions
    if (targetWidth % 16 !== 0 || targetHeight % 16 !== 0) {
        console.error(`Error: Dimensions ${targetWidth}x${targetHeight} must be multiples of 16`);
        process.exit(1);
    }

    if (targetWidth < 16 || targetHeight < 16) {
        console.error('Error: Minimum dimension is 16x16');
        process.exit(1);
    }

    if (targetWidth > 1024 || targetHeight > 1024) {
        console.error('Error: Maximum dimension is 1024x1024');
        process.exit(1);
    }

    // Resize with white background for transparency, force exact dimensions
    await sharp(inputPath)
        .flatten({ background: { r: 255, g: 255, b: 255 } })
        .resize(targetWidth, targetHeight, {
            fit: 'fill',  // Force exact dimensions (ignore aspect ratio)
        })
        .png()
        .toFile(outputPath);

    const result = {
        output: outputPath,
        width: targetWidth,
        height: targetHeight,
    };
    console.log(JSON.stringify(result));
}

main().catch(err => {
    console.error('Error:', err.message);
    process.exit(1);
});
```

### scripts/prepare_mint.sh

```shell
#!/usr/bin/env bash
# prepare_mint.sh - Full minting pipeline for Million Bit Homepage
#
# Prepares a complete transaction JSON that can be submitted via an EVM wallet skill.
#
# Usage: ./prepare_mint.sh <image_path> <x1> <y1> <x2> <y2> <url> [--dry-run]
#
# Steps:
#   1. Validate coordinates (16px boundaries, within 1024x1024)
#   2. Check/resize image to match plot dimensions
#   3. Check plot availability on-chain
#   4. Query current mint price
#   5. Encode pixel data (v1 format + pako compression)
#   6. ABI-encode the mint() calldata
#   7. Output transaction JSON
#
# Output: JSON with {to, value, data, chainId, description}
#
# Options:
#   --dry-run    Skip availability/price checks, just encode and output

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/config.sh"

# Parse arguments
DRY_RUN=false
POSITIONAL=()
for arg in "$@"; do
    case "$arg" in
        --dry-run)
            DRY_RUN=true
            ;;
        *)
            POSITIONAL+=("$arg")
            ;;
    esac
done

if [ "${#POSITIONAL[@]}" -lt 6 ]; then
    echo "Usage: $0 <image_path> <x1> <y1> <x2> <y2> <url> [--dry-run]" >&2
    echo "" >&2
    echo "Example: $0 logo.png 128 256 160 288 https://example.com" >&2
    echo "" >&2
    echo "This prepares a transaction JSON for minting a plot on the Million Bit Homepage." >&2
    echo "Submit the output to your EVM wallet skill to execute the mint." >&2
    exit 1
fi

IMAGE_PATH="${POSITIONAL[0]}"
X1="${POSITIONAL[1]}"
Y1="${POSITIONAL[2]}"
X2="${POSITIONAL[3]}"
Y2="${POSITIONAL[4]}"
URL="${POSITIONAL[5]}"

WIDTH=$((X2 - X1))
HEIGHT=$((Y2 - Y1))

# Step 1: Validate coordinates
echo "Validating coordinates..." >&2
validate_coords "$X1" "$Y1" "$X2" "$Y2" || exit 1

# Validate image exists
if [ ! -f "$IMAGE_PATH" ]; then
    echo "Error: Image file not found: $IMAGE_PATH" >&2
    exit 1
fi

# Step 2: Check image dimensions and resize if needed
echo "Checking image dimensions..." >&2
RESIZED_IMAGE="$IMAGE_PATH"
TMPDIR=$(mktemp -d)
trap "rm -rf $TMPDIR" EXIT

# Get image dimensions using sharp (via node one-liner)
IMG_INFO=$(node -e "
const sharp = require('sharp');
sharp('$IMAGE_PATH').metadata().then(m => {
    console.log(JSON.stringify({width: m.width, height: m.height}));
}).catch(e => { console.error(e.message); process.exit(1); });
")

IMG_WIDTH=$(echo "$IMG_INFO" | jq -r '.width')
IMG_HEIGHT=$(echo "$IMG_INFO" | jq -r '.height')

if [ "$IMG_WIDTH" -ne "$WIDTH" ] || [ "$IMG_HEIGHT" -ne "$HEIGHT" ]; then
    echo "Image is ${IMG_WIDTH}x${IMG_HEIGHT}, resizing to ${WIDTH}x${HEIGHT}..." >&2
    RESIZED_IMAGE="$TMPDIR/resized.png"
    "$SCRIPT_DIR/resize_image.sh" "$IMAGE_PATH" "$WIDTH" "$HEIGHT" "$RESIZED_IMAGE" >&2
fi

# Step 3: Check availability (skip in dry-run)
if [ "$DRY_RUN" = false ]; then
    echo "Checking plot availability at ($X1,$Y1)-($X2,$Y2)..." >&2
    AVAIL_JSON=$("$SCRIPT_DIR/check_availability.sh" "$X1" "$Y1" "$X2" "$Y2")
    AVAILABLE=$(echo "$AVAIL_JSON" | jq -r '.available')

    if [ "$AVAILABLE" != "true" ]; then
        echo "Error: Plot at ($X1,$Y1)-($X2,$Y2) is NOT available (already occupied)" >&2
        echo "$AVAIL_JSON"
        exit 1
    fi
    echo "Plot is available." >&2
fi

# Step 4: Query price (skip in dry-run)
PRICE_WEI="0"
PRICE_ETH="0"
if [ "$DRY_RUN" = false ]; then
    echo "Querying current mint price..." >&2
    PRICE_JSON=$("$SCRIPT_DIR/check_price.sh" "$X1" "$Y1" "$X2" "$Y2")
    PRICE_WEI=$(echo "$PRICE_JSON" | jq -r '.price_wei')
    PRICE_ETH=$(echo "$PRICE_JSON" | jq -r '.price_eth')
    echo "Price: $PRICE_ETH ETH ($PRICE_WEI wei)" >&2
fi

# Step 5: Encode pixel data
echo "Encoding pixel data..." >&2
PIXEL_FILE="$TMPDIR/pixels.bin"
ENCODE_JSON=$(node "$HELPERS_DIR/encode_pixels.js" "$RESIZED_IMAGE" "$X1" "$Y1" "$URL" --output "$PIXEL_FILE")
echo "Encoding: $(echo "$ENCODE_JSON" | jq -c '{segments, compression_ratio}')" >&2

# Step 6: ABI-encode mint calldata
echo "ABI-encoding mint calldata..." >&2
CALLDATA=$(node "$HELPERS_DIR/abi_encode.js" "$X1" "$Y1" "$X2" "$Y2" --pixel-file "$PIXEL_FILE")

# Step 7: Output transaction JSON
# Convert price to hex for the value field
VALUE_HEX=$(node -e "console.log('0x' + BigInt('$PRICE_WEI').toString(16))")

DESCRIPTION="Mint ${WIDTH}x${HEIGHT} plot at ($X1,$Y1) on Million Bit Homepage linking to $URL"

jq -n \
    --arg to "$CONTRACT" \
    --arg value "$VALUE_HEX" \
    --arg data "$CALLDATA" \
    --argjson chainId "$CHAIN_ID" \
    --arg description "$DESCRIPTION" \
    --arg price_eth "$PRICE_ETH" \
    --arg price_wei "$PRICE_WEI" \
    --arg size "${WIDTH}x${HEIGHT}" \
    --arg url "$URL" \
    '{
        to: $to,
        value: $value,
        data: $data,
        chainId: $chainId,
        description: $description,
        meta: {
            price_eth: $price_eth,
            price_wei: $price_wei,
            size: $size,
            url: $url
        }
    }'
```

### scripts/resize_image.sh

```shell
#!/usr/bin/env bash
# resize_image.sh - Resize an image to exact plot dimensions
#
# Usage: ./resize_image.sh <input_image> <width> <height> [output_image]
#
# Width and height must be multiples of 16. If output is omitted,
# writes to <input_basename>_<W>x<H>.png in the same directory.
#
# Output: JSON with output path and dimensions

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/config.sh"

if [ "$#" -lt 3 ]; then
    echo "Usage: $0 <input_image> <width> <height> [output_image]" >&2
    exit 1
fi

INPUT="$1"
WIDTH="$2"
HEIGHT="$3"

# Generate output path if not provided
if [ "$#" -ge 4 ]; then
    OUTPUT="$4"
else
    BASENAME=$(basename "$INPUT" | sed 's/\.[^.]*$//')
    DIRNAME=$(dirname "$INPUT")
    OUTPUT="${DIRNAME}/${BASENAME}_${WIDTH}x${HEIGHT}.png"
fi

# Validate input exists
if [ ! -f "$INPUT" ]; then
    echo "Error: Input file not found: $INPUT" >&2
    exit 1
fi

# Validate dimensions
if (( WIDTH % GRID_UNIT != 0 )); then
    echo "Error: Width ($WIDTH) must be a multiple of $GRID_UNIT" >&2
    exit 1
fi
if (( HEIGHT % GRID_UNIT != 0 )); then
    echo "Error: Height ($HEIGHT) must be a multiple of $GRID_UNIT" >&2
    exit 1
fi

# Use Node.js sharp helper for resizing
node "$HELPERS_DIR/resize.js" "$INPUT" "$WIDTH" "$HEIGHT" "$OUTPUT"
```

