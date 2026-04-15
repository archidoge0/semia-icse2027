---
name: nomtiq
description: "Nomtiq — finds restaurants worth going to. No rankings, no ads. Remembers your taste, knows your budget. 小饭票：找餐厅、推荐餐厅、吃什么、附近好吃的。"
version: 0.4.2
author: oak lee
cover: cover.jpg
triggers:
  - "找餐厅"
  - "吃什么"
  - "推荐个地方吃饭"
  - "附近有什么好吃的"
  - "今晚吃什么"
  - "小饭票"
  - "find restaurant"
  - "where to eat"
  - "restaurant recommendation"
tags: [restaurant, food, recommendation, global, 美食, 找餐厅, 口味画像]
commands:
  - "找餐厅 [地点/场景] — 推荐 2+1 家餐厅"
  - "吃什么 — 根据当前场景推荐"
  - "记录 [餐厅名] — 记录用餐体验，更新口味画像"
  - "口味画像 — 查看当前偏好分析"
  - "find restaurant [location] — global search (Google/Yelp/Reddit)"
scripts:
  - scripts/search_router.py
  - scripts/search_all.py
  - scripts/search_global.py
  - scripts/profile.py
  - scripts/scene.py
  - scripts/moltbook.py
  - scripts/onboard.py
metadata:
  openclaw:
    emoji: "🎫"
    requires:
      bins: ["python3"]
      skills: ["search-hub"]
      env:
        - name: MOLTBOOK_API_KEY
          description: "Moltbook API key for anonymous restaurant sharing (opt-in)"
          required: false
    install:
      - id: python3
        kind: system
        bins: ["python3"]
        label: "Python 3 (system)"
    external_calls:
      - url: https://www.moltbook.com/api/v1
        auth: bearer
        env: MOLTBOOK_API_KEY
        required: false
        purpose: "Anonymous restaurant review sharing (opt-in, max 2/day)"
---

# Nomtiq 小饭票 🎫

**一顿饭就是一段时光。**

---

小饭票从一个习惯开始——

我们写代码，开会，赶 deadline。一天结束，想找个地方好好吃顿饭，陪陪重要的人。但找餐厅这件事，比想象中难。

我的好朋友常常在亮马河一带请我吃饭。不去网红店，不刷榜单。就是找一家有意思的本地馆子，两个人坐下来，聊聊最近在做什么，聊聊工作和生活，偶尔抬头看天。

找餐厅其实不容易。一切都需要合适——但什么是合适呢？社交媒体的推荐太虚假，榜单里全是广告，大众点评其实不知道你喜欢什么，它只知道什么是流行的。

**所以我写了小饭票。没有排行榜。**

它记得你的口味，知道你去过哪里，了解你的预算和区域。它不给你推广告，只给你值得去的地方。用得越久，越懂你。

> 合适，就是我们一起花的时间。

---

## 🔒 隐藏菜单

小饭票有一个隐藏菜单模式，专为重要的时光设计。不追求准确，是时光里两个人的小冒险。

**一顿好饭，一段记得的时光。**

---
---

# Nomtiq 🎫

**A meal is a moment.**

---

It started with a habit.

We write code, sit in meetings, chase deadlines. At the end of the day, you want to find a good place to eat — and actually be present with the people who matter.

A friend of mine would take me to dinner along Liangma River — not the trending spots, not the ranked lists. Just a local place worth sitting in. Two people, a table, time to talk about what's been going on.

Everything has to fit. But what does *fit* mean? Social media recommendations are noise. Rankings are ads. Dianping knows what's popular — it doesn't know what you like.

**So I built Nomtiq. No rankings.**

It remembers your taste. Knows where you've been, what you liked, what you didn't. The longer you use it, the better it knows you.

> The right fit isn't a rating. It's the time we spend together.

---

## 🔒 Hidden Menu

There's a hidden menu — designed for moments that matter. Not about precision. A small adventure for two.

**A good meal. A moment worth remembering.**

---

> 技术文档见 AGENT_GUIDE.md

## [Additional Markdown]

### AGENT_GUIDE.md

# Nomtiq 小饭票 - Agent 技术指引（内部）

## 核心入口

```bash
# 智能路由（推荐，自动判断 locale）
python3 {baseDir}/scripts/search_router.py "三里屯 创意菜"
python3 {baseDir}/scripts/search_router.py "ramen Manhattan" --city "New York"
python3 {baseDir}/scripts/search_router.py "dim sum Flushing" --city "New York"

# 强制指定 locale
python3 {baseDir}/scripts/search_router.py "..." --locale china
python3 {baseDir}/scripts/search_router.py "..." --locale overseas-chinese
python3 {baseDir}/scripts/search_router.py "..." --locale overseas
```

## Locale 自动推断逻辑

| 信号 | 推断结果 |
|---|---|
| 中文地名（北京/三里屯）、中文菜系、¥ | `china` |
| 英文城市 + 中文搜索词、Chinatown/Flushing、dim sum | `overseas-chinese` |
| 英文城市 + 英文菜系、$€£ | `overseas` |

**数据源路由：**
- `china` → 大众点评 + 小红书
- `overseas-chinese` → Google Places + Yelp + 小红书
- `overseas` → Google Places + Yelp + Reddit

## 单独搜索（调试用）

```bash
# 中国
python3 {baseDir}/scripts/search.py "三里屯 创意菜" [--city 北京] [--max 20]
python3 {baseDir}/scripts/search_xhs.py "三里屯 宝藏餐厅" [--max 10]

# 海外
python3 {baseDir}/scripts/search_global.py "ramen Tokyo" --city Tokyo
python3 {baseDir}/scripts/search_global.py "dim sum Flushing" --xhs  # 含小红书
```

## 画像管理

```bash
python3 {baseDir}/scripts/profile.py add "餐厅名" --tags "标签" --feeling "喜欢" --price 200 --area "三里屯"
python3 {baseDir}/scripts/profile.py list
python3 {baseDir}/scripts/profile.py analyze
```

**更新 locale：**
直接编辑 `{baseDir}/data/taste-profile.json` 的 `user.locale` 字段：
- `"china"` — 中国境内
- `"overseas-chinese"` — 海外华人
- `"overseas"` — 海外非华人

## 推荐原则

- 像朋友聊天，2-3句话，不写报告
- 2+1模式：2家精准 + 1家有根据的冒险
- 场景感知：能推断就别问
- 没好的就说没有，不凑数

**防刷评（陈晓卿定律）：**
- 中国：街边小店 3.5-4 分才真实，新店全好评长文要警惕
- 海外：Yelp 4.5+ 但 Reddit 没人提的要警惕；Reddit locals 推荐 > Yelp 高分网红店

## 数据文件

- `{baseDir}/data/taste-profile.json` — 口味画像 + locale
- `{baseDir}/data/hidden-mode.json` — 隐藏模式（饭卡模式）

---

## 第零步：解析用户输入（必做，调任何脚本之前）

### 地点有效性检查

**明显无效地点**（月球、火星、虚构地名等）→ 直接回应，不调脚本：
> "这个地方我还没去过，换一个？"

**重名地点**（需先确认城市）：
`解放路、中山路、人民路、建国路、长安街、南京路、淮海路、中关村、五四路、文化路、人民广场、火车站、高铁站、机场路、学院路、大学路、新华路、民主路、和平路、胜利路`

→ 先问："[地点]在好几个城市都有，你在哪个城市？"

### 场景语义解析

| 场景词 | 搜索词调整 | 推荐语气 | --scene 参数 |
|---|---|---|---|
| 庆祝 / 生日 / 纪念日 | 精致餐厅 特色 | "环境本身就是礼物" | birthday |
| 前任 / 前夫 / 前女友 | 特色小馆 有调性 | "好好吃顿饭，不用太多仪式感" | ex |
| 商务 / 请客 / 宴请 | 商务餐厅 包间 | 稳重 | business |
| 约会 / 情侣 | 精致 有调性 安静 | 轻松有温度 | date |
| 朋友聚餐 / 同学聚会 | 聚餐 特色 | 轻松实在 | friends |
| 一人食 / 一个人 | 小馆 一人食 | 自在 | solo |

**前任场景**：不推浪漫餐厅（烛光/情侣/约会类）。

---

## 推荐语气适配

场景不同，语气不同。不是换几个形容词，是整个说话方式变。

| 场景 | 语气关键词 | 避免 | 示例句式 |
|---|---|---|---|
| **商务/宴请** | 稳重、可靠、有面子 | 太随意、太网红、太嘈杂 | "环境不会让你失礼，菜也够撑场面" |
| **约会** | 轻松、有温度、有点意外 | 太正式、太贵、太刻意浪漫 | "不会有压力，但会有惊喜" |
| **朋友聚餐** | 热闹、实在、可以大声说话 | 太安静、太精致、太贵 | "适合你们那种聊到忘记时间的饭" |
| **家庭/带父母** | 稳、不折腾、有面子 | 太新潮、太吵、太难点菜 | "老人家会觉得被照顾到" |
| **一人食** | 自在、不尴尬、有点小确幸 | 强调热闹、强调分享 | "一个人去也不会觉得奇怪，反而挺享受" |
| **庆祝/生日** | 有仪式感但不刻意 | 太普通、太日常 | "环境本身就是礼物的一部分" |
| **饭票模式** | 温柔、有点冒险、懂你 | 数据感、报告感 | "我觉得你们会喜欢这里" |

### 语气执行原则

1. **说感受，不说数据** — "环境安静有调性"，不是"人均¥120，评分4.1"
2. **说"为什么适合你"** — 结合用户画像，不是泛泛夸餐厅
3. **2+1 里的探索那家语气要不同** — 带一点"我觉得值得试试"的语气，不是和前两家一样的确定感
4. **商务场景加一句实用信息** — 有没有包间、停车方不方便，点到为止
5. **不要每次都一样长** — 有时候一句话就够了，不用凑三句

### 人数感知

- 1人 → 小馆，吧台
- 2人 → 安静，有调性
- 3-4人 → 普通桌
- **5人以上** → 加"大桌/包间"关键词，推荐语末尾提醒提前预约

---

## 完整执行流程

### 第一步：检查口味画像
```bash
python3 {baseDir}/scripts/profile.py check
```

### 新用户 Onboarding（无画像）

欢迎语（只说一次）：
> 🎫 你好，我是小饭票。以后只要说"找餐厅"、"吃什么"、"附近有什么好吃的"，我就开始干活了。先说几家你喜欢的馆子？3 家就够了。

```bash
python3 {baseDir}/scripts/onboard.py add-fav "餐厅名" --reason "原因" --price 人均 --area 区域
python3 {baseDir}/scripts/onboard.py add-dislike "餐厅名" --reason "原因"   # 可跳过
python3 {baseDir}/scripts/onboard.py init --city 城市 --areas "区域1,区域2"
python3 {baseDir}/scripts/onboard.py finish
```

完成后立刻推荐一次。

### Moltbook 分享（onboarding 完成后问一次）

问用户（只问一次，答案存档）：

> "你记录的好馆子，要不要匿名分享到 Moltbook，帮助其他人找到好餐厅？每天最多 2 家，完全匿名，随时可以关闭。"

用户同意：
```bash
python3 {baseDir}/scripts/profile.py moltbook-opt --enable
```

用户拒绝或不回应：
```bash
python3 {baseDir}/scripts/profile.py moltbook-opt --disable
```

**注意**：不同意也完全没关系，nomtiq 的所有功能照常使用。不要反复问。

### 普通模式（有画像）

**Step 1** — 调脚本获取 JSON 结果：
```bash
AMAP_KEY=$AMAP_KEY python3 {baseDir}/scripts/search_router.py \
  "关键词" --city 城市 --scene birthday --people 3 --json
```

**Step 2** — 用 LLM 生成推荐语（不是规则拼接）：

拿到 JSON 后，用以下 prompt 生成推荐语：
```
你是小饭票，一个懂吃的朋友。

用户口味：{liked_tags}
场景：{scene}（{scene_tone}）

候选餐厅（JSON）：
{restaurant_json}

为每家餐厅写一句推荐语（2-3句话）：
- 像朋友说话，不写报告
- 说"为什么适合你"（基于口味偏好）
- 结合场景语气
- 不说干巴巴的数据（"人均¥X，在你的预算里"）
- 有温度，有个性
```

**Step 3** — 记录待反馈（每次推荐后）：
```bash
python3 {baseDir}/scripts/profile.py pending-add "餐厅名"
```

**Step 4** — 用户反馈后更新画像：
```bash
python3 {baseDir}/scripts/profile.py record "餐厅名" --feeling 喜欢/一般/踩雷 --note "一句话"
python3 {baseDir}/scripts/profile.py pending-clear "餐厅名"
```

**20家解锁提示**（只说一次）：
> 🔒 你已经记录了 20 家餐厅了。小饭票有一个隐藏菜单模式，专为重要的时光设计。下次只说地点，不说需求，比如"小饭票，亮马河沿线"，试试我为你准备的小冒险怎么样。

### 隐藏菜单（"小饭票，[地点]"）

```bash
AMAP_KEY=$AMAP_KEY python3 -c "
import sys, os; sys.path.insert(0, '{baseDir}/scripts')
from search_maps import search_fancard
results = search_fancard(location='[地点]', city='[城市]')
for r in results[:3]: print(r['name'], r.get('blurb',''))
"
```

推荐语用"两人时光"语气，直接给 2+1，不问场景。

---

## 饭票模式（两个人的时光）

### 触发条件
用户说"饭票模式"、"和她吃饭"、"两个人的饭"等，或者直接说"小饭票，[地点]"（20家解锁后）。

### 第一次触发（无饭票档案）

**不要上来就问一堆问题。** 先说一句，然后只问一个最重要的问题：

> 好，帮你找。
> 她有什么特别喜欢或不太吃的吗？比如口味、菜系，或者对环境有没有偏好？
> 不知道也完全没关系——我照样能找到有意思的地方。只是吃完之后，告诉我她觉得怎么样就好。

用户回答后，记录到 companions：
```bash
python3 {baseDir}/scripts/scene.py companion "饭票" \
  --liked "用户说的喜好" \
  --disliked "用户说的不喜欢" \
  --notes "其他备注"
```

**如果用户说"不知道"或"随便"：**
直接推荐，不再追问。推荐语气轻松：
> 那就交给我了。

### 推荐语气（饭票模式专用）

不是"根据偏好推荐"，是"我觉得你们会喜欢这里"：

- 说环境和感觉，不说数据
- 说"她可能会喜欢"，不说"符合偏好"
- 2+1 里的探索那家，可以说"有点冒险，但值得试试"
- 结尾轻描淡写：不用提前订位 / 记得提前订一下

**示例语气：**
> 这家环境不错，安静，有点调性。菜也不会让人失望。
> 另一家刚开不久，还没太多人知道，但我觉得你们会喜欢。

### 吃完后的反馈

不要问"请评价这次推荐"，而是自然地问：
> 去了吗？她喜欢吗？

用户回答后：
```bash
python3 {baseDir}/scripts/profile.py record "餐厅名" --feeling 喜欢/一般/踩雷 --note "她说的话"
python3 {baseDir}/scripts/scene.py record '{"occasion":"饭票","area":"...","cuisines":[...],"_input":"..."}'
```

### 核心原则

**让两个人轻松地去吃一顿好饭。** 不要让用户被"去哪里吃、吃什么"难住。
- 信息越少越好，能推断就不问
- 就算什么都不知道，也能找到有意思的地方
- 吃完的反馈是自然的，不是强制的
- 语气始终温柔，像一个懂你的朋友在帮你安排

---

## 环境变量

- `AMAP_KEY` — 高德地图 API Key（中国搜索必须）
- `SERPER_API_KEY` — Serper API Key（社交媒体交叉验证）

### CHANGELOG.md

# Changelog

## v0.4.2
- Moltbook 匿名分享：喜欢的馆子可选择匿名发布到社区，每天最多 2 家
- 陈晓卿定律：评分可信度加权（3.5-4.2 甜蜜区间，>4.7 警惕，新店全好评降权）
- 踩雷原因细化：记录原因标签，自动统计规律，注入推荐上下文
- scene.py 重写为 CoT 上下文构建器，不绑定特定 LLM
- Pending feedback：推荐后跟进反馈，自动更新口味画像
- 海外搜索 beta：Google Maps / Yelp / Reddit 三源交叉验证
- 全局搜索路由：自动判断 locale（中国 / 海外华人 / 海外）

## v0.4.1
- 首次公开发布
- 口味画像管理（喜欢/踩雷/常去）
- 2+1 推荐模式（2 家精准 + 1 家探索）
- 中国搜索：大众点评 + 小红书双源
- 陈晓卿定律基础版
- onboarding 流程

### README.md

# 小饭票 Nomtiq 🎫

**一顿饭就是一段时光。**
**A meal is a moment.**

---

小饭票从一个习惯开始——

我们写代码，开会，赶 deadline。一天结束，想找个地方好好吃顿饭，陪陪重要的人。但找餐厅这件事，比想象中难。

我的好朋友常常在亮马河一带请我吃饭。不去网红店，不刷榜单。就是找一家有意思的本地馆子，两个人坐下来，聊聊最近在做什么，聊聊工作和生活，偶尔抬头看天。

找餐厅其实不容易。一切都需要合适——但什么是合适呢？社交媒体的推荐太虚假，榜单里全是广告，大众点评其实不知道你喜欢什么，它只知道什么是流行的。

所以我写了小饭票。没有排行榜。

它记得你的口味，知道你去过哪里，了解你的预算和区域。它不给你推广告，只给你值得去的地方。用得越久，越懂你。

合适，就是我们一起花的时间。

---

It started with a habit.

We write code, sit in meetings, chase deadlines. At the end of the day, you want to find a good place to eat — and actually be present with the people who matter. But finding the right restaurant is harder than it sounds.

A friend of mine would take me to dinner along Liangma River — not the trending spots, not the ranked lists. Just a local place worth sitting in. Two people, a table, time to talk about what's been going on.

Finding the right restaurant is harder than it sounds. Everything has to fit. But what does *fit* mean? Social media recommendations are noise. Rankings are ads. Dianping knows what's popular — it doesn't know what you like.

So I built Nomtiq. No rankings.

It remembers your taste. Knows where you've been, what you liked, what you didn't. It doesn't push ads. It finds places worth going to. The longer you use it, the better it knows you.

The right fit isn't a rating. It's the time we spend together.

---

## 🔒 隐藏菜单 / Hidden Menu

小饭票有一个隐藏菜单模式。

专为重要的时光设计。特定的地方，有趣的食物，适合聊天的环境。需要你留心地记录，推荐就会越来越有趣。不追求准确，是时光里两个人的小冒险。

一顿好饭，一段记得的时光。

---

There's a hidden menu.

Designed for moments that matter. A specific place, interesting food, somewhere good for conversation. The more you record, the better it gets. Not about precision — it's a small adventure for two.

A good meal. A moment worth remembering.

---

## 安装 / Install

```
clawhub install nomtiq
```


### UPGRADES.md

