---
name: wavespeed
description: "Generate and edit images and videos using WaveSpeed AI's 700+ model library. Use when the user wants to generate images from text prompts (FLUX, Seedream, Qwen), edit or retouch photos (nano-banana-pro/edit keeps faces identical while changing clothes/background), generate videos from images or text (Kling, Veo, Sora, Wan, Hailuo), or upscale videos to 4K. Triggers include: generate an image, edit this photo, change the background, swap the outfit, make a video from this image, animate this photo, upscale this video, use WaveSpeed, use nano banana pro."
---

# WaveSpeed AI

700+ AI models (Google, OpenAI, ByteDance, Kling, Luma) via one API. Images in <2s, videos in <2min.

## API Key — check in this order

1. **`WAVESPEED_API_KEY` env var** — already set in all Clawster containers, just use it directly
2. `TOOLS.md` in the workspace — look for `WaveSpeed AI` section
3. Ask the user

**Never search for the key** — if `WAVESPEED_API_KEY` is in the environment, it's ready to go. Check with:
```bash
echo $WAVESPEED_API_KEY
```

### Get your API key

Sign up at **[wavespeed.ai](https://wavespeedai.pxf.io/3kPoRd)** → Dashboard → API Keys.  
New accounts get free credits. Pay-as-you-go pricing — no subscription required.

```bash
export WAVESPEED_API_KEY=your_key_here
```

The skill script is at `skills/wavespeed/scripts/wavespeed.js`.

## Usage

```bash
# Image generation
node wavespeed.js generate --model flux --prompt "sunset over mountains" --output out.png
node wavespeed.js generate --model seedream --prompt "..." --size 1024x1024

# Image editing (face/portrait-safe — preserves identity)
node wavespeed.js edit --model nbp --prompt "change bathrobe to black hoodie, dark background" \
  --image https://example.com/photo.jpg --output result.png

# Video from image
node wavespeed.js video --model wan-i2v --prompt "slow cinematic zoom" \
  --image https://example.com/frame.jpg --output clip.mp4

# List all aliases
node wavespeed.js models

# Check task status
node wavespeed.js status --id task_abc123
```

## Key Models (Quick Reference)

| Task | Alias | Best for |
|------|-------|---------|
| Edit photo keeping face | `nbp` | Portrait retouching, outfit/bg change |
| Fast image gen | `flux-schnell` | Drafts, quick tests |
| Best image quality | `flux-pro` / `seedream` | Final outputs |
| Image → Video | `wan-i2v` | Fast, affordable |
| Premium video | `kling` / `veo` | Cinematic quality |
| Text → Video | `sora` / `veo` | Story videos |

See `references/models.md` for full model list with IDs, params, and pricing.

## Important Notes

- **Image editing** (`nbp`, `nb-edit`): always pass images as `images: [url]` array — this is required
- **Face preservation**: `google/nano-banana-pro/edit` is the best model for editing photos while keeping the person's face identical
- Output files are saved to current directory by default; use `--output` to specify path
- Videos can take 2-5 minutes; script auto-polls with progress indicator
- For multiple input images (multi-reference editing), use `--images url1,url2`

## [Additional Markdown]

### README.md

# WaveSpeed AI — Image & Video Generation for AI Agents

700+ AI models (Google, OpenAI, ByteDance, Kling, Luma) via one unified API.  
Images in **< 2 seconds**, videos in **< 2 minutes**.

---

## What you can do

- **Generate images** from text prompts — FLUX, Seedream, Qwen
- **Edit photos** while keeping faces identical — nano-banana-pro changes outfits, backgrounds without touching the face
- **Animate images** → video — Wan, Kling, Hailuo
- **Generate videos** from text — Sora, Veo, Wan T2V
- **Upscale videos** to 4K

---

## Quick Start

```bash
# Install dependencies
npm install axios form-data

# Set your API key
export WAVESPEED_API_KEY=your_key_here

# Generate an image (7 seconds)
node wavespeed.js generate --model flux-schnell --prompt "sunset over mountains" --output out.png

# Edit a photo — keeps face, changes everything else
node wavespeed.js edit --model nbp --prompt "change outfit to black hoodie, dark background" \
  --image https://example.com/photo.jpg --output result.png

# Animate image to video
node wavespeed.js video --model wan-i2v --prompt "slow cinematic zoom" \
  --image https://example.com/frame.jpg --output clip.mp4
```

---

## Get your API key

Sign up at **[wavespeed.ai](https://wavespeedai.pxf.io/3kPoRd)** → Dashboard → API Keys.  
New accounts get free credits. Pay-as-you-go — no subscription needed.

---

## Key Models

| Task | Alias | Speed | Notes |
|------|-------|-------|-------|
| Edit photo (face-safe) | `nbp` | ~10s | Best for portraits — face stays identical |
| Fast image gen | `flux-schnell` | ~7s | Drafts and previews |
| Best image quality | `seedream` | ~15s | Final outputs |
| Image → Video | `wan-i2v` | ~90s | Fast and affordable |
| Premium video | `kling` | ~2min | Cinematic quality |
| Text → Video | `sora` / `veo` | ~3min | Story videos |
| 4K upscale | `upscale` | ~60s | Video resolution enhancement |

Run `node wavespeed.js models` to see all 700+ available models.

---

## Usage

```bash
# Generate
node wavespeed.js generate --model <alias> --prompt "..." --output out.png

# Edit (face-preserving)
node wavespeed.js edit --model nbp --prompt "..." --image <url> --output result.png

# Video from image
node wavespeed.js video --model wan-i2v --prompt "..." --image <url> --output clip.mp4

# Check task status
node wavespeed.js status --id task_abc123

# List all model aliases
node wavespeed.js models
```

---

## License

MIT

### references/models.md

# WaveSpeed AI Model Reference

API Base: `https://api.wavespeed.ai/api/v3/`
Auth: `Authorization: Bearer $WAVESPEED_API_KEY`

## Image Generation (text-to-image)

| Alias | Model ID | Notes |
|-------|----------|-------|
| `flux` | `wavespeed-ai/flux-dev` | Fast, general purpose |
| `flux-schnell` | `wavespeed-ai/flux-schnell` | Ultra fast, lower quality |
| `flux-pro` | `wavespeed-ai/flux-pro-v1.1-ultra` | Highest quality FLUX |
| `sdxl` | `wavespeed-ai/stable-diffusion-xl` | Classic SDXL |
| `seedream` | `bytedance/seedream-v3.1` | ByteDance, photorealistic |
| `qwen` | `wavespeed-ai/qwen-image/text-to-image` | 20B model, very detailed |

## Image Editing (image-to-image)

| Alias | Model ID | Notes |
|-------|----------|-------|
| `nbp` / `nbp-edit` | `google/nano-banana-pro/edit` | **Best face/portrait editing**, Gemini 3 Pro |
| `nb-edit` | `google/nano-banana/edit` | Gemini 2.5 Flash, faster & cheaper |

**Params for edit endpoints:**
```json
{
  "prompt": "change white bathrobe to black hoodie, dark background",
  "images": ["https://cdn.example.com/photo.jpg"]
}
```

## Video Generation

| Alias | Model ID | Notes |
|-------|----------|-------|
| `wan-i2v` | `wavespeed-ai/wan-2.2/i2v-720p` | Image-to-video 720p, fast |
| `wan-t2v` | `alibaba/wan-2.6/image-to-video-pro` | High quality, cinematic |
| `kling` | `kling-ai/kling-o1/image-to-video-pro` | Premium Kling O1 |
| `veo` | `google/veo-3.1/text-to-video` | Google Veo 3.1, 1080p |
| `sora` | `openai/sora-2/text-to-video` | OpenAI Sora 2 |
| `hailuo` | `minimax/hailuo-02/i2v-standard` | Minimax Hailuo 1080p |

## Utilities

| Alias | Model ID | Notes |
|-------|----------|-------|
| `upscale` | `wavespeed-ai/ultimate-video-upscaler` | 4K video upscaling |

## API Flow

### 1. Submit task
```bash
POST https://api.wavespeed.ai/api/v3/{model-id}
Authorization: Bearer $KEY
Content-Type: application/json

{"prompt": "...", "images": ["..."]}
```
Response: `{ "code": 200, "data": { "id": "task_id", "urls": { "get": "..." } } }`

### 2. Poll result
```bash
GET https://api.wavespeed.ai/api/v3/predictions/{task-id}/result
```
Response when done: `{ "data": { "status": "completed", "outputs": ["https://cdn.wavespeed.ai/..."] } }`

Status values: `created` → `processing` → `completed` / `failed`

## Pricing (approximate)
- Image generation: ~$0.003-0.05 per image
- Video generation: ~$0.10-2.00 per video
- Image editing: ~$0.01-0.05 per edit

## Full model catalog
Browse 700+ models at: https://wavespeed.ai/models


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "al1enjesus",
  "slug": "wavespeed",
  "displayName": "WaveSpeed AI",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771911144998,
    "commit": "https://github.com/openclaw/skills/commit/f0b3d688428157faf0124ca45d8fb18abb77061b"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771532185592,
      "commit": "https://github.com/openclaw/skills/commit/d20790405097f92c01c5cea1fd3658b1a0b892f6"
    }
  ]
}
```

### package.json

```json
{
  "name": "wavespeed",
  "version": "1.1.0",
  "description": "Generate and edit images and videos using WaveSpeed AI's 700+ model library",
  "author": "al1enjesus",
  "license": "MIT",
  "keywords": ["wavespeed", "image-generation", "video-generation", "ai", "flux", "kling", "nano-banana"],
  "openclaw": {
    "skill": {
      "name": "wavespeed",
      "description": "Generate and edit images and videos using WaveSpeed AI's 700+ model library. Use when the user wants to generate images from text prompts (FLUX, Seedream, Qwen), edit or retouch photos (nano-banana-pro/edit keeps faces identical while changing clothes/background), generate videos from images or text (Kling, Veo, Sora, Wan, Hailuo), or upscale videos to 4K."
    }
  }
}
```

### scripts/wavespeed.js

```javascript
#!/usr/bin/env node
/**
 * WaveSpeed AI CLI — Generate images and videos via 700+ models
 * Usage:
 *   wavespeed.js generate --model <model-id> --prompt "..." [--output file.png]
 *   wavespeed.js edit     --model <model-id> --prompt "..." --image <url> [--images <url2>] [--output file.png]
 *   wavespeed.js video    --model <model-id> --prompt "..." [--image <url>] [--output file.mp4]
 *   wavespeed.js models   [--search <query>]
 *   wavespeed.js status   --id <task-id>
 */

