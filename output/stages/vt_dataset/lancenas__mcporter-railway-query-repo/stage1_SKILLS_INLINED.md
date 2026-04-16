---
name: mcporter-railway-query
description: Query and book Chinese railway tickets via 12306 using mcporter CLI. Use when user wants to search for G/D/C train tickets, check train schedules, query seat availability, or plan rail travel between Chinese cities. Supports filtering by date, time range, train type, and sorting results.
---

# mcporter Railway Ticket Query

使用 mcporter 命令行工具查询 12306 中国铁路车票信息。

## Prerequisites

1. 安装 mcporter CLI
2. 配置 12306 MCP 服务器
3. 确认 mcporter.json 配置路径（默认 ~/.mcporter/mcporter.json）

## Quick Start

### 1. 使用快捷脚本查询

```bash
# 查询下午班次 (12:00-18:00)
./scripts/query-afternoon.sh 2026-02-18 SHH KYH

# 查询全天班次
./scripts/query-tickets.sh 2026-02-18 AOH HZH

# 查询车站代码
./scripts/get-station-code.sh "上海虹桥"
```

### 2. 直接 mcporter 命令

```bash
# 基础查询
mcporter call 12306.get-tickets \
  date="2026-02-18" \
  fromStation="AOH" \
  toStation="HZH" \
  trainFilterFlags="GD" \
  --config ~/.mcporter/mcporter.json

# 下午班次
mcporter call 12306.get-tickets \
  date="2026-02-18" \
  fromStation="AOH" \
  toStation="HZH" \
  trainFilterFlags="GD" \
  earliestStartTime=12 \
  latestStartTime=18 \
  sortFlag="startTime" \
  --config ~/.mcporter/mcporter.json
```

## Workflow

### Step 1: 获取车站代码

不知道车站代码时：

```bash
mcporter call 12306.get-station-code-of-citys \
  citys="上海|杭州" \
  --config ~/.mcporter/mcporter.json
```

或查看参考表 [station-codes.md](references/station-codes.md)

### Step 2: 查询车票

```bash
mcporter call 12306.get-tickets \
  date="YYYY-MM-DD" \
  fromStation="出发站代码" \
  toStation="到达站代码" \
  [可选过滤参数] \
  --config ~/.mcporter/mcporter.json
```

### Step 3: 解析结果

- 有票: "**有票**" 或显示剩余票数 "剩余X张票"
- 无票: "无票"
- *票: 特殊标记票

## Parameters Reference

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| date | string | 必填 | 日期格式 YYYY-MM-DD |
| fromStation | string | 必填 | 出发站代码 (如 SHH) |
| toStation | string | 必填 | 到达站代码 (如 KYH) |
| trainFilterFlags | string | "" | G=高铁, D=动车, GD=高铁+动车 |
| earliestStartTime | number | 0 | 最早出发时间 (0-24) |
| latestStartTime | number | 24 | 最晚出发时间 (0-24) |
| sortFlag | string | "" | startTime/arriveTime/duration |
| sortReverse | boolean | false | 是否倒序 |
| limitedNum | number | 0 | 限制结果数量 |
| format | string | text | text/json/csv |

## Common Station Codes

| 城市 | 代码 | 城市 | 代码 |
|------|------|------|------|
| 上海 | SHH | 上海虹桥 | AOH |
| 杭州东 | HZH | 无锡 | WXH |
| 江阴 | KYH | 南京南 | NKH |

完整列表见 [station-codes.md](references/station-codes.md)

## Troubleshooting

### mcporter not found
```bash
npm install -g mcporter
```

### 12306 MCP 未配置
创建 ~/.mcporter/mcporter.json 配置文件。

### 查询无结果
- 确认车站代码正确
- 确认日期格式为 YYYY-MM-DD
- 检查 mcporter.json 路径

## Examples

更多查询示例见 [query-examples.md](references/query-examples.md)

## [Additional Markdown]

### README.md

