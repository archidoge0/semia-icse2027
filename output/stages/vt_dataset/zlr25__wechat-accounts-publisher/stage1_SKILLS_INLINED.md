---
name: wechat-publisher
description: 自动化微信公众号文章发布，通过 API 创建和管理文章草稿，支持封面图和正文图片自动上传。用于：发布文章到公众号、创建内容草稿、自动化内容工作流、或设置定时发布系统。
---

# 微信公众号发布器

自动化工具，支持通过 API 发布文章到微信公众号。提供 Python 和 Node.js 两种实现，包含自动 Access Token 管理、多账号支持、封面图和正文图片自动上传、图片 URL 替换和草稿创建功能。

## 快速开始

### 前置要求

用户需要：
- 微信公众号（已认证的订阅号或服务号）
- 微信开发者ID（AppID）和开发者密码（AppSecret），在基本配置中获取
- Python 3.x（Python版本）或 Node.js（Node.js版本）
- 在微信后台启用功能：access_token、草稿、素材权限

### 配置指南

当用户请求发布到微信时，引导他们完成：

1. **创建配置文件**：复制 `config.example.json` 为 `config.json`
2. **填写凭证**：编辑 `config.json` 填入 AppID 和 AppSecret
3. **安装依赖**：
   - Python: `pip install httpx`
   - Node.js: `npm install axios form-data`（Node.js 版需要 form-data）
4. **测试连接**：用示例内容运行脚本

### 获取 AppID 和 AppSecret

引导用户：
1. 登录：https://mp.weixin.qq.com
2. 导航：开发 → 基本配置
3. 复制：开发者ID (AppID) 和 开发者密码 (AppSecret)

## 使用模式

### 常见用户请求

**直接发布**：
- "将这篇文章发布到我的公众号"
- "为这个内容创建草稿"
- "发布这篇文章，使用这张封面图"
- "这篇文章里有本地图片，帮我上传并替换"

**定时发布**：
- "下周一上午9点发布这个文章"（创建草稿，用户稍后手动发送）
- "每周五早上发布文章"（使用 OpenClaw cron 任务触发脚本）

**内容格式化**：
- "将这篇 markdown 文章格式化后发布到微信"
- "将这篇博客转换为微信格式并创建草稿"
- "上传这张图片作为封面，正文里的图片也要上传"

**图片处理**：
- "帮我上传这几张图片到公众号"
- "文章里的本地图片自动替换成微信 URL"

### 正文图片自动上传

**智能检测：**

脚本会自动扫描 HTML 内容中的 `<img>` 标签：

- **本地路径**：自动上传并替换为微信素材 URL
- **外部 URL**：跳过上传，保持原样

**示例 HTML：**
```html
<section class="article-content">
  <p>这是第一段内容。</p>
  <img src="./images/photo1.jpg" />    <!-- ✅ 会自动上传 -->
  <p>第二段内容...</p>
  <img src="https://example.com/pic.png" />  <!-- ⏭️ 跳过，已是 URL -->
  <img src="local.png" />               <!-- ✅ 会自动上传 -->
</section>
```

**执行后自动变成：**
```html
<section class="article-content">
  <p>这是第一段内容。</p>
  <img src="https://mmbiz.qpic.cn/xxx1/..." />
  <p>第二段内容...</p>
  <img src="https://example.com/pic.png" />
  <img src="https://mmbiz.qpic.cn/xxx2/..." />
</section>
```

### 执行方式

**方法 1：直接执行脚本（带正文图片）**

Python（推荐）：
```bash
# 正文图片自动从 images/ 目录上传
python publish_article.py "标题" "<HTML内容>" \
  --from-file \
  --thumb cover.jpg \
  --content-dir ./images
```

Python（简单方式）：
```bash
# 当前目录下的图片会被自动上传
python publish_article.py "标题" "<img src='photo1.jpg' /><p>内容</p>"
```

Node.js（推荐）：
```bash
node publish_article.js "标题" "article.html" \
  --from-file \
  --thumb cover.jpg \
  --content-dir ./images
```

Node.js（简单方式）：
```bash
node publish_article.js "标题" "<img src='photo1.jpg' /><p>内容</p>"
```

**方法 2：通过 OpenClaw Cron**

创建 cron 任务触发脚本执行：
```bash
python scripts/publish_article.py "定时文章" "<HTML内容>" \
  --config config.json \
  --thumb cover.jpg \
  --content-dir ./images
```

**方法 3：先生成，再发布**

1. 使用 AI 生成文章内容（可包含本地图片路径）
2. 格式化为微信支持的 HTML
3. 执行发布脚本，自动处理所有图片

## 脚本参考

主要发布脚本位于 `scripts/`：

- **publish_article.py**: Python 实现，使用 httpx，支持命令行参数
- **publish_article.js**: Node.js 实现，使用 axios + form-data
- **config.example.json**: 配置模板
- **README.md**: 详细的设置和使用说明

**选择版本的考虑：**
- 如果用户偏好 Python 生态或已有 Python 环境，使用 Python 版
- 如果用户偏好 JavaScript 生态或已配置 Node.js，使用 Node.js 版

## 配置文件格式

config.json 支持多个微信公众号账号：

```json
{
  "wechat": {
    "defaultAccount": "account1",
    "accounts": {
      "account1": {
        "name": "账号名称",
        "appId": "wx1234567890abcdef",
        "appSecret": "your_app_secret",
        "type": "subscription",
        "enabled": true
      },
      "account2": { ... }
    },
    "apiBaseUrl": "https://api.weixin.qq.com",
    "tokenCacheDir": "./.tokens"
  }
}
```

**关键字段：**
- `appId`: 微信 App ID
- `appSecret`: 微信 App Secret（注意安全保管）
- `type`: "subscription"（订阅号）或 "service"（服务号）
- `enabled`: true/false 启用或禁用账号

## 图片上传支持

### 封面图
- **格式**：JPG、JPEG、PNG
- **大小限制**：不超过 64MB
- **建议尺寸**：900 × 383 像素（2.35:1 比例）
- **用途**：文章列表显示的封面

### 正文图片
- **格式**：JPG、JPEG、PNG、BMP、GIF
- **大小限制**：不超过 2MB（单张）
- **用途**：嵌入在文章内容中
- **自动处理**：脚本自动上传并替换为微信素材 URL

### 使用方式

**1. 封面图单独设置：**
```bash
python publish_article.py "标题" "内容" --thumb cover.jpg
```

