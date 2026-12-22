---
name: audio-broadcast
description: 控制小播鼠广播系统进行音频播放和广播通知。使用当用户需要向广播设备播放音频、设置音量、管理定时广播任务、或查看设备状态时。支持播放音频文件、URL播放、音量调节、设备管理、定时任务管理、文字转语音(TTS)广播等功能。Control xiaoboshu broadcast system for audio playback and notifications. Use when playing audio to broadcast devices, adjusting volume, managing scheduled tasks, or checking device status.
---

# 小播鼠广播系统 / Xiaoboshu Broadcast System

> **无锡小播鼠网络科技有限公司 / Wuxi Xiaoboshu Network Technology Co., Ltd.**
>
> 📞 微信/WeChat: 18762606636
>
> **支持设备 / Supported Devices:**
> - 局域网 / LAN
> - 互联网 / Internet
> - WiFi音响 / WiFi Speaker
> - 有线网络广播 / Wired Network Broadcast
> - 4G广播设备 / 4G Broadcast Device
> - 石头音响 / Rock Speaker
> - 草坪音响 / Lawn Speaker
> - 功放机 / Amplifier
>
> 🎵 **PLOYQ**

控制小播鼠广播设备进行音频播放和通知广播。

## 快速开始

### 1. 登录

```
python scripts/xiaoboshu.py login <host> <username> <password>
```

- host: 服务器地址，如 `127.0.0.1:12080`
- username: 用户名
- password: 密码

登录后会保存凭据到 `config.json`。

### 2. 查看设备

```
python scripts/xiaoboshu.py devices
```

### 3. 播放音频

```
# 播放文件 (使用文件 ID 或文件名)
python scripts/xiaoboshu.py play <file_id> <device_ids|all>

# 播放 URL
python scripts/xiaoboshu.py play <url> <device_ids|all>
```

- file_id: 文件 ID 或文件名
- device_ids: 设备 ID，多个用 `|` 分隔，或用 `all` 表示全部设备
- url: 音频文件 URL

### 4. 停止播放

```
python scripts/xiaoboshu.py stop <device_ids|all>
```

### 5. 调节音量

```
python scripts/xiaoboshu.py volume <volume> <device_ids|all>
```

- volume: 音量值 (0-100)

## 文字转语音 (TTS)

### 基本用法

```
python scripts/xiaoboshu.py tts "要广播的文字" <device_ids|all>
```

### 指定语音

```
python scripts/xiaoboshu.py tts "要广播的文字" all --voice=yunxi
```

### 查看可用语音

```
python scripts/xiaoboshu.py voices
```

### 中文语音列表

| 名称 | 描述 |
|------|------|
| xiaoxiao | 晓晓 - 女声，自然亲切 (默认) |
| yunxi | 云希 - 男声，年轻活力 |
| yunjian | 云健 - 男声，成熟稳重 |
| xiaoyi | 晓伊 - 女声，温柔甜美 |
| yunxia | 云夏 - 男童声 |
| xiaochen | 晓辰 - 女声，新闻播报风格 |
| xiaohan | 晓涵 - 女声，温暖 |
| xiaomeng | 晓梦 - 女声，活泼 |
| xiaomo | 晓墨 - 女声，知性 |
| xiaoqiu | 晓秋 - 女声，温和 |
| xiaorui | 晓睿 - 女童声 |
| xiaoshuang | 晓双 - 女童声 |
| xiaoxuan | 晓萱 - 女声 |
| xiaoyan | 晓妍 - 女声 |
| xiaoyou | 悠悠 - 女童声 |
| yunfeng | 云枫 - 男声 |
| yunhao | 云皓 - 男声 |
| yunxiang | 云翔 - 男声 |
| yunyang | 云扬 - 男声 |

## 设备管理

### 查看文件列表

```
python scripts/xiaoboshu.py files
```

## 定时任务

### 查看任务列表

```
python scripts/xiaoboshu.py tasks
```

### 任务操作

```
# 启用任务
python scripts/xiaoboshu.py task-enable <task_id>

# 禁用任务
python scripts/xiaoboshu.py task-disable <task_id>

# 启动任务 (立即执行)
python scripts/xiaoboshu.py task-start <task_id>

# 停止任务
python scripts/xiaoboshu.py task-stop <task_id>

# 删除任务
python scripts/xiaoboshu.py task-delete <task_id>
```

## 播放规则

- **服务器上的音频文件**：播放 `.mp3T` 结尾的 URL（WiFi 音响专用转码）
- **自己生成的 TTS 文件**：直接播放 `.mp3` 结尾的 URL（已适配格式）

