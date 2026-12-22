---
name: unifuncs-deep-search
description: 使用 UniFuncs API 进行深度搜索，高速全面地搜索信息。当用户需要深度搜索、深搜、全面信息收集时使用。
argument-hint: [搜索问题]
allowed-tools: Bash(curl:*)
---

# UniFuncs 深度搜索 Skill

高速、准确、全面的深度搜索能力。

## 首次使用配置

1. 前往 https://unifuncs.com/account 获取 API Key
2. 设置环境变量：`export UNIFUNCS_API_KEY="sk-your-api-key"`

## 使用方法

执行深度搜索：
```bash
curl -X POST "https://api.unifuncs.com/deepsearch/v1/chat/completions" \
  -H "Authorization: Bearer $UNIFUNCS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "s2", "messages": [{"role": "user", "content": "$ARGUMENTS"}]}'
```

## 参数说明

| 参数 | 说明 | 默认值 |
|------|------|--------|
| messages | 搜索问题 | 必填 |
| model | `s2` 或 `s1` | s2 |

## 更多信息

- 详细 API 文档见 [api.md](references/api.md)

## [Additional Markdown]

### references/api.md

# Deep Search API 参考文档

## 端点

| 方法 | URL |
|------|-----|
| POST | `https://api.unifuncs.com/deepsearch/v1/chat/completions` |
| POST | `https://api.unifuncs.com/deepsearch/v1/create_task` |
| GET | `https://api.unifuncs.com/deepsearch/v1/query_task?task_id={TASK_ID}` |

## 模型版本

| 模型 | 说明 |
|------|------|
| s2 | 最新版本，推荐使用 |
| s1 | 旧版本 |

## 请求参数

| 参数名 | 类型 | 必需 | 描述 |
|--------|------|------|------|
| model | string | 是 | 模型版本：`s2`、`s1` |
| messages | array | 是 | 消息数组，OpenAI格式 |
| stream | boolean | 否 | 是否流式响应，默认 `true` |
| max_depth | number | 否 | 研究最大深度，建议 `25` |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vinlic",
  "slug": "unifuncs-deep-search",
  "displayName": "UniFuncs Deep Search",
  "latest": {
    "version": "0.0.1",
    "publishedAt": 1770779508142,
    "commit": "https://github.com/openclaw/skills/commit/e60c3adfe37e0534c6c2f18c5f157998e028023e"
  },
  "history": []
}
```

### scripts/deep-search.sh

```shell
#!/bin/bash
# UniFuncs Deep Search API 调用脚本
# 用法: ./deep-search.sh "搜索问题" [model]

QUERY="$1"
MODEL="${2:-s2}"

if [ -z "$UNIFUNCS_API_KEY" ]; then
    echo "错误: 请设置 UNIFUNCS_API_KEY 环境变量"
    exit 1
fi

if [ -z "$QUERY" ]; then
    echo "用法: ./deep-search.sh \"搜索问题\" [model:s2|s1]"
    exit 1
fi

curl -s -X POST "https://api.unifuncs.com/deepsearch/v1/chat/completions" \
    -H "Authorization: Bearer $UNIFUNCS_API_KEY" \
    -H "Content-Type: application/json" \
    -d "{\"model\": \"$MODEL\", \"messages\": [{\"role\": \"user\", \"content\": \"$QUERY\"}], \"stream\": false}"
```