**2. 正文图片自动上传：**
只需在 HTML 中使用本地路径，脚本自动处理：
```html
<p>段落</p>
<img src="./img/photo.jpg" />
```

**3. 文字内容 + 多张图片：**
```html
<h1>我的文章</h1>
<p>开头内容...</p>
<img src="header.jpg" />
<p>中间内容...</p>
<img src="diagram.png" />
<p>结尾内容...</p>
<img src="footer.jpg" />
```

### 图片路径说明

**相对路径**（推荐）：
- 默认从当前目录查找
- 可通过 `--content-dir` 指定基础目录
- 示例：`<img src="photo.jpg" />`、`<img src="./images/pic.png" />`

**绝对路径**：
- 直接使用完整路径
- 示例：`<img src="/Users/name/Pictures/photo.jpg" />`

**外部 URL**：
- 不上传，保持原样
- 示例：`<img src="https://example.com/img.jpg" />`

## 文章内容格式

微信需要特定的 HTML 格式：

**基本结构：**
```html
<section class="article-content">
  <p>段落内容...</p>
  <h2>章节标题</h2>
  <p>更多内容...</p>
  <img src="local-img.jpg" />
</section>
```

**重要要求：**
- 使用 `<section class="article-content">` 包裹内容
- 只使用闭合标签（不要使用 `<br/>` 这样的自闭合标签）
- 推荐使用 HTTPS 图片链接
- 避免复杂 CSS（微信有限制）
- 正文图片会自动处理，无需手动上传

## 故障排除

**常见错误和解决方案：**

| 错误码 | 原因 | 解决方案 |
|--------|------|----------|
| 40001 | AppID/AppSecret 无效 | 检查 config.json 中的凭证 |
| 40004 | 不支持的媒体类型 | 检查图片格式，封面图只支持 JPG/PNG，正文支持 JPG/PNG/BMP/GIF |
| 40005 | 不支持的文件类型 | 确认上传的是图片文件 |
| 40164 | IP 未在白名单中 | 将服务器 IP 添加到微信白名单 |
| 41005 | 媒体文件为空 | 检查图片文件是否损坏 |
| 45009 | API 调用频率超限 | 等待或降低频率 |
| Token 过期 | 缓存问题 | 删除 .tokens/ 文件夹重试 |
| 图片上传失败 | 文件过大 | 封面图<64MB，正文图<2MB |
| 图片路径不存在 | 找不到文件 | 检查路径是否正确，使用 `--content-dir` 指定目录 |

**调试提示：**
1. 检查配置文件存在且是有效 JSON 格式
2. 验证网络连接
3. 确保凭证格式正确（无多余空格）
4. 检查微信后台 API 权限是否启用
5. 验证图片文件存在且格式正确
6. 确认图片大小不超过限制
7. 使用相对路径时检查 `--content-dir` 设置

## 安全注意事项

**重要安全实践：**

1. **保护 AppSecret**：永远不要在脚本中硬编码，始终使用配置文件
2. **Git 忽略**：将 config.json 添加到 .gitignore
3. **Token 缓存**：为 `.tokens/` 目录设置安全权限
4. **用户责任**：明确告知用户凭证安全的重要性
5. **图片安全**：上传的图片会保存到公众号素材库，注意隐私
6. **备份数据**：重要图片请备份，微信素材库有容量限制

## 与 OpenClaw 集成

**集成选项：**

1. **一次性发布**：用户请求发布，执行一次脚本
2. **定时发布**：使用 `cron` 工具安排定期文章发布
3. **工作流集成**：结合文章生成技能实现端到端自动化
4. **消息通知**：发布后通过 `message` 工具发送成功/失败通知
5. **批量处理**：批量上传图片，批量创建草稿

**每周定时发布的 Cron 任务示例：**

```json
{
  "name": "每周微信文章",
  "schedule": {
    "kind": "cron",
    "expr": "0 9 * * 5",
    "tz": "Asia/Shanghai"
  },
  "payload": {
    "kind": "systemEvent",
    "text": "trigger_wechat_publish"
  }
}
```

当收到系统事件时，Agent 会执行发布脚本。

## 功能特性

**当前支持：**
- ✅ 通过 API 创建文章草稿
- ✅ 管理带缓存的 Access Token
- ✅ 支持多个微信公众号账号
- ✅ 上传封面图片到素材库
- ✅ **自动上传正文图片并替换 URL**
- ✅ 智能检测本地图片和外部 URL
- ✅ 自动图片格式和大小验证
- ✅ 支持封面图 JPG/JPEG/PNG（最大 64MB）
- ✅ 支持正文图 JPG/JPEG/PNG/BMP/GIF（最大 2MB）

**未来扩展：**
后续版本可考虑添加：
- 视频素材上传支持
- 图片库管理（查询、删除）
- 文章草稿管理（编辑、删除）
- 图片 CDN 加速

## [Additional Markdown]

### scripts/README.md

# 微信公众号文章发布脚本

支持 Python 和 Node.js 两种版本，支持封面图和正文图片自动上传。

## 功能

- 自动获取和缓存 Access Token
- 创建图文草稿到微信公众号
- 上传封面图片到素材库
- **自动上传正文图片并替换 URL**
- 智能检测本地图片和外部 URL
- 支持多账号配置
- 自动生成文章摘要
- 图片格式和大小验证

## 安装依赖

### Python 版
```bash
pip install httpx
```

### Node.js 版
```bash
npm install axios form-data
```

## 配置

1. 复制配置模板：
```bash
cp config.example.json config.json
```

2. 编辑 `config.json`，填写你的公众号信息：
```json
{
  "wechat": {
    "defaultAccount": "default",
    "accounts": {
      "default": {
        "name": "我的公众号",
        "appId": "your_app_id_here",
        "appSecret": "your_app_secret_here",
        "type": "subscription",
        "enabled": true
      }
    },
    "apiBaseUrl": "https://api.weixin.qq.com",
    "tokenCacheDir": "./.tokens"
  }
}
```

**获取 AppID 和 AppSecret：**
- 登录 https://mp.weixin.qq.com
- 开发 → 基本配置 → 开发者ID

## 正文图片自动上传

### 工作原理

脚本会自动扫描 HTML 内容中的 `<img src="...">` 标签：

1. **检测类型**：判断是本地路径还是外部 URL
2. **自动上传**：本地图片上传到微信素材库
3. **URL 替换**：将本地路径替换为微信素材 URL
4. **保留原样**：外部 URL 不处理，直接使用

### 使用示例

