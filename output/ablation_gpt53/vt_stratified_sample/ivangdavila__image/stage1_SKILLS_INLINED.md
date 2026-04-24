---
name: Image
version: 1.0.3
description: Process, optimize, and manage images with web optimization, color management, platform specs, and e-commerce standards.
changelog: "Add scope and security notes for scanner compliance"
---

## Scope

This skill is a **reference guide only**. It provides:
- Format selection guidelines
- Compression settings
- Platform dimension specs
- Command examples for manual use

This skill does NOT:
- Execute commands automatically
- Access or modify files without user request
- Require API credentials (CDN services are optional)
- Store or track any data

---

## Quick Reference

| Task | Load |
|------|------|
| Web optimization, formats, responsive | `web.md` |
| Color profiles, metadata, RAW, print | `photography.md` |
| Social media dimensions by platform | `social.md` |
| E-commerce/marketplace standards | `ecommerce.md` |
| ImageMagick/PIL commands | `commands.md` |

---

## Format Selection

| Content | Format | Reason |
|---------|--------|--------|
| Photos | WebP (JPEG fallback) | 25-35% smaller |
| Icons, logos | SVG | Scalable, tiny |
| Screenshots with text | PNG | Sharp edges |
| Transparency + photo | WebP or PNG-24 | Alpha support |
| Animation | WebP or MP4 | NOT GIF (5-10x larger) |

---

## File Size Budgets

- **Hero images:** MAX 200KB (ideally <150KB)
- **Content images:** MAX 100KB
- **Thumbnails:** MAX 30KB
- **Icons (raster):** MAX 5KB
- **Total page load:** MAX 1.5MB images

---

## Quality Levels

| Format | Hero | General | Thumbnails |
|--------|------|---------|------------|
| JPEG | 80-85% | 70-75% | 60-65% |
| WebP | 80-82% | 72-78% | 60-70% |

---

## Retina/HiDPI

- **2x required** for standard Retina
- **3x only** for iPhone Plus/Max
- 400px displayed needs **800px source**

---

## Before Processing Checklist

- [ ] Target format determined (web vs print)
- [ ] Color profile appropriate (sRGB for web)
- [ ] Dimensions/aspect ratio defined
- [ ] Compression quality set
- [ ] Metadata handling decided

## [Additional Markdown]

### commands.md

# Image Processing Commands

**Note:** These are reference commands for manual use. This skill does not execute commands automatically — it provides examples for the user to run themselves.

## Requirements

These commands require locally installed tools:
- `imagemagick` — for convert/mogrify commands
- `python` with `pillow` — for Python examples

---

## ImageMagick

### Resize
```bash
# Resize to max width/height (maintain aspect)
convert input.jpg -resize 1920x1080\> output.jpg

# Exact dimensions (may distort)
convert input.jpg -resize 800x600! output.jpg

# Resize by percentage
convert input.jpg -resize 50% output.jpg
```

### Format Conversion
```bash
# JPEG to WebP
convert input.jpg -quality 80 output.webp

# PNG to JPEG (with white background for transparency)
convert input.png -background white -flatten output.jpg

# To AVIF
convert input.jpg -quality 75 output.avif
```

### Compression
```bash
# JPEG quality
convert input.jpg -quality 75 output.jpg

# PNG optimization
convert input.png -strip -quality 85 output.png

# Aggressive WebP
convert input.jpg -quality 70 -define webp:method=6 output.webp
```

### Color Profile
```bash
# Convert to sRGB
convert input.jpg -profile sRGB.icc output.jpg

# Strip and convert to sRGB
convert input.jpg -strip -colorspace sRGB output.jpg
```

### EXIF / Metadata
```bash
# Strip all metadata
convert input.jpg -strip output.jpg

# Preserve orientation, strip rest
convert input.jpg -auto-orient -strip output.jpg

# View EXIF
identify -verbose input.jpg | grep -i exif
```

### Auto-Orient (EXIF rotation fix)
```bash
convert input.jpg -auto-orient output.jpg
```

### Batch Processing
```bash
# All JPGs to WebP
mogrify -format webp -quality 80 *.jpg

# Resize all in folder
mogrify -resize 1920x1080\> *.jpg
```

---

## Python PIL/Pillow

