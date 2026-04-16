---
name: gemini-image-generator
description: >
  通过 Gemini 模型实现文生图、图片编辑与多图合成，支持 OpenAI 兼容和 Google 原生两种 API 格式，可自定义端点和密钥。
metadata:
  openclaw:
    emoji: "🎨"
    category: creative
    homepage: "https://github.com/wangyan/gemini-image-generator"
    requires:
      bins:
        - python3
        - uv
      env:
        - GEMINI_BASE_URL
    primaryEnv: GEMINI_API_KEY
    tags:
      - nano-banana-pro
      - image-generation
      - gemini3-pro-image
      - text-to-image
      - image-editing
      - openai-compatible
---

# Gemini Image Generator

通过 Gemini 模型实现文生图、图片编辑与多图合成，支持 OpenAI 兼容和 Google 原生两种 API 格式，可自定义端点和密钥。

## 快速开始

### 1. 安装技能

**方式 A：通过 ClawHub 安装（推荐）**

```bash
clawhub install gemini-image-generator
```

默认安装到 OpenClaw 工作区的 `{workspace}/skills/` 目录下。如需安装到全局目录 `~/.openclaw/skills/`，可指定 `--workdir`：

```bash
clawhub install gemini-image-generator --workdir ~/.openclaw
```

**方式 B：手动安装**

将技能目录复制到以下任一位置：

- `~/.openclaw/skills/gemini-image-generator/` — 全局可用
- `{workspace}/skills/gemini-image-generator/` — 仅当前工作区可用
- 自定义目录 — 需在 `openclaw.json` 中配置 `skills.load.extraDirs`（见下方说明）

```jsonc
{
  "skills": {
    "load": {
      "extraDirs": ["/path/to/your/skills"]  // 数组，可配多个目录
    }
  }
}
```

### 2. 安装依赖

- `python3`（>=3.10）
- `uv`（Python 包管理器）

```bash
# macOS
brew install python3 uv

# Linux (Debian/Ubuntu)
sudo apt install python3
curl -LsSf https://astral.sh/uv/install.sh | sh
```