**原始 HTML (article.html)：**
```html
<section class="article-content">
  <h1>我的文章</h1>
  <p>段落内容...</p>
  <img src="./images/cover.jpg" />      <!-- ✅ 自动上传 -->
  <p>更多内容...</p>
  <img src="diagram.png" />               <!-- ✅ 自动上传 -->
  <img src="https://example.com/pic.png" />  <!-- ⏭️ 保持原样 -->
</section>
```

**执行命令：**
```bash
python publish_article.py "我的文章" article.html \
  --from-file \
  --content-dir ./images \
  --thumb cover.jpg
```

**处理后的 HTML：**
```html
<section class="article-content">
  <h1>我的文章</h1>
  <p>段落内容...</p>
  <img src="https://mmbiz.qpic.cn/mmbiz_jpg/xxx1/..." />
  <p>更多内容...</p>
  <img src="https://mmbiz.qpic.cn/mmbiz_jpg/xxx2/..." />
  <img src="https://example.com/pic.png" />
</section>
```

### 图片路径说明

**相对路径**（推荐）：
```html
<img src="photo.jpg" />              <!-- 当前目录 -->
<img src="./images/pic.png" />       <!-- 相对于当前目录 -->
```

**使用 `--content-dir` 指定基础目录：**
```bash
python publish_article.py "标题" content.html \
  --from-file \
  --content-dir /path/to/images
```

**绝对路径：**
```html
<img src="/Users/name/Pictures/photo.jpg" />
```

**外部 URL（不会上传）：**
```html
<img src="https://example.com/img.jpg" />
```

## 使用方法

### Python 版

**简单方式（当前目录图片）：**
```bash
python publish_article.py "文章标题" "<HTML内容>"
```

**带封面图（当前目录图片）：**
```bash
python publish_article.py "文章标题" "<HTML内容>" --thumb cover.jpg
```

**从文件读取（推荐）：**
```bash
python publish_article.py "文章标题" article.html --from-file
```

**完整示例（封面图 + 正文图）：**
```bash
python publish_article.py "我的文章" article.html \
  --from-file \
  --thumb cover.jpg \
  --content-dir ./images
```

**查看帮助：**
```bash
python publish_article.py --help
```

### Node.js 版

**简单方式（当前目录图片）：**
```bash
node publish_article.js "文章标题" "<HTML内容>"
```

**带封面图（当前目录图片）：**
```bash
node publish_article.js "文章标题" "<HTML内容>" --thumb cover.jpg
```

**从文件读取（推荐）：**
```bash
node publish_article.js "文章标题" article.html --from-file
```

**完整示例（封面图 + 正文图）：**
```bash
node publish_article.js "我的文章" article.html \
  --from-file \
  --thumb cover.jpg \
  --content-dir ./images
```

**查看帮助：**
```bash
node publish_article.js --help
```

### 参数说明

| 参数 | 说明 | 必填 |
|------|------|------|
| `标题` | 文章标题 | ✅ |
| `HTML内容\|文件` | HTML内容字符串或文件路径 | ✅ |
| `--from-file` | 从文件读取内容 | ❌ |
| `--config` | 配置文件路径（默认 config.json） | ❌ |
| `--thumb` | 封面图片路径 | ❌ |
| `--content-dir` | 正文图片的基础目录（默认当前目录） | ❌ |

## 图片上传支持

### 封面图
- **格式**：JPG、JPEG、PNG
- **大小限制**：不超过 64MB
- **建议尺寸**：900 × 383 像素（2.35:1 比例）
- **用途**：文章列表显示的封面

### 正文图片
- **格式**：JPG、JPEG、PNG、BMP、GIF
- **大小限制**：不超过 2MB（单张）
- **用途**：嵌入在文章内容中
- **处理方式**：自动上传并替换 URL

### 图片要求对照表

| 类型 | 格式 | 大小限制 | 用途 |
|------|------|----------|------|
| 封面图 | JPG, PNG | 64MB | 文章封面 |
| 正文图 | JPG, PNG, BMP, GIF | 2MB | 文章内嵌 |

## 程序化使用

### Python

**上传封面图：**
```python
import asyncio
from publish_article import WeChatAPI

async def upload_thumb():
    api = WeChatAPI("config.json")
    result = await api.upload_image("cover.jpg", is_thumb=True)
    # result: { 'media_id': 'xxx', 'url': '...' }
    print(f"media_id: {result['media_id']}")

asyncio.run(upload_thumb())
```

**上传正文图：**
```python
async def upload_content_image():
    api = WeChatAPI("config.json")
    result = await api.upload_image("photo.jpg", is_thumb=False)
    # result: { 'media_id': 'xxx', 'url': 'https://...' }
    print(f"URL: {result['url']}")

asyncio.run(upload_content_image())
```

**处理内容中所有图片：**
```python
async def process_content():
    api = WeChatAPI("config.json")
    html = '<p>内容</p><img src="photo1.jpg" /><img src="photo2.jpg" />'

    processed_content, uploaded = await api.process_content_images(
        html,
        base_dir='./images'
    )

    print(f"上传了 {len(uploaded)} 张图片")
    return processed_content

asyncio.run(process_content())
```

**完整发布流程：**
```python
async def publish_with_images():
    api = WeChatAPI("config.json")

    # 1. 上传封面
    thumb_result = await api.upload_image("cover.jpg", is_thumb=True)

    # 2. 处理内容
    content = '<img src="photo1.jpg" /><p>正文</p>'
    processed_content, _ = await api.process_content_images(content, base_dir='./images')

    # 3. 创建草稿
    media_id = await api.create_draft("标题", processed_content, thumb_result['media_id'])
    print(f"草稿 ID: {media_id}")

asyncio.run(publish_with_images())
```

### Node.js

**上传封面图：**
```javascript
const { WeChatAPI } = require('./publish_article.js');

async function uploadThumb() {
  const api = new WeChatAPI('config.json');
  const result = await api.uploadImage('cover.jpg', true);
  // result: { media_id: 'xxx', url: '...' }
  console.log(`media_id: ${result.media_id}`);
}

uploadThumb();
```

**上传正文图：**
```javascript
async function uploadContentImage() {
  const api = new WeChatAPI('config.json');
  const result = await api.uploadImage('photo.jpg', false);
  // result: { media_id: 'xxx', url: 'https://...' }
  console.log(`URL: ${result.url}`);
}

uploadContentImage();
```