const https = require('https');
const fs = require('fs');
const path = require('path');

const API_BASE = 'api.wavespeed.ai';
const API_KEY = process.env.WAVESPEED_API_KEY;

// ── Quick model aliases ─────────────────────────────────────────────────────
const ALIASES = {
  'nbp':        'google/nano-banana-pro/edit',
  'nbp-edit':   'google/nano-banana-pro/edit',
  'nb-edit':    'google/nano-banana/edit',
  'flux':       'wavespeed-ai/flux-dev',
  'flux-schnell': 'wavespeed-ai/flux-schnell',
  'flux-pro':   'wavespeed-ai/flux-pro-v1.1-ultra',
  'sdxl':       'wavespeed-ai/stable-diffusion-xl',
  'seedream':   'bytedance/seedream-v3.1',
  'qwen':       'wavespeed-ai/qwen-image/text-to-image',
  'kling':      'kling-ai/kling-o1/image-to-video-pro',
  'veo':        'google/veo-3.1/text-to-video',
  'sora':       'openai/sora-2/text-to-video',
  'wan-i2v':    'wavespeed-ai/wan-2.2/i2v-720p',
  'wan-t2v':    'alibaba/wan-2.6/image-to-video-pro',
  'hailuo':     'minimax/hailuo-02/i2v-standard',
  'upscale':    'wavespeed-ai/ultimate-video-upscaler',
};