> 国内用户安装 `uv` 可能会遇到网络问题，请自行[下载安装](https://github.com/astral-sh/uv/releases)。

### 3. 配置

编辑 `~/.openclaw/openclaw.json`，在 `skills.entries` 中添加：

```jsonc
{
  "skills": {
    "entries": {
      "gemini-image-generator": {
        "enabled": true,
        "apiKey": "your-api-key",                  // 必填：Gemini API 密钥
        "env": {
          "GEMINI_BASE_URL": "https://your-provider.com/v1", // 必填：API 端点
          "GEMINI_MODEL": "gemini-3-pro-preview",             // 可选：模型名称
          "GEMINI_API_FORMAT": "openai",           // 可选：openai（默认）或 google
          "GEMINI_TIMEOUT": "300",                 // 可选：超时秒数
          "GEMINI_OUTPUT_DIR": "images"            // 可选：输出目录，
        }
      }
    }
  }
}
```

### 4. 验证安装

```bash
openclaw skills info gemini-image-generator
```

看到 `gemini-image-generator` 状态为 `✓ ready` 即安装成功。如果显示 `✗ missing`，请检查 `python3`、`uv` 是否在 PATH 中，以及 `GEMINI_API_KEY` 和 `GEMINI_BASE_URL` 是否已配置。

## 使用方法

### 生成图片

```bash
uv run {baseDir}/scripts/generate_image.py --prompt "图片描述" --filename "output.png"
```

### 编辑图片（单图）

```bash
uv run {baseDir}/scripts/generate_image.py --prompt "编辑指令" --filename "edited.png" -i "/path/input.png" --resolution 2K
```

### 合成多张图片（最多 14 张）

```bash
uv run {baseDir}/scripts/generate_image.py --prompt "合成指令" --filename "composed.png" -i img1.png -i img2.png -i img3.png
```

### 指定自定义端点

```bash
uv run {baseDir}/scripts/generate_image.py --prompt "描述" --filename "output.png" \
  --base-url "https://example.com/v1" --api-key "sk-xxx" --model "gemini-3-pro-preview"
```

### 使用 Google 原生格式

```bash
uv run {baseDir}/scripts/generate_image.py --prompt "描述" --filename "output.png" --api-format google
```

## 配置参考

优先级：命令行参数 > 环境变量（由 `skills.entries.gemini-image-generator.env` 注入）

| 参数 | 环境变量 | 说明 |
|------|---------|------|
| `--api-key` / `-k` | `apiKey`（通过 primaryEnv 注入） | API 密钥（必填） |
| `--base-url` / `-b` | `GEMINI_BASE_URL` | API 端点 URL（必填） |
| `--model` / `-m` | `GEMINI_MODEL` | 模型名称（默认 `gemini-3-pro-preview`） |
| `--api-format` / `-F` | `GEMINI_API_FORMAT` | `openai`（默认）或 `google` |
| `--timeout` / `-t` | `GEMINI_TIMEOUT` | 超时秒数（默认 300） |
| `--resolution` / `-r` | `GEMINI_RESOLUTION` | `1K`（默认）、`2K`、`4K` |
| `--output-dir` / `-o` | `GEMINI_OUTPUT_DIR` | 输出目录（默认 `images`） |

其他可选参数：

- `--input-image` / `-i`：输入图片路径（可重复，最多 14 张）
- `--quality`：`standard`（默认）或 `hd`
- `--style`：`natural`（默认）或 `vivid`
- `--verbose` / `-v`：输出详细调试信息

## 注意事项

- 文件名使用时间戳格式：`yyyy-mm-dd-hh-mm-ss-name.png`
- 脚本输出 `MEDIA:` 行供 OpenClaw 自动附件到聊天
- 不要回读图片内容，只报告保存路径
- 编辑模式下未指定分辨率时，自动根据输入图片尺寸推断
- 内置 429 限流和超时自动重试（最多 3 次）
- API 响应格式详见 [references/api-formats.md](references/api-formats.md)

## [Additional Markdown]

### references/api-formats.md

# API 格式参考

本技能支持两种 API 格式调用 Gemini 图片生成模型（如 `gemini-3-pro-image-preview`）。通过 `--api-format` / `-F` / `GEMINI_API_FORMAT` 切换。

## OpenAI 兼容格式（默认）

适用于提供 OpenAI 兼容接口的第三方代理（如 cliproxy、one-api 等）。脚本通过 `httpx` 直接发送 HTTP 请求。

### 请求格式

**文生图（纯文本提示）：**

```http
POST {baseUrl}/chat/completions
Authorization: Bearer {apiKey}
Content-Type: application/json

{
  "model": "gemini-3-pro-image-preview",
  "messages": [
    {"role": "user", "content": "一只戴着礼帽的橘猫，水彩风格"}
  ],
  "max_tokens": 4096,
  "temperature": 1.0
}
```

> 纯文本提示时，`content` 为字符串；带图片时，`content` 为数组。

**图片编辑（单图 + 文本指令）：**

输入图片以 base64 编码的 data URL 传入，文本指令放在最后：

```json
{
  "model": "gemini-3-pro-image-preview",
  "messages": [{
    "role": "user",
    "content": [
      {
        "type": "image_url",
        "image_url": {"url": "data:image/png;base64,iVBORw0KGgo..."}
      },
      {"type": "text", "text": "把背景改成星空"}
    ]
  }],
  "max_tokens": 4096,
  "temperature": 1.0
}
```

**多图合成（最多 14 张图 + 文本指令）：**

```json
{
  "model": "gemini-3-pro-image-preview",
  "messages": [{
    "role": "user",
    "content": [
      {"type": "image_url", "image_url": {"url": "data:image/png;base64,..."}},
      {"type": "image_url", "image_url": {"url": "data:image/png;base64,..."}},
      {"type": "text", "text": "将这两张图片合成为一张全景图"}
    ]
  }],
  "max_tokens": 4096,
  "temperature": 1.0
}
```

**分辨率与风格控制：**

OpenAI 兼容格式没有原生的分辨率参数，脚本通过在提示词末尾追加标记实现：

```
用户提示词原文
[Resolution: 2K]
[Quality: high detail]
[Style: vivid, vibrant colors]
```

这些标记由 `--resolution`、`--quality`、`--style` 参数自动生成，无需手动添加。

### 响应格式

不同代理服务返回的响应结构可能不同。脚本按以下顺序依次尝试解析（匹配到第一个即返回）：

**格式 A：`message.images` 数组**

部分代理（如 cliproxy）将图片放在独立的 `images` 字段中：

```json
{
  "choices": [{
    "message": {
      "content": "这是一只戴着礼帽的橘猫",
      "images": [
        {
          "type": "image_url",
          "image_url": {"url": "data:image/png;base64,iVBORw0KGgo..."}
        }
      ]
    }
  }]
}
```

脚本提取逻辑（按优先级）：
1. `images[].image_url.url` → 解码 base64 data URL
2. `images[].base64` → 直接解码 base64 字符串
3. `images[].url` → 作为图片下载链接返回

**格式 B：`content` 数组含 `image_url`**

图片和文本混合在 `content` 数组中：

```json
{
  "choices": [{
    "message": {
      "content": [
        {"type": "text", "text": "这是生成的图片"},
        {
          "type": "image_url",
          "image_url": {"url": "data:image/png;base64,iVBORw0KGgo..."}
        }
      ]
    }
  }]
}
```

脚本提取逻辑：遍历 `content` 数组，找到 `type: "image_url"` 的项，解码其 data URL。

> 注意：脚本仅处理 `data:image/...;base64,...` 格式的 URL，不支持普通 HTTP 图片链接。

**格式 C：`content` 数组含 `image` 对象**

图片以独立的 `image` 对象返回：

```json
{
  "choices": [{
    "message": {
      "content": [
        {"type": "text", "text": "这是生成的图片"},
        {
          "type": "image",
          "image": {"base64": "iVBORw0KGgo...", "mime_type": "image/png"}
        }
      ]
    }
  }]
}
```

脚本提取逻辑（按优先级）：
1. `image.base64` → 直接解码
2. `image.url` → 作为图片下载链接返回

**格式 E：`content` 为 data URL 字符串**

部分代理直接将 base64 图片作为 `content` 字符串返回：

```json
{
  "choices": [{
    "message": {
      "content": "data:image/png;base64,iVBORw0KGgo..."
    }
  }]
}
```

脚本提取逻辑：检测 `content` 字符串以 `data:image` 开头，直接解码。

**格式 D：DALL-E 风格（`data[].b64_json`）**

兼容 OpenAI Images API 的响应格式（无 `choices` 包装）：

```json
{
  "data": [
    {
      "b64_json": "iVBORw0KGgo...",
      "revised_prompt": "A ginger cat wearing a top hat, watercolor style"
    }
  ]
}
```

脚本提取逻辑（按优先级）：
1. `data[].b64_json` → 直接解码
2. `data[].url` → 作为图片下载链接，通过 `httpx.get` 下载并保存

### 解析优先级总结

```
格式 A（message.images）
  ↓ 未匹配
格式 B/C/E（message.content 数组或字符串）
  ↓ 未匹配
格式 D（data[].b64_json / data[].url）
  ↓ 未匹配
输出文本响应，返回空结果
```

### 错误处理与重试

| 场景 | 处理方式 |
|------|---------|
| HTTP 200 | 正常解析响应 |
| HTTP 429（限流） | 自动重试，间隔 10s → 20s → 40s，最多 3 次 |
| 请求超时（`ReadTimeout`） | 同上重试策略，失败后建议增加 `--timeout` |
| 连接失败（`ConnectError`） | 直接报错退出，请检查网络或端点地址 |
| 其他 HTTP 错误 | 输出状态码和响应体，直接退出 |
| 响应中无图片数据 | 输出模型文本响应（如有），提示使用 `--verbose` 排查 |

## Google 原生格式

适用于直接调用 Google Gemini API 或兼容 Google API 结构的第三方服务。脚本通过 `google-genai` SDK 调用。

### 请求方式

```python
from google import genai
from google.genai import types

client = genai.Client(
    api_key="your-api-key",
    http_options={"base_url": "https://your-provider.com"}  # 可选，自定义端点
)
```

**文生图：**

```python
response = client.models.generate_content(
    model="gemini-3-pro-image-preview",
    contents="一只戴着礼帽的橘猫，水彩风格",
    config=types.GenerateContentConfig(
        response_modalities=["TEXT", "IMAGE"],
        image_config=types.ImageConfig(image_size="1K"),  # 可选：1K / 2K / 4K
    ),
)
```

**图片编辑（传入 PIL Image 对象）：**

```python
from PIL import Image
input_img = Image.open("input.png")

response = client.models.generate_content(
    model="gemini-3-pro-image-preview",
    contents=[input_img, "把背景改成星空"],
    config=types.GenerateContentConfig(
        response_modalities=["TEXT", "IMAGE"],
        image_config=types.ImageConfig(image_size="2K"),
    ),
)
```

**多图合成：**

```python
img1 = Image.open("photo1.png")
img2 = Image.open("photo2.png")

response = client.models.generate_content(
    model="gemini-3-pro-image-preview",
    contents=[img1, img2, "将这两张照片合成为一张全景图"],
    config=types.GenerateContentConfig(
        response_modalities=["TEXT", "IMAGE"],
    ),
)
```

> `contents` 中 PIL Image 对象和文本可以任意混合，文本建议放在最后。

### 响应结构

响应为多模态内容，`response.parts` 中包含 `text` 和 `inline_data` 两种类型：

```python
for part in response.parts:
    if part.text is not None:
        print(part.text)           # 模型的文本描述（可能为空）
    elif part.inline_data is not None:
        image_bytes = part.inline_data.data       # bytes 或 base64 字符串
        mime_type = part.inline_data.mime_type     # 通常为 "image/png"
```

> 脚本会自动处理 `inline_data.data` 为 `bytes` 或 base64 `str` 两种情况。如果是字符串，先 base64 解码再保存。

### 与 OpenAI 格式的区别

| 特性 | OpenAI 兼容格式 | Google 原生格式 |
|------|---------------|---------------|
| 网络库 | `httpx`（直接 HTTP 请求） | `google-genai` SDK |
| 认证方式 | `Authorization: Bearer` 请求头 | SDK 内置 API Key 管理 |
| 图片输入 | base64 data URL 字符串 | PIL Image 对象（自动序列化） |
| 图片输出 | 四种格式自动识别（A/B/C/D/E） | `inline_data.data` 统一格式 |
| 自定义端点 | `--base-url` 拼接 `/chat/completions` | `http_options.base_url` |
| 分辨率控制 | 提示词末尾追加 `[Resolution: 2K]` | `ImageConfig(image_size="2K")` 原生参数 |
| 重试机制 | 脚本内置（429 + 超时，最多 3 次） | 依赖 SDK 默认行为 |
| 适用场景 | 第三方代理、自建中转 | Google 官方 API、兼容代理 |

## 支持的模型

| 模型 | 说明 |
|------|------|
| `gemini-3-pro-image-preview` | 默认模型，最新一代图片生成能力 |
| `gemini-2.5-flash-image` | 上一代（Nano Banana），速度快、质量好 |
| `gemini-2.0-flash-exp` | 早期实验版本 |

模型名称通过 `--model` / `-m` / `GEMINI_MODEL` 配置，具体可用模型取决于 API 提供商。


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wangyan",
  "slug": "gemini-image-generator",
  "displayName": "Gemini Image Generator",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771612293365,
    "commit": "https://github.com/openclaw/skills/commit/2f9e7bf6a310b1062cc33ebd7d287a06905115c2"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1771591634178,
      "commit": "https://github.com/openclaw/skills/commit/6cc0a2ef2ddc6b9a54178d504009c1976e8c7071"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1771527755990,
      "commit": "https://github.com/openclaw/skills/commit/fd4aaa50eacc7a27d27bbe5af5a4e80f5ee24439"
    }
  ]
}
```

### scripts/generate_image.py

```python
#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "httpx>=0.27.0",
#     "pillow>=10.0.0",
#     "google-genai>=1.0.0",
# ]
# ///
"""
使用 Gemini 模型生成或编辑图片，支持自定义第三方 API 端点。

用法：
    uv run generate_image.py --prompt "图片描述" --filename "output.png"
    uv run generate_image.py --prompt "编辑指令" --filename "edited.png" -i input.png
    uv run generate_image.py --prompt "合成指令" --filename "out.png" -i a.png -i b.png
"""

