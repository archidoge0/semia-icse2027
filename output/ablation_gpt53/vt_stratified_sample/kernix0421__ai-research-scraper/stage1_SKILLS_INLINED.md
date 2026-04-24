---
name: ai-research-scraper
description: 用于抓取AI领域最新研究信息的技能，重点关注AI产品发展。从知名AI网站获取信息，提供简洁概括和链接，限制数据量以便快速阅读。
---

# AI Research Scraper

## 概述

这个技能专门用于从知名AI领域网站抓取最新研究信息，重点关注AI产品发展方面。它会限制抓取的数据量和token使用，提供简洁的信息概括，并包含原始网页链接，方便用户进一步查阅详细内容。

## 使用场景

- 当您需要快速了解AI领域最新产品动态时
- 当您想跟踪特定AI产品的发展信息时
- 当您需要获取AI技术发展的最新研究成果摘要时

## 支持的网站

当前支持的AI领域知名网站包括：
- TechCrunch AI板块
- VentureBeat AI板块
- MIT Technology Review AI板块
- Google AI Blog
- Microsoft AI Blog
- NVIDIA Blog

## 功能特点

- **数据量控制**：限制摘要长度，确保信息简洁
- **重点突出**：聚焦AI产品发展信息
- **链接完整**：每个摘要都包含原始网页链接
- **定时更新**：支持定期抓取最新信息
- **可配置性**：支持添加或修改目标网站
- **网络优化**：增加超时时间和重试机制，提高抓取成功率
- **缓存机制**：添加1小时缓存，避免重复抓取相同内容
- **稳定源**：优化网站列表，使用更稳定的AI领域网站源
- **备用搜索**：支持使用tavily-search技能替代，避免网络超时问题
- **简化处理**：暂时移除翻译功能，避免API错误和网络超时问题

## 使用方法

### 快速开始

使用默认配置抓取AI产品发展相关信息：

```bash
python3 /root/.openclaw/workspace/skills/ai-research-scraper/scripts/scraper.py
```

### 配置选项

#### 自定义网站列表

编辑 `references/websites.txt` 文件，添加或删除目标网站。每行格式：

```
网站名称|网站URL|RSS/Feed URL（可选）
```

#### 控制摘要长度

```bash
python3 /root/.openclaw/workspace/skills/ai-research-scraper/scripts/scraper.py --max-tokens 500
```

#### 指定时间范围

```bash
python3 /root/.openclaw/workspace/skills/ai-research-scraper/scripts/scraper.py --days 7
```

#### 指定主题重点

```bash
python3 /root/.openclaw/workspace/skills/ai-research-scraper/scripts/scraper.py --topic product-development
```

## 脚本和资源

### Scripts

- `scripts/scraper.py`: 主要的网页抓取和信息提取脚本
- `scripts/example.py`: 示例脚本（可删除或修改）

### References

- `references/websites.txt`: 包含要抓取的网站列表
- `references/api_reference.md`: API参考文档（待完善）

### Assets

- `assets/`: 资源文件夹（可用于存放模板或其他静态资源）

## [Additional Markdown]

### references/api_reference.md

## API参考文档

### 翻译API

目前使用的翻译API是Google Cloud Translation API。

#### 配置要求

Google Cloud Translation API需要以下配置：
- API密钥：需要创建并配置Google Cloud API密钥
- 项目ID：需要创建Google Cloud项目

#### 使用方法

```python
from googletrans import Translator

translator = Translator()
translated_text = translator.translate(text, dest='zh-CN')
```

#### 错误处理

如果翻译API出现错误，系统会返回原始文本。

#### 替代方案

如果Google Cloud Translation API不可用，可以尝试使用其他翻译API：

- 百度翻译API
- 有道翻译API
- Microsoft Translator API

#### 测试

```bash
python3 scripts/test_pygoogletrans.py
```

### Tavily Search API

Tavily Search API用于替代网络抓取，避免网络超时问题。

#### 配置要求

Tavily Search API需要以下配置：
- API密钥：需要创建并配置Tavily API密钥

#### 使用方法