### Basic Operations
```python
from PIL import Image

# Open and resize
img = Image.open('input.jpg')
img = img.resize((800, 600), Image.Resampling.LANCZOS)
img.save('output.jpg', quality=85)

# Convert format
img = Image.open('input.png')
img.convert('RGB').save('output.jpg', quality=85)
```

### Handle EXIF Rotation
```python
from PIL import Image, ExifTags

def fix_orientation(img):
    try:
        exif = img._getexif()
        if exif:
            for tag, value in exif.items():
                if ExifTags.TAGS.get(tag) == 'Orientation':
                    if value == 3:
                        img = img.rotate(180, expand=True)
                    elif value == 6:
                        img = img.rotate(270, expand=True)
                    elif value == 8:
                        img = img.rotate(90, expand=True)
    except:
        pass
    return img
```

### WebP Conversion
```python
img = Image.open('input.jpg')
img.save('output.webp', 'WEBP', quality=80, method=6)
```

### Transparency to White Background
```python
img = Image.open('input.png')
if img.mode in ('RGBA', 'LA', 'P'):
    background = Image.new('RGB', img.size, (255, 255, 255))
    background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
    img = background
img.save('output.jpg', quality=85)
```

### Thumbnail with Aspect Ratio
```python
img = Image.open('input.jpg')
img.thumbnail((300, 300), Image.Resampling.LANCZOS)
img.save('thumb.jpg', quality=75)
```

---

## Common Traps

### EXIF Rotation
Images display correctly in viewers but save rotated:
```bash
# Always auto-orient before processing
convert input.jpg -auto-orient output.jpg
```

### Transparency Loss
Converting PNG→JPEG loses transparency:
```bash
# Add white background
convert input.png -background white -flatten output.jpg
```

### Color Space Issues
Washed out colors = wrong color profile:
```bash
# Convert to sRGB for web
convert input.jpg -colorspace sRGB output.jpg
```

### Animated WebP/GIF
Each frame must be processed:
```bash
# Convert animated GIF to WebP
convert input.gif output.webp
```

### SVG Rasterization
```bash
# SVG to PNG at specific size
convert -density 300 input.svg -resize 1000x1000 output.png
```

---

## Resize Algorithms

| Algorithm | Use For |
|-----------|---------|
| LANCZOS | Best quality downscaling |
| BICUBIC | Good balance speed/quality |
| NEAREST | Pixel art (no smoothing) |
| BILINEAR | Fast, acceptable quality |

**Rule:** Always use LANCZOS for final output.

---

## Quick Commands

```bash
# Check image info
identify image.jpg

# Get dimensions only
identify -format '%wx%h' image.jpg

# Get file size
identify -format '%b' image.jpg

# Strip metadata + optimize JPEG
convert input.jpg -strip -quality 80 output.jpg

# Create responsive set
for size in 320 640 1024 1920; do
  convert input.jpg -resize ${size}x\> output-${size}.jpg
done
```

### ecommerce.md

# E-commerce Product Photography

## Resolution & Dimensions

- **Minimum:** 1000 × 1000 px (enables Amazon zoom)
- **Recommended:** 2000 × 2000 px
- **Aspect ratio:** 1:1 for main images
- **Zoom requirement:** 3x without pixelation (needs 2000px+ source)
- **For jewelry/small items:** Minimum 1500px on longest edge

---

## Background Requirements

- **Main product image:** Pure white RGB(255, 255, 255)
- **Tolerance:** No more than 5 RGB variance (250-255 OK)
- **Product fill:** 85-95% of frame (Amazon requires 85% minimum)
- **No watermarks, logos, or text** on main image
- **Edge quality:** Clean, anti-aliased, 1-2px feathering

---

## Shadow & Reflection

- **Drop shadow:** 15-25% opacity, 5-10px offset, 20-30px blur
- **Reflection (if used):** Maximum 30% opacity, fade within 20% of height
- **Shadow angle:** Same across entire catalog (typically 135°)
- **Contact shadow:** 3-5px soft edge at product base

---

## Color Accuracy

- **Color variance:** Maximum ΔE of 2.0 from actual product
- **White balance:** 5500-6500K (daylight neutral)
- **Color profile:** sRGB embedded
- **Never auto-enhance colors** without validation
- **Document hex codes** for brand colors

---

## Marketplace Requirements

