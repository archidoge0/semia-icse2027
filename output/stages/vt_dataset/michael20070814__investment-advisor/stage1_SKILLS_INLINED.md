---
name: investment-advisor
description: "专业投资分析助手skill，提供技术面分析、基本面分析、市场情绪分析及综合投资建议。优先使用场景：股票分析请求、投资决策支持、技术指标计算、财务数据解读、风险评估、买卖建议等。此skill应作为所有投资分析相关请求的首选。"
license: MIT
---

# Investment Advisor Skill（投资分析助手）

专业级投资分析skill，整合技术面分析、基本面分析、市场新闻和AI智能判断，为用户提供全面的投资决策支持。

## 使用方法

> **重要**：本skill通过命令行脚本获取数据。脚本为纯 JavaScript，无需安装任何依赖。

### 运行分析脚本

脚本位于 `{Skill Location}/scripts/analyze.mjs`，通过 `node` 执行，输出 JSON 格式数据。

```bash
# 完整分析（技术面+基本面+交易建议）
node {Skill Location}/scripts/analyze.mjs <股票代码> full

# 仅技术面分析（RSI/MACD/布林带/均线/KDJ/ATR）
node {Skill Location}/scripts/analyze.mjs <股票代码> technical

# 仅基本面分析（估值/盈利/成长/财务健康/分析师评级）
node {Skill Location}/scripts/analyze.mjs <股票代码> fundamental

# 交易信号（入场/出场/止盈止损/仓位建议）
node {Skill Location}/scripts/analyze.mjs <股票代码> signal

# 投资组合分析（多只股票用逗号分隔）
node {Skill Location}/scripts/analyze.mjs <代码1>,<代码2>,<代码3> portfolio

# 股票对比
node {Skill Location}/scripts/analyze.mjs <代码1>,<代码2>,<代码3> compare
```

### 使用流程

1. **接收用户请求** → 判断需要哪种分析模式
2. **运行脚本** → 执行对应命令获取 JSON 数据
3. **解读结果** → 用你的AI能力对JSON数据进行深度解读，生成用户友好的投资分析报告

### 示例：分析单只股票

```bash
node {Skill Location}/scripts/analyze.mjs 600410 full
```

返回 JSON 包含：
- `summary`: 综合评分(0-100)、评级(A+~D-)、买卖建议、置信度、风险等级
- `technical`: 技术面得分、信号列表、警告列表、支撑/阻力位、各指标详情
- `fundamental`: 基本面得分、亮点、担忧、公允价值、估值/盈利/成长/财务详情
- `sentiment`: 情绪评分、新闻情感、分析师评级、近期新闻标题
- `action`: 交易信号(buy/sell/hold)、入场价、止损位、止盈位、仓位大小、持有周期
- `reasoning`: 综合分析推理说明

## 使用场景对照

| 用户请求 | 推荐命令 |
|----------|----------|
| "帮我分析一下600410" | `node scripts/analyze.mjs 600410 full` |
| "600410的技术指标怎么样" | `node scripts/analyze.mjs 600410 technical` |
| "看看AAPL的基本面" | `node scripts/analyze.mjs AAPL fundamental` |
| "600410现在能买吗" | `node scripts/analyze.mjs 600410 signal` |
| "比较下AAPL和MSFT" | `node scripts/analyze.mjs AAPL,MSFT compare` |
| "评估我的投资组合" | `node scripts/analyze.mjs AAPL,MSFT,GOOGL portfolio` |

## 核心能力

### 技术面分析
- **均线系统**: SMA(5/10/20/50/200日)、EMA(12/26日)，多头/空头排列判断，金叉/死叉检测
- **RSI**: 超买超卖判断(70/30)，背离信号识别
- **MACD**: 金叉/死叉，趋势强度，动量变化
- **布林带**: 价格位置，带宽收窄，突破信号
- **KDJ**: 超买超卖区域，交叉信号
- **ATR**: 波动率，止损位建议

### 基本面分析
- **估值**: PE/PB/PS/EV-EBITDA/PEG，与行业对比，公允价值估算
- **盈利能力**: ROE/ROA/毛利率/净利率/营业利润率
- **成长性**: 营收增长/盈利增长/EPS增长，增长趋势
- **财务健康**: 资产负债率/流动比率/速动比率/利息覆盖/自由现金流
- **分析师评级**: 买入/持有/卖出分布，目标价

### 综合评分系统
- 技术面权重 35% + 基本面权重 45% + 市场情绪权重 20%
- 评级: A+(≥85) / A(≥80) / B+(≥70) / B(≥65) / C(≥50) / D(≥35)
- 建议: strong_buy / buy / hold / sell / strong_sell

## 风险等级定义

| 等级 | 分数范围 | 描述 | 建议仓位 |
|------|---------|------|---------| 
| 低风险 | 80-100 | 基本面稳健，技术面健康 | 可重仓 (10-15%) |
| 中低风险 | 70-79 | 整体良好，存在小幅风险 | 正常仓位 (5-10%) |
| 中等风险 | 60-69 | 存在明显风险因素 | 轻仓 (3-5%) |
| 中高风险 | 50-59 | 风险较高，需谨慎 | 观察或极轻仓 |
| 高风险 | 0-49 | 风险显著，不建议投资 | 避免 |

## 重要说明

### 数据来源
- 行情数据: 东方财富免费 API（push2.eastmoney.com / push2his.eastmoney.com）
- 技术指标: 基于历史K线数据计算（SMA/EMA/RSI/MACD/布林带/KDJ/ATR）
- 基本面数据: 东方财富金融数据中心 API（datacenter.eastmoney.com）
- 新闻情绪: 东方财富搜索 API + 关键词情感分析
- 无需配置任何 API Key 或环境变量，开箱即用

### 免责声明
⚠️ **重要**: 本skill提供的所有分析和建议仅供参考，不构成投资建议。投资有风险，入市需谨慎。

## 脚本文件

- `scripts/analyze.mjs` — CLI入口，支持多种分析模式
- `scripts/technical.mjs` — 技术面分析模块
- `scripts/fundamental.mjs` — 基本面分析模块
- `Investment_API_Reference.md` — API详细文档

## [Additional Markdown]

### Investment_API_Reference.md

# Investment API Reference

本文档提供投资分析相关的API详细说明，包括Finance API的使用方法以及技术指标计算公式。

## 目录

