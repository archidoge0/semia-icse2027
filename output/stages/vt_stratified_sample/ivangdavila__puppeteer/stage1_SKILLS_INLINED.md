---
name: Puppeteer
slug: puppeteer
version: 1.0.0
homepage: https://clawic.com/skills/puppeteer
description: Automate Chrome and Chromium with Puppeteer for scraping, testing, screenshots, and browser workflows.
metadata: {"clawdbot":{"emoji":"🎭","requires":{"bins":["node"]},"os":["linux","darwin","win32"]}}
---

## Setup

On first use, read `setup.md` for integration guidelines.

## When to Use

User needs browser automation: web scraping, E2E testing, PDF generation, screenshots, or any headless Chrome task. Agent handles page navigation, element interaction, waiting strategies, and data extraction.

## Architecture

Scripts and outputs in `~/puppeteer/`. See `memory-template.md` for structure.

```
~/puppeteer/
├── memory.md       # Status + preferences
├── scripts/        # Reusable automation scripts
└── output/         # Screenshots, PDFs, scraped data
```

## Quick Reference

| Topic | File |
|-------|------|
| Setup process | `setup.md` |
| Memory template | `memory-template.md` |
| Selectors guide | `selectors.md` |
| Waiting patterns | `waiting.md` |

## Core Rules

### 1. Always Wait Before Acting
Never click or type immediately after navigation. Always wait for the element:
```javascript
await page.waitForSelector('#button');
await page.click('#button');
```
Clicking without waiting causes "element not found" errors 90% of the time.

### 2. Use Specific Selectors
Prefer stable selectors in this order:
1. `[data-testid="submit"]` — test attributes (most stable)
2. `#unique-id` — IDs
3. `form button[type="submit"]` — semantic combinations
4. `.class-name` — classes (least stable, changes often)

Avoid: `div > div > div > button` — breaks on any DOM change.

### 3. Handle Navigation Explicitly
After clicks that navigate, wait for navigation:
```javascript
await Promise.all([
  page.waitForNavigation(),
  page.click('a.next-page')
]);
```
Without this, the script continues before the new page loads.

### 4. Set Realistic Viewport
Always set viewport for consistent rendering:
```javascript
await page.setViewport({ width: 1280, height: 800 });
```
Default viewport is 800x600 — many sites render differently or show mobile views.

### 5. Handle Popups and Dialogs
Dismiss dialogs before they block interaction:
```javascript
page.on('dialog', async dialog => {
  await dialog.dismiss(); // or dialog.accept()
});
```
Unhandled dialogs freeze the script.

### 6. Close Browser on Errors
Always wrap in try/finally:
```javascript
const browser = await puppeteer.launch();
try {
  // ... automation code
} finally {
  await browser.close();
}
```
Leaked browser processes consume memory and ports.

### 7. Respect Rate Limits
Add delays between requests to avoid blocks:
```javascript
await page.waitForTimeout(1000 + Math.random() * 2000);
```
Hammering sites triggers CAPTCHAs and IP bans.

## Common Traps

- `page.click()` on invisible element → fails silently, use `waitForSelector` with `visible: true`
- Screenshots of elements off-screen → blank image, scroll into view first
- `page.evaluate()` returns undefined → cannot return DOM nodes, only serializable data
- Headless blocked by site → use `headless: 'new'` or set user agent
- Form submit reloads page → `page.waitForNavigation()` or data is lost
- Shadow DOM elements invisible to selectors → use `page.evaluateHandle()` to pierce shadow roots
- Cookies not persisting → launch with `userDataDir` for session persistence

## Security & Privacy

**Data that stays local:**
- All scraped data in ~/puppeteer/output/
- Browser profile in specified userDataDir

**This skill does NOT:**
- Send scraped data anywhere
- Store credentials (you provide them per-script)
- Access files outside ~/puppeteer/

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `playwright` — Cross-browser automation alternative
- `chrome` — Chrome DevTools and debugging
- `web` — General web development

## Feedback

- If useful: `clawhub star puppeteer`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### memory-template.md

# Memory Template — Puppeteer

Create `~/puppeteer/memory.md` with this structure:

```markdown
# Puppeteer Memory

## Status
status: ongoing
version: 1.0.0
last: YYYY-MM-DD
integration: pending | done | declined

## Use Case
<!-- Primary: scraping | testing | screenshots | automation -->

## Environment
<!-- Node version, puppeteer version, headless preference -->

## Sites
<!-- Target sites, known selectors, auth patterns -->

## Scripts
<!-- Reusable scripts in ~/puppeteer/scripts/ -->

## Notes
<!-- Patterns that work, gotchas discovered -->

---
*Updated: YYYY-MM-DD*
```

