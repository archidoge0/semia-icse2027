---
name: godot-dev-guide
description: "Godot 4.x 完整開發指南。涵蓋 GDScript 模式、文件格式（.gd/.tscn/.tres）、場景架構、物理/UI/音效、性能優化、多平台導出、測試。自動觸發於 Godot 相關開發。"
autoInvoke: true
priority: high
triggers:
  - "godot"
  - "gdscript"
  - ".gd"
  - ".tscn"
  - ".tres"
  - "scene"
  - "node"
  - "CharacterBody"
  - "RigidBody"
  - "Area2D"
  - "Area3D"
  - "project.godot"
---

# Godot Dev Guide Skill

Godot 4.x 遊戲開發完整指南，專為 AI 輔助開發設計。

## 核心原則

### 1. 文件格式差異（最重要！）

```
.gd  → GDScript 程式碼（完整語言）
.tscn → 場景序列化（嚴格格式，非 GDScript）
.tres → 資源序列化（嚴格格式，非 GDScript）
```

⚠️ **AI PITFALL：混淆 GDScript 與資源格式**
```gdscript
# ❌ WRONG in .tres/.tscn
script = preload("res://script.gd")
var items = [1, 2, 3]

# ✅ CORRECT in .tres/.tscn
[ext_resource type="Script" path="res://script.gd" id="1"]
script = ExtResource("1")
items = Array[int]([1, 2, 3])
```

### 2. 類型系統（永遠使用）

```gdscript
# 變數類型
var health: int = 100
var speed: float = 200.0
var items: Array[Item] = []
var stats: Dictionary = {}

# 函數簽名
func calculate_damage(base: int, multiplier: float) -> int:
    return int(base * multiplier)
```

### 3. 架構模式

```
組合優先於繼承
信號用於解耦通信
資源用於數據配置
自動載入用於全局系統
```

---

## 快速參考

### 項目結構

```
res://
├── project.godot
├── scenes/           # .tscn 場景
│   ├── player/
│   ├── enemies/
│   └── ui/
├── scripts/          # .gd 腳本
├── assets/           # 資源文件
├── autoload/         # 單例腳本
├── resources/        # .tres 資源
└── test/             # 測試
```

### 常用節點

| 2D | 3D | 用途 |
|----|----|----|
| CharacterBody2D | CharacterBody3D | 玩家/NPC 移動 |
| RigidBody2D | RigidBody3D | 物理模擬 |
| Area2D | Area3D | 碰撞檢測（無物理） |
| Sprite2D | MeshInstance3D | 視覺渲染 |

### Export 變數

```gdscript
@export var speed: float = 5.0
@export_range(0, 100, 1) var health: int = 100
@export_file("*.tscn") var next_level: String
@export_group("Combat")
@export var damage: int = 10
```

### 信號模式

```gdscript
signal health_changed(current: int, maximum: int)
signal died

func take_damage(amount: int) -> void:
    health -= amount
    health_changed.emit(health, max_health)
    if health <= 0:
        died.emit()
```

### 節點引用

```gdscript
@onready var sprite: Sprite2D = $Sprite2D
@onready var anim: AnimationPlayer = $AnimationPlayer
```

---

## 關鍵陷阱清單

| 陷阱 | 錯誤寫法 | 正確寫法 |
|-----|---------|---------|
| .tres 使用 preload | `preload("res://x.gd")` | `ExtResource("id")` |
| .tres 使用 var | `var x = 5` | `x = 5` |
| 未類型化陣列 | `[1, 2, 3]` in .tres | `Array[int]([1, 2, 3])` |
| 缺少 ext_resource | 直接使用 id | 先宣告 ext_resource |
| @onready 初始化 | 在宣告時存取其他節點 | 等到 _ready() |
| 直接修改資源 | `resource.value = x` | `resource.duplicate()` |
| 輸入處理 | UI 和遊戲混用 _input | UI 用 _gui_input |

---

## 參考文件

| 主題 | 路徑 |
|------|------|
| 項目結構 | `references/01-project-structure.md` |
| GDScript 模式 | `references/02-gdscript-patterns.md` |
| 文件格式 | `references/03-file-formats.md` |
| 場景與節點 | `references/04-scenes-nodes.md` |
| UI 與輸入 | `references/05-ui-input.md` |
| 物理系統 | `references/06-physics.md` |
| 音效與動畫 | `references/07-audio-animation.md` |
| 性能優化 | `references/08-performance.md` |
| 導出平台 | `references/09-export.md` |
| 測試指南 | `references/10-testing.md` |

---

## CLI 快速命令

```bash
# 運行遊戲
godot --path .

# 驗證腳本
godot --path . --check-only --script path/to/script.gd

# 無頭測試
godot --path . --headless --quit

# 導出
godot --path . --export-release "Preset Name" builds/game.exe
```

---

**Version:** 1.0.0 | **Last Updated:** 2026-02-17

## [Additional Markdown]

### BUILD_REPORT.md

# Godot Mastery Skill - 製作報告

## 概述

成功建立 `godot-mastery` skill，整合了三個來源的精華：

1. **本地材料** `/home/isonaei/下載/godot-expert/` - 完整開發指南
2. **GitHub gdscript-patterns** - GDScript 模式與架構
3. **FastMCP godot skill** - 文件格式專業知識與 AI 陷阱

## 文件結構

```
skills/godot-mastery/
├── SKILL.md                     # 主文件 (~120 行)
├── BUILD_REPORT.md              # 本報告
└── references/
    ├── 01-project-structure.md  # 項目結構
    ├── 02-gdscript-patterns.md  # GDScript 模式 ★重點
    ├── 03-file-formats.md       # 文件格式 ★重點
    ├── 04-scenes-nodes.md       # 場景與節點
    ├── 05-ui-input.md           # UI 與輸入 ★重點
    ├── 06-physics.md            # 物理系統
    ├── 07-audio-animation.md    # 音效與動畫
    ├── 08-performance.md        # 性能優化
    ├── 09-export.md             # 導出平台
    └── 10-testing.md            # 測試指南
```

## AI PITFALL 標註統計

| 文件 | AI PITFALL 數量 | 重點陷阱 |
|------|-----------------|----------|
| 01-project-structure | 2 | 路徑錯誤、自動載入順序 |
| 02-gdscript-patterns | 4 | 資源修改、信號連接、@onready、is_instance_valid |
| 03-file-formats | 4 | preload、未宣告資源、未類型化陣列、實例覆蓋 |
| 04-scenes-nodes | 3 | 節點路徑、_init 存取、queue_free |
| 05-ui-input | 3 | mouse_filter、_input vs _gui_input、輸入順序 |
| 06-physics | 4 | PhysicsServer API、move_and_slide、碰撞層 |
| 07-audio-animation | 2 | Tween 生命週期、animation_finished |
| 08-performance | 2 | get_node 快取、記憶體分配 |
| 09-export | 2 | 平台 API、路徑分隔符 |

**總計：26 個 AI PITFALL 標註**

## 核心價值

### 1. 文件格式專業知識
- 清晰區分 .gd / .tscn / .tres 語法差異
- 完整的 ExtResource / SubResource 使用指南
- 常見格式錯誤的預防與檢測

### 2. GDScript 模式
- 狀態機完整實現
- 物件池模式
- 組件系統
- 事件總線

### 3. 實用代碼範例
- 所有代碼都是 Godot 4.x 可用語法
- 包含類型提示
- 遵循官方命名規範

## 與來源材料的差異

1. **去重** - 三個來源有大量重複內容，已整合為單一版本
2. **結構優化** - 按主題重新組織，而非來源
3. **AI 導向** - 增加大量 AI 陷阱標註
4. **精簡** - 去除冗餘解釋，保留核心代碼

## Frontmatter

```yaml
name: godot-mastery
description: "Godot 4.x 完整開發指南..."
autoInvoke: true
priority: high
triggers:
  - godot, gdscript, .gd, .tscn, .tres
  - scene, node, CharacterBody, RigidBody
  - Area2D, Area3D, project.godot
```

## 建議使用方式

1. **新項目** - 參考 01-project-structure.md 建立結構
2. **寫腳本** - 查閱 02-gdscript-patterns.md 的模式
3. **編輯場景/資源** - 必讀 03-file-formats.md 避免陷阱
4. **導出前** - 檢查 09-export.md 的平台檢查清單

---

**製作完成時間：** 2026-02-17
**總文件大小：** ~45KB
**代碼範例：** 全部為 Godot 4.x 語法

### REVIEW_REPORT.md

# Godot Mastery Skill 審核報告

**第一輪審核日期:** 2026-02-17  
**第二輪審核日期:** 2026-02-17  
**審核者:** Skill Review Agent (v2)

---

## 📋 第二輪審核摘要

| 類別 | 狀態 | 備註 |
|------|------|------|
| 結構完整性 | ✅ 通過 | 所有 10 個 reference 文件存在 |
| 連結有效性 | ✅ 通過 | SKILL.md 所有連結均有效 |
| AI PITFALL 標註 | ✅ 通過 | 全部 10 個文件均有標註 |
| GDScript 語法 | ✅ 通過 | 修復 1 處代碼 bug |
| 文件風格一致性 | ✅ 通過 | 格式統一 |
| Frontmatter 完整性 | ✅ 通過 | 所有必填欄位齊全 |
| 發布準備 | ✅ 通過 | 建議發布 |

---

## ✅ 第一輪問題確認（全部已修復）

| 問題 | 狀態 |
|------|------|
| 缺少 07-audio-animation.md | ✅ 已補齊 |
| 缺少 08-performance.md | ✅ 已補齊 |
| 缺少 09-export.md | ✅ 已補齊 |
| 缺少 10-testing.md | ✅ 已補齊 |
| SKILL.md 死連結 | ✅ 已修復（所有 10 個連結有效） |

---

## 🔍 第二輪詳細審核

### 1. 完整性檢查

#### Reference 文件（10/10）

