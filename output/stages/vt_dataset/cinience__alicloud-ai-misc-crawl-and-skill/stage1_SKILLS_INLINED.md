---
name: alicloud-ai-misc-crawl-and-skill
description: Refresh the Model Studio models crawl and regenerate derived summaries and `skills/ai/**` skills. Use when the models list or generated skills must be updated.
---

Category: task

# 阿里云 Model Studio 抓取与 Skills 生成

## Prerequisites

- Node.js (for `npx`)
- Python 3
- Network access to the models page

## Workflow

1) Crawl models page (raw markdown)

```bash
npx -y @just-every/crawl \"https://help.aliyun.com/zh/model-studio/models\" > alicloud-model-studio-models.md
```

2) Rebuild summary (models + API/usage links)

```bash
python3 skills/ai/misc/alicloud-ai-misc-crawl-and-skill/scripts/refresh_models_summary.py
```

3) Regenerate skills (creates/updates `skills/ai/**`)

```bash
python3 skills/ai/misc/alicloud-ai-misc-crawl-and-skill/scripts/refresh_alicloud_skills.py
```

## Outputs

- `alicloud-model-studio-models.md`: raw crawl output
- `output/alicloud-model-studio-models-summary.md`: cleaned summary
- `output/alicloud-model-studio-models.json`: structured model list
- `output/alicloud-model-studio-skill-scan.md`: skill coverage report
- `skills/ai/**`: generated skills

## Notes

- Do not invent model IDs or API endpoints; only use links present on the models page.
- After regeneration, update `README.md`, `README.en.md`, and `README.zh-TW.md` if skills list changed.
## References

- Source list: `references/sources.md`

## [Additional Markdown]

### references/sources.md

官方文档来源（用于后续更新）
============================

- https://help.aliyun.com/zh/model-studio/models


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cinience",
  "slug": "alicloud-ai-misc-crawl-and-skill",
  "displayName": "Alicloud Ai Misc Crawl And Skill",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770973171300,
    "commit": "https://github.com/openclaw/skills/commit/7a54a50494b1baa4121555ce9945c0b7eb9bd99e"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1770768422774,
      "commit": "https://github.com/openclaw/skills/commit/5c64860597d383c96ade66121ca1699f4bbc4fdc"
    }
  ]
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Alibaba Cloud AI Misc Crawl And Skill"
  short_description: "Model discovery and skill refresh workflows"
  default_prompt: "Use $alicloud-ai-misc-crawl-and-skill to complete this ai/misc task on Alibaba Cloud."
```

### scripts/refresh_alicloud_skills.py

```python
#!/usr/bin/env python3
"""Analyze Model Studio models summary and suggest skill coverage.

Inputs:
- output/alicloud-model-studio-models.json

Outputs:
- output/alicloud-model-studio-skill-scan.md
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
MODELS_JSON = ROOT / "output" / "alicloud-model-studio-models.json"
OUTPUT_MD = ROOT / "output" / "alicloud-model-studio-skill-scan.md"

KEYWORDS = {
    "image": ["image", "图像", "img", "vision"],
    "video": ["video", "视频", "i2v", "t2v"],
    "audio": ["audio", "语音", "tts", "speech"],
    "asr": ["asr", "语音识别", "转写", "stt"],
    "embedding": ["embedding", "向量", "embed", "rerank"],
    "llm": ["llm", "qwen", "chat", "对话", "文本生成"],
}

KNOWN_SKILLS = {
    "image": "skills/ai/image/alicloud-ai-image-qwen-image",
    "video": "skills/ai/video/alicloud-ai-video-wan-video",
    "audio": "skills/ai/audio/alicloud-ai-audio-tts",
    "embedding": "skills/ai/search/alicloud-ai-search-dashvector",
    "asr": "(missing)",
    "llm": "(missing)",
}


def classify(name: str) -> set[str]:
    name_l = (name or "").lower()
    hits = set()
    for k, words in KEYWORDS.items():
        if any(w in name_l for w in words):
            hits.add(k)
    return hits


def main() -> None:
    if not MODELS_JSON.exists():
        raise SystemExit(f"Missing input: {MODELS_JSON}. Run refresh_models_summary.py first.")

    data = json.loads(MODELS_JSON.read_text(encoding="utf-8"))
    models = data.get("models", [])

    buckets = {k: [] for k in KEYWORDS}
    unknown = []

    for m in models:
        name = m.get("name") or m.get("model_id") or m.get("desc") or ""
        hits = classify(name)
        if not hits:
            unknown.append(m)
            continue
        for h in hits:
            buckets[h].append(m)

    lines = ["# Model Studio 技能覆盖扫描", "", f"- 模型总数: {len(models)}", ""]

    lines.append("## 覆盖建议")
    for k in KEYWORDS:
        lines.append(f"- {k}: {KNOWN_SKILLS.get(k, '(unknown)')}")

    lines.append("")
    lines.append("## 分组统计")
    for k in KEYWORDS:
        lines.append(f"- {k}: {len(buckets[k])}")

    if unknown:
        lines.append("")
        lines.append("## 未分类模型")
        for m in unknown[:50]:
            lines.append(f"- {m.get('name')} | {m.get('url')}")
        if len(unknown) > 50:
            lines.append(f"- ... {len(unknown) - 50} more")

    OUTPUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Saved: {OUTPUT_MD}")


if __name__ == "__main__":
    main()
```

### scripts/refresh_models_summary.py

```python
#!/usr/bin/env python3
"""Build a concise summary from the Model Studio models crawl markdown.

