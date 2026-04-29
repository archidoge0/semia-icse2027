---
name: tushare-finance
description: 获取中国金融市场数据（A股、港股、美股、基金、期货、债券）。支持220+个Tushare Pro接口：股票行情、财务报表、宏观经济指标。当用户请求股价数据、财务分析、指数行情、GDP/CPI等宏观数据时使用。
allowed-tools:
  - Bash(python:*)
  - Read
---

# Tushare 金融数据 Skill

本 skill 通过 Tushare Pro API 获取中国金融市场数据，支持 220+ 个数据接口。

## 快速开始

### 1. Token 配置

**询问用户**：是否已配置 Tushare Token？

如未配置，引导用户：
1. 访问 https://tushare.pro 注册
2. 获取 Token
3. 配置环境变量：`export TUSHARE_TOKEN="your_token"`

### 2. 验证依赖

检查 Python 环境：
```bash
python -c "import tushare, pandas; print('OK')"
```

如报错，安装依赖：
```bash
pip install tushare pandas
```

## 常用接口速查

| 数据类型 | 接口方法 | 说明 |
|---------|---------|------|
| 股票列表 | `pro.stock_basic()` | 获取所有股票列表 |
| 日线行情 | `pro.daily()` | 获取日线行情数据 |
| 财务指标 | `pro.fina_indicator()` | 财务指标（ROE等） |
| 利润表 | `pro.income()` | 利润表数据 |
| 指数行情 | `pro.index_daily()` | 指数日线数据 |
| 基金净值 | `pro.fund_nav()` | 基金净值数据 |
| GDP数据 | `pro.gdp()` | 国内生产总值 |
| CPI数据 | `pro.cpi()` | 居民消费价格指数 |

**完整接口列表**：查看 [接口文档索引](reference/README.md)

## 数据获取流程

1. **查找接口**：根据需求在 [接口索引](reference/README.md) 找到对应接口
2. **阅读文档**：查看 `reference/接口文档/[接口名].md` 了解参数
3. **编写代码**：
   ```python
   import tushare as ts

   # 初始化（使用环境变量中的 Token）
   pro = ts.pro_api()

   # 调用接口
   df = pro.daily(ts_code='000001.SZ', start_date='20241201', end_date='20241231')
   ```
4. **返回结果**：DataFrame 格式

## 参数格式说明

- **日期**：YYYYMMDD（如 20241231）
- **股票代码**：ts_code 格式（如 000001.SZ, 600000.SH）
- **返回格式**：pandas DataFrame

## 接口文档参考

**接口索引**：[reference/README.md](reference/README.md)

接口文档按类别组织：
- 股票数据（39 个接口）
- 指数数据（18 个接口）
- 基金数据（11 个接口）
- 期货期权（16 个接口）
- 宏观经济（10 个接口）
- 港股美股（23 个接口）
- 债券数据（16 个接口）

## 参考资源

- **Tushare 官方文档**：https://tushare.pro/document/2
- **API 测试工具**：https://tushare.pro/document/1

## [Additional Markdown]

### QUICK_REFERENCE.md

# Tushare API 快速参考

本文档提供最常用的 Tushare API 接口和代码示例。

**作者**: [StanleyChanH](https://github.com/StanleyChanH)

## 股票数据

### 获取股票列表
```python
import tushare as ts
pro = ts.pro_api()

# 获取所有正常上市的股票
df = pro.stock_basic(list_status='L')

# 筛选特定交易所
df_sz = pro.stock_basic(exchange='SZSE')  # 深交所
df_sh = pro.stock_basic(exchange='SSE')   # 上交所
```

### 获取日线行情
```python
# 单只股票
df = pro.daily(ts_code='000001.SZ', start_date='20241201', end_date='20241231')

# 多只股票
df = pro.daily(ts_code='000001.SZ,600000.SH', start_date='20241201', end_date='20241231')

# 某日所有股票
df = pro.daily(trade_date='20241231')
```

### 获取财务数据
```python
# 利润表
df = pro.income(ts_code='600000.SH', start_date='20240101', end_date='20241231')

# 资产负债表
df = pro.balancesheet(ts_code='600000.SH', start_date='20240101', end_date='20241231')

# 现金流量表
df = pro.cashflow(ts_code='600000.SH', start_date='20240101', end_date='20241231')

# 财务指标
df = pro.fina_indicator(ts_code='600000.SH', start_date='20240101', end_date='20241231')
```

## 指数数据

### 获取指数列表
```python
df = pro.index_basic(market='SSE')  # 上交所指数
df = pro.index_basic(market='SZSE') # 深交所指数
```

### 获取指数行情
```python
# 上证指数
df = pro.index_daily(ts_code='000001.SH', start_date='20241201', end_date='20241231')

# 深证成指
df = pro.index_daily(ts_code='399001.SZ', start_date='20241201', end_date='20241231')
```

## 基金数据

### 获取基金列表
```python
df = pro.fund_basic(market='E')  # 场内基金
df = pro.fund_basic(market='O')  # 场外基金
```

### 获取基金净值
```python
df = pro.fund_nav(ts_code='000001.OF', start_date='20241201', end_date='20241231')
```

## 宏观经济

### GDP 数据
```python
df = pro.gdp(start_q='2020011', end_q='2024044')
```

### CPI 数据
```python
df = pro.cpi(start_date='20240101', end_date='20241231')
```

### PMI 数据
```python
df = pro.pmi(start_date='20240101', end_date='20241231')
```

### 利率数据
```python
# Shibor
df = pro.shibor(start_date='20241201', end_date='20241231')

# LPR
df = pro.lpr(start_date='20241201', end_date='20241231')
```

## 港股美股

### 港股数据
```python
# 港股列表
df = pro.hk_basic()

# 港股行情
df = pro.hk_daily(ts_code='00700.HK', start_date='20241201', end_date='20241231')
```

### 美股数据
```python
# 美股列表
df = pro.us_basic()

# 美股行情
df = pro.us_daily(ts_code='AAPL', start_date='20241201', end_date='20241231')
```

## 常见查询模式

### 按日期范围查询
```python
df = pro.daily(
    ts_code='000001.SZ',
    start_date='20240101',  # YYYYMMDD
    end_date='20241231'
)
```

### 按交易日查询
```python
df = pro.daily(trade_date='20241231')
```

### 获取最新数据
```python
# 先获取最近的交易日
import datetime
today = datetime.datetime.now().strftime('%Y%m%d')
df = pro.daily(trade_date=today)
```

## 数据处理技巧

### 数据清洗
```python
# 去除停牌数据
df = df[df['vol'] > 0]

# 排序
df = df.sort_values('trade_date')

# 重置索引
df = df.reset_index(drop=True)
```

### 数据保存
```python
# 保存到 CSV
df.to_csv('data.csv', index=False)

# 保存到 Excel
df.to_excel('data.xlsx', index=False)
```

## 错误处理

```python
import tushare as ts

try:
    pro = ts.pro_api('your_token')
    df = pro.daily(ts_code='000001.SZ', start_date='20241201', end_date='20241231')
    print(df.head())
except ts.errors.TushareException as e:
    print(f"Tushare API 错误: {e}")
except Exception as e:
    print(f"错误: {e}")
```

## 性能优化

### 批量获取
```python
# 一次获取多只股票
stock_codes = ['000001.SZ', '600000.SH', '000002.SZ']
df = pro.daily(ts_code=','.join(stock_codes), start_date='20241201', end_date='20241231')
```

### 控制请求频率
```python
import time

for stock in stock_codes:
    df = pro.daily(ts_code=stock, start_date='20241201', end_date='20241231')
    time.sleep(0.3)  # 避免超限
```

## 常用字段说明

### 日线行情字段
- `trade_date`: 交易日期
- `ts_code`: 股票代码
- `open`: 开盘价
- `high`: 最高价
- `low`: 最低价
- `close`: 收盘价
- `vol`: 成交量（手）
- `amount`: 成交额（千元）

### 财务指标字段
- `end_date`: 报告期
- `roe`: 净资产收益率
- `net_profit_margin`: 销售净利率
- `gross_margin`: 销售毛利率
- `debt_to_assets`: 资产负债率

## 更多接口

完整接口列表和详细说明请查看：
- [接口文档索引](docs/README.md)
- [Tushare 官方文档](https://tushare.pro/document/2)

### README.md

# Tushare Finance Skill

[![Version](https://img.shields.io/badge/version-2.0.6-blue.svg)](https://github.com/StanleyChanH/Tushare-Finance-Skill-for-Claude-Code)
[![License](https://img.shields.io/badge/license-Apache--2.0-green.svg)](LICENSE)
[![ClawHub](https://img.shields.io/badge/ClawHub-Available-purple.svg)](https://clawhub.com)

获取中国金融市场数据的 OpenClaw Skill，支持 **220+ 个 Tushare Pro 接口**。

## ✨ 特性

- 🚀 **开箱即用** - 一键安装，无需复杂配置
- 📊 **全面覆盖** - A股、港股、美股、基金、期货、债券
- 🔧 **多种方式** - Python API、命令行工具、批量导出
- 📈 **实时数据** - 支持股票行情、财务报表、宏观经济
- 🔄 **OpenClaw 集成** - 无缝集成到自动化工作流
- 📖 **完整文档** - 220+ 接口完整索引和使用示例

## 📥 安装

### 方法 1：通过 ClawHub（推荐）

```bash
clawhub install tushare-finance
```

### 方法 2：手动安装

```bash
git clone https://github.com/StanleyChanH/Tushare-Finance-Skill-for-Claude-Code.git
cd Tushare-Finance-Skill-for-Claude-Code
pip install -r requirements.txt
```

## 🔑 配置

### 获取 Tushare Token

1. 访问 [Tushare Pro](https://tushare.pro) 注册账号
2. 在个人中心获取 Token
3. 配置环境变量：

```bash
export TUSHARE_TOKEN="your_token_here"

# 或添加到 ~/.bashrc
echo 'export TUSHARE_TOKEN="your_token_here"' >> ~/.bashrc
source ~/.bashrc
```

## 🚀 快速开始

### Python API

```python
from scripts.api_client import TushareAPI

# 初始化客户端
api = TushareAPI()

# 查询股票日线行情
df = api.get_stock_daily("000001.SZ", "2024-01-01", "2024-12-31")
print(df.head())

# 查询公司基本信息
info = api.get_stock_info("000001.SZ")
print(info)

# 批量查询多只股票
stocks = ["000001.SZ", "000002.SZ", "600000.SH"]
data = api.batch_query(stocks, "2024-01-01", "2024-12-31")
```

### 命令行工具

```bash
# 查询单只股票
python scripts/quick_query.py --stock 000001.SZ --start 2024-01-01 --end 2024-12-31

# 批量查询
python scripts/quick_query.py --file stocks.txt --start 2024-01-01 --output result.csv

# 导出 Excel
python scripts/batch_export.py --stock 000001.SZ --start 2024-01-01 --end 2024-12-31 --format excel
```

## 📊 支持的数据类型

### 股票数据（39 个接口）

| 接口 | 说明 | 示例 |
|------|------|------|
| `daily` | 日线行情 | `api.get_stock_daily()` |
| `stock_basic` | 股票列表 | `api.get_stock_list()` |
| `fina_indicator` | 财务指标 | `api.get_financial_indicator()` |
| `income` | 利润表 | `api.get_income_statement()` |
| `balancesheet` | 资产负债表 | `api.get_balance_sheet()` |

### 指数数据（18 个接口）

| 接口 | 说明 | 示例 |
|------|------|------|
| `index_daily` | 指数日线 | `api.get_index_daily()` |
| `index_weight` | 指数成分 | `api.get_index_weight()` |
| `index_basic` | 指数列表 | `api.get_index_list()` |

### 基金数据（11 个接口）

| 接口 | 说明 | 示例 |
|------|------|------|
| `fund_nav` | 基金净值 | `api.get_fund_nav()` |
| `fund_basic` | 基金列表 | `api.get_fund_list()` |

### 期货数据（16 个接口）

| 接口 | 说明 | 示例 |
|------|------|------|
| `futures_daily` | 期货日线 | `api.get_futures_daily()` |

### 宏观数据（10 个接口）

| 接口 | 说明 | 示例 |
|------|------|------|
| `gdp` | GDP数据 | `api.get_gdp()` |
| `cpi` | CPI数据 | `api.get_cpi()` |
| `pmi` | PMI数据 | `api.get_pmi()` |

### 港股美股（23 个接口）

| 接口 | 说明 | 示例 |
|------|------|------|
| `hk_daily` | 港股日线 | `api.get_hk_daily()` |
| `us_daily` | 美股日线 | `api.get_us_daily()` |

**完整接口列表**：查看 [接口文档索引](reference/README.md)

## 📖 API 文档

### TushareAPI 类

#### `__init__(token=None)`

初始化 API 客户端

**参数**：
- `token` (str, optional): Tushare Token，默认从环境变量读取

#### `get_stock_daily(ts_code, start_date, end_date)`

查询股票日线行情

**参数**：
- `ts_code` (str): 股票代码（如 "000001.SZ"）
- `start_date` (str): 开始日期（如 "2024-01-01"）
- `end_date` (str): 结束日期（如 "2024-12-31"）

**返回**：
- `pd.DataFrame`: 日线数据

**示例**：
```python
df = api.get_stock_daily("000001.SZ", "2024-01-01", "2024-12-31")
```

#### `batch_query(ts_codes, start_date, end_date)`

批量查询多只股票

**参数**：
- `ts_codes` (list): 股票代码列表
- `start_date` (str): 开始日期
- `end_date` (str): 结束日期

**返回**：
- `dict`: {股票代码: DataFrame}

**示例**：
```python
stocks = ["000001.SZ", "000002.SZ", "600000.SH"]
data = api.batch_query(stocks, "2024-01-01", "2024-12-31")
```

**更多 API 请参考**：[docs/api_reference.md](docs/api_reference.md)

## 🔧 使用示例

### 示例 1：股票数据分析

```python
from scripts.api_client import TushareAPI

api = TushareAPI()

# 查询股票数据
df = api.get_stock_daily("000001.SZ", "2024-01-01", "2024-12-31")

# 计算收益率
df['return'] = df['close'].pct_change()
df['cum_return'] = (1 + df['return']).cumprod()

print(df[['trade_date', 'close', 'return', 'cum_return']].tail())
```

### 示例 2：批量导出

```python
from scripts.api_client import TushareAPI

api = TushareAPI()

# 批量查询沪深300成分
stocks = api.get_index_weight("000300.SH", "2024-12-31")
stock_codes = stocks['con_code'].tolist()

# 批量获取数据
for code in stock_codes[:10]:  # 前10只
    df = api.get_stock_daily(code, "2024-01-01", "2024-12-31")
    df.to_csv(f"./data/{code}.csv", index=False)
```

### 示例 3：财务分析

```python
# 查询财务指标
fina = api.get_financial_indicator("000001.SZ", "2024-01-01", "2024-12-31")

# 筛选关键指标
key_metrics = ['roe', 'roa', 'debt_to_assets', 'current_ratio']
print(fina[['ts_code', 'end_date'] + key_metrics].head())
```

**更多示例**：[docs/examples.md](docs/examples.md)

## ⚙️ 配置选项

### 环境变量

```bash
# Tushare Token（必需）
export TUSHARE_TOKEN="your_token_here"

# 数据缓存（可选）
export TUSHARE_CACHE_DIR="~/.tushare_cache"

# 日志级别（可选）
export TUSHARE_LOG_LEVEL="INFO"
```

### 配置文件

编辑 `config/config.yaml`：

```yaml
api:
  # Token（优先级低于环境变量）
  token: "your_token_here"

  # 请求超时（秒）
  timeout: 30

  # 重试次数
  retry: 3

cache:
  # 是否启用缓存
  enabled: true

  # 缓存目录
  dir: ~/.tushare_cache

  # 缓存有效期（秒）
  ttl: 3600

logging:
  # 日志级别
  level: INFO

  # 日志文件
  file: logs/tushare.log
```

## 🧪 测试

```bash
# 运行所有测试
python -m pytest tests/

# 运行特定测试
python -m pytest tests/test_api.py

# 查看测试覆盖率
python -m pytest --cov=scripts tests/
```

## 🤝 贡献

欢迎贡献代码、报告问题或提出建议！

### 开发环境

```bash
git clone https://github.com/StanleyChanH/Tushare-Finance-Skill-for-Claude-Code.git
cd Tushare-Finance-Skill-for-Claude-Code
pip install -r requirements.txt
pip install -r requirements-dev.txt
python -m pytest tests/
```

## 📄 许可证

Apache License 2.0

## 🙏 致谢

- [Tushare Pro](https://tushare.pro) - 提供高质量金融数据 API
- [OpenClaw](https://github.com/openclaw/openclaw) - OpenClaw 框架

## 📚 相关资源

- **GitHub**：https://github.com/StanleyChanH/Tushare-Finance-Skill-for-Claude-Code
- **ClawHub**：https://clawhub.com/skill/tushare-finance
- **Tushare 文档**：https://tushare.pro/document/2
- **OpenClaw 文档**：https://docs.openclaw.ai

## 📊 更新日志

### v2.0.0 (2026-02-14)
- ✨ 添加完整的 Python API 客户端
- ✨ 添加命令行工具
- ✨ 添加批量导出功能
- 📖 完善 API 文档和使用示例
- 🧪 添加自动化测试
- 🔄 配置 GitHub Actions 自动发布

### v1.0.0 (2026-01-10)
- 🎉 初始版本发布
- 📊 支持 220+ Tushare Pro 接口

### reference/README.md

# Tushare API 接口文档索引

本文档由自动化脚本从[Tushare官方文档系统](https://tushare.pro/document/2)提取。

## 文档说明

- **总计**: 共提取 **220** 个接口文档
- **格式**: 所有文档均为Markdown格式
- **位置**: `skills/tushare-finance/reference/`
- **更新**: 自动化提取，保持与官方文档同步
- **作者**: [StanleyChanH](https://github.com/StanleyChanH)

## ETF专题

**数量**: 7 个接口

| 序号 | 接口名称 | 文档ID | 文档路径 |
|------|---------|--------|----------|
| 1 | ETF份额规模 | 408 | [接口文档/ETF份额规模.md](接口文档/ETF份额规模.md) |
| 2 | ETF分钟行情 | 387 | [接口文档/ETF分钟行情.md](接口文档/ETF分钟行情.md) |
| 3 | ETF基准指数 | 386 | [接口文档/ETF基准指数.md](接口文档/ETF基准指数.md) |
| 4 | ETF基本信息 | 385 | [接口文档/ETF基本信息.md](接口文档/ETF基本信息.md) |
| 5 | ETF复权因子 | 199 | [接口文档/ETF复权因子.md](接口文档/ETF复权因子.md) |
| 6 | ETF实时日线 | 400 | [接口文档/ETF实时日线.md](接口文档/ETF实时日线.md) |
| 7 | ETF日线行情 | 127 | [接口文档/ETF日线行情.md](接口文档/ETF日线行情.md) |

## 债券专题

**数量**: 16 个接口

| 序号 | 接口名称 | 文档ID | 文档路径 |
|------|---------|--------|----------|
| 1 | 可转债发行 | 186 | [接口文档/可转债发行.md](接口文档/可转债发行.md) |
| 2 | 可转债基础信息 | 185 | [接口文档/可转债基础信息.md](接口文档/可转债基础信息.md) |
| 3 | 可转债技术面因子(专业版) | 392 | [接口文档/可转债技术面因子(专业版).md](接口文档/可转债技术面因子(专业版).md) |
| 4 | 可转债票面利率 | 305 | [接口文档/可转债票面利率.md](接口文档/可转债票面利率.md) |
| 5 | 可转债行情 | 187 | [接口文档/可转债行情.md](接口文档/可转债行情.md) |
| 6 | 可转债赎回信息 | 269 | [接口文档/可转债赎回信息.md](接口文档/可转债赎回信息.md) |
| 7 | 可转债转股价变动 | 246 | [接口文档/可转债转股价变动.md](接口文档/可转债转股价变动.md) |
| 8 | 可转债转股结果 | 247 | [接口文档/可转债转股结果.md](接口文档/可转债转股结果.md) |
| 9 | 国债实际收益率曲线利率 | 220 | [接口文档/国债实际收益率曲线利率.md](接口文档/国债实际收益率曲线利率.md) |
| 10 | 国债收益率曲线 | 201 | [接口文档/国债收益率曲线.md](接口文档/国债收益率曲线.md) |
| 11 | 国债收益率曲线利率 | 219 | [接口文档/国债收益率曲线利率.md](接口文档/国债收益率曲线利率.md) |
| 12 | 国债长期利率 | 222 | [接口文档/国债长期利率.md](接口文档/国债长期利率.md) |
| 13 | 国债长期利率平均值 | 223 | [接口文档/国债长期利率平均值.md](接口文档/国债长期利率平均值.md) |
| 14 | 柜台流通式债券报价 | 322 | [接口文档/柜台流通式债券报价.md](接口文档/柜台流通式债券报价.md) |
| 15 | 柜台流通式债券最优报价 | 323 | [接口文档/柜台流通式债券最优报价.md](接口文档/柜台流通式债券最优报价.md) |
| 16 | 短期国债利率 | 221 | [接口文档/短期国债利率.md](接口文档/短期国债利率.md) |

## 公募基金

**数量**: 11 个接口

| 序号 | 接口名称 | 文档ID | 文档路径 |
|------|---------|--------|----------|
| 1 | 各渠道公募基金销售保有规模占比 | 265 | [接口文档/各渠道公募基金销售保有规模占比.md](接口文档/各渠道公募基金销售保有规模占比.md) |
| 2 | 基金净值 | 119 | [接口文档/基金净值.md](接口文档/基金净值.md) |
| 3 | 基金分红 | 120 | [接口文档/基金分红.md](接口文档/基金分红.md) |
| 4 | 基金列表 | 19 | [接口文档/基金列表.md](接口文档/基金列表.md) |
| 5 | 基金技术面因子(专业版) | 359 | [接口文档/基金技术面因子(专业版).md](接口文档/基金技术面因子(专业版).md) |
| 6 | 基金持仓 | 121 | [接口文档/基金持仓.md](接口文档/基金持仓.md) |
| 7 | 基金管理人 | 118 | [接口文档/基金管理人.md](接口文档/基金管理人.md) |
| 8 | 基金经理 | 208 | [接口文档/基金经理.md](接口文档/基金经理.md) |
| 9 | 基金规模 | 207 | [接口文档/基金规模.md](接口文档/基金规模.md) |
| 10 | 基金销售行业数据 | 264 | [接口文档/基金销售行业数据.md](接口文档/基金销售行业数据.md) |
| 11 | 销售机构公募基金销售保有规模 | 266 | [接口文档/销售机构公募基金销售保有规模.md](接口文档/销售机构公募基金销售保有规模.md) |

## 其他

**数量**: 67 个接口

| 序号 | 接口名称 | 文档ID | 文档路径 |
|------|---------|--------|----------|
| 1 | 上市公司基本信息 | 112 | [接口文档/上市公司基本信息.md](接口文档/上市公司基本信息.md) |
| 2 | 上市公司管理层 | 193 | [接口文档/上市公司管理层.md](接口文档/上市公司管理层.md) |
| 3 | 业绩快报 | 46 | [接口文档/业绩快报.md](接口文档/业绩快报.md) |
| 4 | 业绩预告 | 45 | [接口文档/业绩预告.md](接口文档/业绩预告.md) |
| 5 | 东方财富App热榜 | 321 | [接口文档/东方财富App热榜.md](接口文档/东方财富App热榜.md) |
| 6 | 东方财富概念成分 | 363 | [接口文档/东方财富概念成分.md](接口文档/东方财富概念成分.md) |
| 7 | 东方财富概念板块 | 362 | [接口文档/东方财富概念板块.md](接口文档/东方财富概念板块.md) |
| 8 | 中央结算系统持股明细 | 274 | [接口文档/中央结算系统持股明细.md](接口文档/中央结算系统持股明细.md) |
| 9 | 中央结算系统持股统计 | 295 | [接口文档/中央结算系统持股统计.md](接口文档/中央结算系统持股统计.md) |
| 10 | 主营业务构成 | 81 | [接口文档/主营业务构成.md](接口文档/主营业务构成.md) |
| 11 | 交易日历 | 26 | [接口文档/交易日历.md](接口文档/交易日历.md) |
| 12 | 交易日历 | 137 | [接口文档/交易日历.md](接口文档/交易日历.md) |
| 13 | 做市借券交易汇总(停) | 334 | [接口文档/做市借券交易汇总(停).md](接口文档/做市借券交易汇总(停).md) |
| 14 | 全球财经事件 | 233 | [接口文档/全球财经事件.md](接口文档/全球财经事件.md) |
| 15 | 分红送股数据 | 103 | [接口文档/分红送股数据.md](接口文档/分红送股数据.md) |
| 16 | 利润表 | 33 | [接口文档/利润表.md](接口文档/利润表.md) |
| 17 | 券商盈利预测数据 | 292 | [接口文档/券商盈利预测数据.md](接口文档/券商盈利预测数据.md) |
| 18 | 北交所新旧代码对照 | 375 | [接口文档/北交所新旧代码对照.md](接口文档/北交所新旧代码对照.md) |
| 19 | 历史Tick行情 | 314 | [接口文档/历史Tick行情.md](接口文档/历史Tick行情.md) |
| 20 | 历史分钟 | 370 | [接口文档/历史分钟.md](接口文档/历史分钟.md) |
| 21 | 历史分钟行情 | 313 | [接口文档/历史分钟行情.md](接口文档/历史分钟行情.md) |
| 22 | 历史日线 | 27 | [接口文档/历史日线.md](接口文档/历史日线.md) |
| 23 | 合约信息 | 135 | [接口文档/合约信息.md](接口文档/合约信息.md) |
| 24 | 同花顺App热榜数 | 320 | [接口文档/同花顺App热榜数.md](接口文档/同花顺App热榜数.md) |
| 25 | 同花顺涨跌停榜单 | 355 | [接口文档/同花顺涨跌停榜单.md](接口文档/同花顺涨跌停榜单.md) |
| 26 | 同花顺行业概念成分 | 261 | [接口文档/同花顺行业概念成分.md](接口文档/同花顺行业概念成分.md) |
| 27 | 同花顺行业概念板块 | 259 | [接口文档/同花顺行业概念板块.md](接口文档/同花顺行业概念板块.md) |
| 28 | 周/月线复权行情(每日更新) | 365 | [接口文档/周_月线复权行情(每日更新).md](接口文档/周_月线复权行情(每日更新).md) |
| 29 | 周/月线行情(每日更新) | 336 | [接口文档/周_月线行情(每日更新).md](接口文档/周_月线行情(每日更新).md) |
| 30 | 周线行情 | 144 | [接口文档/周线行情.md](接口文档/周线行情.md) |
| 31 | 备用行情 | 255 | [接口文档/备用行情.md](接口文档/备用行情.md) |
| 32 | 复权因子 | 28 | [接口文档/复权因子.md](接口文档/复权因子.md) |
| 33 | 复权行情 | 146 | [接口文档/复权行情.md](接口文档/复权行情.md) |
| 34 | 实时Tick(爬虫) | 315 | [接口文档/实时Tick(爬虫).md](接口文档/实时Tick(爬虫).md) |
| 35 | 实时分钟 | 374 | [接口文档/实时分钟.md](接口文档/实时分钟.md) |
| 36 | 实时分钟行情 | 340 | [接口文档/实时分钟行情.md](接口文档/实时分钟行情.md) |
| 37 | 实时成交(爬虫) | 316 | [接口文档/实时成交(爬虫).md](接口文档/实时成交(爬虫).md) |
| 38 | 实时排名(爬虫) | 317 | [接口文档/实时排名(爬虫).md](接口文档/实时排名(爬虫).md) |
| 39 | 实时日线 | 372 | [接口文档/实时日线.md](接口文档/实时日线.md) |
| 40 | 市场游资最全名录 | 311 | [接口文档/市场游资最全名录.md](接口文档/市场游资最全名录.md) |
| 41 | 开盘竞价成交(当日) | 369 | [接口文档/开盘竞价成交(当日).md](接口文档/开盘竞价成交(当日).md) |
| 42 | 日线行情 | 138 | [接口文档/日线行情.md](接口文档/日线行情.md) |
| 43 | 月线行情 | 145 | [接口文档/月线行情.md](接口文档/月线行情.md) |
| 44 | 榜单数据(开盘啦) | 347 | [接口文档/榜单数据(开盘啦).md](接口文档/榜单数据(开盘啦).md) |
| 45 | 每日停复牌信息 | 214 | [接口文档/每日停复牌信息.md](接口文档/每日停复牌信息.md) |
| 46 | 每日指标 | 32 | [接口文档/每日指标.md](接口文档/每日指标.md) |
| 47 | 每日涨跌停价格 | 183 | [接口文档/每日涨跌停价格.md](接口文档/每日涨跌停价格.md) |
| 48 | 每日结算参数 | 141 | [接口文档/每日结算参数.md](接口文档/每日结算参数.md) |
| 49 | 每日股本(盘前) | 329 | [接口文档/每日股本(盘前).md](接口文档/每日股本(盘前).md) |
| 50 | 沪深市场每日交易统计 | 215 | [接口文档/沪深市场每日交易统计.md](接口文档/沪深市场每日交易统计.md) |
| 51 | 沪深股通十大成交股 | 48 | [接口文档/沪深股通十大成交股.md](接口文档/沪深股通十大成交股.md) |
| 52 | 沪深股通持股明细 | 188 | [接口文档/沪深股通持股明细.md](接口文档/沪深股通持股明细.md) |
| 53 | 涨停最强板块统计 | 357 | [接口文档/涨停最强板块统计.md](接口文档/涨停最强板块统计.md) |
| 54 | 涨跌停和炸板数据 | 298 | [接口文档/涨跌停和炸板数据.md](接口文档/涨跌停和炸板数据.md) |
| 55 | 深圳市场每日交易情况 | 268 | [接口文档/深圳市场每日交易情况.md](接口文档/深圳市场每日交易情况.md) |
| 56 | 游资交易每日明细 | 312 | [接口文档/游资交易每日明细.md](接口文档/游资交易每日明细.md) |
| 57 | 现金流量表 | 44 | [接口文档/现金流量表.md](接口文档/现金流量表.md) |
| 58 | 管理层薪酬和持股 | 194 | [接口文档/管理层薪酬和持股.md](接口文档/管理层薪酬和持股.md) |
| 59 | 财务审计意见 | 80 | [接口文档/财务审计意见.md](接口文档/财务审计意见.md) |
| 60 | 财务指标数据 | 79 | [接口文档/财务指标数据.md](接口文档/财务指标数据.md) |
| 61 | 财报披露日期表 | 162 | [接口文档/财报披露日期表.md](接口文档/财报披露日期表.md) |
| 62 | 资产负债表 | 36 | [接口文档/资产负债表.md](接口文档/资产负债表.md) |
| 63 | 通用行情接口 | 109 | [接口文档/通用行情接口.md](接口文档/通用行情接口.md) |
| 64 | 通达信板块信息 | 376 | [接口文档/通达信板块信息.md](接口文档/通达信板块信息.md) |
| 65 | 通达信板块成分 | 377 | [接口文档/通达信板块成分.md](接口文档/通达信板块成分.md) |
| 66 | 通达信板块行情 | 378 | [接口文档/通达信板块行情.md](接口文档/通达信板块行情.md) |
| 67 | 题材成分(开盘啦) | 351 | [接口文档/题材成分(开盘啦).md](接口文档/题材成分(开盘啦).md) |
| 68 | 题材数据(开盘啦) | 350 | [接口文档/题材数据(开盘啦).md](接口文档/题材数据(开盘啦).md) |

## 外汇数据

**数量**: 2 个接口

| 序号 | 接口名称 | 文档ID | 文档路径 |
|------|---------|--------|----------|
| 1 | 外汇基础信息(海外) | 178 | [接口文档/外汇基础信息(海外).md](接口文档/外汇基础信息(海外).md) |
| 2 | 外汇日线行情 | 179 | [接口文档/外汇日线行情.md](接口文档/外汇日线行情.md) |

## 大模型语料

**数量**: 7 个接口

| 序号 | 接口名称 | 文档ID | 文档路径 |
|------|---------|--------|----------|
| 1 | 上市公司公告 | 176 | [接口文档/上市公司公告.md](接口文档/上市公司公告.md) |
| 2 | 上证e互动问答 | 366 | [接口文档/上证e互动问答.md](接口文档/上证e互动问答.md) |
| 3 | 国家政策库 | 406 | [接口文档/国家政策库.md](接口文档/国家政策库.md) |
| 4 | 新闻快讯(短讯) | 143 | [接口文档/新闻快讯(短讯).md](接口文档/新闻快讯(短讯).md) |
| 5 | 新闻联播文字稿 | 154 | [接口文档/新闻联播文字稿.md](接口文档/新闻联播文字稿.md) |
| 6 | 新闻通讯(长篇) | 195 | [接口文档/新闻通讯(长篇).md](接口文档/新闻通讯(长篇).md) |
| 7 | 深证易互动问答 | 367 | [接口文档/深证易互动问答.md](接口文档/深证易互动问答.md) |

## 宏观经济

**数量**: 10 个接口

| 序号 | 接口名称 | 文档ID | 文档路径 |
|------|---------|--------|----------|
| 1 | Hibor利率 | 153 | [接口文档/Hibor利率.md](接口文档/Hibor利率.md) |
| 2 | LPR贷款基础利率 | 151 | [接口文档/LPR贷款基础利率.md](接口文档/LPR贷款基础利率.md) |
| 3 | Libor利率 | 152 | [接口文档/Libor利率.md](接口文档/Libor利率.md) |
| 4 | Shibor利率 | 149 | [接口文档/Shibor利率.md](接口文档/Shibor利率.md) |
| 5 | Shibor报价数据 | 150 | [接口文档/Shibor报价数据.md](接口文档/Shibor报价数据.md) |
| 6 | 国内生产总值(GDP) | 227 | [接口文档/国内生产总值(GDP).md](接口文档/国内生产总值(GDP).md) |
| 7 | 广州民间借贷利率 | 174 | [接口文档/广州民间借贷利率.md](接口文档/广州民间借贷利率.md) |
| 8 | 温州民间借贷利率 | 173 | [接口文档/温州民间借贷利率.md](接口文档/温州民间借贷利率.md) |
| 9 | 社融增量(月度) | 310 | [接口文档/社融增量(月度).md](接口文档/社融增量(月度).md) |
| 10 | 货币供应量(月) | 242 | [接口文档/货币供应量(月).md](接口文档/货币供应量(月).md) |

## 指数专题

**数量**: 18 个接口

| 序号 | 接口名称 | 文档ID | 文档路径 |
|------|---------|--------|----------|
| 1 | 东财概念和行业指数行情 | 382 | [接口文档/东财概念和行业指数行情.md](接口文档/东财概念和行业指数行情.md) |
| 2 | 中信行业成分 | 373 | [接口文档/中信行业成分.md](接口文档/中信行业成分.md) |
| 3 | 中信行业指数日行情 | 308 | [接口文档/中信行业指数日行情.md](接口文档/中信行业指数日行情.md) |
| 4 | 南华期货指数行情 | 155 | [接口文档/南华期货指数行情.md](接口文档/南华期货指数行情.md) |
| 5 | 同花顺概念和行业指数行情 | 260 | [接口文档/同花顺概念和行业指数行情.md](接口文档/同花顺概念和行业指数行情.md) |
| 6 | 国际主要指数 | 211 | [接口文档/国际主要指数.md](接口文档/国际主要指数.md) |
| 7 | 大盘指数每日指标 | 128 | [接口文档/大盘指数每日指标.md](接口文档/大盘指数每日指标.md) |
| 8 | 指数周线行情 | 171 | [接口文档/指数周线行情.md](接口文档/指数周线行情.md) |
| 9 | 指数基本信息 | 94 | [接口文档/指数基本信息.md](接口文档/指数基本信息.md) |
| 10 | 指数实时日线 | 403 | [接口文档/指数实时日线.md](接口文档/指数实时日线.md) |
| 11 | 指数成分和权重 | 96 | [接口文档/指数成分和权重.md](接口文档/指数成分和权重.md) |
| 12 | 指数技术面因子(专业版) | 358 | [接口文档/指数技术面因子(专业版).md](接口文档/指数技术面因子(专业版).md) |
| 13 | 指数日线行情 | 95 | [接口文档/指数日线行情.md](接口文档/指数日线行情.md) |
| 14 | 指数月线行情 | 172 | [接口文档/指数月线行情.md](接口文档/指数月线行情.md) |
| 15 | 申万行业分类 | 181 | [接口文档/申万行业分类.md](接口文档/申万行业分类.md) |
| 16 | 申万行业成分(分级) | 335 | [接口文档/申万行业成分(分级).md](接口文档/申万行业成分(分级).md) |
| 17 | 申万行业指数日行情 | 327 | [接口文档/申万行业指数日行情.md](接口文档/申万行业指数日行情.md) |
| 18 | 采购经理指数(PMI) | 325 | [接口文档/采购经理指数(PMI).md](接口文档/采购经理指数(PMI).md) |

## 期权数据

**数量**: 3 个接口

| 序号 | 接口名称 | 文档ID | 文档路径 |
|------|---------|--------|----------|
| 1 | 期权分钟行情 | 341 | [接口文档/期权分钟行情.md](接口文档/期权分钟行情.md) |
| 2 | 期权合约信息 | 158 | [接口文档/期权合约信息.md](接口文档/期权合约信息.md) |
| 3 | 期权日线行情 | 159 | [接口文档/期权日线行情.md](接口文档/期权日线行情.md) |

## 期货数据

**数量**: 6 个接口

| 序号 | 接口名称 | 文档ID | 文档路径 |
|------|---------|--------|----------|
| 1 | 仓单日报 | 140 | [接口文档/仓单日报.md](接口文档/仓单日报.md) |
| 2 | 期货主力与连续合约 | 189 | [接口文档/期货主力与连续合约.md](接口文档/期货主力与连续合约.md) |
| 3 | 期货主要品种交易周报 | 216 | [接口文档/期货主要品种交易周报.md](接口文档/期货主要品种交易周报.md) |
| 4 | 期货合约涨跌停价格 | 368 | [接口文档/期货合约涨跌停价格.md](接口文档/期货合约涨跌停价格.md) |
| 5 | 期货周/月线行情(每日更新) | 337 | [接口文档/期货周_月线行情(每日更新).md](接口文档/期货周_月线行情(每日更新).md) |
| 6 | 每日持仓排名 | 139 | [接口文档/每日持仓排名.md](接口文档/每日持仓排名.md) |

## 港股数据

**数量**: 14 个接口

| 序号 | 接口名称 | 文档ID | 文档路径 |
|------|---------|--------|----------|
| 1 | 港股交易日历 | 250 | [接口文档/港股交易日历.md](接口文档/港股交易日历.md) |
| 2 | 港股分钟行情 | 304 | [接口文档/港股分钟行情.md](接口文档/港股分钟行情.md) |
| 3 | 港股利润表 | 389 | [接口文档/港股利润表.md](接口文档/港股利润表.md) |
| 4 | 港股基础信息 | 191 | [接口文档/港股基础信息.md](接口文档/港股基础信息.md) |
| 5 | 港股复权因子 | 401 | [接口文档/港股复权因子.md](接口文档/港股复权因子.md) |
| 6 | 港股复权行情 | 339 | [接口文档/港股复权行情.md](接口文档/港股复权行情.md) |
| 7 | 港股实时日线 | 383 | [接口文档/港股实时日线.md](接口文档/港股实时日线.md) |
| 8 | 港股日线行情 | 192 | [接口文档/港股日线行情.md](接口文档/港股日线行情.md) |
| 9 | 港股现金流量表 | 391 | [接口文档/港股现金流量表.md](接口文档/港股现金流量表.md) |
| 10 | 港股财务指标数据 | 388 | [接口文档/港股财务指标数据.md](接口文档/港股财务指标数据.md) |
| 11 | 港股资产负债表 | 390 | [接口文档/港股资产负债表.md](接口文档/港股资产负债表.md) |
| 12 | 港股通十大成交股 | 49 | [接口文档/港股通十大成交股.md](接口文档/港股通十大成交股.md) |
| 13 | 港股通每日成交统计 | 196 | [接口文档/港股通每日成交统计.md](接口文档/港股通每日成交统计.md) |
| 14 | 港股通每月成交统计 | 197 | [接口文档/港股通每月成交统计.md](接口文档/港股通每月成交统计.md) |

## 现货数据

**数量**: 2 个接口

| 序号 | 接口名称 | 文档ID | 文档路径 |
|------|---------|--------|----------|
| 1 | 上海黄金基础信息 | 284 | [接口文档/上海黄金基础信息.md](接口文档/上海黄金基础信息.md) |
| 2 | 上海黄金现货日行情 | 285 | [接口文档/上海黄金现货日行情.md](接口文档/上海黄金现货日行情.md) |

## 美股数据

**数量**: 9 个接口

| 序号 | 接口名称 | 文档ID | 文档路径 |
|------|---------|--------|----------|
| 1 | 美股交易日历 | 253 | [接口文档/美股交易日历.md](接口文档/美股交易日历.md) |
| 2 | 美股利润表 | 394 | [接口文档/美股利润表.md](接口文档/美股利润表.md) |
| 3 | 美股基础信息 | 252 | [接口文档/美股基础信息.md](接口文档/美股基础信息.md) |
| 4 | 美股复权因子 | 402 | [接口文档/美股复权因子.md](接口文档/美股复权因子.md) |
| 5 | 美股复权行情 | 338 | [接口文档/美股复权行情.md](接口文档/美股复权行情.md) |
| 6 | 美股日线行情 | 254 | [接口文档/美股日线行情.md](接口文档/美股日线行情.md) |
| 7 | 美股现金流量表 | 396 | [接口文档/美股现金流量表.md](接口文档/美股现金流量表.md) |
| 8 | 美股财务指标数据 | 393 | [接口文档/美股财务指标数据.md](接口文档/美股财务指标数据.md) |
| 9 | 美股资产负债表 | 395 | [接口文档/美股资产负债表.md](接口文档/美股资产负债表.md) |

## 股票数据

**数量**: 39 个接口

| 序号 | 接口名称 | 文档ID | 文档路径 |
|------|---------|--------|----------|
| 1 | AH股比价 | 399 | [接口文档/AH股比价.md](接口文档/AH股比价.md) |
| 2 | IPO新股上市 | 123 | [接口文档/IPO新股上市.md](接口文档/IPO新股上市.md) |
| 3 | ST股票列表 | 397 | [接口文档/ST股票列表.md](接口文档/ST股票列表.md) |
| 4 | 债券回购日行情 | 256 | [接口文档/债券回购日行情.md](接口文档/债券回购日行情.md) |
| 5 | 券商月度金股 | 267 | [接口文档/券商月度金股.md](接口文档/券商月度金股.md) |
| 6 | 前十大流通股东 | 62 | [接口文档/前十大流通股东.md](接口文档/前十大流通股东.md) |
| 7 | 前十大股东 | 61 | [接口文档/前十大股东.md](接口文档/前十大股东.md) |
| 8 | 大宗交易 | 161 | [接口文档/大宗交易.md](接口文档/大宗交易.md) |
| 9 | 大宗交易 | 271 | [接口文档/大宗交易.md](接口文档/大宗交易.md) |
| 10 | 大宗交易明细 | 272 | [接口文档/大宗交易明细.md](接口文档/大宗交易明细.md) |
| 11 | 机构调研数据 | 275 | [接口文档/机构调研数据.md](接口文档/机构调研数据.md) |
| 12 | 每日筹码分布 | 294 | [接口文档/每日筹码分布.md](接口文档/每日筹码分布.md) |
| 13 | 每日筹码及胜率 | 293 | [接口文档/每日筹码及胜率.md](接口文档/每日筹码及胜率.md) |
| 14 | 沪深港通股票列表 | 398 | [接口文档/沪深港通股票列表.md](接口文档/沪深港通股票列表.md) |
| 15 | 涨停股票连板天梯 | 356 | [接口文档/涨停股票连板天梯.md](接口文档/涨停股票连板天梯.md) |
| 16 | 神奇九转指标 | 364 | [接口文档/神奇九转指标.md](接口文档/神奇九转指标.md) |
| 17 | 股东人数 | 166 | [接口文档/股东人数.md](接口文档/股东人数.md) |
| 18 | 股东增减持 | 175 | [接口文档/股东增减持.md](接口文档/股东增减持.md) |
| 19 | 股权质押明细数据 | 111 | [接口文档/股权质押明细数据.md](接口文档/股权质押明细数据.md) |
| 20 | 股权质押统计数据 | 110 | [接口文档/股权质押统计数据.md](接口文档/股权质押统计数据.md) |
| 21 | 股票列表 | 25 | [接口文档/股票列表.md](接口文档/股票列表.md) |
| 22 | 股票历史列表 | 262 | [接口文档/股票历史列表.md](接口文档/股票历史列表.md) |
| 23 | 股票回购 | 124 | [接口文档/股票回购.md](接口文档/股票回购.md) |
| 24 | 股票开户数据(停) | 164 | [接口文档/股票开户数据(停).md](接口文档/股票开户数据(停).md) |
| 25 | 股票开户数据(旧) | 165 | [接口文档/股票开户数据(旧).md](接口文档/股票开户数据(旧).md) |
| 26 | 股票开盘集合竞价数据 | 353 | [接口文档/股票开盘集合竞价数据.md](接口文档/股票开盘集合竞价数据.md) |
| 27 | 股票技术面因子 | 296 | [接口文档/股票技术面因子.md](接口文档/股票技术面因子.md) |
| 28 | 股票技术面因子(专业版) | 328 | [接口文档/股票技术面因子(专业版).md](接口文档/股票技术面因子(专业版).md) |
| 29 | 股票收盘集合竞价数据 | 354 | [接口文档/股票收盘集合竞价数据.md](接口文档/股票收盘集合竞价数据.md) |
| 30 | 股票曾用名 | 100 | [接口文档/股票曾用名.md](接口文档/股票曾用名.md) |
| 31 | 融资融券交易明细 | 59 | [接口文档/融资融券交易明细.md](接口文档/融资融券交易明细.md) |
| 32 | 融资融券交易汇总 | 58 | [接口文档/融资融券交易汇总.md](接口文档/融资融券交易汇总.md) |
| 33 | 融资融券标的(盘前) | 326 | [接口文档/融资融券标的(盘前).md](接口文档/融资融券标的(盘前).md) |
| 34 | 转融券交易明细(停) | 333 | [接口文档/转融券交易明细(停).md](接口文档/转融券交易明细(停).md) |
| 35 | 转融券交易汇总(停) | 332 | [接口文档/转融券交易汇总(停).md](接口文档/转融券交易汇总(停).md) |
| 36 | 转融资交易汇总 | 331 | [接口文档/转融资交易汇总.md](接口文档/转融资交易汇总.md) |
| 37 | 限售股解禁 | 160 | [接口文档/限售股解禁.md](接口文档/限售股解禁.md) |
| 38 | 龙虎榜机构交易单 | 107 | [接口文档/龙虎榜机构交易单.md](接口文档/龙虎榜机构交易单.md) |
| 39 | 龙虎榜每日统计单 | 106 | [接口文档/龙虎榜每日统计单.md](接口文档/龙虎榜每日统计单.md) |

## 行业经济

**数量**: 8 个接口

| 序号 | 接口名称 | 文档ID | 文档路径 |
|------|---------|--------|----------|
| 1 | 全国电影剧本备案数据 | 156 | [接口文档/全国电影剧本备案数据.md](接口文档/全国电影剧本备案数据.md) |
| 2 | 全国电视剧备案公示数据 | 180 | [接口文档/全国电视剧备案公示数据.md](接口文档/全国电视剧备案公示数据.md) |
| 3 | 台湾电子产业月营收 | 88 | [接口文档/台湾电子产业月营收.md](接口文档/台湾电子产业月营收.md) |
| 4 | 台湾电子产业月营收明细 | 87 | [接口文档/台湾电子产业月营收明细.md](接口文档/台湾电子产业月营收明细.md) |
| 5 | 影院日度票房 | 116 | [接口文档/影院日度票房.md](接口文档/影院日度票房.md) |
| 6 | 电影周度票房 | 114 | [接口文档/电影周度票房.md](接口文档/电影周度票房.md) |
| 7 | 电影日度票房 | 115 | [接口文档/电影日度票房.md](接口文档/电影日度票房.md) |
| 8 | 电影月度票房 | 113 | [接口文档/电影月度票房.md](接口文档/电影月度票房.md) |

---

## 分类统计

| 分类 | 接口数量 |
|------|---------|
| ETF专题 | 7 |
| 债券专题 | 16 |
| 公募基金 | 11 |
| 其他 | 67 |
| 外汇数据 | 2 |
| 大模型语料 | 7 |
| 宏观经济 | 10 |
| 指数专题 | 18 |
| 期权数据 | 3 |
| 期货数据 | 6 |
| 港股数据 | 14 |
| 现货数据 | 2 |
| 美股数据 | 9 |
| 股票数据 | 39 |
| 行业经济 | 8 |
| **合计** | **220** |


### reference/接口文档/AH股比价.md

# AH股比价

**文档ID**: 399
**原始链接**: https://tushare.pro/document/2?doc_id=399

---

## AH股比价

接口：stk_ah_comparison，可以通过数据工具调试和查看数据。描述：AH股比价数据，可根据交易日期获取历史权限：5000积分起提示：每天盘后17:00更新，单次请求最大返回1000行数据，可循环提取,本接口数据从20250812开始，由于历史不好补充，只能累积

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>hk_code</td>
<td>str</td>
<td>N</td>
<td>港股股票代码（xxxxx.HK)</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>A股票代码(xxxxxx.SH/SZ/BJ)</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（格式：YYYYMMDD下同）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>hk_code</td>
<td>str</td>
<td>Y</td>
<td>港股股票代码</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>A股股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>hk_name</td>
<td>str</td>
<td>Y</td>
<td>港股股票名称</td>
</tr>
<tr>
<td>hk_pct_chg</td>
<td>float</td>
<td>Y</td>
<td>港股股票涨跌幅</td>
</tr>
<tr>
<td>hk_close</td>
<td>float</td>
<td>Y</td>
<td>港股股票收盘价</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>A股股票名称</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>A股股票收盘价</td>
</tr>
<tr>
<td>pct_chg</td>
<td>float</td>
<td>Y</td>
<td>A股股票涨跌幅</td>
</tr>
<tr>
<td>ah_comparison</td>
<td>float</td>
<td>Y</td>
<td>比价(A/H)</td>
</tr>
<tr>
<td>ah_premium</td>
<td>float</td>
<td>Y</td>
<td>溢价(A/H)%</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

#获取20250812日所有的AH股比价数据
df = pro.stk_ah_comparison(trade_date='20250812')


```

数据样例

```
            hk_code    ts_code trade_date   hk_name  hk_pct_chg  hk_close  name  close  pct_chg  ah_comparison  ah_premium
0    02068.HK  601068.SH   20250812      中铝国际        0.78      2.60  中铝国际   5.14     0.00           2.16      115.84
1    03993.HK  603993.SH   20250812      洛阳钼业        0.60     10.07  洛阳钼业   9.85     0.31           1.07        6.80
2    06066.HK  601066.SH   20250812    中信建投证券        1.77     13.25  中信建投  26.09     0.66           2.15      114.99
3    06680.HK  300748.SZ   20250812      金力永磁       -5.67     18.30  金力永磁  27.30    -3.05           1.63       62.88
4    02333.HK  601633.SH   20250812      长城汽车        3.55     14.60  长城汽车  22.93     1.82           1.71       71.48
..        ...        ...        ...       ...         ...       ...   ...    ...      ...            ...         ...
155  06196.HK  002936.SZ   20250812      郑州银行        1.41      1.44  郑州银行   2.10     0.48           1.59       59.22
156  06818.HK  601818.SH   20250812    中国光大银行        1.61      3.78  光大银行   4.10     0.99           1.18       18.43
157  06693.HK  600988.SH   20250812      赤峰黄金        1.76     25.44  赤峰黄金  24.58     0.24           1.05        5.49
158  02196.HK  600196.SH   20250812      复星医药        2.22     19.77  复星医药  27.70     3.36           1.53       52.98
159  01065.HK  600874.SH   20250812  天津创业环保股份        2.24      4.10  创业环保   6.01     0.00           1.60       60.05

```

### reference/接口文档/ETF份额规模.md

# ETF份额规模

**文档ID**: 408
**原始链接**: https://tushare.pro/document/2?doc_id=408

---

### 接口介绍

接口：etf_share_size描述：获取沪深ETF每日份额和规模数据，能体现规模份额的变化，掌握ETF资金动向，同时提供每日净值和收盘价；数据指标是分批入库，建议在每日19点后提取；另外，涉及海外的ETF数据更新会晚一些属于正常情况。限量：单次最大5000条，可根据代码或日期循环提取积分：需要8000积分可以调取，具体请参阅积分获取办法

### 输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>基金代码 （可从ETF基础信息接口提取）</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（YYYYMMDD格式，下同）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>N</td>
<td>交易所（SSE上交所 SZSE深交所）</td>
</tr>
</tbody>
</table>
### 输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>ETF代码</td>
</tr>
<tr>
<td>etf_name</td>
<td>str</td>
<td>Y</td>
<td>基金名称</td>
</tr>
<tr>
<td>total_share</td>
<td>float</td>
<td>Y</td>
<td>总份额（万份）</td>
</tr>
<tr>
<td>total_size</td>
<td>float</td>
<td>Y</td>
<td>总规模（万元）</td>
</tr>
<tr>
<td>nav</td>
<td>float</td>
<td>N</td>
<td>基金份额净值(元)</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>N</td>
<td>收盘价（元）</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>Y</td>
<td>交易所（SSE上交所 SZSE深交所 BSE北交所）</td>
</tr>
</tbody>
</table>
### 代码示例

```
#获取”沪深300ETF华夏”ETF2025年以来每个交易日的份额和规模情况
df = pro.etf_share_size(ts_code='510330.SH', start_date='20250101', end_date='20251224')

#获取2025年12月24日上交所的所有ETF份额和规模情况
df = pro.etf_share_size(trade_date='20251224', exchange='SSE')

```

### 数据结果

```
    trade_date    ts_code       etf_name  total_share    total_size exchange
0     20251224  510330.SH  沪深300ETF华夏   4741854.98  2.287898e+07      SSE
1     20251222  510330.SH  沪深300ETF华夏   4746894.98  2.279127e+07      SSE
2     20251219  510330.SH  沪深300ETF华夏   4756974.98  2.262512e+07      SSE
3     20251218  510330.SH  沪深300ETF华夏   4757514.98  2.253778e+07      SSE
4     20251217  510330.SH  沪深300ETF华夏   4756884.98  2.266418e+07      SSE
..         ...        ...         ...          ...           ...      ...
232   20250108  510330.SH  沪深300ETF华夏   4032384.98  1.599808e+07      SSE
233   20250107  510330.SH  沪深300ETF华夏   4009164.98  1.592962e+07      SSE
234   20250106  510330.SH  沪深300ETF华夏   3999084.98  1.577239e+07      SSE
235   20250103  510330.SH  沪深300ETF华夏   3994674.98  1.578176e+07      SSE
236   20250102  510330.SH  沪深300ETF华夏   3986754.98  1.593905e+07      SSE

```

### reference/接口文档/ETF分钟行情.md

# ETF分钟行情

**文档ID**: 387
**原始链接**: https://tushare.pro/document/2?doc_id=387

---

## ETF历史分钟行情

接口：stk_mins描述：获取ETF分钟数据，支持1min/5min/15min/30min/60min行情，提供Python SDK和 http Restful API两种方式限量：单次最大8000行数据，可以通过股票代码和时间循环获取，本接口可以提供超过10年ETF历史分钟数据权限：正式权限请参阅权限说明

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>ETF代码，e.g. 159001.SZ</td>
</tr>
<tr>
<td>freq</td>
<td>str</td>
<td>Y</td>
<td>分钟频度（1min/5min/15min/30min/60min）</td>
</tr>
<tr>
<td>start_date</td>
<td>datetime</td>
<td>N</td>
<td>开始日期 格式：2025-06-01 09:00:00</td>
</tr>
<tr>
<td>end_date</td>
<td>datetime</td>
<td>N</td>
<td>结束时间 格式：2025-06-20 19:00:00</td>
</tr>
</tbody></table>
freq参数说明

<table>
<thead>
<tr>
<th>freq</th>
<th>说明</th>
</tr>
</thead>
<tbody><tr>
<td>1min</td>
<td>1分钟</td>
</tr>
<tr>
<td>5min</td>
<td>5分钟</td>
</tr>
<tr>
<td>15min</td>
<td>15分钟</td>
</tr>
<tr>
<td>30min</td>
<td>30分钟</td>
</tr>
<tr>
<td>60min</td>
<td>60分钟</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>ETF代码</td>
</tr>
<tr>
<td>trade_time</td>
<td>str</td>
<td>Y</td>
<td>交易时间</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘价</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低价</td>
</tr>
<tr>
<td>vol</td>
<td>int</td>
<td>Y</td>
<td>成交量</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交金额</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

#获取沪深300ETF华夏510330.SH的历史分钟数据
df = pro.stk_mins(ts_code='510330.SH', freq='1min', start_date='2025-06-20 09:00:00', end_date='2025-06-20 19:00:00')

```

数据样例

```
       ts_code           trade_time  close   open   high    low        vol      amount
0    510330.SH  2025-06-20 15:00:00  3.991  3.991  3.992  3.990   800600.0   3194805.0
1    510330.SH  2025-06-20 14:59:00  3.991  3.990  3.991  3.989   182500.0    728177.0
2    510330.SH  2025-06-20 14:58:00  3.990  3.992  3.992  3.990   113700.0    453763.0
3    510330.SH  2025-06-20 14:57:00  3.992  3.992  3.992  3.991    17400.0     69460.0
4    510330.SH  2025-06-20 14:56:00  3.992  3.992  3.992  3.991   447500.0   1786373.0
..         ...                  ...    ...    ...    ...    ...        ...         ...
236  510330.SH  2025-06-20 09:34:00  3.994  3.994  3.995  3.994  2528100.0  10097818.0
237  510330.SH  2025-06-20 09:33:00  3.994  3.991  3.994  3.991   143300.0    572084.0
238  510330.SH  2025-06-20 09:32:00  3.992  3.990  3.993  3.990  1118500.0   4463264.0
239  510330.SH  2025-06-20 09:31:00  3.988  3.984  3.992  3.984  1176100.0   4691600.0
240  510330.SH  2025-06-20 09:30:00  3.983  3.983  3.983  3.983    20700.0     82448.0

```

### reference/接口文档/ETF基准指数.md

# ETF基准指数

**文档ID**: 386
**原始链接**: https://tushare.pro/document/2?doc_id=386

---

## ETF基准指数列表

接口：etf_index描述：获取ETF基准指数列表信息限量：单次请求最大返回5000行数据（当前未超过2000个）权限：用户积累8000积分可调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>指数代码</td>
</tr>
<tr>
<td>pub_date</td>
<td>str</td>
<td>N</td>
<td>发布日期（格式：YYYYMMDD）</td>
</tr>
<tr>
<td>base_date</td>
<td>str</td>
<td>N</td>
<td>指数基期（格式：YYYYMMDD）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>指数代码</td>
</tr>
<tr>
<td>indx_name</td>
<td>str</td>
<td>Y</td>
<td>指数全称</td>
</tr>
<tr>
<td>indx_csname</td>
<td>str</td>
<td>Y</td>
<td>指数简称</td>
</tr>
<tr>
<td>pub_party_name</td>
<td>str</td>
<td>Y</td>
<td>指数发布机构</td>
</tr>
<tr>
<td>pub_date</td>
<td>str</td>
<td>Y</td>
<td>指数发布日期</td>
</tr>
<tr>
<td>base_date</td>
<td>str</td>
<td>Y</td>
<td>指数基日</td>
</tr>
<tr>
<td>bp</td>
<td>float</td>
<td>Y</td>
<td>指数基点(点)</td>
</tr>
<tr>
<td>adj_circle</td>
<td>str</td>
<td>Y</td>
<td>指数成份证券调整周期</td>
</tr>
</tbody></table>
接口示例

```

#获取当前ETF跟踪的基准指数列表
df = pro.etf_index(fields='ts_code,indx_name,pub_date,bp')


```

数据示例

```
          ts_code        indx_name         pub_date           bp
0        000068.SH         上证自然资源指数  20100528  1000.000000
1        000001.SH           上证综合指数  19910715   100.000000
2        000989.SH       中证全指可选消费指数  20110802  1000.000000
3       000990.CSI       中证全指主要消费指数  20110802  1000.000000
4        000043.SH         上证超级大盘指数  20090423  1000.000000
...            ...              ...       ...          ...
1458    932368.CSI     中证800自由现金流指数  20241211  1000.000000
1460     000680.SH        上证科创板综合指数  20250120  1000.000000
1461     000681.SH      上证科创板综合价格指数  20250120  1000.000000

```

### reference/接口文档/ETF基本信息.md

# ETF基本信息

**文档ID**: 385
**原始链接**: https://tushare.pro/document/2?doc_id=385

---

## ETF基础信息

接口：etf_basic描述：获取国内ETF基础信息，包括了QDII。数据来源与沪深交易所公开披露信息。限量：单次请求最大放回5000条数据（当前ETF总数未超过2000）权限：用户积8000积分可调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>ETF代码（带.SZ/.SH后缀的6位数字，如：159526.SZ）</td>
</tr>
<tr>
<td>index_code</td>
<td>str</td>
<td>N</td>
<td>跟踪指数代码</td>
</tr>
<tr>
<td>list_date</td>
<td>str</td>
<td>N</td>
<td>上市日期（格式：YYYYMMDD）</td>
</tr>
<tr>
<td>list_status</td>
<td>str</td>
<td>N</td>
<td>上市状态（L上市 D退市 P待上市）</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>N</td>
<td>交易所（SH上交所 SZ深交所）</td>
</tr>
<tr>
<td>mgr</td>
<td>str</td>
<td>N</td>
<td>管理人（简称，e.g.华夏基金)</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>基金交易代码</td>
</tr>
<tr>
<td>csname</td>
<td>str</td>
<td>Y</td>
<td>ETF中文简称</td>
</tr>
<tr>
<td>extname</td>
<td>str</td>
<td>Y</td>
<td>ETF扩位简称(对应交易所简称)</td>
</tr>
<tr>
<td>cname</td>
<td>str</td>
<td>Y</td>
<td>基金中文全称</td>
</tr>
<tr>
<td>index_code</td>
<td>str</td>
<td>Y</td>
<td>ETF基准指数代码</td>
</tr>
<tr>
<td>index_name</td>
<td>str</td>
<td>Y</td>
<td>ETF基准指数中文全称</td>
</tr>
<tr>
<td>setup_date</td>
<td>str</td>
<td>Y</td>
<td>设立日期（格式：YYYYMMDD）</td>
</tr>
<tr>
<td>list_date</td>
<td>str</td>
<td>Y</td>
<td>上市日期（格式：YYYYMMDD）</td>
</tr>
<tr>
<td>list_status</td>
<td>str</td>
<td>Y</td>
<td>存续状态（L上市 D退市 P待上市）</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>Y</td>
<td>交易所（上交所SH 深交所SZ）</td>
</tr>
<tr>
<td>mgr_name</td>
<td>str</td>
<td>Y</td>
<td>基金管理人简称</td>
</tr>
<tr>
<td>custod_name</td>
<td>str</td>
<td>Y</td>
<td>基金托管人名称</td>
</tr>
<tr>
<td>mgt_fee</td>
<td>float</td>
<td>Y</td>
<td>基金管理人收取的费用</td>
</tr>
<tr>
<td>etf_type</td>
<td>str</td>
<td>Y</td>
<td>基金投资通道类型（境内、QDII）</td>
</tr>
</tbody></table>
接口示例

```

#获取当前所有上市的ETF列表
df = pro.etf_basic(list_status='L', fields='ts_code,extname,index_code,index_name,exchange,mgr_name')


#获取“嘉实基金”所有上市的ETF列表
df = pro.etf_basic(mgr='嘉实基金'， list_status='L', fields='ts_code,extname,index_code,index_name,exchange,etf_type')


#获取“嘉实基金”在深交所上市的所有ETF列表
df = pro.etf_basic(mgr='嘉实基金'， list_status='L', exchange='SZ', fields='ts_code,extname,index_code,index_name,exchange,etf_type')


#获取以沪深300指数为跟踪指数的所有上市的ETF列表
df = pro.etf_basic(index_code='000300.SH', fields='ts_code,extname,index_code,index_name,exchange,mgr_name')

```

数据示例

```
      ts_code       extname    index_code    index_name exchange   mgr_name
0   159238.SZ      300ETF增强  000300.SH    沪深300指数       SZ   景顺长城基金
1   159300.SZ        300ETF  000300.SH    沪深300指数       SZ     富国基金
2   159330.SZ    沪深300ETF基金  000300.SH    沪深300指数       SZ   西藏东财基金
3   159393.SZ    沪深300指数ETF  000300.SH    沪深300指数       SZ     万家基金
4   159673.SZ    沪深300ETF鹏华  000300.SH    沪深300指数       SZ     鹏华基金
5   159919.SZ      沪深300ETF  000300.SH    沪深300指数       SZ     嘉实基金
6   159925.SZ    沪深300ETF南方  000300.SH    沪深300指数       SZ     南方基金
7   159927.SZ     鹏华沪深300指数  000300.SH    沪深300指数       SZ     鹏华基金
8   510300.SH      沪深300ETF  000300.SH    沪深300指数       SH   华泰柏瑞基金
9   510310.SH   沪深300ETF易方达  000300.SH    沪深300指数       SH    易方达基金
10  510320.SH    沪深300ETF中金  000300.SH    沪深300指数       SH     中金基金
11  510330.SH    沪深300ETF华夏  000300.SH    沪深300指数       SH     华夏基金
12  510350.SH    沪深300ETF工银  000300.SH    沪深300指数       SH   工银瑞信基金
13  510360.SH    沪深300ETF基金  000300.SH    沪深300指数       SH     广发基金
14  510370.SH      300指数ETF  000300.SH    沪深300指数       SH     兴业基金
15  510380.SH      国寿300ETF  000300.SH    沪深300指数       SH   国寿安保基金
16  510390.SH    沪深300ETF平安  000300.SH    沪深300指数       SH     平安基金
17  515130.SH    沪深300ETF博时  000300.SH    沪深300指数       SH     博时基金
18  515310.SH    沪深300指数ETF  000300.SH    沪深300指数       SH    汇添富基金
19  515330.SH    沪深300ETF天弘  000300.SH    沪深300指数       SH     天弘基金
20  515350.SH    民生加银300ETF  000300.SH    沪深300指数       SH   民生加银基金
21  515360.SH    方正沪深300ETF  000300.SH    沪深300指数       SH   方正富邦基金
22  515380.SH    沪深300ETF泰康  000300.SH    沪深300指数       SH     泰康基金
23  515390.SH  沪深300ETF指数基金  000300.SH    沪深300指数       SH     华安基金
24  515660.SH   沪深300ETF国联安  000300.SH    沪深300指数       SH    国联安基金
25  515930.SH    永赢沪深300ETF  000300.SH    沪深300指数       SH     永赢基金
26  561000.SH  沪深300ETF增强基金  000300.SH    沪深300指数       SH     华安基金
27  561300.SH      300增强ETF  000300.SH    沪深300指数       SH     国泰基金
28  561930.SH    沪深300ETF招商  000300.SH    沪深300指数       SH     招商基金
29  561990.SH    沪深300增强ETF  000300.SH    沪深300指数       SH     招商基金
30  563520.SH    沪深300ETF永赢  000300.SH    沪深300指数       SH     永赢基金

```

### reference/接口文档/ETF复权因子.md

# ETF复权因子

**文档ID**: 199
**原始链接**: https://tushare.pro/document/2?doc_id=199

---

## 基金复权因子

接口：fund_adj描述：获取基金复权因子，用于计算基金复权行情限量：单次最大提取2000行记录，可循环提取，数据总量不限制积分：用户积600积分可调取，超过5000积分以上频次相对较高。具体请参阅积分获取办法

复权行情实现参考：

后复权 = 当日最新价 × 当日复权因子前复权 = 当日最新价 ÷ 最新复权因子

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS基金代码（支持多只基金输入）</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（格式：yyyymmdd，下同）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>offset</td>
<td>str</td>
<td>N</td>
<td>开始行数</td>
</tr>
<tr>
<td>limit</td>
<td>str</td>
<td>N</td>
<td>最大行数</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>ts基金代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>adj_factor</td>
<td>float</td>
<td>Y</td>
<td>复权因子</td>
</tr>
</tbody></table>
接口使用

```

pro = ts.pro_api()

df = pro.fund_adj(ts_code='513100.SH', start_date='20190101', end_date='20190926')

```

数据示例

```
     ts_code    trade_date  adj_factor
0    513100.SH   20190926         1.0
1    513100.SH   20190925         1.0
2    513100.SH   20190924         1.0
3    513100.SH   20190923         1.0
4    513100.SH   20190920         1.0
5    513100.SH   20190919         1.0
6    513100.SH   20190918         1.0
7    513100.SH   20190917         1.0
8    513100.SH   20190916         1.0
9    513100.SH   20190912         1.0
10   513100.SH   20190911         1.0
11   513100.SH   20190910         1.0
12   513100.SH   20190909         1.0
13   513100.SH   20190906         1.0
14   513100.SH   20190905         1.0
15   513100.SH   20190904         1.0
16   513100.SH   20190903         1.0
17   513100.SH   20190902         1.0
18   513100.SH   20190830         1.0
19   513100.SH   20190829         1.0
20   513100.SH   20190828         1.0

```

### reference/接口文档/ETF实时日线.md

# ETF实时日线

**文档ID**: 400
**原始链接**: https://tushare.pro/document/2?doc_id=400

---

## ETF实时日线

接口：rt_etf_k描述：获取ETF实时日k线行情，支持按ETF代码或代码通配符一次性提取全部ETF实时日k线行情积分：本接口是单独开权限的数据，单独申请权限请参考权限列表

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>支持通配符方式，e.g. 5*.SH、15*.SZ、159101.SZ</td>
</tr>
<tr>
<td>topic</td>
<td>str</td>
<td>Y</td>
<td>分类参数，取上海ETF时，需要输入'HQ_FND_TICK'，参考下面例子</td>
</tr>
</tbody>
</table>
注：ts_code代码一定要带.SH/.SZ/.BJ后缀

输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>ETF代码</td>
</tr>
<tr>
<td>name</td>
<td>None</td>
<td>Y</td>
<td>ETF名称</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>昨收价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高价</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低价</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘价（最新价）</td>
</tr>
<tr>
<td>vol</td>
<td>int</td>
<td>Y</td>
<td>成交量（股）</td>
</tr>
<tr>
<td>amount</td>
<td>int</td>
<td>Y</td>
<td>成交金额（元）</td>
</tr>
<tr>
<td>num</td>
<td>int</td>
<td>Y</td>
<td>开盘以来成交笔数</td>
</tr>
<tr>
<td>ask_volume1</td>
<td>int</td>
<td>N</td>
<td>委托卖盘（股）</td>
</tr>
<tr>
<td>bid_volume1</td>
<td>int</td>
<td>N</td>
<td>委托买盘（股）</td>
</tr>
<tr>
<td>trade_time</td>
<td>str</td>
<td>N</td>
<td>交易时间</td>
</tr>
</tbody>
</table>
接口示例

```
#获取今日所有深市ETF实时日线和成交笔数
df = pro.rt_etf_k(ts_code='1*.SZ')

#获取今日沪市所有ETF实时日线和成交笔数
df = pro.rt_etf_k(ts_code='5*.SH', topic='HQ_FND_TICK')

```

数据示例

```
       ts_code      name      pre_close     high     open     low    close        vol     amount    num
0    520860.SH      港股通科      1.024    1.054    1.048   1.041    1.048   15071600   15780985    307
1    515320.SH    电子50        1.173    1.211    1.184   1.184    1.206    1830600    2191339     98
2    511600.SH    货币ETF     100.008  100.003  100.002  99.999  100.000      12022    1202204     28
3    501075.SH      科创主题      2.350    2.400    2.357   2.357    2.400       4200      10040     11
4    589990.SH      科创板综      1.282    1.311    1.280   1.280    1.305    4178600    5413728    147
..         ...       ...        ...      ...      ...     ...      ...        ...        ...    ...
933  516590.SH      电动汽车      1.244    1.277    1.252   1.252    1.270    1380800    1748398     79
934  502048.SH  50LOF         1.224    1.238    1.235   1.214    1.218       3200       3908      5
935  515850.SH      证券龙头      1.519    1.538    1.523   1.520    1.523   11460000   17484157    688
936  515790.SH    光伏ETF       0.912    0.929    0.919   0.910    0.923  411566128  379094370  14939
937  516190.SH    文娱ETF       1.137    1.154    1.151   1.146    1.151    1031700    1186303     87

```

### reference/接口文档/ETF日线行情.md

# ETF日线行情

**文档ID**: 127
**原始链接**: https://tushare.pro/document/2?doc_id=127

---

## ETF日线行情

接口：fund_daily描述：获取ETF行情每日收盘后成交数据，历史超过10年限量：单次最大2000行记录，可以根据ETF代码和日期循环获取历史，总量不限制积分：需要至少5000积分才可以调取，5000积分频次更高，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>基金代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期(YYYYMMDD格式，下同)</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody>
</table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘价(元)</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高价(元)</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低价(元)</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘价(元)</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>昨收盘价(元)</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>Y</td>
<td>涨跌额(元)</td>
</tr>
<tr>
<td>pct_chg</td>
<td>float</td>
<td>Y</td>
<td>涨跌幅(%)</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>成交量(手)</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交额(千元)</td>
</tr>
</tbody>
</table>
接口示例

```
pro = ts.pro_api()

#获取”沪深300ETF华夏”ETF2025年以来的行情，并通过fields参数指定输出了部分字段
df = pro.fund_daily(ts_code='510330.SH', start_date='20250101', end_date='20250618', fields='trade_date,open,high,low,close,vol,amount')

```

数据示例

```
   trade_date   open   high    low  close         vol       amount
0     20250618  4.008  4.024  3.996  4.017   382896.00   153574.446
1     20250617  4.015  4.022  4.000  4.014   440272.04   176617.125
2     20250616  4.000  4.018  3.996  4.015   423526.00   169788.251
3     20250613  4.023  4.028  3.992  4.004  1216787.53   487632.318
4     20250612  4.023  4.039  4.005  4.032   574727.00   231356.321
..         ...    ...    ...    ...    ...         ...          ...
104   20250108  3.971  3.992  3.908  3.963  3200416.00  1267465.456
105   20250107  3.939  3.974  3.929  3.973  2239739.00   885818.954
106   20250106  3.950  3.964  3.917  3.943  1583794.00   624004.760
107   20250103  4.002  4.013  3.944  3.963  2025111.00   805573.289
108   20250102  4.110  4.117  3.973  4.001  1768592.00   714820.885

```

### reference/接口文档/Hibor利率.md

# Hibor利率

**文档ID**: 153
**原始链接**: https://tushare.pro/document/2?doc_id=153

---

## Hibor利率

接口：hibor描述：Hibor利率限量：单次最大4000行数据，总量不限制，可通过设置开始和结束日期分段获取积分：用户积累120积分可以调取，具体请参阅积分获取办法

HIBOR (Hongkong InterBank Offered Rate)，是香港银行同行业拆借利率。指香港货币市场上，银行与银行之间的一年期以下的短期资金借贷利率，从伦敦同业拆借利率（LIBOR）变化出来的。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>N</td>
<td>日期  (日期输入格式：YYYYMMDD，下同)</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>Y</td>
<td>日期</td>
</tr>
<tr>
<td>on</td>
<td>float</td>
<td>Y</td>
<td>隔夜</td>
</tr>
<tr>
<td>1w</td>
<td>float</td>
<td>Y</td>
<td>1周</td>
</tr>
<tr>
<td>2w</td>
<td>float</td>
<td>Y</td>
<td>2周</td>
</tr>
<tr>
<td>1m</td>
<td>float</td>
<td>Y</td>
<td>1个月</td>
</tr>
<tr>
<td>2m</td>
<td>float</td>
<td>Y</td>
<td>2个月</td>
</tr>
<tr>
<td>3m</td>
<td>float</td>
<td>Y</td>
<td>3个月</td>
</tr>
<tr>
<td>6m</td>
<td>float</td>
<td>Y</td>
<td>6个月</td>
</tr>
<tr>
<td>12m</td>
<td>float</td>
<td>Y</td>
<td>12个月</td>
</tr>
</tbody></table>
接口调用

```

pro = ts.pro_api()

df = pro.hibor(start_date='20180101', end_date='20181130')

```

数据样例

```
     date       on       1w       2w       1m       2m       3m       6m  \
0    20181130  1.52500  1.10125  1.08000  1.20286  1.83030  2.03786  2.32821   
1    20181129  0.76143  0.95643  1.01036  1.12357  1.80493  2.01018  2.31643   
2    20181128  0.66786  0.95607  0.99929  1.10964  1.77104  1.97643  2.30143   
3    20181127  0.71357  0.95536  0.99786  1.09321  1.76321  1.98351  2.30374   
4    20181126  0.68821  0.92821  0.99107  1.08214  1.75161  1.97742  2.29957   
5    20181123  0.68571  0.84000  0.91036  1.08214  1.75304  1.97591  2.30088   
6    20181122  0.47161  0.59750  0.76750  1.01214  1.73125  1.96500  2.29250   
7    20181121  0.36893  0.56571  0.74429  0.98929  1.71071  1.96569  2.29286   
8    20181120  0.38964  0.58214  0.75464  1.01107  1.70839  1.96571  2.28893   
9    20181119  0.39672  0.59893  0.77464  1.04143  1.71143  1.96643  2.28643   
10   20181116  0.44429  0.60321  0.75214  1.04429  1.71500  1.96750  2.28893   
11   20181115  0.39179  0.63571  0.77857  1.04627  1.71722  1.97607  2.28697   
12   20181114  0.34571  0.64026  0.78821  1.06393  1.72875  2.00000  2.29554   
13   20181113  0.59232  0.82643  0.91643  1.09286  1.77786  2.06920  2.30982   
14   20181112  0.53571  0.75419  0.83321  1.03536  1.75734  2.08286  2.29929   
15   20181109  0.51571  0.75393  0.83321  1.03464  1.76018  2.08179  2.30283   
16   20181108  0.60536  0.75293  0.85179  1.03357  1.75866  2.08107  2.29907   
17   20181107  0.58071  0.72679  0.83107  1.04714  1.74804  2.08467  2.30446   
18   20181106  0.48714  0.67750  0.78786  1.02536  1.72821  2.08071  2.30589   
19   20181105  0.44929  0.68500  0.80214  1.04321  1.72500  2.08179  2.31941   
20   20181102  0.45571  0.73542  0.87679  1.10536  1.73732  2.10018  2.33276

         12m  
0    2.65929  
1    2.65500  
2    2.65643  
3    2.65571  
4    2.65446  
5    2.65375  
6    2.64750  
7    2.64618  
8    2.63946  
9    2.63960  
10   2.64321  
11   2.64286  
12   2.64857  
13   2.66286  
14   2.65607  
15   2.65857  
16   2.65357  
17   2.65596  
18   2.65464  
19   2.65857  
20   2.67857  
```

### reference/接口文档/IPO新股上市.md

# IPO新股上市

**文档ID**: 123
**原始链接**: https://tushare.pro/document/2?doc_id=123

---

## IPO新股列表

接口：new_share描述：获取新股上市列表数据限量：单次最大2000条，总量不限制积分：用户需要至少120积分才可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>上网发行开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>上网发行结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS股票代码</td>
</tr>
<tr>
<td>sub_code</td>
<td>str</td>
<td>Y</td>
<td>申购代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>名称</td>
</tr>
<tr>
<td>ipo_date</td>
<td>str</td>
<td>Y</td>
<td>上网发行日期</td>
</tr>
<tr>
<td>issue_date</td>
<td>str</td>
<td>Y</td>
<td>上市日期</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>发行总量（万股）</td>
</tr>
<tr>
<td>market_amount</td>
<td>float</td>
<td>Y</td>
<td>上网发行总量（万股）</td>
</tr>
<tr>
<td>price</td>
<td>float</td>
<td>Y</td>
<td>发行价格</td>
</tr>
<tr>
<td>pe</td>
<td>float</td>
<td>Y</td>
<td>市盈率</td>
</tr>
<tr>
<td>limit_amount</td>
<td>float</td>
<td>Y</td>
<td>个人申购上限（万股）</td>
</tr>
<tr>
<td>funds</td>
<td>float</td>
<td>Y</td>
<td>募集资金（亿元）</td>
</tr>
<tr>
<td>ballot</td>
<td>float</td>
<td>Y</td>
<td>中签率</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

df = pro.new_share(start_date='20180901', end_date='20181018')

```

数据示例

```
  ts_code       sub_code  name  ipo_date    issue_date   amount  market_amount  \
0   002939.SZ   002939  长城证券  20181017       None  31034.0        27931.0   
1   002940.SZ   002940   昂利康  20181011   20181023   2250.0         2025.0   
2   601162.SH   780162  天风证券  20181009   20181019  51800.0        46620.0   
3   300694.SZ   300694  蠡湖股份  20180927   20181015   5383.0         4845.0   
4   300760.SZ   300760  迈瑞医疗  20180927   20181016  12160.0        10944.0   
5   300749.SZ   300749  顶固集创  20180913   20180925   2850.0         2565.0   
6   002937.SZ   002937  兴瑞科技  20180912   20180926   4600.0         4140.0   
7   601577.SH   780577  长沙银行  20180912   20180926  34216.0        30794.0   
8   603583.SH   732583  捷昌驱动  20180911   20180921   3020.0         2718.0   
9   002936.SZ   002936  郑州银行  20180907   20180919  60000.0        54000.0   
10  300748.SZ   300748  金力永磁  20180906   20180921   4160.0         3744.0   
11  603810.SH   732810  丰山集团  20180906   20180917   2000.0         2000.0   
12  002938.SZ   002938  鹏鼎控股  20180905   20180918  23114.0        20803.0   

    price     pe  limit_amount   funds  ballot  
0    6.31  22.98          9.30  19.582    0.16  
1   23.07  22.99          0.90   5.191    0.03  
2    1.79  22.86         15.50   0.000    0.25  
3    9.89  22.98          2.15   5.324    0.04  
4   48.80  22.99          3.60  59.341    0.08  
5   12.22  22.99          1.10   3.483    0.03  
6    9.94  22.99          1.80   4.572    0.04  
7    7.99   6.97         10.20  27.338    0.17  
8   29.17  22.99          1.20   8.809    0.03  
9    4.59   6.50         18.00  27.540    0.25  
10   5.39  22.98          1.20   2.242    0.05  
11  25.43  20.39          2.00   5.086    0.02  
12  16.07  22.99          6.90  37.145    0.12  
```

### reference/接口文档/LPR贷款基础利率.md

# LPR贷款基础利率

**文档ID**: 151
**原始链接**: https://tushare.pro/document/2?doc_id=151

---

## LPR贷款基础利率

接口：shibor_lpr描述：LPR贷款基础利率限量：单次最大4000(相当于单次可提取18年历史)，总量不限制，可通过设置开始和结束日期分段获取积分：用户积累120积分可以调取，具体请参阅积分获取办法

LPR介绍

贷款基础利率（Loan Prime Rate，简称LPR），是基于报价行自主报出的最优贷款利率计算并发布的贷款市场参考利率。目前，对社会公布1年期贷款基础利率。

LPR报价银行团现由10家商业银行组成。报价银行应符合财务硬约束条件和宏观审慎政策框架要求，系统重要性程度高、市场影响力大、综合实力强，已建立内部收益率曲线和内部转移定价机制，具有较强的自主定价能力，已制定本行贷款基础利率管理办法，以及有利于开展报价工作的其他条件。市场利率定价自律机制依据《贷款基础利率集中报价和发布规则》确定和调整报价行成员，监督和管理贷款基础利率运行，规范报价行与指定发布人行为。

全国银行间同业拆借中心受权贷款基础利率的报价计算和信息发布。每个交易日根据各报价行的报价，剔除最高、最低各1家报价，对其余报价进行加权平均计算后，得出贷款基础利率报价平均利率，并于11:30对外发布。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>N</td>
<td>日期  (日期输入格式：YYYYMMDD，下同)</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>Y</td>
<td>日期</td>
</tr>
<tr>
<td>1y</td>
<td>float</td>
<td>Y</td>
<td>1年贷款利率</td>
</tr>
<tr>
<td>5y</td>
<td>float</td>
<td>Y</td>
<td>5年贷款利率</td>
</tr>
</tbody></table>
接口调用

```

pro = ts.pro_api()

df = pro.shibor_lpr(start_date='20180101', end_date='20181130', fields='date,1y')

```

数据样例

```
     date       1y
0    20181130  4.31
1    20181129  4.31
2    20181128  4.31
3    20181127  4.31
4    20181126  4.31
5    20181123  4.31
6    20181122  4.31
7    20181121  4.31
8    20181120  4.31
9    20181119  4.31
10   20181116  4.31
11   20181115  4.31
12   20181114  4.31
13   20181113  4.31
14   20181112  4.31
15   20181109  4.31
16   20181108  4.31
17   20181107  4.31
18   20181106  4.31
19   20181105  4.31
20   20181102  4.31

```

### reference/接口文档/Libor利率.md

# Libor利率

**文档ID**: 152
**原始链接**: https://tushare.pro/document/2?doc_id=152

---

## Libor拆借利率

接口：libor描述：Libor拆借利率限量：单次最大4000行数据，总量不限制，可通过设置开始和结束日期分段获取积分：用户积累120积分可以调取，具体请参阅积分获取办法

Libor（London Interbank Offered Rate ），即伦敦同业拆借利率，是指伦敦的第一流银行之间短期资金借贷的利率，是国际金融市场中大多数浮动利率的基础利率。作为银行从市场上筹集资金进行转贷的融资成本，贷款协议中议定的LIBOR通常是由几家指定的参考银行，在规定的时间（一般是伦敦时间上午11：00）报价的平均利率。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>N</td>
<td>日期 (日期输入格式：YYYYMMDD，下同)</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>curr_type</td>
<td>str</td>
<td>N</td>
<td>货币代码  (USD美元  EUR欧元  JPY日元  GBP英镑  CHF瑞郎，默认是USD)</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>Y</td>
<td>日期</td>
</tr>
<tr>
<td>curr_type</td>
<td>str</td>
<td>Y</td>
<td>货币</td>
</tr>
<tr>
<td>on</td>
<td>float</td>
<td>Y</td>
<td>隔夜</td>
</tr>
<tr>
<td>1w</td>
<td>float</td>
<td>Y</td>
<td>1周</td>
</tr>
<tr>
<td>1m</td>
<td>float</td>
<td>Y</td>
<td>1个月</td>
</tr>
<tr>
<td>2m</td>
<td>float</td>
<td>Y</td>
<td>2个月</td>
</tr>
<tr>
<td>3m</td>
<td>float</td>
<td>Y</td>
<td>3个月</td>
</tr>
<tr>
<td>6m</td>
<td>float</td>
<td>Y</td>
<td>6个月</td>
</tr>
<tr>
<td>12m</td>
<td>float</td>
<td>Y</td>
<td>12个月</td>
</tr>
</tbody></table>
接口调用

```

pro = ts.pro_api()

df = pro.libor(curr_type='USD', start_date='20180101', end_date='20181130')

```

数据样例

```
     date     curr_type       on       1w       1m       2m       3m       6m  \
0    20181130       USD  2.17750  2.22131  2.34694  2.51006  2.73613  2.89463   
1    20181129       USD  2.18275  2.22881  2.34925  2.51125  2.73813  2.88519   
2    20181128       USD  2.18250  2.22450  2.34463  2.49500  2.70663  2.88663   
3    20181127       USD  2.17850  2.23494  2.34931  2.49900  2.70600  2.88444   
4    20181126       USD  2.18300  2.21900  2.33675  2.49525  2.70681  2.89275   
5    20181123       USD  2.17700  2.22188  2.32188  2.49538  2.69119  2.88625   
6    20181122       USD      NaN  2.22213  2.31488  2.48013  2.68925  2.88725   
7    20181121       USD  2.18050  2.22100  2.31513  2.47313  2.67694  2.88588   
8    20181120       USD  2.17288  2.21638  2.30550  2.45850  2.65313  2.86325   
9    20181119       USD  2.18075  2.21725  2.30025  2.45769  2.64581  2.86575   
10   20181116       USD  2.17538  2.21225  2.30088  2.45213  2.64450  2.86263   
11   20181115       USD  2.17938  2.21125  2.30250  2.44913  2.64000  2.86019   
12   20181114       USD  2.17575  2.20963  2.31038  2.44531  2.62900  2.86344   
13   20181113       USD  2.17788  2.21613  2.30650  2.44413  2.61613  2.85500   
14   20181112       USD      NaN  2.21550  2.30663  2.44525  2.61413  2.85538   
15   20181109       USD  2.17500  2.21913  2.31438  2.45513  2.61813  2.85800   
16   20181108       USD  2.17988  2.21619  2.31844  2.45863  2.61463  2.85763   
17   20181107       USD  2.17725  2.21588  2.31531  2.44550  2.60113  2.84350   
18   20181106       USD  2.17663  2.21138  2.31688  2.42863  2.59125  2.84150   
19   20181105       USD  2.17525  2.21425  2.31600  2.42950  2.58925  2.83575   
20   20181102       USD  2.17463  2.21400  2.31788  2.42625  2.59238  2.82888 

         12m  
0    3.12025  
1    3.11869  
2    3.13413  
3    3.13075  
4    3.12838  
5    3.12075  
6    3.10950  
7    3.11038  
8    3.09713  
9    3.10738  
10   3.12363  
11   3.11838  
12   3.12963  
13   3.13206  
14   3.13475  
15   3.14413  
16   3.14075  
17   3.12513  
18   3.11638  
19   3.11688  
20   3.10488 
```

### reference/接口文档/ST股票列表.md

# ST股票列表

**文档ID**: 397
**原始链接**: https://tushare.pro/document/2?doc_id=397

---

## ST股票列表

接口：stock_st，可以通过数据工具调试和查看数据。描述：获取ST股票列表，可根据交易日期获取历史上每天的ST列表权限：3000积分起提示：每天上午9:20更新，单次请求最大返回1000行数据，可循环提取,本接口数据从20160101开始,太早历史无法补齐

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（格式：YYYYMMDD下同）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始时间</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束时间</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>type</td>
<td>str</td>
<td>Y</td>
<td>类型</td>
</tr>
<tr>
<td>type_name</td>
<td>str</td>
<td>Y</td>
<td>类型名称</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

#获取20250813日所有的ST股票
df = pro.stock_st(trade_date='20250813')


```

数据样例

```
             ts_code   name trade_date type type_name
0    300313.SZ  *ST天山   20250813   ST     风险警示板
1    605081.SH  *ST太和   20250813   ST     风险警示板
2    300391.SZ  *ST长药   20250813   ST     风险警示板
3    300343.SZ   ST联创   20250813   ST     风险警示板
4    300044.SZ   ST赛为   20250813   ST     风险警示板
..         ...    ...        ...  ...       ...
170  300175.SZ   ST朗源   20250813   ST     风险警示板
171  603721.SH  *ST天择   20250813   ST     风险警示板
172  600289.SH   ST信通   20250813   ST     风险警示板
173  000929.SZ  *ST兰黄   20250813   ST     风险警示板
174  000638.SZ  *ST万方   20250813   ST     风险警示板

```

### reference/接口文档/Shibor利率.md

# Shibor利率

**文档ID**: 149
**原始链接**: https://tushare.pro/document/2?doc_id=149

---

## Shibor利率数据

接口：shibor描述：shibor利率限量：单次最大2000，总量不限制，可通过设置开始和结束日期分段获取积分：用户积累120积分可以调取，具体请参阅积分获取办法

Shibor利率介绍

上海银行间同业拆放利率（Shanghai Interbank Offered Rate，简称Shibor），以位于上海的全国银行间同业拆借中心为技术平台计算、发布并命名，是由信用等级较高的银行组成报价团自主报出的人民币同业拆出利率计算确定的算术平均利率，是单利、无担保、批发性利率。目前，对社会公布的Shibor品种包括隔夜、1周、2周、1个月、3个月、6个月、9个月及1年。

Shibor报价银行团现由18家商业银行组成。报价银行是公开市场一级交易商或外汇市场做市商，在中国货币市场上人民币交易相对活跃、信息披露比较充分的银行。中国人民银行成立Shibor工作小组，依据《上海银行间同业拆放利率（Shibor）实施准则》确定和调整报价银行团成员、监督和管理Shibor运行、规范报价行与指定发布人行为。

全国银行间同业拆借中心受权Shibor的报价计算和信息发布。每个交易日根据各报价行的报价，剔除最高、最低各4家报价，对其余报价进行算术平均计算后，得出每一期限品种的Shibor，并于11:00对外发布。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>N</td>
<td>日期 (日期输入格式：YYYYMMDD，下同)</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>Y</td>
<td>日期</td>
</tr>
<tr>
<td>on</td>
<td>float</td>
<td>Y</td>
<td>隔夜</td>
</tr>
<tr>
<td>1w</td>
<td>float</td>
<td>Y</td>
<td>1周</td>
</tr>
<tr>
<td>2w</td>
<td>float</td>
<td>Y</td>
<td>2周</td>
</tr>
<tr>
<td>1m</td>
<td>float</td>
<td>Y</td>
<td>1个月</td>
</tr>
<tr>
<td>3m</td>
<td>float</td>
<td>Y</td>
<td>3个月</td>
</tr>
<tr>
<td>6m</td>
<td>float</td>
<td>Y</td>
<td>6个月</td>
</tr>
<tr>
<td>9m</td>
<td>float</td>
<td>Y</td>
<td>9个月</td>
</tr>
<tr>
<td>1y</td>
<td>float</td>
<td>Y</td>
<td>1年</td>
</tr>
</tbody></table>
接口调用

```

pro = ts.pro_api()

df = pro.shibor(start_date='20180101', end_date='20181101')

```

数据样例

```
     date      on      1w      2w      1m      3m      6m      9m      1y
0    20181101  2.5470  2.6730  2.6910  2.6960  2.9760  3.2970  3.5040  3.5500
1    20181031  2.3700  2.7150  2.7300  2.6890  2.9630  3.2980  3.5040  3.5500
2    20181030  1.5660  2.5980  2.6400  2.6630  2.9570  3.2950  3.5010  3.5500
3    20181029  1.8520  2.6090  2.6510  2.6720  2.9580  3.2970  3.5020  3.5500
4    20181026  2.0670  2.6180  2.6500  2.6730  2.9520  3.2970  3.5020  3.5500
5    20181025  2.2150  2.6300  2.6510  2.6750  2.9480  3.2970  3.5050  3.5520
6    20181024  2.3930  2.6310  2.6530  2.6750  2.9240  3.2960  3.4980  3.5440
7    20181023  2.4510  2.6350  2.6530  2.6720  2.9030  3.2890  3.4880  3.5320
8    20181022  2.4750  2.6320  2.6500  2.6630  2.8710  3.2770  3.4710  3.5160
9    20181019  2.4450  2.6220  2.6480  2.6550  2.8420  3.2670  3.4560  3.5070
10   20181018  2.4270  2.6110  2.6370  2.6510  2.8320  3.2600  3.4530  3.5040
11   20181017  2.3530  2.6040  2.6320  2.6510  2.8180  3.2540  3.4500  3.5050
12   20181016  2.3730  2.6030  2.6330  2.6580  2.8000  3.2530  3.4500  3.5050
13   20181015  2.3770  2.6120  2.6370  2.6680  2.8010  3.2530  3.4510  3.5050
14   20181012  2.4390  2.6150  2.6440  2.6820  2.8000  3.2500  3.4530  3.5050
15   20181011  2.3600  2.6110  2.6500  2.6920  2.8010  3.2510  3.4550  3.5060
16   20181010  2.3980  2.6180  2.6730  2.7050  2.8100  3.2530  3.4590  3.5020
17   20181009  2.5020  2.6330  2.7030  2.7340  2.8160  3.2580  3.4640  3.5040
18   20181008  2.5360  2.6570  2.7660  2.7810  2.8360  3.2690  3.4760  3.5120
19   20180930  2.6530  2.7660  3.4730  2.8020  2.8470  3.2870  3.4890  3.5210
20   20180929  2.0730  2.7830  3.3100  2.8020  2.8460  3.2850  3.4890  3.5210
```

### reference/接口文档/Shibor报价数据.md

# Shibor报价数据

**文档ID**: 150
**原始链接**: https://tushare.pro/document/2?doc_id=150

---

## Shibor报价数据

接口：shibor_quote描述：Shibor报价数据限量：单次最大4000行数据，总量不限制，可通过设置开始和结束日期分段获取积分：用户积累120积分可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>N</td>
<td>日期 (日期输入格式：YYYYMMDD，下同)</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>bank</td>
<td>str</td>
<td>N</td>
<td>银行名称 （中文名称，例如 农业银行）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>Y</td>
<td>日期</td>
</tr>
<tr>
<td>bank</td>
<td>str</td>
<td>Y</td>
<td>报价银行</td>
</tr>
<tr>
<td>on_b</td>
<td>float</td>
<td>Y</td>
<td>隔夜_Bid</td>
</tr>
<tr>
<td>on_a</td>
<td>float</td>
<td>Y</td>
<td>隔夜_Ask</td>
</tr>
<tr>
<td>1w_b</td>
<td>float</td>
<td>Y</td>
<td>1周_Bid</td>
</tr>
<tr>
<td>1w_a</td>
<td>float</td>
<td>Y</td>
<td>1周_Ask</td>
</tr>
<tr>
<td>2w_b</td>
<td>float</td>
<td>Y</td>
<td>2周_Bid</td>
</tr>
<tr>
<td>2w_a</td>
<td>float</td>
<td>Y</td>
<td>2周_Ask</td>
</tr>
<tr>
<td>1m_b</td>
<td>float</td>
<td>Y</td>
<td>1月_Bid</td>
</tr>
<tr>
<td>1m_a</td>
<td>float</td>
<td>Y</td>
<td>1月_Ask</td>
</tr>
<tr>
<td>3m_b</td>
<td>float</td>
<td>Y</td>
<td>3月_Bid</td>
</tr>
<tr>
<td>3m_a</td>
<td>float</td>
<td>Y</td>
<td>3月_Ask</td>
</tr>
<tr>
<td>6m_b</td>
<td>float</td>
<td>Y</td>
<td>6月_Bid</td>
</tr>
<tr>
<td>6m_a</td>
<td>float</td>
<td>Y</td>
<td>6月_Ask</td>
</tr>
<tr>
<td>9m_b</td>
<td>float</td>
<td>Y</td>
<td>9月_Bid</td>
</tr>
<tr>
<td>9m_a</td>
<td>float</td>
<td>Y</td>
<td>9月_Ask</td>
</tr>
<tr>
<td>1y_b</td>
<td>float</td>
<td>Y</td>
<td>1年_Bid</td>
</tr>
<tr>
<td>1y_a</td>
<td>float</td>
<td>Y</td>
<td>1年_Ask</td>
</tr>
</tbody></table>
接口调用

```

pro = ts.pro_api()

df = pro.shibor_quote(start_date='20180101', end_date='20181101')

```

数据样例

```
      date  bank   on_b   on_a  1w_b  1w_a  2w_b  2w_a   1m_b   1m_a  \
0     20181101  民生银行  2.540  2.540  2.65  2.65  2.67  2.67  2.680  2.680   
1     20181101   国开行  2.570  2.570  2.71  2.71  2.75  2.75  2.690  2.690   
2     20181101  邮储银行  2.550  2.550  2.72  2.72  2.72  2.72  2.690  2.690   
3     20181101  广发银行  2.560  2.560  2.66  2.66  2.68  2.68  2.720  2.720   
4     20181101  华夏银行  2.550  2.550  2.72  2.72  2.73  2.73  2.690  2.690   
5     20181101  汇丰中国  2.550  2.550  2.65  2.65  2.68  2.68  2.690  2.690   
6     20181101  上海银行  2.560  2.560  2.70  2.70  2.73  2.73  2.690  2.690   
7     20181101  北京银行  2.570  2.570  2.67  2.67  2.65  2.65  2.600  2.600   
8     20181101  浦发银行  2.560  2.560  2.75  2.75  2.65  2.65  2.700  2.700   
9     20181101  兴业银行  2.530  2.530  2.65  2.65  2.60  2.60  2.500  2.500   
10    20181101  光大银行  2.540  2.540  2.65  2.65  2.70  2.70  2.720  2.720   
11    20181101  中信银行  2.550  2.550  2.65  2.65  2.70  2.70  2.700  2.700   
12    20181101  招商银行  2.540  2.540  2.67  2.67  2.65  2.65  2.700  2.700   
13    20181101  交通银行  2.540  2.540  2.68  2.68  2.72  2.72  2.690  2.690   
14    20181101  建设银行  2.530  2.530  2.67  2.67  2.68  2.68  2.720  2.720   
15    20181101  中国银行  2.540  2.540  2.65  2.65  2.66  2.66  2.680  2.680   
16    20181101  农业银行  2.550  2.550  2.70  2.70  2.75  2.75  2.760  2.760   
17    20181101  工商银行  2.500  2.500  2.68  2.68  2.70  2.70  2.720  2.720   
18    20181031  民生银行  2.310  2.310  2.72  2.72  2.73  2.73  2.730  2.730   
19    20181031   国开行  2.370  2.370  2.75  2.75  2.76  2.76  2.690  2.690   
20    20181031  邮储银行  2.350  2.350  2.73  2.73  2.72  2.72  2.670  2.670 

   3m_b   3m_a   6m_b   6m_a   9m_b   9m_a   1y_b   1y_a  
0     2.960  2.960  3.290  3.290  3.510  3.510  3.550  3.550  
1     2.970  2.970  3.320  3.320  3.530  3.530  3.570  3.570  
2     2.960  2.960  3.300  3.300  3.500  3.500  3.550  3.550  
3     3.000  3.000  3.250  3.250  3.500  3.500  3.550  3.550  
4     2.970  2.970  3.300  3.300  3.510  3.510  3.550  3.550  
5     2.970  2.970  3.300  3.300  3.500  3.500  3.550  3.550  
6     2.960  2.960  3.300  3.300  3.510  3.510  3.550  3.550  
7     3.000  3.000  3.400  3.400  3.550  3.550  3.600  3.600  
8     2.960  2.960  3.300  3.300  3.500  3.500  3.550  3.550  
9     2.950  2.950  3.100  3.100  3.400  3.400  3.500  3.500  
10    3.000  3.000  3.300  3.300  3.500  3.500  3.550  3.550  
11    3.000  3.000  3.300  3.300  3.550  3.550  3.550  3.550  
12    3.100  3.100  3.300  3.300  3.550  3.550  3.550  3.550  
13    2.970  2.970  3.300  3.300  3.510  3.510  3.560  3.560  
14    3.000  3.000  3.260  3.260  3.500  3.500  3.550  3.550  
15    2.940  2.940  3.280  3.280  3.480  3.480  3.520  3.520  
16    3.000  3.000  3.300  3.300  3.500  3.500  3.550  3.550  
17    2.880  2.880  3.240  3.240  3.420  3.420  3.470  3.470  
18    2.970  2.970  3.300  3.300  3.500  3.500  3.550  3.550  
19    2.960  2.960  3.320  3.320  3.520  3.520  3.560  3.560  
20    2.960  2.960  3.300  3.300  3.500  3.500  3.550  3.550 
```

### reference/接口文档/上市公司公告.md

# 上市公司公告

**文档ID**: 176
**原始链接**: https://tushare.pro/document/2?doc_id=176

---

## 上市公司全量公告

接口：anns_d描述：获取全量公告数据，提供pdf下载URL限量：单次最大2000条数，可以跟进日期循环获取全量权限：本接口为单独权限，请参考权限说明

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>N</td>
<td>公告日期（yyyymmdd格式，下同）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>公告开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>公告结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ann_date</td>
<td>str</td>
<td>Y</td>
<td>公告日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>title</td>
<td>str</td>
<td>Y</td>
<td>标题</td>
</tr>
<tr>
<td>url</td>
<td>str</td>
<td>Y</td>
<td>URL，原文下载链接</td>
</tr>
<tr>
<td>rec_time</td>
<td>datetime</td>
<td>N</td>
<td>发布时间</td>
</tr>
</tbody></table>
接口调用

```

pro = ts.pro_api()

df = pro.anns_d(ann_date='20230621')

```

数据样例

```
     ann_date    ts_code  name                                              title
0     20230621  600590.SH  泰豪科技                                   第八届董事会第十五次会议决议公告
1     20230621  300504.SZ  天邑股份                              天邑股份：关于回购注销部分限制性股票的公告
2     20230621  002815.SZ  崇达技术  崇达技术：中信建投证券股份有限公司关于崇达技术股份有限公司2022年限制性股票激励计划首次授...
3     20230621  600212.SH  绿能慧充                                绿能慧充2022年年度股东大会会议资料
4     20230621  002508.SZ  老板电器                              老板电器：关于向激励对象授予股票期权的公告
...        ...        ...   ...                                                ...
1995  20230620  600152.SH  维科技术        维科技术关于向2022年股票期权激励计划激励对象授予预留部分股票期权（第二批次）的公告
1996  20230620  301290.SZ  东星医疗                            东星医疗：关于对深圳证券交易所关注函的回复公告
1997  20230620  600998.SH   九州通       九州通关于控股股东2022年非公开发行可交换公司债券（第二、三期）进入换股期的提示性公告
1998  20230620  300371.SZ  汇中股份                                汇中股份：关于子公司完成工商变更的公告
1999  20230620  300061.SZ  旗天科技                                 旗天科技：关于为子公司提供担保的公告

[2000 rows x 4 columns]

```

### reference/接口文档/上市公司基本信息.md

# 上市公司基本信息

**文档ID**: 112
**原始链接**: https://tushare.pro/document/2?doc_id=112

---

## 上市公司基本信息

接口：stock_company，可以通过数据工具调试和查看数据。描述：获取上市公司基础信息，单次提取4500条，可以根据交易所分批提取积分：用户需要至少120积分才可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必须</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>N</td>
<td>交易所代码 ，SSE上交所 SZSE深交所 BSE北交所</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>com_name</td>
<td>str</td>
<td>Y</td>
<td>公司全称</td>
</tr>
<tr>
<td>com_id</td>
<td>str</td>
<td>Y</td>
<td>统一社会信用代码</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>Y</td>
<td>交易所代码</td>
</tr>
<tr>
<td>chairman</td>
<td>str</td>
<td>Y</td>
<td>法人代表</td>
</tr>
<tr>
<td>manager</td>
<td>str</td>
<td>Y</td>
<td>总经理</td>
</tr>
<tr>
<td>secretary</td>
<td>str</td>
<td>Y</td>
<td>董秘</td>
</tr>
<tr>
<td>reg_capital</td>
<td>float</td>
<td>Y</td>
<td>注册资本(万元)</td>
</tr>
<tr>
<td>setup_date</td>
<td>str</td>
<td>Y</td>
<td>注册日期</td>
</tr>
<tr>
<td>province</td>
<td>str</td>
<td>Y</td>
<td>所在省份</td>
</tr>
<tr>
<td>city</td>
<td>str</td>
<td>Y</td>
<td>所在城市</td>
</tr>
<tr>
<td>introduction</td>
<td>str</td>
<td>N</td>
<td>公司介绍</td>
</tr>
<tr>
<td>website</td>
<td>str</td>
<td>Y</td>
<td>公司主页</td>
</tr>
<tr>
<td>email</td>
<td>str</td>
<td>Y</td>
<td>电子邮件</td>
</tr>
<tr>
<td>office</td>
<td>str</td>
<td>N</td>
<td>办公室</td>
</tr>
<tr>
<td>employees</td>
<td>int</td>
<td>Y</td>
<td>员工人数</td>
</tr>
<tr>
<td>main_business</td>
<td>str</td>
<td>N</td>
<td>主要业务及产品</td>
</tr>
<tr>
<td>business_scope</td>
<td>str</td>
<td>N</td>
<td>经营范围</td>
</tr>
</tbody></table>
接口示例

```
pro = ts.pro_api()

#或者
#pro = ts.pro_api('your token')

df = pro.stock_company(exchange='SZSE', fields='ts_code,chairman,manager,secretary,reg_capital,setup_date,province')

```

数据示例

```
                ts_code chairman manager secretary   reg_capital setup_date province  \
0     000001.SZ      谢永林     胡跃飞        周强  1.717041e+06   19871222       广东   
1     000002.SZ       郁亮     祝九胜        朱旭  1.103915e+06   19840530       广东   
2     000003.SZ      马钟鸿     马钟鸿        安汪  3.334336e+04   19880208       广东   
3     000004.SZ      李林琳     李林琳       徐文苏  8.397668e+03   19860505       广东   
4     000005.SZ       丁芃     郑列列       罗晓春  1.058537e+05   19870730       广东   
5     000006.SZ      赵宏伟     朱新宏        杜汛  1.349995e+05   19850525       广东   
6     000007.SZ      智德宇     智德宇       陈伟彬  3.464480e+04   19830311       广东   
7     000008.SZ      王志全      钟岩       王志刚  2.818330e+05   19891011       北京   
8     000009.SZ      陈政立     陈政立       郭山清  2.149345e+05   19830706       广东   
9     000010.SZ       曾嵘     李德友       金小刚  8.198547e+04   19881231       广东   
10    000011.SZ      刘声向     王航军       范维平  5.959791e+04   19830117       广东   
11    000012.SZ       陈琳      王健       杨昕宇  2.863277e+05   19840910       广东   
12    000013.SZ      厉怒江     阮克竖       刘渝敏  3.033550e+04   19920114       广东   
13    000014.SZ       陈勇      温毅        王凡  2.017052e+04   19870727       广东   
14    000015.SZ      宿南南      马骧       蒋孝安  1.598761e+05   19880408       广东   
15    000016.SZ      刘凤喜      周彬       吴勇军  2.407945e+05   19801001       广东  

```

### reference/接口文档/上市公司管理层.md

# 上市公司管理层

**文档ID**: 193
**原始链接**: https://tushare.pro/document/2?doc_id=193

---

## 上市公司管理层

接口：stk_managers描述：获取上市公司管理层积分：用户需要2000积分才可以调取，5000积分以上频次相对较高，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码，支持单个或多个股票输入</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>N</td>
<td>公告日期（YYYYMMDD格式，下同）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>公告开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>公告结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS股票代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>Y</td>
<td>公告日期</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>姓名</td>
</tr>
<tr>
<td>gender</td>
<td>str</td>
<td>Y</td>
<td>性别</td>
</tr>
<tr>
<td>lev</td>
<td>str</td>
<td>Y</td>
<td>岗位类别</td>
</tr>
<tr>
<td>title</td>
<td>str</td>
<td>Y</td>
<td>岗位</td>
</tr>
<tr>
<td>edu</td>
<td>str</td>
<td>Y</td>
<td>学历</td>
</tr>
<tr>
<td>national</td>
<td>str</td>
<td>Y</td>
<td>国籍</td>
</tr>
<tr>
<td>birthday</td>
<td>str</td>
<td>Y</td>
<td>出生年月</td>
</tr>
<tr>
<td>begin_date</td>
<td>str</td>
<td>Y</td>
<td>上任日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>Y</td>
<td>离任日期</td>
</tr>
<tr>
<td>resume</td>
<td>str</td>
<td>N</td>
<td>个人简历</td>
</tr>
</tbody></table>
接口用例

```

pro = ts.pro_api()

#获取单个公司高管全部数据
df = pro.stk_managers(ts_code='000001.SZ')

#获取多个公司高管全部数据
df = pro.stk_managers(ts_code='000001.SZ,600000.SH')

```

数据样例

```
    ts_code  ann_date     name    gender  ... national  birthday begin_date  end_date
0    000001.SZ  20190604  姚贵平      M  ...       中国     1961   20180815  20190604
1    000001.SZ  20190604  姚贵平      M  ...       中国     1961   20170629  20190604
2    000001.SZ  20190604  姚贵平      M  ...       中国     1961   20180129  20190604
3    000001.SZ  20190309   吴鹏      M  ...       中国     1965   20110817  20190309
4    000001.SZ  20190307  孙永桢      F  ...       中国     1968   20181025      None
5    000001.SZ  20180816  杨志群      M  ...       中国     1970   20180815      None
6    000001.SZ  20180816  郭世邦      M  ...       中国     1965   20180815      None
7    000001.SZ  20180405  何之江      M  ...       中国     1965   20170513  20180405
8    000001.SZ  20180203  项有志      M  ...       中国     1964   20170913      None
9    000001.SZ  20180130  杨如生      M  ...       中国   196802   20161107      None
10   000001.SZ  20180130  蔡方方      F  ...       中国     1974   20161107      None
11   000001.SZ  20180130  郭田勇      M  ...       中国   196808   20161107      None
12   000001.SZ  20180130   郭建      M  ...       中国     1964   20161107      None
13   000001.SZ  20180130  杨如生      M  ...       中国   196802   20161107      None
14   000001.SZ  20180130  杨如生      M  ...       中国   196802   20161107      None
15   000001.SZ  20180130   姚波      M  ...       中国     1971   20101227      None
16   000001.SZ  20180130  王春汉      M  ...       中国     1951   20160811      None
17   000001.SZ  20180130  郭田勇      M  ...       中国   196808   20160811      None
18   000001.SZ  20180130  郭田勇      M  ...       中国   196808   20160811      None
19   000001.SZ  20180130  韩小京      M  ...       中国     1955   20140121      None
20   000001.SZ  20180130  陈心颖      F  ...      新加坡     1977   20140121      None
21   000001.SZ  20180130  蔡方方      F  ...       中国     1974   20140121      None
22   000001.SZ  20180130  王松奇      M  ...       中国     1952   20140121      None
23   000001.SZ  20180130  王春汉      M  ...       中国     1951   20140121      None
24   000001.SZ  20180130  韩小京      M  ...       中国     1955   20140121      None
```

### reference/接口文档/上海黄金基础信息.md

# 上海黄金基础信息

**文档ID**: 284
**原始链接**: https://tushare.pro/document/2?doc_id=284

---

## 黄金现货基础信息

接口：sge_basic描述：获取上海黄金交易所现货合约基础信息限量：单次最大100条，当前现货合约数不足20个，可以一次提取全部，不需要循环提取积分：用户积5000积分可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>合约代码 （支持多个，逗号分隔，不输入为获取全部）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>品种代码</td>
</tr>
<tr>
<td>ts_name</td>
<td>str</td>
<td>Y</td>
<td>品种名称</td>
</tr>
<tr>
<td>trade_type</td>
<td>str</td>
<td>Y</td>
<td>交易类型</td>
</tr>
<tr>
<td>t_unit</td>
<td>float</td>
<td>Y</td>
<td>交易单位(克/手)</td>
</tr>
<tr>
<td>p_unit</td>
<td>float</td>
<td>Y</td>
<td>报价单位</td>
</tr>
<tr>
<td>min_change</td>
<td>float</td>
<td>Y</td>
<td>最小变动价位</td>
</tr>
<tr>
<td>price_limit</td>
<td>float</td>
<td>Y</td>
<td>每日价格最大波动限制</td>
</tr>
<tr>
<td>min_vol</td>
<td>int</td>
<td>Y</td>
<td>最小单笔报价量(手)</td>
</tr>
<tr>
<td>max_vol</td>
<td>int</td>
<td>Y</td>
<td>最大单笔报价量(手)</td>
</tr>
<tr>
<td>trade_mode</td>
<td>str</td>
<td>Y</td>
<td>交易期限</td>
</tr>
<tr>
<td>margin_rate</td>
<td>float</td>
<td>Y</td>
<td>保证金比例</td>
</tr>
<tr>
<td>liq_rate</td>
<td>float</td>
<td>Y</td>
<td>违约金比例(%)</td>
</tr>
<tr>
<td>trade_time</td>
<td>str</td>
<td>Y</td>
<td>交易时间</td>
</tr>
<tr>
<td>list_date</td>
<td>str</td>
<td>Y</td>
<td>上市日期</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

df = pro.sge_basic()

```

或者

```

df = pro.sge_basic(ts_code='Au99.95')

```

数据样例

```
  ts_code    ts_name  min_vol  max_vol       trade_time
0    Au99.95     黄金9995        1      500     白天：9:00至15:30，夜间:19:50 至次日 02:30
1    Au99.99     黄金9999        1    50000    白天：9:00至15:30，夜间:19:50 至次日 02:30
2    Au(T+D)       黄金延期        1      200     上午:9:00 至 11:30，下午 ...
3    Pt99.95     铂金9995        1     1000       白天：9:00至15:30，夜间:19:50 至次日 02:30
4    Ag(T+D)       白银延期        1     2000    上午:9:00 至 11:30，下午:...
5     Au100g     100克金条        1     1000     白天：9:00至15:30，夜间:19:50 至次日 02:30
6   Au(T+N1)     黄金T+N1        1     2000      上午:9:00 至 11:30，下午:13:30 至 ...
7   Au(T+N2)     黄金T+N2        1     2000      上午:9:00 至 11:30，下午:13:30 至 ...
8   mAu(T+D)     迷你黄金延期        1     2000    上午:9:00 至 11:30，下午:13:30 至 ...
9   iAu99.99  国际板黄金9999        1    50000    白天：9:00至15:30，夜间:19:50 至次日 02:30
10    PGC30g    熊猫金币30克        1     1000     白天：9:00至15:30，夜间：20:00至次日02:30
11  NYAuTN06  沪纽金AuTN06        1     2000   白天：9:00至15:30，夜间:19:50 至次日 02:30
12  NYAuTN12  沪纽金AuTN12        1     2000   白天：9:00至15:30，夜间:19:50 至次日 02:30

```

### reference/接口文档/上海黄金现货日行情.md

# 上海黄金现货日行情

**文档ID**: 285
**原始链接**: https://tushare.pro/document/2?doc_id=285

---

## 现货黄金日行情

接口：sge_daily描述：获取上海黄金交易所现货合约日线行情限量：单次最大2000，可循环或者分页提取积分：用户积2000积分可调取，具体请参阅积分获取办法

注：数据由当日9:00至15:30的交易和前一日夜盘的20:00至2:30数据构成，成交量和成交金额为双向计量。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>合约代码，可通过<a href="https://tushare.pro/document/2?doc_id=284">基础信息</a>获得</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>现货合约代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘点(元/克)</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘点(元/克)</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高点(元/克)</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低点(元/克)</td>
</tr>
<tr>
<td>price_avg</td>
<td>float</td>
<td>Y</td>
<td>加权平均价(元/克)</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>Y</td>
<td>涨跌点位(元/克)</td>
</tr>
<tr>
<td>pct_change</td>
<td>float</td>
<td>Y</td>
<td>涨跌幅</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>成交量(千克)</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交金额(元)</td>
</tr>
<tr>
<td>oi</td>
<td>float</td>
<td>Y</td>
<td>市场持仓</td>
</tr>
<tr>
<td>settle_vol</td>
<td>float</td>
<td>Y</td>
<td>交收量</td>
</tr>
<tr>
<td>settle_dire</td>
<td>str</td>
<td>Y</td>
<td>持仓方向</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

#获取单日统计数据
df = pro.sge_daily(trade_date='20220311')

#获取某合约指定日期，指定字段输出的数据
df = pro.sge_daily(ts_code='', start_date='20220301', end_date='20220311', fields='ts_code,close,open,vol')


```

数据示例

```
 ts_code trade_date     close      open      high       low         vol     settle_dire
0    Au99.95   20220311  403.3000  403.2000  403.3000  403.2000       24.00        None
1    Au99.99   20220311  403.6000  405.9700  408.0000  402.8000    13667.66        None
2    Au(T+D)   20220311  403.2200  405.0100  407.7000  402.5300    27196.00       空支付给多
3    Pt99.95   20220311  227.0400  228.0000  228.0000  226.3000      384.00        None
4    Ag(T+D)   20220311    5.1340    5.1820    5.1850    5.1090  2428664.00       空支付给多
5     Au100g   20220311  403.0300  405.4500  406.0000  402.3600       29.40        None
6   Au(T+N1)   20220311  405.7000  408.0000  408.0000  402.2000       21.80        None
7   Au(T+N2)   20220311  408.1000  411.0000  414.5000  408.0500       91.20        None
8   mAu(T+D)   20220311  403.4400  406.6200  407.7500  402.7500     4367.80       空支付给多
9   iAu99.99   20220311  405.3400  406.3000  408.0000  405.0000        2.06        None
10    PGC30g   20220311  409.3200  410.0000  410.0000  408.9000        0.36        None
11  NYAuTN06   20220311  404.5500  407.8500  408.8000  404.0000       15.80        None
12  NYAuTN12   20220311  409.0500  413.8500  413.8500  408.9000      214.40        None

```

### reference/接口文档/上证e互动问答.md

# 上证e互动问答

**文档ID**: 366
**原始链接**: https://tushare.pro/document/2?doc_id=366

---

## 上证E互动

接口：irm_qa_sh，历史数据开始于2023年6月。描述：获取上交所e互动董秘问答文本数据。上证e互动是由上海证券交易所建立、上海证券市场所有参与主体无偿使用的沟通平台,旨在引导和促进上市公司、投资者等各市场参与主体之间的信息沟通,构建集中、便捷的互动渠道。本接口数据记录了以上沟通问答的文本数据。限量：单次请求最大返回3000行数据，可根据股票代码，日期等参数循环提取全部数据权限：用户后120积分可以试用，正式权限为10000积分，或申请单独开权限，请参考权限说明

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（格式YYYYMMDD，下同）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>pub_date</td>
<td>str</td>
<td>N</td>
<td>发布开始日期(格式：2025-06-03 16:43:03)</td>
</tr>
<tr>
<td>pub_date</td>
<td>str</td>
<td>N</td>
<td>发布结束日期(格式：2025-06-03 18:43:23)</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>公司名称</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>日期</td>
</tr>
<tr>
<td>q</td>
<td>str</td>
<td>Y</td>
<td>问题</td>
</tr>
<tr>
<td>a</td>
<td>str</td>
<td>Y</td>
<td>回复</td>
</tr>
<tr>
<td>pub_time</td>
<td>datetime</td>
<td>Y</td>
<td>回复时间</td>
</tr>
</tbody></table>
接口调用

```

pro = ts.pro_api()

#获取2025年2月12日上证e互动的问答文本
df = pro.irm_qa_sh(ann_date='20250212')

```

数据样例

```
       ts_code  name                                                  q                                                  a
0   601121.SH  宝地矿业  股价利多因素主要看基本面，关键是业绩，利空因素就是减持和低价增发，目前宝地的业绩难以抵消股东...  尊敬的投资者，您好！衷心感谢您对宝地矿业的关注与鞭策。公司将加快推进重点项目建设，做好生产经...
1   600615.SH  丰华股份  您好！我是一名城市居民，长期关注空气污染问题。想请问贵公司在日常经营过程中，是否采取了有效的...  尊敬的投资者您好！公司不属于重点排污单位。公司高度重视环境保护工作，采取有效措施不断提高环境...
2   600615.SH  丰华股份       公司镁合金等材料在机器人行业应用前景远大。公司是不是可以考虑加大在机器人方面的战略布局？  尊敬的投资者您好！镁合金材料在轻量化方面应用领域宽泛，目前公司的镁合金产品主要应用于交通工具...
3   601121.SH  宝地矿业  如果宝地矿业董事会看好自己公司的投资价值，为什么宁可委托申万宏源证券投资理财，也不用自有资金...  尊敬的投资者，您好。感谢您对宝地矿业的关注与建议。公司始终秉持稳健的财务管理和资金使用原则，...
4   600615.SH  丰华股份  尊敬的董秘您好，据报道人形机器人所使用除peek材料之外，最多的就是镁合金相关材质，请问公司...                   尊敬的投资者您好！目前公司没有人形机器人项目储备，感谢您的关注！
..        ...   ...                                                ...                                                ...
95  600423.SH  柳化股份  领导您好！我是一名心系环境的普通居民，长期对空气污染问题保持高度关注。请问贵公司在生产过程中...  投资者，您好！公司十分重视环境问题，积极推动节能减排理念，三废排放严格按照国家标准执行，具体...
96  600190.SH  ST锦港  公司董事会，你公司2024之前问题很大，涉刑事等众多问题，公司必须发布或配合彻查业绩巨亏问题...  尊敬的投资者，您好！公司对相关事项进展将及时履行信息披露义务，请以公司对外披露的公告为准，感...
97  688120.SH  华海清科               你公司在国内行业的竞争优势有哪些？是否将这些优势转化为了公司的发展成果？  尊敬的投资者您好！公司是一家拥有核心自主知识产权的高端半导体装备制造商，产品主要应用于芯片制...
98  688120.SH  华海清科                                   你公司被看好或认可的地方在哪里？  尊敬的投资者您好！公司是一家拥有核心自主知识产权的高端半导体装备制造商，产品主要应用于芯片制...
99  600630.SH  龙头股份                    请问公司接入微信小店已有一段时间，请问微信小店的销售情况如何？  尊敬的投资者，您好！公司旗下三枪品牌目前已入驻微信第三方平台有赞商城。您可在微信小程序搜索“...

```

### reference/接口文档/业绩快报.md

# 业绩快报

**文档ID**: 46
**原始链接**: https://tushare.pro/document/2?doc_id=46

---

## 业绩快报

接口：express描述：获取上市公司业绩快报权限：用户需要至少2000积分才可以调取，具体请参阅积分获取办法提示：当前接口只能按单只股票获取其历史数据，如果需要获取某一季度全部上市公司数据，请使用express_vip接口（参数一致），需积攒5000积分。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>N</td>
<td>公告日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>公告开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>公告结束日期</td>
</tr>
<tr>
<td>period</td>
<td>str</td>
<td>N</td>
<td>报告期(每个季度最后一天的日期,比如20171231表示年报，20170630半年报，20170930三季报)</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>TS股票代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>公告日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>报告期</td>
</tr>
<tr>
<td>revenue</td>
<td>float</td>
<td>营业收入(元)</td>
</tr>
<tr>
<td>operate_profit</td>
<td>float</td>
<td>营业利润(元)</td>
</tr>
<tr>
<td>total_profit</td>
<td>float</td>
<td>利润总额(元)</td>
</tr>
<tr>
<td>n_income</td>
<td>float</td>
<td>净利润(元)</td>
</tr>
<tr>
<td>total_assets</td>
<td>float</td>
<td>总资产(元)</td>
</tr>
<tr>
<td>total_hldr_eqy_exc_min_int</td>
<td>float</td>
<td>股东权益合计(不含少数股东权益)(元)</td>
</tr>
<tr>
<td>diluted_eps</td>
<td>float</td>
<td>每股收益(摊薄)(元)</td>
</tr>
<tr>
<td>diluted_roe</td>
<td>float</td>
<td>净资产收益率(摊薄)(%)</td>
</tr>
<tr>
<td>yoy_net_profit</td>
<td>float</td>
<td>去年同期修正后净利润</td>
</tr>
<tr>
<td>bps</td>
<td>float</td>
<td>每股净资产</td>
</tr>
<tr>
<td>yoy_sales</td>
<td>float</td>
<td>同比增长率:营业收入</td>
</tr>
<tr>
<td>yoy_op</td>
<td>float</td>
<td>同比增长率:营业利润</td>
</tr>
<tr>
<td>yoy_tp</td>
<td>float</td>
<td>同比增长率:利润总额</td>
</tr>
<tr>
<td>yoy_dedu_np</td>
<td>float</td>
<td>同比增长率:归属母公司股东的净利润</td>
</tr>
<tr>
<td>yoy_eps</td>
<td>float</td>
<td>同比增长率:基本每股收益</td>
</tr>
<tr>
<td>yoy_roe</td>
<td>float</td>
<td>同比增减:加权平均净资产收益率</td>
</tr>
<tr>
<td>growth_assets</td>
<td>float</td>
<td>比年初增长率:总资产</td>
</tr>
<tr>
<td>yoy_equity</td>
<td>float</td>
<td>比年初增长率:归属母公司的股东权益</td>
</tr>
<tr>
<td>growth_bps</td>
<td>float</td>
<td>比年初增长率:归属于母公司股东的每股净资产</td>
</tr>
<tr>
<td>or_last_year</td>
<td>float</td>
<td>去年同期营业收入</td>
</tr>
<tr>
<td>op_last_year</td>
<td>float</td>
<td>去年同期营业利润</td>
</tr>
<tr>
<td>tp_last_year</td>
<td>float</td>
<td>去年同期利润总额</td>
</tr>
<tr>
<td>np_last_year</td>
<td>float</td>
<td>去年同期净利润</td>
</tr>
<tr>
<td>eps_last_year</td>
<td>float</td>
<td>去年同期每股收益</td>
</tr>
<tr>
<td>open_net_assets</td>
<td>float</td>
<td>期初净资产</td>
</tr>
<tr>
<td>open_bps</td>
<td>float</td>
<td>期初每股净资产</td>
</tr>
<tr>
<td>perf_summary</td>
<td>str</td>
<td>业绩简要说明</td>
</tr>
<tr>
<td>is_audit</td>
<td>int</td>
<td>是否审计： 1是 0否</td>
</tr>
<tr>
<td>remark</td>
<td>str</td>
<td>备注</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

pro.express(ts_code='600000.SH', start_date='20180101', end_date='20180701', fields='ts_code,ann_date,end_date,revenue,operate_profit,total_profit,n_income,total_assets')

```

获取某一季度全部股票数据

```

df = pro.express_vip(period='20181231',fields='ts_code,ann_date,end_date,revenue,operate_profit,total_profit,n_income,total_assets')

```

数据样例

```
     ts_code  ann_date  end_date       revenue  operate_profit  total_profit      n_income  total_assets  \
0  603535.SH  20180411  20180331  2.064659e+08    3.345047e+07  3.340047e+07  2.672643e+07  1.682111e+09   
1  603535.SH  20180208  20171231  1.034262e+09    1.323373e+08  1.440493e+08  1.188325e+08  1.710466e+09   
2  603535.SH  20171016  20170930  7.064117e+08    9.509520e+07  9.931530e+07  8.202480e+07  1.672986e+09

```

### reference/接口文档/业绩预告.md

# 业绩预告

**文档ID**: 45
**原始链接**: https://tushare.pro/document/2?doc_id=45

---

## 业绩预告

接口：forecast，可以通过数据工具调试和查看数据。描述：获取业绩预告数据权限：用户需要至少2000积分才可以调取，具体请参阅积分获取办法提示：当前接口只能按单只股票获取其历史数据，如果需要获取某一季度全部上市公司数据，请使用forecast_vip接口（参数一致），需积攒5000积分。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码(二选一)</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>N</td>
<td>公告日期 (二选一)</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>公告开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>公告结束日期</td>
</tr>
<tr>
<td>period</td>
<td>str</td>
<td>N</td>
<td>报告期(每个季度最后一天的日期，比如20171231表示年报，20170630半年报，20170930三季报)</td>
</tr>
<tr>
<td>type</td>
<td>str</td>
<td>N</td>
<td>预告类型(预增/预减/扭亏/首亏/续亏/续盈/略增/略减)</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>TS股票代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>公告日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>报告期</td>
</tr>
<tr>
<td>type</td>
<td>str</td>
<td>业绩预告类型(预增/预减/扭亏/首亏/续亏/续盈/略增/略减)</td>
</tr>
<tr>
<td>p_change_min</td>
<td>float</td>
<td>预告净利润变动幅度下限（%）</td>
</tr>
<tr>
<td>p_change_max</td>
<td>float</td>
<td>预告净利润变动幅度上限（%）</td>
</tr>
<tr>
<td>net_profit_min</td>
<td>float</td>
<td>预告净利润下限（万元）</td>
</tr>
<tr>
<td>net_profit_max</td>
<td>float</td>
<td>预告净利润上限（万元）</td>
</tr>
<tr>
<td>last_parent_net</td>
<td>float</td>
<td>上年同期归属母公司净利润</td>
</tr>
<tr>
<td>first_ann_date</td>
<td>str</td>
<td>首次公告日</td>
</tr>
<tr>
<td>summary</td>
<td>str</td>
<td>业绩预告摘要</td>
</tr>
<tr>
<td>change_reason</td>
<td>str</td>
<td>业绩变动原因</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

pro.forecast(ann_date='20190131', fields='ts_code,ann_date,end_date,type,p_change_min,p_change_max,net_profit_min')

```

获取某一季度全部股票数据

```

df = pro.forecast_vip(period='20181231',fields='ts_code,ann_date,end_date,type,p_change_min,p_change_max,net_profit_min')

```

数据样例

```
       ts_code  ann_date  end_date type  p_change_min  p_change_max  \
0    000005.SZ  20190131  20181231   预增      618.5600      945.1800   
1    000825.SZ  20190131  20181231   略增        3.8500       12.5100   
2    000566.SZ  20190131  20181231   预增       50.0000      100.0000   
3    000932.SZ  20190131  20181231   预增       60.8864       68.1664   
4    000557.SZ  20190131  20181231   预增       66.6800       66.6800   
5    600127.SH  20190131  20181231   首亏     -601.5517     -510.3604   
6    600159.SH  20190131  20181231   预增      315.0000      315.0000   
7    600963.SH  20190131  20181231   略增        2.3800       11.5800   
8    002336.SZ  20190131  20181231   续亏       33.1367       47.9952   
9    601608.SH  20190131  20181231   预增      228.5900      274.5700   
10   600531.SH  20190131  20181231   预减      -61.8800      -54.3200   
11   300200.SZ  20190131  20181231   预增       82.4000      112.4000   
12   300441.SZ  20190131  20181231   略减      -20.5100       -0.6400   
13   300157.SZ  20190131  20181231   扭亏      107.3969      108.5176   
14   300052.SZ  20190131  20181231   略减      -30.0000        0.0000   
15   002328.SZ  20190131  20181231   略增        0.0000       20.0000   
16   300420.SZ  20190131  20181231   预增       61.1500       90.8000   
17   300109.SZ  20190131  20181231   续盈      -13.8100        7.7300   
18   300479.SZ  20190131  20181231   略减      -35.8400       -6.6700   
19   000402.SZ  20190131  20181231   略增        1.0000       10.0000   
20   002626.SZ  20190131  20181231   略增       37.1200       47.6600

```

### reference/接口文档/东方财富App热榜.md

# 东方财富App热榜

**文档ID**: 321
**原始链接**: https://tushare.pro/document/2?doc_id=321

---

## 东方财富热板

接口：dc_hot描述：获取东方财富App热榜数据，包括A股市场、ETF基金、港股市场、美股市场等等，每日盘中提取4次，收盘后4次，最晚22点提取一次。限量：单次最大2000条，可根据日期等参数循环获取全部数据积分：用户积8000积分可调取使用，积分获取办法请参阅积分获取办法注意：本接口只限个人学习和研究使用，如需商业用途，请自行联系东方财富解决数据采购问题。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS代码</td>
</tr>
<tr>
<td>market</td>
<td>str</td>
<td>N</td>
<td>类型(A股市场、ETF基金、港股市场、美股市场)</td>
</tr>
<tr>
<td>hot_type</td>
<td>str</td>
<td>N</td>
<td>热点类型(人气榜、飙升榜)</td>
</tr>
<tr>
<td>is_new</td>
<td>str</td>
<td>N</td>
<td>是否最新（默认Y，如果为N则为盘中和盘后阶段采集，具体时间可参考rank_time字段，状态N每小时更新一次，状态Y更新时间为22：30）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>data_type</td>
<td>str</td>
<td>Y</td>
<td>数据类型</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>ts_name</td>
<td>str</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>rank</td>
<td>int</td>
<td>Y</td>
<td>排行或者热度</td>
</tr>
<tr>
<td>pct_change</td>
<td>float</td>
<td>Y</td>
<td>涨跌幅%</td>
</tr>
<tr>
<td>current_price</td>
<td>float</td>
<td>Y</td>
<td>当前价</td>
</tr>
<tr>
<td>rank_time</td>
<td>str</td>
<td>Y</td>
<td>排行榜获取时间</td>
</tr>
</tbody></table>
接口示例

```

#获取查询月份券商金股
df = pro.dc_hot(trade_date='20240415', market='A股市场',hot_type='人气榜',  fields='ts_code,ts_name,rank')

```

数据示例

```
  ts_code   ts_name  rank
0   601099.SH     太平洋     1
1   601995.SH    中金公司     2
2   002235.SZ    安妮股份     3
3   601136.SH    首创证券     4
4   600127.SH    金健米业     5
..        ...     ...   ...
95  300675.SZ     建科院    96
96  601900.SH    南方传媒    97
97  600280.SH    中央商场    98
98  300898.SZ    熊猫乳品    99
99  600519.SH    贵州茅台   100

```

数据来源

### reference/接口文档/东方财富概念成分.md

# 东方财富概念成分

**文档ID**: 363
**原始链接**: https://tushare.pro/document/2?doc_id=363

---

## 东方财富板块成分

接口：dc_member描述：获取东方财富板块每日成分数据，可以根据概念板块代码和交易日期，获取历史成分限量：单次最大获取5000条数据，可以通过日期和代码循环获取权限：用户积累6000积分可调取，具体请参阅积分获取办法注意：本接口只限个人学习和研究使用，如需商业用途，请自行联系东方财富解决数据采购问题。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>板块指数代码</td>
</tr>
<tr>
<td>con_code</td>
<td>str</td>
<td>N</td>
<td>成分股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（YYYYMMDD格式）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>概念代码</td>
</tr>
<tr>
<td>con_code</td>
<td>str</td>
<td>Y</td>
<td>成分代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>成分股名称</td>
</tr>
</tbody></table>
接口示例

```

#获取东方财富2025年1月2日的人形机器人概念板块成分列表
df = pro.dc_member(trade_date='20250102', ts_code='BK1184.DC')


```

数据示例

```
     trade_date  ts_code   con_code   name
0    20250102  BK1184.DC  002117.SZ   东港股份
1    20250102  BK1184.DC  603662.SH   柯力传感
2    20250102  BK1184.DC  688165.SH  埃夫特-U
3    20250102  BK1184.DC  300660.SZ   江苏雷利
4    20250102  BK1184.DC  873593.BJ   鼎智科技
..        ...        ...        ...    ...
59   20250102  BK1184.DC  002139.SZ   拓邦股份
60   20250102  BK1184.DC  301236.SZ   软通动力
61   20250102  BK1184.DC  601727.SH   上海电气
62   20250102  BK1184.DC  300432.SZ   富临精工
63   20250102  BK1184.DC  300843.SZ   胜蓝股份

```

### reference/接口文档/东方财富概念板块.md

# 东方财富概念板块

**文档ID**: 362
**原始链接**: https://tushare.pro/document/2?doc_id=362

---

## 东方财富概念板块

接口：dc_index描述：获取东方财富每个交易日的概念板块数据，支持按日期查询限量：单次最大可获取5000条数据，历史数据可根据日期循环获取权限：用户积累6000积分可调取，具体请参阅积分获取办法

注意：本接口只限个人学习和研究使用，如需商业用途，请自行联系东方财富解决数据采购问题。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>指数代码（支持多个代码同时输入，用逗号分隔）</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>N</td>
<td>板块名称（例如：人形机器人）</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（YYYYMMDD格式，下同）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>概念代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>概念名称</td>
</tr>
<tr>
<td>leading</td>
<td>str</td>
<td>Y</td>
<td>领涨股票名称</td>
</tr>
<tr>
<td>leading_code</td>
<td>str</td>
<td>Y</td>
<td>领涨股票代码</td>
</tr>
<tr>
<td>pct_change</td>
<td>float</td>
<td>Y</td>
<td>涨跌幅</td>
</tr>
<tr>
<td>leading_pct</td>
<td>float</td>
<td>Y</td>
<td>领涨股票涨跌幅</td>
</tr>
<tr>
<td>total_mv</td>
<td>float</td>
<td>Y</td>
<td>总市值（万元）</td>
</tr>
<tr>
<td>turnover_rate</td>
<td>float</td>
<td>Y</td>
<td>换手率</td>
</tr>
<tr>
<td>up_num</td>
<td>int</td>
<td>Y</td>
<td>上涨家数</td>
</tr>
<tr>
<td>down_num</td>
<td>int</td>
<td>Y</td>
<td>下降家数</td>
</tr>
</tbody></table>
接口示例

```

#获取东方财富2025年1月3日的概念板块列表
df = pro.dc_index(trade_date='20250103', fields='ts_code,name,turnover_rate,up_num,down_num')


```

数据示例

```
       ts_code   name       turnover_rate  up_num  down_num
0    BK1186.DC   首发经济        8.3700       4        31
1    BK1185.DC   冰雪经济        4.0800       2        32
2    BK1184.DC  人形机器人        4.0800       2        62
3    BK1183.DC   谷子经济        4.6300       2        55
4    BK1182.DC   智谱AI        5.4000       0        33
..         ...    ...           ...     ...       ...
453  BK0498.DC    AB股        1.7300       4        67
454  BK0494.DC   节能环保        2.1600      32       378
455  BK0493.DC    新能源        1.4800      19       184
456  BK0492.DC    煤化工        1.7000      16        56
457  BK0490.DC     军工        2.5200      32       465

```

### reference/接口文档/东财概念和行业指数行情.md

# 东财概念和行业指数行情

**文档ID**: 382
**原始链接**: https://tushare.pro/document/2?doc_id=382

---

## 东财概念板块行情

接口：dc_daily描述：获取东财概念板块、行业指数板块、地域板块行情数据，历史数据开始于2020年限量：单次最大2000条数据，可根据日期参数循环获取权限：用户积累6000积分可调取，具体请参阅积分获取办法注意：本接口只限个人学习和研究使用，如需商业用途，请自行联系东方财富解决数据采购问题。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>板块代码（格式：xxxxx.DC)</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期(格式：YYYYMMDD下同）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>idx_type</td>
<td>str</td>
<td>N</td>
<td>板块类型： 概念板块、行业板块、地域板块</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>板块代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘点位</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘点位</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高点位</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低点位</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>Y</td>
<td>涨跌点位</td>
</tr>
<tr>
<td>pct_change</td>
<td>float</td>
<td>Y</td>
<td>涨跌幅</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>成交量</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交额</td>
</tr>
<tr>
<td>swing</td>
<td>float</td>
<td>Y</td>
<td>振幅</td>
</tr>
<tr>
<td>turnover_rate</td>
<td>float</td>
<td>Y</td>
<td>换手率</td>
</tr>
</tbody></table>
接口示例

```

#获取东方财富2025年5月13日概念板块行情
df = pro.dc_daily(trade_date='20250513')


```

数据示例

```
       ts_code trade_date       close        open        high         low pct_change
0    BK1063.DC   20250513    792.5200    793.5200    795.0400    786.9000     0.8700
1    BK1051.DC   20250513  12408.8600  12510.2500  12573.2800  12350.8900     4.3700
2    BK0816.DC   20250513     65.8600     66.6700     67.0200     65.4500     3.7700
3    BK0547.DC   20250513  12810.7600  12745.7200  12823.3500  12691.3900     0.6000
4    BK1082.DC   20250513   1306.9800   1337.2300   1342.8900   1302.9700    -1.3900
..         ...        ...         ...         ...         ...         ...        ...
430  BK0915.DC   20250513   1136.7400   1159.1800   1162.3600   1133.9400    -1.0200
431  BK1084.DC   20250513   1481.1500   1514.2300   1517.7200   1476.3200    -0.6100
432  BK0957.DC   20250513   1277.3800   1295.2900   1303.0000   1275.1900    -0.3500
433  BK1156.DC   20250513   1350.4700   1356.8500   1372.2800   1344.9400     0.0100
434  BK0881.DC   20250513   1156.1600   1181.2600   1184.1800   1154.0800    -0.5700

```

### reference/接口文档/中信行业成分.md

# 中信行业成分

**文档ID**: 373
**原始链接**: https://tushare.pro/document/2?doc_id=373

---

## 中信行业成分

接口：ci_index_member描述：按三级分类提取中信行业成分，可提供某个分类的所有成分，也可按股票代码提取所属分类，参数灵活限量：单次最大5000行，总量不限制权限：用户需5000积分可调取，积分获取方法请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>l1_code</td>
<td>str</td>
<td>N</td>
<td>一级行业代码</td>
</tr>
<tr>
<td>l2_code</td>
<td>str</td>
<td>N</td>
<td>二级行业代码</td>
</tr>
<tr>
<td>l3_code</td>
<td>str</td>
<td>N</td>
<td>三级行业代码</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>is_new</td>
<td>str</td>
<td>N</td>
<td>是否最新（默认为“Y是”）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>l1_code</td>
<td>str</td>
<td>Y</td>
<td>一级行业代码</td>
</tr>
<tr>
<td>l1_name</td>
<td>str</td>
<td>Y</td>
<td>一级行业名称</td>
</tr>
<tr>
<td>l2_code</td>
<td>str</td>
<td>Y</td>
<td>二级行业代码</td>
</tr>
<tr>
<td>l2_name</td>
<td>str</td>
<td>Y</td>
<td>二级行业名称</td>
</tr>
<tr>
<td>l3_code</td>
<td>str</td>
<td>Y</td>
<td>三级行业代码</td>
</tr>
<tr>
<td>l3_name</td>
<td>str</td>
<td>Y</td>
<td>三级行业名称</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>成分股票代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>成分股票名称</td>
</tr>
<tr>
<td>in_date</td>
<td>str</td>
<td>Y</td>
<td>纳入日期</td>
</tr>
<tr>
<td>out_date</td>
<td>str</td>
<td>Y</td>
<td>剔除日期</td>
</tr>
<tr>
<td>is_new</td>
<td>str</td>
<td>Y</td>
<td>是否最新Y是N否</td>
</tr>
</tbody></table>
接口示例

```

#获取二级分类元器件的成份股
df = pro.ci_index_member(l2_code='CI005835.CI', fields='l2_code,l1_name,ts_code,name')

#获取000001.SZ所属行业
df = pro.ci_index_member(ts_code='000001.SZ')

```

数据示例

```
        l2_code     l1_name  ts_code       name
0   CI005835.CI      电子  301628.SZ       强达电路
1   CI005835.CI      电子  920060.BJ        万源通
2   CI005835.CI      电子  301251.SZ        威尔高
3   CI005835.CI      电子  002552.SZ       宝鼎科技
4   CI005835.CI      电子  301566.SZ       达利凯普
5   CI005835.CI      电子  688519.SH       南亚新材
6   CI005835.CI      电子  603920.SH       世运电路
7   CI005835.CI      电子  603936.SH       博敏电子
8   CI005835.CI      电子  603989.SH       艾华集团
9   CI005835.CI      电子  688020.SH       方邦股份
10  CI005835.CI      电子  300852.SZ       四会富仕
11  CI005835.CI      电子  688655.SH        迅捷兴
12  CI005835.CI      电子  688183.SH       生益电子
13  CI005835.CI      电子  301132.SZ       满坤科技
14  CI005835.CI      电子  001389.SZ       广合科技
15  CI005835.CI      电子  002288.SZ  *ST超华(退市)
16  CI005835.CI      电子  600563.SH       法拉电子
17  CI005835.CI      电子  603186.SH       华正新材
18  CI005835.CI      电子  603228.SH       景旺电子
19  CI005835.CI      电子  603328.SH       依顿电子
20  CI005835.CI      电子  000636.SZ       风华高科
21  CI005835.CI      电子  000823.SZ       超声电子
22  CI005835.CI      电子  002134.SZ       天津普林
23  CI005835.CI      电子  002138.SZ       顺络电子
24  CI005835.CI      电子  002199.SZ      *ST东晶
25  CI005835.CI      电子  002436.SZ       兴森科技
26  CI005835.CI      电子  002463.SZ       沪电股份
27  CI005835.CI      电子  002484.SZ       江海股份
28  CI005835.CI      电子  002579.SZ       中京电子
29  CI005835.CI      电子  002618.SZ    丹邦退(退市)
30  CI005835.CI      电子  002636.SZ       金安国纪
31  CI005835.CI      电子  300814.SZ       中富电路
32  CI005835.CI      电子  300964.SZ       本川智能
33  CI005835.CI      电子  002815.SZ       崇达技术
34  CI005835.CI      电子  002859.SZ       洁美科技
35  CI005835.CI      电子  002913.SZ        奥士康
36  CI005835.CI      电子  002916.SZ       深南电路
37  CI005835.CI      电子  301366.SZ       一博科技
38  CI005835.CI      电子  300319.SZ       麦捷科技
39  CI005835.CI      电子  300408.SZ       三环集团
40  CI005835.CI      电子  300476.SZ       胜宏科技
41  CI005835.CI      电子  688630.SH       芯碁微装
42  CI005835.CI      电子  300975.SZ       商络电子
43  CI005835.CI      电子  837821.BJ       则成电子
44  CI005835.CI      电子  871981.BJ       晶赛科技
45  CI005835.CI      电子  300657.SZ       弘信电子
46  CI005835.CI      电子  301282.SZ       金禄电子
47  CI005835.CI      电子  300739.SZ       明阳电路
48  CI005835.CI      电子  600183.SH       生益科技
49  CI005835.CI      电子  600237.SH       铜峰电子
50  CI005835.CI      电子  603386.SH       骏亚科技
51  CI005835.CI      电子  605258.SH       协和电子
52  CI005835.CI      电子  300903.SZ       科翔股份
53  CI005835.CI      电子  605058.SH       澳弘电子
54  CI005835.CI      电子  301041.SZ        金百泽

```

### reference/接口文档/中信行业指数日行情.md

# 中信行业指数日行情

**文档ID**: 308
**原始链接**: https://tushare.pro/document/2?doc_id=308

---

## 中信行业指数行情

接口：ci_daily描述：获取中信行业指数日线行情限量：单次最大4000条，可循环提取积分：5000积分可调取，可通过指数代码和日期参数循环获取所有数据

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>行业代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（YYYYMMDD格式，下同）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>指数代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘点位</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低点位</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高点位</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘点位</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>昨日收盘点位</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>Y</td>
<td>涨跌点位</td>
</tr>
<tr>
<td>pct_change</td>
<td>float</td>
<td>Y</td>
<td>涨跌幅</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>成交量（万股）</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交额（万元）</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api('your token')

df = pro.ci_daily(trade_date='20230705', fields='ts_code,trade_date,open,low,high,close')

```

数据示例

```
       ts_code   trade_date       open        low       high      close
0    CI005001.CI   20230705  2757.5662  2736.8198  2764.1863  2754.2617
1    CI005002.CI   20230705  3006.7166  3000.1382  3039.3916  3029.7837
2    CI005003.CI   20230705  6443.6250  6431.1250  6597.5933  6588.1401
3    CI005004.CI   20230705  2675.3940  2672.7278  2693.6438  2676.9941
4    CI005005.CI   20230705  1575.1489  1571.6997  1597.4792  1593.6205
..           ...        ...        ...        ...        ...        ...
435  CI005920.CI   20230705  6585.6924  6521.1846  6599.1216  6529.9458
436  CI005921.CI   20230705  2759.9133  2753.9324  2781.3979  2757.9863
437  CI005922.CI   20230705  5690.3843  5645.3955  5690.4165  5652.8184
438  CI005923.CI   20230705  5855.1333  5808.8325  5855.1470  5816.7471
439  CI005924.CI   20230705  5782.8662  5737.0601  5782.8984  5744.5962

[440 rows x 6 columns]

```

### reference/接口文档/中央结算系统持股明细.md

# 中央结算系统持股明细

**文档ID**: 274
**原始链接**: https://tushare.pro/document/2?doc_id=274

---

## 中央结算系统持股明细

接口：ccass_hold_detail描述：获取中央结算系统机构席位持股明细，数据覆盖全历史，根据交易所披露时间，当日数据在下一交易日早上9点前完成限量：单次最大返回6000条数据，可以循环或分页提取积分：用户积8000积分可调取，每分钟可以请求300次

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码 (e.g. 605009.SH)</td>
</tr>
<tr>
<td>hk_code</td>
<td>str</td>
<td>N</td>
<td>港交所代码 （e.g. 95009）</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期(YYYYMMDD格式，下同)</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代号</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>col_participant_id</td>
<td>str</td>
<td>Y</td>
<td>参与者编号</td>
</tr>
<tr>
<td>col_participant_name</td>
<td>str</td>
<td>Y</td>
<td>机构名称</td>
</tr>
<tr>
<td>col_shareholding</td>
<td>str</td>
<td>Y</td>
<td>持股量(股)</td>
</tr>
<tr>
<td>col_shareholding_percent</td>
<td>str</td>
<td>Y</td>
<td>占已发行股份/权证/单位百分比(%)</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

df = pro.ccass_hold_detail(ts_code='00960.HK', trade_date='20211101', fields='trade_date,ts_code,col_participant_id,col_participant_name,col_shareholding')

```

数据样例

```
    trade_date   ts_code col_participant_id       col_participant_name         col_shareholding
0     20211101  00960.HK             B01777         大和资本市场香港有限公司             3000
1     20211101  00960.HK             B01977             中财证券有限公司             3000
2     20211101  00960.HK             B02068             勤丰证券有限公司             3000
3     20211101  00960.HK             B01413       京华山一国际(香港)有限公司             2500
4     20211101  00960.HK             B02120           利弗莫尔证券有限公司             2500
..         ...       ...                ...                  ...              ...
164   20211101  00960.HK             B01459         奕丰证券(香港)有限公司             3000
165   20211101  00960.HK             B01508       西证(香港)证券经纪有限公司             3000
166   20211101  00960.HK             B01511             达利证券有限公司             3000
167   20211101  00960.HK             B01657         日盛嘉富证券国际有限公司             3000
168   20211101  00960.HK             B01712             华生证券有限公司             3000

```

### reference/接口文档/中央结算系统持股统计.md

# 中央结算系统持股统计

**文档ID**: 295
**原始链接**: https://tushare.pro/document/2?doc_id=295

---

## 中央结算系统持股汇总

接口：ccass_hold描述：获取中央结算系统持股汇总数据，覆盖全部历史数据，根据交易所披露时间，当日数据在下一交易日早上9点前完成入库限量：单次最大5000条数据，可循环或分页提供全部积分：用户120积分可以试用看数据，5000积分每分钟可以请求300次，8000积分以上可以请求500次每分钟，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码 (e.g. 605009.SH)</td>
</tr>
<tr>
<td>hk_code</td>
<td>str</td>
<td>N</td>
<td>港交所代码 （e.g. 95009）</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期(YYYYMMDD格式，下同)</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代号</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>shareholding</td>
<td>str</td>
<td>Y</td>
<td>于中央结算系统的持股量(股)<br/>Shareholding in CCASS</td>
</tr>
<tr>
<td>hold_nums</td>
<td>str</td>
<td>Y</td>
<td>参与者数目（个）</td>
</tr>
<tr>
<td>hold_ratio</td>
<td>str</td>
<td>Y</td>
<td>占于上交所上市及交易的A股总数的百分比（%）<br/>% of the total number of A shares listed and traded on the SSE</td>
</tr>
</tbody></table>
Note:

- The total number of A shares listed and traded on the SSE of the relevant SSE-listed company used for calculating the percentage of shareholding may not have taken into account any change in connection with or as a result of any corporate actions of the relevant company and hence, may not be up-to-date. The percentage of shareholding is for reference only.

- The total number of A shares listed and traded on the SSE of the relevant SSE-listed company used for calculating the percentage of shareholding may not be equal to the actual total number of issued shares of that company.


接口用法

```

pro = ts.pro_api()

df = pro.ccass_hold(ts_code='00960.HK')

```

数据样例

```
    trade_date   ts_code  name       shareholding hold_nums hold_ratio
0     20220519  00960.HK  龍湖集團   4576163843       182      75.30
1     20220518  00960.HK  龍湖集團   4576043843       182      75.30
2     20220517  00960.HK  龍湖集團   4575955343       180      75.30
3     20220516  00960.HK  龍湖集團   4575905343       179      75.30
4     20220513  00960.HK  龍湖集團   4575905343       181      75.30

```

### reference/接口文档/主营业务构成.md

# 主营业务构成

**文档ID**: 81
**原始链接**: https://tushare.pro/document/2?doc_id=81

---

## 主营业务构成

接口：fina_mainbz描述：获得上市公司主营业务构成，分地区和产品两种方式权限：用户需要至少2000积分才可以调取，具体请参阅积分获取办法，单次最大提取100行，总量不限制，可循环获取。提示：当前接口只能按单只股票获取其历史数据，如果需要获取某一季度全部上市公司数据，请使用fina_mainbz_vip接口（参数一致），需积攒5000积分。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>period</td>
<td>str</td>
<td>N</td>
<td>报告期(每个季度最后一天的日期,比如20171231表示年报)</td>
</tr>
<tr>
<td>type</td>
<td>str</td>
<td>N</td>
<td>类型：P按产品 D按地区 I按行业（请输入大写字母P或者D）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>报告期开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>报告期结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>TS代码</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>报告期</td>
</tr>
<tr>
<td>bz_item</td>
<td>str</td>
<td>主营业务来源</td>
</tr>
<tr>
<td>bz_sales</td>
<td>float</td>
<td>主营业务收入(元)</td>
</tr>
<tr>
<td>bz_profit</td>
<td>float</td>
<td>主营业务利润(元)</td>
</tr>
<tr>
<td>bz_cost</td>
<td>float</td>
<td>主营业务成本(元)</td>
</tr>
<tr>
<td>curr_type</td>
<td>str</td>
<td>货币代码</td>
</tr>
<tr>
<td>update_flag</td>
<td>str</td>
<td>是否更新</td>
</tr>
</tbody></table>
代码示例

```

pro = ts.pro_api()

df = pro.fina_mainbz(ts_code='000627.SZ', type='P')

```

获取某一季度全部股票数据

```

df = pro.fina_mainbz_vip(period='20181231', type='P' ,fields='ts_code,end_date,bz_item,bz_sales')

```

数据样例

```
     ts_code  end_date    bz_item       bz_sales       bz_profit bz_cost curr_type
0  000627.SZ  20171231    其他产品      1.847507e+08      None    None       CNY
1  000627.SZ  20171231    其他主营业务  1.847507e+08      None    None       CNY
2  000627.SZ  20171231    聚丙烯        6.629111e+07      None    None       CNY
3  000627.SZ  20171231    原料药产品    2.685909e+08      None    None       CNY
4  000627.SZ  20171231    保险业务      5.288595e+10      None    None       CNY

```

### reference/接口文档/交易日历.md

# 交易日历

**文档ID**: 137
**原始链接**: https://tushare.pro/document/2?doc_id=137

---

## 交易日历

接口：trade_cal描述：获取各大期货交易所交易日历数据积分：需2000积分才可以提取数据

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>exchange</td>
<td>str</td>
<td>N</td>
<td>交易所 SHFE 上期所 DCE 大商所 CFFEX中金所  CZCE郑商所 INE上海国际能源交易所</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>is_open</td>
<td>int</td>
<td>N</td>
<td>是否交易 0休市 1交易</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>exchange</td>
<td>str</td>
<td>Y</td>
<td>交易所 同参数部分描述</td>
</tr>
<tr>
<td>cal_date</td>
<td>str</td>
<td>Y</td>
<td>日历日期</td>
</tr>
<tr>
<td>is_open</td>
<td>int</td>
<td>Y</td>
<td>是否交易 0休市 1交易</td>
</tr>
<tr>
<td>pretrade_date</td>
<td>str</td>
<td>N</td>
<td>上一个交易日</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api('your token')


df = pro.trade_cal(exchange='DCE', start_date='20180101', end_date='20181231')

```

或者

```

df = pro.query('trade_cal', exchange='DCE', start_date='20180101', end_date='20181231')

```

数据样例

```
        exchange  cal_date  is_open
0        DCE  20180101        0
1        DCE  20180102        1
2        DCE  20180103        1
3        DCE  20180104        1
4        DCE  20180105        1
5        DCE  20180106        0
6        DCE  20180107        0
7        DCE  20180108        1
8        DCE  20180109        1
9        DCE  20180110        1
10       DCE  20180111        1
11       DCE  20180112        1
12       DCE  20180113        0
13       DCE  20180114        0
14       DCE  20180115        1
15       DCE  20180116        1
16       DCE  20180117        1
17       DCE  20180118        1
18       DCE  20180119        1
19       DCE  20180120        0
20       DCE  20180121        0
21       DCE  20180122        1
22       DCE  20180123        1
23       DCE  20180124        1
24       DCE  20180125        1
25       DCE  20180126        1
26       DCE  20180127        0
27       DCE  20180128        0
28       DCE  20180129        1
29       DCE  20180130        1
..       ...       ...      ...
335      DCE  20181202        0
336      DCE  20181203        1
337      DCE  20181204        1
338      DCE  20181205        1
339      DCE  20181206        1
340      DCE  20181207        1
341      DCE  20181208        0
342      DCE  20181209        0
343      DCE  20181210        1
344      DCE  20181211        1
345      DCE  20181212        1
346      DCE  20181213        1
347      DCE  20181214        1
348      DCE  20181215        0
349      DCE  20181216        0
350      DCE  20181217        1
351      DCE  20181218        1
352      DCE  20181219        1
353      DCE  20181220        1
354      DCE  20181221        1
355      DCE  20181222        0
356      DCE  20181223        0
357      DCE  20181224        1
358      DCE  20181225        1
359      DCE  20181226        1
360      DCE  20181227        1
361      DCE  20181228        1
362      DCE  20181229        0
363      DCE  20181230        0
364      DCE  20181231        1

```

### reference/接口文档/仓单日报.md

# 仓单日报

**文档ID**: 140
**原始链接**: https://tushare.pro/document/2?doc_id=140

---

## 仓单日报

接口：fut_wsr描述：获取仓单日报数据，了解各仓库/厂库的仓单变化限量：单次最大1000，总量不限制积分：用户需要至少2000积分才可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期</td>
</tr>
<tr>
<td>symbol</td>
<td>str</td>
<td>N</td>
<td>产品代码</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期(YYYYMMDD格式，下同)</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>N</td>
<td>交易所代码</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>symbol</td>
<td>str</td>
<td>Y</td>
<td>产品代码</td>
</tr>
<tr>
<td>fut_name</td>
<td>str</td>
<td>Y</td>
<td>产品名称</td>
</tr>
<tr>
<td>warehouse</td>
<td>str</td>
<td>Y</td>
<td>仓库名称</td>
</tr>
<tr>
<td>wh_id</td>
<td>str</td>
<td>N</td>
<td>仓库编号</td>
</tr>
<tr>
<td>pre_vol</td>
<td>int</td>
<td>Y</td>
<td>昨日仓单量</td>
</tr>
<tr>
<td>vol</td>
<td>int</td>
<td>Y</td>
<td>今日仓单量</td>
</tr>
<tr>
<td>vol_chg</td>
<td>int</td>
<td>Y</td>
<td>增减量</td>
</tr>
<tr>
<td>area</td>
<td>str</td>
<td>N</td>
<td>地区</td>
</tr>
<tr>
<td>year</td>
<td>str</td>
<td>N</td>
<td>年度</td>
</tr>
<tr>
<td>grade</td>
<td>str</td>
<td>N</td>
<td>等级</td>
</tr>
<tr>
<td>brand</td>
<td>str</td>
<td>N</td>
<td>品牌</td>
</tr>
<tr>
<td>place</td>
<td>str</td>
<td>N</td>
<td>产地</td>
</tr>
<tr>
<td>pd</td>
<td>int</td>
<td>N</td>
<td>升贴水</td>
</tr>
<tr>
<td>is_ct</td>
<td>str</td>
<td>N</td>
<td>是否折算仓单</td>
</tr>
<tr>
<td>unit</td>
<td>str</td>
<td>Y</td>
<td>单位</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>N</td>
<td>交易所</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api('your token')

df = pro.fut_wsr(trade_date='20181113', symbol='ZN')

```

数据示例

```
     trade_date symbol fut_name    warehouse  pre_vol   vol  vol_chg unit
0    20181113     ZN        锌      上海裕强     4960  4960        0    吨
1    20181113     ZN        锌      上港物流      702   702        0    吨
2    20181113     ZN        锌    上港物流苏州        0     0        0    吨
3    20181113     ZN        锌      中储吴淞        0     0        0    吨
4    20181113     ZN        锌      中储大场        0     0        0    吨
5    20181113     ZN        锌      中储晟世        0     0        0    吨
6    20181113     ZN        锌      中金圣源      428   353      -75    吨
7    20181113     ZN        锌      全胜物流     2882  2882        0    吨
8    20181113     ZN        锌      南储仓储       25    25        0    吨
9    20181113     ZN        锌      同盛松江        0     0        0    吨
10   20181113     ZN        锌    国储837处        0     0        0    吨
11   20181113     ZN        锌      国储天威        0     0        0    吨
12   20181113     ZN        锌    国能物流常州      200   200        0    吨
13   20181113     ZN        锌   外运华东张华浜        0     0        0    吨
14   20181113     ZN        锌     宁波九龙仓        0     0        0    吨
15   20181113     ZN        锌  广储830三水西        0     0        0    吨
16   20181113     ZN        锌      康运萧山        0     0        0    吨
17   20181113     ZN        锌      无锡国联        0     0        0    吨
18   20181113     ZN        锌      期晟公司      449   226     -223    吨
19   20181113     ZN        锌      浙江康运       25    25        0    吨
20   20181113     ZN        锌     百金汇物流        0     0        0    吨
21   20181113     ZN        锌      裕强闵行        0     0        0    吨

```

### reference/接口文档/债券回购日行情.md

# 债券回购日行情

**文档ID**: 256
**原始链接**: https://tushare.pro/document/2?doc_id=256

---

## 债券回购日行情

接口：repo_daily描述：债券回购日行情限量：单次最大2000条，可多次提取，总量不限制权限：用户需要累积2000积分才可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期(YYYYMMDD格式，下同)</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>repo_maturity</td>
<td>str</td>
<td>Y</td>
<td>期限品种</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>前收盘(%)</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘价(%)</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高价(%)</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低价(%)</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘价(%)</td>
</tr>
<tr>
<td>weight</td>
<td>float</td>
<td>Y</td>
<td>加权价(%)</td>
</tr>
<tr>
<td>weight_r</td>
<td>float</td>
<td>Y</td>
<td>加权价(利率债)(%)</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交金额(万元)</td>
</tr>
<tr>
<td>num</td>
<td>int</td>
<td>Y</td>
<td>成交笔数(笔)</td>
</tr>
</tbody></table>
接口使用

```

pro = ts.pro_api()

#获取2020年8月4日债券回购日行情
df = pro.repo_daily(trade_date='20200804')


```

数据样例

```
    ts_code trade_date repo_maturity      weight            amount
0   131800.SZ   20200804         R-003  2.02150000      42783.000000
1   131801.SZ   20200804         R-007  2.23240000     618050.300000
2   131802.SZ   20200804         R-014  2.24820000      59506.300000
3   131803.SZ   20200804         R-028  2.35080000      21210.700000
4   131805.SZ   20200804         R-091  2.35550000       2566.000000
5   131806.SZ   20200804         R-182  2.10840000        113.200000
6   131809.SZ   20200804         R-004  2.06990000      24218.900000
7   131810.SZ   20200804         R-001  2.03600000   10748048.000000
8   131811.SZ   20200804         R-002  2.01270000      39459.200000
9   131981.SZ   20200804        RR-001  6.70000000       1000.000000
10  131982.SZ   20200804        RR-007  6.05000000      22800.000000
11  131983.SZ   20200804        RR-014  5.82000000      18500.000000
12  131985.SZ   20200804         RR-1M  7.00000000       4900.000000
13  204001.SH   20200804         GC001  2.10000000   85393260.000000
14  204002.SH   20200804         GC002  2.09200000     488300.000000
15  204003.SH   20200804         GC003  2.11900000    1260240.000000
16  204004.SH   20200804         GC004  2.16500000     352040.000000
17  204007.SH   20200804         GC007  2.21200000   13110650.000000
18  204014.SH   20200804         GC014  2.25900000    2318820.000000
19  204028.SH   20200804         GC028  2.32100000    1204850.000000
20  204091.SH   20200804         GC091  2.41500000      16330.000000
21  204182.SH   20200804         GC182  2.25800000         80.000000
22  206001.SH   20200804          R001  4.00300000      66518.000000
23  206007.SH   20200804          R007  4.36600000     530473.000000
24  206014.SH   20200804          R014  5.16900000     344245.000000
25  206021.SH   20200804          R021  5.97600000      17976.000000
26  206030.SH   20200804           R1M  5.33200000      56671.000000
27  206090.SH   20200804           R3M  7.59900000       9285.000000
28  207007.SH   20200804        TPR007  2.29900000      37500.000000
29   DR001.IB   20200804         DR001  1.90740000  196463895.000000
30   DR007.IB   20200804         DR007  2.11440000    8751142.000000
31   DR014.IB   20200804         DR014  1.99320000    2810816.000000
32   DR021.IB   20200804         DR021  2.08610000    1800794.000000
33    DR1M.IB   20200804          DR1M  2.02160000     239369.000000
34    DR3M.IB   20200804          DR3M  2.58500000      49956.000000
35    DR6M.IB   20200804          DR6M  2.60000000      10000.000000
36   OR001.IB   20200804         OR001  1.91850000    2677840.000000
37   OR007.IB   20200804         OR007  2.05950000     358750.000000
38   OR014.IB   20200804         OR014  2.41020000     129650.000000
39   OR021.IB   20200804         OR021  1.76630000      42000.000000
40    OR1M.IB   20200804          OR1M  2.36910000      34000.000000
41    R001.IB   20200804          R001  1.96000000  350750823.000000
42    R007.IB   20200804          R007  2.17850000   42502804.000000
43    R014.IB   20200804          R014  2.24390000    8123663.000000
44    R021.IB   20200804          R021  1.97400000    6072093.000000
45     R1M.IB   20200804           R1M  2.44950000    1163185.000000
46     R2M.IB   20200804           R2M  3.91140000      37170.000000
47     R3M.IB   20200804           R3M  2.92950000      88436.000000
48     R4M.IB   20200804           R4M  6.50000000       1750.000000
49     R6M.IB   20200804           R6M  2.60000000      10000.000000
```

### reference/接口文档/做市借券交易汇总(停).md

# 做市借券交易汇总(停）

**文档ID**: 334
**原始链接**: https://tushare.pro/document/2?doc_id=334

---

## 做市借券交易汇总

接口：slb_len_mm描述：做市借券交易汇总限量：单次最大可以提取5000行数据，可循环获取所有历史积分：2000积分每分钟请求200次，5000积分500次请求

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（YYYYMMDD格式，下同）</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期（YYYYMMDD）</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>ope_inv</td>
<td>float</td>
<td>Y</td>
<td>期初余量(万股)</td>
</tr>
<tr>
<td>lent_qnt</td>
<td>float</td>
<td>Y</td>
<td>融出数量(万股)</td>
</tr>
<tr>
<td>cls_inv</td>
<td>float</td>
<td>Y</td>
<td>期末余量(万股)</td>
</tr>
<tr>
<td>end_bal</td>
<td>float</td>
<td>Y</td>
<td>期末余额(万元)</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

df = pro.slb_len_mm(trade_date='20240620')


```

数据示例

```
    trade_date    ts_code   name     ope_inv lent_qnt cls_inv  end_bal
0     20240620  688002.SH   睿创微纳   18.49     None   18.49   558.21
1     20240620  688005.SH   容百科技   12.24     None   12.24   309.06
2     20240620  688006.SH   杭可科技    6.92     None    6.92   129.89
3     20240620  688007.SH   光峰科技    9.66     None    9.66   167.99
4     20240620  688008.SH   澜起科技   38.13     None   38.13  2138.33
..         ...        ...    ...     ...      ...     ...      ...
126   20240620  688789.SH   宏华数科    1.49     None    1.49   155.14
127   20240620  688798.SH  XD艾为电    3.41     None    3.41   200.54
128   20240620  688819.SH   天能股份   15.77     None   15.77   395.51
129   20240620  688981.SH   中芯国际   57.08     None   57.08  2785.50
130   20240620  689009.SH   九号公司   12.84     None   12.84   535.81

```

### reference/接口文档/全国电影剧本备案数据.md

# 全国电影剧本备案数据

**文档ID**: 156
**原始链接**: https://tushare.pro/document/2?doc_id=156

---

## 全国电影剧本备案数据

接口：film_record描述：获取全国电影剧本备案的公示数据限量：单次最大500，总量不限制数据权限：用户需要至少120积分才可以调取，积分越多调取频次越高，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ann_date</td>
<td>str</td>
<td>N</td>
<td>公布日期 （至少输入一个参数，格式：YYYYMMDD，日期不连续，定期公布）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>rec_no</td>
<td>str</td>
<td>Y</td>
<td>备案号</td>
</tr>
<tr>
<td>film_name</td>
<td>str</td>
<td>Y</td>
<td>影片名称</td>
</tr>
<tr>
<td>rec_org</td>
<td>str</td>
<td>Y</td>
<td>备案单位</td>
</tr>
<tr>
<td>script_writer</td>
<td>str</td>
<td>Y</td>
<td>编剧</td>
</tr>
<tr>
<td>rec_result</td>
<td>str</td>
<td>Y</td>
<td>备案结果</td>
</tr>
<tr>
<td>rec_area</td>
<td>str</td>
<td>Y</td>
<td>备案地（备案时间）</td>
</tr>
<tr>
<td>classified</td>
<td>str</td>
<td>Y</td>
<td>影片分类</td>
</tr>
<tr>
<td>date_range</td>
<td>str</td>
<td>Y</td>
<td>备案日期区间</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>Y</td>
<td>备案结果发布时间</td>
</tr>
</tbody></table>
接口使用

```
pro = ts.pro_api()
#或者
#pro = ts.pro_api('your token')

df = pro.film_record(start_date='20181014', end_date='20181214')
```

数据示例

### reference/接口文档/全国电视剧备案公示数据.md

# 全国电视剧备案公示数据

**文档ID**: 180
**原始链接**: https://tushare.pro/document/2?doc_id=180

---

## 全国拍摄制作电视剧备案公示数据

接口：teleplay_record描述：获取2009年以来全国拍摄制作电视剧备案公示数据限量：单次最大1000，总量不限制数据权限：用户需要至少积分600才可以调取，积分越多调取频次越高，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>report_date</td>
<td>str</td>
<td>N</td>
<td>备案月份（YYYYMM）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>备案开始月份（YYYYMM）</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>备案结束月份（YYYYMM）</td>
</tr>
<tr>
<td>org</td>
<td>str</td>
<td>N</td>
<td>备案机构</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>N</td>
<td>电视剧名称</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>电视剧名称</td>
</tr>
<tr>
<td>classify</td>
<td>str</td>
<td>Y</td>
<td>题材</td>
</tr>
<tr>
<td>types</td>
<td>str</td>
<td>Y</td>
<td>体裁</td>
</tr>
<tr>
<td>org</td>
<td>str</td>
<td>Y</td>
<td>报备机构</td>
</tr>
<tr>
<td>report_date</td>
<td>str</td>
<td>Y</td>
<td>报备时间</td>
</tr>
<tr>
<td>license_key</td>
<td>str</td>
<td>Y</td>
<td>许可证号</td>
</tr>
<tr>
<td>episodes</td>
<td>str</td>
<td>Y</td>
<td>集数</td>
</tr>
<tr>
<td>shooting_date</td>
<td>str</td>
<td>Y</td>
<td>拍摄时间</td>
</tr>
<tr>
<td>prod_cycle</td>
<td>str</td>
<td>Y</td>
<td>制作周期</td>
</tr>
<tr>
<td>content</td>
<td>str</td>
<td>Y</td>
<td>内容提要</td>
</tr>
<tr>
<td>pro_opi</td>
<td>str</td>
<td>Y</td>
<td>省级管理部门备案意见</td>
</tr>
<tr>
<td>dept_opi</td>
<td>str</td>
<td>Y</td>
<td>相关部门意见</td>
</tr>
<tr>
<td>remarks</td>
<td>str</td>
<td>Y</td>
<td>备注</td>
</tr>
</tbody></table>
接口使用

```
pro = ts.pro_api()

#按备案月份查询
df = pro.teleplay_record(report_date='201905')

df = pro.teleplay_record(start_date='201905', end_date='201906')

#按备案机构查询
df = pro.teleplay_record(org='上海新文化传媒集团股份有限公司')

#按电视剧名称查询
df = pro.teleplay_record(name='三体')
```

数据样例

```
       name classify types                 org report_date  license_key  \
0   新大头儿子和小头爸爸Ⅳ     当代青少    喜剧      怡光国际经济文化集团有限公司      201905       甲第260号   
1          两岸青年     当代都市    一般            九洲音像出版公司      201905       甲第045号   
2          温暖如冰     当代都市    一般        北京雅泽文化发展有限公司      201905   （京）字第7270号   
3        从开始到现在     当代都市    一般         北京好故事影业有限公司      201905  （京）字第13150号   
4      黑咖啡也可以很甜     当代都市    一般          北京版映科技有限公司      201905   （京）字第8580号   
5         社工服务社     当代都市    一般        北京天沐文化传媒有限公司      201905  （京）字第07874号   
6          出水牡丹     当代都市    一般    北京天星亿源影视文化股份有限公司      201905   （京）字第1113号   
7        了不起的女孩     当代都市    一般         北京爱奇艺科技有限公司      201905  （京）字第01938号   
8      年轻的朋友来相会     当代都市    一般      北京主题传奇文化传媒有限公司      201905   （京）字第6101号   
9         京杭大运河     近代革命    一般      北京东方视辉影视传媒有限公司      201905   （京）字第9703号   
10          航天梦     当代其它    一般      北京亿铭方略文化传媒有限公司      201905  （京）字第13069号   
11         裁剪人生     当代都市    一般      北京紫葩国际文化传媒有限公司      201905  （京）字第08683号   
12      爱情是碗油泼面     当代都市    一般          北京版映科技有限公司      201905   （京）字第8580号   
13        流动紫禁城     近代传奇    一般      北京华谊兄弟娱乐投资有限公司      201905   （京）字第2217号   
14           大海     当代都市    一般      北京兄弟映画影视传媒有限公司      201905   （京）字第1805号   
15         浑河之魂     近代革命    一般      北京凌云飞扬文化传媒有限公司      201905   （京）字第3814号   
16         允许回忆     当代都市    一般  昆仑映画影视文化传媒（北京）有限公司      201905   （京）字第2793号   
17         四十而获     当代都市    一般    北京十分乐观影视文化传媒有限公司      201905  （京）字第08259号   
18     像爱人一样拥抱你     当代都市    一般       北京思德睿文化传媒有限公司      201905   （京）字第6317号   


   episodes shooting_date prod_cycle  \
0        50        2019.6        3个月   
1        40        2019.3       10个月   
2        30       2020.12        4个月   
3        45       2019.12       18个月   
4        20        2019.1        3个月   
5        40       2019.11       24个月   
6        46        2019.8       12个月   
7        36        2019.4        5个月   
8        36       2019.11        5个月   
9        51        2019.8        9个月   
10       40        2019.9        6个月   
11       30        2019.8        7个月   
12       20        2019.9        3个月   
13       46        2019.1       12个月   
14       40       2019.12        6个月   
15       45        2019.1       12个月   
16       36        2019.8        3个月   
17       40       2019.12        3个月   
18       40        2020.6       18个月   

                content             pro_opi  \
0   在本部中快乐的大头儿子仍旧过着幸福的生活，温柔贤淑的围裙妈妈、风趣幽默的小头爸爸一如既往地伴...  同意备案，报请总局电视剧管理司公示。   
1   大陆惠台政策的推行，掀起了台湾同胞到大陆求职创业的热潮。顺应热潮，刘欣然等一批台湾青年来到了...  同意备案，报请总局电视剧管理司公示。   
2   九十年代末，因父亲失业，八岁的赵晓臻不得不放弃芭蕾，进入体校。由于自身条件较好，经过几年刻苦...  同意备案，报请总局电视剧管理司公示。   
3   苏白和石普生1985年的同一天出生在北京人民医院。十年后，苏母的突然遇难、苏父因无法承受压力...  同意备案，报请总局电视剧管理司公示。   
4   阳光帅气的杜新尧是一家咖啡店做甜品师，甜美可爱的音乐主播宫海默是这家店的常客。杜新尧被宫海默...  同意备案，报请总局电视剧管理司公示。   
5   广州滨江大学工商管理系的马路在毕业后机缘巧合下来到深圳一家社工组织当社工，通过一年时间马路从...  同意备案，报请总局电视剧管理司公示。   
6   原某市花样游泳队主力队员李丹退役后出任该市花样游泳队的主教练，并把一个叫美美的17岁姑娘带进...  同意备案，报请总局电视剧管理司公示。   
7   陆可和沈思怡是两个性格迥异的女孩却是对方最亲密的朋友。毕业时两人因沈思怡霸道的性格关系破裂，...  同意备案，报请总局电视剧管理司公示。   
8   1980年，来自祖国天南海北的六个年轻人走进同一所大学，成为了同届同学。但就在大学第二年，同...  同意备案，报请总局电视剧管理司公示。   
9   京杭大运河上的北通州，连家船商贩天惠民从嘉兴南湖带商人到枣庄时受伤，回通州以看护燃灯塔为生。...  同意备案，报请总局电视剧管理司公示。   
10  半个世纪以来，以任新华为代表的航天人，他们在中国一穷二白的基础上，经历种种坎坷，克服重重困难...  同意备案，报请总局电视剧管理司公示。   
11  阿朵平静而快乐的生活，被彻底打破了。阿朵得知已过世的自己崇拜喜爱的阿莎姨是自己的生母。对母亲...  同意备案，报请总局电视剧管理司公示。   
12  北漂三年的小米回到了自己的老家西安，并不能很好的适应这里的一切。找了一个多月的工作，高不成低...  同意备案，报请总局电视剧管理司公示。   
13  1932年，日本人逼近平津，珍藏在故宫内的数以百万计的国宝将落入敌手。院长易培基和副院长马衡...  同意备案，报请总局电视剧管理司公示。   
14  大学乐团的小提琴手林曦悦自小学习小提琴，却因为父亲的去世，中断了音乐之路。机缘巧合参与了乐爱...  同意备案，报请总局电视剧管理司公示。   
15  史新幼年时，与义父柳雄及义妹柳月相依为命，后与柳月结为夫妻并双双加入抗日队伍。在一次战斗中，...  同意备案，报请总局电视剧管理司公示。   
16  2005年9月，九中十六班迎来了又一届高一新生，体育特长生江向云，喜欢画漫画的山临青，各科全...  同意备案，报请总局电视剧管理司公示。   
17  四个步入40岁的中年男性在面对生活中的种种压力，深陷中年危机。马丁在健康与事业受到双重打击后...  同意备案，报请总局电视剧管理司公示。   
18  岳柯、任朗、施丞宇是同住在一个屋檐下的室友，三个男人都将面临而立之年的到来，然而一个夜晚打破...  同意备案，报请总局电视剧管理司公示。   
```

### reference/接口文档/全球财经事件.md

# 全球财经事件

**文档ID**: 233
**原始链接**: https://tushare.pro/document/2?doc_id=233

---

## 财经日历

接口：eco_cal描述：获取全球财经日历、包括经济事件数据更新限量：单次最大获取100行数据积分：2000积分可调取

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>N</td>
<td>日期（YYYYMMDD格式）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>currency</td>
<td>str</td>
<td>N</td>
<td>货币代码</td>
</tr>
<tr>
<td>country</td>
<td>str</td>
<td>N</td>
<td>国家（比如：中国、美国）</td>
</tr>
<tr>
<td>event</td>
<td>str</td>
<td>N</td>
<td>事件 （支持模糊匹配： *非农*）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>Y</td>
<td>日期</td>
</tr>
<tr>
<td>time</td>
<td>str</td>
<td>Y</td>
<td>时间</td>
</tr>
<tr>
<td>currency</td>
<td>str</td>
<td>Y</td>
<td>货币代码</td>
</tr>
<tr>
<td>country</td>
<td>str</td>
<td>Y</td>
<td>国家</td>
</tr>
<tr>
<td>event</td>
<td>str</td>
<td>Y</td>
<td>经济事件</td>
</tr>
<tr>
<td>value</td>
<td>str</td>
<td>Y</td>
<td>今值</td>
</tr>
<tr>
<td>pre_value</td>
<td>str</td>
<td>Y</td>
<td>前值</td>
</tr>
<tr>
<td>fore_value</td>
<td>str</td>
<td>Y</td>
<td>预测值</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()


#获取指定日期全球经济日历
df = pro.eco_cal(date='20200403')


#获取中国经济事件
df = pro.eco_cal(country='中国')

#获取美国非农数据
df = pro.eco_cal(event='美国季调后非农*', fields='date,time,country,event,value,pre_value,fore_value')

```

数据示例

```
    date      time    country                   event         value pre_value fore_value
0   20200410  09:30      中国      中国PPI年率(%)(年度)(三月)           -0.4%      -1.1%
1   20200410  09:30      中国      中国CPI月率(%)(月度)(三月)            0.8%      -0.7%
2   20200410  09:30      中国      中国CPI年率(%)(年度)(三月)            5.2%       4.9%
3   20200407  15:00      中国              中国外汇储备(美元)          3.107T           
4   20200403  09:45      中国          中国财新服务业PMI(三月)  43.0      26.5           
..       ...    ...     ...                     ...   ...       ...        ...
95  20200229  09:00      中国         中国官方非制造业PMI(二月)  29.6      54.1           
96  20200229  09:00      中国          中国官方制造业PMI(二月)  35.7      50.0       46.0
97  20200229  09:00      中国           中国官方综合PMI(二月)  28.9      53.0           
98  20200308  00:17      中国           中国贸易帐(美元)(二月)          47.21B     12.75B
99  20200308  00:17      中国  中国进口年率-美元计价(%)(年度)(二月)           16.5%      -9.0%
```

美国非农数据：

```
    date       time   country              event                 value pre_value fore_value
0   20200403  20:30      美国  美国季调后非农就业人口变动(三月)  -701K      275K      -100K
1   20200403  20:30      美国  美国季调后非农就业人口变动(三月)             273K      -100K
2   20200403  20:30      美国  美国季调后非农就业人口变动(三月)             273K      -124K
3   20200403  20:30      美国  美国季调后非农就业人口变动(三月)             273K      -100K
4   20200403  20:30      美国  美国季调后非农就业人口变动(三月)             273K      -123K
..       ...    ...     ...                ...    ...       ...        ...
95  20190308  21:30      美国  美国季调后非农就业人口变动(二月)             304K       181K
96  20190308  21:30      美国  美国季调后非农就业人口变动(二月)             304K       180K
97  20190308  21:30      美国  美国季调后非农就业人口变动(二月)             304K       185K
98  20190308  21:30      美国  美国季调后非农就业人口变动(二月)             304K       180K
99  20190308  21:30      美国  美国季调后非农就业人口变动(二月)             304K       185K
```

### reference/接口文档/分红送股数据.md

# 分红送股数据

**文档ID**: 103
**原始链接**: https://tushare.pro/document/2?doc_id=103

---

## 分红送股

接口：dividend描述：分红送股数据权限：用户需要至少2000积分才可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>N</td>
<td>公告日</td>
</tr>
<tr>
<td>record_date</td>
<td>str</td>
<td>N</td>
<td>股权登记日期</td>
</tr>
<tr>
<td>ex_date</td>
<td>str</td>
<td>N</td>
<td>除权除息日</td>
</tr>
<tr>
<td>imp_ann_date</td>
<td>str</td>
<td>N</td>
<td>实施公告日</td>
</tr>
</tbody></table>
以上参数至少有一个不能为空

输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS代码</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>Y</td>
<td>分红年度</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>Y</td>
<td>预案公告日</td>
</tr>
<tr>
<td>div_proc</td>
<td>str</td>
<td>Y</td>
<td>实施进度</td>
</tr>
<tr>
<td>stk_div</td>
<td>float</td>
<td>Y</td>
<td>每股送转</td>
</tr>
<tr>
<td>stk_bo_rate</td>
<td>float</td>
<td>Y</td>
<td>每股送股比例</td>
</tr>
<tr>
<td>stk_co_rate</td>
<td>float</td>
<td>Y</td>
<td>每股转增比例</td>
</tr>
<tr>
<td>cash_div</td>
<td>float</td>
<td>Y</td>
<td>每股分红（税后）</td>
</tr>
<tr>
<td>cash_div_tax</td>
<td>float</td>
<td>Y</td>
<td>每股分红（税前）</td>
</tr>
<tr>
<td>record_date</td>
<td>str</td>
<td>Y</td>
<td>股权登记日</td>
</tr>
<tr>
<td>ex_date</td>
<td>str</td>
<td>Y</td>
<td>除权除息日</td>
</tr>
<tr>
<td>pay_date</td>
<td>str</td>
<td>Y</td>
<td>派息日</td>
</tr>
<tr>
<td>div_listdate</td>
<td>str</td>
<td>Y</td>
<td>红股上市日</td>
</tr>
<tr>
<td>imp_ann_date</td>
<td>str</td>
<td>Y</td>
<td>实施公告日</td>
</tr>
<tr>
<td>base_date</td>
<td>str</td>
<td>N</td>
<td>基准日</td>
</tr>
<tr>
<td>base_share</td>
<td>float</td>
<td>N</td>
<td>基准股本（万）</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

df = pro.dividend(ts_code='600848.SH', fields='ts_code,div_proc,stk_div,record_date,ex_date')

```

数据样例

```

             ts_code div_proc  stk_div record_date   ex_date
    0  600848.SH       实施     0.10    19950606  19950607
    1  600848.SH       实施     0.10    19970707  19970708
    2  600848.SH       实施     0.15    19960701  19960702
    3  600848.SH       实施     0.10    19980706  19980707
    4  600848.SH       预案     0.00        None      None
    5  600848.SH       实施     0.00    20180522  20180523
    

```

### reference/接口文档/利润表.md

# 利润表

**文档ID**: 33
**原始链接**: https://tushare.pro/document/2?doc_id=33

---

## 利润表

接口：income，可以通过数据工具调试和查看数据。描述：获取上市公司财务利润表数据积分：用户需要至少2000积分才可以调取，具体请参阅积分获取办法提示：当前接口只能按单只股票获取其历史数据，如果需要获取某一季度全部上市公司数据，请使用income_vip接口（参数一致），需积攒5000积分。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>N</td>
<td>公告日期（YYYYMMDD格式，下同）</td>
</tr>
<tr>
<td>f_ann_date</td>
<td>str</td>
<td>N</td>
<td>实际公告日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>公告开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>公告结束日期</td>
</tr>
<tr>
<td>period</td>
<td>str</td>
<td>N</td>
<td>报告期(每个季度最后一天的日期，比如20171231表示年报，20170630半年报，20170930三季报)</td>
</tr>
<tr>
<td>report_type</td>
<td>str</td>
<td>N</td>
<td>报告类型，参考文档最下方说明</td>
</tr>
<tr>
<td>comp_type</td>
<td>str</td>
<td>N</td>
<td>公司类型（1一般工商业2银行3保险4证券）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>Y</td>
<td>公告日期</td>
</tr>
<tr>
<td>f_ann_date</td>
<td>str</td>
<td>Y</td>
<td>实际公告日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>Y</td>
<td>报告期</td>
</tr>
<tr>
<td>report_type</td>
<td>str</td>
<td>Y</td>
<td>报告类型 见底部表</td>
</tr>
<tr>
<td>comp_type</td>
<td>str</td>
<td>Y</td>
<td>公司类型(1一般工商业2银行3保险4证券)</td>
</tr>
<tr>
<td>end_type</td>
<td>str</td>
<td>Y</td>
<td>报告期类型</td>
</tr>
<tr>
<td>basic_eps</td>
<td>float</td>
<td>Y</td>
<td>基本每股收益</td>
</tr>
<tr>
<td>diluted_eps</td>
<td>float</td>
<td>Y</td>
<td>稀释每股收益</td>
</tr>
<tr>
<td>total_revenue</td>
<td>float</td>
<td>Y</td>
<td>营业总收入</td>
</tr>
<tr>
<td>revenue</td>
<td>float</td>
<td>Y</td>
<td>营业收入</td>
</tr>
<tr>
<td>int_income</td>
<td>float</td>
<td>Y</td>
<td>利息收入</td>
</tr>
<tr>
<td>prem_earned</td>
<td>float</td>
<td>Y</td>
<td>已赚保费</td>
</tr>
<tr>
<td>comm_income</td>
<td>float</td>
<td>Y</td>
<td>手续费及佣金收入</td>
</tr>
<tr>
<td>n_commis_income</td>
<td>float</td>
<td>Y</td>
<td>手续费及佣金净收入</td>
</tr>
<tr>
<td>n_oth_income</td>
<td>float</td>
<td>Y</td>
<td>其他经营净收益</td>
</tr>
<tr>
<td>n_oth_b_income</td>
<td>float</td>
<td>Y</td>
<td>加:其他业务净收益</td>
</tr>
<tr>
<td>prem_income</td>
<td>float</td>
<td>Y</td>
<td>保险业务收入</td>
</tr>
<tr>
<td>out_prem</td>
<td>float</td>
<td>Y</td>
<td>减:分出保费</td>
</tr>
<tr>
<td>une_prem_reser</td>
<td>float</td>
<td>Y</td>
<td>提取未到期责任准备金</td>
</tr>
<tr>
<td>reins_income</td>
<td>float</td>
<td>Y</td>
<td>其中:分保费收入</td>
</tr>
<tr>
<td>n_sec_tb_income</td>
<td>float</td>
<td>Y</td>
<td>代理买卖证券业务净收入</td>
</tr>
<tr>
<td>n_sec_uw_income</td>
<td>float</td>
<td>Y</td>
<td>证券承销业务净收入</td>
</tr>
<tr>
<td>n_asset_mg_income</td>
<td>float</td>
<td>Y</td>
<td>受托客户资产管理业务净收入</td>
</tr>
<tr>
<td>oth_b_income</td>
<td>float</td>
<td>Y</td>
<td>其他业务收入</td>
</tr>
<tr>
<td>fv_value_chg_gain</td>
<td>float</td>
<td>Y</td>
<td>加:公允价值变动净收益</td>
</tr>
<tr>
<td>invest_income</td>
<td>float</td>
<td>Y</td>
<td>加:投资净收益</td>
</tr>
<tr>
<td>ass_invest_income</td>
<td>float</td>
<td>Y</td>
<td>其中:对联营企业和合营企业的投资收益</td>
</tr>
<tr>
<td>forex_gain</td>
<td>float</td>
<td>Y</td>
<td>加:汇兑净收益</td>
</tr>
<tr>
<td>total_cogs</td>
<td>float</td>
<td>Y</td>
<td>营业总成本</td>
</tr>
<tr>
<td>oper_cost</td>
<td>float</td>
<td>Y</td>
<td>减:营业成本</td>
</tr>
<tr>
<td>int_exp</td>
<td>float</td>
<td>Y</td>
<td>减:利息支出</td>
</tr>
<tr>
<td>comm_exp</td>
<td>float</td>
<td>Y</td>
<td>减:手续费及佣金支出</td>
</tr>
<tr>
<td>biz_tax_surchg</td>
<td>float</td>
<td>Y</td>
<td>减:营业税金及附加</td>
</tr>
<tr>
<td>sell_exp</td>
<td>float</td>
<td>Y</td>
<td>减:销售费用</td>
</tr>
<tr>
<td>admin_exp</td>
<td>float</td>
<td>Y</td>
<td>减:管理费用</td>
</tr>
<tr>
<td>fin_exp</td>
<td>float</td>
<td>Y</td>
<td>减:财务费用</td>
</tr>
<tr>
<td>assets_impair_loss</td>
<td>float</td>
<td>Y</td>
<td>减:资产减值损失</td>
</tr>
<tr>
<td>prem_refund</td>
<td>float</td>
<td>Y</td>
<td>退保金</td>
</tr>
<tr>
<td>compens_payout</td>
<td>float</td>
<td>Y</td>
<td>赔付总支出</td>
</tr>
<tr>
<td>reser_insur_liab</td>
<td>float</td>
<td>Y</td>
<td>提取保险责任准备金</td>
</tr>
<tr>
<td>div_payt</td>
<td>float</td>
<td>Y</td>
<td>保户红利支出</td>
</tr>
<tr>
<td>reins_exp</td>
<td>float</td>
<td>Y</td>
<td>分保费用</td>
</tr>
<tr>
<td>oper_exp</td>
<td>float</td>
<td>Y</td>
<td>营业支出</td>
</tr>
<tr>
<td>compens_payout_refu</td>
<td>float</td>
<td>Y</td>
<td>减:摊回赔付支出</td>
</tr>
<tr>
<td>insur_reser_refu</td>
<td>float</td>
<td>Y</td>
<td>减:摊回保险责任准备金</td>
</tr>
<tr>
<td>reins_cost_refund</td>
<td>float</td>
<td>Y</td>
<td>减:摊回分保费用</td>
</tr>
<tr>
<td>other_bus_cost</td>
<td>float</td>
<td>Y</td>
<td>其他业务成本</td>
</tr>
<tr>
<td>operate_profit</td>
<td>float</td>
<td>Y</td>
<td>营业利润</td>
</tr>
<tr>
<td>non_oper_income</td>
<td>float</td>
<td>Y</td>
<td>加:营业外收入</td>
</tr>
<tr>
<td>non_oper_exp</td>
<td>float</td>
<td>Y</td>
<td>减:营业外支出</td>
</tr>
<tr>
<td>nca_disploss</td>
<td>float</td>
<td>Y</td>
<td>其中:减:非流动资产处置净损失</td>
</tr>
<tr>
<td>total_profit</td>
<td>float</td>
<td>Y</td>
<td>利润总额</td>
</tr>
<tr>
<td>income_tax</td>
<td>float</td>
<td>Y</td>
<td>所得税费用</td>
</tr>
<tr>
<td>n_income</td>
<td>float</td>
<td>Y</td>
<td>净利润(含少数股东损益)</td>
</tr>
<tr>
<td>n_income_attr_p</td>
<td>float</td>
<td>Y</td>
<td>净利润(不含少数股东损益)</td>
</tr>
<tr>
<td>minority_gain</td>
<td>float</td>
<td>Y</td>
<td>少数股东损益</td>
</tr>
<tr>
<td>oth_compr_income</td>
<td>float</td>
<td>Y</td>
<td>其他综合收益</td>
</tr>
<tr>
<td>t_compr_income</td>
<td>float</td>
<td>Y</td>
<td>综合收益总额</td>
</tr>
<tr>
<td>compr_inc_attr_p</td>
<td>float</td>
<td>Y</td>
<td>归属于母公司(或股东)的综合收益总额</td>
</tr>
<tr>
<td>compr_inc_attr_m_s</td>
<td>float</td>
<td>Y</td>
<td>归属于少数股东的综合收益总额</td>
</tr>
<tr>
<td>ebit</td>
<td>float</td>
<td>Y</td>
<td>息税前利润</td>
</tr>
<tr>
<td>ebitda</td>
<td>float</td>
<td>Y</td>
<td>息税折旧摊销前利润</td>
</tr>
<tr>
<td>insurance_exp</td>
<td>float</td>
<td>Y</td>
<td>保险业务支出</td>
</tr>
<tr>
<td>undist_profit</td>
<td>float</td>
<td>Y</td>
<td>年初未分配利润</td>
</tr>
<tr>
<td>distable_profit</td>
<td>float</td>
<td>Y</td>
<td>可分配利润</td>
</tr>
<tr>
<td>rd_exp</td>
<td>float</td>
<td>Y</td>
<td>研发费用</td>
</tr>
<tr>
<td>fin_exp_int_exp</td>
<td>float</td>
<td>Y</td>
<td>财务费用:利息费用</td>
</tr>
<tr>
<td>fin_exp_int_inc</td>
<td>float</td>
<td>Y</td>
<td>财务费用:利息收入</td>
</tr>
<tr>
<td>transfer_surplus_rese</td>
<td>float</td>
<td>Y</td>
<td>盈余公积转入</td>
</tr>
<tr>
<td>transfer_housing_imprest</td>
<td>float</td>
<td>Y</td>
<td>住房周转金转入</td>
</tr>
<tr>
<td>transfer_oth</td>
<td>float</td>
<td>Y</td>
<td>其他转入</td>
</tr>
<tr>
<td>adj_lossgain</td>
<td>float</td>
<td>Y</td>
<td>调整以前年度损益</td>
</tr>
<tr>
<td>withdra_legal_surplus</td>
<td>float</td>
<td>Y</td>
<td>提取法定盈余公积</td>
</tr>
<tr>
<td>withdra_legal_pubfund</td>
<td>float</td>
<td>Y</td>
<td>提取法定公益金</td>
</tr>
<tr>
<td>withdra_biz_devfund</td>
<td>float</td>
<td>Y</td>
<td>提取企业发展基金</td>
</tr>
<tr>
<td>withdra_rese_fund</td>
<td>float</td>
<td>Y</td>
<td>提取储备基金</td>
</tr>
<tr>
<td>withdra_oth_ersu</td>
<td>float</td>
<td>Y</td>
<td>提取任意盈余公积金</td>
</tr>
<tr>
<td>workers_welfare</td>
<td>float</td>
<td>Y</td>
<td>职工奖金福利</td>
</tr>
<tr>
<td>distr_profit_shrhder</td>
<td>float</td>
<td>Y</td>
<td>可供股东分配的利润</td>
</tr>
<tr>
<td>prfshare_payable_dvd</td>
<td>float</td>
<td>Y</td>
<td>应付优先股股利</td>
</tr>
<tr>
<td>comshare_payable_dvd</td>
<td>float</td>
<td>Y</td>
<td>应付普通股股利</td>
</tr>
<tr>
<td>capit_comstock_div</td>
<td>float</td>
<td>Y</td>
<td>转作股本的普通股股利</td>
</tr>
<tr>
<td>net_after_nr_lp_correct</td>
<td>float</td>
<td>N</td>
<td>扣除非经常性损益后的净利润（更正前）</td>
</tr>
<tr>
<td>credit_impa_loss</td>
<td>float</td>
<td>N</td>
<td>信用减值损失</td>
</tr>
<tr>
<td>net_expo_hedging_benefits</td>
<td>float</td>
<td>N</td>
<td>净敞口套期收益</td>
</tr>
<tr>
<td>oth_impair_loss_assets</td>
<td>float</td>
<td>N</td>
<td>其他资产减值损失</td>
</tr>
<tr>
<td>total_opcost</td>
<td>float</td>
<td>N</td>
<td>营业总成本（二）</td>
</tr>
<tr>
<td>amodcost_fin_assets</td>
<td>float</td>
<td>N</td>
<td>以摊余成本计量的金融资产终止确认收益</td>
</tr>
<tr>
<td>oth_income</td>
<td>float</td>
<td>N</td>
<td>其他收益</td>
</tr>
<tr>
<td>asset_disp_income</td>
<td>float</td>
<td>N</td>
<td>资产处置收益</td>
</tr>
<tr>
<td>continued_net_profit</td>
<td>float</td>
<td>N</td>
<td>持续经营净利润</td>
</tr>
<tr>
<td>end_net_profit</td>
<td>float</td>
<td>N</td>
<td>终止经营净利润</td>
</tr>
<tr>
<td>update_flag</td>
<td>str</td>
<td>Y</td>
<td>更新标识</td>
</tr>
</tbody></table>
接口使用说明

```

pro = ts.pro_api()

df = pro.income(ts_code='600000.SH', start_date='20180101', end_date='20180730', fields='ts_code,ann_date,f_ann_date,end_date,report_type,comp_type,basic_eps,diluted_eps')

```

获取某一季度全部股票数据

```

df = pro.income_vip(period='20181231',fields='ts_code,ann_date,f_ann_date,end_date,report_type,comp_type,basic_eps,diluted_eps')

```

数据样例

```
     ts_code  ann_date f_ann_date  end_date report_type comp_type  basic_eps  diluted_eps  \
0  600000.SH  20180428   20180428  20180331           1         2       0.46         0.46   
1  600000.SH  20180428   20180428  20180331           1         2       0.46         0.46   
2  600000.SH  20180428   20180428  20171231           1         2       1.84         1.84
    
    
    

```

主要报表类型说明

<table>
<thead>
<tr>
<th>代码</th>
<th>类型</th>
<th>说明</th>
</tr>
</thead>
<tbody><tr>
<td>1</td>
<td>合并报表</td>
<td>上市公司最新报表（默认）</td>
</tr>
<tr>
<td>2</td>
<td>单季合并</td>
<td>单一季度的合并报表</td>
</tr>
<tr>
<td>3</td>
<td>调整单季合并表</td>
<td>调整后的单季合并报表（如果有）</td>
</tr>
<tr>
<td>4</td>
<td>调整合并报表</td>
<td>本年度公布上年同期的财务报表数据，报告期为上年度</td>
</tr>
<tr>
<td>5</td>
<td>调整前合并报表</td>
<td>数据发生变更，将原数据进行保留，即调整前的原数据</td>
</tr>
<tr>
<td>6</td>
<td>母公司报表</td>
<td>该公司母公司的财务报表数据</td>
</tr>
<tr>
<td>7</td>
<td>母公司单季表</td>
<td>母公司的单季度表</td>
</tr>
<tr>
<td>8</td>
<td>母公司调整单季表</td>
<td>母公司调整后的单季表</td>
</tr>
<tr>
<td>9</td>
<td>母公司调整表</td>
<td>该公司母公司的本年度公布上年同期的财务报表数据</td>
</tr>
<tr>
<td>10</td>
<td>母公司调整前报表</td>
<td>母公司调整之前的原始财务报表数据</td>
</tr>
<tr>
<td>11</td>
<td>母公司调整前合并报表</td>
<td>母公司调整之前合并报表原数据</td>
</tr>
<tr>
<td>12</td>
<td>母公司调整前报表</td>
<td>母公司报表发生变更前保留的原数据</td>
</tr>
</tbody></table>

### reference/接口文档/券商月度金股.md

# 券商月度金股

**文档ID**: 267
**原始链接**: https://tushare.pro/document/2?doc_id=267

---

## 券商每月荐股

接口：broker_recommend描述：获取券商月度金股，一般1日~3日内更新当月数据限量：单次最大1000行数据，可循环提取积分：积分达到6000即可调用，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>month</td>
<td>str</td>
<td>Y</td>
<td>月度（YYYYMM）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>month</td>
<td>str</td>
<td>Y</td>
<td>月度</td>
</tr>
<tr>
<td>broker</td>
<td>str</td>
<td>Y</td>
<td>券商</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>股票简称</td>
</tr>
</tbody></table>
接口示例

```

#获取查询月份券商金股
df = pro.broker_recommend(month='202106')

```

数据示例

```
             month broker    ts_code  name
0    202106   东兴证券  000066.SZ  中国长城
1    202106   东兴证券  000708.SZ  中信特钢
2    202106   东兴证券  002304.SZ  洋河股份
3    202106   东兴证券  003816.SZ  中国广核
4    202106   东兴证券  300196.SZ  长海股份
..      ...    ...        ...   ...
263  202106   长城证券  600096.SH   云天化
264  202106   长城证券  600809.SH  山西汾酒
265  202106   长城证券  603596.SH   伯特利
266  202106   长城证券  603885.SH  吉祥航空
267  202106   长城证券  605068.SH  明新旭腾

```

### reference/接口文档/券商盈利预测数据.md

# 券商盈利预测数据

**文档ID**: 292
**原始链接**: https://tushare.pro/document/2?doc_id=292

---

## 卖方盈利预测数据

接口：report_rc描述：获取券商（卖方）每天研报的盈利预测数据，数据从2010年开始，每晚19~22点更新当日数据限量：单次最大3000条，可分页和循环提取所有数据权限：本接口120积分可以试用，每天10次请求，正式权限需8000积分，每天可请求100000次，10000积分以上无总量限制。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>report_date</td>
<td>str</td>
<td>N</td>
<td>报告日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>报告开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>报告结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>report_date</td>
<td>str</td>
<td>Y</td>
<td>研报日期</td>
</tr>
<tr>
<td>report_title</td>
<td>str</td>
<td>Y</td>
<td>报告标题</td>
</tr>
<tr>
<td>report_type</td>
<td>str</td>
<td>Y</td>
<td>报告类型</td>
</tr>
<tr>
<td>classify</td>
<td>str</td>
<td>Y</td>
<td>报告分类</td>
</tr>
<tr>
<td>org_name</td>
<td>str</td>
<td>Y</td>
<td>机构名称</td>
</tr>
<tr>
<td>author_name</td>
<td>str</td>
<td>Y</td>
<td>作者</td>
</tr>
<tr>
<td>quarter</td>
<td>str</td>
<td>Y</td>
<td>预测报告期</td>
</tr>
<tr>
<td>op_rt</td>
<td>float</td>
<td>Y</td>
<td>预测营业收入（万元）</td>
</tr>
<tr>
<td>op_pr</td>
<td>float</td>
<td>Y</td>
<td>预测营业利润（万元）</td>
</tr>
<tr>
<td>tp</td>
<td>float</td>
<td>Y</td>
<td>预测利润总额（万元）</td>
</tr>
<tr>
<td>np</td>
<td>float</td>
<td>Y</td>
<td>预测净利润（万元）</td>
</tr>
<tr>
<td>eps</td>
<td>float</td>
<td>Y</td>
<td>预测每股收益（元）</td>
</tr>
<tr>
<td>pe</td>
<td>float</td>
<td>Y</td>
<td>预测市盈率</td>
</tr>
<tr>
<td>rd</td>
<td>float</td>
<td>Y</td>
<td>预测股息率</td>
</tr>
<tr>
<td>roe</td>
<td>float</td>
<td>Y</td>
<td>预测净资产收益率</td>
</tr>
<tr>
<td>ev_ebitda</td>
<td>float</td>
<td>Y</td>
<td>预测EV/EBITDA</td>
</tr>
<tr>
<td>rating</td>
<td>str</td>
<td>Y</td>
<td>卖方评级</td>
</tr>
<tr>
<td>max_price</td>
<td>float</td>
<td>Y</td>
<td>预测最高目标价</td>
</tr>
<tr>
<td>min_price</td>
<td>float</td>
<td>Y</td>
<td>预测最低目标价</td>
</tr>
<tr>
<td>imp_dg</td>
<td>str</td>
<td>N</td>
<td>机构关注度</td>
</tr>
<tr>
<td>create_time</td>
<td>datetime</td>
<td>N</td>
<td>TS数据更新时间</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

df = pro.report_rc(ts_code='', report_date='20220429')

```

数据样例

```
    ts_code        name      report_date   classify   org_name quarter     eps       pe
0     000733.SZ  振华科技    20220429     一般报告     安信证券  2024Q4  6.7800  14.2000
1     000858.SZ   五粮液    20220429     一般报告     华西证券  2022Q4  6.9800  23.7700
2     000858.SZ   五粮液    20220429     一般报告     华西证券  2023Q4  8.2200  20.1800
3     000858.SZ   五粮液    20220429     一般报告     华西证券  2024Q4  9.5800  17.3100
4     000858.SZ   五粮液    20220429     一般报告     信达证券  2022Q4  7.1100  23.3100
...         ...   ...         ...      ...      ...     ...     ...      ...
2552  688385.SH  复旦微电    20220429     一般报告     方正证券  2022Q4  0.9100  62.7000
2553  688385.SH  复旦微电    20220429     一般报告     方正证券  2023Q4  1.1600  49.1900
2554  688385.SH  复旦微电    20220429     一般报告     方正证券  2024Q4  1.5800  36.3200
2555  000733.SZ  振华科技    20220429     一般报告     安信证券  2022Q4  4.3000  22.4000
2556  000733.SZ  振华科技    20220429     一般报告     安信证券  2023Q4  5.4100  17.8000

```

### reference/接口文档/前十大流通股东.md

# 前十大流通股东

**文档ID**: 62
**原始链接**: https://tushare.pro/document/2?doc_id=62

---

## 前十大流通股东

接口：top10_floatholders描述：获取上市公司前十大流通股东数据积分：需2000积分以上才可以调取本接口，5000积分以上频次会更高

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS代码</td>
</tr>
<tr>
<td>period</td>
<td>str</td>
<td>N</td>
<td>报告期（YYYYMMDD格式，一般为每个季度最后一天）</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>N</td>
<td>公告日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>报告期开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>报告期结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>TS股票代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>公告日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>报告期</td>
</tr>
<tr>
<td>holder_name</td>
<td>str</td>
<td>股东名称</td>
</tr>
<tr>
<td>hold_amount</td>
<td>float</td>
<td>持有数量（股）</td>
</tr>
<tr>
<td>hold_ratio</td>
<td>float</td>
<td>占总股本比例(%)</td>
</tr>
<tr>
<td>hold_float_ratio</td>
<td>float</td>
<td>占流通股本比例(%)</td>
</tr>
<tr>
<td>hold_change</td>
<td>float</td>
<td>持股变动</td>
</tr>
<tr>
<td>holder_type</td>
<td>str</td>
<td>股东类型</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

df = pro.top10_floatholders(ts_code='600000.SH', start_date='20170101', end_date='20171231')

```

或者

```

df = pro.query('top10_floatholders', ts_code='600000.SH', start_date='20170101', end_date='20171231')

```

数据样例

```
     ts_code  ann_date  end_date                        holder_name   hold_amount
0  600000.SH  20180428  20171231  富德生命人寿保险股份有限公司-资本金  1.763232e+09
1  600000.SH  20180428  20171231          上海国际集团有限公司  5.489319e+09
2  600000.SH  20180428  20171231   富德生命人寿保险股份有限公司-传统  2.779437e+09
3  600000.SH  20180428  20171231        中国证券金融股份有限公司  1.216979e+09
4  600000.SH  20180428  20171231       梧桐树投资平台有限责任公司  8.861313e+08
5  600000.SH  20180428  20171231       上海上国投资产管理有限公司  1.395571e+09
6  600000.SH  20180428  20171231  富德生命人寿保险股份有限公司-万能H  1.270429e+09
7  600000.SH  20180428  20171231        上海国鑫投资发展有限公司  5.392559e+08
8  600000.SH  20180428  20171231      中央汇金资产管理有限责任公司  3.985214e+08
9  600000.SH  20180428  20171231      中国移动通信集团广东有限公司  5.334893e+09

```

### reference/接口文档/前十大股东.md

# 前十大股东

**文档ID**: 61
**原始链接**: https://tushare.pro/document/2?doc_id=61

---

## 前十大股东

接口：top10_holders描述：获取上市公司前十大股东数据，包括持有数量和比例等信息积分：需2000积分以上才可以调取本接口，5000积分以上频次会更高

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS代码</td>
</tr>
<tr>
<td>period</td>
<td>str</td>
<td>N</td>
<td>报告期（YYYYMMDD格式，一般为每个季度最后一天）</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>N</td>
<td>公告日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>报告期开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>报告期结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>TS股票代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>公告日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>报告期</td>
</tr>
<tr>
<td>holder_name</td>
<td>str</td>
<td>股东名称</td>
</tr>
<tr>
<td>hold_amount</td>
<td>float</td>
<td>持有数量（股）</td>
</tr>
<tr>
<td>hold_ratio</td>
<td>float</td>
<td>占总股本比例(%)</td>
</tr>
<tr>
<td>hold_float_ratio</td>
<td>float</td>
<td>占流通股本比例(%)</td>
</tr>
<tr>
<td>hold_change</td>
<td>float</td>
<td>持股变动</td>
</tr>
<tr>
<td>holder_type</td>
<td>str</td>
<td>股东类型</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

df = pro.top10_holders(ts_code='600000.SH', start_date='20170101', end_date='20171231')

```

或者

```

df = pro.query('top10_holders', ts_code='600000.SH', start_date='20170101', end_date='20171231')

```

数据样例

```
     ts_code  ann_date  end_date                        holder_name   hold_amount  hold_ratio
0  600000.SH  20180428  20171231   富德生命人寿保险股份有限公司-传统  2.779437e+09        9.47
1  600000.SH  20180428  20171231        上海国鑫投资发展有限公司  9.455690e+08        3.22
2  600000.SH  20180428  20171231  富德生命人寿保险股份有限公司-万能H  1.270429e+09        4.33
3  600000.SH  20180428  20171231  富德生命人寿保险股份有限公司-资本金  1.763232e+09        6.01
4  600000.SH  20180428  20171231          上海国际集团有限公司  6.331323e+09       21.57
5  600000.SH  20180428  20171231      中国移动通信集团广东有限公司  5.334893e+09       18.18
6  600000.SH  20180428  20171231        中国证券金融股份有限公司  1.216979e+09        4.15
7  600000.SH  20180428  20171231       梧桐树投资平台有限责任公司  8.861313e+08        3.02
8  600000.SH  20180428  20171231      中央汇金资产管理有限责任公司  3.985214e+08        1.36
9  600000.SH  20180428  20171231       上海上国投资产管理有限公司  1.395571e+09        4.75

```

### reference/接口文档/北交所新旧代码对照.md

# 北交所新旧代码对照

**文档ID**: 375
**原始链接**: https://tushare.pro/document/2?doc_id=375

---

## 北交所新旧代码对照表

接口：bse_mapping描述：获取北交所股票代码变更后新旧代码映射表数据限量：单次最大1000条（本接口总数据量300以内）积分：120积分即可调取

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>o_code</td>
<td>str</td>
<td>N</td>
<td>旧代码</td>
</tr>
<tr>
<td>n_code</td>
<td>str</td>
<td>N</td>
<td>新代码</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>o_code</td>
<td>str</td>
<td>Y</td>
<td>原代码</td>
</tr>
<tr>
<td>n_code</td>
<td>str</td>
<td>Y</td>
<td>新代码</td>
</tr>
<tr>
<td>list_date</td>
<td>str</td>
<td>Y</td>
<td>上市日期</td>
</tr>
</tbody></table>
接口示例

```

#获取方大新材新旧代码对照数据
df = pro.bse_mapping(o_code='838163.BJ')


#获取全部变更的股票代码对照表
df = pro.bse_mapping()


```

数据示例

```
      name     o_code   n_code    list_date
0  方大新材  838163.BJ  920163.BJ  20200727

```

### reference/接口文档/南华期货指数行情.md

# 南华期货指数行情

**文档ID**: 155
**原始链接**: https://tushare.pro/document/2?doc_id=155

---

## 南华期货指数日线行情

接口：index_daily描述：获取南华指数每日行情，指数行情也可以通过通用行情接口获取数据．权限：用户需要累积2000积分才可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>指数代码（南华期货指数以 .NH 结尾，具体请参考本文最下方）</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期 （日期格式：YYYYMMDD，下同）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>None</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>TS指数代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>交易日</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>收盘点位</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>开盘点位</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>最高点位</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>最低点位</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>昨日收盘点</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>涨跌点</td>
</tr>
<tr>
<td>pct_chg</td>
<td>float</td>
<td>涨跌幅</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>成交量（手）</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>成交额（千元）</td>
</tr>
</tbody></table>
接口使用

```

pro = ts.pro_api()

#获取南华沪铜指数
df = pro.index_daily(ts_code='CU.NH', start_date='20180101', end_date='20181201')


```

数据样例

```
    ts_code trade_date     close      open      high       low  pre_close  \
0     CU.NH   20181130  3928.773  3918.501  3928.773  3907.438   3916.130   
1     CU.NH   20181129  3916.130  3891.634  3936.675  3880.572   3894.005   
2     CU.NH   20181128  3894.005  3863.978  3895.585  3841.853   3862.398   
3     CU.NH   20181127  3862.398  3905.068  3906.648  3844.224   3895.585   
4     CU.NH   20181126  3895.585  3895.585  3907.438  3875.831   3903.487   
5     CU.NH   20181123  3903.487  3915.340  3937.465  3897.956   3916.920   
6     CU.NH   20181122  3916.920  3919.291  3927.983  3892.425   3904.277   
7     CU.NH   20181121  3904.277  3931.143  3950.898  3851.335   3917.710   
8     CU.NH   20181120  3917.710  3939.045  3953.268  3914.550   3933.514   
9     CU.NH   20181119  3933.514  3909.018  3944.577  3903.487   3917.710   
10    CU.NH   20181116  3917.710  3916.130  3932.724  3904.277   3912.969   
11    CU.NH   20181115  3912.969  3869.509  3917.710  3865.559   3857.657   
12    CU.NH   20181114  3857.657  3878.992  3899.536  3849.755   3879.782   
13    CU.NH   20181113  3879.782  3866.349  3882.152  3845.804   3865.559   
14    CU.NH   20181112  3865.559  3877.411  3884.523  3853.706   3886.103   
15    CU.NH   20181109  3886.103  3889.264  3916.130  3877.411   3901.117   
16    CU.NH   20181108  3901.117  3921.661  3926.402  3896.376   3909.018 

```

<table>
<thead>
<tr>
<th>指数代码</th>
<th>指数名称</th>
</tr>
</thead>
<tbody><tr>
<td>NHAI.NH</td>
<td>南华农产品指数</td>
</tr>
<tr>
<td>NHCI.NH</td>
<td>南华商品指数</td>
</tr>
<tr>
<td>NHECI.NH</td>
<td>南华能化指数</td>
</tr>
<tr>
<td>NHFI.NH</td>
<td>南华黑色指数</td>
</tr>
<tr>
<td>NHII.NH</td>
<td>南华工业品指数</td>
</tr>
<tr>
<td>NHMI.NH</td>
<td>南华金属指数</td>
</tr>
<tr>
<td>NHNFI.NH</td>
<td>南华有色金属</td>
</tr>
<tr>
<td>NHPMI.NH</td>
<td>南华贵金属指数</td>
</tr>
<tr>
<td>A.NH</td>
<td>南华连大豆指数</td>
</tr>
<tr>
<td>AG.NH</td>
<td>南华沪银指数</td>
</tr>
<tr>
<td>AL.NH</td>
<td>南华沪铝指数</td>
</tr>
<tr>
<td>AP.NH</td>
<td>南华郑苹果指数</td>
</tr>
<tr>
<td>AU.NH</td>
<td>南华沪黄金指数</td>
</tr>
<tr>
<td>BB.NH</td>
<td>南华连胶合板指数</td>
</tr>
<tr>
<td>BU.NH</td>
<td>南华沪石油沥青指数</td>
</tr>
<tr>
<td>C.NH</td>
<td>南华连玉米指数</td>
</tr>
<tr>
<td>CF.NH</td>
<td>南华郑棉花指数</td>
</tr>
<tr>
<td>CS.NH</td>
<td>南华连玉米淀粉指数</td>
</tr>
<tr>
<td>CU.NH</td>
<td>南华沪铜指数</td>
</tr>
<tr>
<td>CY.NH</td>
<td>南华棉纱指数</td>
</tr>
<tr>
<td>ER.NH</td>
<td>南华郑籼稻指数</td>
</tr>
<tr>
<td>FB.NH</td>
<td>南华连纤维板指数</td>
</tr>
<tr>
<td>FG.NH</td>
<td>南华郑玻璃指数</td>
</tr>
<tr>
<td>FU.NH</td>
<td>南华沪燃油指数</td>
</tr>
<tr>
<td>HC.NH</td>
<td>南华沪热轧卷板指数</td>
</tr>
<tr>
<td>I.NH</td>
<td>南华连铁矿石指数</td>
</tr>
<tr>
<td>J.NH</td>
<td>南华连焦炭指数</td>
</tr>
<tr>
<td>JD.NH</td>
<td>南华连鸡蛋指数</td>
</tr>
<tr>
<td>JM.NH</td>
<td>南华连焦煤指数</td>
</tr>
<tr>
<td>JR.NH</td>
<td>南华郑粳稻指数</td>
</tr>
<tr>
<td>L.NH</td>
<td>南华连乙烯指数</td>
</tr>
<tr>
<td>LR.NH</td>
<td>南华郑晚籼稻指数</td>
</tr>
<tr>
<td>M.NH</td>
<td>南华连豆粕指数</td>
</tr>
<tr>
<td>ME.NH</td>
<td>南华郑甲醇指数</td>
</tr>
<tr>
<td>NI.NH</td>
<td>南华沪镍指数</td>
</tr>
<tr>
<td>P.NH</td>
<td>南华连棕油指数</td>
</tr>
<tr>
<td>PB.NH</td>
<td>南华沪铅指数</td>
</tr>
<tr>
<td>PP.NH</td>
<td>南华连聚丙烯指数</td>
</tr>
<tr>
<td>RB.NH</td>
<td>南华沪螺钢指数</td>
</tr>
<tr>
<td>RM.NH</td>
<td>南华郑菜籽粕指数</td>
</tr>
<tr>
<td>RO.NH</td>
<td>南华郑菜油指数</td>
</tr>
<tr>
<td>RS.NH</td>
<td>南华郑油菜籽指数</td>
</tr>
<tr>
<td>RU.NH</td>
<td>南华沪天胶指数</td>
</tr>
<tr>
<td>SC.NH</td>
<td>南华原油指数</td>
</tr>
<tr>
<td>SF.NH</td>
<td>南华郑硅铁指数</td>
</tr>
<tr>
<td>SM.NH</td>
<td>南华郑锰硅指数</td>
</tr>
<tr>
<td>SN.NH</td>
<td>南华沪锡指数</td>
</tr>
<tr>
<td>SP.NH</td>
<td>南华纸浆指数</td>
</tr>
<tr>
<td>SR.NH</td>
<td>南华郑白糖指数</td>
</tr>
<tr>
<td>TA.NH</td>
<td>南华郑精对苯二甲酸指数</td>
</tr>
<tr>
<td>TC.NH</td>
<td>南华郑动力煤指数</td>
</tr>
<tr>
<td>V.NH</td>
<td>南华连聚氯乙烯指数</td>
</tr>
<tr>
<td>WR.NH</td>
<td>南华沪线材指数</td>
</tr>
<tr>
<td>WS.NH</td>
<td>南华郑强麦指数</td>
</tr>
<tr>
<td>Y.NH</td>
<td>南华连豆油指数</td>
</tr>
<tr>
<td>ZN.NH</td>
<td>南华沪锌指数</td>
</tr>
</tbody></table>

### reference/接口文档/历史Tick行情.md

# 历史Tick行情

**文档ID**: 314
**原始链接**: https://tushare.pro/document/2?doc_id=314

---

## 期货Tick行情数据

获取全市场期货合约的Tick高频行情，当前不提供API方式获取，只提供csv网盘交付，近10年历史数据，一次性网盘拷贝（支持按交易所按日期定制），每天增量更新。tick行情属于单独的数据服务内容，不在积分权限范畴，有需求的用户请微信联系：waditu_a ，联系时请注明期货tick数据。

数据字段内容说明

<table>
<thead>
<tr>
<th>字段</th>
<th>类型</th>
<th>中文含义</th>
<th>样例</th>
</tr>
</thead>
<tbody><tr>
<td>InstrumentID</td>
<td>string</td>
<td>合约ID</td>
<td>cu2310</td>
</tr>
<tr>
<td>BidPrice1</td>
<td>float</td>
<td>买一价</td>
<td>68190.000000</td>
</tr>
<tr>
<td>BidVolume1</td>
<td>int</td>
<td>买一量</td>
<td>4</td>
</tr>
<tr>
<td>AskPrice1</td>
<td>float</td>
<td>卖一价</td>
<td>68212.000000</td>
</tr>
<tr>
<td>AskVolume1</td>
<td>int</td>
<td>卖一量</td>
<td>2</td>
</tr>
<tr>
<td>LastPrice</td>
<td>float</td>
<td>最新价</td>
<td>68210.000000</td>
</tr>
<tr>
<td>Volume</td>
<td>int</td>
<td>成交量</td>
<td>3223</td>
</tr>
<tr>
<td>Turnover</td>
<td>float</td>
<td>成交金额</td>
<td>382577245.000000</td>
</tr>
<tr>
<td>OpenInterest</td>
<td>int</td>
<td>持仓量</td>
<td>203332.000000</td>
</tr>
<tr>
<td>UpperLimitPrice</td>
<td>float</td>
<td>涨停价</td>
<td>68210.000000</td>
</tr>
<tr>
<td>LowerLimitPrice</td>
<td>float</td>
<td>跌停价</td>
<td>62210.000000</td>
</tr>
<tr>
<td>OpenPrice</td>
<td>float</td>
<td>今开盘</td>
<td>68010.000000</td>
</tr>
<tr>
<td>PreSettlementPrice</td>
<td>float</td>
<td>昨结算价</td>
<td>68110.000000</td>
</tr>
<tr>
<td>PreClosePrice</td>
<td>float</td>
<td>昨收盘价</td>
<td>68113.000000</td>
</tr>
<tr>
<td>PreOpenInterest</td>
<td>int</td>
<td>昨持仓量</td>
<td>3232343.000000</td>
</tr>
<tr>
<td>TradingDay</td>
<td>string</td>
<td>交易日期</td>
<td>20230925</td>
</tr>
<tr>
<td>UpdateTime</td>
<td>string</td>
<td>更新时间</td>
<td>10:00:00.500</td>
</tr>
</tbody></table>
文件样例

### reference/接口文档/历史分钟.md

# 历史分钟

**文档ID**: 370
**原始链接**: https://tushare.pro/document/2?doc_id=370

---

## 股票历史分钟行情

接口：stk_mins描述：获取A股分钟数据，支持1min/5min/15min/30min/60min行情，提供Python SDK和 http Restful API两种方式限量：单次最大8000行数据，可以通过股票代码和时间循环获取，本接口可以提供超过10年历史分钟数据权限：需单独开权限，正式权限请参阅权限说明

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码，e.g. 600000.SH</td>
</tr>
<tr>
<td>freq</td>
<td>str</td>
<td>Y</td>
<td>分钟频度（1min/5min/15min/30min/60min）</td>
</tr>
<tr>
<td>start_date</td>
<td>datetime</td>
<td>N</td>
<td>开始日期 格式：2023-08-25 09:00:00</td>
</tr>
<tr>
<td>end_date</td>
<td>datetime</td>
<td>N</td>
<td>结束时间 格式：2023-08-25 19:00:00</td>
</tr>
</tbody></table>
freq参数说明

<table>
<thead>
<tr>
<th>freq</th>
<th>说明</th>
</tr>
</thead>
<tbody><tr>
<td>1min</td>
<td>1分钟</td>
</tr>
<tr>
<td>5min</td>
<td>5分钟</td>
</tr>
<tr>
<td>15min</td>
<td>15分钟</td>
</tr>
<tr>
<td>30min</td>
<td>30分钟</td>
</tr>
<tr>
<td>60min</td>
<td>60分钟</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_time</td>
<td>str</td>
<td>Y</td>
<td>交易时间</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘价</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低价</td>
</tr>
<tr>
<td>vol</td>
<td>int</td>
<td>Y</td>
<td>成交量</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交金额</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

#获取浦发银行60000.SH的历史分钟数据
df = pro.stk_mins(ts_code='600000.SH', freq='1min', start_date='2023-08-25 09:00:00', end_date='2023-08-25 19:00:00')

```

数据样例

```
     ts_code             trade_time  close  open  high   low       vol     amount
0    600000.SH  2023-08-25 15:00:00   7.05  7.05  7.05  7.05  235500.0  1660275.0
1    600000.SH  2023-08-25 14:59:00   7.05  7.05  7.05  7.05       0.0        0.0
2    600000.SH  2023-08-25 14:58:00   7.05  7.05  7.05  7.05       0.0        0.0
3    600000.SH  2023-08-25 14:57:00   7.05  7.06  7.06  7.05   51800.0   365491.0
4    600000.SH  2023-08-25 14:56:00   7.05  7.05  7.06  7.04   92700.0   653831.0
..         ...                  ...    ...   ...   ...   ...       ...        ...
236  600000.SH  2023-08-25 09:34:00   7.01  7.02  7.02  7.00  120500.0   845311.0
237  600000.SH  2023-08-25 09:33:00   7.01  7.01  7.02  7.00  126000.0   883188.0
238  600000.SH  2023-08-25 09:32:00   7.01  7.02  7.02  6.99  236699.0  1659260.0
239  600000.SH  2023-08-25 09:31:00   7.02  6.99  7.02  6.97  807500.0  5649956.0
240  600000.SH  2023-08-25 09:30:00   6.99  6.99  6.99  6.99  103700.0   724863.0

```

### reference/接口文档/历史分钟行情.md

# 历史分钟行情

**文档ID**: 313
**原始链接**: https://tushare.pro/document/2?doc_id=313

---

## 期货历史分钟行情

接口：ft_mins描述：获取全市场期货合约分钟数据，支持1min/5min/15min/30min/60min行情，提供Python SDK和 http Restful API两种方式，如果需要主力合约分钟，请先通过主力mapping接口获取对应的合约代码后提取分钟。限量：单次最大8000行数据，可以通过期货合约代码和时间循环获取，本接口可以提供超过10年历史分钟数据。权限：120积分可以调取2次接口查看数据，正式权限请参阅权限说明。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码，e.g.CU2310.SHF</td>
</tr>
<tr>
<td>freq</td>
<td>str</td>
<td>Y</td>
<td>分钟频度（1min/5min/15min/30min/60min）</td>
</tr>
<tr>
<td>start_date</td>
<td>datetime</td>
<td>N</td>
<td>开始日期 格式：2023-08-25 09:00:00</td>
</tr>
<tr>
<td>end_date</td>
<td>datetime</td>
<td>N</td>
<td>结束时间 格式：2023-08-25 19:00:00</td>
</tr>
</tbody></table>
freq参数说明

<table>
<thead>
<tr>
<th>freq</th>
<th>说明</th>
</tr>
</thead>
<tbody><tr>
<td>1min</td>
<td>1分钟</td>
</tr>
<tr>
<td>5min</td>
<td>5分钟</td>
</tr>
<tr>
<td>15min</td>
<td>15分钟</td>
</tr>
<tr>
<td>30min</td>
<td>30分钟</td>
</tr>
<tr>
<td>60min</td>
<td>60分钟</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_time</td>
<td>str</td>
<td>Y</td>
<td>交易时间</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘价（元）</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘价（元）</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高价（元）</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低价（元）</td>
</tr>
<tr>
<td>vol</td>
<td>int</td>
<td>Y</td>
<td>成交量（手）</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交金额（元）</td>
</tr>
<tr>
<td>oi</td>
<td>float</td>
<td>Y</td>
<td>持仓量（手）</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

df = pro.df = pro.ft_mins(ts_code='CU2310.SHF', freq='1min', start_date='2023-08-25 09:00:00', end_date='2023-08-25 19:00:00')

```

数据样例

```
       ts_code           trade_time     open    close     high      low    vol       amount        oi
0    CU2310.SHF  2023-08-25 15:00:00  68920.0  68930.0  68940.0  68910.0  373.0  128543250.0  146733.0
1    CU2310.SHF  2023-08-25 14:59:00  68910.0  68920.0  68930.0  68910.0  300.0  103379650.0  146751.0
2    CU2310.SHF  2023-08-25 14:58:00  68930.0  68920.0  68940.0  68910.0  207.0   71340500.0  146777.0
3    CU2310.SHF  2023-08-25 14:57:00  68910.0  68930.0  68930.0  68910.0  317.0  109246900.0  146812.0
4    CU2310.SHF  2023-08-25 14:56:00  68900.0  68910.0  68920.0  68900.0  237.0   81659550.0  146852.0
..          ...                  ...      ...      ...      ...      ...    ...          ...       ...
220  CU2310.SHF  2023-08-25 09:05:00  68750.0  68760.0  68770.0  68740.0  103.0   35412050.0  145101.0
221  CU2310.SHF  2023-08-25 09:04:00  68750.0  68750.0  68770.0  68730.0  232.0   79741550.0  145105.0
222  CU2310.SHF  2023-08-25 09:03:00  68740.0  68750.0  68750.0  68720.0  205.0   70453700.0  145087.0
223  CU2310.SHF  2023-08-25 09:02:00  68710.0  68740.0  68740.0  68690.0  278.0   95514550.0  145132.0
224  CU2310.SHF  2023-08-25 09:01:00  68680.0  68710.0  68740.0  68680.0  868.0  298156350.0  145178.0

[225 rows x 9 columns]

```

### reference/接口文档/历史日线.md

# 历史日线

**文档ID**: 27
**原始链接**: https://tushare.pro/document/2?doc_id=27

---

## A股日线行情

接口：daily，可以通过数据工具调试和查看数据数据说明：交易日每天15点～16点之间入库。本接口是未复权行情，停牌期间不提供数据调取说明：基础积分每分钟内可调取500次，每次6000条数据，一次请求相当于提取一个股票23年历史描述：获取股票行情数据，或通过通用行情接口获取数据，包含了前后复权数据

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码（支持多个股票同时提取，逗号分隔）</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（YYYYMMDD）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期(YYYYMMDD)</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期(YYYYMMDD)</td>
</tr>
</tbody>
</table>
注：日期都填YYYYMMDD格式，比如20181010

输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>ts_code</td>
<td>str</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>交易日期</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>开盘价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>最高价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>最低价</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>收盘价</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>昨收价【除权价】</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>涨跌额</td>
</tr>
<tr>
<td>pct_chg</td>
<td>float</td>
<td>涨跌幅 【基于除权后的昨收计算的涨跌幅：（今收-除权昨收）/除权昨收 】</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>成交量 （手）</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>成交额 （千元）</td>
</tr>
</tbody>
</table>
接口示例

```
pro = ts.pro_api()

df = pro.daily(ts_code='000001.SZ', start_date='20180701', end_date='20180718')

#多个股票
df = pro.daily(ts_code='000001.SZ,600000.SH', start_date='20180701', end_date='20180718')

```

或者

```
df = pro.query('daily', ts_code='000001.SZ', start_date='20180701', end_date='20180718')

```

也可以通过日期取历史某一天的全部历史

```
df = pro.daily(trade_date='20180810')

```

数据样例

```
 ts_code     trade_date  open  high   low  close  pre_close  change    pct_chg  vol        amount
0  000001.SZ   20180718  8.75  8.85  8.69   8.70       8.72   -0.02       -0.23   525152.77   460697.377
1  000001.SZ   20180717  8.74  8.75  8.66   8.72       8.73   -0.01       -0.11   375356.33   326396.994
2  000001.SZ   20180716  8.85  8.90  8.69   8.73       8.88   -0.15       -1.69   689845.58   603427.713
3  000001.SZ   20180713  8.92  8.94  8.82   8.88       8.88    0.00        0.00   603378.21   535401.175
4  000001.SZ   20180712  8.60  8.97  8.58   8.88       8.64    0.24        2.78  1140492.31  1008658.828
5  000001.SZ   20180711  8.76  8.83  8.68   8.78       8.98   -0.20       -2.23   851296.70   744765.824
6  000001.SZ   20180710  9.02  9.02  8.89   8.98       9.03   -0.05       -0.55   896862.02   803038.965
7  000001.SZ   20180709  8.69  9.03  8.68   9.03       8.66    0.37        4.27  1409954.60  1255007.609
8  000001.SZ   20180706  8.61  8.78  8.45   8.66       8.60    0.06        0.70   988282.69   852071.526
9  000001.SZ   20180705  8.62  8.73  8.55   8.60       8.61   -0.01       -0.12   835768.77   722169.579

```

### reference/接口文档/可转债发行.md

# 可转债发行

**文档ID**: 186
**原始链接**: https://tushare.pro/document/2?doc_id=186

---

## 可转债发行

接口：cb_issue描述：获取可转债发行数据限量：单次最大2000，可多次提取，总量不限制积分：用户需要至少2000积分才可以调取，5000积分以上频次相对较高，积分越多权限越大，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>N</td>
<td>发行公告日</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>公告开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>公告结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>转债代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>Y</td>
<td>发行公告日</td>
</tr>
<tr>
<td>res_ann_date</td>
<td>str</td>
<td>Y</td>
<td>发行结果公告日</td>
</tr>
<tr>
<td>plan_issue_size</td>
<td>float</td>
<td>Y</td>
<td>计划发行总额（元）</td>
</tr>
<tr>
<td>issue_size</td>
<td>float</td>
<td>Y</td>
<td>发行总额（元）</td>
</tr>
<tr>
<td>issue_price</td>
<td>float</td>
<td>Y</td>
<td>发行价格</td>
</tr>
<tr>
<td>issue_type</td>
<td>str</td>
<td>Y</td>
<td>发行方式</td>
</tr>
<tr>
<td>issue_cost</td>
<td>float</td>
<td>N</td>
<td>发行费用（元）</td>
</tr>
<tr>
<td>onl_code</td>
<td>str</td>
<td>Y</td>
<td>网上申购代码</td>
</tr>
<tr>
<td>onl_name</td>
<td>str</td>
<td>Y</td>
<td>网上申购简称</td>
</tr>
<tr>
<td>onl_date</td>
<td>str</td>
<td>Y</td>
<td>网上发行日期</td>
</tr>
<tr>
<td>onl_size</td>
<td>float</td>
<td>Y</td>
<td>网上发行总额（张）</td>
</tr>
<tr>
<td>onl_pch_vol</td>
<td>float</td>
<td>Y</td>
<td>网上发行有效申购数量（张）</td>
</tr>
<tr>
<td>onl_pch_num</td>
<td>int</td>
<td>Y</td>
<td>网上发行有效申购户数</td>
</tr>
<tr>
<td>onl_pch_excess</td>
<td>float</td>
<td>Y</td>
<td>网上发行超额认购倍数</td>
</tr>
<tr>
<td>onl_winning_rate</td>
<td>float</td>
<td>N</td>
<td>网上发行中签率（%）</td>
</tr>
<tr>
<td>shd_ration_code</td>
<td>str</td>
<td>Y</td>
<td>老股东配售代码</td>
</tr>
<tr>
<td>shd_ration_name</td>
<td>str</td>
<td>Y</td>
<td>老股东配售简称</td>
</tr>
<tr>
<td>shd_ration_date</td>
<td>str</td>
<td>Y</td>
<td>老股东配售日</td>
</tr>
<tr>
<td>shd_ration_record_date</td>
<td>str</td>
<td>Y</td>
<td>老股东配售股权登记日</td>
</tr>
<tr>
<td>shd_ration_pay_date</td>
<td>str</td>
<td>Y</td>
<td>老股东配售缴款日</td>
</tr>
<tr>
<td>shd_ration_price</td>
<td>float</td>
<td>Y</td>
<td>老股东配售价格</td>
</tr>
<tr>
<td>shd_ration_ratio</td>
<td>float</td>
<td>Y</td>
<td>老股东配售比例</td>
</tr>
<tr>
<td>shd_ration_size</td>
<td>float</td>
<td>Y</td>
<td>老股东配售数量（张）</td>
</tr>
<tr>
<td>shd_ration_vol</td>
<td>float</td>
<td>N</td>
<td>老股东配售有效申购数量（张）</td>
</tr>
<tr>
<td>shd_ration_num</td>
<td>int</td>
<td>N</td>
<td>老股东配售有效申购户数</td>
</tr>
<tr>
<td>shd_ration_excess</td>
<td>float</td>
<td>N</td>
<td>老股东配售超额认购倍数</td>
</tr>
<tr>
<td>offl_size</td>
<td>float</td>
<td>Y</td>
<td>网下发行总额（张）</td>
</tr>
<tr>
<td>offl_deposit</td>
<td>float</td>
<td>N</td>
<td>网下发行定金比例（%）</td>
</tr>
<tr>
<td>offl_pch_vol</td>
<td>float</td>
<td>N</td>
<td>网下发行有效申购数量（张）</td>
</tr>
<tr>
<td>offl_pch_num</td>
<td>int</td>
<td>N</td>
<td>网下发行有效申购户数</td>
</tr>
<tr>
<td>offl_pch_excess</td>
<td>float</td>
<td>N</td>
<td>网下发行超额认购倍数</td>
</tr>
<tr>
<td>offl_winning_rate</td>
<td>float</td>
<td>N</td>
<td>网下发行中签率</td>
</tr>
<tr>
<td>lead_underwriter</td>
<td>str</td>
<td>N</td>
<td>主承销商</td>
</tr>
<tr>
<td>lead_underwriter_vol</td>
<td>float</td>
<td>N</td>
<td>主承销商包销数量（张）</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()


#获取可转债发行数据
df = pro.cb_issue(ann_date='20190612')


#获取可转债发行数据，自定义字段
df = pro.cb_issue(fields='ts_code,ann_date,issue_size')

```

数据示例

```
    ts_code  ann_date issue_size
0    110072.SH  20200814    33.7000
1    113600.SH  20200811     5.9500
2    113598.SH  20200729     3.3000
3    113038.SH  20200729    50.0000
4    128125.SZ  20200728     4.5000
..         ...       ...        ...
489  100009.SH  20000223    13.5000
490  125302.SZ  19990727    15.0000
491  125301.SZ  19980826     2.0000
492  100001.SH  19980730     1.5000
493  125009.SZ      None     5.0000
```

### reference/接口文档/可转债基础信息.md

# 可转债基础信息

**文档ID**: 185
**原始链接**: https://tushare.pro/document/2?doc_id=185

---

## 可转债基本信息

接口：cb_basic描述：获取可转债基本信息限量：单次最大2000，总量不限制权限：用户需要至少2000积分才可以调取，但有流量控制，5000积分以上频次相对较高，积分越多权限越大，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>转债代码</td>
</tr>
<tr>
<td>list_date</td>
<td>str</td>
<td>N</td>
<td>上市日期</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>N</td>
<td>上市地点</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>转债代码</td>
</tr>
<tr>
<td>bond_full_name</td>
<td>str</td>
<td>Y</td>
<td>转债名称</td>
</tr>
<tr>
<td>bond_short_name</td>
<td>str</td>
<td>Y</td>
<td>转债简称</td>
</tr>
<tr>
<td>cb_code</td>
<td>str</td>
<td>Y</td>
<td>转股申报代码</td>
</tr>
<tr>
<td>stk_code</td>
<td>str</td>
<td>Y</td>
<td>正股代码</td>
</tr>
<tr>
<td>stk_short_name</td>
<td>str</td>
<td>Y</td>
<td>正股简称</td>
</tr>
<tr>
<td>maturity</td>
<td>float</td>
<td>Y</td>
<td>发行期限（年）</td>
</tr>
<tr>
<td>par</td>
<td>float</td>
<td>Y</td>
<td>面值</td>
</tr>
<tr>
<td>issue_price</td>
<td>float</td>
<td>Y</td>
<td>发行价格</td>
</tr>
<tr>
<td>issue_size</td>
<td>float</td>
<td>Y</td>
<td>发行总额（元）</td>
</tr>
<tr>
<td>remain_size</td>
<td>float</td>
<td>Y</td>
<td>债券余额（元）</td>
</tr>
<tr>
<td>value_date</td>
<td>str</td>
<td>Y</td>
<td>起息日期</td>
</tr>
<tr>
<td>maturity_date</td>
<td>str</td>
<td>Y</td>
<td>到期日期</td>
</tr>
<tr>
<td>rate_type</td>
<td>str</td>
<td>Y</td>
<td>利率类型</td>
</tr>
<tr>
<td>coupon_rate</td>
<td>float</td>
<td>Y</td>
<td>票面利率（%）</td>
</tr>
<tr>
<td>add_rate</td>
<td>float</td>
<td>Y</td>
<td>补偿利率（%）</td>
</tr>
<tr>
<td>pay_per_year</td>
<td>int</td>
<td>Y</td>
<td>年付息次数</td>
</tr>
<tr>
<td>list_date</td>
<td>str</td>
<td>Y</td>
<td>上市日期</td>
</tr>
<tr>
<td>delist_date</td>
<td>str</td>
<td>Y</td>
<td>摘牌日</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>Y</td>
<td>上市地点</td>
</tr>
<tr>
<td>conv_start_date</td>
<td>str</td>
<td>Y</td>
<td>转股起始日</td>
</tr>
<tr>
<td>conv_end_date</td>
<td>str</td>
<td>Y</td>
<td>转股截止日</td>
</tr>
<tr>
<td>conv_stop_date</td>
<td>str</td>
<td>Y</td>
<td>停止转股日(提前到期)</td>
</tr>
<tr>
<td>first_conv_price</td>
<td>float</td>
<td>Y</td>
<td>初始转股价</td>
</tr>
<tr>
<td>conv_price</td>
<td>float</td>
<td>Y</td>
<td>最新转股价</td>
</tr>
<tr>
<td>rate_clause</td>
<td>str</td>
<td>Y</td>
<td>利率说明</td>
</tr>
<tr>
<td>put_clause</td>
<td>str</td>
<td>N</td>
<td>赎回条款</td>
</tr>
<tr>
<td>maturity_put_price</td>
<td>str</td>
<td>N</td>
<td>到期赎回价格(含税)</td>
</tr>
<tr>
<td>call_clause</td>
<td>str</td>
<td>N</td>
<td>回售条款</td>
</tr>
<tr>
<td>reset_clause</td>
<td>str</td>
<td>N</td>
<td>特别向下修正条款</td>
</tr>
<tr>
<td>conv_clause</td>
<td>str</td>
<td>N</td>
<td>转股条款</td>
</tr>
<tr>
<td>guarantor</td>
<td>str</td>
<td>N</td>
<td>担保人</td>
</tr>
<tr>
<td>guarantee_type</td>
<td>str</td>
<td>N</td>
<td>担保方式</td>
</tr>
<tr>
<td>issue_rating</td>
<td>str</td>
<td>N</td>
<td>发行信用等级</td>
</tr>
<tr>
<td>newest_rating</td>
<td>str</td>
<td>N</td>
<td>最新信用等级</td>
</tr>
<tr>
<td>rating_comp</td>
<td>str</td>
<td>N</td>
<td>最新评级机构</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api(your token)
#获取可转债基础信息列表
df = pro.cb_basic(fields="ts_code,bond_short_name,stk_code,stk_short_name,list_date,delist_date")

```

数据示例

```
    ts_code bond_short_name   stk_code stk_short_name   list_date delist_date
0    125002.SZ            万科转债  000002.SZ            万科Ａ  2002-06-28  2004-04-30
1    125009.SZ            宝安转券  000009.SZ           中国宝安  1993-02-10  1996-01-01
2    125069.SZ            侨城转债  000069.SZ           华侨城Ａ  2004-01-16  2005-04-29
3    125301.SZ            丝绸转债  000301.SZ           东方盛虹  1998-09-15  2003-08-28
4    126301.SZ            丝绸转2  000301.SZ           东方盛虹  2002-09-24  2006-09-18

```

### reference/接口文档/可转债技术面因子(专业版).md

# 可转债技术面因子(专业版）

**文档ID**: 392
**原始链接**: https://tushare.pro/document/2?doc_id=392

---

## 可转债技术因子(专业版)

接口：cb_factor_pro描述：获取可转债每日技术面因子数据，用于跟踪可转债当前走势情况，数据由Tushare社区自产，覆盖全历史；输出参数_bfq表示不复权，_qfq表示前复权 _hfq表示后复权，描述中说明了因子的默认传参，如需要特殊参数或者更多因子可以联系管理员评估限量：单次调取最多返回10000条数据，可以通过日期参数循环积分：5000积分每分钟可以请求30次，8000积分以上每分钟500次，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>可转债代码</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>转债代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低价</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘价</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>昨收价</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>Y</td>
<td>涨跌额</td>
</tr>
<tr>
<td>pct_change</td>
<td>float</td>
<td>Y</td>
<td>涨跌幅 （未复权，如果是复权请用 通用行情接口 ）</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>成交量 （手）</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交金额(万元)</td>
</tr>
<tr>
<td>asi_bfq</td>
<td>float</td>
<td>Y</td>
<td>振动升降指标-OPEN, CLOSE, HIGH, LOW, M1=26, M2=10</td>
</tr>
<tr>
<td>asit_bfq</td>
<td>float</td>
<td>Y</td>
<td>振动升降指标-OPEN, CLOSE, HIGH, LOW, M1=26, M2=10</td>
</tr>
<tr>
<td>atr_bfq</td>
<td>float</td>
<td>Y</td>
<td>真实波动N日平均值-CLOSE, HIGH, LOW, N=20</td>
</tr>
<tr>
<td>bbi_bfq</td>
<td>float</td>
<td>Y</td>
<td>BBI多空指标-CLOSE, M1=3, M2=6, M3=12, M4=20</td>
</tr>
<tr>
<td>bias1_bfq</td>
<td>float</td>
<td>Y</td>
<td>BIAS乖离率-CLOSE, L1=6, L2=12, L3=24</td>
</tr>
<tr>
<td>bias2_bfq</td>
<td>float</td>
<td>Y</td>
<td>BIAS乖离率-CLOSE, L1=6, L2=12, L3=24</td>
</tr>
<tr>
<td>bias3_bfq</td>
<td>float</td>
<td>Y</td>
<td>BIAS乖离率-CLOSE, L1=6, L2=12, L3=24</td>
</tr>
<tr>
<td>boll_lower_bfq</td>
<td>float</td>
<td>Y</td>
<td>BOLL指标，布林带-CLOSE, N=20, P=2</td>
</tr>
<tr>
<td>boll_mid_bfq</td>
<td>float</td>
<td>Y</td>
<td>BOLL指标，布林带-CLOSE, N=20, P=2</td>
</tr>
<tr>
<td>boll_upper_bfq</td>
<td>float</td>
<td>Y</td>
<td>BOLL指标，布林带-CLOSE, N=20, P=2</td>
</tr>
<tr>
<td>brar_ar_bfq</td>
<td>float</td>
<td>Y</td>
<td>BRAR情绪指标-OPEN, CLOSE, HIGH, LOW, M1=26</td>
</tr>
<tr>
<td>brar_br_bfq</td>
<td>float</td>
<td>Y</td>
<td>BRAR情绪指标-OPEN, CLOSE, HIGH, LOW, M1=26</td>
</tr>
<tr>
<td>cci_bfq</td>
<td>float</td>
<td>Y</td>
<td>顺势指标又叫CCI指标-CLOSE, HIGH, LOW, N=14</td>
</tr>
<tr>
<td>cr_bfq</td>
<td>float</td>
<td>Y</td>
<td>CR价格动量指标-CLOSE, HIGH, LOW, N=20</td>
</tr>
<tr>
<td>dfma_dif_bfq</td>
<td>float</td>
<td>Y</td>
<td>平行线差指标-CLOSE, N1=10, N2=50, M=10</td>
</tr>
<tr>
<td>dfma_difma_bfq</td>
<td>float</td>
<td>Y</td>
<td>平行线差指标-CLOSE, N1=10, N2=50, M=10</td>
</tr>
<tr>
<td>dmi_adx_bfq</td>
<td>float</td>
<td>Y</td>
<td>动向指标-CLOSE, HIGH, LOW, M1=14, M2=6</td>
</tr>
<tr>
<td>dmi_adxr_bfq</td>
<td>float</td>
<td>Y</td>
<td>动向指标-CLOSE, HIGH, LOW, M1=14, M2=6</td>
</tr>
<tr>
<td>dmi_mdi_bfq</td>
<td>float</td>
<td>Y</td>
<td>动向指标-CLOSE, HIGH, LOW, M1=14, M2=6</td>
</tr>
<tr>
<td>dmi_pdi_bfq</td>
<td>float</td>
<td>Y</td>
<td>动向指标-CLOSE, HIGH, LOW, M1=14, M2=6</td>
</tr>
<tr>
<td>downdays</td>
<td>float</td>
<td>Y</td>
<td>连跌天数</td>
</tr>
<tr>
<td>updays</td>
<td>float</td>
<td>Y</td>
<td>连涨天数</td>
</tr>
<tr>
<td>dpo_bfq</td>
<td>float</td>
<td>Y</td>
<td>区间震荡线-CLOSE, M1=20, M2=10, M3=6</td>
</tr>
<tr>
<td>madpo_bfq</td>
<td>float</td>
<td>Y</td>
<td>区间震荡线-CLOSE, M1=20, M2=10, M3=6</td>
</tr>
<tr>
<td>ema_bfq_10</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=10</td>
</tr>
<tr>
<td>ema_bfq_20</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=20</td>
</tr>
<tr>
<td>ema_bfq_250</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=250</td>
</tr>
<tr>
<td>ema_bfq_30</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=30</td>
</tr>
<tr>
<td>ema_bfq_5</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=5</td>
</tr>
<tr>
<td>ema_bfq_60</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=60</td>
</tr>
<tr>
<td>ema_bfq_90</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=90</td>
</tr>
<tr>
<td>emv_bfq</td>
<td>float</td>
<td>Y</td>
<td>简易波动指标-HIGH, LOW, VOL, N=14, M=9</td>
</tr>
<tr>
<td>maemv_bfq</td>
<td>float</td>
<td>Y</td>
<td>简易波动指标-HIGH, LOW, VOL, N=14, M=9</td>
</tr>
<tr>
<td>expma_12_bfq</td>
<td>float</td>
<td>Y</td>
<td>EMA指数平均数指标-CLOSE, N1=12, N2=50</td>
</tr>
<tr>
<td>expma_50_bfq</td>
<td>float</td>
<td>Y</td>
<td>EMA指数平均数指标-CLOSE, N1=12, N2=50</td>
</tr>
<tr>
<td>kdj_bfq</td>
<td>float</td>
<td>Y</td>
<td>KDJ指标-CLOSE, HIGH, LOW, N=9, M1=3, M2=3</td>
</tr>
<tr>
<td>kdj_d_bfq</td>
<td>float</td>
<td>Y</td>
<td>KDJ指标-CLOSE, HIGH, LOW, N=9, M1=3, M2=3</td>
</tr>
<tr>
<td>kdj_k_bfq</td>
<td>float</td>
<td>Y</td>
<td>KDJ指标-CLOSE, HIGH, LOW, N=9, M1=3, M2=3</td>
</tr>
<tr>
<td>ktn_down_bfq</td>
<td>float</td>
<td>Y</td>
<td>肯特纳交易通道, N选20日，ATR选10日-CLOSE, HIGH, LOW, N=20, M=10</td>
</tr>
<tr>
<td>ktn_mid_bfq</td>
<td>float</td>
<td>Y</td>
<td>肯特纳交易通道, N选20日，ATR选10日-CLOSE, HIGH, LOW, N=20, M=10</td>
</tr>
<tr>
<td>ktn_upper_bfq</td>
<td>float</td>
<td>Y</td>
<td>肯特纳交易通道, N选20日，ATR选10日-CLOSE, HIGH, LOW, N=20, M=10</td>
</tr>
<tr>
<td>lowdays</td>
<td>float</td>
<td>Y</td>
<td>LOWRANGE(LOW)表示当前最低价是近多少周期内最低价的最小值</td>
</tr>
<tr>
<td>topdays</td>
<td>float</td>
<td>Y</td>
<td>TOPRANGE(HIGH)表示当前最高价是近多少周期内最高价的最大值</td>
</tr>
<tr>
<td>ma_bfq_10</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=10</td>
</tr>
<tr>
<td>ma_bfq_20</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=20</td>
</tr>
<tr>
<td>ma_bfq_250</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=250</td>
</tr>
<tr>
<td>ma_bfq_30</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=30</td>
</tr>
<tr>
<td>ma_bfq_5</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=5</td>
</tr>
<tr>
<td>ma_bfq_60</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=60</td>
</tr>
<tr>
<td>ma_bfq_90</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=90</td>
</tr>
<tr>
<td>macd_bfq</td>
<td>float</td>
<td>Y</td>
<td>MACD指标-CLOSE, SHORT=12, LONG=26, M=9</td>
</tr>
<tr>
<td>macd_dea_bfq</td>
<td>float</td>
<td>Y</td>
<td>MACD指标-CLOSE, SHORT=12, LONG=26, M=9</td>
</tr>
<tr>
<td>macd_dif_bfq</td>
<td>float</td>
<td>Y</td>
<td>MACD指标-CLOSE, SHORT=12, LONG=26, M=9</td>
</tr>
<tr>
<td>mass_bfq</td>
<td>float</td>
<td>Y</td>
<td>梅斯线-HIGH, LOW, N1=9, N2=25, M=6</td>
</tr>
<tr>
<td>ma_mass_bfq</td>
<td>float</td>
<td>Y</td>
<td>梅斯线-HIGH, LOW, N1=9, N2=25, M=6</td>
</tr>
<tr>
<td>mfi_bfq</td>
<td>float</td>
<td>Y</td>
<td>MFI指标是成交量的RSI指标-CLOSE, HIGH, LOW, VOL, N=14</td>
</tr>
<tr>
<td>mtm_bfq</td>
<td>float</td>
<td>Y</td>
<td>动量指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>mtmma_bfq</td>
<td>float</td>
<td>Y</td>
<td>动量指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>obv_bfq</td>
<td>float</td>
<td>Y</td>
<td>能量潮指标-CLOSE, VOL</td>
</tr>
<tr>
<td>psy_bfq</td>
<td>float</td>
<td>Y</td>
<td>投资者对股市涨跌产生心理波动的情绪指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>psyma_bfq</td>
<td>float</td>
<td>Y</td>
<td>投资者对股市涨跌产生心理波动的情绪指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>roc_bfq</td>
<td>float</td>
<td>Y</td>
<td>变动率指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>maroc_bfq</td>
<td>float</td>
<td>Y</td>
<td>变动率指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>rsi_bfq_12</td>
<td>float</td>
<td>Y</td>
<td>RSI指标-CLOSE, N=12</td>
</tr>
<tr>
<td>rsi_bfq_24</td>
<td>float</td>
<td>Y</td>
<td>RSI指标-CLOSE, N=24</td>
</tr>
<tr>
<td>rsi_bfq_6</td>
<td>float</td>
<td>Y</td>
<td>RSI指标-CLOSE, N=6</td>
</tr>
<tr>
<td>taq_down_bfq</td>
<td>float</td>
<td>Y</td>
<td>唐安奇通道(海龟)交易指标-HIGH, LOW, 20</td>
</tr>
<tr>
<td>taq_mid_bfq</td>
<td>float</td>
<td>Y</td>
<td>唐安奇通道(海龟)交易指标-HIGH, LOW, 20</td>
</tr>
<tr>
<td>taq_up_bfq</td>
<td>float</td>
<td>Y</td>
<td>唐安奇通道(海龟)交易指标-HIGH, LOW, 20</td>
</tr>
<tr>
<td>trix_bfq</td>
<td>float</td>
<td>Y</td>
<td>三重指数平滑平均线-CLOSE, M1=12, M2=20</td>
</tr>
<tr>
<td>trma_bfq</td>
<td>float</td>
<td>Y</td>
<td>三重指数平滑平均线-CLOSE, M1=12, M2=20</td>
</tr>
<tr>
<td>vr_bfq</td>
<td>float</td>
<td>Y</td>
<td>VR容量比率-CLOSE, VOL, M1=26</td>
</tr>
<tr>
<td>wr_bfq</td>
<td>float</td>
<td>Y</td>
<td>W&amp;R 威廉指标-CLOSE, HIGH, LOW, N=10, N1=6</td>
</tr>
<tr>
<td>wr1_bfq</td>
<td>float</td>
<td>Y</td>
<td>W&amp;R 威廉指标-CLOSE, HIGH, LOW, N=10, N1=6</td>
</tr>
<tr>
<td>xsii_td1_bfq</td>
<td>float</td>
<td>Y</td>
<td>薛斯通道II-CLOSE, HIGH, LOW, N=102, M=7</td>
</tr>
<tr>
<td>xsii_td2_bfq</td>
<td>float</td>
<td>Y</td>
<td>薛斯通道II-CLOSE, HIGH, LOW, N=102, M=7</td>
</tr>
<tr>
<td>xsii_td3_bfq</td>
<td>float</td>
<td>Y</td>
<td>薛斯通道II-CLOSE, HIGH, LOW, N=102, M=7</td>
</tr>
<tr>
<td>xsii_td4_bfq</td>
<td>float</td>
<td>Y</td>
<td>薛斯通道II-CLOSE, HIGH, LOW, N=102, M=7</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

#获取鹤21转债113632.SH所以有历史因子数据
df = pro.cb_factor_pro(ts_code=113632.SH')

#获取交易日期为20250724当天所有可转债的因子数据
df = pro.hk_income(trade_date='20250724')

```

数据样例

```
             ts_code trade_date     open  ...  xsii_td2_bfq  xsii_td3_bfq  xsii_td4_bfq
0    113632.SH   20250724  129.050  ...     125.93711     133.15621     115.73390
1    113632.SH   20250723  129.323  ...     125.15884     132.97290     115.57458
2    113632.SH   20250722  128.783  ...     124.46147     132.83027     115.45061
3    113632.SH   20250721  126.404  ...     123.75651     132.68214     115.32186
4    113632.SH   20250718  126.229  ...     123.16743     132.56631     115.22119
..         ...        ...      ...  ...           ...           ...           ...
873  113632.SH   20211215  130.950  ...     128.94497     139.66710     121.39290
874  113632.SH   20211214  131.010  ...           NaN     140.18070     121.83930
875  113632.SH   20211213  133.890  ...           NaN     141.11160     122.64840
876  113632.SH   20211210  129.990  ...           NaN     143.65820     124.86180
877  113632.SH   20211209  127.000  ...           NaN     140.12720     121.79280

```

### reference/接口文档/可转债票面利率.md

# 可转债票面利率

**文档ID**: 305
**原始链接**: https://tushare.pro/document/2?doc_id=305

---

## 可转债票面利率

接口：cb_rate描述：获取可转债票面利率限量：单次最大2000，总量不限制权限：用户需要至少5000积分才可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>转债代码，支持多值输入</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>转债代码</td>
</tr>
<tr>
<td>rate_freq</td>
<td>int</td>
<td>N</td>
<td>付息频率(次/年)</td>
</tr>
<tr>
<td>rate_start_date</td>
<td>str</td>
<td>N</td>
<td>付息开始日期</td>
</tr>
<tr>
<td>rate_end_date</td>
<td>str</td>
<td>N</td>
<td>付息结束日期</td>
</tr>
<tr>
<td>coupon_rate</td>
<td>float</td>
<td>N</td>
<td>票面利率(%)</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api(your token)
#获取可转债基础信息列表
df = pro.cb_rate(ts_code='123046.SZ,127064.SZ',fields="ts_code,rate_freq,rate_start_date,rate_end_date,coupon_rate")

```

数据示例

```
            ts_code  rate_freq rate_start_date rate_end_date coupon_rate
0   123046.SZ          1        20200319      20210318    0.500000
1   123046.SZ          1        20210319      20220318    0.700000
2   123046.SZ          1        20220319      20230318    1.000000
3   123046.SZ          1        20230319      20240318    1.500000
4   123046.SZ          1        20240319      20250318    2.500000
5   123046.SZ          1        20250319      20260318    3.000000
6   127064.SZ          1        20220519      20230518    0.200000
7   127064.SZ          1        20230519      20240518    0.400000
8   127064.SZ          1        20240519      20250518    0.600000
9   127064.SZ          1        20250519      20260518    1.500000
10  127064.SZ          1        20260519      20270518    1.800000
11  127064.SZ          1        20270519      20280518    2.000000

```

### reference/接口文档/可转债行情.md

# 可转债行情

**文档ID**: 187
**原始链接**: https://tushare.pro/document/2?doc_id=187

---

## 可转债行情

接口：cb_daily描述：获取可转债行情限量：单次最大2000条，可多次提取，总量不限制积分：用户需要至少2000积分才可以调取，5000积分以上频次相对较高，积分越多权限越大，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期(YYYYMMDD格式，下同)</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>转债代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>昨收盘价(元)</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘价(元)</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高价(元)</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低价(元)</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘价(元)</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>Y</td>
<td>涨跌(元)</td>
</tr>
<tr>
<td>pct_chg</td>
<td>float</td>
<td>Y</td>
<td>涨跌幅(%)</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>成交量(手)</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交金额(万元)</td>
</tr>
<tr>
<td>bond_value</td>
<td>float</td>
<td>N</td>
<td>纯债价值</td>
</tr>
<tr>
<td>bond_over_rate</td>
<td>float</td>
<td>N</td>
<td>纯债溢价率(%)</td>
</tr>
<tr>
<td>cb_value</td>
<td>float</td>
<td>N</td>
<td>转股价值</td>
</tr>
<tr>
<td>cb_over_rate</td>
<td>float</td>
<td>N</td>
<td>转股溢价率(%)</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()


#获取可转债行情
df = pro.cb_daily(trade_date='20190719', fields='ts_code,trade_date, pre_close,open,high,low,close')

```

数据示例

```
       ts_code trade_date  pre_close     open     high      low    close  \
0    110030.SH   20190719    104.700  104.710  104.960  104.540  104.660   
1    113008.SH   20190719    112.600  113.390  113.600  112.800  113.200   
2    110031.SH   20190719    107.500  107.500  107.940  107.380  107.520   
3    123001.SZ   20190719    114.300  115.500  120.780  114.884  118.879   
4    110033.SH   20190719    111.910  111.640  112.500  111.640  112.200   
5    110034.SH   20190719    102.360  102.230  102.500  102.230  102.320   
6    113009.SH   20190719    107.500  108.000  108.200  107.790  107.800   
7    128010.SZ   20190719    100.900  100.900  101.300  100.897  101.000   
8    128012.SZ   20190719     97.021   97.013   97.200   97.007   97.029   
9    127003.SZ   20190719    101.850  101.850  102.896  101.850  102.399   
10   128013.SZ   20190719     96.500   96.307   96.647   96.306   96.500   
11   113011.SH   20190719    109.680  109.780  110.990  109.780  110.530   
12   113012.SH   20190719    101.330  101.710  103.000  101.590  101.810   
13   128014.SZ   20190719     97.000   97.498   97.498   97.103   97.158   
14   127004.SZ   20190719     92.252   92.256   92.450   92.256   92.262   
15   128015.SZ   20190719     92.799   92.799   93.060   92.790   92.920   
16   113013.SH   20190719    113.840  113.860  114.770  113.860  114.060   
17   128016.SZ   20190719    114.000  114.125  114.742  112.021  113.800   
18   113014.SH   20190719     96.910   96.790   97.230   96.780   96.880   
19   128017.SZ   20190719    109.501  109.501  111.880  109.011  109.501   
20   113015.SH   20190719    130.070  131.500  132.800  130.000  131.250   


     change  pct_chg       vol      amount  
0    -0.040  -0.0382    3576.0    374.1486  
1     0.600   0.5329    5347.0    605.9335  
2     0.020   0.0186      16.0      1.7213  
3     4.579   4.0061   85105.8  10134.7401  
4     0.290   0.2591    5453.0    611.6870  
5    -0.040  -0.0391    3330.0    340.9462  
6     0.300   0.2791    9004.0    972.8459  
7     0.100   0.0991    2037.3    205.7750  
8     0.008   0.0082    4909.5    476.4216  
9     0.549   0.5390    3961.0    405.5685  
10    0.000   0.0000    6175.4    596.0637  
11    0.850   0.7750  140352.0  15524.5109  
12    0.480   0.4737    2005.0    204.9667  
13    0.158   0.1629     174.0     16.9261  
14    0.010   0.0108    3853.0    355.7765  
15    0.121   0.1304    9438.1    877.6806  
16    0.220   0.1933   19904.0   2278.7127  
17   -0.200  -0.1754   21462.9   2434.8231  
18   -0.030  -0.0310    1750.0    169.4889  
19    0.000   0.0000     364.2     40.3436  
20    1.180   0.9072   30730.0   4047.7157

```

### reference/接口文档/可转债赎回信息.md

# 可转债赎回信息

**文档ID**: 269
**原始链接**: https://tushare.pro/document/2?doc_id=269

---

## 可转债赎回信息

接口：cb_call，可以通过数据工具调试和查看数据。描述：获取可转债到期赎回、强制赎回等信息。数据来源于公开披露渠道，供个人和机构研究使用，请不要用于数据商业目的。限量：单次最大2000条数据，可以根据日期循环提取，本接口需5000积分。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>转债代码，支持多值输入</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>N</td>
<td>公告日期(YYYYMMDD格式，下同)</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>公告开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>公告结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>转债代码</td>
</tr>
<tr>
<td>call_type</td>
<td>str</td>
<td>Y</td>
<td>赎回类型：到赎、强赎</td>
</tr>
<tr>
<td>is_call</td>
<td>str</td>
<td>Y</td>
<td>是否赎回：已满足强赎条件、公告提示强赎、公告实施强赎、公告到期赎回、公告不强赎</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>Y</td>
<td>公告/提示日期</td>
</tr>
<tr>
<td>call_date</td>
<td>str</td>
<td>Y</td>
<td>赎回日期</td>
</tr>
<tr>
<td>call_price</td>
<td>float</td>
<td>Y</td>
<td>赎回价格(含税，元/张)</td>
</tr>
<tr>
<td>call_price_tax</td>
<td>float</td>
<td>Y</td>
<td>赎回价格(扣税，元/张)</td>
</tr>
<tr>
<td>call_vol</td>
<td>float</td>
<td>Y</td>
<td>赎回债券数量(张)</td>
</tr>
<tr>
<td>call_amount</td>
<td>float</td>
<td>Y</td>
<td>赎回金额(万元)</td>
</tr>
<tr>
<td>payment_date</td>
<td>str</td>
<td>Y</td>
<td>行权后款项到账日</td>
</tr>
<tr>
<td>call_reg_date</td>
<td>str</td>
<td>Y</td>
<td>赎回登记日</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api('your token')

#获取可转债行情
df = pro.cb_call(fields='ts_code,call_type,is_call,ann_date,call_date,call_price')

```

数据示例

```
    ts_code call_type is_call  ann_date call_date call_price
0    123069.SZ        强赎   公告不强赎  20210821      None       None
1    113621.SH        强赎   公告不强赎  20210821      None       None
2    113528.SH        强赎   公告不强赎  20210821      None       None
3    113012.SH        强赎    公告强赎  20210818  20210903   100.6700
4    128113.SZ        强赎   公告不强赎  20210818      None       None
..         ...       ...     ...       ...       ...        ...
466  125069.SZ        强赎    公告强赎  20050429  20050422   101.8000
467  125630.SZ        强赎   公告不强赎  20040624      None       None
468  100009.SH        强赎    公告强赎  20040511  20040423   100.1300
469  125002.SZ        强赎    公告强赎  20040430  20040423   101.5000
470  125629.SZ        强赎    公告强赎  20040414  20040406   105.0000

```

### reference/接口文档/可转债转股价变动.md

# 可转债转股价变动

**文档ID**: 246
**原始链接**: https://tushare.pro/document/2?doc_id=246

---

## 可转债转股价变动

接口：cb_price_chg描述：获取可转债转股价变动限量：单次最大2000，总量不限制权限：本接口需单独开权限（跟积分没关系），具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>转债代码，支持多值输入</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>转债代码</td>
</tr>
<tr>
<td>bond_short_name</td>
<td>str</td>
<td>Y</td>
<td>转债简称</td>
</tr>
<tr>
<td>publish_date</td>
<td>str</td>
<td>Y</td>
<td>公告日期</td>
</tr>
<tr>
<td>change_date</td>
<td>str</td>
<td>Y</td>
<td>变动日期</td>
</tr>
<tr>
<td>convert_price_initial</td>
<td>float</td>
<td>Y</td>
<td>初始转股价格</td>
</tr>
<tr>
<td>convertprice_bef</td>
<td>float</td>
<td>Y</td>
<td>修正前转股价格</td>
</tr>
<tr>
<td>convertprice_aft</td>
<td>float</td>
<td>Y</td>
<td>修正后转股价格</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api(your token)
#获取可转债转股价变动
df = pro.cb_price_chg(ts_code="113556.SH,128114.SZ,128110.SZ",fields="ts_code,bond_short_name,change_date,convert_price_initial,convertprice_bef,convertprice_aft")

```

数据示例

```
 ts_code bond_short_name change_date convert_price_initial convertprice_bef convertprice_aft
0  113556.SH    至纯转债    20191220           29.4700             None             None
1  113556.SH    至纯转债    20200629           29.4700          29.4700          29.3800
2  128110.SZ    永兴转债    20200609           17.1600             None             None
3  128114.SZ    正邦转债    20200617           16.0900             None             None

```

### reference/接口文档/可转债转股结果.md

# 可转债转股结果

**文档ID**: 247
**原始链接**: https://tushare.pro/document/2?doc_id=247

---

## 可转债转股结果

接口：cb_share描述：获取可转债转股结果限量：单次最大2000，总量不限制权限：用户需要至少2000积分才可以调取，但有流量控制，5000积分以上频次相对较高，积分越多权限越大，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>转债代码，支持多值输入</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>Y</td>
<td>公告日期（YYYYMMDD格式，下同）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>公告开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>公告结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>债券代码</td>
</tr>
<tr>
<td>bond_short_name</td>
<td>str</td>
<td>Y</td>
<td>债券简称</td>
</tr>
<tr>
<td>publish_date</td>
<td>str</td>
<td>Y</td>
<td>公告日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>Y</td>
<td>统计截止日期</td>
</tr>
<tr>
<td>issue_size</td>
<td>float</td>
<td>Y</td>
<td>可转债发行总额</td>
</tr>
<tr>
<td>convert_price_initial</td>
<td>float</td>
<td>Y</td>
<td>初始转换价格</td>
</tr>
<tr>
<td>convert_price</td>
<td>float</td>
<td>Y</td>
<td>本次转换价格</td>
</tr>
<tr>
<td>convert_val</td>
<td>float</td>
<td>Y</td>
<td>本次转股金额</td>
</tr>
<tr>
<td>convert_vol</td>
<td>float</td>
<td>Y</td>
<td>本次转股数量</td>
</tr>
<tr>
<td>convert_ratio</td>
<td>float</td>
<td>Y</td>
<td>本次转股比例</td>
</tr>
<tr>
<td>acc_convert_val</td>
<td>float</td>
<td>Y</td>
<td>累计转股金额</td>
</tr>
<tr>
<td>acc_convert_vol</td>
<td>float</td>
<td>Y</td>
<td>累计转股数量</td>
</tr>
<tr>
<td>acc_convert_ratio</td>
<td>float</td>
<td>Y</td>
<td>累计转股比例</td>
</tr>
<tr>
<td>remain_size</td>
<td>float</td>
<td>Y</td>
<td>可转债剩余金额</td>
</tr>
<tr>
<td>total_shares</td>
<td>float</td>
<td>Y</td>
<td>转股后总股本</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api(your token)
#获取可转债转股结果
df = pro.cb_share(ts_code="113001.SH,110027.SH",fields="ts_code,end_date,convert_price,convert_val,convert_ratio,acc_convert_ratio")

```

数据示例

```
        ts_code    end_date convert_price   convert_val convert_ratio acc_convert_ratio
0    110027.SH  2015-02-16       12.0000  117572928.00      2.939323           99.9126
1    110027.SH  2015-02-13       12.0000  521211288.00     13.030282           96.9733
2    110027.SH  2015-02-12       12.0000  486077580.00     12.151940           83.9430
3    110027.SH  2015-02-11       12.0000  304362204.00      7.609055           71.7910
4    110027.SH  2015-02-10       12.0000  334752476.00      8.368812           64.1820
..         ...         ...           ...           ...           ...               ...
244  113001.SH  2010-12-10        3.7800       5998.86      0.000015            0.0002
245  113001.SH  2010-12-09        3.7800       5998.86      0.000015            0.0002
246  113001.SH  2010-12-06        3.7800      18994.50      0.000047            0.0002
247  113001.SH  2010-12-03        3.7800      12991.86      0.000032            0.0001
248  113001.SH  2010-12-02        3.7800      33982.20      0.000085            0.0001

```

### reference/接口文档/台湾电子产业月营收.md

# 台湾电子产业月营收

**文档ID**: 88
**原始链接**: https://tushare.pro/document/2?doc_id=88

---

## 台湾电子产业月营收

接口：tmt_twincome描述：获取台湾TMT电子产业领域各类产品月度营收数据。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>N</td>
<td>报告期</td>
</tr>
<tr>
<td>item</td>
<td>str</td>
<td>Y</td>
<td>产品代码</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>报告期开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>报告期结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>报告期</td>
</tr>
<tr>
<td>item</td>
<td>str</td>
<td>产品代码</td>
</tr>
<tr>
<td>op_income</td>
<td>str</td>
<td>月度收入</td>
</tr>
</tbody></table>
由于服务器压力，单次最多获取30个月数据，后续再逐步全部开放，目前可根据日期范围多次获取数据。

调用代码示例

```

pro = ts.pro_api()

#获取PCB月度营收
df = pro.tmt_twincome(item='8')

#获取PCB月度营收（20120101-20181010）
df = pro.tmt_twincome(item='8', start_date='20120101', end_date='20181010')

```

数据样例

```
        date item   op_income
0   20180731    8  35144753.0
1   20180629    8  30940090.0
2   20180531    8  30982240.0
3   20180430    8  30431976.0
4   20180331    8  29491108.0
5   20180227    8  24700223.0
6   20180131    8  32962014.0
7   20171229    8  32850818.0
8   20171130    8  34436396.0
9   20171031    8  33331667.0
10  20170930    8  34220623.0
11  20170831    8  32621006.0
12  20170731    8  30284562.0
13  20170630    8  29003264.0
14  20170531    8  28382449.0
15  20170428    8  27140270.0
16  20170331    8  29015642.0
17  20170224    8  26508381.0
18  20170124    8  26927481.0
19  20161230    8  29784865.0
20  20161130    8  31234845.0
21  20161031    8  30305625.0
22  20160930    8  30523650.0
23  20160831    8  30600923.0
24  20160729    8  29066800.0
25  20160630    8  27350576.0
26  20160531    8  27752376.0
27  20160429    8  26664433.0
28  20160331    8  27428746.0
29  20160226    8  22218229.0
```

产品代码列表

<table>
<thead>
<tr>
<th>TS代码</th>
<th>类别名称</th>
</tr>
</thead>
<tbody><tr>
<td>1</td>
<td>PC</td>
</tr>
<tr>
<td>2</td>
<td>NB</td>
</tr>
<tr>
<td>3</td>
<td>主机板</td>
</tr>
<tr>
<td>4</td>
<td>印刷电路板</td>
</tr>
<tr>
<td>5</td>
<td>IC载板</td>
</tr>
<tr>
<td>6</td>
<td>PCB组装</td>
</tr>
<tr>
<td>7</td>
<td>软板</td>
</tr>
<tr>
<td>8</td>
<td>PCB</td>
</tr>
<tr>
<td>9</td>
<td>PCB原料</td>
</tr>
<tr>
<td>10</td>
<td>铜箔基板</td>
</tr>
<tr>
<td>11</td>
<td>玻纤纱布</td>
</tr>
<tr>
<td>12</td>
<td>FCCL</td>
</tr>
<tr>
<td>13</td>
<td>显示卡</td>
</tr>
<tr>
<td>14</td>
<td>绘图卡</td>
</tr>
<tr>
<td>15</td>
<td>电视卡</td>
</tr>
<tr>
<td>16</td>
<td>泛工业电脑</td>
</tr>
<tr>
<td>17</td>
<td>POS</td>
</tr>
<tr>
<td>18</td>
<td>工业电脑</td>
</tr>
<tr>
<td>19</td>
<td>光电IO</td>
</tr>
<tr>
<td>20</td>
<td>监视器</td>
</tr>
<tr>
<td>21</td>
<td>扫描器</td>
</tr>
<tr>
<td>22</td>
<td>PC周边</td>
</tr>
<tr>
<td>23</td>
<td>储存媒体</td>
</tr>
<tr>
<td>24</td>
<td>光碟</td>
</tr>
<tr>
<td>25</td>
<td>硬盘磁盘</td>
</tr>
<tr>
<td>26</td>
<td>发光二极体</td>
</tr>
<tr>
<td>27</td>
<td>太阳能</td>
</tr>
<tr>
<td>28</td>
<td>LCD面板</td>
</tr>
<tr>
<td>29</td>
<td>背光模组</td>
</tr>
<tr>
<td>30</td>
<td>LCD原料</td>
</tr>
<tr>
<td>31</td>
<td>LCD其它</td>
</tr>
<tr>
<td>32</td>
<td>触控面板</td>
</tr>
<tr>
<td>33</td>
<td>监控系统</td>
</tr>
<tr>
<td>34</td>
<td>其它光电</td>
</tr>
<tr>
<td>35</td>
<td>电子零组件</td>
</tr>
<tr>
<td>36</td>
<td>二极体整流</td>
</tr>
<tr>
<td>37</td>
<td>连接器</td>
</tr>
<tr>
<td>38</td>
<td>电源供应器</td>
</tr>
<tr>
<td>39</td>
<td>机壳</td>
</tr>
<tr>
<td>40</td>
<td>被动元件</td>
</tr>
<tr>
<td>41</td>
<td>石英元件</td>
</tr>
<tr>
<td>42</td>
<td>3C二次电源</td>
</tr>
<tr>
<td>43</td>
<td>网路设备</td>
</tr>
<tr>
<td>44</td>
<td>数据机</td>
</tr>
<tr>
<td>45</td>
<td>网路卡</td>
</tr>
<tr>
<td>46</td>
<td>半导体</td>
</tr>
<tr>
<td>47</td>
<td>晶圆制造</td>
</tr>
<tr>
<td>48</td>
<td>IC封测</td>
</tr>
<tr>
<td>49</td>
<td>特用IC</td>
</tr>
<tr>
<td>50</td>
<td>记忆体模组</td>
</tr>
<tr>
<td>51</td>
<td>晶圆材料</td>
</tr>
<tr>
<td>52</td>
<td>IC设计</td>
</tr>
<tr>
<td>53</td>
<td>IC光罩</td>
</tr>
<tr>
<td>54</td>
<td>电子设备</td>
</tr>
<tr>
<td>55</td>
<td>手机</td>
</tr>
<tr>
<td>56</td>
<td>通讯设备</td>
</tr>
<tr>
<td>57</td>
<td>电信业</td>
</tr>
<tr>
<td>58</td>
<td>网路服务</td>
</tr>
<tr>
<td>59</td>
<td>卫星通讯</td>
</tr>
<tr>
<td>60</td>
<td>光纤通讯</td>
</tr>
<tr>
<td>61</td>
<td>3C通路</td>
</tr>
<tr>
<td>62</td>
<td>消费性电子</td>
</tr>
<tr>
<td>63</td>
<td>照相机</td>
</tr>
<tr>
<td>64</td>
<td>软件服务</td>
</tr>
<tr>
<td>65</td>
<td>系统整合</td>
</tr>
</tbody></table>

### reference/接口文档/台湾电子产业月营收明细.md

# 台湾电子产业月营收明细

**文档ID**: 87
**原始链接**: https://tushare.pro/document/2?doc_id=87

---

## 台湾电子产业月营收明细

接口：tmt_twincomedetail描述：获取台湾TMT行业上市公司各类产品月度营收情况。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>N</td>
<td>报告期</td>
</tr>
<tr>
<td>item</td>
<td>str</td>
<td>N</td>
<td>产品代码</td>
</tr>
<tr>
<td>symbol</td>
<td>str</td>
<td>N</td>
<td>公司代码</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>报告期开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>报告期结束日期</td>
</tr>
<tr>
<td>source</td>
<td>str</td>
<td>N</td>
<td>None</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>报告期</td>
</tr>
<tr>
<td>item</td>
<td>str</td>
<td>产品代码</td>
</tr>
<tr>
<td>symbol</td>
<td>str</td>
<td>公司代码</td>
</tr>
<tr>
<td>op_income</td>
<td>str</td>
<td>月度营收</td>
</tr>
<tr>
<td>consop_income</td>
<td>str</td>
<td>合并月度营收（默认不展示）</td>
</tr>
</tbody></table>
数据调用示例

```

pro = ts.pro_api()

#获取台湾松上电子PCB的月度营收数据
df = pro.tmt_twincomedetail(item='8', symbol='6156')

```

数据示例

```
        date item symbol  op_income
0   20180731    8   6156   429618.0
1   20180629    8   6156   367786.0
2   20180531    8   6156   415715.0
3   20180430    8   6156   395857.0
4   20180331    8   6156   405173.0
5   20180227    8   6156   252961.0
6   20180131    8   6156   472289.0
7   20171229    8   6156   408431.0
8   20171130    8   6156   390715.0
9   20171031    8   6156   298781.0
10  20170930    8   6156   367127.0
11  20170831    8   6156   396217.0
12  20170731    8   6156   373196.0
13  20170630    8   6156   380075.0
14  20170531    8   6156   443130.0
15  20170428    8   6156   426106.0
16  20170331    8   6156   418031.0
17  20170224    8   6156   298844.0
18  20170124    8   6156   327690.0
19  20161230    8   6156   431934.0
20  20161130    8   6156   417424.0
21  20161031    8   6156   362774.0
22  20160930    8   6156   392458.0
23  20160831    8   6156   408301.0
24  20160729    8   6156   293324.0
25  20160630    8   6156   329383.0
26  20160531    8   6156   323873.0
27  20160429    8   6156   372231.0
28  20160331    8   6156   388029.0
29  20160226    8   6156   225912.0
```

台湾公司代码

<table>
<thead>
<tr>
<th>symbol</th>
<th>name</th>
</tr>
</thead>
<tbody><tr>
<td>1333</td>
<td>恩得利</td>
</tr>
<tr>
<td>1336</td>
<td>台翰</td>
</tr>
<tr>
<td>1471</td>
<td>首利</td>
</tr>
<tr>
<td>1569</td>
<td>滨川</td>
</tr>
<tr>
<td>1582</td>
<td>信锦</td>
</tr>
<tr>
<td>1585</td>
<td>铠钜</td>
</tr>
<tr>
<td>1595</td>
<td>川宝</td>
</tr>
<tr>
<td>1785</td>
<td>光洋科</td>
</tr>
<tr>
<td>1815</td>
<td>富乔</td>
</tr>
<tr>
<td>2059</td>
<td>川湖</td>
</tr>
<tr>
<td>2301</td>
<td>光宝科</td>
</tr>
<tr>
<td>2302</td>
<td>丽正</td>
</tr>
<tr>
<td>2303</td>
<td>联电</td>
</tr>
<tr>
<td>2305</td>
<td>全友</td>
</tr>
<tr>
<td>2308</td>
<td>台达电</td>
</tr>
<tr>
<td>2312</td>
<td>金宝</td>
</tr>
<tr>
<td>2313</td>
<td>华通</td>
</tr>
<tr>
<td>2314</td>
<td>台扬</td>
</tr>
<tr>
<td>2315</td>
<td>神达电脑</td>
</tr>
<tr>
<td>2316</td>
<td>楠梓电</td>
</tr>
<tr>
<td>2317</td>
<td>鸿海</td>
</tr>
<tr>
<td>2321</td>
<td>东讯</td>
</tr>
<tr>
<td>2323</td>
<td>中环</td>
</tr>
<tr>
<td>2324</td>
<td>仁宝</td>
</tr>
<tr>
<td>2327</td>
<td>国巨</td>
</tr>
<tr>
<td>2328</td>
<td>广宇</td>
</tr>
<tr>
<td>2329</td>
<td>华泰</td>
</tr>
<tr>
<td>2330</td>
<td>台积电</td>
</tr>
<tr>
<td>2331</td>
<td>精英</td>
</tr>
<tr>
<td>2332</td>
<td>友讯</td>
</tr>
<tr>
<td>2337</td>
<td>旺宏</td>
</tr>
<tr>
<td>2338</td>
<td>光罩</td>
</tr>
<tr>
<td>2340</td>
<td>光磊</td>
</tr>
<tr>
<td>2342</td>
<td>茂矽</td>
</tr>
<tr>
<td>2344</td>
<td>华邦电</td>
</tr>
<tr>
<td>2345</td>
<td>智邦</td>
</tr>
<tr>
<td>2347</td>
<td>联强</td>
</tr>
<tr>
<td>2349</td>
<td>铼德</td>
</tr>
<tr>
<td>2351</td>
<td>顺德</td>
</tr>
<tr>
<td>2352</td>
<td>佳世达</td>
</tr>
<tr>
<td>2353</td>
<td>宏棋</td>
</tr>
<tr>
<td>2354</td>
<td>鸿准</td>
</tr>
<tr>
<td>2355</td>
<td>敬鹏</td>
</tr>
<tr>
<td>2356</td>
<td>英业达</td>
</tr>
<tr>
<td>2357</td>
<td>华硕</td>
</tr>
<tr>
<td>2359</td>
<td>所罗门</td>
</tr>
<tr>
<td>2360</td>
<td>致茂</td>
</tr>
<tr>
<td>2362</td>
<td>蓝天</td>
</tr>
<tr>
<td>2363</td>
<td>矽统</td>
</tr>
<tr>
<td>2364</td>
<td>伦飞</td>
</tr>
<tr>
<td>2365</td>
<td>昆盈</td>
</tr>
<tr>
<td>2367</td>
<td>?d华</td>
</tr>
<tr>
<td>2368</td>
<td>金像电</td>
</tr>
<tr>
<td>2369</td>
<td>菱生</td>
</tr>
<tr>
<td>2373</td>
<td>震旦行</td>
</tr>
<tr>
<td>2374</td>
<td>佳能</td>
</tr>
<tr>
<td>2375</td>
<td>智宝</td>
</tr>
<tr>
<td>2376</td>
<td>技嘉</td>
</tr>
<tr>
<td>2377</td>
<td>微星</td>
</tr>
<tr>
<td>2379</td>
<td>瑞昱</td>
</tr>
<tr>
<td>2380</td>
<td>虹光</td>
</tr>
<tr>
<td>2382</td>
<td>广达</td>
</tr>
<tr>
<td>2383</td>
<td>台光电</td>
</tr>
<tr>
<td>2385</td>
<td>群光</td>
</tr>
<tr>
<td>2387</td>
<td>精元</td>
</tr>
<tr>
<td>2388</td>
<td>威盛</td>
</tr>
<tr>
<td>2390</td>
<td>云辰</td>
</tr>
<tr>
<td>2392</td>
<td>正崴</td>
</tr>
<tr>
<td>2393</td>
<td>亿光</td>
</tr>
<tr>
<td>2395</td>
<td>研华</td>
</tr>
<tr>
<td>2397</td>
<td>友通</td>
</tr>
<tr>
<td>2399</td>
<td>映泰</td>
</tr>
<tr>
<td>2401</td>
<td>凌阳</td>
</tr>
<tr>
<td>2402</td>
<td>毅嘉</td>
</tr>
<tr>
<td>2404</td>
<td>汉唐</td>
</tr>
<tr>
<td>2405</td>
<td>浩鑫</td>
</tr>
<tr>
<td>2406</td>
<td>国硕</td>
</tr>
<tr>
<td>2408</td>
<td>南亚科</td>
</tr>
<tr>
<td>2409</td>
<td>友达</td>
</tr>
<tr>
<td>2412</td>
<td>中华电</td>
</tr>
<tr>
<td>2413</td>
<td>环科</td>
</tr>
<tr>
<td>2414</td>
<td>精技</td>
</tr>
<tr>
<td>2415</td>
<td>錩新</td>
</tr>
<tr>
<td>2417</td>
<td>圆刚</td>
</tr>
<tr>
<td>2419</td>
<td>仲琦</td>
</tr>
<tr>
<td>2420</td>
<td>新巨</td>
</tr>
<tr>
<td>2421</td>
<td>建准</td>
</tr>
<tr>
<td>2423</td>
<td>固纬</td>
</tr>
<tr>
<td>2424</td>
<td>陇华</td>
</tr>
<tr>
<td>2425</td>
<td>承启</td>
</tr>
<tr>
<td>2426</td>
<td>鼎元</td>
</tr>
<tr>
<td>2427</td>
<td>三商电</td>
</tr>
<tr>
<td>2428</td>
<td>兴勤</td>
</tr>
<tr>
<td>2429</td>
<td>铭旺科</td>
</tr>
<tr>
<td>2430</td>
<td>灿坤</td>
</tr>
<tr>
<td>2431</td>
<td>联昌</td>
</tr>
<tr>
<td>2433</td>
<td>互盛电</td>
</tr>
<tr>
<td>2434</td>
<td>统懋</td>
</tr>
<tr>
<td>2436</td>
<td>伟诠电</td>
</tr>
<tr>
<td>2438</td>
<td>翔耀</td>
</tr>
<tr>
<td>2439</td>
<td>美律</td>
</tr>
<tr>
<td>2440</td>
<td>太空梭</td>
</tr>
<tr>
<td>2441</td>
<td>超丰</td>
</tr>
<tr>
<td>2442</td>
<td>新美齐</td>
</tr>
<tr>
<td>2444</td>
<td>兆劲</td>
</tr>
<tr>
<td>2448</td>
<td>晶电</td>
</tr>
<tr>
<td>2449</td>
<td>京元电子</td>
</tr>
<tr>
<td>2450</td>
<td>神脑</td>
</tr>
<tr>
<td>2451</td>
<td>创见</td>
</tr>
<tr>
<td>2453</td>
<td>凌群</td>
</tr>
<tr>
<td>2454</td>
<td>联发科</td>
</tr>
<tr>
<td>2455</td>
<td>全新</td>
</tr>
<tr>
<td>2456</td>
<td>奇力新</td>
</tr>
<tr>
<td>2457</td>
<td>飞宏</td>
</tr>
<tr>
<td>2458</td>
<td>义隆</td>
</tr>
<tr>
<td>2459</td>
<td>敦吉</td>
</tr>
<tr>
<td>2460</td>
<td>建通</td>
</tr>
<tr>
<td>2461</td>
<td>光群雷</td>
</tr>
<tr>
<td>2462</td>
<td>良得电</td>
</tr>
<tr>
<td>2464</td>
<td>盟立</td>
</tr>
<tr>
<td>2465</td>
<td>丽台</td>
</tr>
<tr>
<td>2466</td>
<td>冠西电</td>
</tr>
<tr>
<td>2467</td>
<td>志圣</td>
</tr>
<tr>
<td>2468</td>
<td>华经</td>
</tr>
<tr>
<td>2471</td>
<td>资通</td>
</tr>
<tr>
<td>2472</td>
<td>立隆电</td>
</tr>
<tr>
<td>2474</td>
<td>可成</td>
</tr>
<tr>
<td>2475</td>
<td>华映</td>
</tr>
<tr>
<td>2476</td>
<td>钜祥</td>
</tr>
<tr>
<td>2477</td>
<td>美隆电</td>
</tr>
<tr>
<td>2478</td>
<td>大毅</td>
</tr>
<tr>
<td>2480</td>
<td>敦阳科</td>
</tr>
<tr>
<td>2481</td>
<td>强茂</td>
</tr>
<tr>
<td>2482</td>
<td>连宇</td>
</tr>
<tr>
<td>2483</td>
<td>百容</td>
</tr>
<tr>
<td>2484</td>
<td>希华</td>
</tr>
<tr>
<td>2485</td>
<td>兆赫</td>
</tr>
<tr>
<td>2486</td>
<td>一诠</td>
</tr>
<tr>
<td>2488</td>
<td>汉平</td>
</tr>
<tr>
<td>2489</td>
<td>瑞轩</td>
</tr>
<tr>
<td>2491</td>
<td>吉祥全</td>
</tr>
<tr>
<td>2492</td>
<td>华新科</td>
</tr>
<tr>
<td>2493</td>
<td>扬博</td>
</tr>
<tr>
<td>2495</td>
<td>普安</td>
</tr>
<tr>
<td>2496</td>
<td>卓越</td>
</tr>
<tr>
<td>2497</td>
<td>怡利电</td>
</tr>
<tr>
<td>2498</td>
<td>宏达电</td>
</tr>
<tr>
<td>2499</td>
<td>东贝</td>
</tr>
<tr>
<td>3002</td>
<td>欧格</td>
</tr>
<tr>
<td>3003</td>
<td>健和兴</td>
</tr>
<tr>
<td>3005</td>
<td>神基</td>
</tr>
<tr>
<td>3006</td>
<td>晶豪科</td>
</tr>
<tr>
<td>3008</td>
<td>大立光</td>
</tr>
<tr>
<td>3010</td>
<td>华立</td>
</tr>
<tr>
<td>3011</td>
<td>今皓</td>
</tr>
<tr>
<td>3013</td>
<td>晟铭电</td>
</tr>
<tr>
<td>3014</td>
<td>联阳</td>
</tr>
<tr>
<td>3015</td>
<td>全汉</td>
</tr>
<tr>
<td>3016</td>
<td>嘉晶</td>
</tr>
<tr>
<td>3017</td>
<td>奇鋐</td>
</tr>
<tr>
<td>3018</td>
<td>同开</td>
</tr>
<tr>
<td>3019</td>
<td>亚光</td>
</tr>
<tr>
<td>3021</td>
<td>鸿名</td>
</tr>
<tr>
<td>3022</td>
<td>威强电</td>
</tr>
<tr>
<td>3023</td>
<td>信邦</td>
</tr>
<tr>
<td>3024</td>
<td>忆声</td>
</tr>
<tr>
<td>3025</td>
<td>星通</td>
</tr>
<tr>
<td>3026</td>
<td>禾伸堂</td>
</tr>
<tr>
<td>3027</td>
<td>盛达</td>
</tr>
<tr>
<td>3028</td>
<td>增你强</td>
</tr>
<tr>
<td>3029</td>
<td>零壹</td>
</tr>
<tr>
<td>3030</td>
<td>德律</td>
</tr>
<tr>
<td>3031</td>
<td>佰鸿</td>
</tr>
<tr>
<td>3032</td>
<td>伟训</td>
</tr>
<tr>
<td>3033</td>
<td>威健</td>
</tr>
<tr>
<td>3034</td>
<td>联咏</td>
</tr>
<tr>
<td>3035</td>
<td>智原</td>
</tr>
<tr>
<td>3036</td>
<td>文晔</td>
</tr>
<tr>
<td>3037</td>
<td>欣兴</td>
</tr>
<tr>
<td>3038</td>
<td>全台</td>
</tr>
<tr>
<td>3041</td>
<td>扬智</td>
</tr>
<tr>
<td>3042</td>
<td>晶技</td>
</tr>
<tr>
<td>3043</td>
<td>科风</td>
</tr>
<tr>
<td>3044</td>
<td>健鼎</td>
</tr>
<tr>
<td>3045</td>
<td>台湾大</td>
</tr>
<tr>
<td>3046</td>
<td>建棋</td>
</tr>
<tr>
<td>3047</td>
<td>讯舟</td>
</tr>
<tr>
<td>3048</td>
<td>益登</td>
</tr>
<tr>
<td>3049</td>
<td>和鑫</td>
</tr>
<tr>
<td>3050</td>
<td>钰德</td>
</tr>
<tr>
<td>3051</td>
<td>力特</td>
</tr>
<tr>
<td>3054</td>
<td>立万利</td>
</tr>
<tr>
<td>3055</td>
<td>蔚华科</td>
</tr>
<tr>
<td>3057</td>
<td>乔鼎</td>
</tr>
<tr>
<td>3058</td>
<td>立德</td>
</tr>
<tr>
<td>3059</td>
<td>华晶科</td>
</tr>
<tr>
<td>3060</td>
<td>铭异</td>
</tr>
<tr>
<td>3062</td>
<td>建汉</td>
</tr>
<tr>
<td>3066</td>
<td>李洲</td>
</tr>
<tr>
<td>3067</td>
<td>全域</td>
</tr>
<tr>
<td>3071</td>
<td>协禧</td>
</tr>
<tr>
<td>3073</td>
<td>凯柏实业</td>
</tr>
<tr>
<td>3078</td>
<td>侨威</td>
</tr>
<tr>
<td>3081</td>
<td>联亚</td>
</tr>
<tr>
<td>3085</td>
<td>新零售</td>
</tr>
<tr>
<td>3088</td>
<td>艾讯</td>
</tr>
<tr>
<td>3089</td>
<td>元炬</td>
</tr>
<tr>
<td>3090</td>
<td>日电贸</td>
</tr>
<tr>
<td>3092</td>
<td>鸿硕</td>
</tr>
<tr>
<td>3093</td>
<td>港建</td>
</tr>
<tr>
<td>3094</td>
<td>联杰</td>
</tr>
<tr>
<td>3095</td>
<td>及成</td>
</tr>
<tr>
<td>3097</td>
<td>拍档</td>
</tr>
<tr>
<td>3105</td>
<td>稳懋</td>
</tr>
<tr>
<td>3114</td>
<td>好德</td>
</tr>
<tr>
<td>3115</td>
<td>宝岛极</td>
</tr>
<tr>
<td>3117</td>
<td>年程</td>
</tr>
<tr>
<td>3122</td>
<td>笙泉</td>
</tr>
<tr>
<td>3128</td>
<td>升锐</td>
</tr>
<tr>
<td>3130</td>
<td>一零四</td>
</tr>
<tr>
<td>3131</td>
<td>弘塑</td>
</tr>
<tr>
<td>3138</td>
<td>耀登</td>
</tr>
<tr>
<td>3141</td>
<td>晶宏</td>
</tr>
<tr>
<td>3144</td>
<td>新扬科</td>
</tr>
<tr>
<td>3147</td>
<td>大综</td>
</tr>
<tr>
<td>3149</td>
<td>正达</td>
</tr>
<tr>
<td>3150</td>
<td>钰宝</td>
</tr>
<tr>
<td>3152</td>
<td>景德</td>
</tr>
<tr>
<td>3158</td>
<td>嘉实</td>
</tr>
<tr>
<td>3163</td>
<td>波若威</td>
</tr>
<tr>
<td>3168</td>
<td>众福科</td>
</tr>
<tr>
<td>3169</td>
<td>亚信</td>
</tr>
<tr>
<td>3178</td>
<td>公准</td>
</tr>
<tr>
<td>3188</td>
<td>鑫龙腾</td>
</tr>
<tr>
<td>3189</td>
<td>景硕</td>
</tr>
<tr>
<td>3191</td>
<td>和进</td>
</tr>
<tr>
<td>3202</td>
<td>桦晟</td>
</tr>
<tr>
<td>3206</td>
<td>志丰</td>
</tr>
<tr>
<td>3207</td>
<td>耀胜</td>
</tr>
<tr>
<td>3209</td>
<td>全科</td>
</tr>
<tr>
<td>3211</td>
<td>顺达</td>
</tr>
<tr>
<td>3213</td>
<td>茂讯</td>
</tr>
<tr>
<td>3217</td>
<td>优群</td>
</tr>
<tr>
<td>3219</td>
<td>倚强</td>
</tr>
<tr>
<td>3221</td>
<td>台嘉硕</td>
</tr>
<tr>
<td>3224</td>
<td>三顾</td>
</tr>
<tr>
<td>3227</td>
<td>原相</td>
</tr>
<tr>
<td>3228</td>
<td>金丽科</td>
</tr>
<tr>
<td>3229</td>
<td>晟钛</td>
</tr>
<tr>
<td>3230</td>
<td>锦明</td>
</tr>
<tr>
<td>3231</td>
<td>纬创</td>
</tr>
<tr>
<td>3232</td>
<td>昱捷</td>
</tr>
<tr>
<td>3234</td>
<td>光环</td>
</tr>
<tr>
<td>3236</td>
<td>千如</td>
</tr>
<tr>
<td>3257</td>
<td>虹冠电</td>
</tr>
<tr>
<td>3259</td>
<td>鑫创</td>
</tr>
<tr>
<td>3260</td>
<td>威刚</td>
</tr>
<tr>
<td>3264</td>
<td>欣铨</td>
</tr>
<tr>
<td>3265</td>
<td>台星科</td>
</tr>
<tr>
<td>3268</td>
<td>海德威</td>
</tr>
<tr>
<td>3272</td>
<td>东硕</td>
</tr>
<tr>
<td>3276</td>
<td>宇环</td>
</tr>
<tr>
<td>3285</td>
<td>微端</td>
</tr>
<tr>
<td>3287</td>
<td>广寰科</td>
</tr>
<tr>
<td>3288</td>
<td>点晶</td>
</tr>
<tr>
<td>3289</td>
<td>宜特</td>
</tr>
<tr>
<td>3290</td>
<td>东浦</td>
</tr>
<tr>
<td>3294</td>
<td>英济</td>
</tr>
<tr>
<td>3296</td>
<td>胜德</td>
</tr>
<tr>
<td>3297</td>
<td>杭特</td>
</tr>
<tr>
<td>3299</td>
<td>帛汉</td>
</tr>
<tr>
<td>3303</td>
<td>岱棱</td>
</tr>
<tr>
<td>3305</td>
<td>升贸</td>
</tr>
<tr>
<td>3306</td>
<td>鼎天</td>
</tr>
<tr>
<td>3308</td>
<td>联德</td>
</tr>
<tr>
<td>3310</td>
<td>佳颖</td>
</tr>
<tr>
<td>3311</td>
<td>闳晖</td>
</tr>
<tr>
<td>3312</td>
<td>弘忆股</td>
</tr>
<tr>
<td>3313</td>
<td>斐成</td>
</tr>
<tr>
<td>3317</td>
<td>尼克森</td>
</tr>
<tr>
<td>3321</td>
<td>同泰</td>
</tr>
<tr>
<td>3322</td>
<td>建舜电</td>
</tr>
<tr>
<td>3323</td>
<td>加百裕</td>
</tr>
<tr>
<td>3324</td>
<td>双鸿</td>
</tr>
<tr>
<td>3325</td>
<td>旭品</td>
</tr>
<tr>
<td>3332</td>
<td>幸康</td>
</tr>
<tr>
<td>3338</td>
<td>泰硕</td>
</tr>
<tr>
<td>3339</td>
<td>泰谷</td>
</tr>
<tr>
<td>3349</td>
<td>宝德</td>
</tr>
<tr>
<td>3354</td>
<td>律胜</td>
</tr>
<tr>
<td>3356</td>
<td>奇偶</td>
</tr>
<tr>
<td>3357</td>
<td>台庆科</td>
</tr>
<tr>
<td>3360</td>
<td>尚立</td>
</tr>
<tr>
<td>3362</td>
<td>先进光</td>
</tr>
<tr>
<td>3363</td>
<td>上诠</td>
</tr>
<tr>
<td>3372</td>
<td>典范</td>
</tr>
<tr>
<td>3373</td>
<td>热映</td>
</tr>
<tr>
<td>3374</td>
<td>精材</td>
</tr>
<tr>
<td>3376</td>
<td>新日兴</td>
</tr>
<tr>
<td>3377</td>
<td>健格</td>
</tr>
<tr>
<td>3380</td>
<td>明泰</td>
</tr>
<tr>
<td>3383</td>
<td>新世纪</td>
</tr>
<tr>
<td>3388</td>
<td>崇越电</td>
</tr>
<tr>
<td>3390</td>
<td>旭软</td>
</tr>
<tr>
<td>3391</td>
<td>佳得</td>
</tr>
<tr>
<td>3402</td>
<td>汉科</td>
</tr>
<tr>
<td>3406</td>
<td>玉晶光</td>
</tr>
<tr>
<td>3413</td>
<td>京鼎</td>
</tr>
<tr>
<td>3416</td>
<td>融程电</td>
</tr>
<tr>
<td>3419</td>
<td>哗裕</td>
</tr>
<tr>
<td>3428</td>
<td>光燿科</td>
</tr>
<tr>
<td>3429</td>
<td>彦阳</td>
</tr>
<tr>
<td>3431</td>
<td>长天</td>
</tr>
<tr>
<td>3432</td>
<td>台端</td>
</tr>
<tr>
<td>3434</td>
<td>哲固</td>
</tr>
<tr>
<td>3437</td>
<td>荣创</td>
</tr>
<tr>
<td>3438</td>
<td>类比科</td>
</tr>
<tr>
<td>3441</td>
<td>联一光</td>
</tr>
<tr>
<td>3443</td>
<td>创意</td>
</tr>
<tr>
<td>3444</td>
<td>利机</td>
</tr>
<tr>
<td>3450</td>
<td>联钧</td>
</tr>
<tr>
<td>3452</td>
<td>益通</td>
</tr>
<tr>
<td>3454</td>
<td>晶睿</td>
</tr>
<tr>
<td>3455</td>
<td>由田</td>
</tr>
<tr>
<td>3465</td>
<td>祥业</td>
</tr>
<tr>
<td>3466</td>
<td>致振</td>
</tr>
<tr>
<td>3479</td>
<td>安勤</td>
</tr>
<tr>
<td>3481</td>
<td>群创</td>
</tr>
<tr>
<td>3483</td>
<td>力致</td>
</tr>
<tr>
<td>3484</td>
<td>崧腾</td>
</tr>
<tr>
<td>3485</td>
<td>叙丰</td>
</tr>
<tr>
<td>3490</td>
<td>单井</td>
</tr>
<tr>
<td>3491</td>
<td>升达科</td>
</tr>
<tr>
<td>3492</td>
<td>长盛</td>
</tr>
<tr>
<td>3494</td>
<td>诚研</td>
</tr>
<tr>
<td>3498</td>
<td>阳程</td>
</tr>
<tr>
<td>3499</td>
<td>环天科</td>
</tr>
<tr>
<td>3501</td>
<td>维熹</td>
</tr>
<tr>
<td>3504</td>
<td>扬明光</td>
</tr>
<tr>
<td>3508</td>
<td>位速</td>
</tr>
<tr>
<td>3511</td>
<td>矽玛</td>
</tr>
<tr>
<td>3512</td>
<td>皇龙</td>
</tr>
<tr>
<td>3514</td>
<td>昱晶</td>
</tr>
<tr>
<td>3515</td>
<td>华擎</td>
</tr>
<tr>
<td>3516</td>
<td>亚帝欧</td>
</tr>
<tr>
<td>3518</td>
<td>柏腾</td>
</tr>
<tr>
<td>3519</td>
<td>绿能</td>
</tr>
<tr>
<td>3520</td>
<td>振维</td>
</tr>
<tr>
<td>3521</td>
<td>鸿翊</td>
</tr>
<tr>
<td>3522</td>
<td>御顶</td>
</tr>
<tr>
<td>3523</td>
<td>迎辉</td>
</tr>
<tr>
<td>3526</td>
<td>凡甲</td>
</tr>
<tr>
<td>3527</td>
<td>聚积</td>
</tr>
<tr>
<td>3528</td>
<td>安驰</td>
</tr>
<tr>
<td>3529</td>
<td>力旺</td>
</tr>
<tr>
<td>3530</td>
<td>晶相光</td>
</tr>
<tr>
<td>3531</td>
<td>先益</td>
</tr>
<tr>
<td>3532</td>
<td>台胜科</td>
</tr>
<tr>
<td>3533</td>
<td>嘉泽</td>
</tr>
<tr>
<td>3535</td>
<td>晶彩科</td>
</tr>
<tr>
<td>3536</td>
<td>诚创</td>
</tr>
<tr>
<td>3537</td>
<td>堡达</td>
</tr>
<tr>
<td>3540</td>
<td>曜越</td>
</tr>
<tr>
<td>3541</td>
<td>西柏</td>
</tr>
<tr>
<td>3543</td>
<td>州巧</td>
</tr>
<tr>
<td>3545</td>
<td>敦泰</td>
</tr>
<tr>
<td>3548</td>
<td>兆利</td>
</tr>
<tr>
<td>3550</td>
<td>联颖</td>
</tr>
<tr>
<td>3551</td>
<td>世禾</td>
</tr>
<tr>
<td>3552</td>
<td>同致</td>
</tr>
<tr>
<td>3555</td>
<td>重鹏</td>
</tr>
<tr>
<td>3556</td>
<td>禾瑞亚</td>
</tr>
<tr>
<td>3557</td>
<td>嘉威</td>
</tr>
<tr>
<td>3558</td>
<td>神准</td>
</tr>
<tr>
<td>3561</td>
<td>升阳光电</td>
</tr>
<tr>
<td>3562</td>
<td>顶晶科</td>
</tr>
<tr>
<td>3563</td>
<td>牧德</td>
</tr>
<tr>
<td>3564</td>
<td>其阳</td>
</tr>
<tr>
<td>3566</td>
<td>太阳光</td>
</tr>
<tr>
<td>3567</td>
<td>逸昌</td>
</tr>
<tr>
<td>3570</td>
<td>大冢</td>
</tr>
<tr>
<td>3576</td>
<td>新日光</td>
</tr>
<tr>
<td>3577</td>
<td>泓格</td>
</tr>
<tr>
<td>3579</td>
<td>尚志</td>
</tr>
<tr>
<td>3580</td>
<td>友威科</td>
</tr>
<tr>
<td>3581</td>
<td>博磊</td>
</tr>
<tr>
<td>3583</td>
<td>辛耘</td>
</tr>
<tr>
<td>3585</td>
<td>联致</td>
</tr>
<tr>
<td>3587</td>
<td>闳康</td>
</tr>
<tr>
<td>3588</td>
<td>通嘉</td>
</tr>
<tr>
<td>3591</td>
<td>艾笛森</td>
</tr>
<tr>
<td>3592</td>
<td>瑞鼎</td>
</tr>
<tr>
<td>3593</td>
<td>力铭</td>
</tr>
<tr>
<td>3594</td>
<td>磐仪</td>
</tr>
<tr>
<td>3595</td>
<td>山太士</td>
</tr>
<tr>
<td>3596</td>
<td>智易</td>
</tr>
<tr>
<td>3597</td>
<td>映兴</td>
</tr>
<tr>
<td>3601</td>
<td>前源</td>
</tr>
<tr>
<td>3603</td>
<td>建祥国际</td>
</tr>
<tr>
<td>3605</td>
<td>宏致</td>
</tr>
<tr>
<td>3607</td>
<td>谷崧</td>
</tr>
<tr>
<td>3609</td>
<td>东林</td>
</tr>
<tr>
<td>3611</td>
<td>鼎翰</td>
</tr>
<tr>
<td>3615</td>
<td>安可</td>
</tr>
<tr>
<td>3617</td>
<td>硕天</td>
</tr>
<tr>
<td>3622</td>
<td>洋华</td>
</tr>
<tr>
<td>3623</td>
<td>富晶通</td>
</tr>
<tr>
<td>3624</td>
<td>光颉</td>
</tr>
<tr>
<td>3625</td>
<td>西胜</td>
</tr>
<tr>
<td>3627</td>
<td>华信科</td>
</tr>
<tr>
<td>3628</td>
<td>盈正</td>
</tr>
<tr>
<td>3629</td>
<td>地心引力</td>
</tr>
<tr>
<td>3630</td>
<td>新钜科</td>
</tr>
<tr>
<td>3631</td>
<td>晟楠</td>
</tr>
<tr>
<td>3632</td>
<td>研勤</td>
</tr>
<tr>
<td>3633</td>
<td>云光</td>
</tr>
<tr>
<td>3642</td>
<td>骏熠电</td>
</tr>
<tr>
<td>3644</td>
<td>凌嘉科</td>
</tr>
<tr>
<td>3645</td>
<td>达迈</td>
</tr>
<tr>
<td>3646</td>
<td>艾恩特</td>
</tr>
<tr>
<td>3652</td>
<td>精联</td>
</tr>
<tr>
<td>3653</td>
<td>健策</td>
</tr>
<tr>
<td>3659</td>
<td>百辰</td>
</tr>
<tr>
<td>3661</td>
<td>世芯-KY</td>
</tr>
<tr>
<td>3663</td>
<td>鑫科</td>
</tr>
<tr>
<td>3664</td>
<td>安瑞-KY</td>
</tr>
<tr>
<td>3665</td>
<td>贸联-KY</td>
</tr>
<tr>
<td>3666</td>
<td>光耀</td>
</tr>
<tr>
<td>3669</td>
<td>圆展</td>
</tr>
<tr>
<td>3672</td>
<td>康联讯</td>
</tr>
<tr>
<td>3673</td>
<td>TPK-KY</td>
</tr>
<tr>
<td>3674</td>
<td>康讯</td>
</tr>
<tr>
<td>3675</td>
<td>德微</td>
</tr>
<tr>
<td>3678</td>
<td>联享</td>
</tr>
<tr>
<td>3679</td>
<td>新至升</td>
</tr>
<tr>
<td>3680</td>
<td>家登</td>
</tr>
<tr>
<td>3682</td>
<td>亚太电</td>
</tr>
<tr>
<td>3684</td>
<td>荣昌</td>
</tr>
<tr>
<td>3685</td>
<td>元创精密</td>
</tr>
<tr>
<td>3686</td>
<td>达能</td>
</tr>
<tr>
<td>3688</td>
<td>华立捷</td>
</tr>
<tr>
<td>3689</td>
<td>涌德</td>
</tr>
<tr>
<td>3691</td>
<td>硕禾</td>
</tr>
<tr>
<td>3693</td>
<td>营邦</td>
</tr>
<tr>
<td>3694</td>
<td>海华</td>
</tr>
<tr>
<td>3697</td>
<td>F-晨星</td>
</tr>
<tr>
<td>3698</td>
<td>隆达</td>
</tr>
<tr>
<td>3701</td>
<td>大众控</td>
</tr>
<tr>
<td>3702</td>
<td>大联大</td>
</tr>
<tr>
<td>3704</td>
<td>合勤控</td>
</tr>
<tr>
<td>3706</td>
<td>神达</td>
</tr>
<tr>
<td>3707</td>
<td>汉磊</td>
</tr>
<tr>
<td>3709</td>
<td>鑫联大投控</td>
</tr>
<tr>
<td>3710</td>
<td>连展投控</td>
</tr>
<tr>
<td>3711</td>
<td>日月光投控</td>
</tr>
<tr>
<td>3712</td>
<td>永崴投控</td>
</tr>
<tr>
<td>4537</td>
<td>旭东</td>
</tr>
<tr>
<td>4542</td>
<td>科峤</td>
</tr>
<tr>
<td>4545</td>
<td>铭钰</td>
</tr>
<tr>
<td>4554</td>
<td>橙的</td>
</tr>
<tr>
<td>4729</td>
<td>荧茂</td>
</tr>
<tr>
<td>4760</td>
<td>勤凯</td>
</tr>
<tr>
<td>4903</td>
<td>联光通</td>
</tr>
<tr>
<td>4904</td>
<td>远传</td>
</tr>
<tr>
<td>4905</td>
<td>台联电</td>
</tr>
<tr>
<td>4906</td>
<td>正文</td>
</tr>
<tr>
<td>4908</td>
<td>前鼎</td>
</tr>
<tr>
<td>4909</td>
<td>新复兴</td>
</tr>
<tr>
<td>4912</td>
<td>联德控股-KY</td>
</tr>
<tr>
<td>4915</td>
<td>致伸</td>
</tr>
<tr>
<td>4916</td>
<td>事欣科</td>
</tr>
<tr>
<td>4919</td>
<td>新唐</td>
</tr>
<tr>
<td>4921</td>
<td>宏阳</td>
</tr>
<tr>
<td>4923</td>
<td>力士</td>
</tr>
<tr>
<td>4924</td>
<td>欣厚-KY</td>
</tr>
<tr>
<td>4925</td>
<td>智微</td>
</tr>
<tr>
<td>4927</td>
<td>泰鼎-KY</td>
</tr>
<tr>
<td>4931</td>
<td>新盛力</td>
</tr>
<tr>
<td>4933</td>
<td>友辉</td>
</tr>
<tr>
<td>4934</td>
<td>太极</td>
</tr>
<tr>
<td>4935</td>
<td>茂林-KY</td>
</tr>
<tr>
<td>4938</td>
<td>和硕</td>
</tr>
<tr>
<td>4939</td>
<td>亚电</td>
</tr>
<tr>
<td>4942</td>
<td>嘉彰</td>
</tr>
<tr>
<td>4943</td>
<td>康控-KY</td>
</tr>
<tr>
<td>4944</td>
<td>兆远</td>
</tr>
<tr>
<td>4947</td>
<td>昂宝-KY</td>
</tr>
<tr>
<td>4949</td>
<td>有成</td>
</tr>
<tr>
<td>4951</td>
<td>精拓科</td>
</tr>
<tr>
<td>4952</td>
<td>凌通</td>
</tr>
<tr>
<td>4953</td>
<td>纬软</td>
</tr>
<tr>
<td>4956</td>
<td>光鋐</td>
</tr>
<tr>
<td>4958</td>
<td>臻鼎-KY</td>
</tr>
<tr>
<td>4960</td>
<td>诚美材</td>
</tr>
<tr>
<td>4961</td>
<td>天钰</td>
</tr>
<tr>
<td>4966</td>
<td>谱瑞-KY</td>
</tr>
<tr>
<td>4967</td>
<td>十铨</td>
</tr>
<tr>
<td>4968</td>
<td>立积</td>
</tr>
<tr>
<td>4971</td>
<td>IET-KY</td>
</tr>
<tr>
<td>4972</td>
<td>汤石照明</td>
</tr>
<tr>
<td>4973</td>
<td>广颖</td>
</tr>
<tr>
<td>4974</td>
<td>亚泰</td>
</tr>
<tr>
<td>4976</td>
<td>佳凌</td>
</tr>
<tr>
<td>4977</td>
<td>众达-KY</td>
</tr>
<tr>
<td>4979</td>
<td>华星光</td>
</tr>
<tr>
<td>4980</td>
<td>佐臻</td>
</tr>
<tr>
<td>4984</td>
<td>科纳-KY</td>
</tr>
<tr>
<td>4987</td>
<td>科诚</td>
</tr>
<tr>
<td>4989</td>
<td>荣科</td>
</tr>
<tr>
<td>4991</td>
<td>环宇-KY</td>
</tr>
<tr>
<td>4994</td>
<td>传奇</td>
</tr>
<tr>
<td>4995</td>
<td>晶达</td>
</tr>
<tr>
<td>4999</td>
<td>鑫禾</td>
</tr>
<tr>
<td>5201</td>
<td>凯卫</td>
</tr>
<tr>
<td>5202</td>
<td>力新</td>
</tr>
<tr>
<td>5203</td>
<td>讯连</td>
</tr>
<tr>
<td>5205</td>
<td>中茂</td>
</tr>
<tr>
<td>5209</td>
<td>新鼎</td>
</tr>
<tr>
<td>5210</td>
<td>宝硕</td>
</tr>
<tr>
<td>5211</td>
<td>蒙恬</td>
</tr>
<tr>
<td>5212</td>
<td>凌网</td>
</tr>
<tr>
<td>5215</td>
<td>科嘉-KY</td>
</tr>
<tr>
<td>5216</td>
<td>优灯</td>
</tr>
<tr>
<td>5220</td>
<td>万达光电</td>
</tr>
<tr>
<td>5222</td>
<td>全讯</td>
</tr>
<tr>
<td>5223</td>
<td>安力-KY</td>
</tr>
<tr>
<td>5225</td>
<td>东科-KY</td>
</tr>
<tr>
<td>5227</td>
<td>立凯-KY</td>
</tr>
<tr>
<td>5228</td>
<td>钰铠</td>
</tr>
<tr>
<td>5230</td>
<td>雷笛克光学</td>
</tr>
<tr>
<td>5233</td>
<td>有量</td>
</tr>
<tr>
<td>5234</td>
<td>达兴材料</td>
</tr>
<tr>
<td>5240</td>
<td>建腾</td>
</tr>
<tr>
<td>5243</td>
<td>乙盛-KY</td>
</tr>
<tr>
<td>5244</td>
<td>弘凯</td>
</tr>
<tr>
<td>5245</td>
<td>智晶</td>
</tr>
<tr>
<td>5248</td>
<td>景传</td>
</tr>
<tr>
<td>5251</td>
<td>天钺电</td>
</tr>
<tr>
<td>5255</td>
<td>美桀</td>
</tr>
<tr>
<td>5256</td>
<td>锐捷</td>
</tr>
<tr>
<td>5258</td>
<td>虹堡</td>
</tr>
<tr>
<td>5259</td>
<td>清惠</td>
</tr>
<tr>
<td>5262</td>
<td>立达</td>
</tr>
<tr>
<td>5264</td>
<td>铠胜-KY</td>
</tr>
<tr>
<td>5267</td>
<td>龙翩</td>
</tr>
<tr>
<td>5269</td>
<td>祥硕</td>
</tr>
<tr>
<td>5271</td>
<td>紘通</td>
</tr>
<tr>
<td>5272</td>
<td>笙科</td>
</tr>
<tr>
<td>5274</td>
<td>信骅</td>
</tr>
<tr>
<td>5277</td>
<td>葳天</td>
</tr>
<tr>
<td>5281</td>
<td>大峡谷-KY</td>
</tr>
<tr>
<td>5283</td>
<td>禾联硕</td>
</tr>
<tr>
<td>5285</td>
<td>界霖</td>
</tr>
<tr>
<td>5289</td>
<td>宜鼎</td>
</tr>
<tr>
<td>5291</td>
<td>邑升</td>
</tr>
<tr>
<td>5294</td>
<td>捷音特</td>
</tr>
<tr>
<td>5297</td>
<td>广化</td>
</tr>
<tr>
<td>5299</td>
<td>杰力</td>
</tr>
<tr>
<td>5302</td>
<td>太欣</td>
</tr>
<tr>
<td>5304</td>
<td>鼎创达</td>
</tr>
<tr>
<td>5305</td>
<td>敦南</td>
</tr>
<tr>
<td>5309</td>
<td>系统电</td>
</tr>
<tr>
<td>5310</td>
<td>天刚</td>
</tr>
<tr>
<td>5314</td>
<td>世纪</td>
</tr>
<tr>
<td>5315</td>
<td>光联</td>
</tr>
<tr>
<td>5317</td>
<td>凯美</td>
</tr>
<tr>
<td>5321</td>
<td>友铨</td>
</tr>
<tr>
<td>5328</td>
<td>华容</td>
</tr>
<tr>
<td>5340</td>
<td>建荣</td>
</tr>
<tr>
<td>5344</td>
<td>立卫</td>
</tr>
<tr>
<td>5345</td>
<td>天扬</td>
</tr>
<tr>
<td>5347</td>
<td>世界</td>
</tr>
<tr>
<td>5348</td>
<td>系通</td>
</tr>
<tr>
<td>5349</td>
<td>先丰</td>
</tr>
<tr>
<td>5351</td>
<td>钰创</td>
</tr>
<tr>
<td>5353</td>
<td>台林</td>
</tr>
<tr>
<td>5355</td>
<td>佳总</td>
</tr>
<tr>
<td>5356</td>
<td>协益</td>
</tr>
<tr>
<td>5371</td>
<td>中光电</td>
</tr>
<tr>
<td>5381</td>
<td>合正</td>
</tr>
<tr>
<td>5383</td>
<td>金利</td>
</tr>
<tr>
<td>5386</td>
<td>青云</td>
</tr>
<tr>
<td>5388</td>
<td>中磊</td>
</tr>
<tr>
<td>5392</td>
<td>应华</td>
</tr>
<tr>
<td>5398</td>
<td>慕康生医</td>
</tr>
<tr>
<td>5403</td>
<td>中菲</td>
</tr>
<tr>
<td>5410</td>
<td>国众</td>
</tr>
<tr>
<td>5425</td>
<td>台半</td>
</tr>
<tr>
<td>5426</td>
<td>振发</td>
</tr>
<tr>
<td>5432</td>
<td>达威</td>
</tr>
<tr>
<td>5434</td>
<td>崇越</td>
</tr>
<tr>
<td>5438</td>
<td>东友</td>
</tr>
<tr>
<td>5439</td>
<td>高技</td>
</tr>
<tr>
<td>5443</td>
<td>均豪</td>
</tr>
<tr>
<td>5450</td>
<td>宝联通</td>
</tr>
<tr>
<td>5452</td>
<td>佶优</td>
</tr>
<tr>
<td>5457</td>
<td>宣德</td>
</tr>
<tr>
<td>5460</td>
<td>同协</td>
</tr>
<tr>
<td>5464</td>
<td>霖宏</td>
</tr>
<tr>
<td>5465</td>
<td>富骅</td>
</tr>
<tr>
<td>5468</td>
<td>凯钰</td>
</tr>
<tr>
<td>5469</td>
<td>瀚宇博</td>
</tr>
<tr>
<td>5471</td>
<td>松翰</td>
</tr>
<tr>
<td>5474</td>
<td>聪泰</td>
</tr>
<tr>
<td>5475</td>
<td>德宏</td>
</tr>
<tr>
<td>5480</td>
<td>统盟</td>
</tr>
<tr>
<td>5481</td>
<td>新华</td>
</tr>
<tr>
<td>5483</td>
<td>中美晶</td>
</tr>
<tr>
<td>5484</td>
<td>慧友</td>
</tr>
<tr>
<td>5487</td>
<td>通泰</td>
</tr>
<tr>
<td>5488</td>
<td>松普</td>
</tr>
<tr>
<td>5489</td>
<td>彩富</td>
</tr>
<tr>
<td>5490</td>
<td>同亨</td>
</tr>
<tr>
<td>5493</td>
<td>三联</td>
</tr>
<tr>
<td>5498</td>
<td>凯崴</td>
</tr>
<tr>
<td>5536</td>
<td>圣晖</td>
</tr>
<tr>
<td>6103</td>
<td>合邦</td>
</tr>
<tr>
<td>6104</td>
<td>创惟</td>
</tr>
<tr>
<td>6108</td>
<td>竞国</td>
</tr>
<tr>
<td>6109</td>
<td>亚元</td>
</tr>
<tr>
<td>6112</td>
<td>聚硕</td>
</tr>
<tr>
<td>6113</td>
<td>亚矽</td>
</tr>
<tr>
<td>6114</td>
<td>久威</td>
</tr>
<tr>
<td>6115</td>
<td>镒胜</td>
</tr>
<tr>
<td>6116</td>
<td>彩晶</td>
</tr>
<tr>
<td>6117</td>
<td>迎广</td>
</tr>
<tr>
<td>6118</td>
<td>建达</td>
</tr>
<tr>
<td>6120</td>
<td>达运</td>
</tr>
<tr>
<td>6121</td>
<td>新普</td>
</tr>
<tr>
<td>6123</td>
<td>上奇</td>
</tr>
<tr>
<td>6124</td>
<td>业强</td>
</tr>
<tr>
<td>6125</td>
<td>广运</td>
</tr>
<tr>
<td>6126</td>
<td>信音</td>
</tr>
<tr>
<td>6127</td>
<td>九豪</td>
</tr>
<tr>
<td>6128</td>
<td>上福</td>
</tr>
<tr>
<td>6129</td>
<td>普诚</td>
</tr>
<tr>
<td>6131</td>
<td>悠克</td>
</tr>
<tr>
<td>6133</td>
<td>金桥</td>
</tr>
<tr>
<td>6134</td>
<td>万旭</td>
</tr>
<tr>
<td>6136</td>
<td>富尔特</td>
</tr>
<tr>
<td>6138</td>
<td>茂达</td>
</tr>
<tr>
<td>6139</td>
<td>亚翔</td>
</tr>
<tr>
<td>6140</td>
<td>讯达</td>
</tr>
<tr>
<td>6141</td>
<td>柏承</td>
</tr>
<tr>
<td>6142</td>
<td>友劲</td>
</tr>
<tr>
<td>6143</td>
<td>振曜</td>
</tr>
<tr>
<td>6145</td>
<td>劲永</td>
</tr>
<tr>
<td>6146</td>
<td>耕兴</td>
</tr>
<tr>
<td>6147</td>
<td>颀邦</td>
</tr>
<tr>
<td>6148</td>
<td>骅宏资</td>
</tr>
<tr>
<td>6150</td>
<td>撼讯</td>
</tr>
<tr>
<td>6151</td>
<td>晋伦</td>
</tr>
<tr>
<td>6152</td>
<td>百一</td>
</tr>
<tr>
<td>6153</td>
<td>嘉联益</td>
</tr>
<tr>
<td>6154</td>
<td>顺发</td>
</tr>
<tr>
<td>6155</td>
<td>钧宝</td>
</tr>
<tr>
<td>6156</td>
<td>松上</td>
</tr>
<tr>
<td>6158</td>
<td>禾昌</td>
</tr>
<tr>
<td>6160</td>
<td>欣技</td>
</tr>
<tr>
<td>6161</td>
<td>捷波</td>
</tr>
<tr>
<td>6163</td>
<td>华电网</td>
</tr>
<tr>
<td>6164</td>
<td>华兴</td>
</tr>
<tr>
<td>6165</td>
<td>捷泰</td>
</tr>
<tr>
<td>6166</td>
<td>凌华</td>
</tr>
<tr>
<td>6167</td>
<td>久正</td>
</tr>
<tr>
<td>6168</td>
<td>宏齐</td>
</tr>
<tr>
<td>6170</td>
<td>统振</td>
</tr>
<tr>
<td>6172</td>
<td>互亿</td>
</tr>
<tr>
<td>6173</td>
<td>信昌电</td>
</tr>
<tr>
<td>6174</td>
<td>安棋</td>
</tr>
<tr>
<td>6175</td>
<td>立敦</td>
</tr>
<tr>
<td>6176</td>
<td>瑞仪</td>
</tr>
<tr>
<td>6182</td>
<td>合晶</td>
</tr>
<tr>
<td>6183</td>
<td>关贸</td>
</tr>
<tr>
<td>6185</td>
<td>帏翔</td>
</tr>
<tr>
<td>6187</td>
<td>万润</td>
</tr>
<tr>
<td>6188</td>
<td>广明</td>
</tr>
<tr>
<td>6189</td>
<td>丰艺</td>
</tr>
<tr>
<td>6190</td>
<td>万泰科</td>
</tr>
<tr>
<td>6191</td>
<td>精成科</td>
</tr>
<tr>
<td>6192</td>
<td>巨路</td>
</tr>
<tr>
<td>6194</td>
<td>育富</td>
</tr>
<tr>
<td>6196</td>
<td>帆宣</td>
</tr>
<tr>
<td>6197</td>
<td>佳必琪</td>
</tr>
<tr>
<td>6198</td>
<td>凌泰</td>
</tr>
<tr>
<td>6201</td>
<td>亚弘电</td>
</tr>
<tr>
<td>6202</td>
<td>盛群</td>
</tr>
<tr>
<td>6203</td>
<td>海韵电</td>
</tr>
<tr>
<td>6204</td>
<td>艾华</td>
</tr>
<tr>
<td>6205</td>
<td>诠欣</td>
</tr>
<tr>
<td>6206</td>
<td>飞捷</td>
</tr>
<tr>
<td>6207</td>
<td>雷科</td>
</tr>
<tr>
<td>6208</td>
<td>日扬</td>
</tr>
<tr>
<td>6209</td>
<td>今国光</td>
</tr>
<tr>
<td>6210</td>
<td>庆生</td>
</tr>
<tr>
<td>6213</td>
<td>联茂</td>
</tr>
<tr>
<td>6214</td>
<td>精诚</td>
</tr>
<tr>
<td>6215</td>
<td>和椿</td>
</tr>
<tr>
<td>6216</td>
<td>居易</td>
</tr>
<tr>
<td>6217</td>
<td>中探针</td>
</tr>
<tr>
<td>6218</td>
<td>豪勉</td>
</tr>
<tr>
<td>6220</td>
<td>岳丰</td>
</tr>
<tr>
<td>6221</td>
<td>晋泰</td>
</tr>
<tr>
<td>6222</td>
<td>上扬</td>
</tr>
<tr>
<td>6223</td>
<td>旺矽</td>
</tr>
<tr>
<td>6224</td>
<td>聚鼎</td>
</tr>
<tr>
<td>6225</td>
<td>天瀚</td>
</tr>
<tr>
<td>6226</td>
<td>光鼎</td>
</tr>
<tr>
<td>6227</td>
<td>茂纶</td>
</tr>
<tr>
<td>6228</td>
<td>全谱</td>
</tr>
<tr>
<td>6229</td>
<td>研通</td>
</tr>
<tr>
<td>6230</td>
<td>超众</td>
</tr>
<tr>
<td>6231</td>
<td>系微</td>
</tr>
<tr>
<td>6233</td>
<td>旺玖</td>
</tr>
<tr>
<td>6234</td>
<td>高侨</td>
</tr>
<tr>
<td>6235</td>
<td>华孚</td>
</tr>
<tr>
<td>6237</td>
<td>骅讯</td>
</tr>
<tr>
<td>6238</td>
<td>胜丽</td>
</tr>
<tr>
<td>6239</td>
<td>力成</td>
</tr>
<tr>
<td>6240</td>
<td>松岗</td>
</tr>
<tr>
<td>6241</td>
<td>易通展</td>
</tr>
<tr>
<td>6243</td>
<td>迅杰</td>
</tr>
<tr>
<td>6244</td>
<td>茂迪</td>
</tr>
<tr>
<td>6245</td>
<td>立端</td>
</tr>
<tr>
<td>6246</td>
<td>台龙</td>
</tr>
<tr>
<td>6247</td>
<td>淇誉电</td>
</tr>
<tr>
<td>6251</td>
<td>定颖</td>
</tr>
<tr>
<td>6257</td>
<td>矽格</td>
</tr>
<tr>
<td>6259</td>
<td>百徽</td>
</tr>
<tr>
<td>6261</td>
<td>久元</td>
</tr>
<tr>
<td>6263</td>
<td>普莱德</td>
</tr>
<tr>
<td>6265</td>
<td>方土昶</td>
</tr>
<tr>
<td>6266</td>
<td>泰咏</td>
</tr>
<tr>
<td>6269</td>
<td>台郡</td>
</tr>
<tr>
<td>6270</td>
<td>倍微</td>
</tr>
<tr>
<td>6271</td>
<td>同欣电</td>
</tr>
<tr>
<td>6272</td>
<td>骅升</td>
</tr>
<tr>
<td>6274</td>
<td>台燿</td>
</tr>
<tr>
<td>6275</td>
<td>元山</td>
</tr>
<tr>
<td>6276</td>
<td>安钛克</td>
</tr>
<tr>
<td>6277</td>
<td>宏正</td>
</tr>
<tr>
<td>6278</td>
<td>台表科</td>
</tr>
<tr>
<td>6279</td>
<td>胡连</td>
</tr>
<tr>
<td>6281</td>
<td>全国电</td>
</tr>
<tr>
<td>6282</td>
<td>康舒</td>
</tr>
<tr>
<td>6283</td>
<td>淳安</td>
</tr>
<tr>
<td>6284</td>
<td>佳邦</td>
</tr>
<tr>
<td>6285</td>
<td>启棋</td>
</tr>
<tr>
<td>6287</td>
<td>元隆</td>
</tr>
<tr>
<td>6288</td>
<td>联嘉</td>
</tr>
<tr>
<td>6289</td>
<td>华上</td>
</tr>
<tr>
<td>6290</td>
<td>良维</td>
</tr>
<tr>
<td>6291</td>
<td>沛亨</td>
</tr>
<tr>
<td>6292</td>
<td>迅德</td>
</tr>
<tr>
<td>6298</td>
<td>崴强</td>
</tr>
<tr>
<td>6403</td>
<td>群登</td>
</tr>
<tr>
<td>6404</td>
<td>通讯-KY</td>
</tr>
<tr>
<td>6405</td>
<td>悦城</td>
</tr>
<tr>
<td>6407</td>
<td>相互</td>
</tr>
<tr>
<td>6409</td>
<td>旭隼</td>
</tr>
<tr>
<td>6411</td>
<td>晶焱</td>
</tr>
<tr>
<td>6412</td>
<td>群电</td>
</tr>
<tr>
<td>6414</td>
<td>桦汉</td>
</tr>
<tr>
<td>6415</td>
<td>矽力-KY</td>
</tr>
<tr>
<td>6416</td>
<td>瑞祺电通</td>
</tr>
<tr>
<td>6417</td>
<td>韦侨</td>
</tr>
<tr>
<td>6418</td>
<td>咏升</td>
</tr>
<tr>
<td>6419</td>
<td>京晨科</td>
</tr>
<tr>
<td>6422</td>
<td>君耀-KY</td>
</tr>
<tr>
<td>6423</td>
<td>亿而得</td>
</tr>
<tr>
<td>6425</td>
<td>易发</td>
</tr>
<tr>
<td>6426</td>
<td>统新</td>
</tr>
<tr>
<td>6431</td>
<td>光丽-KY</td>
</tr>
<tr>
<td>6432</td>
<td>今展科</td>
</tr>
<tr>
<td>6434</td>
<td>达辉光电</td>
</tr>
<tr>
<td>6435</td>
<td>大中</td>
</tr>
<tr>
<td>6438</td>
<td>迅得</td>
</tr>
<tr>
<td>6441</td>
<td>广锭</td>
</tr>
<tr>
<td>6442</td>
<td>光圣</td>
</tr>
<tr>
<td>6443</td>
<td>元晶</td>
</tr>
<tr>
<td>6449</td>
<td>钰邦</td>
</tr>
<tr>
<td>6451</td>
<td>讯芯-KY</td>
</tr>
<tr>
<td>6456</td>
<td>GIS-KY</td>
</tr>
<tr>
<td>6457</td>
<td>紘康</td>
</tr>
<tr>
<td>6462</td>
<td>神盾</td>
</tr>
<tr>
<td>6465</td>
<td>威润</td>
</tr>
<tr>
<td>6470</td>
<td>宇智</td>
</tr>
<tr>
<td>6474</td>
<td>华豫宁</td>
</tr>
<tr>
<td>6475</td>
<td>岱炜</td>
</tr>
<tr>
<td>6477</td>
<td>安集</td>
</tr>
<tr>
<td>6485</td>
<td>点序</td>
</tr>
<tr>
<td>6486</td>
<td>互动</td>
</tr>
<tr>
<td>6488</td>
<td>环球晶</td>
</tr>
<tr>
<td>6489</td>
<td>德晶</td>
</tr>
<tr>
<td>6490</td>
<td>凌升科</td>
</tr>
<tr>
<td>6494</td>
<td>九齐</td>
</tr>
<tr>
<td>6498</td>
<td>久禾光</td>
</tr>
<tr>
<td>6510</td>
<td>精测</td>
</tr>
<tr>
<td>6511</td>
<td>绿晁</td>
</tr>
<tr>
<td>6512</td>
<td>启发电</td>
</tr>
<tr>
<td>6514</td>
<td>芮特-KY</td>
</tr>
<tr>
<td>6516</td>
<td>勤崴</td>
</tr>
<tr>
<td>6525</td>
<td>捷敏-KY</td>
</tr>
<tr>
<td>6529</td>
<td>研鼎</td>
</tr>
<tr>
<td>6530</td>
<td>创威</td>
</tr>
<tr>
<td>6531</td>
<td>爱普</td>
</tr>
<tr>
<td>6532</td>
<td>瑞耘</td>
</tr>
<tr>
<td>6533</td>
<td>晶心科</td>
</tr>
<tr>
<td>6536</td>
<td>硕丰</td>
</tr>
<tr>
<td>6538</td>
<td>仓和</td>
</tr>
<tr>
<td>6545</td>
<td>擎力</td>
</tr>
<tr>
<td>6548</td>
<td>长华科</td>
</tr>
<tr>
<td>6552</td>
<td>易华电</td>
</tr>
<tr>
<td>6555</td>
<td>荣炭</td>
</tr>
<tr>
<td>6556</td>
<td>胜品</td>
</tr>
<tr>
<td>6558</td>
<td>兴能高</td>
</tr>
<tr>
<td>6559</td>
<td>研晶</td>
</tr>
<tr>
<td>6560</td>
<td>欣普罗</td>
</tr>
<tr>
<td>6561</td>
<td>是方</td>
</tr>
<tr>
<td>6565</td>
<td>物联</td>
</tr>
<tr>
<td>6568</td>
<td>宏观</td>
</tr>
<tr>
<td>6570</td>
<td>维田</td>
</tr>
<tr>
<td>6573</td>
<td>虹扬-KY</td>
</tr>
<tr>
<td>6577</td>
<td>劲丰</td>
</tr>
<tr>
<td>6579</td>
<td>研扬</td>
</tr>
<tr>
<td>6584</td>
<td>南俊国际</td>
</tr>
<tr>
<td>6588</td>
<td>东典光电</td>
</tr>
<tr>
<td>6590</td>
<td>普鸿</td>
</tr>
<tr>
<td>6591</td>
<td>动力-KY</td>
</tr>
<tr>
<td>6593</td>
<td>台湾铭板</td>
</tr>
<tr>
<td>6594</td>
<td>展汇科</td>
</tr>
<tr>
<td>6597</td>
<td>立诚</td>
</tr>
<tr>
<td>6599</td>
<td>普达</td>
</tr>
<tr>
<td>6613</td>
<td>朋亿</td>
</tr>
<tr>
<td>6638</td>
<td>沅圣</td>
</tr>
<tr>
<td>6640</td>
<td>均华</td>
</tr>
<tr>
<td>6642</td>
<td>富致</td>
</tr>
<tr>
<td>6643</td>
<td>M31</td>
</tr>
<tr>
<td>6648</td>
<td>斯其大</td>
</tr>
<tr>
<td>6651</td>
<td>全宇昕</td>
</tr>
<tr>
<td>6653</td>
<td>嘉贸</td>
</tr>
<tr>
<td>6654</td>
<td>天正国际</td>
</tr>
<tr>
<td>6664</td>
<td>群翊</td>
</tr>
<tr>
<td>6667</td>
<td>信紘</td>
</tr>
<tr>
<td>6668</td>
<td>中扬光</td>
</tr>
<tr>
<td>6669</td>
<td>纬颖</td>
</tr>
<tr>
<td>6672</td>
<td>腾辉电子-KY</td>
</tr>
<tr>
<td>6673</td>
<td>和诠</td>
</tr>
<tr>
<td>6674</td>
<td>鋐寶科技</td>
</tr>
<tr>
<td>6679</td>
<td>钰太科技</td>
</tr>
<tr>
<td>6680</td>
<td>鑫创电子</td>
</tr>
<tr>
<td>6681</td>
<td>宏星技术</td>
</tr>
<tr>
<td>6682</td>
<td>硕钻材料</td>
</tr>
<tr>
<td>6683</td>
<td>雍智科技</td>
</tr>
<tr>
<td>6684</td>
<td>安格</td>
</tr>
<tr>
<td>6689</td>
<td>伊云谷</td>
</tr>
<tr>
<td>6690</td>
<td>安棋资讯</td>
</tr>
<tr>
<td>6691</td>
<td>洋基工程</td>
</tr>
<tr>
<td>7402</td>
<td>邑錡</td>
</tr>
<tr>
<td>7419</td>
<td>达胜</td>
</tr>
<tr>
<td>7423</td>
<td>奇多比</td>
</tr>
<tr>
<td>7428</td>
<td>戴维</td>
</tr>
<tr>
<td>7449</td>
<td>元皓</td>
</tr>
<tr>
<td>7455</td>
<td>桦纬</td>
</tr>
<tr>
<td>7492</td>
<td>一等一</td>
</tr>
<tr>
<td>7493</td>
<td>耀达</td>
</tr>
<tr>
<td>7495</td>
<td>凌云</td>
</tr>
<tr>
<td>7497</td>
<td>卡讯</td>
</tr>
<tr>
<td>7501</td>
<td>瀚铭</td>
</tr>
<tr>
<td>7503</td>
<td>自由系统</td>
</tr>
<tr>
<td>7504</td>
<td>时尚美人</td>
</tr>
<tr>
<td>7505</td>
<td>立达科</td>
</tr>
<tr>
<td>7506</td>
<td>动心医电</td>
</tr>
<tr>
<td>7510</td>
<td>棋苓</td>
</tr>
<tr>
<td>7511</td>
<td>宏景智权科技</td>
</tr>
<tr>
<td>7514</td>
<td>顶程国际</td>
</tr>
<tr>
<td>7517</td>
<td>都以特</td>
</tr>
<tr>
<td>7522</td>
<td>亚太开</td>
</tr>
<tr>
<td>7523</td>
<td>亚科国际</td>
</tr>
<tr>
<td>7531</td>
<td>昱家科技</td>
</tr>
<tr>
<td>7533</td>
<td>鑫豪</td>
</tr>
<tr>
<td>7541</td>
<td>彬腾</td>
</tr>
<tr>
<td>7545</td>
<td>台邦企业</td>
</tr>
<tr>
<td>7556</td>
<td>意德士</td>
</tr>
<tr>
<td>7557</td>
<td>牧阳能控</td>
</tr>
<tr>
<td>8011</td>
<td>台通</td>
</tr>
<tr>
<td>8016</td>
<td>矽创</td>
</tr>
<tr>
<td>8021</td>
<td>尖点</td>
</tr>
<tr>
<td>8024</td>
<td>佑华</td>
</tr>
<tr>
<td>8028</td>
<td>升阳半导体</td>
</tr>
<tr>
<td>8032</td>
<td>光菱</td>
</tr>
<tr>
<td>8034</td>
<td>荣群</td>
</tr>
<tr>
<td>8038</td>
<td>长园科</td>
</tr>
<tr>
<td>8039</td>
<td>台虹</td>
</tr>
<tr>
<td>8040</td>
<td>九暘</td>
</tr>
<tr>
<td>8042</td>
<td>金山电</td>
</tr>
<tr>
<td>8043</td>
<td>蜜望实</td>
</tr>
<tr>
<td>8045</td>
<td>达运光电</td>
</tr>
<tr>
<td>8046</td>
<td>南电</td>
</tr>
<tr>
<td>8047</td>
<td>星云</td>
</tr>
<tr>
<td>8048</td>
<td>德胜</td>
</tr>
<tr>
<td>8049</td>
<td>晶采</td>
</tr>
<tr>
<td>8050</td>
<td>广积</td>
</tr>
<tr>
<td>8054</td>
<td>安国</td>
</tr>
<tr>
<td>8059</td>
<td>凯硕</td>
</tr>
<tr>
<td>8064</td>
<td>东捷</td>
</tr>
<tr>
<td>8067</td>
<td>志旭</td>
</tr>
<tr>
<td>8068</td>
<td>全达</td>
</tr>
<tr>
<td>8069</td>
<td>元太</td>
</tr>
<tr>
<td>8070</td>
<td>长华</td>
</tr>
<tr>
<td>8071</td>
<td>能率网通</td>
</tr>
<tr>
<td>8072</td>
<td>升泰</td>
</tr>
<tr>
<td>8074</td>
<td>钜橡</td>
</tr>
<tr>
<td>8076</td>
<td>伍丰</td>
</tr>
<tr>
<td>8080</td>
<td>奥斯特</td>
</tr>
<tr>
<td>8081</td>
<td>致新</td>
</tr>
<tr>
<td>8084</td>
<td>巨虹</td>
</tr>
<tr>
<td>8085</td>
<td>福华</td>
</tr>
<tr>
<td>8086</td>
<td>宏捷科</td>
</tr>
<tr>
<td>8087</td>
<td>华镁鑫</td>
</tr>
<tr>
<td>8088</td>
<td>品安</td>
</tr>
<tr>
<td>8089</td>
<td>康全电讯</td>
</tr>
<tr>
<td>8091</td>
<td>翔名</td>
</tr>
<tr>
<td>8092</td>
<td>建萋</td>
</tr>
<tr>
<td>8093</td>
<td>保锐</td>
</tr>
<tr>
<td>8096</td>
<td>擎亚</td>
</tr>
<tr>
<td>8097</td>
<td>常珵</td>
</tr>
<tr>
<td>8099</td>
<td>大世科</td>
</tr>
<tr>
<td>8101</td>
<td>华冠</td>
</tr>
<tr>
<td>8103</td>
<td>瀚荃</td>
</tr>
<tr>
<td>8104</td>
<td>铼宝</td>
</tr>
<tr>
<td>8105</td>
<td>凌巨</td>
</tr>
<tr>
<td>8109</td>
<td>博大</td>
</tr>
<tr>
<td>8110</td>
<td>华东</td>
</tr>
<tr>
<td>8111</td>
<td>立棋</td>
</tr>
<tr>
<td>8112</td>
<td>至上</td>
</tr>
<tr>
<td>8114</td>
<td>振桦电</td>
</tr>
<tr>
<td>8115</td>
<td>帝闻</td>
</tr>
<tr>
<td>8119</td>
<td>公信</td>
</tr>
<tr>
<td>8121</td>
<td>越峰</td>
</tr>
<tr>
<td>8122</td>
<td>神通</td>
</tr>
<tr>
<td>8127</td>
<td>利泛</td>
</tr>
<tr>
<td>8131</td>
<td>福懋科</td>
</tr>
<tr>
<td>8147</td>
<td>正凌</td>
</tr>
<tr>
<td>8150</td>
<td>南茂</td>
</tr>
<tr>
<td>8155</td>
<td>博智</td>
</tr>
<tr>
<td>8163</td>
<td>达方</td>
</tr>
<tr>
<td>8171</td>
<td>天宇</td>
</tr>
<tr>
<td>8176</td>
<td>智捷</td>
</tr>
<tr>
<td>8179</td>
<td>旭德</td>
</tr>
<tr>
<td>8182</td>
<td>加高</td>
</tr>
<tr>
<td>8183</td>
<td>精星</td>
</tr>
<tr>
<td>8201</td>
<td>无敌</td>
</tr>
<tr>
<td>8210</td>
<td>勤诚</td>
</tr>
<tr>
<td>8213</td>
<td>志超</td>
</tr>
<tr>
<td>8215</td>
<td>明基材</td>
</tr>
<tr>
<td>8234</td>
<td>新汉</td>
</tr>
<tr>
<td>8240</td>
<td>华宏</td>
</tr>
<tr>
<td>8249</td>
<td>菱光</td>
</tr>
<tr>
<td>8261</td>
<td>富鼎</td>
</tr>
<tr>
<td>8271</td>
<td>宇瞻</td>
</tr>
<tr>
<td>8277</td>
<td>商丞</td>
</tr>
<tr>
<td>8281</td>
<td>欧普罗</td>
</tr>
<tr>
<td>8284</td>
<td>三竹</td>
</tr>
<tr>
<td>8287</td>
<td>英格尔</td>
</tr>
<tr>
<td>8289</td>
<td>泰艺</td>
</tr>
<tr>
<td>8291</td>
<td>尚茂</td>
</tr>
<tr>
<td>8298</td>
<td>威睿</td>
</tr>
<tr>
<td>8299</td>
<td>群联</td>
</tr>
<tr>
<td>8358</td>
<td>金居</td>
</tr>
<tr>
<td>8383</td>
<td>千附</td>
</tr>
<tr>
<td>8410</td>
<td>森田</td>
</tr>
<tr>
<td>8416</td>
<td>实威</td>
</tr>
<tr>
<td>8431</td>
<td>汇钻科</td>
</tr>
<tr>
<td>8455</td>
<td>大拓-KY</td>
</tr>
<tr>
<td>9912</td>
<td>伟联</td>
</tr>
</tbody></table>

### reference/接口文档/各渠道公募基金销售保有规模占比.md

# 各渠道公募基金销售保有规模占比

**文档ID**: 265
**原始链接**: https://tushare.pro/document/2?doc_id=265

---

## 各渠道公募基金销售保有规模占比

接口：fund_sales_ratio描述：获取各渠道公募基金销售保有规模占比数据，年度更新限量：单次最大100行数据，数据从2015年开始公布，当前数据量很小

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>年份</td>
<td>str</td>
<td>N</td>
<td>年度</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>year</td>
<td>int</td>
<td>Y</td>
<td>年度</td>
</tr>
<tr>
<td>bank</td>
<td>float</td>
<td>Y</td>
<td>商业银行（%）</td>
</tr>
<tr>
<td>sec_comp</td>
<td>float</td>
<td>Y</td>
<td>证券公司（%）</td>
</tr>
<tr>
<td>fund_comp</td>
<td>float</td>
<td>Y</td>
<td>基金公司直销（%）</td>
</tr>
<tr>
<td>indep_comp</td>
<td>float</td>
<td>Y</td>
<td>独立基金销售机构（%）</td>
</tr>
<tr>
<td>rests</td>
<td>float</td>
<td>Y</td>
<td>其他（%）</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

df = pro.fund_sales_ratio()


```

数据示例

```
   year   bank sec_comp fund_comp indep_comp rests
0  2015  25.22    10.01     61.90       2.14  0.73
1  2016  23.43     8.23     65.62       2.24  0.48
2  2017  24.41     6.05     65.38       3.84  0.32
3  2018  24.14     6.41     61.26       7.76  0.42
4  2019  23.59     7.59     57.29      11.03  0.49
```

### reference/接口文档/合约信息.md

# 合约信息

**文档ID**: 135
**原始链接**: https://tushare.pro/document/2?doc_id=135

---

## 期货合约信息表

接口：fut_basic描述：获取期货合约列表数据限量：单次最大10000积分：用户需要至少2000积分才可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>exchange</td>
<td>str</td>
<td>Y</td>
<td>交易所代码 CFFEX-中金所 DCE-大商所 CZCE-郑商所 SHFE-上期所 INE-上海国际能源交易中心 GFEX-广州期货交易所</td>
</tr>
<tr>
<td>fut_type</td>
<td>str</td>
<td>N</td>
<td>合约类型 (1 普通合约 2主力与连续合约 默认取全部)</td>
</tr>
<tr>
<td>fut_code</td>
<td>str</td>
<td>N</td>
<td>标准合约代码，如白银AG、AP鲜苹果等</td>
</tr>
<tr>
<td>list_date</td>
<td>str</td>
<td>N</td>
<td>上市开始日期(格式YYYYMMDD，从某日开始以来所有合约）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>合约代码</td>
</tr>
<tr>
<td>symbol</td>
<td>str</td>
<td>Y</td>
<td>交易标识</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>Y</td>
<td>交易市场</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>中文简称</td>
</tr>
<tr>
<td>fut_code</td>
<td>str</td>
<td>Y</td>
<td>合约产品代码</td>
</tr>
<tr>
<td>multiplier</td>
<td>float</td>
<td>Y</td>
<td>合约乘数(只适用于国债期货、指数期货)</td>
</tr>
<tr>
<td>trade_unit</td>
<td>str</td>
<td>Y</td>
<td>交易计量单位</td>
</tr>
<tr>
<td>per_unit</td>
<td>float</td>
<td>Y</td>
<td>交易单位(每手)</td>
</tr>
<tr>
<td>quote_unit</td>
<td>str</td>
<td>Y</td>
<td>报价单位</td>
</tr>
<tr>
<td>quote_unit_desc</td>
<td>str</td>
<td>Y</td>
<td>最小报价单位说明</td>
</tr>
<tr>
<td>d_mode_desc</td>
<td>str</td>
<td>Y</td>
<td>交割方式说明</td>
</tr>
<tr>
<td>list_date</td>
<td>str</td>
<td>Y</td>
<td>上市日期</td>
</tr>
<tr>
<td>delist_date</td>
<td>str</td>
<td>Y</td>
<td>最后交易日期</td>
</tr>
<tr>
<td>d_month</td>
<td>str</td>
<td>Y</td>
<td>交割月份</td>
</tr>
<tr>
<td>last_ddate</td>
<td>str</td>
<td>Y</td>
<td>最后交割日</td>
</tr>
<tr>
<td>trade_time_desc</td>
<td>str</td>
<td>N</td>
<td>交易时间说明</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api('your token')

df = pro.fut_basic(exchange='DCE', fut_type='1', fields='ts_code,symbol,name,list_date,delist_date')

```

数据示例

```
        ts_code  symbol      name   list_date    delist_date
0      P0805.DCE   P0805   棕榈油0805  20071029    20080516
1      P0806.DCE   P0806   棕榈油0806  20071029    20080616
2      P0807.DCE   P0807   棕榈油0807  20071029    20080714
3      P0808.DCE   P0808   棕榈油0808  20071029    20080814
4      P0811.DCE   P0811   棕榈油0811  20071115    20081114
5      P0812.DCE   P0812   棕榈油0812  20071217    20081212
6      P0901.DCE   P0901   棕榈油0901  20080116    20090116
7      P0903.DCE   P0903   棕榈油0903  20080317    20090313
8      P0906.DCE   P0906   棕榈油0906  20080617    20090612
9      P0908.DCE   P0908   棕榈油0908  20080815    20090814
10     P0911.DCE   P0911   棕榈油0911  20081117    20091113
11     P1001.DCE   P1001   棕榈油1001  20090119    20100115
12     P1002.DCE   P1002   棕榈油1002  20090216    20100212
13     P1003.DCE   P1003   棕榈油1003  20090316    20100312
14     P1004.DCE   P1004   棕榈油1004  20090416    20100415
15     Y0607.DCE   Y0607    豆油0607  20060109    20060714
16     Y0611.DCE   Y0611    豆油0611  20060118    20061114
17     Y0612.DCE   Y0612    豆油0612  20060315    20061214
18     Y0701.DCE   Y0701    豆油0701  20060315    20070117
19     Y0708.DCE   Y0708    豆油0708  20060815    20070814
20     Y0709.DCE   Y0709    豆油0709  20060915    20070914

```

### reference/接口文档/同花顺App热榜数.md

# 同花顺App热榜数

**文档ID**: 320
**原始链接**: https://tushare.pro/document/2?doc_id=320

---

## 同花顺热榜

接口：ths_hot描述：获取同花顺App热榜数据，包括热股、概念板块、ETF、可转债、港美股等等，每日盘中提取4次，收盘后4次，最晚22点提取一次。限量：单次最大2000条，可根据日期等参数循环获取全部数据积分：用户积5000积分可调取使用，积分获取办法请参阅积分获取办法注意：本接口只限个人学习和研究使用，如需商业用途，请自行联系同花顺解决数据采购问题。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS代码</td>
</tr>
<tr>
<td>market</td>
<td>str</td>
<td>N</td>
<td>热榜类型(热股、ETF、可转债、行业板块、概念板块、期货、港股、热基、美股)</td>
</tr>
<tr>
<td>is_new</td>
<td>str</td>
<td>N</td>
<td>是否最新（默认Y，如果为N则为盘中和盘后阶段采集，具体时间可参考rank_time字段，状态N每小时更新一次，状态Y更新时间为22：30）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>data_type</td>
<td>str</td>
<td>Y</td>
<td>数据类型</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>ts_name</td>
<td>str</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>rank</td>
<td>int</td>
<td>Y</td>
<td>排行</td>
</tr>
<tr>
<td>pct_change</td>
<td>float</td>
<td>Y</td>
<td>涨跌幅%</td>
</tr>
<tr>
<td>current_price</td>
<td>float</td>
<td>Y</td>
<td>当前价格</td>
</tr>
<tr>
<td>concept</td>
<td>str</td>
<td>Y</td>
<td>标签</td>
</tr>
<tr>
<td>rank_reason</td>
<td>str</td>
<td>Y</td>
<td>上榜解读</td>
</tr>
<tr>
<td>hot</td>
<td>float</td>
<td>Y</td>
<td>热度值</td>
</tr>
<tr>
<td>rank_time</td>
<td>str</td>
<td>Y</td>
<td>排行榜获取时间</td>
</tr>
</tbody></table>
接口示例

```

#获取查询月份券商金股
df = pro.ths_hot(trade_date='20240315', market='热股', fields='ts_code,ts_name,hot,concept')

```

数据示例

```
        ts_code ts_name       hot                  concept
0   300750.SZ    宁德时代  214462.0    ["钠离子电池", "同花顺漂亮100"]
1   603580.SH    艾艾精工  185431.0     ["人民币贬值受益", "台湾概念股"]
2   002085.SZ    万丰奥威  180332.0  ["飞行汽车(eVTOL)", "低空经济"]
3   600733.SH    北汽蓝谷  156000.0        ["一体化压铸", "华为汽车"]
4   603259.SH    药明康德  154360.0         ["CRO概念", "创新药"]
..        ...     ...       ...                      ...
95  300735.SZ    光弘科技   28528.0        ["智能穿戴", "EDR概念"]
96  002632.SZ    道明光学   28101.0       ["AI手机", "消费电子概念"]
97  601086.SH    国芳集团   28006.0          ["新零售", "网络直播"]
98  002406.SZ    远东传动   28003.0        ["工业互联网", "智能制造"]
99  600160.SH    巨化股份   27979.0      ["PVDF概念", "氟化工概念"]

```

数据来源

### reference/接口文档/同花顺概念和行业指数行情.md

# 同花顺概念和行业指数行情

**文档ID**: 260
**原始链接**: https://tushare.pro/document/2?doc_id=260

---

## 同花顺板块指数行情

接口：ths_daily描述：获取同花顺板块指数行情。注：数据版权归属同花顺，如做商业用途，请主动联系同花顺，如需帮助请联系微信：waditu_a限量：单次最大3000行数据（需6000积分），可根据指数代码、日期参数循环提取。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>指数代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（YYYYMMDD格式，下同）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS指数代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘点位</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘点位</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高点位</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低点位</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>昨日收盘点</td>
</tr>
<tr>
<td>avg_price</td>
<td>float</td>
<td>Y</td>
<td>平均价</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>Y</td>
<td>涨跌点位</td>
</tr>
<tr>
<td>pct_change</td>
<td>float</td>
<td>Y</td>
<td>涨跌幅</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>成交量</td>
</tr>
<tr>
<td>turnover_rate</td>
<td>float</td>
<td>Y</td>
<td>换手率</td>
</tr>
<tr>
<td>total_mv</td>
<td>float</td>
<td>N</td>
<td>总市值</td>
</tr>
<tr>
<td>float_mv</td>
<td>float</td>
<td>N</td>
<td>流通市值</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

df = pro.ths_daily(ts_code='865001.TI', start_date='20200101', end_date='20210101', fields='ts_code,trade_date,open,close,high,low,pct_change')

```

数据样例

```
       ts_code trade_date      close       open       high        low pct_change           vol
0    865001.TI   20201231  1664.7530  1660.7060  1671.2290  1649.4200     0.5646  13224.260000
1    865001.TI   20201230  1655.4070  1644.5950  1664.2290  1638.1100     0.3073  10815.800000
2    865001.TI   20201229  1650.3360  1686.1620  1686.1620  1639.0530    -1.6263  11763.170000
3    865001.TI   20201228  1677.6190  1682.5670  1689.8980  1667.2110     0.6698  11813.210000
4    865001.TI   20201224  1666.4570  1663.3270  1668.8490  1648.7920     0.6533   6571.630000
..         ...        ...        ...        ...        ...        ...        ...           ...
229  865001.TI   20200108  1315.8190  1313.4520  1323.2140  1312.7090     0.2567  33180.860000
230  865001.TI   20200107  1312.4500  1319.8580  1323.1850  1311.2390    -0.6790  20959.510000
231  865001.TI   20200106  1321.4230  1322.8090  1328.0270  1314.8890    -0.5953  21283.400000
232  865001.TI   20200103  1329.3370  1309.6150  1330.6640  1309.2810     0.6505  28610.530000
233  865001.TI   20200102  1320.7460  1342.6220  1343.1260  1308.6630    -1.1273  26149.740000    

```

### reference/接口文档/同花顺涨跌停榜单.md

# 同花顺涨跌停榜单

**文档ID**: 355
**原始链接**: https://tushare.pro/document/2?doc_id=355

---

## 涨跌停榜单（同花顺）

接口：limit_list_ths描述：获取同花顺每日涨跌停榜单数据，历史数据从20231101开始提供，增量每天16点左右更新限量：单次最大4000条，可根据日期或股票代码循环提取积分：8000积分以上每分钟500次，每天总量不限制，具体请参阅积分获取办法注意：本接口只限个人学习和研究使用，如需商业用途，请自行联系同花顺解决数据采购问题。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>limit_type</td>
<td>str</td>
<td>N</td>
<td>涨停池、连扳池、冲刺涨停、炸板池、跌停池，默认：涨停池</td>
</tr>
<tr>
<td>market</td>
<td>str</td>
<td>N</td>
<td>HS-沪深主板 GEM-创业板 STAR-科创板</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>price</td>
<td>float</td>
<td>Y</td>
<td>收盘价(元)</td>
</tr>
<tr>
<td>pct_chg</td>
<td>float</td>
<td>Y</td>
<td>涨跌幅%</td>
</tr>
<tr>
<td>open_num</td>
<td>int</td>
<td>Y</td>
<td>打开次数</td>
</tr>
<tr>
<td>lu_desc</td>
<td>str</td>
<td>Y</td>
<td>涨停原因</td>
</tr>
<tr>
<td>limit_type</td>
<td>str</td>
<td>Y</td>
<td>板单类别</td>
</tr>
<tr>
<td>tag</td>
<td>str</td>
<td>Y</td>
<td>涨停标签</td>
</tr>
<tr>
<td>status</td>
<td>str</td>
<td>Y</td>
<td>涨停状态（N连板、一字板）</td>
</tr>
<tr>
<td>first_lu_time</td>
<td>str</td>
<td>N</td>
<td>首次涨停时间</td>
</tr>
<tr>
<td>last_lu_time</td>
<td>str</td>
<td>N</td>
<td>最后涨停时间</td>
</tr>
<tr>
<td>first_ld_time</td>
<td>str</td>
<td>N</td>
<td>首次跌停时间</td>
</tr>
<tr>
<td>last_ld_time</td>
<td>str</td>
<td>N</td>
<td>最后跌停时间</td>
</tr>
<tr>
<td>limit_order</td>
<td>float</td>
<td>Y</td>
<td>封单量(元</td>
</tr>
<tr>
<td>limit_amount</td>
<td>float</td>
<td>Y</td>
<td>封单额(元</td>
</tr>
<tr>
<td>turnover_rate</td>
<td>float</td>
<td>Y</td>
<td>换手率%</td>
</tr>
<tr>
<td>free_float</td>
<td>float</td>
<td>Y</td>
<td>实际流通(元</td>
</tr>
<tr>
<td>lu_limit_order</td>
<td>float</td>
<td>Y</td>
<td>最大封单(元</td>
</tr>
<tr>
<td>limit_up_suc_rate</td>
<td>float</td>
<td>Y</td>
<td>近一年涨停封板率</td>
</tr>
<tr>
<td>turnover</td>
<td>float</td>
<td>Y</td>
<td>成交额</td>
</tr>
<tr>
<td>rise_rate</td>
<td>float</td>
<td>N</td>
<td>涨速</td>
</tr>
<tr>
<td>sum_float</td>
<td>float</td>
<td>N</td>
<td>总市值（亿元）</td>
</tr>
<tr>
<td>market_type</td>
<td>str</td>
<td>Y</td>
<td>股票类型：HS沪深主板、GEM创业板、STAR科创板</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

df = pro.limit_list_ths(trade_date='20241125', limit_type='涨停池', fields='ts_code,trade_date,tag,status,lu_desc')

```

数据样例

```
     trade_date   ts_code              lu_desc         tag          status
0     20241125  603518.SH              服装家纺+电商    首板    换手板
1     20241125  003036.SZ  高端纺织机械设备+近年来收购了2家公司  4天4板    T字板
2     20241125  301268.SZ    精密结构件+华为+光伏+一体化压铸    首板    换手板
3     20241125  603655.SH     橡胶+汽车零部件+间接供货特斯拉  2天2板    换手板
4     20241125  600119.SH    上海国资+产业投资+物流+跨境电商  4天2板    换手板
..         ...        ...                  ...   ...    ...
149   20241125  002348.SZ        固态电池+玩具+互联网教育  4天2板    一字板
150   20241125  002175.SZ   “东方系”+芯片+智能制造+物业管理  4天4板    一字板
151   20241125  002155.SZ       湖南万古金矿田探矿获重大突破  3天3板    一字板
152   20241125  002117.SZ   智能机器人+拟向子公司增资+AI应用  2天2板    一字板
153   20241125  002103.SZ       IP产品+广告营销+跨境电商  7天5板    一字板

```

### reference/接口文档/同花顺行业概念成分.md

# 同花顺行业概念成分

**文档ID**: 261
**原始链接**: https://tushare.pro/document/2?doc_id=261

---

## 同花顺概念板块成分

接口：ths_member描述：获取同花顺概念板块成分列表注：数据版权归属同花顺，如做商业用途，请主动联系同花顺。限量：用户积累6000积分可调取，每分钟可调取200次，可按概念板块代码循环提取所有成分

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>板块指数代码</td>
</tr>
<tr>
<td>con_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
</tbody>
</table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>指数代码</td>
</tr>
<tr>
<td>con_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>con_name</td>
<td>str</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>weight</td>
<td>float</td>
<td>N</td>
<td>权重(暂无)</td>
</tr>
<tr>
<td>in_date</td>
<td>str</td>
<td>N</td>
<td>纳入日期(暂无)</td>
</tr>
<tr>
<td>out_date</td>
<td>str</td>
<td>N</td>
<td>剔除日期(暂无)</td>
</tr>
<tr>
<td>is_new</td>
<td>str</td>
<td>N</td>
<td>是否最新Y是N否</td>
</tr>
</tbody>
</table>
接口示例

```
pro = ts.pro_api()

df = pro.ths_member(ts_code='885800.TI')

```

数据样例

```
  ts_code         con_code     con_name
0   885800.TI  000016.SZ  深康佳A
1   885800.TI  000049.SZ  德赛电池
2   885800.TI  002008.SZ  大族激光
3   885800.TI  002036.SZ  联创电子
4   885800.TI  002055.SZ  得润电子
..        ...        ...   ...
87  885800.TI  688127.SH  蓝特光学
88  885800.TI  688157.SH  松井股份
89  885800.TI  688286.SH  敏芯股份
90  885800.TI  688312.SH  燕麦科技
91  885800.TI  688386.SH  泛亚微透

[92 rows x 3 columns]

```

### reference/接口文档/同花顺行业概念板块.md

# 同花顺行业概念板块

**文档ID**: 259
**原始链接**: https://tushare.pro/document/2?doc_id=259

---

## 同花顺概念和行业指数

接口：ths_index描述：获取同花顺板块指数。注：数据版权归属同花顺，如做商业用途，请主动联系同花顺，如需帮助请联系微信：waditu_a权限：本接口需有6000积分，单次最大返回5000行数据，一次可提取全部数据，请勿循环提取。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>指数代码</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>N</td>
<td>市场类型A-a股 HK-港股 US-美股</td>
</tr>
<tr>
<td>type</td>
<td>str</td>
<td>N</td>
<td>指数类型 N-概念指数 I-行业指数 R-地域指数 S-同花顺特色指数 ST-同花顺风格指数 TH-同花顺主题指数 BB-同花顺宽基指数</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>名称</td>
</tr>
<tr>
<td>count</td>
<td>int</td>
<td>Y</td>
<td>成分个数</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>Y</td>
<td>交易所</td>
</tr>
<tr>
<td>list_date</td>
<td>str</td>
<td>Y</td>
<td>上市日期</td>
</tr>
<tr>
<td>type</td>
<td>str</td>
<td>Y</td>
<td>N概念指数S特色指数</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

df = pro.ths_index()

```

数据样例

```
       ts_code     name       count exchange list_date type
0    885835.TI     参股银行    126        A  20190416    N
1    885472.TI    上海自贸区     51        A  20130813    N
2    885788.TI     网络直播     63        A  20180312    N
3    885881.TI      云办公     29        A  20200203    N
4    885785.TI     小米概念     91        A  20180306    N
..         ...      ...    ...      ...       ...  ...
266  885566.TI      大飞机     58        A  20140519    N
267  885841.TI  草地贪夜蛾防治     18        A  20190517    N
268  885760.TI    装配式建筑     50        A  20170918    N
269  885909.TI     辅助生殖     15        A  20201023    N
270  885883.TI   医疗废物处理     25        A  20200207    N

```

### reference/接口文档/周_月线复权行情(每日更新).md

# 周/月线复权行情(每日更新)

**文档ID**: 365
**原始链接**: https://tushare.pro/document/2?doc_id=365

---

## 股票周/月线行情(复权--每日更新)

接口：stk_week_month_adj描述：股票周/月线行情(复权--每日更新)限量：单次最大6000,可使用交易日期循环提取，总量不限制积分：用户需要至少2000积分才可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（格式：YYYYMMDD，每周或每月最后一天的日期）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始交易日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束交易日期</td>
</tr>
<tr>
<td>freq</td>
<td>str</td>
<td>Y</td>
<td>频率week周，month月</td>
</tr>
</tbody></table>
<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期（每周五或者月末日期）</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>Y</td>
<td>计算截至日期</td>
</tr>
<tr>
<td>freq</td>
<td>str</td>
<td>Y</td>
<td>频率(周week,月month)</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>(周/月)开盘价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>(周/月)最高价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>(周/月)最低价</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>(周/月)收盘价</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>上一(周/月)收盘价【除权价，前复权】</td>
</tr>
<tr>
<td>open_qfq</td>
<td>float</td>
<td>Y</td>
<td>前复权(周/月)开盘价</td>
</tr>
<tr>
<td>high_qfq</td>
<td>float</td>
<td>Y</td>
<td>前复权(周/月)最高价</td>
</tr>
<tr>
<td>low_qfq</td>
<td>float</td>
<td>Y</td>
<td>前复权(周/月)最低价</td>
</tr>
<tr>
<td>close_qfq</td>
<td>float</td>
<td>Y</td>
<td>前复权(周/月)收盘价</td>
</tr>
<tr>
<td>open_hfq</td>
<td>float</td>
<td>Y</td>
<td>后复权(周/月)开盘价</td>
</tr>
<tr>
<td>high_hfq</td>
<td>float</td>
<td>Y</td>
<td>后复权(周/月)最高价</td>
</tr>
<tr>
<td>low_hfq</td>
<td>float</td>
<td>Y</td>
<td>后复权(周/月)最低价</td>
</tr>
<tr>
<td>close_hfq</td>
<td>float</td>
<td>Y</td>
<td>后复权(周/月)收盘价</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>(周/月)成交量</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>(周/月)成交额</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>Y</td>
<td>(周/月)涨跌额</td>
</tr>
<tr>
<td>pct_chg</td>
<td>float</td>
<td>Y</td>
<td>(周/月)涨跌幅 【基于除权后的昨收计算的涨跌幅：（今收-除权昨收）/除权昨收 】</td>
</tr>
</tbody></table>
```

pro = ts.pro_api()

df=pro.stk_week_month_adj(ts_code='000001.SZ',freq='week')

```

数据样例

```
       ts_code  trade_date  freq   open   high    low  close  pre_close  open_qfq  high_qfq  low_qfq  close_qfq  open_hfq  high_hfq  low_hfq  close_hfq         vol      amount  change  pct_chg
0     000001.SZ   20250117  week  11.25  11.59  11.08  11.45      11.30     11.25     11.59    11.08      11.45   1437.57   1481.02  1415.85    1463.13  4353954.80  4963695.53    0.15     0.01
1     000001.SZ   20250110  week  11.38  11.63  11.22  11.30      11.38     11.38     11.63    11.22      11.30   1454.18   1486.13  1433.74    1443.96  4445402.00  5079074.95   -0.08    -0.01
2     000001.SZ   20250103  week  11.78  11.99  11.36  11.38      11.83     11.78     11.99    11.36      11.38   1505.30   1532.13  1451.63    1454.18  5801491.12  6781578.23   -0.45    -0.04
3     000001.SZ   20241227  week  11.64  12.02  11.64  11.83      11.62     11.64     12.02    11.64      11.83   1487.41   1535.96  1487.41    1511.69  6775611.59  8011303.78    0.21     0.02
4     000001.SZ   20241220  week  11.56  11.74  11.52  11.62      11.56     11.56     11.74    11.52      11.62   1477.18   1500.19  1472.07    1484.85  4036452.70  4689640.57    0.06     0.01
...         ...        ...   ...    ...    ...    ...    ...        ...       ...       ...      ...        ...       ...       ...      ...        ...         ...         ...     ...      ...
1687  000001.SZ   19910503  week  43.90  43.90  43.24  43.24      44.34      0.34      0.48     0.34       0.48     43.90     61.24    43.68      60.93       11.00       48.00   -1.10    -0.02
1688  000001.SZ   19910426  week  45.00  45.00  44.34  44.34      45.46      0.35      0.35     0.35       0.35     45.00     45.00    44.34      44.34       67.00      300.00   -1.12    -0.02
1689  000001.SZ   19910419  week  46.38  46.38  45.69  45.69      47.08      0.36      0.36     0.36       0.36     46.38     46.38    45.69      45.69        9.00       41.00   -1.39    -0.03
1690  000001.SZ   19910412  week  48.04  48.04  47.08  47.08      48.52      0.38      0.38     0.37       0.37     48.04     48.04    47.08      47.08       29.00      138.00   -1.44    -0.03
1691  000001.SZ   19910405  week  48.76  48.76  48.52  48.52      49.00      0.38      0.38     0.38       0.38     48.76     48.76    48.52      48.52        5.00       25.00   -0.48    -0.01

```

### reference/接口文档/周_月线行情(每日更新).md

# 周/月线行情(每日更新)

**文档ID**: 336
**原始链接**: https://tushare.pro/document/2?doc_id=336

---

## 股票周/月线行情(每日更新)

接口：stk_weekly_monthly描述：股票周/月线行情(每日更新)限量：单次最大6000,可使用交易日期循环提取，总量不限制积分：用户需要至少2000积分才可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期(格式：YYYYMMDD，每周或每月最后一天的日期）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始交易日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束交易日期</td>
</tr>
<tr>
<td>freq</td>
<td>str</td>
<td>Y</td>
<td>频率week周，month月</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>Y</td>
<td>计算截至日期</td>
</tr>
<tr>
<td>freq</td>
<td>str</td>
<td>Y</td>
<td>频率(周week,月month)</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>(周/月)开盘价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>(周/月)最高价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>(周/月)最低价</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>(周/月)收盘价</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>上一(周/月)收盘价</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>(周/月)成交量</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>(周/月)成交额</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>Y</td>
<td>(周/月)涨跌额</td>
</tr>
<tr>
<td>pct_chg</td>
<td>float</td>
<td>Y</td>
<td>(周/月)涨跌幅(未复权,如果是复权请用 通用行情接口)</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

#获取20251024这周周线数据
df=pro.stk_weekly_monthly(trade_date='20251024',freq='week')

#获取202510月月线数据
df=pro.stk_weekly_monthly(trade_date='20251031',freq='month')


```

数据样例

```
            ts_code trade_date  end_date  ...      amount  change  pct_chg
    0     600137.SH   20251024  20251023  ...   429206.49    2.18    11.93
    1     600236.SH   20251024  20251023  ...   510772.77    0.25     3.49
    2     301262.SZ   20251024  20251023  ...  1140060.52    5.69    24.69
    3     600114.SH   20251024  20251023  ...  1786514.91   -0.41    -1.39
    4     301509.SZ   20251024  20251023  ...   225023.73    0.47     1.34
    ...         ...        ...       ...  ...         ...     ...      ...
    5428  920061.BJ   20251024  20251023  ...   153251.70   -0.51    -1.47
    5429  920100.BJ   20251024  20251023  ...   674924.90    5.01     7.45
    5430  603196.SH   20251024  20251023  ...   316237.47    0.85     3.69
    5431  603599.SH   20251024  20251023  ...   370038.63   -0.13    -1.10
    5432  301195.SZ   20251024  20251023  ...   186490.18    1.86     5.66

```

### reference/接口文档/周线行情.md

# 周线行情

**文档ID**: 144
**原始链接**: https://tushare.pro/document/2?doc_id=144

---

## 周线行情

接口：weekly描述：获取A股周线行情，本接口每周最后一个交易日更新，如需要使用每天更新的周线数据，请使用日度更新的周线行情接口。限量：单次最大6000行，可使用交易日期循环提取，总量不限制积分：用户需要至少2000积分才可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS代码 （ts_code,trade_date两个参数任选一）</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期 （每周最后一个交易日期，YYYYMMDD格式）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>周收盘价</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>周开盘价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>周最高价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>周最低价</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>上一周收盘价</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>Y</td>
<td>周涨跌额</td>
</tr>
<tr>
<td>pct_chg</td>
<td>float</td>
<td>Y</td>
<td>周涨跌 （未复权，未<em>100，如果是复权请用 <a href="https://tushare.pro/document/2?doc_id=109">通用行情接口</a>，如需%单位请</em>100 ）</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>周成交量</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>周成交额</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

df = pro.weekly(ts_code='000001.SZ', start_date='20180101', end_date='20181101', fields='ts_code,trade_date,open,high,low,close,vol,amount')

```

或者

```

df = pro.weekly(trade_date='20181123', fields='ts_code,trade_date,open,high,low,close,vol,amount')

```

数据样例

```
    ts_code   trade_date  close   open   high    low          vol  \
0   000001.SZ   20181026  11.18  10.81  11.46  10.71   9062500.14   
1   000001.SZ   20181019  10.76  10.39  10.78   9.92   7235319.55   
2   000001.SZ   20181012  10.30  10.70  10.79   9.70   7257596.97   
3   000001.SZ   20180928  11.05  10.52  11.27  10.48   5458134.13   
4   000001.SZ   20180921  10.67   9.80  10.70   9.68   5120305.29   
5   000001.SZ   20180914   9.84  10.01  10.10   9.81   3534261.76   
6   000001.SZ   20180907  10.01  10.09  10.55   9.93   4708303.81   
7   000001.SZ   20180831  10.13  10.02  10.43   9.97   6715867.92   
8   000001.SZ   20180824  10.03   8.90  10.28   8.87   6697713.52   
9   000001.SZ   20180817   8.81   9.12   9.16   8.64   3206923.44   
10  000001.SZ   20180810   9.23   8.94   9.35   8.88   3054338.56   
11  000001.SZ   20180803   8.91   9.32   9.50   8.88   3648566.35   
12  000001.SZ   20180727   9.25   9.04   9.59   9.00   5170189.41   
13  000001.SZ   20180720   9.11   8.85   9.20   8.61   3806004.47   
14  000001.SZ   20180713   8.88   8.69   9.03   8.58   4901983.84   
15  000001.SZ   20180706   8.66   9.05   9.05   8.45   5125563.53   
16  000001.SZ   20180629   9.09   9.91   9.92   8.87   5150575.93 

          amount  
0   1.002282e+07  
1   7.482596e+06  
2   7.483906e+06  
3   5.904901e+06  
4   5.225262e+06  
5   3.501724e+06  
6   4.796533e+06  
7   6.858804e+06  
8   6.358840e+06  
9   2.854248e+06  
10  2.787629e+06  
11  3.363448e+06  
12  4.826484e+06  
13  3.371040e+06  
14  4.346872e+06  
15  4.446723e+06  
16  4.764107e+06 

```

### reference/接口文档/国债实际收益率曲线利率.md

# 国债实际收益率曲线利率

**文档ID**: 220
**原始链接**: https://tushare.pro/document/2?doc_id=220

---

## 国债实际收益率曲线利率

接口：us_trycr描述：国债实际收益率曲线利率限量：单次最大可获取2000行数据，可循环获取权限：用户积累120积分可以使用，积分越高频次越高。具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>N</td>
<td>日期 （YYYYMMDD格式，下同）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>fields</td>
<td>str</td>
<td>N</td>
<td>指定输出字段</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>Y</td>
<td>日期</td>
</tr>
<tr>
<td>y5</td>
<td>float</td>
<td>Y</td>
<td>5年期</td>
</tr>
<tr>
<td>y7</td>
<td>float</td>
<td>Y</td>
<td>7年期</td>
</tr>
<tr>
<td>y10</td>
<td>float</td>
<td>Y</td>
<td>10年期</td>
</tr>
<tr>
<td>y20</td>
<td>float</td>
<td>Y</td>
<td>20年期</td>
</tr>
<tr>
<td>y30</td>
<td>float</td>
<td>Y</td>
<td>30年期</td>
</tr>
</tbody></table>
接口调用

```

pro = ts.pro_api()

df = pro.us_trycr(start_date='20180101', end_date='20200327')


#获取5年期和20年期数据
df = pro.us_trycr(start_date='20180101', end_date='20200327', fields='y5,y20')

```

数据样例

```
          date     y5     y7    y10    y20    y30
0     20200327  -0.13  -0.20  -0.22  -0.12  -0.03
1     20200326  -0.21  -0.24  -0.24  -0.14  -0.05
2     20200325  -0.13  -0.18  -0.19  -0.09   0.00
3     20200324  -0.03  -0.11  -0.13  -0.09  -0.07
4     20200323   0.01  -0.03  -0.04  -0.02  -0.01
...        ...    ...    ...    ...    ...    ...
1995  20120404  -0.91  -0.46  -0.05   0.62   0.94
1996  20120403  -0.94  -0.48  -0.06   0.62   0.94
1997  20120402  -1.01  -0.55  -0.14   0.56   0.89
1998  20120330  -0.98  -0.53  -0.09   0.61   0.93
1999  20120329  -0.98  -0.53  -0.13   0.55   0.87
```

### reference/接口文档/国债收益率曲线.md

# 国债收益率曲线

**文档ID**: 201
**原始链接**: https://tushare.pro/document/2?doc_id=201

---

## 国债收益率曲线

接口：yc_cb描述：获取中债收益率曲线，目前可获取中债国债收益率曲线即期和到期收益率曲线数据限量：单次最大2000，总量不限制，可循环提取权限：属于单独的权限接口，请在群里联系群主或管理员

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>收益率曲线编码：1001.CB-国债收益率曲线</td>
</tr>
<tr>
<td>curve_type</td>
<td>str</td>
<td>N</td>
<td>曲线类型：0-到期，1-即期</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>查询起始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>查询结束日期</td>
</tr>
<tr>
<td>curve_term</td>
<td>float</td>
<td>N</td>
<td>期限</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>曲线编码</td>
</tr>
<tr>
<td>curve_name</td>
<td>str</td>
<td>Y</td>
<td>曲线名称</td>
</tr>
<tr>
<td>curve_type</td>
<td>str</td>
<td>Y</td>
<td>曲线类型：0-到期，1-即期</td>
</tr>
<tr>
<td>curve_term</td>
<td>float</td>
<td>Y</td>
<td>期限(年)</td>
</tr>
<tr>
<td>yield</td>
<td>float</td>
<td>Y</td>
<td>收益率(%)</td>
</tr>
</tbody></table>
接口示例

```
pro = ts.pro_api(your token)
#获取中债收益率曲线
df = pro.yc_cb(ts_code='1001.CB',curve_type='0',trade_date='20200203')

```

数据示例

```
    trade_date ts_code curve_name curve_type curve_term     yield
0      20200203        101  中债国债收益率曲线          0     0.0000  1.697300
1      20200203        101  中债国债收益率曲线          0     0.0800  1.770000
2      20200203        101  中债国债收益率曲线          0     0.1000  1.770100
3      20200203        101  中债国债收益率曲线          0     0.1700  1.770300
4      20200203        101  中债国债收益率曲线          0     0.2000  1.772300
...         ...        ...        ...        ...        ...       ...
1001   20200203        101  中债国债收益率曲线          1    49.6000  3.774100
1002   20200203        101  中债国债收益率曲线          1    49.7000  3.774700
1003   20200203        101  中债国债收益率曲线          1    49.8000  3.775400
1004   20200203        101  中债国债收益率曲线          1    49.9000  3.776100
1005   20200203        101  中债国债收益率曲线          1    50.0000  3.776800

```

### reference/接口文档/国债收益率曲线利率.md

# 国债收益率曲线利率

**文档ID**: 219
**原始链接**: https://tushare.pro/document/2?doc_id=219

---

## 国债收益率曲线利率（日频）

接口：us_tycr描述：获取美国每日国债收益率曲线利率限量：单次最大可获取2000条数据权限：用户积累120积分可以使用，积分越高频次越高。具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>N</td>
<td>日期 （YYYYMMDD格式，下同）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>fields</td>
<td>str</td>
<td>N</td>
<td>指定输出字段（e.g. fields='m1,y1'）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>Y</td>
<td>日期</td>
</tr>
<tr>
<td>m1</td>
<td>float</td>
<td>Y</td>
<td>1月期</td>
</tr>
<tr>
<td>m2</td>
<td>float</td>
<td>Y</td>
<td>2月期</td>
</tr>
<tr>
<td>m3</td>
<td>float</td>
<td>Y</td>
<td>3月期</td>
</tr>
<tr>
<td>m4</td>
<td>float</td>
<td>Y</td>
<td>4月期（数据从20221019开始）</td>
</tr>
<tr>
<td>m6</td>
<td>float</td>
<td>Y</td>
<td>6月期</td>
</tr>
<tr>
<td>y1</td>
<td>float</td>
<td>Y</td>
<td>1年期</td>
</tr>
<tr>
<td>y2</td>
<td>float</td>
<td>Y</td>
<td>2年期</td>
</tr>
<tr>
<td>y3</td>
<td>float</td>
<td>Y</td>
<td>3年期</td>
</tr>
<tr>
<td>y5</td>
<td>float</td>
<td>Y</td>
<td>5年期</td>
</tr>
<tr>
<td>y7</td>
<td>float</td>
<td>Y</td>
<td>7年期</td>
</tr>
<tr>
<td>y10</td>
<td>float</td>
<td>Y</td>
<td>10年期</td>
</tr>
<tr>
<td>y20</td>
<td>float</td>
<td>Y</td>
<td>20年期</td>
</tr>
<tr>
<td>y30</td>
<td>float</td>
<td>Y</td>
<td>30年期</td>
</tr>
</tbody></table>
接口调用

```

pro = ts.pro_api()

df = pro.us_tycr(start_date='20180101', end_date='20200327')


#获取1月期和1年期数据
df = pro.us_tycr(start_date='20180101', end_date='20200327', fields='m1,y1')

```

数据样例

```
          date    m1    m2    m3    m6    y1    y2    y3    y5    y7   y10   y20   y30
0     20200327  0.01  0.03  0.03  0.02  0.11  0.25  0.30  0.41  0.60  0.72  1.09  1.29
1     20200326  0.01  0.01  0.00  0.04  0.13  0.30  0.36  0.51  0.72  0.83  1.20  1.42
2     20200325  0.00  0.00  0.00  0.07  0.19  0.34  0.41  0.56  0.77  0.88  1.23  1.45
3     20200324  0.01  0.01  0.01  0.09  0.25  0.38  0.44  0.52  0.75  0.84  1.19  1.39
4     20200323  0.01  0.04  0.02  0.08  0.17  0.28  0.31  0.38  0.63  0.76  1.12  1.33
...        ...   ...   ...   ...   ...   ...   ...   ...   ...   ...   ...   ...   ...
1995  20120405  0.07  None  0.08  0.14  0.19  0.35  0.50  1.01  1.56  2.19  2.97  3.32
1996  20120404  0.08  None  0.08  0.14  0.19  0.35  0.53  1.05  1.62  2.25  3.02  3.37
1997  20120403  0.07  None  0.08  0.15  0.20  0.36  0.56  1.10  1.68  2.30  3.07  3.41
1998  20120402  0.05  None  0.08  0.14  0.18  0.33  0.50  1.03  1.60  2.22  3.00  3.35
1999  20120330  0.05  None  0.07  0.15  0.19  0.33  0.51  1.04  1.61  2.23  3.00  3.35

```

### reference/接口文档/国债长期利率.md

# 国债长期利率

**文档ID**: 222
**原始链接**: https://tushare.pro/document/2?doc_id=222

---

## 国债长期利率

接口：us_tltr描述：国债长期利率限量：单次最大可获取2000行数据，可循环获取权限：用户积累120积分可以使用，积分越高频次越高。具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>N</td>
<td>日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>fields</td>
<td>str</td>
<td>N</td>
<td>指定字段</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>Y</td>
<td>日期</td>
</tr>
<tr>
<td>ltc</td>
<td>float</td>
<td>Y</td>
<td>收益率 LT COMPOSITE (&gt;10 Yrs)</td>
</tr>
<tr>
<td>cmt</td>
<td>float</td>
<td>Y</td>
<td>20年期CMT利率(TREASURY 20-Yr CMT)</td>
</tr>
<tr>
<td>e_factor</td>
<td>float</td>
<td>Y</td>
<td>外推因子EXTRAPOLATION FACTOR</td>
</tr>
</tbody></table>
接口调用

```

pro = ts.pro_api()

df = pro.us_tltr(start_date='20180101', end_date='20200327')


#获取5年期和20年期数据
df = pro.us_tltr(start_date='20180101', end_date='20200327', fields='ltc,cmt')

```

数据样例

```
          date   ltc   cmt e_factor
0     20200327  1.19  1.09     None
1     20200326  1.32  1.20     None
2     20200325  1.35  1.23     None
3     20200324  1.30  1.19     None
4     20200323  1.25  1.12     None
...        ...   ...   ...      ...
1995  20120404  2.98  3.02     None
1996  20120403  3.02  3.07     None
1997  20120402  2.96  3.00     None
1998  20120330  2.96  3.00     None
1999  20120329  2.89  2.93     None
```

### reference/接口文档/国债长期利率平均值.md

# 国债长期利率平均值

**文档ID**: 223
**原始链接**: https://tushare.pro/document/2?doc_id=223

---

## 国债实际长期利率平均值

接口：us_trltr描述：国债实际长期利率平均值限量：单次最大可获取2000行数据，可循环获取权限：用户积累120积分可以使用，积分越高频次越高。具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>N</td>
<td>日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>fields</td>
<td>str</td>
<td>N</td>
<td>指定字段</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>Y</td>
<td>日期</td>
</tr>
<tr>
<td>ltr_avg</td>
<td>float</td>
<td>Y</td>
<td>实际平均利率LT Real Average (10&gt; Yrs)</td>
</tr>
</tbody></table>
接口调用

```

pro = ts.pro_api()

df = pro.us_trltr(start_date='20180101', end_date='20200327')


#获取指定字段
df = pro.us_trltr(start_date='20180101', end_date='20200327', fields='ltr_avg')

```

数据样例

```
      date ltr_avg
0     20200327   -0.02
1     20200326   -0.05
2     20200325    0.01
3     20200324   -0.04
4     20200323    0.04
...        ...     ...
1995  20120404    0.57
1996  20120403    0.58
1997  20120402    0.53
1998  20120330    0.57
1999  20120329    0.51
```

### reference/接口文档/国内生产总值(GDP).md

# 国内生产总值（GDP）

**文档ID**: 227
**原始链接**: https://tushare.pro/document/2?doc_id=227

---

## GDP数据

接口：cn_gdp描述：获取国民经济之GDP数据限量：单次最大10000，一次可以提取全部数据权限：用户积累600积分可以使用，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>q</td>
<td>str</td>
<td>N</td>
<td>季度（2019Q1表示，2019年第一季度）</td>
</tr>
<tr>
<td>start_q</td>
<td>str</td>
<td>N</td>
<td>开始季度</td>
</tr>
<tr>
<td>end_q</td>
<td>str</td>
<td>N</td>
<td>结束季度</td>
</tr>
<tr>
<td>fields</td>
<td>str</td>
<td>N</td>
<td>指定输出字段（e.g. fields='quarter,gdp,gdp_yoy'）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>quarter</td>
<td>str</td>
<td>Y</td>
<td>季度</td>
</tr>
<tr>
<td>gdp</td>
<td>float</td>
<td>Y</td>
<td>GDP累计值（亿元）</td>
</tr>
<tr>
<td>gdp_yoy</td>
<td>float</td>
<td>Y</td>
<td>当季同比增速（%）</td>
</tr>
<tr>
<td>pi</td>
<td>float</td>
<td>Y</td>
<td>第一产业累计值（亿元）</td>
</tr>
<tr>
<td>pi_yoy</td>
<td>float</td>
<td>Y</td>
<td>第一产业同比增速（%）</td>
</tr>
<tr>
<td>si</td>
<td>float</td>
<td>Y</td>
<td>第二产业累计值（亿元）</td>
</tr>
<tr>
<td>si_yoy</td>
<td>float</td>
<td>Y</td>
<td>第二产业同比增速（%）</td>
</tr>
<tr>
<td>ti</td>
<td>float</td>
<td>Y</td>
<td>第三产业累计值（亿元）</td>
</tr>
<tr>
<td>ti_yoy</td>
<td>float</td>
<td>Y</td>
<td>第三产业同比增速（%）</td>
</tr>
</tbody></table>
接口调用

```

pro = ts.pro_api()

df = pro.cn_gdp(start_q='2018Q1', end_q='2019Q3')


#获取指定字段
df = pro.cn_gdp(start_q='2018Q1', end_q='2019Q3', fields='quarter,gdp,gdp_yoy')

```

数据样例

```
    quarter          gdp gdp_yoy          pi pi_yoy           si si_yoy           ti ti_yoy
0    2019Q4  990865.1000    6.10  70466.7000   3.10  386165.3000   5.70  534233.1000   6.90
1    2019Q3  712845.4000    6.20  43005.0000   2.90  276912.5000   5.60  392927.9000   7.00
2    2019Q2  460636.7000    6.30  23207.0000   3.00  179122.1000   5.80  258307.5000   7.00
3    2019Q1  218062.8000    6.40   8769.4000   2.70   81806.5000   6.10  127486.9000   7.00
4    2018Q4  900309.5000    6.60  64734.0000   3.50  366000.9000   5.80  469574.6000   7.60
..      ...          ...     ...         ...    ...          ...    ...          ...    ...
147  1956Q4    1028.0000   15.00    443.9000   4.70     280.7000  34.50     303.4000  14.10
148  1955Q4     910.0000    6.80    421.0000   7.90     222.2000   7.60     266.8000   4.60
149  1954Q4     859.0000    4.20    392.0000   1.70     211.7000  15.70     255.3000  -0.60
150  1953Q4     824.0000   15.60    378.0000   1.90     192.5000  35.80     253.5000  27.30
151  1952Q4     679.0000    None    342.9000   None     141.8000   None     194.3000   None

```

### reference/接口文档/国家政策库.md

# 国家政策库

**文档ID**: 406
**原始链接**: https://tushare.pro/document/2?doc_id=406

---

### 接口介绍

为更好地学习和熟悉国家有关部门发布的政策法规和各类批复意见，同时为大语言模型提供更精准的语料和专业知识库，我们搜集整理了由国家有关部门公开披露的政策法规文件，所有文字均为原始输出，未作任何二次加工处理，同时提供原始出处。

接口：npr，（National Policy Repository）描述：获取国家行政机关公开披露的各类法规、条例政策、批复、通知等文本数据。限量：单次最大500条，可根据参数循环提取积分：本接口需单独开权限（跟积分没关系），具体请参阅权限说明

### 输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
<th>可选内容</th>
</tr>
</thead>
<tbody>
<tr>
<td>org</td>
<td>str</td>
<td>N</td>
<td>发布机构</td>
<td>国务院办公厅/国务院办公厅/国务院、中央军委/国务院应急管理办公室</td>
</tr>
<tr>
<td>start_date</td>
<td>datetime</td>
<td>N</td>
<td>发布开始时间</td>
<td>格式样例：2024-11-21 00:00:00</td>
</tr>
<tr>
<td>end_date</td>
<td>datetime</td>
<td>N</td>
<td>发布结束时间</td>
<td>格式样例：2024-11-28 00:00:00</td>
</tr>
<tr>
<td>ptype</td>
<td>str</td>
<td>N</td>
<td>类型</td>
<td>对外经贸合作/农业、畜牧业、渔业/海关/城市规划/土地/科技/教育/卫生/民航 等110类</td>
</tr>
</tbody>
</table>
### 输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>pubtime</td>
<td>datetime</td>
<td>Y</td>
<td>发布时间</td>
</tr>
<tr>
<td>title</td>
<td>str</td>
<td>Y</td>
<td>标题</td>
</tr>
<tr>
<td>url</td>
<td>str</td>
<td>N</td>
<td>政策文件url</td>
</tr>
<tr>
<td>content_html</td>
<td>str</td>
<td>N</td>
<td>正文内容</td>
</tr>
<tr>
<td>pcode</td>
<td>str</td>
<td>Y</td>
<td>发文字号</td>
</tr>
<tr>
<td>puborg</td>
<td>str</td>
<td>Y</td>
<td>发文机关</td>
</tr>
<tr>
<td>ptype</td>
<td>str</td>
<td>Y</td>
<td>主题分类</td>
</tr>
</tbody>
</table>
### 代码示例

```
pro = ts.pro_api()

#获取由国务院发布的相关政策文件
df = pro.npr(org='国务院')

#获取由“国务院”发布的“科技”相关政策和批复文件
df = pro.npr(org='国务院', 
            ptype='科技', 
            end_date='2025-08-26 17:00:00', 
            fields='pubtime,title,pcode')

```

### 数据结果

```
            pubtime                                    title        pcode
0    2025-08-26 17:00:00            国务院关于深入实施“人工智能+”行动的意见  国发〔2025〕11号
1    2024-11-14 19:00:00                     国家自然科学基金条例      国令第796号
2    2024-05-30 18:57:00           国务院关于修改《国家科学技术奖励条例》的决定      国令第782号
3    2023-08-29 16:55:00  国务院关于印发《河套深港科技创新合作区深圳园区发展规划》的通知  国发〔2023〕12号
4    2023-06-16 16:57:00  国务院关于同意阿克苏阿拉尔高新技术产业开发区升级为国家高新技术产业开发区的批复  国函〔2023〕48号
..                   ...                                      ...          ...
111  2008-03-28 08:00:00    国务院关于同意上海高新技术产业开发区更名为上海张江高新技术产业开发区的批复  国函〔2006〕14号
112  2008-03-28 08:00:00                               国家自然科学基金条例      国令第487号
113  2008-03-28 08:00:00                   国务院关于2002年度国家科学技术奖励的决定   国发〔2003〕4号
114  2008-03-28 08:00:00  国务院关于印发全民科学素质行动计划纲要(2006—2010—2020年)的通知   国发〔2006〕7号
115  2008-03-28 08:00:00                   国务院关于2005年度国家科学技术奖励的决定   国发〔2006〕2号

```

### reference/接口文档/国际主要指数.md

# 国际主要指数

**文档ID**: 211
**原始链接**: https://tushare.pro/document/2?doc_id=211

---

## 国际指数

接口：index_global，可以通过数据工具调试和查看数据。描述：获取国际主要指数日线行情限量：单次最大提取4000行情数据，可循环获取，总量不限制积分：用户积6000积分可调取，积分越高频次越高，请自行提高积分，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS指数代码，见下表</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期，YYYYMMDD格式，下同</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
<table>
<thead>
<tr>
<th>TS指数代码</th>
<th>指数名称</th>
</tr>
</thead>
<tbody><tr>
<td>XIN9</td>
<td>富时中国A50指数  (富时A50)</td>
</tr>
<tr>
<td>HSI</td>
<td>恒生指数</td>
</tr>
<tr>
<td>HKTECH</td>
<td>恒生科技指数</td>
</tr>
<tr>
<td>HKAH</td>
<td>恒生AH股H指数</td>
</tr>
<tr>
<td>DJI</td>
<td>道琼斯工业指数</td>
</tr>
<tr>
<td>SPX</td>
<td>标普500指数</td>
</tr>
<tr>
<td>IXIC</td>
<td>纳斯达克指数</td>
</tr>
<tr>
<td>FTSE</td>
<td>富时100指数</td>
</tr>
<tr>
<td>FCHI</td>
<td>法国CAC40指数</td>
</tr>
<tr>
<td>GDAXI</td>
<td>德国DAX指数</td>
</tr>
<tr>
<td>N225</td>
<td>日经225指数</td>
</tr>
<tr>
<td>KS11</td>
<td>韩国综合指数</td>
</tr>
<tr>
<td>AS51</td>
<td>澳大利亚标普200指数</td>
</tr>
<tr>
<td>SENSEX</td>
<td>印度孟买SENSEX指数</td>
</tr>
<tr>
<td>IBOVESPA</td>
<td>巴西IBOVESPA指数</td>
</tr>
<tr>
<td>RTS</td>
<td>俄罗斯RTS指数</td>
</tr>
<tr>
<td>TWII</td>
<td>台湾加权指数</td>
</tr>
<tr>
<td>CKLSE</td>
<td>马来西亚指数</td>
</tr>
<tr>
<td>SPTSX</td>
<td>加拿大S&amp;P/TSX指数</td>
</tr>
<tr>
<td>CSX5P</td>
<td>STOXX欧洲50指数</td>
</tr>
<tr>
<td>RUT</td>
<td>罗素2000指数</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS指数代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘点位</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘点位</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高点位</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低点位</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>昨日收盘点</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>Y</td>
<td>涨跌点位</td>
</tr>
<tr>
<td>pct_chg</td>
<td>float</td>
<td>Y</td>
<td>涨跌幅</td>
</tr>
<tr>
<td>swing</td>
<td>float</td>
<td>Y</td>
<td>振幅</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>成交量 （大部分无此项数据）</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>N</td>
<td>成交额 （大部分无此项数据）</td>
</tr>
</tbody></table>
接口使用

```

pro = ts.pro_api()

#获取富时中国50指数
df = pro.index_global(ts_code='XIN9', start_date='20200201', end_date='20200220')

```

数据示例

```
     trade_date    open     close    high    low       pre_close  change  \
0    20200220  13750.45  14009.40  14023.88  13750.45   13750.45  258.95   
1    20200219  13712.13  13750.45  13815.63  13674.43   13712.13   38.32   
2    20200218  13859.23  13712.13  13859.32  13671.89   13859.23 -147.10   
3    20200217  13646.93  13859.23  13859.23  13632.23   13646.93  212.30   
4    20200214  13547.16  13646.93  13660.84  13518.83   13547.16   99.77   
5    20200213  13638.49  13547.16  13696.95  13535.21   13638.49  -91.33   
6    20200212  13603.43  13638.49  13639.14  13529.55   13603.43   35.06   
7    20200211  13420.83  13603.43  13661.80  13420.70   13420.83  182.60   
8    20200210  13426.71  13420.83  13455.79  13260.81   13426.71   -5.88   
9    20200207  13481.92  13426.71  13481.92  13286.61   13481.92  -55.21   
10   20200206  13301.97  13481.92  13532.73  13273.11   13301.97  179.95   
11   20200205  13187.05  13301.97  13389.27  13145.93   13187.05  114.92   
12   20200204  12815.75  13187.05  13195.82  12815.01   12815.75  371.30   
13   20200203  13791.36  12815.75  13791.36  12622.61   13791.36 -975.61   

    pct_chg ts_code  
0    1.8832    XIN9  
1    0.2795    XIN9  
2   -1.0614    XIN9  
3    1.5557    XIN9  
4    0.7365    XIN9  
5   -0.6696    XIN9  
6    0.2577    XIN9  
7    1.3606    XIN9  
8   -0.0438    XIN9  
9   -0.4095    XIN9  
10   1.3528    XIN9  
11   0.8715    XIN9  
12   2.8972    XIN9  
13  -7.0741    XIN9  

```

### reference/接口文档/基金净值.md

# 基金净值

**文档ID**: 119
**原始链接**: https://tushare.pro/document/2?doc_id=119

---

## 公募基金净值

接口：fund_nav，可以通过数据工具调试和查看数据。描述：获取公募基金净值数据积分：用户需要至少2000积分才可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS基金代码 （二选一）</td>
</tr>
<tr>
<td>nav_date</td>
<td>str</td>
<td>N</td>
<td>净值日期 （二选一）</td>
</tr>
<tr>
<td>market</td>
<td>str</td>
<td>N</td>
<td>E场内 O场外</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>净值开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>净值结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>Y</td>
<td>公告日期</td>
</tr>
<tr>
<td>nav_date</td>
<td>str</td>
<td>Y</td>
<td>净值日期</td>
</tr>
<tr>
<td>unit_nav</td>
<td>float</td>
<td>Y</td>
<td>单位净值</td>
</tr>
<tr>
<td>accum_nav</td>
<td>float</td>
<td>Y</td>
<td>累计净值</td>
</tr>
<tr>
<td>accum_div</td>
<td>float</td>
<td>Y</td>
<td>累计分红</td>
</tr>
<tr>
<td>net_asset</td>
<td>float</td>
<td>Y</td>
<td>资产净值</td>
</tr>
<tr>
<td>total_netasset</td>
<td>float</td>
<td>Y</td>
<td>合计资产净值</td>
</tr>
<tr>
<td>adj_nav</td>
<td>float</td>
<td>Y</td>
<td>复权单位净值</td>
</tr>
</tbody></table>
代码示例

```

pro = ts.pro_api()

df = pro.fund_nav(ts_code='165509.SZ')

```

数据示例

```
        ts_code  ann_date  nav_date  unit_nav  accum_nav accum_div  \
0     165509.SZ  20181019  20181018     1.104      1.587      None   
1     165509.SZ  20181018  20181017     1.110      1.587      None   
2     165509.SZ  20181017  20181016     1.110      1.587      None   
3     165509.SZ  20181016  20181015     1.110      1.587      None   
4     165509.SZ  20181013  20181012     1.110      1.587      None   
5     165509.SZ  20181012  20181011     1.110      1.587      None   
6     165509.SZ  20181011  20181010     1.110      1.587      None   
7     165509.SZ  20181010  20181009     1.110      1.587      None   
8     165509.SZ  20181009  20181008     1.109      1.586      None   
9     165509.SZ  20180929  20180928     1.109      1.586      None   
10    165509.SZ  20180928  20180927     1.109      1.586      None  
```

### reference/接口文档/基金分红.md

# 基金分红

**文档ID**: 120
**原始链接**: https://tushare.pro/document/2?doc_id=120

---

## 公募基金分红

接口：fund_div描述：获取公募基金分红数据积分：用户需要至少400积分才可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ann_date</td>
<td>str</td>
<td>N</td>
<td>公告日（以下参数四选一）</td>
</tr>
<tr>
<td>ex_date</td>
<td>str</td>
<td>N</td>
<td>除息日</td>
</tr>
<tr>
<td>pay_date</td>
<td>str</td>
<td>N</td>
<td>派息日</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>基金代码</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>Y</td>
<td>公告日期</td>
</tr>
<tr>
<td>imp_anndate</td>
<td>str</td>
<td>Y</td>
<td>分红实施公告日</td>
</tr>
<tr>
<td>base_date</td>
<td>str</td>
<td>Y</td>
<td>分配收益基准日</td>
</tr>
<tr>
<td>div_proc</td>
<td>str</td>
<td>Y</td>
<td>方案进度</td>
</tr>
<tr>
<td>record_date</td>
<td>str</td>
<td>Y</td>
<td>权益登记日</td>
</tr>
<tr>
<td>ex_date</td>
<td>str</td>
<td>Y</td>
<td>除息日</td>
</tr>
<tr>
<td>pay_date</td>
<td>str</td>
<td>Y</td>
<td>派息日</td>
</tr>
<tr>
<td>earpay_date</td>
<td>str</td>
<td>Y</td>
<td>收益支付日</td>
</tr>
<tr>
<td>net_ex_date</td>
<td>str</td>
<td>Y</td>
<td>净值除权日</td>
</tr>
<tr>
<td>div_cash</td>
<td>float</td>
<td>Y</td>
<td>每股派息(元)</td>
</tr>
<tr>
<td>base_unit</td>
<td>float</td>
<td>Y</td>
<td>基准基金份额(万份)</td>
</tr>
<tr>
<td>ear_distr</td>
<td>float</td>
<td>Y</td>
<td>可分配收益(元)</td>
</tr>
<tr>
<td>ear_amount</td>
<td>float</td>
<td>Y</td>
<td>收益分配金额(元)</td>
</tr>
<tr>
<td>account_date</td>
<td>str</td>
<td>Y</td>
<td>红利再投资到账日</td>
</tr>
<tr>
<td>base_year</td>
<td>str</td>
<td>Y</td>
<td>份额基准年度</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

df = pro.fund_div(ann_date='20181018')

```

数据示例

```
    ts_code  ann_date imp_anndate base_date div_proc record_date   ex_date  \
0  161618.OF  20181018    20181018  20180928       实施    20181022  20181022   
1  161619.OF  20181018    20181018  20180928       实施    20181022  20181022   
2  005485.OF  20181018    20181018  20181015       实施    20181022  20181022   
3  519330.OF  20181018    20181018  20181012       实施    20181022  20181022   
4  519331.OF  20181018    20181018  20181012       实施    20181022  20181022   
5  164702.SZ  20181018    20181018  20180930       实施    20181022  20181023   
6  005068.OF  20181018    20181018  20181016       实施    20181022  20181022   
7  519953.OF  20181018    20181018  20181016       实施    20181022  20181022   

   pay_date earpay_date net_ex_date  div_cash    base_unit    ear_distr  \
0  20181024        None        None    0.0170   14982.2740   5018943.83   
1  20181024        None        None    0.0150    2894.7015    823800.02   
2  20181024        None        None    0.0180  101004.4450  18689411.19   
3  20181024        None        None    0.0060  219742.3332  65922699.95   
4  20181024        None        None    0.0050       4.8656      1216.42   
5  20181024        None        None    0.0150   41287.3653   8058271.35   
6  20181024        None        None    0.0237    4953.9392   1174773.90   
7  20181024        None        None    0.0191   23038.2415   4408682.75
```

### reference/接口文档/基金列表.md

# 基金列表

**文档ID**: 19
**原始链接**: https://tushare.pro/document/2?doc_id=19

---

## 公募基金列表

接口：fund_basic，可以通过数据工具调试和查看数据。描述：获取公募基金数据列表，包括场内和场外基金积分：用户需要2000积分才可以调取，单次最大可以提取15000条数据，5000积分以上权限更高，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>基金代码</td>
</tr>
<tr>
<td>market</td>
<td>str</td>
<td>N</td>
<td>交易市场: E场内 O场外（默认E）</td>
</tr>
<tr>
<td>status</td>
<td>str</td>
<td>N</td>
<td>存续状态 D摘牌 I发行 L上市中</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>基金代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>简称</td>
</tr>
<tr>
<td>management</td>
<td>str</td>
<td>Y</td>
<td>管理人</td>
</tr>
<tr>
<td>custodian</td>
<td>str</td>
<td>Y</td>
<td>托管人</td>
</tr>
<tr>
<td>fund_type</td>
<td>str</td>
<td>Y</td>
<td>投资类型</td>
</tr>
<tr>
<td>found_date</td>
<td>str</td>
<td>Y</td>
<td>成立日期</td>
</tr>
<tr>
<td>due_date</td>
<td>str</td>
<td>Y</td>
<td>到期日期</td>
</tr>
<tr>
<td>list_date</td>
<td>str</td>
<td>Y</td>
<td>上市时间</td>
</tr>
<tr>
<td>issue_date</td>
<td>str</td>
<td>Y</td>
<td>发行日期</td>
</tr>
<tr>
<td>delist_date</td>
<td>str</td>
<td>Y</td>
<td>退市日期</td>
</tr>
<tr>
<td>issue_amount</td>
<td>float</td>
<td>Y</td>
<td>发行份额(亿)</td>
</tr>
<tr>
<td>m_fee</td>
<td>float</td>
<td>Y</td>
<td>管理费</td>
</tr>
<tr>
<td>c_fee</td>
<td>float</td>
<td>Y</td>
<td>托管费</td>
</tr>
<tr>
<td>duration_year</td>
<td>float</td>
<td>Y</td>
<td>存续期</td>
</tr>
<tr>
<td>p_value</td>
<td>float</td>
<td>Y</td>
<td>面值</td>
</tr>
<tr>
<td>min_amount</td>
<td>float</td>
<td>Y</td>
<td>起点金额(万元)</td>
</tr>
<tr>
<td>exp_return</td>
<td>float</td>
<td>Y</td>
<td>预期收益率</td>
</tr>
<tr>
<td>benchmark</td>
<td>str</td>
<td>Y</td>
<td>业绩比较基准</td>
</tr>
<tr>
<td>status</td>
<td>str</td>
<td>Y</td>
<td>存续状态D摘牌 I发行 L已上市</td>
</tr>
<tr>
<td>invest_type</td>
<td>str</td>
<td>Y</td>
<td>投资风格</td>
</tr>
<tr>
<td>type</td>
<td>str</td>
<td>Y</td>
<td>基金类型</td>
</tr>
<tr>
<td>trustee</td>
<td>str</td>
<td>Y</td>
<td>受托人</td>
</tr>
<tr>
<td>purc_startdate</td>
<td>str</td>
<td>Y</td>
<td>日常申购起始日</td>
</tr>
<tr>
<td>redm_startdate</td>
<td>str</td>
<td>Y</td>
<td>日常赎回起始日</td>
</tr>
<tr>
<td>market</td>
<td>str</td>
<td>Y</td>
<td>E场内O场外</td>
</tr>
</tbody></table>
接口用例

```

pro = ts.pro_api()

df = pro.fund_basic(market='E')

```

数据样例

```
    ts_code             name         management  custodian      fund_type found_date  \
1     512850.SH    中信建投北京50ETF     中信建投基金      招商银行       股票型   20180927   
2     168601.SZ    汇安裕阳三年定期开放       汇安基金    中国光大银行       混合型   20180927 
3     512860.SH    华安中国A股ETF       华安基金    中国农业银行       股票型   20180927   
4     159960.SZ    恒生国企     平安大华基金      中国银行       股票型   20180921   
5     501062.SH    南方瑞合三年       南方基金    中国建设银行       混合型   20180906   
6     510600.SH    沪50ETF     申万菱信基金    中国工商银行       股票型   20180903   
7     501061.SH    金选300C       中金基金    中国建设银行       股票型   20180830   
8     501060.SH    金选300A       中金基金    中国建设银行       股票型   20180830   
9     166802.SZ     浙商300       浙商基金      华夏银行       股票型   20180820 

```

### reference/接口文档/基金技术面因子(专业版).md

# 基金技术面因子(专业版)

**文档ID**: 359
**原始链接**: https://tushare.pro/document/2?doc_id=359

---

## 场内基金技术因子(专业版)

接口：fund_factor_pro描述：获取场内基金每日技术面因子数据，用于跟踪场内基金当前走势情况，数据由Tushare社区自产，覆盖全历史；输出参数_bfq表示不复权，描述中说明了因子的默认传参，如需要特殊参数或者更多因子可以联系管理员评估限量：单次最大8000积分：5000积分每分钟可以请求30次，8000积分以上每分钟500次

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>基金代码</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>基金代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>trade_date_doris</td>
<td>None</td>
<td>Y</td>
<td>日期</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低价</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘价</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>昨收价</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>Y</td>
<td>涨跌额</td>
</tr>
<tr>
<td>pct_change</td>
<td>float</td>
<td>Y</td>
<td>涨跌幅 （未复权，如果是复权请用 通用行情接口 ）</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>成交量 （手）</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交额 （千元）</td>
</tr>
<tr>
<td>asi_bfq</td>
<td>float</td>
<td>Y</td>
<td>振动升降指标-OPEN, CLOSE, HIGH, LOW, M1=26, M2=10</td>
</tr>
<tr>
<td>asit_bfq</td>
<td>float</td>
<td>Y</td>
<td>振动升降指标-OPEN, CLOSE, HIGH, LOW, M1=26, M2=10</td>
</tr>
<tr>
<td>atr_bfq</td>
<td>float</td>
<td>Y</td>
<td>真实波动N日平均值-CLOSE, HIGH, LOW, N=20</td>
</tr>
<tr>
<td>bbi_bfq</td>
<td>float</td>
<td>Y</td>
<td>BBI多空指标-CLOSE, M1=3, M2=6, M3=12, M4=20</td>
</tr>
<tr>
<td>bias1_bfq</td>
<td>float</td>
<td>Y</td>
<td>BIAS乖离率-CLOSE, L1=6, L2=12, L3=24</td>
</tr>
<tr>
<td>bias2_bfq</td>
<td>float</td>
<td>Y</td>
<td>BIAS乖离率-CLOSE, L1=6, L2=12, L3=24</td>
</tr>
<tr>
<td>bias3_bfq</td>
<td>float</td>
<td>Y</td>
<td>BIAS乖离率-CLOSE, L1=6, L2=12, L3=24</td>
</tr>
<tr>
<td>boll_lower_bfq</td>
<td>float</td>
<td>Y</td>
<td>BOLL指标，布林带-CLOSE, N=20, P=2</td>
</tr>
<tr>
<td>boll_mid_bfq</td>
<td>float</td>
<td>Y</td>
<td>BOLL指标，布林带-CLOSE, N=20, P=2</td>
</tr>
<tr>
<td>boll_upper_bfq</td>
<td>float</td>
<td>Y</td>
<td>BOLL指标，布林带-CLOSE, N=20, P=2</td>
</tr>
<tr>
<td>brar_ar_bfq</td>
<td>float</td>
<td>Y</td>
<td>BRAR情绪指标-OPEN, CLOSE, HIGH, LOW, M1=26</td>
</tr>
<tr>
<td>brar_br_bfq</td>
<td>float</td>
<td>Y</td>
<td>BRAR情绪指标-OPEN, CLOSE, HIGH, LOW, M1=26</td>
</tr>
<tr>
<td>cci_bfq</td>
<td>float</td>
<td>Y</td>
<td>顺势指标又叫CCI指标-CLOSE, HIGH, LOW, N=14</td>
</tr>
<tr>
<td>cr_bfq</td>
<td>float</td>
<td>Y</td>
<td>CR价格动量指标-CLOSE, HIGH, LOW, N=20</td>
</tr>
<tr>
<td>dfma_dif_bfq</td>
<td>float</td>
<td>Y</td>
<td>平行线差指标-CLOSE, N1=10, N2=50, M=10</td>
</tr>
<tr>
<td>dfma_difma_bfq</td>
<td>float</td>
<td>Y</td>
<td>平行线差指标-CLOSE, N1=10, N2=50, M=10</td>
</tr>
<tr>
<td>dmi_adx_bfq</td>
<td>float</td>
<td>Y</td>
<td>动向指标-CLOSE, HIGH, LOW, M1=14, M2=6</td>
</tr>
<tr>
<td>dmi_adxr_bfq</td>
<td>float</td>
<td>Y</td>
<td>动向指标-CLOSE, HIGH, LOW, M1=14, M2=6</td>
</tr>
<tr>
<td>dmi_mdi_bfq</td>
<td>float</td>
<td>Y</td>
<td>动向指标-CLOSE, HIGH, LOW, M1=14, M2=6</td>
</tr>
<tr>
<td>dmi_pdi_bfq</td>
<td>float</td>
<td>Y</td>
<td>动向指标-CLOSE, HIGH, LOW, M1=14, M2=6</td>
</tr>
<tr>
<td>downdays</td>
<td>float</td>
<td>Y</td>
<td>连跌天数</td>
</tr>
<tr>
<td>updays</td>
<td>float</td>
<td>Y</td>
<td>连涨天数</td>
</tr>
<tr>
<td>dpo_bfq</td>
<td>float</td>
<td>Y</td>
<td>区间震荡线-CLOSE, M1=20, M2=10, M3=6</td>
</tr>
<tr>
<td>madpo_bfq</td>
<td>float</td>
<td>Y</td>
<td>区间震荡线-CLOSE, M1=20, M2=10, M3=6</td>
</tr>
<tr>
<td>ema_bfq_10</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=10</td>
</tr>
<tr>
<td>ema_bfq_20</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=20</td>
</tr>
<tr>
<td>ema_bfq_250</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=250</td>
</tr>
<tr>
<td>ema_bfq_30</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=30</td>
</tr>
<tr>
<td>ema_bfq_5</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=5</td>
</tr>
<tr>
<td>ema_bfq_60</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=60</td>
</tr>
<tr>
<td>ema_bfq_90</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=90</td>
</tr>
<tr>
<td>emv_bfq</td>
<td>float</td>
<td>Y</td>
<td>简易波动指标-HIGH, LOW, VOL, N=14, M=9</td>
</tr>
<tr>
<td>maemv_bfq</td>
<td>float</td>
<td>Y</td>
<td>简易波动指标-HIGH, LOW, VOL, N=14, M=9</td>
</tr>
<tr>
<td>expma_12_bfq</td>
<td>float</td>
<td>Y</td>
<td>EMA指数平均数指标-CLOSE, N1=12, N2=50</td>
</tr>
<tr>
<td>expma_50_bfq</td>
<td>float</td>
<td>Y</td>
<td>EMA指数平均数指标-CLOSE, N1=12, N2=50</td>
</tr>
<tr>
<td>kdj_bfq</td>
<td>float</td>
<td>Y</td>
<td>KDJ指标-CLOSE, HIGH, LOW, N=9, M1=3, M2=3</td>
</tr>
<tr>
<td>kdj_d_bfq</td>
<td>float</td>
<td>Y</td>
<td>KDJ指标-CLOSE, HIGH, LOW, N=9, M1=3, M2=3</td>
</tr>
<tr>
<td>kdj_k_bfq</td>
<td>float</td>
<td>Y</td>
<td>KDJ指标-CLOSE, HIGH, LOW, N=9, M1=3, M2=3</td>
</tr>
<tr>
<td>ktn_down_bfq</td>
<td>float</td>
<td>Y</td>
<td>肯特纳交易通道, N选20日，ATR选10日-CLOSE, HIGH, LOW, N=20, M=10</td>
</tr>
<tr>
<td>ktn_mid_bfq</td>
<td>float</td>
<td>Y</td>
<td>肯特纳交易通道, N选20日，ATR选10日-CLOSE, HIGH, LOW, N=20, M=10</td>
</tr>
<tr>
<td>ktn_upper_bfq</td>
<td>float</td>
<td>Y</td>
<td>肯特纳交易通道, N选20日，ATR选10日-CLOSE, HIGH, LOW, N=20, M=10</td>
</tr>
<tr>
<td>lowdays</td>
<td>float</td>
<td>Y</td>
<td>LOWRANGE(LOW)表示当前最低价是近多少周期内最低价的最小值</td>
</tr>
<tr>
<td>topdays</td>
<td>float</td>
<td>Y</td>
<td>TOPRANGE(HIGH)表示当前最高价是近多少周期内最高价的最大值</td>
</tr>
<tr>
<td>ma_bfq_10</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=10</td>
</tr>
<tr>
<td>ma_bfq_20</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=20</td>
</tr>
<tr>
<td>ma_bfq_250</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=250</td>
</tr>
<tr>
<td>ma_bfq_30</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=30</td>
</tr>
<tr>
<td>ma_bfq_5</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=5</td>
</tr>
<tr>
<td>ma_bfq_60</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=60</td>
</tr>
<tr>
<td>ma_bfq_90</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=90</td>
</tr>
<tr>
<td>macd_bfq</td>
<td>float</td>
<td>Y</td>
<td>MACD指标-CLOSE, SHORT=12, LONG=26, M=9</td>
</tr>
<tr>
<td>macd_dea_bfq</td>
<td>float</td>
<td>Y</td>
<td>MACD指标-CLOSE, SHORT=12, LONG=26, M=9</td>
</tr>
<tr>
<td>macd_dif_bfq</td>
<td>float</td>
<td>Y</td>
<td>MACD指标-CLOSE, SHORT=12, LONG=26, M=9</td>
</tr>
<tr>
<td>mass_bfq</td>
<td>float</td>
<td>Y</td>
<td>梅斯线-HIGH, LOW, N1=9, N2=25, M=6</td>
</tr>
<tr>
<td>ma_mass_bfq</td>
<td>float</td>
<td>Y</td>
<td>梅斯线-HIGH, LOW, N1=9, N2=25, M=6</td>
</tr>
<tr>
<td>mfi_bfq</td>
<td>float</td>
<td>Y</td>
<td>MFI指标是成交量的RSI指标-CLOSE, HIGH, LOW, VOL, N=14</td>
</tr>
<tr>
<td>mtm_bfq</td>
<td>float</td>
<td>Y</td>
<td>动量指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>mtmma_bfq</td>
<td>float</td>
<td>Y</td>
<td>动量指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>obv_bfq</td>
<td>float</td>
<td>Y</td>
<td>能量潮指标-CLOSE, VOL</td>
</tr>
<tr>
<td>psy_bfq</td>
<td>float</td>
<td>Y</td>
<td>投资者对股市涨跌产生心理波动的情绪指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>psyma_bfq</td>
<td>float</td>
<td>Y</td>
<td>投资者对股市涨跌产生心理波动的情绪指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>roc_bfq</td>
<td>float</td>
<td>Y</td>
<td>变动率指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>maroc_bfq</td>
<td>float</td>
<td>Y</td>
<td>变动率指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>rsi_bfq_12</td>
<td>float</td>
<td>Y</td>
<td>RSI指标-CLOSE, N=12</td>
</tr>
<tr>
<td>rsi_bfq_24</td>
<td>float</td>
<td>Y</td>
<td>RSI指标-CLOSE, N=24</td>
</tr>
<tr>
<td>rsi_bfq_6</td>
<td>float</td>
<td>Y</td>
<td>RSI指标-CLOSE, N=6</td>
</tr>
<tr>
<td>taq_down_bfq</td>
<td>float</td>
<td>Y</td>
<td>唐安奇通道(海龟)交易指标-HIGH, LOW, 20</td>
</tr>
<tr>
<td>taq_mid_bfq</td>
<td>float</td>
<td>Y</td>
<td>唐安奇通道(海龟)交易指标-HIGH, LOW, 20</td>
</tr>
<tr>
<td>taq_up_bfq</td>
<td>float</td>
<td>Y</td>
<td>唐安奇通道(海龟)交易指标-HIGH, LOW, 20</td>
</tr>
<tr>
<td>trix_bfq</td>
<td>float</td>
<td>Y</td>
<td>三重指数平滑平均线-CLOSE, M1=12, M2=20</td>
</tr>
<tr>
<td>trma_bfq</td>
<td>float</td>
<td>Y</td>
<td>三重指数平滑平均线-CLOSE, M1=12, M2=20</td>
</tr>
<tr>
<td>vr_bfq</td>
<td>float</td>
<td>Y</td>
<td>VR容量比率-CLOSE, VOL, M1=26</td>
</tr>
<tr>
<td>wr_bfq</td>
<td>float</td>
<td>Y</td>
<td>W&amp;R 威廉指标-CLOSE, HIGH, LOW, N=10, N1=6</td>
</tr>
<tr>
<td>wr1_bfq</td>
<td>float</td>
<td>Y</td>
<td>W&amp;R 威廉指标-CLOSE, HIGH, LOW, N=10, N1=6</td>
</tr>
<tr>
<td>xsii_td1_bfq</td>
<td>float</td>
<td>Y</td>
<td>薛斯通道II-CLOSE, HIGH, LOW, N=102, M=7</td>
</tr>
<tr>
<td>xsii_td2_bfq</td>
<td>float</td>
<td>Y</td>
<td>薛斯通道II-CLOSE, HIGH, LOW, N=102, M=7</td>
</tr>
<tr>
<td>xsii_td3_bfq</td>
<td>float</td>
<td>Y</td>
<td>薛斯通道II-CLOSE, HIGH, LOW, N=102, M=7</td>
</tr>
<tr>
<td>xsii_td4_bfq</td>
<td>float</td>
<td>Y</td>
<td>薛斯通道II-CLOSE, HIGH, LOW, N=102, M=7</td>
</tr>
</tbody></table>

### reference/接口文档/基金持仓.md

# 基金持仓

**文档ID**: 121
**原始链接**: https://tushare.pro/document/2?doc_id=121

---

## 公募基金持仓数据

接口：fund_portfolio描述：获取公募基金持仓数据，季度更新积分：5000积分以上每分钟请求200次，8000积分以上每分钟请求500次，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>基金代码 (ts_code,ann_date,period至少输入一个参数)</td>
</tr>
<tr>
<td>symbol</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>N</td>
<td>公告日期（YYYYMMDD格式）</td>
</tr>
<tr>
<td>period</td>
<td>str</td>
<td>N</td>
<td>季度（每个季度最后一天的日期，比如20131231表示2013年年报）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>报告期开始日期（YYYYMMDD格式）</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>报告期结束日期（YYYYMMDD格式）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS基金代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>Y</td>
<td>公告日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>Y</td>
<td>截止日期</td>
</tr>
<tr>
<td>symbol</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>mkv</td>
<td>float</td>
<td>Y</td>
<td>持有股票市值(元)</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>持有股票数量（股）</td>
</tr>
<tr>
<td>stk_mkv_ratio</td>
<td>float</td>
<td>Y</td>
<td>占股票市值比</td>
</tr>
<tr>
<td>stk_float_ratio</td>
<td>float</td>
<td>Y</td>
<td>占流通股本比例</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

df = pro.fund_portfolio(ts_code='001753.OF')

```

数据示例

```
    ts_code  ann_date  end_date     symbol          mkv    amount  \
0    001753.OF  20180823  20180630  603019.SH   3130994.46   68258.0   
1    001753.OF  20180718  20180630  600845.SH   3594140.00  136400.0   
2    001753.OF  20180718  20180630  600596.SH   5428107.30  335690.0   
3    001753.OF  20180718  20180630  600588.SH   3811672.65  155515.0   
4    001753.OF  20180718  20180630  600271.SH   3770284.00  149200.0   
5    001753.OF  20180823  20180630  300616.SZ     10900.00     100.0   
6    001753.OF  20180718  20180630  300577.SZ   4544793.54  110257.0   
7    001753.OF  20180718  20180630  300476.SZ   3783780.00  245700.0   
8    001753.OF  20180823  20180630  300409.SZ   2895942.00   72200.0   
9    001753.OF  20180718  20180630  300208.SZ   5768280.00  588000.0   
10   001753.OF  20180823  20180630  300188.SZ   2535922.50  138575.0  

     stk_mkv_ratio  stk_float_ratio  
0             4.37             0.01  
1             5.02             0.02  
2             7.57             0.05  
3             5.32             0.01  
4             5.26             0.01  
5             0.02             0.00  
6             6.34             0.17  
7             5.28             0.07  
8             4.04             0.05  
9             8.05             0.10  
10            3.54             0.03 

```

### reference/接口文档/基金管理人.md

# 基金管理人

**文档ID**: 118
**原始链接**: https://tushare.pro/document/2?doc_id=118

---

## 公募基金公司

接口：fund_company描述：获取公募基金管理人列表积分：用户需要1500积分才可以调取，一次可以提取全部数据。具体请参阅积分获取办法

输入参数

无，可提取全部

输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>基金公司名称</td>
</tr>
<tr>
<td>shortname</td>
<td>str</td>
<td>Y</td>
<td>简称</td>
</tr>
<tr>
<td>short_enname</td>
<td>str</td>
<td>N</td>
<td>英文缩写</td>
</tr>
<tr>
<td>province</td>
<td>str</td>
<td>Y</td>
<td>省份</td>
</tr>
<tr>
<td>city</td>
<td>str</td>
<td>Y</td>
<td>城市</td>
</tr>
<tr>
<td>address</td>
<td>str</td>
<td>Y</td>
<td>注册地址</td>
</tr>
<tr>
<td>phone</td>
<td>str</td>
<td>Y</td>
<td>电话</td>
</tr>
<tr>
<td>office</td>
<td>str</td>
<td>Y</td>
<td>办公地址</td>
</tr>
<tr>
<td>website</td>
<td>str</td>
<td>Y</td>
<td>公司网址</td>
</tr>
<tr>
<td>chairman</td>
<td>str</td>
<td>Y</td>
<td>法人代表</td>
</tr>
<tr>
<td>manager</td>
<td>str</td>
<td>Y</td>
<td>总经理</td>
</tr>
<tr>
<td>reg_capital</td>
<td>float</td>
<td>Y</td>
<td>注册资本</td>
</tr>
<tr>
<td>setup_date</td>
<td>str</td>
<td>Y</td>
<td>成立日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>Y</td>
<td>公司终止日期</td>
</tr>
<tr>
<td>employees</td>
<td>float</td>
<td>Y</td>
<td>员工总数</td>
</tr>
<tr>
<td>main_business</td>
<td>str</td>
<td>Y</td>
<td>主要产品及业务</td>
</tr>
<tr>
<td>org_code</td>
<td>str</td>
<td>Y</td>
<td>组织机构代码</td>
</tr>
<tr>
<td>credit_code</td>
<td>str</td>
<td>Y</td>
<td>统一社会信用代码</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

df = pro.fund_company()

```

数据示例

```
                  name                   shortname          province   city  \
0           北京广能投资基金管理有限公司        广能基金       北京    北京市   
1               平安银行股份有限公司        平安银行       广东    深圳市   
2               宏源证券股份有限公司        宏源证券       新疆  乌鲁木齐市   
3            陕西省国际信托股份有限公司         陕国投       陕西    西安市   
4               东北证券股份有限公司        东北证券       吉林    长春市   
5               国元证券股份有限公司        国元证券       安徽    合肥市   
6               国海证券股份有限公司        国海证券       广西    桂林市   
7               广发证券股份有限公司        广发证券       广东    广州市   
8               长江证券股份有限公司        长江证券       湖北    武汉市   
9           上海浦东发展银行股份有限公司        浦发银行       上海    上海市   
10              东方金钰股份有限公司        东方金钰       湖北    鄂州市   
11              国金证券股份有限公司        国金证券       四川    成都市   
```

### reference/接口文档/基金经理.md

# 基金经理

**文档ID**: 208
**原始链接**: https://tushare.pro/document/2?doc_id=208

---

## 基金经理

接口：fund_manager描述：获取公募基金经理数据，包括基金经理简历等数据限量：单次最大5000，支持分页提取数据积分：用户有500积分可获取数据，2000积分以上可以提高访问频次

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>基金代码，支持多只基金，逗号分隔</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>N</td>
<td>公告日期，格式：YYYYMMDD</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>N</td>
<td>基金经理姓名</td>
</tr>
<tr>
<td>offset</td>
<td>intint</td>
<td>N</td>
<td>开始行数</td>
</tr>
<tr>
<td>limit</td>
<td>int</td>
<td>N</td>
<td>每页行数</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>基金代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>Y</td>
<td>公告日期</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>基金经理姓名</td>
</tr>
<tr>
<td>gender</td>
<td>str</td>
<td>Y</td>
<td>性别</td>
</tr>
<tr>
<td>birth_year</td>
<td>str</td>
<td>Y</td>
<td>出生年份</td>
</tr>
<tr>
<td>edu</td>
<td>str</td>
<td>Y</td>
<td>学历</td>
</tr>
<tr>
<td>nationality</td>
<td>str</td>
<td>Y</td>
<td>国籍</td>
</tr>
<tr>
<td>begin_date</td>
<td>str</td>
<td>Y</td>
<td>任职日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>Y</td>
<td>离任日期</td>
</tr>
<tr>
<td>resume</td>
<td>str</td>
<td>Y</td>
<td>简历</td>
</tr>
</tbody></table>
代码示例

```
#初始接口
pro = ts.pro_api()

#单只基金
df = pro.fund_manager(ts_code='150018.SZ')

#多只基金
df = pro.fund_manager(ts_code='150018.SZ,150008.SZ')

```

数据示例

```
    ts_code  ann_date   name  gender birth_year edu nationality begin_date  end_date                                             resume
0  150018.SZ  20100508   周毅      M       None  硕士          美国   20100507      None  CFA，硕士学位；毕业于北京大学，美国南卡罗莱纳大学，美国约翰霍普金斯大学。曾任美国普华永道...
1  150018.SZ  20190831   张凯      M       None  硕士          中国   20190829      None  CFA，硕士学位，毕业于清华大学。2009年7月加盟银华基金管理有限公司，从事量化策略研发和...
2  150018.SZ  20100927  路志刚      M       1969  博士          中国   20100507  20100927  暨南大学金融学博士。曾任广东建设实业集团公司财务主管，广州证券有限公司发行部、营业部经理，金...
```

### reference/接口文档/基金规模.md

# 基金规模

**文档ID**: 207
**原始链接**: https://tushare.pro/document/2?doc_id=207

---

## 基金规模数据

接口：fund_share，可以通过数据工具调试和查看数据。描述：获取基金规模数据，包含上海和深圳ETF基金限量：单次最大提取2000行数据积分：用户需要至少2000积分可以调取，5000积分以上频次较高，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS基金代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>market</td>
<td>str</td>
<td>N</td>
<td>市场代码（SH上交所 ，SZ深交所）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>基金代码，支持多只基金同时提取，用逗号分隔</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易（变动）日期，格式YYYYMMDD</td>
</tr>
<tr>
<td>fd_share</td>
<td>float</td>
<td>Y</td>
<td>基金份额（万）</td>
</tr>
</tbody></table>
代码示例

```
#初始接口
pro = ts.pro_api()

#单只基金
df = pro.fund_share(ts_code='150018.SZ')

#多只基金
df = pro.fund_share(ts_code='150018.SZ,150008.SZ')

```

数据示例

```
        ts_code trade_date  fd_share
0     150018.SZ   20200214  206733.2898
1     150018.SZ   20200213  209274.0911
2     150018.SZ   20200212  211859.8666
3     150018.SZ   20200211  215224.2959
4     150018.SZ   20200210  216739.3881
...         ...        ...          ...
1995  150018.SZ   20111129  319525.0658
1996  150018.SZ   20111128  317324.2829
1997  150018.SZ   20111125  317324.2131
1998  150018.SZ   20111124  316113.2233
1999  150018.SZ   20111123  314305.3576

```

### reference/接口文档/基金销售行业数据.md

# 基金销售行业数据

**文档ID**: 264
**原始链接**: https://tushare.pro/document/2?doc_id=264

---

## 基金销售行业数据

提供公募基金销售行业数据，陆续上线中......

### reference/接口文档/备用行情.md

# 备用行情

**文档ID**: 255
**原始链接**: https://tushare.pro/document/2?doc_id=255

---

## 备用行情

接口：bak_daily描述：获取备用行情，包括特定的行情指标(数据从2017年中左右开始，早期有几天数据缺失，近期正常)限量：单次最大7000行数据，可以根据日期参数循环获取，正式权限需要5000积分。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>offset</td>
<td>str</td>
<td>N</td>
<td>开始行数</td>
</tr>
<tr>
<td>limit</td>
<td>str</td>
<td>N</td>
<td>最大行数</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>pct_change</td>
<td>float</td>
<td>Y</td>
<td>涨跌幅</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘价</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>Y</td>
<td>涨跌额</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低价</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>昨收价</td>
</tr>
<tr>
<td>vol_ratio</td>
<td>float</td>
<td>Y</td>
<td>量比</td>
</tr>
<tr>
<td>turn_over</td>
<td>float</td>
<td>Y</td>
<td>换手率</td>
</tr>
<tr>
<td>swing</td>
<td>float</td>
<td>Y</td>
<td>振幅</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>成交量</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交额</td>
</tr>
<tr>
<td>selling</td>
<td>float</td>
<td>Y</td>
<td>内盘（主动卖，手）</td>
</tr>
<tr>
<td>buying</td>
<td>float</td>
<td>Y</td>
<td>外盘（主动买， 手）</td>
</tr>
<tr>
<td>total_share</td>
<td>float</td>
<td>Y</td>
<td>总股本(亿)</td>
</tr>
<tr>
<td>float_share</td>
<td>float</td>
<td>Y</td>
<td>流通股本(亿)</td>
</tr>
<tr>
<td>pe</td>
<td>float</td>
<td>Y</td>
<td>市盈(动)</td>
</tr>
<tr>
<td>industry</td>
<td>str</td>
<td>Y</td>
<td>所属行业</td>
</tr>
<tr>
<td>area</td>
<td>str</td>
<td>Y</td>
<td>所属地域</td>
</tr>
<tr>
<td>float_mv</td>
<td>float</td>
<td>Y</td>
<td>流通市值</td>
</tr>
<tr>
<td>total_mv</td>
<td>float</td>
<td>Y</td>
<td>总市值</td>
</tr>
<tr>
<td>avg_price</td>
<td>float</td>
<td>Y</td>
<td>平均价</td>
</tr>
<tr>
<td>strength</td>
<td>float</td>
<td>Y</td>
<td>强弱度(%)</td>
</tr>
<tr>
<td>activity</td>
<td>float</td>
<td>Y</td>
<td>活跃度(%)</td>
</tr>
<tr>
<td>avg_turnover</td>
<td>float</td>
<td>Y</td>
<td>笔换手</td>
</tr>
<tr>
<td>attack</td>
<td>float</td>
<td>Y</td>
<td>攻击波(%)</td>
</tr>
<tr>
<td>interval_3</td>
<td>float</td>
<td>Y</td>
<td>近3月涨幅</td>
</tr>
<tr>
<td>interval_6</td>
<td>float</td>
<td>Y</td>
<td>近6月涨幅</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

df = pro.bak_daily(trade_date='20211012', fields='trade_date,ts_code,name,close,open')

```

数据样例

```
    ts_code     trade_date      name  close   open
0     300605.SZ   20211012  恒锋信息  14.86  12.65
1     301017.SZ   20211012  漱玉平民  25.21  20.82
2     300755.SZ   20211012  华致酒行  40.45  37.01
3     300255.SZ   20211012  常山药业   8.39   7.26
4     688378.SH   20211012   奥来德  68.62  67.00
...         ...        ...   ...    ...    ...
4529  688257.SH   20211012  新锐股份   0.00   0.00
4530  688255.SH   20211012   凯尔达   0.00   0.00
4531  688211.SH   20211012  中科微至   0.00   0.00
4532  605567.SH   20211012  春雪食品   0.00   0.00
4533  605566.SH   20211012  福莱蒽特   0.00   0.00

```

### reference/接口文档/复权因子.md

# 复权因子

**文档ID**: 28
**原始链接**: https://tushare.pro/document/2?doc_id=28

---

## 复权因子

接口：adj_factor，可以通过数据工具调试和查看数据。更新时间：盘前9点15~20分完成当日复权因子入库描述：本接口由Tushare自行生产，获取股票复权因子，可提取单只股票全部历史复权因子，也可以提取单日全部股票的复权因子。积分要求：2000积分起，5000以上可高频调取

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期(YYYYMMDD，下同)</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
注：日期都填YYYYMMDD格式，比如20181010

输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>交易日期</td>
</tr>
<tr>
<td>adj_factor</td>
<td>float</td>
<td>复权因子</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

#提取000001全部复权因子
df = pro.adj_factor(ts_code='000001.SZ', trade_date='')


#提取2018年7月18日复权因子
df = pro.adj_factor(ts_code='', trade_date='20180718')

```

或者

```

df = pro.query('adj_factor',  trade_date='20180718')

```

数据样例

```
        ts_code trade_date  adj_factor
0     000001.SZ   20180809     108.031
1     000001.SZ   20180808     108.031
2     000001.SZ   20180807     108.031
3     000001.SZ   20180806     108.031
4     000001.SZ   20180803     108.031
5     000001.SZ   20180802     108.031
6     000001.SZ   20180801     108.031
7     000001.SZ   20180731     108.031
8     000001.SZ   20180730     108.031
9     000001.SZ   20180727     108.031
10    000001.SZ   20180726     108.031
11    000001.SZ   20180725     108.031
12    000001.SZ   20180724     108.031
13    000001.SZ   20180723     108.031
14    000001.SZ   20180720     108.031
15    000001.SZ   20180719     108.031
16    000001.SZ   20180718     108.031
17    000001.SZ   20180717     108.031
18    000001.SZ   20180716     108.031
19    000001.SZ   20180713     108.031
20    000001.SZ   20180712     108.031

```

### reference/接口文档/复权行情.md

# 复权行情

**文档ID**: 146
**原始链接**: https://tushare.pro/document/2?doc_id=146

---

## A股复权行情

接口名称：pro_bar接口说明：复权行情通过通用行情接口实现，利用Tushare Pro提供的复权因子进行动态计算，因此http方式无法调取。若需要静态复权行情（支持http），请访问股票技术因子接口。Python SDK版本要求： >= 1.2.26

复权说明

<table>
<thead>
<tr>
<th>类型</th>
<th>算法</th>
<th>参数标识</th>
</tr>
</thead>
<tbody><tr>
<td>不复权</td>
<td>无</td>
<td>空或None</td>
</tr>
<tr>
<td>前复权</td>
<td>当日收盘价 × 当日复权因子 / 最新复权因子</td>
<td>qfq</td>
</tr>
<tr>
<td>后复权</td>
<td>当日收盘价 × 当日复权因子</td>
<td>hfq</td>
</tr>
</tbody></table>
接口参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>证券代码</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期 (格式：YYYYMMDD)</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期 (格式：YYYYMMDD)</td>
</tr>
<tr>
<td>asset</td>
<td>str</td>
<td>Y</td>
<td>资产类别：E股票 I沪深指数 C数字货币 FT期货 FD基金 O期权，默认E</td>
</tr>
<tr>
<td>adj</td>
<td>str</td>
<td>N</td>
<td>复权类型(只针对股票)：None未复权 qfq前复权 hfq后复权 , 默认None</td>
</tr>
<tr>
<td>freq</td>
<td>str</td>
<td>Y</td>
<td>数据频度 ：1MIN表示1分钟（1/5/15/30/60分钟） D日线 ，默认D</td>
</tr>
<tr>
<td>ma</td>
<td>list</td>
<td>N</td>
<td>均线，支持任意周期的均价和均量，输入任意合理int数值</td>
</tr>
</tbody></table>
接口用例

日线复权

```

#取000001的前复权行情
df = ts.pro_bar(ts_code='000001.SZ', adj='qfq', start_date='20180101', end_date='20181011')

#取000001的后复权行情
df = ts.pro_bar(ts_code='000001.SZ', adj='hfq', start_date='20180101', end_date='20181011')

```

周线复权

```

#取000001的周线前复权行情
df = ts.pro_bar( ts_code='000001.SZ', freq='W', adj='qfq', start_date='20180101', end_date='20181011')

#取000001的周线后复权行情
df = ts.pro_bar(ts_code='000001.SZ', freq='W', adj='hfq', start_date='20180101', end_date='20181011')

```

月线复权

```

#取000001的月线前复权行情
df = ts.pro_bar(ts_code='000001.SZ', freq='M', adj='qfq', start_date='20180101', end_date='20181011')

#取000001的月线后复权行情
df = ts.pro_bar(ts_code='000001.SZ', freq='M', adj='hfq', start_date='20180101', end_date='20181011')

```

### reference/接口文档/外汇基础信息(海外).md

# 外汇基础信息（海外）

**文档ID**: 178
**原始链接**: https://tushare.pro/document/2?doc_id=178

---

## 外汇基础信息（海外）

接口：fx_obasic描述：获取海外外汇基础信息，目前只有FXCM交易商的数据数量：单次可提取全部数据积分：用户需要至少2000积分才可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>exchange</td>
<td>str</td>
<td>N</td>
<td>交易商</td>
</tr>
<tr>
<td>classify</td>
<td>str</td>
<td>N</td>
<td>分类</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS代码</td>
</tr>
</tbody></table>
classify分类说明

<table>
<thead>
<tr>
<th>序号</th>
<th>分类代码</th>
<th>分类名称</th>
<th>样例</th>
</tr>
</thead>
<tbody><tr>
<td>1</td>
<td>FX</td>
<td>外汇货币对</td>
<td>USDCNH（美元人民币对）</td>
</tr>
<tr>
<td>2</td>
<td>INDEX</td>
<td>指数</td>
<td>US30（美国道琼斯工业平均指数）</td>
</tr>
<tr>
<td>3</td>
<td>COMMODITY</td>
<td>大宗商品</td>
<td>SOYF（大豆）</td>
</tr>
<tr>
<td>4</td>
<td>METAL</td>
<td>金属</td>
<td>XAUUSD （黄金）</td>
</tr>
<tr>
<td>5</td>
<td>BUND</td>
<td>国库债券</td>
<td>Bund（长期欧元债券）</td>
</tr>
<tr>
<td>6</td>
<td>CRYPTO</td>
<td>加密数字货币</td>
<td>BTCUSD (比特币)</td>
</tr>
<tr>
<td>7</td>
<td>FX_BASKET</td>
<td>外汇篮子</td>
<td>USDOLLAR （美元指数）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>外汇代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>名称</td>
</tr>
<tr>
<td>classify</td>
<td>str</td>
<td>Y</td>
<td>分类</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>Y</td>
<td>交易商</td>
</tr>
<tr>
<td>min_unit</td>
<td>float</td>
<td>Y</td>
<td>最小交易单位</td>
</tr>
<tr>
<td>max_unit</td>
<td>float</td>
<td>Y</td>
<td>最大交易单位</td>
</tr>
<tr>
<td>pip</td>
<td>float</td>
<td>Y</td>
<td>点</td>
</tr>
<tr>
<td>pip_cost</td>
<td>float</td>
<td>Y</td>
<td>点值</td>
</tr>
<tr>
<td>traget_spread</td>
<td>float</td>
<td>Y</td>
<td>目标差价</td>
</tr>
<tr>
<td>min_stop_distance</td>
<td>float</td>
<td>Y</td>
<td>最小止损距离（点子）</td>
</tr>
<tr>
<td>trading_hours</td>
<td>str</td>
<td>Y</td>
<td>交易时间</td>
</tr>
<tr>
<td>break_time</td>
<td>str</td>
<td>Y</td>
<td>休市时间</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

#获取差价合约(CFD)中指数产的基础信息
df = pro.fx_obasic(exchange='FXCM', classify='INDEX', fields='ts_code,name,min_unit,max_unit,pip,pip_cost')

```

数据示例

```
        ts_code                  name     min_unit  max_unit  pip  pip_cost
0    AUS200.FXCM  澳大利亚标准普尔200指数       1.0    2000.0  1.0       0.1
1     CHN50.FXCM      富时中国A50指数       1.0     100.0  1.0       0.1
2     ESP35.FXCM    西班牙IBEX35指数       1.0    5000.0  1.0       0.1
3   EUSTX50.FXCM      欧洲斯托克50指数       1.0    5000.0  1.0       0.1
4     FRA40.FXCM      法国CAC40指数       1.0    5000.0  1.0       0.1
5     GER30.FXCM        德国DAX指数       1.0    1000.0  1.0       0.1
6     HKG33.FXCM         香港恒生指数       1.0     300.0  1.0       1.0
7    JPN225.FXCM        日经225指数      10.0    1000.0  1.0      10.0
8    NAS100.FXCM    美国纳斯达克100指数       1.0    5000.0  1.0       0.1
9    SPX500.FXCM      美国标普500指数       1.0    5000.0  0.1       0.1
10    UK100.FXCM      英国富时100指数       1.0    4000.0  1.0       0.1
11     US30.FXCM      道琼斯工业平均指数       1.0    4000.0  1.0       0.1
12   US2000.FXCM     美国罗素2000指数       1.0    5000.0  0.1       0.1

```

### reference/接口文档/外汇日线行情.md

# 外汇日线行情

**文档ID**: 179
**原始链接**: https://tushare.pro/document/2?doc_id=179

---

## 外汇日线行情

接口：fx_daily描述：获取外汇日线行情限量：单次最大提取1000行记录，可多次提取，总量不限制积分：用户需要至少2000积分才可以调取，但有流量控制，5000积分以上频次相对较高，积分越多权限越大，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（GMT，日期是格林尼治时间，比北京时间晚一天）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期（GMT）</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期（GMT）</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>N</td>
<td>交易商，目前只有FXCM</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>外汇代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>bid_open</td>
<td>float</td>
<td>Y</td>
<td>买入开盘价</td>
</tr>
<tr>
<td>bid_close</td>
<td>float</td>
<td>Y</td>
<td>买入收盘价</td>
</tr>
<tr>
<td>bid_high</td>
<td>float</td>
<td>Y</td>
<td>买入最高价</td>
</tr>
<tr>
<td>bid_low</td>
<td>float</td>
<td>Y</td>
<td>买入最低价</td>
</tr>
<tr>
<td>ask_open</td>
<td>float</td>
<td>Y</td>
<td>卖出开盘价</td>
</tr>
<tr>
<td>ask_close</td>
<td>float</td>
<td>Y</td>
<td>卖出收盘价</td>
</tr>
<tr>
<td>ask_high</td>
<td>float</td>
<td>Y</td>
<td>卖出最高价</td>
</tr>
<tr>
<td>ask_low</td>
<td>float</td>
<td>Y</td>
<td>卖出最低价</td>
</tr>
<tr>
<td>tick_qty</td>
<td>int</td>
<td>Y</td>
<td>报价笔数</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>N</td>
<td>交易商</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()


#获取美元人民币交易对的日线行情
df = pro.fx_daily(ts_code='USDCNH.FXCM', start_date='20190101', end_date='20190524')

```

数据示例

```
         ts_code trade_date  bid_open  bid_close  bid_high  bid_low  ask_open  \
0    USDCNH.FXCM   20190524    6.9261     6.9326    6.9342   6.9248    6.9277   
1    USDCNH.FXCM   20190523    6.9309     6.9261    6.9431   6.9253    6.9376   
2    USDCNH.FXCM   20190522    6.9334     6.9309    6.9409   6.9236    6.9348   
3    USDCNH.FXCM   20190521    6.9373     6.9334    6.9463   6.9205    6.9408   
4    USDCNH.FXCM   20190520    6.9366     6.9373    6.9459   6.9358    6.9373   
5    USDCNH.FXCM   20190517    6.9259     6.9476    6.9489   6.9211    6.9313   
6    USDCNH.FXCM   20190516    6.9029     6.9259    6.9315   6.9011    6.9079   
7    USDCNH.FXCM   20190515    6.9029     6.9029    6.9173   6.8937    6.9050   
8    USDCNH.FXCM   20190514    6.9114     6.9029    6.9191   6.8872    6.9128   
9    USDCNH.FXCM   20190513    6.8628     6.9114    6.9183   6.8628    6.8642   
10   USDCNH.FXCM   20190510    6.8341     6.8424    6.8646   6.8166    6.8409   
11   USDCNH.FXCM   20190509    6.8052     6.8341    6.8636   6.8012    6.8096   
12   USDCNH.FXCM   20190508    6.7941     6.8052    6.8101   6.7810    6.7958   
13   USDCNH.FXCM   20190507    6.7699     6.7941    6.8021   6.7699    6.7772   
14   USDCNH.FXCM   20190506    6.8017     6.7699    6.8213   6.7679    6.8037   
15   USDCNH.FXCM   20190503    6.7451     6.7335    6.7508   6.7333    6.7457   
16   USDCNH.FXCM   20190502    6.7322     6.7471    6.7476   6.7250    6.7343   
17   USDCNH.FXCM   20190501    6.7360     6.7322    6.7409   6.7177    6.7379   
18   USDCNH.FXCM   20190430    6.7383     6.7360    6.7485   6.7347    6.7393   
19   USDCNH.FXCM   20190429    6.7357     6.7383    6.7447   6.7325    6.7362   
20   USDCNH.FXCM   20190426    6.7488     6.7342    6.7503   6.7280    6.7515   

     ask_close  ask_high  ask_low  tick_qty  
0       6.9330    6.9347   6.9252     18080  
1       6.9277    6.9436   6.9261    105229  
2       6.9376    6.9414   6.9242    111350  
3       6.9348    6.9468   6.9209    222996  
4       6.9408    6.9465   6.9362     79531  
5       6.9490    6.9495   6.9217    157554  
6       6.9313    6.9328   6.9021    120162  
7       6.9079    6.9179   6.8943    121021  
8       6.9050    6.9201   6.8880    300896  
9       6.9128    6.9186   6.8639    155367  
10      6.8469    6.8651   6.8177    229059  
11      6.8409    6.8639   6.8016    205422  
12      6.8096    6.8105   6.7815    147058  
13      6.7958    6.8026   6.7722    310025  
14      6.7772    6.8224   6.7685    165912  
15      6.7351    6.7528   6.7339     88842  
16      6.7478    6.7483   6.7256     99287  
17      6.7343    6.7442   6.7183     94834  
18      6.7379    6.7491   6.7362    163001  
19      6.7393    6.7452   6.7331     60621  
20      6.7437    6.7515   6.7285    133640  

```

### reference/接口文档/大宗交易.md

# 大宗交易

**文档ID**: 271
**原始链接**: https://tushare.pro/document/2?doc_id=271

---

## 债券大宗交易

接口：bond_blk权限：用户满5000积分有数据权限，单次最大1000条，可根据日期循环提取，总量不限制描述：获取沪深交易所债券大宗交易数据，可以通过数据工具调试和查看数据。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>债券代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（YYYYMMDD格式，下同）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>债券代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>债券名称</td>
</tr>
<tr>
<td>price</td>
<td>float</td>
<td>Y</td>
<td>成交价（元）</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>累计成交数量（万股/万份/万张/万手）</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>累计成交金额（万元）</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

df = pro.bond_blk(start_date='20210701', end_date='20210930')

```

数据样例

```
    trade_date    ts_code    name     price    vol    amount
0     20210930  152497.SH   20黔西南   75.00  35.00  2625.00
1     20210930  152497.SH   20黔西南   75.00  20.00  1500.00
2     20210930  152497.SH   20黔西南   75.00  19.20  1440.00
3     20210930  152497.SH   20黔西南   75.00  18.00  1350.00
4     20210930  152497.SH   20黔西南   75.00  17.00  1275.00
..         ...        ...     ...     ...    ...      ...
995   20210917  136225.SZ   21奥创A   99.98   6.50   649.90
996   20210917  133073.SZ  21经开02   99.34  10.00   993.40
997   20210917  133068.SZ  21九江01  100.18  50.00  5009.05
998   20210917  133063.SZ  21新沂04  100.56   6.47   650.63
999   20210917  133050.SZ  21江滨01  100.25  50.00  5012.50
```

### reference/接口文档/大宗交易明细.md

# 大宗交易明细

**文档ID**: 272
**原始链接**: https://tushare.pro/document/2?doc_id=272

---

## 大宗交易明细

接口：bond_blk_detail权限：用户满5000积分有数据权限，单次最大1000条，可根据日期循环提取，总量不限制描述：获取沪深交易所债券大宗交易数据，可以通过数据工具调试和查看数据。

注：本接口目前只有深交所的大宗交易明细，上交所明细已经包含在大宗交易接口里，未单独罗列。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>债券代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（YYYYMMDD格式，下同）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>债券代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>债券名称</td>
</tr>
<tr>
<td>price</td>
<td>float</td>
<td>Y</td>
<td>成交价（元）</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>成交数量（万股/万份/万张/万手）</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交金额（万元）</td>
</tr>
<tr>
<td>buy_dp</td>
<td>str</td>
<td>Y</td>
<td>买方营业部</td>
</tr>
<tr>
<td>sell_dp</td>
<td>str</td>
<td>Y</td>
<td>卖方营业部</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

df = pro.bond_blk_detail(start_date='20210701', end_date='20210930')

```

数据样例

```
     trade_date  ts_code    name     price     vol    amount                        buy_dp          sell_dp
0     20210930  149642.SZ  21长城08  100.07   50.00   5003.50                       机构专用             机构专用
1     20210930  149642.SZ  21长城08  100.00   65.00   6500.00                       机构专用             机构专用
2     20210930  149641.SZ  21长城07  100.00  100.00  10000.00                       机构专用             机构专用
3     20210930  149633.SZ  21广发10   99.83   25.00   2495.75                       机构专用             机构专用
4     20210930  149633.SZ  21广发10   99.82   25.00   2495.50                       机构专用             机构专用
..         ...        ...     ...     ...     ...       ...                        ...              ...
995   20210924  138246.SZ  东道02D1  110.17   26.30   2897.47  中国国际金融股份有限公司上海黄浦区湖滨路证券营业部             机构专用
996   20210924  137995.SZ  21即墨A3  101.75   15.00   1526.25      华泰证券股份有限公司临沂金雀山路证券营业部             机构专用
997   20210924  137995.SZ  21即墨A3  101.74   15.00   1526.10                       机构专用             机构专用
998   20210924  137995.SZ  21即墨A3  101.73   15.00   1525.95                       机构专用  华泰证券股份有限公司山东分公司
999   20210924  137942.SZ   美满03次  103.61   30.00   3108.30  中国国际金融股份有限公司上海黄浦区湖滨路证券营业部
```

### reference/接口文档/大盘指数每日指标.md

# 大盘指数每日指标

**文档ID**: 128
**原始链接**: https://tushare.pro/document/2?doc_id=128

---

## 大盘指数每日指标

接口：index_dailybasic，可以通过数据工具调试和查看数据。描述：目前只提供上证综指，深证成指，上证50，中证500，中小板指，创业板指的每日指标数据数据来源：Tushare社区统计计算数据历史：从2004年1月开始提供数据权限：用户需要至少400积分才可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期 （格式：YYYYMMDD，比如20181018，下同）</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS代码</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
注：trade_date，ts_code 至少要输入一个参数，单次限量3000条（即，单一指数单次可提取超过12年历史），总量不限制。

输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>total_mv</td>
<td>float</td>
<td>Y</td>
<td>当日总市值（元）</td>
</tr>
<tr>
<td>float_mv</td>
<td>float</td>
<td>Y</td>
<td>当日流通市值（元）</td>
</tr>
<tr>
<td>total_share</td>
<td>float</td>
<td>Y</td>
<td>当日总股本（股）</td>
</tr>
<tr>
<td>float_share</td>
<td>float</td>
<td>Y</td>
<td>当日流通股本（股）</td>
</tr>
<tr>
<td>free_share</td>
<td>float</td>
<td>Y</td>
<td>当日自由流通股本（股）</td>
</tr>
<tr>
<td>turnover_rate</td>
<td>float</td>
<td>Y</td>
<td>换手率</td>
</tr>
<tr>
<td>turnover_rate_f</td>
<td>float</td>
<td>Y</td>
<td>换手率(基于自由流通股本)</td>
</tr>
<tr>
<td>pe</td>
<td>float</td>
<td>Y</td>
<td>市盈率</td>
</tr>
<tr>
<td>pe_ttm</td>
<td>float</td>
<td>Y</td>
<td>市盈率TTM</td>
</tr>
<tr>
<td>pb</td>
<td>float</td>
<td>Y</td>
<td>市净率</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

df = pro.index_dailybasic(trade_date='20181018', fields='ts_code,trade_date,turnover_rate,pe')

```

数据示例

```
    ts_code  trade_date  turnover_rate     pe
0  000001.SH   20181018           0.38  11.92
1  000300.SH   20181018           0.27  11.17
2  000905.SH   20181018           0.82  18.03
3  399001.SZ   20181018           0.88  17.48
4  399005.SZ   20181018           0.85  21.43
5  399006.SZ   20181018           1.50  29.56
6  399016.SZ   20181018           1.06  18.86
7  399300.SZ   20181018           0.27  11.17
```

### reference/接口文档/实时Tick(爬虫).md

# 实时Tick（爬虫）

**文档ID**: 315
**原始链接**: https://tushare.pro/document/2?doc_id=315

---

## 实时盘口TICK快照(爬虫版)

接口：realtime_quote，A股实时行情描述：本接口是tushare org版实时接口的顺延，数据来自网络，且不进入tushare服务器，属于爬虫接口，请将tushare升级到1.3.3版本以上。权限：0积分完全开放，但需要有tushare账号，如果没有账号请先注册。说明：由于该接口是纯爬虫程序，跟tushare服务器无关，因此tushare不对数据内容和质量负责。数据主要用于研究和学习使用，如做商业目的，请自行解决合规问题。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码，需按tushare<a href="https://tushare.pro/document/2?doc_id=14">股票和指数标准</a>代码输入，比如：000001.SZ表示平安银行，000001.SH表示上证指数</td>
</tr>
<tr>
<td>src</td>
<td>str</td>
<td>N</td>
<td>数据源 （sina-新浪 dc-东方财富，默认sina）</td>
</tr>
</tbody></table>
<table>
<thead>
<tr>
<th>src源</th>
<th>说明</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>sina</td>
<td>新浪财经</td>
<td>支持多个多个股票同时输入，举例：ts_code='600000.SH,000001.SZ'），一次最多不能超过50个股票</td>
</tr>
<tr>
<td>dc</td>
<td>东方财富</td>
<td>只支持单个股票提取</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>name</td>
<td>str</td>
<td>股票名称</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>股票代码</td>
</tr>
<tr>
<td>date</td>
<td>str</td>
<td>交易日期</td>
</tr>
<tr>
<td>time</td>
<td>str</td>
<td>交易时间</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>开盘价</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>昨收价</td>
</tr>
<tr>
<td>price</td>
<td>float</td>
<td>现价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>今日最高价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>今日最低价</td>
</tr>
<tr>
<td>bid</td>
<td>float</td>
<td>竞买价，即“买一”报价（元）</td>
</tr>
<tr>
<td>ask</td>
<td>float</td>
<td>竞卖价，即“卖一”报价（元）</td>
</tr>
<tr>
<td>volume</td>
<td>int</td>
<td>成交量（src=sina时是股，src=dc时是手）</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>成交金额（元 CNY）</td>
</tr>
<tr>
<td>b1_v</td>
<td>float</td>
<td>委买一（量，单位：手，下同）</td>
</tr>
<tr>
<td>b1_p</td>
<td>float</td>
<td>委买一（价，单位：元，下同）</td>
</tr>
<tr>
<td>b2_v</td>
<td>float</td>
<td>委买二（量）</td>
</tr>
<tr>
<td>b2_p</td>
<td>float</td>
<td>委买二（价）</td>
</tr>
<tr>
<td>b3_v</td>
<td>float</td>
<td>委买三（量）</td>
</tr>
<tr>
<td>b3_p</td>
<td>float</td>
<td>委买三（价）</td>
</tr>
<tr>
<td>b4_v</td>
<td>float</td>
<td>委买四（量）</td>
</tr>
<tr>
<td>b4_p</td>
<td>float</td>
<td>委买四（价）</td>
</tr>
<tr>
<td>b5_v</td>
<td>float</td>
<td>委买五（量）</td>
</tr>
<tr>
<td>b5_p</td>
<td>float</td>
<td>委买五（价）</td>
</tr>
<tr>
<td>a1_v</td>
<td>float</td>
<td>委卖一（量，单位：手，下同）</td>
</tr>
<tr>
<td>a1_p</td>
<td>float</td>
<td>委卖一（价，单位：元，下同）</td>
</tr>
<tr>
<td>a2_v</td>
<td>float</td>
<td>委卖二（量）</td>
</tr>
<tr>
<td>a2_p</td>
<td>float</td>
<td>委卖二（价）</td>
</tr>
<tr>
<td>a3_v</td>
<td>float</td>
<td>委卖三（量）</td>
</tr>
<tr>
<td>a3_p</td>
<td>float</td>
<td>委卖三（价）</td>
</tr>
<tr>
<td>a4_v</td>
<td>float</td>
<td>委卖四（量）</td>
</tr>
<tr>
<td>a4_p</td>
<td>float</td>
<td>委卖四（价）</td>
</tr>
<tr>
<td>a5_v</td>
<td>float</td>
<td>委卖五（量）</td>
</tr>
<tr>
<td>a5_p</td>
<td>float</td>
<td>委卖五（价）</td>
</tr>
</tbody></table>
接口用法

```

import tushare as ts

#设置你的token，登录tushare在个人用户中心里拷贝
ts.set_token('你的token')

#sina数据
df = ts.realtime_quote(ts_code='600000.SH,000001.SZ,000001.SH')


#东财数据
df = ts.realtime_quote(ts_code='600000.SH', src='dc')

```

数据样例

```
     NAME    TS_CODE      DATE      TIME       OPEN  PRE_CLOSE      PRICE  ...   A2_P  A3_V   A3_P  A4_V   A4_P  A5_V   A5_P
0  浦发银行  600000.SH  20231222  15:00:00      6.570      6.570      6.580  ...  6.590  1834  6.600  4107  6.610  2684  6.620
1  平安银行  000001.SH  20231222  15:00:00      9.190      9.170      9.200  ...  9.210  2177  9.220  2568  9.230  2319  9.240
2  上证指数  000001.SH  20231222  15:30:39  2919.2879  2918.7149  2914.7752  ...      0            0            0            0

```

### reference/接口文档/实时分钟.md

# 实时分钟

**文档ID**: 374
**原始链接**: https://tushare.pro/document/2?doc_id=374

---

## A股实时分钟

接口：rt_min描述：获取全A股票实时分钟数据，包括1~60min限量：单次最大1000行数据，可以通过股票代码提取数据，支持逗号分隔的多个代码同时提取权限：正式权限请参阅权限说明

注：支持股票当日开盘以来的所有历史分钟数据提取，接口名：rt_min_daily（仅支持一个个股票提取，不同同时提取多个）

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>freq</td>
<td>str</td>
<td>Y</td>
<td>1MIN,5MIN,15MIN,30MIN,60MIN （大写）</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>支持单个和多个：600000.SH 或者 600000.SH,000001.SZ</td>
</tr>
</tbody></table>
freq参数说明

<table>
<thead>
<tr>
<th>freq</th>
<th>说明</th>
</tr>
</thead>
<tbody><tr>
<td>1MIN</td>
<td>1分钟</td>
</tr>
<tr>
<td>5MIN</td>
<td>5分钟</td>
</tr>
<tr>
<td>15MIN</td>
<td>15分钟</td>
</tr>
<tr>
<td>30MIN</td>
<td>30分钟</td>
</tr>
<tr>
<td>60MIN</td>
<td>60分钟</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>time</td>
<td>None</td>
<td>Y</td>
<td>交易时间</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘价</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低价</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>成交量(股）</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交额（元）</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

#获取浦发银行60000.SH的实时分钟数据
df = pro.rt_min(ts_code='600000.SH', freq='1MIN')

```

### reference/接口文档/实时分钟行情.md

# 实时分钟行情

**文档ID**: 340
**原始链接**: https://tushare.pro/document/2?doc_id=340

---

## 期货实时分钟行情

接口：rt_fut_min描述：获取全市场期货合约实时分钟数据，支持1min/5min/15min/30min/60min行情，提供Python SDK、 http Restful API和websocket三种方式，如果需要主力合约分钟，请先通过主力mapping接口获取对应的合约代码后提取分钟。限量：每分钟可以请求500次，支持多个合约同时提取权限：需单独开权限，正式权限请参阅权限说明。

rt_fut_min输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码，e.g.CU2310.SHF，支持多个合约（逗号分隔）</td>
</tr>
<tr>
<td>freq</td>
<td>str</td>
<td>Y</td>
<td>分钟频度（1MIN/5MIN/15MIN/30MIN/60MIN）</td>
</tr>
</tbody></table>
同时提供当日开市以来所有历史分钟（即：分钟快照回放），接口名：rt_fut_min_daily，只支持一个个合约提取。

rt_fut_min_daily输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码，e.g.CU2310.SHF，仅支持一次一个合约的回放</td>
</tr>
<tr>
<td>freq</td>
<td>str</td>
<td>Y</td>
<td>分钟频度（1MIN/5MIN/15MIN/30MIN/60MIN）</td>
</tr>
<tr>
<td>date_str</td>
<td>str</td>
<td>N</td>
<td>回放日期（格式：YYYY-MM-DD，默认为交易当日，支持回溯一天）</td>
</tr>
</tbody></table>
freq参数说明

<table>
<thead>
<tr>
<th>freq</th>
<th>说明</th>
</tr>
</thead>
<tbody><tr>
<td>1MIN</td>
<td>1分钟</td>
</tr>
<tr>
<td>5MIN</td>
<td>5分钟</td>
</tr>
<tr>
<td>15MIN</td>
<td>15分钟</td>
</tr>
<tr>
<td>30MIN</td>
<td>30分钟</td>
</tr>
<tr>
<td>60MIN</td>
<td>60分钟</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>freq</td>
<td>str</td>
<td>Y</td>
<td>频度</td>
</tr>
<tr>
<td>time</td>
<td>str</td>
<td>Y</td>
<td>交易时间</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘价</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低价</td>
</tr>
<tr>
<td>vol</td>
<td>int</td>
<td>Y</td>
<td>成交量</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交金额</td>
</tr>
<tr>
<td>oi</td>
<td>float</td>
<td>Y</td>
<td>持仓量</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

#单个合约
df = pro.df = pro.rt_fut_min(ts_code='CU2501.SHF', freq='1MIN')

#多个合约
df = pro.df = pro.rt_fut_min(ts_code='CU2501.SHF,CU2502.SHF', freq='1MIN')

```

### reference/接口文档/实时成交(爬虫).md

# 实时成交（爬虫）

**文档ID**: 316
**原始链接**: https://tushare.pro/document/2?doc_id=316

---

## 实时成交数据(爬虫版)

接口：realtime_tick，由于采集和拼接当日以来的成交全历史，因此接口提取数据时需要一定时间，请耐心等待。请将tushare升级到1.3.3版本以上。描述：本接口是tushare org版实时接口的顺延，数据来自网络，且不进入tushare服务器，属于爬虫接口，数据包括该股票当日开盘以来的所有分笔成交数据。权限：0积分完全开放，但需要有tushare账号，如果没有账号请先注册。说明：由于该接口是纯爬虫程序，跟tushare服务器无关，因此tushare不对数据内容和质量负责。数据主要用于研究和学习使用，如做商业目的，请自行解决合规问题。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码，需按tushare<a href="https://tushare.pro/document/2?doc_id=14">股票代码标准</a>输入，比如：000001.SZ表示平安银行，600000.SH表示浦发银行，单次只能输入一个股票</td>
</tr>
<tr>
<td>src</td>
<td>str</td>
<td>N</td>
<td>数据源 （sina-新浪 dc-东方财富，默认sina）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>time</td>
<td>str</td>
<td>交易时间</td>
</tr>
<tr>
<td>price</td>
<td>float</td>
<td>现价</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>价格变动</td>
</tr>
<tr>
<td>volume</td>
<td>int</td>
<td>成交量（单位：手）</td>
</tr>
<tr>
<td>amount</td>
<td>int</td>
<td>成交金额（元）</td>
</tr>
<tr>
<td>type</td>
<td>str</td>
<td>类型：买入/卖出/中性</td>
</tr>
</tbody></table>
接口用法

```

import tushare as ts

#设置你的token，登录tushare在个人用户中心里拷贝
ts.set_token('你的token')

#sina数据
df = ts.realtime_tick(ts_code='600000.SH')


#东财数据
df = ts.realtime_tick(ts_code='600000.SH', src='dc')

```

数据样例

```
      TIME      PRICE  CHANGE  VOLUME   AMOUNT TYPE
0     09:25:01   6.57   -0.01     429   281853   卖盘
1     09:30:01   6.56   -0.01      42    27552   卖盘
2     09:30:04   6.58    0.02      57    37597   买盘
3     09:30:07   6.57   -0.01      61    40077   卖盘
4     09:30:10   6.58    0.01     867   569936   买盘
...        ...    ...     ...     ...      ...  ...
3749  14:56:40   6.58   -0.02     112    73696   卖盘
3750  14:56:46   6.60    0.02      64    42240   买盘
3751  14:56:49   6.60    0.00      11     7260   买盘
3752  14:56:52   6.60    0.00      18    11880   买盘
3753  15:00:01   6.58   -0.02    2107  1386406   买盘

```

### reference/接口文档/实时排名(爬虫).md

# 实时排名（爬虫）

**文档ID**: 317
**原始链接**: https://tushare.pro/document/2?doc_id=317

---

## 实时涨跌幅排名(爬虫版)

接口：realtime_list，由于采集和拼接当日以来的成交全历史，因此接口提取数据时需要一定时间，请耐心等待，请将tushare升级到1.3.3版本以上。描述：本接口是tushare org版实时接口的顺延，数据来自网络，且不进入tushare服务器，属于爬虫接口，数据包括该股票当日开盘以来的所有分笔成交数据。权限：0积分完全开放，但需要有tushare账号，如果没有账号请先注册。说明：由于该接口是纯爬虫程序，跟tushare服务器无关，因此tushare不对数据内容和质量负责。数据主要用于研究和学习使用，如做商业目的，请自行解决合规问题。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>src</td>
<td>str</td>
<td>N</td>
<td>数据源 （sina-新浪 dc-东方财富，默认dc）</td>
</tr>
</tbody></table>
东财数据输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>股票代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>股票名称</td>
</tr>
<tr>
<td>price</td>
<td>float</td>
<td>当前价格</td>
</tr>
<tr>
<td>pct_change</td>
<td>float</td>
<td>涨跌幅</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>涨跌额</td>
</tr>
<tr>
<td>volume</td>
<td>int</td>
<td>成交量（单位：手）</td>
</tr>
<tr>
<td>amount</td>
<td>int</td>
<td>成交金额（元）</td>
</tr>
<tr>
<td>swing</td>
<td>float</td>
<td>振幅</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>今日最低价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>今日最高价</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>今日开盘价</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>今日收盘价</td>
</tr>
<tr>
<td>vol_ratio</td>
<td>int</td>
<td>量比</td>
</tr>
<tr>
<td>turnover_rate</td>
<td>float</td>
<td>换手率</td>
</tr>
<tr>
<td>pe</td>
<td>int</td>
<td>市盈率PE</td>
</tr>
<tr>
<td>pb</td>
<td>float</td>
<td>市净率PB</td>
</tr>
<tr>
<td>total_mv</td>
<td>float</td>
<td>总市值（元）</td>
</tr>
<tr>
<td>float_mv</td>
<td>float</td>
<td>流通市值（元）</td>
</tr>
<tr>
<td>rise</td>
<td>float</td>
<td>涨速</td>
</tr>
<tr>
<td>5min</td>
<td>float</td>
<td>5分钟涨幅</td>
</tr>
<tr>
<td>60day</td>
<td>float</td>
<td>60天涨幅</td>
</tr>
<tr>
<td>1tyear</td>
<td>float</td>
<td>1年涨幅</td>
</tr>
</tbody></table>
新浪数据输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>股票代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>股票名称</td>
</tr>
<tr>
<td>price</td>
<td>float</td>
<td>当前价格</td>
</tr>
<tr>
<td>pct_change</td>
<td>float</td>
<td>涨跌幅</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>涨跌额</td>
</tr>
<tr>
<td>buy</td>
<td>float</td>
<td>买入价</td>
</tr>
<tr>
<td>sale</td>
<td>float</td>
<td>卖出价</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>今日收盘价</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>今日开盘价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>今日最高价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>今日最低价</td>
</tr>
<tr>
<td>volume</td>
<td>int</td>
<td>成交量（单位：股）</td>
</tr>
<tr>
<td>amount</td>
<td>int</td>
<td>成交金额（元）</td>
</tr>
<tr>
<td>time</td>
<td>str</td>
<td>当前时间</td>
</tr>
</tbody></table>
接口用法

```

import tushare as ts

#东财数据
df = ts.realtime_list(src='dc')


#sina数据
df = ts.realtime_list(src='sina')

```

### reference/接口文档/实时日线.md

# 实时日线

**文档ID**: 372
**原始链接**: https://tushare.pro/document/2?doc_id=372

---

## 沪深京实时日线

接口：rt_k描述：获取实时日k线行情，支持按股票代码及股票代码通配符一次性提取全部股票实时日k线行情限量：单次最大可提取6000条数据，等同于一次提取全市场积分：本接口是单独开权限的数据，单独申请权限请参考权限列表

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>支持通配符方式，e.g. 6*.SH、301*.SZ、600000.SH</td>
</tr>
</tbody>
</table>
注：ts_code代码一定要带.SH/.SZ/.BJ后缀

输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>name</td>
<td>None</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>昨收价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高价</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低价</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘价（最新价）</td>
</tr>
<tr>
<td>vol</td>
<td>int</td>
<td>Y</td>
<td>成交量（股）</td>
</tr>
<tr>
<td>amount</td>
<td>int</td>
<td>Y</td>
<td>成交金额（元）</td>
</tr>
<tr>
<td>num</td>
<td>int</td>
<td>Y</td>
<td>开盘以来成交笔数</td>
</tr>
<tr>
<td>ask_price1</td>
<td>float</td>
<td>N</td>
<td>委托卖盘（元）</td>
</tr>
<tr>
<td>ask_volume1</td>
<td>int</td>
<td>N</td>
<td>委托卖盘（股）</td>
</tr>
<tr>
<td>bid_price1</td>
<td>float</td>
<td>N</td>
<td>委托买盘（元）</td>
</tr>
<tr>
<td>bid_volume1</td>
<td>int</td>
<td>N</td>
<td>委托买盘（股）</td>
</tr>
<tr>
<td>trade_time</td>
<td>str</td>
<td>N</td>
<td>交易时间</td>
</tr>
</tbody>
</table>
接口示例

```
#获取今日开盘以来所有创业板实时日线和成交笔数
df = pro.rt_k(ts_code='3*.SZ')

#获取今日开盘以来全市场所有股票实时日线和成交笔数（不建议一次提取全市场，可分批提取性能更好）
df = pro.rt_k(ts_code='3*.SZ,6*.SH,0*.SZ,9*.BJ')

#获取当日开盘以来单个股票实时日线和成交笔数
df = pro.rt_k(ts_code='600000.SH,000001.SZ')

```

数据示例

```
        ts_code  name      pre_close   high   open   low  close     vol      amount     num
0    601866.SH  中远海发       2.28   2.28   2.28   2.23   2.24  55845293  125364882  19904
1    601811.SH  新华文轩      15.47  15.59  15.42  15.24  15.46   4169900   64212329  10524
2    601877.SH  正泰电器      22.06  22.10  22.06  21.81  21.89   9816735  215350906  21733
3    601699.SH  潞安环能      11.78  11.77  11.77  11.56  11.61  12121234  140750449  13836
4    601858.SH  中国科传      18.45  18.77  18.56  18.36  18.56   2665300   49383660   7033
..         ...   ...        ...    ...    ...    ...    ...         ...          ...      ...
220  601880.SH  辽港股份       1.50   1.50   1.50   1.46   1.47  79855960  117767408  11820
221  601616.SH  广电电气       4.00   4.05   4.02   3.96   4.03  18984200   75975252  18220
222  601611.SH  中国核建       8.86   8.86   8.86   8.62   8.67  27793715  241360488  24970
223  601218.SH  吉鑫科技       3.00   3.02   2.99   2.96   3.00  10487500   31316964   6327
224  601966.SH  玲珑轮胎      15.31  15.38  15.38  15.18  15.27  11297200  172527086  31828

```

### reference/接口文档/市场游资最全名录.md

# 市场游资最全名录

**文档ID**: 311
**原始链接**: https://tushare.pro/document/2?doc_id=311

---

## 游资名录

接口：hm_list描述：获取游资分类名录信息限量：单次最大1000条数据，目前总量未超过500积分：5000积分可以调取，积分获取办法请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>name</td>
<td>str</td>
<td>N</td>
<td>游资名称</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>游资名称</td>
</tr>
<tr>
<td>desc</td>
<td>str</td>
<td>Y</td>
<td>说明</td>
</tr>
<tr>
<td>orgs</td>
<td>None</td>
<td>Y</td>
<td>关联机构</td>
</tr>
</tbody></table>
接口示例

```
#代码示例
pro = ts.pro_api()

df = pro.hm_list()

```

数据列表

<table>
<thead>
<tr>
<th>名称</th>
<th>说明</th>
<th>关联机构</th>
</tr>
</thead>
<tbody><tr>
<td>龙飞虎</td>
<td>龙飞虎(克拉美书)股灾期间曾为桃县精神领袖，留有颇多名言，可见人品股品。</td>
<td>华泰证券股份有限公司南京六合雄州西路证券营业部</td>
</tr>
<tr>
<td>高送转专家</td>
<td>擅长在高送转个股进行波段操作</td>
<td>财通证券股份有限公司常熟枫林路证券营业部</td>
</tr>
<tr>
<td>高毅邻山</td>
<td>价投大神“茅台03"，真名冯柳。自述曾有9年时间多达93%的年复利回报。眼光犀利独到，风格以中长线为主，碰上短线风口会主动配合炒作迅速推升股价。</td>
<td>国信证券股份有限公司深圳罗湖宝安北路证券营业部</td>
</tr>
<tr>
<td>骑牛</td>
<td>敢于追涨，锁仓，也敢于割肉。</td>
<td>中国银河证券股份有限公司重庆民族路证券营业部</td>
</tr>
<tr>
<td>首板挖掘</td>
<td>善于发掘低位首板或跟风板，市场上活跃的挖掘资金，擅长在题材爆发后挖掘补涨机会，一旦出现高位分歧就会及时离场。</td>
<td>申万宏源证券有限公司北京劲松九区证券营业部、湘财证券股份有限公司武汉友谊大道证券营业部、国都证券股份有限公司北京阜外大街证券营业部、华鑫证券有限责任公司泉州宝洲路证券营业部、华鑫证券有限责任公司江苏分公司、华鑫证券有限责任公司山东分公司、兴业证券股份有限公司厦门分公司、中信证券股份有限公司金华分公司、中信建投证券股份有限公司西安南大街证券营业部、东莞证券股份有限公司深圳后海工业八路证券营业部、东莞证券股份有限公司厦门分公司、东方财富证券股份有限公司江苏分公司、万和证券股份有限公司福建分公司</td>
</tr>
<tr>
<td>飞云江路</td>
<td>知名游资，近来崛起的江浙资金席位，接力操作为主，尤擅点火操作，资金规模适中，但活跃力度较高。</td>
<td>华鑫证券有限责任公司杭州飞云江路证券营业部</td>
</tr>
<tr>
<td>隐秀路</td>
<td>杭州隐秀路，60后，代表作南天信息，深桑达。隐秀路有人称其为散户收割机，也反映出不一样的手法操作，市场理解超于常人，信创概念股个人保守估计浮盈约1亿。操作手法一流，将极限做到极致，喜欢一家独大。</td>
<td>华鑫证券有限责任公司杭州隐秀路证券营业部</td>
</tr>
<tr>
<td>陈小群</td>
<td>活跃于网络论坛的实力游资，擅长趋势龙头，分歧打板介入，理解力尤其优秀。</td>
<td>中国银河证券股份有限公司大连黄河路证券营业部、中国银河证券股份有限公司大连金马路证券营业部</td>
</tr>
<tr>
<td>金田路</td>
<td>交易手法简单粗暴，追龙头，专做高位接力板，敢收敢割，在市场好的时候敢在高位连续加仓，遭遇行情不好的时候割的非常果断，毫不犹豫。</td>
<td>光大证券股份有限公司深圳金田路证券营业部、中天证券股份有限公司深圳分公司、中天证券股份有限公司台州市府大道证券营业部</td>
</tr>
<tr>
<td>量化打板</td>
<td>量化打板，绝大多数操作以首板二板为主，次日不能秒板开盘都会先兑现一半，上板纠错买回部分仓位，不能走强则直接清仓。</td>
<td>华鑫证券有限责任公司上海分公司、华创证券有限责任公司上海第二分公司</td>
</tr>
<tr>
<td>量化基金</td>
<td>20年参与京粮控股首次携假机构入场，凭借机构席位溢价次日获得一字板，到现在量化基金已经是市场上非常活跃的一股力量，内部资金成分复杂，多家机构混杂在其中，但是整体策略同样是起到助涨助跌的作用，会频繁做T。</td>
<td>华泰证券股份有限公司总部、中国国际金融股份有限公司上海黄浦区湖滨路证券营业部、中国国际金融股份有限公司上海分公司、中国中金财富证券有限公司北京宋庄路证券营业部、东北证券股份有限公司绍兴金柯桥大道证券营业部</td>
</tr>
<tr>
<td>赵老哥</td>
<td>以短线点火打板为主，擅长主线题材炒作，主抓龙头股。主要参与市场风口的龙头股接力板，激发市场资金持续接力。盘中操作手法主要以急速暴量扫货封板为主，利用资金优势万手大单排板。</td>
<td>银泰证券有限责任公司上海嘉善路证券营业部、湘财证券股份有限公司上海陆家嘴证券营业部、浙商证券股份有限公司绍兴分公司、浙商证券股份有限公司湖州双子大厦证券营业部、华泰证券股份有限公司浙江分公司、中国银河证券股份有限公司绍兴证券营业部、中国银河证券股份有限公司北京阜成路证券营业部</td>
</tr>
<tr>
<td>西湖国贸</td>
<td>顶级价投型资金，顶级理解力，善于挖掘低位的趋势牛股，波段持股为主。</td>
<td>财信证券股份有限公司杭州西湖国贸中心证券营业部</td>
</tr>
<tr>
<td>葛卫东</td>
<td>葛卫东偏爱科技股，其次是医药股，基本以中、长线投资为主，买入股票后往往会持有几年时间直至股价起飞\r\n</td>
<td>国泰君安证券股份有限公司上海分公司</td>
</tr>
<tr>
<td>著名刺客</td>
<td>活跃于股吧、论坛的小游资，擅长龙头股锁仓。</td>
<td>海通证券股份有限公司北京阜外大街证券营业部、东莞证券股份有限公司北京分公司</td>
</tr>
<tr>
<td>落升(江南神鹰)</td>
<td>落升(江南神鹰)03年的股评红遍网络05年底隐居隐居3年狂赚112倍他的故事网上有详细记载据观察其后自然人名罗申，取的是谐音，大熊市战绩斐然，令人惊叹，游资界早年网红派。</td>
<td>光大证券股份有限公司金华宾虹路证券营业部</td>
</tr>
<tr>
<td>苏州帮</td>
<td>以做短线为主，常见高抛低吸，做T营业部。</td>
<td>海通证券股份有限公司杭州市心北路证券营业部、广发证券股份有限公司苏州东吴北路证券营业部、华泰证券股份有限公司苏州人民路证券营业部、兴业证券股份有限公司上海金陵东路证券营业部、东吴证券股份有限公司苏州西北街证券营业部、东吴证券股份有限公司常州通江中路证券营业部</td>
</tr>
<tr>
<td>苏南帮</td>
<td>短庄游资，资金体量较大且人员众多，席位多为江苏本地席位联动操作，3/4板多为强顶一字板。</td>
<td>长江证券股份有限公司武汉友谊路证券营业部、长江证券股份有限公司南京中山东路证券营业部、申万宏源西部证券有限公司南宁英华路证券营业部、海通证券股份有限公司武汉光谷证券营业部、海通证券股份有限公司南京广州路证券营业部、天风证券股份有限公司深圳福华路证券营业部、天风证券股份有限公司深圳后海证券营业部、国泰君安证券股份有限公司深圳登良路证券营业部、国泰君安证券股份有限公司南京金融城证券营业部、南京证券股份有限公司张家港东环路证券营业部、华泰证券股份有限公司镇江句容华阳北路证券营业部、华泰证券股份有限公司无锡金融一街证券营业部、华泰证券股份有限公司宁波柳汀街证券营业部、华泰证券股份有限公司南宁民族大道证券营业部、华泰证券股份有限公司南京江宁天元东路证券营业部、华泰证券股份有限公司南京庐山路证券营业部、华泰证券股份有限公司南京中华路证券营业部、中国银河证券股份有限公司北京学院南路证券营业部、东莞证券股份有限公司苏州聚茂街路证券营业部、东莞证券股份有限公司福建分公司、东莞证券股份有限公司浙江分公司、东莞证券股份有限公司四川分公司、东海证券股份有限公司南京洪武北路证券营业部、上海证券有限责任公司黄浦区延安东路证券营业部、上海证券有限责任公司南京胜太路证券营业部、上海证券有限责任公司南京溧水致远路证券营业部</td>
</tr>
<tr>
<td>红岭路</td>
<td>联同作战，喜欢运作的强势主力之一，往往在核心个股第一波爆量后吸筹进场，随后维护股价，等待时机启动二波。</td>
<td>平安证券股份有限公司深圳蛇口招商路招商大厦证券营业部、平安证券股份有限公司深圳分公司、华泰证券股份有限公司深圳彩田路证券营业部</td>
</tr>
<tr>
<td>粉葛</td>
<td>擅长趋势热门股，打板交易</td>
<td>东亚前海证券有限责任公司深圳分公司</td>
</tr>
<tr>
<td>章盟主</td>
<td>江浙地区元老级顶级游资之一，90年代5万元入市。现在资金体量百亿，20年20万倍，操作霸气，尤好在权重大票上主升浪上重仓出击。</td>
<td>海通证券股份有限公司上海徐汇区建国西路证券营业部、方正证券股份有限公司杭州延安路证券营业部、国泰君安证券股份有限公司宁波广福街证券营业部、国泰君安证券股份有限公司上海江苏路证券营业部、中信证券股份有限公司杭州延安路证券营业部、中信证券股份有限公司杭州富春路证券营业部</td>
</tr>
<tr>
<td>竞价抢筹</td>
<td>量化交易，尤其擅长分歧回暖日竞价最后时间扫货，有能力制造弱转强分时吸引市场资金流入</td>
<td>中国银河证券股份有限公司北京中关村大街证券营业部</td>
</tr>
<tr>
<td>益田路</td>
<td>顶级情绪资金，对价投亦有独到理解。益田路游资基本上多是以自买自卖的形式出现在龙虎榜上。</td>
<td>华鑫证券有限责任公司深圳益田路证券营业部</td>
</tr>
<tr>
<td>申港广东分</td>
<td>情绪周期先行者,实力彪悍执行力务必坚决</td>
<td>申港证券股份有限公司广东分公司</td>
</tr>
<tr>
<td>瑞鹤仙</td>
<td>2011年入市，在当时的熊市中依然所向披靡，入市3年资金就从数十万达到上亿。以白衣骑士自居，操作风格独来独往。</td>
<td>诚通证券股份有限公司宜昌东山大道证券营业部、中国银河证券股份有限公司宜昌新世纪证券营业部、中信建投证券股份有限公司宜昌解放路证券营业部</td>
</tr>
<tr>
<td>玉兰路</td>
<td>近来崛起的资金席位，接力操作为主，风格激进，擅长龙头股锁仓</td>
<td>东莞证券股份有限公司南京分公司</td>
</tr>
<tr>
<td>独股一剑</td>
<td>网名，独股一剑，天涯论坛最早布道者，影响了一大批后来者，几乎是桃县半数超短手的启蒙老师，最早是天涯直播交割单火起来的。乔帮主便是在07年入市7年之后接触其交割单后顿悟，大开大合，一年过亿的。</td>
<td>华泰证券股份有限公司北京月坛南街证券营业部</td>
</tr>
<tr>
<td>牛散朱彬</td>
<td>朱彬实际控制并使用的账户“朱彬”“朱某宏”和“林某丽”证券账户（以下简称账户组）由朱彬实际控制并使用。其中朱某宏、林某丽是朱彬的父母，账户组内的资金主要为朱彬所有。账户组所使用的交易终端在中泰证券宁波江东北路营业部大户室，与账户组交易资料核对一致，并由朱彬予以确认。</td>
<td>中泰证券股份有限公司宁波江东北路证券营业部</td>
</tr>
<tr>
<td>牛散唐汉若</td>
<td>牛散唐汉若，喜欢巨量出击，创小板玩得不错，但也有乐视网（300104）硬封割肉的时候，敢干敢割死队成员之一，资金量也在10位之上，硬派选手，圈内盛传千股跌停之下7个亿死扛浙富控股。</td>
<td>首创证券股份有限公司北京雍和宫证券营业部、华泰证券股份有限公司北京雍和宫证券营业部</td>
</tr>
<tr>
<td>炒股养家</td>
<td>目前资金量极大，对市场和个股都有很独到的理解力，通道优势较强，常常利用通道使个股一字涨停，隔日高位逐步离场。善于挖掘题材龙头。</td>
<td>浙商证券股份有限公司绍兴解放北路证券营业部、华鑫证券有限责任公司马鞍山分公司、华鑫证券有限责任公司西安南二环证券营业部、华鑫证券有限责任公司珠海海滨南路证券营业部、华鑫证券有限责任公司南昌分公司、华鑫证券有限责任公司北京光华路证券营业部、华鑫证券有限责任公司上海莘庄证券营业部、华鑫证券有限责任公司上海茅台路证券营业部、华鑫证券有限责任公司上海红宝石路证券营业部、华鑫证券有限责任公司上海松江证券营业部、华鑫证券有限责任公司上海宛平南路证券营业部、华创证券有限责任公司上海大连路证券营业部</td>
</tr>
<tr>
<td>炒新一族</td>
<td>市场上专做次新股的几个游资，近期参与了彩讯、锋龙，仙鹤股份的接力，主要是上海的几个席位，分别是上海共和新路、上海武定路、上海澳门路。这几个席位经常联合出动，利用资金优势拉升开板次新，风格也是超短为主，一日游居多。</td>
<td>华泰证券股份有限公司无锡解放西路证券营业部、华泰证券股份有限公司上海静安区广中西路证券营业部、华泰证券股份有限公司上海武定路证券营业部、华泰证券股份有限公司上海普陀区江宁路证券营业部</td>
</tr>
<tr>
<td>湖里大道</td>
<td>厦门一线游资，眼光独到，出手大气</td>
<td>兴业证券股份有限公司厦门湖里大道证券营业部</td>
</tr>
<tr>
<td>湖州劳动路</td>
<td>湖州实力游资，做票以接力居多，风格剽悍，尤好操控，常常与江浙资金联动出没。</td>
<td>华鑫证券有限责任公司湖州劳动路浙北金融中心证券营业部、华鑫证券有限责任公司深圳分公司、华鑫证券有限责任公司南京清凉门大街证券营业部</td>
</tr>
<tr>
<td>温州帮</td>
<td>2016年操作次新股一战成名，手法彪悍，经常连续拉升3个涨停板。操作手法往往多席位联合出动，同时盘踞在数只次新股，建仓迅速，深度控盘，快速对倒拉升。</td>
<td>银泰证券有限责任公司济南大纬二路证券营业部、财信证券股份有限公司上海大连路证券营业部、西南证券股份有限公司温州汤家桥路证券营业部、第一创业证券股份有限公司青岛秦岭路证券营业部、申万宏源证券有限公司温州车站大道证券营业部、申万宏源证券有限公司扬州分公司、平安证券股份有限公司上海常熟路证券营业部、华鑫证券有限责任公司乐清双雁路证券营业部、华泰证券股份有限公司郑州经三路证券营业部、    申万宏源西部证券福州古田路证券营业部</td>
</tr>
<tr>
<td>深股通专用</td>
<td>深港通，是深港股票市场交易互联互通机制的简称，指深圳证券交易所和香港联合交易所有限公司建立技术连接，使内地和香港投资者可以通过当地证券公司或经纪商买卖规定范围内的对方交易所上市的股票。</td>
<td>深股通专用</td>
</tr>
<tr>
<td>深圳帮</td>
<td>深圳营业部做T做的飞起，经常可以看见深圳帮做T，同样活跃还有上海帮、杭州帮，所操作标的彼此之间重合度很高。</td>
<td>财通证券股份有限公司绍兴柯桥区钱清钱门大道证券营业部、恒泰证券股份有限公司深圳梅林路证券营业部、恒泰证券股份有限公司武汉新华路证券营业部、华龙证券股份有限公司深圳民田路证券营业部、华泰证券股份有限公司福州五一北路证券营业部</td>
</tr>
<tr>
<td>涪陵广场路</td>
<td>西南地区，巨型打板游资，资金实力雄厚，出手频率不高，但尤好重仓大手笔出手，风格剽悍，经常单笔近亿，曾在美锦能源、泰禾集团、北斗星通上大手笔出手。</td>
<td>方正证券股份有限公司重庆金开大道证券营业部、中信建投证券股份有限公司重庆涪陵证券营业部</td>
</tr>
<tr>
<td>涅盘重升</td>
<td>90后知名选手，曾有四年百倍战绩</td>
<td>长城证券股份有限公司资阳蜀乡大道证券营业部、上海证券有限责任公司苏州太湖西路证券营业部</td>
</tr>
<tr>
<td>浙江帮</td>
<td>浙江帮的特点是出货的时候下方喜欢挂出非常多的自己的买单，撑住盘面不下跌，再用快速拉升法快速拉高股价，吸引散户追高，用密集的中小单抛货，躲过散户的眼睛，从浙江帮选股的特点来看，他们喜欢选一些低价股，这样会有非常多的买卖单，进出也是非常频繁密集，这样是很容易躲过散户的眼睛的。</td>
<td>西部证券股份有限公司西安高新路证券营业部、申万宏源证券有限公司瑞安罗阳大道证券营业部、浙商证券股份有限公司路桥数码街证券营业部、兴业证券股份有限公司石狮宝岛中路证券营业部、九州证券股份有限公司厦门分公司、万联证券股份有限公司广州番禺清河东路证券营业部</td>
</tr>
<tr>
<td>流沙河</td>
<td>成名于网络论坛，异常活跃的游资席位。专一的打板选手，主做低位板。喜欢做顶板、秒板，快速拉升的分时强势个股。</td>
<td>中信证券股份有限公司北京远大路证券营业部</td>
</tr>
<tr>
<td>沪股通专用</td>
<td>沪港通是指上海证券交易所和香港联合交易所允许两地投资者通过当地证券公司（或经纪商）买卖规定范围内的对方交易所上市的股票，是沪港股票市场交易互联互通机制。</td>
<td>沪股通专用</td>
</tr>
<tr>
<td>毛老板</td>
<td>成都毛老板（现改名塞力斯）对强基本面个股有自己独到的理解，更早之前毛老板是造妖大师金田路，后面转型趋势打法淡出短线市场</td>
<td>申万宏源证券有限公司深圳金田路证券营业部、广发证券股份有限公司上海东方路证券营业部、国泰君安证券股份有限公司北京光华路证券营业部、万和证券股份有限公司成都通盈街证券营业部</td>
</tr>
<tr>
<td>歌神</td>
<td>分时看的准，情绪面把控的很到位。</td>
<td>兴业证券股份有限公司杭州体育场路证券营业部、中国中金财富证券有限公司杭州江河汇证券营业部、中信证券股份有限公司杭州金城路证券营业部</td>
</tr>
<tr>
<td>欢乐海岸</td>
<td>极少涉及首板，一般都是高位板；经常多席位联动，大手笔封单，总额经常上亿；介入后经常锁仓，也不轻易砸盘，往往离场之后尾盘也会拉升进行善后。</td>
<td>第一创业证券股份有限公司深圳福华一路总部证券营业部、招商证券股份有限公司深圳深南大道车公庙证券营业部、广发证券股份有限公司深圳福华一路证券营业部、平安证券股份有限公司深圳金田路证券营业部、国金证券股份有限公司深圳湾一号证券营业部、华泰证券股份有限公司深圳科苑南路华润大厦证券营业部、华泰证券股份有限公司深圳深南大道基金大厦证券营业部、华泰证券股份有限公司深圳分公司、中泰证券股份有限公司深圳科苑南路证券营业部、中泰证券股份有限公司深圳宝源南路证券营业部、中泰证券股份有限公司深圳分公司、中国中金财富证券有限公司深圳宝安兴华路证券营业部、中国中金财富证券有限公司云浮新兴东堤北路证券营业部、中信证券股份有限公司深圳科技园证券营业部、中信证券股份有限公司深圳后海证券营业部、中信证券股份有限公司深圳分公司</td>
</tr>
<tr>
<td>杭州帮</td>
<td>杭州系短线游资，资金量较大，喜欢动用多个营业部同时操作一股，波段操作，整体成功率较高。偏好上市3年以上的老股票，规模上，大盘股与小盘股都是他的最爱，整体分布较为平均。</td>
<td>浙商证券股份有限公司杭州萧山永久路证券营业部、光大证券股份有限公司杭州延安路证券营业部、中国银河证券股份有限公司杭州景芳证券营业部、中国银河证券股份有限公司杭州天城东路证券营业部、中国银河证券股份有限公司杭州凤起路证券营业部、中信证券股份有限公司杭州庆春路证券营业部、中信建投证券股份有限公司杭州庆春路证券营业部</td>
</tr>
<tr>
<td>机构专用</td>
<td>新交易规则规定，机构席位是指基金专用席位、券商自营专用席位、社保专用席位、券商理财专用席位、保险机构专用席位、保险机构租用席位、QFII专用席位等机构投资者买卖证券的专用通道和席位。</td>
<td>机构专用5、机构专用4、机构专用3、机构专用2、机构专用1、机构专用</td>
</tr>
<tr>
<td>方新侠</td>
<td>与赵老哥同期的顶级游资，操作手法大开大合，擅长大成交趋势股。2020年主导了省广集团大二波、未名医药等票。</td>
<td>兴业证券股份有限公司陕西分公司、中信证券股份有限公司西安朱雀大街证券营业部</td>
</tr>
<tr>
<td>新生代</td>
<td>新晋市场主力，擅长低位题材挖掘潜伏及打造板块补涨，通常喜欢提前埋伏底仓。</td>
<td>银泰证券有限责任公司成都顺城大街证券营业部、安信证券股份有限公司广州猎德大道证券营业部、华泰证券股份有限公司上海牡丹江路证券营业部、中国银河证券股份有限公司上海新闸路证券营业部、中信证券(山东)有限责任公司莱州文化东路证券营业部</td>
</tr>
<tr>
<td>敢死队</td>
<td>宁波敢死队主要由4号人物组成,又并称为“超短F4”。1号人物叫徐翔,是敢死队中年纪最轻的一位。2号人物姓吴,大约35岁。两人大约在1999年从其他营业部转到银河证券宁波解放南路营业部,当时资金不过几十万元,4年后,两人账户上的钱都变成了数千万元。3号人物徐海鸥,1975年出生,上大学时就开始炒股,1997年毕业于北京商学院后没找工作,就直接回宁波专职炒股。而马信琪在这三位之前,2002年5月,被临近的天一证券(现为光大证券)解放南路营业部挖走,数位大户亦追随而去。4人并称“超短F4”。敢死队以吃庄家为生,</td>
<td>平安证券股份有限公司深圳深南东路罗湖商务中心证券营业部、中泰证券股份有限公司上海建国中路证券营业部</td>
</tr>
<tr>
<td>撬板王</td>
<td>风格上喜欢撬跌停板，尤其是连续跌停的个股，人称撬板王</td>
<td>兴业证券股份有限公司苏州分公司、兴业证券股份有限公司深圳分公司</td>
</tr>
<tr>
<td>招商深南东</td>
<td>作为国内A股市场游资主力，招商证券深南东路手法相对温和，在选股方面并不热衷于次新股，跟踪上市时间三年以上个股较多，选择热点板块其中的人气个股，但大多为上涨行情还没有启动，或者已进入调整期的个股；其操作套路还是集中优势资金趋势加速，吸引跟盘资金接盘出货。</td>
<td>招商证券股份有限公司深圳深南东路证券营业部</td>
</tr>
<tr>
<td>成都系</td>
<td>超短游资，具备短时间内引导个股价格的能力，风格稳定，以超跌板为主，盘中都是直线拉升涨停，引导资金合力封板。擅长做首板个股并且盘中喜欢直线拉升，次日冲高后爱砸盘，偏爱中小盘个股。</td>
<td>宏信证券有限责任公司成都紫竹北街证券营业部、国融证券股份有限公司青岛分公司、国联证券股份有限公司成都锦城大道证券营业部、国泰君安证券股份有限公司成都天府二街证券营业部、国泰君安证券股份有限公司成都北一环路证券营业部、华泰证券股份有限公司成都天府广场证券营业部、华泰证券股份有限公司德阳长江西路钻石广场证券营业部、中国银河证券股份有限公司成都科华北路证券营业部、中信建投证券股份有限公司成都马家花园证券营业部</td>
</tr>
<tr>
<td>成泉系</td>
<td>做均线多头发散向上的个股并惯提前建仓；涨停板往往不封死，反复打开并再度封板；次日继续涨停概率较低。</td>
<td>华泰证券股份有限公司北京西三环国际财经中心证券营业部、中泰证券股份有限公司北京自贸试验区证券营业部、中国国际金融股份有限公司北京建国门外大街证券营业部、中信证券股份有限公司北京金融大街证券营业部</td>
</tr>
<tr>
<td>思明南路</td>
<td>2022年90后游资，风格多变但选股水平极高，参与的个股大多有基本面支撑。</td>
<td>东莞证券股份有限公司湖北分公司、东亚前海证券有限责任公司上海分公司</td>
</tr>
<tr>
<td>徐留胜</td>
<td>著名牛散、顶级游资徐留胜，曾被证监会处罚罚没1.1亿。通常喜好大手笔出手后波段锁仓</td>
<td>华泰证券股份有限公司深圳益田路荣超商务中心证券营业部</td>
</tr>
<tr>
<td>徐晓</td>
<td>大手笔、低频率、资金实力雄厚、出手胜率极高，有主导热点板块龙头股趋势行情的能力</td>
<td>国元证券股份有限公司上海虹桥路证券营业部</td>
</tr>
<tr>
<td>广东帮</td>
<td>操作手法上习惯用“大阳线——调整数日——大阳线”反复拉升</td>
<td>财通证券股份有限公司温岭中华路证券营业部、申万宏源证券有限公司杭州密渡桥路证券营业部、申万宏源证券有限公司上海黄浦区中华路证券营业部、德邦证券股份有限公司上海岳州路证券营业部、华福证券有限责任公司厦门湖滨南路证券营业部、东方证券股份有限公司上海黄浦区中华路证券营业部</td>
</tr>
<tr>
<td>山东帮</td>
<td>因为当时山东席位为旗舰，故被称为“山东帮”，次新股手法,往往是多席位联合行动,同时盘踞在数只次新股上面,建仓迅速,深度控盘,快速对倒拉升。</td>
<td>方正证券股份有限公司温州小南路证券营业部、广发证券股份有限公司荣成石岛证券营业部、国海证券股份有限公司济宁邹城市太平东路证券营业部、国海证券股份有限公司济南历山路证券营业部、国海证券股份有限公司泰安擂鼓石大街证券营业部、国海证券股份有限公司山东分公司、华泰证券股份有限公司厦门厦禾路证券营业部、中泰证券股份有限公司荣成石岛黄海中路证券营业部、中信证券股份有限公司厦门分公司、中信证券(山东)有限责任公司荣成成山大道证券营业部、东海证券股份有限公司厦门祥福路证券营业部、东方证券股份有限公司厦门仙岳路证券营业部</td>
</tr>
<tr>
<td>屠文斌</td>
<td>屠文斌是叱咤风云的老牌游资，偏好大流通的板块中军，可观察其出手来判断板块地位。</td>
<td>中国银河证券股份有限公司上海杨浦区靖宇东路证券营业部</td>
</tr>
<tr>
<td>小鳄鱼</td>
<td>新生代90后游资，常常活跃在各大论坛社区，手法剽悍，资金体量过亿。在趋势性行情下也能与时俱进，对基本面的理解非常不错，胜率较高。</td>
<td>长江证券股份有限公司上海世纪大道证券营业部、南京证券股份有限公司南京大钟亭证券营业部、中国中金财富证券有限公司南京龙蟠中路证券营业部、东方证券股份有限公司上海浦东新区源深路证券营业部</td>
</tr>
<tr>
<td>小棉袄</td>
<td>价值投机型顶级选手，从钠电池到人工智能。逻辑牛股一个不落</td>
<td>上海证券有限责任公司上海分公司</td>
</tr>
<tr>
<td>宁波解放南</td>
<td>老牌游资席位，江浙宁波敢死队资金，喜好万手倒序单联排打板，冲击制造涨停的股票，买卖市场活跃情绪标</td>
<td>光大证券股份有限公司宁波解放南路证券营业部</td>
</tr>
<tr>
<td>宁波桑田路</td>
<td>宁波知名的游资，资金量超过10亿，操作风格彪悍凌厉，是众多知名游资里面溢价比较高的席位，交易风格多为打板为主，不拘泥于是高位板，还是低位板，可以锁仓做T很久，也可以跑的飞快</td>
<td>国盛证券有限责任公司宁波桑田路证券营业部</td>
</tr>
<tr>
<td>宁波和源路</td>
<td>杀伐果断的短线选手，高位接力敢于重仓，对日内情绪节点有深刻认识，一旦个股预期走弱出货也是毫不拖泥带水。此前常用该席位的短线资金已纷纷退出，但仍有大量通道资金在使用有关席位，主要用于排一字板。</td>
<td>甬兴证券有限公司宁波和源路证券营业部</td>
</tr>
<tr>
<td>境外机构</td>
<td>境外机构是指境外官方、非官方金融机构、金融组织以及投资基金，其通过QFII和RQFII获准投资或港股通等通道投资A股市场。其资金体量大而擅长中长线投资，爱好核心资产投资。</td>
<td>瑞银证券有限责任公司上海花园石桥路证券营业部、海通证券股份有限公司国际部、国泰君安证券股份有限公司总部、北京高华证券有限责任公司北京金融大街证券营业部</td>
</tr>
<tr>
<td>和平路</td>
<td>喜欢重仓出击妖股、龙头股，且喜欢波段操作；擅长趋势交易，打板，半路，低吸</td>
<td>东兴证券股份有限公司晋江和平路证券营业部</td>
</tr>
<tr>
<td>叶庆均</td>
<td>叶庆均席位，这个席位做的股票大都是热门风口股。</td>
<td>中国银河证券股份有限公司宁波大闸南路证券营业部</td>
</tr>
<tr>
<td>古北路</td>
<td>顶级游资，2016年11月份前还默默无闻，随后却异军突起，成为龙虎榜常客，在年初的雄安板块炒作中一战成名，擅长制造板块行情，和其他一线游资联动，敢于锁仓，隐藏身后的游资大佬，孙氏父子、赵老哥分身席位诸多传言，江湖多揣测。</td>
<td>中信证券股份有限公司上海红宝石路证券营业部、中信证券股份有限公司上海牡丹江路证券营业部、中信证券股份有限公司上海凯滨路证券营业部</td>
</tr>
<tr>
<td>华鑫宁波分</td>
<td>1、确定主线热点题材，选择强势个股低吸。2、确定题材龙头，会进行打板，享受龙头溢价。3、锁定市场主线热点，敢于持续锁仓等待其发酵拉抬。4、利用交易通道优势，一字排板上市新股炒作与利好复牌个股。敢于主动引导市场，资金格局较大</td>
<td>华鑫证券有限责任公司宁波分公司</td>
</tr>
<tr>
<td>北京炒家</td>
<td>北京炒家，网传是前字节跳动员工，擅长自媒体运营，听声音年龄应该是80后之间</td>
<td>长城证券股份有限公司绵阳飞云大道证券营业部</td>
</tr>
<tr>
<td>北京帮</td>
<td>有大格局的游资，资金雄厚。</td>
<td>海通证券股份有限公司北京知春路营业部、招商证券股份有限公司北京车公庄西路证券营业部、广发证券股份有限公司潮州潮枫路证券营业部、中国银河证券股份有限公司北京朝阳门北大街证券营业部、万和证券股份有限公司成都蜀汉路证券营业部</td>
</tr>
<tr>
<td>列夫</td>
<td>从市场最整体到情绪整体、板块整体、个股个性、高低位置，主做市场龙头</td>
<td>海通证券股份有限公司绍兴劳动路证券营业部</td>
</tr>
<tr>
<td>作手新一</td>
<td>新生代小游资，资金体量相对较小，但常常活跃在各大社交论坛，知名度相对较高。</td>
<td>国泰君安证券股份有限公司南京太平南路证券营业部、中国中金财富证券有限公司南京中央路证券营业部</td>
</tr>
<tr>
<td>佛山系</td>
<td>能够在短时间内主导个股走势，风格超短，嗅觉敏感。擅长短线，早盘快速拉板，制造日内龙头，一根线拉板，从小资金做起的典范。擅长做一板个股，往往以一日游为主，次日冲高快速获利出局；</td>
<td>长江证券股份有限公司武汉武珞路证券营业部、长江证券股份有限公司惠州金山湖证券营业部、长江证券股份有限公司佛山普澜二路证券营业部、诚通证券股份有限公司佛山南海大道证券营业部、湘财证券股份有限公司佛山星辰路证券营业部、海通证券股份有限公司广州珠江西路证券营业部、方正证券股份有限公司北京安定门外大街证券营业部、国盛证券有限责任公司合肥翠微路证券营业部、国泰君安证券股份有限公司顺德大良证券营业部、华泰证券股份有限公司广州兴民路证券营业部、光大证券股份有限公司佛山绿景路证券营业部、光大证券股份有限公司佛山季华六路证券营业部、东莞证券股份有限公司东莞横沥中山东路证券营业部、    长江证券股份有限公司佛山南海大道证券营业部</td>
</tr>
<tr>
<td>余哥</td>
<td>2022年新晋游资，95后，资金增长速度之快令人咋舌，擅长机构游资合力大妖股，市场理解力顶级。</td>
<td>申港证券股份有限公司浙江分公司、甬兴证券有限公司青岛同安路证券营业部</td>
</tr>
<tr>
<td>交易猿</td>
<td>操作手法，大多都是满仓资金梭哈一只股票，且这只股票前期已经有巨大涨幅，流通盘、成交量巨大的大票，做大票的半路主升浪。\r\n\r\n</td>
<td>华泰证券股份有限公司天津东丽开发区二纬路证券营业部</td>
</tr>
<tr>
<td>乔帮主</td>
<td>一线游资，资金量上亿，风格凶悍，纪律严格，低吸配合打板。</td>
<td>招商证券股份有限公司深圳蛇口工业三路证券营业部</td>
</tr>
<tr>
<td>中信总部</td>
<td>中信证券股份有限公司总部(非营业场所)</td>
<td>中信证券股份有限公司总部(非营业场所)</td>
</tr>
<tr>
<td>上海超短帮</td>
<td>以短线速度建仓吸凑,持股周期在3-5日内,经常协同机构专用席位拉升；资金实力雄厚，通常选取一些有明显的基本面支撑的标的，携手机构席位，以小波段运作为主，整体成功率较高</td>
<td>申万宏源证券有限公司上海闵行区东川路证券营业部、国泰君安证券股份有限公司济宁吴泰闸路证券营业部、国泰君安证券股份有限公司上海新闸路证券营业部、东方证券股份有限公司无锡新生路证券营业部、东方证券股份有限公司上海浦东新区银城中路证券营业部</td>
</tr>
<tr>
<td>上海溧阳路</td>
<td>老牌游资席位，整体席位资金较杂，多路资金并存，但是总体已超短隔夜操作为主，资金实力雄厚，体量较大，具体的操盘手法是喜欢操作龙头股，找到龙头后，反复进出看好的个股。</td>
<td>中信证券股份有限公司上海溧阳路证券营业部</td>
</tr>
<tr>
<td>上塘路</td>
<td>顶级节奏大师，市场上扫板封板率最高的几路资金之一。整体操作以套利为主，稳中求进，纪律严明。上塘对次新的理解非常之深，擅长把握市场情绪，对首板的理解也居市场前列</td>
<td>财通证券股份有限公司杭州上塘路证券营业部</td>
</tr>
<tr>
<td>一瞬流光</td>
<td>擅长龙头战法，分歧买入，跟随趋势，波段买卖</td>
<td>浙商证券股份有限公司海宁水月亭西路证券营业部、中泰证券股份有限公司湖北分公司</td>
</tr>
<tr>
<td>zhouyu1933</td>
<td></td>
<td>长城证券股份有限公司仙桃钱沟路证券营业部</td>
</tr>
<tr>
<td>T王</td>
<td>此类席位每天做T，其乐无穷。</td>
<td>国金证券股份有限公司上海奉贤区金碧路证券营业部、国金证券股份有限公司上海互联网证券分公司、东方财富证券股份有限公司拉萨团结路第二证券营业部、东方财富证券股份有限公司拉萨团结路第一证券营业部、东方财富证券股份有限公司拉萨东环路第二证券营业部、东方财富证券股份有限公司拉萨东环路第一证券营业部、东方财富证券股份有限公司拉萨东城区江苏大道证券营业部、东方财富证券股份有限公司山南香曲东路证券营业部</td>
</tr>
<tr>
<td>N周二</td>
<td>擅长低吸和打板，短线趋势交易</td>
<td>中信证券股份有限公司杭州凤起路证券营业部</td>
</tr>
<tr>
<td>bike770</td>
<td>论坛知名短线选手，小资金做大的典范，曾完成四年一千倍的超级战绩。</td>
<td>国泰君安证券股份有限公司南宁民族大道证券营业部</td>
</tr>
<tr>
<td>Asking</td>
<td></td>
<td>兴业证券股份有限公司福州湖东路证券营业部</td>
</tr>
<tr>
<td>92科比</td>
<td>淘股吧知名选手，理解力惊人，完全理解投机本质，真正为交易而生。低吸、追涨、打板样样精通，是典型的打板高手，根据市场所处阶段切换手法。</td>
<td>兴业证券股份有限公司南京天元东路证券营业部</td>
</tr>
</tbody></table>

### reference/接口文档/广州民间借贷利率.md

# 广州民间借贷利率

**文档ID**: 174
**原始链接**: https://tushare.pro/document/2?doc_id=174

---

## 广州民间借贷利率

接口：gz_index描述：广州民间借贷利率限量：不限量，一次可取全部指标全部历史数据积分：用户需要积攒2000积分可调取，具体请参阅积分获取办法数据来源：广州民间金融街

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>N</td>
<td>日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>Y</td>
<td>日期</td>
</tr>
<tr>
<td>d10_rate</td>
<td>float</td>
<td>Y</td>
<td>小额贷市场平均利率（十天） （单位：%，下同）</td>
</tr>
<tr>
<td>m1_rate</td>
<td>float</td>
<td>Y</td>
<td>小额贷市场平均利率（一月期）</td>
</tr>
<tr>
<td>m3_rate</td>
<td>float</td>
<td>Y</td>
<td>小额贷市场平均利率（三月期）</td>
</tr>
<tr>
<td>m6_rate</td>
<td>float</td>
<td>Y</td>
<td>小额贷市场平均利率（六月期）</td>
</tr>
<tr>
<td>m12_rate</td>
<td>float</td>
<td>Y</td>
<td>小额贷市场平均利率（一年期）</td>
</tr>
<tr>
<td>long_rate</td>
<td>float</td>
<td>Y</td>
<td>小额贷市场平均利率（长期）</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

df = pro.gz_index(start_date='20180101', end_date='20190401')

```

数据样例

```
         date  d10_rate  m1_rate  m3_rate  m6_rate  m12_rate  long_rate
0   20180327     12.00    19.20    19.20    12.77     14.40      12.00
1   20180404     12.00    19.20    19.20    13.27     14.40      12.00
2   20180410     12.00    19.20    19.20    13.35     14.40      12.00
3   20180802     12.00    15.90    15.85    14.35     14.40      15.00
4   20180822     12.00    19.20    19.20    13.35     14.40      12.00
5   20180920     13.00    14.41    13.55    12.03      9.78      11.46
6   20180925     13.00    14.94    13.59    12.24      9.47      11.55
7   20180926     13.00    14.79    13.60    12.29      9.56      11.42
8   20180927     13.00    13.74    13.62    12.26      9.57      11.52
9   20180928     19.00    13.58    13.63    12.41      9.69      11.31
10  20180929     19.05    13.41    13.66    12.42     10.34      10.83
11  20180930     19.05    13.23    13.66    12.44     10.31      10.90
12  20181009     17.41    12.28    13.64    12.58     10.97      11.22
13  20181015     17.20    11.91    13.63    11.61     11.46      11.50
14  20181016     16.55    11.56    13.59    11.64     11.45      11.40
15  20181017     16.55    11.18    13.58    11.63     11.50      11.26
16  20181018     16.55    11.08    13.59    12.45     11.55      11.21
17  20181019     16.55    10.95    13.60    12.44     11.31      11.14
18  20181020     15.71    10.71    13.57    12.44     11.31      11.25
19  20181021     15.71    10.71    13.52    12.46     11.28      11.10
```

### reference/接口文档/开盘竞价成交(当日).md

# 开盘竞价成交（当日）

**文档ID**: 369
**原始链接**: https://tushare.pro/document/2?doc_id=369

---

## 当日集合竞价

接口：stk_auction描述：获取当日个股和ETF的集合竞价成交情况，每天9点25~29分之间可以获取当日的集合竞价成交数据限量：单次最大返回8000行数据，可根据日期或代码循环获取历史积分：本接口是单独开权限的数据，已经开通了股票分钟权限的用户可自动获得本接口权限，单独申请权限请参考权限列表。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（YYYYMMDD格式，下同)</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>数据日期</td>
</tr>
<tr>
<td>vol</td>
<td>int</td>
<td>Y</td>
<td>成交量（股）</td>
</tr>
<tr>
<td>price</td>
<td>int</td>
<td>Y</td>
<td>成交均价（元）</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交金额（元）</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>昨收价（元）</td>
</tr>
<tr>
<td>turnover_rate</td>
<td>float</td>
<td>Y</td>
<td>换手率（%）</td>
</tr>
<tr>
<td>volume_ratio</td>
<td>float</td>
<td>Y</td>
<td>量比</td>
</tr>
<tr>
<td>float_share</td>
<td>float</td>
<td>Y</td>
<td>流通股本（万股）</td>
</tr>
</tbody></table>
接口示例

```

#获取2025年2月18日开盘集合竞价成交情况
df = pro.stk_auction(trade_date='20250218',fields='ts_code, trade_date,vol,price,amount,turnover_rate,volume_ratio')


```

数据示例

```
        ts_code trade_date     vol    price      amount  turnover_rate  volume_ratio
0     600071.SH   20250218    8700   23.240   202188.00       0.003090      0.150628
1     300053.SZ   20250218   53300   13.750   732875.00       0.008388      0.230996
2     159558.SZ   20250218   18700    1.211    22645.70            NaN           NaN
3     600879.SH   20250218  195900    9.190  1800320.00       0.005938      0.373839
4     159707.SZ   20250218  160800    0.628   100982.00            NaN           NaN
...         ...        ...     ...      ...         ...            ...           ...
6507  300616.SZ   20250218  142700   14.370  2050600.00       0.091494      1.184760
6508  836957.BJ   20250218     300   12.310     3693.00       0.000702      0.012952
6509  123039.SZ   20250218      20  119.777     2395.54            NaN           NaN
6510  603655.SH   20250218    1400   23.390    32746.00       0.001321      0.107119
6511  300949.SZ   20250218   25600   41.210  1054980.00       0.042667      0.830128

```

### reference/接口文档/影院日度票房.md

# 影院日度票房

**文档ID**: 116
**原始链接**: https://tushare.pro/document/2?doc_id=116

---

## 影院每日票房

接口：bo_cinema描述：获取每日各影院的票房数据数据历史： 数据从2018年9月开始，更多历史数据正在补充数据权限：用户需要至少500积分才可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>Y</td>
<td>日期(格式:YYYYMMDD)</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>Y</td>
<td>日期</td>
</tr>
<tr>
<td>c_name</td>
<td>str</td>
<td>Y</td>
<td>影院名称</td>
</tr>
<tr>
<td>aud_count</td>
<td>int</td>
<td>Y</td>
<td>观众人数</td>
</tr>
<tr>
<td>att_ratio</td>
<td>float</td>
<td>Y</td>
<td>上座率</td>
</tr>
<tr>
<td>day_amount</td>
<td>float</td>
<td>Y</td>
<td>当日票房</td>
</tr>
<tr>
<td>day_showcount</td>
<td>float</td>
<td>Y</td>
<td>当日场次</td>
</tr>
<tr>
<td>avg_price</td>
<td>float</td>
<td>Y</td>
<td>场均票价（元）</td>
</tr>
<tr>
<td>p_pc</td>
<td>float</td>
<td>Y</td>
<td>场均人次</td>
</tr>
<tr>
<td>rank</td>
<td>int</td>
<td>Y</td>
<td>排名</td>
</tr>
</tbody></table>
接口使用

```
pro = ts.pro_api()
#或者
#pro = ts.pro_api('your token')

df = pro.bo_cinema(date='20181014')
```

数据示例

```
        date        c_name                aud_count  att_ratio  day_amount  \
0   20181014    Jackie Chan北京耀莱        4973      20.70   215721.00   
1   20181014    金逸北京大悦城IMAX店       3160      29.65   197890.50   
2   20181014    广州飞扬影城（正佳分店）   3279      23.30   173564.30   
3   20181014   首都电影院西单店            3412      30.01   167779.68   
4   20181014   北京寰映合生汇店            2554      30.69   161035.50   
5   20181014    金逸北京荟聚IMAX店         2710      18.34   150530.10   
6   20181014    南京新街口国际影城         3685      23.58   144884.50   
7   20181014    武商摩尔国际电影城         4232      23.22   144577.00   
8   20181014    广州飞扬影城               2775      22.38   144180.00   
9   20181014    中影国际影城武汉光谷天河店 4078      37.00   137562.00   
10  20181014   中影国际影城珠海华发2店     3228      34.78   136909.00   
11  20181014    卢米埃北京长楹天街IMAX影城 2197      18.04   132217.00   
12  20181014   中影国际影城北京昌平永旺店  3002      35.76   130213.40   
13  20181014   CGV影城 深圳壹方城店        2423      19.03   130132.00   
14  20181014   北京市金泉港国际影城        2538      16.75   129530.00   
15  20181014    北京UME国际影城双井店      2052      17.98   129479.59   
16  20181014   深圳市百老汇电影中心影城    2515      19.71   128600.00   
17  20181014    广州市百丽宫猎德影院       2007      24.84   125094.00   
18  20181014    郑州奥斯卡熙地港国际影城   3286      27.60   124663.00  
```

### reference/接口文档/指数周线行情.md

# 指数周线行情

**文档ID**: 171
**原始链接**: https://tushare.pro/document/2?doc_id=171

---

## 指数周线行情

接口：index_weekly描述：获取指数周线行情限量：单次最大1000行记录，可分批获取，总量不限制积分：用户需要至少600积分才可以调取，积分越多频次越高，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS指数代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘点位</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘点位</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高点位</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低点位</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>昨日收盘点</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>Y</td>
<td>涨跌点位</td>
</tr>
<tr>
<td>pct_chg</td>
<td>float</td>
<td>Y</td>
<td>涨跌幅</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>成交量（手）</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交额（千元）</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

df = pro.index_weekly(ts_code='000001.SH', start_date='20180101', end_date='20190329', fields='ts_code,trade_date,open,high,low,close,vol,amount')

```

或者

```

df = pro.index_weekly(trade_date='20190329', fields='ts_code,trade_date,open,high,low,close,vol,amount')

```

数据样例

```
      ts_code  trade_date     close       open       high        low  \
0   000001.SH   20190329  3090.7580  3058.8016  3093.0329  2987.7717   
1   000001.SH   20190322  3104.1487  3027.8012  3125.0192  3009.5071   
2   000001.SH   20190315  3021.7512  2969.0802  3093.3913  2963.5834   
3   000001.SH   20190308  2969.8614  3015.9427  3129.9395  2969.5815   
4   000001.SH   20190301  2994.0050  2838.3896  2997.4882  2838.3896   
5   000001.SH   20190222  2804.2262  2699.8171  2804.2262  2699.8171   
6   000001.SH   20190215  2682.3850  2613.1742  2729.4550  2613.1742   
7   000001.SH   20190201  2618.2323  2615.7118  2630.3183  2559.9820   
8   000001.SH   20190125  2601.7234  2599.0575  2618.9801  2569.7004   
9   000001.SH   20190118  2596.0056  2553.3284  2598.8836  2532.4333   
10  000001.SH   20190111  2553.8313  2528.6987  2574.4079  2515.5083   
11  000001.SH   20190104  2514.8682  2497.8805  2515.3160  2440.9066   
12  000001.SH   20181228  2493.8962  2506.7372  2532.0022  2462.8448   
13  000001.SH   20181221  2516.2506  2587.2632  2599.1479  2498.6937   
14  000001.SH   20181214  2593.7407  2589.1940  2645.8367  2576.2424   
15  000001.SH   20181207  2605.8876  2647.1319  2666.0784  2599.2775   
16  000001.SH   20181130  2588.1875  2580.8424  2617.5479  2555.3223   
17  000001.SH   20181123  2579.4831  2681.8988  2703.5116  2577.3511   
18  000001.SH   20181116  2679.1097  2593.2004  2695.5689  2590.2106  

             vol        amount  
0   1.688357e+11  1.688151e+12  
1   1.886363e+11  1.861600e+12  
2   2.104949e+11  2.043644e+12  
3   2.666471e+11  2.400174e+12  
4   2.265186e+11  1.976327e+12  
5   1.394586e+11  1.194304e+12  
6   9.758357e+10  8.413281e+11  
7   7.093562e+10  5.928545e+11  
8   7.608258e+10  6.350025e+11  
9   8.076279e+10  6.593113e+11  
10  8.366105e+10  6.847728e+11  
11  4.032072e+10  3.438140e+11  
12  6.014621e+10  5.129771e+11  
13  5.782961e+10  5.008462e+11  
14  6.147029e+10  5.296716e+11  
15  7.806582e+10  6.925260e+11  
16  7.004342e+10  5.716554e+11  
17  9.709342e+10  8.023547e+11  
18  1.112811e+11  8.857952e+11 

```

### reference/接口文档/指数基本信息.md

# 指数基本信息

**文档ID**: 94
**原始链接**: https://tushare.pro/document/2?doc_id=94

---

## 指数基本信息

接口：index_basic，可以通过数据工具调试和查看数据。描述：获取指数基础信息。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>指数代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>N</td>
<td>指数简称</td>
</tr>
<tr>
<td>market</td>
<td>str</td>
<td>N</td>
<td>交易所或服务商(默认SSE)</td>
</tr>
<tr>
<td>publisher</td>
<td>str</td>
<td>N</td>
<td>发布商</td>
</tr>
<tr>
<td>category</td>
<td>str</td>
<td>N</td>
<td>指数类别</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>TS代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>简称</td>
</tr>
<tr>
<td>fullname</td>
<td>str</td>
<td>指数全称</td>
</tr>
<tr>
<td>market</td>
<td>str</td>
<td>市场</td>
</tr>
<tr>
<td>publisher</td>
<td>str</td>
<td>发布方</td>
</tr>
<tr>
<td>index_type</td>
<td>str</td>
<td>指数风格</td>
</tr>
<tr>
<td>category</td>
<td>str</td>
<td>指数类别</td>
</tr>
<tr>
<td>base_date</td>
<td>str</td>
<td>基期</td>
</tr>
<tr>
<td>base_point</td>
<td>float</td>
<td>基点</td>
</tr>
<tr>
<td>list_date</td>
<td>str</td>
<td>发布日期</td>
</tr>
<tr>
<td>weight_rule</td>
<td>str</td>
<td>加权方式</td>
</tr>
<tr>
<td>desc</td>
<td>str</td>
<td>描述</td>
</tr>
<tr>
<td>exp_date</td>
<td>str</td>
<td>终止日期</td>
</tr>
</tbody></table>
市场说明(market)

<table>
<thead>
<tr>
<th>市场代码</th>
<th>说明</th>
</tr>
</thead>
<tbody><tr>
<td>MSCI</td>
<td>MSCI指数</td>
</tr>
<tr>
<td>CSI</td>
<td>中证指数</td>
</tr>
<tr>
<td>SSE</td>
<td>上交所指数</td>
</tr>
<tr>
<td>SZSE</td>
<td>深交所指数</td>
</tr>
<tr>
<td>CICC</td>
<td>中金指数</td>
</tr>
<tr>
<td>SW</td>
<td>申万指数</td>
</tr>
<tr>
<td>OTH</td>
<td>其他指数</td>
</tr>
</tbody></table>
指数列表

- 主题指数

- 规模指数

- 策略指数

- 风格指数

- 综合指数

- 成长指数

- 价值指数

- 有色指数

- 化工指数

- 能源指数

- 其他指数

- 外汇指数

- 基金指数

- 商品指数

- 债券指数

- 行业指数

- 贵金属指数

- 农副产品指数

- 软商品指数

- 油脂油料指数

- 非金属建材指数

- 煤焦钢矿指数

- 谷物指数


接口使用

```

pro = ts.pro_api()

df = pro.index_basic(market='SW')

```

数据样例

```
       ts_code    name              market     publisher   category     base_date  base_point  \
5    801010.SI    农林牧渔             SW      申万   一级行业指数  19991230      1000.0   
6    801011.SI    林业Ⅱ               SW     申万  二级行业指数  19991230      1000.0   
7    801012.SI    农产品加工           SW      申万   二级行业指数  19991230      1000.0   
8    801013.SI    农业综合Ⅱ           SW      申万  二级行业指数  19991230      1000.0   
9    801014.SI    饲料Ⅱ               SW     申万  二级行业指数  19991230      1000.0   
10   801015.SI    渔业                 SW      申万   二级行业指数  19991230      1000.0   
11   801016.SI    种植业               SW      申万   二级行业指数  19991230      1000.0   
12   801017.SI    畜禽养殖Ⅱ           SW      申万  二级行业指数  20111010      1000.0   
13   801018.SI    动物保健Ⅱ           SW      申万研  二级行业指数  19991230      1000.0   
14   801020.SI    采掘                 SW      申万   一级行业指数  19991230      1000.0   
15   801021.SI    煤炭开采Ⅱ           SW      申万  二级行业指数  19991230      1000.0   
16   801022.SI    其他采掘Ⅱ           SW      申万  二级行业指数  19991230      1000.0   
17   801023.SI    石油开采Ⅱ           SW      申万  二级行业指数  19991230      1000.0   
18   801024.SI    采掘服务Ⅱ           SW      申万  二级行业指数  19991230      1000.0
```

### reference/接口文档/指数实时日线.md

# 指数实时日线

**文档ID**: 403
**原始链接**: https://tushare.pro/document/2?doc_id=403

---

接口：rt_idx_k描述：获取交易所指数实时日线行情，支持按代码或代码通配符一次性提取全部交易所指数实时日k线行情积分：本接口是单独开权限的数据，单独申请权限请参考权限列表

### 输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>指数代码，支持通配符方式，e.g. 0*.SH、3*.SZ、000001.SH</td>
</tr>
</tbody>
</table>
### 输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>指数代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>指数名称</td>
</tr>
<tr>
<td>trade_time</td>
<td>str</td>
<td>Y</td>
<td>交易时间</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>现价</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>昨收</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高价</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低价</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>成交量</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交金额（元）</td>
</tr>
</tbody>
</table>
### 代码示例

```
#获取单个指数实时行情
df = pro.rt_idx_k(ts_code='000001.SH')

#获取多个指数实时行情,以上证综指和深证A指为例
df = pro.rt_idx_k(ts_code='000001.SH,399107.SZ')

#获取上交所所有指数实时行情，同时指定输出字段
df = pro.rt_idx_k(ts_code='0*.SH', fields='ts_code,name,close,vol')

```

### 数据结果

```
       ts_code    name       close           vol
0    000851.SH  百发100   19517.5514  2.035695e+07
1    000934.SH    中证金融   6203.0781  6.711314e+07
2    000010.SH  上证180    9773.2466  1.135439e+08
3    000065.SH    上证龙头   3527.1942  5.541939e+07
4    000033.SH    上证材料   3232.1719  2.889464e+07
..         ...     ...         ...           ...
195  000888.SH    上证收益   4420.1632  4.787276e+08
196  000011.SH    基金指数   7103.0192  1.107185e+09
197  000008.SH    综合指数   3668.1847  1.011677e+08
198  000075.SH    医药等权   7170.0801  4.000854e+06
199  000029.SH  180价值    4396.8748  5.572026e+07

```

### reference/接口文档/指数成分和权重.md

# 指数成分和权重

**文档ID**: 96
**原始链接**: https://tushare.pro/document/2?doc_id=96

---

## 指数成分和权重

接口：index_weight描述：获取各类指数成分和权重，月度数据，建议输入参数里开始日期和结束日分别输入当月第一天和最后一天的日期。来源：指数公司网站公开数据积分：用户需要至少2000积分才可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>index_code</td>
<td>str</td>
<td>Y</td>
<td>指数代码，来源<a href="https://tushare.pro/document/2?doc_id=94">指数基础信息接口</a></td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（格式YYYYMMDD，下同）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>None</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>index_code</td>
<td>str</td>
<td>指数代码</td>
</tr>
<tr>
<td>con_code</td>
<td>str</td>
<td>成分代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>交易日期</td>
</tr>
<tr>
<td>weight</td>
<td>float</td>
<td>权重</td>
</tr>
</tbody></table>
接口调用

```

pro = ts.pro_api()

#提取沪深300指数2018年9月成分和权重
df = pro.index_weight(index_code='399300.SZ', start_date='20180901', end_date='20180930')

```

数据样例

```
    index_code   con_code trade_date  weight
0    399300.SZ  000001.SZ   20180903  0.8656
1    399300.SZ  000002.SZ   20180903  1.1330
2    399300.SZ  000060.SZ   20180903  0.1125
3    399300.SZ  000063.SZ   20180903  0.4273
4    399300.SZ  000069.SZ   20180903  0.2010
5    399300.SZ  000157.SZ   20180903  0.1699
6    399300.SZ  000402.SZ   20180903  0.0816
7    399300.SZ  000413.SZ   20180903  0.2023
8    399300.SZ  000415.SZ   20180903  0.0648
9    399300.SZ  000423.SZ   20180903  0.2100
10   399300.SZ  000425.SZ   20180903  0.1884

```

### reference/接口文档/指数技术面因子(专业版).md

# 指数技术面因子(专业版)

**文档ID**: 358
**原始链接**: https://tushare.pro/document/2?doc_id=358

---

## 指数技术因子(专业版)

接口：idx_factor_pro描述：获取指数每日技术面因子数据，用于跟踪指数当前走势情况，数据由Tushare社区自产，覆盖全历史；输出参数_bfq表示不复权描述中说明了因子的默认传参，如需要特殊参数或者更多因子可以联系管理员评估，指数包括大盘指数 申万行业指数 中信指数限量：单次最大8000积分：5000积分每分钟可以请求30次，8000积分以上每分钟500次

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>指数代码(大盘指数 申万指数 中信指数)</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>指数代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低价</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘价</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>昨收价</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>Y</td>
<td>涨跌额</td>
</tr>
<tr>
<td>pct_change</td>
<td>float</td>
<td>Y</td>
<td>涨跌幅 （未复权，如果是复权请用 通用行情接口 ）</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>成交量 （手）</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交额 （千元）</td>
</tr>
<tr>
<td>asi_bfq</td>
<td>float</td>
<td>Y</td>
<td>振动升降指标-OPEN, CLOSE, HIGH, LOW, M1=26, M2=10</td>
</tr>
<tr>
<td>asit_bfq</td>
<td>float</td>
<td>Y</td>
<td>振动升降指标-OPEN, CLOSE, HIGH, LOW, M1=26, M2=10</td>
</tr>
<tr>
<td>atr_bfq</td>
<td>float</td>
<td>Y</td>
<td>真实波动N日平均值-CLOSE, HIGH, LOW, N=20</td>
</tr>
<tr>
<td>bbi_bfq</td>
<td>float</td>
<td>Y</td>
<td>BBI多空指标-CLOSE, M1=3, M2=6, M3=12, M4=20</td>
</tr>
<tr>
<td>bias1_bfq</td>
<td>float</td>
<td>Y</td>
<td>BIAS乖离率-CLOSE, L1=6, L2=12, L3=24</td>
</tr>
<tr>
<td>bias2_bfq</td>
<td>float</td>
<td>Y</td>
<td>BIAS乖离率-CLOSE, L1=6, L2=12, L3=24</td>
</tr>
<tr>
<td>bias3_bfq</td>
<td>float</td>
<td>Y</td>
<td>BIAS乖离率-CLOSE, L1=6, L2=12, L3=24</td>
</tr>
<tr>
<td>boll_lower_bfq</td>
<td>float</td>
<td>Y</td>
<td>BOLL指标，布林带-CLOSE, N=20, P=2</td>
</tr>
<tr>
<td>boll_mid_bfq</td>
<td>float</td>
<td>Y</td>
<td>BOLL指标，布林带-CLOSE, N=20, P=2</td>
</tr>
<tr>
<td>boll_upper_bfq</td>
<td>float</td>
<td>Y</td>
<td>BOLL指标，布林带-CLOSE, N=20, P=2</td>
</tr>
<tr>
<td>brar_ar_bfq</td>
<td>float</td>
<td>Y</td>
<td>BRAR情绪指标-OPEN, CLOSE, HIGH, LOW, M1=26</td>
</tr>
<tr>
<td>brar_br_bfq</td>
<td>float</td>
<td>Y</td>
<td>BRAR情绪指标-OPEN, CLOSE, HIGH, LOW, M1=26</td>
</tr>
<tr>
<td>cci_bfq</td>
<td>float</td>
<td>Y</td>
<td>顺势指标又叫CCI指标-CLOSE, HIGH, LOW, N=14</td>
</tr>
<tr>
<td>cr_bfq</td>
<td>float</td>
<td>Y</td>
<td>CR价格动量指标-CLOSE, HIGH, LOW, N=20</td>
</tr>
<tr>
<td>dfma_dif_bfq</td>
<td>float</td>
<td>Y</td>
<td>平行线差指标-CLOSE, N1=10, N2=50, M=10</td>
</tr>
<tr>
<td>dfma_difma_bfq</td>
<td>float</td>
<td>Y</td>
<td>平行线差指标-CLOSE, N1=10, N2=50, M=10</td>
</tr>
<tr>
<td>dmi_adx_bfq</td>
<td>float</td>
<td>Y</td>
<td>动向指标-CLOSE, HIGH, LOW, M1=14, M2=6</td>
</tr>
<tr>
<td>dmi_adxr_bfq</td>
<td>float</td>
<td>Y</td>
<td>动向指标-CLOSE, HIGH, LOW, M1=14, M2=6</td>
</tr>
<tr>
<td>dmi_mdi_bfq</td>
<td>float</td>
<td>Y</td>
<td>动向指标-CLOSE, HIGH, LOW, M1=14, M2=6</td>
</tr>
<tr>
<td>dmi_pdi_bfq</td>
<td>float</td>
<td>Y</td>
<td>动向指标-CLOSE, HIGH, LOW, M1=14, M2=6</td>
</tr>
<tr>
<td>downdays</td>
<td>float</td>
<td>Y</td>
<td>连跌天数</td>
</tr>
<tr>
<td>updays</td>
<td>float</td>
<td>Y</td>
<td>连涨天数</td>
</tr>
<tr>
<td>dpo_bfq</td>
<td>float</td>
<td>Y</td>
<td>区间震荡线-CLOSE, M1=20, M2=10, M3=6</td>
</tr>
<tr>
<td>madpo_bfq</td>
<td>float</td>
<td>Y</td>
<td>区间震荡线-CLOSE, M1=20, M2=10, M3=6</td>
</tr>
<tr>
<td>ema_bfq_10</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=10</td>
</tr>
<tr>
<td>ema_bfq_20</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=20</td>
</tr>
<tr>
<td>ema_bfq_250</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=250</td>
</tr>
<tr>
<td>ema_bfq_30</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=30</td>
</tr>
<tr>
<td>ema_bfq_5</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=5</td>
</tr>
<tr>
<td>ema_bfq_60</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=60</td>
</tr>
<tr>
<td>ema_bfq_90</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=90</td>
</tr>
<tr>
<td>emv_bfq</td>
<td>float</td>
<td>Y</td>
<td>简易波动指标-HIGH, LOW, VOL, N=14, M=9</td>
</tr>
<tr>
<td>maemv_bfq</td>
<td>float</td>
<td>Y</td>
<td>简易波动指标-HIGH, LOW, VOL, N=14, M=9</td>
</tr>
<tr>
<td>expma_12_bfq</td>
<td>float</td>
<td>Y</td>
<td>EMA指数平均数指标-CLOSE, N1=12, N2=50</td>
</tr>
<tr>
<td>expma_50_bfq</td>
<td>float</td>
<td>Y</td>
<td>EMA指数平均数指标-CLOSE, N1=12, N2=50</td>
</tr>
<tr>
<td>kdj_bfq</td>
<td>float</td>
<td>Y</td>
<td>KDJ指标-CLOSE, HIGH, LOW, N=9, M1=3, M2=3</td>
</tr>
<tr>
<td>kdj_d_bfq</td>
<td>float</td>
<td>Y</td>
<td>KDJ指标-CLOSE, HIGH, LOW, N=9, M1=3, M2=3</td>
</tr>
<tr>
<td>kdj_k_bfq</td>
<td>float</td>
<td>Y</td>
<td>KDJ指标-CLOSE, HIGH, LOW, N=9, M1=3, M2=3</td>
</tr>
<tr>
<td>ktn_down_bfq</td>
<td>float</td>
<td>Y</td>
<td>肯特纳交易通道, N选20日，ATR选10日-CLOSE, HIGH, LOW, N=20, M=10</td>
</tr>
<tr>
<td>ktn_mid_bfq</td>
<td>float</td>
<td>Y</td>
<td>肯特纳交易通道, N选20日，ATR选10日-CLOSE, HIGH, LOW, N=20, M=10</td>
</tr>
<tr>
<td>ktn_upper_bfq</td>
<td>float</td>
<td>Y</td>
<td>肯特纳交易通道, N选20日，ATR选10日-CLOSE, HIGH, LOW, N=20, M=10</td>
</tr>
<tr>
<td>lowdays</td>
<td>float</td>
<td>Y</td>
<td>LOWRANGE(LOW)表示当前最低价是近多少周期内最低价的最小值</td>
</tr>
<tr>
<td>topdays</td>
<td>float</td>
<td>Y</td>
<td>TOPRANGE(HIGH)表示当前最高价是近多少周期内最高价的最大值</td>
</tr>
<tr>
<td>ma_bfq_10</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=10</td>
</tr>
<tr>
<td>ma_bfq_20</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=20</td>
</tr>
<tr>
<td>ma_bfq_250</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=250</td>
</tr>
<tr>
<td>ma_bfq_30</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=30</td>
</tr>
<tr>
<td>ma_bfq_5</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=5</td>
</tr>
<tr>
<td>ma_bfq_60</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=60</td>
</tr>
<tr>
<td>ma_bfq_90</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=90</td>
</tr>
<tr>
<td>macd_bfq</td>
<td>float</td>
<td>Y</td>
<td>MACD指标-CLOSE, SHORT=12, LONG=26, M=9</td>
</tr>
<tr>
<td>macd_dea_bfq</td>
<td>float</td>
<td>Y</td>
<td>MACD指标-CLOSE, SHORT=12, LONG=26, M=9</td>
</tr>
<tr>
<td>macd_dif_bfq</td>
<td>float</td>
<td>Y</td>
<td>MACD指标-CLOSE, SHORT=12, LONG=26, M=9</td>
</tr>
<tr>
<td>mass_bfq</td>
<td>float</td>
<td>Y</td>
<td>梅斯线-HIGH, LOW, N1=9, N2=25, M=6</td>
</tr>
<tr>
<td>ma_mass_bfq</td>
<td>float</td>
<td>Y</td>
<td>梅斯线-HIGH, LOW, N1=9, N2=25, M=6</td>
</tr>
<tr>
<td>mfi_bfq</td>
<td>float</td>
<td>Y</td>
<td>MFI指标是成交量的RSI指标-CLOSE, HIGH, LOW, VOL, N=14</td>
</tr>
<tr>
<td>mtm_bfq</td>
<td>float</td>
<td>Y</td>
<td>动量指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>mtmma_bfq</td>
<td>float</td>
<td>Y</td>
<td>动量指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>obv_bfq</td>
<td>float</td>
<td>Y</td>
<td>能量潮指标-CLOSE, VOL</td>
</tr>
<tr>
<td>psy_bfq</td>
<td>float</td>
<td>Y</td>
<td>投资者对股市涨跌产生心理波动的情绪指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>psyma_bfq</td>
<td>float</td>
<td>Y</td>
<td>投资者对股市涨跌产生心理波动的情绪指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>roc_bfq</td>
<td>float</td>
<td>Y</td>
<td>变动率指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>maroc_bfq</td>
<td>float</td>
<td>Y</td>
<td>变动率指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>rsi_bfq_12</td>
<td>float</td>
<td>Y</td>
<td>RSI指标-CLOSE, N=12</td>
</tr>
<tr>
<td>rsi_bfq_24</td>
<td>float</td>
<td>Y</td>
<td>RSI指标-CLOSE, N=24</td>
</tr>
<tr>
<td>rsi_bfq_6</td>
<td>float</td>
<td>Y</td>
<td>RSI指标-CLOSE, N=6</td>
</tr>
<tr>
<td>taq_down_bfq</td>
<td>float</td>
<td>Y</td>
<td>唐安奇通道(海龟)交易指标-HIGH, LOW, 20</td>
</tr>
<tr>
<td>taq_mid_bfq</td>
<td>float</td>
<td>Y</td>
<td>唐安奇通道(海龟)交易指标-HIGH, LOW, 20</td>
</tr>
<tr>
<td>taq_up_bfq</td>
<td>float</td>
<td>Y</td>
<td>唐安奇通道(海龟)交易指标-HIGH, LOW, 20</td>
</tr>
<tr>
<td>trix_bfq</td>
<td>float</td>
<td>Y</td>
<td>三重指数平滑平均线-CLOSE, M1=12, M2=20</td>
</tr>
<tr>
<td>trma_bfq</td>
<td>float</td>
<td>Y</td>
<td>三重指数平滑平均线-CLOSE, M1=12, M2=20</td>
</tr>
<tr>
<td>vr_bfq</td>
<td>float</td>
<td>Y</td>
<td>VR容量比率-CLOSE, VOL, M1=26</td>
</tr>
<tr>
<td>wr_bfq</td>
<td>float</td>
<td>Y</td>
<td>W&amp;R 威廉指标-CLOSE, HIGH, LOW, N=10, N1=6</td>
</tr>
<tr>
<td>wr1_bfq</td>
<td>float</td>
<td>Y</td>
<td>W&amp;R 威廉指标-CLOSE, HIGH, LOW, N=10, N1=6</td>
</tr>
<tr>
<td>xsii_td1_bfq</td>
<td>float</td>
<td>Y</td>
<td>薛斯通道II-CLOSE, HIGH, LOW, N=102, M=7</td>
</tr>
<tr>
<td>xsii_td2_bfq</td>
<td>float</td>
<td>Y</td>
<td>薛斯通道II-CLOSE, HIGH, LOW, N=102, M=7</td>
</tr>
<tr>
<td>xsii_td3_bfq</td>
<td>float</td>
<td>Y</td>
<td>薛斯通道II-CLOSE, HIGH, LOW, N=102, M=7</td>
</tr>
<tr>
<td>xsii_td4_bfq</td>
<td>float</td>
<td>Y</td>
<td>薛斯通道II-CLOSE, HIGH, LOW, N=102, M=7</td>
</tr>
</tbody></table>

### reference/接口文档/指数日线行情.md

# 指数日线行情

**文档ID**: 95
**原始链接**: https://tushare.pro/document/2?doc_id=95

---

## 指数日线行情

接口：index_daily，可以通过数据工具调试和查看数据。描述：获取指数每日行情，还可以通过bar接口获取。由于服务器压力，目前规则是单次调取最多取8000行记录，可以设置start和end日期补全。指数行情也可以通过通用行情接口获取数据．权限：用户累积2000积分可调取，5000积分以上频次相对较高。本接口不包括申万行情数据，申万等行业指数行情需5000积分以上，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>指数代码，来源<a href="https://tushare.pro/document/2?doc_id=94">指数基础信息接口</a></td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期 （日期格式：YYYYMMDD，下同）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>TS指数代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>交易日</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>收盘点位</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>开盘点位</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>最高点位</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>最低点位</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>昨日收盘点</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>涨跌点</td>
</tr>
<tr>
<td>pct_chg</td>
<td>float</td>
<td>涨跌幅（%）</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>成交量（手）</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>成交额（千元）</td>
</tr>
</tbody></table>
接口使用

```

pro = ts.pro_api()

df = pro.index_daily(ts_code='399300.SZ')

#或者按日期取

df = pro.index_daily(ts_code='399300.SZ', start_date='20180101', end_date='20181010')

```

数据样例

```
        ts_code trade_date      close       open       high        low  \
0     399300.SZ   20180903  3321.8248  3320.6898  3325.6070  3291.7842   
1     399300.SZ   20180831  3334.5036  3333.3801  3356.5757  3310.8726   
2     399300.SZ   20180830  3351.0942  3385.8052  3402.5626  3349.4688   
3     399300.SZ   20180829  3386.5736  3393.0527  3398.7139  3377.1231   
4     399300.SZ   20180828  3400.1705  3408.1502  3416.5929  3388.8143   
5     399300.SZ   20180827  3406.5735  3339.3894  3406.5735  3339.2646   
6     399300.SZ   20180824  3325.3347  3308.4778  3353.0445  3291.8654   
7     399300.SZ   20180823  3320.0257  3308.4589  3336.1123  3285.8141   
8     399300.SZ   20180822  3307.9545  3328.9693  3328.9693  3299.3938   
9     399300.SZ   20180821  3326.6489  3271.8402  3331.7077  3270.0302   
10    399300.SZ   20180820  3267.2498  3238.2150  3267.2498  3209.0115   
11    399300.SZ   20180817  3229.6198  3305.8954  3311.5729  3224.0999   
12    399300.SZ   20180816  3276.7276  3251.8556  3315.2031  3231.5561   
13    399300.SZ   20180815  3291.9760  3371.9590  3372.1369  3288.7088   
14    399300.SZ   20180814  3372.9137  3386.4832  3391.7290  3356.6142   
15    399300.SZ   20180813  3390.3441  3369.9812  3396.1883  3336.6956   
16    399300.SZ   20180810  3405.0191  3398.4139  3424.0411  3380.5731

```

### reference/接口文档/指数月线行情.md

# 指数月线行情

**文档ID**: 172
**原始链接**: https://tushare.pro/document/2?doc_id=172

---

## 指数月线行情

接口：index_monthly描述：获取指数月线行情,每月更新一次限量：单次最大1000行记录,可多次获取,总量不限制积分：用户需要至少600积分才可以调取，积分越多频次越高，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS指数代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘点位</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘点位</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高点位</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低点位</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>昨日收盘点</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>Y</td>
<td>涨跌点位</td>
</tr>
<tr>
<td>pct_chg</td>
<td>float</td>
<td>Y</td>
<td>涨跌幅</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>成交量（手）</td>
<td></td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>成交额（千元）</td>
<td></td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

df = pro.index_monthly(ts_code='000001.SH', start_date='20180101', end_date='20190330', fields='ts_code,trade_date,open,high,low,close,vol,amount')

```

或者

```

df = pro.index_monthly(trade_date='20190329', fields='ts_code,trade_date,open,high,low,close,vol,amount')

```

数据样例

```
      ts_code  trade_date     close      open      high       low  \
0   000001.SH   20190329  3090.758  2954.402  3129.940  2930.835   
1   000001.SH   20190228  2940.954  2597.778  2997.488  2590.554   
2   000001.SH   20190131  2584.572  2497.881  2630.318  2440.907   
3   000001.SH   20181228  2493.896  2647.132  2666.078  2462.845   
4   000001.SH   20181130  2588.188  2617.033  2703.512  2555.322   
5   000001.SH   20181031  2602.783  2768.208  2771.938  2449.197   
6   000001.SH   20180928  2821.350  2716.404  2827.341  2644.296   
7   000001.SH   20180831  2725.250  2882.506  2897.400  2653.112   
8   000001.SH   20180731  2876.401  2841.580  2915.297  2691.021   
9   000001.SH   20180629  2847.418  3084.754  3128.715  2782.381   
10  000001.SH   20180531  3095.474  3087.409  3219.740  3041.000   
11  000001.SH   20180427  3082.232  3169.779  3220.845  3041.625   
12  000001.SH   20180330  3168.897  3235.089  3333.875  3091.458   
13  000001.SH   20180228  3259.408  3478.670  3495.093  3062.743   
14  000001.SH   20180131  3480.833  3314.031  3587.032  3314.031   

             vol        amount  
0   8.691925e+11  8.300906e+12  
1   4.421808e+11  3.816145e+12  
2   3.385641e+11  2.804232e+12  
3   2.575119e+11  2.236021e+12  
4   4.052823e+11  3.352502e+12  
5   2.740242e+11  2.449081e+12  
6   2.148359e+11  2.152910e+12  
7   2.821389e+11  2.872973e+12  
8   3.049095e+11  3.259243e+12  
9   2.623979e+11  3.100450e+12  
10  2.979289e+11  3.810441e+12  
11  2.698985e+11  3.372116e+12  
12  3.704084e+11  4.396937e+12  
13  2.888959e+11  3.262255e+12  
14  4.797771e+11  5.772056e+12  

```

### reference/接口文档/数据索引.md

# 数据索引

**文档ID**: 209
**原始链接**: https://tushare.pro/document/2?doc_id=209

---

## Tushare数据索引

股票基础

分钟行情日线行情周线行情月线行情复权行情复权因子每日涨跌停价格每日涨跌停统计停复牌交易日历

总市值流通市值总股本流通股本自由流通股本换手率量比股息率市盈率（PE）市净率市销率均线

上市公司基本信息公司高管管理层持股新股发行沪港通成分股深港通成分股历史曾用名

财务数据

利润表资产负债表现金流量表业绩快报业绩预告主营业务构成分红送股财务审计报告财报预披露日期表

### reference/接口文档/新闻快讯(短讯).md

# 新闻快讯（短讯）

**文档ID**: 143
**原始链接**: https://tushare.pro/document/2?doc_id=143

---

## 新闻快讯

接口：news描述：获取主流新闻网站的快讯新闻数据,提供超过6年以上历史新闻。限量：单次最大1500条新闻，可根据时间参数循环提取历史积分：本接口需单独开权限（跟积分没关系），具体请参阅权限说明

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>start_date</td>
<td>datetime</td>
<td>Y</td>
<td>开始日期(格式：2018-11-20 09:00:00）</td>
</tr>
<tr>
<td>end_date</td>
<td>datetime</td>
<td>Y</td>
<td>结束日期</td>
</tr>
<tr>
<td>src</td>
<td>str</td>
<td>Y</td>
<td>新闻来源 见下表</td>
</tr>
</tbody></table>
数据源

<table>
<thead>
<tr>
<th>来源名称</th>
<th>src标识</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>新浪财经</td>
<td>sina</td>
<td>获取新浪财经实时资讯</td>
</tr>
<tr>
<td>华尔街见闻</td>
<td>wallstreetcn</td>
<td>华尔街见闻快讯</td>
</tr>
<tr>
<td>同花顺</td>
<td>10jqka</td>
<td>同花顺财经新闻</td>
</tr>
<tr>
<td>东方财富</td>
<td>eastmoney</td>
<td>东方财富财经新闻</td>
</tr>
<tr>
<td>云财经</td>
<td>yuncaijing</td>
<td>云财经新闻</td>
</tr>
<tr>
<td>凤凰新闻</td>
<td>fenghuang</td>
<td>凤凰新闻</td>
</tr>
<tr>
<td>金融界</td>
<td>jinrongjie</td>
<td>金融界新闻</td>
</tr>
<tr>
<td>财联社</td>
<td>cls</td>
<td>财联社快讯</td>
</tr>
<tr>
<td>第一财经</td>
<td>yicai</td>
<td>第一财经快讯</td>
</tr>
</tbody></table>
- 时间参数格式例子：start_date='2018-11-20 09:00:00', end_date='2018-11-20 22:05:03'


输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>datetime</td>
<td>str</td>
<td>Y</td>
<td>新闻时间</td>
</tr>
<tr>
<td>content</td>
<td>str</td>
<td>Y</td>
<td>内容</td>
</tr>
<tr>
<td>title</td>
<td>str</td>
<td>Y</td>
<td>标题</td>
</tr>
<tr>
<td>channels</td>
<td>str</td>
<td>N</td>
<td>分类</td>
</tr>
</tbody></table>
接口调用

```

pro = ts.pro_api()

df = pro.news(src='sina', start_date='2018-11-21 09:00:00', end_date='2018-11-22 10:10:00')

```

数据样例

更多数据预览，请点击网站头部菜单的资讯数据。

### reference/接口文档/新闻联播文字稿.md

# 新闻联播文字稿

**文档ID**: 154
**原始链接**: https://tushare.pro/document/2?doc_id=154

---

## 新闻联播

为了更加深入地学习贯彻我党的重要指示精神，利用新时代的新技术弘扬社会主义新价值观，特地整理了过去十年新闻联播的文字稿供大家研究、参考学习。希望大家领悟在心，实务在行，同时也别忘了抓住投资机会。

接口：cctv_news描述：获取新闻联播文字稿数据，数据开始于2017年。限量：可根据日期参数循环提取，总量不限制积分：本接口需单独开权限（跟积分没关系），具体请参阅权限说明

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>date</td>
<td>str</td>
<td>Y</td>
<td>日期（输入格式：YYYYMMDD 比如：20181211）</td>
</tr>
</tbody>
</table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>date</td>
<td>str</td>
<td>Y</td>
<td>日期</td>
</tr>
<tr>
<td>title</td>
<td>str</td>
<td>Y</td>
<td>标题</td>
</tr>
<tr>
<td>content</td>
<td>str</td>
<td>Y</td>
<td>内容</td>
</tr>
</tbody>
</table>
接口调用

```
pro = ts.pro_api()

#获取2018年12月11日新闻联播文字稿内容
df = pro.cctv_news(date='20181211')

```

数据样例

我们对新闻联播进行了分段处理，即每一个大段都加了标题处理，便于大家选择和过滤，也可以合成到一起进行分析。

```
                                 content  
0   中共中央党史和文献研究院编辑的《习近平谈“一带一路”》一书，已由中央文献出版社出版，即日起在...  
1   习近平总书记视察北京时强调，要坚持人民城市为人民，以北京市民最关心的问题为导向，对大气污染、...  
2   中共中央政治局常委、全国政协主席、中央代表团团长汪洋，11日率中央代表团一分团在南宁看望慰问...  
3   近日，国务院办公厅印发《关于国家综合性消防救援车辆悬挂应急救援专用号牌有关事项的通知》，对应...  
4   改革开放40年，我国对外贸易实现历史性跨越，外商投资环境持续改善，对外投资合作深入推进。今天...  
5   正在国家博物馆举行的伟大的变革--庆祝改革开放40周年大型展览，用一个个你我小家的变化，记录...  
6   为隆重庆祝改革开放40周年，全方位展示改革开放波澜壮阔的伟大历程，由中央宣传部、中央改革办、...  
7   发展与改革的目标，是让百姓有幸福、得实惠。在广西，连续推进的民生建设，把改善人民生活、增进百...  
8   国务院新闻办公室今天就“改革开放与知识产权事业发展”举行中外记者见面会，国家知识产权领域代表...  
9   三季度国家重大政策措施落实情况跟踪审计结果发布三季度国家重大政策措施落实情况跟踪审计结果10...  
10  10日，在波兰卡托维兹举行的联合国气候变化大会期间，由中国发起成立的全球能源互联网发展合作组...  
11  英国议会下院原定于11日就英国政府与欧盟此前达成的“脱欧”协议草案进行投票表决，不过英国首相...  
12  乌将终止《乌俄友好条约》 俄表遗憾乌克兰总统波罗申科10日签署了关于乌方决定不再延长《乌俄友...

```

### reference/接口文档/新闻通讯(长篇).md

# 新闻通讯（长篇）

**文档ID**: 195
**原始链接**: https://tushare.pro/document/2?doc_id=195

---

## 新闻通讯

接口：major_news描述：获取长篇通讯信息，覆盖主要新闻资讯网站，提供超过8年历史新闻。限量：单次最大400行记录，可循环提取保存到本地。积分：本接口需单独开权限（跟积分没关系），具体请参阅权限说明

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>src</td>
<td>str</td>
<td>N</td>
<td>新闻来源（新华网、凤凰财经、同花顺、新浪财经、华尔街见闻、中证网、财新网、第一财经、财联社）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>新闻发布开始时间，e.g. 2018-11-21 00:00:00</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>新闻发布结束时间，e.g. 2018-11-22 00:00:00</td>
</tr>
</tbody>
</table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>title</td>
<td>str</td>
<td>Y</td>
<td>标题</td>
</tr>
<tr>
<td>content</td>
<td>str</td>
<td>N</td>
<td>内容 (默认不显示，需要在fields里指定)</td>
</tr>
<tr>
<td>pub_time</td>
<td>str</td>
<td>Y</td>
<td>发布时间</td>
</tr>
<tr>
<td>src</td>
<td>str</td>
<td>Y</td>
<td>来源网站</td>
</tr>
</tbody>
</table>
接口调用

```
pro = ts.pro_api()

df = pro.major_news(src='新浪财经', start_date='2018-11-21 00:00:00', end_date='2018-11-22 00:00:00')

#提取新闻内容
df = pro.major_news(src='新浪财经', start_date='2018-11-21 00:00:00', end_date='2018-11-22 00:00:00', fields='title,content')

```

数据样例

```
                                            title  ...                                   src_site
0                     旺能环境：中标2.5亿元蚌埠市餐厨废弃物及污泥处理特许经营项目  ...    益盟操盘手
1                            博信股份：拟6900万元出售博成市政100%股权  ...    益盟操盘手
2                                      盒马鲜生“标签门”侵犯了谁？  ...     新浪财经
3                                   经济性不佳或致美多座核电站提前关停  ...    中国储能网
4                                江森自控：新时代智慧医院白皮书（附下载）  ...    199IT
5                    Gartner L2：只有13%的企业能提供具有高度针对性的消息  ...    199IT
6                              懂车帝：2018汽车行业大数据报告（附下载）  ...    199IT
7                                     争议五星酒店“2000元”罚单  ...     北京商报
8                                    李超：加快推动资本市场数字化转型  ...    证券时报网
9                                    财险市场变革“冲击”传统估值模型  ...    证券时报网
10                                  A股是重要投资方向主要关注两个领域  ...    证券时报网
11                              三季度网贷交易量普跌拍拍贷、乐信抗跌能力强  ...    证券时报网
12                                机构升级智能交易 一键超额快赎货币基金  ...    证券时报网
13                                发行股份重组停牌时间不超过10个交易日  ...    证券时报网
14                                         深沪证券市场每日行情  ...    证券时报网
15             关于新华恒稳添利债券型证券投资基金增加A类份额并修改基金合同和托管协议的公告  ...    证券时报网
16  关于新增诺亚正行（上海）基金销售投资顾问有限公司为富安达新兴成长灵活配置混合型证券投资基金代...  ...    证券时报网
17                                   华宝基金管理有限公司公告（系列）  ...    证券时报网
18               兴业鑫天盈货币市场基金调整大额申购(含转换转入和定期定额投资)限额的公告  ...    证券时报网
19  贵州百灵企业集团制药股份有限公司关于部分董事、监事、高级管理人员、证券事务代表增持公司股份计...  ...    证券时报网
20                广州智光电气股份有限公司关于召开公司2018年第五次临时股东大会的通知  ...    证券时报网

```

### reference/接口文档/日线行情.md

# 日线行情

**文档ID**: 138
**原始链接**: https://tushare.pro/document/2?doc_id=138

---

## 期货日线行情

接口：fut_daily，可以通过数据工具调试和查看数据。描述：期货日线行情数据限量：单次最大2000条，总量不限制积分：用户需要至少2000积分才可以调取，未来可能调整积分，请尽量多的积累积分。具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期(YYYYMMDD格式，下同)</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>合约代码</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>N</td>
<td>交易所代码</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS合约代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>昨收盘价</td>
</tr>
<tr>
<td>pre_settle</td>
<td>float</td>
<td>Y</td>
<td>昨结算价</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低价</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘价</td>
</tr>
<tr>
<td>settle</td>
<td>float</td>
<td>Y</td>
<td>结算价</td>
</tr>
<tr>
<td>change1</td>
<td>float</td>
<td>Y</td>
<td>涨跌1 收盘价-昨结算价</td>
</tr>
<tr>
<td>change2</td>
<td>float</td>
<td>Y</td>
<td>涨跌2 结算价-昨结算价</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>成交量(手)</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交金额(万元)</td>
</tr>
<tr>
<td>oi</td>
<td>float</td>
<td>Y</td>
<td>持仓量(手)</td>
</tr>
<tr>
<td>oi_chg</td>
<td>float</td>
<td>Y</td>
<td>持仓量变化</td>
</tr>
<tr>
<td>delv_settle</td>
<td>float</td>
<td>N</td>
<td>交割结算价</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

#获取CU1811合约20180101～20181113期间的行情
df = pro.fut_daily(ts_code='CU1811.SHF', start_date='20180101', end_date='20181113')

#获取2018年11月13日大商所全部合约行情数据
df = pro.fut_daily(trade_date='20181113', exchange='DCE', fields='ts_code,trade_date,pre_close,pre_settle,open,high,low,close,settle,vol')

```

数据示例

```
     ts_code    trade_date  pre_close  pre_settle     open     high      low  \
0    CU1811.SHF   20181113    48900.0     49030.0  48910.0  49040.0  48700.0   
1    CU1811.SHF   20181112    49270.0     49340.0  49130.0  49200.0  48860.0   
2    CU1811.SHF   20181109    49440.0     49500.0  49340.0  49530.0  49120.0   
3    CU1811.SHF   20181108    49470.0     49460.0  49600.0  49680.0  49350.0   
4    CU1811.SHF   20181107    49670.0     49630.0  49640.0  49850.0  49260.0   
5    CU1811.SHF   20181106    49780.0     49890.0  49800.0  49860.0  49500.0   
6    CU1811.SHF   20181105    49820.0     49340.0  49820.0  50290.0  49720.0   
7    CU1811.SHF   20181102    48680.0     48720.0  48780.0  49930.0  48750.0   
8    CU1811.SHF   20181101    49100.0     49120.0  49050.0  49170.0  48510.0   
9    CU1811.SHF   20181031    49650.0     49680.0  49480.0  49480.0  48900.0   
10   CU1811.SHF   20181030    49700.0     49830.0  50020.0  50050.0  49530.0   
11   CU1811.SHF   20181029    49680.0     49930.0  49680.0  50100.0  49560.0   
12   CU1811.SHF   20181026    49750.0     49680.0  49960.0  50300.0  49670.0   
13   CU1811.SHF   20181025    50270.0     50090.0  50070.0  50170.0  49350.0   
14   CU1811.SHF   20181024    50100.0     50330.0  49920.0  50290.0  49850.0   
15   CU1811.SHF   20181023    50540.0     50450.0  50710.0  50780.0  50040.0   
16   CU1811.SHF   20181022    50270.0     50080.0  50480.0  50610.0  50250.0   
17   CU1811.SHF   20181019    50130.0     50280.0  50000.0  50310.0  49850.0   
18   CU1811.SHF   20181018    50290.0     50230.0  50380.0  50560.0  50000.0   
19   CU1811.SHF   20181017    50190.0     50510.0  50330.0  50380.0  50030.0   
20   CU1811.SHF   20181016    50570.0     50780.0  50780.0  50960.0  50130.0   

     close   settle  change1  change2       vol      amount        oi  \
0    49030.0  48830.0      0.0   -200.0   17270.0   421721.70   16110.0   
1    48900.0  49030.0   -440.0   -310.0   27710.0   679447.85   22940.0   
2    49270.0  49340.0   -230.0   -160.0   22530.0   555910.15   30100.0   
3    49440.0  49500.0    -20.0     40.0   22290.0   551708.00   34800.0   
4    49470.0  49460.0   -160.0   -170.0   26850.0   664040.10   38330.0   
5    49670.0  49630.0   -220.0   -260.0   21920.0   543949.90   42890.0   
6    49780.0  49890.0    440.0    550.0   30430.0   759128.50   46570.0   
7    49820.0  49340.0   1100.0    620.0   33220.0   819667.00   50030.0   
8    48680.0  48720.0   -440.0   -400.0   34450.0   839294.60   54440.0   
9    49100.0  49120.0   -580.0   -560.0   57280.0  1406889.52   56170.0   
10   49650.0  49680.0   -180.0   -150.0   55614.0  1381482.82   64048.0   
11   49700.0  49830.0   -230.0   -100.0   53786.0  1340288.82   73114.0   
12   49680.0  49930.0      0.0    250.0   49496.0  1235819.76   80648.0   
13   49750.0  49680.0   -340.0   -410.0   91260.0  2266903.68   84580.0   
14   50270.0  50090.0    -60.0   -240.0   94348.0  2363108.67   95734.0   
15   50100.0  50330.0   -350.0   -120.0   82700.0  2081209.96  116458.0   
16   50540.0  50450.0    460.0    370.0   90744.0  2289330.09  131412.0   
17   50270.0  50080.0    -10.0   -200.0  109650.0  2745775.65  140034.0   
18   50130.0  50280.0   -100.0     50.0  120742.0  3035613.40  147102.0   
19   50290.0  50230.0   -220.0   -280.0  111464.0  2799654.18  160952.0   
20   50190.0  50510.0   -590.0   -270.0  149838.0  3784650.23  168606.0   

     oi_chg  
0       0.0  
1    -440.0  
2    -230.0  
3     -20.0  
4    -160.0  
5    -220.0  
6     440.0  
7    1100.0  
8    -440.0  
9    -580.0  
10   -180.0  
11   -230.0  
12      0.0  
13   -340.0  
14    -60.0  
15   -350.0  
16    460.0  
17    -10.0  
18   -100.0  
19   -220.0  
20   -590.0  

```

### reference/接口文档/月线行情.md

# 月线行情

**文档ID**: 145
**原始链接**: https://tushare.pro/document/2?doc_id=145

---

## 月线行情

接口：monthly描述：获取A股月线数据限量：单次最大4500行，总量不限制积分：用户需要至少2000积分才可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS代码 （ts_code,trade_date两个参数任选一）</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期 （每月最后一个交易日日期，YYYYMMDD格式）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>月收盘价</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>月开盘价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>月最高价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>月最低价</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>上月收盘价</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>Y</td>
<td>月涨跌额</td>
</tr>
<tr>
<td>pct_chg</td>
<td>float</td>
<td>Y</td>
<td>月涨跌幅 （未复权，如果是复权请用 <a href="https://tushare.pro/document/2?doc_id=109">通用行情接口</a> ）</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>月成交量</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>月成交额</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

df = pro.monthly(ts_code='000001.SZ', start_date='20180101', end_date='20181101', fields='ts_code,trade_date,open,high,low,close,vol,amount')

```

或者

```

df = pro.monthly(trade_date='20181031', fields='ts_code,trade_date,open,high,low,close,vol,amount')

```

数据样例

```
      ts_code trade_date  close   open   high    low          vol  \
0   000001.SZ   20181031  10.91  10.70  11.46   9.70  27801557.09   
1   000001.SZ   20180930  11.05  10.09  11.27   9.68  18821004.99   
2   000001.SZ   20180831  10.13   9.42  10.43   8.64  21896873.02   
3   000001.SZ   20180731   9.42   9.05   9.59   8.45  20430278.02   
4   000001.SZ   20180630   9.09  10.15  10.46   8.87  18179888.58   
5   000001.SZ   20180531  10.18  10.97  11.23  10.02  18267177.83   
6   000001.SZ   20180430  10.85  10.87  11.94  10.51  23495990.53   
7   000001.SZ   20180331  10.90  11.92  12.34  10.55  23129969.15   
8   000001.SZ   20180228  12.05  13.95  14.57  11.38  25624473.21   
9   000001.SZ   20180131  14.05  13.35  15.13  12.86  46145376.46   
10  000001.SZ   20171231  13.30  13.40  13.86  12.64  29661838.16   
11  000001.SZ   20171130  13.38  11.56  15.24  11.09  42481293.87   
12  000001.SZ   20171031  11.54  11.57  11.73  11.12  13951964.07   
13  000001.SZ   20170930  11.11  11.28  11.94  10.82  16101838.41   
14  000001.SZ   20170831  11.28  10.64  11.74   9.99  26281362.76   
15  000001.SZ   20170731  10.67   9.40  11.33   9.27  35360949.04   
16  000001.SZ   20170630   9.39   9.20   9.49   8.99  12718091.74   
17  000001.SZ   20170531   9.20   8.96   9.23   8.54  12252646.46   
18  000001.SZ   20170430   8.99   9.16   9.22   8.89   8024338.26   
19  000001.SZ   20170331   9.17   9.49   9.55   9.06  12889345.37   
20  000001.SZ   20170228   9.48   9.34   9.62   9.23   8460527.09   
21  000001.SZ   20170131   9.33   9.11   9.34   9.07   7629258.66 

          amount  
0   2.960878e+07  
1   1.942842e+07  
2   2.088672e+07  
3   1.832737e+07  
4   1.791251e+07  
5   1.965278e+07  
6   2.655691e+07  
7   2.692560e+07  
8   3.322504e+07  
9   6.454870e+07  
10  3.914290e+07  
11  5.604279e+07  
12  1.597217e+07  
13  1.827867e+07  
14  2.859479e+07  
15  3.736988e+07  
16  1.171552e+07  
17  1.083921e+07  
18  7.268941e+06  
19  1.197751e+07  
20  7.977982e+06  
21  7.001209e+06  

```

### reference/接口文档/期权分钟行情.md

# 期权分钟行情

**文档ID**: 341
**原始链接**: https://tushare.pro/document/2?doc_id=341

---

## 期权历史分钟行情

接口：opt_mins描述：获取全市场期权合约分钟数据，支持1min/5min/15min/30min/60min行情，提供Python SDK和 http Restful API两种方式。限量：单次最大8000行数据，可以通过合约代码和时间循环获取。权限：120积分可以调取2次接口查看数据，正式权限请参阅权限说明。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码，e.g：10007976.SH</td>
</tr>
<tr>
<td>freq</td>
<td>str</td>
<td>Y</td>
<td>分钟频度（1min/5min/15min/30min/60min）</td>
</tr>
<tr>
<td>start_date</td>
<td>datetime</td>
<td>N</td>
<td>开始日期 格式：2024-08-25 09:00:00</td>
</tr>
<tr>
<td>end_date</td>
<td>datetime</td>
<td>N</td>
<td>结束时间 格式：2024-08-25 19:00:00</td>
</tr>
</tbody></table>
freq参数说明

<table>
<thead>
<tr>
<th>freq</th>
<th>说明</th>
</tr>
</thead>
<tbody><tr>
<td>1min</td>
<td>1分钟</td>
</tr>
<tr>
<td>5min</td>
<td>5分钟</td>
</tr>
<tr>
<td>15min</td>
<td>15分钟</td>
</tr>
<tr>
<td>30min</td>
<td>30分钟</td>
</tr>
<tr>
<td>60min</td>
<td>60分钟</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_time</td>
<td>str</td>
<td>Y</td>
<td>交易时间</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘价</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低价</td>
</tr>
<tr>
<td>vol</td>
<td>int</td>
<td>Y</td>
<td>成交量</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交金额</td>
</tr>
<tr>
<td>oi</td>
<td>float</td>
<td>Y</td>
<td>持仓量</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

df = pro.df = pro.opt_mins(ts_code='10007976.SH', freq='1min', start_date='2024-09-27 09:00:00', end_date='2024-09-27 19:00:00')

```

数据样例

```
     ts_code               trade_time    open   close    high     low    vol    amount      oi
0    10007976.SH  2024-09-27T15:00:00  0.1267  0.1370  0.1370  0.1267   44.0   60280.0  6499.0
1    10007976.SH  2024-09-27T14:59:00  0.1267  0.1267  0.1267  0.1267    0.0       0.0  6480.0
2    10007976.SH  2024-09-27T14:58:00  0.1267  0.1267  0.1267  0.1267    0.0       0.0  6480.0
3    10007976.SH  2024-09-27T14:57:00  0.1207  0.1267  0.1267  0.1207   25.0   31585.0  6480.0
4    10007976.SH  2024-09-27T14:56:00  0.1199  0.1207  0.1235  0.1194  259.0  312561.0  6464.0
..           ...                  ...     ...     ...     ...     ...    ...       ...     ...
236  10007976.SH  2024-09-27T09:34:00  0.0386  0.0386  0.0386  0.0386    0.0       0.0    86.0
237  10007976.SH  2024-09-27T09:33:00  0.0386  0.0386  0.0386  0.0386    0.0       0.0    86.0
238  10007976.SH  2024-09-27T09:32:00  0.0352  0.0386  0.0386  0.0348    6.0    2224.0    86.0
239  10007976.SH  2024-09-27T09:31:00  0.0261  0.0352  0.0368  0.0261   76.0   24668.0    80.0
240  10007976.SH  2024-09-27T09:30:00  0.0254  0.0254  0.0254  0.0254    4.0    1016.0     4.0

```

### reference/接口文档/期权合约信息.md

# 期权合约信息

**文档ID**: 158
**原始链接**: https://tushare.pro/document/2?doc_id=158

---

## 期权合约信息

接口：opt_basic描述：获取期权合约信息积分：用户需要至少5000积分可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS期权代码</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>N</td>
<td>交易所代码 （包括上交所SSE等<a href="https://tushare.pro/document/2?doc_id=157">交易所</a>）</td>
</tr>
<tr>
<td>list_date</td>
<td>str</td>
<td>N</td>
<td>上市交易日</td>
</tr>
<tr>
<td>opt_code</td>
<td>str</td>
<td>N</td>
<td>标准合约代码，OP+期货合约TS_CODE，如棕榈油2207合约，输入OPP2207.DCE</td>
</tr>
<tr>
<td>call_put</td>
<td>str</td>
<td>N</td>
<td>期权类型</td>
</tr>
</tbody>
</table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS代码</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>Y</td>
<td>交易市场</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>合约名称</td>
</tr>
<tr>
<td>per_unit</td>
<td>str</td>
<td>Y</td>
<td>合约单位</td>
</tr>
<tr>
<td>opt_code</td>
<td>str</td>
<td>Y</td>
<td>标的合约代码</td>
</tr>
<tr>
<td>opt_type</td>
<td>str</td>
<td>Y</td>
<td>合约类型</td>
</tr>
<tr>
<td>call_put</td>
<td>str</td>
<td>Y</td>
<td>期权类型</td>
</tr>
<tr>
<td>exercise_type</td>
<td>str</td>
<td>Y</td>
<td>行权方式</td>
</tr>
<tr>
<td>exercise_price</td>
<td>float</td>
<td>Y</td>
<td>行权价格</td>
</tr>
<tr>
<td>s_month</td>
<td>str</td>
<td>Y</td>
<td>结算月</td>
</tr>
<tr>
<td>maturity_date</td>
<td>str</td>
<td>Y</td>
<td>到期日</td>
</tr>
<tr>
<td>list_price</td>
<td>float</td>
<td>Y</td>
<td>挂牌基准价</td>
</tr>
<tr>
<td>list_date</td>
<td>str</td>
<td>Y</td>
<td>开始交易日期</td>
</tr>
<tr>
<td>delist_date</td>
<td>str</td>
<td>Y</td>
<td>最后交易日期</td>
</tr>
<tr>
<td>last_edate</td>
<td>str</td>
<td>Y</td>
<td>最后行权日期</td>
</tr>
<tr>
<td>last_ddate</td>
<td>str</td>
<td>Y</td>
<td>最后交割日期</td>
</tr>
<tr>
<td>quote_unit</td>
<td>str</td>
<td>Y</td>
<td>报价单位</td>
</tr>
<tr>
<td>min_price_chg</td>
<td>str</td>
<td>Y</td>
<td>最小价格波幅</td>
</tr>
</tbody>
</table>
接口示例

```
pro = ts.pro_api('your token')

df = pro.opt_basic(exchange='DCE', fields='ts_code,name,exercise_type,list_date,delist_date')

```

数据示例

```
          ts_code            name             exercise_type list_date delist_date
0    M1707-C-2400.DCE  豆粕期权1707认购2400            美式  20170605    20170607
1    M1707-P-2400.DCE  豆粕期权1707认沽2400            美式  20170605    20170607
2    M1803-P-2550.DCE  豆粕期权1803认沽2550            美式  20170407    20180207
3    M1707-C-2500.DCE  豆粕期权1707认购2500            美式  20170410    20170607
4    M1707-P-2500.DCE  豆粕期权1707认沽2500            美式  20170410    20170607
5    M1803-C-2550.DCE  豆粕期权1803认购2550            美式  20170407    20180207
6    M1808-C-3550.DCE  豆粕期权1808认购3550            美式  20180409    20180706
7    M1808-P-3550.DCE  豆粕期权1808认沽3550            美式  20180409    20180706
8    M1809-C-3550.DCE  豆粕期权1809认购3550            美式  20180409    20180807
9    M1809-P-3550.DCE  豆粕期权1809认沽3550            美式  20180409    20180807
10   M1811-C-3550.DCE  豆粕期权1811认购3550            美式  20180409    20181012
11   M1811-P-3550.DCE  豆粕期权1811认沽3550            美式  20180409    20181012
12   M1812-C-3500.DCE  豆粕期权1812认购3500            美式  20180409    20181107
13   M1812-C-3550.DCE  豆粕期权1812认购3550            美式  20180409    20181107
14   M1711-P-2450.DCE  豆粕期权1711认沽2450            美式  20170601    20171013
15   M1712-C-2450.DCE  豆粕期权1712认购2450            美式  20170601    20171107
16   M1712-P-2450.DCE  豆粕期权1712认沽2450            美式  20170601    20171107
17   M1801-C-2450.DCE  豆粕期权1801认购2450            美式  20170601    20171207
18   M1801-P-2450.DCE  豆粕期权1801认沽2450            美式  20170601    20171207
19   M1803-C-2450.DCE  豆粕期权1803认购2450            美式  20170601    20180207
20   M1803-P-2450.DCE  豆粕期权1803认沽2450            美式  20170601    20180207

```

### reference/接口文档/期权日线行情.md

# 期权日线行情

**文档ID**: 159
**原始链接**: https://tushare.pro/document/2?doc_id=159

---

## 期权日线行情

接口：opt_daily描述：获取期权日线行情限量：单次最大15000条数据，可跟进日线或者代码循环，总量不限制积分：用户需要至少2000积分才可以调取，但有流量控制，请自行提高积分，积分越多权限越大，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS合约代码（输入代码或时间至少任意一个参数）</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>N</td>
<td>交易所(SSE/SZSE/CFFEX/DCE/SHFE/CZCE）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>Y</td>
<td>交易市场</td>
</tr>
<tr>
<td>pre_settle</td>
<td>float</td>
<td>Y</td>
<td>昨结算价</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>前收盘价</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低价</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘价</td>
</tr>
<tr>
<td>settle</td>
<td>float</td>
<td>Y</td>
<td>结算价</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>成交量(手)</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交金额(万元)</td>
</tr>
<tr>
<td>oi</td>
<td>float</td>
<td>Y</td>
<td>持仓量(手)</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api('your token')

df = pro.opt_daily(trade_date='20181212')

```

数据示例

```
        ts_code trade_date exchange  ...      vol       amount       oi
0         10001313.SH   20181212      SSE  ...  38354.0  1261.435472  98882.0
1         10001314.SH   20181212      SSE  ...  14472.0   234.933288  79980.0
2         10001315.SH   20181212      SSE  ...  10092.0    69.311776  72370.0
3         10001316.SH   20181212      SSE  ...   5434.0    16.107224  55117.0
4         10001317.SH   20181212      SSE  ...   4240.0     5.798919  61746.0
..                ...        ...      ...  ...      ...          ...      ...
753  M1911-P-2900.DCE   20181212      DCE  ...      0.0     0.000000     20.0
754  M1911-P-2950.DCE   20181212      DCE  ...      0.0     0.000000     20.0
755  M1911-P-3000.DCE   20181212      DCE  ...      0.0     0.000000     20.0
756  M1911-P-3050.DCE   20181212      DCE  ...      0.0     0.000000     20.0
757  M1911-P-3100.DCE   20181212      DCE  ...      0.0     0.000000      0.0

```

### reference/接口文档/期货主力与连续合约.md

# 期货主力与连续合约

**文档ID**: 189
**原始链接**: https://tushare.pro/document/2?doc_id=189

---

## 期货主力与连续合约

接口：fut_mapping描述：获取期货主力（或连续）合约与月合约映射数据限量：单次最大2000条，总量不限制积分：用户需要至少2000积分才可以调取，未来可能调整积分，请尽可能多积累积分。具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>合约代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期(YYYYMMDD格式，下同)</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>连续合约代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>起始日期</td>
</tr>
<tr>
<td>mapping_ts_code</td>
<td>str</td>
<td>Y</td>
<td>期货合约代码</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

#获取主力合约TF.CFX每日对应的月合约
df = pro.fut_mapping(ts_code='TF.CFX')

```

数据示例

```
     ts_code trade_date mapping_ts_code
0     TF.CFX   20190823      TF1912.CFX
1     TF.CFX   20190822      TF1912.CFX
2     TF.CFX   20190821      TF1912.CFX
3     TF.CFX   20190820      TF1912.CFX
4     TF.CFX   20190819      TF1912.CFX
5     TF.CFX   20190816      TF1912.CFX
6     TF.CFX   20190815      TF1912.CFX
7     TF.CFX   20190814      TF1912.CFX
8     TF.CFX   20190813      TF1912.CFX
9     TF.CFX   20190812      TF1909.CFX
10    TF.CFX   20190809      TF1909.CFX
11    TF.CFX   20190808      TF1909.CFX
12    TF.CFX   20190807      TF1909.CFX
13    TF.CFX   20190806      TF1909.CFX
14    TF.CFX   20190805      TF1909.CFX
15    TF.CFX   20190802      TF1909.CFX
16    TF.CFX   20190801      TF1909.CFX
17    TF.CFX   20190731      TF1909.CFX
18    TF.CFX   20190730      TF1909.CFX
19    TF.CFX   20190729      TF1909.CFX
20    TF.CFX   20190726      TF1909.CFX

```

### reference/接口文档/期货主要品种交易周报.md

# 期货主要品种交易周报

**文档ID**: 216
**原始链接**: https://tushare.pro/document/2?doc_id=216

---

## 期货主要品种交易周报

接口：fut_weekly_detail描述：获取期货交易所主要品种每周交易统计信息，数据从2010年3月开始权限：600积分可调取，单次最大获取4000行数据，积分越高频次越高，5000积分以上正常调取不受限制数据来源：中国证监会，本数据由Tushare社区成员CE完成规划和采集

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>week</td>
<td>str</td>
<td>N</td>
<td>周期（每年第几周，e.g. 202001 表示2020第1周）</td>
</tr>
<tr>
<td>prd</td>
<td>str</td>
<td>N</td>
<td>期货品种（支持多品种输入，逗号分隔）</td>
</tr>
<tr>
<td>start_week</td>
<td>str</td>
<td>N</td>
<td>开始周期</td>
</tr>
<tr>
<td>end_week</td>
<td>str</td>
<td>N</td>
<td>结束周期</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>N</td>
<td>交易所（请参考<a href="https://tushare.pro/document/2?doc_id=134">交易所说明</a>）</td>
</tr>
<tr>
<td>fields</td>
<td>str</td>
<td>N</td>
<td>提取的字段，e.g. fields='prd,name,vol'</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>exchange</td>
<td>str</td>
<td>Y</td>
<td>交易所代码</td>
</tr>
<tr>
<td>prd</td>
<td>str</td>
<td>Y</td>
<td>期货品种代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>品种名称</td>
</tr>
<tr>
<td>vol</td>
<td>int</td>
<td>Y</td>
<td>成交量（手）</td>
</tr>
<tr>
<td>vol_yoy</td>
<td>float</td>
<td>Y</td>
<td>同比增减（%）</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交金额（亿元）</td>
</tr>
<tr>
<td>amout_yoy</td>
<td>float</td>
<td>Y</td>
<td>同比增减（%）</td>
</tr>
<tr>
<td>cumvol</td>
<td>int</td>
<td>Y</td>
<td>年累计成交总量（手）</td>
</tr>
<tr>
<td>cumvol_yoy</td>
<td>float</td>
<td>Y</td>
<td>同比增减（%）</td>
</tr>
<tr>
<td>cumamt</td>
<td>float</td>
<td>Y</td>
<td>年累计成交金额（亿元）</td>
</tr>
<tr>
<td>cumamt_yoy</td>
<td>float</td>
<td>Y</td>
<td>同比增减（%）</td>
</tr>
<tr>
<td>open_interest</td>
<td>int</td>
<td>Y</td>
<td>持仓量（手）</td>
</tr>
<tr>
<td>interest_wow</td>
<td>float</td>
<td>Y</td>
<td>环比增减（%）</td>
</tr>
<tr>
<td>mc_close</td>
<td>float</td>
<td>Y</td>
<td>本周主力合约收盘价</td>
</tr>
<tr>
<td>close_wow</td>
<td>float</td>
<td>Y</td>
<td>环比涨跌（%）</td>
</tr>
<tr>
<td>week</td>
<td>str</td>
<td>Y</td>
<td>周期</td>
</tr>
<tr>
<td>week_date</td>
<td>str</td>
<td>Y</td>
<td>周日期</td>
</tr>
</tbody></table>
接口示例

```

#获取期货铜每周交易统计信息
df = pro.fut_weekly_detail(prd='CU')

#获取期货铜每周交易统计信息
df = pro.fut_weekly_detail(prd='CU', start_week='202001', end_week='202003', fields='prd,name,vol,amount')

```

数据示例

```
     exchange prd name        vol   vol_yoy       amount  amout_yoy    cumvol  \
0       SHFE  CU    铜  1078970.0    5.9664  2363.843445    -5.7003   6848849   
1       SHFE  CU    铜   719180.0  -39.2551  1629.243739   -44.6199   5769879   
2       SHFE  CU    铜   853051.0  -18.3270  1939.496318   -25.9779   5050699   
3       SHFE  CU    铜   631162.0  -31.7424  1461.354730   -35.9592   4197648   
4       SHFE  CU    铜   578056.0   -9.3746  1322.589156   -14.0750   3566486   
5       SHFE  CU    铜   730785.0   -6.5397  1660.914895   -11.1342   2988430   
6       SHFE  CU    铜   527482.0  -26.9089  1282.416054   -25.2899   2257645   
7       SHFE  CU    铜   705489.0  -23.1581  1734.699836   -19.9661   1730163   
8       SHFE  CU    铜   708250.0  -26.6082  1729.664611   -24.3423   1024674   
9       SHFE  CU    铜   658216.0  -14.7655  1621.641588   -10.9408  36830247   
10      SHFE  CU    铜  1044471.0    1.0854  2620.159590    -4.1661   6765968   
11      SHFE  CU    铜   924676.0  142.4229  2281.911847   123.2715   5721497   
12      SHFE  CU    铜   637852.0   12.2380  1539.237496     4.3256   4796821   
13      SHFE  CU    铜   744155.0  -16.7387  1840.043986   -14.4320  36172031   
14      SHFE  CU    铜   853989.0   -7.5109  2097.493940    -6.3866  35427876   
15      SHFE  CU    铜  1198852.0   62.8039  2915.899164    61.1575  34573887   
16      SHFE  CU    铜   781920.0  -21.2678  1869.015441   -29.4290   4158969   
17      SHFE  CU    铜   534402.0  -45.4224  1260.985602   -48.0350  33375035   
18      SHFE  CU    铜   548735.0  -52.4718  1296.078577   -54.3935  32840633   
19      SHFE  CU    铜   509696.0  -46.3713  1197.544717   -49.1703  32291898   
20      SHFE  CU    铜   598537.0  -35.6818  1408.258269   -38.4052  31782202   

     cumvol_yoy         cumamt  cumamt_yoy  open_interest  interest_wow  \
0      -23.6312   15901.272297    -26.8907         404849        5.4921   
1      -27.4220   13537.428852    -29.6511         383772        4.0396   
2      -25.3514   11908.185114    -26.9496         368871        3.2304   
3      -26.6337    9968.688796    -27.1357         357328        1.4024   
4      -25.6490    8507.334067    -25.3694         352386       11.7232   
5      -28.1449    7184.744911    -27.1326         315410       16.4089   
6      -33.1474    5523.830016    -30.8745         270950       -8.5351   
7      -34.8429    4241.413962    -32.4022         296234       -2.5203   
8      -41.0180    2506.714126    -38.9653         303893        3.5125   
9      -29.1989   88012.598030    -33.1154         293581      -11.9243   
10     -15.0339   16301.336253    -23.4456         335685        1.0746   
11     -17.4373   13681.176663    -26.2857         332116        8.1808   
12     -26.7487   11399.264817    -35.0014         307001        5.9925   
13     -29.4164   86390.956443    -33.4266         333328        9.7672   
14     -29.6414   84550.912457    -33.7467         303668       -0.8305   
15     -30.0548   82453.418517    -34.2356         306211       18.2994   
16      -9.9760    9860.027321    -21.0060         289644       -3.5256   
17     -31.4591   79537.519353    -35.6324         258844        0.1846   
18     -31.1725   78276.533751    -35.3840         258367       -4.1665   
19     -30.6444   76980.455175    -34.9273         269600       -0.1237   
20     -30.3166   75782.910458    -34.6379         269934        2.0379  

     mc_close  close_wow    week week_date  
0     43520.0    -3.2028  202011  20200313  
1     44900.0     0.2008  202010  20200306  
2     44390.0    -3.9177  202009  20200228  
3     45990.0    -0.1303  202008  20200221  
4     45930.0     0.4593  202007  20200214  
5     45690.0    -5.1287  202006  20200207  
6     48020.0    -2.6556  202004  20200124  
7     49250.0     0.6334  202003  20200117  
8     49010.0    -0.1223  202002  20200110  
9     48900.0    -1.8269  202001  20200103  
10    50500.0     1.5892   20199  20190301  
11    49920.0     3.2472   20198  20190222  
12    48200.0    -0.0829   20197  20190215  
13    49730.0     1.0156  201952  20191227  
14    49030.0    -0.0204  201951  20191220  
15    49010.0     3.4621  201950  20191213  
16    48270.0     2.0507   20195  20190201  
17    47320.0     0.0846  201949  20191206  
18    47320.0     0.8955  201948  20191129  
19    46870.0     0.0000  201947  20191122  
20    46930.0    -1.0959  201946  20191115  
```

### reference/接口文档/期货合约涨跌停价格.md

# 期货合约涨跌停价格

**文档ID**: 368
**原始链接**: https://tushare.pro/document/2?doc_id=368

---

## 期货合约涨跌停价格（盘前）

接口：ft_limit描述：获取所有期货合约每天的涨跌停价格及最低保证金率，数据开始于2005年。限量：单次最大获取4000行数据，可以通过日期、合约代码等参数循环获取所有历史积分：用户积5000积分可调取，积分获取方法具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>合约代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（格式：YYYYMMDD）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>cont</td>
<td>str</td>
<td>N</td>
<td>合约代码（例如：cont='CU')</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>N</td>
<td>交易所代码 （例如：exchange='DCE')</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS股票代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>合约名称</td>
</tr>
<tr>
<td>up_limit</td>
<td>float</td>
<td>Y</td>
<td>涨停价</td>
</tr>
<tr>
<td>down_limit</td>
<td>float</td>
<td>Y</td>
<td>跌停价</td>
</tr>
<tr>
<td>m_ratio</td>
<td>float</td>
<td>Y</td>
<td>最低交易保证金率（%）</td>
</tr>
<tr>
<td>cont</td>
<td>str</td>
<td>Y</td>
<td>合约代码</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>Y</td>
<td>交易所代码</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

#获取单日全部期货合约涨跌停价格
df = pro.ft_limit(trade_date='20250213')

#获取单个品种所有合约涨跌停价格
df = pro.ft_limit(cont='CU')


```

数据样例

```
    trade_date     ts_code     name      up_limit down_limit m_ratio cont exchange
0     20250213   A2503.DCE  连豆一2503   4229.000   3751.000   7.000    A      DCE
1     20250213   A2505.DCE  连豆一2505   4249.000   3769.000   7.000    A      DCE
2     20250213   A2507.DCE  连豆一2507   4258.000   3776.000   7.000    A      DCE
3     20250213   A2509.DCE  连豆一2509   4268.000   3786.000   7.000    A      DCE
4     20250213   A2511.DCE  连豆一2511   4234.000   3756.000   7.000    A      DCE
..         ...         ...      ...        ...        ...     ...  ...      ...
783   20250213  ZN2509.SHF   沪锌2509  24890.000  21635.000   9.000   ZN     SHFE
784   20250213  ZN2510.SHF   沪锌2510  24885.000  21630.000   9.000   ZN     SHFE
785   20250213  ZN2511.SHF   沪锌2511  24780.000  21535.000   9.000   ZN     SHFE
786   20250213  ZN2512.SHF   沪锌2512  24700.000  21465.000   9.000   ZN     SHFE
787   20250213  ZN2601.SHF   沪锌2601  24710.000  21475.000   9.000   ZN     SHFE

```

### reference/接口文档/期货周_月线行情(每日更新).md

# 期货周/月线行情(每日更新)

**文档ID**: 337
**原始链接**: https://tushare.pro/document/2?doc_id=337

---

## 期货周/月线行情(每日更新)

接口：fut_weekly_monthly描述：期货周/月线行情(每日更新)限量：单次最大6000

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始交易日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束交易日期</td>
</tr>
<tr>
<td>freq</td>
<td>str</td>
<td>Y</td>
<td>频率week周，month月</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>N</td>
<td>交易所</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>期货代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期（每周五或者月末日期）</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>Y</td>
<td>计算截至日期</td>
</tr>
<tr>
<td>freq</td>
<td>str</td>
<td>Y</td>
<td>频率(周week,月month)</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>(周/月)开盘价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>(周/月)最高价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>(周/月)最低价</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>(周/月)收盘价</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>前一(周/月)收盘价</td>
</tr>
<tr>
<td>settle</td>
<td>float</td>
<td>Y</td>
<td>(周/月)结算价</td>
</tr>
<tr>
<td>pre_settle</td>
<td>float</td>
<td>Y</td>
<td>前一(周/月)结算价</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>(周/月)成交量(手)</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>(周/月)成交金额(万元)</td>
</tr>
<tr>
<td>oi</td>
<td>float</td>
<td>Y</td>
<td>(周/月)持仓量(手)</td>
</tr>
<tr>
<td>oi_chg</td>
<td>float</td>
<td>Y</td>
<td>(周/月)持仓量变化</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>Y</td>
<td>交易所</td>
</tr>
<tr>
<td>change1</td>
<td>float</td>
<td>Y</td>
<td>(周/月)涨跌1 收盘价-昨结算价</td>
</tr>
<tr>
<td>change2</td>
<td>float</td>
<td>Y</td>
<td>(周/月)涨跌2 结算价-昨结算价</td>
</tr>
</tbody></table>

### reference/接口文档/机构调研数据.md

# 机构调研数据

**文档ID**: 275
**原始链接**: https://tushare.pro/document/2?doc_id=275

---

## 机构调研表

接口：stk_surv描述：获取上市公司机构调研记录数据限量：单次最大获取100条数据，可循环或分页提取积分：用户积5000积分可使用

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>调研日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>调研开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>调研结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>surv_date</td>
<td>str</td>
<td>Y</td>
<td>调研日期</td>
</tr>
<tr>
<td>fund_visitors</td>
<td>str</td>
<td>Y</td>
<td>机构参与人员</td>
</tr>
<tr>
<td>rece_place</td>
<td>str</td>
<td>Y</td>
<td>接待地点</td>
</tr>
<tr>
<td>rece_mode</td>
<td>str</td>
<td>Y</td>
<td>接待方式</td>
</tr>
<tr>
<td>rece_org</td>
<td>str</td>
<td>Y</td>
<td>接待的公司</td>
</tr>
<tr>
<td>org_type</td>
<td>str</td>
<td>Y</td>
<td>接待公司类型</td>
</tr>
<tr>
<td>comp_rece</td>
<td>str</td>
<td>Y</td>
<td>上市公司接待人员</td>
</tr>
<tr>
<td>content</td>
<td>None</td>
<td>N</td>
<td>调研内容</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

df = pro.stk_surv(ts_code='002223.SZ', trade_date='20211024', fields='ts_code,name,surv_date,fund_visitors,rece_place,rece_mode,rece_org')

```

数据样例

```
      ts_code  name  surv_date fund_visitors rece_place      rece_mode                          rece_org
1   002223.SZ  鱼跃医疗  20211024            郝淼       电话会议    特定对象调研                              宝盈基金
2   002223.SZ  鱼跃医疗  20211024           秦瑶函       电话会议    特定对象调研                           贝莱德资产管理
3   002223.SZ  鱼跃医疗  20211024            谭飞       电话会议    特定对象调研                              博远基金
4   002223.SZ  鱼跃医疗  20211024            李晗       电话会议    特定对象调研                            创金合信基金
..        ...   ...       ...           ...        ...       ...                               ...
77  002223.SZ  鱼跃医疗  20211024           李虹达       电话会议    特定对象调研                              中信建投
78  002223.SZ  鱼跃医疗  20211024           李明蔚       电话会议    特定对象调研                              中银国际
79  002223.SZ  鱼跃医疗  20211024            王俊       电话会议    特定对象调研                            重庆穿石投资
80  002223.SZ  鱼跃医疗  20211024            李扬       电话会议    特定对象调研                              朱雀基金
81  002223.SZ  鱼跃医疗  20211024           徐烨程       电话会议    特定对象调研                            逐流资产管理
```

### reference/接口文档/柜台流通式债券报价.md

# 柜台流通式债券报价

**文档ID**: 322
**原始链接**: https://tushare.pro/document/2?doc_id=322

---

## 柜台流通式债券报价

接口：bc_otcqt描述：柜台流通式债券报价限量：单次最大2000条，可多次提取，总量不限制积分：用户需要至少500积分可以试用调取，2000积分以上频次相对较高，积分越多权限越大，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期(YYYYMMDD格式，下同)</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS代码</td>
</tr>
<tr>
<td>bank</td>
<td>str</td>
<td>N</td>
<td>报价机构</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>报价日期</td>
</tr>
<tr>
<td>qt_time</td>
<td>str</td>
<td>N</td>
<td>报价时间</td>
</tr>
<tr>
<td>bank</td>
<td>str</td>
<td>N</td>
<td>报价机构</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>债券编码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>N</td>
<td>债券简称</td>
</tr>
<tr>
<td>maturity</td>
<td>str</td>
<td>N</td>
<td>期限</td>
</tr>
<tr>
<td>remain_maturity</td>
<td>str</td>
<td>N</td>
<td>剩余期限</td>
</tr>
<tr>
<td>bond_type</td>
<td>str</td>
<td>N</td>
<td>债券类型</td>
</tr>
<tr>
<td>coupon_rate</td>
<td>float</td>
<td>N</td>
<td>票面利率（%）</td>
</tr>
<tr>
<td>buy_price</td>
<td>float</td>
<td>N</td>
<td>投资者买入全价</td>
</tr>
<tr>
<td>sell_price</td>
<td>float</td>
<td>N</td>
<td>投资者卖出全价</td>
</tr>
<tr>
<td>buy_yield</td>
<td>float</td>
<td>N</td>
<td>投资者买入到期收益率（%）</td>
</tr>
<tr>
<td>sell_yield</td>
<td>float</td>
<td>N</td>
<td>投资者卖出到期收益率（%）</td>
</tr>
</tbody></table>
接口示例

```
pro = ts.pro_api(your token)
#柜台流通式债券报价
df = pro.bc_otcqt(start_date='20240325',end_date='20240329',ts_code='200013.BC',fields='trade_date,qt_time,bank,ts_code,name,remain_maturity,buy_yield,sell_yield')

```

数据示例

```
        trade_date   qt_time  bank    ts_code      name remain_maturity buy_yield sell_yield
0   20240329  08:11:02  浦发银行  200013.BC  20附息国债13          1年207天    1.9263     1.7977
1   20240329  09:05:28  招商银行  200013.BC  20附息国债13          1年207天    1.8950     1.8350
2   20240329  09:10:24  工商银行  200013.BC  20附息国债13          1年207天    1.8850     1.8528
3   20240329  09:14:48  建设银行  200013.BC  20附息国债13          1年207天    1.8837     1.8451
4   20240329  09:18:18  中国银行  200013.BC  20附息国债13          1年207天    1.9040     1.8200
5   20240329  10:40:09  北京银行  200013.BC  20附息国债13          1年207天    1.9043     1.8271
6   20240329  15:46:38  农业银行  200013.BC  20附息国债13          1年207天    1.8697     1.8054
7   20240329  18:36:29  交通银行  200013.BC  20附息国债13          1年207天    1.8464     1.8142

```

### reference/接口文档/柜台流通式债券最优报价.md

# 柜台流通式债券最优报价

**文档ID**: 323
**原始链接**: https://tushare.pro/document/2?doc_id=323

---

## 柜台流通式债券最优报价

接口：bc_bestotcqt描述：柜台流通式债券最优报价限量：单次最大2000，可多次提取，总量不限制积分：用户需要至少500积分可以试用调取，2000积分以上频次相对较高，积分越多权限越大，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>报价日期(YYYYMMDD格式，下同)</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS代码</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>报价日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>债券编码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>N</td>
<td>债券简称</td>
</tr>
<tr>
<td>remain_maturity</td>
<td>str</td>
<td>N</td>
<td>剩余期限</td>
</tr>
<tr>
<td>bond_type</td>
<td>str</td>
<td>N</td>
<td>债券类型</td>
</tr>
<tr>
<td>best_buy_bank</td>
<td>str</td>
<td>N</td>
<td>最优报买价方</td>
</tr>
<tr>
<td>best_buy_yield</td>
<td>float</td>
<td>N</td>
<td>投资者最优买入价到期收益率（%）</td>
</tr>
<tr>
<td>best_buy_price</td>
<td>float</td>
<td>N</td>
<td>投资者最优买入全价</td>
</tr>
<tr>
<td>best_sell_bank</td>
<td>str</td>
<td>N</td>
<td>最优卖报价方</td>
</tr>
<tr>
<td>best_sell_yield</td>
<td>float</td>
<td>N</td>
<td>投资者最优卖出价到期收益率（%）</td>
</tr>
<tr>
<td>best_sell_price</td>
<td>float</td>
<td>N</td>
<td>投资者最优卖出全价</td>
</tr>
</tbody></table>
接口示例

```
pro = ts.pro_api(your token)
#获取柜台流通式债券最优报价
df = pro.bc_bestotcqt(ts_code='200013.BC',start_date='20240325',end_date='20240329',fields='trade_date,ts_code,name,remain_maturity,best_buy_bank,best_buy_yield,best_sell_bank,best_sell_yield')

```

数据示例

```
    trade_date ts_code name remain_maturity best_buy_bank best_buy_yield best_sell_bank best_sell_yield
0   20240325  200013.BC  20附息国债13     1年211天       建设银行         1.9041        工商银行          1.9227
1   20240326  200013.BC  20附息国债13     1年210天       工商银行         1.8813        工商银行          1.9133
2   20240327  200013.BC  20附息国债13     1年209天       工商银行         1.8718        工商银行          1.9039
3   20240328  200013.BC  20附息国债13     1年208天       工商银行         1.8623        建设银行          1.8921
4   20240329  200013.BC  20附息国债13     1年207天       工商银行         1.8528        交通银行          1.8464

```

### reference/接口文档/榜单数据(开盘啦).md

# 榜单数据（开盘啦）

**文档ID**: 347
**原始链接**: https://tushare.pro/document/2?doc_id=347

---

## 开盘啦榜单数据

接口：kpl_list描述：获取开盘啦涨停、跌停、炸板等榜单数据限量：单次最大8000条数据，可根据日期循环获取历史数据积分：5000积分每分钟可以请求200次每天总量1万次，8000积分以上每分钟500次每天总量不限制，具体请参阅积分获取办法

注：开盘啦是一个优秀的专业打板app，有兴趣的用户可以自行下载安装。本接口仅限用于量化研究，如需商业用途，请自行联系开盘APP官方。数据更新时间次日8:30

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期</td>
</tr>
<tr>
<td>tag</td>
<td>str</td>
<td>N</td>
<td>板单类型（涨停/炸板/跌停/自然涨停/竞价，默认为涨停)</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody>
</table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>名称</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易时间</td>
</tr>
<tr>
<td>lu_time</td>
<td>str</td>
<td>Y</td>
<td>涨停时间</td>
</tr>
<tr>
<td>ld_time</td>
<td>str</td>
<td>Y</td>
<td>跌停时间</td>
</tr>
<tr>
<td>open_time</td>
<td>str</td>
<td>Y</td>
<td>开板时间</td>
</tr>
<tr>
<td>last_time</td>
<td>str</td>
<td>Y</td>
<td>最后涨停时间</td>
</tr>
<tr>
<td>lu_desc</td>
<td>str</td>
<td>Y</td>
<td>涨停原因</td>
</tr>
<tr>
<td>tag</td>
<td>str</td>
<td>Y</td>
<td>标签</td>
</tr>
<tr>
<td>theme</td>
<td>str</td>
<td>Y</td>
<td>板块</td>
</tr>
<tr>
<td>net_change</td>
<td>float</td>
<td>Y</td>
<td>主力净额(元)</td>
</tr>
<tr>
<td>bid_amount</td>
<td>float</td>
<td>Y</td>
<td>竞价成交额(元)</td>
</tr>
<tr>
<td>status</td>
<td>str</td>
<td>Y</td>
<td>状态（N连板）</td>
</tr>
<tr>
<td>bid_change</td>
<td>float</td>
<td>Y</td>
<td>竞价净额</td>
</tr>
<tr>
<td>bid_turnover</td>
<td>float</td>
<td>Y</td>
<td>竞价换手%</td>
</tr>
<tr>
<td>lu_bid_vol</td>
<td>float</td>
<td>Y</td>
<td>涨停委买额</td>
</tr>
<tr>
<td>pct_chg</td>
<td>float</td>
<td>Y</td>
<td>涨跌幅%</td>
</tr>
<tr>
<td>bid_pct_chg</td>
<td>float</td>
<td>Y</td>
<td>竞价涨幅%</td>
</tr>
<tr>
<td>rt_pct_chg</td>
<td>float</td>
<td>Y</td>
<td>实时涨幅%</td>
</tr>
<tr>
<td>limit_order</td>
<td>float</td>
<td>Y</td>
<td>封单</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交额</td>
</tr>
<tr>
<td>turnover_rate</td>
<td>float</td>
<td>Y</td>
<td>换手率%</td>
</tr>
<tr>
<td>free_float</td>
<td>float</td>
<td>Y</td>
<td>实际流通</td>
</tr>
<tr>
<td>lu_limit_order</td>
<td>float</td>
<td>Y</td>
<td>最大封单</td>
</tr>
</tbody>
</table>
接口用法

```
pro = ts.pro_api()

df = pro.kpl_list(trade_date='20240927', tag='涨停', fields='ts_code,name,trade_date,tag,theme,status')

```

数据样例

```
       ts_code  name      trade_date tag         theme         status
0    000762.SZ  西藏矿业   20240927  涨停       锂矿、盐湖提锂     首板
1    300399.SZ  天利科技   20240927  涨停    互联网金融、金融概念     首板
2    002673.SZ  西部证券   20240927  涨停      证券、控参股基金     首板
3    002050.SZ  三花智控   20240927  涨停  汽车热管理、比亚迪产业链     首板
4    600801.SH  华新水泥   20240927  涨停        水泥、地产链     首板
..         ...   ...        ...  ..           ...    ...
126  600696.SH  岩石股份   20240927  涨停         白酒、酿酒    2连板
127  600606.SH  绿地控股   20240927  涨停       房地产、地产链    2连板
128  000882.SZ  华联股份   20240927  涨停      零售、互联网金融    2连板
129  000069.SZ  华侨城Ａ   20240927  涨停       房地产、地产链    2连板
130  002570.SZ   贝因美   20240927  涨停       多胎概念、乳业     首板

```

### reference/接口文档/每日停复牌信息.md

# 每日停复牌信息

**文档ID**: 214
**原始链接**: https://tushare.pro/document/2?doc_id=214

---

## 每日停复牌信息

接口：suspend_d更新时间：不定期描述：按日期方式获取股票每日停复牌信息

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码(可输入多值)</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>停复牌查询开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>停复牌查询结束日期</td>
</tr>
<tr>
<td>suspend_type</td>
<td>str</td>
<td>N</td>
<td>停复牌类型：S-停牌,R-复牌</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>停复牌日期</td>
</tr>
<tr>
<td>suspend_timing</td>
<td>str</td>
<td>Y</td>
<td>日内停牌时间段</td>
</tr>
<tr>
<td>suspend_type</td>
<td>str</td>
<td>Y</td>
<td>停复牌类型：S-停牌，R-复牌</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

#提取2020-03-12的停牌股票
df = pro.suspend_d(suspend_type='S', trade_date='20200312')

```

数据样例

```
        ts_code suspend_type trade_date suspend_timing
0   000029.SZ            S     20200312           None
1   000502.SZ            S     20200312           None
2   000939.SZ            S     20200312           None
3   000977.SZ            S     20200312           None
4   000995.SZ            S     20200312           None
5   002260.SZ            S     20200312           None
6   002450.SZ            S     20200312           None
7   002604.SZ            S     20200312           None
8   300028.SZ            S     20200312           None
9   300104.SZ            S     20200312           None
10  300216.SZ            S     20200312           None
11  300592.SZ            S     20200312           None
12  300819.SZ            S     20200312    09:30-10:00
13  300821.SZ            S     20200312    09:30-10:00
14  600074.SH            S     20200312           None
15  600145.SH            S     20200312           None
16  600228.SH            S     20200312           None
17  600310.SH            S     20200312           None
18  600610.SH            S     20200312           None
19  600745.SH            S     20200312           None
20  600766.SH            S     20200312           None
21  600891.SH            S     20200312           None
22  601127.SH            S     20200312           None
23  601162.SH            S     20200312           None
24  603002.SH            S     20200312           None
25  603399.SH            S     20200312           None
```

### reference/接口文档/每日持仓排名.md

# 每日持仓排名

**文档ID**: 139
**原始链接**: https://tushare.pro/document/2?doc_id=139

---

## 每日成交持仓排名

接口：fut_holding描述：获取每日成交持仓排名数据限量：单次最大2000，总量不限制积分：用户需要至少2000积分才可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期 （trade_date/symbol至少输入一个参数）</td>
</tr>
<tr>
<td>symbol</td>
<td>str</td>
<td>N</td>
<td>合约或产品代码</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期(YYYYMMDD格式，下同)</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>N</td>
<td>交易所代码</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>symbol</td>
<td>str</td>
<td>Y</td>
<td>合约代码或类型</td>
</tr>
<tr>
<td>broker</td>
<td>str</td>
<td>Y</td>
<td>期货公司会员简称</td>
</tr>
<tr>
<td>vol</td>
<td>int</td>
<td>Y</td>
<td>成交量</td>
</tr>
<tr>
<td>vol_chg</td>
<td>int</td>
<td>Y</td>
<td>成交量变化</td>
</tr>
<tr>
<td>long_hld</td>
<td>int</td>
<td>Y</td>
<td>持买仓量</td>
</tr>
<tr>
<td>long_chg</td>
<td>int</td>
<td>Y</td>
<td>持买仓量变化</td>
</tr>
<tr>
<td>short_hld</td>
<td>int</td>
<td>Y</td>
<td>持卖仓量</td>
</tr>
<tr>
<td>short_chg</td>
<td>int</td>
<td>Y</td>
<td>持卖仓量变化</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>N</td>
<td>交易所</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

df = pro.fut_holding(trade_date='20181113', symbol='C1905', exchange='DCE')

```

数据示例

```
     trade_date symbol  broker       vol    vol_chg  long_hld    long_chg  \
0    20181113      C    东证期货   37161.0   -6435.0   15432.0    1837.0   
1    20181113      C    中信建投   12293.0   -1737.0       NaN       NaN   
2    20181113      C    中信期货   31284.0   -4508.0   31672.0     102.0   
3    20181113      C    中粮期货   12331.0   -5430.0   45350.0    3705.0   
4    20181113      C    中融汇信       NaN       NaN       NaN       NaN   
5    20181113      C    中金期货       NaN       NaN   18321.0    1491.0   
6    20181113      C    五矿经易       NaN       NaN   17828.0    1729.0   
7    20181113      C    倍特期货       NaN       NaN   15271.0     123.0   
8    20181113      C    光大期货   72795.0  -29668.0   36988.0     752.0   
9    20181113      C    兴证期货   21058.0   -4901.0   24372.0   -8720.0   
10   20181113      C    北京首创       NaN       NaN       NaN       NaN   
11   20181113      C    华安期货   12550.0    -919.0       NaN       NaN   
12   20181113      C    华泰期货   16339.0    4783.0   30374.0    -806.0   
13   20181113      C    国富期货       NaN       NaN       NaN       NaN   
14   20181113      C    国投安信   49251.0  -43610.0   84537.0    4253.0   
15   20181113      C    国泰君安   13095.0   -3810.0   16019.0      88.0   
16   20181113      C    天风期货       NaN       NaN       NaN       NaN   
17   20181113      C    安粮期货       NaN       NaN   15294.0    1651.0   
18   20181113      C    山西三立       NaN       NaN   14686.0     457.0   
19   20181113      C    广发期货   15539.0  -10927.0       NaN       NaN   
20   20181113      C    广州金控   11303.0    1810.0       NaN       NaN  

    short_hld  short_chg  
0     14281.0     -384.0  
1         NaN        NaN  
2     15634.0    -6336.0  
3     70184.0    -2658.0  
4     12279.0      467.0  
5         NaN        NaN  
6         NaN        NaN  
7         NaN        NaN  
8     42506.0     -279.0  
9         NaN        NaN  
10    11456.0    -4974.0  
11        NaN        NaN  
12        NaN        NaN  
13    10935.0      288.0  
14   105797.0     7326.0  
15    15811.0    -1489.0  
16    33336.0      567.0  
17        NaN        NaN  
18        NaN        NaN  
19        NaN        NaN  
20        NaN        NaN 

```

### reference/接口文档/每日指标.md

# 每日指标

**文档ID**: 32
**原始链接**: https://tushare.pro/document/2?doc_id=32

---

## 每日指标

接口：daily_basic，可以通过数据工具调试和查看数据。更新时间：交易日每日15点～17点之间描述：获取全部股票每日重要的基本面指标，可用于选股分析、报表展示等。单次请求最大返回6000条数据，可按日线循环提取全部历史。积分：至少2000积分才可以调取，5000积分无总量限制，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码（二选一）</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期 （二选一）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期(YYYYMMDD)</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期(YYYYMMDD)</td>
</tr>
</tbody></table>
注：日期都填YYYYMMDD格式，比如20181010

输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>TS股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>交易日期</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>当日收盘价</td>
</tr>
<tr>
<td>turnover_rate</td>
<td>float</td>
<td>换手率（%）</td>
</tr>
<tr>
<td>turnover_rate_f</td>
<td>float</td>
<td>换手率（自由流通股）</td>
</tr>
<tr>
<td>volume_ratio</td>
<td>float</td>
<td>量比</td>
</tr>
<tr>
<td>pe</td>
<td>float</td>
<td>市盈率（总市值/净利润， 亏损的PE为空）</td>
</tr>
<tr>
<td>pe_ttm</td>
<td>float</td>
<td>市盈率（TTM，亏损的PE为空）</td>
</tr>
<tr>
<td>pb</td>
<td>float</td>
<td>市净率（总市值/净资产）</td>
</tr>
<tr>
<td>ps</td>
<td>float</td>
<td>市销率</td>
</tr>
<tr>
<td>ps_ttm</td>
<td>float</td>
<td>市销率（TTM）</td>
</tr>
<tr>
<td>dv_ratio</td>
<td>float</td>
<td>股息率 （%）</td>
</tr>
<tr>
<td>dv_ttm</td>
<td>float</td>
<td>股息率（TTM）（%）</td>
</tr>
<tr>
<td>total_share</td>
<td>float</td>
<td>总股本 （万股）</td>
</tr>
<tr>
<td>float_share</td>
<td>float</td>
<td>流通股本 （万股）</td>
</tr>
<tr>
<td>free_share</td>
<td>float</td>
<td>自由流通股本 （万）</td>
</tr>
<tr>
<td>total_mv</td>
<td>float</td>
<td>总市值 （万元）</td>
</tr>
<tr>
<td>circ_mv</td>
<td>float</td>
<td>流通市值（万元）</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

df = pro.daily_basic(ts_code='', trade_date='20180726', fields='ts_code,trade_date,turnover_rate,volume_ratio,pe,pb')

```

或者

```

df = pro.query('daily_basic', ts_code='', trade_date='20180726',fields='ts_code,trade_date,turnover_rate,volume_ratio,pe,pb')

```

数据样例

```
    ts_code     trade_date  turnover_rate  volume_ratio        pe       pb
0     600230.SH   20180726         2.4584          0.72    8.6928   3.7203
1     600237.SH   20180726         1.4737          0.88  166.4001   1.8868
2     002465.SZ   20180726         0.7489          0.72   71.8943   2.6391
3     300732.SZ   20180726         6.7083          0.77   21.8101   3.2513
4     600007.SH   20180726         0.0381          0.61   23.7696   2.3774
5     300068.SZ   20180726         1.4583          0.52   27.8166   1.7549
6     300552.SZ   20180726         2.0728          0.95   56.8004   2.9279
7     601369.SH   20180726         0.2088          0.95   44.1163   1.8001
8     002518.SZ   20180726         0.5814          0.76   15.1004   2.5626
9     002913.SZ   20180726        12.1096          1.03   33.1279   2.9217
10    601818.SH   20180726         0.1893          0.86    6.3064   0.7209
11    600926.SH   20180726         0.6065          0.46    9.1772   0.9808
12    002166.SZ   20180726         0.7582          0.82   16.9868   3.3452
13    600841.SH   20180726         0.3754          1.02   66.2647   2.2302
14    300634.SZ   20180726        23.1127          1.26  120.3053  14.3168
15    300126.SZ   20180726         1.2304          1.11  348.4306   1.5171
16    300718.SZ   20180726        17.6612          0.92   32.0239   3.8661
17    000708.SZ   20180726         0.5575          0.70   10.3674   1.0276
18    002626.SZ   20180726         0.6187          0.83   22.7580   4.2446
19    600816.SH   20180726         0.6745          0.65   11.0778   3.2214

```

### reference/接口文档/每日涨跌停价格.md

# 每日涨跌停价格

**文档ID**: 183
**原始链接**: https://tushare.pro/document/2?doc_id=183

---

## 每日涨跌停价格

接口：stk_limit描述：获取全市场（包含A/B股和基金）每日涨跌停价格，包括涨停价格，跌停价格等，每个交易日8点40左右更新当日股票涨跌停价格。限量：单次最多提取5800条记录，可循环调取，总量不限制积分：用户积2000积分可调取，单位分钟有流控，积分越高流量越大，请自行提高积分，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS股票代码</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>N</td>
<td>昨日收盘价</td>
</tr>
<tr>
<td>up_limit</td>
<td>float</td>
<td>Y</td>
<td>涨停价</td>
</tr>
<tr>
<td>down_limit</td>
<td>float</td>
<td>Y</td>
<td>跌停价</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

#获取单日全部股票数据涨跌停价格
df = pro.stk_limit(trade_date='20190625')

#获取单个股票数据
df = pro.stk_limit(ts_code='002149.SZ', start_date='20190115', end_date='20190615')


```

数据示例

```
     trade_date    ts_code  up_limit  down_limit
0      20190625  000001.SZ     15.06       12.32
1      20190625  000002.SZ     30.94       25.32
2      20190625  000004.SZ     25.15       20.57
3      20190625  000005.SZ      3.49        2.85
4      20190625  000006.SZ      6.14        5.02
5      20190625  000007.SZ      7.74        6.34
6      20190625  000008.SZ      4.28        3.50
7      20190625  000009.SZ      6.36        5.20
8      20190625  000010.SZ      3.51        3.17
9      20190625  000011.SZ     10.58        8.66
10     20190625  000012.SZ      5.16        4.22
11     20190625  000014.SZ     10.98        8.98
12     20190625  000016.SZ      4.81        3.93
13     20190625  000017.SZ      5.15        4.21
14     20190625  000018.SZ      1.44        1.30
15     20190625  000019.SZ      8.09        6.62
16     20190625  000020.SZ     12.21        9.99
17     20190625  000021.SZ      9.30        7.61
18     20190625  000023.SZ     14.61       11.95
19     20190625  000025.SZ     23.08       18.88
20     20190625  000026.SZ      8.66        7.08

```

### reference/接口文档/每日筹码分布.md

# 每日筹码分布

**文档ID**: 294
**原始链接**: https://tushare.pro/document/2?doc_id=294

---

## 每日筹码分布

接口：cyq_chips描述：获取A股每日的筹码分布情况，提供各价位占比，数据从2018年开始，每天18~19点之间更新当日数据来源：Tushare社区限量：单次最大2000条，可以按股票代码和日期循环提取积分：5000积分每天20000次，10000积分每天200000次，15000积分每天不限总量

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（YYYYMMDD）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody>
</table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>price</td>
<td>float</td>
<td>Y</td>
<td>成本价格</td>
</tr>
<tr>
<td>percent</td>
<td>float</td>
<td>Y</td>
<td>价格占比（%）</td>
</tr>
</tbody>
</table>
接口用法

```
pro = ts.pro_api()

df = pro.cyq_chips(ts_code='600000.SH', start_date='20220101', end_date='20220429')

```

数据样例

```
         ts_code trade_date price percent
0    600000.SH   20220429  8.96    0.56
1    600000.SH   20220429  8.94    0.40
2    600000.SH   20220429  8.92    0.34
3    600000.SH   20220429  8.90    0.32
4    600000.SH   20220429  8.88    0.27
..         ...        ...   ...     ...
995  600000.SH   20220418  7.26    0.01
996  600000.SH   20220418  7.24    0.01
997  600000.SH   20220418  7.22    0.01
998  600000.SH   20220418  7.20    0.01
999  600000.SH   20220418  7.18    0.01

```

### reference/接口文档/每日筹码及胜率.md

# 每日筹码及胜率

**文档ID**: 293
**原始链接**: https://tushare.pro/document/2?doc_id=293

---

## 每日筹码及胜率

接口：cyq_perf描述：获取A股每日筹码平均成本和胜率情况，每天18~19点左右更新，数据从2018年开始来源：Tushare社区限量：单次最大5000条，可以分页或者循环提取积分：5000积分每天20000次，10000积分每天200000次，15000积分每天不限总量

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（YYYYMMDD）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody>
</table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>his_low</td>
<td>float</td>
<td>Y</td>
<td>历史最低价</td>
</tr>
<tr>
<td>his_high</td>
<td>float</td>
<td>Y</td>
<td>历史最高价</td>
</tr>
<tr>
<td>cost_5pct</td>
<td>float</td>
<td>Y</td>
<td>5分位成本</td>
</tr>
<tr>
<td>cost_15pct</td>
<td>float</td>
<td>Y</td>
<td>15分位成本</td>
</tr>
<tr>
<td>cost_50pct</td>
<td>float</td>
<td>Y</td>
<td>50分位成本</td>
</tr>
<tr>
<td>cost_85pct</td>
<td>float</td>
<td>Y</td>
<td>85分位成本</td>
</tr>
<tr>
<td>cost_95pct</td>
<td>float</td>
<td>Y</td>
<td>95分位成本</td>
</tr>
<tr>
<td>weight_avg</td>
<td>float</td>
<td>Y</td>
<td>加权平均成本</td>
</tr>
<tr>
<td>winner_rate</td>
<td>float</td>
<td>Y</td>
<td>胜率</td>
</tr>
</tbody>
</table>
接口用法

```
pro = ts.pro_api()

df = pro.cyq_perf(ts_code='600000.SH', start_date='20220101', end_date='20220429')

```

数据样例

```
      ts_code trade_date his_low his_high cost_5pct cost_95pct weight_avg winner_rate
0   600000.SH   20220429    0.72    12.16      8.18      11.34       9.76        3.52
1   600000.SH   20220428    0.72    12.16      8.24      11.34       9.76        3.08
2   600000.SH   20220427    0.72    12.16      8.30      11.34       9.76        1.71
3   600000.SH   20220426    0.72    12.16      8.34      11.34       9.76        2.02
4   600000.SH   20220425    0.72    12.16      8.36      11.34       9.77        1.44
..        ...        ...     ...      ...       ...        ...        ...         ...
72  600000.SH   20220110    0.72    12.16      8.60      11.36       9.89        7.62
73  600000.SH   20220107    0.72    12.16      8.60      11.36       9.89        7.59
74  600000.SH   20220106    0.72    12.16      8.60      11.36       9.89        3.92
75  600000.SH   20220105    0.72    12.16      8.60      11.36       9.89        5.65
76  600000.SH   20220104    0.72    12.16      8.60      11.36       9.89        3.93

```

### reference/接口文档/每日结算参数.md

# 每日结算参数

**文档ID**: 141
**原始链接**: https://tushare.pro/document/2?doc_id=141

---

## 结算参数

接口：fut_settle描述：获取每日结算参数数据，包括交易和交割费率等限量：单次最大返回1600行数据，可根据日期循环，总量不限制积分：用户需要至少2000积分才可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期 （trade_date/ts_code至少需要输入一个参数）</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>合约代码</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期(YYYYMMDD格式，下同)</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>N</td>
<td>交易所代码</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>合约代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>settle</td>
<td>float</td>
<td>Y</td>
<td>结算价</td>
</tr>
<tr>
<td>trading_fee_rate</td>
<td>float</td>
<td>Y</td>
<td>交易手续费率</td>
</tr>
<tr>
<td>trading_fee</td>
<td>float</td>
<td>Y</td>
<td>交易手续费</td>
</tr>
<tr>
<td>delivery_fee</td>
<td>float</td>
<td>Y</td>
<td>交割手续费</td>
</tr>
<tr>
<td>b_hedging_margin_rate</td>
<td>float</td>
<td>Y</td>
<td>买套保交易保证金率</td>
</tr>
<tr>
<td>s_hedging_margin_rate</td>
<td>float</td>
<td>Y</td>
<td>卖套保交易保证金率</td>
</tr>
<tr>
<td>long_margin_rate</td>
<td>float</td>
<td>Y</td>
<td>买投机交易保证金率</td>
</tr>
<tr>
<td>short_margin_rate</td>
<td>float</td>
<td>Y</td>
<td>卖投机交易保证金率</td>
</tr>
<tr>
<td>offset_today_fee</td>
<td>float</td>
<td>N</td>
<td>平今仓手续率</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>N</td>
<td>交易所</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api('your token')

df = pro.fut_settle(trade_date='20181114', exchange='SHFE')

```

数据示例

```
    ts_code     trade_date    settle  trading_fee_rate  trading_fee  \
0    CU1811.SHF   20181114  48840.00             0.050           0.0   
1    CU1812.SHF   20181114  48990.00             0.050           0.0   
2    CU1901.SHF   20181114  48980.00             0.050           0.0   
3    CU1902.SHF   20181114  48980.00             0.050           0.0   
4    CU1903.SHF   20181114  49020.00             0.050           0.0   
5    CU1904.SHF   20181114  49040.00             0.050           0.0   
6    CU1905.SHF   20181114  49150.00             0.050           0.0   
7    CU1906.SHF   20181114  49260.00             0.050           0.0   
8    CU1907.SHF   20181114  49200.00             0.050           0.0   
9    CU1908.SHF   20181114  49370.00             0.050           0.0   
10   CU1909.SHF   20181114  49350.00             0.050           0.0   
11   CU1910.SHF   20181114  49490.00             0.050           0.0   
12   AL1811.SHF   20181114  13695.00             0.000           3.0   
13   AL1812.SHF   20181114  13770.00             0.000           3.0   
14   AL1901.SHF   20181114  13775.00             0.000           3.0   
15   AL1902.SHF   20181114  13810.00             0.000           3.0   
16   AL1903.SHF   20181114  13860.00             0.000           3.0   
17   AL1904.SHF   20181114  13905.00             0.000           3.0   
18   AL1905.SHF   20181114  13950.00             0.000           3.0   
19   AL1906.SHF   20181114  13965.00             0.000           3.0   
20   AL1907.SHF   20181114  14015.00             0.000           3.0 

     delivery_fee  b_hedging_margin_rate  s_hedging_margin_rate  \
0            2.00                   0.20                   0.20   
1            2.00                   0.10                   0.10   
2            2.00                   0.07                   0.07   
3            2.00                   0.07                   0.07   
4            2.00                   0.07                   0.07   
5            2.00                   0.07                   0.07   
6            2.00                   0.07                   0.07   
7            2.00                   0.07                   0.07   
8            2.00                   0.07                   0.07   
9            2.00                   0.07                   0.07   
10           2.00                   0.07                   0.07   
11           2.00                   0.07                   0.07   
12           2.00                   0.20                   0.20   
13           2.00                   0.10                   0.10   
14           2.00                   0.07                   0.07   
15           2.00                   0.07                   0.07   
16           2.00                   0.07                   0.07   
17           2.00                   0.07                   0.07   
18           2.00                   0.07                   0.07   
19           2.00                   0.07                   0.07   
20           2.00                   0.07                   0.07 

     long_margin_rate  short_margin_rate  
0                0.20               0.20  
1                0.10               0.10  
2                0.07               0.07  
3                0.07               0.07  
4                0.07               0.07  
5                0.07               0.07  
6                0.07               0.07  
7                0.07               0.07  
8                0.07               0.07  
9                0.07               0.07  
10               0.07               0.07  
11               0.07               0.07  
12               0.20               0.20  
13               0.10               0.10  
14               0.07               0.07  
15               0.07               0.07  
16               0.07               0.07  
17               0.07               0.07  
18               0.07               0.07  
19               0.07               0.07  
20               0.07               0.07

```

### reference/接口文档/每日股本(盘前).md

# 每日股本（盘前）

**文档ID**: 329
**原始链接**: https://tushare.pro/document/2?doc_id=329

---

## 股本情况（盘前）

接口：stk_premarket描述：每日开盘前获取当日股票的股本情况，包括总股本和流通股本，涨跌停价格等。限量：单次最大8000条数据，可循环提取权限：与积分无关，需单独开权限

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期(YYYYMMDD格式，下同)</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS股票代码</td>
</tr>
<tr>
<td>total_share</td>
<td>float</td>
<td>Y</td>
<td>总股本（万股）</td>
</tr>
<tr>
<td>float_share</td>
<td>float</td>
<td>Y</td>
<td>流通股本（万股）</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>昨日收盘价</td>
</tr>
<tr>
<td>up_limit</td>
<td>float</td>
<td>Y</td>
<td>今日涨停价</td>
</tr>
<tr>
<td>down_limit</td>
<td>float</td>
<td>Y</td>
<td>今日跌停价</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

#获取某一日盘前所有股票当日的最新股本
df = pro.stk_premarket(trade_date='20240603')


```

数据示例

```
    trade_date    ts_code  total_share  float_share pre_close up_limit down_limit
0      20240603  001387.SZ   17778.8000    4355.7297    17.000   18.700     15.300
1      20240603  600460.SH  166407.1845  166407.1845    18.790   20.670     16.910
2      20240603  603052.SH   13484.8000    4096.4000    30.270   33.300     27.240
3      20240603  603269.SH   22053.6977   22053.6977    10.140   11.150      9.130
4      20240603  001339.SZ   24974.4000    7157.2575    29.210   32.130     26.290
...         ...        ...          ...          ...       ...      ...        ...
5335   20240603  603567.SH   94196.3592   93954.0524    12.340   13.570     11.110
5336   20240603  301188.SZ   23245.0244   15044.4508    17.740   21.290     14.190
5337   20240603  603939.SH  101057.9797  100811.6102    45.060   49.570     40.550
5338   20240603  300441.SZ   65225.6868   63480.0236     6.460    7.750      5.170
5339   20240603  920002.BJ    3175.2120     475.0000      None   77.840     41.920

```

### reference/接口文档/沪深市场每日交易统计.md

# 沪深市场每日交易统计

**文档ID**: 215
**原始链接**: https://tushare.pro/document/2?doc_id=215

---

## 市场交易统计

接口：daily_info描述：获取交易所股票交易统计，包括各板块明细限量：单次最大4000，可循环获取，总量不限制权限：用户积600积分可调取， 频次有限制，积分越高每分钟调取频次越高，5000积分以上频次相对较高，积分获取方法请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（YYYYMMDD格式，下同）</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>板块代码（请参阅下方列表）</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>N</td>
<td>股票市场（SH上交所 SZ深交所）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>fields</td>
<td>str</td>
<td>N</td>
<td>指定提取字段</td>
</tr>
</tbody></table>
<table>
<thead>
<tr>
<th>板块代码（TS_CODE）</th>
<th>板块名称（TS_NAME）</th>
<th>数据开始日期</th>
</tr>
</thead>
<tbody><tr>
<td>SZ_MARKET</td>
<td>深圳市场</td>
<td>20041231</td>
</tr>
<tr>
<td>SZ_MAIN</td>
<td>深圳主板</td>
<td>20081231</td>
</tr>
<tr>
<td>SZ_A</td>
<td>深圳A股</td>
<td>20080103</td>
</tr>
<tr>
<td>SZ_B</td>
<td>深圳B股</td>
<td>20080103</td>
</tr>
<tr>
<td>SZ_GEM</td>
<td>创业板</td>
<td>20091030</td>
</tr>
<tr>
<td>SZ_SME</td>
<td>中小企业板</td>
<td>20040602</td>
</tr>
<tr>
<td>SZ_FUND</td>
<td>深圳基金市场</td>
<td>20080103</td>
</tr>
<tr>
<td>SZ_FUND_ETF</td>
<td>深圳基金ETF</td>
<td>20080103</td>
</tr>
<tr>
<td>SZ_FUND_LOF</td>
<td>深圳基金LOF</td>
<td>20080103</td>
</tr>
<tr>
<td>SZ_FUND_CEF</td>
<td>深圳封闭基金</td>
<td>20080103</td>
</tr>
<tr>
<td>SZ_FUND_SF</td>
<td>深圳分级基金</td>
<td>20080103</td>
</tr>
<tr>
<td>SZ_BOND</td>
<td>深圳债券</td>
<td>20080103</td>
</tr>
<tr>
<td>SZ_BOND_CN</td>
<td>深圳债券现券</td>
<td>20080103</td>
</tr>
<tr>
<td>SZ_BOND_REP</td>
<td>深圳债券回购</td>
<td>20080103</td>
</tr>
<tr>
<td>SZ_BOND_ABS</td>
<td>深圳债券ABS</td>
<td>20080103</td>
</tr>
<tr>
<td>SZ_BOND_GOV</td>
<td>深圳国债</td>
<td>20080103</td>
</tr>
<tr>
<td>SZ_BOND_ENT</td>
<td>深圳企业债</td>
<td>20080103</td>
</tr>
<tr>
<td>SZ_BOND_COR</td>
<td>深圳公司债</td>
<td>20080103</td>
</tr>
<tr>
<td>SZ_BOND_CB</td>
<td>深圳可转债</td>
<td>20080103</td>
</tr>
<tr>
<td>SZ_WR</td>
<td>深圳权证</td>
<td>20080103</td>
</tr>
<tr>
<td>----</td>
<td>----</td>
<td>---</td>
</tr>
<tr>
<td>SH_MARKET</td>
<td>上海市场</td>
<td>20190102</td>
</tr>
<tr>
<td>SH_A</td>
<td>上海A股</td>
<td>19910102</td>
</tr>
<tr>
<td>SH_B</td>
<td>上海B股</td>
<td>19920221</td>
</tr>
<tr>
<td>SH_STAR</td>
<td>科创板</td>
<td>20190722</td>
</tr>
<tr>
<td>SH_REP</td>
<td>股票回购</td>
<td>20190102</td>
</tr>
<tr>
<td>SH_FUND</td>
<td>上海基金市场</td>
<td>19901219</td>
</tr>
<tr>
<td>SH_FUND_ETF</td>
<td>上海基金ETF</td>
<td>19901219</td>
</tr>
<tr>
<td>SH_FUND_LOF</td>
<td>上海基金LOF</td>
<td>19901219</td>
</tr>
<tr>
<td>SH_FUND_REP</td>
<td>上海基金回购</td>
<td>19901219</td>
</tr>
<tr>
<td>SH_FUND_CEF</td>
<td>上海封闭式基金</td>
<td>19901219</td>
</tr>
<tr>
<td>SH_FUND_METF</td>
<td>上海交易型货币基金</td>
<td>19901219</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>市场代码</td>
</tr>
<tr>
<td>ts_name</td>
<td>str</td>
<td>Y</td>
<td>市场名称</td>
</tr>
<tr>
<td>com_count</td>
<td>int</td>
<td>Y</td>
<td>挂牌数</td>
</tr>
<tr>
<td>total_share</td>
<td>float</td>
<td>Y</td>
<td>总股本（亿股）</td>
</tr>
<tr>
<td>float_share</td>
<td>float</td>
<td>Y</td>
<td>流通股本（亿股）</td>
</tr>
<tr>
<td>total_mv</td>
<td>float</td>
<td>Y</td>
<td>总市值（亿元）</td>
</tr>
<tr>
<td>float_mv</td>
<td>float</td>
<td>Y</td>
<td>流通市值（亿元）</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>交易金额（亿元）</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>成交量（亿股）</td>
</tr>
<tr>
<td>trans_count</td>
<td>int</td>
<td>Y</td>
<td>成交笔数（万笔）</td>
</tr>
<tr>
<td>pe</td>
<td>float</td>
<td>Y</td>
<td>平均市盈率</td>
</tr>
<tr>
<td>tr</td>
<td>float</td>
<td>Y</td>
<td>换手率（％），注：深交所暂无此列</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>Y</td>
<td>交易所（SH上交所 SZ深交所）</td>
</tr>
</tbody></table>
接口示例

```

#获取深圳市场20200320各板块交易数据
df = pro.daily_info(trade_date='20200320', exchange='SZ')

#获取深圳和上海市场20200320各板块交易指定字段的数据
df = pro.daily_info(trade_date='20200320', exchange='SZ,SH', fields='trade_date,ts_name,pe')

```

数据示例

```
    trade_date    ts_code ts_name  com_count  total_share  float_share  \
0   20200320     SZ_GME     创业板        802      4124.04      3159.24   
1   20200320    SZ_MAIN    深市主板        470      8177.40      7176.03   
2   20200320  SZ_MARKET    深圳市场       2220     21657.12     17674.90   
3   20200320     SZ_SME   中小企业板        948      9355.67      7339.62   

    total_mv   float_mv   amount     vol  trans_count     pe    tr exchange  
0   66494.71   44955.24  1475.76   99.65        830.0  50.37   NaN       SZ  
1   70732.59   62551.44   961.92  102.30        554.0  16.12   NaN       SZ  
2  236813.99  184009.16  4363.01     NaN          NaN  25.46  2.18       SZ  
3   99586.67   76502.47  1925.32  179.21       1208.0  27.74   NaN       SZ  
```

### reference/接口文档/沪深港通股票列表.md

# 沪深港通股票列表

**文档ID**: 398
**原始链接**: https://tushare.pro/document/2?doc_id=398

---

## 沪深港通股票列表

接口：stock_hsgt，可以通过数据工具调试和查看数据。描述：获取沪深港通股票列表权限：3000积分起提示：每天上午9:20更新，单次请求最大返回2000行数据，可根据类型循环提取,本接口数据从20250812开始

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（格式：YYYYMMDD）</td>
</tr>
<tr>
<td>type</td>
<td>str</td>
<td>Y</td>
<td>类型（参考下表）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始时间</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束时间</td>
</tr>
</tbody></table>
类型说明如下：

<table>
<thead>
<tr>
<th>类型</th>
<th>类型名称</th>
</tr>
</thead>
<tbody><tr>
<td>HK_SZ</td>
<td>深股通(港&gt;深)</td>
</tr>
<tr>
<td>SZ_HK</td>
<td>港股通(深&gt;港)</td>
</tr>
<tr>
<td>HK_SH</td>
<td>沪股通(港&gt;沪)</td>
</tr>
<tr>
<td>SH_HK</td>
<td>港股通(沪&gt;港)</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>type</td>
<td>str</td>
<td>Y</td>
<td>类型</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>type_name</td>
<td>str</td>
<td>Y</td>
<td>类型名称</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

#获取20250813日深股通的股票列表
df = pro.stock_hsgt(trade_date='20250813',type='HK_SZ')


```

数据样例

```
             ts_code trade_date   type     name type_name
0    001258.SZ   20250813  HK_SZ     立新能源  深股通(港>深)
1     00019.HK   20250813  SZ_HK  太古股份公司A  港股通(深>港)
2    000513.SZ   20250813  HK_SZ     丽珠集团  深股通(港>深)
3    002044.SZ   20250813  HK_SZ     美年健康  深股通(港>深)
4    000338.SZ   20250813  HK_SZ     潍柴动力  深股通(港>深)
..         ...        ...    ...      ...       ...
995  300206.SZ   20250813  HK_SZ     理邦仪器  深股通(港>深)
996   02331.HK   20250813  SH_HK       李宁  港股通(沪>港)
997   01855.HK   20250813  SH_HK     中庆股份  港股通(沪>港)
998  300726.SZ   20250813  HK_SZ     宏达电子  深股通(港>深)
999   06127.HK   20250813  SH_HK     昭衍新药  港股通(沪>港)

```

### reference/接口文档/沪深股通十大成交股.md

# 沪深股通十大成交股

**文档ID**: 48
**原始链接**: https://tushare.pro/document/2?doc_id=48

---

## 沪深股通十大成交股

接口：hsgt_top10描述：获取沪股通、深股通每日前十大成交详细数据，每天18~20点之间完成当日更新

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码（二选一）</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（二选一）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>market_type</td>
<td>str</td>
<td>N</td>
<td>市场类型（1：沪市 3：深市）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>交易日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>股票代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>股票名称</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>收盘价</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>涨跌额</td>
</tr>
<tr>
<td>rank</td>
<td>int</td>
<td>资金排名</td>
</tr>
<tr>
<td>market_type</td>
<td>str</td>
<td>市场类型（1：沪市 3：深市）</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>成交金额（元）</td>
</tr>
<tr>
<td>net_amount</td>
<td>float</td>
<td>净成交金额（元）</td>
</tr>
<tr>
<td>buy</td>
<td>float</td>
<td>买入金额（元）</td>
</tr>
<tr>
<td>sell</td>
<td>float</td>
<td>卖出金额（元）</td>
</tr>
</tbody></table>
接口用法

```
pro = ts.pro_api()

pro.hsgt_top10(trade_date='20180725', market_type='1')

```

或者

```

pro.query('hsgt_top10', ts_code='600519.SH', start_date='20180701', end_date='20180725')

```

数据样例

```
  trade_date    ts_code  name       close  change  rank  market_type  \
0   20180725  600009.SH  上海机场   62.69    2.0677     9            1   
1   20180725  600019.SH  宝钢股份    8.62    0.9368     7            1   
2   20180725  600036.SH  招商银行   28.22    1.6937    10            1   
3   20180725  600276.SH  恒瑞医药   71.89    1.2393     5            1   
4   20180725  600519.SH  贵州茅台  743.81   -0.2133     2            1   
5   20180725  600585.SH  海螺水泥   38.23   -0.4427     3            1   
6   20180725  600690.SH  青岛海尔   18.09    0.0000     8            1   
7   20180725  600887.SH  伊利股份   27.54   -1.7131     6            1   
8   20180725  601318.SH  中国平安   62.16    0.6803     1            1   
9   20180725  601888.SH  中国国旅   74.19    5.5184     4            1   

        amount   net_amount          buy         sell  
0  240958518.0   31199144.0  136078831.0  104879687.0  
1  245582396.0   81732606.0  163657501.0   81924895.0  
2  240655550.0  142328622.0  191492086.0   49163464.0  
3  329472455.0  -71519443.0  128976506.0  200495949.0  
4  508590993.0  226149667.0  367370330.0  141220663.0  
5  357946144.0   51215890.0  204581017.0  153365127.0  
6  243840019.0  -55595149.0   94122435.0  149717584.0  
7  296552611.0  -40273759.0  128139426.0  168413185.0  
8  534002916.0  287838388.0  410920652.0  123082264.0  
9  342115066.0  -63262966.0  139426050.0  202689016.0

```

### reference/接口文档/沪深股通持股明细.md

# 沪深股通持股明细

**文档ID**: 188
**原始链接**: https://tushare.pro/document/2?doc_id=188

---

## 沪深港股通持股明细

接口：hk_hold，可以通过数据工具调试和查看数据。描述：获取沪深港股通持股明细，数据来源港交所。限量：单次最多提取3800条记录，可循环调取，总量不限制积分：用户积120积分可调取试用，2000积分可正常使用，单位分钟有流控，积分越高流量越大，请自行提高积分，具体请参阅积分获取办法

说明：交易所于从2024年8月20开始停止发布北向资金数据

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>code</td>
<td>str</td>
<td>N</td>
<td>交易所代码</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>N</td>
<td>类型：SH沪股通（北向）SZ深股通（北向）HK港股通（南向持股）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>code</td>
<td>str</td>
<td>Y</td>
<td>原始代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>vol</td>
<td>int</td>
<td>Y</td>
<td>持股数量(股)</td>
</tr>
<tr>
<td>ratio</td>
<td>float</td>
<td>Y</td>
<td>持股占比（%），占已发行股份百分比</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>Y</td>
<td>类型：SH沪股通SZ深股通HK港股通</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

#获取单日全部持股
df = pro.hk_hold(trade_date='20190625')

#获取单日交易所所有持股
df = pro.hk_hold(trade_date='20190625', exchange='SH')


```

数据示例

```
      code  trade_date    ts_code      name        vol  ratio exchange
0     90000   20190625  600000.SH  浦发银行  443245164   1.57       SH
1     90004   20190625  600004.SH  白云机场  155708039   7.52       SH
2     90006   20190625  600006.SH  东风汽车     601353   0.03       SH
3     90007   20190625  600007.SH  中国国贸   17604694   1.74       SH
4     90008   20190625  600008.SH  首创股份   49944370   1.03       SH
5     90009   20190625  600009.SH  上海机场  288832383  26.41       SH
6     90010   20190625  600010.SH  包钢股份  324923948   1.02       SH
7     90011   20190625  600011.SH  华能国际   58734656   0.55       SH
8     90012   20190625  600012.SH  皖通高速   24047942   2.06       SH
9     90015   20190625  600015.SH  华夏银行  121539342   0.94       SH
10    90016   20190625  600016.SH  民生银行  541638767   1.52       SH
11    90017   20190625  600017.SH   日照港   32949908   1.07       SH
12    90018   20190625  600018.SH  上港集团   74011645   0.31       SH
13    90019   20190625  600019.SH  宝钢股份  511044106   2.31       SH
14    90020   20190625  600020.SH  中原高速   12439016   0.55       SH
15    90021   20190625  600021.SH  上海电力    2882596   0.13       SH
16    90023   20190625  600023.SH  浙能电力   38130882   0.28       SH
17    90025   20190625  600025.SH  华能水电  280356836   3.14       SH
18    90026   20190625  600026.SH  中远海能   81911786   2.99       SH
19    90027   20190625  600027.SH  华电国际   65877064   0.94       SH
20    90028   20190625  600028.SH  中国石化  709509578   0.74       SH

```

### reference/接口文档/涨停最强板块统计.md

# 涨停最强板块统计

**文档ID**: 357
**原始链接**: https://tushare.pro/document/2?doc_id=357

---

## 最强板块统计

接口：limit_cpt_list描述：获取每天涨停股票最多最强的概念板块，可以分析强势板块的轮动，判断资金动向限量：单次最大2000行数据，可根据股票代码或者日期循环提取全部积分：8000积分以上每分钟500次，每天总量不限制，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（格式：YYYYMMDD，下同）</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>板块代码</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>板块代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>板块名称</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>days</td>
<td>int</td>
<td>Y</td>
<td>上榜天数</td>
</tr>
<tr>
<td>up_stat</td>
<td>str</td>
<td>Y</td>
<td>连板高度</td>
</tr>
<tr>
<td>cons_nums</td>
<td>int</td>
<td>Y</td>
<td>连板家数</td>
</tr>
<tr>
<td>up_nums</td>
<td>str</td>
<td>Y</td>
<td>涨停家数</td>
</tr>
<tr>
<td>pct_chg</td>
<td>float</td>
<td>Y</td>
<td>涨跌幅%</td>
</tr>
<tr>
<td>rank</td>
<td>str</td>
<td>Y</td>
<td>板块热点排名</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

df = pro.limit_cpt_list(trade_date='20241127')

```

数据样例

```
      ts_code    name      trade_date  days up_stat  cons_nums  up_nums pct_chg  rank
0   885728.TI    人工智能   20241127    18    9天7板         9       27  2.8608     1
1   885420.TI    电子商务   20241127     6    9天7板        11       25  1.8973     2
2   885806.TI    华为概念   20241127    34  18天14板         6       21  2.4648     3
3   885418.TI  文化传媒概念   20241127     2    9天7板         6       18  3.5207     4
4   885976.TI    数字经济   20241127     4    9天7板         6       17  2.8993     5
5   885788.TI    网络直播   20241127     6    9天7板         9       17  2.5367     6
6   886019.TI  AIGC概念   20241127     1    9天7板         5       16  4.3615     7
7   885756.TI    芯片概念   20241127     1    7天7板         7       16  2.4840     8
8   885642.TI    跨境电商   20241127     6    9天7板        10       16  2.1974     9
9   885517.TI   机器人概念   20241127    14    6天6板         7       16  2.1272    10
10  885929.TI    专精特新   20241127     8    7天7板         4       16  2.0335    11
11  885709.TI    虚拟现实   20241127     1    9天7板         4       15  3.4553    12
12  885934.TI     元宇宙   20241127     1    9天7板         4       14  3.9264    13
13  885757.TI     区块链   20241127     1  18天14板         5       14  3.1271    14
14  885413.TI      创投   20241127     3  18天14板         7       14  1.7311    15
15  885779.TI    腾讯概念   20241127     1    9天7板         4       13  3.3722    16
16  885876.TI    网红经济   20241127     1    9天7板         5       12  2.9002    17
17  885494.TI    一带一路   20241127     2    9天7板         1       12  1.3427    18
18  885950.TI   虚拟数字人   20241127     1    9天7板         3       11  4.1545    19
19  886013.TI      信创   20241127     2    9天7板         6       11  3.2298    20

```

### reference/接口文档/涨停股票连板天梯.md

# 涨停股票连板天梯

**文档ID**: 356
**原始链接**: https://tushare.pro/document/2?doc_id=356

---

## 连板天梯

接口：limit_step描述：获取每天连板个数晋级的股票，可以分析出每天连续涨停进阶个数，判断强势热度限量：单次最大2000行数据，可根据股票代码或者日期循环提取全部积分：8000积分以上每分钟500次，每天总量不限制，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（格式：YYYYMMDD，下同）</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>nums</td>
<td>str</td>
<td>N</td>
<td>连板次数，支持多个输入，例如nums='2,3'</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>名称</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>nums</td>
<td>str</td>
<td>Y</td>
<td>连板次数</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

df = pro.limit_step(trade_date='20241125')

```

数据样例

```
    ts_code        name trade_date nums
0   000833.SZ  粤桂股份   20241125   11
1   002611.SZ  东方精工   20241125    8
2   600800.SH  渤海化学   20241125    7
3   000801.SZ  四川九洲   20241125    6
4   600889.SH  南京化纤   20241125    6
5   000615.SZ  ST美谷   20241125    5
6   001229.SZ  魅视科技   20241125    5
7   002095.SZ   生意宝   20241125    5
8   002403.SZ   爱仕达   20241125    5
9   600470.SH  六国化工   20241125    5
10  603015.SH  弘讯科技   20241125    5
11  603527.SH  众源新材   20241125    5
12  002103.SZ  广博股份   20241125    4
13  002175.SZ  东方智造   20241125    4
14  002467.SZ   二六三   20241125    4
15  002741.SZ  光华科技   20241125    4
16  002862.SZ  实丰文化   20241125    4
17  003036.SZ  泰坦股份   20241125    4
18  603377.SH  ST东时   20241125    4
19  000573.SZ  粤宏远A   20241125    3
20  002155.SZ  湖南黄金   20241125    3
21  300822.SZ  贝仕达克   20241125    3
22  600105.SH  永鼎股份   20241125    3
23  600405.SH   动力源   20241125    3
24  600410.SH  华胜天成   20241125    3
25  600979.SH  广安爱众   20241125    3
26  000548.SZ  湖南投资   20241125    2
27  000695.SZ  滨海能源   20241125    2
28  000803.SZ  山高环能   20241125    2
29  002045.SZ  国光电器   20241125    2
30  002054.SZ  德美化工   20241125    2
31  002117.SZ  东港股份   20241125    2
32  002638.SZ  勤上股份   20241125    2
33  002640.SZ   跨境通   20241125    2
34  002658.SZ   雪迪龙   20241125    2
35  002820.SZ   桂发祥   20241125    2
36  002877.SZ  智能自控   20241125    2
37  003005.SZ   竞业达   20241125    2
38  300220.SZ  金运激光   20241125    2
39  600228.SH  返利科技   20241125    2
40  600333.SH  长春燃气   20241125    2
41  600615.SH  丰华股份   20241125    2
42  600775.SH  南京熊猫   20241125    2
43  601133.SH  柏诚股份   20241125    2
44  603026.SH  石大胜华   20241125    2
45  603359.SH  东珠生态   20241125    2
46  603585.SH  苏利股份   20241125    2
47  603655.SH  朗博科技   20241125    2
48  603843.SH  正平股份   20241125    2

```

### reference/接口文档/涨跌停和炸板数据.md

# 涨跌停和炸板数据

**文档ID**: 298
**原始链接**: https://tushare.pro/document/2?doc_id=298

---

## 涨跌停列表（新）

接口：limit_list_d描述：获取A股每日涨跌停、炸板数据情况，数据从2020年开始（不提供ST股票的统计）限量：单次最大可以获取2500条数据，可通过日期或者股票循环提取积分：5000积分每分钟可以请求200次每天总量1万次，8000积分以上每分钟500次每天总量不限制，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>limit_type</td>
<td>str</td>
<td>N</td>
<td>涨跌停类型（U涨停D跌停Z炸板）</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>N</td>
<td>交易所（SH上交所SZ深交所BJ北交所）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>industry</td>
<td>str</td>
<td>Y</td>
<td>所属行业</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘价</td>
</tr>
<tr>
<td>pct_chg</td>
<td>float</td>
<td>Y</td>
<td>涨跌幅</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交额</td>
</tr>
<tr>
<td>limit_amount</td>
<td>float</td>
<td>Y</td>
<td>板上成交金额(成交价格为该股票跌停价的所有成交额的总和，涨停无此数据)</td>
</tr>
<tr>
<td>float_mv</td>
<td>float</td>
<td>Y</td>
<td>流通市值</td>
</tr>
<tr>
<td>total_mv</td>
<td>float</td>
<td>Y</td>
<td>总市值</td>
</tr>
<tr>
<td>turnover_ratio</td>
<td>float</td>
<td>Y</td>
<td>换手率</td>
</tr>
<tr>
<td>fd_amount</td>
<td>float</td>
<td>Y</td>
<td>封单金额（以涨停价买入挂单的资金总量）</td>
</tr>
<tr>
<td>first_time</td>
<td>str</td>
<td>Y</td>
<td>首次封板时间（跌停无此数据）</td>
</tr>
<tr>
<td>last_time</td>
<td>str</td>
<td>Y</td>
<td>最后封板时间</td>
</tr>
<tr>
<td>open_times</td>
<td>int</td>
<td>Y</td>
<td>炸板次数(跌停为开板次数)</td>
</tr>
<tr>
<td>up_stat</td>
<td>str</td>
<td>Y</td>
<td>涨停统计（N/T T天有N次涨停）</td>
</tr>
<tr>
<td>limit_times</td>
<td>int</td>
<td>Y</td>
<td>连板数（个股连续封板数量）</td>
</tr>
<tr>
<td>limit</td>
<td>str</td>
<td>Y</td>
<td>D跌停U涨停Z炸板</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

df = pro.limit_list_d(trade_date='20220615', limit_type='U', fields='ts_code,trade_date,industry,name,close,pct_chg,open_times,up_stat,limit_times')

```

数据样例

```
     trade_date ts_code      industry   name  close pct_chg  open_times up_stat  limit_times
0    20220615  000017.SZ     交运设备   深中华A   3.65    9.94           0     1/1            1
1    20220615  000025.SZ     汽车服务  特  力Ａ  29.54   10.02           5   12/23            1
2    20220615  000498.SZ     工程建设   山东路桥  10.41   10.04           3     1/1            1
3    20220615  000502.SZ     房地产服    绿景退   0.69    9.52           2     3/3            3
4    20220615  000532.SZ     综合行业   华金资本  12.69    9.97           0     1/1            1
..        ...        ...      ...    ...    ...     ...         ...     ...          ...
56   20220615  603633.SH     消费电子   徕木股份  14.58   10.04           3     2/4            1
57   20220615  603668.SH     农牧饲渔   天马科技  18.22   10.02           0     2/2            2
58   20220615  603918.SH     互联网服   金桥信息   9.49    9.97           6     1/1            1
59   20220615  603963.SH       中药   大理药业  14.78    9.97           1     1/1            1
60   20220615  605068.SH     汽车零部   明新旭腾  29.03   10.00           1     2/2            2

```

### reference/接口文档/深圳市场每日交易情况.md

# 深圳市场每日交易情况

**文档ID**: 268
**原始链接**: https://tushare.pro/document/2?doc_id=268

---

## 深圳市场每日交易概况

接口：sz_daily_info描述：获取深圳市场每日交易概况限量：单次最大2000，可循环获取，总量不限制权限：用户积2000积分可调取， 频次有限制，积分越高每分钟调取频次越高，5000积分以上频次相对较高，积分获取方法请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（YYYYMMDD格式，下同）</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>板块代码</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
ts_code主要包括：

<table>
<thead>
<tr>
<th>板块代码（TS_CODE）</th>
<th>板块说明</th>
<th>数据开始日期</th>
</tr>
</thead>
<tbody><tr>
<td>股票</td>
<td>深圳市场股票总和</td>
<td>20080102</td>
</tr>
<tr>
<td>主板A股</td>
<td>深圳主板A股情况</td>
<td>20080102</td>
</tr>
<tr>
<td>主板B股</td>
<td>深圳主板B股情况</td>
<td>20080102</td>
</tr>
<tr>
<td>创业板A股</td>
<td>深圳创业板情况</td>
<td>20080102</td>
</tr>
<tr>
<td>基金</td>
<td>深圳市场基金总和</td>
<td>20080102</td>
</tr>
<tr>
<td>ETF</td>
<td>深圳ETF交易情况</td>
<td>20080102</td>
</tr>
<tr>
<td>LOF</td>
<td>深圳LOF交易情况</td>
<td>20080102</td>
</tr>
<tr>
<td>封闭式基金</td>
<td>深圳封闭式基金交易情况</td>
<td>20080102</td>
</tr>
<tr>
<td>基础设施基金</td>
<td>深圳RETIS基金交易情况</td>
<td>20210621</td>
</tr>
<tr>
<td>债券</td>
<td>深圳债券市场总和</td>
<td>20080102</td>
</tr>
<tr>
<td>债券现券</td>
<td>深圳现券交易情况</td>
<td>20080102</td>
</tr>
<tr>
<td>债券回购</td>
<td>深圳债券回购交易情况</td>
<td>20080102</td>
</tr>
<tr>
<td>ABS</td>
<td>深圳ABS交易情况</td>
<td>20080102</td>
</tr>
<tr>
<td>期权</td>
<td>深圳期权总和</td>
<td>20080102</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td></td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>市场类型</td>
</tr>
<tr>
<td>count</td>
<td>int</td>
<td>Y</td>
<td>股票个数</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交金额</td>
</tr>
<tr>
<td>vol</td>
<td>None</td>
<td>Y</td>
<td>成交量</td>
</tr>
<tr>
<td>total_share</td>
<td>float</td>
<td>Y</td>
<td>总股本</td>
</tr>
<tr>
<td>total_mv</td>
<td>float</td>
<td>Y</td>
<td>总市值</td>
</tr>
<tr>
<td>float_share</td>
<td>float</td>
<td>Y</td>
<td>流通股票</td>
</tr>
<tr>
<td>float_mv</td>
<td>float</td>
<td>Y</td>
<td>流通市值</td>
</tr>
</tbody></table>
接口示例

```

#获取深圳市场20200320交易数据
df = pro.sz_daily_info(trade_date='20200320')

#获取深圳市场交易情况
df = pro.sz_daily_info(trade_date='20200320', ts_code='股票')

```

数据示例

```
        trade_date ts_code  count           amount          vol            total_share           total_mv                       float_share           float_mv
0    20200320     ABS    541     504804930.72      4843368     5004918501.00    472061975980.53     5004918501.00    472061975980.53
1    20200320     ETF     86   10960679423.49   8003777630    99210471704.00    153213629317.87    99210471704.00    153213629317.87
2    20200320     LOF    249    1202089548.18   2029753496    42142809618.00     37448346544.52    42142809618.00     37448346544.52
3    20200320     中小板    948  192532630530.61  17921759322   935567938002.00   9958667914529.80   733962624249.00   7650247307737.14
4    20200320    主板A股    460   96090513214.35  10211776104   805063702685.00   7028091416467.25   705056618283.00   6210675551047.30
5    20200320    主板B股     46     102202260.47     18980673    12676603056.00     45168496735.09    12546456576.00     44469314083.06
6    20200320      债券   6558  170830629708.59   1386734301              None               None              None               None
7    20200320    债券回购     12   97006833500.00    970873520              None               None              None               None
8    20200320    债券现券   6005   73318991277.87    411017413   342674191457.00  34325230393533.29    17044369724.00   1754190029091.49
9    20200320    分级基金    208    1162654854.49   1242992337    42039852135.00     39427148230.75    42039852135.00     39427148230.75
10   20200320   创业板A股    802  147576399405.00   9965011014   412404300212.00   6649471689968.69   315924775647.00   4495524754972.39
11   20200320      基金    544   13326523128.60  11276535453   183401248132.00    230833320937.40   183401248132.00    230833320937.40
12   20200320   封闭式基金      1       1099302.43        11990        8114675.00       744196844.25        8114675.00       744196844.25
13   20200320      期权    128     388976963.00       447009              None               None              None               None
14   20200320      股票   2256  436301745410.43  38117527113  2165712543955.00  23681399517700.83  1767490474755.00  18400916927839.89
```

### reference/接口文档/深证易互动问答.md

# 深证易互动问答

**文档ID**: 367
**原始链接**: https://tushare.pro/document/2?doc_id=367

---

## 深证互动易

接口：irm_qa_sz，历史数据开始于2010年10月。描述：互动易是由深交所官方推出,供投资者与上市公司直接沟通的平台,一站式公司资讯汇集,提供第一手的互动问答、投资者关系信息、公司声音等内容。限量：单次请求最大返回3000行数据，可根据股票代码，日期等参数循环提取全部数据权限：用户后120积分可以试用，正式权限为10000积分，或申请单独开权限，请参考权限说明

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（格式YYYYMMDD，下同）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>pub_date</td>
<td>str</td>
<td>N</td>
<td>发布开始日期(格式：2025-06-03 16:43:03)</td>
</tr>
<tr>
<td>pub_date</td>
<td>str</td>
<td>N</td>
<td>发布结束日期(格式：2025-06-03 18:43:23)</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>公司名称</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>发布时间</td>
</tr>
<tr>
<td>q</td>
<td>str</td>
<td>Y</td>
<td>问题</td>
</tr>
<tr>
<td>a</td>
<td>str</td>
<td>Y</td>
<td>回复</td>
</tr>
<tr>
<td>pub_time</td>
<td>str</td>
<td>Y</td>
<td>答复时间</td>
</tr>
<tr>
<td>industry</td>
<td>str</td>
<td>Y</td>
<td>涉及行业</td>
</tr>
</tbody></table>
接口调用

```

pro = ts.pro_api()

#获取2025年2月12日深证互动易的问答文本
df = pro.irm_qa_sz(ann_date='20250212')

```

数据样例

```
     ts_code  name   trade_date                                                  q                                                  a             pub_time         industry
0   002254  泰和新材   20250212    请问宋总公司有无F12芳纶的研究成果，有无选择一家很有发展前途的公司并购重组，把公司做大做强。            您好，非常感谢您对公司的关注。公司正研发类似产品，以丰富公司的产品品类。谢谢！  2025-02-12 21:46:32              制造业
1   002122  汇洲智能   20250212                尊敬的董秘，能否回答一下，公司控股孙公司热热文化与幻方量化是否有合作？  您好，经核查，公司及控股公司热热文化与“幻方量化”无合作关系。《证券时报》和巨潮资讯网（ht...  2025-02-12 15:02:17              制造业
2   300675   建科院   20250212                 公司子公司雄安绿研智库有没深度参与部署雄安中心deepseek建模？               您好，公司及子公司雄安绿研智库有限公司未知悉问题所涉事项。感谢您的关注。  2025-02-12 18:31:18       科学研究和技术服务业
3   002531  天顺风能   20250212  朱总、咱公司德国的生产基地进展如何…？什么时候量产？咱公司脚踏实地稳步前行…是否打算向东盟扩...  投资者你好，德国基地建设顺利推进，具体投产时间以定期报告披露为准。目前公司暂无东盟生产基地以...  2025-02-12 17:59:40              制造业
4   301162  国能日新   20250212  尊敬的董秘您好，目前国内以DEEPSEEK为代表的人工智能快速发展，公司作为功率预测相关的服...  您好，DeepSeek国产开源大模型将为众多的行业应用在技术创新优化、成本控制和服务能力上带...  2025-02-12 17:34:33  信息传输、软件和信息技术服务业
5   300856  科思股份   20250212                      请问，截至2025年二月 10日公司的股东总数是多少？谢谢     尊敬的投资者，您好！截至2025年2月10日，公司股东人数为22,400余户。感谢您的关注！  2025-02-12 17:33:46              制造业
6   300558  贝达药业   20250212  请问贵公司最近股价离奇连续暴跌，公司是否存在重大经营问题未披露？\n另外，公司在药物研发上是...  您好！目前，公司生产经营活动一切正常，不存在应披露未披露事项。短期内股价受市场因素等影响而波...  2025-02-12 17:09:35              制造业
7   301399  英特科技   20250212                                       公司目前股东人数是多少？  您好，根据公司2024年第三季度报告，报告期末普通股股东总数为11,007户。公司股东户数将...  2025-02-12 16:02:15              制造业
8   300597  吉大通信   20250212                                你好，请问贵公司是否与阿里巴巴有合作？                          感谢您的关注！截至目前公司与阿里巴巴暂无直接合作。  2025-02-12 15:59:17  信息传输、软件和信息技术服务业
9   002926  华西证券   20250212                尊敬的董秘，请问截止2025年2月10日，最新的股东户数是多少，谢谢。            尊敬的投资者，公司在定期报告中披露股东人数，请留意公司定期报告。感谢您的关注。  2025-02-12 15:58:48              金融业
10  002480  新筑股份   20250212                           请问截止2025年2月10日，公司股东人数多少？                  您好，截止2025年2月10日，公司股东户数为32,833，谢谢。  2025-02-12 15:56:08              制造业
11  301125  腾亚精工   20250212                      请问，截至2025年二月 10日公司的股东总数是多少？谢谢  尊敬的投资者，您好，根据中国证券登记结算有限责任公司深圳分公司最新下发的股东名册，截至202...  2025-02-12 15:55:07              制造业
12  002203  海亮股份   20250212  董秘：贵司是国内同行业的头部企业，且在国际相关行业发展中拥有较强的竞争力地位。特别是近年来，...  您好！非常感谢您对公司的关注。公司股价受多重因素影响，存在短期不确定性。公司专注自身业务发展...  2025-02-12 17:02:11              制造业
13  003041  真爱美家   20250212                      请问，截至2025年二月 10日公司的股东总数是多少？谢谢  尊敬的投资者： 感谢您对真爱美家的关注！ 根据中证登最新数据，截至2025年2月10日，合并...  2025-02-12 15:53:38              制造业
14  002182  宝武镁业   20250212                        您好！请问截至2月10日收盘公司股东人数是多少，谢谢！                     您好,截至2025年2月10日的股东户数为59093,谢谢。  2025-02-12 15:52:07              制造业
15  300534  陇神戎发   20250212                       董秘您好，请问截止到2月10日公司股东人数是多少？谢谢。  尊敬的投资者您好！根据中国证券登记结算有限责任公司提供的数据，截止2025年2月10日公司股...  2025-02-12 15:48:30              制造业
16  300760  迈瑞医疗   20250212                         公司Ai应用是否可以接入或已经接入deepseek？  您好，谢谢关注。迈瑞致力于打造科室级应用的垂直大模型，从基座到垂直应用，这是发挥迈瑞临床优势...  2025-02-12 16:56:09              制造业
17  000785  居然智家   20250212  贵司除了在澳门，新加坡和柬埔寨有卖场，接下来几年里，还有打算在哪些地方开店的计划吗？能否透露...  尊敬的投资人您好，2024年公司先后在柬埔寨和澳门开设两家卖场，新加坡没有卖场。详情请关注公...  2025-02-12 15:35:57         租赁和商务服务业
18  002250  联化科技   20250212                               公司的空冷设备能不能应用于数据中心冷却？               您好！公司会积极增强研发实力和技术储备，做大做强公司业务。感谢您的关注！  2025-02-12 16:41:46              制造业
19  002387   维信诺   20250212                            公司现在，还有多少股民。重组进展到那个阶段了。  感谢您的关注。截至2025年2月10日，公司股东人数为74,343户。公司正在持续推进重大资...  2025-02-12 15:34:59              制造业
20  002250  联化科技   20250212                               贵司有没有接入Deepseek 大模型？  您好！公司暂未接入Deepseek，公司会积极增强研发实力和技术储备，做大做强公司业务。感谢...  2025-02-12 16:41:21              制造业
21  002567   唐人神   20250212                        董秘你好 请问公司2025年生猪完全养殖成本目标是多少  谢谢您的关注。公司始终致力于低成本生产体系建设，目前公司主要通过优化饲料配方、降低原料采购价...  2025-02-12 15:34:27              制造业
22  300989  蕾奥规划   20250212                      请问，截至2025年二月 10日公司的股东总数是多少？谢谢  尊敬的投资者，您好！截止至2025年2月10日，公司股东总户数9,267户，其中机构股东总户...  2025-02-12 15:30:46       科学研究和技术服务业
23  003031  中瓷电子   20250212  董秘辛苦了，精密陶瓷零部件用氧化铝、氮化铝核心材料和配套的金属化体系在如火如荼的半导体产业有...  尊敬的投资者，您好。公司精密陶瓷零部件是采用氧化铝、氮化铝等先进陶瓷经精密加工后制备的半导体...  2025-02-12 16:25:55              制造业

```

### reference/接口文档/温州民间借贷利率.md

# 温州民间借贷利率

**文档ID**: 173
**原始链接**: https://tushare.pro/document/2?doc_id=173

---

## 温州民间借贷利率

接口：wz_index描述：温州民间借贷利率，即温州指数限量：不限量，一次可取全部指标全部历史数据积分：用户需要积攒2000积分可调取，具体请参阅积分获取办法数据来源：温州指数网注：温州指数 ，即温州民间融资综合利率指数，该指数及时反映民间金融交易活跃度和交易价格。该指数样板数据主要采集于四个方面：由温州市设立的几百家企业测报点，把各自借入的民间资本利率通过各地方金融办不记名申报收集起来；对各小额贷款公司借出的利率进行加权平均；融资性担保公司如典当行在融资过程中的利率，由温州经信委和商务局负责测报；民间借贷服务中心的实时利率。这些利率进行加权平均，就得出了“温州指数”。它是温州民间融资利率的风向标。2012年12月7日，温州指数正式对外发布。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>N</td>
<td>日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>Y</td>
<td>日期</td>
</tr>
<tr>
<td>comp_rate</td>
<td>float</td>
<td>Y</td>
<td>温州民间融资综合利率指数 (%，下同)</td>
</tr>
<tr>
<td>center_rate</td>
<td>float</td>
<td>Y</td>
<td>民间借贷服务中心利率</td>
</tr>
<tr>
<td>micro_rate</td>
<td>float</td>
<td>Y</td>
<td>小额贷款公司放款利率</td>
</tr>
<tr>
<td>cm_rate</td>
<td>float</td>
<td>Y</td>
<td>民间资本管理公司融资价格</td>
</tr>
<tr>
<td>sdb_rate</td>
<td>float</td>
<td>Y</td>
<td>社会直接借贷利率</td>
</tr>
<tr>
<td>om_rate</td>
<td>float</td>
<td>Y</td>
<td>其他市场主体利率</td>
</tr>
<tr>
<td>aa_rate</td>
<td>float</td>
<td>Y</td>
<td>农村互助会互助金费率</td>
</tr>
<tr>
<td>m1_rate</td>
<td>float</td>
<td>Y</td>
<td>温州地区民间借贷分期限利率（一月期）</td>
</tr>
<tr>
<td>m3_rate</td>
<td>float</td>
<td>Y</td>
<td>温州地区民间借贷分期限利率（三月期）</td>
</tr>
<tr>
<td>m6_rate</td>
<td>float</td>
<td>Y</td>
<td>温州地区民间借贷分期限利率（六月期）</td>
</tr>
<tr>
<td>m12_rate</td>
<td>float</td>
<td>Y</td>
<td>温州地区民间借贷分期限利率（一年期）</td>
</tr>
<tr>
<td>long_rate</td>
<td>float</td>
<td>Y</td>
<td>温州地区民间借贷分期限利率（长期）</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

df = pro.wz_index(start_date='20180101', end_date='20190401')

```

数据样例

```
           date  comp_rate  center_rate  micro_rate  cm_rate  sdb_rate  om_rate  \
0    20180102      15.05        16.58       14.74     15.0     14.43    22.99   
1    20180103      15.58        14.72       15.59     15.0     14.43    22.99   
2    20180104      15.91        15.73       15.91     15.0     14.43    22.99   
3    20180105      15.26        17.19       13.89     15.0     14.23    23.02   
4    20180108      16.26        16.70       16.30     15.0     14.23    23.02   
5    20180109      16.42        19.01       17.14     15.0     14.23    23.02   
6    20180110      15.92        13.30       16.97     15.0     14.23    23.02   
7    20180111      15.98        15.57       15.47     15.0     14.23    23.02   
8    20180112      15.44        15.46       15.85     15.0     13.91    20.48   
9    20180115      15.27        13.82       16.38     15.0     13.91    20.48   
10   20180116      15.12        14.94       15.84     15.0     13.91    20.48   
11   20180117      15.13        14.13       14.34     15.0     13.91    20.48   
12   20180118      15.33        16.31       15.19     15.0     13.91    20.48   
13   20180119      15.36        13.97       17.09     15.0     14.19    22.27   
14   20180122      16.03        14.66       18.18     15.0     14.19    22.27   
15   20180123      16.18        14.57       18.29     15.0     14.19    22.27   
16   20180124      15.25        15.82       15.38     15.0     14.19    22.27   
17   20180125      15.17        16.12       15.90     15.0     14.19    22.27   
18   20180126      15.99        14.15       17.40     15.0     14.67    23.11   
19   20180129      16.02        14.08       15.17     15.0     14.67    23.11   

     aa_rate  m1_rate  m3_rate  m6_rate  m12_rate  long_rate  
0      12.26    17.35    16.72    14.87     12.97      15.78  
1      12.87    20.93    15.94    15.07     14.04      15.91  
2      14.11    20.79    16.33    15.12     14.23      16.22  
3      15.82    21.09    14.71    14.04     14.30      13.86  
4      15.22    21.35    18.79    13.42     15.02      13.88  
5      14.78    21.03    18.01    14.46     15.28      13.64  
6      14.56    21.24    17.94    14.19     14.42      13.27  
7      13.44    20.82    17.66    14.08     14.62      13.31  
8      15.66    19.70    15.14    15.33     13.27      15.71  
9      15.37    19.59    14.66    14.48     14.17      15.49  
10     13.32    18.30    17.20    14.73     13.52      14.97  
11     13.15    19.33    14.18    13.95     14.23      16.98  
12     13.28    19.99    14.60    14.23     14.06      17.46  
13     13.97    21.34    14.27    14.85     14.03      16.88  
14     15.79    20.81    17.37    14.88     14.08      16.03  
15     13.15    21.43    16.25    14.91     14.14      15.60  
16     12.48    21.41    15.48    14.88     13.58      16.07  
17     14.94    21.24    16.57    14.47     13.84      16.28  
18     14.71    21.34    15.13    15.52     14.61      15.08  
19     14.71    21.44    17.47    14.88     13.87      14.49 

```

### reference/接口文档/港股交易日历.md

# 港股交易日历

**文档ID**: 250
**原始链接**: https://tushare.pro/document/2?doc_id=250

---

## 港股交易日历

接口：hk_tradecal描述：获取交易日历限量：单次最大2000权限：用户积累2000积分才可调取

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>is_open</td>
<td>str</td>
<td>N</td>
<td>是否交易 '0'休市 '1'交易</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>cal_date</td>
<td>str</td>
<td>Y</td>
<td>日历日期</td>
</tr>
<tr>
<td>is_open</td>
<td>int</td>
<td>Y</td>
<td>是否交易 '0'休市 '1'交易</td>
</tr>
<tr>
<td>pretrade_date</td>
<td>str</td>
<td>Y</td>
<td>上一个交易日</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

df = pro.hk_tradecal(start_date='20200101', end_date='20200708')


```

数据示例

```
     cal_date     is_open pretrade_date
    0  20200708        1      20200707
    1  20200707        1      20200706
    2  20200706        1      20200703
    3  20200705        0      20200702
    4  20200704        0      20200702
    5  20200703        1      20200702
    6  20200702        1      20200630
    7  20200701        0      20200629
```

### reference/接口文档/港股分钟行情.md

# 港股分钟行情

**文档ID**: 304
**原始链接**: https://tushare.pro/document/2?doc_id=304

---

## 港股分钟行情

接口：hk_mins描述：港股分钟数据，支持1min/5min/15min/30min/60min行情，提供Python SDK和 http Restful API两种方式限量：单次最大8000行数据，可以通过股票代码和日期循环获取权限：120积分可以调取2次接口查看数据，正式权限请参阅权限说明。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码，e.g.00001.HK</td>
</tr>
<tr>
<td>freq</td>
<td>str</td>
<td>Y</td>
<td>分钟频度（1min/5min/15min/30min/60min）</td>
</tr>
<tr>
<td>start_date</td>
<td>datetime</td>
<td>N</td>
<td>开始日期 格式：2023-03-13 09:00:00</td>
</tr>
<tr>
<td>end_date</td>
<td>datetime</td>
<td>N</td>
<td>结束时间 格式：2023-03-13 19:00:00</td>
</tr>
</tbody></table>
freq参数说明

<table>
<thead>
<tr>
<th>freq</th>
<th>说明</th>
</tr>
</thead>
<tbody><tr>
<td>1min</td>
<td>1分钟</td>
</tr>
<tr>
<td>5min</td>
<td>5分钟</td>
</tr>
<tr>
<td>15min</td>
<td>15分钟</td>
</tr>
<tr>
<td>30min</td>
<td>30分钟</td>
</tr>
<tr>
<td>60min</td>
<td>60分钟</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_time</td>
<td>str</td>
<td>Y</td>
<td>交易时间</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘价</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低价</td>
</tr>
<tr>
<td>vol</td>
<td>int</td>
<td>Y</td>
<td>成交量</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交金额</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

df = pro.hk_mins(ts_code='00001.HK', freq='1min', start_date='2023-03-13 09:00:00', end_date='2023-03-13 19:00:00')

```

数据样例

```
  ts_code                trade_time  open  close   high    low       vol      amount
0    00001.HK  2023-03-13 16:10:00  48.80  48.75  48.80  48.75  375500.0  18305625.0
1    00001.HK  2023-03-13 16:00:00  48.80  48.80  48.85  48.75   12000.0    585575.0
2    00001.HK  2023-03-13 15:59:00  48.80  48.80  48.80  48.75   12500.0    609825.0
3    00001.HK  2023-03-13 15:58:00  48.85  48.80  48.85  48.75    9500.0    463725.0
4    00001.HK  2023-03-13 15:57:00  48.80  48.80  48.85  48.75   24000.0   1171450.0
..        ...                  ...    ...    ...    ...    ...       ...         ...
327  00001.HK  2023-03-13 09:34:00  47.40  47.35  47.45  47.35   17000.0    805975.0
328  00001.HK  2023-03-13 09:33:00  47.55  47.40  47.55  47.40   11000.0    521725.0
329  00001.HK  2023-03-13 09:32:00  47.60  47.55  47.70  47.50   52500.0   2497550.0
330  00001.HK  2023-03-13 09:31:00  47.30  47.60  47.60  47.30   44229.0   2097256.7
331  00001.HK  2023-03-13 09:30:00  47.30  47.30  47.30  47.30  469900.0  22298550.0

```

### reference/接口文档/港股利润表.md

# 港股利润表

**文档ID**: 389
**原始链接**: https://tushare.pro/document/2?doc_id=389

---

## 港股利润表

接口：hk_income，可以通过数据工具调试和查看数据。描述：获取港股上市公司财务利润表数据权限：需单独开权限或有15000积分，具体权限信息请参考权限列表提示：当前接口按单只股票获取其历史数据，单次请求最大返回10000行数据，可循环提取

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>period</td>
<td>str</td>
<td>N</td>
<td>报告期(格式：YYYYMMDD）</td>
</tr>
<tr>
<td>ind_name</td>
<td>str</td>
<td>N</td>
<td>指标名（如：营业额）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>报告期开始日期（格式：YYYYMMDD）</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>报告结束始日期（格式：YYYYMMDD）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>Y</td>
<td>报告期</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>ind_name</td>
<td>str</td>
<td>Y</td>
<td>财务科目名称</td>
</tr>
<tr>
<td>ind_value</td>
<td>float</td>
<td>Y</td>
<td>财务科目值</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

#获取腾讯控股00700.HK股票的2024年度利润表数据
df = pro.hk_income(ts_code='00700.HK', period='20241231')

#获取腾讯控股00700.HK股票利润表历年营业额数据
df = pro.hk_income(ts_code='00700.HK', ind_name='营业额')

```

数据样例

```
     ts_code  end_date  name              ind_name     ind_value
0   00700.HK  20241231  腾讯控股             营业额  6.524980e+11
1   00700.HK  20241231  腾讯控股      其他全面收益其他项目  8.787500e+10
2   00700.HK  20241231  腾讯控股            营运收入  6.602570e+11
3   00700.HK  20241231  腾讯控股            营运支出  3.110110e+11
4   00700.HK  20241231  腾讯控股              毛利  3.492460e+11
5   00700.HK  20241231  腾讯控股            其他收益  8.002000e+09
6   00700.HK  20241231  腾讯控股         销售及分销费用  3.638800e+10
7   00700.HK  20241231  腾讯控股          其他营业收入  7.759000e+09
8   00700.HK  20241231  腾讯控股            经营溢利  2.080990e+11
9   00700.HK  20241231  腾讯控股            利息收入  1.600400e+10
10  00700.HK  20241231  腾讯控股            融资成本  1.198100e+10
11  00700.HK  20241231  腾讯控股        应占联营公司溢利  2.517600e+10
12  00700.HK  20241231  腾讯控股          溢利其他项目  4.187000e+09
13  00700.HK  20241231  腾讯控股           除税前溢利  2.414850e+11
14  00700.HK  20241231  腾讯控股              税项  4.501800e+10
15  00700.HK  20241231  腾讯控股      持续经营业务税后利润  1.964670e+11
16  00700.HK  20241231  腾讯控股           除税后溢利  1.964670e+11
17  00700.HK  20241231  腾讯控股          少数股东损益  2.394000e+09
18  00700.HK  20241231  腾讯控股          股东应占溢利  1.940730e+11
19  00700.HK  20241231  腾讯控股          每股基本盈利  2.094000e+01
20  00700.HK  20241231  腾讯控股          每股摊薄盈利  2.049000e+01
21  00700.HK  20241231  腾讯控股           非运算项目 -3.110110e+11
22  00700.HK  20241231  腾讯控股          其他全面收益  8.787500e+10
23  00700.HK  20241231  腾讯控股          全面收益总额  2.843420e+11
24  00700.HK  20241231  腾讯控股   非控股权益应占全面收益总额  5.333000e+09
25  00700.HK  20241231  腾讯控股  本公司拥有人应占全面收益总额  2.790090e+11
26  00700.HK  20241231  腾讯控股            行政开支  1.127610e+11

```

### reference/接口文档/港股基础信息.md

# 港股基础信息

**文档ID**: 191
**原始链接**: https://tushare.pro/document/2?doc_id=191

---

## 港股列表

接口：hk_basic描述：获取港股列表信息数量：单次可提取全部在交易的港股列表数据积分：用户需要至少2000积分才可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS代码</td>
</tr>
<tr>
<td>list_status</td>
<td>str</td>
<td>N</td>
<td>上市状态 L上市 D退市 P暂停上市 ，默认L</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td></td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>股票简称</td>
</tr>
<tr>
<td>fullname</td>
<td>str</td>
<td>Y</td>
<td>公司全称</td>
</tr>
<tr>
<td>enname</td>
<td>str</td>
<td>Y</td>
<td>英文名称</td>
</tr>
<tr>
<td>cn_spell</td>
<td>str</td>
<td>Y</td>
<td>拼音</td>
</tr>
<tr>
<td>market</td>
<td>str</td>
<td>Y</td>
<td>市场类别</td>
</tr>
<tr>
<td>list_status</td>
<td>str</td>
<td>Y</td>
<td>上市状态</td>
</tr>
<tr>
<td>list_date</td>
<td>str</td>
<td>Y</td>
<td>上市日期</td>
</tr>
<tr>
<td>delist_date</td>
<td>str</td>
<td>Y</td>
<td>退市日期</td>
</tr>
<tr>
<td>trade_unit</td>
<td>float</td>
<td>Y</td>
<td>交易单位</td>
</tr>
<tr>
<td>isin</td>
<td>str</td>
<td>Y</td>
<td>ISIN代码</td>
</tr>
<tr>
<td>curr_type</td>
<td>str</td>
<td>Y</td>
<td>货币代码</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

#获取全部可交易股票基础信息
df = pro.hk_basic()

#获取全部退市股票基础信息
df = pro.hk_basic(list_status='D')

```

数据示例

```
       ts_code             name  ...          isin curr_type
0     00001.HK               长和  ...  KYG217651051       HKD
1     00002.HK             中电控股  ...  HK0002007356       HKD
2     00003.HK           香港中华煤气  ...  HK0003000038       HKD
3     00004.HK            九龙仓集团  ...  HK0004000045       HKD
4     00005.HK             汇丰控股  ...  GB0005405286       HKD
5     00006.HK             电能实业  ...  HK0006000050       HKD
6     00007.HK           香港金融集团  ...  BMG4613K1099       HKD
7     00008.HK             电讯盈科  ...  HK0008011667       HKD
8     00009.HK             九号运通  ...  BMG6547Y1057       HKD
9     00010.HK             恒隆集团  ...  HK0010000088       HKD
10    00011.HK             恒生银行  ...  HK0011000095       HKD
11    00012.HK             恒基地产  ...  HK0012000102       HKD
12    00014.HK             希慎兴业  ...  HK0014000126       HKD
13    00015.HK             盈信控股  ...  BMG932121434       HKD
14    00016.HK            新鸿基地产  ...  HK0016000132       HKD
15    00017.HK            新世界发展  ...  HK0017000149       HKD
16    00018.HK           东方报业集团  ...  HK0018000155       HKD
17    00019.HK          太古股份公司A  ...  HK0019000162       HKD
18    00020.HK              会德丰  ...  HK0020000177       HKD
19    00021.HK          大中华地产控股  ...  HK0000132420       HKD
20    00022.HK             茂盛控股  ...  BMG6051D1175       HKD
```

### reference/接口文档/港股复权因子.md

# 港股复权因子

**文档ID**: 401
**原始链接**: https://tushare.pro/document/2?doc_id=401

---

## 港股复权因子

接口：hk_adjfactor描述：获取港股每日复权因子数据，每天滚动刷新限量：单次最大6000行数据，可以根据日期循环权限：本接口是在开通港股日线权限后自动获取权限，权限请参考权限说明文档

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（格式：YYYYMMDD，下同）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>cum_adjfactor</td>
<td>float</td>
<td>Y</td>
<td>累计复权因子</td>
</tr>
<tr>
<td>close_price</td>
<td>float</td>
<td>Y</td>
<td>收盘价</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

#获取港股单一股票复权因子
df = pro.hk_adjfactor(ts_code='00001.HK', start_date='20240101', end_date='20251022')

#获取港股某一日全部股票的复权因子
df = pro.hk_adjfactor(trade_date='20251031')

```

数据示例

```
       ts_code trade_date cum_adjfactor close_price
0     00380.HK   20251031      1.000000    0.150000
1     00698.HK   20251031      1.000000    4.610000
2     00865.HK   20251031      1.000000    0.038000
3     08111.HK   20251031      1.000000    0.068000
4     00039.HK   20251031      1.000000    0.088000
...        ...        ...           ...         ...
4086  01384.HK   20251031      1.000000  113.700000
4087  02954.HK   20251031      1.000000    0.265000
4088  03460.HK   20251031      1.000000    7.440000
4089  83460.HK   20251031      1.000000    6.840000
4090  09460.HK   20251031      1.000000    0.960000

```

### reference/接口文档/港股复权行情.md

# 港股复权行情

**文档ID**: 339
**原始链接**: https://tushare.pro/document/2?doc_id=339

---

## 港股复权行情

接口：hk_daily_adj，可以通过数据工具调试和查看数据。描述：获取港股复权行情，提供股票股本、市值和成交及换手多个数据指标限量：单次最大可以提取6000条数据，可循环获取全部，支持分页提取要求：120积分可以试用查看数据，开通正式权限请参考权限说明文档

注：港股复权逻辑是：价格 * 复权因子 = 复权价格，比如close * adj_factor = 前复权收盘价。复权因子历史数据可能除权等被刷新，请注意动态更新。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码（e.g. 00001.HK）</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（YYYYMMDD）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期（YYYYMMDD）</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期（YYYYMMDD）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘价</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低价</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>昨收价</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>Y</td>
<td>涨跌额</td>
</tr>
<tr>
<td>pct_change</td>
<td>float</td>
<td>Y</td>
<td>涨跌幅</td>
</tr>
<tr>
<td>vol</td>
<td>None</td>
<td>Y</td>
<td>成交量</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交额</td>
</tr>
<tr>
<td>vwap</td>
<td>float</td>
<td>Y</td>
<td>平均价</td>
</tr>
<tr>
<td>adj_factor</td>
<td>float</td>
<td>Y</td>
<td>复权因子</td>
</tr>
<tr>
<td>turnover_ratio</td>
<td>float</td>
<td>Y</td>
<td>换手率(基于总股本)</td>
</tr>
<tr>
<td>free_share</td>
<td>None</td>
<td>Y</td>
<td>流通股本</td>
</tr>
<tr>
<td>total_share</td>
<td>None</td>
<td>Y</td>
<td>总股本</td>
</tr>
<tr>
<td>free_mv</td>
<td>float</td>
<td>Y</td>
<td>流通市值</td>
</tr>
<tr>
<td>total_mv</td>
<td>float</td>
<td>Y</td>
<td>总市值</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

#获取单一股票行情
df = pro.hk_daily_adj(ts_code='00001.HK', start_date='20240101', end_date='20240722')

#获取某一日某个交易所的全部股票
df = pro.hk_daily_adj(trade_date='20240722')

```

数据示例

```
      ts_code trade_date  close pre_close      vol adj_factor turnover_ratio
0    00001.HK   20240722  40.95     40.90  2799284     1.0000           0.07
1    00001.HK   20240719  40.90     40.85  6472801     1.0000           0.17
2    00001.HK   20240718  40.85     40.50  5498406     1.0000           0.14
3    00001.HK   20240717  40.50     39.95  4151953     1.0000           0.11
4    00001.HK   20240716  39.95     40.15  3978223     1.0000           0.10
..        ...        ...    ...       ...      ...        ...            ...
131  00001.HK   20240108  38.91     39.05  3271763     0.9572           0.09
132  00001.HK   20240105  39.05     39.24  2731319     0.9572           0.07
133  00001.HK   20240104  39.24     39.58  2800255     0.9572           0.07
134  00001.HK   20240103  39.58     39.48  3498817     0.9572           0.09
135  00001.HK   20240102  39.48     40.06  2782895     0.9572           0.07

[136 rows x 7 columns]

```

### reference/接口文档/港股实时日线.md

# 港股实时日线

**文档ID**: 383
**原始链接**: https://tushare.pro/document/2?doc_id=383

---

## 港股实时日线

接口：rt_hk_k描述：获取港股实时日k线行情，支持按股票代码及股票代码通配符一次性提取全部股票实时日k线行情限量：单次最大可提取5000条数据积分：本接口是单独开权限的数据，单独申请权限请参考权限列表

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>支持通配符方式，e.g. 00001.HK、02*.HK</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>昨收价</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高价</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低价</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>成交量（股）</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交额(元)</td>
</tr>
</tbody></table>
接口示例

```

#获取特定股票实时日线
df = pro.rt_hk_k(ts_code='00001.HK')

#获取今日开盘以来部分港股实时日线
df = pro.rt_hk_k(ts_code='01*.HK')

```

数据示例

```
       ts_code  pre_close  close   high   open    low            vol       amount
0    01508.HK      1.040  1.030  1.050  1.040  1.030  14971000.0  15564320.00
1    01314.HK      0.210  0.211  0.211  0.210  0.210     40000.0      8420.00
2    01848.HK      3.940  3.910  3.950  3.940  3.890    300500.0   1176380.00
3    01150.HK      0.091  0.103  0.106  0.106  0.100     45000.0      4580.00
4    01875.HK      1.860  1.970  1.970  1.930  1.890    164000.0    316064.00
..        ...        ...    ...    ...    ...    ...         ...          ...
746  01653.HK      0.260  0.000  0.000  0.000  0.000         0.0         0.00
747  01729.HK      5.440  5.790  5.800  5.440  5.380   6778621.0  37845706.87
748  01608.HK      0.290  0.285  0.290  0.290  0.285    142000.0     41170.00
749  01247.HK      1.700  1.700  1.750  1.740  1.700    120400.0    206708.00
750  01878.HK      1.890  1.900  1.950  1.900  1.840    191100.0    362691.00

```

### reference/接口文档/港股日线行情.md

# 港股日线行情

**文档ID**: 192
**原始链接**: https://tushare.pro/document/2?doc_id=192

---

## 港股行情

接口：hk_daily，可以通过数据工具调试和查看数据。描述：获取港股每日增量和历史行情，每日18点左右更新当日数据限量：单次最大提取5000行记录，可多次提取，总量不限制积分：本接口单独开权限，具体请参阅权限说明

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低价</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘价</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>昨收价</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>Y</td>
<td>涨跌额</td>
</tr>
<tr>
<td>pct_chg</td>
<td>float</td>
<td>Y</td>
<td>涨跌幅(%)</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>成交量(股)</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交额(元)</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

#获取单一股票行情
df = pro.hk_daily(ts_code='00001.HK', start_date='20190101', end_date='20190904')

#获取某一日所有股票
df = pro.hk_daily(trade_date='20190904')

```

数据示例

```
      ts_code trade_date   open  ...  pct_chg         vol        amount
0    00001.HK   20190904  66.90  ...     3.45   8212577.0  5.619534e+08
1    00001.HK   20190903  66.40  ...    -0.52   3905632.0  2.598397e+08
2    00001.HK   20190902  67.50  ...    -0.71   6547427.0  4.397896e+08
3    00001.HK   20190830  69.60  ...    -0.73   7731576.0  5.299299e+08
4    00001.HK   20190829  69.05  ...     0.36   7902900.0  5.428812e+08
5    00001.HK   20190828  69.05  ...    -1.08   8973397.0  6.183098e+08
6    00001.HK   20190827  70.50  ...     0.00   6286907.0  4.359607e+08
7    00001.HK   20190826  69.40  ...    -1.91   8054636.0  5.554714e+08
8    00001.HK   20190823  70.45  ...    -0.42   5449506.0  3.863469e+08
9    00001.HK   20190822  71.50  ...    -0.49   5299641.0  3.750118e+08
10   00001.HK   20190821  70.00  ...     1.71   7045145.0  5.019940e+08
11   00001.HK   20190820  70.60  ...     0.21   7844342.0  5.522724e+08
12   00001.HK   20190819  68.30  ...     3.02  10498548.0  7.332229e+08
13   00001.HK   20190816  66.30  ...     2.03   8311992.0  5.599711e+08
14   00001.HK   20190815  64.40  ...     2.23   9695771.0  6.378087e+08
15   00001.HK   20190814  66.25  ...    -1.29  10816336.0  7.058398e+08
16   00001.HK   20190813  67.00  ...    -2.58  12104207.0  8.037089e+08
17   00001.HK   20190812  67.35  ...    -0.37   5775321.0  3.921880e+08
18   00001.HK   20190809  67.65  ...    -0.15   5996124.0  4.078781e+08
19   00001.HK   20190808  67.65  ...     0.52   8208977.0  5.587438e+08
20   00001.HK   20190807  68.20  ...    -1.31   8215702.0  5.567659e+08

```

### reference/接口文档/港股现金流量表.md

# 港股现金流量表

**文档ID**: 391
**原始链接**: https://tushare.pro/document/2?doc_id=391

---

## 港股现金流量表

接口：hk_cashflow，可以通过数据工具调试和查看数据。描述：获取港股上市公司现金流量表数据权限：需单独开权限或有15000积分，具体权限信息请参考权限列表提示：当前接口按单只股票获取其历史数据，单次请求最大返回10000行数据，可循环提取

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>period</td>
<td>str</td>
<td>N</td>
<td>报告期(格式：YYYYMMDD）</td>
</tr>
<tr>
<td>ind_name</td>
<td>str</td>
<td>N</td>
<td>指标名（如：新增贷款）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>报告期开始日期（格式：YYYYMMDD）</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>报告结束始日期（格式：YYYYMMDD）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>Y</td>
<td>报告期</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>ind_name</td>
<td>str</td>
<td>Y</td>
<td>财务科目名称</td>
</tr>
<tr>
<td>ind_value</td>
<td>float</td>
<td>Y</td>
<td>财务科目值</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()


#获取腾讯控股00700.HK股票的2024年度资产负债表数据
df = pro.hk_cashflow(ts_code='00700.HK', period='20241231')

#获取腾讯控股00700.HK股票资产负债表历年新增借款数据
df = pro.hk_cashflow(ts_code='00700.HK', ind_name='新增借款')

```

数据样例

```
     ts_code  end_date  name                       ind_name     ind_value
0   00700.HK  20241231  腾讯控股           除税前溢利(业务利润)  2.414850e+11
1   00700.HK  20241231  腾讯控股                  发行股份  2.093000e+09
2   00700.HK  20241231  腾讯控股                加:利息支出  1.244700e+10
3   00700.HK  20241231  腾讯控股                减:投资收益  7.150000e+08
4   00700.HK  20241231  腾讯控股            减:应占附属公司溢利  2.517600e+10
5   00700.HK  20241231  腾讯控股               加:减值及拨备  9.983000e+09
6   00700.HK  20241231  腾讯控股                减:重估盈余  2.641000e+09
7   00700.HK  20241231  腾讯控股             减:出售资产之溢利  1.300400e+10
8   00700.HK  20241231  腾讯控股               加:折旧及摊销  5.621300e+10
9   00700.HK  20241231  腾讯控股                减:汇兑收益  4.660000e+08
10  00700.HK  20241231  腾讯控股            加:经营调整其他项目  2.070200e+10
11  00700.HK  20241231  腾讯控股           营运资金变动前经营溢利  2.828240e+11
12  00700.HK  20241231  腾讯控股              存货(增加)减少  2.000000e+07
13  00700.HK  20241231  腾讯控股                减:利息收入  1.600400e+10
14  00700.HK  20241231  腾讯控股       应付帐款及应计费用增加(减少)  1.087200e+10
15  00700.HK  20241231  腾讯控股            营运资本变动其他项目 -3.630000e+08
16  00700.HK  20241231  腾讯控股  预付款项、按金及其他应收款项减少(增加)  2.632000e+09
17  00700.HK  20241231  腾讯控股   预收账款、按金及其他应付款增加(减少) -6.765000e+09
18  00700.HK  20241231  腾讯控股            递延收入(增加)减少  1.653300e+10
19  00700.HK  20241231  腾讯控股                经营产生现金  3.047050e+11
20  00700.HK  20241231  腾讯控股                  已付税项  4.618400e+10
21  00700.HK  20241231  腾讯控股              经营业务现金净额  2.585210e+11
22  00700.HK  20241231  腾讯控股              已收利息(投资)  1.491300e+10
23  00700.HK  20241231  腾讯控股              已收股息(投资)  3.521000e+09
24  00700.HK  20241231  腾讯控股              存款减少(增加) -5.227700e+10
25  00700.HK  20241231  腾讯控股                处置固定资产  2.030000e+08
26  00700.HK  20241231  腾讯控股           购建无形资产及其他资产  3.312100e+10
27  00700.HK  20241231  腾讯控股                出售附属公司  4.895000e+09
28  00700.HK  20241231  腾讯控股                收购附属公司  9.836000e+09
29  00700.HK  20241231  腾讯控股              收回投资所得现金  9.505200e+10
30  00700.HK  20241231  腾讯控股                投资支付现金  8.246500e+10
31  00700.HK  20241231  腾讯控股              投资业务其他项目 -6.307200e+10
32  00700.HK  20241231  腾讯控股              投资业务现金净额 -1.221870e+11
33  00700.HK  20241231  腾讯控股               融资前现金净额  1.363340e+11
34  00700.HK  20241231  腾讯控股                  新增借款  1.145840e+11
35  00700.HK  20241231  腾讯控股                  偿还借款  1.146910e+11
36  00700.HK  20241231  腾讯控股              已付利息(融资)  1.241700e+10
37  00700.HK  20241231  腾讯控股              已付股息(融资)  3.124400e+10
38  00700.HK  20241231  腾讯控股                 非运算项目  2.414850e+11
39  00700.HK  20241231  腾讯控股                  回购股份  1.057510e+11
40  00700.HK  20241231  腾讯控股                  赎回债券  1.421300e+10
41  00700.HK  20241231  腾讯控股                偿还融资租赁  6.369000e+09
42  00700.HK  20241231  腾讯控股       购买子公司少数股权而支付的现金  8.381000e+09
43  00700.HK  20241231  腾讯控股              融资业务其他项目 -1.050000e+08
44  00700.HK  20241231  腾讯控股              融资业务现金净额 -1.764940e+11
45  00700.HK  20241231  腾讯控股                  现金净额 -4.016000e+10
46  00700.HK  20241231  腾讯控股                  期初现金  1.723200e+11
47  00700.HK  20241231  腾讯控股              期间变动其他项目  3.590000e+08
48  00700.HK  20241231  腾讯控股                  期末现金  1.325190e+11
49  00700.HK  20241231  腾讯控股                应收帐款减少 -1.048000e+09

```

### reference/接口文档/港股财务指标数据.md

# 港股财务指标数据

**文档ID**: 388
**原始链接**: https://tushare.pro/document/2?doc_id=388

---

## 港股财务指标数据

接口：hk_fina_indicator，可以通过数据工具调试和查看数据。描述：获取港股上市公司财务指标数据，为避免服务器压力，现阶段每次请求最多返回200条记录，可通过设置日期多次请求获取更多数据。权限：需单独开权限或有15000积分，具体权限信息请参考权限列表提示：当前接口按单只股票获取其历史数据，单次请求最大返回10000行数据，可循环提取

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>period</td>
<td>str</td>
<td>N</td>
<td>报告期(格式：YYYYMMDD）</td>
</tr>
<tr>
<td>report_type</td>
<td>str</td>
<td>N</td>
<td>报告期类型（Q1一季报Q2半年报Q3三季报Q4年报）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>报告期开始日期(格式：YYYYMMDD）</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>报告结束日期(格式：YYYYMMDD）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>Y</td>
<td>报告期</td>
</tr>
<tr>
<td>ind_type</td>
<td>str</td>
<td>Y</td>
<td>报告类型,Q-按报告期(季度),Y-按年度</td>
</tr>
<tr>
<td>report_type</td>
<td>str</td>
<td>Y</td>
<td>报告期类型</td>
</tr>
<tr>
<td>std_report_date</td>
<td>str</td>
<td>Y</td>
<td>标准报告期</td>
</tr>
<tr>
<td>per_netcash_operate</td>
<td>float</td>
<td>Y</td>
<td>每股经营现金流(元)</td>
</tr>
<tr>
<td>per_oi</td>
<td>float</td>
<td>Y</td>
<td>每股营业收入(元)</td>
</tr>
<tr>
<td>bps</td>
<td>float</td>
<td>Y</td>
<td>每股净资产(元)</td>
</tr>
<tr>
<td>basic_eps</td>
<td>float</td>
<td>Y</td>
<td>基本每股收益(元)</td>
</tr>
<tr>
<td>diluted_eps</td>
<td>float</td>
<td>Y</td>
<td>稀释每股收益(元)</td>
</tr>
<tr>
<td>operate_income</td>
<td>float</td>
<td>Y</td>
<td>营业总收入(元)</td>
</tr>
<tr>
<td>operate_income_yoy</td>
<td>float</td>
<td>Y</td>
<td>营业总收入同比增长(%)</td>
</tr>
<tr>
<td>gross_profit</td>
<td>float</td>
<td>Y</td>
<td>毛利润(元)</td>
</tr>
<tr>
<td>gross_profit_yoy</td>
<td>float</td>
<td>Y</td>
<td>毛利润同比增长(%)</td>
</tr>
<tr>
<td>holder_profit</td>
<td>float</td>
<td>Y</td>
<td>归母净利润(元)</td>
</tr>
<tr>
<td>holder_profit_yoy</td>
<td>float</td>
<td>Y</td>
<td>归母净利润同比增长(%)</td>
</tr>
<tr>
<td>gross_profit_ratio</td>
<td>float</td>
<td>Y</td>
<td>毛利率(%)</td>
</tr>
<tr>
<td>eps_ttm</td>
<td>float</td>
<td>Y</td>
<td>ttm每股收益(元)</td>
</tr>
<tr>
<td>operate_income_qoq</td>
<td>float</td>
<td>Y</td>
<td>营业总收入滚动环比增长(%)</td>
</tr>
<tr>
<td>net_profit_ratio</td>
<td>float</td>
<td>Y</td>
<td>净利率(%)</td>
</tr>
<tr>
<td>roe_avg</td>
<td>float</td>
<td>Y</td>
<td>平均净资产收益率(%)</td>
</tr>
<tr>
<td>gross_profit_qoq</td>
<td>float</td>
<td>Y</td>
<td>毛利润滚动环比增长(%)</td>
</tr>
<tr>
<td>roa</td>
<td>float</td>
<td>Y</td>
<td>总资产净利率(%)</td>
</tr>
<tr>
<td>holder_profit_qoq</td>
<td>float</td>
<td>Y</td>
<td>归母净利润滚动环比增长(%)</td>
</tr>
<tr>
<td>roe_yearly</td>
<td>float</td>
<td>Y</td>
<td>年化净资产收益率(%)</td>
</tr>
<tr>
<td>roic_yearly</td>
<td>float</td>
<td>Y</td>
<td>年化投资回报率(%)</td>
</tr>
<tr>
<td>total_assets</td>
<td>float</td>
<td>Y</td>
<td>资产总额</td>
</tr>
<tr>
<td>total_liabilities</td>
<td>float</td>
<td>Y</td>
<td>负债总额</td>
</tr>
<tr>
<td>tax_ebt</td>
<td>float</td>
<td>Y</td>
<td>所得税/利润总额(%)</td>
</tr>
<tr>
<td>ocf_sales</td>
<td>float</td>
<td>Y</td>
<td>经营现金流/营业收入(%)</td>
</tr>
<tr>
<td>total_parent_equity</td>
<td>float</td>
<td>Y</td>
<td>本公司权益持有人应占权益</td>
</tr>
<tr>
<td>debt_asset_ratio</td>
<td>float</td>
<td>Y</td>
<td>资产负债率(%)</td>
</tr>
<tr>
<td>operate_profit</td>
<td>float</td>
<td>Y</td>
<td>经营盈利</td>
</tr>
<tr>
<td>pretax_profit</td>
<td>float</td>
<td>Y</td>
<td>除税前盈利</td>
</tr>
<tr>
<td>netcash_operate</td>
<td>float</td>
<td>Y</td>
<td>经营活动所得现金流量净额</td>
</tr>
<tr>
<td>netcash_invest</td>
<td>float</td>
<td>Y</td>
<td>投资活动耗用现金流量净额</td>
</tr>
<tr>
<td>netcash_finance</td>
<td>float</td>
<td>Y</td>
<td>融资活动耗用现金流量净额</td>
</tr>
<tr>
<td>end_cash</td>
<td>float</td>
<td>Y</td>
<td>期末的现金及现金等价物</td>
</tr>
<tr>
<td>divi_ratio</td>
<td>float</td>
<td>Y</td>
<td>分红比例</td>
</tr>
<tr>
<td>dividend_rate</td>
<td>float</td>
<td>Y</td>
<td>股息率</td>
</tr>
<tr>
<td>current_ratio</td>
<td>float</td>
<td>Y</td>
<td>流动比率(倍)</td>
</tr>
<tr>
<td>common_acs</td>
<td>float</td>
<td>Y</td>
<td>普通股应计股息</td>
</tr>
<tr>
<td>currentdebt_debt</td>
<td>float</td>
<td>Y</td>
<td>流动负债/总负债(%)</td>
</tr>
<tr>
<td>issued_common_shares</td>
<td>float</td>
<td>Y</td>
<td>已发行普通股</td>
</tr>
<tr>
<td>hk_common_shares</td>
<td>float</td>
<td>Y</td>
<td>港股本</td>
</tr>
<tr>
<td>per_shares</td>
<td>float</td>
<td>Y</td>
<td>每手股数</td>
</tr>
<tr>
<td>total_market_cap</td>
<td>float</td>
<td>Y</td>
<td>总市值</td>
</tr>
<tr>
<td>hksk_market_cap</td>
<td>float</td>
<td>Y</td>
<td>港股市值</td>
</tr>
<tr>
<td>pe_ttm</td>
<td>float</td>
<td>Y</td>
<td>滚动市盈率</td>
</tr>
<tr>
<td>pb_ttm</td>
<td>float</td>
<td>Y</td>
<td>滚动市净率</td>
</tr>
<tr>
<td>report_date_sq</td>
<td>str</td>
<td>Y</td>
<td>季报日期</td>
</tr>
<tr>
<td>report_type_sq</td>
<td>str</td>
<td>Y</td>
<td>报告类型</td>
</tr>
<tr>
<td>operate_income_sq</td>
<td>float</td>
<td>Y</td>
<td>营业收入</td>
</tr>
<tr>
<td>dps_hkd</td>
<td>float</td>
<td>Y</td>
<td>每股股息（港元）</td>
</tr>
<tr>
<td>operate_income_qoq_sq</td>
<td>float</td>
<td>Y</td>
<td>营业收入环比</td>
</tr>
<tr>
<td>net_profit_ratio_sq</td>
<td>float</td>
<td>Y</td>
<td>净利润率</td>
</tr>
<tr>
<td>holder_profit_sq</td>
<td>float</td>
<td>Y</td>
<td>归属于股东净利润</td>
</tr>
<tr>
<td>holder_profit_qoq_sq</td>
<td>float</td>
<td>Y</td>
<td>归母净利润环比</td>
</tr>
<tr>
<td>roe_avg_sq</td>
<td>float</td>
<td>Y</td>
<td>平均净资产收益率</td>
</tr>
<tr>
<td>pe_ttm_sq</td>
<td>float</td>
<td>Y</td>
<td>季报滚动市盈率</td>
</tr>
<tr>
<td>pb_ttm_sq</td>
<td>float</td>
<td>Y</td>
<td>季报滚动市净率</td>
</tr>
<tr>
<td>roa_sq</td>
<td>float</td>
<td>Y</td>
<td>总资产收益率</td>
</tr>
<tr>
<td>start_date</td>
<td>float</td>
<td>Y</td>
<td>会计年度起始日</td>
</tr>
<tr>
<td>fiscal_year</td>
<td>float</td>
<td>Y</td>
<td>会计年度截止日</td>
</tr>
<tr>
<td>currency</td>
<td>str</td>
<td>Y</td>
<td>币种 港元（hkd）</td>
</tr>
<tr>
<td>is_cny_code</td>
<td>float</td>
<td>Y</td>
<td>是否人民币代码</td>
</tr>
<tr>
<td>dps_hkd_ly</td>
<td>float</td>
<td>Y</td>
<td>上一年每股股息</td>
</tr>
<tr>
<td>org_type</td>
<td>str</td>
<td>Y</td>
<td>企业类型</td>
</tr>
<tr>
<td>premium_income</td>
<td>float</td>
<td>Y</td>
<td>保费收入</td>
</tr>
<tr>
<td>premium_income_yoy</td>
<td>float</td>
<td>Y</td>
<td>保费收入同比</td>
</tr>
<tr>
<td>net_interest_income</td>
<td>float</td>
<td>Y</td>
<td>净利息收入</td>
</tr>
<tr>
<td>net_interest_income_yoy</td>
<td>float</td>
<td>Y</td>
<td>净利息收入同比</td>
</tr>
<tr>
<td>fee_commission_income</td>
<td>float</td>
<td>Y</td>
<td>手续费及佣金收入</td>
</tr>
<tr>
<td>fee_commission_income_yoy</td>
<td>float</td>
<td>Y</td>
<td>手续费及佣金收入同比</td>
</tr>
<tr>
<td>accounts_rece_tdays</td>
<td>float</td>
<td>Y</td>
<td>应收账款周转率(次)</td>
</tr>
<tr>
<td>inventory_tdays</td>
<td>float</td>
<td>Y</td>
<td>存货周转率(次)</td>
</tr>
<tr>
<td>current_assets_tdays</td>
<td>float</td>
<td>Y</td>
<td>流动资产周转率(次)</td>
</tr>
<tr>
<td>total_assets_tdays</td>
<td>float</td>
<td>Y</td>
<td>总资产周转率(次)</td>
</tr>
<tr>
<td>premium_expense</td>
<td>float</td>
<td>Y</td>
<td>保险赔付支出</td>
</tr>
<tr>
<td>loan_deposit</td>
<td>float</td>
<td>Y</td>
<td>贷款/存款</td>
</tr>
<tr>
<td>loan_equity</td>
<td>float</td>
<td>Y</td>
<td>贷款/股东权益</td>
</tr>
<tr>
<td>loan_assets</td>
<td>float</td>
<td>Y</td>
<td>贷款/总资产</td>
</tr>
<tr>
<td>deposit_equity</td>
<td>float</td>
<td>Y</td>
<td>存款/股东权益</td>
</tr>
<tr>
<td>deposit_assets</td>
<td>float</td>
<td>Y</td>
<td>存款/总资产</td>
</tr>
<tr>
<td>equity_multiplier</td>
<td>float</td>
<td>Y</td>
<td>权益乘数</td>
</tr>
<tr>
<td>equity_ratio</td>
<td>float</td>
<td>Y</td>
<td>产权比率</td>
</tr>
</tbody></table>
注：输出指标太多可在接口fields参数设定你需要的指标，例如：fields='ts_coe,bps,basic_eps'

接口用法

```

pro = ts.pro_api()

#获取港股腾讯控股00700.HK股票2014年度的财务指标数据
df = pro.hk_fina_indicator(ts_code='00700.HK', period='20241231')

#获取港股腾讯控股00700.HK股票历年年报财务指标数据
df = pro.hk_fina_indicator(ts_code='00700.HK', report_type='Q4')

```

数据样例

```
         ts_code  name  end_date  ... deposit_assets equity_multiplier equity_ratio
0   00700.HK  腾讯控股  20250331  ...           None            1.7083       0.7644
1   00700.HK  腾讯控股  20241231  ...           None            1.6899       0.7469
2   00700.HK  腾讯控股  20240930  ...           None            1.7576       0.8140
3   00700.HK  腾讯控股  20240630  ...           None            1.7841       0.8451
4   00700.HK  腾讯控股  20240331  ...           None            1.7962       0.8601
..       ...   ...       ...  ...            ...               ...          ...
86  00700.HK  腾讯控股  20030930  ...           None               NaN          NaN
87  00700.HK  腾讯控股  20030630  ...           None               NaN          NaN
88  00700.HK  腾讯控股  20030331  ...           None               NaN          NaN
89  00700.HK  腾讯控股  20021231  ...           None            1.0794       0.0794
90  00700.HK  腾讯控股  20011231  ...           None            1.3563       0.3563

```

### reference/接口文档/港股资产负债表.md

# 港股资产负债表

**文档ID**: 390
**原始链接**: https://tushare.pro/document/2?doc_id=390

---

## 港股资产负债表

接口：hk_balancesheet，可以通过数据工具调试和查看数据。描述：获取港股上市公司资产负债表权限：需单独开权限或有15000积分，具体权限信息请参考权限列表提示：当前接口按单只股票获取其历史数据，单次请求最大返回10000行数据，可循环提取

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>period</td>
<td>str</td>
<td>N</td>
<td>报告期(格式：YYYYMMDD）</td>
</tr>
<tr>
<td>ind_name</td>
<td>str</td>
<td>N</td>
<td>指标名（如：应收帐款）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>报告期开始日期（格式：YYYYMMDD）</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>报告结束始日期（格式：YYYYMMDD）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>Y</td>
<td>报告期</td>
</tr>
<tr>
<td>ind_name</td>
<td>str</td>
<td>Y</td>
<td>财务科目名称</td>
</tr>
<tr>
<td>ind_value</td>
<td>float</td>
<td>Y</td>
<td>财务科目值</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

#获取港股腾讯控股00700.HK股票2014年度的资产负债表数据
df = pro.hk_balancesheet(ts_code='00700.HK', period='20241231')

#获取港股腾讯控股00700.HK股票历年应收帐款指标数据
df = pro.hk_balancesheet(ts_code='00700.HK', ind_name='应收帐款')

```

数据样例

```
     ts_code  name      end_date               ind_name     ind_value
0   00700.HK  腾讯控股  20241231             物业厂房及设备  8.018500e+10
1   00700.HK  腾讯控股  20241231             非流动负债合计  3.301900e+11
2   00700.HK  腾讯控股  20241231                无形资产  1.961270e+11
3   00700.HK  腾讯控股  20241231               土地使用权  2.311700e+10
4   00700.HK  腾讯控股  20241231                在建工程  1.230200e+10
5   00700.HK  腾讯控股  20241231              递延税项资产  2.832500e+10
6   00700.HK  腾讯控股  20241231                预付款项  4.282800e+10
7   00700.HK  腾讯控股  20241231              联营公司权益  2.903430e+11
8   00700.HK  腾讯控股  20241231              合营公司权益  7.072000e+09
9   00700.HK  腾讯控股  20241231      指定以公允价值记账之金融资产  5.073590e+11
10  00700.HK  腾讯控股  20241231               中长期存款  7.760100e+10
11  00700.HK  腾讯控股  20241231         其他金融资产(非流动)  1.076000e+09
12  00700.HK  腾讯控股  20241231           非流动资产其他项目  1.767900e+10
13  00700.HK  腾讯控股  20241231             非流动资产合计  1.284815e+12
14  00700.HK  腾讯控股  20241231                投资物业  8.010000e+08
15  00700.HK  腾讯控股  20241231                应收帐款  4.820300e+10
16  00700.HK  腾讯控股  20241231         预付款按金及其他应收款  1.010440e+11
17  00700.HK  腾讯控股  20241231            受限制存款及现金  3.334000e+09
18  00700.HK  腾讯控股  20241231              现金及等价物  1.325190e+11
19  00700.HK  腾讯控股  20241231                短期存款  1.929770e+11
20  00700.HK  腾讯控股  20241231  指定以公允价值记账之金融资产(流动)  1.291300e+10
21  00700.HK  腾讯控股  20241231          其他金融资产(流动)  4.750000e+09
22  00700.HK  腾讯控股  20241231              流动资产合计  4.961800e+11
23  00700.HK  腾讯控股  20241231                 总资产  1.780995e+12
24  00700.HK  腾讯控股  20241231                应付帐款  1.187120e+11
25  00700.HK  腾讯控股  20241231                应付票据  8.623000e+09
26  00700.HK  腾讯控股  20241231                应付税项  2.062400e+10
27  00700.HK  腾讯控股  20241231          融资租赁负债(流动)  5.600000e+09
28  00700.HK  腾讯控股  20241231            递延收入(流动)  1.000970e+11
29  00700.HK  腾讯控股  20241231          其他应付款及应计费用  8.403200e+10
30  00700.HK  腾讯控股  20241231                短期贷款  5.288500e+10
31  00700.HK  腾讯控股  20241231          其他金融负债(流动)  6.336000e+09
32  00700.HK  腾讯控股  20241231              流动负债合计  3.969090e+11
33  00700.HK  腾讯控股  20241231               净流动资产  9.927100e+10
34  00700.HK  腾讯控股  20241231            总资产减流动负债  1.384086e+12
35  00700.HK  腾讯控股  20241231                长期贷款  1.465210e+11
36  00700.HK  腾讯控股  20241231              递延税项负债  1.854600e+10
37  00700.HK  腾讯控股  20241231         融资租赁负债(非流动)  1.389700e+10
38  00700.HK  腾讯控股  20241231           递延收入(非流动)  6.236000e+09
39  00700.HK  腾讯控股  20241231               长期应付款  1.020100e+10
40  00700.HK  腾讯控股  20241231           应付票据(非流动)  1.305860e+11
41  00700.HK  腾讯控股  20241231         其他金融负债(非流动)  4.203000e+09
42  00700.HK  腾讯控股  20241231             总权益及总负债  1.780995e+12
43  00700.HK  腾讯控股  20241231                 总负债  7.270990e+11
44  00700.HK  腾讯控股  20241231              少数股东权益  8.034800e+10
45  00700.HK  腾讯控股  20241231                 净资产  1.053896e+12
46  00700.HK  腾讯控股  20241231                  股本           NaN
47  00700.HK  腾讯控股  20241231                股本溢价  4.307900e+10
48  00700.HK  腾讯控股  20241231          保留溢利(累计亏损)  8.920300e+11
49  00700.HK  腾讯控股  20241231                其他储备  4.203600e+10
50  00700.HK  腾讯控股  20241231                 库存股 -3.597000e+09
51  00700.HK  腾讯控股  20241231                股东权益  9.735480e+11
52  00700.HK  腾讯控股  20241231                 总权益  1.053896e+12
53  00700.HK  腾讯控股  20241231           总权益及非流动负债  1.384086e+12
54  00700.HK  腾讯控股  20241231                  存货  4.400000e+08

```

### reference/接口文档/港股通十大成交股.md

# 港股通十大成交股

**文档ID**: 49
**原始链接**: https://tushare.pro/document/2?doc_id=49

---

## 港股通十大成交股

接口：ggt_top10描述：获取港股通每日成交数据，其中包括沪市、深市详细数据，每天18~20点之间完成当日更新

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码（二选一）</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（二选一）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>market_type</td>
<td>str</td>
<td>N</td>
<td>市场类型 2：港股通（沪） 4：港股通（深）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>交易日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>股票代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>股票名称</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>收盘价</td>
</tr>
<tr>
<td>p_change</td>
<td>float</td>
<td>涨跌幅</td>
</tr>
<tr>
<td>rank</td>
<td>str</td>
<td>资金排名</td>
</tr>
<tr>
<td>market_type</td>
<td>str</td>
<td>市场类型 2：港股通（沪） 4：港股通（深）</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>累计成交金额（元）</td>
</tr>
<tr>
<td>net_amount</td>
<td>float</td>
<td>净买入金额（元）</td>
</tr>
<tr>
<td>sh_amount</td>
<td>float</td>
<td>沪市成交金额（元）</td>
</tr>
<tr>
<td>sh_net_amount</td>
<td>float</td>
<td>沪市净买入金额（元）</td>
</tr>
<tr>
<td>sh_buy</td>
<td>float</td>
<td>沪市买入金额（元）</td>
</tr>
<tr>
<td>sh_sell</td>
<td>float</td>
<td>沪市卖出金额</td>
</tr>
<tr>
<td>sz_amount</td>
<td>float</td>
<td>深市成交金额（元）</td>
</tr>
<tr>
<td>sz_net_amount</td>
<td>float</td>
<td>深市净买入金额（元）</td>
</tr>
<tr>
<td>sz_buy</td>
<td>float</td>
<td>深市买入金额（元）</td>
</tr>
<tr>
<td>sz_sell</td>
<td>float</td>
<td>深市卖出金额（元）</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

pro.ggt_top10(trade_date='20180727')

```

或者

```

pro.query('ggt_top10', ts_code='00700', start_date='20180701', end_date='20180727')

```

数据样例

```
   trade_date ts_code       name   close   p_change  rank   market_type  \
0    20180727   00175    吉利汽车   18.42   -3.2563   4.0            2   
1    20180727   00175    吉利汽车   18.42   -3.2563   4.0            4   
2    20180727   00581  中国东方集团    6.60    5.9390   NaN          4   
3    20180727   00607    丰盛控股    3.48   -2.5210   NaN            4   
4    20180727   00700    腾讯控股  373.00   -0.4803   1.0            2   
5    20180727   00700    腾讯控股  373.00   -0.4803   1.0            4   
6    20180727   00763    中兴通讯   13.74    0.8811   NaN            4   
7    20180727   00914    海螺水泥   49.10    2.1852   NaN            4   
8    20180727   00939    建设银行    7.11   -0.5594   2.0            2   
9    20180727   01088    中国神华   18.24    3.2843   9.0            2   
10   20180727   01288    农业银行    3.81    0.0000   5.0            2   
11   20180727   01299    友邦保险   68.65    0.5124   6.0            2   
12   20180727   01317    枫叶教育    7.07    1.1445   NaN            4   
13   20180727   01398    工商银行    5.82    0.0000   3.0            2   
14   20180727   01448     福寿园    7.60   -4.6424   NaN             4   
15   20180727   01918    融创中国   25.25   -0.3945  10.0            2   
16   20180727   02208    金风科技   10.30    4.9949   NaN            4   
17   20180727   02382  舜宇光学科技  138.60    0.8734   8.0          2   
18   20180727   02382  舜宇光学科技  138.60    0.8734   8.0          4   
19   20180727   03988    中国银行    3.69    0.0000   7.0            2 

         amount   net_amount    sh_amount  sh_net_amount       sh_buy  \
0   476991220.0  -71294840.0  182183940.0    -30957820.0   75613060.0   
1   294807280.0  -71294840.0  182183940.0    -30957820.0   75613060.0   
2    49196800.0   23544640.0          NaN            NaN          NaN   
3    44903050.0  -36431000.0          NaN            NaN          NaN   
4   519061900.0 -219372420.0  383183900.0   -189541460.0   96821220.0   
5   654939900.0 -219372420.0  383183900.0   -189541460.0   96821220.0   
6    94728576.0    5410088.0          NaN            NaN          NaN   
7    97702200.0   97505000.0          NaN            NaN          NaN   
8   379189670.0 -294782730.0  379189670.0   -294782730.0   42203470.0   
9    75536270.0   30045150.0   75536270.0     30045150.0   52790710.0   
10  143294570.0   19808330.0  143294570.0     19808330.0   81551450.0   
11  114038360.0 -112839500.0  114038360.0   -112839500.0     599430.0   
12   50733740.0   13866820.0          NaN            NaN          NaN   
13  237510790.0  162518450.0  237510790.0    162518450.0  200014620.0   
14   54901320.0   24257620.0          NaN            NaN          NaN   
15   75175350.0   -4871850.0   75175350.0     -4871850.0   35151750.0   
16   83730480.0     775296.0          NaN            NaN          NaN   
17  272358740.0  130884350.0  108526330.0     85936290.0   97231310.0   
18  163832410.0  130884350.0  108526330.0     85936290.0   97231310.0   
19  108853650.0 -106781530.0  108853650.0   -106781530.0    1036060.0   

        sh_sell    sz_amount  sh_net_amount      sz_buy     sz_sell  
0   106570880.0  112623340.0    -40337020.0  36143160.0  76480180.0  
1   106570880.0  112623340.0    -40337020.0  36143160.0  76480180.0  
2           NaN   49196800.0     23544640.0  36370720.0  12826080.0  
3           NaN   44903050.0    -36431000.0   4236025.0  40667025.0  
4   286362680.0  135878000.0    -29830960.0  53023520.0  82854480.0  
5   286362680.0  135878000.0    -29830960.0  53023520.0  82854480.0  
6           NaN   94728576.0      5410088.0  50069332.0  44659244.0  
7           NaN   97702200.0     97505000.0  97603600.0     98600.0  
8   336986200.0          NaN            NaN         NaN         NaN  
9    22745560.0          NaN            NaN         NaN         NaN  
10   61743120.0          NaN            NaN         NaN         NaN  
11  113438930.0          NaN            NaN         NaN         NaN  
12          NaN   50733740.0     13866820.0  32300280.0  18433460.0  
13   37496170.0          NaN            NaN         NaN         NaN  
14          NaN   54901320.0     24257620.0  39579470.0  15321850.0  
15   40023600.0          NaN            NaN         NaN         NaN  
16          NaN   83730480.0       775296.0  42252888.0  41477592.0  
17   11295020.0   55306080.0     44948060.0  50127070.0   5179010.0  
18   11295020.0   55306080.0     44948060.0  50127070.0   5179010.0  
19  107817590.0          NaN            NaN         NaN         NaN

```

### reference/接口文档/港股通每日成交统计.md

# 港股通每日成交统计

**文档ID**: 196
**原始链接**: https://tushare.pro/document/2?doc_id=196

---

## 港股通每日成交统计

接口：ggt_daily描述：获取港股通每日成交信息，数据从2014年开始限量：单次最大1000，总量数据不限制积分：用户积2000积分可调取，5000积分以上频次相对较高，请自行提高积分，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期 （格式YYYYMMDD，下同。支持单日和多日输入）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>buy_amount</td>
<td>float</td>
<td>Y</td>
<td>买入成交金额（亿元）</td>
</tr>
<tr>
<td>buy_volume</td>
<td>float</td>
<td>Y</td>
<td>买入成交笔数（万笔）</td>
</tr>
<tr>
<td>sell_amount</td>
<td>float</td>
<td>Y</td>
<td>卖出成交金额（亿元）</td>
</tr>
<tr>
<td>sell_volume</td>
<td>float</td>
<td>Y</td>
<td>卖出成交笔数（万笔）</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

#获取单日全部统计
df = pro.ggt_daily(trade_date='20190625')

#获取多日统计信息
df = pro.ggt_daily(trade_date='20190925,20180924,20170925')

#获取时间段统计信息
df = pro.ggt_daily(start_date='20180925', end_date='20190925)
```

数据示例

```
    trade_date  buy_amount  buy_volume  sell_amount  sell_volume
0     20190925       31.22        5.54        27.07         4.55
1     20190924       37.69        5.53        39.14         6.13
2     20190923       26.69        4.43        31.50         5.01
3     20190920       35.62        6.16        33.41         5.49
4     20190919       31.80        5.83        29.34         5.24
5     20190918       26.58        5.27        28.93         6.14
6     20190917       29.92        5.76        32.70         6.30
7     20190916       44.19        7.78        50.91         8.97
8     20190910       30.79        6.04        32.89         5.99
9     20190909       35.48        7.01        34.05         6.44
10    20190906       39.46        6.98        29.47         6.07
11    20190905       57.00       10.46        37.84         7.31
12    20190904       49.68        8.43        43.17         6.17
13    20190903       33.44        6.46        23.18         4.73
14    20190902       43.02        6.91        28.06         5.64
15    20190830       35.94        6.51        26.58         6.10
16    20190829       39.11        6.89        24.95         4.60
17    20190828       39.04        7.46        27.54         5.09
18    20190827       44.36        9.44        23.12         4.84
19    20190826       55.89        9.23        22.58         4.40
20    20190823       33.91        6.28        18.83         4.66
21    20190822       38.21        7.38        19.00         4.38
22    20190821       35.38        6.42        20.39         3.77
```

### reference/接口文档/港股通每月成交统计.md

# 港股通每月成交统计

**文档ID**: 197
**原始链接**: https://tushare.pro/document/2?doc_id=197

---

## 港股通每月成交统计

接口：ggt_monthly描述：港股通每月成交信息，数据从2014年开始限量：单次最大1000积分：用户积5000积分可调取，请自行提高积分，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>month</td>
<td>str</td>
<td>N</td>
<td>月度（格式YYYYMM，下同，支持多个输入）</td>
</tr>
<tr>
<td>start_month</td>
<td>str</td>
<td>N</td>
<td>开始月度</td>
</tr>
<tr>
<td>end_month</td>
<td>str</td>
<td>N</td>
<td>结束月度</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>month</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>day_buy_amt</td>
<td>float</td>
<td>Y</td>
<td>当月日均买入成交金额（亿元）</td>
</tr>
<tr>
<td>day_buy_vol</td>
<td>float</td>
<td>Y</td>
<td>当月日均买入成交笔数（万笔）</td>
</tr>
<tr>
<td>day_sell_amt</td>
<td>float</td>
<td>Y</td>
<td>当月日均卖出成交金额（亿元）</td>
</tr>
<tr>
<td>day_sell_vol</td>
<td>float</td>
<td>Y</td>
<td>当月日均卖出成交笔数（万笔）</td>
</tr>
<tr>
<td>total_buy_amt</td>
<td>float</td>
<td>Y</td>
<td>总买入成交金额（亿元）</td>
</tr>
<tr>
<td>total_buy_vol</td>
<td>float</td>
<td>Y</td>
<td>总买入成交笔数（万笔）</td>
</tr>
<tr>
<td>total_sell_amt</td>
<td>float</td>
<td>Y</td>
<td>总卖出成交金额（亿元）</td>
</tr>
<tr>
<td>total_sell_vol</td>
<td>float</td>
<td>Y</td>
<td>总卖出成交笔数（万笔）</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

#获取单月全部统计
df = pro.ggt_monthly(trade_date='201906')

#获取多月统计信息
df = pro.ggt_monthly(trade_date='201906,201907,201709')

#获取时间段统计信息
df = pro.ggt_monthly(start_date='201809', end_date='201908')
```

数据示例

```
     month  day_buy_amt  ...  total_sell_amt  total_sell_vol
0   201908        37.77  ...          450.97           96.62
1   201907        21.84  ...          382.55           80.20
2   201906        27.45  ...          379.76           84.01
3   201905        32.58  ...          473.15           96.49
4   201904        37.52  ...          574.37          107.81
5   201903        40.92  ...          734.38          137.88
6   201902        34.70  ...          601.37          102.96
7   201901        21.44  ...          481.81          121.27
8   201812        19.56  ...          299.61           65.57
9   201811        20.44  ...          496.59          112.33
10  201810        31.36  ...          453.75           96.50
11  201809        26.58  ...          334.69           66.25
12  201808        25.67  ...          772.85          122.83
13  201807        25.25  ...          569.46           98.26
14  201806        28.27  ...          689.56          119.53
15  201805        29.71  ...          716.09          118.85
16  201804        30.49  ...          502.29           86.25
17  201803        38.74  ...          879.75          141.66
18  201802        75.70  ...          787.44          105.01
```

### reference/接口文档/游资交易每日明细.md

# 游资交易每日明细

**文档ID**: 312
**原始链接**: https://tushare.pro/document/2?doc_id=312

---

## 游资每日明细

接口：hm_detail描述：获取每日游资交易明细，数据开始于2022年8。游资分类名录，请点击游资名录限量：单次最多提取2000条记录，可循环调取，总量不限制积分：用户积10000积分可调取使用，积分获取办法请参阅积分获取办法

注：数据为当日部分数据，此处只未作为示例效果。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期(YYYYMMDD)</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>hm_name</td>
<td>str</td>
<td>N</td>
<td>游资名称</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期(YYYYMMDD)</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期(YYYYMMDD)</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>ts_name</td>
<td>str</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>buy_amount</td>
<td>float</td>
<td>Y</td>
<td>买入金额（元）</td>
</tr>
<tr>
<td>sell_amount</td>
<td>float</td>
<td>Y</td>
<td>卖出金额（元）</td>
</tr>
<tr>
<td>net_amount</td>
<td>float</td>
<td>Y</td>
<td>净买卖（元）</td>
</tr>
<tr>
<td>hm_name</td>
<td>str</td>
<td>Y</td>
<td>游资名称</td>
</tr>
<tr>
<td>hm_orgs</td>
<td>str</td>
<td>Y</td>
<td>关联机构（一般为营业部或机构专用）</td>
</tr>
<tr>
<td>tag</td>
<td>str</td>
<td>N</td>
<td>标签</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

#获取单日全部明细
df = pro.hm_detail(trade_date='20230815')

```

### reference/接口文档/现金流量表.md

# 现金流量表

**文档ID**: 44
**原始链接**: https://tushare.pro/document/2?doc_id=44

---

## 现金流量表

接口：cashflow，可以通过数据工具调试和查看数据。描述：获取上市公司现金流量表积分：用户需要至少2000积分才可以调取，具体请参阅积分获取办法提示：当前接口只能按单只股票获取其历史数据，如果需要获取某一季度全部上市公司数据，请使用cashflow_vip接口（参数一致），需积攒5000积分。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>N</td>
<td>公告日期（YYYYMMDD格式，下同）</td>
</tr>
<tr>
<td>f_ann_date</td>
<td>str</td>
<td>N</td>
<td>实际公告日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>公告开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>公告结束日期</td>
</tr>
<tr>
<td>period</td>
<td>str</td>
<td>N</td>
<td>报告期(每个季度最后一天的日期，比如20171231表示年报，20170630半年报，20170930三季报)</td>
</tr>
<tr>
<td>report_type</td>
<td>str</td>
<td>N</td>
<td>报告类型：见下方详细说明</td>
</tr>
<tr>
<td>comp_type</td>
<td>str</td>
<td>N</td>
<td>公司类型：1一般工商业 2银行 3保险 4证券</td>
</tr>
<tr>
<td>is_calc</td>
<td>int</td>
<td>N</td>
<td>是否计算报表</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS股票代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>Y</td>
<td>公告日期</td>
</tr>
<tr>
<td>f_ann_date</td>
<td>str</td>
<td>Y</td>
<td>实际公告日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>Y</td>
<td>报告期</td>
</tr>
<tr>
<td>comp_type</td>
<td>str</td>
<td>Y</td>
<td>公司类型(1一般工商业2银行3保险4证券)</td>
</tr>
<tr>
<td>report_type</td>
<td>str</td>
<td>Y</td>
<td>报表类型</td>
</tr>
<tr>
<td>end_type</td>
<td>str</td>
<td>Y</td>
<td>报告期类型</td>
</tr>
<tr>
<td>net_profit</td>
<td>float</td>
<td>Y</td>
<td>净利润</td>
</tr>
<tr>
<td>finan_exp</td>
<td>float</td>
<td>Y</td>
<td>财务费用</td>
</tr>
<tr>
<td>c_fr_sale_sg</td>
<td>float</td>
<td>Y</td>
<td>销售商品、提供劳务收到的现金</td>
</tr>
<tr>
<td>recp_tax_rends</td>
<td>float</td>
<td>Y</td>
<td>收到的税费返还</td>
</tr>
<tr>
<td>n_depos_incr_fi</td>
<td>float</td>
<td>Y</td>
<td>客户存款和同业存放款项净增加额</td>
</tr>
<tr>
<td>n_incr_loans_cb</td>
<td>float</td>
<td>Y</td>
<td>向中央银行借款净增加额</td>
</tr>
<tr>
<td>n_inc_borr_oth_fi</td>
<td>float</td>
<td>Y</td>
<td>向其他金融机构拆入资金净增加额</td>
</tr>
<tr>
<td>prem_fr_orig_contr</td>
<td>float</td>
<td>Y</td>
<td>收到原保险合同保费取得的现金</td>
</tr>
<tr>
<td>n_incr_insured_dep</td>
<td>float</td>
<td>Y</td>
<td>保户储金净增加额</td>
</tr>
<tr>
<td>n_reinsur_prem</td>
<td>float</td>
<td>Y</td>
<td>收到再保业务现金净额</td>
</tr>
<tr>
<td>n_incr_disp_tfa</td>
<td>float</td>
<td>Y</td>
<td>处置交易性金融资产净增加额</td>
</tr>
<tr>
<td>ifc_cash_incr</td>
<td>float</td>
<td>Y</td>
<td>收取利息和手续费净增加额</td>
</tr>
<tr>
<td>n_incr_disp_faas</td>
<td>float</td>
<td>Y</td>
<td>处置可供出售金融资产净增加额</td>
</tr>
<tr>
<td>n_incr_loans_oth_bank</td>
<td>float</td>
<td>Y</td>
<td>拆入资金净增加额</td>
</tr>
<tr>
<td>n_cap_incr_repur</td>
<td>float</td>
<td>Y</td>
<td>回购业务资金净增加额</td>
</tr>
<tr>
<td>c_fr_oth_operate_a</td>
<td>float</td>
<td>Y</td>
<td>收到其他与经营活动有关的现金</td>
</tr>
<tr>
<td>c_inf_fr_operate_a</td>
<td>float</td>
<td>Y</td>
<td>经营活动现金流入小计</td>
</tr>
<tr>
<td>c_paid_goods_s</td>
<td>float</td>
<td>Y</td>
<td>购买商品、接受劳务支付的现金</td>
</tr>
<tr>
<td>c_paid_to_for_empl</td>
<td>float</td>
<td>Y</td>
<td>支付给职工以及为职工支付的现金</td>
</tr>
<tr>
<td>c_paid_for_taxes</td>
<td>float</td>
<td>Y</td>
<td>支付的各项税费</td>
</tr>
<tr>
<td>n_incr_clt_loan_adv</td>
<td>float</td>
<td>Y</td>
<td>客户贷款及垫款净增加额</td>
</tr>
<tr>
<td>n_incr_dep_cbob</td>
<td>float</td>
<td>Y</td>
<td>存放央行和同业款项净增加额</td>
</tr>
<tr>
<td>c_pay_claims_orig_inco</td>
<td>float</td>
<td>Y</td>
<td>支付原保险合同赔付款项的现金</td>
</tr>
<tr>
<td>pay_handling_chrg</td>
<td>float</td>
<td>Y</td>
<td>支付手续费的现金</td>
</tr>
<tr>
<td>pay_comm_insur_plcy</td>
<td>float</td>
<td>Y</td>
<td>支付保单红利的现金</td>
</tr>
<tr>
<td>oth_cash_pay_oper_act</td>
<td>float</td>
<td>Y</td>
<td>支付其他与经营活动有关的现金</td>
</tr>
<tr>
<td>st_cash_out_act</td>
<td>float</td>
<td>Y</td>
<td>经营活动现金流出小计</td>
</tr>
<tr>
<td>n_cashflow_act</td>
<td>float</td>
<td>Y</td>
<td>经营活动产生的现金流量净额</td>
</tr>
<tr>
<td>oth_recp_ral_inv_act</td>
<td>float</td>
<td>Y</td>
<td>收到其他与投资活动有关的现金</td>
</tr>
<tr>
<td>c_disp_withdrwl_invest</td>
<td>float</td>
<td>Y</td>
<td>收回投资收到的现金</td>
</tr>
<tr>
<td>c_recp_return_invest</td>
<td>float</td>
<td>Y</td>
<td>取得投资收益收到的现金</td>
</tr>
<tr>
<td>n_recp_disp_fiolta</td>
<td>float</td>
<td>Y</td>
<td>处置固定资产、无形资产和其他长期资产收回的现金净额</td>
</tr>
<tr>
<td>n_recp_disp_sobu</td>
<td>float</td>
<td>Y</td>
<td>处置子公司及其他营业单位收到的现金净额</td>
</tr>
<tr>
<td>stot_inflows_inv_act</td>
<td>float</td>
<td>Y</td>
<td>投资活动现金流入小计</td>
</tr>
<tr>
<td>c_pay_acq_const_fiolta</td>
<td>float</td>
<td>Y</td>
<td>购建固定资产、无形资产和其他长期资产支付的现金</td>
</tr>
<tr>
<td>c_paid_invest</td>
<td>float</td>
<td>Y</td>
<td>投资支付的现金</td>
</tr>
<tr>
<td>n_disp_subs_oth_biz</td>
<td>float</td>
<td>Y</td>
<td>取得子公司及其他营业单位支付的现金净额</td>
</tr>
<tr>
<td>oth_pay_ral_inv_act</td>
<td>float</td>
<td>Y</td>
<td>支付其他与投资活动有关的现金</td>
</tr>
<tr>
<td>n_incr_pledge_loan</td>
<td>float</td>
<td>Y</td>
<td>质押贷款净增加额</td>
</tr>
<tr>
<td>stot_out_inv_act</td>
<td>float</td>
<td>Y</td>
<td>投资活动现金流出小计</td>
</tr>
<tr>
<td>n_cashflow_inv_act</td>
<td>float</td>
<td>Y</td>
<td>投资活动产生的现金流量净额</td>
</tr>
<tr>
<td>c_recp_borrow</td>
<td>float</td>
<td>Y</td>
<td>取得借款收到的现金</td>
</tr>
<tr>
<td>proc_issue_bonds</td>
<td>float</td>
<td>Y</td>
<td>发行债券收到的现金</td>
</tr>
<tr>
<td>oth_cash_recp_ral_fnc_act</td>
<td>float</td>
<td>Y</td>
<td>收到其他与筹资活动有关的现金</td>
</tr>
<tr>
<td>stot_cash_in_fnc_act</td>
<td>float</td>
<td>Y</td>
<td>筹资活动现金流入小计</td>
</tr>
<tr>
<td>free_cashflow</td>
<td>float</td>
<td>Y</td>
<td>企业自由现金流量</td>
</tr>
<tr>
<td>c_prepay_amt_borr</td>
<td>float</td>
<td>Y</td>
<td>偿还债务支付的现金</td>
</tr>
<tr>
<td>c_pay_dist_dpcp_int_exp</td>
<td>float</td>
<td>Y</td>
<td>分配股利、利润或偿付利息支付的现金</td>
</tr>
<tr>
<td>incl_dvd_profit_paid_sc_ms</td>
<td>float</td>
<td>Y</td>
<td>其中:子公司支付给少数股东的股利、利润</td>
</tr>
<tr>
<td>oth_cashpay_ral_fnc_act</td>
<td>float</td>
<td>Y</td>
<td>支付其他与筹资活动有关的现金</td>
</tr>
<tr>
<td>stot_cashout_fnc_act</td>
<td>float</td>
<td>Y</td>
<td>筹资活动现金流出小计</td>
</tr>
<tr>
<td>n_cash_flows_fnc_act</td>
<td>float</td>
<td>Y</td>
<td>筹资活动产生的现金流量净额</td>
</tr>
<tr>
<td>eff_fx_flu_cash</td>
<td>float</td>
<td>Y</td>
<td>汇率变动对现金的影响</td>
</tr>
<tr>
<td>n_incr_cash_cash_equ</td>
<td>float</td>
<td>Y</td>
<td>现金及现金等价物净增加额</td>
</tr>
<tr>
<td>c_cash_equ_beg_period</td>
<td>float</td>
<td>Y</td>
<td>期初现金及现金等价物余额</td>
</tr>
<tr>
<td>c_cash_equ_end_period</td>
<td>float</td>
<td>Y</td>
<td>期末现金及现金等价物余额</td>
</tr>
<tr>
<td>c_recp_cap_contrib</td>
<td>float</td>
<td>Y</td>
<td>吸收投资收到的现金</td>
</tr>
<tr>
<td>incl_cash_rec_saims</td>
<td>float</td>
<td>Y</td>
<td>其中:子公司吸收少数股东投资收到的现金</td>
</tr>
<tr>
<td>uncon_invest_loss</td>
<td>float</td>
<td>Y</td>
<td>未确认投资损失</td>
</tr>
<tr>
<td>prov_depr_assets</td>
<td>float</td>
<td>Y</td>
<td>加:资产减值准备</td>
</tr>
<tr>
<td>depr_fa_coga_dpba</td>
<td>float</td>
<td>Y</td>
<td>固定资产折旧、油气资产折耗、生产性生物资产折旧</td>
</tr>
<tr>
<td>amort_intang_assets</td>
<td>float</td>
<td>Y</td>
<td>无形资产摊销</td>
</tr>
<tr>
<td>lt_amort_deferred_exp</td>
<td>float</td>
<td>Y</td>
<td>长期待摊费用摊销</td>
</tr>
<tr>
<td>decr_deferred_exp</td>
<td>float</td>
<td>Y</td>
<td>待摊费用减少</td>
</tr>
<tr>
<td>incr_acc_exp</td>
<td>float</td>
<td>Y</td>
<td>预提费用增加</td>
</tr>
<tr>
<td>loss_disp_fiolta</td>
<td>float</td>
<td>Y</td>
<td>处置固定、无形资产和其他长期资产的损失</td>
</tr>
<tr>
<td>loss_scr_fa</td>
<td>float</td>
<td>Y</td>
<td>固定资产报废损失</td>
</tr>
<tr>
<td>loss_fv_chg</td>
<td>float</td>
<td>Y</td>
<td>公允价值变动损失</td>
</tr>
<tr>
<td>invest_loss</td>
<td>float</td>
<td>Y</td>
<td>投资损失</td>
</tr>
<tr>
<td>decr_def_inc_tax_assets</td>
<td>float</td>
<td>Y</td>
<td>递延所得税资产减少</td>
</tr>
<tr>
<td>incr_def_inc_tax_liab</td>
<td>float</td>
<td>Y</td>
<td>递延所得税负债增加</td>
</tr>
<tr>
<td>decr_inventories</td>
<td>float</td>
<td>Y</td>
<td>存货的减少</td>
</tr>
<tr>
<td>decr_oper_payable</td>
<td>float</td>
<td>Y</td>
<td>经营性应收项目的减少</td>
</tr>
<tr>
<td>incr_oper_payable</td>
<td>float</td>
<td>Y</td>
<td>经营性应付项目的增加</td>
</tr>
<tr>
<td>others</td>
<td>float</td>
<td>Y</td>
<td>其他</td>
</tr>
<tr>
<td>im_net_cashflow_oper_act</td>
<td>float</td>
<td>Y</td>
<td>经营活动产生的现金流量净额(间接法)</td>
</tr>
<tr>
<td>conv_debt_into_cap</td>
<td>float</td>
<td>Y</td>
<td>债务转为资本</td>
</tr>
<tr>
<td>conv_copbonds_due_within_1y</td>
<td>float</td>
<td>Y</td>
<td>一年内到期的可转换公司债券</td>
</tr>
<tr>
<td>fa_fnc_leases</td>
<td>float</td>
<td>Y</td>
<td>融资租入固定资产</td>
</tr>
<tr>
<td>im_n_incr_cash_equ</td>
<td>float</td>
<td>Y</td>
<td>现金及现金等价物净增加额(间接法)</td>
</tr>
<tr>
<td>net_dism_capital_add</td>
<td>float</td>
<td>Y</td>
<td>拆出资金净增加额</td>
</tr>
<tr>
<td>net_cash_rece_sec</td>
<td>float</td>
<td>Y</td>
<td>代理买卖证券收到的现金净额(元)</td>
</tr>
<tr>
<td>credit_impa_loss</td>
<td>float</td>
<td>Y</td>
<td>信用减值损失</td>
</tr>
<tr>
<td>use_right_asset_dep</td>
<td>float</td>
<td>Y</td>
<td>使用权资产折旧</td>
</tr>
<tr>
<td>oth_loss_asset</td>
<td>float</td>
<td>Y</td>
<td>其他资产减值损失</td>
</tr>
<tr>
<td>end_bal_cash</td>
<td>float</td>
<td>Y</td>
<td>现金的期末余额</td>
</tr>
<tr>
<td>beg_bal_cash</td>
<td>float</td>
<td>Y</td>
<td>减:现金的期初余额</td>
</tr>
<tr>
<td>end_bal_cash_equ</td>
<td>float</td>
<td>Y</td>
<td>加:现金等价物的期末余额</td>
</tr>
<tr>
<td>beg_bal_cash_equ</td>
<td>float</td>
<td>Y</td>
<td>减:现金等价物的期初余额</td>
</tr>
<tr>
<td>update_flag</td>
<td>str</td>
<td>Y</td>
<td>更新标志(1最新）</td>
</tr>
</tbody></table>
输出参数

接口使用说明

```

pro = ts.pro_api()

df = pro.cashflow(ts_code='600000.SH', start_date='20180101', end_date='20180730')

```

获取某一季度全部股票数据

```
df2 = pro.cashflow_vip(period='20181231',fields='')

```

数据样例

```
     ts_code  ann_date f_ann_date  end_date comp_type report_type    net_profit finan_exp  \
0  600000.SH  20180428   20180428  20180331         2           1           NaN      None   
1  600000.SH  20180428   20180428  20171231         2           1  5.500200e+10      None   
2  600000.SH  20180428   20180428  20171231         2           1  5.500200e+10      None
    
    

```

主要报表类型说明

<table>
<thead>
<tr>
<th>代码</th>
<th>类型</th>
<th>说明</th>
</tr>
</thead>
<tbody><tr>
<td>1</td>
<td>合并报表</td>
<td>上市公司最新报表（默认）</td>
</tr>
<tr>
<td>2</td>
<td>单季合并</td>
<td>单一季度的合并报表</td>
</tr>
<tr>
<td>3</td>
<td>调整单季合并表</td>
<td>调整后的单季合并报表（如果有）</td>
</tr>
<tr>
<td>4</td>
<td>调整合并报表</td>
<td>本年度公布上年同期的财务报表数据，报告期为上年度</td>
</tr>
<tr>
<td>5</td>
<td>调整前合并报表</td>
<td>数据发生变更，将原数据进行保留，即调整前的原数据</td>
</tr>
<tr>
<td>6</td>
<td>母公司报表</td>
<td>该公司母公司的财务报表数据</td>
</tr>
<tr>
<td>7</td>
<td>母公司单季表</td>
<td>母公司的单季度表</td>
</tr>
<tr>
<td>8</td>
<td>母公司调整单季表</td>
<td>母公司调整后的单季表</td>
</tr>
<tr>
<td>9</td>
<td>母公司调整表</td>
<td>该公司母公司的本年度公布上年同期的财务报表数据</td>
</tr>
<tr>
<td>10</td>
<td>母公司调整前报表</td>
<td>母公司调整之前的原始财务报表数据</td>
</tr>
<tr>
<td>11</td>
<td>目公司调整前合并报表</td>
<td>母公司调整之前合并报表原数据</td>
</tr>
<tr>
<td>12</td>
<td>母公司调整前报表</td>
<td>母公司报表发生变更前保留的原数据</td>
</tr>
</tbody></table>

### reference/接口文档/申万行业分类.md

# 申万行业分类

**文档ID**: 181
**原始链接**: https://tushare.pro/document/2?doc_id=181

---

## 申万行业分类

接口：index_classify描述：获取申万行业分类，可以获取申万2014年版本（28个一级分类，104个二级分类，227个三级分类）和2021年本版（31个一级分类，134个二级分类，346个三级分类）列表信息权限：用户需2000积分可以调取，具体请参阅积分获取办法

申万行业指数分类标准2021版

注：指数成分股小于5条该指数行情不发布

<table>
<thead>
<tr>
<th>行业代码</th>
<th>指数代码</th>
<th>一级行业</th>
<th>二级行业</th>
<th>三级行业</th>
<th>指数类别</th>
<th>是否发布</th>
<th>变动原因</th>
<th>成分股数</th>
</tr>
</thead>
<tbody>
<tr>
<td>110000</td>
<td>801010</td>
<td>农林牧渔</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021保留</td>
<td>100</td>
</tr>
<tr>
<td>110100</td>
<td>801016</td>
<td>农林牧渔</td>
<td>种植业</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>20</td>
</tr>
<tr>
<td>110101</td>
<td>850111</td>
<td>农林牧渔</td>
<td>种植业</td>
<td>种子</td>
<td>三级行业</td>
<td>1</td>
<td>2021改名</td>
<td>8</td>
</tr>
<tr>
<td>110102</td>
<td>850112</td>
<td>农林牧渔</td>
<td>种植业</td>
<td>粮食种植</td>
<td>三级行业</td>
<td>0</td>
<td>2021保留</td>
<td>2</td>
</tr>
<tr>
<td>110103</td>
<td>850113</td>
<td>农林牧渔</td>
<td>种植业</td>
<td>其他种植业</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>6</td>
</tr>
<tr>
<td>110104</td>
<td>850114</td>
<td>农林牧渔</td>
<td>种植业</td>
<td>食用菌</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>4</td>
</tr>
<tr>
<td>110200</td>
<td>801015</td>
<td>农林牧渔</td>
<td>渔业</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>11</td>
</tr>
<tr>
<td>110201</td>
<td>850121</td>
<td>农林牧渔</td>
<td>渔业</td>
<td>海洋捕捞</td>
<td>三级行业</td>
<td>0</td>
<td>2021保留</td>
<td>2</td>
</tr>
<tr>
<td>110202</td>
<td>850122</td>
<td>农林牧渔</td>
<td>渔业</td>
<td>水产养殖</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>9</td>
</tr>
<tr>
<td>110300</td>
<td>801011</td>
<td>农林牧渔</td>
<td>林业Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>0</td>
<td>2021保留</td>
<td>3</td>
</tr>
<tr>
<td>110301</td>
<td>850131</td>
<td>农林牧渔</td>
<td>林业Ⅱ</td>
<td>林业Ⅲ</td>
<td>三级行业</td>
<td>0</td>
<td>2021保留</td>
<td>3</td>
</tr>
<tr>
<td>110400</td>
<td>801014</td>
<td>农林牧渔</td>
<td>饲料</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>11</td>
</tr>
<tr>
<td>110402</td>
<td>850142</td>
<td>农林牧渔</td>
<td>饲料</td>
<td>畜禽饲料</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>7</td>
</tr>
<tr>
<td>110403</td>
<td>850143</td>
<td>农林牧渔</td>
<td>饲料</td>
<td>水产饲料</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>2</td>
</tr>
<tr>
<td>110404</td>
<td>850144</td>
<td>农林牧渔</td>
<td>饲料</td>
<td>宠物食品</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>2</td>
</tr>
<tr>
<td>110500</td>
<td>801012</td>
<td>农林牧渔</td>
<td>农产品加工</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>23</td>
</tr>
<tr>
<td>110501</td>
<td>850151</td>
<td>农林牧渔</td>
<td>农产品加工</td>
<td>果蔬加工</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>5</td>
</tr>
<tr>
<td>110502</td>
<td>850152</td>
<td>农林牧渔</td>
<td>农产品加工</td>
<td>粮油加工</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>6</td>
</tr>
<tr>
<td>110504</td>
<td>850154</td>
<td>农林牧渔</td>
<td>农产品加工</td>
<td>其他农产品加工</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>12</td>
</tr>
<tr>
<td>110700</td>
<td>801017</td>
<td>农林牧渔</td>
<td>养殖业</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021改名</td>
<td>20</td>
</tr>
<tr>
<td>110702</td>
<td>850172</td>
<td>农林牧渔</td>
<td>养殖业</td>
<td>生猪养殖</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>9</td>
</tr>
<tr>
<td>110703</td>
<td>850173</td>
<td>农林牧渔</td>
<td>养殖业</td>
<td>肉鸡养殖</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>7</td>
</tr>
<tr>
<td>110704</td>
<td>850174</td>
<td>农林牧渔</td>
<td>养殖业</td>
<td>其他养殖</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>4</td>
</tr>
<tr>
<td>110800</td>
<td>801018</td>
<td>农林牧渔</td>
<td>动物保健Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>10</td>
</tr>
<tr>
<td>110801</td>
<td>850181</td>
<td>农林牧渔</td>
<td>动物保健Ⅱ</td>
<td>动物保健Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>10</td>
</tr>
<tr>
<td>110900</td>
<td>801019</td>
<td>农林牧渔</td>
<td>农业综合Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>0</td>
<td>2021新增</td>
<td>2</td>
</tr>
<tr>
<td>110901</td>
<td>850191</td>
<td>农林牧渔</td>
<td>农业综合Ⅱ</td>
<td>农业综合Ⅲ</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>2</td>
</tr>
<tr>
<td>220000</td>
<td>801030</td>
<td>基础化工</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021改名</td>
<td>311</td>
</tr>
<tr>
<td>220200</td>
<td>801033</td>
<td>基础化工</td>
<td>化学原料</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>52</td>
</tr>
<tr>
<td>220201</td>
<td>850321</td>
<td>基础化工</td>
<td>化学原料</td>
<td>纯碱</td>
<td>三级行业</td>
<td>0</td>
<td>2021保留</td>
<td>4</td>
</tr>
<tr>
<td>220202</td>
<td>850322</td>
<td>基础化工</td>
<td>化学原料</td>
<td>氯碱</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>17</td>
</tr>
<tr>
<td>220203</td>
<td>850323</td>
<td>基础化工</td>
<td>化学原料</td>
<td>无机盐</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>12</td>
</tr>
<tr>
<td>220204</td>
<td>850324</td>
<td>基础化工</td>
<td>化学原料</td>
<td>其他化学原料</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>6</td>
</tr>
<tr>
<td>220205</td>
<td>850325</td>
<td>基础化工</td>
<td>化学原料</td>
<td>煤化工</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>7</td>
</tr>
<tr>
<td>220206</td>
<td>850326</td>
<td>基础化工</td>
<td>化学原料</td>
<td>钛白粉</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>6</td>
</tr>
<tr>
<td>220300</td>
<td>801034</td>
<td>基础化工</td>
<td>化学制品</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>109</td>
</tr>
<tr>
<td>220305</td>
<td>850335</td>
<td>基础化工</td>
<td>化学制品</td>
<td>涂料油墨</td>
<td>三级行业</td>
<td>1</td>
<td>2021改名</td>
<td>10</td>
</tr>
<tr>
<td>220307</td>
<td>850337</td>
<td>基础化工</td>
<td>化学制品</td>
<td>民爆制品</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>13</td>
</tr>
<tr>
<td>220308</td>
<td>850338</td>
<td>基础化工</td>
<td>化学制品</td>
<td>纺织化学制品</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>10</td>
</tr>
<tr>
<td>220309</td>
<td>850339</td>
<td>基础化工</td>
<td>化学制品</td>
<td>其他化学制品</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>37</td>
</tr>
<tr>
<td>220311</td>
<td>850382</td>
<td>基础化工</td>
<td>化学制品</td>
<td>氟化工</td>
<td>三级行业</td>
<td>1</td>
<td>2021改名</td>
<td>8</td>
</tr>
<tr>
<td>220313</td>
<td>850372</td>
<td>基础化工</td>
<td>化学制品</td>
<td>聚氨酯</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>8</td>
</tr>
<tr>
<td>220315</td>
<td>850135</td>
<td>基础化工</td>
<td>化学制品</td>
<td>食品及饲料添加剂</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>11</td>
</tr>
<tr>
<td>220316</td>
<td>850136</td>
<td>基础化工</td>
<td>化学制品</td>
<td>有机硅</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>9</td>
</tr>
<tr>
<td>220317</td>
<td>850137</td>
<td>基础化工</td>
<td>化学制品</td>
<td>胶黏剂及胶带</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>3</td>
</tr>
<tr>
<td>220400</td>
<td>801032</td>
<td>基础化工</td>
<td>化学纤维</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>21</td>
</tr>
<tr>
<td>220401</td>
<td>850341</td>
<td>基础化工</td>
<td>化学纤维</td>
<td>涤纶</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>8</td>
</tr>
<tr>
<td>220403</td>
<td>850343</td>
<td>基础化工</td>
<td>化学纤维</td>
<td>粘胶</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>5</td>
</tr>
<tr>
<td>220404</td>
<td>850344</td>
<td>基础化工</td>
<td>化学纤维</td>
<td>其他化学纤维</td>
<td>三级行业</td>
<td>0</td>
<td>2021改名</td>
<td>2</td>
</tr>
<tr>
<td>220405</td>
<td>850345</td>
<td>基础化工</td>
<td>化学纤维</td>
<td>氨纶</td>
<td>三级行业</td>
<td>0</td>
<td>2021保留</td>
<td>3</td>
</tr>
<tr>
<td>220406</td>
<td>850346</td>
<td>基础化工</td>
<td>化学纤维</td>
<td>锦纶</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>3</td>
</tr>
<tr>
<td>220500</td>
<td>801036</td>
<td>基础化工</td>
<td>塑料</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>57</td>
</tr>
<tr>
<td>220501</td>
<td>850351</td>
<td>基础化工</td>
<td>塑料</td>
<td>其他塑料制品</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>26</td>
</tr>
<tr>
<td>220503</td>
<td>850353</td>
<td>基础化工</td>
<td>塑料</td>
<td>改性塑料</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>13</td>
</tr>
<tr>
<td>220504</td>
<td>850354</td>
<td>基础化工</td>
<td>塑料</td>
<td>合成树脂</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>6</td>
</tr>
<tr>
<td>220505</td>
<td>850355</td>
<td>基础化工</td>
<td>塑料</td>
<td>膜材料</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>12</td>
</tr>
<tr>
<td>220600</td>
<td>801037</td>
<td>基础化工</td>
<td>橡胶</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>14</td>
</tr>
<tr>
<td>220602</td>
<td>850362</td>
<td>基础化工</td>
<td>橡胶</td>
<td>其他橡胶制品</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>7</td>
</tr>
<tr>
<td>220603</td>
<td>850363</td>
<td>基础化工</td>
<td>橡胶</td>
<td>炭黑</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>5</td>
</tr>
<tr>
<td>220604</td>
<td>850364</td>
<td>基础化工</td>
<td>橡胶</td>
<td>橡胶助剂</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>2</td>
</tr>
<tr>
<td>220800</td>
<td>801038</td>
<td>基础化工</td>
<td>农化制品</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>53</td>
</tr>
<tr>
<td>220801</td>
<td>850331</td>
<td>基础化工</td>
<td>农化制品</td>
<td>氮肥</td>
<td>三级行业</td>
<td>1</td>
<td>2021替换代码220301</td>
<td>5</td>
</tr>
<tr>
<td>220802</td>
<td>850332</td>
<td>基础化工</td>
<td>农化制品</td>
<td>磷肥及磷化工</td>
<td>三级行业</td>
<td>1</td>
<td>2021替换代码-改名220302</td>
<td>7</td>
</tr>
<tr>
<td>220803</td>
<td>850333</td>
<td>基础化工</td>
<td>农化制品</td>
<td>农药</td>
<td>三级行业</td>
<td>1</td>
<td>2021替换代码220303</td>
<td>28</td>
</tr>
<tr>
<td>220804</td>
<td>850336</td>
<td>基础化工</td>
<td>农化制品</td>
<td>钾肥</td>
<td>三级行业</td>
<td>0</td>
<td>2021替换代码220306</td>
<td>4</td>
</tr>
<tr>
<td>220805</td>
<td>850381</td>
<td>基础化工</td>
<td>农化制品</td>
<td>复合肥</td>
<td>三级行业</td>
<td>1</td>
<td>2021替换代码220310</td>
<td>9</td>
</tr>
<tr>
<td>220900</td>
<td>801039</td>
<td>基础化工</td>
<td>非金属材料Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>5</td>
</tr>
<tr>
<td>220901</td>
<td>850523</td>
<td>基础化工</td>
<td>非金属材料Ⅱ</td>
<td>非金属材料Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021替换代码240203</td>
<td>5</td>
</tr>
<tr>
<td>230000</td>
<td>801040</td>
<td>钢铁</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021保留</td>
<td>43</td>
</tr>
<tr>
<td>230300</td>
<td>801043</td>
<td>钢铁</td>
<td>冶钢原料</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>7</td>
</tr>
<tr>
<td>230301</td>
<td>850431</td>
<td>钢铁</td>
<td>冶钢原料</td>
<td>铁矿石</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>4</td>
</tr>
<tr>
<td>230302</td>
<td>850432</td>
<td>钢铁</td>
<td>冶钢原料</td>
<td>冶钢辅料</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>3</td>
</tr>
<tr>
<td>230400</td>
<td>801044</td>
<td>钢铁</td>
<td>普钢</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>24</td>
</tr>
<tr>
<td>230401</td>
<td>850441</td>
<td>钢铁</td>
<td>普钢</td>
<td>长材</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>3</td>
</tr>
<tr>
<td>230402</td>
<td>850442</td>
<td>钢铁</td>
<td>普钢</td>
<td>板材</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>18</td>
</tr>
<tr>
<td>230403</td>
<td>850443</td>
<td>钢铁</td>
<td>普钢</td>
<td>钢铁管材</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>3</td>
</tr>
<tr>
<td>230500</td>
<td>801045</td>
<td>钢铁</td>
<td>特钢Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>12</td>
</tr>
<tr>
<td>230501</td>
<td>850412</td>
<td>钢铁</td>
<td>特钢Ⅱ</td>
<td>特钢Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021替换代码230102</td>
<td>12</td>
</tr>
<tr>
<td>240000</td>
<td>801050</td>
<td>有色金属</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021保留</td>
<td>125</td>
</tr>
<tr>
<td>240200</td>
<td>801051</td>
<td>有色金属</td>
<td>金属新材料</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021改名</td>
<td>20</td>
</tr>
<tr>
<td>240201</td>
<td>850521</td>
<td>有色金属</td>
<td>金属新材料</td>
<td>其他金属新材料</td>
<td>三级行业</td>
<td>1</td>
<td>2021改名</td>
<td>9</td>
</tr>
<tr>
<td>240202</td>
<td>850522</td>
<td>有色金属</td>
<td>金属新材料</td>
<td>磁性材料</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>11</td>
</tr>
<tr>
<td>240300</td>
<td>801055</td>
<td>有色金属</td>
<td>工业金属</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>56</td>
</tr>
<tr>
<td>240301</td>
<td>850551</td>
<td>有色金属</td>
<td>工业金属</td>
<td>铝</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>31</td>
</tr>
<tr>
<td>240302</td>
<td>850552</td>
<td>有色金属</td>
<td>工业金属</td>
<td>铜</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>13</td>
</tr>
<tr>
<td>240303</td>
<td>850553</td>
<td>有色金属</td>
<td>工业金属</td>
<td>铅锌</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>12</td>
</tr>
<tr>
<td>240400</td>
<td>801053</td>
<td>有色金属</td>
<td>贵金属</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021改名</td>
<td>13</td>
</tr>
<tr>
<td>240401</td>
<td>850531</td>
<td>有色金属</td>
<td>贵金属</td>
<td>黄金</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>11</td>
</tr>
<tr>
<td>240402</td>
<td>850532</td>
<td>有色金属</td>
<td>贵金属</td>
<td>白银</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>2</td>
</tr>
<tr>
<td>240500</td>
<td>801054</td>
<td>有色金属</td>
<td>小金属</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021改名</td>
<td>29</td>
</tr>
<tr>
<td>240501</td>
<td>850541</td>
<td>有色金属</td>
<td>小金属</td>
<td>稀土</td>
<td>三级行业</td>
<td>0</td>
<td>2021保留</td>
<td>4</td>
</tr>
<tr>
<td>240502</td>
<td>850542</td>
<td>有色金属</td>
<td>小金属</td>
<td>钨</td>
<td>三级行业</td>
<td>0</td>
<td>2021保留</td>
<td>4</td>
</tr>
<tr>
<td>240504</td>
<td>850544</td>
<td>有色金属</td>
<td>小金属</td>
<td>其他小金属</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>18</td>
</tr>
<tr>
<td>240505</td>
<td>850545</td>
<td>有色金属</td>
<td>小金属</td>
<td>钼</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>3</td>
</tr>
<tr>
<td>240600</td>
<td>801056</td>
<td>有色金属</td>
<td>能源金属</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>7</td>
</tr>
<tr>
<td>240601</td>
<td>850561</td>
<td>有色金属</td>
<td>能源金属</td>
<td>钴</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>3</td>
</tr>
<tr>
<td>240602</td>
<td>850562</td>
<td>有色金属</td>
<td>能源金属</td>
<td>镍</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>0</td>
</tr>
<tr>
<td>240603</td>
<td>850543</td>
<td>有色金属</td>
<td>能源金属</td>
<td>锂</td>
<td>三级行业</td>
<td>0</td>
<td>2021替换代码240503</td>
<td>4</td>
</tr>
<tr>
<td>270000</td>
<td>801080</td>
<td>电子</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021保留</td>
<td>284</td>
</tr>
<tr>
<td>270100</td>
<td>801081</td>
<td>电子</td>
<td>半导体</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>49</td>
</tr>
<tr>
<td>270102</td>
<td>850812</td>
<td>电子</td>
<td>半导体</td>
<td>分立器件</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>9</td>
</tr>
<tr>
<td>270103</td>
<td>850813</td>
<td>电子</td>
<td>半导体</td>
<td>半导体材料</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>8</td>
</tr>
<tr>
<td>270104</td>
<td>850814</td>
<td>电子</td>
<td>半导体</td>
<td>数字芯片设计</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>14</td>
</tr>
<tr>
<td>270105</td>
<td>850815</td>
<td>电子</td>
<td>半导体</td>
<td>模拟芯片设计</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>6</td>
</tr>
<tr>
<td>270106</td>
<td>850816</td>
<td>电子</td>
<td>半导体</td>
<td>集成电路制造</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>1</td>
</tr>
<tr>
<td>270107</td>
<td>850817</td>
<td>电子</td>
<td>半导体</td>
<td>集成电路封测</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>6</td>
</tr>
<tr>
<td>270108</td>
<td>850818</td>
<td>电子</td>
<td>半导体</td>
<td>半导体设备</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>5</td>
</tr>
<tr>
<td>270200</td>
<td>801083</td>
<td>电子</td>
<td>元件</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>43</td>
</tr>
<tr>
<td>270202</td>
<td>850822</td>
<td>电子</td>
<td>元件</td>
<td>印制电路板</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>32</td>
</tr>
<tr>
<td>270203</td>
<td>850823</td>
<td>电子</td>
<td>元件</td>
<td>被动元件</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>11</td>
</tr>
<tr>
<td>270300</td>
<td>801084</td>
<td>电子</td>
<td>光学光电子</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>76</td>
</tr>
<tr>
<td>270301</td>
<td>850831</td>
<td>电子</td>
<td>光学光电子</td>
<td>面板</td>
<td>三级行业</td>
<td>1</td>
<td>2021改名</td>
<td>33</td>
</tr>
<tr>
<td>270302</td>
<td>850832</td>
<td>电子</td>
<td>光学光电子</td>
<td>LED</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>29</td>
</tr>
<tr>
<td>270303</td>
<td>850833</td>
<td>电子</td>
<td>光学光电子</td>
<td>光学元件</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>14</td>
</tr>
<tr>
<td>270400</td>
<td>801082</td>
<td>电子</td>
<td>其他电子Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>26</td>
</tr>
<tr>
<td>270401</td>
<td>850841</td>
<td>电子</td>
<td>其他电子Ⅱ</td>
<td>其他电子Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>26</td>
</tr>
<tr>
<td>270500</td>
<td>801085</td>
<td>电子</td>
<td>消费电子</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021改名</td>
<td>74</td>
</tr>
<tr>
<td>270503</td>
<td>850853</td>
<td>电子</td>
<td>消费电子</td>
<td>品牌消费电子</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>5</td>
</tr>
<tr>
<td>270504</td>
<td>850854</td>
<td>电子</td>
<td>消费电子</td>
<td>消费电子零部件及组装</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>69</td>
</tr>
<tr>
<td>270600</td>
<td>801086</td>
<td>电子</td>
<td>电子化学品Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>16</td>
</tr>
<tr>
<td>270601</td>
<td>850861</td>
<td>电子</td>
<td>电子化学品Ⅱ</td>
<td>电子化学品Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>16</td>
</tr>
<tr>
<td>280000</td>
<td>801880</td>
<td>汽车</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021保留</td>
<td>221</td>
</tr>
<tr>
<td>280200</td>
<td>801093</td>
<td>汽车</td>
<td>汽车零部件</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>171</td>
</tr>
<tr>
<td>280202</td>
<td>850922</td>
<td>汽车</td>
<td>汽车零部件</td>
<td>车身附件及饰件</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>23</td>
</tr>
<tr>
<td>280203</td>
<td>850923</td>
<td>汽车</td>
<td>汽车零部件</td>
<td>底盘与发动机系统</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>78</td>
</tr>
<tr>
<td>280204</td>
<td>850924</td>
<td>汽车</td>
<td>汽车零部件</td>
<td>轮胎轮毂</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>18</td>
</tr>
<tr>
<td>280205</td>
<td>850925</td>
<td>汽车</td>
<td>汽车零部件</td>
<td>其他汽车零部件</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>33</td>
</tr>
<tr>
<td>280206</td>
<td>850926</td>
<td>汽车</td>
<td>汽车零部件</td>
<td>汽车电子电气系统</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>19</td>
</tr>
<tr>
<td>280300</td>
<td>801092</td>
<td>汽车</td>
<td>汽车服务</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>14</td>
</tr>
<tr>
<td>280302</td>
<td>850232</td>
<td>汽车</td>
<td>汽车服务</td>
<td>汽车经销商</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>9</td>
</tr>
<tr>
<td>280303</td>
<td>850233</td>
<td>汽车</td>
<td>汽车服务</td>
<td>汽车综合服务</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>5</td>
</tr>
<tr>
<td>280400</td>
<td>801881</td>
<td>汽车</td>
<td>摩托车及其他</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021改名</td>
<td>14</td>
</tr>
<tr>
<td>280401</td>
<td>858811</td>
<td>汽车</td>
<td>摩托车及其他</td>
<td>其他运输设备</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>6</td>
</tr>
<tr>
<td>280402</td>
<td>858812</td>
<td>汽车</td>
<td>摩托车及其他</td>
<td>摩托车</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>8</td>
</tr>
<tr>
<td>280500</td>
<td>801095</td>
<td>汽车</td>
<td>乘用车</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>9</td>
</tr>
<tr>
<td>280501</td>
<td>850951</td>
<td>汽车</td>
<td>乘用车</td>
<td>电动乘用车</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>1</td>
</tr>
<tr>
<td>280502</td>
<td>850952</td>
<td>汽车</td>
<td>乘用车</td>
<td>综合乘用车</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>8</td>
</tr>
<tr>
<td>280600</td>
<td>801096</td>
<td>汽车</td>
<td>商用车</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>13</td>
</tr>
<tr>
<td>280601</td>
<td>850912</td>
<td>汽车</td>
<td>商用车</td>
<td>商用载货车</td>
<td>三级行业</td>
<td>1</td>
<td>2021替换代码280102</td>
<td>7</td>
</tr>
<tr>
<td>280602</td>
<td>850913</td>
<td>汽车</td>
<td>商用车</td>
<td>商用载客车</td>
<td>三级行业</td>
<td>1</td>
<td>2021替换代码280103</td>
<td>6</td>
</tr>
<tr>
<td>330000</td>
<td>801110</td>
<td>家用电器</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021保留</td>
<td>77</td>
</tr>
<tr>
<td>330100</td>
<td>801111</td>
<td>家用电器</td>
<td>白色家电</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>10</td>
</tr>
<tr>
<td>330102</td>
<td>851112</td>
<td>家用电器</td>
<td>白色家电</td>
<td>空调</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>5</td>
</tr>
<tr>
<td>330106</td>
<td>851116</td>
<td>家用电器</td>
<td>白色家电</td>
<td>冰洗</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>5</td>
</tr>
<tr>
<td>330200</td>
<td>801112</td>
<td>家用电器</td>
<td>黑色家电</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021改名</td>
<td>9</td>
</tr>
<tr>
<td>330201</td>
<td>851121</td>
<td>家用电器</td>
<td>黑色家电</td>
<td>彩电</td>
<td>三级行业</td>
<td>0</td>
<td>2021保留</td>
<td>4</td>
</tr>
<tr>
<td>330202</td>
<td>851122</td>
<td>家用电器</td>
<td>黑色家电</td>
<td>其他黑色家电</td>
<td>三级行业</td>
<td>1</td>
<td>2021改名</td>
<td>5</td>
</tr>
<tr>
<td>330300</td>
<td>801113</td>
<td>家用电器</td>
<td>小家电</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>14</td>
</tr>
<tr>
<td>330301</td>
<td>851131</td>
<td>家用电器</td>
<td>小家电</td>
<td>厨房小家电</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>11</td>
</tr>
<tr>
<td>330302</td>
<td>851132</td>
<td>家用电器</td>
<td>小家电</td>
<td>清洁小家电</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>2</td>
</tr>
<tr>
<td>330303</td>
<td>851133</td>
<td>家用电器</td>
<td>小家电</td>
<td>个护小家电</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>1</td>
</tr>
<tr>
<td>330400</td>
<td>801114</td>
<td>家用电器</td>
<td>厨卫电器</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>9</td>
</tr>
<tr>
<td>330401</td>
<td>851141</td>
<td>家用电器</td>
<td>厨卫电器</td>
<td>厨房电器</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>6</td>
</tr>
<tr>
<td>330402</td>
<td>851142</td>
<td>家用电器</td>
<td>厨卫电器</td>
<td>卫浴电器</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>3</td>
</tr>
<tr>
<td>330500</td>
<td>801115</td>
<td>家用电器</td>
<td>照明设备Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>8</td>
</tr>
<tr>
<td>330501</td>
<td>851151</td>
<td>家用电器</td>
<td>照明设备Ⅱ</td>
<td>照明设备Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>8</td>
</tr>
<tr>
<td>330600</td>
<td>801116</td>
<td>家用电器</td>
<td>家电零部件Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>24</td>
</tr>
<tr>
<td>330601</td>
<td>851161</td>
<td>家用电器</td>
<td>家电零部件Ⅱ</td>
<td>家电零部件Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>24</td>
</tr>
<tr>
<td>330700</td>
<td>801117</td>
<td>家用电器</td>
<td>其他家电Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>0</td>
<td>2021新增</td>
<td>3</td>
</tr>
<tr>
<td>330701</td>
<td>851171</td>
<td>家用电器</td>
<td>其他家电Ⅱ</td>
<td>其他家电Ⅲ</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>3</td>
</tr>
<tr>
<td>340000</td>
<td>801120</td>
<td>食品饮料</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021保留</td>
<td>113</td>
</tr>
<tr>
<td>340400</td>
<td>801124</td>
<td>食品饮料</td>
<td>食品加工</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>18</td>
</tr>
<tr>
<td>340401</td>
<td>851241</td>
<td>食品饮料</td>
<td>食品加工</td>
<td>肉制品</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>6</td>
</tr>
<tr>
<td>340404</td>
<td>851244</td>
<td>食品饮料</td>
<td>食品加工</td>
<td>其他食品</td>
<td>三级行业</td>
<td>0</td>
<td>2021改名</td>
<td>0</td>
</tr>
<tr>
<td>340406</td>
<td>851246</td>
<td>食品饮料</td>
<td>食品加工</td>
<td>预加工食品</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>7</td>
</tr>
<tr>
<td>340407</td>
<td>851247</td>
<td>食品饮料</td>
<td>食品加工</td>
<td>保健品</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>5</td>
</tr>
<tr>
<td>340500</td>
<td>801125</td>
<td>食品饮料</td>
<td>白酒Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>19</td>
</tr>
<tr>
<td>340501</td>
<td>851251</td>
<td>食品饮料</td>
<td>白酒Ⅱ</td>
<td>白酒Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>19</td>
</tr>
<tr>
<td>340600</td>
<td>801126</td>
<td>食品饮料</td>
<td>非白酒</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>17</td>
</tr>
<tr>
<td>340601</td>
<td>851232</td>
<td>食品饮料</td>
<td>非白酒</td>
<td>啤酒</td>
<td>三级行业</td>
<td>1</td>
<td>2021替换代码340302</td>
<td>7</td>
</tr>
<tr>
<td>340602</td>
<td>851233</td>
<td>食品饮料</td>
<td>非白酒</td>
<td>其他酒类</td>
<td>三级行业</td>
<td>1</td>
<td>2021替换代码340303</td>
<td>10</td>
</tr>
<tr>
<td>340700</td>
<td>801127</td>
<td>食品饮料</td>
<td>饮料乳品</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>26</td>
</tr>
<tr>
<td>340701</td>
<td>851271</td>
<td>食品饮料</td>
<td>饮料乳品</td>
<td>软饮料</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>8</td>
</tr>
<tr>
<td>340702</td>
<td>851243</td>
<td>食品饮料</td>
<td>饮料乳品</td>
<td>乳品</td>
<td>三级行业</td>
<td>1</td>
<td>2021替换代码340403</td>
<td>18</td>
</tr>
<tr>
<td>340800</td>
<td>801128</td>
<td>食品饮料</td>
<td>休闲食品</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>19</td>
</tr>
<tr>
<td>340801</td>
<td>851281</td>
<td>食品饮料</td>
<td>休闲食品</td>
<td>零食</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>9</td>
</tr>
<tr>
<td>340802</td>
<td>851282</td>
<td>食品饮料</td>
<td>休闲食品</td>
<td>烘焙食品</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>8</td>
</tr>
<tr>
<td>340803</td>
<td>851283</td>
<td>食品饮料</td>
<td>休闲食品</td>
<td>熟食</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>2</td>
</tr>
<tr>
<td>340900</td>
<td>801129</td>
<td>食品饮料</td>
<td>调味发酵品Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>14</td>
</tr>
<tr>
<td>340901</td>
<td>851242</td>
<td>食品饮料</td>
<td>调味发酵品Ⅱ</td>
<td>调味发酵品Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021替换代码340402</td>
<td>14</td>
</tr>
<tr>
<td>350000</td>
<td>801130</td>
<td>纺织服饰</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021改名</td>
<td>113</td>
</tr>
<tr>
<td>350100</td>
<td>801131</td>
<td>纺织服饰</td>
<td>纺织制造</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>38</td>
</tr>
<tr>
<td>350102</td>
<td>851312</td>
<td>纺织服饰</td>
<td>纺织制造</td>
<td>棉纺</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>9</td>
</tr>
<tr>
<td>350104</td>
<td>851314</td>
<td>纺织服饰</td>
<td>纺织制造</td>
<td>印染</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>5</td>
</tr>
<tr>
<td>350105</td>
<td>851315</td>
<td>纺织服饰</td>
<td>纺织制造</td>
<td>辅料</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>5</td>
</tr>
<tr>
<td>350106</td>
<td>851316</td>
<td>纺织服饰</td>
<td>纺织制造</td>
<td>其他纺织</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>18</td>
</tr>
<tr>
<td>350107</td>
<td>851317</td>
<td>纺织服饰</td>
<td>纺织制造</td>
<td>纺织鞋类制造</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>1</td>
</tr>
<tr>
<td>350200</td>
<td>801132</td>
<td>纺织服饰</td>
<td>服装家纺</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>59</td>
</tr>
<tr>
<td>350205</td>
<td>851325</td>
<td>纺织服饰</td>
<td>服装家纺</td>
<td>鞋帽及其他</td>
<td>三级行业</td>
<td>1</td>
<td>2021改名</td>
<td>16</td>
</tr>
<tr>
<td>350206</td>
<td>851326</td>
<td>纺织服饰</td>
<td>服装家纺</td>
<td>家纺</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>6</td>
</tr>
<tr>
<td>350208</td>
<td>851328</td>
<td>纺织服饰</td>
<td>服装家纺</td>
<td>运动服装</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>3</td>
</tr>
<tr>
<td>350209</td>
<td>851329</td>
<td>纺织服饰</td>
<td>服装家纺</td>
<td>非运动服装</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>34</td>
</tr>
<tr>
<td>350300</td>
<td>801133</td>
<td>纺织服饰</td>
<td>饰品</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>16</td>
</tr>
<tr>
<td>350301</td>
<td>851331</td>
<td>纺织服饰</td>
<td>饰品</td>
<td>钟表珠宝</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>14</td>
</tr>
<tr>
<td>350302</td>
<td>851332</td>
<td>纺织服饰</td>
<td>饰品</td>
<td>多品类奢侈品</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>0</td>
</tr>
<tr>
<td>350303</td>
<td>851333</td>
<td>纺织服饰</td>
<td>饰品</td>
<td>其他饰品</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>2</td>
</tr>
<tr>
<td>360000</td>
<td>801140</td>
<td>轻工制造</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021保留</td>
<td>131</td>
</tr>
<tr>
<td>360100</td>
<td>801143</td>
<td>轻工制造</td>
<td>造纸</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>22</td>
</tr>
<tr>
<td>360102</td>
<td>851412</td>
<td>轻工制造</td>
<td>造纸</td>
<td>大宗用纸</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>11</td>
</tr>
<tr>
<td>360103</td>
<td>851413</td>
<td>轻工制造</td>
<td>造纸</td>
<td>特种纸</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>11</td>
</tr>
<tr>
<td>360200</td>
<td>801141</td>
<td>轻工制造</td>
<td>包装印刷</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>37</td>
</tr>
<tr>
<td>360202</td>
<td>851422</td>
<td>轻工制造</td>
<td>包装印刷</td>
<td>印刷</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>5</td>
</tr>
<tr>
<td>360203</td>
<td>851423</td>
<td>轻工制造</td>
<td>包装印刷</td>
<td>金属包装</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>7</td>
</tr>
<tr>
<td>360204</td>
<td>851424</td>
<td>轻工制造</td>
<td>包装印刷</td>
<td>塑料包装</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>5</td>
</tr>
<tr>
<td>360205</td>
<td>851425</td>
<td>轻工制造</td>
<td>包装印刷</td>
<td>纸包装</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>16</td>
</tr>
<tr>
<td>360206</td>
<td>851426</td>
<td>轻工制造</td>
<td>包装印刷</td>
<td>综合包装</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>4</td>
</tr>
<tr>
<td>360300</td>
<td>801142</td>
<td>轻工制造</td>
<td>家居用品</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021改名</td>
<td>58</td>
</tr>
<tr>
<td>360306</td>
<td>851436</td>
<td>轻工制造</td>
<td>家居用品</td>
<td>瓷砖地板</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>10</td>
</tr>
<tr>
<td>360307</td>
<td>851437</td>
<td>轻工制造</td>
<td>家居用品</td>
<td>成品家居</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>14</td>
</tr>
<tr>
<td>360308</td>
<td>851438</td>
<td>轻工制造</td>
<td>家居用品</td>
<td>定制家居</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>13</td>
</tr>
<tr>
<td>360309</td>
<td>851439</td>
<td>轻工制造</td>
<td>家居用品</td>
<td>卫浴制品</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>5</td>
</tr>
<tr>
<td>360311</td>
<td>851491</td>
<td>轻工制造</td>
<td>家居用品</td>
<td>其他家居用品</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>16</td>
</tr>
<tr>
<td>360500</td>
<td>801145</td>
<td>轻工制造</td>
<td>文娱用品</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>14</td>
</tr>
<tr>
<td>360501</td>
<td>851451</td>
<td>轻工制造</td>
<td>文娱用品</td>
<td>文化用品</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>3</td>
</tr>
<tr>
<td>360502</td>
<td>851452</td>
<td>轻工制造</td>
<td>文娱用品</td>
<td>娱乐用品</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>11</td>
</tr>
<tr>
<td>370000</td>
<td>801150</td>
<td>医药生物</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021保留</td>
<td>331</td>
</tr>
<tr>
<td>370100</td>
<td>801151</td>
<td>医药生物</td>
<td>化学制药</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>111</td>
</tr>
<tr>
<td>370101</td>
<td>851511</td>
<td>医药生物</td>
<td>化学制药</td>
<td>原料药</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>29</td>
</tr>
<tr>
<td>370102</td>
<td>851512</td>
<td>医药生物</td>
<td>化学制药</td>
<td>化学制剂</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>82</td>
</tr>
<tr>
<td>370200</td>
<td>801155</td>
<td>医药生物</td>
<td>中药Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>70</td>
</tr>
<tr>
<td>370201</td>
<td>851521</td>
<td>医药生物</td>
<td>中药Ⅱ</td>
<td>中药Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>70</td>
</tr>
<tr>
<td>370300</td>
<td>801152</td>
<td>医药生物</td>
<td>生物制品</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>27</td>
</tr>
<tr>
<td>370302</td>
<td>851522</td>
<td>医药生物</td>
<td>生物制品</td>
<td>血液制品</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>6</td>
</tr>
<tr>
<td>370303</td>
<td>851523</td>
<td>医药生物</td>
<td>生物制品</td>
<td>疫苗</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>5</td>
</tr>
<tr>
<td>370304</td>
<td>851524</td>
<td>医药生物</td>
<td>生物制品</td>
<td>其他生物制品</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>16</td>
</tr>
<tr>
<td>370400</td>
<td>801154</td>
<td>医药生物</td>
<td>医药商业</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>32</td>
</tr>
<tr>
<td>370402</td>
<td>851542</td>
<td>医药生物</td>
<td>医药商业</td>
<td>医药流通</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>25</td>
</tr>
<tr>
<td>370403</td>
<td>851543</td>
<td>医药生物</td>
<td>医药商业</td>
<td>线下药店</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>7</td>
</tr>
<tr>
<td>370404</td>
<td>851544</td>
<td>医药生物</td>
<td>医药商业</td>
<td>互联网药店</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>0</td>
</tr>
<tr>
<td>370500</td>
<td>801153</td>
<td>医药生物</td>
<td>医疗器械</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>62</td>
</tr>
<tr>
<td>370502</td>
<td>851532</td>
<td>医药生物</td>
<td>医疗器械</td>
<td>医疗设备</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>18</td>
</tr>
<tr>
<td>370503</td>
<td>851533</td>
<td>医药生物</td>
<td>医疗器械</td>
<td>医疗耗材</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>23</td>
</tr>
<tr>
<td>370504</td>
<td>851534</td>
<td>医药生物</td>
<td>医疗器械</td>
<td>体外诊断</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>21</td>
</tr>
<tr>
<td>370600</td>
<td>801156</td>
<td>医药生物</td>
<td>医疗服务</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>29</td>
</tr>
<tr>
<td>370602</td>
<td>851562</td>
<td>医药生物</td>
<td>医疗服务</td>
<td>诊断服务</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>4</td>
</tr>
<tr>
<td>370603</td>
<td>851563</td>
<td>医药生物</td>
<td>医疗服务</td>
<td>医疗研发外包</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>12</td>
</tr>
<tr>
<td>370604</td>
<td>851564</td>
<td>医药生物</td>
<td>医疗服务</td>
<td>医院</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>12</td>
</tr>
<tr>
<td>370605</td>
<td>851565</td>
<td>医药生物</td>
<td>医疗服务</td>
<td>其他医疗服务</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>1</td>
</tr>
<tr>
<td>410000</td>
<td>801160</td>
<td>公用事业</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021保留</td>
<td>120</td>
</tr>
<tr>
<td>410100</td>
<td>801161</td>
<td>公用事业</td>
<td>电力</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>92</td>
</tr>
<tr>
<td>410101</td>
<td>851611</td>
<td>公用事业</td>
<td>电力</td>
<td>火力发电</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>28</td>
</tr>
<tr>
<td>410102</td>
<td>851612</td>
<td>公用事业</td>
<td>电力</td>
<td>水力发电</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>11</td>
</tr>
<tr>
<td>410104</td>
<td>851614</td>
<td>公用事业</td>
<td>电力</td>
<td>热力服务</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>15</td>
</tr>
<tr>
<td>410106</td>
<td>851616</td>
<td>公用事业</td>
<td>电力</td>
<td>光伏发电</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>13</td>
</tr>
<tr>
<td>410107</td>
<td>851617</td>
<td>公用事业</td>
<td>电力</td>
<td>风力发电</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>8</td>
</tr>
<tr>
<td>410108</td>
<td>851618</td>
<td>公用事业</td>
<td>电力</td>
<td>核力发电</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>2</td>
</tr>
<tr>
<td>410109</td>
<td>851619</td>
<td>公用事业</td>
<td>电力</td>
<td>其他能源发电</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>1</td>
</tr>
<tr>
<td>410110</td>
<td>851610</td>
<td>公用事业</td>
<td>电力</td>
<td>电能综合服务</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>14</td>
</tr>
<tr>
<td>410300</td>
<td>801163</td>
<td>公用事业</td>
<td>燃气Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>28</td>
</tr>
<tr>
<td>410301</td>
<td>851631</td>
<td>公用事业</td>
<td>燃气Ⅱ</td>
<td>燃气Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>28</td>
</tr>
<tr>
<td>420000</td>
<td>801170</td>
<td>交通运输</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021保留</td>
<td>128</td>
</tr>
<tr>
<td>420800</td>
<td>801178</td>
<td>交通运输</td>
<td>物流</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>49</td>
</tr>
<tr>
<td>420802</td>
<td>851782</td>
<td>交通运输</td>
<td>物流</td>
<td>原材料供应链服务</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>14</td>
</tr>
<tr>
<td>420803</td>
<td>851783</td>
<td>交通运输</td>
<td>物流</td>
<td>中间产品及消费品供应链服务</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>8</td>
</tr>
<tr>
<td>420804</td>
<td>851784</td>
<td>交通运输</td>
<td>物流</td>
<td>快递</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>5</td>
</tr>
<tr>
<td>420805</td>
<td>851785</td>
<td>交通运输</td>
<td>物流</td>
<td>跨境物流</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>9</td>
</tr>
<tr>
<td>420806</td>
<td>851786</td>
<td>交通运输</td>
<td>物流</td>
<td>仓储物流</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>5</td>
</tr>
<tr>
<td>420807</td>
<td>851787</td>
<td>交通运输</td>
<td>物流</td>
<td>公路货运</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>8</td>
</tr>
<tr>
<td>420900</td>
<td>801179</td>
<td>交通运输</td>
<td>铁路公路</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>38</td>
</tr>
<tr>
<td>420901</td>
<td>851731</td>
<td>交通运输</td>
<td>铁路公路</td>
<td>高速公路</td>
<td>三级行业</td>
<td>1</td>
<td>2021替换代码420201</td>
<td>22</td>
</tr>
<tr>
<td>420902</td>
<td>851721</td>
<td>交通运输</td>
<td>铁路公路</td>
<td>公交</td>
<td>三级行业</td>
<td>1</td>
<td>2021替换代码420301</td>
<td>9</td>
</tr>
<tr>
<td>420903</td>
<td>851771</td>
<td>交通运输</td>
<td>铁路公路</td>
<td>铁路运输</td>
<td>三级行业</td>
<td>1</td>
<td>2021替换代码420701</td>
<td>7</td>
</tr>
<tr>
<td>421000</td>
<td>801991</td>
<td>交通运输</td>
<td>航空机场</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>12</td>
</tr>
<tr>
<td>421001</td>
<td>851741</td>
<td>交通运输</td>
<td>航空机场</td>
<td>航空运输</td>
<td>三级行业</td>
<td>1</td>
<td>2021替换代码420401</td>
<td>8</td>
</tr>
<tr>
<td>421002</td>
<td>851751</td>
<td>交通运输</td>
<td>航空机场</td>
<td>机场</td>
<td>三级行业</td>
<td>0</td>
<td>2021替换代码420501</td>
<td>4</td>
</tr>
<tr>
<td>421100</td>
<td>801992</td>
<td>交通运输</td>
<td>航运港口</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>29</td>
</tr>
<tr>
<td>421101</td>
<td>851761</td>
<td>交通运输</td>
<td>航运港口</td>
<td>航运</td>
<td>三级行业</td>
<td>1</td>
<td>2021替换代码420601</td>
<td>12</td>
</tr>
<tr>
<td>421102</td>
<td>851711</td>
<td>交通运输</td>
<td>航运港口</td>
<td>港口</td>
<td>三级行业</td>
<td>1</td>
<td>2021替换代码420101</td>
<td>17</td>
</tr>
<tr>
<td>430000</td>
<td>801180</td>
<td>房地产</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021保留</td>
<td>131</td>
</tr>
<tr>
<td>430100</td>
<td>801181</td>
<td>房地产</td>
<td>房地产开发</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>122</td>
</tr>
<tr>
<td>430101</td>
<td>851811</td>
<td>房地产</td>
<td>房地产开发</td>
<td>住宅开发</td>
<td>三级行业</td>
<td>1</td>
<td>2021改名</td>
<td>101</td>
</tr>
<tr>
<td>430102</td>
<td>851812</td>
<td>房地产</td>
<td>房地产开发</td>
<td>商业地产</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>10</td>
</tr>
<tr>
<td>430103</td>
<td>851813</td>
<td>房地产</td>
<td>房地产开发</td>
<td>产业地产</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>11</td>
</tr>
<tr>
<td>430300</td>
<td>801183</td>
<td>房地产</td>
<td>房地产服务</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>9</td>
</tr>
<tr>
<td>430301</td>
<td>851831</td>
<td>房地产</td>
<td>房地产服务</td>
<td>物业管理</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>6</td>
</tr>
<tr>
<td>430302</td>
<td>851832</td>
<td>房地产</td>
<td>房地产服务</td>
<td>房产租赁经纪</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>3</td>
</tr>
<tr>
<td>430303</td>
<td>851833</td>
<td>房地产</td>
<td>房地产服务</td>
<td>房地产综合服务</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>0</td>
</tr>
<tr>
<td>450000</td>
<td>801200</td>
<td>商贸零售</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021保留</td>
<td>104</td>
</tr>
<tr>
<td>450200</td>
<td>801202</td>
<td>商贸零售</td>
<td>贸易Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>15</td>
</tr>
<tr>
<td>450201</td>
<td>852021</td>
<td>商贸零售</td>
<td>贸易Ⅱ</td>
<td>贸易Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>15</td>
</tr>
<tr>
<td>450300</td>
<td>801203</td>
<td>商贸零售</td>
<td>一般零售</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>68</td>
</tr>
<tr>
<td>450301</td>
<td>852031</td>
<td>商贸零售</td>
<td>一般零售</td>
<td>百货</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>25</td>
</tr>
<tr>
<td>450302</td>
<td>852032</td>
<td>商贸零售</td>
<td>一般零售</td>
<td>超市</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>11</td>
</tr>
<tr>
<td>450303</td>
<td>852033</td>
<td>商贸零售</td>
<td>一般零售</td>
<td>多业态零售</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>16</td>
</tr>
<tr>
<td>450304</td>
<td>852034</td>
<td>商贸零售</td>
<td>一般零售</td>
<td>商业物业经营</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>16</td>
</tr>
<tr>
<td>450400</td>
<td>801204</td>
<td>商贸零售</td>
<td>专业连锁Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021改名</td>
<td>7</td>
</tr>
<tr>
<td>450401</td>
<td>852041</td>
<td>商贸零售</td>
<td>专业连锁Ⅱ</td>
<td>专业连锁Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>7</td>
</tr>
<tr>
<td>450600</td>
<td>801206</td>
<td>商贸零售</td>
<td>互联网电商</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>13</td>
</tr>
<tr>
<td>450601</td>
<td>852061</td>
<td>商贸零售</td>
<td>互联网电商</td>
<td>综合电商</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>2</td>
</tr>
<tr>
<td>450602</td>
<td>852062</td>
<td>商贸零售</td>
<td>互联网电商</td>
<td>跨境电商</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>6</td>
</tr>
<tr>
<td>450603</td>
<td>852063</td>
<td>商贸零售</td>
<td>互联网电商</td>
<td>电商服务</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>5</td>
</tr>
<tr>
<td>450700</td>
<td>801207</td>
<td>商贸零售</td>
<td>旅游零售Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>0</td>
<td>2021新增</td>
<td>1</td>
</tr>
<tr>
<td>450701</td>
<td>852071</td>
<td>商贸零售</td>
<td>旅游零售Ⅱ</td>
<td>旅游零售Ⅲ</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>1</td>
</tr>
<tr>
<td>460000</td>
<td>801210</td>
<td>社会服务</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021改名</td>
<td>72</td>
</tr>
<tr>
<td>460600</td>
<td>801216</td>
<td>社会服务</td>
<td>体育Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>0</td>
<td>2021新增</td>
<td>4</td>
</tr>
<tr>
<td>460601</td>
<td>852161</td>
<td>社会服务</td>
<td>体育Ⅱ</td>
<td>体育Ⅲ</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>4</td>
</tr>
<tr>
<td>460700</td>
<td>801217</td>
<td>社会服务</td>
<td>本地生活服务Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>0</td>
<td>2021新增</td>
<td>0</td>
</tr>
<tr>
<td>460701</td>
<td>852171</td>
<td>社会服务</td>
<td>本地生活服务Ⅱ</td>
<td>本地生活服务Ⅲ</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>0</td>
</tr>
<tr>
<td>460800</td>
<td>801218</td>
<td>社会服务</td>
<td>专业服务</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>16</td>
</tr>
<tr>
<td>460801</td>
<td>852181</td>
<td>社会服务</td>
<td>专业服务</td>
<td>人力资源服务</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>1</td>
</tr>
<tr>
<td>460802</td>
<td>852182</td>
<td>社会服务</td>
<td>专业服务</td>
<td>检测服务</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>9</td>
</tr>
<tr>
<td>460803</td>
<td>852183</td>
<td>社会服务</td>
<td>专业服务</td>
<td>会展服务</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>5</td>
</tr>
<tr>
<td>460804</td>
<td>852184</td>
<td>社会服务</td>
<td>专业服务</td>
<td>其他专业服务</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>1</td>
</tr>
<tr>
<td>460900</td>
<td>801219</td>
<td>社会服务</td>
<td>酒店餐饮</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>10</td>
</tr>
<tr>
<td>460901</td>
<td>852121</td>
<td>社会服务</td>
<td>酒店餐饮</td>
<td>酒店</td>
<td>三级行业</td>
<td>1</td>
<td>2021替换代码460201</td>
<td>6</td>
</tr>
<tr>
<td>460902</td>
<td>852141</td>
<td>社会服务</td>
<td>酒店餐饮</td>
<td>餐饮</td>
<td>三级行业</td>
<td>0</td>
<td>2021替换代码460401</td>
<td>4</td>
</tr>
<tr>
<td>461000</td>
<td>801993</td>
<td>社会服务</td>
<td>旅游及景区</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>21</td>
</tr>
<tr>
<td>461001</td>
<td>859931</td>
<td>社会服务</td>
<td>旅游及景区</td>
<td>博彩</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>0</td>
</tr>
<tr>
<td>461002</td>
<td>852111</td>
<td>社会服务</td>
<td>旅游及景区</td>
<td>人工景区</td>
<td>三级行业</td>
<td>1</td>
<td>2021替换代码460101</td>
<td>6</td>
</tr>
<tr>
<td>461003</td>
<td>852112</td>
<td>社会服务</td>
<td>旅游及景区</td>
<td>自然景区</td>
<td>三级行业</td>
<td>1</td>
<td>2021替换代码460102</td>
<td>10</td>
</tr>
<tr>
<td>461004</td>
<td>852131</td>
<td>社会服务</td>
<td>旅游及景区</td>
<td>旅游综合</td>
<td>三级行业</td>
<td>1</td>
<td>2021替换代码460301</td>
<td>5</td>
</tr>
<tr>
<td>461100</td>
<td>801994</td>
<td>社会服务</td>
<td>教育</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>21</td>
</tr>
<tr>
<td>461101</td>
<td>859851</td>
<td>社会服务</td>
<td>教育</td>
<td>学历教育</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>2</td>
</tr>
<tr>
<td>461102</td>
<td>859852</td>
<td>社会服务</td>
<td>教育</td>
<td>培训教育</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>15</td>
</tr>
<tr>
<td>461103</td>
<td>859853</td>
<td>社会服务</td>
<td>教育</td>
<td>教育运营及其他</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>4</td>
</tr>
<tr>
<td>480000</td>
<td>801780</td>
<td>银行</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021保留</td>
<td>41</td>
</tr>
<tr>
<td>480200</td>
<td>801782</td>
<td>银行</td>
<td>国有大型银行Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>6</td>
</tr>
<tr>
<td>480201</td>
<td>857821</td>
<td>银行</td>
<td>国有大型银行Ⅱ</td>
<td>国有大型银行Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>6</td>
</tr>
<tr>
<td>480300</td>
<td>801783</td>
<td>银行</td>
<td>股份制银行Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>9</td>
</tr>
<tr>
<td>480301</td>
<td>857831</td>
<td>银行</td>
<td>股份制银行Ⅱ</td>
<td>股份制银行Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>9</td>
</tr>
<tr>
<td>480400</td>
<td>801784</td>
<td>银行</td>
<td>城商行Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>16</td>
</tr>
<tr>
<td>480401</td>
<td>857841</td>
<td>银行</td>
<td>城商行Ⅱ</td>
<td>城商行Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>16</td>
</tr>
<tr>
<td>480500</td>
<td>801785</td>
<td>银行</td>
<td>农商行Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>10</td>
</tr>
<tr>
<td>480501</td>
<td>857851</td>
<td>银行</td>
<td>农商行Ⅱ</td>
<td>农商行Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>10</td>
</tr>
<tr>
<td>480600</td>
<td>801786</td>
<td>银行</td>
<td>其他银行Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>0</td>
<td>2021新增</td>
<td>0</td>
</tr>
<tr>
<td>480601</td>
<td>857861</td>
<td>银行</td>
<td>其他银行Ⅱ</td>
<td>其他银行Ⅲ</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>0</td>
</tr>
<tr>
<td>490000</td>
<td>801790</td>
<td>非银金融</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021保留</td>
<td>87</td>
</tr>
<tr>
<td>490100</td>
<td>801193</td>
<td>非银金融</td>
<td>证券Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>49</td>
</tr>
<tr>
<td>490101</td>
<td>851931</td>
<td>非银金融</td>
<td>证券Ⅱ</td>
<td>证券Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>49</td>
</tr>
<tr>
<td>490200</td>
<td>801194</td>
<td>非银金融</td>
<td>保险Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>7</td>
</tr>
<tr>
<td>490201</td>
<td>851941</td>
<td>非银金融</td>
<td>保险Ⅱ</td>
<td>保险Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>7</td>
</tr>
<tr>
<td>490300</td>
<td>801191</td>
<td>非银金融</td>
<td>多元金融</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>31</td>
</tr>
<tr>
<td>490302</td>
<td>851922</td>
<td>非银金融</td>
<td>多元金融</td>
<td>金融控股</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>13</td>
</tr>
<tr>
<td>490303</td>
<td>851923</td>
<td>非银金融</td>
<td>多元金融</td>
<td>期货</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>2</td>
</tr>
<tr>
<td>490304</td>
<td>851924</td>
<td>非银金融</td>
<td>多元金融</td>
<td>信托</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>3</td>
</tr>
<tr>
<td>490305</td>
<td>851925</td>
<td>非银金融</td>
<td>多元金融</td>
<td>租赁</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>4</td>
</tr>
<tr>
<td>490306</td>
<td>851926</td>
<td>非银金融</td>
<td>多元金融</td>
<td>金融信息服务</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>3</td>
</tr>
<tr>
<td>490307</td>
<td>851927</td>
<td>非银金融</td>
<td>多元金融</td>
<td>资产管理</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>5</td>
</tr>
<tr>
<td>490308</td>
<td>851928</td>
<td>非银金融</td>
<td>多元金融</td>
<td>其他多元金融</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>1</td>
</tr>
<tr>
<td>510000</td>
<td>801230</td>
<td>综合</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021保留</td>
<td>40</td>
</tr>
<tr>
<td>510100</td>
<td>801231</td>
<td>综合</td>
<td>综合Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>40</td>
</tr>
<tr>
<td>510101</td>
<td>852311</td>
<td>综合</td>
<td>综合Ⅱ</td>
<td>综合Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>40</td>
</tr>
<tr>
<td>610000</td>
<td>801710</td>
<td>建筑材料</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021保留</td>
<td>76</td>
</tr>
<tr>
<td>610100</td>
<td>801711</td>
<td>建筑材料</td>
<td>水泥</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021改名</td>
<td>25</td>
</tr>
<tr>
<td>610101</td>
<td>857111</td>
<td>建筑材料</td>
<td>水泥</td>
<td>水泥制造</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>18</td>
</tr>
<tr>
<td>610102</td>
<td>857112</td>
<td>建筑材料</td>
<td>水泥</td>
<td>水泥制品</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>7</td>
</tr>
<tr>
<td>610200</td>
<td>801712</td>
<td>建筑材料</td>
<td>玻璃玻纤</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021改名</td>
<td>16</td>
</tr>
<tr>
<td>610201</td>
<td>857121</td>
<td>建筑材料</td>
<td>玻璃玻纤</td>
<td>玻璃制造</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>9</td>
</tr>
<tr>
<td>610202</td>
<td>857122</td>
<td>建筑材料</td>
<td>玻璃玻纤</td>
<td>玻纤制造</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>7</td>
</tr>
<tr>
<td>610300</td>
<td>801713</td>
<td>建筑材料</td>
<td>装修建材</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021改名</td>
<td>35</td>
</tr>
<tr>
<td>610301</td>
<td>850615</td>
<td>建筑材料</td>
<td>装修建材</td>
<td>耐火材料</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>5</td>
</tr>
<tr>
<td>610302</td>
<td>850616</td>
<td>建筑材料</td>
<td>装修建材</td>
<td>管材</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>8</td>
</tr>
<tr>
<td>610303</td>
<td>850614</td>
<td>建筑材料</td>
<td>装修建材</td>
<td>其他建材</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>17</td>
</tr>
<tr>
<td>610304</td>
<td>850617</td>
<td>建筑材料</td>
<td>装修建材</td>
<td>防水材料</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>3</td>
</tr>
<tr>
<td>610305</td>
<td>850618</td>
<td>建筑材料</td>
<td>装修建材</td>
<td>涂料</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>2</td>
</tr>
<tr>
<td>620000</td>
<td>801720</td>
<td>建筑装饰</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021保留</td>
<td>147</td>
</tr>
<tr>
<td>620100</td>
<td>801721</td>
<td>建筑装饰</td>
<td>房屋建设Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>9</td>
</tr>
<tr>
<td>620101</td>
<td>850623</td>
<td>建筑装饰</td>
<td>房屋建设Ⅱ</td>
<td>房屋建设Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>9</td>
</tr>
<tr>
<td>620200</td>
<td>801722</td>
<td>建筑装饰</td>
<td>装修装饰Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>28</td>
</tr>
<tr>
<td>620201</td>
<td>857221</td>
<td>建筑装饰</td>
<td>装修装饰Ⅱ</td>
<td>装修装饰Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>28</td>
</tr>
<tr>
<td>620300</td>
<td>801723</td>
<td>建筑装饰</td>
<td>基础建设</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>46</td>
</tr>
<tr>
<td>620306</td>
<td>857236</td>
<td>建筑装饰</td>
<td>基础建设</td>
<td>基建市政工程</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>23</td>
</tr>
<tr>
<td>620307</td>
<td>857251</td>
<td>建筑装饰</td>
<td>基础建设</td>
<td>园林工程</td>
<td>三级行业</td>
<td>1</td>
<td>2021替换代码620501</td>
<td>23</td>
</tr>
<tr>
<td>620400</td>
<td>801724</td>
<td>建筑装饰</td>
<td>专业工程</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>34</td>
</tr>
<tr>
<td>620401</td>
<td>857241</td>
<td>建筑装饰</td>
<td>专业工程</td>
<td>钢结构</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>9</td>
</tr>
<tr>
<td>620402</td>
<td>857242</td>
<td>建筑装饰</td>
<td>专业工程</td>
<td>化学工程</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>7</td>
</tr>
<tr>
<td>620403</td>
<td>857243</td>
<td>建筑装饰</td>
<td>专业工程</td>
<td>国际工程</td>
<td>三级行业</td>
<td>1</td>
<td>2021改名</td>
<td>5</td>
</tr>
<tr>
<td>620404</td>
<td>857244</td>
<td>建筑装饰</td>
<td>专业工程</td>
<td>其他专业工程</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>13</td>
</tr>
<tr>
<td>620600</td>
<td>801726</td>
<td>建筑装饰</td>
<td>工程咨询服务Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>30</td>
</tr>
<tr>
<td>620601</td>
<td>857261</td>
<td>建筑装饰</td>
<td>工程咨询服务Ⅱ</td>
<td>工程咨询服务Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>30</td>
</tr>
<tr>
<td>630000</td>
<td>801730</td>
<td>电力设备</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021改名</td>
<td>239</td>
</tr>
<tr>
<td>630100</td>
<td>801731</td>
<td>电力设备</td>
<td>电机Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>19</td>
</tr>
<tr>
<td>630101</td>
<td>850741</td>
<td>电力设备</td>
<td>电机Ⅱ</td>
<td>电机Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>19</td>
</tr>
<tr>
<td>630300</td>
<td>801733</td>
<td>电力设备</td>
<td>其他电源设备Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021改名</td>
<td>25</td>
</tr>
<tr>
<td>630301</td>
<td>857331</td>
<td>电力设备</td>
<td>其他电源设备Ⅱ</td>
<td>综合电力设备商</td>
<td>三级行业</td>
<td>0</td>
<td>2021保留</td>
<td>3</td>
</tr>
<tr>
<td>630304</td>
<td>857334</td>
<td>电力设备</td>
<td>其他电源设备Ⅱ</td>
<td>火电设备</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>6</td>
</tr>
<tr>
<td>630306</td>
<td>857336</td>
<td>电力设备</td>
<td>其他电源设备Ⅱ</td>
<td>其他电源设备Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>16</td>
</tr>
<tr>
<td>630500</td>
<td>801735</td>
<td>电力设备</td>
<td>光伏设备</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>32</td>
</tr>
<tr>
<td>630501</td>
<td>857351</td>
<td>电力设备</td>
<td>光伏设备</td>
<td>硅料硅片</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>3</td>
</tr>
<tr>
<td>630502</td>
<td>857352</td>
<td>电力设备</td>
<td>光伏设备</td>
<td>光伏电池组件</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>9</td>
</tr>
<tr>
<td>630503</td>
<td>857353</td>
<td>电力设备</td>
<td>光伏设备</td>
<td>逆变器</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>3</td>
</tr>
<tr>
<td>630504</td>
<td>857354</td>
<td>电力设备</td>
<td>光伏设备</td>
<td>光伏辅材</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>10</td>
</tr>
<tr>
<td>630505</td>
<td>857355</td>
<td>电力设备</td>
<td>光伏设备</td>
<td>光伏加工设备</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>7</td>
</tr>
<tr>
<td>630600</td>
<td>801736</td>
<td>电力设备</td>
<td>风电设备</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>18</td>
</tr>
<tr>
<td>630601</td>
<td>857361</td>
<td>电力设备</td>
<td>风电设备</td>
<td>风电整机</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>4</td>
</tr>
<tr>
<td>630602</td>
<td>857362</td>
<td>电力设备</td>
<td>风电设备</td>
<td>风电零部件</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>14</td>
</tr>
<tr>
<td>630700</td>
<td>801737</td>
<td>电力设备</td>
<td>电池</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>41</td>
</tr>
<tr>
<td>630701</td>
<td>857371</td>
<td>电力设备</td>
<td>电池</td>
<td>锂电池</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>12</td>
</tr>
<tr>
<td>630702</td>
<td>857372</td>
<td>电力设备</td>
<td>电池</td>
<td>电池化学品</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>17</td>
</tr>
<tr>
<td>630703</td>
<td>857373</td>
<td>电力设备</td>
<td>电池</td>
<td>锂电专用设备</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>5</td>
</tr>
<tr>
<td>630704</td>
<td>857374</td>
<td>电力设备</td>
<td>电池</td>
<td>燃料电池</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>0</td>
</tr>
<tr>
<td>630705</td>
<td>857375</td>
<td>电力设备</td>
<td>电池</td>
<td>蓄电池及其他电池</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>7</td>
</tr>
<tr>
<td>630800</td>
<td>801738</td>
<td>电力设备</td>
<td>电网设备</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>104</td>
</tr>
<tr>
<td>630801</td>
<td>857381</td>
<td>电力设备</td>
<td>电网设备</td>
<td>输变电设备</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>27</td>
</tr>
<tr>
<td>630802</td>
<td>857382</td>
<td>电力设备</td>
<td>电网设备</td>
<td>配电设备</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>16</td>
</tr>
<tr>
<td>630803</td>
<td>857321</td>
<td>电力设备</td>
<td>电网设备</td>
<td>电网自动化设备</td>
<td>三级行业</td>
<td>1</td>
<td>2021替换代码630201</td>
<td>18</td>
</tr>
<tr>
<td>630804</td>
<td>857323</td>
<td>电力设备</td>
<td>电网设备</td>
<td>电工仪器仪表</td>
<td>三级行业</td>
<td>1</td>
<td>2021替换代码-改名630203</td>
<td>14</td>
</tr>
<tr>
<td>630805</td>
<td>857344</td>
<td>电力设备</td>
<td>电网设备</td>
<td>线缆部件及其他</td>
<td>三级行业</td>
<td>1</td>
<td>2021替换代码630204</td>
<td>29</td>
</tr>
<tr>
<td>640000</td>
<td>801890</td>
<td>机械设备</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021保留</td>
<td>379</td>
</tr>
<tr>
<td>640100</td>
<td>801072</td>
<td>机械设备</td>
<td>通用设备</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021改名</td>
<td>161</td>
</tr>
<tr>
<td>640101</td>
<td>850711</td>
<td>机械设备</td>
<td>通用设备</td>
<td>机床工具</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>13</td>
</tr>
<tr>
<td>640103</td>
<td>850713</td>
<td>机械设备</td>
<td>通用设备</td>
<td>磨具磨料</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>13</td>
</tr>
<tr>
<td>640105</td>
<td>850715</td>
<td>机械设备</td>
<td>通用设备</td>
<td>制冷空调设备</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>12</td>
</tr>
<tr>
<td>640106</td>
<td>850716</td>
<td>机械设备</td>
<td>通用设备</td>
<td>其他通用设备</td>
<td>三级行业</td>
<td>1</td>
<td>2021改名</td>
<td>31</td>
</tr>
<tr>
<td>640107</td>
<td>850731</td>
<td>机械设备</td>
<td>通用设备</td>
<td>仪器仪表</td>
<td>三级行业</td>
<td>1</td>
<td>2021替换代码640301</td>
<td>32</td>
</tr>
<tr>
<td>640108</td>
<td>850751</td>
<td>机械设备</td>
<td>通用设备</td>
<td>金属制品</td>
<td>三级行业</td>
<td>1</td>
<td>2021替换代码640401</td>
<td>60</td>
</tr>
<tr>
<td>640200</td>
<td>801074</td>
<td>机械设备</td>
<td>专用设备</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>133</td>
</tr>
<tr>
<td>640203</td>
<td>850725</td>
<td>机械设备</td>
<td>专用设备</td>
<td>能源及重型设备</td>
<td>三级行业</td>
<td>1</td>
<td>2021改名</td>
<td>38</td>
</tr>
<tr>
<td>640204</td>
<td>850728</td>
<td>机械设备</td>
<td>专用设备</td>
<td>楼宇设备</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>15</td>
</tr>
<tr>
<td>640206</td>
<td>850721</td>
<td>机械设备</td>
<td>专用设备</td>
<td>纺织服装设备</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>10</td>
</tr>
<tr>
<td>640207</td>
<td>850723</td>
<td>机械设备</td>
<td>专用设备</td>
<td>农用机械</td>
<td>三级行业</td>
<td>0</td>
<td>2021保留</td>
<td>3</td>
</tr>
<tr>
<td>640208</td>
<td>850726</td>
<td>机械设备</td>
<td>专用设备</td>
<td>印刷包装机械</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>9</td>
</tr>
<tr>
<td>640209</td>
<td>850727</td>
<td>机械设备</td>
<td>专用设备</td>
<td>其他专用设备</td>
<td>三级行业</td>
<td>1</td>
<td>2021改名</td>
<td>58</td>
</tr>
<tr>
<td>640500</td>
<td>801076</td>
<td>机械设备</td>
<td>轨交设备Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021改名</td>
<td>21</td>
</tr>
<tr>
<td>640501</td>
<td>850936</td>
<td>机械设备</td>
<td>轨交设备Ⅱ</td>
<td>轨交设备Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021改名</td>
<td>21</td>
</tr>
<tr>
<td>640600</td>
<td>801077</td>
<td>机械设备</td>
<td>工程机械</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>21</td>
</tr>
<tr>
<td>640601</td>
<td>850771</td>
<td>机械设备</td>
<td>工程机械</td>
<td>工程机械整机</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>16</td>
</tr>
<tr>
<td>640602</td>
<td>850772</td>
<td>机械设备</td>
<td>工程机械</td>
<td>工程机械器件</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>5</td>
</tr>
<tr>
<td>640700</td>
<td>801078</td>
<td>机械设备</td>
<td>自动化设备</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>43</td>
</tr>
<tr>
<td>640701</td>
<td>850781</td>
<td>机械设备</td>
<td>自动化设备</td>
<td>机器人</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>11</td>
</tr>
<tr>
<td>640702</td>
<td>850782</td>
<td>机械设备</td>
<td>自动化设备</td>
<td>工控设备</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>17</td>
</tr>
<tr>
<td>640703</td>
<td>850783</td>
<td>机械设备</td>
<td>自动化设备</td>
<td>激光设备</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>6</td>
</tr>
<tr>
<td>640704</td>
<td>850784</td>
<td>机械设备</td>
<td>自动化设备</td>
<td>其他自动化设备</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>9</td>
</tr>
<tr>
<td>650000</td>
<td>801740</td>
<td>国防军工</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021保留</td>
<td>97</td>
</tr>
<tr>
<td>650100</td>
<td>801741</td>
<td>国防军工</td>
<td>航天装备Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>8</td>
</tr>
<tr>
<td>650101</td>
<td>857411</td>
<td>国防军工</td>
<td>航天装备Ⅱ</td>
<td>航天装备Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>8</td>
</tr>
<tr>
<td>650200</td>
<td>801742</td>
<td>国防军工</td>
<td>航空装备Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>35</td>
</tr>
<tr>
<td>650201</td>
<td>857421</td>
<td>国防军工</td>
<td>航空装备Ⅱ</td>
<td>航空装备Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>35</td>
</tr>
<tr>
<td>650300</td>
<td>801743</td>
<td>国防军工</td>
<td>地面兵装Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>9</td>
</tr>
<tr>
<td>650301</td>
<td>857431</td>
<td>国防军工</td>
<td>地面兵装Ⅱ</td>
<td>地面兵装Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021保留</td>
<td>9</td>
</tr>
<tr>
<td>650400</td>
<td>801744</td>
<td>国防军工</td>
<td>航海装备Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021改名</td>
<td>12</td>
</tr>
<tr>
<td>650401</td>
<td>850935</td>
<td>国防军工</td>
<td>航海装备Ⅱ</td>
<td>航海装备Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021改名</td>
<td>12</td>
</tr>
<tr>
<td>650500</td>
<td>801745</td>
<td>国防军工</td>
<td>军工电子Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>33</td>
</tr>
<tr>
<td>650501</td>
<td>857451</td>
<td>国防军工</td>
<td>军工电子Ⅱ</td>
<td>军工电子Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>33</td>
</tr>
<tr>
<td>710000</td>
<td>801750</td>
<td>计算机</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021保留</td>
<td>239</td>
</tr>
<tr>
<td>710100</td>
<td>801101</td>
<td>计算机</td>
<td>计算机设备</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>64</td>
</tr>
<tr>
<td>710102</td>
<td>850702</td>
<td>计算机</td>
<td>计算机设备</td>
<td>安防设备</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>16</td>
</tr>
<tr>
<td>710103</td>
<td>850703</td>
<td>计算机</td>
<td>计算机设备</td>
<td>其他计算机设备</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>48</td>
</tr>
<tr>
<td>710300</td>
<td>801103</td>
<td>计算机</td>
<td>IT服务Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>90</td>
</tr>
<tr>
<td>710301</td>
<td>852226</td>
<td>计算机</td>
<td>IT服务Ⅱ</td>
<td>IT服务Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021替换代码710202</td>
<td>90</td>
</tr>
<tr>
<td>710400</td>
<td>801104</td>
<td>计算机</td>
<td>软件开发</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>85</td>
</tr>
<tr>
<td>710401</td>
<td>851041</td>
<td>计算机</td>
<td>软件开发</td>
<td>垂直应用软件</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>69</td>
</tr>
<tr>
<td>710402</td>
<td>851042</td>
<td>计算机</td>
<td>软件开发</td>
<td>横向通用软件</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>16</td>
</tr>
<tr>
<td>720000</td>
<td>801760</td>
<td>传媒</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021保留</td>
<td>149</td>
</tr>
<tr>
<td>720400</td>
<td>801764</td>
<td>传媒</td>
<td>游戏Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>38</td>
</tr>
<tr>
<td>720401</td>
<td>857641</td>
<td>传媒</td>
<td>游戏Ⅱ</td>
<td>游戏Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>38</td>
</tr>
<tr>
<td>720500</td>
<td>801765</td>
<td>传媒</td>
<td>广告营销</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>38</td>
</tr>
<tr>
<td>720501</td>
<td>857651</td>
<td>传媒</td>
<td>广告营销</td>
<td>营销代理</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>34</td>
</tr>
<tr>
<td>720502</td>
<td>857652</td>
<td>传媒</td>
<td>广告营销</td>
<td>广告媒体</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>4</td>
</tr>
<tr>
<td>720600</td>
<td>801766</td>
<td>传媒</td>
<td>影视院线</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>23</td>
</tr>
<tr>
<td>720601</td>
<td>857661</td>
<td>传媒</td>
<td>影视院线</td>
<td>影视动漫制作</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>19</td>
</tr>
<tr>
<td>720602</td>
<td>857662</td>
<td>传媒</td>
<td>影视院线</td>
<td>院线</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>4</td>
</tr>
<tr>
<td>720700</td>
<td>801767</td>
<td>传媒</td>
<td>数字媒体</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>11</td>
</tr>
<tr>
<td>720701</td>
<td>857671</td>
<td>传媒</td>
<td>数字媒体</td>
<td>视频媒体</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>2</td>
</tr>
<tr>
<td>720702</td>
<td>857672</td>
<td>传媒</td>
<td>数字媒体</td>
<td>音频媒体</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>0</td>
</tr>
<tr>
<td>720703</td>
<td>857673</td>
<td>传媒</td>
<td>数字媒体</td>
<td>图片媒体</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>1</td>
</tr>
<tr>
<td>720704</td>
<td>857674</td>
<td>传媒</td>
<td>数字媒体</td>
<td>门户网站</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>7</td>
</tr>
<tr>
<td>720705</td>
<td>857675</td>
<td>传媒</td>
<td>数字媒体</td>
<td>文字媒体</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>1</td>
</tr>
<tr>
<td>720706</td>
<td>857676</td>
<td>传媒</td>
<td>数字媒体</td>
<td>其他数字媒体</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>0</td>
</tr>
<tr>
<td>720800</td>
<td>801768</td>
<td>传媒</td>
<td>社交Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>0</td>
<td>2021新增</td>
<td>0</td>
</tr>
<tr>
<td>720801</td>
<td>857681</td>
<td>传媒</td>
<td>社交Ⅱ</td>
<td>社交Ⅲ</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>0</td>
</tr>
<tr>
<td>720900</td>
<td>801769</td>
<td>传媒</td>
<td>出版</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>27</td>
</tr>
<tr>
<td>720901</td>
<td>857691</td>
<td>传媒</td>
<td>出版</td>
<td>教育出版</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>10</td>
</tr>
<tr>
<td>720902</td>
<td>857692</td>
<td>传媒</td>
<td>出版</td>
<td>大众出版</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>17</td>
</tr>
<tr>
<td>720903</td>
<td>857693</td>
<td>传媒</td>
<td>出版</td>
<td>其他出版</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>0</td>
</tr>
<tr>
<td>721000</td>
<td>801995</td>
<td>传媒</td>
<td>电视广播Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>12</td>
</tr>
<tr>
<td>721001</td>
<td>859951</td>
<td>传媒</td>
<td>电视广播Ⅱ</td>
<td>电视广播Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>12</td>
</tr>
<tr>
<td>730000</td>
<td>801770</td>
<td>通信</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021保留</td>
<td>100</td>
</tr>
<tr>
<td>730100</td>
<td>801223</td>
<td>通信</td>
<td>通信服务</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021改名</td>
<td>34</td>
</tr>
<tr>
<td>730102</td>
<td>852212</td>
<td>通信</td>
<td>通信服务</td>
<td>电信运营商</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>4</td>
</tr>
<tr>
<td>730103</td>
<td>852213</td>
<td>通信</td>
<td>通信服务</td>
<td>通信工程及服务</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>19</td>
</tr>
<tr>
<td>730104</td>
<td>852214</td>
<td>通信</td>
<td>通信服务</td>
<td>通信应用增值服务</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>11</td>
</tr>
<tr>
<td>730200</td>
<td>801102</td>
<td>通信</td>
<td>通信设备</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021保留</td>
<td>66</td>
</tr>
<tr>
<td>730204</td>
<td>851024</td>
<td>通信</td>
<td>通信设备</td>
<td>通信网络设备及器件</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>24</td>
</tr>
<tr>
<td>730205</td>
<td>851025</td>
<td>通信</td>
<td>通信设备</td>
<td>通信线缆及配套</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>11</td>
</tr>
<tr>
<td>730206</td>
<td>851026</td>
<td>通信</td>
<td>通信设备</td>
<td>通信终端及配件</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>23</td>
</tr>
<tr>
<td>730207</td>
<td>851027</td>
<td>通信</td>
<td>通信设备</td>
<td>其他通信设备</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>8</td>
</tr>
<tr>
<td>740000</td>
<td>801950</td>
<td>煤炭</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021新增</td>
<td>38</td>
</tr>
<tr>
<td>740100</td>
<td>801951</td>
<td>煤炭</td>
<td>煤炭开采</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>29</td>
</tr>
<tr>
<td>740101</td>
<td>859511</td>
<td>煤炭</td>
<td>煤炭开采</td>
<td>动力煤</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>18</td>
</tr>
<tr>
<td>740102</td>
<td>859512</td>
<td>煤炭</td>
<td>煤炭开采</td>
<td>焦煤</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>11</td>
</tr>
<tr>
<td>740200</td>
<td>801952</td>
<td>煤炭</td>
<td>焦炭Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>9</td>
</tr>
<tr>
<td>740201</td>
<td>859521</td>
<td>煤炭</td>
<td>焦炭Ⅱ</td>
<td>焦炭Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>9</td>
</tr>
<tr>
<td>750000</td>
<td>801960</td>
<td>石油石化</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021新增</td>
<td>47</td>
</tr>
<tr>
<td>750100</td>
<td>801961</td>
<td>石油石化</td>
<td>油气开采Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>0</td>
<td>2021新增</td>
<td>4</td>
</tr>
<tr>
<td>750101</td>
<td>859611</td>
<td>石油石化</td>
<td>油气开采Ⅱ</td>
<td>油气开采Ⅲ</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>4</td>
</tr>
<tr>
<td>750200</td>
<td>801962</td>
<td>石油石化</td>
<td>油服工程</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>14</td>
</tr>
<tr>
<td>750201</td>
<td>859621</td>
<td>石油石化</td>
<td>油服工程</td>
<td>油田服务</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>7</td>
</tr>
<tr>
<td>750202</td>
<td>859622</td>
<td>石油石化</td>
<td>油服工程</td>
<td>油气及炼化工程</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>7</td>
</tr>
<tr>
<td>750300</td>
<td>801963</td>
<td>石油石化</td>
<td>炼化及贸易</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>29</td>
</tr>
<tr>
<td>750301</td>
<td>859631</td>
<td>石油石化</td>
<td>炼化及贸易</td>
<td>炼油化工</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>9</td>
</tr>
<tr>
<td>750302</td>
<td>859632</td>
<td>石油石化</td>
<td>炼化及贸易</td>
<td>油品石化贸易</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>6</td>
</tr>
<tr>
<td>750303</td>
<td>859633</td>
<td>石油石化</td>
<td>炼化及贸易</td>
<td>其他石化</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>14</td>
</tr>
<tr>
<td>760000</td>
<td>801970</td>
<td>环保</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021新增</td>
<td>97</td>
</tr>
<tr>
<td>760100</td>
<td>801971</td>
<td>环保</td>
<td>环境治理</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>82</td>
</tr>
<tr>
<td>760101</td>
<td>859711</td>
<td>环保</td>
<td>环境治理</td>
<td>大气治理</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>8</td>
</tr>
<tr>
<td>760102</td>
<td>859712</td>
<td>环保</td>
<td>环境治理</td>
<td>水务及水治理</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>40</td>
</tr>
<tr>
<td>760103</td>
<td>859713</td>
<td>环保</td>
<td>环境治理</td>
<td>固废治理</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>23</td>
</tr>
<tr>
<td>760104</td>
<td>859714</td>
<td>环保</td>
<td>环境治理</td>
<td>综合环境治理</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>11</td>
</tr>
<tr>
<td>760200</td>
<td>801972</td>
<td>环保</td>
<td>环保设备Ⅱ</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>15</td>
</tr>
<tr>
<td>760201</td>
<td>859721</td>
<td>环保</td>
<td>环保设备Ⅱ</td>
<td>环保设备Ⅲ</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>15</td>
</tr>
<tr>
<td>770000</td>
<td>801980</td>
<td>美容护理</td>
<td></td>
<td></td>
<td>一级行业</td>
<td>1</td>
<td>2021新增</td>
<td>27</td>
</tr>
<tr>
<td>770100</td>
<td>801981</td>
<td>美容护理</td>
<td>个护用品</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>12</td>
</tr>
<tr>
<td>770101</td>
<td>859811</td>
<td>美容护理</td>
<td>个护用品</td>
<td>生活用纸</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>8</td>
</tr>
<tr>
<td>770102</td>
<td>859812</td>
<td>美容护理</td>
<td>个护用品</td>
<td>洗护用品</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>4</td>
</tr>
<tr>
<td>770200</td>
<td>801982</td>
<td>美容护理</td>
<td>化妆品</td>
<td></td>
<td>二级行业</td>
<td>1</td>
<td>2021新增</td>
<td>13</td>
</tr>
<tr>
<td>770201</td>
<td>859821</td>
<td>美容护理</td>
<td>化妆品</td>
<td>化妆品制造及其他</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>7</td>
</tr>
<tr>
<td>770202</td>
<td>859822</td>
<td>美容护理</td>
<td>化妆品</td>
<td>品牌化妆品</td>
<td>三级行业</td>
<td>1</td>
<td>2021新增</td>
<td>6</td>
</tr>
<tr>
<td>770300</td>
<td>801983</td>
<td>美容护理</td>
<td>医疗美容</td>
<td></td>
<td>二级行业</td>
<td>0</td>
<td>2021新增</td>
<td>2</td>
</tr>
<tr>
<td>770301</td>
<td>859831</td>
<td>美容护理</td>
<td>医疗美容</td>
<td>医美耗材</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>1</td>
</tr>
<tr>
<td>770302</td>
<td>859832</td>
<td>美容护理</td>
<td>医疗美容</td>
<td>医美服务</td>
<td>三级行业</td>
<td>0</td>
<td>2021新增</td>
<td>1</td>
</tr>
</tbody>
</table>
输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>index_code</td>
<td>str</td>
<td>N</td>
<td>指数代码</td>
</tr>
<tr>
<td>level</td>
<td>str</td>
<td>N</td>
<td>行业分级（L1/L2/L3）</td>
</tr>
<tr>
<td>parent_code</td>
<td>str</td>
<td>N</td>
<td>父级代码（一级为0）</td>
</tr>
<tr>
<td>src</td>
<td>str</td>
<td>N</td>
<td>指数来源（SW2014：申万2014年版本，SW2021：申万2021年版本）</td>
</tr>
</tbody>
</table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>index_code</td>
<td>str</td>
<td>Y</td>
<td>指数代码</td>
</tr>
<tr>
<td>industry_name</td>
<td>str</td>
<td>Y</td>
<td>行业名称</td>
</tr>
<tr>
<td>parent_code</td>
<td>str</td>
<td>Y</td>
<td>父级代码</td>
</tr>
<tr>
<td>level</td>
<td>str</td>
<td>Y</td>
<td>行业层级</td>
</tr>
<tr>
<td>industry_code</td>
<td>str</td>
<td>Y</td>
<td>行业代码</td>
</tr>
<tr>
<td>is_pub</td>
<td>str</td>
<td>Y</td>
<td>是否发布了指数</td>
</tr>
<tr>
<td>src</td>
<td>str</td>
<td>N</td>
<td>行业分类（SW申万）</td>
</tr>
</tbody>
</table>
接口示例

```
#获取申万一级行业列表
df = pro.index_classify(level='L1', src='SW2021')

#获取申万二级行业列表
df = pro.index_classify(level='L2', src='SW2021')

#获取申万三级级行业列表
df = pro.index_classify(level='L3', src='SW2021')

```

数据示例

```
     index_code industry_name level
0   801020.SI            采掘    L1
1   801030.SI            化工    L1
2   801040.SI            钢铁    L1
3   801050.SI          有色金属    L1
4   801710.SI          建筑材料    L1
5   801720.SI          建筑装饰    L1
6   801730.SI          电气设备    L1
7   801890.SI          机械设备    L1
8   801740.SI          国防军工    L1
9   801880.SI            汽车    L1
10  801110.SI          家用电器    L1
11  801130.SI          纺织服装    L1
12  801140.SI          轻工制造    L1
13  801200.SI          商业贸易    L1
14  801010.SI          农林牧渔    L1
15  801120.SI          食品饮料    L1
16  801210.SI          休闲服务    L1
17  801150.SI          医药生物    L1
18  801160.SI          公用事业    L1
19  801170.SI          交通运输    L1
20  801180.SI           房地产    L1
21  801080.SI            电子    L1
22  801750.SI           计算机    L1
23  801760.SI            传媒    L1
24  801770.SI            通信    L1
25  801780.SI            银行    L1
26  801790.SI          非银金融    L1
27  801230.SI            综合    L1

```

### reference/接口文档/申万行业成分(分级).md

# 申万行业成分（分级）

**文档ID**: 335
**原始链接**: https://tushare.pro/document/2?doc_id=335

---

## 申万行业成分构成(分级)

接口：index_member_all描述：按三级分类提取申万行业成分，可提供某个分类的所有成分，也可按股票代码提取所属分类，参数灵活限量：单次最大2000行，总量不限制权限：用户需2000积分可调取，积分获取方法请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>l1_code</td>
<td>str</td>
<td>N</td>
<td>一级行业代码</td>
</tr>
<tr>
<td>l2_code</td>
<td>str</td>
<td>N</td>
<td>二级行业代码</td>
</tr>
<tr>
<td>l3_code</td>
<td>str</td>
<td>N</td>
<td>三级行业代码</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>is_new</td>
<td>str</td>
<td>N</td>
<td>是否最新（默认为“Y是”）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>l1_code</td>
<td>str</td>
<td>Y</td>
<td>一级行业代码</td>
</tr>
<tr>
<td>l1_name</td>
<td>str</td>
<td>Y</td>
<td>一级行业名称</td>
</tr>
<tr>
<td>l2_code</td>
<td>str</td>
<td>Y</td>
<td>二级行业代码</td>
</tr>
<tr>
<td>l2_name</td>
<td>str</td>
<td>Y</td>
<td>二级行业名称</td>
</tr>
<tr>
<td>l3_code</td>
<td>str</td>
<td>Y</td>
<td>三级行业代码</td>
</tr>
<tr>
<td>l3_name</td>
<td>str</td>
<td>Y</td>
<td>三级行业名称</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>成分股票代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>成分股票名称</td>
</tr>
<tr>
<td>in_date</td>
<td>str</td>
<td>Y</td>
<td>纳入日期</td>
</tr>
<tr>
<td>out_date</td>
<td>str</td>
<td>Y</td>
<td>剔除日期</td>
</tr>
<tr>
<td>is_new</td>
<td>str</td>
<td>Y</td>
<td>是否最新Y是N否</td>
</tr>
</tbody></table>
接口示例

```

#获取黄金分类的成份股
df = pro.index_member_all(l3_code='850531.SI')

#获取000001.SZ所属行业
df = pro.index_member_all(ts_code='000001.SZ')

```

数据示例

```
      l1_code l1_name     l2_code       l2_name  l3_code     l3_name    ts_code       name   in_date
0   801050.SI    有色金属  801053.SI     贵金属  850531.SI      黄金  000506.SZ      *ST中润  20220729
1   801050.SI    有色金属  801053.SI     贵金属  850531.SI      黄金  001337.SZ       四川黄金  20230224
2   801050.SI    有色金属  801053.SI     贵金属  850531.SI      黄金  600988.SH       赤峰黄金  20040414
3   801050.SI    有色金属  801053.SI     贵金属  850531.SI      黄金  600489.SH       中金黄金  20030812
4   801050.SI    有色金属  801053.SI     贵金属  850531.SI      黄金  600547.SH       山东黄金  20030826
5   801050.SI    有色金属  801053.SI     贵金属  850531.SI      黄金  002155.SZ       湖南黄金  20070815
6   801050.SI    有色金属  801053.SI     贵金属  850531.SI      黄金  002237.SZ       恒邦股份  20080428
7   801050.SI    有色金属  801053.SI     贵金属  850531.SI      黄金  601069.SH       西部黄金  20150115
8   801050.SI    有色金属  801053.SI     贵金属  850531.SI      黄金  000975.SZ       银泰黄金  20190724
9   801050.SI    有色金属  801053.SI     贵金属  850531.SI      黄金  300139.SZ       晓程科技  20220729
10  801050.SI    有色金属  801053.SI     贵金属  850531.SI      黄金  600687.SH   退市刚泰(退市)  20130701
11  801050.SI    有色金属  801053.SI     贵金属  850531.SI      黄金  600807.SH       济南高新  20220729
12  801050.SI    有色金属  801053.SI     贵金属  850531.SI      黄金  600311.SH  *ST荣华(退市)  20140102

```

### reference/接口文档/申万行业指数日行情.md

# 申万行业指数日行情

**文档ID**: 327
**原始链接**: https://tushare.pro/document/2?doc_id=327

---

## 申万行业日线行情

接口：sw_daily描述：获取申万行业日线行情（默认是申万2021版行情）限量：单次最大4000行数据，可通过指数代码和日期参数循环提取，5000积分可调取

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>行业代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>指数代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>指数名称</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘点位</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低点位</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高点位</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘点位</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>Y</td>
<td>涨跌点位</td>
</tr>
<tr>
<td>pct_change</td>
<td>float</td>
<td>Y</td>
<td>涨跌幅</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>成交量（万股）</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交额（万元）</td>
</tr>
<tr>
<td>pe</td>
<td>float</td>
<td>Y</td>
<td>市盈率</td>
</tr>
<tr>
<td>pb</td>
<td>float</td>
<td>Y</td>
<td>市净率</td>
</tr>
<tr>
<td>float_mv</td>
<td>float</td>
<td>Y</td>
<td>流通市值（万元）</td>
</tr>
<tr>
<td>total_mv</td>
<td>float</td>
<td>Y</td>
<td>总市值（万元）</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api('your token')

#获取20230705当日所有申万行业指数的ts_code,name,open,close,vol,pe,pb数据
df = pro.sw_daily(trade_date='20230705', fields='ts_code,name,open,close,vol,pe,pb')

```

数据示例

```
        ts_code      name      open     close         vol      pe    pb
0    801001.SI      申万50   2972.86   2946.53   275984.00   13.99  1.91
1    801002.SI      申万中小   6963.37   6896.69  1540720.00   21.19  2.47
2    801003.SI      申万Ａ指   3793.91   3769.63  6294567.00   16.56  1.78
3    801005.SI      申万创业   2841.32   2815.48  1220719.00   35.90  3.72
4    801010.SI      农林牧渔   2986.75   2946.60    83532.00   28.32  2.66
..         ...       ...       ...       ...         ...     ...   ...
434  859811.SI      生活用纸   1438.09   1418.16     2542.00   23.25  2.32
435  859821.SI  化妆品制造及其他   2674.85   2674.57     2069.00   40.63  2.33
436  859822.SI     品牌化妆品  12094.45  11877.03     2809.00   44.55  5.52
437  859852.SI      培训教育    780.30    770.10    20889.00  106.12  5.73
438  859951.SI     电视广播Ⅲ   1121.00   1122.06    24413.00   51.46  1.05

```

### reference/接口文档/电影周度票房.md

# 电影周度票房

**文档ID**: 114
**原始链接**: https://tushare.pro/document/2?doc_id=114

---

## 电影周度票房

接口：bo_weekly描述：获取周度票房数据数据更新：本周更新上一周数据数据历史： 数据从2008年第一周开始，超过10年历史数据。数据权限：用户需要至少500积分才可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>Y</td>
<td>日期（每周一日期，格式YYYYMMDD）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>Y</td>
<td>日期</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>影片名称</td>
</tr>
<tr>
<td>avg_price</td>
<td>float</td>
<td>Y</td>
<td>平均票价</td>
</tr>
<tr>
<td>week_amount</td>
<td>float</td>
<td>Y</td>
<td>当周票房（万）</td>
</tr>
<tr>
<td>total</td>
<td>float</td>
<td>Y</td>
<td>累计票房（万）</td>
</tr>
<tr>
<td>list_day</td>
<td>int</td>
<td>Y</td>
<td>上映天数</td>
</tr>
<tr>
<td>p_pc</td>
<td>int</td>
<td>Y</td>
<td>场均人次</td>
</tr>
<tr>
<td>wom_index</td>
<td>float</td>
<td>Y</td>
<td>口碑指数</td>
</tr>
<tr>
<td>up_ratio</td>
<td>float</td>
<td>Y</td>
<td>环比变化 （%）</td>
</tr>
<tr>
<td>rank</td>
<td>int</td>
<td>Y</td>
<td>排名</td>
</tr>
</tbody></table>
接口使用

```
pro = ts.pro_api()
#或者
#pro = ts.pro_api('your token')

df = pro.bo_weekly(date='20181008')
```

数据示例

```
    date      name  avg_price  week_amount    total  list_day  p_pc  \
0  20181008  无双       36.0      25640.0  93705.0        15    12   
1  20181008  影       36.0      10277.0  55406.0        15     8   
2  20181008  找到你       32.0       9318.0  15234.0        10    11   
3  20181008  李茶的姑妈       35.0       5823.0  57263.0        15     6   
4  20181008  胖子行动队       34.0       3875.0  23683.0        15     7   
5  20181008  嗝嗝老师       30.0       2917.0   2941.0         3    10   
6  20181008  悲伤逆流成河       34.0       2475.0  33532.0        24     7   
7  20181008  超能泰坦       30.0       1202.0   1202.0         3     4   
8  20181008  阿凡提之奇缘历险       34.0        675.0   7251.0        14     5   
```

### reference/接口文档/电影日度票房.md

# 电影日度票房

**文档ID**: 115
**原始链接**: https://tushare.pro/document/2?doc_id=115

---

## 电影日度票房

接口：bo_daily描述：获取电影日度票房数据更新：当日更新上一日数据数据历史： 数据从2018年9月开始，更多历史数据正在补充数据权限：用户需要至少500积分才可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>Y</td>
<td>日期 （格式YYYYMMDD）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>Y</td>
<td>日期</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>影片名称</td>
</tr>
<tr>
<td>avg_price</td>
<td>float</td>
<td>Y</td>
<td>平均票价</td>
</tr>
<tr>
<td>day_amount</td>
<td>float</td>
<td>Y</td>
<td>当日票房（万）</td>
</tr>
<tr>
<td>total</td>
<td>float</td>
<td>Y</td>
<td>累计票房（万）</td>
</tr>
<tr>
<td>list_day</td>
<td>int</td>
<td>Y</td>
<td>上映天数</td>
</tr>
<tr>
<td>p_pc</td>
<td>int</td>
<td>Y</td>
<td>场均人次</td>
</tr>
<tr>
<td>wom_index</td>
<td>float</td>
<td>Y</td>
<td>口碑指数</td>
</tr>
<tr>
<td>up_ratio</td>
<td>float</td>
<td>Y</td>
<td>环比变化 （%）</td>
</tr>
<tr>
<td>rank</td>
<td>int</td>
<td>Y</td>
<td>排名</td>
</tr>
</tbody></table>
接口使用

```
pro = ts.pro_api()
#或者
#pro = ts.pro_api('your token')

df = pro.bo_daily(date='20181014')
```

数据示例

```
    date      name  avg_price  day_amount    total  list_day  p_pc  \
0  20181014   无双       37.0      4720.0  93611.0        15    16   
1  20181014   找到你       32.0      1893.0  15196.0        10    14   
2  20181014   影       36.0      1763.0  55370.0        15    11   
3  20181014   嗝嗝老师       30.0      1173.0   2912.0         3    13   
4  20181014   李茶的姑妈       35.0       864.0  57241.0        15     9   
5  20181014   胖子行动队       34.0       597.0  23671.0        15    10   
6  20181014    悲伤逆流成河       33.0       426.0  33522.0        24     9   
7  20181014   阿凡提之奇缘历险       34.0       280.0   7245.0        14    10   
8  20181014   玛雅蜜蜂历险记       31.0       277.0    579.0         3     8   
9  20181014   超能泰坦       31.0       189.0   1197.0         3     2   
```

### reference/接口文档/电影月度票房.md

# 电影月度票房

**文档ID**: 113
**原始链接**: https://tushare.pro/document/2?doc_id=113

---

## 电影月度票房

接口：bo_monthly描述：获取电影月度票房数据数据更新：本月更新上一月数据数据历史： 数据从2008年1月1日开始，超过10年历史数据。数据权限：用户需要至少500积分才可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>Y</td>
<td>日期（每月1号，格式YYYYMMDD）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>Y</td>
<td>日期</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>影片名称</td>
</tr>
<tr>
<td>list_date</td>
<td>str</td>
<td>Y</td>
<td>上映日期</td>
</tr>
<tr>
<td>avg_price</td>
<td>float</td>
<td>Y</td>
<td>平均票价</td>
</tr>
<tr>
<td>month_amount</td>
<td>float</td>
<td>Y</td>
<td>当月票房（万）</td>
</tr>
<tr>
<td>list_day</td>
<td>int</td>
<td>Y</td>
<td>月内天数</td>
</tr>
<tr>
<td>p_pc</td>
<td>int</td>
<td>Y</td>
<td>场均人次</td>
</tr>
<tr>
<td>wom_index</td>
<td>float</td>
<td>Y</td>
<td>口碑指数</td>
</tr>
<tr>
<td>m_ratio</td>
<td>float</td>
<td>Y</td>
<td>月度占比（%）</td>
</tr>
<tr>
<td>rank</td>
<td>int</td>
<td>Y</td>
<td>排名</td>
</tr>
</tbody></table>
接口使用

```
pro = ts.pro_api()
#或者
#pro = ts.pro_api('your token')

df = pro.bo_monthly(date='20180901')
```

数据示例

```
                date       name   list_date  avg_price  month_amount  list_day  p_pc  \
0   20180901  碟中谍6：全面瓦解  2018-08-31       37.0      104316.0        30    14   
1   20180901  反贪风暴3          2018-09-14       36.0       40473.0        17    11   
2   20180901  黄金兄弟           2018-09-21       35.0       23242.0        10    14   
3   20180901  蚁人2：黄蜂女现身  2018-08-24       35.0       14641.0        30     8   
4   20180901  悲伤逆流成河       2018-09-21       34.0       14054.0        10    14   
5   20180901  阿尔法：狼伴归途   2018-09-07       34.0       11298.0        24     7   
6   20180901  江湖儿女           2018-09-21       34.0        5373.0        10     8   
7   20180901  快把我哥带走       2018-08-17       32.0        5365.0        30     7   
8   20180901  镰仓物语           2018-09-14       32.0        4509.0        17     6   
9   20180901  大闹西游           2018-09-22       34.0        3419.0         9    10   
```

### reference/接口文档/短期国债利率.md

# 短期国债利率

**文档ID**: 221
**原始链接**: https://tushare.pro/document/2?doc_id=221

---

## 短期国债利率

接口：us_tbr描述：获取美国短期国债利率数据限量：单次最大可获取2000行数据，可循环获取权限：用户积累120积分可以使用，积分越高频次越高。具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>N</td>
<td>日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期(YYYYMMDD格式)</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>fields</td>
<td>str</td>
<td>N</td>
<td>指定输出字段(e.g. fields='w4_bd,w52_ce')</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>Y</td>
<td>日期</td>
</tr>
<tr>
<td>w4_bd</td>
<td>float</td>
<td>Y</td>
<td>4周银行折现收益率</td>
</tr>
<tr>
<td>w4_ce</td>
<td>float</td>
<td>Y</td>
<td>4周票面利率</td>
</tr>
<tr>
<td>w8_bd</td>
<td>float</td>
<td>Y</td>
<td>8周银行折现收益率</td>
</tr>
<tr>
<td>w8_ce</td>
<td>float</td>
<td>Y</td>
<td>8周票面利率</td>
</tr>
<tr>
<td>w13_bd</td>
<td>float</td>
<td>Y</td>
<td>13周银行折现收益率</td>
</tr>
<tr>
<td>w13_ce</td>
<td>float</td>
<td>Y</td>
<td>13周票面利率</td>
</tr>
<tr>
<td>w17_bd</td>
<td>float</td>
<td>Y</td>
<td>17周银行折现收益率（数据从20221019开始）</td>
</tr>
<tr>
<td>w17_ce</td>
<td>float</td>
<td>Y</td>
<td>17周票面利率（数据从20221019开始）</td>
</tr>
<tr>
<td>w26_bd</td>
<td>float</td>
<td>Y</td>
<td>26周银行折现收益率</td>
</tr>
<tr>
<td>w26_ce</td>
<td>float</td>
<td>Y</td>
<td>26周票面利率</td>
</tr>
<tr>
<td>w52_bd</td>
<td>float</td>
<td>Y</td>
<td>52周银行折现收益率</td>
</tr>
<tr>
<td>w52_ce</td>
<td>float</td>
<td>Y</td>
<td>52周票面利率</td>
</tr>
</tbody></table>
接口调用

```

pro = ts.pro_api()

df = pro.us_tbr(start_date='20180101', end_date='20200327')


#获取指定字段数据
df = pro.us_tbr(start_date='20180101', end_date='20200327', fields='w4_bd,w52_ce')

```

数据样例

```
          date  w4_bd  w4_ce  w8_bd  w8_ce w13_bd w13_ce w26_bd w26_ce w52_bd w52_ce
0     20200327   0.01   0.01   0.03   0.03   0.03   0.03   0.02   0.02   0.11   0.11
1     20200326   0.01   0.01   0.01   0.01  -0.05  -0.05   0.04   0.04   0.13   0.13
2     20200325  -0.04  -0.04  -0.03  -0.03  -0.04  -0.04   0.07   0.07   0.19   0.19
3     20200324   0.01   0.01   0.01   0.01   0.01   0.01   0.09   0.09   0.25   0.25
4     20200323   0.01   0.01   0.04   0.04   0.02   0.02   0.08   0.08   0.16   0.16
...        ...    ...    ...    ...    ...    ...    ...    ...    ...    ...    ...
1995  20120405   0.07   0.07   None   None   0.08   0.08   0.14   0.14   0.19   0.19
1996  20120404   0.08   0.08   None   None   0.08   0.08   0.14   0.14   0.19   0.19
1997  20120403   0.07   0.07   None   None   0.08   0.08   0.15   0.15   0.20   0.20
1998  20120402   0.05   0.05   None   None   0.08   0.08   0.14   0.14   0.17   0.17
1999  20120330   0.05   0.05   None   None   0.07   0.07   0.15   0.15   0.18   0.18

```

### reference/接口文档/社区捐助.md

# 社区捐助

**文档ID**: 244
**原始链接**: https://tushare.pro/document/2?doc_id=244

---

尊敬的Tushare社区用户，

感谢您长期以来对Tushare社区的信任与支持。自2014年底至今，Tushare已免费运行超过十年，期间我们投入了大量时间和精力，这远超常人的想象。然而，每年不断攀升的服务器和带宽成本已成为我们难以承受的压力。

特别是自Pro版上线以来，数据采集和处理的需求日益增加，用户请求也在持续增长，这些都给我们的服务器和带宽扩容带来了巨大挑战。为了确保社区能够持续健康发展，并不断提升数据服务的流畅性，我们恳请您理解并体谅我们在维护高质量数据过程中所付出的努力与决心。

您的关爱和支持是我们前进的动力源泉。我们将铭记这份信任，并将其转化为更加坚定的力量，继续秉持“数据信仰”，为用户提供更加优质、可靠的服务。

再次感谢您的支持与理解！

由于之前手动操作积分的方式效率低下，在广大用户朋友的建议下，我们开发了捐助支付后自动完成积分入账的功能模块，请登录【社区捐助】完成捐助，积分权限可自动入账。

### reference/接口文档/社融增量(月度).md

# 社融增量（月度）

**文档ID**: 310
**原始链接**: https://tushare.pro/document/2?doc_id=310

---

## 社融数据（月度）

接口：sf_month描述：获取月度社会融资数据限量：单次最大2000条数据，可循环提取积分：需2000积分

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>m</td>
<td>str</td>
<td>N</td>
<td>月份（YYYYMM，下同），支持多个月份同时输入，逗号分隔</td>
</tr>
<tr>
<td>start_m</td>
<td>str</td>
<td>N</td>
<td>开始月份</td>
</tr>
<tr>
<td>end_m</td>
<td>str</td>
<td>N</td>
<td>结束月份</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>month</td>
<td>str</td>
<td>Y</td>
<td>月度</td>
</tr>
<tr>
<td>inc_month</td>
<td>float</td>
<td>Y</td>
<td>社融增量当月值（亿元）</td>
</tr>
<tr>
<td>inc_cumval</td>
<td>float</td>
<td>Y</td>
<td>社融增量累计值（亿元）</td>
</tr>
<tr>
<td>stk_endval</td>
<td>float</td>
<td>Y</td>
<td>社融存量期末值（万亿元）</td>
</tr>
</tbody></table>
接口调用

```

pro = ts.pro_api()

df = pro.sf_month(start_m='201901', end_m='202307')


```

数据样例

```
     month inc_month inc_cumval stk_endval
0   202307   5282.00  220800.00     365.77
1   202306  42241.00  215487.00     365.45
2   202305  15555.00  173246.00     361.42
3   202304  12253.00  157691.00     359.95
4   202303  53862.00  145438.00     359.02
5   202302  31623.00   91576.00     353.97
6   202301  59953.00   59953.00     350.93
7   202212  13058.00  320099.00     344.21
8   202211  19837.00  307041.00     343.19
9   202210   9134.00  287204.00     341.42
10  202209  35411.00  278070.00     340.65
11  202208  24712.00  242659.00     337.22
12  202207   7785.00  217947.00     334.90
13  202206  51926.00  210162.00     334.28
14  202205  28415.00  158236.00     329.20
15  202204   9327.00  129821.00     326.47
16  202203  46565.00  120494.00     325.63
17  202202  12170.00   73929.00     321.12
18  202201  61759.00   61759.00     320.03
19  202112  23580.00  313408.00     314.12
20  202111  25983.00  289828.00     311.90
21  202110  16176.00  263845.00     309.45
22  202109  29026.00  247669.00     308.05
23  202108  29893.00  218643.00     305.29
24  202107  10752.00  188750.00     302.47

```

### reference/接口文档/神奇九转指标.md

# 神奇九转指标

**文档ID**: 364
**原始链接**: https://tushare.pro/document/2?doc_id=364

---

## 神奇九转指标

接口：stk_nineturn（由于涉及分钟数据每天21点更新）描述：神奇九转（又称“九转序列”）是一种基于技术分析的股票趋势反转指标，其思想来源于技术分析大师汤姆·迪马克（Tom DeMark）的TD序列。该指标的核心功能是通过识别股价在上涨或下跌过程中连续9天的特定走势，来判断股价的潜在反转点，从而帮助投资者提高抄底和逃顶的成功率，日线级别配合60min的九转效果更好，数据从20230101开始。限量：单次提取最大返回10000行数据，可通过股票代码和日期循环获取全部数据权限：达到6000积分可以调用

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期 （格式：YYYY-MM-DD HH:MM:SS)</td>
</tr>
<tr>
<td>freq</td>
<td>str</td>
<td>N</td>
<td>频率(日daily)</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始时间</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束时间</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>datetime</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>freq</td>
<td>str</td>
<td>Y</td>
<td>频率(日daily)</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低价</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘价</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>成交量</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交额</td>
</tr>
<tr>
<td>up_count</td>
<td>float</td>
<td>Y</td>
<td>上九转计数</td>
</tr>
<tr>
<td>down_count</td>
<td>float</td>
<td>Y</td>
<td>下九转计数</td>
</tr>
<tr>
<td>nine_up_turn</td>
<td>str</td>
<td>Y</td>
<td>是否上九转)+9表示上九转</td>
</tr>
<tr>
<td>nine_down_turn</td>
<td>str</td>
<td>Y</td>
<td>是否下九转-9表示下九转</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

df=pro.stk_nineturn(ts_code='000001.SZ',freq='daily',fields='ts_code,trade_date,freq,up_count,down_count,nine_up_turn,nine_down_turn')

```

数据样例

```
    ts_code           trade_date     freq  up_count  down_count nine_up_turn nine_down_turn
0    000001.SZ  2025-01-17 00:00:00  daily       3.0         0.0         None           None
1    000001.SZ  2025-01-16 00:00:00  daily       2.0         0.0         None           None
2    000001.SZ  2025-01-15 00:00:00  daily       1.0         0.0         None           None
3    000001.SZ  2025-01-14 00:00:00  daily       0.0         3.0         None           None
4    000001.SZ  2025-01-13 00:00:00  daily       0.0         2.0         None           None
..         ...                  ...    ...       ...         ...          ...            ...
491  000001.SZ  2023-01-09 00:00:00  daily       1.0         0.0         None           None
492  000001.SZ  2023-01-06 00:00:00  daily       0.0         0.0         None           None
493  000001.SZ  2023-01-05 00:00:00  daily       0.0         0.0         None           None
494  000001.SZ  2023-01-04 00:00:00  daily       0.0         0.0         None           None
495  000001.SZ  2023-01-03 00:00:00  daily       0.0         0.0         None           None

```

### reference/接口文档/管理层薪酬和持股.md

# 管理层薪酬和持股

**文档ID**: 194
**原始链接**: https://tushare.pro/document/2?doc_id=194

---

## 管理层薪酬和持股

接口：stk_rewards描述：获取上市公司管理层薪酬和持股积分：用户需要2000积分才可以调取，5000积分以上频次相对较高，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS股票代码，支持单个或多个代码输入</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>报告期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS股票代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>Y</td>
<td>公告日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>Y</td>
<td>截止日期</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>姓名</td>
</tr>
<tr>
<td>title</td>
<td>str</td>
<td>Y</td>
<td>职务</td>
</tr>
<tr>
<td>reward</td>
<td>float</td>
<td>Y</td>
<td>报酬</td>
</tr>
<tr>
<td>hold_vol</td>
<td>float</td>
<td>Y</td>
<td>持股数</td>
</tr>
</tbody></table>
接口用例

```

pro = ts.pro_api()

#获取单个公司高管全部数据
df = pro.stk_rewards(ts_code='000001.SZ')

#获取多个公司高管全部数据
df = pro.stk_rewards(ts_code='000001.SZ,600000.SH')

```

数据样例

```
     ts_code    ann_date  end_date      name     title     reward  hold_vol
0    000001.SZ  20190808  20190630  谢永林       董事长        NaN       0.0
1    000001.SZ  20190808  20190630  胡跃飞     董事,行长        NaN    4104.0
2    000001.SZ  20190808  20190630  陈心颖        董事        NaN       0.0
3    000001.SZ  20190808  20190630   姚波        董事        NaN       0.0
4    000001.SZ  20190808  20190630  叶素兰        董事        NaN       0.0
5    000001.SZ  20190808  20190630  韩小京      独立董事        NaN       0.0
6    000001.SZ  20190808  20190630  蔡方方        董事        NaN       0.0
7    000001.SZ  20190808  20190630   郭建        董事        NaN       0.0
8    000001.SZ  20190808  20190630  郭世邦    董事,副行长        NaN       0.0
9    000001.SZ  20190808  20190630  王春汉      独立董事        NaN       0.0
10   000001.SZ  20190808  20190630  王松奇      独立董事        NaN       0.0
11   000001.SZ  20190808  20190630  郭田勇      独立董事        NaN       0.0
12   000001.SZ  20190808  20190630  杨如生      独立董事        NaN       0.0
13   000001.SZ  20190808  20190630   邱伟  监事长,职工监事        NaN       0.0
14   000001.SZ  20190808  20190630  车国宝      股东监事        NaN       0.0
15   000001.SZ  20190808  20190630  周建国      外部监事        NaN       0.0
16   000001.SZ  20190808  20190630  骆向东      外部监事        NaN       0.0
17   000001.SZ  20190808  20190630  储一昀      外部监事        NaN       0.0
18   000001.SZ  20190808  20190630  孙永桢      职工监事        NaN       0.0
```

### reference/接口文档/美股交易日历.md

# 美股交易日历

**文档ID**: 253
**原始链接**: https://tushare.pro/document/2?doc_id=253

---

## 美股交易日历

接口：us_tradecal描述：获取美股交易日历信息限量：单次最大6000，可根据日期阶段获取

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
<th>示例</th>
</tr>
</thead>
<tbody><tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
<td>20200101</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
<td>20200701</td>
</tr>
<tr>
<td>is_open</td>
<td>str</td>
<td>N</td>
<td>是否交易</td>
<td>0：休市 、1：交易</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>cal_date</td>
<td>str</td>
<td>Y</td>
<td>日历日期</td>
</tr>
<tr>
<td>is_open</td>
<td>int</td>
<td>Y</td>
<td>是否交易 '0'休市 '1'交易</td>
</tr>
<tr>
<td>pretrade_date</td>
<td>str</td>
<td>Y</td>
<td>上一个交易日</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

df = pro.us_tradecal(start_date='20200101', end_date='20200701')


```

数据示例

```
     cal_date  is_open pretrade_date
0    20200701        1      20200630
1    20200630        1      20200629
2    20200629        1      20200626
3    20200628        0      20200625
4    20200627        0      20200625
..        ...      ...           ...
178  20200105        0      20200102
179  20200104        0      20200102
180  20200103        1      20200102
181  20200102        1      20191231
182  20200101        0      20191230
```

### reference/接口文档/美股利润表.md

# 美股利润表

**文档ID**: 394
**原始链接**: https://tushare.pro/document/2?doc_id=394

---

## 美股利润表

接口：us_income，可以通过数据工具调试和查看数据。描述：获取美股上市公司财务利润表数据（目前只覆盖主要美股和中概股）权限：需单独开权限或有15000积分，具体权限信息请参考权限列表提示：当前接口按单只股票获取其历史数据，单次请求最大返回10000行数据，可循环提取

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>period</td>
<td>str</td>
<td>N</td>
<td>报告期（格式：YYYYMMDD，每个季度最后一天的日期，如20241231)</td>
</tr>
<tr>
<td>ind_name</td>
<td>str</td>
<td>N</td>
<td>指标名(如：新增借款）</td>
</tr>
<tr>
<td>report_type</td>
<td>str</td>
<td>N</td>
<td>报告期类型(Q1一季报Q2半年报Q3三季报Q4年报)</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>报告期开始时间（格式：YYYYMMDD）</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>报告结束始时间（格式：YYYYMMDD）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>Y</td>
<td>报告期</td>
</tr>
<tr>
<td>ind_type</td>
<td>str</td>
<td>Y</td>
<td>报告期类型(Q1一季报Q2半年报Q3三季报Q4年报)</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>ind_name</td>
<td>str</td>
<td>Y</td>
<td>财务科目名称</td>
</tr>
<tr>
<td>ind_value</td>
<td>float</td>
<td>Y</td>
<td>财务科目值</td>
</tr>
<tr>
<td>report_type</td>
<td>str</td>
<td>Y</td>
<td>报告类型</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

#获取美股英伟达NVDA股票的2024年度利润表数据
df = pro.us_income(ts_code='NVDA', period='20241231')

#获取美股英伟达NVDA股票利润表历年营业额数据
df = pro.us_income(ts_code='NVDA', ind_name='营业额')

```

数据样例

```
         ts_code  end_date ind_type name       ind_name     ind_value report_type
0       NVDA  20250427       Q1  英伟达          非运算项目  2.271500e+10         单季报
1       NVDA  20250427       Q1  英伟达         全面收益总额  1.893300e+10         单季报
2       NVDA  20250427       Q1  英伟达      其他全面收益合计项  1.580000e+08         单季报
3       NVDA  20250427       Q1  英伟达     其他全面收益其他项目  1.580000e+08         单季报
4       NVDA  20250427       Q1  英伟达  本公司拥有人占全面收益总额  1.893300e+10         单季报
...      ...       ...      ...  ...            ...           ...         ...
1929    NVDA  20050501       Q1  英伟达           营销费用  4.805800e+07         单季报
1930    NVDA  20050501       Q1  英伟达           研发费用  8.591300e+07         单季报
1931    NVDA  20050501       Q1  英伟达             毛利  2.101530e+08         单季报
1932    NVDA  20050501       Q1  英伟达           营业成本  3.736930e+08         单季报
1933    NVDA  20050501       Q1  英伟达           营业收入  5.838460e+08         单季报

```

### reference/接口文档/美股基础信息.md

# 美股基础信息

**文档ID**: 252
**原始链接**: https://tushare.pro/document/2?doc_id=252

---

## 美股列表

接口：us_basic描述：获取美股列表信息限量：单次最大6000，可分页提取积分：120积分可以试用，5000积分有正式权限

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
<th>示例</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
<td>AAPL（苹果）</td>
</tr>
<tr>
<td>classify</td>
<td>str</td>
<td>N</td>
<td>股票分类</td>
<td>ADR/GDR/EQ</td>
</tr>
<tr>
<td>offset</td>
<td>str</td>
<td>N</td>
<td>开始行数</td>
<td>1：第一行</td>
</tr>
<tr>
<td>limit</td>
<td>str</td>
<td>N</td>
<td>每页最大行数</td>
<td>500：每页500行</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>美股代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>中文名称</td>
</tr>
<tr>
<td>enname</td>
<td>str</td>
<td>N</td>
<td>英文名称</td>
</tr>
<tr>
<td>classify</td>
<td>str</td>
<td>Y</td>
<td>分类ADR/GDR/EQ</td>
</tr>
<tr>
<td>list_date</td>
<td>str</td>
<td>Y</td>
<td>上市日期</td>
</tr>
<tr>
<td>delist_date</td>
<td>str</td>
<td>Y</td>
<td>退市日期</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

#获取默认美国股票基础信息，单次6000行
df = pro.us_basic()


```

数据示例

```
     ts_code  name classify list_date delist_date
0       ONCY  None      EQT  20011005        None
1       SCCO  None      EQT  19950124        None
2      KAOCF  None      EQT  19740319        None
3      BOIRF  None      EQT  19880628        None
4      SDXOF  None      EQT  19830304        None
...      ...   ...      ...       ...         ...
5995   ESESQ  None      EQT  20031014        None
5996    TRKX  None      EQT  20000718        None
5997   ELAMF  None      EQT  19960320        None
5998    CZNB  None      EQT  20120724        None
5999   CRRSQ  None      EQT  20010619        None
```

### reference/接口文档/美股复权因子.md

# 美股复权因子

**文档ID**: 402
**原始链接**: https://tushare.pro/document/2?doc_id=402

---

## 美股复权因子

接口：us_adjfactor描述：获取美股每日复权因子数据，在每天美股收盘后滚动刷新限量：单次最大15000行数据，可以根据日期循环权限：本接口是在开通美股日线权限后自动获取权限，权限请参考权限说明文档

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（格式：YYYYMMDD，下同）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>Y</td>
<td>交易所</td>
</tr>
<tr>
<td>cum_adjfactor</td>
<td>float</td>
<td>Y</td>
<td>累计复权因子</td>
</tr>
<tr>
<td>close_price</td>
<td>float</td>
<td>Y</td>
<td>收盘价</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

#获取美股单一股票复权因子
df = pro.us_adjfactor(ts_code='AAPL', start_date='20240101', end_date='20251022')

#获取美股某一日全部股票的复权因子
df = pro.us_adjfactor(trade_date='20251031')

```

数据示例

```
      ts_code trade_date exchange cum_adjfactor close_price
0       TAGOF   20251031      OTC      1.000000        None
1        BABA   20251031      NYS      1.000000  170.430000
2         CZR   20251031      NAS      1.000000   20.100000
3        DEEP   20251031      ARC      1.000000   35.025100
4        AVAL   20251031      NYS      1.000000    4.220000
...       ...        ...      ...           ...         ...
14995   MRETF   20251031      OTC      1.000000    7.150000
14996     CHI   20251031      NAS      1.000000   11.390000
14997    TBHC   20251031      NAS      1.000000    1.510000
14998   MQMIF   20251031      OTC      1.000000    0.127600
14999     TAC   20251031      NYS      1.000000   17.670000

```

### reference/接口文档/美股复权行情.md

# 美股复权行情

**文档ID**: 338
**原始链接**: https://tushare.pro/document/2?doc_id=338

---

## 美股复权行情

接口：us_daily_adj，可以通过数据工具调试和查看数据。描述：获取美股复权行情，支持美股全市场股票，提供股本、市值、复权因子和成交信息等多个数据指标限量：单次最大可以提取8000条数据，可循环获取全部，支持分页提取要求：120积分可以试用查看数据，开通正式权限请参考权限说明文档

注：美股复权逻辑是：价格 * 复权因子 = 复权价格，比如close * adj_factor = 前复权收盘价。复权因子历史数据可能除权等被刷新，请注意动态更新。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码（e.g. AAPL）</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（YYYYMMDD）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期（YYYYMMDD）</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期（YYYYMMDD）</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>N</td>
<td>交易所（NAS/NYS/OTC)</td>
</tr>
<tr>
<td>offset</td>
<td>int</td>
<td>N</td>
<td>开始行数</td>
</tr>
<tr>
<td>limit</td>
<td>int</td>
<td>N</td>
<td>每页行数行数</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘价</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低价</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>昨收价</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>Y</td>
<td>涨跌额</td>
</tr>
<tr>
<td>pct_change</td>
<td>float</td>
<td>Y</td>
<td>涨跌幅</td>
</tr>
<tr>
<td>vol</td>
<td>int</td>
<td>Y</td>
<td>成交量</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交额</td>
</tr>
<tr>
<td>vwap</td>
<td>float</td>
<td>Y</td>
<td>平均价</td>
</tr>
<tr>
<td>adj_factor</td>
<td>float</td>
<td>Y</td>
<td>复权因子</td>
</tr>
<tr>
<td>turnover_ratio</td>
<td>float</td>
<td>Y</td>
<td>换手率</td>
</tr>
<tr>
<td>free_share</td>
<td>int</td>
<td>Y</td>
<td>流通股本</td>
</tr>
<tr>
<td>total_share</td>
<td>int</td>
<td>Y</td>
<td>总股本</td>
</tr>
<tr>
<td>free_mv</td>
<td>float</td>
<td>Y</td>
<td>流通市值</td>
</tr>
<tr>
<td>total_mv</td>
<td>float</td>
<td>Y</td>
<td>总市值</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>Y</td>
<td>交易所代码</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

#获取单一股票行情
df = pro.us_daily_adj(ts_code='AAPL', start_date='20240101', end_date='20240722')

#获取某一日某个交易所的全部股票
df = pro.us_daily_adj(trade_date='20240722', exhange='NAS')

```

数据示例

```
    ts_code trade_date   close pre_close pct_change       vol            amount    vwap adj_factor turnover_ratio
0      AAPL   20240722  223.96    224.31       0.00  48201836  10846348215.6184  225.02     1.0000           0.31
1      AAPL   20240719  224.31    224.18       0.00  49151454  11046273687.7475  224.74     1.0000           0.32
2      AAPL   20240718  224.18    228.88      -0.02  66034563  14869485263.3655  225.18     1.0000           0.43
3      AAPL   20240717  228.88    234.82      -0.03  57345883  13120715665.5056  228.80     1.0000           0.37
4      AAPL   20240716  234.82    234.40       0.00  43234278  10128420808.7874  234.27     1.0000           0.28
..      ...        ...     ...       ...        ...       ...               ...     ...        ...            ...
134    AAPL   20240108  185.07    180.70       0.02  59144469  10903064025.6147  183.86     0.9974           0.38
135    AAPL   20240105  180.70    181.43       0.00  62379661  11321622148.8560  181.02     0.9974           0.40
136    AAPL   20240104  181.43    183.77      -0.01  71983563  13102384071.8889  181.54     0.9974           0.47
137    AAPL   20240103  183.77    185.15      -0.01  58414461  10767233840.9328  183.84     0.9974           0.38
138    AAPL   20240102  185.15    192.02      -0.04  82488688  15330365936.2928  185.36     0.9974           0.53

```

### reference/接口文档/美股日线行情.md

# 美股日线行情

**文档ID**: 254
**原始链接**: https://tushare.pro/document/2?doc_id=254

---

## 美股行情

接口：us_daily描述：获取美股行情（未复权），包括全部股票全历史行情，以及重要的市场和估值指标限量：单次最大6000行数据，可根据日期参数循环提取，开通正式权限后也可支持分页提取全部历史要求：120积分可以试用查看数据，开通正式权限请参考权限说明文档。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码（e.g. AAPL）</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（YYYYMMDD）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期（YYYYMMDD）</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期（YYYYMMDD）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘价</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低价</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>昨收价</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>N</td>
<td>涨跌额</td>
</tr>
<tr>
<td>pct_change</td>
<td>float</td>
<td>Y</td>
<td>涨跌幅</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>成交量</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交额</td>
</tr>
<tr>
<td>vwap</td>
<td>float</td>
<td>Y</td>
<td>平均价</td>
</tr>
<tr>
<td>turnover_ratio</td>
<td>float</td>
<td>N</td>
<td>换手率</td>
</tr>
<tr>
<td>total_mv</td>
<td>float</td>
<td>N</td>
<td>总市值</td>
</tr>
<tr>
<td>pe</td>
<td>float</td>
<td>N</td>
<td>PE</td>
</tr>
<tr>
<td>pb</td>
<td>float</td>
<td>N</td>
<td>PB</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

#获取单一股票行情
df = pro.us_daily(ts_code='AAPL', start_date='20190101', end_date='20190904')

#获取某一日所有股票
df = pro.us_daily(trade_date='20190904')

```

数据示例

```
    ts_code trade_date   close    open    high     low pre_close pct_change       vol              amount    vwap
0      AAPL   20190904  209.19  208.39  209.48  207.32    205.70       1.70  19216821   4008342529.970000  208.59
1      AAPL   20190903  205.70  206.43  206.98  204.22    208.74      -1.46  20059575   4120106317.760000  205.39
2      AAPL   20190830  208.74  210.16  210.45  207.20    209.01      -0.13  21162563   4410472824.780000  208.41
3      AAPL   20190829  209.01  208.50  209.32  206.66    205.53       1.69  21007653   4380322743.230000  208.51
4      AAPL   20190828  205.53  204.10  205.72  203.32    204.16       0.67  15957633   3269889907.950000  204.91
..      ...        ...     ...     ...     ...     ...       ...        ...       ...                 ...     ...
165    AAPL   20190108  150.75  149.56  151.82  148.52    147.93       1.91  41025313   6159076907.780000  150.13
166    AAPL   20190107  147.93  148.70  148.83  145.90    148.26      -0.22  54777766   8071925608.900000  147.36
167    AAPL   20190104  148.26  144.53  148.55  143.80    142.19       4.27  58607071   8605786116.450000  146.84
168    AAPL   20190103  142.19  143.98  145.72  142.00    157.92      -9.96  91312188  13108586866.810000  143.56
169    AAPL   20190102  157.92  154.89  158.85  154.23    157.74       0.11  37039739   5814198206.330000  156.97

```

### reference/接口文档/美股现金流量表.md

# 美股现金流量表

**文档ID**: 396
**原始链接**: https://tushare.pro/document/2?doc_id=396

---

## 美股现金流量表

接口：us_cashflow，可以通过数据工具调试和查看数据。描述：获取美股上市公司现金流量表数据（目前只覆盖主要美股和中概股）权限：需单独开权限或有15000积分，具体权限信息请参考权限列表提示：当前接口按单只股票获取其历史数据，单次请求最大返回10000行数据，可循环提取

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>period</td>
<td>str</td>
<td>N</td>
<td>报告期（格式：YYYYMMDD，每个季度最后一天的日期，如20241231)</td>
</tr>
<tr>
<td>ind_name</td>
<td>str</td>
<td>N</td>
<td>指标名(如：新增借款）</td>
</tr>
<tr>
<td>report_type</td>
<td>str</td>
<td>N</td>
<td>报告期类型(Q1一季报Q2半年报Q3三季报Q4年报)</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>报告期开始时间（格式：YYYYMMDD）</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>报告结束始时间（格式：YYYYMMDD）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>Y</td>
<td>报告期</td>
</tr>
<tr>
<td>ind_type</td>
<td>str</td>
<td>Y</td>
<td>报告期类型(Q1一季报Q2半年报Q3三季报Q4年报)</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>ind_name</td>
<td>str</td>
<td>Y</td>
<td>财务科目名称</td>
</tr>
<tr>
<td>ind_value</td>
<td>float</td>
<td>Y</td>
<td>财务科目值</td>
</tr>
<tr>
<td>report_type</td>
<td>str</td>
<td>Y</td>
<td>报告类型</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()


#获取美股英伟达NVDA股票的2024年度现金流量表数据
df = pro.us_cashflow(ts_code='NVDA', period='20241231')

#获取美股英伟达NVDA股票现金流量表历年新增借款数据
df = pro.us_cashflow(ts_code='NVDA', ind_name='新增借款')

```

数据样例

```
         ts_code  end_date ind_type name         ind_name     ind_value report_type
0       NVDA  20250427       Q1  英伟达     现金及现金等价物期末余额  1.523400e+10         单季报
1       NVDA  20250427       Q1  英伟达     现金及现金等价物期初余额  8.589000e+09         单季报
2       NVDA  20250427       Q1  英伟达  现金及现金等价物增加(减少)额  6.645000e+09         单季报
3       NVDA  20250427       Q1  英伟达    筹资活动产生的现金流量净额 -1.555300e+10         单季报
4       NVDA  20250427       Q1  英伟达         筹资业务其他项目 -1.584000e+09         单季报
...      ...       ...      ...  ...              ...           ...         ...
2001    NVDA  20050501       Q1  英伟达       经营业务调整其他项目  0.000000e+00         单季报
2002    NVDA  20050501       Q1  英伟达            减值及拨备 -3.410000e+05         单季报
2003    NVDA  20050501       Q1  英伟达         基于股票的补偿费  2.850000e+05         单季报
2004    NVDA  20050501       Q1  英伟达            折旧及摊销  2.489700e+07         单季报
2005    NVDA  20050501       Q1  英伟达              净利润  6.444400e+07         单季报

```

### reference/接口文档/美股财务指标数据.md

# 美股财务指标数据

**文档ID**: 393
**原始链接**: https://tushare.pro/document/2?doc_id=393

---

## 美股财务指标数据

接口：us_fina_indicator，可以通过数据工具调试和查看数据。描述：获取美股上市公司财务指标数据，目前只覆盖主要美股和中概股。为避免服务器压力，现阶段每次请求最多返回200条记录，可通过设置日期多次请求获取更多数据。权限：需单独开权限或有15000积分，具体权限信息请参考权限列表提示：当前接口按单只股票获取其历史数据，单次请求最大返回10000行数据，可循环提取

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>period</td>
<td>str</td>
<td>N</td>
<td>报告期（格式：YYYYMMDD，每个季度最后一天的日期，如20241231)</td>
</tr>
<tr>
<td>report_type</td>
<td>str</td>
<td>N</td>
<td>报告期类型(Q1一季报Q2半年报Q3三季报Q4年报)</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>报告期开始时间（格式：YYYYMMDD）</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>报告结束始时间（格式：YYYYMMDD）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>Y</td>
<td>报告期</td>
</tr>
<tr>
<td>ind_type</td>
<td>str</td>
<td>Y</td>
<td>报告类型,Q1一季报,Q2中报,Q3三季报,Q4年报</td>
</tr>
<tr>
<td>security_name_abbr</td>
<td>str</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>accounting_standards</td>
<td>str</td>
<td>Y</td>
<td>会计准则</td>
</tr>
<tr>
<td>notice_date</td>
<td>str</td>
<td>Y</td>
<td>公告日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>Y</td>
<td>报告期开始时间</td>
</tr>
<tr>
<td>std_report_date</td>
<td>str</td>
<td>Y</td>
<td>标准报告期</td>
</tr>
<tr>
<td>financial_date</td>
<td>str</td>
<td>Y</td>
<td>年结日</td>
</tr>
<tr>
<td>currency</td>
<td>str</td>
<td>Y</td>
<td>币种</td>
</tr>
<tr>
<td>date_type</td>
<td>str</td>
<td>Y</td>
<td>报告期类型</td>
</tr>
<tr>
<td>report_type</td>
<td>str</td>
<td>Y</td>
<td>报告类型</td>
</tr>
<tr>
<td>operate_income</td>
<td>float</td>
<td>Y</td>
<td>收入</td>
</tr>
<tr>
<td>operate_income_yoy</td>
<td>float</td>
<td>Y</td>
<td>收入增长</td>
</tr>
<tr>
<td>gross_profit</td>
<td>float</td>
<td>Y</td>
<td>毛利</td>
</tr>
<tr>
<td>gross_profit_yoy</td>
<td>float</td>
<td>Y</td>
<td>毛利增长</td>
</tr>
<tr>
<td>parent_holder_netprofit</td>
<td>float</td>
<td>Y</td>
<td>归母净利润</td>
</tr>
<tr>
<td>parent_holder_netprofit_yoy</td>
<td>float</td>
<td>Y</td>
<td>归母净利润增长</td>
</tr>
<tr>
<td>basic_eps</td>
<td>float</td>
<td>Y</td>
<td>基本每股收益</td>
</tr>
<tr>
<td>diluted_eps</td>
<td>float</td>
<td>Y</td>
<td>稀释每股收益</td>
</tr>
<tr>
<td>gross_profit_ratio</td>
<td>float</td>
<td>Y</td>
<td>销售毛利率</td>
</tr>
<tr>
<td>net_profit_ratio</td>
<td>float</td>
<td>Y</td>
<td>销售净利率</td>
</tr>
<tr>
<td>accounts_rece_tr</td>
<td>float</td>
<td>Y</td>
<td>应收账款周转率(次)</td>
</tr>
<tr>
<td>inventory_tr</td>
<td>float</td>
<td>Y</td>
<td>存货周转率(次)</td>
</tr>
<tr>
<td>total_assets_tr</td>
<td>float</td>
<td>Y</td>
<td>总资产周转率(次)</td>
</tr>
<tr>
<td>accounts_rece_tdays</td>
<td>float</td>
<td>Y</td>
<td>应收账款周转天数</td>
</tr>
<tr>
<td>inventory_tdays</td>
<td>float</td>
<td>Y</td>
<td>存货周转天数</td>
</tr>
<tr>
<td>total_assets_tdays</td>
<td>float</td>
<td>Y</td>
<td>总资产周转天数</td>
</tr>
<tr>
<td>roe_avg</td>
<td>float</td>
<td>Y</td>
<td>净资产收益率</td>
</tr>
<tr>
<td>roa</td>
<td>float</td>
<td>Y</td>
<td>总资产净利率</td>
</tr>
<tr>
<td>current_ratio</td>
<td>float</td>
<td>Y</td>
<td>流动比率(倍)</td>
</tr>
<tr>
<td>speed_ratio</td>
<td>float</td>
<td>Y</td>
<td>速动比率(倍)</td>
</tr>
<tr>
<td>ocf_liqdebt</td>
<td>float</td>
<td>Y</td>
<td>经营业务现金净额/流动负债</td>
</tr>
<tr>
<td>debt_asset_ratio</td>
<td>float</td>
<td>Y</td>
<td>资产负债率</td>
</tr>
<tr>
<td>equity_ratio</td>
<td>float</td>
<td>Y</td>
<td>产权比率</td>
</tr>
<tr>
<td>basic_eps_yoy</td>
<td>float</td>
<td>Y</td>
<td>基本每股收益同比增长</td>
</tr>
<tr>
<td>gross_profit_ratio_yoy</td>
<td>float</td>
<td>Y</td>
<td>毛利率同比增长(%)</td>
</tr>
<tr>
<td>net_profit_ratio_yoy</td>
<td>float</td>
<td>Y</td>
<td>净利率同比增长(%)</td>
</tr>
<tr>
<td>roe_avg_yoy</td>
<td>float</td>
<td>Y</td>
<td>平均净资产收益率同比增长(%)</td>
</tr>
<tr>
<td>roa_yoy</td>
<td>float</td>
<td>Y</td>
<td>净资产收益率同比增长(%)</td>
</tr>
<tr>
<td>debt_asset_ratio_yoy</td>
<td>float</td>
<td>Y</td>
<td>资产负债率同比增长(%)</td>
</tr>
<tr>
<td>current_ratio_yoy</td>
<td>float</td>
<td>Y</td>
<td>流动比率同比增长(%)</td>
</tr>
<tr>
<td>speed_ratio_yoy</td>
<td>float</td>
<td>Y</td>
<td>速动比率同比增长(%)</td>
</tr>
<tr>
<td>currency_abbr</td>
<td>str</td>
<td>Y</td>
<td>币种</td>
</tr>
<tr>
<td>total_income</td>
<td>float</td>
<td>Y</td>
<td>收入总额</td>
</tr>
<tr>
<td>total_income_yoy</td>
<td>float</td>
<td>Y</td>
<td>收入总额同比增长</td>
</tr>
<tr>
<td>premium_income</td>
<td>float</td>
<td>Y</td>
<td>保费收入</td>
</tr>
<tr>
<td>premium_income_yoy</td>
<td>float</td>
<td>Y</td>
<td>保费收入同比</td>
</tr>
<tr>
<td>basic_eps_cs</td>
<td>float</td>
<td>Y</td>
<td>基本每股收益</td>
</tr>
<tr>
<td>basic_eps_cs_yoy</td>
<td>float</td>
<td>Y</td>
<td>基本每股收益同比增长</td>
</tr>
<tr>
<td>diluted_eps_cs</td>
<td>float</td>
<td>Y</td>
<td>稀释每股收益</td>
</tr>
<tr>
<td>payout_ratio</td>
<td>float</td>
<td>Y</td>
<td>保费收入/赔付支出</td>
</tr>
<tr>
<td>capitial_ratio</td>
<td>float</td>
<td>Y</td>
<td>总资产周转率</td>
</tr>
<tr>
<td>roe</td>
<td>float</td>
<td>Y</td>
<td>净资产收益率</td>
</tr>
<tr>
<td>roe_yoy</td>
<td>float</td>
<td>Y</td>
<td>净资产收益率同比增长</td>
</tr>
<tr>
<td>debt_ratio</td>
<td>float</td>
<td>Y</td>
<td>资产负债率</td>
</tr>
<tr>
<td>debt_ratio_yoy</td>
<td>float</td>
<td>Y</td>
<td>资产负债率同比增长</td>
</tr>
<tr>
<td>net_interest_income</td>
<td>float</td>
<td>Y</td>
<td>净利息收入</td>
</tr>
<tr>
<td>net_interest_income_yoy</td>
<td>float</td>
<td>Y</td>
<td>净利息收入增长</td>
</tr>
<tr>
<td>diluted_eps_cs_yoy</td>
<td>float</td>
<td>Y</td>
<td>稀释每股收益增长</td>
</tr>
<tr>
<td>loan_loss_provision</td>
<td>float</td>
<td>Y</td>
<td>贷款损失准备</td>
</tr>
<tr>
<td>loan_loss_provision_yoy</td>
<td>float</td>
<td>Y</td>
<td>贷款损失准备增长</td>
</tr>
<tr>
<td>loan_deposit</td>
<td>float</td>
<td>Y</td>
<td>贷款/存款</td>
</tr>
<tr>
<td>loan_equity</td>
<td>float</td>
<td>Y</td>
<td>贷款/股东权益(倍)</td>
</tr>
<tr>
<td>loan_assets</td>
<td>float</td>
<td>Y</td>
<td>贷款/总资产</td>
</tr>
<tr>
<td>deposit_equity</td>
<td>float</td>
<td>Y</td>
<td>存款/股东权益(倍)</td>
</tr>
<tr>
<td>deposit_assets</td>
<td>float</td>
<td>Y</td>
<td>存款/总资产</td>
</tr>
<tr>
<td>rol</td>
<td>float</td>
<td>Y</td>
<td>贷款回报率</td>
</tr>
<tr>
<td>rod</td>
<td>float</td>
<td>Y</td>
<td>存款回报率</td>
</tr>
</tbody></table>
注：输出指标太多可在接口fields参数设定你需要的指标，例如：fields='ts_coe,bps,basic_eps'

接口用法

```

pro = ts.pro_api()

#获取美股英伟达NVDA股票2024年度的财务指标数据
df = pro.us_fina_indicator(ts_code='NVDA', period='20241231')

#获取美股英伟达NVDA股票历年年报财务指标数据
df = pro.us_fina_indicator(ts_code='NVDA', report_type='Q4')

```

数据样例

```
     ts_code  end_date ind_type security_name_abbr accounting_standards notice_date start_date std_report_date financial_date currency date_type report_type  operate_income  operate_income_yoy  \
0     NVDA  20250427       Q1                英伟达               美国会计准则    20250528   20250127        20250331            2-1       美元       单季报     2025/Q1    4.406200e+10             69.1829   
1     NVDA  20250126       Q4                英伟达               美国会计准则    20250226   20240129        20241231           1-26       美元        年报     2024/FY    1.304970e+11            114.2034   
2     NVDA  20241027       Q3                英伟达               美国会计准则    20241120   20240129        20240930           1-26       美元      累计季报     2024/Q9    9.116600e+10            134.8489   
3     NVDA  20240728       Q2                英伟达               美国会计准则    20240828   20240129        20240630           1-26       美元      累计季报     2024/Q6    5.608400e+10            170.9503   
4     NVDA  20240428       Q1                英伟达               美国会计准则    20250528   20240129        20240331           1-26       美元       单季报     2024/Q1    2.604400e+10            262.1246   
5     NVDA  20240128       Q4                英伟达               美国会计准则    20250226   20230130        20231231           1-28       美元        年报     2023/FY    6.092200e+10            125.8545   
6     NVDA  20231029       Q3                英伟达               美国会计准则    20241120   20230130        20230930           1-28       美元      累计季报     2023/Q9    3.881900e+10             85.5327   
7     NVDA  20230730       Q2                英伟达               美国会计准则    20240828   20230131        20230630           1-28       美元      累计季报     2023/Q6    2.069900e+10             38.0670   
8     NVDA  20230430       Q1                英伟达               美国会计准则    20240529   20230130        20230331           1-28       美元       单季报     2023/Q1    7.192000e+09            -13.2239   
9     NVDA  20230129       Q4                英伟达               美国会计准则    20250226   20220131        20221231           1-29       美元        年报     2022/FY    2.697400e+10              0.2229   
10    NVDA  20221030       Q3                英伟达               美国会计准则    20231121   20220131        20220930           1-29       美元      累计季报     2022/Q9    2.092300e+10              8.5725   
11    NVDA  20220731       Q2                英伟达               美国会计准则    20230828   20220201        20220630           1-29       美元      累计季报     2022/Q6    1.499200e+10             23.2084   
12    NVDA  20220501       Q1                英伟达               美国会计准则    20230526   20220131        20220331           1-29       美元       单季报     2022/Q1    8.288000e+09             46.4052   
13    NVDA  20220130       Q4                英伟达               美国会计准则    20240221   20210201        20211231           1-30       美元        年报     2021/FY    2.691400e+10             61.4033   
14    NVDA  20211031       Q3                英伟达               美国会计准则    20221118   20210201        20210930           1-30       美元      累计季报     2021/Q9    1.927100e+10             65.1045   

```

### reference/接口文档/美股资产负债表.md

# 美股资产负债表

**文档ID**: 395
**原始链接**: https://tushare.pro/document/2?doc_id=395

---

## 美股资产负债表

接口：us_balancesheet，可以通过数据工具调试和查看数据。描述：获取美股上市公司资产负债表（目前只覆盖主要美股和中概股）权限：需单独开权限或有15000积分，具体权限信息请参考权限列表提示：当前接口按单只股票获取其历史数据，单次请求最大返回10000行数据，可循环提取

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>period</td>
<td>str</td>
<td>N</td>
<td>报告期（格式：YYYYMMDD，每个季度最后一天的日期，如20241231)</td>
</tr>
<tr>
<td>ind_name</td>
<td>str</td>
<td>N</td>
<td>指标名(如：新增借款）</td>
</tr>
<tr>
<td>report_type</td>
<td>str</td>
<td>N</td>
<td>报告期类型(Q1一季报Q2半年报Q3三季报Q4年报)</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>报告期开始时间（格式：YYYYMMDD）</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>报告结束始时间（格式：YYYYMMDD）</td>
</tr>
</tbody>
</table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>Y</td>
<td>报告期</td>
</tr>
<tr>
<td>ind_type</td>
<td>str</td>
<td>Y</td>
<td>报告期类型(Q1一季报Q2半年报Q3三季报Q4年报)</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>ind_name</td>
<td>str</td>
<td>Y</td>
<td>财务科目名称</td>
</tr>
<tr>
<td>ind_value</td>
<td>float</td>
<td>Y</td>
<td>财务科目值</td>
</tr>
<tr>
<td>report_type</td>
<td>str</td>
<td>Y</td>
<td>报告类型</td>
</tr>
</tbody>
</table>
接口用法

```
pro = ts.pro_api()

#获取美股英伟达NVDA股票Q4的资产负债表数据
df = pro.us_balancesheet(ts_code='NVDA', report_type='Q4')

#获取美股英伟达NVDA股票历年应收帐款指标数据
df = pro.us_balancesheet(ts_code='NVDA', ind_name='应收帐款')

```

数据样例

```
         ts_code  end_date ind_type name     ind_name     ind_value report_type
0       NVDA  20250427       Q1  英伟达    负债及股东权益合计  1.252540e+11         一季报
1       NVDA  20250427       Q1  英伟达       股东权益合计  8.384300e+10         一季报
2       NVDA  20250427       Q1  英伟达   归属于母公司股东权益  8.384300e+10         一季报
3       NVDA  20250427       Q1  英伟达       其他综合收益  1.860000e+08         一季报
4       NVDA  20250427       Q1  英伟达         股本溢价  1.147500e+10         一季报
...      ...       ...      ...  ...          ...           ...         ...
2459    NVDA  20060129       Q4  英伟达     预付款项(流动)  2.438700e+07          年报
2460    NVDA  20060129       Q4  英伟达  递延所得税资产(流动)  2.682000e+06          年报
2461    NVDA  20060129       Q4  英伟达           存货  2.548700e+08          年报
2462    NVDA  20060129       Q4  英伟达         应收账款  3.181860e+08          年报
2463    NVDA  20060129       Q4  英伟达     现金及现金等价物  5.517560e+08          年报

```

### reference/接口文档/股东人数.md

# 股东人数

**文档ID**: 166
**原始链接**: https://tushare.pro/document/2?doc_id=166

---

## 股东人数

接口：stk_holdernumber描述：获取上市公司股东户数数据，数据不定期公布限量：单次最大3000,总量不限制积分：600积分可调取，基础积分每分钟调取100次，5000积分以上频次相对较高。具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS股票代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>N</td>
<td>公告日期</td>
</tr>
<tr>
<td>enddate</td>
<td>str</td>
<td>N</td>
<td>截止日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>公告开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>公告结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS股票代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>Y</td>
<td>公告日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>Y</td>
<td>截止日期</td>
</tr>
<tr>
<td>holder_num</td>
<td>int</td>
<td>Y</td>
<td>股东户数</td>
</tr>
</tbody></table>
接口使用

```

pro = ts.pro_api()

df = pro.stk_holdernumber(ts_code='300199.SZ', start_date='20160101', end_date='20181231')

```

数据示例

```
      ts_code  ann_date  end_date  holder_num
0   300199.SZ  20181025  20180930       25135
1   300199.SZ  20180808  20180630       25785
2   300199.SZ  20180426  20180331       23384
3   300199.SZ  20180316  20180228       23490
4   300199.SZ  20180316  20171231       24086
5   300199.SZ  20171026  20170930       24121
6   300199.SZ  20170817  20170630       26271
7   300199.SZ  20170427  20170331       24531
8   300199.SZ  20170427  20161231       22972
9   300199.SZ  20161028  20161027       19787
10  300199.SZ  20161027  20160930       19787
11  300199.SZ  20160804  20160630       20050
12  300199.SZ  20160428  20160331       23367

```

### reference/接口文档/股东增减持.md

# 股东增减持

**文档ID**: 175
**原始链接**: https://tushare.pro/document/2?doc_id=175

---

## 股东增减持

接口：stk_holdertrade描述：获取上市公司增减持数据，了解重要股东近期及历史上的股份增减变化限量：单次最大提取3000行记录，总量不限制积分：用户需要至少2000积分才可以调取。基础积分有流量控制，积分越多权限越大，5000积分以上无明显限制，请自行提高积分，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS股票代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>N</td>
<td>公告日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>公告开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>公告结束日期</td>
</tr>
<tr>
<td>trade_type</td>
<td>str</td>
<td>N</td>
<td>交易类型IN增持DE减持</td>
</tr>
<tr>
<td>holder_type</td>
<td>str</td>
<td>N</td>
<td>股东类型C公司P个人G高管</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>Y</td>
<td>公告日期</td>
</tr>
<tr>
<td>holder_name</td>
<td>str</td>
<td>Y</td>
<td>股东名称</td>
</tr>
<tr>
<td>holder_type</td>
<td>str</td>
<td>Y</td>
<td>股东类型G高管P个人C公司</td>
</tr>
<tr>
<td>in_de</td>
<td>str</td>
<td>Y</td>
<td>类型IN增持DE减持</td>
</tr>
<tr>
<td>change_vol</td>
<td>float</td>
<td>Y</td>
<td>变动数量</td>
</tr>
<tr>
<td>change_ratio</td>
<td>float</td>
<td>Y</td>
<td>占流通比例（%）</td>
</tr>
<tr>
<td>after_share</td>
<td>float</td>
<td>Y</td>
<td>变动后持股</td>
</tr>
<tr>
<td>after_ratio</td>
<td>float</td>
<td>Y</td>
<td>变动后占流通比例（%）</td>
</tr>
<tr>
<td>avg_price</td>
<td>float</td>
<td>Y</td>
<td>平均价格</td>
</tr>
<tr>
<td>total_share</td>
<td>float</td>
<td>Y</td>
<td>持股总数</td>
</tr>
<tr>
<td>begin_date</td>
<td>str</td>
<td>N</td>
<td>增减持开始日期</td>
</tr>
<tr>
<td>close_date</td>
<td>str</td>
<td>N</td>
<td>增减持结束日期</td>
</tr>
</tbody></table>
接口示例

```

#获取单日全部增减持数据
df = pro.stk_holdertrade(ann_date='20190426')

#获取单个股票数据
df = pro.stk_holdertrade(ts_code='002149.SZ')

#获取当日增持数据
df = pro.stk_holdertrade(ann_date='20190426', trade_type='IN')

```

数据示例

```
    ts_code    ann_date          holder_name     holder_type in_de  \
0   300216.SZ  20190426          郑国胜           P    DE   
1   300216.SZ  20190426          黄盛秋           P    DE   
2   300216.SZ  20190426          刘燕             G    DE   
3   300216.SZ  20190426          邓铁山           G    DE   
4   002806.SZ  20190426          广东省科技创业投资有限公司           C    DE   
5   603801.SH  20190426          尚志有限公司           C    DE   
6   600728.SH  20190426          重庆中新融鑫投资中心(有限合伙)           C    DE   
7   300115.SZ  20190426          新疆长盈粤富股权投资有限公司           C    DE   
8   300115.SZ  20190426           新疆长盈粤富股权投资有限公司           C    DE   
9   601288.SH  20190426          上海锦江国际旅游股份有限公司           C    DE   
10  603906.SH  20190426          建投嘉驰(上海)投资有限公司           C    DE   

change_vol  change_ratio  after_share  after_ratio  avg_price  total_share  
0     387871.0        0.1356    3385659.0       1.1834     3.8100    3385659.0  
1      49056.0        0.0171    1194457.0       0.4175     3.7800    1194457.0  
2     498062.0        0.1741          0.0          NaN     3.6700    8892000.0  
3    2358900.0        0.8245         25.0       0.0000     3.2100    7076800.0  
4    1086100.0        1.8826   10836700.0      18.7838    21.5100   25499200.0  
5    3200000.0        3.8450    6808299.0       8.1806    31.5500    6808299.0  
6   14710000.0        0.9170   76942195.0       4.7965     9.9400   76942195.0  
7    9470000.0        1.0457  378846759.0      41.8343    13.6400  378846759.0  
8    8690000.0        0.9596  370156759.0      40.8748    13.6800  370156759.0  
9   14868500.0        0.0051          0.0          NaN        NaN          0.0  
10   2540640.0        2.7223   22144800.0      23.7286    13.0241   22144800.0  
```

### reference/接口文档/股权质押明细数据.md

# 股权质押明细数据

**文档ID**: 111
**原始链接**: https://tushare.pro/document/2?doc_id=111

---

## 股权质押明细

接口：pledge_detail描述：获取股票质押明细数据限量：单次最大1000积分：用户需要至少500积分才可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
</tbody>
</table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS股票代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>Y</td>
<td>公告日期</td>
</tr>
<tr>
<td>holder_name</td>
<td>str</td>
<td>Y</td>
<td>股东名称</td>
</tr>
<tr>
<td>pledge_amount</td>
<td>float</td>
<td>Y</td>
<td>质押数量（万股）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>Y</td>
<td>质押开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>Y</td>
<td>质押结束日期</td>
</tr>
<tr>
<td>is_release</td>
<td>str</td>
<td>Y</td>
<td>是否已解押</td>
</tr>
<tr>
<td>release_date</td>
<td>str</td>
<td>Y</td>
<td>解押日期</td>
</tr>
<tr>
<td>pledgor</td>
<td>str</td>
<td>Y</td>
<td>质押方</td>
</tr>
<tr>
<td>holding_amount</td>
<td>float</td>
<td>Y</td>
<td>持股总数（万股）</td>
</tr>
<tr>
<td>pledged_amount</td>
<td>float</td>
<td>Y</td>
<td>质押总数（万股）</td>
</tr>
<tr>
<td>p_total_ratio</td>
<td>float</td>
<td>Y</td>
<td>本次质押占总股本比例</td>
</tr>
<tr>
<td>h_total_ratio</td>
<td>float</td>
<td>Y</td>
<td>持股总数占总股本比例</td>
</tr>
<tr>
<td>is_buyback</td>
<td>str</td>
<td>Y</td>
<td>是否回购（0否 1是）</td>
</tr>
</tbody>
</table>
接口使用

```
pro = ts.pro_api()
#或者
#pro = ts.pro_api('your token')


df = pro.pledge_detail(ts_code='000014.SZ')

```

或者

```
df = pro.query('pledge_detail', ts_code='000014.SZ')

```

数据示例

```
             ts_code  ann_date         holder_name          pledge_amount start_date  \
0  000014.SZ  20180106  中科汇通(深圳)股权投资基金有限公司       500.0000   20171114   
1  000014.SZ  20180106  中科汇通(深圳)股权投资基金有限公司       922.0055   20171114   
2  000014.SZ  20171221  中科汇通(深圳)股权投资基金有限公司       600.0000   20171114   
3  000014.SZ  20171216  中科汇通(深圳)股权投资基金有限公司       300.0000   20171114   
4  000014.SZ  20171111  中科汇通(深圳)股权投资基金有限公司       2321.9955   20151127   
5  000014.SZ  20170616  中科汇通(深圳)股权投资基金有限公司       0.0100   20151127   
6  000014.SZ  20060927  深圳市沙河实业(集团)有限公司             1936.3698   20050119

```

### reference/接口文档/股权质押统计数据.md

# 股权质押统计数据

**文档ID**: 110
**原始链接**: https://tushare.pro/document/2?doc_id=110

---

## 股权质押统计数据

接口：pledge_stat描述：获取股票质押统计数据限量：单次最大1000积分：用户需要至少500积分才可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>截止日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS代码</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>Y</td>
<td>截止日期</td>
</tr>
<tr>
<td>pledge_count</td>
<td>int</td>
<td>Y</td>
<td>质押次数</td>
</tr>
<tr>
<td>unrest_pledge</td>
<td>float</td>
<td>Y</td>
<td>无限售股质押数量（万）</td>
</tr>
<tr>
<td>rest_pledge</td>
<td>float</td>
<td>Y</td>
<td>限售股份质押数量（万）</td>
</tr>
<tr>
<td>total_share</td>
<td>float</td>
<td>Y</td>
<td>总股本</td>
</tr>
<tr>
<td>pledge_ratio</td>
<td>float</td>
<td>Y</td>
<td>质押比例</td>
</tr>
</tbody></table>
接口使用

```
pro = ts.pro_api()
#或者
#pro = ts.pro_api('your token')


df = pro.pledge_stat(ts_code='000014.SZ')

```

或者

```

df = pro.query('pledge_stat', ts_code='000014.SZ')

```

数据示例

```
             ts_code  end_date  pledge_count  unrest_pledge  rest_pledge  \
0    000014.SZ  20180928            23          63.16          0.0   
1    000014.SZ  20180921            24          63.17          0.0   
2    000014.SZ  20180914            24          63.17          0.0   
3    000014.SZ  20180907            28          63.69          0.0   
4    000014.SZ  20180831            28          63.69          0.0   
5    000014.SZ  20180824            29          64.74          0.0   
6    000014.SZ  20180817            29          64.74          0.0   
7    000014.SZ  20180810            29          64.74          0.0   
8    000014.SZ  20180803            29          64.74          0.0   
9    000014.SZ  20180727            29          64.74          0.0   
10   000014.SZ  20180720            29          64.74          0.0   
11   000014.SZ  20180713            29          64.74          0.0   
12   000014.SZ  20180706            30          64.77          0.0   
13   000014.SZ  20180629            30          64.77          0.0   
14   000014.SZ  20180622            30          64.77          0.0   
15   000014.SZ  20180615            28          66.50          0.0 
```

### reference/接口文档/股票列表.md

# 股票列表

**文档ID**: 25
**原始链接**: https://tushare.pro/document/2?doc_id=25

---

## 基础信息

接口：stock_basic，可以通过数据工具调试和查看数据描述：获取基础信息数据，包括股票代码、名称、上市日期、退市日期等权限：2000积分起。此接口是基础信息，调取一次就可以拉取完，建议保存倒本地存储后使用

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS股票代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>N</td>
<td>名称</td>
</tr>
<tr>
<td>market</td>
<td>str</td>
<td>N</td>
<td>市场类别 （主板/创业板/科创板/CDR/北交所）</td>
</tr>
<tr>
<td>list_status</td>
<td>str</td>
<td>N</td>
<td>上市状态 L上市 D退市 P暂停上市，默认是L</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>N</td>
<td>交易所 SSE上交所 SZSE深交所 BSE北交所</td>
</tr>
<tr>
<td>is_hs</td>
<td>str</td>
<td>N</td>
<td>是否沪深港通标的，N否 H沪股通 S深股通</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS代码</td>
</tr>
<tr>
<td>symbol</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>area</td>
<td>str</td>
<td>Y</td>
<td>地域</td>
</tr>
<tr>
<td>industry</td>
<td>str</td>
<td>Y</td>
<td>所属行业</td>
</tr>
<tr>
<td>fullname</td>
<td>str</td>
<td>N</td>
<td>股票全称</td>
</tr>
<tr>
<td>enname</td>
<td>str</td>
<td>N</td>
<td>英文全称</td>
</tr>
<tr>
<td>cnspell</td>
<td>str</td>
<td>Y</td>
<td>拼音缩写</td>
</tr>
<tr>
<td>market</td>
<td>str</td>
<td>Y</td>
<td>市场类型（主板/创业板/科创板/CDR）</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>N</td>
<td>交易所代码</td>
</tr>
<tr>
<td>curr_type</td>
<td>str</td>
<td>N</td>
<td>交易货币</td>
</tr>
<tr>
<td>list_status</td>
<td>str</td>
<td>N</td>
<td>上市状态 L上市 D退市 P暂停上市</td>
</tr>
<tr>
<td>list_date</td>
<td>str</td>
<td>Y</td>
<td>上市日期</td>
</tr>
<tr>
<td>delist_date</td>
<td>str</td>
<td>N</td>
<td>退市日期</td>
</tr>
<tr>
<td>is_hs</td>
<td>str</td>
<td>N</td>
<td>是否沪深港通标的，N否 H沪股通 S深股通</td>
</tr>
<tr>
<td>act_name</td>
<td>str</td>
<td>Y</td>
<td>实控人名称</td>
</tr>
<tr>
<td>act_ent_type</td>
<td>str</td>
<td>Y</td>
<td>实控人企业性质</td>
</tr>
</tbody></table>
说明：旧版上的PE/PB/股本等字段，请在行情接口“每日指标”中获取。

接口示例

```

pro = ts.pro_api()

#查询当前所有正常上市交易的股票列表

data = pro.stock_basic(exchange='', list_status='L', fields='ts_code,symbol,name,area,industry,list_date')

```

```

#查询当前所有正常上市交易的股票列表

data = pro.query('stock_basic', exchange='', list_status='L', fields='ts_code,symbol,name,area,industry,list_date')

```

数据样例

```
    ts_code     symbol     name     area industry    list_date
0     000001.SZ  000001  平安银行   深圳       银行  19910403
1     000002.SZ  000002   万科A   深圳     全国地产  19910129
2     000004.SZ  000004  国农科技   深圳     生物制药  19910114
3     000005.SZ  000005  世纪星源   深圳     房产服务  19901210
4     000006.SZ  000006  深振业A   深圳     区域地产  19920427
5     000007.SZ  000007   全新好   深圳     酒店餐饮  19920413
6     000008.SZ  000008  神州高铁   北京     运输设备  19920507
7     000009.SZ  000009  中国宝安   深圳      综合类  19910625
8     000010.SZ  000010  美丽生态   深圳     建筑施工  19951027
9     000011.SZ  000011  深物业A   深圳     区域地产  19920330
10    000012.SZ  000012   南玻A   深圳       玻璃  19920228
11    000014.SZ  000014  沙河股份   深圳     全国地产  19920602
12    000016.SZ  000016  深康佳A   深圳     家用电器  19920327
13    000017.SZ  000017  深中华A   深圳     文教休闲  19920331
14    000018.SZ  000018  神州长城   深圳     装修装饰  19920616
15    000019.SZ  000019  深深宝A   深圳      软饮料  19921012
16    000020.SZ  000020  深华发A   深圳      元器件  19920428
17    000021.SZ  000021   深科技   深圳     电脑设备  19940202
18    000022.SZ  000022  深赤湾A   深圳       港口  19930505
19    000023.SZ  000023  深天地A   深圳     其他建材  19930429
20    000025.SZ  000025   特力A   深圳     汽车服务  19930621

```

### reference/接口文档/股票历史列表.md

# 股票历史列表

**文档ID**: 262
**原始链接**: https://tushare.pro/document/2?doc_id=262

---

## 股票历史列表（历史每天股票列表）

接口：bak_basic描述：获取备用基础列表，数据从2016年开始限量：单次最大7000条，可以根据日期参数循环获取历史，正式权限需要5000积分。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS股票代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>industry</td>
<td>str</td>
<td>Y</td>
<td>行业</td>
</tr>
<tr>
<td>area</td>
<td>str</td>
<td>Y</td>
<td>地域</td>
</tr>
<tr>
<td>pe</td>
<td>float</td>
<td>Y</td>
<td>市盈率（动）</td>
</tr>
<tr>
<td>float_share</td>
<td>float</td>
<td>Y</td>
<td>流通股本（亿）</td>
</tr>
<tr>
<td>total_share</td>
<td>float</td>
<td>Y</td>
<td>总股本（亿）</td>
</tr>
<tr>
<td>total_assets</td>
<td>float</td>
<td>Y</td>
<td>总资产（亿）</td>
</tr>
<tr>
<td>liquid_assets</td>
<td>float</td>
<td>Y</td>
<td>流动资产（亿）</td>
</tr>
<tr>
<td>fixed_assets</td>
<td>float</td>
<td>Y</td>
<td>固定资产（亿）</td>
</tr>
<tr>
<td>reserved</td>
<td>float</td>
<td>Y</td>
<td>公积金</td>
</tr>
<tr>
<td>reserved_pershare</td>
<td>float</td>
<td>Y</td>
<td>每股公积金</td>
</tr>
<tr>
<td>eps</td>
<td>float</td>
<td>Y</td>
<td>每股收益</td>
</tr>
<tr>
<td>bvps</td>
<td>float</td>
<td>Y</td>
<td>每股净资产</td>
</tr>
<tr>
<td>pb</td>
<td>float</td>
<td>Y</td>
<td>市净率</td>
</tr>
<tr>
<td>list_date</td>
<td>str</td>
<td>Y</td>
<td>上市日期</td>
</tr>
<tr>
<td>undp</td>
<td>float</td>
<td>Y</td>
<td>未分配利润</td>
</tr>
<tr>
<td>per_undp</td>
<td>float</td>
<td>Y</td>
<td>每股未分配利润</td>
</tr>
<tr>
<td>rev_yoy</td>
<td>float</td>
<td>Y</td>
<td>收入同比（%）</td>
</tr>
<tr>
<td>profit_yoy</td>
<td>float</td>
<td>Y</td>
<td>利润同比（%）</td>
</tr>
<tr>
<td>gpr</td>
<td>float</td>
<td>Y</td>
<td>毛利率（%）</td>
</tr>
<tr>
<td>npr</td>
<td>float</td>
<td>Y</td>
<td>净利润率（%）</td>
</tr>
<tr>
<td>holder_num</td>
<td>int</td>
<td>Y</td>
<td>股东人数</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

df = pro.bak_basic(trade_date='20211012', fields='trade_date,ts_code,name,industry,pe')

```

数据样例

```
 trade_date    ts_code  name industry       pe
0      20211012  300605.SZ  恒锋信息     软件服务  56.4400
1      20211012  301017.SZ  漱玉平民     医药商业  58.7600
2      20211012  300755.SZ  华致酒行     其他商业  23.0000
3      20211012  300255.SZ  常山药业     生物制药  24.9900
4      20211012  688378.SH   奥来德     专用机械  24.9600
...         ...        ...   ...      ...      ...
4529   20211012  688257.SH  新锐股份     机械基件   0.0000
4530   20211012  688255.SH   凯尔达     机械基件   0.0000
4531   20211012  688211.SH  中科微至     专用机械   0.0000
4532   20211012  605567.SH  春雪食品       食品   0.0000
4533   20211012  605566.SH  福莱蒽特     染料涂料   0.0000

```

### reference/接口文档/股票回购.md

# 股票回购

**文档ID**: 124
**原始链接**: https://tushare.pro/document/2?doc_id=124

---

## 股票回购

接口：repurchase描述：获取上市公司回购股票数据积分：用户需要至少600积分才可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ann_date</td>
<td>str</td>
<td>N</td>
<td>公告日期（任意填参数，如果都不填，单次默认返回2000条）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>公告开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>公告结束日期</td>
</tr>
</tbody></table>
以上日期格式为：YYYYMMDD，比如20181010

输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>Y</td>
<td>公告日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>Y</td>
<td>截止日期</td>
</tr>
<tr>
<td>proc</td>
<td>str</td>
<td>Y</td>
<td>进度</td>
</tr>
<tr>
<td>exp_date</td>
<td>str</td>
<td>Y</td>
<td>过期日期</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>回购数量</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>回购金额</td>
</tr>
<tr>
<td>high_limit</td>
<td>float</td>
<td>Y</td>
<td>回购最高价</td>
</tr>
<tr>
<td>low_limit</td>
<td>float</td>
<td>Y</td>
<td>回购最低价</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

df = pro.repurchase(ann_date='', start_date='20180101', end_date='20180510')

#取某日
df = pro.repurchase(ann_date='20181010')

```

数据示例

```
  ts_code  ann_date  end_date    proc  exp_date         vol        amount  \
0   300451.SZ  20181010  20181008      完成      None     51900.0  4.498500e+05   
1   300396.SZ  20181010      None  股东大会通过  20191010         NaN  5.000000e+07   
2   000813.SZ  20181010  20180930      实施      None  15450767.0  1.243010e+08   
3   300451.SZ  20181010  20181008      完成      None      4500.0  3.708000e+04   
4   002334.SZ  20181010  20181009      实施      None   7749553.0  3.826948e+07   
5   600351.SH  20181010  20181010      实施      None   7035198.0  4.999188e+07   
6   002104.SZ  20181010  20180930      实施      None    569100.0  3.584390e+06   
7   603017.SH  20181010  20181009      实施      None   4418358.0  4.398425e+07   
8   002511.SZ  20181010      None  股东大会通过  20190410         NaN  2.000000e+08   
9   603180.SH  20181010  20181009      实施      None    315700.0  1.817800e+07   
10  002567.SZ  20181010  20180930      实施      None   1743273.0  7.815226e+06 


    high_limit  low_limit  
0       12.350      8.240  
1       21.000        NaN  
2        8.400      7.800  
3        8.240      8.240  
4        6.060      4.370  
5        7.490      6.850  
6        6.352      6.160  
7       10.600      9.080  
8        9.500        NaN  
9       59.860     55.060  
10       4.600      4.370  
```

### reference/接口文档/股票开户数据(停).md

# 股票开户数据（停）

**文档ID**: 164
**原始链接**: https://tushare.pro/document/2?doc_id=164

---

## 股票账户开户数据

接口：stk_account描述：获取股票账户开户数据，统计周期为一周积分：600积分可调取，具体请参阅积分获取办法

注：此数据官方已经停止更新。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>N</td>
<td>日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>Y</td>
<td>统计周期</td>
</tr>
<tr>
<td>weekly_new</td>
<td>float</td>
<td>Y</td>
<td>本周新增（万）</td>
</tr>
<tr>
<td>total</td>
<td>float</td>
<td>Y</td>
<td>期末总账户数（万）</td>
</tr>
<tr>
<td>weekly_hold</td>
<td>float</td>
<td>Y</td>
<td>本周持仓账户数（万）</td>
</tr>
<tr>
<td>weekly_trade</td>
<td>float</td>
<td>Y</td>
<td>本周参与交易账户数（万）</td>
</tr>
</tbody></table>
接口使用

```

pro = ts.pro_api()

df = pro.stk_account(start_date='20180101', end_date='20181231')

```

数据示例

```
    date      weekly_new     total weekly_hold weekly_trade
0   20181228       20.81  14650.44        None         None
1   20181221       21.04  14629.63        None         None
2   20181214       21.21  14608.59        None         None
3   20181207       22.28  14587.38        None         None
4   20181130       23.56  14565.10        None         None
5   20181123       24.16  14541.54        None         None
6   20181116       24.57  14517.38        None         None
7   20181109       24.11  14492.81        None         None
8   20181102       23.97  14468.70        None         None
9   20181026       26.00  14444.73        None         None
10  20181019       24.13  14418.73        None         None
11  20181012       25.30  14394.60        None         None
12  20180928       20.09  14369.30        None         None
13  20180921       23.24  14349.21        None         None
14  20180914       24.08  14325.97        None         None
15  20180907       23.58  14301.89        None         None
16  20180831       24.06  14278.31        None         None
17  20180824       23.12  14254.25        None         None
18  20180817       23.04  14231.12        None         None
19  20180810       23.96  14208.09        None         None
20  20180803       24.22  14184.12        None         None
```

数据说明：从2017年2月10日开始，中国证券登记结算公司停止了发布本周持仓账户数和本周交易账户数；另外，2015年5月8日之前的数据结构也不同，具体请参阅股票开户旧数据接口。

### reference/接口文档/股票开户数据(旧).md

# 股票开户数据（旧）

**文档ID**: 165
**原始链接**: https://tushare.pro/document/2?doc_id=165

---

## 股票账户开户数据（旧）

接口：stk_account_old描述：获取股票账户开户数据旧版格式数据，数据从2008年1月开始，到2015年5月29，新数据请通过股票开户数据获取。积分：600积分可调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>date</td>
<td>str</td>
<td>Y</td>
<td>统计周期</td>
</tr>
<tr>
<td>new_sh</td>
<td>int</td>
<td>Y</td>
<td>本周新增（上海，户）</td>
</tr>
<tr>
<td>new_sz</td>
<td>int</td>
<td>Y</td>
<td>本周新增（深圳，户）</td>
</tr>
<tr>
<td>active_sh</td>
<td>float</td>
<td>Y</td>
<td>期末有效账户（上海，万户）</td>
</tr>
<tr>
<td>active_sz</td>
<td>float</td>
<td>Y</td>
<td>期末有效账户（深圳，万户）</td>
</tr>
<tr>
<td>total_sh</td>
<td>float</td>
<td>Y</td>
<td>期末账户数（上海，万户）</td>
</tr>
<tr>
<td>total_sz</td>
<td>float</td>
<td>Y</td>
<td>期末账户数（深圳，万户）</td>
</tr>
<tr>
<td>trade_sh</td>
<td>float</td>
<td>Y</td>
<td>参与交易账户数（上海，万户）</td>
</tr>
<tr>
<td>trade_sz</td>
<td>float</td>
<td>Y</td>
<td>参与交易账户数（深圳，万户）</td>
</tr>
</tbody></table>
接口使用

```

pro = ts.pro_api()

df = pro.stk_account_old(start_date='20140101', end_date='20141231')

```

数据示例

```
            date   new_sh  new_sz  active_sh  active_sz  total_sh  total_sz  \
0   20141229~0102  157871  152943    7187.12    7027.58   9269.40   9131.77   
1   20141222~1226  279044  268562    7171.13    7011.97   9254.69   9117.34   
2   20141215~1219  322400  310114    7142.80    6984.49   9228.68   9092.02   
3   20141208~1212  454796  437448    7109.96    6952.60   9198.74   9062.83   
4   20141201~1205  306085  292176    7063.30    6907.28   9156.27   9021.43   
5   20141124~1128  190694  179377    7031.79    6876.74   9127.81   8993.78   
6   20141117~1121  121884  112181    7012.31    6858.11   9110.03   8976.76   
7   20141110~1114  125695  117912    7000.00    6846.61   9098.66   8966.15   
8   20141103~1107  121205  114562    6987.25    6834.46   9086.97   8954.99   
9   20141027~1031  111282  106319    6974.95    6822.66   9075.72   8944.18   
10  20141020~1024  106926  103467    6963.70    6811.77   9065.35   8934.12   
11  20141013~1017  122201  120783    6952.91    6801.17   9055.43   8924.35   
12  20141008~1010   77637   77278    6940.49    6788.71   9044.10   8912.93   
13  20140929~1003   48397   47825    6932.63    6780.71   9036.90   8905.59   
14  20140922~0926  110845  108871    6927.75    6775.81   9032.46   8901.11   
15  20140915~0919  109261  107790    6916.49    6764.56   9022.26   8890.85   
16  20140909~0912   89155   88151    6905.34    6753.39   9012.24   8880.75   
17  20140901~0905   82987   82151    6896.25    6744.24   9004.09   8872.48   
18  20140825~0829   80279   79732    6887.85    6735.80   8996.52   8864.80   
19  20140818~0822   87261   86458    6879.80    6727.66   8989.21   8857.35   
20  20140811~0815   76158   75789    6871.01    6718.81   8981.23   8849.26

    trade_sh  trade_sz  
0     962.11    770.00  
1    1262.57   1010.97  
2    1328.72   1118.42  
3    1423.32   1209.22  
4    1291.36   1142.27  
5    1047.42    979.97  
6     720.30    696.37  
7     875.06    810.11  
8     839.16    803.56  
9     793.85    783.00  
10    676.26    715.03  
11    805.18    845.42  
12    635.07    707.21  
13    469.69    527.89  
14    746.12    806.42  
15    803.06    847.07  
16    708.86    766.22  
17    745.14    798.20  
18    617.42    696.66  
19    693.70    776.73  
20    656.34    728.21
```

### reference/接口文档/股票开盘集合竞价数据.md

# 股票开盘集合竞价数据

**文档ID**: 353
**原始链接**: https://tushare.pro/document/2?doc_id=353

---

## 股票开盘集合竞价数据

接口：stk_auction_o描述：股票开盘9:30集合竞价数据，每天盘后更新限量：单次请求最大返回10000行数据，可根据日期循环权限：开通了股票分钟权限后可获得本接口权限，具体参考权限说明

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期(YYYYMMDD)</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期(YYYYMMDD)</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期(YYYYMMDD)</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>开盘集合竞价收盘价</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘集合竞价开盘价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>开盘集合竞价最高价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>开盘集合竞价最低价</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>开盘集合竞价成交量</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>开盘集合竞价成交额</td>
</tr>
<tr>
<td>vwap</td>
<td>float</td>
<td>Y</td>
<td>开盘集合竞价均价</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

df=pro.stk_auction_o(trade_date='20241122')

```

数据样例

```
      ts_code    trade_date  close  open  ...   low    vol        amount     vwap
0     600502.SH   20241122   5.00   5.00  ...   5.00   45400.0    227000.0   5.000
1     600662.SH   20241122   5.28   5.28  ...   5.28   26800.0    141504.0   5.280
2     601118.SH   20241122   5.63   5.63  ...   5.63  152200.0    856886.0   5.630
3     600938.SH   20241122  26.54  26.54  ...  26.54  340400.0   9034216.0  26.540
4     601900.SH   20241122  15.09  15.09  ...  15.09  287600.0   4339884.0  15.090
...         ...        ...    ...    ...  ...    ...       ...         ...     ...
5719  300504.SZ   20241122  16.80  16.97  ...  16.80   19000.0    320954.0  16.892
5720  300535.SZ   20241122  15.26  15.29  ...  15.26   22800.0    348343.0  15.278
5721  300588.SZ   20241122  15.58  15.60  ...  15.45  117400.0   1830260.0  15.590
5722  300592.SZ   20241122  14.27  14.34  ...  14.23  502600.0   7194406.0  14.314
5723  300657.SZ   20241122  21.73  21.88  ...  21.71  545100.0  11902781.0  21.836

```

### reference/接口文档/股票技术面因子(专业版).md

# 股票技术面因子(专业版）

**文档ID**: 328
**原始链接**: https://tushare.pro/document/2?doc_id=328

---

## 股票技术面因子(专业版)

接口：stk_factor_pro描述：获取股票每日技术面因子数据，用于跟踪股票当前走势情况，数据由Tushare社区自产，覆盖全历史；输出参数_bfq表示不复权，_qfq表示前复权 _hfq表示后复权，描述中说明了因子的默认传参，如需要特殊参数或者更多因子可以联系管理员评估限量：单次调取最多返回10000条数据，可以通过日期参数循环积分：5000积分每分钟可以请求30次，8000积分以上每分钟500次，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期(格式：yyyymmdd，下同)</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘价</td>
</tr>
<tr>
<td>open_hfq</td>
<td>float</td>
<td>Y</td>
<td>开盘价（后复权）</td>
</tr>
<tr>
<td>open_qfq</td>
<td>float</td>
<td>Y</td>
<td>开盘价（前复权）</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高价</td>
</tr>
<tr>
<td>high_hfq</td>
<td>float</td>
<td>Y</td>
<td>最高价（后复权）</td>
</tr>
<tr>
<td>high_qfq</td>
<td>float</td>
<td>Y</td>
<td>最高价（前复权）</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低价</td>
</tr>
<tr>
<td>low_hfq</td>
<td>float</td>
<td>Y</td>
<td>最低价（后复权）</td>
</tr>
<tr>
<td>low_qfq</td>
<td>float</td>
<td>Y</td>
<td>最低价（前复权）</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘价</td>
</tr>
<tr>
<td>close_hfq</td>
<td>float</td>
<td>Y</td>
<td>收盘价（后复权）</td>
</tr>
<tr>
<td>close_qfq</td>
<td>float</td>
<td>Y</td>
<td>收盘价（前复权）</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>昨收价(前复权)--为daily接口的pre_close,以当时复权因子计算值跟前一日close_qfq对不上，可不用</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>Y</td>
<td>涨跌额</td>
</tr>
<tr>
<td>pct_chg</td>
<td>float</td>
<td>Y</td>
<td>涨跌幅 （未复权，如果是复权请用 通用行情接口 ）</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>成交量 （手）</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交额 （千元）</td>
</tr>
<tr>
<td>turnover_rate</td>
<td>float</td>
<td>Y</td>
<td>换手率（%）</td>
</tr>
<tr>
<td>turnover_rate_f</td>
<td>float</td>
<td>Y</td>
<td>换手率（自由流通股）</td>
</tr>
<tr>
<td>volume_ratio</td>
<td>float</td>
<td>Y</td>
<td>量比</td>
</tr>
<tr>
<td>pe</td>
<td>float</td>
<td>Y</td>
<td>市盈率（总市值/净利润， 亏损的PE为空）</td>
</tr>
<tr>
<td>pe_ttm</td>
<td>float</td>
<td>Y</td>
<td>市盈率（TTM，亏损的PE为空）</td>
</tr>
<tr>
<td>pb</td>
<td>float</td>
<td>Y</td>
<td>市净率（总市值/净资产）</td>
</tr>
<tr>
<td>ps</td>
<td>float</td>
<td>Y</td>
<td>市销率</td>
</tr>
<tr>
<td>ps_ttm</td>
<td>float</td>
<td>Y</td>
<td>市销率（TTM）</td>
</tr>
<tr>
<td>dv_ratio</td>
<td>float</td>
<td>Y</td>
<td>股息率 （%）</td>
</tr>
<tr>
<td>dv_ttm</td>
<td>float</td>
<td>Y</td>
<td>股息率（TTM）（%）</td>
</tr>
<tr>
<td>total_share</td>
<td>float</td>
<td>Y</td>
<td>总股本 （万股）</td>
</tr>
<tr>
<td>float_share</td>
<td>float</td>
<td>Y</td>
<td>流通股本 （万股）</td>
</tr>
<tr>
<td>free_share</td>
<td>float</td>
<td>Y</td>
<td>自由流通股本 （万）</td>
</tr>
<tr>
<td>total_mv</td>
<td>float</td>
<td>Y</td>
<td>总市值 （万元）</td>
</tr>
<tr>
<td>circ_mv</td>
<td>float</td>
<td>Y</td>
<td>流通市值（万元）</td>
</tr>
<tr>
<td>adj_factor</td>
<td>float</td>
<td>Y</td>
<td>复权因子</td>
</tr>
<tr>
<td>asi_bfq</td>
<td>float</td>
<td>Y</td>
<td>振动升降指标-OPEN, CLOSE, HIGH, LOW, M1=26, M2=10</td>
</tr>
<tr>
<td>asi_hfq</td>
<td>float</td>
<td>Y</td>
<td>振动升降指标-OPEN, CLOSE, HIGH, LOW, M1=26, M2=10</td>
</tr>
<tr>
<td>asi_qfq</td>
<td>float</td>
<td>Y</td>
<td>振动升降指标-OPEN, CLOSE, HIGH, LOW, M1=26, M2=10</td>
</tr>
<tr>
<td>asit_bfq</td>
<td>float</td>
<td>Y</td>
<td>振动升降指标-OPEN, CLOSE, HIGH, LOW, M1=26, M2=10</td>
</tr>
<tr>
<td>asit_hfq</td>
<td>float</td>
<td>Y</td>
<td>振动升降指标-OPEN, CLOSE, HIGH, LOW, M1=26, M2=10</td>
</tr>
<tr>
<td>asit_qfq</td>
<td>float</td>
<td>Y</td>
<td>振动升降指标-OPEN, CLOSE, HIGH, LOW, M1=26, M2=10</td>
</tr>
<tr>
<td>atr_bfq</td>
<td>float</td>
<td>Y</td>
<td>真实波动N日平均值-CLOSE, HIGH, LOW, N=20</td>
</tr>
<tr>
<td>atr_hfq</td>
<td>float</td>
<td>Y</td>
<td>真实波动N日平均值-CLOSE, HIGH, LOW, N=20</td>
</tr>
<tr>
<td>atr_qfq</td>
<td>float</td>
<td>Y</td>
<td>真实波动N日平均值-CLOSE, HIGH, LOW, N=20</td>
</tr>
<tr>
<td>bbi_bfq</td>
<td>float</td>
<td>Y</td>
<td>BBI多空指标-CLOSE, M1=3, M2=6, M3=12, M4=20</td>
</tr>
<tr>
<td>bbi_hfq</td>
<td>float</td>
<td>Y</td>
<td>BBI多空指标-CLOSE, M1=3, M2=6, M3=12, M4=21</td>
</tr>
<tr>
<td>bbi_qfq</td>
<td>float</td>
<td>Y</td>
<td>BBI多空指标-CLOSE, M1=3, M2=6, M3=12, M4=22</td>
</tr>
<tr>
<td>bias1_bfq</td>
<td>float</td>
<td>Y</td>
<td>BIAS乖离率-CLOSE, L1=6, L2=12, L3=24</td>
</tr>
<tr>
<td>bias1_hfq</td>
<td>float</td>
<td>Y</td>
<td>BIAS乖离率-CLOSE, L1=6, L2=12, L3=24</td>
</tr>
<tr>
<td>bias1_qfq</td>
<td>float</td>
<td>Y</td>
<td>BIAS乖离率-CLOSE, L1=6, L2=12, L3=24</td>
</tr>
<tr>
<td>bias2_bfq</td>
<td>float</td>
<td>Y</td>
<td>BIAS乖离率-CLOSE, L1=6, L2=12, L3=24</td>
</tr>
<tr>
<td>bias2_hfq</td>
<td>float</td>
<td>Y</td>
<td>BIAS乖离率-CLOSE, L1=6, L2=12, L3=24</td>
</tr>
<tr>
<td>bias2_qfq</td>
<td>float</td>
<td>Y</td>
<td>BIAS乖离率-CLOSE, L1=6, L2=12, L3=24</td>
</tr>
<tr>
<td>bias3_bfq</td>
<td>float</td>
<td>Y</td>
<td>BIAS乖离率-CLOSE, L1=6, L2=12, L3=24</td>
</tr>
<tr>
<td>bias3_hfq</td>
<td>float</td>
<td>Y</td>
<td>BIAS乖离率-CLOSE, L1=6, L2=12, L3=24</td>
</tr>
<tr>
<td>bias3_qfq</td>
<td>float</td>
<td>Y</td>
<td>BIAS乖离率-CLOSE, L1=6, L2=12, L3=24</td>
</tr>
<tr>
<td>boll_lower_bfq</td>
<td>float</td>
<td>Y</td>
<td>BOLL指标，布林带-CLOSE, N=20, P=2</td>
</tr>
<tr>
<td>boll_lower_hfq</td>
<td>float</td>
<td>Y</td>
<td>BOLL指标，布林带-CLOSE, N=20, P=2</td>
</tr>
<tr>
<td>boll_lower_qfq</td>
<td>float</td>
<td>Y</td>
<td>BOLL指标，布林带-CLOSE, N=20, P=2</td>
</tr>
<tr>
<td>boll_mid_bfq</td>
<td>float</td>
<td>Y</td>
<td>BOLL指标，布林带-CLOSE, N=20, P=2</td>
</tr>
<tr>
<td>boll_mid_hfq</td>
<td>float</td>
<td>Y</td>
<td>BOLL指标，布林带-CLOSE, N=20, P=2</td>
</tr>
<tr>
<td>boll_mid_qfq</td>
<td>float</td>
<td>Y</td>
<td>BOLL指标，布林带-CLOSE, N=20, P=2</td>
</tr>
<tr>
<td>boll_upper_bfq</td>
<td>float</td>
<td>Y</td>
<td>BOLL指标，布林带-CLOSE, N=20, P=2</td>
</tr>
<tr>
<td>boll_upper_hfq</td>
<td>float</td>
<td>Y</td>
<td>BOLL指标，布林带-CLOSE, N=20, P=2</td>
</tr>
<tr>
<td>boll_upper_qfq</td>
<td>float</td>
<td>Y</td>
<td>BOLL指标，布林带-CLOSE, N=20, P=2</td>
</tr>
<tr>
<td>brar_ar_bfq</td>
<td>float</td>
<td>Y</td>
<td>BRAR情绪指标-OPEN, CLOSE, HIGH, LOW, M1=26</td>
</tr>
<tr>
<td>brar_ar_hfq</td>
<td>float</td>
<td>Y</td>
<td>BRAR情绪指标-OPEN, CLOSE, HIGH, LOW, M1=26</td>
</tr>
<tr>
<td>brar_ar_qfq</td>
<td>float</td>
<td>Y</td>
<td>BRAR情绪指标-OPEN, CLOSE, HIGH, LOW, M1=26</td>
</tr>
<tr>
<td>brar_br_bfq</td>
<td>float</td>
<td>Y</td>
<td>BRAR情绪指标-OPEN, CLOSE, HIGH, LOW, M1=26</td>
</tr>
<tr>
<td>brar_br_hfq</td>
<td>float</td>
<td>Y</td>
<td>BRAR情绪指标-OPEN, CLOSE, HIGH, LOW, M1=26</td>
</tr>
<tr>
<td>brar_br_qfq</td>
<td>float</td>
<td>Y</td>
<td>BRAR情绪指标-OPEN, CLOSE, HIGH, LOW, M1=26</td>
</tr>
<tr>
<td>cci_bfq</td>
<td>float</td>
<td>Y</td>
<td>顺势指标又叫CCI指标-CLOSE, HIGH, LOW, N=14</td>
</tr>
<tr>
<td>cci_hfq</td>
<td>float</td>
<td>Y</td>
<td>顺势指标又叫CCI指标-CLOSE, HIGH, LOW, N=14</td>
</tr>
<tr>
<td>cci_qfq</td>
<td>float</td>
<td>Y</td>
<td>顺势指标又叫CCI指标-CLOSE, HIGH, LOW, N=14</td>
</tr>
<tr>
<td>cr_bfq</td>
<td>float</td>
<td>Y</td>
<td>CR价格动量指标-CLOSE, HIGH, LOW, N=20</td>
</tr>
<tr>
<td>cr_hfq</td>
<td>float</td>
<td>Y</td>
<td>CR价格动量指标-CLOSE, HIGH, LOW, N=20</td>
</tr>
<tr>
<td>cr_qfq</td>
<td>float</td>
<td>Y</td>
<td>CR价格动量指标-CLOSE, HIGH, LOW, N=20</td>
</tr>
<tr>
<td>dfma_dif_bfq</td>
<td>float</td>
<td>Y</td>
<td>平行线差指标-CLOSE, N1=10, N2=50, M=10</td>
</tr>
<tr>
<td>dfma_dif_hfq</td>
<td>float</td>
<td>Y</td>
<td>平行线差指标-CLOSE, N1=10, N2=50, M=10</td>
</tr>
<tr>
<td>dfma_dif_qfq</td>
<td>float</td>
<td>Y</td>
<td>平行线差指标-CLOSE, N1=10, N2=50, M=10</td>
</tr>
<tr>
<td>dfma_difma_bfq</td>
<td>float</td>
<td>Y</td>
<td>平行线差指标-CLOSE, N1=10, N2=50, M=10</td>
</tr>
<tr>
<td>dfma_difma_hfq</td>
<td>float</td>
<td>Y</td>
<td>平行线差指标-CLOSE, N1=10, N2=50, M=10</td>
</tr>
<tr>
<td>dfma_difma_qfq</td>
<td>float</td>
<td>Y</td>
<td>平行线差指标-CLOSE, N1=10, N2=50, M=10</td>
</tr>
<tr>
<td>dmi_adx_bfq</td>
<td>float</td>
<td>Y</td>
<td>动向指标-CLOSE, HIGH, LOW, M1=14, M2=6</td>
</tr>
<tr>
<td>dmi_adx_hfq</td>
<td>float</td>
<td>Y</td>
<td>动向指标-CLOSE, HIGH, LOW, M1=14, M2=6</td>
</tr>
<tr>
<td>dmi_adx_qfq</td>
<td>float</td>
<td>Y</td>
<td>动向指标-CLOSE, HIGH, LOW, M1=14, M2=6</td>
</tr>
<tr>
<td>dmi_adxr_bfq</td>
<td>float</td>
<td>Y</td>
<td>动向指标-CLOSE, HIGH, LOW, M1=14, M2=6</td>
</tr>
<tr>
<td>dmi_adxr_hfq</td>
<td>float</td>
<td>Y</td>
<td>动向指标-CLOSE, HIGH, LOW, M1=14, M2=6</td>
</tr>
<tr>
<td>dmi_adxr_qfq</td>
<td>float</td>
<td>Y</td>
<td>动向指标-CLOSE, HIGH, LOW, M1=14, M2=6</td>
</tr>
<tr>
<td>dmi_mdi_bfq</td>
<td>float</td>
<td>Y</td>
<td>动向指标-CLOSE, HIGH, LOW, M1=14, M2=6</td>
</tr>
<tr>
<td>dmi_mdi_hfq</td>
<td>float</td>
<td>Y</td>
<td>动向指标-CLOSE, HIGH, LOW, M1=14, M2=6</td>
</tr>
<tr>
<td>dmi_mdi_qfq</td>
<td>float</td>
<td>Y</td>
<td>动向指标-CLOSE, HIGH, LOW, M1=14, M2=6</td>
</tr>
<tr>
<td>dmi_pdi_bfq</td>
<td>float</td>
<td>Y</td>
<td>动向指标-CLOSE, HIGH, LOW, M1=14, M2=6</td>
</tr>
<tr>
<td>dmi_pdi_hfq</td>
<td>float</td>
<td>Y</td>
<td>动向指标-CLOSE, HIGH, LOW, M1=14, M2=6</td>
</tr>
<tr>
<td>dmi_pdi_qfq</td>
<td>float</td>
<td>Y</td>
<td>动向指标-CLOSE, HIGH, LOW, M1=14, M2=6</td>
</tr>
<tr>
<td>downdays</td>
<td>float</td>
<td>Y</td>
<td>连跌天数</td>
</tr>
<tr>
<td>updays</td>
<td>float</td>
<td>Y</td>
<td>连涨天数</td>
</tr>
<tr>
<td>dpo_bfq</td>
<td>float</td>
<td>Y</td>
<td>区间震荡线-CLOSE, M1=20, M2=10, M3=6</td>
</tr>
<tr>
<td>dpo_hfq</td>
<td>float</td>
<td>Y</td>
<td>区间震荡线-CLOSE, M1=20, M2=10, M3=6</td>
</tr>
<tr>
<td>dpo_qfq</td>
<td>float</td>
<td>Y</td>
<td>区间震荡线-CLOSE, M1=20, M2=10, M3=6</td>
</tr>
<tr>
<td>madpo_bfq</td>
<td>float</td>
<td>Y</td>
<td>区间震荡线-CLOSE, M1=20, M2=10, M3=6</td>
</tr>
<tr>
<td>madpo_hfq</td>
<td>float</td>
<td>Y</td>
<td>区间震荡线-CLOSE, M1=20, M2=10, M3=6</td>
</tr>
<tr>
<td>madpo_qfq</td>
<td>float</td>
<td>Y</td>
<td>区间震荡线-CLOSE, M1=20, M2=10, M3=6</td>
</tr>
<tr>
<td>ema_bfq_10</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=10</td>
</tr>
<tr>
<td>ema_bfq_20</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=20</td>
</tr>
<tr>
<td>ema_bfq_250</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=250</td>
</tr>
<tr>
<td>ema_bfq_30</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=30</td>
</tr>
<tr>
<td>ema_bfq_5</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=5</td>
</tr>
<tr>
<td>ema_bfq_60</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=60</td>
</tr>
<tr>
<td>ema_bfq_90</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=90</td>
</tr>
<tr>
<td>ema_hfq_10</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=10</td>
</tr>
<tr>
<td>ema_hfq_20</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=20</td>
</tr>
<tr>
<td>ema_hfq_250</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=250</td>
</tr>
<tr>
<td>ema_hfq_30</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=30</td>
</tr>
<tr>
<td>ema_hfq_5</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=5</td>
</tr>
<tr>
<td>ema_hfq_60</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=60</td>
</tr>
<tr>
<td>ema_hfq_90</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=90</td>
</tr>
<tr>
<td>ema_qfq_10</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=10</td>
</tr>
<tr>
<td>ema_qfq_20</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=20</td>
</tr>
<tr>
<td>ema_qfq_250</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=250</td>
</tr>
<tr>
<td>ema_qfq_30</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=30</td>
</tr>
<tr>
<td>ema_qfq_5</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=5</td>
</tr>
<tr>
<td>ema_qfq_60</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=60</td>
</tr>
<tr>
<td>ema_qfq_90</td>
<td>float</td>
<td>Y</td>
<td>指数移动平均-N=90</td>
</tr>
<tr>
<td>emv_bfq</td>
<td>float</td>
<td>Y</td>
<td>简易波动指标-HIGH, LOW, VOL, N=14, M=9</td>
</tr>
<tr>
<td>emv_hfq</td>
<td>float</td>
<td>Y</td>
<td>简易波动指标-HIGH, LOW, VOL, N=14, M=9</td>
</tr>
<tr>
<td>emv_qfq</td>
<td>float</td>
<td>Y</td>
<td>简易波动指标-HIGH, LOW, VOL, N=14, M=9</td>
</tr>
<tr>
<td>maemv_bfq</td>
<td>float</td>
<td>Y</td>
<td>简易波动指标-HIGH, LOW, VOL, N=14, M=9</td>
</tr>
<tr>
<td>maemv_hfq</td>
<td>float</td>
<td>Y</td>
<td>简易波动指标-HIGH, LOW, VOL, N=14, M=9</td>
</tr>
<tr>
<td>maemv_qfq</td>
<td>float</td>
<td>Y</td>
<td>简易波动指标-HIGH, LOW, VOL, N=14, M=9</td>
</tr>
<tr>
<td>expma_12_bfq</td>
<td>float</td>
<td>Y</td>
<td>EMA指数平均数指标-CLOSE, N1=12, N2=50</td>
</tr>
<tr>
<td>expma_12_hfq</td>
<td>float</td>
<td>Y</td>
<td>EMA指数平均数指标-CLOSE, N1=12, N2=50</td>
</tr>
<tr>
<td>expma_12_qfq</td>
<td>float</td>
<td>Y</td>
<td>EMA指数平均数指标-CLOSE, N1=12, N2=50</td>
</tr>
<tr>
<td>expma_50_bfq</td>
<td>float</td>
<td>Y</td>
<td>EMA指数平均数指标-CLOSE, N1=12, N2=50</td>
</tr>
<tr>
<td>expma_50_hfq</td>
<td>float</td>
<td>Y</td>
<td>EMA指数平均数指标-CLOSE, N1=12, N2=50</td>
</tr>
<tr>
<td>expma_50_qfq</td>
<td>float</td>
<td>Y</td>
<td>EMA指数平均数指标-CLOSE, N1=12, N2=50</td>
</tr>
<tr>
<td>kdj_bfq</td>
<td>float</td>
<td>Y</td>
<td>KDJ指标-CLOSE, HIGH, LOW, N=9, M1=3, M2=3</td>
</tr>
<tr>
<td>kdj_hfq</td>
<td>float</td>
<td>Y</td>
<td>KDJ指标-CLOSE, HIGH, LOW, N=9, M1=3, M2=3</td>
</tr>
<tr>
<td>kdj_qfq</td>
<td>float</td>
<td>Y</td>
<td>KDJ指标-CLOSE, HIGH, LOW, N=9, M1=3, M2=3</td>
</tr>
<tr>
<td>kdj_d_bfq</td>
<td>float</td>
<td>Y</td>
<td>KDJ指标-CLOSE, HIGH, LOW, N=9, M1=3, M2=3</td>
</tr>
<tr>
<td>kdj_d_hfq</td>
<td>float</td>
<td>Y</td>
<td>KDJ指标-CLOSE, HIGH, LOW, N=9, M1=3, M2=3</td>
</tr>
<tr>
<td>kdj_d_qfq</td>
<td>float</td>
<td>Y</td>
<td>KDJ指标-CLOSE, HIGH, LOW, N=9, M1=3, M2=3</td>
</tr>
<tr>
<td>kdj_k_bfq</td>
<td>float</td>
<td>Y</td>
<td>KDJ指标-CLOSE, HIGH, LOW, N=9, M1=3, M2=3</td>
</tr>
<tr>
<td>kdj_k_hfq</td>
<td>float</td>
<td>Y</td>
<td>KDJ指标-CLOSE, HIGH, LOW, N=9, M1=3, M2=3</td>
</tr>
<tr>
<td>kdj_k_qfq</td>
<td>float</td>
<td>Y</td>
<td>KDJ指标-CLOSE, HIGH, LOW, N=9, M1=3, M2=3</td>
</tr>
<tr>
<td>ktn_down_bfq</td>
<td>float</td>
<td>Y</td>
<td>肯特纳交易通道, N选20日，ATR选10日-CLOSE, HIGH, LOW, N=20, M=10</td>
</tr>
<tr>
<td>ktn_down_hfq</td>
<td>float</td>
<td>Y</td>
<td>肯特纳交易通道, N选20日，ATR选10日-CLOSE, HIGH, LOW, N=20, M=10</td>
</tr>
<tr>
<td>ktn_down_qfq</td>
<td>float</td>
<td>Y</td>
<td>肯特纳交易通道, N选20日，ATR选10日-CLOSE, HIGH, LOW, N=20, M=10</td>
</tr>
<tr>
<td>ktn_mid_bfq</td>
<td>float</td>
<td>Y</td>
<td>肯特纳交易通道, N选20日，ATR选10日-CLOSE, HIGH, LOW, N=20, M=10</td>
</tr>
<tr>
<td>ktn_mid_hfq</td>
<td>float</td>
<td>Y</td>
<td>肯特纳交易通道, N选20日，ATR选10日-CLOSE, HIGH, LOW, N=20, M=10</td>
</tr>
<tr>
<td>ktn_mid_qfq</td>
<td>float</td>
<td>Y</td>
<td>肯特纳交易通道, N选20日，ATR选10日-CLOSE, HIGH, LOW, N=20, M=10</td>
</tr>
<tr>
<td>ktn_upper_bfq</td>
<td>float</td>
<td>Y</td>
<td>肯特纳交易通道, N选20日，ATR选10日-CLOSE, HIGH, LOW, N=20, M=10</td>
</tr>
<tr>
<td>ktn_upper_hfq</td>
<td>float</td>
<td>Y</td>
<td>肯特纳交易通道, N选20日，ATR选10日-CLOSE, HIGH, LOW, N=20, M=10</td>
</tr>
<tr>
<td>ktn_upper_qfq</td>
<td>float</td>
<td>Y</td>
<td>肯特纳交易通道, N选20日，ATR选10日-CLOSE, HIGH, LOW, N=20, M=10</td>
</tr>
<tr>
<td>lowdays</td>
<td>float</td>
<td>Y</td>
<td>LOWRANGE(LOW)表示当前最低价是近多少周期内最低价的最小值</td>
</tr>
<tr>
<td>topdays</td>
<td>float</td>
<td>Y</td>
<td>TOPRANGE(HIGH)表示当前最高价是近多少周期内最高价的最大值</td>
</tr>
<tr>
<td>ma_bfq_10</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=10</td>
</tr>
<tr>
<td>ma_bfq_20</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=20</td>
</tr>
<tr>
<td>ma_bfq_250</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=250</td>
</tr>
<tr>
<td>ma_bfq_30</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=30</td>
</tr>
<tr>
<td>ma_bfq_5</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=5</td>
</tr>
<tr>
<td>ma_bfq_60</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=60</td>
</tr>
<tr>
<td>ma_bfq_90</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=90</td>
</tr>
<tr>
<td>ma_hfq_10</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=10</td>
</tr>
<tr>
<td>ma_hfq_20</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=20</td>
</tr>
<tr>
<td>ma_hfq_250</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=250</td>
</tr>
<tr>
<td>ma_hfq_30</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=30</td>
</tr>
<tr>
<td>ma_hfq_5</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=5</td>
</tr>
<tr>
<td>ma_hfq_60</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=60</td>
</tr>
<tr>
<td>ma_hfq_90</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=90</td>
</tr>
<tr>
<td>ma_qfq_10</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=10</td>
</tr>
<tr>
<td>ma_qfq_20</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=20</td>
</tr>
<tr>
<td>ma_qfq_250</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=250</td>
</tr>
<tr>
<td>ma_qfq_30</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=30</td>
</tr>
<tr>
<td>ma_qfq_5</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=5</td>
</tr>
<tr>
<td>ma_qfq_60</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=60</td>
</tr>
<tr>
<td>ma_qfq_90</td>
<td>float</td>
<td>Y</td>
<td>简单移动平均-N=90</td>
</tr>
<tr>
<td>macd_bfq</td>
<td>float</td>
<td>Y</td>
<td>MACD指标-CLOSE, SHORT=12, LONG=26, M=9</td>
</tr>
<tr>
<td>macd_hfq</td>
<td>float</td>
<td>Y</td>
<td>MACD指标-CLOSE, SHORT=12, LONG=26, M=9</td>
</tr>
<tr>
<td>macd_qfq</td>
<td>float</td>
<td>Y</td>
<td>MACD指标-CLOSE, SHORT=12, LONG=26, M=9</td>
</tr>
<tr>
<td>macd_dea_bfq</td>
<td>float</td>
<td>Y</td>
<td>MACD指标-CLOSE, SHORT=12, LONG=26, M=9</td>
</tr>
<tr>
<td>macd_dea_hfq</td>
<td>float</td>
<td>Y</td>
<td>MACD指标-CLOSE, SHORT=12, LONG=26, M=9</td>
</tr>
<tr>
<td>macd_dea_qfq</td>
<td>float</td>
<td>Y</td>
<td>MACD指标-CLOSE, SHORT=12, LONG=26, M=9</td>
</tr>
<tr>
<td>macd_dif_bfq</td>
<td>float</td>
<td>Y</td>
<td>MACD指标-CLOSE, SHORT=12, LONG=26, M=9</td>
</tr>
<tr>
<td>macd_dif_hfq</td>
<td>float</td>
<td>Y</td>
<td>MACD指标-CLOSE, SHORT=12, LONG=26, M=9</td>
</tr>
<tr>
<td>macd_dif_qfq</td>
<td>float</td>
<td>Y</td>
<td>MACD指标-CLOSE, SHORT=12, LONG=26, M=9</td>
</tr>
<tr>
<td>mass_bfq</td>
<td>float</td>
<td>Y</td>
<td>梅斯线-HIGH, LOW, N1=9, N2=25, M=6</td>
</tr>
<tr>
<td>mass_hfq</td>
<td>float</td>
<td>Y</td>
<td>梅斯线-HIGH, LOW, N1=9, N2=25, M=6</td>
</tr>
<tr>
<td>mass_qfq</td>
<td>float</td>
<td>Y</td>
<td>梅斯线-HIGH, LOW, N1=9, N2=25, M=6</td>
</tr>
<tr>
<td>ma_mass_bfq</td>
<td>float</td>
<td>Y</td>
<td>梅斯线-HIGH, LOW, N1=9, N2=25, M=6</td>
</tr>
<tr>
<td>ma_mass_hfq</td>
<td>float</td>
<td>Y</td>
<td>梅斯线-HIGH, LOW, N1=9, N2=25, M=6</td>
</tr>
<tr>
<td>ma_mass_qfq</td>
<td>float</td>
<td>Y</td>
<td>梅斯线-HIGH, LOW, N1=9, N2=25, M=6</td>
</tr>
<tr>
<td>mfi_bfq</td>
<td>float</td>
<td>Y</td>
<td>MFI指标是成交量的RSI指标-CLOSE, HIGH, LOW, VOL, N=14</td>
</tr>
<tr>
<td>mfi_hfq</td>
<td>float</td>
<td>Y</td>
<td>MFI指标是成交量的RSI指标-CLOSE, HIGH, LOW, VOL, N=14</td>
</tr>
<tr>
<td>mfi_qfq</td>
<td>float</td>
<td>Y</td>
<td>MFI指标是成交量的RSI指标-CLOSE, HIGH, LOW, VOL, N=14</td>
</tr>
<tr>
<td>mtm_bfq</td>
<td>float</td>
<td>Y</td>
<td>动量指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>mtm_hfq</td>
<td>float</td>
<td>Y</td>
<td>动量指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>mtm_qfq</td>
<td>float</td>
<td>Y</td>
<td>动量指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>mtmma_bfq</td>
<td>float</td>
<td>Y</td>
<td>动量指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>mtmma_hfq</td>
<td>float</td>
<td>Y</td>
<td>动量指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>mtmma_qfq</td>
<td>float</td>
<td>Y</td>
<td>动量指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>obv_bfq</td>
<td>float</td>
<td>Y</td>
<td>能量潮指标-CLOSE, VOL</td>
</tr>
<tr>
<td>obv_hfq</td>
<td>float</td>
<td>Y</td>
<td>能量潮指标-CLOSE, VOL</td>
</tr>
<tr>
<td>obv_qfq</td>
<td>float</td>
<td>Y</td>
<td>能量潮指标-CLOSE, VOL</td>
</tr>
<tr>
<td>psy_bfq</td>
<td>float</td>
<td>Y</td>
<td>投资者对股市涨跌产生心理波动的情绪指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>psy_hfq</td>
<td>float</td>
<td>Y</td>
<td>投资者对股市涨跌产生心理波动的情绪指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>psy_qfq</td>
<td>float</td>
<td>Y</td>
<td>投资者对股市涨跌产生心理波动的情绪指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>psyma_bfq</td>
<td>float</td>
<td>Y</td>
<td>投资者对股市涨跌产生心理波动的情绪指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>psyma_hfq</td>
<td>float</td>
<td>Y</td>
<td>投资者对股市涨跌产生心理波动的情绪指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>psyma_qfq</td>
<td>float</td>
<td>Y</td>
<td>投资者对股市涨跌产生心理波动的情绪指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>roc_bfq</td>
<td>float</td>
<td>Y</td>
<td>变动率指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>roc_hfq</td>
<td>float</td>
<td>Y</td>
<td>变动率指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>roc_qfq</td>
<td>float</td>
<td>Y</td>
<td>变动率指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>maroc_bfq</td>
<td>float</td>
<td>Y</td>
<td>变动率指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>maroc_hfq</td>
<td>float</td>
<td>Y</td>
<td>变动率指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>maroc_qfq</td>
<td>float</td>
<td>Y</td>
<td>变动率指标-CLOSE, N=12, M=6</td>
</tr>
<tr>
<td>rsi_bfq_12</td>
<td>float</td>
<td>Y</td>
<td>RSI指标-CLOSE, N=12</td>
</tr>
<tr>
<td>rsi_bfq_24</td>
<td>float</td>
<td>Y</td>
<td>RSI指标-CLOSE, N=24</td>
</tr>
<tr>
<td>rsi_bfq_6</td>
<td>float</td>
<td>Y</td>
<td>RSI指标-CLOSE, N=6</td>
</tr>
<tr>
<td>rsi_hfq_12</td>
<td>float</td>
<td>Y</td>
<td>RSI指标-CLOSE, N=12</td>
</tr>
<tr>
<td>rsi_hfq_24</td>
<td>float</td>
<td>Y</td>
<td>RSI指标-CLOSE, N=24</td>
</tr>
<tr>
<td>rsi_hfq_6</td>
<td>float</td>
<td>Y</td>
<td>RSI指标-CLOSE, N=6</td>
</tr>
<tr>
<td>rsi_qfq_12</td>
<td>float</td>
<td>Y</td>
<td>RSI指标-CLOSE, N=12</td>
</tr>
<tr>
<td>rsi_qfq_24</td>
<td>float</td>
<td>Y</td>
<td>RSI指标-CLOSE, N=24</td>
</tr>
<tr>
<td>rsi_qfq_6</td>
<td>float</td>
<td>Y</td>
<td>RSI指标-CLOSE, N=6</td>
</tr>
<tr>
<td>taq_down_bfq</td>
<td>float</td>
<td>Y</td>
<td>唐安奇通道(海龟)交易指标-HIGH, LOW, 20</td>
</tr>
<tr>
<td>taq_down_hfq</td>
<td>float</td>
<td>Y</td>
<td>唐安奇通道(海龟)交易指标-HIGH, LOW, 20</td>
</tr>
<tr>
<td>taq_down_qfq</td>
<td>float</td>
<td>Y</td>
<td>唐安奇通道(海龟)交易指标-HIGH, LOW, 20</td>
</tr>
<tr>
<td>taq_mid_bfq</td>
<td>float</td>
<td>Y</td>
<td>唐安奇通道(海龟)交易指标-HIGH, LOW, 20</td>
</tr>
<tr>
<td>taq_mid_hfq</td>
<td>float</td>
<td>Y</td>
<td>唐安奇通道(海龟)交易指标-HIGH, LOW, 20</td>
</tr>
<tr>
<td>taq_mid_qfq</td>
<td>float</td>
<td>Y</td>
<td>唐安奇通道(海龟)交易指标-HIGH, LOW, 20</td>
</tr>
<tr>
<td>taq_up_bfq</td>
<td>float</td>
<td>Y</td>
<td>唐安奇通道(海龟)交易指标-HIGH, LOW, 20</td>
</tr>
<tr>
<td>taq_up_hfq</td>
<td>float</td>
<td>Y</td>
<td>唐安奇通道(海龟)交易指标-HIGH, LOW, 20</td>
</tr>
<tr>
<td>taq_up_qfq</td>
<td>float</td>
<td>Y</td>
<td>唐安奇通道(海龟)交易指标-HIGH, LOW, 20</td>
</tr>
<tr>
<td>trix_bfq</td>
<td>float</td>
<td>Y</td>
<td>三重指数平滑平均线-CLOSE, M1=12, M2=20</td>
</tr>
<tr>
<td>trix_hfq</td>
<td>float</td>
<td>Y</td>
<td>三重指数平滑平均线-CLOSE, M1=12, M2=20</td>
</tr>
<tr>
<td>trix_qfq</td>
<td>float</td>
<td>Y</td>
<td>三重指数平滑平均线-CLOSE, M1=12, M2=20</td>
</tr>
<tr>
<td>trma_bfq</td>
<td>float</td>
<td>Y</td>
<td>三重指数平滑平均线-CLOSE, M1=12, M2=20</td>
</tr>
<tr>
<td>trma_hfq</td>
<td>float</td>
<td>Y</td>
<td>三重指数平滑平均线-CLOSE, M1=12, M2=20</td>
</tr>
<tr>
<td>trma_qfq</td>
<td>float</td>
<td>Y</td>
<td>三重指数平滑平均线-CLOSE, M1=12, M2=20</td>
</tr>
<tr>
<td>vr_bfq</td>
<td>float</td>
<td>Y</td>
<td>VR容量比率-CLOSE, VOL, M1=26</td>
</tr>
<tr>
<td>vr_hfq</td>
<td>float</td>
<td>Y</td>
<td>VR容量比率-CLOSE, VOL, M1=26</td>
</tr>
<tr>
<td>vr_qfq</td>
<td>float</td>
<td>Y</td>
<td>VR容量比率-CLOSE, VOL, M1=26</td>
</tr>
<tr>
<td>wr_bfq</td>
<td>float</td>
<td>Y</td>
<td>W&amp;R 威廉指标-CLOSE, HIGH, LOW, N=10, N1=6</td>
</tr>
<tr>
<td>wr_hfq</td>
<td>float</td>
<td>Y</td>
<td>W&amp;R 威廉指标-CLOSE, HIGH, LOW, N=10, N1=6</td>
</tr>
<tr>
<td>wr_qfq</td>
<td>float</td>
<td>Y</td>
<td>W&amp;R 威廉指标-CLOSE, HIGH, LOW, N=10, N1=6</td>
</tr>
<tr>
<td>wr1_bfq</td>
<td>float</td>
<td>Y</td>
<td>W&amp;R 威廉指标-CLOSE, HIGH, LOW, N=10, N1=6</td>
</tr>
<tr>
<td>wr1_hfq</td>
<td>float</td>
<td>Y</td>
<td>W&amp;R 威廉指标-CLOSE, HIGH, LOW, N=10, N1=6</td>
</tr>
<tr>
<td>wr1_qfq</td>
<td>float</td>
<td>Y</td>
<td>W&amp;R 威廉指标-CLOSE, HIGH, LOW, N=10, N1=6</td>
</tr>
<tr>
<td>xsii_td1_bfq</td>
<td>float</td>
<td>Y</td>
<td>薛斯通道II-CLOSE, HIGH, LOW, N=102, M=7</td>
</tr>
<tr>
<td>xsii_td1_hfq</td>
<td>float</td>
<td>Y</td>
<td>薛斯通道II-CLOSE, HIGH, LOW, N=102, M=7</td>
</tr>
<tr>
<td>xsii_td1_qfq</td>
<td>float</td>
<td>Y</td>
<td>薛斯通道II-CLOSE, HIGH, LOW, N=102, M=7</td>
</tr>
<tr>
<td>xsii_td2_bfq</td>
<td>float</td>
<td>Y</td>
<td>薛斯通道II-CLOSE, HIGH, LOW, N=102, M=7</td>
</tr>
<tr>
<td>xsii_td2_hfq</td>
<td>float</td>
<td>Y</td>
<td>薛斯通道II-CLOSE, HIGH, LOW, N=102, M=7</td>
</tr>
<tr>
<td>xsii_td2_qfq</td>
<td>float</td>
<td>Y</td>
<td>薛斯通道II-CLOSE, HIGH, LOW, N=102, M=7</td>
</tr>
<tr>
<td>xsii_td3_bfq</td>
<td>float</td>
<td>Y</td>
<td>薛斯通道II-CLOSE, HIGH, LOW, N=102, M=7</td>
</tr>
<tr>
<td>xsii_td3_hfq</td>
<td>float</td>
<td>Y</td>
<td>薛斯通道II-CLOSE, HIGH, LOW, N=102, M=7</td>
</tr>
<tr>
<td>xsii_td3_qfq</td>
<td>float</td>
<td>Y</td>
<td>薛斯通道II-CLOSE, HIGH, LOW, N=102, M=7</td>
</tr>
<tr>
<td>xsii_td4_bfq</td>
<td>float</td>
<td>Y</td>
<td>薛斯通道II-CLOSE, HIGH, LOW, N=102, M=7</td>
</tr>
<tr>
<td>xsii_td4_hfq</td>
<td>float</td>
<td>Y</td>
<td>薛斯通道II-CLOSE, HIGH, LOW, N=102, M=7</td>
</tr>
<tr>
<td>xsii_td4_qfq</td>
<td>float</td>
<td>Y</td>
<td>薛斯通道II-CLOSE, HIGH, LOW, N=102, M=7</td>
</tr>
</tbody></table>

### reference/接口文档/股票技术面因子.md

# 股票技术面因子

**文档ID**: 296
**原始链接**: https://tushare.pro/document/2?doc_id=296

---

## 股票技术因子（量化因子）

接口：stk_factor描述：获取股票每日技术面因子数据，用于跟踪股票当前走势情况，数据由Tushare社区自产，覆盖全历史限量：单次最大10000条，可以循环或者分页提取积分：5000积分每分钟可以请求100次，8000积分以上每分钟500次，具体请参阅积分获取办法

```
注：
1、本接口的前复权行情是从最新一个交易日开始往前复权，是历史当日的数据快照数据不更新
2、pro_bar接口的前复权是动态复权，即以end_date参数开始往前复权，与本接口会存在不一致的可能
3、本接口技术指标都是基于前复权价格计算

```

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期 （yyyymmdd，下同）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘价</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低价</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>昨收价</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>Y</td>
<td>涨跌额</td>
</tr>
<tr>
<td>pct_change</td>
<td>float</td>
<td>Y</td>
<td>涨跌幅</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>成交量 （手）</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交额 （千元）</td>
</tr>
<tr>
<td>adj_factor</td>
<td>float</td>
<td>Y</td>
<td>复权因子</td>
</tr>
<tr>
<td>open_hfq</td>
<td>float</td>
<td>Y</td>
<td>开盘价后复权</td>
</tr>
<tr>
<td>open_qfq</td>
<td>float</td>
<td>Y</td>
<td>开盘价前复权</td>
</tr>
<tr>
<td>close_hfq</td>
<td>float</td>
<td>Y</td>
<td>收盘价后复权</td>
</tr>
<tr>
<td>close_qfq</td>
<td>float</td>
<td>Y</td>
<td>收盘价前复权</td>
</tr>
<tr>
<td>high_hfq</td>
<td>float</td>
<td>Y</td>
<td>最高价后复权</td>
</tr>
<tr>
<td>high_qfq</td>
<td>float</td>
<td>Y</td>
<td>最高价前复权</td>
</tr>
<tr>
<td>low_hfq</td>
<td>float</td>
<td>Y</td>
<td>最低价后复权</td>
</tr>
<tr>
<td>low_qfq</td>
<td>float</td>
<td>Y</td>
<td>最低价前复权</td>
</tr>
<tr>
<td>pre_close_hfq</td>
<td>float</td>
<td>Y</td>
<td>昨收价后复权</td>
</tr>
<tr>
<td>pre_close_qfq</td>
<td>float</td>
<td>Y</td>
<td>昨收价前复权</td>
</tr>
<tr>
<td>macd_dif</td>
<td>float</td>
<td>Y</td>
<td>MCAD_DIF (基于前复权价格计算，下同)</td>
</tr>
<tr>
<td>macd_dea</td>
<td>float</td>
<td>Y</td>
<td>MCAD_DEA</td>
</tr>
<tr>
<td>macd</td>
<td>float</td>
<td>Y</td>
<td>MCAD</td>
</tr>
<tr>
<td>kdj_k</td>
<td>float</td>
<td>Y</td>
<td>KDJ_K</td>
</tr>
<tr>
<td>kdj_d</td>
<td>float</td>
<td>Y</td>
<td>KDJ_D</td>
</tr>
<tr>
<td>kdj_j</td>
<td>float</td>
<td>Y</td>
<td>KDJ_J</td>
</tr>
<tr>
<td>rsi_6</td>
<td>float</td>
<td>Y</td>
<td>RSI_6</td>
</tr>
<tr>
<td>rsi_12</td>
<td>float</td>
<td>Y</td>
<td>RSI_12</td>
</tr>
<tr>
<td>rsi_24</td>
<td>float</td>
<td>Y</td>
<td>RSI_24</td>
</tr>
<tr>
<td>boll_upper</td>
<td>float</td>
<td>Y</td>
<td>BOLL_UPPER</td>
</tr>
<tr>
<td>boll_mid</td>
<td>float</td>
<td>Y</td>
<td>BOLL_MID</td>
</tr>
<tr>
<td>boll_lower</td>
<td>float</td>
<td>Y</td>
<td>BOLL_LOWER</td>
</tr>
<tr>
<td>cci</td>
<td>float</td>
<td>Y</td>
<td>CCI</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

df = pro.stk_factor(ts_code='600000.SH', start_date='20220501', end_date='20220520', fields='ts_code,trade_date,macd,kdj_k,kdj_d,kdj_j')

```

数据样例

```
       ts_code trade_date   macd   kdj_k   kdj_d   kdj_j
0   600000.SH   20220520   0.027  72.966  64.718   89.46
1   600000.SH   20220519   0.015  63.615  60.594  69.656
2   600000.SH   20220518   0.023  67.645  59.084  84.766
3   600000.SH   20220517   0.025  68.134  54.804  94.794
4   600000.SH   20220516   0.014  60.309  48.139  84.649
5   600000.SH   20220513   0.006  55.328  42.054  81.877
6   600000.SH   20220512  -0.022  37.046  35.417  40.306
7   600000.SH   20220511  -0.027  33.948  34.602   32.64
8   600000.SH   20220510   -0.03  30.652  34.929  22.098
9   600000.SH   20220509  -0.029  28.029  37.067   9.952
10  600000.SH   20220506  -0.018  37.498  41.587  29.321
11  600000.SH   20220505  -0.004  48.139  43.631  57.155

```

### reference/接口文档/股票收盘集合竞价数据.md

# 股票收盘集合竞价数据

**文档ID**: 354
**原始链接**: https://tushare.pro/document/2?doc_id=354

---

## 股票收盘集合竞价数据

接口：stk_auction_c描述：股票收盘15:00集合竞价数据，每天盘后更新限量：单次请求最大返回10000行数据，可根据日期循环权限：开通了股票分钟权限后可获得本接口权限，具体参考权限说明

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期(YYYYMMDD)</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期(YYYYMMDD)</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期(YYYYMMDD)</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘集合竞价收盘价</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>收盘集合竞价开盘价</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>收盘集合竞价最高价</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>收盘集合竞价最低价</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>收盘集合竞价成交量</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>收盘集合竞价成交额</td>
</tr>
<tr>
<td>vwap</td>
<td>float</td>
<td>Y</td>
<td>收盘集合竞价均价</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

df=pro.stk_auction_c(trade_date='20241122')

```

数据样例

```
      ts_code     trade_date close  ...   vol        amount      vwap
0     603102.SH   20241122  36.16  ...    557900.0   20347168.0  36.471
1     600696.SH   20241122  13.91  ...   3600489.0   50550184.0  14.040
2     600769.SH   20241122  12.75  ...   7940892.0  102510940.0  12.909
3     601900.SH   20241122  14.91  ...   6348300.0   95537632.0  15.049
4     600502.SH   20241122   4.88  ...   9718900.0   47690748.0   4.907
...         ...        ...    ...  ...         ...          ...     ...
5719  300504.SZ   20241122  16.34  ...   2037000.0   33653784.0  16.521
5720  300535.SZ   20241122  14.45  ...    638735.0    9340342.0  14.623
5721  300588.SZ   20241122  15.39  ...   3232050.0   50313180.0  15.567
5722  300592.SZ   20241122  14.43  ...   9910880.0  143872140.0  14.517
5723  300657.SZ   20241122  21.13  ...  10916225.0  235013090.0  21.529

```

### reference/接口文档/股票曾用名.md

# 股票曾用名

**文档ID**: 100
**原始链接**: https://tushare.pro/document/2?doc_id=100

---

## 股票曾用名

接口：namechange描述：历史名称变更记录

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS代码</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>公告开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>公告结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认输出</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>证券名称</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>Y</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>Y</td>
<td>结束日期</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>Y</td>
<td>公告日期</td>
</tr>
<tr>
<td>change_reason</td>
<td>str</td>
<td>Y</td>
<td>变更原因</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

df = pro.namechange(ts_code='600848.SH', fields='ts_code,name,start_date,end_date,change_reason')

```

数据样例

```
    ts_code    name    start_date   end_date      change_reason
0  600848.SH   上海临港   20151118      None         改名
1  600848.SH   自仪股份   20070514  20151117         撤销ST
2  600848.SH   ST自仪     20061026  20070513         完成股改
3  600848.SH   SST自仪   20061009  20061025        未股改加S
4  600848.SH   ST自仪     20010508  20061008         ST
5  600848.SH   自仪股份  19940324  20010507         其他
```

### reference/接口文档/融资融券交易明细.md

# 融资融券交易明细

**文档ID**: 59
**原始链接**: https://tushare.pro/document/2?doc_id=59

---

## 融资融券交易明细

接口：margin_detail描述：获取沪深两市每日融资融券明细限量：单次请求最大返回6000行数据，可根据日期循环权限：2000积分可获得本接口权限，积分越高权限越大，具体参考权限说明

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（格式：YYYYMMDD，下同）</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS代码</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>交易日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>TS股票代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>股票名称 （20190910后有数据）</td>
</tr>
<tr>
<td>rzye</td>
<td>float</td>
<td>融资余额(元)</td>
</tr>
<tr>
<td>rqye</td>
<td>float</td>
<td>融券余额(元)</td>
</tr>
<tr>
<td>rzmre</td>
<td>float</td>
<td>融资买入额(元)</td>
</tr>
<tr>
<td>rqyl</td>
<td>float</td>
<td>融券余量（股）</td>
</tr>
<tr>
<td>rzche</td>
<td>float</td>
<td>融资偿还额(元)</td>
</tr>
<tr>
<td>rqchl</td>
<td>float</td>
<td>融券偿还量(股)</td>
</tr>
<tr>
<td>rqmcl</td>
<td>float</td>
<td>融券卖出量(股,份,手)</td>
</tr>
<tr>
<td>rzrqye</td>
<td>float</td>
<td>融资融券余额(元)</td>
</tr>
</tbody></table>
接口使用

```

pro = ts.pro_api()

df = pro.margin_detail(trade_date='20180802')

```

或者

```

df = pro.query('margin_detail', trade_date='20180802')

```

数据样例

```
    trade_date    ts_code          rzye        rqye        rzmre       rqyl  \
0     20180802  000001.SZ  4.430811e+09   8238210.0   78800436.0   921500.0   
1     20180802  000002.SZ  2.613071e+09  30772020.0  186176338.0  1439290.0   
2     20180802  000006.SZ  8.214685e+08   1008250.0   15199626.0   185000.0   
3     20180802  000009.SZ  1.318175e+09     74451.0    8010979.0    15674.0   
4     20180802  000012.SZ  6.422077e+08    190201.0    7831261.0    38347.0   
5     20180802  000022.SZ  1.891423e+08   1761368.0    8868547.0    99400.0   
6     20180802  000027.SZ  3.583209e+08    104157.0    4235209.0    21300.0   
7     20180802  000028.SZ  2.885056e+08    524656.0    4737219.0    12100.0   
8     20180802  000030.SZ  1.076096e+08    965944.0    2717503.0   200820.0   
9     20180802  000031.SZ  5.659868e+08     90675.0    2056441.0    15500.0   
10    20180802  000036.SZ  3.974383e+08    620420.0    5980093.0   110199.0   
11    20180802  000039.SZ  1.047953e+09   2519010.0   17651054.0   215300.0   
12    20180802  000043.SZ  3.496989e+08     14532.0    2299872.0     2100.0   
13    20180802  000046.SZ  7.221042e+08   2208480.0   17142811.0   344000.0   
14    20180802  000049.SZ  3.914922e+08   1795218.0   12595082.0    65783.0   
15    20180802  000050.SZ  1.884433e+09    517992.0   51120876.0    38200.0   
16    20180802  000059.SZ  7.077480e+08    587805.0   49392632.0    78900.0   
17    20180802  000060.SZ  1.425264e+09   2372025.0   21992232.0   520181.0   
18    20180802  000061.SZ  6.317999e+08    547716.0    5760238.0   105128.0   
19    20180802  000062.SZ  5.627777e+08    795577.0    3060551.0    39191.0   
20    20180802  000063.SZ  2.581872e+09   3873697.0  194982814.0   276101.0   

           rzche     rqchl      rqmcl        rzrqye  
0    147005397.0  544400.0   260000.0  4.439049e+09  
1    133408689.0  437600.0   516700.0  2.643843e+09  
2     16084617.0   90000.0      100.0  8.224767e+08  
3     11337406.0   80000.0     2000.0  1.318249e+09  
4      8260616.0       0.0    26700.0  6.423979e+08  
5      8464082.0   10000.0    19400.0  1.909037e+08  
6      2999201.0   21700.0        0.0  3.584250e+08  
7      4526179.0    4400.0        0.0  2.890302e+08  
8      1906548.0   14140.0   171700.0  1.085755e+08  
9      4193433.0   37600.0     7500.0  5.660775e+08  
10     5291427.0       0.0        0.0  3.980587e+08  
11    24101032.0    1700.0    33900.0  1.050472e+09  
12     2852687.0   17200.0        0.0  3.497134e+08  
13     8927796.0  147100.0    48600.0  7.243127e+08  
14    12113754.0    1800.0    12900.0  3.932874e+08  
15    59634348.0       0.0     8600.0  1.884951e+09  
16    52573324.0       0.0    69700.0  7.083358e+08  
17    19472310.0  365340.0   458531.0  1.427636e+09  
18     3299825.0    6000.0    46728.0  6.323476e+08  
19     9640216.0    7420.0    32296.0  5.635733e+08  
20   201355327.0   63900.0    10900.0  2.585746e+09 

```

说明

本报表基于证券公司报送的融资融券余额数据汇总生成，其中：本日融资余额(元)=前日融资余额＋本日融资买入-本日融资偿还额本日融券余量(股)=前日融券余量＋本日融券卖出量-本日融券买入量-本日现券偿还量本日融券余额(元)=本日融券余量×本日收盘价本日融资融券余额(元)=本日融资余额＋本日融券余额

单位说明：股（标的证券为股票）、份（标的证券为基金）、手（标的证券为债券）。

2014年9月22日起，“融资融券交易总量”数据包含调出标的证券名单的证券的融资融券余额。

### reference/接口文档/融资融券交易汇总.md

# 融资融券交易汇总

**文档ID**: 58
**原始链接**: https://tushare.pro/document/2?doc_id=58

---

## 融资融券交易汇总

接口：margin描述：获取融资融券每日交易汇总数据限量：单次请求最大返回4000行数据，可根据日期循环权限：2000积分可获得本接口权限，积分越高权限越大，具体参考权限说明

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（格式：YYYYMMDD，下同）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
<tr>
<td>exchange_id</td>
<td>str</td>
<td>N</td>
<td>交易所代码（SSE上交所SZSE深交所BSE北交所）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>交易日期</td>
</tr>
<tr>
<td>exchange_id</td>
<td>str</td>
<td>交易所代码（SSE上交所SZSE深交所BSE北交所）</td>
</tr>
<tr>
<td>rzye</td>
<td>float</td>
<td>融资余额(元)</td>
</tr>
<tr>
<td>rzmre</td>
<td>float</td>
<td>融资买入额(元)</td>
</tr>
<tr>
<td>rzche</td>
<td>float</td>
<td>融资偿还额(元)</td>
</tr>
<tr>
<td>rqye</td>
<td>float</td>
<td>融券余额(元)</td>
</tr>
<tr>
<td>rqmcl</td>
<td>float</td>
<td>融券卖出量(股,份,手)</td>
</tr>
<tr>
<td>rzrqye</td>
<td>float</td>
<td>融资融券余额(元)</td>
</tr>
<tr>
<td>rqyl</td>
<td>float</td>
<td>融券余量(股,份,手)</td>
</tr>
</tbody></table>
接口使用

```

pro = ts.pro_api()

df = pro.margin(trade_date='20180802')

```

或者

```

df = pro.query('margin', trade_date='20180802', exchange_id='SSE')

```

数据样例

```
  trade_date exchange_id          rzye         rzmre         rzche  \
0   20180802        SZSE  3.495054e+11  1.347549e+10  1.463921e+10   
1   20180802         SSE  5.311746e+11  1.484584e+10  1.573947e+10   

           rqye       rqmcl        rzrqye  
0  1.083380e+09  24418046.0  3.505888e+11  
1  6.029618e+09  83721012.0  5.372042e+11  

```

说明融资融券数据从证券交易所网站直接获取，提供了有记录以来的全部汇总和明细数据。根据交所网站提示：数据根据券商申报的数据汇总，由券商保证数据的真实、完整、准确。

其中：本日融资余额(元)=前日融资余额＋本日融资买入-本日融资偿还额本日融券余量(股)=前日融券余量＋本日融券卖出量-本日融券买入量-本日现券偿还量本日融券余额(元)=本日融券余量×本日收盘价本日融资融券余额(元)=本日融资余额＋本日融券余额

2014年9月22日起，“融资融券交易总量”数据包含调出标的证券名单的证券的融资融券余额

### reference/接口文档/融资融券标的(盘前).md

# 融资融券标的（盘前）

**文档ID**: 326
**原始链接**: https://tushare.pro/document/2?doc_id=326

---

## 融资融券标的（盘前更新）

接口：margin_secs描述：获取沪深京三大交易所融资融券标的（包括ETF），每天盘前更新限量：单次最大6000行数据，可根据股票代码、交易日期、交易所代码循环提取积分：2000积分可调取，5000积分无总量限制，积分越高权限越大，具体参考权限说明

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>标的代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>N</td>
<td>交易所（SSE上交所 SZSE深交所 BSE北交所）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>标的代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>标的名称</td>
</tr>
<tr>
<td>exchange</td>
<td>str</td>
<td>Y</td>
<td>交易所</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

#获取2024年4月17日上交所融资融券标的
df = pro.margin_secs(trade_date='20240417', exchange='SSE')

```

数据样例

```
    trade_date     ts_code      name exchange
0      20240417  510050 .SH    50ETF       SSE
1      20240417  510100 .SH  SZ50ETF       SSE
2      20240417  510150 .SH    消费ETF       SSE
3      20240417  510180 .SH   180ETF       SSE
4      20240417  510210 .SH    综指ETF       SSE
...         ...         ...       ...      ...
1781   20240417  688799 .SH     华纳药厂       SSE
1782   20240417  688800 .SH      瑞可达       SSE
1783   20240417  688819 .SH     天能股份       SSE
1784   20240417  688981 .SH     中芯国际       SSE
1785   20240417  689009 .SH     九号公司       SSE

```

### reference/接口文档/财务审计意见.md

# 财务审计意见

**文档ID**: 80
**原始链接**: https://tushare.pro/document/2?doc_id=80

---

## 财务审计意见

接口：fina_audit描述：获取上市公司定期财务审计意见数据权限：用户需要至少500积分才可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>N</td>
<td>公告日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>公告开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>公告结束日期</td>
</tr>
<tr>
<td>period</td>
<td>str</td>
<td>N</td>
<td>报告期(每个季度最后一天的日期,比如20171231表示年报)</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>TS股票代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>公告日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>报告期</td>
</tr>
<tr>
<td>audit_result</td>
<td>str</td>
<td>审计结果</td>
</tr>
<tr>
<td>audit_fees</td>
<td>float</td>
<td>审计总费用（元）</td>
</tr>
<tr>
<td>audit_agency</td>
<td>str</td>
<td>会计事务所</td>
</tr>
<tr>
<td>audit_sign</td>
<td>str</td>
<td>签字会计师</td>
</tr>
</tbody></table>
接口使用

```

pro = ts.pro_api()

df = pro.fina_audit(ts_code='600000.SH', start_date='20100101', end_date='20180808')

```

数据示例

```
      ts_code  ann_date  end_date        audit_result  audit_agency                audit_sign
0  600000.SH  20180428  20171231      标准无保留意见  普华永道中天会计师事务所      周章,张武
1  600000.SH  20170401  20161231      标准无保留意见  普华永道中天会计师事务所      周章,张武
2  600000.SH  20160407  20151231      标准无保留意见  普华永道中天会计师事务所      胡亮,张武
3  600000.SH  20150319  20141231      标准无保留意见  普华永道中天会计师事务所      胡亮,张武
4  600000.SH  20140320  20131231      标准无保留意见  普华永道中天会计师事务所      胡亮,周章
5  600000.SH  20130314  20121231      标准无保留意见  普华永道中天会计师事务所      胡亮,周章
6  600000.SH  20120316  20111231      标准无保留意见  普华永道中天会计师事务所      胡亮,周章
7  600000.SH  20110330  20101231      标准无保留意见    安永华明会计师事务所    严盛炜,周明骏
8  600000.SH  20100830  20100630      标准无保留意见    安永华明会计师事务所    严盛炜,周明骏
9  600000.SH  20100407  20091231      标准无保留意见    安永华明会计师事务所    严盛炜,周明骏
```

### reference/接口文档/财务指标数据.md

# 财务指标数据

**文档ID**: 79
**原始链接**: https://tushare.pro/document/2?doc_id=79

---

## 财务指标数据

接口：fina_indicator，可以通过数据工具调试和查看数据。描述：获取上市公司财务指标数据，为避免服务器压力，现阶段每次请求最多返回100条记录，可通过设置日期多次请求获取更多数据。权限：用户需要至少2000积分才可以调取，具体请参阅积分获取办法提示：当前接口只能按单只股票获取其历史数据，如果需要获取某一季度全部上市公司数据，请使用fina_indicator_vip接口（参数一致），需积攒5000积分。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS股票代码,e.g. 600001.SH/000001.SZ</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>N</td>
<td>公告日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>报告期开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>报告期结束日期</td>
</tr>
<tr>
<td>period</td>
<td>str</td>
<td>N</td>
<td>报告期(每个季度最后一天的日期,比如20171231表示年报)</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>Y</td>
<td>公告日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>Y</td>
<td>报告期</td>
</tr>
<tr>
<td>eps</td>
<td>float</td>
<td>Y</td>
<td>基本每股收益</td>
</tr>
<tr>
<td>dt_eps</td>
<td>float</td>
<td>Y</td>
<td>稀释每股收益</td>
</tr>
<tr>
<td>total_revenue_ps</td>
<td>float</td>
<td>Y</td>
<td>每股营业总收入</td>
</tr>
<tr>
<td>revenue_ps</td>
<td>float</td>
<td>Y</td>
<td>每股营业收入</td>
</tr>
<tr>
<td>capital_rese_ps</td>
<td>float</td>
<td>Y</td>
<td>每股资本公积</td>
</tr>
<tr>
<td>surplus_rese_ps</td>
<td>float</td>
<td>Y</td>
<td>每股盈余公积</td>
</tr>
<tr>
<td>undist_profit_ps</td>
<td>float</td>
<td>Y</td>
<td>每股未分配利润</td>
</tr>
<tr>
<td>extra_item</td>
<td>float</td>
<td>Y</td>
<td>非经常性损益</td>
</tr>
<tr>
<td>profit_dedt</td>
<td>float</td>
<td>Y</td>
<td>扣除非经常性损益后的净利润（扣非净利润）</td>
</tr>
<tr>
<td>gross_margin</td>
<td>float</td>
<td>Y</td>
<td>毛利</td>
</tr>
<tr>
<td>current_ratio</td>
<td>float</td>
<td>Y</td>
<td>流动比率</td>
</tr>
<tr>
<td>quick_ratio</td>
<td>float</td>
<td>Y</td>
<td>速动比率</td>
</tr>
<tr>
<td>cash_ratio</td>
<td>float</td>
<td>Y</td>
<td>保守速动比率</td>
</tr>
<tr>
<td>invturn_days</td>
<td>float</td>
<td>N</td>
<td>存货周转天数</td>
</tr>
<tr>
<td>arturn_days</td>
<td>float</td>
<td>N</td>
<td>应收账款周转天数</td>
</tr>
<tr>
<td>inv_turn</td>
<td>float</td>
<td>N</td>
<td>存货周转率</td>
</tr>
<tr>
<td>ar_turn</td>
<td>float</td>
<td>Y</td>
<td>应收账款周转率</td>
</tr>
<tr>
<td>ca_turn</td>
<td>float</td>
<td>Y</td>
<td>流动资产周转率</td>
</tr>
<tr>
<td>fa_turn</td>
<td>float</td>
<td>Y</td>
<td>固定资产周转率</td>
</tr>
<tr>
<td>assets_turn</td>
<td>float</td>
<td>Y</td>
<td>总资产周转率</td>
</tr>
<tr>
<td>op_income</td>
<td>float</td>
<td>Y</td>
<td>经营活动净收益</td>
</tr>
<tr>
<td>valuechange_income</td>
<td>float</td>
<td>N</td>
<td>价值变动净收益</td>
</tr>
<tr>
<td>interst_income</td>
<td>float</td>
<td>N</td>
<td>利息费用</td>
</tr>
<tr>
<td>daa</td>
<td>float</td>
<td>N</td>
<td>折旧与摊销</td>
</tr>
<tr>
<td>ebit</td>
<td>float</td>
<td>Y</td>
<td>息税前利润</td>
</tr>
<tr>
<td>ebitda</td>
<td>float</td>
<td>Y</td>
<td>息税折旧摊销前利润</td>
</tr>
<tr>
<td>fcff</td>
<td>float</td>
<td>Y</td>
<td>企业自由现金流量</td>
</tr>
<tr>
<td>fcfe</td>
<td>float</td>
<td>Y</td>
<td>股权自由现金流量</td>
</tr>
<tr>
<td>current_exint</td>
<td>float</td>
<td>Y</td>
<td>无息流动负债</td>
</tr>
<tr>
<td>noncurrent_exint</td>
<td>float</td>
<td>Y</td>
<td>无息非流动负债</td>
</tr>
<tr>
<td>interestdebt</td>
<td>float</td>
<td>Y</td>
<td>带息债务</td>
</tr>
<tr>
<td>netdebt</td>
<td>float</td>
<td>Y</td>
<td>净债务</td>
</tr>
<tr>
<td>tangible_asset</td>
<td>float</td>
<td>Y</td>
<td>有形资产</td>
</tr>
<tr>
<td>working_capital</td>
<td>float</td>
<td>Y</td>
<td>营运资金</td>
</tr>
<tr>
<td>networking_capital</td>
<td>float</td>
<td>Y</td>
<td>营运流动资本</td>
</tr>
<tr>
<td>invest_capital</td>
<td>float</td>
<td>Y</td>
<td>全部投入资本</td>
</tr>
<tr>
<td>retained_earnings</td>
<td>float</td>
<td>Y</td>
<td>留存收益</td>
</tr>
<tr>
<td>diluted2_eps</td>
<td>float</td>
<td>Y</td>
<td>期末摊薄每股收益</td>
</tr>
<tr>
<td>bps</td>
<td>float</td>
<td>Y</td>
<td>每股净资产</td>
</tr>
<tr>
<td>ocfps</td>
<td>float</td>
<td>Y</td>
<td>每股经营活动产生的现金流量净额</td>
</tr>
<tr>
<td>retainedps</td>
<td>float</td>
<td>Y</td>
<td>每股留存收益</td>
</tr>
<tr>
<td>cfps</td>
<td>float</td>
<td>Y</td>
<td>每股现金流量净额</td>
</tr>
<tr>
<td>ebit_ps</td>
<td>float</td>
<td>Y</td>
<td>每股息税前利润</td>
</tr>
<tr>
<td>fcff_ps</td>
<td>float</td>
<td>Y</td>
<td>每股企业自由现金流量</td>
</tr>
<tr>
<td>fcfe_ps</td>
<td>float</td>
<td>Y</td>
<td>每股股东自由现金流量</td>
</tr>
<tr>
<td>netprofit_margin</td>
<td>float</td>
<td>Y</td>
<td>销售净利率</td>
</tr>
<tr>
<td>grossprofit_margin</td>
<td>float</td>
<td>Y</td>
<td>销售毛利率</td>
</tr>
<tr>
<td>cogs_of_sales</td>
<td>float</td>
<td>Y</td>
<td>销售成本率</td>
</tr>
<tr>
<td>expense_of_sales</td>
<td>float</td>
<td>Y</td>
<td>销售期间费用率</td>
</tr>
<tr>
<td>profit_to_gr</td>
<td>float</td>
<td>Y</td>
<td>净利润/营业总收入</td>
</tr>
<tr>
<td>saleexp_to_gr</td>
<td>float</td>
<td>Y</td>
<td>销售费用/营业总收入</td>
</tr>
<tr>
<td>adminexp_of_gr</td>
<td>float</td>
<td>Y</td>
<td>管理费用/营业总收入</td>
</tr>
<tr>
<td>finaexp_of_gr</td>
<td>float</td>
<td>Y</td>
<td>财务费用/营业总收入</td>
</tr>
<tr>
<td>impai_ttm</td>
<td>float</td>
<td>Y</td>
<td>资产减值损失/营业总收入</td>
</tr>
<tr>
<td>gc_of_gr</td>
<td>float</td>
<td>Y</td>
<td>营业总成本/营业总收入</td>
</tr>
<tr>
<td>op_of_gr</td>
<td>float</td>
<td>Y</td>
<td>营业利润/营业总收入</td>
</tr>
<tr>
<td>ebit_of_gr</td>
<td>float</td>
<td>Y</td>
<td>息税前利润/营业总收入</td>
</tr>
<tr>
<td>roe</td>
<td>float</td>
<td>Y</td>
<td>净资产收益率</td>
</tr>
<tr>
<td>roe_waa</td>
<td>float</td>
<td>Y</td>
<td>加权平均净资产收益率</td>
</tr>
<tr>
<td>roe_dt</td>
<td>float</td>
<td>Y</td>
<td>净资产收益率(扣除非经常损益)</td>
</tr>
<tr>
<td>roa</td>
<td>float</td>
<td>Y</td>
<td>总资产报酬率</td>
</tr>
<tr>
<td>npta</td>
<td>float</td>
<td>Y</td>
<td>总资产净利润</td>
</tr>
<tr>
<td>roic</td>
<td>float</td>
<td>Y</td>
<td>投入资本回报率</td>
</tr>
<tr>
<td>roe_yearly</td>
<td>float</td>
<td>Y</td>
<td>年化净资产收益率</td>
</tr>
<tr>
<td>roa2_yearly</td>
<td>float</td>
<td>Y</td>
<td>年化总资产报酬率</td>
</tr>
<tr>
<td>roe_avg</td>
<td>float</td>
<td>N</td>
<td>平均净资产收益率(增发条件)</td>
</tr>
<tr>
<td>opincome_of_ebt</td>
<td>float</td>
<td>N</td>
<td>经营活动净收益/利润总额</td>
</tr>
<tr>
<td>investincome_of_ebt</td>
<td>float</td>
<td>N</td>
<td>价值变动净收益/利润总额</td>
</tr>
<tr>
<td>n_op_profit_of_ebt</td>
<td>float</td>
<td>N</td>
<td>营业外收支净额/利润总额</td>
</tr>
<tr>
<td>tax_to_ebt</td>
<td>float</td>
<td>N</td>
<td>所得税/利润总额</td>
</tr>
<tr>
<td>dtprofit_to_profit</td>
<td>float</td>
<td>N</td>
<td>扣除非经常损益后的净利润/净利润</td>
</tr>
<tr>
<td>salescash_to_or</td>
<td>float</td>
<td>N</td>
<td>销售商品提供劳务收到的现金/营业收入</td>
</tr>
<tr>
<td>ocf_to_or</td>
<td>float</td>
<td>N</td>
<td>经营活动产生的现金流量净额/营业收入</td>
</tr>
<tr>
<td>ocf_to_opincome</td>
<td>float</td>
<td>N</td>
<td>经营活动产生的现金流量净额/经营活动净收益</td>
</tr>
<tr>
<td>capitalized_to_da</td>
<td>float</td>
<td>N</td>
<td>资本支出/折旧和摊销</td>
</tr>
<tr>
<td>debt_to_assets</td>
<td>float</td>
<td>Y</td>
<td>资产负债率</td>
</tr>
<tr>
<td>assets_to_eqt</td>
<td>float</td>
<td>Y</td>
<td>权益乘数</td>
</tr>
<tr>
<td>dp_assets_to_eqt</td>
<td>float</td>
<td>Y</td>
<td>权益乘数(杜邦分析)</td>
</tr>
<tr>
<td>ca_to_assets</td>
<td>float</td>
<td>Y</td>
<td>流动资产/总资产</td>
</tr>
<tr>
<td>nca_to_assets</td>
<td>float</td>
<td>Y</td>
<td>非流动资产/总资产</td>
</tr>
<tr>
<td>tbassets_to_totalassets</td>
<td>float</td>
<td>Y</td>
<td>有形资产/总资产</td>
</tr>
<tr>
<td>int_to_talcap</td>
<td>float</td>
<td>Y</td>
<td>带息债务/全部投入资本</td>
</tr>
<tr>
<td>eqt_to_talcapital</td>
<td>float</td>
<td>Y</td>
<td>归属于母公司的股东权益/全部投入资本</td>
</tr>
<tr>
<td>currentdebt_to_debt</td>
<td>float</td>
<td>Y</td>
<td>流动负债/负债合计</td>
</tr>
<tr>
<td>longdeb_to_debt</td>
<td>float</td>
<td>Y</td>
<td>非流动负债/负债合计</td>
</tr>
<tr>
<td>ocf_to_shortdebt</td>
<td>float</td>
<td>Y</td>
<td>经营活动产生的现金流量净额/流动负债</td>
</tr>
<tr>
<td>debt_to_eqt</td>
<td>float</td>
<td>Y</td>
<td>产权比率</td>
</tr>
<tr>
<td>eqt_to_debt</td>
<td>float</td>
<td>Y</td>
<td>归属于母公司的股东权益/负债合计</td>
</tr>
<tr>
<td>eqt_to_interestdebt</td>
<td>float</td>
<td>Y</td>
<td>归属于母公司的股东权益/带息债务</td>
</tr>
<tr>
<td>tangibleasset_to_debt</td>
<td>float</td>
<td>Y</td>
<td>有形资产/负债合计</td>
</tr>
<tr>
<td>tangasset_to_intdebt</td>
<td>float</td>
<td>Y</td>
<td>有形资产/带息债务</td>
</tr>
<tr>
<td>tangibleasset_to_netdebt</td>
<td>float</td>
<td>Y</td>
<td>有形资产/净债务</td>
</tr>
<tr>
<td>ocf_to_debt</td>
<td>float</td>
<td>Y</td>
<td>经营活动产生的现金流量净额/负债合计</td>
</tr>
<tr>
<td>ocf_to_interestdebt</td>
<td>float</td>
<td>N</td>
<td>经营活动产生的现金流量净额/带息债务</td>
</tr>
<tr>
<td>ocf_to_netdebt</td>
<td>float</td>
<td>N</td>
<td>经营活动产生的现金流量净额/净债务</td>
</tr>
<tr>
<td>ebit_to_interest</td>
<td>float</td>
<td>N</td>
<td>已获利息倍数(EBIT/利息费用)</td>
</tr>
<tr>
<td>longdebt_to_workingcapital</td>
<td>float</td>
<td>N</td>
<td>长期债务与营运资金比率</td>
</tr>
<tr>
<td>ebitda_to_debt</td>
<td>float</td>
<td>N</td>
<td>息税折旧摊销前利润/负债合计</td>
</tr>
<tr>
<td>turn_days</td>
<td>float</td>
<td>Y</td>
<td>营业周期</td>
</tr>
<tr>
<td>roa_yearly</td>
<td>float</td>
<td>Y</td>
<td>年化总资产净利率</td>
</tr>
<tr>
<td>roa_dp</td>
<td>float</td>
<td>Y</td>
<td>总资产净利率(杜邦分析)</td>
</tr>
<tr>
<td>fixed_assets</td>
<td>float</td>
<td>Y</td>
<td>固定资产合计</td>
</tr>
<tr>
<td>profit_prefin_exp</td>
<td>float</td>
<td>N</td>
<td>扣除财务费用前营业利润</td>
</tr>
<tr>
<td>non_op_profit</td>
<td>float</td>
<td>N</td>
<td>非营业利润</td>
</tr>
<tr>
<td>op_to_ebt</td>
<td>float</td>
<td>N</td>
<td>营业利润／利润总额</td>
</tr>
<tr>
<td>nop_to_ebt</td>
<td>float</td>
<td>N</td>
<td>非营业利润／利润总额</td>
</tr>
<tr>
<td>ocf_to_profit</td>
<td>float</td>
<td>N</td>
<td>经营活动产生的现金流量净额／营业利润</td>
</tr>
<tr>
<td>cash_to_liqdebt</td>
<td>float</td>
<td>N</td>
<td>货币资金／流动负债</td>
</tr>
<tr>
<td>cash_to_liqdebt_withinterest</td>
<td>float</td>
<td>N</td>
<td>货币资金／带息流动负债</td>
</tr>
<tr>
<td>op_to_liqdebt</td>
<td>float</td>
<td>N</td>
<td>营业利润／流动负债</td>
</tr>
<tr>
<td>op_to_debt</td>
<td>float</td>
<td>N</td>
<td>营业利润／负债合计</td>
</tr>
<tr>
<td>roic_yearly</td>
<td>float</td>
<td>N</td>
<td>年化投入资本回报率</td>
</tr>
<tr>
<td>total_fa_trun</td>
<td>float</td>
<td>N</td>
<td>固定资产合计周转率</td>
</tr>
<tr>
<td>profit_to_op</td>
<td>float</td>
<td>Y</td>
<td>利润总额／营业收入</td>
</tr>
<tr>
<td>q_opincome</td>
<td>float</td>
<td>N</td>
<td>经营活动单季度净收益</td>
</tr>
<tr>
<td>q_investincome</td>
<td>float</td>
<td>N</td>
<td>价值变动单季度净收益</td>
</tr>
<tr>
<td>q_dtprofit</td>
<td>float</td>
<td>N</td>
<td>扣除非经常损益后的单季度净利润</td>
</tr>
<tr>
<td>q_eps</td>
<td>float</td>
<td>N</td>
<td>每股收益(单季度)</td>
</tr>
<tr>
<td>q_netprofit_margin</td>
<td>float</td>
<td>N</td>
<td>销售净利率(单季度)</td>
</tr>
<tr>
<td>q_gsprofit_margin</td>
<td>float</td>
<td>N</td>
<td>销售毛利率(单季度)</td>
</tr>
<tr>
<td>q_exp_to_sales</td>
<td>float</td>
<td>N</td>
<td>销售期间费用率(单季度)</td>
</tr>
<tr>
<td>q_profit_to_gr</td>
<td>float</td>
<td>N</td>
<td>净利润／营业总收入(单季度)</td>
</tr>
<tr>
<td>q_saleexp_to_gr</td>
<td>float</td>
<td>Y</td>
<td>销售费用／营业总收入 (单季度)</td>
</tr>
<tr>
<td>q_adminexp_to_gr</td>
<td>float</td>
<td>N</td>
<td>管理费用／营业总收入 (单季度)</td>
</tr>
<tr>
<td>q_finaexp_to_gr</td>
<td>float</td>
<td>N</td>
<td>财务费用／营业总收入 (单季度)</td>
</tr>
<tr>
<td>q_impair_to_gr_ttm</td>
<td>float</td>
<td>N</td>
<td>资产减值损失／营业总收入(单季度)</td>
</tr>
<tr>
<td>q_gc_to_gr</td>
<td>float</td>
<td>Y</td>
<td>营业总成本／营业总收入 (单季度)</td>
</tr>
<tr>
<td>q_op_to_gr</td>
<td>float</td>
<td>N</td>
<td>营业利润／营业总收入(单季度)</td>
</tr>
<tr>
<td>q_roe</td>
<td>float</td>
<td>Y</td>
<td>净资产收益率(单季度)</td>
</tr>
<tr>
<td>q_dt_roe</td>
<td>float</td>
<td>Y</td>
<td>净资产单季度收益率(扣除非经常损益)</td>
</tr>
<tr>
<td>q_npta</td>
<td>float</td>
<td>Y</td>
<td>总资产净利润(单季度)</td>
</tr>
<tr>
<td>q_opincome_to_ebt</td>
<td>float</td>
<td>N</td>
<td>经营活动净收益／利润总额(单季度)</td>
</tr>
<tr>
<td>q_investincome_to_ebt</td>
<td>float</td>
<td>N</td>
<td>价值变动净收益／利润总额(单季度)</td>
</tr>
<tr>
<td>q_dtprofit_to_profit</td>
<td>float</td>
<td>N</td>
<td>扣除非经常损益后的净利润／净利润(单季度)</td>
</tr>
<tr>
<td>q_salescash_to_or</td>
<td>float</td>
<td>N</td>
<td>销售商品提供劳务收到的现金／营业收入(单季度)</td>
</tr>
<tr>
<td>q_ocf_to_sales</td>
<td>float</td>
<td>Y</td>
<td>经营活动产生的现金流量净额／营业收入(单季度)</td>
</tr>
<tr>
<td>q_ocf_to_or</td>
<td>float</td>
<td>N</td>
<td>经营活动产生的现金流量净额／经营活动净收益(单季度)</td>
</tr>
<tr>
<td>basic_eps_yoy</td>
<td>float</td>
<td>Y</td>
<td>基本每股收益同比增长率(%)</td>
</tr>
<tr>
<td>dt_eps_yoy</td>
<td>float</td>
<td>Y</td>
<td>稀释每股收益同比增长率(%)</td>
</tr>
<tr>
<td>cfps_yoy</td>
<td>float</td>
<td>Y</td>
<td>每股经营活动产生的现金流量净额同比增长率(%)</td>
</tr>
<tr>
<td>op_yoy</td>
<td>float</td>
<td>Y</td>
<td>营业利润同比增长率(%)</td>
</tr>
<tr>
<td>ebt_yoy</td>
<td>float</td>
<td>Y</td>
<td>利润总额同比增长率(%)</td>
</tr>
<tr>
<td>netprofit_yoy</td>
<td>float</td>
<td>Y</td>
<td>归属母公司股东的净利润同比增长率(%)</td>
</tr>
<tr>
<td>dt_netprofit_yoy</td>
<td>float</td>
<td>Y</td>
<td>归属母公司股东的净利润-扣除非经常损益同比增长率(%)</td>
</tr>
<tr>
<td>ocf_yoy</td>
<td>float</td>
<td>Y</td>
<td>经营活动产生的现金流量净额同比增长率(%)</td>
</tr>
<tr>
<td>roe_yoy</td>
<td>float</td>
<td>Y</td>
<td>净资产收益率(摊薄)同比增长率(%)</td>
</tr>
<tr>
<td>bps_yoy</td>
<td>float</td>
<td>Y</td>
<td>每股净资产相对年初增长率(%)</td>
</tr>
<tr>
<td>assets_yoy</td>
<td>float</td>
<td>Y</td>
<td>资产总计相对年初增长率(%)</td>
</tr>
<tr>
<td>eqt_yoy</td>
<td>float</td>
<td>Y</td>
<td>归属母公司的股东权益相对年初增长率(%)</td>
</tr>
<tr>
<td>tr_yoy</td>
<td>float</td>
<td>Y</td>
<td>营业总收入同比增长率(%)</td>
</tr>
<tr>
<td>or_yoy</td>
<td>float</td>
<td>Y</td>
<td>营业收入同比增长率(%)</td>
</tr>
<tr>
<td>q_gr_yoy</td>
<td>float</td>
<td>N</td>
<td>营业总收入同比增长率(%)(单季度)</td>
</tr>
<tr>
<td>q_gr_qoq</td>
<td>float</td>
<td>N</td>
<td>营业总收入环比增长率(%)(单季度)</td>
</tr>
<tr>
<td>q_sales_yoy</td>
<td>float</td>
<td>Y</td>
<td>营业收入同比增长率(%)(单季度)</td>
</tr>
<tr>
<td>q_sales_qoq</td>
<td>float</td>
<td>N</td>
<td>营业收入环比增长率(%)(单季度)</td>
</tr>
<tr>
<td>q_op_yoy</td>
<td>float</td>
<td>N</td>
<td>营业利润同比增长率(%)(单季度)</td>
</tr>
<tr>
<td>q_op_qoq</td>
<td>float</td>
<td>Y</td>
<td>营业利润环比增长率(%)(单季度)</td>
</tr>
<tr>
<td>q_profit_yoy</td>
<td>float</td>
<td>N</td>
<td>净利润同比增长率(%)(单季度)</td>
</tr>
<tr>
<td>q_profit_qoq</td>
<td>float</td>
<td>N</td>
<td>净利润环比增长率(%)(单季度)</td>
</tr>
<tr>
<td>q_netprofit_yoy</td>
<td>float</td>
<td>N</td>
<td>归属母公司股东的净利润同比增长率(%)(单季度)</td>
</tr>
<tr>
<td>q_netprofit_qoq</td>
<td>float</td>
<td>N</td>
<td>归属母公司股东的净利润环比增长率(%)(单季度)</td>
</tr>
<tr>
<td>equity_yoy</td>
<td>float</td>
<td>Y</td>
<td>净资产同比增长率</td>
</tr>
<tr>
<td>rd_exp</td>
<td>float</td>
<td>N</td>
<td>研发费用</td>
</tr>
<tr>
<td>update_flag</td>
<td>str</td>
<td>N</td>
<td>更新标识</td>
</tr>
</tbody></table>
接口用法

```

pro = ts.pro_api()

df = pro.fina_indicator(ts_code='600000.SH')

```

或者

```

df = pro.query('fina_indicator', ts_code='600000.SH', start_date='20170101', end_date='20180801')

```

数据样例

```
ts_code  ann_date  end_date   eps  dt_eps  total_revenue_ps  revenue_ps  \
0  600000.SH  20180830  20180630  0.95    0.95            2.8024      2.8024   
1  600000.SH  20180428  20180331  0.46    0.46            1.3501      1.3501   
2  600000.SH  20180428  20171231  1.84    1.84            5.7447      5.7447   
3  600000.SH  20180428  20171231  1.84    1.84            5.7447      5.7447   
4  600000.SH  20171028  20170930  1.45    1.45            4.2507      4.2507   
5  600000.SH  20171028  20170930  1.45    1.45            4.2507      4.2507   
6  600000.SH  20170830  20170630  0.97    0.97            2.9659      2.9659   
7  600000.SH  20170427  20170331  0.63    0.63            1.9595      1.9595   
8  600000.SH  20170427  20170331  0.63    0.63            1.9595      1.9595  

```

### reference/接口文档/财报披露日期表.md

# 财报披露日期表

**文档ID**: 162
**原始链接**: https://tushare.pro/document/2?doc_id=162

---

## 财报披露计划

接口：disclosure_date描述：获取财报披露计划日期限量：单次最大3000，总量不限制积分：用户需要至少500积分才可以调取，积分越多权限越大，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS股票代码</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>财报周期（每个季度最后一天的日期，比如20181231表示2018年年报，20180630表示中报)</td>
</tr>
<tr>
<td>pre_date</td>
<td>str</td>
<td>N</td>
<td>计划披露日期</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>N</td>
<td>最新披露公告日</td>
</tr>
<tr>
<td>actual_date</td>
<td>str</td>
<td>N</td>
<td>实际披露日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>Y</td>
<td>最新披露公告日</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>Y</td>
<td>报告期</td>
</tr>
<tr>
<td>pre_date</td>
<td>str</td>
<td>Y</td>
<td>预计披露日期</td>
</tr>
<tr>
<td>actual_date</td>
<td>str</td>
<td>Y</td>
<td>实际披露日期</td>
</tr>
<tr>
<td>modify_date</td>
<td>str</td>
<td>N</td>
<td>披露日期修正记录</td>
</tr>
</tbody></table>
接口使用

```

pro = ts.pro_api()

df = pro.disclosure_date(end_date='20181231')

```

数据示例

```
        ts_code  ann_date  end_date  pre_date actual_date modify_date
0     300619.SZ  20181228  20181231  20190122    20190122        None
1     300125.SZ  20181228  20181231  20190129    20190129        None
2     601619.SH  20181227  20181231  20190129    20190129        None
3     000055.SZ  20181228  20181231  20190130    20190130        None
4     002910.SZ  20181228  20181231  20190131        None        None
5     002188.SZ  20181228  20181231  20190131        None        None
6     600738.SH  20190124  20181231  20190131        None        None
7     002107.SZ  20181228  20181231  20190201        None        None
8     300748.SZ  20181228  20181231  20190201        None        None
9     002675.SZ  20181228  20181231  20190201        None        None
10    002167.SZ  20181228  20181231  20190201        None        None
11    002211.SZ  20190125  20181231  20190201        None        None
12    002240.SZ  20181228  20181231  20190201        None        None
13    002245.SZ  20181228  20181231  20190201        None        None
14    002552.SZ  20181228  20181231  20190201        None        None
15    002825.SZ  20181228  20181231  20190201        None        None

```

### reference/接口文档/货币供应量(月).md

# 货币供应量（月）

**文档ID**: 242
**原始链接**: https://tushare.pro/document/2?doc_id=242

---

## 货币供应量

接口：cn_m描述：获取货币供应量之月度数据限量：单次最大5000，一次可以提取全部数据权限：用户积累600积分可以使用，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>m</td>
<td>str</td>
<td>N</td>
<td>月度（202001表示，2020年1月）</td>
</tr>
<tr>
<td>start_m</td>
<td>str</td>
<td>N</td>
<td>开始月度</td>
</tr>
<tr>
<td>end_m</td>
<td>str</td>
<td>N</td>
<td>结束月度</td>
</tr>
<tr>
<td>fields</td>
<td>str</td>
<td>N</td>
<td>指定输出字段（e.g. fields='month,m0,m1,m2'）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>month</td>
<td>str</td>
<td>Y</td>
<td>月份YYYYMM</td>
</tr>
<tr>
<td>m0</td>
<td>float</td>
<td>Y</td>
<td>M0（亿元）</td>
</tr>
<tr>
<td>m0_yoy</td>
<td>float</td>
<td>Y</td>
<td>M0同比（%）</td>
</tr>
<tr>
<td>m0_mom</td>
<td>float</td>
<td>Y</td>
<td>M0环比（%）</td>
</tr>
<tr>
<td>m1</td>
<td>float</td>
<td>Y</td>
<td>M1（亿元）</td>
</tr>
<tr>
<td>m1_yoy</td>
<td>float</td>
<td>Y</td>
<td>M1同比（%）</td>
</tr>
<tr>
<td>m1_mom</td>
<td>float</td>
<td>Y</td>
<td>M1环比（%）</td>
</tr>
<tr>
<td>m2</td>
<td>float</td>
<td>Y</td>
<td>M2（亿元）</td>
</tr>
<tr>
<td>m2_yoy</td>
<td>float</td>
<td>Y</td>
<td>M2同比（%）</td>
</tr>
<tr>
<td>m2_mom</td>
<td>float</td>
<td>Y</td>
<td>M2环比（%）</td>
</tr>
</tbody></table>
接口调用

```
pro = ts.pro_api()
df = pro.cn_m(start_m='201901', end_m='202003')
#获取指定字段
df = pro.cn_m(start_m='201901', end_m='202003', fields='month,m0,m1,m2')

```

数据样例

```
    month        m0 m0_yoy m0_mom         m1 m1_yoy m1_mom          m2 m2_yoy m2_mom
0   202003  83000.00  10.80  -5.90  575100.00   5.00   4.05  2080900.00  10.10   2.47
1   202002  88200.00  10.90  -5.36  552700.00   4.80   1.32  2030800.00   8.80   0.38
2   202001  93200.00   6.60  20.73  545500.00   0.00  -5.30  2023100.00   8.40   1.84
3   201912  77200.00   5.40   4.36  576000.00   4.40   2.40  1986500.00   8.70   1.28
4   201911  73973.82   4.80   0.79  562486.52   3.50   0.78  1961429.56   8.20   0.81
5   201910  73395.40   4.70  -0.99  558143.92   3.30   0.18  1945600.55   8.40  -0.34
6   201909  74129.75   4.00   1.34  557137.95   3.40   0.06  1952250.49   8.40   0.87
7   201908  73152.62   4.80   0.64  556798.09   3.40   0.68  1935492.43   8.20   0.84
8   201907  72689.25   4.50   0.15  553043.11   3.10  -2.58  1919410.82   8.10  -0.10
9   201906  72580.96   4.30  -0.30  567696.18   4.40   4.29  1921360.19   8.50   1.60
10  201905  72798.46   4.30  -1.58  544355.64   3.40   0.69  1891153.70   8.50   0.34
11  201904  73965.76   3.50  -1.30  540614.60   2.90  -1.27  1884670.33   8.50  -0.25
12  201903  74941.58   3.10  -5.72  547575.54   4.60   3.87  1889412.14   8.60   1.18
13  201902  79484.72  -2.40  -9.13  527190.48   1.60  -3.38  1867427.45   8.00   0.08
14  201901  87470.62  17.20  19.48  545638.46   0.40  -1.10  1865935.33   8.40   2.15

```

### reference/接口文档/资产负债表.md

# 资产负债表

**文档ID**: 36
**原始链接**: https://tushare.pro/document/2?doc_id=36

---

## 资产负债表

接口：balancesheet，可以通过数据工具调试和查看数据。描述：获取上市公司资产负债表积分：用户需要至少2000积分才可以调取，具体请参阅积分获取办法提示：当前接口只能按单只股票获取其历史数据，如果需要获取某一季度全部上市公司数据，请使用balancesheet_vip接口（参数一致），需积攒5000积分。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>N</td>
<td>公告日期(YYYYMMDD格式，下同)</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>公告开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>公告结束日期</td>
</tr>
<tr>
<td>period</td>
<td>str</td>
<td>N</td>
<td>报告期(每个季度最后一天的日期，比如20171231表示年报，20170630半年报，20170930三季报)</td>
</tr>
<tr>
<td>report_type</td>
<td>str</td>
<td>N</td>
<td>报告类型：见下方详细说明</td>
</tr>
<tr>
<td>comp_type</td>
<td>str</td>
<td>N</td>
<td>公司类型：1一般工商业 2银行 3保险 4证券</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS股票代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>Y</td>
<td>公告日期</td>
</tr>
<tr>
<td>f_ann_date</td>
<td>str</td>
<td>Y</td>
<td>实际公告日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>Y</td>
<td>报告期</td>
</tr>
<tr>
<td>report_type</td>
<td>str</td>
<td>Y</td>
<td>报表类型</td>
</tr>
<tr>
<td>comp_type</td>
<td>str</td>
<td>Y</td>
<td>公司类型(1一般工商业2银行3保险4证券)</td>
</tr>
<tr>
<td>end_type</td>
<td>str</td>
<td>Y</td>
<td>报告期类型</td>
</tr>
<tr>
<td>total_share</td>
<td>float</td>
<td>Y</td>
<td>期末总股本</td>
</tr>
<tr>
<td>cap_rese</td>
<td>float</td>
<td>Y</td>
<td>资本公积金</td>
</tr>
<tr>
<td>undistr_porfit</td>
<td>float</td>
<td>Y</td>
<td>未分配利润</td>
</tr>
<tr>
<td>surplus_rese</td>
<td>float</td>
<td>Y</td>
<td>盈余公积金</td>
</tr>
<tr>
<td>special_rese</td>
<td>float</td>
<td>Y</td>
<td>专项储备</td>
</tr>
<tr>
<td>money_cap</td>
<td>float</td>
<td>Y</td>
<td>货币资金</td>
</tr>
<tr>
<td>trad_asset</td>
<td>float</td>
<td>Y</td>
<td>交易性金融资产</td>
</tr>
<tr>
<td>notes_receiv</td>
<td>float</td>
<td>Y</td>
<td>应收票据</td>
</tr>
<tr>
<td>accounts_receiv</td>
<td>float</td>
<td>Y</td>
<td>应收账款</td>
</tr>
<tr>
<td>oth_receiv</td>
<td>float</td>
<td>Y</td>
<td>其他应收款</td>
</tr>
<tr>
<td>prepayment</td>
<td>float</td>
<td>Y</td>
<td>预付款项</td>
</tr>
<tr>
<td>div_receiv</td>
<td>float</td>
<td>Y</td>
<td>应收股利</td>
</tr>
<tr>
<td>int_receiv</td>
<td>float</td>
<td>Y</td>
<td>应收利息</td>
</tr>
<tr>
<td>inventories</td>
<td>float</td>
<td>Y</td>
<td>存货</td>
</tr>
<tr>
<td>amor_exp</td>
<td>float</td>
<td>Y</td>
<td>待摊费用</td>
</tr>
<tr>
<td>nca_within_1y</td>
<td>float</td>
<td>Y</td>
<td>一年内到期的非流动资产</td>
</tr>
<tr>
<td>sett_rsrv</td>
<td>float</td>
<td>Y</td>
<td>结算备付金</td>
</tr>
<tr>
<td>loanto_oth_bank_fi</td>
<td>float</td>
<td>Y</td>
<td>拆出资金</td>
</tr>
<tr>
<td>premium_receiv</td>
<td>float</td>
<td>Y</td>
<td>应收保费</td>
</tr>
<tr>
<td>reinsur_receiv</td>
<td>float</td>
<td>Y</td>
<td>应收分保账款</td>
</tr>
<tr>
<td>reinsur_res_receiv</td>
<td>float</td>
<td>Y</td>
<td>应收分保合同准备金</td>
</tr>
<tr>
<td>pur_resale_fa</td>
<td>float</td>
<td>Y</td>
<td>买入返售金融资产</td>
</tr>
<tr>
<td>oth_cur_assets</td>
<td>float</td>
<td>Y</td>
<td>其他流动资产</td>
</tr>
<tr>
<td>total_cur_assets</td>
<td>float</td>
<td>Y</td>
<td>流动资产合计</td>
</tr>
<tr>
<td>fa_avail_for_sale</td>
<td>float</td>
<td>Y</td>
<td>可供出售金融资产</td>
</tr>
<tr>
<td>htm_invest</td>
<td>float</td>
<td>Y</td>
<td>持有至到期投资</td>
</tr>
<tr>
<td>lt_eqt_invest</td>
<td>float</td>
<td>Y</td>
<td>长期股权投资</td>
</tr>
<tr>
<td>invest_real_estate</td>
<td>float</td>
<td>Y</td>
<td>投资性房地产</td>
</tr>
<tr>
<td>time_deposits</td>
<td>float</td>
<td>Y</td>
<td>定期存款</td>
</tr>
<tr>
<td>oth_assets</td>
<td>float</td>
<td>Y</td>
<td>其他资产</td>
</tr>
<tr>
<td>lt_rec</td>
<td>float</td>
<td>Y</td>
<td>长期应收款</td>
</tr>
<tr>
<td>fix_assets</td>
<td>float</td>
<td>Y</td>
<td>固定资产</td>
</tr>
<tr>
<td>cip</td>
<td>float</td>
<td>Y</td>
<td>在建工程</td>
</tr>
<tr>
<td>const_materials</td>
<td>float</td>
<td>Y</td>
<td>工程物资</td>
</tr>
<tr>
<td>fixed_assets_disp</td>
<td>float</td>
<td>Y</td>
<td>固定资产清理</td>
</tr>
<tr>
<td>produc_bio_assets</td>
<td>float</td>
<td>Y</td>
<td>生产性生物资产</td>
</tr>
<tr>
<td>oil_and_gas_assets</td>
<td>float</td>
<td>Y</td>
<td>油气资产</td>
</tr>
<tr>
<td>intan_assets</td>
<td>float</td>
<td>Y</td>
<td>无形资产</td>
</tr>
<tr>
<td>r_and_d</td>
<td>float</td>
<td>Y</td>
<td>研发支出</td>
</tr>
<tr>
<td>goodwill</td>
<td>float</td>
<td>Y</td>
<td>商誉</td>
</tr>
<tr>
<td>lt_amor_exp</td>
<td>float</td>
<td>Y</td>
<td>长期待摊费用</td>
</tr>
<tr>
<td>defer_tax_assets</td>
<td>float</td>
<td>Y</td>
<td>递延所得税资产</td>
</tr>
<tr>
<td>decr_in_disbur</td>
<td>float</td>
<td>Y</td>
<td>发放贷款及垫款</td>
</tr>
<tr>
<td>oth_nca</td>
<td>float</td>
<td>Y</td>
<td>其他非流动资产</td>
</tr>
<tr>
<td>total_nca</td>
<td>float</td>
<td>Y</td>
<td>非流动资产合计</td>
</tr>
<tr>
<td>cash_reser_cb</td>
<td>float</td>
<td>Y</td>
<td>现金及存放中央银行款项</td>
</tr>
<tr>
<td>depos_in_oth_bfi</td>
<td>float</td>
<td>Y</td>
<td>存放同业和其它金融机构款项</td>
</tr>
<tr>
<td>prec_metals</td>
<td>float</td>
<td>Y</td>
<td>贵金属</td>
</tr>
<tr>
<td>deriv_assets</td>
<td>float</td>
<td>Y</td>
<td>衍生金融资产</td>
</tr>
<tr>
<td>rr_reins_une_prem</td>
<td>float</td>
<td>Y</td>
<td>应收分保未到期责任准备金</td>
</tr>
<tr>
<td>rr_reins_outstd_cla</td>
<td>float</td>
<td>Y</td>
<td>应收分保未决赔款准备金</td>
</tr>
<tr>
<td>rr_reins_lins_liab</td>
<td>float</td>
<td>Y</td>
<td>应收分保寿险责任准备金</td>
</tr>
<tr>
<td>rr_reins_lthins_liab</td>
<td>float</td>
<td>Y</td>
<td>应收分保长期健康险责任准备金</td>
</tr>
<tr>
<td>refund_depos</td>
<td>float</td>
<td>Y</td>
<td>存出保证金</td>
</tr>
<tr>
<td>ph_pledge_loans</td>
<td>float</td>
<td>Y</td>
<td>保户质押贷款</td>
</tr>
<tr>
<td>refund_cap_depos</td>
<td>float</td>
<td>Y</td>
<td>存出资本保证金</td>
</tr>
<tr>
<td>indep_acct_assets</td>
<td>float</td>
<td>Y</td>
<td>独立账户资产</td>
</tr>
<tr>
<td>client_depos</td>
<td>float</td>
<td>Y</td>
<td>其中：客户资金存款</td>
</tr>
<tr>
<td>client_prov</td>
<td>float</td>
<td>Y</td>
<td>其中：客户备付金</td>
</tr>
<tr>
<td>transac_seat_fee</td>
<td>float</td>
<td>Y</td>
<td>其中:交易席位费</td>
</tr>
<tr>
<td>invest_as_receiv</td>
<td>float</td>
<td>Y</td>
<td>应收款项类投资</td>
</tr>
<tr>
<td>total_assets</td>
<td>float</td>
<td>Y</td>
<td>资产总计</td>
</tr>
<tr>
<td>lt_borr</td>
<td>float</td>
<td>Y</td>
<td>长期借款</td>
</tr>
<tr>
<td>st_borr</td>
<td>float</td>
<td>Y</td>
<td>短期借款</td>
</tr>
<tr>
<td>cb_borr</td>
<td>float</td>
<td>Y</td>
<td>向中央银行借款</td>
</tr>
<tr>
<td>depos_ib_deposits</td>
<td>float</td>
<td>Y</td>
<td>吸收存款及同业存放</td>
</tr>
<tr>
<td>loan_oth_bank</td>
<td>float</td>
<td>Y</td>
<td>拆入资金</td>
</tr>
<tr>
<td>trading_fl</td>
<td>float</td>
<td>Y</td>
<td>交易性金融负债</td>
</tr>
<tr>
<td>notes_payable</td>
<td>float</td>
<td>Y</td>
<td>应付票据</td>
</tr>
<tr>
<td>acct_payable</td>
<td>float</td>
<td>Y</td>
<td>应付账款</td>
</tr>
<tr>
<td>adv_receipts</td>
<td>float</td>
<td>Y</td>
<td>预收款项</td>
</tr>
<tr>
<td>sold_for_repur_fa</td>
<td>float</td>
<td>Y</td>
<td>卖出回购金融资产款</td>
</tr>
<tr>
<td>comm_payable</td>
<td>float</td>
<td>Y</td>
<td>应付手续费及佣金</td>
</tr>
<tr>
<td>payroll_payable</td>
<td>float</td>
<td>Y</td>
<td>应付职工薪酬</td>
</tr>
<tr>
<td>taxes_payable</td>
<td>float</td>
<td>Y</td>
<td>应交税费</td>
</tr>
<tr>
<td>int_payable</td>
<td>float</td>
<td>Y</td>
<td>应付利息</td>
</tr>
<tr>
<td>div_payable</td>
<td>float</td>
<td>Y</td>
<td>应付股利</td>
</tr>
<tr>
<td>oth_payable</td>
<td>float</td>
<td>Y</td>
<td>其他应付款</td>
</tr>
<tr>
<td>acc_exp</td>
<td>float</td>
<td>Y</td>
<td>预提费用</td>
</tr>
<tr>
<td>deferred_inc</td>
<td>float</td>
<td>Y</td>
<td>递延收益</td>
</tr>
<tr>
<td>st_bonds_payable</td>
<td>float</td>
<td>Y</td>
<td>应付短期债券</td>
</tr>
<tr>
<td>payable_to_reinsurer</td>
<td>float</td>
<td>Y</td>
<td>应付分保账款</td>
</tr>
<tr>
<td>rsrv_insur_cont</td>
<td>float</td>
<td>Y</td>
<td>保险合同准备金</td>
</tr>
<tr>
<td>acting_trading_sec</td>
<td>float</td>
<td>Y</td>
<td>代理买卖证券款</td>
</tr>
<tr>
<td>acting_uw_sec</td>
<td>float</td>
<td>Y</td>
<td>代理承销证券款</td>
</tr>
<tr>
<td>non_cur_liab_due_1y</td>
<td>float</td>
<td>Y</td>
<td>一年内到期的非流动负债</td>
</tr>
<tr>
<td>oth_cur_liab</td>
<td>float</td>
<td>Y</td>
<td>其他流动负债</td>
</tr>
<tr>
<td>total_cur_liab</td>
<td>float</td>
<td>Y</td>
<td>流动负债合计</td>
</tr>
<tr>
<td>bond_payable</td>
<td>float</td>
<td>Y</td>
<td>应付债券</td>
</tr>
<tr>
<td>lt_payable</td>
<td>float</td>
<td>Y</td>
<td>长期应付款</td>
</tr>
<tr>
<td>specific_payables</td>
<td>float</td>
<td>Y</td>
<td>专项应付款</td>
</tr>
<tr>
<td>estimated_liab</td>
<td>float</td>
<td>Y</td>
<td>预计负债</td>
</tr>
<tr>
<td>defer_tax_liab</td>
<td>float</td>
<td>Y</td>
<td>递延所得税负债</td>
</tr>
<tr>
<td>defer_inc_non_cur_liab</td>
<td>float</td>
<td>Y</td>
<td>递延收益-非流动负债</td>
</tr>
<tr>
<td>oth_ncl</td>
<td>float</td>
<td>Y</td>
<td>其他非流动负债</td>
</tr>
<tr>
<td>total_ncl</td>
<td>float</td>
<td>Y</td>
<td>非流动负债合计</td>
</tr>
<tr>
<td>depos_oth_bfi</td>
<td>float</td>
<td>Y</td>
<td>同业和其它金融机构存放款项</td>
</tr>
<tr>
<td>deriv_liab</td>
<td>float</td>
<td>Y</td>
<td>衍生金融负债</td>
</tr>
<tr>
<td>depos</td>
<td>float</td>
<td>Y</td>
<td>吸收存款</td>
</tr>
<tr>
<td>agency_bus_liab</td>
<td>float</td>
<td>Y</td>
<td>代理业务负债</td>
</tr>
<tr>
<td>oth_liab</td>
<td>float</td>
<td>Y</td>
<td>其他负债</td>
</tr>
<tr>
<td>prem_receiv_adva</td>
<td>float</td>
<td>Y</td>
<td>预收保费</td>
</tr>
<tr>
<td>depos_received</td>
<td>float</td>
<td>Y</td>
<td>存入保证金</td>
</tr>
<tr>
<td>ph_invest</td>
<td>float</td>
<td>Y</td>
<td>保户储金及投资款</td>
</tr>
<tr>
<td>reser_une_prem</td>
<td>float</td>
<td>Y</td>
<td>未到期责任准备金</td>
</tr>
<tr>
<td>reser_outstd_claims</td>
<td>float</td>
<td>Y</td>
<td>未决赔款准备金</td>
</tr>
<tr>
<td>reser_lins_liab</td>
<td>float</td>
<td>Y</td>
<td>寿险责任准备金</td>
</tr>
<tr>
<td>reser_lthins_liab</td>
<td>float</td>
<td>Y</td>
<td>长期健康险责任准备金</td>
</tr>
<tr>
<td>indept_acc_liab</td>
<td>float</td>
<td>Y</td>
<td>独立账户负债</td>
</tr>
<tr>
<td>pledge_borr</td>
<td>float</td>
<td>Y</td>
<td>其中:质押借款</td>
</tr>
<tr>
<td>indem_payable</td>
<td>float</td>
<td>Y</td>
<td>应付赔付款</td>
</tr>
<tr>
<td>policy_div_payable</td>
<td>float</td>
<td>Y</td>
<td>应付保单红利</td>
</tr>
<tr>
<td>total_liab</td>
<td>float</td>
<td>Y</td>
<td>负债合计</td>
</tr>
<tr>
<td>treasury_share</td>
<td>float</td>
<td>Y</td>
<td>减:库存股</td>
</tr>
<tr>
<td>ordin_risk_reser</td>
<td>float</td>
<td>Y</td>
<td>一般风险准备</td>
</tr>
<tr>
<td>forex_differ</td>
<td>float</td>
<td>Y</td>
<td>外币报表折算差额</td>
</tr>
<tr>
<td>invest_loss_unconf</td>
<td>float</td>
<td>Y</td>
<td>未确认的投资损失</td>
</tr>
<tr>
<td>minority_int</td>
<td>float</td>
<td>Y</td>
<td>少数股东权益</td>
</tr>
<tr>
<td>total_hldr_eqy_exc_min_int</td>
<td>float</td>
<td>Y</td>
<td>股东权益合计(不含少数股东权益)</td>
</tr>
<tr>
<td>total_hldr_eqy_inc_min_int</td>
<td>float</td>
<td>Y</td>
<td>股东权益合计(含少数股东权益)</td>
</tr>
<tr>
<td>total_liab_hldr_eqy</td>
<td>float</td>
<td>Y</td>
<td>负债及股东权益总计</td>
</tr>
<tr>
<td>lt_payroll_payable</td>
<td>float</td>
<td>Y</td>
<td>长期应付职工薪酬</td>
</tr>
<tr>
<td>oth_comp_income</td>
<td>float</td>
<td>Y</td>
<td>其他综合收益</td>
</tr>
<tr>
<td>oth_eqt_tools</td>
<td>float</td>
<td>Y</td>
<td>其他权益工具</td>
</tr>
<tr>
<td>oth_eqt_tools_p_shr</td>
<td>float</td>
<td>Y</td>
<td>其他权益工具(优先股)</td>
</tr>
<tr>
<td>lending_funds</td>
<td>float</td>
<td>Y</td>
<td>融出资金</td>
</tr>
<tr>
<td>acc_receivable</td>
<td>float</td>
<td>Y</td>
<td>应收款项</td>
</tr>
<tr>
<td>st_fin_payable</td>
<td>float</td>
<td>Y</td>
<td>应付短期融资款</td>
</tr>
<tr>
<td>payables</td>
<td>float</td>
<td>Y</td>
<td>应付款项</td>
</tr>
<tr>
<td>hfs_assets</td>
<td>float</td>
<td>Y</td>
<td>持有待售的资产</td>
</tr>
<tr>
<td>hfs_sales</td>
<td>float</td>
<td>Y</td>
<td>持有待售的负债</td>
</tr>
<tr>
<td>cost_fin_assets</td>
<td>float</td>
<td>Y</td>
<td>以摊余成本计量的金融资产</td>
</tr>
<tr>
<td>fair_value_fin_assets</td>
<td>float</td>
<td>Y</td>
<td>以公允价值计量且其变动计入其他综合收益的金融资产</td>
</tr>
<tr>
<td>cip_total</td>
<td>float</td>
<td>Y</td>
<td>在建工程(合计)(元)</td>
</tr>
<tr>
<td>oth_pay_total</td>
<td>float</td>
<td>Y</td>
<td>其他应付款(合计)(元)</td>
</tr>
<tr>
<td>long_pay_total</td>
<td>float</td>
<td>Y</td>
<td>长期应付款(合计)(元)</td>
</tr>
<tr>
<td>debt_invest</td>
<td>float</td>
<td>Y</td>
<td>债权投资(元)</td>
</tr>
<tr>
<td>oth_debt_invest</td>
<td>float</td>
<td>Y</td>
<td>其他债权投资(元)</td>
</tr>
<tr>
<td>oth_eq_invest</td>
<td>float</td>
<td>N</td>
<td>其他权益工具投资(元)</td>
</tr>
<tr>
<td>oth_illiq_fin_assets</td>
<td>float</td>
<td>N</td>
<td>其他非流动金融资产(元)</td>
</tr>
<tr>
<td>oth_eq_ppbond</td>
<td>float</td>
<td>N</td>
<td>其他权益工具:永续债(元)</td>
</tr>
<tr>
<td>receiv_financing</td>
<td>float</td>
<td>N</td>
<td>应收款项融资</td>
</tr>
<tr>
<td>use_right_assets</td>
<td>float</td>
<td>N</td>
<td>使用权资产</td>
</tr>
<tr>
<td>lease_liab</td>
<td>float</td>
<td>N</td>
<td>租赁负债</td>
</tr>
<tr>
<td>contract_assets</td>
<td>float</td>
<td>Y</td>
<td>合同资产</td>
</tr>
<tr>
<td>contract_liab</td>
<td>float</td>
<td>Y</td>
<td>合同负债</td>
</tr>
<tr>
<td>accounts_receiv_bill</td>
<td>float</td>
<td>Y</td>
<td>应收票据及应收账款</td>
</tr>
<tr>
<td>accounts_pay</td>
<td>float</td>
<td>Y</td>
<td>应付票据及应付账款</td>
</tr>
<tr>
<td>oth_rcv_total</td>
<td>float</td>
<td>Y</td>
<td>其他应收款(合计)（元）</td>
</tr>
<tr>
<td>fix_assets_total</td>
<td>float</td>
<td>Y</td>
<td>固定资产(合计)(元)</td>
</tr>
<tr>
<td>update_flag</td>
<td>str</td>
<td>Y</td>
<td>更新标识</td>
</tr>
</tbody></table>
接口使用说明

```

pro = ts.pro_api()

df = pro.balancesheet(ts_code='600000.SH', start_date='20180101', end_date='20180730', fields='ts_code,ann_date,f_ann_date,end_date,report_type,comp_type,cap_rese')

```

获取某一季度全部股票数据

```
df2 = pro.balancesheet_vip(period='20181231',fields='ts_code,ann_date,f_ann_date,end_date,report_type,comp_type,cap_rese')

```

数据样例

```
         ts_code  ann_date f_ann_date  end_date report_type comp_type  \
0  600000.SH  20180830   20180830  20180630           1         2   
1  600000.SH  20180428   20180428  20180331           1         2   

             cap_rese  
0  8.176000e+10  
1  8.176000e+10 

```

主要报表类型说明

<table>
<thead>
<tr>
<th>代码</th>
<th>类型</th>
<th>说明</th>
</tr>
</thead>
<tbody><tr>
<td>1</td>
<td>合并报表</td>
<td>上市公司最新报表（默认）</td>
</tr>
<tr>
<td>2</td>
<td>单季合并</td>
<td>单一季度的合并报表</td>
</tr>
<tr>
<td>3</td>
<td>调整单季合并表</td>
<td>调整后的单季合并报表（如果有）</td>
</tr>
<tr>
<td>4</td>
<td>调整合并报表</td>
<td>本年度公布上年同期的财务报表数据，报告期为上年度</td>
</tr>
<tr>
<td>5</td>
<td>调整前合并报表</td>
<td>数据发生变更，将原数据进行保留，即调整前的原数据</td>
</tr>
<tr>
<td>6</td>
<td>母公司报表</td>
<td>该公司母公司的财务报表数据</td>
</tr>
<tr>
<td>7</td>
<td>母公司单季表</td>
<td>母公司的单季度表</td>
</tr>
<tr>
<td>8</td>
<td>母公司调整单季表</td>
<td>母公司调整后的单季表</td>
</tr>
<tr>
<td>9</td>
<td>母公司调整表</td>
<td>该公司母公司的本年度公布上年同期的财务报表数据</td>
</tr>
<tr>
<td>10</td>
<td>母公司调整前报表</td>
<td>母公司调整之前的原始财务报表数据</td>
</tr>
<tr>
<td>11</td>
<td>母公司调整前合并报表</td>
<td>母公司调整之前合并报表原数据</td>
</tr>
<tr>
<td>12</td>
<td>母公司调整前报表</td>
<td>母公司报表发生变更前保留的原数据</td>
</tr>
</tbody></table>

### reference/接口文档/转融券交易明细(停).md

# 转融券交易明细(停）

**文档ID**: 333
**原始链接**: https://tushare.pro/document/2?doc_id=333

---

## 转融券交易明细

接口：slb_sec_detail描述：转融券交易明细限量：单次最大可以提取5000行数据，可循环获取所有历史积分：2000积分每分钟请求200次，5000积分500次请求

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（YYYYMMDD格式，下同）</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期（YYYYMMDD）</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>tenor</td>
<td>str</td>
<td>Y</td>
<td>期 限(天)</td>
</tr>
<tr>
<td>fee_rate</td>
<td>float</td>
<td>Y</td>
<td>融出费率(%)</td>
</tr>
<tr>
<td>lent_qnt</td>
<td>float</td>
<td>Y</td>
<td>转融券融出数量(万股)</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

df = pro.slb_sec_detail(trade_date='20240620')


```

数据示例

```
    trade_date    ts_code   name     tenor fee_rate lent_qnt
0     20240620  000001.SZ   平安银行    14     2.20     1.43
1     20240620  000002.SZ    万科Ａ    14     4.60     2.27
2     20240620  000009.SZ   中国宝安    14     7.10     0.66
3     20240620  000016.SZ   深康佳Ａ    14     1.40     9.68
4     20240620  000031.SZ    大悦城    14     3.80     0.22
..         ...        ...    ...   ...      ...      ...
932   20240620  688789.SH   宏华数科    14     1.40     0.84
933   20240620  688798.SH  XD艾为电    14     1.40     1.32
934   20240620  688819.SH   天能股份    14     2.10     0.74
935   20240620  688981.SH   中芯国际    14     3.10     0.10
936   20240620  689009.SH   九号公司    14     1.40     5.72

```

### reference/接口文档/转融券交易汇总(停).md

# 转融券交易汇总(停）

**文档ID**: 332
**原始链接**: https://tushare.pro/document/2?doc_id=332

---

## 转融券交易汇总

接口：slb_sec描述：转融通转融券交易汇总限量：单次最大可以提取5000行数据，可循环获取所有历史积分：2000积分每分钟请求200次，5000积分500次请求

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（YYYYMMDD格式，下同）</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期（YYYYMMDD）</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>ope_inv</td>
<td>float</td>
<td>Y</td>
<td>期初余量(万股)</td>
</tr>
<tr>
<td>lent_qnt</td>
<td>float</td>
<td>Y</td>
<td>转融券融出数量(万股)</td>
</tr>
<tr>
<td>cls_inv</td>
<td>float</td>
<td>Y</td>
<td>期末余量(万股)</td>
</tr>
<tr>
<td>end_bal</td>
<td>float</td>
<td>Y</td>
<td>期末余额(万元)</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

df = pro.slb_sec(trade_date='20240620')


```

数据示例

```
        trade_date   ts_code   name  ope_inv lent_qnt  cls_inv   end_bal
0      20240620  000001.SZ   平安银行   186.97     1.43   188.40   2004.70
1      20240620  000002.SZ    万科Ａ  3456.26     3.18  3376.80  24346.73
2      20240620  000006.SZ   深振业Ａ    17.08     None    17.08     64.56
3      20240620  000008.SZ   神州高铁    17.07     None    17.07     33.97
4      20240620  000009.SZ   中国宝安   315.61     0.66   310.56   2822.99
...         ...        ...    ...      ...      ...      ...       ...
2249   20240620  688798.SH  XD艾为电    65.35     1.32    63.40   3727.91
2250   20240620  688800.SH    瑞可达     6.49     None     6.36    191.18
2251   20240620  688819.SH   天能股份   108.34     1.05   108.44   2717.34
2252   20240620  688981.SH   中芯国际   303.00    22.45   315.30  15386.64
2253   20240620  689009.SH   九号公司   259.35     5.72   253.62  10583.56

```

### reference/接口文档/转融资交易汇总.md

# 转融资交易汇总

**文档ID**: 331
**原始链接**: https://tushare.pro/document/2?doc_id=331

---

## 转融资交易汇总

接口：slb_len描述：转融通融资汇总限量：单次最大可以提取5000行数据，可循环获取所有历史积分：2000积分每分钟请求200次，5000积分500次请求

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（YYYYMMDD格式，下同）</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>ob</td>
<td>float</td>
<td>Y</td>
<td>期初余额(亿元)</td>
</tr>
<tr>
<td>auc_amount</td>
<td>float</td>
<td>Y</td>
<td>竞价成交金额(亿元)</td>
</tr>
<tr>
<td>repo_amount</td>
<td>float</td>
<td>Y</td>
<td>再借成交金额(亿元)</td>
</tr>
<tr>
<td>repay_amount</td>
<td>float</td>
<td>Y</td>
<td>偿还金额(亿元)</td>
</tr>
<tr>
<td>cb</td>
<td>float</td>
<td>Y</td>
<td>期末余额(亿元)</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

df = pro.slb_len(start_date='20240601', end_date='20240620')


```

数据示例

```
     trade_date    ob auc_amount repo_amount repay_amount     cb
0    20240620  1435.50       None        3.10         3.10  1435.50
1    20240619  1435.50       None        2.70         2.70  1435.50
2    20240618  1440.20       None       29.50        34.20  1435.50
3    20240617  1442.20       None        3.00         5.00  1440.20
4    20240614  1442.20       None        None         None  1442.20
5    20240613  1445.20       None        2.90         5.90  1442.20
6    20240612  1445.20       None        3.30         3.30  1445.20
7    20240611  1454.20       None        2.70        11.70  1445.20
8    20240607  1454.20       None        None         None  1454.20
9    20240606  1454.20       None       26.00        26.00  1454.20
10   20240605  1455.60       None        6.00         7.40  1454.20
11   20240604  1406.00      50.00        6.40         6.80  1455.60
12   20240603  1406.00       None        1.00         1.00  1406.00

```

### reference/接口文档/通用行情接口.md

# 通用行情接口

**文档ID**: 109
**原始链接**: https://tushare.pro/document/2?doc_id=109

---

## 通用行情接口

接口名称：pro_bar，本接口是集成开发接口，部分指标是现用现算更新时间：股票和指数通常在15点～17点之间，数字货币实时更新，具体请参考各接口文档明细。描述：目前整合了股票（未复权、前复权、后复权）、指数、数字货币、ETF基金、期货、期权的行情数据，未来还将整合包括外汇在内的所有交易行情数据，同时提供分钟数据。不同数据对应不同的积分要求，具体请参阅每类数据的文档说明。其它：由于本接口是集成接口，在SDK层做了一些逻辑处理，目前暂时没法用http的方式调取通用行情接口。用户可以访问Tushare的Github，查看源代码完成类似功能。

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>证券代码，不支持多值输入，多值输入获取结果会有重复记录</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期 (日线格式：YYYYMMDD，提取分钟数据请用2019-09-01 09:00:00这种格式)</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期 (日线格式：YYYYMMDD)</td>
</tr>
<tr>
<td>asset</td>
<td>str</td>
<td>Y</td>
<td>资产类别：E股票 I沪深指数 C数字货币 FT期货 FD基金 O期权 CB可转债（v1.2.39），默认E</td>
</tr>
<tr>
<td>adj</td>
<td>str</td>
<td>N</td>
<td>复权类型(只针对股票)：None未复权 qfq前复权 hfq后复权 , 默认None，<strong>目前只支持日线复权</strong>，同时复权机制是根据设定的end_date参数动态复权，采用分红再投模式，具体请参考<a href="https://tushare.pro/document/1?doc_id=122">常见问题列表</a>里的说明。</td>
</tr>
<tr>
<td>freq</td>
<td>str</td>
<td>Y</td>
<td>数据频度 ：支持分钟(min)/日(D)/周(W)/月(M)K线，其中1min表示1分钟（类推1/5/15/30/60分钟） ，默认D。对于分钟数据有600积分用户可以试用（请求2次），正式权限可以参考<a href="https://tushare.pro/document/1?doc_id=290"><u>权限列表说明</u></a> ，使用方法请参考<a href="https://tushare.pro/document/1?doc_id=234">股票分钟使用方法</a>。</td>
</tr>
<tr>
<td>ma</td>
<td>list</td>
<td>N</td>
<td>均线，支持任意合理int数值。注：均线是动态计算，要设置一定时间范围才能获得相应的均线，比如5日均线，开始和结束日期参数跨度必须要超过5日。目前只支持单一个股票提取均线，即需要输入ts_code参数。e.g: ma_5表示5日均价，ma_v_5表示5日均量</td>
</tr>
<tr>
<td>factors</td>
<td>list</td>
<td>N</td>
<td>股票因子（asset='E'有效）支持 tor换手率 vr量比</td>
</tr>
<tr>
<td>adjfactor</td>
<td>str</td>
<td>N</td>
<td>复权因子，在复权数据时，如果此参数为True，返回的数据中则带复权因子，默认为False。 该功能从1.2.33版本开始生效</td>
</tr>
</tbody></table>
输出指标

具体输出的数据指标可参考各行情具体指标：

股票Daily：https://tushare.pro/document/2?doc_id=27

基金Daily：https://tushare.pro/document/2?doc_id=127

期货Daily：https://tushare.pro/document/2?doc_id=138

期权Daily：https://tushare.pro/document/2?doc_id=159

指数Daily：https://tushare.pro/document/2?doc_id=95

接口用例

```

#取000001的前复权行情
df = ts.pro_bar(ts_code='000001.SZ', adj='qfq', start_date='20180101', end_date='20181011')

              ts_code trade_date     open     high      low    close  \
trade_date
20181011    000001.SZ   20181011  1085.71  1097.59  1047.90  1065.19
20181010    000001.SZ   20181010  1138.65  1151.61  1121.36  1128.92
20181009    000001.SZ   20181009  1130.00  1155.93  1122.44  1140.81
20181008    000001.SZ   20181008  1155.93  1165.65  1128.92  1128.92
20180928    000001.SZ   20180928  1164.57  1217.51  1164.57  1193.74

```

```

#取上证指数行情数据

df = ts.pro_bar(ts_code='000001.SH', asset='I', start_date='20180101', end_date='20181011')

In [10]: df.head()
Out[10]:
     ts_code trade_date      close       open       high        low  \
0  000001.SH   20181011  2583.4575  2643.0740  2661.2859  2560.3164
1  000001.SH   20181010  2725.8367  2723.7242  2743.5480  2703.0626
2  000001.SH   20181009  2721.0130  2713.7319  2734.3142  2711.1971
3  000001.SH   20181008  2716.5104  2768.2075  2771.9384  2710.1781
4  000001.SH   20180928  2821.3501  2794.2644  2821.7553  2791.8363

   pre_close    change  pct_chg          vol       amount
0  2725.8367 -142.3792     -5.2233  197150702.0  170057762.5
1  2721.0130    4.8237      0.1773  113485736.0  111312455.3
2  2716.5104    4.5026      0.1657  116771899.0  110292457.8
3  2821.3501 -104.8397     -3.7159  149501388.0  141531551.8
4  2791.7748   29.5753      1.0594  134290456.0  125369989.4

```

```

#均线

df = ts.pro_bar(ts_code='000001.SZ', start_date='20180101', end_date='20181011', ma=[5, 20, 50])

```

注：Tushare pro_bar接口的均价和均量数据是动态计算，想要获取某个时间段的均线，必须要设置start_date日期大于最大均线的日期数，然后自行截取想要日期段。例如，想要获取20190801开始的3日均线，必须设置start_date='20190729'，然后剔除20190801之前的日期记录。

```

#换手率tor，量比vr

df = ts.pro_bar(ts_code='000001.SZ', start_date='20180101', end_date='20181011', factors=['tor', 'vr'])

```

说明

对于pro_api参数，如果在一开始就通过 ts.set_token('xxxx') 设置过token的情况，这个参数就不是必需的。

例如：

```

df = ts.pro_bar(ts_code='000001.SH', asset='I', start_date='20180101', end_date='20181011')

```

### reference/接口文档/通达信板块信息.md

# 通达信板块信息

**文档ID**: 376
**原始链接**: https://tushare.pro/document/2?doc_id=376

---

## 通达信板块信息

接口：tdx_index描述：获取通达信板块基础信息，包括概念板块、行业、风格、地域等限量：单次最大1000条数据，可根据日期参数循环提取权限：用户积累6000积分可调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>板块代码：xxxxxx.TDX</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期(格式：YYYYMMDD）</td>
</tr>
<tr>
<td>idx_type</td>
<td>str</td>
<td>N</td>
<td>板块类型：概念板块、行业板块、风格板块、地区板块</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>板块代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>板块名称</td>
</tr>
<tr>
<td>idx_type</td>
<td>str</td>
<td>Y</td>
<td>板块类型</td>
</tr>
<tr>
<td>idx_count</td>
<td>int</td>
<td>Y</td>
<td>成分个数</td>
</tr>
<tr>
<td>total_share</td>
<td>float</td>
<td>Y</td>
<td>总股本(亿)</td>
</tr>
<tr>
<td>float_share</td>
<td>float</td>
<td>Y</td>
<td>流通股(亿)</td>
</tr>
<tr>
<td>total_mv</td>
<td>float</td>
<td>Y</td>
<td>总市值(亿)</td>
</tr>
<tr>
<td>float_mv</td>
<td>float</td>
<td>Y</td>
<td>流通市值(亿)</td>
</tr>
</tbody></table>
接口示例

```

#获取通达信2025年5月13日的概念板块列表
df = pro.tdx_index(trade_date='20250513', fields='ts_code,name,idx_type,idx_count')


```

数据示例

```
    ts_code           name     idx_type  idx_count
0    880559.TDX   要约收购     风格板块          6
1    880728.TDX   航运概念     概念板块         64
2    880355.TDX   日用化工     行业板块         20
3    880423.TDX   酒店餐饮     行业板块          9
4    880875.TDX   中小银行     风格板块         28
..          ...    ...      ...        ...
477  880528.TDX  军工信息化     概念板块         99
478  880868.TDX   高贝塔值     风格板块        100
479  880430.TDX     航空     行业板块         52
480  880431.TDX     船舶     行业板块         12
481  880914.TDX   军贸概念     概念板块         25

```

### reference/接口文档/通达信板块成分.md

# 通达信板块成分

**文档ID**: 377
**原始链接**: https://tushare.pro/document/2?doc_id=377

---

## 通达信板块成分

接口：tdx_member描述：获取通达信各板块成分股信息限量：单次最大3000条数据，可以根据日期和板块代码循环提取权限：用户积累6000积分可调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>板块代码：xxxxxx.TDX</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期：格式YYYYMMDD</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>板块代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>con_code</td>
<td>str</td>
<td>Y</td>
<td>成分股票代码</td>
</tr>
<tr>
<td>con_name</td>
<td>str</td>
<td>Y</td>
<td>成分股票名称</td>
</tr>
</tbody></table>
接口示例

```

#获取通达信板块2025年5月13日的航运概念板块成分股
df = pro.tdx_member(trade_date='20250513', ts_code='880728.TDX')


```

数据示例

```
       ts_code trade_date   con_code     con_name
0   880728.TDX   20250513  000039.SZ     中集集团
1   880728.TDX   20250513  000088.SZ    盐 田 港
2   880728.TDX   20250513  000507.SZ      珠海港
3   880728.TDX   20250513  000520.SZ     凤凰航运
4   880728.TDX   20250513  000582.SZ     北部湾港
..         ...        ...        ...      ...
59  880728.TDX   20250513  603869.SH     ST智知
60  880728.TDX   20250513  603967.SH     中创物流
61  880728.TDX   20250513  605090.SH     九丰能源
62  880728.TDX   20250513  833171.BJ     国航远洋
63  880728.TDX   20250513  872351.BJ     华光源海

```

### reference/接口文档/通达信板块行情.md

# 通达信板块行情

**文档ID**: 378
**原始链接**: https://tushare.pro/document/2?doc_id=378

---

## 通达信板块行情

接口：tdx_daily描述：获取通达信各板块行情，包括成交和估值等数据限量：单次提取最大3000条数据，可根据板块代码和日期参数循环提取权限：用户积累6000积分可调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>板块代码：xxxxxx.TDX</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期，格式YYYYMMDD,下同</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>结束日期</td>
</tr>
</tbody>
</table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>板块代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘点位</td>
</tr>
<tr>
<td>open</td>
<td>float</td>
<td>Y</td>
<td>开盘点位</td>
</tr>
<tr>
<td>high</td>
<td>float</td>
<td>Y</td>
<td>最高点位</td>
</tr>
<tr>
<td>low</td>
<td>float</td>
<td>Y</td>
<td>最低点位</td>
</tr>
<tr>
<td>pre_close</td>
<td>float</td>
<td>Y</td>
<td>昨日收盘点</td>
</tr>
<tr>
<td>change</td>
<td>float</td>
<td>Y</td>
<td>涨跌点位</td>
</tr>
<tr>
<td>pct_change</td>
<td>float</td>
<td>Y</td>
<td>涨跌幅%</td>
</tr>
<tr>
<td>vol</td>
<td>float</td>
<td>Y</td>
<td>成交量（手）</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>成交额（万元）, 对于期货指数，该字段存储持仓量</td>
</tr>
<tr>
<td>rise</td>
<td>str</td>
<td>Y</td>
<td>收盘涨速%</td>
</tr>
<tr>
<td>vol_ratio</td>
<td>float</td>
<td>Y</td>
<td>量比</td>
</tr>
<tr>
<td>turnover_rate</td>
<td>float</td>
<td>Y</td>
<td>换手%</td>
</tr>
<tr>
<td>swing</td>
<td>float</td>
<td>Y</td>
<td>振幅%</td>
</tr>
<tr>
<td>up_num</td>
<td>int</td>
<td>Y</td>
<td>上涨家数</td>
</tr>
<tr>
<td>down_num</td>
<td>int</td>
<td>Y</td>
<td>下跌家数</td>
</tr>
<tr>
<td>limit_up_num</td>
<td>int</td>
<td>Y</td>
<td>涨停家数</td>
</tr>
<tr>
<td>limit_down_num</td>
<td>int</td>
<td>Y</td>
<td>跌停家数</td>
</tr>
<tr>
<td>lu_days</td>
<td>int</td>
<td>Y</td>
<td>连涨天数</td>
</tr>
<tr>
<td>3day</td>
<td>float</td>
<td>Y</td>
<td>3日涨幅%</td>
</tr>
<tr>
<td>5day</td>
<td>float</td>
<td>Y</td>
<td>5日涨幅%</td>
</tr>
<tr>
<td>10day</td>
<td>float</td>
<td>Y</td>
<td>10日涨幅%</td>
</tr>
<tr>
<td>20day</td>
<td>float</td>
<td>Y</td>
<td>20日涨幅%</td>
</tr>
<tr>
<td>60day</td>
<td>float</td>
<td>Y</td>
<td>60日涨幅%</td>
</tr>
<tr>
<td>mtd</td>
<td>float</td>
<td>Y</td>
<td>月初至今%</td>
</tr>
<tr>
<td>ytd</td>
<td>float</td>
<td>Y</td>
<td>年初至今%</td>
</tr>
<tr>
<td>1year</td>
<td>float</td>
<td>Y</td>
<td>一年涨幅%</td>
</tr>
<tr>
<td>pe</td>
<td>str</td>
<td>Y</td>
<td>市盈率</td>
</tr>
<tr>
<td>pb</td>
<td>str</td>
<td>Y</td>
<td>市净率</td>
</tr>
<tr>
<td>float_mv</td>
<td>float</td>
<td>Y</td>
<td>流通市值(亿)</td>
</tr>
<tr>
<td>ab_total_mv</td>
<td>float</td>
<td>Y</td>
<td>AB股总市值（亿）</td>
</tr>
<tr>
<td>float_share</td>
<td>float</td>
<td>Y</td>
<td>流通股(亿)</td>
</tr>
<tr>
<td>total_share</td>
<td>float</td>
<td>Y</td>
<td>总股本(亿)</td>
</tr>
<tr>
<td>bm_buy_net</td>
<td>float</td>
<td>Y</td>
<td>主买净额(元)</td>
</tr>
<tr>
<td>bm_buy_ratio</td>
<td>float</td>
<td>Y</td>
<td>主买占比%</td>
</tr>
<tr>
<td>bm_net</td>
<td>float</td>
<td>Y</td>
<td>主力净额</td>
</tr>
<tr>
<td>bm_ratio</td>
<td>float</td>
<td>Y</td>
<td>主力占比%</td>
</tr>
</tbody>
</table>
接口示例

```
#获取通达信2025年5月13日概念板块行情
df = pro.tdx_daily(trade_date='20250513')

```

数据示例

```
    ts_code trade_date    close     open     high  ...  total_share  bm_buy_net  bm_buy_ratio     bm_net  bm_ratio
0    880559.TDX   20250513  4344.82  4243.64  4377.61  ...        63.92    -3711.74         -5.99    3460.16      5.58
1    880728.TDX   20250513  1426.69  1417.49  1429.39  ...      2060.22    -6268.93         -0.29   28491.26      1.32
2    880355.TDX   20250513  1432.23  1403.51  1445.14  ...        70.76     -923.37         -0.17   58055.81     10.40
3    880423.TDX   20250513   919.10   907.35   921.78  ...        56.45    12268.21          8.46     420.44      0.29
4    880875.TDX   20250513  1385.67  1365.73  1387.00  ...      1986.86   207359.44         16.90    3214.69      0.26
..          ...        ...      ...      ...      ...  ...          ...         ...           ...        ...       ...
482  880528.TDX   20250513  1298.93  1334.78  1335.18  ...       579.52  -566197.66        -12.66 -285997.36     -6.40
483  880868.TDX   20250513  1359.55  1412.46  1418.79  ...       108.15   -11975.73         -0.80     -89.57     -0.01
484  880430.TDX   20250513  1865.61  1914.31  1914.31  ...       398.07  -333388.49        -10.96 -200437.09     -6.59
485  880431.TDX   20250513   796.66   825.16   825.16  ...       367.64  -246591.46        -23.97 -131926.99    -12.82
486  880914.TDX   20250513  1009.77  1047.47  1047.55  ...       310.96  -337334.58        -10.57 -423231.69    -13.26

```

### reference/接口文档/采购经理指数(PMI).md

# 采购经理指数（PMI）

**文档ID**: 325
**原始链接**: https://tushare.pro/document/2?doc_id=325

---

## 采购经理人指数

接口：cn_pmi描述：采购经理人指数限量：单次最大2000，一次可以提取全部数据权限：用户积累2000积分可以使用，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>m</td>
<td>str</td>
<td>N</td>
<td>月度（202401表示，2024年1月）</td>
</tr>
<tr>
<td>start_m</td>
<td>str</td>
<td>N</td>
<td>开始月度</td>
</tr>
<tr>
<td>end_m</td>
<td>str</td>
<td>N</td>
<td>结束月度（e.g. fields='month,pmi010000,pmi010400'）</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>month</td>
<td>str</td>
<td>N</td>
<td>月份YYYYMM</td>
</tr>
<tr>
<td>pmi010000</td>
<td>float</td>
<td>N</td>
<td>制造业PMI</td>
</tr>
<tr>
<td>pmi010100</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:企业规模/大型企业</td>
</tr>
<tr>
<td>pmi010200</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:企业规模/中型企业</td>
</tr>
<tr>
<td>pmi010300</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:企业规模/小型企业</td>
</tr>
<tr>
<td>pmi010400</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:构成指数/生产指数</td>
</tr>
<tr>
<td>pmi010401</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:构成指数/生产指数:企业规模/大型企业</td>
</tr>
<tr>
<td>pmi010402</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:构成指数/生产指数:企业规模/中型企业</td>
</tr>
<tr>
<td>pmi010403</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:构成指数/生产指数:企业规模/小型企业</td>
</tr>
<tr>
<td>pmi010500</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:构成指数/新订单指数</td>
</tr>
<tr>
<td>pmi010501</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:构成指数/新订单指数:企业规模/大型企业</td>
</tr>
<tr>
<td>pmi010502</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:构成指数/新订单指数:企业规模/中型企业</td>
</tr>
<tr>
<td>pmi010503</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:构成指数/新订单指数:企业规模/小型企业</td>
</tr>
<tr>
<td>pmi010600</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:构成指数/供应商配送时间指数</td>
</tr>
<tr>
<td>pmi010601</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:构成指数/供应商配送时间指数:企业规模/大型企业</td>
</tr>
<tr>
<td>pmi010602</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:构成指数/供应商配送时间指数:企业规模/中型企业</td>
</tr>
<tr>
<td>pmi010603</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:构成指数/供应商配送时间指数:企业规模/小型企业</td>
</tr>
<tr>
<td>pmi010700</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:构成指数/原材料库存指数</td>
</tr>
<tr>
<td>pmi010701</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:构成指数/原材料库存指数:企业规模/大型企业</td>
</tr>
<tr>
<td>pmi010702</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:构成指数/原材料库存指数:企业规模/中型企业</td>
</tr>
<tr>
<td>pmi010703</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:构成指数/原材料库存指数:企业规模/小型企业</td>
</tr>
<tr>
<td>pmi010800</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:构成指数/从业人员指数</td>
</tr>
<tr>
<td>pmi010801</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:构成指数/从业人员指数:企业规模/大型企业</td>
</tr>
<tr>
<td>pmi010802</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:构成指数/从业人员指数:企业规模/中型企业</td>
</tr>
<tr>
<td>pmi010803</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:构成指数/从业人员指数:企业规模/小型企业</td>
</tr>
<tr>
<td>pmi010900</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:其他/新出口订单</td>
</tr>
<tr>
<td>pmi011000</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:其他/进口</td>
</tr>
<tr>
<td>pmi011100</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:其他/采购量</td>
</tr>
<tr>
<td>pmi011200</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:其他/主要原材料购进价格</td>
</tr>
<tr>
<td>pmi011300</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:其他/出厂价格</td>
</tr>
<tr>
<td>pmi011400</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:其他/产成品库存</td>
</tr>
<tr>
<td>pmi011500</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:其他/在手订单</td>
</tr>
<tr>
<td>pmi011600</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:其他/生产经营活动预期</td>
</tr>
<tr>
<td>pmi011700</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:分行业/装备制造业</td>
</tr>
<tr>
<td>pmi011800</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:分行业/高技术制造业</td>
</tr>
<tr>
<td>pmi011900</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:分行业/基础原材料制造业</td>
</tr>
<tr>
<td>pmi012000</td>
<td>float</td>
<td>N</td>
<td>制造业PMI:分行业/消费品制造业</td>
</tr>
<tr>
<td>pmi020100</td>
<td>float</td>
<td>N</td>
<td>非制造业PMI:商务活动</td>
</tr>
<tr>
<td>pmi020101</td>
<td>float</td>
<td>N</td>
<td>非制造业PMI:商务活动:分行业/建筑业</td>
</tr>
<tr>
<td>pmi020102</td>
<td>float</td>
<td>N</td>
<td>非制造业PMI:商务活动:分行业/服务业业</td>
</tr>
<tr>
<td>pmi020200</td>
<td>float</td>
<td>N</td>
<td>非制造业PMI:新订单指数</td>
</tr>
<tr>
<td>pmi020201</td>
<td>float</td>
<td>N</td>
<td>非制造业PMI:新订单指数:分行业/建筑业</td>
</tr>
<tr>
<td>pmi020202</td>
<td>float</td>
<td>N</td>
<td>非制造业PMI:新订单指数:分行业/服务业</td>
</tr>
<tr>
<td>pmi020300</td>
<td>float</td>
<td>N</td>
<td>非制造业PMI:投入品价格指数</td>
</tr>
<tr>
<td>pmi020301</td>
<td>float</td>
<td>N</td>
<td>非制造业PMI:投入品价格指数:分行业/建筑业</td>
</tr>
<tr>
<td>pmi020302</td>
<td>float</td>
<td>N</td>
<td>非制造业PMI:投入品价格指数:分行业/服务业</td>
</tr>
<tr>
<td>pmi020400</td>
<td>float</td>
<td>N</td>
<td>非制造业PMI:销售价格指数</td>
</tr>
<tr>
<td>pmi020401</td>
<td>float</td>
<td>N</td>
<td>非制造业PMI:销售价格指数:分行业/建筑业</td>
</tr>
<tr>
<td>pmi020402</td>
<td>float</td>
<td>N</td>
<td>非制造业PMI:销售价格指数:分行业/服务业</td>
</tr>
<tr>
<td>pmi020500</td>
<td>float</td>
<td>N</td>
<td>非制造业PMI:从业人员指数</td>
</tr>
<tr>
<td>pmi020501</td>
<td>float</td>
<td>N</td>
<td>非制造业PMI:从业人员指数:分行业/建筑业</td>
</tr>
<tr>
<td>pmi020502</td>
<td>float</td>
<td>N</td>
<td>非制造业PMI:从业人员指数:分行业/服务业</td>
</tr>
<tr>
<td>pmi020600</td>
<td>float</td>
<td>N</td>
<td>非制造业PMI:业务活动预期指数</td>
</tr>
<tr>
<td>pmi020601</td>
<td>float</td>
<td>N</td>
<td>非制造业PMI:业务活动预期指数:分行业/建筑业</td>
</tr>
<tr>
<td>pmi020602</td>
<td>float</td>
<td>N</td>
<td>非制造业PMI:业务活动预期指数:分行业/服务业</td>
</tr>
<tr>
<td>pmi020700</td>
<td>float</td>
<td>N</td>
<td>非制造业PMI:新出口订单</td>
</tr>
<tr>
<td>pmi020800</td>
<td>float</td>
<td>N</td>
<td>非制造业PMI:在手订单</td>
</tr>
<tr>
<td>pmi020900</td>
<td>float</td>
<td>N</td>
<td>非制造业PMI:存货</td>
</tr>
<tr>
<td>pmi021000</td>
<td>float</td>
<td>N</td>
<td>非制造业PMI:供应商配送时间</td>
</tr>
<tr>
<td>pmi030000</td>
<td>float</td>
<td>N</td>
<td>中国综合PMI:产出指数</td>
</tr>
</tbody></table>
接口调用

```
pro = ts.pro_api()

#获取指定字段
df = pro.cn_pmi(start_m='201901', end_m='202003', fields='month,pmi010000,pmi010400')

```

数据样例

```
        month pmi010000 pmi010100 pmi010200 pmi010300 pmi010400 pmi010401 pmi010402
0   202403     50.80     51.10     50.60     50.30     52.20     52.70     51.50
1   202402     49.10     50.40     49.10     46.40     49.80     51.20     49.60
2   202401     49.20     50.40     48.90     47.20     51.30     52.30     52.40
3   202312     49.00     50.00     48.70     47.30     50.20     51.50     50.10
4   202311     49.40     50.50     48.80     47.80     50.70     52.10     50.50
5   202310     49.50     50.70     48.70     47.90     50.90     53.10     49.00
6   202309     50.20     51.60     49.60     48.00     52.70     54.40     52.40
7   202308     49.70     50.80     49.60     47.70     51.90     53.70     51.60
8   202307     49.30     50.30     49.00     47.40     50.20     52.00     49.50
9   202306     49.00     50.30     48.90     46.40     50.30     52.70     50.20
10  202305     48.80     50.00     47.60     47.90     49.60     51.50     48.00
11  202304     49.20     49.30     49.20     49.00     50.20     50.10     49.80
12  202303     51.90     53.60     50.30     50.40     54.60     57.20     52.60
13  202302     52.60     53.70     52.00     51.20     56.70     58.20     56.60
14  202301     50.10     52.30     48.60     47.20     49.80     53.10     47.20

```

### reference/接口文档/销售机构公募基金销售保有规模.md

# 销售机构公募基金销售保有规模

**文档ID**: 266
**原始链接**: https://tushare.pro/document/2?doc_id=266

---

## 销售机构公募基金销售保有规模

接口：fund_sales_vol描述：获取销售机构公募基金销售保有规模数据，本数据从2021年Q1开始公布，季度更新限量：单次最大500行数据，目前总量只有100行，未来随着数据量增加会提高上限

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>year</td>
<td>str</td>
<td>N</td>
<td>年度</td>
</tr>
<tr>
<td>quarter</td>
<td>str</td>
<td>N</td>
<td>季度</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>N</td>
<td>机构名称</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>year</td>
<td>int</td>
<td>Y</td>
<td>年度</td>
</tr>
<tr>
<td>quarter</td>
<td>str</td>
<td>Y</td>
<td>季度</td>
</tr>
<tr>
<td>inst_name</td>
<td>str</td>
<td>Y</td>
<td>销售机构</td>
</tr>
<tr>
<td>fund_scale</td>
<td>float</td>
<td>Y</td>
<td>股票+混合公募基金保有规模（亿元）</td>
</tr>
<tr>
<td>scale</td>
<td>float</td>
<td>Y</td>
<td>非货币市场公募基金保有规模（亿元）</td>
</tr>
<tr>
<td>rank</td>
<td>int</td>
<td>Y</td>
<td>排名</td>
</tr>
</tbody></table>
接口示例

```

pro = ts.pro_api()

df = pro.fund_sales_vol()


```

数据示例

```
     year quarter         inst_name           fund_scale   scale  rank
0   2021      Q1        招商银行股份有限公司    6711.00  7079.00     1
1   2021      Q1    蚂蚁（杭州）基金销售有限公司    5719.00  8901.00     2
2   2021      Q1      中国工商银行股份有限公司    4992.00  5366.00     3
3   2021      Q1      中国建设银行股份有限公司    3794.00  4101.00     4
4   2021      Q1      上海天天基金销售有限公司    3750.00  4324.00     5
..   ...     ...               ...        ...      ...   ...
95  2021      Q1        万联证券股份有限公司      22.00    23.00    96
96  2021      Q1     北京度小满基金销售有限公司      22.00    29.00    97
97  2021      Q1        大同证券有限责任公司      22.00    25.00    98
98  2021      Q1  宜信普泽（北京）基金销售有限公司      21.00    36.00    99
99  2021      Q1      恒生银行（中国）有限公司      20.00    22.00   100

[100 rows x 6 columns]
```

注：

1、股票+混合公募基金保有规模精确至0.01亿元进行排序。

2、表中所述“保有规模”包括各类投资者通过基金代销机构认申购公募基金（含交易所场内基金）及已参公规范的券商大集合产品形成的保有规模。

### reference/接口文档/限售股解禁.md

# 限售股解禁

**文档ID**: 160
**原始链接**: https://tushare.pro/document/2?doc_id=160

---

## 限售股解禁

接口：share_float描述：获取限售股解禁限量：单次最大6000条，总量不限制积分：120分可调取，每分钟内限制次数，超过5000积分频次相对较高，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS股票代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>N</td>
<td>公告日期（日期格式：YYYYMMDD，下同）</td>
</tr>
<tr>
<td>float_date</td>
<td>str</td>
<td>N</td>
<td>解禁日期</td>
</tr>
<tr>
<td>start_date</td>
<td>str</td>
<td>N</td>
<td>解禁开始日期</td>
</tr>
<tr>
<td>end_date</td>
<td>str</td>
<td>N</td>
<td>解禁结束日期</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS代码</td>
</tr>
<tr>
<td>ann_date</td>
<td>str</td>
<td>Y</td>
<td>公告日期</td>
</tr>
<tr>
<td>float_date</td>
<td>str</td>
<td>Y</td>
<td>解禁日期</td>
</tr>
<tr>
<td>float_share</td>
<td>float</td>
<td>Y</td>
<td>流通股份(股)</td>
</tr>
<tr>
<td>float_ratio</td>
<td>float</td>
<td>Y</td>
<td>流通股份占总股本比率</td>
</tr>
<tr>
<td>holder_name</td>
<td>str</td>
<td>Y</td>
<td>股东名称</td>
</tr>
<tr>
<td>share_type</td>
<td>str</td>
<td>Y</td>
<td>股份类型</td>
</tr>
</tbody></table>
接口使用

```

pro = ts.pro_api()

df = pro.share_float(ann_date='20181220')

```

数据示例

```
    ts_code    ann_date float_date  float_share  float_ratio         holder_name  \
0   000998.SZ  20181220   20211221   25076106.0       1.9041              王义波   
1   000998.SZ  20181220   20211221   11265340.0       0.8554              彭泽斌   
2   000998.SZ  20181220   20211221   10820446.0       0.8216               杨蔚   
3   000998.SZ  20181220   20211221    2704317.0       0.2053               王宏   
4   000998.SZ  20181220   20211221    2704317.0       0.2053              姜书贤   
5   000998.SZ  20181220   20211221    2952186.0       0.2242              谢玉迁   
6   000998.SZ  20181220   20211221    3022098.0       0.2295              陆利行   
7   000998.SZ  20181220   20211221     190668.0       0.0145              史泽琪   
8   000998.SZ  20181220   20211221     190668.0       0.0145               张林   
9   000998.SZ  20181220   20211221      95334.0       0.0072              孙继明   
10  000998.SZ  20181220   20211221      95334.0       0.0072              王青才   
11  000998.SZ  20181220   20211221      95334.0       0.0072               刘榜   
12  000998.SZ  20181220   20211221      63556.0       0.0048               朱静   
13  000998.SZ  20181220   20211221      63556.0       0.0048              陈亮亮   
14  000998.SZ  20181220   20211221      63556.0       0.0048              杜培林   
15  000998.SZ  20181220   20211221      63556.0       0.0048               高飞   
16  000998.SZ  20181220   20211221      63556.0       0.0048              胡素华   
17  000998.SZ  20181220   20211221      63556.0       0.0048              王明磊   
18  000998.SZ  20181220   20211221      63556.0       0.0048              刘占才   
19  000998.SZ  20181220   20211221      63556.0       0.0048              傅兆作   
20  000998.SZ  20181220   20211221      63556.0       0.0048              应银链   

     share_type  
0        定增股份  
1        定增股份  
2        定增股份  
3        定增股份  
4        定增股份  
5        定增股份  
6        定增股份  
7        定增股份  
8        定增股份  
9        定增股份  
10       定增股份  
11       定增股份  
12       定增股份  
13       定增股份  
14       定增股份  
15       定增股份  
16       定增股份  
17       定增股份  
18       定增股份  
19       定增股份  
20       定增股份  

```

### reference/接口文档/题材成分(开盘啦).md

# 题材成分（开盘啦）

**文档ID**: 351
**原始链接**: https://tushare.pro/document/2?doc_id=351

---

## 开盘啦题材成分

接口：kpl_concept_cons描述：获取开盘啦概念题材的成分股限量：单次最大3000条，可根据代码和日期循环获取全部数据积分：5000积分可提取数据，具体请参阅积分获取办法

注：开盘啦是一个优秀的专业打板app，有兴趣的用户可以自行下载安装。本接口仅限用于量化研究，如需商业用途，请自行联系开盘APP官方。此接口因源站改版暂无新增数据

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（YYYYMMDD格式）</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>题材代码（xxxxxx.KP格式）</td>
</tr>
<tr>
<td>con_code</td>
<td>str</td>
<td>N</td>
<td>成分代码（xxxxxx.SH格式）</td>
</tr>
</tbody>
</table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>题材ID</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>题材名称</td>
</tr>
<tr>
<td>con_name</td>
<td>str</td>
<td>Y</td>
<td>股票名称</td>
</tr>
<tr>
<td>con_code</td>
<td>str</td>
<td>Y</td>
<td>股票代码</td>
</tr>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>desc</td>
<td>str</td>
<td>Y</td>
<td>描述</td>
</tr>
<tr>
<td>hot_num</td>
<td>None</td>
<td>Y</td>
<td>人气值</td>
</tr>
</tbody>
</table>
接口用法

```
pro = ts.pro_api()

df = pro.kpl_concept_cons(trade_date='20241014')

```

数据样例

```
        ts_code      name     ts_name con_code trade_date
0     000111.KP  化债概念    信达地产  600657.SH   20241014
1     000111.KP  化债概念    银宝山新  002786.SZ   20241014
2     000111.KP  化债概念    摩恩电气  002451.SZ   20241014
3     000111.KP  化债概念    光大嘉宝  600622.SH   20241014
4     000111.KP  化债概念    海德股份  000567.SZ   20241014
...         ...   ...     ...        ...        ...
2995  000229.KP    电力    特变电工  600089.SH   20241014
2996  000229.KP    电力    中国西电  601179.SH   20241014
2997  000229.KP    电力    金盘科技  688676.SH   20241014
2998  000229.KP    电力    思源电气  002028.SZ   20241014
2999  000229.KP    电力    明阳电气  301291.SZ   20241014

```

### reference/接口文档/题材数据(开盘啦).md

# 题材数据（开盘啦）

**文档ID**: 350
**原始链接**: https://tushare.pro/document/2?doc_id=350

---

## 开盘啦题材库

接口：kpl_concept描述：获取开盘啦概念题材列表，每天盘后更新限量：单次最大5000条，可根据日期循环获取历史数据积分：5000积分可提取数据，具体请参阅积分获取办法

注：开盘啦是一个优秀的专业打板app，有兴趣的用户可以自行下载安装。本接口仅限用于量化研究，如需商业用途，请自行联系开盘APP官方。此接口因源站改版暂无新增数据

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>trade_date</td>
<td>str</td>
<td>N</td>
<td>交易日期（YYYYMMDD格式）</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>题材代码（xxxxxx.KP格式）</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>N</td>
<td>题材名称</td>
</tr>
</tbody>
</table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody>
<tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>题材代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>题材名称</td>
</tr>
<tr>
<td>z_t_num</td>
<td>None</td>
<td>Y</td>
<td>涨停数量</td>
</tr>
<tr>
<td>up_num</td>
<td>str</td>
<td>Y</td>
<td>排名上升位数</td>
</tr>
</tbody>
</table>
接口用法

```
pro = ts.pro_api()

df = pro.kpl_concept(trade_date='20241014')

```

数据样例

```
    trade_date    ts_code     name      z_t_num up_num
0     20241014  000111.KP     化债概念       15      0
1     20241014  000262.KP     跨境支付        2      0
2     20241014  000039.KP     华为鸿蒙        8      0
3     20241014  000259.KP   墨脱水电概念        3     68
4     20241014  000276.KP   神经网络概念        1      0
..         ...        ...      ...      ...    ...
160   20241014  000267.KP     乙游概念        0      0
161   20241014  000203.KP      碳纤维        0      0
162   20241014  000167.KP   冷锻工艺概念        0      0
163   20241014  000059.KP    一体化压铸        0      0
164   20241014  000266.KP  集换式卡牌概念        0      0

```

### reference/接口文档/龙虎榜机构交易单.md

# 龙虎榜机构交易单

**文档ID**: 107
**原始链接**: https://tushare.pro/document/2?doc_id=107

---

## 龙虎榜机构明细

接口：top_inst描述：龙虎榜机构成交明细限量：单次请求最大返回10000行数据，可根据参数循环获取全部历史积分：用户需要至少5000积分才可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>TS代码</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS代码</td>
</tr>
<tr>
<td>exalter</td>
<td>str</td>
<td>Y</td>
<td>营业部名称</td>
</tr>
<tr>
<td>side</td>
<td>str</td>
<td>Y</td>
<td>买卖类型0：买入金额最大的前5名， 1：卖出金额最大的前5名</td>
</tr>
<tr>
<td>buy</td>
<td>float</td>
<td>Y</td>
<td>买入额（元）</td>
</tr>
<tr>
<td>buy_rate</td>
<td>float</td>
<td>Y</td>
<td>买入占总成交比例</td>
</tr>
<tr>
<td>sell</td>
<td>float</td>
<td>Y</td>
<td>卖出额（元）</td>
</tr>
<tr>
<td>sell_rate</td>
<td>float</td>
<td>Y</td>
<td>卖出占总成交比例</td>
</tr>
<tr>
<td>net_buy</td>
<td>float</td>
<td>Y</td>
<td>净成交额（元）</td>
</tr>
<tr>
<td>reason</td>
<td>str</td>
<td>Y</td>
<td>上榜理由</td>
</tr>
</tbody></table>
接口用法

```
pro = ts.pro_api()

df = pro.top_inst(trade_date='20210525')

或者

df = pro.query('top_inst', trade_date='20210524', ts_code='000592.SZ', fileds='trade_date,buy,sell,side,reason')

```

```
   trade_date          buy         sell side                   reason
0    20210524  19627524.05  25593683.67    0              涨幅偏离值达7%的证券
1    20210524   9091252.00  18009704.00    0              涨幅偏离值达7%的证券
2    20210524  35168640.99  13344062.12    0              涨幅偏离值达7%的证券
3    20210524  18812912.60  12121352.00    0              涨幅偏离值达7%的证券
4    20210524   1684986.00  12076417.00    0              涨幅偏离值达7%的证券
5    20210524  37071259.81   3956982.00    1              涨幅偏离值达7%的证券
6    20210524  35168640.99  13344062.12    1              涨幅偏离值达7%的证券
7    20210524  21487772.44     84795.00    1              涨幅偏离值达7%的证券
8    20210524  19627524.05  25593683.67    1              涨幅偏离值达7%的证券
9    20210524  18812912.60  12121352.00    1              涨幅偏离值达7%的证券
10   20210524  28720777.05  53009929.06    0  连续三个交易日内，涨幅偏离值累计达20%的证券
11   20210524  35504648.99  46382533.92    0  连续三个交易日内，涨幅偏离值累计达20%的证券
12   20210524  35344119.44  46305551.88    0  连续三个交易日内，涨幅偏离值累计达20%的证券
13   20210524   9091252.00  26481086.00    0  连续三个交易日内，涨幅偏离值累计达20%的证券
14   20210524  23609443.87  23791701.41    0  连续三个交易日内，涨幅偏离值累计达20%的证券
15   20210524  49699663.21   3956982.00    1  连续三个交易日内，涨幅偏离值累计达20%的证券
16   20210524  35504648.99  46382533.92    1  连续三个交易日内，涨幅偏离值累计达20%的证券
17   20210524  35344119.44  46305551.88    1  连续三个交易日内，涨幅偏离值累计达20%的证券
18   20210524  29607924.52  19374138.00    1  连续三个交易日内，涨幅偏离值累计达20%的证券
19   20210524  28720777.05  53009929.06    1  连续三个交易日内，涨幅偏离值累计达20%的证券

```

### reference/接口文档/龙虎榜每日统计单.md

# 龙虎榜每日统计单

**文档ID**: 106
**原始链接**: https://tushare.pro/document/2?doc_id=106

---

## 龙虎榜每日明细

接口：top_list描述：龙虎榜每日交易明细数据历史： 2005年至今限量：单次请求返回最大10000行数据，可通过参数循环获取全部历史积分：用户需要至少2000积分才可以调取，具体请参阅积分获取办法

输入参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>必选</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>N</td>
<td>股票代码</td>
</tr>
</tbody></table>
输出参数

<table>
<thead>
<tr>
<th>名称</th>
<th>类型</th>
<th>默认显示</th>
<th>描述</th>
</tr>
</thead>
<tbody><tr>
<td>trade_date</td>
<td>str</td>
<td>Y</td>
<td>交易日期</td>
</tr>
<tr>
<td>ts_code</td>
<td>str</td>
<td>Y</td>
<td>TS代码</td>
</tr>
<tr>
<td>name</td>
<td>str</td>
<td>Y</td>
<td>名称</td>
</tr>
<tr>
<td>close</td>
<td>float</td>
<td>Y</td>
<td>收盘价</td>
</tr>
<tr>
<td>pct_change</td>
<td>float</td>
<td>Y</td>
<td>涨跌幅</td>
</tr>
<tr>
<td>turnover_rate</td>
<td>float</td>
<td>Y</td>
<td>换手率</td>
</tr>
<tr>
<td>amount</td>
<td>float</td>
<td>Y</td>
<td>总成交额</td>
</tr>
<tr>
<td>l_sell</td>
<td>float</td>
<td>Y</td>
<td>龙虎榜卖出额</td>
</tr>
<tr>
<td>l_buy</td>
<td>float</td>
<td>Y</td>
<td>龙虎榜买入额</td>
</tr>
<tr>
<td>l_amount</td>
<td>float</td>
<td>Y</td>
<td>龙虎榜成交额</td>
</tr>
<tr>
<td>net_amount</td>
<td>float</td>
<td>Y</td>
<td>龙虎榜净买入额</td>
</tr>
<tr>
<td>net_rate</td>
<td>float</td>
<td>Y</td>
<td>龙虎榜净买额占比</td>
</tr>
<tr>
<td>amount_rate</td>
<td>float</td>
<td>Y</td>
<td>龙虎榜成交额占比</td>
</tr>
<tr>
<td>float_values</td>
<td>float</td>
<td>Y</td>
<td>当日流通市值</td>
</tr>
<tr>
<td>reason</td>
<td>str</td>
<td>Y</td>
<td>上榜理由</td>
</tr>
</tbody></table>
接口用户

```

pro = ts.pro_api()

df = pro.top_list(trade_date='20180928')

或者

df = pro.query('top_list', trade_date='20180928', ts_code='002219.SZ')

```

数据样例

```
    trade_date    ts_code  name   close  pct_change  turnover_rate  \
0    20180928  000007.SZ   全新好   7.830    -10.0000           0.24   
1    20180928  000017.SZ  深中华A   4.660      9.9057           7.44   
2    20180928  000505.SZ  京粮控股   5.750      9.9426           3.61   
3    20180928  000566.SZ  海南海药   6.120     10.0719           2.51   
4    20180928  000593.SZ  大通燃气   7.990     -8.0552          13.37   
5    20180928  000971.SZ  高升控股   3.990     -9.9323           0.94   
6    20180928  002219.SZ  恒康医疗   4.360     10.1010           7.11   
7    20180928  002219.SZ  恒康医疗   4.360     10.1010           7.11   
8    20180928  002333.SZ  罗普斯金   9.500     -9.9526           0.24   
9    20180928  002445.SZ  中南文化   3.140     -6.5476          11.66   
10   20180928  002813.SZ  路畅科技  25.500     10.0086          18.48   
11   20180928  002892.SZ   科力尔  29.970      2.8130          25.67   
12   20180928  002917.SZ   金奥博  29.120      6.1611          28.33   
13   20180928  002923.SZ  润都股份  26.700      0.0000          25.56   
14   20180928  002930.SZ  宏川智慧  30.990     10.0106          12.22   
15   20180928  002931.SZ  锋龙股份  35.310     10.0000          20.39   

         amount        l_sell         l_buy      l_amount    net_amount  \
0    13736952.0  1.373695e+07  9.071055e+06  2.280801e+07 -4.665897e+06   
1   101054192.0  7.329639e+06  2.836120e+07  3.569084e+07  2.103156e+07   
2    74555564.0  8.547019e+06  2.143432e+07  2.998134e+07  1.288731e+07   
3   165464131.0  2.555165e+07  2.192522e+07  4.747687e+07 -3.626437e+06   
4   307769383.0  4.250203e+07  1.169383e+07  5.419587e+07 -3.080820e+07   
5    22255422.0  5.998390e+06  3.371550e+06  9.369940e+06 -2.626840e+06   
6   550236631.0  4.180139e+07  3.942085e+07  8.122223e+07 -2.380538e+06   
7   800737935.0  6.724486e+07  5.763500e+07  1.248799e+08 -9.609865e+06   
8    10943050.0  1.094305e+07  2.862350e+06  1.380540e+07 -8.080700e+06   
9   477766761.0  3.059160e+07  7.482957e+07  1.054212e+08  4.423796e+07   
10  138607013.0  1.219620e+07  2.408786e+07  3.628407e+07  1.189166e+07   
11  199046728.0  5.973278e+07  3.066344e+07  9.039623e+07 -2.906934e+07   
12  229118953.0  1.285196e+07  1.632610e+07  2.917805e+07  3.474138e+06   
13  203570158.0  4.148259e+07  2.583138e+07  6.731397e+07 -1.565121e+07   
14  226882184.0  1.456010e+07  6.502630e+07  7.958640e+07  5.046621e+07   
15  151875439.0  2.016411e+07  2.434384e+07  4.450795e+07  4.179725e+06  

    net_rate  amount_rate  float_values  \
0     -33.97       166.03  2.419063e+09   
1      20.81        35.32  1.411891e+09   
2      17.29        40.21  2.072708e+09   
3      -2.19        28.69  6.751556e+09   
4     -10.01        17.61  2.235541e+09   
5     -11.80        42.10  2.359132e+09   
6      -0.43        14.76  8.132328e+09   
7      -1.20        15.60  8.132328e+09   
8     -73.84       126.16  4.607212e+09   
9       9.26        22.07  4.078696e+09   
10      8.58        26.18  7.650000e+08   
11    -14.60        45.41  7.892899e+08   
12      1.52        12.73  8.232224e+08   
13     -7.69        33.07  8.010000e+08   
14     22.24        35.08  1.885122e+09   
15      2.75        29.31  7.845882e+08  

                          reason  
0      日跌幅偏离值达到7%的前五只证券  
1      日涨幅偏离值达到7%的前五只证券  
2      日涨幅偏离值达到7%的前五只证券  
3      日涨幅偏离值达到7%的前五只证券  
4      日跌幅偏离值达到7%的前五只证券  
5      日跌幅偏离值达到7%的前五只证券  
6      日涨幅偏离值达到7%的前五只证券  
7      连续三个交易日内，涨幅偏离值累计达到20%的证券  
8      日跌幅偏离值达到7%的前五只证券  
9      日跌幅偏离值达到7%的前五只证券  
10     日涨幅偏离值达到7%的前五只证券  
11     日换手率达到20%的前五只证券  
12     日换手率达到20%的前五只证券  
13     日换手率达到20%的前五只证券  
14     日涨幅偏离值达到7%的前五只证券  
15     日涨幅偏离值达到7%的前五只证券  

```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "stanleychanh",
  "slug": "tushare-finance",
  "displayName": "tushare-finance",
  "latest": {
    "version": "2.0.6",
    "publishedAt": 1771038127506,
    "commit": "https://github.com/openclaw/skills/commit/98caccb2a2de2b980fef1c0919aafe63a37852ef"
  },
  "history": []
}
```

### metadata.json

```json
{
  "name": "tushare-finance",
  "version": "2.0.6",
  "description": "获取中国金融市场数据（A股、港股、美股、基金、期货、债券）。支持220+个Tushare Pro接口：股票行情、财务报表、宏观经济指标。提供Python API客户端、命令行工具和批量导出功能。",
  "author": "StanleyChanH",
  "tags": ["金融数据", "A股", "港股", "美股", "量化", "股票", "基金", "期货", "Tushare", "财务数据", "宏观经济"],
  "repository": "https://github.com/StanleyChanH/Tushare-Finance-Skill-for-Claude-Code",
  "license": "Apache-2.0",
  "dependencies": {
    "python": ">=3.8",
    "packages": ["tushare>=1.3.0", "pandas>=2.0.0", "openpyxl>=3.1.0"]
  },
  "openclaw": {
    "requires": {
      "bins": ["python3"],
      "env": ["TUSHARE_TOKEN"]
    }
  }
}
```

### reference/all_links.json

```json
[
  {
    "name": "股票数据",
    "url": "https://tushare.pro/document/2?doc_id=14",
    "doc_id": "14",
    "level": 1
  },
  {
    "name": "基础数据",
    "url": "https://tushare.pro/document/2?doc_id=24",
    "doc_id": "24",
    "level": 1
  },
  {
    "name": "股票列表",
    "url": "https://tushare.pro/document/2?doc_id=25",
    "doc_id": "25",
    "level": 1
  },
  {
    "name": "每日股本（盘前）",
    "url": "https://tushare.pro/document/2?doc_id=329",
    "doc_id": "329",
    "level": 1
  },
  {
    "name": "交易日历",
    "url": "https://tushare.pro/document/2?doc_id=26",
    "doc_id": "26",
    "level": 1
  },
  {
    "name": "ST股票列表",
    "url": "https://tushare.pro/document/2?doc_id=397",
    "doc_id": "397",
    "level": 1
  },
  {
    "name": "沪深港通股票列表",
    "url": "https://tushare.pro/document/2?doc_id=398",
    "doc_id": "398",
    "level": 1
  },
  {
    "name": "股票曾用名",
    "url": "https://tushare.pro/document/2?doc_id=100",
    "doc_id": "100",
    "level": 1
  },
  {
    "name": "上市公司基本信息",
    "url": "https://tushare.pro/document/2?doc_id=112",
    "doc_id": "112",
    "level": 1
  },
  {
    "name": "上市公司管理层",
    "url": "https://tushare.pro/document/2?doc_id=193",
    "doc_id": "193",
    "level": 1
  },
  {
    "name": "管理层薪酬和持股",
    "url": "https://tushare.pro/document/2?doc_id=194",
    "doc_id": "194",
    "level": 1
  },
  {
    "name": "北交所新旧代码对照",
    "url": "https://tushare.pro/document/2?doc_id=375",
    "doc_id": "375",
    "level": 1
  },
  {
    "name": "IPO新股上市",
    "url": "https://tushare.pro/document/2?doc_id=123",
    "doc_id": "123",
    "level": 1
  },
  {
    "name": "股票历史列表",
    "url": "https://tushare.pro/document/2?doc_id=262",
    "doc_id": "262",
    "level": 1
  },
  {
    "name": "行情数据",
    "url": "https://tushare.pro/document/2?doc_id=15",
    "doc_id": "15",
    "level": 1
  },
  {
    "name": "历史日线",
    "url": "https://tushare.pro/document/2?doc_id=27",
    "doc_id": "27",
    "level": 1
  },
  {
    "name": "实时日线",
    "url": "https://tushare.pro/document/2?doc_id=372",
    "doc_id": "372",
    "level": 1
  },
  {
    "name": "历史分钟",
    "url": "https://tushare.pro/document/2?doc_id=370",
    "doc_id": "370",
    "level": 1
  },
  {
    "name": "实时分钟",
    "url": "https://tushare.pro/document/2?doc_id=374",
    "doc_id": "374",
    "level": 1
  },
  {
    "name": "周线行情",
    "url": "https://tushare.pro/document/2?doc_id=144",
    "doc_id": "144",
    "level": 1
  },
  {
    "name": "月线行情",
    "url": "https://tushare.pro/document/2?doc_id=145",
    "doc_id": "145",
    "level": 1
  },
  {
    "name": "复权行情",
    "url": "https://tushare.pro/document/2?doc_id=146",
    "doc_id": "146",
    "level": 1
  },
  {
    "name": "周/月线行情(每日更新)",
    "url": "https://tushare.pro/document/2?doc_id=336",
    "doc_id": "336",
    "level": 1
  },
  {
    "name": "周/月线复权行情(每日更新)",
    "url": "https://tushare.pro/document/2?doc_id=365",
    "doc_id": "365",
    "level": 1
  },
  {
    "name": "复权因子",
    "url": "https://tushare.pro/document/2?doc_id=28",
    "doc_id": "28",
    "level": 1
  },
  {
    "name": "实时Tick（爬虫）",
    "url": "https://tushare.pro/document/2?doc_id=315",
    "doc_id": "315",
    "level": 1
  },
  {
    "name": "实时成交（爬虫）",
    "url": "https://tushare.pro/document/2?doc_id=316",
    "doc_id": "316",
    "level": 1
  },
  {
    "name": "实时排名（爬虫）",
    "url": "https://tushare.pro/document/2?doc_id=317",
    "doc_id": "317",
    "level": 1
  },
  {
    "name": "每日指标",
    "url": "https://tushare.pro/document/2?doc_id=32",
    "doc_id": "32",
    "level": 1
  },
  {
    "name": "通用行情接口",
    "url": "https://tushare.pro/document/2?doc_id=109",
    "doc_id": "109",
    "level": 1
  },
  {
    "name": "每日涨跌停价格",
    "url": "https://tushare.pro/document/2?doc_id=183",
    "doc_id": "183",
    "level": 1
  },
  {
    "name": "每日停复牌信息",
    "url": "https://tushare.pro/document/2?doc_id=214",
    "doc_id": "214",
    "level": 1
  },
  {
    "name": "沪深股通十大成交股",
    "url": "https://tushare.pro/document/2?doc_id=48",
    "doc_id": "48",
    "level": 1
  },
  {
    "name": "港股通十大成交股",
    "url": "https://tushare.pro/document/2?doc_id=49",
    "doc_id": "49",
    "level": 1
  },
  {
    "name": "港股通每日成交统计",
    "url": "https://tushare.pro/document/2?doc_id=196",
    "doc_id": "196",
    "level": 1
  },
  {
    "name": "港股通每月成交统计",
    "url": "https://tushare.pro/document/2?doc_id=197",
    "doc_id": "197",
    "level": 1
  },
  {
    "name": "备用行情",
    "url": "https://tushare.pro/document/2?doc_id=255",
    "doc_id": "255",
    "level": 1
  },
  {
    "name": "财务数据",
    "url": "https://tushare.pro/document/2?doc_id=16",
    "doc_id": "16",
    "level": 1
  },
  {
    "name": "利润表",
    "url": "https://tushare.pro/document/2?doc_id=33",
    "doc_id": "33",
    "level": 1
  },
  {
    "name": "资产负债表",
    "url": "https://tushare.pro/document/2?doc_id=36",
    "doc_id": "36",
    "level": 1
  },
  {
    "name": "现金流量表",
    "url": "https://tushare.pro/document/2?doc_id=44",
    "doc_id": "44",
    "level": 1
  },
  {
    "name": "业绩预告",
    "url": "https://tushare.pro/document/2?doc_id=45",
    "doc_id": "45",
    "level": 1
  },
  {
    "name": "业绩快报",
    "url": "https://tushare.pro/document/2?doc_id=46",
    "doc_id": "46",
    "level": 1
  },
  {
    "name": "分红送股数据",
    "url": "https://tushare.pro/document/2?doc_id=103",
    "doc_id": "103",
    "level": 1
  },
  {
    "name": "财务指标数据",
    "url": "https://tushare.pro/document/2?doc_id=79",
    "doc_id": "79",
    "level": 1
  },
  {
    "name": "财务审计意见",
    "url": "https://tushare.pro/document/2?doc_id=80",
    "doc_id": "80",
    "level": 1
  },
  {
    "name": "主营业务构成",
    "url": "https://tushare.pro/document/2?doc_id=81",
    "doc_id": "81",
    "level": 1
  },
  {
    "name": "财报披露日期表",
    "url": "https://tushare.pro/document/2?doc_id=162",
    "doc_id": "162",
    "level": 1
  },
  {
    "name": "参考数据",
    "url": "https://tushare.pro/document/2?doc_id=17",
    "doc_id": "17",
    "level": 1
  },
  {
    "name": "前十大股东",
    "url": "https://tushare.pro/document/2?doc_id=61",
    "doc_id": "61",
    "level": 1
  },
  {
    "name": "前十大流通股东",
    "url": "https://tushare.pro/document/2?doc_id=62",
    "doc_id": "62",
    "level": 1
  },
  {
    "name": "股权质押统计数据",
    "url": "https://tushare.pro/document/2?doc_id=110",
    "doc_id": "110",
    "level": 1
  },
  {
    "name": "股权质押明细数据",
    "url": "https://tushare.pro/document/2?doc_id=111",
    "doc_id": "111",
    "level": 1
  },
  {
    "name": "股票回购",
    "url": "https://tushare.pro/document/2?doc_id=124",
    "doc_id": "124",
    "level": 1
  },
  {
    "name": "限售股解禁",
    "url": "https://tushare.pro/document/2?doc_id=160",
    "doc_id": "160",
    "level": 1
  },
  {
    "name": "大宗交易",
    "url": "https://tushare.pro/document/2?doc_id=161",
    "doc_id": "161",
    "level": 1
  },
  {
    "name": "股票开户数据（停）",
    "url": "https://tushare.pro/document/2?doc_id=164",
    "doc_id": "164",
    "level": 1
  },
  {
    "name": "股票开户数据（旧）",
    "url": "https://tushare.pro/document/2?doc_id=165",
    "doc_id": "165",
    "level": 1
  },
  {
    "name": "股东人数",
    "url": "https://tushare.pro/document/2?doc_id=166",
    "doc_id": "166",
    "level": 1
  },
  {
    "name": "股东增减持",
    "url": "https://tushare.pro/document/2?doc_id=175",
    "doc_id": "175",
    "level": 1
  },
  {
    "name": "特色数据",
    "url": "https://tushare.pro/document/2?doc_id=291",
    "doc_id": "291",
    "level": 1
  },
  {
    "name": "券商盈利预测数据",
    "url": "https://tushare.pro/document/2?doc_id=292",
    "doc_id": "292",
    "level": 1
  },
  {
    "name": "每日筹码及胜率",
    "url": "https://tushare.pro/document/2?doc_id=293",
    "doc_id": "293",
    "level": 1
  },
  {
    "name": "每日筹码分布",
    "url": "https://tushare.pro/document/2?doc_id=294",
    "doc_id": "294",
    "level": 1
  },
  {
    "name": "股票技术面因子",
    "url": "https://tushare.pro/document/2?doc_id=296",
    "doc_id": "296",
    "level": 1
  },
  {
    "name": "股票技术面因子(专业版）",
    "url": "https://tushare.pro/document/2?doc_id=328",
    "doc_id": "328",
    "level": 1
  },
  {
    "name": "中央结算系统持股统计",
    "url": "https://tushare.pro/document/2?doc_id=295",
    "doc_id": "295",
    "level": 1
  },
  {
    "name": "中央结算系统持股明细",
    "url": "https://tushare.pro/document/2?doc_id=274",
    "doc_id": "274",
    "level": 1
  },
  {
    "name": "沪深股通持股明细",
    "url": "https://tushare.pro/document/2?doc_id=188",
    "doc_id": "188",
    "level": 1
  },
  {
    "name": "股票开盘集合竞价数据",
    "url": "https://tushare.pro/document/2?doc_id=353",
    "doc_id": "353",
    "level": 1
  },
  {
    "name": "股票收盘集合竞价数据",
    "url": "https://tushare.pro/document/2?doc_id=354",
    "doc_id": "354",
    "level": 1
  },
  {
    "name": "神奇九转指标",
    "url": "https://tushare.pro/document/2?doc_id=364",
    "doc_id": "364",
    "level": 1
  },
  {
    "name": "AH股比价",
    "url": "https://tushare.pro/document/2?doc_id=399",
    "doc_id": "399",
    "level": 1
  },
  {
    "name": "机构调研数据",
    "url": "https://tushare.pro/document/2?doc_id=275",
    "doc_id": "275",
    "level": 1
  },
  {
    "name": "券商月度金股",
    "url": "https://tushare.pro/document/2?doc_id=267",
    "doc_id": "267",
    "level": 1
  },
  {
    "name": "两融及转融通",
    "url": "https://tushare.pro/document/2?doc_id=330",
    "doc_id": "330",
    "level": 1
  },
  {
    "name": "融资融券交易汇总",
    "url": "https://tushare.pro/document/2?doc_id=58",
    "doc_id": "58",
    "level": 1
  },
  {
    "name": "融资融券交易明细",
    "url": "https://tushare.pro/document/2?doc_id=59",
    "doc_id": "59",
    "level": 1
  },
  {
    "name": "融资融券标的（盘前）",
    "url": "https://tushare.pro/document/2?doc_id=326",
    "doc_id": "326",
    "level": 1
  },
  {
    "name": "转融券交易汇总(停）",
    "url": "https://tushare.pro/document/2?doc_id=332",
    "doc_id": "332",
    "level": 1
  },
  {
    "name": "转融资交易汇总",
    "url": "https://tushare.pro/document/2?doc_id=331",
    "doc_id": "331",
    "level": 1
  },
  {
    "name": "转融券交易明细(停）",
    "url": "https://tushare.pro/document/2?doc_id=333",
    "doc_id": "333",
    "level": 1
  },
  {
    "name": "做市借券交易汇总(停）",
    "url": "https://tushare.pro/document/2?doc_id=334",
    "doc_id": "334",
    "level": 1
  },
  {
    "name": "资金流向数据",
    "url": "https://tushare.pro/document/2?doc_id=342",
    "doc_id": "342",
    "level": 1
  },
  {
    "name": "个股资金流向",
    "url": "https://tushare.pro/document/2?doc_id=170",
    "doc_id": "170",
    "level": 1
  },
  {
    "name": "个股资金流向（THS）",
    "url": "https://tushare.pro/document/2?doc_id=348",
    "doc_id": "348",
    "level": 1
  },
  {
    "name": "个股资金流向（DC）",
    "url": "https://tushare.pro/document/2?doc_id=349",
    "doc_id": "349",
    "level": 1
  },
  {
    "name": "板块资金流向（THS)",
    "url": "https://tushare.pro/document/2?doc_id=371",
    "doc_id": "371",
    "level": 1
  },
  {
    "name": "行业资金流向（THS）",
    "url": "https://tushare.pro/document/2?doc_id=343",
    "doc_id": "343",
    "level": 1
  },
  {
    "name": "板块资金流向（DC）",
    "url": "https://tushare.pro/document/2?doc_id=344",
    "doc_id": "344",
    "level": 1
  },
  {
    "name": "大盘资金流向（DC）",
    "url": "https://tushare.pro/document/2?doc_id=345",
    "doc_id": "345",
    "level": 1
  },
  {
    "name": "沪深港通资金流向",
    "url": "https://tushare.pro/document/2?doc_id=47",
    "doc_id": "47",
    "level": 1
  },
  {
    "name": "打板专题数据",
    "url": "https://tushare.pro/document/2?doc_id=346",
    "doc_id": "346",
    "level": 1
  },
  {
    "name": "龙虎榜每日统计单",
    "url": "https://tushare.pro/document/2?doc_id=106",
    "doc_id": "106",
    "level": 1
  },
  {
    "name": "龙虎榜机构交易单",
    "url": "https://tushare.pro/document/2?doc_id=107",
    "doc_id": "107",
    "level": 1
  },
  {
    "name": "同花顺涨跌停榜单",
    "url": "https://tushare.pro/document/2?doc_id=355",
    "doc_id": "355",
    "level": 1
  },
  {
    "name": "涨跌停和炸板数据",
    "url": "https://tushare.pro/document/2?doc_id=298",
    "doc_id": "298",
    "level": 1
  },
  {
    "name": "涨停股票连板天梯",
    "url": "https://tushare.pro/document/2?doc_id=356",
    "doc_id": "356",
    "level": 1
  },
  {
    "name": "涨停最强板块统计",
    "url": "https://tushare.pro/document/2?doc_id=357",
    "doc_id": "357",
    "level": 1
  },
  {
    "name": "同花顺行业概念板块",
    "url": "https://tushare.pro/document/2?doc_id=259",
    "doc_id": "259",
    "level": 1
  },
  {
    "name": "同花顺概念和行业指数行情",
    "url": "https://tushare.pro/document/2?doc_id=260",
    "doc_id": "260",
    "level": 1
  },
  {
    "name": "同花顺行业概念成分",
    "url": "https://tushare.pro/document/2?doc_id=261",
    "doc_id": "261",
    "level": 1
  },
  {
    "name": "东方财富概念板块",
    "url": "https://tushare.pro/document/2?doc_id=362",
    "doc_id": "362",
    "level": 1
  },
  {
    "name": "东方财富概念成分",
    "url": "https://tushare.pro/document/2?doc_id=363",
    "doc_id": "363",
    "level": 1
  },
  {
    "name": "东财概念和行业指数行情",
    "url": "https://tushare.pro/document/2?doc_id=382",
    "doc_id": "382",
    "level": 1
  },
  {
    "name": "开盘竞价成交（当日）",
    "url": "https://tushare.pro/document/2?doc_id=369",
    "doc_id": "369",
    "level": 1
  },
  {
    "name": "市场游资最全名录",
    "url": "https://tushare.pro/document/2?doc_id=311",
    "doc_id": "311",
    "level": 1
  },
  {
    "name": "游资交易每日明细",
    "url": "https://tushare.pro/document/2?doc_id=312",
    "doc_id": "312",
    "level": 1
  },
  {
    "name": "同花顺App热榜数",
    "url": "https://tushare.pro/document/2?doc_id=320",
    "doc_id": "320",
    "level": 1
  },
  {
    "name": "东方财富App热榜",
    "url": "https://tushare.pro/document/2?doc_id=321",
    "doc_id": "321",
    "level": 1
  },
  {
    "name": "通达信板块信息",
    "url": "https://tushare.pro/document/2?doc_id=376",
    "doc_id": "376",
    "level": 1
  },
  {
    "name": "通达信板块成分",
    "url": "https://tushare.pro/document/2?doc_id=377",
    "doc_id": "377",
    "level": 1
  },
  {
    "name": "通达信板块行情",
    "url": "https://tushare.pro/document/2?doc_id=378",
    "doc_id": "378",
    "level": 1
  },
  {
    "name": "榜单数据（开盘啦）",
    "url": "https://tushare.pro/document/2?doc_id=347",
    "doc_id": "347",
    "level": 1
  },
  {
    "name": "题材数据（开盘啦）",
    "url": "https://tushare.pro/document/2?doc_id=350",
    "doc_id": "350",
    "level": 1
  },
  {
    "name": "题材成分（开盘啦）",
    "url": "https://tushare.pro/document/2?doc_id=351",
    "doc_id": "351",
    "level": 1
  },
  {
    "name": "ETF专题",
    "url": "https://tushare.pro/document/2?doc_id=384",
    "doc_id": "384",
    "level": 1
  },
  {
    "name": "ETF基本信息",
    "url": "https://tushare.pro/document/2?doc_id=385",
    "doc_id": "385",
    "level": 1
  },
  {
    "name": "ETF基准指数",
    "url": "https://tushare.pro/document/2?doc_id=386",
    "doc_id": "386",
    "level": 1
  },
  {
    "name": "ETF分钟行情",
    "url": "https://tushare.pro/document/2?doc_id=387",
    "doc_id": "387",
    "level": 1
  },
  {
    "name": "ETF实时日线",
    "url": "https://tushare.pro/document/2?doc_id=400",
    "doc_id": "400",
    "level": 1
  },
  {
    "name": "ETF日线行情",
    "url": "https://tushare.pro/document/2?doc_id=127",
    "doc_id": "127",
    "level": 1
  },
  {
    "name": "ETF复权因子",
    "url": "https://tushare.pro/document/2?doc_id=199",
    "doc_id": "199",
    "level": 1
  },
  {
    "name": "ETF份额规模",
    "url": "https://tushare.pro/document/2?doc_id=408",
    "doc_id": "408",
    "level": 1
  },
  {
    "name": "指数专题",
    "url": "https://tushare.pro/document/2?doc_id=93",
    "doc_id": "93",
    "level": 1
  },
  {
    "name": "指数基本信息",
    "url": "https://tushare.pro/document/2?doc_id=94",
    "doc_id": "94",
    "level": 1
  },
  {
    "name": "指数日线行情",
    "url": "https://tushare.pro/document/2?doc_id=95",
    "doc_id": "95",
    "level": 1
  },
  {
    "name": "指数实时日线",
    "url": "https://tushare.pro/document/2?doc_id=403",
    "doc_id": "403",
    "level": 1
  },
  {
    "name": "指数周线行情",
    "url": "https://tushare.pro/document/2?doc_id=171",
    "doc_id": "171",
    "level": 1
  },
  {
    "name": "指数月线行情",
    "url": "https://tushare.pro/document/2?doc_id=172",
    "doc_id": "172",
    "level": 1
  },
  {
    "name": "指数成分和权重",
    "url": "https://tushare.pro/document/2?doc_id=96",
    "doc_id": "96",
    "level": 1
  },
  {
    "name": "大盘指数每日指标",
    "url": "https://tushare.pro/document/2?doc_id=128",
    "doc_id": "128",
    "level": 1
  },
  {
    "name": "申万行业分类",
    "url": "https://tushare.pro/document/2?doc_id=181",
    "doc_id": "181",
    "level": 1
  },
  {
    "name": "申万行业成分（分级）",
    "url": "https://tushare.pro/document/2?doc_id=335",
    "doc_id": "335",
    "level": 1
  },
  {
    "name": "申万行业指数日行情",
    "url": "https://tushare.pro/document/2?doc_id=327",
    "doc_id": "327",
    "level": 1
  },
  {
    "name": "中信行业成分",
    "url": "https://tushare.pro/document/2?doc_id=373",
    "doc_id": "373",
    "level": 1
  },
  {
    "name": "中信行业指数日行情",
    "url": "https://tushare.pro/document/2?doc_id=308",
    "doc_id": "308",
    "level": 1
  },
  {
    "name": "国际主要指数",
    "url": "https://tushare.pro/document/2?doc_id=211",
    "doc_id": "211",
    "level": 1
  },
  {
    "name": "指数技术面因子(专业版)",
    "url": "https://tushare.pro/document/2?doc_id=358",
    "doc_id": "358",
    "level": 1
  },
  {
    "name": "沪深市场每日交易统计",
    "url": "https://tushare.pro/document/2?doc_id=215",
    "doc_id": "215",
    "level": 1
  },
  {
    "name": "深圳市场每日交易情况",
    "url": "https://tushare.pro/document/2?doc_id=268",
    "doc_id": "268",
    "level": 1
  },
  {
    "name": "公募基金",
    "url": "https://tushare.pro/document/2?doc_id=18",
    "doc_id": "18",
    "level": 1
  },
  {
    "name": "基金列表",
    "url": "https://tushare.pro/document/2?doc_id=19",
    "doc_id": "19",
    "level": 1
  },
  {
    "name": "基金管理人",
    "url": "https://tushare.pro/document/2?doc_id=118",
    "doc_id": "118",
    "level": 1
  },
  {
    "name": "基金经理",
    "url": "https://tushare.pro/document/2?doc_id=208",
    "doc_id": "208",
    "level": 1
  },
  {
    "name": "基金规模",
    "url": "https://tushare.pro/document/2?doc_id=207",
    "doc_id": "207",
    "level": 1
  },
  {
    "name": "基金净值",
    "url": "https://tushare.pro/document/2?doc_id=119",
    "doc_id": "119",
    "level": 1
  },
  {
    "name": "基金分红",
    "url": "https://tushare.pro/document/2?doc_id=120",
    "doc_id": "120",
    "level": 1
  },
  {
    "name": "基金持仓",
    "url": "https://tushare.pro/document/2?doc_id=121",
    "doc_id": "121",
    "level": 1
  },
  {
    "name": "基金技术面因子(专业版)",
    "url": "https://tushare.pro/document/2?doc_id=359",
    "doc_id": "359",
    "level": 1
  },
  {
    "name": "期货数据",
    "url": "https://tushare.pro/document/2?doc_id=134",
    "doc_id": "134",
    "level": 1
  },
  {
    "name": "合约信息",
    "url": "https://tushare.pro/document/2?doc_id=135",
    "doc_id": "135",
    "level": 1
  },
  {
    "name": "交易日历",
    "url": "https://tushare.pro/document/2?doc_id=137",
    "doc_id": "137",
    "level": 1
  },
  {
    "name": "日线行情",
    "url": "https://tushare.pro/document/2?doc_id=138",
    "doc_id": "138",
    "level": 1
  },
  {
    "name": "期货周/月线行情(每日更新)",
    "url": "https://tushare.pro/document/2?doc_id=337",
    "doc_id": "337",
    "level": 1
  },
  {
    "name": "历史分钟行情",
    "url": "https://tushare.pro/document/2?doc_id=313",
    "doc_id": "313",
    "level": 1
  },
  {
    "name": "实时分钟行情",
    "url": "https://tushare.pro/document/2?doc_id=340",
    "doc_id": "340",
    "level": 1
  },
  {
    "name": "仓单日报",
    "url": "https://tushare.pro/document/2?doc_id=140",
    "doc_id": "140",
    "level": 1
  },
  {
    "name": "每日结算参数",
    "url": "https://tushare.pro/document/2?doc_id=141",
    "doc_id": "141",
    "level": 1
  },
  {
    "name": "历史Tick行情",
    "url": "https://tushare.pro/document/2?doc_id=314",
    "doc_id": "314",
    "level": 1
  },
  {
    "name": "每日持仓排名",
    "url": "https://tushare.pro/document/2?doc_id=139",
    "doc_id": "139",
    "level": 1
  },
  {
    "name": "南华期货指数行情",
    "url": "https://tushare.pro/document/2?doc_id=155",
    "doc_id": "155",
    "level": 1
  },
  {
    "name": "期货主力与连续合约",
    "url": "https://tushare.pro/document/2?doc_id=189",
    "doc_id": "189",
    "level": 1
  },
  {
    "name": "期货主要品种交易周报",
    "url": "https://tushare.pro/document/2?doc_id=216",
    "doc_id": "216",
    "level": 1
  },
  {
    "name": "期货合约涨跌停价格",
    "url": "https://tushare.pro/document/2?doc_id=368",
    "doc_id": "368",
    "level": 1
  },
  {
    "name": "现货数据",
    "url": "https://tushare.pro/document/2?doc_id=283",
    "doc_id": "283",
    "level": 1
  },
  {
    "name": "上海黄金基础信息",
    "url": "https://tushare.pro/document/2?doc_id=284",
    "doc_id": "284",
    "level": 1
  },
  {
    "name": "上海黄金现货日行情",
    "url": "https://tushare.pro/document/2?doc_id=285",
    "doc_id": "285",
    "level": 1
  },
  {
    "name": "期权数据",
    "url": "https://tushare.pro/document/2?doc_id=157",
    "doc_id": "157",
    "level": 1
  },
  {
    "name": "期权合约信息",
    "url": "https://tushare.pro/document/2?doc_id=158",
    "doc_id": "158",
    "level": 1
  },
  {
    "name": "期权日线行情",
    "url": "https://tushare.pro/document/2?doc_id=159",
    "doc_id": "159",
    "level": 1
  },
  {
    "name": "期权分钟行情",
    "url": "https://tushare.pro/document/2?doc_id=341",
    "doc_id": "341",
    "level": 1
  },
  {
    "name": "债券专题",
    "url": "https://tushare.pro/document/2?doc_id=184",
    "doc_id": "184",
    "level": 1
  },
  {
    "name": "可转债基础信息",
    "url": "https://tushare.pro/document/2?doc_id=185",
    "doc_id": "185",
    "level": 1
  },
  {
    "name": "可转债发行",
    "url": "https://tushare.pro/document/2?doc_id=186",
    "doc_id": "186",
    "level": 1
  },
  {
    "name": "可转债赎回信息",
    "url": "https://tushare.pro/document/2?doc_id=269",
    "doc_id": "269",
    "level": 1
  },
  {
    "name": "可转债票面利率",
    "url": "https://tushare.pro/document/2?doc_id=305",
    "doc_id": "305",
    "level": 1
  },
  {
    "name": "可转债行情",
    "url": "https://tushare.pro/document/2?doc_id=187",
    "doc_id": "187",
    "level": 1
  },
  {
    "name": "可转债技术面因子(专业版）",
    "url": "https://tushare.pro/document/2?doc_id=392",
    "doc_id": "392",
    "level": 1
  },
  {
    "name": "可转债转股价变动",
    "url": "https://tushare.pro/document/2?doc_id=246",
    "doc_id": "246",
    "level": 1
  },
  {
    "name": "可转债转股结果",
    "url": "https://tushare.pro/document/2?doc_id=247",
    "doc_id": "247",
    "level": 1
  },
  {
    "name": "债券回购日行情",
    "url": "https://tushare.pro/document/2?doc_id=256",
    "doc_id": "256",
    "level": 1
  },
  {
    "name": "柜台流通式债券报价",
    "url": "https://tushare.pro/document/2?doc_id=322",
    "doc_id": "322",
    "level": 1
  },
  {
    "name": "柜台流通式债券最优报价",
    "url": "https://tushare.pro/document/2?doc_id=323",
    "doc_id": "323",
    "level": 1
  },
  {
    "name": "大宗交易",
    "url": "https://tushare.pro/document/2?doc_id=271",
    "doc_id": "271",
    "level": 1
  },
  {
    "name": "大宗交易明细",
    "url": "https://tushare.pro/document/2?doc_id=272",
    "doc_id": "272",
    "level": 1
  },
  {
    "name": "国债收益率曲线",
    "url": "https://tushare.pro/document/2?doc_id=201",
    "doc_id": "201",
    "level": 1
  },
  {
    "name": "全球财经事件",
    "url": "https://tushare.pro/document/2?doc_id=233",
    "doc_id": "233",
    "level": 1
  },
  {
    "name": "外汇数据",
    "url": "https://tushare.pro/document/2?doc_id=177",
    "doc_id": "177",
    "level": 1
  },
  {
    "name": "外汇基础信息（海外）",
    "url": "https://tushare.pro/document/2?doc_id=178",
    "doc_id": "178",
    "level": 1
  },
  {
    "name": "外汇日线行情",
    "url": "https://tushare.pro/document/2?doc_id=179",
    "doc_id": "179",
    "level": 1
  },
  {
    "name": "港股数据",
    "url": "https://tushare.pro/document/2?doc_id=190",
    "doc_id": "190",
    "level": 1
  },
  {
    "name": "港股基础信息",
    "url": "https://tushare.pro/document/2?doc_id=191",
    "doc_id": "191",
    "level": 1
  },
  {
    "name": "港股交易日历",
    "url": "https://tushare.pro/document/2?doc_id=250",
    "doc_id": "250",
    "level": 1
  },
  {
    "name": "港股日线行情",
    "url": "https://tushare.pro/document/2?doc_id=192",
    "doc_id": "192",
    "level": 1
  },
  {
    "name": "港股复权行情",
    "url": "https://tushare.pro/document/2?doc_id=339",
    "doc_id": "339",
    "level": 1
  },
  {
    "name": "港股复权因子",
    "url": "https://tushare.pro/document/2?doc_id=401",
    "doc_id": "401",
    "level": 1
  },
  {
    "name": "港股分钟行情",
    "url": "https://tushare.pro/document/2?doc_id=304",
    "doc_id": "304",
    "level": 1
  },
  {
    "name": "港股实时日线",
    "url": "https://tushare.pro/document/2?doc_id=383",
    "doc_id": "383",
    "level": 1
  },
  {
    "name": "港股利润表",
    "url": "https://tushare.pro/document/2?doc_id=389",
    "doc_id": "389",
    "level": 1
  },
  {
    "name": "港股资产负债表",
    "url": "https://tushare.pro/document/2?doc_id=390",
    "doc_id": "390",
    "level": 1
  },
  {
    "name": "港股现金流量表",
    "url": "https://tushare.pro/document/2?doc_id=391",
    "doc_id": "391",
    "level": 1
  },
  {
    "name": "港股财务指标数据",
    "url": "https://tushare.pro/document/2?doc_id=388",
    "doc_id": "388",
    "level": 1
  },
  {
    "name": "美股数据",
    "url": "https://tushare.pro/document/2?doc_id=251",
    "doc_id": "251",
    "level": 1
  },
  {
    "name": "美股基础信息",
    "url": "https://tushare.pro/document/2?doc_id=252",
    "doc_id": "252",
    "level": 1
  },
  {
    "name": "美股交易日历",
    "url": "https://tushare.pro/document/2?doc_id=253",
    "doc_id": "253",
    "level": 1
  },
  {
    "name": "美股日线行情",
    "url": "https://tushare.pro/document/2?doc_id=254",
    "doc_id": "254",
    "level": 1
  },
  {
    "name": "美股复权行情",
    "url": "https://tushare.pro/document/2?doc_id=338",
    "doc_id": "338",
    "level": 1
  },
  {
    "name": "美股复权因子",
    "url": "https://tushare.pro/document/2?doc_id=402",
    "doc_id": "402",
    "level": 1
  },
  {
    "name": "美股利润表",
    "url": "https://tushare.pro/document/2?doc_id=394",
    "doc_id": "394",
    "level": 1
  },
  {
    "name": "美股资产负债表",
    "url": "https://tushare.pro/document/2?doc_id=395",
    "doc_id": "395",
    "level": 1
  },
  {
    "name": "美股现金流量表",
    "url": "https://tushare.pro/document/2?doc_id=396",
    "doc_id": "396",
    "level": 1
  },
  {
    "name": "美股财务指标数据",
    "url": "https://tushare.pro/document/2?doc_id=393",
    "doc_id": "393",
    "level": 1
  },
  {
    "name": "行业经济",
    "url": "https://tushare.pro/document/2?doc_id=82",
    "doc_id": "82",
    "level": 1
  },
  {
    "name": "TMT行业",
    "url": "https://tushare.pro/document/2?doc_id=83",
    "doc_id": "83",
    "level": 1
  },
  {
    "name": "台湾电子产业月营收",
    "url": "https://tushare.pro/document/2?doc_id=88",
    "doc_id": "88",
    "level": 1
  },
  {
    "name": "台湾电子产业月营收明细",
    "url": "https://tushare.pro/document/2?doc_id=87",
    "doc_id": "87",
    "level": 1
  },
  {
    "name": "电影月度票房",
    "url": "https://tushare.pro/document/2?doc_id=113",
    "doc_id": "113",
    "level": 1
  },
  {
    "name": "电影周度票房",
    "url": "https://tushare.pro/document/2?doc_id=114",
    "doc_id": "114",
    "level": 1
  },
  {
    "name": "电影日度票房",
    "url": "https://tushare.pro/document/2?doc_id=115",
    "doc_id": "115",
    "level": 1
  },
  {
    "name": "影院日度票房",
    "url": "https://tushare.pro/document/2?doc_id=116",
    "doc_id": "116",
    "level": 1
  },
  {
    "name": "全国电影剧本备案数据",
    "url": "https://tushare.pro/document/2?doc_id=156",
    "doc_id": "156",
    "level": 1
  },
  {
    "name": "全国电视剧备案公示数据",
    "url": "https://tushare.pro/document/2?doc_id=180",
    "doc_id": "180",
    "level": 1
  },
  {
    "name": "宏观经济",
    "url": "https://tushare.pro/document/2?doc_id=147",
    "doc_id": "147",
    "level": 1
  },
  {
    "name": "国内宏观",
    "url": "https://tushare.pro/document/2?doc_id=224",
    "doc_id": "224",
    "level": 1
  },
  {
    "name": "利率数据",
    "url": "https://tushare.pro/document/2?doc_id=148",
    "doc_id": "148",
    "level": 1
  },
  {
    "name": "Shibor利率",
    "url": "https://tushare.pro/document/2?doc_id=149",
    "doc_id": "149",
    "level": 1
  },
  {
    "name": "Shibor报价数据",
    "url": "https://tushare.pro/document/2?doc_id=150",
    "doc_id": "150",
    "level": 1
  },
  {
    "name": "LPR贷款基础利率",
    "url": "https://tushare.pro/document/2?doc_id=151",
    "doc_id": "151",
    "level": 1
  },
  {
    "name": "Libor利率",
    "url": "https://tushare.pro/document/2?doc_id=152",
    "doc_id": "152",
    "level": 1
  },
  {
    "name": "Hibor利率",
    "url": "https://tushare.pro/document/2?doc_id=153",
    "doc_id": "153",
    "level": 1
  },
  {
    "name": "温州民间借贷利率",
    "url": "https://tushare.pro/document/2?doc_id=173",
    "doc_id": "173",
    "level": 1
  },
  {
    "name": "广州民间借贷利率",
    "url": "https://tushare.pro/document/2?doc_id=174",
    "doc_id": "174",
    "level": 1
  },
  {
    "name": "国民经济",
    "url": "https://tushare.pro/document/2?doc_id=225",
    "doc_id": "225",
    "level": 1
  },
  {
    "name": "国内生产总值（GDP）",
    "url": "https://tushare.pro/document/2?doc_id=227",
    "doc_id": "227",
    "level": 1
  },
  {
    "name": "价格指数",
    "url": "https://tushare.pro/document/2?doc_id=226",
    "doc_id": "226",
    "level": 1
  },
  {
    "name": "居民消费价格指数（CPI）",
    "url": "https://tushare.pro/document/2?doc_id=228",
    "doc_id": "228",
    "level": 1
  },
  {
    "name": "工业生产者出厂价格指数（PPI）",
    "url": "https://tushare.pro/document/2?doc_id=245",
    "doc_id": "245",
    "level": 1
  },
  {
    "name": "金融",
    "url": "https://tushare.pro/document/2?doc_id=240",
    "doc_id": "240",
    "level": 1
  },
  {
    "name": "货币供应量",
    "url": "https://tushare.pro/document/2?doc_id=241",
    "doc_id": "241",
    "level": 1
  },
  {
    "name": "货币供应量（月）",
    "url": "https://tushare.pro/document/2?doc_id=242",
    "doc_id": "242",
    "level": 1
  },
  {
    "name": "社会融资",
    "url": "https://tushare.pro/document/2?doc_id=309",
    "doc_id": "309",
    "level": 1
  },
  {
    "name": "社融增量（月度）",
    "url": "https://tushare.pro/document/2?doc_id=310",
    "doc_id": "310",
    "level": 1
  },
  {
    "name": "景气度",
    "url": "https://tushare.pro/document/2?doc_id=324",
    "doc_id": "324",
    "level": 1
  },
  {
    "name": "采购经理指数（PMI）",
    "url": "https://tushare.pro/document/2?doc_id=325",
    "doc_id": "325",
    "level": 1
  },
  {
    "name": "国际宏观",
    "url": "https://tushare.pro/document/2?doc_id=217",
    "doc_id": "217",
    "level": 1
  },
  {
    "name": "美国利率",
    "url": "https://tushare.pro/document/2?doc_id=218",
    "doc_id": "218",
    "level": 1
  },
  {
    "name": "国债收益率曲线利率",
    "url": "https://tushare.pro/document/2?doc_id=219",
    "doc_id": "219",
    "level": 1
  },
  {
    "name": "国债实际收益率曲线利率",
    "url": "https://tushare.pro/document/2?doc_id=220",
    "doc_id": "220",
    "level": 1
  },
  {
    "name": "短期国债利率",
    "url": "https://tushare.pro/document/2?doc_id=221",
    "doc_id": "221",
    "level": 1
  },
  {
    "name": "国债长期利率",
    "url": "https://tushare.pro/document/2?doc_id=222",
    "doc_id": "222",
    "level": 1
  },
  {
    "name": "国债长期利率平均值",
    "url": "https://tushare.pro/document/2?doc_id=223",
    "doc_id": "223",
    "level": 1
  },
  {
    "name": "大模型语料专题数据",
    "url": "https://tushare.pro/document/2?doc_id=142",
    "doc_id": "142",
    "level": 1
  },
  {
    "name": "国家政策库",
    "url": "https://tushare.pro/document/2?doc_id=406",
    "doc_id": "406",
    "level": 1
  },
  {
    "name": "新闻快讯（短讯）",
    "url": "https://tushare.pro/document/2?doc_id=143",
    "doc_id": "143",
    "level": 1
  },
  {
    "name": "新闻通讯（长篇）",
    "url": "https://tushare.pro/document/2?doc_id=195",
    "doc_id": "195",
    "level": 1
  },
  {
    "name": "新闻联播文字稿",
    "url": "https://tushare.pro/document/2?doc_id=154",
    "doc_id": "154",
    "level": 1
  },
  {
    "name": "上市公司公告",
    "url": "https://tushare.pro/document/2?doc_id=176",
    "doc_id": "176",
    "level": 1
  },
  {
    "name": "上证e互动问答",
    "url": "https://tushare.pro/document/2?doc_id=366",
    "doc_id": "366",
    "level": 1
  },
  {
    "name": "深证易互动问答",
    "url": "https://tushare.pro/document/2?doc_id=367",
    "doc_id": "367",
    "level": 1
  },
  {
    "name": "财富管理",
    "url": "https://tushare.pro/document/2?doc_id=263",
    "doc_id": "263",
    "level": 1
  },
  {
    "name": "基金销售行业数据",
    "url": "https://tushare.pro/document/2?doc_id=264",
    "doc_id": "264",
    "level": 1
  },
  {
    "name": "各渠道公募基金销售保有规模占比",
    "url": "https://tushare.pro/document/2?doc_id=265",
    "doc_id": "265",
    "level": 1
  },
  {
    "name": "销售机构公募基金销售保有规模",
    "url": "https://tushare.pro/document/2?doc_id=266",
    "doc_id": "266",
    "level": 1
  },
  {
    "name": "数据索引",
    "url": "https://tushare.pro/document/2?doc_id=209",
    "doc_id": "209",
    "level": 1
  },
  {
    "name": "社区捐助",
    "url": "https://tushare.pro/document/2?doc_id=244",
    "doc_id": "244",
    "level": 1
  }
]
```

### requirements.txt

```text
tushare>=1.2.60
pandas>=1.5.0
```

### scripts/api_client.py

```python
#!/usr/bin/env python3
"""
Tushare API 客户端

封装 Tushare Pro API，提供简洁易用的接口
"""

import os
import pandas as pd
import tushare as ts
from typing import Optional, List, Union, Dict
from pathlib import Path
import logging
from datetime import datetime, timedelta

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class TushareAPI:
    """Tushare API 客户端"""

    def __init__(self, token: Optional[str] = None):
        """
        初始化 API 客户端

        Args:
            token: Tushare Token，默认从环境变量 TUSHARE_TOKEN 读取
        """
        self.token = token or os.getenv('TUSHARE_TOKEN')
        if not self.token:
            raise ValueError(
                "未找到 Tushare Token。请设置环境变量 TUSHARE_TOKEN 或传入 token 参数。\n"
                "获取 Token: https://tushare.pro"
            )

        # 初始化 Tushare API
        self.pro = ts.pro_api(self.token)
        logger.info("Tushare API 客户端初始化成功")

    # ==================== 股票数据 ====================

    def get_stock_daily(
        self,
        ts_code: str,
        start_date: str,
        end_date: str
    ) -> pd.DataFrame:
        """
        查询股票日线行情

        Args:
            ts_code: 股票代码（如 "000001.SZ"）
            start_date: 开始日期（格式：YYYY-MM-DD 或 YYYYMMDD）
            end_date: 结束日期（格式：YYYY-MM-DD 或 YYYYMMDD）

        Returns:
            pd.DataFrame: 日线数据
        """
        # 统一日期格式
        start_date = self._format_date(start_date)
        end_date = self._format_date(end_date)

        logger.info(f"查询股票日线: {ts_code} ({start_date} ~ {end_date})")

        df = self.pro.daily(
            ts_code=ts_code,
            start_date=start_date,
            end_date=end_date
        )

        if df.empty:
            logger.warning(f"未查询到数据: {ts_code}")
        else:
            logger.info(f"查询成功，共 {len(df)} 条记录")

        return df

    def get_stock_info(self, ts_code: str) -> Dict:
        """
        查询股票基本信息

        Args:
            ts_code: 股票代码

        Returns:
            dict: 股票基本信息
        """
        logger.info(f"查询股票信息: {ts_code}")

        df = self.pro.stock_basic(
            ts_code=ts_code,
            fields='ts_code,name,area,industry,market,list_date'
        )

        if df.empty:
            logger.warning(f"未查询到股票信息: {ts_code}")
            return {}

        return df.iloc[0].to_dict()

    def get_stock_list(self, market: Optional[str] = None) -> pd.DataFrame:
        """
        查询股票列表

        Args:
            market: 市场类型（主板、创业板、科创板、CDR），None 表示全部

        Returns:
            pd.DataFrame: 股票列表
        """
        logger.info(f"查询股票列表: market={market}")

        df = self.pro.stock_basic(market=market)
        logger.info(f"查询成功，共 {len(df)} 只股票")

        return df

    # ==================== 财务数据 ====================

    def get_financial_indicator(
        self,
        ts_code: str,
        start_date: str,
        end_date: str
    ) -> pd.DataFrame:
        """
        查询财务指标

        Args:
            ts_code: 股票代码
            start_date: 开始日期
            end_date: 结束日期

        Returns:
            pd.DataFrame: 财务指标数据
        """
        start_date = self._format_date(start_date)
        end_date = self._format_date(end_date)

        logger.info(f"查询财务指标: {ts_code} ({start_date} ~ {end_date})")

        df = self.pro.fina_indicator(
            ts_code=ts_code,
            start_date=start_date,
            end_date=end_date
        )

        return df

    def get_income_statement(
        self,
        ts_code: str,
        start_date: str,
        end_date: str
    ) -> pd.DataFrame:
        """
        查询利润表

        Args:
            ts_code: 股票代码
            start_date: 开始日期
            end_date: 结束日期

        Returns:
            pd.DataFrame: 利润表数据
        """
        start_date = self._format_date(start_date)
        end_date = self._format_date(end_date)

        logger.info(f"查询利润表: {ts_code} ({start_date} ~ {end_date})")

        df = self.pro.income(
            ts_code=ts_code,
            start_date=start_date,
            end_date=end_date
        )

        return df

    # ==================== 指数数据 ====================

    def get_index_daily(
        self,
        ts_code: str,
        start_date: str,
        end_date: str
    ) -> pd.DataFrame:
        """
        查询指数日线行情

        Args:
            ts_code: 指数代码（如 "000300.SH"）
            start_date: 开始日期
            end_date: 结束日期

        Returns:
            pd.DataFrame: 指数日线数据
        """
        start_date = self._format_date(start_date)
        end_date = self._format_date(end_date)

        logger.info(f"查询指数日线: {ts_code} ({start_date} ~ {end_date})")

        df = self.pro.index_daily(
            ts_code=ts_code,
            start_date=start_date,
            end_date=end_date
        )

        return df

    def get_index_weight(
        self,
        index_code: str,
        date: str
    ) -> pd.DataFrame:
        """
        查询指数成分权重

        Args:
            index_code: 指数代码
            date: 日期

        Returns:
            pd.DataFrame: 成分权重数据
        """
        date = self._format_date(date)

        logger.info(f"查询指数成分: {index_code} {date}")

        df = self.pro.index_weight(
            index_code=index_code,
            trade_date=date
        )

        return df

    # ==================== 批量查询 ====================

    def batch_query(
        self,
        ts_codes: List[str],
        start_date: str,
        end_date: str
    ) -> Dict[str, pd.DataFrame]:
        """
        批量查询多只股票

        Args:
            ts_codes: 股票代码列表
            start_date: 开始日期
            end_date: 结束日期

        Returns:
            dict: {股票代码: DataFrame}
        """
        logger.info(f"批量查询: {len(ts_codes)} 只股票")

        results = {}
        for i, ts_code in enumerate(ts_codes, 1):
            logger.info(f"进度: {i}/{len(ts_codes)} - {ts_code}")

            try:
                df = self.get_stock_daily(ts_code, start_date, end_date)
                results[ts_code] = df
            except Exception as e:
                logger.error(f"查询失败: {ts_code}, 错误: {e}")
                results[ts_code] = pd.DataFrame()

        success_count = sum(1 for df in results.values() if not df.empty)
        logger.info(f"批量查询完成: 成功 {success_count}/{len(ts_codes)}")

        return results

    # ==================== 数据导出 ====================

    def export_data(
        self,
        df: pd.DataFrame,
        output_file: str,
        format: str = 'csv'
    ) -> bool:
        """
        导出数据到文件

        Args:
            df: 数据
            output_file: 输出文件路径
            format: 输出格式（csv, json, excel）

        Returns:
            bool: 是否导出成功
        """
        try:
            if format == 'csv':
                df.to_csv(output_file, index=False)
            elif format == 'json':
                df.to_json(output_file, orient='records', indent=2)
            elif format == 'excel':
                df.to_excel(output_file, index=False)
            else:
                raise ValueError(f"不支持的格式: {format}")

            logger.info(f"数据已导出到: {output_file}")
            return True

        except Exception as e:
            logger.error(f"导出失败: {e}")
            return False

    # ==================== 工具方法 ====================

    @staticmethod
    def _format_date(date_str: str) -> str:
        """
        统一日期格式为 YYYYMMDD

        Args:
            date_str: 日期字符串（支持 YYYY-MM-DD 或 YYYYMMDD）

        Returns:
            str: YYYYMMDD 格式的日期
        """
        if '-' in date_str:
            return date_str.replace('-', '')
        return date_str


if __name__ == "__main__":
    # 示例用法
    api = TushareAPI()

    # 查询股票数据
    df = api.get_stock_daily("000001.SZ", "2024-01-01", "2024-12-31")
    print(df.head())

    # 查询股票信息
    info = api.get_stock_info("000001.SZ")
    print(info)
```