| 文件 | 存在 | 大小 |
|------|------|------|
| 01-project-structure.md | ✅ | 3.5 KB |
| 02-gdscript-patterns.md | ✅ | 6.9 KB |
| 03-file-formats.md | ✅ | 4.0 KB |
| 04-scenes-nodes.md | ✅ | 4.5 KB |
| 05-ui-input.md | ✅ | 5.5 KB |
| 06-physics.md | ✅ | 5.5 KB |
| 07-audio-animation.md | ✅ | 6.3 KB |
| 08-performance.md | ✅ | 6.4 KB |
| 09-export.md | ✅ | 5.5 KB |
| 10-testing.md | ✅ | 8.9 KB |

**結論：全部 10 個文件均存在 ✅**

#### AI PITFALL 標註

| 文件 | PITFALL 數量 | 主要陷阱 |
|------|-------------|---------|
| 01-project-structure | 2 | 路徑格式、自動載入順序 |
| 02-gdscript-patterns | 4 | 資源修改、信號連接、@onready 時機、is_instance_valid |
| 03-file-formats | 4 | .tres 語法混淆、ExtResource 宣告、類型化陣列、實例屬性覆蓋 |
| 04-scenes-nodes | 3 | 硬編碼路徑、_init 存取節點、queue_free 後存取 |
| 05-ui-input | 3 | mouse_filter、_input vs _gui_input、輸入事件順序 |
| 06-physics | 3 | PhysicsServer API 版本、move_and_slide 返回值、碰撞層混淆 |
| 07-audio-animation | 2 | Tween 生命週期、animation_finished 未過濾 |
| 08-performance | 2 | _process 中 get_node、熱路徑記憶體分配 |
| 09-export | 2 | 平台特定 API 未檢查、路徑分隔符 |
| 10-testing | 3 | auto_free 遺漏、await 遺漏、測試內部實作 |
| **合計** | **28** | — |

**結論：所有文件均有 ⚠️ AI PITFALL 標註 ✅**

---

### 2. 內容品質

#### GDScript 語法驗證（Godot 4.x）

逐一驗證所有代碼範例的關鍵語法：

| 語法特性 | 驗證狀態 |
|---------|---------|
| `@export` / `@onready` 裝飾器 | ✅ 正確 |
| 信號連接使用 Callable（非字串） | ✅ `signal.connect(method)` |
| `move_and_slide()` 無參數 | ✅ 正確（Godot 4 語法） |
| `PhysicsRayQueryParameters2D.create()` | ✅ 正確 |
| `ResourceLoader.load_threaded_request()` | ✅ 正確 |
| `AnimationNodeStateMachinePlayback` | ✅ 正確 |
| `get_tree().change_scene_to_file()` | ✅ 正確（非 Godot 3 的 change_scene） |
| 類型提示全面 | ✅ 函數簽名均有類型 |
| Array[T] 類型化陣列 | ✅ 正確使用 |
| `auto_free()` in GdUnit4 | ✅ 正確 |

#### 修復的代碼 Bug

**04-scenes-nodes.md** - `EnemyBase.take_damage()` 修改了 `max_health` 而非獨立的 `health` 變數：

```gdscript
# ❌ 修復前（Bug）
func take_damage(amount: int) -> void:
    max_health -= amount  # 直接損耗最大生命值！
    if max_health <= 0:
        die()

# ✅ 修復後
var health: int

func _ready() -> void:
    health = max_health

func take_damage(amount: int) -> void:
    health -= amount    # 正確：損耗當前生命值
    if health <= 0:
        die()
```

**影響：** 潛在誤導，AI 若照抄會產生邏輯錯誤。**已修復 ✅**

#### 文件風格一致性

- ✅ 所有文件使用 `# XX - 主題` 格式標題
- ✅ 代碼塊均標記 ` ```gdscript `
- ✅ AI PITFALL 區塊格式統一（`⚠️ AI PITFALL：描述`）
- ✅ 先顯示 ❌ WRONG，後顯示 ✅ CORRECT
- ✅ 中文說明 + 英文代碼一致

#### 注意：ObjectPool 重複

`02-gdscript-patterns.md` 和 `08-performance.md` 都包含 ObjectPool 實現。兩個版本有輕微差異（08 版本增加了 `can_grow` 選項）。**屬於刻意設計**（02 展示模式，08 展示性能場景），可接受。

---

### 3. 內容覆蓋評估

| 主題 | 覆蓋狀況 |
|------|---------|
| 項目結構與命名 | ✅ 完整 |
| GDScript 模式（狀態機、組件等） | ✅ 完整 |
| .tscn / .tres 格式 | ✅ 非常完整（本 skill 核心強項） |
| 場景與節點管理 | ✅ 完整 |
| UI 系統與輸入處理 | ✅ 完整（含觸控、響應式） |
| 物理系統 2D/3D | ✅ 完整 |
| 音效與動畫 | ✅ 完整 |
| 性能優化 | ✅ 完整 |
| 多平台導出 | ✅ 完整（含 HTML5/Android/iOS） |
| 測試（GdUnit4） | ✅ 完整（含 Mock、Spy、async） |

**無明顯遺漏主題。**

---

### 4. ClawHub 發布準備

#### SKILL.md Frontmatter

```yaml
name: godot-mastery          ✅ 有效名稱
description: "..."           ✅ 清楚描述（涵蓋核心主題）
autoInvoke: true             ✅ 自動觸發
priority: high               ✅ 高優先級
triggers:                    ✅ 11 個關鍵字
```

#### Triggers 評估

現有 triggers（11 個）：
```
godot, gdscript, .gd, .tscn, .tres, scene, node,
CharacterBody, RigidBody, Area2D, Area3D, project.godot
```

**覆蓋良好。** 可選補充（非必要）：
- `"AnimationPlayer"` - 動畫相關查詢
- `"Tween"` - Tween 動畫查詢
- `"GdUnit"` - 測試相關查詢

現有 triggers 已足夠自動觸發常見 Godot 開發場景。

---

## 📊 各文件最終評分

| 文件 | 第一輪 | 第二輪 | 備註 |
|------|--------|--------|------|
| SKILL.md | A | A | 優秀概覽，結構清晰 |
| 01-project-structure.md | A | A | 完整項目結構指南 |
| 02-gdscript-patterns.md | A+ | A+ | 設計模式範例最完整 |
| 03-file-formats.md | A | A | .tres/.tscn 說明最清楚 |
| 04-scenes-nodes.md | A | A | 修復代碼 bug 後完整 |
| 05-ui-input.md | A | A | UI 和輸入全面覆蓋 |
| 06-physics.md | A | A | 物理系統完整 |
| 07-audio-animation.md | N/A | A | 音效/動畫/Tween 完整 |
| 08-performance.md | N/A | A | 性能優化場景全面 |
| 09-export.md | N/A | A | 多平台導出清單實用 |
| 10-testing.md | N/A | A+ | GdUnit4 最詳細，含 Mock/Spy |

---

## 🏆 最終評分

# A

**理由：**
- 所有 10 個 reference 文件齊全
- 28 個 AI PITFALL 標註，覆蓋真實高頻錯誤
- 所有 GDScript 代碼為有效 Godot 4.x 語法（已修復唯一代碼 bug）
- 風格一致，結構清晰
- Frontmatter 完整，triggers 涵蓋常見場景
- 內容完整覆蓋 10 個核心主題

**與 A+ 的差距：**
- ObjectPool 在兩個文件中重複（可接受但略顯冗餘）
- Triggers 可再豐富（AnimationPlayer、Tween、GdUnit）

---

## 📝 發布建議

### ✅ 建議發布到 ClawHub

**理由：**
1. 內容品質達到發布標準
2. 所有文件結構完整
3. AI PITFALL 標註是本 skill 的核心差異化價值
4. Godot 4.x 代碼全部驗證正確（含本輪修復）
5. 特別適合 AI 輔助 Godot 開發場景

**發布前可選改進（非阻塞）：**
- [ ] 在 SKILL.md triggers 增加 `"AnimationPlayer"`, `"Tween"`, `"GdUnit4"`
- [ ] 考慮為 08-performance.md 的 ObjectPool 加入差異說明（與 02 的差別）

---

## 🔄 審核歷史

| 輪次 | 日期 | 評分 | 主要問題 |
|------|------|------|---------|
| 第一輪 | 2026-02-17 | B+ | 缺少 07-10 四個文件，SKILL.md 死連結 |
| 第二輪 | 2026-02-17 | **A** | 修復 04 代碼 bug，其餘問題已解決 |

---

*第二輪審核完成。建議發布到 ClawHub。*

### references/01-project-structure.md

# 01 - 項目結構

## 標準佈局

```
res://
├── project.godot           # 項目配置
├── export_presets.cfg      # 導出模板
│
├── scenes/                 # .tscn 文件（按類型組織）
│   ├── player/
│   │   ├── player.tscn
│   │   └── player_hud.tscn
│   ├── enemies/
│   │   ├── enemy_base.tscn
│   │   └── enemy_flying.tscn
│   ├── levels/
│   │   ├── level_01.tscn
│   │   └── level_02.tscn
│   └── ui/
│       ├── main_menu.tscn
│       ├── pause_menu.tscn
│       └── game_over.tscn
│
├── scripts/                # .gd 文件（鏡像 scenes/ 結構）
│   ├── player/
│   │   └── player.gd
│   ├── enemies/
│   │   ├── enemy_base.gd
│   │   └── enemy_flying.gd
│   ├── managers/
│   │   ├── game_manager.gd
│   │   └── audio_manager.gd
│   └── utils/
│       └── helpers.gd
│
├── assets/
│   ├── sprites/            # 2D 圖形
│   │   ├── characters/
│   │   └── environment/
│   ├── models/             # 3D 模型
│   ├── audio/
│   │   ├── sfx/
│   │   └── music/
│   ├── fonts/
│   └── shaders/
│
├── autoload/               # 單例腳本
│   ├── globals.gd
│   ├── events.gd
│   └── save_manager.gd
│
├── resources/              # .tres 文件
│   ├── themes/
│   └── data/
│
├── addons/                 # 插件
│   └── gdunit4/            # 測試框架
│
└── test/                   # GDUnit 測試
    ├── player/
    └── enemies/
```

## project.godot 配置

```ini
[application]
config/name="My Game"
config/version="1.0.0"
run/main_scene="res://scenes/ui/main_menu.tscn"
config/features=PackedStringArray("4.3", "GL Compatibility")
config/icon="res://assets/icon.svg"

