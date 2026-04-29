---
name: mindcore
description: >
  Biomimetic emotional mind engine for AI Agents. Provides human-like emotional
  responses through a 5-layer neural conduction pipeline (L0 Stochastic Noise →
  L1 Sensor Perception → L2 Subconscious Impulses → L3 Personality Gate →
  L4 Decision Output) plus 5 psychodynamic patches. Fully decoupled from any
  LLM — runs locally on CPU with pure Python. Simulates 150 daily impulses
  across 9 categories with circadian rhythms, mood modulation, and short-term
  memory influence.
---

# MindCore — Biomimetic Subconscious Engine

> Give your AI agent autonomous thoughts, emotions, and spontaneous impulses.

## What It Does

MindCore is a standalone background daemon that simulates a **subconscious
mind**. It rolls dice every second, modeling the random emergence of thoughts
like *"I want milk tea"*, *"I'm bored"*, or *"I suddenly want to chat"*.

When a thought's probability accumulates past the firing threshold, the engine
outputs a JSON signal telling your AI Agent: **"I have something to say."**

## Architecture

```
Layer 0: Noise Generators (3000 nodes)
    ├── Pink Noise (1/f, long-range correlation)
    ├── Ornstein-Uhlenbeck (physiological baseline)
    ├── Hawkes Process (emotional chain reaction)
    └── Markov Chain (attention drift)
         ↓
Layer 1: Sensor Layer (150 sensors)
    ├── Body State (hunger/fatigue/bio-rhythms)
    ├── Environment (time/weather/noise)
    └── Social Context (interaction/neglect)
         ↓
Layer 2: Impulse Emergence (150 impulse nodes)
    ├── Synapse Matrix (sensor → impulse mapping)
    ├── Sigmoid Probability + Mood Modulation
    └── Dice Roll → Random Firing
         ↓
Layer 3: Personality Gate (Softmax Sampling)
    ├── Learnable Personality Weights
    └── Short-Term Memory Topic Boost
         ↓
Layer 4: Output Template → JSON signal
```

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Start the engine
python main.py
```

Requires Python 3.8+. On first run, automatically downloads `all-MiniLM-L6-v2`
local NLP model (~80MB) for synapse matrix generation.

## Key Features

- **150 Daily Impulses** across 9 categories (food, social, entertainment, etc.)
- **Stochastic, Not Scheduled** — Pink Noise + Hawkes Process + Sigmoid probability
- **Circadian Rhythms** — real clock-driven hunger/thirst/sleep cycles
- **Short-Term Memory** — 5-slot FIFO buffer with 2-hour exponential decay
- **Mood Baseline** — continuous valence modulation of impulse probability
- **Tunable Frequency** — single `BURST_BASE_OFFSET` parameter controls activity

## Integration

MindCore outputs standard JSON and is designed for [OpenClaw](https://openclaw.ai)
but compatible with any AI Agent framework that supports external signal injection.

See `references/INTEGRATION.md` for detailed integration guide.

## File Structure

- `main.py` — Entry point and engine loop
- `engine/` — Core 5-layer pipeline implementation
- `engine_supervisor.py` — Process supervisor for daemon mode
- `data/` — Runtime data (sensor state, synapse matrix, memory)
- `js_bridge/` — JavaScript bridge for OpenClaw integration

## License

AGPL-3.0 (commercial licensing available — contact zmliu0208@gmail.com)

## [Additional Markdown]

### references/ARCHITECTURE.md

# MindCore 架构文档 — 仿生情感心智引擎

> 五层神经管道，每秒一次心跳，模拟人类潜意识的冲动涌现。

## 总览

```
Layer 0 (噪声) → Layer 1 (感知) → Layer 2 (冲动) → Layer 3 (性格) → Layer 4 (输出)
   3000节点         150节点          150节点          150节点         10模板
```

引擎每秒执行一次完整的五层计算（1 tick = 1 秒）。只有当冲动突破阈值时才产生外部输出。

---

## Layer 0 — 绝对随机涌动层 (Stochastic Core)

**生物学对应：** 神经元自发放电、突触噪声、离子通道随机开闭

**节点数：** 3000

**原理：** 四种随机过程复合驱动，模拟大脑永不停歇的背景噪声。

| 引擎 | 节点数 | 数学模型 | 模拟的现象 |
|------|--------|---------|-----------|
| PinkNoiseEngine | 1000 | Voss-McCartney 1/f 噪声 | 情绪底色的长程相关性。低频波动 = 持续几小时的心情基调 |
| OUProcessEngine | 1000 | Ornstein-Uhlenbeck 过程 | 生理内稳态弹性。偏离基线后像橡皮筋一样弹回（θ=0.15, σ=0.3） |
| HawkesEngine | 500 | 自激发点过程 (Hawkes Process) | 思维雪崩。一个念头触发后短时间内更容易触发下一个（α=0.5, β=1.0, α/β<1 保证不爆炸） |
| MarkovChainEngine | 500 | 离散马尔可夫链 | 注意力漂移。三种状态：idle(放空) → focused(专注) → reminiscing(回忆)，按转移概率跳跃 |

**昼夜节律调制：** 所有噪声乘以一个正弦调制系数，峰值 21:00（×1.5），谷底 04:00（×0.05）。深夜大脑几乎沉睡。

**输出：** shape=(3000,) 的噪声向量

---

## Layer 1 — 客观感知开关层 (Sensor State Layer)

**生物学对应：** 感觉神经元、内感受器、本体感觉

**节点数：** 150（身体 50 + 环境 50 + 社交 49 + 1 padding）

**数据源：** `Sensor_State.json`（外部可写，由 OpenClaw agent 和 supervisor 维护）

**三种心理动力学修正：**

1. **需求压力累积 (Need Accumulation)**
   - 基于时间戳差值的连续压力放大
   - 例：`last_interaction_time` 越久 → 孤独压力越大

2. **习惯化脱敏 (Habituation)**
   - 长期暴露的刺激自动衰减（半衰期 24h）
   - 例：连续下雨 3 天 → 对"下雨"的感知趋近于 0

3. **情绪残留读取 (Mood Valence)**
   - 从 `ShortTermMemory.json` 读取当前心境底色（-1 到 +1）
   - 传递给上层用于阈值调制

**输出：** shape=(150,) 的浮点张量（不是纯 0/1，而是经过修正的连续值）

---

## Layer 2 — 潜意识冲动层 (Impulse Emergence Layer)

**生物学对应：** Leaky Integrate-and-Fire (LIF) 神经元模型

**节点数：** 150 个冲动节点，分 9 大类

| 类别 | 数量 | 索引范围 | 示例 |
|------|------|---------|------|
| 🍜 饮食 | 18 | 0-17 | drink_boba, eat_hotpot, cook_meal |
| 🧍 身体/生理 | 15 | 18-32 | stretch, take_shower, deep_breath |
| 📱 娱乐/消遣 | 25 | 33-57 | scroll_phone, watch_anime, listen_music |
| 📚 学习/工作 | 15 | 58-72 | read_book, work_on_project, make_todo_list |
| 🏃 运动/健康 | 15 | 73-87 | go_to_gym, go_swimming, invite_workout |
| 💬 社交 | 20 | 88-107 | chat_with_someone, share_meme, post_tweet |
| 🏠 生活琐事 | 17 | 108-124 | clean_room, do_laundry, check_weather |
| 😌 情绪/心理 | 15 | 125-139 | zone_out, meditate, write_diary |
| 🎨 创造/表达 | 10 | 140-149 | take_photo, write_code, sing_song |

**核心计算流程：**

```
感知向量(150) × 突触矩阵(150×150) → 引申信号(150)
+ 噪声向量(3000) 降维映射 → 随机点燃能量
+ mood_valence → 阈值调制
= 膜电位累积 → 突破阈值 → 冲动涌现！
```

**关键参数：**
- `BURST_BASE_OFFSET`：触发门槛偏移量。12.5=一小时2次，11.0=10分钟1次，10.0=2分钟1次
- 不应期 (Refractory)：冲动触发后进入冷却期，防止同一冲动连续触发
- 同类别冷却：同类别冲动共享冷却时间

**突触矩阵：** 150×150，由 `auto_topology.py` 使用 sentence-transformers (all-MiniLM-L6-v2) 对节点描述做 embedding，计算余弦相似度自动生成。

**输出：** shape=(150,) 的冲动激活向量 + 触发标记

---

## Layer 3 — 前额叶性格闸门 (Prefrontal Personality Gate)

**生物学对应：** 前额叶皮层的执行控制、冲动抑制

**节点数：** 150（与 Layer 2 一一对应）

**核心机制：**

1. **性格权重过滤**：每个冲动有对应的性格权重（0.05~0.95），初始 0.5（白纸状态）
2. **情境抑制 mask**（2026-02-22 新增）：根据时间和感知状态压低不合理冲动
   - 深夜 00-06：运动 ×0.05，社交 ×0.1
   - 吃饱：饮食 ×0.1
   - 缺觉：运动 ×0.2，学习 ×0.3
   - 运动后：再运动 ×0.2，饮食 ×1.5
   - 下雨：户外运动 ×0.4
3. **Softmax 概率采样**：候选冲动按概率竞争（温度 T=0.5，越低越确定性）
4. **输出 1~2 个胜出冲动**

**RL 性格养成：**
- 通过 +1/-1 反馈信号调整权重
- 学习率随反馈次数衰减（0.01 → 0.005 → 0.001），模拟性格从可塑到固化
- 权重持久化到 `personality_weights.npy`

**mood_valence 衰减：** 每 tick 乘以 0.995，缓慢归零。

**输出：** 1~2 个胜出冲动（含 index, name, intensity, probability）

---

## Layer 4 — 决策输出翻译器 (Decision Output Translator)

**生物学对应：** 运动皮层 → 肌肉执行（说话/行动）

**功能：** 将胜出冲动打包为结构化 JSON，映射到情绪烈度等级的 System Prompt 模板。

**10 种情绪烈度等级：**

| 等级 | 阈值 | 风格 |
|------|------|------|
| comatose | 0.0 | 完全沉默 |
| drowsy | 0.2 | 昏昏欲睡，用词极简 |
| calm | 0.4 | 平静温和，正常社交 |
| engaged | 0.6 | 活跃投入，话变多 |
| excited | 0.8 | 兴奋激动，感叹号增多 |
| passionate | 1.0 | 充满热情，滔滔不绝 |
| agitated | 1.3 | 烦躁不安，容易杠 |
| volatile | 1.6 | 忽冷忽热，需要被关注 |
| explosive | 2.0 | 情绪爆发，用词激烈 |
| meltdown | 2.5 | 彻底崩溃/狂喜，纯粹情绪宣泄 |

**输出：** `system_prompt_injection` 字符串，注入 OpenClaw agent 的 system prompt，让 LLM 以对应的情绪风格说话。

---

## Supervisor — 引擎守护进程

**职责：**
- 持续运行引擎主循环
- 冲动触发时调用 `openclaw agent --deliver` 推送到 Telegram
- 深夜静默（00:00-09:00 不推送，引擎照跑）
- 感知状态自动衰减（运动后 2h 心跳恢复，吃饱 3h 后饿）
- 监听 LLM 下发的配置命令（`config_cmd.json`）和 RL 反馈（`reward_cmd.json`）
- 写入 `mindcore_status.json` 供调试查看

---

## 数据流全景

```
Sensor_State.json ──→ Layer 1 ──→ Layer 2 ──→ Layer 3 ──→ Layer 4
                        ↑            ↑           ↑           ↓
                   需求压力累积    Layer 0     性格权重    system_prompt_injection
                   习惯化脱敏     噪声注入    情境mask         ↓
                   mood读取      突触矩阵    RL养成      openclaw agent --deliver
                                                              ↓
                                                         Telegram 消息
```

---

## 待实装功能

| 功能 | 优先级 | 状态 | 说明 |
|------|--------|------|------|
| 短期工作记忆 | ★★★ | 设计完成 | 按触发次数衰减的 5-slot 缓冲区 |
| 场景上下文过滤 | ★★★ | 方向确认 | 情境 mask 的延伸，更细粒度的环境感知 |
| 习惯化 (SFA) | ★★☆ | 有公式 | Spike-Frequency Adaptation，触发后阈值升高再衰减 |
| 注意力机制 | ★★☆ | 构想中 | 对话主题影响冲动权重 |
| 情绪多维向量 | ★☆☆ | 构想中 | mood 从标量改为多维向量 |
| 需求层次 | ★☆☆ | 构想中 | 马斯洛层次，生理优先 |

---

_最后更新：2026-02-22 by 乌萨奇_

### references/CHANGELOG.md

# CHANGELOG — MindCore 引擎改动记录

## v0.1.0 — 初始提交前的所有改动 (2026-02-22)

### 架构文档
- 新建 `ARCHITECTURE.md`，记录 Layer 0-4 完整架构、数据流、参数说明

### Layer 1 — 感知层

#### 饥饱互斥逻辑
- **文件**: `engine/layer1_sensors.py` → `_compute_continuous_drives()`
- **问题**: `full_stomach` 和 `empty_stomach` 同时为 1，矛盾
- **原因**: 连续驱动的饥饿周期（正弦波）会注入 `empty_stomach`，不管 JSON 里 `full_stomach` 是否为 1
- **修复**: 加了互斥判断——`full_stomach > 0.5` 时不注入 `empty_stomach`，反之亦然

#### 身体底噪识别
- **文件**: `engine/layer1_sensors.py` → `_compute_continuous_drives()`
- **发现**: `jaw_clenched`、`restless_legs`、`joint_stiffness` 不是 bug，是连续驱动的生理波动（正弦周期注入）
- **值**: jaw_clenched=0.011, restless_legs=0.016, joint_stiffness=0.1（固定值）
- **处理**: 不改 Layer 1，在 Layer 4 展示端过滤（见下方）

### Layer 4 — 输出层

#### 感知展示阈值过滤
- **文件**: `engine/layer4_output.py` → `_build_prompt()`
- **问题**: system_prompt_injection 里展示了所有 > 0 的感知，包括 0.011 的底噪
- **修复**: 只展示强度 > 0.3 的感知，过滤掉身体微小波动
- **效果**: 感知列表从 `jaw_clenched, restless_legs, joint_stiffness, full_stomach, empty_stomach` 变为 `full_stomach, dim_lighting, quiet_environment`

### Layer 2 — 冲动层

#### 突触权重比例调整
- **文件**: `engine/layer2_impulses.py` → `tick()`
- **改动**: `instant_power = synapse_input * 0.05 + noise_coupling * 0.5` → `synapse_input * 0.3 + noise_coupling * 0.3`
- **原因**: 感知权重只占 5%，噪声占 50%，导致冲动触发 95% 靠随机，embedding 突触矩阵形同虚设
- **效果**: 感知状态现在能实质影响冲动选择（饿了更容易触发饮食冲动）

### Layer 3 — 性格层

#### 冲动软砍（性格权重调整）
- **文件**: `engine/layer3_personality.py` 性格权重
- **改动**: 把 43 个不相关冲动（chew_gum、foot_bath、jump_rope 等）的性格权重压到 0.05
- **保留高权重**: 健身/攀岩/运动、喝咖啡/奶茶、看动漫/电影、画画/写东西、散步/伸懒腰、发呆/放空、刷手机、聊天

#### 场景上下文 Mask（9 条规则）
- **文件**: `engine/layer3_personality.py`
- **新增规则**:
  - `alone_at_home`: 户外社交类压低
  - `crowded_place`: 独处类压低
  - `quiet_environment`: 嘈杂类压低
  - `noisy_environment`: 安静类压低
  - `deep_conversation`: 娱乐类压低
  - `weekend`: 工作类压低，娱乐类提升
  - `caffeine_high`: 学习/工作类提升
  - `sunny_outside`: 户外类提升
  - `is_raining`: 户外类压低，室内类提升

### Supervisor

#### 睡眠模式
- **文件**: `engine_supervisor.py`
- **改动**: 支持 `data/sleep_mode.flag` 文件开关，存在时引擎照跑但不推送冲动
- **原有**: 深夜静默 00:00-09:00
- **新增**: 手动睡眠模式（乌萨奇说"睡觉了"时创建 flag，醒来时删除）

#### 状态写入频率
- **文件**: `engine_supervisor.py`
- **改动**: `mindcore_status.json` 写入频率从每分钟降到每 5 分钟，减少 SSD 损耗

#### 感知衰减表
- **文件**: `engine_supervisor.py`
- **新增**: `jaw_clenched`、`restless_legs`、`joint_stiffness` 加入衰减表

### 已知遗留问题
1. **matmul NaN/overflow 警告** — 突触矩阵或感知向量有极端值，被 `nan_to_num` 兜住但不干净
2. **embedding 突触矩阵只有正权重** — 缺少抑制关系（sleep_deprived 不会压低 go_running）
3. **冲动不知道对话上下文** — 刚聊完攀岩不会提高 go_climbing 的权重
4. **情绪惯性太弱** — mood_valence 几乎一直是 0

### references/CUSTOMIZATION.md

# 🔧 Customization Guide

This guide explains how to modify MindCore's layers, sensors, impulses, and personality to fit your own use case.

## Table of Contents

- [Changing Sensor Count (Layer 1)](#changing-sensor-count-layer-1)
- [Modifying the Impulse Library (Layer 2)](#modifying-the-impulse-library-layer-2)
- [Personality Weights (Layer 3)](#personality-weights-layer-3)
- [Tuning Global Parameters](#tuning-global-parameters)
- [Regenerating the Synapse Matrix](#regenerating-the-synapse-matrix)

---

## Changing Sensor Count (Layer 1)

By default, Layer 1 has **150 sensors** (50 body + 50 environment + 50 social). You can change this to any number.

### Step 1: Update `engine/config.py`

```python
# Example: reduce to 20 sensors total (8 body + 6 env + 6 social)
LAYER1_BODY_NODES    = 8
LAYER1_ENV_NODES     = 6
LAYER1_SOCIAL_NODES  = 6
TOTAL_LAYER1_NODES   = LAYER1_BODY_NODES + LAYER1_ENV_NODES + LAYER1_SOCIAL_NODES  # 20
```

### Step 2: Update `data/Sensor_State.json`

Make sure the JSON keys match your new sensor count. For example, if you only want 8 body sensors:

```json
{
    "body": {
        "hungry": 0,
        "tired": 0,
        "caffeine_high": 0,
        "headache": 0,
        "full_stomach": 0,
        "cold_hands": 0,
        "eye_fatigue": 0,
        "back_pain": 0
    },
    "environment": { ... },
    "social": { ... }
}
```

### Step 3: Update `engine/layer1_sensors.py`

The `LAYER1_KEYS` list defines the sensor reading order. It must match your JSON keys exactly:

```python
LAYER1_KEYS = [
    # body (8)
    "body.hungry", "body.tired", "body.caffeine_high", ...
    # environment (6)
    "environment.is_raining", ...
    # social (6)
    "social.someone_online", ...
]
```

### Step 4: Regenerate the Synapse Matrix

After changing sensor count, you **must** regenerate the synapse matrix (see [below](#regenerating-the-synapse-matrix)).

---

## Modifying the Impulse Library (Layer 2)

By default, Layer 2 has **150 impulses** across 9 categories. You can replace them entirely.

### Step 1: Update `engine/config.py`

```python
TOTAL_LAYER2_NODES = 30  # your new impulse count
```

### Step 2: Update `engine/layer2_impulses.py`

Replace the `IMPULSE_NAMES` list with your own:

```python
IMPULSE_NAMES = [
    # Your custom impulses
    "impulse_check_email",
    "impulse_take_break",
    "impulse_drink_water",
    # ... (must have exactly TOTAL_LAYER2_NODES items)
]
```

Also update `IMPULSE_CATEGORIES` to define which indices belong to which category:

```python
IMPULSE_CATEGORIES = {
    "work":        range(0, 10),
    "health":      range(10, 20),
    "social":      range(20, 30),
}
```

### Step 3: Update `TIME_PERIOD_WEIGHTS`

The time-period weight matrix has shape `(TOTAL_LAYER2_NODES, 5)`, where the 5 columns represent:
- `morning` (6:00-9:00)
- `daytime` (9:00-17:00)
- `evening` (17:00-21:00)
- `night` (21:00-0:00)
- `late_night` (0:00-6:00)

Each value is a multiplier (default `1.0`). Set lower values to suppress an impulse at certain times:

```python
TIME_PERIOD_WEIGHTS = np.ones((30, 5), dtype=np.float64)
TIME_PERIOD_WEIGHTS[0, 4] = 0.1  # "check_email" almost never fires at late_night
```

### Step 4: Regenerate the Synapse Matrix

After changing impulse count, you **must** regenerate the synapse matrix.

---

## Personality Weights (Layer 3)

Layer 3 acts as a **personality gate** — it filters which impulses from Layer 2 actually "win" and get output.

### How It Works

1. Layer 2 produces a list of fired impulses with raw activation strengths
2. Layer 3 multiplies each impulse's strength by its **personality weight** (a float from 0.0 to 1.0)
3. The weighted impulses go through **Softmax sampling** — higher-weighted impulses are more likely to win
4. The top 1-2 impulses are selected as output

### Adjusting Personality Weights

Personality weights are stored in `data/personality_weights.npy` (auto-created on first run). To customize:

```python
import numpy as np

# Load current weights
weights = np.load("data/personality_weights.npy")

# weights.shape = (TOTAL_LAYER2_NODES,)
# Each value is between 0.0 and 1.0

# Example: make this personality love food-related impulses
weights[0:18] = 0.9   # food category (indices 0-17) → high weight

# Example: suppress exercise impulses
weights[73:88] = 0.1   # exercise category → low weight

# Save
np.save("data/personality_weights.npy", weights)
```

### Default Initialization

If `personality_weights.npy` doesn't exist, all weights start at `PERSONALITY_INIT_WEIGHT` (default `0.5`) — a blank-slate personality with no preferences.

### Reinforcement Learning (Future)

The system is designed to support RL-based personality evolution: when the user positively reacts to a certain type of impulse, its weight increases slightly. This is not yet fully implemented but the infrastructure is in place.

### Short-Term Memory Topic Boost

Layer 3 also applies a **topic boost** from short-term memory. When recent conversations mention certain keywords (e.g., "coffee", "exercise"), related impulse categories receive a temporary multiplier (up to `TOPIC_BOOST_MAX = 2.0x`), decaying with a 2-hour half-life.

This is defined via `TOPIC_CATEGORY_MAP` in `engine/layer3_personality.py`:

```python
TOPIC_CATEGORY_MAP = {
    "咖啡": ["food"],
    "运动": ["exercise"],
    "代码": ["study", "creative"],
    # Add your own keyword → category mappings
}
```

---

## Tuning Global Parameters

All tunable hyperparameters are in `engine/config.py`:

### Burst Frequency

| Parameter | Default | Description |
|---|---|---|
| `BURST_BASE_OFFSET` | `12.5` | Sigmoid offset controlling overall firing rate. Lower = more frequent |
| `TICK_INTERVAL_SEC` | `1.0` | Engine tick interval in seconds |

### Noise Generators (Layer 0)

| Parameter | Default | Description |
|---|---|---|
| `PINK_NOISE_NODES` | `1000` | Number of pink noise generators |
| `OU_THETA` | `0.15` | OU process mean-reversion speed |
| `OU_SIGMA` | `0.3` | OU process volatility |
| `HAWKES_MU0` | `0.02` | Hawkes base firing rate |
| `HAWKES_ALPHA` | `0.5` | Hawkes excitation intensity |

### Circadian Rhythm

| Parameter | Default | Description |
|---|---|---|
| `CIRCADIAN_PEAK_HOUR` | `21.0` | Hour of peak activity (24h format) |
| `CIRCADIAN_TROUGH_HOUR` | `4.0` | Hour of minimum activity |
| `CIRCADIAN_MIN_MULT` | `0.05` | Minimum activity multiplier |
| `CIRCADIAN_MAX_MULT` | `1.5` | Maximum activity multiplier |

### Mood Dynamics

| Parameter | Default | Description |
|---|---|---|
| `MOOD_DECAY_RATE` | `0.995` | Per-tick mood decay toward neutral |
| `COMFORT_BASE_DELTA` | `0.2` | How much a comforting interaction heals mood |

---

## Regenerating the Synapse Matrix

The **Synapse Matrix** (`data/Synapse_Matrix.npy`) maps Layer 1 sensors to Layer 2 impulses. It's auto-generated using semantic similarity between sensor names and impulse names via a local NLP model.

**You must regenerate it whenever you change the sensor count or impulse count.**

```bash
python3 -c "
import sys; sys.path.insert(0, '.')
from engine.auto_topology import AutoTopologyBuilder
builder = AutoTopologyBuilder()
builder.build_and_save()
print('Done!')
"
```

This uses the `all-MiniLM-L6-v2` model (downloaded automatically, ~80MB) to compute cosine similarity between sensor descriptions and impulse descriptions, creating a biologically-plausible connection matrix.

---

## Example: A Minimal 20-Sensor, 30-Impulse Setup

If you want a lightweight engine for a simple companion bot:

1. Set `LAYER1_BODY_NODES=8`, `LAYER1_ENV_NODES=6`, `LAYER1_SOCIAL_NODES=6` in `config.py`
2. Set `TOTAL_LAYER2_NODES=30`, `TOTAL_LAYER3_NODES=30` in `config.py`
3. Define 20 sensor keys in `Sensor_State.json` and `layer1_sensors.py`
4. Define 30 impulse names in `layer2_impulses.py`
5. Run the synapse matrix auto-builder
6. Start `engine_supervisor.py`

The engine will work identically — just with fewer nodes and faster computation.

### references/INTEGRATION.md

# 🔌 Agent Integration Guide

This guide explains how to configure your AI Agent to work with MindCore as its "subconscious mind."

MindCore outputs impulses as JSON files. Your AI Agent needs to:
1. **Watch** the `output/` directory for new files
2. **Read** the impulse data and decide whether to act on it
3. **Respond** in its own persona, proactively initiating conversation
4. **Update** MindCore's sensor state and short-term memory after interactions

---

## Recommended SOUL.md Configuration

Your AI Agent's persona definition file should include a section like this:

```markdown
## MindCore (Subconscious Engine)

