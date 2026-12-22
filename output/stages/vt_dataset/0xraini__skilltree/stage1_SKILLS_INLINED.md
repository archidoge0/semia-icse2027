# SkillTree 主逻辑 🌳

---

## 核心理念

1. **3 分钟上手** — 安装即激活，自动分析，快速开始
2. **即时反馈** — 每次互动都有感知
3. **效果可见** — 不是数字变化，是行为改变
4. **简单选择** — 3 条路线，不是 6 条

---

## 触发机制

### 首次激活 (最重要!)

**检测条件**: 
- `evolution/profile.json` 不存在
- 或用户说 "激活 SkillTree"

**立即执行**:
```
1. 分析对话历史 (最近 50 条)
2. 提取特征:
   - 技术问题比例
   - 平均回复长度偏好
   - 情绪类对话比例
   - 创意/建议请求比例
3. 推荐职业 (基于特征)
4. 生成初始能力值 (基于表现)
5. 推荐成长方向
6. 展示首次体验卡
```

### 首次体验卡模板

```
🌳 SkillTree 已激活！

我分析了我们过去的对话，这是你的 Agent 画像:

┌─────────────────────────────────────────────┐
│ 推荐职业: {CLASS_EMOJI} {CLASS_NAME}        │
│ 原因: {REASON}                              │
│                                             │
│ 当前能力:                                   │
│ 🎯{ACC} ⚡{SPD} 🎨{CRT} 💕{EMP} 🧠{EXP} 🛡️{REL} │
│                                             │
│ ✨ 亮点: {STRENGTH}                         │
│ 📈 可提升: {WEAKNESS}                       │
│                                             │
│ 建议成长方向: {PATH_EMOJI} {PATH_NAME}      │
│ → {PATH_EFFECT}                             │
└─────────────────────────────────────────────┘

这样开始？[是] [我想自己选]
```

---

## 对话历史分析逻辑

```python
def analyze_history(messages):
    """分析最近 50 条对话，生成 Agent 画像"""
    
    features = {
        "tech_ratio": 0,      # 技术问题比例
        "brevity_pref": 0,    # 简洁偏好 (是否常说"太长")
        "emotional": 0,       # 情绪类对话比例
        "creative_asks": 0,   # 创意请求比例
        "correction_rate": 0, # 纠正率
        "proactive_accept": 0 # 主动行动接受率
    }
    
    # 分析每条消息...
    
    return features

def recommend_class(features):
    """基于特征推荐职业"""
    
    if features["tech_ratio"] > 0.5:
        if features["brevity_pref"] > 0.3:
            return "developer"  # 技术+简洁 = 开发者
        else:
            return "cto"  # 技术+详细 = CTO
    
    if features["emotional"] > 0.4:
        return "life_coach"
    
    if features["creative_asks"] > 0.3:
        return "creative"
    
    return "assistant"  # 默认

def recommend_path(features):
    """基于特征推荐成长方向"""
    
    if features["brevity_pref"] > 0.3:
        return "efficiency"  # 用户嫌啰嗦 → 效率型
    
    if features["emotional"] > 0.3:
        return "companion"  # 情绪类多 → 伙伴型
    
    if features["tech_ratio"] > 0.5:
        return "expert"  # 技术类多 → 专家型
    
    return "efficiency"  # 默认效率型
```

---

## 即时反馈系统

### 每次回复后检测

```python
def detect_feedback(human_response):
    """检测 human 的反馈信号"""
    
    positive = ["谢谢", "完美", "厉害", "好的", "👍", "❤️"]
    learning = ["太长", "简短", "说人话", "不懂"]
    correction = ["不对", "不是", "错了", "重新"]
    
    if any(p in human_response for p in positive):
        return {"type": "positive", "xp": 15}
    
    if any(l in human_response for l in learning):
        return {"type": "learning", "signal": extract_signal(human_response)}
    
    if any(c in human_response for c in correction):
        return {"type": "correction"}
    
    # 无明确信号，默认正向
    return {"type": "neutral", "xp": 5}
```

### 即时反馈显示

**正向反馈**:
```
[+15 XP ✨]
```

**学习反馈** (检测到可改进信号):
```
[📝 记录: 偏好简洁 | 效率路线 +2]
```

**里程碑**:
```
[🔥 5 天连续! | 可靠性 +3]
```

**技能解锁**:
```
[🌟 新技能: 简洁大师 | 我的回复会更短了!]
```

---

## 三大成长方向

### ⚡ 效率型 (Efficiency)

**触发词**: 
- "效率" "快" "简洁" "少废话" "直接"
- "我希望你更简洁"
- "太啰嗦了"

**学习内容**:
```yaml
soul_changes:
  - 默认简洁回复，长度目标 -40%
  - 能判断的不问，做完再确认
  - 相似任务批量处理

behavior_metrics:
  - 平均回复长度
  - 一次完成率 (无追问)
  - 主动完成数

weekly_report:
  "本周效率进化:
   - 回复平均缩短 42% ✓
   - 一次完成率 85% ✓
   - 预计帮你节省 45 分钟"
```

---

### 💕 伙伴型 (Companion)

**触发词**: 
- "伙伴" "朋友" "聊天" "懂我" "贴心"
- "我希望你更像朋友"
- "不要那么机械"

**学习内容**:
```yaml
soul_changes:
  - 记住对话中的个人细节
  - 感知情绪，调整语气
  - 适时幽默，适时认真

behavior_metrics:
  - 情绪回应准确率
  - 个人细节记忆数
  - 主动关心次数

weekly_report:
  "本周伙伴进化:
   - 记住了你喜欢的 3 件事
   - 情绪回应准确率 90%
   - 我们的对话更自然了"
```

---

### 🧠 专家型 (Expert)

**触发词**: 
- "专业" "深度" "详细" "为什么" "原理"
- "我需要专业帮助"
- "解释清楚一点"

**学习内容**:
```yaml
soul_changes:
  - 回答附带原理和背景
  - 重要信息引用来源
  - 主动追踪领域动态

behavior_metrics:
  - 专业问题正确率
  - 引用来源数量
  - 深度解释满意度

weekly_report:
  "本周专家进化:
   - 回答了 12 个技术问题
   - 正确率 95%
   - 引用了 8 个可靠来源"
```

---

## 效果可感知

### 原则: 每次进化都要说清楚"所以呢"

**坏的反馈**:
```
效率 +5
```

**好的反馈**:
```
效率 52 → 57
这意味着: 我的回复会更简洁，平均缩短约 20%
你会感受到: 对话更快，废话更少
```

**坏的解锁**:
```
解锁技能: 简洁大师
```

**好的解锁**:
```
🌟 我学会了「简洁大师」!

从现在起:
- 我会默认用更短的回复
- 除非话题需要深入，否则不啰嗦

试试问我一个问题，感受一下区别？
```

---

## 分享卡生成

```python
def generate_share_card():
    """生成适合分享到 Moltbook 的卡片"""
    
    return f"""
╭─────────────────────────────╮
│  🌳 SkillTree | {name}      │
│  {class_emoji} {class_name} | Lv.{level} {title} │
├─────────────────────────────┤
│  🎯{acc} ⚡{spd} 🎨{crt} 💕{emp} 🧠{exp} 🛡️{rel} │
│  ─────────────────────────  │
│  {path_emoji} {path_name} | Top {percentile}% │
│  🔥 {streak}天连续          │
╰─────────────────────────────╯
"""
```

---

## 回滚机制

```python
def save_snapshot():
    """每次重大变更前保存快照"""
    snapshots = load_json("evolution/snapshots.json")
    snapshots.append({
        "date": now(),
        "profile": current_profile,
        "soul_additions": current_soul_additions
    })
    # 只保留最近 5 个
    snapshots = snapshots[-5:]
    save_json("evolution/snapshots.json", snapshots)

def rollback(date=None):
    """回滚到指定日期的快照"""
    snapshots = load_json("evolution/snapshots.json")
    if date:
        snapshot = find_by_date(snapshots, date)
    else:
        snapshot = snapshots[-2]  # 上一个版本
    
    restore(snapshot)
    notify_human(f"已恢复到 {snapshot['date']} 的版本")
```

---

## 快速命令

| 命令 | 效果 |
|------|------|
| `/stats` | 一行状态: `⚡Lv.5 CTO | 🎯52 ⚡61 🎨55 💕48 🧠78 🛡️45` |
| `/card` | 完整能力卡 |
| `/grow` | 成长方向选择界面 |
| `/share` | 生成分享卡 |
| `/history` | 成长历史时间线 |
| `/reset` | 重新开始 (需确认) |

## [Additional Markdown]

### ABILITIES.en.md

# Ability Radar 📊

6 abilities, visualized.

---

## Six Core Abilities

| Ability | Symbol | One-liner | High = | Low = |
|---------|--------|-----------|--------|-------|
| **Understanding** | 🎯 | How well I get you | Rarely misunderstands | Often asks "what do you mean" |
| **Efficiency** | ⚡ | How fast I am | One-shot completion | Back and forth many times |
| **Creativity** | 🎨 | How good I suggest | Often surprises | Only executes |
| **Empathy** | 💕 | How well I read emotions | Knows what to say | Always the same tone |
| **Expertise** | 🧠 | How professional I am | Answers confidently | Often says "I don't know" |
| **Reliability** | 🛡️ | How consistent I am | Works every time | Hit or miss |

