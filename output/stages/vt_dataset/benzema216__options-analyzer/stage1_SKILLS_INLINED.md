---
name: options-analyzer
description: |
  📊 专业期权策略分析器 — 期权链、Greeks、IV分析、策略推荐一站式解决！
  使用 yfinance 获取实时期权数据，Black-Scholes 计算 Greeks。
  触发条件: 用户询问期权链、Greeks计算、IV分析、期权策略分析、策略推荐、
  Iron Condor/Butterfly/Straddle/Strangle/Spread等策略、"分析期权"、
  "推荐期权策略"、"看涨/看跌期权"、Delta/Gamma/Theta/Vega计算、隐含波动率。
---

# 📊 Options Analyzer — 专业期权策略分析器

> 让期权交易变得简单！从数据获取到策略推荐，一站式搞定。

## ✨ 核心能力

| 功能 | 脚本 | 说明 |
|------|------|------|
| 期权链 | `options_chain.py` | 获取实时数据，筛选到期日/行权价 |
| Greeks | `greeks_calc.py` | Delta/Gamma/Theta/Vega/Rho 计算 |
| IV分析 | `iv_analysis.py` | IV Rank/Percentile, HV vs IV |
| 策略分析 | `strategy_analyzer.py` | 15+种策略盈亏、Breakeven |
| 策略推荐 | `strategy_recommend.py` | 基于观点+IV环境智能推荐 |

## 🚀 快速开始

```bash
pip install yfinance mibian pandas numpy  # 安装依赖
```

### 期权链

```bash
python scripts/options_chain.py AAPL
python scripts/options_chain.py AAPL --expiry 2024-03-15
python scripts/options_chain.py SPY --strike-range 5  # ATM ±5%
python scripts/options_chain.py AAPL --format json
```

### Greeks 计算

```bash
# 手动参数 (iv/rate 用百分比)
python scripts/greeks_calc.py --spot 180 --strike 185 --dte 30 --rate 5 --iv 25 --type call

# 从实时数据
python scripts/greeks_calc.py --symbol AAPL --strike 185 --expiry 2024-03-15 --type call
```

### IV 分析

```bash
python scripts/iv_analysis.py AAPL
# 输出: ATM IV, IV Rank, IV Percentile, HV(20/60), IV-HV Premium
```

### 策略分析

```bash
# Iron Condor
python scripts/strategy_analyzer.py --strategy iron_condor --spot 180 \
  --legs "175p@2.5,180p@4.0,185c@3.5,190c@1.5" --dte 30

# Bull Call Spread  
python scripts/strategy_analyzer.py --strategy bull_call_spread --spot 180 \
  --legs "180c@5.0,190c@2.0" --dte 30
```

### 策略推荐

```bash
python scripts/strategy_recommend.py AAPL --outlook bullish --risk moderate
python scripts/strategy_recommend.py SPY --outlook neutral --risk conservative
```

## 📚 参考文档

- [strategies.md](references/strategies.md) — 15种策略详解- [greeks_guide.md](references/greeks_guide.md) — Greeks 完全指南

---

## ☕ 支持作者

如果这个工具帮到了你，请考虑请我喝杯咖啡！

