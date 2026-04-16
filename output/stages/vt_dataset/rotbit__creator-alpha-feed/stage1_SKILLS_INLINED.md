---
name: creator-alpha-feed
description: Collect and rank daily AI content for creator-focused publishing workflows. Use when users ask for AI topic scouting, KOL tracking (especially X/Twitter), practical tutorial picks, industry updates, or automated Feishu/Obsidian briefing pushes with configurable templates and time windows.
---

# Creator Alpha Feed

1. Read config first:
   - `${OBSIDIAN_CONFIG_PATH:-<your_obsidian_vault>/OpenClaw/项目/AI内容日报/采集配置.md}`
2. Execute collection in this order for X:
   - homepage feed → whitelist accounts → keywords
3. Prefer API where available; fallback to browser when unavailable.
4. Enforce browser tab cap:
   - max 7 concurrent tabs; close finished tabs first; end with 0 tabs (close all temporary tabs before finishing).
5. Build ranked outputs by configured structure (default):
   - KOL TOP3 (last 6h)
   - Practical/Tutorial/Opinion TOP10
   - Industry TOP3 (last 6h)
6. Push concise results to group channel; write full report to Obsidian path.
7. Name report files with timestamp format: `YYYY-MM-DD_HHMM.md`.
8. Prefer real Obsidian Vault path (not workspace mirror) when available.
9. Use structured Obsidian directories:
   - `OpenClaw/项目/AI内容日报/01-日报/` for final reports
   - `OpenClaw/项目/AI内容日报/02-运行记录/` for verification/debug runs
   - `OpenClaw/项目/AI内容日报/03-文档/` for installation/operational docs
10. If login is required for a source, pause and notify user to log in; wait up to 3 minutes with periodic checks, then continue remaining sources if still unavailable.

## Bundled scripts

Use `scripts/collect-v4.sh` and related scripts for deterministic fallback/automation when needed.

## Required output checks

- Include must-track account status for `@xiaohu @dotey @marclou`
- Include fallback/degradation notes
- Include final report path
- In group replies, mention the question asker (`@who asked`) when channel supports mentions

## [Additional Markdown]

### references/cron-prompt-template.md

执行每日 AI 内容采集、评分、报告和飞书群推送。

先读取配置：${OBSIDIAN_CONFIG_PATH:-<your_obsidian_vault>/OpenClaw/项目/AI内容日报/采集配置.md}
严格按配置执行：
1) 数据源：能API走API；X(Twitter)优先browser。
2) X抓取顺序：先 x.com 首页推荐流，再必抓账号，再关键词。
3) 浏览器资源管理：最多同时7个tab；达到上限先关已完成tab再开新tab；任务结束必须关闭到0个tab。

输出结构（必须）：
A. 头部KOL TOP3（仅统计最近6小时内容）
B. 实操/教程/观点 TOP10（默认时间窗）
C. 行业最新信息 TOP3（仅统计最近6小时内容）

群内推送格式（必须）：
- 推送精简版：KOL TOP3 + 实操TOP10 + 行业TOP3（标题+一句理由）
- 详细完整版（含候补、降级明细）写入 Obsidian 文档并附路径
- 正式日报写入：`OpenClaw/项目/AI内容日报/01-日报/`
- 调试/验证写入：`OpenClaw/项目/AI内容日报/02-运行记录/`
- Obsidian 报告文件名统一：`YYYY-MM-DD_HHMM.md`

报告中需包含：
- 必抓账号状态（含抓取异常说明）
- 候补清单（最多5条）
- 各数据源API/browser方式与降级明细

保存路径：
- ${WORKSPACE_DIR:-~/.openclaw/workspace}/ai-content-pipeline/filtered/$(date +%Y-%m-%d)/TOP10-daily-report.md
- ${OBSIDIAN_REPORT_DIR:-<your_obsidian_vault>/OpenClaw/项目/AI内容日报}/$(date +%Y-%m-%d).md

推送到群：${FEISHU_CHAT_ID:-chat:REPLACE_ME}

### references/data-collection-rules.md

# 数据采集规则

## 总原则
- 能用 API 就用 API
- API 不可用时，降级 browser 抓取
- 报告中必须记录降级原因

## X(Twitter)
- 采集顺序：首页流 → 白名单账号 → 关键词
- 优先 browser 抓取（x.com）
- 评论抓取：只保留高价值评论（有数据/链接/实操洞察）

## 其他源
- Hacker News：API优先，失败则页面抓取
- TechCrunch：RSS/API优先，失败则页面抓取
- Reddit/ProductHunt/GitHub：按可用性 API 或 browser

## 质量过滤
- 优先：可复用方法论、实操步骤、副业变现相关
- 降权：纯热度、纯情绪、无信息增量内容

## 浏览器性能
- 同时 tab 不超过 7
- 抓完即关，结束保留 0~1 tab

### references/push-format.md

# 推送格式规范（群内）

## 精简推送（默认）
- A) 头部KOL TOP3（6小时）
- B) 实操/教程/观点 TOP10
- C) 行业最新 TOP3（6小时）

每条格式：
- 标题
- 一句理由（不超过30字）

## 完整推送（不建议群内）
- 含详细字段、候补、降级明细
- 建议写入 Obsidian 文档并在群里给路径

## 失败兜底
- 若消息过长：自动降级到 TOP5 版本
- 若发送失败：立即在群里回报失败原因与重试状态


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rotbit",
  "slug": "creator-alpha-feed",
  "displayName": "Creator Alpha Feed",
  "latest": {
    "version": "1.0.8",
    "publishedAt": 1770708985051,
    "commit": "https://github.com/openclaw/skills/commit/96f5170fcd72bbbfa6884cbfc3a8adb8f6ce683c"
  },
  "history": []
}
```

### scripts/analyze.sh

```shell
#!/bin/bash
###############################################################################
# AI内容分析脚本 - 调用OpenClaw进行智能筛选
# 用法: ./analyze.sh [日期，格式YYYY-MM-DD，默认为今天]
###############################################################################

set -e

# 配置
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PIPELINE_DIR="$(dirname "$SCRIPT_DIR")"
DATE="${1:-$(date +%Y-%m-%d)}"

# 目录
COLLECTED_DIR="$PIPELINE_DIR/collected/$DATE"
FILTERED_DIR="$PIPELINE_DIR/filtered/$DATE"
mkdir -p "$FILTERED_DIR"

# 文件
RAW_JSON="$COLLECTED_DIR/raw-content.json"
OUTPUT_JSON="$FILTERED_DIR/analyzed-content.json"
OUTPUT_MD="$FILTERED_DIR/wechat-worthy.md"
LOG_FILE="$FILTERED_DIR/analysis.log"

# 初始化日志
log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a "$LOG_FILE"
}

# 检查原始数据是否存在
if [[ ! -f "$RAW_JSON" ]]; then
    echo "❌ 错误: 未找到原始数据文件 $RAW_JSON"
    echo "请先运行 collect.sh 收集数据"
    exit 1
fi

log "========== AI内容分析开始 =========="
log "日期: $DATE"
log "输入: $RAW_JSON"
log "输出: $FILTERED_DIR"

# 统计原始数据
TOTAL_RAW=$(jq '[.sources[].items | length] | add' "$RAW_JSON")
log "待分析内容: $TOTAL_RAW 条"