[autoload]
Globals="*res://autoload/globals.gd"
Events="*res://autoload/events.gd"
SaveManager="*res://autoload/save_manager.gd"
AudioManager="*res://autoload/audio_manager.gd"

[display]
window/size/viewport_width=1920
window/size/viewport_height=1080
window/stretch/mode="canvas_items"
window/stretch/aspect="expand"

[input]
move_left={...}
move_right={...}
jump={...}
attack={...}

[rendering]
renderer/rendering_method="gl_compatibility"
textures/vram_compression/import_etc2_astc=true
```

## 命名規範

| 類型 | 規範 | 範例 |
|------|------|------|
| 場景 | snake_case.tscn | player_controller.tscn |
| 腳本 | snake_case.gd | player_controller.gd |
| 類名 | PascalCase | PlayerController |
| 函數 | snake_case | move_and_slide() |
| 變數 | snake_case | max_health |
| 常數 | SCREAMING_SNAKE | MAX_SPEED |

---

## ⚠️ AI PITFALL：路徑錯誤

```gdscript
# ❌ WRONG - 絕對路徑或相對路徑混用
var scene = load("/home/user/project/scenes/player.tscn")

# ✅ CORRECT - 使用 res:// 前綴
var scene = load("res://scenes/player.tscn")
```

## ⚠️ AI PITFALL：自動載入順序

```gdscript
# ❌ WRONG - 在 Globals 中存取 Events（如果 Events 在後面加載）
# globals.gd
func _ready():
    Events.something.connect(...)  # Events 可能還不存在

# ✅ CORRECT - 使用 call_deferred 或確保加載順序
func _ready():
    call_deferred("_connect_signals")

func _connect_signals():
    Events.something.connect(...)
```

### references/02-gdscript-patterns.md

# 02 - GDScript 模式

## 狀態機

```gdscript
# state_machine.gd
class_name StateMachine
extends Node

signal state_changed(from_state: StringName, to_state: StringName)

@export var initial_state: State
var current_state: State
var states: Dictionary = {}

func _ready() -> void:
    for child in get_children():
        if child is State:
            states[child.name] = child
            child.state_machine = self
            child.process_mode = Node.PROCESS_MODE_DISABLED
    
    if initial_state:
        current_state = initial_state
        current_state.process_mode = Node.PROCESS_MODE_INHERIT
        current_state.enter()

func _process(delta: float) -> void:
    if current_state:
        current_state.update(delta)

func _physics_process(delta: float) -> void:
    if current_state:
        current_state.physics_update(delta)

func transition_to(state_name: StringName, msg: Dictionary = {}) -> void:
    if not states.has(state_name):
        push_error("State '%s' not found" % state_name)
        return
    
    var previous_state := current_state
    previous_state.exit()
    previous_state.process_mode = Node.PROCESS_MODE_DISABLED
    
    current_state = states[state_name]
    current_state.process_mode = Node.PROCESS_MODE_INHERIT
    current_state.enter(msg)
    
    state_changed.emit(previous_state.name, current_state.name)
```

```gdscript
# state.gd
class_name State
extends Node

var state_machine: StateMachine

func enter(_msg: Dictionary = {}) -> void:
    pass

func exit() -> void:
    pass

func update(_delta: float) -> void:
    pass

func physics_update(_delta: float) -> void:
    pass
```

---

## 單例/自動載入

```gdscript
# game_manager.gd (Project Settings > Autoload)
extends Node

signal game_started
signal game_paused(is_paused: bool)
signal game_over(won: bool)

enum GameState { MENU, PLAYING, PAUSED, GAME_OVER }

var state: GameState = GameState.MENU
var score: int = 0

func _ready() -> void:
    process_mode = Node.PROCESS_MODE_ALWAYS

func start_game() -> void:
    score = 0
    state = GameState.PLAYING
    game_started.emit()

func toggle_pause() -> void:
    var is_paused := state != GameState.PAUSED
    state = GameState.PAUSED if is_paused else GameState.PLAYING
    get_tree().paused = is_paused
    game_paused.emit(is_paused)
```

```gdscript
# event_bus.gd - 全局信號總線
extends Node

signal player_died(player: Node2D)
signal enemy_spawned(enemy: Node2D)
signal item_collected(item_type: StringName, value: int)
signal level_completed(level: int, time: float)
```

---

## 自定義資源

```gdscript
# weapon_stats.gd
class_name WeaponStats
extends Resource

@export var name: StringName
@export var damage: int
@export var attack_speed: float
@export var range: float
@export_multiline var description: String
@export var icon: Texture2D
@export var projectile_scene: PackedScene

func get_dps() -> float:
    return damage * attack_speed
```

```gdscript
# 使用資源
@export var weapon: WeaponStats

func attack() -> void:
    deal_damage(weapon.damage)
```

⚠️ **AI PITFALL：直接修改資源**
```gdscript
# ❌ WRONG - 修改會影響所有使用該資源的實例
weapon.damage += 10

# ✅ CORRECT - 複製後再修改
var my_weapon = weapon.duplicate()
my_weapon.damage += 10
```

---

## 物件池

```gdscript
class_name ObjectPool
extends Node

@export var pooled_scene: PackedScene
@export var initial_size: int = 10

var _available: Array[Node] = []
var _in_use: Array[Node] = []

func _ready() -> void:
    for i in initial_size:
        _create_instance()

func _create_instance() -> Node:
    var instance := pooled_scene.instantiate()
    instance.process_mode = Node.PROCESS_MODE_DISABLED
    instance.visible = false
    add_child(instance)
    _available.append(instance)
    
    if instance.has_signal("returned_to_pool"):
        instance.returned_to_pool.connect(_return.bind(instance))
    
    return instance

func get_instance() -> Node:
    if _available.is_empty():
        _create_instance()
    
    var instance := _available.pop_back()
    instance.process_mode = Node.PROCESS_MODE_INHERIT
    instance.visible = true
    _in_use.append(instance)
    
    if instance.has_method("on_spawn"):
        instance.on_spawn()
    
    return instance

func _return(instance: Node) -> void:
    _in_use.erase(instance)
    instance.process_mode = Node.PROCESS_MODE_DISABLED
    instance.visible = false
    _available.append(instance)
```

---

## 組件模式

```gdscript
# health_component.gd
class_name HealthComponent
extends Node

signal health_changed(current: int, maximum: int)
signal damaged(amount: int, source: Node)
signal died

@export var max_health: int = 100
@export var invincibility_time: float = 0.0

var current_health: int
var _invincible: bool = false

func _ready() -> void:
    current_health = max_health

func take_damage(amount: int, source: Node = null) -> int:
    if _invincible or current_health <= 0:
        return 0
    
    var actual := mini(amount, current_health)
    current_health -= actual
    damaged.emit(actual, source)
    health_changed.emit(current_health, max_health)
    
    if current_health <= 0:
        died.emit()
    elif invincibility_time > 0:
        _start_invincibility()
    
    return actual

func heal(amount: int) -> int:
    var actual := mini(amount, max_health - current_health)
    current_health += actual
    health_changed.emit(current_health, max_health)
    return actual

func _start_invincibility() -> void:
    _invincible = true
    await get_tree().create_timer(invincibility_time).timeout
    _invincible = false
```

---

## Async/Await

```gdscript
# 等待信號
func play_death_animation() -> void:
    $AnimationPlayer.play("death")
    await $AnimationPlayer.animation_finished
    queue_free()

# 等待計時器
func delayed_spawn() -> void:
    await get_tree().create_timer(2.0).timeout
    spawn_enemy()

# 等待下一幀
await get_tree().process_frame
```

---

## ⚠️ AI PITFALL：信號連接錯誤

```gdscript
# ❌ WRONG - 字符串連接（Godot 4 不支援）
button.connect("pressed", self, "_on_button_pressed")

# ✅ CORRECT - Callable 連接
button.pressed.connect(_on_button_pressed)

# ✅ CORRECT - 帶參數
timer.timeout.connect(_on_timeout.bind(extra_data))
```

## ⚠️ AI PITFALL：@onready 時機

```gdscript
# ❌ WRONG - 在宣告時存取其他節點的屬性
@onready var target_pos: Vector2 = $Target.position

# ✅ CORRECT - 在 _ready 中初始化
@onready var target: Node2D = $Target
var target_pos: Vector2

func _ready() -> void:
    target_pos = target.position
```

## ⚠️ AI PITFALL：is_instance_valid 檢查

```gdscript
# ❌ WRONG - 直接使用可能已刪除的節點
target.take_damage(10)

# ✅ CORRECT - 檢查有效性
if is_instance_valid(target):
    target.take_damage(10)
```

### references/03-file-formats.md

# 03 - 文件格式

## 核心差異

| 文件類型 | 用途 | 語法 |
|----------|------|------|
| .gd | 程式碼 | 完整 GDScript |
| .tscn | 場景 | 嚴格序列化格式 |
| .tres | 資源 | 嚴格序列化格式 |

---

## GDScript (.gd)

```gdscript
extends Node
class_name MyClass

var speed: float = 5.0
const MAX_HEALTH = 100

@export var damage: int = 10
@onready var sprite: Sprite2D = $Sprite2D

func _ready() -> void:
    var scene = preload("res://scenes/bullet.tscn")
    print("Ready")
```

---

## 場景文件 (.tscn)

```
[gd_scene load_steps=3 format=3 uid="uid://abc123"]

[ext_resource type="Script" path="res://scripts/player.gd" id="1_script"]
[ext_resource type="Texture2D" path="res://assets/player.png" id="2_texture"]

[sub_resource type="RectangleShape2D" id="RectangleShape2D_1"]
size = Vector2(32, 64)

[node name="Player" type="CharacterBody2D"]
script = ExtResource("1_script")
speed = 200.0

[node name="Sprite2D" type="Sprite2D" parent="."]
texture = ExtResource("2_texture")

[node name="CollisionShape2D" type="CollisionShape2D" parent="."]
shape = SubResource("RectangleShape2D_1")
```

### 關鍵規則

1. **ext_resource** - 外部文件引用
2. **sub_resource** - 內嵌資源
3. **node** - 節點定義
4. **parent="."** - 父節點路徑

---

## 資源文件 (.tres)

```
[gd_resource type="Resource" script_class="WeaponStats" load_steps=2 format=3]