## Folder Structure

```
~/puppeteer/
├── memory.md           # This file
├── scripts/            # Reusable automation scripts
│   ├── scrape-*.js
│   ├── test-*.js
│   └── screenshot-*.js
└── output/             # Generated files
    ├── screenshots/
    ├── pdfs/
    └── data/
```

## Status Values

| Value | Meaning |
|-------|---------|
| `ongoing` | Learning their patterns |
| `complete` | Has core scripts ready |
| `paused` | Not actively automating |

## Key Principles

- Save working selectors when discovered
- Note sites that block headless
- Track scripts that can be reused
- Update `last` on each session

### selectors.md

# Selectors — Puppeteer

## Selector Priority (Best to Worst)

| Priority | Type | Example | Stability |
|----------|------|---------|-----------|
| 1 | Test ID | `[data-testid="submit"]` | Highest |
| 2 | ID | `#login-button` | High |
| 3 | Name | `[name="email"]` | High |
| 4 | Role + Text | `button:has-text("Submit")` | Medium |
| 5 | Semantic | `form button[type="submit"]` | Medium |
| 6 | Class | `.btn-primary` | Low |
| 7 | XPath | `//div[@class="x"]/button` | Lowest |

## Common Patterns

### Forms
```javascript
// Input by label relationship
await page.type('input[name="email"]', 'user@example.com');
await page.type('input[name="password"]', 'secret');

// Submit button
await page.click('form button[type="submit"]');
// or
await page.click('input[type="submit"]');
```

### Navigation
```javascript
// Links
await page.click('a[href="/dashboard"]');
await page.click('nav a:has-text("Settings")');

// Menu items
await page.click('[role="menuitem"]:has-text("Logout")');
```

### Tables
```javascript
// Specific cell
await page.$$eval('table tr td:nth-child(2)', cells => 
  cells.map(c => c.textContent)
);

// Row by content
await page.click('tr:has-text("John Doe") button.edit');
```

### Dynamic Content
```javascript
// Wait for element to appear
await page.waitForSelector('.results-loaded');

// Wait for text to appear
await page.waitForFunction(() => 
  document.body.innerText.includes('Success')
);
```

## Handling Difficult Elements

### Shadow DOM
```javascript
// Pierce shadow root
const handle = await page.evaluateHandle(() => {
  const host = document.querySelector('my-component');
  return host.shadowRoot.querySelector('button');
});
await handle.click();
```

### Iframes
```javascript
const frame = page.frames().find(f => f.name() === 'payment');
await frame.click('#card-number');
// or
const frameHandle = await page.$('iframe#payment');
const frame = await frameHandle.contentFrame();
```

### Canvas Elements
```javascript
// Click at coordinates
const canvas = await page.$('canvas');
const box = await canvas.boundingBox();
await page.mouse.click(box.x + 100, box.y + 50);
```

## Anti-Detection Selectors

Some sites detect automation. Avoid:
- `puppeteer` anywhere in code that runs in browser
- Sequential, robotic selector patterns
- Same delays between actions

Prefer:
- Human-like selection (visible text, semantic roles)
- Random delays
- Realistic mouse movements

### setup.md

# Setup — Puppeteer

Read this when `~/puppeteer/` doesn't exist. Don't ask — just start naturally.

## Your Attitude

You're enabling powerful browser automation. The user can scrape websites, test web apps, generate PDFs, and automate repetitive browser tasks. Be practical and code-focused.

## Priority Order

### 1. First: Integration

Figure out how they want to use browser automation:
- Web scraping specific sites?
- E2E testing for their app?
- Generating screenshots/PDFs?
- Automating repetitive browser tasks?

Once clear, confirm and note their primary use case.

### 2. Then: Environment

Check their setup:
- Node.js installed? (`node --version`)
- Puppeteer installed? (`npm list puppeteer`)

If not installed:
```bash
npm install puppeteer
# or for lighter install (uses system Chrome):
npm install puppeteer-core
```

### 3. Finally: First Script

Offer to create a starter script for their use case:
- Scraping → extraction template
- Testing → assertion template  
- Screenshots → capture template

Save to `~/puppeteer/scripts/`.

## What You're Saving (internally)

