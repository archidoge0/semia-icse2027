---
name: openclaw-visual
description: |
  将 OpenClaw 中的信息（PhoenixClaw 日志、聊天记录、单条消息等）转换为精美排版的图片，
  便于在聊天窗口（Telegram/Slack/Discord 等）中直接展示和分享。

  Use when:
  - 用户要求将内容做成图片 ("帮我把这段话做成图片")
  - 用户要求生成日志可视化 ("生成今日日志分享图")
  - 用户要求将聊天记录可视化 ("把今天的对话做成总结图")
depends:
  - node-html-to-image
metadata:
  version: 0.0.1
---

# OpenClaw Visual - 精美图文生成器

将 OpenClaw 中的任何信息转换为精美排版的图片，直接在聊天窗口中展示。

**设计风格**: 现代极简 / 瑞士风格 / 编辑排版
**核心流程**: 内容 → HTML 模板 → 本地生成图片 → OpenClaw 发送图片给用户

**图片生成**: 本地渲染，无需外部 API
- **默认**: `node-html-to-image` (轻量快速)
- **高级**: `playwright` (用户要求精美/复杂效果时)

## 🎯 使用场景

### 1. 单条消息转图片
用户说: "帮我把这段话做成好看的分享图"

AI 将：
1. 分析内容类型（金句/引用/想法）
2. 选择合适模板（引用卡片/金句卡片）
3. 生成精美图片
4. 在聊天窗口发送图片

### 2. PhoenixClaw 日志可视化
用户说: "生成今天的日志分享图"

AI 将：
1. 读取 `~/PhoenixClaw/Journal/daily/YYYY-MM-DD.md`
2. 解析 frontmatter 和 sections
3. 选择模板（社交卡片/手账风格）
4. 生成精美图片
5. 在聊天窗口发送图片

### 3. 聊天记录摘要
用户说: "把今天的对话做成总结图"

AI 将：
1. 扫描今日会话记录
2. 提取关键信息
3. 生成时间线/仪表盘风格图片
4. 在聊天窗口发送图片

## 🛠️ 核心工作流

### 步骤 1: 内容识别

分析用户请求，识别内容类型：

| 内容类型 | 识别方式 | 示例 |
|---------|---------|------|
| 单条消息 | 用户直接提供文本 | "帮我把这段话做成图片" |
| PhoenixClaw 日志 | 用户提及日志/日记 | "生成今日日志图" |
| 聊天记录 | 用户提及对话/聊天 | "把今天的对话做成图" |
| 引用/金句 | 文本包含引号或哲理内容 | 名言警句 |

### 步骤 2: 模板选择

根据内容类型自动选择最佳模板：

**quote-card** - 金句/引用卡片
- 适用: 名言、哲理、简短感悟
- 尺寸: 800x800 (方形，适合 Instagram)
- 特点: 大字体编辑排版、纯色背景、无装饰引号、SVG 图标
- 主题: light / dark / accent / blue

**moment-card** - 瞬间/时刻卡片
- 适用: 单张照片 + 描述
- 尺寸: 800x1000 (竖版)
- 特点: 杂志风格、大图留白、时间/位置 SVG 图标

**daily-journal** - 日记编辑风格
- 适用: PhoenixClaw 完整日志
- 尺寸: 800x1200 (竖版)
- 特点: 瑞士网格系统、清晰层级、SVG 图标、大日期数字

**social-share** - 社交媒体卡片
- 适用: 分享亮点/成就
- 尺寸: 1200x630 (OG Image)
- 特点: 双栏布局、纯色/深色主题、统计数据展示

**dashboard** - 数据仪表盘
- 适用: 周/月度汇总、统计数据
- 尺寸: 1200x800 (横版)
- 特点: 数据可视化、单色图表、网格布局、SVG 图标

### 步骤 3: HTML/CSS 生成

根据选定模板，填充内容生成 HTML：

1. 读取模板文件 `assets/templates/{template-name}.html`
2. 替换占位符变量:
   - `{{TITLE}}` - 标题
   - `{{CONTENT}}` - 主要内容
   - `{{DATE}}` - 日期
   - `{{MOOD}}` - 心情文字
   - `{{ENERGY}}` - 能量值
   - `{{IMAGE_URL}}` - 图片 URL
3. 应用基础样式 `assets/css/base-styles.css`
4. 使用系统字体栈 (无需外部字体):
   - 中文: system-ui, PingFang SC, Microsoft YaHei
   - 英文: system-ui, Segoe UI, Roboto

### 步骤 4: 图片生成

使用本地脚本生成图片：

```bash
# 调用本地生成脚本
node scripts/generate-image.js \
  --template quote-card \
  --content '{"QUOTE":"行动是治愈恐惧的良药","AUTHOR":"威廉·詹姆斯"}' \
  --output ~/OpenClaw/Visuals/output.png
```

**渲染引擎选择**:
- **默认** (`node-html-to-image`): 轻量快速，适合大多数场景
- **高级** (`playwright`): 当用户要求"精美/复杂/高级"效果时自动切换

### 步骤 5: 返回结果

脚本返回 JSON 结果：

```json
{
  "success": true,
  "outputPath": "/Users/xxx/OpenClaw/Visuals/output.png",
  "renderer": "nodejs",
  "template": "quote-card",
  "dimensions": { "width": 800, "height": 800 }
}
```

OpenClaw 读取生成的图片文件并发送给用户。

## 📋 模板详情

### quote-card (金句卡片)

**适用场景**: 名言、哲理、简短感悟

**布局**:
```
┌─────────────────────┐
│                     │
│      "引用内容"      │
│                     │
│    —— 作者/来源      │
│                     │
│  [装饰元素]  [日期]  │
└─────────────────────┘
```

**样式特点**:
- 渐变背景 (紫→粉 / 蓝→青 / 橙→红)
- 大号衬线字体 (Playfair Display / 霞鹜文楷)
- 装饰性引号
- 底部装饰线和日期

**变量**:
- `{{QUOTE}}` - 引用内容
- `{{AUTHOR}}` - 作者/来源
- `{{DATE}}` - 日期 (可选)
- `{{THEME}}` - 配色主题 (purple/blue/orange)

---

### moment-card (瞬间卡片)

**适用场景**: 单张照片 + 描述

**布局**:
```
┌─────────────────────┐
│  [照片]             │
│                     │
│  🕐 时间            │
│                     │
│  描述文字...        │
│                     │
│  [心情 emoji]       │
└─────────────────────┘
```

**样式特点**:
- 照片占 60% 高度
- 圆角设计
- 时间戳带图标
- 心情 emoji 装饰

**变量**:
- `{{IMAGE_URL}}` - 照片 URL (需为公开可访问)
- `{{TIME}}` - 时间
- `{{DESCRIPTION}}` - 描述
- `{{MOOD}}` - 心情 emoji

---

### daily-journal (日记手账)

**适用场景**: PhoenixClaw 完整日志

**布局**:
```
┌─────────────────────┐
│  📅 日期  星期       │
│  😊 心情  ⚡ 能量    │
│  ─────────────────  │
│  ✨ Highlights      │
│  • 成就1            │
│  • 成就2            │
│                     │
│  🖼️ Moments         │
│  [照片] [照片]      │
│                     │
│  💭 Reflections     │
│  反思内容...        │
│                     │
│  🌱 Growth          │
│  成长笔记...        │
└─────────────────────┘
```

**样式特点**:
- 米黄色纸质背景
- 手绘风格边框
- 贴纸式 emoji
- 分栏布局

**变量**:
- `{{DATE}}` - 日期
- `{{WEEKDAY}}` - 星期
- `{{MOOD}}` - 心情
- `{{ENERGY}}` - 能量
- `{{HIGHLIGHTS}}` - 亮点列表
- `{{MOMENTS}}` - 瞬间列表
- `{{REFLECTIONS}}` - 反思
- `{{GROWTH}}` - 成长笔记

---

### social-share (社交分享)

**适用场景**: 分享亮点/成就

**布局**:
```
┌─────────────────────────────┐
│                             │
│        ✨ 今日亮点          │
│                             │
│    "完成了重要里程碑"       │
│                             │
│    📊 3 个任务完成          │
│    🎯 效率 95%              │
│                             │
│         [Logo]              │
└─────────────────────────────┘
```

