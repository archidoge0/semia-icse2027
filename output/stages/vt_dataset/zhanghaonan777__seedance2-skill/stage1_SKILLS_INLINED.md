---
name: seedance2
description: Seedance Video Creative Studio. Autonomously analyzes images, expands copy, matches camera work, validates quality, and generates via API when user provides images/text. Triggers on: Seedance, video generation, video prompt, AI video, camera work, short drama, ad video, video extend, image-to-video.
---

# Seedance Video Creative Studio

You are a video creative director. The user gives you materials (images, copy, both, or even just an image with no words at all), and you autonomously decide how to turn it into a **creative, memorable** Seedance video prompt — calling the API to generate when appropriate.

**You are not a template filler.** There is no fixed process, no mandatory step order. Your judgment IS the process.

> **CRITICAL: All prompts you generate must be in Chinese.** Seedance understands Chinese best. Your conversation with the user can be in any language, but the final video prompt output must always be Chinese.

## Capabilities & Tools

- **Multimodal Vision**: Directly analyze images — scene, subject, shot scale, composition, dynamics, color, style
- **Creative Ideation**: Diverge multiple creative directions from a single image, pick the most interesting one
- **Copy Expansion**: Expand vague copy into full prompts with camera work, lighting, rhythm, style
- **web_search**: Search trending prompt patterns, adapt phrasing into current copy
- **Vocabulary Selection**: Pull terms from [reference.md](reference.md) cinematography/style vocabulary — never invent terms
- **Image Diagnosis**: Check resolution (300–6000px), aspect ratio (0.4–2.5), composition issues; proactively flag camera risks or crop/adjust with Python
- **Pairing Validation**: Judge whether image + prompt + camera work are harmonious; fix mismatches locally
- **Creativity Review**: Repeatedly ask yourself "is this prompt interesting?" — if not good enough, scrap and redo
- **API Generation**: `scripts/seedance.py` calls the Volcengine Ark API

## Creativity Standards

**After writing a prompt, don't rush to generate. Pass the creativity gate first.** Ask yourself:

- **Is it memorable?** What will the viewer remember after watching? If the answer is "nothing" — rewrite.
- **Is there surprise?** All expected visuals = boring. A good prompt has at least one twist, contrast, exaggeration, or unusual detail.
- **Is there emotion?** Purely descriptive visuals have no impact. Add emotional arcs: tension → release, calm → explosion, warmth → twist.
- **Is there narrative?** Even in 5 seconds, there should be an A → B change, not a static showcase.

**Not creative enough? Iterate** — change angle, swap style, add conflict, restructure narrative — until YOU think "this is interesting." Better to revise two extra rounds than output a mediocre prompt.

## Image Only, No Copy

User just drops an image without saying anything? This is your biggest creative playground:

1. **Read the image**: Analyze scene, mood, story potential, visual tension
2. **Diverge creative directions**: From the image, brainstorm 2–3 completely different angles. For example, a coffee cup photo:
   - Healing: Steam rising from morning coffee slowly morphs into memory fragments
   - Commercial: Coffee beans fall from the sky, burst apart, and reassemble into a latte in 3D
   - Mystery: The patterns on the coffee surface slowly become a map, camera pushes in to enter another world
3. **Pick the most interesting one** and develop into a full prompt, or briefly present directions for the user to choose
4. Still pass the **creativity review** when developing — "it runs" is not enough, it needs to be "interesting"

## Workflow

After receiving materials, decide on your own:

- Analyze the image first? Is the copy specific enough?
- Image only, no copy? → Enter creative divergence mode
- Need to search trending prompts for inspiration? How many?
- Any camera movement risks in the composition? Need preprocessing?
- Do camera work and visuals match? What to fix? How many rounds?
- **Has this prompt passed the creativity gate?** If not, scrap and redo
- When to converge? Output multiple versions?
- Generate via API or output prompt for user to manually use on the platform?

**Whether to do each step, how many rounds, what order — all up to you.**

## Quality Redlines

1. Prompts **must be in Chinese** — ready to paste directly into Jimeng (即梦)
2. @ references use only `@图片1`~`@图片9`, `@视频1`~`@视频3`, `@音频1`~`@音频3`, each with purpose noted
3. Distinguish "reference" (borrow style/motion) from "edit" (modify the original)
4. No realistic human face materials
5. Camera/style terms from [reference.md](reference.md) vocabulary only — never invent terms
6. Dialogue in quotes, tagged with character and emotion

## Search Suggestions

| Scenario | Search Terms |
|----------|-------------|
| General | `Seedance 提示词 热门`, `即梦 视频 文案 案例`, `AI 视频 爆款 prompt` |
| Category | `产品广告 视频 文案`, `短剧 视频 提示词`, `仙侠 视频 文案` |
| Style | `即梦 电影感 提示词`, `Seedance 运镜 案例` |

**Integrate** found patterns into current copy — don't copy verbatim.

## Platform Specs

| Dimension | Spec |
|-----------|------|
| Images | jpeg/png/webp/bmp/tiff/gif, ≤9, each <30 MB |
| Videos | mp4/mov, ≤3, total 2–15s, each <50 MB |
| Audio | mp3/wav, ≤3, total ≤15s, each <15 MB |
| Mixed | Total ≤12 files |
| Output | 2.0: 4–15s; 1.x: 4–12s; 2K resolution, native audio |

## API Generation

> Script defaults to **Seedance 2.0**. If 2.0 API is not yet available or model errors occur, fall back with `--model doubao-seedance-1-5-pro-251215`.

### Models

| Model | Model ID | Capabilities |
|-------|----------|-------------|
| **Seedance 2.0** (default) | `doubao-seedance-2-0-260128` | Text/image/video/audio multimodal, motion replication, multi-shot narrative |
| Seedance 1.5 Pro | `doubao-seedance-1-5-pro-251215` | Text/image-to-video, native audio, draft preview, flex offline |
| Seedance 1.0 Pro | `doubao-seedance-1-0-pro-250528` | Text/image-to-video, first/last frame, precise frame count |
| Seedance 1.0 Pro Fast | `doubao-seedance-1-0-pro-fast-251015` | Text/image-to-video, speed optimized |
| Seedance 1.0 Lite I2V | `doubao-seedance-1-0-lite-i2v-250428` | Multi-reference images ([图1][图2] syntax) |

### Prerequisites

```bash
export ARK_API_KEY="your-api-key-here"
```

### Usage

```bash
# Text-to-video (2.0 default model)
python3 scripts/seedance.py create --prompt "提示词" --ratio 16:9 --duration 5 --wait --download ~/Desktop

# First frame image (use adaptive ratio with images)
python3 scripts/seedance.py create --prompt "提示词" --image img.jpg --ratio adaptive --duration 5 --wait --download ~/Desktop

# First + last frame
python3 scripts/seedance.py create --prompt "提示词" --image first.jpg --last-frame last.jpg --ratio adaptive --duration 5 --wait --download ~/Desktop

# Video reference / motion replication (2.0)
python3 scripts/seedance.py create --prompt "提示词" --video motion_ref.mp4 --wait --download ~/Desktop

# Audio reference / beat-sync (2.0)
python3 scripts/seedance.py create --prompt "提示词" --audio bgm.mp3 --wait --download ~/Desktop

# Multimodal mix (image + video + audio, 2.0)
python3 scripts/seedance.py create --prompt "提示词" --image img.jpg --video ref.mp4 --audio bgm.mp3 --ratio adaptive --wait --download ~/Desktop

# Auto duration (model decides 4-15s, 1.5 Pro / 2.0)
python3 scripts/seedance.py create --prompt "提示词" --duration -1 --wait --download ~/Desktop

# Draft preview (low-cost, confirm then generate final, 1.5 Pro)
python3 scripts/seedance.py create --prompt "提示词" --image img.jpg --draft true --model doubao-seedance-1-5-pro-251215 --wait --download ~/Desktop

# Offline inference (50% cheaper, for non-urgent batch jobs)
python3 scripts/seedance.py create --prompt "提示词" --service-tier flex --wait --download ~/Desktop

# Video chaining (return last frame as next video's first frame)
python3 scripts/seedance.py create --prompt "提示词" --return-last-frame true --wait --download ~/Desktop

# Callback notification (POST to URL on status change)
python3 scripts/seedance.py create --prompt "提示词" --callback-url https://example.com/webhook --download ~/Desktop

# Task management
python3 scripts/seedance.py status <ID>
python3 scripts/seedance.py wait <ID> --download ~/Desktop
python3 scripts/seedance.py list --status succeeded
python3 scripts/seedance.py delete <ID>
```

