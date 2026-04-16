---
name: dnfm-tracker
description: DNFM 周本进度追踪。用于查询/更新新超越本、老超越本、周本、雷龙、团本进度。支持周五自动重置新超越本等刷新逻辑。支持自定义总量和启用/禁用副本。自动从 /root/.openclaw/workspace/dnfm-tracker/progress.json 读写数据。
---

# DNFM 周本追踪

## 快速使用

**查询进度：**
```
tracker.py --status
```

**更新进度：**
```
tracker.py --update <事件> <数量>
```

## 可用事件

| 输入 | 默认总量 | 刷新日 |
|------|---------|--------|
| 新超越本 | 5 | 周五 |
| 老超越本 | 10 | 周三 |
| 周本 | 10 | 周三 |
| 雷龙 | 18 | 周一 |
| 团本 | 16 | 周一 |

## 常用命令

**显示进度：**
```
tracker.py              # 简洁进度
tracker.py --status     # 详细进度
tracker.py --config     # 查看配置
tracker.py --events     # 查看所有可用事件
```

**更新进度：**
```
tracker.py --update 老超越本 7
# ✅ 老超越本: 7/10，剩 3 个
```

**设置总量（根据你的号数）：**
```
tracker.py --set-total 雷龙 10
# ✅ 雷龙 总量: 18 → 10
```

**启用/禁用副本：**
```
tracker.py --disable 团本   # 禁用团本
tracker.py --enable 团本    # 启用团本
```

## 数据文件

- 进度文件：`/root/.openclaw/workspace/dnfm-tracker/progress.json`
- 配置文件：`/root/.openclaw/workspace/dnfm-tracker/config.json`
- 格式：JSON，自动管理刷新周期重置

## [Additional Markdown]

### docs/MLOL.md

# 掌上英雄联盟 (mlol) JSAPI 文档

## 概述
- 兼容 wgwebbridge.js 和 QTLtools 所有功能
- 新增 HTTP 请求 API
- 新增多账号查询能力
- CDN: `https://mlol-file.qpic.cn/mobile/mlol/js/mlol.js`

## 核心 API

### HTTP 请求
基于 axios 的封装：
```javascript
mlol.http.get(url, config)
mlol.http.post(url, data, config)
```

### 应用操作
```javascript
mlol.openApp({ openScheme, packageName, appDetail })  // 打开App
mlol.downloadApp({ url, packageName })  // 下载App
mlol.getAppVersion({ success, fail })  // 获取版本
mlol.checkAppOrSchemeExist({ uri/packageName, success })  // 检查是否安装
```

### 游戏信息
```javascript
mlol.getGameInfo(gameId)  // 获取游戏信息
// gameId: lgame(英雄联盟手游), jgame(金铲铲), egame(电竞经理)
```

### 分享功能
```javascript
mlol.shareLink({ title, desc, url, ... })  // 分享链接
mlol.shareImage({ imageUrl, ... })  // 分享图片
mlol.showShareMenu({ ... })  // 显示分享菜单
```

### 跳转页面
```javascript
qtpage://rn_page?bundle=taroDemo  // 掌盟内跳转
// 掌盟外跳转通过引导页: https://mlol.qt.qq.com/openmlol.html?intent=qtpage://...
```

### URL 参数
- `exchangeType=1` - 显示切换账号组件
- `zmAccountId=xxx` - 账号信息继承
- `pure_webview=1` - 纯 WebView 模式
- `enableRefreshButton=3` - 显示刷新按钮

## 打开掌盟
- 原生页面: `https://mlol.qt.qq.com/openmlol.html?intent=qtpage://community_post?postId=xxx`
- H5页面: `https://mlol.qt.qq.com/openmlol.html?url=编码后的地址`
- 帖子详情: `https://mlol.qt.qq.com/openmlol.html?postId=UGC_xxx`

