---
name: 每日科技播报
description: 从可抓取信息源（新浪科技、IT之家等）拉取当日科技新闻标题，生成简报并输出。无需 API Key，适合定时任务与手动触发。当用户要求执行每日科技播报、科技新闻简报、今日科技要闻时使用此技能。
description_en: "Fetch daily tech headlines from configurable sources (Sina Tech, IT Home). No API Key. Use for cron or when user asks for daily tech broadcast / tech news digest."
metadata:
  clawdbot:
    emoji: "📰"
    requires:
      bins: ["python3.11"]
    primaryEnv: null
---

# 每日科技播报

从**可配置信息源**（新浪科技、IT之家等）抓取当日科技新闻标题，生成简报纯文本。**不依赖任何 API Key**，token 消耗低，适合 OpenClaw cron 定时推送或人工触发。

## 触发条件

当用户提到以下内容时使用此技能：
- 「执行每日科技播报」「今日科技新闻简报」「科技要闻」
- 「每日科技播报」「推一下科技新闻」
- 定时任务消息中明确要求使用「每日科技播报」技能

## 信息源列表（可维护）

脚本内维护的信息源（无需 API Key，直接 HTTP 抓取）：

| 来源     | URL                     | 说明         |
|----------|-------------------------|--------------|
| 新浪科技 | https://tech.sina.com.cn/ | 优先，已验证 |
| IT之家   | https://www.ithome.com/   | 备选         |

可在 `scripts/broadcast.py` 的 `NEWS_SOURCES` 中增删或调整顺序。

## 使用方法

### 推荐 exec 命令（供 cron 或 AI 调用）

```bash
cd <workspace>/skills/daily-tech-broadcast/scripts && python3.11 broadcast.py 2>&1
```

- 简报正文**仅输出到 stdout**，供消息发送；调试信息在 stderr。
- 无需设置环境变量或 API Key。

### 手动执行

```bash
cd <workspace>/skills/daily-tech-broadcast/scripts
python3.11 broadcast.py
```

## 定时任务配置示例

在 OpenClaw cron 中，将每日科技播报任务的 `payload.message` 设为（与第二件事一致）：

```
请使用每日科技播报技能，执行播报并将结果发送到当前频道。使用命令：cd <workspace>/skills/daily-tech-broadcast/scripts && python3.11 broadcast.py 2>&1
```

- 不要使用「搜索今日重要科技新闻」等表述，以免 AI 误用 web_search（需 API Key）。
- 保持 `deliver: true` 及正确的 `channel`、`to`，以便结果投递到目标频道。

## 依赖

仅使用 Python 3 标准库（`urllib`、`html.parser`、`re` 等），无需安装额外包。若需扩展为其他源或解析方式，可参考目录下 `requirements.txt`。

## 故障与降级

- 单源失败时，脚本会继续使用其他源，不会整体失败。
- 若全部抓取失败，会输出一段降级提示文案（仍通过 stdout），便于用户知晓。

---

## English summary

- **What**: Fetch daily tech news headlines from configurable sources (Sina Tech, IT Home), output a digest to stdout. No API Key.
- **When to use**: User says “daily tech broadcast”, “tech news digest”, “今日科技播报”, or cron payload asks for this skill.
- **Run**: `cd <path>/scripts && python3.11 broadcast.py 2>&1`
- **Data sources**: Edit `NEWS_SOURCES` in `scripts/broadcast.py` to add/remove/reorder sources.

## [Additional Markdown]

### README.md

# Daily Tech Broadcast Skill / 每日科技播报 Skill

Fetch daily tech news headlines from configurable sources (e.g. Sina Tech, IT Home), output a short digest. **No API Key required.** Suitable for OpenClaw/Clawdbot cron or manual trigger.

从可抓取信息源（新浪科技、IT之家等）拉取当日科技新闻标题，生成简报。**无需 API Key**，适合 OpenClaw/Clawdbot 定时推送或手动触发。

---

## 中文说明

## 用途

- 定时任务：每天固定时间向 Discord/飞书等频道推送「每日科技新闻简报」
- 手动触发：用户说「执行每日科技播报」时生成并返回简报
- Token 消耗低（exec 脚本输出，无需大段网页注入模型）

## 安装

1. 将本目录**整体拷贝**到你的 OpenClaw workspace 的 `skills/` 下，例如：
   ```text
   <workspace>/skills/daily-tech-broadcast/
   ├── README.md
   ├── SKILL.md
   ├── requirements.txt
   └── scripts/
       └── broadcast.py
   ```