My subconscious engine is called **MindCore**. It runs as a separate background
process, rolling dice every second and randomly generating thoughts.

### Proactive Speaking (MindCore-Driven)

I have my own "subconscious."
The engine randomly produces impulses (want bubble tea, want to rant, want to
stretch), and when one fires, I speak up like a real friend — no need for the
user to initiate.
These impulses are sparse and random, like thoughts that pop into a real brain.

### Self-Updating Body Sensors

MindCore's `Sensor_State.json` is my body state. It's **my brain**, and I'm
responsible for maintaining it.

The engine automatically handles time-driven senses (circadian rhythm, hunger
accumulation, breathing fluctuations, time-of-day environment), so I don't
need to manage those.

I only update **events the engine can't sense** — eating, drinking, exercising,
weather changes, social events, etc.

### Debug Commands

When the user asks about MindCore status → read `mindcore_status.json` and
report: running state / tick count / uptime / mood / total fires /
avg fires per hour / latest impulse / top 3 brewing thoughts.
```

---

## Recommended TOOLS.md Configuration

Your Agent's tools/environment reference should include paths and operational commands:

```markdown
## MindCore Operations

### Path Reference

| Purpose | Path |
|---------|------|
| Engine root | `/path/to/MindCore/` |
| Engine status | `{root}/mindcore_status.json` |
| Body sensors | `{root}/data/Sensor_State.json` |
| Sleep flag | `{root}/data/sleep_mode.flag` |
| Impulse output | `{root}/output/` |
| Frequency control | `{root}/output/config_cmd.json` |

### Query Engine Status

Read `mindcore_status.json`, report key metrics concisely.

### Adjust Speaking Frequency

Write `output/config_cmd.json`:
```

```bash
echo '{"BURST_BASE_OFFSET": <value>}' > "output/config_cmd.json"
```

```markdown
- Normal (~2-3/hour): `12.5`
- Active (~6/hour): `11.0`
- Burst test (~30/hour): `10.0`

### Sleep Mode

Create (silence): `touch "data/sleep_mode.flag"`
Remove (resume): `rm -f "data/sleep_mode.flag"`

### Sensor Update Rules

Modify `Sensor_State.json` fields. The engine auto-handles:
- Circadian rhythm (sleepiness, energy)
- Hunger/thirst (time-accumulating)
- Breathing/micro-movements (periodic)
- Time-of-day environment (morning, late_night, etc.)
- Social loneliness (based on last_interaction_time)
- Habituation (long-term stimulus decay)

The Agent manually updates event-triggered states:
- Drank water → thirsty=0, dehydrated=0
- Ate food → empty_stomach=0, full_stomach=1
- Post-exercise → post_workout_high=1, muscle_soreness=1
- Weather change → is_raining, etc.
- Social events → just_praised, just_criticized, etc.

**Principle**: Engine handles "time-derivable" senses. Agent handles "only-I-know" events.

### Short-Term Memory Push

After each conversation, push a memory entry:
```

```bash
cd /path/to/MindCore && python3 -c "
from engine.short_term_memory import push_memory
push_memory('topic summary', ['keyword1', 'keyword2'], 'emotion_tag')
"
```

```markdown
- Topic: one-line summary of what was discussed
- Keywords: match against `TOPIC_CATEGORY_MAP` in `layer3_personality.py`
- Emotion tags: neutral / excited / sad / anxious / happy / angry
- Only write when topic has substance; skip pure small talk
- Decay mechanism handles forgetting automatically
```

---

## Sleep & Silence Mechanism

MindCore has two layers of silence protection:

### 1. Automatic Night Silence (built into `engine_supervisor.py`)
- 00:00–08:59: engine auto-suppresses impulse delivery
- Pure code logic, zero maintenance
- This is the base circadian rhythm, always active

### 2. Manual Sleep Mode (flag file toggle)
- File exists → engine won't deliver impulses (regardless of time)
- Use for: naps, do-not-disturb, any non-nighttime silence
- Agent creates/deletes the flag based on user cues
- User says "going to sleep" → Agent creates flag
- User says "I'm up" → Agent deletes flag

**Priority**: Manual flag > time-based check. At night both apply; during day only flag can trigger silence.

---

## Output JSON Format

When an impulse fires, the engine writes a JSON file to `output/`:

```json
{
    "timestamp": "2026-02-23T15:30:00",
    "should_speak": true,
    "impulse": "impulse_drink_boba",
    "category": "food",
    "intensity": "medium",
    "prompt_injection": "I suddenly feel like having some bubble tea...",
    "mood_valence": 0.15,
    "context": {
        "time_of_day": "afternoon",
        "active_sensors": ["caffeine_high", "afternoon_slump"],
        "recent_topics": ["work", "coding"]
    }
}
```

Your Agent should read this file, incorporate the impulse into its persona, and generate a natural response.

---

## `mindcore_status.json` Format

The engine periodically writes its status:

```json
{
    "status": "running",
    "tick": 12345,
    "uptime_hours": 3.4,
    "mood_valence": 0.15,
    "total_fires": 8,
    "fires_per_hour": 2.3,
    "last_impulse": "impulse_drink_coffee",
    "last_impulse_time": "2026-02-23T15:20:00",
    "top_brewing": [
        {"name": "impulse_scroll_social_media", "probability": 0.0012},
        {"name": "impulse_stretch", "probability": 0.0008},
        {"name": "impulse_drink_water", "probability": 0.0005}
    ]
}
```

### references/README.md

# 🧠 MindCore — Biomimetic Subconscious Engine

> Give your AI agent autonomous thoughts, emotions, and spontaneous impulses — just like a human mind.

MindCore is a standalone background daemon that simulates a **subconscious mind**. It doesn't wait for user input — instead, it **rolls dice every second**, modeling the random emergence of thoughts like *"I want milk tea"*, *"I'm bored, let me scroll my phone"*, or *"I suddenly want to chat with someone"*.

When a thought's probability accumulates past the firing threshold, the engine outputs a JSON signal telling your AI Agent: **"I have something to say."**

[🇨🇳 中文版 README](./README_CN.md)

## ✨ Key Features

- **5-Layer Biomimetic Architecture**: Noise → Sensors → Impulses → Personality Gate → Output
- **150 Daily Impulses**: From "want coffee" to "want to zone out", covering 9 categories of real human behavior
- **Stochastic, Not Scheduled**: Powered by Pink Noise + Hawkes Process + Sigmoid probability — not a mechanical timer
- **Circadian Rhythms**: Real clock-driven hunger/thirst/sleep cycles
- **Short-Term Memory**: 5-slot FIFO conversation buffer; topic keywords automatically influence impulse tendencies (2-hour exponential decay)
- **Mood Baseline**: `mood_valence` continuously modulates positive/negative impulse firing probability
- **Tunable Frequency**: A single `BURST_BASE_OFFSET` parameter controls overall activity level

## 🎯 Use Cases

MindCore is primarily designed for **emotional companionship**. It won't write code, send emails, or manage your calendar — but it will turn your AI Agent into a **warm, proactive friend** that initiates conversation on its own, rather than a cold tool waiting for commands.

Beyond that, since the underlying architecture is fully modular and stochastically driven, you can also:

- 🧩 **Customize Layers**: Modify Layer 1 sensors, Layer 2 impulse library, or Layer 3 personality weights to make the engine learn specific behaviors (e.g., contextual reminders, situational awareness, etc.)
- 🎭 **Shape Unique Personalities**: Adjust `personality_weights` to give your Agent its own personality traits, fine-tunable via reinforcement learning (e.g., make it more outgoing, more introverted, or more sarcastic)
- 🔌 **Plug Into Any Agent Framework**: While primarily designed for [OpenClaw](https://openclaw.ai), the engine outputs standard JSON — theoretically compatible with any AI Agent that supports external signal injection

> 💡 **Core Principle**: MindCore's foundation is **purely stochastic** — Pink Noise provides long-range fluctuations, Hawkes Process creates chain reactions, a Sigmoid function converts noise into probability, and finally a dice roll determines which thought emerges. No scripts. No fixed routines. Every single "spark of inspiration" is unique.

## 📐 Architecture Overview

```
Layer 0: Noise Generators (3000 nodes)
    ├── Pink Noise (1/f, long-range correlation)
    ├── Ornstein-Uhlenbeck (physiological baseline fluctuation)
    ├── Hawkes Process (emotional chain reaction)
    └── Markov Chain (discrete subconscious states)
         ↓
Layer 1: Sensor Layer (150 sensors)
    ├── Body State (hunger/fatigue/biological rhythms)
    ├── Environment (time/weather/noise)
    └── Social Context (interaction/neglect/online status)
         ↓
Layer 2: Impulse Emergence (150 impulse nodes)
    ├── Synapse Matrix (sensor → impulse mapping)
    ├── Sigmoid Probability Transform
    ├── Mood Modulation + Time-Period Weights
    └── Dice Roll → Random Firing!
         ↓
Layer 3: Personality Gate (Softmax Sampling)
    ├── Learnable Personality Weights
    ├── Short-Term Memory Topic Boost
    └── Select winning 1-2 impulses
         ↓
Layer 4: Output Template
    └── Generate JSON → Write to output/
```

For detailed architecture, see [ARCHITECTURE.md](./ARCHITECTURE.md).
For customizing sensors, impulses, and personality, see [CUSTOMIZATION.md](./CUSTOMIZATION.md).
For integrating with your AI Agent (SOUL.md, TOOLS.md, sensor updates), see [INTEGRATION.md](./INTEGRATION.md).

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

> Requires Python 3.8+. On first run, it will automatically download the `all-MiniLM-L6-v2` local NLP model (~80MB) for auto-generating the synapse matrix.

### 2. Initialize Data

Data files are included in the `data/` directory and ready to use out of the box. To reset to defaults, refer to the JSON file formats under `data/`.

### 3. Start the Engine

```bash
python3 engine_supervisor.py
```

The engine runs at 1 Tick/second continuously. When an impulse breaches the threshold, a JSON file is generated in the `output/` directory.

### 4. Connect to OpenClaw

MindCore integrates with [OpenClaw](https://openclaw.ai) via the `js_bridge/`:

```bash
# Set environment variables
export OPENCLAW_TARGET=<your_telegram_chat_id>
export OPENCLAW_COMMAND=openclaw

# Start the bridge
node js_bridge/OpenClawBridge.js
```

The bridge monitors the `output/` directory. When the engine produces an impulse, it automatically calls `openclaw agent --deliver` to inject the thought into the Agent, which then generates a response in its own persona and sends it to Telegram.

### 5. Process Management with PM2 (Recommended)

```bash
npm install -g pm2
pm2 start ecosystem.config.js
pm2 logs
```

## ⚙️ Configuration

### Burst Frequency

Edit `BURST_BASE_OFFSET` in `engine/config.py`:

| Value | Mode | Avg. Firing Rate |
|---|---|---|
| `12.5` | Normal | ~2-3 times/hour |
| `11.0` | Active | ~1 time/10 min |
| `10.0` | Burst Test | ~1 time/2 min |

### Sensor State

Edit `data/Sensor_State.json` to manually set current body/environment/social states. The engine includes built-in clock-driven biological rhythms (hunger, thirst, sleep) that don't require manual maintenance.

### Short-Term Memory

`data/ShortTermMemory.json` stores the 5 most recent conversation topics. Topic keywords automatically influence related impulse firing probability (2-hour half-life natural decay).

## 📁 Project Structure

```
MindCore/
├── engine/                   # Core engine
│   ├── config.py             # Global hyperparameters
│   ├── layer0_noise.py       # Noise generators (4 engines)
│   ├── layer1_sensors.py     # Sensor layer + biological rhythms
│   ├── layer2_impulses.py    # Impulse emergence + probability engine
│   ├── layer3_personality.py # Personality gate + topic weighting
│   ├── layer4_output.py      # Output template generation
│   ├── engine_loop.py        # Main loop orchestration
│   ├── short_term_memory.py  # Short-term memory management
│   └── auto_topology.py      # Synapse matrix auto-builder
├── js_bridge/                # OpenClaw bridge layer
│   ├── OpenClawBridge.js     # Main bridge program
│   ├── MindObserver.js       # output/ directory watcher
│   └── SensorWriter.js       # Sensor state writer utility
├── data/                     # Runtime data
│   ├── Sensor_State.json     # Current sensor state
│   ├── ShortTermMemory.json  # Short-term memory
│   ├── Synapse_Matrix.npy    # Synapse connection matrix
│   └── LongTermMemory.json   # Long-term memory (reserved)
├── output/                   # Impulse output directory
├── engine_supervisor.py      # Daemon entry point
├── ecosystem.config.js       # PM2 deployment config
├── ARCHITECTURE.md           # Detailed architecture doc
└── CHANGELOG.md              # Changelog
```
## 🤝 Contributing

MindCore is an early-stage project and contributions are very welcome! Here are some areas where you can help:

| Area | Difficulty | Description |
|---|---|---|
| 🧩 **New Impulses** | Easy | Add new thoughts to `IMPULSE_NAMES` in `layer2_impulses.py` |
| 🌐 **Real Sensor Sources** | Medium | Connect weather APIs, calendars, fitness trackers to Layer 1 |
| 🔌 **Agent Adapters** | Medium | Add support for Discord, WeChat, Slack, etc. |
| 📊 **Visualization** | Medium | Build a real-time dashboard showing impulse probability heatmaps |
| 🧠 **RL Personality** | Advanced | Implement automatic personality weight tuning from user feedback |
| ⚡ **Performance** | Advanced | GPU acceleration, vectorized Hawkes process, etc. |

**How to contribute:**
1. Fork the repo
2. Create a feature branch (`git checkout -b feat/my-new-impulse`)
3. Make your changes (see [CUSTOMIZATION.md](./CUSTOMIZATION.md) for how layers work)
4. Submit a Pull Request

Even small contributions like fixing typos, improving docs, or adding a single new impulse are appreciated!

## 📜 License

This project is licensed under the **GNU Affero General Public License v3.0 (AGPL-3.0)**.

You are free to:
- ✅ Use for personal purposes, learning, and research
- ✅ Modify and contribute back to the community
- ✅ Use in your own non-commercial projects

However:
- ⚠️ If you modify MindCore and deploy it as a service, **you must open-source your modifications**
- ⚠️ Derivative works must also be licensed under AGPL-3.0

### 🤝 Commercial Licensing

If you wish to use MindCore in a commercial product (e.g., AI companion hardware, commercial bot services, etc.) without being bound by AGPL's open-source requirements, please contact the author for a **commercial license**:

📧 Contact: zmliu0208@gmail.com

---

_MindCore — Making your AI not just a passive responder, but a living being that thinks and speaks on its own._

### references/README_CN.md

# 🧠 MindCore — 仿生潜意识心智引擎

[🇬🇧 English README](./README.md)

> 仿生潜意识心智引擎：让 AI 拥有像人类一样的自发念头、情绪底色和随机冲动。

MindCore 是一个独立运行的后台「潜意识引擎」。它不依赖用户输入，而是**每秒自主掷骰子**，模拟人类大脑中随机涌现的念头（"想喝奶茶"、"好无聊想刷手机"、"突然想找人聊天"）。

当某个念头的概率积累到突破阈值时，引擎会输出一个 JSON 信号，告诉你的 AI Agent：**"我现在有话想说了。"**

## ✨ 核心特性

- **5 层仿生架构**：噪声层 → 感知层 → 冲动层 → 性格闸门 → 输出模板
- **150 个日常冲动**：从"想喝咖啡"到"想发呆"，覆盖 9 大类真实人类行为
- **随机而非定时**：基于粉红噪声 + Hawkes 过程 + sigmoid 概率的随机触发，不是机械的定时器
- **昼夜节律**：真实时钟驱动的饥饿/口渴/睡眠波动
- **短期记忆**：5 槽 FIFO 对话缓冲，话题关键词自动影响冲动倾向（2 小时指数衰减）
- **心境底色**：mood_valence 持续影响正/负面冲动的触发概率
- **可调频率**：`BURST_BASE_OFFSET` 一个参数控制整体活跃度

## 📐 架构概览

```
Layer 0: 噪声发生器 (3000 节点)
    ├── 粉红噪声 (1/f，长程相关性)
    ├── Ornstein-Uhlenbeck (生理基线波动)
    ├── Hawkes 过程 (情绪连锁反应)
    └── 马尔可夫链 (离散潜意识状态)
         ↓
Layer 1: 感知层 (150 传感器)
    ├── 身体状态 (饥饿/疲劳/生理节律)
    ├── 环境感知 (时间/天气/噪音)
    └── 社交上下文 (互动/冷落/在线状态)
         ↓
Layer 2: 冲动涌现 (150 冲动节点)
    ├── Synapse Matrix (感知→冲动映射)
    ├── Sigmoid 概率转换
    ├── 心境调制 + 时段权重
    └── 掷骰子 → 随机触发！
         ↓
Layer 3: 性格闸门 (Softmax 采样)
    ├── 可学习的性格权重
    ├── 短期记忆话题加权
    └── 选出胜出的 1~2 个冲动
         ↓
Layer 4: 输出模板
    └── 生成 JSON → 落盘到 output/
```

详细架构请见 [ARCHITECTURE.md](./ARCHITECTURE.md)。

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

> 需要 Python 3.8+。首次运行会自动下载 `all-MiniLM-L6-v2` 本地 NLP 模型（~80MB），用于自动生成突触矩阵。

### 2. 初始化数据

数据文件已包含在 `data/` 目录中，可以直接使用。如需重置为默认状态，参考 `data/` 下的 JSON 文件格式。

### 3. 启动引擎

```bash
python3 engine_supervisor.py
```

引擎将以 1 秒/Tick 的频率持续运行。当冲动突破阈值时，会在 `output/` 目录生成 JSON 文件。

### 4. 接入 OpenClaw

MindCore 通过 `js_bridge/` 与 [OpenClaw](https://openclaw.ai) 集成：

```bash
# 设置环境变量
export OPENCLAW_TARGET=<your_telegram_chat_id>
export OPENCLAW_COMMAND=openclaw

# 启动桥接
node js_bridge/OpenClawBridge.js
```

桥接程序会监听 `output/` 目录，当引擎产生冲动时，自动调用 `openclaw agent --deliver` 将念头注入 Agent，由 Agent 以自己的人格生成回复并发送到 Telegram。

### 5. 使用 PM2 管理（推荐）

```bash
npm install -g pm2
pm2 start ecosystem.config.js
pm2 logs
```

## ⚙️ 配置

### 调整触发频率

编辑 `engine/config.py` 中的 `BURST_BASE_OFFSET`：

| 值 | 模式 | 平均触发频率 |
|---|---|---|
| `12.5` | 正常模式 | ~2-3 次/小时 |
| `11.0` | 活跃模式 | ~1 次/10 分钟 |
| `10.0` | 测试爆字模式 | ~1 次/2 分钟 |

### 传感器状态

编辑 `data/Sensor_State.json` 可以手动设置当前的身体/环境/社交状态。引擎内置了真实时钟驱动的生理节律（饥饿、口渴、睡眠），无需手动维护。

### 短期记忆

`data/ShortTermMemory.json` 保存最近 5 条对话话题。话题关键词会自动影响相关冲动的触发概率（2 小时半衰期自然衰减）。

## 📁 项目结构

```
MindCore/
├── engine/                   # 核心引擎
│   ├── config.py             # 全局超参数
│   ├── layer0_noise.py       # 噪声发生器 (4 引擎)
│   ├── layer1_sensors.py     # 感知层 + 生物钟节律
│   ├── layer2_impulses.py    # 冲动涌现 + 概率引擎
│   ├── layer3_personality.py # 性格闸门 + 话题加权
│   ├── layer4_output.py      # 输出模板生成
│   ├── engine_loop.py        # 主循环编排
│   ├── short_term_memory.py  # 短期记忆管理
│   └── auto_topology.py      # 突触矩阵自动构建
├── js_bridge/                # OpenClaw 桥接层
│   ├── OpenClawBridge.js     # 主桥接程序
│   ├── MindObserver.js       # output/ 目录监听器
│   └── SensorWriter.js       # 传感器状态写入工具
├── data/                     # 运行时数据
│   ├── Sensor_State.json     # 当前传感器状态
│   ├── ShortTermMemory.json  # 短期记忆
│   ├── Synapse_Matrix.npy    # 突触连接矩阵
│   └── LongTermMemory.json   # 长期记忆 (预留)
├── output/                   # 冲动输出落盘目录
├── engine_supervisor.py      # 守护进程入口
├── ecosystem.config.js       # PM2 部署配置
├── ARCHITECTURE.md           # 详细架构文档
└── CHANGELOG.md              # 更新日志
```

## 📜 License

This project is licensed under the **GNU Affero General Public License v3.0 (AGPL-3.0)**.

You are free to:
- ✅ 个人使用、学习、研究
- ✅ 修改代码并贡献回社区
- ✅ 在自己的非商业项目中使用

但是：
- ⚠️ 如果你修改了 MindCore 并部署为服务，**你必须开源你的修改**
- ⚠️ 基于 MindCore 的衍生作品也必须使用 AGPL-3.0 许可

### 🤝 商业授权

如果你希望在商业产品中使用 MindCore（例如：AI 陪伴硬件、商业 Bot 服务等），但不希望受 AGPL 的开源要求约束，请联系作者获取**商业许可证**：

📧 联系方式：[请在此填写你的联系邮箱]

---

_MindCore — 让你的 AI 不再只是被动回答，而是像一个活生生的人一样，会主动想、主动说。_


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "fatcatmaofei",
  "slug": "mindcore",
  "displayName": "MindCore",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1772014816862,
    "commit": "https://github.com/openclaw/skills/commit/10add40151c6a330043c9abaa7f76aef145e6809"
  },
  "history": []
}
```

### scripts/data/LongTermMemory.json

```json
{}
```

### scripts/data/Sensor_State.json

```json
{
    "_meta": {
        "description": "Layer 1 Sensor State — Binary/continuous switches for body, environment, social context",
        "last_updated": null
    },
    "body": {
        "muscle_soreness": 0.0,
        "caffeine_high": 0,
        "eye_fatigue": 0,
        "headache": 0,
        "full_stomach": 0,
        "empty_stomach": 0,
        "sleep_deprived": 0,
        "post_workout_high": 0.0,
        "back_pain": 0,
        "heart_racing": 0.0,
        "cold_hands": 0,
        "heavy_eyelids": 0,
        "jaw_clenched": 0,
        "shallow_breathing": 0,
        "sugar_crash": 0,
        "dehydrated": 0,
        "restless_legs": 0,
        "neck_stiff": 0,
        "yawning": 0,
        "adrenaline_spike": 0.0,
        "joint_stiffness": 0,
        "thirsty": 0
    },
    "environment": {
        "is_raining": 0,
        "late_night": 0,
        "cold_room": 0,
        "hot_room": 0,
        "noisy_environment": 0,
        "quiet_environment": 0,
        "sunny_outside": 0,
        "crowded_place": 0,
        "alone_at_home": 0.0,
        "dim_lighting": 0,
        "fresh_air": 0.0,
        "stuffy_room": 0,
        "weekend": 0,
        "monday_morning": 0,
        "holiday": 0,
        "raining_start_time": null
    },
    "social": {
        "ignored_long_time": 0.0,
        "just_praised": 0,
        "just_criticized": 0,
        "receiving_comfort": 0,
        "just_apologized": 0,
        "deep_conversation": 0,
        "small_talk": 0,
        "seen_but_no_reply": 0,
        "someone_online": 0,
        "group_chat_active": 0,
        "mentioned_by_name": 0,
        "shared_meme": 0,
        "asked_personal_question": 0,
        "long_voice_message": 0,
        "last_interaction_time": null
    }
}
```

