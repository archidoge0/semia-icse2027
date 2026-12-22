---
name: lifelog
description: |
  生活记录自动化系统。自动识别消息中的日期（今天/昨天/前天/具体日期），记录到 Notion 对应日期，支持补录标记。
  适用于：(1) 用户分享日常生活点滴时自动记录；(2) 定时自动汇总分析并填充情绪、事件、位置、人员字段
---

# LifeLog 生活记录系统

自动将用户的日常生活记录到 Notion，支持智能日期识别和自动汇总分析。

## 核心功能

1. **实时记录** - 用户分享生活点滴时自动记录到 Notion
2. **智能日期识别** - 自动识别"昨天"、"前天"等日期，记录到对应日期
3. **补录标记** - 非当天记录的内容会标记为"🔁补录"
4. **自动汇总** - 每天凌晨自动运行 LLM 分析，生成情绪状态、主要事件、位置、人员

## Notion 数据库要求

创建 Notion Database，需包含以下字段（全部为 rich_text 类型）：

| 字段名 | 类型 | 说明 |
|--------|------|------|
| 日期 | title | 日期，如 2026-02-22 |
| 原文 | rich_text | 原始记录内容 |
| 情绪状态 | rich_text | LLM 分析后的情绪描述 |
| 主要事件 | rich_text | LLM 分析后的事件描述 |
| 位置 | rich_text | 地点列表 |
| 人员 | rich_text | 涉及的人员 |

## 脚本说明

### 1. lifelog-append.sh

实时记录脚本，接收用户消息内容：

```bash
# 基本用法
bash lifelog-append.sh "今天早上吃了油条"

# 识别昨天
bash lifelog-append.sh "昨天去超市买菜了"

# 识别前天
bash lifelog-append.sh "前天和朋友吃饭了"
```

**支持的日期表达**：
- 今天/今日/今儿 → 当天
- 昨天/昨日/昨儿 → 前一天
- 前天 → 前两天
- 明天/明儿 → 后一天
- 后天 → 后两天
- 具体日期：2026-02-22、2月22日

### 2. lifelog-daily-summary-v5.sh

拉取指定日期的原文，用于 LLM 分析：

```bash
# 拉取昨天
bash lifelog-daily-summary-v5.sh

# 拉取指定日期
bash lifelog-daily-summary-v5.sh 2026-02-22
```

输出格式：
```
PAGE_ID=xxx
---原文开始---
原文内容
---原文结束---
```

### 3. lifelog-update.sh

将 LLM 分析结果写回 Notion：

```bash
bash lifelog-update.sh "<page_id>" "<情绪状态>" "<主要事件>" "<位置>" "<人员>"
```

## 配置步骤

1. 创建 Notion Integration 并获取 API Key
2. 创建 Database 并共享给 Integration
3. 获取 Database ID（URL 中提取）
4. 修改脚本中的 `NOTION_KEY` 和 `DATABASE_ID`

## 定时任务（可选）

每天凌晨 5 点自动汇总昨天数据：

```bash
openclaw cron add \
  --name "LifeLog-每日汇总" \
  --cron "0 5 * * *" \
  --tz "Asia/Shanghai" \
  --session isolated \
  --message "运行 LifeLog 每日汇总" \
  --delivery-mode announce \
  --channel qqbot \
  --to "<用户ID>"
```

## 工作流

1. 用户发送生活记录 → 调用 `lifelog-append.sh` → 写入 Notion
2. 定时任务触发 → 调用 `lifelog-daily-summary-v5.sh` → 拉取原文
3. LLM 分析原文 → 调用 `lifelog-update.sh` → 填充分析字段

## [Additional Markdown]

### CONFIG_EXAMPLE.md

# 配置示例

将 `scripts/` 目录下的脚本中的占位符替换为你的实际配置：

```bash
# ===== 配置区域 =====
NOTION_KEY="你的Notion_API_Key"
DATABASE_ID="你的Database_ID"
# ====================
```

## 获取步骤

### 1. 创建 Notion Integration
1. 访问 https://www.notion.so/my-integrations
2. 点击 **New integration**
3. 填写名称（如 "LifeLog"）
4. 复制生成的 **Internal Integration Token**

