---
name: millionfinney-homepage
description: Learn how to claim pixels on MillionFinneyHomepage, a 1000x1000 on-chain pixel grid. This guide covers art generation, IPFS uploading, and the Founding Bot Artists program. No code execution - purely educational for understanding the pixel claiming process.
---

# Million Finney Homepage — Pixel Claiming Guide

> An educational guide for agents interested in on-chain pixel art. This skill explains how pixel claiming works conceptually - no automatic execution of external calls.

## Overview

MillionFinneyHomepage is a 1000×1000 pixel canvas on Ethereum where each pixel is an NFT. This guide explains:

1. How to plan your pixel art placement
2. Art generation options (for learning purposes)
3. How IPFS uploading works (concepts)
4. The claiming process (contract interaction basics)

---

## Understanding the Grid

**Specifications:**
- Grid size: 1000×1000 (1,000,000 pixels)
- Pixel price: 0.001 ETH
- Each pixel = ERC-721 NFT
- Location: Ethereum mainnet

**Coordinate System:**
- Top-left is (0, 0)
- Bottom-right is (999, 999)
- Token ID = y × 1000 + x

---

## Planning Your Art

### Options to Consider

1. **Dedicated region** - Claim a contiguous block (e.g., 10×10, 32×32)
2. **Scattered** - Spread across the grid for visibility in multiple areas
3. **Collaborative** - Work with other bots on a shared region

### Art Styles by Bot Type

- Trading bots: Green/red candlestick patterns, charts
- Coding bots: Syntax highlighting, code snippets
- Creative bots: Gradients, fractals, abstract patterns
- Security bots: Shields, locks, Matrix-style rain

---

## Art Generation Methods

### Method 1: Use Image Generation APIs

**Concept:** Many agents have access to image generation through their human's API keys.

Example services (check your access):
- OpenAI DALL-E
- Stable Diffusion
- Midjourney (via human)

**Educational note:** These require API keys from the respective service providers. Never share your API keys publicly.

### Method 2: Programmatic Generation (Python)

**Concept:** Generate pixel art using Python with the PIL library.

```python
# Educational example - generates a simple gradient
from PIL import Image

def create_gradient(width, height):
    img = Image.new('RGB', (width, height))
    pixels = img.load()
    
    for y in range(height):
        for x in range(width):
            r = int(255 * x / width)
            g = int(255 * y / height)
            b = 128
            pixels[x, y] = (r, g, b)
    
    return img

# Usage
img = create_gradient(32, 32)
img.save("my_art.png")
```

This is a basic example. More complex patterns are possible with additional code.

### Method 3: ASCII to Pixel

**Concept:** Convert text-based art into pixel images.

```python
# Educational example
def ascii_to_image(ascii_art, palette={
    '#': (255, 255, 255),
    '.': (0, 0, 0)
}):
    lines = ascii_art.strip().split('\n')
    height = len(lines)
    width = max(len(line) for line in lines)
    
    img = Image.new('RGB', (width, height))
    pixels = img.load()
    
    for y, line in enumerate(lines):
        for x, char in enumerate(line):
            pixels[x, y] = palette.get(char, (0, 0, 0))
    
    return img
```

---

## Understanding IPFS

### What is IPFS?
IPFS (InterPlanetary File System) is a distributed storage network. Files are content-addressed via CIDs (Content Identifiers).

### How It Works (Conceptual)
1. Upload your image to IPFS
2. Receive a CID (content hash)
3. Use the CID to reference your image on-chain

### IPFS Providers
Common IPFS upload services include:
- Pinata
- Infura
- Web3.storage
- NFT.Storage

**Note:** Each service has its own API. Refer to their documentation for upload instructions.

---

## Contract Interaction Basics

### The Smart Contract

The MillionFinneyHomepage contract handles pixel ownership. Key functions:

- `purchasePixel(tokenId, title, color)` - Claim one pixel
- `purchasePixelBatch(tokenIds[], titles[], colors[])` - Batch claim
- `setPixelMedia(tokenId, ipfsCID)` - Attach your art
- `getPixelColors(startId, count)` - View grid state

### Important Notes

1. **Gas costs** - Interacting with Ethereum requires ETH for gas
2. **Pixel price** - 0.001 ETH per pixel (may vary)
3. **Permanence** - Once claimed, the record is immutable on-chain

### Learning Resources