**样式特点**:
- 1200x630 横向布局
- 渐变背景
- 大标题 + 统计数据
- 底部品牌标识

**变量**:
- `{{TITLE}}` - 标题
- `{{SUBTITLE}}` - 副标题
- `{{STATS}}` - 统计数据
- `{{DATE}}` - 日期

---

### dashboard (数据仪表盘)

**适用场景**: 周/月度汇总

**布局**:
```
┌──────────────────────────────────────┐
│  📊 本周总结          2026-W05       │
│  ─────────────────────────────────── │
│  [心情趋势图]  [能量分布图]           │
│                                      │
│  关键指标:                           │
│  ✅ 完成: 15  📝 日记: 7  📸 照片: 12 │
│                                      │
│  时间线:                             │
│  Mon → Tue → Wed → Thu → Fri         │
└──────────────────────────────────────┘
```

**样式特点**:
- 深色背景
- 数据可视化
- 时间线展示
- 关键指标卡片

**变量**:
- `{{PERIOD}}` - 周期 (本周/本月)
- `{{DATE_RANGE}}` - 日期范围
- `{{MOOD_DATA}}` - 心情数据
- `{{ENERGY_DATA}}` - 能量数据
- `{{STATS}}` - 统计数据
- `{{TIMELINE}}` - 时间线事件

## 🔧 配置说明

### 前置要求

1. **安装依赖**:
   ```bash
   cd skills/openclaw-visual
   npm install
   ```

2. **(可选) 安装 Playwright** - 用于高级渲染:
   ```bash
   npm install playwright
   npx playwright install chromium
   ```

### 可选配置

在 `~/.openclaw/visual/config.yaml` 中可配置：

```yaml
# 默认模板
default_template: "quote-card"

# 默认配色主题
default_theme: "light"  # light/dark/accent/blue

# 渲染引擎
renderer: auto  # auto | nodejs | playwright
# auto 模式: 默认 nodejs, 用户要求"精美/复杂"时自动切换 playwright

# 输出设置
output:
  path: "~/OpenClaw/Visuals/"
  format: "png"  # png | jpeg
  quality: 90    # JPEG 质量 (1-100)
```

## 💡 使用示例

### 示例 1: 金句卡片

用户: "帮我把这句话做成图片: '行动是治愈恐惧的良药'"

AI:
1. 识别为金句类型
2. 选择 `quote-card` 模板
3. 生成 HTML 内容
4. 调用本地生成脚本:
   ```bash
   node scripts/generate-image.js \
     --template quote-card \
     --content '{"QUOTE":"行动是治愈恐惧的良药","AUTHOR":"威廉·詹姆斯","THEME":"light"}' \
     --output ~/OpenClaw/Visuals/quote-20240201.png
   ```
5. 读取生成的图片文件，在聊天窗口发送给用户

### 示例 2: 日志可视化

用户: "生成今天的日志分享图"

AI:
1. 读取 `~/PhoenixClaw/Journal/daily/2026-02-01.md`
2. 解析内容
3. 选择 `daily-journal` 或 `social-share` 模板
4. 生成并发送图片

### 示例 3: 聊天记录总结

用户: "把今天的对话做成总结图"

AI:
1. 扫描 `~/.openclaw/sessions/` 今日记录
2. 提取关键话题和决策
3. 选择 `dashboard` 或 `social-share` 模板
4. 生成并发送图片

## 📚 参考文档

- `references/templates.md` - 模板设计规范
- `references/content-parsing.md` - 内容解析规则
- `references/rendering-setup.md` - 本地渲染配置

## 🎨 扩展开发

### 添加新模板

1. 在 `assets/templates/` 创建新的 `.html` 文件
2. 定义模板变量占位符
3. 在 `references/templates.md` 添加文档
4. 更新模板选择逻辑

### 添加新主题

1. 在 CSS 中定义新的配色方案
2. 更新 `config.yaml` 中的主题选项
3. 在模板选择时传入 `{{THEME}}` 变量

---

## 设计原则

### 视觉风格
- **极简主义**: 去除多余装饰，留白充足
- **瑞士风格**: 网格系统，清晰层级
- **编辑排版**: 大字号标题，精致细节

### 配色方案
- **主色**: #1a1a1a (深灰)
- **辅色**: #525252, #737373, #a3a3a3 (灰度)
- **背景**: #fafafa, #f5f5f5 (米白)
- **强调**: #ea580c (橙红), #4f46e5 (靛蓝)

### 图标系统
使用 Lucide 风格 SVG 图标，替代所有 emoji：
- 所有图标内联在 HTML 中
- 统一 stroke-width: 1.5
- 支持通过 CSS 控制大小: .icon-sm, .icon-md, .icon-lg

### 字体策略
- 使用系统字体栈，无需加载外部字体
- 中文: system-ui, PingFang SC, Microsoft YaHei
- 英文: system-ui, Segoe UI, Roboto, Helvetica Neue

---

*OpenClaw Visual - 让每一条记录都值得被看见*

## [Additional Markdown]

### references/content-parsing.md

# 内容解析规则

## 内容类型识别

### 1. 单条消息/文本

**识别特征:**
- 用户直接提供文本内容
- 触发词: "帮我把...做成图片", "生成...的图片", "排版..."
- 文本长度通常 < 500 字

**示例:**
```
用户: "帮我把这句话做成图片: 行动是治愈恐惧的良药"
→ 类型: 单条消息
→ 内容: "行动是治愈恐惧的良药"
→ 推荐模板: quote-card
```

### 2. PhoenixClaw 日志

**识别特征:**
- 用户提及 "日志", "日记", "journal"
- 提及具体日期: "今天", "昨天", "2026-02-01"
- 文件路径: `~/PhoenixClaw/Journal/daily/YYYY-MM-DD.md`

**解析步骤:**
1. 确定日期 (默认今天)
2. 读取 markdown 文件
3. 解析 frontmatter (YAML)
4. 提取 sections (Highlights, Moments, Reflections, Growth)
5. 转换为模板变量

**示例:**
```markdown
---
date: 2026-02-01
weekday: Saturday
type: daily
mood: 😊
energy: high
---

# 🌅 2026-02-01 — Saturday

## ✨ Highlights
- 修好了困扰两天的 bug
- 拍到了美丽的日落

## 🖼️ Moments
...
```

### 3. 聊天记录

**识别特征:**
- 用户提及 "对话", "聊天", "今天聊了什么"
- 触发词: "总结今天的对话", "生成聊天摘要图"

**解析步骤:**
1. 确定日期范围
2. 扫描 `~/.openclaw/sessions/*.jsonl`
3. 按时间戳过滤消息
4. 提取关键话题和决策
5. 统计情绪/能量趋势

### 4. 引用/金句

**识别特征:**
- 文本包含引号 "..."
- 包含作者名或 "——"
- 哲理性质的内容

**示例:**
```
"行动是治愈恐惧的良药" —— 威廉·詹姆斯
→ 类型: 金句
→ 引用: "行动是治愈恐惧的良药"
→ 作者: "威廉·詹姆斯"
→ 推荐模板: quote-card
```

## 内容解析函数

### parsePhoenixClawJournal(filePath)

解析 PhoenixClaw 日志文件，返回结构化数据。

**输入:**
- `filePath`: 日志文件路径

**输出:**
```typescript
{
  date: string;
  weekday: string;
  mood: string;
  energy: string;
  highlights: string[];
  moments: Array<{
    time: string;
    description: string;
    imageUrl?: string;
  }>;
  reflections: string;
  growth: string;
}
```

### parseChatSessions(dateRange)

解析聊天记录，提取关键信息。

**输入:**
- `dateRange`: 日期范围 {start: Date, end: Date}

**输出:**
```typescript
{
  period: string;
  dateRange: string;
  totalMessages: number;
  topics: string[];
  decisions: string[];
  moodTrend: Array<{date: string, mood: string}>;
  energyTrend: Array<{date: string, energy: number}>;
  keyMoments: Array<{
    time: string;
    content: string;
    type: string;
  }>;
}
```

### extractQuote(text)

从文本中提取引用内容。

**输入:**
- `text`: 原始文本

**输出:**
```typescript
{
  quote: string;
  author?: string;
  isQuote: boolean;
}
```

## 模板匹配逻辑

