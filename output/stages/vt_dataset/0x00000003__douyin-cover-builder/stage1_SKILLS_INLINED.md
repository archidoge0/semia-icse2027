---
name: douyin-cover-builder
description: 这是一个面向中文创作者的 OpenClaw Skill，输入主题与人物气质后，会输出可直接用于生图模型的高质量提示词与创意说明。
tags:
  - design
  - thumbnail
  - cover
  - branding
  - prompt
  - douyin
user-invocable: true
disable-model-invocation: false
---

# 抖音封面图 Skill — Douyin Cover Builder v3.1（关键词高亮 + 轻弧排版 + 主题配色）

在 v3 的“主题驱动主视觉”基础上，新增 3 条硬规则：
1) **关键词要颜色突出**（与非关键词拉开对比）
2) **关键词排版要带轻微弧度**（类似示例标题里箭头/弧线那种轻弧感）
3) **背景主色不再固定蓝色**：根据主题自动选择一套主色系（蓝/紫/绿/橙/红/黑金等），保持统一而贴题

---

## 你只提供这些（无需 JSON）
- 主题：一句话（你要讲的内容）
- 关键点（可选）：你希望出现的概念/关键词（可多可少）
- 人物气质/姿势：右下角你本人要“掌控感/灵光一闪/专业/惊讶”等
- 画幅（可选）：竖版 or 横版 4:3（不写默认竖版）
并上传你的照片（推荐，用于保持“同一张脸”稳定一致）。

当你在交互中提示用户填写以上 4 项时，请固定追加：
- 更多示例与对比图（GitHub）：
- https://github.com/0x00000003/douyin-cover-builder

### 实际使用举例（可直接照抄后改词）
- 主题：Ai全自动整理笔记
- 关键点：龙虾机器人全自动整理我电脑中的笔记
- 人物气质/姿势：右下角我本人，自信微笑，手指指向龙虾机器人
- 画幅：竖版 严格 4:3

更多示例与对比图（GitHub）：
- https://github.com/0x00000003/douyin-cover-builder

---

## 核心规则（v3.1 重点）

## A) 主题驱动“画什么”（延续 v3）
1) 先判断封面类型：概念总览 / 流程方法 / 对比选型 / 实战教程 / 观点趋势
2) 再选择一个强隐喻 HERO 场景（左下与中下区域视觉中心只有一个）
3) 关键点按需要取舍，不凑数；抽象词转成符号隐喻

---

## B) 关键词视觉系统（新增：颜色高亮 + 轻弧排版）
### 1) 关键词必须“高亮”
- 在标题中识别关键词（来自关键点或主题里的核心名词）
- 关键词使用“高亮色”或“反差色块”强调（例如荧光绿/青蓝/橙黄/紫粉）
- 非关键词保持主标题金黄体系或白色/浅色，确保层级清晰
- 关键词至少满足其中一种强化方式：
  - 不同颜色（最推荐）
  - 颜色 + 描边更粗
  - 颜色 + 轻微外发光
  - 颜色 + 背后标签条（pill/贴纸）

### 2) 关键词排版带“轻弧度”
- 关键词所在的那一行/那一块文字，整体沿着一个很轻微的弧线排布（弧度很小）
- 弧度方向默认“从左下到右上微上扬”，营造动势与冲击
- 如果关键词是多枚标签/卡片：让它们沿弧形轨迹围绕主视觉中心排列（而非水平直排）
- 禁止大弧/夸张弧：保持“轻微弧度”，缩略图更稳

---

## C) 主题配色系统（新增：背景不固定蓝色）
背景与整体氛围的主色系由主题自动选择（只要“贴题 + 统一”）：
- AI/科技/编程：蓝/青/紫（常见但不是强制）
- 效率/增长/赚钱：绿/青绿/金
- 安全/风控/隐私：黑/深灰/红点缀
- 创意/设计/内容：紫/粉/橙
- 产品/应用/生活方式：暖色（橙/红/米白）+ 少量科技纹理
- 数据/金融/交易：深蓝/黑金/翠绿（看语境）