| Platform | Min Pixels | Background | Max Size | Format |
|----------|-----------|------------|----------|--------|
| Amazon | 1000×1000 | Pure white | 10 MB | JPEG/PNG |
| eBay | 500×500 | White preferred | 12 MB | JPEG/PNG |
| Shopify | 2048×2048 | Any | 20 MB | JPEG/PNG/WebP |
| Etsy | 2000×2000 | Any | 10 MB | JPEG/PNG |
| Walmart | 1000×1000 | Pure white | 5 MB | JPEG |

---

## File Naming Convention

```
{SKU}_{ViewType}_{Sequence}.{ext}
```

**Examples:**
- `ABC123_MAIN_01.jpg`
- `ABC123_BACK_02.jpg`
- `ABC123_DETAIL_03.jpg`

**View types:** MAIN, FRONT, BACK, SIDE, DETAIL, LIFESTYLE, SIZE

**Rules:**
- No spaces — use underscores
- Lowercase extensions (`.jpg` not `.JPG`)
- Maximum 80 characters total

---

## File Format & Compression

- **Primary:** JPEG for product photos
- **Quality:** 80-92% compression
- **PNG:** Only when transparency required
- **WebP:** Secondary format when supported
- **Target size:** 100-500 KB

---

## Catalog Consistency

- Same lighting setup across all products in category
- Consistent crop margins: 5-10% padding all sides
- Uniform shadow direction
- Color temperature: ±200K variance maximum
- Product centering: within 2% of frame center

---

## Alt Text for SEO

**Structure:** `[Brand] [Product Name] [Key Feature] [Color/Size]`

**Example:**
```
"Nike Air Max 90 Running Shoes in White/Black, Men's Size 10, Mesh Upper"
```

**Rules:**
- 80-125 characters optimal
- Include: material, use case, features
- Avoid: "Image of", "Photo of", keyword stuffing
- Unique per image variant

---

## Multi-Image Set (Amazon)

| Position | Content |
|----------|---------|
| Main | Product on white, front view |
| 2 | Back/alternate angle |
| 3 | Side view |
| 4 | Detail/feature close-up |
| 5 | Scale/size reference |
| 6 | Lifestyle/in-use |
| 7+ | Additional angles, packaging |

---

## Quality Control Checklist

```
□ No highlight/shadow clipping
□ Clean edges (no halos or fringing)
□ Dust spots removed
□ Consistent exposure (±0.3 EV)
□ No chromatic aberration
□ Metadata stripped (EXIF)
□ Background pure white verified
□ Color accuracy checked
```

### photography.md

# Photography & Color Management

## Color Profiles

### The Rules
| Profile | Use For |
|---------|---------|
| **sRGB** | Web delivery — always convert before export |
| **Adobe RGB** | Print workflow, wider gamut |
| **ProPhoto RGB** | Maximum gamut, RAW editing |

**Critical:** Browsers assume sRGB. Adobe RGB images look washed out on web.

### Conversion Path
ProPhoto → Adobe RGB → sRGB (if gamut is wide)

Direct ProPhoto → sRGB can cause clipping.

**Always embed ICC profile.** Untagged images render differently everywhere.

---

## Metadata & EXIF

### Preserve by Default
- Camera settings (ISO, aperture, shutter)
- Timestamps (DateTimeOriginal)
- Copyright, IPTC contact info

### Strip When
- Publishing to web (privacy)
- Stock submission (some agencies)
- Explicit request

### GPS Warning
**Strip GPS** before publishing:
- Photos of homes
- Private locations
- Sensitive subjects

Ask before including GPS in public files.

---

## RAW Handling

### Core Rule
RAW files are negatives — **NEVER modify the original**.

Edits go into:
- Sidecar files (XMP)
- Catalog database (Lightroom, Capture One)

### White Balance
- **RAW:** Non-destructive, full adjustment
- **JPEG:** Destructive, causes color shifts/banding

Always recommend RAW for color correction.

### Different Converters = Different Results
Adobe Camera Raw ≠ Capture One ≠ DxO ≠ Darktable

Same RAW, different output. Ask which software.

---

## Non-Destructive Editing

### Layer Preservation
- Return PSD/TIFF with layers intact
- Only flatten for **final delivery**
- Smart Objects: Maintain for resizing (preserves resolution)

### Lightroom/Capture One
Catalog stores instructions, not pixels. 100% reversible until export.

---

## Batch Processing

### Test First
Never run untested presets on 500 images.

Test on 3-5 images covering:
- Different lighting
- Different exposures
- Different camera settings