- **GitHub Sponsors**: [@BENZEMA216](https://github.com/sponsors/BENZEMA216)
- **Buy Me a Coffee**: [buymeacoffee.com/benzema216](https://buymeacoffee.com/benzema216)
- **USDC (Base)**: `0x...` *(联系获取地址)*

你的支持是我持续改进的动力 🚀

## [Additional Markdown]

### references/greeks_guide.md

# Greeks 完全指南

## 📊 Greeks 概览

Greeks 是衡量期权价格对各种因素敏感度的指标。

| Greek | 衡量什么 | 单位 | 方向 |
|-------|---------|------|------|
| **Delta** (Δ) | 标的价格变动 | $/$ | Call正，Put负 |
| **Gamma** (Γ) | Delta的变化率 | Δ/$ | 都为正 |
| **Theta** (Θ) | 时间衰减 | $/天 | 通常为负 |
| **Vega** (ν) | IV变动 | $/1%IV | 都为正 |
| **Rho** (ρ) | 利率变动 | $/1%利率 | Call正，Put负 |

## 🔺 Delta (Δ) - 方向风险

### 定义
标的价格变动$1，期权价格变动多少。

### 范围
- **Call**: 0 到 +1
- **Put**: -1 到 0

### 解读
| Delta | 含义 |
|-------|------|
| 0.50 | ATM，标的涨$1，期权涨$0.50 |
| 0.80 | 深度ITM，类似持有股票 |
| 0.20 | 深度OTM，投机性强 |
| -0.50 | ATM Put |

### 作为概率近似
Delta 约等于期权到期ITM的概率：
- Delta = 0.30 ≈ 30%概率ITM

### 对冲
- Delta Neutral: 总Delta = 0
- 例: 持有100股 (Delta=100) + 买2个Delta=-50的Put = 0

## 📈 Gamma (Γ) - Delta的加速度

### 定义
标的价格变动$1，Delta变化多少。

### 特点
- ATM期权Gamma最大
- 临近到期时Gamma急剧增加
- 买方Gamma为正（好事）
- 卖方Gamma为负（坏事）

### Gamma风险
临近到期的ATM期权，小幅价格变动可能导致大幅盈亏变化。

```
Gamma高 = 高风险/高收益
临近到期ATM = "Gamma炸弹"
```

## ⏰ Theta (Θ) - 时间价值衰减

### 定义
每过一天，期权损失多少价值（其他条件不变）。

### 特点
- 通常为负数
- ATM期权Theta最大
- 临近到期时Theta加速
- 卖方收Theta（正收益）
- 买方付Theta（负收益）

### Theta衰减曲线
```
DTE 90 ────────┐
DTE 60 ─────┐  │ 
DTE 30 ──┐  │  │   缓慢衰减
DTE 14 ─┐│  │  │
DTE 7  ┐││  │  │   加速衰减
DTE 1  │││  │  │   急剧衰减
       ▼▼▼  ▼  ▼
       0 ←───────── 时间价值
```

### 策略影响
- **买方**: 选DTE 30-60天，避免Theta加速
- **卖方**: 选DTE 30-45天，收益与风险平衡

## 📊 Vega (ν) - 波动率敏感度

### 定义
IV变动1%，期权价格变动多少。

### 特点
- 所有期权Vega都为正
- ATM期权Vega最大
- 长期期权Vega更大
- 买方受益于IV上升
- 卖方受益于IV下降

### IV Crush
财报等事件后，IV大幅下降：
- 即使方向对了，买方也可能亏损
- 这就是为什么财报前买Straddle常常不赚钱

### 策略应用
| IV环境 | 买方 | 卖方 |
|--------|------|------|
| 低IV (Rank<30) | 有利 ✅ | 不利 ❌ |
| 高IV (Rank>70) | 不利 ❌ | 有利 ✅ |

## 💰 Rho (ρ) - 利率敏感度

### 定义
利率变动1%，期权价格变动多少。

### 特点
- Call Rho 为正（利率涨，Call涨）
- Put Rho 为负（利率涨，Put跌）
- 长期期权影响更大
- 通常影响较小，可忽略

### 何时关注
- 长期LEAPS期权
- 利率快速变动时期

## 🧮 Greeks 组合分析

### 策略希腊值

| 策略 | Delta | Gamma | Theta | Vega |
|------|-------|-------|-------|------|
| Long Call | + | + | - | + |
| Short Call | - | - | + | - |
| Long Put | - | + | - | + |
| Short Put | + | - | + | - |
| Bull Call Spread | + | ~0 | ~0 | ~0 |
| Iron Condor | ~0 | - | + | - |
| Long Straddle | 0 | ++ | -- | ++ |

### 例: Iron Condor Greeks
```
Delta ≈ 0      (中性)
Gamma < 0      (不希望大波动)
Theta > 0      (每天收钱)
Vega < 0       (希望IV下降)
```

## 📐 Black-Scholes 公式

期权定价的基础公式：

### Call 价格
```
C = S × N(d1) - K × e^(-rT) × N(d2)
```

### Put 价格
```
P = K × e^(-rT) × N(-d2) - S × N(-d1)
```

### 其中
```
d1 = [ln(S/K) + (r + σ²/2)T] / (σ√T)
d2 = d1 - σ√T
```

### 变量说明
- S: 标的价格
- K: 行权价
- T: 距到期时间（年）
- r: 无风险利率
- σ: 波动率
- N(): 标准正态分布累积函数

## 🎯 实战应用

### 1. Delta 对冲
```python
# 持有1000股，想对冲
# 找Delta = -0.50的Put
# 需要: 1000 / 50 = 20张Put
```

### 2. Theta收租
```python
# Iron Condor Theta = +$10/天
# 30天后如果不动 = $300收益
```

### 3. Vega交易
```python
# 低IV时买入Straddle
# IV从20%涨到30%
# Vega = $2.00/1%IV
# 收益 = 10% × $2.00 = $20/张
```

## ⚠️ 常见错误

1. **忽略Theta**: 买入后持有太久
2. **忽略Gamma**: 卖临近到期的ATM期权
3. **忽略Vega**: 高IV时买入期权
4. **过度对冲**: 频繁调整导致成本过高

## 📚 学习资源

- Natenberg《期权波动率与定价》
- Hull《期权、期货及其他衍生品》
- Tastytrade Greeks系列视频

---

**记住**: Greeks是工具，不是目的。关键是理解风险，做出明智决策。

### references/strategies.md

# 期权策略详解

## 📈 看涨策略 (Bullish)

### Long Call (买入看涨期权)
- **构建**: 买入 Call
- **观点**: 强烈看涨
- **最大盈利**: 无限
- **最大亏损**: 权利金
- **盈亏平衡**: Strike + Premium
- **适用场景**: 预期大涨，低IV环境

### Bull Call Spread (牛市看涨价差)
- **构建**: 买低Strike Call + 卖高Strike Call
- **观点**: 温和看涨
- **最大盈利**: (高Strike - 低Strike) - 净权利金
- **最大亏损**: 净权利金支出
- **盈亏平衡**: 低Strike + 净权利金
- **适用场景**: 看涨但不确定涨幅，降低成本

### Bull Put Spread (牛市看跌价差)
- **构建**: 卖高Strike Put + 买低Strike Put
- **观点**: 温和看涨/中性偏多
- **最大盈利**: 净权利金收入
- **最大亏损**: (高Strike - 低Strike) - 净权利金
- **盈亏平衡**: 高Strike - 净权利金
- **适用场景**: 高IV环境收权利金

### Covered Call (备兑看涨)
- **构建**: 持有100股 + 卖1 OTM Call
- **观点**: 温和看涨
- **最大盈利**: (Strike - 买入价) × 100 + 权利金
- **最大亏损**: 股票归零风险 - 权利金
- **适用场景**: 长期持股，增加收益

## 📉 看跌策略 (Bearish)

### Long Put (买入看跌期权)
- **构建**: 买入 Put
- **观点**: 强烈看跌
- **最大盈利**: Strike - Premium (理论上股价归零)
- **最大亏损**: 权利金
- **盈亏平衡**: Strike - Premium
- **适用场景**: 预期大跌，低IV环境

### Bear Put Spread (熊市看跌价差)
- **构建**: 买高Strike Put + 卖低Strike Put
- **观点**: 温和看跌
- **最大盈利**: (高Strike - 低Strike) - 净权利金
- **最大亏损**: 净权利金支出
- **盈亏平衡**: 高Strike - 净权利金
- **适用场景**: 看跌但控制成本

### Bear Call Spread (熊市看涨价差)
- **构建**: 卖低Strike Call + 买高Strike Call
- **观点**: 温和看跌/中性偏空
- **最大盈利**: 净权利金收入
- **最大亏损**: (高Strike - 低Strike) - 净权利金
- **适用场景**: 高IV环境收权利金

### Protective Put (保护性看跌)
- **构建**: 持有100股 + 买1 Put
- **观点**: 持股但担心下跌
- **最大盈利**: 无限
- **最大亏损**: 买入价 - Strike + 权利金
- **适用场景**: 保护持仓，类似买保险

## ➡️ 中性策略 (Neutral)
### Iron Condor (铁鹰)
- **构建**: 
  - 卖 OTM Put (中低)
  - 买 更OTM Put (低)
  - 卖 OTM Call (中高)
  - 买 更OTM Call (高)
- **观点**: 预期盘整
- **最大盈利**: 净权利金收入
- **最大亏损**: 翼宽 - 净权利金
- **盈亏平衡**: 卖Put Strike - 净权利金 / 卖Call Strike + 净权利金
- **适用场景**: 高IV环境，预期价格在范围内震荡

### Iron Butterfly (铁蝶式)
- **构建**:
  - 买 OTM Put
  - 卖 ATM Put
  - 卖 ATM Call
  - 买 OTM Call
- **观点**: 预期价格不动
- **最大盈利**: 净权利金收入
- **最大亏损**: 翼宽 - 净权利金
- **适用场景**: 高IV，极度看盘整

### Short Strangle (卖出宽跨式)
- **构建**: 卖 OTM Call + 卖 OTM Put
- **观点**: 预期盘整
- **最大盈利**: 权利金收入
- **最大亏损**: 无限 ⚠️
- **适用场景**: 高IV，高风险承受能力

### Calendar Spread (日历价差)
- **构建**: 卖近月期权 + 买远月期权 (同Strike)
- **观点**: 短期盘整，长期可能波动
- **最大盈利**: 复杂（取决于IV变化）
- **最大亏损**: 净权利金支出
- **适用场景**: 预期短期IV下降后上升

## 🎢 波动率策略 (Volatility)

### Long Straddle (买入跨式)
- **构建**: 买 ATM Call + 买 ATM Put
- **观点**: 预期大幅波动（方向不确定）
- **最大盈利**: 无限
- **最大亏损**: 权利金支出
- **盈亏平衡**: Strike ± 总权利金
- **适用场景**: 财报前、重大事件前，低IV环境

### Long Strangle (买入宽跨式)
- **构建**: 买 OTM Call + 买 OTM Put
- **观点**: 预期大幅波动
- **最大盈利**: 无限
- **最大亏损**: 权利金支出
- **盈亏平衡**: Call Strike + 权利金 / Put Strike - 权利金
- **适用场景**: 比Straddle便宜，但需要更大波动

## 🦋 Butterfly 策略

### Long Call Butterfly
- **构建**: 买1低Strike Call + 卖2中Strike Call + 买1高Strike Call
- **观点**: 预期价格在中间Strike附近
- **最大盈利**: 中Strike - 低Strike - 净权利金
- **最大亏损**: 净权利金支出
- **适用场景**: 低成本赌价格不动

### Long Put Butterfly
- **构建**: 买1高Strike Put + 卖2中Strike Put + 买1低Strike Put
- **观点**: 预期价格在中间Strike附近
## 📊 策略选择矩阵

| 市场观点 | 低IV (IV Rank < 30) | 中IV | 高IV (IV Rank > 70) |
|----------|---------------------|------|---------------------|
| **强烈看涨** | Long Call | Bull Call Spread | Bull Put Spread |
| **温和看涨** | Bull Call Spread | Covered Call | Bull Put Spread |
| **强烈看跌** | Long Put | Bear Put Spread | Bear Call Spread |
| **温和看跌** | Bear Put Spread | Protective Put | Bear Call Spread |
| **盘整** | Calendar Spread | Iron Butterfly | Iron Condor |
| **大波动** | Long Straddle/Strangle | - | Short Strangle (高风险) |

## ⚠️ 风险提示

1. **裸卖期权** (Short Call/Put 无保护) 风险无限，不建议新手使用
2. **时间衰减** (Theta) 对买方不利，对卖方有利
3. **IV Crush** 财报后IV大幅下降，买方可能亏损即使方向对了
4. **流动性** 选择活跃的标的和到期日
5. **交易成本** 多腿策略手续费较高

## 📚 进一步学习

- 了解 Greeks: [greeks_guide.md](greeks_guide.md)
- Tastytrade 策略视频
- Option Alpha 免费课程


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "benzema216",
  "slug": "options-analyzer",
  "displayName": "Options Analyzer",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770013543866,
    "commit": "https://github.com/clawdbot/skills/commit/ac7e3fbc0d1633a2a30eddb7b4d71b41ddde0adf"
  },
  "history": []
}
```

### scripts/greeks_calc.py

```python
#!/usr/bin/env python3
"""
Greeks 计算器 - 使用 Black-Scholes 模型计算期权 Greeks
用法: python greeks_calc.py --spot 180 --strike 185 --dte 30 --rate 5 --iv 25 --type call
"""

