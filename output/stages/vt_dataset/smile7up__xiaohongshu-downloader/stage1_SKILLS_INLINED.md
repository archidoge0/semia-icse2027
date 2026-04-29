---
name: xiaohongshu-downloader
description: Download and summarize Xiaohongshu (小红书/RedNote) videos. Produces a full resource pack with video, audio, subtitles, transcript, and AI summary. This skill should be used when the user asks to "download xiaohongshu video", "下载小红书视频", "save rednote video", "download from xiaohongshu", "小红书视频下载", "总结小红书视频", "summarize xiaohongshu video", or mentions downloading/summarizing content from xiaohongshu.com or xhslink.com.
version: 2.0.0
---

# Xiaohongshu Video Downloader & Summarizer

Download videos from Xiaohongshu (小红书/RedNote) and optionally generate a full resource pack: video + audio + subtitles + transcript + AI summary.

## Workflow

Follow these 6 steps in order:

### Step 1: Check Dependencies

Verify required tools are installed:

```bash
yt-dlp --version
ffmpeg -version
```

Both must be available. If missing, instruct the user to install:
- `brew install yt-dlp` (macOS) or `pip install yt-dlp`
- `brew install ffmpeg` (macOS)

### Step 2: Get Video Information

```bash
/opt/homebrew/Caskroom/miniconda/base/envs/myenv/bin/python scripts/download_xiaohongshu.py "URL" --list-formats
```

This shows available formats and verifies the URL works with cookie authentication.

### Step 3: Download Video + Extract Audio

For **basic download** (video only, backward compatible with v1.0):

```bash
/opt/homebrew/Caskroom/miniconda/base/envs/myenv/bin/python scripts/download_xiaohongshu.py "URL"
```

For **full resource pack** (video + audio + subtitles + transcript):

```bash
/opt/homebrew/Caskroom/miniconda/base/envs/myenv/bin/python scripts/download_xiaohongshu.py "URL" --full
```

For **full resource pack + AI summary preparation**:

```bash
/opt/homebrew/Caskroom/miniconda/base/envs/myenv/bin/python scripts/download_xiaohongshu.py "URL" --summary
```

The `--full` flag creates a folder `~/Downloads/<video title>/` containing:
- `video.mp4` — original video
- `audio.mp3` — extracted audio
- `subtitle.vtt` — WebVTT subtitles (via 3-tier strategy)
- `transcript.txt` — plain text transcription

The `--summary` flag implies `--full` and additionally saves `.meta.json` for AI summary generation.

### Step 4: Subtitle Acquisition (Automatic — 3-Tier Strategy)

The script automatically tries these strategies in order:
1. **Manual subtitles** — `yt-dlp --write-subs --sub-lang zh,en,zh-Hans,zh-CN`
2. **Auto-generated subtitles** — `yt-dlp --write-auto-subs`
3. **Whisper local transcription** — Falls back to `parallel_transcribe.py` using faster-whisper

### Step 5: Generate Transcript (Automatic)

The script automatically strips timestamps from VTT to produce `transcript.txt`.

### Step 6: AI Summary (Claude generates summary.md)

If the user requested a summary (via `--summary` flag or by asking to "summarize"):

1. Read the transcript file:
   ```
   ~/Downloads/<video title>/transcript.txt
   ```

2. Read the metadata file:
   ```
   ~/Downloads/<video title>/.meta.json
   ```

3. Read the summary prompt template:
   ```
   reference/summary-prompt.md
   ```

4. Replace the template placeholders with actual values:
   - `{{TITLE}}` — from .meta.json
   - `{{URL}}` — from .meta.json
   - `{{DURATION}}` — from .meta.json
   - `{{PLATFORM}}` — "Xiaohongshu (小红书)"
   - `{{TRANSCRIPT}}` — contents of transcript.txt

5. Generate the summary following the template structure.

6. Save the result to:
   ```
   ~/Downloads/<video title>/summary.md
   ```

## Options Reference

| Option | Description | Default |
|--------|-------------|---------|
| `-o, --output` | Output directory | `~/Downloads` |
| `-q, --quality` | Video quality (`best`, `1080p`, `720p`, `480p`) | `best` |
| `--browser` | Browser for cookies (`chrome`, `firefox`, `safari`, `none`) | `chrome` |
| `-a, --audio-only` | Download audio only as MP3 | `false` |
| `--list-formats` | List available formats | `false` |
| `--full` | Full resource pack mode | `false` |
| `--summary` | AI summary mode (implies `--full`) | `false` |

## Output Structure

### Basic mode (default)
```
~/Downloads/
└── <title> [<id>].mp4
```

### Full resource pack mode (`--full` or `--summary`)
```
~/Downloads/<video title>/
├── video.mp4          # Original video
├── audio.mp3          # Extracted audio
├── subtitle.vtt       # WebVTT subtitles
├── transcript.txt     # Plain text transcript
├── .meta.json         # Video metadata (--summary only)
└── summary.md         # AI-generated summary (--summary only, written by Claude)
```

## Supported URL Formats

| Format | Example |
|--------|---------|
| Explore link | `https://www.xiaohongshu.com/explore/676a35670000000013002578` |
| Discovery link | `https://www.xiaohongshu.com/discovery/item/676a35670000000013002578?xsec_token=TOKEN` |
| Short link | `http://xhslink.com/a/xxxxx` |

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `No video formats found` | Log into xiaohongshu.com in browser first, use `--browser chrome` |
| `Unable to extract initial state` | CAPTCHA triggered — open URL in browser, solve it, retry |
| Link expired | Copy fresh share link (tokens expire) |
| No subtitles found | Script will fall back to Whisper transcription automatically |
| Whisper not available | Install uv (`brew install uv`) for automatic dependency management |

## Important Notes

- Always use the **full share URL** (with `xsec_token`) for best results
- Log into xiaohongshu.com in your browser before downloading
- Maximum video quality is typically 1080p (platform limitation)
- Whisper transcription requires `uv` for automatic dependency management, or `faster-whisper` installed manually
- Respect copyright and Xiaohongshu's terms of service