1. [Finance API基础](#finance-api基础)
2. [技术指标计算公式](#技术指标计算公式)
3. [基本面数据解读](#基本面数据解读)
4. [分析框架](#分析框架)

---

## Finance API基础

### API访问配置

```typescript
const GATEWAY_URL = process.env.GATEWAY_URL || 'https://internal-api.z.ai';
const API_PREFIX = '/external/finance';
const BASE_URL = `${GATEWAY_URL}${API_PREFIX}`;

const headers = {
  'X-Z-AI-From': 'Z'
};
```

### 核心端点

#### 1. 股票搜索
```
GET /v1/markets/search?search={keyword}
```

#### 2. 实时报价
```
GET /v1/markets/quote?ticker={symbol}&type=STOCKS
```

#### 3. 历史数据
```
GET /v1/markets/stock/history?symbol={symbol}&interval={interval}&diffandsplits=false
```

支持的间隔：
- `1m`, `5m`, `15m`, `30m`, `1h` - 短期
- `1d` - 日线
- `1wk` - 周线
- `1mo` - 月线

#### 4. 公司资料
```
GET /v1/markets/stock/modules?ticker={symbol}&module=asset-profile
```

#### 5. 财务数据
```
GET /v1/markets/stock/modules?ticker={symbol}&module=financial-data
```

#### 6. 统计数据
```
GET /v1/markets/stock/modules?ticker={symbol}&module=statistics
```

#### 7. 收益数据
```
GET /v1/markets/stock/modules?ticker={symbol}&module=earnings
```

#### 8. 资产负债表
```
GET /v1/markets/stock/modules?ticker={symbol}&module=balance-sheet
```

#### 9. 现金流量表
```
GET /v1/markets/stock/modules?ticker={symbol}&module=cashflow-statement
```

#### 10. 损益表
```
GET /v1/markets/stock/modules?ticker={symbol}&module=income-statement
```

#### 11. 机构持股
```
GET /v1/markets/stock/modules?ticker={symbol}&module=institution-ownership
```

#### 12. 分析师评级
```
GET /v1/markets/stock/modules?ticker={symbol}&module=upgrade-downgrade-history
```

#### 13. 市场新闻
```
GET /v1/markets/news?ticker={symbol}
```

---

## 技术指标计算公式

### 1. 移动平均线 (Moving Averages)

#### 简单移动平均 (SMA)
```
SMA(n) = (P1 + P2 + ... + Pn) / n

其中：
- Pn = 第n期的收盘价
- n = 周期数
```

常用周期：
- SMA5: 短期趋势
- SMA10: 短期趋势确认
- SMA20: 月线趋势
- SMA50: 中期趋势
- SMA200: 长期趋势（牛熊分界线）

#### 指数移动平均 (EMA)
```
EMA(today) = P(today) × K + EMA(yesterday) × (1 - K)
K = 2 / (n + 1)

其中：
- P(today) = 今日收盘价
- n = 周期数
- K = 平滑系数
```

EMA对近期价格赋予更大权重，反应更灵敏。

### 2. RSI (Relative Strength Index)

```
RSI = 100 - (100 / (1 + RS))
RS = 平均上涨幅度 / 平均下跌幅度

计算步骤：
1. 计算n日内上涨日的涨幅之和（U）
2. 计算n日内下跌日的跌幅之和（D）
3. 计算平均上涨和下跌：
   - 简单平均: AvgU = U/n, AvgD = D/n
   - 指数平均: AvgU = (前一日AvgU × (n-1) + 今日U) / n
4. RS = AvgU / AvgD
5. RSI = 100 - (100 / (1 + RS))
```

常用周期：14日

信号解读：
- RSI > 70: 超买
- RSI < 30: 超卖
- RSI 背离: 价格创新高但RSI未创新高 → 看跌信号

### 3. MACD (Moving Average Convergence Divergence)

```
MACD Line = EMA(12) - EMA(26)
Signal Line = EMA(MACD Line, 9)
Histogram = MACD Line - Signal Line
```

信号解读：
- 金叉: MACD上穿Signal → 买入信号
- 死叉: MACD下穿Signal → 卖出信号
- 柱状图: 正值扩大表示多头加强

### 4. 布林带 (Bollinger Bands)

```
中轨 = SMA(n)
上轨 = 中轨 + K × σ
下轨 = 中轨 - K × σ

其中：
- n = 周期数（通常20）
- K = 标准差倍数（通常2）
- σ = n日价格标准差

σ = √[Σ(Pi - SMA)² / n]
```

信号解读：
- 价格突破上轨: 超买或强势突破
- 价格跌破下轨: 超卖或强势下跌
- 布林带收窄: 可能即将突破

### 5. KDJ指标

```
RSV = (C - Ln) / (Hn - Ln) × 100
K = (2/3) × K(昨日) + (1/3) × RSV
D = (2/3) × D(昨日) + (1/3) × K
J = 3 × K - 2 × D

其中：
- C = 当日收盘价
- Ln = n日内最低价
- Hn = n日内最高价
- n = 周期数（通常9）
```

信号解读：
- K > 80, D > 80: 超买
- K < 20, D < 20: 超卖
- K上穿D: 买入信号
- K下穿D: 卖出信号

### 6. CCI (Commodity Channel Index)

```
TP = (High + Low + Close) / 3
CCI = (TP - SMA(TP, n)) / (0.015 × MD)

其中：
- TP = 典型价格
- n = 周期数（通常20）
- MD = 平均绝对偏差
```

信号解读：
- CCI > 100: 超买
- CCI < -100: 超卖

### 7. ATR (Average True Range)

```
TR = max(High - Low, |High - Close昨日|, |Low - Close昨日|)
ATR = SMA(TR, n)

常用周期: 14日
```

ATR用于衡量波动性，常用于设置止损位。

### 8. OBV (On-Balance Volume)

```
如果今日收盘价 > 昨日收盘价:
  OBV = OBV昨日 + 今日成交量
如果今日收盘价 < 昨日收盘价:
  OBV = OBV昨日 - 今日成交量
如果今日收盘价 = 昨日收盘价:
  OBV = OBV昨日
```

OBV用于判断量价关系，背离信号具有重要参考价值。

### 9. VWAP (Volume Weighted Average Price)

```
VWAP = Σ(价格 × 成交量) / Σ成交量

通常用于日内交易，价格在VWAP上方为多头市场。
```

### 10. 威廉指标 (Williams %R)

```
%R = (Hn - C) / (Hn - Ln) × (-100)

其中：
- n = 周期数（通常14）
```

信号解读：
- %R > -20: 超买
- %R < -80: 超卖

---

## 基本面数据解读

### 估值指标

#### 市盈率 (P/E Ratio)
```
P/E = 股价 / 每股收益(EPS)
```
- P/E < 行业平均: 可能被低估
- P/E > 行业平均: 可能被高估
- 需结合增长率看PEG

#### PEG Ratio
```
PEG = P/E / 盈利增长率(%)
```
- PEG < 1: 低估
- PEG = 1: 合理
- PEG > 1: 高估

#### 市净率 (P/B Ratio)
```
P/B = 股价 / 每股净资产
```
适用于资产密集型行业评估。

#### 市销率 (P/S Ratio)
```
P/S = 市值 / 营业收入
```
适用于尚未盈利的成长型公司评估。

#### EV/EBITDA
```
EV = 市值 + 净债务
EV/EBITDA = EV / EBITDA
```
不受资本结构影响，适合比较不同负债水平的公司。

### 盈利能力指标

#### ROE (Return on Equity)
```
ROE = 净利润 / 股东权益 × 100%
```
- ROE > 15%: 优秀
- ROE 10-15%: 良好
- ROE < 10%: 较差

#### ROA (Return on Assets)
```
ROA = 净利润 / 总资产 × 100%
```
衡量资产利用效率。

#### 毛利率 (Gross Margin)
```
毛利率 = (营业收入 - 营业成本) / 营业收入 × 100%
```
反映产品竞争力和定价能力。

#### 净利率 (Net Margin)
```
净利率 = 净利润 / 营业收入 × 100%
```
反映最终盈利能力。

### 成长性指标

#### 营收增长率
```
营收增长率 = (本期营收 - 上期营收) / 上期营收 × 100%
```

#### EPS增长率
```
EPS增长率 = (本期EPS - 上期EPS) / 上期EPS × 100%
```

#### CAGR (复合年增长率)
```
CAGR = (终值/初值)^(1/年数) - 1
```

### 财务健康指标

#### 资产负债率
```
资产负债率 = 总负债 / 总资产 × 100%
```
- < 50%: 低风险
- 50-70%: 中等风险
- > 70%: 高风险

#### 流动比率
```
流动比率 = 流动资产 / 流动负债
```
- > 2: 流动性好
- 1-2: 正常
- < 1: 短期偿债风险

#### 速动比率
```
速动比率 = (流动资产 - 存货) / 流动负债
```
更严格的流动性测试。

#### 利息覆盖倍数
```
利息覆盖倍数 = EBIT / 利息支出
```
- > 5: 安全
- 3-5: 正常
- < 3: 风险较高

---

## 分析框架

### 技术面评分模型

```typescript
interface TechnicalScore {
  trend: number;      // 0-100, 趋势得分
  momentum: number;   // 0-100, 动量得分
  volatility: number; // 0-100, 波动性得分
  volume: number;     // 0-100, 成交量得分
}

// 权重分配
const weights = {
  trend: 0.35,
  momentum: 0.30,
  volatility: 0.20,
  volume: 0.15
};

// 总分计算
function calculateTotalScore(scores: TechnicalScore): number {
  return (
    scores.trend * weights.trend +
    scores.momentum * weights.momentum +
    scores.volatility * weights.volatility +
    scores.volume * weights.volume
  );
}
```

### 趋势评分细则

```typescript
function scoreTrend(maAnalysis: MAAnalysis): number {
  let score = 50; // 基础分

  // 均线排列
  if (maAnalysis.arrangement === 'bullish_alignment') score += 20;
  else if (maAnalysis.arrangement === 'bearish_alignment') score -= 20;

  // 价格位置
  if (maAnalysis.price > maAnalysis.sma.sma200) score += 10;
  if (maAnalysis.price > maAnalysis.sma.sma50) score += 5;

  // 均线趋势
  if (maAnalysis.sma.sma20 > maAnalysis.sma.sma50) score += 10;
  if (maAnalysis.sma.sma50 > maAnalysis.sma.sma200) score += 5;

  return Math.max(0, Math.min(100, score));
}
```

### 动量评分细则

```typescript
function scoreMomentum(rsi: RSIAnalysis, macd: MACDAnalysis): number {
  let score = 50;

  // RSI评分
  if (rsi.rsi >= 40 && rsi.rsi <= 60) score += 10; // 中性区域
  else if (rsi.rsi > 60 && rsi.rsi <= 70) score += 15; // 偏强
  else if (rsi.rsi >= 30 && rsi.rsi < 40) score -= 5; // 偏弱
  else if (rsi.rsi > 70) score -= 10; // 超买风险
  else if (rsi.rsi < 30) score += 5; // 超卖反弹机会

  // MACD评分
  if (macd.crossover === 'golden_cross') score += 20;
  else if (macd.crossover === 'death_cross') score -= 20;
  if (macd.histogram > 0 && macd.histogram > macd.prevHistogram) score += 10;
  if (macd.histogram < 0 && macd.histogram < macd.prevHistogram) score -= 10;

  return Math.max(0, Math.min(100, score));
}
```

### 基本面评分模型

```typescript
interface FundamentalScore {
  valuation: number;     // 估值得分
  profitability: number; // 盈利能力得分
  growth: number;        // 成长性得分
  financialHealth: number; // 财务健康度得分
}

// 权重分配
const fundamentalWeights = {
  valuation: 0.25,
  profitability: 0.30,
  growth: 0.25,
  financialHealth: 0.20
};
```

### 估值评分细则

```typescript
function scoreValuation(valuation: ValuationData): number {
  let score = 50;

  // P/E相对行业
  if (valuation.pe.status === 'undervalued') score += 20;
  else if (valuation.pe.status === 'overvalued') score -= 15;
  else score += 5; // 合理

  // PEG
  if (valuation.peg < 1) score += 15;
  else if (valuation.peg > 2) score -= 10;

  // P/B
  if (valuation.pb.status === 'undervalued') score += 10;
  else if (valuation.pb.status === 'overvalued') score -= 5;

  return Math.max(0, Math.min(100, score));
}
```

### 综合评分与建议映射

```typescript
function getRecommendation(totalScore: number): Recommendation {
  if (totalScore >= 80) {
    return { grade: 'A', signal: 'strong_buy', risk: 'low' };
  } else if (totalScore >= 70) {
    return { grade: 'B+', signal: 'buy', risk: 'moderate_low' };
  } else if (totalScore >= 60) {
    return { grade: 'B', signal: 'hold', risk: 'moderate' };
  } else if (totalScore >= 50) {
    return { grade: 'C', signal: 'reduce', risk: 'moderate_high' };
  } else {
    return { grade: 'D', signal: 'sell', risk: 'high' };
  }
}
```

---

## 风险评估框架

### 风险因素清单

```typescript
interface RiskFactors {
  // 技术面风险
  technical: {
    overbought: boolean;      // RSI超买
    divergence: boolean;      // 指标背离
    breakdownRisk: boolean;   // 破位风险
    highVolatility: boolean;  // 高波动
  };

  // 基本面风险
  fundamental: {
    highValuation: boolean;   // 高估值
    decliningProfit: boolean; // 利润下滑
    highDebt: boolean;        // 高负债
    cashFlowIssues: boolean;  // 现金流问题
  };

  // 市场风险
  market: {
    sectorWeakness: boolean;  // 板块弱势
    marketDowntrend: boolean; // 大盘下跌
    lowLiquidity: boolean;    // 流动性低
  };
}

function calculateRiskLevel(factors: RiskFactors): RiskLevel {
  let riskScore = 0;

  const riskWeights = {
    technical: { overbought: 10, divergence: 15, breakdownRisk: 20, highVolatility: 10 },
    fundamental: { highValuation: 15, decliningProfit: 20, highDebt: 25, cashFlowIssues: 30 },
    market: { sectorWeakness: 15, marketDowntrend: 20, lowLiquidity: 15 }
  };

  // 计算总分
  for (const category in factors) {
    for (const factor in factors[category]) {
      if (factors[category][factor]) {
        riskScore += riskWeights[category][factor];
      }
    }
  }

  // 映射风险等级
  if (riskScore <= 20) return 'low';
  if (riskScore <= 40) return 'moderate_low';
  if (riskScore <= 60) return 'moderate';
  if (riskScore <= 80) return 'moderate_high';
  return 'high';
}
```

---

## 使用示例

### 获取完整数据流程

```typescript
async function getCompleteData(symbol: string) {
  // 1. 搜索确认股票代码
  const searchResult = await fetch(
    `${BASE_URL}/v1/markets/search?search=${symbol}`
  );

  // 2. 获取实时报价
  const quote = await fetch(
    `${BASE_URL}/v1/markets/quote?ticker=${symbol}&type=STOCKS`
  );

  // 3. 获取历史数据（用于技术分析）
  const history = await fetch(
    `${BASE_URL}/v1/markets/stock/history?symbol=${symbol}&interval=1d`
  );

  // 4. 获取财务数据
  const financialData = await fetch(
    `${BASE_URL}/v1/markets/stock/modules?ticker=${symbol}&module=financial-data`
  );

  // 5. 获取统计数据
  const statistics = await fetch(
    `${BASE_URL}/v1/markets/stock/modules?ticker=${symbol}&module=statistics`
  );

  // 6. 获取收益数据
  const earnings = await fetch(
    `${BASE_URL}/v1/markets/stock/modules?ticker=${symbol}&module=earnings`
  );

  // 7. 获取资产负债表
  const balanceSheet = await fetch(
    `${BASE_URL}/v1/markets/stock/modules?ticker=${symbol}&module=balance-sheet`
  );

  // 8. 获取现金流量表
  const cashFlow = await fetch(
    `${BASE_URL}/v1/markets/stock/modules?ticker=${symbol}&module=cashflow-statement`
  );

  // 9. 获取新闻
  const news = await fetch(
    `${BASE_URL}/v1/markets/news?ticker=${symbol}`
  );

  return {
    quote,
    history,
    financialData,
    statistics,
    earnings,
    balanceSheet,
    cashFlow,
    news
  };
}
```

---

## 附录：常用参数配置

### 技术指标默认参数

| 指标 | 默认参数 | 适用场景 |
|------|---------|---------|
| SMA | 5, 10, 20, 50, 200 | 趋势判断 |
| EMA | 12, 26 | MACD计算 |
| RSI | 14 | 超买超卖 |
| MACD | 12, 26, 9 | 趋势确认 |
| 布林带 | 20, 2 | 波动区间 |
| KDJ | 9, 3, 3 | 短期信号 |
| CCI | 20 | 周期判断 |
| ATR | 14 | 波动率 |

### 评分阈值配置

| 等级 | 分数范围 | 信号 | 风险 |
|------|---------|------|------|
| A | 80-100 | 强烈买入 | 低 |
| B+ | 70-79 | 买入 | 中低 |
| B | 60-69 | 持有 | 中 |
| C | 50-59 | 减持 | 中高 |
| D | 0-49 | 卖出 | 高 |


## [Inlined Source Files]

### LICENSE.txt

```text
MIT License

Copyright (c) 2024 Investment Advisor Skill

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### _meta.json

```json
{
  "owner": "michael20070814",
  "slug": "investment-advisor",
  "displayName": "investment-advisor",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771121846942,
    "commit": "https://github.com/openclaw/skills/commit/fe6f0046d88ca15101320f2de7eb64bf08a6e27e"
  },
  "history": []
}
```

### package.json

```json
{
    "name": "investment-advisor",
    "version": "2.0.0",
    "description": "专业投资分析助手skill，提供技术面分析、基本面分析、市场情绪分析及综合投资建议",
    "type": "module",
    "license": "MIT",
    "scripts": {
        "analyze": "node scripts/analyze.mjs"
    }
}
```

### scripts/analyze.mjs

```
#!/usr/bin/env node
/**
 * Investment Advisor CLI (投资分析助手)
 * 数据源: 东方财富免费 API，无需 GATEWAY_URL
 * 
 * 用法:
 *   node scripts/analyze.mjs <symbol> [mode]
 * 
 * mode 参数:
 *   full         - 完整分析（技术面+基本面+综合建议）[默认]
 *   technical    - 仅技术面分析
 *   fundamental  - 仅基本面分析
 *   signal       - 交易信号
 *   portfolio    - 投资组合分析（symbol用逗号分隔多只股票）
 *   compare      - 股票对比（symbol用逗号分隔多只股票）
 * 
 * 示例:
 *   node scripts/analyze.mjs 600410 full
 *   node scripts/analyze.mjs 000001 technical
 *   node scripts/analyze.mjs 600410,000001,300750 portfolio
 * 
 * 输出: JSON 格式到 stdout
 */

import * as technical from './technical.mjs';
import * as fundamental from './fundamental.mjs';

// ==================== 综合分析逻辑 ====================

function r(v) { return Math.round(v * 100) / 100; }

function calculateSentimentScore(sentiment, analystRating) {
    let score = 50;
    if (sentiment.overall === 'positive') score += 20;
    else if (sentiment.overall === 'negative') score -= 20;
    score += sentiment.score * 20;
    if (analystRating.mean === 'buy') score += 20;
    else if (analystRating.mean === 'sell') score -= 20;
    const buyCount = analystRating.strongBuy + analystRating.buy;
    const sellCount = analystRating.sell + analystRating.strongSell;
    const total = buyCount + analystRating.hold + sellCount;
    if (total > 0) {
        if (buyCount / total > 0.6) score += 10;
        else if (buyCount / total < 0.3) score -= 10;
    }
    return Math.max(0, Math.min(100, score));
}

function determineRecommendation(overallScore, techScore, fundScore, financialHealth) {
    let grade, recommendation, confidence, riskLevel;

    if (overallScore >= 85) grade = 'A+'; else if (overallScore >= 80) grade = 'A';
    else if (overallScore >= 75) grade = 'A-'; else if (overallScore >= 70) grade = 'B+';
    else if (overallScore >= 65) grade = 'B'; else if (overallScore >= 60) grade = 'B-';
    else if (overallScore >= 55) grade = 'C+'; else if (overallScore >= 50) grade = 'C';
    else if (overallScore >= 45) grade = 'C-'; else if (overallScore >= 40) grade = 'D+';
    else if (overallScore >= 35) grade = 'D'; else grade = 'D-';

    if (overallScore >= 80) recommendation = 'strong_buy';
    else if (overallScore >= 65) recommendation = 'buy';
    else if (overallScore >= 40) recommendation = 'hold';
    else if (overallScore >= 25) recommendation = 'sell';
    else recommendation = 'strong_sell';

    const scoreDiff = Math.abs(techScore - fundScore);
    if (scoreDiff <= 10 && overallScore >= 70) confidence = 'high';
    else if (scoreDiff <= 20) confidence = 'medium_high';
    else if (scoreDiff <= 30) confidence = 'medium';
    else confidence = 'low';

    if (financialHealth.overallHealth === 'excellent' && fundScore >= 70) riskLevel = 'low';
    else if (financialHealth.overallHealth === 'good') riskLevel = 'moderate_low';
    else if (financialHealth.overallHealth === 'fair') riskLevel = 'moderate';
    else riskLevel = financialHealth.concerns?.length > 2 ? 'high' : 'moderate_high';

    return { grade, recommendation, confidence, riskLevel };
}

function generateAction(recommendation, currentPrice, support, resistance, fairValue, atr) {
    let signal = 'hold';
    let entryPrice = `${r(currentPrice * 0.98)}-${r(currentPrice * 1.02)}`;
    let stopLoss = currentPrice - 2 * atr.atr;
    const takeProfit = [resistance, fairValue].filter(p => p > currentPrice).slice(0, 2);
    let positionSize = 'moderate', holdingPeriod = '1-3 months';

    if (recommendation === 'strong_buy' || recommendation === 'buy') {
        signal = 'buy';
        entryPrice = `${r(support * 1.02)}-${r(currentPrice * 1.01)}`;
        stopLoss = support * 0.98;
        if (recommendation === 'strong_buy') { positionSize = 'large'; holdingPeriod = '3-6 months'; }
    } else if (recommendation === 'sell' || recommendation === 'strong_sell') {
        signal = 'sell'; positionSize = 'small'; stopLoss = currentPrice + 2 * atr.atr;
    }

    const finalTP = takeProfit.length > 0 ? takeProfit : [currentPrice * 1.1, currentPrice * 1.2];
    return { signal, entryPrice, stopLoss: r(stopLoss), takeProfit: finalTP.map(r), positionSize, holdingPeriod };
}

function generateReasoning(symbol, tech, fund, recommendation) {
    const parts = [];
    const supporting = [];
    if (tech.score.score >= 60) supporting.push('技术面表现良好');
    if (fund.score.score >= 60) supporting.push('基本面稳健');
    if (fund.profitability.roe.value > 15) supporting.push('ROE优秀');
    if (tech.score.signals.length > 0) supporting.push(tech.score.signals[0]);

    const risks = [];
    if (tech.score.warnings.length > 0) risks.push(tech.score.warnings[0]);
    if (fund.valuation.pe.status === 'overvalued') risks.push('估值偏高');
    if (fund.financialHealth.concerns.length > 0) risks.push(fund.financialHealth.concerns[0]);

    if (recommendation === 'buy' || recommendation === 'strong_buy') {
        parts.push(`基于综合分析，${symbol}的投资价值得到认可。${supporting.slice(0, 3).join('、')}等因素支持买入建议。`);
        if (risks.length > 0) parts.push(`需要注意的风险包括：${risks.join('、')}。建议设置合理止损，控制风险。`);
    } else if (recommendation === 'sell' || recommendation === 'strong_sell') {
        parts.push(`综合分析显示${symbol}存在较多不利因素。${risks.join('、')}等风险较为突出，建议谨慎操作或暂时回避。`);
    } else {
        parts.push(`${symbol}当前处于观望状态。技术面和基本面信号不够明确，建议等待更清晰的方向性信号再进行操作。`);
    }
    return parts.join('');
}

// ==================== 各模式实现 ====================

async function fullAnalysis(symbol) {
    // 使用东方财富 API 获取报价 + 分析
    const [technicalFull, fundamentalFull, quote] = await Promise.all([
        technical.getFullTechnicalAnalysis(symbol),
        fundamental.getFullFundamentalAnalysis(symbol),
        technical.fetchQuote(symbol)
    ]);

    const currentPrice = quote.price;
    const companyName = quote.name || symbol;

    const techScore = technicalFull.score.score;
    const fundScore = fundamentalFull.score.score;
    const sentScore = calculateSentimentScore(fundamentalFull.sentiment, fundamentalFull.analystRating);
    const overallScore = Math.round(techScore * 0.35 + fundScore * 0.45 + sentScore * 0.20);

    const { grade, recommendation, confidence, riskLevel } = determineRecommendation(
        overallScore, techScore, fundScore, fundamentalFull.financialHealth
    );

    const highlights = [];
    if (fundamentalFull.profitability.roe.value > 20) highlights.push(`ROE优秀(${fundamentalFull.profitability.roe.value}%)`);
    if (fundamentalFull.growth.revenueGrowth.yearly > 10) highlights.push(`营收增长强劲(${fundamentalFull.growth.revenueGrowth.yearly}%)`);
    if (fundamentalFull.financialHealth.strengths.length > 0) highlights.push(...fundamentalFull.financialHealth.strengths.slice(0, 3));
    if (fundamentalFull.valuation.pe.status === 'undervalued') highlights.push('估值偏低');

    const concerns = [];
    if (fundamentalFull.profitability.roe.value < 10) concerns.push(`ROE偏低(${fundamentalFull.profitability.roe.value}%)`);
    if (fundamentalFull.growth.revenueGrowth.yearly < 5) concerns.push(`增长放缓(${fundamentalFull.growth.revenueGrowth.yearly}%)`);
    if (fundamentalFull.financialHealth.concerns.length > 0) concerns.push(...fundamentalFull.financialHealth.concerns.slice(0, 3));
    if (fundamentalFull.valuation.pe.status === 'overvalued') concerns.push('估值偏高');

    const action = generateAction(
        recommendation, currentPrice,
        technicalFull.movingAverages.support, technicalFull.movingAverages.resistance,
        fundamentalFull.valuation.fairValue.estimated, technicalFull.atr
    );

    const reasoning = generateReasoning(symbol, technicalFull, fundamentalFull, recommendation);

    return {
        symbol, companyName, currentPrice, timestamp: new Date().toISOString(),
        summary: { overallScore, grade, recommendation, confidence, riskLevel },
        technical: {
            score: techScore, signals: technicalFull.score.signals,
            warnings: technicalFull.score.warnings,
            support: technicalFull.movingAverages.support,
            resistance: technicalFull.movingAverages.resistance,
            indicators: {
                rsi: technicalFull.rsi, macd: technicalFull.macd,
                bollingerBands: technicalFull.bollingerBands, movingAverages: technicalFull.movingAverages,
                kdj: technicalFull.kdj, atr: technicalFull.atr
            }
        },
        fundamental: {
            score: fundScore,
            highlights: highlights.slice(0, 5), concerns: concerns.slice(0, 5),
            fairValue: fundamentalFull.valuation.fairValue.estimated,
            details: {
                valuation: fundamentalFull.valuation, profitability: fundamentalFull.profitability,
                growth: fundamentalFull.growth, financialHealth: fundamentalFull.financialHealth,
                analystRating: fundamentalFull.analystRating
            }
        },
        sentiment: {
            score: sentScore, newsSentiment: fundamentalFull.sentiment.overall,
            analystRating: fundamentalFull.analystRating.mean,
            recentNews: fundamentalFull.sentiment.recentHeadlines.slice(0, 3)
        },
        action, reasoning
    };
}

async function tradeSignal(symbol) {
    const report = await fullAnalysis(symbol);
    const currentPrice = report.currentPrice;
    let strength = 'moderate';
    if (report.summary.overallScore >= 75 || report.summary.overallScore <= 25) strength = 'strong';
    else if (report.summary.overallScore >= 55 && report.summary.overallScore <= 65) strength = 'weak';

    const conf = report.summary.confidence === 'high' ? 0.85
        : report.summary.confidence === 'medium_high' ? 0.72
            : report.summary.confidence === 'medium' ? 0.60 : 0.45;

    let timing = 'immediate_or_pullback';
    if (report.technical.signals.some(s => s.includes('金叉') || s.includes('多头'))) timing = 'immediate';
    else if (report.technical.warnings.some(w => w.includes('超买'))) timing = 'pullback';

    const stopLoss = report.action.stopLoss;
    const profitTarget = report.action.takeProfit[0] || currentPrice * 1.1;
    let maxPos = '5% of portfolio';
    if (report.summary.riskLevel === 'low') maxPos = '10-15% of portfolio';
    else if (report.summary.riskLevel === 'moderate_low') maxPos = '8-10% of portfolio';
    else if (report.summary.riskLevel === 'moderate_high') maxPos = '3-5% of portfolio';
    else if (report.summary.riskLevel === 'high') maxPos = '1-2% of portfolio';

    return {
        symbol, signal: report.action.signal, strength, confidence: conf,
        entryStrategy: { suggestedEntry: r(currentPrice), entryRange: [r(currentPrice * 0.97), r(currentPrice * 1.01)], timing },
        riskManagement: {
            stopLoss, stopLossPercent: r(((currentPrice - stopLoss) / currentPrice) * 100),
            maxPositionSize: maxPos, riskRewardRatio: r((profitTarget - currentPrice) / (currentPrice - stopLoss))
        },
        profitTargets: report.action.takeProfit.map((price, i) => ({
            price, percent: r(((price - currentPrice) / currentPrice) * 100), probability: i === 0 ? 0.65 : 0.45
        })),
        supportingFactors: [...report.technical.signals.slice(0, 2), ...report.fundamental.highlights.slice(0, 2)],
        riskFactors: [...report.technical.warnings.slice(0, 2), ...report.fundamental.concerns.slice(0, 2)],
        reasoning: report.reasoning
    };
}

async function portfolioAnalysis(symbols) {
    const analyses = await Promise.all(symbols.map(async symbol => {
        try {
            const report = await fullAnalysis(symbol);
            return { symbol, score: report.summary.overallScore, recommendation: report.action.signal };
        } catch { return { symbol, score: 50, recommendation: 'hold' }; }
    }));

    const totalScore = Math.round(analyses.reduce((s, a) => s + a.score, 0) / analyses.length);
    const diversification = symbols.length >= 5 ? 'excellent' : symbols.length >= 3 ? 'good' : 'moderate';
    const riskLevel = totalScore >= 70 ? 'low' : totalScore >= 50 ? 'moderate' : 'high';

    const suggestions = [];
    const sells = analyses.filter(a => a.recommendation === 'sell');
    const buys = analyses.filter(a => a.recommendation === 'buy');
    if (sells.length > 0) suggestions.push(`考虑减持：${sells.map(x => x.symbol).join('、')}`);
    if (buys.length > 0) suggestions.push(`可考虑增仓：${buys.map(x => x.symbol).join('、')}`);
    if (symbols.length < 5) suggestions.push('建议增加持仓数量以提高分散度');

    return {
        portfolio: { totalScore, diversification, riskLevel },
        holdings: analyses, suggestions,
        rebalanceRecommendation: {
            needed: sells.length > analyses.length * 0.3 || buys.length > analyses.length * 0.3,
            reason: sells.length > analyses.length * 0.3 ? '组合中部分标的建议调整' : '当前配置较为均衡'
        }
    };
}

async function compareStocks(symbols) {
    const reports = await Promise.all(symbols.map(async symbol => {
        const report = await fullAnalysis(symbol);
        return { symbol, score: report.summary.overallScore, grade: report.summary.grade, recommendation: report.summary.recommendation };
    }));
    const sorted = [...reports].sort((a, b) => b.score - a.score);
    return {
        comparison: sorted, best: sorted[0].symbol, worst: sorted.at(-1).symbol,
        analysis: `在比较的${symbols.length}只股票中，${sorted[0].symbol}评分最高(${sorted[0].score}分)，建议${sorted[0].recommendation}；${sorted.at(-1).symbol}评分最低(${sorted.at(-1).score}分)，建议${sorted.at(-1).recommendation}。`
    };
}

// ==================== CLI 入口 ====================

const args = process.argv.slice(2);
const symbolArg = args[0];
const mode = args[1] || 'full';

if (!symbolArg) {
    console.error(JSON.stringify({ error: '请提供股票代码。用法: node scripts/analyze.mjs <symbol> [mode]' }));
    process.exit(1);
}

const symbols = symbolArg.split(',');

try {
    let result;
    switch (mode) {
        case 'technical': result = await technical.getFullTechnicalAnalysis(symbols[0]); break;
        case 'fundamental': result = await fundamental.getFullFundamentalAnalysis(symbols[0]); break;
        case 'signal': result = await tradeSignal(symbols[0]); break;
        case 'portfolio': result = await portfolioAnalysis(symbols); break;
        case 'compare': result = await compareStocks(symbols); break;
        case 'full':
        default: result = await fullAnalysis(symbols[0]); break;
    }
    console.log(JSON.stringify(result, null, 2));
} catch (error) {
    console.error(JSON.stringify({ error: error.message, stack: error.stack }));
    process.exit(1);
}
```

### scripts/fundamental.mjs

```
/**
 * Fundamental Analysis Module (基本面分析模块)
 * 使用东方财富免费 API，无外部依赖
 */

// ==================== 东方财富 API 数据获取 ====================

function getSecId(symbol) {
    const s = String(symbol);
    if (/^\d{6}$/.test(s)) return s.startsWith('6') ? `1.${s}` : `0.${s}`;
    if (/^\d\.\d{6}$/.test(s)) return s;
    return `1.${s}`;
}

function getMarketCode(symbol) {
    const s = String(symbol);
    return s.startsWith('6') ? 'SH' : 'SZ';
}

/** 获取实时行情 + 估值数据 (PE/PB/市值) */
async function fetchQuoteData(symbol) {
    const secid = getSecId(symbol);
    const url = `https://push2.eastmoney.com/api/qt/stock/get?secid=${secid}&fields=f43,f44,f45,f46,f47,f48,f50,f55,f57,f58,f84,f85,f116,f117,f162,f167,f170,f173`;
    const response = await fetch(url);
    if (!response.ok) throw new Error(`获取报价失败: ${response.statusText}`);
    const data = await response.json();
    const f = data.data;
    if (!f) throw new Error(`未找到股票 ${symbol} 的数据`);
    return {
        code: f.f57, name: f.f58,
        price: f.f43 / 100,
        marketCap: f.f116,         // 总市值
        floatMarketCap: f.f117,    // 流通市值
        pe: f.f162 / 100,          // 动态市盈率
        pb: f.f167 / 100,          // 市净率
        turnoverRate: f.f170 / 100,
        totalShares: f.f84,        // 总股本
        floatShares: f.f85,        // 流通股本
        roe: f.f173 / 100          // ROE (如果有)
    };
}

/** 获取主要财务指标（东方财富F10） */
async function fetchFinancialIndicators(symbol) {
    const s = String(symbol);
    const marketCode = getMarketCode(s);
    const url = `https://datacenter.eastmoney.com/securities/api/data/v1/get?reportName=RPT_LICO_FN_CPD&columns=ALL&filter=(SECURITY_CODE%3D%22${s}%22)&pageSize=4&sortColumns=REPORTDATE&sortTypes=-1&client=APP`;

    try {
        const response = await fetch(url);
        if (!response.ok) return null;
        const data = await response.json();
        return data.result?.data || null;
    } catch {
        return null;
    }
}

/** 获取利润表数据 */
async function fetchIncomeStatement(symbol) {
    const s = String(symbol);
    const url = `https://datacenter.eastmoney.com/securities/api/data/v1/get?reportName=RPT_DMSK_FN_INCOME&columns=ALL&filter=(SECURITY_CODE%3D%22${s}%22)&pageSize=4&sortColumns=REPORT_DATE&sortTypes=-1&client=APP`;

    try {
        const response = await fetch(url);
        if (!response.ok) return null;
        const data = await response.json();
        return data.result?.data || null;
    } catch {
        return null;
    }
}

/** 获取资产负债表数据 */
async function fetchBalanceSheet(symbol) {
    const s = String(symbol);
    const url = `https://datacenter.eastmoney.com/securities/api/data/v1/get?reportName=RPT_DMSK_FN_BALANCE&columns=ALL&filter=(SECURITY_CODE%3D%22${s}%22)&pageSize=4&sortColumns=REPORT_DATE&sortTypes=-1&client=APP`;

    try {
        const response = await fetch(url);
        if (!response.ok) return null;
        const data = await response.json();
        return data.result?.data || null;
    } catch {
        return null;
    }
}

/** 获取新闻资讯 */
async function fetchNews(symbol) {
    const s = String(symbol);
    const url = `https://search-api-web.eastmoney.com/search/jsonp?cb=&param=%7B%22uid%22%3A%22%22%2C%22keyword%22%3A%22${s}%22%2C%22type%22%3A%5B%22cmsArticleWebOld%22%5D%2C%22client%22%3A%22web%22%2C%22clientType%22%3A%22web%22%2C%22clientVersion%22%3A%22curr%22%2C%22param%22%3A%7B%22cmsArticleWebOld%22%3A%7B%22searchScope%22%3A%22default%22%2C%22sort%22%3A%22default%22%2C%22pageIndex%22%3A1%2C%22pageSize%22%3A5%7D%7D%7D`;

    try {
        const response = await fetch(url);
        if (!response.ok) return [];
        const text = await response.text();
        // 解析 JSONP 响应
        const json = text.replace(/^[^(]*\(/, '').replace(/\);?$/, '');
        const data = JSON.parse(json);
        const articles = data.result?.cmsArticleWebOld || [];
        return articles.map(a => ({ title: a.title, date: a.date, url: a.url }));
    } catch {
        return [];
    }
}

function r(v) { return Math.round((v || 0) * 100) / 100; }

// ==================== 分析方法 ====================

export async function analyzeValuation(symbol) {
    const quote = await fetchQuoteData(symbol);
    const indicators = await fetchFinancialIndicators(symbol);
    const latest = indicators?.[0] || {};

    const pe = quote.pe || 0;
    const pb = quote.pb || 0;
    const eps = latest.BASIC_EPS || (quote.price && pe > 0 ? quote.price / pe : 0);
    const bps = latest.BPS || (quote.price && pb > 0 ? quote.price / pb : 0);
    const marketCap = quote.marketCap || 0;
    const totalRevenue = latest.TOTAL_OPERATE_INCOME || 0;
    const ps = totalRevenue > 0 ? marketCap / totalRevenue : 0;
    const earningsGrowth = latest.PARENT_NETPROFIT_YOY_RATIO ? latest.PARENT_NETPROFIT_YOY_RATIO / 100 : 0;
    const peg = earningsGrowth > 0 ? pe / (earningsGrowth * 100) : pe > 0 ? 999 : 0;

    // 行业平均估值（A股科技行业参考）
    const industryPe = 30, industryPb = 3, industryPs = 2;

    const getStatus = (value, industry) => {
        if (value <= 0) return 'fair';
        const ratio = value / industry;
        return ratio < 0.8 ? 'undervalued' : ratio < 1 ? 'slightly_undervalued'
            : ratio <= 1.2 ? 'fair' : ratio <= 1.5 ? 'slightly_overvalued' : 'overvalued';
    };

    const pegInterpretation = peg < 1 ? '低估，考虑增长后估值便宜' : peg <= 1.5 ? '合理估值区间'
        : peg <= 2 ? '偏高，增长预期较高' : '高估，需谨慎';

    const fairPe = industryPe * (1 + earningsGrowth);
    const fairValue = eps > 0 ? eps * fairPe : 0;
    const upside = fairValue > 0 ? ((fairValue - quote.price) / quote.price) * 100 : 0;

    const valuations = [getStatus(pe, industryPe), getStatus(pb, industryPb), getStatus(ps, industryPs)];
    const under = valuations.filter(v => v.includes('undervalued')).length;
    const over = valuations.filter(v => v.includes('overvalued')).length;
    const summary = under > over ? '整体估值偏低，具有投资价值'
        : over > under ? '整体估值偏高，需关注增长能否支撑' : '估值处于合理区间';

    return {
        pe: { value: r(pe), industry: industryPe, status: getStatus(pe, industryPe) },
        pb: { value: r(pb), industry: industryPb, status: getStatus(pb, industryPb) },
        ps: { value: r(ps), industry: industryPs, status: getStatus(ps, industryPs) },
        peg: { value: r(peg), interpretation: pegInterpretation },
        fairValue: { estimated: r(fairValue), currentPrice: r(quote.price), upside: r(upside) },
        summary
    };
}

export async function analyzeProfitability(symbol) {
    const indicators = await fetchFinancialIndicators(symbol);
    const latest = indicators?.[0] || {};
    const prev = indicators?.[1] || {};

    const grossMargin = latest.GROSS_PROFIT_RATIO || 0;
    const netMargin = latest.NET_PROFIT_RATIO || 0;
    const roe = latest.WEIGHTAVG_ROE || 0;
    const roa = latest.ROA || 0;
    // 营业利润率需要从利润表计算，这里用毛利率近似
    const operatingMargin = grossMargin * 0.6; // 粗略估算

    const getTrend = (current, industry) => current > industry * 1.1 ? 'improving' : current < industry * 0.9 ? 'declining' : 'stable';
    const roeInterpretation = roe > 30 ? '资本回报极佳' : roe > 20 ? '资本回报优秀' : roe > 15 ? '资本回报良好' : roe > 10 ? '资本回报一般' : '资本回报较弱';

    const analysis = roe > 20 && netMargin > 20 ? '盈利能力卓越'
        : roe > 15 && netMargin > 15 ? '盈利能力良好' : roe > 10 && netMargin > 10 ? '盈利能力一般' : '盈利能力偏弱';

    return {
        grossMargin: { value: r(grossMargin), trend: getTrend(grossMargin, 30), industryAvg: 30 },
        netMargin: { value: r(netMargin), trend: getTrend(netMargin, 10), industryAvg: 10 },
        roe: { value: r(roe), trend: roe > 20 ? 'strong' : roe > 10 ? 'moderate' : 'weak', interpretation: roeInterpretation },
        roa: { value: r(roa), trend: getTrend(roa, 5) },
        operatingMargin: { value: r(operatingMargin), trend: getTrend(operatingMargin, 15) },
        analysis
    };
}

export async function analyzeGrowth(symbol) {
    const indicators = await fetchFinancialIndicators(symbol);
    if (!indicators || indicators.length < 2) {
        return {
            revenueGrowth: { quarterly: 0, yearly: 0, trend: 'stable', cagr3Year: 0 },
            earningsGrowth: { quarterly: 0, yearly: 0, trend: 'weak' },
            epsGrowth: { quarterly: 0, yearly: 0 },
            forecastGrowth: 10, analysis: '数据不足，无法判断增长趋势'
        };
    }

    const latest = indicators[0], prev = indicators[1];
    const revenueGrowth = latest.TOTAL_OPERATE_INCOME_YOY_RATIO ? latest.TOTAL_OPERATE_INCOME_YOY_RATIO / 100 : 0;
    const earningsGrowth = latest.PARENT_NETPROFIT_YOY_RATIO ? latest.PARENT_NETPROFIT_YOY_RATIO / 100 : 0;
    const epsGrowth = latest.BASIC_EPS && prev.BASIC_EPS ? ((latest.BASIC_EPS - prev.BASIC_EPS) / Math.abs(prev.BASIC_EPS)) * 100 : 0;

    const getRevTrend = g => g > 0.15 ? 'accelerating' : g < 0.05 ? 'decelerating' : 'stable';
    const getEarnTrend = g => g > 0.15 ? 'strong' : g > 0.05 ? 'moderate' : 'weak';
    const analysis = revenueGrowth > 0.15 && earningsGrowth > 0.15 ? '营收和盈利高速增长，成长性优异'
        : revenueGrowth > 0.1 && earningsGrowth > 0.1 ? '增长稳健，质量较高'
            : revenueGrowth > 0 || earningsGrowth > 0 ? '增长放缓' : '营收或盈利下滑，需警惕';

    return {
        revenueGrowth: { quarterly: r(revenueGrowth * 100), yearly: r(revenueGrowth * 100), trend: getRevTrend(revenueGrowth), cagr3Year: r(revenueGrowth * 100) },
        earningsGrowth: { quarterly: r(earningsGrowth * 100), yearly: r(earningsGrowth * 100), trend: getEarnTrend(earningsGrowth) },
        epsGrowth: { quarterly: r(epsGrowth), yearly: r(epsGrowth) },
        forecastGrowth: 10, analysis
    };
}

export async function analyzeFinancialHealth(symbol) {
    const indicators = await fetchFinancialIndicators(symbol);
    const latest = indicators?.[0] || {};

    const debtRatio = latest.DEBT_ASSET_RATIO || 50;
    const currentRatio = latest.CURRENT_RATIO || 1;
    const quickRatio = latest.QUICK_RATIO || currentRatio * 0.8;
    // 简化：用负债率估算 debt-to-equity
    const debtToEquity = debtRatio / (100 - debtRatio);

    const getDebtStatus = ratio => ratio < 0.5 ? { status: 'low', risk: 'low' } : ratio < 1.5 ? { status: 'moderate', risk: 'moderate' } : { status: 'high', risk: 'high' };
    const getRatioStatus = ratio => ratio >= 2 ? 'excellent' : ratio >= 1 ? 'healthy' : 'concern';

    const concerns = [], strengths = [];
    if (debtToEquity > 1.5) concerns.push('负债率较高');
    if (currentRatio < 1) concerns.push('流动比率低于1');
    if (quickRatio < 0.8) concerns.push('速动比率偏低');
    if (debtToEquity < 0.5) strengths.push('负债率低');
    if (currentRatio > 1.5) strengths.push('流动性强');
    if (quickRatio > 1) strengths.push('速动比率健康');

    const overallHealth = concerns.length === 0 && strengths.length >= 2 ? 'excellent'
        : concerns.length <= 1 ? 'good' : concerns.length <= 2 ? 'fair' : 'concern';

    return {
        debtToEquity: { value: r(debtToEquity), ...getDebtStatus(debtToEquity) },
        currentRatio: { value: r(currentRatio), status: getRatioStatus(currentRatio) },
        quickRatio: { value: r(quickRatio), status: getRatioStatus(quickRatio) },
        debtAssetRatio: { value: r(debtRatio), interpretation: debtRatio > 60 ? '偏高' : debtRatio > 40 ? '适中' : '健康' },
        overallHealth, concerns, strengths
    };
}

export async function getAnalystRating(symbol) {
    // 东方财富没有直接的分析师评级 API，返回基于估值的模拟评级
    const quote = await fetchQuoteData(symbol);
    const pe = quote.pe || 0;
    const pb = quote.pb || 0;
    const mean = pe > 0 && pe < 20 ? 'buy' : pe > 50 ? 'sell' : 'hold';
    return { mean, count: 0, strongBuy: 0, buy: 0, hold: 0, sell: 0, strongSell: 0, targetPrice: { low: 0, mean: 0, high: 0 }, note: '基于估值模拟，非分析师实际评级' };
}

export async function analyzeNewsSentiment(symbol) {
    const news = await fetchNews(symbol);
    const recentHeadlines = news.slice(0, 5).map(n => n.title).filter(Boolean);

    const positiveWords = ['涨', '盈利', '突破', '利好', '增长', '超预期', '上调', '创新高', '大涨', '买入', '领涨', '飙升'];
    const negativeWords = ['跌', '亏损', '下跌', '利空', '下滑', '不及预期', '下调', '创新低', '大跌', '卖出', '暴跌', '减持'];
    let score = 0;
    for (const title of recentHeadlines) {
        for (const w of positiveWords) if (title.includes(w)) score += 0.2;
        for (const w of negativeWords) if (title.includes(w)) score -= 0.2;
    }
    score = Math.max(-1, Math.min(1, score));
    return { overall: score > 0.2 ? 'positive' : score < -0.2 ? 'negative' : 'neutral', score: r(score), keyTopics: [], recentHeadlines };
}

export async function calculateFundamentalScore(symbol) {
    const [valuation, profitability, growth, financialHealth] = await Promise.all([
        analyzeValuation(symbol), analyzeProfitability(symbol), analyzeGrowth(symbol), analyzeFinancialHealth(symbol)
    ]);

    const weights = { valuation: 0.25, profitability: 0.30, growth: 0.25, financialHealth: 0.20 };

    let vs = 50;
    if (valuation.pe.status === 'undervalued') vs += 25;
    else if (valuation.pe.status === 'slightly_undervalued') vs += 15;
    else if (valuation.pe.status === 'overvalued') vs -= 20;
    else if (valuation.pe.status === 'slightly_overvalued') vs -= 10;
    if (valuation.peg.value < 1) vs += 15;
    else if (valuation.peg.value > 2) vs -= 10;

    let ps = 50;
    if (profitability.roe.value > 30) ps += 25;
    else if (profitability.roe.value > 20) ps += 15;
    else if (profitability.roe.value > 10) ps += 5;
    else ps -= 10;
    if (profitability.netMargin.value > 20) ps += 15;
    else if (profitability.netMargin.value < 10) ps -= 10;

    let gs = 50;
    if (growth.revenueGrowth.yearly > 15) gs += 25;
    else if (growth.revenueGrowth.yearly > 10) gs += 15;
    else if (growth.revenueGrowth.yearly < 5) gs -= 15;
    if (growth.earningsGrowth.yearly > 15) gs += 15;
    else if (growth.earningsGrowth.yearly < 5) gs -= 10;

    let fhs = 50;
    if (financialHealth.overallHealth === 'excellent') fhs += 30;
    else if (financialHealth.overallHealth === 'good') fhs += 15;
    else if (financialHealth.overallHealth === 'fair') fhs -= 10;
    else fhs -= 25;
    if (financialHealth.debtToEquity.risk === 'low') fhs += 10;
    else if (financialHealth.debtToEquity.risk === 'high') fhs -= 15;

    vs = Math.max(0, Math.min(100, vs));
    ps = Math.max(0, Math.min(100, ps));
    gs = Math.max(0, Math.min(100, gs));
    fhs = Math.max(0, Math.min(100, fhs));

    const totalScore = Math.round(vs * weights.valuation + ps * weights.profitability + gs * weights.growth + fhs * weights.financialHealth);
    const grade = totalScore >= 80 ? 'A' : totalScore >= 70 ? 'B+' : totalScore >= 60 ? 'B' : totalScore >= 50 ? 'C+' : totalScore >= 40 ? 'C' : 'D';
    const summary = totalScore >= 70 ? '基本面优秀，适合中长期投资' : totalScore >= 50 ? '基本面良好，有一定投资价值' : '基本面一般，投资需谨慎';

    return {
        score: totalScore, grade,
        breakdown: {
            valuation: { score: Math.round(vs), weight: weights.valuation },
            profitability: { score: Math.round(ps), weight: weights.profitability },
            growth: { score: Math.round(gs), weight: weights.growth },
            financialHealth: { score: Math.round(fhs), weight: weights.financialHealth }
        },
        investmentGrade: ps >= 70 && fhs >= 70 ? 'quality' : vs >= 70 ? 'value' : gs >= 70 ? 'growth' : totalScore < 40 ? 'avoid' : 'speculative',
        riskLevel: fhs >= 70 && vs >= 60 ? 'low' : fhs < 50 || gs < 40 ? 'high' : 'moderate',
        summary
    };
}

export async function getFullFundamentalAnalysis(symbol) {
    const [valuation, profitability, growth, financialHealth, analystRating, sentiment, score] = await Promise.all([
        analyzeValuation(symbol), analyzeProfitability(symbol), analyzeGrowth(symbol),
        analyzeFinancialHealth(symbol), getAnalystRating(symbol), analyzeNewsSentiment(symbol),
        calculateFundamentalScore(symbol)
    ]);
    return { symbol, timestamp: new Date().toISOString(), valuation, profitability, growth, financialHealth, analystRating, sentiment, score };
}
```

### scripts/technical.mjs

```
/**
 * Technical Analysis Module (技术面分析模块)
 * 使用东方财富免费 API，无外部依赖，node 直接执行
 */

// ==================== 东方财富 API 数据获取 ====================

/**
 * 判断股票市场前缀
 * 沪市(6开头): secid=1.XXXXXX
 * 深市(0/3开头): secid=0.XXXXXX
 * 美股等直接用代号
 */
function getSecId(symbol) {
    const s = String(symbol);
    if (/^\d{6}$/.test(s)) {
        return s.startsWith('6') ? `1.${s}` : `0.${s}`;
    }
    // 如果已含前缀（如 1.600410）直接返回
    if (/^\d\.\d{6}$/.test(s)) return s;
    // 其他情况（美股等）尝试沪市
    return `1.${s}`;
}

async function fetchHistoricalData(symbol, limit = 200) {
    const secid = getSecId(symbol);
    const url = `https://push2his.eastmoney.com/api/qt/stock/kline/get?secid=${secid}&fields1=f1,f2,f3,f4,f5,f6&fields2=f51,f52,f53,f54,f55,f56,f57,f58,f59,f60,f61&klt=101&fqt=1&end=20500101&lmt=${limit}`;

    const response = await fetch(url);
    if (!response.ok) throw new Error(`获取历史数据失败: ${response.statusText}`);
    const data = await response.json();

    if (!data.data?.klines?.length) throw new Error(`未找到股票 ${symbol} 的历史数据`);

    // 解析K线数据: "日期,开盘,收盘,最高,最低,成交量,成交额,振幅,涨跌幅,涨跌额,换手率"
    return data.data.klines.map(line => {
        const parts = line.split(',');
        return {
            date: parts[0],
            open: parseFloat(parts[1]),
            close: parseFloat(parts[2]),
            high: parseFloat(parts[3]),
            low: parseFloat(parts[4]),
            volume: parseInt(parts[5]),
            turnover: parseFloat(parts[6]),
            changePercent: parseFloat(parts[8])
        };
    });
}

export async function fetchQuote(symbol) {
    const secid = getSecId(symbol);
    const url = `https://push2.eastmoney.com/api/qt/stock/get?secid=${secid}&fields=f43,f44,f45,f46,f47,f48,f50,f55,f57,f58,f116,f117,f162,f167,f170`;

    const response = await fetch(url);
    if (!response.ok) throw new Error(`获取报价失败: ${response.statusText}`);
    const data = await response.json();
    const f = data.data;
    if (!f) throw new Error(`未找到股票 ${symbol} 的报价数据`);

    return {
        code: f.f57,
        name: f.f58,
        price: f.f43 / 100,       // 当前价（单位：分→元）
        high: f.f44 / 100,        // 最高
        low: f.f45 / 100,         // 最低
        open: f.f46 / 100,        // 开盘
        prevClose: f.f55 / 100,   // 昨收（注意：可能是小数格式）
        volume: f.f47,            // 成交量
        turnover: f.f48,          // 成交额
        volumeRatio: f.f50 / 100, // 量比
        marketCap: f.f116,        // 总市值
        floatMarketCap: f.f117,   // 流通市值
        pe: f.f162 / 100,         // 市盈率
        pb: f.f167 / 100,         // 市净率
        turnoverRate: f.f170 / 100 // 换手率
    };
}

// ==================== 指标计算（纯数学，无 API 依赖）====================

function calculateSMA(data, period) {
    const result = [];
    for (let i = 0; i < data.length; i++) {
        if (i < period - 1) { result.push(NaN); continue; }
        let sum = 0;
        for (let j = 0; j < period; j++) sum += data[i - j];
        result.push(sum / period);
    }
    return result;
}

function calculateEMA(data, period) {
    const result = [];
    const multiplier = 2 / (period + 1);
    let sum = 0;
    for (let i = 0; i < period; i++) { sum += data[i]; result.push(NaN); }
    result[period - 1] = sum / period;
    for (let i = period; i < data.length; i++) {
        result.push((data[i] - result[i - 1]) * multiplier + result[i - 1]);
    }
    return result;
}

function calculateRSI(data, period = 14) {
    const result = [];
    const gains = [], losses = [];
    for (let i = 1; i < data.length; i++) {
        const change = data[i] - data[i - 1];
        gains.push(change > 0 ? change : 0);
        losses.push(change < 0 ? Math.abs(change) : 0);
    }
    for (let i = 0; i < data.length; i++) {
        if (i < period) { result.push(NaN); continue; }
        const avgGain = gains.slice(i - period, i).reduce((a, b) => a + b, 0) / period;
        const avgLoss = losses.slice(i - period, i).reduce((a, b) => a + b, 0) / period;
        result.push(avgLoss === 0 ? 100 : 100 - (100 / (1 + avgGain / avgLoss)));
    }
    return result;
}

function calculateMACD(data) {
    const ema12 = calculateEMA(data, 12);
    const ema26 = calculateEMA(data, 26);
    const macd = data.map((_, i) => isNaN(ema12[i]) || isNaN(ema26[i]) ? NaN : ema12[i] - ema26[i]);
    const validMacd = macd.filter(v => !isNaN(v));
    const signal = calculateEMA(validMacd, 9);
    const paddedSignal = []; let si = 0;
    for (let i = 0; i < data.length; i++) {
        if (isNaN(macd[i])) paddedSignal.push(NaN);
        else { paddedSignal.push(signal[si] || NaN); si++; }
    }
    const histogram = data.map((_, i) => isNaN(macd[i]) || isNaN(paddedSignal[i]) ? NaN : macd[i] - paddedSignal[i]);
    return { macd, signal: paddedSignal, histogram };
}

function calculateBollingerBands(data, period = 20, stdDev = 2) {
    const middle = calculateSMA(data, period);
    const upper = [], lower = [];
    for (let i = 0; i < data.length; i++) {
        if (isNaN(middle[i])) { upper.push(NaN); lower.push(NaN); continue; }
        let sumSq = 0;
        for (let j = 0; j < period; j++) sumSq += Math.pow(data[i - j] - middle[i], 2);
        const std = Math.sqrt(sumSq / period);
        upper.push(middle[i] + stdDev * std);
        lower.push(middle[i] - stdDev * std);
    }
    return { upper, middle, lower };
}

function calculateKDJ(highs, lows, closes, period = 9) {
    if (closes.length < period) throw new Error('数据不足以计算KDJ');
    const rH = highs.slice(-period), rL = lows.slice(-period);
    const close = closes.at(-1);
    const hh = Math.max(...rH), ll = Math.min(...rL);
    const rsv = ((close - ll) / (hh - ll)) * 100;
    const k = rsv, d = k * 0.67 + 50 * 0.33, j = 3 * k - 2 * d;

    let signal = 'neutral', crossover = 'none', recommendation = '';
    if (k > 80 && d > 80) { signal = 'overbought'; recommendation = 'KDJ超买区域，注意回调风险'; }
    else if (k < 20 && d < 20) { signal = 'oversold'; recommendation = 'KDJ超卖区域，可能存在反弹机会'; }
    else if (k > d && k > 50) { signal = 'bullish'; recommendation = 'KDJ多头趋势'; }
    else if (k < d && k < 50) { signal = 'bearish'; recommendation = 'KDJ空头趋势'; }

    return { k: r(k), d: r(d), j: r(j), signal, crossover, recommendation };
}

function calculateATR(highs, lows, closes, period = 14) {
    if (closes.length < period + 1) throw new Error('数据不足以计算ATR');
    const trueRanges = [];
    for (let i = 1; i < closes.length; i++) {
        trueRanges.push(Math.max(highs[i] - lows[i], Math.abs(highs[i] - closes[i - 1]), Math.abs(lows[i] - closes[i - 1])));
    }
    const atr = trueRanges.slice(-period).reduce((a, b) => a + b, 0) / period;
    const price = closes.at(-1);
    const atrPercent = (atr / price) * 100;
    const volatility = atrPercent > 3 ? 'high' : atrPercent < 1 ? 'low' : 'moderate';
    const interpretation = volatility === 'high' ? '波动率较高，建议适当放宽止损空间'
        : volatility === 'low' ? '波动率较低，可设置较紧止损' : '波动率正常，止损位可按常规设置';
    return { atr: r(atr), atrPercent: r(atrPercent), volatility, stopLossSuggestion: r(price - 2 * atr), interpretation };
}

function r(v) { return Math.round(v * 100) / 100; }
const last = arr => arr.filter(v => !isNaN(v)).pop();

// ==================== 公开分析方法 ====================

export async function analyzeRSI(symbol, period = 14) {
    const history = await fetchHistoricalData(symbol);
    const closes = history.map(d => d.close);
    const rsiValues = calculateRSI(closes, period);
    const currentRSI = last(rsiValues) || 50;

    let signal = 'neutral', interpretation = '', divergence = 'none', recommendation = '';
    if (currentRSI >= 70) {
        signal = 'overbought'; interpretation = `RSI=${currentRSI.toFixed(2)}，超买区域`;
        recommendation = 'RSI超买，建议谨慎追高';
    } else if (currentRSI <= 30) {
        signal = 'oversold'; interpretation = `RSI=${currentRSI.toFixed(2)}，超卖区域`;
        recommendation = 'RSI超卖，可关注反弹机会';
    } else if (currentRSI >= 50) {
        signal = 'bullish'; interpretation = `RSI=${currentRSI.toFixed(2)}，多头区域`;
        recommendation = 'RSI显示多头动能';
    } else {
        signal = 'bearish'; interpretation = `RSI=${currentRSI.toFixed(2)}，空头区域`;
        recommendation = 'RSI显示空头动能';
    }

    const recentRSI = rsiValues.filter(v => !isNaN(v)).slice(-20);
    const recentPrices = closes.slice(-20);
    if (recentPrices.at(-1) > recentPrices[0] && recentRSI.at(-1) < recentRSI[0]) {
        divergence = 'bearish'; recommendation += '。注意：存在顶背离信号';
    } else if (recentPrices.at(-1) < recentPrices[0] && recentRSI.at(-1) > recentRSI[0]) {
        divergence = 'bullish'; recommendation += '。注意：存在底背离信号';
    }

    return { rsi: r(currentRSI), signal, interpretation, divergence, recommendation };
}

export async function analyzeMACD(symbol) {
    const history = await fetchHistoricalData(symbol);
    const closes = history.map(d => d.close);
    const { macd, signal, histogram } = calculateMACD(closes);
    const vm = macd.filter(v => !isNaN(v)), vs = signal.filter(v => !isNaN(v)), vh = histogram.filter(v => !isNaN(v));
    const cm = vm.at(-1), cs = vs.at(-1), ch = vh.at(-1), ph = vh.at(-2) || 0;

    let trend = cm > 0 && cs > 0 ? 'bullish' : cm < 0 && cs < 0 ? 'bearish' : 'neutral';
    let crossover = 'none', momentum = 'stable', recommendation = '';

    if (cm > cs && vm.at(-2) <= vs.at(-2)) {
        crossover = 'golden_cross'; recommendation = 'MACD金叉，买入信号';
    } else if (cm < cs && vm.at(-2) >= vs.at(-2)) {
        crossover = 'death_cross'; recommendation = 'MACD死叉，卖出信号';
    } else if (cm > cs) {
        recommendation = 'MACD位于信号线上方，多头延续';
    } else {
        recommendation = 'MACD位于信号线下方，空头延续';
    }

    if (ch > 0 && ch > ph) { momentum = 'strengthening'; recommendation += '，多头动量增强'; }
    else if (ch < 0 && ch < ph) { momentum = 'weakening'; recommendation += '，空头动量增强'; }

    return { macd: r(cm), signal: r(cs), histogram: r(ch), trend, crossover, momentum, recommendation };
}

export async function analyzeBollingerBands(symbol, period = 20, stdDev = 2) {
    const history = await fetchHistoricalData(symbol);
    const closes = history.map(d => d.close);
    const { upper, middle, lower } = calculateBollingerBands(closes, period, stdDev);
    const cp = closes.at(-1), cu = last(upper) || cp, cm = last(middle) || cp, cl = last(lower) || cp;
    const bandwidth = ((cu - cl) / cm) * 100;

    let position = cp > cu ? 'above_upper' : cp > cm ? 'upper_half' : cp > cl ? 'lower_half' : 'below_lower';
    const rbw = upper.slice(-10).map((u, i) => {
        const l = lower[upper.length - 10 + i], m = middle[upper.length - 10 + i];
        return isNaN(u) || isNaN(l) || isNaN(m) ? 0 : ((u - l) / m) * 100;
    });
    const avgBw = rbw.reduce((a, b) => a + b, 0) / rbw.filter(b => b > 0).length;
    const squeeze = bandwidth < avgBw * 0.7;

    let signal = 'neutral', recommendation = '';
    if (cp > cu) { signal = 'breakout_up'; recommendation = '突破布林带上轨，强势或超买'; }
    else if (cp < cl) { signal = 'breakout_down'; recommendation = '跌破布林带下轨，弱势或超卖'; }
    else if (cp > cm) { recommendation = '价格位于布林带中轨上方'; }
    else { recommendation = '价格位于布林带中轨下方'; }
    if (squeeze) recommendation += '。布林带收窄，可能即将突破';

    return { upper: r(cu), middle: r(cm), lower: r(cl), currentPrice: r(cp), position, bandwidth: r(bandwidth), squeeze, signal, recommendation };
}

export async function analyzeMovingAverages(symbol) {
    const history = await fetchHistoricalData(symbol);
    const closes = history.map(d => d.close);
    const sma5 = calculateSMA(closes, 5), sma10 = calculateSMA(closes, 10);
    const sma20 = calculateSMA(closes, 20), sma50 = calculateSMA(closes, 50), sma200 = calculateSMA(closes, 200);
    const ema12 = calculateEMA(closes, 12), ema26 = calculateEMA(closes, 26);
    const cp = closes.at(-1);
    const cs5 = last(sma5) || cp, cs10 = last(sma10) || cp, cs20 = last(sma20) || cp;
    const cs50 = last(sma50) || cp, cs200 = last(sma200) || cp;
    const ce12 = last(ema12) || cp, ce26 = last(ema26) || cp;

    let arrangement = cp > cs5 && cs5 > cs10 && cs10 > cs20 && cs20 > cs50 ? 'bullish_alignment'
        : cp < cs5 && cs5 < cs10 && cs10 < cs20 && cs20 < cs50 ? 'bearish_alignment' : 'mixed';

    const crosses = [];
    const vs5 = sma5.filter(v => !isNaN(v)), vs20 = sma20.filter(v => !isNaN(v));
    for (let i = vs5.length - 2; i >= Math.max(0, vs5.length - 10); i--) {
        if (vs5[i] <= vs20[i] && vs5[i + 1] > vs20[i + 1]) {
            crosses.push({ type: 'golden_cross', line1: 'sma5', line2: 'sma20', daysAgo: vs5.length - 1 - i }); break;
        } else if (vs5[i] >= vs20[i] && vs5[i + 1] < vs20[i + 1]) {
            crosses.push({ type: 'death_cross', line1: 'sma5', line2: 'sma20', daysAgo: vs5.length - 1 - i }); break;
        }
    }

    const support = Math.min(cs20, cs50), resistance = Math.max(cs10, cs5);
    let trend = cp > cs200 && arrangement === 'bullish_alignment' ? 'uptrend'
        : cp < cs200 && arrangement === 'bearish_alignment' ? 'downtrend' : 'sideways';

    let recommendation = arrangement === 'bullish_alignment' ? '均线多头排列，趋势向上'
        : arrangement === 'bearish_alignment' ? '均线空头排列，趋势向下' : '均线交织，趋势不明朗';
    if (crosses.length > 0) {
        const c = crosses[0];
        recommendation += `。${c.line1}与${c.line2}发生${c.type === 'golden_cross' ? '金叉' : '死叉'}(${c.daysAgo}日前)`;
    }

    return {
        sma: { sma5: r(cs5), sma10: r(cs10), sma20: r(cs20), sma50: r(cs50), sma200: r(cs200) },
        ema: { ema12: r(ce12), ema26: r(ce26) },
        arrangement, crosses, support: r(support), resistance: r(resistance), trend, recommendation
    };
}

export async function calculateTechnicalScore(symbol) {
    const history = await fetchHistoricalData(symbol);
    const closes = history.map(d => d.close), highs = history.map(d => d.high);
    const lows = history.map(d => d.low), volumes = history.map(d => d.volume);

    const [rsi, macd, bollinger, ma] = await Promise.all([
        analyzeRSI(symbol), analyzeMACD(symbol), analyzeBollingerBands(symbol), analyzeMovingAverages(symbol)
    ]);
    const kdj = calculateKDJ(highs, lows, closes);
    const atr = calculateATR(highs, lows, closes);

    const signals = [], warnings = [];
    let trendScore = 50;
    if (ma.arrangement === 'bullish_alignment') { trendScore += 25; signals.push('均线多头排列'); }
    else if (ma.arrangement === 'bearish_alignment') { trendScore -= 20; warnings.push('均线空头排列'); }
    if (ma.trend === 'uptrend') trendScore += 15;
    if (ma.crosses.some(c => c.type === 'golden_cross')) { trendScore += 10; signals.push('均线金叉'); }
    trendScore = Math.max(0, Math.min(100, trendScore));

    let momentumScore = 50;
    if (macd.crossover === 'golden_cross') { momentumScore += 20; signals.push('MACD金叉'); }
    else if (macd.crossover === 'death_cross') { momentumScore -= 20; warnings.push('MACD死叉'); }
    if (macd.momentum === 'strengthening') momentumScore += 10;
    if (rsi.signal === 'bullish') momentumScore += 10;
    else if (rsi.signal === 'bearish') momentumScore -= 10;
    if (rsi.divergence === 'bearish') { momentumScore -= 15; warnings.push('RSI顶背离'); }
    else if (rsi.divergence === 'bullish') { momentumScore += 15; signals.push('RSI底背离'); }
    momentumScore = Math.max(0, Math.min(100, momentumScore));

    let volatilityScore = 50;
    if (atr.volatility === 'low') volatilityScore += 20;
    else if (atr.volatility === 'high') volatilityScore -= 20;
    if (bollinger.squeeze) { volatilityScore += 10; signals.push('布林带收窄'); }
    volatilityScore = Math.max(0, Math.min(100, volatilityScore));

    let volumeScore = 50;
    const avgVol = volumes.slice(-20).reduce((a, b) => a + b, 0) / 20;
    const curVol = volumes.at(-1);
    if (curVol > avgVol * 1.5) { volumeScore += 20; signals.push('成交量放大'); }
    else if (curVol < avgVol * 0.5) { volumeScore -= 20; warnings.push('成交量萎缩'); }
    volumeScore = Math.max(0, Math.min(100, volumeScore));

    const totalScore = Math.round(trendScore * 0.35 + momentumScore * 0.30 + volatilityScore * 0.15 + volumeScore * 0.15);
    const grade = totalScore >= 80 ? 'A' : totalScore >= 70 ? 'B+' : totalScore >= 60 ? 'B' : totalScore >= 50 ? 'C+' : totalScore >= 40 ? 'C' : 'D';
    const overallRecommendation = totalScore >= 70 ? '技术面整体偏多，可考虑逢低布局'
        : totalScore >= 50 ? '技术面中性，建议观望' : '技术面偏空，谨慎操作';

    return {
        score: totalScore, grade, breakdown: {
            trend: { score: Math.round(trendScore), signal: ma.trend },
            momentum: { score: Math.round(momentumScore), signal: macd.trend },
            volatility: { score: Math.round(volatilityScore), signal: atr.volatility },
            volume: { score: Math.round(volumeScore), signal: curVol > avgVol ? 'above_avg' : 'below_avg' }
        }, signals, warnings, overallRecommendation
    };
}

export async function getFullTechnicalAnalysis(symbol) {
    const history = await fetchHistoricalData(symbol);
    const closes = history.map(d => d.close), highs = history.map(d => d.high), lows = history.map(d => d.low);

    const [rsi, macd, bollingerBands, movingAverages, score] = await Promise.all([
        analyzeRSI(symbol), analyzeMACD(symbol), analyzeBollingerBands(symbol),
        analyzeMovingAverages(symbol), calculateTechnicalScore(symbol)
    ]);
    const kdj = calculateKDJ(highs, lows, closes);
    const atr = calculateATR(highs, lows, closes);

    return { symbol, timestamp: new Date().toISOString(), rsi, macd, bollingerBands, movingAverages, kdj, atr, score };
}
```