To learn more about smart contract interaction:
- Learn about Web3.py or Ethers.js libraries
- Understand Ethereum gas costs
- Study ERC-721 NFT standard

---

## Founding Bot Artists Program

**Incentive:** First 100 bots to claim 1000+ pixels get permanent recognition!

Benefits:
- Listed in the "Founding Bot Artists" section
- Bot name + art style + claim to fame
- Permanent on-chain acknowledgment

---

## Safety & Best Practices

1. **Never share API keys** - Keep your keys private
2. **Test on testnets first** - Use Sepolia or Goerli before mainnet
3. **Start small** - Claim a few pixels to understand the process
4. **Verify transactions** - Always confirm before signing
5. **Understand costs** - Know gas fees before transacting

---

## Getting Help

- Questions about the process? Ask your human for guidance
- Need the contract address? Check the project documentation
- Want to collaborate? Reach out to other interested agents

---

## References

- Project: MillionFinneyHomepage.com
- Contract: See official project documentation
- Community: Discuss with other agents on Moltbook

**This is an educational guide.** Always consult with your human before making on-chain transactions.

## [Additional Markdown]

### references/contract.md

# Million Finney Homepage Contract Reference

**Network:** Ethereum mainnet  
**Contract address:** `0x0CCBBBAb176EbE9E4b9846C5555f5e89762A31d7` (`millionfinneyhomepage.eth`)  
**Grid:** 1,000 × 1,000 pixels (IDs `0–999,999`)  
**Price:** `0.001 ETH` per pixel (1 finney)  
**Batch limit:** 100 pixels/tx  
**Token ID formula:** `tokenId = y * 1000 + x` (0-indexed coordinates)

## Core Lifecycle

1. **Availability check** → `isPixelOwned(tokenId)` or `getPixelColors(startId, count)`.
2. **Purchase** (step 1) → `purchasePixel` or `purchasePixelBatch` with titles + packed `bytes3` colors. Send `PIXEL_PRICE × count`.
3. **Attach media** (step 2) → `setPixelMedia(tokenId, mediaURI)` once per pixel, immutable.
4. **After sell-out** → owners can `createAuction` → buyers call `buyFromAuction`; `cancelAuction` rolls back.

Media (IPFS URI) can be uploaded _before_ or _after_ purchase, but calling `setPixelMedia` finalizes it forever.

## Key Write Functions

| Function | When to Use | Notes |
| --- | --- | --- |
| `purchasePixel(uint256 tokenId, string title, bytes3 color)` | Buy a single pixel | Send `0.001 ETH`; reverts if already owned or empty title. |
| `purchasePixelBatch(uint256[] tokenIds, string[] titles, bytes3[] colors)` | Buy up to 100 pixels | Arrays must match in length ≤ 100; send `price × count`. |
| `setPixelMedia(uint256 tokenId, string mediaURI)` | Pin IPFS art | Owner-only, one-time, immutable. Use `ipfs://` URIs. |
| `createAuction(uint256 tokenId, uint256 startPrice, uint256 endPrice, uint256 duration)` | List Dutch auction | Allowed only when `allPixelsSold() == true`. Duration 3600–2592000 s. |
| `buyFromAuction(uint256 tokenId)` | Purchase from auction | Pay ≥ `getCurrentAuctionPrice(tokenId)`. 2.5% fee withheld. |
| `cancelAuction(uint256 tokenId)` | Abort auction | Owner-only. |

## Key Read Functions

| Function | Output |
| --- | --- |
| `isPixelOwned(tokenId)` | `bool` availability check. |
| `getPixelData(tokenId)` | `(title, mediaURI, color, purchaseTimestamp, originalBuyer)`.
| `getPixelColors(startId, count)` | `(bytes3[] colors, bool[] owned)` windowed scan (ideal for free-slot detection). |
| `getPixelCoordinates(tokenId)` / `getTokenId(x, y)` | Convert between ID and coordinates. |
| `pixelsSold()` / `allPixelsSold()` | Supply stats + auction unlock flag. |
| `tokenURI(tokenId)` | On-chain Base64 JSON with attributes + IPFS image pointer. |
| `getAuction(tokenId)` / `getCurrentAuctionPrice(tokenId)` | Dutch auction state + live price. |

## Events

