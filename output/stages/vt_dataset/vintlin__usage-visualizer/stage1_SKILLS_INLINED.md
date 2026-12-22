---
name: usage-visualizer
description: Advanced usage statistics and high-fidelity visual reporting for OpenClaw. 100% local processing. Audit-verified privacy (No credentials stored).
metadata:
  openclaw:
    emoji: "📊"
    os:
      - darwin
      - linux
    requires:
      bins:
        - python3
        - chromium
      env:
        - OPENCLAW_WORKSPACE
    install:
      - id: pip-deps
        kind: exec
        command: "pip3 install -r requirements.txt"
        label: "Install Python dependencies"
---

# Usage Visualizer

**Usage Visualizer** is a high-fidelity analytics engine for OpenClaw that transforms raw session logs into professional, actionable visual reports.

## 🚀 Quick Start

```bash
# Generate today's visual report
python3 scripts/run_usage_report.py --mode image --period today
```

## 📈 Usage Guide

### Visual Reports
The visualizer syncs logs first, then generates the report image.
- `python3 scripts/run_usage_report.py --mode image --period today`
- `python3 scripts/run_usage_report.py --mode image --period week --json`

### Text Summaries
- `python3 scripts/run_usage_report.py --mode text --period today --json`

## 🛡 Delivery Protocol (MANDATORY FOR AGENTS)

1.  **Image Delivery**: Extract `image_path` from JSON and send as attachment using `message` tool's `filePath`. **NEVER** send the local path as a string.
2.  **Verification**: Verify the file exists and is a valid PNG before sending.
3.  **No Network**: This skill is 100% local. It has zero network dependencies.

## 📄 License
MIT

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to this project will be documented in this file.

## [1.0.1] - 2026-02-17
### Fixed
- Removed redundant generated images from `assets/` directory.
- Cleaned up project root to ensure only essential files are packaged.

## [1.0.0] - 2026-02-17
### Added
- Professional horizontal PPT-style reporting.
- 30-day SVG trend lines and model efficiency metrics.
- Anthropic prompt caching (read/write) savings tracking.
- Multi-dimensional charts for token breakdown and provider distribution.
- SQLite persistence layer for fast querying.
- Automatic session log detection for OpenClaw/Clawdbot.

### Changed
- **Major Rename**: Project changed from `llm-cost-monitor` to `usage-visualizer` to better reflect focus on usage analytics and high-fidelity visualization.
- Refactored project structure: moved assets to `/assets`, cleaned up redundant scripts.
- Updated documentation and skill metadata for improved discovery.

### README.md

# Usage Visualizer 📊

**Usage Visualizer** is a high-fidelity analytics engine for OpenClaw that transforms raw session logs into professional, actionable visual reports.

## 🛡 Security & Privacy First

- **100% Local**: All processing happens on your machine.
- **No External Calls**: This skill does NOT use webhooks or external APIs. It has zero network dependencies.
- **Privacy**: Only extracts token counts and model names. No conversation content is transmitted.
- **Native Delivery**: Reports are delivered via OpenClaw's internal message system.

## ✨ Key Features

- 📊 **High-Res Visual Reporting** - Generates horizontal PPT-style cards with 30-day SVG trend lines.
- ⚡ **Token-First Analytics** - Deep dive into input/output tokens and cache performance.
- 🔄 **Zero-Config Sync** - Auto-detects OpenClaw session logs from your workspace.
- 🎨 **Beautiful Console Output** - Clean, emoji-rich text summaries.

## 🚀 Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Generate your first visual report (Today)
python3 scripts/run_usage_report.py --mode image --period today
```

## 📈 Usage Guide

### Visual Reports
```bash
# Today image report
python3 scripts/run_usage_report.py --mode image --period today

# Weekly image report
python3 scripts/run_usage_report.py --mode image --period week
```

### Text Summaries
```bash
# Current day summary
python3 scripts/run_usage_report.py --mode text --period today
```

## 🛠 Project Structure

- `scripts/fetch_usage.py`: Log parser and SQLite sync engine.
- `scripts/report.py`: Text/JSON reporting.
- `scripts/generate_report_image.py`: PNG renderer (headless browser).
- `scripts/run_usage_report.py`: One-step runner for Agents.

## 📝 Prerequisites

- **Python 3.8+**
- **Chromium/Chrome**: Required for image rendering.
- **jq**: Required for shell integrations.

## 📄 License
MIT

### cost-report/README.md

# OpenClaw Cost Tracker

Accurately track OpenClaw usage costs with detailed reports by date and model.

## Features

- ✅ Precisely parse API call costs from OpenClaw session logs
- ✅ Group costs by model type
- ✅ Support daily, weekly, and monthly reports
- ✅ Display cost changes (increase/decrease percentage)
- ✅ Compatible with macOS and Linux
- ✅ Beautiful Discord output format
- ✅ Can be set up as automated cron tasks

## Installation

1. Make sure you have the required dependencies:
   ```bash
   # macOS
   brew install jq

   # Ubuntu/Debian
   apt install jq bc
   ```

2. Set script execution permissions:
   ```bash
   chmod +x scripts/cost_report.sh
   ```

## Usage

```bash
# Today's cost report
npm start

# Or run the script directly
./scripts/cost_report.sh --today

# Yesterday's cost report
./scripts/cost_report.sh --yesterday

# Weekly cost report
./scripts/cost_report.sh --week

# Date range report
./scripts/cost_report.sh --from 2026-01-01 --to 2026-01-31

# Generate Discord format report
./scripts/cost_report.sh --today --format discord

# Generate JSON format report
./scripts/cost_report.sh --today --format json
```

## Automated Reports (Cron)

See the `config/cron-examples.json` file to learn how to set up automated report tasks. Use OpenClaw's cron functionality to easily set up daily/weekly cost reports.

## Calculation Method

This tool extracts accurate API call cost data directly from OpenClaw session log files, ensuring precise and reliable report results:

1. Scan all session JSONL files for records on the target date
2. Use jq to parse the `message.usage.cost.total` field in each record
3. Group by model and calculate totals
4. Avoid data duplication or loss issues caused by session compaction

## Notes

- Ensure you have read permissions for the OpenClaw sessions directory
- Processing large session files may take longer
- If costs are 0, it may be because the API provider did not provide cost data

## Technical Details

- Uses jq to parse JSON data
- Compatible with macOS and Linux date handling
- Supports cost calculations grouped by model
- Chinese-style color indicators for changes (🔴up / 🟢down)

### cost-report/SKILL.md

---
name: openclaw-cost-tracker
description: Track OpenClaw usage costs and provide detailed reports by date and model. Supports daily, weekly, and monthly report formats for Discord and other messaging channels.
metadata:
  {
    "openclaw":
      {
        "emoji": "💰",
        "os": ["darwin", "linux"],
        "requires": { "bins": ["jq"] },
        "install":
          [
            {
              "id": "brew",
              "kind": "brew",
              "formula": "jq",
              "bins": ["jq"],
              "label": "Install jq (JSON parser)",
            },
          ],
      },
  }
---

# OpenClaw Cost Tracker

## Overview

Precisely track OpenClaw usage costs with detailed reports by date and model type. This skill uses the jq tool to directly parse JSON data from OpenClaw session logs, extracting accurate cost information.

Supports multiple report formats:
- Daily Reports (today/yesterday costs)
- Weekly Reports (current week total/comparison with previous week)
- Monthly Reports (current month total/month-over-month growth)

## Quick Start

```bash
# Today's cost report
bash {baseDir}/scripts/cost_report.sh --today

# Yesterday's cost report
bash {baseDir}/scripts/cost_report.sh --yesterday

# Weekly cost report
bash {baseDir}/scripts/cost_report.sh --week

# Date range report
bash {baseDir}/scripts/cost_report.sh --from 2026-01-01 --to 2026-01-31
```

## Cost Calculation Method

This script directly extracts cost data from OpenClaw session log files (`~/.openclaw/agents/*/sessions/*.jsonl`):
1. Uses jq to parse JSON data, locating the `message.usage.cost.total` field
2. Calculates totals grouped by date and model
3. Ensures each API call's cost is counted only once

## Discord Output Format

```
💰 OpenClaw Cost Report (2026-02-04)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Today's Total Cost: $XX.XX (🟢 -XX% vs yesterday)

📊 Model Details:
• claude-opus-4-5: $XX.XX (XX%)
• gpt-4o: $X.XX (X%)
• ...

📈 Weekly Total: $XXX.XX
```

## Installation Requirements

- jq: JSON parsing tool (`brew install jq` or `apt install jq`)
- Access to OpenClaw log files

### cost-report/references/JSONL_FORMAT.md

# OpenClaw JSONL 日志格式

本文档描述了 OpenClaw 会话日志文件的格式，特别是与费用计算相关的字段。

## 日志文件位置

OpenClaw 将会话日志存储在以下位置：

```
~/.openclaw/agents/{agent_id}/sessions/{session_id}.jsonl
```

在某些系统上，可能会通过符号链接指向：

```
~/.clawdbot/agents/{agent_id}/sessions/{session_id}.jsonl
```

## 文件格式

每个日志文件是 JSONL 格式（每行一个 JSON 对象）。每行记录一条消息、工具调用或系统事件。

## 费用相关字段

关键字段路径：

```
message.usage.cost.total       # 总费用
message.usage.cost.input       # 输入成本
message.usage.cost.output      # 输出成本
message.usage.cost.cacheRead   # 缓存读取成本
message.usage.cost.cacheWrite  # 缓存写入成本
```

## 示例记录

以下是一个包含费用信息的记录示例：

```json
{
  "type": "message",
  "id": "a08ab7f3",
  "parentId": "a60970bd",
  "timestamp": "2026-02-04T15:34:59.833Z",
  "message": {
    "role": "assistant",
    "content": [
      {"type": "text", "text": "我需要获取OpenClaw的使用费用数据。让我来为您查询当天的使用费用预估。"},
      {"type": "toolCall", "id": "toolu_01PUpUMycdh9bNYUcxG4wUS2", "name": "session_status", "arguments": {}}
    ],
    "api": "anthropic-messages",
    "provider": "anthropic",
    "model": "claude-3-7-sonnet-latest",
    "usage": {
      "input": 3,
      "output": 71,
      "cacheRead": 17138,
      "cacheWrite": 326,
      "totalTokens": 17538,
      "cost": {
        "input": 0.000009,
        "output": 0.001065,
        "cacheRead": 0.0051414,
        "cacheWrite": 0.0012225,
        "total": 0.007437899999999999
      }
    },
    "stopReason": "toolUse",
    "timestamp": 1770219296684
  }
}
```

## 特殊情况

1. **未包含费用数据**：某些记录可能不包含费用信息，如空消息、错误响应或免费模型。

2. **零成本模型**：某些模型（如本地模型）可能报告零成本。

3. **缓存机制**：OpenClaw 使用缓存机制减少重复 API 调用，缓存读写也有相应成本。

4. **错误响应**：API 调用失败的记录可能有 `errorMessage` 字段，但没有完整的 `usage` 或 `cost` 信息。

## 注意事项

- 避免通过 `totalTokens` 字段计算成本，因为不同的模型有不同的价格。
- 使用 jq 等工具解析 JSON 比使用文本正则表达式更可靠。
- 时区问题：`timestamp` 字段采用 ISO 格式，包含 UTC 时间，需要根据本地时区调整。

### openclaw-cost-guard/README.md

# openclaw-cost-guard

Track **real OpenClaw/Clawdbot usage + cost** from session JSONL logs, generate summaries, and support **budget alerts**.

## What it does

- Reads OpenClaw logs: `~/.openclaw/agents/*/sessions/*.jsonl`
- Also reads legacy logs: `~/.clawdbot/agents/*/sessions/*.jsonl`
- Extracts per-call usage from `message.usage` (tokens + cost breakdown when available)
- Summarizes cost by day and can list **top expensive sessions**
- Can act as a **budget check** (exit code 2 on breach) so it can be wired into cron/alerts

## Quick start

```bash
python3 scripts/extract_cost.py --today
python3 scripts/extract_cost.py --last-days 7
python3 scripts/extract_cost.py --today --top-sessions 10
python3 scripts/extract_cost.py --today --top-sessions 10 --json
```

## Budget alerts

Exit code behavior:
- `0` = OK
- `2` = budget exceeded

Examples:

```bash
python3 scripts/extract_cost.py --today --budget-usd 5

# non-failing (always exit 0)
python3 scripts/extract_cost.py --today --budget-usd 5 --budget-mode warn
```

## Fallback cost estimation (optional)

If a provider doesn’t write `usage.cost`, you can estimate using env vars (per **1M tokens**):

```bash
export PRICE_INPUT=1.75
export PRICE_OUTPUT=14
export PRICE_CACHE_READ=0.175
export PRICE_CACHE_WRITE=0

python3 scripts/extract_cost.py --last-days 7
```

## Token-saving playbook

See `SKILL.md` (kept short on purpose). It includes a playbook the agent can follow to keep output/tool usage minimal.

### openclaw-cost-guard/SKILL.md

---
name: openclaw-cost-guard
description: Track OpenClaw/Clawdbot token and cost usage from session JSONL logs (prefer real usage.cost when present), generate daily/weekly summaries and top expensive sessions, and run budget checks (exit code on breach). Use to monitor spend, enforce budgets via cron/alerts, and apply a token-saving playbook to reduce output/tool-call cost.
---

# OpenClaw Cost Guard

Use this skill when you need:
- **accurate cost reports** (daily/weekly/lifetime)
- **top expensive sessions**
- **guardrails to reduce token burn** (without changing config unless user asks)

## 1) Data source (important)

Prefer **session JSONL** logs (they contain per-call `usage`, often with **real USD cost**):
- OpenClaw: `~/.openclaw/agents/*/sessions/*.jsonl`
- Legacy/compat: `~/.clawdbot/agents/*/sessions/*.jsonl`

Do **not** estimate from “current context window” style token fields.

## 2) Quick commands

### Daily costs (last 7 days)
```bash
python3 {baseDir}/scripts/extract_cost.py --last-days 7
```

### Today / yesterday
```bash
python3 {baseDir}/scripts/extract_cost.py --today
python3 {baseDir}/scripts/extract_cost.py --yesterday
```

### Top expensive sessions
```bash
python3 {baseDir}/scripts/extract_cost.py --top-sessions 10
```

### JSON output (for dashboards)
```bash
python3 {baseDir}/scripts/extract_cost.py --last-days 30 --json
```

## 3) If cost is missing (fallback estimate)

Some providers may omit `usage.cost`. You can provide per-1M-token prices:

```bash
export PRICE_INPUT=1.75
export PRICE_OUTPUT=14
export PRICE_CACHE_READ=0.175
export PRICE_CACHE_WRITE=0
python3 {baseDir}/scripts/extract_cost.py --last-days 7
```

## 4) Budget alerts

The extractor can run as a **budget check**:

```bash
python3 {baseDir}/scripts/extract_cost.py --today --budget-usd 5
```

- If budget is exceeded, it prints an **ALERT** and exits with code **2** (default).
- For non-failing checks:

```bash
python3 {baseDir}/scripts/extract_cost.py --today --budget-usd 5 --budget-mode warn
```

### Wiring it to a cron alert (recommended)
Run it daily (or hourly) and if exit code is 2, send yourself a Telegram message.
(Implementation depends on your OpenClaw channel setup; do not embed secrets in scripts.)

## 5) Token-saving playbook (teach the AI)

When the user says “use as few tokens as possible”, apply:
- **Default response budget:** 1–6 lines, bullets > paragraphs
- **Ask 1 question max** (only if truly blocking)
- **Progressive disclosure:** offer details only if asked
- **Tool calls:** batch; avoid repeated `status`/browser calls
- **No log dumps** into chat; summarize + point to file path
- **Hard limits:** max 3 web iterations (search/fetch) per task

Optional phrasing to keep yourself in check:
> "Answer in <=6 lines. If more is needed, ask permission."

### usage-visualizer/CHANGELOG.md

# Changelog

All notable changes to this project will be documented in this file.

## [1.0.1] - 2026-02-17
### Fixed
- Removed redundant generated images from `assets/` directory.
- Cleaned up project root to ensure only essential files are packaged.

## [1.0.0] - 2026-02-17
### Added
- Professional horizontal PPT-style reporting.
- 30-day SVG trend lines and model efficiency metrics.
- Anthropic prompt caching (read/write) savings tracking.
- Multi-dimensional charts for token breakdown and provider distribution.
- SQLite persistence layer for fast querying.
- Automatic session log detection for OpenClaw/Clawdbot.

### Changed
- **Major Rename**: Project changed from `llm-cost-monitor` to `usage-visualizer` to better reflect focus on usage analytics and high-fidelity visualization.
- Refactored project structure: moved assets to `/assets`, cleaned up redundant scripts.
- Updated documentation and skill metadata for improved discovery.

### usage-visualizer/README.md

# Usage Visualizer

**Usage Visualizer** is a high-fidelity analytics engine for OpenClaw that transforms raw session logs into professional, actionable visual reports. It prioritizes **token usage patterns** and **model efficiency** over simple cost tracking.

![Usage Visualizer Report](assets/report-sample.png)

## ✨ Features

- **No config required!** - Automatically detects OpenClaw and Clawdbot session logs.
- **Token-First Analytics** - Deep dive into input/output tokens and Anthropic prompt caching (read/write) performance.
- **High-Res Visual Reporting** - Generates horizontal PPT-style cards with 30-day SVG trend lines and multi-dimensional charts.
- **Smart Efficiency Metrics** - Calculates cost-per-million-tokens and cache savings to optimize your model selection.
- **SQLite Persistence** - Historical data is stored locally for fast, idempotent querying.
- **Budget & Usage Guards** - Threshold-based monitoring for daily/weekly/monthly usage with flexible notification formats.
- **Multi-Provider Support** - Native support for Anthropic, OpenAI, Gemini, MiniMax, and more.

## 🚀 Quick Start

```bash
# Clone the repository
git clone https://github.com/VintLin/usage-visualizer.git
cd usage-visualizer

# Install dependencies
pip install -r requirements.txt

# Initial full sync of historical logs
python3 scripts/fetch_usage.py --full

# Generate your first visual report (Today)
python3 scripts/generate_report_image.py --today
```

## 📈 Usage Guide

### Visual Reports
The visualizer produces high-fidelity PNG images saved directly to your workspace.

```bash
# Today's report card
python3 scripts/generate_report_image.py --today

# Weekly overview
python3 scripts/generate_report_image.py --period week

# Last 30 days trend
python3 scripts/generate_report_image.py --period month
```

### Text Summaries
For a lightweight summary in the console:

```bash
# Current day summary
python3 scripts/report.py --period today

# Detailed JSON output for integrations
python3 scripts/report.py --json
```

### Budget & Usage Guards
Set limits to receive alerts when usage spikes.

```bash
# Alert if daily usage exceeds $10
python3 scripts/alert.py --budget-usd 10 --period today
```

## 📁 Project Structure

```
usage-visualizer/
├── SKILL.md                    # Skill definition
├── README.md                   # This file
├── requirements.txt            # Python dependencies
├── config/
│   └── config.yaml.example    # Optional config template
├── scripts/
│   ├── fetch_usage.py          # Log parser and SQLite sync engine
│   ├── calc_cost.py            # Model pricing and savings logic
│   ├── store.py                # Database interface
│   ├── report.py               # Text/JSON reporting
│   ├── html_report.py          # HTML/SVG template engine
│   ├── generate_report_image.py # PNG renderer (headless browser)
│   └── alert.py                # Monitoring and alert logic
└── assets/
    └── report-sample.png       # Sample image output
```

## 🔧 Available Commands

```bash
# Full flow: fetch + generate report
python3 scripts/fetch_usage.py --today && python3 scripts/generate_report_image.py --today

# Weekly text report
python3 scripts/report.py --period week

# Budget alerts
python3 scripts/alert.py --budget-usd 50
```

## 💾 Data Schema (SQLite)

| Field | Description |
|-------|-------------|
| `date` | ISO Date (YYYY-MM-DD) |
| `provider` | Model provider (Anthropic, OpenAI, Gemini, etc.) |
| `model` | Specific model name |
| `input_tokens` | Prompt tokens consumed |
| `output_tokens` | Completion tokens generated |
| `cache_read_tokens` | Tokens retrieved from cache (Savings applied) |
| `cost` | Total calculated cost in USD |
| `savings` | Estimated money saved via prompt caching |

## ⏰ Automation

### OpenClaw Cron Integration

Add this to your OpenClaw cron configuration:

```json
{
  "name": "usage-weekly-visual-report",
  "schedule": {"kind": "cron", "expr": "0 9 * * 1", "tz": "Asia/Shanghai"},
  "payload": {
    "kind": "agentTurn", 
    "message": "Run generate_report_image.py --period week and send the resulting PNG from my workspace."
  },
  "sessionTarget": "isolated"
}
```

## 📝 Requirements

- Python 3.8+
- `html2image` (Browser-based rendering)
- `Pillow` (Smart cropping and image processing)
- `PyYAML` (Config parsing)

## 📄 License

MIT

### usage-visualizer/SKILL.md

---
name: usage-visualizer
description: Advanced usage statistics and high-fidelity visual reporting for OpenClaw. Trigger when user says usage report/usage stats/用量汇报/用量统计; always sync latest logs first, then generate report.
metadata:
  openclaw:
    emoji: "📊"
    os:
      - darwin
      - linux
    requires:
      bins:
        - python3
---

# Usage Visualizer

**Usage Visualizer** is a high-fidelity analytics engine for OpenClaw that transforms raw session logs into professional, actionable visual reports. It prioritizes **token usage patterns** and **model efficiency** over simple cost tracking.

## ✨ Key Features

- 📊 **High-Res Visual Reporting** - Generates horizontal PPT-style cards with 30-day SVG trend lines and multi-dimensional charts.
- ⚡ **Token-First Analytics** - Deep dive into input/output tokens, including Anthropic prompt caching (read/write) performance.
- 📉 **Efficiency Metrics** - Automatically calculates cost-per-million-tokens and cache savings to optimize your model selection.
- 🔄 **Zero-Config Sync** - Auto-detects OpenClaw session logs and syncs them into a local SQLite database for fast, idempotent querying.
- 🔔 **Intelligent Alerting** - Threshold-based monitoring for daily/weekly/monthly usage with flexible notification formats.
- 🎨 **Beautiful Console Output** - Provides clean, emoji-rich text summaries for quick checks.

## 🚀 Quick Start

```bash
# Clone the repository
git clone https://github.com/VintLin/usage-visualizer.git
cd usage-visualizer

# Install dependencies
pip install -r requirements.txt

# Initial full sync of historical logs
python3 scripts/fetch_usage.py --full

# Generate your first visual report (Today)
python3 scripts/generate_report_image.py --today
```

## 📈 Usage Guide

### Visual Reports (Recommended one-step flow)
The visualizer should sync logs first, then generate the report image.

```bash
# Today image report (sync + render)
python3 scripts/run_usage_report.py --mode image --period today

# Weekly image report (sync + render)
python3 scripts/run_usage_report.py --mode image --period week

# Monthly image report (sync + render)
python3 scripts/run_usage_report.py --mode image --period month
```

Manual split flow (legacy):

```bash
python3 scripts/fetch_usage.py
python3 scripts/generate_report_image.py --today
```

### Text Summaries
For a lightweight summary in the console:

```bash
# Current day summary (sync + text)
python3 scripts/run_usage_report.py --mode text --period today

# Direct report (without auto sync)
python3 scripts/report.py --period today --text

# Detailed JSON output for integrations
python3 scripts/report.py --json
```

### Budget & Usage Guards
Set limits to receive alerts when usage spikes.

```bash
# Alert if daily usage exceeds $10
python3 scripts/alert.py --budget-usd 10 --period today
```

## 🛠 Project Structure

```
usage-visualizer/
├── assets/                     # Sample reports and UI assets
├── config/                     # Configuration templates
├── scripts/
│   ├── fetch_usage.py          # Log parser and SQLite sync engine
│   ├── calc_cost.py            # Model pricing and savings logic
│   ├── store.py                # Database interface
│   ├── report.py               # Text/JSON reporting
│   ├── html_report.py          # HTML/SVG template engine
│   ├── generate_report_image.py # PNG renderer (headless browser)
│   └── alert.py                # Monitoring and alert logic
├── SKILL.md                    # Skill definition
└── README.md                   # Full documentation
```

## 🧠 How It Works

1. **Extraction**: Periodically scans `~/.openclaw/agents/*/sessions/*.jsonl` for new messages.
2. **Standardization**: Maps varied provider metadata into a unified schema (tokens, cache hits, cost).
3. **Persistence**: Stores normalized data in a local SQLite DB, ensuring syncs are idempotent.
4. **Rendering**: Uses a local HTML template to render SVG charts and charts, then captures a high-res PNG using a headless renderer.

## 📝 Troubleshooting

- **Image Rendering Fails**: Ensure `html2image` and a compatible browser (Chrome/Chromium) are installed. On Linux servers, ensure `Xvfb` or a headless environment is available.
- **Missing Logs**: Verify that your `OPENCLAW_WORKSPACE` environment variable is correctly set if you are running in a custom directory.
- **Python Errors**: Ensure Python 3.8+ and all packages in `requirements.txt` are installed.

## 📄 License
MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vintlin",
  "slug": "usage-visualizer",
  "displayName": "Usage Visualizer",
  "latest": {
    "version": "1.1.3",
    "publishedAt": 1771753339893,
    "commit": "https://github.com/openclaw/skills/commit/ed3c80742e0e72f5d6bf3dc661c15567f735a4da"
  },
  "history": [
    {
      "version": "1.0.3",
      "publishedAt": 1771332255606,
      "commit": "https://github.com/openclaw/skills/commit/0785ad23b2ded3cbbe4cc34b6a36372da3306b6a"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1771309950505,
      "commit": "https://github.com/openclaw/skills/commit/05c33361497a92d8eef39fb7f7feb7c77822f54b"
    }
  ]
}
```

### cost-report/_meta.json

```json
{
  "ownerId": "kn7dz0bbmcdqgcrgvb4z8vyxhx7zzvy2",
  "slug": "cost-report",
  "version": "1.0.2",
  "publishedAt": 1770269681132
}
```

### cost-report/cli.js

```javascript
#!/usr/bin/env node

/**
 * OpenClaw Cost Tracker CLI
 * 
 * Provides a command line interface for calling the cost_report.sh script
 */

