---
name: feishu-power-skill
description: 飞书深度自动化 Skill。多维表格批量操作、跨表关联查询、模板化文档生成、零售运营审计、定时报告调度。触发词：飞书自动化、bitable批量、多维表格、飞书报告、跨表查询、数据快照、门店审计、运营诊断、定时报告、报告调度。
version: 1.0.0
author: ivz
license: MIT
platforms:
  - openclaw
  - claude-code
dependencies:
  - requests
  - pyyaml
---

# Feishu Power Skill

让 AI agent 像飞书重度用户一样操作飞书。不只是读写文档，而是跨文档工作流 + 多维表格自动化 + 智能报告生成 + 零售运营审计。

## 安装

```bash
# 自动安装（推荐）
bash install.sh

# 手动安装
pip install requests pyyaml
export FEISHU_APP_ID=cli_xxx
export FEISHU_APP_SECRET=xxx
```

## 模块

### 1. Bitable 自动化引擎 (`bitable_engine.py`)

多维表格的瑞士军刀：批量读写、跨表 JOIN、快照备份、统计分析。

```bash
# 批量创建记录
python3 scripts/bitable_engine.py batch-create --app <app_token> --table <table_id> --data records.json

# 批量更新
python3 scripts/bitable_engine.py batch-update --app <app_token> --table <table_id> --data updates.json

# 跨表 JOIN（两张表按字段关联）
python3 scripts/bitable_engine.py join --app <app_token> --left <table1> --right <table2> --on "字段名"

# 数据快照（备份当前状态）
python3 scripts/bitable_engine.py snapshot --app <app_token> --table <table_id> --output snapshots/

# 统计摘要
python3 scripts/bitable_engine.py stats --app <app_token> --table <table_id>

# CSV 导入
python3 scripts/bitable_engine.py import-csv --app <app_token> --table <table_id> --file data.csv
```

### 2. 文档工作流引擎 (`doc_workflow.py`)

Bitable 数据 + 模板 → 飞书文档，一步到位。

```bash
# 从 Bitable 数据 + 模板 → 飞书文档
python3 scripts/doc_workflow.py generate \
  --app <app_token> --table <table_id> \
  --template templates/data_summary.md \
  --title "周报标题" \
  --group-by "分类字段" \
  --local output.md

# 纯模板渲染（不创建飞书文档）
python3 scripts/doc_workflow.py render --template templates/weekly_report.md --context data.json

# 提取 Bitable 上下文（调试用）
python3 scripts/doc_workflow.py context --app <app_token> --table <table_id>
```

模板语法：
- `{{变量}}` — 简单替换（支持中文字段名、点号路径如 `{{门店.名称}}`）
- `{{#each 列表}}...{{/each}}` — 循环
- `{{#if 条件}}...{{/if}}` — 条件
- 内置变量：`{{TODAY}}` `{{YESTERDAY}}` `{{WEEK_START}}` `{{WEEK_END}}` `{{NOW}}`

### 3. 零售运营审计引擎 (`retail_audit.py`)

YAML 配置化审计规则，门店健康评分，异常自动诊断。

```bash
# Demo 模式（50家模拟门店，快速体验）
python3 scripts/retail_audit.py demo --output report.md
python3 scripts/retail_audit.py demo --publish  # 直接发布到飞书

# 从 Bitable 真实数据审计
python3 scripts/retail_audit.py audit \
  --app <app_token> --sales-table <table_id> \
  --config configs/retail_default.yaml \
  --publish

# 查看可用行业配置
python3 scripts/retail_audit.py list-configs
```

审计规则（YAML 配置化，可按行业切换）：
- 售罄率过高/过低
- 目标达成率不足
- 负库存 / 零销售
- 库存周转过慢
- 动销率过低

内置配置：`configs/retail_default.yaml`（服装）、`configs/fmcg.yaml`（快消）。复制一份改阈值即可适配其他行业。

### 4. 定时报告生成器 (`report_generator.py`)

调度引擎：支持日/周/月频率，YAML 配置任务列表，自动跟踪执行状态。

```bash
# 运行所有到期任务
python3 scripts/report_generator.py run --schedule configs/schedule.yaml

# 运行指定任务
python3 scripts/report_generator.py run --schedule configs/schedule.yaml --job daily_audit

# 强制运行（忽略调度时间）
python3 scripts/report_generator.py run --schedule configs/schedule.yaml --job daily_audit --force

# 列出所有任务及状态
python3 scripts/report_generator.py list --schedule configs/schedule.yaml

# 单次审计报告（不需要调度配置）
python3 scripts/report_generator.py audit --demo --output report.md

# 单次模板报告
python3 scripts/report_generator.py template --app <token> --table <id> --template <path> --publish
```

调度配置示例（`configs/schedule.yaml`）：

```yaml
jobs:
  - id: daily_audit
    name: 每日门店审计
    type: audit
    enabled: true
    schedule:
      frequency: daily    # daily / weekly / monthly
      time: "09:00"
    params:
      app_token: YOUR_APP_TOKEN
      sales_table: YOUR_TABLE_ID
      config: retail_default.yaml
      publish: true
```

支持的报告类型：`audit`（审计报告）、`template`（模板报告）。

### 5. API 封装层 (`feishu_api.py`)

Token 自动管理 + Bitable / Docx / Wiki / Drive 全覆盖。其他模块的底层依赖。

也可以在 Python 中直接 import：

```python
import sys; sys.path.insert(0, "scripts")
import feishu_api as api
records = api.bitable_list_all_records(app_token, table_id)
```

## 项目结构

```
feishu-power-skill/
├── SKILL.md                 # OpenClaw 入口
├── CLAUDE.md                # Claude Code 入口
├── README.md                # GitHub README
├── install.sh               # 安装脚本
├── scripts/
│   ├── feishu_api.py        # 飞书 API 封装
│   ├── bitable_engine.py    # 多维表格引擎
│   ├── doc_workflow.py      # 文档工作流
│   ├── retail_audit.py      # 零售审计引擎
│   └── report_generator.py  # 定时报告生成器
├── templates/               # 文档模板
│   ├── weekly_report.md
│   └── data_summary.md
└── configs/                 # 配置文件
    ├── retail_default.yaml  # 服装行业审计规则
    ├── fmcg.yaml            # 快消行业审计规则
    └── schedule.yaml        # 报告调度配置
```

## 依赖

- Python 3.11+
- requests, pyyaml
- 飞书应用凭证（通过 `FEISHU_APP_ID` / `FEISHU_APP_SECRET` 环境变量）

## 测试 Bitable

`J2ehbrIvwaM4XXsjoeQckftAnNe` — 内置测试表，可用于验证功能。

## [Additional Markdown]

### CLAUDE.md

# Feishu Power Skill

飞书深度自动化工具集。多维表格批量操作、跨表关联、模板化文档生成、零售运营审计。

## 环境变量（必须）

```bash
export FEISHU_APP_ID=cli_xxx
export FEISHU_APP_SECRET=xxx
```

## 脚本位置

所有脚本在 `scripts/` 目录下，相对于本文件所在目录。

## 能力一览

### 1. Bitable 自动化（bitable_engine.py）

```bash
# 批量创建
python3 scripts/bitable_engine.py batch-create --app <app_token> --table <table_id> --data records.json

# 跨表 JOIN
python3 scripts/bitable_engine.py join --app <app_token> --left <table1> --right <table2> --on "字段名"

# 统计摘要
python3 scripts/bitable_engine.py stats --app <app_token> --table <table_id>

# 数据快照
python3 scripts/bitable_engine.py snapshot --app <app_token> --table <table_id> --output snapshots/
```

### 2. 文档工作流（doc_workflow.py）

```bash
# Bitable 数据 → 模板渲染 → 飞书文档（一步到位）
python3 scripts/doc_workflow.py generate \
  --app <app_token> --table <table_id> \
  --template templates/data_summary.md \
  --title "报告标题" --group-by "分类字段"

# 纯模板渲染（不创建飞书文档）
python3 scripts/doc_workflow.py render --template templates/weekly_report.md --context data.json

# 提取 Bitable 上下文（调试）
python3 scripts/doc_workflow.py context --app <app_token> --table <table_id>
```

模板语法：`{{变量}}` `{{#each list}}...{{/each}}` `{{#if flag}}...{{/if}}` `{{TODAY}}` `{{NOW}}`

### 3. 零售运营审计（retail_audit.py）

```bash
# Demo（50家模拟门店）
python3 scripts/retail_audit.py demo --output report.md

# 真实数据审计 + 发布飞书
python3 scripts/retail_audit.py audit \
  --app <app_token> --sales-table <table_id> \
  --config configs/retail_default.yaml --publish

# 查看可用行业配置
python3 scripts/retail_audit.py list-configs
```

审计规则 YAML 配置化，内置：`configs/retail_default.yaml`（服装）、`configs/fmcg.yaml`（快消）

### 4. API 封装层（feishu_api.py）

底层依赖，其他模块自动调用。Token 自动缓存刷新，覆盖 Bitable/Docx/Wiki/Drive 全部 API。

也可以在 Python 中直接 import：

```python
import sys; sys.path.insert(0, "scripts")
import feishu_api as api
records = api.bitable_list_all_records(app_token, table_id)
```

### 5. 定时报告（report_generator.py）

```bash
# 运行所有到期任务
python3 scripts/report_generator.py run --schedule configs/schedule.yaml

# 运行指定任务（强制）
python3 scripts/report_generator.py run --schedule configs/schedule.yaml --job daily_audit --force

# 列出任务状态
python3 scripts/report_generator.py list --schedule configs/schedule.yaml

# 单次审计报告
python3 scripts/report_generator.py audit --demo --output report.md

# 单次模板报告
python3 scripts/report_generator.py template --app <token> --table <id> --template <path> --publish
```

调度配置：`configs/schedule.yaml`，支持 daily/weekly/monthly 频率。

## 依赖

```bash
pip install requests pyyaml
```

### README.md

# Feishu Power Skill 🦅

飞书深度自动化 Skill，让 AI Agent 像飞书重度用户一样操作飞书。

飞书官方 MCP 只做文档读写。我们做的是：**多维表格自动化 + 跨文档工作流 + 智能报告生成 + 零售运营审计**。

## 兼容平台