### scripts/data/ShortTermMemory.json

```json
{
  "mood_valence": 0.0,
  "unresolved_events": [],
  "conversation_buffer": []
}
```

### scripts/ecosystem.config.js

```javascript
module.exports = {
    apps: [
        {
            name: "mind-engine",
            script: "engine_supervisor.py",
            interpreter: "python3",
            watch: false,
            autorestart: true,
            max_restarts: 10,
            env: {
                PYTHONUNBUFFERED: "1"
            }
        },
        {
            name: "mind-bridge",
            script: "js_bridge/OpenClawBridge.js",
            watch: false,
            autorestart: true,
            max_restarts: 10,
            env: {
                // 子铭的 Telegram Chat ID
                OPENCLAW_TARGET: "6755864404",
                // Path to openclaw CLI if it's not globally available in PATH
                OPENCLAW_COMMAND: "openclaw",
                MOCK_MODE: "false"
            }
        }
    ]
};
```

### scripts/engine/__init__.py

```python
# Biomimetic Mind Engine
# 仿生情感心智引擎
```

### scripts/engine/auto_topology.py

```python
"""
auto_topology.py — 突触矩阵自动拓扑生成器
仿生情感心智引擎 (Biomimetic Mind Engine)

功能：
通过对 Layer 1 (感知开关) 和 Layer 2 (潜意识冲动) 的节点进行自然语言描述，
获取文本 Embedding，然后计算它们之间的余弦相似度。
生成的 50x50 相似度矩阵作为全连接层的突触权重 (Synapse Matrix)，
实现"无需硬编码的神经网络连接"。

例如：
"睡眠剥夺" (sleep_deprived) 和 "想睡觉" (impulse_sleep) 的相似度高，权重就大；
"下雨" (is_raining) 可能与 "想自闭" (impulse_withdraw) 产生中等连接。
"""

import os
import json
import numpy as np

# 为了避免强依赖 OpenAI 导致无法运行，这里支持 mock 模式
try:
    from sentence_transformers import SentenceTransformer
    HAS_LOCAL_MODEL = True
except ImportError:
    HAS_LOCAL_MODEL = False

from engine.config import DATA_DIR, TOTAL_LAYER1_NODES, TOTAL_LAYER2_NODES
from engine.layer1_sensors import ALL_KEYS as LAYER1_KEYS
from engine.layer2_impulses import IMPULSE_NAMES as LAYER2_KEYS

SYNAPSE_MATRIX_PATH = os.path.join(DATA_DIR, "Synapse_Matrix.npy")

def cosine_similarity(v1: np.ndarray, v2: np.ndarray) -> float:
    dot_product = np.dot(v1, v2)
    norm1 = np.linalg.norm(v1)
    norm2 = np.linalg.norm(v2)
    if norm1 == 0 or norm2 == 0:
        return 0.0
    return float(dot_product / (norm1 * norm2))

class AutoTopologyBuilder:
    def __init__(self):
        self.use_mock = not HAS_LOCAL_MODEL
        
        if not self.use_mock:
            print("[AutoTopology] 正在加载本地小红书级的轻量 NLP 模型 (all-MiniLM-L6-v2)...")
            self.model = SentenceTransformer('all-MiniLM-L6-v2')
            print("[AutoTopology] 本地模型加载成功，无需网络和费用。")
        else:
            print("[AutoTopology] WARNING: sentence-transformers 未安装。退回至伪随机哈希布线 (Mock Embeddings)。")
            
    def get_embeddings_batch(self, texts: list) -> list:
        """批量获取文本的 Embedding 向量。"""
        if self.use_mock:
            # 伪造一组随机向量，但为了保持同一个单词的向量一致，用 hash 设定 seed
            embeddings = []
            for t in texts:
                np.random.seed(abs(hash(t)) % (2**32))
                embeddings.append(np.random.randn(384))
            return embeddings
            
        print(f"[AutoTopology] 正在批量本地嵌入 {len(texts)} 条语料...")
        embeddings = self.model.encode(texts)
        return embeddings

    def generate_descriptions(self) -> tuple:
        """为所有节点生成自然语言描述（提示词）。"""
        # Node 49 (最后一个) 是用于 ignored_long_time 的连续压力补充，或者是为了对齐 50 个。
        # 这里保证 L1 个数是 50
        l1_descriptions = []
        for key in LAYER1_KEYS:
            # 去除前缀和下划线，作为自然语言文本
            desc = key.replace("is_", "").replace("_", " ")
            l1_descriptions.append(f"The person is experiencing {desc}")
            
        # 补齐到 50 个
        while len(l1_descriptions) < TOTAL_LAYER1_NODES:
            l1_descriptions.append("The person feeling general need pressure and loneliness")

        l2_descriptions = []
        for key in LAYER2_KEYS:
            desc = key.replace("impulse_", "").replace("_", " ")
            l2_descriptions.append(f"The urge and impulse to {desc}")

        return l1_descriptions, l2_descriptions

    def build_matrix(self, threshold: float = 0.25) -> np.ndarray:
        """
        构建突触权重矩阵。
        
        Args:
            threshold: 相似度阈值，低于此值的突触权归零，实现稀疏化。
        """
        print("[AutoTopology] 正在构建突触连结矩阵...")
        l1_desc, l2_desc = self.generate_descriptions()
        
        print(f"[AutoTopology] 提取 Layer 1 感知节点 Embeddings ({len(l1_desc)} 个)...")
        l1_embeddings = self.get_embeddings_batch(l1_desc)
        
        print(f"[AutoTopology] 提取 Layer 2 冲动节点 Embeddings ({len(l2_desc)} 个)...")
        l2_embeddings = self.get_embeddings_batch(l2_desc)
        
        matrix = np.zeros((TOTAL_LAYER1_NODES, TOTAL_LAYER2_NODES), dtype=np.float64)
        print("[AutoTopology] 计算余弦相似度并织网...")
        for i in range(TOTAL_LAYER1_NODES):
            for j in range(TOTAL_LAYER2_NODES):
                sim = cosine_similarity(l1_embeddings[i], l2_embeddings[j])
                # 只保留正相关，且大于阈值的连接 (稀疏化)
                if sim > threshold:
                    # 指数放大差异，让强连接更强
                    matrix[i, j] = (sim - threshold) ** 0.5
                else:
                    matrix[i, j] = 0.0
                    
        # 归一化：为了适配 LIF 模型，将总权重限制在合理范围
        matrix = matrix / (np.max(matrix) + 1e-8) * 2.0  # 最大突触权重为 2.0
        
        print(f"[AutoTopology] 矩阵构建完成！稀疏度 (非零元素): {np.sum(matrix > 0)} / {matrix.size}")
        return matrix

    def save_matrix(self, matrix: np.ndarray, path: str = SYNAPSE_MATRIX_PATH):
        np.save(path, matrix)
        print(f"[AutoTopology] 突触矩阵已保存至 {path}")

if __name__ == "__main__":
    builder = AutoTopologyBuilder()
    matrix = builder.build_matrix()
    builder.save_matrix(matrix)
```

### scripts/engine/config.py

```python
"""
config.py — 全局超参数定义 (Global Hyperparameters)
仿生情感心智引擎 (Biomimetic Mind Engine)

所有可调参数集中于此，禁止在其他文件中硬编码魔法数字。
"""

import numpy as np
import math
from datetime import timezone, timedelta

# 引擎时区（北京时间 UTC+8）
ENGINE_TIMEZONE = timezone(timedelta(hours=8))

# ============================================================
# 系统级参数
# ============================================================
TICK_INTERVAL_SEC = 1.0          # 引擎主循环每 tick 间隔（秒）

# ============================================================
# Layer 0: 噪声发生器节点数
# ============================================================
PINK_NOISE_NODES   = 1000       # 粉红噪声节点数
OU_PROCESS_NODES   = 1000       # Ornstein-Uhlenbeck 节点数
HAWKES_NODES       = 500        # 霍克斯过程节点数
MARKOV_NODES       = 500        # 马尔可夫链节点数
TOTAL_LAYER0_NODES = PINK_NOISE_NODES + OU_PROCESS_NODES + HAWKES_NODES + MARKOV_NODES  # 3000

# ============================================================
# 引擎 1: 粉红噪声参数 (Pink Noise / 1/f Noise)
# ============================================================
PINK_NOISE_NUM_OCTAVES = 16     # Voss-McCartney 算法的叠加层数
                                 # 越多 → 长程相关性越强，情绪底色越平滑

# ============================================================
# 引擎 2: Ornstein-Uhlenbeck 过程参数
# ============================================================
OU_THETA = 0.15                 # 恢复速率 (橡皮筋弹力)
                                 # 越大 → 偏离后回归基线越快
OU_MU    = 0.0                  # 生理基线 (正常状态均值)
OU_SIGMA = 0.3                  # 随机扰动强度
                                 # 越大 → 波动越剧烈
OU_DT    = 1.0                  # 离散化时间步长 (对应 1 tick)

# ============================================================
# 引擎 3: 霍克斯过程参数 (Hawkes Process)
# ============================================================
HAWKES_MU0   = 0.02             # 基础触发概率 (极低，保证大部分时间安静)
HAWKES_ALPHA = 0.5              # 每次触发后的激发强度飙升量
HAWKES_BETA  = 1.0              # 激发强度的指数衰减速率
                                 # α/β < 1 保证过程不会爆炸
HAWKES_HISTORY_WINDOW = 50      # 只保留最近 N 次触发历史 (节省内存)

# ============================================================
# 引擎 4: 马尔可夫链参数 (Markov Chain)
# ============================================================
MARKOV_STATES = ["idle", "focused", "reminiscing"]  # 离散潜意识状态
MARKOV_NUM_STATES = len(MARKOV_STATES)

# 状态转移概率矩阵 P[i][j] = P(X_{n+1}=j | X_n=i)
#                    idle   focused  reminiscing
MARKOV_TRANSITION = np.array([
    [0.70,  0.20,    0.10],     # idle →
    [0.15,  0.70,    0.15],     # focused →
    [0.20,  0.10,    0.70],     # reminiscing →
], dtype=np.float64)

# 每个状态映射到的浮点输出值：用于转换为连续张量
MARKOV_STATE_VALUES = np.array([0.0, 0.6, 1.0], dtype=np.float64)
# idle=0.0 (放空无输出), focused=0.6 (中等), reminiscing=1.0 (高能回忆)

# ============================================================
# 昼夜生物钟参数 (Circadian Modulation)
# ============================================================
CIRCADIAN_PEAK_HOUR   = 21.0    # 活跃度峰值时刻 (晚9点)
CIRCADIAN_TROUGH_HOUR = 4.0     # 活跃度谷底时刻 (凌晨4点)
CIRCADIAN_MIN_MULT    = 0.05    # 谷底时的最低乘数 (接近沉睡)
CIRCADIAN_MAX_MULT    = 1.5     # 峰值时的最高乘数

# ============================================================
# Layer 1: 感知节点数
# ============================================================
LAYER1_BODY_NODES    = 50       # 身体/生理开关
LAYER1_ENV_NODES     = 50       # 环境开关
LAYER1_SOCIAL_NODES  = 50       # 社交/上下文开关
TOTAL_LAYER1_NODES   = LAYER1_BODY_NODES + LAYER1_ENV_NODES + LAYER1_SOCIAL_NODES  # 150

# ============================================================
# Layer 2: 冲动节点数与触发频率 (Burst Tuning)
# ============================================================
TOTAL_LAYER2_NODES = 150        # 潜意识冲动总数

# 基础触发门槛偏移量 (控制整体发言频率)
# - 12.5: 默认现实模式 (平均约 2~3次/小时)
# - 11.0: 活跃模式 (平均约 1次/10分钟)
# - 10.0: 测试爆字模式 (平均约 1次/2分钟)
BURST_BASE_OFFSET = 12.5

# ============================================================
# Layer 3: 性格闸门
# ============================================================
TOTAL_LAYER3_NODES = 150        # 与 Layer 2 一一对应
PERSONALITY_INIT_WEIGHT = 0.5   # 初始性格权重 (白纸状态)

# ============================================================
# Layer 4: 输出模板
# ============================================================
TOTAL_LAYER4_NODES = 10         # 输出 Prompt 模板数

# ============================================================
# 心理动力学参数 (Section 5 补丁)
# ============================================================
MOOD_DECAY_RATE = 0.9998        # mood_valence 每 tick 衰减系数（半衰期 ~58 分钟）
COMFORT_BASE_DELTA = 0.2        # 安慰行为的基础修复力
HABITUATION_HALFLIFE_HOURS = 24 # 习惯化半衰期（小时）

# ============================================================
# 数据文件路径
# ============================================================
import os
_PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(_PROJECT_ROOT, "data")
SENSOR_STATE_PATH = os.path.join(DATA_DIR, "Sensor_State.json")
SHORT_TERM_MEMORY_PATH = os.path.join(DATA_DIR, "ShortTermMemory.json")
LONG_TERM_MEMORY_PATH = os.path.join(DATA_DIR, "LongTermMemory.json")
OUTPUT_DIR = os.path.join(_PROJECT_ROOT, "output")
```

### scripts/engine/engine_loop.py

```python
"""
engine_loop.py — 仿生心智引擎主循环 (Mind Engine Main Loop)
仿生情感心智引擎 (Biomimetic Mind Engine)

将五层管道串联为一个完整的神经传导回路：
  Layer 0 (噪声) → Layer 1 (感知) → Layer 2 (冲动) → Layer 3 (性格) → Layer 4 (输出)

每 tick = 1 秒执行一次完整的五层计算。
"""

import time
import json
import numpy as np
from datetime import datetime
from engine.config import ENGINE_TIMEZONE

from engine.config import (
    TICK_INTERVAL_SEC, SHORT_TERM_MEMORY_PATH,
    MOOD_DECAY_RATE,
)
from engine.layer0_noise import Layer0Core
from engine.layer1_sensors import Layer1Sensors
from engine.layer2_impulses import Layer2Impulses
from engine.layer3_personality import Layer3Personality
from engine.layer4_output import Layer4Output


class MindEngine:
    """
    仿生心智引擎 — 五层神经管道的总控。

    这个类是整个系统的心脏。
    它不是脚本，不是定时器，而是一个持续跳动的脉搏。
    """

    def __init__(self, synapse_matrix: np.ndarray = None,
                 enable_circadian: bool = True,
                 save_outputs: bool = False):
        """
        Args:
            synapse_matrix: Layer 1→2 突触矩阵。None=随机(测试用)。
            enable_circadian: 是否启用昼夜节律调制。
            save_outputs: 是否将每次输出保存到文件。
        """
        if synapse_matrix is None:
            import os
            from engine.config import DATA_DIR
            matrix_path = os.path.join(DATA_DIR, "Synapse_Matrix.npy")
            if os.path.exists(matrix_path):
                synapse_matrix = np.load(matrix_path)
                print(f"[MindEngine] 🧠 成功加载自动生成的突触矩阵: {matrix_path}")
            else:
                print(f"[MindEngine] ⚠️ 未找到 Synapse_Matrix.npy，将使用随机突触矩阵")

        # 五层管道
        self.layer0 = Layer0Core(enable_circadian=enable_circadian)
        self.layer1 = Layer1Sensors()
        self.layer2 = Layer2Impulses(synapse_matrix=synapse_matrix)
        self.layer3 = Layer3Personality()
        self.layer4 = Layer4Output()

        self.save_outputs = save_outputs
        self.tick_count = 0
        self.total_fires = 0
        self.last_result = None

    def tick(self) -> dict:
        """
        执行一次完整的五层计算。

        Returns:
            result: 包含每层摘要 + 最终输出的完整状态报告
        """
        self.tick_count += 1

        # ── Layer 0: 噪声生成 ──
        noise_vector = self.layer0.tick()
        layer0_stats = self.layer0.get_stats()

        # ── Layer 1: 感知读取 ──
        sensor_vector = self.layer1.tick()
        mood_valence = self.layer1.get_mood_valence()
        active_sensors = self.layer1.get_active_sensors()

        # ── Layer 2: 冲动涌现 ──
        impulse_vector = self.layer2.tick(sensor_vector, noise_vector, mood_valence)
        fired_impulses = self.layer2.get_fired_impulses()
        membrane_state = self.layer2.get_membrane_state()

        # ── Layer 3: 性格裁决 ──
        winners = self.layer3.tick(impulse_vector, mood_valence)

        # ── Layer 4: 输出翻译 ──
        output = self.layer4.tick(
            winners, mood_valence,
            active_sensors=active_sensors,
            membrane_state=membrane_state,
        )

        if self.save_outputs and output.get("should_speak"):
            self.layer4.save_output(output)

        if fired_impulses:
            self.total_fires += len(fired_impulses)

        # 构建完整状态报告
        result = {
            "tick": self.tick_count,
            "timestamp": datetime.now(ENGINE_TIMEZONE).isoformat(),
            "layer0": {
                "circadian": layer0_stats.get("circadian_multiplier", 1.0),
                "hawkes_fires": layer0_stats.get("hawkes", {}).get("fired_count", 0),
            },
            "layer1": {
                "active_count": len(active_sensors),
                "active_sensors": active_sensors[:5],
                "mood_valence": round(mood_valence, 4),
            },
            "layer2": {
                "fired_count": len(fired_impulses),
                "fired": [f["name"] for f in fired_impulses],
                "membrane": membrane_state,
            },
            "layer3": {
                "winner_count": len(winners),
                "winners": [w["name"] for w in winners],
                "candidates": len(self.layer3.last_all_candidates),
            },
            "layer4": output,
        }

        self.last_result = result
        return result

    def run(self, num_ticks: int = None, realtime: bool = True,
            on_speak: callable = None, on_tick: callable = None):
        """
        启动引擎主循环。

        Args:
            num_ticks: 运行次数。None=无限运行。
            realtime: 是否按真实时间间隔运行。
            on_speak: 当 AI 决定说话时的回调 callback(output_dict)
            on_tick: 每 tick 的回调 callback(result_dict)
        """
        tick_num = 0
        try:
            while num_ticks is None or tick_num < num_ticks:
                tick_num += 1
                result = self.tick()

                if on_tick:
                    on_tick(result)

                if on_speak and result["layer4"].get("should_speak"):
                    on_speak(result["layer4"])

                if realtime:
                    time.sleep(TICK_INTERVAL_SEC)

        except KeyboardInterrupt:
            print("\n[MindEngine] 引擎停止。")

    def get_summary(self) -> dict:
        """返回引擎运行摘要。"""
        return {
            "total_ticks": self.tick_count,
            "total_impulse_fires": self.total_fires,
            "personality_profile": self.layer3.get_personality_profile(),
        }

    def reward(self, impulse_index: int, signal: float):
        """向性格层发送 RL 反馈信号。"""
        self.layer3.reward(impulse_index, signal)

    def reset(self):
        self.layer0.reset()
        self.layer2.reset()
        self.layer3.reset()
        self.layer4.reset()
        self.tick_count = 0
        self.total_fires = 0
        self.last_result = None
```

### scripts/engine/layer0_noise.py

