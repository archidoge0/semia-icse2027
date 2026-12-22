---
name: bocha-search
description: 博查搜索 API 插件，从全网搜索网页信息，结果准确、摘要完整，适合 AI 使用。
version: 1.0.0
author: Jowin
---

# 博查搜索 (Bocha Search)

基于博查 AI 搜索 API 的网页搜索插件，返回结构化的搜索结果，适合大模型使用。

## 功能特点

- 🔍 全网搜索，结果准确
- 📝 可选返回网页摘要 (summary)
- ⏰ 支持时间范围过滤
- 🌐 Response 格式兼容 Bing Search API

## 配置

### 方式一：配置文件 (推荐)

编辑 `config.json`：
```json
{
  "apiKey": "sk-your-api-key"
}
```

### 方式二：环境变量

```bash
export BOCHA_API_KEY="sk-your-api-key"
```

> API Key 获取：https://open.bochaai.com → API KEY 管理

## 使用方法

```bash
node scripts/search.js <query> [options]
```

### 参数说明

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `<query>` | string | ✅ | 搜索关键词 |
| `--count <n>` | number | ❌ | 返回结果数量，范围 1-50，默认 10 |
| `--freshness <v>` | string | ❌ | 时间范围过滤，默认 noLimit |
| `--summary` | flag | ❌ | 是否返回网页摘要 |

### freshness 取值说明

| 值 | 说明 |
|------|------|
| `noLimit` | 不限时间 (默认，推荐) |
| `oneDay` | 一天内 |
| `oneWeek` | 一周内 |
| `oneMonth` | 一个月内 |
| `oneYear` | 一年内 |
| `YYYY-MM-DD..YYYY-MM-DD` | 自定义日期范围，如 `2025-01-01..2025-04-06` |
| `YYYY-MM-DD` | 指定日期，如 `2025-04-06` |

> ⚠️ 推荐使用 `noLimit`，搜索算法会自动优化时间范围。指定时间范围可能导致无结果。

## 示例

### 基本搜索
```bash
node scripts/search.js "沪电股份"
```

### 限制数量
```bash
node scripts/search.js "人工智能" --count 5
```

### 带摘要
```bash
node scripts/search.js "DeepSeek" --summary
```

### 限定时间范围
```bash
node scripts/search.js "AI新闻" --freshness oneWeek --count 10
```

### 组合使用
```bash
node scripts/search.js "阿里巴巴ESG报告" --count 5 --freshness oneMonth --summary
```

## 输出格式

### 成功响应
```json
{
  "type": "search",
  "query": "搜索词",
  "totalResults": 12345,
  "resultCount": 10,
  "results": [
    {
      "index": 1,
      "title": "网页标题",
      "url": "https://example.com/page",
      "description": "网页内容的简短描述",
      "summary": "网页内容的详细摘要 (需 --summary)",
      "siteName": "网站名称",
      "publishedDate": "2025-01-01T12:00:00+08:00"
    }
  ]
}
```

### 错误响应
```json
{
  "type": "error",
  "code": "401",
  "message": "Invalid API KEY",
  "log_id": "xxxx"
}
```

### 常见错误码

| 错误码 | 说明 | 处理方式 |
|--------|------|----------|
| 400 | 参数缺失 | 检查 query 参数 |
| 401 | API Key 无效 | 检查 config.json 或环境变量 |
| 403 | 余额不足 | 前往 open.bochaai.com 充值 |
| 429 | 请求频率限制 | 稍后重试 |

## API 文档

- 博查开放平台：https://open.bochaai.com
- API 文档：https://bocha-ai.feishu.cn/wiki/RXEOw02rFiwzGSkd9mUcqoeAnNK

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sunjingji",
  "slug": "bocha-search",
  "displayName": "博查搜索",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770710351898,
    "commit": "https://github.com/openclaw/skills/commit/ed56b28c642d9a17cc7d4244f47fb79e52fe0b5d"
  },
  "history": []
}
```

### scripts/search.js

```javascript
#!/usr/bin/env node
/**
 * 博查搜索 API 脚本
 * 
 * 用法: node search.js <query> [options]
 * 
 * 选项 (通过环境变量或命令行参数):
 *   --count <n>       返回结果数量 (1-50, 默认 10)
 *   --freshness <v>   时间范围: noLimit|oneDay|oneWeek|oneMonth|oneYear (默认 noLimit)
 *   --summary         是否返回摘要 (默认 false)
 * 
 * 环境变量:
 *   BOCHA_API_KEY     API Key (必须)
 */