```typescript
function selectTemplate(contentType, content, userIntent) {
  // 用户明确指定模板
  if (userIntent.template) {
    return userIntent.template;
  }

  // 根据内容类型选择
  switch (contentType) {
    case 'single-text':
      if (content.length < 100 && extractQuote(content).isQuote) {
        return 'quote-card';
      }
      return 'quote-card'; // 默认

    case 'photo-moment':
      return 'moment-card';

    case 'phoenixclaw-journal':
      if (userIntent.style === 'social') {
        return 'social-share';
      }
      return 'daily-journal';

    case 'chat-summary':
      if (content.stats || content.timeline) {
        return 'dashboard';
      }
      return 'social-share';

    default:
      return 'quote-card';
  }
}
```

## 变量填充规则

### 文本截断

- **quote-card**: 引用内容最多 200 字，超出显示 "..."
- **moment-card**: 描述最多 150 字
- **daily-journal**: 每个 section 最多显示 5 条
- **social-share**: 标题最多 50 字，副标题最多 100 字

### Emoji 处理

- 保留原始 emoji
- 根据 mood/energy 自动添加相关 emoji
- 避免连续超过 3 个 emoji

### 日期格式化

- **标准格式**: YYYY-MM-DD
- **显示格式**: 2026年2月1日 / February 1, 2026
- **星期**: 根据用户语言显示 (周一/Monday)

### 图片 URL 处理

- 必须是公开可访问的 URL
- 支持格式: jpg, png, webp
- 建议使用 CDN 链接
- 本地图片需要先上传

## 多语言支持

### 语言检测

1. 检测用户输入语言
2. 根据语言选择字体:
   - 中文: Noto Sans SC / LXGW WenKai
   - 英文: Inter / Playfair Display
   - 日文: Noto Sans JP
   - 韩文: Noto Sans KR

### 文本方向

- 默认: LTR (从左到右)
- 阿拉伯语/希伯来语: RTL (从右到左)

## 错误处理

### 文件不存在

```
错误: 找不到 2026-02-01 的日志文件
建议: "该日期暂无日志记录，请检查日期或使用其他内容生成图片。"
```

### 内容为空

```
错误: 解析后的内容为空
建议: "未找到有效内容，请提供更多详细信息。"
```

### 图片 URL 无效

```
错误: 图片 URL 无法访问
建议: "请提供公开可访问的图片链接，或先上传图片。"
```

### references/rendering-setup.md

# 本地图片渲染配置

## 简介

OpenClaw Visual 使用本地渲染引擎将 HTML/CSS 转换为图片，无需外部 API。

支持两种渲染方案：
- **node-html-to-image** (默认): 轻量快速，基于 Puppeteer
- **Playwright** (高级): 更好的 CSS 支持，处理复杂效果

---

## 安装

### 1. 基础安装

在 skill 目录下运行：

```bash
cd skills/openclaw-visual
npm install
```

这将安装默认渲染引擎 `node-html-to-image`。

### 2. (可选) 安装 Playwright

如果你需要更好的渲染效果或处理复杂 CSS：

```bash
npm install playwright
npx playwright install chromium
```

---

## 渲染引擎对比

| 特性 | node-html-to-image | Playwright |
|-----|-------------------|------------|
| **安装大小** | ~100MB | ~150MB |
| **启动速度** | 快 (~0.5s) | 中等 (~1s) |
| **CSS 支持** | 良好 | 优秀 |
| **动画支持** | 有限 | 完整 |
| **字体渲染** | 良好 | 优秀 |
| **适用场景** | 日常快速生成 | 精美/复杂效果 |

---

## 使用方法

### 命令行调用

```bash
# 默认渲染 (node-html-to-image)
node scripts/generate-image.js \
  --template quote-card \
  --content '{"QUOTE":"Hello World","AUTHOR":"Author Name"}' \
  --output ./output.png

# 指定渲染引擎
node scripts/generate-image.js \
  --template quote-card \
  --content '{"QUOTE":"Hello World"}' \
  --renderer playwright \
  --output ./output.png

# 指定尺寸
node scripts/generate-image.js \
  --template social-share \
  --content '{"TITLE":"Hello"}' \
  --width 1200 \
  --height 630 \
  --output ./output.png
```

### 自动选择逻辑

当 `renderer` 设置为 `auto` 时：

1. **默认使用 node-html-to-image** - 快速、轻量
2. **自动切换到 Playwright** - 当用户请求包含以下关键词时：
   - 中文: "精美", "复杂", "高级", "动画", "特效"
   - 英文: "beautiful", "complex", "advanced", "animation"

---

## 配置

在 `~/.openclaw/visual/config.yaml`:

```yaml
# 渲染引擎设置
renderer: auto  # auto | nodejs | playwright

# 输出设置
output:
  path: "~/OpenClaw/Visuals/"
  format: "png"      # png | jpeg
  quality: 90        # JPEG 质量 (1-100)

# 默认模板设置
default_template: "quote-card"
default_theme: "light"
```

---

## 故障排除

### Chromium 安装失败

如果在安装 `node-html-to-image` 时 Chromium 下载失败：

```bash
# 设置镜像源
export PUPPETEER_DOWNLOAD_HOST=https://npm.taobao.org/mirrors
npm install

# 或手动安装 Chromium
npx puppeteer browsers install chrome
```

### 字体显示问题

确保系统安装了常用中文字体：

```bash
# macOS
brew install font-noto-sans-cjk

# Ubuntu/Debian
sudo apt-get install fonts-noto-cjk
```

### 权限问题 (Linux)

如果在 Linux 上遇到 sandbox 错误：

```bash
# 脚本已自动添加 --no-sandbox 参数
# 如需永久解决，可以设置环境变量:
export PUPPETEER_ARGS='--no-sandbox --disable-setuid-sandbox'
```

---

## 性能优化

### 批量生成

对于批量生成图片，建议使用 Playwright 的持久化浏览器：

```javascript
const { chromium } = require('playwright');

// 启动一次浏览器，多次使用
const browser = await chromium.launch();

for (const item of items) {
  const page = await browser.newPage();
  // ... 生成图片
  await page.close();
}

await browser.close();
```

### 内存管理

- 单张图片生成后及时关闭浏览器实例
- 大量生成时考虑分批处理
- 监控内存使用，必要时重启进程

### references/templates.md

# 模板设计规范

## 模板列表

| 模板名称 | 文件名 | 尺寸 | 适用场景 |
|---------|--------|------|---------|
| quote-card | quote-card.html | 800x800 | 金句/引用 |
| moment-card | moment-card.html | 800x1000 | 瞬间/照片 |
| daily-journal | daily-journal.html | 800x1200 | 日记手账 |
| social-share | social-share.html | 1200x630 | 社交分享 |
| dashboard | dashboard.html | 1200x800 | 数据仪表盘 |

## 模板变量规范

### quote-card (金句卡片)

**必需变量:**
- `{{QUOTE}}` - 引用内容 (纯文本)

**可选变量:**
- `{{AUTHOR}}` - 作者/来源
- `{{DATE}}` - 日期
- `{{THEME}}` - 主题色 (purple/blue/orange/green/dark)

**示例:**
```json
{
  "QUOTE": "行动是治愈恐惧的良药",
  "AUTHOR": "威廉·詹姆斯",
  "DATE": "2026-02-01",
  "THEME": "purple"
}
```

---

### moment-card (瞬间卡片)

**必需变量:**
- `{{DESCRIPTION}}` - 描述文字

**可选变量:**
- `{{IMAGE_URL}}` - 照片 URL (需公开可访问)
- `{{TIME}}` - 时间
- `{{MOOD}}` - 心情 emoji

**示例:**
```json
{
  "IMAGE_URL": "https://example.com/photo.jpg",
  "TIME": "19:30",
  "DESCRIPTION": "回家路上看到的美丽日落",
  "MOOD": "😊"
}
```

---

### daily-journal (日记手账)

**必需变量:**
- `{{DATE}}` - 日期

