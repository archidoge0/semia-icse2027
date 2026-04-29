---
name: soul-memory
version: 3.2.2
description: Intelligent memory management system for AI agents - 8 modules + OpenClaw Plugin integration, with heartbeat deduplication, CLI interface, and full CJK support.
license: MIT
author: kingofqin2026
homepage: https://github.com/kingofqin2026/Soul-Memory-
repository: https://github.com/kingofqin2026/Soul-Memory-
keywords:
  - memory
  - ai
  - assistant
  - vector-search
  - openclaw
  - plugin
  - heartbeat
  - cli
  - cjk
  - cantonese
tags:
  - Productivity
  - AI
  - Utilities
  - Developer-Tools
---

# Soul Memory System v3.2.2

## 🧠 Intelligent Memory Management System

Long-term memory framework for AI agents with full OpenClaw integration. Now with v3.2.2 - **Heartbeat deduplication + OpenClaw Plugin v0.2.1-beta**.

---

## ✨ Features

**8 Powerful Modules + OpenClaw Plugin Integration**

| Module | Function | Description |
|:-------:|:---------:|:------------|
| **A** | Priority Parser | `[C]/[I]/[N]` tag parsing + semantic auto-detection |
| **B** | Vector Search | Keyword indexing + CJK segmentation + semantic expansion |
| **C** | Dynamic Classifier | Auto-learn categories from memory |
| **D** | Version Control | Git integration + version rollback |
| **E** | Memory Decay | Time-based decay + cleanup suggestions |
| **F** | Auto-Trigger | Pre-response search + Post-response auto-save |
| **G** | **Cantonese Branch** | 🆕 語氣詞分級 + 語境映射 + 粵語檢測 |
| **H** | **CLI Interface** | 🆕 Pure JSON output for external integration |
| **Plugin** | **OpenClaw Hook** | 🆕 `before_prompt_build` Hook for automatic context injection |
| **Web** | Web UI | FastAPI dashboard with real-time stats |

---

## 🆕 v3.2.2 Release Highlights

### 🎯 Core Improvements

| Feature | Description |
|---------|-------------|
| **Heartbeat Deduplication** | MD5 hash tracking, automatically skips duplicate content |
| **CLI Interface** | Pure JSON output for external system integration |
| **OpenClaw Plugin** | Automatically injects relevant memories before responses (v0.2.1-beta) |
| **Lenient Mode** | Lower recognition thresholds, saves more conversation content |

### 🔄 Plugin v0.2.1-beta Fixes

