---
name: balance-checker
description: 查询 AI API 服务商的余额（DeepSeek、Moonshot/Kimi、火山引擎）。当用户说"查余额"、"还有多少额度"、"余额多少"时自动触发。
---

# Balance Checker Skill

一次查询所有 AI API 服务商的余额。

## 支持的服务商

| 服务商 | 查询方式 | 环境变量 |
|--------|----------|----------|
| DeepSeek | REST API | `DEEPSEEK_API_KEY` |
| Moonshot/Kimi | REST API | `MOONSHOT_API_KEY` |
| 火山引擎 | Python SDK | `VOLCENGINE_ACCESS_KEY` + `VOLCENGINE_SECRET_KEY` |

## 触发关键词

- "查余额"
- "还有多少额度"
- "余额多少"
- "看看余额"
- "API 余额"

## 安装

火山引擎查询需要 Python SDK，首次使用请运行：

```bash
cd ~/.openclaw/skills/balance-checker
./setup_volcengine.sh
```

## 配置

### 环境变量（推荐）

```bash
export DEEPSEEK_API_KEY=sk-xxx
export MOONSHOT_API_KEY=sk-xxx
export VOLCENGINE_ACCESS_KEY=AKLTxxx
export VOLCENGINE_SECRET_KEY=xxx
```

### OpenClaw 配置

在 `~/.openclaw/openclaw.json` 的 `env` 部分添加上述环境变量。

## 输出示例

```
🔍 正在查询 API 余额...

💰 DeepSeek 余额
- 总余额: 304.54 CNY
- 赠金余额: 0.00 CNY
- 充值余额: 304.54 CNY
- 状态: 可用 ✅

🌙 Moonshot/Kimi 余额
- 可用余额: 450.79 CNY
- 现金余额: 450.79 CNY
- 代金券余额: 0 CNY

🌋 火山引擎余额
- 可用余额: 86.68 CNY
- 现金余额: 86.68 CNY

✅ 余额查询完成
```

## 文件结构

```
balance-checker/
├── SKILL.md              # Skill 描述
├── check_balance.sh      # 主入口脚本
├── query_balance.py      # 火山引擎查询（Python）
├── setup_volcengine.sh   # 火山引擎 SDK 安装脚本
└── venv/                 # Python 虚拟环境（自动创建）
```

## API 文档

- DeepSeek: https://api-docs.deepseek.com/zh-cn/api/get-user-balance
- Moonshot: https://platform.moonshot.cn/docs/api-reference#user-balance
- 火山引擎: https://www.volcengine.com/docs/6269/1593138

## [Additional Markdown]

### README.md

# Balance Checker Skill

一次查询所有 AI API 服务商的余额。支持 DeepSeek、Moonshot/Kimi、火山引擎。

## 功能

当你对 agent 说「查余额」「余额多少」「还有多少额度」时，自动查询并汇总所有平台的 API 余额。

```
🔍 正在查询 API 余额...

💰 DeepSeek 余额
- 总余额: 304.54 CNY
- 状态: 可用 ✅

🌙 Moonshot/Kimi 余额
- 可用余额: 450.79 CNY

🌋 火山引擎余额
- 可用余额: 86.68 CNY

✅ 余额查询完成
```

## 安装

### 方法 1：ClawdHub（推荐）

```bash
clawdhub install balance-checker
```

> 如果没有安装 ClawdHub CLI：`npm i -g clawdhub`

### 方法 2：从 GitHub 安装

```bash
# 克隆仓库
git clone https://github.com/silicondawn/openclaw-skills.git /tmp/openclaw-skills

# 复制 skill
cp -r /tmp/openclaw-skills/balance-checker ~/.openclaw/skills/
```

### 安装火山引擎依赖（可选）

如果你使用火山引擎，需要安装 Python SDK：

```bash
cd ~/.openclaw/skills/balance-checker && ./setup_volcengine.sh
```

## 配置

在 OpenClaw 配置文件 `~/.openclaw/openclaw.json` 的 `env` 部分添加 API 密钥：

```json
{
  "env": {
    "DEEPSEEK_API_KEY": "sk-xxx",
    "MOONSHOT_API_KEY": "sk-xxx",
    "VOLCENGINE_ACCESS_KEY": "AKLTxxx",
    "VOLCENGINE_SECRET_KEY": "xxx"
  }
}
```