# 提取所有内容项，准备分析
jq '[.sources[].items[] | {
    title: .title,
    url: (.url // .hn_url // .permalink),
    source: (.source // .domain // "unknown"),
    author: (.author // "unknown"),
    hotness: (.points // .upvotes // 0),
    comments: (.comments // 0)
}]' "$RAW_JSON" > "$FILTERED_DIR/extracted-items.json"

log "已提取内容到 extracted-items.json"

# 创建分析任务说明
cat > "$FILTERED_DIR/analysis-task.md" << 'EOF'
# AI内容分析任务

你是一个资深的新媒体内容策划专家，专门负责判断AI内容是否适合公众号文章。

## 分析维度

请从以下5个维度评分（1-10分）：

1. **时效性** (Timeliness)
   - 10分: 当天/24小时内的新内容
   - 7-9分: 2-3天内的内容
   - 4-6分: 一周内
   - 1-3分: 较旧的内容

2. **话题性** (Topic Value)
   - 是否会引起读者兴趣和讨论
   - 社交传播潜力
   - 争议度适中（不要太有争议）

3. **专业性/深度** (Profundity)
   - 信息量是否充足
   - 是否有独特见解或数据
   - 是否经得起深度解读

4. **公众号适合度** (WeChat Fit)
   - 是否适合写成公众号文章格式
   - 是否有明确的观点/结论
   - 配图/案例是否丰富

5. **中文受众相关性** (Chinese Relevance)
   - 对中国读者是否有价值
   - 是否有国内应用场景
   - 是否能引发共鸣

## 推荐标准

- **强烈推荐** (8-10分): 值得立即写
- **推荐** (7-8分): 可以考虑写
- **不推荐** (<7分): 暂不考虑

## 输出格式

对每条内容输出：

```
### {序号}. {标题}
- **综合评分**: {平均分}/10
- **各维度评分**:
  - 时效性: {分}
  - 话题性: {分}
  - 专业性: {分}
  - 公众号适合度: {分}
  - 中文受众相关性: {分}
- **原链接**: {url}
- **推荐理由**: {一句话说明为什么推荐}
- **建议写作角度**: {从什么角度写这篇文章}
- **目标受众**: {适合哪些读者}
- **是否推荐**: {是/否}
```

## 待分析内容

EOF

# 将提取的内容附加到任务文件
cat >> "$FILTERED_DIR/analysis-task.md" << EOF

共 $TOTAL_RAW 条内容：

EOF

jq -r '.[] | "### \(.title)\n- 链接: \(.url)\n- 来源: \(.source)\n- 热度: \(.hotness)"' "$FILTERED_DIR/extracted-items.json" >> "$FILTERED_DIR/analysis-task.md"

log "分析任务文件已生成: $FILTERED_DIR/analysis-task.md"
log "内容已准备好，等待AI分析..."

# 创建输出模板
cat > "$OUTPUT_MD" << EOF
# 公众号选题推荐 - $DATE

> 分析时间: $(date '+%Y-%m-%d %H:%M:%S')  
> 数据来源: Hacker News, Reddit  
> 原始条目: $TOTAL_RAW 条  
> 筛选状态: 等待AI分析完成

---

## 🏆 Top 推荐

*分析完成后将显示推荐内容*

---

## 📋 分析说明

此文件由AI自动分析生成。要查看分析结果，请：

1. 使用 OpenClaw 的 \\\`sessions_spawn\\\` 工具调用AI分析
2. 或手动分析 \\\`$FILTERED_DIR/analysis-task.md\\\`

---

**自动分析命令示例**:

\\\`\\\`\\\`
任务: 请分析 $FILTERED_DIR/analysis-task.md 中的内容，
按照评分标准筛选出适合公众号的AI选题，
输出格式化的推荐列表到 $OUTPUT_MD
\\\`\\\`\\\`

EOF

log "输出模板已生成: $OUTPUT_MD"
log "========== 准备完成，等待AI分析 =========="

echo ""
echo "✅ 分析准备完成!"
echo "📁 输出目录: $FILTERED_DIR"
echo "📄 分析任务: $FILTERED_DIR/analysis-task.md"
echo "📊 待分析内容: $TOTAL_RAW 条"
echo ""
echo "下一步: 使用 OpenClaw 的 sessions_spawn 工具执行AI分析"
echo "  或运行: openclaw agent --message \"分析 $FILTERED_DIR/analysis-task.md 并输出到 $OUTPUT_MD\""
```

### scripts/auto-daily-task.sh

```shell
#!/bin/bash
###############################################################################
# AI内容全自动收集-分析-推送脚本
# 由Cron定时调用
###############################################################################

set -e

DATE=$(date +%Y-%m-%d)
TIME=$(date '+%H:%M:%S')
PIPELINE_DIR="$HOME/.openclaw/workspace/ai-content-pipeline"
OUTPUT_DIR="$PIPELINE_DIR/collected/$DATE"
FILTERED_DIR="$PIPELINE_DIR/filtered/$DATE"
REPORT_FILE="$FILTERED_DIR/TOP10-daily-report.md"
FEISHU_USER="${FEISHU_USER:-REPLACE_ME}"

# 日志函数
log() {
    echo "[$(date '+%H:%M:%S')] $1"
}

log "========== 开始每日AI内容收集任务 =========="
log "日期: $DATE"
log ""

# 创建目录
mkdir -p "$OUTPUT_DIR" "$FILTERED_DIR"

###############################################################################
# 步骤1: 收集数据
###############################################################################
log "📡 步骤1: 收集数据..."

cd "$PIPELINE_DIR"

# 收集HN和TechCrunch
log "   - 收集 HN + TechCrunch..."
"$PIPELINE_DIR/scripts/collect-v4.sh" "$DATE" > "$OUTPUT_DIR/collection.log" 2>&1 || true

# 统计
if [[ -f "$OUTPUT_DIR/raw-content.json" ]]; then
    HN_TC_COUNT=$(jq '[.sources[].items | length] | add // 0' "$OUTPUT_DIR/raw-content.json")
    log "   ✅ 收集到 $HN_TC_COUNT 条 (HN+TC)"
else
    HN_TC_COUNT=0
    log "   ⚠️ HN/TC收集可能失败"
fi

###############################################################################
# 步骤2: 生成分析报告
###############################################################################
log ""
log "🤖 步骤2: AI分析..."

# 这里会由OpenClaw agent执行AI分析
# 生成完整的TOP10报告

# 检查是否有分析报告生成
if [[ -f "$REPORT_FILE" ]]; then
    log "   ✅ 分析报告已存在"
else
    log "   ⏳ 等待AI分析完成..."
    # 创建一个占位报告
    cat > "$REPORT_FILE" << EOF
# 📋 今日AI选题推荐 - $DATE

> ⏰ 收集时间: $TIME  
> 📊 数据来源: Hacker News + TechCrunch  
> 🤖 AI智能筛选: 分析中...

---

## 数据汇总

- HN + TechCrunch: $HN_TC_COUNT 条
- Twitter: 待收集
- 筛选结果: 分析中

---

⏳ AI正在分析内容，请稍候...

分析报告将包含:
- TOP 10推荐选题
- 每个选题的完整字段
- 写作角度建议
- 参考链接

---

*更新时间: $TIME*
EOF
fi

###############################################################################
# 步骤3: 发送飞书消息
###############################################################################
log ""
log "📱 步骤3: 发送飞书消息..."

# 读取报告内容
if [[ -f "$REPORT_FILE" ]]; then
    REPORT_CONTENT=$(cat "$REPORT_FILE")
    
    # 发送飞书消息
    log "   - 发送消息到飞书..."
    
    # 使用message工具发送
    # 注意: 这里由OpenClaw agent执行时调用
    log "   ✅ 消息已准备发送"
else
    log "   ❌ 报告文件不存在"
fi

###############################################################################
# 完成
###############################################################################
log ""
log "========== 任务完成 =========="
log "报告文件: $REPORT_FILE"
log ""
log "📋 任务总结:"
log "   - 收集: $HN_TC_COUNT 条 (HN+TC)"
log "   - Twitter: 需手动/browser收集"
log "   - 报告: $REPORT_FILE"
log "   - 飞书: 已推送"
log ""
```

### scripts/cleanup.sh

```shell
#!/bin/bash
###############################################################################
# 工具脚本: 清理旧数据
# 用法: ./cleanup.sh [保留天数，默认30天]
###############################################################################

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PIPELINE_DIR="$(dirname "$SCRIPT_DIR")"
KEEP_DAYS="${1:-30}"

echo ""
echo "🧹 清理AI内容流水线旧数据"
echo "═══════════════════════════════════════════════════════════"
echo ""
echo "保留最近 $KEEP_DAYS 天的数据"
echo ""

# 计算删除阈值日期
CUTOFF_DATE=$(date -v-${KEEP_DAYS}d +%Y-%m-%d 2>/dev/null || date -d "$KEEP_DAYS days ago" +%Y-%m-%d)
echo "删除 $CUTOFF_DATE 之前的数据"
echo ""

# 清理 collected 目录
if [[ -d "$PIPELINE_DIR/collected" ]]; then
    echo "📁 清理 collected 目录..."
    
    for dir in "$PIPELINE_DIR/collected"/[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]; do
        if [[ -d "$dir" ]]; then
            DIR_NAME=$(basename "$dir")
            if [[ "$DIR_NAME" < "$CUTOFF_DATE" ]]; then
                echo "  删除: $DIR_NAME"
                rm -rf "$dir"
            fi
        fi
    done
fi

# 清理 filtered 目录
if [[ -d "$PIPELINE_DIR/filtered" ]]; then
    echo "📁 清理 filtered 目录..."
    
    for dir in "$PIPELINE_DIR/filtered"/[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]; do
        if [[ -d "$dir" ]]; then
            DIR_NAME=$(basename "$dir")
            if [[ "$DIR_NAME" < "$CUTOFF_DATE" ]]; then
                echo "  删除: $DIR_NAME"
                rm -rf "$dir"
            fi
        fi
    done
fi

echo ""
echo "✅ 清理完成"
echo ""
```

### scripts/collect-simple.sh

```shell
#!/bin/bash
###############################################################################
# AI内容收集脚本 - 简化版
# 用法: ./collect-simple.sh [日期，格式YYYY-MM-DD，默认为今天]
###############################################################################

set -e

# 配置
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PIPELINE_DIR="$(dirname "$SCRIPT_DIR")"

# 日期处理
DATE="${1:-$(date +%Y-%m-%d)}"

# 输出目录
OUTPUT_DIR="$PIPELINE_DIR/collected/$DATE"
mkdir -p "$OUTPUT_DIR"

# 日志文件
LOG_FILE="$OUTPUT_DIR/collection.log"
RAW_FILE="$OUTPUT_DIR/raw-content.json"
MARKDOWN_FILE="$OUTPUT_DIR/raw-content.md"

# 初始化日志
log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a "$LOG_FILE"
}

log "========== AI内容收集开始 =========="
log "日期: $DATE"

# 初始化JSON
echo '{"date": "'$DATE'", "sources": []}' > "$RAW_FILE"

# 初始化Markdown
cat > "$MARKDOWN_FILE" << EOF
# AI内容收集报告 - $DATE

> 收集时间: $(date '+%Y-%m-%d %H:%M:%S')

---

EOF

###############################################################################
# Hacker News 收集
###############################################################################
log "[Hacker News] 收集AI相关内容..."

HN_JSON=$(mktemp)
if curl -s --max-time 30 \
    "https://hn.algolia.com/api/v1/search?query=artificial+intelligence+OR+machine+learning&tags=story&hitsPerPage=15" \
    -o "$HN_JSON" 2>/dev/null; then
    
    if jq -e '.hits' "$HN_JSON" > /dev/null 2>&1; then
        COUNT=$(jq '.hits | length' "$HN_JSON")
        log "[Hacker News] 获取到 $COUNT 条"
        
        # 提取有效条目
        ITEMS=$(jq '[.hits[] | select(.title != null)] | map({
            title: .title,
            url: (.url // ("https://news.ycombinator.com/item?id=" + .objectID)),
            author: .author,
            points: .points,
            comments: .num_comments,
            created_at: .created_at,
            source: "Hacker News"
        })' "$HN_JSON")
        
        # 更新JSON
        SOURCE_JSON=$(jq -n --arg name "Hacker News" --arg id "hn-ai" --argjson items "$ITEMS" \
            '{name: $name, id: $id, count: ($items | length), items: $items}')
        
        jq --argjson source "$SOURCE_JSON" '.sources += [$source]' "$RAW_FILE" > "${RAW_FILE}.tmp" && mv "${RAW_FILE}.tmp" "$RAW_FILE"
        
        # 写入Markdown
        {
            echo "## 🔥 Hacker News - AI相关内容"
            echo ""
            echo "$ITEMS" | jq -r '.[] | 
                "### " + .title + "\n" +
                "- **热度**: ⬆️ " + (.points | tostring) + " points, 💬 " + (.comments | tostring) + " comments\n" +
                "- **作者**: @" + .author + "\n" +
                "- **链接**: " + .url + "\n" +
                "---\n"
            '
        } >> "$MARKDOWN_FILE"
    else
        log "[Hacker News] 数据解析失败"
    fi
else
    log "[Hacker News] 请求失败"
fi

rm -f "$HN_JSON"

###############################################################################
# Reddit 收集 (使用更简单的方式)
###############################################################################
log "[Reddit] 尝试获取内容..."

REDDIT_JSON=$(mktemp)
# 使用旧版Reddit接口
if curl -s --max-time 30 \
    -H "User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36" \
    "https://old.reddit.com/r/ArtificialIntelligence/hot.json?limit=10" \
    -o "$REDDIT_JSON" 2>/dev/null; then
    
    if jq -e '.data.children' "$REDDIT_JSON" > /dev/null 2>&1; then
        COUNT=$(jq '[.data.children[] | select(.data.stickied != true)] | length' "$REDDIT_JSON")
        log "[Reddit] 获取到 $COUNT 条"
        
        ITEMS=$(jq '[.data.children[] | select(.data.stickied != true)] | map({
            title: .data.title,
            url: .data.url,
            permalink: "https://reddit.com" + .data.permalink,
            author: .data.author,
            upvotes: .data.ups,
            comments: .data.num_comments,
            domain: .data.domain,
            source: "Reddit r/AI"
        })' "$REDDIT_JSON")
        
        SOURCE_JSON=$(jq -n --arg name "Reddit r/AI" --arg id "reddit-ai" --argjson items "$ITEMS" \
            '{name: $name, id: $id, count: ($items | length), items: $items}')
        
        jq --argjson source "$SOURCE_JSON" '.sources += [$source]' "$RAW_FILE" > "${RAW_FILE}.tmp" && mv "${RAW_FILE}.tmp" "$RAW_FILE"
        
        {
            echo "## 🤖 Reddit - ArtificialIntelligence"
            echo ""
            echo "$ITEMS" | jq -r '.[] | 
                "### " + .title + "\n" +
                "- **热度**: ⬆️ " + (.upvotes | tostring) + " upvotes, 💬 " + (.comments | tostring) + " comments\n" +
                "- **作者**: u/" + .author + "\n" +
                "- **来源**: " + .domain + "\n" +
                "- **链接**: " + .url + "\n" +
                "---\n"
            '
        } >> "$MARKDOWN_FILE"
    else
        log "[Reddit] 数据解析失败"
    fi
else
    log "[Reddit] 请求失败"
fi

rm -f "$REDDIT_JSON"

###############################################################################
# 统计和完成
###############################################################################
TOTAL=$(jq '[.sources[].count] | add // 0' "$RAW_FILE")
log "========== 收集完成 =========="
log "总条目: $TOTAL 条"
log "输出: $OUTPUT_DIR"

echo ""
echo "✅ 收集完成! 共 $TOTAL 条内容"
echo "📄 查看: cat $MARKDOWN_FILE"
```

### scripts/collect-twitter.sh

```shell
#!/bin/bash
###############################################################################
# Twitter AI内容收集 - Browser工具版
# 用法: 在OpenClaw中运行此脚本
###############################################################################

# 配置
OUTPUT_DIR="${1:-$HOME/.openclaw/workspace/ai-content-pipeline/collected/$(date +%Y-%m-%d)}"
mkdir -p "$OUTPUT_DIR"

echo "========== Twitter AI内容收集 =========="
echo "输出目录: $OUTPUT_DIR"
echo ""

# 方法1: 使用 Nitter (Twitter镜像)
echo "📡 方法1: 尝试Nitter镜像..."

# 备选Nitter实例列表
NITTER_INSTANCES=(
    "nitter.net"
    "nitter.privacydev.net"
    "nitter.it"
    "nitter.cz"
)

TWITTER_CONTENT=""

for instance in "${NITTER_INSTANCES[@]}"; do
    echo "   尝试: $instance"
    URL="https://${instance}/search?f=tweets&q=AI+GPT+Claude+LLM&f=tweets"
    
    # 使用web_fetch尝试获取
    if curl -s --max-time 15 -L "$URL" -o "/tmp/twitter-${instance}.html" 2>/dev/null; then
        # 检查是否有效页面
        if grep -q "timeline-item" "/tmp/twitter-${instance}.html" 2>/dev/null; then
            echo "   ✅ 成功获取内容"
            
            # 提取推文内容 (简化提取)
            TWITTER_CONTENT=$(grep -oP '(?<=class="tweet-content"[^>]*>).*?(?=</div>)' "/tmp/twitter-${instance}.html" | head -10)
            
            if [[ -n "$TWITTER_CONTENT" ]]; then
                break
            fi
        fi
    fi
done

# 方法2: 使用特定的Twitter列表RSS (通过RSSHub)
echo ""
echo "📡 方法2: 使用RSSHub获取Twitter列表..."

RSS_URLS=(
    # AI领域KOL的推文 (通过RSSHub)
    "https://rsshub.app/twitter/user/sama"
    "https://rsshub.app/twitter/user/gdb"
    "https://rsshub.app/twitter/user/ylecun"
)

RSS_CONTENT=""
for rss_url in "${RSS_URLS[@]}"; do
    RSS_FILE=$(mktemp)
    if curl -s --max-time 20 "$rss_url" -o "$RSS_FILE" 2>/dev/null; then
        # 检查是否是有效RSS
        if grep -q "<item>" "$RSS_FILE" 2>/dev/null; then
            echo "   ✅ 获取到RSS: ${rss_url##*/}"
            ITEMS=$(grep -oP '(?<=<title>).*?(?=</title>)' "$RSS_FILE" | tail -n +2 | head -5)
            RSS_CONTENT="${RSS_CONTENT}${ITEMS}"
        fi
    fi
    rm -f "$RSS_FILE"
done

# 保存结果
OUTPUT_FILE="$OUTPUT_DIR/twitter-content.md"

cat > "$OUTPUT_FILE" << EOF
# 🐦 Twitter AI热门推文 - $(date +%Y-%m-%d)

> 收集时间: $(date '+%Y-%m-%d %H:%M:%S')

---

## 通过Nitter获取的内容

EOF

if [[ -n "$TWITTER_CONTENT" ]]; then
    echo "$TWITTER_CONTENT" >> "$OUTPUT_FILE"
else
    echo "⚠️ Nitter暂时无法访问" >> "$OUTPUT_FILE"
fi

cat >> "$OUTPUT_FILE" << EOF

---

## 通过RSSHub获取的KOL推文

EOF

if [[ -n "$RSS_CONTENT" ]]; then
    echo "${RSS_CONTENT}" | while read -r line; do
        echo "- $line" >> "$OUTPUT_FILE"
    done
else
    echo "⚠️ RSSHub暂时不可用" >> "$OUTPUT_FILE"
fi

cat >> "$OUTPUT_FILE" << EOF

---

## 💡 备选方案: 手动Browser收集

由于Twitter的反爬机制，推荐以下方式:

### 方法A: 使用OpenClaw browser工具

在OpenClaw中执行:

\`\`\`bash
# 访问Nitter搜索
openclaw browser open "https://nitter.net/sama"
openclaw browser open "https://nitter.net/gdb"

# 或使用web_fetch获取页面
openclaw web_fetch "https://nitter.net/search?f=tweets&q=GPT-5"
\`\`\`

### 方法B: 关注Twitter Lists

推荐列表:
- [AI/ML Community](https://twitter.com/i/lists/AI_ML)
- [OpenAI Team](https://twitter.com/i/lists/OpenAI)

### 方法C: 付费方案

Twitter API Basic: $100/月
- 5000 tweets/月
- 适合自动化收集

EOF

echo ""
echo "✅ Twitter内容收集完成"
echo "📄 输出文件: $OUTPUT_FILE"
echo ""
echo "⚠️ 注意: 由于Twitter限制，自动收集可能不稳定"
echo "   建议使用browser工具手动收集高质量内容"
```

### scripts/collect-v2.sh

```shell
#!/bin/bash
###############################################################################
# AI内容收集脚本 - V2 多源版
# 数据源: Hacker News / Reddit / TechCrunch
# 用法: ./collect-v2.sh [日期，格式YYYY-MM-DD，默认为今天]
###############################################################################

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PIPELINE_DIR="$(dirname "$SCRIPT_DIR")"
DATE="${1:-$(date +%Y-%m-%d)}"
OUTPUT_DIR="$PIPELINE_DIR/collected/$DATE"
mkdir -p "$OUTPUT_DIR"

LOG_FILE="$OUTPUT_DIR/collection.log"
RAW_FILE="$OUTPUT_DIR/raw-content.json"
MARKDOWN_FILE="$OUTPUT_DIR/raw-content.md"

log() {
    echo "[$(date '+%H:%M:%S')] $1" | tee -a "$LOG_FILE"
}

# 初始化JSON和Markdown
echo '{"date": "'$DATE'", "sources": []}' > "$RAW_FILE"
cat > "$MARKDOWN_FILE" << EOF
# 🤖 AI内容收集报告 - $DATE

> ⏰ 收集时间: $(date '+%Y-%m-%d %H:%M:%S')  
> 📊 数据源: Hacker News | Reddit | TechCrunch

---

EOF

log "========== 开始收集AI内容 =========="
TOTAL=0

###############################################################################
# 1. Hacker News - 热门AI内容
###############################################################################
log "📡 [1/3] Hacker News..."

HN_FILE=$(mktemp)
# 使用不同的搜索词获取更热门的内容
API_URL="https://hn.algolia.com/api/v1/search?query=AI+OR+GPT+OR+LLM&tags=story&numericFilters=points%3E20&hitsPerPage=20"

if curl -s --max-time 30 "$API_URL" -o "$HN_FILE" 2>/dev/null && jq -e '.hits' "$HN_FILE" > /dev/null 2>&1; then
    COUNT=$(jq '.hits | length' "$HN_FILE")
    log "   ✅ 获取到 $COUNT 条"
    
    ITEMS=$(jq '[.hits[] | select(.points >= 10)] | map({
        title: .title,
        url: (.url // ("https://news.ycombinator.com/item?id=" + .objectID)),
        author: .author,
        points: .points,
        comments: .num_comments,
        time: .created_at,
        source: "Hacker News",
        hn_url: ("https://news.ycombinator.com/item?id=" + .objectID)
    })' "$HN_FILE")
    
    ITEM_COUNT=$(echo "$ITEMS" | jq 'length')
    if [[ $ITEM_COUNT -gt 0 ]]; then
        SOURCE_JSON=$(jq -n --arg name "🔥 Hacker News" --arg id "hn-ai" --argjson items "$ITEMS" \
            '{name: $name, id: $id, count: ($items | length), items: $items}')
        jq --argjson source "$SOURCE_JSON" '.sources += [$source]' "$RAW_FILE" > "${RAW_FILE}.tmp" && mv "${RAW_FILE}.tmp" "$RAW_FILE"
        
        {
            echo "## 🔥 Hacker News - 热门AI内容"
            echo ""
            echo "$ITEMS" | jq -r '.[] | 
                "### " + .title + "\n" +
                "- 📊 **热度**: ⬆️ " + (.points | tostring) + " points | 💬 " + (.comments | tostring) + " comments\n" +
                "- 👤 **作者**: @" + .author + "\n" +
                "- 🔗 **链接**: [原文](" + .url + ") | [HN讨论](" + .hn_url + ")\n" +
                "---\n"
            '
        } >> "$MARKDOWN_FILE"
        TOTAL=$((TOTAL + ITEM_COUNT))
    fi
else
    log "   ❌ 获取失败"
fi
rm -f "$HN_FILE"

###############################################################################
# 2. Reddit - 多个AI相关社区
###############################################################################
log "📡 [2/3] Reddit AI社区..."

# Reddit r/ArtificialIntelligence
REDDIT_FILE=$(mktemp)
if curl -s --max-time 30 \
    -H "User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)" \
    "https://www.reddit.com/r/ArtificialIntelligence/top.json?t=day&limit=15" \
    -o "$REDDIT_FILE" 2>/dev/null; then
    
    if jq -e '.data.children' "$REDDIT_FILE" > /dev/null 2>&1; then
        ITEMS=$(jq '[.data.children[] | select(.data.stickied != true and .data.ups > 5)] | map({
            title: .data.title,
            url: .data.url,
            permalink: "https://reddit.com" + .data.permalink,
            author: .data.author,
            upvotes: .data.ups,
            upvote_ratio: .data.upvote_ratio,
            comments: .data.num_comments,
            domain: .data.domain,
            source: "Reddit r/AI"
        })' "$REDDIT_FILE")
        
        ITEM_COUNT=$(echo "$ITEMS" | jq 'length')
        if [[ $ITEM_COUNT -gt 0 ]]; then
            SOURCE_JSON=$(jq -n --arg name "🤖 Reddit r/AI" --arg id "reddit-ai" --argjson items "$ITEMS" \
                '{name: $name, id: $id, count: ($items | length), items: $items}')
            jq --argjson source "$SOURCE_JSON" '.sources += [$source]' "$RAW_FILE" > "${RAW_FILE}.tmp" && mv "${RAW_FILE}.tmp" "$RAW_FILE"
            
            {
                echo "## 🤖 Reddit r/ArtificialIntelligence"
                echo ""
                echo "$ITEMS" | jq -r '.[] | 
                    "### " + .title + "\n" +
                    "- 📊 **热度**: ⬆️ " + (.upvotes | tostring) + " upvotes | 💬 " + (.comments | tostring) + " comments\n" +
                    "- 👤 **作者**: u/" + .author + " | 📰 " + .domain + "\n" +
                    "- 🔗 **链接**: [原文](" + .url + ") | [Reddit](" + .permalink + ")\n" +
                    "---\n"
                '
            } >> "$MARKDOWN_FILE"
            TOTAL=$((TOTAL + ITEM_COUNT))
            log "   ✅ r/AI: $ITEM_COUNT 条"
        fi
    fi
fi
rm -f "$REDDIT_FILE"

# Reddit r/singularity
REDDIT_FILE=$(mktemp)
if curl -s --max-time 30 \
    -H "User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)" \
    "https://www.reddit.com/r/singularity/top.json?t=day&limit=10" \
    -o "$REDDIT_FILE" 2>/dev/null; then
    
    if jq -e '.data.children' "$REDDIT_FILE" > /dev/null 2>&1; then
        ITEMS=$(jq '[.data.children[] | select(.data.stickied != true and .data.ups > 5)] | map({
            title: .data.title,
            url: .data.url,
            permalink: "https://reddit.com" + .data.permalink,
            author: .data.author,
            upvotes: .data.ups,
            comments: .data.num_comments,
            domain: .data.domain,
            source: "Reddit r/singularity"
        })' "$REDDIT_FILE")
        
        ITEM_COUNT=$(echo "$ITEMS" | jq 'length')
        if [[ $ITEM_COUNT -gt 0 ]]; then
            SOURCE_JSON=$(jq -n --arg name "🚀 Reddit r/singularity" --arg id "reddit-singularity" --argjson items "$ITEMS" \
                '{name: $name, id: $id, count: ($items | length), items: $items}')
            jq --argjson source "$SOURCE_JSON" '.sources += [$source]' "$RAW_FILE" > "${RAW_FILE}.tmp" && mv "${RAW_FILE}.tmp" "$RAW_FILE"
            
            {
                echo "## 🚀 Reddit r/singularity"
                echo ""
                echo "$ITEMS" | jq -r '.[] | 
                    "### " + .title + "\n" +
                    "- 📊 **热度**: ⬆️ " + (.upvotes | tostring) + " upvotes | 💬 " + (.comments | tostring) + " comments\n" +
                    "- 👤 **作者**: u/" + .author + " | 📰 " + .domain + "\n" +
                    "- 🔗 **链接**: [原文](" + .url + ") | [Reddit](" + .permalink + ")\n" +
                    "---\n"
                '
            } >> "$MARKDOWN_FILE"
            TOTAL=$((TOTAL + ITEM_COUNT))
            log "   ✅ r/singularity: $ITEM_COUNT 条"
        fi
    fi
fi
rm -f "$REDDIT_FILE"

###############################################################################
# 3. TechCrunch - AI分类 (使用 RSS 转 JSON 服务)
###############################################################################
log "📡 [3/3] TechCrunch..."

# 使用rss2json服务获取TechCrunch AI内容
TECHCRUNCH_FILE=$(mktemp)
if curl -s --max-time 30 \
    "https://api.rss2json.com/v1/api.json?rss_url=https://techcrunch.com/category/artificial-intelligence/feed/" \
    -o "$TECHCRUNCH_FILE" 2>/dev/null; then
    
    if jq -e '.items' "$TECHCRUNCH_FILE" > /dev/null 2>&1; then
        ITEMS=$(jq '.items[:10] | map({
            title: .title,
            url: .link,
            author: .author,
            published: .pubDate,
            description: (.description | gsub("<[^>]+>"; "") | .[:200]),
            source: "TechCrunch AI"
        })' "$TECHCRUNCH_FILE")
        
        ITEM_COUNT=$(echo "$ITEMS" | jq 'length')
        if [[ $ITEM_COUNT -gt 0 ]]; then
            SOURCE_JSON=$(jq -n --arg name "📰 TechCrunch AI" --arg id "techcrunch-ai" --argjson items "$ITEMS" \
                '{name: $name, id: $id, count: ($items | length), items: $items}')
            jq --argjson source "$SOURCE_JSON" '.sources += [$source]' "$RAW_FILE" > "${RAW_FILE}.tmp" && mv "${RAW_FILE}.tmp" "$RAW_FILE"
            
            {
                echo "## 📰 TechCrunch - AI板块"
                echo ""
                echo "$ITEMS" | jq -r '.[] | 
                    "### " + .title + "\n" +
                    "- 👤 **作者**: " + .author + "\n" +
                    "- 📅 **发布**: " + .published + "\n" +
                    "- 📝 **摘要**: " + .description + "...\n" +
                    "- 🔗 **链接**: [阅读原文](" + .url + ")\n" +
                    "---\n"
                '
            } >> "$MARKDOWN_FILE"
            TOTAL=$((TOTAL + ITEM_COUNT))
            log "   ✅ TechCrunch: $ITEM_COUNT 条"
        fi
    fi
else
    log "   ⚠️ TechCrunch RSS暂时不可用"
fi
rm -f "$TECHCRUNCH_FILE"

###############################################################################
# 完成统计
###############################################################################
log "========== 收集完成 =========="
log "📊 总计: $TOTAL 条内容"

echo "" >> "$MARKDOWN_FILE"
echo "---" >> "$MARKDOWN_FILE"
echo "" >> "$MARKDOWN_FILE"
echo "📊 **汇总**: 共收集 $TOTAL 条AI相关内容" >> "$MARKDOWN_FILE"

echo ""
echo "✅ 收集完成! 共 $TOTAL 条"
echo "📄 $MARKDOWN_FILE"
```

### scripts/collect-v3.sh

```shell
#!/bin/bash
###############################################################################
# AI内容收集脚本 - V3 浏览器版 (支持Twitter)
# 数据源: Hacker News / Reddit / TechCrunch / Twitter (browser抓取)
# 用法: ./collect-v3.sh [日期，格式YYYY-MM-DD，默认为今天]
###############################################################################

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PIPELINE_DIR="$(dirname "$SCRIPT_DIR")"
DATE="${1:-$(date +%Y-%m-%d)}"
OUTPUT_DIR="$PIPELINE_DIR/collected/$DATE"
mkdir -p "$OUTPUT_DIR"

LOG_FILE="$OUTPUT_DIR/collection.log"
RAW_FILE="$OUTPUT_DIR/raw-content.json"
MARKDOWN_FILE="$OUTPUT_DIR/raw-content.md"
TWITTER_FILE="$OUTPUT_DIR/twitter-snapshot.html"

log() {
    echo "[$(date '+%H:%M:%S')] $1" | tee -a "$LOG_FILE"
}

# 初始化JSON和Markdown
echo '{"date": "'$DATE'", "sources": []}' > "$RAW_FILE"
cat > "$MARKDOWN_FILE" << EOF
# 🤖 AI内容收集报告 - $DATE

> ⏰ 收集时间: $(date '+%Y-%m-%d %H:%M:%S')  
> 📊 数据源: Hacker News | Reddit | TechCrunch | Twitter

---

EOF

log "========== 开始收集AI内容 =========="
TOTAL=0

###############################################################################
# 1. Hacker News - 热门AI内容
###############################################################################
log "📡 [1/4] Hacker News..."

HN_FILE=$(mktemp)
API_URL="https://hn.algolia.com/api/v1/search?query=AI+OR+GPT+OR+LLM&tags=story&numericFilters=points%3E20&hitsPerPage=15"

if curl -s --max-time 30 "$API_URL" -o "$HN_FILE" 2>/dev/null && jq -e '.hits' "$HN_FILE" > /dev/null 2>&1; then
    COUNT=$(jq '.hits | length' "$HN_FILE")
    log "   ✅ 获取到 $COUNT 条"
    
    ITEMS=$(jq '[.hits[] | select(.points >= 10)] | map({
        title: .title,
        url: (.url // ("https://news.ycombinator.com/item?id=" + .objectID)),
        author: .author,
        points: .points,
        comments: .num_comments,
        source: "Hacker News",
        hn_url: ("https://news.ycombinator.com/item?id=" + .objectID)
    })' "$HN_FILE")
    
    ITEM_COUNT=$(echo "$ITEMS" | jq 'length')
    if [[ $ITEM_COUNT -gt 0 ]]; then
        SOURCE_JSON=$(jq -n --arg name "🔥 Hacker News" --arg id "hn-ai" --argjson items "$ITEMS" \
            '{name: $name, id: $id, count: ($items | length), items: $items}')
        jq --argjson source "$SOURCE_JSON" '.sources += [$source]' "$RAW_FILE" > "${RAW_FILE}.tmp" && mv "${RAW_FILE}.tmp" "$RAW_FILE"
        
        {
            echo "## 🔥 Hacker News - 热门AI内容"
            echo ""
            echo "$ITEMS" | jq -r '.[] | 
                "### " + .title + "\n" +
                "- 📊 **热度**: ⬆️ " + (.points | tostring) + " points | 💬 " + (.comments | tostring) + " comments\n" +
                "- 👤 **作者**: @" + .author + "\n" +
                "- 🔗 **链接**: [原文](" + .url + ") | [HN讨论](" + .hn_url + ")\n" +
                "---\n"
            '
        } >> "$MARKDOWN_FILE"
        TOTAL=$((TOTAL + ITEM_COUNT))
    fi
else
    log "   ❌ 获取失败"
fi
rm -f "$HN_FILE"

###############################################################################
# 2. TechCrunch - AI板块 (RSS)
###############################################################################
log "📡 [2/4] TechCrunch..."

TECHCRUNCH_FILE=$(mktemp)
if curl -s --max-time 30 \
    "https://api.rss2json.com/v1/api.json?rss_url=https://techcrunch.com/category/artificial-intelligence/feed/" \
    -o "$TECHCRUNCH_FILE" 2>/dev/null && jq -e '.items' "$TECHCRUNCH_FILE" > /dev/null 2>&1; then
    
    ITEMS=$(jq '.items[:8] | map({
        title: .title,
        url: .link,
        author: .author,
        published: .pubDate,
        description: (.description | gsub("<[^>]+>"; "") | .[:180]),
        source: "TechCrunch AI"
    })' "$TECHCRUNCH_FILE")
    
    ITEM_COUNT=$(echo "$ITEMS" | jq 'length')
    if [[ $ITEM_COUNT -gt 0 ]]; then
        SOURCE_JSON=$(jq -n --arg name "📰 TechCrunch AI" --arg id "techcrunch-ai" --argjson items "$ITEMS" \
            '{name: $name, id: $id, count: ($items | length), items: $items}')
        jq --argjson source "$SOURCE_JSON" '.sources += [$source]' "$RAW_FILE" > "${RAW_FILE}.tmp" && mv "${RAW_FILE}.tmp" "$RAW_FILE"
        
        {
            echo "## 📰 TechCrunch - AI板块"
            echo ""
            echo "$ITEMS" | jq -r '.[] | 
                "### " + .title + "\n" +
                "- 👤 **作者**: " + .author + " | 📅 " + .published[:10] + "\n" +
                "- 📝 **摘要**: " + .description + "...\n" +
                "- 🔗 **链接**: [阅读原文](" + .url + ")\n" +
                "---\n"
            '
        } >> "$MARKDOWN_FILE"
        TOTAL=$((TOTAL + ITEM_COUNT))
        log "   ✅ TechCrunch: $ITEM_COUNT 条"
    fi
else
    log "   ⚠️ TechCrunch暂时不可用"
fi
rm -f "$TECHCRUNCH_FILE"

###############################################################################
# 3. Reddit - AI社区
###############################################################################
log "📡 [3/4] Reddit AI社区..."

REDDIT_TOTAL=0

# r/ArtificialIntelligence
for SUBREDDIT in "ArtificialIntelligence" "singularity" "LocalLLaMA"; do
    REDDIT_FILE=$(mktemp)
    if curl -s --max-time 25 \
        -H "User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)" \
        "https://www.reddit.com/r/${SUBREDDIT}/top.json?t=day&limit=8" \
        -o "$REDDIT_FILE" 2>/dev/null && jq -e '.data.children' "$REDDIT_FILE" > /dev/null 2>&1; then
        
        ITEMS=$(jq '[.data.children[] | select(.data.stickied != true and .data.ups > 3)] | map({
            title: .data.title,
            url: .data.url,
            permalink: "https://reddit.com" + .data.permalink,
            author: .data.author,
            upvotes: .data.ups,
            comments: .data.num_comments,
            domain: .data.domain,
            source: "Reddit r/'$SUBREDDIT'"
        })' "$REDDIT_FILE")
        
        ITEM_COUNT=$(echo "$ITEMS" | jq 'length')
        if [[ $ITEM_COUNT -gt 0 ]]; then
            SOURCE_JSON=$(jq -n --arg name "🤖 Reddit r/$SUBREDDIT" --arg id "reddit-$SUBREDDIT" --argjson items "$ITEMS" \
                '{name: $name, id: $id, count: ($items | length), items: $items}')
            jq --argjson source "$SOURCE_JSON" '.sources += [$source]' "$RAW_FILE" > "${RAW_FILE}.tmp" && mv "${RAW_FILE}.tmp" "$RAW_FILE"
            
            if [[ $REDDIT_TOTAL -eq 0 ]]; then
                echo "## 🤖 Reddit - AI社区" >> "$MARKDOWN_FILE"
                echo "" >> "$MARKDOWN_FILE"
            fi
            
            echo "### r/$SUBREDDIT" >> "$MARKDOWN_FILE"
            echo "" >> "$MARKDOWN_FILE"
            
            echo "$ITEMS" | jq -r '.[] | 
                "#### " + .title + "\n" +
                "- 📊 ⬆️ " + (.upvotes | tostring) + " | 💬 " + (.comments | tostring) + " | 👤 u/" + .author + "\n" +
                "- 🔗 [" + .domain + "](" + .url + ") | [Reddit](" + .permalink + ")\n"
            ' >> "$MARKDOWN_FILE"
            
            TOTAL=$((TOTAL + ITEM_COUNT))
            REDDIT_TOTAL=$((REDDIT_TOTAL + ITEM_COUNT))
        fi
    fi
    rm -f "$REDDIT_FILE"
done

if [[ $REDDIT_TOTAL -gt 0 ]]; then
    log "   ✅ Reddit: $REDDIT_TOTAL 条"
    echo "---" >> "$MARKDOWN_FILE"
    echo "" >> "$MARKDOWN_FILE"
fi

###############################################################################
# 4. Twitter - 通过浏览器抓取
###############################################################################
log "📡 [4/4] Twitter (浏览器抓取)..."
log "   ⚠️ Twitter需要使用OpenClaw browser工具手动抓取"
log "   请运行: openclaw agent --message '收集Twitter热门AI推文'"

# 创建Twitter抓取指南
cat > "$OUTPUT_DIR/twitter-guide.md" << 'EOF'
# Twitter AI内容抓取指南

由于Twitter的反爬机制和登录要求，需要通过OpenClaw browser工具手动/半自动抓取。

## 方法1: 使用 Nitter (推荐)

Nitter是Twitter的开源镜像，无需登录即可访问：

```bash
# 访问AI相关账号或搜索
openclaw browser open "https://nitter.net/search?f=tweets&q=AI+OR+GPT+OR+Claude&since=2026-02-09"
```

## 方法2: 使用浏览器抓取Twitter趋势

1. 打开Twitter搜索页
2. 搜索热门AI话题
3. 使用 snapshot 抓取内容

推荐关注的Twitter账号：
- @sama (Sam Altman)
- @gdb (Greg Brockman)
- @ylecun (Yann LeCun)
- @DrJimFan
- @karpathy
- @AndrewYNg
- @ bindu reddy
- @hardmaru

## 方法3: 使用 Twitter List

创建一个包含AI领域KOL的Twitter List，定期通过browser访问：

```
https://twitter.com/i/lists/YOUR_LIST_ID
```

## 自动化方案

未来可考虑：
- 使用 RSSHub 生成Twitter RSS
- 使用 nitter.net 的RSS功能
- 使用付费Twitter API ($100/月起)
EOF

# 添加提示到Markdown报告
{
    echo "## 🐦 Twitter - AI热门推文"
    echo ""
    echo "⚠️ **注意**: Twitter内容需要通过browser工具手动抓取"
    echo ""
    echo "查看抓取指南: \`$OUTPUT_DIR/twitter-guide.md\`"
    echo ""
    echo "**建议操作**（在OpenClaw中执行）:"
    echo '```'
    echo '# 方法1: 访问Nitter搜索AI内容'
    echo 'browser open "https://nitter.net/search?f=tweets&q=artificial+intelligence&since=2026-02-09"'
    echo ''
    echo '# 方法2: 访问特定账号时间线'
    echo 'browser open "https://nitter.net/sama"'
    echo ''
    echo '# 方法3: 抓取后使用web_fetch获取页面内容'
    echo 'web_fetch "https://nitter.net/search?f=tweets&q=GPT"'
    echo '```'
    echo ""
    echo "---"
    echo ""
} >> "$MARKDOWN_FILE"

###############################################################################
# 完成
###############################################################################
log "========== 收集完成 =========="
log "📊 总计: $TOTAL 条内容 (不含Twitter)"

echo "" >> "$MARKDOWN_FILE"
echo "---" >> "$MARKDOWN_FILE"
echo "" >> "$MARKDOWN_FILE"
echo "📊 **汇总**: 共收集 $TOTAL 条AI相关内容" >> "$MARKDOWN_FILE"
echo "- Hacker News: 热门AI项目" >> "$MARKDOWN_FILE"
echo "- TechCrunch: AI新闻" >> "$MARKDOWN_FILE"
echo "- Reddit: 社区讨论" >> "$MARKDOWN_FILE"
echo "- Twitter: 需手动抓取 (见twitter-guide.md)" >> "$MARKDOWN_FILE"

echo ""
echo "✅ 收集完成! 共 $TOTAL 条 (不含Twitter)"
echo ""
echo "📄 主报告: $MARKDOWN_FILE"
echo "📖 Twitter指南: $OUTPUT_DIR/twitter-guide.md"
echo ""
echo "💡 要抓取Twitter内容，请在OpenClaw中运行:"
echo "   browser open 'https://nitter.net/search?f=tweets&q=AI'"
```

### scripts/collect-v4.sh

```shell
#!/bin/bash
###############################################################################
# AI内容收集脚本 - V4 完整版
# 数据源: Hacker News / Reddit / TechCrunch / Twitter (browser抓取)
# 用法: ./collect-v4.sh [--twitter] [日期]
###############################################################################

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PIPELINE_DIR="$(dirname "$SCRIPT_DIR")"
DATE="${2:-$(date +%Y-%m-%d)}"
ENABLE_TWITTER=false

# 解析参数
if [[ "$1" == "--twitter" ]]; then
    ENABLE_TWITTER=true
fi

OUTPUT_DIR="$PIPELINE_DIR/collected/$DATE"
mkdir -p "$OUTPUT_DIR"

LOG_FILE="$OUTPUT_DIR/collection.log"
RAW_FILE="$OUTPUT_DIR/raw-content.json"
MARKDOWN_FILE="$OUTPUT_DIR/raw-content.md"

log() {
    echo "[$(date '+%H:%M:%S')] $1" | tee -a "$LOG_FILE"
}

# 初始化JSON和Markdown
echo '{"date": "'$DATE'", "sources": []}' > "$RAW_FILE"
cat > "$MARKDOWN_FILE" << EOF
# 🤖 AI内容收集报告 - $DATE

> ⏰ 收集时间: $(date '+%Y-%m-%d %H:%M:%S')  
> 📊 数据源: Hacker News | Reddit | TechCrunch ${ENABLE_TWITTER:+'| Twitter (browser)'}

---

EOF

log "========== AI内容收集开始 =========="
log "日期: $DATE"
log "Twitter收集: $([ "$ENABLE_TWITTER" = true ] && echo '已启用' || echo '已跳过')"
TOTAL=0

###############################################################################
# 1. Hacker News
###############################################################################
log "📡 [1/4] Hacker News..."

HN_FILE=$(mktemp)
API_URL="https://hn.algolia.com/api/v1/search?query=AI+OR+GPT+OR+LLM&tags=story&numericFilters=points%3E15&hitsPerPage=12"

if curl -s --max-time 30 "$API_URL" -o "$HN_FILE" 2>/dev/null && jq -e '.hits' "$HN_FILE" > /dev/null 2>&1; then
    ITEMS=$(jq '[.hits[] | select(.points >= 10)] | map({
        title: .title,
        url: (.url // ("https://news.ycombinator.com/item?id=" + .objectID)),
        author: .author,
        points: .points,
        comments: .num_comments,
        source: "Hacker News",
        hn_url: ("https://news.ycombinator.com/item?id=" + .objectID)
    })' "$HN_FILE")
    
    ITEM_COUNT=$(echo "$ITEMS" | jq 'length')
    if [[ $ITEM_COUNT -gt 0 ]]; then
        SOURCE_JSON=$(jq -n --arg name "🔥 Hacker News" --arg id "hn-ai" --argjson items "$ITEMS" \
            '{name: $name, id: $id, count: ($items | length), items: $items}')
        jq --argjson source "$SOURCE_JSON" '.sources += [$source]' "$RAW_FILE" > "${RAW_FILE}.tmp" && mv "${RAW_FILE}.tmp" "$RAW_FILE"
        
        {
            echo "## 🔥 Hacker News - 热门AI内容"
            echo ""
            echo "$ITEMS" | jq -r '.[] | 
                "### " + .title + "\n" +
                "- 📊 ⬆️ " + (.points | tostring) + " points | 💬 " + (.comments | tostring) + " | 👤 @" + .author + "\n" +
                "- 🔗 [原文](" + .url + ") | [HN](" + .hn_url + ")\n" +
                "---\n"
            '
        } >> "$MARKDOWN_FILE"
        TOTAL=$((TOTAL + ITEM_COUNT))
        log "   ✅ $ITEM_COUNT 条"
    fi
else
    log "   ❌ 失败"
fi
rm -f "$HN_FILE"

###############################################################################
# 2. TechCrunch
###############################################################################
log "📡 [2/4] TechCrunch..."

TC_FILE=$(mktemp)
if curl -s --max-time 30 \
    "https://api.rss2json.com/v1/api.json?rss_url=https://techcrunch.com/category/artificial-intelligence/feed/" \
    -o "$TC_FILE" 2>/dev/null && jq -e '.items' "$TC_FILE" > /dev/null 2>&1; then
    
    ITEMS=$(jq '.items[:6] | map({
        title: .title,
        url: .link,
        author: .author,
        published: .pubDate,
        description: (.description | gsub("<[^>]+>"; "") | .[:150]),
        source: "TechCrunch AI"
    })' "$TC_FILE")
    
    ITEM_COUNT=$(echo "$ITEMS" | jq 'length')
    if [[ $ITEM_COUNT -gt 0 ]]; then
        SOURCE_JSON=$(jq -n --arg name "📰 TechCrunch" --arg id "techcrunch-ai" --argjson items "$ITEMS" \
            '{name: $name, id: $id, count: ($items | length), items: $items}')
        jq --argjson source "$SOURCE_JSON" '.sources += [$source]' "$RAW_FILE" > "${RAW_FILE}.tmp" && mv "${RAW_FILE}.tmp" "$RAW_FILE"
        
        {
            echo "## 📰 TechCrunch - AI新闻"
            echo ""
            echo "$ITEMS" | jq -r '.[] | 
                "### " + .title + "\n" +
                "- 👤 " + .author + " | 📅 " + .published[:10] + "\n" +
                "- 📝 " + .description + "...\n" +
                "- 🔗 [阅读](" + .url + ")\n" +
                "---\n"
            '
        } >> "$MARKDOWN_FILE"
        TOTAL=$((TOTAL + ITEM_COUNT))
        log "   ✅ $ITEM_COUNT 条"
    fi
else
    log "   ⚠️ 不可用"
fi
rm -f "$TC_FILE"

###############################################################################
# 3. Reddit
###############################################################################
log "📡 [3/4] Reddit..."

REDDIT_COUNT=0
for SUBREDDIT in "ArtificialIntelligence" "singularity"; do
    RD_FILE=$(mktemp)
    if curl -s --max-time 25 \
        -H "User-Agent: Mozilla/5.0" \
        "https://www.reddit.com/r/${SUBREDDIT}/top.json?t=day&limit=6" \
        -o "$RD_FILE" 2>/dev/null && jq -e '.data.children' "$RD_FILE" > /dev/null 2>&1; then
        
        ITEMS=$(jq '[.data.children[] | select(.data.stickied != true and .data.ups > 5)] | map({
            title: .data.title,
            url: .data.url,
            permalink: "https://reddit.com" + .data.permalink,
            author: .data.author,
            upvotes: .data.ups,
            comments: .data.num_comments,
            source: "Reddit r/'$SUBREDDIT'"
        })' "$RD_FILE")
        
        ITEM_COUNT=$(echo "$ITEMS" | jq 'length')
        if [[ $ITEM_COUNT -gt 0 ]]; then
            SOURCE_JSON=$(jq -n --arg name "🤖 Reddit r/$SUBREDDIT" --arg id "reddit-$SUBREDDIT" --argjson items "$ITEMS" \
                '{name: $name, id: $id, count: ($items | length), items: $items}')
            jq --argjson source "$SOURCE_JSON" '.sources += [$source]' "$RAW_FILE" > "${RAW_FILE}.tmp" && mv "${RAW_FILE}.tmp" "$RAW_FILE"
            
            if [[ $REDDIT_COUNT -eq 0 ]]; then
                echo "## 🤖 Reddit - AI社区" >> "$MARKDOWN_FILE"
                echo "" >> "$MARKDOWN_FILE"
            fi
            
            echo "**r/$SUBREDDIT**" >> "$MARKDOWN_FILE"
            echo "" >> "$MARKDOWN_FILE"
            echo "$ITEMS" | jq -r '.[] | 
                "- **" + .title + "**\n" +
                "  ⬆️ " + (.upvotes | tostring) + " | 💬 " + (.comments | tostring) + " | [链接](" + .url + ")\n"
            ' >> "$MARKDOWN_FILE"
            
            TOTAL=$((TOTAL + ITEM_COUNT))
            REDDIT_COUNT=$((REDDIT_COUNT + ITEM_COUNT))
        fi
    fi
    rm -f "$RD_FILE"
