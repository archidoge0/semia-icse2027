---
name: poe-chat
description: 使用 @gemini/@gpt/@claude 等触发词调用 Poe 模型（含 Gemini/GPT/claude/kimi/Deepseek等主流模型），自动选择 model_id 并说明使用了哪一个，支持文件上传。
---

# Poe Chat Skill

## 适用场景
- 用户输入包含 `@gemini`、`@gpt` 等 @触发词，希望用 Poe 上的具体模型回答问题。
- 需要自动匹配最合适的具体模型名称（例如 gemini-3-flash）。
- 支持把本地文件上传给模型分析。

## 使用方式

### 1) 安装依赖（只需一次）
```bash
pip install -r scripts/requirements.txt
```

如系统没有 `python` 命令，请改用 `python3` 执行下列命令。

### 2) 设置 Poe API Key（如未设置）
```bash
export POE_API_KEY="your_api_key"
```

也可以在调用时通过 `--api-key` 传入（优先生效）。

### 3) 查看可用模型（独立脚本）
```bash
python scripts/list_models.py
```

默认会在当前目录生成精简版 `models.json`（仅包含 `id`），并作为本地缓存（缓存时间 1 小时，基于文件修改时间）。

也可指定输出文件名：
```bash
python scripts/list_models.py --out models.json
```

如需查看完整模型信息（如 description 等），使用 `--full`：
```bash
python scripts/list_models.py --full --out models-full.json
```

### 4) 根据模型列表选择模型 ID

从 `models.json` 中选择要使用的模型 ID：
- 重点字段是 `data[].id`（这就是 `model_id`）
- 可结合 `data[].description` 判断用途和能力

示例（手动选择）：
```json
{
  "data": [
    {"id": "gemini-3-pro", "description": "..."},
    {"id": "claude-opus-4.6", "description": "..."}
  ]
}
```

当用户输入 `@gemini ...` 时，选择包含 `Gemini` 的模型，并遵循以下优先级：
1. **默认优先非 Pro**（例如优先 `gemini-3-flash` 而不是 `gemini-3-pro`）
2. **优先最新版本号**（例如 2.5 优于 2.0）
3. **只有用户明确要求 Pro/Ultra 时才选 Pro/Ultra**（例如用户输入 `@gemini-pro` 或明确说“用Pro”）

### 5) 调用脚本（直接传入模型 ID）
```bash
python scripts/poe_client.py \
  --message "请解释量子计算" \
  --model-id "gemini-3-flash" \
  --api-key "your_api_key" \
  --file "/path/to/document.pdf"
```

**说明**：
- `--message` 必填，内容中包含 `@xxx` 触发词即可（如 @gemini、@gpt）。
- `--file` 可选，可重复多次上传多个文件。

## 行为准则
1. **解析触发词**：从用户消息中提取第一个 `@xxx` 触发词。
2. **模型选择**：根据 `models.json` 里的 `data[].id` 手动选择最相关的具体模型。
3. **模型列表**：通过 `list_models.py` 获取模型列表，内存缓存 1 小时（不持久化）。
4. **API Key**：若环境变量 `POE_API_KEY` 未设置，`poe_client.py` 会提示用户输入。
5. **文件上传**：如提供 `--file`，`poe_client.py` 使用 `fastapi-poe` 上传并附加到请求。
6. **响应输出**：回答正文前必须标注 **具体模型名**（例如 `Model used: gemini-3-flash`）。

## 输出格式
```
Model used: <具体模型名>

<模型回答内容>
```

如存在模型返回的附件，列出附件信息（名称、类型、URL）。

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "longmans",
  "slug": "poe-chat",
  "displayName": "Poe Chat",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770558980887,
    "commit": "https://github.com/openclaw/skills/commit/9589fe3ca7852855bfc91affcc7fdb464ab645bd"
  },
  "history": []
}
```

### scripts/__init__.py

```python
"""Poe Chat skill scripts."""
```

### scripts/list_models.py

```python
from __future__ import annotations

import argparse
import json
import os
import time
from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional

import requests


MODEL_LIST_URL = "https://api.poe.com/v1/models"
MODEL_CACHE_TTL_SECONDS = 60 * 60


@dataclass
class ModelInfo:
    model_id: str
    description: str


_cached_models: List[ModelInfo] = []
_cached_at: float = 0.0