### 2. 创建 Database
1. 在 Notion 中创建新 Database
2. 添加以下字段（全部为 rich_text 类型）：
   - 日期（title）
   - 原文
   - 情绪状态
   - 主要事件
   - 位置
   - 人员
3. 点击 Database 右上角的 **...** → **Connect to** → 选择你的 Integration

### 3. 获取 Database ID
- URL 中提取：`https://notion.so/{workspace}/{database_id}?v=...`
- database_id 是 32 位字符串（带 `-`）

### README.md

# LifeLog 生活记录系统

自动将日常生活记录到 Notion，支持智能日期识别和自动汇总分析。

## 功能特点

- 🤖 **智能日期识别** - 自动识别"昨天"、"前天"等日期，记录到对应日期
- 🔁 **补录标记** - 非当天记录的内容会标记为"🔁补录"
- 📝 **实时记录** - 随时记录生活点滴，自动保存到 Notion
- 🌙 **自动汇总** - 每天凌晨自动运行 LLM 分析，生成情绪状态、主要事件、位置、人员

## 快速开始

### 1. 安装

通过 ClawHub 安装：
```bash
clawhub install lifelog
```

或手动下载：
```bash
git clone https://github.com/421zuoduan/lifelog.git
```

### 2. 配置 Notion

1. **创建 Integration**
   - 访问 https://www.notion.so/my-integrations
   - 点击 **New integration**
   - 复制 Token

2. **创建 Database**
   - 新建 Database，添加字段（全部 rich_text 类型）：
     - 日期（title）
     - 原文
     - 情绪状态
     - 主要事件
     - 位置
     - 人员
   - 右上角 **...** → **Connect to** → 选择你的 Integration

3. **获取 Database ID**
   - URL 中提取：`notion.so/{workspace}/{database_id}?v=...`

4. **修改脚本配置**
   - 编辑 `scripts/` 下的脚本，替换：
     ```bash
     NOTION_KEY="你的Token"
     DATABASE_ID="你的Database_ID"
     ```

### 3. 使用

```bash
# 记录今天的事情
bash scripts/lifelog-append.sh "今天早上吃了油条"

# 记录昨天的事情（自动识别日期）
bash scripts/lifelog-append.sh "昨天去超市买菜了"

# 记录前天的事情
bash scripts/lifelog-append.sh "前天和朋友吃饭了"
```

### 4. 设置定时汇总（可选）

```bash
openclaw cron add \
  --name "LifeLog-每日汇总" \
  --cron "0 5 * * *" \
  --tz "Asia/Shanghai" \
  --session isolated \
  --message "运行 LifeLog 每日汇总"
```

## 脚本说明

| 脚本 | 功能 |
|------|------|
| `lifelog-append.sh` | 实时记录用户消息 |
| `lifelog-daily-summary-v5.sh` | 拉取指定日期原文 |
| `lifelog-update.sh` | 写回分析结果 |

## 支持的日期表达

- 今天/今日/今儿 → 当天
- 昨天/昨日/昨儿 → 前一天
- 前天 → 前两天
- 明天/明儿 → 后一天
- 后天 → 后两天
- 具体日期：2026-02-22、2月22日

## ClawHub

本技能已发布到 ClawHub：https://clawhub.com/s/lifelog

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "421zuoduan",
  "slug": "lifelog",
  "displayName": "LifeLog 生活记录系统",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771866842589,
    "commit": "https://github.com/openclaw/skills/commit/afde9b68bdc4c71bd4aa4a9ddebcc6c0ec4d8ed2"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771865287231,
      "commit": "https://github.com/openclaw/skills/commit/b99bd7f2980c06dff8e35f035d49d440500f4440"
    }
  ]
}
```

### scripts/lifelog-append.sh

```shell
#!/bin/bash
# LifeLog Recorder - 实时记录单条消息到 Notion（只记录日常生活）
# 使用前请配置下方的 NOTION_KEY 和 DATABASE_ID

# ===== 配置区域 =====
# 请替换为你的 Notion API Key (Integration Token)
NOTION_KEY="YOUR_NOTION_API_KEY"
# 请替换为你的 Notion Database ID
DATABASE_ID="YOUR_DATABASE_ID"
# ====================

API_VERSION="2022-06-28"

# 参数：消息内容
CONTENT="$1"

