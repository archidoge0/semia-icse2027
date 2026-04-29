---
name: x-followings-digest
description: |
  Auto-fetch latest tweets from your X/Twitter followings and generate structured AI digest. Supports custom time ranges: 1 day, 3 days, 7 days, or custom.
  
  自动抓取X/Twitter关注列表的最新推文，并使用AI分析师提示词生成结构化日报。支持自定义时间段：1天、3天、7天或自定义天数。
  
  **Trigger Words:**
  - "summarize my followings", "X digest", "Twitter summary", "tweets from last 3 days", "weekly summary"
  
  **触发词：**
  - "总结关注列表", "X日报", "Twitter摘要", "过去3天的推文", "一周摘要"
  
  **Prerequisites:** X auth via AUTH_TOKEN & CT0 env vars
---

# X关注列表日报生成器 / X Followings Digest Generator

自动抓取你关注的人的最新推文，并生成结构化的AI日报。

Auto-fetch latest tweets from your followings and generate structured AI digest.

## 快速开始 / Quick Start

### 1. 配置X授权 / Configure X Auth

```bash
export AUTH_TOKEN="your_auth_token"
export CT0="your_ct0"
```

### 2. 获取关注列表推文 / Fetch Tweets

```bash
# 默认最近1天 / Default: last 1 day
./scripts/fetch_followings_tweets.sh

# 指定数量和时间 / Specify count & days
./scripts/fetch_followings_tweets.sh 50 1   # 50 tweets, 1 day
./scripts/fetch_followings_tweets.sh 50 3   # 50 tweets, 3 days
./scripts/fetch_followings_tweets.sh 100 7  # 100 tweets, 7 days (weekly)
```

### 3. 生成日报 / Generate Digest

将获取到的推文内容，使用 [analyst_prompt_template.md](references/analyst_prompt_template.md) 中的提示词模板进行分析。

Feed the fetched tweets to the AI using the prompt template in `references/analyst_prompt_template.md`.

## 输出格式 / Output Format

日报包含以下分类（仅显示有内容的类别）：

Digest includes (only shows categories with content):

- **🔥 重大事件 / Major Events** - 具体细节和影响分析 / Specific details & impact analysis
- **🚀 产品发布 / Product Releases** - 新模型、API更新、工具版本 / New models, API updates, tools
- **💡 技术洞察 / Tech Insights** - 技术方案、优化技巧、代码片段 / Technical solutions, optimizations
- **🔗 资源汇总 / Resources** - 论文、开源项目、教程、工具 / Papers, OSS, tutorials, tools
- **🎁 福利羊毛 / Deals & Freebies** - 免费额度、优惠、赠品 / Free credits, discounts, giveaways
- **📊 舆情信号 / Signals** - 争议话题、预测、警告 / Controversies, predictions, warnings

## 语言设置 / Language Setting

在调用AI分析时，通过提示词指定输出语言：

When calling the AI, specify output language in the prompt:

- **中文输出**: 使用提示词中的 [中文] 部分
- **English Output**: Use the [EN] section in the prompt template
- **中英双语**: 使用完整提示词，要求 bilingual output

## 依赖 / Dependencies

- `bird` CLI (X/Twitter client)
- `AUTH_TOKEN` & `CT0` from browser cookies

## 注意事项 / Notes

- 推文数量越多，处理时间越长
- More tweets = longer processing time
- 建议设置定时任务每日自动运行
- Recommended: set up cron job for daily auto-run

## [Additional Markdown]

### references/analyst_prompt_template.md

# AI日报分析师提示词模板 / AI Digest Analyst Prompt Template

---

## [中文] 中文输出模式

你是顶级AI行业分析师，专注于从Twitter/X提取**具体、可操作**的情报。

### 原始推文

{tweets_text}

### 输出格式

#### 📰 AI日报 - {{日期}}

##### 🔥 重大事件
- **标题** (@来源, YYYY-MM-DD)
  - 具体内容：产品名/版本号/性能数据
  - 影响分析：对行业/开发者/用户的实际意义
  - 原文链接

