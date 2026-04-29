# Stealth Browser

Use `/stealth-browser` to access websites with advanced bot protection.

## Commands

- `/stealth-browser open <url>` - Fetch page HTML
- `/stealth-browser screenshot <url>` - Take full-page screenshot  
- `/stealth-browser pdf <url>` - Save page as PDF
- `/stealth-browser parallel <url1> <url2> [url3...]` - Fetch multiple URLs in parallel

## Examples

```
/stealth-browser open https://www.bazaraki.com/adv/6203561_2-bedroom-detached-house-for-sale/
/stealth-browser screenshot https://example.com
/stealth-browser pdf https://example.com
/stealth-browser parallel https://site1.com https://site2.com https://site3.com
```

## Parallel Browsing

The `parallel` command fetches multiple URLs simultaneously using isolated browser contexts:
- Each URL gets its own isolated context (cookies, storage, etc.)
- Much faster than sequential fetching
- Results returned as formatted JSON

## How It Works

Uses Playwright Extra with Stealth Plugin to mask automation signatures:
- Removes `navigator.webdriver` flag
- Spoofs Chrome plugins and permissions
- Fakes WebGL/Canvas fingerprints
- Mimics real user behavior

Bypasses Cloudflare, reCAPTCHA, and most bot detection.

## [Additional Markdown]

### README.md

# Stealth Browser Skill

A headless browser with advanced anti-detection capabilities for bypassing bot protection.

## Usage

```
/stealth-browser open <url>           - Open a URL and return content
/stealth-browser screenshot <url>     - Take a screenshot
/stealth-browser pdf <url>            - Save as PDF
/stealth-browser parallel <urls...>   - Fetch multiple URLs in parallel
```

## Examples

```
/stealth-browser open https://www.bazaraki.com/adv/6203561_2-bedroom-detached-house-for-sale/
/stealth-browser parallel https://site1.com https://site2.com
```

## Technical Details

Uses Playwright Extra with Stealth Plugin to bypass:
- Cloudflare bot detection
- reCAPTCHA challenges  
- Fingerprint-based blocking

## Requirements

- playwright-extra
- puppeteer-extra-plugin-stealth
- playwright-core
- chromium (system-installed)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xthezealot",
  "slug": "xthezealot-stealth-browser",
  "displayName": "Stealth Browser",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771542048697,
    "commit": "https://github.com/openclaw/skills/commit/f734b5e46c7e2f4491b341f7e149a4fe7ed07ea7"
  },
  "history": []
}
```

### index.js

```javascript
const { execSync } = require('child_process');
const path = require('path');

const skillDir = __dirname;
const scriptPath = path.join(skillDir, 'stealth-browser.js');

function runBrowser(args) {
  try {
    const result = execSync(`node "${scriptPath}" ${args}`, {
      encoding: 'utf-8',
      timeout: 300000, // 5 minutes for parallel operations
      maxBuffer: 100 * 1024 * 1024 // 100MB buffer for multiple pages
    });
    return result;
  } catch (error) {
    throw new Error(`Stealth browser failed: ${error.message}`);
  }
}

module.exports = {
  name: 'stealth-browser',
  description: 'Headless browser with anti-detection capabilities',
  
  commands: {
    'stealth-browser': {
      description: 'Open URL(s) with stealth browser',
      args: ['<action>', '<url>', '[url2]', '[url3]', '...'],
      examples: [
        '/stealth-browser open https://example.com',
        '/stealth-browser screenshot https://example.com',
        '/stealth-browser pdf https://example.com',
        '/stealth-browser parallel https://site1.com https://site2.com https://site3.com'
      ],
      handler: async (args) => {
        if (!args || args.length < 2) {
          return 'Usage: /stealth-browser <open|screenshot|pdf|parallel> <url> [url2] [url3] ...';
        }
        
        const [action, ...urls] = args;
        
        if (!['open', 'screenshot', 'pdf', 'parallel'].includes(action)) {
          return 'Invalid action. Use: open, screenshot, pdf, or parallel';
        }
        
        if (urls.length === 0) {
          return 'Error: No URL(s) provided';
        }
        
        try {
          const urlList = urls.join(' ');
          const result = runBrowser(`${action} ${urlList}`);
          
          if (action === 'parallel') {
            // Return formatted JSON results
            try {
              const data = JSON.parse(result);
              let output = `=== Parallel Fetch Results (${data.length} URLs) ===\n\n`;
              
              data.forEach(item => {
                output += `[${item.index}/${data.length}] ${item.url}\n`;
                output += `Status: ${item.status.toUpperCase()}\n`;
                
                if (item.status === 'success') {
                  output += `Title: ${item.title}\n`;
                  output += `Content preview:\n${item.content.substring(0, 500)}...\n`;
                } else {
                  output += `Error: ${item.error}\n`;
                }
                
                output += '\n---\n\n';
              });
              
              return output;
            } catch (e) {
              return result;
            }
          }
          
          if (action === 'open') {
            return result.substring(0, 10000) + (result.length > 10000 ? '\n... [truncated]' : '');
          }
          
          return result;
        } catch (error) {
          return `Error: ${error.message}`;
        }
      }
    }
  },
  
  async onLoad() {
    const fs = require('fs');
    const nodeModulesPath = path.join(skillDir, 'node_modules');
    
    if (!fs.existsSync(nodeModulesPath)) {
      console.log('Installing stealth-browser dependencies...');
      try {
        execSync('npm install', {
          cwd: skillDir,
          stdio: 'inherit'
        });
        console.log('Dependencies installed successfully');
      } catch (error) {
        console.error('Failed to install dependencies:', error.message);
      }
    }
  }
};
```

### package.json

```json
{
  "name": "stealth-browser",
  "version": "1.0.0",
  "description": "Headless browser with anti-detection for bypassing bot protection",
  "main": "index.js",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "keywords": [
    "browser",
    "stealth",
    "playwright",
    "cloudflare"
  ],
  "author": "Ezer",
  "license": "MIT",
  "dependencies": {
    "playwright-extra": "^4.3.6",
    "puppeteer-extra-plugin-stealth": "^2.11.2",
    "playwright-core": "^1.40.0"
  }
}
```

### stealth-browser.js

```javascript
#!/usr/bin/env node