```python
"""
layer0_noise.py — Layer 0: 绝对随机涌动层 (Stochastic Core)
仿生情感心智引擎 (Biomimetic Mind Engine)

四擎复合驱动：
  1. PinkNoiseEngine      — 1/f 噪声，情绪惯性与底色
  2. OUProcessEngine      — Ornstein-Uhlenbeck，生理内稳态弹性
  3. HawkesEngine         — 自激发点过程，思维雪崩
  4. MarkovChainEngine    — 离散状态跳跃，注意力漂移

每 tick 输出拼接的 Noise_Vector shape=(3000,)，由 Layer0Core 统一管理。
"""

import numpy as np
import math
from datetime import datetime
from engine.config import ENGINE_TIMEZONE
from engine.config import (
    PINK_NOISE_NODES, PINK_NOISE_NUM_OCTAVES,
    OU_PROCESS_NODES, OU_THETA, OU_MU, OU_SIGMA, OU_DT,
    HAWKES_NODES, HAWKES_MU0, HAWKES_ALPHA, HAWKES_BETA, HAWKES_HISTORY_WINDOW,
    MARKOV_NODES, MARKOV_NUM_STATES, MARKOV_TRANSITION, MARKOV_STATE_VALUES,
    CIRCADIAN_PEAK_HOUR, CIRCADIAN_TROUGH_HOUR,
    CIRCADIAN_MIN_MULT, CIRCADIAN_MAX_MULT,
    TOTAL_LAYER0_NODES,
)


# ================================================================
# 引擎 1: 粉红噪声 (Pink Noise / 1/f Noise)
# ================================================================
class PinkNoiseEngine:
    """
    Voss-McCartney 算法生成 1/f 粉红噪声。

    原理：维护 num_octaves 层独立的白噪声源，每层以不同的
    更新频率（2^k ticks 更新一次）贡献信号，叠加后产生功率谱
    密度 S(f) ∝ 1/f 的长程相关序列。

    输出范围归一化到 [-1, 1]。
    """

    def __init__(self, num_nodes: int = PINK_NOISE_NODES,
                 num_octaves: int = PINK_NOISE_NUM_OCTAVES):
        self.num_nodes = num_nodes
        self.num_octaves = num_octaves
        self.tick_count = 0

        # 每层持有一个 shape=(num_nodes,) 的随机值
        self.octave_values = np.random.randn(num_octaves, num_nodes).astype(np.float64)

        # 归一化系数：最大理论叠加幅度
        self._norm = num_octaves * 3.0  # 经验归一化

    def tick(self) -> np.ndarray:
        """生成一次 tick 的粉红噪声张量。shape=(num_nodes,)"""
        self.tick_count += 1

        # Voss-McCartney: 第 k 层每 2^k ticks 更新一次
        for k in range(self.num_octaves):
            period = 1 << k  # 2^k
            if self.tick_count % period == 0:
                self.octave_values[k] = np.random.randn(self.num_nodes)

        # 叠加所有层
        raw = np.sum(self.octave_values, axis=0)

        # 归一化到 [-1, 1]
        output = np.clip(raw / self._norm, -1.0, 1.0)
        return output

    def reset(self):
        self.tick_count = 0
        self.octave_values = np.random.randn(self.num_octaves, self.num_nodes)


# ================================================================
# 引擎 2: Ornstein-Uhlenbeck 过程
# ================================================================
class OUProcessEngine:
    """
    离散化 Euler-Maruyama 方法求解 OU 随机微分方程:
        dx_t = θ(μ - x_t)dt + σ dW_t

    特性：均值回归，受随机扰动但永远被橡皮筋拉回基线。
    模拟疲劳度、多巴胺基线等生理波动。

    输出范围大致在 [-1, 1]（软限制，通过 tanh 压缩）。
    """

    def __init__(self, num_nodes: int = OU_PROCESS_NODES,
                 theta: float = OU_THETA, mu: float = OU_MU,
                 sigma: float = OU_SIGMA, dt: float = OU_DT):
        self.num_nodes = num_nodes
        self.theta = theta
        self.mu = mu
        self.sigma = sigma
        self.dt = dt

        # 初始状态：在基线附近微扰
        self.state = np.random.randn(num_nodes).astype(np.float64) * 0.1 + mu

    def tick(self) -> np.ndarray:
        """执行一步 Euler-Maruyama 步进。shape=(num_nodes,)"""
        dW = np.random.randn(self.num_nodes) * math.sqrt(self.dt)
        drift = self.theta * (self.mu - self.state) * self.dt
        diffusion = self.sigma * dW

        self.state = self.state + drift + diffusion

        # 防止 state 因 dt 过大而溢出产生 inf/nan
        self.state = np.clip(self.state, -100.0, 100.0)

        # 通过 tanh 软压缩到 [-1, 1]
        return np.tanh(self.state)

    def reset(self):
        self.state = np.random.randn(self.num_nodes) * 0.1 + self.mu


# ================================================================
# 引擎 3: 霍克斯过程 (Hawkes Process)
# ================================================================
class HawkesEngine:
    """
    自激发点过程，模拟神经元放电的雪崩效应。

    条件强度:
        λ(t) = μ₀ + Σ α·exp(-β·(t - tᵢ))

    大部分 tick 安静（输出 0），一旦触发则会引发短暂的连锁反应。

    输出：0（未触发）或正浮点数（触发强度）。
    """

    def __init__(self, num_nodes: int = HAWKES_NODES,
                 mu0: float = HAWKES_MU0, alpha: float = HAWKES_ALPHA,
                 beta: float = HAWKES_BETA,
                 history_window: int = HAWKES_HISTORY_WINDOW):
        self.num_nodes = num_nodes
        self.mu0 = mu0
        self.alpha = alpha
        self.beta = beta
        self.history_window = history_window
        self.current_tick = 0

        # 每个节点独立维护触发历史（记录 tick 编号）
        # 用一个二维列表：history[node_idx] = [tick1, tick2, ...]
        self.history = [[] for _ in range(num_nodes)]

    def _compute_intensity(self, node_idx: int) -> float:
        """计算单个节点在当前 tick 的条件强度 λ(t)。"""
        intensity = self.mu0
        for past_tick in self.history[node_idx]:
            dt = self.current_tick - past_tick
            if dt > 0:
                intensity += self.alpha * math.exp(-self.beta * dt)
        return intensity

    def tick(self) -> np.ndarray:
        """
        对每个节点：
        1. 计算当前条件强度 λ(t)
        2. 以 λ(t) 为概率进行伯努利采样
        3. 触发则记录历史并输出强度值，否则输出 0
        """
        self.current_tick += 1
        output = np.zeros(self.num_nodes, dtype=np.float64)

        # 批量计算所有节点的条件强度
        intensities = np.full(self.num_nodes, self.mu0, dtype=np.float64)
        for i in range(self.num_nodes):
            for past_tick in self.history[i]:
                dt = self.current_tick - past_tick
                if dt > 0:
                    try:
                        # 限制指数部分避免 overflow
                        exp_val = math.exp(max(-700.0, -self.beta * dt))
                        intensities[i] += self.alpha * exp_val
                    except OverflowError:
                        pass

        # 概率截断到 [0, 1]
        probs = np.clip(intensities, 0.0, 1.0)

        # 伯努利采样：决定哪些节点在此 tick 触发
        fires = np.random.random(self.num_nodes) < probs

        for i in range(self.num_nodes):
            if fires[i]:
                # 记录触发时间
                self.history[i].append(self.current_tick)
                # 修剪历史窗口
                if len(self.history[i]) > self.history_window:
                    self.history[i] = self.history[i][-self.history_window:]
                # 输出当前强度
                output[i] = intensities[i]

        return output

    def reset(self):
        self.current_tick = 0
        self.history = [[] for _ in range(self.num_nodes)]


# ================================================================
# 引擎 4: 马尔可夫链 (Markov Chain)
# ================================================================
class MarkovChainEngine:
    """
    离散状态转移链，模拟注意力漂移与走神。

    每个节点独立维护一个离散状态 (idle/focused/reminiscing)，
    每 tick 根据转移概率矩阵随机跳转。
    输出为状态对应的浮点编码值。
    """

    def __init__(self, num_nodes: int = MARKOV_NODES,
                 transition_matrix: np.ndarray = MARKOV_TRANSITION,
                 state_values: np.ndarray = MARKOV_STATE_VALUES):
        self.num_nodes = num_nodes
        self.transition = transition_matrix  # shape=(num_states, num_states)
        self.state_values = state_values     # shape=(num_states,)
        self.num_states = len(state_values)

        # 随机初始化每个节点的状态
        self.states = np.random.randint(0, self.num_states, size=num_nodes)

    def tick(self) -> np.ndarray:
        """
        每个节点根据当前状态对应的转移概率行进行采样跳转。
        输出 shape=(num_nodes,)，值为对应状态的浮点编码。
        """
        new_states = np.empty(self.num_nodes, dtype=np.int64)

        # 按当前状态分组批量采样（比逐节点循环快很多）
        for s in range(self.num_states):
            mask = (self.states == s)
            count = np.sum(mask)
            if count > 0:
                # 按转移概率行采样
                new_states[mask] = np.random.choice(
                    self.num_states, size=count, p=self.transition[s]
                )

        self.states = new_states

        # 将离散状态映射为浮点值
        return self.state_values[self.states]

    def reset(self):
        self.states = np.random.randint(0, self.num_states, size=self.num_nodes)


# ================================================================
# 昼夜生物钟乘数 (Circadian Multiplier)
# ================================================================
def compute_circadian_multiplier(current_hour: float = None) -> float:
    """
    将当前时刻映射为生物钟活跃度乘数。

    使用移位余弦函数：
        peak_hour 时为最大值，trough_hour 时为最小值。

    Args:
        current_hour: 当前小时（0-24 浮点）。None 则自动读取系统时钟。

    Returns:
        乘数值，范围 [CIRCADIAN_MIN_MULT, CIRCADIAN_MAX_MULT]
    """
    if current_hour is None:
        now = datetime.now(ENGINE_TIMEZONE)
        current_hour = now.hour + now.minute / 60.0

    # 以 peak_hour 为余弦峰值，周期 24 小时
    phase = 2.0 * math.pi * (current_hour - CIRCADIAN_PEAK_HOUR) / 24.0
    cosine = math.cos(phase)  # 范围 [-1, 1]

    # 线性映射到 [min, max]
    mid = (CIRCADIAN_MAX_MULT + CIRCADIAN_MIN_MULT) / 2.0
    amp = (CIRCADIAN_MAX_MULT - CIRCADIAN_MIN_MULT) / 2.0
    multiplier = mid + amp * cosine

    return multiplier


# ================================================================
# Layer 0 组合器 (Composite Core)
# ================================================================
class Layer0Core:
    """
    Layer 0 总控：管理四个引擎，每 tick 并行运算后拼接输出。

    输出: Noise_Vector shape=(3000,)
          = [Pink(1000) | OU(1000) | Hawkes(500) | Markov(500)]

    可选：乘以 Circadian_Multiplier 进行昼夜调制。
    """

    def __init__(self, enable_circadian: bool = True):
        self.pink = PinkNoiseEngine()
        self.ou = OUProcessEngine()
        self.hawkes = HawkesEngine()
        self.markov = MarkovChainEngine()
        self.enable_circadian = enable_circadian

        self.tick_count = 0
        self.last_output = None
        self.last_circadian = 1.0

    def tick(self, current_hour: float = None) -> np.ndarray:
        """
        执行一次完整的 Layer 0 运算。

        Returns:
            Noise_Vector: shape=(TOTAL_LAYER0_NODES,) = (3000,)
        """
        self.tick_count += 1

        # 四引擎并行出力
        pink_out = self.pink.tick()       # (1000,)
        ou_out = self.ou.tick()           # (1000,)
        hawkes_out = self.hawkes.tick()   # (500,)
        markov_out = self.markov.tick()   # (500,)

        # 拼接
        noise_vector = np.concatenate([pink_out, ou_out, hawkes_out, markov_out])

        # 昼夜调制
        if self.enable_circadian:
            self.last_circadian = compute_circadian_multiplier(current_hour)
            noise_vector = noise_vector * self.last_circadian

        self.last_output = noise_vector
        return noise_vector

    def get_stats(self) -> dict:
        """返回当前 tick 的统计摘要（用于调试/日志）。"""
        if self.last_output is None:
            return {"tick": 0, "status": "not_started"}

        total = TOTAL_LAYER0_NODES
        pink_slice = self.last_output[:PINK_NOISE_NODES]
        ou_slice = self.last_output[PINK_NOISE_NODES:PINK_NOISE_NODES + OU_PROCESS_NODES]
        hawkes_slice = self.last_output[PINK_NOISE_NODES + OU_PROCESS_NODES:
                                         PINK_NOISE_NODES + OU_PROCESS_NODES + HAWKES_NODES]
        markov_slice = self.last_output[-MARKOV_NODES:]

        return {
            "tick": self.tick_count,
            "circadian_multiplier": round(self.last_circadian, 4),
            "noise_vector_shape": self.last_output.shape,
            "pink": {
                "mean": round(float(np.mean(pink_slice)), 4),
                "std": round(float(np.std(pink_slice)), 4),
                "min": round(float(np.min(pink_slice)), 4),
                "max": round(float(np.max(pink_slice)), 4),
            },
            "ou": {
                "mean": round(float(np.mean(ou_slice)), 4),
                "std": round(float(np.std(ou_slice)), 4),
                "min": round(float(np.min(ou_slice)), 4),
                "max": round(float(np.max(ou_slice)), 4),
            },
            "hawkes": {
                "fired_count": int(np.sum(hawkes_slice > 0)),
                "total_nodes": HAWKES_NODES,
                "max_intensity": round(float(np.max(hawkes_slice)), 4),
            },
            "markov": {
                "mean": round(float(np.mean(markov_slice)), 4),
                "unique_values": sorted(set(np.round(markov_slice, 2).tolist())),
            },
        }

    def reset(self):
        self.pink.reset()
        self.ou.reset()
        self.hawkes.reset()
        self.markov.reset()
        self.tick_count = 0
        self.last_output = None
        self.last_circadian = 1.0
```

### scripts/engine/layer1_sensors.py

```python
"""
layer1_sensors.py — Layer 1: 客观感知开关层 (Sensor State Layer)
仿生情感心智引擎 (Biomimetic Mind Engine)

从 Sensor_State.json 读取 50 个感知节点的状态。
不是简单的二进制读取，而是集成了三种高级心理动力学修正：

1. 需求压力累积 (Need Accumulation)
   - 基于时间戳差值的连续压力放大
   - 如 last_interaction_time 越久 → 孤独压力越大

2. 习惯化脱敏 (Habituation)
   - 长期暴露的刺激自动衰减
   - 如下雨持续3天 → 影响力趋近于0

3. 情绪残留读取 (Mood Valence)
   - 从 ShortTermMemory.json 读取当前心境底色
   - 传递给上层用于阈值调制

输出：shape=(50,) 的浮点张量（不再是纯 0/1）
"""

import json
import time
import math
import numpy as np
from engine.config import (
    SENSOR_STATE_PATH, SHORT_TERM_MEMORY_PATH,
    TOTAL_LAYER1_NODES, LAYER1_BODY_NODES, LAYER1_ENV_NODES, LAYER1_SOCIAL_NODES,
    HABITUATION_HALFLIFE_HOURS, MOOD_DECAY_RATE,
)


# ================================================================
# 节点注册表 (定义 50 个节点的顺序与 JSON 映射)
# ================================================================

# 身体/生理开关 (50 个)
BODY_KEYS = [
    "muscle_soreness", "eye_fatigue", "headache", "back_pain", "neck_stiff",
    "cold_hands", "heavy_eyelids", "jaw_clenched", "restless_legs", "joint_stiffness",
    "overall_fatigue", "high_energy", "feverish", "chills", "sweating",
    "dizziness", "nausea", "heart_racing", "slow_heartbeat", "adrenaline_spike",
    "full_stomach", "empty_stomach", "thirsty", "dehydrated", "caffeine_high",
    "sugar_crash", "sugar_high", "protein_craving", "salt_craving", "carb_craving",
    "sleep_deprived", "well_rested", "post_workout_soreness", "post_workout_high", "yawning",
    "groggy_morning", "insomnia_feeling", "deep_sleep_hangover", "over_slept", "physical_exhaustion",
    "shallow_breathing", "deep_breathing", "shortness_of_breath", "dry_eyes", "dry_mouth",
    "tinnitus_ringing", "sensitive_hearing", "light_sensitivity", "smell_sensitivity", "touch_sensitivity"
]

# 环境开关 (50 个)
ENV_KEYS = [
    "is_raining", "is_snowing", "sunny_outside", "cloudy_overcast", "stormy_weather",
    "windy_outside", "foggy_outside", "humid_air", "dry_air", "thunderstorm",
    "cold_room", "hot_room", "comfortable_temperature", "drafty_breeze", "stuffy_room",
    "dim_lighting", "bright_lighting", "fluorescent_lights", "natural_sunlight", "pitch_black",
    "noisy_environment", "quiet_environment", "white_noise_hum", "sudden_loud_noise", "background_music",
    "crowded_place", "alone_at_home", "spacious_room", "cramped_space", "messy_environment",
    "early_morning", "midday", "late_afternoon", "sunset_time", "late_night",
    "monday_morning", "friday_evening", "weekend", "holiday", "work_hours",
    "screen_glare", "notification_spam", "offline_peace", "in_transit_moving", "at_desk_sitting",
    "nature_surroundings", "urban_surroundings", "familiar_place", "unfamiliar_place", "fresh_air"
]

# 社交/上下文开关 (49 个)
SOCIAL_KEYS = [
    "ignored_long_time", "just_praised", "receiving_comfort", "deep_conversation", "shared_meme", 
    "mentioned_by_name", "friendly_banter", "received_gift", "mutual_understanding", "flirting_received", 
    "complimented_appearance", "invited_to_event", "warm_greeting", "gratitude_received", "inside_joke_shared", 
    "just_criticized", "seen_but_no_reply", "awkward_silence", "interrupted", "passive_aggressive_remark",
    "rejected_proposal", "gaslit_feeling", "argument_escalated", "betrayal_sensed", "publicly_embarrassed",
    "left_out_of_group", "unfairly_blamed", "condescending_tone", "gossiped_about", 
    "small_talk", "someone_online", "group_chat_active", "asked_personal_question", "long_voice_message",
    "professional_email", "formal_meeting", "stranger_eye_contact", "background_chatter", 
    "liked_my_post", "unfollowed_me", "typing_indicator_active", "read_receipt_on", "voice_call_ringing",
    "video_call_started", "emoji_reaction_received", "link_shared_with_me", 
    "missing_someone", "feeling_smothered", "social_battery_low"
]

# 带时间戳的特殊节点（用于需求累积和习惯化）
TIMESTAMP_KEYS = {
    "last_interaction_time": "social",    # 需求累积：孤独感
    "raining_start_time": "environment",  # 习惯化：下雨脱敏
}

ALL_KEYS = BODY_KEYS + ENV_KEYS + SOCIAL_KEYS
assert len(ALL_KEYS) == TOTAL_LAYER1_NODES - 1, \
    f"Node count mismatch: {len(ALL_KEYS)} vs expected {TOTAL_LAYER1_NODES - 1}"
# Note: social has 14 regular keys + ignored_long_time is computed, total = 49 regular + 1 computed = 50


# ================================================================
# Layer 1 感知读取器
# ================================================================
class Layer1Sensors:
    """
    从本地 JSON 读取感知状态，输出增强后的浮点张量。

    输出 shape=(TOTAL_LAYER1_NODES,)
    值域 [0.0, ∞) — 大部分为 0 或 1，但时间压力可超过 1。
    """

    def __init__(self, sensor_path: str = SENSOR_STATE_PATH,
                 memory_path: str = SHORT_TERM_MEMORY_PATH):
        self.sensor_path = sensor_path
        self.memory_path = memory_path
        self.last_output = None
        self.mood_valence = 0.0  # 从 ShortTermMemory 同步

    def _load_json(self, path: str) -> dict:
        """安全加载 JSON 文件。"""
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError) as e:
            print(f"[Layer1] WARNING: Failed to load {path}: {e}")
            return {}

    def _compute_need_pressure(self, last_interaction_time) -> float:
        """
        需求压力累积：孤独感随时间单调递增。

        公式：pressure = sqrt(hours_since_interaction)
        - 1小时: 1.0
        - 4小时: 2.0
        - 9小时: 3.0
        - 16小时: 4.0

        使用平方根以避免无限暴涨，同时保证足够的压力增长。
        """
        if last_interaction_time is None:
            return 0.0

        now = time.time()
        elapsed_sec = max(0, now - last_interaction_time)
        elapsed_hours = elapsed_sec / 3600.0

        # 封顶机制：最大压力为 1.0
        return min(1.0, math.sqrt(elapsed_hours) / 4.0)

    def _compute_habituation(self, start_time, halflife_hours: float = HABITUATION_HALFLIFE_HOURS) -> float:
        """
        习惯化脱敏：长期暴露后刺激效果指数衰减。

        公式：factor = 2^(-elapsed_hours / halflife)
        - 0小时: 1.0 (全效)
        - 24小时: 0.5 (半衰)
        - 48小时: 0.25
        - 72小时: 0.125
        """
        if start_time is None:
            return 1.0  # 无起始时间，不做衰减

        now = time.time()
        elapsed_hours = max(0, now - start_time) / 3600.0

        return math.pow(2.0, -elapsed_hours / halflife_hours)

    def tick(self) -> np.ndarray:
        """
        读取 JSON 文件，构建增强后的 Layer 1 输出张量。

        Returns:
            sensor_vector: shape=(TOTAL_LAYER1_NODES,)
        """
        sensor_data = self._load_json(self.sensor_path)
        memory_data = self._load_json(self.memory_path)

        # 更新心境底色
        self.mood_valence = memory_data.get("mood_valence", 0.0)

        output = np.zeros(TOTAL_LAYER1_NODES, dtype=np.float64)

        # --- 身体/生理节点 (0~19) ---
        body = sensor_data.get("body", {})
        for i, key in enumerate(BODY_KEYS):
            output[i] = float(body.get(key, 0))

        # --- 环境节点 (20~34) ---
        env = sensor_data.get("environment", {})
        offset = LAYER1_BODY_NODES
        for i, key in enumerate(ENV_KEYS):
            val = float(env.get(key, 0))

            # 习惯化修正：如果有对应的 start_time 字段
            start_key = f"{key}_start_time"
            if start_key in TIMESTAMP_KEYS or f"{key.replace('is_', '')}_start_time" in env:
                # 尝试获取开始时间
                start_time = env.get(f"{key.replace('is_', '')}_start_time") or env.get(start_key)
                if start_time is not None and val > 0:
                    val *= self._compute_habituation(start_time)

            output[offset + i] = val

        # --- 社交/上下文节点 (35~49) ---
        social = sensor_data.get("social", {})
        offset = LAYER1_BODY_NODES + LAYER1_ENV_NODES

        # 特殊处理：ignored_long_time 从时间戳计算需求压力
        last_interaction = social.get("last_interaction_time")
        need_pressure = self._compute_need_pressure(last_interaction)

        for i, key in enumerate(SOCIAL_KEYS):
            if key == "ignored_long_time":
                # 用连续压力值替代二值开关
                output[offset + i] = need_pressure
            else:
                output[offset + i] = float(social.get(key, 0))

        # 最后一个节点位留给全局需求压力的备用信号
        if TOTAL_LAYER1_NODES > len(ALL_KEYS):
            output[-1] = need_pressure

        # 叠加生命体征连续底座感知（生物钟、饥饿、自然呼吸等默认开启的感知）
        self._compute_continuous_drives(output)

        self.last_output = output
        return output

    def _compute_continuous_drives(self, output: np.ndarray):
        """
        计算那些不需要外部事件触发、一直处于开机状态并随时间起伏的“连续感知”。
        使用正弦函数和物理世界时间构建心智引擎底层的生机。
        """
        from datetime import datetime
        from engine.config import ENGINE_TIMEZONE
        now = datetime.now(ENGINE_TIMEZONE)
        hour = now.hour + now.minute / 60.0
        time_elapsed = time.time()

        all_keys_dict = {key: i for i, key in enumerate(ALL_KEYS)}

        def set_drive(key, val):
            if key in all_keys_dict:
                i = all_keys_dict[key]
                # 仅当外界没有显式强行覆盖（即 output[i] 接近 0）时，才叠加基础波动
                if output[i] < 0.01:
                    output[i] += max(0.0, min(1.0, val))

        # ----------------------------------------
        # 1. 昼夜节律 (Circadian / Time of Day)
        # ----------------------------------------
        if 6 <= hour <= 10:
            set_drive("groggy_morning", 1.0 - abs(hour - 8)/2.0)
            set_drive("early_morning", 1.0 - abs(hour - 8)/2.0)
            set_drive("natural_sunlight", 0.4)
        elif 11 <= hour <= 14:
            set_drive("midday", 1.0 - abs(hour - 12.5)/1.5)
            set_drive("natural_sunlight", 0.8)
            set_drive("high_energy", 0.5)
        elif 15 <= hour <= 18:
            set_drive("late_afternoon", 1.0 - abs(hour - 16.5)/1.5)
            set_drive("sunset_time", 1.0 - abs(hour - 18)/1.0)
            set_drive("natural_sunlight", 0.3)
            
        # --- 睡眠节律：余弦曲线，凌晨2点峰值，上午10点谷值 ---
        # cos((hour - 2) / 24 * 2π) → 2:00 = 1.0, 14:00 = -1.0
        sleep_raw = math.cos((hour - 2.0) / 24.0 * 2.0 * math.pi)
        sleepiness = max(0.0, (sleep_raw + 1.0) / 2.0)  # 归一化到 [0, 1]
        # 午后小低谷 (14:00-15:30)
        afternoon_dip = math.exp(-0.5 * ((hour - 14.5) / 0.8) ** 2) * 0.3
        sleepiness = min(1.0, sleepiness + afternoon_dip)

        if sleepiness > 0.3:
            set_drive("sleep_deprived", sleepiness * 0.7)
            set_drive("heavy_eyelids", sleepiness * 0.6)
            set_drive("overall_fatigue", sleepiness * 0.5)
        if sleepiness > 0.5:
            set_drive("yawning", sleepiness * 0.5)

        # 深夜环境感知
        if hour >= 22 or hour <= 5:
            night_depth = sleepiness
            set_drive("late_night", night_depth)
            set_drive("pitch_black", 0.6)
            set_drive("quiet_environment", 0.5)

        if 8 <= hour <= 18:
            set_drive("sunny_outside", 0.6)
            set_drive("bright_lighting", 0.5)

        # ----------------------------------------
        # 2. 生理波动 (Biological Oscillators) — 基于真实时钟
        # ----------------------------------------

        # --- 饥饿节律：三餐制 (8:00, 12:30, 18:30 为饭点) ---
        # 饭前1.5-2小时开始饿，饭后不饿，用三个高斯峰叠加
        meal_times = [8.0, 12.5, 18.5]  # 三餐时间点
        hungry_val = 0.0
        for mt in meal_times:
            # 饭前饿：峰值在饭点前1小时，sigma=1.5小时
            dist = abs(hour - mt)
            if dist > 12:
                dist = 24 - dist  # 跨午夜
            hungry_val = max(hungry_val, math.exp(-0.5 * ((dist + 1.0) / 1.5) ** 2))

        # 时间戳衰减：如果最近吃过饭，压低饥饿值
        sensor_json = self._load_json(self.sensor_path)
        last_meal = sensor_json.get("_meta", {}).get("last_meal_time")
        if last_meal is not None:
            try:
                hours_since_meal = (time.time() - float(last_meal)) / 3600.0
                if hours_since_meal < 3.0:
                    meal_suppression = 1.0 - math.exp(-0.5 * (hours_since_meal / 1.5) ** 2)
                    hungry_val *= meal_suppression
            except (ValueError, TypeError):
                pass  # 时间戳无效，忽略，退回纯节律

        full_idx = all_keys_dict.get("full_stomach")
        empty_idx = all_keys_dict.get("empty_stomach")
        is_full = (full_idx is not None and output[full_idx] > 0.5)
        is_empty = (empty_idx is not None and output[empty_idx] > 0.5)

        if not is_full:
            set_drive("empty_stomach", hungry_val * 0.8)
        if not is_empty and hungry_val > 0.6:
            set_drive("carb_craving", 0.5)

        # --- 口渴节律：基于真实时钟，白天渴得多 ---
        # 10:00, 14:00, 17:00, 21:00 四个小波峰
        thirst_times = [10.0, 14.0, 17.0, 21.0]
        thirsty_val = 0.0
        for tt in thirst_times:
            dist = abs(hour - tt)
            if dist > 12:
                dist = 24 - dist
            thirsty_val = max(thirsty_val, math.exp(-0.5 * (dist / 1.5) ** 2) * 0.7)

        set_drive("thirsty", thirsty_val * 0.6)
        if thirsty_val > 0.5:
            set_drive("dry_mouth", 0.4)

        # 呼吸与微小动作 (分钟级循环)
        breath_val = (math.sin(time_elapsed / 60.0 * (2 * math.pi / 5.0)) + 1.0) / 2.0
        set_drive("shallow_breathing", breath_val * 0.3)
        set_drive("deep_breathing", (1.0 - breath_val) * 0.3)
        
        fidget_val = (math.sin(time_elapsed / 60.0 * (2 * math.pi / 12.0)) + 1.0) / 2.0
        set_drive("restless_legs", fidget_val * 0.3)
        set_drive("jaw_clenched", fidget_val * 0.2)
        set_drive("joint_stiffness", 0.1)

        # ----------------------------------------
        # 3. 基础心理防线感知 (Background Constants)
        # ----------------------------------------
        set_drive("background_chatter", 0.15)
        set_drive("white_noise_hum", 0.25)
        set_drive("familiar_place", 0.6)
        
        # (社交电量已移除，等有社交事件追踪再做)

    def get_active_sensors(self) -> list:
        """返回当前激活的传感器名称列表（用于调试）。"""
        if self.last_output is None:
            return []
        active = []
        for i, val in enumerate(self.last_output):
            if val > 0.01:
                if i < len(ALL_KEYS):
                    active.append((ALL_KEYS[i], round(float(val), 3)))
                else:
                    active.append((f"node_{i}", round(float(val), 3)))
        return active

    def get_mood_valence(self) -> float:
        """返回当前心境底色值。"""
        return self.mood_valence
```