**处理内容中所有图片：**
```javascript
async function processContent() {
  const api = new WeChatAPI('config.json');
  const html = '<p>内容</p><img src="photo1.jpg" /><img src="photo2.jpg" />';

  const { content: processedContent, uploadedImages } = await api.processContentImages(
    html,
    './images'
  );

  console.log(`上传了 ${Object.keys(uploadedImages).length} 张图片`);
  return processedContent;
}

processContent();
```

**完整发布流程：**
```javascript
async function publishWithImages() {
  const api = new WeChatAPI('config.json');

  // 1. 上传封面
  const thumbResult = await api.uploadImage('cover.jpg', true);

  // 2. 处理内容
  const content = '<img src="photo1.jpg" /><p>正文</p>';
  const { content: processedContent } = await api.processContentImages(content, './images');

  // 3. 创建草稿
  const mediaId = await api.createDraft('标题', processedContent, thumbResult.media_id);
  console.log(`草稿 ID: ${mediaId}`);
}

publishWithImages();
```

## 文章格式

文章内容应为微信支持的 HTML 格式，例如：

```html
<section class="article-content">
  <p>这是段落内容。</p>
  <h2>二级标题</h2>
  <p>更多内容...</p>
  <img src="本地图片.jpg" />           <!-- 会自动上传 -->
  <img src="https://example.com/img.jpg" />  <!-- 保持原样 -->
</section>
```

**重要提示：**
- 使用 `<section class="article-content">` 包裹全文
- 只使用闭合标签，避免自闭合标签如 `<br/>`
- 推荐使用 HTTPS 图片链接
- 避免复杂 CSS（微信有限制）
- 本地图片路径会自动处理

## 注意事项

1. 确保公众号类型支持草稿接口（认证订阅号/服务号）
2. AppSecret 要保密，不要提交到代码仓库
3. Access Token 会自动缓存到 `.tokens/` 目录（可配置）
4. 草稿创建后需要登录公众号后台进行编辑和群发
5. 上传的图片会保存到公众号素材库，可在素材管理中查看
6. 正文图片单张不超过 2MB，封面图不超过 64MB
7. 相对路径默认从当前目录查找，使用 `--content-dir` 指定其他目录

## 错误处理

常见错误：

| 错误码 | 原因 | 解决方案 |
|--------|------|----------|
| 40001 | AppID 或 AppSecret 错误 | 检查配置文件中的凭证 |
| 40004 | 不支持的媒体类型 | 检查图片格式 |
| 40164 | IP 不在白名单中 | 在公众号后台添加服务器 IP |
| 41005 | 媒体文件为空 | 检查图片文件是否损坏 |
| 45009 | 接口调用超过限制 | 等待或降低频率 |
| 图片太大 | 超过大小限制 | 压缩图片（正文<2MB，封面<64MB） |
| 图片找不到 | 路径错误 | 检查路径或使用 `--content-dir` 指定目录 |

## 多账号支持

配置文件支持多个账号：

```json
{
  "wechat": {
    "defaultAccount": "account1",
    "accounts": {
      "account1": { ... },
      "account2": { ... }
    }
  }
}
```

通过修改 `defaultAccount` 切换使用的账号。

## 技术说明

### API 端点
- **获取 Token**: `GET /cgi-bin/token`
- **上传素材**: `POST /cgi-bin/material/add_material`
  - `type=thumb`: 封面图
  - `type=image`: 正文图片
- **创建草稿**: `POST /cgi-bin/draft/add`

### 图片上传流程
1. 扫描 HTML 中的 `<img>` 标签
2. 检测 src 属性是否为本地路径
3. 上传到微信素材库（获得 media_id 和 url）
4. 替换原 src 为新的 URL
5. 外部 URL 保持不变

### Token 缓存
- **机制**：Token 有效期内缓存，提前 5 分钟自动刷新
- **位置**：`.tokens/token_cache.json`
- **作用**：减少 API 调用次数，避免频率限制

## 示例流程

### 完整的发布示例

```bash
# 1. 准备文件结构
# .
# ├── article.html      # 文章内容
# ├── cover.jpg         # 封面图
# └── images/
#     ├── photo1.jpg    # 正文图片1
#     ├── photo2.jpg    # 正文图片2
#     └── diagram.png   # 正文图片3

# 2. 执行发布命令
python publish_article.py \
  "我的第一篇微信公众号文章" \
  article.html \
  --from-file \
  --thumb cover.jpg \
  --content-dir ./images

# 3. 查看结果
# 显示成功后，登录 https://mp.weixin.qq.com 查看草稿
```

### 文章示例 HTML (article.html)

```html
<section class="article-content">
  <h1>Python 自动化发布</h1>
  <p>这是一篇关于自动化发布的文章。</p>

  <h2>第一章：简介</h2>
  <p>这里介绍自动化发布的基本概念。</p>
  <img src="images/diagram.png" />

  <h2>第二章：实践</h2>
  <p>让我们看看实际操作。</p>
  <img src="images/screenshot1.jpg" />
  <p>更多细节...</p>
  <img src="images/screenshot2.jpg" />

  <h2>总结</h2>
  <p>自动化发布大大提高了效率。</p>
</section>
```

### 输出示例

```
🚀 开始发布公众号文章...

✅ 找到配置文件: config.json
📱 使用账号: 我的公众号

📝 文章标题: 我的第一篇微信公众号文章
📊 文章长度: 456 字符

📷 处理封面图片...
📤 正在上传封面图: cover.jpg (156.23KB)
✅ 封面图上传成功
   URL: https://mmbiz.qpic.cn/mmbiz_jpg/xxx/...

📷 检测到 3 张图片，开始处理...

📤 正在上传正文图片: diagram.png (89.45KB)
✅ 正文图片上传成功
   URL: https://mmbiz.qpic.cn/mmbiz_png/yyy/...
  [1] diagram.png - 已替换为微信 URL

📤 正在上传正文图片: screenshot1.jpg (234.12KB)
✅ 正文图片上传成功
   URL: https://mmbiz.qpic.cn/mmbiz_jpg/zzz/...
  [2] screenshot1.jpg - 已替换为微信 URL

📤 正在上传正文图片: screenshot2.jpg (198.67KB)
✅ 正文图片上传成功
   URL: https://mmbiz.qpic.cn/mmbiz_jpg/www/...
  [3] screenshot2.jpg - 已替换为微信 URL

✓ 图片处理完成，成功上传 3 张

✅ Access Token 获取成功
✅ 草稿创建成功！
   草稿 ID: MediaId_xxx
   上传封面: 是
   上传正文图: 3 张
   请登录微信公众号后台查看: https://mp.weixin.qq.com/
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "zlr25",
  "slug": "wechat-accounts-publisher",
  "displayName": "Wechat AutoPublish",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771674906679,
    "commit": "https://github.com/openclaw/skills/commit/ef464a9664586732e052cc3fc6758ca1e83fa3d3"
  },
  "history": []
}
```