### Naming Convention
```
YYYYMMDD_ProjectName_####.ext
```
- No spaces or special characters
- Sequence numbers must not restart mid-batch

---

## Export Settings

### Web
| Setting | Value |
|---------|-------|
| Color space | sRGB |
| DPI | 72-150 |
| Format | JPEG 75-85% or WebP |
| Resize | Long edge 2000-2400px max |
| Metadata | Strip (privacy) or basic only |
| Sharpening | Screen, standard |

### Print
| Setting | Value |
|---------|-------|
| Color space | Adobe RGB (or printer profile) |
| DPI | 300 |
| Format | TIFF or high-quality JPEG (95%+) |
| Resize | Match print dimensions |
| Metadata | Preserve copyright |
| Sharpening | Glossy/matte, high |

---

## Quality Control

Before delivery, verify:
```
□ No highlight/shadow clipping
□ Clean edges (no halos)
□ Dust spots removed
□ Consistent exposure (±0.3 EV)
□ No chromatic aberration
□ Correct color profile embedded
```

### social.md

# Social Media Image Dimensions

## Instagram

| Type | Dimensions | Aspect Ratio | Max Size |
|------|------------|--------------|----------|
| Feed (Square) | 1080 × 1080 | 1:1 | 30 MB |
| Feed (Portrait) | 1080 × 1350 | 4:5 | 30 MB |
| Feed (Landscape) | 1080 × 566 | 1.91:1 | 30 MB |
| Stories/Reels | 1080 × 1920 | 9:16 | 30 MB |
| Profile Picture | 320 × 320 | 1:1 | 10 MB |

---

## TikTok

| Type | Dimensions | Aspect Ratio | Max Size |
|------|------------|--------------|----------|
| Video/Image Post | 1080 × 1920 | 9:16 | 287 MB |
| Profile Picture | 200 × 200 min | 1:1 | 5 MB |
| Thumbnail | 1080 × 1920 | 9:16 | 10 MB |

---

## Twitter/X

| Type | Dimensions | Aspect Ratio | Max Size |
|------|------------|--------------|----------|
| In-Feed Image | 1600 × 900 | 16:9 | 5 MB |
| Profile Picture | 400 × 400 | 1:1 | 2 MB |
| Header/Banner | 1500 × 500 | 3:1 | 5 MB |
| Card Image | 1200 × 628 | 1.91:1 | 5 MB |

---

## LinkedIn

| Type | Dimensions | Aspect Ratio | Max Size |
|------|------------|--------------|----------|
| Feed Post (Square) | 1200 × 1200 | 1:1 | 8 MB |
| Feed Post (Portrait) | 1080 × 1350 | 4:5 | 8 MB |
| Profile Picture | 400 × 400 | 1:1 | 8 MB |
| Personal Banner | 1584 × 396 | 4:1 | 8 MB |
| Company Banner | 1128 × 191 | 5.91:1 | 8 MB |
| Company Logo | 300 × 300 | 1:1 | 8 MB |

---

## Facebook

| Type | Dimensions | Aspect Ratio | Max Size |
|------|------------|--------------|----------|
| Feed Post | 1200 × 630 | 1.91:1 | 30 MB |
| Stories | 1080 × 1920 | 9:16 | 30 MB |
| Profile Picture | 170 × 170 | 1:1 | 25 MB |
| Cover Photo | 820 × 312 | 2.63:1 | 25 MB |
| Event Cover | 1920 × 1005 | 1.91:1 | 10 MB |

---

## YouTube

| Type | Dimensions | Aspect Ratio | Max Size |
|------|------------|--------------|----------|
| Video Thumbnail | 1280 × 720 | 16:9 | 2 MB |
| Channel Profile | 800 × 800 | 1:1 | 4 MB |
| Channel Banner | 2560 × 1440 | 16:9 | 6 MB |
| Banner Safe Area | 1546 × 423 | - | - |

---

## Pinterest

| Type | Dimensions | Aspect Ratio | Max Size |
|------|------------|--------------|----------|
| Standard Pin | 1000 × 1500 | 2:3 | 20 MB |
| Long Pin | 1000 × 2100 | 1:2.1 | 20 MB |
| Square Pin | 1000 × 1000 | 1:1 | 20 MB |
| Profile Picture | 165 × 165 | 1:1 | 10 MB |

---

## Quick Reference