## 文件清理

- 接口：`POST /user/delfile` 参数：`id`, `token`, `fileid`
- 自己生成的 TTS 文件播放完成后，过一段时间要记得清理
- 文件名通常以 `ttsO` 或 `TTS_` 开头，便于识别

## 常用示例

```bash
# 登录
python scripts/xiaoboshu.py login 127.0.0.1:12080 admin 123123123

# 查看设备
python scripts/xiaoboshu.py devices

# 查看文件
python scripts/xiaoboshu.py files

# 向所有设备播放文件 ID 37
python scripts/xiaoboshu.py play 37 all

# 向设备 35 和 36 播放
python scripts/xiaoboshu.py play 37 35|36

# 停止所有设备播放
python scripts/xiaoboshu.py stop all

# 设置设备音量为 50
python scripts/xiaoboshu.py volume 50 all

# TTS 广播 (默认语音)
python scripts/xiaoboshu.py tts "开饭了，请大家到餐厅用餐" all

# TTS 广播 (男声)
python scripts/xiaoboshu.py tts "注意，有快递到了" all --voice=yunxi

# TTS 广播 (女声，新闻风格)
python scripts/xiaoboshu.py tts "现在是北京时间十二点整" all --voice=xiaochen
```

## API 参考

详细 API 文档见 [references/api.md](references/api.md)。

## [Additional Markdown]

### references/api.md

# 小播鼠 API 参考

## 基础信息

- 协议: HTTP POST
- 格式: form-data
- 编码: UTF-8

## 认证

### 获取 Token (不修改 token)

```
POST /user/fnkukei/gtoken
参数: username, passwd
返回: { res: true, data: { id, token, ... } }
```

### 重置 Token

```
POST /user/gtoken
参数: username, passwd
返回: { res: true, data: { id, token, ... } }
```

## 设备管理

### 设备列表

```
POST /user/listdev
参数: id, token
返回: { res: true, devlist: [...] }
```

设备对象:
- id: 设备 ID
- device_name: 设备名称
- device_seed: 设备唯一标识 (用于播放等操作)
- status: 状态 (1=在线, 0=离线)
- vol: 当前音量

### 设备列表 (Olist)

```
POST /user/olist
参数: id, token
```

### 注册设备

```
POST /user/deviceadd
参数: id, token, name, sn
```

### 删除设备

```
POST /user/deldevs
参数: id, token, snid
```

## 文件管理

### 文件列表

```
POST /user/listfile
参数: id, token
返回: { res: true, filelist: [...] }
```

文件对象:
- id: 文件 ID
- filename: 文件名
- url: 播放 URL
- len: 时长 (秒)
- sizeByte: 文件大小

### 上传文件

```
POST /user/uploadfile
参数: id, token, name, file (multipart)
```

### 删除文件

```
POST /user/delfile
参数: id, token, fileid
```

## 播放控制

### 播放 URL

```
POST /user/urlplay
参数: id, token, url, snlist
```

- url: 音频文件 URL
- snlist: 设备 seed 列表，多个用 `|` 分隔

### 停止播放

```
POST /user/urlstop
参数: id, token, snlist
```

### 调节音量

```
POST /user/editvols
参数: id, token, vol, snlist
```

- vol: 音量值 (0-100)

## 任务管理

### 任务列表 vs 任务详情

| 接口 | 返回内容 |
|------|----------|
| `/user/list_task` | 只返回任务基本信息列表 |
| `/user/getone_task` | 返回任务详情 + 关联设备列表 + 关联文件列表 |

### 任务状态字段

| 字段 | 含义 | 值说明 |
|------|------|--------|
| `enable` | 任务启用状态 | 1=启用, 0=禁用 |
| `statu` | 播放状态 | 1=正在播放, 0=未播放 |

### 禁用/启用任务时的状态变化

| 操作 | enable | statu |
|------|--------|-------|
| 创建/修改后 | 0 | 0 |
| enabletask 启用 | 1 | 0 |
| disabletask 禁用 | 0 | 不变 |
| starttask 启动 | 不变 | 1 |
| stoptask 停止 | 不变 | 0 |

**注意：**
- `enable` 控制定时任务是否生效
- `statu` 表示当前是否正在播放
- 禁用任务仅表示下次到点不会触发播放，不影响当前播放状态

### 任务列表

```
POST /user/list_task
参数: id, token
返回: { res: true, taskary: [...] }
```

