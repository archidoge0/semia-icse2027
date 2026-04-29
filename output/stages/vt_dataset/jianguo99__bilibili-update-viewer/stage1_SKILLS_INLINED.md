---
name: bilibili-update-viewer
description: 查看B站UP主的最新视频、动态，检查UP主今天是否更新。触发词：B站、UP主、视频更新、今天更新了吗、最新视频、最新动态、查看UP主
metadata: {"openclaw":{"emoji":"📺","requires":{"bins":["python3"]},"os":["darwin","linux","win32"]}}
---

# B站UP主查看器

查看B站UP主的最新视频和动态，支持检查UP主今天是否更新。
如果遇到访问太频繁的问题，直接和用户说访问太频繁，不要尝试别的方式。

## Setup

### 1. 安装依赖

```bash
pip install -r {baseDir}/requirements.txt
```

### 2. 设置环境变量

需要B站Cookies才能访问API。获取方法：登录 bilibili.com → F12 → Network → 复制任意请求的 Cookie 字段。

```bash
export BILIBILI_COOKIES="你的B站cookies"
```

## Usage

### 第一步：获取UP主的 mid

a. 如果用户直接给了 mid（纯数字），直接进入第二步。

b. 如果用户给的是UP主用户名，先从本地缓存查找：

```bash
python3 {baseDir}/get_mid.py "用户名"
```

- 如果输出了 mid 数字，直接使用该 mid 进入第二步。
- 如果输出 `NOT_FOUND`，则通过搜索获取：

```bash
python3 {baseDir}/update_viewer.py --search "用户名" --count 1
```

从搜索结果中提取 `mid` 数字，进入第二步。

### 第二步：根据用户意图执行对应命令

根据用户的问题选择合适的命令：

**场景A - 用户问"今天更新了吗"、"有没有新视频"等：**
```bash
python3 {baseDir}/update_viewer.py --mid {MID} --videos --count 3
```
运行后，从输出中查看每条视频的「发布」时间，判断是否有今天的日期（{今天的日期}），然后告诉用户今天是否有更新。如果有，列出今天更新的视频标题和链接。

**场景B - 用户想查看最新视频列表：**
```bash
python3 {baseDir}/update_viewer.py --mid {MID} --videos
```

**场景C - 用户想查看最新动态：**
```bash
python3 {baseDir}/update_viewer.py --mid {MID} --dynamics
```

## 命令行参数

### update_viewer.py

| 参数 | 说明 | 必需 |
|------|------|------|
| `--mid` | UP主的 mid | 与 --search 二选一 |
| `--search`, `-s` | 根据用户名搜索UP主 | 与 --mid 二选一 |
| `--videos`, `-v` | 显示最新视频 | 否 |
| `--dynamics`, `-d` | 显示最新动态 | 否 |
| `--count`, `-n` | 显示数量（默认3） | 否 |

## 注意事项

- Cookies 有效期有限，失效后需重新获取
- 请求频率不宜过高，建议间隔 1 秒以上
- 需要设置 BILIBILI_COOKIES 环境变量

## [Additional Markdown]

### README.md

# 📺 B站UP主更新查看器

查看B站UP主的最新视频和动态，支持按用户名搜索、检查今日更新，自动缓存查询过的UP主信息。

## 功能

- 按用户名搜索UP主（自动缓存到本地）
- 查看UP主最新视频列表
- 查看UP主最新动态
- 检查UP主今天是否更新了视频

## 前置条件

- Python 3.9+
- B站 Cookies（用于访问 API）

## 安装

```bash
pip install -r requirements.txt
```

## 配置

需要设置 `BILIBILI_COOKIES` 环境变量。获取方法：