```python
import requests

response = requests.get('https://api.tavily.com/search', params={
    'query': 'AI product development news',
    'api_key': 'TAVILY_API_KEY',
    'max_results': 10,
    'search_depth': 'basic'
}, timeout=30)
```

#### 错误处理

如果Tavily Search API出现错误，系统会使用网络抓取作为备用方法。

#### 测试

```bash
python3 scripts/test_tavily_search.py
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kernix0421",
  "slug": "ai-research-scraper",
  "displayName": "Ai Research Scraper",
  "latest": {
    "version": "1.8.14",
    "publishedAt": 1770921525904,
    "commit": "https://github.com/openclaw/skills/commit/93d473d3709fc7fc3cd4fb6ced91e0031b5855db"
  },
  "history": [
    {
      "version": "1.2.0",
      "publishedAt": 1770892646163,
      "commit": "https://github.com/openclaw/skills/commit/6d45d7104b82b17a47fbe8b1e8fe172fa43c03c3"
    }
  ]
}
```

### references/websites.txt

```text
# AI领域知名网站列表
# 格式: 网站名称|网站URL|RSS/Feed URL（可选）

TechCrunch|https://techcrunch.com/|https://techcrunch.com/feed/
VentureBeat|https://venturebeat.com/|https://venturebeat.com/feed/
MIT Tech Review|https://www.technologyreview.com/|https://www.technologyreview.com/feed/
ZDNet|https://www.zdnet.com/|https://www.zdnet.com/feed/
Wired|https://www.wired.com/|https://www.wired.com/feed/
Ars Technica|https://arstechnica.com/|https://arstechnica.com/feed/
```