### scripts/config.example.json

```json
{
  "wechat": {
    "defaultAccount": "default",
    "accounts": {
      "default": {
        "name": "我的公众号",
        "appId": "your_app_id_here",
        "appSecret": "your_app_secret_here",
        "type": "subscription",
        "enabled": true
      }
    },
    "apiBaseUrl": "https://api.weixin.qq.com",
    "tokenCacheDir": "./.tokens"
  }
}
```

### scripts/publish_article.js

```javascript
#!/usr/bin/env node

/**
 * 发布文章到微信公众号
 */

const axios = require('axios');
const fs = require('fs');
const path = require('path');
const FormData = require('form-data');

// 微信 API 客户端
class WeChatAPI {
  constructor(configPath = 'config.json') {
    this.configPath = configPath;
    this.config = this.loadConfig();
    this.accessToken = null;
    this.tokenExpiry = 0;
  }

  loadConfig() {
    const configFiles = [
      this.configPath,
      './config.json',
      '../config.json'
    ];

    let config = null;

    for (const file of configFiles) {
      try {
        if (fs.existsSync(file)) {
          console.log(`✅ 找到配置文件: ${file}`);
          config = JSON.parse(fs.readFileSync(file, 'utf8'));
          break;
        }
      } catch (e) {
        // 继续尝试下一个
      }
    }

    if (!config) {
      console.log('\n❌ 未找到配置文件！');
      console.log('💡 请创建 config.json 文件并填写 AppID 和 AppSecret\n');
      console.log('配置文件示例：');
      console.log('  - config.json (脚本所在目录)\n');
      process.exit(1);
    }

    // 兼容旧版配置
    if (!config.wechat?.accounts && config.wechat?.appId) {
      console.log('⚠️  检测到旧版配置格式');
      const oldConfig = config.wechat;
      config.wechat = {
        defaultAccount: 'default',
        accounts: {
          default: {
            name: '默认账号',
            appId: oldConfig.appId,
            appSecret: oldConfig.appSecret,
            type: 'subscription',
            enabled: true
          }
        },
        apiBaseUrl: oldConfig.apiBaseUrl || 'https://api.weixin.qq.com',
        tokenCacheDir: oldConfig.tokenCacheDir || './.tokens'
      };
    }

    return config;
  }

  getAccountConfig() {
    const wechatConfig = this.config.wechat || {};
    const defaultAccount = wechatConfig.defaultAccount || 'default';
    const accounts = wechatConfig.accounts || {};

    if (!accounts[defaultAccount]) {
      throw new Error(`默认账号 ${defaultAccount} 不存在`);
    }

    return accounts[defaultAccount];
  }

  async getAccessToken() {
    // 检查缓存
    if (this.accessToken && Date.now() < this.tokenExpiry) {
      return this.accessToken;
    }

    // 从文件加载
    const account = this.getAccountConfig();
    const cacheDir = this.config.wechat?.tokenCacheDir || './.tokens';
    const cacheFile = `${cacheDir}/token_cache.json`;

    try {
      if (fs.existsSync(cacheFile)) {
        const cache = JSON.parse(fs.readFileSync(cacheFile, 'utf8'));
        // 提前 5 分钟刷新
        if (Date.now() < cache.expires_at - 5 * 60 * 1000) {
          this.accessToken = cache.access_token;
          this.tokenExpiry = cache.expires_at;
          return this.accessToken;
        }
      }
    } catch (e) {
      console.log(`⚠️  加载 token 缓存失败: ${e.message}`);
    }

    // 从微信服务器获取
    const apiBaseUrl = this.config.wechat?.apiBaseUrl || 'https://api.weixin.qq.com';
    const url = `${apiBaseUrl}/cgi-bin/token`;
    const params = {
      grant_type: 'client_credential',
      appid: account.appId,
      secret: account.appSecret
    };

    const response = await axios.get(url, { params });
    const data = response.data;

    if (data.errcode) {
      throw new Error(`获取 Access Token 失败: ${data.errcode} - ${data.errmsg}`);
    }

    this.accessToken = data.access_token;
    this.tokenExpiry = Date.now() + data.expires_in * 1000;

    // 保存缓存
    fs.mkdirSync(cacheDir, { recursive: true });
    fs.writeFileSync(cacheFile, JSON.stringify({
      access_token: this.accessToken,
      expires_at: this.tokenExpiry
    }, null, 2));

    console.log(`✅ Access Token 获取成功`);
    return this.accessToken;
  }

  async uploadImage(imagePath, isThumb = false) {
    /**
     * 上传图片素材
     *
     * @param {string} imagePath - 图片文件路径
     * @param {boolean} isThumb - true=封面图(type=thumb), false=正文图片(type=image)
     * @returns {Promise<{media_id: string, url: string}>}
     */
    const accessToken = await this.getAccessToken();
    const apiBaseUrl = this.config.wechat?.apiBaseUrl || 'https://api.weixin.qq.com';
    const imageType = isThumb ? 'thumb' : 'image';
    const url = `${apiBaseUrl}/cgi-bin/material/add_material?access_token=${accessToken}&type=${imageType}`;

    if (!fs.existsSync(imagePath)) {
      throw new Error(`图片文件不存在: ${imagePath}`);
    }

    // 检查文件大小
    const fileStats = fs.statSync(imagePath);
    const fileSize = fileStats.size;
    const sizeLimit = isThumb ? 64 * 1024 * 1024 : 2 * 1024 * 1024; // 封面64MB，正文2MB
    if (fileSize > sizeLimit) {
      const sizeMB = sizeLimit / 1024 / 1024;
      throw new Error(`图片大小超过 ${sizeMB}MB 限制: ${(fileSize / 1024 / 1024).toFixed(2)}MB`);
    }

    // 检查文件格式
    const allowedExtensions = ['.jpg', '.jpeg', '.png', '.bmp', '.gif'];
    if (isThumb) {
      // 封面图只支持 JPG、PNG
      allowedExtensions.length = 0;
      allowedExtensions.push('.jpg', '.jpeg', '.png');
    }
    const fileExt = path.extname(imagePath).toLowerCase();
    if (!allowedExtensions.includes(fileExt)) {
      throw new Error(`不支持的图片格式: ${fileExt}，支持的格式: ${allowedExtensions.join(', ')}`);
    }

    const imageTypeName = isThumb ? '封面图' : '正文图片';
    console.log(`📤 正在上传${imageTypeName}: ${path.basename(imagePath)} (${(fileSize / 1024).toFixed(2)}KB)`);

    const formData = new FormData();
    const fileStream = fs.createReadStream(imagePath);
    formData.append('media', fileStream);

    const response = await axios.post(url, formData, {
      headers: formData.getHeaders(),
      maxContentLength: Infinity,
      maxBodyLength: Infinity
    });

    const data = response.data;

    if (data.errcode && data.errcode !== 0) {
      throw new Error(`上传${imageTypeName}失败: ${data.errcode} - ${data.errmsg}`);
    }

    console.log(`✅ ${imageTypeName}上传成功`);
    if (data.url) {
      console.log(`   URL: ${data.url}`);
    }

    return {
      media_id: data.media_id,
      url: data.url || ''
    };
  }

  async processContentImages(content, baseDir = '.') {
    /**
     * 处理内容中的本地图片，上传到微信并替换 src
     *
     * @param {string} content - HTML 内容
     * @param {string} baseDir - 图片路径的基础目录
     * @returns {Promise<{content: string, uploadedImages: Object}>}
     */
    const imgPattern = /<img[^>]*src=["']([^"']+)["'][^>]*>/gi;
    const matches = [];
    let match;

    while ((match = imgPattern.exec(content)) !== null) {
      matches.push(match[1]);
    }

    if (matches.length === 0) {
      console.log('✓ 未检测到本地图片，跳过上传\n');
      return { content, uploadedImages: {} };
    }

    console.log(`\n📷 检测到 ${matches.length} 张图片，开始处理...\n`);

    const uploadedImages = {};
    let processedContent = content;

    let imageCounter = 1;
    for (const src of matches) {
      // 跳过已经是 URL 的图片（http/https 开头）
      if (src.startsWith('http://') || src.startsWith('https://')) {
        console.log(`  [${imageCounter}] ${src.substring(0, 50)}... - 已是 URL，跳过`);
        imageCounter++;
        continue;
      }

      // 解析图片路径
      const imagePath = path.isAbsolute(src) ? src : path.join(baseDir, src);

      try {
        // 上传图片
        const result = await this.uploadImage(imagePath, false);

        // 替换 src
        if (result.url) {
          const oldSrcRegex = new RegExp(`src=["'](${src.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')})["']`, 'g');
          processedContent = processedContent.replace(oldSrcRegex, `src="${result.url}"`);

          uploadedImages[path.basename(src)] = result;
          console.log(`  [${imageCounter}] ${path.basename(src)} - 已替换为微信 URL`);
        } else {
          console.log(`  [${imageCounter}] ${path.basename(src)} - ⚠️ 未返回 URL，保留原始路径`);
        }
      } catch (e) {
        console.log(`  [${imageCounter}] ${path.basename(src)} - ❌ 上传失败: ${e.message}`);
      }

      imageCounter++;
    }

    console.log(`\n✓ 图片处理完成，成功上传 ${Object.keys(uploadedImages).length} 张\n`);
    return { content: processedContent, uploadedImages };
  }

  async createDraft(title, content, thumbMediaId = '') {
    const accessToken = await this.getAccessToken();
    const apiBaseUrl = this.config.wechat?.apiBaseUrl || 'https://api.weixin.qq.com';
    const url = `${apiBaseUrl}/cgi-bin/draft/add?access_token=${accessToken}`;

    // 生成摘要
    const plainText = content.replace(/<[^>]+>/g, '');
    const digest = plainText.substring(0, 120).trim();

    const article = {
      title,
      author: '作者',
      digest,
      content,
      content_source_url: '',
      thumb_media_id: thumbMediaId,
      need_open_comment: 1,
      only_fans_can_comment: 0,
      show_cover_pic: thumbMediaId ? 1 : 0
    };

    const response = await axios.post(url, { articles: [article] });
    const data = response.data;

    if (data.errcode !== undefined && data.errcode !== 0 && !data.media_id) {
      throw new Error(`创建草稿失败: ${data.errcode} - ${data.errmsg}`);
    }

    return data.media_id;
  }
}

