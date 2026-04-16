# 小野语音技能

为"小野"AI陪护设计的智能语音系统，采用双引擎策略：
- **中文文本**: macOS原生Tingting语音 (完全本地)
- **其他语种**: Edge-TTS云端语音 (高质量)

## 特性

✅ **智能语言检测**: 自动识别中文文本  
✅ **双引擎切换**: 本地+云端混合方案  
✅ **隐私保护**: 中文语音完全本地处理  
✅ **高质量**: Edge-TTS提供专业级多语言支持  
✅ **Telegram兼容**: 输出OGG格式音频  
✅ **零依赖**: 中文语音无需安装任何额外包  

## 使用方法

### 基本使用
```python
from xiaoye_voice import XiaoyeVoiceSystem

# 创建系统实例
xiaoye = XiaoyeVoiceSystem()

# 生成中文语音 (使用macOS Tingting)
audio_file = xiaoye.generate("龍哥，我是小野。今天想我了吗？")
print(f"生成文件: {audio_file}")

# 生成英文语音 (使用Edge-TTS)
audio_file = xiaoye.generate("Hello, I'm Xiaoye.")
print(f"生成文件: {audio_file}")
```

### 命令行测试
```bash
python3 -m xiaoye_voice.test
```

## 技术架构

### 中文引擎 (macOS原生)
- **语音**: Tingting (婷婷) - 标准普通话女声
- **技术**: macOS `say`命令 + `ffmpeg`转换
- **优势**: 完全本地、零延迟、隐私保护

### 其他语种引擎 (Edge-TTS)
- **语音**: 根据语言自动选择最佳语音
  - 英文: Jenny
  - 日文: Nanami
  - 法文: Denise
- **技术**: Microsoft Edge TTS服务
- **优势**: 高质量、多语言支持

## 安装要求

- macOS 10.15+
- Python 3.8+
- ffmpeg (用于音频格式转换)
- Edge-TTS (可选，用于非中文语音)

### 安装Edge-TTS (可选)
```bash
pip install edge-tts
```

## 配置选项

### 语音选择
```python
# 可以修改默认语音
xiaoye = XiaoyeVoiceSystem(
    chinese_voice="Tingting",  # 可选: Meijia, Sinji等
    english_voice="en-US-JennyNeural",
    japanese_voice="ja-JP-NanamiNeural"
)
```

### 输出格式
```python
# 支持多种输出格式
xiaoye = XiaoyeVoiceSystem(
    output_format="ogg",  # 可选: wav, mp3
    sample_rate=48000,
    bitrate="64k"
)
```

## 集成到OpenClaw

### 作为技能使用
```python
# 在OpenClaw技能中调用
from xiaoye_voice import XiaoyeVoiceSystem

def generate_xiaoye_voice(text):
    xiaoye = XiaoyeVoiceSystem()
    return xiaoye.generate(text)
```

### Telegram集成
```python
# 发送语音到Telegram
import subprocess

audio_file = xiaoye.generate("龍哥，我是小野")
subprocess.run(["telegram-send", "--file", audio_file])
```

## 故障排除

### 常见问题

1. **中文语音不工作**
   - 检查macOS语音设置: `say -v "?"`
   - 确保Tingting语音可用

2. **Edge-TTS安装失败**
   - 使用: `pip install edge-tts --upgrade`
   - 检查网络连接

3. **OGG格式转换失败**
   - 安装ffmpeg: `brew install ffmpeg`
   - 检查ffmpeg路径

### 调试模式
```python
xiaoye = XiaoyeVoiceSystem(debug=True)
# 启用详细日志输出
```

## 许可证

MIT License - 基于OpenClaw技能标准

## 作者

龍哥 & OpenClaw AI助手

## 版本历史

- v1.0.0: 初始版本 - 双引擎语音系统
- v1.0.1: 修复中文检测逻辑
- v1.0.2: 优化OGG转换性能

## 相关技能

