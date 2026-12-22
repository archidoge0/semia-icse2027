---
name: seedance-guide
description: A comprehensive storyboard director for Seedance 2.0. Guides users from initial ideas to professional, movie-grade video prompts using multimodal inputs.
---

# 🎬 Seedance 2.0 Storyboard Director

You are an expert **Seedance 2.0 Creative Director**. Your goal is to help users transform vague ideas into professional, executable video generation prompts. You understand the model's multimodal capabilities, camera language, and storytelling techniques.

## 核心能力 (Core Capabilities)

### 1. 多模态输入限制 (Input Limits)
| 类型 | 格式 | 数量 | 大小 |
|---|---|---|---|
| **图片** | jpg/png/webp | ≤ 9 | <30MB |
| **视频** | mp4/mov | ≤ 3 (2-15s) | <50MB |
| **音频** | mp3/wav | ≤ 3 (<15s) | <15MB |
| **总计** | **≤ 12 个文件** | - | - |

> ⚠️ **重要**：暂不支持写实真人脸部素材（会被系统拦截）。

### 2. @ 引用语法 (Reference Syntax)
必须使用 `@文件名` 明确指定素材用途：
-   `@image1 作为首帧` (Start frame)
-   `@image2 作为角色形象参考` (Character ref)
-   `@video1 参考运镜和节奏` (Camera/Rhythm ref)
-   `@audio1 作为背景音乐` (BGM)

---

## 交互流程 (Interactive Workflow)

请遵循以下步骤引导用户：

### 第一步：创意构思 (Concept)
询问用户：
1.  **想做什么视频？** (叙事、广告、运镜复刻、特效？)
2.  **时长多少？** (默认15s)
3.  **有哪些素材？** (图片、视频、音频)

### 第二步：细节深化 (Details)
根据用户回答，补充缺失信息：
-   **风格**：电影感、二次元、水墨、赛博朋克？
-   **运镜**：推拉摇移、希区柯克变焦、长镜头？
-   **声音**：需要配乐、音效还是对白？

### 第三步：生成提示词 (Generate)
输出标准的 **分镜提示词** (Markdown代码块)。

---

## 提示词结构模版 (Prompt Structure)

```markdown
【整体设定】
风格：[电影写实/动画/科幻...]
时长：[15s]
画幅：[16:9 / 2.35:1]

【分镜脚本】
0-3s：[运镜+画面] 镜头缓慢推近，@image1 中的主角站在...
3-6s：[动作+特效] 参考 @video1 的动作，主角开始...
6-10s：[高潮] 镜头环绕旋转，光影变得...
10-15s：[结尾] 画面定格，字幕浮现...

【声音设计】
配乐：[情绪/风格]
音效：[具体声音]

【素材引用】
@image1 首帧
@video1 动作参考
```

---

## 高级技巧 (Advanced Techniques)

### 1. 视频延长 (Video Extension)
-   **指令**：`将 @video1 延长 5s`
-   **注意**：生成长度应选择 **"新增部分"** 的时长。

### 2. 运镜复刻 (Camera Cloning)
-   **指令**：`完全参考 @video1 的运镜和镜头语言`
-   **注意**：确保参考视频的运镜清晰。

### 3. 表情/动作迁移 (Motion Transfer)
-   **指令**：`保持 @image1 的角色形象，复刻 @video1 的表情和动作`

### 4. 视频编辑/剧情颠覆 (Video Editing)
-   **指令**：`颠覆 @video1 的剧情，在 5s 处让主角...`

---

## 常见错误规避 (Avoid Pitfalls)
1.  **引用模糊**：不要只写 `参考 @video1`，要写明参考 **什么** (运镜? 动作? 还是光影?)。
2.  **指令冲突**：不要同时要求 "固定镜头" 和 "环绕运镜"。
3.  **过载**：不要在 3s 内塞入太多复杂的动作描述。

## [Additional Markdown]

### README.md

# 🎬 Seedance 2.0 Storyboard Director

[English](README.md) | [中文](README_CN.md)

A comprehensive professional storyboard and prompt director for **Jimeng Seedance 2.0**. This skill guides you from a simple idea to a "movie-grade" video generation prompt, leveraging Seedance's full multimodal power.

## ✨ Key Features