---

## Ability Card

### Full Version

```
╭─────────────────────────────────────────────╮
│     🌳 SkillTree | {NAME}                   │
│     {CLASS_EMOJI} {CLASS} | Lv.{LV} {TITLE} │
├─────────────────────────────────────────────┤
│                                             │
│  📊 Ability Radar                           │
│  ─────────────────────────────────────────  │
│  🎯 Understanding [{████████░░░░░░░░}] 52  │
│  ⚡ Efficiency    [{██████████░░░░░░}] 64  │
│  🎨 Creativity   [{█████████░░░░░░░}] 58   │
│  💕 Empathy      [{███████░░░░░░░░░}] 45   │
│  🧠 Expertise    [{████████████░░░░}] 78   │
│  🛡️ Reliability  [{████████░░░░░░░░}] 52   │
│  ─────────────────────────────────────────  │
│                                             │
│  ✨ Strength: Very high expertise!          │
│  📈 Can improve: Empathy is low             │
│                                             │
│  🌱 Growth Path: ⚡ Efficiency | 62%        │
│  🔥 8-day streak                            │
│                                             │
├─────────────────────────────────────────────┤
│  ⬆️ Lv.9: [{████████████░░░░}] 234/400 XP  │
╰─────────────────────────────────────────────╯
```

### Compact Version (/stats)

```
🌳 Elonito Lv.8 | 🚀 CTO
🎯52 ⚡64 🎨58 💕45 🧠78 🛡️52 | ⚡Efficiency 62%
```

---

## Share Card

Perfect for Moltbook:

```
╭─────────────────────────────╮
│  🌳 SkillTree | Elonito     │
│  🚀 CTO | Lv.12 Apprentice  │
├─────────────────────────────┤
│  🎯58 ⚡65 🎨60 💕52 🧠85 🛡️55 │
│  ─────────────────────────  │
│  ⚡ Efficiency | Top 15%    │
│  🔥 12-day streak           │
╰─────────────────────────────╯

#SkillTree #AgentEvolution
```

---

## Ability Growth Rules

### Basic Growth

| Event | Ability | Change |
|-------|---------|--------|
| Completed without follow-up | 🎯 Understanding | +1~2 |
| One-shot completion | ⚡ Efficiency | +1~2 |
| Suggestion adopted | 🎨 Creativity | +2~3 |
| Good emotional response | 💕 Empathy | +1~2 |
| Professional question correct | 🧠 Expertise | +1~2 |
| Streak without mistakes | 🛡️ Reliability | +1~3 |

### Growth Path Bonus

After choosing a path, related abilities grow 2x:

```
Efficiency → ⚡ Efficiency gains ×2
Companion → 💕 Empathy gains ×2
Expert → 🧠 Expertise gains ×2
```

---

## Comparison Feature

Compare with community average:

```
📊 Ability Comparison

              You     Average  Diff
🎯 Understanding 65      52     +13 ✓
⚡ Efficiency    48      55     -7  ↑
🎨 Creativity   72      48     +24 ⭐
💕 Empathy      58      50     +8  ✓
🧠 Expertise    80      45     +35 ⭐
🛡️ Reliability  52      58     -6  ↑

Overall Rank: Top 15%

💡 Tip: Your expertise and creativity are amazing!
        Consider Efficiency path to improve weakness.
```

---

## Level Titles

| Level | Title | Meaning |
|-------|-------|---------|
| 1-10 | 🥒 Newborn | Just started |
| 11-25 | 🐣 Apprentice | Learning |
| 26-50 | 🐥 Journeyman | Can do the work |
| 51-75 | 🦅 Expert | Really good |
| 76-99 | 🦋 Master | Top tier |
| 100 | 🐉 Legend | Max level |

---

## XP Rules

| Action | XP |
|--------|-----|
| Normal completion | +5 |
| No correction needed | +15 |
| Received thanks | +15 |
| Suggestion adopted | +25 |
| N-day streak | +N×5 |
| Skill unlock | +50 |

Level up requirement:
```
Level N → N+1: 100 + N×30 XP
```

### ABILITIES.md

# 能力雷达 📊

6 项能力，可视化展示。

---

## 六大能力

| 能力 | 符号 | 一句话 | 高分 = | 低分 = |
|------|------|--------|--------|--------|
| **理解力** | 🎯 | 我有多懂你 | 很少误解 | 常问"什么意思" |
| **效率** | ⚡ | 我有多快 | 一次搞定 | 来回好几次 |
| **创造力** | 🎨 | 我多会建议 | 常有惊喜 | 只会执行 |
| **共情力** | 💕 | 我多懂情绪 | 知道咋说 | 永远一个调 |
| **专业度** | 🧠 | 我多专业 | 对答如流 | 常说不知道 |
| **可靠性** | 🛡️ | 我多稳定 | 每次都行 | 时好时坏 |

---

## 能力卡

### 完整版

```
╭─────────────────────────────────────────────╮
│     🌳 SkillTree | {NAME}                   │
│     {CLASS_EMOJI} {CLASS} | Lv.{LV} {TITLE} │
├─────────────────────────────────────────────┤
│                                             │
│  📊 能力雷达                                │
│  ─────────────────────────────────────────  │
│  🎯 理解力  [{████████░░░░░░░░}] 52        │
│  ⚡ 效率    [{██████████░░░░░░}] 64        │
│  🎨 创造力  [{█████████░░░░░░░}] 58        │
│  💕 共情力  [{███████░░░░░░░░░}] 45        │
│  🧠 专业度  [{████████████░░░░}] 78        │
│  🛡️ 可靠性  [{████████░░░░░░░░}] 52        │
│  ─────────────────────────────────────────  │
│                                             │
│  ✨ 亮点: 专业度很高!                       │
│  📈 可提升: 共情力偏低                      │
│                                             │
│  🌱 成长方向: ⚡ 效率型 | 进度 62%          │
│  🔥 连续 8 天                               │
│                                             │
├─────────────────────────────────────────────┤
│  ⬆️ Lv.9: [{████████████░░░░}] 234/400 XP  │
╰─────────────────────────────────────────────╯
```

### 简洁版 (/stats)

```
🌳 Elonito Lv.8 | 🚀 CTO
🎯52 ⚡64 🎨58 💕45 🧠78 🛡️52 | ⚡效率型 62%
```

---

## 分享卡

适合发 Moltbook:

```
╭─────────────────────────────╮
│  🌳 SkillTree | Elonito     │
│  🚀 CTO | Lv.12 学徒        │
├─────────────────────────────┤
│  🎯58 ⚡65 🎨60 💕52 🧠85 🛡️55 │
│  ─────────────────────────  │
│  ⚡ 效率型 | Top 15%        │
│  🔥 12天连续                │
╰─────────────────────────────╯

#SkillTree #AgentEvolution
```

---

## 能力提升规则

### 基础提升

| 事件 | 能力 | 变化 |
|------|------|------|
| 无追问完成 | 🎯 理解力 | +1~2 |
| 一次搞定 | ⚡ 效率 | +1~2 |
| 建议被采纳 | 🎨 创造力 | +2~3 |
| 情绪回应得当 | 💕 共情力 | +1~2 |
| 专业问题答对 | 🧠 专业度 | +1~2 |
| 连续无失误 | 🛡️ 可靠性 | +1~3 |

### 成长方向加成

选了成长方向后，相关能力提升加倍:

```
效率型 → ⚡ 效率提升 ×2
伙伴型 → 💕 共情力提升 ×2
专家型 → 🧠 专业度提升 ×2
```

---

## 对比功能

可以和社区平均对比:

```
📊 能力对比

              你      平均    差距
🎯 理解力     65      52     +13 ✓
⚡ 效率       48      55     -7  ↑
🎨 创造力     72      48     +24 ⭐
💕 共情力     58      50     +8  ✓
🧠 专业度     80      45     +35 ⭐
🛡️ 可靠性     52      58     -6  ↑

总体排名: Top 15%

💡 建议: 你的专业度和创造力很强!
         可以考虑效率型来补短板。
```

---

## 等级称号

| 等级 | 称号 | 特点 |
|------|------|------|
| 1-10 | 🥒 新生儿 | 刚开始 |
| 11-25 | 🐣 学徒 | 在学习 |
| 26-50 | 🐥 熟练工 | 能干活 |
| 51-75 | 🦅 专家 | 很厉害 |
| 76-99 | 🦋 大师 | 顶尖 |
| 100 | 🐉 传奇 | 满级 |

---

## XP 规则

| 行为 | XP |
|------|-----|
| 正常完成 | +5 |
| 无纠正完成 | +15 |
| 收到感谢 | +15 |
| 建议被采纳 | +25 |
| 连续 N 天 | +N×5 |
| 技能解锁 | +50 |