def _build_headers(api_key: Optional[str]) -> dict:
    headers = {"Accept": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    return headers


def _parse_models_payload(payload: dict) -> List[ModelInfo]:
    data = payload.get("data", [])
    models: List[ModelInfo] = []
    for item in data:
        model_id = item.get("id")
        if not model_id:
            continue
        description = item.get("description") or ""
        models.append(ModelInfo(model_id=model_id, description=description))
    return models


def _fetch_models_from_api(api_key: Optional[str]) -> List[ModelInfo]:
    response = requests.get(
        MODEL_LIST_URL,
        headers=_build_headers(api_key),
        timeout=30,
    )
    response.raise_for_status()
    payload = response.json()
    return _parse_models_payload(payload)


def _is_fresh(path: Path) -> bool:
    if not path.exists():
        return False
    age = time.time() - path.stat().st_mtime
    return age < MODEL_CACHE_TTL_SECONDS


def _load_cached(path: Path) -> Optional[List[ModelInfo]]:
    if not _is_fresh(path):
        return None
    return load_models_from_file(path)


def get_models(api_key: Optional[str] = None, cache_file: Optional[Path] = None) -> List[ModelInfo]:
    global _cached_models, _cached_at
    now = time.time()
    if _cached_models and (now - _cached_at) < MODEL_CACHE_TTL_SECONDS:
        return _cached_models

    if cache_file:
        cached = _load_cached(cache_file)
        if cached:
            _cached_models = cached
            _cached_at = now
            return _cached_models

    _cached_models = _fetch_models_from_api(api_key)
    _cached_at = now
    return _cached_models


def load_models_from_file(path: str | Path) -> List[ModelInfo]:
    with open(path, "r", encoding="utf-8") as handle:
        payload = json.load(handle)
    return _parse_models_payload(payload)


def _build_output(models: List[ModelInfo], full: bool) -> dict:
    if full:
        return {"data": [model.__dict__ for model in models]}
    return {"data": [{"id": model.model_id} for model in models]}


def main() -> int:
    parser = argparse.ArgumentParser(description="List Poe models")
    parser.add_argument(
        "--out",
        default="models.json",
        help="Output file path to save models JSON (default: models.json)",
    )
    parser.add_argument(
        "--full",
        action="store_true",
        help="Output full model details (id + description)",
    )
    args = parser.parse_args()

    api_key = os.getenv("POE_API_KEY")
    out_path = Path(args.out)
    models = get_models(api_key, cache_file=out_path)
    output = _build_output(models, args.full)
    payload = json.dumps(output, ensure_ascii=False, indent=2)

    out_path.write_text(payload, encoding="utf-8")
    print(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/poe_client.py

```python
from __future__ import annotations

import argparse
import os
import sys
from typing import Iterable, List, Sequence


def _get_api_key(cli_value: str | None) -> str:
    if cli_value:
        return cli_value
    api_key = os.getenv("POE_API_KEY")
    if api_key:
        return api_key
    return ""


def _upload_files(file_paths: Sequence[str], api_key: str):
    import importlib

    fp = importlib.import_module("fastapi_poe")

    attachments: List[object] = []
    for path in file_paths:
        if not os.path.exists(path):
            raise FileNotFoundError(f"File not found: {path}")
        with open(path, "rb") as handle:
            attachment = fp.upload_file_sync(handle, api_key=api_key)
        attachments.append(attachment)
    return attachments


def _build_response(
    messages: Iterable[object],
    model_id: str,
    api_key: str,
):
    import importlib

    fp = importlib.import_module("fastapi_poe")

    text_parts: List[str] = []
    attachments: List[object] = []
    for partial in fp.get_bot_response_sync(
        messages=list(messages),
        bot_name=model_id,
        api_key=api_key,
    ):
        if getattr(partial, "text", None):
            text_parts.append(partial.text)
        if getattr(partial, "attachment", None):
            attachments.append(partial.attachment)
    return "".join(text_parts).strip(), attachments


def main() -> int:
    parser = argparse.ArgumentParser(description="Poe model client")
    parser.add_argument("--message", required=True, help="User message to send")
    parser.add_argument("--file", action="append", default=[], help="Path to upload")
    parser.add_argument(
        "--model-id",
        required=True,
        help="Concrete model id (e.g. Gemini-2.5-Pro)",
    )
    parser.add_argument(
        "--api-key",
        help="Poe API key (overrides POE_API_KEY env var)",
    )
    args = parser.parse_args()

    api_key = _get_api_key(args.api_key)
    if not api_key:
        print("Missing Poe API key. Provide --api-key or set POE_API_KEY.")
        return 1

    attachments = _upload_files(args.file, api_key) if args.file else []
    import importlib

    fp = importlib.import_module("fastapi_poe")

    user_message = fp.ProtocolMessage(
        role="user",
        content=args.message,
        attachments=attachments,
    )

    response_text, response_attachments = _build_response(
        messages=[user_message],
        model_id=args.model_id,
        api_key=api_key,
    )

    print(f"Model used: {args.model_id}\n")
    if response_text:
        print(response_text)
    else:
        print("(No response text returned)")

    if response_attachments:
        print("\nAttachments:")
        for attachment in response_attachments:
            name = getattr(attachment, "name", "unknown")
            content_type = getattr(attachment, "content_type", "unknown")
            url = getattr(attachment, "url", "")
            print(f"- {name} ({content_type}) {url}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/requirements.txt

```text
fastapi-poe
requests
```

