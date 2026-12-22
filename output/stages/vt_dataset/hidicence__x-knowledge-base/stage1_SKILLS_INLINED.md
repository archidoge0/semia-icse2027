---
name: x-knowledge-base
version: 1.0.2
description: 自動收集 X 書籤並轉化為 Obsidian 知識庫，配備 AI 濃縮與交叉連結功能，支援自我進化趨勢分析
---

# X Knowledge Base

自動將 X (Twitter) 書籤轉化為 Obsidian Markdown 格式，建立個人知識庫。支援自我進化，根據書籤傾向動態調整關鍵字和趨勢分析。

## 功能

### 基礎功能
- **抓取書籤**：從 X/Twitter 抓書籤內容
- **完整原文**：使用 Jina AI 擷取完整文章內容
- **AI 濃縮**：自動產生一句話摘要、三個重點、應用場景
- **交叉連結**：根據標籤自動建立 wiki-link
- **Obsidian 格式**：YAML frontmatter + wiki-link

### 自我進化功能 ⭐
- **興趣趨勢追蹤**：每次存書籤，自動記錄標籤並統計頻率
- **動態關鍵字調整**：根據趨勢自動調整每日情報關鍵字
- **新興標籤偵測**：發現突然增加的標籤，自動加入追蹤
- **自適應推薦**：根據書籤傾向推薦相關內容

## 安裝

1. 設定 Twitter API 或 bird CLI
2. 設定 Brave Search API（用於趨勢分析）
3. 設定 Jina AI（用於文章擷取）
4. 設定 MiniMax API（用於 AI 濃縮）
5. 設定 Obsidian vault 路徑

## 使用方式

### 檢查書籤
```
"檢查我的書籤" - 抓取並儲存新書籤
```

### 自我進化
```
"今天的趨勢是什麼" - 興趣趨勢報告（含動態調整）
"我的興趣變化了嗎" - 偵測興趣轉變
```

### AI 濃縮
每次存書籤時，自動：
- 產生一句話摘要
- 列出三個重點
- 寫出應用場景

### 交叉連結
根據標籤自動建立相關書籤連結：
```
## 🔗 相關書籤
- [[書籤標題|標籤]]
```

## 檔案結構

```
x-knowledge-base/
├── SKILL.md
├── scripts/
│   ├── fetch_bookmarks.sh      # 抓書籤
│   ├── fetch_article.sh        # Jina AI 抓全文
│   └── save_obsidian.sh        # 存 Obsidian
├── tools/
│   ├── bookmark_enhancer.py    # AI 濃縮 + 交叉連結
│   └── trend_analyzer.py       # 自我進化趨勢分析
└── config/
    ├── interests.yaml           # 興趣標籤配置
    └── trends.json             # 趨勢數據（自動產生）
```

## 自我進化機制

### 1. 興趣趨勢追蹤

每次存書籤時：
1. 擷取書籤的所有標籤
2. 寫入 `trends.json`
3. 統計每個標籤的出現頻率
4. 計算趨勢分數

### 2. 動態關鍵字調整

根據趨勢數據，自動調整每日情報關鍵字：
- 頻率上升的標籤 → 提高優先級
- 新出現的標籤 → 加入觀察名單
- 下降的標籤 → 降低優先級

### 3. 新興標籤偵測

```python
# 趨勢分數計算
new_score = (current_count - previous_count) / previous_count * 100

if new_score > 50%:  # 超過 50% 成長
    alert("新興趨勢！")
```

### 4. 自適應學習

根據書籤傾向：
- 自動調整感興趣的主題權重
- 推薦相似內容
- 預測可能想看的書籤

## 技術細節

### Jina AI 擷取
```bash
https://r.jina.ai/http://x.com/用戶名/status/ID
```

### MiniMax API
- endpoint: https://api.minimax.io/anthropic/v1/messages
- model: MiniMax-M2.5