## [Additional Markdown]

### README.md

# Xiaohongshu Video Downloader

[English](#english) | [中文](#中文)

<a name="english"></a>

A Claude Code skill for downloading and summarizing videos from Xiaohongshu (小红书/RedNote) using [yt-dlp](https://github.com/yt-dlp/yt-dlp).

## Features

- Download Xiaohongshu videos in best available quality (up to 1080p)
- Support multiple URL formats (explore links, discovery links, short links)
- Automatic browser cookie extraction for authentication
- Configurable video quality (best / 1080p / 720p / 480p)
- Audio-only download mode (MP3)
- Format listing without downloading
- **Full resource pack mode** — video + audio + subtitles + transcript in one folder
- **3-tier subtitle acquisition** — manual subs → auto subs → Whisper transcription
- **Parallel Whisper transcription** — silence-based splitting + multi-core processing
- **AI-powered summary** — structured summary generated by Claude

## Prerequisites

- [yt-dlp](https://github.com/yt-dlp/yt-dlp) installed (`brew install yt-dlp` on macOS or `pip install yt-dlp`)
- [ffmpeg](https://ffmpeg.org/) installed (`brew install ffmpeg` on macOS)
- Python 3.8+
- A browser logged into [xiaohongshu.com](https://www.xiaohongshu.com)
- (Optional) [uv](https://docs.astral.sh/uv/) for automatic Whisper dependency management (`brew install uv`)

## Installation

### As a Claude Code Skill (Recommended)

Copy the skill to your Claude Code skills directory:

```bash
cp -r xiaohongshu-downloader ~/.claude/skills/
```

Then simply ask Claude: "download this xiaohongshu video: <URL>"

### Standalone Usage

```bash
python scripts/download_xiaohongshu.py "https://www.xiaohongshu.com/explore/VIDEO_ID"
```

## Supported URL Formats

| Format | Example |
|--------|---------|
| Explore link | `https://www.xiaohongshu.com/explore/<id>` |
| Discovery link | `https://www.xiaohongshu.com/discovery/item/<id>?xsec_token=...` |
| Short link | `http://xhslink.com/a/<id>` |

> **Tip:** Always copy the full share URL (including `xsec_token` parameters) from Xiaohongshu's share button for best results.

## Usage

### Basic Download (v1.0 compatible)

```bash
python scripts/download_xiaohongshu.py "URL"
```

Output: `~/Downloads/<title> [<id>].mp4`

### Full Resource Pack

```bash
python scripts/download_xiaohongshu.py "URL" --full
```

Output:
```
~/Downloads/<video title>/
├── video.mp4          # Original video
├── audio.mp3          # Extracted audio (ffmpeg)
├── subtitle.vtt       # WebVTT subtitles
└── transcript.txt     # Plain text transcript
```

### AI Summary (via Claude Skill)

Ask Claude: "帮我下载并总结这个小红书视频: <URL>"

Output adds:
```
~/Downloads/<video title>/
├── ...
├── .meta.json         # Video metadata
└── summary.md         # AI-generated structured summary
```

### Options

| Option | Description | Default |
|--------|-------------|---------|
| `-o, --output` | Output directory | `~/Downloads` |
| `-q, --quality` | Video quality (`best`, `1080p`, `720p`, `480p`) | `best` |
| `--browser` | Browser for cookie extraction (`chrome`, `firefox`, `safari`, `none`) | `chrome` |
| `-a, --audio-only` | Download audio only as MP3 | `false` |
| `--list-formats` | List available formats without downloading | `false` |
| `--full` | Full resource pack mode | `false` |
| `--summary` | AI summary mode (implies `--full`) | `false` |

### Examples

```bash
# Download with default settings (best quality, Chrome cookies)
python scripts/download_xiaohongshu.py "https://www.xiaohongshu.com/explore/69821980000000000e03c95f"

# Download in 720p
python scripts/download_xiaohongshu.py "URL" -q 720p

# Download to a specific directory
python scripts/download_xiaohongshu.py "URL" -o ~/Videos/

# Download audio only
python scripts/download_xiaohongshu.py "URL" -a

# Full resource pack
python scripts/download_xiaohongshu.py "URL" --full

# Full resource pack with AI summary metadata
python scripts/download_xiaohongshu.py "URL" --summary

# List available formats
python scripts/download_xiaohongshu.py "URL" --list-formats

# Use Firefox cookies instead of Chrome
python scripts/download_xiaohongshu.py "URL" --browser firefox
```

## Subtitle Acquisition Strategy

The full resource pack mode uses a 3-tier strategy to obtain subtitles:

1. **Manual subtitles** — Tries to download creator-uploaded subtitles via `yt-dlp --write-subs`
2. **Auto-generated subtitles** — Tries platform auto-generated subtitles via `yt-dlp --write-auto-subs`
3. **Whisper transcription** — Falls back to local speech-to-text using [faster-whisper](https://github.com/SYSTRAN/faster-whisper)

The Whisper fallback uses intelligent silence-based audio splitting and parallel multi-core transcription for faster processing.

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `No video formats found` | Log into xiaohongshu.com in your browser first, then retry with `--browser chrome` |
| `Unable to extract initial state` | CAPTCHA triggered — open the URL in your browser, solve it, then retry |
| Link expired | Copy a fresh share link from Xiaohongshu (tokens expire) |
| Low quality only | Maximum is 1080p (platform limitation). Use `-q best` |
| No subtitles found | The script automatically falls back to Whisper transcription |
| Whisper fails | Install `uv` (`brew install uv`) or manually install `faster-whisper` |

## How It Works

This tool leverages yt-dlp's built-in XiaoHongShu extractor which:

1. Downloads the Xiaohongshu webpage and extracts `window.__INITIAL_STATE__` JSON
2. Parses video metadata including multiple codec formats (H.264, H.265/HEVC, AV1)
3. Uses browser cookies (`web_session`) to authenticate with the platform
4. Downloads the video stream and merges audio/video if needed via ffmpeg

In full resource pack mode, the tool additionally:

5. Extracts audio to MP3 using ffmpeg
6. Acquires subtitles via the 3-tier strategy
7. Generates a plain-text transcript from the subtitles
8. (Optional) Prepares metadata for AI summary generation

## Project Structure

```
xiaohongshu-downloader/
├── SKILL.md                              # Skill definition & workflow
├── README.md                             # This file
├── LICENSE                               # MIT License
├── .gitignore
├── scripts/
│   ├── download_xiaohongshu.py           # Main downloader script
│   └── parallel_transcribe.py            # Parallel Whisper transcription
└── reference/
    └── summary-prompt.md                 # AI summary prompt template
```

## License

[MIT](LICENSE)

## Disclaimer

This tool is for personal and educational use only. Please respect copyright laws and Xiaohongshu's terms of service. Always ensure you have the right to download content before using this tool.

---

<a name="中文"></a>

# 小红书视频下载器

一个基于 [yt-dlp](https://github.com/yt-dlp/yt-dlp) 的 Claude Code 技能，用于下载和总结小红书 (RedNote) 视频。

## 功能特点

- 下载小红书视频，最高画质可达 1080p
- 支持多种链接格式（探索链接、发现链接、短链接）
- 自动提取浏览器 Cookie 进行身份验证
- 可配置视频画质（best / 1080p / 720p / 480p）
- 仅下载音频模式（MP3）
- 列出可用格式（不下载）
- **完整资源包模式** — 视频 + 音频 + 字幕 + 文字稿，统一输出到一个文件夹
- **三级字幕获取策略** — 手动字幕 → 自动字幕 → Whisper 转录
- **并行 Whisper 转录** — 基于静音点切割 + 多核并行处理
- **AI 智能总结** — 由 Claude 生成结构化摘要

## 前置要求

- 安装 [yt-dlp](https://github.com/yt-dlp/yt-dlp)：macOS 使用 `brew install yt-dlp`，或 `pip install yt-dlp`
- 安装 [ffmpeg](https://ffmpeg.org/)：macOS 使用 `brew install ffmpeg`
- Python 3.8+
- 浏览器已登录 [xiaohongshu.com](https://www.xiaohongshu.com)
- （可选）安装 [uv](https://docs.astral.sh/uv/) 以自动管理 Whisper 依赖：`brew install uv`

## 安装

### 作为 Claude Code Skill 使用（推荐）

将 skill 复制到 Claude Code 技能目录：

```bash
cp -r xiaohongshu-downloader ~/.claude/skills/
```

然后直接对 Claude 说："帮我下载这个小红书视频：<链接>"

### 独立使用

```bash
python scripts/download_xiaohongshu.py "https://www.xiaohongshu.com/explore/视频ID"
```

## 支持的链接格式

| 格式 | 示例 |
|------|------|
| 探索链接 | `https://www.xiaohongshu.com/explore/<id>` |
| 发现链接 | `https://www.xiaohongshu.com/discovery/item/<id>?xsec_token=...` |
| 短链接 | `http://xhslink.com/a/<id>` |

> **提示：** 建议从小红书的分享按钮复制完整链接（包含 `xsec_token` 参数），效果最佳。

## 使用方法

### 基本下载（兼容 v1.0）

```bash
python scripts/download_xiaohongshu.py "链接"
```

输出：`~/Downloads/<标题> [<id>].mp4`

### 完整资源包

```bash
python scripts/download_xiaohongshu.py "链接" --full
```

输出：
```
~/Downloads/<视频标题>/
├── video.mp4          # 原始视频
├── audio.mp3          # 提取的音频（ffmpeg）
├── subtitle.vtt       # WebVTT 字幕
└── transcript.txt     # 纯文本转录
```

### AI 总结（通过 Claude Skill 触发）

对 Claude 说："帮我下载并总结这个小红书视频：<链接>"

额外输出：
```
~/Downloads/<视频标题>/
├── ...
├── .meta.json         # 视频元数据
└── summary.md         # AI 生成的结构化摘要
```

### 参数说明

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `-o, --output` | 输出目录 | `~/Downloads` |
| `-q, --quality` | 视频画质（`best`, `1080p`, `720p`, `480p`） | `best` |
| `--browser` | 提取 Cookie 的浏览器（`chrome`, `firefox`, `safari`, `none`） | `chrome` |
| `-a, --audio-only` | 仅下载音频（MP3） | `false` |
| `--list-formats` | 列出可用格式（不下载） | `false` |
| `--full` | 完整资源包模式 | `false` |
| `--summary` | AI 总结模式（隐含 `--full`） | `false` |

### 使用示例

```bash
# 默认设置下载（最佳画质，Chrome Cookie）
python scripts/download_xiaohongshu.py "https://www.xiaohongshu.com/explore/69821980000000000e03c95f"

# 下载 720p 画质
python scripts/download_xiaohongshu.py "链接" -q 720p

# 下载到指定目录
python scripts/download_xiaohongshu.py "链接" -o ~/Videos/

# 仅下载音频
python scripts/download_xiaohongshu.py "链接" -a

# 完整资源包
python scripts/download_xiaohongshu.py "链接" --full

# 完整资源包 + AI 总结元数据
python scripts/download_xiaohongshu.py "链接" --summary

# 使用 Firefox Cookie
python scripts/download_xiaohongshu.py "链接" --browser firefox
```

## 字幕获取策略

完整资源包模式采用三级策略获取字幕：

1. **手动字幕** — 尝试通过 `yt-dlp --write-subs` 下载创作者上传的字幕
2. **自动生成字幕** — 尝试通过 `yt-dlp --write-auto-subs` 获取平台自动生成的字幕
3. **Whisper 转录** — 使用 [faster-whisper](https://github.com/SYSTRAN/faster-whisper) 进行本地语音转文字

Whisper 回退方案采用智能的基于静音点的音频切割和多核并行转录，以加快处理速度。

## 常见问题

| 问题 | 解决方案 |
|------|----------|
| `No video formats found` | 先在浏览器中登录小红书，然后使用 `--browser chrome` 重试 |
| `Unable to extract initial state` | 触发了验证码 — 在浏览器中打开链接并完成验证，再重试 |
| 链接失效 | 从小红书重新复制分享链接（token 会过期） |
| 画质低 | 最高支持 1080p（平台限制），使用 `-q best` |
| 没有找到字幕 | 脚本会自动回退到 Whisper 转录 |
| Whisper 失败 | 安装 `uv`（`brew install uv`）或手动安装 `faster-whisper` |

## 工作原理

本工具利用 yt-dlp 内置的小红书提取器：

1. 下载小红书网页，提取 `window.__INITIAL_STATE__` JSON 数据
2. 解析视频元数据，包括多种编码格式（H.264、H.265/HEVC、AV1）
3. 使用浏览器 Cookie（`web_session`）进行平台身份验证
4. 下载视频流，必要时通过 ffmpeg 合并音视频

在完整资源包模式下，还会：

5. 使用 ffmpeg 提取 MP3 音频
6. 通过三级策略获取字幕
7. 从字幕生成纯文本转录
8. （可选）准备元数据供 AI 生成总结

## 项目结构

```
xiaohongshu-downloader/
├── SKILL.md                              # 技能定义和工作流
├── README.md                             # 本文件
├── LICENSE                               # MIT 许可证
├── .gitignore
├── scripts/
│   ├── download_xiaohongshu.py           # 主下载脚本
│   └── parallel_transcribe.py            # 并行 Whisper 转录
└── reference/
    └── summary-prompt.md                 # AI 总结提示词模板
```

## 许可证

[MIT](LICENSE)

## 免责声明

本工具仅供个人学习和教育用途。请遵守版权法和小红书的服务条款。使用前请确保您有权下载相关内容。

---

## Star History

[![Star History Chart](https://api.star-history.com/svg?repos=smile7up/xiaohongshu-downloader&type=Date)](https://star-history.com/#smile7up/xiaohongshu-downloader&Date)

### reference/summary-prompt.md

# Video Summary Prompt Template

Use this template to generate a structured summary from a video transcript. Replace the placeholders with actual values before sending to the AI.

---

## Prompt

You are an expert content analyst. Based on the following video transcript, generate a comprehensive structured summary in the same language as the transcript.

### Video Information

- **Title**: {{TITLE}}
- **URL**: {{URL}}
- **Duration**: {{DURATION}}
- **Platform**: {{PLATFORM}}

### Transcript

```
{{TRANSCRIPT}}
```

### Output Format

Please generate a summary in Markdown with the following structure:

---

# {{TITLE}}

## Basic Information

| Field | Value |
|-------|-------|
| Platform | {{PLATFORM}} |
| URL | {{URL}} |
| Duration | {{DURATION}} |

## Overview

> A 2-3 sentence high-level summary of the video content.

## Key Points

- Point 1
- Point 2
- Point 3
- ...

## Detailed Content

### Section 1: [Topic]

Detailed explanation of this section's content...

### Section 2: [Topic]

Detailed explanation of this section's content...

(Add more sections as needed based on the content structure)

## Notable Quotes

> "Quote 1" — Context

> "Quote 2" — Context

## Related Topics

- Topic 1: Brief description of how it relates
- Topic 2: Brief description of how it relates
- Topic 3: Brief description of how it relates

---

### Instructions

1. Write the summary in the **same language** as the transcript (Chinese transcript → Chinese summary, English → English).
2. Extract **all** important information — do not omit key details.
3. Use the speaker's actual words for the "Notable Quotes" section.
4. The "Detailed Content" sections should follow the video's natural structure/flow.
5. Keep the overview concise but make the detailed sections thorough.
6. If the video discusses technical topics, preserve technical terms accurately.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "smile7up",
  "slug": "xiaohongshu-downloader",
  "displayName": "小红书视频下载器",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771634815618,
    "commit": "https://github.com/openclaw/skills/commit/e5e2e6597551d50e21ef5f97fedb961b2fc41e5e"
  },
  "history": []
}
```

### scripts/download_xiaohongshu.py

```python
#!/usr/bin/env python3
"""
Xiaohongshu (小红书/RedNote) Video Downloader v2.0
Downloads videos from Xiaohongshu and optionally produces a full resource pack:
video + audio + subtitles + transcript + AI summary.
"""

import argparse
import subprocess
import sys
import json
import re
import os
import glob as globmod
from pathlib import Path


def check_yt_dlp():
    """Check if yt-dlp is installed."""
    try:
        result = subprocess.run(["yt-dlp", "--version"], capture_output=True, text=True, check=True)
        print(f"yt-dlp version: {result.stdout.strip()}")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("Error: yt-dlp is not installed.")
        print("Install it with: brew install yt-dlp (macOS) or pip install yt-dlp")
        return False


def check_ffmpeg():
    """Check if ffmpeg is installed."""
    try:
        subprocess.run(["ffmpeg", "-version"], capture_output=True, text=True, check=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("Error: ffmpeg is not installed.")
        print("Install it with: brew install ffmpeg (macOS)")
        return False


def validate_url(url):
    """Validate that the URL is a Xiaohongshu URL."""
    patterns = [
        r'https?://www\.xiaohongshu\.com/(?:explore|discovery/item)/[\da-f]+',
        r'https?://xhslink\.com/',
    ]
    for pattern in patterns:
        if re.search(pattern, url):
            return True
    return False


def get_video_info(url, browser="chrome"):
    """Get video information without downloading."""
    cmd = ["yt-dlp", "--dump-json", "--no-playlist"]
    if browser and browser != "none":
        cmd.extend(["--cookies-from-browser", browser])
    cmd.append(url)

    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        return json.loads(result.stdout)
    except subprocess.CalledProcessError as e:
        stderr = e.stderr or ""
        if "Unable to extract initial state" in stderr:
            print("Error: Anti-scraping CAPTCHA triggered.")
            print("Solution: Open the URL in your browser, solve the CAPTCHA, then retry.")
        elif "No video formats found" in stderr:
            print("Error: No video formats found.")
            print("Solution: Make sure you're logged into xiaohongshu.com in your browser.")
        else:
            print(f"Error getting video info: {stderr}")
        return None


def list_formats(url, browser="chrome"):
    """List all available formats for the video."""
    cmd = ["yt-dlp", "--list-formats", "--no-playlist"]
    if browser and browser != "none":
        cmd.extend(["--cookies-from-browser", browser])
    cmd.append(url)
    subprocess.run(cmd)


def sanitize_title(title):
    """Sanitize the title for use as a directory name."""
    # Remove characters invalid in filenames
    sanitized = re.sub(r'[<>:"/\\|?*]', '', title)
    # Collapse whitespace
    sanitized = re.sub(r'\s+', ' ', sanitized).strip()
    # Truncate to reasonable length
    if len(sanitized) > 100:
        sanitized = sanitized[:100].rstrip()
    return sanitized or "untitled"


def extract_audio(video_path, output_dir):
    """Extract MP3 audio from a video file using ffmpeg.

    Args:
        video_path: Path to the input video file.
        output_dir: Directory to save audio.mp3.

    Returns:
        Path to the extracted audio file, or None on failure.
    """
    audio_path = os.path.join(output_dir, "audio.mp3")
    cmd = [
        "ffmpeg", "-i", video_path,
        "-vn",                    # no video
        "-acodec", "libmp3lame",  # MP3 codec
        "-q:a", "2",              # high quality (~190 kbps VBR)
        "-y",                     # overwrite
        audio_path,
    ]
    try:
        subprocess.run(cmd, capture_output=True, text=True, check=True)
        print(f"Audio extracted: {audio_path}")
        return audio_path
    except subprocess.CalledProcessError as e:
        print(f"Error extracting audio: {e.stderr}")
        return None


def download_subtitles(url, output_dir, browser="chrome", audio_path=None):
    """Three-tier subtitle acquisition strategy.

    1. Try manual subtitles via yt-dlp --write-subs
    2. Try auto-generated subtitles via yt-dlp --write-auto-subs
    3. Fall back to local Whisper transcription via parallel_transcribe.py

    Args:
        url: Video URL.
        output_dir: Directory to save subtitle files.
        browser: Browser for cookie extraction.
        audio_path: Path to audio file (for Whisper fallback).

    Returns:
        Path to the VTT subtitle file, or None on failure.
    """
    vtt_path = os.path.join(output_dir, "subtitle.vtt")
    temp_prefix = os.path.join(output_dir, "temp_sub")

    # --- Strategy 1: Manual subtitles ---
    print("Subtitle strategy 1/3: Trying manual subtitles...")
    cmd = [
        "yt-dlp",
        "--write-subs",
        "--sub-lang", "zh,en,zh-Hans,zh-CN",
        "--sub-format", "vtt",
        "--skip-download",
        "--no-playlist",
        "-o", f"{temp_prefix}.%(ext)s",
    ]
    if browser and browser != "none":
        cmd.extend(["--cookies-from-browser", browser])
    cmd.append(url)

    subprocess.run(cmd, capture_output=True, text=True)
    found = _find_and_rename_vtt(output_dir, "temp_sub", vtt_path)
    if found:
        print(f"Manual subtitles found: {vtt_path}")
        return vtt_path

    # --- Strategy 2: Auto-generated subtitles ---
    print("Subtitle strategy 2/3: Trying auto-generated subtitles...")
    cmd = [
        "yt-dlp",
        "--write-auto-subs",
        "--sub-lang", "zh,en,zh-Hans,zh-CN",
        "--sub-format", "vtt",
        "--skip-download",
        "--no-playlist",
        "-o", f"{temp_prefix}.%(ext)s",
    ]
    if browser and browser != "none":
        cmd.extend(["--cookies-from-browser", browser])
    cmd.append(url)

    subprocess.run(cmd, capture_output=True, text=True)
    found = _find_and_rename_vtt(output_dir, "temp_sub", vtt_path)
    if found:
        print(f"Auto-generated subtitles found: {vtt_path}")
        return vtt_path

    # --- Strategy 3: Whisper local transcription ---
    print("Subtitle strategy 3/3: Falling back to Whisper transcription...")
    if not audio_path or not os.path.exists(audio_path):
        print("Warning: No audio file available for Whisper transcription.")
        return None

    script_dir = os.path.dirname(os.path.abspath(__file__))
    transcribe_script = os.path.join(script_dir, "parallel_transcribe.py")

    if not os.path.exists(transcribe_script):
        print("Warning: parallel_transcribe.py not found.")
        return None

    # Try uv run first, then fall back to direct python
    cmd_uv = ["uv", "run", transcribe_script, audio_path, "-o", output_dir]
    cmd_py = [sys.executable, transcribe_script, audio_path, "-o", output_dir]

    try:
        subprocess.run(cmd_uv, check=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("uv not available, trying direct Python execution...")
        try:
            subprocess.run(cmd_py, check=True)
        except subprocess.CalledProcessError as e:
            print(f"Whisper transcription failed: {e}")
            return None

    if os.path.exists(vtt_path):
        print(f"Whisper transcription complete: {vtt_path}")
        return vtt_path

    print("Warning: Whisper transcription did not produce subtitle.vtt")
    return None


def _find_and_rename_vtt(output_dir, prefix, target_path):
    """Find any VTT files matching the prefix and rename to target."""
    pattern = os.path.join(output_dir, f"{prefix}*.vtt")
    matches = globmod.glob(pattern)
    if matches:
        # Pick the first match
        os.rename(matches[0], target_path)
        # Clean up any other temp subtitle files
        for f in globmod.glob(os.path.join(output_dir, f"{prefix}*")):
            try:
                os.remove(f)
            except OSError:
                pass
        return True
    return False


def generate_transcript(vtt_path, output_dir):
    """Strip timestamps from VTT to produce a plain text transcript.

    Args:
        vtt_path: Path to the VTT subtitle file.
        output_dir: Directory to save transcript.txt.

    Returns:
        Path to the transcript file, or None on failure.
    """
    transcript_path = os.path.join(output_dir, "transcript.txt")
    try:
        with open(vtt_path, "r", encoding="utf-8") as f:
            lines = f.readlines()

        text_lines = []
        seen = set()
        for line in lines:
            line = line.strip()
            # Skip WEBVTT header, timestamps, numeric cue IDs, empty lines
            if not line:
                continue
            if line.startswith("WEBVTT"):
                continue
            if line.startswith("NOTE"):
                continue
            if re.match(r'^\d+$', line):
                continue
            if re.match(r'\d{2}:\d{2}[\.:]\d{2}', line):
                continue
            # Remove VTT inline tags like <c>, </c>, <00:01:02.345>, etc.
            cleaned = re.sub(r'<[^>]+>', '', line).strip()
            if cleaned and cleaned not in seen:
                seen.add(cleaned)
                text_lines.append(cleaned)

        with open(transcript_path, "w", encoding="utf-8") as f:
            f.write("\n".join(text_lines) + "\n")

        print(f"Transcript generated: {transcript_path}")
        return transcript_path
    except Exception as e:
        print(f"Error generating transcript: {e}")
        return None


def download_video(url, output_path=None, quality="best", browser="chrome",
                   audio_only=False, full_mode=False, summary_mode=False):
    """
    Download a Xiaohongshu video, optionally as a full resource pack.

    Args:
        url: Xiaohongshu video URL
        output_path: Directory to save the video
        quality: Quality setting (best, 1080p, 720p, 480p)
        browser: Browser to extract cookies from
        audio_only: Download only audio
        full_mode: Enable full resource pack (video + audio + subtitles + transcript)
        summary_mode: Flag that summary.md is requested (handled by SKILL.md / Claude)
    """
    if not check_yt_dlp():
        return False

    if full_mode and not check_ffmpeg():
        return False

    if output_path is None:
        output_path = os.path.expanduser("~/Downloads")

    # Get video info first
    info = get_video_info(url, browser)
    title = "Unknown"
    duration = 0
    uploader = "Unknown"
    if info:
        title = info.get("title", "Unknown")
        duration = int(info.get("duration", 0) or 0)
        uploader = info.get("uploader", "Unknown")
        if duration:
            print(f"Title: {title}")
            print(f"Duration: {duration // 60}:{duration % 60:02d}")
            print(f"Uploader: {uploader}\n")
        else:
            print(f"Title: {title}")
            print(f"Uploader: {uploader}\n")

    # Determine output directory
    if full_mode:
        safe_title = sanitize_title(title)
        output_dir = os.path.join(output_path, safe_title)
        os.makedirs(output_dir, exist_ok=True)
        video_output = os.path.join(output_dir, "video.%(ext)s")
    else:
        output_dir = output_path
        video_output = os.path.join(output_path, "%(title)s [%(id)s].%(ext)s")

    # Build yt-dlp command
    cmd = ["yt-dlp"]

    if browser and browser != "none":
        cmd.extend(["--cookies-from-browser", browser])

    if audio_only:
        cmd.extend([
            "-x",
            "--audio-format", "mp3",
            "--audio-quality", "0",
        ])
    else:
        if quality == "best":
            format_string = "bestvideo+bestaudio/best"
        else:
            height = quality.replace("p", "")
            format_string = f"bestvideo[height<={height}]+bestaudio/best[height<={height}]"

        cmd.extend([
            "-f", format_string,
            "--merge-output-format", "mp4",
        ])

    cmd.extend([
        "-o", video_output,
        "--no-playlist",
    ])
    cmd.append(url)

    print(f"URL: {url}")
    print(f"Quality: {quality}")
    print(f"Format: {'mp3 (audio only)' if audio_only else 'mp4'}")
    print(f"Mode: {'full resource pack' if full_mode else 'video only'}")
    print(f"Cookies: from {browser}" if browser != "none" else "Cookies: none")
    print(f"Output: {output_dir}\n")

    # Download video
    try:
        subprocess.run(cmd, check=True)
        print(f"\nVideo download complete!")
    except subprocess.CalledProcessError as e:
        print(f"\nError downloading video: {e}")
        print("\nTroubleshooting tips:")
        print("1. Make sure you're logged into xiaohongshu.com in your browser")
        print("2. Try copying a fresh share link (tokens expire)")
        print("3. If CAPTCHA appears, open the URL in browser first")
        return False

    if not full_mode:
        print(f"Saved to: {output_dir}")
        return True

    # --- Full resource pack mode ---
    # Find the downloaded video file
    video_path = None
    for ext in ["mp4", "mkv", "webm"]:
        candidate = os.path.join(output_dir, f"video.{ext}")
        if os.path.exists(candidate):
            video_path = candidate
            break

    if not video_path:
        print("Warning: Could not find downloaded video file for further processing.")
        return True

    # Step: Extract audio
    print("\n--- Extracting audio ---")
    audio_path = extract_audio(video_path, output_dir)

    # Step: Get subtitles
    print("\n--- Acquiring subtitles ---")
    vtt_path = download_subtitles(url, output_dir, browser, audio_path)

    # Step: Generate transcript from subtitles
    if vtt_path:
        print("\n--- Generating transcript ---")
        generate_transcript(vtt_path, output_dir)

    # If summary mode requested, write metadata for Claude to use
    if summary_mode:
        meta_path = os.path.join(output_dir, ".meta.json")
        meta = {
            "title": title,
            "url": url,
            "duration": f"{duration // 60}:{duration % 60:02d}" if duration else "unknown",
            "platform": "Xiaohongshu (小红书)",
            "uploader": uploader,
        }
        with open(meta_path, "w", encoding="utf-8") as f:
            json.dump(meta, f, ensure_ascii=False, indent=2)
        print(f"\nMetadata saved: {meta_path}")
        print("Summary mode enabled — Claude will generate summary.md using the transcript.")

    # Print summary
    print(f"\n{'='*50}")
    print(f"Resource pack saved to: {output_dir}")
    print(f"{'='*50}")
    for fname in ["video.mp4", "audio.mp3", "subtitle.vtt", "transcript.txt"]:
        fpath = os.path.join(output_dir, fname)
        if os.path.exists(fpath):
            size_mb = os.path.getsize(fpath) / (1024 * 1024)
            print(f"  {fname:20s} {size_mb:>8.1f} MB")
        else:
            print(f"  {fname:20s} (not generated)")

    return True


def main():
    parser = argparse.ArgumentParser(
        description="Download Xiaohongshu (小红书) videos using yt-dlp"
    )
    parser.add_argument("url", help="Xiaohongshu video URL (explore, discovery, or xhslink.com)")
    parser.add_argument(
        "-o", "--output",
        default=None,
        help="Output directory (default: ~/Downloads)"
    )
    parser.add_argument(
        "-q", "--quality",
        default="best",
        choices=["best", "1080p", "720p", "480p"],
        help="Video quality (default: best)"
    )
    parser.add_argument(
        "--browser",
        default="chrome",
        choices=["chrome", "firefox", "safari", "none"],
        help="Browser to extract cookies from (default: chrome)"
    )
    parser.add_argument(
        "-a", "--audio-only",
        action="store_true",
        help="Download only audio as MP3"
    )
    parser.add_argument(
        "--list-formats",
        action="store_true",
        help="List available formats without downloading"
    )
    parser.add_argument(
        "--full",
        action="store_true",
        help="Full resource pack: video + audio + subtitles + transcript"
    )
    parser.add_argument(
        "--summary",
        action="store_true",
        help="Enable AI summary mode (saves metadata for Claude to generate summary.md)"
    )

    args = parser.parse_args()

    # Validate URL
    if not validate_url(args.url):
        print("Warning: URL does not match known Xiaohongshu patterns.")
        print("Supported formats:")
        print("  - https://www.xiaohongshu.com/explore/<id>")
        print("  - https://www.xiaohongshu.com/discovery/item/<id>")
        print("  - http://xhslink.com/a/<id>")
        print("Proceeding anyway...\n")

    if args.list_formats:
        list_formats(args.url, args.browser)
        return

    # --summary implies --full
    if args.summary:
        args.full = True

    success = download_video(
        url=args.url,
        output_path=args.output,
        quality=args.quality,
        browser=args.browser,
        audio_only=args.audio_only,
        full_mode=args.full,
        summary_mode=args.summary,
    )

    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
```

### scripts/parallel_transcribe.py

```python
#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "faster-whisper>=1.0.0",
# ]
# ///
"""
Parallel Whisper Transcription Script

Splits audio at silence boundaries using ffmpeg, then transcribes segments
in parallel using faster-whisper. Outputs WebVTT subtitles and plain text.

Usage:
    uv run parallel_transcribe.py audio.mp3 -o output_dir/
    python parallel_transcribe.py audio.mp3 -o output_dir/ --model base
"""

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path


def detect_silence(audio_path, min_silence_len=0.5, silence_thresh=-35):
    """Detect silence points in audio using ffmpeg silencedetect.

    Args:
        audio_path: Path to audio file.
        min_silence_len: Minimum silence duration in seconds.
        silence_thresh: Silence threshold in dB.

    Returns:
        List of (start, end) tuples for silence regions.
    """
    cmd = [
        "ffmpeg", "-i", audio_path,
        "-af", f"silencedetect=noise={silence_thresh}dB:d={min_silence_len}",
        "-f", "null", "-"
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    stderr = result.stderr

    silences = []
    starts = re.findall(r'silence_start: ([\d.]+)', stderr)
    ends = re.findall(r'silence_end: ([\d.]+)', stderr)

    for s, e in zip(starts, ends):
        silences.append((float(s), float(e)))

    return silences


def get_audio_duration(audio_path):
    """Get audio duration in seconds using ffprobe."""
    cmd = [
        "ffprobe", "-v", "quiet",
        "-show_entries", "format=duration",
        "-of", "json",
        audio_path,
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, check=True)
    data = json.loads(result.stdout)
    return float(data["format"]["duration"])


def split_audio_at_silence(audio_path, silences, total_duration,
                           max_segment=300, min_segment=10):
    """Split audio into segments at silence boundaries.

    Args:
        audio_path: Path to audio file.
        silences: List of (start, end) silence regions.
        total_duration: Total audio duration in seconds.
        max_segment: Maximum segment duration in seconds.
        min_segment: Minimum segment duration in seconds.

    Returns:
        List of (segment_path, start_time) tuples.
    """
    # Calculate split points at the midpoint of each silence region
    split_points = []
    for s, e in silences:
        mid = (s + e) / 2
        if mid > min_segment and mid < total_duration - min_segment:
            split_points.append(mid)

    # If no good silence points or audio is short, don't split
    if not split_points or total_duration <= max_segment:
        return [(audio_path, 0.0)]

    # Filter split points to ensure segments aren't too small or too large
    filtered = [0.0]
    for pt in sorted(split_points):
        if pt - filtered[-1] >= min_segment:
            filtered.append(pt)
    if total_duration - filtered[-1] < min_segment and len(filtered) > 1:
        filtered.pop()

    # Create segment files
    tmpdir = tempfile.mkdtemp(prefix="whisper_segments_")
    segments = []

    for i in range(len(filtered)):
        start = filtered[i]
        end = filtered[i + 1] if i + 1 < len(filtered) else total_duration
        segment_path = os.path.join(tmpdir, f"segment_{i:04d}.wav")

        cmd = [
            "ffmpeg", "-y",
            "-i", audio_path,
            "-ss", str(start),
            "-to", str(end),
            "-ar", "16000",   # Whisper expects 16kHz
            "-ac", "1",       # mono
            "-f", "wav",
            segment_path,
        ]
        subprocess.run(cmd, capture_output=True, text=True, check=True)
        segments.append((segment_path, start))

    return segments


def transcribe_segment(segment_path, model_size="base", language=None):
    """Transcribe a single audio segment using faster-whisper.

    Args:
        segment_path: Path to audio segment.
        model_size: Whisper model size.
        language: Language code (None for auto-detect).

    Returns:
        List of (start, end, text) tuples with timestamps relative to segment.
    """
    from faster_whisper import WhisperModel

    model = WhisperModel(model_size, device="cpu", compute_type="int8")
    segments_iter, info = model.transcribe(
        segment_path,
        language=language,
        vad_filter=True,
        vad_parameters=dict(min_silence_duration_ms=300),
    )

    results = []
    for seg in segments_iter:
        results.append((seg.start, seg.end, seg.text.strip()))

    return results


def _transcribe_worker(args):
    """Worker function for parallel transcription."""
    segment_path, offset, model_size, language = args
    try:
        results = transcribe_segment(segment_path, model_size, language)
        # Adjust timestamps by the segment's offset in the original audio
        adjusted = [(s + offset, e + offset, text) for s, e, text in results]
        return adjusted
    except Exception as e:
        print(f"Error transcribing {segment_path}: {e}", file=sys.stderr)
        return []


def format_vtt_time(seconds):
    """Format seconds as VTT timestamp HH:MM:SS.mmm."""
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = seconds % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}"


def write_vtt(segments, output_path):
    """Write transcription results as WebVTT.

    Args:
        segments: List of (start, end, text) tuples.
        output_path: Path to write the VTT file.
    """
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("WEBVTT\n\n")
        for i, (start, end, text) in enumerate(segments, 1):
            f.write(f"{i}\n")
            f.write(f"{format_vtt_time(start)} --> {format_vtt_time(end)}\n")
            f.write(f"{text}\n\n")


def write_txt(segments, output_path):
    """Write transcription results as plain text.

    Args:
        segments: List of (start, end, text) tuples.
        output_path: Path to write the text file.
    """
    with open(output_path, "w", encoding="utf-8") as f:
        for _, _, text in segments:
            if text:
                f.write(text + "\n")


def parallel_transcribe(audio_path, output_dir, model_size="base",
                        language=None, max_workers=None):
    """Main transcription pipeline: split → parallel transcribe → merge.

    Args:
        audio_path: Path to audio file.
        output_dir: Directory for output files.
        model_size: Whisper model size (tiny/base/small/medium/large-v3).
        language: Language code or None for auto-detect.
        max_workers: Max parallel workers (defaults to CPU count).

    Returns:
        Tuple of (vtt_path, txt_path) or (None, None) on failure.
    """
    os.makedirs(output_dir, exist_ok=True)

    print(f"Audio: {audio_path}")
    print(f"Model: {model_size}")
    print(f"Language: {language or 'auto-detect'}")

    # Get duration
    total_duration = get_audio_duration(audio_path)
    print(f"Duration: {total_duration:.1f}s")

    # Detect silence and split
    print("Detecting silence boundaries...")
    silences = detect_silence(audio_path)
    print(f"Found {len(silences)} silence regions")

    segments = split_audio_at_silence(audio_path, silences, total_duration)
    print(f"Split into {len(segments)} segment(s)")

    # Transcribe in parallel
    all_results = []

    if len(segments) == 1:
        # Single segment — no need for multiprocessing
        print("Transcribing...")
        results = transcribe_segment(segments[0][0], model_size, language)
        offset = segments[0][1]
        all_results = [(s + offset, e + offset, text) for s, e, text in results]
    else:
        workers = max_workers or min(len(segments), os.cpu_count() or 4)
        print(f"Transcribing with {workers} parallel workers...")

        work_items = [
            (seg_path, offset, model_size, language)
            for seg_path, offset in segments
        ]

        with ProcessPoolExecutor(max_workers=workers) as executor:
            futures = {
                executor.submit(_transcribe_worker, item): i
                for i, item in enumerate(work_items)
            }
            results_by_idx = {}
            for future in as_completed(futures):
                idx = futures[future]
                results_by_idx[idx] = future.result()

        # Merge results in order
        for i in range(len(segments)):
            all_results.extend(results_by_idx.get(i, []))

    # Sort by start time
    all_results.sort(key=lambda x: x[0])

    if not all_results:
        print("Warning: No transcription results produced.")
        return None, None

    # Write output files
    vtt_path = os.path.join(output_dir, "subtitle.vtt")
    txt_path = os.path.join(output_dir, "transcript.txt")

    write_vtt(all_results, vtt_path)
    write_txt(all_results, txt_path)

    print(f"VTT written: {vtt_path} ({len(all_results)} cues)")
    print(f"TXT written: {txt_path}")

    # Cleanup temp segment files
    for seg_path, _ in segments:
        if seg_path != audio_path:
            try:
                os.remove(seg_path)
            except OSError:
                pass
            # Try to remove parent tmpdir
            try:
                os.rmdir(os.path.dirname(seg_path))
            except OSError:
                pass

    return vtt_path, txt_path


def main():
    parser = argparse.ArgumentParser(
        description="Parallel Whisper transcription with silence-based splitting"
    )
    parser.add_argument("audio", help="Path to audio file")
    parser.add_argument(
        "-o", "--output",
        default=".",
        help="Output directory (default: current directory)"
    )
    parser.add_argument(
        "-m", "--model",
        default="base",
        choices=["tiny", "base", "small", "medium", "large-v3"],
        help="Whisper model size (default: base)"
    )
    parser.add_argument(
        "-l", "--language",
        default=None,
        help="Language code (e.g., zh, en). Default: auto-detect"
    )
    parser.add_argument(
        "-w", "--workers",
        type=int,
        default=None,
        help="Max parallel workers (default: CPU count)"
    )

    args = parser.parse_args()

    if not os.path.exists(args.audio):
        print(f"Error: Audio file not found: {args.audio}")
        sys.exit(1)

    vtt, txt = parallel_transcribe(
        audio_path=args.audio,
        output_dir=args.output,
        model_size=args.model,
        language=args.language,
        max_workers=args.workers,
    )

    sys.exit(0 if vtt else 1)


if __name__ == "__main__":
    main()
```