# mcporter-railway-query

An OpenClaw skill for querying Chinese railway tickets via 12306 using mcporter CLI.

## Overview

This skill provides tools to search for G/D/C train tickets, check train schedules, query seat availability, and plan rail travel between Chinese cities. It supports filtering by date, time range, train type, and sorting results.

## Project Structure

mcporter-railway-query/
├── scripts/              # Shell helper scripts
├── references/           # Station code reference
├── README.md
├── README_zh.md
└── LICENSE

## Prerequisites

1. Install mcporter CLI: `npm install -g mcporter`
2. Configure 12306 MCP server in `~/.mcporter/mcporter.json`
    ```
      {
        "mcpServers": {
           "12306": {
              "type": "sse",
               "url": "http://127.0.0.1:8080/sse",
              "name": "12306 高铁动车查询",
              "description": "查询高铁（G开头）和动车（D开头）余票，支持出发站、到达站、日期、时间段过滤。只返回G/D车次。",
              "enabled": true
            }
        }
     }
    ```
3. Ensure MCP server is running

## Installation

This is an OpenClaw skill. Install using:

```bash
openclaw skills install mcporter-railway-query.skill
```

## Usage

The skill provides several helper scripts:

### Query afternoon trains (12:00-18:00)
```bash
./scripts/query-afternoon.sh 2026-02-18 SHH KYH
```

### Query all-day trains
```bash
./scripts/query-tickets.sh 2026-02-18 AOH HZH
```

### Get station codes
```bash
./scripts/get-station-code.sh "上海虹桥"
```

### Direct mcporter commands
```bash
mcporter call 12306.get-tickets \
  date="2026-02-18" \
  fromStation="AOH" \
  toStation="HZH" \
  trainFilterFlags="GD" \
  earliestStartTime=12 \
  latestStartTime=18 \
  sortFlag="startTime" \
  --config ~/.mcporter/mcporter.json
```

## Features

- Query train tickets with departure time filtering
- Support for G (high-speed), D (bullet train), and C (city train) trains
- Seat availability checking (商务座, 一等座, 二等座, etc.)
- Station code lookup
- Comprehensive station code reference table

## Common Station Codes

| Station | Code | Notes |
|---------|------|-------|
| 上海 | SHH | Shanghai Station |
| 上海虹桥 | AOH | Shanghai Hongqiao Station |
| 杭州东 | HZH | Hangzhou East Station |
| 江阴 | KYH | Jiangyin Station |

See `references/station-codes.md` for the complete list.

## License

MIT

## Security & Compliance

This project is a read-only OpenClaw skill that:

- Does NOT collect user data
- Does NOT store credentials
- Does NOT perform ticket booking
- Does NOT bypass 12306 authentication
- Does NOT execute arbitrary system commands
- Does NOT write to local file system
- Does NOT open network listeners
- Does NOT include obfuscated or encrypted code

All queries are executed through official 12306 MCP interfaces configured by the user.

This repository contains only helper scripts and configuration examples.

### README_zh.md

# mcporter-railway-query

一个用于通过 12306 查询中国铁路车票的 OpenClaw 技能。

## 概述

此技能提供了查询 G/D/C 字头列车车票、查看列车时刻表、查询座位可用性以及规划城市间铁路旅行的工具。支持按日期、时间段、列车类型过滤以及结果排序。

## 项目结构

mcporter-railway-query/
├── scripts/              # Shell helper scripts
├── references/           # Station code reference
├── README.md
├── README_zh.md
└── LICENSE

## 先决条件

1. 安装 mcporter CLI: `npm install -g mcporter`
2. 在 `~/.mcporter/mcporter.json` 中配置 12306 MCP 服务器
    ```
      {
        "mcpServers": {
           "12306": {
              "type": "sse",
               "url": "http://127.0.0.1:8080/sse",
              "name": "12306 高铁动车查询",
              "description": "查询高铁（G开头）和动车（D开头）余票，支持出发站、到达站、日期、时间段过滤。只返回G/D车次。",
              "enabled": true
            }
        }
     }
    ```