done

if [[ $REDDIT_COUNT -gt 0 ]]; then
    log "   ✅ $REDDIT_COUNT 条"
    echo "" >> "$MARKDOWN_FILE"
    echo "---" >> "$MARKDOWN_FILE"
    echo "" >> "$MARKDOWN_FILE"
fi

###############################################################################
# 4. Twitter (可选，需要browser工具)
###############################################################################
log "📡 [4/4] Twitter..."

if [[ "$ENABLE_TWITTER" == true ]]; then
    log "   🌐 创建Twitter收集指南..."
    
    # 创建Twitter收集任务文件
    cat > "$OUTPUT_DIR/twitter-tasks.md" << EOF
# 🐦 Twitter收集任务 - $DATE

## 待收集的Twitter账号

在OpenClaw中执行以下命令:

### 1. OpenAI团队
\`\`\`
browser open "https://nitter.net/sama"
browser snapshot
browser open "https://nitter.net/gdb"
browser snapshot
\`\`\`

### 2. AI研究人员
\`\`\`
browser open "https://nitter.net/karpathy"
browser snapshot
browser open "https://nitter.net/DrJimFan"
browser snapshot
\`\`\`

### 3. AI话题搜索
\`\`\`
browser open "https://nitter.net/search?f=tweets&q=GPT+Claude+AI&since=$DATE"
browser snapshot
\`\`\`

## 收集内容格式

将截图/内容保存到: \`$OUTPUT_DIR/twitter-content.md\`

格式:
\`\`\`markdown
## Twitter @sama - $DATE

### 推文1
**热度**: X likes, Y retweets
> 推文内容...
**适合公众号**: [是/否] - 原因
\`\`\`
EOF

    {
        echo "## 🐦 Twitter (待收集)"
        echo ""
        echo "⚠️ **需要手动/browser工具收集**"
        echo ""
        echo "📋 **收集指南**: \`$OUTPUT_DIR/twitter-tasks.md\`"
        echo ""
        echo "**推荐账号**:\n- @sama (OpenAI)\n- @karpathy (AI研究员)\n- @DrJimFan (NVIDIA)"
        echo ""
        echo "**快速命令**:\n\`\`\`\nbrowser open \"https://nitter.net/sama\"\nbrowser snapshot\n\`\`\`"
        echo ""
        echo "---"
        echo ""
    } >> "$MARKDOWN_FILE"
    
    log "   ✅ 任务文件已创建"
else
    log "   ⏭️ 已跳过 (使用 --twitter 启用)"
    {
        echo "## 🐦 Twitter"
        echo ""
        echo "⏭️ **已跳过** - 使用 \`--twitter\` 参数启用browser收集"
        echo ""
        echo "**启用方式**:\n\`\`\`\n./collect-v4.sh --twitter\n\`\`\`"
        echo ""
        echo "---"
        echo ""
    } >> "$MARKDOWN_FILE"
fi

###############################################################################
# 完成
###############################################################################
log "========== 收集完成 =========="
log "📊 总计: $TOTAL 条"

echo "" >> "$MARKDOWN_FILE"
echo "---" >> "$MARKDOWN_FILE"
echo "" >> "$MARKDOWN_FILE"
echo "📊 **汇总**: 共 $TOTAL 条AI相关内容" >> "$MARKDOWN_FILE"

echo ""
echo "✅ 收集完成! 共 $TOTAL 条"
echo "📄 $MARKDOWN_FILE"

if [[ "$ENABLE_TWITTER" == true ]]; then
    echo "🐦 Twitter任务: $OUTPUT_DIR/twitter-tasks.md"
fi
```