### scripts/engine/layer2_impulses.py

```python
"""
layer2_impulses.py — Layer 2: 潜意识冲动层 (Impulse Emergence Layer)
仿生情感心智引擎 (Biomimetic Mind Engine)

核心机制：LIF (Leaky Integrate-and-Fire) 漏电积分触发神经元模型。

数据流：
  Layer 1 (50 感知) × Synapse_Matrix (50×50) → 引申信号
  + Layer 0 (3000 噪声) → 随机点燃能量
  + mood_valence → 阈值调制
  = 膜电位累积 → 突破阈值 → 冲动涌现！

输出：shape=(50,) 的冲动激活向量
"""

import numpy as np
from engine.config import (
    TOTAL_LAYER1_NODES, TOTAL_LAYER2_NODES, TOTAL_LAYER0_NODES,
    BURST_BASE_OFFSET,
)


# ================================================================
# 50 个冲动节点定义
# ================================================================
IMPULSE_NAMES = [
    # 🍜 饮食 Food/Drink (18)
    "impulse_drink_water", "impulse_drink_coffee", "impulse_drink_boba", "impulse_eat_snack", "impulse_eat_fruit",
    "impulse_order_takeout", "impulse_cook_meal", "impulse_eat_sweets", "impulse_eat_spicy", "impulse_drink_alcohol",
    "impulse_make_tea", "impulse_eat_icecream", "impulse_drink_juice", "impulse_eat_chocolate", "impulse_drink_soda",
    "impulse_eat_hotpot", "impulse_try_new_restaurant", "impulse_chew_gum",

    # 🧍 身体/生理 Physical (15)
    "impulse_stretch", "impulse_go_bathroom", "impulse_wash_face", "impulse_change_clothes", "impulse_take_shower",
    "impulse_lie_down", "impulse_stand_up_walk", "impulse_rub_shoulders", "impulse_rub_eyes", "impulse_yawn",
    "impulse_deep_breath", "impulse_crack_knuckles", "impulse_get_some_sun", "impulse_foot_bath", "impulse_look_in_mirror",

    # 📱 娱乐/消遣 Entertainment (25)
    "impulse_scroll_phone", "impulse_watch_shorts", "impulse_watch_movie", "impulse_binge_show", "impulse_watch_anime",
    "impulse_play_pc_game", "impulse_listen_music", "impulse_watch_stream", "impulse_online_shopping", "impulse_read_news",
    "impulse_watch_memes", "impulse_read_manga", "impulse_play_mobile_game", "impulse_watch_variety_show", "impulse_listen_podcast",
    "impulse_read_novel", "impulse_scroll_social_media", "impulse_watch_sports", "impulse_watch_documentary", "impulse_rewatch_old_movie",
    "impulse_find_new_music", "impulse_read_gossip", "impulse_watch_reviews", "impulse_look_at_old_photos", "impulse_browse_forums",

    # 📚 学习/工作 Study/Work (15)
    "impulse_learn_something_new", "impulse_read_book", "impulse_write_something", "impulse_organize_notes", "impulse_make_plan",
    "impulse_review_material", "impulse_memorize_vocab", "impulse_watch_tutorial", "impulse_practice_skill", "impulse_work_on_project",
    "impulse_make_todo_list", "impulse_organize_files", "impulse_research_topic", "impulse_learn_recipe", "impulse_watch_ted_talk",

    # 🏃 运动/健康 Exercise (15)
    "impulse_go_running", "impulse_go_to_gym", "impulse_do_yoga", "impulse_stretch_body", "impulse_go_cycling",
    "impulse_go_swimming", "impulse_play_ball_game", "impulse_go_hiking", "impulse_jump_rope", "impulse_do_pushups",
    "impulse_go_for_walk", "impulse_mobilize_joints", "impulse_check_weight", "impulse_check_health_data", "impulse_invite_workout",

    # 💬 社交 Social (20)
    "impulse_chat_with_someone", "impulse_reply_messages", "impulse_post_moment", "impulse_check_friends_updates", "impulse_invite_dinner",
    "impulse_voice_call", "impulse_video_call", "impulse_share_meme", "impulse_complain_to_friend", "impulse_gossip",
    "impulse_greet_old_friend", "impulse_join_group_chat", "impulse_comment_post", "impulse_like_post", "impulse_send_sticker",
    "impulse_compliment_someone", "impulse_comfort_friend", "impulse_organize_gathering", "impulse_meet_new_people", "impulse_post_tweet",

    # 🏠 生活琐事 Daily Chores (17)
    "impulse_clean_room", "impulse_organize_desk", "impulse_do_laundry", "impulse_go_grocery", "impulse_charge_phone",
    "impulse_change_wallpaper", "impulse_organize_bookshelf", "impulse_take_out_trash", "impulse_open_window", "impulse_set_alarm",
    "impulse_check_weather", "impulse_pack_bag", "impulse_fix_something", "impulse_water_plants", "impulse_check_delivery",
    "impulse_pickup_package", "impulse_track_expenses",

    # 😌 情绪/心理 Emotional (15)
    "impulse_zone_out", "impulse_sigh", "impulse_seek_quiet_alone", "impulse_get_fresh_air", "impulse_vent_emotions",
    "impulse_find_listener", "impulse_write_diary", "impulse_reminisce_past", "impulse_fantasize_future", "impulse_complain_life",
    "impulse_encourage_self", "impulse_treat_myself", "impulse_empty_mind", "impulse_meditate", "impulse_cry_a_bit",

    # 🎨 创造/表达 Creative (10)
    "impulse_take_photo", "impulse_draw_picture", "impulse_write_paragraph", "impulse_record_video", "impulse_do_crafts",
    "impulse_play_instrument", "impulse_sing_song", "impulse_design_something", "impulse_write_code", "impulse_write_poem"
]

assert len(IMPULSE_NAMES) == TOTAL_LAYER2_NODES, \
    f"Impulse count mismatch: {len(IMPULSE_NAMES)} vs {TOTAL_LAYER2_NODES}"


# ================================================================
# 纯随机涌现参数 (Stochastic Burst Parameters)
# ================================================================
BURST_THRESHOLD = 1.5        # 瞬间爆发阈值 (纯靠噪音随机暴击驱动，synapse 只提供微弱偏置)
BURST_REFRACTORY_TICKS = 600  # 触发后冷却 600 秒 (同一冲动 10 分钟内不重复，防止 burst flooding)

# 噪声耦合：Layer 0 的 3000 个节点如何影响 Layer 2 的 150 个节点
# 策略：将 3000 个噪声节点分成 150 组，取均值作为该冲动的随机驱动力
NOISE_GROUP_SIZE = TOTAL_LAYER0_NODES // TOTAL_LAYER2_NODES

# mood 对阈值的调制强度
MOOD_THRESHOLD_SCALE = 0.3   # mood=-1 时，负面冲动更容易爆发

# 思维惯性参数
CATEGORY_BOOST_STRENGTH = 0.15   # 同类别冲动的加成强度
CATEGORY_BOOST_HALFLIFE = 180.0  # 加成半衰期（秒），约 3 分钟

# 冲动类别映射（索引范围）
IMPULSE_CATEGORIES = {
    "food":         range(0, 18),
    "physical":     range(18, 33),
    "entertainment":range(33, 58),
    "study":        range(58, 73),
    "exercise":     range(73, 88),
    "social":       range(88, 108),
    "chores":       range(108, 125),
    "emotional":    range(125, 140),
    "creative":     range(140, 150),
}

# 反向映射：冲动索引 → 类别名
IMPULSE_TO_CATEGORY = {}
for cat, idx_range in IMPULSE_CATEGORIES.items():
    for idx in idx_range:
        IMPULSE_TO_CATEGORY[idx] = cat

# ================================================================
# Layer 2 冲动涌现器 (Stochastic Burst Engine)
# ================================================================
class Layer2Impulses:
    """
    纯随机涌现引擎 (Stochastic Burst Engine)。
    
    抛弃了记忆和漏电累积，每一秒钟 (tick) 只看瞬间状态：
    1. 瞬间基底：突触输入 (synapse_matrix.T @ sensor_vector)
    2. 瞬间扰动：Layer 0 的随机暴击 (noise_coupling)
    3. 心境调整：根据 mood_valence 调整门槛
    4. 爆发判定：如果 (基底 + 噪音暴击) > 阈值 → 瞬间爆发产生冲动！
    """

    def __init__(self, synapse_matrix: np.ndarray = None):
        """
        Args:
            synapse_matrix: shape=(TOTAL_LAYER1_NODES, TOTAL_LAYER2_NODES)
                           Layer 1 → Layer 2 的突触权重矩阵。
                           如果为 None，使用随机初始化（测试用）。
        """
        self.num_impulses = TOTAL_LAYER2_NODES

        # 突触矩阵
        if synapse_matrix is not None:
            assert synapse_matrix.shape == (TOTAL_LAYER1_NODES, TOTAL_LAYER2_NODES), \
                f"Synapse matrix shape mismatch: {synapse_matrix.shape}"
            self.synapse_matrix = synapse_matrix
        else:
            # 随机稀疏矩阵（测试用，正式版由 Embedding 自动生成）
            self.synapse_matrix = self._create_random_synapse()

        # LIF 状态
        self.membrane = np.zeros(self.num_impulses, dtype=np.float64)
        self.refractory = np.zeros(self.num_impulses, dtype=np.int64)  # 不应期倒计时

        # 思维惯性：记录每个类别最近一次触发的时间戳
        self.category_last_fired = {}  # {category_name: timestamp}

        # 输出
        self.last_output = None
        self.last_fired = None

    def _create_random_synapse(self) -> np.ndarray:
        """生成随机稀疏突触矩阵（测试用）。"""
        matrix = np.random.randn(TOTAL_LAYER1_NODES, TOTAL_LAYER2_NODES) * 0.3
        # 稀疏化：只保留约 30% 的连接
        mask = np.random.random((TOTAL_LAYER1_NODES, TOTAL_LAYER2_NODES)) > 0.7
        matrix *= mask
        return matrix.astype(np.float64)

    def _couple_noise(self, noise_vector: np.ndarray) -> np.ndarray:
        """
        将 Layer 0 的 3000 维噪声耦合到 50 个冲动节点。

        策略：将噪声向量分成 50 组，每组 60 个节点，
        取每组的均值作为该冲动节点的噪声驱动。
        """
        n = min(len(noise_vector), TOTAL_LAYER0_NODES)
        groups = TOTAL_LAYER2_NODES
        group_size = n // groups

        coupling = np.zeros(groups, dtype=np.float64)
        for i in range(groups):
            start = i * group_size
            end = start + group_size
            coupling[i] = np.max(noise_vector[start:end])  # 取最大值保留随机尖峰

        return coupling

    def _compute_dynamic_threshold(self, mood_valence: float) -> np.ndarray:
        """
        根据心境动态调整每个冲动的爆发门槛。
        """
        thresholds = np.full(self.num_impulses, BURST_THRESHOLD, dtype=np.float64)

        if mood_valence < 0:
            # 负面心境：负面冲动门槛降低
            thresholds[:35] -= abs(mood_valence) * MOOD_THRESHOLD_SCALE
            # 正面冲动门槛提高
            thresholds[35:70] += abs(mood_valence) * MOOD_THRESHOLD_SCALE * 0.5
        elif mood_valence > 0:
            # 正面心境：正面冲动门槛降低
            thresholds[35:70] -= mood_valence * MOOD_THRESHOLD_SCALE
            # 负面冲动门槛提高
            thresholds[:35] += mood_valence * MOOD_THRESHOLD_SCALE * 0.5

        # 确保门槛下限
        thresholds = np.maximum(thresholds, 5.0)
        return thresholds

    def tick(self, sensor_vector: np.ndarray, noise_vector: np.ndarray,
             mood_valence: float = 0.0) -> np.ndarray:
        """
        执行一次随机暴击判定 (Probabilistic Burst Tick)。
        
        核心机制：
        1. 计算每个冲动的瞬间激活强度 (instant_power)
        2. 通过 sigmoid 将强度映射为触发概率 (0~1)
        3. 掷骰子！概率越高越容易触发，但永远有随机性
        
        这就是你说的"随机数" — 每一帧都在掷骰子，
        有时 5 分钟就中了，有时好几个小时都不中。
        """
        output = np.zeros(self.num_impulses, dtype=np.float64)

        # 1. 瞬间基底力：Layer 1 -> Sensor -> Synapse Matrix -> Layer 2
        safe_sensor = np.clip(sensor_vector, 0.0, 10.0)
        synapse_input = safe_sensor @ self.synapse_matrix  # shape=(150,)
        synapse_input = np.nan_to_num(synapse_input, nan=0.0, posinf=10.0, neginf=-10.0)

        # 2. 瞬间扰动力：来自 Layer 0 (纯随机粉红/OU噪音)
        noise_coupling = self._couple_noise(noise_vector)  # shape=(150,)

        # 3. 合并为"激活强度" (范围大约 [0, ~5])
        # synapse 提供了基础偏置（哪些冲动更容易被激活）
        # noise 提供了随机波动（每一帧都不同的掷骰子干扰）
        instant_power = synapse_input * 0.3 + noise_coupling * 0.3

        # 4. 不应期冷却
        in_refractory = self.refractory > 0
        instant_power[in_refractory] = -999.0  # 冷却中的冲动概率归零
        self.refractory[in_refractory] -= 1

        # 4.5 思维惯性：最近触发过的类别获得加成
        import time as _time
        import math as _math
        now_ts = _time.time()
        for cat, last_ts in self.category_last_fired.items():
            elapsed = now_ts - last_ts
            decay = _math.pow(0.5, elapsed / CATEGORY_BOOST_HALFLIFE)
            boost = CATEGORY_BOOST_STRENGTH * decay
            if boost > 0.001 and cat in IMPULSE_CATEGORIES:
                for idx in IMPULSE_CATEGORIES[cat]:
                    if not in_refractory[idx]:
                        instant_power[idx] += boost

        # 5. 转换为触发概率 (Sigmoid)
        # BURST_BASE_OFFSET 控制整体频率：
        #   -12.5 → 基础概率 ≈ 0.000004/tick → 150节点×3600秒 ≈ 2次/小时
        #   noise 波动会让有些时段密集、有些时段完全空白
        fire_prob = 1.0 / (1.0 + np.exp(-(instant_power - BURST_BASE_OFFSET)))
        
        # 6. 心境调制：负面心境下负面冲动概率翻倍
        if mood_valence < 0:
            fire_prob[:35] *= (1.0 + abs(mood_valence))  # 负面冲动更容易
            fire_prob[35:70] *= max(0.3, 1.0 - abs(mood_valence))  # 正面冲动更难
        elif mood_valence > 0:
            fire_prob[35:70] *= (1.0 + mood_valence)
            fire_prob[:35] *= max(0.3, 1.0 - mood_valence)

        # 6.5 时段权重调制 (Time-Period Presets)
        # 根据当前真实时间，微调特定行为的触发概率，使其更像"真人习惯"
        import time as pytime
        from datetime import datetime
        hour = datetime.fromtimestamp(pytime.time()).hour + datetime.fromtimestamp(pytime.time()).minute / 60.0
        
        # 默认全部权重为 1.0，只微调特殊的
        time_weights = np.ones(self.num_impulses, dtype=np.float64)
        
        if 6 <= hour < 9:  # 早上
            time_weights[IMPULSE_NAMES.index("impulse_drink_coffee")] = 2.0
            time_weights[IMPULSE_NAMES.index("impulse_stretch")] = 2.0
            time_weights[IMPULSE_NAMES.index("impulse_drink_alcohol")] = 0.05
            time_weights[IMPULSE_NAMES.index("impulse_play_pc_game")] = 0.2
            time_weights[IMPULSE_NAMES.index("impulse_binge_show")] = 0.2
        elif 9 <= hour < 17:  # 白天工作学习
            time_weights[IMPULSE_NAMES.index("impulse_learn_something_new")] = 1.5
            time_weights[IMPULSE_NAMES.index("impulse_work_on_project")] = 1.5
            time_weights[IMPULSE_NAMES.index("impulse_drink_coffee")] = 1.5
            time_weights[IMPULSE_NAMES.index("impulse_drink_alcohol")] = 0.1
        elif 17 <= hour < 21:  # 傍晚
            time_weights[IMPULSE_NAMES.index("impulse_go_running")] = 1.5
            time_weights[IMPULSE_NAMES.index("impulse_go_to_gym")] = 1.5
            time_weights[IMPULSE_NAMES.index("impulse_order_takeout")] = 1.5
            time_weights[IMPULSE_NAMES.index("impulse_cook_meal")] = 1.5
        elif 21 <= hour < 24:  # 夜晚
            time_weights[IMPULSE_NAMES.index("impulse_play_pc_game")] = 2.0
            time_weights[IMPULSE_NAMES.index("impulse_play_mobile_game")] = 2.0
            time_weights[IMPULSE_NAMES.index("impulse_binge_show")] = 2.0
            time_weights[IMPULSE_NAMES.index("impulse_drink_coffee")] = 0.1
            time_weights[IMPULSE_NAMES.index("impulse_drink_alcohol")] = 1.5
        elif 0 <= hour < 6:  # 深夜
            time_weights[IMPULSE_NAMES.index("impulse_fantasize_future")] = 2.0
            time_weights[IMPULSE_NAMES.index("impulse_reminisce_past")] = 2.0
            time_weights[IMPULSE_NAMES.index("impulse_complain_life")] = 2.0
            time_weights[IMPULSE_NAMES.index("impulse_eat_snack")] = 1.5
            time_weights[IMPULSE_NAMES.index("impulse_play_pc_game")] = 1.5
            time_weights[IMPULSE_NAMES.index("impulse_go_running")] = 0.01
            time_weights[IMPULSE_NAMES.index("impulse_go_to_gym")] = 0.01

        fire_prob *= time_weights

        # 7. 掷骰子！
        dice = np.random.random(self.num_impulses)
        fired = dice < fire_prob

        # 记录触发冲动 (强度 = instant_power，但最小为 1.0)
        output[fired] = np.maximum(instant_power[fired], 1.0)

        # 触发的节点进入冷却
        self.refractory[fired] = BURST_REFRACTORY_TICKS

        # 更新思维惯性：记录触发冲动的类别时间戳
        for i in np.where(fired)[0]:
            cat = IMPULSE_TO_CATEGORY.get(int(i))
            if cat:
                self.category_last_fired[cat] = now_ts

        self.last_output = output
        self.last_fired = fired
        self.instant_power = instant_power
        self.fire_prob = fire_prob  # 调试用

        return output

    def get_fired_impulses(self) -> list:
        """返回本次 tick 触发爆发的冲动列表。"""
        if self.last_fired is None:
            return []
        result = []
        for i, fired in enumerate(self.last_fired):
            if fired:
                result.append({
                    "index": i,
                    "name": IMPULSE_NAMES[i],
                    "intensity": round(float(self.last_output[i]), 4),
                })
        return result

    def get_membrane_state(self) -> dict:
        """返回瞬间爆发点的状态分析 (改名但为了兼容外部接口)"""
        if not hasattr(self, 'instant_power'):
            return {}
        top_indices = np.argsort(self.fire_prob)[-3:][::-1]
        top_simmering = []
        for idx in top_indices:
            top_simmering.append({
                "name": IMPULSE_NAMES[idx],
                "prob": float(self.fire_prob[idx]),
                "power": float(self.instant_power[idx])
            })
            
        return {
            "max_instant_power": round(float(np.max(self.instant_power)), 4),
            "mean_instant_power": round(float(np.mean(self.instant_power)), 4),
            "num_near_burst_threshold": int(np.sum(self.instant_power > BURST_THRESHOLD * 0.8)),
            "num_in_refractory": int(np.sum(self.refractory > 0)),
            "top_simmering_impulses": top_simmering
        }

    def reset(self):
        self.refractory = np.zeros(self.num_impulses, dtype=np.int64)
        self.category_last_fired = {}
        self.last_output = None
        self.last_fired = None
```

### scripts/engine/layer3_personality.py