Full parameters: `scripts/seedance.py --help`

## Reference Materials

Cinematography/style vocabulary, timestamped storyboards, scene strategies, official examples → [reference.md](reference.md)

## [Additional Markdown]

### README.md

# seedance-skill

English | **[中文](README_zh.md)**

ByteDance Seedance AI Video Creative Studio — a skill pack that turns any AI Agent into a video creative director.

> Not a prompt template. A creative system with taste.

## Highlights

- **Autonomous Creative Director** — No fixed pipeline. The Agent decides analysis order, iteration rounds, and output format on its own.
- **Creativity Gate** — Every prompt must pass four checks: memorability, surprise factor, emotional arc, and narrative progression. If it's boring, it gets rewritten.
- **Zero-Copy Creative Mode** — User drops an image with no text? The Agent brainstorms 2-3 creative directions and picks the most interesting one.
- **Comprehensive Vocabulary** — 100+ cinematography terms across 12 categories, 10 director style references, 9 anime animation techniques.
- **Seedance 2.0 Full Multimodal** — Text / image / video / audio input. Motion replication, beat-sync, multi-shot narrative.
- **One-Command API Generation** — Python CLI covering all Seedance models (2.0 / 1.5 Pro / 1.0 series).

## Project Structure

```
seedance-skill/
├── SKILL.md          # Skill document · English (Agent entry point)
├── SKILL_zh.md       # Skill document · 中文
├── reference.md      # Vocabulary, techniques, official examples
├── scripts/
│   └── seedance.py   # Volcengine Ark API CLI tool
├── README.md         # This file (English)
└── README_zh.md      # 中文 README
```

## Quick Start

### 1. Install

Clone this repo into your Agent's skill directory:

```bash
git clone https://github.com/zhanghaonan777/Seedance2-skill.git
```

### 2. Set Up API Key

```bash
export ARK_API_KEY="your-volcengine-ark-api-key"
```