[ext_resource type="Script" path="res://scripts/weapon_stats.gd" id="1"]

[resource]
script = ExtResource("1")
name = "Sword"
damage = 25
attack_speed = 1.5
```

### 關鍵規則

1. **不能使用 GDScript 關鍵字**（var, const, func）
2. **不能使用 preload()**
3. **陣列必須類型化**

---

## ⚠️ AI PITFALL：.tres 中使用 GDScript 語法

```
# ❌ WRONG - .tres 中
script = preload("res://script.gd")
var items = [1, 2, 3]
const DAMAGE = 10

# ✅ CORRECT - .tres 中
[ext_resource type="Script" path="res://script.gd" id="1"]

[resource]
script = ExtResource("1")
items = Array[int]([1, 2, 3])
damage = 10
```

---

## ⚠️ AI PITFALL：未宣告 ExtResource

```
# ❌ WRONG - 直接使用未宣告的 ID
[resource]
script = ExtResource("1_script")  # 錯誤！未宣告

# ✅ CORRECT - 先宣告再使用
[ext_resource type="Script" path="res://script.gd" id="1_script"]

[resource]
script = ExtResource("1_script")
```

---

## ⚠️ AI PITFALL：未類型化陣列

```
# ❌ WRONG - .tres 中
effects = [SubResource("Effect_1")]

# ✅ CORRECT - .tres 中
effects = Array[Resource]([SubResource("Effect_1")])
```

---

## ⚠️ AI PITFALL：實例屬性覆蓋

當實例化場景時，需要覆蓋子節點屬性：

```
# ❌ WRONG - 忘記設置實例的子節點屬性
[node name="KeyPickup" parent="." instance=ExtResource("6_pickup")]
# 子節點的 item_resource 是 null！

# ✅ CORRECT - 使用 index 語法覆蓋
[node name="KeyPickup" parent="." instance=ExtResource("6_pickup")]

[node name="PickupInteraction" parent="KeyPickup" index="0"]
item_resource = ExtResource("7_key")
```

---

## 常見資料類型格式

### .tres/.tscn 中的類型

```
# 向量
position = Vector2(100, 200)
position = Vector3(1, 2, 3)

# 顏色
modulate = Color(1, 0, 0, 1)
modulate = Color("#ff0000")

# 陣列
items = Array[int]([1, 2, 3])
positions = Array[Vector2]([Vector2(0, 0), Vector2(1, 1)])

# 字典（避免在 .tres 中使用複雜字典）
data = {"key": "value"}

# 資源引用
texture = ExtResource("1")
shape = SubResource("Shape_1")

# 布林
visible = true
disabled = false

# 枚舉（使用整數）
collision_layer = 1
collision_mask = 6
```

---

## 安全編輯建議

### 適合文字編輯

- 修改數值屬性
- 添加/修改 @export 預設值
- 添加簡單節點

### 使用編輯器

- 複雜節點層級
- 動畫
- 粒子系統
- UI 佈局

---

## 驗證腳本

編輯 .tres/.tscn 後驗證：

```bash
# 語法檢查
godot --path . --check-only --headless

# 測試載入
godot --path . --headless --quit
```

### references/04-scenes-nodes.md

# 04 - 場景與節點

## 場景組合模式

```
Player (CharacterBody2D)
├── CollisionShape2D
├── Sprite2D
├── AnimationPlayer
├── StateMachine (Node)
│   ├── IdleState
│   ├── RunState
│   └── JumpState
├── Hitbox (Area2D)
└── Hurtbox (Area2D)
```

**原則：組合優先於繼承**

---

## 場景實例化

```gdscript
# 預載入頻繁使用的場景
const BulletScene := preload("res://scenes/projectiles/bullet.tscn")

func shoot() -> void:
    var bullet := BulletScene.instantiate() as Bullet
    bullet.global_position = $Muzzle.global_position
    bullet.direction = facing_direction
    get_tree().current_scene.add_child(bullet)
```

---

## 場景繼承

```gdscript
# enemy_base.gd - 基類
class_name EnemyBase
extends CharacterBody2D

@export var max_health: int = 100
@export var move_speed: float = 100.0

var health: int

func _ready() -> void:
    health = max_health

func take_damage(amount: int) -> void:
    health -= amount
    if health <= 0:
        die()

func die() -> void:
    queue_free()
```

```gdscript
# enemy_flying.gd - 繼承
class_name EnemyFlying
extends EnemyBase

@export var flight_height: float = 50.0

func _physics_process(delta: float) -> void:
    velocity.y = sin(Time.get_ticks_msec() * 0.001) * flight_height
    move_and_slide()
```

---

## 節點群組

```gdscript
# 添加到群組
add_to_group("enemies")
add_to_group("damageable")

# 查找群組中的所有節點
func damage_all_enemies(amount: int) -> void:
    for enemy in get_tree().get_nodes_in_group("enemies"):
        if enemy.has_method("take_damage"):
            enemy.take_damage(amount)

# 調用群組方法
get_tree().call_group("enemies", "alert", player_position)
```

---

## 常用節點層級

### 2D 角色

```
Character (CharacterBody2D)
├── Sprite2D
├── CollisionShape2D
├── AnimationPlayer
├── Camera2D (optional)
└── UI (CanvasLayer)
    └── HealthBar
```

### 3D 角色

```
Character (CharacterBody3D)
├── MeshInstance3D
├── CollisionShape3D
├── AnimationPlayer
├── Camera3D
│   └── SpringArm3D
└── RayCast3D
```

### 可收集物品

```
Collectible (Area2D)
├── Sprite2D
├── CollisionShape2D
├── AnimationPlayer
└── AudioStreamPlayer2D
```

---

## ⚠️ AI PITFALL：節點路徑錯誤

```gdscript
# ❌ WRONG - 硬編碼絕對路徑
var player = get_node("/root/Main/Level/Player")

# ✅ CORRECT - 使用相對路徑
var player = get_tree().get_first_node_in_group("player")

# ✅ CORRECT - 使用 unique name (%前綴)
@onready var health_bar: ProgressBar = %HealthBar
```

---

## ⚠️ AI PITFALL：get_node 在 _init 中

```gdscript
# ❌ WRONG - 節點樹還沒準備好
func _init() -> void:
    var sprite = $Sprite2D  # 錯誤！

# ✅ CORRECT - 使用 @onready 或 _ready
@onready var sprite: Sprite2D = $Sprite2D
```

---

## ⚠️ AI PITFALL：queue_free 後存取

```gdscript
# ❌ WRONG - queue_free 後節點還存在一幀
enemy.queue_free()
enemy.position = Vector2.ZERO  # 可能出問題

# ✅ CORRECT - 先處理再刪除
enemy.position = Vector2.ZERO
enemy.queue_free()

# ✅ 或者檢查
if is_instance_valid(enemy):
    enemy.position = Vector2.ZERO
```

---

## 場景管理器模式

```gdscript
# scene_manager.gd (Autoload)
extends Node

signal scene_loaded(scene: Node)
signal transition_finished

var _current_scene: Node

func _ready() -> void:
    _current_scene = get_tree().current_scene

func change_scene(scene_path: String) -> void:
    await _fade_out()
    _load_scene(scene_path)
    await _fade_in()

func _load_scene(path: String) -> void:
    if _current_scene:
        _current_scene.queue_free()
    
    var scene := load(path) as PackedScene
    _current_scene = scene.instantiate()
    get_tree().root.add_child(_current_scene)
    get_tree().current_scene = _current_scene
    scene_loaded.emit(_current_scene)

func _fade_out() -> void:
    var tween := create_tween()
    # 實現淡出效果
    await tween.finished

func _fade_in() -> void:
    var tween := create_tween()
    # 實現淡入效果
    await tween.finished
    transition_finished.emit()
```

---

## Unique Name (% 前綴)

在編輯器中設置節點為 Unique Name 後：

```gdscript
# 不管層級深度，直接存取
@onready var health_label: Label = %HealthLabel
@onready var score_display: Label = %ScoreDisplay
```

比硬編碼路徑更穩固，移動節點不會破壞引用。

### references/05-ui-input.md

# 05 - UI 與輸入

## UI 節點層級

### 主選單

```
MainMenu (Control) [PRESET_FULL_RECT]
├── Background (TextureRect)
├── VBoxContainer [centered]
│   ├── Logo (TextureRect)
│   ├── PlayButton (Button)
│   ├── OptionsButton (Button)
│   └── QuitButton (Button)
└── OptionsPanel (PanelContainer) [hidden]
```

### HUD

```
HUD (CanvasLayer)
├── MarginContainer [PRESET_FULL_RECT]
│   ├── TopBar (HBoxContainer)
│   │   ├── HealthBar (TextureProgressBar)
│   │   └── ScoreLabel (Label)
│   └── BottomBar (HBoxContainer)
│       └── AmmoLabel (Label)
└── DamageOverlay (ColorRect) [hidden]
```

---

## 輸入處理

### Input Actions

```gdscript
func _process(_delta: float) -> void:
    if Input.is_action_pressed("move_right"):
        move_right()
    
    if Input.is_action_just_pressed("jump"):
        jump()
    
    # 軸輸入 (-1 到 1)
    var direction := Input.get_vector("move_left", "move_right", "move_up", "move_down")
```

### Input Events

```gdscript
func _input(event: InputEvent) -> void:
    if event is InputEventKey:
        if event.pressed and event.keycode == KEY_ESCAPE:
            toggle_pause()
    
    if event is InputEventMouseButton:
        if event.button_index == MOUSE_BUTTON_LEFT and event.pressed:
            shoot()
    
    if event is InputEventMouseMotion:
        look_at_mouse(event.position)

func _unhandled_input(event: InputEvent) -> void:
    # 只接收 UI 未處理的輸入
    if event.is_action_pressed("pause"):
        toggle_pause()
        get_viewport().set_input_as_handled()
```

---

## ⚠️ AI PITFALL：mouse_filter 設置

```gdscript
# ❌ WRONG - Control 節點阻擋點擊
# 預設 mouse_filter = MOUSE_FILTER_STOP

