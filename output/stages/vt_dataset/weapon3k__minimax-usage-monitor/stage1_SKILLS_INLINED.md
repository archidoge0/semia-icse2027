# minimax-usage

Monitor MiniMax Coding Plan usage via API. Check remaining prompts, usage percentage, and reset time.

## Description

This skill provides a command-line tool to query your MiniMax Coding Plan usage through the official API. It displays:
- Total available prompts (based on your subscription)
- Current usage across all time windows
- Remaining prompts
- Time until next reset
- Warning alerts when usage exceeds 80%

## Requirements

- Python 3.8+
- `requests` library
- Windows (for environment variable reading)
- MiniMax Coding Plan subscription
- MiniMax Coding Plan API Key

## Setup

### 1. Get API Key

1. Visit [MiniMax Console](https://platform.minimaxi.com/user-center/payment/coding-plan)
2. Create a new Coding Plan Key
3. Copy the key

### 2. Set Environment Variable

**Windows PowerShell (User-level, permanent):**
```powershell
[System.Environment]::SetEnvironmentVariable("MINIMAX_CODING_KEY", "your-api-key-here", "User")
```

**Windows PowerShell (Session-level, temporary):**
```powershell
$env:MINIMAX_CODING_KEY = "your-api-key-here"
```

**Linux/Mac:**
```bash
export MINIMAX_CODING_KEY="your-api-key-here"
```

### 3. Install Dependencies

```bash
pip install requests
```

## Usage

### Basic Check
```bash
python check_minimax.py
```

### With Notifications
```bash
python check_minimax.py --notify
```

### JSON Output
```bash
python check_minimax.py --json
```

## Output Example

```
=== MiniMax Coding Plan Usage ===
Model: MiniMax-M2
Total Available: 1,500 prompts
Used (all windows): 500 (33.3%)
Remaining: 1,000 prompts (66.7%)
Reset in: 2h 30m
Status: [OK]
```

## Integration

### Add to Heartbeat (OpenClaw)

In your `HEARTBEAT.md`:
```markdown
### MiniMax Usage Check (Hourly)
- Run: python scripts/check_minimax.py --notify
- Alert: Less than 20% remaining
```

### Cron Job (Linux/Mac)

```bash
# Add to crontab
0 * * * * /path/to/check_minimax.py --notify
```

## Technical Details

- API Endpoint: `https://www.minimaxi.com/v1/api/openplatform/coding_plan/remains`
- Auth: Bearer token (Coding Plan API Key)
- **Important**: The API returns `usage_count` as REMAINING prompts, not used!
- Window Calculation: 15 x 5-hour windows (1500 total = 15 × 100 for Plus plan)
  - Total = 1500 prompts
  - Used = 1500 - usage_count
  - Current window = usage_count % 100

## Files

```
minimax-usage/
├── SKILL.md              # This file
├── README.md             # Setup guide
├── check_minimax.py      # Main script
└── requirements.txt       # Python dependencies
```

## License

MIT

## [Additional Markdown]

### README.md

# MiniMax Coding Plan Usage Monitor

Monitor your MiniMax Coding Plan usage via API.

## Quick Start

### 1. Get API Key

1. Visit [MiniMax Console](https://platform.minimaxi.com/user-center/payment/coding-plan)
2. Create a Coding Plan Key
3. Copy the key

### 2. Set Environment Variable

**Windows:**
```powershell
[System.Environment]::SetEnvironmentVariable("MINIMAX_CODING_KEY", "your-key", "User")
```

**Linux/Mac:**
```bash
export MINIMAX_CODING_KEY="your-key"
```

### 3. Run

```bash
pip install requests
python check_minimax.py
```

## Commands

```bash
# Basic usage
python check_minimax.py

# With alerts
python check_minimax.py --notify

# JSON output
python check_minimax.py --json
```

## Requirements

- Python 3.8+
- requests

## Integration

Add to OpenClaw HEARTBEAT.md:
```markdown
### MiniMax Usage (Hourly)
- Run: python check_minimax.py --notify
```

### SETUP.md

# MiniMax Coding Plan 用量监控 - 环境配置指南

本工具用于监控 MiniMax Coding Plan 的用量情况。

## 前置要求

1. MiniMax Coding Plan 订阅
2. Windows 10/11 系统

---

## 步骤 1: 获取 API Key

1. 访问 [MiniMax 控制台](https://platform.minimaxi.com/user-center/payment/coding-plan)
2. 登录您的账户
3. 点击 **创建 Coding Plan Key** (或 "创建新的 API Key")
4. 复制生成的 Key

---

## 步骤 2: 设置环境变量

### 方法 A: PowerShell (推荐)

**临时生效 (当前终端)：**
```powershell
$env:MINIMAX_CODING_KEY = "您的API Key"
```

**永久生效 (用户级)：**
```powershell
[System.Environment]::SetEnvironmentVariable("MINIMAX_CODING_KEY", "您的API Key", "User")
```

### 方法 B: 图形界面

1. 按 `Win + R`，输入 `sysdm.cpl`，回车
2. 切换到 **高级** 选项卡
3. 点击 **环境变量**
4. 在 **用户变量** 区点击 **新建**
5. 填写：
   - 变量名：`MINIMAX_CODING_KEY`
   - 变量值：您的 API Key
6. 点击确定保存

---

## 步骤 3: 验证配置

打开 PowerShell，运行：

```powershell
python scripts/check_minimax.py
```

如果配置正确，将显示类似：

```
=== MiniMax Coding Plan Usage ===
Model: MiniMax-M2
Total Available: 1500 prompts
Used (all windows): 500 (33.3%)
Remaining: 1000 prompts (66.7%)
Reset in: 4h 30m
Status: [OK]
```

---

## 故障排除

### "API Key not found"

确保：
1. 环境变量已正确设置
2. 已重新打开 PowerShell 窗口（环境变量更新后需要）

### "API error: 401"

API Key 可能已过期或无效，请到后台重新生成。

---

## 安全说明

- API Key 存储在您的本地环境变量中，不会写入任何配置文件
- 请勿将 API Key 分享给他人
- 定期更换 API Key 以确保安全


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "weapon3k",
  "slug": "minimax-usage-monitor",
  "displayName": "Minimax Usage",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771920545731,
    "commit": "https://github.com/openclaw/skills/commit/b062f9e806a59fcb439d5ea5e2d7d83f14b12d74"
  },
  "history": []
}
```

### check_minimax.py

```python
#!/usr/bin/env python3
"""
MiniMax Coding Plan 用量监控脚本
用法: python check_minimax.py [--notify]
"""
import os
import sys
import json
import argparse
from datetime import datetime

# Windows 注册表读取
try:
    import winreg
    key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Environment", 0, winreg.KEY_READ)
    value, _ = winreg.QueryValueEx(key, "MINIMAX_CODING_KEY")
    winreg.CloseKey(key)
    os.environ["MINIMAX_CODING_KEY"] = value
except:
    pass

API_KEY = os.environ.get("MINIMAX_CODING_KEY")
if not API_KEY:
    print("[ERROR] MINIMAX_CODING_KEY not found in environment")
    print("[ERROR] Please set your API key first. See: MINIMAX_SETUP.md")
    sys.exit(1)


# 配置参数
WINDOWS_COUNT = 15  # 15个5小时窗口 = 1500/100 (Plus套餐)
PROMPTS_PER_WINDOW = 100  # Plus套餐


def check_usage():
    """查询 Coding Plan 用量"""
    import requests
    
    url = "https://www.minimaxi.com/v1/api/openplatform/coding_plan/remains"
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    
    r = requests.get(url, headers=headers)
    
    if r.status_code != 200:
        return {"error": f"API error: {r.status_code}", "detail": r.text}
    
    data = r.json()
    model_data = data.get("model_remains", [{}])[0]
    
    total_count = model_data.get("current_interval_total_count", 0)
    usage_count = model_data.get("current_interval_usage_count", 0)
    remains_time_ms = model_data.get("remains_time", 0)
    
    # 计算实际用量
    # usage_count 是当前剩余可用prompts (不是已用!)
    # total_count 是总窗口量 (1500 = 15窗口 × 100)
    remaining_in_all_windows = usage_count  # 剩余总量
    used_in_all_windows = total_count - usage_count  # 已用总量
    
    # 当前窗口的用量
    current_window_used = PROMPTS_PER_WINDOW - (usage_count % PROMPTS_PER_WINDOW)  # 当前窗口已用
    current_window_remaining = usage_count % PROMPTS_PER_WINDOW  # 当前窗口剩余
    
    # 转换时间
    remains_minutes = remains_time_ms // 60000
    remains_hours = remains_minutes // 60
    remains_mins = remains_minutes % 60
    
    return {
        "api_total": total_count,
        "api_remaining": usage_count,
        "total_prompts": total_count,
        "used": used_in_all_windows,
        "remaining": remaining_in_all_windows,
        "percentage": round(used_in_all_windows / total_count * 100, 1) if total_count > 0 else 0,
        "current_window_used": current_window_used,
        "current_window_remaining": current_window_remaining,
        "reset_in": f"{remains_hours}h {remains_mins}m" if remains_hours > 0 else f"{remains_mins}m",
        "reset_timestamp": datetime.now().timestamp() + remains_time_ms/1000,
        "model": model_data.get("model_name", "Unknown")
    }


def format_message(usage: dict, notify: bool = False) -> str:
    """格式化输出消息"""
    if "error" in usage:
        return f"[ERROR] Query failed: {usage['error']}"
    
    pct = usage["percentage"]
    remaining = usage["remaining"]
    total = usage["total_prompts"]
    window_rem = usage["current_window_remaining"]
    window_used = usage["current_window_used"]
    
    # 警告阈值 (剩余20%)
    warning = remaining < total * 0.2
    critical = remaining < total * 0.1
    
    status = "[CRITICAL]" if critical else ("[WARNING]" if warning else "[OK]")
    
    msg = f"""=== MiniMax Coding Plan Usage ===
Model: {usage['model']}
Total: {total:,} prompts
Used: {usage['used']:,} ({pct}%)
Remaining: {remaining:,} ({100-pct}%)

Current Window (5h):
  Used: {window_used} / {PROMPTS_PER_WINDOW}
  Remaining: {window_rem} / {PROMPTS_PER_WINDOW}

Reset in: {usage['reset_in']}
Status: {status}
"""
    if notify and warning:
        msg += "\n[WARNING] Less than 20% remaining in total!"
    if notify and critical:
        msg += "\n[CRITICAL] Less than 10% remaining!"
    
    return msg


def main():
    parser = argparse.ArgumentParser(description="MiniMax Coding Plan Usage Monitor")
    parser.add_argument("--notify", action="store_true", help="Show notification messages")
    parser.add_argument("--json", action="store_true", help="JSON output")
    args = parser.parse_args()
    
    usage = check_usage()
    
    if args.json:
        print(json.dumps(usage, indent=2, ensure_ascii=False))
    else:
        print(format_message(usage, args.notify))


if __name__ == "__main__":
    main()
```

### requirements.txt

```text
requests>=2.28.0
```

