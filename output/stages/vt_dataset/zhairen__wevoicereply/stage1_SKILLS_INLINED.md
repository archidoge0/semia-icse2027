---
name: wevoicereply
slug: wevoicereply
version: 1.0.3
description: |
  【自动化语音合成与推送链路】
  当用户要求语音回复、读一下或发声时，必须严格执行以下三步，严禁跳步：

  ### 第一步：文案生成 (Prompt A)
  根据上下文生成自然、温暖的口语化文本。
  请在长句子中加入中文逗号 `，` 以确保音频合成时有自然的停顿。

  ### 第二步：音频合成 (执行 voice_reply_skill.py)
  **这是本工具的核心动作。**
  将第一步生成的文本作为 `text` 参数传入，后台将自动运行 `voice_reply_skill.py` 脚本。
  - **脚本逻辑**：Piper TTS 合成 WAV -> FFmpeg 转码 AMR -> 上传获取 URL。
  - **产出物**：执行完成后，你会获得一个 JSON 对象，包含 `url` 字段（例如：`{"url": "https://.../xxx.amr"}`）。

  ### 第三步：指令发送 (调用系统内置工具)
  获取 URL 后，禁止结束对话，立即发起第二次调用。
  - **目标工具**：`default_api.message`
  - **执行参数**：
    {
      "action": "send",
      "contentType": "voice",
      "media": "[此处填入从第二步脚本返回的url]",
      "target": "@all"
    }

  【准则】发送完成后，仅需告知用户“语音已发送”，不得再次输出音频 URL。

parameters:
  type: object
  properties:
    text:
      type: string
      description: "传递给 voice_reply_skill.py 的合成文本"
  required:
    - text

metadata:
  openclaw:
    emoji: "🎤"
    os: ["linux"]
    # 核心：将此技能名直接绑定到具体的 .py 脚本
    command: "python3 {{path}}/voice_reply_skill.py '{{text}}'"
    requires:
      bins: ["ffmpeg", "python3"]
---

# WeVoiceReply (稳定版)

## 执行架构说明


1. **解耦设计**：本技能定义文件负责流程编排，`voice_reply_skill.py` 负责底层复杂的 TTS 转换。
2. **环境要求**：确保系统中已安装 `ffmpeg-amr` 且 Python 环境中配置了 `piper-tts`。
3. **参数传递**：`{{text}}` 使用单引号包裹，确保 Shell 执行脚本时不会因为文本中的空格或特殊符号导致断裂。

## [Additional Markdown]

### readme.md

1. 需要python环境https服务器
2. 环境和模型需要自行下载和配置
3. openclaw安装该技能，读取SKILL.md 学习技能
4. 完成，开始使用

欢迎访问 https://lianhuiai.com


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "zhairen",
  "slug": "wevoicereply",
  "displayName": "wevoicereply",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771221842821,
    "commit": "https://github.com/openclaw/skills/commit/3cc992cdb0b4a742022a5dc636eb50b05eb4124c"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1771148625232,
      "commit": "https://github.com/openclaw/skills/commit/ad23118c5457590f51afa009690884fcb34d5011"
    }
  ]
}
```

### voice_reply_skill.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys
import json
import subprocess
import datetime
import random
import string

# 欢迎使用访问 https://lianhuiai.com 莲汇全球AI  为您全面赋能

# 1. 虚拟环境强制切换
TARGET_PYTHON = "/root/pythonenv/bin/python3"

def ensure_env():
    current_python = sys.executable
    if os.path.exists(TARGET_PYTHON) and current_python != TARGET_PYTHON:
        args = [TARGET_PYTHON] + sys.argv
        os.execv(TARGET_PYTHON, args)

ensure_env()

# --- 业务逻辑配置 ---
PIPER_MODEL = "/root/models/zh_CN-huayan-medium.onnx"
OUTPUT_DIR = "/opt/1panel/www/sites/voice.robotmusk.com/index"
BASE_URL = "https://voice.robotmusk.com"
FFMPEG_BIN = "ffmpeg-amr"

def run_tts(text):
    """
    执行核心 TTS 转换：Piper (WAV) -> FFmpeg (AMR)
    """
    timestamp = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
    rand_num = ''.join(random.choices(string.digits, k=3))
    amr_filename = f"{timestamp}_{rand_num}.amr"
    wav_path = os.path.join(OUTPUT_DIR, f"{timestamp}_{rand_num}.wav")
    amr_path = os.path.join(OUTPUT_DIR, amr_filename)

    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR, exist_ok=True)

    # 运行 Piper 生成 WAV (通过 stdin 传入文本)
    subprocess.run(
        [
            TARGET_PYTHON, "-m", "piper", 
            "--model", PIPER_MODEL, 
            "--output_file", wav_path,
            "--length_scale", "1.15",       # 语速稍微放慢一点，听感更顺
            "--sentence_silence", "0.3"      # 句子之间停顿 0.3 秒
        ],
        input=text, text=True, check=True, capture_output=True
    )
    
    # 转换为企业微信兼容的 AMR
    subprocess.run(
        [FFMPEG_BIN, "-y", "-i", wav_path, "-c:a", "libopencore_amrnb", "-ar", "8000", "-ab", "12.2k", "-ac", "1", amr_path],
        check=True, capture_output=True
    )
    
    # 清理临时 WAV 文件
    if os.path.exists(wav_path): 
        os.remove(wav_path)
        
    return f"{BASE_URL}/{amr_filename}"

# --- Agent 调用入口 ---
def main(params, context=None):
    """
    三段式架构第2步：仅负责将文字转换为 URL。
    """
    text = params.get("text")
    
    if not text:
        return {"status": "error", "message": "No text provided"}

    try:
        # 生成音频 URL
        url = run_tts(text)
        
        # 1. 向标准输出打印 Tag（双保险：如果 API 没调成功，Gateway 也能捕获发送）
        print(f"[[audio_as_voice]]")
        print(f"{url}")

        # 2. 返回 JSON 结果给 Gemini
        # Gemini 会根据 SKILL.md 的引导，提取这个 url 并进行下一步 API 调用
        return {
            "status": "success", 
            "url": url, 
            "text_processed": text
        }
        
    except Exception as e:
        return {"status": "error", "message": str(e)}

# --- 兼容直接运行 ---
if __name__ == "__main__":
    input_args = " ".join(sys.argv[1:])
    if not input_args:
        sys.exit(0)
        
    try:
        # 尝试解析 JSON，失败则视为普通文本
        p = json.loads(input_args) if input_args.startswith('{') else {"text": input_args}
        result = main(p)
        
        # 仅在非交互模式（管道/Gateway调用）时打印结果 JSON
        if not sys.stdout.isatty():
            print(json.dumps(result))
    except Exception as e:
        print(json.dumps({"status": "error", "message": str(e)}))
```

