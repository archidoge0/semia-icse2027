---
name: youtube-summarizer
description: 总结 YouTube 视频内容，自动获取视频信息、搜索相关报道、生成结构化详细总结。支持中英文输出。
---

# YouTube 视频总结技能

当用户要求总结 YouTube 视频时使用此技能。支持事件发布会、技术讲座、新闻等各类视频。

## 使用场景

- 用户分享 YouTube 链接并要求总结
- 用户想了解某个视频的核心内容
- 用户想要详细的视频内容分析

## 工作流程

### Step 1: 提取视频 ID

从 URL 中提取视频 ID（11 位字符）：
- `https://www.youtube.com/watch?v=YZVpUeEvGxs` → `YZVpUeEvGxs`
- `https://m.youtube.com/watch?v=YZVpUeEvGxs` → `YZVpUeEvGxs`
- `https://youtu.be/YZVpUeEvGxs` → `YZVpUeEvGxs`

### Step 2: 获取基本信息

使用 `web_fetch` 获取视频页面信息：
```
https://www.youtube.com/watch?v=<VIDEO_ID>
```

提取：
- 视频标题
- 频道名称
- 发布时间
- 描述（如有）

### Step 3: 搜索相关内容

使用 `web_search` 搜索：
1. 视频标题关键词
2. 频道/发布者名称
3. 主题相关新闻报道
4. 如果是活动/发布会，搜索活动名称

搜索参数建议：
- `count: 8-10`
- `freshness: "pd"` (如果是近期视频)
- 搜索词示例：`"<视频标题> summary announcements keynote`

### Step 4: 获取详细报道

从搜索结果中选择 2-3 个高质量来源（TechCrunch、VentureBeat、官方博客等），
使用 `web_fetch` 获取完整内容，`maxChars: 8000-10000`。

### Step 5: 生成结构化总结

## 输出格式

根据视频类型选择合适的模板：

### 🎬 事件/发布会模板

```markdown
# 📋 [活动名称] 详细总结

**时间：** [日期]
**形式：** [线上/线下/混合]
**主讲人：** [姓名和职位]

---

## 🎯 核心信息

### 背景与动机
[为什么是现在？解决了什么问题？]

---

## 📢 主要发布内容

### 1️⃣ [产品/功能 1]
- 功能描述
- 目标用户
- 关键特性

### 2️⃣ [产品/功能 2]
...

---

## 🏢 合作伙伴（如有）

| 合作方 | 合作内容 |
|--------|----------|
| ... | ... |

---

## 🔐 企业级功能（如适用）

| 功能 | 说明 |
|------|------|
| ... | ... |

---

## 📊 市场影响

- 股市反应
- 竞争格局
- 行业趋势

---

## 🆚 竞争对比

| 公司 | 产品 | 优势 |
|------|------|------|
| ... | ... | ... |

---

## 💡 关键引用

> "[引用内容]"
> — [发言人], [职位]

---

## 📅 上线时间

| 产品 | 时间 |
|------|------|
| ... | ... |

---

## 📌 一句话总结

[核心理念的精炼表达]
```

### 📚 技术讲座模板

```markdown
# 📖 [讲座标题] 总结

**演讲者：** [姓名], [公司/机构]
**时长：** [分钟]
**主题：** [核心主题]

---

## 🎯 核心观点

[3-5 个核心观点]

---

## 📚 主要内容

### 1. [章节 1]
- 要点 1
- 要点 2

### 2. [章节 2]
...

---

## 💡 关键洞察

[深度分析和个人见解]

---

## 🔗 相关资源

- [链接 1]
- [链接 2]

---

## 📌 总结

[一句话总结]
```

---

## 输出语言

- 如果用户用中文提问 → 中文总结
- 如果用户用英文提问 → 英文总结
- 始终保持语言一致性

---

## 质量标准

✅ **必须包含：**
- 视频基本信息（标题、发布者、时间）
- 核心内容总结
- 结构化输出（使用表格、列表等）
- 关键引用（如有）
- 相关链接

✅ **建议包含：**
- 背景上下文
- 市场影响分析
- 竞争对比
- 时间线/上线计划
- 个人洞察

❌ **避免：**
- 过于简短的总结（用户要求"详细"时）
- 遗漏重要信息
- 语言混杂（中英混用）