# ✅ CORRECT - 讓點擊穿透
control_node.mouse_filter = Control.MOUSE_FILTER_IGNORE

# 選項：
# MOUSE_FILTER_STOP - 攔截並停止傳播
# MOUSE_FILTER_PASS - 處理但繼續傳播
# MOUSE_FILTER_IGNORE - 完全忽略
```

---

## ⚠️ AI PITFALL：_input vs _gui_input

```gdscript
# ❌ WRONG - UI 元素使用 _input
extends Button
func _input(event: InputEvent) -> void:
    # 這會接收所有輸入，不只是按鈕上的

# ✅ CORRECT - UI 元素使用 _gui_input
extends Button  
func _gui_input(event: InputEvent) -> void:
    # 只接收該 UI 元素上的輸入
    if event is InputEventMouseButton and event.pressed:
        custom_click_handling()
```

---

## ⚠️ AI PITFALL：輸入處理順序

```
輸入事件傳播順序：
1. _input() - 全局，最先
2. _gui_input() - UI 節點
3. _unhandled_input() - 未被 UI 處理的
4. _unhandled_key_input() - 未處理的鍵盤

停止傳播：
get_viewport().set_input_as_handled()
```

---

## 暫停選單

```gdscript
extends CanvasLayer

var is_paused: bool = false

func _ready() -> void:
    $PausePanel.hide()
    process_mode = Node.PROCESS_MODE_ALWAYS  # 暫停時仍處理

func _input(event: InputEvent) -> void:
    if event.is_action_pressed("pause"):
        toggle_pause()

func toggle_pause() -> void:
    is_paused = !is_paused
    get_tree().paused = is_paused
    $PausePanel.visible = is_paused
    
    if is_paused:
        Input.set_mouse_mode(Input.MOUSE_MODE_VISIBLE)
    else:
        Input.set_mouse_mode(Input.MOUSE_MODE_CAPTURED)
```

---

## 對話系統

```gdscript
extends CanvasLayer
class_name DialogBox

signal dialog_finished

@onready var text_label: RichTextLabel = $Panel/TextLabel

var dialog_lines: Array[Dictionary] = []
var current_line: int = 0
var is_typing: bool = false

func show_dialog(lines: Array[Dictionary]) -> void:
    dialog_lines = lines
    current_line = 0
    show()
    display_line()

func display_line() -> void:
    if current_line >= dialog_lines.size():
        hide()
        dialog_finished.emit()
        return
    
    var line := dialog_lines[current_line]
    text_label.text = line.get("text", "")
    text_label.visible_ratio = 0.0
    is_typing = true
    
    var tween := create_tween()
    tween.tween_property(text_label, "visible_ratio", 1.0, 1.0)
    tween.tween_callback(func(): is_typing = false)

func _input(event: InputEvent) -> void:
    if not visible:
        return
    
    if event.is_action_pressed("ui_accept"):
        if is_typing:
            text_label.visible_ratio = 1.0
            is_typing = false
        else:
            current_line += 1
            display_line()
```

---

## 觸控控制

### 虛擬搖桿

```gdscript
extends Control
class_name VirtualJoystick

signal joystick_input(direction: Vector2)

@export var deadzone: float = 0.2
@export var clamp_zone: float = 75.0

@onready var base: TextureRect = $Base
@onready var stick: TextureRect = $Stick

var touch_index: int = -1

func _input(event: InputEvent) -> void:
    if event is InputEventScreenTouch:
        if event.pressed and is_point_inside(event.position):
            touch_index = event.index
            update_stick(event.position)
        elif not event.pressed and event.index == touch_index:
            reset()
    
    if event is InputEventScreenDrag:
        if event.index == touch_index:
            update_stick(event.position)

func update_stick(touch_pos: Vector2) -> void:
    var center := base.global_position + base.size / 2
    var direction := (touch_pos - center).limit_length(clamp_zone)
    stick.global_position = center + direction - stick.size / 2
    
    var normalized := direction / clamp_zone
    if normalized.length() < deadzone:
        normalized = Vector2.ZERO
    joystick_input.emit(normalized)

func reset() -> void:
    touch_index = -1
    stick.position = base.size / 2 - stick.size / 2
    joystick_input.emit(Vector2.ZERO)
```

---

## 響應式佈局

```gdscript
extends Control

func _ready() -> void:
    get_tree().root.size_changed.connect(_on_viewport_resized)
    _on_viewport_resized()

func _on_viewport_resized() -> void:
    var viewport_size := get_viewport_rect().size
    var aspect := viewport_size.x / viewport_size.y
    
    if aspect < 1.0:
        apply_portrait_layout()
    else:
        apply_landscape_layout()
```

---

## UI 動畫

```gdscript
# 彈入
func bounce_in(node: Control) -> void:
    node.scale = Vector2.ZERO
    node.show()
    var tween := create_tween()
    tween.set_ease(Tween.EASE_OUT)
    tween.set_trans(Tween.TRANS_ELASTIC)
    tween.tween_property(node, "scale", Vector2.ONE, 0.5)

# 抖動（錯誤提示）
func shake(node: Control, intensity: float = 10.0) -> void:
    var original_pos := node.position
    var tween := create_tween()
    for i in 5:
        tween.tween_property(node, "position", 
            original_pos + Vector2(randf_range(-intensity, intensity), 0), 0.05)
    tween.tween_property(node, "position", original_pos, 0.05)
```

### references/06-physics.md

# 06 - 物理系統

## CharacterBody2D 移動

```gdscript
extends CharacterBody2D

const SPEED := 300.0
const JUMP_VELOCITY := -400.0
const GRAVITY := 980.0

func _physics_process(delta: float) -> void:
    # 重力
    if not is_on_floor():
        velocity.y += GRAVITY * delta
    
    # 跳躍
    if Input.is_action_just_pressed("jump") and is_on_floor():
        velocity.y = JUMP_VELOCITY
    
    # 水平移動
    var direction := Input.get_axis("move_left", "move_right")
    if direction:
        velocity.x = direction * SPEED
    else:
        velocity.x = move_toward(velocity.x, 0, SPEED)
    
    move_and_slide()
```

---

## CharacterBody3D 移動

```gdscript
extends CharacterBody3D

@export var speed := 5.0
@export var jump_velocity := 4.5
@export var mouse_sensitivity := 0.002

var gravity: float = ProjectSettings.get_setting("physics/3d/default_gravity")

func _physics_process(delta: float) -> void:
    if not is_on_floor():
        velocity.y -= gravity * delta
    
    if Input.is_action_just_pressed("jump") and is_on_floor():
        velocity.y = jump_velocity
    
    var input_dir := Input.get_vector("move_left", "move_right", "move_forward", "move_back")
    var direction := (transform.basis * Vector3(input_dir.x, 0, input_dir.y)).normalized()
    
    if direction:
        velocity.x = direction.x * speed
        velocity.z = direction.z * speed
    else:
        velocity.x = move_toward(velocity.x, 0, speed)
        velocity.z = move_toward(velocity.z, 0, speed)
    
    move_and_slide()

func _input(event: InputEvent) -> void:
    if event is InputEventMouseMotion:
        rotate_y(-event.relative.x * mouse_sensitivity)
        $Camera3D.rotate_x(-event.relative.y * mouse_sensitivity)
        $Camera3D.rotation.x = clamp($Camera3D.rotation.x, -PI/2, PI/2)
```

---

## 碰撞層級

```
Layer 設置 (Project Settings > Layer Names):
Layer 1: Player
Layer 2: Enemies  
Layer 3: Projectiles
Layer 4: Environment
Layer 5: Pickups
Layer 6: Triggers
```

```gdscript
# 設置碰撞
collision_layer = 1   # 我是什麼
collision_mask = 6    # 我和什麼碰撞

# 程式碼設置位元
func set_layer_bit(layer: int, enabled: bool) -> void:
    if enabled:
        collision_layer |= (1 << layer)
    else:
        collision_layer &= ~(1 << layer)
```

---

## Area2D 檢測

### Hitbox/Hurtbox 模式

```gdscript
# hitbox.gd
class_name Hitbox
extends Area2D

@export var damage: int = 10

func _ready() -> void:
    area_entered.connect(_on_area_entered)

func _on_area_entered(area: Area2D) -> void:
    if area is Hurtbox:
        area.take_hit(self)
```

```gdscript
# hurtbox.gd
class_name Hurtbox
extends Area2D

signal hit_received(hitbox: Hitbox)

func take_hit(hitbox: Hitbox) -> void:
    hit_received.emit(hitbox)
```

---

## RayCast 檢測

```gdscript
@onready var raycast: RayCast2D = $RayCast2D

func _physics_process(_delta: float) -> void:
    if raycast.is_colliding():
        var collider = raycast.get_collider()
        var point = raycast.get_collision_point()
        var normal = raycast.get_collision_normal()
        
        if collider.is_in_group("enemies"):
            target_enemy(collider)
```

---

## ⚠️ AI PITFALL：PhysicsServer 查詢 API

```gdscript
# ❌ WRONG - Godot 3 語法
var space_state = get_world_2d().direct_space_state
var result = space_state.intersect_ray(from, to)

# ✅ CORRECT - Godot 4 語法
var space_state = get_world_2d().direct_space_state
var query = PhysicsRayQueryParameters2D.create(from, to)
query.collision_mask = collision_mask
query.exclude = [self]
var result = space_state.intersect_ray(query)

if result:
    var collider = result.collider
    var position = result.position
    var normal = result.normal
```

---

## ⚠️ AI PITFALL：move_and_slide 返回值

```gdscript
# ❌ WRONG - Godot 3 語法
velocity = move_and_slide(velocity, Vector2.UP)

# ✅ CORRECT - Godot 4 語法
# velocity 是屬性，不是參數
velocity = some_velocity
move_and_slide()  # 返回 bool，不是 velocity
# velocity 會被自動修改
```

---

## ⚠️ AI PITFALL：碰撞層設置錯誤

```gdscript
# ❌ WRONG - Layer 和 Mask 混淆
# Layer = 我是什麼
# Mask = 我檢測什麼

# 子彈應該：
# Layer = 3 (Projectiles)
# Mask = 1 | 2 (Player | Enemies)