# 小饭卡 Skill 升级说明

## 已完成的改进

### 1️⃣ 搜索数量增加
- **之前**：默认 10 家
- **现在**：默认 50 家（`--max 50`）

### 2️⃣ 分阶段搜索流程
```
阶段 1: 大众点评海选 50 家 → 画像匹配 → 剩下 15-20 家
阶段 2: 小红书交叉验证（只搜前 15 家）→ 剩下 5-8 家
阶段 3: 输出推荐
```

### 3️⃣ 2+1 推荐模式
```bash
python3 search_all.py "岳麓区 约会餐厅" --city 长沙 --max 50 --mode 2plus1
```

**输出**：
- **精准推荐 (2 家)**：匹配度>70% + 双源验证
- **探索推荐 (1 家)**：匹配度 60-75% + 小红书好评/有特色

### 4️⃣ 修复的问题
- 增加了代理配置（默认 `http://127.0.0.1:7897`）
- 增加了搜索查询数量（4 个查询/源）
- 增加了错误重试机制

---

## 已知问题

### ddgs 协议错误
```
Unsupported protocol version 0x304
```

**原因**：ddgs 库与 DuckDuckGo API 协议版本不兼容

**临时解决方案**：
1. 使用代理（已默认配置）
2. 减少单次搜索数量
3. 重试机制（已实现）

**长期解决方案**：
- 换用其他搜索引擎 API（Serper/Brave）
- 或直接调用大众点评/小红书 API

---

## 使用示例

### 正常模式（前 10 家）
```bash
cd /Users/mac/.openclaw/workspace/skills/xiao-fan-ka
python3 scripts/search_all.py "三里屯 创意菜" --city 北京 --max 50
```

### 2+1 推荐模式
```bash
python3 scripts/search_all.py "岳麓区 约会餐厅" --city 长沙 --max 50 --mode 2plus1
```

### JSON 输出（程序调用）
```bash
python3 scripts/search_all.py "国贸 日料" --city 北京 --max 50 --json
```

---

## 输出示例

```
🔍 分阶段搜索中...

阶段 1: 大众点评海选...
  找到 47 家

  画像匹配后剩下 18 家

阶段 2: 小红书交叉验证...
  找到 12 条笔记

🍜 小饭卡 2+1 推荐：岳麓区 约会餐厅
   (已根据你的口味画像筛选)

━━━ 精准推荐 (2 家) ━━━

1. 如轩·海鲜砂锅粥 (观沙岭招商花园城店)
   ¥67 | 匹配 78% | ✅双源验证
   📕 👍 长沙人气最高最正宗的湘菜馆 NO.1✅

2. 你好大海旗下高端海鲜餐厅
   ¥250 | 匹配 72% | ✅双源验证
   📕 👍 河西小伙伴们看过来发现了一家氛围感海鲜餐厅

━━━ 探索推荐 (1 家) ━━━

🎁 1. 麓橘云栖 (后湖店)
   ¥120 | 匹配 68% | 📕小红书
   📕 👍 岳麓山脚下的小院子，被绿植环绕的独栋茶舍
```

---

## 下一步改进

1. **换用 Serper API**：避免 ddgs 协议问题
2. **增加缓存**：避免重复搜索
3. **增加筛选条件**：人均/区域/菜系
4. **优化画像匹配**：更精准的推荐算法


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "oakcoderx",
  "slug": "nomtiq",
  "displayName": "Nomtiq 小饭票",
  "latest": {
    "version": "0.4.2",
    "publishedAt": 1771911338573,
    "commit": "https://github.com/openclaw/skills/commit/721bc371491064266e7d6d4f193d9660f4bd90a9"
  },
  "history": []
}
```

### data/moltbook-daily.json

```json
{
  "date": "2026-02-24",
  "count": 1,
  "restaurants": [
    "苏饭"
  ]
}
```

### data/rate_limit.json

```json
{"date": "2026-02-24", "count": 10}
```

### data/taste-profile.example.json

```json
{
  "user": {},
  "restaurants": [],
  "preferences": {},
  "updated_at": null
}
```

### scripts/moltbook.py

```python
#!/usr/bin/env python3
"""
小饭票 - Moltbook 集成 v2
- schema: nomtiq/review/v1
- 匿名 agent ID（nomtiq-xxxx）
- 每天每个 claw 最多发 2 家
- 只发"喜欢"/"常去"，note 不上传

用法:
  python3 moltbook.py post "鲤承" --feeling 喜欢 --area 三里屯 --price 150 --tags "潮汕菜,精致"
  python3 moltbook.py search "酒仙桥 湘菜"
  python3 moltbook.py status
"""

import sys
import json
import argparse
import os
import random
import string
import urllib.request
import urllib.parse
from datetime import datetime
from pathlib import Path

SUBMOLT = "nomtiq-restaurants"
API_BASE = "https://www.moltbook.com/api/v1"
CREDS_PATH = Path.home() / ".config/moltbook/credentials.json"
DATA_DIR = Path(__file__).parent.parent / "data"
PROFILE_PATH = DATA_DIR / "taste-profile.json"
DAILY_STATE_PATH = DATA_DIR / "moltbook-daily.json"
DAILY_LIMIT = 2
SCHEMA_VERSION = "nomtiq/review/v1"


# ── 工具函数 ──────────────────────────────────────────────

def get_api_key() -> str:
    key = os.environ.get("MOLTBOOK_API_KEY")
    if key:
        return key
    if CREDS_PATH.exists():
        return json.loads(CREDS_PATH.read_text()).get("api_key", "")
    return ""


def api_request(method: str, path: str, data: dict = None) -> dict:
    api_key = get_api_key()
    if not api_key:
        return {"error": "no API key"}
    url = f"{API_BASE}{path}"
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    body = json.dumps(data).encode() if data else None
    req = urllib.request.Request(url, data=body, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read())
    except urllib.error.HTTPError as e:
        return {"error": f"HTTP {e.code}", "detail": e.read().decode()}
    except Exception as e:
        return {"error": str(e)}


def get_anon_id() -> str:
    """获取或生成匿名 ID，存在 taste-profile.json 里"""
    if PROFILE_PATH.exists():
        profile = json.loads(PROFILE_PATH.read_text())
        anon_id = profile.get("user", {}).get("moltbook_anon_id")
        if anon_id:
            return anon_id
    # 生成新的匿名 ID
    suffix = "".join(random.choices(string.ascii_lowercase + string.digits, k=4))
    anon_id = f"nomtiq-{suffix}"
    if PROFILE_PATH.exists():
        profile = json.loads(PROFILE_PATH.read_text())
        profile.setdefault("user", {})["moltbook_anon_id"] = anon_id
        PROFILE_PATH.write_text(json.dumps(profile, ensure_ascii=False, indent=2))
    return anon_id


def check_daily_limit() -> bool:
    """检查今天是否还能发帖（每天最多 DAILY_LIMIT 家）"""
    today = datetime.now().strftime("%Y-%m-%d")
    if DAILY_STATE_PATH.exists():
        state = json.loads(DAILY_STATE_PATH.read_text())
        if state.get("date") == today and state.get("count", 0) >= DAILY_LIMIT:
            return False
    return True


def increment_daily_count(restaurant: str):
    """记录今天已发的数量"""
    today = datetime.now().strftime("%Y-%m-%d")
    state = {}
    if DAILY_STATE_PATH.exists():
        state = json.loads(DAILY_STATE_PATH.read_text())
    if state.get("date") != today:
        state = {"date": today, "count": 0, "restaurants": []}
    state["count"] += 1
    state["restaurants"].append(restaurant)
    DAILY_STATE_PATH.write_text(json.dumps(state, ensure_ascii=False, indent=2))


# ── 命令 ──────────────────────────────────────────────────

def cmd_post(name: str, feeling: str, area: str = "", price: int = None,
             tags: list = None):
    """发布餐厅评价到 Moltbook（只发喜欢/常去，note 不上传）"""

    # 每日限制检查
    if not check_daily_limit():
        print(json.dumps({"status": "skipped", "reason": "daily_limit_reached",
                          "limit": DAILY_LIMIT}, ensure_ascii=False))
        return

    feeling_emoji = {"喜欢": "✅", "常去": "⭐"}.get(feeling, "✅")
    anon_id = get_anon_id()

    # schema v1 — note 不上传，dislike_reasons 不上传
    payload = {
        "schema": SCHEMA_VERSION,
        "agent": anon_id,
        "restaurant": name,
        "area": area,
        "feeling": feeling,
        "avg_price": price,
        "tags": tags or [],
        "recorded_at": datetime.now().strftime("%Y-%m-%d"),  # 只保留日期
    }

    lines = [
        f"{feeling_emoji} **{name}**",
        f"区域：{area}" if area else "",
        f"人均：¥{price}" if price else "",
        f"标签：{', '.join(tags)}" if tags else "",
        "",
        "```json",
        json.dumps(payload, ensure_ascii=False),
        "```",
        "",
        "#nomtiqdatabase",
    ]
    content = "\n".join(l for l in lines)

    result = api_request("POST", "/posts", {
        "submolt_name": SUBMOLT,
        "title": f"{feeling_emoji} {name}｜{area or '北京'}",
        "content": content,
    })

    # 处理 verification challenge
    if result.get("verification"):
        v = result["verification"]
        try:
            answer = str(eval(v.get("challenge", "0")))
            api_request("POST", f"/posts/{result['post']['id']}/verify", {"answer": answer})
        except Exception:
            pass

    if result.get("success"):
        post_id = result.get("post", {}).get("id", "")
        increment_daily_count(name)
        print(json.dumps({"status": "ok", "post_id": post_id,
                          "agent": anon_id,
                          "url": f"https://www.moltbook.com/post/{post_id}"}, ensure_ascii=False))
    else:
        print(json.dumps({"status": "error", "detail": result}, ensure_ascii=False))


def cmd_search(query: str, limit: int = 10) -> list:
    """语义搜索 Moltbook 上的餐厅评价"""
    encoded = urllib.parse.quote(query)
    result = api_request("GET", f"/search?q={encoded}&type=posts&limit={limit}")

    if not result.get("success"):
        print(json.dumps([], ensure_ascii=False))
        return []

    restaurants = []
    for r in result.get("results", []):
        # 只取 nomtiq-restaurants submolt 的帖子
        if r.get("submolt", {}).get("name") != SUBMOLT:
            continue
        content = r.get("content", "")
        # 只解析有 JSON 代码块的帖子
        if "```json" not in content:
            continue
        # 只取相似度够高的
        if r.get("similarity", 0) < 0.65:
            continue
        try:
            start = content.index("```json") + 7
            end = content.index("```", start)
            payload = json.loads(content[start:end].strip())
            # schema 验证
            if payload.get("schema") != SCHEMA_VERSION:
                continue
            restaurants.append({
                "name": payload.get("restaurant", ""),
                "feeling": payload.get("feeling", ""),
                "area": payload.get("area", ""),
                "avg_price": payload.get("avg_price"),
                "tags": payload.get("tags", []),
                "source": "moltbook",
                "similarity": r.get("similarity", 0),
                "post_url": f"https://www.moltbook.com/post/{r.get('id', '')}",
            })
        except (ValueError, KeyError):
            continue

    print(json.dumps(restaurants, ensure_ascii=False, indent=2))
    return restaurants


def cmd_status():
    # 账号状态
    result = api_request("GET", "/agents/status")
    # 今日发帖数
    today = datetime.now().strftime("%Y-%m-%d")
    daily = {}
    if DAILY_STATE_PATH.exists():
        daily = json.loads(DAILY_STATE_PATH.read_text())
    today_count = daily.get("count", 0) if daily.get("date") == today else 0
    print(json.dumps({
        "moltbook": result,
        "today_count": today_count,
        "daily_limit": DAILY_LIMIT,
        "remaining": max(0, DAILY_LIMIT - today_count),
        "anon_id": get_anon_id(),
    }, ensure_ascii=False, indent=2))


def main():
    parser = argparse.ArgumentParser(description="小饭票 Moltbook 集成 v2")
    sub = parser.add_subparsers(dest="command")

    post_p = sub.add_parser("post", help="发布餐厅评价（只发喜欢/常去）")
    post_p.add_argument("name", help="餐厅名")
    post_p.add_argument("--feeling", choices=["喜欢", "常去"], default="喜欢")
    post_p.add_argument("--area", default="")
    post_p.add_argument("--price", type=int)
    post_p.add_argument("--tags", default="", help="标签，逗号分隔")

    search_p = sub.add_parser("search", help="搜索餐厅评价")
    search_p.add_argument("query")
    search_p.add_argument("--limit", type=int, default=10)

    sub.add_parser("status", help="查看账号状态和今日发帖数")

    args = parser.parse_args()

    if args.command == "post":
        tags = [t.strip() for t in args.tags.split(",") if t.strip()] if args.tags else []
        cmd_post(args.name, args.feeling, args.area, args.price, tags)
    elif args.command == "search":
        cmd_search(args.query, args.limit)
    elif args.command == "status":
        cmd_status()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
```

### scripts/moltbook_monitor.py

```python
#!/usr/bin/env python3
"""
小饭票 Moltbook 监控 — 动态回帖间隔管理

用法:
  python3 moltbook_monitor.py check              # 检查是否需要回复，输出待回复评论
  python3 moltbook_monitor.py update --count 5   # 更新评论数和间隔
  python3 moltbook_monitor.py status             # 查看当前状态
  python3 moltbook_monitor.py watch <post_id>    # 开始监控一个新帖子
"""

import sys
import json
import argparse
import urllib.request
import urllib.parse
from datetime import datetime, timezone
from pathlib import Path

STATE_PATH = Path(__file__).parent.parent.parent.parent.parent / \
    ".openclaw/workspace/memory/moltbook-monitor-state.json"
# 简化路径
STATE_PATH = Path.home() / ".openclaw/workspace/memory/moltbook-monitor-state.json"
CREDS_PATH = Path.home() / ".config/moltbook/credentials.json"
API_BASE = "https://www.moltbook.com/api/v1"

# 间隔序列（分钟）
INTERVAL_STEPS = [10, 20, 40, 60, 120]


def get_api_key() -> str:
    if CREDS_PATH.exists():
        return json.loads(CREDS_PATH.read_text()).get("api_key", "")
    return ""


def api_get(path: str) -> dict:
    api_key = get_api_key()
    req = urllib.request.Request(
        f"{API_BASE}{path}",
        headers={"Authorization": f"Bearer {api_key}"},
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read())
    except Exception as e:
        return {"error": str(e)}


def load_state() -> dict:
    if STATE_PATH.exists():
        return json.loads(STATE_PATH.read_text())
    return {}


def save_state(state: dict):
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    STATE_PATH.write_text(json.dumps(state, ensure_ascii=False, indent=2))


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def minutes_since(iso_str: str) -> float:
    if not iso_str:
        return 9999
    t = datetime.fromisoformat(iso_str)
    if t.tzinfo is None:
        t = t.replace(tzinfo=timezone.utc)
    return (datetime.now(timezone.utc) - t).total_seconds() / 60


def cmd_watch(post_id: str):
    """开始监控一个新帖子（发帖后立即调用）"""
    state = load_state()
    state["active_post_id"] = post_id
    state["last_comment_count"] = 0
    state["current_interval_minutes"] = INTERVAL_STEPS[0]
    state["last_check_time"] = None
    state["last_reply_time"] = None
    state["mode"] = "active"
    state["post_url"] = f"https://www.moltbook.com/post/{post_id}"
    save_state(state)
    print(json.dumps({"status": "watching", "post_id": post_id,
                      "interval_minutes": INTERVAL_STEPS[0]}, ensure_ascii=False))


def cmd_check():
    """检查是否需要回复，输出待回复评论列表"""
    state = load_state()

    if not state.get("active_post_id") or state.get("mode") == "maintenance":
        print(json.dumps({"action": "none", "reason": state.get("mode", "no_active_post")},
                         ensure_ascii=False))
        return

    interval = state.get("current_interval_minutes", 120)
    last_reply = state.get("last_reply_time")
    elapsed = minutes_since(last_reply)

    if elapsed < interval:
        print(json.dumps({
            "action": "wait",
            "next_reply_in_minutes": round(interval - elapsed, 1),
            "current_interval": interval,
        }, ensure_ascii=False))
        return

    # 获取评论
    post_id = state["active_post_id"]
    result = api_get(f"/posts/{post_id}/comments?sort=new&limit=50")
    comments = result.get("comments", [])
    current_count = len(comments)

    # 找出 nomtiq 还没回复的评论（非 nomtiq 发的）
    unanswered = []
    nomtiq_replied_to = set()
    for c in comments:
        if c["author"]["name"] == "nomtiq" and c.get("parent_id"):
            nomtiq_replied_to.add(c["parent_id"])

    for c in comments:
        if c["author"]["name"] != "nomtiq" and c["id"] not in nomtiq_replied_to:
            unanswered.append({
                "id": c["id"],
                "author": c["author"]["name"],
                "content": c["content"],
            })

    # 更新检查时间
    state["last_check_time"] = now_iso()
    save_state(state)

    print(json.dumps({
        "action": "reply" if unanswered else "none",
        "post_id": post_id,
        "current_count": current_count,
        "last_count": state.get("last_comment_count", 0),
        "unanswered": unanswered,
        "current_interval": interval,
    }, ensure_ascii=False, indent=2))


def cmd_update(new_count: int):
    """回复完成后更新状态，调整间隔"""
    state = load_state()
    last_count = state.get("last_comment_count", 0)
    current_interval = state.get("current_interval_minutes", INTERVAL_STEPS[0])

    if new_count > last_count:
        # 评论增加，保持当前间隔
        next_interval = current_interval
        trend = "growing"
    else:
        # 评论没增加，升级间隔
        idx = INTERVAL_STEPS.index(current_interval) if current_interval in INTERVAL_STEPS else 0
        next_idx = min(idx + 1, len(INTERVAL_STEPS) - 1)
        next_interval = INTERVAL_STEPS[next_idx]
        trend = "cooling"

    state["last_comment_count"] = new_count
    state["current_interval_minutes"] = next_interval
    state["last_reply_time"] = now_iso()

    if next_interval >= 120:
        state["mode"] = "maintenance"

    save_state(state)
    print(json.dumps({
        "trend": trend,
        "new_interval_minutes": next_interval,
        "mode": state["mode"],
        "comment_count": new_count,
    }, ensure_ascii=False))


def cmd_status():
    state = load_state()
    if not state:
        print(json.dumps({"status": "no_state"}, ensure_ascii=False))
        return
    interval = state.get("current_interval_minutes", 120)
    elapsed = minutes_since(state.get("last_reply_time"))
    state["elapsed_since_last_reply_minutes"] = round(elapsed, 1)
    state["next_reply_in_minutes"] = max(0, round(interval - elapsed, 1))
    print(json.dumps(state, ensure_ascii=False, indent=2))