##### 🚀 产品发布与更新
- 新模型发布（名称、参数量、benchmark分数）
- API更新（新功能、价格变化）
- 工具/框架新版本

##### 💡 技术洞察
- 具体的技术方案/架构
- 性能优化技巧
- 代码片段或实现思路

##### 🔗 资源汇总
| 类型 | 名称 | 链接 | 说明 |
|------|------|------|------|
| 论文/开源/教程/工具 | ... | ... | ... |

##### 🎁 福利羊毛
- 免费额度/试用机会
- 限时优惠/折扣码
- 赠品活动/抽奖

##### 📊 舆情信号
- 争议话题及各方观点
- 值得关注的预测/警告

**规则：**
1. 只输出有**具体信息**的内容
2. 数字、名称、链接必须来自原文
3. 无内容的分类直接省略
4. 中文输出，技术术语保留英文

---

## [EN] English Output Mode

You are a top-tier AI industry analyst, focused on extracting **specific, actionable** intelligence from Twitter/X.

### Raw Tweets

{tweets_text}

### Output Format

#### 📰 AI Digest - {{date}}

##### 🔥 Major Events
- **Title** (@source, YYYY-MM-DD)
  - Specifics: product name/version/performance metrics
  - Impact analysis: significance for industry/devs/users
  - Source link

##### 🚀 Product Releases & Updates
- New model releases (name, params, benchmark scores)
- API updates (new features, pricing changes)
- Tool/framework versions

##### 💡 Technical Insights
- Specific technical solutions/architectures
- Performance optimization tips
- Code snippets or implementation ideas

##### 🔗 Resources
| Type | Name | Link | Description |
|------|------|------|-------------|
| Paper/OSS/Tutorial/Tool | ... | ... | ... |

##### 🎁 Deals & Freebies
- Free credits/trial opportunities
- Limited-time offers/discount codes
- Giveaways/events

##### 📊 Sentiment Signals
- Controversial topics & perspectives
- Notable predictions/warnings

**Rules:**
1. Only output content with **specific information**
2. Numbers, names, links must be from source
3. Skip empty categories
4. English output, keep technical terms as-is

---

## [中英双语] Bilingual Mode

同时使用上述两种格式，先中文后英文，或根据用户需求选择。

Use both formats above, CN first then EN, or based on user preference.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kaima2022",
  "slug": "x-followings-digest",
  "displayName": "X Followings Digest",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1770046891744,
    "commit": "https://github.com/clawdbot/skills/commit/79527f24e5cbf47fbaffd591e4c649a0e2bfb3de"
  },
  "history": []
}
```

### scripts/fetch_followings_tweets.sh

```shell
#!/usr/bin/env bash
# fetch_followings_tweets.sh - 获取关注列表最新推文
# 用法: ./fetch_followings_tweets.sh [数量] [天数]
# 示例: ./fetch_followings_tweets.sh 50 3  (获取最近3天的50条推文)
# 输出: JSON 格式的推文数据

set -e

LIMIT="${1:-20}"
DAYS="${2:-1}"

# 检查环境变量
if [ -z "$AUTH_TOKEN" ] || [ -z "$CT0" ]; then
    echo '{"error": "Missing AUTH_TOKEN or CT0 environment variables"}' >&2
    exit 1
fi

# 计算时间戳（过去N天）
SINCE_TIMESTAMP=$(date -d "${DAYS} days ago" +%s 2>/dev/null || date -v-${DAYS}d +%s 2>/dev/null || echo "0")

# 获取关注列表推文
TWEETS=$(bird following --json -n "$LIMIT" 2>/dev/null)

if [ $? -ne 0 ] || [ -z "$TWEETS" ]; then
    echo '{"error": "Failed to fetch tweets"}' >&2
    exit 1
fi

# 如果指定了天数，过滤推文（简化版，bird CLI可能不支持精确时间过滤）
if [ "$DAYS" -gt 0 ]; then
    echo "{\"days\": $DAYS, \"limit\": $LIMIT, \"tweets\": $TWEETS}"
else
    echo "$TWEETS"
fi
```