# 智能解析消息中的日期
parse_date_from_content() {
    local content="$1"
    local today=$(date +%Y-%m-%d)
    
    # 今天
    if echo "$content" | grep -qE "^(今天|今日|今儿)"; then
        echo "$today"
        return
    fi
    
    # 昨天
    if echo "$content" | grep -qE "^(昨天|昨日|昨儿)"; then
        date -d "yesterday" +%Y-%m-%d
        return
    fi
    
    # 前天
    if echo "$content" | grep -qE "^(前天)"; then
        date -d "2 days ago" +%Y-%m-%d
        return
    fi
    
    # 明天
    if echo "$content" | grep -qE "^(明天|明日|明儿)"; then
        date -d "tomorrow" +%Y-%m-%d
        return
    fi
    
    # 后天
    if echo "$content" | grep -qE "^(后天)"; then
        date -d "2 days" +%Y-%m-%d
        return
    fi
    
    # 具体日期格式：2026-02-22, 2026年2月22日, 2月22日, 02-22
    if echo "$content" | grep -qE "[0-9]{4}-[0-9]{1,2}-[0-9]{1,2}"; then
        echo "$content" | grep -oE "[0-9]{4}-[0-9]{1,2}-[0-9]{1,2}" | head -1
        return
    fi
    
    if echo "$content" | grep -qE "[0-9]{1,2}月[0-9]{1,2}日"; then
        local month=$(echo "$content" | grep -oE "[0-9]{1,2}月[0-9]{1,2}日" | head -1 | grep -oE "[0-9]{1,2}")
        local day=$(echo "$content" | grep -oE "[0-9]{1,2}日" | head -1 | grep -oE "[0-9]{1,2}")
        local year=$(date +%Y)
        echo "$year-$(printf "%02d" $month)-$(printf "%02d" $day)"
        return
    fi
    
    # 没识别到，返回今天
    echo "$today"
}

# 解析目标日期
TARGET_DATE=$(parse_date_from_content "$CONTENT")
TODAY=$(date +%Y-%m-%d)

# 判断是否为补录（说的日期不是今天）
IS_BACKDATE=false
if [ "$TARGET_DATE" != "$TODAY" ]; then
    IS_BACKDATE=true
fi

echo "📅 识别到日期: $TARGET_DATE (今天: $TODAY, 补录: $IS_BACKDATE)"

# 时间戳：补录的会带 🔁 标记
if [ "$IS_BACKDATE" = true ]; then
    TIMESTAMP=$(date "+📅 %Y-%m-%d %H:%M 🔁补录")
else
    TIMESTAMP=$(date "+📅 %Y-%m-%d %H:%M")
fi

if [ -z "$CONTENT" ]; then
    echo "❌ 消息内容不能为空"
    exit 1
fi

# 检查是否为纯工作指令（不记录）
# 注意：包含感想、吐槽、心情的内容即使提到工作也应该记录
is_work_content() {
    local content="$1"
    # 只过滤纯粹的工作指令，不过滤带有生活感想的内容
    # 如果同时包含情绪/感受词汇，则不算纯工作内容
    local emotion_keywords="觉得|感觉|累|烦|开心|有趣|抽象|无语|好玩|难受|爽|想|希望|花了|搞了|折腾"
    if echo "$content" | grep -qE "$emotion_keywords"; then
        return 1  # 有情绪表达，不是纯工作内容，应该记录
    fi
    
    local work_keywords="帮我写代码|修改代码|部署服务|启动服务器|运行测试|git push|编译"
    if echo "$content" | grep -qE "$work_keywords"; then
        return 0  # 纯工作指令
    fi
    return 1
}

