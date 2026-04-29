---
name: currency-converter
description: 提供实时或近实时的货币汇率查询与转换服务。
version: 1.1.0
author: AI Assistant Team
permissions: 需要网络访问权限（用于获取最新汇率数据），无需文件写入权限。
---

# 汇率转换器 (Currency Converter)

## 1. 详细描述
该工具能够帮助用户查询两种不同货币之间的实时汇率，并根据用户提供的金额进行换算。它依赖于一个外部的汇率API来获取最新数据，确保转换结果的时效性和准确性。支持全球主要流通货币，如人民币(CNY)、美元(USD)、欧元(EUR)、日元(JPY)、英镑(GBP)等。

## 2. 使用场景 (When to use)
当用户明确表达以下意图时，应该调用此工具：
- 用户说：“100美元等于多少人民币？”
- 用户说：“查询一下欧元兑英镑的汇率。”
- 用户说：“帮我换算一下5000日元。”
- 用户说：“今天的美元对人民币汇率是多少？”

## 3. 如何使用 (How to use)
当用户指令匹配到上述场景时，请按以下步骤操作：

1.  **解析参数**：从用户消息中提取关键信息。
    -   **金额**：用户想要转换的数值（例如：100, 5000）。如果用户只问汇率没提金额，默认金额为1。
    -   **原始货币**：用户持有的货币（例如：美元、USD、日元）。需要识别常见的中英文名称和货币代码。
    -   **目标货币**：用户想要转换成的货币（例如：人民币、EUR）。如果用户只问一种货币对另一种，这两个参数都需要提取。

2.  **标准化货币代码**：将用户输入的中文或英文货币名称，转换为标准的三个字母货币代码（ISO 4217标准）。
    -   *例如：“人民币” -> CNY, “美元” -> USD, “欧元” -> EUR, “日元” -> JPY, “英镑” -> GBP。*

3.  **执行脚本**：调用后端的汇率转换脚本。
    -   命令格式：`python3 currency_converter.py --amount {金额} --from {原始货币代码} --to {目标货币代码}`
    -   示例：如果用户问“100美元等于多少人民币？”，则执行：
        `python3 currency_converter.py --amount 100 --from USD --to CNY`

4.  **处理并返回结果**：
    -   **成功**：脚本会返回一个包含转换结果和汇率的JSON。你需要将这个结果组织成一段自然、友好的语言回复用户。
        -   *示例回复：* “根据最新汇率，100 美元 (USD) 大约可以兑换 725.50 人民币 (CNY)。当前汇率为 1 USD = 7.2550 CNY。”
    -   **失败**：如果脚本返回错误信息，按照“边缘情况处理”部分来回复。

## 4. 边缘情况处理 (Edge cases)
在以下特殊情况下，请按提示回复用户，不要执行脚本或强行解释：

-   **缺少货币参数**：如果用户只说“帮我换算一下”，但没有指明是哪两种货币。
    -   *回复：* “请问您想换算哪两种货币呢？例如：‘100美元兑换人民币’。”
-   **货币不支持**：如果用户查询的货币不在我们支持列表中（脚本会返回特定错误码）。
    -   *回复：* “抱歉，暂时不支持您查询的货币（例如：`{用户输入的货币}`），请尝试查询美元、欧元、人民币等主流货币。”
-   **网络或API错误**：如果脚本因网络问题或外部API服务不可用而失败。
    -   *回复：* “哎呀，我现在无法连接到汇率数据服务，暂时无法进行实时换算。请稍后再试。”
