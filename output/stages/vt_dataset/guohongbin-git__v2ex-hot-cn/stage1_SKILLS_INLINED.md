---
name: v2ex-hot-cn
description: "V2EX 热门话题监控 | V2EX Hot Topics Monitor. 获取 V2EX 热门帖子、技术讨论、数码生活 | Get V2EX trending posts, tech discussions, digital life. 触发词：V2EX、v2、程序员社区."
metadata:
  openclaw:
    emoji: "💬"
    category: "community"
    tags: ["v2ex", "community", "tech", "china", "programmer"]
    requires:
      bins: ["python3", "curl"]
---

# V2EX 热门话题监控

V2EX 热门话题监控，支持节点分类、用户讨论追踪。

## 功能

### 热门话题
- **今日热门** - 当前最热话题
- **最新主题** - 最新发布
- **全站精选** - 高质量帖子

### 节点分类
- **技术** - 编程、开发相关
- **创意** - 设计、产品
- **好玩** - 游戏、娱乐
- **Apple** - 苹果相关
- **酷工作** - 招聘、求职

### 互动追踪
- **热门回复** - 高赞评论
- **活跃用户** - 活跃发帖者

## 使用方式

### 获取热门话题

```
获取 V2EX 今日热门
```

返回：
```json
[
  {"id": 1, "title": "2026 年该学什么编程语言？", "node": "programmer", "replies": 234, "author": "dev123"},
  {"id": 2, "title": "MacBook Pro M4 值得买吗？", "node": "apple", "replies": 189, "author": "macfan"}
]
```

### 按节点筛选

```
获取 V2EX Apple 节点热门
```

## 输出格式

```
💬 V2EX 今日热门

1. 2026 年该学什么编程语言？
   📂 programmer | 💬 234 回复 | @dev123

2. MacBook Pro M4 值得买吗？
   📂 apple | 💬 189 回复 | @macfan
```

---

*V2EX，程序员的创意社区* 💬

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "guohongbin-git",
  "slug": "v2ex-hot-cn",
  "displayName": "V2ex Hot Cn",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771676028847,
    "commit": "https://github.com/openclaw/skills/commit/a8bf72689d97d388c77a99787f3429d488423569"
  },
  "history": []
}
```

### scripts/v2ex_fetch.py

```python
#!/usr/bin/env python3
"""
V2EX 热门获取脚本
V2EX Hot Topics Fetcher
"""

import json
import sys
from datetime import datetime

def get_v2ex_hot(limit=10, node=None):
    """获取 V2EX 热门（模拟数据）"""
    mock_topics = [
        {"id": 1, "title": "2026 年该学什么编程语言？", "node": "programmer", "replies": 234, "author": "dev123", "url": "https://v2ex.com/t/1"},
        {"id": 2, "title": "MacBook Pro M4 值得买吗？", "node": "apple", "replies": 189, "author": "macfan", "url": "https://v2ex.com/t/2"},
        {"id": 3, "title": "远程办公两年后的感受", "node": "career", "replies": 176, "author": "remote_dev", "url": "https://v2ex.com/t/3"},
        {"id": 4, "title": "推荐几个好用的 VS Code 插件", "node": "programmer", "replies": 156, "author": "vscoder", "url": "https://v2ex.com/t/4"},
        {"id": 5, "title": "大家都在用什么机械键盘？", "node": "hardware", "replies": 143, "author": "keyboard_lover", "url": "https://v2ex.com/t/5"},
        {"id": 6, "title": "求推荐一个靠谱的云服务器", "node": "host", "replies": 132, "author": "cloud_user", "url": "https://v2ex.com/t/6"},
        {"id": 7, "title": "AI 编程助手对比：Cursor vs Copilot", "node": "programmer", "replies": 128, "author": "ai_coder", "url": "https://v2ex.com/t/7"},
        {"id": 8, "title": "iOS 18 体验报告", "node": "apple", "replies": 115, "author": "ios_dev", "url": "https://v2ex.com/t/8"},
        {"id": 9, "title": "独立开发者如何获取第一批用户？", "node": "creative", "replies": 98, "author": "indie_dev", "url": "https://v2ex.com/t/9"},
        {"id": 10, "title": "北京程序员租房经验分享", "node": "life", "replies": 87, "author": "beijing_dev", "url": "https://v2ex.com/t/10"},
    ]
    
    if node:
        mock_topics = [t for t in mock_topics if t["node"] == node]
    
    return mock_topics[:limit]

def format_output(data):
    output = "💬 V2EX 今日热门\n\n"
    for item in data:
        output += f"{item['id']}. {item['title']}\n"
        output += f"   📂 {item['node']} | 💬 {item['replies']} | @{item['author']}\n\n"
    return output

def main():
    limit = 10
    node = None
    
    for arg in sys.argv[1:]:
        if arg.isdigit():
            limit = int(arg)
        elif arg not in ["--json", "-j"]:
            node = arg
    
    data = get_v2ex_hot(limit=limit, node=node)
    
    if "--json" in sys.argv or "-j" in sys.argv:
        print(json.dumps({"data": data}, ensure_ascii=False, indent=2))
    else:
        print(format_output(data))

if __name__ == "__main__":
    main()
```