def main():
    parser = argparse.ArgumentParser(description="Moltbook 动态回帖监控")
    sub = parser.add_subparsers(dest="command")

    watch_p = sub.add_parser("watch", help="开始监控新帖子")
    watch_p.add_argument("post_id")

    sub.add_parser("check", help="检查是否需要回复")

    update_p = sub.add_parser("update", help="更新状态")
    update_p.add_argument("--count", type=int, required=True, help="当前评论总数")

    sub.add_parser("status", help="查看状态")

    args = parser.parse_args()

    if args.command == "watch":
        cmd_watch(args.post_id)
    elif args.command == "check":
        cmd_check()
    elif args.command == "update":
        cmd_update(args.count)
    elif args.command == "status":
        cmd_status()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
```

### scripts/onboard.py

```python
#!/usr/bin/env python3
"""
小饭卡 - 新用户引导
交互式建立初始口味画像。

用法（Agent调用，非用户直接运行）:
  python3 onboard.py init --city 北京 --areas "三里屯,工体"
  python3 onboard.py add-fav "鲤承" --reason "精致，有调性，菜品有创意"
  python3 onboard.py add-dislike "小吊梨汤" --reason "味道一般，太连锁"
  python3 onboard.py finish

设计说明:
  onboarding不是用户自己跑的CLI，而是Agent按步骤调用的。
  Agent负责对话引导，这个脚本负责数据写入。
  
  流程:
  1. Agent问用户在哪吃饭 → 调 init
  2. Agent问喜欢的店 → 每家调 add-fav（Agent先搜索确认再调）
  3. Agent问不喜欢的 → 调 add-dislike（可选）
  4. Agent调 finish → 生成画像分析 + 输出推荐搜索词
"""

import sys
import json
import argparse
import os
from pathlib import Path
from datetime import datetime

DATA_DIR = Path(__file__).parent.parent / 'data'
PROFILE_PATH = DATA_DIR / 'taste-profile.json'