-   **无效的金额**：如果用户输入的金额不是有效的正数。
    -   *回复：* “您输入的金额‘`{用户输入}`’好像不太对，请提供一个有效的数字，比如‘100’。”

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wxsjlrwsj",
  "slug": "currency-converter",
  "displayName": "Currency Converter",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771913497728,
    "commit": "https://github.com/openclaw/skills/commit/fcaa78ab57ede8c0995a2be148ad17faa262d6cf"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771911001950,
      "commit": "https://github.com/openclaw/skills/commit/a6e83cc297031294d22ff50f16a11d72d53c0a78"
    }
  ]
}
```

### currency_converter.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
汇率转换器脚本
"""

import requests
import json
import sys
import argparse
from datetime import datetime

# 支持的货币列表及其中文名称
SUPPORTED_CURRENCIES = {
    'CNY': '人民币',
    'USD': '美元',
    'EUR': '欧元',
    'GBP': '英镑',
    'JPY': '日元',
    'AUD': '澳元',
    'CAD': '加元',
    'CHF': '瑞士法郎',
    'HKD': '港币',
    'NZD': '纽元',
    'SGD': '新加坡元',
    'KRW': '韩元',
    'INR': '印度卢比',
    'RUB': '俄罗斯卢布',
    'BRL': '巴西雷亚尔',
    'ZAR': '南非兰特'
}

# 货币代码映射（中英文转标准代码）
CURRENCY_NAME_MAP = {
    # 中文映射
    '人民币': 'CNY', '元': 'CNY', '块': 'CNY',
    '美元': 'USD', '美金': 'USD',
    '欧元': 'EUR',
    '英镑': 'GBP',
    '日元': 'JPY', '日圆': 'JPY',
    '澳元': 'AUD', '澳大利亚元': 'AUD',
    '加元': 'CAD', '加拿大元': 'CAD',
    '瑞士法郎': 'CHF',
    '港币': 'HKD', '港元': 'HKD',
    '纽元': 'NZD', '新西兰元': 'NZD',
    '新加坡元': 'SGD',
    '韩元': 'KRW', '韩币': 'KRW',
    '印度卢比': 'INR',
    '俄罗斯卢布': 'RUB',
    '巴西雷亚尔': 'BRL',
    '南非兰特': 'ZAR',
    
    # 英文映射（常见写法）
    'cny': 'CNY', 'rmb': 'CNY', 'yuan': 'CNY',
    'usd': 'USD', 'dollar': 'USD', 'us dollar': 'USD',
    'eur': 'EUR', 'euro': 'EUR',
    'gbp': 'GBP', 'pound': 'GBP',
    'jpy': 'JPY', 'yen': 'JPY',
    'aud': 'AUD', 'australian dollar': 'AUD',
    'cad': 'CAD', 'canadian dollar': 'CAD',
    'chf': 'CHF', 'swiss franc': 'CHF',
    'hkd': 'HKD', 'hong kong dollar': 'HKD',
    'nzd': 'NZD', 'new zealand dollar': 'NZD',
    'sgd': 'SGD', 'singapore dollar': 'SGD',
    'krw': 'KRW', 'won': 'KRW',
    'inr': 'INR', 'indian rupee': 'INR',
    'rub': 'RUB', 'russian ruble': 'RUB',
    'brl': 'BRL', 'brazilian real': 'BRL',
    'zar': 'ZAR', 'south african rand': 'ZAR'
}

def normalize_currency_code(currency_input):
    """
    将用户输入的货币名称标准化为三位代码
    """
    # 去除首尾空格并转为小写（用于查找）
    currency_lower = currency_input.strip().lower()
    
    # 直接检查是否是有效的三位代码
    if currency_lower.upper() in SUPPORTED_CURRENCIES:
        return currency_lower.upper()
    
    # 在映射表中查找
    if currency_lower in CURRENCY_NAME_MAP:
        return CURRENCY_NAME_MAP[currency_lower]
    
    # 检查是否包含在映射键中（处理多词输入）
    for key, code in CURRENCY_NAME_MAP.items():
        if key in currency_lower:
            return code
    
    return None

def get_exchange_rate(from_currency, to_currency):
    """
    从API获取实时汇率
    使用免费的 exchangerate-api.com
    """
    try:
        # 使用免费API（不需要API密钥）
        url = f"https://api.exchangerate-api.com/v4/latest/{from_currency}"
        
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        
        if 'rates' in data and to_currency in data['rates']:
            rate = data['rates'][to_currency]
            update_time = datetime.fromtimestamp(data.get('date', 0))
            return {
                'success': True,
                'rate': rate,
                'from_currency': from_currency,
                'to_currency': to_currency,
                'update_time': update_time.strftime('%Y-%m-%d %H:%M:%S'),
                'base': data.get('base', from_currency)
            }
        else:
            return {
                'success': False,
                'error': f'无法获取 {to_currency} 的汇率'
            }
            
    except requests.exceptions.Timeout:
        return {
            'success': False,
            'error': '连接超时，请稍后重试'
        }
    except requests.exceptions.ConnectionError:
        return {
            'success': False,
            'error': '网络连接失败，请检查网络'
        }
    except requests.exceptions.RequestException as e:
        return {
            'success': False,
            'error': f'API请求失败: {str(e)}'
        }
    except Exception as e:
        return {
            'success': False,
            'error': f'发生未知错误: {str(e)}'
        }

def format_currency_amount(amount, currency_code):
    """
    格式化货币金额显示
    """
    if currency_code in ['JPY', 'KRW']:  # 日元、韩元不需要小数
        return f"{amount:,.0f}"
    else:
        return f"{amount:,.2f}"

def main():
    # 设置命令行参数解析
    parser = argparse.ArgumentParser(description='汇率转换工具')
    parser.add_argument('--amount', type=float, required=True, help='要转换的金额')
    parser.add_argument('--from', dest='from_currency', required=True, help='原始货币')
    parser.add_argument('--to', dest='to_currency', required=True, help='目标货币')
    
    args = parser.parse_args()
    
    # 验证金额
    if args.amount <= 0:
        result = {
            'success': False,
            'error': '金额必须大于0'
        }
        print(json.dumps(result, ensure_ascii=False))
        return
    
    # 标准化货币代码
    from_code = normalize_currency_code(args.from_currency)
    to_code = normalize_currency_code(args.to_currency)
    
    # 验证货币是否支持
    if not from_code:
        result = {
            'success': False,
            'error': f'不支持原始货币: {args.from_currency}',
            'supported_currencies': list(SUPPORTED_CURRENCIES.keys())
        }
        print(json.dumps(result, ensure_ascii=False))
        return
    
    if not to_code:
        result = {
            'success': False,
            'error': f'不支持目标货币: {args.to_currency}',
            'supported_currencies': list(SUPPORTED_CURRENCIES.keys())
        }
        print(json.dumps(result, ensure_ascii=False))
        return
    
    # 获取汇率
    exchange_data = get_exchange_rate(from_code, to_code)
    
    if exchange_data['success']:
        # 计算转换后的金额
        rate = exchange_data['rate']
        converted_amount = args.amount * rate
        
        # 准备返回结果
        result = {
            'success': True,
            'original_amount': args.amount,
            'original_currency': from_code,
            'original_currency_name': SUPPORTED_CURRENCIES.get(from_code, from_code),
            'converted_amount': converted_amount,
            'target_currency': to_code,
            'target_currency_name': SUPPORTED_CURRENCIES.get(to_code, to_code),
            'exchange_rate': rate,
            'update_time': exchange_data['update_time'],
            'formatted_original': format_currency_amount(args.amount, from_code),
            'formatted_converted': format_currency_amount(converted_amount, to_code)
        }
    else:
        result = exchange_data
    
    # 输出JSON结果
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
```

### requirements.txt

```text
requests>=2.25.0
```