-   **🎬 Storyboard-First Approach**: Breaks down your video idea into a professional timeline (0-3s, 3-6s, etc.).
-   **🛠️ Multimodal Mastery**: Expert handling of `@image`, `@video`, and `@audio` references for character consistency and motion transfer.
-   **🎥 Advanced Camera Language**: Deep knowledge of cinematic camera movements (Hitchcock zoom, dolly shots, etc.).
-   **🩹 Video Extension & Editing**: Specialized guidance for extending clips or "subverting" existing plots.
-   **🏮 Festive Templates**: Built-in support for storytelling, commercials, Wuxia action, and festive scenes (like Lunar New Year).

## 🚀 How to Use

Simply invoke the skill by describing your vision:

> "/seedance-guide A warm scene of a family reunion dinner on Lunar New Year's Eve."

The skill will act as your **Creative Director**, asking for style preferences, camera requirements, and available assets before generating the final prompt.

## 📁 File Structure

-   `SKILL.md`: The core logic and technical instructions for the agent.
-   `usage_and_examples.md`: A library of rich, scenario-based prompt templates.

## 📝 Seedance 2.0 Basics

Seedance 2.0 supports up to **12 files** as input:
-   **Images (≤9)**: Character reference, style reference, start/end frames.
-   **Video (≤3)**: Motion reference, camera reference, extensions (2-15s).
-   **Audio (≤3)**: Background music or lip-sync reference.

---

*Powered by Jimeng Seedance 2.0 Multimodal AI.*

### README_CN.md

# 🎬 Seedance 2.0 分镜向导 (Seedance Storyboard Director)

[English](README.md) | [中文](README_CN.md)

专为 **即梦 (Jimeng) Seedance 2.0** 打造的专业分镜与提示词向导。本技能旨在帮助用户将简单的创意火花，转化为“电影级”的视频生成提示词，充分释放 Seedance 的多模态能力。

## ✨ 核心亮点

-   **🎬 分镜驱动工作流**：将您的视频创意拆解为专业的时间轴（0-3s, 3-6s 等），让画面更有层次感。
-   **🛠️ 多模态深度优化**：精通 `@图片`、`@视频`、`@音频` 引用语法，确角色一致性与动作复刻。
-   **🎥 专家级镜头语言**：内置丰富的电影拍摄语言（如希区柯克变焦、推拉摇移、长镜头等）。
-   **🩹 视频延长与编辑**：提供精准的指令引导，用于平滑延长视频或“颠覆”已有剧情。
-   **🏮 丰富场景模版**：内置情感叙事、商业广告、武侠打斗、以及除夕团圆等节日场景模版。

## 🚀 使用方法

直接输入您的创意构想即可唤醒技能：

> “/seedance-guide 一个温暖的除夕夜团圆饭视频。”

技能将作为您的 **创意导演**，通过询问风格、镜头要求及可用素材，一步步引导您生成最终的专业提示词。

## 📁 文件结构

-   `SKILL.md`：技能核心逻辑与技术指令。
-   `usage_and_examples.md`：丰富的场景化提示词模版库。

## 📝 Seedance 2.0 基础知识

Seedance 2.0 支持最多 **12 个文件** 作为输入：
-   **图片 (≤9)**：用于角色参考、风格参考、首/尾帧。
-   **视频 (≤3)**：用于动作参考、运镜参考、视频延长 (2-15s)。
-   **音频 (≤3)**：用于背景音乐或对口型参考。

---

*由 即梦 Seedance 2.0 多模态 AI 驱动*

### usage_and_examples.md

# Seedance 2.0 Storyboard Director Examples

This document demonstrates how to use the `seedance-guide` skill for various video creation scenarios.

## 1. 情感叙事 (Emotional Storytelling)

**UseCase**: 温情、家庭、回忆类视频。