## 兼容性问题
- iOS WKWebView 不支持 `window.open()`
- 需要 `pure_webview=1` 解决锚点跳转问题


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "crazzies",
  "slug": "dnfm-tracker",
  "displayName": "DNFM周本进度追踪",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771549149199,
    "commit": "https://github.com/openclaw/skills/commit/fecdf609e803e2dec4f21cd585987ea7763e3cfb"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770956035867,
      "commit": "https://github.com/openclaw/skills/commit/811eff231e795d504bbae5c192d39ca61e81a203"
    }
  ]
}
```

### scripts/tracker.py

```python
#!/usr/bin/env python3
"""DNFM 周本进度追踪 - 快速更新工具"""
import json
import sys
import os
from datetime import datetime

PROGRESS_FILE = "/root/.openclaw/workspace/dnfm-tracker/progress.json"
CONFIG_FILE = "/root/.openclaw/workspace/dnfm-tracker/config.json"

# 默认事件配置
DEFAULT_EVENTS = {
    "新超越本": {"key": "new_transcend", "total": 5, "refresh_day": 5, "enabled": True},
    "老超越本": {"key": "old_transcend", "total": 10, "refresh_day": 3, "enabled": True},
    "周本": {"key": "weekly", "total": 10, "refresh_day": 3, "enabled": True},
    "雷龙": {"key": "thunder_dragon", "total": 18, "refresh_day": 1, "enabled": True},
    "团本": {"key": "raid", "total": 16, "refresh_day": 1, "enabled": True},
}

def load_config():
    """加载用户配置"""
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, 'r') as f:
            return json.load(f)
    return {"events": {}}

def save_config(config):
    """保存用户配置"""
    with open(CONFIG_FILE, 'w') as f:
        json.dump(config, f, ensure_ascii=False, indent=2)

def get_events():
    """获取事件配置（合并默认配置和用户配置）"""
    config = load_config()
    user_events = config.get("events", {})
    
    events = {}
    for name, default_cfg in DEFAULT_EVENTS.items():
        if name in user_events:
            # 合并用户配置
            cfg = default_cfg.copy()
            cfg.update(user_events[name])
            events[name] = cfg
        else:
            events[name] = default_cfg.copy()
    
    return events

def load_progress():
    """加载进度"""
    try:
        with open(PROGRESS_FILE, 'r') as f:
            return json.load(f)
    except:
        return {"progress": {}}

def save_progress(data):
    """保存进度"""
    with open(PROGRESS_FILE, 'w') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def check_reset():
    """检查是否需要自动重置（刷新日早上6点后重置）"""
    now = datetime.now()
    today = now.date()
    weekday = now.weekday() + 1  # 周1-7
    
    data = load_progress()
    events = get_events()
    
    # 刷新时间：早上6点
    refresh_hour = 6
    
    for name, config in events.items():
        if not config.get("enabled", True):
            continue
            
        key = config["key"]
        refresh_day = config["refresh_day"]
        
        # 判断今天是否是刷新日，且当前时间超过6点
        if weekday == refresh_day and now.hour >= refresh_hour:
            # 重置进度
            data["progress"][key] = {"done": 0, "total": config["total"]}
            data["last_reset"] = data.get("last_reset", {})
            data["last_reset"][key] = now.strftime("%Y-%m-%d")
            save_progress(data)
    
    return data

def status():
    """显示当前进度"""
    check_reset()  # 每次调用都自动检查重置
    data = load_progress()
    events = get_events()
    progress = data.get("progress", {})
    
    lines = []
    for name, config in events.items():
        if not config.get("enabled", True):
            continue
            
        key = config["key"]
        prog = progress.get(key, {})
        done = prog.get("done", 0)
        total = config["total"]
        remaining = total - done
        
        if remaining <= 0:
            lines.append(f"✅ {name}: {done}/{total} ✓")
        else:
            lines.append(f"⏳ {name}: {done}/{total} (剩{remaining})")
    
    return "\n".join(lines) if lines else "没有启用的副本"