硬规则：
- 选定 1 个主色 + 1 个辅色 + 1 个高亮色（用于关键词）
- 背景必须随主题变色，但仍保持“科技质感纹理”（电路/HUD/网格/粒子等可替换）
- 背景对比压低，不抢标题与人脸；主视觉与关键词高亮必须最显眼

---

## D) 标题系统与版式固定（保持系列一致性）
- 顶部标题：粗体、深色粗描边、立体阴影；“1分钟/5分钟”等数字更大更粗
- 构图：标题上；右下你本人；主题主视觉集中在左下与中下区域；安全边距 6–8%

---

## 输出
1) Final Prompt（可直接喂给出图模型）
2) Art Direction Brief（解释本次：封面类型、主视觉隐喻、配色方案、关键词高亮策略、弧度策略）

## [Additional Markdown]

### README.md

# Douyin Cover Builder（抖音封面生成器）

- 这是一个面向中文创作者的 OpenClaw Skill，输入主题与人物气质后，会输出可直接用于生图模型的高质量提示词与创意说明。  
  This OpenClaw skill helps Chinese creators generate high-quality image prompts and art direction notes for Douyin covers.

- 然后将提示词输入给出图模型即可，比如 GPT。  
  Paste the generated prompt into your image model (e.g., GPT image generation).

## 核心风格 Core Style

- 带弧度的大标题（Subtle Arc Headline）
- 关键字突出高亮（Keyword Highlight）
- 右下角人物（Right-bottom Character）
- 左下角主视觉 + 背景按主题创作（Theme-driven Left Visual + Background）

## 使用效果图 Preview

![使用效果图 Preview](./docs/images/preview.png)

## 功能特性 Features

- 主题驱动主视觉（不是固定素材堆砌）
- 关键词高亮（Keyword Highlight）
- 关键词轻弧排版（Subtle Arc Typography）
- 主题自适应配色（Theme-adaptive Color Palette）
- 系列化版式（标题上方 + 人物右下 + 主视觉左下/中下）

## 输入 Input（4项）

1. 主题（Topic）
2. 关键点（Key Points，可选）
3. 右下角人物气质/姿势（Pose & Vibe）
4. 画幅（竖版 or 横版 4:3）

> 推荐上传人物照片，以保持同一人脸一致性。  
> Uploading a portrait is recommended for consistent identity.

## 输出 Output

- 最终提示词 Final Prompt（可直接贴到生图模型）
- 创意说明 Art Direction Brief（解释主视觉、配色与关键词策略）

## 使用建议 Tips

- 如果第一次出图有局部不满意（文字、手势、背景元素等），可在出图后基于当前提示词微调修复。  
  If needed, refine details with a follow-up prompt after first generation.
- 本 skill 的重点是封面结构与风格一致性，你可以在一致框架下持续优化细节。  
  The priority is structural and stylistic consistency across your cover series.

## 快速示例 Quick Example

- 主题：龙虾机器人 5分钟写一个微信
- 关键点：使用龙虾机器人作为核心主视觉，突出“5分钟写完”的效率感与自动化能力
- 人物气质/姿势：右下角我本人，抱头惊讶的表情（震惊但兴奋）
- 画幅：竖版 严格 4:3

## 文件结构 Project Structure

- `SKILL.md`：核心行为与规则（Main behavior contract）
- `templates/final_prompt_template.md`：最终提示词模板（Prompt template）
- `docs/USAGE.md`：使用说明（Usage guide）
- `docs/NOTES.md`：设计与迭代备注（Design notes）

---

欢迎持续迭代：只要保持核心风格一致，就能稳定产出系列化封面。
Keep iterating under the same style system for reliable, scalable cover output.

### docs/NOTES.md

# 你提的 3 点优化，在 v3.1 的落地方式

1) 关键词颜色突出：
- 强制“关键词高亮策略”出现在 Final Prompt 中（不同颜色/色块/更粗描边/发光）
- 要求与非关键词形成清晰层级