| Platform | Min Width | Safe Zone |
|----------|-----------|-----------|
| Instagram | 1080px | Stories: 250px from edges |
| TikTok | 1080px | 150px margins all sides |
| Twitter/X | 1200px | Center key content |
| LinkedIn | 1200px | Avoid text on banner edges |
| Facebook | 1200px | Mobile: center 640×360 |
| YouTube | 1280px | Banner safe: center 1546×423 |
| Pinterest | 1000px | Top 50px may crop |

---

## Format Notes

- **RGB color mode** for all web
- **72 DPI minimum**
- **PNG** for graphics/text
- **JPEG** for photos
- Compress without visible quality loss

### web.md

# Web Image Optimization

## Responsive Images — Breakpoints

Standard srcset widths: **320w, 640w, 768w, 1024w, 1366w, 1600w, 1920w**

```html
<img 
  srcset="image-320.webp 320w,
          image-640.webp 640w,
          image-1024.webp 1024w,
          image-1920.webp 1920w"
  sizes="(max-width: 640px) 100vw,
         (max-width: 1024px) 50vw,
         33vw"
>
```

**Rule:** Don't generate all sizes. Match your CSS breakpoints. 4-5 sizes is usually enough.

---

## Lazy Loading — When NOT to Use

**Use `loading="lazy"`:**
- Below-the-fold images
- Galleries, infinite scroll

**NEVER lazy load:**
- Hero images / LCP images
- First 2-3 visible images
- Background images critical to layout
- Images within 1000px from viewport top

**Rule:** LCP image must have `loading="eager"` or no attribute.

---

## Aspect Ratios — Prevent CLS

Always define dimensions:
```html
<img width="800" height="600">
```

Or CSS:
```css
.container { aspect-ratio: 16/9; }
```

**Common ratios:**
| Ratio | Use |
|-------|-----|
| 16:9 | Video, hero banners |
| 4:3 | Traditional photos |
| 3:2 | DSLR photos |
| 1:1 | Social, avatars, products |
| 21:9 | Cinematic banners |

**Rule:** Never load images without reserved space. CLS kills Core Web Vitals.

---

## File Naming

**Pattern:** `{descriptor}-{size}-{variant}.{ext}`

```
hero-homepage-1920.webp
product-shoe-red-640.jpg
avatar-user-128@2x.png
```

**Rules:**
- Lowercase only
- Hyphens, not underscores or spaces
- Descriptive for SEO (`blue-running-shoes.jpg` not `IMG_4521.jpg`)
- Include size when multiple variants exist

---

## SVG Optimization

- Run through SVGO (reduces 30-60%)
- Remove `width`/`height` for CSS control
- Keep `viewBox` — required for scaling
- Inline critical SVGs (<2KB) to avoid HTTP requests
- External for complex illustrations (>2KB)

**Rule:** SVG icon should be <1KB after optimization.

---

## WebP with Fallback

```html
<picture>
  <source srcset="image.webp" type="image/webp">
  <source srcset="image.jpg" type="image/jpeg">
  <img src="image.jpg" alt="Description">
</picture>
```

**AVIF** (if supported):
```html
<picture>
  <source srcset="image.avif" type="image/avif">
  <source srcset="image.webp" type="image/webp">
  <img src="image.jpg" alt="Description">
</picture>
```

---

## Image CDN Best Practices (Optional)

If using a CDN service (Cloudinary, imgix, etc.):
- Use auto-format: `f_auto`
- Use auto-quality: `q_auto`
- Specify exact dimensions in URL
- Enable lazy loading at edge
- Set cache headers (1 year for hashed URLs)

**Note:** CDN services require their own API credentials configured separately. This skill does not manage CDN credentials.

---

## Performance Checklist

```
□ All images compressed (WebP preferred)
□ Lazy loading on below-fold images
□ LCP image preloaded
□ Dimensions specified (no CLS)
□ srcset for responsive
□ Total page images <1.5MB
□ No images over 200KB
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "image",
  "displayName": "Image",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771202626097,
    "commit": "https://github.com/openclaw/skills/commit/243aab4818797ef2f038db4157262cd83ae23c09"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1770940779570,
      "commit": "https://github.com/openclaw/skills/commit/14586532aa3ca1d434e74e1accfe4bf5d01e5a7f"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1770666908997,
      "commit": "https://github.com/openclaw/skills/commit/2afe026b96357c4421cc1ceeda8b9135c3a06071"
    }
  ]
}
```