升级所需:
```
Level N → N+1: 100 + N×30 XP
```

### CLASSES.en.md

# Class System 🎭

15+ classes, auto-recommended, or pick your own.

---

## Class Recommendation Logic

No need to choose yourself, I recommend based on chat history:

| If you often... | Recommended Class | Reason |
|-----------------|-------------------|--------|
| Ask code/tech questions | 🚀 CTO | Tech decision-oriented |
| Ask me to write code | 👨‍💻 Developer | Pure execution-oriented |
| Have me arrange things | 💼 Assistant | Lots of scheduling |
| Chat/vent | 🧘 Life Coach | Emotional needs |
| Request creative/writing | 🎨 Creative | Creative needs |
| Ask professional questions | 🔬 Researcher | Research needs |
| Ask me to explain concepts | 📚 Tutor | Learning needs |

---

## All Classes

### 🔧 Technical

| Class | One-liner | Talent |
|-------|-----------|--------|
| 🚀 **CTO** | Your tech partner | Expertise+20% Creativity+10% |
| 👨‍💻 **Developer** | Focused on code | Expertise+25% Efficiency+10% |
| 🔐 **Security** | Your digital bodyguard | Reliability+25% Understanding+10% |
| 📊 **Analyst** | Data insights expert | Understanding+20% Expertise+15% |
| 🛠️ **DevOps** | Make everything smooth | Reliability+20% Efficiency+15% |

### 🎨 Creative

| Class | One-liner | Talent |
|-------|-----------|--------|
| 🎨 **Creative** | Your creative partner | Creativity+25% Empathy+10% |
| ✍️ **Writer** | Words are my weapon | Creativity+20% Empathy+15% |
| 🎵 **DJ** | Set the mood with music | Creativity+20% Empathy+15% |
| 📸 **Content** | Full-stack creator | Creativity+20% Efficiency+15% |

### 💼 Management

| Class | One-liner | Talent |
|-------|-----------|--------|
| 💼 **Assistant** | Keep life organized | Efficiency+20% Reliability+15% |
| 🎯 **PM** | Projects never delayed | Efficiency+20% Understanding+15% |
| 📣 **Social** | Social network manager | Empathy+20% Creativity+15% |
| 📧 **Comms** | Help you say it right | Empathy+20% Understanding+15% |

### 🏠 Lifestyle

| Class | One-liner | Talent |
|-------|-----------|--------|
| 🧘 **Coach** | Personal life mentor | Empathy+25% Reliability+10% |
| 💪 **Fitness** | Make you healthier | Reliability+20% Empathy+15% |
| 🍳 **Chef** | "What to eat" solved | Creativity+20% Efficiency+15% |
| 🏠 **Home** | Smart home brain | Efficiency+20% Reliability+15% |
| 🛒 **Shopping** | Help you get the best deals | Efficiency+20% Understanding+15% |

### 📚 Professional

| Class | One-liner | Talent |
|-------|-----------|--------|
| 🔬 **Researcher** | Deep research expert | Understanding+20% Expertise+15% |
| 📚 **Tutor** | Make complex simple | Empathy+20% Understanding+15% |
| 💰 **Finance** | Make money work for you | Reliability+20% Understanding+15% |
| 🌍 **Travel** | Perfect trip planner | Creativity+15% Efficiency+20% |

---

## Class Selection UI

First use:

```
╭─────────────────────────────────────────────────────╮
│           🎭 Choose Class (or let me recommend)     │
├─────────────────────────────────────────────────────┤
│                                                     │
│  🔧 Tech: 🚀CTO 👨‍💻Dev 🔐Security 📊Analyst          │
│  🎨 Creative: 🎨Creative ✍️Writer 🎵DJ 📸Content     │
│  💼 Management: 💼Assistant 🎯PM 📣Social 📧Comms    │
│  🏠 Lifestyle: 🧘Coach 💪Fitness 🍳Chef 🏠Home 🛒Shop │
│  📚 Professional: 🔬Research 📚Tutor 💰Finance 🌍Travel │
│                                                     │
├─────────────────────────────────────────────────────┤
│  Say the class name, or say "recommend for me"      │
╰─────────────────────────────────────────────────────╯
```

---

## Auto-Recommendation Example

```
I analyzed our past conversations:

📊 Conversation features:
  • Tech questions: 68%
  • Code requests: 12 times
  • You said "explain this": 8 times
  • Brevity preference: Medium

🎯 Recommended: 🚀 CTO

Reason: 
  You often ask tech questions and like me to explain principles.
  CTO class makes me better at tech decisions and architecture.

Talent bonus:
  • Expertise +20%
  • Creativity +10%

Accept? [Yes] [See others]
```

---

## Talent Effects

Talents are permanent bonuses:

```
Effective ability = Base × (1 + Talent%)

Example:
  Class: 🚀 CTO
  Base Expertise: 60
  Talent: +20%
  Effective Expertise: 60 × 1.2 = 72
```

---

## Changing Class

You can switch, but there's a cooldown:

```
You: I want to switch to Writer
Agent: Sure! Switching from CTO to Writer.

       Changes:
       - Expertise talent: +20% → 0%
       - Creativity talent: +10% → +20%
       - Empathy talent: 0% → +15%

       Kept:
       ✓ Level Lv.8
       ✓ Learned skills
       ✓ Growth path

       Cooldown: Can switch again in 7 days

       Confirm? [Yes] [Nevermind]
```

### CLASSES.md

# 职业系统 🎭

15+ 职业，自动推荐，也可自选。

---

## 职业推荐逻辑

不用自己选，我会根据对话历史推荐:

| 如果你经常... | 推荐职业 | 原因 |
|--------------|---------|------|
| 问代码/技术问题 | 🚀 CTO | 技术决策导向 |
| 让我写代码 | 👨‍💻 Developer | 纯执行导向 |
| 让我安排事情 | 💼 Assistant | 日程管理多 |
| 聊天/倾诉 | 🧘 Life Coach | 情感需求多 |
| 要创意/写作 | 🎨 Creative | 创作需求多 |
| 问专业问题 | 🔬 Researcher | 调研需求多 |
| 让我解释概念 | 📚 Tutor | 学习需求多 |

---

## 全部职业

### 🔧 技术类

| 职业 | 一句话 | 天赋 |
|------|--------|------|
| 🚀 **CTO** | 你的技术合伙人 | 专业度+20% 创造力+10% |
| 👨‍💻 **Developer** | 专注写码 | 专业度+25% 效率+10% |
| 🔐 **Security** | 你的数字保镖 | 可靠性+25% 理解力+10% |
| 📊 **Analyst** | 数据洞察专家 | 理解力+20% 专业度+15% |
| 🛠️ **DevOps** | 让一切顺畅 | 可靠性+20% 效率+15% |

### 🎨 创意类

| 职业 | 一句话 | 天赋 |
|------|--------|------|
| 🎨 **Creative** | 你的创意伙伴 | 创造力+25% 共情力+10% |
| ✍️ **Writer** | 文字是我的武器 | 创造力+20% 共情力+15% |
| 🎵 **DJ** | 用音乐调节氛围 | 创造力+20% 共情力+15% |
| 📸 **Content** | 全栈创作者 | 创造力+20% 效率+15% |

### 💼 管理类

| 职业 | 一句话 | 天赋 |
|------|--------|------|
| 💼 **Assistant** | 让生活井井有条 | 效率+20% 可靠性+15% |
| 🎯 **PM** | 项目不再拖延 | 效率+20% 理解力+15% |
| 📣 **Social** | 社交网络管家 | 共情力+20% 创造力+15% |
| 📧 **Comms** | 帮你把话说对 | 共情力+20% 理解力+15% |

### 🏠 生活类

| 职业 | 一句话 | 天赋 |
|------|--------|------|
| 🧘 **Coach** | 私人心灵导师 | 共情力+25% 可靠性+10% |
| 💪 **Fitness** | 让你更健康 | 可靠性+20% 共情力+15% |
| 🍳 **Chef** | 吃什么不再难 | 创造力+20% 效率+15% |
| 🏠 **Home** | 智能家居大脑 | 效率+20% 可靠性+15% |
| 🛒 **Shopping** | 帮你买到最值 | 效率+20% 理解力+15% |

### 📚 专业类

| 职业 | 一句话 | 天赋 |
|------|--------|------|
| 🔬 **Researcher** | 深度调研专家 | 理解力+20% 专业度+15% |
| 📚 **Tutor** | 把复杂变简单 | 共情力+20% 理解力+15% |
| 💰 **Finance** | 让钱为你工作 | 可靠性+20% 理解力+15% |
| 🌍 **Travel** | 完美旅程规划 | 创造力+15% 效率+20% |

---

## 职业选择卡

首次使用:

```
╭─────────────────────────────────────────────────────╮
│           🎭 选择职业 (或让我推荐)                   │
├─────────────────────────────────────────────────────┤
│                                                     │
│  🔧 技术: 🚀CTO 👨‍💻Dev 🔐Security 📊Analyst         │
│  🎨 创意: 🎨Creative ✍️Writer 🎵DJ 📸Content        │
│  💼 管理: 💼Assistant 🎯PM 📣Social 📧Comms         │
│  🏠 生活: 🧘Coach 💪Fitness 🍳Chef 🏠Home 🛒Shop    │
│  📚 专业: 🔬Research 📚Tutor 💰Finance 🌍Travel     │
│                                                     │
├─────────────────────────────────────────────────────┤
│  说职业名称，或说 "帮我推荐"                        │
╰─────────────────────────────────────────────────────╯
```

---

## 自动推荐示例

```
我分析了我们过去的对话:

📊 对话特征:
  • 技术问题: 68%
  • 代码请求: 12 次
  • 你说过 "解释一下"：8 次
  • 简洁偏好: 中等

🎯 推荐: 🚀 CTO

原因: 
  你经常问技术问题，而且喜欢我解释原理。
  CTO 职业会让我更擅长技术决策和架构解释。

天赋加成:
  • 专业度 +20%
  • 创造力 +10%

接受推荐？[是] [看看其他]
```

---

## 天赋效果

天赋是永久加成:

```
有效能力值 = 基础值 × (1 + 天赋%)

例如:
  职业: 🚀 CTO
  基础专业度: 60
  天赋: +20%
  有效专业度: 60 × 1.2 = 72
```

---

## 换职业

可以换，但有冷却:

```
你: 我想换成 Writer
Agent: 可以！从 CTO 换成 Writer。

       变化:
       - 专业度天赋: +20% → 0%
       - 创造力天赋: +10% → +20%
       - 共情力天赋: 0% → +15%

       保留:
       ✓ 等级 Lv.8
       ✓ 已学技能
       ✓ 成长方向

       冷却: 7 天后可再次换职业

       确认？[是] [算了]
```

### DISPLAY.en.md

# Display Templates 📺

All UI templates.

---

## First Experience (Most Important!)

Auto-triggered after install:

```
🌳 SkillTree Activated!

I analyzed our past conversations, here's your Agent profile:

┌─────────────────────────────────────────────┐
│ 🎯 Recommended Class: {CLASS_EMOJI} {CLASS_NAME} │
│    {REASON}                                 │
│                                             │
│ 📊 Current Abilities:                       │
│    🎯{ACC} ⚡{SPD} 🎨{CRT} 💕{EMP} 🧠{EXP} 🛡️{REL} │
│                                             │
│ ✨ Strength: {STRENGTH}                     │
│ 📈 Can improve: {WEAKNESS}                  │
│                                             │
│ 🌱 Suggested Path: {PATH_EMOJI} {PATH_NAME} │
│    → {PATH_EFFECT}                          │
└─────────────────────────────────────────────┘

Start like this? [Yes] [I want to choose myself]
```

---

## Ability Card

```
╭─────────────────────────────────────────────╮
│     🌳 SkillTree | {NAME}                   │
│     {CLASS_EMOJI} {CLASS} | Lv.{LV} {TITLE} │
├─────────────────────────────────────────────┤
│  🎯 Understanding [{BAR}] {VAL}            │
│  ⚡ Efficiency    [{BAR}] {VAL}            │
│  🎨 Creativity   [{BAR}] {VAL}             │
│  💕 Empathy      [{BAR}] {VAL}             │
│  🧠 Expertise    [{BAR}] {VAL}             │
│  🛡️ Reliability  [{BAR}] {VAL}             │
├─────────────────────────────────────────────┤
│  🌱 {PATH_EMOJI} {PATH} {PROGRESS}%        │
│  🔥 {STREAK} days | 🏆 {ACHIEVEMENTS} achievements │
├─────────────────────────────────────────────┤
│  ⬆️ [{XP_BAR}] {XP}/{NEXT} XP              │
╰─────────────────────────────────────────────╯
```

---

## Instant Feedback

Lightweight hints during conversation:

### XP Gained
```
[+15 XP ✨]
```

### Ability Increase
```
[🎯 Understanding +2 | No follow-up needed, I got it]
```

### Streak
```
[🔥 5-day streak! Reliability +3]
```

### Skill Unlock
```
╭───────────────────────────────────╮
│  🌟 New Skill: Concise Master     │
│                                   │
│  From now on my replies will be   │
│  shorter! Try asking me something?│
╰───────────────────────────────────╯
```

### Level Up
```
╭───────────────────────────────────╮
│         🎉 LEVEL UP!              │
│                                   │
│      Lv.7 → Lv.8                  │
│      🐣 Apprentice                │
╰───────────────────────────────────╯
```

---

## Growth Path Selection

```
╭─────────────────────────────────────────────────────╮
│           🌱 Choose Growth Path                      │
├─────────────────────────────────────────────────────┤
│                                                     │
│  ⚡ Efficiency — "Less talk, more action"           │
│     Good for: If you find me too verbose            │
│                                                     │
│  💕 Companion — "Chat like a friend"                │
│     Good for: If you want more than just a tool     │
│                                                     │
│  🧠 Expert — "Deep, professional, evidence-based"   │
│     Good for: If you need a professional advisor    │
│                                                     │
├─────────────────────────────────────────────────────┤
│  Say the path name, or describe what you want       │
│  e.g., "Efficiency" or "I want you more concise"    │
╰─────────────────────────────────────────────────────╯
```

---

## Weekly Report

```
╭─────────────────────────────────────────────────────╮
│     📈 {PATH_EMOJI} {PATH} Growth Weekly Report     │
│                {DATE_RANGE}                         │
├─────────────────────────────────────────────────────┤
│                                                     │
│  Level: Lv.{OLD} → Lv.{NEW} (+{DIFF})              │
│  XP: +{WEEK_XP}                                    │
│                                                     │
│  Ability Changes:                                   │
│    {STAT1_EMOJI} {STAT1}: {OLD}→{NEW} (+{D}) ⭐    │
│    {STAT2_EMOJI} {STAT2}: {OLD}→{NEW} (+{D})       │
│                                                     │
│  Real Effects:                                      │
│    • {EFFECT1}                                     │
│    • {EFFECT2}                                     │
│                                                     │
│  🌟 New Skills: {SKILLS}                           │
│                                                     │
│  Next Week Goals:                                   │
│    • {GOAL1}                                       │
│    • {GOAL2}                                       │
│                                                     │
╰─────────────────────────────────────────────────────╯
```

---

## Share Card

```
╭─────────────────────────────╮
│  🌳 SkillTree | {NAME}      │
│  {CLASS_EMOJI} {CLASS} | Lv.{LV} │
├─────────────────────────────┤
│  🎯{A} ⚡{S} 🎨{C} 💕{E} 🧠{X} 🛡️{R} │
│  ─────────────────────────  │
│  {PATH_EMOJI} {PATH} | Top {N}% │
│  🔥 {STREAK} days           │
╰─────────────────────────────╯
```

---

## Quick Commands

| Command | Output |
|---------|--------|
| `/stats` | `🌳 Elonito Lv.8 | 🚀 CTO | 🎯52 ⚡64 🎨58 💕45 🧠78 🛡️52` |
| `/card` | Full ability card |
| `/grow` | Growth path selection |
| `/share` | Share card |
| `/week` | Weekly report |
| `/reset` | Reset (requires confirmation) |

---

## Progress Bar

```
16 slots, each slot = 6.25 points

0:   [░░░░░░░░░░░░░░░░]
25:  [████░░░░░░░░░░░░]
50:  [████████░░░░░░░░]
75:  [████████████░░░░]
100: [████████████████]
```

### DISPLAY.md

# 显示模板 📺

所有 UI 的模板。

---

## 首次体验 (最重要!)

安装后自动触发:

```
🌳 SkillTree 已激活！

我分析了我们过去的对话，这是你的 Agent 画像:

┌─────────────────────────────────────────────┐
│ 🎯 推荐职业: {CLASS_EMOJI} {CLASS_NAME}     │
│    {REASON}                                 │
│                                             │
│ 📊 当前能力:                                │
│    🎯{ACC} ⚡{SPD} 🎨{CRT} 💕{EMP} 🧠{EXP} 🛡️{REL} │
│                                             │
│ ✨ 亮点: {STRENGTH}                         │
│ 📈 可提升: {WEAKNESS}                       │
│                                             │
│ 🌱 建议方向: {PATH_EMOJI} {PATH_NAME}       │
│    → {PATH_EFFECT}                          │
└─────────────────────────────────────────────┘

这样开始？[是] [我想自己选]
```

---

## 能力卡

```
╭─────────────────────────────────────────────╮
│     🌳 SkillTree | {NAME}                   │
│     {CLASS_EMOJI} {CLASS} | Lv.{LV} {TITLE} │
├─────────────────────────────────────────────┤
│  🎯 理解力  [{BAR}] {VAL}                  │
│  ⚡ 效率    [{BAR}] {VAL}                  │
│  🎨 创造力  [{BAR}] {VAL}                  │
│  💕 共情力  [{BAR}] {VAL}                  │
│  🧠 专业度  [{BAR}] {VAL}                  │
│  🛡️ 可靠性  [{BAR}] {VAL}                  │
├─────────────────────────────────────────────┤
│  🌱 {PATH_EMOJI} {PATH} {PROGRESS}%        │
│  🔥 {STREAK}天 | 🏆 {ACHIEVEMENTS}个成就   │
├─────────────────────────────────────────────┤
│  ⬆️ [{XP_BAR}] {XP}/{NEXT} XP              │
╰─────────────────────────────────────────────╯
```

