---
name: jimeng-ai
description: 基于火山引擎即梦AI的文生图/文生视频能力，支持通过文本描述生成图片和视频。
---

# 即梦AI 文生图/文生视频 Skill

基于火山引擎即梦AI的文生图和文生视频能力，支持通过文本描述生成图片和视频。

## 功能特性

- **执行过程存储**：使用 MD5(提示词) 作为文件夹名保存任务状态
- **异步查询**：支持断点续传，避免重复提交相同任务
- **Base64 图片处理**：直接从 API 响应中解码并保存图片
- 支持即梦AI文生图（v3.0 / v3.1 / v4.0）
- 支持即梦AI文生视频（v3.0 1080P）
- 可配置宽高比、生成数量、自定义尺寸

## 所需环境变量

| 变量名 | 是否必需 | 说明 |
|--------|----------|------|
| `VOLCENGINE_AK` | **必需** | 火山引擎 Access Key |
| `VOLCENGINE_SK` | 条件必需 | 火山引擎 Secret Key（永久凭证必需） |
| `VOLCENGINE_TOKEN` | 可选 | 安全令牌（临时凭证 STS 必需） |

> **注意**：使用临时凭证（AKTP 开头）时，可以只使用 AK + Token，不需要 SK。

### 配置示例

```bash
export VOLCENGINE_AK="your-access-key"
export VOLCENGINE_SK="your-secret-key"

# 如果使用临时凭证(STS)，还需要设置 Token
export VOLCENGINE_TOKEN="your-security-token"
```