3. 确保 MCP 服务器正在运行

## 安装

这是一个 OpenClaw 技能，使用以下命令安装：

```bash
openclaw skills install mcporter-railway-query.skill
```

## 使用方法

技能提供了几个辅助脚本：

### 查询下午班次 (12:00-18:00)
```bash
./scripts/query-afternoon.sh 2026-02-18 SHH KYH
```

### 查询全天班次
```bash
./scripts/query-tickets.sh 2026-02-18 AOH HZH
```

### 获取车站代码
```bash
./scripts/get-station-code.sh "上海虹桥"
```

### 直接使用 mcporter 命令
```bash
mcporter call 12306.get-tickets \
  date="2026-02-18" \
  fromStation="AOH" \
  toStation="HZH" \
  trainFilterFlags="GD" \
  earliestStartTime=12 \
  latestStartTime=18 \
  sortFlag="startTime" \
  --config ~/.mcporter/mcporter.json
```

## 功能

- 按出发时间过滤查询列车
- 支持 G (高铁), D (动车), 和 C (城际) 列车
- 座位可用性检查 (商务座, 一等座, 二等座, 等)
- 车站代码查询
- 全面的车站代码参考表

## 常用车站代码

| 车站 | 代码 | 备注 |
|------|------|------|
| 上海 | SHH | 上海站 |
| 上海虹桥 | AOH | 上海虹桥站 |
| 杭州东 | HZH | 杭州东站 |
| 江阴 | KYH | 江阴站 |

完整列表请参见 `references/station-codes.md`。

## 许可证

MIT

## 安全声明

本项目仅为只读查询工具：

- 不收集用户数据
- 不存储账号信息
- 不进行抢票或自动购票
- 不绕过 12306 身份验证
- 不执行系统命令
- 不写入本地文件
- 不包含混淆或加密代码

所有查询均通过用户自行配置的 12306 MCP 服务完成。

### SECURITY.md

# Security Policy

## Supported Versions

This project contains no background services or runtime daemons.
It only provides OpenClaw skill scripts.

## Reporting a Vulnerability

If you discover a security issue, please open an issue.

## Security Design

- No dynamic code execution
- No subprocess spawning
- No shell injection
- No remote code download
- No hidden processes
- No data persistence

This project acts as a thin wrapper around 12306 MCP interface.

### references/query-examples.md

# mcporter 火车票查询示例

## 基础查询命令

### 1. 查询车票
```bash
mcporter call 12306.get-tickets \
  date="2026-02-14" \
  fromStation="SHH" \
  toStation="KYH" \
  trainFilterFlags="GD" \
  sortFlag="startTime" \
  format="text" \
  --config ~/.mcporter/mcporter.json
```

### 2. 查询下午班次（12:00-18:00）
```bash
mcporter call 12306.get-tickets \
  date="2026-02-14" \
  fromStation="SHH" \
  toStation="KYH" \
  trainFilterFlags="GD" \
  earliestStartTime=12 \
  latestStartTime=18 \
  sortFlag="startTime" \
  --config ~/.mcporter/mcporter.json
```

### 3. 查询指定车次详情
```bash
mcporter call 12306.get-train-route-stations \
  trainCode="G7134" \
  departDate="2026-02-14" \
  format="text" \
  --config ~/.mcporter/mcporter.json
```

## 查询参数说明

| 参数 | 说明 | 示例 |
|------|------|------|
| date | 日期 (YYYY-MM-DD) | "2026-02-14" |
| fromStation | 出发站代码 | "SHH" |
| toStation | 到达站代码 | "KYH" |
| trainFilterFlags | 车次类型过滤 | "G"=高铁, "D"=动车, "GD"=高铁+动车 |
| earliestStartTime | 最早出发时间 (0-24) | 12 |
| latestStartTime | 最晚出发时间 (0-24) | 18 |
| sortFlag | 排序方式 | "startTime" / "arriveTime" / "duration" |
| sortReverse | 是否倒序 | true / false |
| limitedNum | 限制返回数量 | 10 |
| format | 输出格式 | "text" / "json" / "csv" |