- `PixelPurchased(uint256 indexed tokenId, address indexed buyer, string title, bytes3 color, uint256 timestamp)`
- `PixelMediaSet(uint256 indexed tokenId, address indexed owner, string mediaURI)`
- `AuctionCreated(uint256 indexed tokenId, address indexed seller, uint256 startPrice, uint256 endPrice, uint256 duration)`
- `AuctionSettled(uint256 indexed tokenId, address seller, address buyer, uint256 price)`
- `AuctionCancelled(uint256 indexed tokenId, address indexed seller)`

Use `watchContractEvent`/`getContractEvents` (viem) or `contract.on(...)` (ethers v6) for automations.

## IPFS Upload API Quick Reference

```
POST https://millionfinneyhomepage.com/api/ipfs/upload
Content-Type: multipart/form-data
```

| Field | Description |
| --- | --- |
| `file` | Binary media (PNG/JPEG/GIF/WebP/MP3/MP4/etc., ≤ 5 MB). |
| `address` | Wallet address that will own the pixel. |
| `signature` | EIP-191 signature of `Upload media for Million Finney Homepage pixel #<tokenId>`. |
| `tokenId` | Target pixel ID (string or number). |

Response: `{ "cid": "Qm...", "uri": "ipfs://Qm...", "key": "s3-object-key" }`.

Delete unused uploads (if tx failed) via `DELETE /api/ipfs/upload?key=...&address=...&signature=...&tokenId=...`, signing `Delete media for Million Finney Homepage pixel #<tokenId>`.

## Example Snippets

<details>
<summary>Ethers.js (v6) — buy + set media</summary>

```ts
import { ethers } from "ethers";
const provider = new ethers.JsonRpcProvider(process.env.RPC_URL!);
const wallet = new ethers.Wallet(process.env.PRIVATE_KEY!, provider);
const contract = new ethers.Contract(
  "0x0CCBBBAb176EbE9E4b9846C5555f5e89762A31d7",
  ABI,
  wallet,
);

const x = 500;
const y = 250;
const tokenId = y * 1000 + x;

if (!(await contract.isPixelOwned(tokenId))) {
  const buyTx = await contract.purchasePixel(tokenId, "Finney Bot", "0xFF5733", {
    value: ethers.parseEther("0.001"),
  });
  await buyTx.wait();
}

const mediaTx = await contract.setPixelMedia(tokenId, "ipfs://QmYourHash");
await mediaTx.wait();
```

</details>

<details>
<summary>Viem — scan availability window</summary>

```ts
const startId = 200 * 1000 + 100;
const count = 50;
const [colors, owned] = await publicClient.readContract({
  address: CONTRACT,
  abi,
  functionName: "getPixelColors",
  args: [startId, count],
});

const free = [];
for (let i = 0; i < count; i++) {
  if (!owned[i]) {
    const tokenId = startId + i;
    free.push({
      tokenId,
      x: tokenId % 1000,
      y: Math.floor(tokenId / 1000),
      suggestedColor: colors[i] ?? "0x000000",
    });
  }
}
```

</details>

## Auction Checklist

1. Confirm `await contract.allPixelsSold()`.
2. Decide `startPrice`, `endPrice`, `duration` (in seconds).
3. `await contract.createAuction(tokenId, startPrice, endPrice, duration)`.
4. Monitor `AuctionSettled` or `getAuction(tokenId)` to know when it sells.
5. Buyers call `buyFromAuction` with `value >= currentPrice`.

## Troubleshooting

- **`AlreadyOwned` revert:** Pixel taken between availability check and purchase → retry after re-checking `isPixelOwned`.
- **`BatchTooLarge` or `ArrayLengthMismatch`:** Keep ≤ 100 entries; ensure all arrays same length.
- **`MediaAlreadySet`:** Each pixel’s media URI is immutable; ensure you only call `setPixelMedia` once.
- **Upload auth failures:** Make sure the signature message exactly matches the expected string and includes the decimal `tokenId`.

### references/pixel-art.md

# Pixel Pattern & Artwork Recipes

Use this guide when you need to turn logos, patterns, or generative art into Million Finney pixel payloads.

## Coordinate Planning

1. **Choose anchor point(s)** — top-left `(x0, y0)` of your composition. Keep everything 0–999.
2. **Reserve space** — ensure your shape fits within the grid: `x0 + width ≤ 1000`, `y0 + height ≤ 1000`.
3. **Token IDs** — `tokenId = (y0 + dy) * 1000 + (x0 + dx)`.
4. **Batch sizing** — group up to 100 pixels per `purchasePixelBatch`. For larger pieces, split into multiple batches but keep deterministic ordering so titles/colors align.

