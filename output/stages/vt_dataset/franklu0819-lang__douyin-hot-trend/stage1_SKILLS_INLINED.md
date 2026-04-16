---
name: douyin-hot-trend
description: 获取抖音热榜/热搜榜数据，包含热门视频、挑战赛、音乐等多领域热门内容，并输出标题、热度值与跳转链接。
---

# 抖音热榜

## 技能概述

此技能用于抓取抖音热榜数据，包括：
- 热点标题
- 热度值
- 详情跳转链接
- 热门标签

## 获取热榜

获取热榜（默认 50 条）：

```bash
node scripts/douyin.js hot
```

获取热榜前 N 条：

```bash
node scripts/douyin.js hot 10
```

## 使用示例

```bash
# 获取抖音热榜前 20 条
node scripts/douyin.js hot 20
```

## 数据来源

抖音网页端公开接口

## 注意事项

- 该接口为网页端公开接口，返回结构可能变动
- 访问频繁可能触发风控

## [Additional Markdown]

### README.md

# 抖音热榜获取技能

获取抖音热榜/热搜榜数据，包含热门视频、挑战赛、音乐等多领域热门内容，并输出标题、热度值与跳转链接。

## 功能特性

- 🔥 **实时热榜**: 获取抖音最新热门内容
- 📊 **热度值**: 显示每个话题的热度评分
- 🔗 **跳转链接**: 提供详情页直达链接
- 🎯 **自定义数量**: 可指定获取前 N 条数据
- 📱 **多领域内容**: 热门视频、挑战赛、音乐等

## 快速开始

```bash
# 获取抖音热榜前 50 条（默认）
node scripts/douyin.js hot

# 获取前 20 条
node scripts/douyin.js hot 20

# 获取前 10 条
node scripts/douyin.js hot 10
```

## 输出格式

每条热榜包含：
- 📌 **排名**: 热榜排名
- 🔥 **标题**: 热门话题/视频标题
- 📊 **热度值**: 热度评分
- 🔗 **链接**: 详情页跳转链接

## 使用示例

```bash
# 获取热门前 20
node scripts/douyin.js hot 20

# 输出示例：
# 1. 🔥 xxx话题
#    热度：1234567
#    链接：https://www.douyin.com/...
```

## 数据来源

抖音网页端公开接口

## 注意事项

- ⚠️ 该接口为网页端公开接口，返回结构可能变动
- ⚠️ 访问频繁可能触发风控
- ⚠️ 建议合理使用，避免频繁请求

## 使用场景

- 📰 热点追踪
- 📊 内容趋势分析
- 🎯 营销策划参考
- 📱 社交媒体运营

## Author

franklu0819-lang

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "franklu0819-lang",
  "slug": "douyin-hot-trend",
  "displayName": "Douyin Hot Trend",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771697605098,
    "commit": "https://github.com/openclaw/skills/commit/04ecf46c0220fe7c7d9e2682835b17e3d550926f"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771686145975,
      "commit": "https://github.com/openclaw/skills/commit/4d65ccdc150b159a8e5c00c6a87969ba72088a5f"
    }
  ]
}
```

### package.json

```json
{
  "name": "douyin-hot-trend",
  "version": "1.0.0",
  "description": "获取抖音热榜/热搜榜数据，包含热门视频、挑战赛、音乐等多领域热门内容",
  "keywords": ["douyin", "tiktok", "hot", "trend", "social", "chinese"],
  "author": "franklu0819-lang",
  "license": "MIT",
  "openclaw": {
    "requires": {
      "bins": ["node"]
    }
  }
}
```

### scripts/douyin.js

```javascript
#!/usr/bin/env node

/**
 * 抖音热榜抓取脚本
 * 获取抖音热搜榜数据
 */

const https = require('https');

const USER_AGENTS = [
  'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
  'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
  'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0'
];

function getRandomUserAgent() {
  return USER_AGENTS[Math.floor(Math.random() * USER_AGENTS.length)];
}

function fetchDouyinHotBoard() {
  return new Promise((resolve, reject) => {
    const options = {
      hostname: 'www.douyin.com',
      path: '/aweme/v1/hot/search/list/',
      method: 'GET',
      headers: {
        'User-Agent': getRandomUserAgent(),
        'Accept': 'application/json',
        'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
        'Referer': 'https://www.douyin.com/'
      }
    };

    const req = https.request(options, (res) => {
      let data = '';

      res.on('data', (chunk) => {
        data += chunk;
      });

      res.on('end', () => {
        try {
          const jsonData = JSON.parse(data);
          resolve(jsonData);
        } catch (error) {
          reject(new Error(`JSON 解析失败: ${error.message}`));
        }
      });
    });

    req.on('error', (error) => {
      reject(error);
    });

    req.setTimeout(10000, () => {
      req.destroy();
      reject(new Error('请求超时'));
    });

    req.end();
  });
}

function formatHotBoard(data, limit = 50) {
  if (!data || !data.data || !data.data.word_list) {
    return [];
  }

  return data.data.word_list.slice(0, limit).map((item, index) => ({
    rank: index + 1,
    title: item.word || '无标题',
    popularity: item.hot_value || 0,
    link: item.url || `https://www.douyin.com/search/${encodeURIComponent(item.word || '')}`,
    label: item.label || null,
    type: item.type || '未知'
  }));
}

function printHotBoard(hotList) {
  console.log('🔥 抖音热榜 TOP ' + hotList.length);
  console.log('=' .repeat(70));
  console.log();

  hotList.forEach((item) => {
    console.log(`${item.rank.toString().padStart(2, ' ')}. ${item.title}`);
    console.log(`    🔥 热度: ${item.popularity.toLocaleString()}`);
    if (item.label) {
      console.log(`    🏷️  标签: ${item.label}`);
    }
    console.log(`    🔗 链接: ${item.link}`);
    console.log();
  });
}

// 主函数
async function main() {
  const args = process.argv.slice(2);
  const command = args[0] || 'hot';
  const limit = parseInt(args[1]) || 50;

  if (command === 'hot') {
    try {
      console.log('正在获取抖音热榜...\n');
      const data = await fetchDouyinHotBoard();
      const hotList = formatHotBoard(data, limit);

      if (hotList.length === 0) {
        console.log('❌ 未获取到热榜数据');
        process.exit(1);
      }

      printHotBoard(hotList);
    } catch (error) {
      console.error(`❌ 获取热榜失败: ${error.message}`);
      process.exit(1);
    }
  } else {
    console.log('用法:');
    console.log('  node scripts/douyin.js hot [数量]');
    console.log('');
    console.log('示例:');
    console.log('  node scripts/douyin.js hot      # 获取热榜（默认50条）');
    console.log('  node scripts/douyin.js hot 20   # 获取热榜前20条');
    process.exit(1);
  }
}

main();
```