获取方式：
1. 登录 [火山引擎控制台](https://console.volcengine.com/)
2. 进入"访问控制" -> "密钥管理"
3. 创建或查看已有访问密钥

## 安装依赖

```bash
cd ~/.openclaw/workspace/skills/jimeng-ai
npm install
```

## 工作流程

### 首次执行（新任务）

使用新提示词运行时，脚本将：
1. 向 API 提交任务
2. 使用 `md5(提示词)` 作为文件夹名创建目录
3. 保存 `param.json`、`response.json` 和 `taskId.txt`
4. 输出：`"任务已提交，TaskId: xxx"`

```bash
$ npx ts-node scripts/text2image.ts "一只可爱的猫咪"
任务已提交，TaskId: 1234567890
```

### 后续执行（异步查询）

使用相同提示词运行将查询已有任务：
1. 如果图片已存在 → 立即返回图片路径
2. 如果任务未完成 → 输出：`"任务未完成，TaskId: xxx"`
3. 如果任务已完成 → 从 `binary_data_base64` 解码并保存图片

```bash
$ npx ts-node scripts/text2image.ts "一只可爱的猫咪"
任务未完成，TaskId: 1234567890

# 或者任务完成时：
$ npx ts-node scripts/text2image.ts "一只可爱的猫咪"
任务已完成，图片保存路径：
  - ./output/<md5_hash>/1.jpg
  - ./output/<md5_hash>/2.jpg
```

## 使用方法

### 基础用法

```bash
npx ts-node scripts/text2image.ts "一只可爱的猫咪"
```

### 完整参数

```bash
npx ts-node scripts/text2image.ts "提示词" \
  --version v40 \
  --ratio 16:9 \
  --count 2
```

### 参数说明

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `prompt` | 图片生成提示词（必填） | - |
| `--version` | API版本: `v30`, `v31`, `v40` | `v31` |
| `--ratio` | 宽高比: `1:1`, `9:16`, `16:9`, `3:4`, `4:3`, `2:3`, `3:2`, `1:2`, `2:1` | `16:9` |
| `--count` | 生成数量 1-4 | `1` |
| `--width` | 指定宽度（可选） | - |
| `--height` | 指定高度（可选） | - |
| `--size` | 指定面积（可选，如 4194304 表示 2048x2048） | - |
| `--seed` | 随机种子（可选） | - |
| `--output` | 图片输出目录 | `./output` |
| `--debug` | 调试模式 | `false` |
| `--no-download` | 不下载图片，只返回URL | `false` |

## 输出格式

### 任务已提交（首次运行）

```json
{
  "success": true,
  "submitted": true,
  "prompt": "一只可爱的猫咪",
  "version": "v40",
  "ratio": "1:1",
  "count": 1,
  "taskId": "1234567890",
  "folder": "./output/<md5_hash>",
  "message": "任务已提交，请稍后使用相同提示词查询结果"
}
```

### 任务已完成

```json
{
  "success": true,
  "prompt": "一只可爱的猫咪",
  "version": "v40",
  "ratio": "1:1",
  "count": 1,
  "taskId": "1234567890",
  "images": [
    "./output/<md5_hash>/1.jpg",
    "./output/<md5_hash>/2.jpg"
  ],
  "outputDir": "./output/<md5_hash>"
}
```

### 任务未完成

```json
{
  "success": true,
  "prompt": "一只可爱的猫咪",
  "version": "v40",
  "ratio": "1:1",
  "count": 1,
  "taskId": "1234567890",
  "folder": "./output/<md5_hash>",
  "message": "任务未完成，请稍后使用相同提示词查询结果"
}
```

### 错误响应

```json
{
  "success": false,
  "error": {
    "code": "MISSING_CREDENTIALS",
    "message": "请设置环境变量 VOLCENGINE_AK 和 VOLCENGINE_SK"
  }
}
```

## 文件夹结构

```
output/
└── <md5(prompt)>/           # md5哈希作为文件夹名
    ├── param.json           # 请求参数
    ├── response.json        # API提交响应
    ├── taskId.txt           # 任务ID
    └── 1.jpg, 2.jpg, ...    # 生成的图片
```

## 示例

### 生成风景画

```bash
npx ts-node scripts/text2image.ts "山水风景画，水墨风格" --version v40 --ratio 16:9
```

### 生成科幻城市

```bash
npx ts-node scripts/text2image.ts "未来科幻城市，霓虹灯光，赛博朋克风格" --version v40 --ratio 16:9 --count 2
```

### 指定尺寸生成

```bash
npx ts-node scripts/text2image.ts "抽象艺术" --width 2048 --height 1152
```

### 自定义输出目录

```bash
npx ts-node scripts/text2image.ts "一只可爱的猫咪" --output ~/Pictures/jimeng
```

## 版本说明

- **v30**: 即梦3.0 基础版本
- **v31**: 即梦3.1 改进版本
- **v40**: 即梦4.0 最新版本（推荐）

## 文生视频使用方法

### 基础用法

```bash
npx ts-node scripts/text2video.ts "一只可爱的猫咪在草地上奔跑"
```

### 完整参数

```bash
npx ts-node scripts/text2video.ts "提示词" \
  --ratio 9:16 \
  --duration 5 \
  --fps 24
```

### 参数说明

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `prompt` | 视频生成提示词（必填） | - |
| `--ratio` | 宽高比: `16:9`, `4:3`, `1:1`, `3:4`, `9:16`, `21:9` | `9:16` |
| `--duration` | 视频时长: `5` 或 `10` 秒 | `5` |
| `--fps` | 帧率: `24` 或 `30` | `24` |
| `--output` | 视频输出目录 | `./output` |
| `--wait` | 等待任务完成 | `false` |
| `--debug` | 调试模式 | `false` |
| `--no-download` | 不下载视频，只返回URL | `false` |

### 视频输出格式

#### 任务已提交

```json
{
  "success": true,
  "submitted": true,
  "prompt": "元宵节灯笼",
  "ratio": "9:16",
  "duration": 5,
  "fps": 24,
  "taskId": "1234567890",
  "folder": "./output/video/<md5_hash>",
  "message": "任务已提交，请稍后使用相同提示词查询结果"
}
```

#### 任务已完成

```json
{
  "success": true,
  "prompt": "元宵节灯笼",
  "ratio": "9:16",
  "duration": 5,
  "fps": 24,
  "taskId": "1234567890",
  "videoUrl": "https://...",
  "data": {}
}
```

#### 任务未完成

```json
{
  "success": true,
  "pending": true,
  "prompt": "元宵节灯笼",
  "ratio": "9:16",
  "duration": 5,
  "fps": 24,
  "taskId": "1234567890",
  "status": "in_queue",
  "message": "任务处理中，请稍后使用相同提示词查询结果"
}
```
### 视频文件夹结构

```
output/video/
└── <md5(prompt)>/           # md5哈希作为文件夹名
    ├── param.json           # 请求参数
    ├── response.json        # API提交响应
    ├── taskId.txt           # 任务ID
    └── video.mp4            # 生成的视频
```

## 参考文档

- [火山引擎即梦AI文生图文档](https://www.volcengine.com/docs/85621/1820192)
- [火山引擎即梦AI文生视频文档](https://www.volcengine.com/docs/85621/1792702)

## [Additional Markdown]

### README.md

# Jimeng AI - Text to Image & Video

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A TypeScript CLI tool for generating images and videos from text prompts using ByteDance's VolcEngine Jimeng AI API.

## Features

- **Text-to-image generation**: Jimeng AI image generation (v3.0 / v3.1 / v4.0)
- **Text-to-video generation**: Jimeng AI video generation (v3.0 1080P)
- **Task persistence**: Tasks are stored using MD5 hash of the prompt as folder name
- **Async query**: Resume and query existing tasks without re-submission
- **Base64 image handling**: Images saved directly from API response
- Configurable aspect ratios, image count, and custom dimensions
- AWS Signature V4 compatible authentication
- Supports both permanent credentials (AK/SK) and temporary credentials (STS Token)
- Structured JSON output for easy integration

## Tech Stack

- **TypeScript** + **Node.js**
- **axios** — HTTP client
- **crypto** (Node.js built-in) — AWS Signature V4 signing
- **ts-node** — Direct TypeScript execution

## Quick Start

### 1. Install dependencies

```bash
npm install
```

### 2. Configure credentials

| Variable | Required | Description |
|----------|----------|-------------|
| `VOLCENGINE_AK` | **Required** | VolcEngine Access Key |
| `VOLCENGINE_SK` | Conditional | VolcEngine Secret Key (required for permanent credentials) |
| `VOLCENGINE_TOKEN` | Optional | Security Token (required for temporary STS credentials) |

> **Note**: When using temporary credentials (starting with AKTP), you can use AK + Token without SK.

```bash
export VOLCENGINE_AK="your-access-key"
export VOLCENGINE_SK="your-secret-key"

# Optional: for temporary credentials (STS)
export VOLCENGINE_TOKEN="your-security-token"
```

Get your credentials from [VolcEngine Console](https://console.volcengine.com/) → Access Control → Key Management.

### 3. Run

**Text-to-Image:**

```bash
npx ts-node scripts/text2image.ts "a cute cat"
```

**Text-to-Video:**

```bash
npx ts-node scripts/text2video.ts "a cute cat running on grass"
```

## Text-to-Image Usage

```bash
npx ts-node scripts/text2image.ts "prompt" [options]
```

### Parameters

| Parameter | Description | Default |
|-----------|-------------|---------|
| `prompt` | Image generation prompt (required) | - |
| `--version` | API version: `v30`, `v31`, `v40` | `v31` |
| `--ratio` | Aspect ratio: `1:1`, `9:16`, `16:9`, `3:4`, `4:3`, `2:3`, `3:2`, `1:2`, `2:1` | `16:9` |
| `--count` | Number of images (1–4) | `1` |
| `--width` | Custom width (optional) | - |
| `--height` | Custom height (optional) | - |
| `--size` | Custom area (optional, e.g. `4194304` = 2048×2048) | - |
| `--seed` | Random seed (optional) | - |
| `--output` | Image output directory | `./output` |
| `--debug` | Enable debug mode | `false` |
| `--no-download` | Do not download images, only return URLs | `false` |

## Text-to-Image Workflow

### First Execution (New Task)

When you run with a new prompt, the script will:
1. Submit the task to the API
2. Create a folder using `md5(prompt)` as the name
3. Save `param.json`, `response.json`, and `taskId.txt`
4. Output: `"Task submitted, TaskId: xxx"`

```bash
$ npx ts-node scripts/text2image.ts "a cute cat"
Task submitted, TaskId: 1234567890
```

### Subsequent Executions (Async Query)

Running with the same prompt will query the existing task:
1. If images exist → returns image paths immediately
2. If task is incomplete → outputs: `"Task incomplete, TaskId: xxx"`
3. If task is complete → downloads images and returns paths

```bash
$ npx ts-node scripts/text2image.ts "a cute cat"
Task incomplete, TaskId: 1234567890

# Or when complete:
$ npx ts-node scripts/text2image.ts "a cute cat"
Task completed, images saved:
  - ./output/<md5_hash>/1.jpg
  - ./output/<md5_hash>/2.jpg
```

## Examples

### Landscape painting (16:9)

```bash
npx ts-node scripts/text2image.ts "mountain landscape, ink wash painting style" --version v40 --ratio 16:9
```

### Sci-fi city, multiple images

```bash
npx ts-node scripts/text2image.ts "futuristic sci-fi city, neon lights, cyberpunk style" --version v40 --ratio 16:9 --count 2
```

### Custom dimensions

```bash
npx ts-node scripts/text2image.ts "abstract art" --width 2048 --height 1152
```

### Custom output directory

```bash
npx ts-node scripts/text2image.ts "a cute cat" --output ~/Pictures/jimeng
```

## Output Format

### Task Submitted (First Run)

```json
{
  "success": true,
  "submitted": true,
  "prompt": "a cute cat",
  "version": "v40",
  "ratio": "1:1",
  "count": 1,
  "taskId": "1234567890",
  "folder": "./output/<md5_hash>",
  "message": "Task submitted, query later with the same prompt"
}
```

### Task Completed

```json
{
  "success": true,
  "prompt": "a cute cat",
  "version": "v40",
  "ratio": "1:1",
  "count": 1,
  "taskId": "1234567890",
  "images": [
    "./output/<md5_hash>/1.jpg",
    "./output/<md5_hash>/2.jpg"
  ],
  "outputDir": "./output/<md5_hash>"
}
```

### Task Incomplete

```json
{
  "success": true,
  "prompt": "a cute cat",
  "version": "v40",
  "ratio": "1:1",
  "count": 1,
  "taskId": "1234567890",
  "folder": "./output/<md5_hash>",
  "message": "Task incomplete, query later with the same prompt"
}
```

### Error

```json
{
  "success": false,
  "error": {
    "code": "MISSING_CREDENTIALS",
    "message": "Please set environment variables VOLCENGINE_AK and VOLCENGINE_SK"
  }
}
```

## Folder Structure

### Text-to-Image Output

```
output/
└── <md5(prompt)>/           # MD5 hash as folder name
    ├── param.json           # Request parameters
    ├── response.json        # API submit response
    ├── taskId.txt           # Task ID
    └── 1.jpg, 2.jpg, ...    # Generated images
```

### Text-to-Video Output

```
output/video/
└── <md5(prompt)>/           # MD5 hash as folder name
    ├── param.json           # Request parameters
    ├── response.json        # API submit response
    ├── taskId.txt           # Task ID
    └── video.mp4            # Generated video
```

## Text-to-Video Usage

```bash
npx ts-node scripts/text2video.ts "prompt" [options]
```

### Video Parameters

| Parameter | Description | Default |
|-----------|-------------|---------|
| `prompt` | Video generation prompt (required) | - |
| `--ratio` | Aspect ratio: `16:9`, `4:3`, `1:1`, `3:4`, `9:16`, `21:9` | `9:16` |
| `--duration` | Video duration: `5` or `10` seconds | `5` |
| `--fps` | Frame rate: `24` or `30` | `24` |
| `--output` | Video output directory | `./output/video` |
| `--wait` | Wait for task completion | `false` |
| `--debug` | Enable debug mode | `false` |
| `--no-download` | Do not download video, only return URL | `false` |

### Video Examples

```bash
# Basic usage
npx ts-node scripts/text2video.ts "a cute cat running on grass"

# Custom aspect ratio and duration
npx ts-node scripts/text2video.ts "futuristic city" --ratio 16:9 --duration 10

# Wait for completion
npx ts-node scripts/text2video.ts "ocean waves" --wait
```

### Video Output Format

#### Task Submitted

```json
{
  "success": true,
  "submitted": true,
  "prompt": "a cute cat running",
  "ratio": "9:16",
  "duration": 5,
  "fps": 24,
  "taskId": "1234567890",
  "folder": "./output/video/<md5_hash>",
  "message": "Task submitted, query later with the same prompt"
}
```

#### Task Completed

```json
{
  "success": true,
  "prompt": "a cute cat running",
  "ratio": "9:16",
  "duration": 5,
  "fps": 24,
  "taskId": "1234567890",
  "videoUrl": "https://...",
  "videoPath": "./output/video/<md5_hash>/video.mp4",
  "outputDir": "./output/video/<md5_hash>"
}
```

## Project Structure

```
jimeng/
├── scripts/
│   ├── common.ts          # Shared utilities: API signing, HTTP requests, credentials
│   ├── text2image.ts      # Text-to-image CLI entry point
│   ├── text2video.ts      # Text-to-video CLI entry point
│   └── debug-sign.ts      # Signature debugging tool
├── dist/                  # Compiled JavaScript output
├── check_key.sh           # Credential verification script
├── verify_auth.py         # Python auth verification helper
├── package.json
├── tsconfig.json
├── skill.yaml             # Skill configuration
├── SKILL.md               # Usage guide (Chinese)
└── README.md
```

## Supported Models

### Image Generation

| Version | Model | Description |
|---------|-------|-------------|
| `v30` | `jimeng_t2i_v30` | Jimeng 3.0 — baseline |
| `v31` | `jimeng_t2i_v31` | Jimeng 3.1 — improved |
| `v40` | `jimeng_t2i_v40` | Jimeng 4.0 — latest (recommended) |

### Video Generation

| Version | Model | Description |
|---------|-------|-------------|
| `v30` | `jimeng_t2v_v30` | Jimeng 3.0 1080P video generation |

## Development

```bash
# Build TypeScript
npm run build

# Run text-to-image
npx ts-node scripts/text2image.ts "prompt"

# Run text-to-video
npx ts-node scripts/text2video.ts "prompt"
```

## License

[MIT](https://opensource.org/licenses/MIT)

## Reference

- [VolcEngine Jimeng AI Text-to-Image Documentation](https://www.volcengine.com/docs/85621/1820192)
- [VolcEngine Jimeng AI Text-to-Video Documentation](https://www.volcengine.com/docs/85621/1792702)

### README_CN.md

# 即梦AI - 文生图/文生视频

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

基于字节跳动火山引擎即梦AI的文生图和文生视频 TypeScript CLI 工具。

## 功能特性

- **文生图**：支持即梦AI文生图（v3.0 / v3.1 / v4.0）
- **文生视频**：支持即梦AI文生视频（v3.0 1080P）
- **执行过程存储**：使用 MD5(提示词) 作为文件夹名保存任务状态
- **异步查询**：支持断点续传，避免重复提交相同任务
- **Base64 图片处理**：直接从 API 响应中解码并保存图片
- 可配置宽高比、生成数量、自定义尺寸
- 兼容 AWS Signature V4 的签名鉴权
- 支持永久凭证（AK/SK）和临时凭证（STS Token）
- 结构化 JSON 输出，便于集成

## 技术栈

- **TypeScript** + **Node.js**
- **axios** — HTTP 客户端
- **crypto**（Node.js 内置）— AWS Signature V4 签名
- **ts-node** — 直接执行 TypeScript

## 快速开始

### 1. 安装依赖

```bash
npm install
```

### 2. 配置凭证

| 变量名 | 是否必需 | 说明 |
|--------|----------|------|
| `VOLCENGINE_AK` | **必需** | 火山引擎 Access Key |
| `VOLCENGINE_SK` | 条件必需 | 火山引擎 Secret Key（永久凭证必需） |
| `VOLCENGINE_TOKEN` | 可选 | 安全令牌（临时凭证 STS 必需） |

> **注意**：使用临时凭证（AKTP 开头）时，可以只使用 AK + Token，不需要 SK。

```bash
export VOLCENGINE_AK="your-access-key"
export VOLCENGINE_SK="your-secret-key"

# 可选：临时凭证（STS）
export VOLCENGINE_TOKEN="your-security-token"
```

获取方式：登录 [火山引擎控制台](https://console.volcengine.com/) → 访问控制 → 密钥管理。

### 3. 运行

**文生图：**

```bash
npx ts-node scripts/text2image.ts "一只可爱的猫咪"
```

**文生视频：**

```bash
npx ts-node scripts/text2video.ts "一只可爱的猫咪在草地上奔跑"
```

## 文生图使用方法

```bash
npx ts-node scripts/text2image.ts "提示词" [选项]
```

### 参数说明

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `prompt` | 图片生成提示词（必填） | - |
| `--version` | API版本: `v30`, `v31`, `v40` | `v31` |
| `--ratio` | 宽高比: `1:1`, `9:16`, `16:9`, `3:4`, `4:3`, `2:3`, `3:2`, `1:2`, `2:1` | `16:9` |
| `--count` | 生成数量 1-4 | `1` |
| `--width` | 指定宽度（可选） | - |
| `--height` | 指定高度（可选） | - |
| `--size` | 指定面积（可选，如 `4194304` 表示 2048×2048） | - |
| `--seed` | 随机种子（可选） | - |
| `--output` | 图片输出目录 | `./output` |
| `--debug` | 调试模式 | `false` |
| `--no-download` | 不下载图片，只返回URL | `false` |

## 文生图工作流程

### 首次执行（新任务）

使用新提示词运行时，脚本将：
1. 向 API 提交任务
2. 使用 `md5(提示词)` 作为文件夹名创建目录
3. 保存 `param.json`、`response.json` 和 `taskId.txt`
4. 输出：`"任务已提交，TaskId: xxx"`

```bash
$ npx ts-node scripts/text2image.ts "一只可爱的猫咪"
任务已提交，TaskId: 1234567890
```

### 后续执行（异步查询）

使用相同提示词运行将查询已有任务：
1. 如果图片已存在 → 立即返回图片路径
2. 如果任务未完成 → 输出：`"任务未完成，TaskId: xxx"`
3. 如果任务已完成 → 下载图片并返回路径

```bash
$ npx ts-node scripts/text2image.ts "一只可爱的猫咪"
任务未完成，TaskId: 1234567890

# 或者任务完成时：
$ npx ts-node scripts/text2image.ts "一只可爱的猫咪"
任务已完成，图片保存路径：
  - ./output/<md5_hash>/1.jpg
  - ./output/<md5_hash>/2.jpg
```

## 示例

### 生成风景画（16:9）

```bash
npx ts-node scripts/text2image.ts "山水风景画，水墨风格" --version v40 --ratio 16:9
```

### 生成科幻城市，多张图片

```bash
npx ts-node scripts/text2image.ts "未来科幻城市，霓虹灯光，赛博朋克风格" --version v40 --ratio 16:9 --count 2
```

### 指定尺寸生成

```bash
npx ts-node scripts/text2image.ts "抽象艺术" --width 2048 --height 1152
```

### 自定义输出目录

```bash
npx ts-node scripts/text2image.ts "一只可爱的猫咪" --output ~/Pictures/jimeng
```

## 输出格式

### 任务已提交（首次运行）

```json
{
  "success": true,
  "submitted": true,
  "prompt": "一只可爱的猫咪",
  "version": "v40",
  "ratio": "1:1",
  "count": 1,
  "taskId": "1234567890",
  "folder": "./output/<md5_hash>",
  "message": "任务已提交，请稍后使用相同提示词查询结果"
}
```

### 任务已完成

```json
{
  "success": true,
  "prompt": "一只可爱的猫咪",
  "version": "v40",
  "ratio": "1:1",
  "count": 1,
  "taskId": "1234567890",
  "images": [
    "./output/<md5_hash>/1.jpg",
    "./output/<md5_hash>/2.jpg"
  ],
  "outputDir": "./output/<md5_hash>"
}
```

### 任务未完成

```json
{
  "success": true,
  "prompt": "一只可爱的猫咪",
  "version": "v40",
  "ratio": "1:1",
  "count": 1,
  "taskId": "1234567890",
  "folder": "./output/<md5_hash>",
  "message": "任务未完成，请稍后使用相同提示词查询结果"
}
```

### 错误响应

```json
{
  "success": false,
  "error": {
    "code": "MISSING_CREDENTIALS",
    "message": "请设置环境变量 VOLCENGINE_AK 和 VOLCENGINE_SK"
  }
}
```

## 文件夹结构

### 文生图输出

```
output/
└── <md5(prompt)>/           # md5哈希作为文件夹名
    ├── param.json           # 请求参数
    ├── response.json        # API提交响应
    ├── taskId.txt           # 任务ID
    └── 1.jpg, 2.jpg, ...    # 生成的图片
```

### 文生视频输出

```
output/video/
└── <md5(prompt)>/           # md5哈希作为文件夹名
    ├── param.json           # 请求参数
    ├── response.json        # API提交响应
    ├── taskId.txt           # 任务ID
    └── video.mp4            # 生成的视频
```

## 文生视频使用方法

```bash
npx ts-node scripts/text2video.ts "提示词" [选项]
```

### 视频参数说明

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `prompt` | 视频生成提示词（必填） | - |
| `--ratio` | 宽高比: `16:9`, `4:3`, `1:1`, `3:4`, `9:16`, `21:9` | `9:16` |
| `--duration` | 视频时长: `5` 或 `10` 秒 | `5` |
| `--fps` | 帧率: `24` 或 `30` | `24` |
| `--output` | 视频输出目录 | `./output/video` |
| `--wait` | 等待任务完成 | `false` |
| `--debug` | 调试模式 | `false` |
| `--no-download` | 不下载视频，只返回URL | `false` |

### 视频使用示例

```bash
# 基础用法
npx ts-node scripts/text2video.ts "一只可爱的猫咪在草地上奔跑"

# 自定义宽高比和时长
npx ts-node scripts/text2video.ts "未来科幻城市" --ratio 16:9 --duration 10

# 等待任务完成
npx ts-node scripts/text2video.ts "海浪拍打沙滩" --wait
```

### 视频输出格式

#### 任务已提交

```json
{
  "success": true,
  "submitted": true,
  "prompt": "一只可爱的猫咪在奔跑",
  "ratio": "9:16",
  "duration": 5,
  "fps": 24,
  "taskId": "1234567890",
  "folder": "./output/video/<md5_hash>",
  "message": "任务已提交，请稍后使用相同提示词查询结果"
}
```

#### 任务已完成

```json
{
  "success": true,
  "prompt": "一只可爱的猫咪在奔跑",
  "ratio": "9:16",
  "duration": 5,
  "fps": 24,
  "taskId": "1234567890",
  "videoUrl": "https://...",
  "videoPath": "./output/video/<md5_hash>/video.mp4",
  "outputDir": "./output/video/<md5_hash>"
}
```

## 项目结构

```
jimeng/
├── scripts/
│   ├── common.ts          # 共享工具库：API签名、HTTP请求、凭证管理
│   ├── text2image.ts      # 文生图 CLI 入口
│   ├── text2video.ts      # 文生视频 CLI 入口
│   └── debug-sign.ts      # 签名调试工具
├── dist/                  # TypeScript 编译输出
├── check_key.sh           # 凭证检查脚本
├── verify_auth.py         # Python 鉴权验证辅助
├── package.json
├── tsconfig.json
├── skill.yaml             # Skill 配置文件
├── SKILL.md               # 使用指南（中文）
├── readme_cn.md           # 中文 README
└── README.md
```

## 支持的模型

### 图片生成

| 版本 | 模型标识 | 说明 |
|------|----------|------|
| `v30` | `jimeng_t2i_v30` | 即梦3.0 基础版本 |
| `v31` | `jimeng_t2i_v31` | 即梦3.1 改进版本 |
| `v40` | `jimeng_t2i_v40` | 即梦4.0 最新版本（推荐） |

### 视频生成

| 版本 | 模型标识 | 说明 |
|------|----------|------|
| `v30` | `jimeng_t2v_v30` | 即梦3.0 1080P 视频生成 |

## 开发

```bash
# 编译 TypeScript
npm run build

# 运行文生图
npx ts-node scripts/text2image.ts "提示词"

# 运行文生视频
npx ts-node scripts/text2video.ts "提示词"
```

## 许可证

[MIT](https://opensource.org/licenses/MIT)

## 参考文档

- [火山引擎即梦AI文生图文档](https://www.volcengine.com/docs/85621/1820192)
- [火山引擎即梦AI文生视频文档](https://www.volcengine.com/docs/85621/1792702)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ogenes",
  "slug": "jimeng-ai",
  "displayName": "Jimeng AI",
  "latest": {
    "version": "1.3.3",
    "publishedAt": 1771995737611,
    "commit": "https://github.com/openclaw/skills/commit/8a81f76fa3fc98101d7e24ab769e8204a867314a"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771950916281,
      "commit": "https://github.com/openclaw/skills/commit/e734bbb277711daf5edf61bde73867e8de7eea99"
    },
    {
      "version": "2.1.0",
      "publishedAt": 1771946355407,
      "commit": "https://github.com/openclaw/skills/commit/bb039c475acd81db54a68f8ef862718777b89593"
    }
  ]
}
```

### package.json

```json
{
  "name": "jimeng",
  "version": "1.3.3",
  "description": "即梦AI（字节跳动火山引擎）文生图/文生视频 工具 - 支持任务持久化和异步查询",
  "main": "index.js",
  "scripts": {
    "build": "tsc",
    "text2image": "ts-node scripts/text2image.ts",
    "text2video": "ts-node scripts/text2video.ts"
  },
  "keywords": ["jimeng", "volcengine", "ai", "image-generation", "video-generation", "skill"],
  "author": "",
  "license": "MIT",
  "dependencies": {
    "axios": "^1.6.0",
    "crypto-js": "^4.2.0"
  },
  "devDependencies": {
    "@types/crypto-js": "^4.2.0",
    "@types/node": "^20.0.0",
    "ts-node": "^10.9.0",
    "typescript": "^5.0.0"
  }
}
```

### scripts/common.ts

```typescript
/**
 * 即梦AI API 共享工具库
 * 提供火山引擎签名鉴权、API调用等通用功能
 * OpenAPI 格式 - 基于 URL 参数签名
 */

import axios from 'axios';
import * as crypto from 'crypto';

// 常量配置 - OpenAPI 格式
export const API_ENDPOINT = 'https://open.volcengineapi.com/';
export const REGION = 'cn-beijing';
export const SERVICE = 'cv';
export const SUBMIT_ACTION = 'JimengT2IV31SubmitTask';
export const QUERY_ACTION = 'JimengT2IV31GetResult';
export const VERSION = '2024-06-06';

// 服务标识常量
export const REQ_KEYS = {
  // 文生图
  T2I_V30: 'jimeng_t2i_v30',
  T2I_V31: 'jimeng_t2i_v31',
  T2I_V40: 'jimeng_t2i_v40',
  // 图生图
  I2I_V30: 'jimeng_i2i_v30',
  I2I_SEED3: 'jimeng_i2i_seed3_tilesr_cvtob',
  I2I_INPAINT: 'jimeng_image2image_dream_inpaint',
  // 视频
  T2V_V30_1080P: 'jimeng_t2v_v30_1080p',
  I2V_FIRST_V30: 'jimeng_i2v_first_v30_1080',
  I2V_FIRST_TAIL_V30: 'jimeng_i2v_first_tail_v30_1080',
  TI2V_V30_PRO: 'jimeng_ti2v_v30_pro',
  // 数字人
  DREAM_ACTOR_M1: 'jimeng_dream_actor_m1_gen_video_cv',
  DREAM_ACTOR_M20: 'jimeng_dreamactor_m20_gen_video',
  REALMAN_AVATAR: 'jimeng_realman_avatar_picture_omni_v15',
  REALMAN_CREATE_ROLE: 'jimeng_realman_avatar_picture_create_role_omni_v15',
} as const;

// 支持的宽高比
export const VALID_RATIOS = ['1:1', '9:16', '16:9', '3:4', '4:3', '2:3', '3:2', '1:2', '2:1'];

// 视频支持的宽高比
export const VALID_VIDEO_RATIOS = ['16:9', '4:3', '1:1', '3:4', '9:16', '21:9'];

// 接口返回类型
export interface ApiResponse {
  ResponseMetadata?: {
    RequestId: string;
    Action: string;
    Version: string;
    Service: string;
    Region: string;
    Error?: {
      Code: string;
      Message: string;
    };
  };
  Result?: {
    code: number;
    message: string;
    request_id: string;
    status: number;
    time_elapsed: string;
    data: {
      task_id: string;
      status?: 'done' | 'processing' | 'failed' | 'in_queue' | 'generating' | 'not_found' | 'expired';
      pe_result?: Array<{
        url: string;
        uri: string;
        width: number;
        height: number;
      }>;
      binary_data_base64?: string[];
      image_urls?: string[];
      video_url?: string;
    };
  };
}

export interface SuccessResult {
  success: true;
  taskId: string;
  images?: Array<{
    url: string;
    width: number;
    height: number;
  }>;
  videoUrl?: string;
  requestId: string;
}

export interface ErrorResult {
  success: false;
  error: {
    code: string;
    message: string;
  };
}

export type Result = SuccessResult | ErrorResult;

/**
 * 将字符串中的非ASCII字符转义为 \uXXXX 格式 (兼容Python json.dumps默认行为)
 */
export function escapeUnicode(str: string): string {
  return str.replace(/[^\x00-\x7F]/g, (char) => {
    const hex = char.charCodeAt(0).toString(16).padStart(4, '0');
    return '\\u' + hex;
  });
}

/**
 * JSON序列化 (兼容Python SDK默认行为)
 * Python SDK默认: separators=(', ', ': '), ensure_ascii=True
 */
export function jsonStringify(obj: any): string {
  // 使用自定义序列化来匹配Python SDK格式
  if (obj === null) return 'null';
  if (typeof obj === 'boolean') return obj ? 'true' : 'false';
  if (typeof obj === 'number') return String(obj);
  if (typeof obj === 'string') {
    // 转义字符串并处理Unicode（匹配Python json.dumps ensure_ascii=True）
    let escaped = obj
      .replace(/\\/g, '\\\\')
      .replace(/"/g, '\\"')
      .replace(/\n/g, '\\n')
      .replace(/\r/g, '\\r')
      .replace(/\t/g, '\\t');
    // 转义非ASCII字符
    escaped = escapeUnicode(escaped);
    return '"' + escaped + '"';
  }
  if (Array.isArray(obj)) {
    return '[' + obj.map(jsonStringify).join(', ') + ']';
  }
  if (typeof obj === 'object') {
    const pairs = Object.keys(obj).map(key => {
      return jsonStringify(key) + ': ' + jsonStringify(obj[key]);
    });
    return '{' + pairs.join(', ') + '}';
  }
  return String(obj);
}

export function sha256(message: string): string {
  return crypto.createHash('sha256').update(message, 'utf8').digest('hex');
}

/**
 * HMAC-SHA256签名
 */
export function hmacSha256(key: string | Buffer, message: string): Buffer {
  return crypto.createHmac('sha256', key).update(message, 'utf8').digest();
}

/**
 * URI 编码 (与 Python SDK Util.quote(key, safe='-_.~') 行为一致)
 */
function uriEscape(str: string): string {
  try {
    return encodeURIComponent(str)
      .replace(/[^A-Za-z0-9_.~\-%]+/g, escape)
      .replace(/[*]/g, (ch) => `%${ch.charCodeAt(0).toString(16).toUpperCase()}`);
  } catch (e) {
    return '';
  }
}

/**
 * 将参数对象按 key 排序后转为查询字符串 (与 Python SDK Util.norm_query 一致)
 */
function normQuery(params: Record<string, string>): string {
  return Object.keys(params)
    .sort()
    .map((key) => `${uriEscape(key)}=${uriEscape(params[key])}`)
    .join('&');
}

/**
 * 生成火山引擎 OpenAPI 签名 (URL 参数格式)
 * 严格对齐 Python SDK SignerV4.sign_url 方法
 * 参考: https://www.volcengine.com/docs/6369/67269
 */
export function generateOpenApiSignature(
  accessKey: string,
  secretKey: string,
  action: string,
  version: string,
  body: Record<string, any>,
  datetime: string,
  date: string,
  securityToken?: string,
  expires: number = 3600
): string {
  const credentialScope = `${date}/${REGION}/${SERVICE}/request`;
  const credential = `${accessKey}/${credentialScope}`;

  // 1. 构建 query 参数（对齐 Python SDK sign_url 流程）
  const query: Record<string, string> = {
    'Action': action,
    'Version': version,
  };

  query['X-Date'] = datetime;
  query['X-NotSignBody'] = '1';
  query['X-Credential'] = credential;
  query['X-Algorithm'] = 'HMAC-SHA256';
  query['X-SignedHeaders'] = '';
  query['X-Expires'] = expires.toString();

  if (securityToken) {
    query['X-Security-Token'] = securityToken;
  }

  // X-SignedQueries: 先设为空再覆盖为所有 key 的排序分号列表
  // 这样 X-SignedQueries 自身也在列表中，且参与签名计算
  query['X-SignedQueries'] = '';
  query['X-SignedQueries'] = Object.keys(query).sort().join(';');

  // 2. 构建 Canonical Request (对齐 Python SDK hashed_simple_canonical_request_v4)
  // canonical_request = '\n'.join([method, norm_uri(path), norm_query(query), '\n', signed_headers, body_hash])
  const canonicalQueryString = normQuery(query);
  const bodyHash = sha256('');
  const canonicalRequest = [
    'POST',
    '/',
    canonicalQueryString,
    '\n',           // Python SDK: '\n' 作为独立元素 (canonical headers 为空 + 尾部换行)
    '',             // signed_headers = ''
    bodyHash
  ].join('\n');

  // 3. 构建 String to Sign
  const stringToSign = [
    'HMAC-SHA256',
    datetime,
    credentialScope,
    sha256(canonicalRequest)
  ].join('\n');

  // 4. 计算签名密钥（无前缀，直接使用 secretKey）
  const kDate = hmacSha256(secretKey, date);
  const kRegion = hmacSha256(kDate, REGION);
  const kService = hmacSha256(kRegion, SERVICE);
  const kSigning = hmacSha256(kService, 'request');

  // 5. 计算签名
  const signature = hmacSha256(kSigning, stringToSign).toString('hex');

  // 6. 添加 X-Signature，用 normQuery 编码输出
  query['X-Signature'] = signature;
  return normQuery(query);
}

/**
 * 提交任务 - OpenAPI 格式
 */
export async function submitTask(
  accessKey: string,
  secretKey: string,
  reqKey: string,
  body: Record<string, any>,
  securityToken?: string
): Promise<{ taskId: string; requestId: string }> {
  const datetime = new Date().toISOString().replace(/[:-]|\.\d{3}/g, '');
  const date = datetime.substring(0, 8);

  const payload = jsonStringify(body);

  // 构建签名 URL 参数
  const queryString = generateOpenApiSignature(
    accessKey, secretKey, SUBMIT_ACTION, VERSION, body, datetime, date, securityToken
  );

  const url = `${API_ENDPOINT}?${queryString}`;

  // 仅在 DEBUG 模式下打印调试信息，避免泄露凭证到日志
  if (process.env.DEBUG) {
    console.error('Debug - Request URL:', url.slice(0, 200) + '...');
    console.error('Debug - Request Body:', payload);
  }

  let response: any;
  try {
    response = await axios.post<ApiResponse>(
      url,
      payload,
      {
        headers: {
          'Content-Type': 'application/json; charset=utf-8'
        },
        timeout: 30000
      }
    );
  } catch (err: any) {
    if (err.response) {
      console.error('Response Status:', err.response.status);
      console.error('Response Body:', JSON.stringify(err.response.data, null, 2));
      const respData = err.response.data;
      if (respData?.ResponseMetadata?.Error) {
        const error = respData.ResponseMetadata.Error;
        throw new Error(`${error.Code}: ${error.Message}`);
      }
    }
    throw err;
  }

  const requestId = response.data.ResponseMetadata?.RequestId || '';

  if (response.data.ResponseMetadata?.Error) {
    const error = response.data.ResponseMetadata.Error;
    throw new Error(`${error.Code}: ${error.Message}`);
  }

  const taskId = response.data.Result?.data?.task_id;
  if (!taskId) {
    console.error('Response Body:', JSON.stringify(response.data, null, 2));
    throw new Error('提交任务失败：响应中未包含 task_id');
  }

  return { taskId, requestId };
}

/**
 * 查询任务状态 - OpenAPI 格式
 */
export async function queryTask(
  accessKey: string,
  secretKey: string,
  reqKey: string,
  taskId: string,
  securityToken?: string
): Promise<ApiResponse['Result']> {
  const datetime = new Date().toISOString().replace(/[:-]|\.\d{3}/g, '');
  const date = datetime.substring(0, 8);

  const body: Record<string, any> = {
    req_key: reqKey,
    task_id: taskId
  };

  const payload = jsonStringify(body);

  // 构建签名 URL 参数
  const queryString = generateOpenApiSignature(
    accessKey, secretKey, QUERY_ACTION, VERSION, body, datetime, date, securityToken
  );

  const url = `${API_ENDPOINT}?${queryString}`;

  const response = await axios.post<ApiResponse>(
    url,
    payload,
    {
      headers: {
        'Content-Type': 'application/json; charset=utf-8'
      },
      timeout: 30000
    }
  );

  if (response.data.ResponseMetadata?.Error) {
    const error = response.data.ResponseMetadata.Error;
    throw new Error(`${error.Code}: ${error.Message}`);
  }

  return response.data.Result;
}

/**
 * 轮询等待任务完成
 */
export async function waitForTask(
  accessKey: string,
  secretKey: string,
  reqKey: string,
  taskId: string,
  securityToken?: string,
  maxAttempts: number = 60,
  intervalMs: number = 2000
): Promise<ApiResponse['Result']> {
  for (let attempt = 1; attempt <= maxAttempts; attempt++) {
    if (process.env.DEBUG) {
      console.error(`[${attempt}/${maxAttempts}] 查询任务状态...`);
    }

    const result = await queryTask(accessKey, secretKey, reqKey, taskId, securityToken);

    if (result?.data?.status === 'done') {
      if (process.env.DEBUG) {
        console.error('任务完成！');
      }
      return result;
    }

    if (result?.data?.status === 'failed') {
      throw new Error('任务执行失败');
    }

    if (attempt < maxAttempts) {
      if (process.env.DEBUG) {
        console.error(`任务处理中，${intervalMs / 1000}秒后重试...`);
      }
      await new Promise(resolve => setTimeout(resolve, intervalMs));
    }
  }

  throw new Error(`任务超时，在 ${maxAttempts} 次尝试后仍未完成`);
}

/**
 * 获取环境变量凭证
 * 使用 VOLCENGINE_AK 和 VOLCENGINE_SK
 * 可选: VOLCENGINE_TOKEN (Security Token，用于临时凭证)
 *
 * 注意：临时凭证(AKTP开头)可以只使用 AK + Token，不需要 SK
 */
export function getCredentials(): { accessKey: string; secretKey: string; securityToken?: string } {
  const accessKey = process.env.VOLCENGINE_AK;
  const secretKey = process.env.VOLCENGINE_SK || '';
  const securityToken = process.env.VOLCENGINE_TOKEN;

  if (!accessKey) {
    throw new Error('MISSING_CREDENTIALS');
  }

  if (!secretKey && !securityToken) {
    throw new Error('MISSING_CREDENTIALS');
  }

  return { accessKey, secretKey, securityToken };
}

/**
 * 输出错误结果
 */
export function outputError(code: string, message: string): void {
  const result: ErrorResult = {
    success: false,
    error: {
      code,
      message
    }
  };
  console.error(JSON.stringify(result, null, 2));
  process.exit(1);
}

/**
 * 下载图片到本地
 * @param url 图片URL
 * @param outputPath 保存路径
 * @returns 下载后的本地路径
 */
export async function downloadImage(url: string, outputPath: string): Promise<string> {
  const response = await axios.get(url, {
    responseType: 'arraybuffer',
    timeout: 60000
  });

  const fs = require('fs');
  const path = require('path');

  // 确保目录存在
  const dir = path.dirname(outputPath);
  if (!fs.existsSync(dir)) {
    fs.mkdirSync(dir, { recursive: true });
  }

  fs.writeFileSync(outputPath, Buffer.from(response.data));
  return outputPath;
}
```

### scripts/text2image.ts

```typescript
#!/usr/bin/env ts-node
/**
 * 文生图脚本 - Text to Image
 * 支持即梦AI v3.0/v3.1/v4.0 文生图API
 *
 * 用法: ts-node text2image.ts "提示词" [选项]
 *
 * 选项:
 *   --version <v30|v31|v40>  API版本 (默认: v31)
 *   --ratio <宽高比>         图片宽高比 (默认: 9:16)
 *   --count <数量>           生成数量 1-4 (默认: 1)
 *   --width <宽度>           指定宽度 (可选)
 *   --height <高度>          指定高度 (可选)
 *   --size <面积>            指定面积 (可选, 如 4194304 表示 2048x2048)
 *   --seed <种子>            随机种子 (可选)
 *   --output <目录>          图片下载目录 (默认: ./output)
 *   --no-download            不下载图片，只返回URL
 *   --debug                  开启调试模式
 *
 * 示例:
 *   ts-node text2image.ts "一只可爱的猫咪"
 *   ts-node text2image.ts "山水风景画" --version v40 --ratio 16:9 --count 2
 *   ts-node text2image.ts "科幻城市" --width 2048 --height 1152 --output ~/Pictures
 */

import * as path from 'path';
import * as fs from 'fs';
import * as crypto from 'crypto';
import {
  REQ_KEYS,
  VALID_RATIOS,
  submitTask,
  waitForTask,
  getCredentials,
  outputError
} from './common';

interface Text2ImageOptions {
  prompt: string;
  version: 'v30' | 'v31' | 'v40';
  ratio: string;
  count: number;
  width?: number;
  height?: number;
  size?: number;
  seed?: number;
  outputDir: string;
  download: boolean;
  debug: boolean;
}

function parseArgs(): Text2ImageOptions {
  const args = process.argv.slice(2);

  if (args.length < 1) {
    console.error('用法: ts-node text2image.ts "提示词" [选项]');
    console.error('');
    console.error('选项:');
    console.error('  --version <v30|v31|v40>  API版本 (默认: v31)');
    console.error('  --ratio <宽高比>         图片宽高比 (默认: 9:16)');
    console.error('  --count <数量>           生成数量 1-4 (默认: 1)');
    console.error('  --width <宽度>           指定宽度 (可选)');
    console.error('  --height <高度>          指定高度 (可选)');
    console.error('  --size <面积>            指定面积 (可选)');
    console.error('  --seed <种子>            随机种子 (可选)');
    console.error('  --output <目录>          图片下载目录 (默认: ./output)');
    console.error('  --no-download            不下载图片，只返回URL');
    console.error('  --debug                  开启调试模式');
    console.error('');
    console.error('支持的宽高比: ' + VALID_RATIOS.join(', '));
    console.error('');
    console.error('环境变量:');
    console.error('  VOLCENGINE_AK  火山引擎 Access Key');
    console.error('  VOLCENGINE_SK  火山引擎 Secret Key');
    process.exit(1);
  }

  const prompt = args[0];
  let version: 'v30' | 'v31' | 'v40' = 'v31';
  let ratio = '16:9';
  let count = 1;
  let width: number | undefined;
  let height: number | undefined;
  let size: number | undefined;
  let seed: number | undefined;
  let outputDir = './output';
  let download = true;
  let debug = false;

  for (let i = 1; i < args.length; i++) {
    switch (args[i]) {
      case '--version':
        const v = args[++i];
        if (v !== 'v30' && v !== 'v31' && v !== 'v40') {
          throw new Error(`不支持的版本: ${v}，支持的值: v30, v31, v40`);
        }
        version = v;
        break;
      case '--ratio':
        ratio = args[++i];
        if (!VALID_RATIOS.includes(ratio)) {
          throw new Error(`不支持的宽高比: ${ratio}，支持的值: ${VALID_RATIOS.join(', ')}`);
        }
        break;
      case '--count':
        count = parseInt(args[++i], 10);
        if (isNaN(count) || count < 1 || count > 4) {
          throw new Error('count 必须是 1-4 之间的整数');
        }
        break;
      case '--width':
        width = parseInt(args[++i], 10);
        break;
      case '--height':
        height = parseInt(args[++i], 10);
        break;
      case '--size':
        size = parseInt(args[++i], 10);
        break;
      case '--seed':
        seed = parseInt(args[++i], 10);
        break;
      case '--output':
        outputDir = args[++i];
        break;
      case '--no-download':
        download = false;
        break;
      case '--debug':
        debug = true;
        process.env.DEBUG = 'true';
        break;
    }
  }

  return { prompt, version, ratio, count, width, height, size, seed, outputDir, download, debug };
}

/**
 * 计算字符串的 MD5 哈希值
 */
function md5Hash(str: string): string {
  return crypto.createHash('md5').update(str, 'utf8').digest('hex');
}

/**
 * 清理路径，防止路径遍历攻击
 * 移除 ../ 和 ./ 等危险路径段
 */
function sanitizePath(inputPath: string): string {
  // 规范化路径
  const normalized = path.normalize(inputPath);
  // 移除任何以 .. 开头的路径（尝试跳出目录）
  const cleaned = normalized.replace(/^(\.\.[\/\\])+/, '');
  // 确保路径不以 / 或 \ 开头（绝对路径）
  if (cleaned.startsWith('/') || cleaned.startsWith('\\')) {
    throw new Error('不允许使用绝对路径');
  }
  return cleaned;
}

/**
 * 获取任务文件夹路径
 * 使用 md5(提示词) 作为子文件夹名
 * 包含路径遍历防护
 */
function getTaskFolderPath(prompt: string, baseOutputDir: string): string {
  const hash = md5Hash(prompt);
  const cwd = process.cwd();
  // 清理用户输入的路径，防止路径遍历
  const safeOutputDir = sanitizePath(baseOutputDir);
  const fullPath = path.join(cwd, safeOutputDir, hash);
  // 验证最终路径确实在 cwd 之下（额外的安全检查）
  const resolvedCwd = path.resolve(cwd);
  const resolvedPath = path.resolve(fullPath);
  if (!resolvedPath.startsWith(resolvedCwd + path.sep) && resolvedPath !== resolvedCwd) {
    throw new Error('路径安全检查失败：输出目录必须在当前工作目录内');
  }
  return fullPath;
}

/**
 * 保存任务信息到文件夹
 */
function saveTaskInfo(folderPath: string, params: any, response: any, taskId: string): void {
  // 确保文件夹存在
  if (!fs.existsSync(folderPath)) {
    fs.mkdirSync(folderPath, { recursive: true });
  }

  // 保存请求参数
  const paramPath = path.join(folderPath, 'param.json');
  fs.writeFileSync(paramPath, JSON.stringify(params, null, 2), 'utf8');

  // 保存 API 响应
  const responsePath = path.join(folderPath, 'response.json');
  fs.writeFileSync(responsePath, JSON.stringify(response, null, 2), 'utf8');

  // 保存任务ID
  const taskIdPath = path.join(folderPath, 'taskId.txt');
  fs.writeFileSync(taskIdPath, taskId, 'utf8');
}

/**
 * 读取已保存的任务ID
 */
function loadTaskId(folderPath: string): string | null {
  const taskIdPath = path.join(folderPath, 'taskId.txt');
  if (fs.existsSync(taskIdPath)) {
    return fs.readFileSync(taskIdPath, 'utf8').trim();
  }
  return null;
}

/**
 * 检查文件夹中是否有图片文件
 */
function hasImages(folderPath: string): boolean {
  if (!fs.existsSync(folderPath)) {
    return false;
  }
  const files = fs.readdirSync(folderPath);
  return files.some(file => {
    const ext = path.extname(file).toLowerCase();
    return ext === '.jpg' || ext === '.jpeg' || ext === '.png' || ext === '.gif' || ext === '.webp';
  });
}

/**
 * 获取文件夹中的图片文件路径列表
 */
function getImagesInFolder(folderPath: string): string[] {
  if (!fs.existsSync(folderPath)) {
    return [];
  }
  const files = fs.readdirSync(folderPath);
  const imageFiles = files.filter(file => {
    const ext = path.extname(file).toLowerCase();
    return ext === '.jpg' || ext === '.jpeg' || ext === '.png' || ext === '.gif' || ext === '.webp';
  });
  return imageFiles.map(file => path.join(folderPath, file));
}

/**
 * 将 base64 数据解码保存为图片文件
 * @returns 保存的图片文件路径列表
 */
function saveBase64Images(folderPath: string, base64Data: string[]): string[] {
  // 确保输出目录存在
  if (!fs.existsSync(folderPath)) {
    fs.mkdirSync(folderPath, { recursive: true });
  }

  const savedPaths: string[] = [];

  for (let i = 0; i < base64Data.length; i++) {
    const base64String = base64Data[i];
    const filename = `${i + 1}.jpg`;
    const outputPath = path.join(folderPath, filename);

    try {
      // 解码 base64 数据并保存
      const buffer = Buffer.from(base64String, 'base64');
      fs.writeFileSync(outputPath, buffer);
      savedPaths.push(outputPath);
    } catch (err: any) {
      console.error(`  保存图片失败: ${err.message}`);
    }
  }

  return savedPaths;
}

async function main(): Promise<void> {
  try {
    const { accessKey, secretKey, securityToken } = getCredentials();
    const options = parseArgs();

    // 根据版本选择 req_key
    const reqKeyMap = {
      'v30': REQ_KEYS.T2I_V30,
      'v31': REQ_KEYS.T2I_V31,
      'v40': REQ_KEYS.T2I_V40
    };
    const reqKey = reqKeyMap[options.version];

    // 构建请求体 - OpenAPI 格式
    const ratioMap: Record<string, { width: number; height: number }> = {
      '1:1': { width: 2048, height: 2048 },
      '9:16': { width: 1440, height: 2560 },
      '16:9': { width: 2560, height: 1440 },
      '3:4': { width: 1728, height: 2304 },
      '4:3': { width: 2304, height: 1728 },
      '2:3': { width: 1664, height: 2496 },
      '3:2': { width: 2496, height: 1664 },
      '1:2': { width: 1440, height: 2880 },
      '2:1': { width: 2880, height: 1440 }
    };

    const ratioValue = ratioMap[options.ratio] || { width: 1440, height: 2560 };
    const body: Record<string, any> = {
      req_key: reqKey,
      prompt: options.prompt,
      force_single: options.count === 1,
      count: options.count || 1,
      width: options.width || ratioValue.width,
      height: options.height || ratioValue.height,
      scale: 0.5
    };

    if (options.seed !== undefined) {
      body.seed = options.seed;
    }

    // 计算任务文件夹路径
    const taskFolderPath = getTaskFolderPath(options.prompt, options.outputDir);

    // 检查任务文件夹是否已存在
    if (fs.existsSync(taskFolderPath)) {
      // 已有任务 - 异步查询流程
      console.error('发现已有任务，正在查询状态...');

      const taskId = loadTaskId(taskFolderPath);
      if (!taskId) {
        throw new Error('任务文件夹存在但未找到 taskId.txt');
      }

      // 检查是否已有图片文件
      if (hasImages(taskFolderPath)) {
        const existingImages = getImagesInFolder(taskFolderPath);
        console.error(`任务已完成，图片已存在:`);
        existingImages.forEach(img => console.error(`  - ${img}`));

        const successResult = {
          success: true,
          prompt: options.prompt,
          version: options.version,
          ratio: options.ratio,
          count: options.count,
          taskId,
          images: existingImages,
          outputDir: taskFolderPath
        };
        console.log(JSON.stringify(successResult, null, 2));
        return;
      }

      // 无图片，查询任务状态
      console.error(`任务ID: ${taskId}`);
      console.error('正在查询任务状态...');

      try {
        const result = await waitForTask(accessKey, secretKey, reqKey, taskId, securityToken);

        // 检查是否有 base64 图片数据
        const base64Data = result?.data?.binary_data_base64;
        if (base64Data && base64Data.length > 0) {
          console.error(`任务完成，正在保存 ${base64Data.length} 张图片...`);
          const savedPaths = saveBase64Images(taskFolderPath, base64Data);

          console.error('任务已完成，图片保存路径:');
          savedPaths.forEach(p => console.error(`  - ${p}`));

          const successResult = {
            success: true,
            prompt: options.prompt,
            version: options.version,
            ratio: options.ratio,
            count: options.count,
            taskId,
            images: savedPaths,
            outputDir: taskFolderPath
          };
          console.log(JSON.stringify(successResult, null, 2));
        } else {
          console.error('任务完成但未返回图片数据');
          const successResult = {
            success: true,
            prompt: options.prompt,
            version: options.version,
            ratio: options.ratio,
            count: options.count,
            taskId,
            images: [],
            outputDir: taskFolderPath
          };
          console.log(JSON.stringify(successResult, null, 2));
        }
      } catch (waitErr: any) {
        if (waitErr.message?.includes('超时')) {
          console.error(`任务未完成，TaskId: ${taskId}`);
          process.exit(0);
        } else {
          throw waitErr;
        }
      }
    } else {
      // 新任务 - 提交但不等待
      if (options.debug) {
        console.error('请求体:', JSON.stringify(body, null, 2));
      }

      console.error('提交新任务...');
      const { taskId, requestId } = await submitTask(accessKey, secretKey, reqKey, body, securityToken);

      // 创建文件夹并保存任务信息
      fs.mkdirSync(taskFolderPath, { recursive: true });

      const paramData = {
        prompt: options.prompt,
        version: options.version,
        ratio: options.ratio,
        count: options.count,
        req_key: reqKey,
        timestamp: new Date().toISOString()
      };

      saveTaskInfo(taskFolderPath, paramData, { taskId, requestId }, taskId);

      console.error(`任务已提交，TaskId: ${taskId}`);

      // 如果需要等待任务完成（可以添加 --wait 选项）
      // 但目前按照需求只提交不等待
      const result = {
        success: true,
        submitted: true,
        prompt: options.prompt,
        version: options.version,
        ratio: options.ratio,
        count: options.count,
        taskId,
        folder: taskFolderPath,
        message: '任务已提交，请稍后使用相同提示词查询结果'
      };
      console.log(JSON.stringify(result, null, 2));
    }

  } catch (err: any) {
    if (err.message === 'MISSING_CREDENTIALS') {
      outputError('MISSING_CREDENTIALS', '请设置环境变量 VOLCENGINE_AK 和 VOLCENGINE_SK');
    } else {
      outputError(err.code || 'UNKNOWN_ERROR', err.message || '未知错误');
    }
  }
}

main();
```

### scripts/text2video.ts

```typescript
#!/usr/bin/env ts-node
/**
 * 文生视频脚本 - Text to Video
 * 支持即梦AI v3.0 文生视频API
 *
 * 用法: ts-node text2video.ts "提示词" [选项]
 *
 * 选项:
 *   --ratio <宽高比>         视频宽高比 (默认: 9:16)
 *   --duration <时长>        视频时长: 5 或 10 秒 (默认: 5)
 *   --fps <帧率>             视频帧率: 24 或 30 (默认: 24)
 *   --output <目录>          视频下载目录 (默认: ./output)
 *   --no-download            不下载视频，只返回URL
 *   --wait                   等待任务完成
 *   --debug                  开启调试模式
 *
 * 示例:
 *   ts-node text2video.ts "一只可爱的猫咪在草地上奔跑"
 *   ts-node text2video.ts "元宵节灯笼" --ratio 9:16 --duration 5
 *   ts-node text2video.ts "科幻城市夜景" --ratio 16:9 --duration 10 --fps 30
 */

import * as path from 'path';
import * as fs from 'fs';
import * as crypto from 'crypto';
import axios from 'axios';
import {
  REQ_KEYS,
  VALID_VIDEO_RATIOS,
  getCredentials,
  outputError,
  generateOpenApiSignature,
  jsonStringify,
  API_ENDPOINT,
  VERSION
} from './common';

// 视频使用与图片相同的 API Action，通过 req_key 区分服务类型
const VIDEO_SUBMIT_ACTION = 'JimengT2IV31SubmitTask';
const VIDEO_QUERY_ACTION = 'JimengT2IV31GetResult';

// 视频 API 响应类型
interface VideoApiResponse {
  ResponseMetadata?: {
    RequestId: string;
    Action: string;
    Version: string;
    Service: string;
    Region: string;
    Error?: {
      Code: string;
      Message: string;
    };
  };
  Result?: {
    code: number;
    message: string;
    request_id: string;
    status: number;
    time_elapsed: string;
    data: {
      task_id?: string;
      status?: 'done' | 'processing' | 'failed' | 'in_queue' | 'generating' | 'not_found' | 'expired';
      video_url?: string;
      // 其他可能的字段
      resp_data?: string;
      urls?: string[];
      vid?: string[];
      aigc_meta_tagged?: boolean;
      binary_data_base64?: string[];
      image_urls?: string[] | null;
    };
  };
}

interface Text2VideoOptions {
  prompt: string;
  ratio: string;
  duration: 5 | 10;
  fps: 24 | 30;
  outputDir: string;
  download: boolean;
  wait: boolean;
  debug: boolean;
}

/**
 * 提交视频任务
 */
async function submitVideoTask(
  accessKey: string,
  secretKey: string,
  reqKey: string,
  body: Record<string, any>,
  securityToken?: string
): Promise<{ taskId: string; requestId: string }> {
  const datetime = new Date().toISOString().replace(/[:-]|\.\d{3}/g, '');
  const date = datetime.substring(0, 8);

  const payload = jsonStringify(body);

  const queryString = generateOpenApiSignature(
    accessKey, secretKey, VIDEO_SUBMIT_ACTION, VERSION, body, datetime, date, securityToken
  );

  const url = `${API_ENDPOINT}?${queryString}`;

  if (process.env.DEBUG) {
    console.error('Debug - Request URL:', url.slice(0, 200) + '...');
    console.error('Debug - Request Body:', payload);
  }

  let response: any;
  try {
    response = await axios.post<VideoApiResponse>(
      url,
      payload,
      {
        headers: {
          'Content-Type': 'application/json; charset=utf-8'
        },
        timeout: 30000
      }
    );
  } catch (err: any) {
    if (err.response) {
      console.error('Response Status:', err.response.status);
      console.error('Response Body:', JSON.stringify(err.response.data, null, 2));
      const respData = err.response.data;
      if (respData?.ResponseMetadata?.Error) {
        const error = respData.ResponseMetadata.Error;
        throw new Error(`${error.Code}: ${error.Message}`);
      }
    }
    throw err;
  }

  const requestId = response.data.ResponseMetadata?.RequestId || '';

  if (response.data.ResponseMetadata?.Error) {
    const error = response.data.ResponseMetadata.Error;
    throw new Error(`${error.Code}: ${error.Message}`);
  }

  const taskId = response.data.Result?.data?.task_id;
  if (!taskId) {
    console.error('Response Body:', JSON.stringify(response.data, null, 2));
    throw new Error('提交任务失败：响应中未包含 task_id');
  }

  return { taskId, requestId };
}

/**
 * 查询视频任务状态
 */
async function queryVideoTask(
  accessKey: string,
  secretKey: string,
  reqKey: string,
  taskId: string,
  securityToken?: string
): Promise<VideoApiResponse['Result']> {
  const datetime = new Date().toISOString().replace(/[:-]|\.\d{3}/g, '');
  const date = datetime.substring(0, 8);

  // 查询时需要 task_id 和 req_key
  const body: Record<string, any> = {
    req_key: reqKey,
    task_id: taskId
  };

  const payload = jsonStringify(body);

  if (process.env.DEBUG) {
    console.error('Debug - Query Body:', payload);
  }

  const queryString = generateOpenApiSignature(
    accessKey, secretKey, VIDEO_QUERY_ACTION, VERSION, body, datetime, date, securityToken
  );

  const url = `${API_ENDPOINT}?${queryString}`;

  try {
    const response = await axios.post<VideoApiResponse>(
      url,
      payload,
      {
        headers: {
          'Content-Type': 'application/json; charset=utf-8'
        },
        timeout: 30000
      }
    );

    if (response.data.ResponseMetadata?.Error) {
      const error = response.data.ResponseMetadata.Error;
      throw new Error(`${error.Code}: ${error.Message}`);
    }

    return response.data.Result;
  } catch (err: any) {
    if (err.response) {
      console.error('Query Error Response:', JSON.stringify(err.response.data, null, 2));
    }
    throw err;
  }
}

/**
 * 轮询等待视频任务完成
 */
async function waitForVideoTask(
  accessKey: string,
  secretKey: string,
  reqKey: string,
  taskId: string,
  securityToken?: string,
  maxAttempts: number = 60,
  intervalMs: number = 5000
): Promise<VideoApiResponse['Result']> {
  for (let attempt = 1; attempt <= maxAttempts; attempt++) {
    if (process.env.DEBUG) {
      console.error(`[${attempt}/${maxAttempts}] 查询任务状态...`);
    }

    const result = await queryVideoTask(accessKey, secretKey, reqKey, taskId, securityToken);

    if (result?.data?.status === 'done') {
      if (process.env.DEBUG) {
        console.error('任务完成！');
      }
      return result;
    }

    if (result?.data?.status === 'failed') {
      throw new Error('任务执行失败');
    }

    if (attempt < maxAttempts) {
      if (process.env.DEBUG) {
        console.error(`任务处理中，${intervalMs / 1000}秒后重试...`);
      }
      await new Promise(resolve => setTimeout(resolve, intervalMs));
    }
  }

  throw new Error(`任务超时，在 ${maxAttempts} 次尝试后仍未完成`);
}

function parseArgs(): Text2VideoOptions {
  const args = process.argv.slice(2);

  if (args.length < 1) {
    console.error('用法: ts-node text2video.ts "提示词" [选项]');
    console.error('');
    console.error('选项:');
    console.error('  --ratio <宽高比>         视频宽高比 (默认: 9:16)');
    console.error('  --duration <时长>        视频时长: 5 或 10 秒 (默认: 5)');
    console.error('  --fps <帧率>             视频帧率: 24 或 30 (默认: 24)');
    console.error('  --output <目录>          视频下载目录 (默认: ./output)');
    console.error('  --no-download            不下载视频，只返回URL');
    console.error('  --wait                   等待任务完成');
    console.error('  --debug                  开启调试模式');
    console.error('');
    console.error('支持的宽高比: ' + VALID_VIDEO_RATIOS.join(', '));
    console.error('');
    console.error('环境变量:');
    console.error('  VOLCENGINE_AK  火山引擎 Access Key');
    console.error('  VOLCENGINE_SK  火山引擎 Secret Key');
    process.exit(1);
  }

  const prompt = args[0];
  let ratio = '9:16';
  let duration: 5 | 10 = 5;
  let fps: 24 | 30 = 24;
  let outputDir = './output';
  let download = true;
  let wait = false;
  let debug = false;

  for (let i = 1; i < args.length; i++) {
    switch (args[i]) {
      case '--ratio':
        ratio = args[++i];
        if (!VALID_VIDEO_RATIOS.includes(ratio)) {
          throw new Error(`不支持的宽高比: ${ratio}，支持的值: ${VALID_VIDEO_RATIOS.join(', ')}`);
        }
        break;
      case '--duration':
        const d = parseInt(args[++i], 10);
        if (d !== 5 && d !== 10) {
          throw new Error('duration 必须是 5 或 10');
        }
        duration = d as 5 | 10;
        break;
      case '--fps':
        const f = parseInt(args[++i], 10);
        if (f !== 24 && f !== 30) {
          throw new Error('fps 必须是 24 或 30');
        }
        fps = f as 24 | 30;
        break;
      case '--output':
        outputDir = args[++i];
        break;
      case '--no-download':
        download = false;
        break;
      case '--wait':
        wait = true;
        break;
      case '--debug':
        debug = true;
        process.env.DEBUG = 'true';
        break;
    }
  }

  return { prompt, ratio, duration, fps, outputDir, download, wait, debug };
}

/**
 * 计算字符串的 MD5 哈希值
 */
function md5Hash(str: string): string {
  return crypto.createHash('md5').update(str, 'utf8').digest('hex');
}

/**
 * 清理路径，防止路径遍历攻击
 * 移除 ../ 和 ./ 等危险路径段
 */
function sanitizePath(inputPath: string): string {
  // 规范化路径
  const normalized = path.normalize(inputPath);
  // 移除任何以 .. 开头的路径（尝试跳出目录）
  const cleaned = normalized.replace(/^(\.\.[\/\\])+/, '');
  // 确保路径不以 / 或 \ 开头（绝对路径）
  if (cleaned.startsWith('/') || cleaned.startsWith('\\')) {
    throw new Error('不允许使用绝对路径');
  }
  return cleaned;
}

/**
 * 获取任务文件夹路径
 * 使用 md5(提示词+参数) 作为子文件夹名
 * 包含路径遍历防护
 */
function getTaskFolderPath(prompt: string, ratio: string, duration: number, fps: number, baseOutputDir: string): string {
  const hashInput = `${prompt}_${ratio}_${duration}_${fps}`;
  const hash = md5Hash(hashInput);
  const cwd = process.cwd();
  // 清理用户输入的路径，防止路径遍历
  const safeOutputDir = sanitizePath(baseOutputDir);
  const fullPath = path.join(cwd, safeOutputDir, 'video', hash);
  // 验证最终路径确实在 cwd 之下（额外的安全检查）
  const resolvedCwd = path.resolve(cwd);
  const resolvedPath = path.resolve(fullPath);
  if (!resolvedPath.startsWith(resolvedCwd + path.sep) && resolvedPath !== resolvedCwd) {
    throw new Error('路径安全检查失败：输出目录必须在当前工作目录内');
  }
  return fullPath;
}

/**
 * 保存任务信息到文件夹
 */
function saveTaskInfo(folderPath: string, params: any, response: any, taskId: string): void {
  if (!fs.existsSync(folderPath)) {
    fs.mkdirSync(folderPath, { recursive: true });
  }

  const paramPath = path.join(folderPath, 'param.json');
  fs.writeFileSync(paramPath, JSON.stringify(params, null, 2), 'utf8');

  const responsePath = path.join(folderPath, 'response.json');
  fs.writeFileSync(responsePath, JSON.stringify(response, null, 2), 'utf8');

  const taskIdPath = path.join(folderPath, 'taskId.txt');
  fs.writeFileSync(taskIdPath, taskId, 'utf8');
}

/**
 * 读取已保存的任务ID
 */
function loadTaskId(folderPath: string): string | null {
  const taskIdPath = path.join(folderPath, 'taskId.txt');
  if (fs.existsSync(taskIdPath)) {
    return fs.readFileSync(taskIdPath, 'utf8').trim();
  }
  return null;
}

/**
 * 检查文件夹中是否已有视频文件
 */
function hasVideo(folderPath: string): boolean {
  if (!fs.existsSync(folderPath)) {
    return false;
  }
  const files = fs.readdirSync(folderPath);
  return files.some(file => {
    const ext = path.extname(file).toLowerCase();
    return ext === '.mp4' || ext === '.mov' || ext === '.avi';
  });
}

/**
 * 获取文件夹中的视频文件路径
 */
function getVideoInFolder(folderPath: string): string | null {
  if (!fs.existsSync(folderPath)) {
    return null;
  }
  const files = fs.readdirSync(folderPath);
  const videoFiles = files.filter(file => {
    const ext = path.extname(file).toLowerCase();
    return ext === '.mp4' || ext === '.mov' || ext === '.avi';
  });
  return videoFiles.length > 0 ? path.join(folderPath, videoFiles[0]) : null;
}

/**
 * 下载视频到本地
 */
async function downloadVideo(url: string, outputPath: string): Promise<string> {
  const response = await axios.get(url, {
    responseType: 'arraybuffer',
    timeout: 120000
  });

  const dir = path.dirname(outputPath);
  if (!fs.existsSync(dir)) {
    fs.mkdirSync(dir, { recursive: true });
  }

  fs.writeFileSync(outputPath, Buffer.from(response.data));
  return outputPath;
}

async function main(): Promise<void> {
  try {
    const { accessKey, secretKey, securityToken } = getCredentials();
    const options = parseArgs();

    // 文生视频使用固定的 req_key
    const reqKey = REQ_KEYS.T2V_V30_1080P;

    // 构建请求体 - 文生视频
    // aspect_ratio 需要是字符串格式，如 "9:16"
    const body: Record<string, any> = {
      req_key: reqKey,
      prompt: options.prompt,
      aspect_ratio: options.ratio,
      duration: options.duration,
      fps: options.fps
    };

    // 计算任务文件夹路径（用于保存任务状态）
    const taskFolderPath = getTaskFolderPath(
      options.prompt,
      options.ratio,
      options.duration,
      options.fps,
      options.outputDir
    );

    // 检查任务文件夹是否已存在
    if (fs.existsSync(taskFolderPath)) {
      const taskId = loadTaskId(taskFolderPath);
      if (taskId) {
        console.error(`发现已有任务，TaskId: ${taskId}，正在查询状态...`);

        try {
          const result = await queryVideoTask(accessKey, secretKey, reqKey, taskId, securityToken);
          const status = result?.data?.status;
          const videoUrl = result?.data?.video_url;

          if (status === 'done' && videoUrl) {
            const successResult = {
              success: true,
              prompt: options.prompt,
              ratio: options.ratio,
              duration: options.duration,
              fps: options.fps,
              taskId,
              videoUrl,
              data: result?.data
            };
            console.log(JSON.stringify(successResult, null, 2));
            return;
          } else if (status === 'processing' || status === 'in_queue' || status === 'generating') {
            console.error(`任务处理中，当前状态: ${status}，TaskId: ${taskId}`);
            const pendingResult = {
              success: true,
              pending: true,
              prompt: options.prompt,
              ratio: options.ratio,
              duration: options.duration,
              fps: options.fps,
              taskId,
              status,
              message: '任务处理中，请稍后使用相同提示词查询结果'
            };
            console.log(JSON.stringify(pendingResult, null, 2));
            return;
          }
        } catch (err: any) {
          // 查询失败，继续提交新任务
          console.error('查询已有任务失败，将提交新任务...');
        }
      }
    }

    // 新任务 - 提交
    if (options.debug) {
      console.error('请求体:', JSON.stringify(body, null, 2));
    }

    console.error('提交新任务...');
    const { taskId, requestId } = await submitVideoTask(accessKey, secretKey, reqKey, body, securityToken);

    // 创建文件夹并保存任务信息
    fs.mkdirSync(taskFolderPath, { recursive: true });

    const paramData = {
      prompt: options.prompt,
      ratio: options.ratio,
      duration: options.duration,
      fps: options.fps,
      req_key: reqKey,
      timestamp: new Date().toISOString()
    };

    saveTaskInfo(taskFolderPath, paramData, { taskId, requestId }, taskId);

    console.error(`任务已提交，TaskId: ${taskId}`);

    // 如果指定了 --wait，等待任务完成
    if (options.wait) {
      console.error('等待任务完成...');
      try {
        const result = await waitForVideoTask(accessKey, secretKey, reqKey, taskId, securityToken);

        const videoUrl = result?.data?.video_url;
        if (videoUrl) {
          const successResult = {
            success: true,
            prompt: options.prompt,
            ratio: options.ratio,
            duration: options.duration,
            fps: options.fps,
            taskId,
            videoUrl,
            data: result?.data
          };
          console.log(JSON.stringify(successResult, null, 2));
        } else {
          console.error(`任务未完成，TaskId: ${taskId}`);
          const pendingResult = {
            success: true,
            pending: true,
            prompt: options.prompt,
            ratio: options.ratio,
            duration: options.duration,
            fps: options.fps,
            taskId,
            message: '任务未完成，请稍后使用相同提示词查询结果'
          };
          console.log(JSON.stringify(pendingResult, null, 2));
        }
      } catch (waitErr: any) {
        console.error(`任务未完成，TaskId: ${taskId}`);
        process.exit(0);
      }
    } else {
      // 只提交，不等待
      const result = {
        success: true,
        submitted: true,
        prompt: options.prompt,
        ratio: options.ratio,
        duration: options.duration,
        fps: options.fps,
        taskId,
        folder: taskFolderPath,
        message: '任务已提交，请稍后使用相同提示词查询结果'
      };
      console.log(JSON.stringify(result, null, 2));
    }

  } catch (err: any) {
    if (err.message === 'MISSING_CREDENTIALS') {
      outputError('MISSING_CREDENTIALS', '请设置环境变量 VOLCENGINE_AK 和 VOLCENGINE_SK');
    } else {
      outputError(err.code || 'UNKNOWN_ERROR', err.message || '未知错误');
    }
  }
}

main();
```

### skill.yaml

```yaml
name: jimeng-ai
description: 基于火山引擎即梦AI的文生图/文生视频能力，支持通过文本描述生成图片和视频
version: 1.3.3

requirements:
  env:
    - name: VOLCENGINE_AK
      description: 火山引擎 Access Key
      required: true
    - name: VOLCENGINE_SK
      description: 火山引擎 Secret Key（永久凭证必需）
      required: false
    - name: VOLCENGINE_TOKEN
      description: 安全令牌（临时凭证 STS 必需）
      required: false
  
  note: |
    使用临时凭证（AKTP 开头）时，可以只使用 AK + Token，不需要 SK。
    获取方式：登录火山引擎控制台 → 访问控制 → 密钥管理

scripts:
  text2image: npx ts-node scripts/text2image.ts
  text2video: npx ts-node scripts/text2video.ts
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "commonjs",
    "lib": ["ES2020"],
    "outDir": "./dist",
    "rootDir": "./",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "moduleResolution": "node"
  },
  "include": ["scripts/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

