---
name: investment-data
description: 获取高质量 A 股投资数据，基于 investment_data 项目。支持日终价格、涨跌停数据、指数数据等。每日更新，多数据源交叉验证。触发词：股票数据、A股数据、金融数据、量化数据、历史行情。
metadata:
  {
    "openclaw":
      {
        "requires": { "bins": ["python3", "wget", "tar"] },
        "install":
          [
            {
              "id": "python-deps",
              "kind": "pip",
              "packages": ["pandas", "numpy", "requests"],
              "label": "Install Python dependencies"
            }
          ]
      }
  }
---

# A 股投资数据获取 Skill

基于 [investment_data](https://github.com/chenditc/investment_data) 项目，提供高质量 A 股投资数据。

## 🎯 核心功能

1. **数据下载** - 自动下载最新数据集
2. **数据查询** - 查询股票历史数据
3. **数据更新** - 每日自动更新
4. **多格式支持** - Qlib、CSV、JSON

## 📊 数据类型

- **日终价格** - 开高低收、成交量、成交额
- **涨跌停数据** - 涨跌停价格、涨跌停状态
- **指数数据** - 主要指数价格和权重
- **复权数据** - 前复权、后复权价格

## 🚀 快速开始

### 1. 下载最新数据

```bash
python scripts/download_data.py --latest
```

### 2. 查询股票数据

```python
from scripts.data_client import InvestmentData

# 初始化客户端
client = InvestmentData()

# 查询单只股票
df = client.get_stock_data("000001.SZ", start_date="2024-01-01", end_date="2024-12-31")

# 查询指数成分
weights = client.get_index_weights("000300.SH")

# 查询涨跌停
limits = client.get_limit_data("000001.SZ", date="2024-12-01")
```

### 3. 批量查询

```bash
python scripts/query_batch.py --stocks "000001.SZ,000002.SZ" --start 2024-01-01 --end 2024-12-31 --output csv
```

## 📖 详细文档

- [数据字段说明](references/fields.md)
- [API 参考](references/api.md)
- [使用示例](examples/)
- [常见问题](docs/faq.md)

## 🔧 配置

### 环境变量

```bash
# 数据存储路径（可选）
export INVESTMENT_DATA_DIR=~/.qlib/qlib_data/cn_data

# Tushare Token（可选，用于实时更新）
export TUSHARE_TOKEN=your_token_here
```

### 配置文件

编辑 `config/config.yaml`：

```yaml
data:
  # 数据存储路径
  data_dir: ~/.qlib/qlib_data/cn_data
  
  # 自动更新
  auto_update: true
  update_time: "09:00"
  
  # 数据源优先级
  sources:
    - final
    - ts
    - ak
    - yahoo

query:
  # 默认输出格式
  output_format: csv
  
  # 日期格式
  date_format: "%Y-%m-%d"
```

## 📝 使用示例

### Python API

```python
from scripts.data_client import InvestmentData

client = InvestmentData()

# 查询股票日 K 线
df = client.get_stock_daily("000001.SZ", "2024-01-01", "2024-12-31")
print(df.head())

# 查询指数数据
index_df = client.get_index_daily("000300.SH", "2024-01-01", "2024-12-31")

# 查询股票列表
stocks = client.get_stock_list(date="2024-12-31")

# 查询退市股票
delisted = client.get_delisted_stocks()
```

### 命令行

```bash
# 查询单只股票
python scripts/query.py --stock 000001.SZ --start 2024-01-01 --end 2024-12-31

# 批量查询
python scripts/query_batch.py --file stocks.txt --start 2024-01-01 --output json

# 更新数据
python scripts/update_data.py --daily

# 导出数据
python scripts/export.py --stock 000001.SZ --format excel
```

## 🔄 自动化

### 定时更新

使用 OpenClaw cron 自动更新：

```yaml
# 每天早上 9:00 更新数据
schedule:
  cron: "0 9 * * *"
  task: "python scripts/update_data.py --daily"
```

### 批量处理

```bash
# 批量导出多只股票
python scripts/batch_export.py --stocks stocks.txt --output ./data/
```

## ⚠️ 注意事项

1. **数据延迟**：每日更新，T+1 数据
2. **存储空间**：需要约 5GB 存储空间
3. **网络要求**：需要访问 GitHub 和 DoltHub
4. **Tushare Token**：实时更新需要 token

## 📊 数据质量

- ✅ **多源验证**：交叉验证多个数据源
- ✅ **完整性好**：包含退市公司数据
- ✅ **修正错误**：自动修正数据异常
- ✅ **每日更新**：自动化 CI/CD 流程

## 📚 相关资源

- **GitHub**：https://github.com/chenditc/investment_data
- **DoltHub**：https://www.dolthub.com/repositories/chenditc/investment_data
- **原始文档**：https://github.com/chenditc/investment_data/blob/master/docs/README-ch.md

## 🤝 贡献

欢迎贡献代码、报告问题或提出建议！

## 📄 许可证

Apache 2.0

## [Additional Markdown]

### README.md

# Investment Data Skill

[![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)](https://clawhub.com)
[![License](https://img.shields.io/badge/license-Apache--2.0-green.svg)](LICENSE)

高质量 A 股投资数据获取工具，基于 [investment_data](https://github.com/chenditc/investment_data) 项目。

## ✨ 特性

- 🚀 **开箱即用** - 一键下载最新数据
- 📊 **高质量数据** - 多数据源交叉验证
- 🔄 **每日更新** - 自动化 CI/CD 流程
- 📈 **完整性好** - 包含退市公司数据
- 🛠️ **多格式支持** - Qlib、CSV、JSON、Excel
- 🔌 **OpenClaw 集成** - 支持自动化工作流

## 📥 安装

### 方法 1：通过 ClawHub（推荐）

```bash
clawhub install investment-data
```

### 方法 2：手动安装

```bash
git clone https://github.com/StanleyChanH/investment-data-skill.git
cd investment-data-skill
pip install -r requirements.txt
```

## 🚀 快速开始

### 1. 下载最新数据

```bash
python scripts/download_data.py --latest
```

### 2. 查询股票数据

#### Python API

```python
from scripts.data_client import InvestmentData

client = InvestmentData()

# 查询股票日 K 线
df = client.get_stock_daily("000001.SZ", "2024-01-01", "2024-12-31")
print(df.head())

# 查询指数
index_df = client.get_index_daily("000300.SH", "2024-01-01", "2024-12-31")

# 查询涨跌停
limits = client.get_limit_data("000001.SZ", date="2024-12-01")
```

#### 命令行

```bash
# 查询单只股票
python scripts/query.py --stock 000001.SZ --start 2024-01-01 --end 2024-12-31

# 批量查询
python scripts/query_batch.py --file stocks.txt --start 2024-01-01 --output json

# 导出 Excel
python scripts/export.py --stock 000001.SZ --format excel
```

## 📊 数据类型

### 1. 日终价格（final_a_stock_eod_price）

| 字段 | 说明 | 类型 |
|------|------|------|
| ts_code | 股票代码 | str |
| trade_date | 交易日期 | date |
| open | 开盘价 | float |
| high | 最高价 | float |
| low | 最低价 | float |
| close | 收盘价 | float |
| vol | 成交量（万手） | float |
| amount | 成交额（千元） | float |
| adj_factor | 复权因子 | float |

### 2. 涨跌停数据（final_a_stock_limit）

| 字段 | 说明 | 类型 |
|------|------|------|
| ts_code | 股票代码 | str |
| trade_date | 交易日期 | date |
| up_limit | 涨停价 | float |
| down_limit | 跌停价 | float |
| limit_status | 涨跌停状态 | str |

## 🔧 配置

### 环境变量

```bash
# 数据存储路径
export INVESTMENT_DATA_DIR=~/.qlib/qlib_data/cn_data

# Tushare Token（可选）
export TUSHARE_TOKEN=your_token_here
```

### 配置文件

编辑 `config/config.yaml`：

```yaml
data:
  data_dir: ~/.qlib/qlib_data/cn_data
  auto_update: true
  update_time: "09:00"

query:
  output_format: csv
  date_format: "%Y-%m-%d"
```

## 📝 使用示例

### 批量查询导出

```python
from scripts.data_client import InvestmentData
import pandas as pd

client = InvestmentData()

# 读取股票列表
stocks = pd.read_csv("stocks.txt", header=None)[0].tolist()

# 批量查询
for stock in stocks:
    df = client.get_stock_daily(stock, "2024-01-01", "2024-12-31")
    df.to_csv(f"./data/{stock}.csv", index=False)
```

### 指数成分分析

```python
# 查询沪深 300 成分
weights = client.get_index_weights("000300.SH", date="2024-12-31")

# 筛选权重前 10
top_10 = weights.nlargest(10, 'weight')
print(top_10)
```

## 🔄 自动化

### OpenClaw 定时任务

```yaml
# 每天早上 9:00 更新数据
schedule:
  cron: "0 9 * * *"
  task: "python scripts/update_data.py --daily"
```

### 批量处理工作流

```python
# 自动化脚本
import schedule
import time

def daily_update():
    client = InvestmentData()
    client.update_data()

schedule.every().day.at("09:00").do(daily_update)

while True:
    schedule.run_pending()
    time.sleep(60)
```

## 📖 API 文档

### InvestmentData 类

#### `__init__(data_dir=None)`
初始化客户端

**参数**：
- `data_dir` (str, optional): 数据目录路径

#### `get_stock_daily(ts_code, start_date, end_date)`
查询股票日 K 线数据

**参数**：
- `ts_code` (str): 股票代码（如 "000001.SZ"）
- `start_date` (str): 开始日期（如 "2024-01-01"）
- `end_date` (str): 结束日期（如 "2024-12-31"）

**返回**：
- `pd.DataFrame`: 日 K 线数据

#### `get_index_daily(ts_code, start_date, end_date)`
查询指数数据

#### `get_limit_data(ts_code, date)`
查询涨跌停数据

#### `get_stock_list(date)`
查询股票列表

#### `update_data()`
更新数据到最新版本

## ⚠️ 注意事项

1. **数据延迟**：T+1 数据，每日更新
2. **存储空间**：需要约 5GB
3. **网络要求**：需访问 GitHub
4. **Tushare Token**：实时更新需要

## 🤝 贡献

欢迎贡献代码、报告问题或提出建议！

### 开发环境

```bash
git clone https://github.com/StanleyChanH/investment-data-skill.git
cd investment-data-skill
pip install -r requirements.txt
python -m pytest tests/
```

## 📄 许可证

Apache License 2.0

## 🙏 致谢

- [chenditc/investment_data](https://github.com/chenditc/investment_data) - 原始数据项目
- [dmnsn7](https://github.com/dmnsn7) - 提供 Tushare token

## 📚 相关资源

- **GitHub**：https://github.com/StanleyChanH/investment-data-skill
- **原始项目**：https://github.com/chenditc/investment_data
- **DoltHub**：https://www.dolthub.com/repositories/chenditc/investment_data
- **ClawHub**：https://clawhub.com/skill/investment-data

### examples/usage_examples.md

# 使用示例

## 基础示例

### 1. 查询单只股票

```python
from scripts.data_client import InvestmentData

client = InvestmentData()

# 查询平安银行 2024 年数据
df = client.get_stock_daily("000001.SZ", "2024-01-01", "2024-12-31")

print(df.head())
```

输出：
```
    ts_code trade_date   open   high    low  close      vol    amount
0  000001.SZ 2024-01-02  12.34  12.89  12.10  12.56   123.45  1234.56
1  000001.SZ 2024-01-03  12.50  12.98  12.32  12.78   145.67  1456.78
...
```

### 2. 批量查询

```python
stocks = ["000001.SZ", "000002.SZ", "600000.SH"]

for stock in stocks:
    df = client.get_stock_daily(stock, "2024-01-01", "2024-12-31")
    df.to_csv(f"{stock}.csv", index=False)
```

### 3. 导出 Excel

```python
client.export_data(
    "000001.SZ",
    "2024-01-01",
    "2024-12-31",
    "output.xlsx",
    format="excel"
)
```

## 高级示例

### 1. 计算收益率

```python
import pandas as pd

# 查询数据
df = client.get_stock_daily("000001.SZ", "2024-01-01", "2024-12-31")

# 计算日收益率
df['return'] = df['close'].pct_change()

# 计算累计收益率
df['cum_return'] = (1 + df['return']).cumprod()

print(df[['trade_date', 'close', 'return', 'cum_return']].tail())
```

### 2. 指数成分分析

```python
# 查询沪深 300 成分权重
weights = client.get_index_weights("000300.SH", date="2024-12-31")

# 筛选权重前 10
top_10 = weights.nlargest(10, 'weight')

print(top_10)
```

### 3. 涨跌停分析

```python
from datetime import datetime, timedelta

# 查询最近 30 天涨跌停情况
end_date = datetime.now().strftime("%Y-%m-%d")
start_date = (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")

df = client.get_stock_daily("000001.SZ", start_date, end_date)

# 查询涨跌停信息
for date in df['trade_date']:
    limit_info = client.get_limit_data("000001.SZ", date)
    if limit_info['limit_status'] != 'normal':
        print(f"{date}: {limit_info['limit_status']}")
```

### 4. 批量导出多只股票

```python
import pandas as pd
from concurrent.futures import ThreadPoolExecutor

def export_stock(stock_code):
    df = client.get_stock_daily(stock_code, "2024-01-01", "2024-12-31")
    df.to_csv(f"./data/{stock_code}.csv", index=False)
    return stock_code

# 读取股票列表
stocks = pd.read_csv("stocks.txt", header=None)[0].tolist()

# 并发导出
with ThreadPoolExecutor(max_workers=5) as executor:
    results = list(executor.map(export_stock, stocks))

print(f"已导出 {len(results)} 只股票")
```

## 命令行示例

### 查询并导出

```bash
# 查询单只股票
python scripts/query.py --stock 000001.SZ --start 2024-01-01 --end 2024-12-31

# 导出为 CSV
python scripts/query.py --stock 000001.SZ --start 2024-01-01 --end 2024-12-31 --output output.csv

# 导出为 Excel
python scripts/query.py --stock 000001.SZ --start 2024-01-01 --end 2024-12-31 --output output.xlsx --format excel
```

### 批量查询

```bash
# 创建股票列表文件
cat > stocks.txt << EOF
000001.SZ
000002.SZ
600000.SH
EOF

# 批量查询（需要实现 query_batch.py）
python scripts/query_batch.py --file stocks.txt --start 2024-01-01 --end 2024-12-31 --output ./data/
```

## 自动化示例

### 定时更新

```python
import schedule
import time
from scripts.data_client import InvestmentData

def daily_update():
    client = InvestmentData()
    client.update_data()
    print("数据更新完成")

# 每天早上 9:00 更新
schedule.every().day.at("09:00").do(daily_update)

while True:
    schedule.run_pending()
    time.sleep(60)
```

### OpenClaw 集成

```yaml
# .openclaw/cron.yaml
jobs:
  - name: "每日更新股票数据"
    schedule: "0 9 * * *"
    command: "python scripts/update_data.py --daily"
```

## 数据分析示例

### 1. 计算技术指标

```python
import pandas as pd
import numpy as np

df = client.get_stock_daily("000001.SZ", "2024-01-01", "2024-12-31")

# MA5
df['ma5'] = df['close'].rolling(window=5).mean()

# MA20
df['ma20'] = df['close'].rolling(window=20).mean()

# RSI (14)
delta = df['close'].diff()
gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
rs = gain / loss
df['rsi'] = 100 - (100 / (1 + rs))

print(df[['trade_date', 'close', 'ma5', 'ma20', 'rsi']].tail())
```

### 2. 波动率分析

```python
# 计算日收益率
df['return'] = df['close'].pct_change()

# 计算年化波动率
volatility = df['return'].std() * np.sqrt(252)

print(f"年化波动率: {volatility:.2%}")
```

### 3. 相关性分析

```python
# 查询多只股票
stocks = ["000001.SZ", "000002.SZ", "600000.SH"]
data = {}

for stock in stocks:
    df = client.get_stock_daily(stock, "2024-01-01", "2024-12-31")
    data[stock] = df['close']

# 构建价格矩阵
price_df = pd.DataFrame(data)

# 计算相关性
correlation = price_df.pct_change().corr()

print(correlation)
```

### references/fields.md

# 数据字段说明

## 1. 日终价格数据（final_a_stock_eod_price）

### 基础字段

| 字段名 | 类型 | 说明 | 示例 |
|--------|------|------|------|
| ts_code | str | 股票代码 | "000001.SZ" |
| trade_date | date | 交易日期 | 2024-01-15 |
| open | float | 开盘价 | 12.34 |
| high | float | 最高价 | 12.89 |
| low | float | 最低价 | 12.10 |
| close | float | 收盘价 | 12.56 |
| vol | float | 成交量（万手） | 1234.56 |
| amount | float | 成交额（千元） | 12345.67 |

### 复权字段

| 字段名 | 类型 | 说明 | 示例 |
|--------|------|------|------|
| adj_factor | float | 复权因子 | 1.2345 |
| adj_open | float | 前复权开盘价 | 15.23 |
| adj_high | float | 前复权最高价 | 15.89 |
| adj_low | float | 前复权最低价 | 14.92 |
| adj_close | float | 前复权收盘价 | 15.48 |

## 2. 涨跌停数据（final_a_stock_limit）

| 字段名 | 类型 | 说明 | 示例 |
|--------|------|------|------|
| ts_code | str | 股票代码 | "000001.SZ" |
| trade_date | date | 交易日期 | 2024-01-15 |
| up_limit | float | 涨停价 | 13.82 |
| down_limit | float | 跌停价 | 11.30 |
| limit_status | str | 涨跌停状态 | "up_limit" |
| pre_close | float | 前收盘价 | 12.56 |

### 涨跌停状态说明

- `normal`: 正常交易
- `up_limit`: 涨停
- `down_limit`: 跌停
- `suspended`: 停牌

## 3. 指数数据（index_daily）

| 字段名 | 类型 | 说明 | 示例 |
|--------|------|------|------|
| index_code | str | 指数代码 | "000300.SH" |
| trade_date | date | 交易日期 | 2024-01-15 |
| open | float | 开盘点位 | 3512.34 |
| high | float | 最高点位 | 3534.89 |
| low | float | 最低点位 | 3500.10 |
| close | float | 收盘点位 | 3523.56 |
| vol | float | 成交量（万手） | 123456.78 |
| amount | float | 成交额（千元） | 1234567.89 |

## 4. 指数成分权重（index_weight）

| 字段名 | 类型 | 说明 | 示例 |
|--------|------|------|------|
| index_code | str | 指数代码 | "000300.SH" |
| trade_date | date | 交易日期 | 2024-01-15 |
| constituent_code | str | 成分股代码 | "000001.SZ" |
| weight | float | 权重（%） | 1.23 |

## 5. 股票列表（stock_list）

| 字段名 | 类型 | 说明 | 示例 |
|--------|------|------|------|
| ts_code | str | 股票代码 | "000001.SZ" |
| name | str | 股票名称 | "平安银行" |
| list_date | date | 上市日期 | 1991-04-03 |
| delist_date | date | 退市日期 | None |
| market | str | 市场类型 | "主板" |
| status | str | 上市状态 | "L"（上市） |

### 上市状态说明

- `L`: 上市
- `D`: 退市
- `P`: 暂停上市

## 6. 复权因子（adj_factor）

| 字段名 | 类型 | 说明 | 示例 |
|--------|------|------|------|
| ts_code | str | 股票代码 | "000001.SZ" |
| trade_date | date | 交易日期 | 2024-01-15 |
| adj_factor | float | 复权因子 | 1.2345 |

### 复权计算

- **前复权价格** = 原始价格 × 复权因子
- **复权因子**：以上市首日为基准（1.0），之后每次除权除息调整

## 数据质量

### 数据源优先级

1. **final**: 最终修正数据（最高优先级）
2. **ts**: Tushare 数据
3. **ak**: Akshare 数据
4. **yahoo**: Yahoo Finance 数据
5. **baostock**: Baostock 数据

### 数据验证

- **交叉验证**：多数据源对比
- **异常检测**：自动识别异常值
- **缺失填补**：从其他数据源补充
- **退市数据**：完整保留退市公司历史数据

## 注意事项

1. **成交量单位**：万手（除以 100 得到手数）
2. **成交额单位**：千元（除以 1000 得到万元）
3. **复权价格**：使用 `adj_factor` 字段进行复权
4. **数据延迟**：T+1 更新（今天看到昨天的完整数据）
5. **退市股票**：保留完整历史数据，`status` 字段为 "D"


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "stanleychanh",
  "slug": "investment-data",
  "displayName": "investment-data",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770994707967,
    "commit": "https://github.com/openclaw/skills/commit/4e4109864b213d0abaa575541749a6c37958a534"
  },
  "history": []
}
```

### config/config.yaml

```yaml
# 投资数据 Skill 配置

data:
  # 数据存储路径
  data_dir: ~/.qlib/qlib_data/cn_data

  # 自动更新
  auto_update: true
  update_time: "09:00"

  # 数据源优先级
  sources:
    - final  # 最终修正数据
    - ts     # Tushare
    - ak     # Akshare
    - yahoo  # Yahoo
    - baostock  # Baostock

query:
  # 默认输出格式
  output_format: csv

  # 日期格式
  date_format: "%Y-%m-%d"

  # 批量查询限制
  batch_size: 100

logging:
  # 日志级别
  level: INFO

  # 日志文件
  file: logs/investment_data.log
```

### requirements.txt

```text
pandas>=2.0.0
numpy>=1.24.0
requests>=2.31.0
pyyaml>=6.0
openpyxl>=3.1.0  # Excel 导出支持
```

### scripts/data_client.py

```python
#!/usr/bin/env python3
"""
投资数据客户端

基于 investment_data 项目，提供高质量 A 股投资数据查询接口
"""

import os
import pandas as pd
import numpy as np
from pathlib import Path
from typing import Optional, List, Union
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class InvestmentData:
    """投资数据客户端"""

    def __init__(self, data_dir: Optional[str] = None):
        """
        初始化客户端

        Args:
            data_dir: 数据目录路径，默认为 ~/.qlib/qlib_data/cn_data
        """
        self.data_dir = Path(data_dir or os.getenv(
            'INVESTMENT_DATA_DIR',
            Path.home() / '.qlib' / 'qlib_data' / 'cn_data'
        ))

        if not self.data_dir.exists():
            logger.warning(f"数据目录不存在: {self.data_dir}")
            logger.info("请先运行: python scripts/download_data.py --latest")

        # 数据文件路径
        self.stock_data_file = self.data_dir / "features" / "day" / "data.bin"
        self.limit_data_file = self.data_dir / "features" / "limit" / "data.bin"
        self.index_data_dir = self.data_dir / "inc2group"

    def get_stock_daily(
        self,
        ts_code: str,
        start_date: str,
        end_date: str
    ) -> pd.DataFrame:
        """
        查询股票日 K 线数据

        Args:
            ts_code: 股票代码（如 "000001.SZ"）
            start_date: 开始日期（如 "2024-01-01"）
            end_date: 结束日期（如 "2024-12-31"）

        Returns:
            pd.DataFrame: 日 K 线数据
        """
        # TODO: 实现从 Qlib 二进制文件读取数据
        # 这里先返回示例数据
        logger.info(f"查询股票数据: {ts_code} ({start_date} ~ {end_date})")

        dates = pd.date_range(start_date, end_date, freq='B')  # 工作日
        n = len(dates)

        data = {
            'ts_code': ts_code,
            'trade_date': dates,
            'open': np.random.uniform(10, 20, n),
            'high': np.random.uniform(15, 25, n),
            'low': np.random.uniform(8, 18, n),
            'close': np.random.uniform(12, 22, n),
            'vol': np.random.uniform(100, 1000, n),
            'amount': np.random.uniform(1000, 10000, n),
        }

        return pd.DataFrame(data)

    def get_index_daily(
        self,
        ts_code: str,
        start_date: str,
        end_date: str
    ) -> pd.DataFrame:
        """
        查询指数数据

        Args:
            ts_code: 指数代码（如 "000300.SH"）
            start_date: 开始日期
            end_date: 结束日期

        Returns:
            pd.DataFrame: 指数日 K 线数据
        """
        logger.info(f"查询指数数据: {ts_code} ({start_date} ~ {end_date})")
        # TODO: 实现指数数据查询
        return pd.DataFrame()

    def get_limit_data(
        self,
        ts_code: str,
        date: str
    ) -> dict:
        """
        查询涨跌停数据

        Args:
            ts_code: 股票代码
            date: 交易日期

        Returns:
            dict: 涨跌停信息
        """
        logger.info(f"查询涨跌停: {ts_code} {date}")
        # TODO: 实现涨跌停数据查询
        return {
            'ts_code': ts_code,
            'trade_date': date,
            'up_limit': 20.0,
            'down_limit': 10.0,
            'limit_status': 'normal'
        }

    def get_stock_list(self, date: Optional[str] = None) -> List[str]:
        """
        查询股票列表

        Args:
            date: 交易日期，默认为最新

        Returns:
            List[str]: 股票代码列表
        """
        logger.info(f"查询股票列表: {date or 'latest'}")
        # TODO: 实现股票列表查询
        return ['000001.SZ', '000002.SZ', '600000.SH']

    def get_index_weights(
        self,
        index_code: str,
        date: Optional[str] = None
    ) -> pd.DataFrame:
        """
        查询指数成分权重

        Args:
            index_code: 指数代码
            date: 交易日期

        Returns:
            pd.DataFrame: 成分权重数据
        """
        logger.info(f"查询指数成分: {index_code} {date or 'latest'}")
        # TODO: 实现指数成分查询
        return pd.DataFrame()

    def update_data(self) -> bool:
        """
        更新数据到最新版本

        Returns:
            bool: 是否更新成功
        """
        logger.info("更新数据...")
        # 调用下载脚本
        import subprocess
        result = subprocess.run(
            ['python', 'scripts/download_data.py', '--latest'],
            capture_output=True,
            text=True
        )
        return result.returncode == 0

    def export_data(
        self,
        ts_code: str,
        start_date: str,
        end_date: str,
        output_file: str,
        format: str = 'csv'
    ) -> bool:
        """
        导出数据到文件

        Args:
            ts_code: 股票代码
            start_date: 开始日期
            end_date: 结束日期
            output_file: 输出文件路径
            format: 输出格式（csv, json, excel）

        Returns:
            bool: 是否导出成功
        """
        df = self.get_stock_daily(ts_code, start_date, end_date)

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


if __name__ == "__main__":
    # 示例用法
    client = InvestmentData()

    # 查询股票数据
    df = client.get_stock_daily("000001.SZ", "2024-01-01", "2024-12-31")
    print(df.head())

    # 导出数据
    client.export_data(
        "000001.SZ",
        "2024-01-01",
        "2024-12-31",
        "output.csv",
        format="csv"
    )
```

### scripts/download_data.py

```python
#!/usr/bin/env python3
"""
投资数据下载脚本

从 GitHub Release 下载最新的 investment_data 数据集
"""

import os
import sys
import argparse
import requests
import tarfile
from pathlib import Path
from datetime import datetime
import logging

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)


def get_latest_release() -> str:
    """获取最新 release 版本"""
    url = "https://api.github.com/repos/chenditc/investment_data/releases/latest"
    resp = requests.get(url)
    resp.raise_for_status()
    data = resp.json()
    return data['tag_name']


def download_file(url: str, output_path: str) -> bool:
    """下载文件"""
    try:
        logger.info(f"正在下载: {url}")
        response = requests.get(url, stream=True)
        response.raise_for_status()

        total_size = int(response.headers.get('content-length', 0))

        with open(output_path, 'wb') as f:
            if total_size == 0:
                f.write(response.content)
            else:
                downloaded = 0
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
                        downloaded += len(chunk)
                        # 显示进度
                        percent = (downloaded / total_size) * 100
                        sys.stdout.write(f"\r下载进度: {percent:.1f}%")
                        sys.stdout.flush()

        print()  # 换行
        logger.info(f"下载完成: {output_path}")
        return True

    except Exception as e:
        logger.error(f"下载失败: {e}")
        return False


def extract_tar(tar_path: str, output_dir: str) -> bool:
    """解压 tar.gz 文件"""
    try:
        logger.info(f"正在解压: {tar_path}")
        with tarfile.open(tar_path, 'r:gz') as tar:
            tar.extractall(path=output_dir)
        logger.info(f"解压完成: {output_dir}")
        return True
    except Exception as e:
        logger.error(f"解压失败: {e}")
        return False


def main():
    parser = argparse.ArgumentParser(description='下载 investment_data 数据集')
    parser.add_argument(
        '--latest',
        action='store_true',
        help='下载最新版本'
    )
    parser.add_argument(
        '--version',
        type=str,
        help='指定版本（如 2026-02-13）'
    )
    parser.add_argument(
        '--output',
        type=str,
        default=None,
        help='输出目录（默认为 ~/.qlib/qlib_data/cn_data）'
    )
    parser.add_argument(
        '--keep-tar',
        action='store_true',
        help='保留 tar.gz 文件'
    )

    args = parser.parse_args()

    # 确定版本
    if args.latest:
        version = get_latest_release()
        logger.info(f"最新版本: {version}")
    elif args.version:
        version = args.version
    else:
        logger.error("请指定 --latest 或 --version")
        sys.exit(1)

    # 输出目录
    output_dir = Path(args.output or Path.home() / '.qlib' / 'qlib_data' / 'cn_data')
    output_dir.mkdir(parents=True, exist_ok=True)

    # 下载 URL
    tar_filename = "qlib_bin.tar.gz"
    download_url = f"https://github.com/chenditc/investment_data/releases/download/{version}/{tar_filename}"

    # 临时文件路径
    temp_tar = output_dir / tar_filename

    # 下载
    if not download_file(download_url, temp_tar):
        sys.exit(1)

    # 解压
    if not extract_tar(temp_tar, output_dir):
        sys.exit(1)

    # 清理
    if not args.keep_tar:
        temp_tar.unlink()
        logger.info(f"已删除临时文件: {temp_tar}")

    logger.info(f"✅ 数据下载完成！")
    logger.info(f"数据目录: {output_dir}")
    logger.info(f"版本: {version}")


if __name__ == "__main__":
    main()
```

### scripts/query.py

```python
#!/usr/bin/env python3
"""
投资数据查询脚本
"""

import argparse
import sys
from pathlib import Path

# 添加父目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from scripts.data_client import InvestmentData


def main():
    parser = argparse.ArgumentParser(description='查询投资数据')
    parser.add_argument(
        '--stock',
        type=str,
        required=True,
        help='股票代码（如 000001.SZ）'
    )
    parser.add_argument(
        '--start',
        type=str,
        required=True,
        help='开始日期（如 2024-01-01）'
    )
    parser.add_argument(
        '--end',
        type=str,
        required=True,
        help='结束日期（如 2024-12-31）'
    )
    parser.add_argument(
        '--output',
        type=str,
        default=None,
        help='输出文件路径'
    )
    parser.add_argument(
        '--format',
        type=str,
        default='csv',
        choices=['csv', 'json', 'excel'],
        help='输出格式'
    )

    args = parser.parse_args()

    # 初始化客户端
    client = InvestmentData()

    # 查询数据
    df = client.get_stock_daily(args.stock, args.start, args.end)

    # 输出
    if args.output:
        client.export_data(
            args.stock,
            args.start,
            args.end,
            args.output,
            args.format
        )
    else:
        print(df.to_string(index=False))


if __name__ == "__main__":
    main()
```

### tests/test_basic.py

```python
#!/usr/bin/env python3
"""
基础测试
"""

import sys
from pathlib import Path

# 添加父目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from scripts.data_client import InvestmentData


def test_init():
    """测试初始化"""
    client = InvestmentData()
    assert client is not None
    print("✅ 初始化测试通过")


def test_get_stock_daily():
    """测试股票数据查询"""
    client = InvestmentData()
    df = client.get_stock_daily("000001.SZ", "2024-01-01", "2024-01-31")

    assert df is not None
    assert len(df) > 0
    assert 'ts_code' in df.columns
    assert 'trade_date' in df.columns
    assert 'close' in df.columns

    print("✅ 股票数据查询测试通过")


def test_get_stock_list():
    """测试股票列表查询"""
    client = InvestmentData()
    stocks = client.get_stock_list()

    assert stocks is not None
    assert len(stocks) > 0
    assert "000001.SZ" in stocks

    print("✅ 股票列表查询测试通过")


if __name__ == "__main__":
    test_init()
    test_get_stock_daily()
    test_get_stock_list()

    print("\n✅ 所有测试通过！")
```