function resolveModel(id) {
  return ALIASES[id] || id;
}

// ── HTTP helpers ─────────────────────────────────────────────────────────────
function req(method, apiPath, body) {
  return new Promise((resolve, reject) => {
    const data = body ? JSON.stringify(body) : null;
    const opts = {
      hostname: API_BASE,
      path: apiPath,
      method,
      headers: {
        'Authorization': `Bearer ${API_KEY}`,
        'Content-Type': 'application/json',
        ...(data ? { 'Content-Length': Buffer.byteLength(data) } : {}),
      },
    };
    const r = https.request(opts, res => {
      let d = '';
      res.on('data', c => d += c);
      res.on('end', () => {
        try { resolve(JSON.parse(d)); }
        catch { resolve({ raw: d }); }
      });
    });
    r.on('error', reject);
    if (data) r.write(data);
    r.end();
  });
}

async function submit(modelId, params) {
  const resp = await req('POST', `/api/v3/${modelId}`, params);
  if (resp.code !== 200) throw new Error(`Submit failed: ${resp.message} (code ${resp.code})`);
  return resp.data;
}

async function poll(taskId, maxMs = 300000) {
  const start = Date.now();
  while (Date.now() - start < maxMs) {
    await new Promise(r => setTimeout(r, 2000));
    const resp = await req('GET', `/api/v3/predictions/${taskId}/result`);
    if (resp.code !== 200) throw new Error(`Poll failed: ${resp.message}`);
    const d = resp.data;
    process.stderr.write(`\r⏳ ${d.status} (${Math.round((Date.now() - start) / 1000)}s)...`);
    if (d.status === 'completed') {
      process.stderr.write('\n');
      return d.outputs;
    }
    if (d.status === 'failed') throw new Error(`Generation failed: ${d.error}`);
  }
  throw new Error('Timeout waiting for result');
}