import argparse
import json
import math
import sys
from datetime import datetime
from typing import Optional

try:
    import mibian
    USE_MIBIAN = True
except ImportError:
    USE_MIBIAN = False

import yfinance as yf
from scipy.stats import norm


class BlackScholes:
    """Black-Scholes 期权定价和 Greeks 计算"""
    
    def __init__(self, spot: float, strike: float, dte: int, rate: float, iv: float, option_type: str = 'call'):
        """
        Args:
            spot: 标的价格
            strike: 行权价
            dte: 距到期天数
            rate: 无风险利率 (百分比, 如 5 表示 5%)
            iv: 隐含波动率 (百分比, 如 25 表示 25%)
            option_type: 'call' 或 'put'
        """
        self.S = spot
        self.K = strike
        self.T = dte / 365.0  # 转为年
        self.r = rate / 100.0  # 转为小数
        self.sigma = iv / 100.0  # 转为小数
        self.option_type = option_type.lower()
        
        # 计算 d1 和 d2
        if self.T <= 0:
            self.T = 0.0001  # 防止除零
        
        self.d1 = (math.log(self.S / self.K) + (self.r + 0.5 * self.sigma ** 2) * self.T) / (self.sigma * math.sqrt(self.T))
        self.d2 = self.d1 - self.sigma * math.sqrt(self.T)
    
    def price(self) -> float:
        """期权价格"""
        if self.option_type == 'call':
            return self.S * norm.cdf(self.d1) - self.K * math.exp(-self.r * self.T) * norm.cdf(self.d2)
        else:
            return self.K * math.exp(-self.r * self.T) * norm.cdf(-self.d2) - self.S * norm.cdf(-self.d1)
    
    def delta(self) -> float:
        """Delta: 标的价格变动1美元，期权价格变动多少"""
        if self.option_type == 'call':
            return norm.cdf(self.d1)
        else:
            return norm.cdf(self.d1) - 1
    
    def gamma(self) -> float:
        """Gamma: Delta 对标的价格的敏感度"""
        return norm.pdf(self.d1) / (self.S * self.sigma * math.sqrt(self.T))
    
    def theta(self) -> float:
        """Theta: 每天时间衰减 (负数表示损失)"""
        term1 = -(self.S * norm.pdf(self.d1) * self.sigma) / (2 * math.sqrt(self.T))
        if self.option_type == 'call':
            term2 = -self.r * self.K * math.exp(-self.r * self.T) * norm.cdf(self.d2)
        else:
            term2 = self.r * self.K * math.exp(-self.r * self.T) * norm.cdf(-self.d2)
        return (term1 + term2) / 365  # 每天的 theta
    
    def vega(self) -> float:
        """Vega: IV 变动1%，期权价格变动多少"""
        return self.S * norm.pdf(self.d1) * math.sqrt(self.T) / 100
    
    def rho(self) -> float:
        """Rho: 利率变动1%，期权价格变动多少"""
        if self.option_type == 'call':
            return self.K * self.T * math.exp(-self.r * self.T) * norm.cdf(self.d2) / 100
        else:
            return -self.K * self.T * math.exp(-self.r * self.T) * norm.cdf(-self.d2) / 100
    
    def all_greeks(self) -> dict:
        """计算所有 Greeks"""
        return {
            'price': round(self.price(), 4),
            'delta': round(self.delta(), 4),
            'gamma': round(self.gamma(), 4),
            'theta': round(self.theta(), 4),
            'vega': round(self.vega(), 4),
            'rho': round(self.rho(), 4)
        }


def calculate_greeks_mibian(spot: float, strike: float, dte: int, rate: float, iv: float, option_type: str) -> dict:
    """使用 mibian 库计算 Greeks"""
    bs = mibian.BS([spot, strike, rate, dte], volatility=iv)
    
    if option_type.lower() == 'call':
        return {
            'price': round(bs.callPrice, 4),
            'delta': round(bs.callDelta, 4),
            'gamma': round(bs.gamma, 4),
            'theta': round(bs.callTheta, 4),
            'vega': round(bs.vega, 4),
            'rho': round(bs.callRho, 4)
        }
    else:
        return {
            'price': round(bs.putPrice, 4),
            'delta': round(bs.putDelta, 4),
            'gamma': round(bs.gamma, 4),
            'theta': round(bs.putTheta, 4),
            'vega': round(bs.vega, 4),
            'rho': round(bs.putRho, 4)
        }


def get_from_symbol(symbol: str, strike: float, expiry: str, option_type: str, rate: float = 5.0) -> dict:
    """从股票代码获取实时数据并计算 Greeks"""
    ticker = yf.Ticker(symbol)
    
    # 获取当前价格
    info = ticker.info
    spot = info.get('currentPrice') or info.get('regularMarketPrice') or info.get('previousClose')
    if not spot:
        hist = ticker.history(period='1d')
        spot = hist['Close'].iloc[-1] if not hist.empty else None
    
    if not spot:
        raise ValueError(f"无法获取 {symbol} 的价格")
    
    # 获取期权链找到 IV
    opt = ticker.option_chain(expiry)
    chain = opt.calls if option_type.lower() == 'call' else opt.puts
    
    # 找到最接近的行权价
    chain['strike_diff'] = abs(chain['strike'] - strike)
    closest = chain.loc[chain['strike_diff'].idxmin()]
    
    iv = closest['impliedVolatility'] * 100  # 转为百分比
    actual_strike = closest['strike']
    
    # 计算 DTE
    expiry_date = datetime.strptime(expiry, '%Y-%m-%d')
    dte = (expiry_date - datetime.now()).days + 1
    
    # 计算 Greeks
    bs = BlackScholes(spot, actual_strike, dte, rate, iv, option_type)
    greeks = bs.all_greeks()
    
    greeks.update({
        'symbol': symbol,
        'spot': round(spot, 2),
        'strike': actual_strike,
        'expiry': expiry,
        'dte': dte,
        'iv': round(iv, 2),
        'rate': rate,
        'type': option_type.upper(),
        'market_price': round(closest['lastPrice'], 2),
        'bid': round(closest['bid'], 2),
        'ask': round(closest['ask'], 2)
    })
    
    return greeks