### 趨勢數據格式 (trends.json)
```json
{
  "last_updated": "2026-02-18T14:00:00Z",
  "tags": {
    "ai": { "count": 15, "trend": "+20%" },
    "video": { "count": 8, "trend": "+5%" },
    "seo": { "count": 12, "trend": "-10%" }
  },
  "new_emerging": ["vibe-coding", "claude-code"],
  "recommended_keywords": ["AI video generation", "Claude automation"]
}
```

## 差異化

| 功能 | x-bookmarks | 我們的 skill |
|------|-------------|--------------|
| 內容深度 | 摘要 | 完整原文 |
| AI 濃縮 | 無 | ✅ 有 |
| 儲存格式 | JSON | Obsidian Markdown |
| 趨勢分析 | 無 | ✅ 有 |
| 交叉連結 | 無 | ✅ 有 |
| **自我進化** | 無 | ✅ ⭐ 有 |

## 依賴

- Python 3.10+
- requests
- Jina AI（免費）
- MiniMax API
- Brave Search API（可選）

## 環境變數（必填/選填）

- `BIRD_AUTH_TOKEN`（必填）
- `BIRD_CT0`（必填）
- `MINIMAX_API_KEY`（選填，不填則略過 AI 濃縮）
- `MINIMAX_ENDPOINT`（選填，預設 `https://api.minimax.io/anthropic/v1/messages`）
- `MINIMAX_MODEL`（選填，預設 `MiniMax-M2.5`）

## [Additional Markdown]

### README.md

# X Knowledge Base Skill

自動將 X (Twitter) 書籤轉化為 Obsidian 知識庫，配備 AI 濃縮與交叉連結功能。

## 安裝

```bash
# 複製到 OpenClaw skills 目錄
cp -r x-knowledge-base/ ~/.openclaw/skills/

# 或使用 ClawHub
openclaw skill install x-knowledge-base
```

## 設定

1. **Jina AI**（文章擷取）
   - 免費使用
   - URL: https://r.jina.ai/http://...

2. **MiniMax API**（AI 濃縮，可選）
   - 需要 API key
   - endpoint: https://api.minimax.io/anthropic/v1/messages

3. **Brave Search API**（趨勢分析，可選）
   - 需要 API key

4. **環境變數（安全）**

```bash
export BIRD_AUTH_TOKEN="..."
export BIRD_CT0="..."
export MINIMAX_API_KEY="..."        # 可不填；不填即跳過 AI 濃縮
export MINIMAX_ENDPOINT="https://api.minimax.io/anthropic/v1/messages"
export MINIMAX_MODEL="MiniMax-M2.5"
```

## 使用

```
"檢查我的書籤" - 抓取並儲存新書籤
"今天的趨勢是什麼" - 興趣趨勢報告
```

## 工具

```bash
# 執行 AI 濃縮 + 交叉連結
python3 tools/bookmark_enhancer.py 10
```

## 輸出

- 書籤儲存於: ~/clawd/memory/bookmarks/
- Obsidian vault: ~/clawd/obsidian-vault/


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hidicence",
  "slug": "x-knowledge-base",
  "displayName": "X Knowledge Base",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771574107174,
    "commit": "https://github.com/openclaw/skills/commit/3562e81e9fc2e4587ce359f622957ad6890a551b"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1771517289196,
      "commit": "https://github.com/openclaw/skills/commit/612d9f14dcfe8fec6ca94f5f854f16098789f5bb"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1771427423501,
      "commit": "https://github.com/openclaw/skills/commit/dbf680b6f61f47845179a915f4f32084e7299cf9"
    }
  ]
}
```

### config/interests.yaml

```yaml
# 興趣標籤配置

## 主要標籤
- ai # AI 相關
- video # 影片生成
- seo # SEO / GEO
- marketing # 行銷
- automation # 自動化
- workflow # 工作流
- prompt # Prompt 工程
- mcp # MCP 工具

## 趨勢標籤（動態追蹤）
- vibe-coding
- claude-code
- cursor
- seedance
- openclaw