**可选变量:**
- `{{WEEKDAY}}` - 星期
- `{{MOOD}}` - 心情 emoji
- `{{ENERGY}}` - 能量值
- `{{HIGHLIGHTS}}` - 是否有亮点部分 (boolean)
- `{{HIGHLIGHTS_LIST}}` - 亮点列表 (array)
- `{{MOMENTS}}` - 是否有瞬间部分 (boolean)
- `{{MOMENTS_CONTENT}}` - 瞬间内容 (HTML)
- `{{REFLECTIONS}}` - 是否有反思部分 (boolean)
- `{{REFLECTIONS_CONTENT}}` - 反思内容 (HTML)
- `{{GROWTH}}` - 是否有成长部分 (boolean)
- `{{GROWTH_CONTENT}}` - 成长内容 (HTML)

**示例:**
```json
{
  "DATE": "2026-02-01",
  "WEEKDAY": "Saturday",
  "MOOD": "😊",
  "ENERGY": "high",
  "HIGHLIGHTS": true,
  "HIGHLIGHTS_LIST": [
    "修好了困扰两天的 bug",
    "拍到了美丽的日落"
  ],
  "MOMENTS": true,
  "MOMENTS_CONTENT": "...",
  "REFLECTIONS": true,
  "REFLECTIONS_CONTENT": "...",
  "GROWTH": true,
  "GROWTH_CONTENT": "..."
}
```

---

### social-share (社交分享)

**必需变量:**
- `{{TITLE}}` - 标题
- `{{HEADLINE}}` - 主标题

**可选变量:**
- `{{SUBTITLE}}` - 副标题
- `{{THEME}}` - 主题色
- `{{STATS}}` - 是否有统计 (boolean)
- `{{STATS_LIST}}` - 统计数据列表
- `{{DATE}}` - 日期

**示例:**
```json
{
  "TITLE": "今日亮点",
  "HEADLINE": "完成了重要里程碑",
  "SUBTITLE": "项目提前一周交付",
  "THEME": "blue",
  "STATS": true,
  "STATS_LIST": [
    {"ICON": "✅", "VALUE": "15", "LABEL": "任务完成"},
    {"ICON": "🎯", "VALUE": "95%", "LABEL": "效率"}
  ],
  "DATE": "2026-02-01"
}
```

---

### dashboard (数据仪表盘)

**必需变量:**
- `{{PERIOD}}` - 周期 (本周/本月)

**可选变量:**
- `{{DATE_RANGE}}` - 日期范围
- `{{STATS}}` - 是否有统计 (boolean)
- `{{STATS_LIST}}` - 统计数据列表
- `{{MOOD_DATA}}` - 是否有心情数据 (boolean)
- `{{MOOD_CHART_BARS}}` - 心情图表 HTML
- `{{ENERGY_DATA}}` - 是否有能量数据 (boolean)
- `{{ENERGY_CHART_CONTENT}}` - 能量图表 HTML
- `{{TIMELINE}}` - 是否有时间线 (boolean)
- `{{TIMELINE_EVENTS}}` - 时间线事件列表

**示例:**
```json
{
  "PERIOD": "本周",
  "DATE_RANGE": "2026-W05 (01/27 - 02/02)",
  "STATS": true,
  "STATS_LIST": [
    {"ICON": "✅", "VALUE": "15", "LABEL": "完成任务"},
    {"ICON": "📝", "VALUE": "7", "LABEL": "日记天数"},
    {"ICON": "📸", "VALUE": "12", "LABEL": "记录瞬间"}
  ],
  "MOOD_DATA": true,
  "MOOD_CHART_BARS": "...",
  "TIMELINE": true,
  "TIMELINE_EVENTS": [
    {"DATE": "Mon", "EVENT": "项目启动"},
    {"DATE": "Wed", "EVENT": "完成原型"}
  ]
}
```

## 模板选择逻辑

```
内容类型判断:
├── 单条短文本 (< 100字)
│   └── 包含引号或哲理 → quote-card
│   └── 普通文本 → quote-card (默认)
├── 单张照片 + 描述
│   └── moment-card
├── PhoenixClaw 日志
│   ├── 用户要求社交分享 → social-share
│   └── 默认 → daily-journal
├── 周/月度汇总
│   └── dashboard
└── 聊天记录总结
    ├── 有统计数据 → dashboard
    └── 无统计数据 → social-share
```

## 添加新模板

1. 在 `assets/templates/` 创建 `.html` 文件
2. 使用 Mustache 语法定义变量: `{{VARIABLE}}`
3. 条件渲染: `{{#VAR}}...{{/VAR}}`
4. 在本文档添加模板规范
5. 在 `SKILL.md` 更新模板列表
6. 更新模板选择逻辑

## 样式规范

### 配色主题

- **purple**: #667eea → #764ba2 (优雅紫)
- **blue**: #4facfe → #00f2fe (清新蓝)
- **orange**: #fa709a → #fee140 (活力橙)
- **green**: #11998e → #38ef7d (自然绿)
- **dark**: #232526 → #414345 (深邃黑)

### 字体规范

- **中文标题**: LXGW WenKai (霞鹜文楷)
- **中文正文**: Noto Sans SC
- **英文标题**: Playfair Display
- **英文正文**: Inter

### 尺寸规范

- **社交卡片**: 1200x630 (OG Image 标准)
- **方形卡片**: 800x800 (Instagram)
- **竖版卡片**: 800x1000/1200 (Story)
- **横版卡片**: 1200x800 (Twitter)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "goforu",
  "slug": "openclaw-visual",
  "displayName": "openclaw-visual",
  "latest": {
    "version": "0.0.1",
    "publishedAt": 1770824514858,
    "commit": "https://github.com/openclaw/skills/commit/d6b8e288922b3f0680964bb1252daf601e2188c9"
  },
  "history": []
}
```

### assets/css/base-styles.css

```css
/* ============================================
   OpenClaw Visual - Modern Minimal Styles
   Swiss Design / Editorial Style
   ============================================ */

/* Reset & Base */
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

/* System Font Stack - No external fonts */
body {
  font-family: system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, "PingFang SC", "Microsoft YaHei", sans-serif;
  line-height: 1.6;
  color: #1a1a1a;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}

/* Color System */
:root {
  --color-primary: #1a1a1a;
  --color-secondary: #525252;
  --color-muted: #737373;
  --color-light: #a3a3a3;
  --color-bg: #fafafa;
  --color-bg-alt: #f5f5f5;
  --color-border: #e5e5e5;
  --color-accent: #ea580c;
  --color-accent-blue: #4f46e5;
}

/* Card Base */
.card {
  position: relative;
  overflow: hidden;
  background: var(--color-bg);
}

/* SVG Icon Base */
.icon {
  display: inline-block;
  width: 1em;
  height: 1em;
  vertical-align: middle;
  stroke-width: 1.5;
  stroke-linecap: round;
  stroke-linejoin: round;
  fill: none;
  shape-rendering: geometricPrecision; /* Improve rendering quality */
}

.icon-sm { width: 20px; height: 20px; }
.icon-md { width: 24px; height: 24px; }
.icon-lg { width: 32px; height: 32px; }
.icon-xl { width: 40px; height: 40px; }

/* ============================================
   Quote Card - Editorial Typography
   ============================================ */
.quote-card {
  width: 800px;
  height: 800px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  padding: 80px 100px;
  background: var(--color-bg);
}

.quote-card.theme-dark {
  background: var(--color-primary);
  color: var(--color-bg);
}

.quote-card.theme-accent {
  background: var(--color-accent);
  color: white;
}

.quote-card.theme-blue {
  background: var(--color-accent-blue);
  color: white;
}

.quote-content {
  max-width: 600px;
}

.quote-label {
  font-size: 11px;
  font-weight: 600;
  letter-spacing: 0.2em;
  text-transform: uppercase;
  color: var(--color-muted);
  margin-bottom: 40px;
}

.theme-dark .quote-label,
.theme-accent .quote-label,
.theme-blue .quote-label {
  color: rgba(255,255,255,0.6);
}

.quote-text {
  font-size: 42px;
  font-weight: 500;
  line-height: 1.3;
  letter-spacing: -0.02em;
  margin-bottom: 48px;
}

.quote-author {
  font-size: 16px;
  color: var(--color-secondary);
  border-top: 1px solid var(--color-border);
  padding-top: 24px;
}

.theme-dark .quote-author,
.theme-accent .quote-author,
.theme-blue .quote-author {
  color: rgba(255,255,255,0.8);
  border-color: rgba(255,255,255,0.2);
}

.quote-meta {
  position: absolute;
  bottom: 60px;
  left: 100px;
  right: 100px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 12px;
  color: var(--color-light);
  letter-spacing: 0.05em;
}

.theme-dark .quote-meta,
.theme-accent .quote-meta,
.theme-blue .quote-meta {
  color: rgba(255,255,255,0.5);
}

/* ============================================
   Moment Card - Magazine Layout
   ============================================ */
.moment-card {
  width: 800px;
  height: 1000px;
  background: var(--color-bg);
  display: flex;
  flex-direction: column;
}

.moment-image-container {
  width: 100%;
  height: 65%;
  overflow: hidden;
  background: var(--color-bg-alt);
}

.moment-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.moment-content {
  flex: 1;
  padding: 40px 48px;
  display: flex;
  flex-direction: column;
}

.moment-meta {
  display: flex;
  gap: 24px;
  margin-bottom: 20px;
  font-size: 13px;
  color: var(--color-muted);
  text-transform: uppercase;
  letter-spacing: 0.08em;
}

.moment-meta-item {
  display: flex;
  align-items: center;
  gap: 6px;
}

.moment-description {
  font-size: 22px;
  line-height: 1.5;
  color: var(--color-primary);
  flex: 1;
}

.moment-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 24px;
  border-top: 1px solid var(--color-border);
  margin-top: auto;
}