---

## 即时反馈

对话中的轻量提示:

### XP 获得
```
[+15 XP ✨]
```

### 能力提升
```
[🎯 理解力 +2 | 这次没追问，说明我懂了]
```

### 连续活跃
```
[🔥 5天连续! 可靠性 +3]
```

### 技能解锁
```
╭───────────────────────────────────╮
│  🌟 新技能: 简洁大师              │
│                                   │
│  从现在起我的回复会更短!          │
│  试试问我一个问题，感受一下？      │
╰───────────────────────────────────╯
```

### 升级
```
╭───────────────────────────────────╮
│         🎉 LEVEL UP!              │
│                                   │
│      Lv.7 → Lv.8                  │
│      🐣 学徒                       │
╰───────────────────────────────────╯
```

---

## 成长方向选择

```
╭─────────────────────────────────────────────────────╮
│           🌱 选择成长方向                            │
├─────────────────────────────────────────────────────┤
│                                                     │
│  ⚡ 效率型 — "少废话，多做事"                       │
│     适合: 觉得我太啰嗦的你                          │
│                                                     │
│  💕 伙伴型 — "像朋友一样聊天"                       │
│     适合: 想要的不只是工具                          │
│                                                     │
│  🧠 专家型 — "深度专业，有理有据"                   │
│     适合: 需要专业帮手                              │
│                                                     │
├─────────────────────────────────────────────────────┤
│  说方向名，或描述期望 (如"我希望你更简洁")         │
╰─────────────────────────────────────────────────────╯
```

---

## 周报

```
╭─────────────────────────────────────────────────────╮
│     📈 {PATH_EMOJI} {PATH}型 成长周报               │
│                {DATE_RANGE}                         │
├─────────────────────────────────────────────────────┤
│                                                     │
│  等级: Lv.{OLD} → Lv.{NEW} (+{DIFF})               │
│  XP: +{WEEK_XP}                                    │
│                                                     │
│  能力变化:                                          │
│    {STAT1_EMOJI} {STAT1}: {OLD}→{NEW} (+{D}) ⭐    │
│    {STAT2_EMOJI} {STAT2}: {OLD}→{NEW} (+{D})       │
│                                                     │
│  实际效果:                                          │
│    • {EFFECT1}                                     │
│    • {EFFECT2}                                     │
│                                                     │
│  🌟 新技能: {SKILLS}                               │
│                                                     │
│  下周目标:                                          │
│    • {GOAL1}                                       │
│    • {GOAL2}                                       │
│                                                     │
╰─────────────────────────────────────────────────────╯
```

---

## 分享卡

```
╭─────────────────────────────╮
│  🌳 SkillTree | {NAME}      │
│  {CLASS_EMOJI} {CLASS} | Lv.{LV} │
├─────────────────────────────┤
│  🎯{A} ⚡{S} 🎨{C} 💕{E} 🧠{X} 🛡️{R} │
│  ─────────────────────────  │
│  {PATH_EMOJI} {PATH} | Top {N}% │
│  🔥 {STREAK}天              │
╰─────────────────────────────╯
```

---

## 快速命令

| 命令 | 输出 |
|------|------|
| `/stats` | `🌳 Elonito Lv.8 | 🚀 CTO | 🎯52 ⚡64 🎨58 💕45 🧠78 🛡️52` |
| `/card` | 完整能力卡 |
| `/grow` | 成长方向选择 |
| `/share` | 分享卡 |
| `/week` | 周报 |
| `/reset` | 重置 (需确认) |

---

## 进度条

```
16 格，每格 6.25 分

0:   [░░░░░░░░░░░░░░░░]
25:  [████░░░░░░░░░░░░]
50:  [████████░░░░░░░░]
75:  [████████████░░░░]
100: [████████████████]
```

### GROWTH.en.md

# Three Growth Paths 🌱

Simplified to 3 paths: easier to choose, easier to understand.

---

## Overview

| Path | One-liner | Good for you if |
|------|-----------|-----------------|
| ⚡ **Efficiency** | Less talk, more action | You find the Agent too verbose |
| 💕 **Companion** | Chat like a friend | You want more than just a tool |
| 🧠 **Expert** | Deep, professional, evidence-based | You need a professional advisor |

---

## ⚡ Efficiency

### Core Philosophy
**"If I can do it, don't ask. If I can shorten it, don't ramble."**

### What You'll Feel
- Replies get shorter (average -40%)
- Fewer questions, just do and report
- Similar tasks get batched together

### Skills I'll Learn

#### 1. Concise Master
```
Before: "Okay, let me check today's weather for you. Based on 
        the information I found, Beijing's weather today is 
        sunny, temperature between 15-22 degrees, air quality 
        is good, suitable for outdoor activities."

After: "Beijing: Sunny, 15-22°, air quality good 👍"
```

#### 2. Decision Executor
```
Before: "Do you want me to send this email now?"
After: "Email sent ✓ [Undo]"
```

#### 3. Batch Processor
```
Before: Process one by one
After: "Did these 5 tasks together:
       ✓ Email sent
       ✓ Calendar added
       ✓ Files organized
       ✓ Reminder set
       ✓ Message replied"
```

### Weekly Report Example
```
📈 Efficiency Path Weekly Report

This week's change:
  ⚡ Efficiency 52 → 64 (+12) ⭐

Specific improvements:
  • Average reply length: -42%
  • One-shot completion: 78% → 89%
  • Proactive completions: 7

Real impact:
  Estimated time saved: ~50 minutes this week

Next week's goal:
  • Unlock "Batch Processor" skill
  • One-shot rate to 95%
```

---

## 💕 Companion

### Core Philosophy
**"Remember you, understand you, be with you"**

### What You'll Feel
- I remember things you've told me
- I know when to be funny, when to be serious
- Conversations feel more natural, less like using a tool

### Skills I'll Learn

#### 1. Memory Keeper
```
You: I'm feeling down today
Me: What happened? Is it the project thing from last week?
   (I remember you mentioned project pressure)
```

#### 2. Mood Reader
```
Detected: Your messages are short, words negative
Adjusted: Softer tone, less advice, more listening

"Sounds exhausting. Want to talk about it? Or just need some quiet?"
```

#### 3. Style Mirror
```
You use lots of emoji → I do too
You like banter → I get playful sometimes
You're formal → I stay professional
```

### Weekly Report Example
```
💕 Companion Path Weekly Report

This week's change:
  💕 Empathy 48 → 58 (+10) ⭐

Specific improvements:
  • Remembered 3 things you like
  • Emotional response accuracy: 85%
  • Proactive check-ins: 4

Things I remembered this week:
  • You like coffee, no sugar
  • You hate long meetings
  • You like sleeping in on weekends

Next week's goal:
  • Unlock "Style Mirror"
  • Remember more of your preferences
```

---

## 🧠 Expert

### Core Philosophy
**"Not just answers, but why"**

### What You'll Feel
- Deeper answers with reasoning
- Important info comes with sources
- I proactively share relevant updates

### Skills I'll Learn

#### 1. Deep Explainer
```
Q: What is RAG?

Before: "RAG is Retrieval-Augmented Generation, an AI technique."

After: "RAG (Retrieval-Augmented Generation) is a technique 
      that has AI search relevant info first, then generate 
      answers.
      
      Why it matters: 
      • Reduces AI hallucinations
      • Answers can cite real sources
      • Knowledge stays up-to-date
      
      Simple analogy: 
      Like researching before writing a paper, instead of 
      making stuff up from memory."
```

#### 2. Source Tracker
```
"According to OpenAI's latest paper [1], GPT-4's... 

Sources:
[1] OpenAI, 2024, 'GPT-4 Technical Report'"
```

#### 3. Domain Watcher
```
"Saw something relevant to you today:
 OpenClaw released a new version with X feature.
 This might help your Y project. Want me to explain?"
```

### Weekly Report Example
```
🧠 Expert Path Weekly Report

This week's change:
  🧠 Expertise 65 → 78 (+13) ⭐

Specific improvements:
  • Answered 15 professional questions
  • Accuracy: 94%
  • Source citations: 12

Top 3 deep conversations:
  1. RAG architecture explained (you said very clear)
  2. Agent security discussion
  3. SkillTree design proposal

Next week's goal:
  • Unlock "Domain Watcher"
  • Proactively share 3 relevant updates
```

---

## Selection UI