async function download(url, dest) {
  return new Promise((resolve, reject) => {
    const proto = url.startsWith('https') ? https : require('http');
    const f = fs.createWriteStream(dest);
    proto.get(url, res => {
      if (res.statusCode === 301 || res.statusCode === 302) {
        f.close();
        return download(res.headers.location, dest).then(resolve).catch(reject);
      }
      res.pipe(f);
      f.on('finish', () => f.close(resolve));
    }).on('error', reject);
  });
}

// ── Commands ─────────────────────────────────────────────────────────────────
async function cmdGenerate(args) {
  const modelId = resolveModel(args.model || 'flux');
  const params = {
    prompt: args.prompt,
    ...(args.size ? { size: args.size } : {}),
    ...(args.width ? { width: parseInt(args.width) } : {}),
    ...(args.height ? { height: parseInt(args.height) } : {}),
    ...(args.seed ? { seed: parseInt(args.seed) } : {}),
  };
  console.error(`🎨 Generating with ${modelId}...`);
  const task = await submit(modelId, params);
  console.error(`📋 Task ID: ${task.id}`);
  const outputs = await poll(task.id);
  return handleOutputs(outputs, args.output, 'generated');
}

async function cmdEdit(args) {
  const modelId = resolveModel(args.model || 'nbp');
  const images = [
    ...(args.image ? [args.image] : []),
    ...(args.images ? args.images.split(',').map(s => s.trim()) : []),
  ];
  if (!images.length) throw new Error('--image <url> required for edit');
  const params = {
    prompt: args.prompt,
    images,
    ...(args.seed ? { seed: parseInt(args.seed) } : {}),
  };
  console.error(`✏️  Editing with ${modelId}...`);
  const task = await submit(modelId, params);
  console.error(`📋 Task ID: ${task.id}`);
  const outputs = await poll(task.id);
  return handleOutputs(outputs, args.output, 'edited');
}