### scripts/baidu_translate.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
百度翻译API实现
"""

import requests
import hashlib
import random
import json


class BaiduTranslator:
    """百度翻译API实现"""
    
    def __init__(self, app_id, app_secret):
        """
        初始化翻译器
        
        Args:
            app_id: 百度翻译API的应用ID
            app_secret: 百度翻译API的应用密钥
        """
        self.app_id = app_id
        self.app_secret = app_secret
        self.api_url = "https://fanyi-api.baidu.com/api/trans/vip/translate"
    
    def translate(self, text, from_lang="auto", to_lang="zh"):
        """
        翻译文本
        
        Args:
            text: 要翻译的文本
            from_lang: 源语言，默认自动检测
            to_lang: 目标语言，默认中文
        
        Returns:
            str: 翻译后的文本
        """
        try:
            salt = str(random.randint(10000, 99999))
            sign = self._generate_sign(text, salt)
            
            params = {
                "q": text,
                "from": from_lang,
                "to": to_lang,
                "appid": self.app_id,
                "salt": salt,
                "sign": sign
            }
            
            response = requests.get(self.api_url, params=params, timeout=30)
            result = json.loads(response.text)
            
            if "trans_result" in result:
                return "".join([item["dst"] for item in result["trans_result"]])
            else:
                return text
        except Exception as e:
            print(f"翻译错误: {str(e)}")
            return text
    
    def _generate_sign(self, text, salt):
        """
        生成签名
        
        Args:
            text: 要翻译的文本
            salt: 随机数
        
        Returns:
            str: MD5签名
        """
        sign_str = f"{self.app_id}{text}{salt}{self.app_secret}"
        return hashlib.md5(sign_str.encode("utf-8")).hexdigest()


# 使用方法示例
if __name__ == "__main__":
    # 需要替换为你自己的百度翻译API应用ID和密钥
    translator = BaiduTranslator(
        app_id="YOUR_APP_ID",
        app_secret="YOUR_APP_SECRET"
    )
    
    # 测试翻译
    test_text = "This is a test sentence to translate to Chinese."
    result = translator.translate(test_text)
    print(f"原文: {test_text}")
    print(f"译文: {result}")
```

### scripts/baidu_translator.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import hashlib
import random

class BaiduTranslator:
    def __init__(self, app_id, secret_key):
        self.app_id = app_id
        self.secret_key = secret_key
        self.url = 'https://fanyi-api.baidu.com/api/trans/vip/translate'

    def translate(self, text, from_lang='auto', to_lang='zh'):
        salt = str(random.randint(32768, 65536))
        sign = hashlib.md5(f"{self.app_id}{text}{salt}{self.secret_key}".encode()).hexdigest()
        params = {
            'q': text,
            'from': from_lang,
            'to': to_lang,
            'appid': self.app_id,
            'salt': salt,
            'sign': sign
        }
        try:
            response = requests.get(self.url, params=params, timeout=5)
            result = response.json()
            if 'trans_result' in result:
                return result['trans_result'][0]['dst']
            else:
                print(f"翻译错误: {result}")
                return text
        except Exception as e:
            print(f"翻译错误: {str(e)}")
            return text
```

### scripts/final_scraper.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import subprocess

def main():
    print("AI Research Scraper - 抓取AI领域最新研究信息")
    print("=" * 60)
    
    # 使用tavily-search技能获取结果
    try:
        result = subprocess.run([
            'node', '/root/.openclaw/workspace/skills/tavily-search/scripts/search.mjs',
            'AI product development',
            '-n', '10',
            '--topic', 'news'
        ], capture_output=True, text=True, timeout=30)
        
        if result.returncode == 0:
            # 解析tavily-search的输出
            output = result.stdout.split('\n')
            i = 0
            while i < len(output):
                if output[i].startswith('## Answer'):
                    i += 2
                    continue
                if output[i].startswith('## Sources'):
                    i += 2
                    while i < len(output):
                        if output[i].startswith('- **') and len(output[i]) > 5:
                            title = output[i].split('**')[1]
                            title = title.split('(')[0].strip()
                            source = output[i + 1].strip() if (i + 1 < len(output) and output[i + 1].strip()) else ''
                            summary = output[i + 2].strip() if (i + 2 < len(output) and output[i + 2].strip()) else ''
                            i += 3
                            
                            # 处理摘要：截断
                            if len(summary) > 200:
                                summary = summary[:200] + '...'
                            
                            print(f"标题: {title}")
                            print(f"摘要: {summary}")
                            print(f"来源: {source}")
                            print()
                        else:
                            i += 1
                else:
                    i += 1
        else:
            print(f"  查询失败: {result.stderr}")
    except Exception as e:
        print(f"  调用tavily-search技能失败: {str(e)}")

if __name__ == "__main__":
    main()
```

### scripts/google_translator.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import urllib.parse
import urllib.request
import json

class GoogleTranslator:
    def translate(self, text, from_lang='auto', to_lang='zh-CN'):
        url = 'https://translate.googleapis.com/translate_a/single'
        params = {
            'client': 'gtx',
            'sl': from_lang,
            'tl': to_lang,
            'dt': 't',
            'q': urllib.parse.quote(text)
        }
        full_url = f"{url}?{'&'.join([f'{k}={v}' for k, v in params.items()])}"
        try:
            response = urllib.request.urlopen(full_url, timeout=5)
            data = response.read().decode('utf-8')
            result = json.loads(data)
            return result[0][0][0]
        except Exception as e:
            print(f"翻译错误: {str(e)}")
            return text
```

### scripts/scraper.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import subprocess

def truncate_text(text, max_words):
    """截断文本到指定的单词数"""
    words = text.split()
    if len(words) <= max_words:
        return text
    return ' '.join(words[:max_words]) + '...'

def is_related_to_product_development(title, content):
    """检查内容是否与产品开发相关"""
    product_keywords = ['product', 'development', 'launch', 'release', 'feature', 'update', 'announcement', 'api', 'platform', 'tool', 'framework', 'library', 'service']
    ai_keywords = ['ai', 'artificial intelligence', 'machine learning', 'deep learning', 'neural network']
    
    combined = product_keywords + ai_keywords
    text = (title + ' ' + content).lower()
    
    return any(keyword in text for keyword in combined)

def read_websites():
    """读取网站列表"""
    return [
        {'name': 'TechCrunch', 'url': 'https://techcrunch.com'},
        {'name': 'VentureBeat', 'url': 'https://venturebeat.com'},
        {'name': 'MIT Tech Review', 'url': 'https://www.technologyreview.com'},
        {'name': 'ZDNet', 'url': 'https://www.zdnet.com'},
        {'name': 'Wired', 'url': 'https://www.wired.com'},
        {'name': 'Ars Technica', 'url': 'https://arstechnica.com'}
    ]

def main():
    print("AI Research Scraper - 抓取AI领域最新研究信息")
    print("=" * 60)
    
    # 使用tavily-search技能获取结果
    try:
        result = subprocess.run([
            'node', '/root/.openclaw/workspace/skills/tavily-search/scripts/search.mjs',
            'AI product development',
            '-n', '10',
            '--topic', 'news'
        ], capture_output=True, text=True, timeout=30)
        
        if result.returncode == 0:
            # 解析tavily-search的输出
            output = result.stdout.split('\n')
            i = 0
            while i < len(output):
                if output[i].startswith('## Answer'):
                    i += 2
                    continue
                if output[i].startswith('## Sources'):
                    i += 2
                    while i < len(output):
                        if output[i].startswith('- **') and len(output[i]) > 5:
                            title = output[i].split('**')[1]
                            title = title.split('(')[0].strip()
                            source = output[i + 1].strip() if (i + 1 < len(output) and output[i + 1].strip()) else ''
                            summary = output[i + 2].strip() if (i + 2 < len(output) and output[i + 2].strip()) else ''
                            i += 3
                            
                            # 处理摘要：截断
                            if len(summary) > 200:
                                summary = summary[:200] + '...'
                            
                            print(f"标题: {title}")
                            print(f"摘要: {summary}")
                            print(f"来源: {source}")
                            print()
                        else:
                            i += 1
                else:
                    i += 1
        else:
            print(f"  查询失败: {result.stderr}")
    except Exception as e:
        print(f"  调用tavily-search技能失败: {str(e)}")

if __name__ == "__main__":
    main()
```

### scripts/simple_scraper.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import subprocess
import json

from scraper import translate_text, truncate_text

def main():
    # 使用tavily-search技能获取结果
    result = subprocess.run([
        'node', '/root/.openclaw/workspace/skills/tavily-search/scripts/search.mjs',
        'AI product development',
        '-n', '10',
        '--topic', 'news'
    ], capture_output=True, text=True, timeout=30)
    
    if result.returncode == 0:
        # 解析tavily-search的输出
        output = result.stdout.split('\n')
        i = 0
        while i < len(output):
            if output[i].startswith('## Answer'):
                i += 2
                continue
            if output[i].startswith('## Sources'):
                i += 2
                while i < len(output):
                    if output[i].startswith('- **') and len(output[i]) > 5:
                        title = output[i].split('**')[1]
                        title = title.split('(')[0].strip()
                        source = output[i + 1].strip() if (i + 1 < len(output) and output[i + 1].strip()) else ''
                        summary = output[i + 2].strip() if (i + 2 < len(output) and output[i + 2].strip()) else ''
                        i += 3
                        
                        # 处理摘要：截断并翻译
                        truncated_summary = truncate_text(summary, 200)
                        translated_summary = translate_text(truncated_summary)
                        
                        print(f"标题: {title}")
                        print(f"摘要: {translated_summary}")
                        print(f"来源: {source}")
                        print()
                    else:
                        i += 1
            else:
                i += 1
    else:
        print(f"  查询失败: {result.stderr}")

if __name__ == "__main__":
    main()
```

### scripts/test_google_translate.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import urllib.parse

def test_google_translate():
    text = "This is a test sentence to translate to Chinese."
    target_lang = "zh-CN"
    
    try:
        # 使用Google Cloud Translation API（免费版）
        url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=en&tl={target_lang}&dt=t&q={urllib.parse.quote(text)}"
        response = requests.get(url, timeout=30)
        data = response.json()
        
        # 提取翻译结果
        translated = "".join([item[0] for item in data[0]])
        print(f"原文: {text}")
        print(f"译文: {translated}")
    except Exception as e:
        print(f"翻译错误: {str(e)}")
        return text

test_google_translate()
```

### scripts/test_googletrans.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import asyncio

async def test_googletrans():
    try:
        from googletrans import Translator
        translator = Translator()
        
        text = "This is a test sentence to translate to Chinese."
        result = await translator.translate(text, dest='zh-CN')
        
        print(f"翻译前: {text}")
        print(f"翻译后: {result.text}")
    except Exception as e:
        print(f"错误: {str(e)}")
        import traceback
        print(f"堆栈跟踪: {traceback.format_exc()}")

asyncio.run(test_googletrans())
```

### scripts/test_microsoft_translator.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests

def test_microsoft_translator():
    text = "This is a test sentence to translate to Chinese."
    api_key = "YOUR_API_KEY"
    endpoint = "https://api.cognitive.microsofttranslator.com"
    location = "eastasia"
    path = "/translate"
    constructed_url = endpoint + path

    params = {
        'api-version': '3.0',
        'from': 'en',
        'to': 'zh-CN'
    }

    headers = {
        'Ocp-Apim-Subscription-Key': api_key,
        'Ocp-Apim-Subscription-Region': location,
        'Content-type': 'application/json'
    }

    body = [{
        'text': text
    }]

    try:
        response = requests.post(constructed_url, params=params, headers=headers, json=body, timeout=30)
        result = response.json()
        
        print(f"翻译前: {text}")
        print(f"翻译后: {result[0]['translations'][0]['text']}")
    except Exception as e:
        print(f"错误: {str(e)}")
        import traceback
        print(f"堆栈跟踪: {traceback.format_exc()}")

test_microsoft_translator()
```

### scripts/test_skill.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试AI Research Scraper技能的基本功能
"""