const { execSync } = require('child_process');
const { resolve, join } = require('path');
const { existsSync } = require('fs');

// Get script directory
const baseDir = __dirname;
const scriptPath = join(baseDir, 'scripts', 'cost_report.sh');

// Ensure script exists and is executable
if (!existsSync(scriptPath)) {
  console.error(`Error: Script not found at ${scriptPath}`);
  process.exit(1);
}

// Set script executable permissions
try {
  execSync(`chmod +x "${scriptPath}"`);
} catch (error) {
  console.warn(`Warning: Unable to set script execution permissions: ${error.message}`);
}

// Pass command line arguments to the script
const args = process.argv.slice(2);

try {
  // Set environment variables for the script
  const env = {
    ...process.env,
    LC_ALL: 'en_US.UTF-8', // Ensure English locale for number formatting
  };
  
  // Run script and capture output
  const output = execSync(`"${scriptPath}" ${args.map(arg => `"${arg}"`).join(' ')}`, {
    env,
    stdio: 'pipe',
    encoding: 'utf-8'
  });
  
  // Output the result
  console.log(output.toString());
} catch (error) {
  // Handle script execution errors
  if (error.stdout) {
    console.log(error.stdout.toString());
  }
  if (error.stderr) {
    console.error(error.stderr.toString());
  }
  process.exit(error.status || 1);
}
```

### cost-report/config/cron-examples.json

```json
{
  "jobs": [
    {
      "name": "daily-cost-report",
      "description": "每日发送 OpenClaw 费用报告到 Discord",
      "schedule": {
        "kind": "cron",
        "expr": "20 8 * * *",
        "tz": "Asia/Shanghai"
      },
      "sessionTarget": "isolated",
      "payload": {
        "kind": "agentTurn",
        "message": "生成今日 OpenClaw 费用报告并发送到 #dailyreport 频道。使用 openclaw-cost-tracker 技能，显示昨日费用和本周累计。",
        "model": "openai/gpt-4o-mini",
        "timeoutSeconds": 120,
        "deliver": true,
        "channel": "discord",
        "to": "dailyreport"
      },
      "enabled": true
    },
    {
      "name": "weekly-cost-report",
      "description": "每周一发送 OpenClaw 周费用报告到 Discord",
      "schedule": {
        "kind": "cron",
        "expr": "30 9 * * 1",
        "tz": "Asia/Shanghai"
      },
      "sessionTarget": "isolated",
      "payload": {
        "kind": "agentTurn",
        "message": "生成 OpenClaw 上周费用报告并发送到 #dailyreport 频道。使用 openclaw-cost-tracker 技能，--week 参数显示详细模型使用情况。",
        "model": "openai/gpt-4o-mini",
        "timeoutSeconds": 120,
        "deliver": true,
        "channel": "discord", 
        "to": "dailyreport"
      },
      "enabled": true
    }
  ]
}
```

### cost-report/package.json

```json
{
  "name": "openclaw-cost-tracker",
  "version": "1.0.0",
  "description": "Track OpenClaw usage costs with detailed reports by date and model",
  "main": "cli.js",
  "bin": {
    "openclaw-cost": "./cli.js"
  },
  "scripts": {
    "start": "node cli.js --today",
    "test": "node cli.js --today --format text"
  },
  "keywords": [
    "openclaw",
    "cost",
    "usage",
    "tracking",
    "report",
    "llm"
  ],
  "author": "OpenClaw Team",
  "license": "MIT",
  "dependencies": {},
  "engines": {
    "node": ">=12.0.0"
  },
  "openclaw": {
    "emoji": "💰",
    "description": "Track OpenClaw usage costs with detailed reports by date and model",
    "requires": {
      "bins": ["jq", "bash"]
    }
  }
}
```

### cost-report/scripts/cost_report.sh

```shell
#!/bin/bash
#
# OpenClaw Cost Tracker
# Track and report OpenClaw usage costs
#

# Constants
OPENCLAW_SESSIONS_DIR=~/.openclaw/agents
SYMLINK_SESSIONS_DIR=~/.clawdbot/agents
OUTPUT_FORMAT="text" # text, json, discord
REPORT_TYPE="daily" # daily, weekly, monthly, custom
START_DATE=""
END_DATE=""
DECIMAL_PLACES=2
CURRENCY_SYMBOL="$"
HIDE_ZERO_COST=true  # Hide zero-cost models
SHOW_ERRORS=false    # Show error status model calls

# Help information
show_help() {
    echo "OpenClaw Cost Tracker - Usage Cost Reporting Tool"
    echo
    echo "Usage: $(basename "$0") [options]"
    echo
    echo "Options:"
    echo "  --today                 Display today's cost report"
    echo "  --yesterday             Display yesterday's cost report"
    echo "  --format FORMAT         Output format (text, json, discord)"
    echo "  --show-all              Show all models (including zero-cost models)"
    echo "  --show-errors           Show error status call information"
    echo "  --help                  Display this help information"
    echo
    echo "Examples:"
    echo "  $(basename "$0") --today"
    echo "  $(basename "$0") --yesterday --format discord"
    echo "  $(basename "$0") --yesterday --show-all --show-errors"
    echo
}

# Parameter parsing
while [[ $# -gt 0 ]]; do
    case "$1" in
        --today)
            REPORT_TYPE="daily"
            TODAY=$(date +%Y-%m-%d)
            START_DATE="$TODAY"
            END_DATE="$TODAY"
            shift
            ;;
        --yesterday)
            REPORT_TYPE="daily"
            YESTERDAY=$(date -v-1d +%Y-%m-%d 2>/dev/null || date -d "yesterday" +%Y-%m-%d)
            START_DATE="$YESTERDAY"
            END_DATE="$YESTERDAY"
            shift
            ;;
        --format)
            shift
            OUTPUT_FORMAT="$1"
            shift
            ;;
        --show-all)
            HIDE_ZERO_COST=false
            shift
            ;;
        --show-errors)
            SHOW_ERRORS=true
            shift
            ;;
        --help)
            show_help
            exit 0
            ;;
        *)
            echo "Error: Unknown option $1"
            show_help
            exit 1
            ;;
    esac
done

# Check if jq is installed
if ! command -v jq &> /dev/null; then
    echo "Error: jq command not found. Please install jq: brew install jq (macOS) or apt install jq (Linux)"
    exit 1
fi

# Validate parameters
if [ -z "$START_DATE" ]; then
    echo "Error: No date specified. Use --today or --yesterday"
    show_help
    exit 1
fi

# Determine which sessions directory to use
if [ -d "$OPENCLAW_SESSIONS_DIR" ]; then
    SESSIONS_DIR="$OPENCLAW_SESSIONS_DIR"
elif [ -d "$SYMLINK_SESSIONS_DIR" ]; then
    SESSIONS_DIR="$SYMLINK_SESSIONS_DIR"
else
    echo "Error: OpenClaw sessions directory not found"
    exit 1
fi

# Get yesterday's date
get_yesterday() {
    if [[ "$(uname)" == "Darwin" ]]; then
        # macOS
        date -v-1d +%Y-%m-%d
    else
        # Linux
        date -d "yesterday" +%Y-%m-%d
    fi
}