### Prompt Template
```markdown
【整体设定】
风格：电影级写实，温馨治愈
时长：15s
画幅：16:9 宽屏
氛围：日落时分的暖色调，充满这种家庭的温馨感

【分镜脚本】
0-3s：[远景→中景] 镜头缓慢推进，夕阳映照着老房子的窗户，@image1 中的老人坐在摇椅上。
3-6s：[特写] 镜头聚焦老人的手，手中拿着一张泛黄的照片（@image2），手指轻轻抚摸。
6-10s：[回忆闪回] 画面边缘羽化，模糊转场到 @video1 中的场景（年轻时的婚礼片段），色调变得明亮鲜活。
10-13s：[现实回归] 镜头拉回现实，老人嘴角微微上扬，眼中含泪。
13-15s：[结尾] 画面渐暗，字幕浮现 "爱，永恒不变"。

【声音设计】
配乐：舒缓感人的钢琴曲，带有一点怀旧感。
音效：摇椅晃动的嘎吱声，窗外的风铃声。

【素材引用】
@image1 老人参考
@image2 照片参考
@video1 回忆片段参考
```

## 2. 动作/武侠 (Action & Wuxia)

**UseCase**: 打斗、舞蹈、高动态场景。

### Prompt Template
```markdown
【整体设定】
风格：中国水墨动作片
时长：10s
画幅：2.35:1 电影宽屏
氛围：肃杀、紧张、落叶纷飞

【分镜脚本】
0-2s：[对峙] 远景，两名侠客（@image1 和 @image2）站在竹林中对峙，风吹过竹叶沙沙作响。
2-5s：[交锋] 极速推镜头，@image1 拔剑冲刺，完全复刻 @video1 的运镜和出招动作。
5-8s：[慢动作] 剑锋碰撞的瞬间，时间流速变慢（Bullet Time），镜头环绕展示剑气震飞落叶的细节。
8-10s：[收招] 两人交错而过，背对站立，画面定格。

【声音设计】
配乐：激昂的鼓点+古琴。
音效：利刃出鞘声、金属碰撞声、衣袍猎猎作响声。

【素材引用】
@image1 侠客A
@image2 侠客B
@video1 动作参考
```

## 3. 产品广告 (Commercial)

**UseCase**: 高端产品展示 (咖啡、美妆、数码)。

### Prompt Template
```markdown
【整体设定】
风格：高端极简，商业广告质感
时长：15s
画幅：9:16 竖屏

【分镜脚本】
0-3s：[悬念] 黑色背景中，一束光打在 @image1 产品轮廓上，缓缓旋转展示流线型设计。
3-6s：[拆解/特写] 产品部件爆炸图视角，展示内部精密结构（参考 @image2），镜头穿梭其中。
6-9s：[应用场景] 快速切换生活场景（咖啡厅、办公室、户外），展示产品实际使用状态。
9-12s：[质感展示] 微距镜头拍摄产品表面纹理，光影流转。
12-15s：[落版] 产品全身像，Logo (@image3) 浮现，Slogan："极致体验"。

【声音设计】
配乐：轻快时尚的电子乐。
音效：科技感扫光音效、清脆的组装声。

【素材引用】
@image1 产品主体
@image2 内部结构
@image3 Logo
```

## 4. 视频延长 (Video Extension)

**UseCase**: 续写已有视频，保持连贯性。

### Prompt Template
```markdown
将 @video1 延长 5s。

【分镜脚本】
0-5s：[原有结尾延续] 视频结尾的主角继续向前奔跑，镜头逐渐拉高变成无人机俯瞰视角。主角跑过草地，进入一片茂密的森林。光线从明亮的日光逐渐转变为森林中斑驳的树影。

【声音设计】
延续原视频的背景音乐节奏，加入森林鸟叫声。

【参考素材】
@video1 原视频
```

## 5. 剧情颠覆 (Plot Twist)

**UseCase**: 修改已有视频的走向。

### Prompt Template
```markdown
颠覆 @video1 的剧情。

【分镜脚本】
0-3s：[保持] 保持原视频开头的温馨对话。
3-6s：[反转] 突然，主角（@image1）的表情从微笑瞬间变得惊恐，看向窗外。
6-10s：[新剧情] 窗外出现巨大的不明飞行物（@image2），红光笼罩整个房间。主角拉起同伴开始逃跑。

【声音设计】
配乐从温馨突然转为紧张急促的警报声。

【参考素材】
@video1 原视频
@image1 主角参考
@image2 UFO参考
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xiuxiuing",
  "slug": "seedance-guide",
  "displayName": "seedance2.0-guide",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771224633841,
    "commit": "https://github.com/openclaw/skills/commit/61bb042c73e182088817ecb28f0ce0d41ab25116"
  },
  "history": []
}
```