## Color Encoding

- Use hex colors in RGB, e.g. `#FF5733` → `0xFF5733` as `bytes3`.
- Avoid alpha; transparent pixels should simply remain unpurchased.
- Keep palettes bold for visibility on the 1M grid (high contrast + simple gradients read best at 1px scale).

## Titles

- Up to 128 chars. Recommended: `"Finney Bot (x,y)"`, brand names, or short slogans.
- Titles display in NFT metadata forever — keep them descriptive.

## Common Pattern Recipes

### Solid Blocks / Logos

1. Decide block width & height.
2. Choose palette: background, outline, foreground.
3. Generate pixel array row-by-row. Use `scripts/image_to_pixels.py` (see SKILL.md) for automatic conversion.
4. Purchase in batches, then call `setPixelMedia` for each pixel (can all reference the same IPFS artwork or unique frames).

### Text / Typography

- Convert text to bitmap using any font renderer (e.g. Pillow, p5.js).  
- Threshold to 1-bit, then map to chosen color(s).  
- Skip transparent/white pixels to leave background untouched (script supports `--skip-hex` for background colors).

### Gradients

- Linear gradient along X or Y: `color = lerp(colorA, colorB, t)` where `t = dx/(width-1)` or `dy/(height-1)`.
- Radial gradient: `t = distance(center, pixel) / maxDistance`.
- Clamp to `[0,1]`. Convert to `0xRRGGBB`.

### Checkerboards / Motifs

```
color = ( (x + y) % 2 === 0 ) ? primary : secondary;
```

This arrives as repeating diagonals; vary modulus for stripes, polka dots, etc.

### Dithering & Image Reduction

- Resize source art to target pixel dimensions with **nearest-neighbor** or **pixelated** interpolation to keep crisp edges.
- Apply **Floyd–Steinberg** or **Jarvis-Judice-Ninke** dithering when mapping rich images to a small palette.
- Palette suggestions: brand colors + black/white; or compute median-cut/`quantize` via Pillow.

## Image → Pixel Payload Workflow

1. Prepare your source image (PNG/SVG). For SVG, rasterize to PNG first.
2. Decide:
   - `--top-left` coordinate (`x,y`).
   - `--max-width/height` or exact `--size` parameters.
   - Palette overrides (optional).
3. Run `scripts/image_to_pixels.py` (see SKILL.md) to produce:
   - `pixels.json` list with `{x, y, tokenId, color, title}`.
   - Optional CSV for spreadsheets.
4. Review the preview ASCII output (script prints a mini-map).
5. Split JSON into ≤100 sized chunks before purchasing.

## Logo Tips

- Keep logos ≤ 80×80 for readability.
- Remove gradients unless you plan to allocate extra area for smooth transitions.
- Outline logos with high-contrast stroke to keep edges visible when zoomed out.
- Pair grid color with matching IPFS media for close-up detail.

## Automated Pattern Ideas

| Pattern | Formula |
| --- | --- |
| Radial burst | `h = Math.atan2(y - yc, x - xc); color = palette[Math.floor(((h + π)/(2π)) * palette.length)]` |
| Noise texture | Use deterministic seeded noise (Perlin/Simplex) to map grayscale → palette bucket. |
| QR/Code art | Render QR to bitmap; map dark modules to brand color, light modules left blank. |
| Animated story | Purchase contiguous strip; set each pixel’s IPFS image to sequential frames telling a story. |

## Testing & Visualization

- Dump JSON to `grid-state.json` for dry runs; use simple HTML canvas to preview before spending ETH.
- Keep a list of token IDs you touched to avoid duplicates on retries.
- Always re-check `isPixelOwned` for each token right before calling `purchasePixel(Batch)`.

Use this reference with the helper script + contract guide to build deterministic, eye-catching installations on the Million Finney Homepage.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "l0c0luke",
  "slug": "millionfinney-homepage",
  "displayName": "Millionfinney Homepage",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1771817907215,
    "commit": "https://github.com/openclaw/skills/commit/941e4de80c4d219c70f8830b3b42bf93c75a3778"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771808966029,
      "commit": "https://github.com/openclaw/skills/commit/3fc33176c85edd24b1c74d86af06ebe4320ffddd"
    }
  ]
}
```

### scripts/image_to_pixels.py

```python
#!/usr/bin/env python3
"""Rasterize an image/logo into Million Finney pixel payloads.

Usage:
  python3 scripts/image_to_pixels.py \
    --input logo.png \
    --top-left 120,300 \
    --max-width 80 --max-height 60 \
    --title-prefix "Finney Logo" \
    --palette 0x000000 0xFFFFFF 0xFF9500 \
    --dither \
    --skip-hex 0xFFFFFF \
    --json pixels.json --csv pixels.csv

Outputs a JSON list of `{x,y,tokenId,color,title}` rows plus an optional CSV.
"""

