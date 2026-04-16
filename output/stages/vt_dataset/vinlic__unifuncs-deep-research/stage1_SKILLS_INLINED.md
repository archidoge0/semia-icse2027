---
name: unifuncs-deep-research
description: 使用 UniFuncs API 进行深度研究，生成万字报告，支持多种输出格式。当用户需要深度研究、研究报告、深研时使用。
argument-hint: [研究主题] [--model u2|u1|u1-pro] [--output-type report|summary|wechat-article]
allowed-tools: Bash(curl:*)
---

# UniFuncs 深度研究 Skill

深度分析，产出万字报告，支持多种输出格式。

## 首次使用配置

1. 前往 https://unifuncs.com/account 获取 API Key
2. 设置环境变量：`export UNIFUNCS_API_KEY="sk-your-api-key"`

## 使用方法

执行深度研究：
```bash
curl -X POST "https://api.unifuncs.com/deepresearch/v1/chat/completions" \
  -H "Authorization: Bearer $UNIFUNCS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "u2", "messages": [{"role": "user", "content": "$ARGUMENTS"}]}'
```

## 参数说明

| 参数 | 说明 | 默认值 |
|------|------|--------|
| messages | 研究主题 | 必填 |
| model | `u2`/`u1`/`u1-pro` | u2 |
| output_type | 输出格式 | report |

## 输出格式

- `report` - 万字报告
- `summary` - 精炼摘要
- `wechat-article` - 微信公众号
- `xiaohongshu-article` - 小红书
- `zhihu-article` - 知乎文章

## 更多信息

- 详细 API 文档见 [api.md](references/api.md)

## [Additional Markdown]

### references/api.md

# Deep Research API 参考文档

## 端点

| 方法 | URL |
|------|-----|
| POST | `https://api.unifuncs.com/deepresearch/v1/chat/completions` |
| POST | `https://api.unifuncs.com/deepresearch/v1/create_task` |
| GET | `https://api.unifuncs.com/deepresearch/v1/query_task?task_id={TASK_ID}` |

## 模型版本

| 模型 | 说明 |
|------|------|
| u2 | 最新版本，推荐使用 |
| u1 | 通识模式 |
| u1-pro | 专业模式 |

## 输出类型 (output_type)

| 值 | 说明 |
|------|------|
| report | 万字报告（默认） |
| summary | 精炼摘要 |
| wechat-article | 微信公众号文章 |
| xiaohongshu-article | 小红书文章 |
| zhihu-article | 知乎文章 |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vinlic",
  "slug": "unifuncs-deep-research",
  "displayName": "Unifuncs Deep Research",
  "latest": {
    "version": "0.0.1",
    "publishedAt": 1770779553288,
    "commit": "https://github.com/openclaw/skills/commit/fe4b8cb0a517a35de10558b1f65a214b14b97ee6"
  },
  "history": []
}
```

### scripts/deep-research.sh

```shell
#!/bin/bash
# UniFuncs Deep Research API 调用脚本
# 用法: ./deep-research.sh "研究主题" [model] [output_type]

QUERY="$1"
MODEL="${2:-u2}"
OUTPUT_TYPE="${3:-report}"

if [ -z "$UNIFUNCS_API_KEY" ]; then
    echo "错误: 请设置 UNIFUNCS_API_KEY 环境变量"
    exit 1
fi

if [ -z "$QUERY" ]; then
    echo "用法: ./deep-research.sh \"研究主题\" [model:u2|u1|u1-pro] [output_type:report|summary|wechat-article]"
    exit 1
fi

curl -s -X POST "https://api.unifuncs.com/deepresearch/v1/chat/completions" \
    -H "Authorization: Bearer $UNIFUNCS_API_KEY" \
    -H "Content-Type: application/json" \
    -d "{\"model\": \"$MODEL\", \"messages\": [{\"role\": \"user\", \"content\": \"$QUERY\"}], \"output_type\": \"$OUTPUT_TYPE\", \"stream\": false}"
```

