---
name: web-form-automation
description: Automate web form interactions including login, file upload, text input, and form submission using Playwright. Use when user needs to automate website interactions, upload files to web forms, fill out forms with text input, click buttons, or submit data to web applications. Supports session management via cookies, compressed image uploads (webp), and proper event triggering for reliable form submission.
---

# Web Form Automation

Automate web form interactions reliably using Playwright with best practices for session management, file uploads, and form submission.

## Quick Start

```javascript
const { chromium } = require('playwright');

// Basic form automation
const browser = await chromium.launch({ headless: true });
const page = await browser.newPage();
await page.goto('https://example.com/form');

// Upload compressed images
await page.locator('input[type="file"]').setInputFiles('/path/to/image.webp');

// Type text (triggers events properly)
await page.locator('textarea').pressSequentially('Your text', { delay: 30 });

// Submit form
await page.locator('button[type="submit"]').click({ force: true });
```

## Session Management

### Using Browser Session Data

When user provides a JSON file with session data:

```javascript
const sessionData = JSON.parse(fs.readFileSync('session.json', 'utf8'));

// Set cookies before navigating
for (const cookie of sessionData.cookies || []) {
  await context.addCookies([cookie]);
}

// Set localStorage/sessionStorage
await page.evaluate((data) => {
  for (const [k, v] of Object.entries(data.localStorage || {})) {
    localStorage.setItem(k, v);
  }
}, sessionData);
```

## File Upload Best Practices

### Image Compression

Always compress images before upload for reliability:

```bash
# Convert to webp for best compression
convert input.png output.webp

# Or resize if needed
convert input.png -resize 1024x1024 output.webp
```

**Size comparison:**
- Original PNG: ~4MB
- Compressed PNG: ~1MB  
- WebP: ~30-50KB (99% smaller)

### Upload Sequence

```javascript
// 1. Find file inputs
const fileInputs = await page.locator('input[type="file"]').all();

// 2. Upload with waiting time
await fileInputs[0].setInputFiles('/path/to/start.webp');
await page.waitForTimeout(3000); // Wait for upload to process

await fileInputs[1].setInputFiles('/path/to/end.webp');
await page.waitForTimeout(3000);
```

## Text Input Best Practices

### Use pressSequentially, not fill()

❌ **Don't use fill()** - doesn't trigger input events:
```javascript
await textInput.fill('text'); // May not activate submit button
```

✅ **Use pressSequentially()** - simulates real typing:
```javascript
await textInput.pressSequentially('text', { delay: 30 });
```

### Trigger Events Manually (if needed)

```javascript
await page.evaluate(() => {
  const el = document.querySelector('textarea');
  el.dispatchEvent(new Event('input', { bubbles: true }));
  el.dispatchEvent(new Event('change', { bubbles: true }));
});
```

## Button Clicking

### Force Click When Disabled

If button appears disabled but should be clickable:

```javascript
await button.click({ force: true });
```

### Check Button State

```javascript
const isEnabled = await button.isEnabled();
const isVisible = await button.isVisible();
```

## Complete Example: Video Generation Form

```javascript
const { chromium } = require('playwright');
const fs = require('fs');

async function submitVideoForm(sessionFile, startImage, endImage, prompt) {
  const browser = await chromium.launch({ 
    headless: true, 
    args: ['--no-sandbox'] 
  });
  const context = await browser.newContext();
  const page = await context.newPage();
  
  // Load session if provided
  if (fs.existsSync(sessionFile)) {
    const session = JSON.parse(fs.readFileSync(sessionFile, 'utf8'));
    // Set cookies, localStorage...
  }
  
  // Navigate
  await page.goto('https://example.com/video', { 
    waitUntil: 'domcontentloaded' 
  });
  await page.waitForTimeout(3000);
  
  // Upload images (webp compressed)
  const inputs = await page.locator('input[type="file"]').all();
  await inputs[0].setInputFiles(startImage);
  await page.waitForTimeout(3000);
  await inputs[1].setInputFiles(endImage);
  await page.waitForTimeout(3000);
  
  // Select options
  await page.click('text=Seedance 2.0 Fast');
  await page.click('text=15s');
  
  // Type prompt
  const textarea = page.locator('textarea').first();
  await textarea.pressSequentially(prompt, { delay: 30 });
  await page.waitForTimeout(2000);
  
  // Submit
  await page.locator('button[class*="submit"]').click({ force: true });
  
  // Wait and screenshot
  await page.waitForTimeout(5000);
  await page.screenshot({ path: 'result.png' });
  
  await browser.close();
}
```

## Scripts

The `scripts/` directory contains reusable automation scripts:

- `webp-compress.sh` - Convert images to webp format
- `form-submit.js` - Generic form submission template

## Troubleshooting

### Button stays gray/disabled
- Wait longer after file upload (3+ seconds)
- Ensure text input triggers events (use pressSequentially)
- Check if images are still uploading

### Upload times out
- Compress images to webp format first
- Reduce image dimensions if very large

### Form doesn't submit
- Use force: true for click
- Check button selector is correct
- Verify all required fields are filled

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "flyingzl",
  "slug": "web-form-automation",
  "displayName": "Web Form Automation",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771326781261,
    "commit": "https://github.com/openclaw/skills/commit/f821b049ed2dbeef4027521e6d9215731744a327"
  },
  "history": []
}
```

### scripts/form-submit.js

```javascript
const { chromium } = require('playwright');
const fs = require('fs');