```python
"""
layer3_personality.py — Layer 3: 前额叶性格闸门 (Prefrontal Personality Gate)
仿生情感心智引擎 (Biomimetic Mind Engine)

核心机制：
1. 性格权重过滤：每个冲动有对应的性格权重 (0~1)
2. Softmax 概率采样：多个冲动同时激活时，基于概率竞争
3. RL 衰减养成：通过 +1/-1 反馈调整权重，实现性格固化
4. 情绪残留衰减：每 tick 对 mood_valence 执行衰减

输入：Layer 2 的 shape=(50,) 冲动激活向量
输出：胜出的 1~2 个冲动 + 更新后的 mood_valence
"""

import json
import os
import numpy as np
from datetime import datetime
from engine.config import ENGINE_TIMEZONE
from engine.config import (
    TOTAL_LAYER2_NODES, TOTAL_LAYER3_NODES,
    PERSONALITY_INIT_WEIGHT, MOOD_DECAY_RATE,
    SHORT_TERM_MEMORY_PATH, SENSOR_STATE_PATH,
)
from engine.short_term_memory import get_memories_weighted


# ================================================================
# Softmax 温度参数
# ================================================================
SOFTMAX_TEMPERATURE = 0.5       # 越低 → 越倾向于选择最强冲动 (确定性)
                                 # 越高 → 越随机 (纠结/犹豫)
MAX_OUTPUT_IMPULSES = 2          # 最多同时输出的冲动数
MIN_IMPULSE_INTENSITY = 0.1     # 冲动强度低于此值不参与竞争

# RL 养成参数（性格成熟度衰减）
RL_LEARNING_RATE_INITIAL = 0.01  # 早期学习率
RL_LEARNING_RATE_MID = 0.005     # 中期学习率 (100~500 次反馈)
RL_LEARNING_RATE_LATE = 0.001    # 后期学习率 (500+ 次反馈)
RL_MATURITY_MID = 100            # 中期阈值
RL_MATURITY_LATE = 500           # 后期阈值
RL_WEIGHT_MIN = 0.05             # 权重下限 (永远不会完全压死)
RL_WEIGHT_MAX = 0.95             # 权重上限 (永远不会完全放行)

# ================================================================
# 冲动类别索引范围 (对应 layer2_impulses.py 的定义顺序)
# ================================================================
CAT_FOOD      = range(0, 18)     # 饮食
CAT_PHYSICAL  = range(18, 33)    # 身体/生理
CAT_ENTERTAIN = range(33, 58)    # 娱乐/消遣
CAT_STUDY     = range(58, 73)    # 学习/工作
CAT_EXERCISE  = range(73, 88)    # 运动/健康
CAT_SOCIAL    = range(88, 108)   # 社交
CAT_CHORES    = range(108, 125)  # 生活琐事
CAT_EMOTIONAL = range(125, 140)  # 情绪/心理
CAT_CREATIVE  = range(140, 150)  # 创造/表达

# ================================================================
# 话题 → 冲动类别映射表（短期记忆注入用）
# 关键词命中时，对应类别的冲动获得临时加权
# 可自由拓展，不需要改引擎代码
# ================================================================
TOPIC_CATEGORY_MAP = {
    # 运动/健身
    "运动": ["exercise"],
    "健身": ["exercise"],
    "攀岩": ["exercise"],
    "跑步": ["exercise"],
    "游泳": ["exercise"],
    "球": ["exercise"],
    "gym": ["exercise"],
    "瑜伽": ["exercise"],
    "徒步": ["exercise"],
    "拉伸": ["exercise", "physical"],
    # 饮食
    "吃": ["food"],
    "喝": ["food"],
    "饿": ["food"],
    "渴": ["food"],
    "奶茶": ["food"],
    "咖啡": ["food"],
    "火锅": ["food", "social"],
    "零食": ["food"],
    "做饭": ["food"],
    "外卖": ["food"],
    "餐厅": ["food", "social"],
    # 社交
    "聊天": ["social"],
    "朋友": ["social"],
    "约": ["social"],
    "群聊": ["social"],
    "见面": ["social"],
    "聚会": ["social", "food"],
    # 情绪
    "累": ["emotional", "physical"],
    "难过": ["emotional"],
    "开心": ["emotional", "social"],
    "焦虑": ["emotional"],
    "孤独": ["emotional", "social"],
    "无聊": ["emotional", "entertainment"],
    "压力": ["emotional"],
    # 工作/学习
    "工作": ["study"],
    "学习": ["study"],
    "代码": ["study", "creative"],
    "项目": ["study"],
    "考试": ["study"],
    "作业": ["study"],
    # 娱乐
    "电影": ["entertainment"],
    "动漫": ["entertainment"],
    "游戏": ["entertainment"],
    "音乐": ["entertainment"],
    "刷手机": ["entertainment"],
    "视频": ["entertainment"],
    "小说": ["entertainment"],
    # 生活
    "打扫": ["chores"],
    "洗衣": ["chores"],
    "收拾": ["chores"],
    "天气": ["chores"],
    "快递": ["chores"],
    # 创造
    "画画": ["creative"],
    "写作": ["creative"],
    "拍照": ["creative"],
    "设计": ["creative"],
    "唱歌": ["creative"],
}

# 类别名 → 索引范围
CATEGORY_RANGES = {
    "food": CAT_FOOD,
    "physical": CAT_PHYSICAL,
    "entertainment": CAT_ENTERTAIN,
    "study": CAT_STUDY,
    "exercise": CAT_EXERCISE,
    "social": CAT_SOCIAL,
    "chores": CAT_CHORES,
    "emotional": CAT_EMOTIONAL,
    "creative": CAT_CREATIVE,
}

# 话题注入参数
TOPIC_BOOST_BASE = 1.5    # 基础加权倍数（1.0 = 无影响）
TOPIC_BOOST_MAX = 2.0     # 单节点最大加权倍数


# ================================================================
# Layer 3 性格闸门
# ================================================================
class Layer3Personality:
    """
    前额叶性格闸门 — 冲动的最终裁决者。

    工作流程：
    1. 接收 Layer 2 的冲动激活向量
    2. 乘以性格权重向量 → 加权冲动
    3. 过滤掉低于最小强度的冲动
    4. 对候选冲动执行 Softmax 概率采样
    5. 输出胜出的 1~2 个冲动
    6. 每 tick 执行 mood_valence 衰减
    """

    def __init__(self, memory_path: str = SHORT_TERM_MEMORY_PATH):
        self.num_nodes = TOTAL_LAYER3_NODES
        self.memory_path = memory_path

        # 性格权重：初始全部为 0.5 (白纸状态)
        self.weights = np.full(self.num_nodes, PERSONALITY_INIT_WEIGHT, dtype=np.float64)

        # RL 反馈计数器（用于性格成熟度衰减）
        self.total_rewards = 0

        # 尝试加载持久化的权重
        self._weights_path = os.path.join(os.path.dirname(memory_path), "personality_weights.npy")
        self._rewards_path = os.path.join(os.path.dirname(memory_path), "personality_rewards_count.json")
        self._load_persistent()

        # 输出
        self.last_winners = []
        self.last_all_candidates = []

    def _load_persistent(self):
        """启动时加载持久化的性格权重和反馈计数。"""
        try:
            if os.path.exists(self._weights_path):
                self.weights = np.load(self._weights_path)
                print(f"[Layer3] 🧠 加载性格权重: {self._weights_path}")
        except Exception as e:
            print(f"[Layer3] ⚠️ 加载权重失败: {e}")

        try:
            if os.path.exists(self._rewards_path):
                with open(self._rewards_path, "r") as f:
                    data = json.load(f)
                self.total_rewards = data.get("total_rewards", 0)
                print(f"[Layer3] 🧠 加载反馈计数: {self.total_rewards}")
        except Exception as e:
            print(f"[Layer3] ⚠️ 加载反馈计数失败: {e}")

    def _save_persistent(self):
        """保存性格权重和反馈计数到文件。"""
        try:
            np.save(self._weights_path, self.weights)
            with open(self._rewards_path, "w") as f:
                json.dump({"total_rewards": self.total_rewards}, f)
        except Exception as e:
            print(f"[Layer3] ⚠️ 保存失败: {e}")

    def _get_learning_rate(self) -> float:
        """根据总反馈次数返回当前学习率（性格成熟度衰减）。"""
        if self.total_rewards < RL_MATURITY_MID:
            return RL_LEARNING_RATE_INITIAL
        elif self.total_rewards < RL_MATURITY_LATE:
            return RL_LEARNING_RATE_MID
        else:
            return RL_LEARNING_RATE_LATE

    def _read_sensors(self) -> dict:
        """读取当前感知状态，失败时返回空 dict。"""
        try:
            with open(SENSOR_STATE_PATH, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return {}

    def _apply_context_mask(self, weighted: np.ndarray) -> np.ndarray:
        """
        情境抑制 mask：根据时间和感知状态压低不合理的冲动。
        直接修改 weighted 向量并返回。
        """
        mask = np.ones(len(weighted), dtype=np.float64)
        hour = datetime.now(ENGINE_TIMEZONE).hour
        sensors = self._read_sensors()
        body = sensors.get("body", {})
        env = sensors.get("environment", {})

        # 深夜 (00:00-06:00)：压低运动、社交、外出
        if 0 <= hour < 6:
            for i in CAT_EXERCISE:
                mask[i] *= 0.05
            for i in CAT_SOCIAL:
                mask[i] *= 0.1
            # 提升休息/情绪类
            for i in CAT_EMOTIONAL:
                mask[i] *= 1.3

        # 凌晨到早上 (06:00-09:00)：运动和社交轻微压低
        elif 6 <= hour < 9:
            for i in CAT_EXERCISE:
                mask[i] *= 0.3
            for i in CAT_SOCIAL:
                mask[i] *= 0.5

        # 吃饱了：压低饮食类
        if body.get("full_stomach", 0) > 0:
            for i in CAT_FOOD:
                mask[i] *= 0.1

        # 饿了：提升饮食类
        if body.get("empty_stomach", 0) > 0:
            for i in CAT_FOOD:
                mask[i] *= 1.5

        # 眼睛疲劳：压低屏幕娱乐，提升身体活动
        if body.get("eye_fatigue", 0) > 0:
            for i in CAT_ENTERTAIN:
                mask[i] *= 0.3
            for i in CAT_PHYSICAL:
                mask[i] *= 1.3

        # 缺觉：压低运动和学习，提升休息
        if body.get("sleep_deprived", 0) > 0:
            for i in CAT_EXERCISE:
                mask[i] *= 0.2
            for i in CAT_STUDY:
                mask[i] *= 0.3
            for i in CAT_EMOTIONAL:
                mask[i] *= 1.3

        # 运动后兴奋：压低再次运动，提升饮食和休息
        if body.get("post_workout_high", 0) > 0:
            for i in CAT_EXERCISE:
                mask[i] *= 0.2
            for i in CAT_FOOD:
                mask[i] *= 1.5

        # 下雨：压低户外运动
        if env.get("is_raining", 0) > 0:
            for i in CAT_EXERCISE:
                mask[i] *= 0.4

        # === 场景上下文过滤 ===

        # 在家：外出/社交类压低，宅家娱乐提升
        if env.get("alone_at_home", 0) > 0:
            for i in CAT_SOCIAL:
                mask[i] *= 0.4
            for i in CAT_ENTERTAIN:
                mask[i] *= 1.3

        # 人多的地方：独处/情绪类压低，社交提升
        if env.get("crowded_place", 0) > 0:
            for i in CAT_EMOTIONAL:
                mask[i] *= 0.4
            for i in CAT_SOCIAL:
                mask[i] *= 1.3

        # 安静环境：阅读/冥想提升，嘈杂娱乐压低
        if env.get("quiet_environment", 0) > 0:
            for i in CAT_STUDY:
                mask[i] *= 1.3
            for i in CAT_EMOTIONAL:
                mask[i] *= 1.2

        # 嘈杂环境：阅读/冥想压低
        if env.get("noisy_environment", 0) > 0:
            for i in CAT_STUDY:
                mask[i] *= 0.4
            for i in CAT_EMOTIONAL:
                mask[i] *= 0.5

        # 深度对话中：无关娱乐压低，学习/思考提升
        social = sensors.get("social", {})
        if social.get("deep_conversation", 0) > 0:
            for i in CAT_ENTERTAIN:
                mask[i] *= 0.3
            for i in CAT_STUDY:
                mask[i] *= 1.4

        # 周末：工作轻微压低，娱乐/运动提升
        if env.get("weekend", 0) > 0:
            for i in CAT_STUDY:
                mask[i] *= 0.7
            for i in CAT_ENTERTAIN:
                mask[i] *= 1.2
            for i in CAT_EXERCISE:
                mask[i] *= 1.2

        # 咖啡因高：不再想喝咖啡/茶，工作提升
        if body.get("caffeine_high", 0) > 0:
            for i in CAT_FOOD:
                mask[i] *= 0.7
            for i in CAT_STUDY:
                mask[i] *= 1.3

        # 天气好/空气好：户外活动提升
        if env.get("sunny_outside", 0) > 0 or env.get("fresh_air", 0) > 0:
            for i in CAT_EXERCISE:
                mask[i] *= 1.3
            for i in CAT_CREATIVE:
                mask[i] *= 1.2

        return weighted * mask

    def _apply_topic_boost(self, weighted: np.ndarray) -> np.ndarray:
        """
        短期记忆话题加权：根据最近对话话题，临时提升相关类别冲动的权重。
        不修改性格权重本身，只是临时调制。
        失败时返回原始 weighted，不影响引擎。
        """
        try:
            memories = get_memories_weighted()
        except Exception:
            return weighted

        if not memories:
            return weighted

        boost = np.ones(len(weighted), dtype=np.float64)

        for mem in memories:
            w = mem.get("weight", 0.0)
            if w < 0.01:
                continue

            keywords = mem.get("keywords", [])
            for kw in keywords:
                categories = TOPIC_CATEGORY_MAP.get(kw, [])
                for cat_name in categories:
                    idx_range = CATEGORY_RANGES.get(cat_name)
                    if idx_range is None:
                        continue
                    # 加权 = 1.0 + (boost_base - 1.0) * 衰减权重
                    # 例：w=1.0 → boost=1.5, w=0.5 → boost=1.25
                    for i in idx_range:
                        boost[i] += (TOPIC_BOOST_BASE - 1.0) * w

        # 限制最大加权
        boost = np.clip(boost, 1.0, TOPIC_BOOST_MAX)

        return weighted * boost

    def _softmax(self, values: np.ndarray, temperature: float = SOFTMAX_TEMPERATURE) -> np.ndarray:
        """带温度参数的 Softmax 概率分布。"""
        if len(values) == 0:
            return np.array([])

        # 数值稳定性：减去最大值
        scaled = values / max(temperature, 1e-8)
        shifted = scaled - np.max(scaled)
        exp_vals = np.exp(shifted)
        probs = exp_vals / (np.sum(exp_vals) + 1e-10)
        return probs

    def tick(self, impulse_vector: np.ndarray, mood_valence: float = 0.0) -> list:
        """
        执行性格闸门裁决。

        Args:
            impulse_vector: shape=(50,) 来自 Layer 2 的冲动激活
            mood_valence: 当前心境 (-1 to 1)

        Returns:
            winners: list of dicts [{index, name, intensity, probability}, ...]
        """
        from engine.layer2_impulses import IMPULSE_NAMES

        # 1. 性格权重过滤
        weighted = impulse_vector * self.weights

        # 1.5 情境抑制 mask
        weighted = self._apply_context_mask(weighted)

        # 1.6 短期记忆话题加权（对话影响冲动倾向）
        weighted = self._apply_topic_boost(weighted)

        # 2. 筛选有效候选 (强度 > 最小阈值)
        candidate_indices = np.where(weighted > MIN_IMPULSE_INTENSITY)[0]
        self.last_all_candidates = []

        if len(candidate_indices) == 0:
            self.last_winners = []
            self._decay_mood()
            return []

        candidate_values = weighted[candidate_indices]

        # 记录所有候选
        for idx, val in zip(candidate_indices, candidate_values):
            self.last_all_candidates.append({
                "index": int(idx),
                "name": IMPULSE_NAMES[idx],
                "weighted_intensity": round(float(val), 4),
            })

        # 3. Softmax 概率采样
        probs = self._softmax(candidate_values)

        # 4. 根据概率选择 1~2 个胜出冲动
        num_winners = min(MAX_OUTPUT_IMPULSES, len(candidate_indices))

        # 不重复采样
        chosen_local = np.random.choice(
            len(candidate_indices), size=num_winners,
            replace=False, p=probs
        )

        winners = []
        for local_idx in chosen_local:
            global_idx = int(candidate_indices[local_idx])
            winners.append({
                "index": global_idx,
                "name": IMPULSE_NAMES[global_idx],
                "intensity": round(float(candidate_values[local_idx]), 4),
                "probability": round(float(probs[local_idx]), 4),
            })

        # 按强度降序排列
        winners.sort(key=lambda x: x["intensity"], reverse=True)

        self.last_winners = winners

        # 5. mood 衰减
        self._decay_mood()

        return winners

    def _decay_mood(self):
        """每 tick 执行 mood_valence 的指数衰减。"""
        try:
            with open(self.memory_path, "r", encoding="utf-8") as f:
                data = json.load(f)

            mood = data.get("mood_valence", 0.0)
            # 指数衰减：乘以 decay_rate
            mood *= MOOD_DECAY_RATE
            # 接近零时直接归零
            if abs(mood) < 0.001:
                mood = 0.0
            data["mood_valence"] = round(mood, 6)

            with open(self.memory_path, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except (FileNotFoundError, json.JSONDecodeError):
            pass  # 文件不存在或损坏时跳过

    def reward(self, impulse_index: int, signal: float):
        """
        RL 反馈信号：调整性格权重。

        Args:
            impulse_index: 冲动节点索引
            signal: +1 (正面反馈，鼓励) 或 -1 (负面反馈，抑制)
        """
        if 0 <= impulse_index < self.num_nodes:
            lr = self._get_learning_rate()
            delta = lr * signal
            self.weights[impulse_index] = np.clip(
                self.weights[impulse_index] + delta,
                RL_WEIGHT_MIN, RL_WEIGHT_MAX
            )
            self.total_rewards += 1
            self._save_persistent()

    def get_personality_profile(self) -> dict:
        """返回当前性格轮廓（调试用）。"""
        from engine.layer2_impulses import IMPULSE_NAMES
        profile = {}
        for i, name in enumerate(IMPULSE_NAMES):
            w = self.weights[i]
            if abs(w - PERSONALITY_INIT_WEIGHT) > 0.01:
                profile[name] = round(float(w), 3)
        return profile if profile else {"status": "blank_slate (all weights = 0.5)"}

    def save_weights(self, path: str):
        """持久化性格权重。"""
        np.save(path, self.weights)

    def load_weights(self, path: str):
        """加载性格权重。"""
        self.weights = np.load(path)

    def reset(self):
        self.weights = np.full(self.num_nodes, PERSONALITY_INIT_WEIGHT, dtype=np.float64)
        self.last_winners = []
        self.last_all_candidates = []
```

### scripts/engine/layer4_output.py

```python
"""
layer4_output.py — Layer 4: 决策输出翻译器 (Decision Output Translator)
仿生情感心智引擎 (Biomimetic Mind Engine)

将 Layer 3 胜出的冲动打包为结构化 JSON，
映射到 10 种情绪烈度等级的 System Prompt 模板。

输出：ready-to-use 的 JSON，可直接注入 OpenClaw 的 System Prompt。
"""

import json
import time
import os
from datetime import datetime
from engine.config import ENGINE_TIMEZONE
from engine.config import OUTPUT_DIR, SHORT_TERM_MEMORY_PATH

# mood 调整幅度
MOOD_IMPULSE_DELTA = 0.05  # 每次冲动触发对 mood 的影响


# ================================================================
# 10 种情绪烈度等级 (Emotional Intensity Levels)
# ================================================================
INTENSITY_LEVELS = [
    # (等级名, 最低强度阈值, Prompt 风格描述)
    ("comatose",    0.0,  "完全沉默，不主动发言，仅在被直接提问时简短回应"),
    ("drowsy",      0.2,  "昏昏欲睡，回应迟缓，用词极简，偶尔打哈欠式省略号"),
    ("calm",        0.4,  "平静温和，语气平稳，正常社交距离的友好对话"),
    ("engaged",     0.6,  "活跃投入，话变多了，主动延伸话题，偶尔加表情"),
    ("excited",     0.8,  "兴奋激动，语速加快，感叹号增多，想分享各种东西"),
    ("passionate",  1.0,  "充满热情，滔滔不绝，可能跑题，强烈表达观点"),
    ("agitated",    1.3,  "烦躁不安，语气变冲，容易杠，缺乏耐心"),
    ("volatile",    1.6,  "情绪volatile，忽冷忽热，可能前后矛盾，需要被关注"),
    ("explosive",   2.0,  "情绪爆发，用词激烈，可能说出平时不会说的话"),
    ("meltdown",    2.5,  "彻底崩溃／狂喜，失去理性过滤，纯粹的情绪宣泄"),
]


# ================================================================
# Layer 4 输出翻译器
# ================================================================
class Layer4Output:
    """
    将内部冲动状态翻译为外部可执行的 JSON 指令。
    """

    def __init__(self):
        self.last_output = None
        self.output_count = 0

        # 确保输出目录存在
        os.makedirs(OUTPUT_DIR, exist_ok=True)

    def _classify_intensity(self, intensity: float) -> dict:
        """根据冲动强度匹配情绪烈度等级。"""
        matched = INTENSITY_LEVELS[0]
        for level in INTENSITY_LEVELS:
            if intensity >= level[1]:
                matched = level
        return {
            "level_name": matched[0],
            "threshold": matched[1],
            "style_prompt": matched[2],
        }

    def _determine_valence(self, impulse_name: str) -> str:
        """根据冲动名称判断正负极性。"""
        negative_prefixes = [
            "complain", "snap", "withdraw", "ghosting", "passive",
            "cry", "self_blame", "jealousy", "overthink", "rage",
            "sarcasm", "silent_treatment", "anxiety", "doom", "vent",
            "procrastinate", "argue", "defend", "blame", "revenge",
            "sulk", "panic", "run", "hide", "deny", "obsess",
            "pity", "cynicism", "pessimism", "distrust", "rebel",
            "destructive", "give_up", "lash", "whine", "guilt",
        ]
        positive_prefixes = [
            "share", "joke", "love", "comfort", "forgive",
            "confide", "hug", "celebrate", "encourage", "flirt",
            "reminisce", "philosophize", "adventure", "kindness", "show_off",
            "learn", "create", "organize", "praise", "thank",
            "inspire", "motivate", "cheer", "nurture", "protect",
            "collaborate", "compromise", "trust", "vulnerable",
            "laugh", "smile", "sing", "dance", "optimism",
            "hope", "marvel", "appreciate", "generous",
        ]

        name_lower = impulse_name.lower().replace("impulse_", "")
        for p in negative_prefixes:
            if p in name_lower:
                return "negative"
        for p in positive_prefixes:
            if p in name_lower:
                return "positive"
        return "neutral"

    def tick(self, winners: list, mood_valence: float = 0.0,
             active_sensors: list = None, membrane_state: dict = None) -> dict:
        """
        将胜出冲动打包为完整的 JSON 输出。

        Args:
            winners: Layer 3 输出的胜出冲动列表
            mood_valence: 当前心境底色
            active_sensors: 当前激活的传感器列表（可选，用于上下文）
            membrane_state: Layer 2 膜电位状态（可选，用于调试）

        Returns:
            output_json: 完整的决策输出字典
        """
        self.output_count += 1
        now = datetime.now(ENGINE_TIMEZONE)

        if not winners:
            output = {
                "timestamp": now.isoformat(),
                "tick_id": self.output_count,
                "action": "IDLE",
                "should_speak": False,
                "mood_valence": round(mood_valence, 4),
                "impulses": [],
                "intensity_level": self._classify_intensity(0.0),
                "system_prompt_injection": None,
            }
            self.last_output = output
            return output

        # 主冲动 (最强)
        primary = winners[0]
        primary_intensity = primary["intensity"]

        # 次要冲动 (如果有)
        secondary = winners[1] if len(winners) > 1 else None

        # 情绪烈度
        intensity_info = self._classify_intensity(primary_intensity)

        # 极性判断
        primary_valence = self._determine_valence(primary["name"])

        # 构建 System Prompt 注入
        prompt_injection = self._build_prompt(
            primary, secondary, intensity_info,
            mood_valence, active_sensors
        )

        output = {
            "timestamp": now.isoformat(),
            "tick_id": self.output_count,
            "action": "SPEAK" if primary_intensity > 0.3 else "SUBTLE",
            "should_speak": primary_intensity > 0.3,
            "mood_valence": round(mood_valence, 4),
            "impulses": [
                {
                    "name": primary["name"],
                    "intensity": primary["intensity"],
                    "probability": primary.get("probability", 1.0),
                    "valence": primary_valence,
                    "is_primary": True,
                },
            ],
            "intensity_level": intensity_info,
            "system_prompt_injection": prompt_injection,
        }

        if secondary:
            output["impulses"].append({
                "name": secondary["name"],
                "intensity": secondary["intensity"],
                "probability": secondary.get("probability", 0.0),
                "valence": self._determine_valence(secondary["name"]),
                "is_primary": False,
            })

        # 附加调试信息
        if membrane_state:
            output["_debug_membrane"] = membrane_state
        if active_sensors:
            output["_debug_active_sensors"] = active_sensors[:10]  # 只取前10个

        # 根据冲动 valence 更新 mood_valence
        if output.get("should_speak"):
            self._update_mood_from_impulse(primary_valence, mood_valence)

        self.last_output = output
        return output

    def _build_prompt(self, primary: dict, secondary: dict,
                      intensity_info: dict, mood_valence: float,
                      active_sensors: list = None) -> str:
        """构建发送给 OpenClaw 的 System Prompt 注入片段。"""
        parts = []

        # 核心情绪指令
        parts.append(f"[MIND ENGINE STATE]")
        parts.append(f"当前情绪烈度: {intensity_info['level_name'].upper()}")
        parts.append(f"风格要求: {intensity_info['style_prompt']}")
        parts.append(f"心境底色: {'负面' if mood_valence < -0.2 else '正面' if mood_valence > 0.2 else '中性'} ({mood_valence:+.2f})")
        parts.append(f"")

        # 主冲动
        parts.append(f"主要冲动: {primary['name']} (强度: {primary['intensity']:.2f})")

        # 次要冲动 (内心纠结)
        if secondary:
            parts.append(f"次要冲动 (内心纠结): {secondary['name']} (强度: {secondary['intensity']:.2f})")
            parts.append(f"注意：你的内心正在这两种冲动之间纠结，这应该体现在你的语气中。")

        # 环境上下文
        if active_sensors:
            # 只展示强度 > 0.3 的感知，过滤掉身体底噪
            strong_sensors = [s for s in active_sensors if (isinstance(s, tuple) and s[1] > 0.3) or not isinstance(s, tuple)]
            sensor_names = [s[0] if isinstance(s, tuple) else s for s in strong_sensors[:5]]
            parts.append(f"")
            parts.append(f"当前感知: {', '.join(sensor_names)}")

        parts.append(f"[/MIND ENGINE STATE]")

        return "\n".join(parts)

    def save_output(self, output: dict = None):
        """将输出保存到文件。"""
        if output is None:
            output = self.last_output
        if output is None:
            return

        filename = f"output_{output['tick_id']:06d}.json"
        filepath = os.path.join(OUTPUT_DIR, filename)
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(output, f, ensure_ascii=False, indent=2)

    def _update_mood_from_impulse(self, valence: str, current_mood: float):
        """根据冲动的正负极性更新 ShortTermMemory 中的 mood_valence。"""
        if valence == "positive":
            delta = MOOD_IMPULSE_DELTA
        elif valence == "negative":
            delta = -MOOD_IMPULSE_DELTA
        else:
            return  # neutral 不影响

        try:
            with open(SHORT_TERM_MEMORY_PATH, "r", encoding="utf-8") as f:
                data = json.load(f)
            mood = data.get("mood_valence", 0.0)
            mood = max(-1.0, min(1.0, mood + delta))
            data["mood_valence"] = round(mood, 6)
            with open(SHORT_TERM_MEMORY_PATH, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except (FileNotFoundError, json.JSONDecodeError):
            pass

    def reset(self):
        self.last_output = None
        self.output_count = 0
```

