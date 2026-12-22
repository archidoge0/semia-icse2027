---
name: webfetch-md
version: 1.1.0
description: 抓取网页并转换为 Markdown，保留图片链接
author: ShiJianwen
metadata:
  openclaw:
    requires:
      bins: ["node"]
    tools:
      - name: webfetch-md
        description: 抓取任意网页并转换为 Markdown 格式，自动保留图片链接
        command: "node cli.js --url {{url}}"
        parameters:
          url:
            type: string
            description: 要抓取的网页 URL
            required: true
---

# WebFetch MD - 网页转 Markdown

抓取任意网页，转换为干净的 Markdown 格式，保留图片链接。

## 使用方法

### 作为 OpenClaw 工具调用

```yaml
webfetch-md url="https://example.com"
```

### CLI 使用

```bash
# 基本使用（输出 JSON 格式）
npx webfetch-md https://example.com

# 或使用 --url 参数
npx webfetch-md --url https://example.com

# 提取 Markdown 内容（配合 jq）
npx webfetch-md https://example.com | jq -r '.markdown'

# 保存到文件
npx webfetch-md https://example.com | jq -r '.markdown' > article.md
```

### 输出格式

CLI 和工具都输出统一的 JSON 格式：

```json
{
  "success": true,
  "title": "文章标题",
  "markdown": "# 文章标题\n\n正文内容...",
  "images": ["https://example.com/img1.png"],
  "imageCount": 1,
  "contentLength": 1523
}
```

### 作为模块使用

```javascript
const { fetchAsMarkdown } = require('./index');
const result = await fetchAsMarkdown('https://example.com');
console.log(result.markdown);
```

## 功能特点

- ✅ 抓取任意网页 HTML
- ✅ 智能提取正文内容（过滤导航、广告等）
- ✅ 保留图片链接（转换为 `![alt](url)` 格式）
- ✅ 自动转换相对路径为绝对路径
- ✅ 输出干净的 Markdown

## 依赖

- turndown: HTML to Markdown 转换
- cheerio: HTML 解析和提取

## 技术实现

### 核心流程
1. **网页抓取**：使用 fetch API 获取 HTML，模拟浏览器 User-Agent
2. **HTML解析**：使用 cheerio 加载和解析 HTML 内容
3. **内容提取**：智能识别正文区域，过滤无关元素
4. **URL处理**：将相对路径转换为绝对路径
5. **Markdown转换**：使用 turndown 转换为标准 Markdown 格式

### 智能内容提取算法
按优先级选择正文容器：
1. `article` 标签
2. `main` 标签  
3. `[role="main"]` 属性
4. `.post-content` / `.entry-content` 类
5. `.content` / `.post` 类
6. `#content` / `#main` ID
7. 回退到 `body` 标签

### 自动过滤的元素
- 脚本和样式标签
- 导航、页眉、页脚
- 侧边栏和广告区域
- 评论区

## 错误处理

工具返回统一的 JSON 格式，包含 `success` 字段标识操作状态：

```json
{
  "success": false,
  "error": "错误信息"
}
```

## 开发说明

### 项目结构
```
webfetch-md/
├── index.js          # 核心功能模块
├── cli.js           # CLI 和 OpenClaw 工具入口
├── package.json     # 依赖配置
├── test.js          # 测试脚本
└── SKILL.md         # 技能文档
```

### 测试
```bash
# 运行测试
npm test

# 或直接测试
node test.js https://example.com
```

## 版本历史

- **v1.1.0** (当前): 统一 CLI 和 OpenClaw 工具入口，优化错误处理
- **v1.0.1**: 基础功能实现，支持网页抓取和 Markdown 转换
- **v1.0.0**: 初始版本发布

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "shijianwen",
  "slug": "webfetch-md",
  "displayName": "Webfetch Md",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771095287390,
    "commit": "https://github.com/openclaw/skills/commit/a5ace10298c2489d5fbb3727ddb02adb53076f23"
  },
  "history": [
    {
      "version": "1.0.5",
      "publishedAt": 1771095279272,
      "commit": "https://github.com/openclaw/skills/commit/bbd1519b04bf5f7a9250655b3a1318bf47ba2d6b"
    },
    {
      "version": "1.0.3",
      "publishedAt": 1771092794782,
      "commit": "https://github.com/openclaw/skills/commit/22bb48f308d7fcda92670ff9da71eacfb18fc06e"
    }
  ]
}
```

### cli.js

```javascript
#!/usr/bin/env node
/**
 * WebFetch MD CLI - 命令行工具
 * 输出 JSON 格式供下游处理
 */