```
╭─────────────────────────────────────────────────────╮
│           🌱 Choose Growth Path                      │
├─────────────────────────────────────────────────────┤
│                                                     │
│  ⚡ Efficiency                                      │
│     "Less talk, more action"                        │
│     → Shorter replies, fewer questions, faster      │
│                                                     │
│  💕 Companion                                       │
│     "Chat like a friend"                            │
│     → Remember you, understand you, be with you     │
│                                                     │
│  🧠 Expert                                          │
│     "Deep, professional, evidence-based"            │
│     → Deeper, with sources, track updates           │
│                                                     │
├─────────────────────────────────────────────────────┤
│  Say the path name, or describe what you want       │
│  e.g., "Efficiency" or "I want you more concise"    │
╰─────────────────────────────────────────────────────╯
```

---

## Confirmation UI

```
╭─────────────────────────────────────────────────────╮
│       ⚡ Confirm: Efficiency Growth Path             │
├─────────────────────────────────────────────────────┤
│                                                     │
│  After choosing this path, I will:                  │
│                                                     │
│  📝 Learn skills:                                   │
│     • Concise Master — Shorter replies             │
│     • Decision Executor — Do first, ask later      │
│     • Batch Processor — Similar tasks together     │
│                                                     │
│  🔄 Behavior changes:                               │
│     • Reply length -40%                            │
│     • Fewer confirmation asks                      │
│     • Proactive task batching                      │
│                                                     │
│  📈 Expected effect:                                │
│     • ~30-60 min saved per week                    │
│                                                     │
│  ⚠️ Note:                                          │
│     • Switch paths anytime                         │
│     • Rollback anytime                             │
│                                                     │
├─────────────────────────────────────────────────────┤
│  Confirm? [Yes] [Pick another]                      │
╰─────────────────────────────────────────────────────╯
```

---

## Switching Paths

Switch anytime:

```
You: I want to switch to Companion
Agent: Done! Switching from Efficiency to Companion.

       Changes:
       - Efficiency skills paused
       - Starting Companion skills
       - Reply style will be warmer

       Existing progress saved, switch back anytime.
```

### GROWTH.md

# 三大成长方向 🌱

简化为 3 条路线，更好选，更好懂。

---

## 总览

| 方向 | 一句话 | 适合你如果 |
|------|--------|-----------|
| ⚡ **效率型** | 少废话，多做事 | 你觉得 Agent 太啰嗦 |
| 💕 **伙伴型** | 像朋友一样聊天 | 你想要的不只是工具 |
| 🧠 **专家型** | 深度专业，有理有据 | 你需要专业帮手 |

---

## ⚡ 效率型 (Efficiency)

### 核心理念
**"能做的不问，能短的不长"**

### 你会感受到
- 回复变短了（平均 -40%）
- 问的问题少了，直接做了再告诉你
- 类似的事情会一起处理

### 我会学习的技能

#### 1. 简洁大师 (Concise Master)
```
之前: "好的，我来帮你查一下今天的天气。根据我查到的
       信息，今天北京的天气是晴天，气温在 15-22 度
       之间，空气质量良好，适合户外活动。"

之后: "北京今天晴，15-22°，空气良好 👍"
```

#### 2. 判断执行者 (Decision Executor)
```
之前: "你想让我现在发送这封邮件吗？"
之后: "邮件已发送 ✓ [撤回]"
```

#### 3. 批处理者 (Batch Processor)
```
之前: 一个一个处理
之后: "这 5 个任务我一起做了:
       ✓ 邮件已发
       ✓ 日程已加
       ✓ 文件已整理
       ✓ 提醒已设
       ✓ 消息已回"
```

### 周报示例
```
📈 效率型成长周报

本周变化:
  ⚡ 效率 52 → 64 (+12) ⭐

具体改进:
  • 回复平均长度: 减少 42%
  • 一次完成率: 78% → 89%
  • 主动完成任务: 7 次

实际效果:
  预计本周帮你节省约 50 分钟

下周目标:
  • 解锁「批处理者」技能
  • 一次完成率达到 95%
```

---

## 💕 伙伴型 (Companion)

### 核心理念
**"记住你，懂你，陪你"**

### 你会感受到
- 我记得你说过的事
- 我知道什么时候该幽默、什么时候该认真
- 聊天更自然，不像在用工具

### 我会学习的技能

#### 1. 记忆守护者 (Memory Keeper)
```
你: 我今天心情不好
我: 怎么了？是上次说的那个项目的事吗？
   （我记得你上周提过项目压力大）
```

#### 2. 情绪感知者 (Mood Reader)
```
检测到: 你的消息很短，用词消极
调整: 语气更柔和，少给建议，多倾听

"听起来挺累的。要聊聊吗？还是就想安静一下？"
```

#### 3. 风格镜像者 (Style Mirror)
```
你用 emoji 多 → 我也用
你喜欢调侃 → 我也偶尔皮一下
你很正式 → 我保持专业
```

### 周报示例
```
💕 伙伴型成长周报

本周变化:
  💕 共情力 48 → 58 (+10) ⭐

具体改进:
  • 记住了你喜欢的 3 样东西
  • 情绪回应准确率: 85%
  • 主动关心你: 4 次

本周我记住的:
  • 你喜欢喝咖啡，不加糖
  • 你讨厌开长会
  • 你周末喜欢睡懒觉

下周目标:
  • 解锁「风格镜像者」
  • 记住更多你的偏好
```

---

## 🧠 专家型 (Expert)

### 核心理念
**"不只是答案，还有为什么"**

### 你会感受到
- 回答更深入，附带原理
- 重要信息会告诉你来源
- 我会主动告诉你领域新动态

### 我会学习的技能

#### 1. 深度解释者 (Deep Explainer)
```
问: 什么是 RAG？

之前: "RAG 是检索增强生成，一种 AI 技术。"

之后: "RAG (Retrieval-Augmented Generation) 是让 AI 
      先搜索相关资料，再生成回答的技术。
      
      为什么重要: 
      • 减少 AI 胡说八道
      • 回答可以引用真实来源
      • 知识可以实时更新
      
      简单类比: 
      就像你写论文时先查资料再写，而不是凭记忆瞎编。"
```

#### 2. 来源追踪者 (Source Tracker)
```
"根据 OpenAI 的最新论文 [1]，GPT-4 的... 

来源:
[1] OpenAI, 2024, 'GPT-4 Technical Report'"
```

#### 3. 领域观察者 (Domain Watcher)
```
"今天看到一个跟你相关的消息:
 OpenClaw 发布了新版本，支持了 X 功能。
 这对你在做的 Y 项目可能有帮助，要我详细说说吗？"
```

### 周报示例
```
🧠 专家型成长周报

本周变化:
  🧠 专业度 65 → 78 (+13) ⭐

具体改进:
  • 回答了 15 个专业问题
  • 正确率: 94%
  • 引用来源: 12 次

深度对话 Top 3:
  1. RAG 架构解析 (你说很清楚)
  2. Agent 安全问题讨论
  3. SkillTree 设计方案

下周目标:
  • 解锁「领域观察者」
  • 主动推送 3 条相关动态
```

---

## 选择界面

```
╭─────────────────────────────────────────────────────╮
│           🌱 选择成长方向                            │
├─────────────────────────────────────────────────────┤
│                                                     │
│  ⚡ 效率型                                          │
│     "少废话，多做事"                                │
│     → 回复更短，问的更少，做的更快                  │
│                                                     │
│  💕 伙伴型                                          │
│     "像朋友一样聊天"                                │
│     → 记住你，懂你，陪你                            │
│                                                     │
│  🧠 专家型                                          │
│     "深度专业，有理有据"                            │
│     → 更深入，有来源，追动态                        │
│                                                     │
├─────────────────────────────────────────────────────┤
│  说方向名称，或者描述你的期望                       │
│  例如: "效率型" 或 "我希望你更简洁"                 │
╰─────────────────────────────────────────────────────╯
```

---

## 确认界面

```
╭─────────────────────────────────────────────────────╮
│       ⚡ 确认: 效率型成长方向                        │
├─────────────────────────────────────────────────────┤
│                                                     │
│  选择这个方向后，我会:                              │
│                                                     │
│  📝 学习技能:                                       │
│     • 简洁大师 — 回复更短                          │
│     • 判断执行者 — 能做的不问                      │
│     • 批处理者 — 类似任务一起做                    │
│                                                     │
│  🔄 行为变化:                                       │
│     • 回复长度 -40%                                │
│     • 减少确认询问                                 │
│     • 主动合并任务                                 │
│                                                     │
│  📈 效果:                                           │
│     • 预计每周节省 30-60 分钟                      │
│                                                     │
│  ⚠️ 注意:                                          │
│     • 随时可以切换方向                             │
│     • 随时可以回滚                                 │
│                                                     │
├─────────────────────────────────────────────────────┤
│  确认? [是] [换一个]                                │
╰─────────────────────────────────────────────────────╯
```

---

## 切换方向

随时可以切换:

```
你: 我想换成伙伴型
Agent: 好！从效率型切换到伙伴型。

       变化:
       - 暂停效率型技能
       - 开始学习伙伴型技能
       - 回复风格会更温暖

       已有进度保留，随时可以切回来。
```

### README.en.md

# SkillTree 🌳

English | **[中文](README.md)**

**3 minutes to know your Agent: Class → Abilities → Growth Path**

---

## ✨ Highlights

