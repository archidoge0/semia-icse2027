---
name: sideload-avatar-generator
description: Generate 3D avatars (VRM/GLB/MML) from text prompts or images via Sideload.gg. Pay-per-use with any x402 wallet (USDC on Base).
metadata: {"openclaw":{"emoji":"🎭","requires":{"bins":["node"]}}}
---

# Sideload Avatar Generator

Generate 3D avatars from text prompts or reference images using [Sideload.gg](https://sideload.gg). Pay-per-use via the [x402 protocol](https://x402.org) — $2 USDC per generation on Base.

**Works with any x402 wallet.** Bring your own wallet and private key — no proprietary wallet required.

## What You Get

Each generation produces four formats:

| Format | File | Use Case |
|--------|------|----------|
| **GLB** | `.glb` | Universal 3D — Three.js, Unity, Unreal, web viewers |
| **VRM** | `.vrm` | Avatar standard — VRChat, VTubing, social apps |
| **MML** | URL | Metaverse Markup Language — for [MML-compatible](https://mml.io) worlds |
| **PNG** | `.png` | Processed reference image used for generation |

## 🎭 Rendering Avatars with @pixiv/three-vrm

The VRM output is designed to work with [@pixiv/three-vrm](https://github.com/pixiv/three-vrm) — the standard Three.js library for loading, displaying, and animating VRM avatars. If you're already building with Three.js, generated avatars plug right in with full skeleton support:

```javascript
import * as THREE from 'three';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader';
import { VRMLoaderPlugin } from '@pixiv/three-vrm';

const loader = new GLTFLoader();
loader.register((parser) => new VRMLoaderPlugin(parser));

loader.load('https://aiml.sideload.gg/models/avt-xxx.vrm', (gltf) => {
  const vrm = gltf.userData.vrm;
  scene.add(vrm.scene);

  // Animate bone transforms, look-at, etc.
});
```

This makes it easy to generate an avatar with Sideload and immediately use it in any Three.js scene — games, social apps, virtual worlds, VTubing, and more.

For more on building interactive 3D experiences in the metaverse, see [awesome-mml](https://github.com/DirectiveCreator/awesome-mml) — a curated list of MML (Metaverse Markup Language) resources.

## Prerequisites

- **Node.js 18+**
- **An x402 payment token** — sign a payment with your own wallet/signer and pass it via `--x402-token`. This skill never handles private keys.

  ```bash
  # Check the cost first
  node scripts/generate.js --probe

  # Generate with your x402 token
  node scripts/generate.js --prompt "..." --x402-token <base64-encoded-payment>
  ```

  Use any x402-compatible client to obtain a payment token: [Coinbase x402 SDK](https://github.com/coinbase/x402), [Thirdweb x402](https://portal.thirdweb.com/payments/x402), or your own signing flow.

## Setup

```bash
npm install
```

## Usage

### Generate from Text Prompt

```bash
node scripts/generate.js --prompt "A cyberpunk samurai with glowing red armor" --x402-token <token>
```

### Generate from Image URL

```bash
node scripts/generate.js --image https://example.com/character.png --x402-token <token>
```

### Generate from Local Image

```bash
node scripts/generate.js --image /path/to/photo.jpg --x402-token <token>
```

### Check Cost (No Payment)

```bash
node scripts/generate.js --probe
```

### Check Job Status

```bash
node scripts/status.js avt-a1b2c3d4
```

### Options

| Flag | Description |
|------|-------------|
| `--prompt "text"` | Text description of the avatar |
| `--image <url-or-path>` | Reference image (URL or local file path) |
| `--x402-token <token>` | x402 payment token (required for generation) |
| `--probe` | Check cost without generating |
| `--output <name>` | Custom filename for downloaded files |
| `--no-download` | Skip downloading result files |

## API Reference

See [SIDELOAD-API.md](./SIDELOAD-API.md) for the full API documentation, or visit [sideload.gg/agents/raw](https://sideload.gg/agents/raw).

### Quick Reference

**Generate:**
```
POST https://sideload.gg/api/agent/generate
Headers: Content-Type: application/json, x-payment: <x402_token>
```

**Text:** `{ "type": "text", "prompt": "description" }`
**Image:** `{ "type": "image", "imageUrl": "https://..." }`

**Poll:** `GET https://sideload.gg/api/agent/generate/{jobId}/status` (no auth needed)

## Prompt Tips

Be specific about:
- **Appearance:** clothing, colors, accessories
- **Style:** realistic, anime, cartoon, cyberpunk
- **Features:** armor, weapons, hairstyle, wings

Good prompts:
- `"A steampunk engineer with leather tool belt, copper mechanical arm, weathered pilot hat"`
- `"An anime-style sorceress with long silver hair, glowing purple eyes, ornate golden staff"`
- `"A futuristic soldier in white and blue power armor with glowing energy shield"`

## Image Tips

- PNG, JPG, or WebP
- Front-facing portraits or full-body shots work best
- Clear outlines and distinct clothing/features
- Higher resolution → better results

## Rate Limits & Cost

- **$2 USDC** per generation (x402 on Base, chain ID 8453)
- **10 generations** per 30 minutes per wallet
- Check `Retry-After` header on 429 responses

## Links

- [Sideload.gg](https://sideload.gg)
- [API Documentation](https://sideload.gg/agents/raw)
- [@pixiv/three-vrm](https://github.com/pixiv/three-vrm) — Three.js VRM avatar loader
- [awesome-mml](https://github.com/DirectiveCreator/awesome-mml) — MML resources for the metaverse
- [x402 Protocol](https://x402.org)
- [Coinbase x402 SDK](https://github.com/coinbase/x402)
- [VRM Specification](https://vrm.dev/en/)
- [MML (Metaverse Markup Language)](https://mml.io)

## [Additional Markdown]

### README.md

# 🎭 Sideload Avatar Generator

Generate 3D avatars from text prompts or reference images using [Sideload.gg](https://sideload.gg).

**$2 per avatar. Pay-per-use. No API key. No subscription.**

Payment is handled via the [x402 protocol](https://x402.org) — an open standard by Coinbase for HTTP-native payments using USDC on Base. Works with any x402-compatible wallet.

## Output Formats

Every generation produces:
- **GLB** — Universal 3D model (Three.js, Unity, Unreal, web)
- **VRM** — Avatar standard (VRChat, VTubing, [@pixiv/three-vrm](https://github.com/pixiv/three-vrm))
- **MML** — [Metaverse Markup Language](https://mml.io) document for virtual worlds
- **PNG** — Processed reference image

## Quick Start

```bash
# 1. Clone and install
git clone https://github.com/DirectiveCreator/sideload-avatar-generator.git
cd sideload-avatar-generator
npm install

# 2. Check the cost
node scripts/generate.js --probe

# 3. Sign an x402 payment with your wallet, then generate!
node scripts/generate.js --prompt "A cyberpunk samurai with glowing red armor" --x402-token <token>
```

## Usage

### From text
```bash
node scripts/generate.js --prompt "An anime sorceress with silver hair and a golden staff" --x402-token <token>
```

### From image
```bash
node scripts/generate.js --image https://example.com/character.png --x402-token <token>
node scripts/generate.js --image ./my-photo.jpg --x402-token <token>
```

### Check cost
```bash
node scripts/generate.js --probe
```

### Check a job
```bash
node scripts/status.js avt-a1b2c3d4
```

### Options

| Flag | Description |
|------|-------------|
| `--prompt "text"` | Text description of the avatar |
| `--image <url-or-path>` | Reference image (URL or local file) |
| `--output <name>` | Custom filename for downloads |
| `--no-download` | Skip downloading result files |
| `--x402-token <token>` | x402 payment token (required for generation) |
| `--probe` | Check cost without generating |

## Rendering with Three.js

Generated VRM avatars work directly with [@pixiv/three-vrm](https://github.com/pixiv/three-vrm):

```javascript
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader';
import { VRMLoaderPlugin } from '@pixiv/three-vrm';

const loader = new GLTFLoader();
loader.register((parser) => new VRMLoaderPlugin(parser));

loader.load('https://aiml.sideload.gg/models/avt-xxx.vrm', (gltf) => {
  const vrm = gltf.userData.vrm;
  scene.add(vrm.scene);
});
```

## API

Full API reference: [SIDELOAD-API.md](./SIDELOAD-API.md) | [sideload.gg/agents/raw](https://sideload.gg/agents/raw)

```
POST https://sideload.gg/api/agent/generate
Content-Type: application/json
x-payment: <x402_payment_token>

{ "type": "text", "prompt": "A futuristic robot" }
```

Returns a `jobId` — poll `GET /api/agent/generate/{jobId}/status` until complete.

## x402 Payment

This skill uses [x402](https://x402.org), an open payment protocol by Coinbase:

1. Your request hits the API → gets back `402 Payment Required` with price info
2. Your wallet signs a one-time USDC authorization (locally, key never leaves your machine)
3. Request retries with the signed payment → API delivers the avatar

**No API keys. No accounts. No subscriptions.** Just a wallet with USDC on Base.

Sign a payment with your own wallet and pass it via `--x402-token`. This skill never handles private keys — use any x402-compatible client ([Coinbase x402 SDK](https://github.com/coinbase/x402), [Thirdweb x402](https://portal.thirdweb.com/payments/x402), hardware wallet, etc.).

## Rate Limits

- 10 generations per 30 minutes per wallet
- $2 USDC per generation

## Related

- [awesome-mml](https://github.com/DirectiveCreator/awesome-mml) — Curated MML resources for the metaverse
- [@pixiv/three-vrm](https://github.com/pixiv/three-vrm) — Three.js VRM avatar loader
- [x402 Protocol](https://x402.org) — HTTP-native payments
- [VRM Specification](https://vrm.dev/en/) — 3D avatar standard
- [MML](https://mml.io) — Metaverse Markup Language

## License

MIT

### SIDELOAD-API.md

# Sideload 3D Avatar Generation — API Reference

**Source:** https://sideload.gg/agents/raw

---

## Overview

Generate 3D avatars programmatically from text or images. Pay per request with x402 (USDC on Base).

- **Base URL:** `https://sideload.gg`
- **Cost:** $2 USDC per generation
- **Payment:** x402 protocol (USDC on Base, chain ID 8453)
- **Rate Limit:** 10 per 30 min per wallet
- **Output Formats:** GLB, VRM, MML, processed PNG

---

## Endpoints

### 1. Generate Avatar
```
POST /api/agent/generate
```

**Headers:**
- `Content-Type: application/json`
- `x-payment: <x402_payment_token>`

**Body — Text prompt:**
```json
{
  "type": "text",
  "prompt": "A cyberpunk samurai with glowing red armor"
}
```

**Body — Image reference:**
```json
{
  "type": "image",
  "imageUrl": "https://example.com/character.png"
}
```

**Response (200):**
```json
{
  "success": true,
  "jobId": "avt-a1b2c3d4",
  "status": "processing",
  "statusUrl": "/api/agent/generate/avt-a1b2c3d4/status"
}
```

### 2. Poll Status
```
GET /api/agent/generate/{jobId}/status
```
No auth required.

**Processing:**
```json
{
  "jobId": "avt-a1b2c3d4",
  "status": "processing",
  "step": "generating_model",
  "progress": 50
}
```

**Completed:**
```json
{
  "jobId": "568525e8-c930-4e1c-b616-dddfe76374c1",
  "status": "completed",
  "result": {
    "glbUrl": "https://aimml.sideload.gg/models/568525e8-xxx.glb",
    "vrmUrl": "https://aimml.onrender.com/api/download/568525e8-xxx/vrm",
    "mmlUrl": "https://aimml.sideload.gg/mml/568525e8-xxx",
    "processedImageUrl": "https://aimml.sideload.gg/images/568525e8-xxx_processed.png"
  }
}
```

---

## Error Codes

| Status | Meaning |
|--------|---------|
| 400 | Invalid input |
| 402 | Payment required (no x402 header) |
| 429 | Rate limited (check Retry-After) |
| 503 | Service unavailable |

---

## Result Fields

| Field | Type | Description |
|-------|------|-------------|
| `glbUrl` | URL | 3D model in GLB format — for rendering engines |
| `vrmUrl` | URL | Avatar in VRM format — for VRM viewers and apps |
| `mmlUrl` | URL | MML document URL — for metaverse environments supporting MML |
| `processedImageUrl` | URL | Processed reference image used for generation |

---

## Prompt Tips

**Good prompts:**
- "A steampunk engineer with leather tool belt, copper mechanical arm, weathered pilot hat"
- "An anime-style sorceress with long silver hair, glowing purple eyes, ornate golden staff"
- "A futuristic soldier in white and blue power armor with glowing energy shield"

**Image tips:**
- PNG, JPG, or WebP
- Publicly accessible URL
- Front-facing portraits or full-body shots work best
- Clear outlines, distinct clothing/features

---

## Integration Flow

```
1. POST /api/agent/generate  (with x402 payment)
   → Get jobId + statusUrl

2. GET /api/agent/generate/{jobId}/status  (poll every 5s)
   → Wait for status: "completed"

3. Use result URLs (glbUrl, vrmUrl, mmlUrl)
   → Render, download, embed in metaverse
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "directivecreator",
  "slug": "sideload-avatar-generator",
  "displayName": "Sideload Avatar Generator",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771109375752,
    "commit": "https://github.com/openclaw/skills/commit/ac58e97b846c97feeeb3f3ab09e2c63e1f521564"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "sideload-avatar-generator",
  "version": "1.0.2",
  "description": "Generate 3D avatars (VRM/GLB/MML) from text or images via Sideload.gg with x402 payments",
  "type": "module",
  "scripts": {
    "generate": "node scripts/generate.js",
    "status": "node scripts/status.js"
  },
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/directivecreator/sideload-avatar-generator"
  },
  "keywords": [
    "sideload",
    "avatar",
    "3d",
    "vrm",
    "glb",
    "mml",
    "x402",
    "ai",
    "metaverse",
    "three-vrm",
    "openclaw"
  ]
}
```

### scripts/generate.js

```javascript
#!/usr/bin/env node
/**
 * Generate a 3D avatar via Sideload.gg
 * Payment via x402 — pass a pre-signed payment token.
 *
 * Usage:
 *   node generate.js --prompt "A cyberpunk samurai" --x402-token <token>
 *   node generate.js --image https://example.com/character.png --x402-token <token>
 *   node generate.js --image /path/to/photo.jpg --x402-token <token>
 *   node generate.js --probe  (check cost without paying)
 */

import { readFileSync, writeFileSync, mkdirSync, existsSync } from 'fs';
import { dirname, join, extname } from 'path';
import { fileURLToPath } from 'url';

const __dirname = dirname(fileURLToPath(import.meta.url));
const OUTPUT_DIR = join(__dirname, '..', 'output');

const SIDELOAD_API = 'https://sideload.gg/api/agent/generate';
const POLL_INTERVAL = 5000;
const MAX_POLL_ATTEMPTS = 120; // 10 minutes

// --- Parse CLI args ---

const args = process.argv.slice(2);
let prompt = '';
let imageInput = '';
let outputName = '';
let skipDownload = false;
let x402Token = '';
let probeOnly = false;

for (let i = 0; i < args.length; i++) {
  switch (args[i]) {
    case '--prompt': prompt = args[++i]; break;
    case '--image': imageInput = args[++i]; break;
    case '--output': outputName = args[++i]; break;
    case '--no-download': skipDownload = true; break;
    case '--x402-token': x402Token = args[++i]; break;
    case '--probe': probeOnly = true; break;
  }
}

if (!prompt && !imageInput && !probeOnly) {
  console.error('Usage:');
  console.error('  node generate.js --prompt "description" --x402-token <token>');
  console.error('  node generate.js --image <url or path> --x402-token <token>');
  console.error('  node generate.js --probe  (check cost without paying)');
  console.error('');
  console.error('Options:');
  console.error('  --x402-token <token>  x402 payment token (required for generation)');
  console.error('  --output <name>       Custom filename for downloads');
  console.error('  --no-download         Skip downloading result files');
  console.error('  --probe               Check price without generating');
  process.exit(1);
}

console.log('🎭 Sideload Avatar Generator');
console.log('============================');
console.log('');

// --- Probe mode: just check the cost ---

if (probeOnly) {
  console.log('🔍 Probing payment requirements...');
  console.log('');

  const response = await fetch(SIDELOAD_API, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ type: 'text', prompt: 'probe' })
  });

  if (response.status === 402) {
    const paymentHeader = response.headers.get('payment-required');
    if (paymentHeader) {
      const decoded = JSON.parse(Buffer.from(paymentHeader, 'base64').toString());
      const req = decoded.accepts?.[0];
      if (req) {
        const amount = parseInt(req.maxAmountRequired || req.amount || 0);
        console.log(`💵 Cost:    $${(amount / 1e6).toFixed(2)} USDC`);
        console.log(`📍 Pay to:  ${req.payTo}`);
        console.log(`🔗 Network: Base (chain ID 8453)`);
        console.log(`💰 Asset:   USDC (${req.asset})`);
        console.log('');
        console.log('Raw payment requirements:');
        console.log(JSON.stringify(decoded, null, 2));
      }
    }
  } else {
    console.log(`Unexpected status: ${response.status}`);
  }
  process.exit(0);
}

// --- Check payment token ---

if (!x402Token) {
  console.error('❌ No x402 payment token provided');
  console.error('');
  console.error('   Use --x402-token <token> to pass your payment authorization.');
  console.error('   Use --probe to check the cost first.');
  console.error('');
  console.error('   Sign an x402 payment with your preferred wallet/signer,');
  console.error('   then pass the base64-encoded token to this script.');
  process.exit(1);
}

// --- Build request body ---

let body;

if (prompt) {
  console.log(`Mode:   text`);
  console.log(`Prompt: ${prompt}`);
  body = { type: 'text', prompt };
} else if (imageInput.startsWith('http://') || imageInput.startsWith('https://')) {
  console.log(`Mode:  image (URL)`);
  console.log(`Image: ${imageInput}`);
  body = { type: 'image', imageUrl: imageInput };
} else {
  if (!existsSync(imageInput)) {
    console.error(`❌ File not found: ${imageInput}`);
    process.exit(1);
  }
  console.log(`Mode:  image (local file)`);
  console.log(`Image: ${imageInput}`);
  const imageData = readFileSync(imageInput);
  const ext = extname(imageInput).toLowerCase();
  const mimeType = ext === '.png' ? 'image/png' : ext === '.webp' ? 'image/webp' : 'image/jpeg';
  body = { type: 'image', image: `data:${mimeType};base64,${imageData.toString('base64')}` };
}

console.log('');

// --- Submit generation ---

console.log('🚀 Submitting generation request...');

try {
  const response = await fetch(SIDELOAD_API, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'X-PAYMENT': x402Token
    },
    body: JSON.stringify(body)
  });

  if (!response.ok) {
    const errText = await response.text();
    let errData;
    try { errData = JSON.parse(errText); } catch { errData = errText; }

    if (response.status === 402) {
      console.error('❌ Payment rejected — token may be invalid, expired, or insufficient.');
      console.error('   Use --probe to check current pricing.');
    } else {
      console.error(`❌ API returned ${response.status}:`, errData);
    }
    process.exit(1);
  }

  // Parse settlement info
  let payment;
  const paymentResponse = response.headers.get('x-payment-response');
  if (paymentResponse) {
    try { payment = JSON.parse(Buffer.from(paymentResponse, 'base64').toString()); }
    catch { /* ignore */ }
  }

  const data = await response.json();

  if (payment?.txHash) {
    console.log(`💸 TX: https://basescan.org/tx/${payment.txHash}`);
  }

  const jobId = data.jobId;
  if (!jobId) {
    console.error('❌ No jobId in response:', data);
    process.exit(1);
  }

  console.log(`✅ Job submitted: ${jobId}`);
  console.log('');

  // --- Poll for completion ---

  console.log('⏳ Waiting for generation...');

  const fullStatusUrl = data.statusUrl?.startsWith('http')
    ? data.statusUrl
    : `https://sideload.gg${data.statusUrl}`;

  let result = null;

  for (let attempt = 0; attempt < MAX_POLL_ATTEMPTS; attempt++) {
    await new Promise(r => setTimeout(r, POLL_INTERVAL));

    const statusRes = await fetch(fullStatusUrl);
    const statusData = await statusRes.json();

    if (statusData.status === 'completed') {
      result = statusData.result;
      break;
    }

    if (statusData.status === 'failed') {
      console.error(`\n❌ Generation failed: ${statusData.error || 'Unknown error'}`);
      process.exit(1);
    }

    const step = statusData.stepDescription || statusData.step || 'processing';
    const progress = statusData.progress != null ? ` (${statusData.progress}%)` : '';
    process.stdout.write(`\r   ${step}${progress}    `);
  }

  if (!result) {
    console.error('\n❌ Generation timed out');
    process.exit(1);
  }

  console.log('\n');
  console.log('✅ Avatar generated!');
  console.log('');
  console.log('📦 Results:');
  if (result.glbUrl) console.log(`   GLB:   ${result.glbUrl}`);
  if (result.vrmUrl) console.log(`   VRM:   ${result.vrmUrl}`);
  if (result.mmlUrl) console.log(`   MML:   ${result.mmlUrl}`);
  if (result.processedImageUrl) console.log(`   Image: ${result.processedImageUrl}`);
  console.log('');

  // --- Download ---

  if (!skipDownload) {
    if (!existsSync(OUTPUT_DIR)) mkdirSync(OUTPUT_DIR, { recursive: true });

    const timestamp = new Date().toISOString().slice(0, 19).replace(/[:-]/g, '');
    const baseName = outputName || `avatar_${timestamp}`;

    const downloads = [
      { url: result.glbUrl, ext: '.glb', label: 'GLB' },
      { url: result.vrmUrl, ext: '.vrm', label: 'VRM' },
      { url: result.processedImageUrl, ext: '.png', label: 'PNG' },
    ];

    console.log('📥 Downloading...');
    for (const { url, ext, label } of downloads) {
      if (!url) continue;
      try {
        const res = await fetch(url);
        if (res.ok) {
          const buffer = Buffer.from(await res.arrayBuffer());
          const filePath = join(OUTPUT_DIR, `${baseName}${ext}`);
          writeFileSync(filePath, buffer);
          console.log(`   ✅ ${label}: ${filePath}`);
        } else {
          console.log(`   ⚠️  ${label}: download failed (${res.status})`);
        }
      } catch (e) {
        console.log(`   ⚠️  ${label}: ${e.message}`);
      }
    }
  }

  console.log('');
  console.log('📋 Full response:');
  console.log(JSON.stringify({ jobId, ...result }, null, 2));

} catch (error) {
  console.error(`❌ Error: ${error.message}`);
  process.exit(1);
}
```

### scripts/status.js

```javascript
#!/usr/bin/env node
/**
 * Check the status of a Sideload generation job
 * Usage: node status.js <jobId>
 */

const jobId = process.argv[2];

if (!jobId) {
  console.error('Usage: node status.js <jobId>');
  console.error('Example: node status.js avt-a1b2c3d4');
  process.exit(1);
}

const url = `https://sideload.gg/api/agent/generate/${jobId}/status`;

console.log(`🔍 Checking job: ${jobId}\n`);

try {
  const response = await fetch(url);
  const data = await response.json();

  console.log(`Status: ${data.status}`);

  if (data.status === 'processing') {
    const step = data.stepDescription || data.step || 'working';
    const progress = data.progress != null ? ` (${data.progress}%)` : '';
    console.log(`Step:   ${step}${progress}`);
  }

  if (data.status === 'completed' && data.result) {
    console.log('');
    console.log('📦 Results:');
    if (data.result.glbUrl) console.log(`   GLB:   ${data.result.glbUrl}`);
    if (data.result.vrmUrl) console.log(`   VRM:   ${data.result.vrmUrl}`);
    if (data.result.mmlUrl) console.log(`   MML:   ${data.result.mmlUrl}`);
    if (data.result.processedImageUrl) console.log(`   Image: ${data.result.processedImageUrl}`);
  }

  if (data.status === 'failed') {
    console.log(`Error: ${data.error || 'Unknown'}`);
  }

  console.log('');
  console.log(JSON.stringify(data, null, 2));

} catch (error) {
  console.error(`❌ Error: ${error.message}`);
  process.exit(1);
}
```