## 常用查询场景

### 场景1: 上海虹桥到杭州东 下午高铁
```bash
./scripts/query-afternoon.sh 2026-02-18 AOH HZH
```

### 场景2: 上海到江阴 全天班次
```bash
./scripts/query-tickets.sh 2026-02-14 SHH KYH
```

### 场景3: 获取车站代码
```bash
./scripts/get-station-code.sh "上海虹桥"
```

## 配置说明

mcporter 配置文件 `~/.mcporter/mcporter.json`：

```json
{
  "mcpServers": {
    "12306": {
      "type": "sse",
      "url": "http://127.0.0.1:8080/sse",
      "name": "12306 高铁动车查询",
      "description": "查询高铁（G开头）和动车（D开头）余票",
      "enabled": true
    }
  }
}
```

### references/station-codes.md

# 12306 常用车站代码表

## 上海地区
| 车站 | 代码 | 备注 |
|------|------|------|
| 上海 | SHH | 上海站 |
| 上海虹桥 | AOH | 虹桥火车站 |
| 上海南 | SNH | 南站 |
| 上海西 | SXH | 西站 |
| 上海松江 | IMH | 松江南站/松江站 |
| 金山北 | EGH | 金山北站 |

## 江苏地区
| 车站 | 代码 | 备注 |
|------|------|------|
| 江阴 | KYH | 江阴站 |
| 无锡 | WXH | 无锡站 |
| 无锡东 | WGH | 无锡东站 |
| 无锡新区 | IFH | 无锡新区站 |
| 惠山 | VCH | 惠山站 |
| 常州 | CZH | 常州站 |
| 南京 | NJH | 南京站 |
| 南京南 | NKH | 南京南站 |
| 苏州 | SZH | 苏州站 |
| 苏州北 | OHH | 苏州北站 |
| 昆山 | KSH | 昆山站 |
| 昆山南 | KNH | 昆山南站 |
| 徐州 | XCH | 徐州站 |

## 浙江地区
| 车站 | 代码 | 备注 |
|------|------|------|
| 杭州 | HZH | 杭州站 |
| 杭州东 | HZH | 杭州东站 |
| 杭州西 | IAH | 杭州西站 |
| 杭州南 | XHH | 杭州南站/萧山站 |
| 宁波 | NGH | 宁波站 |
| 温州 | RZH | 温州站 |

## 安徽地区
| 车站 | 代码 | 备注 |
|------|------|------|
| 合肥 | HFH | 合肥站 |
| 合肥南 | ENH | 合肥南站 |
| 黄山 | HSH | 黄山站 |

## 其他地区
| 车站 | 代码 | 备注 |
|------|------|------|
| 北京 | BJP | 北京站 |
| 北京南 | VNP | 北京南站 |
| 北京西 | BXP | 北京西站 |
| 北京朝阳 | IFP | 朝阳站 |
| 广州 | GZQ | 广州站 |
| 广州南 | IZQ | 广州南站 |
| 深圳 | SZQ | 深圳站 |
| 深圳北 | IOQ | 深圳北站 |
| 成都 | CDW | 成都站 |
| 成都东 | ICW | 成都东站 |
| 重庆 | CQW | 重庆站 |
| 重庆北 | CUW | 重庆北站 |
| 武汉 | WHN | 武汉站 |
| 长沙 | CSQ | 长沙站 |
| 长沙南 | CWQ | 长沙南站 |
| 西安 | XAY | 西安站 |
| 西安北 | EAY | 西安北站 |

## 查询方法

未知车站代码时，使用 mcporter 查询：