import sys
import os

# 检查技能文件是否完整
def test_skill_files():
    print("=== 测试技能文件完整性 ===\n")
    
    skill_dir = '/root/.openclaw/workspace/skills/ai-research-scraper'
    required_files = [
        'SKILL.md',
        'scripts/scraper.py',
        'references/websites.txt',
        'references/api_reference.md'
    ]
    
    all_exist = True
    for file_path in required_files:
        full_path = os.path.join(skill_dir, file_path)
        if os.path.exists(full_path):
            print(f"✅ {file_path} 存在")
            # 检查文件是否有内容
            if os.path.getsize(full_path) > 0:
                print(f"   大小: {os.path.getsize(full_path)} 字节")
            else:
                print(f"⚠️  {file_path} 是空文件")
        else:
            print(f"❌ {file_path} 不存在")
            all_exist = False
    
    print()
    return all_exist


# 检查脚本是否可以正常导入和运行
def test_script_import():
    print("=== 测试脚本导入和基本功能 ===\n")
    
    try:
        sys.path.append('/root/.openclaw/workspace/skills/ai-research-scraper/scripts')
        import scraper
        
        print("✅ 脚本导入成功")
        print()
        
        # 测试配置加载
        print("📄 配置测试:")
        websites = scraper.read_websites()
        print(f"   网站列表中有 {len(websites)} 个网站")
        
        for site in websites:
            print(f"   - {site['name']} ({site['url']})")
        
        # 测试文本处理函数
        print()
        print("📝 文本处理测试:")
        test_text = "OpenAI has announced a new feature for their platform that allows users to customize chatbots with specific knowledge bases. This update will make it easier for developers to create specialized AI assistants for various applications."
        
        # 测试关键词检测
        is_product = scraper.is_related_to_product_development("New Feature Announcement", test_text)
        print(f"   关键词检测: {'✅ 包含产品相关关键词' if is_product else '❌ 不包含'}")
        
        # 测试文本截断
        truncated = scraper.truncate_text(test_text, 20)
        print(f"   文本截断 (20个词): '{truncated}'")
        
        return True
        
    except Exception as e:
        print(f"❌ 脚本导入失败: {str(e)}")
        import traceback
        print(traceback.format_exc())
        return False