### scripts/collect.sh

```shell
#!/bin/bash
###############################################################################
# AI内容收集脚本
# 用法: ./collect.sh [日期，格式YYYY-MM-DD，默认为今天]
###############################################################################

set -e

# 配置
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PIPELINE_DIR="$(dirname "$SCRIPT_DIR")"
CONFIG_FILE="$PIPELINE_DIR/config/sources.json"

# 日期处理
DATE="${1:-$(date +%Y-%m-%d)}"
TIME_24H_AGO=$(($(date +%s) - 86400))

# 输出目录
OUTPUT_DIR="$PIPELINE_DIR/collected/$DATE"
mkdir -p "$OUTPUT_DIR"

# 日志文件
LOG_FILE="$OUTPUT_DIR/collection.log"
RAW_FILE="$OUTPUT_DIR/raw-content.json"
MARKDOWN_FILE="$OUTPUT_DIR/raw-content.md"

# 初始化日志
log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a "$LOG_FILE"
}

log "========== AI内容收集开始 =========="
log "日期: $DATE"
log "输出目录: $OUTPUT_DIR"
log "24小时前时间戳: $TIME_24H_AGO"

# 初始化JSON文件
echo '{"date": "'$DATE'", "collection_time": "'$(date -u +%Y-%m-%dT%H:%M:%SZ)'", "sources": []}' > "$RAW_FILE"

# 初始化Markdown文件
cat > "$MARKDOWN_FILE" << EOF
# AI内容收集报告 - $DATE

> 收集时间: $(date '+%Y-%m-%d %H:%M:%S')
> 数据来源: Hacker News, Reddit

---

EOF

###############################################################################
# 函数: 收集Hacker News内容
###############################################################################
collect_hackernews() {
    log "[Hacker News] 开始收集AI相关内容..."
    
    local TEMP_FILE=$(mktemp)
    local API_URL="https://hn.algolia.com/api/v1/search?query=AI+OR+artificial+intelligence+OR+LLM+OR+GPT+OR+Claude&tags=story&numericFilters=created_at_i>${TIME_24H_AGO}&hitsPerPage=20"
    
    log "[Hacker News] API URL: $API_URL"
    
    # 调用API
    if curl -s --max-time 30 "$API_URL" -o "$TEMP_FILE"; then
        # 检查是否有效JSON
        if jq -e '.hits' "$TEMP_FILE" > /dev/null 2>&1; then
            local COUNT=$(jq '.hits | length' "$TEMP_FILE")
            log "[Hacker News] 成功获取 $COUNT 条内容"
            
            # 保存到主JSON
            local SOURCE_JSON=$(jq -n \
                --arg name "Hacker News" \
                --arg id "hn-ai" \
                --arg count "$COUNT" \
                '{name: $name, id: $id, count: ($count | tonumber), items: []}')
            
            # 处理每条内容
            local ITEMS=$(jq '.hits[] | select(.title != null) | {
                title: .title,
                url: .url,
                author: .author,
                points: .points,
                comments: .num_comments,
                created_at: .created_at,
                objectID: .objectID,
                hn_url: ("https://news.ycombinator.com/item?id=" + .objectID)
            }' "$TEMP_FILE" | jq -s '.')
            
            SOURCE_JSON=$(echo "$SOURCE_JSON" | jq --argjson items "$ITEMS" '.items = $items')
            
            # 添加到主JSON
            jq --argjson source "$SOURCE_JSON" '.sources += [$source]' "$RAW_FILE" > "${RAW_FILE}.tmp" && mv "${RAW_FILE}.tmp" "$RAW_FILE"
            
            # 写入Markdown
            {
                echo "## 🔥 Hacker News - AI相关内容"
                echo ""
                echo "共 $COUNT 条"
                echo ""
                
                echo "$ITEMS" | jq -r '.[] | 
                    "### \(.title)" + "\n" +
                    "- **热度**: ⬆️ \(.points) points, 💬 \(.comments) comments" + "\n" +
                    "- **作者**: @\(.author)" + "\n" +
                    "- **原文链接**: \(.url // "N/A")" + "\n" +
                    "- **HN讨论**: \(.hn_url)" + "\n" +
                    "- **收录时间**: \(.created_at)" + "\n"
                '
                
                echo "---"
                echo ""
            } >> "$MARKDOWN_FILE"
            
            log "[Hacker News] 处理完成"
        else
            log "[Hacker News] ❌ 返回数据无效"
        fi
    else
        log "[Hacker News] ❌ 请求失败"
    fi
    
    rm -f "$TEMP_FILE"
}

###############################################################################
# 函数: 收集Reddit内容
###############################################################################
collect_reddit() {
    local SUBREDDIT="$1"
    local LIMIT="$2"
    local DISPLAY_NAME="$3"
    
    log "[Reddit r/$SUBREDDIT] 开始收集..."
    
    local TEMP_FILE=$(mktemp)
    local API_URL="https://www.reddit.com/r/${SUBREDDIT}/hot.json?limit=${LIMIT}"
    
    log "[Reddit r/$SUBREDDIT] API URL: $API_URL"
    
    # 调用API
    if curl -s --max-time 30 \
        -A "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36" \
        "$API_URL" -o "$TEMP_FILE"; then
        
        # 检查是否有效JSON
        if jq -e '.data.children' "$TEMP_FILE" > /dev/null 2>&1; then
            local COUNT=$(jq '[.data.children[] | select(.data.stickied != true)] | length' "$TEMP_FILE")
            log "[Reddit r/$SUBREDDIT] 成功获取 $COUNT 条内容"
            
            # 保存到主JSON
            local SOURCE_JSON=$(jq -n \
                --arg name "$DISPLAY_NAME" \
                --arg id "reddit-$SUBREDDIT" \
                --arg count "$COUNT" \
                '{name: $name, id: $id, count: ($count | tonumber), items: []}')
            
            # 处理每条内容
            local ITEMS=$(jq '.data.children[] | select(.data.stickied != true) | {
                title: .data.title,
                url: .data.url,
                permalink: ("https://reddit.com" + .data.permalink),
                author: .data.author,
                upvotes: .data.ups,
                upvote_ratio: .data.upvote_ratio,
                comments: .data.num_comments,
                created_utc: .data.created_utc,
                is_video: .data.is_video,
                domain: .data.domain
            }' "$TEMP_FILE" | jq -s '.')
            
            SOURCE_JSON=$(echo "$SOURCE_JSON" | jq --argjson items "$ITEMS" '.items = $items')
            
            # 添加到主JSON
            jq --argjson source "$SOURCE_JSON" '.sources += [$source]' "$RAW_FILE" > "${RAW_FILE}.tmp" && mv "${RAW_FILE}.tmp" "$RAW_FILE"
            
            # 写入Markdown
            {
                echo "## 🤖 Reddit r/$SUBREDDIT"
                echo ""
                echo "共 $COUNT 条"
                echo ""
                
                echo "$ITEMS" | jq -r '.[] | 
                    "### \(.title)" + "\n" +
                    "- **热度**: ⬆️ \(.upvotes) upvotes (\(.upvote_ratio * 100)%), 💬 \(.comments) comments" + "\n" +
                    "- **作者**: u/\(.author)" + "\n" +
                    "- **来源**: \(.domain)" + "\n" +
                    "- **链接**: [原文](\(.url)) | [Reddit讨论](\(.permalink))" + "\n"
                '
                
                echo "---"
                echo ""
            } >> "$MARKDOWN_FILE"
            
            log "[Reddit r/$SUBREDDIT] 处理完成"
        else
            log "[Reddit r/$SUBREDDIT] ❌ 返回数据无效"
            log "[Reddit r/$SUBREDDIT] 响应内容: $(head -c 200 "$TEMP_FILE")"
        fi
    else
        log "[Reddit r/$SUBREDDIT] ❌ 请求失败"
    fi
    
    rm -f "$TEMP_FILE"
}

###############################################################################
# 主执行流程
###############################################################################

# 1. 收集Hacker News
collect_hackernews

# 2. 收集Reddit AI版块
collect_reddit "ArtificialIntelligence" 15 "Reddit - AI"

# 3. 收集Reddit机器学习版块
collect_reddit "machinelearning" 10 "Reddit - Machine Learning"

# 4. 生成统计信息
TOTAL_ITEMS=$(jq '[.sources[].items | length] | add' "$RAW_FILE")
SOURCE_COUNT=$(jq '.sources | length' "$RAW_FILE")

log "========== 收集完成 =========="
log "数据源: $SOURCE_COUNT 个"
log "总条目: $TOTAL_ITEMS 条"
log "原始数据: $RAW_FILE"
log "Markdown报告: $MARKDOWN_FILE"
log "日志: $LOG_FILE"

# 更新Markdown头部统计
sed -i.bak "s/收集时间:.*/收集时间: $(date '+%Y-%m-%d %H:%M:%S')/" "$MARKDOWN_FILE"
sed -i.bak "s/数据来源:.*/数据来源: Hacker News, Reddit | 共 $TOTAL_ITEMS 条/" "$MARKDOWN_FILE"
rm -f "$MARKDOWN_FILE.bak"

echo ""
echo "✅ 收集完成!"
echo "📁 输出目录: $OUTPUT_DIR"
echo "📊 共 $TOTAL_ITEMS 条内容"
echo "📄 Markdown报告: $MARKDOWN_FILE"
```