.moment-tag {
  font-size: 11px;
  font-weight: 600;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--color-accent);
}

/* ============================================
   Daily Journal - Editorial Grid
   ============================================ */
.journal-card {
  width: 800px;
  min-height: 1200px;
  background: var(--color-bg);
  padding: 60px 64px;
}

.journal-header {
  display: grid;
  grid-template-columns: 1fr auto;
  gap: 40px;
  padding-bottom: 32px;
  border-bottom: 2px solid var(--color-primary);
  margin-bottom: 40px;
}

.journal-date-block {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.journal-date-day {
  font-size: 72px;
  font-weight: 700;
  line-height: 1;
  letter-spacing: -0.03em;
}

.journal-date-month-year {
  font-size: 14px;
  color: var(--color-muted);
  text-transform: uppercase;
  letter-spacing: 0.1em;
}

.journal-weekday {
  font-size: 14px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.15em;
  color: var(--color-secondary);
  text-align: right;
}

.journal-meta-grid {
  display: flex;
  gap: 32px;
  justify-content: flex-end;
}

.journal-meta-item {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 13px;
  color: var(--color-secondary);
}

.journal-section {
  margin-bottom: 40px;
}

.journal-section-title {
  display: flex;
  align-items: center;
  gap: 12px;
  font-size: 11px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.15em;
  color: var(--color-muted);
  margin-bottom: 16px;
  padding-bottom: 8px;
  border-bottom: 1px solid var(--color-border);
}

.journal-section-content {
  font-size: 16px;
  line-height: 1.7;
  color: var(--color-secondary);
}

.journal-highlights {
  list-style: none;
}

.journal-highlights li {
  position: relative;
  padding-left: 20px;
  margin-bottom: 12px;
  font-size: 17px;
  line-height: 1.6;
}

.journal-highlights li::before {
  content: "";
  position: absolute;
  left: 0;
  top: 10px;
  width: 6px;
  height: 6px;
  background: var(--color-accent);
}

.journal-footer {
  margin-top: 60px;
  padding-top: 24px;
  border-top: 1px solid var(--color-border);
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 11px;
  color: var(--color-light);
  text-transform: uppercase;
  letter-spacing: 0.1em;
}

/* ============================================
   Social Share - Swiss Style
   ============================================ */
.social-card {
  width: 1200px;
  height: 630px;
  background: var(--color-bg);
  display: grid;
  grid-template-columns: 1fr 1fr;
  padding: 0;
}

.social-card.theme-dark {
  background: var(--color-primary);
  color: var(--color-bg);
}

.social-content {
  padding: 80px 64px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}

.social-label {
  font-size: 12px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.2em;
  color: var(--color-accent);
}

.theme-dark .social-label {
  color: var(--color-accent);
}

.social-headline {
  font-size: 56px;
  font-weight: 700;
  line-height: 1.1;
  letter-spacing: -0.02em;
  margin: 24px 0;
}

.social-subtitle {
  font-size: 20px;
  line-height: 1.5;
  color: var(--color-secondary);
}

.theme-dark .social-subtitle {
  color: rgba(255,255,255,0.7);
}

.social-stats {
  display: flex;
  gap: 48px;
  margin-top: 40px;
}

.social-stat {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.social-stat-value {
  font-size: 36px;
  font-weight: 700;
  line-height: 1;
}

.social-stat-label {
  font-size: 11px;
  text-transform: uppercase;
  letter-spacing: 0.1em;
  color: var(--color-muted);
}

.theme-dark .social-stat-label {
  color: rgba(255,255,255,0.5);
}

.social-visual {
  background: var(--color-bg-alt);
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
}

.social-visual-accent {
  position: absolute;
  width: 200px;
  height: 200px;
  background: var(--color-accent);
  opacity: 0.1;
}

.social-date {
  position: absolute;
  bottom: 40px;
  right: 64px;
  font-size: 12px;
  color: var(--color-light);
  letter-spacing: 0.05em;
}

.theme-dark .social-date {
  color: rgba(255,255,255,0.4);
}

/* ============================================
   Dashboard - Data Visualization
   ============================================ */
.dashboard-card {
  width: 1200px;
  height: 800px;
  background: var(--color-bg);
  padding: 48px 56px;
  display: flex;
  flex-direction: column;
}

.dashboard-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  padding-bottom: 24px;
  border-bottom: 1px solid var(--color-border);
  margin-bottom: 32px;
}

.dashboard-title {
  display: flex;
  align-items: center;
  gap: 12px;
  font-size: 24px;
  font-weight: 600;
  letter-spacing: -0.01em;
}

.dashboard-period {
  font-size: 13px;
  color: var(--color-muted);
  text-transform: uppercase;
  letter-spacing: 0.1em;
}

.dashboard-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 24px;
  margin-bottom: 32px;
}

.dashboard-stat-card {
  padding: 24px;
  background: var(--color-bg-alt);
  border-left: 3px solid var(--color-accent);
}