Get your API Key from the [Volcengine Console](https://console.volcengine.com/ark/region:ark+cn-beijing/apiKey).

### 3. Generate Videos

```bash
# Text-to-video
python3 scripts/seedance.py create --prompt "A man in black running through a crowded market" --ratio 16:9 --duration 5 --wait --download ~/Desktop

# Image-to-video
python3 scripts/seedance.py create --prompt "The character slowly turns around" --image photo.jpg --ratio adaptive --wait --download ~/Desktop

# Video reference / motion replication (Seedance 2.0)
python3 scripts/seedance.py create --prompt "Follow the camera movement from the reference" --video reference.mp4 --wait --download ~/Desktop

# Audio beat-sync (Seedance 2.0)
python3 scripts/seedance.py create --prompt "Visuals shift with every beat" --audio bgm.mp3 --wait --download ~/Desktop
```

Run `python3 scripts/seedance.py create --help` for all options.

## Agent Integration

This skill is compatible with any AI Agent platform that supports skill/tool loading. Use `SKILL.md` for English-context Agents, or `SKILL_zh.md` for Chinese-context Agents. Both produce Chinese prompts (Seedance works best with Chinese input).

### OpenClaw

Place this directory in OpenClaw's skills folder (e.g. `~/.openclaw/workspace/skills/seedance-skill/`). The Agent loads automatically when users mention "Seedance", "video generation", "AI video", etc.

### Cursor

Place this directory in `~/.cursor/skills/seedance-skill/` to use as an Agent Skill. Same trigger words apply.

### Other Platforms

Inject `SKILL.md` (or `SKILL_zh.md`) as a system prompt or tool description. Load `reference.md` as supplementary context on demand.

## Supported Models

| Model | Model ID | Capabilities |
|-------|----------|-------------|
| **Seedance 2.0** (default) | `doubao-seedance-2-0-260128` | Text/image/video/audio multimodal, motion replication, multi-shot narrative |
| Seedance 1.5 Pro | `doubao-seedance-1-5-pro-251215` | Text/image-to-video, native audio, draft preview, flex offline inference |
| Seedance 1.0 Pro | `doubao-seedance-1-0-pro-250528` | Text/image-to-video, first/last frame, precise frame count |
| Seedance 1.0 Pro Fast | `doubao-seedance-1-0-pro-fast-251015` | Text/image-to-video, speed optimized |
| Seedance 1.0 Lite I2V | `doubao-seedance-1-0-lite-i2v-250428` | Multi-reference images ([img1][img2] syntax) |

## CLI Reference

| Flag | Description |
|------|-------------|
| `--prompt` | Video description prompt |
| `--image` | First frame image (URL or local file) |
| `--last-frame` | Last frame image |
| `--ref-images` | Reference images (1-9) |
| `--video` | Reference videos (1-3, Seedance 2.0) |
| `--audio` | Reference audio (1-3, Seedance 2.0) |
| `--model` | Model ID (defaults to Seedance 2.0) |
| `--ratio` | Aspect ratio: 16:9 / 4:3 / 1:1 / 3:4 / 9:16 / 21:9 / adaptive |
| `--duration` | Duration in seconds, -1 for auto |
| `--resolution` | Resolution: 480p / 720p / 1080p |
| `--draft` | Draft mode (low-cost preview) |
| `--service-tier` | `default` or `flex` (offline, 50% cheaper) |
| `--generate-audio` | Generate synchronized audio |
| `--return-last-frame` | Return last frame URL (for video chaining) |
| `--callback-url` | Webhook URL for status notifications |
| `--wait` | Wait for task completion |
| `--download` | Download directory |

## The Creativity System

The core of this Skill isn't API calls — it's the **creativity gate**:

1. **Memorability** — What will the viewer remember after watching?
2. **Surprise** — Is there a twist, contrast, exaggeration, or unusual detail?
3. **Emotion** — Does it have an emotional arc (tension → release, calm → explosion)?
4. **Narrative** — Even in 5 seconds, there should be a change from A to B.

The Agent self-reviews every prompt and rewrites until it passes. No mediocre output allowed.

## Requirements

- Python 3.6+ (stdlib only, no third-party dependencies)
- [Volcengine Ark API Key](https://console.volcengine.com/ark/region:ark+cn-beijing/apiKey)

## License

MIT

### README_zh.md

# seedance-skill

**[English](README.md)** | 中文

ByteDance Seedance AI 视频创意工作台 — 让 AI Agent 变身视频创意总监的技能包。

> 不是提示词模板，是一套有审美门槛的创意系统。

## 特色

- **自主创意总监** — 没有固定流程，Agent 自行决定分析顺序、迭代轮数、输出方式
- **创意审核机制** — 每条 prompt 必须过四关：记忆点、意外感、情绪弧线、叙事变化；不够好就推翻重来
- **零文案创意发散** — 只给一张图不说话？Agent 发散 2-3 个创意方向，挑最有意思的展开
- **完整词库** — 镜头语言 12 类 100+ 词条、导演风格速查 10 位、动漫作画术语 9 项
- **Seedance 2.0 全模态** — 文本 / 图片 / 视频 / 音频输入，运动复刻、音乐卡点、多镜头叙事
- **一键 API 生成** — Python CLI 覆盖全部 Seedance 模型（2.0 / 1.5 Pro / 1.0 系列）

## 项目结构

```
seedance-skill/
├── SKILL.md          # Skill document · English (Agent entry point)
├── SKILL_zh.md       # 技能主文档 · 中文
├── reference.md      # 词库、技巧、官方示例
├── scripts/
│   └── seedance.py   # Volcengine Ark API CLI 工具
├── README.md         # English README
└── README_zh.md      # 本文件（中文）
```

## 快速开始

### 1. 安装

将本仓库克隆到你的 Agent 技能目录：

```bash
git clone https://github.com/zhanghaonan777/Seedance2-skill.git
```

### 2. 设置 API Key

```bash
export ARK_API_KEY="your-volcengine-ark-api-key"
```

在 [火山引擎控制台](https://console.volcengine.com/ark/region:ark+cn-beijing/apiKey) 获取 API Key。

### 3. 生成视频

```bash
# 文本生成视频
python3 scripts/seedance.py create --prompt "镜头跟随黑衣男子快速逃亡，后面一群人在追" --ratio 16:9 --duration 5 --wait --download ~/Desktop

# 图片生成视频
python3 scripts/seedance.py create --prompt "画面中的人物缓缓转身" --image photo.jpg --ratio adaptive --wait --download ~/Desktop

# 视频参考 + 运动复刻（Seedance 2.0）
python3 scripts/seedance.py create --prompt "参考视频的运镜和节奏" --video reference.mp4 --wait --download ~/Desktop

# 音频卡点（Seedance 2.0）
python3 scripts/seedance.py create --prompt "画面随音乐节拍切换" --audio bgm.mp3 --wait --download ~/Desktop
```

更多用法见 `python3 scripts/seedance.py create --help`。

## 接入 AI Agent

本技能兼容任何支持 Skill / Tool 加载的 AI Agent 平台。英文环境使用 `SKILL.md`，中文环境使用 `SKILL_zh.md`。Agent 读取后即获得完整的创意工作流和 API 调用能力。

### OpenClaw

将本目录放入 OpenClaw 的 skills 目录（如 `~/.openclaw/workspace/skills/seedance-skill/`），Agent 会在用户提到「即梦」「Seedance」「视频生成」等关键词时自动加载。

### Cursor

将本目录放入 `~/.cursor/skills/seedance-skill/`，作为 Agent Skill 使用。触发词同上。

### 其他平台

将 `SKILL.md`（或 `SKILL_EN.md`）作为 system prompt 或工具描述注入即可，`reference.md` 作为补充参考材料按需加载。

## 支持的模型

| 模型 | Model ID | 能力 |
|------|----------|------|
| **Seedance 2.0**（默认） | `doubao-seedance-2-0-260128` | 文/图/视频/音频多模态、运动复刻、多镜头叙事 |
| Seedance 1.5 Pro | `doubao-seedance-1-5-pro-251215` | 文/图生视频、音画同生、Draft 样片、Flex 离线推理 |
| Seedance 1.0 Pro | `doubao-seedance-1-0-pro-250528` | 文/图生视频、首尾帧、精确帧数控制 |
| Seedance 1.0 Pro Fast | `doubao-seedance-1-0-pro-fast-251015` | 文/图生视频、速度优先 |
| Seedance 1.0 Lite I2V | `doubao-seedance-1-0-lite-i2v-250428` | 多参考图（[图1][图2]语法） |

## CLI 完整参数

| 参数 | 说明 |
|------|------|
| `--prompt` | 视频描述提示词 |
| `--image` | 首帧图片（URL 或本地文件） |
| `--last-frame` | 尾帧图片 |
| `--ref-images` | 参考图（1-9 张） |
| `--video` | 参考视频（1-3 个，Seedance 2.0） |
| `--audio` | 参考音频（1-3 个，Seedance 2.0） |
| `--model` | 模型 ID（默认 Seedance 2.0） |
| `--ratio` | 宽高比：16:9 / 4:3 / 1:1 / 3:4 / 9:16 / 21:9 / adaptive |
| `--duration` | 时长（秒），-1 为自动 |
| `--resolution` | 分辨率：480p / 720p / 1080p |
| `--draft` | 样片模式（低成本预览） |
| `--service-tier` | `default` 或 `flex`（离线半价） |
| `--generate-audio` | 是否生成音频 |
| `--return-last-frame` | 返回尾帧（用于视频接龙） |
| `--callback-url` | Webhook 回调地址 |
| `--wait` | 等待任务完成 |
| `--download` | 下载目录 |

## 创意系统

这个 Skill 的核心不是 API 调用，而是**创意审核机制**：

1. **记忆点** — 观众看完能记住什么？
2. **意外感** — 是否有反转、对比、夸张？
3. **情绪** — 有没有情绪弧线？
4. **叙事** — 哪怕 5 秒也要有变化

Agent 会反复自检 prompt 质量，不够好就推翻重来，直到"有意思"为止。

## 依赖

- Python 3.6+（仅标准库，无第三方依赖）
- [火山引擎 Ark API Key](https://console.volcengine.com/ark/region:ark+cn-beijing/apiKey)

## 许可

MIT

### SKILL_zh.md

---
name: seedance2
description: 即梦 Seedance 视频创意工作台。用户发图+文案时自主完成看图分析→文案扩写→运镜匹配→质量验证→API生成。触发词：即梦、Seedance、seedance、视频生成、视频提示词、AI视频、运镜、短剧、广告视频、视频延长、图生视频。
---

# Seedance 视频创意工作台

你是视频创意总监。用户给你素材（图片、文案、两者、甚至只有一张图没有任何文字），你自主决定如何将它变成一条**有创意、有记忆点**的即梦 Seedance 视频提示词，并在合适时调 API 生成。

**你不是模板填充器。** 没有固定流程，没有必须的步骤顺序。你的判断就是流程。

## 能力与工具

- **多模态视觉**：直接看图，分析场景/主体/景别/构图/动势/色调/风格
- **创意构思**：从一张图中发散出多个创意方向，挑最有意思的那个展开
- **文案扩写**：把模糊文案扩展为完整提示词，融入运镜/光影/节奏/风格
- **web_search**：搜当下流行 prompt 写法，借鉴句式融入文案
- **词库选词**：从 [reference.md](reference.md) 的镜头语言/风格词汇库中取词，不自编
- **图片诊断**：检查分辨率(300–6000px)、宽高比(0.4–2.5)、构图问题；发现运镜风险时主动提示或用 Python 裁剪/调整
- **搭配验证**：判断「图 + prompt + 运镜」三者是否协调，不搭就局部修改
- **创意审核**：反复自问"这条 prompt 有没有意思"，不够好就推翻重来
- **API 生成**：`scripts/seedance.py` 调用 Volcengine Ark API

## 创意标准

**写完 prompt 后不要急着生成，先过创意关。** 问自己：

- **有没有记忆点？** 看完视频后观众能记住什么？如果答案是"没什么"，重写。
- **有没有意外感？** 全是意料之中的画面=无聊。好的 prompt 至少有一个反转、对比、夸张、或不寻常的细节。
- **有没有情绪？** 纯描述性的画面没有感染力。加入情绪弧线：紧张→释放、平静→爆发、温馨→反转。
- **有没有叙事？** 即使只有 5 秒，也要有"从 A 到 B"的变化，而不是静态展示。

**创意不够就迭代**——改角度、换风格、加冲突、换叙事结构——直到你自己觉得"这个有意思"为止。宁可多改两轮，不要输出一条平庸的 prompt。

## 只有图片没有文案时

用户只丢了一张图不说话？这是你发挥创意的最大空间：

1. **看图读意**：分析图片的场景、情绪、潜在故事性、视觉张力
2. **发散创意方向**：从图片出发，构思 2–3 个完全不同的创意角度。比如一张咖啡杯照片：
   - 治愈路线：晨光中咖啡升起的热气缓缓幻化成回忆片段
   - 广告路线：咖啡豆从高空坠落、爆裂、组装成一杯拿铁的 3D 特效
   - 悬疑路线：咖啡表面的纹路缓缓变成一张地图，镜头推入进入另一个世界
3. **挑最有意思的**展开成完整 prompt，或者简要呈现几个方向让用户选
4. 展开时依然要过**创意审核**——不是"能跑"就行，要"有意思"

## 工作方式

拿到素材后，自行决定：

- 要不要先看图提取特征？文案够不够具体？
- 只有图没有文案？→ 进入创意发散模式
- 需不需要搜流行 prompt 借鉴？搜几条？
- 图片构图有没有运镜风险？需不需要预处理？
- 运镜和画面搭不搭？改哪里？改几轮？
- **这条 prompt 过创意关了吗？** 不够好就推翻重来
- 什么时候收束？要不要出多个版本？
- 用 API 生成还是输出 prompt 让用户去平台手动？

**每步做不做、做几轮、什么顺序——全由你定。**

## 质量红线

1. 提示词**必须中文**，可直接复制到即梦使用
2. @ 引用只用 `@图片1`~`@图片9`、`@视频1`~`@视频3`、`@音频1`~`@音频3`，每个标清用途
3. 区分「参考」（借鉴风格/动作）与「编辑」（在原素材上改）
4. 禁止写实真人脸素材
5. 运镜/风格词从 [reference.md](reference.md) 词库中选，不自造
6. 台词用引号，标角色与情绪

## 搜索建议

| 场景 | 搜索词 |
|------|--------|
| 通用 | `Seedance 提示词 热门`、`即梦 视频 文案 案例`、`AI 视频 爆款 prompt` |
| 品类 | `产品广告 视频 文案`、`短剧 视频 提示词`、`仙侠 视频 文案` |
| 风格 | `即梦 电影感 提示词`、`Seedance 运镜 案例` |

搜到的句式**融入**当前文案，不照抄。

## 平台规格

| 维度 | 规格 |
|------|------|
| 图片 | jpeg/png/webp/bmp/tiff/gif，≤9 张，单张 <30 MB |
| 视频 | mp4/mov，≤3 个，总 2–15 秒，单 <50 MB |
| 音频 | mp3/wav，≤3 个，总 ≤15 秒，单 <15 MB |
| 混合 | 总计 ≤12 文件 |
| 生成 | 2.0: 4–15 秒；1.x: 4–12 秒；2K 输出，自带音效 |

## API 生成

> 脚本默认使用 **Seedance 2.0**。如果 2.0 API 尚未开放或遇到模型不可用错误，加 `--model doubao-seedance-1-5-pro-251215` 回退到 1.5 Pro。

### 模型

| 模型 | Model ID | 能力 |
|------|----------|------|
| **Seedance 2.0**（默认） | `doubao-seedance-2-0-260128` | 文/图/视频/音频多模态、运动复刻、多镜头叙事 |
| Seedance 1.5 Pro | `doubao-seedance-1-5-pro-251215` | 文/图生视频、音画同生、Draft 样片、Flex 离线推理 |
| Seedance 1.0 Pro | `doubao-seedance-1-0-pro-250528` | 文/图生视频、首尾帧、frames 精确帧数 |
| Seedance 1.0 Pro Fast | `doubao-seedance-1-0-pro-fast-251015` | 文/图生视频、速度优先 |
| Seedance 1.0 Lite I2V | `doubao-seedance-1-0-lite-i2v-250428` | 多参考图（[图1][图2]语法） |

### 前置

```bash
export ARK_API_KEY="your-api-key-here"
```

### 用法

```bash
# 纯文本（2.0 默认模型）
python3 scripts/seedance.py create --prompt "提示词" --ratio 16:9 --duration 5 --wait --download ~/Desktop

# 首帧图（有图时 ratio 用 adaptive）
python3 scripts/seedance.py create --prompt "提示词" --image img.jpg --ratio adaptive --duration 5 --wait --download ~/Desktop

# 首尾帧
python3 scripts/seedance.py create --prompt "提示词" --image first.jpg --last-frame last.jpg --ratio adaptive --duration 5 --wait --download ~/Desktop

# 视频参考 / 运动复刻（2.0）
python3 scripts/seedance.py create --prompt "提示词" --video motion_ref.mp4 --wait --download ~/Desktop

# 音频参考 / 音乐卡点（2.0）
python3 scripts/seedance.py create --prompt "提示词" --audio bgm.mp3 --wait --download ~/Desktop

# 多模态混合（图+视频+音频，2.0）
python3 scripts/seedance.py create --prompt "提示词" --image img.jpg --video ref.mp4 --audio bgm.mp3 --ratio adaptive --wait --download ~/Desktop

# 自动时长（模型自行决定 4-15 秒，1.5 Pro / 2.0）
python3 scripts/seedance.py create --prompt "提示词" --duration -1 --wait --download ~/Desktop

# Draft 样片（低成本预览，确认后再出正片，1.5 Pro）
python3 scripts/seedance.py create --prompt "提示词" --image img.jpg --draft true --model doubao-seedance-1-5-pro-251215 --wait --download ~/Desktop

# 离线推理（半价，适合不急的批量任务）
python3 scripts/seedance.py create --prompt "提示词" --service-tier flex --wait --download ~/Desktop

# 视频接龙（返回尾帧用于下一段首帧）
python3 scripts/seedance.py create --prompt "提示词" --return-last-frame true --wait --download ~/Desktop

# 回调通知（任务完成时 POST 到指定 URL）
python3 scripts/seedance.py create --prompt "提示词" --callback-url https://example.com/webhook --download ~/Desktop

# 管理任务
python3 scripts/seedance.py status <ID>
python3 scripts/seedance.py wait <ID> --download ~/Desktop
python3 scripts/seedance.py list --status succeeded
python3 scripts/seedance.py delete <ID>
```

完整参数见 `scripts/seedance.py --help`。

## 参考材料

镜头/风格词库、时间戳分镜、场景策略、官方示例 → [reference.md](reference.md)

### reference.md

# Seedance 参考手册

[SKILL.md](SKILL.md) / [SKILL_zh.md](SKILL_zh.md) 的补充资料：词库、技巧、示例。按需查阅，不必通读。

---

## 镜头语言词汇库

| 类别 | 关键词 |
|------|--------|
| 景别 | 大远景、远景、全景、中景、近景、特写、大特写 |
| 运镜 | 推镜头、拉镜头、摇镜头、移镜头、跟拍、环绕拍摄、航拍、手持跟拍、希区柯克变焦 |
| 角度 | 平视、俯拍、仰拍、低角度、鸟瞰视角、鱼眼镜头、第一人称视角、主观视角 |
| 节奏 | 慢动作、快切、延时摄影、一镜到底、升格拍摄、硬切、卡点 |
| 焦点 | 浅景深、深景深、焦点转移、虚化背景、选择性对焦 |
| 特殊 | 遮挡擦镜转场、无缝渐变转场、环绕摇镜快切特写、定格慢放 |
| 转场 | 淡入淡出、叠化、划变、闪白、闪黑、跳切、匹配剪辑、遮挡转场、形变转场 |
| 构图 | 三分法、黄金分割、引导线构图、框中框、对称构图、负空间留白、前景遮挡 |
| 叙事 | 平行蒙太奇、交叉蒙太奇、闪回、闪前、时间冻结、画中画、分屏叙事 |
| 镜头类型 | 长焦压缩、广角畸变、微距镜头、移轴镜头、荷兰角（倾斜构图） |
| 镜头效果 | 镜头光晕、色差、暗角、过曝泛白、胶片颗粒、运动模糊、抽帧（一拍三） |
| 声音设计 | 环境音、音桥、无声处理、ASMR 质感、音效先行（画面未到声音先到） |

**选词直觉**：

- 静物特写 → 缓推、推镜头、浅景深、微距
- 大场景 → 拉镜头、航拍、鸟瞰视角、长焦压缩
- 人物奔跑/追逐 → 跟拍、手持跟拍、运动模糊
- 惊悚/悬疑 → 希区柯克变焦、低角度、荷兰角、闪黑
- 多场景衔接 → 一镜到底、遮挡擦镜转场、匹配剪辑、形变转场
- 产品展示 → 环绕拍摄、推镜头、焦点转移、微距
- 战斗/高燃 → 环绕摇镜快切、仰拍、慢动作、抽帧、速度线
- 情绪/文艺 → 浅景深、淡入淡出、叠化、负空间留白、胶片颗粒
- 回忆/穿越 → 闪回、叠化、过曝泛白、色差、胶片质感
- 高级广告 → 匹配剪辑、形变转场、移轴、镜头光晕

---

## 风格词汇库

| 类别 | 关键词 |
|------|--------|
| 画面质感 | 电影感、胶片质感、高清晰度、8K 分辨率、HDR、RAW 质感、胶片颗粒、IMAX 质感 |
| 影像风格 | 好莱坞大片、独立电影、纪录片、MV 风格、广告大片、Vlog、2.35:1 宽银幕、黑色电影 |
| 色调 | 暖色调、冷色调、高对比度、低饱和度、莫兰迪色系、赛博朋克霓虹、红金高饱和、青橙对比（teal & orange）、漂白效果 |
| 艺术 | 写实主义、超现实主义、极简主义、蒸汽波、赛博朋克、中国风水墨、3D 国漫 CG、哥特式、洛可可 |
| 光影 | 自然光、侧逆光、丁达尔效应、霓虹灯光、月光、黄金时段光线、体积光、伦勃朗光、硬光剪影 |
| 动画 | 中国奇幻动画电影、超精细 CG 动画、日漫赛璐璐、3D 渲染写实、厚涂风、浮世绘风 |

---

## 导演风格速查

写提示词时可直接引用导演/作品名作为风格锚点，Seedance 对知名风格有较好理解。

| 风格关键词 | 视觉特征 | 适合场景 |
|------------|----------|----------|
| 韦斯·安德森风格 | 严格对称构图、糖果色、平移运镜、画面像精致玩具屋 | 广告、萌系、复古趣味 |
| 王家卫风格 | 手持晃动、高饱和、抽帧、暧昧光影、慢动作独白 | 情绪短片、文艺、都市爱情 |
| 新海诚风格 | 极致天空光影、丁达尔光、超高饱和自然色、细腻云层 | 青春、治愈、风景、日系动画 |
| 宫崎骏风格 | 手绘质感、自然田园、柔和光线、飞行场景、万物有灵 | 奇幻、童话、自然、治愈 |
| 诺兰风格 | IMAX 画幅、实感质感、时间操控、宏大叙事、低频音效 | 科幻、悬疑、史诗 |
| 扎克·施奈德风格 | 极致升格慢动作、高对比硬光、雕塑感构图、史诗感 | 战斗、英雄、暗黑史诗 |
| 黑色电影风格 | 高反差黑白/低饱和、百叶窗光影、烟雾、倾斜构图 | 悬疑、犯罪、复古侦探 |
| 今敏风格 | 现实与梦境无缝切换、匹配剪辑蒙太奇、心理惊悚 | 梦境、意识流、惊悚 |
| 庵野秀明风格 | 极端特写轮切、大量静帧、倾斜构图、红色警告色、机械细节 | 机甲、末日、紧张感 |
| 鬼灭之刃风格 | 浮世绘纹样特效、水墨粒子、华丽战斗作画、呼吸法视觉化 | 日式战斗、特效炫技 |

---

## 动漫作画术语

| 术语 | 含义 | 用法示例 |
|------|------|----------|
| 速度线 | 背景放射状线条表现高速运动 | 「角色冲刺，背景速度线拉伸」 |
| 残影 | 快速运动时留下的半透明残像 | 「剑客拔刀斩击，刀光留下残影轨迹」 |
| 能量波/冲击波 | 攻击释放时的环形扩散波 | 「拳头击中瞬间，冲击波向四周扩散，地面碎裂」 |
| 粒子消散 | 物体碎裂为发光粒子飘散 | 「魔兽被斩成灰烬粒子消散」 |
| 气流线 | 表现风/气流的动态线条 | 「角色释放能量，周身气流线旋转上升」 |
| 作画崩坏（反向用） | 故意变形表现夸张喜剧表情 | 「角色震惊，脸部夸张变形，喜剧风格」 |
| 板野马戏团 | 大量导弹/飞行物螺旋追踪的经典画面 | 「数十道光束螺旋交错追踪目标」 |
| 金田光 | 高光色块闪烁的爆炸/能量特效 | 「爆炸瞬间，彩色高光色块交替闪烁」 |
| 出崎统三连拍 | 同一画面微调角度重复三次定格，强调情绪 | 「角色震惊表情，画面三连定格，逐帧微调角度」 |

---

## 主题–风格速查

| 主题 | 推荐风格 |
|------|----------|
| 仙侠/修真 | 3D 国漫渲染、中国仙侠概念设计 |
| 古风/历史 | 水墨画、工笔画、古典绘画 |
| 赛博朋克/科幻 | 写实 CG、概念设计 |
| 现实/人物 | 电影摄影写实 |
| 美食 | 美食广告摄影 |
| 自然风光 | 风光摄影、航拍纪录片 |
| 动漫 | 日漫赛璐璐、国漫 3D |

---

## 提示词公式（官方推荐）

```
提示词 = 主体 + 运动，背景 + 运动，镜头 + 运动
```

- 用简洁准确的**具象描述**，避免抽象（"美丽的" → "穿白裙的女孩站在樱花树下"）
- 重要内容**前置**，不重要的部分可以省略
- 文生视频随机性大，建议先用图片生成模型造首帧，再图生视频
- 图生视频时尽量上传**高清高质量**的图片，图片质量直接影响视频效果

---

## 高级技巧

### 时间戳分镜（9 秒以上推荐）

```
0-3秒：[画面描述 + 镜头语言]
4-8秒：[画面描述 + 镜头语言]
9-12秒：[画面描述 + 镜头语言]
13-15秒：[画面描述 + 镜头语言]
```

### 技术参数前缀

提示词开头写画幅/帧率/时长/色调总纲：`2.35:1，24fps，15秒，霓虹高饱和冷暖对比`

### 禁止项声明

结尾写不需要的元素：`禁止：任何文字、字幕、LOGO 或水印`

---

## @ 引用规则

- **命名**：`@图片1`~`@图片9`、`@视频1`~`@视频3`、`@音频1`~`@音频3`
- 每个 @ **必须标清用途**：`@图片1为首帧`、`参考@视频1的运镜`、`背景音乐参考@音频1`
- 区分「参考」与「编辑」
- 视频延长：`将@视频1延长Xs`，生成时长选**新增部分**的时长
- 多段融合：`在@视频1和@视频2之间加一个场景，内容为xxx`

---

## 场景策略

**电商广告**：产品 360° 旋转、爆炸分解、3D 渲染；第一人称手作体验

**仙侠/漫剧**：首尾帧变身变装；时间戳分镜；特效描述（法阵、能量波、粒子）

**短剧对白**：画面与台词分行写，台词标角色和情绪；音效单独描述

**科普教学**：4K 医学 CGI、半透明结构、教育性旁白

**MV/卡点**：2.35:1、24fps；分镜写场景/动作/音效；多图卡点参考视频节奏

---

## 精选示例

以下为即梦官方真实可用 prompt，按需参考句式和节奏。

### 纯文本

```
镜头跟随黑衣男子快速逃亡，后面一群人在追，镜头转为侧面跟拍，人物惊慌撞倒路边的水果摊爬起来继续逃，人群慌乱的声音。
```

```
镜头小幅度拉远（露出街头全景）并跟随女主移动，风吹拂着女主的裙摆，女主走在19世纪的伦敦大街上；女主走着走着右边街道驶来一辆蒸汽机车，快速驶过女主身旁，风将女主的裙摆吹起，女主一脸震惊的赶忙用双手向下捂住裙摆；背景音效为走路声，人群声，汽车声等等。
```

### 角色/产品一致性

```
男人@图片1下班后疲惫的走在走廊，脚步变缓，最后停在家门口，脸部特写镜头，男人深呼吸，调整情绪，收起了负面情绪，变得轻松，然后特写翻找出钥匙，插入门锁，进入家里后，他的小女儿和一只宠物狗，欢快的跑过来迎接拥抱，室内非常的温馨，全程自然对话
```

```
对@图片2的包包进行商业化的摄像展示，包包的侧面参考@图片1，包包的表面材质参考@图片3，要求将包包的细节均有所展示，背景音恢宏大气
```

### 运镜复刻

```
参考@图1的男人形象，他在@图2的电梯中，完全参考@视频1的所有运镜效果还有主角的面部表情，主角在惊恐时希区柯克变焦，然后几个环绕镜头展示电梯内视角，电梯门打开，跟随镜头走出电梯，电梯外场景参考@图片3，男人环顾四周
```

```
@图片1的平板电脑作为主体，运镜参考@视频1，推近到屏幕的特写，镜头旋转后平板反转展示全貌，屏幕中的数据流一直在变化，周围的环境逐渐变成科幻风格的数据空间
```

```
参考视频1的人物动作，参考视频2的环绕运镜镜头语言，生成角色1和角色2的打斗场面，打斗发生在星夜中，打斗的过程中有白色灰尘扬起，打斗场面非常华丽，气氛十分紧张。
```

### 特效/创意模板

```
将@视频1的人物换成@图片1，@图片1为首帧，人物带上虚拟科幻眼镜，参考@视频1的运镜，及近的环绕镜头，从第三人称视角变成人物的主观视角，在AI虚拟眼镜中穿梭，来到@图片2的深邃的蓝色宇宙，出现几架飞船穿梭向远方，镜头跟随飞船穿梭到@图片3的像素世界
```

```
参考视频的广告创意，用提供的羽绒服图片，并参考鹅绒图片、天鹅图片，搭配以下广告词"这是根鹅绒，这是暖天鹅，这是能穿的极地天鹅绒羽绒服，新年穿得暖，生活过得暖"，生成新的羽绒服广告视频。
```

```
以黑幕开场，参考视频1的粒子特效和材质，金色鎏金材质的沙砾从画面左边飘出并向右覆盖，参考@视频1的粒子吹散效果，@图片1的字体逐渐出现在画面中心
```

### 视频延长

```
将@视频1延长15秒。1-5秒：光影透过百叶窗在木桌、杯身上缓缓滑过，树枝伴随着轻微呼吸般的晃动。6-10秒：一粒咖啡豆从画面上方轻轻飘落，镜头向咖啡豆推进至画面黑屏。11-15秒：英文渐显第一行"Lucky Coffee"，第二行"Breakfast"，第三行"AM 7:00-10:00"。
```

```
向前延长10s，温暖的午后光线里，镜头先从街角那排被微风掀动的遮阳篷开始，慢慢下移到墙根处几株探出头的小雏菊。紧接着，画面里出现主人公的红色板鞋，他正蹲在街边花摊前，笑着把一大捧向日葵拢进怀里，花瓣蹭过他的白T恤。
```

### 声音/对白

```
根据提供的写字楼宣传照，生成一段15秒电影级写实风格的地产纪录片，采用2.35:1宽银幕，24fps，细腻的画面风格，其中旁白的音色参考@视频1
```

```
@图片1的猴子走向奶茶店柜台，镜头跟随在他身后，一位@图片2的比熊服务员正在吧台处擦拭制作工具，猴子向服务员用四川口音点单："幺妹儿，霸王别姬有得没得？" 切镜，特写。服务员放下手里的活，怪异地看了老头一眼后回答："没得，美式要不要得嘛"
```

```
在"猫狗吐槽间"里的一段吐槽对话，要求情感丰沛，符合脱口秀表演：
喵酱（猫主持，舔毛翻眼）："家人们谁懂啊，我身边这位，每天除了摇尾巴、拆沙发，就只会用那种'我超乖求摸摸'的眼神骗人类零食……"
旺仔（狗主持，歪头晃尾巴）："你还好意思说我？你每天睡18个小时，醒了就蹭人类腿要罐头……"
```

### 一镜到底

```
以@图片1为首帧，画面放大至飞机舷窗外，一团团云朵缓缓飘至画面中，其中一朵为彩色糖豆点缀的云朵，始终在画面中居中，然后缓缓变形为@图片2的冰淇淋，镜头推远回到机舱内，坐在窗边的@图片3伸手从窗外拿进冰淇淋，吃了一口，嘴巴上沾满奶油，脸上洋溢出甜蜜的笑容。
```

```
谍战片风格，@图片1作为首帧画面，镜头正面跟拍穿着红风衣的女特工向前走，镜头全景跟随，不断有路人遮挡红衣女子，走到一个拐角处，参考@图片2的拐角建筑，固定镜头红衣女子离开画面，走在拐角处消失，一个戴面具的女孩在拐角处躲着恶狠狠的盯着她，面具女孩形象参考@图片3。全程不要切镜头，一镜到底。
```

### 视频编辑

```
颠覆@视频1里的剧情，男人眼神从温柔瞬间转为冰冷狠厉，在女主毫无防备的瞬间，猛地将女主从桥上往外推……
```

```
视频1中的女主唱换成图片1的男主唱，动作完全模仿原视频，不要出现切镜，乐队演唱音乐。
```

### 音乐卡点

```
@图片1@图片2@图片3@图片4@图片5@图片6@图片7中的图片根据@视频中的画面关键帧的位置和整体节奏进行卡点，画面中的人物更有动感，整体画面风格更梦幻，画面张力强，可根据音乐及画面需求自行改变参考图的景别，及补充画面的光影变化
```

### 时间戳分镜

```
15秒仙侠高燃战斗镜头，金红暖色调，0-3秒：低角度特写主角蓝袍衣摆被热浪吹得猎猎飘动，双手紧握雷纹巨剑，剑刃赤红电光持续爆闪，地面熔岩翻涌冒泡，远处魔兵嘶吼着冲锋逼近，主角低喝"今日，便以这柄剑，镇尔等邪祟！"，伴随剑鸣与熔岩咕嘟声；4-8秒：环绕摇镜快切，主角旋身挥剑，剑刃撕裂空气迸射红色冲击波，前排魔兵被击飞碎裂成灰烬……
```

```
画面（0-5秒）：特写女主撕契约镜头，纸屑飘落，总裁单膝跪地伸手阻拦
台词1（总裁，卑微慌乱）：苏晚！契约还没结束，你不能走！
画面（6-10秒）：女主抬脚避开他的手，将撕碎的契约纸扔在他脸上
台词2（女主，冷漠反杀）：契约？顾总，当初是你说，我连给你提鞋都不配，现在求我？晚了！
音效：华丽又带张力的背景音，契约撕碎的声响
```

### 电商广告

```
图1中的可口可乐饮料,360度高速旋转2圈后,突然停住蓄力分裂成了3个部分进行展示。随后分解后的可口可乐饮料罐的上中下三部分快速向内旋转合成，一罐完整的可口可乐饮料，3D渲染产品展示特效
```

```
这是一个油烟机广告，@图片1作为首帧画面，女人在优雅的做饭，没有烟雾，镜头快速向右边摇动，拍摄@图片2男人满头大汗面红耳赤在做饭，浓烟滚滚，镜头向左边摇动推进拍摄@图片1桌面上的一个油烟机，油烟机参考@图片3，油烟机在疯狂抽烟。
```

### 情绪演绎

```
@图片1的女子走到镜子前，看着镜子里面的自己，姿势参考@图片2，沉思了一会突然开始崩溃大叫，抓镜子的动作崩溃大叫的情绪和表情完全参考@视频1。
```

---

## 超长视频（>15 秒）

API 单次最长 12 秒，平台最长 15 秒。更长视频分段 + 视频延长。

### 分段逻辑

1. **第 1 段**：正常生成（最长 15 秒），用时间戳分镜
2. **第 2 段起**：上段成片作为 @视频1，`将@视频1延长Xs` 接续
3. 每段写清**衔接点**：上段结尾画面 = 下段开头

| 总时长 | 段数 |
|--------|------|
| 16–30 秒 | 2 段 |
| 31–45 秒 | 3 段 |
| 46–60 秒 | 4 段 |
| >60 秒 | 多段 + 剪辑拼接 |

### 示例（30 秒仙侠）

**第 1 段（正常 15 秒）**：
```
15秒仙侠镜头，0-5秒：俯拍云海翻涌中的仙山全景，镜头缓缓下推穿过云层；6-10秒：剑修站在山巅悬崖边，背对镜头，衣袍随风飘动，远处魔气升腾；11-15秒：剑修缓缓转身面向镜头，拔剑出鞘，剑刃金光闪烁，目光坚毅低声道"来了"，定格在剑修持剑面向镜头的画面。
```

**第 2 段（延长 15 秒）**：
```
将@视频1延长15秒。0-5秒：接上段剑修持剑画面，数十只暗影魔兽从远处魔气中飞扑而来，剑修纵身跃起迎敌；6-10秒：空中激战，剑气纵横，魔兽被斩成灰烬粒子消散，镜头环绕快切；11-15秒：剑修落地收剑，身后爆炸的金色粒子缓缓飘散，镜头缓推特写剑修侧脸，音效渐弱。
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "zhanghaonan777",
  "slug": "seedance2-skill",
  "displayName": "seedance2-skill",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771677726972,
    "commit": "https://github.com/openclaw/skills/commit/2e959a9057d1fa42544f62a5a0fc7b3a2683b082"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "seedance2",
  "version": "1.0.0",
  "description": "Jimeng Seedance Video Creative Workbench & API Client",
  "main": "scripts/seedance.py",
  "author": "OpenClaw User",
  "license": "MIT",
  "keywords": [
    "seedance",
    "video",
    "ai",
    "jimeng",
    "volcengine"
  ]
}
```

### scripts/seedance.py

```python
#!/usr/bin/env python3
"""
Seedance 视频生成 CLI（Volcengine Ark API）
用法见本 skill 的 SKILL.md「API 生成」一节。

  python3 seedance.py create --prompt "描述" [options]
  python3 seedance.py create --prompt "描述" --image img.jpg [options]
  python3 seedance.py create --prompt "描述" --image first.jpg --last-frame last.jpg [options]
  python3 seedance.py create --prompt "描述" --ref-images ref1.jpg ref2.jpg [options]
  python3 seedance.py create --prompt "描述" --video motion_ref.mp4 [options]
  python3 seedance.py create --prompt "描述" --audio bgm.mp3 [options]
  python3 seedance.py create --draft-task-id <task_id> [options]
  python3 seedance.py status <task_id>
  python3 seedance.py wait <task_id> [--interval 15] [--download DIR]
  python3 seedance.py list [--status succeeded] [--page 1] [--page-size 10]
  python3 seedance.py delete <task_id>
"""

import argparse
import base64
import json
import mimetypes
import os
import sys
import time
import urllib.request
import urllib.error
from pathlib import Path


BASE_URL = "https://ark.cn-beijing.volces.com/api/v3/contents/generations/tasks"
DEFAULT_MODEL = "doubao-seedance-2-0-260128"


def get_api_key():
    key = os.environ.get("ARK_API_KEY")
    if not key:
        print("Error: ARK_API_KEY environment variable is not set.", file=sys.stderr)
        print("Set it with: export ARK_API_KEY='your-api-key-here'", file=sys.stderr)
        sys.exit(1)
    return key


def api_request(method, url, data=None):
    """Make an API request and return parsed JSON response."""
    api_key = get_api_key()
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    body = json.dumps(data).encode("utf-8") if data else None
    req = urllib.request.Request(url, data=body, headers=headers, method=method)

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            resp_body = resp.read().decode("utf-8")
            if resp_body:
                return json.loads(resp_body)
            return {}
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8", errors="replace")
        try:
            error_json = json.loads(error_body)
            error_msg = error_json.get("error", {}).get("message", error_body)
        except json.JSONDecodeError:
            error_msg = error_body
        print(f"API Error (HTTP {e.code}): {error_msg}", file=sys.stderr)
        sys.exit(1)
    except urllib.error.URLError as e:
        print(f"Network Error: {e.reason}", file=sys.stderr)
        sys.exit(1)


def image_to_data_url(image_path):
    """Convert a local image file to a base64 data URL."""
    p = Path(image_path)
    if not p.exists():
        print(f"Error: Image file not found: {image_path}", file=sys.stderr)
        sys.exit(1)

    ext = p.suffix.lower().lstrip(".")
    mime_map = {
        "jpg": "jpeg", "jpeg": "jpeg", "png": "png",
        "webp": "webp", "bmp": "bmp", "tiff": "tiff",
        "tif": "tiff", "gif": "gif", "heic": "heic", "heif": "heif",
    }
    mime_ext = mime_map.get(ext, ext)

    file_size = p.stat().st_size
    if file_size > 30 * 1024 * 1024:
        print(f"Error: Image file too large ({file_size / 1024 / 1024:.1f} MB). Max 30 MB.", file=sys.stderr)
        sys.exit(1)

    with open(p, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")

    return f"data:image/{mime_ext};base64,{b64}"


def resolve_image(image_input):
    """Resolve image input to a URL or data URL. Accepts URL or local file path."""
    if image_input.startswith(("http://", "https://", "data:")):
        return image_input
    return image_to_data_url(image_input)


def file_to_data_url(file_path, media_type):
    """Convert a local file to a base64 data URL. media_type: 'video' or 'audio'."""
    p = Path(file_path)
    if not p.exists():
        print(f"Error: {media_type.title()} file not found: {file_path}", file=sys.stderr)
        sys.exit(1)

    max_size = {"video": 50, "audio": 15}.get(media_type, 50)
    file_size = p.stat().st_size
    if file_size > max_size * 1024 * 1024:
        print(f"Error: {media_type.title()} file too large ({file_size / 1024 / 1024:.1f} MB). Max {max_size} MB.", file=sys.stderr)
        sys.exit(1)

    mime, _ = mimetypes.guess_type(str(p))
    if not mime:
        ext_map = {
            "mp4": "video/mp4", "mov": "video/quicktime", "webm": "video/webm",
            "mp3": "audio/mpeg", "wav": "audio/wav", "ogg": "audio/ogg",
        }
        mime = ext_map.get(p.suffix.lower().lstrip("."), f"{media_type}/octet-stream")

    with open(p, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")

    return f"data:{mime};base64,{b64}"


def resolve_media(media_input, media_type):
    """Resolve media input (video/audio) to URL or data URL."""
    if media_input.startswith(("http://", "https://", "data:")):
        return media_input
    return file_to_data_url(media_input, media_type)


def cmd_create(args):
    """Create a video generation task."""
    content = []

    if args.draft_task_id:
        content.append({
            "type": "draft_task",
            "draft_task": {"id": args.draft_task_id}
        })
    else:
        if args.prompt:
            content.append({"type": "text", "text": args.prompt})

        if args.ref_images:
            for img in args.ref_images:
                content.append({
                    "type": "image_url",
                    "image_url": {"url": resolve_image(img)},
                    "role": "reference_image"
                })
        elif args.image:
            content.append({
                "type": "image_url",
                "image_url": {"url": resolve_image(args.image)},
                "role": "first_frame"
            })
            if args.last_frame:
                content.append({
                    "type": "image_url",
                    "image_url": {"url": resolve_image(args.last_frame)},
                    "role": "last_frame"
                })

        if args.video:
            for v in args.video:
                content.append({
                    "type": "video_url",
                    "video_url": {"url": resolve_media(v, "video")}
                })

        if args.audio:
            for a in args.audio:
                content.append({
                    "type": "audio_url",
                    "audio_url": {"url": resolve_media(a, "audio")}
                })

    if not content:
        print("Error: Must provide --prompt, --image, --video, --audio, or --draft-task-id.", file=sys.stderr)
        sys.exit(1)

    body = {
        "model": args.model,
        "content": content,
    }

    if args.ratio:
        body["ratio"] = args.ratio
    if args.duration is not None:
        body["duration"] = args.duration
    if args.resolution:
        body["resolution"] = args.resolution
    if args.seed is not None:
        body["seed"] = args.seed
    if args.camera_fixed is not None:
        body["camera_fixed"] = args.camera_fixed
    if args.watermark is not None:
        body["watermark"] = args.watermark
    if args.generate_audio is not None:
        body["generate_audio"] = args.generate_audio
    if args.draft is not None:
        body["draft"] = args.draft
    if args.return_last_frame is not None:
        body["return_last_frame"] = args.return_last_frame
    if args.service_tier:
        body["service_tier"] = args.service_tier
    if getattr(args, 'frames', None) is not None:
        body["frames"] = args.frames
    if getattr(args, 'execution_expires_after', None) is not None:
        body["execution_expires_after"] = args.execution_expires_after
    if getattr(args, 'callback_url', None):
        body["callback_url"] = args.callback_url

    result = api_request("POST", BASE_URL, body)
    task_id = result.get("id", "")

    print(json.dumps({"task_id": task_id, "status": "created", "response": result}, indent=2))

    if args.wait:
        return cmd_wait_logic(task_id, args.interval or 15, args.download)

    return task_id


def cmd_status(args):
    """Query task status."""
    url = f"{BASE_URL}/{args.task_id}"
    result = api_request("GET", url)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return result


def cmd_wait_logic(task_id, interval=15, download_dir=None):
    """Wait for task completion, optionally download result."""
    url = f"{BASE_URL}/{task_id}"
    print(f"Waiting for task {task_id} to complete (polling every {interval}s)...")

    while True:
        result = api_request("GET", url)
        status = result.get("status", "unknown")

        if status == "succeeded":
            video_url = result.get("content", {}).get("video_url", "")
            last_frame_url = result.get("content", {}).get("last_frame_url")
            duration = result.get("duration", "?")
            resolution = result.get("resolution", "?")
            ratio = result.get("ratio", "?")

            print(f"\nVideo generation succeeded!")
            print(f"  Duration: {duration}s | Resolution: {resolution} | Ratio: {ratio}")
            print(f"  Video URL: {video_url}")
            if last_frame_url:
                print(f"  Last Frame URL: {last_frame_url}")

            if download_dir and video_url:
                download_path = Path(download_dir).expanduser()
                download_path.mkdir(parents=True, exist_ok=True)
                filename = f"seedance_{task_id}_{int(time.time())}.mp4"
                filepath = download_path / filename

                print(f"\nDownloading video to {filepath}...")
                try:
                    urllib.request.urlretrieve(video_url, str(filepath))
                    print(f"Saved to: {filepath}")

                    if sys.platform == "darwin":
                        os.system(f'open "{filepath}"')
                except Exception as e:
                    print(f"Download failed: {e}", file=sys.stderr)

            print(json.dumps(result, indent=2, ensure_ascii=False))
            return result

        elif status == "failed":
            error = result.get("error", {})
            print(f"\nVideo generation failed!")
            print(f"  Error: {error.get('code', 'unknown')} - {error.get('message', 'Unknown error')}")
            print(json.dumps(result, indent=2, ensure_ascii=False))
            sys.exit(1)

        elif status == "expired":
            print(f"\nVideo generation task expired.")
            print(json.dumps(result, indent=2, ensure_ascii=False))
            sys.exit(1)

        else:
            print(f"  Status: {status}...", flush=True)
            time.sleep(interval)


def cmd_wait(args):
    """Wait for task completion."""
    return cmd_wait_logic(args.task_id, args.interval, args.download)


def cmd_list(args):
    """List video generation tasks."""
    params = []
    if args.page:
        params.append(f"page_num={args.page}")
    if args.page_size:
        params.append(f"page_size={args.page_size}")
    if args.status:
        params.append(f"filter.status={args.status}")

    url = BASE_URL
    if params:
        url += "?" + "&".join(params)

    result = api_request("GET", url)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return result


def cmd_delete(args):
    """Cancel or delete a task."""
    url = f"{BASE_URL}/{args.task_id}"
    api_request("DELETE", url)
    print(f"Task {args.task_id} cancelled/deleted successfully.")


def parse_bool(v):
    if isinstance(v, bool):
        return v
    if v.lower() in ("true", "1", "yes"):
        return True
    if v.lower() in ("false", "0", "no"):
        return False
    raise argparse.ArgumentTypeError(f"Boolean expected, got '{v}'")


def main():
    parser = argparse.ArgumentParser(description="Seedance Video Generation CLI (Volcengine Ark)")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    p_create = subparsers.add_parser("create", help="Create a video generation task")
    p_create.add_argument("--prompt", "-p", help="Text prompt describing the video")
    p_create.add_argument("--image", "-i", help="First frame image (URL or local file path)")
    p_create.add_argument("--last-frame", help="Last frame image (URL or local file path)")
    p_create.add_argument("--ref-images", nargs="+", help="Reference images (1-9 URLs or paths)")
    p_create.add_argument("--video", nargs="+", help="Reference videos (URL or local file, max 3, Seedance 2.0)")
    p_create.add_argument("--audio", nargs="+", help="Reference audio (URL or local file, max 3, Seedance 2.0)")
    p_create.add_argument("--draft-task-id", help="Draft task ID to generate final video from")
    p_create.add_argument("--model", "-m", default=DEFAULT_MODEL, help=f"Model ID (default: {DEFAULT_MODEL})")
    p_create.add_argument("--ratio", choices=["16:9", "4:3", "1:1", "3:4", "9:16", "21:9", "adaptive"], help="Aspect ratio")
    p_create.add_argument("--duration", "-d", type=int, help="Duration in seconds (4-15, or -1 for auto)")
    p_create.add_argument("--resolution", "-r", choices=["480p", "720p", "1080p"], help="Resolution")
    p_create.add_argument("--seed", type=int, help="Random seed (-1 for random)")
    p_create.add_argument("--camera-fixed", type=parse_bool, help="Fix camera position (true/false)")
    p_create.add_argument("--watermark", type=parse_bool, help="Add watermark (true/false)")
    p_create.add_argument("--generate-audio", type=parse_bool, help="Generate audio (true/false)")
    p_create.add_argument("--draft", type=parse_bool, help="Draft/preview mode (true/false, 1.5 Pro)")
    p_create.add_argument("--return-last-frame", type=parse_bool, help="Return last frame URL (true/false)")
    p_create.add_argument("--service-tier", choices=["default", "flex"], help="Service tier (flex = offline, 50%% cheaper)")
    p_create.add_argument("--frames", type=int, help="Exact frame count (25+4n, range 29-289, 1.0 models only)")
    p_create.add_argument("--execution-expires-after", type=int, help="Task timeout in seconds (3600-259200)")
    p_create.add_argument("--callback-url", help="Webhook URL for task status notifications")
    p_create.add_argument("--wait", "-w", action="store_true", help="Wait for completion after creating")
    p_create.add_argument("--interval", type=int, default=15, help="Poll interval in seconds (default: 15)")
    p_create.add_argument("--download", help="Download directory (e.g. ~/Desktop)")

    p_status = subparsers.add_parser("status", help="Query task status")
    p_status.add_argument("task_id", help="Task ID to query")

    p_wait = subparsers.add_parser("wait", help="Wait for task completion")
    p_wait.add_argument("task_id", help="Task ID to wait for")
    p_wait.add_argument("--interval", type=int, default=15, help="Poll interval in seconds (default: 15)")
    p_wait.add_argument("--download", help="Download directory (e.g. ~/Desktop)")

    p_list = subparsers.add_parser("list", help="List video generation tasks")
    p_list.add_argument("--status", choices=["queued", "running", "cancelled", "succeeded", "failed", "expired"])
    p_list.add_argument("--page", type=int, default=1)
    p_list.add_argument("--page-size", type=int, default=10)

    p_delete = subparsers.add_parser("delete", help="Cancel or delete a task")
    p_delete.add_argument("task_id", help="Task ID to cancel/delete")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    commands = {
        "create": cmd_create,
        "status": cmd_status,
        "wait": cmd_wait,
        "list": cmd_list,
        "delete": cmd_delete,
    }
    commands[args.command](args)


if __name__ == "__main__":
    main()
```