import argparse
import base64
import json
import os
import sys
import time
from io import BytesIO
from pathlib import Path

MAX_RETRIES = 3
RETRY_DELAYS = [10, 20, 40]  # 秒


# ---------------------------------------------------------------------------
# 配置加载（CLI > 环境变量，环境变量由 openclaw.json skills.entries.env 注入）
# ---------------------------------------------------------------------------

def get_config(args) -> dict:
    """合并配置：CLI 参数 > 环境变量"""
    return {
        "api_key": args.api_key or os.environ.get("GEMINI_API_KEY"),
        "base_url": args.base_url or os.environ.get("GEMINI_BASE_URL"),
        "model": (
            args.model
            or os.environ.get("GEMINI_MODEL", "gemini-3-pro-preview")
        ),
        "api_format": (
            args.api_format
            or os.environ.get("GEMINI_API_FORMAT", "openai")
        ),
        "timeout": (
            args.timeout
            or (int(t) if (t := os.environ.get("GEMINI_TIMEOUT")) else 0)
            or 300
        ),
        "resolution": args.resolution or os.environ.get("GEMINI_RESOLUTION", "1K"),
        "output_dir": args.output_dir or os.environ.get("GEMINI_OUTPUT_DIR", "images"),
    }


# ---------------------------------------------------------------------------
# OpenAI 兼容格式
# ---------------------------------------------------------------------------