def update(event_name, done_count):
    """更新进度"""
    events = get_events()
    if event_name not in events:
        return f"未知事件: {event_name}"
    
    config = events[event_name]
    key = config["key"]
    total = config["total"]
    
    data = check_reset()
    data["progress"] = data.get("progress", {})
    data["progress"][key] = {
        "done": done_count,
        "total": total,
        "updated": datetime.now().isoformat()
    }
    
    save_progress(data)
    
    remaining = total - done_count
    if remaining <= 0:
        return f"✅ {event_name}: {done_count}/{total} ✓ 全部完成！"
    return f"✅ {event_name}: {done_count}/{total}，剩 {remaining} 个"

def set_total(event_name, new_total):
    """设置事件总量"""
    events = get_events()
    if event_name not in events:
        return f"未知事件: {event_name}"
    
    config = events[event_name]
    old_total = config["total"]
    config["total"] = int(new_total)
    
    # 保存到用户配置
    cfg = load_config()
    cfg["events"] = cfg.get("events", {})
    cfg["events"][event_name] = config
    save_config(cfg)
    
    # 同时更新数据文件
    data = load_progress()
    key = config["key"]
    if key in data.get("progress", {}):
        data["progress"][key]["total"] = int(new_total)
        save_progress(data)
    
    return f"✅ {event_name} 总量: {old_total} → {new_total}"

def enable_event(event_name):
    """启用事件"""
    events = get_events()
    if event_name not in events:
        return f"未知事件: {event_name}"
    
    cfg = load_config()
    cfg["events"] = cfg.get("events", {})
    cfg["events"][event_name] = cfg["events"].get(event_name, {})
    cfg["events"][event_name]["enabled"] = True
    save_config(cfg)
    
    return f"✅ 已启用 {event_name}"

def disable_event(event_name):
    """禁用事件"""
    events = get_events()
    if event_name not in events:
        return f"未知事件: {event_name}"
    
    cfg = load_config()
    cfg["events"] = cfg.get("events", {})
    cfg["events"][event_name] = cfg["events"].get(event_name, {})
    cfg["events"][event_name]["enabled"] = False
    save_config(cfg)
    
    return f"✅ 已禁用 {event_name}"

def show_config():
    """显示当前配置"""
    events = get_events()
    lines = ["⚙️ 当前配置："]
    for name, config in events.items():
        status = "✓" if config.get("enabled", True) else "✗"
        lines.append(f"  {status} {name}: {config['total']}个 (刷新日: 周{config['refresh_day']})")
    return "\n".join(lines)

def show_events():
    """显示所有可用事件"""
    lines = ["📋 可用事件列表："]
    for name, config in DEFAULT_EVENTS.items():
        lines.append(f"  - {name}")
    return "\n".join(lines)

if __name__ == "__main__":
    # 任何调用都先检查重置
    check_reset()
    
    if len(sys.argv) < 2:
        print(status())
    elif sys.argv[1] == "--status":
        print(status())
    elif sys.argv[1] == "--config":
        print(show_config())
    elif sys.argv[1] == "--events":
        print(show_events())
    elif sys.argv[1] == "--update" and len(sys.argv) >= 4:
        event = sys.argv[2]
        try:
            count = int(sys.argv[3])
            print(update(event, count))
        except:
            print(f"无效数字: {sys.argv[3]}")
    elif sys.argv[1] == "--set-total" and len(sys.argv) >= 4:
        event = sys.argv[2]
        try:
            total = int(sys.argv[3])
            print(set_total(event, total))
        except:
            print(f"无效数字: {sys.argv[3]}")
    elif sys.argv[1] == "--enable" and len(sys.argv) >= 3:
        print(enable_event(sys.argv[2]))
    elif sys.argv[1] == "--disable" and len(sys.argv) >= 3:
        print(disable_event(sys.argv[2]))
    else:
        print("用法:")
        print("  tracker.py              # 显示进度")
        print("  tracker.py --status     # 显示进度")
        print("  tracker.py --config     # 显示配置")
        print("  tracker.py --events     # 显示可用事件")
        print("  tracker.py --update <事件> <数量>  # 更新进度")
        print("  tracker.py --set-total <事件> <总量>  # 设置总量")
        print("  tracker.py --enable <事件>   # 启用事件")
        print("  tracker.py --disable <事件>  # 禁用事件")
```

