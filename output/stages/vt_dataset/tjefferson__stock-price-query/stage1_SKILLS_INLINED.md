---
name: stock-price-query
description: Query real-time stock prices for A-shares (Shanghai/Shenzhen), Hong Kong stocks, and US stocks. Use when the user asks about stock prices, market quotes, price changes, or mentions stock codes/names like 600519, AAPL, 00700, 贵州茅台, 腾讯, etc.
metadata:
  {
    "openclaw":
      {
        "emoji": "📈",
        "requires": { "bins": ["python3"] },
      },
  }
---

# Stock Price Query Skill

## Overview

实时股票价格查询技能，支持查询 A 股（沪深两市）、港股和美股的实时行情数据。通过调用免费公开的行情 API 获取数据，返回结构化的股票信息。

## When to Use

当用户的请求涉及以下场景时触发此技能：

- 用户询问某只股票的当前价格，例如："贵州茅台现在多少钱？"、"查一下苹果的股价"
- 用户想了解股票涨跌情况，例如："腾讯今天涨了还是跌了？"
- 用户提供股票代码查询，例如："600519 现在什么价？"、"AAPL price"
- 用户询问多只股票的价格对比，例如："帮我看看比亚迪和宁德时代的股价"
- 用户说 "查股票"、"股票行情"、"stock price" 等关键词

## How to Use

### 查询流程

1. **解析用户输入**：从用户消息中提取股票代码或股票名称。
2. **识别市场**：根据股票代码格式自动识别所属市场：
   - A 股沪市：以 `sh` 开头或 6 位数字以 6 开头（如 `sh600519`、`600519`）
   - A 股深市：以 `sz` 开头或 6 位数字以 0/3 开头（如 `sz000001`、`300750`）
   - 港股：以 `hk` 开头或纯数字 5 位及以下（如 `hk00700`、`00700`）
   - 美股：纯英文字母代码（如 `AAPL`、`TSLA`、`GOOGL`）
3. **执行查询脚本**：运行 `scripts/stock_query.py` 获取实时数据。
4. **格式化输出**：将结果以清晰友好的格式展示给用户。

### 脚本调用方式

```bash
python3 {{SKILL_DIR}}/scripts/stock_query.py <stock_code> [market]
```

**参数说明：**
- `stock_code`（必需）：股票代码，如 `600519`、`AAPL`、`00700`
- `market`（可选）：市场标识，可选值为 `sh`（沪市）、`sz`（深市）、`hk`（港股）、`us`（美股）。不提供时脚本会自动识别。

**输出格式**：JSON，包含以下字段：
```json
{
  "code": "600519",
  "name": "贵州茅台",
  "market": "sh",
  "current_price": 1688.00,
  "change": 12.50,
  "change_percent": 0.75,
  "open": 1680.00,
  "high": 1695.00,
  "low": 1675.00,
  "prev_close": 1675.50,
  "volume": 2345678,
  "amount": 3956789012.50,
  "time": "2026-02-24 15:00:00",
  "status": "success"
}
```

### 常见股票名称与代码映射

如果用户提供的是股票名称而非代码，先尝试匹配常见股票：

| 名称 | 代码 | 市场 |
|------|------|------|
| 贵州茅台 | 600519 | sh |
| 中国平安 | 601318 | sh |
| 比亚迪 | 002594 | sz |
| 宁德时代 | 300750 | sz |
| 腾讯控股 | 00700 | hk |
| 阿里巴巴 | 09988 | hk |
| 苹果/Apple | AAPL | us |
| 特斯拉/Tesla | TSLA | us |
| 英伟达/NVIDIA | NVDA | us |
| 微软/Microsoft | MSFT | us |

对于不在映射表中的股票名称，提示用户提供准确的股票代码。

### 输出格式要求

查询成功后，以如下格式展示结果：

