---
name: instagram-poster
description: >
  Post images to Instagram automatically via Telegram. Generates images with WaveSpeed or uses
  your own. Bypasses Instagram bot detection using residential proxy. Use when: user wants to
  post to Instagram, auto-post image, share photo on Instagram, instagram autoposter, schedule
  instagram post, publish to instagram, post reel image. Requires IG_USERNAME + IG_PASSWORD env vars
  or a saved session. Needs human-browser skill for residential proxy.
metadata:
  openclaw:
    emoji: 📸
    os: [linux, darwin, win32]
    requires:
      skills: [human-browser]
      env: [IG_USERNAME, IG_PASSWORD]
---

# instagram-poster

Post images to Instagram directly from your AI agent — bypasses bot detection with a real residential IP.

## Quick start

```bash
node {baseDir}/scripts/post.js \
  --image ./photo.jpg \
  --caption "Good morning 🌅 #photography" \
  --user YOUR_USERNAME \
  --pass YOUR_PASSWORD
```

Post a WaveSpeed-generated image:

```bash
# 1. Generate image
node /workspace/.agents/skills/wavespeed/scripts/wavespeed.js generate \
  --model flux-schnell --prompt "sunset over mountains" --output /tmp/post.png

# 2. Post to Instagram
node {baseDir}/scripts/post.js \
  --image /tmp/post.png \
  --caption "Golden hour 🏔️ #nature #photography"
```

## Options

| Flag | Env | Description |
|------|-----|-------------|
| `--image` | `IG_IMAGE` | Local file path or HTTPS URL |
| `--caption` | `IG_CAPTION` | Post caption (optional) |
| `--user` | `IG_USERNAME` | Instagram username |
| `--pass` | `IG_PASSWORD` | Instagram password |
| `--session` | `IG_SESSION_PATH` | Cookie session file (default: `~/.openclaw/ig-session.json`) |

## Session caching

On first run, logs in and saves cookies to `~/.openclaw/ig-session.json`.
Subsequent runs reuse the session — no re-login needed.

## Config in openclaw.json

```json5
{
  skills: {
    entries: {
      "instagram-poster": {
        env: {
          IG_USERNAME: "your_username",
          IG_PASSWORD: "your_password"
        }
      }
    }
  }
}
```

## How it works

1. Launches a stealth browser with a **Romanian residential IP** (via human-browser)
2. Logs into Instagram as a real iPhone user — passes all bot checks
3. Uploads your image and submits the caption
4. Saves session cookies so you stay logged in

## Requirements