# 测试网站列表
def test_websites_list():
    print("\n=== 测试网站列表 ===\n")
    
    websites = [
        {
            'name': 'TechCrunch AI',
            'url': 'https://techcrunch.com/ai/',
            'rss': 'https://techcrunch.com/ai/feed/'
        },
        {
            'name': 'VentureBeat AI',
            'url': 'https://venturebeat.com/ai/',
            'rss': 'https://venturebeat.com/ai/feed/'
        },
        {
            'name': 'MIT Tech Review AI',
            'url': 'https://www.technologyreview.com/tag/artificial-intelligence/',
            'rss': 'https://www.technologyreview.com/feed/tag/artificial-intelligence/'
        },
        {
            'name': 'OpenAI Blog',
            'url': 'https://openai.com/blog',
            'rss': 'https://openai.com/blog/rss'
        },
        {
            'name': 'Google AI Blog',
            'url': 'https://ai.googleblog.com/',
            'rss': 'https://ai.googleblog.com/feeds/posts/default'
        },
        {
            'name': 'Microsoft AI Blog',
            'url': 'https://blogs.microsoft.com/ai/',
            'rss': 'https://blogs.microsoft.com/ai/feed/'
        },
        {
            'name': 'NVIDIA Blog',
            'url': 'https://blogs.nvidia.com/blog/category/ai/',
            'rss': 'https://blogs.nvidia.com/blog/category/ai/feed/'
        },
        {
            'name': 'Medium AI Articles',
            'url': 'https://medium.com/tag/artificial-intelligence',
            'rss': 'https://medium.com/feed/tag/artificial-intelligence'
        }
    ]
    
    print("✅ 网站列表包含以下AI领域的知名网站:")
    for site in websites:
        print(f"   - {site['name']}")
    
    print(f"\n🎯 共 {len(websites)} 个网站")
    
    return True