const { fetchAsMarkdown } = require('./index');

async function main() {
  const args = process.argv.slice(2);
  const urlIndex = args.indexOf('--url');
  
  // 支持 --url 参数或直接传 URL
  let url;
  if (urlIndex !== -1 && args[urlIndex + 1]) {
    url = args[urlIndex + 1];
  } else if (args[0] && !args[0].startsWith('-')) {
    url = args[0];
  }
  
  if (!url) {
    console.log(JSON.stringify({ 
      error: '缺少 URL 参数',
      usage: 'npx webfetch-md <url> 或 npx webfetch-md --url <url>'
    }));
    process.exit(1);
  }
  
  try {
    const result = await fetchAsMarkdown(url);
    
    if (result.success) {
      // 输出 JSON 格式供下游处理
      console.log(JSON.stringify({
        success: true,
        title: result.title,
        markdown: result.markdown,
        images: result.images,
        imageCount: result.imageCount,
        contentLength: result.contentLength
      }));
    } else {
      console.log(JSON.stringify({
        success: false,
        error: result.error
      }));
      process.exit(1);
    }
  } catch (error) {
    console.log(JSON.stringify({
      success: false,
      error: error.message
    }));
    process.exit(1);
  }
}

main();
```

### index.js

```javascript
/**
 * WebFetch MD - 抓取网页并转换为 Markdown
 * 保留图片链接，智能提取正文
 */

const TurndownService = require('turndown');
const cheerio = require('cheerio');

// 默认请求头（模拟浏览器）
const DEFAULT_HEADERS = {
  'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
  'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
  'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
};

/**
 * 智能提取正文内容
 * 优先级：article > main > [role="main"] > .content > .post > body
 */
function extractContent($) {
  // 移除不需要的元素
  const removeSelectors = [
    'script', 'style', 'nav', 'header', 'footer',
    '.sidebar', '.ads', '.advertisement', '.comments',
    '#sidebar', '#ads', '#comments', '#footer',
    '[class*="ad-"]', '[class*="advertisement"]'
  ];
  removeSelectors.forEach(sel => $(sel).remove());

  // 尝试找到主要内容区域
  const contentSelectors = [
    'article',
    'main',
    '[role="main"]',
    '.post-content',
    '.entry-content',
    '.article-content',
    '.content',
    '.post',
    '#content',
    '#main'
  ];

  for (const selector of contentSelectors) {
    const el = $(selector).first();
    if (el.length && el.text().trim().length > 200) {
      return el;
    }
  }

  //  fallback：返回 body
  return $('body');
}

/**
 * 将相对 URL 转为绝对 URL
 */
function toAbsoluteUrl(url, baseUrl) {
  if (!url) return url;
  if (url.startsWith('http://') || url.startsWith('https://') || url.startsWith('data:')) {
    return url;
  }
  if (url.startsWith('//')) {
    return 'https:' + url;
  }
  
  const base = new URL(baseUrl);
  if (url.startsWith('/')) {
    return `${base.protocol}//${base.host}${url}`;
  }
  return `${base.protocol}//${base.host}/${url}`;
}

/**
 * 抓取网页并转换为 Markdown
 * @param {string} url - 目标 URL
 * @param {object} options - 选项
 * @returns {Promise<object>} - 结果对象
 */