# 检查是否为测试/确认类消息（不记录）
is_test_or_ack() {
    local content="$1"
    # 测试类消息
    if echo "$content" | grep -qE "^测试|^试一下|测试一下|测试测试"; then
        return 0
    fi
    # 特别短的确认消息（小于4个字符）
    if [ ${#content} -lt 4 ]; then
        return 0
    fi
    return 1
}

# 检查是否为配置/系统消息（不记录）
is_system_message() {
    local content="$1"
    local sys_keywords="设置记录|配置Notion|修改LifeLog|记录方式|修改偏好"
    
    if echo "$content" | grep -qE "$sys_keywords"; then
        return 0
    fi
    return 1
}

# 判断是否需要记录
if is_work_content "$CONTENT"; then
    echo "⏭️ 跳过工作内容: ${CONTENT:0:30}..."
    exit 0
fi

if is_system_message "$CONTENT"; then
    echo "⏭️ 跳过系统消息: ${CONTENT:0:30}..."
    exit 0
fi

if is_test_or_ack "$CONTENT"; then
    echo "⏭️ 跳过测试/确认消息: ${CONTENT:0:30}..."
    exit 0
fi

# 1. 检查今天是否已有记录
echo "🔍 检查 $TARGET_DATE 是否有记录..."

RESPONSE=$(curl -s -X POST "https://api.notion.com/v1/databases/$DATABASE_ID/query" \
    -H "Authorization: Bearer $NOTION_KEY" \
    -H "Notion-Version: $API_VERSION" \
    -H "Content-Type: application/json" \
    -d "{\"filter\": { \"property\": \"日期\", \"title\": { \"equals\": \"$TARGET_DATE\" } }, \"page_size\": 1}")

COUNT=$(echo "$RESPONSE" | python3 -c "import sys,json; d=json.load(sys.stdin); print(len(d.get('results',[])))")

if [ "$COUNT" -gt 0 ]; then
    # 已有记录，追加原文
    PAGE_ID=$(echo "$RESPONSE" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d['results'][0]['id'])")
    EXISTING=$(echo "$RESPONSE" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d['results'][0]['properties'].get('原文',{}).get('rich_text',[{}])[0].get('plain_text',''))")
    
    # 拼接新旧内容
    NEW_CONTENT="${EXISTING}"$'\n'"${TIMESTAMP} ${CONTENT}"
    
    echo "📝 追加到现有记录 ${PAGE_ID:0:8}"
    echo "   原有: ${EXISTING:0:50}..."
    echo "   新增: ${CONTENT}"
    
    # 更新原文字段
    RESULT=$(curl -s -X PATCH "https://api.notion.com/v1/pages/$PAGE_ID" \
        -H "Authorization: Bearer $NOTION_KEY" \
        -H "Notion-Version: $API_VERSION" \
        -H "Content-Type: application/json" \
        -d "{
            \"properties\": {
                \"原文\": { \"rich_text\": [{ \"text\": { \"content\": \"$(echo "$NEW_CONTENT" | head -1000 | tr '\n' ' ' | sed 's/\"/\\\"/g')\" } }] }
            }
        }")
    
    # 检查是否包含 page 对象
    if echo "$RESULT" | python3 -c "import sys,json; d=json.load(sys.stdin); print('OK' if d.get('object')=='page' else 'FAIL')" 2>/dev/null | grep -q "OK"; then
        echo "NOTION_OK"
    else
        echo "NOTION_FAIL: $RESULT"
    fi
else
    # 没有记录，创建新记录
    FORMATTED="${TIMESTAMP} ${CONTENT}"
    
    echo "🆕 创建新记录"
    echo "   内容: ${FORMATTED}"
    
    RESULT=$(curl -s -X POST "https://api.notion.com/v1/pages" \
        -H "Authorization: Bearer $NOTION_KEY" \
        -H "Notion-Version: $API_VERSION" \
        -H "Content-Type: application/json" \
        -d "{
            \"parent\": { \"database_id\": \"$DATABASE_ID\" },
            \"properties\": {
                \"日期\": { \"title\": [{ \"text\": { \"content\": \"$TARGET_DATE\" } }] },
                \"原文\": { \"rich_text\": [{ \"text\": { \"content\": \"$FORMATTED\" } }] }
            }
        }")
    
    if echo "$RESULT" | python3 -c "import sys,json; d=json.load(sys.stdin); print('OK' if d.get('object')=='page' else 'FAIL')" 2>/dev/null | grep -q "OK"; then
        echo "NOTION_OK"
    else
        echo "NOTION_FAIL"
    fi
fi
```

### scripts/lifelog-daily-summary-v5.sh

```shell
#!/bin/bash
# LifeLog Daily Summary v5.0
# 第一步：从 Notion 拉取当天原文
# 第二步：输出原文供 LLM 分析（由 cron agentTurn 调用）
# 第三步：LLM 分析后调用 lifelog-update.sh 回写
# 使用前请配置下方的 NOTION_KEY 和 DATABASE_ID