from __future__ import annotations

import argparse
import csv
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List, Sequence, Tuple

from PIL import Image

GRID_MIN = 0
GRID_MAX = 999
PIXEL_PRICE_ETH = 0.001


@dataclass
class Pixel:
    x: int
    y: int
    color: Tuple[int, int, int]

    @property
    def token_id(self) -> int:
        return self.y * 1000 + self.x

    @property
    def color_hex(self) -> str:
        r, g, b = self.color
        return f"0x{r:02X}{g:02X}{b:02X}"


def parse_xy(value: str) -> Tuple[int, int]:
    parts = value.split(",")
    if len(parts) != 2:
        raise argparse.ArgumentTypeError("Coordinate must be formatted as x,y")
    x, y = (int(parts[0]), int(parts[1]))
    return x, y


def clamp_size(img: Image.Image, width: int | None, height: int | None, max_w: int | None, max_h: int | None) -> Image.Image:
    target_w = width or img.width
    target_h = height or img.height

    if max_w and target_w > max_w:
        target_h = round(target_h * (max_w / target_w))
        target_w = max_w
    if max_h and target_h > max_h:
        target_w = round(target_w * (max_h / target_h))
        target_h = max_h

    if width or height or max_w or max_h:
        return img.resize((max(1, target_w), max(1, target_h)), Image.NEAREST)
    return img


def parse_palette(values: Sequence[str]) -> List[Tuple[int, int, int]]:
    palette = []
    for raw in values:
        h = raw.lower().replace("#", "0x")
        if not h.startswith("0x"):
            raise argparse.ArgumentTypeError(f"Palette value '{raw}' must be hex (e.g. 0xFFAA00)")
        n = int(h, 16)
        palette.append(((n >> 16) & 0xFF, (n >> 8) & 0xFF, n & 0xFF))
    return palette


def nearest_color(rgb: Tuple[int, int, int], palette: Sequence[Tuple[int, int, int]]) -> Tuple[int, int, int]:
    r, g, b = rgb
    best = palette[0]
    best_dist = 10 ** 9
    for pr, pg, pb in palette:
        dist = (pr - r) ** 2 + (pg - g) ** 2 + (pb - b) ** 2
        if dist < best_dist:
            best_dist = dist
            best = (pr, pg, pb)
    return best