Input:
- alicloud-model-studio-models.md (from npx @just-every/crawl)

Outputs:
- output/alicloud-model-studio-models-summary.md
- output/alicloud-model-studio-models.json
"""

from __future__ import annotations

import json
import re
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
RAW_MD = ROOT / "alicloud-model-studio-models.md"
OUTPUT_DIR = ROOT / "output"

LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^)]+)\)")
MODEL_ID_RE = re.compile(r"[?&]modelId=([^&]+)")
BOLD_RE = re.compile(r"\*\*([^*]{2,50})\*\*")

STOPWORDS = {
    "中国内地",
    "全球",
    "国际",
    "美国部署模式",
    "旗舰模型",
    "最大上下文长度",
    "最低输入价格",
    "最低输出价格",
    "每百万 Token",
    "Token数",
    "Token 数",
    "Token",
    "输入价格",
    "输出价格",
}


def main() -> None:
    if not RAW_MD.exists():
        raise SystemExit(f"Missing input: {RAW_MD}")

    lines = RAW_MD.read_text(encoding="utf-8", errors="ignore").splitlines()

    items = []
    seen_ids = set()
    for line in lines:
        for _, url in LINK_RE.findall(line):
            match = MODEL_ID_RE.search(url)
            if not match:
                continue
            model_id = urllib.parse.unquote(match.group(1).strip())
            if model_id in seen_ids:
                continue
            seen_ids.add(model_id)
            raw = line.strip()
            # Try to extract a short description from the line (before the first link separator).
            desc = raw.split("|", 1)[0].strip()
            desc = re.sub(r"\[.*?\]\(.*?\)", "", desc).strip()
            items.append(
                {
                    "model_id": model_id,
                    "url": url.strip(),
                    "desc": desc,
                    "raw": raw,
                }
            )

    # Add bold model names as additional candidates (no model_id).
    seen_names = set()
    for line in lines:
        for name in BOLD_RE.findall(line):
            name = name.strip()
            if not name or name in STOPWORDS:
                continue
            if any(w in name for w in ("元", "Token", "价格")):
                continue
            if name.isdigit():
                continue
            if name in seen_names:
                continue
            seen_names.add(name)
            items.append({"model_id": None, "url": None, "desc": name, "raw": line.strip()})

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    json_path = OUTPUT_DIR / "alicloud-model-studio-models.json"
    md_path = OUTPUT_DIR / "alicloud-model-studio-models-summary.md"

    json_path.write_text(json.dumps({"count": len(items), "models": items}, ensure_ascii=False, indent=2), encoding="utf-8")

    md_lines = ["# Model Studio 模型清单（简表）", "", f"- 总数: {len(items)}", ""]
    for item in items:
        if item.get("model_id"):
            label = item.get("desc") or item.get("model_id")
            md_lines.append(f"- `{item['model_id']}` {label} ({item['url']})")
        else:
            md_lines.append(f"- {item.get('desc')}")
    md_path.write_text("\n".join(md_lines) + "\n", encoding="utf-8")

    print(f"Saved: {md_path}")
    print(f"Saved: {json_path}")


if __name__ == "__main__":
    main()
```