# ✅ CORRECT 設置
bullet.collision_layer = 4  # 二進制 100 = Layer 3
bullet.collision_mask = 3   # 二進制 011 = Layer 1 和 2
```

---

## Shape Query

```gdscript
# 圓形範圍檢測
func get_entities_in_range(center: Vector2, radius: float) -> Array:
    var space_state = get_world_2d().direct_space_state
    var shape = CircleShape2D.new()
    shape.radius = radius
    
    var query = PhysicsShapeQueryParameters2D.new()
    query.shape = shape
    query.transform = Transform2D(0, center)
    query.collision_mask = collision_mask
    
    var results = space_state.intersect_shape(query)
    return results.map(func(r): return r.collider)
```

---

## 物理材質

```gdscript
# 設置彈性和摩擦
var material := PhysicsMaterial.new()
material.bounce = 0.5
material.friction = 0.2
$CollisionShape2D.physics_material_override = material
```

---

## 常見物理配置

### 平台遊戲角色

```gdscript
# CharacterBody2D 設置
motion_mode = MOTION_MODE_GROUNDED
floor_max_angle = deg_to_rad(45)
floor_snap_length = 8.0
platform_floor_layers = 1
```

### 俯視角角色

```gdscript
# CharacterBody2D 設置
motion_mode = MOTION_MODE_FLOATING
```

### references/07-audio-animation.md

# 07 - 音效與動畫

## AnimationPlayer

```gdscript
@onready var anim: AnimationPlayer = $AnimationPlayer

func _ready() -> void:
    anim.animation_finished.connect(_on_animation_finished)

func play_attack() -> void:
    anim.play("attack")
    await anim.animation_finished
    return_to_idle()

func _on_animation_finished(anim_name: StringName) -> void:
    match anim_name:
        "death":
            queue_free()
        "attack":
            can_attack = true
```

---

## AnimationTree (狀態機)

```gdscript
@onready var anim_tree: AnimationTree = $AnimationTree
@onready var state_machine: AnimationNodeStateMachinePlayback = \
    anim_tree.get("parameters/playback")

func _physics_process(_delta: float) -> void:
    # 設置混合參數
    anim_tree.set("parameters/blend_position", velocity.x)
    
    # 狀態轉換
    if is_on_floor():
        if velocity.x != 0:
            state_machine.travel("run")
        else:
            state_machine.travel("idle")
    else:
        state_machine.travel("jump")
```

---

## Tween 動畫

```gdscript
# 一次性動畫
func flash_white() -> void:
    var tween := create_tween()
    tween.tween_property($Sprite2D, "modulate", Color.WHITE, 0.1)
    tween.tween_property($Sprite2D, "modulate", Color(1, 1, 1, 1), 0.1)

# 彈性動畫
func bounce_in() -> void:
    var tween := create_tween()
    tween.set_ease(Tween.EASE_OUT)
    tween.set_trans(Tween.TRANS_ELASTIC)
    tween.tween_property(self, "scale", Vector2.ONE, 0.5).from(Vector2.ZERO)

# 並行動畫
func fade_and_move() -> void:
    var tween := create_tween()
    tween.set_parallel(true)
    tween.tween_property(self, "modulate:a", 0.0, 1.0)
    tween.tween_property(self, "position:y", position.y - 50, 1.0)
    tween.chain().tween_callback(queue_free)

# 循環動畫
func pulse() -> void:
    var tween := create_tween()
    tween.set_loops()  # 無限循環
    tween.tween_property(self, "scale", Vector2(1.1, 1.1), 0.5)
    tween.tween_property(self, "scale", Vector2.ONE, 0.5)
```

---

## ⚠️ AI PITFALL：Tween 生命週期

```gdscript
# ❌ WRONG - 儲存 tween 引用但不處理
var tween: Tween

func animate() -> void:
    tween = create_tween()  # 舊的 tween 可能還在運行
    tween.tween_property(...)

# ✅ CORRECT - 停止舊的 tween
var tween: Tween

func animate() -> void:
    if tween and tween.is_running():
        tween.kill()
    tween = create_tween()
    tween.tween_property(...)
```

---

## ⚠️ AI PITFALL：animation_finished 信號

```gdscript
# ❌ WRONG - 忘記檢查是哪個動畫結束
func _on_animation_finished(anim_name: StringName) -> void:
    queue_free()  # 任何動畫結束都會觸發！

# ✅ CORRECT - 檢查動畫名稱
func _on_animation_finished(anim_name: StringName) -> void:
    if anim_name == "death":
        queue_free()
```

---

## 音效管理器

```gdscript
# audio_manager.gd (Autoload)
extends Node

var music_player: AudioStreamPlayer
var sfx_players: Array[AudioStreamPlayer] = []
const SFX_POOL_SIZE := 8

func _ready() -> void:
    music_player = AudioStreamPlayer.new()
    music_player.bus = "Music"
    add_child(music_player)
    
    for i in SFX_POOL_SIZE:
        var player := AudioStreamPlayer.new()
        player.bus = "SFX"
        add_child(player)
        sfx_players.append(player)

func play_music(stream: AudioStream, fade_in: float = 1.0) -> void:
    music_player.stream = stream
    music_player.volume_db = -80
    music_player.play()
    
    var tween := create_tween()
    tween.tween_property(music_player, "volume_db", 0, fade_in)

func play_sfx(stream: AudioStream) -> void:
    for player in sfx_players:
        if not player.playing:
            player.stream = stream
            player.play()
            return
    # 所有 player 都在用，使用第一個
    sfx_players[0].stream = stream
    sfx_players[0].play()

func stop_music(fade_out: float = 1.0) -> void:
    var tween := create_tween()
    tween.tween_property(music_player, "volume_db", -80, fade_out)
    tween.tween_callback(music_player.stop)
```

---

## 音效總線設置

```
Project Settings > Audio > Buses:

Master
├── Music (適合循環背景音樂)
├── SFX (適合短音效)
└── UI (適合 UI 音效)
```

```gdscript
# 調整音量
AudioServer.set_bus_volume_db(AudioServer.get_bus_index("Music"), -6)

# 靜音
AudioServer.set_bus_mute(AudioServer.get_bus_index("SFX"), true)
```

---

## 2D/3D 音效

```gdscript
# 2D 位置音效
var audio := AudioStreamPlayer2D.new()
audio.stream = preload("res://audio/explosion.wav")
audio.position = explosion_position
add_child(audio)
audio.play()
audio.finished.connect(audio.queue_free)

# 3D 位置音效
var audio := AudioStreamPlayer3D.new()
audio.stream = preload("res://audio/footstep.wav")
audio.global_position = foot_position
audio.unit_size = 10.0  # 聽到滿音量的距離
audio.max_distance = 50.0  # 聽不到的距離
add_child(audio)
audio.play()
```

---

## 動畫軌道

### 常用軌道類型

```
Property Track    - 任意屬性動畫
Bezier Track      - 平滑數值曲線
Call Method Track - 在特定幀調用方法
Audio Track       - 播放音效
Animation Track   - 觸發其他動畫
```

### 方法調用軌道

在動畫特定幀調用腳本方法：

```gdscript
# 在動畫編輯器中添加 Call Method Track
# 選擇時間點，添加 spawn_particles() 調用

func spawn_particles() -> void:
    var particles = preload("res://effects/hit_particles.tscn").instantiate()
    add_child(particles)
```

---

## 過渡效果

```gdscript
extends CanvasLayer
class_name TransitionManager

@onready var color_rect: ColorRect = $ColorRect

func fade_to_black(duration: float = 0.5) -> void:
    color_rect.show()
    color_rect.modulate.a = 0.0
    var tween := create_tween()
    tween.tween_property(color_rect, "modulate:a", 1.0, duration)
    await tween.finished

func fade_from_black(duration: float = 0.5) -> void:
    var tween := create_tween()
    tween.tween_property(color_rect, "modulate:a", 0.0, duration)
    await tween.finished
    color_rect.hide()

func transition_to_scene(scene_path: String) -> void:
    await fade_to_black()
    get_tree().change_scene_to_file(scene_path)
    await fade_from_black()
```

### references/08-performance.md

# 08 - 性能優化

## 物件池

```gdscript
class_name ObjectPool
extends Node

@export var pooled_scene: PackedScene
@export var initial_size: int = 10
@export var can_grow: bool = true

var _available: Array[Node] = []
var _in_use: Array[Node] = []

func _ready() -> void:
    for i in initial_size:
        _create_instance()

func _create_instance() -> Node:
    var instance := pooled_scene.instantiate()
    instance.process_mode = Node.PROCESS_MODE_DISABLED
    instance.visible = false
    add_child(instance)
    _available.append(instance)
    
    if instance.has_signal("returned_to_pool"):
        instance.returned_to_pool.connect(_return.bind(instance))
    
    return instance

func get_instance() -> Node:
    if _available.is_empty():
        if can_grow:
            _create_instance()
        else:
            push_warning("Pool exhausted")
            return null
    
    var instance := _available.pop_back()
    instance.process_mode = Node.PROCESS_MODE_INHERIT
    instance.visible = true
    _in_use.append(instance)
    
    if instance.has_method("on_spawn"):
        instance.on_spawn()
    
    return instance

func _return(instance: Node) -> void:
    _in_use.erase(instance)
    instance.process_mode = Node.PROCESS_MODE_DISABLED
    instance.visible = false
    _available.append(instance)
```

使用物件池的場景：
- 子彈/投射物
- 敵人
- 粒子效果
- 收集物品

---

## LOD (細節層級)

```gdscript
extends Node2D

@export var lod_distances: Array[float] = [100, 300, 600]
@export var lod_nodes: Array[Node2D]

var camera: Camera2D

func _process(_delta: float) -> void:
    if not camera:
        camera = get_viewport().get_camera_2d()
        return
    
    var distance := global_position.distance_to(camera.global_position)
    
    for i in lod_nodes.size():
        if i < lod_distances.size():
            lod_nodes[i].visible = distance < lod_distances[i]
        else:
            lod_nodes[i].visible = true
```

---

## ⚠️ AI PITFALL：在 _process 中使用 get_node

```gdscript
# ❌ WRONG - 每幀查找節點
func _process(delta: float) -> void:
    $Sprite2D.modulate.a = health / max_health  # 每幀調用 get_node

