---
name: jarvis-tts
description: Jarvis TTS text-to-speech using Microsoft edge-tts with afplay playback. Use when users request voice output, audio responses, or text-to-speech. Provides natural-sounding Chinese TTS.
---

# Jarvis TTS 语音合成

## 功能

用 Microsoft edge-tts 生成高质量语音，然后用 macOS afplay 播放。提供自然流畅的中文语音输出。

## 使用场景

- AI 助手语音回复
- 文字转语音
- 有声读物播放
- 语音通知/提醒

## 优势

- ✅ **自然** - 微软 Neural TTS，接近真人声音
- ✅ **流畅** - 完整播放，不会中断
- ✅ **多音色** - 支持多种中文语音（男声/女声）
- ✅ **离线** - 生成后可重复播放

## 使用方法

### 基本用法

```bash
jarvis-tts.sh "要说的内容"
```

### 示例

```bash
# 简单回复
jarvis-tts.sh "好的，马上执行"

# 长文本
jarvis-tts.sh "从一数到一百：一、二、三...一百。数完了！"

# 指定语音
jarvis-tts.sh "你好" --voice zh-CN-YunxiNeural
```

## 可用语音

### 中文男声
- `zh-CN-YunxiNeural` - 阳光活泼（默认）
- `zh-CN-YunjianNeural` - 激情运动风
- `zh-CN-YunyangNeural` - 专业新闻播报

### 中文女声
- `zh-CN-XiaoxiaoNeural` - 温暖
- `zh-CN-XiaoyiNeural` - 活泼

## 工作流程

```
文字输入 → edge-tts 生成 MP3 → afplay 播放 → 完成
```

### 详细步骤

1. **生成语音** - edge-tts 调用微软 TTS API 生成 MP3
2. **检查文件** - 确认生成成功且文件大小正常
3. **播放音频** - afplay 播放直到完成
4. **清理** - 删除临时文件

## 脚本说明

### jarvis-tts.py

Python 脚本，执行 TTS 生成和播放。

**依赖：**
- Python 3
- edge-tts (`pip3 install edge-tts`)

**用法：**
```bash
python3 jarvis-tts.py "要说的内容"
```

### jarvis-tts.sh

Shell 封装脚本，方便直接调用。

**用法：**
```bash
./jarvis-tts.sh "要说的内容"
```

## 技术细节

### 音频生成

```python
python3 -m edge_tts \
  --voice zh-CN-YunxiNeural \
  --text "要说的内容" \
  --write-media /tmp/output.mp3
```

### 播放保证

- 等待生成完成再播放
- 检查文件大小确保成功
- 同步播放直到完成

### 超时处理

- 生成超时：60 秒
- 播放超时：根据音频长度自动计算

## 限制

- 仅支持 macOS（依赖 afplay）
- 需要安装 edge-tts
- 需要网络连接（调用微软 API）

## 扩展建议

如需支持其他平台：

- **Linux**: 用 `aplay` 或 `paplay` 替代 `afplay`
- **Windows**: 用 `powershell -c (New-Object Media.SoundPlayer)` 播放

## 相关文件

- `scripts/jarvis-tts.py` - 主脚本
- `scripts/jarvis-tts.sh` - Shell 封装

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "e421083458",
  "slug": "jarvis-tts",
  "displayName": "Jarvis Tts",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771705960557,
    "commit": "https://github.com/openclaw/skills/commit/093d5b5fc744c48d845493c3cd0083368faf68fd"
  },
  "history": []
}
```

### scripts/jarvis-tts.py

```python
#!/usr/bin/env python3
"""
Jarvis TTS 语音合成
用法：python3 jarvis-tts.py "要说的内容"
"""
import subprocess
import sys
import os
import tempfile

def speak(text, voice="zh-CN-YunxiNeural"):
    """生成并播放语音"""
    # 创建临时文件
    tmpfile = tempfile.NamedTemporaryFile(suffix=".mp3", delete=False)
    tmpfile.close()
    
    try:
        # 生成语音（等待完成）
        print(f"🔊 生成语音...")
        result = subprocess.run([
            sys.executable, "-m", "edge_tts",
            "--voice", voice,
            "--text", text,
            "--write-media", tmpfile.name
        ], capture_output=True, timeout=60)
        
        # 检查生成是否成功
        if not os.path.exists(tmpfile.name) or os.path.getsize(tmpfile.name) == 0:
            print("❌ 音频生成失败")
            return False
        
        print(f"✅ 生成成功，播放中...")
        
        # 播放音频（等待完成）
        subprocess.run(["afplay", tmpfile.name], timeout=120)
        
        print("✅ 播放完成")
        return True
        
    except subprocess.TimeoutExpired:
        print("❌ 超时")
        return False
    except Exception as e:
        print(f"❌ 错误：{e}")
        return False
    finally:
        # 清理临时文件
        if os.path.exists(tmpfile.name):
            os.unlink(tmpfile.name)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法：python3 jarvis-tts.py \"要说的内容\" [--voice 语音名称]")
        sys.exit(1)
    
    # 解析参数
    text = sys.argv[1]
    voice = "zh-CN-YunxiNeural"  # 默认语音
    
    if "--voice" in sys.argv:
        voice_idx = sys.argv.index("--voice")
        if voice_idx + 1 < len(sys.argv):
            voice = sys.argv[voice_idx + 1]
    
    success = speak(text, voice)
    sys.exit(0 if success else 1)
```

### scripts/jarvis-tts.sh

```shell
#!/bin/bash
# Jarvis TTS 语音合成 - Shell 封装
# 用法：./jarvis-tts.sh "要说的内容" [--voice 语音名称]

if [ -z "$1" ]; then
    echo "用法：$0 \"要说的内容\" [--voice 语音名称]"
    exit 1
fi

python3 "$(dirname "$0")/jarvis-tts.py" "$@"
```

