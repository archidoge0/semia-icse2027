# Longbridge OpenAPI

Longbridge Securities OpenAPI SDK, supporting Hong Kong and US stock trading, real-time market data subscription, and account management.

## Introduction

Longbridge OpenAPI Skill is an AI skill package integrated with Longbridge Securities Open API, allowing you to interact with OpenClaw using natural language to easily complete stock market queries, trade orders, account management, and other operations.

## Core Features

### 📊 Market Data
- **Real-time Market Subscription**: Subscribe to real-time market feeds for Hong Kong stocks, US stocks, and A-shares
- **Stock Quote Query**: Get real-time data such as latest price, volume, price change, etc.
- **Candlestick Data**: Support multiple periods including minute, day, week, month, and year
- **Static Information**: Query basic information such as stock name, exchange, currency, lot size, etc.

### 💰 Trading Features
- **Smart Order Placement**: Support various order types including limit order, market order, enhanced limit order, etc.
- **Order Management**: Cancel orders, modify orders
- **Order Query**: View today's orders, historical orders, and trade records
- **Multi-market Support**: Coverage of Hong Kong stocks, US stocks, and A-shares

### 💼 Account Management
- **Fund Query**: View account balance, buying power, and net assets in real-time
- **Position Management**: Query current positions, cost price, market value, and other information
- **Multi-currency Support**: Support multiple currencies including HKD, USD, CNY, etc.

## Supported Markets

| Market | Code Format | Examples |
|--------|------------|----------|
| 🇭🇰 Hong Kong | `XXX.HK` | `700.HK` (Tencent), `9988.HK` (Alibaba) |
| 🇺🇸 US Stocks | `XXX.US` | `AAPL.US` (Apple), `TSLA.US` (Tesla) |
| 🇨🇳 A-Shares | `XXX.SH/SZ` | `000001.SZ` (Ping An Bank), `600519.SH` (Moutai) |

## Configuration Guide

### 1. Obtain API Credentials

