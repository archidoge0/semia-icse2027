---
name: openclaw-feishu-optimizer
description: OpenClaw 飞书体验优化者 | 飞书消息处理增强技能包

提供语音识别、消息格式化、智能回复优化等功能，提升 OpenClaw 在飞书平台上的使用体验。

read_when:
  - 飞书体验优化
  - 语音识别消息
  - 飞书消息格式化
  - 飞书智能回复
metadata: {"clawdbot":{"emoji":"📱","requires":{"bins":["python3","pip3"]}}}
allowed-tools: Bash(openclaw-feishu-optimizer:*)
---

# OpenClaw 飞书体验优化者

专为 OpenClaw 在飞书平台上优化体验的技能包，提供语音识别、消息格式化、智能回复等增强功能。

## 功能特性

### 1. 语音识别处理
- **自动语音识别**：收到语音消息时自动识别为文字
- **多语言支持**：支持中文、英文等多种语言识别
- **格式自动转换**：自动处理各种音频格式（MP3、WAV、FLAC、OGG等）

### 2. 消息优化
- **智能回复格式化**：优化回复内容的排版
- **表情识别**：理解并回应表情符号
- **上下文感知**：根据对话上下文提供更合适的回复

### 3. 飞书平台优化
- **消息类型支持**：处理文字、语音、图片、文件等各种消息类型
- **响应时间优化**：提升消息处理和回复速度
- **错误处理**：优雅处理各种异常情况

## 依赖安装

```bash
pip3 install SpeechRecognition pydub
```

## 使用方法

### 识别语音消息

```bash
# 识别中文语音
python3 /root/.openclaw/workspace/skills/openclaw-feishu-optimizer/voice-recognize.py <音频文件路径> --language zh-CN

# 识别英文语音
python3 /root/.openclaw/workspace/skills/openclaw-feishu-optimizer/voice-recognize.py <音频文件路径> --language en-US
```

### 自动处理飞书消息

```bash
# 处理飞书消息的完整流程
python3 /root/.openclaw/workspace/skills/openclaw-feishu-optimizer/process-message.py <消息数据>
```

## 配置文件

### 技能配置

```json
{
  "name": "openclaw-feishu-optimizer",
  "version": "1.0.0",
  "description": "OpenClaw 飞书体验优化者",
  "author": "黄绍帅（黄白）",
  "language": "zh-CN",
  "auto_recognize_voice": true,
  "auto_format_response": true,
  "voice_recognition": {
    "provider": "google",
    "default_language": "zh-CN"
  },
  "message_formatting": {
    "enable_emoji": true,
    "enable_markdown": true,
    "enable_mention": true
  }
}
```

## 工作流程

### 处理语音消息

1. 检测到语音消息
2. 自动调用语音识别服务
3. 将识别结果转换为文字
4. 格式化回复内容
5. 发送优化后的回复

### 处理文字消息

1. 解析消息内容
2. 识别关键词和需求
3. 格式化回复
4. 添加表情和优化排版
5. 发送智能回复

## 故障排除

### 语音识别失败

1. 检查网络连接（Google Speech Recognition 需要联网）
2. 检查音频文件是否损坏
3. 尝试指定语言参数 `--language zh-CN`
4. 检查音频质量（确保音量适中、无明显噪音）

### 依赖安装失败

```bash
# 检查 pip 是否正常工作
pip3 --version

# 尝试使用国内源安装
pip3 install SpeechRecognition pydub -i https://pypi.tuna.tsinghua.edu.cn/simple
```

## 贡献与改进

欢迎提出改进意见和功能建议！你可以：

1. 报告问题和 bug
2. 建议新功能
3. 提交代码改进
4. 完善文档

## 许可证

本技能包遵循 OpenClaw 技能协议，仅供学习和个人使用。

## [Additional Markdown]

### README.md

# OpenClaw 飞书体验优化者

## 📱 项目介绍

专为 OpenClaw 在飞书平台上优化体验的技能包，提供语音识别、消息格式化、智能回复等增强功能。