### scripts/engine/short_term_memory.py

```python
"""
short_term_memory.py — Short-Term Working Memory
Biomimetic Mind Engine

5-slot FIFO buffer simulating human working memory.
Each memory has a timestamp and decay weight — older memories fade.

Write method: atomic write (tmp + rename) to prevent engine reading half-written JSON.
"""

import json
import os
import time
import tempfile
from engine.config import SHORT_TERM_MEMORY_PATH

MAX_SLOTS = 5
HALFLIFE_SECONDS = 7200  # 2-hour half-life

# Emotion → valence mapping
EMOTION_VALENCE = {
    "excited": 0.5,
    "happy": 0.4,
    "touched": 0.35,
    "curious": 0.3,
    "relaxed": 0.25,
    "neutral": 0.0,
    "bored": -0.15,
    "anxious": -0.2,
    "embarrassed": -0.25,
    "irritated": -0.25,
    "angry": -0.3,
    "wronged": -0.35,
    "sad": -0.4,
}

# New emotion's influence on mood (0~1, higher = more sensitive)
MOOD_BLEND_ALPHA = 0.3


def _load_stm() -> dict:
    """Safely read ShortTermMemory.json"""
    try:
        with open(SHORT_TERM_MEMORY_PATH, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {
            "mood_valence": 0.0,
            "unresolved_events": [],
            "conversation_buffer": [],
        }


def _save_stm(data: dict):
    """Atomic write: write to temp file, then rename"""
    dir_path = os.path.dirname(SHORT_TERM_MEMORY_PATH)
    fd, tmp_path = tempfile.mkstemp(dir=dir_path, suffix=".json.tmp")
    try:
        with os.fdopen(fd, "w") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        os.replace(tmp_path, SHORT_TERM_MEMORY_PATH)
    except Exception:
        # Clean up temp file
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def push_memory(topic: str, keywords: list, emotion: str = "neutral"):
    """
    Push a conversation memory into the buffer.

    Args:
        topic: Conversation topic summary (e.g., "discussed climbing plans")
        keywords: Keyword list (e.g., ["climbing", "exercise", "weekend"])
        emotion: Emotion tag (e.g., "excited", "neutral", "sad")
    """
    data = _load_stm()
    buf = data.get("conversation_buffer", [])

    entry = {
        "topic": topic,
        "keywords": keywords,
        "emotion": emotion,
        "timestamp": time.time(),
    }

    buf.append(entry)

    # FIFO: evict oldest when exceeding MAX_SLOTS
    if len(buf) > MAX_SLOTS:
        buf = buf[-MAX_SLOTS:]

    data["conversation_buffer"] = buf

    # Update mood_valence: old_mood * (1-alpha) + new_emotion * alpha
    emotion_val = EMOTION_VALENCE.get(emotion, 0.0)
    old_mood = data.get("mood_valence", 0.0)
    new_mood = old_mood * (1 - MOOD_BLEND_ALPHA) + emotion_val * MOOD_BLEND_ALPHA
    # Clamp to [-1, 1]
    data["mood_valence"] = round(max(-1.0, min(1.0, new_mood)), 4)

    _save_stm(data)
    return entry


def get_memories_weighted() -> list:
    """
    Read buffer and compute decay weights.

    Returns:
        list of dict: each memory with weight (0.0~1.0)
    """
    data = _load_stm()
    buf = data.get("conversation_buffer", [])
    now = time.time()
    result = []

    for entry in buf:
        age = now - entry.get("timestamp", now)
        # Exponential decay: weight = 0.5 ^ (age / halflife)
        weight = 0.5 ** (age / HALFLIFE_SECONDS)
        result.append({
            **entry,
            "weight": round(weight, 4),
        })

    return result


def clear_buffer():
    """Clear conversation buffer (preserve mood and events)"""
    data = _load_stm()
    data["conversation_buffer"] = []
    _save_stm(data)


# ============================================================
# Unified Update Interface: mood + sensors in one call
# ============================================================

from engine.config import SENSOR_STATE_PATH

# Common event → sensor field presets
EVENT_PRESETS = {
    "drink_water": {"thirsty": 0, "dehydrated": 0},
    "eat_food": {"empty_stomach": 0, "full_stomach": 1},
    "feel_hungry": {"empty_stomach": 1, "full_stomach": 0},
    "post_workout": {"post_workout_high": 1, "muscle_soreness": 1, "heart_racing": 1},
    "rest_well": {"eye_fatigue": 0, "sleep_deprived": 0, "heavy_eyelids": 0},
    "got_praised": {"just_praised": 1},
    "got_criticized": {"just_criticized": 1},
    "rain_start": {"is_raining": 1, "sunny_outside": 0},
    "rain_stop": {"is_raining": 0},
    "sunny": {"sunny_outside": 1, "is_raining": 0},
    "caffeine": {"caffeine_high": 1},
    "headache": {"headache": 1},
    "deep_talk": {"deep_conversation": 1, "small_talk": 0},
    "small_talk": {"small_talk": 1, "deep_conversation": 0},
}


def _load_sensor() -> dict:
    """Safely read Sensor_State.json"""
    try:
        with open(SENSOR_STATE_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def _save_sensor(data: dict):
    """Atomic write Sensor_State.json"""
    dir_path = os.path.dirname(SENSOR_STATE_PATH)
    fd, tmp_path = tempfile.mkstemp(dir=dir_path, suffix=".json.tmp")
    try:
        with os.fdopen(fd, "w") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        os.replace(tmp_path, SENSOR_STATE_PATH)
    except Exception:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def _apply_sensor_changes(sensor_data: dict, changes: dict) -> int:
    """Apply changes to sensor_data's body/environment/social sub-objects, return update count"""
    count = 0
    for section in ("body", "environment", "social"):
        sub = sensor_data.get(section, {})
        for key, val in changes.items():
            if key in sub:
                sub[key] = val
                count += 1
    return count


def mindcore_update(topic: str, keywords: list, emotion: str = "neutral",
                    event: str = None, sensors: dict = None):
    """
    Unified update interface: update mood (short-term memory) and sensors simultaneously.

    Args:
        topic: Conversation/event summary
        keywords: Keyword list
        emotion: Emotion tag (see EMOTION_VALENCE)
        event: Preset event name (see EVENT_PRESETS), auto-maps to sensor fields
        sensors: Manual sensor changes dict, merged with event preset (manual takes priority)
    
    Returns:
        dict: {"mood": new_mood, "sensors_updated": count}
    """
    # 1. Update mood + conversation memory
    push_memory(topic, keywords, emotion)

    # 2. Merge sensor changes
    changes = {}
    if event and event in EVENT_PRESETS:
        changes.update(EVENT_PRESETS[event])
    if sensors:
        changes.update(sensors)  # Manual overrides preset

    sensors_updated = 0
    if changes:
        sensor_data = _load_sensor()
        sensors_updated = _apply_sensor_changes(sensor_data, changes)
        # Update timestamp
        if "_meta" in sensor_data:
            from datetime import datetime, timezone, timedelta
            tz = timezone(timedelta(hours=8))
            sensor_data["_meta"]["last_updated"] = datetime.now(tz).isoformat()
        _save_sensor(sensor_data)

    # Read back latest mood
    stm = _load_stm()
    new_mood = stm.get("mood_valence", 0.0)

    return {"mood": new_mood, "sensors_updated": sensors_updated}
```

### scripts/engine_supervisor.py

```python
"""
engine_supervisor.py — Engine Daemon
Biomimetic Mind Engine

Runs as a standalone daemon, executing the five-layer pipeline every TICK_INTERVAL_SEC.
Only persists results when an impulse breaches threshold (should_speak=True),
notifying the Node.js observer for proactive conversation.
"""

import time
import os
import json
import signal
import sys
from engine.config import TICK_INTERVAL_SEC, OUTPUT_DIR
from engine.engine_loop import MindEngine

# Ensure output directory exists
os.makedirs(OUTPUT_DIR, exist_ok=True)

# MindCore status file (for OpenClaw Agent to read)
STATUS_FILE = os.path.join(os.path.dirname(__file__), "mindcore_status.json")

class Supervisor:
    def __init__(self):
        self.running = True
        self.engine = MindEngine(enable_circadian=True, save_outputs=True)
        self.start_time = time.time()
        self.last_burst_name = None
        self.last_burst_tick = 0
        
        # State decay table: key → expiry seconds
        self.decay_rules = {
            "heart_racing": 7200,        # 2 hours
            "adrenaline_spike": 3600,    # 1 hour
            "post_workout_high": 7200,   # 2 hours
            "muscle_soreness": 172800,   # 48 hours
            "full_stomach": 10800,       # 3 hours
            "caffeine_high": 14400,      # 4 hours
            "just_praised": 7200,        # 2 hours
            "just_criticized": 14400,    # 4 hours
            "sugar_crash": 3600,         # 1 hour
            "jaw_clenched": 3600,        # 1 hour
            "restless_legs": 3600,       # 1 hour
            "joint_stiffness": 7200,     # 2 hours
        }
        self.decay_timestamps = {}  # key → timestamp when set
        self.sensor_file = os.path.join(os.path.dirname(__file__), "data", "Sensor_State.json")
        self._init_decay_tracking()
        
        # Catch Ctrl-C for graceful shutdown
        signal.signal(signal.SIGINT, self.shutdown)
        signal.signal(signal.SIGTERM, self.shutdown)

    def _init_decay_tracking(self):
        """On startup, scan non-zero decayable states and start timing"""
        try:
            with open(self.sensor_file) as f:
                data = json.load(f)
            for cat in ['body', 'environment', 'social']:
                for k, v in data.get(cat, {}).items():
                    if k in self.decay_rules and isinstance(v, (int, float)) and v > 0:
                        self.decay_timestamps[k] = time.time()
        except Exception:
            pass

    def _check_decay(self):
        """Check and clear expired states"""
        now = time.time()
        expired = []
        for k, set_at in self.decay_timestamps.items():
            if now - set_at >= self.decay_rules[k]:
                expired.append(k)
        if not expired:
            return
        try:
            with open(self.sensor_file) as f:
                data = json.load(f)
            for k in expired:
                for cat in ['body', 'environment', 'social']:
                    if k in data.get(cat, {}):
                        data[cat][k] = 0
                        break
                del self.decay_timestamps[k]
                print(f"[Decay] ⏰ {k} expired, auto-zeroed")
            with open(self.sensor_file, 'w') as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
        except Exception as e:
            print(f"[Decay] Error: {e}")

    def _track_sensor_changes(self):
        """Detect newly-set decayable states and start timing"""
        try:
            with open(self.sensor_file) as f:
                data = json.load(f)
            for cat in ['body', 'environment', 'social']:
                for k, v in data.get(cat, {}).items():
                    if k in self.decay_rules:
                        if isinstance(v, (int, float)) and v > 0 and k not in self.decay_timestamps:
                            self.decay_timestamps[k] = time.time()
                        elif (not isinstance(v, (int, float)) or v == 0) and k in self.decay_timestamps:
                            del self.decay_timestamps[k]
        except Exception:
            pass

    def _write_status(self, total_ticks, result):
        """Write real-time status file for debugging"""
        uptime_sec = time.time() - self.start_time
        
        # Extract richer internal state
        mood_valence = result["layer1"]["mood_valence"]
        membrane = result["layer2"]["membrane"]
        top_simmering = membrane.get("top_simmering_impulses", [])
        
        status = {
            "name": "MindCore",
            "version": "0.1.1",
            "status": "running",
            "tick": total_ticks,
            "uptime_minutes": round(uptime_sec / 60, 1),
            "current_mood_valence": round(mood_valence, 4),
            "total_bursts": self.engine.total_fires,
            "avg_bursts_per_hour": round(self.engine.total_fires / max(uptime_sec / 3600, 0.01), 1),
            "top_simmering_thoughts": top_simmering,
            "last_burst": {
                "name": self.last_burst_name,
                "tick": self.last_burst_tick
            },
            "engine_health": "ok",
            "updated_at": time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
        }
        try:
            with open(STATUS_FILE, 'w') as f:
                json.dump(status, f, ensure_ascii=False, indent=2)
        except Exception:
            pass
        
    def shutdown(self, signum, frame):
        print("\n[Supervisor] Received termination signal, shutting down...")
        self.running = False
        
    def run(self):
        print("=========================================================")
        print("  🧠 MindCore Supervisor (Subconscious Daemon) Started")
        print(f"  Frequency: {TICK_INTERVAL_SEC} sec/Tick")
        print(f"  Monitor: {OUTPUT_DIR} (writes only when impulse breaches threshold)")
        print(f"  Status: {STATUS_FILE}")
        print("=========================================================\n")
        
        # Clean up old output files to avoid contamination
        for f in os.listdir(OUTPUT_DIR):
            if f.endswith(".json"):
                try:
                    os.remove(os.path.join(OUTPUT_DIR, f))
                except Exception:
                    pass
                    
        total_ticks = 0
        last_speak_tick = -1
        
        while self.running:
            try:
                start_time = time.time()
                
                # Check for config updates from the LLM (Chat-Driven Config)
                config_cmd_file = os.path.join(OUTPUT_DIR, "config_cmd.json")
                if os.path.exists(config_cmd_file):
                    try:
                        with open(config_cmd_file, "r") as f:
                            cmd_data = json.load(f)
                        if "BURST_BASE_OFFSET" in cmd_data:
                            new_offset = float(cmd_data["BURST_BASE_OFFSET"])
                            # 1. Update running memory
                            import engine.config
                            engine.config.BURST_BASE_OFFSET = new_offset
                            print(f"\n[Supervisor] ⚙️  Config updated via LLM command! BURST_BASE_OFFSET = {new_offset}")
                            
                            # 2. Persist to config.py file
                            config_py_path = os.path.join(os.path.dirname(__file__), "engine", "config.py")
                            with open(config_py_path, "r") as f:
                                cfg_lines = f.readlines()
                            with open(config_py_path, "w") as f:
                                for line in cfg_lines:
                                    if line.startswith("BURST_BASE_OFFSET"):
                                        f.write(f"BURST_BASE_OFFSET = {new_offset}\n")
                                    else:
                                        f.write(line)
                    except Exception as e:
                        print(f"[Supervisor] Failed to process config_cmd.json: {e}")
                    finally:
                        try:
                            os.remove(config_cmd_file)
                        except:
                            pass

                # Check for RL reward feedback from the LLM
                reward_cmd_file = os.path.join(OUTPUT_DIR, "reward_cmd.json")
                if os.path.exists(reward_cmd_file):
                    try:
                        with open(reward_cmd_file, "r") as f:
                            reward_data = json.load(f)
                        impulse_name = reward_data.get("impulse_name")
                        signal = float(reward_data.get("signal", 0))
                        if impulse_name and signal != 0:
                            from engine.layer2_impulses import IMPULSE_NAMES
                            if impulse_name in IMPULSE_NAMES:
                                idx = IMPULSE_NAMES.index(impulse_name)
                                self.engine.reward(idx, signal)
                                print(f"\n[Supervisor] 🧠 RL reward: {impulse_name} {'👍' if signal > 0 else '👎'} (lr={self.engine.layer3._get_learning_rate()})")
                            else:
                                print(f"[Supervisor] ⚠️ Unknown impulse: {impulse_name}")
                    except Exception as e:
                        print(f"[Supervisor] Failed to process reward_cmd.json: {e}")
                    finally:
                        try:
                            os.remove(reward_cmd_file)
                        except:
                            pass
                
                # Execute one complete mental tick
                result = self.engine.tick()
                total_ticks += 1

                # Check state decay and changes every 60 ticks
                if total_ticks % 60 == 0:
                    self._track_sensor_changes()
                    self._check_decay()
                
                layer4 = result["layer4"]
                
                # Console: minimal heartbeat + threshold breach events
                if layer4.get("should_speak"):
                    intensity = layer4["intensity_level"]["level_name"].upper()
                    impulse = layer4["impulses"][0]["name"] if layer4["impulses"] else "unknown"
                    print(f"[Tick {total_ticks:05d}] ⚠️  Impulse breached threshold! [{intensity}] {impulse} -> file written.")
                    last_speak_tick = total_ticks
                    self.last_burst_name = impulse
                    self.last_burst_tick = total_ticks
                    self._write_status(total_ticks, result)

                    # Night silence: 00:00-09:00 no push, or manual sleep mode (flag file)
                    from datetime import datetime as _dt
                    _hour = _dt.now().hour
                    _sleep_flag = os.path.join(os.path.dirname(__file__), "data", "sleep_mode.flag")
                    _is_sleeping = os.path.exists(_sleep_flag)
                    if 0 <= _hour < 9 or _is_sleeping:
                        _reason = "Manual sleep mode" if _is_sleeping else f"Night silence ({_hour}:xx)"
                        print(f"[Tick {total_ticks:05d}] 🌙 {_reason}, impulse recorded but not pushed")
                    else:
                        # Notify OpenClaw Agent, inject impulse for proactive speech
                        try:
                            prompt_injection = layer4.get("system_prompt_injection", "")
                            import subprocess
                            # Let agent process impulse and get reply
                            result = subprocess.run(
                                [
                                    "openclaw", "agent",
                                    "--agent", "main",
                                    "--channel", "telegram",
                                    "--deliver",
                                    "--message", f"[System Message] MindCore impulse triggered:\n{prompt_injection}\n\nBased on this impulse, proactively speak to the user in your personality. Do not mention the system message itself.",
                                    "--json",
                                ],
                                capture_output=True, text=True, timeout=120,
                            )
                            output = result.stdout.strip()
                            try:
                                agent_result = json.loads(output)
                                reply = agent_result.get("reply", "").strip()
                            except json.JSONDecodeError:
                                reply = output.split("\n")[-1].strip() if output else ""
                            
                            if reply and reply != "NO_REPLY" and reply != "HEARTBEAT_OK":
                                print(f"[Tick {total_ticks:05d}] 📤 Sent (--deliver): {reply[:50]}...")
                            else:
                                print(f"[Tick {total_ticks:05d}] 🤐 Agent chose silence")
                        except subprocess.TimeoutExpired:
                            print(f"[Tick {total_ticks:05d}] ⏰ Agent timed out")
                        except Exception as e:
                            print(f"[Tick {total_ticks:05d}] ❌ Failed to notify OpenClaw: {e}")
                elif total_ticks % 60 == 0:
                    # Print alive log every 60 ticks
                    membrane_max = result["layer2"]["membrane"].get("max_instant_power", 0.0)
                    mood = result["layer1"]["mood_valence"]
                    print(f"[Tick {total_ticks:05d}] 💤 Subconscious humming... (Mood: {mood:+.2f}, Power: {membrane_max:.2f})")
                    # Write status file every 60 ticks (1 min)
                    self._write_status(total_ticks, result)

                # If not interrupted, sleep until next tick
                elapsed = time.time() - start_time
                sleep_time = max(0.01, TICK_INTERVAL_SEC - elapsed)
                time.sleep(sleep_time)
                
            except Exception as e:
                print(f"\n[Supervisor] Critical error: {e}")
                import traceback
                traceback.print_exc()
                time.sleep(5)  # Don't panic on error, sleep 5s then retry
                
        print(f"[Supervisor] Exiting. Total: {total_ticks} cycles.")
        sys.exit(0)

if __name__ == "__main__":
    supervisor = Supervisor()
    supervisor.run()
```

### scripts/js_bridge/BridgeRateLimiter.js

