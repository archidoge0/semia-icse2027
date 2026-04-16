---
name: d4-world-boss
description: 暗黑4世界BOSS刷新时间查询。使用 @D4世界boss 或询问暗黑4世界boss时触发。自动获取踩蘑菇地图的世界BOSS刷新时间，并询问是否设置定时提醒。
---

暗黑4世界BOSS查询

## 使用方式

**触发方式**：
- `@D4世界boss`
- `暗黑4世界boss`
- `D4世界boss刷新时间`

**执行**：
```bash
cd ~/.openclaw/skills/d4-world-boss && python3 scripts/fetch_boss.py
```

## 输出格式

**BOSS 即将刷新时**：
```
🔥 暗黑4 世界BOSS

【当前BOSS】"诅咒之金"贪魔
【状态】🔄 刷新倒计时
【倒计时】30分19秒

📊 数据来源: https://map.caimogu.cc/d4.html

💡 需要设置刷新提醒吗？
```

**BOSS 正在出现时**：
```
🔥 暗黑4 世界BOSS

【当前BOSS】"诅咒之金"贪魔
【状态】⚔️ BOSS已出现，战斗中
【倒计时】12分12秒

📊 数据来源: https://map.caimogu.cc/d4.html

⚠️ BOSS正在出现中，无需设置提醒
```

## 定时提醒逻辑

- **刷新倒计时/等待出现**：显示"需要设置刷新提醒吗？"
- **正在出现**：显示"BOSS正在出现中，无需设置提醒"
- 避免在BOSS已出现时设置无意义的提醒

## 定时提醒

查询后询问用户是否需要设置定时提醒。如果需要，使用 cron 工具在刷新前提醒：

- 提醒时间：预计刷新前 15 分钟
- 消息示例："🔥 暗黑4 世界BOSS 即将刷新！预计时间：2026-02-09 14:30"

## [Additional Markdown]

### skill.md

---
name: d4-world-boss
description: 暗黑4世界BOSS刷新时间查询。使用 @D4世界boss 或询问暗黑4世界boss时触发。自动获取踩蘑菇地图的世界BOSS刷新时间，并询问是否设置定时提醒。
---

暗黑4世界BOSS查询

## 使用方式

**触发方式**：
- `@D4世界boss`
- `暗黑4世界boss`
- `D4世界boss刷新时间`

**执行**：
```bash
cd ~/.openclaw/skills/d4-world-boss && python3 scripts/fetch_boss.py
```

## 输出格式

```
🔥 暗黑4 世界BOSS

【当前BOSS】"诅咒之金"贪魔
【状态】🔄 刷新倒计时
【刷新倒计时】30分19秒

📊 数据来源: https://map.caimogu.cc/d4.html
```

**注意**：网站仅显示可信的倒计时数据，预计刷新时间可能不准确，以倒计时为准。

## 定时提醒

查询后询问用户是否需要设置定时提醒。如果需要，使用 cron 工具在刷新前提醒：

- 提醒时间：预计刷新前 15 分钟
- 消息示例："🔥 暗黑4 世界BOSS 即将刷新！预计时间：2026-02-09 14:30"


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "crazzies",
  "slug": "d4-world-boss",
  "displayName": "D4 World Boss Tracker",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1770607194445,
    "commit": "https://github.com/openclaw/skills/commit/e61ab46f6851764dbdda6ebc179562c55ffb22d3"
  },
  "history": []
}
```

### scripts/fetch_boss.py

```python
#!/usr/bin/env python3
"""暗黑4世界BOSS刷新时间查询"""

import json, re, sys, subprocess

URL = "https://map.caimogu.cc/d4.html"

def fetch_data():
    try:
        r = subprocess.run(["curl", "-s", "-L", URL], capture_output=True, text=True, timeout=30)
        return r.stdout
    except:
        return None

def parse_boss_info(html):
    m = re.search(r'window\.d4WorldBoss=({[^}]+})', html)
    if not m:
        return None
    
    data = json.loads(m.group(1))
    status = data.get("status", "")
    name = data.get("name", "")
    countdown_sec = data.get("time", 0)
    next_time = data.get("tsn", 0)
    
    # 格式化倒计时
    hours = countdown_sec // 3600
    minutes = (countdown_sec % 3600) // 60
    seconds = countdown_sec % 60
    
    if hours > 0:
        countdown_str = f"{hours}小时{minutes}分{seconds}秒"
    elif minutes > 0:
        countdown_str = f"{minutes}分{seconds}秒"
    else:
        countdown_str = f"{seconds}秒"
    
    # 状态描述
    status_map = {
        "colddown": "🔄 刷新倒计时",
        "active": "⚔️ BOSS已出现，战斗中",
        "waiting": "⏳ 等待出现",
        "process": "⚔️ BOSS已出现，战斗中"  # process 表示boss已出现
    }
    status_desc = status_map.get(status, status)
    can_set_reminder = status in ["colddown", "waiting"]  # 只有冷却中/等待中才能设置提醒
    
    return {
        "name": name,
        "status": status_desc,
        "countdown": countdown_str,
        "countdown_sec": countdown_sec,
        "can_set_reminder": can_set_reminder
    }

def output(info, url):
    if not info:
        return "❌ 获取BOSS信息失败，请稍后再试"
    
    lines = []
    lines.append(f"🔥 暗黑4 世界BOSS")
    lines.append(f"")
    lines.append(f"【当前BOSS】{info['name']}")
    lines.append(f"【状态】{info['status']}")
    lines.append(f"【倒计时】{info['countdown']}")
    lines.append(f"")
    lines.append(f"📊 数据来源: {url}")
    
    # 添加提醒提示
    if info.get("can_set_reminder"):
        lines.append(f"")
        lines.append(f"💡 需要设置刷新提醒吗？")
    else:
        lines.append(f"")
        lines.append(f"⚠️ BOSS已出现，无需设置提醒")
    
    return "\n".join(lines)

def main():
    html = fetch_data()
    if not html:
        print("❌ 获取数据失败")
        sys.exit(1)
    
    info = parse_boss_info(html)
    print(output(info, URL))

main()
```