## 興趣趨勢報告關鍵字
- "AI video generation trends 2026"
- "GEO AI search optimization"
- "Claude automation workflow"
- "OpenClaw MCP integration"
- "ESG carbon footprint"
```

### scripts/fetch_article.sh

```shell
#!/bin/bash
# fetch_article.sh - 用 Jina AI 擷取文章全文
# 依賴：curl, Jina AI (免費)

set -e

# 設定
JINA_API="https://r.jina.ai/https"
BOOKMARKS_FILE="${BOOKMARKS_FILE:-/tmp/new_bookmarks.txt}"
OUTPUT_DIR="${OUTPUT_DIR:-/home/ubuntu/clawd/memory/bookmarks}"

# 確保輸出目錄存在
mkdir -p "$OUTPUT_DIR"

echo "🔍 開始擷取文章內容..."

if [ ! -f "$BOOKMARKS_FILE" ]; then
    echo "❌ 沒有書籤檔案: $BOOKMARKS_FILE"
    exit 1
fi

# 讀取每個書籤連結
while read -r URL; do
    if [ -z "$URL" ]; then
        continue
    fi
    
    echo "📄 擷取: $URL"
    
    # 用 Jina AI 擷取內容
    # Jina 格式：https://r.jina.ai/http://目標網址
    CONTENT=$(curl -s "${JINA_API}/${URL}" 2>/dev/null || echo "")
    
    if [ -n "$CONTENT" ]; then
        # 從 URL 產生檔名
        FILENAME=$(echo "$URL" | sed 's|https://x.com/||' | sed 's|/status/.*||' | sed 's|/|_|g')
        TIMESTAMP=$(date +%Y-%m-%d)
        FULL_PATH="${OUTPUT_DIR}/${TIMESTAMP}_${FILENAME}.md"
        
        # 存檔（不覆蓋已有的）
        if [ ! -f "$FULL_PATH" ]; then
            echo "$CONTENT" > "$FULL_PATH"
            echo "✅ 已存檔: $FULL_PATH"
        else
            echo "⏭️ 略過（已存在）: $FULL_PATH"
        fi
    else
        echo "❌ 擷取失敗: $URL"
    fi
    
done < "$BOOKMARKS_FILE"

echo "✅ 文章擷取完成"
```

### scripts/fetch_bookmarks.sh

```shell
#!/bin/bash
# fetch_bookmarks.sh - 從 Twitter/X 抓書籤
# 依賴：bird CLI

set -euo pipefail

BOOKMARKS_DIR="${BOOKMARKS_DIR:-/home/ubuntu/clawd/memory/bookmarks}"
BOOKMARKS_TMP_FILE="${BOOKMARKS_TMP_FILE:-/tmp/new_bookmarks.txt}"

# 安全：必須由環境變數提供，不允許硬編碼預設值
BIRD_AUTH_TOKEN="${BIRD_AUTH_TOKEN:-}"
BIRD_CT0="${BIRD_CT0:-}"

if [[ -z "$BIRD_AUTH_TOKEN" || -z "$BIRD_CT0" ]]; then
  echo "❌ 缺少 BIRD_AUTH_TOKEN / BIRD_CT0 環境變數"
  echo "   請先 export 後再執行"
  exit 1
fi

mkdir -p "$BOOKMARKS_DIR"
: > "$BOOKMARKS_TMP_FILE"

echo "📥 開始抓取書籤..."

if ! command -v bird >/dev/null 2>&1; then
  echo "❌ 找不到 bird CLI，請先安裝"
  exit 1
fi

OUTPUT=$(bird --auth-token "$BIRD_AUTH_TOKEN" --ct0 "$BIRD_CT0" bookmarks 2>&1 || true)

if [[ -z "$OUTPUT" ]]; then
  echo "⚠️ bird 無輸出，請檢查 token 或 API 狀態"
  exit 0
fi