def format_output(greeks: dict, format_type: str = 'md') -> str:
    """格式化输出"""
    if format_type == 'json':
        return json.dumps(greeks, indent=2, ensure_ascii=False)
    
    lines = []
    if 'symbol' in greeks:
        lines.append(f"# {greeks['symbol']} {greeks['type']} Option Greeks")
        lines.append(f"\n**标的价格**: ${greeks['spot']}")
        lines.append(f"**行权价**: ${greeks['strike']}")
        lines.append(f"**到期日**: {greeks['expiry']} (DTE: {greeks['dte']}天)")
        lines.append(f"**隐含波动率**: {greeks['iv']:.1f}%")
        lines.append(f"**无风险利率**: {greeks['rate']:.1f}%")
        if 'market_price' in greeks:
            lines.append(f"**市场价格**: ${greeks['market_price']} (Bid: ${greeks['bid']}, Ask: ${greeks['ask']})")
    
    lines.append("\n## Greeks")
    lines.append("| Greek | 值 | 含义 |")
    lines.append("|-------|-----|------|")
    lines.append(f"| **Delta** | {greeks['delta']:.4f} | 标的涨$1，期权涨${abs(greeks['delta']):.2f} |")
    lines.append(f"| **Gamma** | {greeks['gamma']:.4f} | Delta的变化率 |")
    lines.append(f"| **Theta** | {greeks['theta']:.4f} | 每天损失${abs(greeks['theta']):.2f} |")
    lines.append(f"| **Vega** | {greeks['vega']:.4f} | IV涨1%，期权涨${greeks['vega']:.2f} |")
    lines.append(f"| **Rho** | {greeks['rho']:.4f} | 利率涨1%，期权涨${greeks['rho']:.2f} |")
    lines.append(f"\n**理论价格**: ${greeks['price']:.2f}")
    
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description='计算期权 Greeks')
    
    # 两种模式: 手动输入参数 或 从股票获取
    parser.add_argument('--symbol', '-s', help='股票代码 (自动获取价格和IV)')
    parser.add_argument('--spot', type=float, help='标的价格')
    parser.add_argument('--strike', '-k', type=float, required=True, help='行权价')
    parser.add_argument('--expiry', '-e', help='到期日 (YYYY-MM-DD，使用 --symbol 时需要)')
    parser.add_argument('--dte', '-d', type=int, help='距到期天数')
    parser.add_argument('--rate', '-r', type=float, default=5.0, help='无风险利率 (百分比，默认5)')
    parser.add_argument('--iv', type=float, help='隐含波动率 (百分比，如25表示25%%)')
    parser.add_argument('--type', '-t', choices=['call', 'put'], default='call', help='期权类型')
    parser.add_argument('--format', '-f', choices=['json', 'md'], default='md', help='输出格式')
    parser.add_argument('--use-mibian', action='store_true', help='使用 mibian 库计算')
    
    args = parser.parse_args()
    
    try:
        if args.symbol:
            # 从股票获取实时数据
            if not args.expiry:
                # 获取最近的到期日
                ticker = yf.Ticker(args.symbol)
                args.expiry = ticker.options[0]
                print(f"ℹ️ 使用最近到期日: {args.expiry}", file=sys.stderr)
            
            greeks = get_from_symbol(args.symbol.upper(), args.strike, args.expiry, args.type, args.rate)
        else:
            # 手动输入参数
            if not args.spot or not args.dte or not args.iv:
                parser.error("手动模式需要提供 --spot, --dte, --iv")
            
            if args.use_mibian and USE_MIBIAN:
                greeks = calculate_greeks_mibian(args.spot, args.strike, args.dte, args.rate, args.iv, args.type)
            else:
                bs = BlackScholes(args.spot, args.strike, args.dte, args.rate, args.iv, args.type)
                greeks = bs.all_greeks()
            
            greeks.update({
                'spot': args.spot,
                'strike': args.strike,
                'dte': args.dte,
                'iv': args.iv,
                'rate': args.rate,
                'type': args.type.upper()
            })
        
        print(format_output(greeks, args.format))
        
    except Exception as e:
        print(f"❌ 错误: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
```

### scripts/iv_analysis.py

```python
#!/usr/bin/env python3
"""
IV 分析工具 - 计算 IV Rank、IV Percentile、HV vs IV
用法: python iv_analysis.py SYMBOL [--period 1y] [--format json|md]
"""

import argparse
import json
import math
import sys
from datetime import datetime, timedelta

import numpy as np
import pandas as pd
import yfinance as yf


def calculate_hv(prices: pd.Series, window: int = 20) -> float:
    """计算历史波动率 (年化)"""
    log_returns = np.log(prices / prices.shift(1))
    hv = log_returns.rolling(window=window).std() * np.sqrt(252)
    return hv.iloc[-1] * 100 if not pd.isna(hv.iloc[-1]) else None


def get_atm_iv(ticker: yf.Ticker, spot: float) -> tuple:
    """获取 ATM 期权的 IV"""
    expirations = ticker.options
    if not expirations:
        return None, None, None
    
    # 使用最近的到期日
    expiry = expirations[0]
    opt = ticker.option_chain(expiry)
    
    # 找 ATM 期权
    calls = opt.calls
    puts = opt.puts
    
    # 找最接近 ATM 的 strike
    calls['strike_diff'] = abs(calls['strike'] - spot)
    puts['strike_diff'] = abs(puts['strike'] - spot)
    
    atm_call = calls.loc[calls['strike_diff'].idxmin()]
    atm_put = puts.loc[puts['strike_diff'].idxmin()]
    
    # ATM IV 取 call 和 put 的平均
    call_iv = atm_call['impliedVolatility'] * 100
    put_iv = atm_put['impliedVolatility'] * 100
    atm_iv = (call_iv + put_iv) / 2
    
    return atm_iv, expiry, atm_call['strike']


def get_iv_history(ticker: yf.Ticker, spot: float, days: int = 252) -> list:
    """获取历史 IV 数据 (通过计算每日 ATM IV 的近似)
    
    注意: Yahoo Finance 不提供历史 IV，这里用 HV 作为代理估算
    实际交易中应使用专业数据源
    """
    hist = ticker.history(period='1y')
    if hist.empty:
        return []
    
    # 使用 HV 作为 IV 的代理
    log_returns = np.log(hist['Close'] / hist['Close'].shift(1))
    hv_series = log_returns.rolling(window=20).std() * np.sqrt(252) * 100
    
    return hv_series.dropna().tolist()


def calculate_iv_rank(current_iv: float, iv_history: list) -> float:
    """计算 IV Rank: 当前 IV 在过去一年的位置"""
    if not iv_history or len(iv_history) < 20:
        return None
    
    min_iv = min(iv_history)
    max_iv = max(iv_history)
    
    if max_iv == min_iv:
        return 50.0
    
    iv_rank = (current_iv - min_iv) / (max_iv - min_iv) * 100
    return iv_rank


def calculate_iv_percentile(current_iv: float, iv_history: list) -> float:
    """计算 IV Percentile: 当前 IV 超过多少比例的历史数据"""
    if not iv_history or len(iv_history) < 20:
        return None
    
    count_below = sum(1 for iv in iv_history if iv <= current_iv)
    percentile = count_below / len(iv_history) * 100
    return percentile


def analyze_iv(symbol: str) -> dict:
    """完整 IV 分析"""
    ticker = yf.Ticker(symbol)
    
    # 获取当前价格
    info = ticker.info
    spot = info.get('currentPrice') or info.get('regularMarketPrice') or info.get('previousClose')
    if not spot:
        hist = ticker.history(period='1d')
        spot = hist['Close'].iloc[-1] if not hist.empty else None
    
    if not spot:
        raise ValueError(f"无法获取 {symbol} 的价格")
    
    # 获取历史数据
    hist = ticker.history(period='1y')
    if hist.empty:
        raise ValueError(f"无法获取 {symbol} 的历史数据")
    
    # 计算历史波动率
    hv_20 = calculate_hv(hist['Close'], 20)
    hv_60 = calculate_hv(hist['Close'], 60)
    
    # 获取 ATM IV
    atm_iv, expiry, atm_strike = get_atm_iv(ticker, spot)
    
    if atm_iv is None:
        raise ValueError(f"{symbol} 没有期权数据")
    
    # 获取 IV 历史 (使用 HV 代理)
    iv_history = get_iv_history(ticker, spot)
    
    # 计算 IV Rank 和 Percentile
    iv_rank = calculate_iv_rank(atm_iv, iv_history)
    iv_percentile = calculate_iv_percentile(atm_iv, iv_history)
    
    # IV-HV Premium
    iv_hv_premium = atm_iv - hv_20 if hv_20 else None
    
    # 52周高低
    iv_52w_high = max(iv_history) if iv_history else None
    iv_52w_low = min(iv_history) if iv_history else None
    
    # IV 环境判断
    if iv_rank is not None:
        if iv_rank >= 70:
            iv_environment = "HIGH_IV"
            iv_advice = "高 IV 环境，适合卖权策略 (Iron Condor, Credit Spread)"
        elif iv_rank <= 30:
            iv_environment = "LOW_IV"
            iv_advice = "低 IV 环境，适合买权策略 (Long Call/Put, Debit Spread)"
        else:
            iv_environment = "NORMAL_IV"
            iv_advice = "中性 IV 环境，根据方向判断选择策略"
    else:
        iv_environment = "UNKNOWN"
        iv_advice = "数据不足，无法判断"
    
    return {
        'symbol': symbol,
        'spot': round(spot, 2),
        'atm_strike': atm_strike,
        'expiry': expiry,
        'atm_iv': round(atm_iv, 2),
        'iv_rank': round(iv_rank, 2) if iv_rank else None,
        'iv_percentile': round(iv_percentile, 2) if iv_percentile else None,
        'hv_20': round(hv_20, 2) if hv_20 else None,
        'hv_60': round(hv_60, 2) if hv_60 else None,
        'iv_hv_premium': round(iv_hv_premium, 2) if iv_hv_premium else None,
        'iv_52w_high': round(iv_52w_high, 2) if iv_52w_high else None,
        'iv_52w_low': round(iv_52w_low, 2) if iv_52w_low else None,
        'iv_environment': iv_environment,
        'iv_advice': iv_advice
    }


def format_markdown(data: dict) -> str:
    """格式化为 Markdown"""
    lines = []
    lines.append(f"# {data['symbol']} IV 分析")
    lines.append(f"\n**当前价格**: ${data['spot']}")
    lines.append(f"**ATM 行权价**: ${data['atm_strike']} (到期: {data['expiry']})")
    
    lines.append("\n## 📊 IV 指标")
    lines.append("| 指标 | 值 | 说明 |")
    lines.append("|------|-----|------|")
    lines.append(f"| **ATM IV** | {data['atm_iv']:.1f}% | 当前隐含波动率 |")
    
    if data['iv_rank'] is not None:
        rank_emoji = "🔴" if data['iv_rank'] >= 70 else "🟢" if data['iv_rank'] <= 30 else "🟡"
        lines.append(f"| **IV Rank** | {data['iv_rank']:.1f}% {rank_emoji} | 当前IV在52周的位置 |")
    
    if data['iv_percentile'] is not None:
        lines.append(f"| **IV Percentile** | {data['iv_percentile']:.1f}% | 超过多少历史数据 |")
    
    lines.append("\n## 📈 历史波动率")
    lines.append("| 指标 | 值 |")
    lines.append("|------|-----|")
    if data['hv_20']:
        lines.append(f"| **HV(20)** | {data['hv_20']:.1f}% |")
    if data['hv_60']:
        lines.append(f"| **HV(60)** | {data['hv_60']:.1f}% |")
    if data['iv_hv_premium'] is not None:
        premium_sign = "+" if data['iv_hv_premium'] > 0 else ""
        lines.append(f"| **IV-HV Premium** | {premium_sign}{data['iv_hv_premium']:.1f}% |")
    
    lines.append("\n## 📉 52周 IV 范围")
    if data['iv_52w_high'] and data['iv_52w_low']:
        lines.append(f"- **高**: {data['iv_52w_high']:.1f}%")
        lines.append(f"- **低**: {data['iv_52w_low']:.1f}%")
        lines.append(f"- **当前**: {data['atm_iv']:.1f}%")
    
    lines.append(f"\n## 💡 策略建议")
    env_emoji = {"HIGH_IV": "🔴", "LOW_IV": "🟢", "NORMAL_IV": "🟡"}.get(data['iv_environment'], "⚪")
    lines.append(f"\n{env_emoji} **{data['iv_environment']}**: {data['iv_advice']}")
    
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description='IV 分析工具')
    parser.add_argument('symbol', help='股票代码')
    parser.add_argument('--format', '-f', choices=['json', 'md'], default='md', help='输出格式')
    
    args = parser.parse_args()
    
    try:
        data = analyze_iv(args.symbol.upper())
        
        if args.format == 'json':
            print(json.dumps(data, indent=2, ensure_ascii=False))
        else:
            print(format_markdown(data))
            
    except Exception as e:
        print(f"❌ 错误: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
```

### scripts/options_chain.py

```python
#!/usr/bin/env python3
"""
期权链分析工具 - 获取并展示股票期权链数据
用法: python options_chain.py SYMBOL [--expiry DATE] [--strike-range PCT] [--format json|md]
"""

import argparse
import json
import sys
from datetime import datetime
from typing import Optional

import pandas as pd
import yfinance as yf


def get_options_chain(symbol: str, expiry: Optional[str] = None, strike_range: float = 10) -> dict:
    """获取期权链数据"""
    ticker = yf.Ticker(symbol)
    
    # 获取当前价格
    info = ticker.info
    current_price = info.get('currentPrice') or info.get('regularMarketPrice') or info.get('previousClose')
    if not current_price:
        hist = ticker.history(period='1d')
        if not hist.empty:
            current_price = hist['Close'].iloc[-1]
    
    if not current_price:
        raise ValueError(f"无法获取 {symbol} 的当前价格")
    
    # 获取可用到期日
    expirations = ticker.options
    if not expirations:
        raise ValueError(f"{symbol} 没有可用的期权数据")
    
    # 选择到期日
    if expiry:
        if expiry not in expirations:
            expiry_date = datetime.strptime(expiry, '%Y-%m-%d')
            closest = min(expirations, key=lambda x: abs(datetime.strptime(x, '%Y-%m-%d') - expiry_date))
            print(f"⚠️ 指定到期日 {expiry} 不可用，使用最接近的: {closest}", file=sys.stderr)
            expiry = closest
    else:
        expiry = expirations[0]
    
    # 获取期权链
    opt = ticker.option_chain(expiry)
    calls = opt.calls
    puts = opt.puts
    
    # 计算行权价范围
    min_strike = current_price * (1 - strike_range / 100)
    max_strike = current_price * (1 + strike_range / 100)
    
    # 筛选行权价范围内的期权
    calls_filtered = calls[(calls['strike'] >= min_strike) & (calls['strike'] <= max_strike)].copy()
    puts_filtered = puts[(puts['strike'] >= min_strike) & (puts['strike'] <= max_strike)].copy()
    
    # 计算DTE
    expiry_date = datetime.strptime(expiry, '%Y-%m-%d')
    dte = (expiry_date - datetime.now()).days + 1
    
    # 选择需要的列
    columns = ['strike', 'bid', 'ask', 'lastPrice', 'volume', 'openInterest', 'impliedVolatility', 'inTheMoney']
    
    def process_df(df, opt_type):
        if df.empty:
            return pd.DataFrame()
        df = df[columns].copy()
        df.columns = ['Strike', 'Bid', 'Ask', 'Last', 'Volume', 'OI', 'IV', 'ITM']
        df['IV'] = (df['IV'] * 100).round(2)
        df['Type'] = opt_type
        df = df.fillna(0)
        df['Volume'] = df['Volume'].astype(int)
        df['OI'] = df['OI'].astype(int)
        return df
    
    calls_df = process_df(calls_filtered, 'CALL')
    puts_df = process_df(puts_filtered, 'PUT')
    
    return {
        'symbol': symbol,
        'current_price': round(current_price, 2),
        'expiry': expiry,
        'dte': dte,
        'available_expiries': list(expirations[:10]),
        'calls': calls_df.to_dict('records') if not calls_df.empty else [],
        'puts': puts_df.to_dict('records') if not puts_df.empty else []
    }


def format_markdown(data: dict) -> str:
    """格式化为 Markdown"""
    lines = []
    lines.append(f"# {data['symbol']} 期权链")
    lines.append(f"\n**当前价格**: ${data['current_price']}")
    lines.append(f"**到期日**: {data['expiry']} (DTE: {data['dte']}天)")
    lines.append(f"**可用到期日**: {', '.join(data['available_expiries'][:5])}...")
    
    if data['calls']:
        lines.append("\n## 📈 看涨期权 (Calls)")
        lines.append("| Strike | Bid | Ask | Last | Volume | OI | IV% | ITM |")
        lines.append("|--------|-----|-----|------|--------|-----|-----|-----|")
        for c in data['calls']:
            itm = "✅" if c['ITM'] else ""
            lines.append(f"| {c['Strike']} | {c['Bid']:.2f} | {c['Ask']:.2f} | {c['Last']:.2f} | {c['Volume']} | {c['OI']} | {c['IV']:.1f} | {itm} |")
    
    if data['puts']:
        lines.append("\n## 📉 看跌期权 (Puts)")
        lines.append("| Strike | Bid | Ask | Last | Volume | OI | IV% | ITM |")
        lines.append("|--------|-----|-----|------|--------|-----|-----|-----|")
        for p in data['puts']:
            itm = "✅" if p['ITM'] else ""
            lines.append(f"| {p['Strike']} | {p['Bid']:.2f} | {p['Ask']:.2f} | {p['Last']:.2f} | {p['Volume']} | {p['OI']} | {p['IV']:.1f} | {itm} |")
    
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description='获取股票期权链数据')
    parser.add_argument('symbol', help='股票代码 (如 AAPL, SPY)')
    parser.add_argument('--expiry', '-e', help='到期日 (YYYY-MM-DD)')
    parser.add_argument('--strike-range', '-r', type=float, default=10, help='行权价范围 ATM±百分比 (默认10)')
    parser.add_argument('--format', '-f', choices=['json', 'md'], default='md', help='输出格式')
    
    args = parser.parse_args()
    
    try:
        data = get_options_chain(args.symbol.upper(), args.expiry, args.strike_range)
        
        if args.format == 'json':
            print(json.dumps(data, indent=2, ensure_ascii=False))
        else:
            print(format_markdown(data))
            
    except Exception as e:
        print(f"❌ 错误: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
```

### scripts/strategy_analyzer.py

```python
#!/usr/bin/env python3
"""
期权策略分析器 - 计算各种期权策略的盈亏、Breakeven、Max Profit/Loss
用法: python strategy_analyzer.py --strategy iron_condor --spot 180 --legs "175p@2.5,180p@4.0,185c@3.5,190c@1.5" --dte 30
"""

import argparse
import json
import sys
from dataclasses import dataclass
from typing import List, Tuple, Optional

import numpy as np


@dataclass
class OptionLeg:
    """期权腿"""
    strike: float
    premium: float
    option_type: str  # 'call' or 'put'
    position: str  # 'long' or 'short'
    quantity: int = 1
    
    def payoff(self, spot_price: float) -> float:
        """计算到期时的盈亏"""
        if self.option_type == 'call':
            intrinsic = max(0, spot_price - self.strike)
        else:  # put
            intrinsic = max(0, self.strike - spot_price)
        
        if self.position == 'long':
            return (intrinsic - self.premium) * self.quantity * 100
        else:  # short
            return (self.premium - intrinsic) * self.quantity * 100


class StrategyAnalyzer:
    """策略分析器"""
    
    STRATEGIES = {
        # 单腿
        'long_call': {'legs': 1, 'desc': '看涨期权多头'},
        'long_put': {'legs': 1, 'desc': '看跌期权多头'},
        'short_call': {'legs': 1, 'desc': '看涨期权空头 (裸卖)'},
        'short_put': {'legs': 1, 'desc': '看跌期权空头 (裸卖)'},
        
        # 垂直价差
        'bull_call_spread': {'legs': 2, 'desc': '牛市看涨价差'},
        'bear_call_spread': {'legs': 2, 'desc': '熊市看涨价差'},
        'bull_put_spread': {'legs': 2, 'desc': '牛市看跌价差'},
        'bear_put_spread': {'legs': 2, 'desc': '熊市看跌价差'},
        
        # 组合策略
        'covered_call': {'legs': 2, 'desc': '备兑看涨 (持有股票+卖Call)'},
        'protective_put': {'legs': 2, 'desc': '保护性看跌 (持有股票+买Put)'},
        'collar': {'legs': 3, 'desc': '领口策略 (持有股票+卖Call+买Put)'},
        
        # 波动率策略
        'straddle': {'legs': 2, 'desc': '跨式 (ATM Call+Put)'},
        'strangle': {'legs': 2, 'desc': '宽跨式 (OTM Call+Put)'},
        
        # 高级策略
        'iron_condor': {'legs': 4, 'desc': '铁鹰 (卖宽跨+买更宽跨)'},
        'butterfly': {'legs': 3, 'desc': '蝶式价差'},
        'iron_butterfly': {'legs': 4, 'desc': '铁蝶式'},
        'calendar_spread': {'legs': 2, 'desc': '日历价差 (不同到期日)'},
    }    
    def __init__(self, spot: float, legs: List[OptionLeg], dte: int = 30):
        self.spot = spot
        self.legs = legs
        self.dte = dte
    
    def total_premium(self) -> float:
        """计算净权利金 (正数=收入，负数=支出)"""
        total = 0
        for leg in self.legs:
            if leg.position == 'long':
                total -= leg.premium * leg.quantity * 100
            else:
                total += leg.premium * leg.quantity * 100
        return total
    
    def payoff_at_price(self, price: float) -> float:
        """计算指定价格的盈亏"""
        return sum(leg.payoff(price) for leg in self.legs)
    
    def payoff_curve(self, price_range: Tuple[float, float] = None, points: int = 100) -> List[dict]:
        """生成盈亏曲线数据"""
        if price_range is None:
            strikes = [leg.strike for leg in self.legs]
            min_strike = min(strikes)
            max_strike = max(strikes)
            margin = (max_strike - min_strike) * 0.5 or self.spot * 0.1
            price_range = (min_strike - margin, max_strike + margin)
        
        prices = np.linspace(price_range[0], price_range[1], points)
        return [{'price': round(p, 2), 'pnl': round(self.payoff_at_price(p), 2)} for p in prices]
    
    def find_breakevens(self) -> List[float]:
        """找到盈亏平衡点"""
        curve = self.payoff_curve(points=1000)
        breakevens = []
        
        for i in range(1, len(curve)):
            if curve[i-1]['pnl'] * curve[i]['pnl'] < 0:  # 符号变化
                # 线性插值找精确点
                p1, pnl1 = curve[i-1]['price'], curve[i-1]['pnl']
                p2, pnl2 = curve[i]['price'], curve[i]['pnl']
                be = p1 - pnl1 * (p2 - p1) / (pnl2 - pnl1)
                breakevens.append(round(be, 2))
        
        return breakevens
    
    def max_profit(self) -> Tuple[float, str]:
        """计算最大盈利"""
        curve = self.payoff_curve(points=1000)
        max_pnl = max(c['pnl'] for c in curve)
        
        # 检查是否无限
        edge_high = self.payoff_at_price(self.spot * 3)
        edge_low = self.payoff_at_price(self.spot * 0.01)
        
        if edge_high > max_pnl * 2 or edge_low > max_pnl * 2:
            return float('inf'), "无限"
        
        return max_pnl, f"${max_pnl:,.2f}"
    
    def max_loss(self) -> Tuple[float, str]:
        """计算最大亏损"""
        curve = self.payoff_curve(points=1000)
        min_pnl = min(c['pnl'] for c in curve)
        
        # 检查是否无限
        edge_high = self.payoff_at_price(self.spot * 3)
        edge_low = self.payoff_at_price(self.spot * 0.01)        
        if edge_high < min_pnl * 2 or edge_low < min_pnl * 2:
            return float('-inf'), "无限"
        
        return min_pnl, f"${min_pnl:,.2f}"
    
    def risk_reward_ratio(self) -> Optional[float]:
        """计算风险收益比"""
        max_profit_val, _ = self.max_profit()
        max_loss_val, _ = self.max_loss()
        
        if max_profit_val == float('inf') or max_loss_val == float('-inf'):
            return None
        
        if max_loss_val == 0:
            return float('inf')
        
        return abs(max_profit_val / max_loss_val)
    
    def analyze(self) -> dict:
        """完整分析"""
        breakevens = self.find_breakevens()
        max_profit_val, max_profit_str = self.max_profit()
        max_loss_val, max_loss_str = self.max_loss()
        rr_ratio = self.risk_reward_ratio()
        
        return {
            'spot': self.spot,
            'dte': self.dte,
            'legs': [
                {
                    'strike': leg.strike,
                    'type': leg.option_type,
                    'position': leg.position,
                    'premium': leg.premium,
                    'quantity': leg.quantity
                }
                for leg in self.legs
            ],
            'net_premium': round(self.total_premium(), 2),
            'max_profit': max_profit_str,
            'max_profit_value': max_profit_val if max_profit_val != float('inf') else None,
            'max_loss': max_loss_str,
            'max_loss_value': max_loss_val if max_loss_val != float('-inf') else None,
            'breakevens': breakevens,
            'risk_reward_ratio': round(rr_ratio, 2) if rr_ratio and rr_ratio != float('inf') else None,
            'payoff_curve': self.payoff_curve(points=50)
        }


def parse_legs(legs_str: str, strategy: str = None) -> List[OptionLeg]:
    """
    解析腿字符串
    格式: "180c@5.0,190c@2.0" 或 "175p@2.5,180p@4.0,185c@3.5,190c@1.5"
    c=call, p=put
    对于价差策略，自动判断 long/short
    """
    legs = []
    parts = legs_str.split(',')
    
    for i, part in enumerate(parts):
        part = part.strip()
        # 解析: 180c@5.0 或 180p@2.5
        if '@' in part:
            spec, premium = part.split('@')
            premium = float(premium)
        else:
            spec = part
            premium = 0
        
        # 提取 strike 和 type
        if spec.endswith('c') or spec.endswith('C'):
            strike = float(spec[:-1])
            opt_type = 'call'
        elif spec.endswith('p') or spec.endswith('P'):
            strike = float(spec[:-1])
            opt_type = 'put'
        else:
            raise ValueError(f"无法解析: {part}, 应为 180c@5.0 或 180p@2.5 格式")
        
        # 根据策略判断 position
        position = determine_position(strategy, i, opt_type, strike, parts)
        
        legs.append(OptionLeg(strike, premium, opt_type, position))
    
    return legs


def determine_position(strategy: str, index: int, opt_type: str, strike: float, all_parts: list) -> str:
    """根据策略和位置判断 long/short"""
    if not strategy:
        # 默认: 第一个long，其他按交替
        return 'long' if index % 2 == 0 else 'short'
    
    strategy = strategy.lower()
    
    # 单腿策略
    if strategy in ['long_call', 'long_put']:
        return 'long'
    if strategy in ['short_call', 'short_put']:
        return 'short'
    
    # 垂直价差
    if strategy == 'bull_call_spread':
        return 'long' if index == 0 else 'short'  # 买低卖高
    if strategy == 'bear_call_spread':
        return 'short' if index == 0 else 'long'  # 卖低买高
    if strategy == 'bull_put_spread':
        return 'short' if index == 0 else 'long'  # 卖高买低
    if strategy == 'bear_put_spread':
        return 'long' if index == 0 else 'short'  # 买高卖低
    
    # 跨式/宽跨式 (都是 long 或都是 short)
    if strategy in ['straddle', 'strangle']:
        return 'long'  # 默认买入
    if strategy in ['short_straddle', 'short_strangle']:
        return 'short'
    
    # Iron Condor: short inner, long outer
    if strategy == 'iron_condor':
        # 顺序: low put(long), mid-low put(short), mid-high call(short), high call(long)
        return 'long' if index in [0, 3] else 'short'
    
    # Butterfly
    if strategy == 'butterfly':
        # 顺序: low(long), mid(short x2), high(long)
        return 'long' if index in [0, 2] else 'short'
    
    # Iron Butterfly
    if strategy == 'iron_butterfly':
        return 'short' if index in [1, 2] else 'long'
    
    return 'long' if index % 2 == 0 else 'short'


def format_markdown(result: dict, strategy_name: str = None) -> str:
    """格式化为 Markdown"""
    lines = []
    
    title = StrategyAnalyzer.STRATEGIES.get(strategy_name, {}).get('desc', '期权策略') if strategy_name else '期权策略'
    lines.append(f"# {title} 分析")
    lines.append(f"\n**标的价格**: ${result['spot']}")
    lines.append(f"**DTE**: {result['dte']}天")
    
    lines.append("\n## 📋 策略腿")
    lines.append("| # | 行权价 | 类型 | 方向 | 权利金 |")
    lines.append("|---|--------|------|------|--------|")
    for i, leg in enumerate(result['legs'], 1):
        direction = "买入" if leg['position'] == 'long' else "卖出"
        opt_type = "Call" if leg['type'] == 'call' else "Put"
        lines.append(f"| {i} | ${leg['strike']} | {opt_type} | {direction} | ${leg['premium']:.2f} |")
    
    lines.append(f"\n**净权利金**: ${result['net_premium']:,.2f}" + (" (收入)" if result['net_premium'] > 0 else " (支出)"))
    
    lines.append("\n## 📊 盈亏分析")
    lines.append(f"- **最大盈利**: {result['max_profit']}")
    lines.append(f"- **最大亏损**: {result['max_loss']}")
    
    if result['breakevens']:
        be_str = ', '.join(f"${be}" for be in result['breakevens'])
        lines.append(f"- **盈亏平衡点**: {be_str}")
    
    if result['risk_reward_ratio']:
        lines.append(f"- **风险收益比**: {result['risk_reward_ratio']:.2f}:1")
    
    # ASCII P&L 图
    lines.append("\n## 📈 盈亏曲线 (到期)")
    lines.append("```")
    curve = result['payoff_curve']
    max_pnl = max(abs(c['pnl']) for c in curve) or 1
    
    for c in curve[::5]:  # 每5个点取一个
        bar_len = int(abs(c['pnl']) / max_pnl * 20)
        if c['pnl'] >= 0:
            bar = ' ' * 20 + '|' + '█' * bar_len
        else:
            bar = ' ' * (20 - bar_len) + '█' * bar_len + '|'
        lines.append(f"${c['price']:>7.1f} {bar} ${c['pnl']:>8.0f}")
    lines.append("```")
    
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description='期权策略分析器')
    parser.add_argument('--strategy', '-s', choices=list(StrategyAnalyzer.STRATEGIES.keys()),
                        help='策略类型')
    parser.add_argument('--spot', '-p', type=float, required=True, help='标的当前价格')
    parser.add_argument('--legs', '-l', required=True, 
                        help='期权腿，格式: "180c@5.0,190c@2.0" (c=call, p=put)')
    parser.add_argument('--dte', '-d', type=int, default=30, help='距到期天数')
    parser.add_argument('--format', '-f', choices=['json', 'md'], default='md', help='输出格式')
    parser.add_argument('--list-strategies', action='store_true', help='列出所有策略')
    
    args = parser.parse_args()
    
    if args.list_strategies:
        print("可用策略:")
        for name, info in StrategyAnalyzer.STRATEGIES.items():
            print(f"  {name}: {info['desc']}")
        return
    
    try:
        legs = parse_legs(args.legs, args.strategy)
        analyzer = StrategyAnalyzer(args.spot, legs, args.dte)
        result = analyzer.analyze()
        
        if args.format == 'json':
            print(json.dumps(result, indent=2, ensure_ascii=False))
        else:
            print(format_markdown(result, args.strategy))
            
    except Exception as e:
        print(f"❌ 错误: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
```

### scripts/strategy_recommend.py

```python
#!/usr/bin/env python3
"""
期权策略推荐器 - 根据市场观点和 IV 环境推荐最优策略
用法: python strategy_recommend.py SYMBOL --outlook bullish --risk moderate
"""

import argparse
import json
import sys
from typing import List, Dict

import yfinance as yf

# 导入 IV 分析
from iv_analysis import analyze_iv


# 策略库
STRATEGIES = {
    # 看涨策略
    'long_call': {
        'outlook': 'bullish',
        'iv_pref': 'low',
        'risk': 'moderate',
        'desc': '买入看涨期权',
        'max_loss': '权利金',
        'max_profit': '无限',
        'best_when': '强烈看涨，低IV环境'
    },
    'bull_call_spread': {
        'outlook': 'bullish',
        'iv_pref': 'neutral',
        'risk': 'moderate',
        'desc': '牛市看涨价差 (买低Call，卖高Call)',
        'max_loss': '净权利金支出',
        'max_profit': '行权价差 - 净权利金',
        'best_when': '温和看涨，限制成本'
    },
    'bull_put_spread': {
        'outlook': 'bullish',
        'iv_pref': 'high',
        'risk': 'moderate',
        'desc': '牛市看跌价差 (卖高Put，买低Put)',
        'max_loss': '行权价差 - 净权利金收入',
        'max_profit': '净权利金收入',
        'best_when': '温和看涨，高IV环境'
    },
    'covered_call': {
        'outlook': 'bullish',
        'iv_pref': 'high',
        'risk': 'conservative',
        'desc': '备兑看涨 (持有股票 + 卖Call)',
        'max_loss': '股票下跌 - 权利金',
        'max_profit': '行权价 - 买入价 + 权利金',
        'best_when': '持有股票，温和看涨'
    },
    
    # 看跌策略
    'long_put': {
        'outlook': 'bearish',
        'iv_pref': 'low',
        'risk': 'moderate',
        'desc': '买入看跌期权',
        'max_loss': '权利金',
        'max_profit': '行权价 - 权利金',
        'best_when': '强烈看跌，低IV环境'
    },
    'bear_put_spread': {
        'outlook': 'bearish',
        'iv_pref': 'neutral',
        'risk': 'moderate',
        'desc': '熊市看跌价差 (买高Put，卖低Put)',
        'max_loss': '净权利金支出',
        'max_profit': '行权价差 - 净权利金',
        'best_when': '温和看跌，限制成本'
    },
    'bear_call_spread': {
        'outlook': 'bearish',
        'iv_pref': 'high',
        'risk': 'moderate',
        'desc': '熊市看涨价差 (卖低Call，买高Call)',
        'max_loss': '行权价差 - 净权利金收入',
        'max_profit': '净权利金收入',
        'best_when': '温和看跌，高IV环境'
    },
    'protective_put': {
        'outlook': 'bearish',
        'iv_pref': 'low',
        'risk': 'conservative',
        'desc': '保护性看跌 (持有股票 + 买Put)',
        'max_loss': '股票买入价 - Put行权价 + 权利金',
        'max_profit': '无限',
        'best_when': '持有股票，担心下跌'
    },
    
    # 中性策略
    'iron_condor': {
        'outlook': 'neutral',
        'iv_pref': 'high',
        'risk': 'moderate',
        'desc': '铁鹰策略 (卖出宽跨式 + 买入更宽跨式保护)',
        'max_loss': '翼宽 - 净权利金收入',
        'max_profit': '净权利金收入',
        'best_when': '盘整预期，高IV环境'
    },
    'iron_butterfly': {
        'outlook': 'neutral',
        'iv_pref': 'high',
        'risk': 'moderate',
        'desc': '铁蝶式 (ATM卖跨式 + OTM买跨式保护)',
        'max_loss': '翼宽 - 净权利金收入',
        'max_profit': '净权利金收入',
        'best_when': '预期价格不动，高IV环境'
    },
    'short_strangle': {
        'outlook': 'neutral',
        'iv_pref': 'high',
        'risk': 'aggressive',
        'desc': '卖出宽跨式 (卖OTM Call + 卖OTM Put)',
        'max_loss': '无限',
        'max_profit': '权利金收入',
        'best_when': '盘整预期，高IV，高风险承受'
    },
    'calendar_spread': {
        'outlook': 'neutral',
        'iv_pref': 'low',
        'risk': 'moderate',
        'desc': '日历价差 (卖近月 + 买远月)',
        'max_loss': '净权利金支出',
        'max_profit': '不确定',
        'best_when': '预期短期盘整，IV上升'
    },
    
    # 波动率策略
    'long_straddle': {
        'outlook': 'volatile',
        'iv_pref': 'low',
        'risk': 'aggressive',
        'desc': '买入跨式 (买ATM Call + 买ATM Put)',
        'max_loss': '权利金支出',
        'max_profit': '无限',
        'best_when': '预期大幅波动，低IV环境'
    },
    'long_strangle': {
        'outlook': 'volatile',
        'iv_pref': 'low',
        'risk': 'moderate',
        'desc': '买入宽跨式 (买OTM Call + 买OTM Put)',
        'max_loss': '权利金支出',
        'max_profit': '无限',
        'best_when': '预期大幅波动，成本敏感'
    },
}

RISK_LEVELS = ['conservative', 'moderate', 'aggressive']
OUTLOOKS = ['bullish', 'bearish', 'neutral', 'volatile']


def get_iv_environment(iv_data: dict) -> str:
    """判断 IV 环境"""
    iv_rank = iv_data.get('iv_rank')
    if iv_rank is None:
        return 'neutral'
    if iv_rank >= 60:
        return 'high'
    elif iv_rank <= 40:
        return 'low'
    return 'neutral'


def match_strategy(outlook: str, iv_env: str, risk: str) -> List[Dict]:
    """匹配策略"""
    matches = []
    
    for name, strategy in STRATEGIES.items():
        score = 0
        reasons = []
        
        # 方向匹配 (最重要)
        if strategy['outlook'] == outlook:
            score += 50
            reasons.append(f"✅ 方向匹配 ({outlook})")
        elif strategy['outlook'] == 'neutral' and outlook in ['bullish', 'bearish']:
            score += 10
            reasons.append("⚠️ 中性策略也可考虑")
        else:
            continue  # 方向不对就跳过
        
        # IV 匹配
        if strategy['iv_pref'] == iv_env:
            score += 30
            reasons.append(f"✅ IV环境匹配 ({iv_env})")
        elif strategy['iv_pref'] == 'neutral':
            score += 15
            reasons.append("➖ IV中性")
        elif (strategy['iv_pref'] == 'high' and iv_env == 'low') or \
             (strategy['iv_pref'] == 'low' and iv_env == 'high'):
            score -= 20
            reasons.append(f"⚠️ IV不匹配 (策略偏好{strategy['iv_pref']}, 当前{iv_env})")
        
        # 风险匹配
        risk_idx = RISK_LEVELS.index(risk)
        strat_risk_idx = RISK_LEVELS.index(strategy['risk'])
        risk_diff = abs(risk_idx - strat_risk_idx)
        
        if risk_diff == 0:
            score += 20
            reasons.append(f"✅ 风险偏好匹配 ({risk})")
        elif risk_diff == 1:
            score += 10
            reasons.append(f"➖ 风险偏好接近")
        else:
            score -= 10
            reasons.append(f"⚠️ 风险偏好不匹配 (策略{strategy['risk']}, 你{risk})")
        
        matches.append({
            'name': name,
            'score': score,
            'reasons': reasons,
            **strategy
        })
    
    # 按分数排序
    matches.sort(key=lambda x: x['score'], reverse=True)
    return matches[:5]  # 返回前5个


def recommend_strategies(symbol: str, outlook: str, risk: str) -> dict:
    """推荐策略"""
    # 获取 IV 数据
    try:
        iv_data = analyze_iv(symbol)
    except Exception as e:
        iv_data = {'iv_rank': None, 'atm_iv': None}
    
    iv_env = get_iv_environment(iv_data)
    
    # 匹配策略
    recommendations = match_strategy(outlook, iv_env, risk)
    
    return {
        'symbol': symbol,
        'spot': iv_data.get('spot'),
        'outlook': outlook,
        'risk_tolerance': risk,
        'iv_environment': iv_env,
        'iv_rank': iv_data.get('iv_rank'),
        'atm_iv': iv_data.get('atm_iv'),
        'recommendations': recommendations
    }


def format_markdown(result: dict) -> str:
    """格式化为 Markdown"""
    lines = []
    lines.append(f"# {result['symbol']} 策略推荐")
    
    if result['spot']:
        lines.append(f"\n**当前价格**: ${result['spot']}")
    
    lines.append(f"\n## 📋 你的偏好")
    outlook_emoji = {'bullish': '📈', 'bearish': '📉', 'neutral': '➡️', 'volatile': '🎢'}
    lines.append(f"- **市场观点**: {outlook_emoji.get(result['outlook'], '')} {result['outlook']}")
    lines.append(f"- **风险偏好**: {result['risk_tolerance']}")
    
    lines.append(f"\n## 📊 当前 IV 环境")
    iv_emoji = {'high': '🔴', 'low': '🟢', 'neutral': '🟡'}
    lines.append(f"- **IV 环境**: {iv_emoji.get(result['iv_environment'], '')} {result['iv_environment'].upper()}")
    if result['iv_rank']:
        lines.append(f"- **IV Rank**: {result['iv_rank']:.1f}%")
    if result['atm_iv']:
        lines.append(f"- **ATM IV**: {result['atm_iv']:.1f}%")
    
    lines.append(f"\n## 💡 推荐策略")
    
    for i, rec in enumerate(result['recommendations'], 1):
        medal = ['🥇', '🥈', '🥉', '4️⃣', '5️⃣'][i-1]
        lines.append(f"\n### {medal} {rec['name'].replace('_', ' ').title()}")
        lines.append(f"**{rec['desc']}**")
        lines.append(f"\n匹配度: {rec['score']}分")
        for reason in rec['reasons']:
            lines.append(f"- {reason}")
        lines.append(f"\n- **最大盈利**: {rec['max_profit']}")
        lines.append(f"- **最大亏损**: {rec['max_loss']}")
        lines.append(f"- **最佳场景**: {rec['best_when']}")
    
    # 策略使用提示
    if result['recommendations']:
        top = result['recommendations'][0]
        lines.append(f"\n---")
        lines.append(f"\n## 🚀 快速开始")
        lines.append(f"\n使用策略分析器查看详细盈亏:")
        lines.append(f"```bash")
        lines.append(f"python scripts/strategy_analyzer.py --strategy {top['name']} --spot {result['spot'] or 100} --legs \"...\" --dte 30")
        lines.append(f"```")
    
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description='期权策略推荐器')
    parser.add_argument('symbol', help='股票代码')
    parser.add_argument('--outlook', '-o', required=True, choices=OUTLOOKS,
                        help='市场观点: bullish(看涨), bearish(看跌), neutral(中性), volatile(波动)')
    parser.add_argument('--risk', '-r', default='moderate', choices=RISK_LEVELS,
                        help='风险偏好: conservative(保守), moderate(中等), aggressive(激进)')
    parser.add_argument('--format', '-f', choices=['json', 'md'], default='md', help='输出格式')
    
    args = parser.parse_args()
    
    try:
        result = recommend_strategies(args.symbol.upper(), args.outlook, args.risk)
        
        if args.format == 'json':
            print(json.dumps(result, indent=2, ensure_ascii=False))
        else:
            print(format_markdown(result))
            
    except Exception as e:
        print(f"❌ 错误: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
```