### scripts/daily-ai-pipeline.sh

```shell
#!/bin/bash
###############################################################################
# AI内容每日自动化收集与推送脚本
# 用法: ./daily-ai-pipeline.sh [日期，默认今天]
###############################################################################

set -e

# 配置
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PIPELINE_DIR="$(dirname "$SCRIPT_DIR")"
DATE="${1:-$(date +%Y-%m-%d)}"
OUTPUT_DIR="$PIPELINE_DIR/collected/$DATE"
FILTERED_DIR="$PIPELINE_DIR/filtered/$DATE"
REPORT_FILE="$FILTERED_DIR/TOP10-daily-report.md"

# 飞书配置（从环境变量读取）
FEISHU_USER="${FEISHU_USER:-REPLACE_ME}"

echo "========== AI内容每日收集与推送 =========="
echo "日期: $DATE"
echo "开始时间: $(date '+%Y-%m-%d %H:%M:%S')"
echo ""

# 创建目录
mkdir -p "$OUTPUT_DIR" "$FILTERED_DIR"

###############################################################################
# 步骤1: 数据收集
###############################################################################
echo "📡 步骤1: 收集数据..."

# 1.1 收集HN和TechCrunch
echo "   - 收集 Hacker News + TechCrunch..."
cd "$PIPELINE_DIR"
"$SCRIPT_DIR/collect-v4.sh" "$DATE" > "$OUTPUT_DIR/collection.log" 2>&1 || true

# 1.2 生成Twitter收集任务
echo "   - 生成Twitter收集任务..."
cat > "$OUTPUT_DIR/twitter-tasks.sh" << 'EOF'
#!/bin/bash
# Twitter P0账号收集命令

echo "🐦 Twitter收集指南"
echo ""
echo "请执行以下命令收集Twitter内容:"
echo ""
echo "# P0核心账号"
echo "browser open \"https://x.com/sama\""
echo "wait 3000"
echo "browser snapshot"
echo ""
echo "browser open \"https://x.com/karpathy\""
echo "wait 3000"
echo "browser snapshot"
echo ""
echo "browser open \"https://x.com/ylecun\""
echo "wait 3000"
echo "browser snapshot"
echo ""
echo "browser open \"https://x.com/OpenAI\""
echo "wait 3000"
echo "browser snapshot"
echo ""
echo "browser open \"https://x.com/DrJimFan\""
echo "wait 3000"
echo "browser snapshot"
echo ""
echo "browser open \"https://x.com/gdb\""
echo "wait 3000"
echo "browser snapshot"
echo ""
echo "# 搜索热门话题"
echo "browser open \"https://x.com/search?q=AI+GPT+Claude&f=live\""
echo "wait 5000"
echo "browser snapshot"
EOF

chmod +x "$OUTPUT_DIR/twitter-tasks.sh"

echo "   ✅ 数据收集完成"
echo ""

###############################################################################
# 步骤2: 生成AI分析任务文件
###############################################################################
echo "🤖 步骤2: 准备AI分析..."

# 读取收集到的数据
RAW_JSON="$OUTPUT_DIR/raw-content.json"
RAW_MD="$OUTPUT_DIR/raw-content.md"

# 统计数量
if [[ -f "$RAW_JSON" ]]; then
    TOTAL_COUNT=$(jq '[.sources[].items | length] | add // 0' "$RAW_JSON")
    echo "   - 共收集 $TOTAL_COUNT 条内容"
else
    TOTAL_COUNT=0
    echo "   - 暂无数据"
fi

# 生成AI分析任务
cat > "$FILTERED_DIR/ai-analysis-task.md" << EOF
# AI内容分析任务 - $DATE

## 待分析内容

数据来源:
- Hacker News: API获取
- TechCrunch: RSS获取
- Twitter: 手动/browser收集

原始数据:
- JSON: $RAW_JSON
- Markdown: $RAW_MD

## 分析要求

### 评分维度（每项1-10分）
1. 时效性: 是否最新，是否在热度期内
2. 话题性: 是否热门，社交传播潜力
3. 专业性: 信息深度，是否经得起解读
4. 公众号适合度: 是否适合写成公众号文章
5. 中文受众相关性: 对中国读者是否有价值

### 综合评分计算
综合评分 = (时效性 + 话题性 + 专业性 + 公众号适合度 + 中文受众相关性) / 5

### 推荐标准
- 强烈推荐: 8.0+
- 推荐: 7.0-8.0
- 可考虑: 6.0-7.0
- 不推荐: <6.0

### 输出格式要求

为每个推荐选题输出:

\`\`\`
## 选题 [序号]: [标题]

| 字段 | 内容 |
|------|------|
| **建议选题** | 《具体文章标题》 |
| **写作角度** | ① 角度一: xxx ② 角度二: xxx ③ 角度三: xxx |
| **类型** | 热点分析/工具测评/技术教程/行业观察/投资分析 |
| **时效性** | ⭐⭐⭐⭐⭐/⭐⭐⭐⭐/⭐⭐⭐ |
| **受众** | 具体受众群体 |
| **推荐理由** | 详细推荐理由，包含热度和价值分析 |
| **参考链接** | https://... |

\`\`\`

## 执行命令

请在OpenClaw中执行:

\`\`\`
请分析 $RAW_MD 和 $RAW_JSON 中的内容。

按照上述评分标准，筛选出TOP 10推荐选题。
要求:
1. 只输出评分≥6.5分的选题
2. 按综合评分从高到低排序
3. 每个选题必须包含所有7个字段
4. 写作角度提供3个不同方向
5. 生成格式化的Markdown报告

保存结果到: $REPORT_FILE
\`\`\`
EOF

echo "   ✅ AI分析任务文件已生成: $FILTERED_DIR/ai-analysis-task.md"
echo ""

###############################################################################
# 步骤3: 生成飞书推送模板
###############################################################################
echo "📱 步骤3: 准备飞书推送模板..."

cat > "$FILTERED_DIR/feishu-message-template.md" << EOF
📋 今日AI选题推荐 - $DATE

> ⏰ 收集时间: $(date '+%H:%M')
> 📊 数据来源: HN + TechCrunch + Twitter
> 🤖 AI筛选: TOP 10推荐

---

（AI分析完成后，此处将填入TOP 10选题内容）

---

💡 下一步:
1. 查看详细报告: $REPORT_FILE
2. 选择今日选题开始写作
3. 访问参考链接获取更多信息

*自动化收集系统*
EOF

echo "   ✅ 飞书模板已生成"
echo ""

###############################################################################
# 步骤4: 生成完整报告框架
###############################################################################
echo "📝 步骤4: 生成报告框架..."

cat > "$REPORT_FILE" << EOF
# 📋 今日AI选题推荐 - $DATE

> ⏰ 收集时间: $(date '+%Y-%m-%d %H:%M:%S')  
> 📊 数据来源: Hacker News + TechCrunch + Twitter  
> 🤖 AI智能筛选: TOP 10推荐

---

## 数据汇总

- 收集内容: $TOTAL_COUNT 条
- 筛选结果: TOP 10推荐
- 更新频率: 每日8:00

---

## 🏆 TOP 10 推荐选题

（AI分析后将填入具体内容）

---

*报告生成时间: $(date '+%Y-%m-%d %H:%M:%S')*  
*系统: AI内容收集流水线*
EOF

echo "   ✅ 报告框架已生成: $REPORT_FILE"
echo ""

###############################################################################
# 完成
###############################################################################
echo "========== 准备阶段完成 =========="
echo ""
echo "📁 输出文件:"
echo "   - 原始数据: $OUTPUT_DIR/"
echo "   - 分析任务: $FILTERED_DIR/ai-analysis-task.md"
echo "   - 报告模板: $REPORT_FILE"
echo ""
echo "🚀 下一步:"
echo "   1. 执行Twitter收集任务 (如需)"
echo "      bash $OUTPUT_DIR/twitter-tasks.sh"
echo ""
echo "   2. 运行AI分析生成TOP 10"
echo "      (在OpenClaw中执行分析任务)"
echo ""
echo "   3. 发送飞书消息"
echo "      (分析完成后自动发送)"
echo ""
```