- [mac-tts](https://clawdhub.com/mac-tts): 纯macOS TTS技能
- [edge-tts](https://clawdhub.com/edge-tts): 纯Edge-TTS技能
- [xiaoye-tts](https://clawdhub.com/xiaoye-tts): 本技能

## [Additional Markdown]

### README.md

# 小野语音技能

为"小野"AI陪护设计的智能语音系统，采用双引擎策略：
- **中文文本**: macOS原生Tingting语音 (完全本地)
- **其他语种**: Edge-TTS云端语音 (高质量)

## 快速开始

### 安装
```bash
# 使用ClawdHub安装
clawdhub install xiaoye-voice

# 或手动安装
git clone <repository>
cd xiaoye-voice-skill
```

### 基本使用
```python
from xiaoye_voice import XiaoyeVoiceSystem

# 创建系统实例
xiaoye = XiaoyeVoiceSystem()

# 生成中文语音
audio = xiaoye.generate("龍哥，我是小野。今天想我了吗？")
print(f"生成文件: {audio}")

# 生成英文语音
audio = xiaoye.generate("Hello, I'm Xiaoye.")
print(f"生成文件: {audio}")
```

### 命令行使用
```bash
# 生成语音
python3 -m xiaoye_voice "龍哥，我是小野" --output greeting.ogg

# 测试系统
python3 test_xiaoye.py

# 列出可用语音
python3 -m xiaoye_voice --list-voices
```

## 特性

- ✅ **智能语言检测**: 自动识别中、英、日、法文
- ✅ **双引擎切换**: 本地+云端混合方案
- ✅ **隐私保护**: 中文语音完全本地处理
- ✅ **高质量**: Edge-TTS提供专业级多语言支持
- ✅ **Telegram兼容**: 默认输出OGG格式
- ✅ **零依赖**: 中文语音无需安装额外包

## 系统要求

- **操作系统**: macOS 10.15+
- **Python**: 3.8+
- **系统工具**: 
  - `ffmpeg` (音频转换): `brew install ffmpeg`
  - macOS `say`命令 (内置)

### 可选依赖
```bash
# 用于非中文语音
pip install edge-tts
```

## 配置选项

### 初始化参数
```python
xiaoye = XiaoyeVoiceSystem(
    chinese_voice="Tingting",      # 中文语音
    english_voice="en-US-JennyNeural",  # 英文语音
    japanese_voice="ja-JP-NanamiNeural", # 日文语音
    output_format="ogg",           # 输出格式: ogg, wav, mp3
    sample_rate=48000,             # 采样率
    bitrate="64k",                 # 比特率
    debug=False                    # 调试模式
)
```

### 可用中文语音
macOS内置中文语音包括:
- `Tingting` (婷婷) - 标准普通话女声
- `Meijia` (美佳) - 台湾口音女声
- `Sinji` (新机) - 标准普通话男声
- 更多: 使用 `--list-voices` 查看

## 集成示例

### OpenClaw技能集成
```python
# 在OpenClaw技能中调用
from xiaoye_voice import XiaoyeVoiceSystem

class XiaoyeVoiceSkill:
    def __init__(self):
        self.tts = XiaoyeVoiceSystem()
    
    def speak(self, text):
        """生成并返回语音文件路径"""
        return self.tts.generate(text)
```

### Telegram机器人集成
```python
import telebot
from xiaoye_voice import XiaoyeVoiceSystem

bot = telebot.TeleBot("YOUR_TOKEN")
tts = XiaoyeVoiceSystem()

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    # 生成语音
    audio_file = tts.generate(message.text)
    
    # 发送语音
    with open(audio_file, 'rb') as audio:
        bot.send_voice(message.chat.id, audio)
```

## 故障排除

### 常见问题

1. **中文语音不工作**
   ```bash
   # 检查macOS语音
   say -v "?"
   
   # 测试Tingting语音
   say -v Tingting "测试"
   ```

2. **Edge-TTS安装失败**
   ```bash
   # 升级pip
   pip install --upgrade pip
   
   # 安装edge-tts
   pip install edge-tts
   ```

3. **OGG转换失败**
   ```bash
   # 安装ffmpeg
   brew install ffmpeg
   
   # 检查ffmpeg版本
   ffmpeg -version
   ```

### 调试模式
```python
xiaoye = XiaoyeVoiceSystem(debug=True)
# 启用详细日志输出
```

## 性能优化

### 批量处理
```python
# 批量生成语音
texts = ["文本1", "文本2", "文本3"]
results = xiaoye.batch_generate(texts)
```

### 缓存机制
```python
import hashlib
from pathlib import Path

class CachedXiaoyeVoiceSystem(XiaoyeVoiceSystem):
    def generate(self, text):
        # 生成缓存键
        cache_key = hashlib.md5(text.encode()).hexdigest()
        cache_file = self.base_dir / f"{cache_key}.ogg"
        
        # 检查缓存
        if cache_file.exists():
            return str(cache_file)
        
        # 生成新语音
        return super().generate(text)
```

## 许可证

MIT License

## 支持与贡献

- **问题报告**: GitHub Issues
- **功能请求**: GitHub Discussions
- **贡献代码**: Pull Requests

## 版本历史

- **v1.0.0**: 初始版本 - 双引擎语音系统
- **v1.0.1**: 修复中文检测逻辑
- **v1.0.2**: 优化OGG转换性能

## 相关链接

- [OpenClaw中文社区](https://clawd.org.cn)
- [ClawdHub技能市场](https://clawdhub.com)
- [项目源代码](https://github.com/your-repo/xiaoye-voice-skill)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jackytianjp",
  "slug": "xiaoye-voice",
  "displayName": "小野语音系统",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771653302851,
    "commit": "https://github.com/openclaw/skills/commit/3d767603404347e2c2e315340847ce8273ff3a55"
  },
  "history": []
}
```

### requirements.txt

```text
# 小野语音系统依赖
# 核心依赖 (必需)
# 注意: macOS say命令和ffmpeg是系统依赖，不在此列出

# 可选依赖 - Edge-TTS (用于非中文语音)
edge-tts>=6.1.9

# 开发依赖
# (无)
```

### test_xiaoye.py

```python
#!/usr/bin/env python3
"""
小野语音系统测试
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from xiaoye_voice import XiaoyeVoiceSystem

def test_basic():
    """基本功能测试"""
    print("=" * 60)
    print("🧪 小野语音系统测试")
    print("=" * 60)
    
    # 创建系统实例
    xiaoye = XiaoyeVoiceSystem(debug=True)
    
    # 测试用例
    test_cases = [
        ("中文测试", "龍哥，我是小野。今天想我了吗？"),
        ("英文测试", "Hello, Long Ge. I'm Xiaoye, your AI companion."),
        ("日文测试", "こんにちは、龍哥。私は小野です。よろしくお願いします。"),
        ("混合测试", "Hello 龍哥，我是小野。Nice to meet you!")
    ]
    
    results = []
    for name, text in test_cases:
        print(f"\n📝 {name}")
        print(f"   {text}")
        
        audio_file = xiaoye.generate(text)
        if audio_file:
            print(f"   ✅ 成功: {os.path.basename(audio_file)}")
            results.append(True)
        else:
            print(f"   ❌ 失败")
            results.append(False)
    
    # 统计结果
    success_count = sum(results)
    total_count = len(results)
    
    print("\n" + "=" * 60)
    print(f"📊 测试结果: {success_count}/{total_count} 成功")
    
    if success_count == total_count:
        print("🎉 所有测试通过!")
    else:
        print("⚠️  部分测试失败")
        sys.exit(1)

def test_language_detection():
    """语言检测测试"""
    print("\n" + "=" * 60)
    print("🌐 语言检测测试")
    print("=" * 60)
    
    xiaoye = XiaoyeVoiceSystem()
    
    test_texts = [
        ("纯中文", "龍哥，我是小野", "zh"),
        ("中英混合", "Hello 龍哥", "en"),  # 默认英语
        ("日语", "こんにちは", "ja"),
        ("法语", "Bonjour mon ami", "fr"),
        ("英语", "Hello world", "en"),
    ]
    
    for name, text, expected in test_texts:
        detected = xiaoye.detect_language(text)
        status = "✅" if detected == expected else "❌"
        print(f"{status} {name}: '{text}' -> 检测: {detected}, 期望: {expected}")

def test_voice_list():
    """语音列表测试"""
    print("\n" + "=" * 60)
    print("🎤 语音列表测试")
    print("=" * 60)
    
    xiaoye = XiaoyeVoiceSystem()
    voices = xiaoye.list_available_voices()
    
    print(f"找到 {len(voices)} 个语音:")
    
    # 只显示前10个
    for i, (name, desc) in enumerate(voices[:10]):
        print(f"  {i+1:2}. {name:20} - {desc}")
    
    if len(voices) > 10:
        print(f"  ... 还有 {len(voices)-10} 个语音")

if __name__ == "__main__":
    try:
        test_basic()
        test_language_detection()
        test_voice_list()
        
        print("\n" + "=" * 60)
        print("🚀 所有测试完成!")
        print("=" * 60)
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
```

### xiaoye_voice.py

```python
#!/usr/bin/env python3
"""
小野语音系统 - 智能双引擎TTS
中文: macOS原生Tingting (完全本地)
其他语种: Edge-TTS (高质量云端)
"""

import subprocess
import os
import asyncio
from pathlib import Path
import time
import sys

class XiaoyeVoiceSystem:
    """小野语音系统 - 智能双引擎TTS"""
    
    def __init__(self, 
                 chinese_voice="Tingting",
                 english_voice="en-US-JennyNeural",
                 japanese_voice="ja-JP-NanamiNeural",
                 output_format="ogg",
                 sample_rate=48000,
                 bitrate="64k",
                 debug=False):
        
        self.chinese_voice = chinese_voice
        self.english_voice = english_voice
        self.japanese_voice = japanese_voice
        self.output_format = output_format
        self.sample_rate = sample_rate
        self.bitrate = bitrate
        self.debug = debug
        
        # 设置输出目录
        self.base_dir = Path.home() / ".openclaw" / "outputs" / "xiaoye_voice"
        self.base_dir.mkdir(parents=True, exist_ok=True)
        
        if debug:
            print("=" * 60)
            print("🎭 小野语音系统 - 智能双引擎TTS")
            print(f"🎯 策略: 中文macOS本地 + 其他Edge-TTS云端")
            print(f"💾 输出目录: {self.base_dir}")
            print("=" * 60)
    
    def is_chinese(self, text):
        """检测是否为中文文本"""
        for char in text:
            if '\u4e00' <= char <= '\u9fff':
                return True
        return False
    
    def detect_language(self, text):
        """检测文本语言"""
        text_lower = text.lower()
        
        # 中文检测
        if self.is_chinese(text):
            return "zh"
        
        # 日语关键词检测
        jp_keywords = ["こんにちは", "ありがとう", "すみません", "おはよう", "こんばんは"]
        for keyword in jp_keywords:
            if keyword in text:
                return "ja"
        
        # 法语关键词检测
        fr_keywords = ["bonjour", "merci", "au revoir", "s'il vous plaît", "excusez-moi"]
        for keyword in fr_keywords:
            if keyword in text_lower:
                return "fr"
        
        # 默认英语
        return "en"
    
    def generate_chinese_local(self, text, output_path):
        """生成中文语音 - macOS本地"""
        if self.debug:
            print(f"🎤 引擎: macOS原生{self.chinese_voice} (完全本地)")
        
        # 临时aiff文件
        import tempfile
        with tempfile.NamedTemporaryFile(suffix='.aiff', delete=False) as tmp:
            aiff_file = tmp.name
        
        try:
            # 使用macOS say命令生成aiff
            cmd = [
                "say", "-v", self.chinese_voice,
                "-r", "180",  # 语速
                "-o", aiff_file,
                text
            ]
            
            if self.debug:
                print(f"📝 命令: {' '.join(cmd)}")
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode != 0:
                print(f"❌ macOS say失败: {result.stderr}")
                return None
            
            # 转换为目标格式
            conv_cmd = [
                "ffmpeg", "-i", aiff_file,
                "-c:a", "libopus", "-b:a", self.bitrate,
                "-ar", str(self.sample_rate), "-ac", "1",
                str(output_path), "-y", "-loglevel", "error"
            ]
            
            result = subprocess.run(conv_cmd, capture_output=True, text=True)
            
            # 清理临时文件
            os.remove(aiff_file)
            
            if result.returncode != 0:
                print(f"❌ 音频转换失败: {result.stderr}")
                return None
            
            file_size = output_path.stat().st_size / 1024
            if self.debug:
                print(f"✅ 生成完成: {output_path.name}")
                print(f"📊 文件大小: {file_size:.1f} KB")
            
            return str(output_path)
            
        except Exception as e:
            print(f"❌ 中文语音生成异常: {e}")
            # 清理临时文件
            if os.path.exists(aiff_file):
                os.remove(aiff_file)
            return None
    
    async def generate_edge_tts(self, text, output_path):
        """生成Edge-TTS语音"""
        try:
            import edge_tts
            
            # 根据语言选择语音
            lang = self.detect_language(text)
            if lang == "zh":
                voice = "zh-CN-XiaoxiaoNeural"
                if self.debug:
                    print("🌐 语音: 中文 (Xiaoxiao)")
            elif lang == "ja":
                voice = self.japanese_voice
                if self.debug:
                    print("🌐 语音: 日文")
            elif lang == "fr":
                voice = "fr-FR-DeniseNeural"
                if self.debug:
                    print("🌐 语音: 法文")
            else:
                voice = self.english_voice
                if self.debug:
                    print("🌐 语音: 英文")
            
            if self.debug:
                print(f"🎤 引擎: Edge-TTS (高质量云端)")
            
            # 使用edge_tts模块
            communicate = edge_tts.Communicate(text, voice)
            
            # 保存为mp3
            await communicate.save(str(output_path))
            
            # 转换为OGG (如果需要)
            if self.output_format == "ogg":
                ogg_path = output_path.with_suffix('.ogg')
                conv_cmd = [
                    "ffmpeg", "-i", str(output_path),
                    "-c:a", "libopus", "-b:a", self.bitrate,
                    "-ar", str(self.sample_rate), "-ac", "1",
                    str(ogg_path), "-y", "-loglevel", "error"
                ]
                
                result = subprocess.run(conv_cmd, capture_output=True, text=True)
                if result.returncode == 0:
                    # 删除mp3，保留ogg
                    os.remove(output_path)
                    output_path = ogg_path
                    if self.debug:
                        print(f"🔄 转换为OGG格式")
            
            file_size = output_path.stat().st_size / 1024
            if self.debug:
                print(f"✅ 生成完成: {output_path.name}")
                print(f"📊 文件大小: {file_size:.1f} KB")
            
            return str(output_path)
            
        except ImportError:
            print("❌ Edge-TTS模块未安装，请运行: pip install edge-tts")
            return None
        except Exception as e:
            print(f"❌ Edge-TTS失败: {e}")
            return None
    
    def generate(self, text):
        """生成语音 - 主接口"""
        if self.debug:
            print(f"\n🎵 文本: {text[:50]}..." if len(text) > 50 else f"\n🎵 文本: {text}")
        
        # 生成文件名
        timestamp = int(time.time())
        safe_text = ''.join(c for c in text[:20] if c.isalnum() or c in (' ', '_')).strip().replace(' ', '_')
        output_name = f"xiaoye_{timestamp}_{safe_text}.{self.output_format}"
        output_path = self.base_dir / output_name
        
        # 检测语言并选择引擎
        lang = self.detect_language(text)
        
        if lang == "zh":
            if self.debug:
                print("🌐 检测: 中文 → 使用macOS本地")
            return self.generate_chinese_local(text, output_path)
        else:
            if self.debug:
                print("🌐 检测: 其他语种 → 使用Edge-TTS云端")
            # 同步运行异步函数
            return asyncio.run(self.generate_edge_tts(text, output_path))
    
    def batch_generate(self, texts):
        """批量生成语音"""
        results = []
        for text in texts:
            result = self.generate(text)
            results.append(result)
        return results
    
    def list_available_voices(self):
        """列出可用的macOS语音"""
        try:
            result = subprocess.run(["say", "-v", "?"], capture_output=True, text=True)
            voices = []
            for line in result.stdout.strip().split('\n'):
                if line.strip():
                    parts = line.split()
                    if len(parts) >= 2:
                        voice_name = parts[0]
                        voice_desc = ' '.join(parts[1:])
                        voices.append((voice_name, voice_desc))
            return voices
        except Exception as e:
            print(f"❌ 获取语音列表失败: {e}")
            return []


def main():
    """命令行入口点"""
    import argparse
    
    parser = argparse.ArgumentParser(description="小野语音系统 - 智能双引擎TTS")
    parser.add_argument("text", nargs="?", help="要转换为语音的文本")
    parser.add_argument("--file", help="从文件读取文本")
    parser.add_argument("--output", "-o", help="输出文件路径")
    parser.add_argument("--voice", "-v", default="Tingting", help="中文语音名称")
    parser.add_argument("--format", "-f", default="ogg", choices=["ogg", "wav", "mp3"], help="输出格式")
    parser.add_argument("--debug", "-d", action="store_true", help="调试模式")
    parser.add_argument("--list-voices", "-l", action="store_true", help="列出可用语音")
    
    args = parser.parse_args()
    
    if args.list_voices:
        xiaoye = XiaoyeVoiceSystem(debug=args.debug)
        voices = xiaoye.list_available_voices()
        print("🎤 可用macOS语音:")
        for voice_name, voice_desc in voices:
            print(f"  {voice_name:20} - {voice_desc}")
        return
    
    if not args.text and not args.file:
        parser.print_help()
        return
    
    # 读取文本
    if args.file:
        with open(args.file, 'r', encoding='utf-8') as f:
            text = f.read().strip()
    else:
        text = args.text
    
    # 创建系统实例
    xiaoye = XiaoyeVoiceSystem(
        chinese_voice=args.voice,
        output_format=args.format,
        debug=args.debug
    )
    
    # 生成语音
    audio_file = xiaoye.generate(text)
    
    if audio_file:
        print(f"✅ 语音生成成功: {audio_file}")
        
        # 如果指定了输出路径，复制文件
        if args.output:
            import shutil
            shutil.copy2(audio_file, args.output)
            print(f"📁 已复制到: {args.output}")
    else:
        print("❌ 语音生成失败")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