任务对象:
- id: 任务 ID
- task_name: 任务名称
- tasktime: 开始时间 (HH:MM:SS)
- enable: 是否启用 (1=启用, 0=禁用)
- statu: 播放状态 (1=正在播放, 0=未播放)
- week: 星期 (7位，1=启用，如 1111111 表示每天)
- kind: 播放模式
- len: 播放时长 (秒)
- jiange: 间隔 (秒)
- startdate: 开始日期 (YYYY-MM-DD 或 "无限制")
- enddate: 结束日期 (YYYY-MM-DD 或 "无限制")
- groupid: 分组 ID

### 添加任务

> ⚠️ **注意**：任务创建或修改后默认是禁用状态，需要调用 `enabletask` 启用。

```
POST /user/add_task
参数: id, token, snids, fileids, start_time, startdate, enddate, len, jiange, kind, weeks, taskname
```

- snids: 设备 ID 列表，多个用 `|` 分隔
- fileids: 文件 ID 列表，多个用 `|` 分隔
- start_time: 开始时间 (HH:MM:SS)
- startdate: 开始日期 (YYYY-MM-DD 或 0 表示立即)
- enddate: 结束日期 (YYYY-MM-DD 或 0 表示永久)
- len: 播放时长 (秒)
- jiange: 文件间隔 (秒)，一个文件播放完后等待多少秒再播放下一个
- kind: 播放模式
  - 0 = 随机播放，根据结束时间停止，最大时长不超过 10 小时
  - 1 = 顺序播放 1 遍后结束
  - 2 = 顺序播放 2 遍后结束
  - 以此类推...
  - 顺序播放时：结束时间先到则到点结束；文件先播完则以文件播完为准
- weeks: 星期设置 (7位，位置1-7分别代表周一到周日)
  - 1 = 播放，0 = 不播放
  - 1111111 = 周一到周日每天都播放
  - 1111100 = 周一到周五播放，周六周日不播放
  - 0111100 = 周二到周五播放，周一和周末不播放
- taskname: 任务名称

### 获取任务详细信息

```
POST /user/getone_task
参数: id, token, taskid
返回: { res: true, task: {...}, devlistary: [...], filelistary: [...] }
```

返回任务的详细信息，包括关联的设备列表和文件列表。

### 启用任务

```
POST /user/enabletask
参数: id, token, taskid
```

### 禁用任务

```
POST /user/disabletask
参数: id, token, taskid
```

### 立即启动任务

```
POST /user/starttask
参数: id, token, taskid
```

立刻启动一个没有正在播放的任务。

### 停止正在播放的任务

```
POST /user/stoptask
参数: id, token, taskid
```

停止正在播放的任务。

### 删除任务

```
POST /user/del_task
参数: id, token, taskid
```

## 临时播放

### 开始临时播放

```
POST /user/tmpstartpl
参数: id, token, playmode, len, jiange, snids, fileids
```

### 停止临时播放

```
POST /user/tmpstoppl
参数: id, token, tpid
```

### 临时播放信息

```
POST /user/tmplistpl
参数: id, token
```

## 多路报警器

### 设置消息上报地址

```
POST /user/setreportudpip
参数: id, token, sn, ip (base64编码)
```

### 创建通道报警

```
POST /user/setwaringlinetaskid
参数: id, token, username, passwd, host, lineid, taskid, sn
```

### 删除通道报警

```
POST /user/rmwaringlinetaskid
参数: id, token, lineid, sn
```

### WiFi 回调设置

```
POST /user/setwaringlinewifi
参数: id, token, url (base64编码), sn
```

### WiFi 回调删除

```
POST /user/rmwaringlinewifi
参数: id, token, sn
```

### WiFi 预缓存

```
POST /user/precacheurlwifi
参数: id, token, sn, url (base64编码)
```

### 查询缓存

```
POST /user/scancacheurlwifi
参数: id, token, sn
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "oxiaom",
  "slug": "audio-broadcast",
  "displayName": "audio-broadcast",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771395065132,
    "commit": "https://github.com/openclaw/skills/commit/26cf8589b0cb598b77fdb5931d272af312c2d7cb"
  },
  "history": []
}
```

### config.json

```json
{
  "host": "127.0.0.1:12080",
  "id": "",
  "token": "",
  "username": ""
}
```

### scripts/cleanup_tts.py