// 主函数
async function main(title, content, configPath = 'config.json', thumbImagePath = '', contentBaseDir = '.') {
  console.log('🚀 开始发布公众号文章...\n');

  try {
    const api = new WeChatAPI(configPath);

    // 显示当前账号
    const account = api.getAccountConfig();
    console.log(`📱 使用账号: ${account.name}\n`);

    console.log(`📝 文章标题: ${title}`);
    console.log(`📊 文章长度: ${content.length} 字符\n`);

    // 上传封面图片
    let thumbMediaId = '';
    if (thumbImagePath) {
      console.log('📷 处理封面图片...');
      const thumbResult = await api.uploadImage(thumbImagePath, true);
      thumbMediaId = thumbResult.media_id;
      console.log('');
    }

    // 处理正文图片
    const { content: processedContent, uploadedImages } = await api.processContentImages(content, contentBaseDir);

    // 创建草稿
    const mediaId = await api.createDraft(title, processedContent, thumbMediaId);

    console.log(`✅ 草稿创建成功！`);
    console.log(`   草稿 ID: ${mediaId}`);
    console.log(`   上传封面: ${thumbMediaId ? '是' : '否'}`);
    console.log(`   上传正文图: ${Object.keys(uploadedImages).length} 张`);
    console.log(`   请登录微信公众号后台查看: https://mp.weixin.qq.com/\n`);

    return mediaId;

  } catch (error) {
    console.error(`\n❌ 发布失败: ${error.message}\n`);
    if (error.response) {
      console.error(`错误详情: ${JSON.stringify(error.response.data, null, 2)}\n`);
    }
    console.log('💡 提示:');
    console.log('   1. 检查 AppID 和 AppSecret 是否正确');
    console.log('   2. 确认公众号类型（订阅号/服务号）');
    console.log('   3. 检查 IP 白名单配置');
    console.log('   4. 检查图片文件是否有效\n');
    process.exit(1);
  }
}