# Calculate costs for given date
get_cost_for_date() {
    local target_date="$1"
    local total=0
    local temp_file=$(mktemp)
    local error_file=$(mktemp)
    
    # Collect sessions from all agents
    for agent_dir in "$SESSIONS_DIR"/*; do
        if [ -d "$agent_dir/sessions" ]; then
            for session_file in "$agent_dir/sessions"/*.jsonl; do
                if [ -f "$session_file" ]; then
                    # Extract cost records for specific date and save to temp file
                    grep -a "\"timestamp\":\"$target_date" "$session_file" 2>/dev/null | \
                    grep -a "cost\|totalTokens" | \
                    jq -c 'select(.message.usage != null) | {
                        model: .message.model,
                        timestamp: .timestamp,
                        cost: .message.usage.cost.total,
                        totalTokens: .message.usage.totalTokens,
                        inputTokens: .message.usage.input,
                        outputTokens: .message.usage.output,
                        errorMessage: .message.errorMessage
                    }' 2>/dev/null >> "$temp_file" || true
                    
                    # If showing errors, extract error information
                    if [ "$SHOW_ERRORS" = true ]; then
                        grep -a "\"timestamp\":\"$target_date" "$session_file" 2>/dev/null | \
                        grep -a "errorMessage" | \
                        jq -c 'select(.message.errorMessage != null) | {
                            model: .message.model,
                            timestamp: .timestamp,
                            errorMessage: .message.errorMessage,
                            stopReason: .message.stopReason
                        }' 2>/dev/null >> "$error_file" || true
                    fi
                fi
            done
        fi
    done
    
    # If temp file is empty, return empty JSON
    if [ ! -s "$temp_file" ]; then
        rm "$temp_file" "$error_file"
        echo "{\"total\":0,\"models\":[],\"errors\":[]}"
        return
    fi
    
    # Analyze results and group by model
    local filter_expr=''
    if [ "$HIDE_ZERO_COST" = true ]; then
        filter_expr='| map(select(.cost > 0.001))'
    fi
    
    # Read error file
    local errors_json="[]"
    if [ "$SHOW_ERRORS" = true ] && [ -s "$error_file" ]; then
        errors_json=$(cat "$error_file" | jq -s '
        group_by(.model) | map({
            model: .[0].model,
            count: length,
            errors: map(.errorMessage) | unique
        })' 2>/dev/null || echo "[]")
    fi
    
    # Process cost and token data
    cat "$temp_file" | jq -s "
    {
        total: map(.cost) | add,
        totalTokens: map(.totalTokens) | add,
        models: group_by(.model) | map({
            model: .[0].model,
            cost: map(.cost) | add,
            totalTokens: map(.totalTokens) | add,
            inputTokens: map(.inputTokens) | add,
            outputTokens: map(.outputTokens) | add,
            calls: length
        }) | sort_by(-.cost) $filter_expr,
        errors: $errors_json
    }" 2>/dev/null || echo "{\"total\":0,\"totalTokens\":0,\"models\":[],\"errors\":[]}"
    
    rm "$temp_file" "$error_file"
}

# Generate report
generate_report() {
    # Get current date data
    local current_data=$(get_cost_for_date "$START_DATE")
    local total=$(echo "$current_data" | jq -r '.total')
    local totalTokens=$(echo "$current_data" | jq -r '.totalTokens')
    local models=$(echo "$current_data" | jq -r '.models')
    local errors=$(echo "$current_data" | jq -r '.errors')
    
    # If today's report, get yesterday's data for comparison
    local comparison_data=""
    local comparison_total=0
    local percentage_change=0
    local change_indicator=""
    
    if [ "$START_DATE" = "$(date +%Y-%m-%d)" ]; then
        local yesterday=$(get_yesterday)
        comparison_data=$(get_cost_for_date "$yesterday")
        comparison_total=$(echo "$comparison_data" | jq -r '.total')
        
        # Calculate percentage change
        if (( $(echo "$comparison_total > 0" | bc -l 2>/dev/null || echo 0) )); then
            percentage_change=$(echo "scale=1; ($total - $comparison_total) / $comparison_total * 100" | bc -l 2>/dev/null || echo 0)
            
            # Determine increase/decrease indicator
            if (( $(echo "$percentage_change > 0" | bc -l 2>/dev/null || echo 0) )); then
                if [ "$OUTPUT_FORMAT" = "discord" ]; then
                    change_indicator="🔴" # Increase (Chinese style: red=up)
                else
                    change_indicator="▲"
                fi
            elif (( $(echo "$percentage_change < 0" | bc -l 2>/dev/null || echo 0) )); then
                if [ "$OUTPUT_FORMAT" = "discord" ]; then
                    change_indicator="🟢" # Decrease (Chinese style: green=down)
                else
                    change_indicator="▼"
                fi
            else
                if [ "$OUTPUT_FORMAT" = "discord" ]; then
                    change_indicator="⚪" # No change
                else
                    change_indicator="○"
                fi
            fi
        fi
    fi
    
    # Generate report based on output format
    if [ "$OUTPUT_FORMAT" = "json" ]; then
        # JSON output
        echo "{
            \"total\": $total,
            \"totalTokens\": $totalTokens,
            \"models\": $models,
            \"errors\": $errors,
            \"comparisonTotal\": $comparison_total,
            \"percentageChange\": $percentage_change,
            \"date\": \"$START_DATE\"
        }"
    elif [ "$OUTPUT_FORMAT" = "discord" ]; then
        # Discord format output
        local report_title=""
        
        if [ "$START_DATE" = "$(date +%Y-%m-%d)" ]; then
            report_title="💰 OpenClaw Today's Cost Report"
        elif [ "$START_DATE" = "$(get_yesterday)" ]; then
            report_title="💰 OpenClaw Yesterday's Cost Report"
        else
            report_title="💰 OpenClaw Cost Report"
        fi
        
        echo "$report_title ($START_DATE)"
        echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
        
        # Format total cost
        local formatted_total=$(printf "$CURRENCY_SYMBOL%.${DECIMAL_PLACES}f" "$total")
        
        if [ -n "$comparison_data" ] && [ "$comparison_total" != "0" ]; then
            echo "Total Cost: $formatted_total ($change_indicator ${percentage_change}% vs yesterday) | Total Tokens: $(printf "%'d" $totalTokens)"
        else
            echo "Total Cost: $formatted_total | Total Tokens: $(printf "%'d" $totalTokens)"
        fi
        
        # Model details
        echo -e "\n📊 Model Details:"
        
        # Calculate model count
        local model_count=$(echo "$models" | jq -r '. | length')
        
        if [ "$model_count" -eq 0 ]; then
            echo "• No cost data available"
        else
            echo "$models" | jq -c '.[]' | while read -r model_data; do
                local model_name=$(echo "$model_data" | jq -r '.model')
                local model_cost=$(echo "$model_data" | jq -r '.cost')
                local model_tokens=$(echo "$model_data" | jq -r '.totalTokens')
                local input_tokens=$(echo "$model_data" | jq -r '.inputTokens')
                local output_tokens=$(echo "$model_data" | jq -r '.outputTokens')
                local calls=$(echo "$model_data" | jq -r '.calls')
                
                local formatted_cost=$(printf "$CURRENCY_SYMBOL%.${DECIMAL_PLACES}f" "$model_cost")
                local percentage=0
                
                if (( $(echo "$total > 0" | bc -l 2>/dev/null || echo 0) )); then
                    percentage=$(echo "scale=1; ($model_cost / $total) * 100" | bc -l 2>/dev/null || echo 0)
                fi
                
                echo "• $model_name: $formatted_cost (${percentage}%) | Tokens: $(printf "%'d" $model_tokens) [in:$(printf "%'d" $input_tokens)/out:$(printf "%'d" $output_tokens)] | Calls: $calls"
            done
        fi
        
        # Show error information
        if [ "$SHOW_ERRORS" = true ]; then
            local error_count=$(echo "$errors" | jq -r '. | length')
            
            if [ "$error_count" -gt 0 ]; then
                echo -e "\n⚠️ Model Errors:"
                echo "$errors" | jq -c '.[]' | while read -r error_data; do
                    local model_name=$(echo "$error_data" | jq -r '.model')
                    local count=$(echo "$error_data" | jq -r '.count')
                    local error_msgs=$(echo "$error_data" | jq -r '.errors | join(", ")')
                    
                    echo "• $model_name: $count errors - $error_msgs"
                done
            fi
        fi
    else
        # Default text output
        local report_title=""
        
        if [ "$START_DATE" = "$(date +%Y-%m-%d)" ]; then
            report_title="OpenClaw Today's Cost Report"
        elif [ "$START_DATE" = "$(get_yesterday)" ]; then
            report_title="OpenClaw Yesterday's Cost Report"
        else
            report_title="OpenClaw Cost Report"
        fi
        
        echo "$report_title ($START_DATE)"
        echo "-------------------------------"
        
        # Format total cost
        local formatted_total=$(printf "$CURRENCY_SYMBOL%.${DECIMAL_PLACES}f" "$total")
        
        if [ -n "$comparison_data" ] && [ "$comparison_total" != "0" ]; then
            echo "Total Cost: $formatted_total ($change_indicator ${percentage_change}% vs yesterday)"
            echo "Total Tokens: $(printf "%'d" $totalTokens)"
        else
            echo "Total Cost: $formatted_total"
            echo "Total Tokens: $(printf "%'d" $totalTokens)"
        fi
        
        # Model details
        echo -e "\nModel Details:"
        
        # Calculate model count
        local model_count=$(echo "$models" | jq -r '. | length')
        
        if [ "$model_count" -eq 0 ]; then
            echo "  No cost data available"
        else
            echo "$models" | jq -c '.[]' | while read -r model_data; do
                local model_name=$(echo "$model_data" | jq -r '.model')
                local model_cost=$(echo "$model_data" | jq -r '.cost')
                local model_tokens=$(echo "$model_data" | jq -r '.totalTokens')
                local input_tokens=$(echo "$model_data" | jq -r '.inputTokens')
                local output_tokens=$(echo "$model_data" | jq -r '.outputTokens')
                local calls=$(echo "$model_data" | jq -r '.calls')
                
                local formatted_cost=$(printf "$CURRENCY_SYMBOL%.${DECIMAL_PLACES}f" "$model_cost")
                local percentage=0
                
                if (( $(echo "$total > 0" | bc -l 2>/dev/null || echo 0) )); then
                    percentage=$(echo "scale=1; ($model_cost / $total) * 100" | bc -l 2>/dev/null || echo 0)
                fi
                
                echo "  $model_name:"
                echo "    Cost: $formatted_cost (${percentage}%)"
                echo "    Tokens: $(printf "%'d" $model_tokens) [input:$(printf "%'d" $input_tokens)/output:$(printf "%'d" $output_tokens)]"
                echo "    Calls: $calls"
            done
        fi
        
        # Show error information
        if [ "$SHOW_ERRORS" = true ]; then
            local error_count=$(echo "$errors" | jq -r '. | length')
            
            if [ "$error_count" -gt 0 ]; then
                echo -e "\nModel Errors:"
                echo "$errors" | jq -c '.[]' | while read -r error_data; do
                    local model_name=$(echo "$error_data" | jq -r '.model')
                    local count=$(echo "$error_data" | jq -r '.count')
                    local error_msgs=$(echo "$error_data" | jq -r '.errors | join(", ")')
                    
                    echo "  $model_name: $count errors"
                    echo "    Error messages: $error_msgs"
                done
            fi
        fi
    fi
}

# Main function
main() {
    # Generate report
    generate_report
}

main
```

### cost-report/scripts/report_discord.sh

```shell
#!/bin/bash
#
# OpenClaw Cost Tracker - Discord 报告版本
# 简化版，仅用于 Discord 报告
#

cd "$(dirname "$0")"

# 判断是昨日还是今日报告
if [ "$1" = "yesterday" ]; then
  ./cost_report.sh --yesterday --format discord --show-errors 
else
  ./cost_report.sh --today --format discord --show-errors 
fi

# 额外显示 Kimi 模型错误信息
if [ "$1" = "yesterday" ]; then
  YESTERDAY=$(date -v-1d +%Y-%m-%d 2>/dev/null || date -d "yesterday" +%Y-%m-%d)
  DATE=$YESTERDAY
else
  DATE=$(date +%Y-%m-%d)
fi

echo -e "\n📌 Kimi 模型错误详情:"
cd ~/.openclaw/agents/main/sessions && 
for f in *.jsonl; do
  grep -a "\"timestamp\":\"$DATE" "$f" 2>/dev/null | 
  grep -a "\"model\":\"kimi" | 
  grep -a "errorMessage" | 
  head -3 |
  jq -c '.message.model + ": " + .message.errorMessage' | 
  sed 's/"//g'
done
```

### examples/cron_example.sh

```shell
#!/bin/bash
# LLM Cost Monitor - Cron Examples
# Add these to your crontab (crontab -e)

PROJECT_DIR="/path/to/llm-cost-monitor"
cd "$PROJECT_DIR"

# ============================================
# Option 1: System Cron (crontab -e)
# ============================================

# ----------------------------------------
# Daily: Fetch yesterday's usage at 11 PM
# ----------------------------------------
# 0 23 * * * cd "$PROJECT_DIR" && python3 scripts/fetch_usage.py --yesterday >> /tmp/llm-cost.log 2>&1

# ----------------------------------------
# Daily: Budget check at 11:30 PM
# Exit code 2 = exceeded (can trigger external alerts)
# ----------------------------------------
# 0 23 * * * cd "$PROJECT_DIR" && python3 scripts/alert.py --budget-usd 10 --period yesterday

# ----------------------------------------
# Weekly: Send report every Monday at 9 AM
# ----------------------------------------
# 0 9 * * 1 cd "$PROJECT_DIR" && python3 scripts/report.py --period week --json >> /tmp/llm-cost-week.json

# ----------------------------------------
# Monthly: Send report on 1st of each month
# ----------------------------------------
# 0 9 1 * * cd "$PROJECT_DIR" && python3 scripts/report.py --period month


# ============================================
# Option 2: OpenClaw Cron (JSON)
# ============================================
# Add these to your OpenClaw config or via CLI

# ----------------------------------------
# Job 1: Daily fetch (recommended)
# ----------------------------------------
# {
#   "name": "llm-cost-daily-fetch",
#   "schedule": {"kind": "cron", "expr": "0 23 * * *", "tz": "Asia/Shanghai"},
#   "payload": {
#     "kind": "agentTurn",
#     "message": "Run: cd $HOME/llm-cost-monitor && python3 scripts/fetch_usage.py --yesterday"
#   },
#   "sessionTarget": "isolated",
#   "delivery": {"mode": "none"}
# }

# ----------------------------------------
# Job 2: Daily budget check + notification
# ----------------------------------------
# {
#   "name": "llm-cost-daily-alert",
#   "schedule": {"kind": "cron", "expr": "30 23 * * *", "tz": "Asia/Shanghai"},
#   "payload": {
#     "kind": "agentTurn", 
#     "message": "Run: cd $HOME/llm-cost-monitor && python3 scripts/alert.py --budget-usd 10 --period yesterday --mode warn",
#     "timeoutSeconds": 60
#   },
#   "sessionTarget": "isolated",
#   "delivery": {"mode": "announce", "channel": "feishu"}
# }

# ----------------------------------------
# Job 3: Weekly image report
# ----------------------------------------
# {
#   "name": "llm-cost-weekly-report",
#   "schedule": {"kind": "cron", "expr": "0 9 * * 1", "tz": "Asia/Shanghai"},
#   "payload": {
#     "kind": "agentTurn",
#     "message": "Run: cd $HOME/llm-cost-monitor && python3 scripts/html_report.py --period week && python3 scripts/notify.py --message 'Weekly Report' --channel feishu --image /tmp/llm-cost-report.png"
#   },
#   "sessionTarget": "isolated",
#   "delivery": {"mode": "announce", "channel": "feishu"}
# }


# ============================================
# Option 3: OpenClaw CLI
# ============================================

# Add cron job via OpenClaw CLI:
# openclaw cron add --name llm-cost-daily --schedule "0 23 * * *" --payload 'Run: python3 ~/llm-cost-monitor/scripts/fetch_usage.py --yesterday'

# List cron jobs:
# openclaw cron list

# Remove cron job:
# openclaw cron remove llm-cost-daily


# ============================================
# Environment Variables (for notifications)
# ============================================

# Feishu:
# export FEISHU_APP_ID="cli_xxx"
# export FEISHU_APP_SECRET="xxx"
# export FEISHU_USER_ID="ou_xxx"

# Telegram:
# export TELEGRAM_BOT_TOKEN="123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11"
# export TELEGRAM_CHAT_ID="123456789"

# Discord:
# export DISCORD_WEBHOOK_URL="https://discord.com/api/webhooks/xxx"

# Slack:
# export SLACK_WEBHOOK_URL="https://hooks.slack.com/services/xxx"

# Custom Webhook:
# export CUSTOM_WEBHOOK_URL="https://your-webhook.com/endpoint"
```

### openclaw-cost-guard/_meta.json

```json
{
  "ownerId": "kn7arha4qn88fsapjx587fwad17zymk1",
  "slug": "openclaw-cost-guard",
  "version": "0.1.0",
  "publishedAt": 1770130082691
}
```

### openclaw-cost-guard/scripts/extract_cost.py

```python
#!/usr/bin/env python3
"""Extract token/cost usage from OpenClaw / Clawdbot session JSONL.

- Prefers real cost from usage.cost.total when present.
- Falls back to estimation using PRICE_* env vars if cost missing.

Usage examples:
  extract_cost.py --today
  extract_cost.py --last-days 7
  extract_cost.py --top-sessions 10
  extract_cost.py --last-days 30 --json

Env (optional fallback pricing, per 1M tokens):
  PRICE_INPUT, PRICE_OUTPUT, PRICE_CACHE_READ, PRICE_CACHE_WRITE
"""

from __future__ import annotations

import argparse
import dataclasses
import datetime as dt
import glob
import json
import os
import sys
from collections import defaultdict


@dataclasses.dataclass
class UsageRow:
    ts: dt.datetime
    session_file: str
    session_id: str | None
    provider: str | None
    model: str | None
    input_tokens: int
    output_tokens: int
    cache_read: int
    cache_write: int
    cost_total: float | None
    cost_breakdown: dict | None


def _parse_dt(s: str) -> dt.datetime | None:
    try:
        # 2026-01-28T06:15:42.062Z
        if s.endswith("Z"):
            s = s[:-1] + "+00:00"
        return dt.datetime.fromisoformat(s)
    except Exception:
        return None


def _env_price(name: str) -> float | None:
    v = os.environ.get(name)
    if not v:
        return None
    try:
        return float(v)
    except Exception:
        return None


def estimate_cost(row: UsageRow) -> float | None:
    pin = _env_price("PRICE_INPUT")
    pout = _env_price("PRICE_OUTPUT")
    pcr = _env_price("PRICE_CACHE_READ")
    pcw = _env_price("PRICE_CACHE_WRITE")
    if pin is None or pout is None:
        return None

    def per_million(tokens: int, price: float | None) -> float:
        if price is None:
            return 0.0
        return (tokens / 1_000_000.0) * price

    return (
        per_million(row.input_tokens, pin)
        + per_million(row.output_tokens, pout)
        + per_million(row.cache_read, pcr)
        + per_million(row.cache_write, pcw)
    )


def iter_jsonl_files() -> list[str]:
    home = os.path.expanduser("~")
    paths = []
    paths += glob.glob(os.path.join(home, ".openclaw", "agents", "*", "sessions", "*.jsonl"))
    paths += glob.glob(os.path.join(home, ".clawdbot", "agents", "*", "sessions", "*.jsonl"))
    return sorted(set(paths))


def extract_rows(files: list[str]) -> list[UsageRow]:
    rows: list[UsageRow] = []

    for fp in files:
        session_id = None
        provider = None
        model = None

        try:
            with open(fp, "r", encoding="utf-8", errors="replace") as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        j = json.loads(line)
                    except Exception:
                        continue

                    t = j.get("timestamp")
                    if isinstance(t, str):
                        ts = _parse_dt(t)
                    else:
                        ts = None

                    typ = j.get("type")

                    if typ == "session":
                        session_id = j.get("id")
                        continue

                    if typ == "model_change":
                        provider = j.get("provider")
                        model = j.get("modelId")
                        continue

                    # OpenClaw stores usage under j["message"]["usage"].
                    # Some logs may also include top-level usage.
                    usage = None
                    if isinstance(j.get("usage"), dict):
                        usage = j.get("usage")
                    elif isinstance(j.get("message"), dict) and isinstance(j["message"].get("usage"), dict):
                        usage = j["message"].get("usage")

                    if not isinstance(usage, dict) or ts is None:
                        continue

                    cost = usage.get("cost") if isinstance(usage.get("cost"), dict) else None
                    cost_total = None
                    if cost and isinstance(cost.get("total"), (int, float)):
                        cost_total = float(cost.get("total"))

                    rows.append(
                        UsageRow(
                            ts=ts,
                            session_file=fp,
                            session_id=session_id,
                            provider=j.get("provider") or provider,
                            model=j.get("model") or model,
                            input_tokens=int(usage.get("input") or 0),
                            output_tokens=int(usage.get("output") or 0),
                            cache_read=int(usage.get("cacheRead") or 0),
                            cache_write=int(usage.get("cacheWrite") or 0),
                            cost_total=cost_total,
                            cost_breakdown=cost,
                        )
                    )

        except FileNotFoundError:
            continue

    return rows


def main() -> int:
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--today", action="store_true")
    g.add_argument("--yesterday", action="store_true")
    g.add_argument("--last-days", type=int)

    ap.add_argument("--top-sessions", type=int, default=0)
    ap.add_argument("--json", action="store_true")

    # Budget alerts
    ap.add_argument("--budget-usd", type=float, default=0.0, help="If >0, warn/exit nonzero when total cost exceeds this budget")
    ap.add_argument("--budget-mode", choices=["warn", "exit"], default="exit", help="warn: print alert; exit: exit code 2 on breach")

    args = ap.parse_args()

    now = dt.datetime.now(dt.timezone.utc)
    if args.today:
        start = now.date()
        end = start
    elif args.yesterday:
        start = (now - dt.timedelta(days=1)).date()
        end = start
    else:
        days = int(args.last_days)
        start = (now - dt.timedelta(days=days - 1)).date()
        end = now.date()

    files = iter_jsonl_files()
    rows = extract_rows(files)

    # Filter by date range
    def in_range(r: UsageRow) -> bool:
        d = r.ts.date()
        return start <= d <= end

    rows = [r for r in rows if in_range(r)]

    daily = defaultdict(lambda: {"calls": 0, "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0, "cost": 0.0, "costEstimated": 0.0, "missingCostCalls": 0})

    # Session aggregation
    per_session = defaultdict(lambda: {"calls": 0, "cost": 0.0, "costEstimated": 0.0, "input": 0, "output": 0, "file": None, "provider": None, "model": None})

    for r in rows:
        d = r.ts.date().isoformat()
        daily[d]["calls"] += 1
        daily[d]["input"] += r.input_tokens
        daily[d]["output"] += r.output_tokens
        daily[d]["cacheRead"] += r.cache_read
        daily[d]["cacheWrite"] += r.cache_write

        sid = r.session_id or os.path.basename(r.session_file)
        ps = per_session[sid]
        ps["calls"] += 1
        ps["input"] += r.input_tokens
        ps["output"] += r.output_tokens
        ps["file"] = r.session_file
        ps["provider"] = r.provider
        ps["model"] = r.model

        if r.cost_total is not None:
            daily[d]["cost"] += r.cost_total
            ps["cost"] += r.cost_total
        else:
            daily[d]["missingCostCalls"] += 1
            est = estimate_cost(r)
            if est is not None:
                daily[d]["costEstimated"] += est
                ps["costEstimated"] += est

    # Total cost across selected range (for budgets)
    total_cost = 0.0
    for v in daily.values():
        total_cost += float(v["cost"] + v["costEstimated"])

    budget_breached = args.budget_usd and total_cost > float(args.budget_usd)

    # Output
    if args.json:
        out = {
            "range": {"start": str(start), "end": str(end)},
            "days": dict(sorted(daily.items())),
            "total": {"cost": total_cost},
        }
        if args.budget_usd:
            out["budget"] = {
                "usd": float(args.budget_usd),
                "breached": bool(budget_breached),
                "mode": args.budget_mode,
            }
        if args.top_sessions:
            top = sorted(per_session.items(), key=lambda kv: (kv[1]["cost"] + kv[1]["costEstimated"]), reverse=True)[: int(args.top_sessions)]
            out["topSessions"] = [
                {
                    "session": k,
                    **v,
                    "total": v["cost"] + v["costEstimated"],
                }
                for k, v in top
            ]
        print(json.dumps(out, indent=2))
        if budget_breached and args.budget_mode == "exit":
            return 2
        return 0

    # Text output (compact)
    for d in sorted(daily.keys()):
        v = daily[d]
        total = v["cost"] + v["costEstimated"]
        suffix = "" if v["missingCostCalls"] == 0 else f" (missingCostCalls={v['missingCostCalls']})"
        print(f"{d}  calls={v['calls']}  cost=${total:.4f}{suffix}")

    if args.budget_usd:
        status = "OK" if not budget_breached else "BREACHED"
        print(f"\nBudget: ${float(args.budget_usd):.2f}  Total: ${total_cost:.4f}  Status: {status}")
        if budget_breached:
            print("ALERT: budget exceeded")

    if args.top_sessions:
        print("\nTop sessions:")
        top = sorted(per_session.items(), key=lambda kv: (kv[1]["cost"] + kv[1]["costEstimated"]), reverse=True)[: int(args.top_sessions)]
        for sid, v in top:
            total = v["cost"] + v["costEstimated"]
            short = os.path.basename(v.get("file") or "")
            print(f"- ${total:.4f}  calls={v['calls']}  {sid}  ({short})")

    if budget_breached and args.budget_mode == "exit":
        return 2

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### package.json

```json
{
  "name": "usage-visualizer",
  "version": "1.1.3",
  "description": "Advanced usage statistics and high-fidelity visual reporting for OpenClaw. 100% local processing.",
  "main": "scripts/run_usage_report.py",
  "scripts": {
    "fetch": "python3 scripts/fetch_usage.py",
    "report": "python3 scripts/report.py",
    "report:image": "python3 scripts/run_usage_report.py --mode image --period today",
    "report:text": "python3 scripts/run_usage_report.py --mode text --period today"
  },
  "keywords": [
    "openclaw",
    "usage",
    "analytics",
    "visualizer",
    "local-first"
  ],
  "author": "VintLin",
  "license": "MIT",
  "homepage": "https://github.com/VintLin/llm-cost-monitor",
  "repository": {
    "type": "git",
    "url": "https://github.com/VintLin/llm-cost-monitor"
  },
  "openclaw": {
    "emoji": "📊",
    "os": [
      "darwin",
      "linux"
    ],
    "requires": {
      "bins": [
        "python3",
        "chromium"
      ],
      "env": [
        "OPENCLAW_WORKSPACE"
      ]
    },
    "install": [
      {
        "id": "pip-deps",
        "kind": "exec",
        "command": "pip3 install -r requirements.txt",
        "label": "Install Python dependencies"
      }
    ]
  }
}
```

### requirements.txt

```text
pyyaml>=6.0
html2image>=2.0.0
Pillow>=10.0.0
```

### scripts/alert.py

```python
#!/usr/bin/env python3
"""
Budget alerts for LLM Cost Monitor
"""
import argparse
import sys
import os
from datetime import datetime, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from store import UsageStore


def check_budget(
    store: UsageStore,
    budget_usd: float,
    period: str = "today",
    provider: str = None,
    mode: str = "exit"  # "exit" (exit code 2 on breach) or "warn" (just warn)
) -> dict:
    """
    Check if usage exceeds budget
    
    Args:
        store: UsageStore instance
        budget_usd: Budget in USD
        period: "today", "yesterday", "week", "month"
        provider: Optional provider filter
        mode: "exit" or "warn"
    
    Returns:
        dict with keys: exceeded (bool), cost (float), budget (float), message (str)
    """
    today = datetime.now()
    
    if period == "today":
        start_date = end_date = today.strftime("%Y-%m-%d")
        period_name = "today"
    elif period == "yesterday":
        yesterday = today - timedelta(days=1)
        start_date = end_date = yesterday.strftime("%Y-%m-%d")
        period_name = "yesterday"
    elif period == "week":
        start_date = (today - timedelta(days=6)).strftime("%Y-%m-%d")
        end_date = today.strftime("%Y-%m-%d")
        period_name = "last 7 days"
    elif period == "month":
        start_date = today.replace(day=1).strftime("%Y-%m-%d")
        end_date = today.strftime("%Y-%m-%d")
        period_name = "this month"
    else:
        raise ValueError(f"Unknown period: {period}")
    
    # Get cost
    cost = store.get_total_cost(start_date, end_date, provider)
    
    # Check if exceeded
    exceeded = cost > budget_usd
    
    # Format message
    provider_str = f" ({provider})" if provider else ""
    
    if exceeded:
        pct_over = ((cost - budget_usd) / budget_usd) * 100
        message = f"⚠️ ALERT: {period_name}{provider_str} cost ${cost:.2f} exceeded budget ${budget_usd:.2f} by {pct_over:.1f}%"
    else:
        pct_left = ((budget_usd - cost) / budget_usd) * 100
        message = f"✅ {period_name}{provider_str} cost ${cost:.2f} is within budget ${budget_usd:.2f} ({pct_left:.1f}% remaining)"
    
    return {
        "exceeded": exceeded,
        "cost": cost,
        "budget": budget_usd,
        "period": period_name,
        "provider": provider,
        "message": message,
        "exit_code": 2 if exceeded and mode == "exit" else 0
    }


def main():
    parser = argparse.ArgumentParser(description="Budget alert for LLM usage")
    parser.add_argument("--budget-usd", type=float, required=True, help="Budget threshold in USD")
    parser.add_argument("--period", type=str, default="today", 
                       choices=["today", "yesterday", "week", "month"],
                       help="Period to check")
    parser.add_argument("--provider", type=str, help="Filter by provider")
    parser.add_argument("--mode", type=str, default="exit",
                       choices=["exit", "warn"],
                       help="Action on breach: 'exit' (exit code 2) or 'warn' (just print)")
    
    args = parser.parse_args()
    
    store = UsageStore()
    
    result = check_budget(
        store,
        budget_usd=args.budget_usd,
        period=args.period,
        provider=args.provider,
        mode=args.mode
    )
    
    print(result["message"])
    
    sys.exit(result["exit_code"])


if __name__ == "__main__":
    main()
```

### scripts/calc_cost.py

```python
"""
Model pricing data for LLM cost calculation
Based on LiteLLM's model_prices_and_context_window.json
Updated: 2026-02-16
"""
import json
import os
from typing import Dict, Optional, Tuple, Set

# Track models without pricing
UNKNOWN_MODELS: Set[str] = set()


def get_unknown_models() -> Set[str]:
    """Get set of models without pricing"""
    return UNKNOWN_MODELS.copy()


def clear_unknown_models():
    """Clear unknown models tracking"""
    UNKNOWN_MODELS.clear()

# Model pricing (per 1M tokens)
# Format: "model_name": {"input": price, "output": price, "cache_read": price, "cache_creation": price}
MODEL_PRICING = {
    # OpenAI Models
    "gpt-5": {"input": 1.25, "output": 10.0, "cache_read": 0, "cache_creation": 0},
    "gpt-5-mini": {"input": 0.25, "output": 1.0, "cache_read": 0, "cache_creation": 0},
    "gpt-4.1": {"input": 2.0, "output": 8.0, "cache_read": 0, "cache_creation": 0},
    "gpt-4.1-mini": {"input": 0.15, "output": 0.6, "cache_read": 0, "cache_creation": 0},
    "gpt-4.1-nano": {"input": 0.1, "output": 0.4, "cache_read": 0, "cache_creation": 0},
    "gpt-4o": {"input": 2.5, "output": 10.0, "cache_read": 0, "cache_creation": 0},
    "gpt-4o-mini": {"input": 0.15, "output": 0.6, "cache_read": 0, "cache_creation": 0},
    "gpt-4o-audio-preview": {"input": 2.5, "output": 10.0, "cache_read": 0, "cache_creation": 0},
    "gpt-4o-realtime-preview": {"input": 2.5, "output": 10.0, "cache_read": 0, "cache_creation": 0},
    "o1": {"input": 15.0, "output": 60.0, "cache_read": 0, "cache_creation": 0},
    "o1-mini": {"input": 1.1, "output": 4.4, "cache_read": 0, "cache_creation": 0},
    "o1-pro": {"input": 15.0, "output": 60.0, "cache_read": 0, "cache_creation": 0},
    "gpt-4-turbo": {"input": 10.0, "output": 30.0, "cache_read": 0, "cache_creation": 0},
    "gpt-4-turbo-2024-04-09": {"input": 10.0, "output": 30.0, "cache_read": 0, "cache_creation": 0},
    "gpt-4": {"input": 30.0, "output": 60.0, "cache_read": 0, "cache_creation": 0},
    "gpt-4-32k": {"input": 60.0, "output": 120.0, "cache_read": 0, "cache_creation": 0},
    "gpt-3.5-turbo": {"input": 0.5, "output": 1.5, "cache_read": 0, "cache_creation": 0},
    "gpt-3.5-turbo-0125": {"input": 0.5, "output": 1.5, "cache_read": 0, "cache_creation": 0},
    "gpt-3.5-turbo-1106": {"input": 1.0, "output": 2.0, "cache_read": 0, "cache_creation": 0},

    # Anthropic Models
    "claude-opus-4.1": {"input": 15.0, "output": 75.0, "cache_read": 1.5, "cache_creation": 18.75},
    "claude-opus-4": {"input": 15.0, "output": 75.0, "cache_read": 1.5, "cache_creation": 18.75},
    "claude-opus-3-5": {"input": 15.0, "output": 75.0, "cache_read": 1.5, "cache_creation": 18.75},
    "claude-sonnet-4.5": {"input": 3.0, "output": 15.0, "cache_read": 0.3, "cache_creation": 3.75},
    "claude-sonnet-4": {"input": 3.0, "output": 15.0, "cache_read": 0.3, "cache_creation": 3.75},
    "claude-sonnet-3.5": {"input": 3.0, "output": 15.0, "cache_read": 0.3, "cache_creation": 3.75},
    "claude-3.5-sonnet-20241022": {"input": 3.0, "output": 15.0, "cache_read": 0.3, "cache_creation": 3.75},
    "claude-3.5-sonnet-20240620": {"input": 3.0, "output": 15.0, "cache_read": 0.3, "cache_creation": 3.75},
    "claude-3.5-haiku": {"input": 0.25, "output": 1.25, "cache_read": 0.03, "cache_creation": 0.3},
    "claude-3.5-haiku-20240620": {"input": 0.25, "output": 1.25, "cache_read": 0.03, "cache_creation": 0.3},
    "claude-3-opus": {"input": 15.0, "output": 75.0, "cache_read": 0, "cache_creation": 0},
    "claude-3-sonnet": {"input": 3.0, "output": 15.0, "cache_read": 0, "cache_creation": 0},
    "claude-3-haiku": {"input": 0.25, "output": 1.25, "cache_read": 0, "cache_creation": 0},

    # MiniMax Models
    "minimax": {"input": 0.0, "output": 0.0, "cache_read": 0, "cache_creation": 0},
    "minimax-m2.5": {"input": 0.0, "output": 0.0, "cache_read": 0, "cache_creation": 0},
    "MiniMax-M2.5": {"input": 0.0, "output": 0.0, "cache_read": 0, "cache_creation": 0},

    # Gemini Models
    "gemini-2.0-flash-exp": {"input": 0.0, "output": 0.0, "cache_read": 0, "cache_creation": 0},
    "gemini-2.0-flash-thinking-exp": {"input": 0.0, "output": 0.0, "cache_read": 0, "cache_creation": 0},
    "gemini-3-flash": {"input": 0.075, "output": 0.3, "cache_read": 0, "cache_creation": 0},
    "gemini-1.5-pro": {"input": 1.25, "output": 5.0, "cache_read": 0, "cache_creation": 0},
    "gemini-1.5-flash": {"input": 0.075, "output": 0.3, "cache_read": 0, "cache_creation": 0},
    "gemini-1.5-flash-8b": {"input": 0.0375, "output": 0.15, "cache_read": 0, "cache_creation": 0},
    "gemini-1.0-pro": {"input": 0.5, "output": 1.5, "cache_read": 0, "cache_creation": 0},
    "gemini-1.0-pro-vision": {"input": 0.25, "output": 0.5, "cache_read": 0, "cache_creation": 0},
    "gemini-ultra": {"input": 2.0, "output": 6.0, "cache_read": 0, "cache_creation": 0},
}

# Model aliases (map common names to pricing keys)
MODEL_ALIASES = {
    # OpenAI
    "gpt-4o-2024-05-13": "gpt-4o",
    "gpt-4o-mini-2024-07-18": "gpt-4o-mini",
    "chatgpt-4o-latest": "gpt-4o",
    "chatgpt-4o-mini-latest": "gpt-4o-mini",
    "gpt-4-turbo-preview": "gpt-4-turbo",
    "gpt-4-0125-preview": "gpt-4-turbo",
    "gpt-4-1106-preview": "gpt-4-turbo",
    "o1-2024-12-17": "o1",
    "o1-mini-2024-09-16": "o1-mini",

    # Anthropic
    "claude-opus-4-5-20250501": "claude-opus-4.1",
    "claude-sonnet-4-5-20250501": "claude-sonnet-4.5",
    "claude-sonnet-3.5-20240620": "claude-sonnet-3.5",
    "claude-3-5-sonnet-20240620": "claude-sonnet-3.5",
    "claude-3-5-haiku-20240620": "claude-3.5-haiku",
    "claude-3-opus-20240229": "claude-3-opus",
    "claude-3-sonnet-20240229": "claude-3-sonnet",
    "claude-3-haiku-20240307": "claude-3-haiku",

    # Gemini
    "gemini-1.5-pro-001": "gemini-1.5-pro",
    "gemini-1.5-flash-001": "gemini-1.5-flash",
    "gemini-1.5-flash-8b-exp-0924": "gemini-1.5-flash-8b",
    "gemini-1.5-flash-exp-0820": "gemini-1.5-flash",
    "gemini-1.0-pro-001": "gemini-1.0-pro",
    "gemini-1.0-pro-vision-001": "gemini-1.0-pro-vision",
}


def get_pricing(model: str) -> Optional[Dict]:
    """Get pricing for a model"""
    # Check aliases first
    pricing_key = MODEL_ALIASES.get(model, model)

    # Try exact match
    if pricing_key in MODEL_PRICING:
        return MODEL_PRICING[pricing_key]

    # Try partial match (e.g., gpt-4o-mini matches gpt-4o-mini)
    for key in MODEL_PRICING:
        if key in model or model in key:
            return MODEL_PRICING[key]

    return None


def calculate_cost(
    model: str,
    input_tokens: int = 0,
    output_tokens: int = 0,
    cache_read_tokens: int = 0,
    cache_creation_tokens: int = 0
) -> Tuple[float, float]:
    """
    Calculate cost for a request

    Args:
        model: Model name
        input_tokens: Number of input tokens
        output_tokens: Number of output tokens
        cache_read_tokens: Number of cache read tokens (Anthropic)
        cache_creation_tokens: Number of cache creation tokens (Anthropic)

    Returns:
        (Cost, Savings) in USD
    """
    pricing = get_pricing(model)

    if pricing is None:
        # No pricing available - track and return 0
        UNKNOWN_MODELS.add(model)
        return 0.0, 0.0

    # Base cost calculation
    input_price = pricing.get("input", 0) / 1_000_000
    output_price = pricing.get("output", 0) / 1_000_000
    cache_read_price = pricing.get("cache_read", 0) / 1_000_000
    cache_creation_price = pricing.get("cache_creation", 0) / 1_000_000

    # Calculate costs
    # For regular input tokens (not from cache)
    billable_input = input_tokens - cache_read_tokens
    if billable_input < 0:
        billable_input = 0

    input_cost = billable_input * input_price

    # Cache read tokens (90% discount for Anthropic)
    cache_read_cost = cache_read_tokens * cache_read_price

    # Cache creation tokens
    cache_creation_cost = cache_creation_tokens * cache_creation_price

    # Output tokens
    output_cost = output_tokens * output_price

    total_cost = input_cost + cache_read_cost + cache_creation_cost + output_cost

    # Calculate Savings (What it would have cost without cache)
    # Savings = (cache_read_tokens * input_price) - cache_read_cost
    savings = cache_read_tokens * (input_price - cache_read_price)
    if savings < 0: savings = 0

    return float(round(total_cost, 6)), float(round(savings, 6))


def load_pricing_from_file(filepath: str) -> Dict:
    """Load pricing from a JSON file"""
    if os.path.exists(filepath):
        with open(filepath, 'r') as f:
            return json.load(f)
    return {}


def save_pricing_to_file(pricing: Dict, filepath: str):
    """Save pricing to a JSON file"""
    with open(filepath, 'w') as f:
        json.dump(pricing, f, indent=2)


if __name__ == "__main__":
    # Test
    test_cases = [
        ("gpt-4o", 1000, 500, 0, 0),
        ("claude-sonnet-4.5", 1000, 500, 2000, 500),
        ("gemini-1.5-pro", 5000, 1000, 0, 0),
    ]

    print("Cost Calculation Test:")
    print("-" * 50)
    for model, inp, out, cache_r, cache_c in test_cases:
        cost, savings = calculate_cost(model, inp, out, cache_r, cache_c)
        print(f"{model}: {inp} in, {out} out, {cache_r} cache_r, {cache_c} cache_c = ${cost:.4f} (Saved: ${savings:.4f})")
```

### scripts/fetch_usage.py

```python
#!/usr/bin/env python3
"""
Fetch usage data from OpenClaw session logs. 100% Local.
"""
import argparse
import json
import os
import sys
import glob
from datetime import datetime, timedelta
from typing import Dict, List

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from store import UsageStore
from calc_cost import calculate_cost


# Default OpenClaw session paths
DEFAULT_OPENCLAW_PATHS = [
    os.path.expanduser("~/.openclaw/agents/*/sessions/*.jsonl"),
    os.path.expanduser("~/.clawdbot/agents/*/sessions/*.jsonl"),
]


def find_session_files(patterns: List[str] = None) -> List[str]:
    """Find all OpenClaw session JSONL files"""
    if patterns is None:
        patterns = DEFAULT_OPENCLAW_PATHS

    files = []
    for pattern in patterns:
        files.extend(glob.glob(pattern))

    return sorted(set(files))


def parse_openclaw_session(file_path: str, date: str = None) -> List[Dict]:
    """Parse OpenClaw session file and extract usage data"""
    usage_records = []

    try:
        with open(file_path, 'r') as f:
            for line in f:
                if not line.strip():
                    continue

                try:
                    data = json.loads(line)
                except json.JSONDecodeError:
                    continue

                # Extract timestamp to filter by date
                timestamp = data.get("timestamp") or data.get("created_at")
                record_date = datetime.now().strftime("%Y-%m-%d")
                if timestamp:
                    try:
                        # Handle various timestamp formats
                        if isinstance(timestamp, (int, float)):
                            record_date = datetime.fromtimestamp(timestamp / 1000).strftime("%Y-%m-%d")
                        else:
                            record_date = datetime.fromisoformat(timestamp.replace("Z", "+00:00")).strftime("%Y-%m-%d")

                        if date and record_date != date:
                            continue
                    except (ValueError, OSError):
                        pass

                # Extract usage data from message
                message = data.get("message", {})

                # Try different paths for usage
                usage = (
                    message.get("usage") or
                    data.get("usage") or
                    data.get("metrics", {}).get("usage")
                )

                if not usage:
                    continue

                # Extract model info
                model = (
                    message.get("model") or
                    data.get("model") or
                    data.get("model_alias") or
                    "unknown"
                )

                # Determine provider from model
                model_lower = model.lower()
                if "claude" in model_lower or "anthropic" in model_lower:
                    provider = "anthropic"
                elif "gpt" in model_lower or "openai" in model_lower:
                    provider = "openai"
                elif "gemini" in model_lower:
                    provider = "gemini"
                else:
                    provider = "unknown"

                # Extract token counts
                input_tokens = usage.get("inputTokens", 0) or usage.get("input_tokens", 0) or 0
                output_tokens = usage.get("outputTokens", 0) or usage.get("output_tokens", 0) or 0
                total_tokens = usage.get("totalTokens", 0) or usage.get("total_tokens", 0) or 0

                # Handle combined total if separate not available
                if not input_tokens and not output_tokens and total_tokens:
                    input_tokens = total_tokens // 2
                    output_tokens = total_tokens - input_tokens

                # Cache tokens (Anthropic)
                cache_read_tokens = usage.get("cacheReadTokens", 0) or usage.get("cache_read_tokens", 0) or 0
                cache_creation_tokens = usage.get("cacheCreationTokens", 0) or usage.get("cache_creation_tokens", 0) or 0

                # Cost - prefer real cost if available
                cost = None
                if isinstance(usage.get("cost"), dict):
                    cost = usage.get("cost", {}).get("total")
                elif "cost" in usage:
                    cost = usage.get("cost")
                elif "totalCost" in usage:
                    cost = usage.get("totalCost")
                
                # If no real cost, calculate it
                if cost is None:
                    cost_val, savings = calculate_cost(model, input_tokens, output_tokens, cache_read_tokens, cache_creation_tokens)
                else:
                    cost_val = cost
                    _, savings = calculate_cost(model, input_tokens, output_tokens, cache_read_tokens, cache_creation_tokens)

                if input_tokens or output_tokens or cost_val:
                    usage_records.append({
                        "date": record_date,
                        "provider": provider,
                        "model": model,
                        "input_tokens": input_tokens,
                        "output_tokens": output_tokens,
                        "cache_read_tokens": cache_read_tokens,
                        "cache_creation_tokens": cache_creation_tokens,
                        "cost": cost_val,
                        "savings": savings
                    })

    except Exception as e:
        pass

    return usage_records


def fetch_openclow_usage(date: str = None, storage_path: str = "~/.llm-cost-monitor", force_full: bool = False) -> int:
    """Fetch usage from OpenClaw sessions"""
    store = UsageStore(storage_path)

    if date and not force_full:
        store.clear_records(date=date, source="session")
    elif force_full:
        store.clear_records(source="session")

    session_files = find_session_files()
    if not session_files:
        return 0

    total_records = 0
    for file_path in session_files:
        records = parse_openclaw_session(file_path, date)
        for record in records:
            # Use the agent directory name as the unique source identifier
            source_id = os.path.basename(os.path.dirname(os.path.dirname(file_path)))
            app = "openclaw" if ".openclaw" in file_path else "clawdbot"

            store.add_usage(
                date=record["date"],
                provider=record["provider"],
                source_id=source_id,
                model=record["model"],
                app=app,
                source="session",
                input_tokens=record["input_tokens"],
                output_tokens=record["output_tokens"],
                cache_read_tokens=record.get("cache_read_tokens", 0),
                cache_creation_tokens=record.get("cache_creation_tokens", 0),
                cost=record["cost"],
                savings=record.get("savings", 0)
            )
            total_records += 1

    return total_records


def main():
    parser = argparse.ArgumentParser(description="Fetch LLM usage data")
    parser.add_argument("--date", type=str, help="Specific date (YYYY-MM-DD)")
    parser.add_argument("--today", action="store_true", help="Fetch today's usage")
    parser.add_argument("--yesterday", action="store_true", help="Fetch yesterday's usage")
    parser.add_argument("--last-days", type=int, help="Fetch last N days")
    parser.add_argument("--full", action="store_true", help="Full scan")

    args = parser.parse_args()

    dates = []
    today = datetime.now()

    if args.today:
        dates.append(today.strftime("%Y-%m-%d"))
    elif args.yesterday:
        dates.append((today - timedelta(days=1)).strftime("%Y-%m-%d"))
    elif args.last_days:
        for i in range(args.last_days):
            dates.append((today - timedelta(days=i+1)).strftime("%Y-%m-%d"))
    elif args.date:
        dates.append(args.date)
    else:
        dates.append(today.strftime("%Y-%m-%d"))

    # Workspace handling
    storage_path = os.environ.get("OPENCLAW_WORKSPACE", "~/.llm-cost-monitor")

    if args.full:
        fetch_openclow_usage(date=None, storage_path=storage_path, force_full=True)
    else:
        for date in dates:
            fetch_openclow_usage(date, storage_path)


if __name__ == "__main__":
    main()
```

### scripts/generate_report_image.py

```python
#!/usr/bin/env python3
"""
Generate LLM cost report image with smart cropping.
Usage: python3 generate_report_image.py [--today|--yesterday|--period week|month]
"""
import argparse
import os
import sys
from pathlib import Path

# Add scripts dir to path
SCRIPT_DIR = Path(__file__).parent
sys.path.insert(0, str(SCRIPT_DIR))

from html2image import Html2Image
from PIL import Image
from fetch_usage import UsageStore
from datetime import datetime, timedelta


def generate_image(start_date: str = None, end_date: str = None, output_path: str = None):
    """Generate cost report image with smart cropping."""
    
    # Default: today
    if not start_date:
        today = datetime.now()
        start_date = today.replace(day=1).strftime("%Y-%m-%d")
        end_date = today.strftime("%Y-%m-%d")
    
    # Use script directory as working dir
    script_dir = Path(__file__).parent
    os.chdir(script_dir)
    
    # Determine trusted output directory
    # 1. User provided output_path
    # 2. OPENCLAW_WORKSPACE environment variable
    # 3. Project root (parent of script_dir)
    workspace = os.environ.get("OPENCLAW_WORKSPACE")
    project_root = script_dir.parent
    
    if output_path:
        final_output_path = Path(output_path)
    elif workspace:
        final_output_path = Path(workspace) / "llm-cost-report.png"
    else:
        final_output_path = project_root / "llm-cost-report.png"
    
    # Temporary files for processing
    # Use the same directory as final output for intermediate files to stay in "trusted" zone
    output_dir = final_output_path.parent
    html_path = output_dir / "llm-cost-report.html"
    raw_png_path = output_dir / "llm-cost-report-raw.png"
    
    print(f"Generating report for {start_date} ~ {end_date}")
    
    # Fetch data
    store = UsageStore()
    data = store.get_daily_summary(start_date, end_date)
    
    if not data:
        print("No data found for the specified period")
        return None
    
    # Import here to generate HTML
    from html_report import generate_html_report
    html = generate_html_report(store, start_date, end_date)
    
    # Save HTML
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"HTML saved to {html_path}")
    
    # Generate image with html2image
    hti = Html2Image()
    hti.output_path = str(output_dir)
    # High-resolution PPT viewport (1440p style ratio, increased height for safety)
    hti.size = (1200, 1000) 
    hti.screenshot(url=str(html_path), save_as=raw_png_path.name)
    
    # Verify raw image was created
    if not raw_png_path.exists() or raw_png_path.stat().st_size < 100:
        print(f"Error: Failed to generate raw image at {raw_png_path}")
        return None

    # Smart crop: detect content bounds
    try:
        img = Image.open(raw_png_path)
        w, h = img.size
        data = img.load()
        bg = data[0, 0]  # Background color from top-left
        
        # Find content bounds
        # Use a slightly lower threshold to catch subtle text/borders at the bottom
        threshold = 5
        top, bottom, left, right = h, 0, w, 0
        for y in range(h):
            for x in range(w):
                p = data[x, y]
                if abs(p[0]-bg[0]) > threshold or abs(p[1]-bg[1]) > threshold or abs(p[2]-bg[2]) > threshold:
                    top, bottom = min(top, y), max(bottom, y)
                    left, right = min(left, x), max(right, x)
        
        # Crop with generous padding to ensure rounded corners and shadows are visible
        padding_x = 40
        padding_y = 50
        left = max(0, left - padding_x)
        top = max(0, top - padding_y)
        right = min(w, right + padding_x)
        bottom = min(h, bottom + padding_y)
        
        cropped = img.crop((left, top, right, bottom))
        
        # Save to final path
        cropped.save(final_output_path)
    except Exception as e:
        print(f"Error during image processing: {e}")
        return None
    finally:
        # Cleanup temp files
        if html_path.exists(): html_path.unlink()
        if raw_png_path.exists(): raw_png_path.unlink()
    
    # Final validation
    if not final_output_path.exists() or final_output_path.stat().st_size < 100:
        print(f"Error: Final image missing or invalid at {final_output_path}")
        return None

    final_w = right - left
    final_h = bottom - top
    print(f"Generated: {final_w}x{final_h} -> {final_output_path}")
    
    return str(final_output_path)


def main():
    parser = argparse.ArgumentParser(description="Generate LLM cost report image")
    parser.add_argument("--today", action="store_true", help="Today's report")
    parser.add_argument("--yesterday", action="store_true", help="Yesterday's report")
    parser.add_argument("--period", choices=["week", "month"], help="Period: week or month")
    parser.add_argument("--start", help="Start date (YYYY-MM-DD)")
    parser.add_argument("--end", help="End date (YYYY-MM-DD)")
    parser.add_argument("--output", "-o", help="Output path")
    
    args = parser.parse_args()
    
    today = datetime.now()
    
    if args.today:
        start = end = today.strftime("%Y-%m-%d")
    elif args.yesterday:
        yesterday = today - timedelta(days=1)
        start = end = yesterday.strftime("%Y-%m-%d")
    elif args.period == "week":
        start = (today - timedelta(days=7)).strftime("%Y-%m-%d")
        end = today.strftime("%Y-%m-%d")
    elif args.period == "month":
        start = today.replace(day=1).strftime("%Y-%m-%d")
        end = today.strftime("%Y-%m-%d")
    elif args.start and args.end:
        start, end = args.start, args.end
    else:
        # Default: this month
        start = today.replace(day=1).strftime("%Y-%m-%d")
        end = today.strftime("%Y-%m-%d")
    
    # Change to script directory
    os.chdir(Path(__file__).parent)
    
    res = generate_image(start, end, args.output)
    if not res:
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/html_report.py

```python
#!/usr/bin/env python3
"""
Generate visually appealing HTML reports for LLM cost monitoring - Vertical Stacked PPT Style V5 (Fixed Logic)
"""
import argparse
import os
import sys
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from store import UsageStore


def generate_html_report(
    store: UsageStore,
    start_date: str = None,
    end_date: str = None,
    title: str = "AI 消耗"
) -> str:
    """Generate a horizontal PPT-style HTML report with improved Top-N logic and detailed labels"""
    
    today_dt = datetime.now()
    if not start_date:
        # Default start to the beginning of the week or month
        start_date = today_dt.replace(day=1).strftime("%Y-%m-%d")
    if not end_date:
        end_date = today_dt.strftime("%Y-%m-%d")
    
    # Trend ranges (Fixed 30 days)
    last_30_dates = [(today_dt - timedelta(days=i)).strftime("%Y-%m-%d") for i in range(29, -1, -1)]
    trend_start_date = last_30_dates[0]
    
    # Comparison range (Previous period of same length)
    requested_start = datetime.strptime(start_date, "%Y-%m-%d")
    requested_end = datetime.strptime(end_date, "%Y-%m-%d")
    period_days = (requested_end - requested_start).days + 1
    prev_start_date = (requested_start - timedelta(days=period_days)).strftime("%Y-%m-%d")
    prev_end_date = (requested_start - timedelta(days=1)).strftime("%Y-%m-%d")

    # Fetch data
    all_data = store.get_usage(min(trend_start_date, prev_start_date), end_date)
    
    daily_total = {}
    daily_models = {}
    period_model_tokens = {}
    period_model_cost = {}
    total_savings = 0
    prev_period_cost = 0
    trend_model_tokens = {} # For selecting Top N models over 30 days

    for record in all_data:
        date = record['date']
        model = record['model']
        
        # Daily aggregations for trends
        if date not in daily_total: daily_total[date] = {'cost': 0, 'tokens': 0}
        daily_total[date]['cost'] += record['cost']
        daily_total[date]['tokens'] += record['input_tokens'] + record['output_tokens']
        
        if date not in daily_models: daily_models[date] = {}
        if model not in daily_models[date]: daily_models[date][model] = {'cost': 0, 'tokens': 0}
        daily_models[date][model]['cost'] += record['cost']
        daily_models[date][model]['tokens'] += record['input_tokens'] + record['output_tokens']
        
        # Requested period stats
        if start_date <= date <= end_date:
            period_model_tokens[model] = period_model_tokens.get(model, 0) + record['input_tokens'] + record['output_tokens']
            period_model_cost[model] = period_model_cost.get(model, 0) + record['cost']
            total_savings += record.get('savings', 0)
            
        # 30-day Trend period stats (for picking Top models to show as lines)
        if trend_start_date <= date <= end_date:
            trend_model_tokens[model] = trend_model_tokens.get(model, 0) + record['input_tokens'] + record['output_tokens']
            
        # Previous period stats
        if prev_start_date <= date <= prev_end_date:
            prev_period_cost += record['cost']

    total_cost = sum(period_model_cost.values())
    total_tokens = sum(period_model_tokens.values())
    days_count = len(set(r['date'] for r in all_data if start_date <= r['date'] <= end_date)) or 1
    
    # Increase to Top 5 for Trend lines
    top_trend_models = sorted(trend_model_tokens.keys(), key=lambda x: -trend_model_tokens[x])[:5]
    colors = ["#10b981", "#3b82f6", "#f59e0b", "#a855f7", "#ec4899", "#06b6d4"]

    def fmt_tokens(t):
        if t >= 1000000: return f"{t/1000000:.1f}M"
        if t >= 1000: return f"{t/1000:.1f}K"
        return str(int(t))
    def fmt_cost(c): return f"${c:.2f}"

    def get_trend_svg(dates, key, width=580, height=140):
        max_val = max([daily_total.get(d, {}).get(key, 0) for d in dates] or [1]) or 1
        svg = f'<svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" style="overflow:visible;display:block">'
        svg += f'<defs><linearGradient id="g-{key}" x1="0%" y1="0%" x2="0%" y2="100%"><stop offset="0%" style="stop-color:{colors[0]};stop-opacity:0.2"/><stop offset="100%" style="stop-color:{colors[0]};stop-opacity:0"/></linearGradient></defs>'
        pts = [f"{(i/(len(dates)-1))*width:.1f},{height-(daily_total.get(d,{}).get(key,0)/max_val*height):.1f}" for i, d in enumerate(dates)]
        path = "L".join(pts)
        svg += f'<path d="M{path} L{width},{height} L0,{height} Z" fill="url(#g-{key})" /><path d="M{path}" fill="none" stroke="{colors[0]}" stroke-width="3" />'
        for idx, m in enumerate(top_trend_models):
            m_pts = [f"{(i/(len(dates)-1))*width:.1f},{height-(daily_models.get(d,{}).get(m,{}).get(key,0)/max_val*height):.1f}" for i, d in enumerate(dates)]
            svg += f'<path d="M{"L".join(m_pts)}" fill="none" stroke="{colors[(idx+1)%len(colors)]}" stroke-width="1.2" stroke-dasharray="3,2" opacity="0.7" />'
        return svg + '</svg>'

    last_7_dates = [(today_dt - timedelta(days=i)).strftime("%Y-%m-%d") for i in range(6, -1, -1)]
    avg_unit_cost = (total_cost / total_tokens * 1000000) if total_tokens > 0 else 0
    daily_avg_cost = (total_cost / days_count) if days_count > 0 else 0
    
    growth_html = ""
    if prev_period_cost > 0:
        growth_pct_val = ((total_cost - prev_period_cost) / prev_period_cost * 100)
        # Use high-contrast colors for visibility on gradient background
        # White text on translucent dark background for maximum readability
        color = "#ff4d4f" if growth_pct_val > 0 else "#b7eb8f"
        symbol = "↑" if growth_pct_val > 0 else "↓"
        growth_html = f'<span style="background:rgba(0,0,0,0.25);color:{color};padding:2px 10px;border-radius:100px;font-size:14px;margin-left:12px;font-weight:700;display:inline-flex;align-items:center">{symbol}{abs(growth_pct_val):.1f}%</span>'

    def clean_m(m):
        for k in ['MiniMax', 'Claude', 'Gemini', 'GPT']:
            if k.lower() in m.lower(): return k
        return (m[:10]+'..') if len(m)>10 else m

    html = f"""<!DOCTYPE html>
<html>
<head><meta charset="UTF-8"><title>{title}</title></head>
<body style="margin:0;padding:0;font-family:-apple-system,sans-serif;background:#0d0d0d;color:#fff">
    <div style="width:1100px;margin:0 auto;padding:40px;display:flex;gap:24px;align-items:stretch">
        
        <!-- Left Column -->
        <div style="width:380px;display:flex;flex-direction:column;gap:20px">
            <div style="background:linear-gradient(135deg,#059669,#10b981);border-radius:24px;padding:32px;box-shadow:0 10px 15px rgba(0,0,0,0.3)">
                <div style="font-size:16px;opacity:0.9;margin-bottom:8px">Usage Summary</div>
                <div style="font-size:56px;font-weight:800;line-height:1">{fmt_tokens(total_tokens)} <span style="font-size:20px;opacity:0.8;font-weight:600">Tokens</span></div>
                <div style="display:flex;align-items:baseline;margin-top:12px">
                    <span style="font-size:28px;font-weight:700">{fmt_cost(total_cost)}</span>{growth_html}
                </div>
                {f'<div style="margin-top:16px;font-size:14px;font-weight:600;color:#f0fdf4;display:flex;align-items:center"><span style="background:rgba(255,255,255,0.2);width:18px;height:18px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;margin-right:8px;font-size:10px">⚡</span>Saved {fmt_cost(total_savings)}</div>' if total_savings > 0 else ""}
            </div>

            <div style="background:#1a1a1a;border-radius:24px;padding:28px;border:1px solid #2a2a2a;flex-grow:1;display:flex;flex-direction:column">
                <div style="font-size:16px;font-weight:700;margin-bottom:20px;color:#10b981">Model Efficiency (Period)</div>
                <div style="flex-grow:1">
                """
    
    # Efficiency list: models used in CURRENT PERIOD
    sorted_period_models = sorted(period_model_tokens.keys(), key=lambda x: -period_model_tokens[x])
    for m in sorted_period_models[:6]:
        tokens = period_model_tokens[m]
        cost = period_model_cost[m]
        pct = (tokens / total_tokens * 100) if total_tokens > 0 else 0
        u_cost = (cost / tokens * 1000000) if tokens > 0 else 0
        html += f"""<div style="margin-bottom:24px">
                <div style="display:flex;justify-content:space-between;margin-bottom:8px;font-size:13px"><span style="color:#10b981;font-weight:600">{m[:18]}</span><span>{fmt_tokens(tokens)}</span></div>
                <div style="height:6px;background:#2a2a2a;border-radius:3px;overflow:hidden;margin-bottom:6px"><div style="height:100%;width:{pct:.1f}%;background:#10b981"></div></div>
                <div style="font-size:10px;color:#6b7280;display:flex;justify-content:space-between"><span>Unit Cost: ${u_cost:.2f}/M</span><span>Cost: {fmt_cost(cost)}</span></div></div>"""
    
    html += f"""
                </div>
            </div>

            <div style="background:#1a1a1a;border-radius:24px;padding:28px;border:1px solid #2a2a2a;display:flex;flex-direction:column;gap:16px">
                <div style="display:flex;justify-content:space-between;align-items:center"><span style="font-size:12px;color:#6b7280">Unit Cost</span><span style="font-size:20px;font-weight:700;color:#10b981">${avg_unit_cost:.2f}/M</span></div>
                <div style="height:1px;background:#2a2a2a"></div>
                <div style="display:flex;justify-content:space-between;align-items:center"><span style="font-size:12px;color:#6b7280">Daily Avg</span><span style="font-size:20px;font-weight:700;color:#10b981">{fmt_cost(daily_avg_cost)}</span></div>
            </div>
        </div>

        <!-- Right Column -->
        <div style="flex:1;display:flex;flex-direction:column;gap:24px">
            <div style="background:#1a1a1a;border-radius:24px;padding:32px;border:1px solid #2a2a2a">
                <div style="font-size:18px;font-weight:700;margin-bottom:24px;color:#10b981">Last 7 Days Activity</div>
                <div style="display:flex;gap:12px;align-items:flex-end;height:140px;padding-top:20px">
                """
    
    max_day_tok = max([daily_total.get(d,{}).get('tokens',0) for d in last_7_dates] or [1]) or 1
    for d in last_7_dates:
        tokens = daily_total.get(d,{}).get('tokens',0)
        h_pct = (tokens / max_day_tok * 100)
        label = datetime.strptime(d,"%Y-%m-%d").strftime("%m/%d")
        html += f"""<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:10px">
                    <div style="font-size:10px;color:#10b981;font-weight:600">{fmt_tokens(tokens) if tokens>0 else ''}</div>
                    <div style="width:100%;background:#2a2a2a;border-radius:8px;height:120px;position:relative;overflow:hidden">
                    <div style="position:absolute;bottom:0;width:100%;height:{h_pct:.1f}%;background:linear-gradient(0deg,#059669,#10b981);border-radius:4px"></div></div>
                    <span style="font-size:11px;color:#6b7280">{label}</span></div>"""
                    
    html += f"""
                </div>
            </div>

            <div style="background:#1a1a1a;border-radius:24px;padding:32px;border:1px solid #2a2a2a;flex-grow:1;display:flex;flex-direction:column">
                <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:24px">
                    <div style="font-size:18px;font-weight:700;color:#10b981">Trends (30D)</div>
                    <div style="display:flex;flex-wrap:wrap;justify-content:flex-end;gap:8px;font-size:10px;max-width:350px">
                        <div style="display:flex;align-items:center;gap:4px"><span style="width:10px;height:2px;background:{colors[0]}"></span>Total</div>
                        {" ".join([f'<div style="display:flex;align-items:center;gap:4px"><span style="width:10px;height:0;border-top:1.5px dashed {colors[i+1]}"></span>{clean_m(m)}</div>' for i, m in enumerate(top_trend_models)])}
                    </div>
                </div>
                <div style="margin-bottom:40px;flex-grow:1">
                    <div style="display:flex;justify-content:space-between;font-size:11px;color:#6b7280;margin-bottom:12px"><span>Token Trends</span><span>Peak: {fmt_tokens(max([daily_total.get(d,{}).get('tokens',0) for d in last_30_dates] or [0]))}</span></div>
                    {get_trend_svg(last_30_dates, 'tokens', width=620, height=140)}
                </div>
                <div style="flex-grow:1">
                    <div style="display:flex;justify-content:space-between;font-size:11px;color:#6b7280;margin-bottom:12px"><span>Cost Trends (USD)</span><span>Peak: {fmt_cost(max([daily_total.get(d,{}).get('cost',0) for d in last_30_dates] or [0]))}</span></div>
                    {get_trend_svg(last_30_dates, 'cost', width=620, height=140)}
                </div>
            </div>
        </div>
    </div>
</body>
</html>
"""
    return html


def main():
    parser = argparse.ArgumentParser(description="Generate HTML report")
    parser.add_argument("--start", type=str, help="Start date (YYYY-MM-DD)")
    parser.add_argument("--end", type=str, help="End date (YYYY-MM-DD)")
    parser.add_argument("--output", type=str, default="/tmp/llm-cost-report.html", help="Output HTML file")
    parser.add_argument("--title", type=str, default="AI Usage", help="Report title")
    args = parser.parse_args()
    store = UsageStore()
    html = generate_html_report(store, args.start, args.end, args.title)
    with open(args.output, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"HTML report saved to: {args.output}")


if __name__ == "__main__":
    main()
```

### scripts/notify.py

```python
#!/usr/bin/env python3
"""
Notification output for LLM Cost Monitor
Outputs formatted messages for different channels
OpenClaw's message tool handles actual delivery
"""
import argparse
import json
import sys


def format_for_channel(data: dict, channel: str) -> str:
    """Format notification data for specific channel"""
    
    # Build common message
    total_cost = data.get("total_cost", 0)
    period = data.get("period", "today")
    tokens = data.get("tokens", {})
    cache_savings = data.get("cache_savings", {})
    
    if channel == "feishu":
        # Feishu: use text with basic formatting
        lines = [
            f"💰 LLM 成本报告 - {period}",
            f"总费用: ${total_cost:.2f}",
            f"Token: {tokens.get('total', 0):,}",
        ]
        if cache_savings.get("total_savings", 0) > 0:
            lines.append(f"💡 Cache节省: ${cache_savings['total_savings']:.2f}")
        return "\n".join(lines)
    
    elif channel == "telegram":
        # Telegram: Markdown format
        lines = [
            f"💰 *LLM Cost Report - {period}*",
            f"Total: ${total_cost:.2f}",
            f"Tokens: {tokens.get('total', 0):,}",
        ]
        if cache_savings.get("total_savings", 0) > 0:
            lines.append(f"💡 Cache: ${cache_savings['total_savings']:.2f}")
        return "\n".join(lines)
    
    elif channel == "discord":
        # Discord: Basic with emoji
        lines = [
            f"💰 **LLM Cost Report - {period}**",
            f"Total: ${total_cost:.2f}",
            f"Tokens: {tokens.get('total', 0):,}",
        ]
        if cache_savings.get("total_savings", 0) > 0:
            lines.append(f"💡 Cache Savings: ${cache_savings['total_savings']:.2f}")
        return "\n".join(lines)
    
    else:
        # Default: plain text
        return f"LLM Cost Report - {period}: ${total_cost:.2f}"


def main():
    parser = argparse.ArgumentParser(description="Format notification for channel")
    parser.add_argument("--json", help="JSON input from report.py")
    parser.add_argument("--channel", "-c", default="feishu", 
                       choices=["feishu", "telegram", "discord", "console"],
                       help="Target channel")
    parser.add_argument("--period", "-p", default="today", help="Period name")
    
    args = parser.parse_args()
    
    if args.json:
        try:
            data = json.loads(args.json)
        except:
            print("Invalid JSON input", file=sys.stderr)
            sys.exit(1)
    else:
        # Build minimal data from args
        data = {"period": args.period, "total_cost": 0, "tokens": {}, "cache_savings": {}}
    
    output = format_for_channel(data, args.channel)
    print(output)


if __name__ == "__main__":
    main()
```

### scripts/report.py

```python
#!/usr/bin/env python3
"""
Generate usage and cost reports - text/JSON format with cache discount info
"""
import argparse
import json
import os
import sys
import yaml
from datetime import datetime, timedelta
from typing import Dict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from store import UsageStore
from calc_cost import get_pricing


def get_date_range(period: str) -> tuple:
    """Get start and end dates for a period"""
    today = datetime.now()
    today_str = today.strftime("%Y-%m-%d")
    
    if period == "today":
        return today_str, today_str
    elif period == "yesterday":
        yesterday = today - timedelta(days=1)
        return yesterday.strftime("%Y-%m-%d"), yesterday.strftime("%Y-%m-%d")
    elif period == "week":
        week_ago = today - timedelta(days=7)
        return week_ago.strftime("%Y-%m-%d"), today_str
    elif period == "month":
        month_ago = today - timedelta(days=30)
        return month_ago.strftime("%Y-%m-%d"), today_str
    else:
        return today_str, today_str


def fmt_cost(cost: float) -> str:
    if cost >= 1:
        return f"${cost:.2f}"
    return f"${cost:.4f}"


def fmt_tokens(t: int) -> str:
    if t >= 1_000_000:
        return f"{t/1_000_000:.1f}M"
    elif t >= 1_000:
        return f"{t/1_000:.1f}K"
    return str(t)


def calc_cache_savings(tokens_summary: dict) -> dict:
    """Calculate cache savings - how much saved with 90% discount on cache reads"""
    cache_read = tokens_summary.get("cache_read_tokens", 0)
    cache_write = tokens_summary.get("cache_creation_tokens", 0)
    
    if cache_read == 0 and cache_write == 0:
        return {"read_savings": 0, "write_cost": 0, "total_savings": 0}
    
    # Estimate: without cache, would pay full input price
    avg_input_price = 3.0 / 1_000_000  # Rough average $3/1M
    read_savings = cache_read * avg_input_price * 0.9
    write_cost = cache_write * avg_input_price * 1.25
    
    return {
        "read_savings": read_savings,
        "write_cost": write_cost,
        "total_savings": read_savings - write_cost
    }


def print_report(period: str, storage_path: str = "~/.llm-cost-monitor"):
    """Print usage report in text format"""
    store = UsageStore(storage_path)
    start_date, end_date = get_date_range(period)
    
    # Get data
    total_cost = store.get_total_cost(start_date, end_date)
    by_provider = store.get_cost_by_provider(start_date, end_date)
    by_model = store.get_cost_by_model(start_date, end_date)
    tokens_summary = store.get_tokens_summary(start_date, end_date)
    
    # Cache savings
    cache_savings = calc_cache_savings(tokens_summary)
    
    date_label = {"today": "Today", "yesterday": "Yesterday", "week": "This Week", "month": "This Month"}.get(period, period)
    
    print(f"\n📊 LLM Cost Report - {date_label}")
    print("=" * 50)
    print(f"Period: {start_date} to {end_date}")
    print(f"\nTotal Cost: {fmt_cost(total_cost)}")
    print(f"Total Tokens: {fmt_tokens(tokens_summary['total_tokens'])}")
    
    # Token breakdown
    print(f"\n📈 Token Breakdown:")
    print(f"   Input:  {fmt_tokens(tokens_summary['input_tokens'])}")
    print(f"   Output: {fmt_tokens(tokens_summary['output_tokens'])}")
    
    if tokens_summary.get("cache_read_tokens", 0) > 0 or tokens_summary.get("cache_creation_tokens", 0) > 0:
        print(f"   Cache R: {fmt_tokens(tokens_summary.get('cache_read_tokens', 0))}")
        print(f"   Cache W: {fmt_tokens(tokens_summary.get('cache_creation_tokens', 0))}")
        print(f"   💡 Cache Savings: {fmt_cost(cache_savings['total_savings'])}")
    
    # By provider
    if by_provider:
        print(f"\n🏢 By Provider:")
        for provider, cost in sorted(by_provider.items(), key=lambda x: x[1], reverse=True):
            pct = (cost / total_cost * 100) if total_cost > 0 else 0
            print(f"  • {provider}: {fmt_cost(cost)} ({pct:.0f}%)")
    
    # By model
    if by_model:
        print(f"\n🤖 By Model (Top 10):")
        for model, cost in sorted(by_model.items(), key=lambda x: x[1], reverse=True)[:10]:
            pct = (cost / total_cost * 100) if total_cost > 0 else 0
            print(f"  • {model}: {fmt_cost(cost)} ({pct:.0f}%)")
    
    # Unknown models
    unknown = [m for m in by_model.keys() if get_pricing(m) is None]
    if unknown:
        print(f"\n⚠️ Note: Showing real cost from sessions (no local pricing): {', '.join(unknown)}")
    
    print()


def print_json(period: str, storage_path: str = "~/.llm-cost-monitor"):
    """Print report as JSON"""
    store = UsageStore(storage_path)
    start_date, end_date = get_date_range(period)
    
    total_cost = store.get_total_cost(start_date, end_date)
    by_provider = store.get_cost_by_provider(start_date, end_date)
    by_model = store.get_cost_by_model(start_date, end_date)
    tokens_summary = store.get_tokens_summary(start_date, end_date)
    cache_savings = calc_cache_savings(tokens_summary)
    
    output = {
        "status": "success",
        "period": period,
        "start_date": start_date,
        "end_date": end_date,
        "total_cost": round(total_cost, 6),
        "tokens": {
            "input": tokens_summary.get("input_tokens", 0),
            "output": tokens_summary.get("output_tokens", 0),
            "cache_read": tokens_summary.get("cache_read_tokens", 0),
            "cache_write": tokens_summary.get("cache_creation_tokens", 0),
            "total": tokens_summary.get("total_tokens", 0)
        },
        "cache_savings": {
            "read_savings": round(cache_savings["read_savings"], 4),
            "write_cost": round(cache_savings["write_cost"], 4),
            "total_savings": round(cache_savings["total_savings"], 4)
        },
        "by_provider": {k: round(v, 4) for k, v in by_provider.items()},
        "by_model": {k: round(v, 4) for k, v in by_model.items()}
    }
    
    print(json.dumps(output, indent=2, ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser(description="Generate LLM cost reports")
    parser.add_argument("--period", type=str, choices=["today", "yesterday", "week", "month"],
                       default="today", help="Report period")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    parser.add_argument("--text", action="store_true", help="Output as text (default)")
    
    args = parser.parse_args()
    
    # Workspace handling
    workspace = os.environ.get("OPENCLAW_WORKSPACE", "~/.llm-cost-monitor")
    
    if args.json:
        print_json(args.period, workspace)
    else:
        print_report(args.period, workspace)


if __name__ == "__main__":
    main()
```

### scripts/run_usage_report.py

```python
#!/usr/bin/env python3
"""
One-step usage reporting runner.
Always syncs latest usage data first (unless --no-sync), then generates text or image report.
"""

import argparse
import os
import json
import subprocess
import sys
from pathlib import Path

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS_DIR = os.path.join(BASE_DIR, "scripts")


def run(cmd):
    result = subprocess.run(cmd, cwd=BASE_DIR, text=True, capture_output=True)
    if result.returncode != 0:
        return False, result.stdout.strip(), result.stderr.strip()
    return True, result.stdout.strip(), result.stderr.strip()


def main():
    parser = argparse.ArgumentParser(description="Sync usage data, then generate usage report")
    parser.add_argument("--mode", choices=["image", "text"], default="image", help="Report output mode")
    parser.add_argument("--period", choices=["today", "yesterday", "week", "month"], default="today")
    parser.add_argument("--no-sync", action="store_true", help="Skip fetch/sync step")
    parser.add_argument("--json", action="store_true", help="Output result as JSON")
    args = parser.parse_args()

    py = sys.executable
    results = {"steps": []}

    # Step 1: Sync
    if not args.no_sync:
        success, out, err = run([py, os.path.join(SCRIPTS_DIR, "fetch_usage.py")])
        results["steps"].append({"name": "sync", "success": success, "output": out, "error": err})
        if not success and not args.json:
            print(f"Sync failed: {err}")
            sys.exit(1)

    # Step 2: Generate Report
    if args.mode == "text":
        success, out, err = run([py, os.path.join(SCRIPTS_DIR, "report.py"), "--period", args.period, "--text"])
        results["steps"].append({"name": "text_report", "success": success, "output": out, "error": err})
        
        if args.json:
            results["status"] = "success" if success else "error"
            results["text_summary"] = out
            print(json.dumps(results, indent=2, ensure_ascii=False))
        else:
            if out: print(out)
            if err: print(err, file=sys.stderr)
            if not success: sys.exit(1)
        return

    # Image mode
    img_cmd = [py, os.path.join(SCRIPTS_DIR, "generate_report_image.py")]
    if args.period == "today":
        img_cmd.append("--today")
    elif args.period == "yesterday":
        img_cmd.append("--yesterday")
    else:
        img_cmd.extend(["--period", args.period])

    success, out, err = run(img_cmd)
    results["steps"].append({"name": "image_report", "success": success, "output": out, "error": err})

    # Try to find image path from output
    image_path = None
    if success and "->" in out:
        image_path = out.split("->")[-1].strip()

    if args.json:
        results["status"] = "success" if success else "error"
        results["image_path"] = image_path
        results["output"] = out
        print(json.dumps(results, indent=2, ensure_ascii=False))
    else:
        if out: print(out)
        if err: print(err, file=sys.stderr)
        if not success: sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/store.py

```python
"""
SQLite storage for LLM Cost Monitor
"""
import json
import os
import sqlite3
import hashlib
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional


class UsageStore:
    def __init__(self, storage_path: str = "~/.llm-cost-monitor"):
        self.storage_path = os.path.expanduser(storage_path)
        os.makedirs(self.storage_path, exist_ok=True)
        self.db_path = os.path.join(self.storage_path, "usage.db")
        self._init_db()

    def _init_db(self):
        """Initialize database schema and handle migrations"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Check if we need to migrate api_key_hash to source_id_hash
        cursor.execute("PRAGMA table_info(usage_records)")
        columns = [row[1] for row in cursor.fetchall()]
        
        if 'api_key_hash' in columns and 'source_id_hash' not in columns:
            print("Migrating database: api_key_hash -> source_id_hash")
            cursor.execute("ALTER TABLE usage_records RENAME COLUMN api_key_hash TO source_id_hash")

        # Usage records table (Safe create if not exists)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS usage_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                provider TEXT NOT NULL,
                source_id_hash TEXT NOT NULL,
                model TEXT NOT NULL,
                app TEXT DEFAULT 'openclaw',
                source TEXT DEFAULT 'session',
                input_tokens INTEGER DEFAULT 0,
                output_tokens INTEGER DEFAULT 0,
                cache_read_tokens INTEGER DEFAULT 0,
                cache_creation_tokens INTEGER DEFAULT 0,
                cost REAL DEFAULT 0,
                savings REAL DEFAULT 0,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(date, provider, source_id_hash, model, app, source)
            )
        """)

        # Create index for faster queries
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_usage_date_provider
            ON usage_records(date, provider)
        """)

        conn.commit()
        conn.close()

    def add_usage(
        self,
        date: str,
        provider: str,
        source_id: str,
        model: str,
        app: str = "openclaw",
        source: str = "session",
        input_tokens: int = 0,
        output_tokens: int = 0,
        cache_read_tokens: int = 0,
        cache_creation_tokens: int = 0,
        cost: float = 0.0,
        savings: float = 0.0,
        incremental: bool = True
    ):
        """
        Add or update usage record
        source_id is typically a local session identifier (e.g., directory name), NOT a credential.
        """
        id_hash = self._hash_source_id(source_id)

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        if incremental:
            cursor.execute("""
                INSERT INTO usage_records
                (date, provider, source_id_hash, model, app, source, input_tokens, output_tokens,
                 cache_read_tokens, cache_creation_tokens, cost, savings)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(date, provider, source_id_hash, model, app, source)
                DO UPDATE SET
                    input_tokens = usage_records.input_tokens + excluded.input_tokens,
                    output_tokens = usage_records.output_tokens + excluded.output_tokens,
                    cache_read_tokens = usage_records.cache_read_tokens + excluded.cache_read_tokens,
                    cache_creation_tokens = usage_records.cache_creation_tokens + excluded.cache_creation_tokens,
                    cost = usage_records.cost + excluded.cost,
                    savings = usage_records.savings + excluded.savings
            """, (date, provider, id_hash, model, app, source, input_tokens, output_tokens,
                  cache_read_tokens, cache_creation_tokens, cost, savings))
        else:
            cursor.execute("""
                INSERT INTO usage_records
                (date, provider, source_id_hash, model, app, source, input_tokens, output_tokens,
                 cache_read_tokens, cache_creation_tokens, cost, savings)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(date, provider, source_id_hash, model, app, source)
                DO UPDATE SET
                    input_tokens = excluded.input_tokens,
                    output_tokens = excluded.output_tokens,
                    cache_read_tokens = excluded.cache_read_tokens,
                    cache_creation_tokens = excluded.cache_creation_tokens,
                    cost = excluded.cost,
                    savings = excluded.savings
            """, (date, provider, id_hash, model, app, source, input_tokens, output_tokens,
                  cache_read_tokens, cache_creation_tokens, cost, savings))

        conn.commit()
        conn.close()

    def clear_records(self, date: Optional[str] = None, source: Optional[str] = None):
        """Clear records for a specific date or source"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        if date and source:
            cursor.execute("DELETE FROM usage_records WHERE date = ? AND source = ?", (date, source))
        elif date:
            cursor.execute("DELETE FROM usage_records WHERE date = ?", (date,))
        elif source:
            cursor.execute("DELETE FROM usage_records WHERE source = ?", (source,))
        else:
            cursor.execute("DELETE FROM usage_records")
            
        conn.commit()
        conn.close()

    def get_usage(
        self,
        start_date: str,
        end_date: str,
        provider: Optional[str] = None,
        app: Optional[str] = None,
        source: Optional[str] = None
    ) -> List[Dict]:
        """Get usage records for date range"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        query = """
            SELECT date, provider, model, app, source,
                   SUM(input_tokens) as input_tokens,
                   SUM(output_tokens) as output_tokens,
                   SUM(cache_read_tokens) as cache_read_tokens,
                   SUM(cache_creation_tokens) as cache_creation_tokens,
                   SUM(cost) as cost
            FROM usage_records
            WHERE date >= ? AND date <= ?
        """
        params = [start_date, end_date]

        if provider:
            query += " AND provider = ?"
            params.append(provider)
        if app:
            query += " AND app = ?"
            params.append(app)
        if source:
            query += " AND source = ?"
            params.append(source)

        query += " GROUP BY date, provider, model, app, source ORDER BY date DESC"

        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()

        return [dict(row) for row in rows]

    def get_total_cost(
        self,
        start_date: str,
        end_date: str,
        provider: Optional[str] = None
    ) -> float:
        """Get total cost for date range"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        query = "SELECT SUM(cost) FROM usage_records WHERE date >= ? AND date <= ?"
        params = [start_date, end_date]

        if provider:
            query += " AND provider = ?"
            params.append(provider)

        cursor.execute(query, params)
        result = cursor.fetchone()[0]
        conn.close()

        return result or 0.0

    def get_cost_by_model(
        self,
        start_date: str,
        end_date: str,
        provider: Optional[str] = None
    ) -> Dict[str, float]:
        """Get cost breakdown by model"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        query = """
            SELECT model, SUM(cost) as cost
            FROM usage_records
            WHERE date >= ? AND date <= ?
        """
        params = [start_date, end_date]

        if provider:
            query += " AND provider = ?"
            params.append(provider)

        query += " GROUP BY model ORDER BY cost DESC"

        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()

        return {row[0]: row[1] for row in rows}

    def get_cost_by_provider(
        self,
        start_date: str,
        end_date: str
    ) -> Dict[str, float]:
        """Get cost breakdown by provider"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        query = """
            SELECT provider, SUM(cost) as cost
            FROM usage_records
            WHERE date >= ? AND date <= ?
            GROUP BY provider
        """

        cursor.execute(query, [start_date, end_date])
        rows = cursor.fetchall()
        conn.close()

        return {row[0]: row[1] for row in rows}

    def get_tokens_summary(
        self,
        start_date: str,
        end_date: str,
        provider: Optional[str] = None
    ) -> Dict:
        """Get detailed token summary including cache tokens"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        query = """
            SELECT 
                SUM(input_tokens) as total_input,
                SUM(output_tokens) as total_output,
                SUM(cache_read_tokens) as total_cache_read,
                SUM(cache_creation_tokens) as total_cache_write,
                SUM(input_tokens + output_tokens) as total_tokens,
                SUM(cost) as total_cost
            FROM usage_records
            WHERE date >= ? AND date <= ?
        """
        params = [start_date, end_date]

        if provider:
            query += " AND provider = ?"
            params.append(provider)

        cursor.execute(query, params)
        row = cursor.fetchone()
        conn.close()

        if row:
            return {
                "input_tokens": row["total_input"] or 0,
                "output_tokens": row["total_output"] or 0,
                "cache_read_tokens": row["total_cache_read"] or 0,
                "cache_creation_tokens": row["total_cache_write"] or 0,
                "total_tokens": row["total_tokens"] or 0,
                "total_cost": row["total_cost"] or 0
            }
        return {
            "input_tokens": 0, "output_tokens": 0, "cache_read_tokens": 0,
            "cache_creation_tokens": 0, "total_tokens": 0, "total_cost": 0
        }

    def get_daily_summary(
        self,
        start_date: str,
        end_date: str,
        provider: Optional[str] = None
    ) -> List[Dict]:
        """Get daily summary grouped by date"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        query = """
            SELECT date,
                   SUM(input_tokens) as input_tokens,
                   SUM(output_tokens) as output_tokens,
                   SUM(cache_read_tokens) as cache_read_tokens,
                   SUM(cache_creation_tokens) as cache_creation_tokens,
                   SUM(cost) as cost
            FROM usage_records
            WHERE date >= ? AND date <= ?
        """
        params = [start_date, end_date]

        if provider:
            query += " AND provider = ?"
            params.append(provider)

        query += " GROUP BY date ORDER BY date DESC"

        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()

        return [dict(row) for row in rows]

    @staticmethod
    def _hash_source_id(source_id: str) -> str:
        """
        Hashes the local source identifier (e.g., session directory name) 
        using SHA-256 to ensure data uniqueness and idempotent syncing.
        This is NOT a credential or API key.
        """
        return hashlib.sha256(source_id.encode()).hexdigest()[:16]


def get_store() -> UsageStore:
    """Get default usage store instance"""
    return UsageStore()
```

### scripts/text_summary.py

```python
#!/usr/bin/env python3
"""
Generate raw data/text for LLM cost monitoring
"""
import os
import sys
from datetime import datetime, timedelta

# Find store.py
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from store import UsageStore

def fmt_cost(c):
    return f"${c:.2f}"

def fmt_tokens(t):
    if t >= 1000000:
        return f"{t/1000000:.1f}M"
    elif t >= 1000:
        return f"{t/1000:.1f}K"
    return str(t)

def main():
    store = UsageStore()
    today = datetime.now()
    start_date = today.replace(day=1).strftime("%Y-%m-%d")
    end_date = today.strftime("%Y-%m-%d")
    
    daily_data = store.get_usage(start_date, end_date)
    total_cost = store.get_total_cost(start_date, end_date)
    by_model = store.get_cost_by_model(start_date, end_date)
    
    # Total tokens
    total_tokens = sum(r['input_tokens'] + r['output_tokens'] for r in daily_data)
    
    # By model tokens
    by_model_tokens = {}
    for r in daily_data:
        m = r['model']
        if m not in by_model_tokens: by_model_tokens[m] = 0
        by_model_tokens[m] += r['input_tokens'] + r['output_tokens']

    print(f"📊 本月用量报告 ({start_date} ~ {end_date})")
    print(f"总消耗: {fmt_cost(total_cost)} (约 {fmt_tokens(total_tokens)} tokens)")
    print("-" * 20)
    print("模型分布 (Top 5):")
    
    sorted_models = sorted(by_model.keys(), key=lambda x: -by_model[x])[:5]
    for model in sorted_models:
        cost = by_model[model]
        tokens = by_model_tokens.get(model, 0)
        print(f"- {model[:15]}: {fmt_cost(cost)} ({fmt_tokens(tokens)})")
        
if __name__ == "__main__":
    main()
```

### usage-visualizer/_meta.json

```json
{
  "version": "1.0.1",
  "description": "Advanced usage statistics and high-fidelity visual reporting for OpenClaw. Track token consumption, model efficiency, and prompt caching savings.",
  "author": "VintLin",
  "homepage": "https://github.com/VintLin/usage-visualizer"
}
```

### usage-visualizer/examples/cron_example.sh

```shell
#!/bin/bash
# LLM Cost Monitor - Cron Examples
# Add these to your crontab (crontab -e)

PROJECT_DIR="/path/to/llm-cost-monitor"
cd "$PROJECT_DIR"

# ============================================
# Option 1: System Cron (crontab -e)
# ============================================

# ----------------------------------------
# Daily: Fetch yesterday's usage at 11 PM
# ----------------------------------------
# 0 23 * * * cd "$PROJECT_DIR" && python3 scripts/fetch_usage.py --yesterday >> /tmp/llm-cost.log 2>&1

# ----------------------------------------
# Daily: Budget check at 11:30 PM
# Exit code 2 = exceeded (can trigger external alerts)
# ----------------------------------------
# 0 23 * * * cd "$PROJECT_DIR" && python3 scripts/alert.py --budget-usd 10 --period yesterday

# ----------------------------------------
# Weekly: Send report every Monday at 9 AM
# ----------------------------------------
# 0 9 * * 1 cd "$PROJECT_DIR" && python3 scripts/report.py --period week --json >> /tmp/llm-cost-week.json

# ----------------------------------------
# Monthly: Send report on 1st of each month
# ----------------------------------------
# 0 9 1 * * cd "$PROJECT_DIR" && python3 scripts/report.py --period month


# ============================================
# Option 2: OpenClaw Cron (JSON)
# ============================================
# Add these to your OpenClaw config or via CLI

# ----------------------------------------
# Job 1: Daily fetch (recommended)
# ----------------------------------------
# {
#   "name": "llm-cost-daily-fetch",
#   "schedule": {"kind": "cron", "expr": "0 23 * * *", "tz": "Asia/Shanghai"},
#   "payload": {
#     "kind": "agentTurn",
#     "message": "Run: cd $HOME/llm-cost-monitor && python3 scripts/fetch_usage.py --yesterday"
#   },
#   "sessionTarget": "isolated",
#   "delivery": {"mode": "none"}
# }

# ----------------------------------------
# Job 2: Daily budget check + notification
# ----------------------------------------
# {
#   "name": "llm-cost-daily-alert",
#   "schedule": {"kind": "cron", "expr": "30 23 * * *", "tz": "Asia/Shanghai"},
#   "payload": {
#     "kind": "agentTurn", 
#     "message": "Run: cd $HOME/llm-cost-monitor && python3 scripts/alert.py --budget-usd 10 --period yesterday --mode warn",
#     "timeoutSeconds": 60
#   },
#   "sessionTarget": "isolated",
#   "delivery": {"mode": "announce", "channel": "feishu"}
# }

# ----------------------------------------
# Job 3: Weekly image report
# ----------------------------------------
# {
#   "name": "llm-cost-weekly-report",
#   "schedule": {"kind": "cron", "expr": "0 9 * * 1", "tz": "Asia/Shanghai"},
#   "payload": {
#     "kind": "agentTurn",
#     "message": "Run: cd $HOME/llm-cost-monitor && python3 scripts/html_report.py --period week && python3 scripts/notify.py --message 'Weekly Report' --channel feishu --image /tmp/llm-cost-report.png"
#   },
#   "sessionTarget": "isolated",
#   "delivery": {"mode": "announce", "channel": "feishu"}
# }


# ============================================
# Option 3: OpenClaw CLI
# ============================================

# Add cron job via OpenClaw CLI:
# openclaw cron add --name llm-cost-daily --schedule "0 23 * * *" --payload 'Run: python3 ~/llm-cost-monitor/scripts/fetch_usage.py --yesterday'

# List cron jobs:
# openclaw cron list

# Remove cron job:
# openclaw cron remove llm-cost-daily


# ============================================
# Environment Variables (for notifications)
# ============================================

# Feishu:
# export FEISHU_APP_ID="cli_xxx"
# export FEISHU_APP_SECRET="xxx"
# export FEISHU_USER_ID="ou_xxx"

# Telegram:
# export TELEGRAM_BOT_TOKEN="123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11"
# export TELEGRAM_CHAT_ID="123456789"

# Discord:
# export DISCORD_WEBHOOK_URL="https://discord.com/api/webhooks/xxx"

# Slack:
# export SLACK_WEBHOOK_URL="https://hooks.slack.com/services/xxx"

# Custom Webhook:
# export CUSTOM_WEBHOOK_URL="https://your-webhook.com/endpoint"
```

### usage-visualizer/package.json

```json
{
  "name": "llm-cost-monitor",
  "version": "0.1.0",
  "description": "Track and monitor LLM API usage and costs across multiple providers (OpenAI, Anthropic, Gemini)",
  "main": "scripts/fetch_usage.py",
  "scripts": {
    "fetch": "python3 scripts/fetch_usage.py",
    "report": "python3 scripts/report.py",
    "report:image": "python3 scripts/run_usage_report.py --mode image --period today",
    "report:text": "python3 scripts/run_usage_report.py --mode text --period today",
    "alert": "python3 scripts/alert.py"
  },
  "keywords": [
    "llm",
    "cost",
    "monitoring",
    "openai",
    "anthropic",
    "gemini",
    "usage",
    "tracking"
  ],
  "author": "VintLin",
  "license": "MIT",
  "homepage": "https://github.com/VintLin/llm-cost-monitor",
  "repository": {
    "type": "git",
    "url": "https://github.com/VintLin/llm-cost-monitor"
  },
  "openclaw": {
    "emoji": "💰",
    "os": ["darwin", "linux"],
    "requires": {
      "bins": ["python3"]
    }
  },
  "dependencies": {
    "pyyaml": ">=6.0",
    "requests": ">=2.28"
  }
}
```

### usage-visualizer/requirements.txt

```text
pyyaml>=6.0
requests>=2.28
```

### usage-visualizer/scripts/alert.py

```python
#!/usr/bin/env python3
"""
Budget alerts for LLM Cost Monitor
"""
import argparse
import sys
import os
from datetime import datetime, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from store import UsageStore


def check_budget(
    store: UsageStore,
    budget_usd: float,
    period: str = "today",
    provider: str = None,
    mode: str = "exit"  # "exit" (exit code 2 on breach) or "warn" (just warn)
) -> dict:
    """
    Check if usage exceeds budget
    
    Args:
        store: UsageStore instance
        budget_usd: Budget in USD
        period: "today", "yesterday", "week", "month"
        provider: Optional provider filter
        mode: "exit" or "warn"
    
    Returns:
        dict with keys: exceeded (bool), cost (float), budget (float), message (str)
    """
    today = datetime.now()
    
    if period == "today":
        start_date = end_date = today.strftime("%Y-%m-%d")
        period_name = "today"
    elif period == "yesterday":
        yesterday = today - timedelta(days=1)
        start_date = end_date = yesterday.strftime("%Y-%m-%d")
        period_name = "yesterday"
    elif period == "week":
        start_date = (today - timedelta(days=6)).strftime("%Y-%m-%d")
        end_date = today.strftime("%Y-%m-%d")
        period_name = "last 7 days"
    elif period == "month":
        start_date = today.replace(day=1).strftime("%Y-%m-%d")
        end_date = today.strftime("%Y-%m-%d")
        period_name = "this month"
    else:
        raise ValueError(f"Unknown period: {period}")
    
    # Get cost
    cost = store.get_total_cost(start_date, end_date, provider)
    
    # Check if exceeded
    exceeded = cost > budget_usd
    
    # Format message
    provider_str = f" ({provider})" if provider else ""
    
    if exceeded:
        pct_over = ((cost - budget_usd) / budget_usd) * 100
        message = f"⚠️ ALERT: {period_name}{provider_str} cost ${cost:.2f} exceeded budget ${budget_usd:.2f} by {pct_over:.1f}%"
    else:
        pct_left = ((budget_usd - cost) / budget_usd) * 100
        message = f"✅ {period_name}{provider_str} cost ${cost:.2f} is within budget ${budget_usd:.2f} ({pct_left:.1f}% remaining)"
    
    return {
        "exceeded": exceeded,
        "cost": cost,
        "budget": budget_usd,
        "period": period_name,
        "provider": provider,
        "message": message,
        "exit_code": 2 if exceeded and mode == "exit" else 0
    }


def main():
    parser = argparse.ArgumentParser(description="Budget alert for LLM usage")
    parser.add_argument("--budget-usd", type=float, required=True, help="Budget threshold in USD")
    parser.add_argument("--period", type=str, default="today", 
                       choices=["today", "yesterday", "week", "month"],
                       help="Period to check")
    parser.add_argument("--provider", type=str, help="Filter by provider")
    parser.add_argument("--mode", type=str, default="exit",
                       choices=["exit", "warn"],
                       help="Action on breach: 'exit' (exit code 2) or 'warn' (just print)")
    
    args = parser.parse_args()
    
    store = UsageStore()
    
    result = check_budget(
        store,
        budget_usd=args.budget_usd,
        period=args.period,
        provider=args.provider,
        mode=args.mode
    )
    
    print(result["message"])
    
    sys.exit(result["exit_code"])


if __name__ == "__main__":
    main()
```

### usage-visualizer/scripts/calc_cost.py

```python
"""
Model pricing data for LLM cost calculation
Based on LiteLLM's model_prices_and_context_window.json
Updated: 2026-02-16
"""
import json
import os
from typing import Dict, Optional, Tuple, Set

# Track models without pricing
UNKNOWN_MODELS: Set[str] = set()


def get_unknown_models() -> Set[str]:
    """Get set of models without pricing"""
    return UNKNOWN_MODELS.copy()


def clear_unknown_models():
    """Clear unknown models tracking"""
    UNKNOWN_MODELS.clear()

# Model pricing (per 1M tokens)
# Format: "model_name": {"input": price, "output": price, "cache_read": price, "cache_creation": price}
MODEL_PRICING = {
    # OpenAI Models
    "gpt-5": {"input": 1.25, "output": 10.0, "cache_read": 0, "cache_creation": 0},
    "gpt-5-mini": {"input": 0.25, "output": 1.0, "cache_read": 0, "cache_creation": 0},
    "gpt-4.1": {"input": 2.0, "output": 8.0, "cache_read": 0, "cache_creation": 0},
    "gpt-4.1-mini": {"input": 0.15, "output": 0.6, "cache_read": 0, "cache_creation": 0},
    "gpt-4.1-nano": {"input": 0.1, "output": 0.4, "cache_read": 0, "cache_creation": 0},
    "gpt-4o": {"input": 2.5, "output": 10.0, "cache_read": 0, "cache_creation": 0},
    "gpt-4o-mini": {"input": 0.15, "output": 0.6, "cache_read": 0, "cache_creation": 0},
    "gpt-4o-audio-preview": {"input": 2.5, "output": 10.0, "cache_read": 0, "cache_creation": 0},
    "gpt-4o-realtime-preview": {"input": 2.5, "output": 10.0, "cache_read": 0, "cache_creation": 0},
    "o1": {"input": 15.0, "output": 60.0, "cache_read": 0, "cache_creation": 0},
    "o1-mini": {"input": 1.1, "output": 4.4, "cache_read": 0, "cache_creation": 0},
    "o1-pro": {"input": 15.0, "output": 60.0, "cache_read": 0, "cache_creation": 0},
    "gpt-4-turbo": {"input": 10.0, "output": 30.0, "cache_read": 0, "cache_creation": 0},
    "gpt-4-turbo-2024-04-09": {"input": 10.0, "output": 30.0, "cache_read": 0, "cache_creation": 0},
    "gpt-4": {"input": 30.0, "output": 60.0, "cache_read": 0, "cache_creation": 0},
    "gpt-4-32k": {"input": 60.0, "output": 120.0, "cache_read": 0, "cache_creation": 0},
    "gpt-3.5-turbo": {"input": 0.5, "output": 1.5, "cache_read": 0, "cache_creation": 0},
    "gpt-3.5-turbo-0125": {"input": 0.5, "output": 1.5, "cache_read": 0, "cache_creation": 0},
    "gpt-3.5-turbo-1106": {"input": 1.0, "output": 2.0, "cache_read": 0, "cache_creation": 0},

    # Anthropic Models
    "claude-opus-4.1": {"input": 15.0, "output": 75.0, "cache_read": 1.5, "cache_creation": 18.75},
    "claude-opus-4": {"input": 15.0, "output": 75.0, "cache_read": 1.5, "cache_creation": 18.75},
    "claude-opus-3-5": {"input": 15.0, "output": 75.0, "cache_read": 1.5, "cache_creation": 18.75},
    "claude-sonnet-4.5": {"input": 3.0, "output": 15.0, "cache_read": 0.3, "cache_creation": 3.75},
    "claude-sonnet-4": {"input": 3.0, "output": 15.0, "cache_read": 0.3, "cache_creation": 3.75},
    "claude-sonnet-3.5": {"input": 3.0, "output": 15.0, "cache_read": 0.3, "cache_creation": 3.75},
    "claude-3.5-sonnet-20241022": {"input": 3.0, "output": 15.0, "cache_read": 0.3, "cache_creation": 3.75},
    "claude-3.5-sonnet-20240620": {"input": 3.0, "output": 15.0, "cache_read": 0.3, "cache_creation": 3.75},
    "claude-3.5-haiku": {"input": 0.25, "output": 1.25, "cache_read": 0.03, "cache_creation": 0.3},
    "claude-3.5-haiku-20240620": {"input": 0.25, "output": 1.25, "cache_read": 0.03, "cache_creation": 0.3},
    "claude-3-opus": {"input": 15.0, "output": 75.0, "cache_read": 0, "cache_creation": 0},
    "claude-3-sonnet": {"input": 3.0, "output": 15.0, "cache_read": 0, "cache_creation": 0},
    "claude-3-haiku": {"input": 0.25, "output": 1.25, "cache_read": 0, "cache_creation": 0},

    # MiniMax Models
    "minimax": {"input": 0.0, "output": 0.0, "cache_read": 0, "cache_creation": 0},
    "minimax-m2.5": {"input": 0.0, "output": 0.0, "cache_read": 0, "cache_creation": 0},
    "MiniMax-M2.5": {"input": 0.0, "output": 0.0, "cache_read": 0, "cache_creation": 0},

    # Gemini Models
    "gemini-2.0-flash-exp": {"input": 0.0, "output": 0.0, "cache_read": 0, "cache_creation": 0},
    "gemini-2.0-flash-thinking-exp": {"input": 0.0, "output": 0.0, "cache_read": 0, "cache_creation": 0},
    "gemini-3-flash": {"input": 0.075, "output": 0.3, "cache_read": 0, "cache_creation": 0},
    "gemini-1.5-pro": {"input": 1.25, "output": 5.0, "cache_read": 0, "cache_creation": 0},
    "gemini-1.5-flash": {"input": 0.075, "output": 0.3, "cache_read": 0, "cache_creation": 0},
    "gemini-1.5-flash-8b": {"input": 0.0375, "output": 0.15, "cache_read": 0, "cache_creation": 0},
    "gemini-1.0-pro": {"input": 0.5, "output": 1.5, "cache_read": 0, "cache_creation": 0},
    "gemini-1.0-pro-vision": {"input": 0.25, "output": 0.5, "cache_read": 0, "cache_creation": 0},
    "gemini-ultra": {"input": 2.0, "output": 6.0, "cache_read": 0, "cache_creation": 0},
}

# Model aliases (map common names to pricing keys)
MODEL_ALIASES = {
    # OpenAI
    "gpt-4o-2024-05-13": "gpt-4o",
    "gpt-4o-mini-2024-07-18": "gpt-4o-mini",
    "chatgpt-4o-latest": "gpt-4o",
    "chatgpt-4o-mini-latest": "gpt-4o-mini",
    "gpt-4-turbo-preview": "gpt-4-turbo",
    "gpt-4-0125-preview": "gpt-4-turbo",
    "gpt-4-1106-preview": "gpt-4-turbo",
    "o1-2024-12-17": "o1",
    "o1-mini-2024-09-16": "o1-mini",

    # Anthropic
    "claude-opus-4-5-20250501": "claude-opus-4.1",
    "claude-sonnet-4-5-20250501": "claude-sonnet-4.5",
    "claude-sonnet-3.5-20240620": "claude-sonnet-3.5",
    "claude-3-5-sonnet-20240620": "claude-sonnet-3.5",
    "claude-3-5-haiku-20240620": "claude-3.5-haiku",
    "claude-3-opus-20240229": "claude-3-opus",
    "claude-3-sonnet-20240229": "claude-3-sonnet",
    "claude-3-haiku-20240307": "claude-3-haiku",

    # Gemini
    "gemini-1.5-pro-001": "gemini-1.5-pro",
    "gemini-1.5-flash-001": "gemini-1.5-flash",
    "gemini-1.5-flash-8b-exp-0924": "gemini-1.5-flash-8b",
    "gemini-1.5-flash-exp-0820": "gemini-1.5-flash",
    "gemini-1.0-pro-001": "gemini-1.0-pro",
    "gemini-1.0-pro-vision-001": "gemini-1.0-pro-vision",
}


def get_pricing(model: str) -> Optional[Dict]:
    """Get pricing for a model"""
    # Check aliases first
    pricing_key = MODEL_ALIASES.get(model, model)

    # Try exact match
    if pricing_key in MODEL_PRICING:
        return MODEL_PRICING[pricing_key]

    # Try partial match (e.g., gpt-4o-mini matches gpt-4o-mini)
    for key in MODEL_PRICING:
        if key in model or model in key:
            return MODEL_PRICING[key]

    return None


def calculate_cost(
    model: str,
    input_tokens: int = 0,
    output_tokens: int = 0,
    cache_read_tokens: int = 0,
    cache_creation_tokens: int = 0
) -> Tuple[float, float]:
    """
    Calculate cost for a request

    Args:
        model: Model name
        input_tokens: Number of input tokens
        output_tokens: Number of output tokens
        cache_read_tokens: Number of cache read tokens (Anthropic)
        cache_creation_tokens: Number of cache creation tokens (Anthropic)

    Returns:
        (Cost, Savings) in USD
    """
    pricing = get_pricing(model)

    if pricing is None:
        # No pricing available - track and return 0
        UNKNOWN_MODELS.add(model)
        return 0.0, 0.0

    # Base cost calculation
    input_price = pricing.get("input", 0) / 1_000_000
    output_price = pricing.get("output", 0) / 1_000_000
    cache_read_price = pricing.get("cache_read", 0) / 1_000_000
    cache_creation_price = pricing.get("cache_creation", 0) / 1_000_000

    # Calculate costs
    # For regular input tokens (not from cache)
    billable_input = input_tokens - cache_read_tokens
    if billable_input < 0:
        billable_input = 0

    input_cost = billable_input * input_price

    # Cache read tokens (90% discount for Anthropic)
    cache_read_cost = cache_read_tokens * cache_read_price

    # Cache creation tokens
    cache_creation_cost = cache_creation_tokens * cache_creation_price

    # Output tokens
    output_cost = output_tokens * output_price

    total_cost = input_cost + cache_read_cost + cache_creation_cost + output_cost

    # Calculate Savings (What it would have cost without cache)
    # Savings = (cache_read_tokens * input_price) - cache_read_cost
    savings = cache_read_tokens * (input_price - cache_read_price)
    if savings < 0: savings = 0

    return float(round(total_cost, 6)), float(round(savings, 6))


def load_pricing_from_file(filepath: str) -> Dict:
    """Load pricing from a JSON file"""
    if os.path.exists(filepath):
        with open(filepath, 'r') as f:
            return json.load(f)
    return {}


def save_pricing_to_file(pricing: Dict, filepath: str):
    """Save pricing to a JSON file"""
    with open(filepath, 'w') as f:
        json.dump(pricing, f, indent=2)


if __name__ == "__main__":
    # Test
    test_cases = [
        ("gpt-4o", 1000, 500, 0, 0),
        ("claude-sonnet-4.5", 1000, 500, 2000, 500),
        ("gemini-1.5-pro", 5000, 1000, 0, 0),
    ]

    print("Cost Calculation Test:")
    print("-" * 50)
    for model, inp, out, cache_r, cache_c in test_cases:
        cost, savings = calculate_cost(model, inp, out, cache_r, cache_c)
        print(f"{model}: {inp} in, {out} out, {cache_r} cache_r, {cache_c} cache_c = ${cost:.4f} (Saved: ${savings:.4f})")
```

### usage-visualizer/scripts/fetch_usage.py

```python
#!/usr/bin/env python3
"""
Fetch usage data from OpenClaw sessions AND optionally from external APIs
"""
import argparse
import json
import os
import sys
import glob
import yaml
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Optional

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from store import UsageStore
from calc_cost import calculate_cost


# Default OpenClaw session paths
DEFAULT_OPENCLAW_PATHS = [
    os.path.expanduser("~/.openclaw/agents/*/sessions/*.jsonl"),
    os.path.expanduser("~/.clawdbot/agents/*/sessions/*.jsonl"),
]


def find_session_files(patterns: List[str] = None) -> List[str]:
    """Find all OpenClaw session JSONL files"""
    if patterns is None:
        patterns = DEFAULT_OPENCLAW_PATHS

    files = []
    for pattern in patterns:
        files.extend(glob.glob(pattern))

    return sorted(set(files))


def parse_openclaw_session(file_path: str, date: str = None) -> List[Dict]:
    """Parse OpenClaw session file and extract usage data"""
    usage_records = []

    try:
        with open(file_path, 'r') as f:
            for line in f:
                if not line.strip():
                    continue

                try:
                    data = json.loads(line)
                except json.JSONDecodeError:
                    continue

                # Extract timestamp to filter by date
                timestamp = data.get("timestamp") or data.get("created_at")
                record_date = datetime.now().strftime("%Y-%m-%d")
                if timestamp:
                    try:
                        # Handle various timestamp formats
                        if isinstance(timestamp, (int, float)):
                            record_date = datetime.fromtimestamp(timestamp / 1000).strftime("%Y-%m-%d")
                        else:
                            record_date = datetime.fromisoformat(timestamp.replace("Z", "+00:00")).strftime("%Y-%m-%d")

                        if date and record_date != date:
                            continue
                    except (ValueError, OSError):
                        pass

                # Extract usage data from message
                message = data.get("message", {})

                # Try different paths for usage
                usage = (
                    message.get("usage") or
                    data.get("usage") or
                    data.get("metrics", {}).get("usage")
                )

                if not usage:
                    continue

                # Extract model info
                model = (
                    message.get("model") or
                    data.get("model") or
                    data.get("model_alias") or
                    "unknown"
                )

                # Determine provider from model
                if "claude" in model.lower() or "anthropic" in model.lower():
                    provider = "anthropic"
                elif "gpt" in model.lower() or "openai" in model.lower():
                    provider = "openai"
                elif "gemini" in model.lower():
                    provider = "gemini"
                else:
                    provider = "unknown"

                # Extract token counts
                input_tokens = usage.get("inputTokens", 0) or usage.get("input_tokens", 0) or 0
                output_tokens = usage.get("outputTokens", 0) or usage.get("output_tokens", 0) or 0
                total_tokens = usage.get("totalTokens", 0) or usage.get("total_tokens", 0) or 0

                # Handle combined total if separate not available
                if not input_tokens and not output_tokens and total_tokens:
                    input_tokens = total_tokens // 2
                    output_tokens = total_tokens - input_tokens

                # Cache tokens (Anthropic)
                cache_read_tokens = usage.get("cacheReadTokens", 0) or usage.get("cache_read_tokens", 0) or 0
                cache_creation_tokens = usage.get("cacheCreationTokens", 0) or usage.get("cache_creation_tokens", 0) or 0

                # Cost - prefer real cost if available (check if field exists first)
                cost = None
                
                # Try different paths for cost
                if isinstance(usage.get("cost"), dict):
                    cost = usage.get("cost", {}).get("total")
                elif "cost" in usage:
                    cost = usage.get("cost")
                elif "totalCost" in usage:
                    cost = usage.get("totalCost")
                
                # If no real cost (None), calculate it
                if cost is None:
                    cost_val, savings = calculate_cost(model, input_tokens, output_tokens, cache_read_tokens, cache_creation_tokens)
                else:
                    # If cost provided by API/OpenClaw, we estimate savings for consistent reporting
                    cost_val = cost
                    _, savings = calculate_cost(model, input_tokens, output_tokens, cache_read_tokens, cache_creation_tokens)

                if input_tokens or output_tokens or cost_val:
                    usage_records.append({
                        "date": record_date,
                        "provider": provider,
                        "model": model,
                        "input_tokens": input_tokens,
                        "output_tokens": output_tokens,
                        "cache_read_tokens": cache_read_tokens,
                        "cache_creation_tokens": cache_creation_tokens,
                        "cost": cost_val,
                        "savings": savings
                    })

    except Exception as e:
        print(f"Error reading {file_path}: {e}")

    return usage_records


def load_config(config_path: str = "config/config.yaml") -> Dict:
    """Load optional configuration"""
    base_dir = os.path.dirname(os.path.dirname(__file__))
    paths_to_try = [
        config_path,
        os.path.join(base_dir, config_path),
        os.path.expanduser("~/.llm-cost-monitor/config.yaml"),
    ]

    for path in paths_to_try:
        if os.path.exists(path):
            with open(path, 'r') as f:
                return yaml.safe_load(f) or {}

    return {}


def fetch_openclow_usage(date: str = None, storage_path: str = "~/.llm-cost-monitor", force_full: bool = False) -> int:
    """Fetch usage from OpenClaw sessions (no config needed!)"""
    store = UsageStore(storage_path)

    # If date is specified, clear it first to avoid double counting
    if date and not force_full:
        store.clear_records(date=date, source="session")
    elif force_full:
        print("Force full scan: clearing all session records first")
        store.clear_records(source="session")

    # Find all session files
    session_files = find_session_files()

    if not session_files:
        print("No OpenClaw session files found")
        return 0

    print(f"Found {len(session_files)} session files")

    total_records = 0

    for file_path in session_files:
        records = parse_openclaw_session(file_path, date)

        for record in records:
            # Use file path as api_key hash for OpenClaw sessions
            api_key = os.path.basename(os.path.dirname(os.path.dirname(file_path)))
            
            # Determine app from path (openclaw or clawdbot)
            if ".openclaw" in file_path:
                app = "openclaw"
            elif ".clawdbot" in file_path:
                app = "clawdbot"
            else:
                app = "openclaw"

            store.add_usage(
                date=record["date"],
                provider=record["provider"],
                api_key=api_key,
                model=record["model"],
                app=app,
                source="session",
                input_tokens=record["input_tokens"],
                output_tokens=record["output_tokens"],
                cache_read_tokens=record.get("cache_read_tokens", 0),
                cache_creation_tokens=record.get("cache_creation_tokens", 0),
                cost=record["cost"],
                savings=record.get("savings", 0)
            )
            total_records += 1

    print(f"Processed {total_records} usage records from OpenClaw")
    return total_records


def main():
    parser = argparse.ArgumentParser(description="Fetch LLM usage data")
    parser.add_argument("--date", type=str, help="Specific date (YYYY-MM-DD)")
    parser.add_argument("--today", action="store_true", help="Fetch today's usage")
    parser.add_argument("--yesterday", action="store_true", help="Fetch yesterday's usage")
    parser.add_argument("--last-days", type=int, help="Fetch last N days")
    parser.add_argument("--full", action="store_true", help="Full scan of all historical sessions")
    parser.add_argument("--openclaw-only", action="store_true", help="Only read OpenClaw sessions (no external APIs)")
    parser.add_argument("--config", type=str, help="Config file path")
    parser.add_argument("--dry-run", action="store_true", help="Don't save to database")

    args = parser.parse_args()

    # Determine date(s)
    dates = []
    today = datetime.now()

    if args.today:
        dates.append(today.strftime("%Y-%m-%d"))
    elif args.yesterday:
        dates.append((today - timedelta(days=1)).strftime("%Y-%m-%d"))
    elif args.last_days:
        for i in range(args.last_days):
            date = (today - timedelta(days=i+1)).strftime("%Y-%m-%d")
            dates.append(date)
    elif args.date:
        dates.append(args.date)
    else:
        # Default to today
        dates.append(today.strftime("%Y-%m-%d"))

    # Load optional config
    config = {}
    if args.config:
        config = load_config(args.config)
    elif os.path.exists("config/config.yaml"):
        config = load_config("config/config.yaml")
    elif os.path.exists(os.path.expanduser("~/.llm-cost-monitor/config.yaml")):
        config = load_config(os.path.expanduser("~/.llm-cost-monitor/config.yaml"))

    storage_path = config.get("storage", {}).get("path", "~/.llm-cost-monitor")

    if args.full:
        print("\n🚀 Performing FULL SCAN of all sessions...")
        fetch_openclow_usage(date=None, storage_path=storage_path, force_full=True)
    else:
        # Fetch for specific dates (idempotent)
        for date in dates:
            print(f"\n{'='*50}")
            print(f"Fetching usage for {date}")
            print('='*50)

            if args.openclaw_only or not config.get("providers"):
                # Default: just OpenClaw sessions
                fetch_openclow_usage(date, storage_path)
            else:
                # TODO: Add external API fetching when config is provided
                fetch_openclow_usage(date, storage_path)
                print("\n⚠️ External API fetching not yet implemented")
                print("Config detected but only OpenClaw sessions are being read")


if __name__ == "__main__":
    main()
```

### usage-visualizer/scripts/generate_report_image.py

```python
#!/usr/bin/env python3
"""
Generate LLM cost report image with smart cropping.
Usage: python3 generate_report_image.py [--today|--yesterday|--period week|month]
"""
import argparse
import os
import sys
from pathlib import Path

# Add scripts dir to path
SCRIPT_DIR = Path(__file__).parent
sys.path.insert(0, str(SCRIPT_DIR))

from html2image import Html2Image
from PIL import Image
from fetch_usage import UsageStore
from datetime import datetime, timedelta


def generate_image(start_date: str = None, end_date: str = None, output_path: str = None):
    """Generate cost report image with smart cropping."""
    
    # Default: today
    if not start_date:
        today = datetime.now()
        start_date = today.replace(day=1).strftime("%Y-%m-%d")
        end_date = today.strftime("%Y-%m-%d")
    
    # Use script directory as working dir
    script_dir = Path(__file__).parent
    os.chdir(script_dir)
    
    # Determine trusted output directory
    # 1. User provided output_path
    # 2. OPENCLAW_WORKSPACE environment variable
    # 3. Project root (parent of script_dir)
    workspace = os.environ.get("OPENCLAW_WORKSPACE")
    project_root = script_dir.parent
    
    if output_path:
        final_output_path = Path(output_path)
    elif workspace:
        final_output_path = Path(workspace) / "llm-cost-report.png"
    else:
        final_output_path = project_root / "llm-cost-report.png"
    
    # Temporary files for processing
    # Use the same directory as final output for intermediate files to stay in "trusted" zone
    output_dir = final_output_path.parent
    html_path = output_dir / "llm-cost-report.html"
    raw_png_path = output_dir / "llm-cost-report-raw.png"
    
    print(f"Generating report for {start_date} ~ {end_date}")
    
    # Fetch data
    store = UsageStore()
    data = store.get_daily_summary(start_date, end_date)
    
    if not data:
        print("No data found for the specified period")
        return None
    
    # Import here to generate HTML
    from html_report import generate_html_report
    html = generate_html_report(store, start_date, end_date)
    
    # Save HTML
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"HTML saved to {html_path}")
    
    # Generate image with html2image
    hti = Html2Image()
    hti.output_path = str(output_dir)
    # High-resolution PPT viewport (1440p style ratio, increased height for safety)
    hti.size = (1200, 1000) 
    hti.screenshot(url=str(html_path), save_as=raw_png_path.name)
    
    # Smart crop: detect content bounds
    img = Image.open(raw_png_path)
    w, h = img.size
    data = img.load()
    bg = data[0, 0]  # Background color from top-left
    
    # Find content bounds
    # Use a slightly lower threshold to catch subtle text/borders at the bottom
    threshold = 5
    top, bottom, left, right = h, 0, w, 0
    for y in range(h):
        for x in range(w):
            p = data[x, y]
            if abs(p[0]-bg[0]) > threshold or abs(p[1]-bg[1]) > threshold or abs(p[2]-bg[2]) > threshold:
                top, bottom = min(top, y), max(bottom, y)
                left, right = min(left, x), max(right, x)
    
    # Crop with generous padding to ensure rounded corners and shadows are visible
    padding_x = 40
    padding_y = 50
    left = max(0, left - padding_x)
    top = max(0, top - padding_y)
    right = min(w, right + padding_x)
    bottom = min(h, bottom + padding_y)
    
    cropped = img.crop((left, top, right, bottom))
    
    # Save to final path
    cropped.save(final_output_path)
    
    # Cleanup temp files
    if html_path.exists(): html_path.unlink()
    if raw_png_path.exists(): raw_png_path.unlink()
    
    final_w = right - left
    final_h = bottom - top
    print(f"Generated: {final_w}x{final_h} -> {final_output_path}")
    
    return str(final_output_path)


def main():
    parser = argparse.ArgumentParser(description="Generate LLM cost report image")
    parser.add_argument("--today", action="store_true", help="Today's report")
    parser.add_argument("--yesterday", action="store_true", help="Yesterday's report")
    parser.add_argument("--period", choices=["week", "month"], help="Period: week or month")
    parser.add_argument("--start", help="Start date (YYYY-MM-DD)")
    parser.add_argument("--end", help="End date (YYYY-MM-DD)")
    parser.add_argument("--output", "-o", help="Output path")
    
    args = parser.parse_args()
    
    today = datetime.now()
    
    if args.today:
        start = end = today.strftime("%Y-%m-%d")
    elif args.yesterday:
        yesterday = today - timedelta(days=1)
        start = end = yesterday.strftime("%Y-%m-%d")
    elif args.period == "week":
        start = (today - timedelta(days=7)).strftime("%Y-%m-%d")
        end = today.strftime("%Y-%m-%d")
    elif args.period == "month":
        start = today.replace(day=1).strftime("%Y-%m-%d")
        end = today.strftime("%Y-%m-%d")
    elif args.start and args.end:
        start, end = args.start, args.end
    else:
        # Default: this month
        start = today.replace(day=1).strftime("%Y-%m-%d")
        end = today.strftime("%Y-%m-%d")
    
    # Change to script directory
    os.chdir(Path(__file__).parent)
    
    generate_image(start, end, args.output)


if __name__ == "__main__":
    main()
```

### usage-visualizer/scripts/html_report.py

```python
#!/usr/bin/env python3
"""
Generate visually appealing HTML reports for LLM cost monitoring - Vertical Stacked PPT Style V5 (Fixed Logic)
"""
import argparse
import os
import sys
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from store import UsageStore


def generate_html_report(
    store: UsageStore,
    start_date: str = None,
    end_date: str = None,
    title: str = "AI 消耗"
) -> str:
    """Generate a horizontal PPT-style HTML report with improved Top-N logic and detailed labels"""
    
    today_dt = datetime.now()
    if not start_date:
        # Default start to the beginning of the week or month
        start_date = today_dt.replace(day=1).strftime("%Y-%m-%d")
    if not end_date:
        end_date = today_dt.strftime("%Y-%m-%d")
    
    # Trend ranges (Fixed 30 days)
    last_30_dates = [(today_dt - timedelta(days=i)).strftime("%Y-%m-%d") for i in range(29, -1, -1)]
    trend_start_date = last_30_dates[0]
    
    # Comparison range (Previous period of same length)
    requested_start = datetime.strptime(start_date, "%Y-%m-%d")
    requested_end = datetime.strptime(end_date, "%Y-%m-%d")
    period_days = (requested_end - requested_start).days + 1
    prev_start_date = (requested_start - timedelta(days=period_days)).strftime("%Y-%m-%d")
    prev_end_date = (requested_start - timedelta(days=1)).strftime("%Y-%m-%d")

    # Fetch data
    all_data = store.get_usage(min(trend_start_date, prev_start_date), end_date)
    
    daily_total = {}
    daily_models = {}
    period_model_tokens = {}
    period_model_cost = {}
    total_savings = 0
    prev_period_cost = 0
    trend_model_tokens = {} # For selecting Top N models over 30 days

    for record in all_data:
        date = record['date']
        model = record['model']
        
        # Daily aggregations for trends
        if date not in daily_total: daily_total[date] = {'cost': 0, 'tokens': 0}
        daily_total[date]['cost'] += record['cost']
        daily_total[date]['tokens'] += record['input_tokens'] + record['output_tokens']
        
        if date not in daily_models: daily_models[date] = {}
        if model not in daily_models[date]: daily_models[date][model] = {'cost': 0, 'tokens': 0}
        daily_models[date][model]['cost'] += record['cost']
        daily_models[date][model]['tokens'] += record['input_tokens'] + record['output_tokens']
        
        # Requested period stats
        if start_date <= date <= end_date:
            period_model_tokens[model] = period_model_tokens.get(model, 0) + record['input_tokens'] + record['output_tokens']
            period_model_cost[model] = period_model_cost.get(model, 0) + record['cost']
            total_savings += record.get('savings', 0)
            
        # 30-day Trend period stats (for picking Top models to show as lines)
        if trend_start_date <= date <= end_date:
            trend_model_tokens[model] = trend_model_tokens.get(model, 0) + record['input_tokens'] + record['output_tokens']
            
        # Previous period stats
        if prev_start_date <= date <= prev_end_date:
            prev_period_cost += record['cost']

    total_cost = sum(period_model_cost.values())
    total_tokens = sum(period_model_tokens.values())
    days_count = len(set(r['date'] for r in all_data if start_date <= r['date'] <= end_date)) or 1
    
    # Increase to Top 5 for Trend lines
    top_trend_models = sorted(trend_model_tokens.keys(), key=lambda x: -trend_model_tokens[x])[:5]
    colors = ["#10b981", "#3b82f6", "#f59e0b", "#a855f7", "#ec4899", "#06b6d4"]

    def fmt_tokens(t):
        if t >= 1000000: return f"{t/1000000:.1f}M"
        if t >= 1000: return f"{t/1000:.1f}K"
        return str(int(t))
    def fmt_cost(c): return f"${c:.2f}"

    def get_trend_svg(dates, key, width=580, height=140):
        max_val = max([daily_total.get(d, {}).get(key, 0) for d in dates] or [1]) or 1
        svg = f'<svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" style="overflow:visible;display:block">'
        svg += f'<defs><linearGradient id="g-{key}" x1="0%" y1="0%" x2="0%" y2="100%"><stop offset="0%" style="stop-color:{colors[0]};stop-opacity:0.2"/><stop offset="100%" style="stop-color:{colors[0]};stop-opacity:0"/></linearGradient></defs>'
        pts = [f"{(i/(len(dates)-1))*width:.1f},{height-(daily_total.get(d,{}).get(key,0)/max_val*height):.1f}" for i, d in enumerate(dates)]
        path = "L".join(pts)
        svg += f'<path d="M{path} L{width},{height} L0,{height} Z" fill="url(#g-{key})" /><path d="M{path}" fill="none" stroke="{colors[0]}" stroke-width="3" />'
        for idx, m in enumerate(top_trend_models):
            m_pts = [f"{(i/(len(dates)-1))*width:.1f},{height-(daily_models.get(d,{}).get(m,{}).get(key,0)/max_val*height):.1f}" for i, d in enumerate(dates)]
            svg += f'<path d="M{"L".join(m_pts)}" fill="none" stroke="{colors[(idx+1)%len(colors)]}" stroke-width="1.2" stroke-dasharray="3,2" opacity="0.7" />'
        return svg + '</svg>'

    last_7_dates = [(today_dt - timedelta(days=i)).strftime("%Y-%m-%d") for i in range(6, -1, -1)]
    avg_unit_cost = (total_cost / total_tokens * 1000000) if total_tokens > 0 else 0
    daily_avg_cost = (total_cost / days_count) if days_count > 0 else 0
    
    growth_html = ""
    if prev_period_cost > 0:
        growth_pct_val = ((total_cost - prev_period_cost) / prev_period_cost * 100)
        # Use high-contrast colors for visibility on gradient background
        # White text on translucent dark background for maximum readability
        color = "#ff4d4f" if growth_pct_val > 0 else "#b7eb8f"
        symbol = "↑" if growth_pct_val > 0 else "↓"
        growth_html = f'<span style="background:rgba(0,0,0,0.25);color:{color};padding:2px 10px;border-radius:100px;font-size:14px;margin-left:12px;font-weight:700;display:inline-flex;align-items:center">{symbol}{abs(growth_pct_val):.1f}%</span>'

    def clean_m(m):
        for k in ['MiniMax', 'Claude', 'Gemini', 'GPT']:
            if k.lower() in m.lower(): return k
        return (m[:10]+'..') if len(m)>10 else m

    html = f"""<!DOCTYPE html>
<html>
<head><meta charset="UTF-8"><title>{title}</title></head>
<body style="margin:0;padding:0;font-family:-apple-system,sans-serif;background:#0d0d0d;color:#fff">
    <div style="width:1100px;margin:0 auto;padding:40px;display:flex;gap:24px;align-items:stretch">
        
        <!-- Left Column -->
        <div style="width:380px;display:flex;flex-direction:column;gap:20px">
            <div style="background:linear-gradient(135deg,#059669,#10b981);border-radius:24px;padding:32px;box-shadow:0 10px 15px rgba(0,0,0,0.3)">
                <div style="font-size:16px;opacity:0.9;margin-bottom:8px">Usage Summary</div>
                <div style="font-size:56px;font-weight:800;line-height:1">{fmt_tokens(total_tokens)} <span style="font-size:20px;opacity:0.8;font-weight:600">Tokens</span></div>
                <div style="display:flex;align-items:baseline;margin-top:12px">
                    <span style="font-size:28px;font-weight:700">{fmt_cost(total_cost)}</span>{growth_html}
                </div>
                {f'<div style="margin-top:16px;font-size:14px;font-weight:600;color:#f0fdf4;display:flex;align-items:center"><span style="background:rgba(255,255,255,0.2);width:18px;height:18px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;margin-right:8px;font-size:10px">⚡</span>Saved {fmt_cost(total_savings)}</div>' if total_savings > 0 else ""}
            </div>

            <div style="background:#1a1a1a;border-radius:24px;padding:28px;border:1px solid #2a2a2a;flex-grow:1;display:flex;flex-direction:column">
                <div style="font-size:16px;font-weight:700;margin-bottom:20px;color:#10b981">Model Efficiency (Period)</div>
                <div style="flex-grow:1">
                """
    
    # Efficiency list: models used in CURRENT PERIOD
    sorted_period_models = sorted(period_model_tokens.keys(), key=lambda x: -period_model_tokens[x])
    for m in sorted_period_models[:6]:
        tokens = period_model_tokens[m]
        cost = period_model_cost[m]
        pct = (tokens / total_tokens * 100) if total_tokens > 0 else 0
        u_cost = (cost / tokens * 1000000) if tokens > 0 else 0
        html += f"""<div style="margin-bottom:24px">
                <div style="display:flex;justify-content:space-between;margin-bottom:8px;font-size:13px"><span style="color:#10b981;font-weight:600">{m[:18]}</span><span>{fmt_tokens(tokens)}</span></div>
                <div style="height:6px;background:#2a2a2a;border-radius:3px;overflow:hidden;margin-bottom:6px"><div style="height:100%;width:{pct:.1f}%;background:#10b981"></div></div>
                <div style="font-size:10px;color:#6b7280;display:flex;justify-content:space-between"><span>Unit Cost: ${u_cost:.2f}/M</span><span>Cost: {fmt_cost(cost)}</span></div></div>"""
    
    html += f"""
                </div>
            </div>

            <div style="background:#1a1a1a;border-radius:24px;padding:28px;border:1px solid #2a2a2a;display:flex;flex-direction:column;gap:16px">
                <div style="display:flex;justify-content:space-between;align-items:center"><span style="font-size:12px;color:#6b7280">Unit Cost</span><span style="font-size:20px;font-weight:700;color:#10b981">${avg_unit_cost:.2f}/M</span></div>
                <div style="height:1px;background:#2a2a2a"></div>
                <div style="display:flex;justify-content:space-between;align-items:center"><span style="font-size:12px;color:#6b7280">Daily Avg</span><span style="font-size:20px;font-weight:700;color:#10b981">{fmt_cost(daily_avg_cost)}</span></div>
            </div>
        </div>

        <!-- Right Column -->
        <div style="flex:1;display:flex;flex-direction:column;gap:24px">
            <div style="background:#1a1a1a;border-radius:24px;padding:32px;border:1px solid #2a2a2a">
                <div style="font-size:18px;font-weight:700;margin-bottom:24px;color:#10b981">Last 7 Days Activity</div>
                <div style="display:flex;gap:12px;align-items:flex-end;height:140px;padding-top:20px">
                """
    
    max_day_tok = max([daily_total.get(d,{}).get('tokens',0) for d in last_7_dates] or [1]) or 1
    for d in last_7_dates:
        tokens = daily_total.get(d,{}).get('tokens',0)
        h_pct = (tokens / max_day_tok * 100)
        label = datetime.strptime(d,"%Y-%m-%d").strftime("%m/%d")
        html += f"""<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:10px">
                    <div style="font-size:10px;color:#10b981;font-weight:600">{fmt_tokens(tokens) if tokens>0 else ''}</div>
                    <div style="width:100%;background:#2a2a2a;border-radius:8px;height:120px;position:relative;overflow:hidden">
                    <div style="position:absolute;bottom:0;width:100%;height:{h_pct:.1f}%;background:linear-gradient(0deg,#059669,#10b981);border-radius:4px"></div></div>
                    <span style="font-size:11px;color:#6b7280">{label}</span></div>"""
                    
    html += f"""
                </div>
            </div>

            <div style="background:#1a1a1a;border-radius:24px;padding:32px;border:1px solid #2a2a2a;flex-grow:1;display:flex;flex-direction:column">
                <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:24px">
                    <div style="font-size:18px;font-weight:700;color:#10b981">Trends (30D)</div>
                    <div style="display:flex;flex-wrap:wrap;justify-content:flex-end;gap:8px;font-size:10px;max-width:350px">
                        <div style="display:flex;align-items:center;gap:4px"><span style="width:10px;height:2px;background:{colors[0]}"></span>Total</div>
                        {" ".join([f'<div style="display:flex;align-items:center;gap:4px"><span style="width:10px;height:0;border-top:1.5px dashed {colors[i+1]}"></span>{clean_m(m)}</div>' for i, m in enumerate(top_trend_models)])}
                    </div>
                </div>
                <div style="margin-bottom:40px;flex-grow:1">
                    <div style="display:flex;justify-content:space-between;font-size:11px;color:#6b7280;margin-bottom:12px"><span>Token Trends</span><span>Peak: {fmt_tokens(max([daily_total.get(d,{}).get('tokens',0) for d in last_30_dates] or [0]))}</span></div>
                    {get_trend_svg(last_30_dates, 'tokens', width=620, height=140)}
                </div>
                <div style="flex-grow:1">
                    <div style="display:flex;justify-content:space-between;font-size:11px;color:#6b7280;margin-bottom:12px"><span>Cost Trends (USD)</span><span>Peak: {fmt_cost(max([daily_total.get(d,{}).get('cost',0) for d in last_30_dates] or [0]))}</span></div>
                    {get_trend_svg(last_30_dates, 'cost', width=620, height=140)}
                </div>
            </div>
        </div>
    </div>
</body>
</html>
"""
    return html


def main():
    parser = argparse.ArgumentParser(description="Generate HTML report")
    parser.add_argument("--start", type=str, help="Start date (YYYY-MM-DD)")
    parser.add_argument("--end", type=str, help="End date (YYYY-MM-DD)")
    parser.add_argument("--output", type=str, default="/tmp/llm-cost-report.html", help="Output HTML file")
    parser.add_argument("--title", type=str, default="AI Usage", help="Report title")
    args = parser.parse_args()
    store = UsageStore()
    html = generate_html_report(store, args.start, args.end, args.title)
    with open(args.output, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"HTML report saved to: {args.output}")


if __name__ == "__main__":
    main()
```

### usage-visualizer/scripts/notify.py

```python
#!/usr/bin/env python3
"""
Notification output for LLM Cost Monitor
Outputs formatted messages for different channels
OpenClaw's message tool handles actual delivery
"""
import argparse
import json
import sys


def format_for_channel(data: dict, channel: str) -> str:
    """Format notification data for specific channel"""
    
    # Build common message
    total_cost = data.get("total_cost", 0)
    period = data.get("period", "today")
    tokens = data.get("tokens", {})
    cache_savings = data.get("cache_savings", {})
    
    if channel == "feishu":
        # Feishu: use text with basic formatting
        lines = [
            f"💰 LLM 成本报告 - {period}",
            f"总费用: ${total_cost:.2f}",
            f"Token: {tokens.get('total', 0):,}",
        ]
        if cache_savings.get("total_savings", 0) > 0:
            lines.append(f"💡 Cache节省: ${cache_savings['total_savings']:.2f}")
        return "\n".join(lines)
    
    elif channel == "telegram":
        # Telegram: Markdown format
        lines = [
            f"💰 *LLM Cost Report - {period}*",
            f"Total: ${total_cost:.2f}",
            f"Tokens: {tokens.get('total', 0):,}",
        ]
        if cache_savings.get("total_savings", 0) > 0:
            lines.append(f"💡 Cache: ${cache_savings['total_savings']:.2f}")
        return "\n".join(lines)
    
    elif channel == "discord":
        # Discord: Basic with emoji
        lines = [
            f"💰 **LLM Cost Report - {period}**",
            f"Total: ${total_cost:.2f}",
            f"Tokens: {tokens.get('total', 0):,}",
        ]
        if cache_savings.get("total_savings", 0) > 0:
            lines.append(f"💡 Cache Savings: ${cache_savings['total_savings']:.2f}")
        return "\n".join(lines)
    
    else:
        # Default: plain text
        return f"LLM Cost Report - {period}: ${total_cost:.2f}"


def main():
    parser = argparse.ArgumentParser(description="Format notification for channel")
    parser.add_argument("--json", help="JSON input from report.py")
    parser.add_argument("--channel", "-c", default="feishu", 
                       choices=["feishu", "telegram", "discord", "console"],
                       help="Target channel")
    parser.add_argument("--period", "-p", default="today", help="Period name")
    
    args = parser.parse_args()
    
    if args.json:
        try:
            data = json.loads(args.json)
        except:
            print("Invalid JSON input", file=sys.stderr)
            sys.exit(1)
    else:
        # Build minimal data from args
        data = {"period": args.period, "total_cost": 0, "tokens": {}, "cache_savings": {}}
    
    output = format_for_channel(data, args.channel)
    print(output)


if __name__ == "__main__":
    main()
```

### usage-visualizer/scripts/report.py

```python
#!/usr/bin/env python3
"""
Generate usage and cost reports - text/JSON format with cache discount info
"""
import argparse
import json
import os
import sys
import yaml
from datetime import datetime, timedelta
from typing import Dict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from store import UsageStore
from calc_cost import get_pricing


def load_config(config_path: str = "config/config.yaml") -> Dict:
    """Load configuration"""
    paths_to_try = [
        config_path,
        os.path.join(os.path.dirname(os.path.dirname(__file__)), config_path),
        os.path.expanduser("~/.llm-cost-monitor/config.yaml"),
    ]
    for path in paths_to_try:
        if os.path.exists(path):
            with open(path, 'r') as f:
                return yaml.safe_load(f)
    return {"providers": {}, "budget": {}, "storage": {}}


def get_date_range(period: str) -> tuple:
    """Get start and end dates for a period"""
    today = datetime.now()
    today_str = today.strftime("%Y-%m-%d")
    
    if period == "today":
        return today_str, today_str
    elif period == "yesterday":
        yesterday = today - timedelta(days=1)
        return yesterday.strftime("%Y-%m-%d"), yesterday.strftime("%Y-%m-%d")
    elif period == "week":
        week_ago = today - timedelta(days=7)
        return week_ago.strftime("%Y-%m-%d"), today_str
    elif period == "month":
        month_ago = today - timedelta(days=30)
        return month_ago.strftime("%Y-%m-%d"), today_str
    else:
        return today_str, today_str


def fmt_cost(cost: float) -> str:
    if cost >= 1:
        return f"${cost:.2f}"
    return f"${cost:.4f}"


def fmt_tokens(t: int) -> str:
    if t >= 1_000_000:
        return f"{t/1_000_000:.1f}M"
    elif t >= 1_000:
        return f"{t/1_000:.1f}K"
    return str(t)


def calc_cache_savings(tokens_summary: dict) -> dict:
    """Calculate cache savings - how much saved with 90% discount on cache reads"""
    cache_read = tokens_summary.get("cache_read_tokens", 0)
    cache_write = tokens_summary.get("cache_creation_tokens", 0)
    
    if cache_read == 0 and cache_write == 0:
        return {"read_savings": 0, "write_cost": 0, "total_savings": 0}
    
    # Estimate: without cache, would pay full input price
    # With cache read at 90% discount, savings = cache_read * 90% of average input price
    avg_input_price = 3.0 / 1_000_000  # Rough average $3/1M
    read_savings = cache_read * avg_input_price * 0.9
    write_cost = cache_write * avg_input_price * 1.25  # Cache write is 125% of regular
    
    return {
        "read_savings": read_savings,
        "write_cost": write_cost,
        "total_savings": read_savings - write_cost
    }


def print_report(period: str, config: Dict):
    """Print usage report in text format"""
    storage_path = config.get("storage", {}).get("path", "~/.llm-cost-monitor")
    store = UsageStore(storage_path)
    
    start_date, end_date = get_date_range(period)
    
    # Get data
    total_cost = store.get_total_cost(start_date, end_date)
    by_provider = store.get_cost_by_provider(start_date, end_date)
    by_model = store.get_cost_by_model(start_date, end_date)
    tokens_summary = store.get_tokens_summary(start_date, end_date)
    budget_limit = config.get("budget", {}).get("monthly_limit", 0)
    
    # Cache savings
    cache_savings = calc_cache_savings(tokens_summary)
    
    date_label = {"today": "Today", "yesterday": "Yesterday", "week": "This Week", "month": "This Month"}.get(period, period)
    
    print(f"\n💰 LLM Cost Report - {date_label}")
    print("=" * 50)
    print(f"Period: {start_date} to {end_date}")
    print(f"\nTotal Cost: {fmt_cost(total_cost)}")
    print(f"Total Tokens: {fmt_tokens(tokens_summary['total_tokens'])}")
    
    # Token breakdown
    print(f"\n📊 Token Breakdown:")
    print(f"   Input:  {fmt_tokens(tokens_summary['input_tokens'])}")
    print(f"   Output: {fmt_tokens(tokens_summary['output_tokens'])}")
    
    if tokens_summary.get("cache_read_tokens", 0) > 0 or tokens_summary.get("cache_creation_tokens", 0) > 0:
        print(f"   Cache R: {fmt_tokens(tokens_summary.get('cache_read_tokens', 0))}")
        print(f"   Cache W: {fmt_tokens(tokens_summary.get('cache_creation_tokens', 0))}")
        print(f"   💡 Cache Savings: {fmt_cost(cache_savings['total_savings'])}")
    
    # By provider
    if by_provider:
        print(f"\n📊 By Provider:")
        for provider, cost in sorted(by_provider.items(), key=lambda x: x[1], reverse=True):
            pct = (cost / total_cost * 100) if total_cost > 0 else 0
            print(f"  • {provider}: {fmt_cost(cost)} ({pct:.0f}%)")
    
    # By model
    if by_model:
        print(f"\n📈 By Model (Top 10):")
        for model, cost in sorted(by_model.items(), key=lambda x: x[1], reverse=True)[:10]:
            pct = (cost / total_cost * 100) if total_cost > 0 else 0
            print(f"  • {model}: {fmt_cost(cost)} ({pct:.0f}%)")
    
    # Budget
    if budget_limit > 0:
        pct = (total_cost / budget_limit * 100) if budget_limit > 0 else 0
        status = "✅" if pct < 80 else "⚠️" if pct < 100 else "🔴"
        print(f"\n🎯 Budget: {fmt_cost(total_cost)} / {fmt_cost(budget_limit)} ({pct:.0f}%) {status}")
    
    # Unknown models
    unknown = [m for m in by_model.keys() if get_pricing(m) is None]
    if unknown:
        print(f"\n⚠️ Note: Showing real cost from sessions (no local pricing): {', '.join(unknown)}")
    
    print()


def print_json(period: str, config: Dict):
    """Print report as JSON"""
    storage_path = config.get("storage", {}).get("path", "~/.llm-cost-monitor")
    store = UsageStore(storage_path)
    
    start_date, end_date = get_date_range(period)
    
    total_cost = store.get_total_cost(start_date, end_date)
    by_provider = store.get_cost_by_provider(start_date, end_date)
    by_model = store.get_cost_by_model(start_date, end_date)
    tokens_summary = store.get_tokens_summary(start_date, end_date)
    cache_savings = calc_cache_savings(tokens_summary)
    
    output = {
        "period": period,
        "start_date": start_date,
        "end_date": end_date,
        "total_cost": round(total_cost, 6),
        "tokens": {
            "input": tokens_summary.get("input_tokens", 0),
            "output": tokens_summary.get("output_tokens", 0),
            "cache_read": tokens_summary.get("cache_read_tokens", 0),
            "cache_write": tokens_summary.get("cache_creation_tokens", 0),
            "total": tokens_summary.get("total_tokens", 0)
        },
        "cache_savings": {
            "read_savings": round(cache_savings["read_savings"], 4),
            "write_cost": round(cache_savings["write_cost"], 4),
            "total_savings": round(cache_savings["total_savings"], 4)
        },
        "by_provider": {k: round(v, 4) for k, v in by_provider.items()},
        "by_model": {k: round(v, 4) for k, v in by_model.items()}
    }
    
    budget_limit = config.get("budget", {}).get("monthly_limit", 0)
    if budget_limit > 0:
        output["budget"] = {
            "limit": budget_limit,
            "used": round(total_cost, 4),
            "percentage": round(total_cost / budget_limit * 100, 1)
        }
    
    print(json.dumps(output, indent=2, ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser(description="Generate LLM cost reports")
    parser.add_argument("--period", type=str, choices=["today", "yesterday", "week", "month"],
                       default="today", help="Report period")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    parser.add_argument("--text", action="store_true", help="Output as text (default)")
    parser.add_argument("--config", type=str, default="config/config.yaml", help="Config file path")
    
    args = parser.parse_args()
    config = load_config(args.config)
    
    if args.json:
        print_json(args.period, config)
    else:
        print_report(args.period, config)


if __name__ == "__main__":
    main()
```

### usage-visualizer/scripts/run_usage_report.py

```python
#!/usr/bin/env python3
"""
One-step usage reporting runner.
Always syncs latest usage data first (unless --no-sync), then generates text or image report.
"""

import argparse
import os
import subprocess
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS_DIR = os.path.join(BASE_DIR, "scripts")


def run(cmd):
    result = subprocess.run(cmd, cwd=BASE_DIR, text=True, capture_output=True)
    if result.stdout:
        print(result.stdout.strip())
    if result.stderr:
        print(result.stderr.strip())
    if result.returncode != 0:
        raise RuntimeError(f"Command failed: {' '.join(cmd)}")


def main():
    parser = argparse.ArgumentParser(description="Sync usage data, then generate usage report")
    parser.add_argument("--mode", choices=["image", "text"], default="image", help="Report output mode")
    parser.add_argument("--period", choices=["today", "yesterday", "week", "month"], default="today")
    parser.add_argument("--no-sync", action="store_true", help="Skip fetch/sync step")
    args = parser.parse_args()

    py = sys.executable

    if not args.no_sync:
        run([py, os.path.join(SCRIPTS_DIR, "fetch_usage.py")])

    if args.mode == "text":
        run([py, os.path.join(SCRIPTS_DIR, "report.py"), "--period", args.period, "--text"])
        return

    # image mode
    img_cmd = [py, os.path.join(SCRIPTS_DIR, "generate_report_image.py")]
    if args.period == "today":
        img_cmd.append("--today")
    elif args.period == "yesterday":
        img_cmd.append("--yesterday")
    else:
        img_cmd.extend(["--period", args.period])

    run(img_cmd)


if __name__ == "__main__":
    main()
```

### usage-visualizer/scripts/store.py

```python
"""
SQLite storage for LLM Cost Monitor
"""
import json
import os
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional


class UsageStore:
    def __init__(self, storage_path: str = "~/.llm-cost-monitor"):
        self.storage_path = os.path.expanduser(storage_path)
        os.makedirs(self.storage_path, exist_ok=True)
        self.db_path = os.path.join(self.storage_path, "usage.db")
        self._init_db()

    def _init_db(self):
        """Initialize database schema"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Usage records table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS usage_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                provider TEXT NOT NULL,
                api_key_hash TEXT NOT NULL,
                model TEXT NOT NULL,
                app TEXT DEFAULT 'openclaw',
                source TEXT DEFAULT 'session',
                input_tokens INTEGER DEFAULT 0,
                output_tokens INTEGER DEFAULT 0,
                cache_read_tokens INTEGER DEFAULT 0,
                cache_creation_tokens INTEGER DEFAULT 0,
                cost REAL DEFAULT 0,
                savings REAL DEFAULT 0,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(date, provider, api_key_hash, model, app, source)
            )
        """)

        # Create index for faster queries
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_usage_date_provider
            ON usage_records(date, provider)
        """)

        conn.commit()
        conn.close()

    def add_usage(
        self,
        date: str,
        provider: str,
        api_key: str,
        model: str,
        app: str = "openclaw",
        source: str = "session",
        input_tokens: int = 0,
        output_tokens: int = 0,
        cache_read_tokens: int = 0,
        cache_creation_tokens: int = 0,
        cost: float = 0.0,
        savings: float = 0.0,
        incremental: bool = True
    ):
        """Add or update usage record"""
        key_hash = self._hash_key(api_key)

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        if incremental:
            # Add to existing (default behavior)
            cursor.execute("""
                INSERT INTO usage_records
                (date, provider, api_key_hash, model, app, source, input_tokens, output_tokens,
                 cache_read_tokens, cache_creation_tokens, cost, savings)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(date, provider, api_key_hash, model, app, source)
                DO UPDATE SET
                    input_tokens = usage_records.input_tokens + excluded.input_tokens,
                    output_tokens = usage_records.output_tokens + excluded.output_tokens,
                    cache_read_tokens = usage_records.cache_read_tokens + excluded.cache_read_tokens,
                    cache_creation_tokens = usage_records.cache_creation_tokens + excluded.cache_creation_tokens,
                    cost = usage_records.cost + excluded.cost,
                    savings = usage_records.savings + excluded.savings
            """, (date, provider, key_hash, model, app, source, input_tokens, output_tokens,
                  cache_read_tokens, cache_creation_tokens, cost, savings))
        else:
            # Overwrite (for full syncs where we aggregate everything first)
            cursor.execute("""
                INSERT INTO usage_records
                (date, provider, api_key_hash, model, app, source, input_tokens, output_tokens,
                 cache_read_tokens, cache_creation_tokens, cost, savings)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(date, provider, api_key_hash, model, app, source)
                DO UPDATE SET
                    input_tokens = excluded.input_tokens,
                    output_tokens = excluded.output_tokens,
                    cache_read_tokens = excluded.cache_read_tokens,
                    cache_creation_tokens = excluded.cache_creation_tokens,
                    cost = excluded.cost,
                    savings = excluded.savings
            """, (date, provider, key_hash, model, app, source, input_tokens, output_tokens,
                  cache_read_tokens, cache_creation_tokens, cost, savings))

        conn.commit()
        conn.close()

    def clear_records(self, date: Optional[str] = None, source: Optional[str] = None):
        """Clear records for a specific date or source"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        if date and source:
            cursor.execute("DELETE FROM usage_records WHERE date = ? AND source = ?", (date, source))
        elif date:
            cursor.execute("DELETE FROM usage_records WHERE date = ?", (date,))
        elif source:
            cursor.execute("DELETE FROM usage_records WHERE source = ?", (source,))
        else:
            cursor.execute("DELETE FROM usage_records")
            
        conn.commit()
        conn.close()

    def get_usage(
        self,
        start_date: str,
        end_date: str,
        provider: Optional[str] = None,
        app: Optional[str] = None,
        source: Optional[str] = None
    ) -> List[Dict]:
        """Get usage records for date range"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        query = """
            SELECT date, provider, model, app, source,
                   SUM(input_tokens) as input_tokens,
                   SUM(output_tokens) as output_tokens,
                   SUM(cache_read_tokens) as cache_read_tokens,
                   SUM(cache_creation_tokens) as cache_creation_tokens,
                   SUM(cost) as cost
            FROM usage_records
            WHERE date >= ? AND date <= ?
        """
        params = [start_date, end_date]

        if provider:
            query += " AND provider = ?"
            params.append(provider)
        if app:
            query += " AND app = ?"
            params.append(app)
        if source:
            query += " AND source = ?"
            params.append(source)

        query += " GROUP BY date, provider, model, app, source ORDER BY date DESC"

        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()

        return [dict(row) for row in rows]

    def get_by_app(
        self,
        start_date: str,
        end_date: str,
        provider: Optional[str] = None
    ) -> Dict[str, float]:
        """Get cost breakdown by app"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        query = """
            SELECT app, SUM(cost) as cost
            FROM usage_records
            WHERE date >= ? AND date <= ?
        """
        params = [start_date, end_date]

        if provider:
            query += " AND provider = ?"
            params.append(provider)

        query += " GROUP BY app ORDER BY cost DESC"

        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()

        return {row[0]: row[1] for row in rows}

    def get_by_source(
        self,
        start_date: str,
        end_date: str,
        provider: Optional[str] = None
    ) -> Dict[str, float]:
        """Get cost breakdown by source"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        query = """
            SELECT source, SUM(cost) as cost
            FROM usage_records
            WHERE date >= ? AND date <= ?
        """
        params = [start_date, end_date]

        if provider:
            query += " AND provider = ?"
            params.append(provider)

        query += " GROUP BY source ORDER BY cost DESC"

        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()

        return {row[0]: row[1] for row in rows}

    def get_total_cost(
        self,
        start_date: str,
        end_date: str,
        provider: Optional[str] = None
    ) -> float:
        """Get total cost for date range"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        query = "SELECT SUM(cost) FROM usage_records WHERE date >= ? AND date <= ?"
        params = [start_date, end_date]

        if provider:
            query += " AND provider = ?"
            params.append(provider)

        cursor.execute(query, params)
        result = cursor.fetchone()[0]
        conn.close()

        return result or 0.0

    def get_cost_by_model(
        self,
        start_date: str,
        end_date: str,
        provider: Optional[str] = None
    ) -> Dict[str, float]:
        """Get cost breakdown by model"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        query = """
            SELECT model, SUM(cost) as cost
            FROM usage_records
            WHERE date >= ? AND date <= ?
        """
        params = [start_date, end_date]

        if provider:
            query += " AND provider = ?"
            params.append(provider)

        query += " GROUP BY model ORDER BY cost DESC"

        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()

        return {row[0]: row[1] for row in rows}

    def get_cost_by_provider(
        self,
        start_date: str,
        end_date: str
    ) -> Dict[str, float]:
        """Get cost breakdown by provider"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        query = """
            SELECT provider, SUM(cost) as cost
            FROM usage_records
            WHERE date >= ? AND date <= ?
            GROUP BY provider
        """

        cursor.execute(query, [start_date, end_date])
        rows = cursor.fetchall()
        conn.close()

        return {row[0]: row[1] for row in rows}

    def get_tokens_summary(
        self,
        start_date: str,
        end_date: str,
        provider: Optional[str] = None
    ) -> Dict:
        """Get detailed token summary including cache tokens"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        query = """
            SELECT 
                SUM(input_tokens) as total_input,
                SUM(output_tokens) as total_output,
                SUM(cache_read_tokens) as total_cache_read,
                SUM(cache_creation_tokens) as total_cache_write,
                SUM(input_tokens + output_tokens) as total_tokens,
                SUM(cost) as total_cost
            FROM usage_records
            WHERE date >= ? AND date <= ?
        """
        params = [start_date, end_date]

        if provider:
            query += " AND provider = ?"
            params.append(provider)

        cursor.execute(query, params)
        row = cursor.fetchone()
        conn.close()

        if row:
            return {
                "input_tokens": row["total_input"] or 0,
                "output_tokens": row["total_output"] or 0,
                "cache_read_tokens": row["total_cache_read"] or 0,
                "cache_creation_tokens": row["total_cache_write"] or 0,
                "total_tokens": row["total_tokens"] or 0,
                "total_cost": row["total_cost"] or 0
            }
        return {
            "input_tokens": 0,
            "output_tokens": 0,
            "cache_read_tokens": 0,
            "cache_creation_tokens": 0,
            "total_tokens": 0,
            "total_cost": 0
        }

    def get_daily_summary(
        self,
        start_date: str,
        end_date: str,
        provider: Optional[str] = None
    ) -> List[Dict]:
        """Get daily summary grouped by date"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        query = """
            SELECT date,
                   SUM(input_tokens) as input_tokens,
                   SUM(output_tokens) as output_tokens,
                   SUM(cache_read_tokens) as cache_read_tokens,
                   SUM(cache_creation_tokens) as cache_creation_tokens,
                   SUM(cost) as cost
            FROM usage_records
            WHERE date >= ? AND date <= ?
        """
        params = [start_date, end_date]

        if provider:
            query += " AND provider = ?"
            params.append(provider)

        query += " GROUP BY date ORDER BY date DESC"

        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()

        return [dict(row) for row in rows]

    @staticmethod
    def _hash_key(api_key: str) -> str:
        """Hash API key for storage"""
        import hashlib
        return hashlib.sha256(api_key.encode()).hexdigest()[:16]


def get_store() -> UsageStore:
    """Get default usage store instance"""
    return UsageStore()


if __name__ == "__main__":
    # Test
    store = UsageStore("~/.llm-cost-monitor-test")
    print(f"Database initialized at: {store.db_path}")
```

### usage-visualizer/scripts/text_summary.py

```python
#!/usr/bin/env python3
"""
Generate raw data/text for LLM cost monitoring
"""
import os
import sys
from datetime import datetime, timedelta

# Find store.py
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from store import UsageStore

def fmt_cost(c):
    return f"${c:.2f}"

def fmt_tokens(t):
    if t >= 1000000:
        return f"{t/1000000:.1f}M"
    elif t >= 1000:
        return f"{t/1000:.1f}K"
    return str(t)

def main():
    store = UsageStore()
    today = datetime.now()
    start_date = today.replace(day=1).strftime("%Y-%m-%d")
    end_date = today.strftime("%Y-%m-%d")
    
    daily_data = store.get_usage(start_date, end_date)
    total_cost = store.get_total_cost(start_date, end_date)
    by_model = store.get_cost_by_model(start_date, end_date)
    
    # Total tokens
    total_tokens = sum(r['input_tokens'] + r['output_tokens'] for r in daily_data)
    
    # By model tokens
    by_model_tokens = {}
    for r in daily_data:
        m = r['model']
        if m not in by_model_tokens: by_model_tokens[m] = 0
        by_model_tokens[m] += r['input_tokens'] + r['output_tokens']

    print(f"📊 本月用量报告 ({start_date} ~ {end_date})")
    print(f"总消耗: {fmt_cost(total_cost)} (约 {fmt_tokens(total_tokens)} tokens)")
    print("-" * 20)
    print("模型分布 (Top 5):")
    
    sorted_models = sorted(by_model.keys(), key=lambda x: -by_model[x])[:5]
    for model in sorted_models:
        cost = by_model[model]
        tokens = by_model_tokens.get(model, 0)
        print(f"- {model[:15]}: {fmt_cost(cost)} ({fmt_tokens(tokens)})")
        
if __name__ == "__main__":
    main()
```