> **说明**：
> - DeepSeek 和 Moonshot 只需要 API Key
> - 火山引擎需要 AK/SK（从[控制台](https://console.volcengine.com/iam/keymanage/)获取）
> - 只配置你使用的平台即可，未配置的会跳过

## 支持的平台

| 平台 | 环境变量 | 获取密钥 |
|------|----------|----------|
| DeepSeek | `DEEPSEEK_API_KEY` | [platform.deepseek.com](https://platform.deepseek.com/) |
| Moonshot/Kimi | `MOONSHOT_API_KEY` | [platform.moonshot.cn](https://platform.moonshot.cn/) |
| 火山引擎 | `VOLCENGINE_ACCESS_KEY` + `VOLCENGINE_SECRET_KEY` | [console.volcengine.com](https://console.volcengine.com/iam/keymanage/) |

## 文件结构

```
balance-checker/
├── SKILL.md              # OpenClaw skill 描述文件
├── README.md             # 本文档
├── check_balance.sh      # 主入口脚本
├── query_balance.py      # 火山引擎查询模块
├── setup_volcengine.sh   # 火山引擎 SDK 安装脚本
└── venv/                 # Python 虚拟环境（安装后生成）
```

## 常见问题

### Q: 火山引擎查询失败？

运行安装脚本：
```bash
cd ~/.openclaw/skills/balance-checker && ./setup_volcengine.sh
```

### Q: 只想查某一个平台？

直接问 agent 具体平台，比如「DeepSeek 余额多少」。或者只配置你想查的平台的 API Key。

### Q: API Key 安全吗？

密钥存储在本地 OpenClaw 配置文件中，不会上传到任何地方。skill 代码不包含任何硬编码凭证。

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kyya",
  "slug": "balance-checker",
  "displayName": "Balance Checker",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770199771426,
    "commit": "https://github.com/clawdbot/skills/commit/671d9e1eb5c3d4c2fd400ec0a5cccdfbc10ba8b9"
  },
  "history": []
}
```

### check_balance.sh

```shell
#!/bin/bash

# Balance Checker Script
# 查询 AI API 服务商余额（DeepSeek、Moonshot、火山引擎）

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "🔍 正在查询 API 余额..."

# DeepSeek 余额查询
if [ -n "$DEEPSEEK_API_KEY" ]; then
    echo ""
    echo "💰 DeepSeek 余额"
    DEEPSEEK_RESULT=$(curl -s "https://api.deepseek.com/user/balance" \
        -H "Authorization: Bearer $DEEPSEEK_API_KEY" \
        -H "Content-Type: application/json" 2>/dev/null)
    
    if echo "$DEEPSEEK_RESULT" | grep -q "is_available"; then
        IS_AVAILABLE=$(echo "$DEEPSEEK_RESULT" | grep -o '"is_available":[^,]*' | cut -d: -f2 | tr -d ' ')
        TOTAL_BALANCE=$(echo "$DEEPSEEK_RESULT" | grep -o '"total_balance":"[^"]*"' | cut -d'"' -f4)
        GRANTED_BALANCE=$(echo "$DEEPSEEK_RESULT" | grep -o '"granted_balance":"[^"]*"' | cut -d'"' -f4)
        TOPPED_UP_BALANCE=$(echo "$DEEPSEEK_RESULT" | grep -o '"topped_up_balance":"[^"]*"' | cut -d'"' -f4)
        CURRENCY=$(echo "$DEEPSEEK_RESULT" | grep -o '"currency":"[^"]*"' | cut -d'"' -f4)
        
        echo "- 总余额: $TOTAL_BALANCE $CURRENCY"
        echo "- 赠金余额: $GRANTED_BALANCE $CURRENCY"
        echo "- 充值余额: $TOPPED_UP_BALANCE $CURRENCY"
        if [ "$IS_AVAILABLE" = "true" ]; then
            echo "- 状态: 可用 ✅"
        else
            echo "- 状态: 不可用 ❌"
        fi
    else
        echo "- 查询失败: $DEEPSEEK_RESULT"
    fi
else
    echo ""
    echo "⚠️  DeepSeek: API Key 未设置"
fi

# Moonshot/Kimi 余额查询
if [ -n "$MOONSHOT_API_KEY" ]; then
    echo ""
    echo "🌙 Moonshot/Kimi 余额"
    MOONSHOT_RESULT=$(curl -s "https://api.moonshot.cn/v1/users/me/balance" \
        -H "Authorization: Bearer $MOONSHOT_API_KEY" 2>/dev/null)
    
    if echo "$MOONSHOT_RESULT" | grep -q "available_balance"; then
        AVAILABLE_BALANCE=$(echo "$MOONSHOT_RESULT" | grep -o '"available_balance":[^,]*' | cut -d: -f2 | tr -d ' ')
        CASH_BALANCE=$(echo "$MOONSHOT_RESULT" | grep -o '"cash_balance":[^,]*' | cut -d: -f2 | tr -d ' ')
        VOUCHER_BALANCE=$(echo "$MOONSHOT_RESULT" | grep -o '"voucher_balance":[^,]*' | cut -d: -f2 | tr -d ' ')
        
        echo "- 可用余额: $AVAILABLE_BALANCE CNY"
        echo "- 现金余额: $CASH_BALANCE CNY"
        echo "- 代金券余额: $VOUCHER_BALANCE CNY"
    else
        echo "- 查询失败: $MOONSHOT_RESULT"
    fi
else
    echo ""
    echo "⚠️  Moonshot: API Key 未设置"
fi

# 火山引擎余额查询
if [ -n "$VOLCENGINE_ACCESS_KEY" ] && [ -n "$VOLCENGINE_SECRET_KEY" ]; then
    echo ""
    echo "🌋 火山引擎余额"
    
    # 检查 venv 是否存在
    if [ -d "$SCRIPT_DIR/venv" ]; then
        source "$SCRIPT_DIR/venv/bin/activate"
        python3 "$SCRIPT_DIR/query_balance.py" --quiet 2>/dev/null || echo "- 查询失败（请运行 setup_volcengine.sh 安装依赖）"
        deactivate 2>/dev/null || true
    else
        echo "- 需要先运行 setup_volcengine.sh 安装 Python 依赖"
    fi
else
    echo ""
    echo "⚠️  火山引擎: AK/SK 未设置"
fi

echo ""
echo "✅ 余额查询完成"
```

### query_balance.py

```python
#!/usr/bin/env python3
"""
火山引擎余额查询脚本
从 OpenClaw 配置或环境变量读取 AK/SK，查询余额信息
"""

import os
import sys
import json
import argparse
from pathlib import Path

def get_config_path():
    """获取 OpenClaw 配置文件路径"""
    home = Path.home()
    config_paths = [
        home / ".openclaw" / "openclaw.json",
        home / ".openclaw" / "clawdbot.json",
    ]
    
    for path in config_paths:
        if path.exists():
            return path
    return None

def get_credentials_from_config():
    """从 OpenClaw 配置中获取火山引擎凭证"""
    config_path = get_config_path()
    if not config_path:
        return None, None
    
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
        
        # 尝试从 env 配置获取
        if 'env' in config:
            env_config = config['env']
            access_key = env_config.get('VOLCENGINE_ACCESS_KEY')
            secret_key = env_config.get('VOLCENGINE_SECRET_KEY')
            if access_key and secret_key:
                return access_key, secret_key
        
    except Exception:
        pass
    
    return None, None

def get_credentials():
    """获取火山引擎凭证，优先从环境变量，然后从配置"""
    # 1. 从环境变量获取
    access_key = os.getenv('VOLCENGINE_ACCESS_KEY')
    secret_key = os.getenv('VOLCENGINE_SECRET_KEY')
    
    if access_key and secret_key:
        return access_key, secret_key
    
    # 2. 从 OpenClaw 配置获取
    return get_credentials_from_config()

def query_balance(access_key, secret_key):
    """查询火山引擎余额"""
    try:
        import volcenginesdkbilling
        import volcenginesdkcore
        from volcenginesdkcore.rest import ApiException
    except ImportError:
        return None
    
    try:
        configuration = volcenginesdkcore.Configuration()
        configuration.ak = access_key
        configuration.sk = secret_key
        configuration.region = "cn-beijing"
        
        api_client = volcenginesdkcore.ApiClient(configuration)
        api_instance = volcenginesdkbilling.BILLINGApi(api_client)
        request = volcenginesdkbilling.QueryBalanceAcctRequest()
        response = api_instance.query_balance_acct(request)
        
        return response
        
    except Exception:
        return None

def format_balance(response, quiet=False):
    """格式化余额响应"""
    if not response:
        return "无法获取余额信息"
    
    if hasattr(response, 'to_dict'):
        result = response.to_dict()
    elif isinstance(response, dict):
        result = response
    else:
        result = response

    def get_val(obj, key):
        if isinstance(obj, dict):
            return obj.get(key)
        return getattr(obj, key, None)
    
    if quiet:
        # 简洁输出，适合嵌入到 balance-checker
        lines = []
        if get_val(result, 'available_balance') is not None:
            lines.append(f"- 可用余额: {get_val(result, 'available_balance')} CNY")
        if get_val(result, 'cash_balance') is not None:
            lines.append(f"- 现金余额: {get_val(result, 'cash_balance')} CNY")
        if get_val(result, 'freeze_amount') is not None and float(get_val(result, 'freeze_amount') or 0) > 0:
            lines.append(f"- 冻结金额: {get_val(result, 'freeze_amount')} CNY")
        return "\n".join(lines)
    
    # 完整输出
    output_lines = []
    output_lines.append("💰 火山引擎余额")
    output_lines.append("=" * 30)
    
    balance_info = []
    if get_val(result, 'available_balance') is not None:
        balance_info.append(("可用余额", f"{get_val(result, 'available_balance')} CNY"))
    if get_val(result, 'cash_balance') is not None:
        balance_info.append(("现金余额", f"{get_val(result, 'cash_balance')} CNY"))
    if get_val(result, 'freeze_amount') is not None:
        balance_info.append(("冻结金额", f"{get_val(result, 'freeze_amount')} CNY"))
    if get_val(result, 'credit_limit') is not None:
        balance_info.append(("信控额度", f"{get_val(result, 'credit_limit')} CNY"))
    if get_val(result, 'arrears_balance') is not None:
        balance_info.append(("欠费金额", f"{get_val(result, 'arrears_balance')} CNY"))
    
    max_label_len = max(len(label) for label, _ in balance_info) if balance_info else 0
    for label, value in balance_info:
        padding = " " * (max_label_len - len(label))
        output_lines.append(f"{label}:{padding} {value}")
    
    output_lines.append("")
    output_lines.append("💡 可用余额 = (现金余额 - 冻结金额) + 信控额度 - 欠费金额")
    
    return "\n".join(output_lines)

def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='查询火山引擎余额')
    parser.add_argument('--verbose', '-v', action='store_true', help='显示详细信息')
    parser.add_argument('--quiet', '-q', action='store_true', help='简洁输出（用于嵌入其他脚本）')
    args = parser.parse_args()
    
    if not args.quiet:
        print("火山引擎余额查询工具")
        print("=" * 50)
    
    access_key, secret_key = get_credentials()
    
    if not access_key or not secret_key:
        if args.quiet:
            print("- 查询失败: AK/SK 未配置")
        else:
            print("\n错误: 无法获取火山引擎凭证")
            print("\n配置方法:")
            print("1. 设置环境变量:")
            print("   export VOLCENGINE_ACCESS_KEY=你的AccessKey ID")
            print("   export VOLCENGINE_SECRET_KEY=你的AccessKey Secret")
            print("\n2. 或在 OpenClaw 配置文件 env 中添加")
            print("\n获取 AK/SK: https://console.volcengine.com/iam/keymanage/")
        sys.exit(1)
    
    if args.verbose:
        print(f"使用 AccessKey: {access_key[:8]}...")
    
    if not args.quiet:
        print("正在查询...")
    
    response = query_balance(access_key, secret_key)
    
    if response:
        formatted = format_balance(response, quiet=args.quiet)
        if args.quiet:
            print(formatted)
        else:
            print("\n" + formatted)
        
        if args.verbose:
            print("\n" + "=" * 50)
            print("原始响应:")
            print(response)
    else:
        if args.quiet:
            print("- 查询失败")
        else:
            print("\n查询失败，请检查网络连接和凭证是否正确")
        sys.exit(1)

if __name__ == "__main__":
    main()
```

### setup_volcengine.sh

```shell
#!/bin/bash
# 火山引擎余额查询 Skill 安装脚本

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "安装火山引擎余额查询 Skill..."
echo "=============================="

# 检查 Python3
if ! command -v python3 &> /dev/null; then
    echo "错误: 需要 Python3，请先安装 Python3"
    exit 1
fi

# 检查 pip
if ! command -v pip &> /dev/null; then
    echo "警告: pip 未安装，尝试安装 pip..."
    python3 -m ensurepip --upgrade || {
        echo "错误: 无法安装 pip，请手动安装"
        exit 1
    }
fi

# 创建虚拟环境
echo "创建 Python 虚拟环境..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "虚拟环境创建成功"
else
    echo "虚拟环境已存在，跳过创建"
fi

# 激活虚拟环境并安装依赖
echo "安装依赖..."
source venv/bin/activate
pip install --upgrade pip
pip install volcengine-python-sdk

# 检查安装是否成功
if python3 -c "import volcenginesdkbilling" &> /dev/null; then
    echo "✅ 火山引擎 SDK 安装成功"
else
    echo "❌ 火山引擎 SDK 安装失败"
    exit 1
fi

# 设置脚本权限
chmod +x volcengine_balance.sh
chmod +x setup.sh

echo ""
echo "✅ 安装完成！"
echo ""
echo "下一步：配置火山引擎 AK/SK"
echo "=============================="
echo "1. 获取 AK/SK: https://console.volcengine.com/iam/keymanage/"
echo "2. 配置方法（任选其一）："
echo ""
echo "   方法1 - 环境变量："
echo "   export VOLCENGINE_ACCESS_KEY='你的AccessKey ID'"
echo "   export VOLCENGINE_SECRET_KEY='你的AccessKey Secret'"
echo ""
echo "   方法2 - OpenClaw 配置："
echo "   在 ~/.openclaw/openclaw.json 的 'env' 部分添加："
echo '   "VOLCENGINE_ACCESS_KEY": "你的AccessKey ID",'
echo '   "VOLCENGINE_SECRET_KEY": "你的AccessKey Secret"'
echo ""
echo "3. 测试："
echo "   ./volcengine_balance.sh"
echo ""
```

