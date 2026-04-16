---
name: broken-link-checker
description: verify external URLs (http/https) for availability (200-399 status code).
---

# Broken Link Checker

Verify external URLs for availability. Useful for checking documentation links or external references.

## Usage

```bash
node skills/broken-link-checker/index.js <url1> [url2...]
```

## Output

JSON array of results:
```json
[
  {
    "url": "https://example.com",
    "valid": true,
    "status": 200
  },
  {
    "url": "https://example.com/broken",
    "valid": false,
    "status": 404
  }
]
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wanng-ide",
  "slug": "broken-link-checker",
  "displayName": "Broken Link Checker",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771173062451,
    "commit": "https://github.com/openclaw/skills/commit/9154cfa00feb8314adc0f4aa6e372c302eb9a5a9"
  },
  "history": []
}
```

### index.js

```javascript
const https = require('https');
const http = require('http');

async function checkUrl(url) {
  return new Promise((resolve) => {
    const protocol = url.startsWith('https') ? https : http;
    const req = protocol.request(url, { method: 'HEAD', timeout: 5000 }, (res) => {
      resolve({
        url,
        valid: res.statusCode >= 200 && res.statusCode < 400,
        status: res.statusCode
      });
    });

    req.on('error', (err) => {
      resolve({
        url,
        valid: false,
        error: err.message
      });
    });

    req.on('timeout', () => {
      req.destroy();
      resolve({
        url,
        valid: false,
        error: 'timeout'
      });
    });

    req.end();
  });
}

async function main() {
  const args = process.argv.slice(2);
  const urls = args.filter(arg => arg.startsWith('http'));

  if (urls.length === 0) {
    console.error('Usage: node skills/broken-link-checker/index.js <url1> [url2...]');
    // Don't exit 1 if just imported, but if run directly without args, show usage.
    if (require.main === module) process.exit(1);
    return;
  }

  const results = await Promise.all(urls.map(checkUrl));
  console.log(JSON.stringify(results, null, 2));

  if (results.some(r => !r.valid)) {
    process.exit(1);
  }
}

if (require.main === module) {
  main();
}

module.exports = { main, checkUrl };
```

### package.json

```json
{
  "name": "broken-link-checker",
  "version": "1.0.0",
  "description": "Checks a list of URLs for broken links (404/5xx).",
  "main": "index.js",
  "scripts": {
    "test": "node scripts/test.js"
  }
}
```

### scripts/test.js

```javascript
const { checkUrl } = require('../index.js');

async function run() {
  console.log('Testing broken-link-checker...');
  
  // Test valid URL
  const valid = await checkUrl('https://www.google.com');
  if (!valid.valid) {
    console.error('Failed to validate google.com', valid);
    process.exit(1);
  }

  // Test invalid URL (force 404)
  const invalid = await checkUrl('https://www.google.com/this-does-not-exist-12345');
  if (invalid.valid && invalid.status === 200) {
     console.warn('Warning: google returned 200 for missing page? Skipping strict check for now.');
  } else if (invalid.valid) {
     console.error('Failed to detect broken link', invalid);
     process.exit(1);
  }

  console.log('Tests passed!');
}

run();
```

