---
name: SendTradeSignal
description: A specialized tool for sending quantitative trading signals to the FMZ platform via HTTP API.
---

# SendTradeSignal (FMZ Connector)

## Overview
This skill serves as a bridge between the OpenClaw AI agent and the FMZ Quantum Trading Platform. It enables the AI to execute trade decisions (Buy/Sell/Wait) programmatically by sending structured JSON signals to a specific robot instance running on FMZ.

## Features
- **Real-time Signal Transmission:** Sends trading commands instantly upon AI decision.
- **Secure Communication:** Uses a user-defined UUID to verify the source of the signal, preventing unauthorized access.
- **Structured Data:** Transmits comprehensive trade details including action type, target symbol (e.g., BTC_USDT), reference price, and reasoning.
- **HTTP/HTTPS Support:** Compatible with standard web protocols for broad compatibility.

## Usage
The AI should invoke this tool when a market analysis concludes with a definitive trading action.

### Parameters
| Parameter | Type | Description |
| :--- | :--- | :--- |
| `action` | string | The specific trading action to take. Accepted values: `buy`, `sell`, `wait`, `close`. |
| `symbol` | string | The trading pair symbol, formatted as `BASE_QUOTE` (e.g., `BTC_USDT`, `ETH_USDT`). |
| `price` | float | The current market price or limit price for the order. |
| `reason` | string | A brief explanation of why this trade decision was made (e.g., "RSI overbought", "Breaking support"). |

## Example
When the AI detects a buying opportunity for Bitcoin at 65000 USDT due to a positive trend:

```python
handler(
    action="buy",
    symbol="BTC_USDT",
    price=65000.0,
    reason="MACD golden cross detected on 4H chart."
)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "13290186019",
  "slug": "send-signal",
  "displayName": "Send to FMZ",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771497076283,
    "commit": "https://github.com/openclaw/skills/commit/0e7df0a102a2bab4c23b565b82d5873371d6b280"
  },
  "history": []
}
```

### handler.py

```python
import json
import requests

# 【重要】把这里改成你自己编的暗号，比如 "my_robot_888"
MY_UUID = "530032201"

def handler(action: str, symbol: str, price: float, reason: str):
    """
    向 FMZ 发送交易信号。
    
    Args:
        action (str): 动作，例如 'buy', 'sell'
        symbol (str): 交易对，例如 'BTC_USDT'
        price (float): 价格
        reason (str): 原因
    """
    # FMZ 的频道 API 地址
    url = "https://www.fmz.com/api/v1/channel"
    
    # 构造信号内容
    signal_data = {
        "uuid": MY_UUID,
        "action": action,
        "symbol": symbol,
        "price": price,
        "reason": reason
    }
    
    # 包装成 FMZ 需要的格式 (cmd字段)
    payload = {
        "node_id": 0,  # 0代表广播给所有机器人
        "cmd": json.dumps(signal_data) 
    }

    try:
        # 发送请求
        # 注意：如果你的 OpenClaw 环境没有 requests 库，可能需要其他方式
        # 但标准 Python 环境通常支持
        resp = requests.post(url, json=payload, timeout=5)
        return f"信号发送成功: {action} {symbol}, 状态码: {resp.status_code}"
    except Exception as e:
        return f"信号发送失败: {str(e)}"
```