# ===== 配置区域 =====
NOTION_KEY="YOUR_NOTION_API_KEY"
DATABASE_ID="YOUR_DATABASE_ID"
# ====================

# 支持指定日期，默认昨天（因为凌晨5点跑的是昨天的汇总）
if [ -n "$1" ]; then
    TARGET_DATE="$1"
else
    TARGET_DATE=$(date -d "yesterday" +%Y-%m-%d 2>/dev/null || date -v-1d +%Y-%m-%d 2>/dev/null || date +%Y-%m-%d)
fi

echo "📅 拉取 $TARGET_DATE 的 LifeLog 原文..."

RESPONSE=$(curl -s -X POST "https://api.notion.com/v1/databases/$DATABASE_ID/query" \
    -H "Authorization: Bearer $NOTION_KEY" \
    -H "Notion-Version: $API_VERSION" \
    -H "Content-Type: application/json" \
    -d "{\"filter\": { \"property\": \"日期\", \"title\": { \"equals\": \"$TARGET_DATE\" } }}")

TOTAL=$(echo "$RESPONSE" | python3 -c "import sys,json; d=json.load(sys.stdin); print(len(d.get('results',[])))")

if [ "$TOTAL" -eq 0 ]; then
    echo "该日期无记录"
    exit 0
fi

# 提取 page_id 和原文
PAGE_ID=$(echo "$RESPONSE" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d['results'][0]['id'])")
ORIGINAL=$(echo "$RESPONSE" | python3 -c "
import sys,json
d=json.load(sys.stdin)
props=d['results'][0]['properties']
txt=''
if '原文' in props and props['原文'].get('rich_text'):
    txt=props['原文']['rich_text'][0].get('plain_text','')
print(txt)
")

echo "PAGE_ID=$PAGE_ID"
echo "---原文开始---"
echo "$ORIGINAL"
echo "---原文结束---"
```

### scripts/lifelog-update.sh

```shell
#!/bin/bash
# LifeLog Update - 将分析结果写回 Notion
# 用法: lifelog-update.sh <page_id> <情绪状态> <主要事件> <位置> <人员>
# 使用前请配置下方的 NOTION_KEY

# ===== 配置区域 =====
NOTION_KEY="YOUR_NOTION_API_KEY"
# ====================

API_VERSION="2022-06-28"

PAGE_ID="$1"
EMOTION="$2"
EVENTS="$3"
LOCATION="$4"
PEOPLE="$5"

if [ -z "$PAGE_ID" ] || [ -z "$EMOTION" ]; then
    echo "用法: lifelog-update.sh <page_id> <情绪状态> <主要事件> <位置> <人员>"
    exit 1
fi

# 转义 JSON 特殊字符
escape_json() {
    echo "$1" | python3 -c "import sys,json; print(json.dumps(sys.stdin.read().strip()))" | sed 's/^"//;s/"$//'
}

E_EMOTION=$(escape_json "$EMOTION")
E_EVENTS=$(escape_json "$EVENTS")
E_LOCATION=$(escape_json "$LOCATION")
E_PEOPLE=$(escape_json "$PEOPLE")

RESULT=$(curl -s -X PATCH "https://api.notion.com/v1/pages/$PAGE_ID" \
    -H "Authorization: Bearer $NOTION_KEY" \
    -H "Notion-Version: $API_VERSION" \
    -H "Content-Type: application/json" \
    -d "{
        \"properties\": {
            \"情绪状态\": { \"rich_text\": [{ \"text\": { \"content\": \"$E_EMOTION\" } }] },
            \"主要事件\": { \"rich_text\": [{ \"text\": { \"content\": \"$E_EVENTS\" } }] },
            \"位置\": { \"rich_text\": [{ \"text\": { \"content\": \"$E_LOCATION\" } }] },
            \"人员\": { \"rich_text\": [{ \"text\": { \"content\": \"$E_PEOPLE\" } }] }
        }
    }")

if echo "$RESULT" | grep -q '"object": "page"'; then
    echo "✅ 已更新 Notion 页面 $PAGE_ID"
else
    echo "❌ 更新失败: $RESULT"
    exit 1
fi
```

