---
name: markdown-fetch
description: Optimizes web fetching by using Cloudflare's Markdown for Agents, reducing token consumption by ~80%
version: 1.0.0
author: howtimeschange
---

# Markdown Fetch - 网页抓取优化

## 背景

Cloudflare 推出 **Markdown for Agents** 功能：
- AI 请求时返回 Markdown 格式
- Token 消耗比 HTML 减少约 80%

## 使用方法

在需要网页抓取时，使用优化后的 fetch 函数：

```javascript
const { optimizedFetch } = require('./markdown-fetch');

const result = await optimizedFetch('https://example.com');
// result.markdown - Markdown 内容（如果有）
// result.html - HTML 内容（备用）
// result.tokensSaved - 节省的 tokens（如果有）
```

## 核心逻辑

```javascript
async function optimizedFetch(url, options = {}) {
  const headers = {
    'Accept': 'text/markdown, text/html',
    ...options.headers
  };

  const response = await fetch(url, { ...options, headers });
  
  const contentType = response.headers.get('content-type');
  const xMarkdownTokens = response.headers.get('x-markdown-tokens');
  
  let result = {
    url,
    contentType,
    tokensSaved: xMarkdownTokens ? parseInt(xMarkdownTokens) : null
  };
  
  if (contentType.includes('text/markdown')) {
    result.markdown = await response.text();
    result.format = 'markdown';
  } else {
    result.html = await response.text();
    result.format = 'html';
  }
  
  return result;
}
```

## 响应处理

| Content-Type | 处理方式 |
|--------------|----------|
| text/markdown | 直接使用，跳过 HTML 解析 |
| text/html | 走原有解析逻辑 |

## 可选：x-markdown-tokens 日志

如果响应中有 `x-markdown-tokens` header，记录到日志：

```javascript
if (result.tokensSaved) {
  console.log(`[Markdown Fetch] Token 节省: ${result.tokensSaved}`);
}
```

## 改动范围

1. 找到所有 HTTP 请求（fetch/axios/request）
2. 统一添加 header
3. 响应处理加判断

## 测试验证

找一个 Cloudflare 托管的网站测试：
```bash
curl -H "Accept: text/markdown, text/html" https://cloudflare-example.com
```

确认收到 `content-type: text/markdown` 响应。

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "howtimeschange",
  "slug": "markdown-fetch",
  "displayName": "Markdown Fetch",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770978064929,
    "commit": "https://github.com/openclaw/skills/commit/abf8a5e307ce13e3fb75c12ed7dfec4ec8c58232"
  },
  "history": []
}
```

### index.js

```javascript
/**
 * Markdown Fetch - Cloudflare Markdown for Agents 优化
 * 
 * 使用方法：
 * const { optimizedFetch } = require('./index');
 * const result = await optimizedFetch('https://example.com');
 */

const DEFAULT_HEADERS = {
  'Accept': 'text/markdown, text/html'
};

/**
 * 优化的网页抓取函数
 * @param {string} url - 目标 URL
 * @param {object} options - fetch 选项
 * @returns {Promise<object>} - 包含 markdown/html 和元数据
 */
async function optimizedFetch(url, options = {}) {
  const headers = {
    ...DEFAULT_HEADERS,
    ...options.headers
  };

  const fetchOptions = {
    ...options,
    headers
  };

  try {
    const response = await fetch(url, fetchOptions);
    
    const contentType = response.headers.get('content-type') || '';
    const xMarkdownTokens = response.headers.get('x-markdown-tokens');
    
    const result = {
      url,
      ok: response.ok,
      status: response.status,
      contentType,
      format: null,
      content: null,
      tokensSaved: xMarkdownTokens ? parseInt(xMarkdownTokens) : null,
      raw: {
        headers: Object.fromEntries(response.headers.entries())
      }
    };
    
    if (contentType.includes('text/markdown')) {
      result.format = 'markdown';
      result.content = await response.text();
      result.markdown = result.content;
    } else {
      result.format = 'html';
      result.content = await response.text();
      result.html = result.content;
    }
    
    // 可选：日志记录 token 节省
    if (result.tokensSaved) {
      console.log(`[Markdown Fetch] Token 节省: ${result.tokensSaved} | URL: ${url}`);
    }
    
    return result;
    
  } catch (error) {
    return {
      url,
      ok: false,
      error: error.message,
      format: 'error'
    };
  }
}

/**
 * 从 HTML 提取内容（备用方案）
 * @param {string} html - HTML 内容
 * @returns {string} - 提取的文本
 */
function extractTextFromHTML(html) {
  // 简单的 HTML 标签去除
  return html
    .replace(/<script[^>]*>[\s\S]*?<\/script>/gi, '')
    .replace(/<style[^>]*>[\s\S]*?<\/style>/gi, '')
    .replace(/<[^>]+>/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
}

/**
 * 批量抓取多个 URL
 * @param {string[]} urls - URL 数组
 * @param {object} options - fetch 选项
 * @returns {Promise<object[]>} - 结果数组
 */
async function batchFetch(urls, options = {}) {
  const results = await Promise.all(
    urls.map(url => optimizedFetch(url, options))
  );
  return results;
}

module.exports = {
  optimizedFetch,
  extractTextFromHTML,
  batchFetch,
  DEFAULT_HEADERS
};
```

### test.js

```javascript
/**
 * 测试 Markdown Fetch 功能
 * 
 * 运行: node test-markdown-fetch.js
 */

const { optimizedFetch, DEFAULT_HEADERS } = require('./index');

const TEST_URLS = [
  'https://example.com',  // 普通网站
  'https://cloudflare.com', // Cloudflare 托管
];

async function runTests() {
  console.log('🧪 Markdown Fetch 测试\n');
  console.log('默认 Headers:', DEFAULT_HEADERS);
  console.log('---\n');

  for (const url of TEST_URLS) {
    console.log(`📡 Fetching: ${url}`);
    
    try {
      const result = await optimizedFetch(url);
      
      console.log(`   Status: ${result.status}`);
      console.log(`   Format: ${result.format}`);
      console.log(`   Content-Type: ${result.contentType}`);
      
      if (result.tokensSaved) {
        console.log(`   💰 Token 节省: ${result.tokensSaved}`);
      }
      
      const preview = result.content ? result.content.substring(0, 100) : 'N/A';
      console.log(`   Preview: ${preview}...`);
      console.log('');
      
    } catch (error) {
      console.log(`   ❌ Error: ${error.message}`);
      console.log('');
    }
  }
}

// 如果直接运行
if (require.main === module) {
  runTests();
}

module.exports = { runTests };
```