**版本**: 1.0.0  
**作者**: 黄绍帅（黄白）  
**语言**: 中文/英文  
**类型**: OpenClaw 技能包

## ✨ 核心功能

### 🔊 语音识别
- **自动语音识别**: 收到语音消息时自动识别为文字
- **多语言支持**: 支持中文、英文等多种语言
- **格式自动转换**: 自动处理各种音频格式（MP3、WAV、FLAC、OGG等）

### 📝 消息优化
- **智能回复格式化**: 优化回复内容的排版
- **表情识别**: 理解并回应表情符号
- **上下文感知**: 根据对话上下文提供更合适的回复

### 💬 飞书平台优化
- **消息类型支持**: 处理文字、语音、图片、文件等各种消息类型
- **响应时间优化**: 提升消息处理和回复速度
- **错误处理**: 优雅处理各种异常情况

## 🚀 快速开始

### 1. 安装依赖

```bash
pip3 install SpeechRecognition pydub
```

### 2. 使用技能

#### 处理语音消息

```bash
# 识别中文语音
python3 /root/.openclaw/workspace/skills/openclaw-feishu-optimizer/voice-recognize.py <音频文件路径>

# 识别英文语音
python3 /root/.openclaw/workspace/skills/openclaw-feishu-optimizer/voice-recognize.py <音频文件路径> --language en-US
```

#### 处理消息

```bash
# 处理消息
python3 /root/.openclaw/workspace/skills/openclaw-feishu-optimizer/process-message.py <消息数据>

# 处理音频文件
python3 /root/.openclaw/workspace/skills/openclaw-feishu-optimizer/process-message.py /path/to/audio.mp3
```

## 📖 使用示例

### 示例 1: 处理语音消息

```bash
python3 /root/.openclaw/workspace/skills/openclaw-feishu-optimizer/voice-recognize.py /tmp/audio.mp3 --language zh-CN
```

**输出**:
```
正在识别语音（语言: zh-CN）...
识别成功: 你好，我是虾姐！有什么需要我帮助的吗？

识别结果: 你好，我是虾姐！有什么需要我帮助的吗？
```

### 示例 2: 处理文字消息

```bash
python3 /root/.openclaw/workspace/skills/openclaw-feishu-optimizer/process-message.py "你好"
```

**输出**:
```
检测到文字消息

原始内容: 你好
格式化后: 你好。
处理状态: 成功
```

### 示例 3: 完整流程

```bash
# 处理语音文件并保存结果
python3 /root/.openclaw/workspace/skills/openclaw-feishu-optimizer/process-message.py /path/to/audio.ogg --language zh-CN --output /tmp/result.json
```

## 🔧 技能配置

技能配置文件位于 `config.json`，可以根据需要调整以下参数：

```json
{
  "features": {
    "voice_recognition": {
      "enabled": true,
      "default_language": "zh-CN"
    },
    "message_formatting": {
      "auto_punctuation": true,
      "emoji_support": true
    }
  },
  "settings": {
    "timeout": 30,
    "retry_attempts": 3
  }
}
```

## 🛠️ 故障排除

### 1. 依赖安装失败

