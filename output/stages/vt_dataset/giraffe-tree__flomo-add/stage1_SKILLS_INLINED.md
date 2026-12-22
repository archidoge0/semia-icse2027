---
name: flomo-add
description: 通过 Python requests 向 flomo webhook URL 新增一条 memo。使用 scripts/flomo-add.py 从 .flomo.config 读取 url 并发起 POST 请求，支持在 macOS 与 Windows 环境下添加 flomo 笔记。用户需要快速新增 flomo 记录、写入临时想法、或自动化写入单条 memo 时使用。
---

# flomo-add

向 flomo 新增一条 memo（单条写入）。

## 前置入参要求（必须）

执行本技能前，必须先明确并拿到以下入参：

- 当前项目主路径（绝对路径），例如 `/Users/xxx/project-name`
- memo 文本内容（即本次要写入 flomo 的 `content`）

必须在“当前项目主路径”下存在 `.flomo.config`，并且包含 `url=<flomo webhook url>`。

## 配置（必须）

在项目主路径下创建 `.flomo.config`，并包含 `url=<flomo webhook url>`。

### `.flomo.config` 格式说明

- **通用规则**：一行一个 `key=value`；以 `#` 开头的行为注释；空行忽略。
- **flomo-add 所需**：`url=<flomo webhook url>`  
  示例：`url=https://flomoapp.com/iwh/M000000/abcdefg0000000000000000000000000/`  
  该 URL 需在 flomo 的「扩展中心 & API」中生成并妥善保管。
- 同一文件可同时包含 `token=` 供 flomo-sync 使用（与 flomo-sync 共用一配置文件）。

## 快速开始

### 1) 使用 Python 脚本（推荐，内部调用 requests）

```bash
# 在项目主路径下执行
python skills/flomo-add/scripts/flomo-add.py --content "Hello, #flomo https://flomoapp.com"
```

可选参数：

- `--config`：指定配置文件路径（默认 `.flomo.config`）
- `--url`：临时覆盖配置里的 `url`
- `--dry-run`：只打印将发送的请求信息，不真正发送

### 2) 直接使用 curl（macOS / Linux）

```bash
curl -X POST "https://flomoapp.com/iwh/M000000/abcdefg0000000000000000000000000/" \
  -H "Content-Type: application/json" \
  --data-binary '{"content":"Hello, #flomo https://flomoapp.com"}'
```

### 3) 直接使用 curl（Windows PowerShell）

```powershell
$url = "https://flomoapp.com/iwh/M000000/abcdefg0000000000000000000000000/"
$body = '{"content":"Hello, #flomo https://flomoapp.com"}'
curl.exe -X POST $url -H "Content-Type: application/json" --data-binary $body
```

## 预期行为

- 成功时：返回 flomo API 响应并退出码为 0
- 失败时：脚本打印错误原因（缺少配置、requests 依赖缺失、HTTP 失败等）并退出非 0

## 文件说明

```text
skills/flomo-add/
├── SKILL.md
├── scripts/
│   └── flomo-add.py
└── assets/   # 预留
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "giraffe-tree",
  "slug": "flomo-add",
  "displayName": "flomo-add",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771568734119,
    "commit": "https://github.com/openclaw/skills/commit/c53b956c1b1f94fdc92b895eadc34488b53e4675"
  },
  "history": []
}
```

### scripts/flomo-add.py

```python
#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import requests


def parse_kv_config(path: Path) -> dict[str, str]:
    if not path.exists():
        raise FileNotFoundError(f"配置文件不存在: {path}")

    config: dict[str, str] = {}
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            continue
        key, value = line.split("=", 1)
        config[key.strip()] = value.strip()
    return config


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="通过 requests 向 flomo 新增一条 memo")
    parser.add_argument("--content", required=True, help="memo 内容")
    parser.add_argument(
        "--config",
        default=".flomo.config",
        help="配置文件路径，默认读取当前目录下 .flomo.config",
    )
    parser.add_argument("--url", help="临时覆盖配置中的 webhook URL")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="只打印将发送的请求信息，不发送请求",
    )
    return parser


def main() -> int:
    args = build_parser().parse_args()
    config_path = Path(args.config).expanduser().resolve()

    try:
        config = parse_kv_config(config_path)
    except FileNotFoundError as exc:
        print(str(exc), file=sys.stderr)
        print("请先在当前目录创建 .flomo.config 并配置 url=<webhook_url>，格式见 skills/flomo-add/SKILL.md", file=sys.stderr)
        return 2

    url = (args.url or config.get("url", "")).strip()
    if not url:
        print("缺少 flomo webhook url。请在 .flomo.config 中设置 url=...", file=sys.stderr)
        return 2

    payload = {"content": args.content}
    headers = {"Content-Type": "application/json"}

    if args.dry_run:
        print("即将发送请求：")
        print(f"POST {url}")
        print(f"Headers: {json.dumps(headers, ensure_ascii=False)}")
        print(f"Body: {json.dumps(payload, ensure_ascii=False)}")
        return 0

    try:
        response = requests.post(url, json=payload, headers=headers, timeout=15)
        response.raise_for_status()
    except requests.RequestException as exc:
        print(f"请求失败: {exc}", file=sys.stderr)
        if getattr(exc, "response", None) is not None and exc.response is not None:
            body = exc.response.text.strip()
            if body:
                print(body, file=sys.stderr)
        return 1

    if response.text.strip():
        print(response.text.strip())
    else:
        print("请求已发送（无响应体）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