async function cmdVideo(args) {
  const modelId = resolveModel(args.model || 'wan-i2v');
  const params = {
    prompt: args.prompt,
    ...(args.image ? { image: args.image } : {}),
    ...(args.duration ? { duration: parseInt(args.duration) } : {}),
  };
  console.error(`🎬 Generating video with ${modelId}...`);
  const task = await submit(modelId, params);
  console.error(`📋 Task ID: ${task.id}`);
  const outputs = await poll(task.id, 600000); // videos take longer
  return handleOutputs(outputs, args.output, 'video');
}

async function cmdStatus(args) {
  if (!args.id) throw new Error('--id <task-id> required');
  const resp = await req('GET', `/api/v3/predictions/${args.id}/result`);
  if (resp.code !== 200) throw new Error(resp.message);
  const d = resp.data;
  console.log(`Status: ${d.status}`);
  if (d.outputs?.length) console.log(`Outputs:\n${d.outputs.join('\n')}`);
  if (d.error) console.log(`Error: ${d.error}`);
  return d;
}

async function cmdModels(args) {
  console.log('=== WaveSpeed AI Model Aliases ===\n');
  for (const [alias, id] of Object.entries(ALIASES)) {
    console.log(`  ${alias.padEnd(16)} → ${id}`);
  }
  console.log('\nUse full model IDs like: google/nano-banana-pro/edit');
  console.log('Browse all 700+ models at: https://wavespeed.ai/models');
}

async function handleOutputs(outputs, outputFlag, defaultPrefix) {
  if (!outputs?.length) throw new Error('No outputs returned');
  
  const results = [];
  for (let i = 0; i < outputs.length; i++) {
    const url = outputs[i];
    let dest;
    if (outputFlag) {
      dest = outputs.length === 1 ? outputFlag : outputFlag.replace(/(\.\w+)$/, `-${i+1}$1`);
    } else {
      const ext = url.match(/\.(png|jpg|jpeg|webp|mp4|gif)/i)?.[1] || 'png';
      dest = `${defaultPrefix}-${Date.now()}${i > 0 ? `-${i+1}` : ''}.${ext}`;
    }
    console.error(`⬇️  Downloading → ${dest}`);
    await download(url, dest);
    console.log(dest);
    results.push(dest);
  }
  return results;
}

// ── Arg parser ───────────────────────────────────────────────────────────────
function parseArgs(argv) {
  const cmd = argv[0];
  const args = {};
  for (let i = 1; i < argv.length; i++) {
    if (argv[i].startsWith('--')) {
      const key = argv[i].slice(2);
      args[key] = argv[i + 1] && !argv[i + 1].startsWith('--') ? argv[++i] : true;
    }
  }
  return { cmd, args };
}

// ── Main ─────────────────────────────────────────────────────────────────────
async function main() {
  if (!API_KEY) {
    console.error('❌ WAVESPEED_API_KEY env var not set');
    process.exit(1);
  }
  const { cmd, args } = parseArgs(process.argv.slice(2));
  
  switch (cmd) {
    case 'generate': await cmdGenerate(args); break;
    case 'edit':     await cmdEdit(args);     break;
    case 'video':    await cmdVideo(args);    break;
    case 'status':   await cmdStatus(args);   break;
    case 'models':   await cmdModels(args);   break;
    default:
      console.error('Commands: generate | edit | video | status | models');
      console.error('');
      console.error('Examples:');
      console.error('  wavespeed.js generate --model flux --prompt "sunset over mountains" --output out.png');
      console.error('  wavespeed.js edit --model nbp --prompt "change to black hoodie" --image https://... --output avatar.png');
      console.error('  wavespeed.js video --model wan-i2v --prompt "camera slowly zooms in" --image https://... --output video.mp4');
      console.error('  wavespeed.js models');
      process.exit(1);
  }
}

main().catch(e => { console.error('❌', e.message); process.exit(1); });
```