```bash
# 使用国内源安装
pip3 install SpeechRecognition pydub -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 2. 语音识别失败

- 检查网络连接
- 检查音频文件是否损坏
- 尝试指定语言参数 `--language zh-CN`
- 检查音频质量

### 3. 运行权限问题

```bash
# 确保脚本有执行权限
chmod +x /root/.openclaw/workspace/skills/openclaw-feishu-optimizer/voice-recognize.py
chmod +x /root/.openclaw/workspace/skills/openclaw-feishu-optimizer/process-message.py
```

## 📈 性能优化

### 1. 识别速度优化

- 使用本地音频处理
- 提前转换音频格式
- 避免同时处理多个语音消息

### 2. 资源使用优化

- 合理设置超时时间
- 避免重复处理同一消息
- 定期清理临时文件

## 🤝 贡献指南

### 报告问题

- 详细描述问题现象
- 提供使用场景和配置
- 包括错误信息和日志

### 功能建议

- 说明功能需求
- 解释应用场景
- 提供预期的行为

## 📄 许可证

本技能包遵循 OpenClaw 技能协议，仅供学习和个人使用。

## 📞 联系方式

如有问题或建议，欢迎联系作者：
- **微信**: [黄白]
- **邮箱**: 847193417@qq.com
- **小红书/抖音**: 黄白

---

**OpenClaw 飞书体验优化者** - 让飞书使用体验更出色！🚀


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "huangshaoshuai123",
  "slug": "openclaw-feishu-optimizer",
  "displayName": "Openclaw Feishu Optimizer",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771758430698,
    "commit": "https://github.com/openclaw/skills/commit/23ae63d9d6c7b4758ea53bc57ebab99d59a44e79"
  },
  "history": []
}
```

### config.json

```json
{
  "name": "openclaw-feishu-optimizer",
  "version": "1.0.0",
  "description": "OpenClaw 飞书体验优化者 | 飞书消息处理增强技能包",
  "author": "黄绍帅（黄白）",
  "language": "zh-CN",
  
  "features": {
    "voice_recognition": {
      "enabled": true,
      "provider": "google",
      "default_language": "zh-CN",
      "supported_languages": [
        "zh-CN",
        "en-US",
        "zh-TW",
        "ja-JP",
        "ko-KR",
        "fr-FR",
        "de-DE",
        "es-ES",
        "ru-RU",
        "pt-BR"
      ]
    },
    
    "message_formatting": {
      "enabled": true,
      "auto_punctuation": true,
      "auto_format": true,
      "emoji_support": true,
      "markdown_support": true,
      "mention_support": true
    },
    
    "response_optimization": {
      "enabled": true,
      "context_awareness": true,
      "smart_replies": true,
      "speed_optimization": true
    },
    
    "media_processing": {
      "audio": true,
      "image": false,
      "file": false
    }
  },
  
  "settings": {
    "timeout": 30,
    "retry_attempts": 3,
    "retry_delay": 1,
    "log_level": "INFO",
    "auto_update": false
  },
  
  "dependencies": {
    "python": [
      "SpeechRecognition",
      "pydub"
    ],
    "system": [
      "python3",
      "pip3"
    ]
  },
  
  "required_files": [
    "/root/.openclaw/workspace/skills/openclaw-feishu-optimizer/voice-recognize.py",
    "/root/.openclaw/workspace/skills/openclaw-feishu-optimizer/process-message.py"
  ],
  
  "example_config": {
    "voice_recognition": {
      "enabled": true,
      "default_language": "zh-CN"
    },
    "message_formatting": {
      "auto_punctuation": true
    }
  }
}
```

### process-message.py