echo "$OUTPUT" | grep -E "🔗 https://x.com/" | while read -r line; do
  URL=$(echo "$line" | grep -oE "https://x.com/[a-zA-Z0-9_]+/status/[0-9]+" || true)
  if [[ -n "$URL" ]]; then
    echo "📌 發現書籤: $URL"
    echo "$URL" >> "$BOOKMARKS_TMP_FILE"
  fi
done

echo "✅ 書籤列表已擷取: $BOOKMARKS_TMP_FILE"
```

### scripts/save_obsidian.sh

```shell
#!/bin/bash
# save_obsidian.sh - 將書籤轉化為 Obsidian 格式
# 依賴：Python 3, bookmark_enhancer.py

set -e

# 設定
SOURCE_DIR="${SOURCE_DIR:-/home/ubuntu/clawd/memory/bookmarks}"
OBSIDIAN_DIR="${OBSIDIAN_DIR:-/home/ubuntu/clawd/obsidian-vault}"
TOOLS_DIR="${TOOLS_DIR:-/home/ubuntu/clawd/skills/x-knowledge-base/tools}"
INTERESTS_FILE="${INTERESTS_FILE:-/home/ubuntu/clawd/skills/x-knowledge-base/config/interests.yaml}"

echo "📚 開始轉化為 Obsidian 格式..."

# 確保輸出目錄存在
mkdir -p "$OBSIDIAN_DIR"

# 直接用 bookmark_enhancer.py 處理（它會自己找書籤）
echo "🔬 AI 濃縮處理..."
python3 "$TOOLS_DIR/bookmark_enhancer.py" 3 2>&1 || echo "⚠️ AI 濃縮部分失敗"