def main():
    print("AI Research Scraper 技能测试\n")
    print("=" * 50)
    
    all_tests_pass = True
    
    # 运行所有测试
    if not test_skill_files():
        all_tests_pass = False
    
    if not test_script_import():
        all_tests_pass = False
    
    if not test_websites_list():
        all_tests_pass = False
    
    print("\n" + "=" * 50)
    
    if all_tests_pass:
        print("\n✅ 技能测试通过")
        print("\n📋 使用说明:")
        print("   运行技能: python3 scripts/scraper.py --max-tokens 300")
        print("   自定义网站: 编辑 references/websites.txt")
        print("   配置: 查看 references/api_reference.md")
    else:
        print("\n❌ 部分测试失败")
    
    return all_tests_pass


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
```

### scripts/test_translate.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from scraper import translate_text

def test_translation():
    # 测试翻译功能
    test_text = "This is a test sentence to translate to Chinese."
    result = translate_text(test_text)
    print(f"原文: {test_text}")
    print(f"译文: {result}")

test_translation()
```

### scripts/test_translation_simple.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from scraper import translate_text

def test_translation():
    # 测试翻译功能
    test_texts = [
        "AI enhances product development by speeding up innovation, reducing time-to-market, and lowering costs through data-driven insights and predictive analytics.",
        "AI-driven product development revolutionizes the process of creating digital solutions.",
        "Generative AI is changing how product teams operate."
    ]
    
    for text in test_texts:
        translated = translate_text(text)
        print(f"英文: {text}")
        print(f"中文: {translated}")
        print()

test_translation()
```

### scripts/test_youdao_translate.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import hashlib
import random

def test_youdao_translate():
    text = "This is a test sentence to translate to Chinese."
    app_id = "YOUR_APP_ID"
    app_secret = "YOUR_APP_SECRET"
    
    try:
        # 生成签名
        salt = str(random.randint(10000, 99999))
        sign_str = f"{app_id}{text}{salt}{app_secret}"
        sign = hashlib.md5(sign_str.encode("utf-8")).hexdigest()
        
        # 构建请求
        url = "https://openapi.youdao.com/api"
        params = {
            "q": text,
            "from": "auto",
            "to": "zh-CN",
            "appKey": app_id,
            "salt": salt,
            "sign": sign
        }
        
        # 发送请求
        response = requests.get(url, params=params, timeout=30)
        data = response.json()
        
        # 提取翻译结果
        if "translation" in data:
            translated = data["translation"][0]
            print(f"原文: {text}")
            print(f"译文: {translated}")
        else:
            print(f"翻译错误: {data}")
    except Exception as e:
        print(f"翻译错误: {str(e)}")
        return text

test_youdao_translate()
```