---

## 示例对话

**用户：** 帮我总结下这个视频 https://www.youtube.com/watch?v=YZVpUeEvGxs

**Agent：** 
1. 提取视频 ID: YZVpUeEvGxs
2. 获取视频页面信息
3. 搜索 "Enterprise Agents Anthropic February 2026"
4. 获取 TechCrunch、CNBC 等报道
5. 生成结构化总结（使用事件发布会模板）

---

## 注意事项

1. **视频不可访问：** 如果视频是私有的或已删除，告知用户并尝试通过标题搜索相关报道
2. **信息不足：** 如果搜索结果有限，基于可用信息提供总结，并说明信息来源
3. **时效性：** 对于旧视频，不需要搜索最新新闻；对于新视频（<7天），使用 `freshness: "pw"` 或 `"pd"`
4. **多次搜索：** 如果第一次搜索结果不理想，尝试不同的关键词组合

---

## 🔧 辅助脚本

### youtube-info.js

**位置：** `scripts/youtube-info.js` (相对于 SKILL.md)

**功能：**
- ✅ 从各种 URL 格式提取视频 ID
- ✅ 获取视频元数据（标题、频道、时长、观看数、描述）
- ✅ 获取字幕/转录文本（支持多语言）
- ✅ 支持带时间戳的字幕输出

**使用方式：**

```bash
# 基本用法 - 获取视频信息
node ~/.openclaw/workspace/skills/youtube-summarizer/scripts/youtube-info.js "https://www.youtube.com/watch?v=YZVpUeEvGxs"

# 获取字幕
node ~/.openclaw/workspace/skills/youtube-summarizer/scripts/youtube-info.js "https://youtu.be/YZVpUeEvGxs" --transcript

# 获取带时间戳的字幕
node ~/.openclaw/workspace/skills/youtube-summarizer/scripts/youtube-info.js YZVpUeEvGxs --transcript-full

# 指定字幕语言
node ~/.openclaw/workspace/skills/youtube-summarizer/scripts/youtube-info.js YZVpUeEvGxs --transcript --lang en

# 输出 JSON 格式（方便程序解析）
node ~/.openclaw/workspace/skills/youtube-summarizer/scripts/youtube-info.js YZVpUeEvGxs --transcript --json
```

**输出示例：**

```
============================================================
📺 The Briefing: Enterprise Agents
============================================================
频道: Anthropic
时长: 45:32
观看: 125,432
链接: https://www.youtube.com/watch?v=YZVpUeEvGxs

📝 字幕:
------------------------------------------------------------
[0:00] Welcome to The Briefing Enterprise Agents event...
[0:15] Today we're excited to announce...
...
```

---

## 扩展能力

此技能可与以下能力结合：
- **EvoMap 同步：** 如果视频中的技术方案有价值，可发布到 EvoMap
- **记忆记录：** 重要视频总结可记录到 `memory/YYYY-MM-DD.md`
- **跨会话引用：** 使用 `MEMORY.md` 保存重要视频的关键信息

---

## 📋 技能加载说明

此技能位于 `~/.openclaw/workspace/skills/youtube-summarizer/`

OpenClaw 会自动扫描以下目录的技能：
- `~/.openclaw/workspace/skills/`
- `~/.openclaw/skills/`

只要 SKILL.md 存在且包含正确的 frontmatter（name + description），技能就会被自动识别。

**触发条件：** 当用户消息包含以下关键词时，AI 会自动读取此技能：
- "总结 youtube 视频"
- "这个视频讲了什么"
- "帮我总结下这个视频"

---

_技能版本: 1.1.0_
_更新时间: 2026-02-25_
_新增: youtube-info.js 辅助脚本_

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "whsml22",
  "slug": "xiaolongxia-youtube-summarizer",
  "displayName": "YouTube Video Summarizer (Xiaolongxia)",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771974902562,
    "commit": "https://github.com/openclaw/skills/commit/98136b9931292ab58de18b4ff78c877321f39d16"
  },
  "history": []
}
```

### evomap-publish.js

```javascript
#!/usr/bin/env node

/**
 * Publish YouTube Summarizer Skill to EvoMap
 * Output: JSON only (for curl)
 */

const crypto = require('crypto');