| 平台 | 入口文件 | 说明 |
|------|---------|------|
| [OpenClaw](https://github.com/openclaw/openclaw) | `SKILL.md` | 放到 `~/.openclaw/skills/feishu-power-skill/` 自动加载 |
| [Claude Code](https://docs.anthropic.com/en/docs/claude-code) | `CLAUDE.md` | 放到项目目录，Claude Code 自动读取 |

同一套代码，两个入口，各自按自己的协议发现能力。

## 功能

| 模块 | 脚本 | 能力 |
|------|------|------|
| Bitable 引擎 | `bitable_engine.py` | 批量创建/更新、跨表 JOIN、数据快照、统计摘要、CSV/JSON 导入 |
| 文档工作流 | `doc_workflow.py` | 模板引擎 + Bitable 数据→飞书文档一步生成 |
| 零售审计 | `retail_audit.py` | YAML 配置化规则、门店健康评分、异常诊断、报告自动发布 |
| 定时报告 | `report_generator.py` | 日/周/月调度、多报告类型、YAML 配置、状态跟踪 |
| API 封装 | `feishu_api.py` | Token 自动管理、Bitable/Docx/Wiki/Drive 全覆盖 |

## 快速开始

### 1. 配置飞书凭证

```bash
export FEISHU_APP_ID=cli_xxx
export FEISHU_APP_SECRET=xxx
```

需要一个飞书自建应用，开通 Bitable 和 Docx 相关权限。

### 2. 安装（推荐）

```bash
bash install.sh
```

自动检测环境、安装依赖、链接到 OpenClaw/Claude Code、运行冒烟测试。

也可以手动：`pip install requests pyyaml`

### 3. 使用

**Bitable 批量操作：**

```bash
# 批量创建记录
python3 scripts/bitable_engine.py batch-create --app <app_token> --table <table_id> --data records.json

# 跨表 JOIN
python3 scripts/bitable_engine.py join --app <app_token> --left <table1> --right <table2> --on "字段名"

# 统计摘要
python3 scripts/bitable_engine.py stats --app <app_token> --table <table_id>
```

**Bitable 数据 → 飞书文档：**

```bash
python3 scripts/doc_workflow.py generate \
  --app <app_token> --table <table_id> \
  --template templates/data_summary.md \
  --title "周报标题"
```

**零售运营审计：**

```bash
# Demo（50家模拟门店）
python3 scripts/retail_audit.py demo --output report.md

# 真实数据审计 + 发布到飞书
python3 scripts/retail_audit.py audit \
  --app <app_token> --sales-table <table_id> \
  --config configs/retail_default.yaml \
  --publish
```

**定时报告调度：**

```bash
# 运行所有到期任务
python3 scripts/report_generator.py run --schedule configs/schedule.yaml

# 列出任务状态
python3 scripts/report_generator.py list --schedule configs/schedule.yaml

# 强制运行指定任务
python3 scripts/report_generator.py run --schedule configs/schedule.yaml --job daily_audit --force
```

## 模板语法

```
{{变量名}}                    — 简单替换
{{#each 列表}}...{{/each}}   — 循环
{{#if 条件}}...{{/if}}       — 条件判断
{{TODAY}} {{NOW}}             — 内置日期变量
```

## 审计规则配置

YAML 配置化，按行业切换阈值：

```yaml
rules:
  sell_through_high:
    enabled: true
    level: critical
    thresholds:
      sell_through_min: 0.85
      days_left_max: 3
```

内置：`retail_default.yaml`（服装）、`fmcg.yaml`（快消）。复制一份改阈值即可适配其他行业。

## 项目结构

```
feishu-power-skill/
├── SKILL.md                 # OpenClaw 入口
├── CLAUDE.md                # Claude Code 入口
├── scripts/
│   ├── feishu_api.py        # 飞书 API 封装
│   ├── bitable_engine.py    # 多维表格引擎
│   ├── doc_workflow.py      # 文档工作流
│   ├── retail_audit.py      # 零售审计引擎
│   └── report_generator.py  # 定时报告生成器
├── templates/               # 文档模板
│   ├── weekly_report.md
│   └── data_summary.md
└── configs/                 # 审计规则
    ├── retail_default.yaml
    └── fmcg.yaml
```

## License

MIT

### templates/data_summary.md

# {{title}}

> 生成时间：{{NOW}} | 数据范围：{{WEEK_START}} ~ {{WEEK_END}}

## 概览

- 总记录数：{{summary.total}}
## 状态分布

{{#each records}}
{{#if 状态}}- {{状态}}：{{名称}}
{{/if}}{{/each}}

## 数据明细

{{#each records}}
### {{@index}}. {{名称}}

{{#if 价格}}- 价格：{{价格}}{{/if}}
{{#if 状态}}- 状态：{{状态}}{{/if}}
{{#if 标签}}- 标签：{{标签}}{{/if}}

---
{{/each}}

## 备注

本报告由 Feishu Power Skill 自动生成，数据来源于多维表格。

### templates/weekly_report.md

# 周报 | {{WEEK_START}} ~ {{WEEK_END}}

> 生成时间：{{NOW}}
> 负责人：{{author}}

## 本周概览

共处理 **{{summary.total}}** 条记录。

{{#if highlights}}
## 重点事项

{{#each highlights}}
- {{this}}
{{/each}}
{{/if}}

## 数据汇总

{{#each records}}
- {{名称}}（{{状态}}）
{{/each}}

## 下周计划

{{#if next_week}}
{{#each next_week}}
- {{this}}
{{/each}}
{{/if}}

---
*本报告由 Feishu Power Skill 自动生成*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "zj00777",
  "slug": "feishu-power-skill",
  "displayName": "Feishu Power Skill",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771636129158,
    "commit": "https://github.com/openclaw/skills/commit/752baacd7fd29f7d087b9a4d2ac3e9705016d58a"
  },
  "history": []
}
```

### configs/fmcg.yaml

```yaml
# 零售运营审计规则配置 — 快消行业（FMCG）
# 快消品周转快、售罄率阈值更高、库存周转要求更严

industry: 快消零售
version: 1

rules:
  sell_through_high:
    enabled: true
    level: critical
    thresholds:
      sell_through_min: 0.90
      days_left_max: 2

  sell_through_low:
    enabled: true
    level: warning
    thresholds:
      sell_through_max: 0.30
      days_on_shelf_min: 7      # 快消品7天就算滞销

  target_achievement_low:
    enabled: true
    level: critical
    thresholds:
      achievement_min: 0.70     # 快消品达成率要求更高

  negative_inventory:
    enabled: true
    level: critical
    thresholds: {}

  zero_sales:
    enabled: true
    level: critical
    thresholds: {}

  inventory_turnover_slow:
    enabled: true
    level: warning
    thresholds:
      turnover_days_max: 21     # 快消品周转要求更快

  low_sell_rate:
    enabled: true
    level: warning
    thresholds:
      sell_rate_min: 0.70       # 快消品动销率要求更高

field_mapping:
  store_name: 门店名称
  initial_stock: 期初库存
  sold_qty: 销售数量
  current_stock: 当前库存
  days_on_shelf: 上架天数
  actual_sales: 实际销售额
  target_sales: 目标销售额
  total_sku: 总SKU数
  active_sku: 有销SKU数
  avg_inventory_value: 平均库存金额
  daily_cogs: 日均销售成本
  status: 营业状态

scoring:
  critical_penalty: 25
  warning_penalty: 10
  info_penalty: 3
```

### configs/retail_default.yaml

```yaml
# 零售运营审计规则配置 — 默认（服装行业）
# 每条规则可独立开关、调整阈值、修改级别

industry: 服装零售
version: 1

rules:
  sell_through_high:
    enabled: true
    level: critical
    name: 售罄率过高
    description: 库存即将售罄，需立即补货或调拨
    thresholds:
      sell_through_min: 0.85    # 售罄率超过此值触发
      days_left_max: 3          # 剩余可售天数低于此值触发

  sell_through_low:
    enabled: true
    level: warning
    name: 售罄率过低
    description: 商品滞销，需促销或调拨处理
    thresholds:
      sell_through_max: 0.20    # 售罄率低于此值触发
      days_on_shelf_min: 14     # 上架天数超过此值才检查

  target_achievement_low:
    enabled: true
    level: critical
    name: 目标达成率不足
    description: 销售严重落后于目标
    thresholds:
      achievement_min: 0.60     # 达成率低于此值触发

  negative_inventory:
    enabled: true
    level: critical
    name: 负库存
    description: 系统库存为负，数据异常
    thresholds: {}

  zero_sales:
    enabled: true
    level: critical
    name: 零销售
    description: 营业日无任何销售
    thresholds: {}

  inventory_turnover_slow:
    enabled: true
    level: warning
    name: 库存周转过慢
    description: 资金占用过大
    thresholds:
      turnover_days_max: 45     # 周转天数超过此值触发

  low_sell_rate:
    enabled: true
    level: warning
    name: 动销率过低
    description: 大量SKU无销售
    thresholds:
      sell_rate_min: 0.60       # 动销率低于此值触发

# 字段映射 — 不同 bitable 表的字段名可能不同，在此映射
field_mapping:
  store_name: 门店名称
  initial_stock: 期初库存
  sold_qty: 销售数量
  current_stock: 当前库存
  days_on_shelf: 上架天数
  actual_sales: 实际销售额
  target_sales: 目标销售额
  total_sku: 总SKU数
  active_sku: 有销SKU数
  avg_inventory_value: 平均库存金额
  daily_cogs: 日均销售成本
  status: 营业状态

# 评分权重
scoring:
  critical_penalty: 25
  warning_penalty: 10
  info_penalty: 3
```

### configs/schedule.yaml

```yaml
# 报告调度配置示例
# 配合 report_generator.py 使用
# python3 scripts/report_generator.py run --schedule configs/schedule.yaml

jobs:
  # 每日门店审计报告（Demo 模式，可替换为真实 bitable 数据）
  - id: daily_audit_demo
    name: 每日门店审计（Demo）
    type: audit
    enabled: true
    schedule:
      frequency: daily
      time: "09:00"
    params:
      use_demo: true
      publish: false
      output_local: /tmp/feishu-reports/daily_audit.md

  # 每日门店审计报告（真实数据模板，启用前填入 app_token 和 table_id）
  # - id: daily_audit_live
  #   name: 每日门店审计
  #   type: audit
  #   enabled: false
  #   schedule:
  #     frequency: daily
  #     time: "09:00"
  #   params:
  #     app_token: YOUR_APP_TOKEN
  #     sales_table: YOUR_TABLE_ID
  #     config: retail_default.yaml
  #     publish: true
  #     folder_token: YOUR_FOLDER_TOKEN

  # 每周数据摘要报告
  # - id: weekly_summary
  #   name: 每周数据摘要
  #   type: template
  #   enabled: false
  #   schedule:
  #     frequency: weekly
  #     day_of_week: 1
  #     time: "10:00"
  #   params:
  #     app_token: YOUR_APP_TOKEN
  #     table_id: YOUR_TABLE_ID
  #     template: data_summary.md
  #     title: "周报 {{WEEK_START}} ~ {{WEEK_END}}"
  #     publish: true

  # 每月汇总
  # - id: monthly_report
  #   name: 月度运营报告
  #   type: audit
  #   enabled: false
  #   schedule:
  #     frequency: monthly
  #     day_of_month: 1
  #     time: "09:00"
  #   params:
  #     app_token: YOUR_APP_TOKEN
  #     sales_table: YOUR_TABLE_ID
  #     config: fmcg.yaml
  #     publish: true
```

### install.sh

```shell
#!/usr/bin/env bash
# Feishu Power Skill — 安装脚本
# 用法: bash install.sh [--openclaw | --claude-code | --standalone]

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SKILL_NAME="feishu-power-skill"

# 颜色
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

info()  { echo -e "${GREEN}[✓]${NC} $1"; }
warn()  { echo -e "${YELLOW}[!]${NC} $1"; }
error() { echo -e "${RED}[✗]${NC} $1"; exit 1; }

# ============================================================
# 1. 检查 Python
# ============================================================
check_python() {
    if command -v python3 &>/dev/null; then
        PY=$(python3 --version 2>&1 | awk '{print $2}')
        MAJOR=$(echo "$PY" | cut -d. -f1)
        MINOR=$(echo "$PY" | cut -d. -f2)
        if [ "$MAJOR" -ge 3 ] && [ "$MINOR" -ge 11 ]; then
            info "Python $PY"
        else
            warn "Python $PY 检测到，推荐 3.11+（可能仍可运行）"
        fi
    else
        error "未找到 python3，请先安装 Python 3.11+"
    fi
}

# ============================================================
# 2. 安装依赖
# ============================================================
install_deps() {
    info "安装 Python 依赖..."
    pip3 install --quiet requests pyyaml 2>/dev/null || pip install --quiet requests pyyaml
    info "依赖安装完成"
}

# ============================================================
# 3. 检查飞书凭证
# ============================================================
check_feishu_creds() {
    if [ -z "${FEISHU_APP_ID:-}" ] || [ -z "${FEISHU_APP_SECRET:-}" ]; then
        warn "未检测到飞书凭证环境变量"
        echo ""
        echo "  请在 shell 配置中添加："
        echo "    export FEISHU_APP_ID=cli_xxx"
        echo "    export FEISHU_APP_SECRET=xxx"
        echo ""
        echo "  或创建 .env 文件后 source 加载。"
        echo ""
    else
        info "飞书凭证已配置 (APP_ID: ${FEISHU_APP_ID:0:8}...)"
    fi
}

# ============================================================
# 4. 验证脚本可运行
# ============================================================
verify_scripts() {
    info "验证脚本..."
    local ok=true
    for script in feishu_api bitable_engine doc_workflow retail_audit report_generator; do
        if python3 -c "import sys; sys.path.insert(0,'${SCRIPT_DIR}/scripts'); __import__('${script}')" 2>/dev/null; then
            info "  ${script}.py ✓"
        else
            warn "  ${script}.py — import 失败（可能缺少飞书凭证，运行时再配置即可）"
            ok=false
        fi
    done
    if $ok; then
        info "所有模块验证通过"
    fi
}

# ============================================================
# 5. 平台安装
# ============================================================
install_openclaw() {
    local target="${HOME}/.openclaw/skills/${SKILL_NAME}"
    if [ "$SCRIPT_DIR" = "$target" ]; then
        info "已在 OpenClaw skills 目录中，无需链接"
        return
    fi
    if [ -e "$target" ]; then
        warn "${target} 已存在，跳过链接"
    else
        mkdir -p "${HOME}/.openclaw/skills"
        ln -s "$SCRIPT_DIR" "$target"
        info "已链接到 ${target}"
    fi
    info "OpenClaw 安装完成 — 重启 gateway 后自动加载 SKILL.md"
}

install_claude_code() {
    info "Claude Code 模式 — 将本目录放到项目中，Claude Code 会自动读取 CLAUDE.md"
    info "当前目录: ${SCRIPT_DIR}"
}

# ============================================================
# 6. 快速测试
# ============================================================
run_smoke_test() {
    info "运行冒烟测试（Demo 审计）..."
    if python3 "${SCRIPT_DIR}/scripts/retail_audit.py" demo --output /tmp/feishu-skill-test.md 2>/dev/null; then
        local lines
        lines=$(wc -l < /tmp/feishu-skill-test.md)
        info "Demo 审计通过 — 生成 ${lines} 行报告"
        rm -f /tmp/feishu-skill-test.md
    else
        warn "Demo 审计未通过（不影响安装，可能是环境问题）"
    fi
}

# ============================================================
# Main
# ============================================================
main() {
    echo ""
    echo "  ╔══════════════════════════════════════╗"
    echo "  ║   Feishu Power Skill — Installer     ║"
    echo "  ╚══════════════════════════════════════╝"
    echo ""

    local mode="${1:-auto}"

    check_python
    install_deps
    check_feishu_creds

    case "$mode" in
        --openclaw)
            install_openclaw
            ;;
        --claude-code)
            install_claude_code
            ;;
        --standalone)
            info "独立模式 — 直接通过 python3 scripts/xxx.py 调用"
            ;;
        auto|*)
            # 自动检测
            if [ -d "${HOME}/.openclaw" ]; then
                install_openclaw
            fi
            if command -v claude &>/dev/null; then
                install_claude_code
            fi
            if [ ! -d "${HOME}/.openclaw" ] && ! command -v claude &>/dev/null; then
                info "独立模式 — 直接通过 python3 scripts/xxx.py 调用"
            fi
            ;;
    esac

    verify_scripts
    run_smoke_test

    echo ""
    info "安装完成 🎉"
    echo ""
    echo "  快速体验："
    echo "    python3 ${SCRIPT_DIR}/scripts/retail_audit.py demo --output report.md"
    echo "    python3 ${SCRIPT_DIR}/scripts/bitable_engine.py stats --app <token> --table <id>"
    echo ""
}

main "$@"
```

### scripts/bitable_engine.py

```python
#!/usr/bin/env python3
"""
bitable_engine.py — 多维表格自动化引擎
批量操作、跨表关联、数据快照、统计摘要
"""

import argparse
import csv
import json
import os
import sys
import time
from datetime import datetime
from typing import Dict, List, Optional, Any

import feishu_api as api


# ============================================================
# 批量创建
# ============================================================

def batch_create(app_token: str, table_id: str, records: List[Dict], dry_run: bool = False) -> Dict:
    """批量创建记录，自动分片（每片 500 条）"""
    total = len(records)
    if total == 0:
        return {"created": 0, "message": "没有记录需要创建"}

    if dry_run:
        return {"would_create": total, "sample": records[:3]}

    created = 0
    errors = []
    for i in range(0, total, 500):
        chunk = records[i : i + 500]
        try:
            result = api.bitable_batch_create_records(app_token, table_id, chunk)
            created += len(chunk)
            if i + 500 < total:
                time.sleep(0.5)  # 避免限流
        except Exception as e:
            errors.append({"offset": i, "count": len(chunk), "error": str(e)})

    return {"created": created, "total": total, "errors": errors}


# ============================================================
# 批量更新
# ============================================================

def batch_update(app_token: str, table_id: str, updates: List[Dict], dry_run: bool = False) -> Dict:
    """批量更新记录
    updates: [{"record_id": "xxx", "fields": {...}}, ...]
    """
    total = len(updates)
    if total == 0:
        return {"updated": 0, "message": "没有记录需要更新"}

    if dry_run:
        return {"would_update": total, "sample": updates[:3]}

    updated = 0
    errors = []
    for i in range(0, total, 500):
        chunk = updates[i : i + 500]
        try:
            api.bitable_batch_update_records(app_token, table_id, chunk)
            updated += len(chunk)
            if i + 500 < total:
                time.sleep(0.5)
        except Exception as e:
            errors.append({"offset": i, "count": len(chunk), "error": str(e)})

    return {"updated": updated, "total": total, "errors": errors}


# ============================================================
# 跨表关联查询
# ============================================================

def cross_table_join(
    app_token: str,
    left_table: str,
    right_table: str,
    join_field: str,
    select_fields: Optional[List[str]] = None,
) -> List[Dict]:
    """跨表 JOIN 查询
    在 left_table 和 right_table 之间按 join_field 做内连接
    """
    left_records = api.bitable_list_all_records(app_token, left_table)
    right_records = api.bitable_list_all_records(app_token, right_table)

    # 构建右表索引
    right_index: Dict[str, List[Dict]] = {}
    for r in right_records:
        fields = r.get("fields", {})
        key = _extract_text_value(fields.get(join_field))
        if key:
            right_index.setdefault(key, []).append(fields)

    # JOIN
    results = []
    for lr in left_records:
        left_fields = lr.get("fields", {})
        key = _extract_text_value(left_fields.get(join_field))
        if key and key in right_index:
            for right_fields in right_index[key]:
                merged = {**left_fields, **right_fields}
                if select_fields:
                    merged = {k: v for k, v in merged.items() if k in select_fields}
                results.append(merged)

    return results


# ============================================================
# 数据快照
# ============================================================

def snapshot(
    app_token: str,
    table_id: str,
    output_dir: str = "snapshots",
) -> str:
    """导出当前表数据为 JSON 快照"""
    os.makedirs(output_dir, exist_ok=True)

    fields = api.bitable_list_fields(app_token, table_id)
    records = api.bitable_list_all_records(app_token, table_id)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{table_id}_{timestamp}.json"
    filepath = os.path.join(output_dir, filename)

    snapshot_data = {
        "app_token": app_token,
        "table_id": table_id,
        "snapshot_time": datetime.now().isoformat(),
        "field_count": len(fields),
        "record_count": len(records),
        "fields": [{"name": f.get("field_name"), "type": f.get("type")} for f in fields],
        "records": [{"record_id": r.get("record_id"), "fields": r.get("fields", {})} for r in records],
    }

    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(snapshot_data, f, ensure_ascii=False, indent=2)

    return filepath


# ============================================================
# 统计摘要
# ============================================================

def stats(app_token: str, table_id: str) -> Dict:
    """生成数据表统计摘要"""
    fields = api.bitable_list_fields(app_token, table_id)
    records = api.bitable_list_all_records(app_token, table_id)

    summary = {
        "table_id": table_id,
        "total_records": len(records),
        "total_fields": len(fields),
        "fields": [],
    }

    for field in fields:
        fname = field.get("field_name", "")
        ftype = field.get("type", 0)
        field_stat = {"name": fname, "type": ftype, "type_name": _field_type_name(ftype)}

        values = [r.get("fields", {}).get(fname) for r in records]
        non_null = [v for v in values if v is not None and v != "" and v != []]
        field_stat["fill_rate"] = f"{len(non_null)}/{len(records)}" if records else "0/0"

        # 数值字段统计
        if ftype == 2:  # Number
            nums = [v for v in non_null if isinstance(v, (int, float))]
            if nums:
                field_stat["min"] = min(nums)
                field_stat["max"] = max(nums)
                field_stat["avg"] = round(sum(nums) / len(nums), 2)
                field_stat["sum"] = round(sum(nums), 2)

        # 单选/多选统计
        elif ftype in (3, 4):  # SingleSelect / MultiSelect
            counter: Dict[str, int] = {}
            for v in non_null:
                if isinstance(v, str):
                    counter[v] = counter.get(v, 0) + 1
                elif isinstance(v, list):
                    for item in v:
                        val = item if isinstance(item, str) else str(item)
                        counter[val] = counter.get(val, 0) + 1
            field_stat["distribution"] = dict(sorted(counter.items(), key=lambda x: -x[1])[:10])

        summary["fields"].append(field_stat)

    return summary


# ============================================================
# 数据导入（CSV / JSON）
# ============================================================

def load_records_from_file(filepath: str) -> List[Dict]:
    """从 CSV 或 JSON 文件加载记录"""
    ext = os.path.splitext(filepath)[1].lower()

    if ext == ".json":
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, list):
            return data
        elif isinstance(data, dict) and "records" in data:
            return data["records"]
        else:
            raise ValueError("JSON 格式不对：需要是数组或包含 records 字段的对象")

    elif ext == ".csv":
        records = []
        with open(filepath, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                # 尝试自动转换数值
                record = {}
                for k, v in row.items():
                    try:
                        record[k] = float(v) if "." in v else int(v)
                    except (ValueError, TypeError):
                        record[k] = v
                records.append(record)
        return records

    else:
        raise ValueError(f"不支持的文件格式: {ext}，支持 .json 和 .csv")


# ============================================================
# 辅助函数
# ============================================================

def _extract_text_value(value: Any) -> Optional[str]:
    """从飞书字段值中提取纯文本"""
    if value is None:
        return None
    if isinstance(value, str):
        return value
    if isinstance(value, (int, float)):
        return str(value)
    if isinstance(value, list):
        # 富文本字段: [{"text": "xxx", ...}]
        texts = []
        for item in value:
            if isinstance(item, dict):
                texts.append(item.get("text", ""))
            elif isinstance(item, str):
                texts.append(item)
        return "".join(texts) if texts else None
    if isinstance(value, dict):
        return value.get("text") or value.get("value") or str(value)
    return str(value)


def _field_type_name(ftype: int) -> str:
    """字段类型编号 → 名称"""
    type_map = {
        1: "Text",
        2: "Number",
        3: "SingleSelect",
        4: "MultiSelect",
        5: "DateTime",
        7: "Checkbox",
        11: "Person",
        13: "Phone",
        15: "URL",
        17: "Attachment",
        18: "Link",
        19: "Lookup",
        20: "Formula",
        21: "DuplexLink",
        22: "Location",
        23: "GroupChat",
        1001: "CreatedTime",
        1002: "ModifiedTime",
        1003: "CreatedBy",
        1004: "ModifiedBy",
        1005: "AutoNumber",
    }
    return type_map.get(ftype, f"Unknown({ftype})")


# ============================================================
# CLI 入口
# ============================================================

def main():
    parser = argparse.ArgumentParser(description="Bitable 自动化引擎")
    sub = parser.add_subparsers(dest="command", required=True)

    # batch-create
    p_create = sub.add_parser("batch-create", help="批量创建记录")
    p_create.add_argument("--app", required=True, help="App token")
    p_create.add_argument("--table", required=True, help="Table ID")
    p_create.add_argument("--data", required=True, help="数据文件路径 (JSON/CSV)")
    p_create.add_argument("--dry-run", action="store_true", help="仅预览，不执行")

    # batch-update
    p_update = sub.add_parser("batch-update", help="批量更新记录")
    p_update.add_argument("--app", required=True, help="App token")
    p_update.add_argument("--table", required=True, help="Table ID")
    p_update.add_argument("--data", required=True, help="更新数据文件 (JSON)")
    p_update.add_argument("--dry-run", action="store_true", help="仅预览，不执行")

    # join
    p_join = sub.add_parser("join", help="跨表关联查询")
    p_join.add_argument("--app", required=True, help="App token")
    p_join.add_argument("--left", required=True, help="左表 Table ID")
    p_join.add_argument("--right", required=True, help="右表 Table ID")
    p_join.add_argument("--on", required=True, help="关联字段名")
    p_join.add_argument("--select", help="输出字段（逗号分隔）")

    # snapshot
    p_snap = sub.add_parser("snapshot", help="数据快照")
    p_snap.add_argument("--app", required=True, help="App token")
    p_snap.add_argument("--table", required=True, help="Table ID")
    p_snap.add_argument("--output", default="snapshots", help="输出目录")

    # stats
    p_stats = sub.add_parser("stats", help="统计摘要")
    p_stats.add_argument("--app", required=True, help="App token")
    p_stats.add_argument("--table", required=True, help="Table ID")

    args = parser.parse_args()

    if args.command == "batch-create":
        records = load_records_from_file(args.data)
        result = batch_create(args.app, args.table, records, args.dry_run)
        print(json.dumps(result, ensure_ascii=False, indent=2))

    elif args.command == "batch-update":
        updates = load_records_from_file(args.data)
        result = batch_update(args.app, args.table, updates, args.dry_run)
        print(json.dumps(result, ensure_ascii=False, indent=2))

    elif args.command == "join":
        select = args.select.split(",") if args.select else None
        results = cross_table_join(args.app, args.left, args.right, args.on, select)
        print(json.dumps(results, ensure_ascii=False, indent=2))

    elif args.command == "snapshot":
        filepath = snapshot(args.app, args.table, args.output)
        print(f"快照已保存: {filepath}")

    elif args.command == "stats":
        result = stats(args.app, args.table)
        print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
```

### scripts/doc_workflow.py

```python
#!/usr/bin/env python3
"""
doc_workflow.py — 飞书文档工作流引擎
模板化文档生成 + Bitable 数据填充 + 文档创建
"""

import argparse
import json
import os
import re
import sys
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any

import feishu_api as api


# ============================================================
# 模板引擎
# ============================================================

def render_template(template: str, context: Dict[str, Any]) -> str:
    """渲染模板，支持 {{变量}} 和 {{#each 列表}}...{{/each}} 语法
    
    变量: {{name}}, {{date}}, {{summary.total}}
    循环: {{#each items}}  {{name}} | {{value}}  {{/each}}
    条件: {{#if flag}}...{{/if}}
    内置变量: {{TODAY}}, {{YESTERDAY}}, {{WEEK_START}}, {{WEEK_END}}, {{NOW}}
    """
    # 注入内置变量
    today = datetime.now()
    builtins = {
        "TODAY": today.strftime("%Y-%m-%d"),
        "YESTERDAY": (today - timedelta(days=1)).strftime("%Y-%m-%d"),
        "WEEK_START": (today - timedelta(days=today.weekday())).strftime("%Y-%m-%d"),
        "WEEK_END": (today - timedelta(days=today.weekday()) + timedelta(days=6)).strftime("%Y-%m-%d"),
        "NOW": today.strftime("%Y-%m-%d %H:%M"),
    }
    ctx = {**builtins, **context}

    result = template

    # 处理 {{#each list}}...{{/each}}
    each_pattern = re.compile(r'\{\{#each\s+([\w.]+)\}\}(.*?)\{\{/each\}\}', re.DOTALL)
    def replace_each(m):
        key = m.group(1)
        body = m.group(2).strip("\n")  # 去掉循环体首尾换行
        items = _resolve_dotted(ctx, key)
        if not isinstance(items, list):
            return ""
        lines = []
        for idx, item in enumerate(items):
            line = body
            if isinstance(item, dict):
                # 跳过全空记录
                if all(v is None or v == "" or v == [] for v in item.values()):
                    continue
                # 处理循环体内的 {{#if field}}...{{/if}}（访问当前迭代项字段）
                line = _resolve_inner_if(line, item)
                for k, v in item.items():
                    line = line.replace("{{" + k + "}}", _to_str(v))
                line = line.replace("{{@index}}", str(idx))
            else:
                line = line.replace("{{this}}", _to_str(item))
            lines.append(line)
        return "\n".join(lines)

    result = each_pattern.sub(replace_each, result)

    # 处理 {{#if key}}...{{/if}} — 支持点号路径和中文字段名
    if_pattern = re.compile(r'\{\{#if\s+([\w.\u4e00-\u9fff]+)\}\}(.*?)\{\{/if\}\}', re.DOTALL)
    def replace_if(m):
        key = m.group(1)
        body = m.group(2)
        val = _resolve_dotted(ctx, key)
        if val and val != [] and val != 0:
            return body
        return ""
    result = if_pattern.sub(replace_if, result)

    # 处理 {{variable}} — 支持点号访问嵌套字段和中文字段名
    var_pattern = re.compile(r'\{\{([\w.\u4e00-\u9fff]+)\}\}')
    def replace_var(m):
        key = m.group(1)
        val = _resolve_dotted(ctx, key)
        return _to_str(val) if val is not None else m.group(0)
    result = var_pattern.sub(replace_var, result)

    return result


def _resolve_inner_if(text: str, item: Dict[str, Any]) -> str:
    """处理循环体内的 {{#if field}}...{{/if}}，从当前迭代项查找字段值"""
    pattern = re.compile(r'\{\{#if\s+([\w.\u4e00-\u9fff]+)\}\}(.*?)\{\{/if\}\}', re.DOTALL)
    def replace(m):
        key = m.group(1)
        body = m.group(2)
        val = item.get(key)
        if val and val != [] and val != 0:
            return body
        return ""
    return pattern.sub(replace, text)


def _resolve_dotted(ctx: Dict, key: str) -> Any:
    """解析点号路径: summary.total → ctx["summary"]["total"]"""
    parts = key.split(".")
    current = ctx
    for p in parts:
        if isinstance(current, dict):
            current = current.get(p)
        else:
            return None
        if current is None:
            return None
    return current


def _to_str(val: Any) -> str:
    if val is None:
        return ""
    if isinstance(val, float):
        if val == int(val):
            return str(int(val))
        return f"{val:.2f}"
    if isinstance(val, list):
        return ", ".join(str(v) for v in val)
    return str(val)


# ============================================================
# Bitable 数据提取 → 模板上下文
# ============================================================

def build_context_from_bitable(
    app_token: str,
    table_id: str,
    group_by: Optional[str] = None,
    filter_str: Optional[str] = None,
    extra: Optional[Dict] = None,
) -> Dict[str, Any]:
    """从 Bitable 表提取数据，构建模板上下文
    
    返回:
    {
        "records": [...],           # 原始记录列表
        "total": 数量,
        "fields": [...],            # 字段名列表
        "groups": {"A": [...], ...} # 按 group_by 分组（可选）
        "summary": {                # 自动统计
            "total": N,
            "by_status": {"完成": 5, "进行中": 3},
            ...
        }
    }
    """
    fields = api.bitable_list_fields(app_token, table_id)
    records = api.bitable_list_all_records(app_token, table_id, filter_str=filter_str)

    field_names = [f.get("field_name", "") for f in fields]
    field_types = {f.get("field_name", ""): f.get("type", 0) for f in fields}

    # 提取纯文本记录
    clean_records = []
    for r in records:
        row = {}
        for fname in field_names:
            raw = r.get("fields", {}).get(fname)
            row[fname] = _extract_display_value(raw, field_types.get(fname, 0))
        clean_records.append(row)

    ctx: Dict[str, Any] = {
        "records": clean_records,
        "total": len(clean_records),
        "fields": field_names,
    }

    # 分组
    if group_by and group_by in field_names:
        groups: Dict[str, List] = {}
        for row in clean_records:
            key = str(row.get(group_by, "未分类"))
            groups.setdefault(key, []).append(row)
        ctx["groups"] = groups

    # 自动统计：单选字段做分布，数值字段做汇总
    summary: Dict[str, Any] = {"total": len(clean_records)}
    for fname, ftype in field_types.items():
        values = [r.get(fname) for r in clean_records if r.get(fname)]
        if ftype == 3:  # SingleSelect
            dist = {}
            for v in values:
                dist[str(v)] = dist.get(str(v), 0) + 1
            summary[f"by_{fname}"] = dist
        elif ftype == 2:  # Number
            nums = []
            for v in values:
                if isinstance(v, (int, float)):
                    nums.append(v)
                elif isinstance(v, str):
                    try:
                        nums.append(float(v))
                    except ValueError:
                        pass
            if nums:
                summary[f"{fname}_sum"] = round(sum(nums), 2)
                summary[f"{fname}_avg"] = round(sum(nums) / len(nums), 2)
                summary[f"{fname}_max"] = max(nums)
                summary[f"{fname}_min"] = min(nums)
    ctx["summary"] = summary

    # 合并额外上下文
    if extra:
        ctx.update(extra)

    return ctx


def _extract_display_value(raw: Any, ftype: int) -> Any:
    """从飞书字段原始值提取可显示的值"""
    if raw is None:
        return None
    if isinstance(raw, (str, int, float, bool)):
        return raw
    if isinstance(raw, list):
        # 富文本 / 多选 / 人员
        if not raw:
            return None
        first = raw[0]
        if isinstance(first, dict):
            if "text" in first:  # 富文本
                return "".join(item.get("text", "") for item in raw)
            if "name" in first:  # 人员
                return ", ".join(item.get("name", "") for item in raw)
            if "id" in first:  # 人员 (open_id)
                return ", ".join(item.get("name", item.get("id", "")) for item in raw)
        # 多选字符串列表
        return [str(v) for v in raw]
    if isinstance(raw, dict):
        if "text" in raw:
            return raw["text"]
        if "link" in raw:
            return raw["link"]
    return str(raw)


# ============================================================
# 文档生成
# ============================================================

def generate_doc(
    template_path: str,
    context: Dict[str, Any],
    title: Optional[str] = None,
    folder_token: Optional[str] = None,
    output_local: Optional[str] = None,
) -> Dict[str, str]:
    """从模板 + 上下文生成飞书文档
    
    Args:
        template_path: 模板文件路径 (.md)
        context: 模板变量上下文
        title: 文档标题（默认从模板第一行提取）
        folder_token: 飞书文件夹 token（可选）
        output_local: 同时保存本地文件路径（可选）
    
    Returns:
        {"doc_token": "xxx", "url": "https://...", "title": "xxx"}
    """
    with open(template_path, "r", encoding="utf-8") as f:
        template = f.read()

    rendered = render_template(template, context)

    # 提取标题
    if not title:
        first_line = rendered.split("\n")[0].strip()
        if first_line.startswith("#"):
            title = first_line.lstrip("#").strip()
        else:
            title = f"报告_{datetime.now().strftime('%Y%m%d_%H%M')}"

    # 保存本地副本
    if output_local:
        os.makedirs(os.path.dirname(output_local) or ".", exist_ok=True)
        with open(output_local, "w", encoding="utf-8") as f:
            f.write(rendered)

    # 创建飞书文档
    doc_data = api.docx_create_document(title, folder_token)
    doc_token = doc_data.get("document", {}).get("document_id", "")

    if not doc_token:
        raise Exception(f"创建文档失败: {doc_data}")

    # 写入内容：将 markdown 转为飞书 blocks，分批写入（每批最多 50 个）
    blocks = _markdown_to_blocks(rendered)
    BATCH_SIZE = 50
    for i in range(0, len(blocks), BATCH_SIZE):
        chunk = blocks[i : i + BATCH_SIZE]
        api.docx_create_block(doc_token, doc_token, chunk)
        if i + BATCH_SIZE < len(blocks):
            import time
            time.sleep(0.3)  # 避免限流

    url = f"https://my.feishu.cn/docx/{doc_token}"
    return {"doc_token": doc_token, "url": url, "title": title}


def _markdown_to_blocks(md: str) -> List[Dict]:
    """将 Markdown 转为飞书 Block 结构
    
    支持: 标题(h1-h6), 段落, 无序列表, 有序列表, 分割线, 表格
    """
    blocks = []
    lines = md.split("\n")
    i = 0

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # 空行跳过
        if not stripped:
            i += 1
            continue

        # 分割线
        if stripped in ("---", "***", "___"):
            blocks.append({"block_type": 22, "divider": {}})
            i += 1
            continue

        # 标题
        heading_match = re.match(r'^(#{1,6})\s+(.+)$', stripped)
        if heading_match:
            level = len(heading_match.group(1))
            text = heading_match.group(2)
            # 飞书 heading block_type: 3=h1, 4=h2, ..., 11=h9
            block_type = 2 + level
            blocks.append({
                "block_type": block_type,
                f"heading{level}": {
                    "elements": [{"text_run": {"content": text}}]
                }
            })
            i += 1
            continue

        # 无序列表
        if re.match(r'^[-*+]\s+', stripped):
            text = re.sub(r'^[-*+]\s+', '', stripped)
            blocks.append({
                "block_type": 2,
                "text": {
                    "elements": [{"text_run": {"content": text}}],
                    "style": {"list": "bullet"}
                }
            })
            i += 1
            continue

        # 有序列表
        ol_match = re.match(r'^(\d+)\.\s+(.+)$', stripped)
        if ol_match:
            text = ol_match.group(2)
            blocks.append({
                "block_type": 2,
                "text": {
                    "elements": [{"text_run": {"content": text}}],
                    "style": {"list": "number"}
                }
            })
            i += 1
            continue

        # 表格：检测 | 开头的连续行
        if stripped.startswith("|"):
            table_lines = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                table_lines.append(lines[i].strip())
                i += 1
            table_block = _parse_table(table_lines)
            if table_block:
                blocks.append(table_block)
            continue

        # 普通段落
        blocks.append({
            "block_type": 2,  # text
            "text": {
                "elements": [{"text_run": {"content": stripped}}]
            }
        })
        i += 1

    return blocks


def _parse_table(lines: List[str]) -> Optional[Dict]:
    """解析 Markdown 表格为飞书 table block
    
    飞书 table block 结构比较特殊，需要先创建 table 再填充 cells。
    这里简化处理：将表格转为文本段落（飞书 API 创建表格较复杂）。
    """
    if len(lines) < 2:
        return None

    # 解析表头和数据行
    rows = []
    for line in lines:
        # 跳过分隔行 |---|---|
        if re.match(r'^\|[\s\-:|]+\|$', line):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        rows.append(cells)

    if not rows:
        return None

    # 转为格式化文本（飞书 API 直接创建表格需要多步操作，MVP 先用文本）
    text_lines = []
    header = rows[0]
    text_lines.append(" | ".join(header))
    text_lines.append("-" * (len(" | ".join(header))))
    for row in rows[1:]:
        # 补齐列数
        while len(row) < len(header):
            row.append("")
        text_lines.append(" | ".join(row[:len(header)]))

    return {
        "block_type": 2,
        "text": {
            "elements": [{"text_run": {"content": "\n".join(text_lines)}}]
        }
    }


# ============================================================
# 快捷工作流：Bitable → 文档（一步到位）
# ============================================================

def bitable_to_doc(
    app_token: str,
    table_id: str,
    template_path: str,
    title: Optional[str] = None,
    group_by: Optional[str] = None,
    filter_str: Optional[str] = None,
    folder_token: Optional[str] = None,
    output_local: Optional[str] = None,
    extra_context: Optional[Dict] = None,
) -> Dict[str, str]:
    """一步完成：Bitable 数据 → 模板渲染 → 飞书文档
    
    这是最常用的入口函数。
    """
    ctx = build_context_from_bitable(
        app_token, table_id,
        group_by=group_by,
        filter_str=filter_str,
        extra=extra_context,
    )
    return generate_doc(
        template_path, ctx,
        title=title,
        folder_token=folder_token,
        output_local=output_local,
    )


# ============================================================
# CLI
# ============================================================

def main():
    parser = argparse.ArgumentParser(description="飞书文档工作流引擎")
    sub = parser.add_subparsers(dest="command", required=True)

    # render — 纯模板渲染（不创建飞书文档）
    p_render = sub.add_parser("render", help="渲染模板到本地文件")
    p_render.add_argument("--template", required=True, help="模板文件路径")
    p_render.add_argument("--context", help="上下文 JSON 文件")
    p_render.add_argument("--output", default="-", help="输出文件（- 为 stdout）")

    # generate — Bitable 数据 → 飞书文档
    p_gen = sub.add_parser("generate", help="从 Bitable 数据生成飞书文档")
    p_gen.add_argument("--app", required=True, help="Bitable app token")
    p_gen.add_argument("--table", required=True, help="Table ID")
    p_gen.add_argument("--template", required=True, help="模板文件路径")
    p_gen.add_argument("--title", help="文档标题")
    p_gen.add_argument("--group-by", help="分组字段")
    p_gen.add_argument("--filter", help="过滤条件")
    p_gen.add_argument("--folder", help="飞书文件夹 token")
    p_gen.add_argument("--local", help="同时保存本地副本路径")
    p_gen.add_argument("--extra", help="额外上下文 JSON 字符串")

    # context — 仅提取 Bitable 上下文（调试用）
    p_ctx = sub.add_parser("context", help="提取 Bitable 数据上下文")
    p_ctx.add_argument("--app", required=True, help="Bitable app token")
    p_ctx.add_argument("--table", required=True, help="Table ID")
    p_ctx.add_argument("--group-by", help="分组字段")
    p_ctx.add_argument("--filter", help="过滤条件")

    args = parser.parse_args()

    if args.command == "render":
        with open(args.template, "r", encoding="utf-8") as f:
            template = f.read()
        ctx = {}
        if args.context:
            with open(args.context, "r", encoding="utf-8") as f:
                ctx = json.load(f)
        rendered = render_template(template, ctx)
        if args.output == "-":
            print(rendered)
        else:
            with open(args.output, "w", encoding="utf-8") as f:
                f.write(rendered)
            print(f"已保存: {args.output}")

    elif args.command == "generate":
        extra = json.loads(args.extra) if args.extra else None
        result = bitable_to_doc(
            args.app, args.table, args.template,
            title=args.title,
            group_by=args.group_by,
            filter_str=args.filter,
            folder_token=args.folder,
            output_local=args.local,
            extra_context=extra,
        )
        print(json.dumps(result, ensure_ascii=False, indent=2))

    elif args.command == "context":
        ctx = build_context_from_bitable(
            args.app, args.table,
            group_by=args.group_by,
            filter_str=args.filter,
        )
        print(json.dumps(ctx, ensure_ascii=False, indent=2, default=str))


if __name__ == "__main__":
    main()
```

### scripts/feishu_api.py

```python
"""
feishu_api.py — 飞书 API 封装层
Token 管理 + 核心 API 调用封装
"""

import os
import time
import json
import requests
from typing import Optional, Dict, List, Any

# 飞书应用凭证（延迟检查，允许 demo 模式不配置凭证）
APP_ID = os.environ.get("FEISHU_APP_ID", "")
APP_SECRET = os.environ.get("FEISHU_APP_SECRET", "")

BASE_URL = "https://open.feishu.cn/open-apis"


def _check_creds():
    """调用 API 前检查凭证是否已配置"""
    global APP_ID, APP_SECRET
    APP_ID = os.environ.get("FEISHU_APP_ID", APP_ID)
    APP_SECRET = os.environ.get("FEISHU_APP_SECRET", APP_SECRET)
    if not APP_ID or not APP_SECRET:
        raise EnvironmentError(
            "请设置环境变量 FEISHU_APP_ID 和 FEISHU_APP_SECRET。\n"
            "export FEISHU_APP_ID=cli_xxx\n"
            "export FEISHU_APP_SECRET=xxx"
        )

# Token 缓存
_token_cache = {"token": None, "expires_at": 0}


def get_token() -> str:
    """获取 tenant_access_token，自动缓存和刷新"""
    _check_creds()
    now = time.time()
    if _token_cache["token"] and _token_cache["expires_at"] > now + 60:
        return _token_cache["token"]

    resp = requests.post(
        f"{BASE_URL}/auth/v3/tenant_access_token/internal",
        json={"app_id": APP_ID, "app_secret": APP_SECRET},
        timeout=10,
    )
    resp.raise_for_status()
    data = resp.json()
    if data.get("code") != 0:
        raise Exception(f"获取 token 失败: {data}")

    _token_cache["token"] = data["tenant_access_token"]
    _token_cache["expires_at"] = now + data.get("expire", 7200)
    return _token_cache["token"]


def _headers() -> Dict[str, str]:
    return {
        "Authorization": f"Bearer {get_token()}",
        "Content-Type": "application/json",
    }


def _get(path: str, params: Optional[Dict] = None) -> Dict:
    resp = requests.get(f"{BASE_URL}{path}", headers=_headers(), params=params, timeout=30)
    resp.raise_for_status()
    data = resp.json()
    if data.get("code") != 0:
        raise Exception(f"API 错误 [{path}]: {data.get('msg', data)}")
    return data.get("data", {})


def _post(path: str, body: Optional[Dict] = None) -> Dict:
    resp = requests.post(f"{BASE_URL}{path}", headers=_headers(), json=body or {}, timeout=30)
    resp.raise_for_status()
    data = resp.json()
    if data.get("code") != 0:
        raise Exception(f"API 错误 [{path}]: {data.get('msg', data)}")
    return data.get("data", {})


def _put(path: str, body: Optional[Dict] = None) -> Dict:
    resp = requests.put(f"{BASE_URL}{path}", headers=_headers(), json=body or {}, timeout=30)
    resp.raise_for_status()
    data = resp.json()
    if data.get("code") != 0:
        raise Exception(f"API 错误 [{path}]: {data.get('msg', data)}")
    return data.get("data", {})


def _delete(path: str) -> Dict:
    resp = requests.delete(f"{BASE_URL}{path}", headers=_headers(), timeout=30)
    resp.raise_for_status()
    data = resp.json()
    if data.get("code") != 0:
        raise Exception(f"API 错误 [{path}]: {data.get('msg', data)}")
    return data.get("data", {})


# ============================================================
# Bitable API
# ============================================================

def bitable_list_tables(app_token: str) -> List[Dict]:
    """列出多维表格的所有数据表"""
    data = _get(f"/bitable/v1/apps/{app_token}/tables")
    return data.get("items", [])


def bitable_list_fields(app_token: str, table_id: str) -> List[Dict]:
    """列出数据表的所有字段"""
    data = _get(f"/bitable/v1/apps/{app_token}/tables/{table_id}/fields")
    return data.get("items", [])


def bitable_list_records(
    app_token: str,
    table_id: str,
    page_size: int = 100,
    page_token: Optional[str] = None,
    filter_str: Optional[str] = None,
    sort_str: Optional[str] = None,
) -> Dict:
    """列出记录，支持分页、过滤、排序"""
    params = {"page_size": page_size}
    if page_token:
        params["page_token"] = page_token
    if filter_str:
        params["filter"] = filter_str
    if sort_str:
        params["sort"] = sort_str
    return _get(f"/bitable/v1/apps/{app_token}/tables/{table_id}/records", params)


def bitable_list_all_records(
    app_token: str,
    table_id: str,
    filter_str: Optional[str] = None,
    sort_str: Optional[str] = None,
) -> List[Dict]:
    """列出所有记录（自动分页）"""
    all_records = []
    page_token = None
    while True:
        data = bitable_list_records(app_token, table_id, 500, page_token, filter_str, sort_str)
        items = data.get("items", [])
        all_records.extend(items)
        if not data.get("has_more"):
            break
        page_token = data.get("page_token")
    return all_records


def bitable_create_record(app_token: str, table_id: str, fields: Dict) -> Dict:
    """创建单条记录"""
    return _post(
        f"/bitable/v1/apps/{app_token}/tables/{table_id}/records",
        {"fields": fields},
    )


def bitable_batch_create_records(app_token: str, table_id: str, records: List[Dict]) -> Dict:
    """批量创建记录（单次最多 500 条）"""
    return _post(
        f"/bitable/v1/apps/{app_token}/tables/{table_id}/records/batch_create",
        {"records": [{"fields": r} for r in records]},
    )


def bitable_update_record(app_token: str, table_id: str, record_id: str, fields: Dict) -> Dict:
    """更新单条记录"""
    return _put(
        f"/bitable/v1/apps/{app_token}/tables/{table_id}/records/{record_id}",
        {"fields": fields},
    )


def bitable_batch_update_records(app_token: str, table_id: str, records: List[Dict]) -> Dict:
    """批量更新记录（单次最多 500 条）
    records: [{"record_id": "xxx", "fields": {...}}, ...]
    """
    return _post(
        f"/bitable/v1/apps/{app_token}/tables/{table_id}/records/batch_update",
        {"records": records},
    )


def bitable_delete_record(app_token: str, table_id: str, record_id: str) -> Dict:
    """删除单条记录"""
    return _delete(f"/bitable/v1/apps/{app_token}/tables/{table_id}/records/{record_id}")


def bitable_batch_delete_records(app_token: str, table_id: str, record_ids: List[str]) -> Dict:
    """批量删除记录（单次最多 500 条）"""
    return _post(
        f"/bitable/v1/apps/{app_token}/tables/{table_id}/records/batch_delete",
        {"records": record_ids},
    )


# ============================================================
# Docx API
# ============================================================

def docx_get_document(doc_token: str) -> Dict:
    """获取文档元信息"""
    return _get(f"/docx/v1/documents/{doc_token}")


def docx_get_content(doc_token: str) -> Dict:
    """获取文档全部内容（blocks）"""
    return _get(f"/docx/v1/documents/{doc_token}/raw_content")


def docx_list_blocks(doc_token: str) -> List[Dict]:
    """列出文档所有 blocks"""
    all_blocks = []
    page_token = None
    while True:
        params = {"page_size": 500}
        if page_token:
            params["page_token"] = page_token
        data = _get(f"/docx/v1/documents/{doc_token}/blocks", params)
        all_blocks.extend(data.get("items", []))
        if not data.get("has_more"):
            break
        page_token = data.get("page_token")
    return all_blocks


def docx_create_block(doc_token: str, parent_id: str, children: List[Dict], index: int = -1) -> Dict:
    """在指定位置插入 block"""
    body = {"children": children}
    if index >= 0:
        body["index"] = index
    return _post(f"/docx/v1/documents/{doc_token}/blocks/{parent_id}/children", body)


def docx_update_block(doc_token: str, block_id: str, update_body: Dict) -> Dict:
    """更新 block 内容"""
    return _put(f"/docx/v1/documents/{doc_token}/blocks/{block_id}", update_body)


def docx_delete_block(doc_token: str, parent_id: str, block_id: str) -> Dict:
    """删除 block"""
    return _delete(f"/docx/v1/documents/{doc_token}/blocks/{parent_id}/children/{block_id}")


def docx_create_document(title: str, folder_token: Optional[str] = None) -> Dict:
    """创建新文档"""
    body = {"title": title}
    if folder_token:
        body["folder_token"] = folder_token
    return _post("/docx/v1/documents", body)


# ============================================================
# Wiki API
# ============================================================

def wiki_list_spaces() -> List[Dict]:
    """列出所有知识库"""
    data = _get("/wiki/v2/spaces", {"page_size": 50})
    return data.get("items", [])


def wiki_get_node(token: str) -> Dict:
    """获取知识库节点信息"""
    return _get(f"/wiki/v2/spaces/get_node", {"token": token})


def wiki_list_nodes(space_id: str, parent_node_token: Optional[str] = None) -> List[Dict]:
    """列出知识库节点"""
    params = {"page_size": 50}
    if parent_node_token:
        params["parent_node_token"] = parent_node_token
    data = _get(f"/wiki/v2/spaces/{space_id}/nodes", params)
    return data.get("items", [])


# ============================================================
# Drive API
# ============================================================

def drive_list_files(folder_token: Optional[str] = None) -> List[Dict]:
    """列出文件夹内容"""
    params = {"page_size": 50}
    if folder_token:
        params["folder_token"] = folder_token
    data = _get("/drive/v1/files", params)
    return data.get("files", [])


def drive_create_folder(name: str, folder_token: Optional[str] = None) -> Dict:
    """创建文件夹"""
    body = {"name": name, "folder_token": folder_token or ""}
    return _post("/drive/v1/files/create_folder", body)
```

### scripts/report_generator.py

```python
#!/usr/bin/env python3
"""
report_generator.py — 定时报告生成器
支持多种报告类型（审计/数据摘要/自定义模板），可通过 YAML 配置调度。
设计为 cron job 或 CLI 直接调用。

用法:
  # 从调度配置运行所有到期任务
  python3 report_generator.py run --schedule schedule.yaml

  # 运行指定任务
  python3 report_generator.py run --schedule schedule.yaml --job daily_audit

  # 列出所有任务
  python3 report_generator.py list --schedule schedule.yaml

  # 单次审计报告（不需要调度配置）
  python3 report_generator.py audit --demo --output report.md

  # 单次模板报告
  python3 report_generator.py template --app <token> --table <id> --template <path> --publish
"""

import argparse
import json
import os
import sys
import time
import yaml
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any

# 添加脚本目录到 path
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)

# 默认路径
CONFIGS_DIR = os.path.join(SCRIPT_DIR, "..", "configs")
TEMPLATES_DIR = os.path.join(SCRIPT_DIR, "..", "templates")
STATE_FILE = os.path.join(SCRIPT_DIR, "..", ".report_state.json")

# 延迟导入缓存
_modules = {}


def _import(name: str):
    """按需导入模块，自动处理飞书凭证缺失的情况"""
    if name in _modules:
        return _modules[name]
    patched = False
    if not os.environ.get("FEISHU_APP_ID"):
        os.environ["FEISHU_APP_ID"] = "_placeholder_"
        os.environ["FEISHU_APP_SECRET"] = "_placeholder_"
        patched = True
    mod = __import__(name)
    _modules[name] = mod
    if patched:
        os.environ.pop("FEISHU_APP_ID", None)
        os.environ.pop("FEISHU_APP_SECRET", None)
    return mod


# ============================================================
# 调度状态管理
# ============================================================

def load_state() -> Dict:
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_state(state: Dict):
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)


def is_job_due(job: Dict, state: Dict) -> bool:
    """检查任务是否到期

    schedule 格式:
      frequency: daily | weekly | monthly | hourly
      time: "09:00"
      day_of_week: 1        # weekly: 周一=1 ... 周日=7
      day_of_month: 1       # monthly: 每月几号
      interval_hours: 4     # hourly: 间隔小时数
    """
    job_id = job["id"]
    schedule = job.get("schedule", {})
    freq = schedule.get("frequency", "daily")
    now = datetime.now()

    last_run_str = state.get(job_id, {}).get("last_run")
    last_run = datetime.fromisoformat(last_run_str) if last_run_str else None

    if freq == "hourly":
        interval = schedule.get("interval_hours", 1)
        if not last_run:
            return True
        return (now - last_run).total_seconds() >= interval * 3600

    if freq == "daily":
        h, m = map(int, schedule.get("time", "09:00").split(":"))
        if now < now.replace(hour=h, minute=m, second=0, microsecond=0):
            return False
        return not (last_run and last_run.date() == now.date())

    if freq == "weekly":
        dow = schedule.get("day_of_week", 1)
        if now.isoweekday() != dow:
            return False
        h, m = map(int, schedule.get("time", "09:00").split(":"))
        if now < now.replace(hour=h, minute=m, second=0, microsecond=0):
            return False
        return not (last_run and last_run.date() == now.date())

    if freq == "monthly":
        dom = schedule.get("day_of_month", 1)
        if now.day != dom:
            return False
        h, m = map(int, schedule.get("time", "09:00").split(":"))
        if now < now.replace(hour=h, minute=m, second=0, microsecond=0):
            return False
        return not (last_run and last_run.date() == now.date())

    return False


# ============================================================
# 报告执行器
# ============================================================

def run_audit_report(job: Dict) -> Dict:
    """执行审计报告

    params: app_token, sales_table, config, folder_token,
            publish(bool), output_local, use_demo(bool)
    """
    ra = _import("retail_audit")
    params = job.get("params", {})
    use_demo = params.get("use_demo", False)

    config_path = params.get("config")
    if config_path and not os.path.isabs(config_path):
        config_path = os.path.join(CONFIGS_DIR, config_path)
    cfg = ra.load_config(config_path)

    if use_demo:
        stores = ra.generate_demo_data(50)
        data_source = "Demo 模拟数据（50家门店）"
    else:
        api = _import("feishu_api")
        app_token = params["app_token"]
        sales_table = params["sales_table"]
        records = api.bitable_list_all_records(app_token, sales_table)
        stores = [r.get("fields", {}) for r in records]
        data_source = f"Bitable {app_token}/{sales_table}（{len(stores)} 家门店）"

    result = ra.run_audit(stores, config=cfg)
    md = ra.generate_report_markdown(result)

    output = {
        "type": "audit",
        "data_source": data_source,
        "summary": result["summary"],
        "store_count": result["total_stores"],
    }

    local_path = params.get("output_local")
    if local_path:
        os.makedirs(os.path.dirname(local_path) or ".", exist_ok=True)
        with open(local_path, "w", encoding="utf-8") as f:
            f.write(md)
        output["local_path"] = local_path

    if params.get("publish", False):
        doc_token = ra.publish_report_to_feishu(md, folder_token=params.get("folder_token"))
        output["doc_token"] = doc_token
        output["url"] = f"https://my.feishu.cn/docx/{doc_token}"

    return output


def run_template_report(job: Dict) -> Dict:
    """执行模板报告

    params: app_token, table_id, template, title, group_by,
            filter, folder_token, publish(bool), output_local, extra_context
    """
    dw = _import("doc_workflow")
    params = job.get("params", {})

    template_path = params["template"]
    if not os.path.isabs(template_path):
        template_path = os.path.join(TEMPLATES_DIR, template_path)
    if not os.path.exists(template_path):
        raise FileNotFoundError(f"模板文件不存在: {template_path}")

    app_token = params["app_token"]
    table_id = params["table_id"]
    output = {"type": "template", "template": template_path}

    if params.get("publish", False):
        result = dw.bitable_to_doc(
            app_token, table_id, template_path,
            title=params.get("title"),
            group_by=params.get("group_by"),
            filter_str=params.get("filter"),
            folder_token=params.get("folder_token"),
            output_local=params.get("output_local"),
            extra_context=params.get("extra_context"),
        )
        output.update(result)
    else:
        ctx = dw.build_context_from_bitable(
            app_token, table_id,
            group_by=params.get("group_by"),
            filter_str=params.get("filter"),
            extra=params.get("extra_context"),
        )
        with open(template_path, "r", encoding="utf-8") as f:
            template = f.read()
        rendered = dw.render_template(template, ctx)

        local_path = params.get("output_local")
        if local_path:
            os.makedirs(os.path.dirname(local_path) or ".", exist_ok=True)
            with open(local_path, "w", encoding="utf-8") as f:
                f.write(rendered)
            output["local_path"] = local_path
        else:
            output["content"] = rendered

    return output


def run_custom_report(job: Dict) -> Dict:
    """执行自定义脚本报告

    params: script, args(list)
    """
    import subprocess
    params = job.get("params", {})
    script = params["script"]
    if not os.path.isabs(script):
        script = os.path.join(SCRIPT_DIR, script)

    cmd = [sys.executable, script] + params.get("args", [])
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
    return {
        "type": "custom",
        "script": script,
        "returncode": result.returncode,
        "stdout": result.stdout[-2000:] if result.stdout else "",
        "stderr": result.stderr[-1000:] if result.stderr else "",
    }


REPORT_RUNNERS = {
    "audit": run_audit_report,
    "template": run_template_report,
    "custom": run_custom_report,
}


# ============================================================
# 调度引擎
# ============================================================

def load_schedule(path: str) -> List[Dict]:
    with open(path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    jobs = data.get("jobs", [])
    for job in jobs:
        if "id" not in job:
            job["id"] = job.get("name", "unnamed").replace(" ", "_").lower()
    return jobs


def run_due_jobs(schedule_path: str, force_job: Optional[str] = None) -> List[Dict]:
    """运行所有到期任务（或 force_job 指定的单个任务）"""
    jobs = load_schedule(schedule_path)
    state = load_state()
    results = []

    for job in jobs:
        if not job.get("enabled", True):
            continue
        job_id = job["id"]
        if force_job and job_id != force_job:
            continue
        if not force_job and not is_job_due(job, state):
            continue

        runner = REPORT_RUNNERS.get(job.get("type", "audit"))
        if not runner:
            print(f"❌ 未知报告类型: {job.get('type')} (job: {job_id})", file=sys.stderr)
            continue

        print(f"▶ 执行任务: {job.get('name', job_id)} ({job.get('type', 'audit')})", flush=True)
        start = time.time()

        try:
            output = runner(job)
            elapsed = time.time() - start
            output.update({"job_id": job_id, "elapsed_seconds": round(elapsed, 1), "status": "success"})
            results.append(output)
            state[job_id] = {"last_run": datetime.now().isoformat(), "last_status": "success", "last_elapsed": round(elapsed, 1)}
            url = output.get("url", "")
            print(f"  ✅ 完成 ({elapsed:.1f}s){' → ' + url if url else ''}", flush=True)
        except Exception as e:
            elapsed = time.time() - start
            err = str(e)
            results.append({"job_id": job_id, "status": "error", "error": err, "elapsed_seconds": round(elapsed, 1)})
            state[job_id] = {"last_run": datetime.now().isoformat(), "last_status": "error", "last_error": err[:500]}
            print(f"  ❌ 失败: {err[:200]}", file=sys.stderr, flush=True)

    save_state(state)
    return results


def list_jobs(schedule_path: str):
    jobs = load_schedule(schedule_path)
    state = load_state()
    print(f"配置: {schedule_path}")
    print(f"任务数量: {len(jobs)}\n")
    for job in jobs:
        job_id = job["id"]
        enabled = "✅" if job.get("enabled", True) else "⏸️"
        schedule = job.get("schedule", {})
        job_state = state.get(job_id, {})
        due = " 📌 到期" if is_job_due(job, state) else ""
        print(f"  {enabled} {job.get('name', job_id)}")
        print(f"     ID: {job_id} | 类型: {job.get('type', 'audit')} | 频率: {schedule.get('frequency', 'daily')} {schedule.get('time', '')}")
        print(f"     上次: {job_state.get('last_run', '从未运行')} ({job_state.get('last_status', '-')}){due}\n")


# ============================================================
# CLI
# ============================================================

def main():
    parser = argparse.ArgumentParser(description="定时报告生成器")
    sub = parser.add_subparsers(dest="command", required=True)

    p_run = sub.add_parser("run", help="运行调度任务")
    p_run.add_argument("--schedule", required=True, help="调度配置文件 (YAML)")
    p_run.add_argument("--job", help="只运行指定任务 ID")
    p_run.add_argument("--json", action="store_true", help="JSON 格式输出")

    p_list = sub.add_parser("list", help="列出所有任务")
    p_list.add_argument("--schedule", required=True, help="调度配置文件 (YAML)")

    p_audit = sub.add_parser("audit", help="单次审计报告")
    p_audit.add_argument("--app", help="Bitable app token")
    p_audit.add_argument("--table", help="销售数据表 ID")
    p_audit.add_argument("--config", help="审计规则配置文件")
    p_audit.add_argument("--publish", action="store_true", help="发布到飞书")
    p_audit.add_argument("--folder", help="飞书文件夹 token")
    p_audit.add_argument("--output", help="本地保存路径")
    p_audit.add_argument("--demo", action="store_true", help="使用模拟数据")

    p_tpl = sub.add_parser("template", help="单次模板报告")
    p_tpl.add_argument("--app", required=True, help="Bitable app token")
    p_tpl.add_argument("--table", required=True, help="数据表 ID")
    p_tpl.add_argument("--template", required=True, help="模板文件路径")
    p_tpl.add_argument("--title", help="文档标题")
    p_tpl.add_argument("--group-by", help="分组字段")
    p_tpl.add_argument("--filter", help="过滤条件")
    p_tpl.add_argument("--publish", action="store_true", help="发布到飞书")
    p_tpl.add_argument("--folder", help="飞书文件夹 token")
    p_tpl.add_argument("--output", help="本地保存路径")

    sub.add_parser("status", help="查看运行状态")

    args = parser.parse_args()

    if args.command == "run":
        results = run_due_jobs(args.schedule, force_job=args.job)
        if args.json:
            print(json.dumps(results, ensure_ascii=False, indent=2))
        elif not results:
            print("没有到期任务需要执行。")

    elif args.command == "list":
        list_jobs(args.schedule)

    elif args.command == "audit":
        job = {"id": "cli_audit", "type": "audit", "params": {
            "use_demo": args.demo, "publish": args.publish,
            "output_local": args.output, "folder_token": args.folder, "config": args.config,
        }}
        if args.app:
            job["params"]["app_token"] = args.app
        if args.table:
            job["params"]["sales_table"] = args.table
        print(json.dumps(run_audit_report(job), ensure_ascii=False, indent=2))

    elif args.command == "template":
        job = {"id": "cli_template", "type": "template", "params": {
            "app_token": args.app, "table_id": args.table, "template": args.template,
            "title": args.title, "group_by": args.group_by, "filter": args.filter,
            "publish": args.publish, "folder_token": args.folder, "output_local": args.output,
        }}
        print(json.dumps(run_template_report(job), ensure_ascii=False, indent=2))

    elif args.command == "status":
        state = load_state()
        if not state:
            print("暂无运行记录。")
        else:
            print("运行状态:")
            for job_id, info in sorted(state.items()):
                emoji = "✅" if info.get("last_status") == "success" else "❌"
                print(f"  {emoji} {job_id}")
                print(f"     上次运行: {info.get('last_run', '-')}")
                if info.get("last_error"):
                    print(f"     错误: {info['last_error'][:100]}")
                print()


if __name__ == "__main__":
    main()
```

### scripts/retail_audit.py

```python
#!/usr/bin/env python3
"""
retail_audit.py — 零售运营审计内核
从多维表格数据中自动识别异常，生成诊断报告
支持 YAML 配置化规则（不同行业不同阈值）
"""

import json
import os
import sys
import yaml
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple, Any

# 添加脚本目录到 path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import feishu_api as api

# 默认配置路径
CONFIGS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "configs")
DEFAULT_CONFIG = os.path.join(CONFIGS_DIR, "retail_default.yaml")


# ============================================================
# 配置加载
# ============================================================

def load_config(config_path: Optional[str] = None) -> Dict:
    """加载审计规则配置（YAML）"""
    path = config_path or DEFAULT_CONFIG
    if not os.path.exists(path):
        print(f"⚠️ 配置文件不存在: {path}，使用内置默认值", file=sys.stderr)
        return _builtin_defaults()
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _builtin_defaults() -> Dict:
    """内置默认配置（无 YAML 文件时的兜底）"""
    return {
        "industry": "通用零售",
        "rules": {
            "sell_through_high": {"enabled": True, "level": "critical", "name": "售罄率过高", "description": "库存即将售罄", "thresholds": {"sell_through_min": 0.85, "days_left_max": 3}},
            "sell_through_low": {"enabled": True, "level": "warning", "name": "售罄率过低", "description": "商品滞销", "thresholds": {"sell_through_max": 0.20, "days_on_shelf_min": 14}},
            "target_achievement_low": {"enabled": True, "level": "critical", "name": "目标达成率不足", "description": "销售严重落后于目标", "thresholds": {"achievement_min": 0.60}},
            "negative_inventory": {"enabled": True, "level": "critical", "name": "负库存", "description": "系统库存为负", "thresholds": {}},
            "zero_sales": {"enabled": True, "level": "critical", "name": "零销售", "description": "营业日无任何销售", "thresholds": {}},
            "inventory_turnover_slow": {"enabled": True, "level": "warning", "name": "库存周转过慢", "description": "资金占用过大", "thresholds": {"turnover_days_max": 45}},
            "low_sell_rate": {"enabled": True, "level": "warning", "name": "动销率过低", "description": "大量SKU无销售", "thresholds": {"sell_rate_min": 0.60}},
        },
        "field_mapping": {
            "store_name": "门店名称", "initial_stock": "期初库存", "sold_qty": "销售数量",
            "current_stock": "当前库存", "days_on_shelf": "上架天数", "actual_sales": "实际销售额",
            "target_sales": "目标销售额", "total_sku": "总SKU数", "active_sku": "有销SKU数",
            "avg_inventory_value": "平均库存金额", "daily_cogs": "日均销售成本", "status": "营业状态",
        },
        "scoring": {"critical_penalty": 25, "warning_penalty": 10, "info_penalty": 3},
    }


def _field(store: Dict, fm: Dict, key: str, default=0):
    """通过字段映射从门店数据中取值"""
    field_name = fm.get(key, key)
    return store.get(field_name, default)


# ============================================================
# 可配置审计规则（从 YAML 驱动）
# ============================================================

RULE_CHECKERS: Dict[str, Any] = {}


def rule_checker(key: str):
    """装饰器：注册规则检查函数"""
    def decorator(fn):
        RULE_CHECKERS[key] = fn
        return fn
    return decorator


@rule_checker("sell_through_high")
def _check_sell_through_high(store: Dict, ctx: Dict, t: Dict, fm: Dict) -> Optional[Dict]:
    initial_stock = _field(store, fm, "initial_stock")
    sold = _field(store, fm, "sold_qty")
    current_stock = _field(store, fm, "current_stock", initial_stock - sold)
    if initial_stock <= 0:
        return None
    sell_through = sold / initial_stock
    daily_avg = ctx.get("daily_avg_sold", sold)
    days_left = current_stock / daily_avg if daily_avg > 0 else 999
    if sell_through > t.get("sell_through_min", 0.85) and days_left < t.get("days_left_max", 3):
        return {
            "指标": f"售罄率 {sell_through:.0%}",
            "详情": f"剩余库存 {current_stock} 件，预计 {days_left:.1f} 天售罄",
            "建议": "⚠️ 立即补货或从低动销门店调拨",
        }
    return None


@rule_checker("sell_through_low")
def _check_sell_through_low(store: Dict, ctx: Dict, t: Dict, fm: Dict) -> Optional[Dict]:
    initial_stock = _field(store, fm, "initial_stock")
    sold = _field(store, fm, "sold_qty")
    days_on_shelf = _field(store, fm, "days_on_shelf", 14)
    if initial_stock <= 0:
        return None
    sell_through = sold / initial_stock
    if sell_through < t.get("sell_through_max", 0.20) and days_on_shelf >= t.get("days_on_shelf_min", 14):
        return {
            "指标": f"售罄率 {sell_through:.0%}（上架 {days_on_shelf} 天）",
            "详情": f"已售 {sold} / 期初 {initial_stock}",
            "建议": "⚠️ 滞销预警，建议促销清仓或调拨至高动销门店",
        }
    return None


@rule_checker("target_achievement_low")
def _check_target_achievement_low(store: Dict, ctx: Dict, t: Dict, fm: Dict) -> Optional[Dict]:
    actual = _field(store, fm, "actual_sales")
    target = _field(store, fm, "target_sales")
    if target <= 0:
        return None
    achievement = actual / target
    if achievement < t.get("achievement_min", 0.60):
        gap = target - actual
        return {
            "指标": f"达成率 {achievement:.0%}",
            "详情": f"实际 ¥{actual:,.0f} / 目标 ¥{target:,.0f}，差距 ¥{gap:,.0f}",
            "建议": "🔴 严重落后，排查：客流下降？转化率低？客单价异常？",
        }
    return None


@rule_checker("negative_inventory")
def _check_negative_inventory(store: Dict, ctx: Dict, t: Dict, fm: Dict) -> Optional[Dict]:
    stock = _field(store, fm, "current_stock")
    if stock < 0:
        return {
            "指标": f"库存 {stock}",
            "详情": "系统库存为负数，存在数据错误",
            "建议": "🔴 立即盘点核实，检查出入库记录",
        }
    return None


@rule_checker("zero_sales")
def _check_zero_sales(store: Dict, ctx: Dict, t: Dict, fm: Dict) -> Optional[Dict]:
    sales = _field(store, fm, "actual_sales")
    status_field = fm.get("status", "营业状态")
    is_open = store.get(status_field, "营业") == "营业"
    if sales == 0 and is_open:
        return {
            "指标": "当日销售额 ¥0",
            "详情": "门店处于营业状态但无任何销售记录",
            "建议": "🔴 确认：是否停业？POS系统是否故障？数据是否上传？",
        }
    return None


@rule_checker("inventory_turnover_slow")
def _check_inventory_turnover_slow(store: Dict, ctx: Dict, t: Dict, fm: Dict) -> Optional[Dict]:
    avg_inventory = _field(store, fm, "avg_inventory_value")
    daily_cogs = _field(store, fm, "daily_cogs")
    threshold = t.get("turnover_days_max", 45)
    if daily_cogs <= 0 or avg_inventory <= 0:
        return None
    turnover_days = avg_inventory / daily_cogs
    if turnover_days > threshold:
        return {
            "指标": f"周转天数 {turnover_days:.0f} 天",
            "详情": f"平均库存 ¥{avg_inventory:,.0f}，日均成本 ¥{daily_cogs:,.0f}",
            "建议": f"⚠️ 超过 {threshold} 天阈值，需清理慢动销商品释放资金",
        }
    return None


@rule_checker("low_sell_rate")
def _check_low_sell_rate(store: Dict, ctx: Dict, t: Dict, fm: Dict) -> Optional[Dict]:
    active_sku = _field(store, fm, "active_sku")
    total_sku = _field(store, fm, "total_sku")
    if total_sku <= 0:
        return None
    sell_rate = active_sku / total_sku
    min_rate = t.get("sell_rate_min", 0.60)
    if sell_rate < min_rate:
        sleeping = total_sku - active_sku
        return {
            "指标": f"动销率 {sell_rate:.0%}",
            "详情": f"{sleeping} 个 SKU 无销售（共 {total_sku} 个）",
            "建议": f"⚠️ {sleeping} 个 SKU 在睡觉，检查品类结构和陈列",
        }
    return None


# ============================================================
# 审计引擎
# ============================================================

def run_audit(stores: List[Dict], context: Optional[Dict] = None, config: Optional[Dict] = None) -> Dict:
    """对所有门店运行审计规则，返回异常报告
    
    Args:
        stores: 门店数据列表
        context: 额外上下文（如 daily_avg_sold）
        config: 审计配置（从 load_config 加载，None 则用默认）
    """
    ctx = context or {}
    cfg = config or load_config()
    rules_cfg = cfg.get("rules", {})
    fm = cfg.get("field_mapping", _builtin_defaults()["field_mapping"])
    scoring = cfg.get("scoring", {"critical_penalty": 25, "warning_penalty": 10, "info_penalty": 3})

    report = {
        "audit_time": datetime.now().isoformat(),
        "industry": cfg.get("industry", "未知"),
        "total_stores": len(stores),
        "summary": {"critical": 0, "warning": 0, "info": 0, "healthy": 0},
        "alerts": [],
        "store_scores": [],
    }

    for store in stores:
        store_name = _field(store, fm, "store_name", store.get("name", "未知"))
        store_alerts = []

        for rule_key, rule_cfg in rules_cfg.items():
            if not rule_cfg.get("enabled", True):
                continue
            checker = RULE_CHECKERS.get(rule_key)
            if not checker:
                continue
            thresholds = rule_cfg.get("thresholds", {})
            result = checker(store, ctx, thresholds, fm)
            if result:
                alert = {
                    "门店": store_name,
                    "异常类型": rule_cfg.get("name", rule_key),
                    "级别": rule_cfg.get("level", "warning"),
                    "描述": rule_cfg.get("description", ""),
                    **result,
                }
                store_alerts.append(alert)
                level = rule_cfg.get("level", "warning")
                report["summary"][level] = report["summary"].get(level, 0) + 1

        if store_alerts:
            report["alerts"].extend(store_alerts)
        else:
            report["summary"]["healthy"] += 1

        # 门店健康评分（100分制）
        score = 100
        for a in store_alerts:
            level = a["级别"]
            score -= scoring.get(f"{level}_penalty", 10)
        report["store_scores"].append({
            "门店": store_name,
            "评分": max(0, score),
            "异常数": len(store_alerts),
        })

    # 按评分排序
    report["store_scores"].sort(key=lambda x: x["评分"])

    return report


# ============================================================
# 报告生成（Markdown → 飞书文档）
# ============================================================

def generate_report_markdown(audit_result: Dict) -> str:
    """从审计结果生成 Markdown 报告"""
    s = audit_result["summary"]
    lines = []

    date_str = datetime.now().strftime("%Y-%m-%d")
    industry = audit_result.get("industry", "")
    lines.append(f"# 门店运营诊断报告 {date_str}")
    if industry:
        lines.append(f"> 行业配置：{industry}")
    lines.append("")

    # 总览
    lines.append("## 📊 总览")
    lines.append("")
    total = audit_result["total_stores"]
    lines.append(f"- 门店总数：{total}")
    lines.append(f"- 🟢 健康门店：{s['healthy']} ({s['healthy']/total:.0%})")
    lines.append(f"- 🔴 严重异常：{s['critical']} 条")
    lines.append(f"- 🟡 警告：{s['warning']} 条")
    lines.append("")

    critical_alerts = [a for a in audit_result["alerts"] if a["级别"] == "critical"]
    if critical_alerts:
        lines.append("## 🔴 严重异常（需立即处理）")
        lines.append("")
        for a in critical_alerts:
            lines.append(f"### {a['门店']} — {a['异常类型']}")
            lines.append(f"- **指标**：{a['指标']}")
            lines.append(f"- **详情**：{a['详情']}")
            lines.append(f"- **建议**：{a['建议']}")
            lines.append("")

    warning_alerts = [a for a in audit_result["alerts"] if a["级别"] == "warning"]
    if warning_alerts:
        lines.append("## 🟡 警告（需关注）")
        lines.append("")
        for a in warning_alerts:
            lines.append(f"### {a['门店']} — {a['异常类型']}")
            lines.append(f"- **指标**：{a['指标']}")
            lines.append(f"- **详情**：{a['详情']}")
            lines.append(f"- **建议**：{a['建议']}")
            lines.append("")

    lines.append("## 📋 门店健康排名")
    lines.append("")
    lines.append("| 排名 | 门店 | 健康评分 | 异常数 |")
    lines.append("|------|------|---------|--------|")
    for i, ss in enumerate(audit_result["store_scores"], 1):
        score = ss["评分"]
        emoji = "🔴" if score < 50 else "🟡" if score < 75 else "🟢"
        lines.append(f"| {i} | {ss['门店']} | {emoji} {score} | {ss['异常数']} |")
    lines.append("")

    return "\n".join(lines)


def publish_report_to_feishu(markdown: str, doc_token: Optional[str] = None, folder_token: Optional[str] = None) -> str:
    """将报告发布到飞书文档，分批写入避免 API 限制"""
    import time as _time

    if not doc_token:
        date_str = datetime.now().strftime("%Y-%m-%d")
        title = f"门店运营诊断报告 {date_str}"
        result = api.docx_create_document(title, folder_token)
        doc_token = result.get("document", {}).get("document_id", "")

    if not doc_token:
        raise Exception("无法创建文档")

    blocks = _markdown_to_blocks(markdown)

    batch_size = 5
    for i in range(0, len(blocks), batch_size):
        chunk = blocks[i : i + batch_size]
        try:
            api._post(f"/docx/v1/documents/{doc_token}/blocks/{doc_token}/children", {
                "children": chunk,
            })
        except Exception as e:
            for block in chunk:
                try:
                    api._post(f"/docx/v1/documents/{doc_token}/blocks/{doc_token}/children", {
                        "children": [block],
                    })
                except Exception:
                    pass
        if i + batch_size < len(blocks):
            _time.sleep(0.3)

    return doc_token


def _markdown_to_blocks(md: str) -> List[Dict]:
    """简易 Markdown → 飞书 Block 转换"""
    blocks = []
    for line in md.split("\n"):
        if not line.strip():
            continue
        if line.startswith("# "):
            blocks.append(_heading_block(1, line[2:]))
        elif line.startswith("## "):
            blocks.append(_heading_block(2, line[3:]))
        elif line.startswith("### "):
            blocks.append(_heading_block(3, line[4:]))
        elif line.startswith("| "):
            blocks.append(_text_block(line))
        elif line.startswith("- "):
            blocks.append(_bullet_block(line[2:]))
        elif line.startswith("> "):
            blocks.append(_text_block(line[2:]))
        else:
            blocks.append(_text_block(line))
    return blocks


def _heading_block(level: int, text: str) -> Dict:
    block_type = level + 2
    key = f"heading{level}"
    return {
        "block_type": block_type,
        key: {"elements": [_text_element(text)]},
    }


def _text_block(text: str) -> Dict:
    return {
        "block_type": 2,
        "text": {"elements": _parse_inline(text)},
    }


def _bullet_block(text: str) -> Dict:
    return {
        "block_type": 12,
        "bullet": {"elements": _parse_inline(text)},
    }


def _parse_inline(text: str) -> List[Dict]:
    """解析加粗等内联格式"""
    elements = []
    parts = text.split("**")
    for i, part in enumerate(parts):
        if not part:
            continue
        if i % 2 == 1:
            elements.append(_text_element(part, bold=True))
        else:
            elements.append(_text_element(part))
    return elements if elements else [_text_element(text)]


def _text_element(text: str, bold: bool = False) -> Dict:
    el = {"text_run": {"content": text}}
    if bold:
        el["text_run"]["text_element_style"] = {"bold": True}
    return el


# ============================================================
# Demo 数据生成
# ============================================================

def generate_demo_data(num_stores: int = 50) -> List[Dict]:
    """生成模拟的50家门店数据"""
    import random
    random.seed(42)

    regions = ["华东", "华南", "华北", "西南", "华中"]
    cities = {
        "华东": ["上海", "杭州", "南京", "苏州", "宁波"],
        "华南": ["广州", "深圳", "东莞", "佛山", "珠海"],
        "华北": ["北京", "天津", "石家庄", "济南", "青岛"],
        "西南": ["成都", "重庆", "昆明", "贵阳", "南宁"],
        "华中": ["武汉", "长沙", "郑州", "合肥", "南昌"],
    }

    stores = []
    for i in range(num_stores):
        region = regions[i % 5]
        city = cities[region][i // 10 % 5]
        store_name = f"{city}{i+1:02d}店"

        target = random.randint(8000, 50000)
        if i < 5:
            actual = int(target * random.uniform(0.25, 0.55))
        elif i < 10:
            actual = int(target * random.uniform(0.90, 1.20))
        elif i < 13:
            actual = 0
        elif i < 16:
            actual = int(target * random.uniform(0.60, 0.90))
        else:
            actual = int(target * random.uniform(0.65, 1.15))

        initial_stock = random.randint(200, 800)
        if i < 10 and i >= 5:
            sold = int(initial_stock * random.uniform(0.88, 0.97))
        elif i >= 16 and i < 25:
            sold = int(initial_stock * random.uniform(0.05, 0.18))
        else:
            sold = int(initial_stock * random.uniform(0.30, 0.75))

        current_stock = initial_stock - sold
        if 13 <= i < 16:
            current_stock = random.randint(-50, -5)

        total_sku = random.randint(80, 200)
        if i >= 30 and i < 35:
            active_sku = int(total_sku * random.uniform(0.30, 0.55))
        else:
            active_sku = int(total_sku * random.uniform(0.62, 0.92))

        daily_avg_sold = max(1, sold // 7)
        avg_inventory_value = current_stock * random.randint(80, 300)
        daily_cogs = max(1, actual * 0.6 / 7)

        stores.append({
            "门店名称": store_name,
            "区域": region,
            "城市": city,
            "目标销售额": target,
            "实际销售额": actual,
            "期初库存": initial_stock,
            "销售数量": sold,
            "当前库存": current_stock,
            "上架天数": random.randint(7, 30),
            "总SKU数": total_sku,
            "有销SKU数": active_sku,
            "平均库存金额": avg_inventory_value,
            "日均销售成本": daily_cogs,
            "营业状态": "营业",
        })

    return stores


# ============================================================
# CLI
# ============================================================

def main():
    import argparse
    parser = argparse.ArgumentParser(description="零售运营审计引擎")
    sub = parser.add_subparsers(dest="command", required=True)

    # demo
    p_demo = sub.add_parser("demo", help="运行 Demo（50家门店模拟数据）")
    p_demo.add_argument("--config", help="审计规则配置文件路径 (YAML)")
    p_demo.add_argument("--publish", action="store_true", help="发布到飞书文档")
    p_demo.add_argument("--folder", help="飞书文件夹 token")
    p_demo.add_argument("--output", help="输出 Markdown 文件路径")

    # audit
    p_audit = sub.add_parser("audit", help="从 bitable 读取数据并审计")
    p_audit.add_argument("--app", required=True, help="Bitable app token")
    p_audit.add_argument("--sales-table", required=True, help="销售数据表 ID")
    p_audit.add_argument("--target-table", help="目标数据表 ID（可选，用于跨表 JOIN）")
    p_audit.add_argument("--inventory-table", help="库存数据表 ID（可选）")
    p_audit.add_argument("--config", help="审计规则配置文件路径 (YAML)")
    p_audit.add_argument("--publish", action="store_true", help="发布到飞书文档")
    p_audit.add_argument("--folder", help="飞书文件夹 token")

    # list-configs
    p_list = sub.add_parser("list-configs", help="列出可用的配置文件")

    args = parser.parse_args()

    if args.command == "list-configs":
        if os.path.isdir(CONFIGS_DIR):
            configs = [f for f in os.listdir(CONFIGS_DIR) if f.endswith((".yaml", ".yml"))]
            if configs:
                print("可用配置文件：")
                for c in sorted(configs):
                    cfg = load_config(os.path.join(CONFIGS_DIR, c))
                    industry = cfg.get("industry", "未知")
                    enabled = sum(1 for r in cfg.get("rules", {}).values() if r.get("enabled", True))
                    print(f"  {c} — {industry}（{enabled} 条规则）")
            else:
                print("configs/ 目录下没有配置文件")
        else:
            print(f"配置目录不存在: {CONFIGS_DIR}")
        return

    cfg = load_config(args.config) if hasattr(args, 'config') and args.config else load_config()

    if args.command == "demo":
        print(f"配置: {cfg.get('industry', '默认')}", flush=True)
        print("生成 50 家门店模拟数据...", flush=True)
        stores = generate_demo_data(50)

        print("运行审计引擎...", flush=True)
        result = run_audit(stores, config=cfg)

        print(f"\n审计完成:")
        print(f"  🔴 严重异常: {result['summary']['critical']} 条")
        print(f"  🟡 警告: {result['summary']['warning']} 条")
        print(f"  🟢 健康门店: {result['summary']['healthy']} 家")

        md = generate_report_markdown(result)

        if args.output:
            with open(args.output, "w", encoding="utf-8") as f:
                f.write(md)
            print(f"\n报告已保存: {args.output}")

        if args.publish:
            print("\n发布到飞书...", flush=True)
            doc_id = publish_report_to_feishu(md, folder_token=args.folder)
            print(f"飞书文档已创建: https://my.feishu.cn/docx/{doc_id}")
        elif not args.output:
            print("\n" + md)

    elif args.command == "audit":
        print(f"配置: {cfg.get('industry', '默认')}", flush=True)
        print("从 bitable 读取数据...", flush=True)
        records = api.bitable_list_all_records(args.app, args.sales_table)
        stores = [r.get("fields", {}) for r in records]

        if args.target_table:
            import bitable_engine as engine
            joined = engine.cross_table_join(
                args.app, args.sales_table, args.target_table, "门店名称"
            )
            if joined:
                stores = joined

        print(f"读取到 {len(stores)} 家门店数据", flush=True)
        result = run_audit(stores, config=cfg)

        md = generate_report_markdown(result)

        if args.publish:
            doc_id = publish_report_to_feishu(md, folder_token=args.folder)
            print(f"飞书文档已创建: https://my.feishu.cn/docx/{doc_id}")
        else:
            print(md)


if __name__ == "__main__":
    main()
```