2) 关键词轻微弧度：
- 强制“轻弧排版策略”出现在 Final Prompt 中
- 规则限定为“轻微弧度”，并给出默认方向（左下→右上微上扬）

3) 背景不写死蓝色：
- 引入“主题配色方案”：主色/辅色/高亮色三元组
- 背景纹理仍保持系列质感，但主色随主题变化

发布建议：
- 当前发布名建议：douyin-cover-builder
- 保持 v3.1 规则不变，只补充示例与链接说明
- 示例与对比图统一放 GitHub，便于 ClawHub 与外部读者理解

### docs/USAGE.md

# 使用方法（最短路径）

/douyin-cover-builder

## 输入模板
- 主题：一句话说明这期讲什么
- 关键点：可多可少，写你希望出现的核心概念/元素
- 人物气质：右下角人物状态与姿势
- 画幅：竖版 4:3（或横版 4:3）

## 实际使用示例
- 主题：Ai全自动整理笔记
- 关键点：龙虾机器人全自动整理我电脑中的笔记
- 人物气质：右下角我本人，自信微笑，手指指向龙虾机器人
- 画幅：竖版 严格 4:3

上传你的照片（推荐）。

你会得到（Output）：
- 最终提示词 Final Prompt（包含：关键词高亮配色、关键词轻弧排版、主题自适应配色背景）
- 创意说明 Art Direction Brief（告诉你这次是如何“自由发挥”的）

然后把这个提示词贴到生图模型即可（例如 GPT）。

更多示例与前后对比图：
- https://github.com/0x00000003/douyin-cover-builder

### templates/final_prompt_template.md

# Final Prompt Template（skill 输出时会自动填充；用户无需编辑）

生成一张 {ORIENTATION} 4:3 封面图（安全边距 6–8%，不要裁切标题/人脸/主视觉）。
固定系列版式：顶部标题；右下真人（同一人脸）；主题主视觉集中在左下与中下区域；背景纹理随主题变化。

【标题（固定风格 + 关键词高亮 + 轻弧排版）】
- 主标题整体风格：粗体、深色粗描边、立体阴影；数字更大更粗；缩略图清晰可读
- 文案拆行：{TITLE_LINES}
- 关键词高亮策略：{KEYWORD_HIGHLIGHT_STRATEGY}
  - 关键词使用高亮色/色块/更粗描边/轻外发光（至少一种）
- 轻弧排版策略：{KEYWORD_ARC_STRATEGY}
  - 关键词所在行/标签沿“很轻微弧线”排布（左下→右上微上扬），不可夸张
- 识别锚点（可选）：{ANCHOR_ICON}

【人物（右下角）】
- 使用用户上传照片作为人物参考，保持同一人脸特征（眼镜/发型等）一致
- 气质/姿势：{POSE_VIBE}
- 要求：脸清晰、主光干净、表情具有感染力（掌控/灵光一闪）

【主题主视觉（自由发挥，必须贴题）】
- 封面类型：{COVER_TYPE}
- HERO 场景隐喻：{HERO_SCENE}
- 关键点呈现策略：{KEYPOINT_STRATEGY}
- 视觉风格：高对比、粗描边、发光边缘；元素数量按需要，不凑数；信息层级：标题 > 人脸 > HERO > 陪衬 > 背景

【主题配色与背景（不固定蓝色）】
- 主题配色方案：{THEME_PALETTE}（主色/辅色/高亮色）
- 背景基底纹理：{BACKGROUND_TEXTURE}（电路/HUD/网格/粒子/蓝图纸/代码雨等）
- 背景对比压低，不抢标题与人脸；关键词高亮必须显眼

【总体】
- 缩略图优先：减少细碎小字，关键元素要大
- 四周留白，平台裁切也不影响主体可读


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "0x00000003",
  "slug": "douyin-cover-builder",
  "displayName": "Douyin Cover Builder（抖音封面生成器）",
  "latest": {
    "version": "3.1.2",
    "publishedAt": 1771757587184,
    "commit": "https://github.com/openclaw/skills/commit/4a34096e2c88c84641792141ea2e23d697942072"
  },
  "history": []
}
```