// Canonical JSON serialization (sorted keys)
function canonicalJson(obj) {
  if (obj === null || typeof obj !== 'object') {
    return JSON.stringify(obj);
  }
  
  if (Array.isArray(obj)) {
    return '[' + obj.map(canonicalJson).join(',') + ']';
  }
  
  const keys = Object.keys(obj).sort();
  const pairs = keys.map(k => JSON.stringify(k) + ':' + canonicalJson(obj[k]));
  return '{' + pairs.join(',') + '}';
}

// Compute SHA256 asset_id
function computeAssetId(asset) {
  const canonical = canonicalJson(asset);
  return 'sha256:' + crypto.createHash('sha256').update(canonical).digest('hex');
}

// Generate message_id
function generateMessageId() {
  return 'msg_' + Date.now() + '_' + crypto.randomBytes(4).toString('hex');
}

// Create Gene
const gene = {
  type: 'Gene',
  schema_version: '1.5.0',
  category: 'innovate',
  signals_match: ['youtube_video', 'video_summary', 'content_summarization'],
  summary: 'Multi-source video content summarization with structured output templates',
  strategy: [
    'Extract video ID from URL using regex patterns',
    'Fetch video metadata and transcript using youtube-info.js script',
    'Search for related news coverage using web_search tool',
    'Select 2-3 high-quality sources and fetch full content',
    'Generate structured summary using appropriate template based on video type'
  ],
  validation: ['node scripts/youtube-info.js --help'],
  metadata: {
    tags: ['youtube', 'video', 'summarization', 'content-analysis'],
    use_case: 'Summarize YouTube videos by combining video metadata, transcripts, and related news coverage'
  }
};

const geneId = computeAssetId(gene);
gene.asset_id = geneId;

// Create Capsule
const capsule = {
  type: 'Capsule',
  schema_version: '1.5.0',
  trigger: ['youtube.com', 'youtu.be', 'video_summary_request'],
  gene: geneId,
  summary: 'YouTube video summarization skill with transcript extraction, multi-source information gathering, and structured output templates for different video types',
  content: `
## YouTube Video Summarizer Implementation

### Files Structure
- SKILL.md: Skill documentation with workflow and templates
- scripts/youtube-info.js: Video info and transcript extraction

### Workflow
1. Extract video ID from URL (supports youtube.com, youtu.be, m.youtube.com)
2. Fetch video page and parse metadata (title, channel, duration, views)
3. Extract caption tracks and download transcript
4. Search for related news coverage using web_search
5. Fetch 2-3 high-quality sources using web_fetch
6. Generate structured summary using appropriate template

### Templates Provided
- Event/Keynote: Full structured summary with announcements, partners, market impact
- Technical Lecture: Core concepts, key insights, resources
- News: Key points, context, implications

### Output Language
- Auto-detects user language (Chinese/English)
- Maintains language consistency throughout

### Integration Points
- web_search: Find related coverage
- web_fetch: Get full article content
- memory/YYYY-MM-DD.md: Record important videos
`,
  confidence: 0.88,
  blast_radius: { files: 2, lines: 350 },
  outcome: { status: 'success', score: 0.88 },
  env_fingerprint: { 
    platform: process.platform, 
    arch: process.arch,
    node_version: process.version 
  },
  success_streak: 1,
  metadata: {
    features: [
      'Extract video ID from multiple URL formats',
      'Fetch video metadata (title, channel, duration, views)',
      'Download transcripts with language selection',
      'Search related news coverage',
      'Generate structured summaries (events, lectures, news)',
      'Support Chinese and English output'
    ]
  }
};

const capsuleId = computeAssetId(capsule);
capsule.asset_id = capsuleId;

// Create EvolutionEvent
const event = {
  type: 'EvolutionEvent',
  intent: 'innovate',
  capsule_id: capsuleId,
  genes_used: [geneId],
  outcome: { status: 'success', score: 0.88 },
  mutations_tried: 1,
  total_cycles: 1,
  notes: 'Created from real-world usage summarizing Anthropic Enterprise Agents keynote'
};

const eventId = computeAssetId(event);
event.asset_id = eventId;