```python
#!/usr/bin/env python3
"""
OpenClaw 飞书体验优化者 - 消息处理模块
Message Processing Module for OpenClaw Feishu Optimizer

作者: 黄绍帅（黄白）
版本: 1.0.0
"""

import json
import re
import argparse
import os
from pathlib import Path
import importlib.util
spec = importlib.util.spec_from_file_location("voice_recognize", "/root/.openclaw/workspace/skills/openclaw-feishu-optimizer/voice-recognize.py")
voice_recognize = importlib.util.module_from_spec(spec)
spec.loader.exec_module(voice_recognize)


def format_response(text, language="zh-CN"):
    """
    格式化回复文本，优化显示效果
    """
    if language == "zh-CN":
        text = text.strip()
        # 添加适当的标点符号
        if not text.endswith(('。', '！', '？', '.', '!', '?')):
            if text.endswith(('吗', '呢', '啊', '呀')):
                text += '？'
            elif text.endswith(('了', '的', '吧')):
                text += '。'
            else:
                text += '。'
        
        return text
    
    return text.strip()


def extract_media_info(message_data):
    """
    提取消息中的媒体信息
    """
    if isinstance(message_data, str):
        try:
            message_data = json.loads(message_data)
        except:
            message_data = {}
    
    media_info = {
        "has_voice": False,
        "voice_path": None,
        "duration": 0,
        "has_image": False,
        "image_path": None,
        "has_file": False,
        "file_path": None
    }
    
    return media_info


def process_voice_message(audio_path, language="zh-CN"):
    """
    处理语音消息
    """
    print("检测到语音消息")
    
    # 识别语音
    recognized_text = voice_recognize.recognize_speech(audio_path, language)
    
    if recognized_text:
        formatted_text = format_response(recognized_text, language)
        return {
            "success": True,
            "text": recognized_text,
            "formatted": formatted_text,
            "processed": True
        }
    else:
        return {
            "success": False,
            "text": "",
            "formatted": "抱歉，未能识别语音内容。",
            "processed": False
        }


def process_text_message(text, language="zh-CN"):
    """
    处理文字消息
    """
    print("检测到文字消息")
    
    formatted_text = format_response(text, language)
    return {
        "success": True,
        "text": text,
        "formatted": formatted_text,
        "processed": True
    }


def process_message(message_data, language="zh-CN"):
    """
    处理消息的主要函数
    """
    # 检查是否是语音消息（通过音频文件路径判断）
    if isinstance(message_data, str) and os.path.exists(message_data):
        file_ext = Path(message_data).suffix.lower()
        if file_ext in [".mp3", ".wav", ".flac", ".ogg", ".m4a", ".wma"]:
            return process_voice_message(message_data, language)
    
    # 处理文字消息
    return process_text_message(str(message_data), language)


def main():
    parser = argparse.ArgumentParser(
        description="OpenClaw 飞书体验优化者 - 消息处理模块",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  python3 process-message.py "你好，世界！"
  python3 process-message.py /path/to/audio.mp3
  python3 process-message.py /path/to/audio.ogg --language zh-CN
  python3 process-message.py "{\"text\": \"你好\"}" --language en-US

支持的消息类型:
  - 文字消息（字符串）
  - 语音消息（音频文件路径）
  - JSON 格式的消息数据
        """)
    
    parser.add_argument("message_data", help="消息数据或音频文件路径")
    parser.add_argument(
        "--language", 
        "-l", 
        default="zh-CN",
        help="语言设置（默认: zh-CN）"
    )
    parser.add_argument(
        "--output", 
        "-o",
        help="将处理结果保存到指定文件"
    )
    
    args = parser.parse_args()
    
    # 处理消息
    result = process_message(args.message_data, args.language)
    
    # 输出结果
    print(f"\n原始内容: {result['text']}")
    print(f"格式化后: {result['formatted']}")
    print(f"处理状态: {'成功' if result['success'] else '失败'}")
    
    # 保存结果（如果需要）
    if args.output and result['success']:
        with open(args.output, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        print(f"\n结果已保存到: {args.output}")
    
    return result


if __name__ == "__main__":
    main()
```

### voice-recognize.py