- [human-browser](https://clawhub.ai/skills/human-browser) skill installed
- Human Browser subscription (residential proxy) → [humanbrowser.dev](https://humanbrowser.dev)
- Instagram account credentials

## Agent usage example

```
User: Post this sunset photo to Instagram with caption "Golden hour 🌅"
Agent: node {baseDir}/scripts/post.js --image /tmp/sunset.jpg --caption "Golden hour 🌅"
```

## [Additional Markdown]

### README.md

# 📸 instagram-poster — OpenClaw Skill

> Post to Instagram from your AI agent. One command. Real residential IP. No blocks.

[![ClawHub](https://img.shields.io/badge/ClawHub-instagram--poster-orange)](https://clawhub.ai/skills/instagram-poster)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

---

## What it does

Tell your AI agent (in Telegram, Signal, wherever) to post an image to Instagram.
It generates or downloads the image, logs in with a stealth browser, and posts — all automatically.

```
You:   "Generate a sunset over mountains and post it to Instagram"

Agent: → WaveSpeed generates image
       → Human Browser logs into Instagram (Romanian IP, iPhone fingerprint)
       → Posts with your caption
       → Done ✅
```

---

## Install

```bash
clawhub install instagram-poster
```

Or clone:

```bash
git clone https://github.com/YOUR_USERNAME/instagram-poster
```

---

## Usage

**Post a local image:**
```bash
node scripts/post.js \
  --image ./photo.jpg \
  --caption "Good morning ☀️ #photography" \
  --user your_instagram \
  --pass your_password
```

**Post from URL:**
```bash
node scripts/post.js \
  --image https://example.com/image.jpg \
  --caption "Look at this 👀"
```

**Generate + post (WaveSpeed → Instagram):**
```bash
# Generate
node .agents/skills/wavespeed/scripts/wavespeed.js generate \
  --model flux-schnell \
  --prompt "cinematic sunset over mountains, golden hour" \
  --output /tmp/post.png

# Post
node scripts/post.js \
  --image /tmp/post.png \
  --caption "Golden hour 🏔️ #nature #ai"
```

---

## How it works

Instagram blocks 99% of automation tools because they run on **datacenter IPs**.
This skill uses [Human Browser](https://humanbrowser.dev) to browse from a **real Romanian residential IP** with an **iPhone 15 Pro fingerprint** — indistinguishable from a real user.

```
Your VPS IP  →  Cloudflare/Meta ban  ❌
Romanian residential IP  →  Passes all checks  ✅
```

**Flow:**
1. Downloads/resolves image (URL or local file)
2. Launches stealth browser (residential proxy + iPhone fingerprint)
3. Logs in to Instagram (or restores saved session)
4. Clicks "New Post" → uploads image → adds caption → shares
5. Saves session cookies (no re-login next time)

---

## Configuration

Set credentials via env vars or config:

**Environment variables:**
```bash
export IG_USERNAME="your_username"
export IG_PASSWORD="your_password"
```

**OpenClaw config (`~/.openclaw/openclaw.json`):**
```json5
{
  skills: {
    entries: {
      "instagram-poster": {
        env: {
          IG_USERNAME: "your_username",
          IG_PASSWORD: "your_password"
        }
      }
    }
  }
}
```

**Session caching:**
First run logs in and saves cookies to `~/.openclaw/ig-session.json`.
Next runs reuse the session automatically.

---

## Requirements

| Requirement | Details |
|-------------|---------|
| [human-browser](https://clawhub.ai/skills/human-browser) | Stealth browser skill (free) |
| Residential proxy | Required for bypassing Instagram's IP checks → [humanbrowser.dev](https://humanbrowser.dev) from $13.99/mo |
| Instagram account | Your own account credentials |

> **Why do you need a residential proxy?**  
> Instagram (Meta) instantly blocks datacenter IPs (AWS, Hetzner, DigitalOcean, etc.).  
> A residential IP from a real home ISP passes all their checks. No proxy = instant block.

---

## Agent prompt examples

```
Post my photo.jpg to Instagram with caption "Weekend vibes 🌊"
Generate a photo of a Tokyo street at night and post it to Instagram
Post to Instagram: [image] with caption "Morning run done ✅"
```

---

## License

MIT — free to use, modify, distribute.

Part of the [OpenClaw](https://github.com/openclaw/openclaw) ecosystem.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "al1enjesus",
  "slug": "instagram-poster",
  "displayName": "Instagram Poster",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771791726214,
    "commit": "https://github.com/openclaw/skills/commit/3921fd3dfba8ea49db9e29302713dc3695699ee4"
  },
  "history": []
}
```

### scripts/post.js

```javascript
#!/usr/bin/env node
/**
 * Instagram Auto-Poster
 * Uses Human Browser (residential proxy) to post images to Instagram
 *
 * Usage:
 *   node post.js --image ./photo.jpg --caption "Hello world 🌍" --user USERNAME --pass PASSWORD
 *   node post.js --image https://example.com/image.jpg --caption "..." --user u --pass p
 *   node post.js --image ./photo.jpg --caption "..." --session /tmp/ig-session.json
 *
 * Env vars:
 *   IG_USERNAME, IG_PASSWORD, IG_SESSION_PATH
 */

const path = require('path');
const fs   = require('fs');
const https = require('https');
const os   = require('os');

// --- Args ---
const args = process.argv.slice(2);
const get  = (flag) => { const i = args.indexOf(flag); return i !== -1 ? args[i + 1] : null; };

const imageArg    = get('--image')   || process.env.IG_IMAGE;
const caption     = get('--caption') || process.env.IG_CAPTION || '';
const username    = get('--user')    || process.env.IG_USERNAME;
const password    = get('--pass')    || process.env.IG_PASSWORD;
const sessionPath = get('--session') || process.env.IG_SESSION_PATH || path.join(os.homedir(), '.openclaw', 'ig-session.json');

if (!imageArg) { console.error('❌  --image required'); process.exit(1); }
if (!username && !fs.existsSync(sessionPath)) {
  console.error('❌  --user / --pass required (or saved session at', sessionPath, ')');
  process.exit(1);
}

// --- Helpers ---
function sleep(ms) { return new Promise(r => setTimeout(r, ms)); }

async function downloadImage(url, dest) {
  return new Promise((resolve, reject) => {
    const file = fs.createWriteStream(dest);
    https.get(url, (res) => {
      if (res.statusCode >= 300 && res.statusCode < 400 && res.headers.location) {
        file.close();
        downloadImage(res.headers.location, dest).then(resolve).catch(reject);
        return;
      }
      res.pipe(file);
      file.on('finish', () => file.close(resolve));
    }).on('error', (e) => { fs.unlink(dest, () => {}); reject(e); });
  });
}

// --- Main ---
(async () => {
  const { launchHuman, getTrial } = require(
    path.resolve(__dirname, '../../../human-browser/scripts/browser-human')
  );

  // Resolve image to local file
  let localImage = imageArg;
  if (imageArg.startsWith('http://') || imageArg.startsWith('https://')) {
    const tmp = path.join(os.tmpdir(), `ig-upload-${Date.now()}.jpg`);
    console.log('📥  Downloading image...');
    await downloadImage(imageArg, tmp);
    localImage = tmp;
    console.log('✅  Downloaded to', tmp);
  } else {
    localImage = path.resolve(imageArg);
  }

  if (!fs.existsSync(localImage)) {
    console.error('❌  Image file not found:', localImage);
    process.exit(1);
  }

  // Get residential proxy
  console.log('🌐  Connecting via residential proxy...');
  await getTrial();

  const { browser, page } = await launchHuman({ mobile: false });
  console.log('✅  Browser ready');

  try {
    // --- Login or restore session ---
    if (fs.existsSync(sessionPath)) {
      console.log('🍪  Restoring session from', sessionPath);
      const ctx = browser.contexts()[0];
      const saved = JSON.parse(fs.readFileSync(sessionPath, 'utf8'));
      await ctx.addCookies(saved);
      await page.goto('https://www.instagram.com/', { waitUntil: 'networkidle', timeout: 30000 });
      await sleep(3000);

      // Check if still logged in
      const isLoggedIn = await page.evaluate(() => {
        return !document.querySelector('input[name="username"]');
      });

      if (!isLoggedIn) {
        console.log('⚠️   Session expired, logging in fresh...');
        fs.unlinkSync(sessionPath);
        await doLogin(page, username, password);
        await saveSession(browser, sessionPath);
      } else {
        console.log('✅  Session valid');
      }
    } else {
      await page.goto('https://www.instagram.com/accounts/login/', { waitUntil: 'networkidle', timeout: 30000 });
      await sleep(3000);
      await doLogin(page, username, password);
      await saveSession(browser, sessionPath);
    }

    // --- Post image ---
    console.log('📸  Starting post flow...');
    await sleep(2000);

    // Click the Create/+ button (new post)
    // Try multiple selectors for the create button
    let createClicked = false;

    // Method 1: aria-label
    try {
      await page.click('[aria-label="New post"]', { timeout: 5000 });
      createClicked = true;
      console.log('✅  Clicked New post (aria-label)');
    } catch {}

    // Method 2: SVG-based create button
    if (!createClicked) {
      try {
        const createBtn = await page.evaluateHandle(() => {
          const links = document.querySelectorAll('a[href], button');
          for (const el of links) {
            const text = el.getAttribute('aria-label') || el.textContent || '';
            if (text.toLowerCase().includes('new post') || text.toLowerCase().includes('create')) {
              return el;
            }
          }
          return null;
        });
        if (createBtn) {
          await createBtn.click();
          createClicked = true;
          console.log('✅  Clicked create button');
        }
      } catch {}
    }

    // Method 3: Navigate directly to create flow
    if (!createClicked) {
      console.log('⚠️   Trying direct navigation to create...');
      await page.goto('https://www.instagram.com/', { waitUntil: 'networkidle', timeout: 20000 });
      await sleep(2000);

      // Look for + button in navbar
      const svgClicked = await page.evaluate(() => {
        const svgs = document.querySelectorAll('svg[aria-label]');
        for (const svg of svgs) {
          const lbl = svg.getAttribute('aria-label') || '';
          if (lbl.toLowerCase().includes('new post') || lbl.toLowerCase().includes('create')) {
            svg.closest('a, button, div[role="button"]')?.click();
            return true;
          }
        }
        return false;
      });
      if (svgClicked) createClicked = true;
    }

    if (!createClicked) {
      throw new Error('Could not find Create/New Post button. Instagram UI may have changed.');
    }

    await sleep(2000);

    // Upload file input (Instagram uses a hidden file input)
    const [fileChooser] = await Promise.all([
      page.waitForFileChooser({ timeout: 10000 }).catch(() => null),
      page.click('input[type="file"]').catch(async () => {
        // Sometimes the file input is hidden — trigger it
        await page.evaluate(() => {
          const input = document.querySelector('input[type="file"]');
          if (input) input.click();
        });
      })
    ]);

    if (fileChooser) {
      await fileChooser.setFiles(localImage);
    } else {
      // Direct set via input element
      const input = await page.$('input[type="file"]');
      if (!input) throw new Error('No file input found');
      await input.setInputFiles(localImage);
    }
    console.log('✅  Image uploaded');
    await sleep(3000);

    // Click "Next" (may appear multiple times - aspect ratio → filters → caption)
    for (let i = 0; i < 3; i++) {
      const nextBtn = await page.$('button:has-text("Next")') ||
                      await page.evaluateHandle(() => {
                        const btns = document.querySelectorAll('button');
                        for (const b of btns) {
                          if (b.textContent.trim() === 'Next') return b;
                        }
                        return null;
                      });
      if (nextBtn) {
        await nextBtn.click();
        console.log(`✅  Clicked Next (step ${i + 1})`);
        await sleep(2500);
      } else {
        break;
      }
    }

    // Add caption
    if (caption) {
      const captionArea = await page.$('div[aria-label="Write a caption..."]') ||
                          await page.$('[contenteditable="true"]') ||
                          await page.$('textarea');

      if (captionArea) {
        await captionArea.click();
        await sleep(500);
        await page.keyboard.type(caption, { delay: 30 });
        console.log('✅  Caption added');
      } else {
        console.warn('⚠️   Caption field not found — posting without caption');
      }
      await sleep(1000);
    }

    // Click Share
    const shareBtn = await page.$('button:has-text("Share")') ||
                     await page.evaluateHandle(() => {
                       const btns = document.querySelectorAll('button');
                       for (const b of btns) {
                         if (b.textContent.trim() === 'Share') return b;
                       }
                       return null;
                     });

    if (!shareBtn) throw new Error('Share button not found');
    await shareBtn.click();
    console.log('🚀  Share clicked!');

    // Wait for confirmation
    await sleep(5000);
    const posted = await page.evaluate(() => {
      return document.body.innerText.includes('Your post has been shared') ||
             document.body.innerText.includes('Post shared') ||
             document.querySelector('[aria-label="Post shared"]') !== null;
    });

    if (posted) {
      console.log('🎉  Post published successfully!');
    } else {
      console.log('✅  Share button clicked. Check your Instagram profile to confirm.');
    }

  } finally {
    await browser.close();
    console.log('🏁  Done');
  }
})();

// --- Helpers ---

async function doLogin(page, user, pass) {
  if (!user || !pass) {
    throw new Error('Username and password required for fresh login');
  }
  console.log('🔐  Logging in as', user);

  try {
    await page.waitForSelector('input[name="username"]', { timeout: 15000 });
  } catch {
    throw new Error('Login form not found. Instagram may have changed their UI.');
  }

  await page.locator('input[name="username"]').fill(user);
  await sleep(800);
  await page.locator('input[name="password"]').fill(pass);
  await sleep(1000);
  await page.keyboard.press('Enter');
  await sleep(8000);

  // Handle "Save login info?" dialog
  const saveBtn = await page.$('button:has-text("Save info")');
  if (saveBtn) { await saveBtn.click(); await sleep(1000); }

  // Handle "Turn on notifications?" dialog
  const notNow = await page.$('button:has-text("Not now")');
  if (notNow) { await notNow.click(); await sleep(1000); }

  console.log('✅  Logged in');
}

async function saveSession(browser, sessionPath) {
  const ctx = browser.contexts()[0];
  const cookies = await ctx.cookies();
  fs.mkdirSync(path.dirname(sessionPath), { recursive: true });
  fs.writeFileSync(sessionPath, JSON.stringify(cookies, null, 2));
  console.log('💾  Session saved to', sessionPath);
}
```