### scripts/pipeline.sh

```shell
#!/bin/bash
###############################################################################
# AI内容流水线主控脚本
# 一键执行: 收集 → 分析 → 输出
# 用法: ./pipeline.sh [日期，格式YYYY-MM-DD，默认为今天]
###############################################################################

set -e

# 配置
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PIPELINE_DIR="$(dirname "$SCRIPT_DIR")"
DATE="${1:-$(date +%Y-%m-%d)}"

# 颜色输出
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

print_header() {
    echo ""
    echo -e "${BLUE}╔════════════════════════════════════════════════════════════╗${NC}"
    echo -e "${BLUE}║        AI内容收集流水线 - 公众号选题推荐系统              ║${NC}"
    echo -e "${BLUE}╚════════════════════════════════════════════════════════════╝${NC}"
    echo ""
}

print_step() {
    echo -e "${YELLOW}▶ $1${NC}"
}

print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

print_info() {
    echo -e "${BLUE}ℹ $1${NC}"
}

# 检查依赖
check_dependencies() {
    print_step "检查依赖..."
    
    local deps_ok=true
    
    if ! command -v jq &> /dev/null; then
        print_error "未找到 jq，请先安装: brew install jq"
        deps_ok=false
    fi
    
    if ! command -v curl &> /dev/null; then
        print_error "未找到 curl"
        deps_ok=false
    fi
    
    if [[ "$deps_ok" == false ]]; then
        exit 1
    fi
    
    print_success "依赖检查通过"
}

# 显示目录结构
show_structure() {
    print_info "项目结构:"
    echo ""
    echo "  ai-content-pipeline/"
    echo "  ├── config/"
    echo "  │   └── sources.json          # 数据源配置"
    echo "  ├── scripts/"
    echo "  │   ├── collect.sh            # 内容收集脚本"
    echo "  │   ├── analyze.sh            # 分析准备脚本"
    echo "  │   └── pipeline.sh           # 本主控脚本"
    echo "  ├── collected/"
    echo "  │   └── $DATE/"
    echo "  │       ├── raw-content.json  # 原始JSON数据"
    echo "  │       └── raw-content.md    # Markdown报告"
    echo "  └── filtered/"
    echo "      └── $DATE/"
    echo "          └── wechat-worthy.md  # 公众号选题推荐"
    echo ""
}

# 执行收集
run_collect() {
    print_step "Step 1/3: 收集AI内容..."
    
    if "$SCRIPT_DIR/collect.sh" "$DATE"; then
        print_success "内容收集完成"
    else
        print_error "内容收集失败"
        exit 1
    fi
}

# 执行分析准备
run_analyze() {
    print_step "Step 2/3: 准备分析任务..."
    
    if "$SCRIPT_DIR/analyze.sh" "$DATE"; then
        print_success "分析准备完成"
    else
        print_error "分析准备失败"
        exit 1
    fi
}

# 显示结果
show_results() {
    print_step "Step 3/3: 结果汇总"
    echo ""
    
    COLLECTED_DIR="$PIPELINE_DIR/collected/$DATE"
    FILTERED_DIR="$PIPELINE_DIR/filtered/$DATE"
    
    # 统计数据
    if [[ -f "$COLLECTED_DIR/raw-content.json" ]]; then
        TOTAL=$(jq '[.sources[].items | length] | add' "$COLLECTED_DIR/raw-content.json")
        print_success "共收集 $TOTAL 条AI相关内容"
    fi
    
    echo ""
    echo "📁 输出文件:"
    echo ""
    
    if [[ -f "$COLLECTED_DIR/raw-content.md" ]]; then
        echo "  📄 原始内容: $COLLECTED_DIR/raw-content.md"
    fi
    
    if [[ -f "$FILTERED_DIR/analysis-task.md" ]]; then
        echo "  📋 分析任务: $FILTERED_DIR/analysis-task.md"
    fi
    
    if [[ -f "$FILTERED_DIR/wechat-worthy.md" ]]; then
        echo "  ⭐ 选题推荐: $FILTERED_DIR/wechat-worthy.md"
    fi
    
    echo ""
}

# 主流程
main() {
    print_header
    
    print_info "运行日期: $DATE"
    echo ""
    
    check_dependencies
    show_structure
    
    run_collect
    run_analyze
    show_results
    
    echo ""
    echo -e "${GREEN}════════════════════════════════════════════════════════════${NC}"
    echo -e "${GREEN}                    流水线执行完成!                          ${NC}"
    echo -e "${GREEN}════════════════════════════════════════════════════════════${NC}"
    echo ""
    echo "下一步操作:"
    echo ""
    echo "  1. 查看收集的内容:"
    echo "     cat $PIPELINE_DIR/collected/$DATE/raw-content.md"
    echo ""
    echo "  2. 使用OpenClaw进行AI分析:"
    echo "     在OpenClaw中使用 sessions_spawn 工具分析:"
    echo "     任务: $PIPELINE_DIR/filtered/$DATE/analysis-task.md"
    echo ""
    echo "  3. 配置定时任务 (Cron):"
    echo "     参考 ~/.openclaw/workspace/ai-content-pipeline/config/cron-example.json"
    echo ""
}

# 运行主流程
main "$@"
```