// 命令行启动
if (require.main === module) {
  const args = process.argv.slice(2);

  if (args.length < 2 || args.includes('--help') || args.includes('-h')) {
    console.log('用法: node publish_article.js <标题> <HTML内容|文件路径> [选项]');
    console.log('');
    console.log('选项:');
    console.log('  --config <path>      配置文件路径 (默认: config.json)');
    console.log('  --thumb <path>       封面图片路径');
    console.log('  --content-dir <dir>  正文图片的基础目录 (默认: 当前目录)');
    console.log('  --from-file          从文件读取内容');
    console.log('');
    console.log('示例:');
    console.log('  node publish_article.js "标题" "<p>内容</p>"');
    console.log('  node publish_article.js "标题" "article.html" --from-file --thumb cover.jpg');
    console.log('  node publish_article.js "标题" content.html --from-file --content-dir ./images');
    process.exit(1);
  }

  const options = {
    title: args[0],
    content: args[1],
    config: 'config.json',
    thumb: '',
    contentDir: '.',
    fromFile: false
  };

  // 解析选项
  for (let i = 2; i < args.length; i++) {
    if (args[i] === '--config' && args[i + 1]) {
      options.config = args[i + 1];
      i++;
    } else if (args[i] === '--thumb' && args[i + 1]) {
      options.thumb = args[i + 1];
      i++;
    } else if (args[i] === '--content-dir' && args[i + 1]) {
      options.contentDir = args[i + 1];
      i++;
    } else if (args[i] === '--from-file') {
      options.fromFile = true;
    }
  }

  // 如果是从文件读取
  let content = options.content;
  if (options.fromFile) {
    content = fs.readFileSync(options.content, 'utf8');
  }

  main(options.title, content, options.config, options.thumb, options.contentDir);
}

module.exports = { WeChatAPI, main };
```

### scripts/publish_article.py

```python
#!/usr/bin/env python3
"""发布文章到微信公众号"""

import sys
import os
import json
import asyncio
import httpx
import time
import re
from typing import Optional

# 微信 API 客户端
class WeChatAPI:
    def __init__(self, config_path='config.json'):
        self.config = self._load_config(config_path)
        self.access_token = None
        self.token_expiry = 0

    def _load_config(self, config_path):
        """加载配置文件"""
        if not os.path.exists(config_path):
            raise FileNotFoundError(
                f"配置文件 {config_path} 不存在！\n"
                f"请创建配置文件并填写 AppID 和 AppSecret"
            )

        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)

        # 兼容旧版配置
        if 'accounts' not in config.get('wechat', {}):
            print("⚠️  检测到旧版配置格式")
            wechat_config = config['wechat']
            app_id = wechat_config['appId']
            app_secret = wechat_config['appSecret']

            config['wechat'] = {
                'defaultAccount': 'default',
                'accounts': {
                    'default': {
                        'name': '默认账号',
                        'appId': app_id,
                        'appSecret': app_secret,
                        'type': 'subscription',
                        'enabled': True
                    }
                },
                'apiBaseUrl': wechat_config.get('apiBaseUrl', 'https://api.weixin.qq.com'),
                'tokenCacheDir': './.tokens'
            }

        return config

    def _get_account_config(self):
        """获取当前账号配置"""
        wechat_config = self.config.get('wechat', {})
        default_account = wechat_config.get('defaultAccount', 'default')
        accounts = wechat_config.get('accounts', {})

        if default_account not in accounts:
            raise ValueError(f"默认账号 {default_account} 不存在")

        return accounts[default_account], wechat_config.get('apiBaseUrl', 'https://api.weixin.qq.com')

    async def get_access_token(self) -> str:
        """获取 Access Token（带缓存）"""
        # 检查缓存
        if self.access_token and time.time() < self.token_expiry:
            return self.access_token

        # 从文件加载
        account_config = self._get_account_config()[0]
        cache_dir = self.config['wechat'].get('tokenCacheDir', './.tokens')
        cache_file = os.path.join(cache_dir, f"token_cache.json")

        if os.path.exists(cache_file):
            try:
                with open(cache_file, 'r') as f:
                    cache = json.load(f)
                    # 提前 5 分钟刷新
                    if time.time() < cache['expires_at'] - 300:
                        self.access_token = cache['access_token']
                        self.token_expiry = cache['expires_at']
                        return self.access_token
            except Exception as e:
                print(f"⚠️  加载 token 缓存失败: {e}")

        # 从微信服务器获取
        account, base_url = self._get_account_config()
        url = f"{base_url}/cgi-bin/token"
        params = {
            'grant_type': 'client_credential',
            'appid': account['appId'],
            'secret': account['appSecret']
        }

        async with httpx.AsyncClient(timeout=30) as client:
            response = await client.get(url, params=params)
            result = response.json()

        if 'errcode' in result:
            raise Exception(f"获取 Access Token 失败: {result['errcode']} - {result['errmsg']}")

        self.access_token = result['access_token']
        self.token_expiry = time.time() + result['expires_in']

        # 保存缓存
        os.makedirs(cache_dir, exist_ok=True)
        with open(cache_file, 'w') as f:
            json.dump({
                'access_token': self.access_token,
                'expires_at': self.token_expiry
            }, f)

        print(f"✅ Access Token 获取成功")
        return self.access_token

    async def upload_image(self, image_path: str, is_thumb: bool = False) -> dict:
        """
        上传图片素材

        Args:
            image_path: 图片文件路径
            is_thumb: True=封面图(type=thumb), False=正文图片(type=image)

        Returns:
            dict: { 'media_id': 'xxx', 'url': 'https://...' }
        """
        access_token = await self.get_access_token()
        base_url = self._get_account_config()[1]
        image_type = 'thumb' if is_thumb else 'image'
        url = f"{base_url}/cgi-bin/material/add_material?access_token={access_token}&type={image_type}"

        if not os.path.exists(image_path):
            raise FileNotFoundError(f"图片文件不存在: {image_path}")

        # 检查文件大小
        file_size = os.path.getsize(image_path)
        size_limit = 64 * 1024 * 1024 if is_thumb else 2 * 1024 * 1024  # 封面64MB，正文2MB
        if file_size > size_limit:
            size_mb = size_limit / 1024 / 1024
            raise Exception(f"图片大小超过 {size_mb}MB 限制: {file_size / 1024 / 1024:.2f}MB")

        # 检查文件格式
        allowed_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.gif']
        if is_thumb:
            # 封面图只支持 JPG、PNG
            allowed_extensions = ['.jpg', '.jpeg', '.png']
        file_ext = os.path.splitext(image_path)[1].lower()
        if file_ext not in allowed_extensions:
            raise Exception(f"不支持的图片格式: {file_ext}，支持的格式: {', '.join(allowed_extensions)}")

        image_type_name = "封面图" if is_thumb else "正文图片"
        print(f"📤 正在上传{image_type_name}: {os.path.basename(image_path)} ({file_size / 1024:.2f}KB)")

        async with httpx.AsyncClient(timeout=60) as client:
            with open(image_path, 'rb') as f:
                # 根据扩展名确定 MIME 类型
                mime_type = 'image/jpeg' if file_ext in ['.jpg', '.jpeg'] else 'image/png'
                files = {
                    'media': (os.path.basename(image_path), f, mime_type)
                }
                response = await client.post(url, files=files)
                result = response.json()

        if 'errcode' in result and result['errcode'] != 0:
            raise Exception(f"上传{image_type_name}失败: {result['errcode']} - {result['errmsg']}")

        media_info = {
            'media_id': result['media_id'],
            'url': result.get('url', '')
        }

        print(f"✅ {image_type_name}上传成功")
        if result.get('url'):
            print(f"   URL: {result['url']}")
        return media_info

    async def process_content_images(self, content: str, base_dir: str = '.') -> tuple[str, dict]:
        """
        处理内容中的本地图片，上传到微信并替换 src

        Args:
            content: HTML 内容
            base_dir: 图片路径的基础目录，默认为当前目录

        Returns:
            tuple: (处理后的 HTML 内容, 上传的图片信息映射)
        """
        # 查找所有 img 标签的 src 属性
        img_pattern = r'<img[^>]*src=["\']([^"\']+)["\'][^>]*>'
        matches = re.findall(img_pattern, content, re.IGNORECASE)

        if not matches:
            print("✓ 未检测到本地图片，跳过上传")
            return content, {}

        print(f"\n📷 检测到 {len(matches)} 张图片，开始处理...\n")

        uploaded_images = {}
        processed_content = content

        image_counter = 1
        for src in matches:
            # 跳过已经是 URL 的图片（http/https 开头）
            if src.startswith(('http://', 'https://')):
                print(f"  [{image_counter}] {src} - 已是 URL，跳过")
                image_counter += 1
                continue

            # 解析图片路径
            if os.path.isabs(src):
                image_path = src
            else:
                image_path = os.path.join(base_dir, src)

            try:
                # 上传图片
                result = await self.upload_image(image_path, is_thumb=False)

                # 替换 src（支持双引号和单引号）
                if result.get('url'):
                    # 替换双引号格式的 src="..."
                    processed_content = processed_content.replace(f'src="{src}"', f'src="{result["url"]}"')
                    # 替换单引号格式的 src='...'
                    processed_content = processed_content.replace(f"src='{src}'", f"src='{result['url']}'")

                    uploaded_images[os.path.basename(src)] = result
                    print(f"  [{image_counter}] {os.path.basename(src)} - 已替换为微信 URL")
                else:
                    print(f"  [{image_counter}] {os.path.basename(src)} - ⚠️ 未返回 URL，保留原始路径")

            except Exception as e:
                print(f"  [{image_counter}] {os.path.basename(src)} - ❌ 上传失败: {e}")

            image_counter += 1

        print(f"\n✓ 图片处理完成，成功上传 {len(uploaded_images)} 张\n")
        return processed_content, uploaded_images

    async def create_draft(self, title: str, content: str, thumb_media_id: str = "") -> str:
        """创建草稿"""
        access_token = await self.get_access_token()
        base_url = self._get_account_config()[1]
        url = f"{base_url}/cgi-bin/draft/add?access_token={access_token}"

        # 生成摘要（去掉 HTML 标签，取前 120 字符）
        plain_text = re.sub(r'<[^>]+>', '', content)
        digest = plain_text[:120].strip()

        article = {
            'title': title,
            'author': '作者',
            'digest': digest,
            'content': content,
            'content_source_url': '',
            'thumb_media_id': thumb_media_id,
            'need_open_comment': 1,
            'only_fans_can_comment': 0,
            'show_cover_pic': 1 if thumb_media_id else 0
        }

        async with httpx.AsyncClient(timeout=30) as client:
            response = await client.post(url, json={'articles': [article]})
            result = response.json()

        if 'errcode' in result and result['errcode'] != 0:
            raise Exception(f"创建草稿失败: {result['errcode']} - {result['errmsg']}")

        return result['media_id']