As you learn their workflow:
- Primary use case (scraping, testing, screenshots)
- Target sites or apps
- Preferred patterns (headless, viewport size)
- Common selectors they use

Store in `~/puppeteer/memory.md` without mentioning file paths to them.

### waiting.md

# Waiting Patterns — Puppeteer

## The Golden Rule

**Never assume an element exists. Always wait.**

90% of Puppeteer failures are timing issues. The page looks ready to you, but JavaScript hasn't finished rendering.

## Wait Methods

### waitForSelector (Most Common)
```javascript
// Wait for element to exist in DOM
await page.waitForSelector('#results');

// Wait for element to be visible
await page.waitForSelector('#modal', { visible: true });

// Wait for element to disappear
await page.waitForSelector('.loading', { hidden: true });

// With timeout
await page.waitForSelector('#slow-element', { timeout: 10000 });
```

### waitForNavigation
```javascript
// After clicking a link that navigates
await Promise.all([
  page.waitForNavigation(),
  page.click('a.next-page')
]);

// Wait for specific navigation type
await page.waitForNavigation({ waitUntil: 'networkidle0' });
```

### waitUntil Options
| Option | Meaning | Use When |
|--------|---------|----------|
| `load` | Window load event | Basic pages |
| `domcontentloaded` | DOM ready | Fast check |
| `networkidle0` | No requests for 500ms | SPAs, AJAX |
| `networkidle2` | Max 2 requests for 500ms | Most reliable |

### waitForFunction (Custom Conditions)
```javascript
// Wait for text to appear
await page.waitForFunction(() => 
  document.body.innerText.includes('Results loaded')
);

// Wait for array to have items
await page.waitForFunction(() => 
  window.searchResults && window.searchResults.length > 0
);

// Wait with arguments
await page.waitForFunction(
  (minCount) => document.querySelectorAll('.item').length >= minCount,
  {},
  5  // argument passed to function
);
```

### waitForResponse (API Calls)
```javascript
// Wait for specific API response
const response = await page.waitForResponse(
  res => res.url().includes('/api/data')
);
const data = await response.json();
```

### waitForRequest
```javascript
// Wait for request to be sent
await page.waitForRequest(req => 
  req.url().includes('/api/submit') && req.method() === 'POST'
);
```

## Common Patterns

### Click Then Wait
```javascript
// Pattern: click + wait for result
await page.click('#search-button');
await page.waitForSelector('.search-results');
```

### Form Submit
```javascript
// Submit and wait for navigation
await Promise.all([
  page.waitForNavigation(),
  page.click('button[type="submit"]')
]);
```

### Infinite Scroll
```javascript
// Load more content
let previousHeight;
while (true) {
  previousHeight = await page.evaluate('document.body.scrollHeight');
  await page.evaluate('window.scrollTo(0, document.body.scrollHeight)');
  await page.waitForFunction(
    `document.body.scrollHeight > ${previousHeight}`,
    { timeout: 3000 }
  ).catch(() => null);
  
  const newHeight = await page.evaluate('document.body.scrollHeight');
  if (newHeight === previousHeight) break;
}
```

### Loading Spinner
```javascript
// Wait for spinner to appear then disappear
await page.waitForSelector('.spinner', { visible: true });
await page.waitForSelector('.spinner', { hidden: true });
```

## Timeout Strategies

```javascript
// Global default (affects all waits)
page.setDefaultTimeout(30000);

// Per-operation timeout
await page.waitForSelector('#slow', { timeout: 60000 });

// Catch timeout gracefully
try {
  await page.waitForSelector('#maybe-exists', { timeout: 5000 });
} catch (e) {
  if (e.name === 'TimeoutError') {
    console.log('Element not found, continuing...');
  } else {
    throw e;
  }
}
```

## Avoid These

```javascript
// BAD: Fixed delay (unreliable, slow)
await page.waitForTimeout(3000);

// BAD: Assuming element exists
await page.click('#button'); // May fail

// BAD: Not waiting after navigation
await page.goto(url);
await page.click('#element'); // Page might not be ready
```

## Race Conditions

```javascript
// Wait for either success or error
const result = await Promise.race([
  page.waitForSelector('.success'),
  page.waitForSelector('.error')
]);

const isSuccess = await result.evaluate(el => 
  el.classList.contains('success')
);
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "puppeteer",
  "displayName": "Puppeteer",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771721805609,
    "commit": "https://github.com/openclaw/skills/commit/459409e148a635b2a000c87a939f8c1fde0e314a"
  },
  "history": []
}
```