# 複製所有書籤到 Obsidian 目錄
echo "📦 複製書籤到 Obsidian 目錄..."
cp -n "$SOURCE_DIR"/*.md "$OBSIDIAN_DIR/" 2>/dev/null || true

# 更新趨勢分析
echo "📈 更新趨勢分析..."
python3 "$TOOLS_DIR/trend_analyzer.py" "$OBSIDIAN_DIR" 2>/dev/null || true

echo "✅ Obsidian 格式轉化完成"
echo "📁 輸出目錄: $OBSIDIAN_DIR"
```

### tools/bookmark_enhancer.py

```python
#!/usr/bin/env python3
"""
書籤增強工具
1. AI 濃縮 - 自動產生摘要（使用 MiniMax API）
2. 交叉連結 - 自動建立 wiki-link
"""

import os
import re
import time
import requests
from pathlib import Path

BOOKMARKS_DIR = Path(os.getenv("BOOKMARKS_DIR", "/home/ubuntu/clawd/memory/bookmarks"))
MINIMAX_API_KEY = os.getenv("MINIMAX_API_KEY", "")
MINIMAX_ENDPOINT = os.getenv("MINIMAX_ENDPOINT", "https://api.minimax.io/anthropic/v1/messages")
MINIMAX_MODEL = os.getenv("MINIMAX_MODEL", "MiniMax-M2.5")


def call_minimax(prompt, system_prompt="你是一個專業的AI內容分析師，擅長產生簡潔的濃縮摘要。"):
    """呼叫 MiniMax API（安全：讀環境變數）"""
    if not MINIMAX_API_KEY:
        print("⚠️ 未設定 MINIMAX_API_KEY，略過 AI 濃縮")
        return None

    headers = {
        "Authorization": f"Bearer {MINIMAX_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": MINIMAX_MODEL,
        "messages": [
            {"role": "user", "content": f"{system_prompt}\n\n{prompt}"}
        ],
        "temperature": 0.4,
        "max_tokens": 800
    }

    try:
        response = requests.post(MINIMAX_ENDPOINT, headers=headers, json=data, timeout=45)
        if response.status_code >= 400:
            print(f"❌ MiniMax API 錯誤 {response.status_code}: {response.text[:300]}")
            return None

        result = response.json() if response.content else {}

        # Anthropic-compatible 回應
        if isinstance(result.get("content"), list):
            text_chunks = []
            for item in result.get("content", []):
                if item.get("type") in ("text", "thinking"):
                    val = item.get("text") or item.get("thinking")
                    if val:
                        text_chunks.append(val)
            return "\n".join(text_chunks).strip() or None

        # OpenAI-ish 回應
        choices = result.get("choices") or []
        if choices:
            return (((choices[0] or {}).get("message") or {}).get("content") or "").strip() or None

        print(f"❌ 無法解析 API 回應: {result}")
        return None
    except Exception as e:
        print(f"❌ 請求錯誤: {e}")
        return None


def get_all_bookmarks():
    bookmarks = []
    if not BOOKMARKS_DIR.exists():
        return bookmarks

    for f in BOOKMARKS_DIR.rglob("*.md"):
        if f.name.startswith("."):
            continue
        if f.name in ["INDEX.md", "urls.txt"]:
            continue
        if "test-" in f.name:
            continue

        content = f.read_text(encoding="utf-8", errors="ignore")
        title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
        title = title_match.group(1) if title_match else f.stem
        tags = re.findall(r"#(\w+)", content)
        url_match = re.search(r"\*\*原始連結\*\*：(.+)", content)
        url = url_match.group(1).strip() if url_match else ""

        bookmarks.append({
            "path": str(f),
            "filename": f.name.replace(".md", ""),
            "title": title,
            "tags": tags,
            "url": url,
            "content": content,
        })
    return bookmarks


def find_related_bookmarks(current_bookmark, all_bookmarks, limit=3):
    current_tags = set(current_bookmark.get("tags") or [])
    related = []

    for b in all_bookmarks:
        if b.get("path") == current_bookmark.get("path"):
            continue
        overlap = current_tags & set(b.get("tags") or [])
        if overlap:
            related.append({
                "filename": b.get("filename"),
                "title": b.get("title"),
                "overlap": len(overlap),
                "tags": sorted(list(overlap)),
            })

    related.sort(key=lambda x: x["overlap"], reverse=True)
    return related[:limit]


def generate_ai_summary(bookmark):
    content = bookmark.get("content", "")
    title = bookmark.get("title", "(untitled)")
    truncated = content[:3000]

    prompt = f"""請為以下文章產生濃縮摘要，格式如下：

## 📌 一句話摘要
（一句話概括文章核心，20字以內）

## 🎯 三個重點
1. （重點一）
2. （重點二）
3. （重點三）

## 💡 應用場景
（這篇文章的實際應用場景，2-3個）

---

文章標題：{title}

文章內容：
{truncated}

---

請用繁體中文回覆，格式要清晰。"""

    return call_minimax(prompt)


def add_ai_summary(bookmark, summary):
    path = Path(bookmark["path"])
    content = path.read_text(encoding="utf-8", errors="ignore")

    if "## 📌 一句話摘要" in content or "## 📝 AI 濃縮" in content:
        print("  ⏭️  跳過（已有摘要）")
        return False

    summary_block = f"\n\n---\n\n## 📝 AI 濃縮\n\n{summary}\n"
    path.write_text(content + summary_block, encoding="utf-8")
    return True


def add_cross_links(bookmarks):
    updated = 0
    for bookmark in bookmarks:
        related = find_related_bookmarks(bookmark, bookmarks)
        if not related:
            continue

        path = Path(bookmark["path"])
        content = path.read_text(encoding="utf-8", errors="ignore")
        if "## 🔗 相關書籤" in content:
            continue

        links_block = "\n\n## 🔗 相關書籤\n\n"
        for r in related:
            links_block += f"- [[{r['filename']}|{r['title']}]] ({', '.join(r['tags'])})\n"

        path.write_text(content + links_block, encoding="utf-8")
        updated += 1

    return updated


def process_bookmarks(limit=5, skip_ai=False):
    print("📚 書籤增強工具")
    print("=" * 50)

    bookmarks = get_all_bookmarks()
    print(f"✅ 找到 {len(bookmarks)} 個書籤")

    print("\n🔗 加入交叉連結...")
    updated = add_cross_links(bookmarks)
    print(f"✅ 已更新 {updated} 個書籤的交叉連結")

    if skip_ai:
        print("\n⏭️  跳過 AI 濃縮")
        return

    print("\n🤖 AI 濃縮處理...")
    count = 0
    for i, bookmark in enumerate(bookmarks[:limit]):
        print(f"\n[{i+1}/{limit}] {bookmark.get('title', '')[:40]}...")
        content = Path(bookmark["path"]).read_text(encoding="utf-8", errors="ignore")
        if "## 📝 AI 濃縮" in content or "## 📌 一句話摘要" in content:
            print("  ⏭️  跳過（已有摘要）")
            continue

        summary = generate_ai_summary(bookmark)
        if summary:
            add_ai_summary(bookmark, summary)
            print("  ✅ 已加入摘要")
            count += 1
        else:
            print("  ⚠️ 略過（API 未設定或回應失敗）")

        time.sleep(1)

    print(f"\n✅ 完成！已處理 {count} 個書籤")


if __name__ == "__main__":
    import sys
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    skip = "--skip-ai" in sys.argv
    process_bookmarks(limit=limit, skip_ai=skip)
```

### tools/trend_analyzer.py

```python
#!/usr/bin/env python3
"""
趨勢分析器 - 自我進化核心
根據書籤傾向自動調整關鍵字和趨勢分析
"""

import os
import re
import json
from pathlib import Path
from datetime import datetime, timedelta
from collections import Counter

BOOKMARKS_DIR = Path("/home/ubuntu/clawd/memory/bookmarks")
TRENDS_FILE = Path("/home/ubuntu/clawd/memory/interest-trends.json")
CONFIG_FILE = Path("/home/ubuntu/clawd/skills/x-knowledge-base/config/interests.yaml")

# 預設標籤配置
DEFAULT_TAGS = {
    "ai": {"weight": 1.0, "category": "tech"},
    "video": {"weight": 1.0, "category": "content"},
    "seo": {"weight": 1.0, "category": "marketing"},
    "marketing": {"weight": 1.0, "category": "marketing"},
    "automation": {"weight": 1.0, "category": "tech"},
    "workflow": {"weight": 1.0, "category": "tech"},
    "prompt": {"weight": 1.0, "category": "tech"},
    "mcp": {"weight": 1.0, "category": "tech"},
}

def get_all_tags():
    """從所有書籤擷取標籤"""
    tags_counter = Counter()
    tag_timeline = {}  # 每個標籤的時間線
    
    for f in BOOKMARKS_DIR.rglob("*.md"):
        if f.name.startswith("."): continue
        if f.name in ["INDEX.md", "urls.txt"]: continue
        
        content = f.read_text(encoding='utf-8')
        
        # 擷取標籤
        tags = re.findall(r'#(\w+)', content)
        
        # 從檔名或日期估算時間
        date_match = re.search(r'(\d{4}-\d{2}-\d{2})', f.name)
        if date_match:
            date = date_match.group(1)
        else:
            # 使用檔案修改時間
            date = datetime.fromtimestamp(f.stat().st_mtime).strftime('%Y-%m-%d')
        
        for tag in tags:
            tags_counter[tag] += 1
            if tag not in tag_timeline:
                tag_timeline[tag] = []
            tag_timeline[tag].append(date)
    
    return tags_counter, tag_timeline

def calculate_trends(tags_counter, tag_timeline):
    """計算趨勢分數"""
    trends = {}
    
    # 取得前一週的數據作為基準
    today = datetime.now()
    week_ago = today - timedelta(days=7)
    
    for tag, count in tags_counter.items():
        dates = sorted(tag_timeline.get(tag, []))
        
        # 計算這週 vs 上週
        recent_count = sum(1 for d in dates if d >= week_ago.strftime('%Y-%m-%d'))
        older_count = count - recent_count
        
        # 趨勢計算
        if older_count > 0:
            change_percent = ((recent_count - older_count/2) / older_count) * 100
        elif recent_count > 0:
            change_percent = 100  # 新標籤
        else:
            change_percent = 0
        
        # 分類
        if change_percent > 50:
            status = "rising"  # 上升
        elif change_percent < -30:
            status = "falling"  # 下降
        else:
            status = "stable"  # 穩定
        
        trends[tag] = {
            "count": count,
            "recent": recent_count,
            "trend": change_percent,
            "status": status
        }
    
    return trends

def detect_emerging_trends(trends, threshold=50):
    """偵測新興趨勢（快速上升的標籤）"""
    emerging = []
    
    for tag, data in trends.items():
        if data["trend"] > threshold and data["count"] >= 3:
            emerging.append({
                "tag": tag,
                "trend": data["trend"],
                "count": data["count"]
            })
    
    # 按趨勢排序
    emerging.sort(key=lambda x: x["trend"], reverse=True)
    return emerging

def generate_recommended_keywords(trends, top_n=5):
    """根據趨勢生成推薦關鍵字"""
    # 權重：上升趨勢 > 穩定 > 下降
    weighted = []
    
    for tag, data in trends.items():
        if data["status"] == "rising":
            weight = 1.5
        elif data["status"] == "falling":
            weight = 0.5
        else:
            weight = 1.0
        
        score = data["count"] * weight
        weighted.append((tag, score))
    
    # 排序
    weighted.sort(key=lambda x: x[1], reverse=True)
    
    # 轉換為關鍵字格式
    keywords = []
    for tag, score in weighted[:top_n]:
        keywords.append(f"{tag} AI")
        keywords.append(f"{tag} trends 2026")
    
    return keywords[:top_n * 2]

def analyze_interest_shift(trends):
    """分析興趣轉變"""
    rising = []
    falling = []
    
    for tag, data in trends.items():
        if data["status"] == "rising" and data["count"] >= 3:
            rising.append(tag)
        elif data["status"] == "falling" and data["count"] >= 5:
            falling.append(tag)
    
    return {
        "rising": rising,
        "falling": falling,
        "summary": f"興趣從 {', '.join(falling[:3]) if falling else '無'} 轉向 {', '.join(rising[:3]) if rising else '無'}"
    }

def save_trends(trends, emerging, keywords, shift):
    """儲存趨勢數據"""
    data = {
        "last_updated": datetime.now().isoformat(),
        "trends": trends,
        "emerging": emerging,
        "recommended_keywords": keywords,
        "interest_shift": shift
    }
    
    TRENDS_FILE.parent.mkdir(parents=True, exist_ok=True)
    TRENDS_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
    
    return data

def generate_report():
    """產生趨勢報告"""
    print("📊 興趣趨勢分析報告")
    print("=" * 50)
    
    # 取得標籤數據
    tags_counter, tag_timeline = get_all_tags()
    print(f"✅ 找到 {len(tags_counter)} 個標籤")
    
    # 計算趨勢
    trends = calculate_trends(tags_counter, tag_timeline)
    
    # 偵測新興趨勢
    emerging = detect_emerging_trends(trends)
    
    # 生成推薦關鍵字
    keywords = generate_recommended_keywords(trends)
    
    # 分析興趣轉變
    shift = analyze_interest_shift(trends)
    
    # 儲存
    data = save_trends(trends, emerging, keywords, shift)
    
    # 顯示報告
    print(f"\n🔥 新興趨勢:")
    for e in emerging[:5]:
        print(f"  - {e['tag']}: +{e['trend']:.0f}% ({e['count']} 篇)")
    
    print(f"\n📈 推薦關鍵字:")
    for kw in keywords[:5]:
        print(f"  - {kw}")
    
    print(f"\n🔄 興趣轉變:")
    print(f"  {shift['summary']}")
    
    return data

if __name__ == "__main__":
    generate_report()
```