1. 登录 [bilibili.com](https://www.bilibili.com)
2. 按 `F12` → `Network` 选项卡 → 刷新页面
3. 点击任意请求 → Request Headers → 复制 Cookie 字段

```bash
export BILIBILI_COOKIES="你的B站cookies"
```

## 使用示例

```bash
# 按用户名搜索UP主
python3 update_viewer.py --search "影视飓风"

# 查看UP主最新视频（通过 mid）
python3 update_viewer.py --mid 946974 --videos

# 查看UP主最新动态
python3 update_viewer.py --mid 946974 --dynamics

# 同时查看视频和动态，指定数量
python3 update_viewer.py --mid 946974 --videos --dynamics --count 5

# 从缓存中快速查找UP主的 mid
python3 get_mid.py "影视飓风"
```

## 命令行参数

### update_viewer.py

| 参数 | 说明 | 必需 |
|------|------|------|
| `--mid` | UP主的 mid（用户ID） | 与 `--search` 二选一 |
| `--search`, `-s` | 按用户名搜索UP主 | 与 `--mid` 二选一 |
| `--videos`, `-v` | 显示最新视频 | 否 |
| `--dynamics`, `-d` | 显示最新动态 | 否 |
| `--count`, `-n` | 显示数量（默认 3） | 否 |

### get_mid.py

从本地缓存 (`user_cache.json`) 中查找UP主的 mid，避免重复搜索。

```bash
python3 get_mid.py "用户名"
# 输出 mid 数字，未找到则输出 NOT_FOUND
```

## 文件结构

```
bilibili-update-viewer/
├── SKILL.md              # OpenClaw Skill 定义
├── README.md             # 本文件
├── requirements.txt      # Python 依赖
├── bilibili_api.py       # B站 API 封装（WBI 签名、视频/动态/搜索接口）
├── update_viewer.py      # 主工具（查看视频、动态、搜索用户）
├── get_mid.py            # 从本地缓存查找 mid
└── user_cache.json       # 搜索结果缓存（自动生成）
```

## 注意事项

- Cookie 有效期有限，失效后需重新获取
- B站 API 有频率限制，请求间隔建议 1 秒以上
- 动态 API 可能会因 B站更新而变化

## 安全说明

- 所有凭据仅存储在用户本地，不会上传
- 网络请求均使用 HTTPS
- Cookies 通过环境变量传递，不写入代码或配置文件

## License

MIT

## 致谢

本项目基于 [bilibili-hot-monitor](https://clawhub.ai/Jacobzwj/bilibili-hot-monitor) 的 B站 API 封装进行开发，感谢原作者的贡献。


## [Inlined Source Files]

### .gitignore

```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
.venv/

# 包含敏感信息的文件
.env
*.env

# 用户搜索缓存
user_cache.json

# 测试文件
test_*.py

# Claude Code 缓存
.claude/

# IDE
.idea/
.vscode/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db
```

### _meta.json

```json
{
  "owner": "jianguo99",
  "slug": "bilibili-update-viewer",
  "displayName": "Check the latest videos and updates of Bilibili ups and see if they have updated today",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770815415232,
    "commit": "https://github.com/openclaw/skills/commit/ed31fdd50b0068f50adb7a98c5725dade5fa4d7d"
  },
  "history": []
}
```

### bilibili_api.py

```python
#!/usr/bin/env python3
from __future__ import annotations
"""
B站 API 工具集

包含：
- WBI 签名生成
- UP主信息获取
- UP主视频列表获取
- 视频详情获取
- 视频字幕获取

参考文档：
- https://socialsisteryi.github.io/bilibili-API-collect/docs/misc/sign/wbi.html
"""

import hashlib
import json
import time
import urllib.parse
from functools import reduce
from typing import Any

import requests


# WBI 签名用的混淆表
MIXIN_KEY_ENC_TAB = [
    46, 47, 18, 2, 53, 8, 23, 32, 15, 50, 10, 31, 58, 3, 45, 35,
    27, 43, 5, 49, 33, 9, 42, 19, 29, 28, 14, 39, 12, 38, 41, 13,
    37, 48, 7, 16, 24, 55, 40, 61, 26, 17, 0, 1, 60, 51, 30, 4,
    22, 25, 54, 21, 56, 59, 6, 63, 57, 62, 11, 36, 20, 34, 44, 52
]


class BilibiliAPI:
    """B站 API 客户端"""

    def __init__(self, sessdata: str = "", bili_jct: str = "", buvid3: str = "", dedeuserid: str = "", all_cookies: dict = None):
        """
        初始化 API 客户端

        Args:
            sessdata: SESSDATA cookie
            bili_jct: bili_jct cookie
            buvid3: buvid3 cookie
            dedeuserid: DedeUserID cookie
            all_cookies: 所有 cookies 字典（可选，直接设置全部 cookies）
        """
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Referer": "https://www.bilibili.com",
        })

        # 如果提供了全部 cookies，直接设置
        if all_cookies:
            for key, value in all_cookies.items():
                self.session.cookies.set(key, value, domain=".bilibili.com")
        else:
            # 设置单独的 cookies
            if sessdata:
                self.session.cookies.set("SESSDATA", sessdata, domain=".bilibili.com")
            if bili_jct:
                self.session.cookies.set("bili_jct", bili_jct, domain=".bilibili.com")
            if buvid3:
                self.session.cookies.set("buvid3", buvid3, domain=".bilibili.com")
            if dedeuserid:
                self.session.cookies.set("DedeUserID", dedeuserid, domain=".bilibili.com")

        # WBI 密钥缓存
        self._img_key = ""
        self._sub_key = ""

    def _get_mixin_key(self, orig: str) -> str:
        """生成混淆后的密钥"""
        return reduce(lambda s, i: s + orig[i], MIXIN_KEY_ENC_TAB, '')[:32]

    def _get_wbi_keys(self) -> tuple[str, str]:
        """获取 WBI 签名所需的 img_key 和 sub_key"""
        if self._img_key and self._sub_key:
            return self._img_key, self._sub_key

        resp = self.session.get("https://api.bilibili.com/x/web-interface/nav")
        data = resp.json()

        if data["code"] != 0:
            raise Exception(f"获取 WBI 密钥失败: {data['message']}")

        img_url = data["data"]["wbi_img"]["img_url"]
        sub_url = data["data"]["wbi_img"]["sub_url"]

        # 从 URL 中提取密钥
        self._img_key = img_url.rsplit('/', 1)[1].split('.')[0]
        self._sub_key = sub_url.rsplit('/', 1)[1].split('.')[0]

        return self._img_key, self._sub_key

    def _sign_params(self, params: dict[str, Any]) -> dict[str, Any]:
        """对请求参数进行 WBI 签名"""
        img_key, sub_key = self._get_wbi_keys()
        mixin_key = self._get_mixin_key(img_key + sub_key)

        # 添加时间戳
        params["wts"] = int(time.time())

        # 按 key 排序
        params = dict(sorted(params.items()))

        # 过滤特殊字符并 URL 编码
        query = urllib.parse.urlencode(params)

        # 计算签名
        w_rid = hashlib.md5((query + mixin_key).encode()).hexdigest()
        params["w_rid"] = w_rid

        return params

    def get_video_info(self, bvid: str) -> dict:
        """
        获取视频详情

        Args:
            bvid: 视频 BV 号

        Returns:
            视频信息
        """
        resp = self.session.get(
            "https://api.bilibili.com/x/web-interface/view",
            params={"bvid": bvid}
        )
        data = resp.json()

        if data["code"] != 0:
            raise Exception(f"获取视频信息失败: {data['message']}")

        return data["data"]

    def get_video_subtitle(self, bvid: str, aid: int = None, cid: int = None) -> list[dict] | None:
        """
        获取视频字幕（使用 wbi/v2 API）

        Args:
            bvid: 视频 BV 号
            aid: 视频 aid（如果不提供，会自动获取）
            cid: 视频 cid（如果不提供，会自动获取）

        Returns:
            字幕列表，如果没有则返回 None
        """
        # 如果没有提供 aid 或 cid，先获取视频信息
        if aid is None or cid is None:
            try:
                video_info = self.get_video_info(bvid)
                aid = video_info.get("aid")
                cid = video_info.get("cid")
            except Exception:
                return None

        # 使用 wbi/v2 API（与 bilibili_subtitle.py 一致）
        resp = self.session.get(
            "https://api.bilibili.com/x/player/wbi/v2",
            params={"aid": aid, "cid": cid}
        )
        data = resp.json()

        if data["code"] != 0:
            return None

        subtitles = data.get("data", {}).get("subtitle", {}).get("subtitles", [])
        if not subtitles:
            return None

        return subtitles

    def download_subtitle(self, subtitle_url: str) -> list[dict] | None:
        """
        下载字幕内容

        Args:
            subtitle_url: 字幕文件 URL

        Returns:
            字幕内容列表，每项包含 from, to, content
        """
        # 确保 URL 以 https 开头
        if subtitle_url.startswith("//"):
            subtitle_url = "https:" + subtitle_url

        try:
            resp = self.session.get(subtitle_url)
            data = resp.json()
            return data.get("body", [])
        except Exception as e:
            print(f"  [WARNING] 下载字幕失败: {e}")
            return None

    def get_video_subtitle_text(self, bvid: str, aid: int = None, cid: int = None, prefer_lang: str = "zh") -> str | None:
        """
        获取视频字幕的纯文本内容

        Args:
            bvid: 视频 BV 号
            aid: 视频 aid（可选，不提供会自动获取）
            cid: 视频 cid（可选，不提供会自动获取）
            prefer_lang: 优先语言，默认 "zh"（中文）

        Returns:
            字幕纯文本，如果没有则返回 None
        """
        subtitles = self.get_video_subtitle(bvid, aid, cid)
        if not subtitles:
            return None

        # 优先选择中文字幕
        selected_subtitle = None
        for sub in subtitles:
            lan = sub.get("lan", "")
            if prefer_lang in lan or f"ai-{prefer_lang}" in lan:
                selected_subtitle = sub
                break

        if not selected_subtitle:
            selected_subtitle = subtitles[0]

        subtitle_url = selected_subtitle.get("subtitle_url", "")
        if not subtitle_url:
            return None

        subtitle_body = self.download_subtitle(subtitle_url)
        if not subtitle_body:
            return None

        # 转换为纯文本
        return "\n".join(item.get("content", "") for item in subtitle_body)

    def get_update_videos(self, mid: int, page: int = 1, page_size: int = 30, order: str = "pubdate") -> dict:
        """
        获取UP主的视频列表

        Args:
            mid: UP主的 mid（用户ID）
            page: 页码，从1开始
            page_size: 每页视频数量，最大50
            order: 排序方式，"pubdate"(最新发布) 或 "click"(最多播放)

        Returns:
            包含视频列表和UP主信息的字典
        """
        params = {
            "mid": mid,
            "ps": min(page_size, 50),  # B站限制最大50
            "pn": page,
            "order": order,
        }

        # 该接口需要 WBI 签名
        signed_params = self._sign_params(params)

        resp = self.session.get(
            "https://api.bilibili.com/x/space/wbi/arc/search",
            params=signed_params
        )
        data = resp.json()

        if data["code"] != 0:
            raise Exception(f"获取UP主视频失败: {data['message']}")

        return data["data"]

    def get_update_info(self, mid: int) -> dict:
        """
        获取UP主的基本信息

        Args:
            mid: UP主的 mid（用户ID）

        Returns:
            UP主信息字典
        """
        resp = self.session.get(
            "https://api.bilibili.com/x/space/acc/info",
            params={"mid": mid}
        )
        data = resp.json()

        if data["code"] != 0:
            raise Exception(f"获取UP主信息失败: {data['message']}")

        return data["data"]

    def search_user(self, keyword: str, page: int = 1, page_size: int = 20) -> dict:
        """
        根据用户名搜索B站用户

        Args:
            keyword: 搜索关键词（用户名）
            page: 页码，从1开始
            page_size: 每页数量，默认20

        Returns:
            搜索结果字典，包含用户列表
        """
        params = {
            "search_type": "bili_user",
            "keyword": keyword,
            "page": page,
            "page_size": page_size,
        }

        resp = self.session.get(
            "https://api.bilibili.com/x/web-interface/search/type",
            params=params
        )
        data = resp.json()

        if data["code"] != 0:
            raise Exception(f"搜索用户失败: {data['message']}")

        return data.get("data", {})

    def get_update_dynamics(self, mid: int, offset: str = "") -> dict:
        """
        获取UP主的动态列表

        Args:
            mid: UP主的 mid（用户ID）
            offset: 分页偏移量（用于翻页，首次请求留空）

        Returns:
            动态列表数据
        """
        params = {"host_mid": mid}
        if offset:
            params["offset"] = offset

        resp = self.session.get(
            "https://api.bilibili.com/x/polymer/web-dynamic/v1/feed/space",
            params=params
        )
        data = resp.json()

        if data["code"] != 0:
            raise Exception(f"获取UP主动态失败: {data['message']}")

        return data["data"]


def format_duration(seconds: int) -> str:
    """格式化时长"""
    m, s = divmod(seconds, 60)
    h, m = divmod(m, 60)
    if h > 0:
        return f"{h}小时{m}分{s}秒"
    return f"{m}分{s}秒"


def format_number(num: int) -> str:
    """格式化数字（万）"""
    if num >= 10000:
        return f"{num / 10000:.1f}万"
    return str(num)


def format_timestamp(ts: int) -> str:
    """格式化时间戳"""
    import datetime
    dt = datetime.datetime.fromtimestamp(ts)
    return dt.strftime("%Y-%m-%d %H:%M")

```

### get_mid.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 user_cache.json 中根据用户名获取 mid"""

import json
import os
import sys

CACHE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "user_cache.json")


def get_mid(username: str) -> int | None:
    """根据用户名从 user_cache.json 获取 mid，不区分大小写"""
    if not os.path.exists(CACHE_FILE):
        return None

    with open(CACHE_FILE, "r", encoding="utf-8") as f:
        cache = json.load(f)

    key = username.lower()
    for k, v in cache.items():
        if k.lower() == key:
            return v.get("mid")
    return None


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(f"用法: python3 {sys.argv[0]} <用户名>", file=sys.stderr)
        sys.exit(1)

    username = sys.argv[1]
    mid = get_mid(username)

    if mid is not None:
        print(mid)
    else:
        print("NOT_FOUND")
        sys.exit(1)
```

### requirements.txt

```text
requests>=2.28.0
```

### update_viewer.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
B站UP主查看器 - 简化版

功能：
- 查看指定UP主的最新视频
- 查看指定UP主的最新动态

使用方法：
    # 查看最新视频
    python update_viewer.py --mid 946974 --videos

    # 查看最新动态
    python update_viewer.py --mid 946974 --dynamics

    # 同时查看视频和动态
    python update_viewer.py --mid 946974 --videos --dynamics
"""

import argparse
import json
import os
import re
import sys

from bilibili_api import BilibiliAPI, format_number, format_timestamp, format_duration

# 用户缓存文件路径（与脚本同目录）
USER_CACHE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "user_cache.json")


def load_user_cache() -> dict:
    """加载本地用户缓存"""
    if os.path.exists(USER_CACHE_FILE):
        try:
            with open(USER_CACHE_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return {}
    return {}


def save_user_cache(cache: dict):
    """保存用户缓存到本地 JSON 文件"""
    try:
        with open(USER_CACHE_FILE, "w", encoding="utf-8") as f:
            json.dump(cache, f, ensure_ascii=False, indent=2)
    except IOError as e:
        print(f"  [WARNING] 保存用户缓存失败: {e}")


def cache_search_results(keyword: str, users: list):
    """将搜索结果写入缓存（按用户名和 mid 双重索引）"""
    cache = load_user_cache()
    for user in users:
        mid = user.get("mid", 0)
        uname = re.sub(r'<[^>]+>', '', user.get("uname", ""))
        if mid and uname:
            entry = {
                "mid": mid,
                "uname": uname,
                "fans": user.get("fans", 0),
                "videos": user.get("videos", 0),
                "level": user.get("level", 0),
                "usign": user.get("usign", ""),
            }
            # 以用户名（小写）为 key 存储
            cache[uname.lower()] = entry
    save_user_cache(cache)


def lookup_cache(keyword: str) -> list:
    """从缓存中查找用户，支持模糊匹配"""
    cache = load_user_cache()
    keyword_lower = keyword.lower()

    # 精确匹配
    if keyword_lower in cache:
        return [cache[keyword_lower]]

    # mid 精确匹配
    if keyword in cache:
        return [cache[keyword]]

    # 模糊匹配：关键词包含在用户名中
    results = []
    seen_mids = set()
    for key, entry in cache.items():
        if not key.isdigit() and keyword_lower in key:
            mid = entry.get("mid", 0)
            if mid not in seen_mids:
                results.append(entry)
                seen_mids.add(mid)
    return results


def parse_cookies(cookies_str: str) -> dict:
    """解析cookies字符串"""
    result = {}
    for item in cookies_str.split(';'):
        item = item.strip()
        if '=' in item:
            key, value = item.split('=', 1)
            result[key.strip()] = value.strip()
    return result


def show_update_info(api: BilibiliAPI, mid: int):
    """显示UP主基本信息"""
    try:
        info = api.get_update_info(mid)
        name = info.get("name", "未知")
        sign = info.get("sign", "")
        face = info.get("face", "")
        
        print(f"\n{'='*60}")
        print(f"👤 UP主: {name}")
        print(f"   mid: {mid}")
        if sign:
            print(f"   签名: {sign[:50]}{'...' if len(sign) > 50 else ''}")
        print(f"{'='*60}")
        
        return info
    except Exception as e:
        print(f"[ERROR] 获取UP主信息失败: {e}")
        return None


def show_latest_videos(api: BilibiliAPI, mid: int, count: int = 10):
    """显示最新视频列表"""
    print(f"\n📹 最新视频 (最近{count}个)")
    print("-" * 60)
    
    try:
        data = api.get_update_videos(mid, page=1, page_size=count, order="pubdate")
        videos = data.get("list", {}).get("vlist", [])
        
        if not videos:
            print("  暂无视频")
            return []
        
        for i, video in enumerate(videos, 1):
            title = video.get("title", "")
            bvid = video.get("bvid", "")
            play = video.get("play", 0)
            pubdate = video.get("created", 0)
            length = video.get("length", "")
            comment = video.get("comment", 0)
            
            print(f"\n  {i}. {title}")
            print(f"     📊 播放: {format_number(play)} | 评论: {comment}")
            print(f"     ⏱️  时长: {length} | 发布: {format_timestamp(pubdate)}")
            print(f"     🔗 https://www.bilibili.com/video/{bvid}")
        
        print()
        return videos
        
    except Exception as e:
        print(f"  [ERROR] 获取视频列表失败: {e}")
        return []


def show_latest_dynamics(api: BilibiliAPI, mid: int, count: int = 10):
    """显示最新动态列表"""
    print(f"\n📢 最新动态 (最近{count}条)")
    print("-" * 60)
    
    try:
        data = api.get_update_dynamics(mid)
        items = data.get("items", [])
        
        if not items:
            print("  暂无动态")
            return []
        
        shown = 0
        for item in items:
            if shown >= count:
                break
            
            # 解析动态类型和内容
            dynamic_type = item.get("type", "")
            modules = item.get("modules", {})
            
            # 获取作者信息
            author_module = modules.get("module_author", {})
            pub_time = author_module.get("pub_time", "")
            pub_action = author_module.get("pub_action", "")
            
            # 获取动态内容
            dynamic_module = modules.get("module_dynamic", {})
            desc = dynamic_module.get("desc", {})
            text = desc.get("text", "") if desc else ""
            
            # 获取主体内容（如视频、专栏等）
            major = dynamic_module.get("major", {})
            major_type = major.get("type", "") if major else ""
            
            shown += 1
            print(f"\n  {shown}. [{pub_time}] {pub_action if pub_action else '发布动态'}")
            
            # 根据动态类型显示不同内容
            if dynamic_type == "DYNAMIC_TYPE_AV":
                # 视频动态
                archive = major.get("archive", {})
                title = archive.get("title", "")
                bvid = archive.get("bvid", "")
                play = archive.get("stat", {}).get("play", "")
                
                print(f"     📹 视频: {title}")
                if text:
                    print(f"     💬 {text[:80]}{'...' if len(text) > 80 else ''}")
                print(f"     🔗 https://www.bilibili.com/video/{bvid}")
                
            elif dynamic_type == "DYNAMIC_TYPE_DRAW":
                # 图文动态
                draw = major.get("draw", {})
                items_count = len(draw.get("items", []))
                
                if text:
                    print(f"     💬 {text[:100]}{'...' if len(text) > 100 else ''}")
                if items_count > 0:
                    print(f"     🖼️  包含 {items_count} 张图片")
                    
            elif dynamic_type == "DYNAMIC_TYPE_WORD":
                # 纯文字动态
                if text:
                    print(f"     💬 {text[:150]}{'...' if len(text) > 150 else ''}")
                    
            elif dynamic_type == "DYNAMIC_TYPE_ARTICLE":
                # 专栏文章
                article = major.get("article", {})
                title = article.get("title", "")
                
                print(f"     📝 专栏: {title}")
                if text:
                    print(f"     💬 {text[:80]}{'...' if len(text) > 80 else ''}")
                    
            elif dynamic_type == "DYNAMIC_TYPE_FORWARD":
                # 转发动态
                if text:
                    print(f"     🔄 转发: {text[:100]}{'...' if len(text) > 100 else ''}")
                    
            else:
                # 其他类型
                if text:
                    print(f"     💬 {text[:100]}{'...' if len(text) > 100 else ''}")
                else:
                    print(f"     📌 类型: {dynamic_type}")
        
        print()
        return items[:count]
        
    except Exception as e:
        print(f"  [ERROR] 获取动态列表失败: {e}")
        return []


def _print_user_list(users: list, source: str = ""):
    """统一格式化打印用户列表"""
    for i, user in enumerate(users, 1):
        mid = user.get("mid", 0)
        uname = re.sub(r'<[^>]+>', '', user.get("uname", ""))
        usign = user.get("usign", "")
        fans = user.get("fans", 0)
        videos = user.get("videos", 0)
        level = user.get("level", 0)

        print(f"\n  {i}. {uname}")
        print(f"     🆔 mid: {mid}")
        print(f"     👥 粉丝: {format_number(fans)} | 视频: {videos} | 等级: Lv{level}")
        if usign:
            print(f"     📝 签名: {usign[:60]}{'...' if len(usign) > 60 else ''}")
        print(f"     🔗 https://space.bilibili.com/{mid}")
    print()


def show_search_results(api: BilibiliAPI, keyword: str, count: int = 10):
    """搜索用户并显示结果（优先使用本地缓存）"""
    print(f"\n🔍 搜索用户: \"{keyword}\"")
    print("-" * 60)

    # 先查本地缓存
    cached = lookup_cache(keyword)
    if cached:
        print(f"  📦 命中本地缓存（共 {len(cached)} 条）")
        _print_user_list(cached[:count])
        return cached[:count]

    # 缓存未命中，调用 API 搜索
    try:
        data = api.search_user(keyword, page=1, page_size=count)
        users = data.get("result", [])

        if not users:
            print("  未找到匹配的用户")
            return []

        # 写入缓存
        cache_search_results(keyword, users)

        _print_user_list(users)
        return users

    except Exception as e:
        print(f"  [ERROR] 搜索用户失败: {e}")
        return []


def main():
    parser = argparse.ArgumentParser(
        description="B站UP主查看器 - 查看指定UP主的最新视频和动态",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  # 根据用户名搜索UP主（获取 mid）
  python update_viewer.py --search "影视飓风"

  # 查看UP主最新视频
  python update_viewer.py --mid 946974 --videos
  
  # 查看UP主最新动态
  python update_viewer.py --mid 946974 --dynamics
  
  # 同时查看视频和动态
  python update_viewer.py --mid 946974 --videos --dynamics
  
  # 指定显示数量
  python update_viewer.py --mid 946974 --videos --count 5
        """
    )
    
    parser.add_argument("--mid", type=int, help="UP主的 mid（用户ID）")
    parser.add_argument("--search", "-s", type=str, help="根据用户名搜索UP主（获取 mid）")
    parser.add_argument("--videos", "-v", action="store_true", help="显示最新视频")
    parser.add_argument("--dynamics", "-d", action="store_true", help="显示最新动态")
    parser.add_argument("--count", "-n", type=int, default=3, help="显示数量（默认3）")
    
    args = parser.parse_args()

    # 必须提供 --mid 或 --search 其中之一
    if not args.mid and not args.search:
        parser.error("必须提供 --mid 或 --search 参数")
    
    # 获取 cookies
    cookies_str = os.environ.get('BILIBILI_COOKIES', '')
    if not cookies_str:
        print("错误：必须提供 --cookies 参数或设置 BILIBILI_COOKIES 环境变量")
        print("\n获取方法：")
        print("  1. 登录 B站")
        print("  2. F12 打开开发者工具 → Network 选项卡")
        print("  3. 刷新页面，找到任意请求")
        print("  4. 复制 Request Headers 中的 Cookie 值")
        sys.exit(1)
    
    # 解析 cookies
    all_cookies = parse_cookies(cookies_str)
    
    # 创建 API 客户端
    api = BilibiliAPI(all_cookies=all_cookies)

    # 搜索模式
    if args.search:
        show_search_results(api, args.search, args.count)
        sys.exit(0)
    
    # 如果没有指定任何显示选项，默认显示视频
    if not args.videos and not args.dynamics:
        args.videos = True
    
    # 显示UP主信息
    info = show_update_info(api, args.mid)
    if not info:
        sys.exit(1)
    
    # 显示视频
    if args.videos:
        show_latest_videos(api, args.mid, args.count)
    
    # 显示动态
    if args.dynamics:
        show_latest_dynamics(api, args.mid, args.count)
    
    print("=" * 60)


if __name__ == "__main__":
    main()
```