```
📈 **{股票名称}**（{股票代码}.{市场}）

💰 当前价格：{current_price} 元/港元/美元
📊 涨跌幅：{change} ({change_percent}%) ↑/↓
📅 行情时间：{time}

| 指标 | 数值 |
|------|------|
| 今开 | {open} |
| 最高 | {high} |
| 最低 | {low} |
| 昨收 | {prev_close} |
| 成交量 | {volume} |
| 成交额 | {amount} |
```

涨跌幅为正时使用 ↑，为负时使用 ↓。

## Edge Cases

- **输入安全校验**：脚本在执行前会严格校验所有输入参数。`stock_code` 仅允许字母和数字（正则 `^[A-Za-z0-9]{1,10}$`），`market` 仅允许白名单值（`sh`/`sz`/`hk`/`us`）。任何包含特殊字符、shell 元字符或超长输入都会被拒绝，防止命令注入。
- **股票代码无效**：返回 "无法识别该股票代码，请确认后重试。支持 A 股（6 位数字）、港股（5 位数字）、美股（英文字母）。"
- **网络请求失败**：返回 "网络请求失败，请稍后重试。"
- **非交易时段**：正常返回最近的收盘数据，并提示 "当前为非交易时段，显示的是最近一次的收盘数据。"
- **股票名称模糊**：提示用户提供准确的股票代码以确保查询准确性。
- **API 限流**：如遇到限流，等待 1 秒后重试一次，仍失败则提示用户稍后再试。

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## v1.0.3 (2026-02-25)

### Security
- 新增输入安全校验，stock_code 仅允许字母和数字（`^[A-Za-z0-9]{1,10}$`），market 使用白名单（sh/sz/hk/us），防止 shell 命令注入
- SKILL.md 增加输入安全校验说明
- 解决 ClawHub VirusTotal 扫描报告中的 Suspicious 标记

## v1.0.2 (2026-02-24)

### Reverted
- 移除 stock_query.sh wrapper 脚本，保持纯 .py 脚本方案
- SKILL.md 调用方式还原为直接 python3 调用

## v1.0.1 (2026-02-24)

### Changed
- 数据源从新浪财经 API (hq.sinajs.cn) 切换为腾讯财经 API (qt.gtimg.cn)，解决 403 Forbidden 问题
- 腾讯 API 无需 Referer Header，稳定性更好
- 统一了各市场（A 股/港股/美股）的数据解析逻辑，代码更简洁
- 更新 references/api-docs.md 为腾讯 API 文档

## v1.0.0 (2026-02-24)

### Added
- 初版发布，支持查询股票实时价格
- 支持 A 股沪市（sh）、A 股深市（sz）、港股（hk）、美股（us）四个市场
- 自动识别股票代码所属市场
- 零外部依赖，纯 Python 标准库实现
- 返回结构化 JSON 数据（当前价、涨跌幅、开高低收、成交量等）
- API 限流自动重试机制
- 提供 API 参考文档（references/api-docs.md）
- SKILL.md 元数据格式对齐 OpenClaw 官方示例规范

### README.md

# 📈 stock-price-query