def generate_openai(config: dict, prompt: str, input_images: list[bytes],
                    resolution: str, verbose: bool = False) -> tuple:
    """通过 OpenAI 兼容 API 生成图片，返回 (image_bytes, image_url)"""
    import httpx

    base_url = config["base_url"].rstrip("/")
    url = f"{base_url}/chat/completions"

    # 构建消息内容
    if input_images:
        content = []
        for img_data in input_images:
            b64 = base64.b64encode(img_data).decode()
            content.append({
                "type": "image_url",
                "image_url": {"url": f"data:image/png;base64,{b64}"}
            })
        content.append({"type": "text", "text": prompt})
    else:
        content = prompt

    payload = {
        "model": config["model"],
        "messages": [{"role": "user", "content": content}],
        "max_tokens": 4096,
        "temperature": 1.0,
    }

    headers = {
        "Authorization": f"Bearer {config['api_key']}",
        "Content-Type": "application/json",
    }

    if verbose:
        print(f"请求地址：{url}")
        print(f"模型：{config['model']}")
        print(f"超时：{config['timeout']}s")
    sys.stdout.flush()

    # 带重试的请求
    last_error = None
    for attempt in range(MAX_RETRIES + 1):
        try:
            response = httpx.post(url, json=payload, headers=headers,
                                  timeout=config["timeout"])
        except httpx.ReadTimeout:
            last_error = "请求超时"
            if attempt < MAX_RETRIES:
                delay = RETRY_DELAYS[attempt]
                print(f"请求超时（{config['timeout']}s），{delay}s 后重试（第 {attempt + 1}/{MAX_RETRIES} 次）...")
                sys.stdout.flush()
                time.sleep(delay)
                continue
            else:
                print(f"错误：请求超时，已重试 {MAX_RETRIES} 次。建议增加 --timeout 值。",
                      file=sys.stderr)
                sys.exit(1)
        except httpx.ConnectError as e:
            print(f"错误：无法连接到 API 端点: {e}", file=sys.stderr)
            sys.exit(1)

        if response.status_code == 429:
            last_error = response.text
            if attempt < MAX_RETRIES:
                delay = RETRY_DELAYS[attempt]
                print(f"限流 (429)，{delay}s 后重试（第 {attempt + 1}/{MAX_RETRIES} 次）...")
                sys.stdout.flush()
                time.sleep(delay)
                continue
            else:
                print(f"API 限流，已重试 {MAX_RETRIES} 次仍失败: {response.text}",
                      file=sys.stderr)
                sys.exit(1)

        if response.status_code != 200:
            print(f"API 错误 ({response.status_code}): {response.text}",
                  file=sys.stderr)
            sys.exit(1)

        break

    data = response.json()

    if verbose:
        debug = json.dumps(data, indent=2, ensure_ascii=False)
        print(f"响应结构：{debug[:3000]}{'...' if len(debug) > 3000 else ''}")

    return _extract_image(data)