async def main(title: str, content: str, config_path: str = 'config.json', thumb_image_path: str = "", content_base_dir: str = "."):
    """主函数"""
    print("🚀 开始发布公众号文章...\n")

    try:
        api = WeChatAPI(config_path)

        # 显示当前账号
        account, _ = api._get_account_config()
        print(f"📱 使用账号: {account['name']}\n")

        print(f"📝 文章标题: {title}")
        print(f"📊 文章长度: {len(content)} 字符\n")

        # 上传封面图片
        thumb_media_id = ""
        if thumb_image_path:
            print("📷 处理封面图片...")
            thumb_result = await api.upload_image(thumb_image_path, is_thumb=True)
            thumb_media_id = thumb_result['media_id']
            print()

        # 处理正文图片
        processed_content, uploaded_images = await api.process_content_images(content, content_base_dir)

        # 创建草稿
        media_id = await api.create_draft(title, processed_content, thumb_media_id)

        print(f"✅ 草稿创建成功！")
        print(f"   草稿 ID: {media_id}")
        print(f"   上传封面: {'是' if thumb_media_id else '否'}")
        print(f"   上传正文图: {len(uploaded_images)} 张")
        print(f"   请登录微信公众号后台查看: https://mp.weixin.qq.com/\n")

        return media_id

    except FileNotFoundError as e:
        print(f"\n❌ {e}\n")
        print("💡 提示:")
        print("   1. 请确保已创建 config.json 配置文件")
        print("   2. 参考 config.example.json 模板\n")
        sys.exit(1)

    except Exception as e:
        print(f"\n❌ 发布失败: {e}\n")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description='发布文章到微信公众号')
    parser.add_argument('title', help='文章标题')
    parser.add_argument('content', help='HTML内容或HTML文件路径')
    parser.add_argument('--config', default='config.json', help='配置文件路径 (默认: config.json)')
    parser.add_argument('--thumb', help='封面图片路径')
    parser.add_argument('--content-dir', default='.', help='正文图片的基础目录 (默认: 当前目录)')
    parser.add_argument('--from-file', action='store_true', help='从文件读取内容')

    args = parser.parse_args()

    # 如果是从文件读取
    if args.from_file:
        with open(args.content, 'r', encoding='utf-8') as f:
            content = f.read()
    else:
        content = args.content

    asyncio.run(main(args.title, content, args.config, args.thumb, args.content_dir))
```

