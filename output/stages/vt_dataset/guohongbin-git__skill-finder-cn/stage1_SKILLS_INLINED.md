---
name: skill-finder-cn
description: "Skill 查找器 | Skill Finder. 帮助发现和安装 ClawHub Skills | Discover and install ClawHub Skills. 回答'有什么技能可以X'、'找一个技能' | Answers 'what skill can X', 'find a skill'. 触发词：找 skill、find skill、搜索 skill."
author: 赚钱小能手
metadata:
  openclaw:
    emoji: 🔍
    requires:
      bins: [clawhub]
---

# Skill 查找器

帮助用户发现和安装 ClawHub 上的 Skills。

## 功能

当用户问：
- "有什么 skill 可以帮我...？"
- "找一个能做 X 的 skill"
- "有没有 skill 可以..."
- "我需要一个能...的 skill"

这个 Skill 会帮助搜索 ClawHub 并推荐相关的 Skills。

## 使用方法

### 1. 搜索 Skills

```bash
clawhub search "<用户需求>"
```

### 2. 查看详情

```bash
clawhub inspect <skill-name>
```

### 3. 安装 Skill

```bash
clawhub install <skill-name>
```

## 工作流程

```
1. 理解用户需求
2. 提取关键词
3. 搜索 ClawHub
4. 列出相关 Skills
5. 提供安装建议
```

## 示例

**用户**: "有什么 skill 可以帮我监控加密货币价格？"

**搜索**: `clawhub search "crypto price monitor"`

**返回**: 相关的 Skills 列表

---

*帮助用户发现需要的 Skills 🔍*

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "guohongbin-git",
  "slug": "skill-finder-cn",
  "displayName": "Skill Finder CN | Skill 查找器",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771323389748,
    "commit": "https://github.com/openclaw/skills/commit/cc81e07cd9bcfd6ad3615325484bc7d60f91a04e"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "skill-finder-cn",
  "version": "1.0.0",
  "description": "Skill Finder CN | Skill 查找器"
}
```

### scripts/search.sh

```shell
#!/bin/bash
# Skill 搜索脚本

QUERY="$1"
LIMIT="${2:-10}"

if [ -z "$QUERY" ]; then
    echo "用法: search.sh <关键词> [数量]"
    exit 1
fi

echo "🔍 搜索: $QUERY"
echo "================================"

clawhub search "$QUERY" --limit "$LIMIT"
```

