---
name: opengraph-io
version: 1.4.0
description: "Extract web data, capture screenshots, scrape content, and generate AI images via OpenGraph.io. Use when working with URLs (unfurling, previews, metadata), capturing webpage screenshots, scraping HTML content, asking questions about webpages, or generating images (diagrams, icons, social cards, QR codes). Triggers: 'get the OG tags', 'screenshot this page', 'scrape this URL', 'generate a diagram', 'create a social card', 'what does this page say about'."
homepage: https://www.opengraph.io
metadata: {"clawdbot":{"emoji":"🔗","requires":{"bins":["curl"],"env":["OPENGRAPH_APP_ID"]},"primaryEnv":"OPENGRAPH_APP_ID","install":[{"id":"mcp","kind":"npm","package":"opengraph-io-mcp","global":true,"bins":["opengraph-io-mcp"],"label":"Install MCP server (optional, for other AI clients)"}]}}
---

# OpenGraph.io

![OpenGraph.io - Extract, Screenshot, Scrape, Query, Generate](https://raw.githubusercontent.com/securecoders/opengraph-io-skill/main/examples/opengraph-hero.jpg)

Extract web data, capture screenshots, and generate AI-powered images via OpenGraph.io APIs.

> 🤖 **AI Agents:** For complete parameter docs and patterns, also read [references/for-ai-agents.md](references/for-ai-agents.md).

---

## Quick Decision Guide

### "I need data from a URL"
| Need | Endpoint |
|------|----------|
| Meta tags / link preview data | `GET /site/{url}` |
| Raw HTML content | `GET /scrape/{url}` (add `use_proxy=true` if geo-blocked) |
| Specific elements (h1, h2, p) | `GET /extract/{url}?html_elements=h1,h2,p` |
| AI answer about the page | `POST /query/{url}` ⚠️ paid |
| Visual screenshot | `GET /screenshot/{url}` |

### "I need to generate an image"
| Need | Settings |
|------|----------|
| Technical diagram | `kind: "diagram"` — use `diagramCode` + `diagramFormat` for control |
| App icon/logo | `kind: "icon"` — set `transparent: true` |
| Social card (OG/Twitter) | `kind: "social-card"` — use `aspectRatio: "og-image"` |
| Basic QR code | `kind: "qr-code"` |
| **Premium QR marketing card** | `kind: "illustration"` — describe full design in prompt |
| General illustration | `kind: "illustration"` |

### QR Code: Basic vs Premium

**Basic** (`kind: "qr-code"`): Just the functional QR code.

**Premium** (`kind: "illustration"`): Full marketing asset with QR embedded in designed composition (gradients, 3D elements, CTAs, device mockups). Example prompt:
```
"Premium marketing card with QR code for https://myapp.com, cosmic purple gradient 
with floating 3D spheres, glowing accents, 'SCAN TO DOWNLOAD' call-to-action"
```

### Diagram Tips
- Use `diagramCode` + `diagramFormat` for reliable syntax (bypasses AI generation)
- Use `outputStyle: "standard"` for structure-critical diagrams (premium may alter layout)
- ❌ Don't mix syntax with description: `"graph LR A-->B make it pretty"` will fail

---

## Pricing & Requirements

| Feature | Free Tier | Paid Plans |
|---------|-----------|------------|
| Site/Unfurl | ✅ 100/month | Unlimited |
| Screenshot | ✅ 100/month | Unlimited |
| Scrape | ✅ 100/month | Unlimited |
| Extract | ✅ 100/month | Unlimited |
| Query (AI) | ❌ | ✅ |
| **Image Generation** | ✅ **4/month** | Unlimited |

> 💡 **Try image generation free!** Get 4 premium image generations per month on the free plan — no credit card required.

Sign up at [dashboard.opengraph.io](https://dashboard.opengraph.io/register)

## Quick Setup

1. **Sign up** at [dashboard.opengraph.io](https://dashboard.opengraph.io/register) — free trial available
2. Configure (choose one):

**Option A: Clawdbot config** (recommended)
```json5
// ~/.clawdbot/clawdbot.json
{
  skills: {
    entries: {
      "opengraph-io": {
        apiKey: "YOUR_APP_ID"
      }
    }
  }
}
```

**Option B: Environment variable**
```bash
export OPENGRAPH_APP_ID="YOUR_APP_ID"
```

---

## Clawdbot Usage (REST API)

Use `curl` with the `OPENGRAPH_APP_ID` environment variable. Base URL: `https://opengraph.io/api/1.1/`

### Extract OpenGraph Data (Site/Unfurl)

```bash
# Get OG tags from a URL
curl -s "https://opengraph.io/api/1.1/site/$(echo -n 'https://example.com' | jq -sRr @uri)?app_id=${OPENGRAPH_APP_ID}"
```

Response includes `hybridGraph.title`, `hybridGraph.description`, `hybridGraph.image`, etc.

### Screenshot a Webpage

```bash
# Capture screenshot (dimensions: sm, md, lg, xl)
curl -s "https://opengraph.io/api/1.1/screenshot/$(echo -n 'https://example.com' | jq -sRr @uri)?app_id=${OPENGRAPH_APP_ID}&dimensions=lg"
```

Response: `{ "screenshotUrl": "https://..." }`

### Scrape HTML Content

```bash
# Fetch rendered HTML (with optional proxy)
curl -s "https://opengraph.io/api/1.1/scrape/$(echo -n 'https://example.com' | jq -sRr @uri)?app_id=${OPENGRAPH_APP_ID}&use_proxy=true"
```

### Extract Specific Elements

```bash
# Pull h1, h2, p tags
curl -s "https://opengraph.io/api/1.1/extract/$(echo -n 'https://example.com' | jq -sRr @uri)?app_id=${OPENGRAPH_APP_ID}&html_elements=h1,h2,p"
```

### Query (Ask AI About a Page)

```bash
curl -s -X POST "https://opengraph.io/api/1.1/query/$(echo -n 'https://example.com' | jq -sRr @uri)?app_id=${OPENGRAPH_APP_ID}" \
  -H "Content-Type: application/json" \
  -d '{"query": "What services does this company offer?"}'
```

---

## Image Generation (REST API)

Base URL: `https://opengraph.io/image-agent/`

### Step 1: Create a Session

```bash
SESSION=$(curl -s -X POST "https://opengraph.io/image-agent/sessions?app_id=${OPENGRAPH_APP_ID}" \
  -H "Content-Type: application/json" \
  -d '{"name": "my-session"}')
SESSION_ID=$(echo $SESSION | jq -r '.sessionId')
```

### Step 2: Generate an Image

```bash
curl -s -X POST "https://opengraph.io/image-agent/sessions/${SESSION_ID}/generate?app_id=${OPENGRAPH_APP_ID}" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "A beautiful QR code linking to https://example.com with modern gradient design",
    "kind": "qr-code",
    "aspectRatio": "square",
    "quality": "high"
  }'
```

**Image kinds:** `illustration`, `diagram`, `icon`, `social-card`, `qr-code`

**Style presets:** `github-dark`, `vercel`, `stripe`, `neon-cyber`, `pastel`, `minimal-mono`

**Aspect ratios:** `square`, `og-image` (1200×630), `twitter-card`, `instagram-story`, etc.

### Step 3: Download the Asset

```bash
ASSET_ID="<from-generate-response>"
curl -s "https://opengraph.io/image-agent/assets/${ASSET_ID}/file?app_id=${OPENGRAPH_APP_ID}" -o output.png
```

### Step 4: Iterate (Refine an Image)

```bash
curl -s -X POST "https://opengraph.io/image-agent/sessions/${SESSION_ID}/iterate?app_id=${OPENGRAPH_APP_ID}" \
  -H "Content-Type: application/json" \
  -d '{
    "assetId": "<previous-asset-id>",
    "prompt": "Change the background to blue"
  }'
```

---

## Natural Language Examples

When users ask in natural language, translate to the appropriate API call:

| User says | API to use |
|-----------|------------|
| "Get the OG tags from URL" | `GET /site/{url}` |
| "Screenshot this page" | `GET /screenshot/{url}` |
| "Scrape the HTML from URL" | `GET /scrape/{url}` |
| "What does this page say about X?" | `POST /query/{url}` |
| "Generate a QR code for URL" | `POST /image-agent/sessions/{id}/generate` with `kind: "qr-code"` |
| "Create a premium QR marketing card" | `POST /image-agent/sessions/{id}/generate` with `kind: "illustration"` + design in prompt |
| "Create a social card for my blog" | `POST /image-agent/sessions/{id}/generate` with `kind: "social-card"` |
| "Make an architecture diagram" | `POST /image-agent/sessions/{id}/generate` with `kind: "diagram"` |

### QR Code Options

**Basic QR Code** (`kind: "qr-code"`): Generates just the functional QR code with minimal styling.

**Premium QR Marketing Card** (`kind: "illustration"`): Generates a complete marketing asset with the QR code embedded in a professionally designed composition - gradients, 3D elements, CTAs, device mockups, etc.

```bash
# Premium QR marketing card example
curl -s -X POST "https://opengraph.io/image-agent/sessions/${SESSION_ID}/generate?app_id=${OPENGRAPH_APP_ID}" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Premium marketing card with QR code for https://myapp.com, cosmic purple gradient background with floating 3D spheres, glowing accents, SCAN TO DOWNLOAD call-to-action",
    "kind": "illustration",
    "aspectRatio": "square",
    "outputStyle": "premium",
    "brandColors": ["#6B4CE6", "#9B6DFF"],
    "stylePreferences": "modern, cosmic, premium marketing, 3D elements"
  }'
```

---

## MCP Integration (for Claude Desktop, Cursor, etc.)

For AI clients that support MCP, use the MCP server:

```bash
# Interactive installer
npx opengraph-io-mcp --client cursor --app-id YOUR_APP_ID

# Or configure manually:
{
  "mcpServers": {
    "opengraph": {
      "command": "npx",
      "args": ["-y", "opengraph-io-mcp"],
      "env": {
        "OPENGRAPH_APP_ID": "YOUR_APP_ID"
      }
    }
  }
}
```

See [references/mcp-clients.md](references/mcp-clients.md) for client-specific setup.

## More Details

- [references/for-ai-agents.md](references/for-ai-agents.md) — **AI agent reference** (tool schemas, decision trees, patterns)
- [references/api-reference.md](references/api-reference.md) — **Complete API documentation** (all endpoints, parameters, response schemas)
- [references/platform-support.md](references/platform-support.md) — **Platform support guide** (YouTube, Vimeo, TikTok, social media, e-commerce)
- [references/troubleshooting.md](references/troubleshooting.md) — **Troubleshooting guide** (common errors, debugging tips)
- [references/image-generation.md](references/image-generation.md) — Image presets, styles, templates
- [references/mcp-clients.md](references/mcp-clients.md) — MCP client configurations

## [Additional Markdown]

### README.md

# OpenGraph.io Skill for Clawdbot

<p align="center">
  <img src="examples/opengraph-hero.jpg" alt="OpenGraph.io - Extract, Screenshot, Scrape, Query, Generate" width="700">
</p>

<p align="center">
  <a href="https://www.opengraph.io">Website</a> •
  <a href="https://dashboard.opengraph.io">Get API Key</a> •
  <a href="https://www.opengraph.io/documentation">API Docs</a>
</p>

---

## What is this?

A [Clawdbot](https://github.com/clawdbot/clawdbot) skill that gives your AI assistant the power to:

- 🔗 **Extract OpenGraph data** — Get titles, descriptions, images from any URL
- 📸 **Capture screenshots** — Render webpages as images
- 🌐 **Scrape content** — Fetch HTML with JavaScript rendering
- 🔍 **Extract elements** — Pull specific HTML elements (h1, p, etc.)
- 🤖 **Query pages** — Ask AI questions about any webpage
- 🎨 **Generate images** — Create diagrams, icons, social cards, QR codes

## Quick Start

### 1. Get your API key

Sign up at [dashboard.opengraph.io](https://dashboard.opengraph.io) and copy your App ID.

### 2. Install the skill

```bash
clawdbot skill install opengraph-io
```

### 3. Configure your API key

**Option A: Clawdbot config** (recommended)
```bash
clawdbot configure --section skills
# Select opengraph-io, enter your App ID
```

**Option B: Environment variable**
```bash
export OPENGRAPH_APP_ID="your-app-id"
```

**Option C: Config file**
```json5
// ~/.clawdbot/clawdbot.json
{
  "skills": {
    "entries": {
      "opengraph-io": {
        "apiKey": "your-app-id"
      }
    }
  }
}
```

### 4. Use it!

Just ask your AI assistant:

```
"Get the OG tags from https://github.com"
"Screenshot https://securecoders.com"  
"Generate a diagram: graph TD; A-->B-->C"
"Create a social card for my blog post about AI"
```

## Features

### Web Data Extraction

| Capability | Description |
|------------|-------------|
| **Unfurl URLs** | Extract OpenGraph, Twitter Cards, meta tags |
| **Screenshot** | Capture full-page or viewport screenshots |
| **Scrape** | Fetch HTML with JS rendering and proxy support |
| **Extract** | Pull specific elements in structured format |
| **Query** | Ask questions, get AI-powered answers |

### AI Image Generation

| Type | Examples |
|------|----------|
| **Diagrams** | Mermaid flowcharts, architecture diagrams, ERDs |
| **Icons** | App icons, logos, symbols |
| **Social Cards** | OG images, Twitter cards, LinkedIn banners |
| **QR Codes** | Styled QR codes with branding |
| **Illustrations** | Hero images, backgrounds, artwork |

**Style presets:** `github-dark`, `vercel`, `stripe`, `linear`, `neon-cyber`, and more.

**Aspect ratios:** `og-image`, `twitter-card`, `instagram-story`, `youtube-thumbnail`, and more.

## For Other AI Clients (MCP)

This skill wraps [opengraph-io-mcp](https://github.com/securecoders/opengraph-io-mcp), which works with any MCP-compatible client:

```bash
# Interactive setup for Cursor, Claude Desktop, VS Code, etc.
npx opengraph-io-mcp --client cursor --app-id YOUR_APP_ID
```

See [references/mcp-clients.md](references/mcp-clients.md) for detailed setup guides.

## Documentation

- [SKILL.md](SKILL.md) — Main skill documentation
- [references/image-generation.md](references/image-generation.md) — Image gen presets, styles, templates
- [references/mcp-clients.md](references/mcp-clients.md) — Setup for Claude, Cursor, VS Code, etc.

## Examples

### Extract metadata
```
User: "What's the OG image for https://stripe.com?"
Assistant: [fetches and returns OpenGraph data including image URL]
```

### Generate a diagram
```
User: "Create an architecture diagram for: User -> API Gateway -> Auth Service -> Database"
Assistant: [generates styled Mermaid diagram as PNG]
```

### Screenshot a page
```
User: "Screenshot https://linear.app and save it"
Assistant: [captures screenshot, provides image]
```

### Ask about a page
```
User: "What pricing tiers does https://notion.so offer?"
Assistant: [queries page with AI, returns structured answer]
```

### Scrape with proxy
```
User: "Scrape https://weather.com with proxy enabled"
Assistant: [fetches full HTML content via residential proxy, returns page data]
```

## Pricing

| Feature | Free Tier | Paid Plans |
|---------|-----------|------------|
| Web extraction (unfurl, scrape, screenshot) | ✅ 100/month | Unlimited |
| AI Query | ❌ | ✅ |
| **Image Generation** | ✅ **4/month** | Unlimited |

> **🎉 Try it free!** Get 4 premium image generations per month — no credit card required. [Sign up →](https://dashboard.opengraph.io/register)

### Paid Plans

| Plan | Requests/month | Price |
|------|----------------|-------|
| Starter | 10,000 | $29/mo |
| Growth | 100,000 | $99/mo |
| Enterprise | Unlimited | Custom |

Image generation: ~$0.01–$0.15 per image (billed separately via credits).

## Generated Examples

### OpenGraph.io Social Card

<p align="center">
  <img src="examples/social-card.jpg" alt="OpenGraph.io Social Card" width="600">
</p>

```
Generate a social card for OpenGraph.io - a web data extraction and AI image 
generation API. Include icons representing links/URLs, screenshots, code, and 
AI sparkles. Use a dark gradient background with blue and purple accents. 
Style: vercel, aspect ratio: og-image
```

### Architecture Diagram

<p align="center">
  <img src="examples/architecture-diagram.png" alt="Architecture Diagram" width="600">
</p>

```
Clean, professional enterprise architecture diagram. Crisp white background 
with blue (#0071CE) as primary color and yellow (#FFC220) accents. 
Horizontal flow: Left shows 'AI Assistant' card with Claude, Cursor, VSCode. 
Center shows 'MCP Server Tool Router' hub. Right shows 5 API service cards: 
Unfurl, Screenshot, Scrape, Query, Image Gen. Clean blue connecting lines 
with subtle yellow spark highlights at connection points. Flat design, 
minimal shadows, professional corporate aesthetic.

kind: social-card, aspectRatio: og-image, stylePreset: corporate,
brandColors: ["#0071CE", "#FFC220", "#FFFFFF"], quality: high
```

### DashDrop Signup Promo Card

<p align="center">
  <img src="examples/dashdrop-card.jpg" alt="DashDrop Gig Economy Signup Card" width="600">
</p>

```
Premium OpenGraph card for DashDrop grocery delivery app signup promotion. 
Fresh, clean aesthetic with vibrant green gradient background. Friendly 
delivery person carrying a paper grocery bag with fresh vegetables visible. 
Bold 'DashDrop' wordmark at top. Headline 'First 10 Deliveries FREE' 
prominently displayed. Include subtle illustrations of fresh produce 
(carrots, apples, leafy greens). Modern app-style design with rounded 
corners and soft shadows. Warm, inviting, and trustworthy feel.

kind: social-card, aspectRatio: og-image, stylePreset: startup,
brandColors: ["#0AAD05", "#FF7009", "#003D29"], quality: high
```

### Web Scraping with Proxy

Scrape geo-restricted or bot-protected sites through residential proxies:

```
User: "Scrape https://weather.com with proxy enabled"

API: GET /scrape/{url}?app_id=XXX&use_proxy=true

Response:
{
  "htmlContent": "<!DOCTYPE html><html>...",
  "url": "https://weather.com/",
  "statusCode": 200,
  "contentLength": 2830768
}
```

### App Marketing Card with QR Code

<p align="center">
  <img src="examples/qr-code.png" alt="TaskFlow App Marketing Card" width="600">
</p>

```
Premium app marketing card for TaskFlow productivity app. Dark gradient 
background. Left side shows iPhone mockup displaying the app interface. 
Center has 'TaskFlow' headline with tagline 'Organize Your Life'. Right 
side features QR code with 'Scan to Download' and App Store badge. 
Decorative productivity icons. Modern SaaS aesthetic.

kind: social-card, aspectRatio: og-image, stylePreset: vercel,
brandColors: ["#6366F1", "#8B5CF6", "#0F172A"], quality: high
```

See [examples/EXAMPLES.md](examples/EXAMPLES.md) for more prompts, settings, and details.

## Support

- 📖 [OpenGraph.io Documentation](https://www.opengraph.io/documentation)
- 💬 [Clawdbot Discord](https://discord.com/invite/clawd)
- 🐛 [Report Issues](https://github.com/securecoders/opengraph-io-skill/issues)

## License

MIT

---

<p align="center">
  Made with 🎯 by <a href="https://securecoders.com">SecureCoders</a>
</p>

### examples/EXAMPLES.md

# OpenGraph.io Skill Examples

Real examples generated with the OpenGraph.io skill.

---

## 1. Hero Banner

**Prompt:**
> "Premium hero banner for OpenGraph.io MCP service. Dark gradient background from deep navy to black. Center shows 'OpenGraph.io' wordmark in clean white typography. Below it, five elegant glass-morphism icon cards in a horizontal row representing the core features: Link/URL icon (unfurl), Camera icon (screenshot), Code brackets (scrape), Brain/AI icon (query), and Paintbrush/Image icon (generate). Subtle glowing blue and purple accent lines connecting the icons. Modern, professional SaaS aesthetic."

**Settings:**
- kind: `social-card`
- aspectRatio: `og-image` (1200×630)
- stylePreset: `vercel`
- brandColors: `["#6366F1", "#8B5CF6", "#0F172A"]`
- quality: `high`

**Result:**

![OpenGraph.io Hero](https://raw.githubusercontent.com/securecoders/opengraph-io-skill/main/examples/opengraph-hero.jpg)

---

## 2. OpenGraph.io Social Card

**Prompt:**
> "A modern social media card for OpenGraph.io - a web data extraction and AI image generation API. Show icons for link/URL, screenshot camera, code brackets, and sparkles for AI. Use a dark gradient background with blue and purple accents."

**Settings:**
- kind: `social-card`
- aspectRatio: `og-image` (1200×630)
- stylePreset: `vercel`
- quality: `high`

**Result:**

![OpenGraph.io Social Card](https://raw.githubusercontent.com/securecoders/opengraph-io-skill/main/examples/social-card.jpg)

---

## 3. Architecture Diagram

**Prompt:**
> "Clean, professional enterprise architecture diagram. Crisp white background with blue (#0071CE) as primary color and yellow (#FFC220) accents. Horizontal flow: Left shows 'AI Assistant' card with Claude, Cursor, VSCode. Center shows 'MCP Server Tool Router' hub. Right shows 5 API service cards: Unfurl, Screenshot, Scrape, Query, Image Gen. Clean blue connecting lines with subtle yellow spark highlights at connection points. Flat design, minimal shadows, professional corporate aesthetic."

**Settings:**
- kind: `social-card`
- aspectRatio: `og-image` (1200×630)
- stylePreset: `corporate`
- brandColors: `["#0071CE", "#FFC220", "#FFFFFF"]`
- quality: `high`

**Result:**

![Architecture Diagram](https://raw.githubusercontent.com/securecoders/opengraph-io-skill/main/examples/architecture-diagram.png)

---

## 4. Gig-Economy Promo Card

**Prompt:**
> "Premium OpenGraph card for DashDrop grocery delivery app signup promotion. Fresh, clean aesthetic with vibrant green gradient background. Friendly delivery person carrying a paper grocery bag with fresh vegetables visible. Bold 'DashDrop' wordmark at top. Headline 'First 10 Deliveries FREE' prominently displayed. Include subtle illustrations of fresh produce (carrots, apples, leafy greens). Modern app-style design with rounded corners and soft shadows. Warm, inviting, and trustworthy feel."

**Settings:**
- kind: `social-card`
- aspectRatio: `og-image` (1200×630)
- stylePreset: `startup`
- brandColors: `["#0AAD05", "#FF7009", "#003D29"]`
- quality: `high`

**Result:**

![DashDrop Promo Card](https://raw.githubusercontent.com/securecoders/opengraph-io-skill/main/examples/dashdrop-card.jpg)

---

## 5. Web Data Extraction

**Task:** Extract metadata and capture screenshot from SecureCoders.com

### OpenGraph Data
```json
{
  "title": "SecureCoders - Expert Cybersecurity Services & Penetration Testing",
  "description": "Protect your business with expert cybersecurity services...",
  "image": "https://securecoders.com/sc-icon-large.webp",
  "type": "website"
}
```

### Screenshot
![SecureCoders Screenshot](https://og-screenshots-prod.s3.amazonaws.com/1366x768/light/banner_block/partial_page/80/40776f4af51dec793046ffb507fefac2197ec353b5921864d2edb616275e897e/none/none.jpeg)

---

## 6. Web Scraping with Proxy

**Task:** Scrape weather.com through a residential proxy to avoid geo-blocking

**Request:**
```
"Scrape https://weather.com with proxy enabled"
```

**API Call:**
```
GET /scrape/https%3A%2F%2Fweather.com?app_id=XXX&use_proxy=true
```

**Response (truncated):**
```json
{
  "htmlContent": "<!DOCTYPE html><html lang=\"en-US\"><head><meta charset=\"utf-8\"/>...",
  "url": "https://weather.com/",
  "statusCode": 200,
  "contentType": "text/html; charset=utf-8",
  "contentLength": 2830768
}
```

**Use Cases:**
- Scraping sites with geo-restrictions
- Avoiding rate limiting on high-volume requests
- Accessing region-specific content
- Bypassing bot detection

---

## 7. App Marketing Card with QR Code

**Prompt:**
> "Premium app marketing card for TaskFlow productivity app. Dark gradient background from navy to black. Left side shows iPhone mockup displaying the TaskFlow app interface with a clean task list UI. Center has bold headline 'TaskFlow' with tagline 'Organize Your Life'. Right side features a prominent QR code with 'Scan to Download' text and App Store badge below. Scattered decorative elements: checkmarks, calendar icons, productivity symbols. Modern SaaS aesthetic with blue and purple accent glows. Professional app store marketing quality."

**Settings:**
- kind: `social-card`
- aspectRatio: `og-image` (1200×630)
- stylePreset: `vercel`
- brandColors: `["#6366F1", "#8B5CF6", "#0F172A"]`
- quality: `high`

**Result:**

![TaskFlow App Marketing Card](https://raw.githubusercontent.com/securecoders/opengraph-io-skill/main/examples/qr-code.png)

---

## Try These Prompts

### Social Cards
- "Create a launch announcement card for a new AI product"
- "Generate a blog post header about machine learning"
- "Design a Twitter card for a tech conference"

### Diagrams
- "Create a CI/CD pipeline diagram: Code → Build → Test → Deploy → Monitor"
- "Generate an OAuth2 authentication flow"
- "Design a microservices architecture for an e-commerce app"

### Icons
- "A modern app icon for a productivity tool"
- "A minimalist logo for a cloud storage service"
- "A fintech app icon with a dollar sign"

### QR Codes
- "Generate a QR code for https://opengraph.io with tech styling"
- "Create a branded QR code with gradient background"

---

## Iteration Example

Start with a basic icon, then refine:

1. **Initial:** "A simple cloud icon"
2. **Iterate:** "Add a gradient from blue to purple"
3. **Iterate:** "Make it more 3D with subtle shadows"
4. **Iterate:** "Add small sparkles around it"

Each iteration builds on the previous asset, maintaining consistency while improving.

### references/api-reference.md

# API Reference

Complete reference for all OpenGraph.io API endpoints and parameters.

## Base URLs

| Service | Base URL |
|---------|----------|
| Web Data APIs | `https://opengraph.io/api/1.1/` |
| Image Generation | `https://opengraph.io/image-agent/` |

**Authentication:** All requests require `app_id` as a query parameter.

```bash
curl "https://opengraph.io/api/1.1/site/{url}?app_id=YOUR_APP_ID"
```

---

## Web Data Endpoints

### GET /site/{url} — Extract OpenGraph Data

The primary endpoint for extracting metadata, OpenGraph tags, and inferred data from any URL.

**URL Format:**
```
GET /site/{encoded_url}?app_id=XXX
```

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `app_id` | string | required | Your API key |
| `full_render` | boolean | `false` | Use headless browser for JavaScript-heavy sites |
| `cache_ok` | boolean | `true` | Allow cached responses (faster) |
| `use_proxy` | boolean | `false` | Route through residential proxy |
| `use_premium` | boolean | `false` | Use premium proxy tier |
| `use_superior` | boolean | `false` | Use superior proxy tier |
| `auto_proxy` | boolean | `false` | Auto-escalate to proxy on failure |
| `accept_lang` | string | `en-US,en;q=0.9` | Accept-Language header value |
| `max_cache_age` | int | `432000000` | Max cache age in milliseconds |

**Response Structure:**

```json
{
  "hybridGraph": {
    "title": "Page Title",
    "description": "Meta description or OG description",
    "type": "website",
    "image": "https://example.com/image.jpg",
    "imageSecureUrl": "https://example.com/image.jpg",
    "imageWidth": 1200,
    "imageHeight": 630,
    "url": "https://example.com",
    "favicon": "https://example.com/favicon.ico",
    "site_name": "Example Site",
    
    // Video-specific (YouTube, Vimeo, etc.)
    "video": "https://www.youtube.com/embed/VIDEO_ID",
    "articleLikes": "18769272",
    "articleComments": "2416252", 
    "articleViews": "1738229652",
    "profileUsername": "Channel Name"
  },
  "openGraph": {
    // Raw OpenGraph tags as found on page
    // Returns {"error": "No OpenGraph Tags Found"} if none
  },
  "htmlInferred": {
    // Data inferred from HTML when OG tags missing
    // Same structure as hybridGraph
  },
  "requestInfo": {
    "redirects": 0,
    "host": "https://example.com",
    "responseCode": 200,
    "cache_ok": true,
    "full_render": false,
    "use_proxy": false,
    "requestCount": 1
  },
  "is_cache": true,
  "url": "https://example.com",
  "timestamp": "2026-02-03T12:00:00.000Z"
}
```

**Response Fields Explained:**

| Field | Description |
|-------|-------------|
| `hybridGraph` | Best available data — combines OG tags with inferred data |
| `openGraph` | Raw OpenGraph tags exactly as found on the page |
| `htmlInferred` | Data inferred from HTML elements when OG tags are missing |
| `requestInfo` | Request metadata (response code, cache status, etc.) |

**Example — Basic Request:**
```bash
curl -s "https://opengraph.io/api/1.1/site/$(echo -n 'https://github.com' | jq -sRr @uri)?app_id=${OPENGRAPH_APP_ID}"
```

**Example — JavaScript-heavy site:**
```bash
curl -s "https://opengraph.io/api/1.1/site/$(echo -n 'https://spa-app.com' | jq -sRr @uri)?app_id=${OPENGRAPH_APP_ID}&full_render=true"
```

**Example — Geo-blocked content:**
```bash
curl -s "https://opengraph.io/api/1.1/site/$(echo -n 'https://region-locked.com' | jq -sRr @uri)?app_id=${OPENGRAPH_APP_ID}&use_proxy=true"
```

---

### GET /scrape/{url} — Fetch Rendered HTML

Fetch the full HTML content of a page, optionally with JavaScript rendering.

**URL Format:**
```
GET /scrape/{encoded_url}?app_id=XXX
```

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `app_id` | string | required | Your API key |
| `full_render` | boolean | `false` | Render JavaScript before returning HTML |
| `use_proxy` | boolean | `false` | Route through residential proxy |
| `accept_lang` | string | `en-US,en;q=0.9` | Accept-Language header |
| `cache_ok` | boolean | `true` | Allow cached responses |

**Response:**
```json
{
  "html": "<!DOCTYPE html><html>...</html>",
  "requestInfo": { ... }
}
```

**Example:**
```bash
curl -s "https://opengraph.io/api/1.1/scrape/$(echo -n 'https://example.com' | jq -sRr @uri)?app_id=${OPENGRAPH_APP_ID}&full_render=true"
```

---

### GET /screenshot/{url} — Capture Screenshot

Capture a visual screenshot of any webpage.

**URL Format:**
```
GET /screenshot/{encoded_url}?app_id=XXX
```

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `app_id` | string | required | Your API key |
| `dimensions` | string | `lg` | Size preset: `sm`, `md`, `lg`, `xl` |
| `width` | int | varies | Custom width in pixels |
| `height` | int | varies | Custom height in pixels |
| `quality` | int | `80` | JPEG quality (1-100) |
| `full_page` | boolean | `false` | Capture full page vs viewport only |
| `use_proxy` | boolean | `false` | Route through proxy |

**Dimension Presets:**

| Preset | Width | Height |
|--------|-------|--------|
| `sm` | 640 | 480 |
| `md` | 800 | 600 |
| `lg` | 1200 | 630 |
| `xl` | 1920 | 1080 |

**Response:**
```json
{
  "screenshotUrl": "https://cdn.opengraph.io/screenshots/abc123.jpg",
  "requestInfo": { ... }
}
```

**Example — OG-sized screenshot:**
```bash
curl -s "https://opengraph.io/api/1.1/screenshot/$(echo -n 'https://example.com' | jq -sRr @uri)?app_id=${OPENGRAPH_APP_ID}&dimensions=lg"
```

**Example — Full page:**
```bash
curl -s "https://opengraph.io/api/1.1/screenshot/$(echo -n 'https://example.com' | jq -sRr @uri)?app_id=${OPENGRAPH_APP_ID}&full_page=true"
```

---

### GET /extract/{url} — Extract HTML Elements

Extract specific HTML elements from a page (headings, paragraphs, links, etc.).

**URL Format:**
```
GET /extract/{encoded_url}?app_id=XXX&html_elements=h1,h2,p
```

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `app_id` | string | required | Your API key |
| `html_elements` | string | required | Comma-separated HTML tags to extract |
| `full_render` | boolean | `false` | Render JavaScript first |
| `use_proxy` | boolean | `false` | Route through proxy |

**Supported Elements:**
`h1`, `h2`, `h3`, `h4`, `h5`, `h6`, `p`, `a`, `img`, `li`, `span`, `div`, `article`, `section`, `table`, `tr`, `td`, `th`

**Response:**
```json
{
  "tags": [
    {
      "tag": "h1",
      "innerText": "Main Heading",
      "position": 0,
      "attributes": {
        "class": "title"
      }
    },
    {
      "tag": "h2", 
      "innerText": "Section Heading",
      "position": 1
    },
    {
      "tag": "p",
      "innerText": "Paragraph content...",
      "position": 2
    }
  ],
  "requestInfo": { ... }
}
```

**Example — Extract headings:**
```bash
curl -s "https://opengraph.io/api/1.1/extract/$(echo -n 'https://example.com' | jq -sRr @uri)?app_id=${OPENGRAPH_APP_ID}&html_elements=h1,h2,h3"
```

**Example — Extract links:**
```bash
curl -s "https://opengraph.io/api/1.1/extract/$(echo -n 'https://example.com' | jq -sRr @uri)?app_id=${OPENGRAPH_APP_ID}&html_elements=a"
```

---

### POST /query/{url} — AI-Powered Page Analysis

Ask questions about a webpage using AI. Returns structured answers.

> ⚠️ **Paid feature** — Not available on free tier.

**URL Format:**
```
POST /query/{encoded_url}?app_id=XXX
Content-Type: application/json
```

**Request Body:**

```json
{
  "query": "What services does this company offer?",
  "responseStructure": {
    "type": "object",
    "properties": {
      "services": {
        "type": "array",
        "items": { "type": "string" }
      },
      "pricing": { "type": "string" }
    }
  }
}
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `query` | string | yes | Question to ask about the page |
| `responseStructure` | object | no | JSON Schema for structured response |

**Response:**
```json
{
  "answer": {
    "services": ["Web Development", "API Integration", "Consulting"],
    "pricing": "Contact for quote"
  },
  "confidence": 0.92,
  "requestInfo": { ... }
}
```

**Example:**
```bash
curl -s -X POST "https://opengraph.io/api/1.1/query/$(echo -n 'https://example.com' | jq -sRr @uri)?app_id=${OPENGRAPH_APP_ID}" \
  -H "Content-Type: application/json" \
  -d '{"query": "What is the main product sold on this page?"}'
```

---

## Image Generation Endpoints

### POST /sessions — Create Session

Create a new image generation session.

**Request:**
```json
POST /sessions?app_id=XXX
Content-Type: application/json

{
  "name": "my-project-images"
}
```

**Response:**
```json
{
  "sessionId": "sess_abc123xyz",
  "name": "my-project-images",
  "createdAt": "2026-02-03T12:00:00.000Z"
}
```

---

### POST /sessions/{sessionId}/generate — Generate Image

Generate a new image in a session.

**Request:**
```json
POST /sessions/{sessionId}/generate?app_id=XXX
Content-Type: application/json

{
  "prompt": "Modern tech company logo with abstract geometric shapes",
  "kind": "icon",
  "aspectRatio": "square",
  "quality": "high",
  "stylePreset": "vercel",
  "brandColors": ["#0070F3", "#000000"],
  "transparent": true
}
```

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `prompt` | string | required | Image description or diagram code |
| `kind` | string | `illustration` | Image type (see below) |
| `aspectRatio` | string | `square` | Output dimensions (see below) |
| `quality` | string | `medium` | `low`, `medium`, `high`, `fast` |
| `stylePreset` | string | — | Style template (see below) |
| `brandColors` | array | — | Array of hex colors |
| `stylePreferences` | string | — | Additional style guidance |
| `outputStyle` | string | `standard` | `draft`, `standard`, `premium` |
| `transparent` | boolean | `false` | Transparent background |
| `autoCrop` | boolean | `false` | Auto-crop whitespace |

**Image Kinds:**

| Kind | Use Case |
|------|----------|
| `illustration` | General images, marketing assets |
| `diagram` | Technical diagrams, flowcharts |
| `icon` | App icons, logos |
| `social-card` | OG images, Twitter cards |
| `qr-code` | Basic QR codes |

**Aspect Ratios:**

| Preset | Dimensions | Use Case |
|--------|------------|----------|
| `square` | 1024×1024 | General, Instagram |
| `og-image` | 1200×630 | OpenGraph, Facebook |
| `twitter-card` | 1200×600 | Twitter |
| `instagram-story` | 1080×1920 | Stories, Reels |
| `wide` | 1920×1080 | Presentations |
| `portrait` | 1080×1350 | Instagram portrait |
| `icon-large` | 512×512 | App icons |
| `icon-small` | 256×256 | Small icons |

**Style Presets:**

| Preset | Description |
|--------|-------------|
| `github-dark` | Dark mode, developer aesthetic |
| `vercel` | Modern, gradient, sleek |
| `stripe` | Professional, fintech |
| `neon-cyber` | Cyberpunk, glowing effects |
| `pastel` | Soft, friendly colors |
| `minimal-mono` | Black/white, typography focus |

**Diagram-Specific Parameters:**

| Parameter | Type | Description |
|-----------|------|-------------|
| `diagramCode` | string | Mermaid/D2/Vega syntax |
| `diagramFormat` | string | `mermaid`, `d2`, `vega` |
| `diagramTemplate` | string | Template name |

**Response:**
```json
{
  "sessionId": "sess_abc123",
  "assetId": "asset_xyz789",
  "status": "succeeded",
  "url": "/assets/asset_xyz789/file",
  "width": 1024,
  "height": 1024,
  "usage": {
    "totalCostUsd": 0.05
  }
}
```

---

### POST /sessions/{sessionId}/iterate — Refine Image

Modify an existing generated image.

**Request:**
```json
POST /sessions/{sessionId}/iterate?app_id=XXX
Content-Type: application/json

{
  "assetId": "asset_xyz789",
  "prompt": "Change the background to dark blue and add a subtle glow effect"
}
```

**Response:** Same as generate endpoint.

---

### GET /sessions/{sessionId} — Get Session

Retrieve session details and asset history.

**Response:**
```json
{
  "sessionId": "sess_abc123",
  "name": "my-project-images",
  "assets": [
    {
      "assetId": "asset_xyz789",
      "prompt": "...",
      "status": "succeeded",
      "createdAt": "2026-02-03T12:00:00.000Z"
    }
  ],
  "createdAt": "2026-02-03T11:55:00.000Z"
}
```

---

### GET /assets/{assetId}/file — Download Image

Download the generated image file.

**Response:** Binary image data (PNG or JPEG).

**Example:**
```bash
curl -s "https://opengraph.io/image-agent/assets/asset_xyz789/file?app_id=${OPENGRAPH_APP_ID}" -o output.png
```

---

## Error Codes

| Code | HTTP Status | Description |
|------|-------------|-------------|
| -9 | 401 | API key required |
| 101 | 401 | Invalid API key |
| 102 | 429 | Rate limit exceeded |
| 103 | 400 | Invalid URL format |
| 104 | 502 | Target site unreachable |
| 105 | 504 | Request timeout |
| 106 | 400 | Invalid parameters |

**Error Response Format:**
```json
{
  "error": {
    "code": 102,
    "message": "Rate limit exceeded. Please upgrade your plan or wait."
  }
}
```

---

## Rate Limits

Rate limits vary by plan. Check response headers:

```
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1706547200
```

| Header | Description |
|--------|-------------|
| `X-RateLimit-Limit` | Requests allowed per window |
| `X-RateLimit-Remaining` | Requests remaining |
| `X-RateLimit-Reset` | Unix timestamp when limit resets |

---

## Pricing Tiers

| Feature | Free Tier | Paid Plans |
|---------|-----------|------------|
| Site/Unfurl | 100/month | Based on plan |
| Screenshot | 100/month | Based on plan |
| Scrape | 100/month | Based on plan |
| Extract | 100/month | Based on plan |
| Query (AI) | ❌ | ✅ |
| Image Generation | 4/month | Based on plan |

See [dashboard.opengraph.io](https://dashboard.opengraph.io) for current pricing.

### references/for-ai-agents.md

# For AI Agents

This reference is optimized for AI assistants using the OpenGraph.io APIs. It contains decision trees, patterns, and detailed parameter documentation.

## API Overview

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/site/{url}` | GET | Extract OpenGraph/meta tags |
| `/scrape/{url}` | GET | Fetch rendered HTML |
| `/screenshot/{url}` | GET | Capture webpage screenshot |
| `/extract/{url}` | GET | Pull specific HTML elements |
| `/query/{url}` | POST | Ask AI questions about a page |
| `/image-agent/sessions` | POST | Create image generation session |
| `/image-agent/sessions/{id}/generate` | POST | Generate an image |
| `/image-agent/sessions/{id}/iterate` | POST | Refine an existing image |
| `/image-agent/assets/{id}/file` | GET | Download generated image |

Base URLs:
- Web data: `https://opengraph.io/api/1.1/`
- Image generation: `https://opengraph.io/image-agent/`

All requests require `app_id` query parameter.

---

## Decision Trees

### "I need data from a URL"

```
Is it meta tags / link preview data?
  → GET /site/{url}

Is it raw HTML content?
  → GET /scrape/{url} (add use_proxy=true if geo-blocked)

Is it specific elements (headings, links, etc.)?
  → GET /extract/{url}?html_elements=h1,h2,p

Is it a complex question about the page?
  → POST /query/{url} (paid feature)

Is it a visual screenshot?
  → GET /screenshot/{url}
```

### "I need to generate an image"

```
Is it a technical diagram (flowchart, architecture, ERD)?
  → kind: "diagram"
  → Prefer diagramCode + diagramFormat for control
  → Use outputStyle: "standard" (premium may alter layout)

Is it an icon or logo?
  → kind: "icon"
  → Set transparent: true

Is it a social media image (OG, Twitter card)?
  → kind: "social-card"
  → Use appropriate aspectRatio

Is it a basic QR code?
  → kind: "qr-code"

Is it a premium QR marketing card with design elements?
  → kind: "illustration"
  → Describe the full design in prompt (gradients, CTAs, mockups)
  → Use outputStyle: "premium"

Is it a general illustration?
  → kind: "illustration"
  → Be descriptive in prompt
```

---

## Image Generation Parameters

### Required
```json
{
  "prompt": "Description of image OR diagram syntax"
}
```

### Optional Parameters

**Type & Dimensions:**
```json
{
  "kind": "illustration | diagram | icon | social-card | qr-code",
  "aspectRatio": "og-image | twitter-card | square | wide | portrait | icon-large | ..."
}
```

**Styling:**
```json
{
  "stylePreset": "github-dark | vercel | stripe | neon-cyber | pastel | minimal-mono | ...",
  "brandColors": ["#0033A0", "#FF8C00"],
  "stylePreferences": "modern, minimalist, corporate",
  "outputStyle": "draft | standard | premium"
}
```

**Diagrams:**
```json
{
  "diagramCode": "flowchart LR\n  A-->B-->C",
  "diagramFormat": "mermaid | d2 | vega",
  "diagramTemplate": "auth-flow | microservices | ci-cd | ..."
}
```

**Quality & Output:**
```json
{
  "quality": "low | medium | high | fast",
  "transparent": true,
  "autoCrop": true
}
```

---

## QR Code Generation

### Basic QR Code
Just the functional QR code with minimal styling.

```json
{
  "prompt": "QR code for https://example.com",
  "kind": "qr-code"
}
```

### Premium QR Marketing Card
Complete marketing asset with QR embedded in professional design.

```json
{
  "prompt": "Premium marketing card with QR code for https://myapp.com/download, cosmic purple gradient background with floating 3D spheres, glowing accents, 'SCAN TO DOWNLOAD' call-to-action text below the code",
  "kind": "illustration",
  "aspectRatio": "square",
  "outputStyle": "premium",
  "brandColors": ["#6B4CE6", "#9B6DFF", "#E0D4FF"],
  "stylePreferences": "modern, cosmic, premium marketing, 3D elements, particle effects"
}
```

### Premium QR Examples

**App Store Download Card:**
```json
{
  "prompt": "App download marketing card with QR code linking to app store, iPhone mockup showing the app interface, modern gradient background, 'Download Now' CTA",
  "kind": "illustration",
  "aspectRatio": "og-image",
  "outputStyle": "premium",
  "brandColors": ["#0066FF", "#00D4AA"]
}
```

**Restaurant Menu QR:**
```json
{
  "prompt": "Restaurant menu QR card with elegant design, marble texture background, gold accents, 'VIEW MENU' text, upscale dining aesthetic",
  "kind": "illustration",
  "aspectRatio": "square",
  "outputStyle": "premium",
  "brandColors": ["#1a1a1a", "#C9A962"]
}
```

---

## Common Patterns

### Blog Hero Image
```json
{
  "prompt": "Modern illustration of [topic] with [style description]",
  "kind": "illustration",
  "aspectRatio": "og-image",
  "brandColors": ["#primary", "#secondary"],
  "outputStyle": "premium"
}
```

### Architecture Diagram (Reliable)
```json
{
  "diagramCode": "flowchart LR\n  A[Client] --> B[API Gateway]\n  B --> C[Auth Service]\n  B --> D[Core Service]",
  "diagramFormat": "mermaid",
  "kind": "diagram",
  "aspectRatio": "og-image",
  "brandColors": ["#0033A0", "#00A3E0"],
  "outputStyle": "standard"
}
```

### App Icon
```json
{
  "prompt": "Modern fintech app icon, dollar sign symbol, clean design",
  "kind": "icon",
  "transparent": true,
  "aspectRatio": "icon-large",
  "stylePreset": "stripe"
}
```

---

## Gotchas & Edge Cases

### ❌ Don't mix diagram syntax with description in prompt
```json
// WRONG - will fail
{
  "prompt": "graph LR A-->B Create a beautiful premium diagram"
}

// CORRECT - use diagramCode for syntax
{
  "diagramCode": "graph LR\n  A-->B",
  "diagramFormat": "mermaid",
  "stylePreferences": "beautiful, premium"
}
```

### ❌ Don't use premium for structure-critical diagrams
Premium output uses AI polish which may alter layout. Use `"outputStyle": "standard"` for diagrams where structure matters.

### ✅ Save sessionId and assetId
You'll need these for iteration and downloading.

### ✅ Use diagramCode for programmatic diagrams
If you're building Mermaid/D2 syntax programmatically, use `diagramCode` + `diagramFormat` to bypass AI generation.

### ⚠️ Free tier limits
- 100/month: Site, Screenshot, Scrape, Extract
- 4/month: Image Generation
- Query: Paid only

---

## Error Handling

| Error | Cause | Solution |
|-------|-------|----------|
| "Invalid diagram syntax" | Malformed Mermaid/D2/Vega | Fix syntax, validate locally first |
| "Rate limit exceeded" | Hit plan limits | Check dashboard, upgrade or wait |
| "Invalid URL" | Malformed or unreachable URL | Verify URL is accessible |
| "API key required" | Missing app_id | Add app_id query parameter |

---

## Aspect Ratio Quick Reference

| Preset | Dimensions | Use case |
|--------|------------|----------|
| `og-image` | 1200×630 | OpenGraph/Facebook |
| `twitter-card` | 1200×600 | Twitter cards |
| `instagram-square` | 1080×1080 | Instagram feed |
| `instagram-story` | 1080×1920 | Stories/Reels |
| `square` | 1:1 | General square |
| `wide` | 16:9 | Presentations |
| `icon-large` | 512×512 | App icons |

## Style Preset Quick Reference

| Preset | Vibe |
|--------|------|
| `github-dark` | Dark mode, monospace, developer |
| `vercel` | Modern, gradient, sleek |
| `stripe` | Professional, fintech |
| `neon-cyber` | Cyberpunk, glowing |
| `pastel` | Soft, friendly |
| `minimal-mono` | Black/white, typography |

### references/image-generation.md

# Image Generation Reference

OpenGraph.io's image generation API creates professional images via AI.

## Image Types (`kind`)

| Kind | Description | Best for |
|------|-------------|----------|
| `illustration` | General AI-generated images | Hero images, backgrounds, **premium QR marketing cards** |
| `diagram` | Technical diagrams from Mermaid/D2/Vega | Architecture, flows, ERDs |
| `icon` | App icons and logos | Branding, UI elements |
| `social-card` | OG images for social sharing | Blog posts, link previews |
| `qr-code` | Basic functional QR codes | Simple QR code generation |

## QR Code Options

**Basic QR Code** (`kind: "qr-code"`):  
Generates just the functional QR code with minimal styling. Use when you need to embed the code in your own designs.

**Premium QR Marketing Card** (`kind: "illustration"`):  
Generates a complete marketing asset with the QR code as part of a professionally designed composition - gradients, 3D elements, CTAs, device mockups, etc. Describe the full design in your prompt.

Example premium QR prompt:
```
"Premium marketing card with QR code for https://myapp.com, cosmic purple gradient 
with floating 3D spheres, glowing accents, 'SCAN TO DOWNLOAD' call-to-action"

kind: "illustration"
aspectRatio: "square"
outputStyle: "premium"
brandColors: ["#6B4CE6", "#9B6DFF"]
```

## Aspect Ratio Presets

### Social Media
| Preset | Dimensions | Use case |
|--------|------------|----------|
| `og-image` | 1200×630 | OpenGraph/Facebook |
| `twitter-card` | 1200×600 | Twitter cards |
| `twitter-post` | 1200×675 | Twitter posts |
| `linkedin-post` | 1200×627 | LinkedIn |
| `instagram-square` | 1080×1080 | Instagram feed |
| `instagram-portrait` | 1080×1350 | Instagram portrait |
| `instagram-story` | 1080×1920 | Instagram/TikTok stories |
| `youtube-thumbnail` | 1280×720 | YouTube |

### Standard
| Preset | Ratio | Use case |
|--------|-------|----------|
| `wide` | 16:9 | Presentations, banners |
| `square` | 1:1 | Avatars, thumbnails |
| `portrait` | 3:4 | Posters, mobile |

### Icons
| Preset | Size | Use case |
|--------|------|----------|
| `icon-small` | 64×64 | Favicons |
| `icon-medium` | 256×256 | App icons |
| `icon-large` | 512×512 | High-res icons |

## Style Presets

| Preset | Vibe |
|--------|------|
| `github-dark` | Dark mode, monospace, developer |
| `github-light` | Light mode, clean, minimal |
| `notion` | Warm, readable, productivity |
| `vercel` | Modern, gradient, sleek |
| `linear` | Purple accents, SaaS |
| `stripe` | Professional, fintech |
| `neon-cyber` | Cyberpunk, glowing |
| `pastel` | Soft, friendly |
| `minimal-mono` | Black/white, typography |
| `corporate` | Traditional, trustworthy |
| `startup` | Bold, energetic |
| `documentation` | Technical, clear |
| `technical` | Engineering, precise |

## Diagram Syntax

| Syntax | Description |
|--------|-------------|
| `mermaid` | Flowcharts, sequences, ERDs |
| `d2` | Declarative diagrams |
| `vega` | Data visualizations |

## Diagram Templates

Pre-built diagram structures:

| Template | Description |
|----------|-------------|
| `auth-flow` | Authentication sequence |
| `oauth2-flow` | OAuth 2.0 flow |
| `crud-api` | REST API structure |
| `microservices` | Service architecture |
| `ci-cd` | CI/CD pipeline |
| `gitflow` | Git branching strategy |
| `database-schema` | ERD structure |
| `state-machine` | State transitions |
| `user-journey` | User flow map |
| `cloud-architecture` | AWS/GCP/Azure setup |
| `system-context` | C4 context diagram |

## Quality Options

| Quality | Speed | Cost | Use case |
|---------|-------|------|----------|
| `fast` | ~5s | $ | Drafts, iteration |
| `low` | ~10s | $ | Quick previews |
| `medium` | ~20s | $$ | General use |
| `high` | ~40s | $$$ | Final assets |

## Output Styles

| Style | Description |
|-------|-------------|
| `draft` | Quick, unpolished |
| `standard` | Balanced quality |
| `premium` | Polished, production-ready |

## Example Prompts

### Social Card
```
Generate a social card for "How to Build AI Agents" 
- kind: social-card
- aspectRatio: og-image
- stylePreset: vercel
- brandColors: ["#0070F3", "#000000"]
```

### Architecture Diagram
```
Create a diagram: graph TD; User-->API; API-->Auth; API-->DB
- kind: diagram
- diagramSyntax: mermaid
- stylePreset: github-dark
- diagramTemplate: microservices
```

### App Icon
```
Generate a modern fintech app icon with a dollar sign
- kind: icon
- aspectRatio: icon-large
- stylePreset: stripe
```

## Iteration

Refine images by referencing the `sessionId` and `assetId`:

```
"Change the background to blue" (with sessionId/assetId)
"Add a gradient" 
"Remove the text"
"Make it more minimal"
```

## Pricing

Costs are per-generation and vary by quality/complexity:
- Icons: ~$0.01–$0.05
- Diagrams: ~$0.01–$0.02
- Illustrations: ~$0.10–$0.20
- Premium output: +50%

Usage is tracked via your OpenGraph.io dashboard.

### references/mcp-clients.md

# MCP Client Setup

Configure OpenGraph.io MCP server for various AI clients.

## Quick Install (Recommended)

The interactive CLI auto-configures your client:

```bash
npx opengraph-io-mcp --client cursor --app-id YOUR_APP_ID
```

Supported clients: `cursor`, `claude-desktop`, `windsurf`, `vscode`, `zed`, `jetbrains`, `cline`

## Manual Configuration

### Claude Desktop

Config location:
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "opengraph": {
      "command": "npx",
      "args": ["-y", "opengraph-io-mcp"],
      "env": {
        "OPENGRAPH_APP_ID": "YOUR_APP_ID"
      }
    }
  }
}
```

### Claude Code

One-command installation:

```bash
claude mcp add --transport stdio --env OPENGRAPH_APP_ID=YOUR_APP_ID opengraph -- npx -y opengraph-io-mcp
```

### Cursor

Config location: `~/.cursor/mcp.json`

```json
{
  "mcpServers": {
    "opengraph": {
      "command": "npx",
      "args": ["-y", "opengraph-io-mcp"],
      "env": {
        "OPENGRAPH_APP_ID": "YOUR_APP_ID"
      }
    }
  }
}
```

### VS Code

Config location: `.vscode/mcp.json` (project) or User Settings

```json
{
  "inputs": [
    {
      "type": "promptString",
      "id": "opengraph-app-id",
      "description": "OpenGraph App ID",
      "password": true
    }
  ],
  "servers": {
    "opengraph": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "opengraph-io-mcp"],
      "env": {
        "OPENGRAPH_APP_ID": "${input:opengraph-app-id}"
      }
    }
  }
}
```

### Windsurf

Config location: `~/.codeium/windsurf/mcp_config.json`

```json
{
  "mcpServers": {
    "opengraph": {
      "command": "npx",
      "args": ["-y", "opengraph-io-mcp"],
      "env": {
        "OPENGRAPH_APP_ID": "YOUR_APP_ID"
      }
    }
  }
}
```

### JetBrains AI Assistant

Add to your JetBrains AI Assistant MCP configuration:

```json
{
  "mcpServers": {
    "opengraph": {
      "command": "npx",
      "args": ["-y", "opengraph-io-mcp"],
      "env": {
        "OPENGRAPH_APP_ID": "YOUR_APP_ID"
      }
    }
  }
}
```

### Zed

Config location: `~/.config/zed/settings.json`

Note: Zed uses `context_servers` instead of `mcpServers`:

```json
{
  "context_servers": {
    "opengraph": {
      "command": "npx",
      "args": ["-y", "opengraph-io-mcp"],
      "env": {
        "OPENGRAPH_APP_ID": "YOUR_APP_ID"
      }
    }
  }
}
```

### Cline

Config location: `~/.cline/mcp_config.json`

```json
{
  "mcpServers": {
    "opengraph": {
      "command": "npx",
      "args": ["-y", "opengraph-io-mcp"],
      "env": {
        "OPENGRAPH_APP_ID": "YOUR_APP_ID"
      }
    }
  }
}
```

## Troubleshooting

### Tools not showing up?
1. Restart your AI client after config changes
2. Check the server is running: `npx opengraph-io-mcp --help`
3. Verify your OPENGRAPH_APP_ID is valid at [dashboard.opengraph.io](https://dashboard.opengraph.io)

### Connection issues?
- Ensure Node.js 18+ is installed
- Try running manually: `OPENGRAPH_APP_ID=xxx npx opengraph-io-mcp`
- Check logs in your client's developer tools

### Rate limits?
- Free tier: 100 requests/month
- Check usage at [dashboard.opengraph.io](https://dashboard.opengraph.io)

### references/platform-support.md

# Platform Support

OpenGraph.io extracts rich metadata from a wide variety of platforms. This reference shows what data is available from popular sites.

## Video Platforms

### YouTube

Full metadata extraction including engagement metrics.

**Extracted Fields:**
| Field | Example |
|-------|---------|
| `title` | "Video Title (4K Remaster)" |
| `description` | Full video description |
| `image` / `imageSecureUrl` | Thumbnail (maxresdefault) |
| `imageWidth` / `imageHeight` | 1280 × 720 |
| `video` | Embed URL (`youtube.com/embed/ID`) |
| `site_name` | Channel name |
| `profileUsername` | Channel name |
| `articleLikes` | Like count |
| `articleComments` | Comment count |
| `articleViews` | View count |

**Example Request:**
```bash
curl -s "https://opengraph.io/api/1.1/site/$(echo -n 'https://www.youtube.com/watch?v=dQw4w9WgXcQ' | jq -sRr @uri)?app_id=${OPENGRAPH_APP_ID}"
```

**Example Response (hybridGraph):**
```json
{
  "title": "Rick Astley - Never Gonna Give You Up (Official Video)",
  "description": "The official video for 'Never Gonna Give You Up'...",
  "type": "photo",
  "imageSecureUrl": "https://i.ytimg.com/vi/dQw4w9WgXcQ/maxresdefault.jpg",
  "imageWidth": 1280,
  "imageHeight": 720,
  "video": "https://www.youtube.com/embed/dQw4w9WgXcQ",
  "site_name": "Rick Astley",
  "profileUsername": "Rick Astley",
  "articleLikes": "18769272",
  "articleComments": "2416252",
  "articleViews": "1738229652"
}
```

---

### Vimeo

Full OG tag support with video embed.

**Extracted Fields:**
| Field | Example |
|-------|---------|
| `title` | Video title |
| `description` | Video description |
| `image` | Thumbnail URL |
| `video` / `videoSecureUrl` | Embed URL |
| `videoWidth` / `videoHeight` | Video dimensions |
| `site_name` | "Vimeo" |

**Example Response (hybridGraph):**
```json
{
  "title": "The New Vimeo Player",
  "description": "It may look (mostly) the same...",
  "type": "video.other",
  "image": "https://i.vimeocdn.com/video/452001751.jpg",
  "video": "https://player.vimeo.com/video/76979871",
  "videoWidth": "1280",
  "videoHeight": "720",
  "site_name": "Vimeo"
}
```

---

### TikTok

> ⚠️ **Requires `full_render=true`** — TikTok is JavaScript-heavy.

**Extracted Fields:**
| Field | Example |
|-------|---------|
| `title` | Video caption |
| `description` | Full caption with hashtags |
| `image` | Video thumbnail |
| `site_name` | "TikTok" |

**Example Request:**
```bash
curl -s "https://opengraph.io/api/1.1/site/$(echo -n 'https://www.tiktok.com/@user/video/123' | jq -sRr @uri)?app_id=${OPENGRAPH_APP_ID}&full_render=true"
```

---

## Social Platforms

### Twitter / X

**Extracted Fields:**
| Field | Example |
|-------|---------|
| `title` | Tweet author and preview |
| `description` | Tweet text |
| `image` | Profile picture or media |
| `site_name` | "X (formerly Twitter)" |

> 💡 For best results on Twitter/X, use `full_render=true`.

---

### LinkedIn

**Extracted Fields:**
| Field | Example |
|-------|---------|
| `title` | Post title or profile name |
| `description` | Post content preview |
| `image` | Profile or post image |
| `site_name` | "LinkedIn" |

---

### Facebook

**Extracted Fields:**
| Field | Example |
|-------|---------|
| `title` | Page or post title |
| `description` | Page description |
| `image` | Cover or post image |
| `site_name` | "Facebook" |

---

## E-commerce Platforms

### Amazon

**Extracted Fields:**
| Field | Example |
|-------|---------|
| `title` | Product name |
| `description` | Product description |
| `image` | Product image |
| `site_name` | "Amazon.com" |

> 💡 Use `use_proxy=true` for better results with Amazon.

---

### Shopify Stores

Most Shopify stores have excellent OG tag support.

**Extracted Fields:**
| Field | Example |
|-------|---------|
| `title` | Product name |
| `description` | Product description |
| `image` | Product image |
| `type` | "product" |
| `site_name` | Store name |

---

## News & Publishing

### Medium

**Extracted Fields:**
| Field | Example |
|-------|---------|
| `title` | Article title |
| `description` | Article subtitle/preview |
| `image` | Article hero image |
| `type` | "article" |
| `site_name` | "Medium" |

---

### Substack

**Extracted Fields:**
| Field | Example |
|-------|---------|
| `title` | Post title |
| `description` | Post preview |
| `image` | Post image |
| `type` | "article" |
| `site_name` | Newsletter name |

---

### News Sites (NYT, BBC, etc.)

Most major news sites have full OG tag support.

**Common Fields:**
| Field | Description |
|-------|-------------|
| `title` | Headline |
| `description` | Article lede |
| `image` | Article image |
| `type` | "article" |
| `article:published_time` | Publish date |
| `article:author` | Author name |

---

## Developer Platforms

### GitHub

**Extracted Fields:**
| Field | Example |
|-------|---------|
| `title` | Repo name and description |
| `description` | Repo description |
| `image` | OpenGraph image (auto-generated) |
| `site_name` | "GitHub" |

---

### npm

**Extracted Fields:**
| Field | Example |
|-------|---------|
| `title` | Package name |
| `description` | Package description |
| `image` | npm logo |
| `site_name` | "npm" |

---

## Music Platforms

### Spotify

**Extracted Fields:**
| Field | Example |
|-------|---------|
| `title` | Track/Album/Artist name |
| `description` | Artist or album info |
| `image` | Album artwork |
| `audio` | Preview URL (when available) |
| `site_name` | "Spotify" |

---

### SoundCloud

**Extracted Fields:**
| Field | Example |
|-------|---------|
| `title` | Track name |
| `description` | Track description |
| `image` | Artwork |
| `site_name` | "SoundCloud" |

---

## Platform Tips

### When to use `full_render=true`

Use headless rendering for:
- Single-page applications (React, Vue, Angular)
- TikTok, Instagram
- Sites with heavy JavaScript
- Dynamic content that loads after page load

```bash
?full_render=true
```

### When to use `use_proxy=true`

Use proxy for:
- Geo-restricted content
- Sites that block datacenter IPs
- Amazon, some news paywalls
- Rate-limited sites

```bash
?use_proxy=true
```

### Combining options

For difficult sites, combine both:
```bash
?full_render=true&use_proxy=true&auto_proxy=true
```

`auto_proxy=true` will automatically retry with proxy if the first request fails.

### references/troubleshooting.md

# Troubleshooting Guide

Common issues and solutions when using the OpenGraph.io API.

## Common Issues

### No OpenGraph Tags Found

**Symptom:** Response shows `"openGraph": {"error": "No OpenGraph Tags Found"}`

**Causes & Solutions:**

1. **The site genuinely has no OG tags**
   - Check `hybridGraph` — it contains inferred data from HTML
   - Use `/extract` endpoint to get specific elements

2. **JavaScript-rendered content**
   - Add `full_render=true` to render JavaScript first
   ```bash
   ?full_render=true
   ```

3. **Content behind authentication**
   - OpenGraph.io cannot access authenticated content
   - Only public pages are supported

---

### Empty or Minimal Data

**Symptom:** Response has title but missing description, image, etc.

**Solutions:**

1. **Try full rendering:**
   ```bash
   ?full_render=true
   ```

2. **Try with proxy:**
   ```bash
   ?use_proxy=true
   ```

3. **Check `htmlInferred`** — it may have data that `openGraph` doesn't

4. **The page may genuinely lack metadata** — not all sites implement OG tags

---

### Site Unreachable (Error 104)

**Symptom:** Error code 104, site unreachable

**Causes & Solutions:**

1. **Site is blocking datacenter IPs**
   ```bash
   ?use_proxy=true
   ```

2. **Geo-restricted content**
   ```bash
   ?use_proxy=true
   ```

3. **Site is actually down**
   - Verify the URL works in your browser
   - Check if the site is online

4. **SSL/TLS issues**
   - Some sites have certificate problems
   - Try with `auto_proxy=true` for automatic retry

---

### Timeout (Error 105)

**Symptom:** Request times out

**Causes & Solutions:**

1. **Slow site + full_render**
   - Full rendering takes longer
   - The site may be genuinely slow

2. **Heavy JavaScript**
   - Some SPAs take a long time to fully render
   - Consider if you really need `full_render`

3. **Large page**
   - Very large pages take longer to process

---

### Rate Limit Exceeded (Error 102)

**Symptom:** Error code 102, rate limit exceeded

**Solutions:**

1. **Check your usage:**
   - Visit [dashboard.opengraph.io](https://dashboard.opengraph.io)
   - Review current usage vs. limits

2. **Enable caching:**
   ```bash
   ?cache_ok=true  # (default)
   ```

3. **Upgrade your plan:**
   - Free tier: 100 requests/month
   - Paid plans have higher limits

4. **Check response headers:**
   ```
   X-RateLimit-Remaining: 5
   X-RateLimit-Reset: 1706547200
   ```

---

### Invalid URL (Error 103)

**Symptom:** Error code 103, invalid URL

**Solutions:**

1. **URL encode properly:**
   ```bash
   # Bash with jq
   encoded=$(echo -n 'https://example.com/path?query=value' | jq -sRr @uri)
   
   # JavaScript
   const encoded = encodeURIComponent(url);
   ```

2. **Check URL format:**
   - Must include protocol (`https://` or `http://`)
   - Must be a valid URL format

3. **No fragments:**
   - URL fragments (`#section`) may cause issues
   - Strip them if not needed

---

### Wrong Language Content

**Symptom:** Getting content in unexpected language

**Solutions:**

1. **Set Accept-Language header:**
   ```bash
   ?accept_lang=en-US,en;q=0.9
   ```

2. **For specific regions:**
   ```bash
   ?accept_lang=de-DE,de;q=0.9  # German
   ?accept_lang=ja-JP,ja;q=0.9  # Japanese
   ```

---

### Cached Content is Stale

**Symptom:** Getting old data when page has been updated

**Solutions:**

1. **Disable cache:**
   ```bash
   ?cache_ok=false
   ```

2. **Set shorter cache age:**
   ```bash
   ?max_cache_age=3600000  # 1 hour in ms
   ```

---

## Image Generation Issues

### Diagram Syntax Errors

**Symptom:** "Invalid diagram syntax" error

**Solutions:**

1. **Validate syntax first:**
   - Test Mermaid at [mermaid.live](https://mermaid.live)
   - Test D2 at [d2lang.com/playground](https://d2lang.com/playground)

2. **Use `diagramCode` not `prompt`:**
   ```json
   {
     "diagramCode": "flowchart LR\n  A-->B-->C",
     "diagramFormat": "mermaid"
   }
   ```

3. **Don't mix syntax with description:**
   ```json
   // ❌ WRONG
   {"prompt": "graph LR A-->B make it beautiful"}
   
   // ✅ CORRECT  
   {
     "diagramCode": "graph LR\n  A-->B",
     "diagramFormat": "mermaid",
     "stylePreferences": "beautiful, modern"
   }
   ```

---

### Image Quality Issues

**Symptom:** Generated image looks wrong or low quality

**Solutions:**

1. **Increase quality:**
   ```json
   {"quality": "high"}
   ```

2. **Use appropriate `kind`:**
   - `icon` for logos
   - `diagram` for technical diagrams
   - `social-card` for OG images
   - `illustration` for general images

3. **For diagrams, use `outputStyle: "standard"`:**
   ```json
   {
     "outputStyle": "standard"  // Premium may alter layout
   }
   ```

---

### Wrong Aspect Ratio

**Symptom:** Image dimensions aren't what you expected

**Solutions:**

1. **Specify aspect ratio explicitly:**
   ```json
   {
     "aspectRatio": "og-image"  // 1200x630
   }
   ```

2. **Check available presets:**
   - `square` — 1024×1024
   - `og-image` — 1200×630
   - `twitter-card` — 1200×600
   - `wide` — 1920×1080

---

## Debugging Tips

### Check the Full Response

Always examine the complete response:
- `hybridGraph` — best combined data
- `openGraph` — raw OG tags
- `htmlInferred` — data inferred from HTML
- `requestInfo` — request metadata

### Use `requestInfo` for Diagnostics

```json
{
  "requestInfo": {
    "responseCode": 200,      // HTTP status from target
    "full_render": false,     // Was rendering used?
    "use_proxy": false,       // Was proxy used?
    "cache_ok": true,         // Was cache allowed?
    "redirects": 2            // Number of redirects
  }
}
```

### Test Incrementally

1. Start with basic request
2. Add `full_render=true` if needed
3. Add `use_proxy=true` if still failing
4. Try `auto_proxy=true` for automatic escalation

### Compare with Browser

1. Open URL in browser
2. View page source (Ctrl+U)
3. Search for `og:` tags
4. Compare with API response

---

## Getting Help

### Support Channels

- **Documentation:** [docs.opengraph.io](https://docs.opengraph.io)
- **Dashboard:** [dashboard.opengraph.io](https://dashboard.opengraph.io)
- **Email:** support@opengraph.io

### Information to Include

When reporting issues, include:
1. The URL you're trying to fetch
2. Full API request (with app_id redacted)
3. Full response body
4. What you expected vs. what you got


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "primeobsession",
  "slug": "opengraph-io-skill",
  "displayName": "Opengraph Io",
  "latest": {
    "version": "1.4.0",
    "publishedAt": 1770118845271,
    "commit": "https://github.com/clawdbot/skills/commit/f4dc6e80b9fc26c1411975f7a4c1d88a8b0e1120"
  },
  "history": [
    {
      "version": "1.3.0",
      "publishedAt": 1770076285922,
      "commit": "https://github.com/clawdbot/skills/commit/a2ea98adc7997cd535ffa57fc4e15065a16f0887"
    }
  ]
}
```