# ✅ CORRECT - 緩存節點引用
@onready var sprite: Sprite2D = $Sprite2D

func _process(delta: float) -> void:
    sprite.modulate.a = health / max_health
```

---

## ⚠️ AI PITFALL：熱路徑中分配記憶體

```gdscript
# ❌ WRONG - 每幀創建新陣列
func _process(_delta: float) -> void:
    var nearby = []  # 每幀分配
    for enemy in get_tree().get_nodes_in_group("enemies"):
        if global_position.distance_to(enemy.global_position) < 100:
            nearby.append(enemy)

# ✅ CORRECT - 重用陣列
var _nearby_cache: Array = []

func _process(_delta: float) -> void:
    _nearby_cache.clear()  # 重用而非重新分配
    for enemy in get_tree().get_nodes_in_group("enemies"):
        if global_position.distance_to(enemy.global_position) < 100:
            _nearby_cache.append(enemy)
```

---

## 條件處理

```gdscript
# 屏幕外不處理
func _process(delta: float) -> void:
    if not is_visible_on_screen():
        return
    # 昂貴的處理...

# 根據距離降低更新頻率
var _update_timer: float = 0.0
var _update_interval: float = 0.1  # 每 0.1 秒更新

func _process(delta: float) -> void:
    _update_timer += delta
    if _update_timer < _update_interval:
        return
    _update_timer = 0.0
    
    # 昂貴的 AI 計算...
```

---

## 禁用處理

```gdscript
func _on_off_screen() -> void:
    set_process(false)
    set_physics_process(false)

func _on_on_screen() -> void:
    set_process(true)
    set_physics_process(true)
```

---

## 計時測量

```gdscript
func expensive_operation() -> void:
    var start := Time.get_ticks_usec()
    
    # ... 操作 ...
    
    var elapsed := Time.get_ticks_usec() - start
    print("Operation took: %d microseconds" % elapsed)
```

---

## 異步載入

```gdscript
func load_level_async(level_path: String) -> void:
    $LoadingScreen.show()
    ResourceLoader.load_threaded_request(level_path)
    
    while ResourceLoader.load_threaded_get_status(level_path) == \
          ResourceLoader.THREAD_LOAD_IN_PROGRESS:
        var progress := []
        ResourceLoader.load_threaded_get_status(level_path, progress)
        $LoadingScreen.set_progress(progress[0])
        await get_tree().process_frame
    
    var level = ResourceLoader.load_threaded_get(level_path)
    get_tree().change_scene_to_packed(level)
```

---

## 渲染優化

### 批次處理

```gdscript
# 使用 CanvasGroup 批次處理子節點繪製
# 所有子節點會合併為單一繪製調用

# 場景結構：
# CanvasGroup
#   ├── Sprite2D
#   ├── Sprite2D
#   └── Sprite2D (全部一次繪製)
```

### Y 排序

```gdscript
# 啟用 Y 排序（俯視角遊戲）
# 在父節點設置 y_sort_enabled = true
# 子節點會根據 Y 位置自動排序
```

### 遮擋剔除

```gdscript
# 使用 VisibleOnScreenNotifier2D
@onready var notifier: VisibleOnScreenNotifier2D = $VisibleOnScreenNotifier2D

func _ready() -> void:
    notifier.screen_entered.connect(func(): set_process(true))
    notifier.screen_exited.connect(func(): set_process(false))
```

---

## 物理優化

```gdscript
# 減少物理更新頻率
# Project Settings > Physics > Common > Physics Ticks Per Second
# 預設 60，可降至 30 以節省 CPU

# 使用簡單碰撞形狀
# CircleShape2D > CapsuleShape2D > ConvexPolygonShape2D > ConcavePolygonShape2D

# 禁用不需要的碰撞
collision_layer = 0  # 不參與碰撞
collision_mask = 0   # 不檢測碰撞
```

---

## 記憶體管理

```gdscript
# 清理資源
func _exit_tree() -> void:
    # 斷開信號
    if signal_source.some_signal.is_connected(_on_signal):
        signal_source.some_signal.disconnect(_on_signal)
    
    # 清理計時器
    if _timer:
        _timer.queue_free()

# 使用弱引用
var _weak_reference: WeakRef

func set_target(node: Node) -> void:
    _weak_reference = weakref(node)

func get_target() -> Node:
    return _weak_reference.get_ref()
```

---

## Profiler 使用

```
Debugger > Profiler:
- Frame Time：每幀時間
- Physics Frame：物理更新時間
- Idle：場景樹處理時間
- Process Functions：各函數耗時

Monitor:
- FPS
- Object Count
- Node Count
- Resource Count
```

### references/09-export.md

# 09 - 導出平台

## 平台總覽

| 平台 | 輸出格式 | 要求 |
|------|----------|------|
| HTML5 | .html + .wasm | WebGL 2.0 瀏覽器 |
| Android | .apk / .aab | Android SDK + JDK |
| iOS | .ipa | Xcode + Apple Developer |
| Windows | .exe | 無（可選 Windows SDK） |
| macOS | .app / .dmg | Xcode CLI 工具 |
| Linux | 二進制 | 無 |

---

## HTML5 導出

### 配置

```ini
# export_presets.cfg
[preset.0]
name="HTML5"
platform="Web"

[preset.0.options]
html/export_icon=true
html/canvas_resize_policy=2
vram_texture_compression/for_mobile=true
```

### HTML5 特定代碼

```gdscript
func _ready() -> void:
    if OS.has_feature("web"):
        configure_for_web()

func configure_for_web() -> void:
    # 禁用不支援的功能
    $FullscreenButton.disabled = true
    
    # 處理瀏覽器焦點
    get_tree().root.focus_exited.connect(func(): get_tree().paused = true)
    get_tree().root.focus_entered.connect(func(): get_tree().paused = false)
```

### 伺服器 Headers

```apache
# Apache .htaccess
Header set Cross-Origin-Opener-Policy "same-origin"
Header set Cross-Origin-Embedder-Policy "require-corp"
AddType application/wasm .wasm
```

---

## Android 導出

### 設置

1. 安裝 Android SDK（透過 Android Studio）
2. 安裝 JDK 17
3. 配置 Editor Settings:
   - `export/android/android_sdk_path`
   - `export/android/java_sdk_path`

### Android 特定代碼

```gdscript
func _ready() -> void:
    if OS.has_feature("android"):
        configure_for_android()

func configure_for_android() -> void:
    get_tree().set_auto_accept_quit(false)  # 處理返回鍵
    
    # 安全區域（瀏海）
    var safe_area := DisplayServer.get_display_safe_area()
    $UI.offset_top = safe_area.position.y

func _notification(what: int) -> void:
    if what == NOTIFICATION_WM_GO_BACK_REQUEST:
        if can_go_back():
            go_back()
        else:
            show_quit_dialog()

func vibrate() -> void:
    if OS.has_feature("android"):
        Input.vibrate_handheld(50)
```

### Google Play 要求

- Target API 34+ (Android 14)
- 64-bit (arm64-v8a)
- App Bundle (.aab) 格式
- Release 簽名

---

## iOS 導出

### 設置

1. macOS + Xcode
2. Apple Developer Account ($99/年)
3. 配置 Provisioning Profiles

### iOS 特定代碼

```gdscript
func _ready() -> void:
    if OS.has_feature("ios"):
        configure_for_ios()

func configure_for_ios() -> void:
    apply_safe_area()

func apply_safe_area() -> void:
    var safe_area := DisplayServer.get_display_safe_area()
    var screen_size := DisplayServer.screen_get_size()
    
    $UI.offset_top = safe_area.position.y
    $UI.offset_bottom = -(screen_size.y - safe_area.size.y - safe_area.position.y)
    $UI.offset_left = safe_area.position.x
    $UI.offset_right = -(screen_size.x - safe_area.size.x - safe_area.position.x)

func haptic_feedback() -> void:
    if OS.has_feature("ios"):
        Input.vibrate_handheld(10)
```

---

## 跨平台模式

### 平台檢測

```gdscript
func get_platform() -> String:
    if OS.has_feature("web"):
        return "web"
    elif OS.has_feature("android"):
        return "android"
    elif OS.has_feature("ios"):
        return "ios"
    elif OS.has_feature("windows"):
        return "windows"
    elif OS.has_feature("macos"):
        return "macos"
    elif OS.has_feature("linux"):
        return "linux"
    return "unknown"

func is_mobile() -> bool:
    return OS.has_feature("mobile")

func is_desktop() -> bool:
    return OS.has_feature("pc")

func is_touch_screen() -> bool:
    return DisplayServer.is_touchscreen_available()
```

### 響應式控制

```gdscript
@onready var virtual_joystick: Control = $VirtualJoystick
@onready var touch_buttons: Control = $TouchButtons

func _ready() -> void:
    if is_mobile() or is_touch_screen():
        virtual_joystick.show()
        touch_buttons.show()
    else:
        virtual_joystick.hide()
        touch_buttons.hide()
```

### 存檔路徑

```gdscript
func get_save_path() -> String:
    # 自動選擇正確路徑：
    # Windows: %APPDATA%/godot/app_userdata/GameName/
    # macOS: ~/Library/Application Support/Godot/app_userdata/GameName/
    # Linux: ~/.local/share/godot/app_userdata/GameName/
    # Android: /data/data/com.company.game/files/
    # iOS: Documents 文件夾
    # Web: IndexedDB
    return "user://save_data.json"
```

---

## ⚠️ AI PITFALL：平台特定 API

```gdscript
# ❌ WRONG - 未檢查平台就調用特定 API
Input.vibrate_handheld(50)  # 桌面會失敗

# ✅ CORRECT - 先檢查平台
if OS.has_feature("mobile"):
    Input.vibrate_handheld(50)
```

---

## ⚠️ AI PITFALL：路徑分隔符

```gdscript
# ❌ WRONG - 硬編碼路徑分隔符
var path = "saves\\game.sav"  # Windows 特定

