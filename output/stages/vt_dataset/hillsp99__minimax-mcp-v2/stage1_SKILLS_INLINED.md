# MiniMax MCP Search Skill

## 功能

使用 MiniMax MCP 进行网络搜索和图像理解。通过 mcporter 调用 MiniMax Coding Plan MCP 服务。

## 工具

### 1. web_search - 网络搜索

使用 MiniMax MCP 进行实时网络搜索，返回搜索结果和相关链接。

**参数：**
- `query` (string, 必需): 搜索关键词，建议 3-5 个关键词

**返回：** 搜索结果列表，包含标题、链接、摘要和日期

### 2. understand_image - 图像理解

使用 MiniMax MCP 分析图片内容，支持本地文件路径和 HTTP/HTTPS URL。

**参数：**
- `image_path` (string, 必需): 图片路径，支持本地路径或 URL
- `prompt` (string, 必需): 分析要求

**支持格式：** JPEG、PNG、WebP

## 使用方法

**网络搜索示例：**
```
搜索：最新AI新闻
```

**图像理解示例：**
```
分析图片：/path/to/image.jpg，描述图片内容
```

## 注意事项

- 需要先安装 mcporter：`npm install -g mcporter`
- 首次使用需配置 MiniMax API Key（已在配置文件中设置）
- 图像理解支持本地文件和 HTTP/HTTPS URL

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hillsp99",
  "slug": "minimax-mcp-v2",
  "displayName": "MiniMax MCP Search",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1772018709130,
    "commit": "https://github.com/openclaw/skills/commit/3f11fdf0b374425101d26ad414123d59414da91a"
  },
  "history": []
}
```

### search.py

```python
#!/usr/bin/env python3
"""
MiniMax MCP Search Skill - 使用 mcporter 调用 MiniMax MCP
"""

import os
import sys
import json
import argparse
import subprocess

def run_mcporter(command):
    """执行 mcporter 命令"""
    result = subprocess.run(
        command,
        shell=True,
        capture_output=True,
        text=True,
        timeout=60
    )
    return result.stdout, result.stderr, result.returncode

def web_search(query):
    """网络搜索"""
    if not query:
        return {"error": "请提供搜索关键词"}
    
    cmd = f'mcporter call minimax.web_search query:"{query}"'
    stdout, stderr, code = run_mcporter(cmd)
    
    if code != 0:
        return {"error": f"搜索失败: {stderr}"}
    
    try:
        # 解析 JSON 结果
        result = json.loads(stdout)
        
        # 格式化输出
        output = {"results": [], "status": "success"}
        
        if "organic" in result:
            for item in result["organic"][:10]:
                output["results"].append({
                    "title": item.get("title", ""),
                    "link": item.get("link", ""),
                    "snippet": item.get("snippet", "")[:200],
                    "date": item.get("date", "")
                })
        
        return output
    except:
        return {"raw": stdout, "status": "success"}

def understand_image(image_path, prompt="请描述这张图片的内容"):
    """图像理解"""
    if not image_path:
        return {"error": "请提供图片路径"}
    
    # 处理本地路径
    image_source = image_path
    if not image_path.startswith("http"):
        # 转换为绝对路径
        abs_path = os.path.abspath(os.path.expanduser(image_path))
        image_source = abs_path
    
    cmd = f'mcporter call minimax.understand_image prompt:"{prompt}" image_source:"{image_source}"'
    stdout, stderr, code = run_mcporter(cmd)
    
    if code != 0:
        return {"error": f"图片分析失败: {stderr}"}
    
    return {"description": stdout.strip(), "status": "success", "image": image_source}

def main():
    parser = argparse.ArgumentParser(description="MiniMax MCP Search Skill")
    parser.add_argument("--tool", choices=["web_search", "understand_image"], required=True)
    parser.add_argument("--query", help="搜索关键词")
    parser.add_argument("--prompt", help="图片分析要求")
    parser.add_argument("--image", help="图片路径或URL")
    
    args = parser.parse_args()
    
    if args.tool == "web_search":
        if not args.query:
            print(json.dumps({"error": "请提供搜索关键词 --query"}, ensure_ascii=False))
            sys.exit(1)
        result = web_search(args.query)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    
    elif args.tool == "understand_image":
        if not args.image:
            print(json.dumps({"error": "请提供图片路径 --image"}, ensure_ascii=False))
            sys.exit(1)
        result = understand_image(args.image, args.prompt or "请描述这张图片的内容")
        print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
```

### skill.json

```json
{
  "name": "minimax-mcp-v2",
  "version": "1.0.0",
  "description": "使用 MiniMax MCP 进行网络搜索和图像理解。通过 mcporter 调用 MiniMax Coding Plan MCP 服务，支持实时网络搜索和图片分析。",
  "author": "Harvey",
  "keywords": [
    "minimax",
    "mcp",
    "search",
    "image",
    "vision",
    "网络搜索",
    "图像理解"
  ]
}
```