An [OpenClaw](https://github.com/openclaw/openclaw) skill for querying real-time stock prices across multiple markets.

## Features

- **Multi-market support**: A-shares (Shanghai & Shenzhen), Hong Kong stocks, and US stocks
- **Auto market detection**: Automatically identifies the market based on stock code format
- **Zero dependencies**: Pure Python 3 standard library, no external packages required
- **Structured output**: Returns JSON with price, change, volume, and more

## Supported Markets

| Market | Code Format | Example |
|--------|------------|---------|
| Shanghai (SH) | 6-digit starting with 6 | `600519` (Kweichow Moutai) |
| Shenzhen (SZ) | 6-digit starting with 0/3 | `300750` (CATL) |
| Hong Kong (HK) | Up to 5 digits | `00700` (Tencent) |
| US | Alphabetic ticker | `AAPL` (Apple) |

## Usage

### As an OpenClaw Skill

Copy this repository to your OpenClaw skills directory:

```bash
# User-level
cp -r stock-price-query ~/.openclaw/skills/

# Or project-level
cp -r stock-price-query /path/to/project/skills/
```

Then ask naturally in OpenClaw:

- "What's the current price of AAPL?"
- "查一下贵州茅台的股价"
- "How is Tencent doing today?"

### Standalone

```bash
python3 scripts/stock_query.py <stock_code> [market]

# Examples
python3 scripts/stock_query.py 600519        # A-share (auto-detect)
python3 scripts/stock_query.py AAPL          # US stock
python3 scripts/stock_query.py 00700 hk      # Hong Kong stock
```

### Output Example

```json
{
  "code": "600519",
  "name": "贵州茅台",
  "market": "sh",
  "current_price": 1466.80,
  "change": -18.50,
  "change_percent": -1.25,
  "open": 1521.00,
  "high": 1524.40,
  "low": 1463.60,
  "prev_close": 1485.30,
  "volume": 4191300,
  "amount": 6198840000.00,
  "time": "20260224161416",
  "status": "success"
}
```

## Project Structure

```
stock-price-query/
├── SKILL.md              # OpenClaw skill definition
├── CHANGELOG.md          # Version history
├── README.md             # This file
├── scripts/
│   └── stock_query.py    # Query script (Python 3)
└── references/
    └── api-docs.md       # API documentation
```

## Data Source

Uses Tencent Finance API (`qt.gtimg.cn`) — free, no API key required, no special headers needed.

## License

MIT

### references/api-docs.md

# 股票查询 API 参考文档

## 数据源：腾讯财经实时行情 API

本技能使用腾讯财经免费公开的 HTTP 接口获取实时股票行情数据，无需 API Key，无需特殊 Header。

### 接口地址

```
https://qt.gtimg.cn/q={symbol}
```

### 请求要求

- **Method**: GET
- **编码**: GBK（响应需用 GBK 解码）
- **无需特殊 Header**，直接请求即可

### 股票代码格式

| 市场 | 前缀 | 示例 | 说明 |
|------|------|------|------|
| 沪市 A 股 | `sh` | `sh600519` | 上海证券交易所 |
| 深市 A 股 | `sz` | `sz300750` | 深圳证券交易所 |
| 港股 | `hk` | `hk00700` | 香港联交所 |
| 美股 | `us` | `usAAPL` | 纽约/纳斯达克 |

### 批量查询

支持一次查询多只股票，用逗号分隔：
```
https://qt.gtimg.cn/q=sh600519,sz300750,hk00700
```

### 返回数据格式

返回一行文本，字段以 `~` 分隔（各市场格式统一）。

#### 通用字段索引

| 索引 | 含义 | 说明 |
|------|------|------|
| [1]  | 股票名称 | 中文名称 |
| [2]  | 股票代码 | |
| [3]  | 当前价格 | |
| [4]  | 昨收盘价 | |
| [5]  | 今日开盘价 | |
| [6]  | 成交量 | A 股单位为手（1手=100股），港股/美股为股 |
| [30] | 行情时间 | 格式因市场而异 |
| [31] | 涨跌额 | |
| [32] | 涨跌幅(%) | |
| [33] | 最高价 | |
| [34] | 最低价 | |
| [37] | 成交额 | A 股单位为万元，港股/美股为当地货币 |

### 注意事项

1. **频率限制**：接口免费，但高频访问可能触发限流（HTTP 429），建议间隔 1 秒以上。
2. **交易时段**：
   - A 股：工作日 9:30-11:30, 13:00-15:00（北京时间）
   - 港股：工作日 9:30-12:00, 13:00-16:00（香港时间）
   - 美股：工作日 9:30-16:00（美东时间），即北京时间 22:30-5:00（夏令时 21:30-4:00）
3. **非交易时段**：返回最近一次交易的收盘数据。
4. **编码**：响应为 GBK 编码，解析时需用 `gbk` 解码。
5. **与新浪 API 的区别**：腾讯 API 无需设置 Referer Header，不会出现 403 问题，稳定性更好。


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tjefferson",
  "slug": "stock-price-query",
  "displayName": "Stock Price Query",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1772008624465,
    "commit": "https://github.com/openclaw/skills/commit/5cbd15adb400f537a1471dbeba256ceb955cf2b8"
  },
  "history": []
}
```

### scripts/stock_query.py

```python
#!/usr/bin/env python3
"""
Stock Price Query Script
查询 A 股（沪深）、港股、美股的实时行情数据。
使用腾讯财经 API (qt.gtimg.cn) 获取数据，无需 API Key，无需特殊 Header。

用法:
    python3 stock_query.py <stock_code> [market]

参数:
    stock_code: 股票代码，如 600519, AAPL, 00700
    market:     可选，市场标识 (sh/sz/hk/us)，不提供则自动识别

示例:
    python3 stock_query.py 600519
    python3 stock_query.py 600519 sh
    python3 stock_query.py AAPL us
    python3 stock_query.py 00700 hk
"""