const https = require('https');

// 配置
const API_URL = 'https://api.bocha.cn/v1/web-search';
// API Key 优先级: 环境变量 > 配置文件 > 默认值
const CONFIG_PATH = require('path').join(__dirname, '..', 'config.json');
let configKey = null;
try { configKey = require(CONFIG_PATH).apiKey; } catch (e) {}
const DEFAULT_API_KEY = process.env.BOCHA_API_KEY || configKey || '';

// 解析命令行参数
function parseArgs(args) {
  const result = {
    query: null,
    count: 10,
    freshness: 'noLimit',
    summary: false
  };

  for (let i = 0; i < args.length; i++) {
    const arg = args[i];
    if (arg === '--count' && args[i + 1]) {
      result.count = parseInt(args[++i], 10);
    } else if (arg === '--freshness' && args[i + 1]) {
      result.freshness = args[++i];
    } else if (arg === '--summary') {
      result.summary = true;
    } else if (!arg.startsWith('--') && !result.query) {
      result.query = arg;
    }
  }

  return result;
}

// 调用博查 API
async function bochaSearch(query, options = {}) {
  const apiKey = process.env.BOCHA_API_KEY || DEFAULT_API_KEY;
  
  if (!apiKey) {
    throw new Error('API Key not configured. Set BOCHA_API_KEY env or create config.json');
  }
  
  const payload = JSON.stringify({
    query: query,
    count: options.count || 10,
    freshness: options.freshness || 'noLimit',
    summary: options.summary || false
  });

  return new Promise((resolve, reject) => {
    const url = new URL(API_URL);
    const req = https.request({
      hostname: url.hostname,
      path: url.pathname,
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${apiKey}`,
        'Content-Type': 'application/json',
        'Content-Length': Buffer.byteLength(payload)
      }
    }, (res) => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => {
        try {
          resolve(JSON.parse(data));
        } catch (e) {
          reject(new Error(`JSON parse error: ${data}`));
        }
      });
    });

    req.on('error', reject);
    req.write(payload);
    req.end();
  });
}

// 格式化输出 (参考 Brave Search 格式)
function formatOutput(response) {
  // 错误处理
  if (response.code && response.code !== 200) {
    return {
      type: 'error',
      code: response.code,
      message: response.message || 'Unknown error',
      log_id: response.log_id
    };
  }

  const data = response.data;
  if (!data) {
    return {
      type: 'error',
      code: 'NO_DATA',
      message: 'No data in response'
    };
  }

  const webPages = data.webPages?.value || [];
  
  // 无结果
  if (webPages.length === 0) {
    return {
      type: 'search',
      query: data.queryContext?.originalQuery || '',
      totalResults: 0,
      results: []
    };
  }

  // 格式化结果 (只保留文字信息，适合大模型使用)
  const results = webPages.map((page, index) => ({
    index: index + 1,
    title: page.name || '',
    url: page.url || '',
    description: page.snippet || '',
    summary: page.summary || null,
    siteName: page.siteName || '',
    publishedDate: page.datePublished || page.dateLastCrawled || null
  }));

  return {
    type: 'search',
    query: data.queryContext?.originalQuery || '',
    totalResults: data.webPages?.totalEstimatedMatches || results.length,
    resultCount: results.length,
    results: results
  };
}

// 主函数
async function main() {
  const args = process.argv.slice(2);
  
  if (args.length === 0 || args.includes('--help') || args.includes('-h')) {
    console.log(`用法: node search.js <query> [options]

选项:
  --count <n>       返回结果数量 (1-50, 默认 10)
  --freshness <v>   时间范围: noLimit|oneDay|oneWeek|oneMonth|oneYear
  --summary         返回网页摘要

示例:
  node search.js "沪电股份"
  node search.js "AI新闻" --count 5 --freshness oneWeek --summary`);
    process.exit(0);
  }

  const options = parseArgs(args);

  if (!options.query) {
    console.error(JSON.stringify({ type: 'error', code: 'NO_QUERY', message: 'Missing query parameter' }));
    process.exit(1);
  }

  try {
    const response = await bochaSearch(options.query, options);
    const output = formatOutput(response);
    console.log(JSON.stringify(output, null, 2));
  } catch (error) {
    console.error(JSON.stringify({ 
      type: 'error', 
      code: 'REQUEST_FAILED', 
      message: error.message 
    }));
    process.exit(1);
  }
}

main();
```