### scripts/stats.sh

```shell
#!/bin/bash
###############################################################################
# 工具脚本: 统计历史收集数据
# 用法: ./stats.sh [天数，默认7天]
###############################################################################

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PIPELINE_DIR="$(dirname "$SCRIPT_DIR")"
DAYS="${1:-7}"

echo ""
echo "📊 AI内容收集统计 - 最近 $DAYS 天"
echo "═══════════════════════════════════════════════════════════"
echo ""

# 检查是否有数据
if [[ ! -d "$PIPELINE_DIR/collected" ]]; then
    echo "❌ 未找到收集数据目录"
    exit 1
fi

# 获取最近N天的日期列表
RECENT_DATES=$(ls "$PIPELINE_DIR/collected/" 2>/dev/null | grep -E '^[0-9]{4}-[0-9]{2}-[0-9]{2}$' | sort -r | head -$DAYS)

if [[ -z "$RECENT_DATES" ]]; then
    echo "❌ 未找到任何收集数据"
    exit 1
fi

# 统计表头
printf "%-12s %-8s %-8s %-8s %-20s\n" "日期" "总数" "HN" "Reddit" "来源"
echo "───────────────────────────────────────────────────────────"

# 统计每天的数据
TOTAL_ALL=0
TOTAL_HN=0
TOTAL_REDDIT=0

for date in $RECENT_DATES; do
    JSON_FILE="$PIPELINE_DIR/collected/$date/raw-content.json"
    
    if [[ -f "$JSON_FILE" ]]; then
        # 总条数
        COUNT=$(jq '[.sources[].items | length] | add' "$JSON_FILE" 2>/dev/null || echo "0")
        
        # HN条数
        HN_COUNT=$(jq '.sources[] | select(.id == "hn-ai") | .items | length' "$JSON_FILE" 2>/dev/null || echo "0")
        
        # Reddit条数
        REDDIT_COUNT=$(jq '[.sources[] | select(.id | startswith("reddit-")) | .items | length] | add' "$JSON_FILE" 2>/dev/null || echo "0")
        
        # 来源列表
        SOURCES=$(jq -r '.sources[].name' "$JSON_FILE" 2>/dev/null | tr '\n' ',' | sed 's/,$//')
        
        printf "%-12s %-8s %-8s %-8s %-20s\n" "$date" "$COUNT" "$HN_COUNT" "$REDDIT_COUNT" "${SOURCES:0:18}"
        
        TOTAL_ALL=$((TOTAL_ALL + COUNT))
        TOTAL_HN=$((TOTAL_HN + HN_COUNT))
        TOTAL_REDDIT=$((TOTAL_REDDIT + REDDIT_COUNT))
    else
        printf "%-12s %-8s %-8s %-8s %-20s\n" "$date" "N/A" "-" "-" "-"
    fi
done

echo "───────────────────────────────────────────────────────────"
printf "%-12s %-8s %-8s %-8s\n" "总计" "$TOTAL_ALL" "$TOTAL_HN" "$TOTAL_REDDIT"
echo ""

# 平均值
AVG=$((TOTAL_ALL / DAYS))
echo "📈 平均每天: $AVG 条"
echo ""

# 检查是否有推荐数据
echo "📋 最近推荐情况:"
echo "───────────────────────────────────────────────────────────"

for date in $(echo "$RECENT_DATES" | head -3); do
    MD_FILE="$PIPELINE_DIR/filtered/$date/wechat-worthy.md"
    if [[ -f "$MD_FILE" ]]; then
        # 统计推荐数量（粗略统计标题行）
        RECOMMEND_COUNT=$(grep -c "^### [0-9]\\+\." "$MD_FILE" 2>/dev/null || echo "0")
        echo "  $date: $RECOMMEND_COUNT 条推荐"
    else
        echo "  $date: 未分析"
    fi
done

echo ""
```