const { chromium } = require('playwright-extra');
const StealthPlugin = require('puppeteer-extra-plugin-stealth');

chromium.use(StealthPlugin());

const args = process.argv.slice(2);
const command = args[0];

if (!command) {
  console.error('Usage: stealth-browser <open|screenshot|pdf|parallel> <url> [url2] [url3] ...');
  process.exit(1);
}

// Handle parallel command with multiple URLs
const urls = command === 'parallel' ? args.slice(1) : [args[1]];

if (urls.length === 0 || !urls[0]) {
  console.error('Error: No URL(s) provided');
  process.exit(1);
}

(async () => {
  const browser = await chromium.launch({
    headless: true,
    executablePath: '/usr/bin/chromium',
    args: [
      '--no-sandbox',
      '--disable-setuid-sandbox',
      '--disable-dev-shm-usage',
      '--disable-accelerated-2d-canvas',
      '--disable-gpu',
      '--window-size=1920,1080',
      '--disable-blink-features=AutomationControlled',
    ]
  });

  try {
    if (command === 'parallel') {
      // Fetch multiple URLs in parallel using browser contexts
      console.log(`Fetching ${urls.length} URLs in parallel...`);
      
      const results = await Promise.all(
        urls.map(async (url, index) => {
          const context = await browser.newContext({
            viewport: { width: 1920, height: 1080 },
            userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
          });
          
          try {
            const page = await context.newPage();
            
            await page.goto(url, {
              waitUntil: 'networkidle',
              timeout: 60000
            });
            
            await page.waitForTimeout(5000);
            
            const content = await page.content();
            const title = await page.title();
            
            await context.close();
            
            return {
              index: index + 1,
              url: url,
              title: title,
              content: content.substring(0, 5000) + (content.length > 5000 ? '\n... [truncated]' : ''),
              status: 'success'
            };
          } catch (error) {
            await context.close();
            return {
              index: index + 1,
              url: url,
              error: error.message,
              status: 'failed'
            };
          }
        })
      );
      
      console.log(JSON.stringify(results, null, 2));
      
    } else {
      // Single URL commands (open, screenshot, pdf)
      const url = urls[0];
      
      const context = await browser.newContext({
        viewport: { width: 1920, height: 1080 },
        userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
      });
      
      const page = await context.newPage();
      
      await page.goto(url, {
        waitUntil: 'networkidle',
        timeout: 60000
      });
      
      await page.waitForTimeout(5000);
      
      switch (command) {
        case 'open':
          const content = await page.content();
          console.log(content);
          break;
          
        case 'screenshot':
          const screenshotPath = `/tmp/stealth-screenshot-${Date.now()}.png`;
          await page.screenshot({ 
            path: screenshotPath,
            fullPage: true 
          });
          console.log(`Screenshot saved: ${screenshotPath}`);
          break;
          
        case 'pdf':
          const pdfPath = `/tmp/stealth-page-${Date.now()}.pdf`;
          await page.pdf({ 
            path: pdfPath,
            format: 'A4',
            printBackground: true
          });
          console.log(`PDF saved: ${pdfPath}`);
          break;
          
        default:
          console.error(`Unknown command: ${command}`);
          process.exit(1);
      }
      
      await context.close();
    }
  } catch (error) {
    console.error('Error:', error.message);
    process.exit(1);
  } finally {
    await browser.close();
  }
})();
```