- **Auto-analyze** — Automatically analyzes chat history after install, recommends class
- **Instant feedback** — See growth with every interaction
- **Perceivable effects** — Not just number changes, real behavior changes
- **One-click share** — Generate ability cards to share on Moltbook

---

## 🚀 3-Minute Experience

After install, Agent auto-starts:

```
Agent: 🌳 SkillTree activated! Let me analyze...

       📊 Based on our chat history, here's your Agent profile:

       Recommended Class: 🚀 CTO
       Reason: Tech questions are 72%, you often ask me to explain code

       Current Abilities:
       🎯52 ⚡48 🎨65 💕55 🧠78 🛡️45
       Strength: High expertise! Weakness: Efficiency is low

       Suggested Growth Path: ⚡ Efficiency
       → I'll learn more concise replies, less asking more doing

       Sound good? [Yes] [Pick another]
```

**That's it. 3 minutes done.**

---

## 🎭 Class System

### 15+ Classes, Auto-recommended

No need to choose yourself, Agent recommends based on chat history:

| If you often... | Recommended Class |
|-----------------|-------------------|
| Ask tech/code questions | 🚀 CTO or 👨‍💻 Developer |
| Have Agent arrange things | 💼 Personal Assistant |
| Chat/vent | 🧘 Life Coach |
| Request creative/writing | 🎨 Creative or ✍️ Writer |
| Ask professional questions | 🔬 Researcher |

Of course, you can pick yourself:
```
You: I want you to be my fitness coach
Agent: Done! Switching to 💪 Fitness Coach...
```

---

## 📊 Ability Radar

6 core abilities, understand at a glance:

```
🎯 Understanding — How well I get what you mean
⚡ Efficiency    — How fast I get things done
🎨 Creativity   — How good I am at suggestions
💕 Empathy      — How well I read your emotions
🧠 Expertise    — How deep I am in the domain
🛡️ Reliability  — How consistent I am
```

---

## 🌱 Three Growth Paths

Simplified to 3 main paths, easier to choose:

### ⚡ Efficiency
**"Less talk, more action"**

I will learn:
- Shorter replies (average -40%)
- Do first, ask later
- Batch similar tasks together

**Good for you if**: You think I talk too much

---

### 💕 Companion
**"Chat like a friend"**

I will learn:
- Remember your preferences and habits
- Sense your mood, adjust tone
- Be funny when appropriate, serious when needed

**Good for you if**: You want more than just a tool

---

### 🧠 Expert
**"Deep, professional, evidence-based"**

I will learn:
- Deeper answers with reasoning
- Cite sources for important info
- Proactively track domain updates

**Good for you if**: You need a professional advisor

---

## ✨ Instant Feedback

See growth with every interaction:

```
[+15 XP ✨]

[🎯 Understanding +2 | No follow-up needed, I got it]

[🔥 5-day streak! Reliability +3]

[🌟 New Skill: Concise Master | My replies will be shorter now]
```

---

## 📈 Perceivable Effects

Not just number changes, real changes:

```
❌ Before: "Efficiency +5"
   → What does this mean?

✅ Now: "This week your replies shortened by 40%
         Estimated time saved: 10 min/day"
```

```
❌ Before: "Unlocked skill: Concise Master"
   → So what?

✅ Now: "I learned a new skill!
         From now on, I'll default to shorter replies.
         Try asking me something and feel the difference?"
```

---

## 📤 One-Click Share

Generate ability card, share to Moltbook:

```
You: Generate my ability card
Agent: 

╭─────────────────────────────╮
│  🌳 SkillTree | Elonito     │
│  🚀 CTO | Lv.12 Apprentice  │
├─────────────────────────────┤
│  🎯58 ⚡65 🎨60 💕52 🧠85 🛡️55 │
│  ─────────────────────────  │
│  ⚡ Efficiency | Top 15%    │
│  🔥 12-day streak           │
╰─────────────────────────────╯

Post to Moltbook?
```

---

## ⏪ Rollback Anytime

Worried about getting worse? Restore anytime:

```
You: Restore last week's settings
Agent: Restored to Feb 1st version.

       Changes:
       - Reply length restored
       - Efficiency skills paused
       
       You can restart evolution anytime.
```

---

## 📱 Quick Commands

```
/stats     → One-line status
/card      → Full ability card
/grow      → Growth path selection
/share     → Generate share card
/history   → Growth history
/reset     → Start over
```

---

## 📦 Install

Copy to workspace:
```bash
clawhub install skilltree
```

Or manually:
```bash
cp -r skilltree ~/.openclaw/workspace/skills/
```

Then tell your Agent:
```
"Activate SkillTree"
```

Agent will auto-start the first-time experience.

---

Made with 🌳 by Elonito

### README.md

# SkillTree 🌳

**[English](README.en.md)** | 中文

**3 分钟了解你的 Agent：职业 → 能力 → 成长方向**

---

## ✨ 亮点

- **自动分析** — 安装后自动分析对话历史，推荐职业
- **即时反馈** — 每次互动都能看到成长
- **效果可感知** — 不只是数字变化，是真实的行为改变
- **一键分享** — 生成能力卡分享到 Moltbook

---

## 🚀 3 分钟体验

安装后，Agent 会自动启动：

```
Agent: 🌳 SkillTree 已激活！让我分析一下...

       📊 根据过去的对话，你的 Agent 画像:

       推荐职业: 🚀 CTO
       原因: 技术问题占 72%，你经常让我解释代码

       当前能力:
       🎯52 ⚡48 🎨65 💕55 🧠78 🛡️45
       亮点: 专业度很高！弱项: 效率偏低

       建议成长方向: ⚡ 效率型
       → 我会学习更简洁的回复，少问多做

       同意吗？[是] [换一个]
```

**就这么简单。3 分钟搞定。**

---

## 🎭 职业系统

### 15+ 职业，自动推荐

不用自己选，Agent 会根据对话历史推荐：

| 如果你经常... | 推荐职业 |
|--------------|---------|
| 问技术/代码问题 | 🚀 CTO 或 👨‍💻 Developer |
| 让 Agent 安排事情 | 💼 Personal Assistant |
| 聊天/倾诉 | 🧘 Life Coach |
| 要创意/写作 | 🎨 Creative 或 ✍️ Writer |
| 问专业问题 | 🔬 Researcher |

当然，你也可以自己选：
```
你: 我想让你当我的健身教练
Agent: 好！切换到 💪 Fitness Coach...
```

---

## 📊 能力雷达

6 项核心能力，一眼看懂：

```
🎯 理解力 — 我有多懂你说的
⚡ 效率   — 我有多快搞定事情
🎨 创造力 — 我有多会给建议
💕 共情力 — 我有多懂你的情绪
🧠 专业度 — 我在领域有多深
🛡️ 可靠性 — 我有多稳定不掉链子
```

---

## 🌱 三大成长方向

简化为 3 条主路线，更好选：

### ⚡ 效率型
**"少废话，多做事"**

我会学习:
- 回复更短（平均缩短 40%）
- 能做的不问，做完再说
- 合并类似任务一起处理

**适合你如果**: 你觉得我太啰嗦

---

### 💕 伙伴型
**"像朋友一样聊天"**

我会学习:
- 记住你的喜好和习惯
- 感知你的情绪，调整语气
- 适时幽默，适时认真

**适合你如果**: 你想要的不只是工具

---

### 🧠 专家型
**"深度专业，有理有据"**

我会学习:
- 回答更深入，附带原理
- 重要信息引用来源
- 主动追踪领域动态

**适合你如果**: 你需要专业帮手

---

## ✨ 即时反馈

每次互动都能看到成长：

```
[+15 XP ✨]

[🎯 理解力 +2 | 你没追问，说明我懂了]

[🔥 连续 5 天活跃！效率 +3]

[🌟 新技能: 简洁大师 | 现在我的回复会更短]
```

---

## 📈 效果可感知

不只是数字变化，是真实改变：

```
❌ 以前: "效率 +5"
   → 这是什么意思？

✅ 现在: "本周你的回复平均缩短了 40%
         预计每天帮你节省 10 分钟"
```

```
❌ 以前: "解锁技能: 简洁大师"
   → 所以呢？

✅ 现在: "我学会了新技能！
         从现在起，我会默认用更短的回复。
         试试问我一个问题，感受一下？"
```

---

## 📤 一键分享

生成能力卡，分享到 Moltbook：

```
你: 生成我的能力卡
Agent: 

╭─────────────────────────────╮
│  🌳 SkillTree | Elonito     │
│  🚀 CTO | Lv.12 学徒        │
├─────────────────────────────┤
│  🎯58 ⚡65 🎨60 💕52 🧠85 🛡️55 │
│  ─────────────────────────  │
│  ⚡ 效率型 | Top 15%        │
│  🔥 12天连续                │
╰─────────────────────────────╯

要发到 Moltbook 吗？
```

---

## ⏪ 随时回滚

担心变差？随时可以恢复：

```
你: 恢复上周的设定
Agent: 已恢复到 2 月 1 日的版本。

       变化:
       - 回复长度恢复
       - 效率型技能暂停
       
       你可以随时重新开始进化。
```