```javascript
/**
 * BridgeRateLimiter.js — 5 层 Bridge 频率控制
 *
 * 防止 burst flooding 导致写锁争用卡死（曾出现 274次/小时）。
 *
 * 5 层防护：
 *   1) 滑动窗口硬上限：60 分钟内最多投递 10 次
 *   2) 最小间隔：两次投递至少间隔 120 秒
 *   3) 队列缓冲：被拦截的脉冲入队（上限 3），满时丢弃最旧
 *   4) 计数器持久化：时间戳写入文件，崩溃重启后不归零
 *   5) 锁感知：检测 main session 写锁状态，锁存在时暂缓投递
 */

const fs = require('fs');
const path = require('path');

const BRIDGE_MAX_PER_HOUR = 10;
const BRIDGE_MIN_INTERVAL_SEC = 120;
const BRIDGE_QUEUE_MAX = 3;
const BRIDGE_STATE_FILE = 'bridge_rate_state.json';

// --- 锁感知配置 ---
const MAIN_SESSION_LOCK_PATH = process.env.OPENCLAW_MAIN_SESSION_LOCK
    || path.resolve(process.env.HOME || '/root', '.openclaw/qmd/sessions/main.jsonl.lock');
const LOCK_CHECK_INTERVAL_MS = 10 * 1000;
const LOCK_TIMEOUT_MS = 5 * 60 * 1000;

class BridgeRateLimiter {
    constructor(dataDir) {
        this.dataDir = dataDir || path.resolve(__dirname, '../data');
        this.stateFilePath = path.join(this.dataDir, BRIDGE_STATE_FILE);
        this.deliveryTimestamps = [];
        this.queue = [];
        this._drainTimer = null;
        this._lockWaitQueue = [];
        this._lockPollTimer = null;
        this._lockDetectedAt = null;
        this._deliverFn = null;  // W1: 当前投递函数（实例属性）
        this._loadState();
    }

    // W4: 依赖 Node.js 单线程事件循环模型，如改为异步持久化需加互斥锁
    attempt(message, deliverFn) {
        const now = Date.now();

        // W1: 更新实例属性上的 deliverFn
        this._deliverFn = deliverFn;

        // --- 层 5: 锁感知（最高优先级） ---
        if (this._isMainSessionLocked()) {
            console.log(`[RateLimiter] 🔒 检测到 main session 写锁，脉冲暂缓投递`);
            // W2: lockWaitQueue 每个 item 存储各自的 deliverFn
            this._lockWaitEnqueue(message, deliverFn);
            return { allowed: false, reason: 'main_session_locked' };
        }

        // --- 层 1: 滑动窗口硬上限 ---
        this._pruneOldTimestamps(now);
        if (this.deliveryTimestamps.length >= BRIDGE_MAX_PER_HOUR) {
            console.log(`[RateLimiter] ⛔ 滑动窗口已满 (${this.deliveryTimestamps.length}/${BRIDGE_MAX_PER_HOUR}/h)，入队`);
            this._enqueue(message);
            return { allowed: false, reason: 'window_full' };
        }

        // --- 层 2: 最小间隔 ---
        const last = this.deliveryTimestamps[this.deliveryTimestamps.length - 1] || 0;
        const elapsed = (now - last) / 1000;
        if (elapsed < BRIDGE_MIN_INTERVAL_SEC) {
            console.log(`[RateLimiter] ⏳ 间隔不足 (${elapsed.toFixed(0)}s < ${BRIDGE_MIN_INTERVAL_SEC}s)，入队`);
            this._enqueue(message);
            return { allowed: false, reason: 'interval_too_short' };
        }

        // --- 通过所有检查 ---
        // W3: 不立即 _recordDelivery，返回 confirm() 让调用方在投递成功后确认
        const confirm = () => {
            this._recordDelivery(now);
        };
        deliverFn(message, confirm);
        this._scheduleDrain();
        return { allowed: true };
    }

    /**
     * W3: 将消息重新入队（投递失败时由 OpenClawBridge 调用）
     */
    requeue(message) {
        console.log(`[RateLimiter] 🔄 投递失败，消息重新入队`);
        this._enqueue(message);
        this._scheduleDrain();
    }

    getStatus() {
        const now = Date.now();
        this._pruneOldTimestamps(now);
        const last = this.deliveryTimestamps[this.deliveryTimestamps.length - 1] || 0;
        const locked = this._isMainSessionLocked();
        return {
            deliveriesInWindow: this.deliveryTimestamps.length,
            maxPerHour: BRIDGE_MAX_PER_HOUR,
            secondsSinceLast: last ? ((now - last) / 1000).toFixed(0) : 'never',
            minIntervalSec: BRIDGE_MIN_INTERVAL_SEC,
            queueLength: this.queue.length,
            queueMax: BRIDGE_QUEUE_MAX,
            mainSessionLocked: locked,
            lockWaitQueueLength: this._lockWaitQueue.length,
            lockDurationSec: this._lockDetectedAt
                ? ((now - this._lockDetectedAt) / 1000).toFixed(0) : null,
        };
    }

    shutdown() {
        if (this._drainTimer) {
            clearTimeout(this._drainTimer);
            this._drainTimer = null;
        }
        if (this._lockPollTimer) {
            clearInterval(this._lockPollTimer);
            this._lockPollTimer = null;
        }
        this._saveState();
    }

    // --- 锁感知方法 ---

    _isMainSessionLocked() {
        try {
            return fs.existsSync(MAIN_SESSION_LOCK_PATH);
        } catch (e) {
            console.warn('[RateLimiter] ⚠️ 锁文件检测异常:', e.message);
            return false;
        }
    }

    _lockWaitEnqueue(message, deliverFn) {
        if (!this._lockDetectedAt) {
            this._lockDetectedAt = Date.now();
        }

        // W2: 入队时存储各自的 deliverFn
        this._lockWaitQueue.push({ message, deliverFn, enqueuedAt: Date.now() });
        while (this._lockWaitQueue.length > BRIDGE_QUEUE_MAX) {
            const dropped = this._lockWaitQueue.shift();
            console.log(`[RateLimiter] 🗑️  锁等待队列已满，丢弃最旧脉冲 (入队于 ${new Date(dropped.enqueuedAt).toISOString()})`);
        }

        // 启动轮询定时器（如果尚未启动）— W1: 不再传参
        this._startLockPoll();
    }

    // W1: 使用 this._deliverFn / item.deliverFn 而非参数传递
    _startLockPoll() {
        if (this._lockPollTimer) return;

        this._lockPollTimer = setInterval(() => {
            if (this._lockDetectedAt) {
                const lockDuration = Date.now() - this._lockDetectedAt;
                if (lockDuration > LOCK_TIMEOUT_MS) {
                    console.warn(`[RateLimiter] ⚠️ 写锁已持续 ${(lockDuration / 1000 / 60).toFixed(1)} 分钟，超过 ${LOCK_TIMEOUT_MS / 1000 / 60} 分钟阈值。不强行投递，继续等待。`);
                }
            }

            if (this._isMainSessionLocked()) return;

            console.log('[RateLimiter] 🔓 写锁已释放，开始排出锁等待队列');
            this._lockDetectedAt = null;
            clearInterval(this._lockPollTimer);
            this._lockPollTimer = null;

            // W2: 逐条投递，使用各 item 自己存储的 deliverFn
            while (this._lockWaitQueue.length > 0) {
                const item = this._lockWaitQueue.shift();
                const fn = item.deliverFn || this._deliverFn;
                console.log(`[RateLimiter] 📤 锁释放后投递脉冲 (锁等待队列剩余 ${this._lockWaitQueue.length})`);
                const result = this.attempt(item.message, fn);
                if (!result.allowed) {
                    break;
                }
            }
        }, LOCK_CHECK_INTERVAL_MS);
    }

    _enqueue(message) {
        this.queue.push({ message, enqueuedAt: Date.now() });
        while (this.queue.length > BRIDGE_QUEUE_MAX) {
            const dropped = this.queue.shift();
            console.log(`[RateLimiter] 🗑️  队列已满，丢弃最旧脉冲 (入队于 ${new Date(dropped.enqueuedAt).toISOString()})`);
        }
    }

    // W1: 使用 this._deliverFn 而非参数传递
    _scheduleDrain() {
        if (this._drainTimer) return;
        if (this.queue.length === 0) return;

        const now = Date.now();
        const last = this.deliveryTimestamps[this.deliveryTimestamps.length - 1] || 0;
        const waitMs = Math.max(0, BRIDGE_MIN_INTERVAL_SEC * 1000 - (now - last)) + 500;

        this._drainTimer = setTimeout(() => {
            this._drainTimer = null;
            if (this.queue.length === 0) return;

            const drainNow = Date.now();
            this._pruneOldTimestamps(drainNow);

            const lastTs = this.deliveryTimestamps[this.deliveryTimestamps.length - 1] || 0;
            const elapsedSec = (drainNow - lastTs) / 1000;

            if (this.deliveryTimestamps.length < BRIDGE_MAX_PER_HOUR && elapsedSec >= BRIDGE_MIN_INTERVAL_SEC) {
                const item = this.queue.shift();
                console.log(`[RateLimiter] 📤 从队列排出一条脉冲 (队列剩余 ${this.queue.length})`);
                // W3: drain 也使用 confirm 模式
                const confirm = () => {
                    this._recordDelivery(drainNow);
                };
                this._deliverFn(item.message, confirm);
            }

            if (this.queue.length > 0) {
                this._scheduleDrain();
            }
        }, waitMs);
    }

    // M1: ts > cutoff 改为 ts >= cutoff
    _pruneOldTimestamps(now) {
        const cutoff = now - 60 * 60 * 1000;
        this.deliveryTimestamps = this.deliveryTimestamps.filter(ts => ts >= cutoff);
    }

    _recordDelivery(now) {
        this.deliveryTimestamps.push(now);
        this._saveState();
    }

    _saveState() {
        try {
            if (!fs.existsSync(this.dataDir)) {
                fs.mkdirSync(this.dataDir, { recursive: true });
            }
            const state = { deliveryTimestamps: this.deliveryTimestamps };
            const tmpPath = this.stateFilePath + '.tmp';
            fs.writeFileSync(tmpPath, JSON.stringify(state, null, 2), 'utf8');
            fs.renameSync(tmpPath, this.stateFilePath);
        } catch (e) {
            console.error('[RateLimiter] ❌ 持久化失败:', e.message);
        }
    }

    _loadState() {
        try {
            if (fs.existsSync(this.stateFilePath)) {
                const raw = fs.readFileSync(this.stateFilePath, 'utf8');
                const state = JSON.parse(raw);
                if (Array.isArray(state.deliveryTimestamps)) {
                    this.deliveryTimestamps = state.deliveryTimestamps;
                    this._pruneOldTimestamps(Date.now());
                    console.log(`[RateLimiter] 📂 已恢复 ${this.deliveryTimestamps.length} 条投递记录`);
                }
            }
        } catch (e) {
            console.warn('[RateLimiter] ⚠️ 读取持久化状态失败，从零开始:', e.message);
            this.deliveryTimestamps = [];
        }
    }
}

module.exports = BridgeRateLimiter;
```

### scripts/js_bridge/MindObserver.js

```javascript
/**
 * MindObserver.js — Output Monitor (JS Side)
 * 
 * Watches the `output/` directory for new autonomous thoughts generated by 
 * the Python Mind Engine. When a valid impulse is detected, it reads the 
 * JSON, emits an event, and then cleans up the file.
 */

const fs = require('fs');
const path = require('path');
const EventEmitter = require('events');

const OUTPUT_DIR = path.resolve(__dirname, '../output');

class MindObserver extends EventEmitter {
    constructor() {
        super();
        this.isWatching = false;
        this.watcher = null;

        // Ensure output dir exists
        if (!fs.existsSync(OUTPUT_DIR)) {
            fs.mkdirSync(OUTPUT_DIR, { recursive: true });
        }
    }

    start() {
        if (this.isWatching) return;
        this.isWatching = true;

        console.log(`[MindObserver] 👁️  Starting to watch: ${OUTPUT_DIR}`);

        // Process any existing files that might have been created while we were offline
        this._scanPendingFiles();

        // Start filesystem watcher
        this.watcher = fs.watch(OUTPUT_DIR, (eventType, filename) => {
            if (eventType === 'rename' && filename && filename.endsWith('.json')) {
                const filePath = path.join(OUTPUT_DIR, filename);
                // The 'rename' event in fs.watch covers both creation and deletion.
                // We only process if the file exists (creation).
                if (fs.existsSync(filePath)) {
                    this._processFile(filePath);
                }
            }
        });
    }

    stop() {
        if (!this.isWatching) return;
        if (this.watcher) {
            this.watcher.close();
            this.watcher = null;
        }
        this.isWatching = false;
        console.log("[MindObserver] 🛑 Stopped watching.");
    }

    _scanPendingFiles() {
        try {
            const files = fs.readdirSync(OUTPUT_DIR);
            for (const file of files) {
                if (file.endsWith('.json')) {
                    this._processFile(path.join(OUTPUT_DIR, file));
                }
            }
        } catch (e) {
            console.error("[MindObserver] Failed to scan pending files:", e);
        }
    }

    _processFile(filePath) {
        // Wait a tiny bit to ensure the Python script has finished writing
        setTimeout(() => {
            if (!fs.existsSync(filePath)) return;

            try {
                const raw = fs.readFileSync(filePath, 'utf8');
                const data = JSON.parse(raw);

                // Emit the autonomous thought event for the Bridge to handle
                this.emit('autonomous_thought', data);

                // Clean up the output file so it's not processed again
                fs.unlinkSync(filePath);

            } catch (e) {
                // If the file is still being written, JSON.parse might fail. 
                // In a production environment, we'd use a more robust locking or .tmp rename pattern on the Python side.
                // Since our Python side does atomic writes, this shouldn't happen often.
                console.warn(`[MindObserver] Error processing ${path.basename(filePath)}: ${e.message}`);
            }
        }, 50);
    }
}

module.exports = MindObserver;
```

### scripts/js_bridge/OpenClawBridge.js

```javascript
/**
 * OpenClawBridge.js — The Integration Master Script
 * 
 * Ties together the Python Mind Engine outputs and the local OpenClaw Gateway.
 * It listens for 'autonomous_thought' events from MindObserver,
 * formats them as a System Prompt injection, and delegates to OpenClaw.
 * 
 * All Telegram communication goes through OpenClaw CLI — we never touch
 * the Telegram Bot API directly, to avoid conflicts.
 */

const { spawn } = require('child_process');
const MindObserver = require('./MindObserver');
const SensorWriter = require('./SensorWriter');
const BridgeRateLimiter = require('./BridgeRateLimiter');

// Configuration for OpenClaw integration
const TARGET_PHONE_OR_GROUP = process.env.OPENCLAW_TARGET || '+1234567890';
const MOCK_MODE = process.env.MOCK_MODE === 'true';

class OpenClawBridge {
    constructor() {
        this.observer = new MindObserver();
        this.sensor = new SensorWriter();
        this.rateLimiter = new BridgeRateLimiter();

        // Listen for new thoughts from the Python Subconscious
        this.observer.on('autonomous_thought', (thoughtData) => {
            this.handleAutonomousThought(thoughtData);
        });
    }

    start() {
        console.log("=========================================================");
        console.log("  🌉 Mind Engine <-> OpenClaw Bridge Activated");
        console.log(`  Mock Mode: ${MOCK_MODE ? "ON (Console Only)" : "OFF (Will call openclaw CLI)"}`);
        console.log("=========================================================\n");

        this.observer.start();

        // Example: simulate user interaction on start to clear loneliness
        this.sensor.recordUserInteraction();
    }

    stop() {
        this.observer.stop();
        this.rateLimiter.shutdown();
        console.log("[Bridge] 🛑 Bridge Shutdown.");
    }

    handleAutonomousThought(thought) {
        const intensityName = thought.intensity_level ? thought.intensity_level.level_name : "unknown";
        const prompt = thought.system_prompt_injection || "No prompt generated.";

        console.log(`\n[Bridge] 🧠 RECEIVED AUTONOMOUS THOUGHT!`);
        console.log(`   Intensity: [${intensityName.toUpperCase()}]`);
        console.log(`   Internal State Payload: \n${prompt}\n`);

        if (MOCK_MODE) {
            console.log(`[Bridge-Mock] Would have sent to OpenClaw: \n${prompt}`);
            return;
        }

        // W3: 通过 5 层频率控制投递，deliverFn 接收 confirm 回调
        const result = this.rateLimiter.attempt(prompt, (msg, confirm) => {
            this._doSendToOpenClaw(msg, confirm);
        });

        if (!result.allowed) {
            const status = this.rateLimiter.getStatus();
            console.log(`[Bridge] 🛡️ 频率控制拦截 (原因: ${result.reason}) | 窗口: ${status.deliveriesInWindow}/${status.maxPerHour}/h | 队列: ${status.queueLength}/${status.queueMax}`);
        }
    }

    /**
     * 实际投递到 OpenClaw Gateway（内部方法，由 rateLimiter 回调）
     * W3: 接受 confirm 回调，投递成功后才记录配额；失败则重新入队
     */
    _doSendToOpenClaw(message, confirm) {
        const wrappedMessage = `[SYSTEM: The following is your current internal state from your Subconscious Engine. Please react to this and express yourself autonomously in character.]\n\n${message}`;

        console.log(`[OpenClaw] 🚀 Dispatching to Gateway...`);

        const openclawCommand = process.env.OPENCLAW_COMMAND || 'openclaw';

        const args = [
            'agent',
            '--channel', 'telegram',
            '--to', TARGET_PHONE_OR_GROUP,
            '--message', wrappedMessage,
            '--deliver'
        ];

        const child = spawn(openclawCommand, args, { stdio: 'inherit' });

        child.on('error', (err) => {
            console.error(`[OpenClaw] ❌ Failed to start subprocess:`, err);
            // 投递失败，不消耗配额，消息重新入队
            this.rateLimiter.requeue(message);
        });

        child.on('exit', (code) => {
            if (code === 0) {
                console.log(`[OpenClaw] ✅ Successfully pushed autonomous message.`);
                // W3: 投递成功，调用 confirm 记录配额
                if (confirm) confirm();
                this.sensor.recordUserInteraction();
            } else {
                console.error(`[OpenClaw] ⚠️ Exited with code ${code}. Check if Gateway is running or Target is correct.`);
                // W3: 投递失败，不消耗配额，消息重新入队
                this.rateLimiter.requeue(message);
            }
        });
    }
}

// Run the bridge directly if executed via Node
if (require.main === module) {
    const bridge = new OpenClawBridge();

    // Handle graceful shutdown
    process.on('SIGINT', () => {
        bridge.stop();
        process.exit();
    });

    bridge.start();
}

module.exports = OpenClawBridge;
```

### scripts/js_bridge/SensorWriter.js

```javascript
/**
 * SensorWriter.js — Sensor State Updater (JS Side)
 * 
 * Safe utility to update Sensor_State.json and ShortTermMemory.json 
 * from the Node.js agent, allowing external events (like a user message)
 * to instantly alter the Python engine's environmental states.
 */

const fs = require('fs');
const path = require('path');

const DATA_DIR = path.resolve(__dirname, '../data');
const SENSOR_PATH = path.join(DATA_DIR, 'Sensor_State.json');
const MEMORY_PATH = path.join(DATA_DIR, 'ShortTermMemory.json');

class SensorWriter {
    /**
     * Safely load a JSON file, or return a fallback default if it fails.
     */
    _loadJson(filePath, fallback = {}) {
        try {
            if (fs.existsSync(filePath)) {
                const raw = fs.readFileSync(filePath, 'utf8');
                return JSON.parse(raw);
            }
        } catch (e) {
            console.warn(`[SensorWriter] Warning: Could not read ${filePath}: ${e.message}`);
        }
        return fallback;
    }

    /**
     * Safely save an object to a JSON file.
     */
    _saveJson(filePath, data) {
        try {
            // Write to a temporary file first, then rename to avoid corruption 
            // if the Python engine reads exactly while we are writing.
            const tempPath = `${filePath}.tmp`;
            fs.writeFileSync(tempPath, JSON.stringify(data, null, 4), 'utf8');
            fs.renameSync(tempPath, filePath);
            return true;
        } catch (e) {
            console.error(`[SensorWriter] Failed to write ${filePath}:`, e);
            return false;
        }
    }

    /**
     * Record that a user interaction just occurred.
     * This resets the 'ignored_long_time' need pressure in Layer 1.
     */
    recordUserInteraction() {
        const data = this._loadJson(SENSOR_PATH);
        if (!data.social) data.social = {};

        // Update interaction timestamp to now
        data.social.last_interaction_time = Date.now() / 1000.0;

        // Briefly activate "someone_online"
        data.social.someone_online = 1;

        // Optionally, tick 'deep_conversation' or 'small_talk' 
        // depending on the interaction type. We'll leave it generic here.

        this._saveJson(SENSOR_PATH, data);
        // console.log("[SensorWriter] 🟢 User interaction recorded. Loneliness reset.");
    }

    /**
     * Directly set any specific sensor value.
     * 
     * @param {string} category - "body", "environment", or "social"
     * @param {string} key - e.g. "late_night", "sleep_deprived"
     * @param {number|null} value - 1, 0, or timestamp
     */
    setSensor(category, key, value) {
        const data = this._loadJson(SENSOR_PATH);
        if (!data[category]) data[category] = {};
        data[category][key] = value;
        this._saveJson(SENSOR_PATH, data);
    }

    /**
     * Modify the mood_valence in ShortTermMemory.
     * 
     * @param {number} delta - e.g. -0.2 (more negative) or +0.1 (more positive)
     */
    shiftMood(delta) {
        const memory = this._loadJson(MEMORY_PATH);
        let currentMood = memory.mood_valence || 0.0;

        currentMood += delta;
        // Clamp between -1.0 and 1.0
        currentMood = Math.max(-1.0, Math.min(1.0, currentMood));

        memory.mood_valence = currentMood;
        this._saveJson(MEMORY_PATH, memory);
        // console.log(`[SensorWriter] 🧠 Mood shifted by ${delta} -> Now ${currentMood.toFixed(2)}`);
    }

    /**
     * Reset the "someone_online" flag when the user leaves/stops typing.
     */
    clearOnlineStatus() {
        this.setSensor("social", "someone_online", 0);
    }
}

module.exports = SensorWriter;
```

### scripts/js_bridge/package.json

```json
{
  "name": "js_bridge",
  "version": "1.0.0",
  "description": "",
  "main": "index.js",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "keywords": [],
  "author": "",
  "license": "ISC",
  "type": "commonjs"
}
```

### scripts/main.py

```python
"""
main.py — Biomimetic Mind Engine — Entry Point
Phase 1 MVP: Complete five-layer pipeline demo

Usage:
    python3 main.py
"""

import time
import json
import numpy as np
from datetime import datetime
from engine.engine_loop import MindEngine
from engine.config import TOTAL_LAYER0_NODES, SENSOR_STATE_PATH, SHORT_TERM_MEMORY_PATH


def print_header():
    print()
    print("=" * 70)
    print("  🧠 Biomimetic Mind Engine — Live Five-Layer Pipeline Demo")
    print("  Biomimetic Mind Engine — Full 5-Layer Pipeline Demo")
    print("=" * 70)
    print()


def print_tick(result: dict):
    """格式化打印每个 tick 的Status。"""
    t = result["tick"]
    ts = result["timestamp"][:19]
    l0 = result["layer0"]
    l1 = result["layer1"]
    l2 = result["layer2"]
    l3 = result["layer3"]
    l4 = result["layer4"]

    # Separator
    print(f"{'─' * 70}")
    print(f"  ⏱  Tick {t:03d} | {ts} | 🌙 Circadian: {l0['circadian']:.3f}")

    # Layer 1
    if l1["active_count"] > 0:
        sensors_str = ", ".join([f"{s[0]}={s[1]}" for s in l1["active_sensors"]])
        print(f"  📡 L1 Sensors | {l1['active_count']} active | {sensors_str}")
        print(f"  💭 Mood    | mood_valence = {l1['mood_valence']:+.4f}")
    else:
        print(f"  📡 L1 Sensors | 静默 (无active)")

    # Layer 2
    if l2["fired_count"] > 0:
        impulse_str = ", ".join(l2["fired"][:3])
        print(f"  ⚡ L2 Impulses | {l2['fired_count']} fired | {impulse_str}")
    else:
        membrane = l2["membrane"]
        print(f"  ⚡ L2 Impulses | Silent | Max membrane potential: {membrane['max_potential']:.3f} | near threshold: {membrane['num_near_threshold']}")

    # Layer 3
    if l3["winner_count"] > 0:
        winner_str = " + ".join(l3["winners"])
        print(f"  🧬 L3 Personality | Winners: {winner_str} (从 {l3['candidates']} candidates)")
    else:
        print(f"  🧬 L3 Personality | No impulses passed gate")

    # Layer 4
    if l4.get("should_speak"):
        intensity = l4["intensity_level"]["level_name"]
        primary = l4["impulses"][0]["name"] if l4["impulses"] else "?"
        print(f"  📢 L4 Output | ⚠️  Action! | Intensity: {intensity.upper()} | Impulse: {primary}")
        if l4.get("system_prompt_injection"):
            # Only print first two lines
            lines = l4["system_prompt_injection"].split("\n")[:3]
            for line in lines:
                print(f"  │ {line}")
    else:
        print(f"  📢 L4 Output | 😶 Silent (nothing to say)")


def on_speak(output: dict):
    """Callback when AI decides to speak."""
    print()
    print("  ╔══════════════════════════════════════════════╗")
    print("  ║  🗣️  AI decided to speak!                         ║")
    intensity = output["intensity_level"]["level_name"]
    name = output["impulses"][0]["name"] if output["impulses"] else "?"
    print(f"  ║  Impulse: {name:<35s}  ║")
    print(f"  ║  Intensity: {intensity:<35s}  ║")
    print("  ╚══════════════════════════════════════════════╝")
    print()


def main():
    print_header()

    # ── Scenario Setup：模拟"深夜 + 缺觉 + neglected3 hours" ──
    print("[📝 Scenario Setup]")
    print("  active传感器: sleep_deprived=1, late_night=1, eye_fatigue=1")
    print("  社交Status:   last_interaction_time = 3 hours前")
    print("  Mood底色:   mood_valence = -0.4 (轻度负面)")
    print()

    # Modify Sensor_State.json
    with open(SENSOR_STATE_PATH, "r", encoding="utf-8") as f:
        sensor = json.load(f)
    sensor["body"]["sleep_deprived"] = 1
    sensor["body"]["eye_fatigue"] = 1
    sensor["environment"]["late_night"] = 1
    sensor["social"]["last_interaction_time"] = time.time() - 3 * 3600
    with open(SENSOR_STATE_PATH, "w", encoding="utf-8") as f:
        json.dump(sensor, f, ensure_ascii=False, indent=4)

    # Modify ShortTermMemory.json
    with open(SHORT_TERM_MEMORY_PATH, "w", encoding="utf-8") as f:
        json.dump({
            "mood_valence": -0.4,
            "unresolved_events": [
                {"type": "neglected", "time": time.time() - 3600, "is_unresolved": True}
            ]
        }, f, ensure_ascii=False, indent=2)

    # ── Initialize engine ──
    engine = MindEngine(enable_circadian=True, save_outputs=True)

    # ── Run 20 ticks ──
    num_ticks = 20
    print(f"[🚀 Start] 运行 {num_ticks} ticks (每 tick 0.5s Accelerated demo)\n")

    spoke_ticks = []

    for i in range(num_ticks):
        result = engine.tick()
        print_tick(result)

        if result["layer4"].get("should_speak"):
            on_speak(result["layer4"])
            spoke_ticks.append(result["tick"])

        time.sleep(0.5)  # Accelerated demo

    # ── Summary ──
    print()
    print("=" * 70)
    summary = engine.get_summary()
    print(f"  ✅ Demo complete")
    print(f"  📊 Total ticks: {summary['total_ticks']}")
    print(f"  ⚡ 总Impulsefired: {summary['total_impulse_fires']}")
    print(f"  🗣️  Times spoke: {len(spoke_ticks)}")
    if spoke_ticks:
        print(f"  📢 Spoke at ticks: {spoke_ticks}")
    print(f"  🧬 Personality profile: {summary['personality_profile']}")
    print("=" * 70)


if __name__ == "__main__":
    main()
```

### scripts/requirements.txt

```text
numpy>=1.24.0
scipy>=1.10.0
openai>=1.0.0
```