async function fetchAsMarkdown(url, options = {}) {
  try {
    // 1. 抓取网页
    const response = await fetch(url, {
      headers: { ...DEFAULT_HEADERS, ...options.headers },
      ...options.fetchOptions
    });

    if (!response.ok) {
      throw new Error(`HTTP ${response.status}: ${response.statusText}`);
    }

    const html = await response.text();
    const $ = cheerio.load(html);

    // 2. 提取标题
    const title = $('title').text().trim() || 
                  $('h1').first().text().trim() || 
                  $('h2').first().text().trim() ||
                  '无标题';

    // 3. 提取主要内容
    const $content = extractContent($);

    // 4. 处理图片（相对路径转绝对路径）
    const images = [];
    $content.find('img').each((i, el) => {
      const $img = $(el);
      const src = $img.attr('src');
      const alt = $img.attr('alt') || '';
      
      if (src) {
        const absoluteSrc = toAbsoluteUrl(src, url);
        $img.attr('src', absoluteSrc);
        images.push({ src: absoluteSrc, alt });
      }
    });

    // 5. 处理链接（相对转绝对）
    $content.find('a').each((i, el) => {
      const $a = $(el);
      const href = $a.attr('href');
      if (href && !href.startsWith('#')) {
        $a.attr('href', toAbsoluteUrl(href, url));
      }
    });

    // 6. 转换为 Markdown
    const turndownService = new TurndownService({
      headingStyle: 'atx',
      bulletListMarker: '-',
      codeBlockStyle: 'fenced',
      emDelimiter: '*',
      strongDelimiter: '**'
    });

    // 保留图片
    turndownService.addRule('image', {
      filter: 'img',
      replacement: (content, node) => {
        const alt = node.getAttribute('alt') || '';
        const src = node.getAttribute('src') || '';
        return src ? `![${alt}](${src})` : '';
      }
    });

    const markdown = turndownService.turndown($content.html());

    return {
      success: true,
      url,
      title,
      markdown,
      images,
      imageCount: images.length,
      contentLength: markdown.length
    };

  } catch (error) {
    return {
      success: false,
      url,
      error: error.message
    };
  }
}

/**
 * 批量抓取
 */
async function batchFetch(urls, options = {}) {
  const results = await Promise.all(
    urls.map(url => fetchAsMarkdown(url, options))
  );
  return results;
}

module.exports = {
  fetchAsMarkdown,
  batchFetch,
  extractContent,
  toAbsoluteUrl
};
```

### package.json

```json
{
  "name": "webfetch-md",
  "version": "1.1.0",
  "description": "抓取网页并转换为 Markdown，保留图片链接",
  "main": "index.js",
  "bin": {
    "webfetch-md": "./cli.js"
  },
  "scripts": {
    "test": "node test.js"
  },
  "dependencies": {
    "turndown": "^7.1.2",
    "cheerio": "^1.0.0-rc.12"
  }
}
```

### test.js

```javascript
/**
 * WebFetch MD 测试脚本
 */

const { fetchAsMarkdown } = require('./index');

async function test() {
  // 测试 URL
  const testUrl = process.argv[2] || 'https://www.ruanyifeng.com/blog/2026/02/weekly-issue-384.html';
  
  console.log('🧪 测试 WebFetch MD');
  console.log('目标 URL:', testUrl);
  console.log('');
  
  const result = await fetchAsMarkdown(testUrl);
  
  if (result.success) {
    console.log('✅ 抓取成功！');
    console.log('📄 标题:', result.title);
    console.log('🖼️ 图片数:', result.imageCount);
    console.log('📝 内容长度:', result.contentLength, '字符');
    console.log('');
    console.log('--- Markdown 内容（前 3000 字符）---');
    console.log(result.markdown.substring(0, 3000));
    console.log('...');
    console.log('');
    console.log('--- 图片列表（前 5 张）---');
    result.images.slice(0, 5).forEach((img, i) => {
      console.log(`${i + 1}. ${img.src}`);
    });
  } else {
    console.error('❌ 抓取失败:', result.error);
  }
}

test();
```

### webfetch-md-tool.js

```javascript
#!/usr/bin/env node
/**
 * WebFetch MD - OpenClaw 工具入口
 * 用于被 OpenClaw 直接调用
 * 
 * 用法: node webfetch-md-tool.js --url <URL>
 */

const { fetchAsMarkdown } = require('./index.js');

async function main() {
  const args = process.argv.slice(2);
  const urlIndex = args.indexOf('--url');
  
  if (urlIndex === -1 || !args[urlIndex + 1]) {
    console.error(JSON.stringify({ error: 'Missing --url parameter' }));
    process.exit(1);
  }
  
  const url = args[urlIndex + 1];
  
  try {
    const result = await fetchAsMarkdown(url);
    
    if (result.success) {
      // 输出 JSON 格式供 OpenClaw 解析
      console.log(JSON.stringify({
        success: true,
        title: result.title,
        markdown: result.markdown,
        images: result.images,
        imageCount: result.imageCount,
        contentLength: result.contentLength
      }));
    } else {
      console.log(JSON.stringify({
        success: false,
        error: result.error
      }));
    }
  } catch (error) {
    console.log(JSON.stringify({
      success: false,
      error: error.message
    }));
  }
}

main();
```