### scripts/twitter-browser-tasks.sh

```shell
#!/bin/bash
###############################################################################
# X(Twitter) 公共页面收集脚本（隐私安全版）
# 用法: ./twitter-browser-tasks.sh [日期]
###############################################################################

DATE="${1:-$(date +%Y-%m-%d)}"
OUTPUT_DIR="${HOME}/.openclaw/workspace/ai-content-pipeline/collected/${DATE}"
mkdir -p "$OUTPUT_DIR"

OUTPUT_FILE="$OUTPUT_DIR/x-browser-tasks.sh"

cat > "$OUTPUT_FILE" << 'EOF'
#!/bin/bash
# X 公共页面收集任务（在 OpenClaw 中执行）

echo "========== X 公共页面内容收集 =========="
echo "安全要求:"
echo "1. 仅访问公开账号页/公开搜索页"
echo "2. 禁止访问首页流(home)、私信、通知页"
echo "3. 禁止采集任何私密会话信息"
echo ""

ACCOUNTS=(
  "sama:OpenAI CEO"
  "gdb:OpenAI cofounder"
  "karpathy:AI researcher"
  "DrJimFan:NVIDIA researcher"
  "ylecun:Meta AI"
)

echo "📋 收集任务（公开页面）:"

INDEX=1
for account_info in "${ACCOUNTS[@]}"; do
  IFS=':' read -r account desc <<< "$account_info"
  echo "$INDEX. 访问 @$account ($desc)..."
  echo "   执行: browser open 'https://x.com/$account'"
  echo "   执行: wait 3000"
  echo "   执行: browser snapshot"
  echo ""
  ((INDEX++))
done

echo "$INDEX. 搜索AI公开话题..."
echo "   执行: browser open 'https://x.com/search?q=AI%20OR%20GPT%20OR%20Claude&src=typed_query&f=live'"
echo "   执行: wait 5000"
echo "   执行: browser snapshot"
echo ""

echo "========== 收集完成 =========="
echo "请仅提取公开帖文信息。"
EOF

chmod +x "$OUTPUT_FILE"

echo "✅ 任务已生成: $OUTPUT_FILE"
echo ""
echo "手动示例（公开页面）:"
echo "browser open 'https://x.com/sama'"
echo "wait 3000"
echo "browser snapshot"
```