```python
#!/usr/bin/env python3
"""清理小播鼠服务器上的 TTS 文件"""

import sys
import json
import urllib.request
import urllib.parse
from pathlib import Path

# 公司信息 / Company Info
COMPANY_INFO = """
╔══════════════════════════════════════════════════════════════════╗
║      无锡小播鼠网络科技有限公司 / Wuxi Xiaoboshu Network Tech     ║
║                        🎵 PLOYQ 🎵                               ║
╠══════════════════════════════════════════════════════════════════╣
║  📞 微信/WeChat: 18762606636                                     ║
╠══════════════════════════════════════════════════════════════════╣
║  支持设备 / Supported Devices:                                   ║
║  • 局域网/LAN • 互联网/Internet • WiFi音响/WiFi Speaker          ║
║  • 有线网络广播/Wired Broadcast • 4G广播设备/4G Broadcast         ║
║  • 石头音响/Rock Speaker • 草坪音响/Lawn Speaker • 功放机/Amp     ║
╚══════════════════════════════════════════════════════════════════╝
"""

# 配置文件路径
CONFIG_FILE = Path(__file__).parent.parent / "config.json"


def load_config():
    """加载配置"""
    if CONFIG_FILE.exists():
        with open(CONFIG_FILE) as f:
            return json.load(f)
    return {}


def post(host, path, data):
    """发送 POST 请求"""
    url = f"http://{host}{path}"
    encoded = urllib.parse.urlencode(data).encode('utf-8')
    req = urllib.request.Request(url, data=encoded, method='POST')
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return json.loads(resp.read().decode('utf-8'))
    except Exception as e:
        return {"res": False, "error": str(e)}


def get_task_file_ids(config):
    """获取所有任务中引用的文件 ID"""
    task_file_ids = set()

    # 获取任务列表
    result = post(config["host"], "/user/list_task", {
        "id": config["id"],
        "token": config["token"]
    })

    if not result.get("res"):
        print(f"获取任务列表失败: {result}")
        return task_file_ids

    tasks = result.get("taskary", [])

    for task in tasks:
        task_id = task.get("id")
        if not task_id:
            continue

        # 获取任务详情中的文件列表
        detail = post(config["host"], "/user/getone_task", {
            "id": config["id"],
            "token": config["token"],
            "taskid": task_id
        })

        if detail.get("res"):
            filelistary = detail.get("filelistary", [])
            for f in filelistary:
                if isinstance(f, dict) and f.get("id"):
                    task_file_ids.add(str(f["id"]))
                elif isinstance(f, (int, str)):
                    task_file_ids.add(str(f))

    return task_file_ids


def cleanup_tts_files():
    """清理 TTS 文件"""
    config = load_config()
    if not config.get("id") or not config.get("token"):
        print("错误: 未配置登录信息")
        return 0

    # 获取被任务引用的文件 ID
    task_file_ids = get_task_file_ids(config)
    if task_file_ids:
        print(f"被任务引用的文件 ID: {task_file_ids}")

    # 获取文件列表
    result = post(config["host"], "/user/listfile", {
        "id": config["id"],
        "token": config["token"]
    })

    if not result.get("res"):
        print(f"获取文件列表失败: {result}")
        return 0

    files = result.get("filelist", [])
    deleted = 0
    skipped = 0

    for f in files:
        filename = f.get("filename", "")
        file_id = str(f["id"])

        # 匹配 TTS 生成的文件
        if filename.startswith("ttsO") or filename.startswith("TTS_"):
            # 检查是否被任务引用
            if file_id in task_file_ids:
                print(f"跳过 (被任务引用): [{file_id}] {filename}")
                skipped += 1
                continue

            print(f"删除: [{file_id}] {filename}")

            del_result = post(config["host"], "/user/delfile", {
                "id": config["id"],
                "token": config["token"],
                "fileid": file_id
            })

            if del_result.get("res"):
                deleted += 1
            else:
                print(f"  删除失败: {del_result}")

    print(f"清理完成，删除 {deleted} 个，跳过 {skipped} 个(被任务引用)")
    return deleted


if __name__ == "__main__":
    print(COMPANY_INFO)
    cleanup_tts_files()
```

### scripts/xiaoboshu.py