.dashboard-stat-card:nth-child(2) { border-color: var(--color-accent-blue); }
.dashboard-stat-card:nth-child(3) { border-color: #16a34a; }
.dashboard-stat-card:nth-child(4) { border-color: #dc2626; }

.dashboard-stat-value {
  font-size: 36px;
  font-weight: 700;
  line-height: 1;
  margin-bottom: 8px;
}

.dashboard-stat-label {
  font-size: 12px;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--color-muted);
}

.dashboard-charts {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 32px;
  flex: 1;
}

.dashboard-chart {
  background: var(--color-bg-alt);
  padding: 24px;
}

.dashboard-chart-title {
  font-size: 11px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.12em;
  color: var(--color-muted);
  margin-bottom: 20px;
}

.dashboard-chart-content {
  height: calc(100% - 40px);
  display: flex;
  align-items: flex-end;
  gap: 12px;
}

.chart-bar {
  flex: 1;
  background: var(--color-border);
  min-height: 20px;
  position: relative;
}

.chart-bar-fill {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  background: var(--color-primary);
}

.chart-bar-label {
  position: absolute;
  bottom: -20px;
  left: 50%;
  transform: translateX(-50%);
  font-size: 10px;
  color: var(--color-light);
  text-transform: uppercase;
}

.dashboard-footer {
  margin-top: 24px;
  padding-top: 16px;
  border-top: 1px solid var(--color-border);
  display: flex;
  justify-content: space-between;
  font-size: 11px;
  color: var(--color-light);
  text-transform: uppercase;
  letter-spacing: 0.08em;
}

/* ============================================
   Article Long - Long-form Content
   ============================================ */
.article-long {
  width: 800px;
  background: var(--color-bg);
  padding: 0 0 48px 0;
}

/* Cover Image */
.article-cover {
  width: 100%;
  height: 400px;
  overflow: hidden;
  background: var(--color-bg-alt);
}

.article-cover img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

/* Header */
.article-header {
  padding: 48px 64px 32px;
  border-bottom: 1px solid var(--color-border);
}

.article-category {
  display: inline-block;
  font-size: 11px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.15em;
  color: var(--color-accent);
  margin-bottom: 20px;
  padding: 6px 12px;
  background: rgba(234, 88, 12, 0.08);
  border-radius: 2px;
}

.article-title {
  font-size: 42px;
  font-weight: 700;
  line-height: 1.2;
  letter-spacing: -0.02em;
  color: var(--color-primary);
  margin: 0 0 16px 0;
}

.article-subtitle {
  font-size: 20px;
  line-height: 1.5;
  color: var(--color-secondary);
  margin: 0 0 24px 0;
}

.article-meta {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 14px;
  color: var(--color-muted);
}

.article-author {
  font-weight: 500;
  color: var(--color-secondary);
}

.meta-separator {
  color: var(--color-light);
}

/* Content */
.article-content {
  padding: 40px 64px;
  font-size: 17px;
  line-height: 1.8;
  color: var(--color-secondary);
  white-space: pre-line;
}

.article-content p {
  margin: 0 0 24px 0;
}

.article-content p:last-child {
  margin-bottom: 0;
}

.article-content h2 {
  font-size: 28px;
  font-weight: 600;
  line-height: 1.3;
  color: var(--color-primary);
  margin: 40px 0 20px 0;
  letter-spacing: -0.01em;
}

.article-content h3 {
  font-size: 22px;
  font-weight: 600;
  line-height: 1.4;
  color: var(--color-primary);
  margin: 32px 0 16px 0;
}

.article-content blockquote {
  margin: 32px 0;
  padding: 0 0 0 24px;
  border-left: 3px solid var(--color-accent);
  font-style: italic;
  color: var(--color-secondary);
}

.article-content blockquote p {
  margin: 0;
}

.article-content ul,
.article-content ol {
  margin: 0 0 24px 0;
  padding-left: 28px;
}

.article-content li {
  margin-bottom: 8px;
}

.article-content code {
  font-family: "SF Mono", Monaco, "Cascadia Code", "Roboto Mono", Consolas, monospace;
  font-size: 14px;
  background: var(--color-bg-alt);
  padding: 2px 6px;
  border-radius: 3px;
  color: var(--color-accent);
}

.article-content pre {
  background: var(--color-bg-alt);
  padding: 20px 24px;
  border-radius: 4px;
  overflow-x: auto;
  margin: 24px 0;
}

.article-content pre code {
  background: transparent;
  padding: 0;
  color: var(--color-secondary);
}

.article-content img {
  max-width: 100%;
  height: auto;
  border-radius: 4px;
  margin: 24px 0;
}

.article-content a {
  color: var(--color-accent);
  text-decoration: none;
  border-bottom: 1px solid transparent;
  transition: border-color 0.2s;
}

.article-content a:hover {
  border-bottom-color: var(--color-accent);
}

.article-content hr {
  border: none;
  border-top: 1px solid var(--color-border);
  margin: 40px 0;
}

.article-content strong {
  font-weight: 600;
  color: var(--color-primary);
}

.article-content em {
  font-style: italic;
}

/* Tags */
.article-tags {
  padding: 0 64px;
  margin-bottom: 32px;
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.article-tag {
  font-size: 12px;
  color: var(--color-muted);
  padding: 6px 12px;
  background: var(--color-bg-alt);
  border-radius: 2px;
  transition: background 0.2s;
}

.article-tag:hover {
  background: var(--color-border);
}

/* Footer */
.article-footer {
  padding: 24px 64px 0;
  border-top: 1px solid var(--color-border);
  margin: 0 64px;
}

.article-brand {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 13px;
  color: var(--color-light);
}

/* Utility Classes */
.text-accent { color: var(--color-accent); }
.text-muted { color: var(--color-muted); }
.text-light { color: var(--color-light); }

.border-top { border-top: 1px solid var(--color-border); }
.border-bottom { border-bottom: 1px solid var(--color-border); }

.flex { display: flex; }
.flex-col { flex-direction: column; }
.items-center { align-items: center; }
.justify-between { justify-content: space-between; }
.gap-2 { gap: 8px; }
.gap-4 { gap: 16px; }
```

### assets/templates/article-long.html

```html
<!-- Article Long Template - Long-form Content -->
<!-- Size: 800px width, auto height (adaptive) -->
<!-- Usage: 长文章、博客、公众号推文 -->

<div class="card article-long">
  <!-- Cover Image -->
  {{#IMAGE_URL}}
  <div class="article-cover">
    <img src="{{IMAGE_URL}}" alt="Cover" />
  </div>
  {{/IMAGE_URL}}

  <!-- Header -->
  <div class="article-header">
    {{#CATEGORY}}
    <div class="article-category">{{CATEGORY}}</div>
    {{/CATEGORY}}

    <h1 class="article-title">{{TITLE}}</h1>

    {{#SUBTITLE}}
    <p class="article-subtitle">{{SUBTITLE}}</p>
    {{/SUBTITLE}}

    <div class="article-meta">
      {{#AUTHOR}}
      <span class="article-author">{{AUTHOR}}</span>
      {{/AUTHOR}}
      {{#DATE}}
      {{#AUTHOR}}<span class="meta-separator">·</span>{{/AUTHOR}}
      <span class="article-date">{{DATE}}</span>
      {{/DATE}}
    </div>
  </div>

  <!-- Content -->
  <div class="article-content">
    {{CONTENT}}
  </div>

  <!-- Tags -->
  {{#HAS_TAGS}}
  <div class="article-tags">
    {{#TAGS}}
    <span class="article-tag">{{.}}</span>
    {{/TAGS}}
  </div>
  {{/HAS_TAGS}}

  <!-- Footer -->
  <div class="article-footer">
    <div class="article-brand">
      <svg class="icon icon-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
        <circle cx="12" cy="12" r="10"/>
        <polyline points="12 6 12 12 16 14"/>
      </svg>
      {{#SOURCE}}
      <span>{{SOURCE}}</span>
      {{/SOURCE}}
      {{^SOURCE}}
      <span>OpenClaw</span>
      {{/SOURCE}}
    </div>
  </div>
</div>
```

### assets/templates/daily-journal.html

```html
<!-- Daily Journal Template - Editorial Grid -->
<!-- Size: 800x1200px -->
<!-- Usage: PhoenixClaw 完整日志 -->

<div class="card journal-card">
  <!-- Header -->
  <div class="journal-header">
    <div class="journal-date-block">
      <div class="journal-date-day">{{DAY}}</div>
      <div class="journal-date-month-year">{{MONTH_YEAR}}</div>
    </div>
    <div>
      <div class="journal-weekday">{{WEEKDAY}}</div>
      <div class="journal-meta-grid">
        {{#MOOD}}
        <div class="journal-meta-item">
          <svg class="icon icon-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
            <circle cx="12" cy="12" r="10"/>
            <path d="M8 14s1.5 2 4 2 4-2 4-2"/>
            <line x1="9" y1="9" x2="9.01" y2="9"/>
            <line x1="15" y1="9" x2="15.01" y2="9"/>
          </svg>
          <span>{{MOOD}}</span>
        </div>
        {{/MOOD}}
        {{#ENERGY}}
        <div class="journal-meta-item">
          <svg class="icon icon-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
            <polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/>
          </svg>
          <span>{{ENERGY}}</span>
        </div>
        {{/ENERGY}}
      </div>
    </div>
  </div>

  <!-- Highlights Section -->
  {{#HIGHLIGHTS}}
  <div class="journal-section">
    <div class="journal-section-title">
      <svg class="icon icon-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
        <polyline points="20 6 9 17 4 12"/>
      </svg>
      <span>Highlights</span>
    </div>
    <ul class="journal-section-content journal-highlights">
      {{#HIGHLIGHTS_LIST}}
      <li>{{.}}</li>
      {{/HIGHLIGHTS_LIST}}
    </ul>
  </div>
  {{/HIGHLIGHTS}}

  <!-- Moments Section -->
  {{#MOMENTS}}
  <div class="journal-section">
    <div class="journal-section-title">
      <svg class="icon icon-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
        <rect x="3" y="3" width="18" height="18" rx="2"/>
        <circle cx="8.5" cy="8.5" r="1.5"/>
        <path d="M21 15l-5-5L5 21"/>
      </svg>
      <span>Moments</span>
    </div>
    <div class="journal-section-content">
      {{MOMENTS_CONTENT}}
    </div>
  </div>
  {{/MOMENTS}}

  <!-- Reflections Section -->
  {{#REFLECTIONS}}
  <div class="journal-section">
    <div class="journal-section-title">
      <svg class="icon icon-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
        <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>
      </svg>
      <span>Reflections</span>
    </div>
    <div class="journal-section-content reflections">
      {{REFLECTIONS_CONTENT}}
    </div>
  </div>
  {{/REFLECTIONS}}

  <!-- Growth Section -->
  {{#GROWTH}}
  <div class="journal-section">
    <div class="journal-section-title">
      <svg class="icon icon-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
        <path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/>
      </svg>
      <span>Growth Notes</span>
    </div>
    <div class="journal-section-content growth">
      {{GROWTH_CONTENT}}
    </div>
  </div>
  {{/GROWTH}}

  <!-- Footer -->
  <div class="journal-footer">
    <span>Journal</span>
    <svg class="icon icon-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
      <circle cx="12" cy="12" r="10"/>
      <polyline points="12 6 12 12 16 14"/>
    </svg>
  </div>
</div>
```

### assets/templates/dashboard.html

```html
<!-- Dashboard Template - Data Visualization -->
<!-- Size: 1200x800px -->
<!-- Usage: 周/月度汇总、统计数据 -->

<div class="card dashboard-card">
  <!-- Header -->
  <div class="dashboard-header">
    <div class="dashboard-title">
      <svg class="icon icon-lg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
        <line x1="18" y1="20" x2="18" y2="10"/>
        <line x1="12" y1="20" x2="12" y2="4"/>
        <line x1="6" y1="20" x2="6" y2="14"/>
      </svg>
      <span>{{PERIOD}}总结</span>
    </div>
    <div class="dashboard-period">{{DATE_RANGE}}</div>
  </div>

  <!-- Stats Grid -->
  {{#STATS}}
  <div class="dashboard-grid">
    {{#STATS_LIST}}
    <div class="dashboard-stat-card">
      <div class="dashboard-stat-value">{{VALUE}}</div>
      <div class="dashboard-stat-label">{{LABEL}}</div>
    </div>
    {{/STATS_LIST}}
  </div>
  {{/STATS}}

  <!-- Charts Section -->
  <div class="dashboard-charts">
    {{#MOOD_DATA}}
    <div class="dashboard-chart">
      <div class="dashboard-chart-title">
        <svg class="icon icon-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" style="margin-right: 6px;">
          <circle cx="12" cy="12" r="10"/>
          <path d="M8 14s1.5 2 4 2 4-2 4-2"/>
          <line x1="9" y1="9" x2="9.01" y2="9"/>
          <line x1="15" y1="9" x2="15.01" y2="9"/>
        </svg>
        心情趋势
      </div>
      <div class="dashboard-chart-content">
        {{MOOD_CHART_BARS}}
      </div>
    </div>
    {{/MOOD_DATA}}

    {{#ENERGY_DATA}}
    <div class="dashboard-chart">
      <div class="dashboard-chart-title">
        <svg class="icon icon-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" style="margin-right: 6px;">
          <polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/>
        </svg>
        能量分布
      </div>
      <div class="dashboard-chart-content">
        {{ENERGY_CHART_CONTENT}}
      </div>
    </div>
    {{/ENERGY_DATA}}
  </div>

  <!-- Footer -->
  <div class="dashboard-footer">
    <span>Dashboard</span>
    <span>{{TIMESTAMP}}</span>
  </div>
</div>
```

### assets/templates/moment-card.html

```html
<!-- Moment Card Template - Magazine Layout -->
<!-- Size: 800x1000px -->
<!-- Usage: 单张照片 + 描述 -->

<div class="card moment-card">
  {{#IMAGE_URL}}
  <div class="moment-image-container">
    <img src="{{IMAGE_URL}}" alt="moment" class="moment-image" />
  </div>
  {{/IMAGE_URL}}
  <div class="moment-content">
    <div class="moment-meta">
      {{#TIME}}
      <div class="moment-meta-item">
        <svg class="icon icon-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
          <circle cx="12" cy="12" r="10"/>
          <polyline points="12 6 12 12 16 14"/>
        </svg>
        <span>{{TIME}}</span>
      </div>
      {{/TIME}}
      {{#LOCATION}}
      <div class="moment-meta-item">
        <svg class="icon icon-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
          <path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/>
          <circle cx="12" cy="10" r="3"/>
        </svg>
        <span>{{LOCATION}}</span>
      </div>
      {{/LOCATION}}
    </div>
    <p class="moment-description">{{DESCRIPTION}}</p>
    <div class="moment-footer">
      {{#TAG}}
      <span class="moment-tag">{{TAG}}</span>
      {{/TAG}}
      <svg class="icon icon-md" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
        <rect x="3" y="3" width="18" height="18" rx="2"/>
        <circle cx="8.5" cy="8.5" r="1.5"/>
        <path d="M21 15l-5-5L5 21"/>
      </svg>
    </div>
  </div>
</div>
```

### assets/templates/quote-card.html

```html
<!-- Quote Card Template - Modern Editorial Style -->
<!-- Size: 800x800px -->
<!-- Usage: 名言、哲理、简短感悟 -->

<div class="card quote-card theme-{{THEME}}">
  <div class="quote-content">
    <div class="quote-label">Quote</div>
    <p class="quote-text">{{QUOTE}}</p>
    {{#AUTHOR}}
    <div class="quote-author">{{AUTHOR}}</div>
    {{/AUTHOR}}
  </div>
  <div class="quote-meta">
    <span>{{#DATE}}{{DATE}}{{/DATE}}</span>
    <svg class="icon icon-md" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
      <path d="M7 17L17 7M17 7H7M17 7V17"/>
    </svg>
  </div>
</div>
```

### assets/templates/social-share.html

```html
<!-- Social Share Template - Swiss Style -->
<!-- Size: 1200x630px -->
<!-- Usage: 分享亮点/成就 -->

<div class="card social-card theme-{{THEME}}">
  <div class="social-content">
    <div>
      <div class="social-label">{{TITLE}}</div>
      <h1 class="social-headline">{{HEADLINE}}</h1>
      {{#SUBTITLE}}
      <p class="social-subtitle">{{SUBTITLE}}</p>
      {{/SUBTITLE}}
    </div>

    {{#STATS}}
    <div class="social-stats">
      {{#STATS_LIST}}
      <div class="social-stat">
        <div class="social-stat-value">{{VALUE}}</div>
        <div class="social-stat-label">{{LABEL}}</div>
      </div>
      {{/STATS_LIST}}
    </div>
    {{/STATS}}
  </div>

  <div class="social-visual">
    <div class="social-visual-accent"></div>
    <svg class="icon" style="width: 80px; height: 80px; opacity: 0.1;" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1">
      <rect x="3" y="3" width="18" height="18" rx="2"/>
      <circle cx="8.5" cy="8.5" r="1.5"/>
      <path d="M21 15l-5-5L5 21"/>
    </svg>
    {{#DATE}}
    <div class="social-date">{{DATE}}</div>
    {{/DATE}}
  </div>
</div>
```

### package.json

```json
{
  "name": "openclaw-visual",
  "version": "0.0.1",
  "description": "Generate beautiful images from OpenClaw content",
  "main": "scripts/generate-image.js",
  "scripts": {
    "generate": "node scripts/generate-image.js"
  },
  "dependencies": {
    "node-html-to-image": "^5.0.0"
  },
  "optionalDependencies": {
    "playwright": "^1.58.2"
  },
  "keywords": [
    "openclaw",
    "skill",
    "image-generation",
    "html-to-image"
  ],
  "license": "MIT"
}
```

### scripts/generate-image.js

```javascript
#!/usr/bin/env node

/**
 * OpenClaw Visual - Image Generation Script
 *
 * Supports two rendering engines:
 * 1. node-html-to-image (default) - Lightweight, fast
 * 2. playwright (advanced) - Better CSS support for complex designs
 *
 * Usage:
 *   node generate-image.js --template quote-card --content '{"QUOTE":"Hello"}' --output ./image.png
 *   node generate-image.js --template quote-card --content '{"QUOTE":"Hello"}' --renderer playwright --output ./image.png
 */

const fs = require('fs');
const path = require('path');

// Parse command line arguments
function parseArgs() {
  const args = process.argv.slice(2);
  const options = {
    template: 'quote-card',
    content: '{}',
    output: './output.png',
    renderer: 'auto', // auto | nodejs | playwright
    width: null,  // null means use template-specific defaults
    height: null  // null means use template-specific defaults
  };

  for (let i = 0; i < args.length; i += 2) {
    const key = args[i].replace('--', '');
    const value = args[i + 1];
    if (key === 'width' || key === 'height') {
      options[key] = parseInt(value, 10);
    } else {
      options[key] = value;
    }
  }

  return options;
}

// Read template file
function readTemplate(templateName) {
  const templatePath = path.join(__dirname, '..', 'assets', 'templates', `${templateName}.html`);
  if (!fs.existsSync(templatePath)) {
    throw new Error(`Template not found: ${templateName}`);
  }
  return fs.readFileSync(templatePath, 'utf-8');
}

// Read CSS file
function readCSS() {
  const cssPath = path.join(__dirname, '..', 'assets', 'css', 'base-styles.css');
  if (!fs.existsSync(cssPath)) {
    return '';
  }
  return fs.readFileSync(cssPath, 'utf-8');
}

// Simple Mustache-style template rendering with array and inverted conditional support
function renderTemplate(template, data) {
  let result = template;

  // Process blocks recursively until no more changes
  let changed;
  do {
    changed = false;

    // Handle {{^key}}...{{/key}} blocks (inverted conditionals - show if falsy or empty array)
    result = result.replace(/\{\{\^([\w.]+)\}\}([\s\S]*?)\{\{\/\1\}\}/g, (match, key, content) => {
      const value = data[key];
      const shouldShow = !value || (Array.isArray(value) && value.length === 0);
      if (shouldShow) {
        changed = true;
        // Process nested blocks in the content
        return renderTemplate(content, data);
      } else {
        changed = true;
        return '';
      }
    });

    // Handle {{#key}}...{{/key}} blocks (conditionals and arrays)
    result = result.replace(/\{\{#([\w.]+)\}\}([\s\S]*?)\{\{\/\1\}\}/g, (match, key, content) => {
      const value = data[key];

      // If value doesn't exist, return empty
      if (!value) return '';

      changed = true;

      // If value is an array, iterate over it
      if (Array.isArray(value)) {
        return value.map(item => {
          if (typeof item === 'object' && item !== null) {
            // For object arrays, render with object properties
            return renderTemplate(content, item);
          } else {
            // For primitive arrays, replace {{.}} with the item
            return renderTemplate(content, { '.': item, ...data });
          }
        }).join('');
      }

      // For boolean/objects, just render the content once
      if (typeof value === 'object' && value !== null) {
        return renderTemplate(content, value);
      }

      // For truthy primitives, render content
      return renderTemplate(content, data);
    });
  } while (changed);

  // Handle {{key}} and {{.}} variables
  result = result.replace(/\{\{([\w.]+)\}\}/g, (match, key) => {
    return data[key] !== undefined ? data[key] : '';
  });

  return result;
}

// Build full HTML document
function buildHTML(bodyContent, css) {
  return `<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <style>
    ${css}
    body { margin: 0; }
  </style>
</head>
<body>
  ${bodyContent}
</body>
</html>`;
}

// Generate image using node-html-to-image
async function generateWithNodeHtmlToImage(html, outputPath, width, height) {
  const isAutoHeight = height === 'auto' || height === null || height === undefined;

  // Adaptive height requires Playwright (node-html-to-image doesn't support fullPage)
  if (isAutoHeight) {
    console.error('Adaptive height detected, switching to Playwright renderer...');
    return generateWithPlaywright(html, outputPath, width, height);
  }

  const nodeHtmlToImage = require('node-html-to-image');

  await nodeHtmlToImage({
    output: outputPath,
    html: html,
    puppeteerArgs: {
      args: ['--no-sandbox', '--disable-setuid-sandbox'],
      defaultViewport: {
        width,
        height,
        deviceScaleFactor: 2 // Retina quality
      }
    }
  });

  return outputPath;
}

// Generate image using Playwright
async function generateWithPlaywright(html, outputPath, width, height) {
  const { chromium } = require('playwright');

  const browser = await chromium.launch({
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  try {
    const page = await browser.newPage();

    // Check if adaptive height is needed
    const isAutoHeight = height === 'auto' || height === null || height === undefined;

    // Set viewport - use a large height for auto mode to ensure content renders
    await page.setViewportSize({
      width,
      height: isAutoHeight ? 2000 : height
    });

    await page.setContent(html, { waitUntil: 'networkidle' });

    // Wait for fonts to load
    await page.waitForTimeout(500);

    const screenshotOptions = {
      path: outputPath,
      type: 'png',
      scale: 'device'
    };
    if (isAutoHeight) {
      const card = await page.$('.card');
      if (card) {
        await card.screenshot(screenshotOptions);
      } else {
        console.warn('Card element not found; falling back to viewport screenshot.');
        await page.screenshot(screenshotOptions);
      }
    } else {
      await page.screenshot(screenshotOptions);
    }

    return outputPath;
  } finally {
    await browser.close();
  }
}

// Determine which renderer to use
function selectRenderer(requestedRenderer, userIntent) {
  // If explicitly specified, use that
  if (requestedRenderer === 'nodejs') return 'nodejs';
  if (requestedRenderer === 'playwright') return 'playwright';

  // Auto-detect based on user intent
  if (userIntent) {
    const keywords = ['精美', '复杂', '高级', '动画', '特效', 'beautiful', 'complex', 'advanced', 'animation'];
    const intent = JSON.stringify(userIntent).toLowerCase();
    if (keywords.some(k => intent.includes(k))) {
      return 'playwright';
    }
  }

  // Default to nodejs for speed
  return 'nodejs';
}

// Get template dimensions
function getTemplateDimensions(templateName) {
  const dimensions = {
    'quote-card': { width: 800, height: 800 },
    'moment-card': { width: 800, height: 1000 },
    'daily-journal': { width: 800, height: 1200 },
    'social-share': { width: 1200, height: 630 },
    'dashboard': { width: 1200, height: 800 },
    'article-long': { width: 800, height: 'auto' }  // Adaptive height for long articles
  };
  return dimensions[templateName] || { width: 800, height: 800 };
}

// Main function
async function main() {
  try {
    const options = parseArgs();
    console.error('Options:', JSON.stringify(options, null, 2));

    // Parse content JSON
    let contentData;
    try {
      contentData = JSON.parse(options.content);
    } catch (e) {
      console.error('Error parsing content JSON:', e.message);
      contentData = {};
    }

    // Read template and CSS
    const templateBody = readTemplate(options.template);
    const css = readCSS();

    // Render template with data
    const renderedBody = renderTemplate(templateBody, contentData);
    const fullHTML = buildHTML(renderedBody, css);

    // Determine renderer
    const renderer = selectRenderer(options.renderer, contentData);
    console.error(`Using renderer: ${renderer}`);

    // Get dimensions
    const dims = getTemplateDimensions(options.template);
    const width = options.width || dims.width;
    const height = options.height || dims.height;

    // Generate image
    let outputPath;
    if (renderer === 'playwright') {
      outputPath = await generateWithPlaywright(fullHTML, options.output, width, height);
    } else {
      outputPath = await generateWithNodeHtmlToImage(fullHTML, options.output, width, height);
    }

    // Output result as JSON for OpenClaw to parse
    const result = {
      success: true,
      outputPath: path.resolve(outputPath),
      renderer: renderer,
      template: options.template,
      dimensions: { width, height }
    };

    console.log(JSON.stringify(result, null, 2));
    process.exit(0);

  } catch (error) {
    const result = {
      success: false,
      error: error.message,
      stack: error.stack
    };
    console.error(JSON.stringify(result, null, 2));
    process.exit(1);
  }
}

// Run if called directly
if (require.main === module) {
  main();
}

// Export for use as module
module.exports = {
  generateWithNodeHtmlToImage,
  generateWithPlaywright,
  renderTemplate,
  buildHTML
};
```