/**
 * Generic web form automation template
 * 
 * Usage:
 *   node form-submit.js <config.json>
 * 
 * Config format:
 * {
 *   "url": "https://example.com/form",
 *   "sessionFile": "session.json", // optional
 *   "uploads": [
 *     { "selector": "input[name='file1']", "path": "/path/to/file1.webp" },
 *     { "selector": "input[name='file2']", "path": "/path/to/file2.webp" }
 *   ],
 *   "selects": [
 *     { "selector": "text=Option Name", "value": "Option Value" }
 *   ],
 *   "textInputs": [
 *     { "selector": "textarea", "text": "Your text here", "delay": 30 }
 *   ],
 *   "submitSelector": "button[type='submit']",
 *   "waitTime": 5000,
 *   "screenshot": "result.png"
 * }
 */

async function run(configPath) {
  const config = JSON.parse(fs.readFileSync(configPath, 'utf8'));
  
  const browser = await chromium.launch({ 
    headless: true, 
    args: ['--no-sandbox', '--disable-setuid-sandbox'] 
  });
  const context = await browser.newContext({ viewport: { width: 1280, height: 800 } });
  const page = await context.newPage();
  
  // Load session if provided
  if (config.sessionFile && fs.existsSync(config.sessionFile)) {
    console.log('🍪 Loading session...');
    const session = JSON.parse(fs.readFileSync(config.sessionFile, 'utf8'));
    
    // Set cookies
    if (session.cookies) {
      for (const cookie of session.cookies) {
        try {
          await context.addCookies([cookie]);
        } catch (e) {}
      }
    }
    
    // Set storage
    await page.goto(config.url, { waitUntil: 'domcontentloaded', timeout: 10000 });
    if (session.localStorage) {
      await page.evaluate((data) => {
        for (const [k, v] of Object.entries(data)) localStorage.setItem(k, v);
      }, session.localStorage);
    }
    if (session.sessionStorage) {
      await page.evaluate((data) => {
        for (const [k, v] of Object.entries(data)) sessionStorage.setItem(k, v);
      }, session.sessionStorage);
    }
    await page.reload({ waitUntil: 'domcontentloaded' });
  } else {
    await page.goto(config.url, { waitUntil: 'domcontentloaded', timeout: 60000 });
  }
  
  await page.waitForTimeout(3000);
  console.log('🔗 Page loaded');
  
  // Upload files
  if (config.uploads) {
    for (const upload of config.uploads) {
      console.log(`🖼️ Uploading ${upload.path}...`);
      const input = page.locator(upload.selector).first();
      await input.setInputFiles(upload.path);
      await page.waitForTimeout(3000);
    }
  }
  
  // Select options
  if (config.selects) {
    for (const sel of config.selects) {
      console.log(`🎬 Selecting ${sel.value}...`);
      await page.click(sel.selector);
      await page.waitForTimeout(500);
      await page.click(`text=${sel.value}`);
      await page.waitForTimeout(500);
    }
  }
  
  // Type text inputs
  if (config.textInputs) {
    for (const ti of config.textInputs) {
      console.log('📝 Typing text...');
      const input = page.locator(ti.selector).first();
      await input.click();
      await page.waitForTimeout(500);
      await input.pressSequentially(ti.text, { delay: ti.delay || 30 });
      await page.waitForTimeout(2000);
    }
  }
  
  // Screenshot before submit
  if (config.beforeScreenshot) {
    await page.screenshot({ path: config.beforeScreenshot, fullPage: true });
    console.log('📸 Before-submit screenshot saved');
  }
  
  // Submit form
  if (config.submitSelector) {
    console.log('🚀 Submitting...');
    const btn = page.locator(config.submitSelector).first();
    await btn.click({ force: true });
  }
  
  // Wait and screenshot
  const waitTime = config.waitTime || 5000;
  await page.waitForTimeout(waitTime);
  
  if (config.screenshot) {
    await page.screenshot({ path: config.screenshot, fullPage: true });
    console.log(`📸 Screenshot saved: ${config.screenshot}`);
  }
  
  await browser.close();
  console.log('✅ Done');
}

const configPath = process.argv[2];
if (!configPath) {
  console.error('Usage: node form-submit.js <config.json>');
  process.exit(1);
}

run(configPath).catch(console.error);
```

### scripts/webp-compress.sh

```shell
#!/bin/bash
# webp-compress.sh - Compress images to webp format for web upload

if [ $# -lt 2 ]; then
    echo "Usage: $0 <input-file> <output-file>"
    echo "Example: $0 photo.png photo.webp"
    exit 1
fi

INPUT="$1"
OUTPUT="$2"

if [ ! -f "$INPUT" ]; then
    echo "Error: Input file '$INPUT' not found"
    exit 1
fi

# Convert to webp (ImageMagick)
convert "$INPUT" "$OUTPUT"

# Show compression results
INPUT_SIZE=$(du -h "$INPUT" | cut -f1)
OUTPUT_SIZE=$(du -h "$OUTPUT" | cut -f1)

echo "Compressed: $INPUT ($INPUT_SIZE) -> $OUTPUT ($OUTPUT_SIZE)"
```