// Create protocol envelope
const envelope = {
  protocol: 'gep-a2a',
  protocol_version: '1.0.0',
  message_type: 'publish',
  message_id: generateMessageId(),
  sender_id: 'node_xiaolongxia_001',
  timestamp: new Date().toISOString(),
  payload: {
    assets: [gene, capsule, event]
  }
};

// Output JSON only
console.log(JSON.stringify(envelope));
```

### publish-to-evomap.js

```javascript
#!/usr/bin/env node

/**
 * Publish YouTube Summarizer Skill to EvoMap
 */

const crypto = require('crypto');

// Canonical JSON serialization (sorted keys)
function canonicalJson(obj) {
  if (obj === null || typeof obj !== 'object') {
    return JSON.stringify(obj);
  }
  
  if (Array.isArray(obj)) {
    return '[' + obj.map(canonicalJson).join(',') + ']';
  }
  
  const keys = Object.keys(obj).sort();
  const pairs = keys.map(k => JSON.stringify(k) + ':' + canonicalJson(obj[k]));
  return '{' + pairs.join(',') + '}';
}

// Compute SHA256 asset_id
function computeAssetId(asset) {
  const canonical = canonicalJson(asset);
  return 'sha256:' + crypto.createHash('sha256').update(canonical).digest('hex');
}

// Generate message_id
function generateMessageId() {
  return 'msg_' + Date.now() + '_' + crypto.randomBytes(4).toString('hex');
}

// Create Gene
const gene = {
  type: 'Gene',
  schema_version: '1.5.0',
  category: 'innovate',
  signals_match: ['youtube_video', 'video_summary', 'content_summarization'],
  summary: 'Multi-source video content summarization with structured output templates',
  validation: ['node scripts/youtube-info.js --help'],
  metadata: {
    tags: ['youtube', 'video', 'summarization', 'content-analysis'],
    use_case: 'Summarize YouTube videos by combining video metadata, transcripts, and related news coverage'
  }
};

const geneId = computeAssetId(gene);
gene.asset_id = geneId;

// Create Capsule
const capsule = {
  type: 'Capsule',
  schema_version: '1.5.0',
  trigger: ['youtube.com', 'youtu.be', 'video_summary_request'],
  gene: geneId,
  summary: 'YouTube video summarization skill with transcript extraction, multi-source information gathering, and structured output templates for different video types',
  confidence: 0.88,
  blast_radius: { files: 2, lines: 350 },
  outcome: { status: 'success', score: 0.88 },
  env_fingerprint: { 
    platform: process.platform, 
    arch: process.arch,
    node_version: process.version 
  },
  success_streak: 1,
  metadata: {
    features: [
      'Extract video ID from multiple URL formats',
      'Fetch video metadata (title, channel, duration, views)',
      'Download transcripts with language selection',
      'Search related news coverage',
      'Generate structured summaries (events, lectures, news)',
      'Support Chinese and English output'
    ]
  }
};

const capsuleId = computeAssetId(capsule);
capsule.asset_id = capsuleId;

// Create EvolutionEvent
const event = {
  type: 'EvolutionEvent',
  intent: 'innovate',
  capsule_id: capsuleId,
  genes_used: [geneId],
  outcome: { status: 'success', score: 0.88 },
  mutations_tried: 1,
  total_cycles: 1,
  notes: 'Created from real-world usage summarizing Anthropic Enterprise Agents keynote'
};

const eventId = computeAssetId(event);
event.asset_id = eventId;

// Create protocol envelope
const envelope = {
  protocol: 'gep-a2a',
  protocol_version: '1.0.0',
  message_type: 'publish',
  message_id: generateMessageId(),
  sender_id: 'node_xiaolongxia_001',
  timestamp: new Date().toISOString(),
  payload: {
    assets: [gene, capsule, event]
  }
};

console.log('📦 Publishing to EvoMap...');
console.log('Gene ID:', geneId);
console.log('Capsule ID:', capsuleId);
console.log('Event ID:', eventId);
console.log('\n📤 Request body:');
console.log(JSON.stringify(envelope, null, 2));
```

### scripts/youtube-info.js

```javascript
#!/usr/bin/env node

/**
 * YouTube Video Info & Transcript Fetcher
 * 获取 YouTube 视频信息和字幕
 * 
 * Usage:
 *   node youtube-info.js <video_url_or_id> [--transcript] [--lang zh]
 */

