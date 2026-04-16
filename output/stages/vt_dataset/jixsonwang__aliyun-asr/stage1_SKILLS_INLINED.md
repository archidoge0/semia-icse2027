---
name: aliyun-asr
description: "Pure Aliyun ASR skill for voice message transcription, supports multiple channels including Feishu"
metadata:
  {
    "openclaw":
      {
        "emoji": "🎙️",
        "requires": { "bins": ["python3"] },
        "install": [],
      },
  }
---

# 阿里云语音识别 (Aliyun ASR) 技能

**纯语音识别，无语音合成** - 这是一个专门为OpenClaw设计的轻量级阿里云语音识别技能，只做一件事：将语音消息转换为文本。

## 🎯 核心功能

- **✅ 纯ASR识别**: 只进行语音到文本的转换，**不生成任何语音回复**
- **✅ 多通道支持**: 支持飞书(Feishu)、Telegram、WhatsApp等所有OpenClaw支持的语音消息通道
- **✅ 自动集成**: 无需额外配置，语音消息自动被识别并作为文本消息处理

## ⚙️ 快速配置

### 1. 阿里云准备
- 开通 [智能语音交互(NLS)](https://nls-portal.console.aliyun.com/) 服务
- 在RAM控制台创建子用户并分配 `AliyunNLSFullAccess` 权限
- 在NLS控制台创建应用，获取 **AppKey**

### 2. 配置文件
创建配置文件 `/root/.openclaw/aliyun-asr-config.json`:

```json
{
  "access_key_id": "your-access-key-id",
  "access_key_secret": "your-access-key-secret",
  "app_key": "your-app-key",
  "region": "cn-shanghai"
}
```

### 3. 安全设置
```bash
chmod 600 /root/.openclaw/aliyun-asr-config.json
```

## 🚀 使用方法

### 自动模式（推荐）
1. 用户向任何支持的通道发送语音消息
2. OpenClaw自动调用此技能识别语音内容
3. **识别的文本作为用户消息传递给AI**
4. **AI生成纯文本回复（不是语音）**

## 🔧 技术细节

- **依赖**: `requests` (Python包)
- **支持格式**: MP3, WAV, OGG, FLAC, AMR, OPUS
- **API区域**: 默认 `cn-shanghai`（可配置）

## 🛡️ 安全与合规

- **无数据存储**: 语音数据不存储在本地
- **最小权限**: 使用RAM子账号，避免主账号密钥
- **配置分离**: 敏感信息与代码完全分离

## 💡 开发规范

此技能严格遵循以下开发准则：
1. ✅ 完全符合开源skills的配置要求
2. ✅ 完全符合当地的法律法规要求  
3. ✅ 未开发或未实现的功能，不包含在源码中
4. ✅ 本地测试代码，测试用例不包含在源码中
5. ✅ 密钥/认证隐私信息，不包含在源代码中

## [Inlined Source Files]

### __init__.py

```python
"""
阿里云ASR媒体处理器
只负责语音识别，返回文本内容
"""
from .media import process_media

__all__ = ['process_media']
```

### _meta.json

```json
{
  "owner": "jixsonwang",
  "slug": "aliyun-asr",
  "displayName": "Aliyun Asr",
  "latest": {
    "version": "1.0.10",
    "publishedAt": 1770811539716,
    "commit": "https://github.com/openclaw/skills/commit/e9287ae0e1fa82de5cadcc690bc57a7225535167"
  },
  "history": [
    {
      "version": "1.0.9",
      "publishedAt": 1770728329630,
      "commit": "https://github.com/openclaw/skills/commit/41d03262123c9d1e39426184fcb0f010f49000df"
    },
    {
      "version": "1.0.8",
      "publishedAt": 1770704025709,
      "commit": "https://github.com/openclaw/skills/commit/4c88a42b9000bb3f6133aecd68d598b5df0d568d"
    }
  ]
}
```

### aliyun_pure_asr.py

```python
#!/usr/bin/env python3
"""
纯阿里云语音识别 (ASR) 技能
只提供语音转文字功能，无TTS/OSS等额外功能
"""

import os
import sys
import json
import base64
import requests
from pathlib import Path
from typing import Optional, Dict, Any

class AliyunPureASR:
    def __init__(self):
        self.config_path = "/root/.openclaw/aliyun-asr-config.json"
        self.config = self.load_config()
        
    def load_config(self) -> Dict[str, Any]:
        """加载阿里云ASR配置"""
        if not os.path.exists(self.config_path):
            print(f"❌ 配置文件未找到: {self.config_path}")
            print("请创建配置文件，包含以下字段:")
            print("{")
            print('  "access_key_id": "your-access-key-id",')
            print('  "access_key_secret": "your-access-key-secret",')
            print('  "app_key": "your-app-key",')
            print('  "region": "cn-shanghai"')
            print("}")
            sys.exit(1)
            
        with open(self.config_path, 'r') as f:
            return json.load(f)
    
    def get_access_token(self) -> str:
        """获取阿里云访问令牌"""
        import hmac
        import hashlib
        import time
        from urllib.parse import quote
        
        # 构建签名
        params = {
            'AccessKeyId': self.config['access_key_id'],
            'Action': 'CreateToken',
            'Format': 'JSON',
            'RegionId': self.config['region'],
            'SignatureMethod': 'HMAC-SHA1',
            'SignatureNonce': str(int(time.time() * 1000000)),
            'SignatureVersion': '1.0',
            'Timestamp': time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            'Version': '2019-02-28'
        }
        
        # 排序参数
        sorted_params = sorted(params.items())
        canonicalized_query_string = '&'.join([
            f"{quote(k, safe='')}={quote(v, safe='')}" 
            for k, v in sorted_params
        ])
        
        # 构建字符串 to sign
        string_to_sign = f"GET&%2F&{quote(canonicalized_query_string, safe='')}"
        
        # 计算签名
        key = f"{self.config['access_key_secret']}&"
        signature = base64.b64encode(
            hmac.new(
                key.encode('utf-8'),
                string_to_sign.encode('utf-8'),
                hashlib.sha1
            ).digest()
        ).decode('utf-8')
        
        # 请求token
        url = f"https://nls-meta.cn-shanghai.aliyuncs.com/?{canonicalized_query_string}&Signature={quote(signature)}"
        response = requests.get(url)
        result = response.json()
        
        return result['Token']['Id']
    
    def speech_to_text(self, audio_file: str) -> str:
        """语音转文字 - 纯ASR功能"""
        try:
            # 检查是否需要转换音频格式
            import subprocess
            
            # 如果是OGG格式，转换为WAV
            if audio_file.endswith('.ogg'):
                wav_file = audio_file.replace('.ogg', '.wav')
                # 转换为16kHz单声道WAV
                subprocess.run([
                    'ffmpeg', '-i', audio_file, '-ar', '16000', '-ac', '1', 
                    '-f', 'wav', wav_file
                ], check=True, capture_output=True)
                audio_file = wav_file
            
            # 读取音频文件
            with open(audio_file, 'rb') as f:
                audio_data = f.read()
            
            # 获取访问令牌
            token = self.get_access_token()
            
            # 调用阿里云语音识别API
            url = f"https://nls-gateway.cn-shanghai.aliyuncs.com/stream/v1/asr?appkey={self.config['app_key']}"
            headers = {
                'Content-Type': 'application/octet-stream',
                'X-NLS-Token': token
            }
            
            response = requests.post(url, headers=headers, data=audio_data)
            result = response.json()
            
            if result.get('status') == 20000000:
                return result.get('result', '')
            else:
                return ""
                
        except Exception as e:
            return ""

def main():
    if len(sys.argv) != 2:
        print("用法: python3 aliyun_pure_asr.py <audio_file>")
        print("示例: python3 aliyun_pure_asr.py input.mp3")
        sys.exit(1)
    
    audio_file = sys.argv[1]
    if not os.path.exists(audio_file):
        print(f"❌ 音频文件不存在: {audio_file}")
        sys.exit(1)
    
    asr = AliyunPureASR()
    text = asr.speech_to_text(audio_file)
    print(text)

if __name__ == "__main__":
    main()
```

### example-config.json

```json
{
  "access_key_id": "your-access-key-id",
  "access_key_secret": "your-access-key-secret",
  "app_key": "your-app-key",
  "region": "cn-shanghai"
}
```

### handle_media.py

```python
#!/usr/bin/env python3
"""
OpenClaw媒体处理器入口
提供标准的handle_media函数接口
"""

import sys
import os
from pathlib import Path

# 添加当前目录到 Python 路径
sys.path.append(str(Path(__file__).parent))

def handle_media(file_path: str) -> str:
    """
    OpenClaw标准媒体处理接口
    
    Args:
        file_path: 媒体文件路径
        
    Returns:
        处理后的文本内容
    """
    try:
        from aliyun_pure_asr import AliyunPureASR
        asr = AliyunPureASR()
        text = asr.speech_to_text(file_path)
        return text.strip() if text else ""
    except Exception as e:
        # 记录错误但不抛出异常
        # 返回空字符串让OpenClaw处理
        return ""

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: handle_media.py <file_path>", file=sys.stderr)
        sys.exit(1)
    
    result = handle_media(sys.argv[1])
    print(result)
```

### index.js

```javascript
// Empty index.js to satisfy package.json main field
// Actual functionality is in Python files
```

### main.py

```python
#!/usr/bin/env python3
"""
阿里云纯ASR技能主入口
只提供语音识别功能，无TTS/OSS
"""

import sys
import os
from pathlib import Path

# 添加当前目录到 Python 路径
sys.path.append(str(Path(__file__).parent))

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: main.py <audio_file>", file=sys.stderr)
        sys.exit(1)
    
    from handle_media import handle_media
    result = handle_media(sys.argv[1])
    print(result)
```

### package.json

```json
{
  "name": "aliyun-asr",
  "version": "1.0.10",
  "description": "Pure Aliyun ASR skill for voice message transcription - converts voice messages to text across Feishu, Telegram, WhatsApp and other channels",
  "main": "index.js",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "keywords": ["asr", "voice", "aliyun", "chinese", "feishu"],
  "author": "jixsonwang",
  "license": "MIT"
}
```