def _extract_image(data: dict) -> tuple:
    """从多种 OpenAI 兼容响应格式中提取图片数据"""
    text_parts: list[str] = []

    try:
        msg = data["choices"][0]["message"]
    except (KeyError, IndexError):
        msg = {}

    # --- 格式 A: message.images 数组 ---
    if "images" in msg and isinstance(msg["images"], list):
        for img in msg["images"]:
            if img.get("type") == "image_url":
                url = img.get("image_url", {}).get("url", "")
                if url.startswith("data:"):
                    b64 = url.split(",", 1)[1]
                    return base64.b64decode(b64), None
            if "base64" in img:
                return base64.b64decode(img["base64"]), None
            if "url" in img:
                return None, img["url"]

    # --- 格式 B/C: message.content 数组或字符串 ---
    content = msg.get("content")
    if isinstance(content, list):
        for part in content:
            ptype = part.get("type", "")

            if ptype == "image_url":
                url = part.get("image_url", {}).get("url", "")
                if url.startswith("data:"):
                    b64 = url.split(",", 1)[1]
                    return base64.b64decode(b64), None

            if ptype == "image":
                img = part.get("image", {})
                if "base64" in img:
                    return base64.b64decode(img["base64"]), None
                if "url" in img:
                    return None, img["url"]

            if ptype == "text":
                t = part.get("text", "")
                if t:
                    text_parts.append(t)

    elif isinstance(content, str):
        if content.startswith("data:image"):
            b64 = content.split(",", 1)[1]
            return base64.b64decode(b64), None
        text_parts.append(content)

    # --- 格式 D: data[].b64_json (DALL-E) ---
    try:
        for item in data.get("data", []):
            if "b64_json" in item:
                return base64.b64decode(item["b64_json"]), None
            if "url" in item:
                return None, item["url"]
    except (KeyError, IndexError):
        pass

    for t in text_parts:
        print(f"模型响应：{t}")

    return None, None