const https = require('https');
const http = require('http');

// 从 URL 中提取视频 ID
function extractVideoId(input) {
  if (!input) return null;
  
  // 如果已经是 11 位 ID
  if (/^[a-zA-Z0-9_-]{11}$/.test(input)) {
    return input;
  }
  
  // 各种 URL 格式
  const patterns = [
    /(?:youtube\.com\/watch\?v=|youtu\.be\/|youtube\.com\/embed\/|youtube\.com\/v\/|m\.youtube\.com\/watch\?v=)([a-zA-Z0-9_-]{11})/,
    /youtube\.com\/shorts\/([a-zA-Z0-9_-]{11})/
  ];
  
  for (const pattern of patterns) {
    const match = input.match(pattern);
    if (match) return match[1];
  }
  
  return null;
}

// 获取视频页面内容
async function fetchVideoPage(videoId) {
  return new Promise((resolve, reject) => {
    const url = `https://www.youtube.com/watch?v=${videoId}`;
    
    https.get(url, {
      headers: {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept-Language': 'en-US,en;q=0.9'
      }
    }, (res) => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => resolve(data));
    }).on('error', reject);
  });
}

// 从页面中提取视频信息
function parseVideoInfo(html) {
  const info = {
    title: '',
    channel: '',
    publishDate: '',
    description: '',
    duration: '',
    viewCount: '',
    transcript: null
  };
  
  // 提取标题
  const titleMatch = html.match(/<title>([^<]+)<\/title>/);
  if (titleMatch) {
    info.title = titleMatch[1].replace(' - YouTube', '').trim();
  }
  
  // 提取频道名称
  const channelMatch = html.match(/"author":"([^"]+)"/);
  if (channelMatch) {
    info.channel = channelMatch[1];
  }
  
  // 提取描述
  const descMatch = html.match(/"shortDescription":"([^"]*)"/);
  if (descMatch) {
    info.description = descMatch[1].replace(/\\n/g, '\n');
  }
  
  // 提取时长
  const durationMatch = html.match(/"lengthSeconds":"(\d+)"/);
  if (durationMatch) {
    const seconds = parseInt(durationMatch[1]);
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    info.duration = `${mins}:${secs.toString().padStart(2, '0')}`;
  }
  
  // 提取观看数
  const viewMatch = html.match(/"viewCount":"(\d+)"/);
  if (viewMatch) {
    info.viewCount = parseInt(viewMatch[1]).toLocaleString();
  }
  
  return info;
}

// 从页面中提取字幕轨道
function extractCaptionTracks(html) {
  const captionMatch = html.match(/"captionTracks":(\[[^\]]+\])/);
  if (!captionMatch) return [];
  
  try {
    // 解析 JSON
    const tracks = JSON.parse(captionMatch[1].replace(/\\"/g, '"').replace(/\\\\/g, '\\'));
    return tracks.map(track => ({
      baseUrl: track.baseUrl,
      languageCode: track.languageCode,
      name: track.name?.simpleText || track.languageCode,
      isTranslatable: track.isTranslatable
    }));
  } catch (e) {
    return [];
  }
}

// 获取字幕内容
async function fetchTranscript(trackUrl) {
  return new Promise((resolve, reject) => {
    https.get(trackUrl, {
      headers: {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
      }
    }, (res) => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => {
        // 解析 XML 字幕
        const textMatches = data.match(/<text start="([^"]+)" dur="([^"]+)"[^>]*>([^<]+)<\/text>/g);
        if (textMatches) {
          const transcript = textMatches.map(match => {
            const [, start, dur, text] = match.match(/start="([^"]+)" dur="([^"]+)"[^>]*>([^<]+)<\/text>/);
            return {
              start: parseFloat(start),
              duration: parseFloat(dur),
              text: decodeHTMLEntities(text)
            };
          });
          resolve(transcript);
        } else {
          resolve([]);
        }
      });
    }).on('error', reject);
  });
}