```bash
# 按城市查询
mcporter call 12306.get-station-code-of-citys citys="城市名"

# 按车站名查询
mcporter call 12306.get-station-code-by-names stationNames="车站名1|车站名2"
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lancenas",
  "slug": "mcporter-railway-query-repo",
  "displayName": "Mcporter Railway Query Repo",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770875293188,
    "commit": "https://github.com/openclaw/skills/commit/8c35be87e921f938084b1b8e9f0918c9508c4d49"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770788354738,
      "commit": "https://github.com/openclaw/skills/commit/cf10dcb7ba79949f511e6f16ea32bd799430eba9"
    }
  ]
}
```

### scripts/get-station-code.sh

```shell
#!/bin/bash
# 使用 mcporter 查询车站代码
# 用法: get-station-code.sh <城市名或车站名>

set -e

NAME="$1"
CONFIG_FILE="${2:-$HOME/.mcporter/mcporter.json}"

if [ -z "$NAME" ]; then
    echo "用法: get-station-code.sh <城市名或车站名>"
    echo "示例: get-station-code.sh 上海"
    echo "示例: get-station-code.sh 上海虹桥"
    exit 1
fi

echo "查询: $NAME 的车站代码"
echo ""

# 尝试先按车站名查询
mcporter call 12306.get-station-code-by-names \
  stationNames="$NAME" \
  --config "$CONFIG_FILE" 2>/dev/null || {
    # 失败则按城市查询
    mcporter call 12306.get-station-code-of-citys \
      citys="$NAME" \
      --config "$CONFIG_FILE"
  }
```

### scripts/query-afternoon.sh

```shell
#!/bin/bash
# 使用 mcporter 查询下午火车票（12:00-18:00）
# 用法: query-afternoon.sh <日期> <出发站代码> <到达站代码>

set -e

DATE="$1"
FROM_STATION="$2"
TO_STATION="$3"
CONFIG_FILE="${4:-$HOME/.mcporter/mcporter.json}"

if [ -z "$DATE" ] || [ -z "$FROM_STATION" ] || [ -z "$TO_STATION" ]; then
    echo "用法: query-afternoon.sh <日期(YYYY-MM-DD)> <出发站代码> <到达站代码> [配置文件路径]"
    echo "示例: query-afternoon.sh 2026-02-18 SHH KYH"
    exit 1
fi

echo "查询: $DATE 下午班次 (12:00-18:00) 从 $FROM_STATION 到 $TO_STATION"
echo ""

mcporter call 12306.get-tickets \
  date="$DATE" \
  fromStation="$FROM_STATION" \
  toStation="$TO_STATION" \
  trainFilterFlags="GD" \
  earliestStartTime=12 \
  latestStartTime=18 \
  sortFlag="startTime" \
  format="text" \
  --config "$CONFIG_FILE"
```

### scripts/query-tickets.sh

```shell
#!/bin/bash
# 使用 mcporter 查询火车票
# 用法: query-tickets.sh <日期> <出发站代码> <到达站代码> [可选参数]

set -e

DATE="$1"
FROM_STATION="$2"
TO_STATION="$3"
CONFIG_FILE="${4:-$HOME/.mcporter/mcporter.json}"

# 检查参数
if [ -z "$DATE" ] || [ -z "$FROM_STATION" ] || [ -z "$TO_STATION" ]; then
    echo "用法: query-tickets.sh <日期(YYYY-MM-DD)> <出发站代码> <到达站代码> [配置文件路径]"
    echo "示例: query-tickets.sh 2026-02-18 SHH KYH"
    exit 1
fi

echo "查询: $DATE 从 $FROM_STATION 到 $TO_STATION 的列车"
echo ""

mcporter call 12306.get-tickets \
  date="$DATE" \
  fromStation="$FROM_STATION" \
  toStation="$TO_STATION" \
  trainFilterFlags="GD" \
  sortFlag="startTime" \
  format="text" \
  --config "$CONFIG_FILE"
```