# ---------------------------------------------------------------------------
# Google 原生格式
# ---------------------------------------------------------------------------

def generate_google(config: dict, prompt: str, input_images_pil: list,
                    resolution: str, verbose: bool = False):
    """通过 Google 原生 API 生成图片，返回 image_bytes"""
    from google import genai
    from google.genai import types

    http_options = {}
    if config["base_url"]:
        http_options["base_url"] = config["base_url"]

    client = genai.Client(
        api_key=config["api_key"],
        http_options=http_options if http_options else None,
    )

    contents = [*input_images_pil, prompt] if input_images_pil else prompt

    if verbose:
        print(f"模型：{config['model']}")
        print(f"分辨率：{resolution}")
        if http_options:
            print(f"自定义端点：{http_options['base_url']}")

    response = client.models.generate_content(
        model=config["model"],
        contents=contents,
        config=types.GenerateContentConfig(
            response_modalities=["TEXT", "IMAGE"],
            image_config=types.ImageConfig(image_size=resolution),
        ),
    )

    for part in response.parts:
        if part.text is not None:
            print(f"模型响应：{part.text}")
        elif part.inline_data is not None:
            image_data = part.inline_data.data
            if isinstance(image_data, str):
                image_data = base64.b64decode(image_data)
            return image_data

    return None


# ---------------------------------------------------------------------------
# 图片保存
# ---------------------------------------------------------------------------

def save_image(image_data: bytes, output_path: Path):
    """将图片数据保存为 PNG"""
    from PIL import Image as PILImage

    image = PILImage.open(BytesIO(image_data))
    if image.mode == "RGBA":
        rgb = PILImage.new("RGB", image.size, (255, 255, 255))
        rgb.paste(image, mask=image.split()[3])
        rgb.save(str(output_path), "PNG")
    elif image.mode == "RGB":
        image.save(str(output_path), "PNG")
    else:
        image.convert("RGB").save(str(output_path), "PNG")


def download_and_save(url: str, output_path: Path, timeout: int):
    """从 URL 下载图片并保存"""
    import httpx

    resp = httpx.get(url, timeout=timeout, follow_redirects=True)
    if resp.status_code != 200:
        print(f"错误：下载图片失败 ({resp.status_code})", file=sys.stderr)
        sys.exit(1)
    save_image(resp.content, output_path)