- **Fix prependContext Accumulation**: Extracts query from `event.prompt` instead of messages history
- **Enhanced Legacy Cleanup**: Multiple format support (SoulM markers, numbered entries, ## Memory Context)
- **No Memory Loop**: Prevents recursive injection in conversation history

---

## 🚀 Quick Start

### Installation

```bash
# Clone and install
git clone https://github.com/kingofqin2026/Soul-Memory-.git
cd Soul-Memory-
bash install.sh

# Clean install (uninstall first if needed)
bash install.sh --clean
```

### Basic Usage

```python
from soul_memory.core import SoulMemorySystem

# Initialize system
system = SoulMemorySystem()
system.initialize()

# Search memories
results = system.search("user preferences", top_k=5)

# Add memory
memory_id = system.add_memory("[C] User likes dark mode")

# Pre-response trigger (auto-search before answering)
context = system.pre_response_trigger("What are user preferences?")
```

### CLI Usage

```bash
# Pure JSON output
python3 cli.py search "QST physics" --format json

# Get stats
python3 cli.py stats --format json
```

### OpenClaw Plugin

```bash
# Plugin is automatically installed to ~/.openclaw/extensions/soul-memory

# Restart Gateway to enable
openclaw gateway restart
```

---

## 🤖 OpenClaw Plugin Integration

### How It Works

**Automatic Trigger**: Executes before each response

1. Extract user query from `event.prompt` (current input, not history)
2. Search relevant memories (top_k = 5)
3. Format memory context
4. Inject into prompt via `prependContext`

### Configuration

Edit `~/.openclaw/openclaw.json`:

```json
{
  "plugins": {
    "entries": {
      "soul-memory": {
        "enabled": true,
        "config": {
          "topK": 5,
          "minScore": 0.0
        }
      }
    }
  }
}
```

---

## 🧪 Testing

```bash
# Run full test suite
python3 test_all_modules.py

# Expected output:
# 📊 Results: 8 passed, 0 failed
# ✅ All tests passed!
```

---

## 📋 Feature Details

### Priority System

- **[C] Critical**: Key information, must remember
- **[I] Important**: Important items, needs attention
- **[N] Normal**: Daily chat, can decay

### Keyword Search

Localized implementation:
- Keyword indexing
- Synonym expansion
- Similarity scoring

### Classification System

Default categories (customizable):
- User_Identity（用戶身份）
- Tech_Config（技術配置）
- Project（專案）
- Science（科學）
- History（歷史）
- General（一般）

### Cantonese Support

- 語氣詞分級（唔好、好啦、得咩）
- 語境映射（褒貶情緒識別）
- 粵語檢測（簡繁轉換支持）

---

## 📦 File Structure

```
soul-memory/
├── core.py              # Core system
├── cli.py               # CLI interface
├── install.sh           # Auto-install script
├── uninstall.sh         # Complete uninstall script
├── test_all_modules.py  # Test suite
├── SKILL.md             # ClawHub manifest (this file)
├── README.md            # Documentation
├── modules/             # 6 functional modules
│   ├── priority_parser.py
│   ├── vector_search.py
│   ├── dynamic_classifier.py
│   ├── version_control.py
│   ├── memory_decay.py
│   └── auto_trigger.py
├── plugin/              # OpenClaw Plugin
│   ├── index.ts         # Plugin source
│   └── openclaw.plugin.json
├── cache/               # Cache directory (auto-generated)
└── web/                 # Web UI (optional)
```

---

## 🔒 Uninstallation

Complete removal of all integration configs:

```bash
# Basic uninstall (will prompt for confirmation)
bash uninstall.sh

# Create backup before uninstall (recommended)
bash uninstall.sh --backup

# Auto-confirm (no manual confirmation)
bash uninstall.sh --backup --confirm
```

**Removed Items**:
1. OpenClaw Plugin config (`~/.openclaw/openclaw.json`)
2. Heartbeat auto-trigger (`HEARTBEAT.md`)
3. Auto memory injection (Plugin)
4. Auto memory save (Post-Response Auto-Save)

---

## 🔒 Privacy & Security

- ✅ No external API calls
- ✅ No cloud dependencies
- ✅ Cross-domain isolation, no data sharing
- ✅ Open source MIT License
- ✅ CJK support (Chinese, Japanese, Korean)

---

## 📐 Technical Details

- **Python Version**: 3.7+
- **Dependencies**: None external (pure Python standard library)
- **Storage**: Local JSON files
- **Search**: Keyword matching + semantic expansion
- **Classification**: Dynamic learning + preset rules
- **OpenClaw**: Plugin v0.2.1-beta (TypeScript)

---

## 📝 Version History

- **v3.2.2** (2026-02-25): Heartbeat deduplication + OpenClaw Plugin v0.2.1-beta + Uninstall script
- **v3.2.1** (2026-02-19): Index strategy improvement - 93% Token reduction
- **v3.2.0** (2026-02-19): Heartbeat active extraction + Lenient mode
- **v3.1.1** (2026-02-19): Hotfix: Dual-track memory persistence
- **v3.1.0** (2026-02-18): Cantonese grammar branch: Particle grading + context mapping
- **v3.0.0** (2026-02-18): Web UI v1.0: FastAPI dashboard + real-time stats
- **v2.2.0** (2026-02-18): CJK smart segmentation + Post-Response Auto-Save
- **v2.1.0** (2026-02-17): Rebrand to Soul Memory, technical neutralization
- **v2.0.0** (2026-02-17): Self-hosted version

---

## 📄 License

MIT License - see [LICENSE](LICENSE) for details

---

## 🙏 Acknowledgments

**Soul Memory System v3.2** is a **personal AI assistant memory management tool**, designed for personal use. Not affiliated with OpenClaw project.

---

## 🔗 Related Links

- **GitHub**: https://github.com/kingofqin2026/Soul-Memory-
- **Documentation**: https://github.com/kingofqin2026/Soul-Memory-/blob/main/README.md
- **Web**: https://qsttheory.com/

---

© 2026 Soul Memory System

## [Additional Markdown]

### HEARTBEAT.md

# Heartbeat Tasks (丞相職責) v3.1.1

## 🤖 自動執行：Soul Memory Heartbeat 檢查

**每次 Heartbeat 時自動執行以下命令**：

```bash
python3 /root/.openclaw/workspace/soul-memory/heartbeat-trigger.py
```

如果輸出 `HEARTBEAT_OK`，則無新記憶需要處理。

---

## Soul Memory 自動記憶系統 v3.1.1

### 🎯 系統架構（Heartbeat + 手動混合 + v3.1.1 自動儲存）

**v3.1.1 新增**：`post_response_trigger()` 自動儲存機制

| 機制 | 觸發條件 | 分級 |
|------|----------|------|
| **Post-Response Auto-Save** | 每次回應後 | 自動識別優先級 |
| **Heartbeat 檢查** | 每 30 分鐘左右 | 回顧式保存 |
| **手動即時保存** | 重要對話後立即 | 主動式保存 |

---

### 📋 Heartbeat 職責 v3.1.1

**頻率**: 每次 Heartbeat 檢查

**執行清單**:

- [ ] **1. 最近對話回顧**
  - 檢查最近對話是否有重要內容
  - 識別：定義/資料/配置/搜索結果

- [ ] **2. 關鍵記憶保存**
  - 如發現未記錄的重要信息：
    - ✅ 定義類內容 → [C] Critical
    - ✅ 資料/數據 → [I] Important
    - ✅ 配置參數 → [I] Important
    - ❌ 指令/問候 → 跳過

- [ ] **3. 檢查 v3.1.1 自動儲存**
  - 執行以下代碼檢查每日記憶：
  ```python
  from soul_memory.core import SoulMemorySystem
  from pathlib import Path
  from datetime import datetime
  
  system = SoulMemorySystem()
  system.initialize()
  
  today = datetime.now().strftime('%Y-%m-%d')
  daily_file = Path.home() / ".openclaw" / "workspace" / "memory" / f"{today}.md"
  
  if daily_file.exists():
      with open(daily_file, 'r', encoding='utf-8') as f:
          content = f.read()
      auto_save_count = content.count('[Auto-Save]')
      print(f"✅ 自動儲存檢查完成：{auto_save_count} 條新記憶")
  else:
      print("📝 今日無記憶檔案")
  ```

- [ ] **4. 更新記憶索引**
  - 如有保存，調用 `memory.update_index()`
  - 報告：「記憶檢查完成，保存 X 條」

- [ ] **5. 每日檔案檢查**
  - 檢查 `memory/YYYY-MM-DD.md` 狀態
  - 如無當日檔案，留待下次對話

---

### 🤖 v3.1.1 Post-Response Auto-Save 機制

**自動觸發**：每次 Heartbeat 檢查時

**工作流程**：
```python
from soul_memory.core import SoulMemorySystem
from datetime import datetime

system = SoulMemorySystem()
system.initialize()

# 檢查今日記憶檔案
today = datetime.now().strftime('%Y-%m-%d')
daily_file = Path.home() / ".openclaw" / "workspace" / "memory" / f"{today}.md"

if daily_file.exists():
    with open(daily_file, 'r', encoding='utf-8') as f:
        content = f.read()
    auto_save_count = content.count('[Auto-Save]')
    print(f"✅ 自動儲存檢查完成：{auto_save_count} 條新記憶")
else:
    print("📝 今日無記憶檔案")
```

**自動識別規則**：
- 解析回應中的 [C]/[I]/[N] 標籤
- 檢測粵語內容（Cantonese Detection）
- 自動分類到相應類別
- 雙軌保存：JSON 索引 + 每日 Markdown 備份

**保存位置**：
- **JSON 索引**：`cache/index.json` (快速查詢)
- **每日備份**：`memory/YYYY-MM-DD.md` (防止覆蓋)

---

### 🎭 手動即時保存職責

**使用時機**: 重要對話結束時

**觸發句式**:
- 「記住這個...」
- 「保存到記憶...」
- 「這很重要...」

**執行步驟**:
```python
from soul_memory.core import SoulMemorySystem
memory = SoulMemorySystem()
memory.add_memory(
    content="重要對話內容",
    category="User_Identity",  # 或 QST_Physics 等
    priority="I"  # C/I/N
)
```

---

### 🔍 觸發關鍵詞（識別重要內容）

| 類型 | 關鍵詞 | 分級 |
|------|--------|------|
| **定義** | 稱為、指的是、定義為、即係 | [C] |
| **資料** | 檢查結果、統計、數據、分析顯示 | [I] |
| **配置** | 版本、設定、參數、API、http | [I] |
| **搜索** | [Source: web_*]、URL引用 | [I] |
| **指令** | 打開、幫我、運行、刪除 | ❌ |

---

### 📊 報告範例

**無新記憶**:
```
🩺 Heartbeat 記憶檢查 (02-19 00:19 UTC)
- 最近對話：尋秦記討論、Heartbeat 配置更新
- 自動儲存：0 條新記憶
- 重要內容：已手動保存至 MEMORY.md
- 記憶系統：v3.1.1 就緒

HEARTBEAT_OK
```

**有新記憶**:
```
🩺 Heartbeat 記憶檢查 (02-19 01:30 UTC)
- 自動儲存：3 條新記憶
  - [C] Soul Memory v3.1.1 Hotfix 部署
  - [I] Dual-track persistence 機制
  - [I] 廣東話語法分支測試
- 每日檔案：memory/2026-02-19.md 已更新 (6 條)
- 記憶系統：v3.1.1 就緒

↳ 已保存至 MEMORY.md 長期記憶
```

---

### 🎯 核心原則

> **「檢查 + 手動 + 自動」三層保護**

- ✅ **檢查**：Heartbeat 時執行 Python 代碼檢查每日記憶
- ✅ **手動**：對話中聽到「記住」，立即調用 `post_response_trigger()`
- ✅ **自動**：`post_response_trigger()` 自動雙軌保存 (JSON + Markdown)
- ✅ **防護**：追加模式 (append-only) 防止 OpenClaw 會話覆蓋

**實際工作流程**：
1. Heartbeat 檢查點 → 執行 Python 代碼
2. 檢查 `memory/YYYY-MM-DD.md` 中的 `[Auto-Save]` 條目
3. 如有新記憶，報告數量
4. 如無新記憶，回覆 `HEARTBEAT_OK`

---

*丞相李斯職責*
*版本: v3.1.1 - Post-Response Auto-Save + Heartbeat + 手動三軌制*

### README.md

<div align="center">

# 🧠 Soul Memory System v3.2.2

### Intelligent Memory Management System

**Long-term memory framework for AI Agents**

**🆕 v3.2.2 - Heartbeat 去重機制 + OpenClaw Plugin 集成**

[![Python 3.7+](https://img.shields.io/badge/python-3.7%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![CJK Support](https://img.shields.io/badge/CJK-%E4%B8%AD%E6%97%A5%E9%9F%93-red.svg)]()
[![Cantonese](https://img.shields.io/badge/粵語-支援-orange.svg)]()
[![OpenClaw](https://img.shields.io/badge/OpenClaw-Plugin-v0.2.1_beta-blue.svg)]()

</div>

---

## ✨ Features

Eight powerful modules for complete memory management - **Now with OpenClaw Plugin integration & CJK support!**

| Module | Function | Description |
|:-------:|:---------:|:------------|
| **A** | Priority Parser | `[C]/[I]/[N]` tag parsing + semantic auto-detection |
| **B** | Vector Search | Keyword indexing + CJK segmentation + semantic expansion |
| **C** | Dynamic Classifier | Auto-learn categories from memory |
| **D** | Version Control | Git integration + version rollback |
| **E** | Memory Decay | Time-based decay + cleanup suggestions |
| **F** | Auto-Trigger | Pre-response search + Post-response auto-save |
| **G** | **Cantonese Branch** | 🆕 語氣詞分級 + 語境映射 + 粵語檢測 |
| **H** | **CLI Interface** | 🆕 Pure JSON output for external integration |
| **Plugin** | **OpenClaw Hook** | 🆕 `before_prompt_build` Hook for automatic context injection |
| **Web** | Web UI | FastAPI dashboard with real-time stats, search & task monitoring |

---

## 🆕 v3.2.2 Release Highlights

### 🎯 核心改進

| 功能 | 說明 |
|------|------|
| **Heartbeat 去重機制** | MD5 哈希追踪，自動跳過已保存內容 |
| **CLI 接口** | 純 JSON 輸出，適用於外部系統集成 |
| **OpenClaw Plugin** | 自動在每次回應前注入相關記憶 |
| **寬鬆模式** | 降低识別閾值，保存更多對話內容 |

### 🔄 Heartbeat 去重機制

**問題**：重複保存相同內容導致記憶膨脹

**解決方案**：MD5 哈希追踪每次保存的內容

```python
# 使用範例
content_hash = get_content_hash("這是一段內容")
saved_hashes = get_saved_hashes("2026-02-23")

if content_hash in saved_hashes:
    print("⏭️  跳過重複")
else:
    save_to_daily_file(content, "C")
    save_hash("2026-02-23", content_hash)
    print("✅ 保存新內容")
```

**優勢**：
- ✅ 避免重複保存
- ✅ 節省存儲空間
- ✅ 提高運行效率

### 🤖 OpenClaw Plugin 集成

**自動化記憶注入**：每次回答前自動搜索並注入相關記憶

```typescript
// Plugin 自動執行
export default function register(api: any) {
  api.on('before_prompt_build', async (event: any, ctx: any) => {
    // 從用戶消息提取查詢
    const query = extractQuery(lastUserMessage);
    
    // 搜索記憶
    const results = await searchMemories(query, config);
    
    // 注入記憶上下文
    return {
      prependContext: buildMemoryContext(results)
    };
  });
}
```

**效果**：
```markdown
## 🧠 Memory Context

1. ⭐ [🔴 Critical] QST 質量理論：質量從 E8 幾何破缺派生...
2. 🔥 [🟡 Important] 希格斯機制對比：標準模型 vs QST...
```

### 📡 CLI 接口

**純 JSON 輸出**：適用於外部腳本和插件

```bash
$ python3 cli.py search "QST 質量律" --top_k 3

[
  {
    "path": "/root/.openclaw/workspace/MEMORY.md",
    "content": "QST 質量論觀點：質量非基本量，而是從 E8 幾何結構中派生...",
    "score": 8.5,
    "priority": "C"
  },
  ...
]
```

---

## 📊 寬鬆模式改進

| 項目 | 修改前（嚴格） | 修改後（寬鬆） |
|------|--------------|--------------|
| **最小長度** | 50 字 | **30 字** ↓ |
| **長文本閾值** | > 200 字 | **> 100 字** ↓ |
| **最低 importance_score** | >= 2 | **>= 1** ↓ |
| **關鍵詞數量** | 15 個 | **35+ 個** ↑ |

擴展關鍵詞：SSH、VPS、網絡、防火牆、GitHub、Plugin、Hook、CLI 等

---

## 📥 安裝

### 一鍵安裝

```bash
bash install.sh
```

**完整安裝包含**：
- ✅ Soul Memory v3.2.2 核心系統
- ✅ CLI 接口（純 JSON 輸出）
- ✅ Heartbeat v3.2.2 配置
- ✅ OpenClaw Plugin（v0.1.0 beta）

### 選項安裝

```bash
# 只安裝 Core System（跳過 Plugin）
bash install.sh --without-plugin

# 開發模式（包含測試）
bash install.sh --dev
```

### 手動安裝

```bash
# 克隆倉庫
git clone https://github.com/kingofqin2026/Soul-Memory-.git
cd Soul-Memory-

# 運行測試
python3 test_all_modules.py
```

---

## 💻 使用方法

### CLI 接口

```bash
# 搜索記憶（純 JSON 輸出）
python3 cli.py search "查詢內容" --top_k 5 --min_score 0

# 添加記憶
python3 cli.py add "[C] 重要信息"

# 列出統計
python3 cli.py stats
```

### Python API

```python
from core import SoulMemorySystem

# 初始化系統
system = SoulMemorySystem()
system.initialize()

# 搜索記憶
results = system.search("user preferences", top_k=5)

# 添加記憶
memory_id = system.add_memory("[C] User prefers dark mode")

# Pre-response: 提前搜索
context = system.pre_response_trigger("What are the user's preferences?")

# Post-response: 自動保存
def after_response(user_query, assistant_response):
    memory_id = system.post_response_trigger(
        user_query,
        assistant_response,
        importance_threshold="I"  # 保存 [I] 或以上
    )
```

### Heartbeat 自動提取

```bash
# 執行 Heartbeat 檢查
python3 heartbeat-trigger.py
```

**輸出示例**：
```
🧠 初始化 Soul Memory System v3.2.2...
✅ 記憶系統就緒

🩺 Heartbeat 記憶檢查 (2026-02-23 20:20:06 UTC)
- [Auto-Save] 條目：0 條
- [Heartbeat 提取] 條目：42 條

🔍 開始主動提取對話...
📝 找到 9 條 recent 消息
⭐ 識別出 0 條重要內容
🔒 已有 42 條今日記憶

📊 最終狀態:
❌ 無新記憶需要保存
```

---

## 📋 Feature Details

### Priority System

**優先級標籤**決定記憶重要性：

| 標籤 | 級別 | 行為 |
|-----|------|------|
| `[C]` | **Critical** | 永不衰減，始終保留 |
| `[I]` | **Important** | 慢速衰減，保留 90 天 |
| `[N]` | **Normal** | 快速衰減，保留 30 天 |

### Keyword Search

**純本地實現** - 無需外部 API：

- ✅ 全文關鍵詞索引
- ✅ 語義同義詞擴展
- ✅ 相似度評分 + 優先級加權
- ✅ 類別過濾

### Classification System

**默認類別**（完全可自定義）：

> **User_Identity** | **Tech_Config** | **Project** | **Science** | **History** | **General**

---

## 🏗️ 架構

```
soul-memory-v3.2/
│
├── core.py                    # 核心系統編排器
├── cli.py                     # CLI 接口（純 JSON 輸出）
├── heartbeat-trigger.py       # Heartbeat 自動提取 v3.2.2
├── dedup_hashes.json          # MD5 哈希追蹤（去重）
├── modules/                   # 功能模塊
│   ├── priority_parser.py    # [A] 優先級解析器
│   ├── vector_search.py      # [B] 向量搜索
│   ├── dynamic_classifier.py # [C] 動態分類器
│   ├── version_control.py    # [D] 版本控制
│   ├── memory_decay.py       # [E] 記憶衰減
│   └── auto_trigger.py       # [F] 自動觸發
│
├── cache/                     # 自動生成緩存
├── extensions/                # OpenClaw Plugin（v0.1.0 beta）
│   └── soul-memory/
│       ├── index.ts          # Plugin Hook handler
│       ├── openclaw.plugin.json
│       └── package.json
├── test_all_modules.py       # 完整測試套件
└── install.sh                 # 安裝腳本 v3.2.2
```

---

## 🔒 隱私與安全

> **您的數據完全在您控制下**

- ✅ **無外部 API 調用** - 100% 離線兼容
- ✅ **無雲端服務** - 無第三方依賴
- ✅ **域隔離** - 完全數據隔離
- ✅ **開源** - 透明 MIT 許可證

---

## 📐 技術規格

| 規格 | 詳細 |
|------|------|
| **Python 版本** | 3.7+ |
| **依賴** | 無（純 Python 標準庫） |
| **存儲** | 本地 JSON 文件 |
| **搜索** | 關鍵詞匹配 + 語義擴展 |
| **分類** | 動態學習 + 預設規則 |
| **記憶格式** | Markdown + 優先級標籤 |
| **去重算法** | MD5 哈希 |
| **CLI 輸出** | 純 JSON |

---

## 🧪 測試

運行完整測試套件：

```bash
python3 test_all_modules.py
```

### 預期輸出

```
==================================================
🧠 Soul Memory System v3.2.2 - Test Suite
==================================================

📦 Testing Module A: Priority Parser...
  ✅ Priority Parser: PASS

📦 Testing Module B: Vector Search...
  ✅ Vector Search: PASS

[...]

==================================================
📊 Results: 8 passed, 0 failed
==================================================
✅ All tests passed!
```

---

## 📝 Version History

| Version | Date | Changes |
|---------|------|---------|
| **Plugin v0.2.1-beta** | 2026-02-25 | **prependContext 累積修復**：從 `event.prompt` 提取查詢，增強遺留格式清理 |
| **v3.2.2** | 2026-02-23 | **Heartbeat 去重機制** + **寬鬆模式** + **CLI 接口** + **OpenClaw Plugin v0.1.0 beta** |
| **v3.2.1** | 2026-02-19 | **索引策略改進**：Markdown 區塊級索引，減少 93% Token 消耗 |
| **v3.2.0** | 2026-02-19 | **Heartbeat 主動提取** + **寬鬆模式**（降低識別閾值） |
| **v3.1.1** | 2026-02-19 | **Hotfix**: 雙軌記憶持久化防止 OpenClaw 會話覆蓋 |
| **v3.1.0** | 2026-02-18 | **廣東話語法分支**：語氣詞分級 + 語境映射 + 粵語檢測 |
| **v3.0.0** | 2026-02-18 | **Web UI v1.0**: FastAPI dashboard + real-time stats |
| **v2.2.0** | 2026-02-18 | **CJK 智能分詞** + **Post-Response Auto-Save** |
| **v2.1.0** | 2026-02-17 | 重新品牌為 Soul Memory，技術中立化 |
| **v2.0.0** | 2026-02-17 | 自託管版本，完全獨立 |

---

## 🔧 安裝與卸載

### 安裝

```bash
# 執行安裝腳本
bash install.sh

# 設置自動觸發（可選）
python3 heartbeat-trigger.py
```

### 卸載

\>\> **卸載腳本可以完全清除 Soul Memory 的所有集成配置**

\>\> 使用方法：

\>\> \`\`\`bash
\>\> \# 基本卸載（會提示確認）
\>\> bash uninstall.sh
\>\>
\>\> \# 創建備份後卸載（推薦）
\>\> bash uninstall.sh --backup
\>\>
\>\> \# 自動確認（無需手動確認）
\>\> bash uninstall.sh --backup --confirm
\>\> \`\`\`

\>\> **卸載項目**：
\>\> 1. 移除 OpenClaw Plugin 配置（`~/.openclaw/openclaw.json`）
\>\> 2. 禁用 Heartbeat 自動觸發（`HEARTBEAT.md`）
\>\> 3. 禁用自動記憶注入（Plugin）
\>\> 4. 禁用自動記憶保存（Post-Response Auto-Save）

\>\> **恢復配置**：
\>\> 卸載腳本會在 `~/workspace/soul-memory-backup/YYYYMMDD-HHMMSS/` 創建備份，包含：
\>\> - `openclaw.json.backup`：原始配置
\>\> - `HEARTBEAT.md.backup`：原始 Heartbeat 文件

---

## 🔧 OpenClaw Plugin 使用

### 安裝配置

```bash
# 1. 執行安裝腳本（默認包含 Plugin）
bash install.sh

# 2. 配置 OpenClaw (~/.openclaw/openclaw.json)
{
  "plugins": {
    "entries": {
      "soul-memory": {
        "enabled": true,
        "config": {
          "enabled": true,
          "topK": 5,
          "minScore": 0.0
        }
      }
    }
  }
}

# 3. 重啟 Gateway
openclaw gateway restart
```

### Plugin 行為

**自動觸發**：每次回答前自動執行

1. 提取用戶消息查詢（移除元數據）
2. 搜索相關記憶（top_k = 5）
3. 格式化記憶上下文
4. 注入到提示詞之前

---

## 📦 Plugin 推送記錄

**Commit**: `9acbf51`
**Repository**: https://github.com/kingofqin2026/Soul-Memory-

---

## 📄 License

MIT License - see [LICENSE](LICENSE) for details

---

<div align="center">

## 🙏 Acknowledgments

**Soul Memory System v3.2** is a **personal AI assistant memory management tool**, designed for personal use.

---

made with ❤️ by **kingofqin2026**

[⬆ Back to Top](#-soul-memory-system-v32)

</div>


## [Inlined Source Files]

### __init__.py

```python
#!/usr/bin/env python3
"""
Soul Memory System v2.1
智能記憶管理系統

Description:
A lightweight, self-hosted memory system for AI assistants.
No external dependencies. No cloud services required.

Version: 2.1.0
License: MIT
"""

from .core import SoulMemorySystem

__version__ = "2.1.0"
__description__ = "AI Memory Management System"

__all__ = ['SoulMemorySystem']
```

### _meta.json

```json
{
  "owner": "kingofqin2026",
  "slug": "soul-memory",
  "displayName": "Soul Memory",
  "latest": {
    "version": "3.2.2",
    "publishedAt": 1771981297038,
    "commit": "https://github.com/openclaw/skills/commit/f643da7e897524666be8f2cb8665f0e2c0e25ebd"
  },
  "history": []
}
```

### cli.py

```python
#!/usr/bin/env python3
"""
Soul Memory CLI Interface for OpenClaw Plugin

Provides a simple command-line interface for searching memories.
Output is JSON formatted for easy parsing by TypeScript/JavaScript.
"""

import sys
import json
import argparse
from pathlib import Path
from typing import List, Dict, Any

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

try:
    from core import SoulMemorySystem, SearchResult
except ImportError:
    print("Error: Could not import SoulMemorySystem", file=sys.stderr)
    sys.exit(1)


def format_results_for_json(results: List[SearchResult]) -> List[Dict[str, Any]]:
    """Format search results for JSON output"""
    formatted = []
    for result in results:
        formatted.append({
            "path": result.source if hasattr(result, 'source') else "UNKNOWN",
            "content": result.content.strip(),
            "score": float(result.score),
            "priority": result.priority if hasattr(result, 'priority') else "N"
        })
    return formatted


def search_command(args: argparse.Namespace) -> None:
    """Execute search command and output JSON results"""
    try:
        # Suppress initialization output by redirecting stdout for initialization only
        import io
        old_stdout = sys.stdout

        # Initialize memory system silently
        sys.stdout = io.StringIO()
        try:
            memory_system = SoulMemorySystem()
            memory_system.initialize()
        finally:
            sys.stdout = old_stdout

        # Search
        results = memory_system.search(
            args.query,
            top_k=args.top_k
        )

        # Filter by min_score if provided
        if args.min_score > 0:
            results = [r for r in results if r.score >= args.min_score]

        # Format and output (pure JSON only)
        formatted = format_results_for_json(results)
        print(json.dumps(formatted, ensure_ascii=False, indent=2))

    except Exception as e:
        import traceback
        error_result = [{
            "error": str(e),
            "path": "ERROR",
            "content": f"Search failed: {e}",
            "score": 0.0
        }]
        print(json.dumps(error_result, ensure_ascii=False), file=sys.stdout)
        sys.exit(1)


def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description="Soul Memory CLI for OpenClaw",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s search "SSH VPS problem" --top_k 3
  %(prog)s search "QST physics" --min_score 2.0
        """
    )

    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Search command
    search_parser = subparsers.add_parser('search', help='Search memory')
    search_parser.add_argument('query', help='Search query text')
    search_parser.add_argument('--top_k', type=int, default=5,
                               help='Number of results to return (default: 5)')
    search_parser.add_argument('--min_score', type=float, default=0.0,
                               help='Minimum similarity score (default: 0.0)')
    search_parser.set_defaults(func=search_command)

    # Parse arguments
    args = parser.parse_args()

    # Execute command
    if args.command == 'search':
        search_command(args)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == '__main__':
    main()
```

### core.py

```python
#!/usr/bin/env python3
"""
Soul Memory System v3.1 - Core Orchestrator
智能記憶管理系統核心 + 廣東話語法分支

Author: Li Si (李斯)
Date: 2026-02-18

v3.1.0 - Added Cantonese (廣東話) Grammar Branch
"""

import os
import sys
import json
import hashlib
from typing import List, Optional, Dict, Any
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

# Ensure module path
if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import all modules
from modules.priority_parser import PriorityParser, Priority, ParsedMemory
from modules.vector_search import VectorSearch, SearchResult
from modules.dynamic_classifier import DynamicClassifier
from modules.version_control import VersionControl
from modules.memory_decay import MemoryDecay
from modules.auto_trigger import AutoTrigger, auto_trigger, get_memory_context
from modules.cantonese_syntax import CantoneseSyntaxBranch, CantoneseAnalysisResult, ToneIntensity, ContextType


@dataclass
class MemoryQueryResult:
    """Memory query result"""
    content: str
    score: float
    source: str
    line_number: int
    category: str
    priority: str


class SoulMemorySystem:
    """
    Soul Memory System v3.1
    
    Features:
    - Priority-based memory management [C]/[I]/[N]
    - Semantic keyword search (local, no external APIs)
    - Dynamic category classification
    - Automatic version control
    - Memory decay & cleanup
    - Pre-response auto-trigger
    - Cantonese (廣東話) Grammar Branch v3.1.0
    """
    
    VERSION = "3.2.2"
    
    def __init__(self, base_path: Optional[str] = None):
        """Initialize memory system"""
        self.base_path = Path(base_path) if base_path else Path(__file__).parent
        self.cache_path = self.base_path / "cache"
        self.cache_path.mkdir(exist_ok=True)
        
        # Initialize modules
        self.priority_parser = PriorityParser()
        self.vector_search = VectorSearch()
        self.classifier = DynamicClassifier()
        self.version_control = VersionControl(str(self.base_path))
        self.memory_decay = MemoryDecay(self.cache_path)
        self.auto_trigger = AutoTrigger(self)
        
        # v3.1.0: Cantonese Grammar Branch
        self.cantonese_branch = CantoneseSyntaxBranch()
        
        self.indexed = False
    
    def initialize(self):
        """Initialize and build index"""
        print(f"🧠 Initializing Soul Memory System v{self.VERSION}...")
        
        # Load or build search index
        index_file = self.cache_path / "index.json"
        
        if index_file.exists():
            with open(index_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            self.vector_search.load_index(data)
            print(f" Loaded index with {len(data.get('segments', []))} segments")
        else:
            print(" Building index...")
            memory_files = [
                Path.home() / ".openclaw" / "workspace" / "MEMORY.md",
            ]
            memory_dir = Path.home() / ".openclaw" / "workspace" / "memory"
            
            for memory_file in memory_files:
                if memory_file.exists() and memory_file.is_file():
                    self.vector_search.index_file(memory_file)
            
            # Index all .md files in memory directory
            if memory_dir.exists() and memory_dir.is_dir():
                for md_file in memory_dir.glob("*.md"):
                    self.vector_search.index_file(md_file)
            
            # Save index
            data = self.vector_search.export_index()
            with open(index_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            print(f" Built index with {len(data.get('segments', []))} segments")
        
        self.indexed = True
        print(f"✅ Ready")
        return self
    
    def search(self, query: str, top_k: int = 5) -> List[SearchResult]:
        """Search memory"""
        if not self.indexed:
            self.initialize()
        return self.vector_search.search(query, top_k)
    
    def add_memory(self, content: str, category: Optional[str] = None) -> str:
        """Add new memory"""
        memory_id = hashlib.md5(content.encode()).hexdigest()[:8]
        
        # Parse priority
        parsed = self.priority_parser.parse(content)
        
        # Classify if category not provided
        if not category:
            category = self.classifier.classify(content)
        
        segment = {
            'id': memory_id,
            'content': content,
            'source': 'manual_add',
            'line_number': 0,
            'category': category,
            'priority': parsed.priority.value,
            'timestamp': datetime.now().isoformat(),
            'keywords': self.vector_search._extract_keywords(content)
        }
        
        self.vector_search.add_segment(segment)
        
        # Save updated index
        data = self.vector_search.export_index()
        with open(self.cache_path / "index.json", 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        return memory_id
    
    def pre_response_trigger(self, query: str) -> Dict[str, Any]:
        """Pre-response auto-trigger"""
        return self.auto_trigger.trigger(query)
    
    def post_response_trigger(self, user_query: str, assistant_response: str, 
                              importance_threshold: str = "N") -> Optional[str]:
        """
        Post-response auto-save trigger
        自动识别重要内容并保存到记忆
        
        v3.1.1 Hotfix: 使用追加模式寫入記憶檔案，避免 OpenClaw 會話覆蓋問題
        """
        from datetime import datetime
        
        # 檢測是否為粵語
        is_canto, canto_conf = self.cantonese_branch.detect_cantonese(assistant_response)
        
        # 解析优先级
        parsed = self.priority_parser.parse(assistant_response)
        priority = parsed.priority.value
        
        # 根据阈值决定是否保存
        priority_order = {"C": 3, "I": 2, "N": 1}
        threshold_val = priority_order.get(importance_threshold, 1)
        content_val = priority_order.get(priority, 1)
        
        if content_val < threshold_val:
            return None
        
        # 生成唯一記憶 ID (加入時間戳避免覆蓋)
        timestamp = datetime.now()
        memory_id = hashlib.md5(
            f"{user_query}{timestamp.isoformat()}".encode()
        ).hexdigest()[:8]
        
        # ===== v3.1.1 Hotfix: 雙軌保存機制 =====
        
        # 1. 保存到 JSON 索引 (原有機制)
        content_to_save = f"[Auto-Save] Q: {user_query}\nA: {assistant_response[:500]}"
        if is_canto and canto_conf >= 0.3:
            content_to_save = f"[Cantonese] {content_to_save}"
        
        category = self.classifier.classify(assistant_response)
        
        # 添加到 JSON 索引
        memory_id_json = self.add_memory(content=content_to_save, category=category)
        
        # 2. 【關鍵】追加寫入每日記憶檔案 (防止覆蓋)
        daily_file = Path.home() / ".openclaw" / "workspace" / "memory" / f"{timestamp.strftime('%Y-%m-%d')}.md"
        daily_file.parent.mkdir(parents=True, exist_ok=True)
        
        # 使用追加模式 "a" 而非覆蓋模式 "w"
        backup_entry = f"""
## [{priority}] ({timestamp.strftime('%H:%M:%S')}) {memory_id}
**Query:** {user_query[:100]}{'...' if len(user_query) > 100 else ''}

**Response:** {assistant_response[:300]}{'...' if len(assistant_response) > 300 else ''}

**Meta:** Auto-save | Priority: [{priority}] | Category: {category}
{'**Cantonese:** Yes (confidence: {:.2f})'.format(canto_conf) if is_canto else ''}
---
"""
        try:
            with open(daily_file, "a", encoding="utf-8") as f:
                f.write(backup_entry)
            print(f"📝 Auto-saved [{priority}] memory: {memory_id} (backup to {daily_file.name})")
        except Exception as e:
            print(f"⚠️ Backup write failed: {e}")
        
        return memory_id
    
    # ========== v3.1.0: Cantonese Grammar Branch Methods ==========
    
    def analyze_cantonese(self, text: str) -> CantoneseAnalysisResult:
        """
        分析粵語文本
        
        Args:
            text: 要分析的文本
        
        Returns:
            CantoneseAnalysisResult 完整分析結果
        """
        return self.cantonese_branch.analyze(text)
    
    def suggest_cantonese_expression(self, concept: str, 
                                     context: str = None,
                                     intensity: str = None) -> List[str]:
        """
        建議廣東話表達
        
        Args:
            concept: 要表達的概念
            context: 語境類型 (閒聊/正式/幽默/讓步/強調)
            intensity: 語氣強度 (輕微/中等/強烈)
        
        Returns:
            建議表達列表
        """
        # 轉換參數
        ctx = None
        if context:
            ctx_map = {
                "閒聊": ContextType.CASUAL,
                "正式": ContextType.FORMAL,
                "幽默": ContextType.HUMOR,
                "讓步": ContextType.CONCESSION,
                "強調": ContextType.EMPHASIS
            }
            ctx = ctx_map.get(context)
        
        inten = None
        if intensity:
            int_map = {
                "輕微": ToneIntensity.LIGHT,
                "中等": ToneIntensity.MEDIUM,
                "強烈": ToneIntensity.STRONG
            }
            inten = int_map.get(intensity)
        
        return self.cantonese_branch.suggest_expression(concept, ctx, inten)
    
    def learn_cantonese_pattern(self, text: str, context: str, feedback: str = None):
        """
        學習新的廣東話表達模式
        
        Args:
            text: 表達文本
            context: 語境類型
            feedback: 用戶反饋
        """
        ctx_map = {
            "閒聊": ContextType.CASUAL,
            "正式": ContextType.FORMAL,
            "幽默": ContextType.HUMOR,
            "讓步": ContextType.CONCESSION,
            "強調": ContextType.EMPHASIS
        }
        ctx = ctx_map.get(context, ContextType.CASUAL)
        self.cantonese_branch.learn_pattern(text, ctx, feedback)
    
    def stats(self) -> Dict[str, Any]:
        """System statistics"""
        cantonese_stats = self.cantonese_branch.get_stats()
        
        return {
            'version': self.VERSION,
            'indexed': self.indexed,
            'total_segments': len(self.vector_search.segments) if self.vector_search else 0,
            'categories': len(self.classifier.categories) if self.classifier else 0,
            'cantonese': cantonese_stats
        }


# Convenience alias
QSTMemorySystem = SoulMemorySystem  # Backward compatibility


if __name__ == "__main__":
    # Test
    system = SoulMemorySystem()
    system.initialize()
    
    # Test search
    results = system.search("memory system test", top_k=3)
    print(f"\nFound {len(results)} results")
    for r in results[:3]:
        print(f"  [{r.priority}] {r.content[:80]}...")
    
    # Test Cantonese
    print("\n" + "="*50)
    print("🧪 測試廣東話語法分支")
    
    test_cases = [
        "悟飯好犀利架！",
        "係咁樣既，所以技術上係可行既",
        "好啦好啦，算啦",
    ]
    
    for text in test_cases:
        result = system.analyze_cantonese(text)
        print(f"\n📝: {text}")
        print(f"   粵語: {'✅' if result.is_cantonese else '❌'} ({result.confidence:.2f})")
        print(f"   語境: {result.suggested_context.value}")
        print(f"   強度: {result.suggested_intensity.value}")
```

### dedup_hashes.json

```json
{
  "2026-02-19": [
    "6363ee9671aa59829dcb90ba48c04e20",
    "46a1e8d1ce0fa4226d3b9ec37acbc0a1",
    "22417b5a95eb07661f3773c2e88ae85e",
    "d7d23c90f9ee915e0a72ca033f7ddf42",
    "b6a4f6378f9865f0aaa9157de6ed1ba5"
  ],
  "2026-02-20": [
    "b6a4f6378f9865f0aaa9157de6ed1ba5",
    "d46e67b4aa95cdd43e93d6ae2de12aac",
    "c82b87f41532d03e5ff46609135d99b6",
    "d84878a2cb630c6939d93031c1d08b31",
    "30a512e81fea38d9ae55e3d9fe7d67ea",
    "30c906f89c6b400d7d94c5b1a3f51a89",
    "e7aa58534e216d96869b0586d88abadd",
    "efc808b52831781447545912ad24cd78",
    "c9a640d374a0c5c15de480c9df4dc09a",
    "117bd0d0646c4ab7854918e2d3a47765",
    "38bfc2feda469e93d67efbdf00de83e1",
    "d295000df3b655b559dc699b35672e75",
    "fc7d768279def87e42b2bc15b293cba4",
    "8075d3120e97c40ed8af1bd53fe377df",
    "bc8798d234e47209cfc79b4767409bc1",
    "5c40bcfa19ca6d93f06fb53bb9187eb6",
    "0eaa5a3ced2e3b48d0fcac59a4cd7ca1",
    "650829fba9ea624b29da411b4ed06579",
    "3e3f05a0a71b900ec07f21a14cd22de6",
    "4059344e1c04805300e5307d7a039a80",
    "5459c70b37652aecc059419cd05ecc8b",
    "1380b0516cccb26885a85028476d0582"
  ],
  "2026-02-21": [
    "02d2835ad4bd29f7bd97ee22eb67881d",
    "0d638cbc4defde690028f2194403e3ef",
    "2850666a414cec912eaeef9707f1e774",
    "d9aaf7065ee2200f580103b3dc8252f5",
    "0a8e32323ef12db76ebd77fa35e7de15",
    "fcca36c017fcb2517a3fb8ccaad9e6de",
    "d32abb647d4ba19f24563f5c0f78e7e8",
    "91eb277933d140f43c0780c133f84237",
    "e06b7a4eb84f6136213bac72cab8deb2",
    "09b18ecd30cd05cddca59dda964bc538",
    "706b06b1032db54111b47b585475a317",
    "fd4188ae2ab9210425a566a75f3b386a",
    "6c69e9b3134163ed2f23fab605df5eee",
    "16c36adb1784ebb438ec1b315021b01e",
    "53a43ca35e87db206b94ef36e9a4f462",
    "2eded450d5355403b29fb62fa48f2044",
    "5b729abc458feaf424a6ed53fbfe045c",
    "cd240c4e175e0969419b965a8c203691",
    "5dca3afb1308be0f9eacc3dcfda52027",
    "a034064b14e83ea1caf93e479f926a26",
    "8d71c951aef9818f4eac1f393ba16a80",
    "039fc1079223cfa9940ca424f97d7ad0",
    "ec77bc46efcec8ff198f693b7e1a36c7",
    "681003774239f6ca2c93602a23bc7efd",
    "8f2c9420cd7ecf141224de1e8a5a2df5",
    "ecdc169eb1fc170053b4621242ba37f1",
    "0949e04add8546cbe7a79a6b244e4514",
    "23edcad0807bd3ef542c4ebff92acc9f",
    "60c70b537796592eb6ed6161871b03c2",
    "99cc7caf3deabe18e85872cfc9b3fbe7",
    "eb9842d268336ad8d98724cb194583ef",
    "9778ba89f2a95d5ca58d563991dde768",
    "a3a81fd421371272e783e9d3bee91396",
    "03dbc27e5ee54bc69b9a6f5ec6b4ffe8",
    "165187a050666dd2b6d7b4b14cfbeeb3",
    "56037fd2b94788460aae2d7e81a1f958",
    "1e3395e66f012224435e76a5b5b47580",
    "4939160970266b6b4bf045c073b231de",
    "2c14733309707b8cc8afa45e7f1733cc",
    "14979e5a561a8cc042795bf29e4342e0",
    "871095fb68351cb58ea567051532d075",
    "edbd6056f170e34ff32f1a63071806c0",
    "70e2d6d843c8a2a3f08b6c028a4b1d4e",
    "2ae36b4f6e85341c26088425fcd07876",
    "bdc83b836ce896c15a2f8d42c6780c19",
    "9e83aced51c9ae1629f13a035a9961f7",
    "6358bdabae9e9b8cc2f705be4dd11aee",
    "a59c9c13243ae47f968e5666501f3602",
    "ce4d321986cd959af4da61944226172a",
    "1951e00d4eae44c8f89900bbd00213e7",
    "776915e1eb78b42427b445e5f04c850f",
    "20434199776c964eb549deded076631e",
    "6498f510af685171e2ee1073bc7f3cdb",
    "9ab5b8529f85d058ccdc93e016b4ad27"
  ],
  "2026-02-22": [
    "2415950a92a39a8820fed57097f3a109",
    "913f7138cd3d83a0dc60d1d6fc5864c2",
    "6d0bc40502498be1dbf00ecaa8d91b94",
    "5f89b4277b99d08051d08f519d475b53",
    "4e2fed96c05b28b565a92732ef2bc545",
    "db1e66e5bd460b5110f0a96b88186cdd",
    "cd3b3d097c6f385da226373e3825c5aa",
    "37ca2e9016c9d4835bb9ab42687e7234",
    "a32a76b082d03c57c4c9d4d2574b52be"
  ],
  "2026-02-23": [
    "2325eb7c358ba6687dc69d06c0b62a42",
    "adb578295a1eb536187b448472d4d6d2",
    "b6f1d6d7f5ab9fccd106af8f3a7f822b",
    "95e01fcbde04d5e7d72ae9b6557de6c2",
    "cc8b89d612891a21bcb04ecef90bee67",
    "06f59c51cdb10e965c48273d52075fa4",
    "b8152a384f9d6b3d329d85101a27829f",
    "c7d27f57401bba055c02d67afd455eb3",
    "10f558fa55963689f9a781ec91c1c3e6",
    "501147013a1a8d54afb4c7532dc9bcce",
    "c425036dfe414c3c5c4f6d5a2086029c",
    "b3b524528f0b8bf15bdb293d580b093f",
    "05cfb2e6af1787d262dbe9c2c9d67b35",
    "d1b312ba96bf8f121422fa75352107ef",
    "aab865ff98a684e9529b69a690621e61",
    "cefca965f1d73218b3df48e324e30e5a",
    "d218236ec66e9e35ada9dd2b52e336d4",
    "cc4e159e3a003b29142838435a4f0f4a",
    "3de8182f52fdae379044a465a1e62e38",
    "ffcdd3a37b33352dc5ecf0e43fd9c7b2",
    "3e96fa5c93999e40fc51492ee25d03ab",
    "6902c941e5644c55ab8aff2a56f27c7d",
    "6c9729679b63523fb7b9e577a1a0d220",
    "4b6f07794eee55fdcbc9a4aa336f4c5d",
    "63fa338952cd5b8ca6c5a464bb7566e7",
    "673715c0adf4099f221efe99e8858bf0",
    "cc7d3338d9a51223c4e190996a6e6faa",
    "c8ccf58cbf333d9ba4eb47ec05129b72",
    "b07d2b7bf64b42e61f35391db2b168c2",
    "279602f97e5309de02592b19f9da92eb",
    "7e7c7e3fc720a8e120929274ec4f3c2d",
    "34d5b473db2d415c2b92a5151b561f04",
    "59dbe59aa6462744fcba2aaf27b519fa",
    "d5a8942579ee9fbb3803aa0a859cddaf",
    "c25e6744865a6b129123f480321646ff",
    "4606167777a6275bf5e2b188f71ef26e",
    "085d5e05c5d48bb28630e83bf1c39a5c",
    "f3abd41eaa01ee015406f3c66168b2e1",
    "4c66ae4c7f9f516a80b7f178a40cf063",
    "fb6870a9c00ef2e097800ff5db767d58",
    "ee0685646fbcb0075c7ca2582dd5eb21",
    "386f1c9ef6b6406862e84b9d8b9cc56e",
    "7e3ca1edb8b7be66cbfe1fccd5f41ee9",
    "d667c9efafeaceaf199a03888a0f53c4",
    "4a9869effb896f6f5aa281f9551fae10"
  ],
  "2026-02-24": [
    "3d763120d6b48cffe5267e268d900da4",
    "f6578d63e624d1b0100dbfb06e70138f",
    "e2773931ada26df84c33048239b4d33c",
    "12358bc3bc251a29e7371493684221b6",
    "077212dcaf810b36bb5bef8a53664eda",
    "139b16dc53fc7afcf3e4c1dd2b2f7f31",
    "7df61598eb130f249aadffc381be5232",
    "107a1acef2b9e9d56de731c6d3284274",
    "8e3fe767573ec9f38fcc1836cc829810",
    "59fe74182111ad11ea816036e971c4cb",
    "9d284fc1a23df92a194e95964db10286",
    "9796e378886c7a5920ad348ec60d370f",
    "a6c640d3a3c8b5aeaa60b9bc1b5f57e7",
    "39c9ab9def4ea0d3b8a070e648d39b52",
    "111a05b6bc35b93c996d3671a98d68e8",
    "f0814fe1dc23378287218637f1952770",
    "0116717d5d47c61072a94b457b2a6477",
    "0bc4ea791fe70eb3e75dfc8d8380d96c",
    "9dd1d61f478e59c7d86cfbe05c6cef03",
    "8754017e61c69d7c880ebbd12dad5282",
    "0f5df8b012a3498b3a87d961cd61c6e3",
    "57a2e4f5154bc6c657c3f14d07789d52",
    "edc3235d972947e1b31897ead527ee7f",
    "28e59113d72c373d886a8319fad5ff2a",
    "90a1e53cfba4b71a53edac3c652d6ca6",
    "7b68ab6c14b9c30f98395e830ed391de"
  ]
}
```

### heartbeat-trigger.py

```python
#!/usr/bin/env python3
"""
Soul Memory Heartbeat Auto-Save Trigger
v3.2.4 - 寬鬆識別模式（降低閾值 + 擴展關鍵詞 + 減少排除規則）
"""

import sys
import os
import json
import re
import hashlib
from pathlib import Path
from datetime import datetime, timedelta

SOUL_MEMORY_PATH = os.environ.get('SOUL_MEMORY_PATH', os.path.dirname(__file__))
sys.path.insert(0, SOUL_MEMORY_PATH)

from core import SoulMemorySystem

# OpenClaw session 路徑
SESSIONS_DIR = Path.home() / ".openclaw" / "agents" / "main" / "sessions"
SESSIONS_JSON = SESSIONS_DIR / "sessions.json"

# 去重記錄文件
DEDUP_FILE = Path.home() / ".openclaw" / "workspace" / "soul-memory" / "dedup_hashes.json"

def get_active_session_id():
    """獲取當前 active session 的 ID"""
    try:
        with open(SESSIONS_JSON, 'r', encoding='utf-8') as f:
            sessions = json.load(f)
        
        # 找到最近更新的 session
        best_session = None
        best_time = 0
        
        for key, data in sessions.items():
            if isinstance(data, dict) and 'updatedAt' in data:
                if data['updatedAt'] > best_time:
                    best_time = data['updatedAt']
                    best_session = data.get('sessionId', key)
        
        return best_session
    except Exception as e:
        print(f"⚠️ 無法讀取 sessions.json: {e}")
        return None

def read_session_messages(session_id, hours=1):
    """讀取 session 對話內容（最近 N 小時）"""
    session_file = SESSIONS_DIR / f"{session_id}.jsonl"
    
    if not session_file.exists():
        print(f"⚠️ Session 檔案不存在: {session_file}")
        return []
    
    messages = []
    cutoff_time = datetime.now() - timedelta(hours=hours)
    
    try:
        with open(session_file, 'r', encoding='utf-8') as f:
            for line in f:
                if not line.strip():
                    continue
                
                try:
                    entry = json.loads(line)
                    
                    # 只處理消息類型
                    if entry.get('type') != 'message':
                        continue
                    
                    # 解析時間戳
                    timestamp_str = entry.get('timestamp', '')
                    if not timestamp_str:
                        continue
                    
                    try:
                        msg_time = datetime.fromisoformat(timestamp_str.replace('Z', '+00:00'))
                        msg_time = msg_time.replace(tzinfo=None)
                    except:
                        continue
                    
                    # 只處理最近的消息
                    if msg_time < cutoff_time:
                        continue
                    
                    # 提取消息內容
                    message = entry.get('message', {})
                    role = message.get('role', '')
                    content = message.get('content', [])
                    
                    # 提取文本內容
                    text_content = ''
                    if isinstance(content, list):
                        for item in content:
                            if isinstance(item, dict) and item.get('type') == 'text':
                                text_content += item.get('text', '')
                    
                    if text_content.strip():
                        messages.append({
                            'time': msg_time,
                            'role': role,
                            'content': text_content.strip()
                        })
                        
                except json.JSONDecodeError:
                    continue
                    
    except Exception as e:
        print(f"⚠️ 讀取 session 檔案錯誤: {e}")
    
    return messages

def identify_important_content(messages):
    """識別重要內容（寬鬆模式 v3.2.4）"""
    important = []
    
    for msg in messages:
        content = msg['content']
        
        # 排除內容（寬鬆版本）
        # 1. 太短（降低閾值）
        if len(content) < 30:
            continue
        
        # 2. 系統指令（僅排除 HEARTBEAT.md）
        if 'HEARTBEAT.md' in content or 'Read HEARTBEAT.md' in content:
            continue
        
        # 識別重要內容（寬鬆啟發式規則）
        importance_score = 0
        priority = 'N'  # 默認 Normal
        
        # 長文本內容（降低閾值 > 100 字）
        if len(content) > 100:
            importance_score += 2
            if len(content) > 200:
                priority = 'I'
        
        # 包含專有名詞或主題詞（擴展列表）
        topic_keywords = [
            '劇情', '故事', '設定', '歷史', 'QST', '物理', '公式',
            '配置', '安裝', 'API', 'Token', '密鑰', 'SSH', 'VPS',
            '秦王', '陛下', '臣', '記住', '重要', '備份', '連接',
            '問題', '解決', '完成', '成功', '失敗', '錯誤',
            '網絡', '防火牆', '封禁', '登錄', '密碼',
            'GitHub', '倉庫', '推送到', '提交', '版本',
            'OpenClaw', 'Heartbeat', '記憶', '系統',
            '任務', '命令', '執行', '重啟', '配置'
        ]
        
        for keyword in topic_keywords:
            if keyword in content:
                importance_score += 1
                if keyword in ['重要', 'QST', '物理', '公式', '配置', '安裝', 'Token', '密鑰', '備份', 'GitHub', 'SSH', 'VPS']:
                    priority = 'C' if importance_score < 3 else priority
                break
        
        # 定義、說明模式（擴展）
        if re.search(r'是.*的|定義|屬於|包括|原理|方式|方法|步驟|設置', content):
            importance_score += 1
        
        # 劇情/故事模式
        if re.search(r'第.\集|情節|角色|劇中|主角|劇情', content):
            importance_score += 1
            priority = 'I'
        
        # AI 回應內容（降低閾值 >= 1）
        if msg['role'] == 'assistant' and importance_score >= 1:
            important.append({
                'time': msg['time'],
                'content': content,
                'priority': priority
            })
    
    return important

def save_to_daily_file(content, priority):
    """保存到 daily file"""
    today = datetime.now().strftime('%Y-%m-%d')
    daily_dir = Path.home() / ".openclaw" / "workspace" / "memory"
    daily_file = daily_dir / f"{today}.md"
    
    # 確保目錄存在
    daily_dir.mkdir(parents=True, exist_ok=True)
    
    # 生成內容
    timestamp = datetime.now().strftime('%H:%M')
    header = "\n\n" + "-" * 50 + "\n"
    header += f"## [{priority}] {timestamp} - Heartbeat 自動提取\n"
    header += f"**來源**：Session 對話回顧\n"
    header += f"**時區**：UTC\n\n"
    
    # 追加到檔案
    with open(daily_file, 'a', encoding='utf-8') as f:
        f.write(header)
        f.write(content)
        f.write('\n')
    
    return str(daily_file)

def get_content_hash(content):
    """計算內容哈希（用於去重）"""
    return hashlib.md5(content.encode('utf-8')).hexdigest()

def get_saved_hashes(today_date=None):
    """獲取已保存的內容哈希"""
    if today_date is None:
        today_date = datetime.now().strftime('%Y-%m-%d')

    if not DEDUP_FILE.exists():
        return {}

    try:
        with open(DEDUP_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)

        # 返回今天的哈希集合
        return data.get(today_date, set())
    except Exception as e:
        print(f"⚠️ 讀取去重記錄失敗: {e}")
        return set()

def save_hash(today_date, content_hash):
    """記錄新的內容哈希"""
    try:
        # 讀取現有記錄
        if DEDUP_FILE.exists():
            with open(DEDUP_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
        else:
            data = {}

        # 更新今天的哈希集合
        if today_date not in data:
            data[today_date] = []

        if content_hash not in data[today_date]:
            data[today_date].append(content_hash)

        # 保存
        with open(DEDUP_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    except Exception as e:
        print(f"⚠️ 保存去重記錄失敗: {e}")

def check_daily_memory():
    """檢查今日記憶檔案"""
    today = datetime.now().strftime('%Y-%m-%d')
    daily_file = Path.home() / ".openclaw" / "workspace" / "memory" / f"{today}.md"
    
    if daily_file.exists():
        with open(daily_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 計算各類標記數量
        auto_save_count = content.count('[Auto-Save]')
        heartbeat_extract_count = content.count('## [I]') + content.count('## [C]') - content.count('[Auto-Save]')
        
        return auto_save_count, heartbeat_extract_count
    
    return 0, 0

def main():
    """Heartbeat 檢查點"""
    print(f"🧠 初始化 Soul Memory System v3.2.2...")
    system = SoulMemorySystem()
    system.initialize()
    print(f"✅ 記憶系統就緒")

    # 步驟 1：檢查現有記憶
    auto_save_count, heartbeat_extract_count = check_daily_memory()

    print(f"\n🩺 Heartbeat 記憶檢查 ({datetime.now().strftime('%Y-%m-%d %H:%M:%S')} UTC)")
    print(f"- [Auto-Save] 條目：{auto_save_count} 條")
    print(f"- [Heartbeat 提取] 條目：{heartbeat_extract_count} 條")

    # 步驟 2：主動提取對話（新功能 v3.2.0）
    print(f"\n🔍 開始主動提取對話...")

    session_id = get_active_session_id()
    if not session_id:
        print("⚠️ 無法獲取 session ID，跳過對話提取")
    else:
        print(f"📋 當前 Session: {session_id[:8]}...")

        # 讀取最近 1 小時的對話
        messages = read_session_messages(session_id, hours=1)
        print(f"📝 找到 {len(messages)} 條 recent 消息")

        # 識別重要內容
        important = identify_important_content(messages)
        print(f"⭐ 識別出 {len(important)} 條重要內容")

        # 去重：獲取已保存的哈希
        today = datetime.now().strftime('%Y-%m-%d')
        saved_hashes = get_saved_hashes(today)
        print(f"🔒 已有 {len(saved_hashes)} 條今日記憶")

        # 保存重要內容（跳過重複）
        saved_count = 0
        skipped_count = 0

        for item in important:
            content_hash = get_content_hash(item['content'])

            # 檢查是否已經保存過
            if content_hash in saved_hashes:
                skipped_count += 1
                print(f"  ⏭️  跳過重複 [{item['priority']}] - {len(item['content'])} 字")
                continue

            # 保存新內容
            daily_file = save_to_daily_file(item['content'], item['priority'])
            save_hash(today, content_hash)  # 記錄哈希
            saved_count += 1
            print(f"  ✅ 保存 [{item['priority']}] {saved_count}/{len(important)} - {len(item['content'])} 字")

        if saved_count > 0:
            print(f"💾 已保存 {saved_count} 條新記憶至 {daily_file}")
        if skipped_count > 0:
            print(f"🔄 跳過 {skipped_count} 條重複記憶")

    # 最終報告
    print(f"\n📊 最終狀態:")
    new_auto_save, new_heartbeat = check_daily_memory()

    if new_auto_save > auto_save_count or new_heartbeat > heartbeat_extract_count:
        print(f"✅ 新增記憶已保存")
        print(f"   - Auto-Save: {new_auto_save - auto_save_count} 條")
        print(f"   - Heartbeat 提取: {new_heartbeat - heartbeat_extract_count} 條")
        print(f"   ↳ 保存至 memory/{datetime.now().strftime('%Y-%m-%d')}.md")
    else:
        print("❌ 無新記憶需要保存")

if __name__ == '__main__':
    main()
```

### install.sh

```shell
#!/bin/bash

################################################################################
# Soul Memory System v3.2.2 - Installation Script
#
# 功能：自動安裝 Soul Memory 系統 + OpenClaw Plugin + Heartbeat 自動儲存
# 用法：bash install.sh [--dev] [--path /custom/path] [--with-plugin]
################################################################################

set -e

# 顏色定義
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 配置變數
INSTALL_PATH="${HOME}/.openclaw/workspace/soul-memory"
DEV_MODE=false
INSTALL_PLUGIN=true
OPENCLAW_EXTENSIONS="${HOME}/.openclaw/extensions"
PYTHON_MIN_VERSION="3.7"

################################################################################
# 函數定義
################################################################################

print_header() {
    echo -e "${BLUE}╔════════════════════════════════════════════════════════════════╗${NC}"
    echo -e "${BLUE}║   🧠 Soul Memory System v3.2.2 - Installation Script          ║${NC}"
    echo -e "${BLUE}║   CLI + Heartbeat v3.2.2 + OpenClaw Plugin Support          ║${NC}"
    echo -e "${BLUE}╚════════════════════════════════════════════════════════════════╝${NC}"
    echo ""
}

print_step() {
    echo -e "${BLUE}▶ $1${NC}"
}

print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

check_python() {
    print_step "檢查 Python 環境..."

    if ! command -v python3 &> /dev/null; then
        print_error "Python 3 未安裝"
        echo "請先安裝 Python 3.7 或更高版本"
        exit 1
    fi

    PYTHON_VERSION=$(python3 --version | awk '{print $2}')
    print_success "Python 版本: $PYTHON_VERSION"
}

check_git() {
    print_step "檢查 Git 環境..."

    if ! command -v git &> /dev/null; then
        print_error "Git 未安裝"
        echo "請先安裝 Git"
        exit 1
    fi

    GIT_VERSION=$(git --version | awk '{print $3}')
    print_success "Git 版本: $GIT_VERSION"
}

check_openclaw() {
    print_step "檢查 OpenClaw 安裝..."

    if [ ! -d "${HOME}/.openclaw" ]; then
        print_warning "OpenClaw 未安裝，將跳過 Plugin 安裝"
        INSTALL_PLUGIN=false
        return
    fi

    print_success "OpenClaw 已安裝: ~/.openclaw"
}

parse_arguments() {
    CLEAN_INSTALL=false

    while [[ $# -gt 0 ]]; do
        case $1 in
            --clean)
                CLEAN_INSTALL=true
                print_warning "清理模式：將先執行卸載"
                shift
                ;;
            --dev)
                DEV_MODE=true
                print_warning "開發模式已啟用"
                shift
                ;;
            --path)
                INSTALL_PATH="$2"
                shift 2
                ;;
            --without-plugin)
                INSTALL_PLUGIN=false
                print_warning "將跳過 OpenClaw Plugin 安裝"
                shift
                ;;
            --help)
                show_help
                exit 0
                ;;
            *)
                print_error "未知參數: $1"
                show_help
                exit 1
                ;;
        esac
    done
}

show_help() {
    cat << EOF
用法: bash install.sh [選項]

選項:
    --dev                  啟用開發模式（包含測試套件）
    --path PATH            自定義安裝路徑（默認: ~/.openclaw/workspace/soul-memory）
    --without-plugin       跳過 OpenClaw Plugin 安裝
    --help                 顯示此幫助信息

示例:
    bash install.sh
    bash install.sh --dev
    bash install.sh --path /opt/soul-memory
    bash install.sh --without-plugin
EOF
}

clone_or_update() {
    print_step "克隆/更新 Soul Memory 倉庫..."

    if [ -d "$INSTALL_PATH" ]; then
        print_warning "目錄已存在: $INSTALL_PATH"
        echo "正在更新..."
        cd "$INSTALL_PATH"
        git pull origin main
    else
        mkdir -p "$(dirname "$INSTALL_PATH")"
        git clone https://github.com/kingofqin2026/Soul-Memory-.git "$INSTALL_PATH"
        cd "$INSTALL_PATH"
    fi

    print_success "倉庫已同步"
}

install_dependencies() {
    print_step "安裝 Python 依賴..."

    if [ -f "$INSTALL_PATH/requirements.txt" ]; then
        if ! command -v pip3 &> /dev/null; then
            print_warning "pip3 未安未安裝，嘗試使用 python3 -m pip"
            python3 -m pip install --upgrade pip
        fi

        pip3 install -r "$INSTALL_PATH/requirements.txt" || true
        print_success "依賴安裝完成"
    else
        print_warning "requirements.txt 未找到，跳過依賴安裝"
    fi
}

run_tests() {
    print_step "運行測試套件..."

    if [ -f "$INSTALL_PATH/test_all_modules.py" ]; then
        cd "$INSTALL_PATH"
        python3 test_all_modules.py

        if [ $? -eq 0 ]; then
            print_success "所有測試通過"
        else
            print_error "測試失敗"
            exit 1
        fi
    else
        print_warning "test_all_modules.py 未找到，跳過測試"
    fi
}

setup_heartbeat_v32() {
    print_step "配置 Heartbeat v3.2.2 去重機制..."

    HEARTBEAT_FILE="${HOME}/.openclaw/workspace/HEARTBEAT.md"

    # 檢查 HEARTBEAT.md 是否已包含 v3.2.2 配置
    if [ -f "$HEARTBEAT_FILE" ] && grep -q "v3.2.2" "$HEARTBEAT_FILE"; then
        print_success "Heartbeat v3.2.2 配置已存在"
    else
        print_step "自動更新 HEARTBEAT.md..."
        cat > "$HEARTBEAT_FILE" << 'HEARTBEAT'
# Heartbeat Tasks (丞相職責) v3.2.2

## 🤖 自動執行：Soul Memory v3.2.2 Heartbeat 檢查

**每次 Heartbeat 時自動執行以下命令**：

```bash
python3 /root/.openclaw/workspace/soul-memory/heartbeat-trigger.py
```

如果輸出 `HEARTBEAT_OK`，則無新記憶需要處理。

---

## Soul Memory 自動記憶系統 v3.2.2

### 🎯 系統架構（Heartbeat 寬鬆模式 + 去重機制）

| 機制 | 觸發條件 | 版本 |
|------|----------|------|
| **OpenClaw Plugin** | 每次回答前（before_prompt_build） | ✅ v0.1.0 beta |
| **Heartbeat 寬鬆模式** | 每 30 分鐘左右 | ✅ v3.2.2 |
| **CLI 接口** | 手動調用 / 測試 | ✅ v3.2.2 |
| **手動即時保存** | 重要對話後立即 | ✅ 可用 |

### 📋 Heartbeat 職責 (v3.2.2)

- [ ] 最近對話回顧（識別定義/資料/配置/搜索結果）
- [ ] 主動提取重要內容（寬鬆模式：降低閾值）
- [ ] 關鍵記憶保存（[C] 定義 / [I] 資料+配置 / ❌ 指令+問候）
- [ ] 每日檔案檢查（memory/YYYY-MM-DD.md）
- [ ] ~~X (Twitter) 新聞監控~~ - 已停止

### 🎯 v3.2.2 寬鬆模式改進

| 項目 | 修改前（嚴格） | 修改後（寬鬆） |
|------|--------------|--------------|
| **最小長度** | 50 字 | **30 字** ↓ |
| **長文本閾值** | > 200 字 | **> 100 字** ↓ |
| **最低 importance_score** | >= 2 | **>= 1** ↓ |
| **排除規則** | HEARTBEAT.md + Read HEARTBEAT.md + [xxx] | **僅 HEARTBEAT.md** ✅ |

### 🔄 v3.2.2 去重機制

- **MD5 哈希追蹤**：已保存內容不重複
- **數據結構**：dedup_hashes.json（每日哈希集合）
- **效率提升**：避免重複保存，節省空間

If nothing needs attention, reply HEARTBEAT_OK.
HEARTBEAT
        print_success "HEARTBEAT.md 已自動更新為 v3.2.2"
    fi
}

setup_openclaw_plugin() {
    if [ "$INSTALL_PLUGIN" != true ]; then
        return
    fi

    print_step "配置 OpenClaw v0.1.0 Plugin..."

    # 創建 Plugin 目錄
    PLUGIN_DIR="${OPENCLAW_EXTENSIONS}/soul-memory"
    mkdir -p "$PLUGIN_DIR"

    # 檢查 Plugin 文件是否已存在
    if [ -f "$PLUGIN_DIR/openclaw.plugin.json" ] && [ -f "$PLUGIN_DIR/index.ts" ]; then
        print_warning "Plugin 文件已存在，跳過創建"
    else
        print_step "創建 Plugin 檔案..."

        # 創建 openclaw.plugin.json
        cat > "$PLUGIN_DIR/openclaw.plugin.json" << 'PLUGIN_JSON'
{
  "id": "soul-memory",
  "name": "Soul Memory Context Injector",
  "version": "0.1.0-beta",
  "description": "Automatically injects Soul Memory search results before each response using before_prompt_build Hook",
  "main": "index.ts",
  "configSchema": {
    "type": "object",
    "additionalProperties": false,
    "properties": {
      "enabled": {
        "type": "boolean",
        "default": true,
        "description": "Enable Soul Memory injection"
      },
      "topK": {
        "type": "number",
        "default": 5,
        "minimum": 1,
        "maximum": 10,
        "description": "Number of memory results to retrieve"
      },
      "minScore": {
        "type": "number",
        "default": 0.0,
        "minimum": 0.0,
        "maximum": 10.0,
        "description": "Minimum similarity score threshold"
      }
    }
  },
  "uiHints": {
    "enabled": {
      "label": "Enable Soul Memory Injection",
      "description": "Automatically search and inject memory before responses"
    },
    "topK": {
      "label": "Memory Results Count",
      "placeholder": "5",
      "description": "How many relevant memories to retrieve"
    },
    "minScore": {
      "label": "Minimum Score",
      "placeholder": "0.0",
      "description": "Only show memories above this similarity score"
    }
  }
}
PLUGIN_JSON
        print_success "已創成: $PLUGIN_DIR/openclaw.plugin.json"

        # 創建 index.ts
        cat > "$PLUGIN_DIR/index.ts" << 'PLUGIN_TS'
import { exec } from 'child_process';
import { promisify } from 'util';

const execAsync = promisify(exec);

interface SoulMemoryConfig {
  enabled: boolean;
  topK: number;
  minScore: number;
}

interface MemoryResult {
  path: string;
  content: string;
  score: number;
  priority?: string;
}

async function searchMemories(query: string, config: SoulMemoryConfig): Promise<MemoryResult[]> {
  try {
    const { stdout } = await execAsync(
      `python3 /root/.openclaw/workspace/soul-memory/cli.py search "${query}" --top_k ${config.topK} --min_score ${config.minScore}`,
      { timeout: 5000 }
    );

    const results = JSON.parse(stdout || '[]');
    return Array.isArray(results) ? results : [];
  } catch (error) {
    console.error('[Soul Memory] Search failed:', error instanceof Error ? error.message : String(error));
    return [];
  }
}

function buildMemoryContext(results: MemoryResult[]): string {
  if (results.length === 0) return '';

  let context = '\\n## 🧠 Memory Context\\n\\n';

  results.forEach((result, index) => {
    const scoreBadge = result.score > 5 ? '🔥' : result.score > 3 ? '⭐' : '';
    const priorityBadge = result.priority === 'C' ? '[🔴 Critical]'
                        : result.priority === 'I' ? '[🟡 Important]'
                        : '';

    context += `${index + 1}. ${scoreBadge} ${priorityBadge} ${result.content}\\n`;

    if (result.path && result.score > 3) {
      context += `   *Source: ${result.path}*\\n`;
    }
    context += '\\n';
  });

  return context;
}

function getLastUserMessage(messages: any[]): string {
  if (!messages || messages.length === 0) return '';

  for (let i = messages.length - 1; i >= 0; i--) {
    const msg = messages[i];
    if (msg.role === 'user' && msg.content) {
      if (Array.isArray(msg.content)) {
        return msg.content
          .filter((item: any) => item.type === 'text')
          .map((item: any) => item.text)
          .join(' ');
      } else if (typeof msg.content === 'string') {
        return msg.content;
      }
    }
  }

  return '';
}

export default function register(api: any) {
  const logger = api.logger || console;

  logger.info('[Soul Memory] Plugin registered via api.register()');

  api.on('before_prompt_build', async (event: any, ctx: any) => {
    const config: SoulMemoryConfig = {
      enabled: true,
      topK: 5,
      minScore: 0.0,
      ...api.config.plugins?.entries?.['soul-memory']?.config
    };

    logger.info('[Soul Memory] ✓ BEFORE_PROMPT_BUILD HOOK CALLED via api.on()');
    logger.debug(`[Soul Memory] Config: enabled=${config.enabled}, topK=${config.topK}, minScore=${config.minScore}`);
    logger.debug(`[Soul Memory] Event: prompt=${event.prompt?.substring(0, 50)}..., messages=${event.messages?.length || 0}`);
    logger.debug(`[Soul Memory] Context: agentId=${ctx.agentId}, sessionKey=${ctx.sessionKey}`);

    if (!config.enabled) {
      logger.info('[Soul Memory] Plugin disabled, skipping');
      return {};
    }

    const messages = event.messages || [];
    const lastUserMessage = getLastUserMessage(messages);

    logger.debug(`[Soul Memory] Last user message length: ${lastUserMessage.length}`);

    if (!lastUserMessage || lastUserMessage.trim().length === 0) {
      logger.debug('[Soul Memory] No user message found, skipping');
      return {};
    }

    const query = lastUserMessage
      .split(/[。!！?？\\n]/)[0]
      .trim()
      .substring(0, 200);

    if (query.length < 5) {
      logger.debug(`[Soul Memory] Query too short (${query.length} chars): "${query}", skipping`);
      return {};
    }

    logger.info(`[Soul Memory] Searching for: "${query}"`);

    const results = await searchMemories(query, config);

    logger.info(`[Soul Memory] Found ${results.length} results`);

    if (results.length === 0) {
      logger.info('[Soul Memory] No memories found');
      return {};
    }

    const memoryContext = buildMemoryContext(results);

    logger.info(`[Soul Memory] Injected ${results.length} memories into prompt (${memoryContext.length} chars)`);

    return {
      prependContext: memoryContext
    };
  });

  logger.info('[Soul Memory] Hook registered via api.on(): before_prompt_build');
}
PLUGIN_TS
        print_success "已創成: $PLUGIN_DIR/index.ts"

        # 創建 package.json
        cat > "$PLUGIN_DIR/package.json" << 'PACKAGE_JSON'
{
  "name": "soul-memory-plugin",
  "version": "0.1.0-beta",
  "description": "Soul Memory Context Injector for OpenClaw",
  "type": "module",
  "main": "index.ts"
}
PACKAGE_JSON
        print_success "已創成: $PLUGIN_DIR/package.json"
    fi

    # 配置 OpenClaw
    OPENCLAW_CONFIG="${HOME}/.openclaw/openclaw.json"

    if [ -f "$OPENCLAW_CONFIG" ]; then
        print_step "配置 OpenClaw..."

        # 檢查是否已配置
        if grep -q '"soul-memory"' "$OPENCLAW_CONFIG"; then
            print_success "OpenClaw 已配置 soul-memory"
        else
            print_warning "需要手動配置 OpenClaw（以下命令）:"
            echo ""
            echo -e "${YELLOW}在 ~/.openclaw/openclaw.json 的 plugins.entries 中添加：${NC}"
            echo ""
            echo '  "soul-memory": {'
            echo '    "enabled": true,'
            echo '    "config": {'
            echo '      "enabled": true,'
            echo '      "topK": 5,'
            echo '      "minScore": 0.0'
            echo '    }'
            echo '  }'
            echo ""
            echo -e "${YELLOW}然後重啟 Gateway：${NC}"
            echo '  openclaw gateway restart'
            echo ""
        fi
    fi

    print_success "OpenClaw Plugin 配置完成"
}

setup_environment() {
    print_step "設置環境變數..."

    SHELL_RC=""
    if [ -f "$HOME/.bashrc" ]; then
        SHELL_RC="$HOME/.bashrc"
    elif [ -f "$HOME/.zshrc" ]; then
        SHELL_RC="$HOME/.zshrc"
    fi

    if [ -n "$SHELL_RC" ]; then
        if ! grep -q "SOUL_MEMORY_PATH" "$SHELL_RC"; then
            cat >> "$SHELL_RC" << EOF

# Soul Memory System v3.2.2
export SOUL_MEMORY_PATH="$INSTALL_PATH"
export PYTHONPATH="\${SOUL_MEMORY_PATH}:\${PYTHONPATH}"
EOF
            print_success "環境變數已添加到 $SHELL_RC"
            print_warning "請運行: source $SHELL_RC"
        else
            print_success "環境變數已存在"
        fi
    fi
}

verify_installation() {
    print_step "驗證安裝..."

    cd "$INSTALL_PATH"

    # 檢查 v3.2.2 核心文件
    REQUIRED_FILES=(
        "core.py"
        "cli.py"
        "heartbeat-trigger.py"
        "dedup_hashes.json"
        "README.md"
    )

    ALL_EXIST=true
    for file in "${REQUIRED_FILES[@]}"; do
        if [ -f "$file" ]; then
            echo -e "${GREEN}  ✓${NC} $file"
        else
            echo -e "${RED}  ✗${NC} $file"
            ALL_EXIST=false
        fi
    done

    # 檢查 modules
    echo ""
    echo "Check modules:"
    MODULE_FILES=(
        "modules/priority_parser.py"
        "modules/vector_search.py"
        "modules/dynamic_classifier.py"
        "modules/auto_trigger.py"
        "modules/cantonese_syntax.py"
    )

    for file in "${MODULE_FILES[@]}"; do
        if [ -f "$file" ]; then
            echo -e "${GREEN}  ✓${NC} $file"
        else
            echo -e "${RED}  ✗${NC} $file"
        fi
    done

    # 測試 CLI
    echo ""
    print_step "測試 CLI 接口..."
    python3 "$INSTALL_PATH/cli.py" search "test" --top_k 1 &> /dev/null
    if [ $? -eq 0 ]; then
        print_success "CLI 接口正常"
    else
        print_warning "CLI 接口測試失敗（可能需要初始化系統）"
    fi

    if [ "$ALL_EXIST" = true ]; then
        print_success "所有必需文件已就位"
    else
        print_error "某些文件缺失"
    fi
}

print_summary() {
    echo ""
    echo -e "${BLUE}╔════════════════════════════════════════════════════════════════╗${NC}"
    echo -e "${BLUE}║                    ✅ 安裝完成                                ║${NC}"
    echo -e "${BLUE}║              Soul Memory System v3.2.2                       ║${NC}"
    echo -e "${BLUE}║           + OpenClaw Plugin v0.1.0 beta                     ║${NC}"
    echo -e "${BLUE}╚════════════════════════════════════════════════════════════════╝${NC}"
    echo ""
    echo -e "${GREEN}📍 安裝位置:${NC} $INSTALL_PATH"
    echo -e "${GREEN}📦 OpenClaw Plugin:${NC} ~/.openclaw/extensions/soul-memory"
    echo ""
    echo -e "${GREEN}🎯 v3.2.2 新功能:${NC}"
    echo "  • CLI 接口（純 JSON 輸出）"
    echo "  • Heartbeat v3.2.2 寬鬆模式（降低識別閾值）"
    echo "  • MD5 哈希去重機制（防止重複保存）"
    echo "  • OpenClaw Plugin（before_prompt_build Hook）"
    echo ""
    echo -e "${GREEN}📋 後續步驟:${NC}"
    echo ""
    echo "1. 設置環境變數:"
    echo -e "   ${YELLOW}source ~/.bashrc${NC}  (或 ~/.zshrc)"
    echo ""
    echo "2. 驗證安裝:"
    echo -e "   ${YELLOW}cd $INSTALL_PATH${NC}"
    echo -e "   ${YELLOW}python3 cli.py search 'test' --top_k 1${NC}"
    echo ""
    echo "3. 測試 Heartbeat:"
    echo -e "   ${YELLOW}python3 $INSTALL_PATH/heartbeat-trigger.py${NC}"
    echo ""
    if [ "$INSTALL_PLUGIN" = true ]; then
        echo "4. 配置 OpenClaw（如果尚未配置）:"
        echo "   在 ~/.openclaw/openclaw.json 的 plugins.entries 中添加:"
        echo "   "
        echo '   "soul-memory": {'
        echo '     "enabled": true,'
        echo '     "config": {'
        echo '       "enabled": true,'
        echo '       "topK": 5,'
        echo '       "minScore": 0.0'
        echo '     }'
        echo '   }'
        echo ""
        echo "5. 重啟 OpenClaw Gateway:"
        echo -e "   ${YELLOW}openclaw gateway restart${NC}"
        echo ""
    fi
    echo -e "${GREEN}📚 文檔:${NC}"
    echo -e "   ${YELLOW}$INSTALL_PATH/README.md${NC}"
    echo ""
}

main() {
    print_header

    parse_arguments "$@"

    # 清理模式：先卸載再安裝
    if [ "$CLEAN_INSTALL" = true ]; then
        print_warning "執行清理安裝..."
        if [ -f "${INSTALL_PATH}/uninstall.sh" ]; then
            bash "${INSTALL_PATH}/uninstall.sh" --backup --confirm || {
                print_warning "卸載失敗，繼續安裝..."
            }
        else
            print_warning "未找到 uninstall.sh，跳過卸載"
        fi
        echo ""
    fi

    check_python
    check_git
    check_openclaw
    clone_or_update
    install_dependencies

    if [ "$DEV_MODE" = true ]; then
        run_tests
    fi

    setup_heartbeat_v32
    setup_openclaw_plugin
    setup_environment
    verify_installation

    print_summary

    print_success "Soul Memory System v3.2.2 安裝完成！"
}

main "$@"
```

### modules/__init__.py

```python
#!/usr/bin/env python3
"""
Soul Memory System v2.1 - Modules Package
Modules:
- priority_parser: Tag parsing and priority detection
- vector_search: Semantic keyword search (local)
- dynamic_classifier: Auto-learning categories
- version_control: Git integration
- memory_decay: Time-based decay and cleanup
- auto_trigger: Pre-response memory retrieval
"""

__version__ = "2.1.0"

# Make modules available
from .priority_parser import PriorityParser, Priority, ParsedMemory
from .vector_search import VectorSearch, SearchResult
from .dynamic_classifier import DynamicClassifier
from .version_control import VersionControl
from .memory_decay import MemoryDecay
from .auto_trigger import AutoTrigger

__all__ = [
    'PriorityParser', 'Priority', 'ParsedMemory',
    'VectorSearch', 'SearchResult',
    'DynamicClassifier',
    'VersionControl',
    'MemoryDecay',
    'AutoTrigger'
]
```

### modules/auto_trigger.py

```python
#!/usr/bin/env python3
"""
Soul Memory Module F: Auto-Trigger
Pre-response memory retrieval

Automatically searches relevant memories before responding.
Based on query type selection rules.

Author: Soul Memory System
Date: 2026-02-17
"""

import os
import sys
from typing import Dict, List, Any, Optional
from dataclasses import dataclass

# Ensure module path
if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


@dataclass
class TriggerResult:
    """Auto-trigger result"""
    query: str
    detected_category: str
    memories: List[Dict[str, Any]]
    context_summary: str


# Selection Rules - Generic query type mapping
SELECTION_RULES = {
    # Physics/Science
    "physics": "Science",
    "science": "Science",
    "理論": "Science",
    "物理": "Science",
    
    # User identity
    "user": "User_Identity",
    "我是誰": "User_Identity",
    "身份": "User_Identity",
    "preferences": "User_Identity",
    "喜好": "User_Identity",
    
    # Technical config
    "config": "Tech_Config",
    "ssh": "Tech_Config",
    "api": "Tech_Config",
    "key": "Tech_Config",
    "配置": "Tech_Config",
    
    # Projects
    "project": "Project",
    "專案": "Project",
    "項目": "Project",
    
    # History
    "history": "History",
    "歷史": "History",
    "之前": "History",
    
    # General
    "記憶": "Memory",
    "memory": "Memory",
}


class AutoTrigger:
    """
    Auto-Trigger System
    
    Pre-response memory retrieval based on query type.
    """
    
    def __init__(self, memory_system=None):
        self.memory_system = memory_system
    
    def _detect_category(self, query: str) -> str:
        """Detect query category"""
        query_lower = query.lower()
        
        for keyword, category in SELECTION_RULES.items():
            if keyword in query_lower:
                return category
        
        return "General"
    
    def trigger(self, query: str, top_k: int = 5) -> Dict[str, Any]:
        """
        Auto-trigger memory search
        
        Returns relevant memories for the query.
        """
        category = self._detect_category(query)
        
        if self.memory_system:
            results = self.memory_system.search(query, top_k=top_k)
            memories = [
                {
                    'content': r.content,
                    'score': r.score,
                    'priority': r.priority,
                    'category': r.category
                }
                for r in results
            ]
        else:
            memories = []
        
        # Build context summary
        if memories:
            context = f"Found {len(memories)} relevant memories in category '{category}'"
        else:
            context = f"No memories found for query in category '{category}'"
        
        return {
            'query': query,
            'category': category,
            'memories': memories,
            'context': context
        }


def auto_trigger(query: str, top_k: int = 5) -> Dict[str, Any]:
    """Convenience function for auto-trigger"""
    trigger = AutoTrigger()
    return trigger.trigger(query, top_k)


def get_memory_context(query: str) -> str:
    """Get memory context as string"""
    result = auto_trigger(query)
    return result.get('context', '')


if __name__ == "__main__":
    # Test
    trigger = AutoTrigger()
    
    test_queries = [
        "What are my preferences?",
        "How does the physics theory work?",
        "What's the API configuration?",
        "Tell me about history"
    ]
    
    for q in test_queries:
        result = trigger.trigger(q)
        print(f"Query: {q}")
        print(f"  Category: {result['category']}")
        print(f"  Context: {result['context']}")
        print()
```

### modules/cantonese_syntax.py

```python
"""
Soul Memory v3.1 - Cantonese (廣東話) Grammar Branch Module
廣東話語法分支 - 語氣詞與語境映射系統

Version: 3.1.0
Author: Li Si (李斯)
"""

import re
from enum import Enum
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass, field


class ToneIntensity(Enum):
    """語氣強度等級"""
    LIGHT = "輕微"      # 程度 1
    MEDIUM = "中等"    # 程度 2
    STRONG = "強烈"    # 程度 3


class ContextType(Enum):
    """語境類型"""
    CASUAL = "閒聊"      # 輕鬆對話
    FORMAL = "正式"      # 技術/正式討論
    HUMOR = "幽默"       # 輕鬆幽默
    CONCESSION = "讓步"  # 讓步語氣
    EMPHASIS = "強調"    # 強調語氣


@dataclass
class CantoneseExpression:
    """廣東話表達單元"""
    phrase: str
    tone_intensity: ToneIntensity
    context_types: List[ContextType]
    examples: List[str]
    tags: List[str]
    frequency: int = 0  # 使用頻率統計


@dataclass
class CantoneseAnalysisResult:
    """粵語分析結果"""
    is_cantonese: bool
    confidence: float
    detected_particles: List[str]
    suggested_context: ContextType
    suggested_intensity: ToneIntensity
    tone_analysis: Dict[str, any] = field(default_factory=dict)


class CantoneseSyntaxBranch:
    """
    廣東話語法分支核心類別
    
    功能：
    1. 管理語氣詞及其程度分級
    2. 語境映射與自動選擇
    3. 粵語檢測與分析
    4. 動態表達建議
    """
    
    VERSION = "3.1.0"
    
    def __init__(self):
        # 語氣詞分類
        self.tone_particles: Dict[ToneIntensity, List[CantoneseExpression]] = {
            ToneIntensity.LIGHT: [],
            ToneIntensity.MEDIUM: [],
            ToneIntensity.STRONG: []
        }
        
        # 語境映射
        self.context_mappings: Dict[ContextType, List[str]] = {}
        
        # 用戶偏好記憶
        self.user_preferences: Dict[str, List[str]] = {}
        
        # 學習到的表達模式
        self.learned_patterns: List[Dict] = []
        
        # 初始化預設數據
        self._init_default_data()
    
    def _init_default_data(self):
        """初始化預設廣東話數據"""
        # 程度 1：輕微
        self.tone_particles[ToneIntensity.LIGHT] = [
            CantoneseExpression("架", ToneIntensity.LIGHT, [ContextType.CASUAL, ContextType.EMPHASIS], 
                              ["係架", "好架", "明架"], ["語氣詞", "輕微", "肯定"]),
            CantoneseExpression("啦", ToneIntensity.LIGHT, [ContextType.CASUAL, ContextType.CONCESSION],
                              ["好啦", "算啦", "夠啦"], ["語氣詞", "輕微", "讓步"]),
            CantoneseExpression("囉", ToneIntensity.LIGHT, [ContextType.CASUAL, ContextType.EMPHASIS],
                              ["係囉", "好囉", "得囉"], ["語氣詞", "輕微", "認同"]),
            CantoneseExpression("喎", ToneIntensity.LIGHT, [ContextType.CASUAL],
                              ["係喎", "哦喎"], ["語氣詞", "輕微", "醒悟"]),
            CantoneseExpression("嘅", ToneIntensity.LIGHT, [ContextType.CASUAL],
                              ["係嘅", "好嘅", "得嘅"], ["語氣詞", "輕微", "肯定"]),
        ]
        
        # 程度 2：中等
        self.tone_particles[ToneIntensity.MEDIUM] = [
            CantoneseExpression("真係...啦", ToneIntensity.MEDIUM, [ContextType.EMPHASIS, ContextType.CASUAL],
                              ["真係勁架啦", "真係犀利啦"], ["語氣詞", "中等", "強調"]),
            CantoneseExpression("都...架", ToneIntensity.MEDIUM, [ContextType.CASUAL, ContextType.EMPHASIS],
                              ["我都係架", "你都識架"], ["語氣詞", "中等", "包含"]),
            CantoneseExpression("好啦", ToneIntensity.MEDIUM, [ContextType.CONCESSION, ContextType.CASUAL],
                              ["好啦好啦", "好啦啦"], ["語氣詞", "中等", "讓步"]),
            CantoneseExpression("算啦", ToneIntensity.MEDIUM, [ContextType.CONCESSION],
                              ["算啦算啦", "唔緊要算啦"], ["語氣詞", "中等", "放棄"]),
            CantoneseExpression("咁啦", ToneIntensity.MEDIUM, [ContextType.CONCESSION, ContextType.CASUAL],
                              ["咁啦咁啦", "係咁啦"], ["語氣詞", "中等", "讓步"]),
        ]
        
        # 程度 3：強烈
        self.tone_particles[ToneIntensity.STRONG] = [
            CantoneseExpression("好犀利架！", ToneIntensity.STRONG, [ContextType.HUMOR, ContextType.EMPHASIS],
                              ["悟飯好犀利架！", "呢招好犀利架！"], ["語氣詞", "強烈", "讚嘆"]),
            CantoneseExpression("係晒架！", ToneIntensity.STRONG, [ContextType.EMPHASIS, ContextType.HUMOR],
                              ["係晒架！", "真係係晒架！"], ["語氣詞", "強烈", "完全肯定"]),
            CantoneseExpression("搞掂晒啦！", ToneIntensity.STRONG, [ContextType.HUMOR, ContextType.CONCESSION],
                              ["搞掂晒啦！", "完成晒啦！"], ["語氣詞", "強烈", "完成"]),
            CantoneseExpression("犀利到爆！", ToneIntensity.STRONG, [ContextType.HUMOR, ContextType.EMPHASIS],
                              ["犀利到爆！", "勁到爆！"], ["語氣詞", "強烈", "極致"]),
            CantoneseExpression("勁到癲！", ToneIntensity.STRONG, [ContextType.HUMOR],
                              ["勁到癲！", "犀利到癲！"], ["語氣詞", "強烈", "誇張"]),
        ]
        
        # 語境映射
        self.context_mappings = {
            ContextType.CASUAL: ["架", "啦", "囉", "犀利", "好", "得", "嘅", "喎"],
            ContextType.FORMAL: ["係咁", "所以", "咁樣", "即係", "其實", "基本上"],
            ContextType.HUMOR: ["衰鬼", "扮晒嘢", "犀利到爆", "搞掂晒", "真係離譜", "勁到癲"],
            ContextType.CONCESSION: ["好啦", "算啦", "咁啦", "無謂啦", "罷就"],
            ContextType.EMPHASIS: ["真係", "確實", "老實講", "老實說", "講真"]
        }
    
    def detect_cantonese(self, text: str) -> Tuple[bool, float]:
        """
        檢測文本是否包含廣東話元素
        
        Returns:
            (是否為粵語, 置信度 0-1)
        """
        # 粵語特有字符
        cantonese_chars = {'架', '啦', '囉', '嘅', '咁', '咗', '吓', '喎', 
                          '嘢', '係', '喺', '睇', '瞓', '飲', '緊', '過', '哋', '冇', '唔'}
        
        # 粵語特有詞彙
        cantonese_words = ['唔', '冇', '哋', '咁', '咗', '喺', '喎', '嘢', '係咪',
                          '點解', '點樣', '幾多', '幾好', '真係', '老實講', '犀利', '勁']
        
        score = 0
        
        # 檢測特有字符
        for char in cantonese_chars:
            if char in text:
                score += 0.05
        
        # 檢測特有詞彙
        for word in cantonese_words:
            if word in text:
                score += 0.1
        
        # 語氣詞加分
        for particle in ['架', '啦', '囉', '喎', '嘅']:
            if particle in text:
                score += 0.15
        
        # 特殊表達模式
        patterns = [
            r'[\u4e00-\u9fff]+架[!！.）\s]',
            r'[\u4e00-\u9fff]+啦[!！.）\s]',
            r'[\u4e00-\u9fff]+囉[!！.）\s]',
            r'真係[\u4e00-\u9fff]+',
            r'好[\u4e00-\u9fff]+架',
        ]
        
        for pattern in patterns:
            if re.search(pattern, text):
                score += 0.2
        
        is_cantonese = score >= 0.3
        confidence = min(score, 1.0)
        
        return is_cantonese, confidence
    
    def analyze(self, text: str) -> CantoneseAnalysisResult:
        """
        深度分析粵語文本
        
        Returns:
            CantoneseAnalysisResult 完整分析結果
        """
        is_canto, confidence = self.detect_cantonese(text)
        
        # 檢測到的語氣詞
        detected_particles = []
        for intensity, expressions in self.tone_particles.items():
            for expr in expressions:
                if expr.phrase in text:
                    detected_particles.append(expr.phrase)
                for ex in expr.examples:
                    if ex in text:
                        detected_particles.append(ex)
        
        detected_particles = list(set(detected_particles))
        
        # 推斷語境
        suggested_context = self._infer_context(text)
        
        # 推斷語氣強度
        suggested_intensity = self._infer_intensity(text, detected_particles)
        
        # 語氣分析詳情
        tone_analysis = {
            "particle_count": len(detected_particles),
            "has_strong_tone": any(p in text for p in ["！", "犀利到爆", "勁到"]),
            "has_concession": any(p in text for p in ["好啦", "算啦", "咁啦"]),
            "formality_level": "正式" if suggested_context == ContextType.FORMAL else "非正式"
        }
        
        return CantoneseAnalysisResult(
            is_cantonese=is_canto,
            confidence=confidence,
            detected_particles=detected_particles,
            suggested_context=suggested_context,
            suggested_intensity=suggested_intensity,
            tone_analysis=tone_analysis
        )
    
    def _infer_context(self, text: str) -> ContextType:
        """推斷語境類型"""
        scores = {ctx: 0 for ctx in ContextType}
        
        for ctx, keywords in self.context_mappings.items():
            for kw in keywords:
                if kw in text:
                    scores[ctx] += 1
        
        # 特殊規則
        if any(w in text for w in ["技術", "分析", "開發", "系統"]):
            scores[ContextType.FORMAL] += 2
        if any(w in text for w in ["哈哈", "笑話", "衰鬼", "離譜"]):
            scores[ContextType.HUMOR] += 2
        if any(w in text for w in ["好啦", "算啦", "咁啦", "無謂"]):
            scores[ContextType.CONCESSION] += 2
        
        max_score = max(scores.values())
        if max_score == 0:
            return ContextType.CASUAL
        
        for ctx, score in scores.items():
            if score == max_score:
                return ctx
        
        return ContextType.CASUAL
    
    def _infer_intensity(self, text: str, particles: List[str]) -> ToneIntensity:
        """推斷語氣強度"""
        # 強烈標記
        strong_markers = ["！", "犀利到爆", "勁到", "係晒", "搞掂晒"]
        if any(m in text for m in strong_markers):
            return ToneIntensity.STRONG
        
        # 中等標記
        medium_markers = ["真係", "都...架", "好啦", "算啦"]
        if any(m in text for m in medium_markers):
            return ToneIntensity.MEDIUM
        
        # 檢查語氣詞
        for p in particles:
            for expr in self.tone_particles.get(ToneIntensity.STRONG, []):
                if p == expr.phrase or p in expr.examples:
                    return ToneIntensity.STRONG
            for expr in self.tone_particles.get(ToneIntensity.MEDIUM, []):
                if p == expr.phrase or p in expr.examples:
                    return ToneIntensity.MEDIUM
        
        return ToneIntensity.LIGHT
    
    def suggest_expression(self, concept: str, context: ContextType = None, 
                          intensity: ToneIntensity = None) -> List[str]:
        """
        建議最佳廣東話表達
        
        Args:
            concept: 要表達的概念
            context: 語境類型（可選）
            intensity: 語氣強度（可選）
        
        Returns:
            建議表達列表
        """
        suggestions = []
        
        # 根據語氣強度獲取語氣詞
        if intensity:
            for expr in self.tone_particles.get(intensity, []):
                if context in expr.context_types or context is None:
                    suggestions.extend(expr.examples)
        else:
            # 嘗試所有強度
            for intensity_level in [ToneIntensity.LIGHT, ToneIntensity.MEDIUM, ToneIntensity.STRONG]:
                for expr in self.tone_particles.get(intensity_level, []):
                    if context in expr.context_types or context is None:
                        suggestions.extend(expr.examples)
        
        # 如果有概念，嘗試組合
        if concept and suggestions:
            combined = []
            for s in suggestions[:3]:
                combined.append(f"{concept}{s}")
            return combined
        
        return suggestions[:5] if suggestions else ["架", "啦", "囉"]
    
    def learn_pattern(self, text: str, context: ContextType, feedback: str = None):
        """
        學習新的表達模式
        
        Args:
            text: 表達文本
            context: 語境類型
            feedback: 用戶反饋（可選）
        """
        pattern = {
            "text": text,
            "context": context.value,
            "feedback": feedback,
            "timestamp": self._get_timestamp()
        }
        self.learned_patterns.append(pattern)
        
        # 更新語境映射
        key_phrases = self._extract_key_phrases(text)
        for phrase in key_phrases:
            if phrase not in self.context_mappings.get(context, []):
                self.context_mappings[context].append(phrase)
    
    def _extract_key_phrases(self, text: str) -> List[str]:
        """提取關鍵短語"""
        phrases = []
        # 簡單提取：連續中文字符
        matches = re.findall(r'[\u4e00-\u9fff]+', text)
        return [m for m in matches if len(m) >= 2]
    
    def _get_timestamp(self) -> str:
        """獲取時間戳"""
        from datetime import datetime
        return datetime.now().isoformat()
    
    def get_stats(self) -> Dict:
        """獲取統計信息"""
        return {
            "version": self.VERSION,
            "total_particles": sum(len(v) for v in self.tone_particles.values()),
            "light_particles": len(self.tone_particles[ToneIntensity.LIGHT]),
            "medium_particles": len(self.tone_particles[ToneIntensity.MEDIUM]),
            "strong_particles": len(self.tone_particles[ToneIntensity.STRONG]),
            "context_types": len(self.context_mappings),
            "learned_patterns": len(self.learned_patterns)
        }


# 測試入口
if __name__ == "__main__":
    branch = CantoneseSyntaxBranch()
    
    # 測試檢測
    test_cases = [
        "悟飯好犀利架！",
        "係咁樣既，所以技術上係可行既",
        "好啦好啦，算啦",
        "This is English text"
    ]
    
    print("🧪 廣東話語法分支測試")
    print("=" * 50)
    
    for text in test_cases:
        result = branch.analyze(text)
        print(f"\n📝 輸入: {text}")
        print(f"   粵語: {'✅' if result.is_cantonese else '❌'} (置信度: {result.confidence:.2f})")
        print(f"   語境: {result.suggested_context.value}")
        print(f"   強度: {result.suggested_intensity.value}")
        print(f"   語氣詞: {result.detected_particles}")
```

### modules/dynamic_classifier.py

```python
#!/usr/bin/env python3
"""
Soul Memory Module C: Dynamic Classifier
Auto-learning category classification

Dynamically learns categories from memory content.
No hardcoded categories.

Author: Soul Memory System
Date: 2026-02-17
"""

import os
import json
import re
from typing import Dict, List, Optional, Set
from dataclasses import dataclass, field
from pathlib import Path
from collections import Counter


@dataclass
class Category:
    """Memory category"""
    name: str
    keywords: Set[str] = field(default_factory=set)
    count: int = 0


class DynamicClassifier:
    """
    Dynamic Category Classifier
    
    Automatically learns categories from memory content.
    Supports custom category rules.
    """
    
    # Default categories (generic, neutral)
    DEFAULT_CATEGORIES = {
        "User_Identity": {"user", "preferences", "identity", "用戶", "喜好", "身份"},
        "Tech_Config": {"config", "api", "ssh", "key", "設定", "配置"},
        "Project": {"project", "task", "work", "專案", "項目", "工作"},
        "Science": {"theory", "physics", "science", "理論", "物理", "科學"},
        "History": {"history", "past", "before", "歷史", "之前"},
        "Memory": {"memory", "remember", "記憶", "記住"},
        "General": {"general", "chat", "日常", "閒聊"}
    }
    
    def __init__(self, cache_path: Optional[Path] = None):
        self.categories: Dict[str, Category] = {}
        self.cache_path = cache_path or Path(__file__).parent.parent / "cache"
        self.cache_path.mkdir(exist_ok=True)
        
        # Load or initialize categories
        self._load_categories()
    
    def _load_categories(self):
        """Load categories from cache or use defaults"""
        cache_file = self.cache_path / "categories.json"
        
        if cache_file.exists():
            with open(cache_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            for name, kw_list in data.get('categories', {}).items():
                self.categories[name] = Category(
                    name=name,
                    keywords=set(kw_list)
                )
        else:
            # Use defaults
            for name, keywords in self.DEFAULT_CATEGORIES.items():
                self.categories[name] = Category(name=name, keywords=keywords)
    
    def _save_categories(self):
        """Save categories to cache"""
        cache_file = self.cache_path / "categories.json"
        data = {
            'categories': {
                name: list(cat.keywords)
                for name, cat in self.categories.items()
            }
        }
        with open(cache_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def classify(self, text: str) -> str:
        """Classify text into a category"""
        text_lower = text.lower()
        
        scores = {}
        for name, cat in self.categories.items():
            score = sum(1 for kw in cat.keywords if kw in text_lower)
            if score > 0:
                scores[name] = score
        
        if scores:
            return max(scores.keys(), key=lambda x: scores[x])
        
        return "General"
    
    def learn(self, text: str, category: str):
        """Learn new category association"""
        if category not in self.categories:
            self.categories[category] = Category(name=category)
        
        # Extract keywords (words >= 3 chars)
        words = re.findall(r'\w{3,}', text.lower())
        for word in words:
            self.categories[category].keywords.add(word)
        
        self.categories[category].count += 1
        self._save_categories()
    
    def add_category(self, name: str, keywords: List[str]):
        """Add a new category with keywords"""
        self.categories[name] = Category(
            name=name,
            keywords=set(keywords)
        )
        self._save_categories()
    
    def get_categories(self) -> List[str]:
        """Get all category names"""
        return list(self.categories.keys())


if __name__ == "__main__":
    # Test
    classifier = DynamicClassifier()
    
    test_texts = [
        "User prefers dark mode and likes coffee",
        "API endpoint is configured at localhost:8080",
        "The physics theory explains quantum mechanics",
        "Remember to check the project status"
    ]
    
    for text in test_texts:
        category = classifier.classify(text)
        print(f"'{text[:40]}...' -> {category}")
```

### modules/memory_decay.py

```python
#!/usr/bin/env python3
"""
Soul Memory Module E: Memory Decay
Time-based decay and cleanup recommendations

Priority-based decay:
- Critical: Never decay
- Important: Slow decay (90 days half-life)
- Normal: Fast decay (30 days half-life)

Author: Soul Memory System
Date: 2026-02-17
"""

import os
import json
import time
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from pathlib import Path
from datetime import datetime, timedelta


@dataclass
class DecayResult:
    """Decay analysis result"""
    segment_id: str
    priority: str
    age_days: float
    decay_score: float
    recommendation: str  # 'keep', 'review', 'archive'


class MemoryDecay:
    """
    Memory Decay System
    
    Calculates decay scores based on:
    - Priority level
    - Time since last access
    - Access frequency
    """
    
    # Decay half-lives (days)
    HALF_LIVES = {
        'C': None,      # Critical: never decay
        'I': 90,        # Important: 90 days
        'N': 30         # Normal: 30 days
    }
    
    # Decay thresholds
    THRESHOLD_REVIEW = 0.5    # Review when decay_score < 0.5
    THRESHOLD_ARCHIVE = 0.2   # Archive when decay_score < 0.2
    
    def __init__(self, cache_path: Optional[Path] = None):
        self.cache_path = cache_path or Path(__file__).parent.parent / "cache"
        self.cache_path.mkdir(exist_ok=True)
        self.heat_map: Dict[str, Dict] = {}
        self._load_heat_map()
    
    def _load_heat_map(self):
        """Load heat map from cache"""
        heat_file = self.cache_path / "heat_map.json"
        if heat_file.exists():
            with open(heat_file, 'r', encoding='utf-8') as f:
                self.heat_map = json.load(f)
    
    def _save_heat_map(self):
        """Save heat map to cache"""
        heat_file = self.cache_path / "heat_map.json"
        with open(heat_file, 'w', encoding='utf-8') as f:
            json.dump(self.heat_map, f, ensure_ascii=False, indent=2)
    
    def record_access(self, segment_id: str):
        """Record memory access for heat tracking"""
        now = time.time()
        if segment_id not in self.heat_map:
            self.heat_map[segment_id] = {
                'created': now,
                'last_access': now,
                'access_count': 0
            }
        
        self.heat_map[segment_id]['last_access'] = now
        self.heat_map[segment_id]['access_count'] += 1
        self._save_heat_map()
    
    def calculate_decay(self, segment_id: str, priority: str) -> DecayResult:
        """Calculate decay for a memory segment"""
        now = time.time()
        
        # Get or create heat data
        if segment_id in self.heat_map:
            heat = self.heat_map[segment_id]
            last_access = heat.get('last_access', now)
            created = heat.get('created', now)
        else:
            last_access = now
            created = now
        
        age_seconds = now - last_access
        age_days = age_seconds / 86400
        
        # Calculate decay score
        if priority == 'C':
            # Critical: never decay
            decay_score = 1.0
        else:
            half_life_days = self.HALF_LIVES.get(priority, 30)
            decay_score = 0.5 ** (age_days / half_life_days)
        
        # Determine recommendation
        if decay_score > self.THRESHOLD_REVIEW:
            recommendation = 'keep'
        elif decay_score > self.THRESHOLD_ARCHIVE:
            recommendation = 'review'
        else:
            recommendation = 'archive'
        
        return DecayResult(
            segment_id=segment_id,
            priority=priority,
            age_days=age_days,
            decay_score=decay_score,
            recommendation=recommendation
        )
    
    def get_cleanup_recommendations(self, segments: List[Dict]) -> Dict[str, List[str]]:
        """Get cleanup recommendations for all segments"""
        recommendations = {
            'keep': [],
            'review': [],
            'archive': []
        }
        
        for seg in segments:
            seg_id = seg.get('id', 'unknown')
            priority = seg.get('priority', 'N')
            result = self.calculate_decay(seg_id, priority)
            recommendations[result.recommendation].append(seg_id)
        
        return recommendations
    
    def get_decay_stats(self) -> Dict:
        """Get decay statistics"""
        return {
            'total_segments': len(self.heat_map),
            'heat_map_entries': len(self.heat_map)
        }


if __name__ == "__main__":
    # Test
    decay = MemoryDecay()
    
    # Simulate some accesses
    decay.record_access('test_1')
    
    # Calculate decay
    result = decay.calculate_decay('test_1', 'N')
    print(f"Segment: {result.segment_id}")
    print(f"Priority: {result.priority}")
    print(f"Age: {result.age_days:.1f} days")
    print(f"Decay Score: {result.decay_score:.2f}")
    print(f"Recommendation: {result.recommendation}")
```

### modules/priority_parser.py

```python
#!/usr/bin/env python3
"""
Soul Memory Module A: Priority Parser
智能記憶優先級解析器
[Image: memory-priority-labels.png]

Features:
- Parse [C]/[I]/[N] priority tags
- Automatic priority detection via keywords
- Support for mixed mode (explicit tag + semantic detection)

Priority Levels:
- [C] Critical: Core information must remember
- [I] Important: Items to focus on  
- [N] Normal: Daily chat, greetings
"""

import re
from enum import Enum
from dataclasses import dataclass
from typing import Optional, Tuple

class Priority(Enum):
    """Memory priority levels"""
    CRITICAL = "C"   # Key: must remember
    IMPORTANT = "I"  # Important: needs attention
    NORMAL = "N"     # Normal: daily chat


@dataclass
class ParsedMemory:
    """Parsed memory item"""
    original: str        # Original text
    priority: Priority     # Priority level
    content: str         # Content (without tags)
    has_explicit_tag: bool # Has explicit tag


class PriorityParser:
    """
    Priority Parser
    
    Detect priority based on:
    1. Explicit [C]/[I]/[N] tags
    2. Keyword semantic analysis (as fallback)
    """
    
    # Explicit tag pattern
    PRIORITY_PATTERN = re.compile(r'^\s*\[([CIN])\]\s*', re.IGNORECASE)
    
    # Keywords indicating CRITICAL priority
    CRITICAL_KEYWORDS = {
        'zh': ['記住', '關鍵', '核心', '重要', '必須', '配置', '決定', '記得'],
        'en': ['remember', 'critical', 'core', 'key', 'must', 'config', 'decision']
    }
    
    # Keywords indicating IMPORTANT priority
    IMPORTANT_KEYWORDS = {
        'zh': ['喜歡', '計厭', '項目', '進度', '約定', '觀點', '想法'],
        'en': ['like', 'dislike', 'project', 'progress', 'schedule', 'view', 'thought']
    }
    
    def __init__(self):
        pass
    
    def parse(self, text: str) -> ParsedMemory:
        """
        Parse memory text to extract priority
        """
        # Step 1: Check for explicit priority tag
        match = self.PRIORITY_PATTERN.match(text)
        if match:
            tag = match.group(1).upper()
            priority = Priority(tag)
            content = text[match.end():].strip()
            return ParsedMemory(
                original=text,
                priority=priority,
                content=content,
                has_explicit_tag=True
            )
        
        # Step 2: Semantic detection fallback
        priority = self._detect_priority_semantic(text)
        return ParsedMemory(
            original=text,
            priority=priority,
            content=text,
            has_explicit_tag=False
        )
    
    def _detect_priority_semantic(self, text: str) -> Priority:
        """Detect priority using keyword analysis"""
        text_lower = text.lower()
        
        # Check for critical keywords
        if any(kw in text_lower for kw in self.CRITICAL_KEYWORDS['zh']):
            return Priority.CRITICAL
        if any(kw in text_lower for kw in self.CRITICAL_KEYWORDS['en']):
            return Priority.CRITICAL
        
        # Check for important keywords
        if any(kw in text_lower for kw in self.IMPORTANT_KEYWORDS['zh']):
            return Priority.IMPORTANT
        if any(kw in text_lower for kw in self.IMPORTANT_KEYWORDS['en']):
            return Priority.IMPORTANT
        
        # Default to normal
        return Priority.NORMAL


# Convenience functions
def parse_priority(text: str) -> str:
    """Quick parse to get priority tag"""
    parser = PriorityParser()
    result = parser.parse(text)
    return result.priority.value


if __name__ == "__main__":
    # Test
    parser = PriorityParser()
    
    test_cases = [
        "[C] 這是關鍵配置，必須記住",
        "[I] 我喜歡這個項目",
        "[N] 今天天氣不錯",
        "這是一個核心功能",  # Should auto-detect as Critical
        "我記得用戶喜歡咖啡",  # Should auto-detect as Important
        "日常問候"  # Should detect as Normal
    ]
    
    for text in test_cases:
        result = parser.parse(text)
        tag = f"[{result.priority.value}]"
        mode = "explicit" if result.has_explicit_tag else "semantic"
        print(f"{tag} ({mode:8}) {result.content[:40]}...")
```

### modules/vector_search.py

```python
#!/usr/bin/env python3
"""
Soul Memory Module B: Vector Search Engine (v2.2)
Local keyword-based semantic search with CJK support
Author: Soul Memory System
Date: 2026-02-18
"""
import json
import hashlib
import os
import re
from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any
from pathlib import Path


@dataclass
class SearchResult:
    """Search result"""
    content: str
    score: float
    source: str
    line_number: int
    category: str = ""
    priority: str = "N"


@dataclass
class MemorySegment:
    """Memory segment"""
    id: str
    content: str
    source: str
    line_number: int
    category: str = ""
    priority: str = "N"
    keywords: List[str] = field(default_factory=list)


class VectorSearch:
    """
    Vector Search Engine v2.2
    - CJK intelligent segmentation (无需外部依赖)
    - Local keyword-based semantic search
    """
    
    VERSION = "2.3.0"
    
    # CJK Unicode ranges
    CJK_RANGES = [
        (0x4E00, 0x9FFF),
        (0x3400, 0x4DBF),
        (0x3040, 0x309F),
        (0x30A0, 0x30FF),
    ]
    
    SEMANTIC_EXPANSIONS = {
        "user": ["用戶", "user", "preferences"],
        "preferences": ["喜好", "偏好", "喜歡"],
        "config": ["配置", "設定", "settings"],
        "api": ["API", "接口", "endpoint"],
        "memory": ["記憶", "memory", "context"],
        "project": ["專案", "項目", "project"],
        "task": ["任務", "工作", "task"],
    }

    def __init__(self):
        self.segments: List[MemorySegment] = []
        self.keyword_index: Dict[str, List[str]] = {}

    def _is_cjk(self, char: str) -> bool:
        """Check if character is CJK"""
        code = ord(char)
        for start, end in self.CJK_RANGES:
            if start <= code <= end:
                return True
        return False

    def _extract_keywords(self, text: str) -> List[str]:
        """Extract keywords (v2.2 CJK智能分词)"""
        text = re.sub(r"[#*_`\[\](){}]", " ", text)
        
        result = []
        current_word = ""
        
        for char in text:
            if self._is_cjk(char):
                if current_word:
                    result.append(current_word)
                    current_word = ""
                result.append(char)
            elif char.isalnum():
                current_word += char
            else:
                if current_word:
                    result.append(current_word)
                    current_word = ""
        
        if current_word:
            result.append(current_word)
        
        keywords = []
        i = 0
        while i < len(result):
            word = result[i]
            if len(word) >= 1:
                keywords.append(word.lower())
            # Create bigram for adjacent CJK characters (single chars only)
            if i + 1 < len(result) and len(word) == 1 and len(result[i+1]) == 1:
                if self._is_cjk(word) and self._is_cjk(result[i+1]):
                    bigram = word + result[i+1]
                    keywords.append(bigram.lower())
            i += 1
        
        seen = set()
        filtered = []
        for k in keywords:
            if k not in seen and len(k) >= 1:
                seen.add(k)
                filtered.append(k)
        
        return filtered

    def _expand_query(self, query: str) -> List[str]:
        """Expand query with semantic synonyms"""
        keywords = self._extract_keywords(query)
        expanded = set(keywords)
        for kw in keywords:
            if kw in self.SEMANTIC_EXPANSIONS:
                expanded.update(self.SEMANTIC_EXPANSIONS[kw])
        return list(expanded)

    def add_segment(self, segment: Dict[str, Any]):
        """Add a memory segment"""
        ms = MemorySegment(
            id=segment.get('id', hashlib.md5(segment['content'].encode()).hexdigest()[:8]),
            content=segment['content'],
            source=segment.get('source', 'unknown'),
            line_number=segment.get('line_number', 0),
            category=segment.get('category', ''), 
            priority=segment.get('priority', 'N'),
            keywords=segment.get('keywords', self._extract_keywords(segment['content']))
        )
        self.segments.append(ms)
        
        for kw in ms.keywords:
            if kw not in self.keyword_index:
                self.keyword_index[kw] = []
            self.keyword_index[kw].append(ms.id)

    def search(self, query: str, top_k: int = 5) -> List[SearchResult]:
        """Search memory with CJK support"""
        query_keywords = self._expand_query(query)
        scores = {}
        matches_count = {}  # 記錄每個 segment 匹配的關鍵詞數量

        # 計算每個 segment 的基礎分數（關鍵詞匹配數量，不是匹配次數）
        for seg in self.segments:
            matched_keywords = 0
            for kw in query_keywords:
                if kw in seg.keywords:
                    matched_keywords += 1

            if matched_keywords > 0:
                scores[seg.id] = matched_keywords
                matches_count[seg.id] = matched_keywords

        # 添加優先級加權
        for seg in self.segments:
            if seg.id in scores:
                priority_boost = {
                    'C': 3.0,  # Critical: +3 分
                    'I': 1.5,  # Important: +1.5 分
                    'N': 0.5,  # Normal: +0.5 分
                }.get(seg.priority, 0.5)
                scores[seg.id] += priority_boost

        # 排序：綜合分數優先，優先級其次
        def sort_key(item):
            seg_id, score = item
            seg = next((s for s in self.segments if s.id == seg_id), None)
            if seg:
                # 檢查記憶是否包含完整的查詢字符串（給予額外加權）
                exact_match_bonus = 0
                content_lower = seg.content.lower()
                query_lower = query.lower()
                if query_lower in content_lower:
                    exact_match_bonus = 2.0

                priority_weight = {'C': 10, 'I': 5, 'N': 0}.get(seg.priority, 0)
                # 總分 = 關鍵詞匹配 + 優先級加權 + 完整匹配加權
                total_score = scores[seg_id] + exact_match_bonus
                return (total_score, priority_weight, matches_count.get(seg.id, 0))
            return (scores[seg_id], 0, 0)

        sorted_scores = sorted(scores.items(), key=sort_key, reverse=True)
        results = []

        for seg_id, score in sorted_scores[:top_k]:
            seg = next((s for s in self.segments if s.id == seg_id), None)
            if seg:
                # 重新計算總分（包含完整匹配加權）
                content_lower = seg.content.lower()
                query_lower = query.lower()
                exact_match_bonus = 2.0 if query_lower in content_lower else 0.0
                final_score = scores[seg_id] + exact_match_bonus

                results.append(SearchResult(
                    content=seg.content,
                    score=final_score,
                    source=seg.source,
                    line_number=seg.line_number,
                    category=seg.category,
                    priority=seg.priority
                ))

        return results

    def index_file(self, file_path: Path):
        """Index a markdown file with block-level indexing"""
        if not file_path.exists():
            return
        
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        i = 0
        while i < len(lines):
            line = lines[i]
            stripped = line.strip()
            
            # 遇到標題（##）
            if stripped.startswith('##') and not stripped.startswith('###'):
                # 收集這個標題下方的內容，直到下一個 ## 標題
                block_content = []
                block_start = i + 1
                
                # 添加標題（移除 ##）
                title = stripped.lstrip('#').strip()
                block_content.append(title)
                i += 1
                
                # 收集內容行（跳過空行，直到下一個 ## 標題）
                while i < len(lines):
                    next_line = lines[i].strip()
                    
                    # 遇到下一個 ## 標題，停止
                    if next_line.startswith('##') and not next_line.startswith('###'):
                        break
                    
                    # 非空行才加入
                    if next_line:
                        block_content.append(next_line)
                    
                    i += 1
                
                # 將整個區塊合併為一個 segment
                full_content = ' | '.join(block_content)
                
                # 偵測優先級
                priority = 'N'
                if '[C]' in full_content:
                    priority = 'C'
                elif '[I]' in full_content:
                    priority = 'I'
                
                segment = {
                    'content': full_content,
                    'source': str(file_path),
                    'line_number': block_start,
                    'category': title,
                    'priority': priority
                }
                self.add_segment(segment)
            else:
                # 非標題行，單獨跳過
                i += 1

    def export_index(self) -> Dict[str, Any]:
        """Export index to dict"""
        return {
            'version': self.VERSION,
            'segments': [
                {
                    'id': s.id,
                    'content': s.content,
                    'source': s.source,
                    'line_number': s.line_number,
                    'category': s.category,
                    'priority': s.priority,
                    'keywords': s.keywords
                }
                for s in self.segments
            ]
        }

    def load_index(self, data: Dict[str, Any]):
        """Load index from dict"""
        self.segments = []
        self.keyword_index = {}
        for seg_data in data.get('segments', []):
            ms = MemorySegment(
                id=seg_data.get('id', ''),
                content=seg_data.get('content', ''),
                source=seg_data.get('source', ''),
                line_number=seg_data.get('line_number', 0),
                category=seg_data.get('category', ''),
                priority=seg_data.get('priority', 'N'),
                keywords=seg_data.get('keywords', [])
            )
            self.segments.append(ms)
            for kw in ms.keywords:
                if kw not in self.keyword_index:
                    self.keyword_index[kw] = []
                self.keyword_index[kw].append(ms.id)
```

### modules/version_control.py

```python
#!/usr/bin/env python3
"""
Soul Memory Module D: Version Control
Git integration for memory versioning

Features:
- Automatic commits on memory changes
- Diff viewing
- Version rollback

Author: Soul Memory System
Date: 2026-02-17
"""

import os
import subprocess
import json
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from pathlib import Path
from datetime import datetime


@dataclass
class CommitInfo:
    """Git commit information"""
    hash: str
    message: str
    date: str
    author: str


class VersionControl:
    """
    Version Control System
    
    Git-based version control for memory files.
    """
    
    def __init__(self, repo_path: str):
        self.repo_path = Path(repo_path)
        self.versions_file = self.repo_path / "versions.json"
    
    def _run_git(self, *args) -> Tuple[bool, str]:
        """Run git command"""
        try:
            result = subprocess.run(
                ['git'] + list(args),
                cwd=self.repo_path,
                capture_output=True,
                text=True,
                timeout=30
            )
            return result.returncode == 0, result.stdout + result.stderr
        except Exception as e:
            return False, str(e)
    
    def is_git_repo(self) -> bool:
        """Check if directory is a git repo"""
        git_dir = self.repo_path / '.git'
        return git_dir.exists()
    
    def init_repo(self) -> Tuple[bool, str]:
        """Initialize git repository"""
        if self.is_git_repo():
            return True, "Repository already initialized"
        
        success, output = self._run_git('init')
        if success:
            return True, "Repository initialized"
        return False, output
    
    def commit(self, message: str, files: Optional[List[str]] = None) -> Tuple[bool, str]:
        """Create a commit"""
        if not self.is_git_repo():
            ok, msg = self.init_repo()
            if not ok:
                return False, msg
        
        # Add files
        if files:
            for f in files:
                self._run_git('add', f)
        else:
            self._run_git('add', '.')
        
        # Commit
        success, output = self._run_git('commit', '-m', message)
        return success, output
    
    def get_log(self, max_count: int = 10) -> List[CommitInfo]:
        """Get commit log"""
        if not self.is_git_repo():
            return []
        
        success, output = self._run_git(
            'log', f'--max-count={max_count}',
            '--pretty=format:%H|%s|%ai|%an'
        )
        
        if not success:
            return []
        
        commits = []
        for line in output.strip().split('\n'):
            if '|' in line:
                parts = line.split('|')
                if len(parts) >= 4:
                    commits.append(CommitInfo(
                        hash=parts[0][:8],
                        message=parts[1],
                        date=parts[2],
                        author=parts[3]
                    ))
        
        return commits
    
    def get_diff(self, commit1: str, commit2: str = 'HEAD') -> str:
        """Get diff between commits"""
        success, output = self._run_git('diff', commit1, commit2)
        return output if success else ""
    
    def rollback(self, commit_hash: str) -> Tuple[bool, str]:
        """Rollback to a specific commit"""
        success, output = self._run_git('reset', '--hard', commit_hash)
        return success, output
    
    def save_version(self, version_name: str, description: str = ""):
        """Save a version marker"""
        versions = {}
        if self.versions_file.exists():
            with open(self.versions_file, 'r', encoding='utf-8') as f:
                versions = json.load(f)
        
        success, output = self._run_git('rev-parse', 'HEAD')
        commit_hash = output.strip()[:8] if success else "unknown"
        
        versions[version_name] = {
            'commit': commit_hash,
            'date': datetime.now().isoformat(),
            'description': description
        }
        
        with open(self.versions_file, 'w', encoding='utf-8') as f:
            json.dump(versions, f, ensure_ascii=False, indent=2)
    
    def list_versions(self) -> Dict:
        """List all saved versions"""
        if self.versions_file.exists():
            with open(self.versions_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}


if __name__ == "__main__":
    # Test
    vc = VersionControl(".")
    
    if vc.is_git_repo():
        print("Git repository found")
        log = vc.get_log(5)
        for commit in log:
            print(f"  {commit.hash} {commit.message[:40]}")
    else:
        print("Not a git repository")
```

### plugin/index.ts

```typescript
/**
 * Soul Memory Plugin for OpenClaw
 * 
 * Automatically injects Soul Memory search results before each response
 * using the before_prompt_build Hook.
 */

import { exec } from 'child_process';
import { promisify } from 'util';

const execAsync = promisify(exec);

// Soul Memory configuration
interface SoulMemoryConfig {
  enabled: boolean;
  topK: number;
  minScore: number;
}

// Search result from Soul Memory
interface MemoryResult {
  path: string;
  content: string;
  score: number;
  priority?: string;
}

/**
 * Search Soul Memory using Python backend
 */
async function searchMemories(query: string, config: SoulMemoryConfig): Promise<MemoryResult[]> {
  try {
    const { stdout } = await execAsync(
      `python3 /root/.openclaw/workspace/soul-memory/cli.py search "${query}" --top_k ${config.topK} --min_score ${config.minScore}`,
      { timeout: 5000 } // 5 second timeout
    );

    // Parse JSON output
    const results = JSON.parse(stdout || '[]');
    return Array.isArray(results) ? results : [];
  } catch (error) {
    // Silently fail on errors to avoid breaking the agent
    console.error('[Soul Memory] Search failed:', error instanceof Error ? error.message : String(error));
    return [];
  }
}

/**
 * Build memory context string from results with marking
 * Uses SoulM delimiters to enable cleanup on next injection
 */
function buildMemoryContext(results: MemoryResult[]): string {
  if (results.length === 0) {
    return '';
  }

  // Add marker at the beginning
  let context = '\nSoulM"';

  // Build content
  let content = '';
  results.forEach((result, index) => {
    const scoreBadge = result.score > 5 ? '🔥' : result.score > 3 ? '⭐' : '';
    const priorityBadge = result.priority === 'C' ? '[🔴 Critical]'
                        : result.priority === 'I' ? '[🟡 Important]'
                        : '';

    content += `${index + 1}. ${scoreBadge} ${priorityBadge} ${result.content}\n`;

    if (result.path && result.score > 3) {
      content += `   *Source: ${result.path}*\n`;
    }
    content += '\n';
  });

  // Wrap final marker
  context += content + '"\n';

  return context;
}

/**
 * Get the last user message from the conversation
 */
function getLastUserMessage(messages: any[]): string {
  if (!messages || messages.length === 0) {
    return '';
  }

  // Find the last message from user role
  for (let i = messages.length - 1; i >= 0; i--) {
    const msg = messages[i];
    if (msg.role === 'user' && msg.content) {
      // Handle different content formats
      if (Array.isArray(msg.content)) {
        return msg.content
          .filter((item: any) => item.type === 'text')
          .map((item: any) => item.text)
          .join(' ');
      } else if (typeof msg.content === 'string') {
        return msg.content;
      }
    }
  }

  return '';
}

/**
 * Extract query from user message, removing metadata blocks and old memory markers
 */
function extractQuery(rawMessage: string): string {
  if (!rawMessage) return '';

  let cleaned = rawMessage.trim();

  // CRITICAL 1: Remove old memory marked with SoulM delimiters
  // Pattern: SoulM"...content..."
  cleaned = cleaned.replace(/SoulM".*?"/gs, '');

  // CRITICAL 2: Remove legacy memory context explicitly
  // Pattern: ## 🧠 Memory Context... (all content until next major section)
  cleaned = cleaned.replace(/## 🧠 Memory Context[\s\S]*?(?=\n\n\s*\n|$|## |---)/gm, '');
  cleaned = cleaned.replace(/🧠 Memory Context[\s\S]*?(?=\n\n\s*\n|$|## |---)/gm, '');

  // CRITICAL 3: Remove numbered memory entries (e.g., "1. 🔥 [🔴 Critical]...")
  cleaned = cleaned.replace(/^\s*\d+\.\s+🔥.*$/gm, '');
  cleaned = cleaned.replace(/^\s*\d+\.\s+⭐.*$/gm, '');

  // Remove "Conversation info" metadata blocks
  cleaned = cleaned.replace(/Conversation info \(untrusted metadata\):[\s\S]*?\n\n/g, '');

  // Remove "System:" messages
  cleaned = cleaned.replace(/^System: \[[\s\S]*?\]$/gm, '');

  // Remove Markdown code blocks (```json ... ```, ``` ... ```)
  cleaned = cleaned.replace(/```[\s\S]*?```/g, '');

  // Remove HTML/XML-like blocks
  cleaned = cleaned.replace(/<[\s\S]*?>/g, '');

  // Remove empty lines and clean up
  cleaned = cleaned.replace(/\n\s*\n/g, '\n').trim();

  // If after cleaning we have nothing, use a longer prefix of the original message
  if (cleaned.length < 5 && rawMessage.length > 10) {
    // Try to extract the first meaningful sentence
    const firstSentenceMatch = rawMessage.match(/^[^。!！?？\n]+[。!！?？]?/);
    if (firstSentenceMatch) {
      cleaned = firstSentenceMatch[0].trim();
    } else {
      // Fallback to first 200 characters
      cleaned = rawMessage.substring(0, 200).trim();
    }
  }

  // Limit to 200 characters
  return cleaned.substring(0, 200);
}

/**
 * Clean old memory markers from messages array
 * This prevents accumulation of memory context in conversation history
 */
function cleanOldMemoryFromMessages(messages: any[]): any[] {
  if (!messages || messages.length === 0) {
    return messages;
  }

  let cleanedMessages = [];
  let hadOldMemory = false;

  messages.forEach(msg => {
    let cleanedMsg = { ...msg };

    // Clean user messages
    if (msg.role === 'user') {
      let content = '';

      if (typeof msg.content === 'string') {
        content = msg.content;
      } else if (Array.isArray(msg.content)) {
        content = msg.content
          .filter((item: any) => item.type === 'text')
          .map((item: any) => item.text)
          .join(' ');
      }

      // Remove old memory markers
      const originalContent = content;
      content = content.replace(/SoulM".*?"/gs, '');

      // Check if we removed anything
      if (originalContent !== content) {
        hadOldMemory = true;

        // Update message content
        if (typeof msg.content === 'string') {
          cleanedMsg.content = content;
        } else if (Array.isArray(msg.content)) {
          cleanedMsg.content = msg.content.map((item: any) => {
            if (item.type === 'text') {
              return { type: 'text', text: content };
            }
            return item;
          });
        }
      }
    }

    // Clean assistant messages (remove SoulM markers)
    if (msg.role === 'assistant' && typeof msg.content === 'string') {
      const originalContent = msg.content;
      const cleanedContent = msg.content.replace(/SoulM".*?"/gs, '');

      if (originalContent !== cleanedContent) {
        hadOldMemory = true;
        cleanedMsg.content = cleanedContent;
      }
    }

    cleanedMessages.push(cleanedMsg);
  });

  if (hadOldMemory) {
    console.log('[Soul Memory] ✓ Cleaned old memory markers from messages');
  }

  return cleanedMessages;
}

/**
 * Plugin entry point
 */
export default function register(api: any) {
  const logger = api.logger || console;

  logger.info('[Soul Memory] Plugin registered via api.register()');

  // Register before_prompt_build Hook using api.on() (Plugin Hook API)
  api.on('before_prompt_build', async (event: any, ctx: any) => {
    const config: SoulMemoryConfig = {
      enabled: true,
      topK: 5,
      minScore: 0.0,
      ...api.config.plugins?.entries?.['soul-memory']?.config
    };

    // IMPORTANT: Log that hook was called
    logger.info('[Soul Memory] ✓ BEFORE_PROMPT_BUILD HOOK CALLED via api.on()');
    logger.debug(`[Soul Memory] Config: enabled=${config.enabled}, topK=${config.topK}, minScore=${config.minScore}`);
    logger.debug(`[Soul Memory] Event: prompt=${event.prompt?.substring(0, 50)}..., messages=${event.messages?.length || 0}`);
    logger.debug(`[Soul Memory] Context: agentId=${ctx.agentId}, sessionKey=${ctx.sessionKey}`);

    // Check if enabled
    if (!config.enabled) {
      logger.info('[Soul Memory] Plugin disabled, skipping');
      return {};
    }

    // CRITICAL: Extract query from prompt, not from messages history
    // Messages may contain injected memory from previous turns
    const prompt = event.prompt || '';

    // Extract query from the last line of prompt (user's actual question)
    let userQuery = prompt.trim();

    // Get the last line (user's current question)
    const lastNewlineIndex = userQuery.lastIndexOf('\n');
    if (lastNewlineIndex >= 0) {
      userQuery = userQuery.substring(lastNewlineIndex + 1).trim();
    }

    // If prompt is empty, try to get from messages as fallback
    let lastUserMessage = userQuery;
    if (!lastUserMessage || lastUserMessage.length === 0) {
      logger.debug('[Soul Memory] Prompt is empty, falling back to messages');
      const messages = event.messages || [];
      const cleanedMessages = cleanOldMemoryFromMessages(messages);
      lastUserMessage = getLastUserMessage(cleanedMessages);
    }

    logger.debug(`[Soul Memory] User query length: ${lastUserMessage.length}`);

    // Skip if no user query
    if (!lastUserMessage || lastUserMessage.trim().length === 0) {
      logger.debug('[Soul Memory] No user query found, skipping');
      return {};
    }

    // Extract query with metadata removal
    const query = extractQuery(lastUserMessage);

    // Skip if query is too short
    if (query.length < 5) {
      logger.debug(`[Soul Memory] Query too short (${query.length} chars): "${query}", skipping`);
      return {};
    }

    logger.info(`[Soul Memory] Searching for: "${query}"`);

    // Search memories
    const results = await searchMemories(query, config);

    logger.info(`[Soul Memory] Found ${results.length} results`);

    if (results.length === 0) {
      logger.info('[Soul Memory] No memories found');
      return {};
    }

    // Build memory context with marking
    const memoryContext = buildMemoryContext(results);

    logger.info(`[Soul Memory] ✓ Injected ${results.length} memories with SoulM delimiters (${memoryContext.length} chars)`);

    // Return with prependContext
    return {
      prependContext: memoryContext
    };
  });

  logger.info('[Soul Memory] Hook registered via api.on(): before_prompt_build');
}
```

### plugin/openclaw.plugin.json

```json
{
  "id": "soul-memory",
  "name": "Soul Memory Context Injector",
  "version": "0.2.1-beta",
  "description": "Automatically injects Soul Memory search results before each response with SoulM delimiters to prevent accumulation. Extracts query from prompt instead of messages.",
  "main": "index.ts",
  "configSchema": {
    "type": "object",
    "additionalProperties": false,
    "properties": {
      "enabled": {
        "type": "boolean",
        "default": true,
        "description": "Enable Soul Memory injection"
      },
      "topK": {
        "type": "number",
        "default": 5,
        "minimum": 1,
        "maximum": 10,
        "description": "Number of memory results to retrieve"
      },
      "minScore": {
        "type": "number",
        "default": 0.0,
        "minimum": 0.0,
        "maximum": 10.0,
        "description": "Minimum similarity score threshold"
      }
    }
  },
  "uiHints": {
    "enabled": {
      "label": "Enable Soul Memory Injection",
      "description": "Automatically search and inject memory before responses"
    },
    "topK": {
      "label": "Memory Results Count",
      "placeholder": "5",
      "description": "How many relevant memories to retrieve"
    },
    "minScore": {
      "label": "Minimum Score",
      "placeholder": "0.0",
      "description": "Only show memories above this similarity score"
    }
  }
}
```

### requirements.txt

```text
# Soul Memory System v2.1 - Requirements
# 個人 AI 助手記憶管理工具

# Core dependencies: None (pure Python standard library)
# 無外部依賴 - 純 Python 標準庫

# Optional: For enhanced features
# numpy>=1.20.0  # 可選：高級向量運算
# scikit-learn>=0.24.0  # 可選：機器學習分類

# Development dependencies (optional)
# pytest>=6.0.0  # 開發測試
```

### test_all_modules.py

```python
#!/usr/bin/env python3
"""
Soul Memory System v2.1 - Test Suite
Test all modules

Author: Soul Memory System
Date: 2026-02-17
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_priority_parser():
    """Test Module A: Priority Parser"""
    print("\n📦 Testing Module A: Priority Parser...")
    from modules.priority_parser import PriorityParser, Priority
    
    parser = PriorityParser()
    
    # Test explicit tags
    result1 = parser.parse("[C] This is critical")
    assert result1.priority == Priority.CRITICAL, "Critical tag parsing failed"
    assert result1.has_explicit_tag == True, "Explicit tag detection failed"
    
    # Test semantic detection
    result2 = parser.parse("這是核心功能")
    assert result2.priority == Priority.CRITICAL, "Semantic critical detection failed"
    
    # Test normal
    result3 = parser.parse("日常問候")
    assert result3.priority == Priority.NORMAL, "Normal detection failed"
    
    print("  ✅ Priority Parser: PASS")
    return True

def test_vector_search():
    """Test Module B: Vector Search"""
    print("\n📦 Testing Module B: Vector Search...")
    from modules.vector_search import VectorSearch
    
    vs = VectorSearch()
    vs.add_segment({
        'content': 'User prefers dark mode',
        'source': 'test',
        'line_number': 1
    })
    vs.add_segment({
        'content': 'API configured at localhost',
        'source': 'test',
        'line_number': 2
    })
    
    results = vs.search('user preferences', top_k=2)
    assert len(results) > 0, "No search results found"
    
    print("  ✅ Vector Search: PASS")
    return True

def test_dynamic_classifier():
    """Test Module C: Dynamic Classifier"""
    print("\n📦 Testing Module C: Dynamic Classifier...")
    from modules.dynamic_classifier import DynamicClassifier
    
    classifier = DynamicClassifier()
    
    # Test existing categories
    category1 = classifier.classify("User prefers coffee")
    assert category1 == "User_Identity", "User identity classification failed"
    
    category2 = classifier.classify("API endpoint configuration")
    assert category2 == "Tech_Config", "Tech config classification failed"
    
    print("  ✅ Dynamic Classifier: PASS")
    return True

def test_version_control():
    """Test Module D: Version Control"""
    print("\n📦 Testing Module D: Version Control...")
    from modules.version_control import VersionControl
    
    vc = VersionControl(".")
    
    # Test git repo check
    is_repo = vc.is_git_repo()
    
    # Test log retrieval
    log = vc.get_log(3)
    # If not a git repo, log is empty, but that's OK
    
    print("  ✅ Version Control: PASS")
    return True

def test_memory_decay():
    """Test Module E: Memory Decay"""
    print("\n📦 Testing Module E: Memory Decay...")
    from modules.memory_decay import MemoryDecay
    
    decay = MemoryDecay()
    
    # Test access recording
    decay.record_access('test_segment')
    
    # Test decay calculation
    result = decay.calculate_decay('test_segment', 'N')
    assert result.decay_score <= 1.0, "Decay score out of range"
    assert result.recommendation in ['keep', 'review', 'archive'], "Invalid recommendation"
    
    print("  ✅ Memory Decay: PASS")
    return True

def test_auto_trigger():
    """Test Module F: Auto-Trigger"""
    print("\n📦 Testing Module F: Auto-Trigger...")
    from modules.auto_trigger import AutoTrigger
    
    trigger = AutoTrigger()
    
    # Test category detection
    result1 = trigger.trigger("What are my preferences?")
    assert result1['category'] == "User_Identity", "Category detection failed"
    
    result2 = trigger.trigger("API configuration")
    assert result2['category'] == "Tech_Config", "Tech config category failed"
    
    print("  ✅ Auto-Trigger: PASS")
    return True

def test_core_system():
    """Test Core System"""
    print("\n📦 Testing Core System...")
    from core import SoulMemorySystem
    
    system = SoulMemorySystem()
    
    # Test search without initialization
    results = system.search("test query", top_k=1)
    # Search should work even without full initialization
    
    # Test stats
    stats = system.stats()
    assert 'version' in stats, "Stats missing version"
    assert stats['version'] == "2.1.0", "Version mismatch"
    
    print("  ✅ Core System: PASS")
    return True

def run_all_tests():
    """Run all module tests"""
    print("=" * 50)
    print("🧠 Soul Memory System v2.1 - Test Suite")
    print("=" * 50)
    
    tests = [
        test_priority_parser,
        test_vector_search,
        test_dynamic_classifier,
        test_version_control,
        test_memory_decay,
        test_auto_trigger,
        test_core_system
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            print(f"  ❌ FAILED: {e}")
            failed += 1
    
    print("\n" + "=" * 50)
    print(f"📊 Results: {passed} passed, {failed} failed")
    print("=" * 50)
    
    if failed == 0:
        print("✅ All tests passed!")
        return 0
    else:
        print("❌ Some tests failed")
        return 1

if __name__ == "__main__":
    exit_code = run_all_tests()
    sys.exit(exit_code)
```

### test_uninstall.sh

```shell
#!/bin/bash

###############################################################################
# Soul Memory Uninstall Test Script
###############################################################################

set -e

# 顏色
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

echo -e "${YELLOW}=== Soul Memory Uninstall Test ===${NC}"
echo ""

# 模擬配置
TEST_DIR=$(mktemp -d)
OPPENCLAW_CONFIG="$TEST_DIR/openclaw.json"
HEARTBEAT_FILE="$TEST_DIR/HEARTBEAT.md"

echo -e "${GREEN}[1/3] 創建測試配置...${NC}"

# 創建模擬 openclaw.json
cat > "$OPPENCLAW_CONFIG" << EOF
{
  "plugins": {
    "entries": {
      "soul-memory": {
        "enabled": true,
        "config": {
          "topK": 5,
          "minScore": 0.0
        }
      },
      "other-plugin": {
        "enabled": true
      }
    }
  }
}
EOF

# 創建模擬 HEARTBEAT.md
cat > "$HEARTBEAT_FILE" << EOF
# Heartbeat

## Soul Memory Auto-Trigger

\`\`\`bash
python3 /root/.openclaw/workspace/soul-memory/heartbeat-trigger.py
\`\`\`

## Soul Memory Auto-Save

\`\`\`python
from soul_memory.core import SoulMemorySystem
system = SoulMemorySystem()
\`\`\`
EOF

echo -e "${GREEN}[2/3] 驗證測試配置...${NC}"
grep -q "soul-memory" "$OPPENCLAW_CONFIG" && echo "✓ Plugin 配置已創建"
grep -q "heartbeat-trigger" "$HEARTBEAT_FILE" && echo "✓ Heartbeat 觸發已創建"
grep -q "SoulMemorySystem" "$HEARTBEAT_FILE" && echo "✓ 自動保存代碼已創建"

echo ""
echo -e "${GREEN}[3/3] 測試卸載邏輯（不實際執行）...${NC}"
echo ""

# 測試 Plugin 配置移除
echo "測試：移除 Plugin 配置"
if command -v jq &> /dev/null; then
    BACKUP_FILE="$TEST_DIR/openclaw.json.backup"
    jq 'del(.plugins.entries["soul-memory"])' "$OPPENCLAW_CONFIG" > "$BACKUP_FILE"
    cat "$BACKUP_FILE" | jq '.plugins.entries'
    echo "✓ Plugin 配置移除邏輯正常"
else
    echo "⚠ jq 不可用，跳過此測試"
fi

echo ""
echo -e "${GREEN}=== 測試完成 ===${NC}"
echo ""
echo "測試文件位置：$TEST_DIR（測試後自動刪除）"

# 清理測試文件
rm -rf "$TEST_DIR"
```

### trigger-daemon.py

```python
#!/usr/bin/env python3
"""
Soul Memory Auto-Trigger Daemon v3.1.1
持續監控並在需要時自動觸發記憶搜索和儲存
"""

import sys
import os
import time
import logging
from pathlib import Path

SOUL_MEMORY_PATH = os.environ.get('SOUL_MEMORY_PATH', os.path.dirname(__file__))
sys.path.insert(0, SOUL_MEMORY_PATH)

from core import SoulMemorySystem

CONFIG_DIR = Path.home() / '.config' / 'soul-memory'
CONFIG_DIR.mkdir(parents=True, exist_ok=True)

LOG_FILE = CONFIG_DIR / 'auto-trigger.log'
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class TriggerDaemon:
    def __init__(self):
        self.system = SoulMemorySystem()
        self.system.initialize()
        self.running = True
        logger.info("🧠 Soul Memory Auto-Trigger Daemon v3.1.1 已啟動")
        logger.info("✅ 雙軌持久化已啟用 (JSON + Daily Markdown)")
    
    def run(self):
        try:
            while self.running:
                time.sleep(60)
                self.check_and_trigger()
        except KeyboardInterrupt:
            logger.info("收到中斷信號，正在關閉...")
            self.stop()
    
    def check_and_trigger(self):
        try:
            logger.debug("Auto-Trigger 檢查點 (v3.1.1)")
        except Exception as e:
            logger.error(f"觸發錯誤: {e}")
    
    def stop(self):
        self.running = False
        logger.info("Auto-Trigger Daemon 已停止")

if __name__ == '__main__':
    daemon = TriggerDaemon()
    daemon.run()
```

### uninstall.sh

```shell
#!/bin/bash

###############################################################################
# Soul Memory Uninstall Script v1.0
###############################################################################
# 功能：
#   1. 移除 OpenClaw Plugin 配置
#   2. 禁用 Heartbeat 自動觸發
#   3. 禁用自動記憶注入
#   4. 禁用自動記憶保存
#
# 用法：
#   bash uninstall.sh [--backup] [--confirm]
#   --backup:   創建卸載前備份
#   --confirm:  自動確認所有操作（無需手動確認）
###############################################################################

set -e  # 遇到錯誤立即退出

# 顏色定義
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 變量
CREATE_BACKUP=false
AUTO_CONFIRM=false
WORKSPACE="${XDG_DATA_HOME:-$HOME/.local/share}/openclaw/workspace"
OPPENCLAW_DIR="${XDG_DATA_HOME:-$HOME/.local/share}/openclaw"
OPPENCLAW_CONFIG="$HOME/.openclaw/openclaw.json"
HEARTBEAT_FILE="$WORKSPACE/HEARTBEAT.md"
BACKUP_DIR="$WORKSPACE/soul-memory-backup/$(date +%Y%m%d-%H%M%S)"

# 顯示幫助信息
show_help() {
    cat << EOF
${BLUE}Soul Memory Uninstall Script v1.0${NC}

${YELLOW}用法：${NC}
  bash uninstall.sh [選項]

${YELLOW}選項：${NC}
  --backup    創建卸載前的配置備份
  --confirm   自動確認所有操作（無需手動確認）
  -h, --help  顯示幫助信息

${YELLOW}卸載項目：${NC}
  1. 移除 OpenClaw Plugin 配置（openclaw.json）
  2. 禁用 Heartbeat 自動觸發（HEARTBEAT.md）
  3. 禁用自動記憶注入（Plugin）
  4. 禁用自動記憶保存（post-response）

${YELLOW}示例：${NC}
  bash uninstall.sh --backup --confirm

EOF
}

# 解析命令行參數
parse_args() {
    while [[ $# -gt 0 ]]; do
        case $1 in
            --backup)
                CREATE_BACKUP=true
                shift
                ;;
            --confirm)
                AUTO_CONFIRM=true
                shift
                ;;
            -h|--help)
                show_help
                exit 0
                ;;
            *)
                echo -e "${RED}錯誤：未知選項 $1${NC}"
                show_help
                exit 1
                ;;
        esac
    done
}

# 顯示信息
log_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

log_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

log_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# 創建備份
create_backup() {
    log_info "創建配置備份..."

    mkdir -p "$BACKUP_DIR"

    # 備份 openclaw.json
    if [ -f "$OPPENCLAW_CONFIG" ]; then
        cp "$OPPENCLAW_CONFIG" "$BACKUP_DIR/openclaw.json.backup"
        log_success "已備份 openclaw.json"
    fi

    # 備份 HEARTBEAT.md
    if [ -f "$HEARTBEAT_FILE" ]; then
        cp "$HEARTBEAT_FILE" "$BACKUP_DIR/HEARTBEAT.md.backup"
        log_success "已備份 HEARTBEAT.md"
    fi

    # 記錄備份位置
    echo "Backup created at: $BACKUP_DIR" > "$BACKUP_DIR/README.txt"
    echo "Date: $(date)" >> "$BACKUP_DIR/README.txt"

    log_success "備份完成：$BACKUP_DIR"
}

# 檢查配置是否存在
check_config() {
    local config_exists=false

    if [ -f "$OPPENCLAW_CONFIG" ]; then
        if grep -q "soul-memory" "$OPPENCLAW_CONFIG" 2>/dev/null; then
            config_exists=true
        fi
    fi

    if [ -f "$HEARTBEAT_FILE" ]; then
        if grep -q "soul-memory" "$HEARTBEAT_FILE" 2>/dev/null || \
           grep -q "heartbeat-trigger" "$HEARTBEAT_FILE" 2>/dev/null; then
            config_exists=true
        fi
    fi

    if [ "$config_exists" = false ]; then
        log_warning "未找到 Soul Memory 配置，無需卸載"
        exit 0
    fi
}

# 移除 Plugin 配置
remove_plugin_config() {
    log_info "移除 OpenClaw Plugin 配置..."

    if [ ! -f "$OPPENCLAW_CONFIG" ]; then
        log_warning "openclaw.json 不存在，跳過"
        return
    fi

    # 創建臨時文件
    local temp_file=$(mktemp)

    # 移除 soul-memory plugin 配置
    if grep -q "soul-memory" "$OPPENCLAW_CONFIG"; then
        # 使用 jq 移除 plugin 配置（如果可用）
        if command -v jq &> /dev/null; then
            jq 'del(.plugins.entries["soul-memory"])' "$OPPENCLAW_CONFIG" > "$temp_file"
            mv "$temp_file" "$OPPENCLAW_CONFIG"
            log_success "已移除 Plugin 配置（使用 jq）"
        else
            # 備用方案：使用 sed
            sed -i '/soul-memory/,/}/d' "$OPPENCLAW_CONFIG"
            log_success "已移除 Plugin 配置（使用 sed）"
        fi
    else
        log_warning "未找到 Plugin 配置"
    fi
}

# 禁用 Heartbeat 自動觸發
disable_heartbeat_trigger() {
    log_info "禁用 Heartbeat 自動觸發..."

    if [ ! -f "$HEARTBEAT_FILE" ]; then
        log_warning "HEARTBEAT.md 不存在，跳過"
        return
    fi

    # 備份原文
    cp "$HEARTBEAT_FILE" "$HEARTBEAT_FILE.uninstall-backup"

    # 移除或註釋 heartbeat-trigger 相關代碼
    if grep -q "heartbeat-trigger" "$HEARTBEAT_FILE"; then
        sed -i '/python3.*heartbeat-trigger.py/d' "$HEARTBEAT_FILE"
        sed -i '/soul-memory\/heartbeat-trigger.py/d' "$HEARTBEAT_FILE"
        log_success "已移除 Heartbeat 觸發命令"
    else
        log_warning "未找到 Heartbeat 觸發配置"
    fi
}

# 禁用自動記憶注入（通過禁用 Plugin）
disable_auto_inject() {
    log_info "禁用自動記憶注入..."

    # Plugin 已在 remove_plugin_config 中移除
    # 此處僅確認並記錄
    log_success "Plugin 配置已移除，自動記憶注入已禁用"
}

# 禁用自動記憶保存
disable_auto_save() {
    log_info "禁用自動記憶保存..."

    if [ ! -f "$HEARTBEAT_FILE" ]; then
        log_warning "HEARTBEAT.md 不存在，跳過"
        return
    fi

    # 移除 Post-Response Auto-Save 相關代碼
    if grep -q "SoulMemorySystem" "$HEARTBEAT_FILE"; then
        sed -i '/from soul_memory.core import SoulMemorySystem/,/print("✅ 自動儲存/d' "$HEARTBEAT_FILE"
        log_success "已移除自動記憶保存代碼"
    else
        log_warning "未找到自動記憶保存配置"
    fi
}

# 顯示卸載摘要
show_summary() {
    echo ""
    echo -e "${GREEN}======================================${NC}"
    echo -e "${GREEN}  Soul Memory 卸載完成${NC}"
    echo -e "${GREEN}======================================${NC}"
    echo ""
    echo "已移除項目："
    echo "  1. OpenClaw Plugin 配置"
    echo "  2. Heartbeat 自動觸發"
    echo "  3. 自動記憶注入"
    echo "  4. 自動記憶保存"
    echo ""

    if [ "$CREATE_BACKUP" = true ]; then
        echo "備份位置：$BACKUP_DIR"
        echo ""
    fi

    echo "建議操作："
    echo "  - 重啟 OpenClaw Gateway: openclaw gateway restart"
    echo "  - 如需恢復配置，請查看備份文件"
    echo ""
}

# 確認操作
confirm_operation() {
    if [ "$AUTO_CONFIRM" = true ]; then
        return 0
    fi

    echo ""
    log_warning "即將卸載 Soul Memory，將移除以下配置："
    echo "  1. OpenClaw Plugin 配置（openclaw.json）"
    echo "  2. Heartbeat 自動觸發（HEARTBEAT.md）"
    echo "  3. 自動記憶注入"
    echo "  4. 自動記憶保存"
    echo ""
    read -p "確認卸載？(yes/no): " confirm

    if [ "$confirm" != "yes" ]; then
        log_info "卸載已取消"
        exit 0
    fi
}

# 主函數
main() {
    # 解析參數
    parse_args "$@"

    # 檢查配置
    check_config

    # 創建備份
    if [ "$CREATE_BACKUP" = true ]; then
        create_backup
    fi

    # 確認操作
    confirm_operation

    # 執行卸載
    remove_plugin_config
    disable_heartbeat_trigger
    disable_auto_inject
    disable_auto_save

    # 顯示摘要
    show_summary
}

# 執行主函數
main "$@"
```

### web/app.py

```python
#!/usr/bin/env python3
"""
Soul Memory Web UI v1.0
FastAPI Backend + Dashboard
Author: Soul Memory System
Date: 2026-02-18
"""

import os
import sys
import json
import asyncio
from pathlib import Path
from typing import List, Dict, Any, Optional
from datetime import datetime
from dataclasses import asdict

# FastAPI
from fastapi import FastAPI, Request, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel

# Add parent path for modules
sys.path.insert(0, str(Path(__file__).parent.parent))
from core import SoulMemorySystem

# Initialize FastAPI
app = FastAPI(
    title="Soul Memory Web UI",
    description="Web interface for Soul Memory System v3.0",
    version="1.0.0"
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Templates
templates = Jinja2Templates(directory="templates")

# Global memory system instance
memory_system = None

# ============ Task System ============
class Task:
    """Background task"""
    def __init__(self, task_id: str, title: str, task_type: str):
        self.id = task_id
        self.title = title
        self.type = task_type
        self.status = "pending"  # pending | doing | done | error
        self.progress = 0
        self.start_time = None
        self.end_time = None
        self.message = ""
        self.result = None

tasks: Dict[str, Task] = {}

def create_task(title: str, task_type: str) -> Task:
    """Create new task"""
    task_id = f"task_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{len(tasks)}"
    task = Task(task_id, title, task_type)
    tasks[task_id] = task
    return task

def update_task(task_id: str, status: str = None, progress: int = None, message: str = None):
    """Update task status"""
    if task_id in tasks:
        task = tasks[task_id]
        if status:
            task.status = status
            if status == "doing" and not task.start_time:
                task.start_time = datetime.now().isoformat()
            if status in ["done", "error"]:
                task.end_time = datetime.now().isoformat()
        if progress is not None:
            task.progress = progress
        if message:
            task.message = message

# ============ Startup ============
@app.on_event("startup")
async def startup_event():
    """Initialize memory system on startup"""
    global memory_system
    print("🧠 Initializing Soul Memory Web UI...")
    memory_system = SoulMemorySystem()
    memory_system.initialize()
    print(f"✅ Ready - {memory_system.stats()['total_segments']} segments loaded")

# ============ Pages ============
@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    """Main dashboard page"""
    return templates.TemplateResponse("index.html", {
        "request": request,
        "version": memory_system.VERSION if memory_system else "unknown"
    })

# ============ API Endpoints ============

@app.get("/api/stats")
async def get_stats():
    """Get system statistics"""
    if not memory_system:
        raise HTTPException(status_code=503, detail="System not initialized")
    
    stats = memory_system.stats()
    
    # Calculate priority distribution
    priority_counts = {"C": 0, "I": 0, "N": 0}
    for seg in memory_system.vector_search.segments:
        p = seg.priority
        if p in priority_counts:
            priority_counts[p] += 1
    
    # Check for active tasks
    active_tasks = [t for t in tasks.values() if t.status == "doing"]
    has_active_tasks = len(active_tasks) > 0
    
    # Determine system status
    if has_active_tasks:
        system_status = "busy"
    else:
        system_status = "ready"
    
    return {
        "version": stats["version"],
        "total_segments": stats["total_segments"],
        "categories": stats["categories"],
        "priority_distribution": priority_counts,
        "indexed": stats["indexed"],
        "status": system_status,
        "active_tasks": len(active_tasks),
        "timestamp": datetime.now().isoformat()
    }

@app.get("/api/search")
async def search_memory(q: str, top_k: int = 10):
    """Search memory"""
    if not memory_system:
        raise HTTPException(status_code=503, detail="System not initialized")
    
    results = memory_system.search(q, top_k=top_k)
    
    return {
        "query": q,
        "total": len(results),
        "results": [
            {
                "content": r.content,
                "score": r.score,
                "source": r.source,
                "line_number": r.line_number,
                "category": r.category,
                "priority": r.priority
            }
            for r in results
        ]
    }

@app.get("/api/categories")
async def get_categories():
    """Get all categories"""
    if not memory_system:
        raise HTTPException(status_code=503, detail="System not initialized")
    
    # Count segments per category
    category_counts = {}
    for seg in memory_system.vector_search.segments:
        cat = seg.category or "Uncategorized"
        category_counts[cat] = category_counts.get(cat, 0) + 1
    
    return {
        "categories": [
            {"name": k, "count": v}
            for k, v in sorted(category_counts.items(), key=lambda x: -x[1])
        ]
    }

@app.get("/api/memory/{memory_id}")
async def get_memory(memory_id: str):
    """Get specific memory by ID"""
    if not memory_system:
        raise HTTPException(status_code=503, detail="System not initialized")
    
    for seg in memory_system.vector_search.segments:
        if seg.id == memory_id:
            return {
                "id": seg.id,
                "content": seg.content,
                "source": seg.source,
                "line_number": seg.line_number,
                "category": seg.category,
                "priority": seg.priority,
                "keywords": seg.keywords
            }
    
    raise HTTPException(status_code=404, detail="Memory not found")

@app.get("/api/tasks")
async def get_tasks():
    """Get all tasks"""
    return {
        "tasks": [
            {
                "id": t.id,
                "title": t.title,
                "type": t.type,
                "status": t.status,
                "progress": t.progress,
                "start_time": t.start_time,
                "end_time": t.end_time,
                "message": t.message
            }
            for t in sorted(tasks.values(), key=lambda x: x.id, reverse=True)
        ]
    }

@app.post("/api/index/rebuild")
async def rebuild_index():
    """Trigger index rebuild"""
    if not memory_system:
        raise HTTPException(status_code=503, detail="System not initialized")
    
    task = create_task("Rebuild Memory Index", "index")
    
    # Run in background
    asyncio.create_task(do_rebuild_index(task.id))
    
    return {"task_id": task.id, "message": "Index rebuild started"}

async def do_rebuild_index(task_id: str):
    """Background task to rebuild index"""
    update_task(task_id, status="doing", progress=0, message="Starting rebuild...")
    
    try:
        # Delete cache
        cache_file = memory_system.cache_path / "index.json"
        if cache_file.exists():
            cache_file.unlink()
        
        update_task(task_id, progress=30, message="Cleared cache")
        
        # Rebuild
        memory_system.indexed = False
        memory_system.initialize()
        
        update_task(task_id, status="done", progress=100, 
                   message=f"Rebuild complete - {memory_system.stats()['total_segments']} segments")
    except Exception as e:
        update_task(task_id, status="error", message=f"Error: {str(e)}")

class AddMemoryRequest(BaseModel):
    content: str
    category: Optional[str] = None
    priority: Optional[str] = None


# ============ v3.1.0: Cantonese Grammar Branch API ============

@app.get("/api/cantonese/analyze")
async def analyze_cantonese(text: str):
    """
    分析粵語文本
    
    Query params:
        text: 要分析的文本
    """
    if not memory_system:
        raise HTTPException(status_code=503, detail="System not initialized")
    
    result = memory_system.analyze_cantonese(text)
    
    return {
        "text": text,
        "is_cantonese": result.is_cantonese,
        "confidence": result.confidence,
        "detected_particles": result.detected_particles,
        "suggested_context": result.suggested_context.value,
        "suggested_intensity": result.suggested_intensity.value,
        "tone_analysis": result.tone_analysis
    }

@app.get("/api/cantonese/suggest")
async def suggest_cantonese(concept: str, context: Optional[str] = None, intensity: Optional[str] = None):
    """
    建議廣東話表達
    
    Query params:
        concept: 要表達的概念
        context: 語境類型 (閒聊/正式/幽默/讓步/強調)
        intensity: 語氣強度 (輕微/中等/強烈)
    """
    if not memory_system:
        raise HTTPException(status_code=503, detail="System not initialized")
    
    suggestions = memory_system.suggest_cantonese_expression(concept, context, intensity)
    
    return {
        "concept": concept,
        "context": context,
        "intensity": intensity,
        "suggestions": suggestions
    }

@app.post("/api/cantonese/learn")
async def learn_cantonese_pattern(request: Request):
    """
    學習新的廣東話表達模式
    
    Body:
        text: 表達文本
        context: 語境類型
        feedback: 用戶反饋 (可選)
    """
    if not memory_system:
        raise HTTPException(status_code=503, detail="System not initialized")
    
    body = await request.json()
    text = body.get("text")
    context = body.get("context", "閒聊")
    feedback = body.get("feedback")
    
    if not text:
        raise HTTPException(status_code=400, detail="Text is required")
    
    memory_system.learn_cantonese_pattern(text, context, feedback)
    
    return {"status": "learned", "text": text, "context": context}

@app.get("/api/cantonese/stats")
async def get_cantonese_stats():
    """獲取廣東話分支統計信息"""
    if not memory_system:
        raise HTTPException(status_code=503, detail="System not initialized")
    
    stats = memory_system.cantonese_branch.get_stats()
    
    return stats

```

### web/requirements.txt

```text
fastapi>=0.68.0
uvicorn>=0.15.0
jinja2>=3.0.0
```

### web/start.sh

```shell
#!/bin/bash
# Soul Memory Web UI - Start Script

cd "$(dirname "$0")"

echo "🧠 Starting Soul Memory Web UI..."
echo "📦 Installing dependencies..."
pip3 install -q fastapi uvicorn jinja2 2>/dev/null || python3 -m pip install -q fastapi uvicorn jinja2

echo "🚀 Starting server on http://localhost:8000"
python3 -m uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

### web/static/css/style.css

```css
/* Soul Memory Web UI - Styles */

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

:root {
    --primary: #0366d6;
    --critical: #d73a49;
    --important: #f9a825;
    --normal: #28a745;
    --bg-dark: #24292e;
    --bg-light: #f6f8fa;
    --text: #24292e;
    --text-light: #586069;
    --border: #e1e4e8;
    --shadow: 0 2px 8px rgba(0,0,0,0.1);
}

body {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Microsoft YaHei", sans-serif;
    background: linear-gradient(135deg, var(--bg-dark) 0%, var(--primary) 100%);
    min-height: 100vh;
    color: var(--text);
}

.container {
    max-width: 1400px;
    margin: 0 auto;
    padding: 20px;
}

/* Header */
.header {
    background: white;
    border-radius: 12px;
    padding: 20px 30px;
    margin-bottom: 20px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    box-shadow: var(--shadow);
}

.header h1 {
    font-size: 1.8em;
    color: var(--bg-dark);
}

.status-badge {
    display: flex;
    align-items: center;
    gap: 8px;
    padding: 8px 16px;
    background: var(--bg-light);
    border-radius: 20px;
    font-size: 0.9em;
}

.status-dot {
    width: 10px;
    height: 10px;
    border-radius: 50%;
    background: var(--normal);
    animation: pulse 2s infinite;
}

.status-dot.error {
    background: var(--critical);
    animation: none;
}

@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.5; }
}

.status-row {
    display: flex;
    gap: 12px;
    align-items: center;
}

.status-dot.busy {
    background: var(--important);
    animation: pulse 1s infinite;
}

.task-count {
    background: #fff3cd !important;
    border: 1px solid var(--important);
}

/* Main Layout */
.main {
    display: grid;
    grid-template-columns: 300px 1fr 300px;
    gap: 20px;
    margin-bottom: 20px;
}

.panel {
    background: white;
    border-radius: 12px;
    padding: 20px;
    box-shadow: var(--shadow);
}

.panel h2 {
    font-size: 1.2em;
    color: var(--primary);
    margin-bottom: 20px;
    padding-bottom: 10px;
    border-bottom: 2px solid var(--border);
}

/* Stats Grid */
.stats-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 10px;
    margin-bottom: 20px;
}

.stat-card {
    background: var(--bg-light);
    padding: 15px;
    border-radius: 8px;
    text-align: center;
}

.stat-value {
    font-size: 1.5em;
    font-weight: bold;
    color: var(--primary);
}

.stat-label {
    font-size: 0.75em;
    color: var(--text-light);
    margin-top: 5px;
}

/* Priority Bars */
.chart-section {
    margin-bottom: 20px;
}

.chart-section h3 {
    font-size: 0.9em;
    color: var(--text-light);
    margin-bottom: 15px;
}

.priority-bar {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 10px;
}

.priority-label {
    width: 100px;
    font-size: 0.8em;
    color: var(--text-light);
}

.bar-container {
    flex: 1;
    height: 20px;
    background: var(--bg-light);
    border-radius: 10px;
    overflow: hidden;
}

.bar {
    height: 100%;
    border-radius: 10px;
    transition: width 0.5s ease;
}

.bar.critical { background: var(--critical); }
.bar.important { background: var(--important); }
.bar.normal { background: var(--normal); }

.priority-count {
    width: 40px;
    font-size: 0.8em;
    text-align: right;
}

/* Search Panel */
.search-box {
    display: flex;
    gap: 10px;
    margin-bottom: 20px;
}

.search-box input {
    flex: 1;
    padding: 12px 16px;
    border: 2px solid var(--border);
    border-radius: 8px;
    font-size: 1em;
    transition: border-color 0.3s;
}

.search-box input:focus {
    outline: none;
    border-color: var(--primary);
}

.search-results {
    max-height: 500px;
    overflow-y: auto;
}

.result-item {
    padding: 15px;
    background: var(--bg-light);
    border-radius: 8px;
    margin-bottom: 10px;
    border-left: 4px solid var(--normal);
}

.result-item.critical { border-left-color: var(--critical); }
.result-item.important { border-left-color: var(--important); }

.result-item .score {
    font-size: 0.8em;
    color: var(--text-light);
}

.result-item .content {
    margin-top: 8px;
    font-size: 0.9em;
    line-height: 1.5;
}

.result-item .source {
    margin-top: 8px;
    font-size: 0.75em;
    color: var(--text-light);
}

.placeholder-text {
    color: var(--text-light);
    text-align: center;
    padding: 40px;
}

/* Tasks Panel */
.tasks-list {
    max-height: 400px;
    overflow-y: auto;
}

.task-item {
    padding: 12px;
    background: var(--bg-light);
    border-radius: 8px;
    margin-bottom: 10px;
}

.task-item.doing {
    border-left: 4px solid var(--important);
}

.task-item.done {
    border-left: 4px solid var(--normal);
}

.task-item.error {
    border-left: 4px solid var(--critical);
}

.task-title {
    font-weight: 500;
    margin-bottom: 5px;
}

.task-status {
    font-size: 0.8em;
    color: var(--text-light);
}

.progress-bar {
    height: 6px;
    background: var(--border);
    border-radius: 3px;
    margin-top: 8px;
    overflow: hidden;
}

.progress-fill {
    height: 100%;
    background: var(--primary);
    border-radius: 3px;
    transition: width 0.3s;
}

/* Buttons */
.btn {
    padding: 10px 20px;
    border: none;
    border-radius: 6px;
    cursor: pointer;
    font-size: 0.9em;
    transition: all 0.3s;
}

.btn-primary {
    background: var(--primary);
    color: white;
}

.btn-primary:hover {
    background: #0254b5;
}

.btn-search {
    background: var(--primary);
    color: white;
    padding: 12px 20px;
}

.btn-small {
    padding: 6px 12px;
    font-size: 0.8em;
}

.actions {
    margin-top: 20px;
}

.task-actions {
    margin-top: 15px;
    text-align: center;
}

/* Footer */
.footer {
    background: white;
    border-radius: 12px;
    padding: 15px 30px;
    display: flex;
    justify-content: space-between;
    color: var(--text-light);
    font-size: 0.85em;
}

/* Responsive */
@media (max-width: 1200px) {
    .main {
        grid-template-columns: 1fr;
    }
    
    .stats-grid {
        grid-template-columns: repeat(3, 1fr);
    }
}
```

### web/static/js/app.js

```javascript
/**
 * Soul Memory Web UI - JavaScript
 * Version 1.0.0
 */

// API Base URL
const API_BASE = '/api';

// State
let state = {
    stats: null,
    tasks: [],
    searchResults: []
};

// ============ Initialization ============
document.addEventListener('DOMContentLoaded', () => {
    console.log('🧠 Soul Memory Web UI initialized');
    loadStats();
    refreshTasks();
    updateTimestamp();
    
    // Auto-refresh every 5 seconds for tasks, 30 seconds for stats
    setInterval(() => {
        refreshTasks();
    }, 5000);
    
    setInterval(() => {
        loadStats();
        updateTimestamp();
    }, 30000);
});

// ============ API Calls ============
async function fetchAPI(endpoint, options = {}) {
    try {
        const response = await fetch(`${API_BASE}${endpoint}`, {
            headers: { 'Content-Type': 'application/json' },
            ...options
        });
        
        if (!response.ok) {
            throw new Error(`HTTP ${response.status}`);
        }
        
        return await response.json();
    } catch (error) {
        console.error('API Error:', error);
        throw error;
    }
}

// ============ Stats ============
async function loadStats() {
    try {
        const stats = await fetchAPI('/stats');
        state.stats = stats;
        updateStatsUI(stats);
        updateStatus('ready');
    } catch (error) {
        updateStatus('error');
    }
}

function updateStatus(status, activeTasks = 0) {
    const badge = document.getElementById('system-status');
    const dot = badge.querySelector('.status-dot');
    const text = badge.querySelector('.status-text');
    
    if (status === 'ready' && activeTasks === 0) {
        dot.className = 'status-dot';
        text.textContent = '✅ Ready';
        badge.style.background = '#f6f8fa';
    } else if (status === 'busy' || activeTasks > 0) {
        dot.className = 'status-dot busy';
        text.textContent = `🔄 Busy (${activeTasks} task${activeTasks > 1 ? 's' : ''})`;
        badge.style.background = '#fff3cd';
        badge.style.border = '1px solid #f9a825';
    } else if (status === 'loading') {
        dot.className = 'status-dot';
        text.textContent = '🔄 Loading...';
    } else {
        dot.className = 'status-dot error';
        text.textContent = '❌ Error';
        badge.style.background = '#ffe6e6';
    }
}

function updateStatsUI(stats) {
    // Update stat cards
    document.getElementById('total-segments').textContent = stats.total_segments || 0;
    document.getElementById('total-categories').textContent = stats.categories || 0;
    document.getElementById('version').textContent = stats.version || '-';
    
    // Update priority distribution
    const dist = stats.priority_distribution || { C: 0, I: 0, N: 0 };
    const total = dist.C + dist.I + dist.N;
    
    if (total > 0) {
        document.getElementById('bar-critical').style.width = `${(dist.C / total) * 100}%`;
        document.getElementById('bar-important').style.width = `${(dist.I / total) * 100}%`;
        document.getElementById('bar-normal').style.width = `${(dist.N / total) * 100}%`;
    }
    
    document.getElementById('count-critical').textContent = dist.C;
    document.getElementById('count-important').textContent = dist.I;
    document.getElementById('count-normal').textContent = dist.N;
    
    // Update system status with active tasks
    updateStatus(stats.status, stats.active_tasks || 0);
}

// ============ Search ============
function handleSearchKey(event) {
    if (event.key === 'Enter') {
        doSearch();
    }
}

async function doSearch() {
    const input = document.getElementById('search-input');
    const query = input.value.trim();
    
    if (!query) {
        return;
    }
    
    const resultsDiv = document.getElementById('search-results');
    resultsDiv.innerHTML = '<p class="placeholder-text">🔍 Searching...</p>';
    
    try {
        const data = await fetchAPI(`/search?q=${encodeURIComponent(query)}&top_k=10`);
        state.searchResults = data.results;
        displaySearchResults(data);
    } catch (error) {
        resultsDiv.innerHTML = '<p class="placeholder-text">❌ Search failed</p>';
    }
}

function displaySearchResults(data) {
    const resultsDiv = document.getElementById('search-results');
    
    if (data.total === 0) {
        resultsDiv.innerHTML = '<p class="placeholder-text">No results found</p>';
        return;
    }
    
    let html = `<p style="margin-bottom: 15px; color: #586069;">Found ${data.total} results for "${data.query}"</p>`;
    
    data.results.forEach((result, index) => {
        const priorityClass = result.priority.toLowerCase();
        html += `
            <div class="result-item ${priorityClass}">
                <div class="score">
                    <strong>Score:</strong> ${result.score} | 
                    <strong>Priority:</strong> [${result.priority}] |
                    <strong>Category:</strong> ${result.category || '-'}
                </div>
                <div class="content">${escapeHtml(result.content)}</div>
                <div class="source">📍 ${result.source}:${result.line_number}</div>
            </div>
        `;
    });
    
    resultsDiv.innerHTML = html;
}

// ============ Tasks ============
async function refreshTasks() {
    try {
        const data = await fetchAPI('/tasks');
        state.tasks = data.tasks;
        displayTasks(data.tasks);
    } catch (error) {
        console.error('Failed to load tasks:', error);
    }
}

function displayTasks(tasks) {
    const tasksDiv = document.getElementById('tasks-list');
    
    if (tasks.length === 0) {
        tasksDiv.innerHTML = '<p class="placeholder-text">No active tasks</p>';
        return;
    }
    
    let html = '';
    tasks.forEach(task => {
        const statusIcon = {
            'pending': '⏳',
            'doing': '🔄',
            'done': '✅',
            'error': '❌'
        }[task.status] || '❓';
        
        html += `
            <div class="task-item ${task.status}">
                <div class="task-title">${statusIcon} ${escapeHtml(task.title)}</div>
                <div class="task-status">${task.message || task.status}</div>
                ${task.status === 'doing' ? `
                    <div class="progress-bar">
                        <div class="progress-fill" style="width: ${task.progress}%"></div>
                    </div>
                ` : ''}
            </div>
        `;
    });
    
    tasksDiv.innerHTML = html;
}

// ============ Actions ============
async function rebuildIndex() {
    if (!confirm('Are you sure you want to rebuild the index?')) {
        return;
    }
    
    try {
        const result = await fetchAPI('/index/rebuild', { method: 'POST' });
        alert(`✅ Index rebuild started\nTask ID: ${result.task_id}`);
        setTimeout(refreshTasks, 1000);
    } catch (error) {
        alert('❌ Failed to start index rebuild');
    }
}

// ============ Utilities ============
function updateTimestamp() {
    const now = new Date();
    document.getElementById('timestamp').textContent = now.toLocaleString('zh-TW');
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}
```

### web/templates/index.html

```html
<!DOCTYPE html>
<html lang="zh-Hant">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🧠 Soul Memory Web UI</title>
    <link rel="stylesheet" href="/static/css/style.css?v=3.0.1">
</head>
<body>
    <div class="container">
        <!-- Header -->
        <header class="header">
            <h1>🧠 Soul Memory System</h1>
            <div class="status-row">
                <div class="status-badge" id="system-status">
                    <span class="status-dot"></span>
                    <span class="status-text">Loading...</span>
                </div>
                <div class="status-badge task-count" id="task-count" style="display: none;">
                    <span>📋 <span id="active-tasks">0</span> tasks</span>
                </div>
            </div>
        </header>

        <!-- Main Content -->
        <main class="main">
            <!-- Left Panel: Dashboard -->
            <section class="panel dashboard">
                <h2>📊 Dashboard</h2>
                
                <!-- Stats Cards -->
                <div class="stats-grid">
                    <div class="stat-card">
                        <div class="stat-value" id="total-segments">-</div>
                        <div class="stat-label">Total Segments</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-value" id="total-categories">-</div>
                        <div class="stat-label">Categories</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-value" id="version">-</div>
                        <div class="stat-label">Version</div>
                    </div>
                </div>

                <!-- Priority Distribution -->
                <div class="chart-section">
                    <h3>📈 Priority Distribution</h3>
                    <div class="priority-bars">
                        <div class="priority-bar">
                            <span class="priority-label">[C] Critical</span>
                            <div class="bar-container">
                                <div class="bar critical" id="bar-critical"></div>
                            </div>
                            <span class="priority-count" id="count-critical">0</span>
                        </div>
                        <div class="priority-bar">
                            <span class="priority-label">[I] Important</span>
                            <div class="bar-container">
                                <div class="bar important" id="bar-important"></div>
                            </div>
                            <span class="priority-count" id="count-important">0</span>
                        </div>
                        <div class="priority-bar">
                            <span class="priority-label">[N] Normal</span>
                            <div class="bar-container">
                                <div class="bar normal" id="bar-normal"></div>
                            </div>
                            <span class="priority-count" id="count-normal">0</span>
                        </div>
                    </div>
                </div>

                <!-- Actions -->
                <div class="actions">
                    <button class="btn btn-primary" onclick="rebuildIndex()">
                        🔄 Rebuild Index
                    </button>
                </div>
            </section>

            <!-- Center Panel: Search -->
            <section class="panel search-panel">
                <h2>🔍 Search Memory</h2>
                
                <div class="search-box">
                    <input type="text" id="search-input" placeholder="Search memory..." onkeypress="handleSearchKey(event)">
                    <button class="btn btn-search" onclick="doSearch()">🔍</button>
                </div>

                <div class="search-results" id="search-results">
                    <p class="placeholder-text">Enter a query to search memory...</p>
                </div>
            </section>

            <!-- Right Panel: Task List -->
            <section class="panel tasks-panel">
                <h2>📋 Task List</h2>
                
                <div class="tasks-list" id="tasks-list">
                    <p class="placeholder-text">No active tasks</p>
                </div>

                <div class="task-actions">
                    <button class="btn btn-small" onclick="refreshTasks()">🔄 Refresh</button>
                </div>
            </section>
        </main>

        <!-- Footer -->
        <footer class="footer">
            <span>Soul Memory Web UI v1.0</span>
            <span id="timestamp"></span>
        </footer>
    </div>

    <script src="/static/js/app.js"></script>
</body>
</html>
```