import sys
import json
import re
import time
import urllib.request
import urllib.error

# 输入校验正则：股票代码只允许字母和数字，最长 10 字符
VALID_CODE_PATTERN = re.compile(r'^[A-Za-z0-9]{1,10}$')
# 市场标识白名单
VALID_MARKETS = {"sh", "sz", "hk", "us"}


def validate_input(code: str, market: str | None) -> str | None:
    """校验输入参数，防止注入攻击。返回 None 表示合法，否则返回错误信息。"""
    if not VALID_CODE_PATTERN.match(code):
        return (
            f"非法的股票代码 '{code}'。"
            "股票代码仅允许字母和数字，长度 1-10 位。"
        )
    if market is not None and market not in VALID_MARKETS:
        return (
            f"非法的市场标识 '{market}'。"
            f"仅支持: {', '.join(sorted(VALID_MARKETS))}。"
        )
    return None


def detect_market(code: str) -> str:
    """根据股票代码自动识别市场"""
    code = code.strip().upper()

    # 已带市场前缀
    if code.startswith("SH"):
        return "sh"
    if code.startswith("SZ"):
        return "sz"
    if code.startswith("HK"):
        return "hk"

    # 纯英文字母 -> 美股
    if re.match(r'^[A-Z]{1,5}$', code):
        return "us"

    # 纯数字判断
    digits = re.sub(r'[^0-9]', '', code)
    if len(digits) == 6:
        if digits.startswith('6'):
            return "sh"
        elif digits.startswith(('0', '3')):
            return "sz"
        else:
            return "sh"
    elif 1 <= len(digits) <= 5:
        return "hk"

    return "unknown"


def clean_code(code: str) -> str:
    """清理股票代码，去除市场前缀"""
    code = code.strip().upper()
    for prefix in ["SH", "SZ", "HK"]:
        if code.startswith(prefix):
            return code[len(prefix):]
    return code


def build_tencent_symbol(code: str, market: str) -> str:
    """构建腾讯财经 API 的股票符号"""
    code = clean_code(code)
    if market == "sh":
        return f"sh{code}"
    elif market == "sz":
        return f"sz{code}"
    elif market == "hk":
        return f"hk{code.zfill(5)}"
    elif market == "us":
        return f"us{code.upper()}"
    return code