# ---------------------------------------------------------------------------
# 主流程
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="使用 Gemini 模型生成或编辑图片，支持自定义第三方 API 端点",
    )
    parser.add_argument("--prompt", "-p", required=True, help="图片描述或编辑指令")
    parser.add_argument("--filename", "-f", required=True, help="输出文件名")
    parser.add_argument(
        "--input-image", "-i", action="append", dest="input_images",
        metavar="IMAGE", help="输入图片路径（可重复，最多 14 张）",
    )
    parser.add_argument(
        "--resolution", "-r", choices=["1K", "2K", "4K"], help="分辨率（默认 1K）",
    )
    parser.add_argument("--api-key", "-k", help="API 密钥")
    parser.add_argument("--base-url", "-b", help="API 端点 URL")
    parser.add_argument("--model", "-m", help="模型名称")
    parser.add_argument(
        "--api-format", "-F", choices=["openai", "google"], help="API 格式（默认 openai）",
    )
    parser.add_argument("--timeout", "-t", type=int, help="超时秒数")
    parser.add_argument("--output-dir", "-o", help="输出目录（默认 images）")
    parser.add_argument(
        "--quality", choices=["standard", "hd"], default="standard", help="图片质量",
    )
    parser.add_argument(
        "--style", choices=["natural", "vivid"], default="natural", help="风格提示",
    )
    parser.add_argument("--verbose", "-v", action="store_true", help="详细调试输出")

    args = parser.parse_args()
    config = get_config(args)

    # ---- 校验 ----
    if not config["api_key"]:
        print("错误：未提供 API 密钥。", file=sys.stderr)
        print("配置方式：", file=sys.stderr)
        print("  1. --api-key 参数", file=sys.stderr)
        print("  2. GEMINI_API_KEY 环境变量", file=sys.stderr)
        print("  3. ~/.openclaw/openclaw.json → skills.entries.gemini-image-generator.apiKey",
              file=sys.stderr)
        print("     (通过 primaryEnv 自动注入为 GEMINI_API_KEY)", file=sys.stderr)
        sys.exit(1)

    if not config["base_url"]:
        print("错误：未提供 API 端点 URL。", file=sys.stderr)
        print("配置方式：--base-url / GEMINI_BASE_URL / openclaw.json",
              file=sys.stderr)
        sys.exit(1)

    from PIL import Image as PILImage

    # ---- 加载输入图片 ----
    input_images_raw: list[bytes] = []
    input_images_pil = []
    resolution = config["resolution"]

    if args.input_images:
        if len(args.input_images) > 14:
            print(f"错误：输入图片数量（{len(args.input_images)}）超过上限 14 张。",
                  file=sys.stderr)
            sys.exit(1)

        max_dim = 0
        for img_path in args.input_images:
            try:
                img = PILImage.open(img_path)
                input_images_pil.append(img)
                buf = BytesIO()
                img.save(buf, format="PNG")
                input_images_raw.append(buf.getvalue())
                w, h = img.size
                max_dim = max(max_dim, w, h)
                print(f"已加载输入图片：{img_path} ({w}×{h})")
            except Exception as e:
                print(f"错误：无法加载图片 '{img_path}': {e}", file=sys.stderr)
                sys.exit(1)

        # 自动推断分辨率
        if not args.resolution and max_dim > 0:
            if max_dim >= 3000:
                resolution = "4K"
            elif max_dim >= 1500:
                resolution = "2K"
            else:
                resolution = "1K"
            print(f"自动检测分辨率：{resolution}（最大维度 {max_dim}）")

    # ---- 增强提示词 ----
    enhanced_prompt = args.prompt
    if resolution != "1K":
        enhanced_prompt += f"\n[Resolution: {resolution}]"
    if args.quality == "hd":
        enhanced_prompt += "\n[Quality: high detail]"
    if args.style == "vivid":
        enhanced_prompt += "\n[Style: vivid, vibrant colors]"

    # ---- 输出路径 ----
    output_dir = Path(config.get("output_dir", "images"))
    output_path = output_dir / args.filename
    output_path.parent.mkdir(parents=True, exist_ok=True)

    n = len(input_images_raw)
    if n:
        print(f"处理 {n} 张图片，分辨率 {resolution}...")
    else:
        print(f"生成图片，分辨率 {resolution}...")
    sys.stdout.flush()

    # ---- 调用 API ----
    if config["api_format"] == "google":
        image_data = generate_google(
            config, enhanced_prompt, input_images_pil, resolution, args.verbose,
        )
        if not image_data:
            print("错误：模型未生成图片。", file=sys.stderr)
            sys.exit(1)
        save_image(image_data, output_path)
    else:
        image_data, image_url = generate_openai(
            config, enhanced_prompt, input_images_raw, resolution, args.verbose,
        )
        if image_data:
            save_image(image_data, output_path)
        elif image_url:
            download_and_save(image_url, output_path, config["timeout"])
        else:
            print("错误：模型未生成图片。请检查 API 响应格式。", file=sys.stderr)
            print("提示：使用 --verbose 查看详细响应内容。", file=sys.stderr)
            sys.exit(1)

    print(f"\n图片已保存：{output_path}")
    print(f"MEDIA: {output_path}")


if __name__ == "__main__":
    main()
```