Visit [Longbridge Open Platform](https://open.longportapp.com/) to register an account and create an application to obtain:

- **App Key**: Application key
- **App Secret**: Application secret
- **Access Token**: Access token

### 2. Configure Environment Variables

Before using this skill, you must set the following environment variables:

```bash
export LONGBRIDGE_APP_KEY="your_app_key_here"
export LONGBRIDGE_APP_SECRET="your_app_secret_here"
export LONGBRIDGE_ACCESS_TOKEN="your_access_token_here"
```

**Persistent Configuration** (Recommended):

Add to `~/.bashrc` or `~/.zshrc`:

```bash
# Longbridge OpenAPI Configuration
export LONGBRIDGE_APP_KEY="your_app_key_here"
export LONGBRIDGE_APP_SECRET="your_app_secret_here"
export LONGBRIDGE_ACCESS_TOKEN="your_access_token_here"
```

Then execute `source ~/.bashrc` or `source ~/.zshrc` to apply the configuration.

## Usage Examples

### Example 1: Query Stock Market Data

**User Input:**
```
Query the latest stock prices of Tencent and Alibaba
```

**OpenClaw Operation:**
- Call `get_realtime_quote` tool
- Parameters: `symbols=['700.HK', '9988.HK']`

**Response:**
```
Tencent Holdings (700.HK)
Latest: 320.40 HKD | Change: +2.40 (+0.75%)
Open: 318.00 | High: 322.80 | Low: 317.60
Volume: 1,234,567 shares | Turnover: 395M HKD

Alibaba-SW (9988.HK)
Latest: 78.50 HKD | Change: -1.20 (-1.51%)
Open: 79.20 | High: 80.00 | Low: 78.00
Volume: 2,345,678 shares | Turnover: 184M HKD
```

### Example 2: Get Candlestick Data

**User Input:**
```
Get the last 7 days of daily candlestick data for Apple stock
```

**OpenClaw Operation:**
- Call `get_candlesticks` tool
- Parameters: `symbol='AAPL.US', period='day', count=7`

**Response:**
Contains 7 candlesticks with data including open, high, low, close, volume, etc.

### Example 3: Submit Buy Order

**User Input:**
```
Buy 100 shares of Tencent at 320 HKD
```

**OpenClaw Operation:**
- First confirm order details with user
- Call `submit_order` tool
- Parameters:
  ```python
  symbol='700.HK'
  order_type='LO'  # Limit order
  side='Buy'
  quantity=100
  price=320.0
  time_in_force='Day'
  ```

**Response:**
```
✅ Order submitted successfully
Order ID: 123456789
Stock: Tencent Holdings (700.HK)
Side: Buy
Quantity: 100 shares
Price: 320.00 HKD
Type: Limit Order (Day)
```

### Example 4: Query Account Information

**User Input:**
```
What is my account balance?
```

**OpenClaw Operation:**
- Call `get_account_balance` tool

**Response:**
```
💰 Account Fund Status

HKD Account
Cash: 50,000.00 HKD
Buying Power: 100,000.00 HKD
Net Assets: 150,000.00 HKD

USD Account
Cash: 10,000.00 USD
Buying Power: 20,000.00 USD
Net Assets: 30,000.00 USD
```

### Example 5: View Positions

**User Input:**
```
What stocks do I hold?
```

**OpenClaw Operation:**
- Call `get_stock_positions` tool

**Response:**
```
📊 Current Positions

1. Tencent Holdings (700.HK)
   Quantity: 500 shares | Available: 500 shares
   Cost: 300.00 HKD | Current: 320.40 HKD
   Market Value: 160,200.00 HKD | P&L: +10,200.00 (+6.80%)

2. Apple (AAPL.US)
   Quantity: 100 shares | Available: 100 shares
   Cost: 150.00 USD | Current: 175.50 USD
   Market Value: 17,550.00 USD | P&L: +2,550.00 (+17.00%)
```

## API Tool List

### Market Data Tools
| Tool Name | Description |
|-----------|-------------|
| `quote_subscribe` | Subscribe to real-time market feeds (quote/depth/broker/trade) |
| `get_realtime_quote` | Get real-time stock quotes |
| `get_static_info` | Get stock static information |
| `get_candlesticks` | Get historical candlestick data |

### Trading Tools
| Tool Name | Description |
|-----------|-------------|
| `submit_order` | Submit trading orders |
| `cancel_order` | Cancel orders |
| `get_today_orders` | Get today's order list |
| `get_history_orders` | Get historical orders |

### Account Tools
| Tool Name | Description |
|-----------|-------------|
| `get_account_balance` | Query account fund balance |
| `get_stock_positions` | Query position list |

## Order Type Description

| Type Code | Order Type | Description |
|-----------|------------|-------------|
| `LO` | Limit Order | Execute at specified price or better |
| `MO` | Market Order | Execute immediately at current market price |
| `ELO` | Enhanced Limit Order | Hong Kong stocks specific, can match at multiple price levels |
| `ALO` | At-auction Limit Order | Use during auction period |

## Order Time in Force

| Code | Time in Force | Description |
|------|---------------|-------------|
| `Day` | Day Order | Valid for the current trading day |
| `GTC` | Good Till Cancelled | Valid until filled or manually cancelled |
| `GTD` | Good Till Date | Valid until specified date |

## Security Precautions

### ⚠️ Risk Warnings
1. **Investment Risks**: Stock trading involves market risks, users are responsible for their own investment decisions
2. **For Learning Only**: This skill is for technical learning and research only, does not constitute investment advice
3. **Use with Caution**: Do not use directly in production environment without thorough testing

### 🔒 Security Recommendations
1. **Protect Keys**: Keep API keys secure, do not leak to others or commit to code repositories
2. **Test with Demo**: Recommend testing with Longbridge demo account first
3. **Order Confirmation**: All trading operations should be confirmed manually before execution
4. **Permission Control**: Recommend setting minimum necessary permissions for API keys
5. **Regular Rotation**: Regularly rotate API keys to improve security

## Technical Architecture

```
┌──────────────────┐
│    OpenClaw      │  ← User natural language interaction
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ Longbridge Skill │  ← Skill layer (tool invocation)
│   (skill.py)     │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ Longbridge SDK   │  ← Python SDK (FFI)
│   (longbridge)   │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ Longbridge API   │  ← REST API / WebSocket
│ (HTTP/WebSocket) │
└──────────────────┘
```

## Dependencies

- **Python**: >= 3.7
- **longbridge**: >= 0.2.77

Dependencies will be installed automatically when installing the skill.

## Frequently Asked Questions

### Q1: How to obtain API keys?
Visit [Longbridge Open Platform](https://open.longportapp.com/), register an account, then create an application in "Application Management" to obtain the keys.

### Q2: Does it support demo account?
Yes, Longbridge provides demo accounts for testing. You can switch to the simulation environment on the open platform.

### Q3: What to do if order submission fails?
Please check:
- Are environment variables configured correctly?
- Are API keys valid?
- Is account balance sufficient?
- Is trading time within market hours?
- Are order parameters valid (price, quantity, etc.)?

### Q4: Which markets are supported?
Currently supports stocks, ETFs, warrants, and options trading in Hong Kong, US, and A-share markets.

### Q5: How to view API call logs?
The SDK outputs logs internally. You can configure Python's logging module to view detailed call information.

## Changelog

### v1.0.0 (2026-02-02)
- ✨ Initial release
- ✅ Support real-time market query and subscription
- ✅ Support order submission, cancellation, and modification
- ✅ Support account fund and position queries
- ✅ Support historical candlestick data retrieval
- ✅ Full coverage of Hong Kong, US, and A-share markets

## References

- 📖 [Longbridge OpenAPI Official Documentation](https://open.longbridge.com/docs)
- 🐍 [Python SDK Documentation](https://longbridge.readthedocs.io/en/latest/)
- 💻 [GitHub Source Repository](https://github.com/longportapp/openapi)
- 📦 [PyPI Package](https://pypi.org/project/longbridge/)
- 🌐 [Open Platform Homepage](https://open.longportapp.com/)

## License

MIT License

## Author

genkin

## Support

If you have questions or suggestions, please contact us through:
- Submit issues to GitHub
- Visit Longbridge developer community
- Refer to official documentation

---

**Disclaimer**: This skill is for learning and technical research only and does not constitute investment advice. Users should fully understand the risks of stock investment and be responsible for their own investment decisions.

## [Additional Markdown]

### README.md

# Longbridge OpenAPI Skill

长桥证券 OpenAPI 技能包，支持港美股交易、实时行情订阅和账户管理。

## 功能特性

### 📊 行情数据
- ✅ 实时行情订阅（港股、美股、A股）
- ✅ 获取股票实时报价（最新价、成交量、涨跌幅等）
- ✅ 历史K线数据（支持分钟、日、周、月、年线）
- ✅ 股票静态信息查询（名称、交易所、货币等）

### 💰 交易功能
- ✅ 提交订单（限价单、市价单、增强限价单等）
- ✅ 撤销订单
- ✅ 查询当日订单
- ✅ 查询历史订单和成交记录

### 💼 账户管理
- ✅ 查询账户资金余额
- ✅ 查询持仓列表
- ✅ 多币种支持（港币、美元、人民币）

## 安装配置

### 1. 获取 API 密钥

访问 [Longbridge 开放平台](https://open.longportapp.com/) 注册并获取：
- `App Key`
- `App Secret`
- `Access Token`

### 2. 配置环境变量

在使用本 skill 之前，需要设置以下环境变量：

```bash
export LONGBRIDGE_APP_KEY="your_app_key"
export LONGBRIDGE_APP_SECRET="your_app_secret"
export LONGBRIDGE_ACCESS_TOKEN="your_access_token"
```

或者在 `~/.bashrc` / `~/.zshrc` 中添加：

```bash
# Longbridge API 配置
export LONGBRIDGE_APP_KEY="your_app_key"
export LONGBRIDGE_APP_SECRET="your_app_secret"
export LONGBRIDGE_ACCESS_TOKEN="your_access_token"
```

### 3. 安装依赖

本 skill 会自动安装 `longbridge` Python SDK (>=0.2.77)

## 使用方法

### 在 ClawHub 安装

1. 访问 ClawHub 网站
2. 搜索 "longbridge" skill
3. 点击安装
4. 配置环境变量（见上方）

### 在 OpenClaw 中使用

安装后，可以直接通过自然语言与 OpenClaw 交互：

```
# 查询行情
查询腾讯和阿里巴巴的最新股价

# 获取K线数据
获取苹果股票最近30天的日K线数据

# 查询账户
我的账户余额是多少？

# 查看持仓
我持有哪些股票？

# 下单交易
以320港元的价格买入100股腾讯
```

## 支持的市场

- 🇭🇰 **港股**: 使用后缀 `.HK`（如 `700.HK` - 腾讯）
- 🇺🇸 **美股**: 使用后缀 `.US`（如 `AAPL.US` - 苹果）
- 🇨🇳 **A股**: 使用后缀 `.SH` 或 `.SZ`（如 `000001.SZ` - 平安银行）

## API 工具列表

### 行情相关
- `quote_subscribe` - 订阅实时行情
- `get_realtime_quote` - 获取实时报价
- `get_static_info` - 获取股票静态信息
- `get_candlesticks` - 获取K线数据

### 交易相关
- `submit_order` - 提交订单
- `cancel_order` - 撤销订单
- `get_today_orders` - 获取当日订单
- `get_history_orders` - 获取历史订单

### 账户相关
- `get_account_balance` - 获取账户余额
- `get_stock_positions` - 获取持仓列表

## 使用示例

### 示例 1: 查询实时行情

```python
# 用户: 查询腾讯的最新股价

# OpenClaw 会调用:
get_realtime_quote(symbols=["700.HK"])

# 返回:
{
  "symbol": "700.HK",
  "last_done": 320.40,
  "open": 318.00,
  "high": 322.80,
  "low": 317.60,
  "volume": 1234567,
  "turnover": 395000000
}
```

### 示例 2: 提交买入订单

```python
# 用户: 以100美元的价格买入10股苹果股票

# OpenClaw 会调用:
submit_order(
    symbol="AAPL.US",
    order_type="LO",  # 限价单
    side="Buy",
    quantity=10,
    price=100.0,
    time_in_force="Day"
)

# 返回:
{
  "status": "success",
  "order_id": "123456789",
  "message": "订单已提交: AAPL.US Buy 10股"
}
```

### 示例 3: 获取K线数据

```python
# 用户: 获取特斯拉最近7天的日K线

# OpenClaw 会调用:
get_candlesticks(
    symbol="TSLA.US",
    period="day",
    count=7,
    adjust_type="NoAdjust"
)

# 返回K线数组
```

## 注意事项

### ⚠️ 风险提示
- 本 skill 仅供学习和技术交流使用
- 股票投资有风险，使用者需自行承担投资风险
- 请勿在生产环境中未经测试直接使用

### 🔒 安全建议
- 妥善保管 API 密钥，不要泄露给他人
- 建议使用模拟账户测试
- 所有交易操作应经过人工确认

### 📝 开发说明
- SDK 基于 Rust 实现，通过 FFI 提供 Python 接口
- 支持同步和异步调用
- 详细 API 文档请参考 [Longbridge 官方文档](https://open.longbridge.com/docs)

## 技术架构

```
┌─────────────────┐
│   OpenClaw      │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Longbridge Skill│
│   (skill.py)    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Longbridge SDK  │
│   (Python FFI)  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Longbridge API  │
│  (REST/WebSocket)│
└─────────────────┘
```

## 参考资料

- [Longbridge OpenAPI 文档](https://open.longbridge.com/docs)
- [Python SDK 文档](https://longbridge.readthedocs.io/en/latest/)
- [GitHub 仓库](https://github.com/longportapp/openapi)
- [PyPI 包](https://pypi.org/project/longbridge/)

## 许可证

MIT License

## 作者

genkin

## 版本历史

- v1.0.0 (2026-02-02)
  - 初始版本
  - 支持行情查询、交易下单、账户管理等核心功能

### SKILL_ZH.md

# Longbridge OpenAPI

长桥证券 OpenAPI SDK，支持港美股交易、实时行情订阅和账户管理。

## 简介

Longbridge OpenAPI Skill 是一个集成了长桥证券开放接口的 AI 技能包，让您能够通过自然语言与 OpenClaw 交互，轻松完成股票行情查询、交易下单、账户管理等操作。

## 核心功能

### 📊 行情数据
- **实时行情订阅**：订阅港股、美股、A股的实时行情推送
- **股票报价查询**：获取最新价、成交量、涨跌幅等实时数据
- **K线数据**：支持分钟、日、周、月、年线等多种周期
- **静态信息**：查询股票名称、交易所、货币、每手股数等基础信息

### 💰 交易功能
- **智能下单**：支持限价单、市价单、增强限价单等多种订单类型
- **订单管理**：撤销订单、修改订单
- **订单查询**：查看当日订单、历史订单和成交记录
- **多市场支持**：港股、美股、A股全覆盖

### 💼 账户管理
- **资金查询**：实时查看账户余额、购买力、净资产
- **持仓管理**：查询当前持仓、成本价、市值等信息
- **多币种支持**：支持港币、美元、人民币等多种货币

## 支持的市场

| 市场 | 代码格式 | 示例 |
|------|---------|------|
| 🇭🇰 港股 | `XXX.HK` | `700.HK` (腾讯)、`9988.HK` (阿里巴巴) |
| 🇺🇸 美股 | `XXX.US` | `AAPL.US` (苹果)、`TSLA.US` (特斯拉) |
| 🇨🇳 A股 | `XXX.SH/SZ` | `000001.SZ` (平安银行)、`600519.SH` (茅台) |

## 配置说明

### 1. 获取 API 凭证

访问 [Longbridge 开放平台](https://open.longportapp.com/) 注册账号并创建应用，获取：

- **App Key**：应用密钥
- **App Secret**：应用秘钥
- **Access Token**：访问令牌

### 2. 配置环境变量

使用本 skill 前，必须设置以下环境变量：

```bash
export LONGBRIDGE_APP_KEY="your_app_key_here"
export LONGBRIDGE_APP_SECRET="your_app_secret_here"
export LONGBRIDGE_ACCESS_TOKEN="your_access_token_here"
```

**持久化配置**（推荐）：

在 `~/.bashrc` 或 `~/.zshrc` 中添加：

```bash
# Longbridge OpenAPI 配置
export LONGBRIDGE_APP_KEY="your_app_key_here"
export LONGBRIDGE_APP_SECRET="your_app_secret_here"
export LONGBRIDGE_ACCESS_TOKEN="your_access_token_here"
```

然后执行 `source ~/.bashrc` 或 `source ~/.zshrc` 使配置生效。

## 使用示例

### 示例 1：查询股票行情

**用户输入：**
```
查询腾讯和阿里巴巴的最新股价
```

**OpenClaw 操作：**
- 调用 `get_realtime_quote` 工具
- 参数：`symbols=['700.HK', '9988.HK']`

**返回结果：**
```
腾讯控股（700.HK）
最新价：320.40 港元 | 涨跌：+2.40 (+0.75%)
开盘：318.00 | 最高：322.80 | 最低：317.60
成交量：1,234,567 股 | 成交额：3.95 亿港元

阿里巴巴-SW（9988.HK）
最新价：78.50 港元 | 涨跌：-1.20 (-1.51%)
开盘：79.20 | 最高：80.00 | 最低：78.00
成交量：2,345,678 股 | 成交额：1.84 亿港元
```

### 示例 2：获取K线数据

**用户输入：**
```
获取苹果股票最近 7 天的日K线数据
```

**OpenClaw 操作：**
- 调用 `get_candlesticks` 工具
- 参数：`symbol='AAPL.US', period='day', count=7`

**返回结果：**
包含开盘价、最高价、最低价、收盘价、成交量等数据的 7 根 K 线。

### 示例 3：提交买入订单

**用户输入：**
```
以 320 港元的价格买入 100 股腾讯
```

**OpenClaw 操作：**
- 先向用户确认订单详情
- 调用 `submit_order` 工具
- 参数：
  ```python
  symbol='700.HK'
  order_type='LO'  # 限价单
  side='Buy'
  quantity=100
  price=320.0
  time_in_force='Day'
  ```

**返回结果：**
```
✅ 订单已提交成功
订单号：123456789
股票：腾讯控股（700.HK）
方向：买入
数量：100 股
价格：320.00 港元
类型：限价单（当日有效）
```

### 示例 4：查询账户信息

**用户输入：**
```
我的账户余额是多少？
```

**OpenClaw 操作：**
- 调用 `get_account_balance` 工具

**返回结果：**
```
💰 账户资金情况

港币账户（HKD）
现金：50,000.00 HKD
购买力：100,000.00 HKD
净资产：150,000.00 HKD

美元账户（USD）
现金：10,000.00 USD
购买力：20,000.00 USD
净资产：30,000.00 USD
```

### 示例 5：查看持仓

**用户输入：**
```
我持有哪些股票？
```

**OpenClaw 操作：**
- 调用 `get_stock_positions` 工具

**返回结果：**
```
📊 当前持仓

1. 腾讯控股（700.HK）
   持仓：500 股 | 可用：500 股
   成本价：300.00 HKD | 现价：320.40 HKD
   市值：160,200.00 HKD | 盈亏：+10,200.00 (+6.80%)

2. 苹果（AAPL.US）
   持仓：100 股 | 可用：100 股
   成本价：150.00 USD | 现价：175.50 USD
   市值：17,550.00 USD | 盈亏：+2,550.00 (+17.00%)
```

## API 工具清单

### 行情类工具
| 工具名称 | 功能描述 |
|---------|---------|
| `quote_subscribe` | 订阅实时行情推送（报价/盘口/经纪队列/逐笔） |
| `get_realtime_quote` | 获取股票实时报价 |
| `get_static_info` | 获取股票静态信息 |
| `get_candlesticks` | 获取历史K线数据 |

### 交易类工具
| 工具名称 | 功能描述 |
|---------|---------|
| `submit_order` | 提交交易订单 |
| `cancel_order` | 撤销订单 |
| `get_today_orders` | 获取当日订单列表 |
| `get_history_orders` | 获取历史订单 |

### 账户类工具
| 工具名称 | 功能描述 |
|---------|---------|
| `get_account_balance` | 查询账户资金余额 |
| `get_stock_positions` | 查询持仓列表 |

## 订单类型说明

| 类型代码 | 订单类型 | 说明 |
|---------|---------|------|
| `LO` | 限价单 | 以指定价格或更好的价格成交 |
| `MO` | 市价单 | 以当前市场价格立即成交 |
| `ELO` | 增强限价单 | 港股特有，可与多个价位成交 |
| `ALO` | 竞价限价单 | 在竞价时段使用 |

## 订单有效期

| 代码 | 有效期 | 说明 |
|------|-------|------|
| `Day` | 当日有效 | 订单在当日交易时段有效 |
| `GTC` | 撤单前有效 | 订单一直有效直到成交或手动撤销 |
| `GTD` | 指定日期前有效 | 订单在指定日期前有效 |

## 安全注意事项

### ⚠️ 风险提示
1. **投资有风险**：股票交易存在市场风险，使用者需自行承担投资决策带来的风险
2. **仅供学习**：本 skill 仅用于技术学习和研究，不构成任何投资建议
3. **谨慎操作**：请勿在生产环境未经充分测试的情况下直接使用

### 🔒 安全建议
1. **保护密钥**：妥善保管 API 密钥，不要泄露给他人或提交到代码仓库
2. **模拟测试**：建议先在 Longbridge 模拟账户中测试
3. **订单确认**：所有交易操作应经过人工确认后再执行
4. **权限控制**：建议为 API 密钥设置最小必要权限
5. **定期轮换**：定期更换 API 密钥以提高安全性

## 技术架构

```
┌──────────────────┐
│    OpenClaw      │  ← 用户自然语言交互
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ Longbridge Skill │  ← Skill 层（工具调用）
│   (skill.py)     │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ Longbridge SDK   │  ← Python SDK (FFI)
│   (longbridge)   │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ Longbridge API   │  ← REST API / WebSocket
│ (HTTP/WebSocket) │
└──────────────────┘
```

## 依赖要求

- **Python**: >= 3.7
- **longbridge**: >= 0.2.77

依赖会在安装 skill 时自动安装。

## 常见问题

### Q1: 如何获取 API 密钥？
访问 [Longbridge 开放平台](https://open.longportapp.com/)，注册账号后在"应用管理"中创建应用即可获取。

### Q2: 是否支持模拟账户？
是的，Longbridge 提供模拟账户用于测试。在开放平台可以切换到模拟环境。

### Q3: 订单提交失败怎么办？
请检查：
- 环境变量是否正确配置
- API 密钥是否有效
- 账户资金是否充足
- 交易时间是否在开市时段
- 订单参数是否合法（价格、数量等）

### Q4: 支持哪些市场？
目前支持港股、美股和A股市场的股票、ETF、权证和期权交易。

### Q5: 如何查看 API 调用日志？
SDK 内部会输出日志，您可以通过配置 Python logging 模块查看详细的调用信息。

## 更新日志

### v1.0.0 (2026-02-02)
- ✨ 初始版本发布
- ✅ 支持实时行情查询和订阅
- ✅ 支持交易下单、撤单、改单
- ✅ 支持账户资金和持仓查询
- ✅ 支持历史K线数据获取
- ✅ 港股、美股、A股全市场覆盖

## 参考资料

- 📖 [Longbridge OpenAPI 官方文档](https://open.longbridge.com/docs)
- 🐍 [Python SDK 文档](https://longbridge.readthedocs.io/en/latest/)
- 💻 [GitHub 源码仓库](https://github.com/longportapp/openapi)
- 📦 [PyPI 包地址](https://pypi.org/project/longbridge/)
- 🌐 [开放平台首页](https://open.longportapp.com/)

## 许可证

MIT License

## 作者

genkin

## 支持

如有问题或建议，欢迎通过以下方式联系：
- 提交 Issue 到 GitHub
- 访问 Longbridge 开发者社区
- 查阅官方文档

---

**免责声明**：本 skill 仅供学习和技术研究使用，不构成任何投资建议。使用者应当充分了解股票投资风险，并对自己的投资决策负责。


## [Inlined Source Files]

### .claude/settings.local.json

```json
{
  "permissions": {
    "allow": [
      "WebFetch(domain:github.com)"
    ]
  }
}
```

### _meta.json

```json
{
  "owner": "genkin-he",
  "slug": "longbridge-openapi",
  "displayName": "Longbridge Openapi",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770051479136,
    "commit": "https://github.com/clawdbot/skills/commit/a220e539ff8007915fd069f9035c6b600c2126e3"
  },
  "history": []
}
```

### skill.json

```json
{
  "name": "longbridge",
  "version": "1.0.0",
  "title": "Longbridge OpenAPI",
  "description": "Longbridge 长桥证券 OpenAPI SDK，支持港美股、期权交易，实时行情订阅和账户管理",
  "author": "genkin",
  "license": "MIT",
  "tags": ["trading", "stocks", "finance", "market-data", "longbridge"],
  "runtime": {
    "type": "python",
    "packages": ["longbridge>=0.2.77"]
  },
  "tools": [
    {
      "name": "quote_subscribe",
      "description": "订阅实时行情数据（港股、美股、A股）",
      "parameters": {
        "type": "object",
        "properties": {
          "symbols": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "description": "股票代码列表，例如：['700.HK', 'AAPL.US', '000001.SH']"
          },
          "sub_types": {
            "type": "array",
            "items": {
              "type": "string",
              "enum": ["quote", "depth", "brokers", "trade"]
            },
            "description": "订阅类型：quote-报价, depth-盘口, brokers-经纪队列, trade-逐笔成交"
          }
        },
        "required": ["symbols", "sub_types"]
      }
    },
    {
      "name": "get_realtime_quote",
      "description": "获取实时股票报价信息",
      "parameters": {
        "type": "object",
        "properties": {
          "symbols": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "description": "股票代码列表"
          }
        },
        "required": ["symbols"]
      }
    },
    {
      "name": "get_static_info",
      "description": "获取股票静态信息（名称、交易所、货币等）",
      "parameters": {
        "type": "object",
        "properties": {
          "symbols": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "description": "股票代码列表"
          }
        },
        "required": ["symbols"]
      }
    },
    {
      "name": "submit_order",
      "description": "提交交易订单（限价单、市价单）",
      "parameters": {
        "type": "object",
        "properties": {
          "symbol": {
            "type": "string",
            "description": "股票代码"
          },
          "order_type": {
            "type": "string",
            "enum": ["LO", "MO", "ELO", "ALO", "ODD", "LIT", "MIT", "TSLPAMT", "TSLPPCT"],
            "description": "订单类型：LO-限价单, MO-市价单, ELO-增强限价单等"
          },
          "side": {
            "type": "string",
            "enum": ["Buy", "Sell"],
            "description": "买卖方向"
          },
          "quantity": {
            "type": "integer",
            "description": "订单数量"
          },
          "price": {
            "type": "number",
            "description": "价格（市价单可选）"
          },
          "time_in_force": {
            "type": "string",
            "enum": ["Day", "GTC", "GTD"],
            "description": "订单有效期：Day-当日有效, GTC-撤单前有效, GTD-指定日期前有效"
          },
          "remark": {
            "type": "string",
            "description": "订单备注"
          }
        },
        "required": ["symbol", "order_type", "side", "quantity", "time_in_force"]
      }
    },
    {
      "name": "cancel_order",
      "description": "撤销订单",
      "parameters": {
        "type": "object",
        "properties": {
          "order_id": {
            "type": "string",
            "description": "订单 ID"
          }
        },
        "required": ["order_id"]
      }
    },
    {
      "name": "get_today_orders",
      "description": "获取当日订单列表",
      "parameters": {
        "type": "object",
        "properties": {
          "symbol": {
            "type": "string",
            "description": "股票代码（可选，不填则返回所有订单）"
          },
          "status": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "description": "订单状态过滤"
          }
        }
      }
    },
    {
      "name": "get_history_orders",
      "description": "获取历史订单",
      "parameters": {
        "type": "object",
        "properties": {
          "symbol": {
            "type": "string",
            "description": "股票代码"
          },
          "start_date": {
            "type": "string",
            "description": "开始日期 (YYYY-MM-DD)"
          },
          "end_date": {
            "type": "string",
            "description": "结束日期 (YYYY-MM-DD)"
          }
        },
        "required": ["start_date", "end_date"]
      }
    },
    {
      "name": "get_account_balance",
      "description": "获取账户资金余额",
      "parameters": {
        "type": "object",
        "properties": {
          "currency": {
            "type": "string",
            "description": "货币类型（可选）"
          }
        }
      }
    },
    {
      "name": "get_stock_positions",
      "description": "获取持仓列表",
      "parameters": {
        "type": "object",
        "properties": {
          "symbol": {
            "type": "string",
            "description": "股票代码（可选，不填则返回所有持仓）"
          }
        }
      }
    },
    {
      "name": "get_candlesticks",
      "description": "获取历史K线数据",
      "parameters": {
        "type": "object",
        "properties": {
          "symbol": {
            "type": "string",
            "description": "股票代码"
          },
          "period": {
            "type": "string",
            "enum": ["1m", "5m", "15m", "30m", "60m", "day", "week", "month", "year"],
            "description": "K线周期"
          },
          "count": {
            "type": "integer",
            "description": "获取数量"
          },
          "adjust_type": {
            "type": "string",
            "enum": ["NoAdjust", "ForwardAdjust"],
            "description": "复权类型"
          }
        },
        "required": ["symbol", "period", "count"]
      }
    }
  ],
  "userInvocable": true
}
```

### skill.py

```python
"""
Longbridge OpenAPI Skill - 长桥证券开放接口技能

这是一个集成 Longbridge OpenAPI SDK 的 Claude Skill，提供港美股交易、实时行情和账户管理功能。

主要功能：
1. 实时行情订阅（港股、美股、A股）
2. 获取股票报价、K线数据
3. 提交、修改、撤销交易订单
4. 查询账户资金和持仓
5. 查询历史订单和成交记录

支持的市场：
- 港股 (HK)
- 美股 (US)
- A股 (SH/SZ)
"""

import os
from typing import List, Optional, Dict, Any
from longbridge.openapi import QuoteContext, TradeContext, Config

class LongbridgeSkill:
    def __init__(self):
        """
        初始化 Longbridge SDK
        需要设置环境变量：
        - LONGBRIDGE_APP_KEY
        - LONGBRIDGE_APP_SECRET
        - LONGBRIDGE_ACCESS_TOKEN
        """
        self.config = Config(
            app_key=os.environ.get("LONGBRIDGE_APP_KEY"),
            app_secret=os.environ.get("LONGBRIDGE_APP_SECRET"),
            access_token=os.environ.get("LONGBRIDGE_ACCESS_TOKEN")
        )
        self.quote_ctx = None
        self.trade_ctx = None

    def _ensure_quote_context(self):
        """确保行情上下文已初始化"""
        if self.quote_ctx is None:
            self.quote_ctx = QuoteContext(self.config)

    def _ensure_trade_context(self):
        """确保交易上下文已初始化"""
        if self.trade_ctx is None:
            self.trade_ctx = TradeContext(self.config)

    async def quote_subscribe(self, symbols: List[str], sub_types: List[str]) -> Dict[str, Any]:
        """
        订阅实时行情数据

        Args:
            symbols: 股票代码列表，如 ['700.HK', 'AAPL.US']
            sub_types: 订阅类型列表，如 ['quote', 'depth']

        Returns:
            订阅结果
        """
        self._ensure_quote_context()

        # 构建订阅类型
        from longbridge.openapi import SubType
        sub_flags = []
        for sub_type in sub_types:
            if sub_type == "quote":
                sub_flags.append(SubType.Quote)
            elif sub_type == "depth":
                sub_flags.append(SubType.Depth)
            elif sub_type == "brokers":
                sub_flags.append(SubType.Brokers)
            elif sub_type == "trade":
                sub_flags.append(SubType.Trade)

        # 订阅
        combined_flags = sub_flags[0]
        for flag in sub_flags[1:]:
            combined_flags |= flag

        self.quote_ctx.subscribe(symbols, combined_flags, is_first_push=True)

        return {
            "status": "success",
            "message": f"已订阅 {len(symbols)} 个标的的行情数据",
            "symbols": symbols,
            "sub_types": sub_types
        }

    async def get_realtime_quote(self, symbols: List[str]) -> List[Dict[str, Any]]:
        """
        获取实时股票报价

        Args:
            symbols: 股票代码列表

        Returns:
            报价信息列表
        """
        self._ensure_quote_context()
        quotes = self.quote_ctx.quote(symbols)

        result = []
        for quote in quotes:
            result.append({
                "symbol": quote.symbol,
                "last_done": float(quote.last_done),
                "open": float(quote.open),
                "high": float(quote.high),
                "low": float(quote.low),
                "volume": quote.volume,
                "turnover": float(quote.turnover),
                "timestamp": quote.timestamp
            })

        return result

    async def get_static_info(self, symbols: List[str]) -> List[Dict[str, Any]]:
        """
        获取股票静态信息

        Args:
            symbols: 股票代码列表

        Returns:
            静态信息列表
        """
        self._ensure_quote_context()
        info_list = self.quote_ctx.static_info(symbols)

        result = []
        for info in info_list:
            result.append({
                "symbol": info.symbol,
                "name_cn": info.name_cn,
                "name_en": info.name_en,
                "exchange": info.exchange,
                "currency": info.currency,
                "lot_size": info.lot_size
            })

        return result

    async def submit_order(
        self,
        symbol: str,
        order_type: str,
        side: str,
        quantity: int,
        time_in_force: str,
        price: Optional[float] = None,
        remark: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        提交交易订单

        Args:
            symbol: 股票代码
            order_type: 订单类型 (LO/MO/ELO等)
            side: 买卖方向 (Buy/Sell)
            quantity: 数量
            time_in_force: 有效期 (Day/GTC/GTD)
            price: 价格（限价单必填）
            remark: 备注

        Returns:
            订单提交结果
        """
        self._ensure_trade_context()

        from longbridge.openapi import OrderType, OrderSide, TimeInForceType

        # 转换订单类型
        order_type_map = {
            "LO": OrderType.LO,
            "MO": OrderType.MO,
            "ELO": OrderType.ELO,
            "ALO": OrderType.ALO
        }

        # 转换买卖方向
        side_map = {
            "Buy": OrderSide.Buy,
            "Sell": OrderSide.Sell
        }

        # 转换有效期
        tif_map = {
            "Day": TimeInForceType.Day,
            "GTC": TimeInForceType.GoodTilCanceled,
            "GTD": TimeInForceType.GoodTilDate
        }

        # 提交订单
        order = self.trade_ctx.submit_order(
            symbol=symbol,
            order_type=order_type_map[order_type],
            side=side_map[side],
            submitted_quantity=quantity,
            time_in_force=tif_map[time_in_force],
            submitted_price=price,
            remark=remark
        )

        return {
            "status": "success",
            "order_id": order.order_id,
            "message": f"订单已提交: {symbol} {side} {quantity}股"
        }

    async def cancel_order(self, order_id: str) -> Dict[str, Any]:
        """
        撤销订单

        Args:
            order_id: 订单ID

        Returns:
            撤单结果
        """
        self._ensure_trade_context()
        self.trade_ctx.cancel_order(order_id)

        return {
            "status": "success",
            "order_id": order_id,
            "message": "订单已撤销"
        }

    async def get_today_orders(
        self,
        symbol: Optional[str] = None,
        status: Optional[List[str]] = None
    ) -> List[Dict[str, Any]]:
        """
        获取当日订单

        Args:
            symbol: 股票代码（可选）
            status: 订单状态列表（可选）

        Returns:
            订单列表
        """
        self._ensure_trade_context()
        orders = self.trade_ctx.today_orders(symbol=symbol, status=status)

        result = []
        for order in orders:
            result.append({
                "order_id": order.order_id,
                "symbol": order.symbol,
                "side": str(order.side),
                "order_type": str(order.order_type),
                "status": str(order.status),
                "quantity": order.quantity,
                "executed_quantity": order.executed_quantity,
                "price": float(order.price) if order.price else None,
                "submitted_at": order.submitted_at
            })

        return result

    async def get_history_orders(
        self,
        start_date: str,
        end_date: str,
        symbol: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """
        获取历史订单

        Args:
            start_date: 开始日期 (YYYY-MM-DD)
            end_date: 结束日期 (YYYY-MM-DD)
            symbol: 股票代码（可选）

        Returns:
            历史订单列表
        """
        self._ensure_trade_context()

        from datetime import datetime
        start = datetime.strptime(start_date, "%Y-%m-%d")
        end = datetime.strptime(end_date, "%Y-%m-%d")

        orders = self.trade_ctx.history_orders(
            symbol=symbol,
            start_at=start,
            end_at=end
        )

        result = []
        for order in orders:
            result.append({
                "order_id": order.order_id,
                "symbol": order.symbol,
                "side": str(order.side),
                "status": str(order.status),
                "quantity": order.quantity,
                "price": float(order.price) if order.price else None
            })

        return result

    async def get_account_balance(self, currency: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        获取账户余额

        Args:
            currency: 货币类型（可选）

        Returns:
            账户余额列表
        """
        self._ensure_trade_context()
        balances = self.trade_ctx.account_balance()

        result = []
        for balance in balances:
            if currency and balance.currency != currency:
                continue
            result.append({
                "currency": balance.currency,
                "cash": float(balance.cash),
                "buying_power": float(balance.buying_power),
                "net_assets": float(balance.net_assets)
            })

        return result

    async def get_stock_positions(self, symbol: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        获取持仓列表

        Args:
            symbol: 股票代码（可选）

        Returns:
            持仓列表
        """
        self._ensure_trade_context()
        positions = self.trade_ctx.stock_positions(symbol=symbol)

        result = []
        for pos in positions:
            result.append({
                "symbol": pos.symbol,
                "quantity": pos.quantity,
                "available_quantity": pos.available_quantity,
                "cost_price": float(pos.cost_price),
                "market_price": float(pos.market_price) if pos.market_price else None
            })

        return result

    async def get_candlesticks(
        self,
        symbol: str,
        period: str,
        count: int,
        adjust_type: str = "NoAdjust"
    ) -> List[Dict[str, Any]]:
        """
        获取历史K线数据

        Args:
            symbol: 股票代码
            period: K线周期 (1m/5m/15m/30m/60m/day/week/month/year)
            count: 获取数量
            adjust_type: 复权类型 (NoAdjust/ForwardAdjust)

        Returns:
            K线数据列表
        """
        self._ensure_quote_context()

        from longbridge.openapi import Period, AdjustType

        # 转换周期
        period_map = {
            "1m": Period.Min_1,
            "5m": Period.Min_5,
            "15m": Period.Min_15,
            "30m": Period.Min_30,
            "60m": Period.Min_60,
            "day": Period.Day,
            "week": Period.Week,
            "month": Period.Month,
            "year": Period.Year
        }

        # 转换复权类型
        adjust_map = {
            "NoAdjust": AdjustType.NoAdjust,
            "ForwardAdjust": AdjustType.ForwardAdjust
        }

        candlesticks = self.quote_ctx.candlesticks(
            symbol=symbol,
            period=period_map[period],
            count=count,
            adjust_type=adjust_map[adjust_type]
        )

        result = []
        for candle in candlesticks:
            result.append({
                "timestamp": candle.timestamp,
                "open": float(candle.open),
                "high": float(candle.high),
                "low": float(candle.low),
                "close": float(candle.close),
                "volume": candle.volume,
                "turnover": float(candle.turnover)
            })

        return result


# 全局实例
_skill = LongbridgeSkill()

# 工具函数映射
async def quote_subscribe(symbols: List[str], sub_types: List[str]):
    return await _skill.quote_subscribe(symbols, sub_types)

async def get_realtime_quote(symbols: List[str]):
    return await _skill.get_realtime_quote(symbols)

async def get_static_info(symbols: List[str]):
    return await _skill.get_static_info(symbols)

async def submit_order(symbol: str, order_type: str, side: str, quantity: int,
                       time_in_force: str, price: Optional[float] = None,
                       remark: Optional[str] = None):
    return await _skill.submit_order(symbol, order_type, side, quantity,
                                     time_in_force, price, remark)

async def cancel_order(order_id: str):
    return await _skill.cancel_order(order_id)

async def get_today_orders(symbol: Optional[str] = None, status: Optional[List[str]] = None):
    return await _skill.get_today_orders(symbol, status)

async def get_history_orders(start_date: str, end_date: str, symbol: Optional[str] = None):
    return await _skill.get_history_orders(start_date, end_date, symbol)

async def get_account_balance(currency: Optional[str] = None):
    return await _skill.get_account_balance(currency)

async def get_stock_positions(symbol: Optional[str] = None):
    return await _skill.get_stock_positions(symbol)

async def get_candlesticks(symbol: str, period: str, count: int, adjust_type: str = "NoAdjust"):
    return await _skill.get_candlesticks(symbol, period, count, adjust_type)
```