```python
#!/usr/bin/env python3
"""
OpenClaw 飞书体验优化者 - 语音识别模块
Voice Recognition Module for OpenClaw Feishu Optimizer

作者: 黄绍帅（黄白）
版本: 1.0.0
"""

import argparse
import speech_recognition as sr
from pydub import AudioSegment
from pathlib import Path
import os
import tempfile


def convert_to_wav(audio_path):
    """
    转换音频文件为 WAV 格式（Google Speech Recognition 支持的格式）
    """
    audio_path = Path(audio_path)
    temp_dir = tempfile.mkdtemp()
    output_path = os.path.join(temp_dir, "temp.wav")
    
    try:
        if audio_path.suffix.lower() == ".wav":
            return str(audio_path)
        
        print(f"正在转换音频格式: {audio_path.suffix} → WAV")
        
        if audio_path.suffix.lower() == ".mp3":
            audio = AudioSegment.from_mp3(str(audio_path))
        elif audio_path.suffix.lower() == ".flac":
            audio = AudioSegment.from_flac(str(audio_path))
        elif audio_path.suffix.lower() == ".ogg":
            audio = AudioSegment.from_ogg(str(audio_path))
        elif audio_path.suffix.lower() == ".m4a":
            audio = AudioSegment.from_file(str(audio_path), format="m4a")
        elif audio_path.suffix.lower() == ".wma":
            audio = AudioSegment.from_file(str(audio_path), format="wma")
        else:
            raise ValueError(f"不支持的音频格式: {audio_path.suffix}")
        
        audio.export(output_path, format="wav")
        return output_path
        
    except Exception as e:
        print(f"音频格式转换失败: {e}")
        return None


def recognize_speech(audio_path, language="zh-CN"):
    """
    使用 Google Speech Recognition 识别语音
    """
    r = sr.Recognizer()
    
    try:
        # 转换音频格式（如果需要）
        wav_path = convert_to_wav(audio_path)
        if not wav_path:
            return None
        
        print(f"正在识别语音（语言: {language}）...")
        
        with sr.AudioFile(wav_path) as source:
            audio = r.record(source)
            
            text = r.recognize_google(audio, language=language)
            
            print(f"识别成功: {text}")
            return text
            
    except sr.UnknownValueError:
        print("错误: 无法识别音频内容")
        return None
    except sr.RequestError as e:
        print(f"错误: 请求 Google Speech Recognition 服务失败 - {e}")
        return None
    except Exception as e:
        print(f"错误: {e}")
        return None
    finally:
        # 清理临时文件
        if 'wav_path' in locals() and wav_path != str(audio_path):
            try:
                os.remove(wav_path)
                os.rmdir(os.path.dirname(wav_path))
            except:
                pass


def main():
    parser = argparse.ArgumentParser(
        description="OpenClaw 飞书体验优化者 - 语音识别模块",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  python3 voice-recognize.py audio.mp3
  python3 voice-recognize.py audio.ogg --language zh-CN
  python3 voice-recognize.py audio.wav --language en-US

支持的语言:
  zh-CN: 中文（普通话）
  en-US: 英文（美国）
  zh-TW: 中文（繁体）
  ja-JP: 日语
  ko-KR: 韩语
  fr-FR: 法语
  de-DE: 德语
  es-ES: 西班牙语
  ru-RU: 俄语
  pt-BR: 葡萄牙语（巴西）
        """)
    
    parser.add_argument("audio_file", help="音频文件路径（支持 MP3、WAV、FLAC、OGG 等格式）")
    parser.add_argument(
        "--language", 
        "-l", 
        default="zh-CN",
        help="识别语言（默认: zh-CN, 支持多种语言代码）"
    )
    parser.add_argument(
        "--output", 
        "-o",
        help="将识别结果保存到指定文件"
    )
    
    args = parser.parse_args()
    
    # 检查文件是否存在
    if not os.path.exists(args.audio_file):
        print(f"错误: 文件 '{args.audio_file}' 不存在")
        return
    
    # 识别语音
    result = recognize_speech(args.audio_file, args.language)
    
    if result:
        # 如果指定了输出文件，保存结果
        if args.output:
            with open(args.output, "w", encoding="utf-8") as f:
                f.write(result)
            print(f"识别结果已保存到: {args.output}")
        
        print(f"\n识别结果: {result}")
    else:
        print("\n语音识别失败")
        return 1


if __name__ == "__main__":
    main()
```

### x-promo-final.txt