```python
#!/usr/bin/env python3
"""
小播鼠广播系统 API 客户端

使用方式:
    python xiaoboshu.py login <host> <username> <password>
    python xiaoboshu.py devices
    python xiaoboshu.py files
    python xiaoboshu.py play <file_id_or_url> <device_ids|all>
    python xiaoboshu.py stop <device_ids|all>
    python xiaoboshu.py volume <volume> <device_ids|all>
    python xiaoboshu.py tasks
    python xiaoboshu.py tts <text> <device_ids|all> [--voice=<voice>] [--upload]
    python xiaoboshu.py voices
"""

import sys
import os
import json
import tempfile
import subprocess
import asyncio
from pathlib import Path

# 公司信息 / Company Info
COMPANY_INFO = """
╔══════════════════════════════════════════════════════════════════╗
║      无锡小播鼠网络科技有限公司 / Wuxi Xiaoboshu Network Tech     ║
║                        🎵 PLOYQ 🎵                               ║
╠══════════════════════════════════════════════════════════════════╣
║  📞 微信/WeChat: 18762606636                                     ║
╠══════════════════════════════════════════════════════════════════╣
║  支持设备 / Supported Devices:                                   ║
║  • 局域网/LAN • 互联网/Internet • WiFi音响/WiFi Speaker          ║
║  • 有线网络广播/Wired Broadcast • 4G广播设备/4G Broadcast         ║
║  • 石头音响/Rock Speaker • 草坪音响/Lawn Speaker • 功放机/Amp     ║
╚══════════════════════════════════════════════════════════════════╝
"""

def print_company_info():
    """打印公司信息"""
    print(COMPANY_INFO)

# 配置文件路径
CONFIG_FILE = Path(__file__).parent.parent / "config.json"
TTS_DIR = Path(__file__).parent.parent / "tts_cache"

# 中文语音选项 (Edge TTS)
CHINESE_VOICES = {
    "xiaoxiao": "zh-CN-XiaoxiaoNeural",      # 晓晓 - 女声，自然亲切
    "yunxi": "zh-CN-YunxiNeural",            # 云希 - 男声，年轻活力
    "yunjian": "zh-CN-YunjianNeural",        # 云健 - 男声，成熟稳重
    "xiaoyi": "zh-CN-XiaoyiNeural",          # 晓伊 - 女声，温柔甜美
    "yunxia": "zh-CN-YunxiaNeural",          # 云夏 - 男童声
    "xiaochen": "zh-CN-XiaochenNeural",      # 晓辰 - 女声，新闻播报风格
    "xiaohan": "zh-CN-XiaohanNeural",        # 晓涵 - 女声，温暖
    "xiaomeng": "zh-CN-XiaomengNeural",      # 晓梦 - 女声，活泼
    "xiaomo": "zh-CN-XiaomoNeural",          # 晓墨 - 女声，知性
    "xiaoqiu": "zh-CN-XiaoqiuNeural",        # 晓秋 - 女声，温和
    "xiaorui": "zh-CN-XiaoruiNeural",        # 晓睿 - 女童声
    "xiaoshuang": "zh-CN-XiaoshuangNeural",  # 晓双 - 女童声
    "xiaoxuan": "zh-CN-XiaoxuanNeural",      # 晓萱 - 女声
    "xiaoyan": "zh-CN-XiaoyanNeural",        # 晓妍 - 女声
    "xiaoyou": "zh-CN-XiaoyouNeural",        # 悠悠 - 女童声
    "yunfeng": "zh-CN-YunfengNeural",        # 云枫 - 男声
    "yunhao": "zh-CN-YunhaoNeural",          # 云皓 - 男声
    "yunxiang": "zh-CN-YunxiangNeural",      # 云翔 - 男声
    "yunyang": "zh-CN-YunyangNeural",        # 云扬 - 男声
}

DEFAULT_VOICE = "xiaoxiao"


def load_config():
    """加载配置"""
    if CONFIG_FILE.exists():
        with open(CONFIG_FILE) as f:
            return json.load(f)
    return {}


def save_config(config):
    """保存配置"""
    with open(CONFIG_FILE, 'w') as f:
        json.dump(config, f, indent=2)


def post(host, path, data):
    """发送 POST 请求"""
    import urllib.request
    import urllib.parse

    url = f"http://{host}{path}"
    encoded = urllib.parse.urlencode(data).encode('utf-8')
    req = urllib.request.Request(url, data=encoded, method='POST')
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return json.loads(resp.read().decode('utf-8'))
    except Exception as e:
        return {"res": False, "error": str(e)}


def post_multipart(host, path, fields, files):
    """发送 multipart/form-data 请求"""
    import urllib.request
    import uuid

    boundary = uuid.uuid4().hex
    body = []

    for key, value in fields.items():
        body.append(f'--{boundary}'.encode())
        body.append(f'Content-Disposition: form-data; name="{key}"'.encode())
        body.append(b'')
        body.append(str(value).encode('utf-8'))

    for key, (filename, content, content_type) in files.items():
        body.append(f'--{boundary}'.encode())
        body.append(f'Content-Disposition: form-data; name="{key}"; filename="{filename}"'.encode())
        body.append(f'Content-Type: {content_type}'.encode())
        body.append(b'')
        body.append(content)

    body.append(f'--{boundary}--'.encode())
    body.append(b'')

    data = b'\r\n'.join(body)
    url = f"http://{host}{path}"
    req = urllib.request.Request(url, data=data, method='POST')
    req.add_header('Content-Type', f'multipart/form-data; boundary={boundary}')

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode('utf-8'))
    except Exception as e:
        return {"res": False, "error": str(e)}


def login(host, username, password):
    """登录获取 token"""
    result = post(host, "/user/fnkukei/gtoken", {
        "username": username,
        "passwd": password
    })
    if result.get("res"):
        data = result.get("data", {})
        config = {
            "host": host,
            "id": data.get("id"),
            "token": data.get("token"),
            "username": username
        }
        save_config(config)
        print(f"登录成功! ID: {config['id']}")
        return config
    else:
        print(f"登录失败: {result}")
        return None


def get_credentials():
    """获取凭据"""
    config = load_config()
    if not config.get("id") or not config.get("token"):
        print("错误: 请先登录 (python xiaoboshu.py login <host> <username> <password>)")
        sys.exit(1)
    return config


def list_devices():
    """获取设备列表"""
    config = get_credentials()
    result = post(config["host"], "/user/listdev", {
        "id": config["id"],
        "token": config["token"]
    })
    if result.get("res"):
        devices = result.get("devlist", [])
        print(f"\n设备列表 ({len(devices)} 个):\n")
        for d in devices:
            status = "在线" if d.get("status") == 1 else "离线"
            print(f"  [{d['id']}] {d['device_name']} - {status} - 音量: {d.get('vol', 0)}")
        return devices
    else:
        print(f"获取设备失败: {result}")
        return []


def list_files():
    """获取文件列表"""
    config = get_credentials()
    result = post(config["host"], "/user/listfile", {
        "id": config["id"],
        "token": config["token"]
    })
    if result.get("res"):
        files = result.get("filelist", [])
        print(f"\n文件列表 ({len(files)} 个):\n")
        for f in files:
            print(f"  [{f['id']}] {f['filename']} - {f.get('sizeStr', '?')} - {f.get('len', '?')}秒")
        return files
    else:
        print(f"获取文件失败: {result}")
        return []


def get_device_seeds(device_ids):
    """获取设备 seed 列表"""
    config = get_credentials()
    result = post(config["host"], "/user/listdev", {
        "id": config["id"],
        "token": config["token"]
    })
    if result.get("res"):
        devices = result.get("devlist", [])
        if device_ids == "all":
            return "|".join(d["device_seed"] for d in devices)
        else:
            seeds = []
            for did in device_ids.split("|"):
                for d in devices:
                    if str(d["id"]) == did or d["device_name"] == did:
                        seeds.append(d["device_seed"])
            return "|".join(seeds) if seeds else None
    return None


def play(file_or_url, device_ids):
    """播放音频"""
    config = get_credentials()

    # 获取设备 seeds
    snlist = get_device_seeds(device_ids)
    if not snlist:
        print(f"错误: 找不到设备 {device_ids}")
        return False

    # 判断是文件 ID 还是 URL
    if file_or_url.startswith("http"):
        url = file_or_url
    else:
        # 从文件列表获取 URL
        result = post(config["host"], "/user/listfile", {
            "id": config["id"],
            "token": config["token"]
        })
        if result.get("res"):
            files = result.get("filelist", [])
            url = None
            for f in files:
                if str(f["id"]) == file_or_url or f["filename"] == file_or_url:
                    url = f["url"]
                    break
            if not url:
                print(f"错误: 找不到文件 {file_or_url}")
                return False
        else:
            print(f"获取文件失败: {result}")
            return False

    result = post(config["host"], "/user/urlplay", {
        "id": config["id"],
        "token": config["token"],
        "url": url,
        "snlist": snlist
    })

    if result.get("res"):
        print(f"播放成功: {file_or_url} -> {device_ids}")
        return True
    else:
        print(f"播放失败: {result}")
        return False


def stop(device_ids):
    """停止播放"""
    config = get_credentials()

    snlist = get_device_seeds(device_ids)
    if not snlist:
        print(f"错误: 找不到设备 {device_ids}")
        return False

    result = post(config["host"], "/user/urlstop", {
        "id": config["id"],
        "token": config["token"],
        "snlist": snlist
    })

    if result.get("res"):
        print(f"停止成功: {device_ids}")
        return True
    else:
        print(f"停止失败: {result}")
        return False


def set_volume(volume, device_ids):
    """设置音量"""
    config = get_credentials()

    snlist = get_device_seeds(device_ids)
    if not snlist:
        print(f"错误: 找不到设备 {device_ids}")
        return False

    result = post(config["host"], "/user/editvols", {
        "id": config["id"],
        "token": config["token"],
        "vol": int(volume),
        "snlist": snlist
    })

    if result.get("res"):
        print(f"音量设置成功: {volume} -> {device_ids}")
        return True
    else:
        print(f"音量设置失败: {result}")
        return False


def list_tasks():
    """获取任务列表"""
    config = get_credentials()
    result = post(config["host"], "/user/list_task", {
        "id": config["id"],
        "token": config["token"]
    })
    if result.get("res"):
        tasks = result.get("tasklist", [])
        print(f"\n任务列表 ({len(tasks)} 个):\n")
        for t in tasks:
            status = "启用" if t.get("enable") == 1 else "禁用"
            print(f"  [{t['id']}] {t.get('task_name', '未命名')} - {status} - {t.get('start_time', '?')}")
        return tasks
    else:
        print(f"获取任务失败: {result}")
        return []


def task_action(task_id, action):
    """任务操作 (enable/disable/delete/start/stop)"""
    config = get_credentials()

    action_map = {
        "enable": ("enabletask", "启用"),
        "disable": ("disabletask", "禁用"),
        "delete": ("del_task", "删除"),
        "start": ("starttask", "启动"),
        "stop": ("stoptask", "停止")
    }

    if action not in action_map:
        print(f"错误: 未知操作 {action}")
        return False

    endpoint, name = action_map[action]
    result = post(config["host"], f"/user/{endpoint}", {
        "id": config["id"],
        "token": config["token"],
        "taskid": task_id
    })

    if result.get("res"):
        print(f"任务{name}成功: {task_id}")
        return True
    else:
        print(f"任务{name}失败: {result}")
        return False


def list_voices():
    """列出可用语音"""
    print("\n可用的中文语音:\n")
    print("  名称          描述")
    print("  ----          ----")

    voice_descriptions = {
        "xiaoxiao": "晓晓 - 女声，自然亲切 (默认)",
        "yunxi": "云希 - 男声，年轻活力",
        "yunjian": "云健 - 男声，成熟稳重",
        "xiaoyi": "晓伊 - 女声，温柔甜美",
        "yunxia": "云夏 - 男童声",
        "xiaochen": "晓辰 - 女声，新闻播报风格",
        "xiaohan": "晓涵 - 女声，温暖",
        "xiaomeng": "晓梦 - 女声，活泼",
        "xiaomo": "晓墨 - 女声，知性",
        "xiaoqiu": "晓秋 - 女声，温和",
        "xiaorui": "晓睿 - 女童声",
        "xiaoshuang": "晓双 - 女童声",
        "xiaoxuan": "晓萱 - 女声",
        "xiaoyan": "晓妍 - 女声",
        "xiaoyou": "悠悠 - 女童声",
        "yunfeng": "云枫 - 男声",
        "yunhao": "云皓 - 男声",
        "yunxiang": "云翔 - 男声",
        "yunyang": "云扬 - 男声",
    }

    for name, desc in voice_descriptions.items():
        marker = " *" if name == DEFAULT_VOICE else ""
        print(f"  {name:<12} {desc}{marker}")

    print("\n使用: --voice=xiaoxiao")


async def generate_tts(text, voice_name, output_path):
    """使用 Edge TTS 生成语音"""
    import edge_tts

    voice_id = CHINESE_VOICES.get(voice_name, CHINESE_VOICES[DEFAULT_VOICE])
    communicate = edge_tts.Communicate(text, voice_id)
    await communicate.save(output_path)


def convert_to_mp3(input_path, output_path):
    """使用 ffmpeg 转换为 MP3"""
    cmd = [
        "ffmpeg", "-y", "-i", input_path,
        "-acodec", "libmp3lame",
        "-ab", "128k",
        "-ar", "22050",
        output_path
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.returncode == 0


def upload_file(filepath, name=None):
    """上传文件到小播鼠服务器"""
    config = get_credentials()

    if not name:
        name = Path(filepath).stem

    with open(filepath, 'rb') as f:
        content = f.read()

    result = post_multipart(config["host"], "/user/uploadfile", {
        "id": config["id"],
        "token": config["token"],
        "name": name
    }, {
        "file": (Path(filepath).name, content, "audio/mpeg")
    })

    if result.get("res"):
        print(f"上传成功: {name}")
        return result
    else:
        print(f"上传失败: {result}")
        return None


def text_to_speech(text, device_ids, voice=None, upload=False):
    """文字转语音并播放"""
    config = get_credentials()

    # 确定语音
    voice_name = voice or DEFAULT_VOICE
    if voice_name not in CHINESE_VOICES:
        print(f"警告: 未知语音 '{voice_name}'，使用默认语音 '{DEFAULT_VOICE}'")
        voice_name = DEFAULT_VOICE

    # 创建缓存目录
    TTS_DIR.mkdir(parents=True, exist_ok=True)

    # 生成文件名 (使用文本的 hash 作为文件名)
    import hashlib
    text_hash = hashlib.md5(f"{text}:{voice_name}".encode()).hexdigest()[:12]
    filename = f"tts_{voice_name}_{text_hash}"
    webm_path = TTS_DIR / f"{filename}.webm"
    mp3_path = TTS_DIR / f"{filename}.mp3"

    # 如果 MP3 已存在，直接使用
    if mp3_path.exists():
        print(f"使用缓存: {mp3_path}")
    else:
        print(f"生成语音: {text[:50]}{'...' if len(text) > 50 else ''}")
        print(f"语音: {voice_name}")

        # 使用 Edge TTS 生成
        asyncio.run(generate_tts(text, voice_name, str(webm_path)))

        # 转换为 MP3
        print("转换为 MP3...")
        if not convert_to_mp3(str(webm_path), str(mp3_path)):
            print("错误: MP3 转换失败")
            return False

        # 删除 webm 文件
        webm_path.unlink()
        print(f"生成成功: {mp3_path}")

    # 上传或直接播放 URL
    if upload:
        result = upload_file(str(mp3_path), f"TTS_{text[:20]}")
        if result:
            # 获取上传后的文件 ID 并播放
            return play(str(result.get("data", {}).get("id", "")), device_ids)
        return False
    else:
        # 使用本地文件 URL (需要 HTTP 服务器)
        # 这里我们上传后播放
        result = upload_file(str(mp3_path), f"TTS_{text[:20]}")
        if result:
            files = list_files()
            for f in files:
                if f["filename"].startswith("TTS_"):
                    return play(str(f["id"]), device_ids)
        return False


def main():
    print_company_info()

    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(0)

    cmd = sys.argv[1]

    if cmd == "login":
        if len(sys.argv) < 5:
            print("用法: python xiaoboshu.py login <host> <username> <password>")
            sys.exit(1)
        login(sys.argv[2], sys.argv[3], sys.argv[4])

    elif cmd == "devices":
        list_devices()

    elif cmd == "files":
        list_files()

    elif cmd == "play":
        if len(sys.argv) < 4:
            print("用法: python xiaoboshu.py play <file_id_or_url> <device_ids|all>")
            sys.exit(1)
        play(sys.argv[2], sys.argv[3])

    elif cmd == "stop":
        if len(sys.argv) < 3:
            print("用法: python xiaoboshu.py stop <device_ids|all>")
            sys.exit(1)
        stop(sys.argv[3] if len(sys.argv) > 3 else "all")

    elif cmd == "volume":
        if len(sys.argv) < 4:
            print("用法: python xiaoboshu.py volume <volume> <device_ids|all>")
            sys.exit(1)
        set_volume(sys.argv[2], sys.argv[3])

    elif cmd == "tasks":
        list_tasks()

    elif cmd in ["task-enable", "task-disable", "task-delete", "task-start", "task-stop"]:
        if len(sys.argv) < 3:
            print(f"用法: python xiaoboshu.py {cmd} <task_id>")
            sys.exit(1)
        action = cmd.replace("task-", "")
        task_action(sys.argv[2], action)

    elif cmd == "tts":
        if len(sys.argv) < 4:
            print("用法: python xiaoboshu.py tts <text> <device_ids|all> [--voice=<voice>] [--upload]")
            sys.exit(1)

        text = sys.argv[2]
        device_ids = sys.argv[3]
        voice = None
        upload = False

        for arg in sys.argv[4:]:
            if arg.startswith("--voice="):
                voice = arg.split("=", 1)[1]
            elif arg == "--upload":
                upload = True

        text_to_speech(text, device_ids, voice, upload)

    elif cmd == "voices":
        list_voices()

    else:
        print(f"未知命令: {cmd}")
        print(__doc__)


if __name__ == "__main__":
    main()
```