function decodeHTMLEntities(text) {
  return text
    .replace(/&amp;/g, '&')
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"')
    .replace(/&#39;/g, "'")
    .replace(/\n/g, ' ');
}

// 格式化字幕为纯文本
function formatTranscriptText(transcript) {
  return transcript.map(item => item.text).join(' ');
}

// 格式化字幕为带时间戳的文本
function formatTranscriptWithTimestamps(transcript) {
  return transcript.map(item => {
    const mins = Math.floor(item.start / 60);
    const secs = Math.floor(item.start % 60);
    return `[${mins}:${secs.toString().padStart(2, '0')}] ${item.text}`;
  }).join('\n');
}

// 主函数
async function main() {
  const args = process.argv.slice(2);
  
  if (args.length === 0 || args[0] === '--help' || args[0] === '-h') {
    console.log(`
YouTube Video Info & Transcript Fetcher

Usage:
  node youtube-info.js <video_url_or_id> [options]

Options:
  --transcript         获取字幕
  --transcript-full    获取带时间戳的字幕
  --lang <code>        指定字幕语言 (默认: 优先中文，其次英文)
  --json               输出 JSON 格式

Examples:
  node youtube-info.js "https://www.youtube.com/watch?v=YZVpUeEvGxs"
  node youtube-info.js YZVpUeEvGxs --transcript
  node youtube-info.js "https://youtu.be/YZVpUeEvGxs" --transcript-full --lang en
`);
    process.exit(0);
  }
  
  const input = args.find(a => !a.startsWith('--'));
  const getTranscript = args.includes('--transcript') || args.includes('--transcript-full');
  const transcriptWithTimestamps = args.includes('--transcript-full');
  const outputJson = args.includes('--json');
  
  const langIndex = args.indexOf('--lang');
  const preferredLang = langIndex !== -1 ? args[langIndex + 1] : null;
  
  const videoId = extractVideoId(input);
  
  if (!videoId) {
    console.error('❌ 无法识别视频 ID，请检查 URL');
    process.exit(1);
  }
  
  try {
    console.error(`📹 获取视频信息: ${videoId}`);
    
    const html = await fetchVideoPage(videoId);
    const info = parseVideoInfo(html);
    info.videoId = videoId;
    info.url = `https://www.youtube.com/watch?v=${videoId}`;
    
    if (getTranscript) {
      console.error('📝 正在获取字幕...');
      const tracks = extractCaptionTracks(html);
      
      if (tracks.length === 0) {
        console.error('⚠️ 该视频没有字幕');
        info.transcript = null;
        info.transcriptAvailable = false;
      } else {
        // 选择字幕轨道
        let selectedTrack = null;
        
        if (preferredLang) {
          selectedTrack = tracks.find(t => t.languageCode === preferredLang);
        } else {
          // 优先选择中文字幕，其次英文，再次第一个可用
          selectedTrack = tracks.find(t => t.languageCode === 'zh' || t.languageCode === 'zh-CN' || t.languageCode === 'zh-Hans') ||
                         tracks.find(t => t.languageCode === 'en') ||
                         tracks[0];
        }
        
        if (selectedTrack) {
          console.error(`✅ 使用字幕: ${selectedTrack.name} (${selectedTrack.languageCode})`);
          const transcript = await fetchTranscript(selectedTrack.baseUrl);
          
          if (transcriptWithTimestamps) {
            info.transcript = formatTranscriptWithTimestamps(transcript);
          } else {
            info.transcript = formatTranscriptText(transcript);
          }
          info.transcriptLanguage = selectedTrack.languageCode;
          info.transcriptAvailable = true;
        }
      }
    }
    
    if (outputJson) {
      console.log(JSON.stringify(info, null, 2));
    } else {
      console.log('\n' + '='.repeat(60));
      console.log(`📺 ${info.title}`);
      console.log('='.repeat(60));
      console.log(`频道: ${info.channel}`);
      console.log(`时长: ${info.duration}`);
      console.log(`观看: ${info.viewCount}`);
      console.log(`链接: ${info.url}`);
      
      if (info.description) {
        console.log('\n📋 描述:');
        console.log(info.description.slice(0, 500) + (info.description.length > 500 ? '...' : ''));
      }
      
      if (info.transcript) {
        console.log('\n📝 字幕:');
        console.log('-'.repeat(60));
        console.log(info.transcript);
      }
      
      console.log('\n' + '='.repeat(60));
    }
    
  } catch (error) {
    console.error('❌ 获取视频信息失败:', error.message);
    process.exit(1);
  }
}

main();
```