2. 依赖：仅用 Python 3 标准库，无需 `pip install`。若需扩展可参考 `requirements.txt`。
3. 确保 `python3.11`（或 `python3`）可用。

## 运行

```bash
cd skills/daily-tech-broadcast/scripts
python3.11 broadcast.py
```

简报输出到 stdout，可直接作为消息内容发送。

## 定时任务配置示例（OpenClaw cron）

在 cron 的 `payload.message` 中使用（替换路径为你的 workspace 路径）：

```text
请使用每日科技播报技能，执行播报并将结果发送到当前频道。使用命令：cd <workspace>/skills/daily-tech-broadcast/scripts && python3.11 broadcast.py 2>&1
```

例如 workspace 为 `/path/to/your/workspace` 时：

```text
请使用每日科技播报技能，执行播报并将结果发送到当前频道。使用命令：cd /path/to/your/workspace/skills/daily-tech-broadcast/scripts && python3.11 broadcast.py 2>&1
```

保持 `deliver: true` 及正确的 `channel`、`to`，以便结果投递到目标频道。

## 信息源列表（可维护）

| 来源     | URL                     |
|----------|-------------------------|
| 新浪科技 | https://tech.sina.com.cn/ |
| IT之家   | https://www.ithome.com/   |

在 `scripts/broadcast.py` 的 `NEWS_SOURCES` 中可增删或调整顺序。无需 API Key，直接 HTTP 抓取。

## 故障与降级

- 单源失败时继续使用其他源。
- 若全部失败，会输出一段降级提示（仍通过 stdout），便于用户知晓。

## 发布为独立仓库（B）

在 GitHub 上新建仓库后，将本目录**全部内容**（含 `SKILL.md`、`scripts/`、`README.md`、`requirements.txt`、`.gitignore`、`_meta.json`、`.clawhub/origin.json`）推送上去即可。他人可 clone 后拷贝到自己的 workspace `skills/` 使用。

## ClawHub 发布（C）

目录已包含 `_meta.json` 与 `.clawhub/origin.json`，符合 ClawHub 规范。

**在本地发布到 ClawHub 的步骤：**

1. **登录（仅需一次）**  
   - 若在**有浏览器的电脑**上：直接运行 `npx clawhub login`，按提示在浏览器里用 GitHub 完成授权即可。  
   - 若在**无浏览器的远程服务器**上：需要先在**你本地有浏览器的电脑**上运行一次 `npx clawhub login` 完成授权，然后在本地找到 ClawHub 存的 token（见下方「远程用 token 登录」），在远程执行：  
     `npx clawhub login --token <粘贴token> --no-browser`  
     这样远程环境就视为已登录，之后可在远程执行 `publish`。
2. 在仓库根或本 skill 父级目录执行：
   ```bash
   npx clawhub publish skills/daily-tech-broadcast --slug daily-tech-broadcast --name "每日科技播报" --version 1.0.0 --changelog "Initial release: 新浪科技/IT之家抓取，无需 API Key"
   ```
   若从本目录执行则路径改为 `.`：
   ```bash
   cd /path/to/daily-tech-broadcast-skill
   npx clawhub publish . --slug daily-tech-broadcast --name "每日科技播报" --version 1.0.0 --changelog "Initial release"
   ```

## 开放与许可

本 Skill 可单独复制、修改、分发。推送到独立仓库或通过 ClawHub 安装时，保持本目录结构即可。

---

## English

**Daily Tech Broadcast** pulls headlines from configurable, scrapable sources (Sina Tech, IT Home, etc.) and prints a short digest to stdout. No API Key needed; low token usage.

### Use cases

- **Cron**: Push a daily tech digest to Discord/Feishu/etc. at a fixed time.
- **Manual**: When the user says “run daily tech broadcast”, generate and return the digest.

### Install

1. Copy this directory into your OpenClaw workspace `skills/` (e.g. `<workspace>/skills/daily-tech-broadcast/`).
2. No extra deps: Python 3 stdlib only. Ensure `python3.11` (or `python3`) is available.

### Run

```bash
cd skills/daily-tech-broadcast/scripts
python3.11 broadcast.py
```

Output goes to stdout and can be sent as the message body.

### Cron (OpenClaw)

Set `payload.message` to (replace path with your workspace):

```text
请使用每日科技播报技能，执行播报并将结果发送到当前频道。使用命令：cd <workspace>/skills/daily-tech-broadcast/scripts && python3.11 broadcast.py 2>&1
```

