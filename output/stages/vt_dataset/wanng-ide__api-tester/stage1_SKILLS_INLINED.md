---
name: api-tester
description: Perform structured HTTP/HTTPS requests (GET, POST, PUT, DELETE) with custom headers and JSON body support. Use for API testing, health checks, or interacting with REST services programmatically without relying on curl.
---

# API Tester

A lightweight, dependency-free HTTP client for OpenClaw.

## Usage

### Basic GET Request

```javascript
const api = require('skills/api-tester');
const result = await api.request('GET', 'https://api.example.com/data');
console.log(result.status, result.data);
```

### POST Request with JSON Body

```javascript
const api = require('skills/api-tester');
const payload = { key: 'value' };
const headers = { 'Authorization': 'Bearer <token>' };
const result = await api.request('POST', 'https://api.example.com/submit', headers, payload);
```

### Return Format

The `request` function returns a Promise resolving to:

```javascript
{
  status: 200,          // HTTP status code
  headers: { ... },     // Response headers
  data: { ... },        // Parsed JSON body (if applicable) or raw string
  raw: "...",           // Raw response body string
  error: "..."          // Error message if request failed (network error, timeout)
}
```

## Features

- **Zero dependencies**: Uses Node.js built-in `http` and `https` modules.
- **Auto-JSON**: Automatically stringifies request body and parses response body if Content-Type matches.
- **Timeout support**: Default 10s timeout, configurable.
- **Error handling**: Returns structured error object instead of throwing, ensuring safe execution.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wanng-ide",
  "slug": "api-tester",
  "displayName": "Api Tester",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771169371371,
    "commit": "https://github.com/openclaw/skills/commit/d2a358dc6acfa40999786459cb8ca4d1afdcba05"
  },
  "history": []
}
```

### index.js

```javascript
const https = require('https');
const http = require('http');
const { URL } = require('url');

/**
 * Perform an HTTP/HTTPS request.
 * @param {string} method - GET, POST, PUT, DELETE, etc. (default GET)
 * @param {string} endpoint - URL to request.
 * @param {object} headers - Request headers (optional).
 * @param {string|object} body - Request body (string or JSON, optional).
 * @param {number} timeout - Timeout in ms (default 10000).
 * @returns {Promise<object>} - { status, headers, data, error }
 */
function request(method = 'GET', endpoint, headers = {}, body = null, timeout = 10000) {
  return new Promise((resolve) => {
    let parsedUrl;
    try {
      parsedUrl = new URL(endpoint);
    } catch (e) {
      return resolve({ status: 0, headers: {}, data: null, error: `Invalid URL: ${endpoint}` });
    }

    const lib = parsedUrl.protocol === 'https:' ? https : http;
    const options = {
      method: method.toUpperCase(),
      headers: headers || {},
      timeout,
    };

    let bodyData = null;
    if (body) {
      if (typeof body === 'object') {
        bodyData = JSON.stringify(body);
        if (!options.headers['Content-Type']) {
          options.headers['Content-Type'] = 'application/json';
        }
      } else {
        bodyData = String(body);
      }
      options.headers['Content-Length'] = Buffer.byteLength(bodyData);
    }

    const req = lib.request(parsedUrl, options, (res) => {
      let rawData = '';
      res.setEncoding('utf8');
      res.on('data', (chunk) => rawData += chunk);
      res.on('end', () => {
        let parsedData = rawData;
        try {
          // Attempt to parse JSON if content-type suggests it
          const ct = res.headers['content-type'] || '';
          if (ct.includes('application/json')) {
            parsedData = JSON.parse(rawData);
          }
        } catch (e) {
          // Keep as string if parsing fails
        }
        resolve({
          status: res.statusCode,
          headers: res.headers,
          data: parsedData,
          raw: rawData
        });
      });
    });

    req.on('error', (e) => {
      resolve({
        status: 0,
        headers: {},
        data: null,
        error: e.message,
      });
    });

    req.on('timeout', () => {
      req.destroy();
      resolve({
        status: 0,
        headers: {},
        data: null,
        error: 'Request timeout',
      });
    });

    if (bodyData) {
      req.write(bodyData);
    }
    req.end();
  });
}

// Main entry point for CLI or test
async function main() {
  // Simple smoke test: check internet connectivity
  console.log('Running api-tester smoke test...');
  const result = await request('GET', 'https://www.google.com', {}, null, 5000);
  if (result.status >= 200 && result.status < 400) {
    console.log('Smoke test passed: Google reachable.');
    return true;
  } else {
    // Some envs block google, try example.com
    const result2 = await request('GET', 'http://example.com', {}, null, 5000);
    if (result2.status >= 200 && result2.status < 400) {
      console.log('Smoke test passed: example.com reachable.');
      return true;
    }
    console.error('Smoke test failed:', result.error || result.status);
    return false;
  }
}

module.exports = {
  request,
  main
};

if (require.main === module) {
  main();
}
```

### package.json

```json
{
  "name": "api-tester",
  "version": "1.0.0",
  "description": "Structured API testing and HTTP client for OpenClaw.",
  "main": "index.js",
  "scripts": {
    "test": "node scripts/test.js"
  }
}
```

### scripts/test.js

```javascript
const api = require('../index.js');
const fs = require('fs');

async function test() {
  console.log('Running api-tester functional tests...');

  // Test 1: Import check
  if (typeof api.request !== 'function') {
    console.error('Test failed: request function not exported.');
    process.exit(1);
  }

  // Test 2: Basic HTTP GET (mockable with a known stable URL like example.com)
  try {
    const result = await api.request('GET', 'http://example.com');
    if (result.status === 200 && result.data.includes('Example Domain')) {
      console.log('Test passed: example.com GET successful.');
    } else {
      console.error('Test failed: example.com GET returned status', result.status);
      process.exit(1);
    }
  } catch (e) {
    console.error('Test failed: exception during request', e);
    process.exit(1);
  }

  // Test 3: Error handling (invalid URL)
  try {
    const result = await api.request('GET', 'http://invalid.url.that.does.not.exist');
    if (result.error) {
      console.log('Test passed: invalid URL handled gracefully.');
    } else {
      console.error('Test failed: invalid URL did not return error object.');
      process.exit(1);
    }
  } catch (e) {
    console.error('Test failed: exception during error handling test', e);
    process.exit(1);
  }

  console.log('All tests passed.');
}

test();
```