def parse_stock(raw: str, code: str, market: str) -> dict:
    """解析腾讯财经 API 返回的行情数据（各市场格式统一）

    通用字段索引:
    [1]:  名称
    [2]:  代码
    [3]:  当前价格
    [4]:  昨收
    [5]:  今开
    [6]:  成交量（手/股）
    [30]: 时间
    [31]: 涨跌额
    [32]: 涨跌幅(%)
    [33]: 最高
    [34]: 最低
    [37]: 成交额
    """
    parts = raw.split("~")
    if len(parts) < 35:
        return {"status": "error", "message": "数据解析失败，返回数据不完整"}

    name = parts[1].strip()
    if not name:
        return {
            "status": "error",
            "message": f"未找到股票 {clean_code(code)}，请检查代码是否正确",
        }

    current_price = float(parts[3]) if parts[3] else 0
    prev_close = float(parts[4]) if parts[4] else 0
    open_price = float(parts[5]) if parts[5] else 0
    volume_raw = parts[6].strip() if parts[6] else "0"
    volume = int(float(volume_raw))

    time_str = parts[30].strip() if len(parts) > 30 and parts[30] else ""
    change = float(parts[31]) if len(parts) > 31 and parts[31] else 0
    change_pct = float(parts[32]) if len(parts) > 32 and parts[32] else 0
    high = float(parts[33]) if len(parts) > 33 and parts[33] else 0
    low = float(parts[34]) if len(parts) > 34 and parts[34] else 0
    amount_raw = parts[37].strip() if len(parts) > 37 and parts[37] else "0"
    amount = float(amount_raw) if amount_raw else 0

    # A 股成交量单位为手（1 手 = 100 股），成交额单位为万元
    if market in ("sh", "sz"):
        volume = volume * 100
        amount = amount * 10000

    display_code = clean_code(code)
    if market == "hk":
        display_code = display_code.zfill(5)
    elif market == "us":
        display_code = display_code.upper()

    return {
        "code": display_code,
        "name": name,
        "market": market,
        "current_price": current_price,
        "change": change,
        "change_percent": change_pct,
        "open": open_price,
        "high": high,
        "low": low,
        "prev_close": prev_close,
        "volume": volume,
        "amount": amount,
        "time": time_str,
        "status": "success",
    }


def fetch_stock(code: str, market: str, retry: bool = True) -> dict:
    """获取股票实时行情"""
    symbol = build_tencent_symbol(code, market)
    url = f"https://qt.gtimg.cn/q={symbol}"

    try:
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req, timeout=10) as resp:
            raw = resp.read().decode("gbk", errors="ignore")

        # 检查返回数据是否为空
        if '=""' in raw or not raw.strip():
            return {
                "status": "error",
                "message": f"未找到股票 {clean_code(code)}，请检查代码是否正确",
            }

        return parse_stock(raw, code, market)

    except urllib.error.HTTPError as e:
        if e.code == 429 and retry:
            time.sleep(1)
            return fetch_stock(code, market, retry=False)
        return {"status": "error", "message": f"HTTP 请求失败: {e.code} {e.reason}"}
    except urllib.error.URLError as e:
        return {"status": "error", "message": f"网络请求失败: {str(e.reason)}"}
    except Exception as e:
        return {"status": "error", "message": f"查询异常: {str(e)}"}


def main():
    if len(sys.argv) < 2:
        print(json.dumps(
            {"status": "error", "message": "用法: python3 stock_query.py <stock_code> [market]"},
            ensure_ascii=False,
        ))
        sys.exit(1)

    code = sys.argv[1].strip()
    market = sys.argv[2].strip().lower() if len(sys.argv) > 2 else None

    # 输入安全校验：仅允许字母、数字和白名单市场标识
    validation_error = validate_input(code, market)
    if validation_error:
        print(json.dumps(
            {"status": "error", "message": validation_error},
            ensure_ascii=False,
        ))
        sys.exit(1)

    if not market:
        market = detect_market(code)

    if market == "unknown":
        print(json.dumps(
            {
                "status": "error",
                "message": "无法识别该股票代码，请确认后重试。"
                           "支持 A 股（6 位数字）、港股（5 位数字）、美股（英文字母）。",
            },
            ensure_ascii=False,
        ))
        sys.exit(1)

    result = fetch_stock(code, market)
    print(json.dumps(result, ensure_ascii=False, indent=2))

    if result.get("status") != "success":
        sys.exit(1)


if __name__ == "__main__":
    main()
```