Keep `deliver: true` and correct `channel` / `to` so the result is delivered.

### Data sources (customizable)

| Source   | URL                         |
|----------|-----------------------------|
| Sina Tech| https://tech.sina.com.cn/   |
| IT Home  | https://www.ithome.com/     |

You can add, remove, or reorder sources in `scripts/broadcast.py` → `NEWS_SOURCES`. No API Key; plain HTTP fetch.

### Troubleshooting

- If one source fails, others are still used.
- If all fail, a short fallback message is still printed to stdout.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wangyaok1",
  "slug": "daily-tech-broadcast",
  "displayName": "每日科技播报",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770799317781,
    "commit": "https://github.com/openclaw/skills/commit/634cf65009d7a632cfd62b1fc102eea2cf9ddde2"
  },
  "history": []
}
```

### requirements.txt

```text
# 每日科技播报 Skill 仅使用 Python 3 标准库（urllib、html.parser 等），无需额外依赖。
# 若未来扩展使用 requests/beautifulsoup4，可取消下一行注释并安装：
# requests>=2.28.0
# beautifulsoup4>=4.11.0
```

### scripts/broadcast.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
每日科技播报 - 从可抓取信息源拉取标题并生成简报。
仅将简报正文输出到 stdout，调试信息输出到 stderr。
无需 API Key，支持 UTF-8。
"""

import sys
import re
from datetime import datetime
from urllib.request import urlopen, Request
from urllib.error import URLError, HTTPError
from urllib.parse import urljoin

# 信息源列表（可配置、可扩展）：名称 -> 首页 URL
# 优先使用已验证可抓取、无需 API Key 的源
NEWS_SOURCES = [
    {"name": "新浪科技", "url": "https://tech.sina.com.cn/"},
    {"name": "IT之家", "url": "https://www.ithome.com/"},
]

# 简报最多条数
MAX_ITEMS = 12
# 请求超时（秒）
TIMEOUT = 15
# User-Agent，避免被拒
UA = "Mozilla/5.0 (compatible; DailyTechBroadcast/1.0)"


def log(msg: str) -> None:
    """调试信息写到 stderr，不污染 stdout。"""
    print(msg, file=sys.stderr)


def fetch_url(url: str) -> str | None:
    """抓取 URL 返回 HTML 文本，失败返回 None。"""
    try:
        req = Request(url, headers={"User-Agent": UA})
        with urlopen(req, timeout=TIMEOUT) as resp:
            raw = resp.read()
            # 尝试常见编码
            for enc in ("utf-8", "gbk", "gb2312"):
                try:
                    return raw.decode(enc, errors="replace")
                except (LookupError, UnicodeDecodeError):
                    continue
            return raw.decode("utf-8", errors="replace")
    except (URLError, HTTPError, OSError) as e:
        log(f"抓取失败 {url}: {e}")
        return None


def _is_article_link(href: str) -> bool:
    """判断是否为文章链接（排除导航、评论等）。"""
    if not href or "comment" in href or "javascript:" in href:
        return False
    if "/doc-" in href or "/tech/" in href or "finance.sina.com.cn/tech" in href:
        return True
    if "sina.com.cn" in href and ("doc-" in href or "article" in href):
        return True
    return False


def _is_nav_or_short(text: str) -> bool:
    """过滤导航、短标签。"""
    if not text or len(text) < 8:
        return True
    nav = ("首页", "客户端", "微博", "视频", "体育", "财经", "博客", "游戏", "众测", "GIF", "科学大家", "新浪")
    return any(text == x or text.startswith(x) for x in nav)


def extract_headlines_sina(html: str, base_url: str) -> list[dict]:
    """从新浪科技首页提取新闻标题与链接（优先文章链接）。"""
    from html.parser import HTMLParser

    class LinkParser(HTMLParser):
        def __init__(self):
            super().__init__()
            self.links = []
            self._in_a = False
            self._current_href = ""
            self._current_text = []

        def handle_starttag(self, tag, attrs):
            if tag == "a":
                self._in_a = True
                self._current_href = ""
                self._current_text = []
                for k, v in attrs:
                    if k == "href" and v:
                        self._current_href = v if v.startswith("http") else urljoin(base_url, v)
                        break

        def handle_endtag(self, tag):
            if tag == "a" and self._in_a:
                self._in_a = False
                text = "".join(self._current_text).strip()
                if not text or not self._current_href:
                    return
                if _is_nav_or_short(text):
                    return
                if len(text) > 120:
                    return
                if not re.search(r"[\u4e00-\u9fff]", text):
                    return
                href = self._current_href
                if "sina.com" not in href or "comment" in href:
                    return
                self.links.append({"title": text, "url": href, "is_article": _is_article_link(href)})

        def handle_data(self, data):
            if self._in_a:
                self._current_text.append(data)

    p = LinkParser()
    try:
        p.feed(html)
    except Exception:
        return []
    # 优先文章链接，再按标题去重
    articles = [{"title": x["title"], "url": x["url"]} for x in p.links if x.get("is_article")]
    others = [{"title": x["title"], "url": x["url"]} for x in p.links if not x.get("is_article")]
    combined = articles + others
    seen = set()
    out = []
    for item in combined:
        t = item["title"]
        if t not in seen:
            seen.add(t)
            out.append(item)
    return out[:MAX_ITEMS]


def extract_headlines_ithome(html: str, base_url: str) -> list[dict]:
    """从 IT之家 首页提取标题与链接。"""
    from html.parser import HTMLParser

    class LinkParser(HTMLParser):
        def __init__(self):
            super().__init__()
            self.links = []
            self._in_a = False
            self._current_href = ""
            self._current_text = []

        def handle_starttag(self, tag, attrs):
            if tag == "a":
                self._in_a = True
                self._current_href = ""
                self._current_text = []
                for k, v in attrs:
                    if k == "href" and v:
                        self._current_href = v if v.startswith("http") else urljoin(base_url, v)
                        break

        def handle_endtag(self, tag):
            if tag == "a" and self._in_a:
                self._in_a = False
                text = "".join(self._current_text).strip()
                if text and 4 <= len(text) <= 100 and "ithome.com" in self._current_href:
                    self.links.append({"title": text, "url": self._current_href})

        def handle_data(self, data):
            if self._in_a:
                self._current_text.append(data)

    p = LinkParser()
    try:
        p.feed(html)
    except Exception:
        return []
    seen = set()
    out = []
    for item in p.links:
        t = item["title"]
        if t not in seen and re.search(r"[\u4e00-\u9fff]", t):
            seen.add(t)
            out.append(item)
    return out[:MAX_ITEMS]


def fetch_news() -> list[dict]:
    """从配置的信息源抓取，返回 [{title, url, source}]，失败降级不抛异常。"""
    all_items = []
    for src in NEWS_SOURCES:
        name, url = src["name"], src["url"]
        html = fetch_url(url)
        if not html:
            continue
        if "sina" in url.lower():
            items = extract_headlines_sina(html, url)
        elif "ithome" in url.lower():
            items = extract_headlines_ithome(html, url)
        else:
            items = []
        for it in items:
            it["source"] = name
            all_items.append(it)
        if len(all_items) >= MAX_ITEMS:
            break
    # 去重（按标题）
    seen = set()
    unique = []
    for it in all_items:
        if it["title"] not in seen:
            seen.add(it["title"])
            unique.append(it)
    return unique[:MAX_ITEMS]


def generate_broadcast(items: list[dict]) -> str:
    """生成简报纯文本（UTF-8）。"""
    today = datetime.now().strftime("%Y年%m月%d日")
    lines = [
        f"# 📰 每日科技新闻简报",
        f"**{today}**",
        "",
    ]
    if not items:
        lines.extend(["暂无抓取到的新鲜条目，请稍后再试或检查网络。", ""])
    else:
        for i, it in enumerate(items, 1):
            lines.append(f"{i}. **{it['title']}**")
            lines.append(f"   来源：{it.get('source', '科技媒体')}")
            lines.append("")
    lines.append("---")
    lines.append("*由每日科技播报 Skill 生成，无需 API Key。*")
    return "\n".join(lines)


def main() -> int:
    """仅将简报输出到 stdout；错误信息到 stderr。"""
    try:
        items = fetch_news()
        text = generate_broadcast(items)
        # 仅 stdout 输出简报，供 cron/消息发送使用
        print(text, flush=True)
        return 0
    except Exception as e:
        log(f"broadcast 异常: {e}")
        # 仍输出一段降级文案，避免完全空白
        fallback = f"# 📰 每日科技新闻简报\n\n今日简报生成时遇到问题：{e}\n请稍后重试或检查网络。"
        print(fallback, flush=True)
        return 0  # 返回 0 让上层仍能发送这条降级消息


if __name__ == "__main__":
    sys.exit(main())
```