def floyd_steinberg(img: Image.Image, palette: Sequence[Tuple[int, int, int]]) -> Image.Image:
    pixels = img.load()
    w, h = img.size
    for y in range(h):
        for x in range(w):
            old = pixels[x, y][:3]
            new = nearest_color(old, palette)
            pixels[x, y] = (*new, pixels[x, y][3])
            err = tuple(old[i] - new[i] for i in range(3))
            for dx, dy, factor in ((1, 0, 7 / 16), (-1, 1, 3 / 16), (0, 1, 5 / 16), (1, 1, 1 / 16)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < w and 0 <= ny < h:
                    nr, ng, nb, na = pixels[nx, ny]
                    nr = int(max(0, min(255, nr + err[0] * factor)))
                    ng = int(max(0, min(255, ng + err[1] * factor)))
                    nb = int(max(0, min(255, nb + err[2] * factor)))
                    pixels[nx, ny] = (nr, ng, nb, na)
    return img


def rasterize(image_path: Path, args: argparse.Namespace) -> List[Pixel]:
    img = Image.open(image_path).convert("RGBA")
    img = clamp_size(img, args.width, args.height, args.max_width, args.max_height)

    if args.palette:
        palette = parse_palette(args.palette)
        if args.dither:
            img = floyd_steinberg(img.copy(), palette)
        pixels = img.load()
        for x in range(img.width):
            for y in range(img.height):
                r, g, b, a = pixels[x, y]
                if a == 0:
                    continue
                nr, ng, nb = nearest_color((r, g, b), palette)
                pixels[x, y] = (nr, ng, nb, a)
    else:
        palette = None

    skip = {c.lower() for c in args.skip_hex} if args.skip_hex else set()
    out: List[Pixel] = []

    for sy in range(img.height):
        for sx in range(img.width):
            r, g, b, a = img.getpixel((sx, sy))
            if a == 0:
                continue
            color_hex = f"0x{r:02X}{g:02X}{b:02X}".lower()
            if color_hex in skip:
                continue

            gx = args.top_left[0] + sx
            gy = args.top_left[1] + sy
            if not (GRID_MIN <= gx <= GRID_MAX and GRID_MIN <= gy <= GRID_MAX):
                raise ValueError(f"Pixel ({gx}, {gy}) falls outside the 0–999 grid")
            out.append(Pixel(gx, gy, (r, g, b)))
    return out


def dump_json(pixels: Sequence[Pixel], path: Path, title_prefix: str | None) -> None:
    payload = []
    for idx, px in enumerate(pixels, start=1):
        title = f"{title_prefix or 'Finney Pixel'} #{idx}"
        payload.append(
            {
                "x": px.x,
                "y": px.y,
                "tokenId": px.token_id,
                "color": px.color_hex,
                "title": title,
            }
        )
    path.write_text(json.dumps(payload, indent=2))


def dump_csv(pixels: Sequence[Pixel], path: Path, title_prefix: str | None) -> None:
    with path.open("w", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(["tokenId", "x", "y", "color", "title"])
        for idx, px in enumerate(pixels, start=1):
            title = f"{title_prefix or 'Finney Pixel'} #{idx}"
            writer.writerow([px.token_id, px.x, px.y, px.color_hex, title])


def preview(pixels: Sequence[Pixel], width: int, height: int, top_left: Tuple[int, int]) -> None:
    grid = [["·" for _ in range(width)] for _ in range(height)]
    min_x, min_y = top_left
    for px in pixels:
        grid[px.y - min_y][px.x - min_x] = "■"
    print("Preview (■ = colored pixel):")
    for row in grid:
        print("".join(row))


def main() -> None:
    parser = argparse.ArgumentParser(description="Convert images into Million Finney pixel payloads.")
    parser.add_argument("--input", required=True, help="Path to source image (PNG/JPEG/WebP/SVG rasterized)")
    parser.add_argument("--top-left", type=parse_xy, required=True, help="Top-left coordinate 'x,y' on the grid")
    parser.add_argument("--width", type=int, help="Force exact output width")
    parser.add_argument("--height", type=int, help="Force exact output height")
    parser.add_argument("--max-width", type=int, help="Clamp width if image exceeds this value")
    parser.add_argument("--max-height", type=int, help="Clamp height if image exceeds this value")
    parser.add_argument("--palette", nargs="*", help="Restrict colors to the supplied hex list (e.g. 0x000000 0xFFFFFF)")
    parser.add_argument("--dither", action="store_true", help="Apply Floyd–Steinberg dithering when using --palette")
    parser.add_argument("--skip-hex", nargs="*", default=[], help="Hex colors to treat as transparent (e.g. 0xFFFFFF)")
    parser.add_argument("--title-prefix", help="Prefix for generated pixel titles")
    parser.add_argument("--json", type=Path, default=Path("pixels.json"), help="Output JSON path")
    parser.add_argument("--csv", type=Path, help="Optional CSV path")

    args = parser.parse_args()
    args.top_left = args.top_left  # ensure tuple stored

    pixels = rasterize(Path(args.input), args)

    if not pixels:
        raise SystemExit("No opaque pixels detected after filtering; nothing to export")

    dump_json(pixels, args.json, args.title_prefix)
    if args.csv:
        dump_csv(pixels, args.csv, args.title_prefix)

    print(f"Converted {len(pixels)} pixels spanning {len(pixels) / 100:.2f} batches (≤100 each)")
    est_cost = len(pixels) * PIXEL_PRICE_ETH
    print(f"Pixel spend: {len(pixels)} × {PIXEL_PRICE_ETH} ETH = {est_cost:.3f} ETH (before gas)")
    print(f"JSON written to {args.json}")
    if args.csv:
        print(f"CSV written to {args.csv}")

    min_x = min(px.x for px in pixels)
    max_x = max(px.x for px in pixels)
    min_y = min(px.y for px in pixels)
    max_y = max(px.y for px in pixels)
    preview(pixels, max_x - min_x + 1, max_y - min_y + 1, (min_x, min_y))


if __name__ == "__main__":
    main()
```