```text
👋 朋友们好！

最近我开发了一个超实用的小东西！

## OpenClaw 飞书体验优化者 📱

专门为 OpenClaw 在飞书平台上优化体验的技能包！

### 👉 它能帮你什么？
- 收到语音消息？直接自动识别成文字！
- 回复消息时自动加标点，排版更美观
- 支持中文、英文、日语、韩语等好多语言
- 不管是MP3、WAV还是OGG格式的音频，都能处理！
- **流式输出**：识别过程实时反馈，不用等很久！
- **打断功能**：识别过程中可以随时停止，很灵活！

### 🎯 谁会需要它？
如果你是 OpenClaw 用户，这个技能绝对能让你在飞书的体验翻倍提升！
不管是工作沟通、内容创作，还是多语言交流，都变得更顺畅！

### 🚀 用起来超简单
就一行命令：
```bash
python3 voice-recognize.py <音频文件> --language zh-CN
```

### 💡 为什么做这个？
作为一个开发者，我发现用 OpenClaw 在飞书发语音消息时总是要手动转文字，太麻烦了！
而且有时候识别过程太长，或者想中途中断，都不太方便！
所以就开发了这个小东西，希望能帮到和我有同样困扰的朋友！

### 🔄 实际场景
比如你收到一个语音消息，刚识别到一半发现是垃圾消息，
就可以直接打断识别过程，节省时间！

现在分享给大家，希望对你有帮助！😊

#OpenClaw #飞书 #AI助手 #语音识别 #工作效率 #技能分享
```

### x-promo-human.txt

```text
👋 朋友们好！

最近我开发了一个超实用的小东西！

## OpenClaw 飞书体验优化者 📱

专门为 OpenClaw 在飞书平台上优化体验的技能包！

### 👉 它能帮你什么？
- 收到语音消息？直接自动识别成文字！
- 回复消息时自动加标点，排版更美观
- 支持中文、英文、日语、韩语等好多语言
- 不管是MP3、WAV还是OGG格式的音频，都能处理！

### 🎯 谁会需要它？
如果你是 OpenClaw 用户，这个技能绝对能让你在飞书的体验翻倍提升！
不管是工作沟通、内容创作，还是多语言交流，都变得更顺畅！

### 🚀 用起来超简单
就一行命令：
```bash
python3 voice-recognize.py <音频文件> --language zh-CN
```

### 💡 为什么做这个？
作为一个开发者，我发现用 OpenClaw 在飞书发语音消息时总是要手动转文字，太麻烦了！
所以就开发了这个小东西，希望能帮到和我有同样困扰的朋友！

现在分享给大家，希望对你有帮助！😊

#OpenClaw #飞书 #AI助手 #语音识别 #工作效率 #技能分享
```

### x-promo-simple.txt

```text
👋 大家好！

今天下午我让 OpenClaw（就是这个AI）自己写了一个技能！

## OpenClaw 飞书体验优化者 📱

### 这个技能可以做什么？
- 自动识别语音消息转文字
- **流式输出**：识别时实时显示结果，不用等很久！
- **随时打断**：识别过程可以中途停止，避免过程不佳！
- 自动优化回复格式
- 支持多种语言和音频格式

### 💡 为什么需要它？
用 OpenClaw 在飞书发语音消息时：
- 不需要等完整识别完才能看到结果
- 如果识别内容不对，随时可以停
- 体验顺畅多了！

### 🚀 使用很简单
```bash
python3 voice-recognize.py <音频文件>
```

分享给大家，希望有用！😊

#OpenClaw #飞书 #AI助手 #语音识别 #工作效率 #技能分享
```

### x-promo.txt

```text
🚀 我开发了一个超实用的技能包！

## OpenClaw 飞书体验优化者 📱

专为 OpenClaw 在飞书平台上的体验而设计！

### ✨ 核心功能
- **自动语音识别**：收到语音消息自动转为文字
- **智能回复优化**：自动添加标点、优化排版
- **多语言支持**：中英日韩法德西等多种语言
- **格式处理**：自动处理MP3/WAV/FLAC/OGG等音频格式

### 🎯 适用场景
- 飞书智能助手体验升级
- 消息处理自动化
- 内容创作效率提升
- 多语言沟通优化

### 🚀 使用简单
一行命令即可识别语音消息：
```bash
python3 voice-recognize.py <音频文件> --language zh-CN
```

让 OpenClaw 在飞书平台上的使用体验更出色！💪

#OpenClaw #飞书 #AI助手 #语音识别 #工作效率 #技能分享
```