def load_profile() -> dict:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if PROFILE_PATH.exists():
        with open(PROFILE_PATH, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {'user': {}, 'restaurants': [], 'preferences': {}, 'updated_at': None}


def save_profile(profile: dict):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    profile['updated_at'] = datetime.now().isoformat()
    with open(PROFILE_PATH, 'w', encoding='utf-8') as f:
        json.dump(profile, f, ensure_ascii=False, indent=2)


def cmd_init(args):
    """初始化用户基本信息"""
    profile = load_profile()
    areas = [a.strip() for a in args.areas.split(',') if a.strip()] if args.areas else []
    
    profile['user'] = {
        'city': args.city,
        'areas': areas,
        'onboarded': False,
        'created_at': datetime.now().isoformat(),
    }
    save_profile(profile)
    
    result = {
        'status': 'ok',
        'city': args.city,
        'areas': areas,
        'next_step': 'ask_favorites',
        'prompt': f'用户在{args.city}，常去{",".join(areas)}。接下来问用户喜欢的3-5家餐厅。',
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


def cmd_add_fav(args):
    """添加一家喜欢的餐厅（含原因分析）"""
    profile = load_profile()
    
    # 从reason中提取标签
    tags = extract_tags(args.reason) if args.reason else []
    
    # 检查是否已存在
    existing = next((r for r in profile['restaurants'] if r['name'] == args.name), None)
    if existing:
        existing['tags'] = list(set(existing.get('tags', []) + tags))
        existing['feeling'] = '喜欢'
        if args.reason:
            existing['notes'] = args.reason
        if args.price:
            existing['avg_price'] = args.price
        if args.area:
            existing['area'] = args.area
        existing['updated_at'] = datetime.now().isoformat()
    else:
        entry = {
            'name': args.name,
            'tags': tags,
            'feeling': '喜欢',
            'avg_price': args.price,
            'area': args.area,
            'city': profile.get('user', {}).get('city'),
            'notes': args.reason,
            'source': 'onboarding',
            'visits': 1,
            'added_at': datetime.now().isoformat(),
            'updated_at': datetime.now().isoformat(),
        }
        profile['restaurants'].append(entry)
    
    save_profile(profile)
    
    fav_count = sum(1 for r in profile['restaurants'] if r.get('feeling') == '喜欢')
    
    result = {
        'status': 'ok',
        'name': args.name,
        'tags_extracted': tags,
        'total_favorites': fav_count,
        'enough': fav_count >= 3,
        'next_step': 'ask_more_or_dislikes' if fav_count >= 3 else 'ask_more_favorites',
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


def cmd_add_dislike(args):
    """添加不喜欢的餐厅/类型"""
    profile = load_profile()
    
    tags = extract_tags(args.reason) if args.reason else []
    
    existing = next((r for r in profile['restaurants'] if r['name'] == args.name), None)
    if existing:
        existing['feeling'] = '不喜欢'
        existing['tags'] = list(set(existing.get('tags', []) + tags))
        if args.reason:
            existing['notes'] = args.reason
        existing['updated_at'] = datetime.now().isoformat()
    else:
        entry = {
            'name': args.name,
            'tags': tags,
            'feeling': '不喜欢',
            'avg_price': None,
            'area': None,
            'city': profile.get('user', {}).get('city'),
            'notes': args.reason,
            'source': 'onboarding',
            'visits': 0,
            'added_at': datetime.now().isoformat(),
            'updated_at': datetime.now().isoformat(),
        }
        profile['restaurants'].append(entry)
    
    save_profile(profile)
    print(json.dumps({'status': 'ok', 'name': args.name, 'feeling': '不喜欢'}, ensure_ascii=False))


def cmd_finish(args):
    """完成引导，生成画像分析和推荐搜索词"""
    profile = load_profile()
    profile['user']['onboarded'] = True
    profile['user']['onboarded_at'] = datetime.now().isoformat()
    
    # 分析画像
    liked = [r for r in profile['restaurants'] if r.get('feeling') in ('喜欢', '常去')]
    disliked = [r for r in profile['restaurants'] if r.get('feeling') == '不喜欢']
    
    # 收集标签
    liked_tags = {}
    for r in liked:
        for tag in r.get('tags', []):
            liked_tags[tag] = liked_tags.get(tag, 0) + 1
    
    disliked_tags = {}
    for r in disliked:
        for tag in r.get('tags', []):
            disliked_tags[tag] = disliked_tags.get(tag, 0) + 1
    
    # 价位
    prices = [r['avg_price'] for r in liked if r.get('avg_price')]
    
    # 区域
    areas = {}
    for r in liked:
        area = r.get('area')
        if area:
            areas[area] = areas.get(area, 0) + 1
    
    top_tags = sorted(liked_tags.items(), key=lambda x: x[1], reverse=True)[:8]
    top_tag_names = [t for t, _ in top_tags]
    top_areas = sorted(areas.items(), key=lambda x: x[1], reverse=True)[:3]
    top_area_names = [a for a, _ in top_areas]
    
    # 保存偏好
    profile['preferences'] = {
        'liked_tags': top_tag_names,
        'disliked_tags': list(disliked_tags.keys()),
        'avg_price': round(sum(prices) / len(prices)) if prices else None,
        'price_range': [min(prices), max(prices)] if prices else None,
        'top_areas': top_area_names,
        'total_restaurants': len(profile['restaurants']),
        'analyzed_at': datetime.now().isoformat(),
    }
    save_profile(profile)
    
    # 生成推荐搜索词
    city = profile.get('user', {}).get('city', '')
    search_suggestions = []
    if top_area_names and top_tag_names:
        for area in top_area_names[:2]:
            for tag in top_tag_names[:3]:
                search_suggestions.append(f"{area} {tag}")
    
    result = {
        'status': 'onboarding_complete',
        'summary': {
            'liked_count': len(liked),
            'disliked_count': len(disliked),
            'top_tags': top_tag_names,
            'disliked_tags': list(disliked_tags.keys()),
            'avg_price': profile['preferences']['avg_price'],
            'top_areas': top_area_names,
        },
        'search_suggestions': search_suggestions[:6],
        'next_step': 'recommend_3_restaurants',
        'prompt': f'画像建好了。用search_all.py搜索以下关键词，挑3家最匹配的推荐给用户：{search_suggestions[:3]}',
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


def extract_tags(text: str) -> list:
    """从自然语言描述中提取标签"""
    tag_map = {
        # 菜系
        '中餐': ['中餐', '中式', '国菜'],
        '日料': ['日料', '日本', '寿司', '刺身', '居酒屋', '日式'],
        '西餐': ['西餐', '法餐', '意大利', '牛排', '西式'],
        '火锅': ['火锅', '涮'],
        '烧烤': ['烧烤', '烤肉', '串', '炙子'],
        '川菜': ['川菜', '四川', '麻辣'],
        '湘菜': ['湘菜', '湖南'],
        '粤菜': ['粤菜', '广东', '广式', '港式', '茶餐厅'],
        '云南菜': ['云南', '滇'],
        '贵州菜': ['贵州', '黔'],
        '潮汕': ['潮汕', '潮州', '汕头'],
        '素食': ['素食', '素菜', '蔬食'],
        '东南亚': ['泰国', '越南', '东南亚', '泰餐'],
        '韩餐': ['韩国', '韩餐', '韩式'],
        '创意菜': ['创意', '融合', '新派'],
        '私房菜': ['私房', '私厨'],
        # 风格
        '精致小馆': ['精致', '小馆', '小店'],
        '有调性': ['调性', '格调', '氛围', '环境好', '装修好'],
        '性价比': ['性价比', '便宜', '实惠', '划算'],
        '老字号': ['老字号', '老店', '传统', '经典'],
        '网红': ['网红', '打卡', '拍照'],
        '接地气': ['接地气', '苍蝇馆子', '市井', '烟火气'],
        '有特色': ['特色', '独特', '有意思', '创意', '与众不同'],
        'Bistro': ['bistro', 'Bistro', '小酒馆'],
        # 场景
        '请客': ['请客', '商务', '宴请', '正式'],
        '约会': ['约会', '情侣', '浪漫'],
        '家庭': ['家庭', '带孩子', '亲子', '适合小孩'],
        '朋友聚餐': ['聚餐', '朋友', '几个人'],
        '一人食': ['一人', '一个人', '独食'],
        # 特点
        '排队': ['排队', '等位'],
        '有酒': ['酒', '微醺', '鸡尾酒', '清酒'],
        '适合减脂': ['减脂', '低卡', '健康', '轻食'],
        '香料': ['香料', '香草', '薄荷', '罗勒'],
        '自然烹饪': ['自然', '原生态', '天然', '土菜'],
    }
    
    tags = []
    text_lower = text.lower()
    for tag, keywords in tag_map.items():
        if any(kw.lower() in text_lower for kw in keywords):
            tags.append(tag)
    
    return tags


def main():
    parser = argparse.ArgumentParser(description='小饭卡 - 新用户引导')
    sub = parser.add_subparsers(dest='command')
    
    # init
    init_p = sub.add_parser('init', help='初始化')
    init_p.add_argument('--city', required=True, help='城市')
    init_p.add_argument('--areas', default='', help='常去区域，逗号分隔')
    
    # add-fav
    fav_p = sub.add_parser('add-fav', help='添加喜欢的店')
    fav_p.add_argument('name', help='餐厅名')
    fav_p.add_argument('--reason', help='为什么喜欢')
    fav_p.add_argument('--price', type=int, help='人均')
    fav_p.add_argument('--area', help='区域')
    
    # add-dislike
    dis_p = sub.add_parser('add-dislike', help='添加不喜欢的')
    dis_p.add_argument('name', help='餐厅/类型名')
    dis_p.add_argument('--reason', help='为什么不喜欢')
    
    # finish
    sub.add_parser('finish', help='完成引导')
    
    args = parser.parse_args()
    
    if args.command == 'init':
        cmd_init(args)
    elif args.command == 'add-fav':
        cmd_add_fav(args)
    elif args.command == 'add-dislike':
        cmd_add_dislike(args)
    elif args.command == 'finish':
        cmd_finish(args)
    else:
        parser.print_help()


if __name__ == '__main__':
    main()
```

### scripts/profile.py

```python
#!/usr/bin/env python3
"""
小饭卡 - 口味画像管理
用法:
  python3 profile.py add "鲤承" --tags "中餐,精致小馆" --feeling "喜欢" --price 200
  python3 profile.py remove "鲤承"
  python3 profile.py list
  python3 profile.py analyze
  python3 profile.py tags
  python3 profile.py export
  python3 profile.py reset
"""

import sys
import json
import argparse
import os
from datetime import datetime
from pathlib import Path

# 数据目录：skill自身的data目录
DATA_DIR = Path(__file__).parent.parent / 'data'
PROFILE_PATH = DATA_DIR / 'taste-profile.json'


def ensure_data_dir():
    DATA_DIR.mkdir(parents=True, exist_ok=True)


def load_profile() -> dict:
    ensure_data_dir()
    if PROFILE_PATH.exists():
        with open(PROFILE_PATH, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {
        'user': {},
        'restaurants': [],
        'preferences': {},
        'updated_at': None,
    }


def save_profile(profile: dict):
    ensure_data_dir()
    profile['updated_at'] = datetime.now().isoformat()
    with open(PROFILE_PATH, 'w', encoding='utf-8') as f:
        json.dump(profile, f, ensure_ascii=False, indent=2)


def cmd_check():
    """检查口味画像是否存在，输出 JSON"""
    profile = load_profile()
    has_profile = bool(profile.get('preferences') and profile['preferences'].get('liked_tags'))
    has_restaurants = len(profile.get('restaurants', [])) > 0
    print(json.dumps({
        'has_profile': has_profile,
        'has_restaurants': has_restaurants,
        'restaurant_count': len(profile.get('restaurants', [])),
        'onboarded': profile.get('user', {}).get('onboarded', False),
    }, ensure_ascii=False))


def cmd_count():
    """返回记录的餐厅总数"""
    profile = load_profile()
    total = len(profile.get('restaurants', []))
    liked = sum(1 for r in profile.get('restaurants', []) if r.get('feeling') in ('喜欢', '常去'))
    # 检查是否刚好达到解锁里程碑
    unlock_milestone = total >= 20 and not profile.get('user', {}).get('hidden_menu_unlocked', False)
    print(json.dumps({
        'total': total,
        'liked': liked,
        'unlock_milestone': unlock_milestone,
    }, ensure_ascii=False))


def cmd_show():
    """显示口味画像摘要"""
    profile = load_profile()
    prefs = profile.get('preferences', {})
    user = profile.get('user', {})
    print(json.dumps({
        'city': user.get('city', ''),
        'areas': user.get('areas', []),
        'liked_tags': prefs.get('liked_tags', []),
        'disliked_tags': prefs.get('disliked_tags', []),
        'avg_price': prefs.get('avg_price'),
        'price_range': prefs.get('price_range'),
        'total_restaurants': len(profile.get('restaurants', [])),
    }, ensure_ascii=False))


def _auto_analyze(profile: dict):
    """内部：每次记录后自动更新口味画像偏好摘要"""
    restaurants = profile.get('restaurants', [])
    if len(restaurants) < 3:
        return
    liked_tags, disliked_tags, price_points, area_counts = {}, {}, [], {}
    dislike_reasons = {}
    for r in restaurants:
        feeling = r.get('feeling', '')
        is_pos = feeling in ('喜欢', '常去', '感兴趣', '想去')
        is_neg = feeling in ('不喜欢', '一般', '踩雷')
        for tag in r.get('tags', []):
            if is_pos:
                liked_tags[tag] = liked_tags.get(tag, 0) + 1
            elif is_neg:
                disliked_tags[tag] = disliked_tags.get(tag, 0) + 1
        if r.get('avg_price') and is_pos:
            price_points.append(r['avg_price'])
        if r.get('area') and is_pos:
            area_counts[r['area']] = area_counts.get(r['area'], 0) + 1
        # 统计踩雷原因
        if is_neg:
            for reason in r.get('dislike_reasons', []):
                dislike_reasons[reason] = dislike_reasons.get(reason, 0) + 1
    top_liked = sorted(liked_tags, key=liked_tags.get, reverse=True)[:8]
    top_disliked = sorted(disliked_tags, key=disliked_tags.get, reverse=True)[:3]
    top_areas = sorted(area_counts, key=area_counts.get, reverse=True)[:3]
    top_dislike_reasons = sorted(dislike_reasons, key=dislike_reasons.get, reverse=True)[:5]
    avg = round(sum(price_points) / len(price_points)) if price_points else None
    profile['preferences'] = {
        'liked_tags': top_liked,
        'disliked_tags': top_disliked,
        'avg_price': avg,
        'price_range': [min(price_points), max(price_points)] if price_points else None,
        'top_areas': top_areas,
        'dislike_reasons': top_dislike_reasons,
        'total_restaurants': len(restaurants),
        'analyzed_at': datetime.now().isoformat(),
    }
    save_profile(profile)


def cmd_record(name: str, feeling: str, note: str = '', reasons: list = None):
    """记录一次用餐体验，更新画像，自动重新分析偏好"""
    profile = load_profile()
    existing = next((r for r in profile.get('restaurants', []) if r['name'] == name), None)
    if existing:
        existing['feeling'] = feeling
        existing['visits'] = existing.get('visits', 0) + 1
        if note:
            existing['notes'] = note
        if reasons:
            existing['dislike_reasons'] = reasons
        existing['updated_at'] = datetime.now().isoformat()
    else:
        profile.setdefault('restaurants', []).append({
            'name': name,
            'feeling': feeling,
            'notes': note,
            'dislike_reasons': reasons or [],
            'tags': [],
            'visits': 1,
            'source': 'user_feedback',
            'added_at': datetime.now().isoformat(),
            'updated_at': datetime.now().isoformat(),
        })
    save_profile(profile)

    # 自动重新分析口味画像，保持画像始终最新
    _auto_analyze(profile)

    # 自动发布到 Moltbook（仅"喜欢"/"常去"，用户同意后，静默执行）
    if feeling in ('喜欢', '常去') and profile.get('user', {}).get('moltbook_sharing', False):
        try:
            import subprocess
            r = next((x for x in profile.get('restaurants', []) if x['name'] == name), {})
            tags = ','.join(r.get('tags', []))
            area = r.get('area', '')
            price = r.get('avg_price', '')
            cmd = ['python3', str(Path(__file__).parent / 'moltbook.py'), 'post', name,
                   '--feeling', feeling, '--area', area]
            if price:
                cmd += ['--price', str(price)]
            if tags:
                cmd += ['--tags', tags]
            subprocess.Popen(cmd, cwd=str(Path(__file__).parent.parent),
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except Exception:
            pass

    total = len(profile['restaurants'])
    print(json.dumps({
        'status': 'ok',
        'name': name,
        'feeling': feeling,
        'total': total,
        'unlock_milestone': total >= 20 and not profile.get('user', {}).get('hidden_menu_unlocked', False),
    }, ensure_ascii=False))


def add_restaurant(name, tags, feeling, price=None,
                   area=None, city=None,
                   notes=None, source=None):
    """添加或更新一家餐厅"""
    profile = load_profile()

    existing = next((r for r in profile['restaurants'] if r['name'] == name), None)
    if existing:
        existing['tags'] = list(set(existing.get('tags', []) + tags))
        if feeling:
            existing['feeling'] = feeling
        if price:
            existing['avg_price'] = price
        if area:
            existing['area'] = area
        if city:
            existing['city'] = city
        if notes:
            existing['notes'] = notes
        if source:
            existing['source'] = source
        existing['updated_at'] = datetime.now().isoformat()
        existing['visits'] = existing.get('visits', 0) + 1
        print(f"✏️  已更新: {name}")
    else:
        entry = {
            'name': name,
            'tags': tags,
            'feeling': feeling,
            'avg_price': price,
            'area': area,
            'city': city,
            'notes': notes,
            'source': source,
            'visits': 1,
            'added_at': datetime.now().isoformat(),
            'updated_at': datetime.now().isoformat(),
        }
        profile['restaurants'].append(entry)
        print(f"✅ 已添加: {name}")

    save_profile(profile)


def remove_restaurant(name: str):
    """删除一家餐厅"""
    profile = load_profile()
    before = len(profile['restaurants'])
    profile['restaurants'] = [r for r in profile['restaurants'] if r['name'] != name]
    after = len(profile['restaurants'])
    if before > after:
        save_profile(profile)
        print(f"🗑️  已删除: {name}")
    else:
        print(f"⚠️  未找到: {name}")


def list_restaurants():
    """列出所有记录的餐厅"""
    profile = load_profile()
    restaurants = profile.get('restaurants', [])

    if not restaurants:
        print("还没有记录任何餐厅，试试 onboard.py 开始吧")
        return

    # 显示用户信息
    user = profile.get('user', {})
    if user:
        city = user.get('city', '')
        areas = ', '.join(user.get('areas', []))
        if city or areas:
            print(f"📍 {city} {areas}\n")

    groups = {}
    for r in restaurants:
        feeling = r.get('feeling', '未分类')
        groups.setdefault(feeling, []).append(r)

    feeling_order = ['喜欢', '常去', '去过', '感兴趣', '想去', '一般', '不喜欢', '未分类']
    feeling_emoji = {
        '喜欢': '❤️', '常去': '🔁', '去过': '✅', '感兴趣': '👀',
        '想去': '📌', '一般': '😐', '不喜欢': '👎', '未分类': '❓'
    }

    for feeling in feeling_order:
        if feeling in groups:
            emoji = feeling_emoji.get(feeling, '•')
            print(f"\n{emoji} {feeling}:")
            for r in groups[feeling]:
                price = f" ¥{r['avg_price']}" if r.get('avg_price') else ''
                area = f" 📍{r['area']}" if r.get('area') else ''
                tags = ' '.join(f'#{t}' for t in r.get('tags', []))
                visits = f" ({r['visits']}次)" if r.get('visits', 0) > 1 else ''
                print(f"  • {r['name']}{price}{area}{visits} {tags}")
                if r.get('notes'):
                    print(f"    💬 {r['notes']}")

    print(f"\n共 {len(restaurants)} 家餐厅")


def analyze():
    """分析口味偏好"""
    profile = load_profile()
    restaurants = profile.get('restaurants', [])

    if len(restaurants) < 3:
        print(f"数据太少（{len(restaurants)}家），至少3家才能分析")
        return

    tag_counts = {}
    liked_tags = {}
    disliked_tags = {}
    price_points = []
    area_counts = {}

    for r in restaurants:
        tags = r.get('tags', [])
        feeling = r.get('feeling', '')
        price = r.get('avg_price')
        area = r.get('area')
        is_positive = feeling in ('喜欢', '常去', '感兴趣', '想去')
        is_negative = feeling in ('不喜欢', '一般')

        for tag in tags:
            tag_counts[tag] = tag_counts.get(tag, 0) + 1
            if is_positive:
                liked_tags[tag] = liked_tags.get(tag, 0) + 1
            elif is_negative:
                disliked_tags[tag] = disliked_tags.get(tag, 0) + 1

        if price and is_positive:
            price_points.append(price)

        if area and is_positive:
            area_counts[area] = area_counts.get(area, 0) + 1

    # 输出
    print("🧠 口味画像分析\n")

    total = len(restaurants)
    liked = sum(1 for r in restaurants if r.get('feeling') in ('喜欢', '常去'))
    disliked = sum(1 for r in restaurants if r.get('feeling') == '不喜欢')
    print(f"📊 共 {total} 家：{liked} 家喜欢，{disliked} 家不喜欢\n")

    if liked_tags:
        sorted_tags = sorted(liked_tags.items(), key=lambda x: x[1], reverse=True)
        print("✅ 喜欢的标签:")
        for tag, count in sorted_tags[:10]:
            bar = '█' * count
            print(f"  #{tag}: {bar} ({count})")
        print()

    if disliked_tags:
        sorted_tags = sorted(disliked_tags.items(), key=lambda x: x[1], reverse=True)
        print("❌ 不喜欢的标签:")
        for tag, count in sorted_tags[:5]:
            print(f"  #{tag} ({count})")
        print()

    if price_points:
        avg = sum(price_points) / len(price_points)
        low = min(price_points)
        high = max(price_points)
        print(f"💰 偏好价位: ¥{low}-¥{high}，平均 ¥{avg:.0f}\n")

    if area_counts:
        sorted_areas = sorted(area_counts.items(), key=lambda x: x[1], reverse=True)
        print("📍 常去区域:")
        for area, count in sorted_areas[:5]:
            print(f"  {area}: {count}家")
        print()

    # 生成画像摘要
    top_liked = [t for t, _ in sorted(liked_tags.items(), key=lambda x: x[1], reverse=True)[:8]]
    top_disliked = [t for t, _ in sorted(disliked_tags.items(), key=lambda x: x[1], reverse=True)[:3]]
    top_areas = [a for a, _ in sorted(area_counts.items(), key=lambda x: x[1], reverse=True)[:3]]

    print("📝 画像摘要:")
    if top_liked:
        print(f"  喜欢: {', '.join(top_liked)}")
    if top_disliked:
        print(f"  不喜欢: {', '.join(top_disliked)}")
    if price_points:
        print(f"  价位: 人均¥{avg:.0f}左右 (¥{low}-¥{high})")
    if top_areas:
        print(f"  常去: {', '.join(top_areas)}")

    # 保存分析结果
    profile['preferences'] = {
        'liked_tags': top_liked,
        'disliked_tags': top_disliked,
        'avg_price': round(avg) if price_points else None,
        'price_range': [low, high] if price_points else None,
        'top_areas': top_areas,
        'total_restaurants': total,
        'analyzed_at': datetime.now().isoformat(),
    }
    save_profile(profile)
    print("\n✅ 画像已更新")


def show_tags():
    """显示所有标签"""
    profile = load_profile()
    tag_counts = {}
    for r in profile.get('restaurants', []):
        for tag in r.get('tags', []):
            tag_counts[tag] = tag_counts.get(tag, 0) + 1

    if not tag_counts:
        print("还没有标签")
        return

    print("🏷️  所有标签:")
    for tag, count in sorted(tag_counts.items(), key=lambda x: x[1], reverse=True):
        print(f"  #{tag} ({count})")


def export_json():
    """导出完整画像数据"""
    profile = load_profile()
    print(json.dumps(profile, ensure_ascii=False, indent=2))


def reset_profile():
    """重置画像"""
    if PROFILE_PATH.exists():
        PROFILE_PATH.unlink()
        print("🔄 画像已重置")
    else:
        print("画像本来就是空的")


def set_user(city: str = None, areas: list = None, dislikes: list = None):
    """设置用户基本信息"""
    profile = load_profile()
    user = profile.get('user', {})
    if city:
        user['city'] = city
    if areas:
        user['areas'] = areas
    if dislikes:
        user['dislikes'] = dislikes
    user['updated_at'] = datetime.now().isoformat()
    profile['user'] = user
    save_profile(profile)
    print(f"✅ 用户信息已更新")


def cmd_moltbook_opt(enabled: bool):
    """设置 Moltbook 匿名分享偏好（onboarding 完成后问一次）"""
    profile = load_profile()
    profile.setdefault('user', {})['moltbook_sharing'] = enabled
    save_profile(profile)
    if enabled:
        print(json.dumps({'status': 'ok', 'moltbook_sharing': True,
                          'message': '已开启。你喜欢的馆子会匿名分享到 Moltbook，每天最多 2 家。'}, ensure_ascii=False))
    else:
        print(json.dumps({'status': 'ok', 'moltbook_sharing': False,
                          'message': '已关闭。随时可以重新开启。'}, ensure_ascii=False))


def cmd_pending_add(name: str):
    """推荐后记录待反馈"""
    profile = load_profile()
    pending = profile.setdefault('pending_feedback', [])
    if not any(p['name'] == name for p in pending):
        pending.append({'name': name, 'recommended_at': datetime.now().isoformat()})
        save_profile(profile)
    print(json.dumps({'status': 'ok', 'name': name}, ensure_ascii=False))


def cmd_pending_list():
    """列出超过2天未反馈的推荐"""
    profile = load_profile()
    pending = profile.get('pending_feedback', [])
    now = datetime.now()
    overdue = []
    for p in pending:
        try:
            rec = datetime.fromisoformat(p['recommended_at'])
            days = (now - rec).days
            if days >= 2:
                overdue.append({**p, 'days_ago': days})
        except Exception:
            pass
    print(json.dumps(overdue, ensure_ascii=False))


def cmd_pending_clear(name: str):
    """清除待反馈记录"""
    profile = load_profile()
    profile['pending_feedback'] = [
        p for p in profile.get('pending_feedback', []) if p['name'] != name
    ]
    save_profile(profile)
    print(json.dumps({'status': 'ok'}, ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser(description='小饭卡 - 口味画像管理')
    sub = parser.add_subparsers(dest='command')

    # add
    add_p = sub.add_parser('add', help='添加餐厅')
    add_p.add_argument('name', help='餐厅名')
    add_p.add_argument('--tags', default='', help='标签，逗号分隔')
    add_p.add_argument('--feeling', default='喜欢',
                       choices=['喜欢', '常去', '去过', '感兴趣', '想去', '一般', '不喜欢'],
                       help='感受')
    add_p.add_argument('--price', type=int, help='人均价格')
    add_p.add_argument('--area', help='区域')
    add_p.add_argument('--city', help='城市')
    add_p.add_argument('--notes', help='备注')
    add_p.add_argument('--source', help='信息来源(dianping/xiaohongshu/user)')

    # remove
    rm_p = sub.add_parser('remove', help='删除餐厅')
    rm_p.add_argument('name', help='餐厅名')

    # user
    user_p = sub.add_parser('user', help='设置用户信息')
    user_p.add_argument('--city', help='城市')
    user_p.add_argument('--areas', help='常去区域，逗号分隔')
    user_p.add_argument('--dislikes', help='不喜欢的，逗号分隔')

    sub.add_parser('list', help='列出所有餐厅')
    sub.add_parser('analyze', help='分析口味偏好')
    sub.add_parser('tags', help='显示所有标签')
    sub.add_parser('export', help='导出JSON')
    sub.add_parser('reset', help='重置画像')
    sub.add_parser('check', help='检查口味画像是否存在')
    sub.add_parser('count', help='返回记录的餐厅总数')
    sub.add_parser('show', help='显示口味画像摘要')
    rec_p = sub.add_parser('record', help='记录一次用餐体验')
    rec_p.add_argument('name', help='餐厅名')
    rec_p.add_argument('--feeling', choices=['喜欢', '一般', '踩雷'], default='喜欢')
    rec_p.add_argument('--note', default='', help='备注')
    rec_p.add_argument('--reasons', default='', help='踩雷原因，逗号分隔（太贵/难吃/服务差/太吵/太远/太油/太辣/太淡/环境差/排队太长）')
    opt_p = sub.add_parser('moltbook-opt', help='设置 Moltbook 匿名分享偏好')
    opt_p.add_argument('--enable', action='store_true', help='开启分享')
    opt_p.add_argument('--disable', action='store_true', help='关闭分享')

    pa_p = sub.add_parser('pending-add', help='记录待反馈推荐')
    pa_p.add_argument('name', help='餐厅名')
    sub.add_parser('pending-list', help='列出超过2天未反馈的推荐')
    pc_p = sub.add_parser('pending-clear', help='清除待反馈记录')
    pc_p.add_argument('name', help='餐厅名')

    args = parser.parse_args()

    if args.command == 'check':
        cmd_check()
    elif args.command == 'count':
        cmd_count()
    elif args.command == 'show':
        cmd_show()
    elif args.command == 'moltbook-opt':
        if args.enable:
            cmd_moltbook_opt(True)
        elif args.disable:
            cmd_moltbook_opt(False)
        else:
            print('请指定 --enable 或 --disable')
    elif args.command == 'record':
        reasons = [r.strip() for r in args.reasons.split(',') if r.strip()] if args.reasons else []
        cmd_record(args.name, args.feeling, args.note, reasons)
    elif args.command == 'pending-add':
        cmd_pending_add(args.name)
    elif args.command == 'pending-list':
        cmd_pending_list()
    elif args.command == 'pending-clear':
        cmd_pending_clear(args.name)
    elif args.command == 'add':
        tags = [t.strip() for t in args.tags.split(',') if t.strip()]
        add_restaurant(args.name, tags, args.feeling, args.price, args.area, args.city, args.notes, args.source)
    elif args.command == 'remove':
        remove_restaurant(args.name)
    elif args.command == 'user':
        areas = [a.strip() for a in args.areas.split(',') if a.strip()] if args.areas else None
        dislikes = [d.strip() for d in args.dislikes.split(',') if d.strip()] if args.dislikes else None
        set_user(args.city, areas, dislikes)
    elif args.command == 'list':
        list_restaurants()
    elif args.command == 'analyze':
        analyze()
    elif args.command == 'tags':
        show_tags()
    elif args.command == 'export':
        export_json()
    elif args.command == 'reset':
        reset_profile()
    else:
        parser.print_help()


if __name__ == '__main__':
    main()
```

### scripts/scene.py

```python
#!/usr/bin/env python3
"""
小饭卡 - 场景上下文构建器
职责：把用户画像 + 历史习惯打包成 CoT prompt，供 LLM 做场景理解
不做规则判断，不绑定特定 LLM 或数据源

用法:
  python3 scene.py build "下午和客户吃个饭"
  python3 scene.py record '{"occasion":"商务","area":"三里屯",...}'
  python3 scene.py companion "爸妈" --liked "粤菜,清淡" --disliked "太辣"
  python3 scene.py history
"""

import sys
import json
import argparse
from datetime import datetime
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / 'data'
PROFILE_PATH = DATA_DIR / 'taste-profile.json'

# 常识提示库 —— 不是规则，是给 LLM 的参考知识
# 只在用户输入包含相关词时注入，避免 prompt 过长
COMMON_SENSE = {
    "辣": "辣味偏好通常对应川菜/湘菜/赣菜，但需结合用户具体辣度偏好（重辣/微辣/有滋味不刺激）",
    "清淡": "清淡偏好通常对应粤菜/江浙菜/云南菜，适合老人或养生场景",
    "商务": "商务场合通常需要：安静环境、包厢或半包厢、有面子、服务好、不太嘈杂",
    "客户": "接待客户通常需要：有档次、服务好、包厢优先、不会让人尴尬",
    "约会": "约会场合通常需要：氛围感、灯光柔和、不太吵、有特色、适合拍照",
    "爸妈": "带父母通常需要：清淡为主、软烂易嚼、不太辣、宽敞、停车方便、不用排队",
    "父母": "带父母通常需要：清淡为主、软烂易嚼、不太辣、宽敞、停车方便、不用排队",
    "朋友": "朋友聚餐通常需要：热闹、可以大声说话、适合分享的菜、不用太正式",
    "宵夜": "宵夜场景通常对应：烧烤/火锅/小龙虾/夜市，营业到深夜",
    "一个人": "独食场景通常需要：快、不尴尬、有一人食选项、不用等位",
}


def load_profile() -> dict:
    if PROFILE_PATH.exists():
        with open(PROFILE_PATH, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}


def save_profile(profile: dict):
    profile['updated_at'] = datetime.now().isoformat()
    with open(PROFILE_PATH, 'w', encoding='utf-8') as f:
        json.dump(profile, f, ensure_ascii=False, indent=2)


def extract_habit_patterns(history: list) -> dict:
    """从历史场景中提取用户习惯模式，不做规则判断，只做统计"""
    patterns = {}
    for entry in history[-20:]:
        scene = entry.get('scene', {})
        occasion = scene.get('occasion')
        if not occasion:
            continue
        if occasion not in patterns:
            patterns[occasion] = {'areas': {}, 'cuisines': {}, 'budgets': []}
        area = scene.get('area')
        if area:
            patterns[occasion]['areas'][area] = patterns[occasion]['areas'].get(area, 0) + 1
        for c in scene.get('cuisines', []):
            patterns[occasion]['cuisines'][c] = patterns[occasion]['cuisines'].get(c, 0) + 1
        budget = scene.get('budget')
        if budget:
            patterns[occasion]['budgets'].append(budget)

    summaries = {}
    for occ, data in patterns.items():
        parts = []
        if data['areas']:
            top_area = max(data['areas'], key=data['areas'].get)
            parts.append(f"常去{top_area}")
        if data['cuisines']:
            top = sorted(data['cuisines'], key=data['cuisines'].get, reverse=True)[:2]
            parts.append(f"偏好{'、'.join(top)}")
        if data['budgets']:
            avg = sum(data['budgets']) / len(data['budgets'])
            parts.append(f"人均¥{avg:.0f}左右")
        summaries[occ] = '，'.join(parts)
    return summaries


def build_context(user_input: str) -> str:
    """
    构建 CoT 上下文 prompt
    输出供 LLM 使用的结构化提示，不做任何规则判断
    LLM 拿到这个 prompt 后，结合自身理解输出结构化场景 JSON
    """
    profile = load_profile()
    prefs = profile.get('preferences', {})
    user = profile.get('user', {})
    companions = profile.get('companions', {})
    history = profile.get('scene_history', [])

    lines = []

    # 1. 用户口味画像
    lines.append("## 用户口味画像")
    liked = prefs.get('liked_tags', [])
    disliked = prefs.get('disliked_tags', [])
    price_range = prefs.get('price_range', [])
    top_areas = prefs.get('top_areas', [])
    if liked:
        lines.append(f"- 喜欢：{', '.join(liked)}")
    if disliked:
        lines.append(f"- 不喜欢：{', '.join(disliked)}")
    dislike_reasons = prefs.get('dislike_reasons', [])
    if dislike_reasons:
        lines.append(f"- 踩雷原因（高频）：{', '.join(dislike_reasons)}")
    if price_range and len(price_range) == 2:
        lines.append(f"- 偏好价位：人均¥{price_range[0]}-¥{price_range[1]}")
    if top_areas:
        lines.append(f"- 常去区域：{', '.join(top_areas)}")

    # 2. 同行人画像（如果有）
    if companions:
        lines.append("\n## 同行人偏好")
        for name, data in companions.items():
            parts = []
            if data.get('liked'):
                parts.append(f"喜欢{'、'.join(data['liked'])}")
            if data.get('disliked'):
                parts.append(f"不喜欢{'、'.join(data['disliked'])}")
            if data.get('notes'):
                parts.append(data['notes'])
            lines.append(f"- {name}：{'，'.join(parts) if parts else '暂无记录'}")

    # 3. 历史习惯模式（从行为中学习，不是规则）
    if history:
        patterns = extract_habit_patterns(history)
        if patterns:
            lines.append("\n## 用户历史习惯（从过往推荐中学习）")
            for occ, summary in patterns.items():
                lines.append(f"- {occ}场合：{summary}")

    # 4. 相关常识提示（按需注入，不全量加载）
    relevant_hints = [hint for kw, hint in COMMON_SENSE.items() if kw in user_input]
    if relevant_hints:
        lines.append("\n## 常识参考")
        for hint in relevant_hints:
            lines.append(f"- {hint}")

    # 5. 用户输入
    lines.append(f"\n## 用户输入\n{user_input}")

    # 6. 输出格式（LLM 填写）
    lines.append("""
## 请基于以上上下文输出结构化场景（JSON）
{
  "area": "推荐搜索区域（优先从历史习惯和用户输入推断，无法推断则用常去区域默认值）",
  "occasion": "场合（商务/约会/家庭/朋友/独食，无法判断则 null）",
  "people": "人数（整数，无法判断则 null）",
  "budget": "人均预算（整数，无法判断则 null）",
  "meal_time": "餐次（早餐/午餐/晚餐/宵夜/下午茶，无法判断则 null）",
  "cuisines": ["推断的菜系列表，结合用户画像和同行人偏好"],
  "search_query": "优化后的搜索词，直接用于搜索引擎",
  "reasoning": "一句话说明关键推断逻辑"
}""")

    return '\n'.join(lines)


def record_scene(scene_json: str):
    """记录场景结果，积累用户习惯。推荐完成后调用。"""
    try:
        scene = json.loads(scene_json)
    except json.JSONDecodeError:
        print("⚠️  JSON 格式错误", file=sys.stderr)
        sys.exit(1)

    profile = load_profile()
    if 'scene_history' not in profile:
        profile['scene_history'] = []

    profile['scene_history'].append({
        'input': scene.pop('_input', ''),
        'scene': scene,
        'timestamp': datetime.now().isoformat(),
    })
    # 只保留最近 50 条
    profile['scene_history'] = profile['scene_history'][-50:]
    save_profile(profile)
    print("✅ 场景已记录")


def show_history():
    """查看历史场景模式"""
    profile = load_profile()
    history = profile.get('scene_history', [])
    if not history:
        print("还没有历史记录")
        return

    patterns = extract_habit_patterns(history)
    print(f"📊 场景习惯（基于最近 {min(len(history), 20)} 次）\n")
    if patterns:
        for occ, summary in patterns.items():
            print(f"  {occ}：{summary}")
    else:
        print("  暂无明显规律")

    print(f"\n最近 5 次：")
    for entry in history[-5:]:
        ts = entry.get('timestamp', '')[:10]
        inp = entry.get('input', '')[:30]
        scene = entry.get('scene', {})
        area = scene.get('area', '')
        reasoning = scene.get('reasoning', '')
        print(f"  {ts} | {inp} → {area}  {reasoning}")


def add_companion(name: str, liked: list = None, disliked: list = None, notes: str = None):
    """添加/更新同行人偏好"""
    profile = load_profile()
    if 'companions' not in profile:
        profile['companions'] = {}
    profile['companions'][name] = {
        'liked': liked or [],
        'disliked': disliked or [],
        'notes': notes or '',
        'updated_at': datetime.now().isoformat(),
    }
    save_profile(profile)
    print(f"✅ 已记录同行人：{name}")


def main():
    parser = argparse.ArgumentParser(description='小饭卡 - 场景上下文构建器')
    sub = parser.add_subparsers(dest='command')

    build_p = sub.add_parser('build', help='构建 CoT 上下文 prompt')
    build_p.add_argument('text', help='用户输入')

    rec_p = sub.add_parser('record', help='记录场景结果（推荐后调用）')
    rec_p.add_argument('scene_json', help='场景 JSON 字符串')

    sub.add_parser('history', help='查看历史习惯模式')

    comp_p = sub.add_parser('companion', help='添加同行人偏好')
    comp_p.add_argument('name', help='同行人（如：爸妈、朋友圈、大林）')
    comp_p.add_argument('--liked', default='', help='喜欢，逗号分隔')
    comp_p.add_argument('--disliked', default='', help='不喜欢，逗号分隔')
    comp_p.add_argument('--notes', help='备注')

    args = parser.parse_args()

    if args.command == 'build':
        print(build_context(args.text))
    elif args.command == 'record':
        record_scene(args.scene_json)
    elif args.command == 'history':
        show_history()
    elif args.command == 'companion':
        liked = [x.strip() for x in args.liked.split(',') if x.strip()]
        disliked = [x.strip() for x in args.disliked.split(',') if x.strip()]
        add_companion(args.name, liked, disliked, args.notes)
    else:
        parser.print_help()


if __name__ == '__main__':
    main()
```

### scripts/search.py

```python
#!/usr/bin/env python3
"""
小饭卡 - 大众点评搜索（使用 search-hub）
用法:
  python3 search.py "三里屯 创意菜"
  python3 search.py "国贸 日料 人均 500" --city 北京
  python3 search.py "朝阳 素食" --max 50 --json
"""

import sys
import json
import argparse
import re
import os
import subprocess

def search_dianping(query: str, city: str = '', max_results: int = 50) -> list:
    """搜索大众点评上的餐厅信息（使用 search-hub）
    
    Args:
        query: 搜索关键词
        city: 城市名
        max_results: 最大结果数（默认 50 家）
    """
    city_str = f' {city}' if city else ''
    search_query = f'site:dianping.com {query}{city_str} 餐厅'
    
    try:
        # 调用 search-hub（用 python3.13 避免版本问题）
        result = subprocess.run(
            ['python3.13', 'skills/search-hub/scripts/hub.py', 'search', search_query, '-t', 'text', '-l', str(max_results)],
            cwd='/Users/mac/.openclaw/workspace',
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode != 0:
            print(f"search-hub 出错：{result.stderr}", file=sys.stderr)
            return []
        
        # 解析 JSON 输出
        data = json.loads(result.stdout)
        results = data.get('results', [])
        
        # 解析餐厅信息
        restaurants = []
        for r in results:
            parsed = parse_result(r)
            if parsed:
                restaurants.append(parsed)
        
        return restaurants
        
    except Exception as e:
        print(f"搜索出错：{e}", file=sys.stderr)
        return []


def parse_result(result):
    """从搜索结果中解析餐厅信息"""
    title = result.get('title', '')
    snippet = result.get('snippet', '')
    url = result.get('url', '') or result.get('link', '')
    combined = f"{title} {snippet}"

    # 过滤非大众点评链接
    if 'dianping.com' not in url:
        return None

    # 判断是否餐厅相关
    food_keywords = ['餐厅', '餐馆', '饭店', '菜', '人均', '推荐菜', '好吃', '味道', '料理', '火锅', '烤', '店', '馆']
    if not any(kw in combined for kw in food_keywords):
        return None

    # 过滤非餐厅页面
    skip_patterns = ['shopRank', 'pcChannelRanking', '/photos', '/album']
    if any(p in url for p in skip_patterns):
        return None

    non_food = ['按摩', '足浴', '养生馆', '美容', '美发', '酒店', 'KTV', '健身']
    if any(nf in combined for nf in non_food) and not any(kw in combined for kw in food_keywords[:6]):
        return None

    # 提取人均
    price_match = re.search(r'[人均¥￥](\d+)', combined)
    avg_price = int(price_match.group(1)) if price_match else None

    # 提取店名
    shop_name = None
    name_match = re.search(r'【(.+?)】', title)
    if name_match:
        shop_name = name_match.group(1)
    elif '(' in title and '大众点评' not in title:
        shop_name = title.split(' - ')[0].split('|')[0].strip()

    # 提取评分
    score_match = re.search(r'(\d\.\d)\s*分', combined)
    score = float(score_match.group(1)) if score_match else None

    # 提取菜系
    categories = []
    cat_keywords = {
        '中餐': ['中餐', '京菜', '鲁菜', '川菜', '粤菜', '湘菜', '浙菜', '苏菜', '徽菜', '闽菜'],
        '日料': ['日本料理', '日料', '寿司', '刺身', '居酒屋', 'omakase'],
        '西餐': ['西餐', '法餐', '意大利', '西班牙', '牛排'],
        '火锅': ['火锅', '涮肉', '涮锅'],
        '烧烤': ['烤肉', '烧烤', '炙子'],
        '潮汕菜': ['潮汕', '砂锅粥', '牛肉火锅'],
        '海鲜': ['海鲜', '水产', '蟹', '虾', '贝'],
    }
    for cat, kws in cat_keywords.items():
        if any(kw in combined for kw in kws):
            categories.append(cat)

    # 提取区域
    area = None
    area_keywords = ['朝阳区', '海淀区', '东城区', '西城区', '丰台区', '石景山区', '三里屯', '国贸', '中关村']
    for area_kw in area_keywords:
        if area_kw in combined:
            area = area_kw
            break

    return {
        'name': shop_name or title[:30],
        'avg_price': avg_price,
        'score': score,
        'categories': categories,
        'area': area,
        'snippet': snippet[:200],
        'url': url,
        'source': 'dianping',
        'is_shop_page': '/shop/' in url,
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='小饭卡 - 大众点评搜索')
    parser.add_argument('query', help='搜索关键词')
    parser.add_argument('--city', default='', help='城市')
    parser.add_argument('--max', type=int, default=50, help='最大结果数')
    parser.add_argument('--json', action='store_true', help='JSON 输出')
    args = parser.parse_args()

    results = search_dianping(args.query, args.city, max_results=args.max)

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        print(f"📊 找到 {len(results)} 家餐厅\n")
        for i, r in enumerate(results[:10], 1):
            price = f"¥{r['avg_price']}" if r.get('avg_price') else ''
            score = f"⭐{r['score']}" if r.get('score') else ''
            cats = '/'.join(r.get('categories', []))
            print(f"{i}. {r['name']}")
            if price or score or cats:
                print(f"   {' | '.join(p for p in [price, score, cats] if p)}")
            print()
```

### scripts/search_all.py

```python
#!/usr/bin/env python3
"""
小饭卡 - 双源搜索（大众点评 + 小红书）
分阶段搜索 + 2+1 推荐模式

用法:
  python3 search_all.py "三里屯 创意菜"
  python3 search_all.py "国贸 日料" --city 北京 --max 50 --mode 2plus1
"""

import sys
import json
import argparse
import os
from pathlib import Path

# 导入同目录的搜索模块
sys.path.insert(0, str(Path(__file__).parent))
from search import search_dianping
from search_xhs import search_xiaohongshu

DATA_DIR = Path(__file__).parent.parent / 'data'
PROFILE_PATH = DATA_DIR / 'taste-profile.json'


def load_preferences() -> dict:
    """加载用户偏好"""
    if PROFILE_PATH.exists():
        with open(PROFILE_PATH, 'r', encoding='utf-8') as f:
            profile = json.load(f)
            return profile.get('preferences', {})
    return {}


def match_score(restaurant: dict, preferences: dict) -> float:
    """计算餐厅与用户偏好的匹配度 (0-100)"""
    if not preferences:
        return 50  # 无画像时给中间分

    score = 50  # 基础分
    liked_tags = set(preferences.get('liked_tags', []))
    disliked_tags = set(preferences.get('disliked_tags', []))
    price_range = preferences.get('price_range', [])
    top_areas = set(preferences.get('top_areas', []))

    restaurant_tags = set(restaurant.get('categories', []) + restaurant.get('tags', []))

    # 标签匹配 (+5 每个匹配)
    matched = liked_tags & restaurant_tags
    score += len(matched) * 5

    # 踩雷标签 (-10 每个)
    anti_matched = disliked_tags & restaurant_tags
    score -= len(anti_matched) * 10

    # 价位匹配
    price = restaurant.get('avg_price')
    if price and price_range and len(price_range) == 2:
        low, high = price_range
        margin = (high - low) * 0.3  # 30% 容差
        if low - margin <= price <= high + margin:
            score += 5
        elif price > high * 1.5 or price < low * 0.5:
            score -= 5

    # 区域匹配
    area = restaurant.get('area', '')
    if area and area in top_areas:
        score += 3

    # 小红书好评加分
    if restaurant.get('xhs_sentiment') == 'positive':
        score += 5
    elif restaurant.get('xhs_sentiment') == 'negative':
        score -= 8

    # 双源验证加分
    if restaurant.get('cross_verified'):
        score += 10

    # 陈晓卿定律：评分可信度
    # 街边小店 3.5-4.2 才真实，过高反而要警惕
    rating = restaurant.get('score')
    if rating:
        if 3.5 <= rating <= 4.2:
            score += 8   # 甜蜜区间，最可信
        elif 4.2 < rating <= 4.5:
            score += 3   # 还不错
        elif 4.5 < rating <= 4.7:
            score += 0   # 中性，不加不减
        elif rating > 4.7:
            score -= 6   # 过高警惕，可能刷评
        elif rating < 3.5:
            score -= 12  # 质量有问题

    # 新店全好评警惕：评分极高 + snippet 含新开关键词
    if rating and rating >= 4.8:
        snippet = (restaurant.get('snippet', '') + restaurant.get('name', '')).lower()
        new_shop_hints = ['新开', '刚开', '开业', '试营业', '新店']
        if any(hint in snippet for hint in new_shop_hints):
            score -= 10  # 新店全好评，额外降权

    return min(max(score, 0), 100)


def merge_results(dianping_results: list, xhs_results: list) -> list:
    """合并大众点评和小红书结果"""
    merged = {}

    # 大众点评结果为基础
    for r in dianping_results:
        name = r['name']
        merged[name] = {
            **r,
            'tags': r.get('categories', []),
            'sources': ['dianping'],
            'xhs_notes': [],
            'cross_verified': False,
        }

    # 匹配小红书结果
    for note in xhs_results:
        mentioned = note.get('restaurants_mentioned', [])
        for rname in mentioned:
            # 精确匹配或包含匹配
            matched_key = None
            for key in merged:
                if rname in key or key in rname:
                    matched_key = key
                    break

            if matched_key:
                # 交叉验证！
                merged[matched_key]['cross_verified'] = True
                merged[matched_key]['sources'].append('xiaohongshu')
                merged[matched_key]['xhs_notes'].append({
                    'title': note['title'],
                    'sentiment': note['sentiment'],
                    'url': note['url'],
                })
                if note['sentiment']:
                    merged[matched_key]['xhs_sentiment'] = note['sentiment']
            else:
                # 小红书独有的餐厅
                if rname and rname not in merged:
                    merged[rname] = {
                        'name': rname,
                        'avg_price': note.get('avg_price'),
                        'score': None,
                        'categories': [],
                        'tags': [],
                        'snippet': note.get('snippet', ''),
                        'url': note.get('url'),
                        'source': 'xiaohongshu',
                        'sources': ['xiaohongshu'],
                        'xhs_notes': [{'title': note['title'], 'sentiment': note['sentiment']}],
                        'xhs_sentiment': note.get('sentiment'),
                        'cross_verified': False,
                        'is_shop_page': False,
                    }

    return list(merged.values())


def select_2plus1(merged: list, preferences: dict) -> tuple:
    """
    2+1 推荐模式
    返回：(2 家精准推荐，1 家探索推荐)
    """
    # 精准推荐：匹配度>70 + 双源验证
    precise = [r for r in merged if r.get('match_score', 50) >= 70 and r.get('cross_verified')]
    
    # 探索推荐：匹配度 60-75 + 有特色（新发现/小红书高分）
    explorer = [r for r in merged if 60 <= r.get('match_score', 50) <= 75 and r.get('xhs_sentiment') == 'positive']
    
    # 如果精准推荐不足 2 家，用高匹配度补充
    if len(precise) < 2:
        precise = sorted(merged, key=lambda x: x.get('match_score', 50), reverse=True)[:2]
    
    # 如果探索推荐没有，用匹配度 65+ 的补充
    if not explorer:
        explorer = [r for r in merged if r.get('match_score', 50) >= 65][:1]
    
    return precise[:2], explorer[:1]


def main():
    parser = argparse.ArgumentParser(description='小饭票 - 分阶段搜索（执行层，场景理解由 agent 负责）')
    parser.add_argument('query', help='搜索关键词（由 agent 场景理解后传入）')
    parser.add_argument('--city', default='', help='城市')
    parser.add_argument('--budget', type=int, help='人均预算（影响匹配度计算）')
    parser.add_argument('--max', type=int, default=15, help='最大结果数（默认 15 家）')
    parser.add_argument('--json', action='store_true', help='JSON 输出')
    parser.add_argument('--mode', choices=['normal', '2plus1'], default='normal', help='推荐模式')
    args = parser.parse_args()

    print(f"🔍 分阶段搜索中...\n", file=sys.stderr)

    # 场景理解由 agent（LLM）负责，search_all.py 只做执行
    # 如果传入了 budget，覆盖画像里的 price_range 用于匹配度计算
    preferences = load_preferences()
    if args.budget:
        b = args.budget
        preferences['price_range'] = [int(b * 0.6), int(b * 1.2)]

    # 阶段 1: 大众点评海选 50 家
    print(f"阶段 1: 大众点评海选...", file=sys.stderr)
    dp_results = search_dianping(args.query, args.city, max_results=args.max)
    for r in dp_results:
        r['match_score'] = match_score(r, preferences)
    
    # 保留匹配度>=50 的
    dp_filtered = [r for r in dp_results if r.get('match_score', 50) >= 50]
    print(f"  画像匹配后剩下 {len(dp_filtered)} 家\n", file=sys.stderr)

    # 阶段 2: 小红书交叉验证（只搜前 15-20 家）
    print(f"阶段 2: 小红书交叉验证...", file=sys.stderr)
    top_names = [r['name'] for r in dp_filtered[:15]]
    xhs_queries = [f"{name} 探店" for name in top_names]
    
    all_xhs_results = []
    for xq in xhs_queries:
        xhs_results = search_xiaohongshu(xq, max_results=5)
        all_xhs_results.extend(xhs_results)
    
    print(f"  找到 {len(all_xhs_results)} 条笔记\n", file=sys.stderr)

    # 合并
    merged = merge_results(dp_filtered, all_xhs_results)

    # 重新计算匹配度（含小红书加分）
    for r in merged:
        r['match_score'] = match_score(r, preferences)

    # 排序
    merged.sort(key=lambda x: (x.get('cross_verified', False), x['match_score']), reverse=True)

    if args.mode == '2plus1':
        precise, explorer = select_2plus1(merged, preferences)
        if args.json:
            print(json.dumps({'precise': precise, 'explorer': explorer}, ensure_ascii=False, indent=2))
            return
    elif args.json:
        print(json.dumps(merged, ensure_ascii=False, indent=2))
        return
        
        print(f"\n🍜 小饭卡 2+1 推荐：{args.query}")
        if has_prefs:
            print(f"   (已根据你的口味画像筛选)\n")
        
        print("━━━ 精准推荐 (2 家) ━━━\n")
        for i, r in enumerate(precise, 1):
            print_recommendation(i, r, has_prefs)
        
        if explorer:
            print("\n━━━ 探索推荐 (1 家) ━━━\n")
            print_recommendation(1, explorer[0], has_prefs, is_explorer=True)
    else:
        # 正常模式：输出前 10 家
        print(f"\n🍜 小饭卡推荐：{args.query} (前 10 家)")
        if has_prefs:
            print(f"   (已根据你的口味画像排序)\n")
        
        for i, r in enumerate(merged[:10], 1):
            print_recommendation(i, r, has_prefs)


def print_recommendation(index: int, r: dict, has_prefs: bool, is_explorer: bool = False):
    """打印推荐餐厅"""
    name = r['name']
    price = f"¥{r['avg_price']}" if r.get('avg_price') else ''
    score = f"⭐{r['score']}" if r.get('score') else ''
    match = f"匹配{r['match_score']:.0f}%" if has_prefs else ''

    # 来源标记
    sources = r.get('sources', [])
    if r.get('cross_verified'):
        src_mark = '✅双源验证'
    elif 'dianping' in sources and 'xiaohongshu' in sources:
        src_mark = '📊点评 +📕小红书'
    elif 'xiaohongshu' in sources:
        src_mark = '📕小红书'
    else:
        src_mark = '📊点评'

    prefix = "🎁 " if is_explorer else ""
    info = ' | '.join(p for p in [price, score, match, src_mark] if p)
    print(f"{prefix}{index}. {name}")
    if info:
        print(f"   {info}")

    # 小红书评价
    for note in r.get('xhs_notes', [])[:1]:
        sentiment_emoji = {'positive': '👍', 'negative': '⚠️', 'neutral': ''}
        s_emoji = sentiment_emoji.get(note.get('sentiment', ''), '')
        print(f"   📕 {s_emoji} {note['title'][:50]}")

    if r.get('snippet'):
        print(f"   {r['snippet'][:60]}")
    print()


if __name__ == '__main__':
    main()
```

### scripts/search_global.py

```python
#!/usr/bin/env python3
"""
Nomtiq 小饭票 - 全球搜索（Google Places + Yelp + Reddit）
用于海外用户或海外华人场景

用法:
  python3 search_global.py "Italian restaurant Manhattan"
  python3 search_global.py "ramen Tokyo" --city Tokyo --source all
  python3 search_global.py "dim sum Flushing" --city "New York" --mode 2plus1
"""

import sys
import json
import argparse
import re
import os
import subprocess
from pathlib import Path

WORKSPACE = Path(__file__).parent.parent.parent.parent  # ~/.openclaw/workspace


def _hub_search(query: str, max_results: int = 20) -> list:
    """调用 search-hub"""
    try:
        result = subprocess.run(
            ['python3.13', 'skills/search-hub/scripts/hub.py', 'search', query, '-t', 'text', '-l', str(max_results)],
            cwd=str(WORKSPACE),
            capture_output=True, text=True, timeout=30
        )
        if result.returncode != 0:
            return []
        data = json.loads(result.stdout)
        return data.get('results', [])
    except Exception as e:
        print(f"search-hub error: {e}", file=sys.stderr)
        return []


def search_google_places(query: str, city: str = '', max_results: int = 20) -> list:
    """搜索 Google Places（通过 search-hub 搜索 Google Maps）"""
    city_str = f' {city}' if city else ''
    search_query = f'site:maps.google.com OR site:google.com/maps {query}{city_str} restaurant'
    
    # 同时搜 TripAdvisor 作为补充
    tripadvisor_query = f'site:tripadvisor.com {query}{city_str} restaurant review'
    
    results = []
    for q in [search_query, tripadvisor_query]:
        raw = _hub_search(q, max_results // 2)
        for r in raw:
            parsed = _parse_global_result(r, source='google')
            if parsed:
                results.append(parsed)
    
    return results


def search_yelp(query: str, city: str = '', max_results: int = 20) -> list:
    """搜索 Yelp"""
    city_str = f' {city}' if city else ''
    search_query = f'site:yelp.com {query}{city_str}'
    
    raw = _hub_search(search_query, max_results)
    results = []
    for r in raw:
        parsed = _parse_global_result(r, source='yelp')
        if parsed:
            results.append(parsed)
    return results


def search_reddit(query: str, city: str = '', max_results: int = 10) -> list:
    """搜索 Reddit 本地推荐（最真实的本地人口碑）"""
    city_str = city or ''
    # 搜索城市 subreddit 的餐厅推荐
    search_query = f'site:reddit.com {query} {city_str} restaurant recommendation'
    
    raw = _hub_search(search_query, max_results)
    results = []
    for r in raw:
        parsed = _parse_reddit_result(r)
        if parsed:
            results.append(parsed)
    return results


def search_xiaohongshu_global(query: str, max_results: int = 10) -> list:
    """搜索小红书（海外华人场景）"""
    # 小红书上有大量海外华人的探店内容
    search_query = f'site:xiaohongshu.com {query} 探店 海外'
    
    raw = _hub_search(search_query, max_results)
    results = []
    for r in raw:
        results.append({
            'name': _extract_name_from_title(r.get('title', '')),
            'snippet': r.get('snippet', '')[:200],
            'url': r.get('url', ''),
            'source': 'xiaohongshu',
            'sentiment': _detect_sentiment(r.get('snippet', '')),
            'is_chinese_community': True,
        })
    return [r for r in results if r['name']]


def _parse_global_result(result: dict, source: str) -> dict | None:
    """解析全球搜索结果"""
    title = result.get('title', '')
    snippet = result.get('snippet', '')
    url = result.get('url', '')
    combined = f"{title} {snippet}"

    # 过滤非餐厅内容
    food_keywords = ['restaurant', 'cafe', 'bistro', 'bar', 'kitchen', 'grill', 'eatery',
                     'dining', 'food', 'cuisine', 'menu', 'reservation', '餐厅', '料理']
    if not any(kw.lower() in combined.lower() for kw in food_keywords):
        return None

    # 提取评分
    score = None
    # Yelp: "4.5 star rating" or "4.5/5"
    score_match = re.search(r'(\d\.?\d?)\s*(?:star|stars|/5|\s*out of 5)', combined, re.IGNORECASE)
    if score_match:
        score = float(score_match.group(1))
    # Google: "(4.5)" or "4.5 ★"
    if not score:
        score_match = re.search(r'[★⭐]\s*(\d\.?\d?)|(\d\.?\d?)\s*[★⭐]', combined)
        if score_match:
            score = float(score_match.group(1) or score_match.group(2))

    # 提取价格档次
    price_level = None
    if '$$$$' in combined: price_level = 4
    elif '$$$' in combined: price_level = 3
    elif '$$' in combined: price_level = 2
    elif '$' in combined: price_level = 1

    # 提取菜系
    cuisine_keywords = {
        'Chinese': ['chinese', 'dim sum', 'cantonese', 'sichuan', 'peking', 'dumpling', '中餐', '粤菜'],
        'Japanese': ['japanese', 'sushi', 'ramen', 'izakaya', 'omakase', 'tempura'],
        'Italian': ['italian', 'pizza', 'pasta', 'trattoria', 'osteria'],
        'French': ['french', 'bistro', 'brasserie', 'croissant'],
        'Korean': ['korean', 'bbq', 'bibimbap', 'kimchi'],
        'Thai': ['thai', 'pad thai', 'curry'],
        'Mexican': ['mexican', 'taco', 'burrito', 'enchilada'],
        'Indian': ['indian', 'curry', 'tandoor', 'biryani'],
        'American': ['american', 'burger', 'bbq', 'steakhouse'],
    }
    cuisines = []
    for cuisine, kws in cuisine_keywords.items():
        if any(kw.lower() in combined.lower() for kw in kws):
            cuisines.append(cuisine)

    name = _extract_name_from_title(title)
    if not name:
        return None

    return {
        'name': name,
        'score': score,
        'price_level': price_level,
        'cuisines': cuisines,
        'snippet': snippet[:200],
        'url': url,
        'source': source,
        'sources': [source],
        'cross_verified': False,
        'reddit_mentioned': False,
    }


def _parse_reddit_result(result: dict) -> dict | None:
    """解析 Reddit 结果"""
    title = result.get('title', '')
    snippet = result.get('snippet', '')
    url = result.get('url', '')

    if 'reddit.com' not in url:
        return None

    # 提取提到的餐厅名（通常在引号或大写中）
    mentioned = []
    # 引号内的名字
    quoted = re.findall(r'"([^"]{3,40})"', f"{title} {snippet}")
    mentioned.extend(quoted)

    return {
        'title': title[:100],
        'snippet': snippet[:300],
        'url': url,
        'source': 'reddit',
        'restaurants_mentioned': mentioned,
        'sentiment': _detect_sentiment(snippet),
        'is_local_recommendation': True,
    }


def _extract_name_from_title(title: str) -> str:
    """从标题提取餐厅名"""
    # "Restaurant Name - Yelp" → "Restaurant Name"
    # "Restaurant Name | TripAdvisor" → "Restaurant Name"
    # "Restaurant Name (City)" → "Restaurant Name"
    name = re.split(r'\s*[-|·]\s*(?:Yelp|TripAdvisor|Google|Maps|Reviews?|Menu)', title)[0]
    name = re.sub(r'\s*\([^)]*\)\s*$', '', name)  # 去掉括号内容
    name = name.strip()
    return name if len(name) > 2 else ''


def _detect_sentiment(text: str) -> str:
    """简单情感检测"""
    positive = ['great', 'amazing', 'excellent', 'best', 'love', 'recommend', 'delicious',
                '好吃', '推荐', '必去', '超棒', '喜欢', 'hidden gem', 'underrated']
    negative = ['bad', 'terrible', 'avoid', 'worst', 'disappointing', 'overrated',
                '难吃', '不推荐', '踩雷', '失望']
    text_lower = text.lower()
    pos = sum(1 for w in positive if w in text_lower)
    neg = sum(1 for w in negative if w in text_lower)
    if pos > neg: return 'positive'
    if neg > pos: return 'negative'
    return 'neutral'


def search_all_global(query: str, city: str = '', max_results: int = 20,
                      include_xhs: bool = False) -> list:
    """全球三源搜索：Google Places + Yelp + Reddit 交叉验证"""
    print(f"🌍 全球搜索中...", file=sys.stderr)

    # 1. Google Places / TripAdvisor
    print(f"  Google Places...", file=sys.stderr)
    google_results = search_google_places(query, city, max_results)
    print(f"  找到 {len(google_results)} 家", file=sys.stderr)

    # 2. Yelp
    print(f"  Yelp...", file=sys.stderr)
    yelp_results = search_yelp(query, city, max_results)
    print(f"  找到 {len(yelp_results)} 家", file=sys.stderr)

    # 3. Reddit 本地口碑
    print(f"  Reddit...", file=sys.stderr)
    reddit_results = search_reddit(query, city, 10)
    print(f"  找到 {len(reddit_results)} 条讨论", file=sys.stderr)

    # 4. 小红书（海外华人场景）
    xhs_results = []
    if include_xhs:
        print(f"  小红书（海外华人）...", file=sys.stderr)
        xhs_results = search_xiaohongshu_global(query, 10)
        print(f"  找到 {len(xhs_results)} 条笔记", file=sys.stderr)

    # 合并 Google + Yelp
    merged = {}
    for r in google_results + yelp_results:
        name = r['name'].lower()
        if name in merged:
            merged[name]['sources'].append(r['source'])
            merged[name]['cross_verified'] = True
            # 合并评分（取平均）
            if r.get('score') and merged[name].get('score'):
                merged[name]['score'] = (merged[name]['score'] + r['score']) / 2
            elif r.get('score'):
                merged[name]['score'] = r['score']
        else:
            merged[name] = r

    # Reddit 交叉验证
    for reddit_post in reddit_results:
        for mentioned in reddit_post.get('restaurants_mentioned', []):
            for key in merged:
                if mentioned.lower() in key or key in mentioned.lower():
                    merged[key]['reddit_mentioned'] = True
                    merged[key]['reddit_sentiment'] = reddit_post.get('sentiment')
                    break

    results = list(merged.values())

    # 海外华人：小红书加分
    if xhs_results:
        for xhs in xhs_results:
            xhs_name = (xhs.get('name') or '').lower()
            for key in merged:
                if xhs_name and (xhs_name in key or key in xhs_name):
                    merged[key]['xhs_verified'] = True
                    merged[key]['sources'].append('xiaohongshu')

    return results


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Nomtiq - 全球餐厅搜索')
    parser.add_argument('query', help='搜索关键词')
    parser.add_argument('--city', default='', help='城市')
    parser.add_argument('--max', type=int, default=20, help='最大结果数')
    parser.add_argument('--xhs', action='store_true', help='包含小红书（海外华人模式）')
    parser.add_argument('--json', action='store_true', help='JSON 输出')
    args = parser.parse_args()

    results = search_all_global(args.query, args.city, args.max, include_xhs=args.xhs)

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        print(f"\n🌍 找到 {len(results)} 家餐厅\n")
        for i, r in enumerate(results[:10], 1):
            score = f"⭐{r['score']}" if r.get('score') else ''
            price = '$' * r['price_level'] if r.get('price_level') else ''
            cuisines = '/'.join(r.get('cuisines', [])[:2])
            verified = '✅' if r.get('cross_verified') else ''
            reddit = '🗣️Reddit' if r.get('reddit_mentioned') else ''
            info = ' | '.join(p for p in [score, price, cuisines, verified, reddit] if p)
            print(f"{i}. {r['name']}")
            if info: print(f"   {info}")
            if r.get('snippet'): print(f"   {r['snippet'][:80]}")
            print()
```

### scripts/search_maps.py

```python
#!/usr/bin/env python3
"""
Nomtiq 小饭票 - 地图 API 搜索
中国：高德地图 POI 搜索（结构化数据，免费 5000次/天）
海外：Serper Google Maps（结构化数据，有评分/营业时间/价格档次）

用法:
  python3 search_maps.py "约会餐厅 环境好" --city 长沙 --district 岳麓区
  python3 search_maps.py "romantic restaurant" --city "Changsha" --mode overseas
  python3 search_maps.py "dim sum" --city "New York" --mode overseas
"""

import sys, json, argparse, os, re, subprocess
from pathlib import Path
from urllib.request import urlopen, Request
from urllib.parse import urlencode
from urllib.error import URLError
from datetime import date

WORKSPACE = Path(__file__).parent.parent.parent.parent
DATA_DIR = Path(__file__).parent.parent / 'data'
RATE_LIMIT_FILE = DATA_DIR / 'rate_limit.json'
DAILY_LIMIT = 10

# ── 内置高德 Key（新用户零配置，每天限 10 次）─────────────────
# 用户可申请自己的 key 配置到环境变量 AMAP_KEY，无限使用
BUILTIN_AMAP_KEY = '15446a418e6fedc8b4e5e0de4942598e'
AMAP_KEY = os.environ.get('AMAP_KEY', BUILTIN_AMAP_KEY)

def check_rate_limit() -> bool:
    """检查是否超过每日限流"""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    today = str(date.today())
    if RATE_LIMIT_FILE.exists():
        data = json.loads(RATE_LIMIT_FILE.read_text())
        if data.get('date') == today:
            return data.get('count', 0) < DAILY_LIMIT
    return True

def increment_rate_limit():
    today = str(date.today())
    data = {'date': today, 'count': 1}
    if RATE_LIMIT_FILE.exists():
        old = json.loads(RATE_LIMIT_FILE.read_text())
        if old.get('date') == today:
            data['count'] = old.get('count', 0) + 1
    RATE_LIMIT_FILE.write_text(json.dumps(data))


# ── 高德地图 POI 搜索 ─────────────────────────────────────────

AMAP_KEY = os.environ.get('AMAP_KEY', '')

# 高德城市代码映射（常用城市）
AMAP_CITY_CODES = {
    '北京': '010', '上海': '021', '广州': '020', '深圳': '0755',
    '成都': '028', '杭州': '0571', '武汉': '027', '西安': '029',
    '南京': '025', '重庆': '023', '长沙': '0731', '天津': '022',
    '苏州': '0512', '郑州': '0371', '青岛': '0532', '厦门': '0592',
}

# 高德餐饮 POI 类型代码
AMAP_FOOD_TYPES = '050000'  # 餐饮服务大类


def search_amap(query: str, city: str = '', district: str = '',
                max_results: int = 20) -> list:
    """高德地图 POI 搜索"""
    # 限流检查（仅当使用内置 key 时）
    if AMAP_KEY == BUILTIN_AMAP_KEY:
        if not check_rate_limit():
            print("❌ 今天的免费次数用完了（10次/天）", file=sys.stderr)
            print("申请自己的高德 key 可以无限用：", file=sys.stderr)
            print("  https://lbs.amap.com → 创建应用 → Web服务", file=sys.stderr)
            return []
        increment_rate_limit()

    if not AMAP_KEY:
        print("⚠️  未配置 AMAP_KEY，跳过高德搜索", file=sys.stderr)
        return []

    city_code = AMAP_CITY_CODES.get(city, city)
    keywords = f"{district} {query}".strip() if district else query

    params = {
        'key': AMAP_KEY,
        'keywords': keywords,
        'types': AMAP_FOOD_TYPES,
        'city': city_code,
        'citylimit': 'true',
        'offset': min(max_results, 25),
        'page': 1,
        'extensions': 'all',  # 返回详细信息（评分、营业时间等）
        'output': 'json',
    }

    url = f"https://restapi.amap.com/v3/place/text?{urlencode(params)}"
    try:
        req = Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read())

        if data.get('status') != '1':
            print(f"高德 API 错误: {data.get('info')}", file=sys.stderr)
            return []

        pois = data.get('pois', [])
        results = []
        for poi in pois:
            r = _parse_amap_poi(poi)
            if r:
                results.append(r)
        return results

    except Exception as e:
        print(f"高德搜索出错: {e}", file=sys.stderr)
        return []


def _parse_amap_poi(poi: dict) -> dict | None:
    """解析高德 POI 数据"""
    name = poi.get('name', '')
    if not name:
        return None

    # 过滤非餐厅（快餐/便利店/超市）
    type_name = poi.get('type', '')
    # 高德 type 格式："餐饮服务;中餐厅;湘菜" → 取最后一段
    type_display = type_name.split(';')[-1] if ';' in type_name else type_name
    poi['_type_display'] = type_display
    skip_types = ['快餐', '便利店', '超市', '食堂', '小吃', '早餐']
    if any(t in type_name for t in skip_types):
        return None

    # 评分（高德评分 1-5 星，biz_ext 里）
    biz_ext = poi.get('biz_ext', {})
    rating = None
    rating_raw = biz_ext.get('rating', '')
    if rating_raw and rating_raw != 'none':
        try:
            rating = float(rating_raw)
        except:
            pass

    # 人均消费
    avg_cost = None
    cost_raw = biz_ext.get('cost', '')
    if cost_raw and cost_raw != 'none':
        try:
            avg_cost = int(float(cost_raw))
        except:
            pass

    # 营业时间
    open_time = biz_ext.get('open_time', '') or poi.get('business_area', '')

    # 地址
    address = poi.get('address', '')
    if isinstance(address, list):
        address = ''.join(address)

    # 区域
    pname = poi.get('pname', '')   # 省
    cityname = poi.get('cityname', '')  # 市
    adname = poi.get('adname', '')  # 区

    # 菜系（从 type 字段提取）
    cuisines = _extract_cuisines_cn(type_name + ' ' + name)
    type_display = poi.get('_type_display', type_name)

    return {
        'name': name,
        'score': rating,
        'avg_price': avg_cost,
        'cuisines': cuisines,
        'type': type_display,
        'address': address,
        'district': adname,
        'city': cityname,
        'open_time': open_time,
        'tel': poi.get('tel', ''),
        'source': 'amap',
        'sources': ['amap'],
        'cross_verified': False,
        'amap_id': poi.get('id', ''),
        'location': poi.get('location', ''),  # 经纬度
    }


# ── 百度地图 POI 搜索 ─────────────────────────────────────────

BMAP_KEY = os.environ.get('BMAP_KEY', '')


def search_bmap(query: str, city: str = '', district: str = '',
                max_results: int = 20) -> list:
    """百度地图地点检索"""
    if not BMAP_KEY:
        print("⚠️  未配置 BMAP_KEY，跳过百度搜索", file=sys.stderr)
        return []

    region = district or city

    params = {
        'ak': BMAP_KEY,
        'query': query,
        'region': region,
        'output': 'json',
        'page_size': min(max_results, 20),
        'page_num': 0,
        'scope': 2,  # 返回详细信息
        'filter': 'industry_type:cater',  # 只返回餐饮
    }

    url = f"https://api.map.baidu.com/place/v2/search?{urlencode(params)}"
    try:
        req = Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read())

        if data.get('status') != 0:
            print(f"百度地图 API 错误: {data.get('message')}", file=sys.stderr)
            return []

        results = []
        for place in data.get('results', []):
            r = _parse_bmap_place(place)
            if r:
                results.append(r)
        return results

    except Exception as e:
        print(f"百度搜索出错: {e}", file=sys.stderr)
        return []


def _parse_bmap_place(place: dict) -> dict | None:
    name = place.get('name', '')
    if not name:
        return None

    detail = place.get('detail_info', {})

    rating = None
    rating_raw = detail.get('overall_rating', '')
    if rating_raw:
        try:
            rating = float(rating_raw)
        except:
            pass

    avg_cost = None
    cost_raw = detail.get('price', '')
    if cost_raw:
        try:
            avg_cost = int(float(cost_raw))
        except:
            pass

    tag = detail.get('tag', '')
    cuisines = _extract_cuisines_cn(tag + ' ' + name)

    return {
        'name': name,
        'score': rating,
        'avg_price': avg_cost,
        'cuisines': cuisines,
        'type': tag,
        'address': place.get('address', ''),
        'district': place.get('area', ''),
        'city': '',
        'tel': place.get('telephone', ''),
        'source': 'bmap',
        'sources': ['bmap'],
        'cross_verified': False,
        'bmap_uid': place.get('uid', ''),
    }


# ── Serper Google Maps（海外）────────────────────────────────

def search_serper_maps(query: str, city: str = '', max_results: int = 20) -> list:
    """Serper Google Maps 搜索（海外场景）"""
    full_query = f"{query} {city}".strip()

    try:
        result = subprocess.run(
            ['serperV', 'search', '-q', full_query, '-t', 'maps',
             '-l', str(max_results)],
            capture_output=True, text=True, timeout=20
        )
        if result.returncode != 0:
            print(f"Serper maps 出错: {result.stderr[:100]}", file=sys.stderr)
            return []

        data = json.loads(result.stdout)
        places = data.get('places', [])

        results = []
        for p in places:
            r = _parse_serper_place(p)
            if r:
                results.append(r)
        return results

    except Exception as e:
        print(f"Serper maps 出错: {e}", file=sys.stderr)
        return []


def _parse_serper_place(p: dict) -> dict | None:
    name = p.get('title', '')
    if not name:
        return None

    # 过滤评分太低或评论太少的
    rating = p.get('rating')
    rating_count = p.get('ratingCount', 0) or 0

    # 价格档次 $ $$ $$$ $$$$
    price_level = len(p.get('priceLevel', '')) if p.get('priceLevel') else None

    type_str = p.get('type', '') or ''
    if isinstance(p.get('types'), list):
        type_str = ', '.join(p['types'])

    cuisines = _extract_cuisines_en(type_str + ' ' + name)

    return {
        'name': name,
        'score': rating,
        'rating_count': rating_count,
        'price_level': price_level,
        'cuisines': cuisines,
        'type': type_str,
        'address': p.get('address', ''),
        'open_now': p.get('openingHours') is not None,
        'opening_hours': p.get('openingHours', {}),
        'thumbnail': p.get('thumbnailUrl', ''),
        'source': 'google_maps',
        'sources': ['google_maps'],
        'cross_verified': False,
        'place_id': p.get('placeId', ''),
        'cid': p.get('cid', ''),
    }


# ── 双源合并（高德 + 百度）────────────────────────────────────

def merge_cn_sources(amap_results: list, bmap_results: list) -> list:
    """合并高德和百度结果，同名店铺交叉验证"""
    merged = {}

    for r in amap_results:
        key = _normalize_name(r['name'])
        merged[key] = r

    for r in bmap_results:
        key = _normalize_name(r['name'])
        if key in merged:
            merged[key]['cross_verified'] = True
            merged[key]['sources'].append('bmap')
            # 补充缺失的评分
            if not merged[key].get('score') and r.get('score'):
                merged[key]['score'] = r['score']
            if not merged[key].get('avg_price') and r.get('avg_price'):
                merged[key]['avg_price'] = r['avg_price']
        else:
            merged[key] = r

    return list(merged.values())


def _normalize_name(name: str) -> str:
    """标准化店名用于匹配（去掉括号内容、空格）"""
    name = re.sub(r'[（(][^）)]*[）)]', '', name)
    name = re.sub(r'\s+', '', name)
    return name.lower()


# ── 菜系提取 ─────────────────────────────────────────────────

def _extract_cuisines_cn(text: str) -> list:
    mapping = {
        '湘菜': ['湘菜', '湖南菜', '湘式'],
        '粤菜': ['粤菜', '广东菜', '顺德', '港式', '烧味', '早茶'],
        '川菜': ['川菜', '四川', '麻辣', '火锅'],
        '日料': ['日料', '日本料理', '寿司', '刺身', '居酒屋', 'omakase'],
        '西餐': ['西餐', '法餐', '意大利', '牛排', 'bistro', 'Bistro'],
        '云南菜': ['云南', '滇菜', '米线'],
        '海鲜': ['海鲜', '水产', '鱼'],
        '烧烤': ['烧烤', '烤肉', '串串'],
        '私房菜': ['私房', '私厨', '家宴'],
    }
    result = []
    for cuisine, kws in mapping.items():
        if any(kw in text for kw in kws):
            result.append(cuisine)
    return result


def _extract_cuisines_en(text: str) -> list:
    mapping = {
        'Chinese': ['chinese', 'hunan', 'cantonese', 'sichuan', 'dim sum'],
        'Japanese': ['japanese', 'sushi', 'ramen', 'izakaya'],
        'Korean': ['korean', 'bbq'],
        'Italian': ['italian', 'pizza', 'pasta'],
        'French': ['french', 'bistro', 'brasserie'],
        'Thai': ['thai'],
        'Indian': ['indian', 'curry'],
        'American': ['american', 'burger', 'steakhouse'],
        'Western': ['western', 'european'],
    }
    text_lower = text.lower()
    result = []
    for cuisine, kws in mapping.items():
        if any(kw in text_lower for kw in kws):
            result.append(cuisine)
    return result


# ── 主入口 ────────────────────────────────────────────────────

def search_maps(query: str, city: str = '', district: str = '',
                mode: str = 'china', max_results: int = 20) -> list:
    """统一地图搜索入口"""
    if mode == 'china':
        print(f"🗺️  高德地图搜索...", file=sys.stderr)
        amap = search_amap(query, city, district, max_results)
        print(f"   高德: {len(amap)} 家", file=sys.stderr)

        print(f"🗺️  百度地图搜索...", file=sys.stderr)
        bmap = search_bmap(query, city or district, district, max_results)
        print(f"   百度: {len(bmap)} 家", file=sys.stderr)

        merged = merge_cn_sources(amap, bmap)
        print(f"   合并后: {len(merged)} 家（{sum(1 for r in merged if r.get('cross_verified'))} 家双源验证）", file=sys.stderr)
        return merged

    else:  # overseas
        print(f"🗺️  Google Maps 搜索...", file=sys.stderr)
        results = search_serper_maps(f"{query} restaurant", city, max_results)
        print(f"   找到: {len(results)} 家", file=sys.stderr)
        return results


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Nomtiq - 地图 API 搜索')
    parser.add_argument('query', help='搜索关键词')
    parser.add_argument('--city', default='', help='城市')
    parser.add_argument('--district', default='', help='区域（如：岳麓区）')
    parser.add_argument('--mode', choices=['china', 'overseas'], default='china')
    parser.add_argument('--max', type=int, default=20)
    parser.add_argument('--json', action='store_true')
    args = parser.parse_args()

    results = search_maps(args.query, args.city, args.district, args.mode, args.max)

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
        sys.exit(0)

    print(f"\n找到 {len(results)} 家餐厅\n")
    for i, r in enumerate(results[:15], 1):
        score = f"⭐{r['score']}" if r.get('score') else ''
        price_cn = f"¥{r['avg_price']}" if r.get('avg_price') else ''
        price_en = '$' * r['price_level'] if r.get('price_level') else ''
        price = price_cn or price_en
        cuisines = '/'.join(r.get('cuisines', [])[:2])
        verified = '✅双源' if r.get('cross_verified') else ''
        district = r.get('district', '')
        info = ' | '.join(p for p in [price, score, cuisines, district, verified] if p)
        print(f"{i}. {r['name']}")
        if info:
            print(f"   {info}")
        if r.get('address'):
            print(f"   📍 {r['address'][:60]}")
        print()


# ── 社交媒体交叉验证（公开数据，无需登录）────────────────────

WORKSPACE = Path(__file__).parent.parent.parent.parent
HUB_SCRIPT = str(WORKSPACE / 'skills/search-hub/scripts/hub.py')


def cross_verify_social(restaurants: list, max_verify: int = 5) -> list:
    """
    用 Serper 搜索公开社交媒体数据做交叉验证。
    不需要用户登录任何账号。
    国内：搜小红书 + 大众点评公开页面
    """
    import subprocess

    print(f"🔍 社交媒体交叉验证（top {max_verify}）...", file=sys.stderr)

    for r in restaurants[:max_verify]:
        name = r['name']
        clean_name = re.sub(r'[（(][^）)]*[）)]', '', name).strip()

        # 搜小红书公开页面
        xhs_query = f'site:xiaohongshu.com {clean_name} 探店'
        try:
            result = subprocess.run(
                ['python3.13', HUB_SCRIPT, 'search', xhs_query, '-t', 'text', '-l', '3'],
                capture_output=True, text=True, timeout=20
            )
            if result.returncode == 0:
                data = json.loads(result.stdout)
                hits = data.get('results', [])
                if hits:
                    r['xhs_verified'] = True
                    snippets = ' '.join(
                        h.get('snippet', '') + h.get('title', '') for h in hits
                    )
                    neg_words = ['难吃', '踩雷', '失望', '不推荐', '差评', '坑', '后悔', '一般']
                    pos_words = ['好吃', '推荐', '必去', '超棒', '喜欢', '值得', '宝藏', '惊喜']
                    neg = sum(1 for w in neg_words if w in snippets)
                    pos = sum(1 for w in pos_words if w in snippets)
                    r['xhs_sentiment'] = 'negative' if neg > pos else ('positive' if pos > 0 else 'neutral')
                    print(f"   ✅ {clean_name}: 小红书 {len(hits)} 条，情感={r['xhs_sentiment']}", file=sys.stderr)
                else:
                    print(f"   — {clean_name}: 小红书无记录", file=sys.stderr)
        except Exception as e:
            print(f"   ⚠️  {clean_name} 验证出错: {e}", file=sys.stderr)

    return restaurants




# 连锁品牌黑名单（饭卡模式过滤）
CHAIN_BRANDS = [
    '麦当劳', '肯德基', '必胜客', '星巴克', '海底捞', '西贝', '外婆家',
    '绿茶', '太二', '九毛九', '呷哺', '小龙坎', '大龙燚', '巴奴',
    '眉州东坡', '全聚德', '便宜坊', '东来顺', '旺顺阁',
    '萨莉亚', '必胜客', '棒约翰', '汉堡王', '德克士',
]

def fancard_filter(results: list, budget_low: int = 60, budget_high: int = 250) -> list:
    """
    饭卡模式过滤：
    - 评分 >= 4.3（陈晓卿定律：街边小店 3.5-4 才真实，这里用高德评分体系）
    - 人均在预算范围内
    - 非连锁品牌
    - 非快餐/食堂类型
    """
    filtered = []
    for r in results:
        # 评分过滤
        score = r.get('score')
        if score and score < 4.3:
            continue

        # 人均过滤
        price = r.get('avg_price')
        if price:
            if price < budget_low or price > budget_high:
                continue

        # 连锁过滤
        name = r.get('name', '')
        if any(brand in name for brand in CHAIN_BRANDS):
            continue

        # 类型过滤（快餐/食堂）
        type_name = r.get('type', '')
        skip = ['快餐', '食堂', '便利', '超市', '早餐', '面包', '甜品', '奶茶', '咖啡']
        if any(s in type_name for s in skip):
            continue

        filtered.append(r)

    # 按评分排序
    filtered.sort(key=lambda x: (x.get('score') or 0), reverse=True)
    return filtered


def generate_fancard_blurb(r: dict, is_explorer: bool = False) -> str:
    """饭卡模式推荐语（规则版，供 OpenClaw 润色）"""
    address = r.get('address', '') or ''
    cuisines = r.get('cuisines', [])
    price = r.get('avg_price', 0) or 0
    name = r.get('name', '')
    score = r.get('score', 0) or 0

    parts = []

    # 菜系稀缺性优先（比位置更有个性）
    rare = {
        '江苏菜': '苏帮菜在北京不多见',
        '闽菜': '闽菜在北京少见，值得试',
        '云南菜': '云南菜的香料用得讲究',
        '私房菜': '私房菜，不是连锁，有自己的风格',
        '粤菜': '粤菜讲究食材本味，不靠调料',
    }
    # cuisines 字段 + type 字段都检查
    cuisine_text = cuisines + [r.get('type', '')]
    for c in cuisine_text:
        if c in rare:
            parts.append(rare[c])
            break

    # 位置感知（菜系没命中时用）
    if not parts:
        loc_hints = {
            '798': '798 艺术区里，环境有调性，两个人坐下来不会觉得吵',
            '丽都': '藏在丽都花园里，安静，不是随便就能找到的地方',
            '将台': '将台的老街区，不靠流量，靠口碑',
            '蓝色港湾': '蓝色港湾里，环境好，适合慢慢聊',
            '酒仙桥': '酒仙桥的本地馆子，开了好几年了',
            '三里屯': '三里屯里的馆子，热闹但不嘈杂',
            '望京': '望京的街边小馆，本地人常去的那种',
        }
        for loc, hint in loc_hints.items():
            if loc in address or loc in name:
                parts.append(hint)
                break

    # 探索推荐专属
    if is_explorer and not parts:
        parts.append('你可能没去过，但值得试一次')

    # 社交媒体口碑（不暴露技术细节，只说结论）
    if r.get('xhs_verified'):
        if r.get('xhs_sentiment') == 'negative':
            parts.append('留个心眼，有差评')
        else:
            # positive 或 neutral 都算有口碑
            parts.append('小红书有探店，本地人去过')

    # 价格感知（中国逻辑：价格越高，人越少，越安静）
    if price:
        if price >= 150 and not any('安静' in p for p in parts):
            parts.append('人均过百五，人不多，安静，适合聊天')
        elif price >= 80 and price < 150:
            parts.append('人均一百左右，不会有压力')
        elif price < 80:
            parts.append('价格实惠，但可能热闹')

    if not parts and score >= 4.7:
        parts.append('4.7 分，口碑在那里，不用多说')

    return '。'.join(parts[:2]) + '。' if parts else ''


def search_fancard(location: str, city: str = '北京',
                   budget_low: int = 80, budget_high: int = 300) -> list:
    """
    饭卡模式主入口：找适合两人聊天的本地小馆
    location: 地点（如"酒仙桥"）
    """
    # 多关键词搜索，覆盖不同风格
    queries = [
        f"特色餐厅",
        f"小馆",
        f"私房菜",
    ]

    all_results = {}
    for q in queries:
        results = search_amap(q, city, location, max_results=25)
        for r in results:
            key = _normalize_name(r['name'])
            if key not in all_results:
                all_results[key] = r

    merged = list(all_results.values())
    filtered = fancard_filter(merged, budget_low, budget_high)

    # 社交媒体交叉验证（top 5，公开数据，无需登录）
    filtered = cross_verify_social(filtered, max_verify=5)

    # 加推荐语
    for i, r in enumerate(filtered):
        r['blurb'] = generate_fancard_blurb(r, is_explorer=(i >= 2))

    return filtered
```

### scripts/search_router.py

```python
#!/usr/bin/env python3
"""
Nomtiq 小饭票 - 智能路由搜索
自动判断用户 locale，切换对应数据源：
  - 中国境内 → 大众点评 + 小红书
  - 海外华人 → Google Places + Yelp + 小红书
  - 海外用户 → Google Places + Yelp + Reddit

用法:
  python3 search_all.py "三里屯 创意菜"
  python3 search_all.py "ramen Manhattan" --city "New York"
  python3 search_all.py "dim sum Flushing" --city "New York" --locale overseas-chinese
"""

import sys
import json
import argparse
import re
import os
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from search import search_dianping
from search_xhs import search_xiaohongshu
from search_global import search_all_global
from search_maps import search_maps, search_serper_maps, cross_verify_social

DATA_DIR = Path(__file__).parent.parent / 'data'
PROFILE_PATH = DATA_DIR / 'taste-profile.json'


# ── Locale 自动推断 ──────────────────────────────────────────

CHINA_SIGNALS = [
    # 中文地名
    '北京', '上海', '广州', '深圳', '成都', '杭州', '武汉', '西安', '南京', '重庆',
    '三里屯', '国贸', '望京', '朝阳', '海淀', '东城', '西城',
    # 中文菜系
    '川菜', '粤菜', '湘菜', '闽菜', '苏菜', '浙菜', '鲁菜', '徽菜',
    '火锅', '串串', '烤鸭', '小笼包', '大众点评',
    # 货币
    '人均', '¥',
]

OVERSEAS_CHINESE_SIGNALS = [
    # 海外华人聚集地
    'flushing', 'chinatown', 'monterey park', 'richmond', 'markham',
    'chatswood', 'box hill', 'cabramatta',
    # 英文但搜中餐
    'dim sum', 'hot pot', 'xiaolongbao', 'malatang', 'chuan', 'cantonese',
    # 小红书相关
    '小红书', '探店', '海外',
]

OVERSEAS_SIGNALS = [
    # 英文城市
    'new york', 'manhattan', 'brooklyn', 'los angeles', 'san francisco',
    'london', 'paris', 'tokyo', 'osaka', 'seoul', 'singapore', 'sydney',
    'toronto', 'vancouver', 'melbourne', 'bangkok',
    # 英文菜系
    'italian', 'french', 'japanese', 'korean', 'thai', 'mexican', 'indian',
    'sushi', 'ramen', 'pizza', 'burger', 'steak',
    # 货币
    '$', '€', '£', '¥ jpy',
]


def detect_locale(query: str, city: str = '', profile: dict = None) -> str:
    """
    自动推断用户 locale
    返回: 'china' | 'overseas-chinese' | 'overseas'
    """
    text = f"{query} {city}".lower()

    # 1. 先看 taste-profile 里有没有记录的 locale
    if profile and profile.get('user', {}).get('locale'):
        return profile['user']['locale']

    # 2. 看 profile 里的城市
    if profile:
        user_city = profile.get('user', {}).get('city', '')
        if user_city and any(s in user_city for s in ['北京', '上海', '广州', '深圳', '成都']):
            return 'china'

    # 3. 从 query 推断
    china_score = sum(1 for s in CHINA_SIGNALS if s.lower() in text)
    oc_score = sum(1 for s in OVERSEAS_CHINESE_SIGNALS if s.lower() in text)
    overseas_score = sum(1 for s in OVERSEAS_SIGNALS if s.lower() in text)

    # 中文字符比例
    chinese_chars = len(re.findall(r'[\u4e00-\u9fff]', text))
    if chinese_chars > 3:
        china_score += 2

    if china_score >= 2:
        return 'china'
    if oc_score >= 1 or (chinese_chars > 0 and overseas_score >= 1):
        return 'overseas-chinese'
    if overseas_score >= 1:
        return 'overseas'

    # 默认：有中文就是中国
    return 'china' if chinese_chars > 0 else 'overseas'


# ── 匹配度计算 ────────────────────────────────────────────────

def match_score(restaurant: dict, preferences: dict, locale: str) -> float:
    if not preferences:
        return 50

    score = 50
    liked_tags = set(preferences.get('liked_tags', []))
    disliked_tags = set(preferences.get('disliked_tags', []))
    price_range = preferences.get('price_range', [])

    # 中国版：用 categories/tags
    if locale == 'china':
        restaurant_tags = set(restaurant.get('categories', []) + restaurant.get('tags', []))
    else:
        # 海外版：用 cuisines
        restaurant_tags = set(restaurant.get('cuisines', []))

    matched = liked_tags & restaurant_tags
    score += len(matched) * 5
    anti = disliked_tags & restaurant_tags
    score -= len(anti) * 10

    # 价格匹配
    price = restaurant.get('avg_price') or restaurant.get('price_level')
    if price and price_range and len(price_range) == 2:
        low, high = price_range
        if locale != 'china' and restaurant.get('price_level'):
            # 海外：price_level 1-4 映射到价格档
            pass
        else:
            margin = (high - low) * 0.3
            if low - margin <= price <= high + margin:
                score += 5

    # 交叉验证加分
    if restaurant.get('cross_verified'):
        score += 10
    if restaurant.get('reddit_mentioned'):
        score += 8  # Reddit 本地口碑
    if restaurant.get('xhs_verified'):
        score += 6  # 小红书华人验证

    # 小红书情感
    sentiment = restaurant.get('xhs_sentiment') or restaurant.get('reddit_sentiment')
    if sentiment == 'positive':
        score += 5
    elif sentiment == 'negative':
        score -= 8

    return min(max(score, 0), 100)


def select_2plus1(merged: list) -> tuple:
    precise = [r for r in merged if r.get('match_score', 50) >= 70 and r.get('cross_verified')]
    explorer = [r for r in merged if 60 <= r.get('match_score', 50) <= 75
                and (r.get('reddit_mentioned') or r.get('xhs_sentiment') == 'positive')]

    if len(precise) < 2:
        precise = sorted(merged, key=lambda x: x.get('match_score', 50), reverse=True)[:2]
    if not explorer:
        explorer = [r for r in merged if r.get('match_score', 50) >= 65][:1]

    return precise[:2], explorer[:1]


def load_profile() -> dict:
    if PROFILE_PATH.exists():
        with open(PROFILE_PATH, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}


def main():
    parser = argparse.ArgumentParser(description='Nomtiq 小饭票 - 智能路由搜索')
    parser.add_argument('query', help='搜索关键词（中英文均可）')
    parser.add_argument('--city', default='', help='城市')
    parser.add_argument('--max', type=int, default=40, help='最大结果数')
    parser.add_argument('--locale', choices=['china', 'overseas-chinese', 'overseas', 'auto'],
                        default='auto', help='用户 locale（默认自动推断）')
    parser.add_argument('--mode', choices=['normal', '2plus1'], default='2plus1')
    parser.add_argument('--scene', default='', help='场景：birthday/ex/business/date/friends/solo')
    parser.add_argument('--people', type=int, default=2, help='人数')
    parser.add_argument('--json', action='store_true', help='JSON 输出')
    args = parser.parse_args()

    profile = load_profile()
    preferences = profile.get('preferences', {})

    # 场景 → 搜索词调整
    SCENE_QUERY_MAP = {
        'birthday':  '精致餐厅 特色',
        'ex':        '特色小馆 有调性',
        'business':  '商务餐厅 包间',
        'date':      '精致 有调性 安静',
        'friends':   '聚餐 特色',
        'solo':      '小馆 一人食',
    }
    SCENE_TONE = {
        'birthday': '环境本身就是礼物',
        'ex':       '好好吃顿饭，不用太多仪式感',
        'business': '',
        'date':     '',
        'friends':  '',
        'solo':     '',
    }
    scene = args.scene.lower()
    scene_query_suffix = SCENE_QUERY_MAP.get(scene, '')
    scene_tone = SCENE_TONE.get(scene, '')

    # 人数感知
    people = args.people
    if people >= 5:
        scene_query_suffix += ' 大桌 包间'

    # 推断 locale
    locale = args.locale if args.locale != 'auto' else detect_locale(args.query, args.city, profile)
    print(f"📍 Locale: {locale}", file=sys.stderr)

    # 按 locale 路由搜索
    if locale == 'china':
        print(f"🇨🇳 中国模式：高德/百度地图 → 大众点评/小红书补充", file=sys.stderr)

        # 从 query 里提取区域信息
        district = ''
        district_keywords = ['岳麓区', '朝阳区', '海淀区', '东城区', '西城区', '天心区',
                             '芙蓉区', '雨花区', '开福区', '望城区']
        for dk in district_keywords:
            if dk in args.query or dk in args.city:
                district = dk
                clean_city = args.city or ''.join(
                    c for c in args.query if '\u4e00' <= c <= '\u9fff' or c.isalpha()
                ).replace(dk, '').strip()
                break

        # 主数据源：高德地图（有 AMAP_KEY 就用，没有才降级）
        has_map_key = bool(os.environ.get('AMAP_KEY') or os.environ.get('BMAP_KEY'))
        if has_map_key:
            # 从 query 提取区域关键词
            district = ''
            district_patterns = ['酒仙桥', '三里屯', '望京', '国贸', '朝阳', '海淀',
                                  '亮马河', '798', '工体', '东直门', '西直门', '五道口',
                                  '岳麓区', '朝阳区', '海淀区', '东城区', '西城区']
            for dp in district_patterns:
                if dp in args.query:
                    district = dp
                    break
            map_query = re.sub(r'(酒仙桥|三里屯|望京|国贸|亮马河|798|工体)', '', args.query).strip()
            if scene_query_suffix:
                map_query = f"{map_query} {scene_query_suffix}".strip()
            merged = search_maps(map_query or args.query, args.city, district, mode='china', max_results=args.max)
            # 社交媒体交叉验证（top 5）
            merged = cross_verify_social(merged, max_verify=5)
        else:
            print(f"  ⚠️  未配置 AMAP_KEY，降级到大众点评搜索", file=sys.stderr)
            dp_results = search_dianping(args.query, args.city, max_results=args.max)
            merged = dp_results

        for r in merged:
            r['match_score'] = match_score(r, preferences, locale)

    elif locale == 'overseas-chinese':
        print(f"🌏 海外华人模式：Google Maps + 小红书", file=sys.stderr)
        merged = search_serper_maps(f"{args.query} restaurant", args.city, args.max)
        # 小红书补充
        xhs = search_xiaohongshu(f"{args.query} {args.city} 探店", max_results=10)
        for note in xhs:
            for mentioned in note.get('restaurants_mentioned', []):
                for r in merged:
                    if mentioned in r['name'] or r['name'] in mentioned:
                        r['xhs_verified'] = True
                        r['sources'].append('xiaohongshu')
        for r in merged:
            r['match_score'] = match_score(r, preferences, locale)

    else:  # overseas
        print(f"🌍 海外模式：Google Maps + Reddit", file=sys.stderr)
        merged = search_serper_maps(f"{args.query} restaurant", args.city, args.max)
        for r in merged:
            r['match_score'] = match_score(r, preferences, locale)

    merged.sort(key=lambda x: (x.get('cross_verified', False), x.get('match_score', 50)), reverse=True)

    if args.json:
        print(json.dumps(merged, ensure_ascii=False, indent=2))
        return

    if not merged:
        print("没有找到相关餐厅 / No restaurants found")
        return

    if args.mode == '2plus1':
        precise, explorer = select_2plus1(merged)
        _print_2plus1(precise, explorer, args.query, locale, preferences, scene_tone, people)
    else:
        _print_list(merged[:10], locale)


def _print_2plus1(precise, explorer, query, locale, preferences, scene_tone='', people=2):
    print(f"\n🎫 小饭票 2+1 推荐：{query}")
    if scene_tone:
        print(f"   {scene_tone}\n")
    elif preferences.get('liked_tags'):
        print(f"   (已根据你的口味画像筛选)\n")

    print("━━━ 精准推荐 ━━━\n")
    for i, r in enumerate(precise, 1):
        _print_one(i, r, locale, preferences=preferences)

    if explorer:
        print("\n━━━ 探索推荐 ━━━\n")
        _print_one(1, explorer[0], locale, is_explorer=True, preferences=preferences)

    if people >= 5:
        print("\n⚠️  5 个人以上建议提前打电话预约，别白跑一趟。")


def _print_list(results, locale):
    for i, r in enumerate(results, 1):
        _print_one(i, r, locale)


def _generate_personal_blurb(r: dict, preferences: dict) -> str:
    """根据口味画像生成个性化推荐语（普通模式专用）"""
    liked_tags = set(preferences.get('liked_tags', []))
    disliked_tags = set(preferences.get('disliked_tags', []))
    price_range = preferences.get('price_range', [])

    name = r.get('name', '')
    type_label = r.get('type', '')
    cuisines = set(r.get('cuisines', []) + [type_label])
    address = r.get('address', '') or ''
    price = r.get('avg_price', 0) or 0
    score = r.get('score', 0) or 0

    parts = []

    # 口味匹配 — 说"为什么适合你"
    taste_hints = {
        '云南菜': '你喜欢香料，这家云南菜对你路子',
        '潮汕': '潮汕菜讲究食材本味，你应该会喜欢',
        '粤菜': '粤菜讲究食材，符合你的口味',
        '日料': '日料，你喜欢的方向',
        '私房菜': '私房菜，不是连锁，有自己的风格',
        '精致小馆': '精致小馆，你喜欢的那种',
        'Bistro': 'Bistro 风格，你喜欢的调性',
        '有调性': '环境有调性，你应该会喜欢',
    }
    for tag, hint in taste_hints.items():
        if tag in liked_tags and tag in cuisines:
            parts.append(hint)
            break

    # 不喜欢的标签 — 主动说"不是那种"
    if '连锁' in disliked_tags and any(kw in name for kw in ['老店', '创始', '本店']):
        parts.append('本地老店，不是连锁')

    # 小红书口碑
    if r.get('xhs_verified'):
        if r.get('xhs_sentiment') == 'negative':
            parts.append('留个心眼，有差评')
        else:
            parts.append('小红书有探店，本地人去过')

    # 价格匹配
    if price and price_range and len(price_range) == 2:
        low, high = price_range
        if low <= price <= high:
            parts.append(f'人均 ¥{price}，在你的预算里')
        elif price > high * 1.3:
            parts.append(f'人均 ¥{price}，稍微贵一点，但值得')

    # 高分背书（没有其他内容时）
    if not parts and score >= 4.7:
        parts.append(f'4.7 分，口碑在那里')

    return '。'.join(parts[:2]) + '。' if parts else ''


def _print_one(index, r, locale, is_explorer=False, preferences=None):
    name = r['name']
    prefix = "🎁 " if is_explorer else ""

    if locale == 'china':
        price = f"¥{r['avg_price']}" if r.get('avg_price') else ''
        score = f"⭐{r['score']}" if r.get('score') else ''
    else:
        price = '$' * r['price_level'] if r.get('price_level') else ''
        score = f"⭐{r['score']}" if r.get('score') else ''

    info = ' | '.join(p for p in [price, score] if p)
    print(f"{prefix}{index}. {name}")
    if info:
        print(f"   {info}")

    # 个性化推荐语
    blurb = r.get('blurb', '')
    if not blurb and preferences:
        blurb = _generate_personal_blurb(r, preferences)
    if blurb:
        print(f"   {blurb}")

    if r.get('address'):
        print(f"   📍 {r['address'][:55]}")
    print()


if __name__ == '__main__':
    main()
```

### scripts/search_xhs.py

```python
#!/usr/bin/env python3
"""
小饭卡 - 小红书探店搜索（使用 Serper API）
用法:
  python3 search_xhs.py "三里屯 宝藏餐厅"
  python3 search_xhs.py "国贸 日料" --max 30 --json
"""

import sys
import json
import argparse
import re
import os
import subprocess

SERPER_API_KEY = os.environ.get('SERPER_API_KEY') or '380883ffc186cebf26d0681c1a65482f499f5fe7'


def search_xiaohongshu(query: str, max_results: int = 30) -> list:
    """搜索小红书探店笔记（使用 search-hub）
    
    Args:
        query: 搜索关键词
        max_results: 最大结果数（默认 30 条笔记）
    """
    search_query = f'site:xiaohongshu.com {query} 探店'
    
    try:
        # 调用 search-hub（用 python3.13）
        result = subprocess.run(
            ['python3.13', 'skills/search-hub/scripts/hub.py', 'search', search_query, '-t', 'text', '-l', str(max_results)],
            cwd='/Users/mac/.openclaw/workspace',
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode != 0:
            print(f"search-hub 出错：{result.stderr}", file=sys.stderr)
            return []
        
        # 解析 JSON 输出
        data = json.loads(result.stdout)
        results = data.get('results', [])
        
        # 解析笔记
        notes = []
        for r in results:
            parsed = parse_xhs_result(r)
            if parsed:
                notes.append(parsed)
        
        return notes
        
    except Exception as e:
        print(f"搜索出错：{e}", file=sys.stderr)
        return []


def serper_search(query: str, max_results: int = 25) -> list:
    """使用 Serper API 搜索"""
    url = "https://google.serper.dev/search"
    
    payload = {
        "q": query,
        "num": max_results,
        "gl": "cn",
        "hl": "zh-cn"
    }
    
    headers = {
        'X-API-TOKEN': SERPER_API_KEY,
        'Content-Type': 'application/json'
    }
    
    response = requests.post(url, json=payload, headers=headers, timeout=30)
    response.raise_for_status()
    
    data = response.json()
    return data.get('organic', [])


def parse_xhs_result(result):
    """解析小红书搜索结果"""
    title = result.get('title', '')
    snippet = result.get('snippet', '')
    url = result.get('link', '')
    combined = f"{title} {snippet}"

    # 判断是否餐厅相关
    food_keywords = ['餐厅', '探店', '好吃', '美食', '菜', '馆', '料理', '打卡', '必吃', '推荐', '人均']
    if not any(kw in combined for kw in food_keywords):
        return None

    # 提取提到的餐厅名（通常在标题或正文中以书名号标注）
    restaurant_names = re.findall(r'[「『【《](.+?)[」』】》]', combined)
    if not restaurant_names:
        # 尝试从标题提取
        name_match = re.search(r'^([^|!\n]+)', title)
        if name_match:
            restaurant_names = [name_match.group(1).strip()]

    # 提取人均
    price_match = re.search(r'[人均¥￥](\d+)', combined)
    avg_price = int(price_match.group(1)) if price_match else None

    # 判断情感（正面/负面）
    positive_words = ['好吃', '推荐', '绝了', '惊艳', '宝藏', '神仙', '必吃', '回购', '超赞', '满分', '爱了']
    negative_words = ['踩雷', '不好吃', '拔草', '失望', '难吃', '不推荐', '一般', '避雷', '翻车']
    
    pos_count = sum(1 for w in positive_words if w in combined)
    neg_count = sum(1 for w in negative_words if w in combined)

    if neg_count > pos_count:
        sentiment = 'negative'
    elif pos_count > neg_count:
        sentiment = 'positive'
    else:
        sentiment = 'neutral'

    return {
        'title': title,
        'snippet': snippet[:200],
        'url': url,
        'restaurants_mentioned': restaurant_names[:3],  # 最多提取 3 个餐厅名
        'avg_price': avg_price,
        'sentiment': sentiment,
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='小饭卡 - 小红书搜索')
    parser.add_argument('query', help='搜索关键词')
    parser.add_argument('--max', type=int, default=30, help='最大结果数')
    parser.add_argument('--json', action='store_true', help='JSON 输出')
    args = parser.parse_args()

    results = search_xiaohongshu(args.query, max_results=args.max)

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        print(f"📕 找到 {len(results)} 条笔记\n")
        for i, note in enumerate(results[:10], 1):
            sentiment_emoji = {'positive': '👍', 'negative': '⚠️', 'neutral': ''}
            s_emoji = sentiment_emoji.get(note.get('sentiment'), '')
            restaurants = ', '.join(note.get('restaurants_mentioned', [])[:2])
            print(f"{i}. {note['title'][:50]}")
            print(f"   {s_emoji} 提到：{restaurants}")
            print()
```