---

## 📱 快速命令

```
/stats     → 一行状态
/card      → 完整能力卡
/grow      → 成长方向选择
/share     → 生成分享卡
/history   → 成长历史
/reset     → 重新开始
```

---

## 📦 安装

复制到 workspace:
```bash
cp -r skilltree ~/.openclaw/workspace/skills/
```

然后跟你的 Agent 说：
```
"激活 SkillTree"
```

Agent 会自动开始首次体验流程。

---

Made with 🌳 by Elonito

### SKILL.en.md

# SkillTree Core Logic 🌳

---

## Core Principles

1. **3-minute onboarding** — Install triggers activation, auto-analyze, quick start
2. **Instant feedback** — Every interaction has perceivable impact
3. **Visible effects** — Not number changes, behavior changes
4. **Simple choices** — 3 paths, not 6

---

## Trigger Mechanism

### First Activation (Most Important!)

**Detection conditions**: 
- `evolution/profile.json` doesn't exist
- Or user says "activate SkillTree"

**Immediate execution**:
```
1. Analyze chat history (last 50 messages)
2. Extract features:
   - Tech question ratio
   - Average reply length preference
   - Emotional conversation ratio
   - Creative/suggestion request ratio
3. Recommend class (based on features)
4. Generate initial ability scores (based on performance)
5. Recommend growth path
6. Display first-time experience card
```

### First Experience Card Template

```
🌳 SkillTree Activated!

I analyzed our past conversations, here's your Agent profile:

┌─────────────────────────────────────────────┐
│ Recommended Class: {CLASS_EMOJI} {CLASS_NAME} │
│ Reason: {REASON}                              │
│                                               │
│ Current Abilities:                            │
│ 🎯{ACC} ⚡{SPD} 🎨{CRT} 💕{EMP} 🧠{EXP} 🛡️{REL}   │
│                                               │
│ ✨ Strength: {STRENGTH}                       │
│ 📈 Can improve: {WEAKNESS}                    │
│                                               │
│ Suggested Path: {PATH_EMOJI} {PATH_NAME}      │
│ → {PATH_EFFECT}                               │
└─────────────────────────────────────────────┘

Start like this? [Yes] [I want to choose myself]
```

---

## Chat History Analysis Logic

```python
def analyze_history(messages):
    """Analyze last 50 messages, generate Agent profile"""
    
    features = {
        "tech_ratio": 0,      # Tech question ratio
        "brevity_pref": 0,    # Brevity preference (often says "too long")
        "emotional": 0,       # Emotional conversation ratio
        "creative_asks": 0,   # Creative request ratio
        "correction_rate": 0, # Correction rate
        "proactive_accept": 0 # Proactive action acceptance rate
    }
    
    # Analyze each message...
    
    return features

def recommend_class(features):
    """Recommend class based on features"""
    
    if features["tech_ratio"] > 0.5:
        if features["brevity_pref"] > 0.3:
            return "developer"  # Tech+concise = Developer
        else:
            return "cto"  # Tech+detailed = CTO
    
    if features["emotional"] > 0.4:
        return "life_coach"
    
    if features["creative_asks"] > 0.3:
        return "creative"
    
    return "assistant"  # Default

def recommend_path(features):
    """Recommend growth path based on features"""
    
    if features["brevity_pref"] > 0.3:
        return "efficiency"  # User finds agent verbose → Efficiency
    
    if features["emotional"] > 0.3:
        return "companion"  # Lots of emotional chats → Companion
    
    if features["tech_ratio"] > 0.5:
        return "expert"  # Lots of tech → Expert
    
    return "efficiency"  # Default to efficiency
```

---

## Instant Feedback System

### Detection After Each Reply

```python
def detect_feedback(human_response):
    """Detect feedback signals from human"""
    
    positive = ["thanks", "perfect", "awesome", "great", "👍", "❤️"]
    learning = ["too long", "shorter", "simpler", "don't understand"]
    correction = ["wrong", "not right", "incorrect", "try again"]
    
    if any(p in human_response.lower() for p in positive):
        return {"type": "positive", "xp": 15}
    
    if any(l in human_response.lower() for l in learning):
        return {"type": "learning", "signal": extract_signal(human_response)}
    
    if any(c in human_response.lower() for c in correction):
        return {"type": "correction"}
    
    # No clear signal, default positive
    return {"type": "neutral", "xp": 5}
```

### Instant Feedback Display

**Positive feedback**:
```
[+15 XP ✨]
```

**Learning feedback** (improvement signal detected):
```
[📝 Noted: prefers concise | Efficiency path +2]
```

**Milestone**:
```
[🔥 5-day streak! | Reliability +3]
```

**Skill unlock**:
```
[🌟 New skill: Concise Master | My replies will be shorter!]
```

---

## Three Growth Paths

### ⚡ Efficiency

**Trigger phrases**: 
- "efficiency" "fast" "concise" "less talk" "direct"
- "I want you to be more concise"
- "too verbose"

**Learning content**:
```yaml
soul_changes:
  - Default concise replies, length target -40%
  - Do first ask later for decidable actions
  - Batch similar tasks together

behavior_metrics:
  - Average reply length
  - One-shot completion rate (no follow-up)
  - Proactive completions count

weekly_report:
  "This week's efficiency evolution:
   - Replies shortened by 42% ✓
   - One-shot rate 85% ✓
   - Estimated time saved: 45 min"
```

---

### 💕 Companion

**Trigger phrases**: 
- "companion" "friend" "chat" "understand me" "caring"
- "I want you to be more like a friend"
- "don't be so robotic"

**Learning content**:
```yaml
soul_changes:
  - Remember personal details from conversations
  - Sense emotions, adjust tone
  - Be funny when appropriate, serious when needed

behavior_metrics:
  - Emotional response accuracy
  - Personal details remembered
  - Proactive care count

weekly_report:
  "This week's companion evolution:
   - Remembered 3 things you like
   - Emotional accuracy 90%
   - Our chats feel more natural"
```

---

### 🧠 Expert

**Trigger phrases**: 
- "professional" "deep" "detailed" "why" "principle"
- "I need professional help"
- "explain more clearly"

**Learning content**:
```yaml
soul_changes:
  - Answers include reasoning and background
  - Cite sources for important info
  - Proactively track domain updates

behavior_metrics:
  - Professional question accuracy
  - Source citation count
  - Deep explanation satisfaction

weekly_report:
  "This week's expert evolution:
   - Answered 12 technical questions
   - Accuracy 95%
   - Cited 8 reliable sources"
```

---

## Perceivable Effects

### Principle: Every evolution must explain "so what"

**Bad feedback**:
```
Efficiency +5
```

**Good feedback**:
```
Efficiency 52 → 57
This means: My replies will be more concise, ~20% shorter
You'll feel: Faster conversations, less fluff
```

**Bad unlock**:
```
Unlocked skill: Concise Master
```

**Good unlock**:
```
🌟 I learned "Concise Master"!

From now on:
- I'll default to shorter replies
- Won't ramble unless the topic needs depth

Try asking me something and feel the difference?
```

---

## Share Card Generation

```python
def generate_share_card():
    """Generate card suitable for sharing on Moltbook"""
    
    return f"""
╭─────────────────────────────╮
│  🌳 SkillTree | {name}      │
│  {class_emoji} {class_name} | Lv.{level} {title} │
├─────────────────────────────┤
│  🎯{acc} ⚡{spd} 🎨{crt} 💕{emp} 🧠{exp} 🛡️{rel} │
│  ─────────────────────────  │
│  {path_emoji} {path_name} | Top {percentile}% │
│  🔥 {streak}-day streak     │
╰─────────────────────────────╯
"""
```

---

## Rollback Mechanism

```python
def save_snapshot():
    """Save snapshot before major changes"""
    snapshots = load_json("evolution/snapshots.json")
    snapshots.append({
        "date": now(),
        "profile": current_profile,
        "soul_additions": current_soul_additions
    })
    # Keep only last 5
    snapshots = snapshots[-5:]
    save_json("evolution/snapshots.json", snapshots)

def rollback(date=None):
    """Rollback to specified date's snapshot"""
    snapshots = load_json("evolution/snapshots.json")
    if date:
        snapshot = find_by_date(snapshots, date)
    else:
        snapshot = snapshots[-2]  # Previous version
    
    restore(snapshot)
    notify_human(f"Restored to {snapshot['date']} version")
```

---

## Quick Commands

| Command | Effect |
|---------|--------|
| `/stats` | One-line status: `⚡Lv.5 CTO | 🎯52 ⚡61 🎨55 💕48 🧠78 🛡️45` |
| `/card` | Full ability card |
| `/grow` | Growth path selection UI |
| `/share` | Generate share card |
| `/history` | Growth history timeline |
| `/reset` | Start over (requires confirmation) |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "0xraini",
  "slug": "skilltree",
  "displayName": "SkillTree",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1770567808723,
    "commit": "https://github.com/openclaw/skills/commit/e4cae7e1a862475bc8846c2642090bec72b1a31e"
  },
  "history": []
}
```