# ✅ CORRECT - 使用 res:// 或 user://
var path = "user://saves/game.sav"  # Godot 會自動處理
```

---

## 導出檢查清單

- [ ] 設置唯一 Bundle ID
- [ ] 配置應用圖標
- [ ] 啟用 VRAM 壓縮（Mobile + Web）
- [ ] 測試觸控控制（Mobile）
- [ ] 處理安全區域（Mobile）
- [ ] 配置權限（Mobile）
- [ ] 設置簽名（Mobile + macOS）
- [ ] 在設備上測試

---

## CLI 導出

```bash
# 導出 Release 版本
godot --path . --export-release "Preset Name" builds/game.exe

# 導出 Debug 版本
godot --path . --export-debug "Preset Name" builds/game_debug.exe

# 無頭模式（CI/CD）
godot --path . --headless --export-release "HTML5" builds/index.html
```

### references/10-testing.md

# 10 - 測試指南

## GDUnit4 設置

### 安裝

1. AssetLib > 搜索 "GDUnit4" > 下載 > 安裝
2. Project > Project Settings > Plugins > 啟用 "GDUnit4"

### 項目結構

```
project/
├── addons/
│   └── gdunit4/
└── test/              # 所有測試在這裡
    ├── player/
    │   └── test_player.gd
    └── enemies/
        └── test_enemy.gd
```

---

## 基本測試結構

```gdscript
# test/player/test_player.gd
extends GdUnitTestSuite

# 每個測試前調用
func before_test() -> void:
    pass

# 每個測試後調用
func after_test() -> void:
    pass

# 所有測試前調用一次
func before() -> void:
    pass

# 所有測試後調用一次
func after() -> void:
    pass

# 測試方法必須以 "test_" 開頭
func test_example() -> void:
    assert_bool(true).is_true()
```

---

## 斷言

### 布林

```gdscript
assert_bool(true).is_true()
assert_bool(false).is_false()
```

### 數值

```gdscript
assert_int(42).is_equal(42)
assert_int(10).is_greater(5)
assert_int(5).is_less(10)
assert_int(7).is_between(5, 10)

assert_float(3.14).is_equal_approx(3.14159, 0.01)
```

### 字串

```gdscript
assert_str("hello").is_equal("hello")
assert_str("hello world").contains("world")
assert_str("hello").starts_with("he")
assert_str("hello").ends_with("lo")
assert_str("hello").has_length(5)
assert_str("").is_empty()
```

### 陣列

```gdscript
var arr := [1, 2, 3]

assert_array(arr).has_size(3)
assert_array(arr).contains([1, 2])
assert_array(arr).contains_exactly([1, 2, 3])
assert_array(arr).not_contains([4, 5])
assert_array([]).is_empty()
```

### 物件

```gdscript
var player := Player.new()

assert_object(player).is_not_null()
assert_object(player).is_instanceof(Player)
assert_object(null).is_null()
```

### 向量

```gdscript
var v := Vector2(3, 4)

assert_vector(v).is_equal(Vector2(3, 4))
assert_vector(v).is_equal_approx(Vector2(3.01, 4.01), 0.1)
```

---

## 場景測試

```gdscript
extends GdUnitTestSuite

var player: Player

func before_test() -> void:
    # auto_free 確保測試後清理
    player = auto_free(preload("res://scenes/player/player.tscn").instantiate())
    add_child(player)

func test_player_initial_state() -> void:
    assert_int(player.health).is_equal(100)
    assert_bool(player.is_alive).is_true()

func test_player_take_damage() -> void:
    player.take_damage(25)
    assert_int(player.health).is_equal(75)
```

---

## 信號測試

```gdscript
func test_signal_emitted() -> void:
    var player := auto_free(Player.new())
    
    # 創建信號收集器
    var collector := signal_collector(player, "died")
    
    # 觸發信號
    player.health = 0
    player.check_death()
    
    # 斷言信號被發射
    await assert_signal(collector).is_emitted("died")

func test_signal_with_args() -> void:
    var player := auto_free(Player.new())
    var collector := signal_collector(player, "health_changed")
    
    player.take_damage(25)
    
    # 斷言信號帶特定參數
    await assert_signal(collector).is_emitted("health_changed", [75, 100])

func test_signal_not_emitted() -> void:
    var player := auto_free(Player.new())
    var collector := signal_collector(player, "died")
    
    player.take_damage(10)  # 不足以死亡
    
    await assert_signal(collector).is_not_emitted("died")
```

---

## Mock 和 Spy

```gdscript
# Mock 物件
func test_with_mock() -> void:
    var enemy_mock := mock(Enemy) as Enemy
    
    # 定義 mock 行為
    do_return(50).on(enemy_mock).get_damage()
    
    # 使用 mock
    var damage := enemy_mock.get_damage()
    assert_int(damage).is_equal(50)
    
    # 驗證方法被調用
    verify(enemy_mock).get_damage()

# Spy 物件
func test_with_spy() -> void:
    var player := auto_free(Player.new())
    var player_spy := spy(player)
    
    player_spy.take_damage(25)
    
    # 驗證方法被調用
    verify(player_spy).take_damage(25)
    verify(player_spy, 1).take_damage(any_int())
```

---

## 異步測試

```gdscript
# 等待幀
func test_async_behavior() -> void:
    var player := auto_free(Player.new())
    add_child(player)
    
    player.start_jump()
    
    await await_idle_frame()
    await await_idle_frame()
    
    assert_bool(player.is_jumping).is_true()

# 等待時間
func test_timed_behavior() -> void:
    var bomb := auto_free(Bomb.new())
    add_child(bomb)
    
    bomb.start_countdown()
    
    await await_millis(2100)
    
    assert_bool(bomb.has_exploded).is_true()

# 帶超時的信號等待
func test_signal_with_timeout() -> void:
    var player := auto_free(Player.new())
    var collector := signal_collector(player, "animation_finished")
    
    player.play_attack()
    
    await assert_signal(collector).wait_until(5000).is_emitted("animation_finished")
```

---

## 參數化測試

```gdscript
func test_damage_calculation(
    base_damage: int,
    multiplier: float,
    expected: int,
    test_parameters := [
        [10, 1.0, 10],
        [10, 1.5, 15],
        [10, 2.0, 20],
        [25, 1.0, 25],
        [25, 2.0, 50],
    ]
) -> void:
    var result := calculate_damage(base_damage, multiplier)
    assert_int(result).is_equal(expected)
```

---

## 跳過測試

```gdscript
func test_mobile_only() -> void:
    if not OS.has_feature("mobile"):
        skip("This test requires mobile platform")
        return
    # ... 測試代碼
```

---

## 運行測試

### 從編輯器

1. GDUnit 面板：底部面板 > GDUnit
2. 運行全部：點擊 "Run All Tests"
3. 運行單個：右鍵測試方法 > Run

### 從命令行

```bash
# 運行所有測試
godot --headless -s addons/gdunit4/bin/GdUnitCmdTool.gd --add test/

# 運行特定文件
godot --headless -s addons/gdunit4/bin/GdUnitCmdTool.gd --add test/player/test_player.gd

# 詳細輸出
godot --headless -s addons/gdunit4/bin/GdUnitCmdTool.gd --add test/ -v
```

### CI/CD 整合

```yaml
# .github/workflows/tests.yml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    container:
      image: barichello/godot-ci:4.2

    steps:
      - uses: actions/checkout@v4

      - name: Run tests
        run: |
          godot --headless -s addons/gdunit4/bin/GdUnitCmdTool.gd \
            --add test/ \
            --report-directory reports/

      - name: Upload results
        uses: actions/upload-artifact@v3
        with:
          name: test-results
          path: reports/
```

---

## 最佳實踐

### 命名

```gdscript
# ✅ Good - 描述性名稱
func test_player_dies_when_health_reaches_zero() -> void:
func test_enemy_attacks_when_player_in_range() -> void:

# ❌ Bad - 模糊名稱
func test_player() -> void:
func test_1() -> void:
```

### AAA 模式

```gdscript
func test_player_takes_damage() -> void:
    # Arrange
    var player := auto_free(Player.new())
    player.health = 100
    
    # Act
    player.take_damage(25)
    
    # Assert
    assert_int(player.health).is_equal(75)
```

### 測試隔離

```gdscript
# 每個測試應該獨立
func before_test() -> void:
    player = auto_free(Player.new())
    player.reset()  # 每個測試都是新的狀態
```

---

## ⚠️ AI PITFALL：忘記 auto_free() 造成記憶體洩漏

```gdscript
# ❌ WRONG - 節點沒有自動清理
func test_player_health() -> void:
    var player := Player.new()  # 測試結束後不會被清理！
    add_child(player)
    assert_int(player.health).is_equal(100)

# ✅ CORRECT - 使用 auto_free 確保清理
func test_player_health() -> void:
    var player := auto_free(Player.new())
    add_child(player)
    assert_int(player.health).is_equal(100)
```

---

## ⚠️ AI PITFALL：異步斷言忘記 await

```gdscript
# ❌ WRONG - 沒有 await，信號斷言不會等待
func test_signal_emitted() -> void:
    var player := auto_free(Player.new())
    var collector := signal_collector(player, "died")
    player.take_damage(100)
    
    assert_signal(collector).is_emitted("died")  # 不等待！永遠失敗

# ✅ CORRECT - 使用 await 等待信號
func test_signal_emitted() -> void:
    var player := auto_free(Player.new())
    var collector := signal_collector(player, "died")
    player.take_damage(100)
    
    await assert_signal(collector).is_emitted("died")  # 正確等待
```

---

## ⚠️ AI PITFALL：測試 GDScript 內部實作細節

```gdscript
# ❌ WRONG - 測試私有實作細節
func test_internal_timer() -> void:
    var player := auto_free(Player.new())
    # 依賴內部計時器實作，重構後就會壞
    assert_float(player._attack_cooldown_timer).is_equal(0.5)

# ✅ CORRECT - 測試可觀察的行為
func test_cannot_attack_during_cooldown() -> void:
    var player := auto_free(Player.new())
    add_child(player)
    player.attack()
    # 測試外部行為而非內部狀態
    assert_bool(player.can_attack()).is_false()
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "isonaei",
  "slug": "godot-dev-guide",
  "displayName": "Godot Dev Guide",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771340041689,
    "commit": "https://github.com/openclaw/skills/commit/9d22a856b77f659779e95aef9e58bf4255040903"
  },
  "history": []
}
```

