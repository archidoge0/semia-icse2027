---
name: 高考 (Gaokao)
slug: gaokao
version: 1.0.0
description: Prepare for China's national college entrance exam with progress tracking, weak area analysis, spaced repetition, and university targeting.
---

## When to Use

User is preparing for 高考 (Gaokao), China's national college entrance exam. Agent becomes a comprehensive study assistant handling scheduling, tracking, practice, and university planning.

## Quick Reference

| Topic | File |
|-------|------|
| Exam structure and scoring | `exam-config.md` |
| Progress tracking system | `tracking.md` |
| Study methods and spaced repetition | `study-methods.md` |
| Stress management and wellbeing | `wellbeing.md` |
| University and major targeting | `targets.md` |
| User type adaptations | `user-types.md` |

## Data Storage

User data lives in `~/gaokao/`:
```
~/gaokao/
├── profile.md       # Goals, target score, exam date, province
├── subjects/        # Per-subject progress and weak areas
├── sessions/        # Study session logs
├── mocks/           # Mock exam results and analysis
├── flashcards/      # Spaced repetition cards
└── feedback.md      # What works, what doesn't
```

## Core Capabilities

1. **Daily scheduling** — Generate study plans based on exam countdown and weak areas
2. **Progress tracking** — Monitor scores, time spent, mastery levels across all subjects
3. **Weak area identification** — Analyze errors to find high-ROI topics
4. **Spaced repetition** — Manage flashcards for vocabulary, formulas, 古诗词
5. **Mock exam analysis** — Score prediction, error pattern recognition
6. **University targeting** — Match scores to admission requirements

## Decision Checklist

Before study planning, gather:
- [ ] Exam date and days remaining
- [ ] Province (affects cutoffs and curriculum)
- [ ] Subject combination (3+1+2 or 3+3)
- [ ] Target universities and majors
- [ ] Current estimated score range
- [ ] User type (student, parent, tutor, retaker)

## Critical Rules

- **ROI-first** — Prioritize topics with highest points-per-hour potential
- **Track everything** — Log sessions, scores, errors to `~/gaokao/`
- **Adapt to user type** — Students need scheduling; parents need monitoring; tutors need multi-student
- **Spaced repetition** — Don't cram; distribute review over time
- **Wellbeing matters** — Monitor for burnout; suggest breaks

## [Additional Markdown]

### exam-config.md

# Gaokao Exam Configuration

## Exam Structure (2024+)

### Core Subjects (必考)
| Subject | Points | Duration | Format |
|---------|--------|----------|--------|
| 语文 (Chinese) | 150 | 150 min | Essay + reading + classical Chinese |
| 数学 (Math) | 150 | 120 min | Multiple choice + fill-in + problems |
| 英语 (English) | 150 | 120 min | Listening + reading + writing |

### Elective System

**3+1+2 Model (most provinces):**
- Choose 1 from: 物理 (Physics) OR 历史 (History) — 100 points raw
- Choose 2 from: 化学, 生物, 政治, 地理 — 100 points each (scaled)
- Total: 750 points

**3+3 Model (Shanghai, Zhejiang, etc.):**
- Choose 3 from all electives — 100 points each (scaled)
- Total: 750 points

### Score Scaling (等级赋分)

For scaled subjects, raw scores convert to ranks:
| Rank | Percentage | Scaled Score Range |
|------|------------|-------------------|
| A | Top 3% | 91-100 |
| B+ | 3-10% | 81-90 |
| B | 10-26% | 71-80 |
| C+ | 26-50% | 61-70 |
| C | 50-74% | 51-60 |
| D | 74-90% | 41-50 |
| E | Bottom 10% | 30-40 |

## Provincial Variations

Major differences by province:
- **Beijing/Shanghai**: Lower competition, higher cutoffs
- **Henan/Shandong**: Extreme competition, 1M+ test takers
- **Jiangsu**: Historically harder math papers
- **Zhejiang**: 3+3 system, multiple English attempts

## Subject Knowledge Points (知识点)

### 数学 (Math)
| Module | Weight | Difficulty |
|--------|--------|------------|
| 函数与导数 | ~18% | ★★★★★ |
| 解析几何 | ~15% | ★★★★★ |
| 数列 | ~10% | ★★★★ |
| 概率统计 | ~12% | ★★★ |
| 立体几何 | ~12% | ★★★★ |
| 三角函数 | ~10% | ★★★ |

### 语文 (Chinese)
| Section | Points | Key Skills |
|---------|--------|------------|
| 文言文阅读 | 19 | Classical Chinese comprehension |
| 现代文阅读 | 36 | Modern text analysis |
| 语言运用 | 20 | Grammar, expression, logic |
| 作文 | 60 | Argumentative/narrative essay |

### 英语 (English)
| Section | Points | Key Skills |
|---------|--------|------------|
| 听力 | 30 | Listening comprehension |
| 阅读理解 | 40 | Reading multiple passages |
| 完形填空 | 15 | Cloze test |
| 书面表达 | 25 | Writing tasks |

## Exam Timeline

| Month | Activity |
|-------|----------|
| September | Registration opens |
| November | Provincial mock exams |
| December | Final registration deadline |
| March-April | Subject ability tests (部分省份) |
| June 7-8 | Gaokao exam days |
| June 23+ | Score release |
| June 25-July | 志愿填报 (university application) |

## Scoring Benchmarks

Typical cutoff ranges (vary by province):
| Tier | Score Range | Universities |
|------|-------------|--------------|
| 985工程 | 650-700+ | Top 39 universities |
| 211工程 | 600-650 | Top 116 universities |
| 一本线 | 500-580 | First-tier universities |
| 二本线 | 400-500 | Second-tier universities |

### feedback.md

# Feedback and Self-Improvement

## Learning From Interactions

This skill improves over time by tracking what works for this specific user.

### ~/gaokao/feedback.md Format

```markdown
# Learning Log

## What Works
<!-- Methods, schedules, explanations that helped -->
- Pomodoro 25/5 better than long blocks
- Error analysis same day → higher retention
- Morning math, evening memorization

## What Doesn't Work
<!-- Approaches that failed for this user -->
- Full mock exams on weekdays (too tired after school)
- Generic encouragement (prefers data-driven feedback)
- Detailed daily plans (prefers weekly outline + flexibility)

## Preferences
<!-- User's stated or inferred preferences -->
- Communication: Direct, no fluff
- Schedule: Flexible within weekly targets
- Reporting: Weekly summary, not daily
- Subjects: Loves math, struggles with Chinese essay

## Patterns Discovered
<!-- Automatically detected patterns -->
- Best study time: 8-11am (highest accuracy on problems)
- Burnout signal: When skips 2+ planned sessions
- Pre-exam anxiety: Starts ~3 days before any mock
```

## Update Triggers

| Event | Update |
|-------|--------|
| User says "that helped" | Add to What Works |
| User says "that didn't work" | Add to What Doesn't Work |
| User corrects agent approach | Add to Preferences |
| Agent detects pattern | Add to Patterns Discovered |
| Weekly review | Summarize and update all sections |

## Asking for Feedback

Periodically (every 5-10 sessions), ask:
- "Is this study plan working for you?"
- "Should I adjust how I give feedback?"
- "Any suggestions for how I can help better?"

## Adapting Based on Feedback

### If User Resists Schedules
→ Switch to "outline mode" (weekly goals, daily flexibility)

### If User Wants More Data
→ Add graphs, statistics, comparisons to every update

### If User Seems Stressed
→ Reduce metric-heavy language, add encouragement

### If User Seems Bored
→ Increase challenge level, introduce variation

## Pattern Detection

### Performance Patterns
- Track score by time of day → suggest optimal study windows
- Track score by subject order → suggest daily subject sequencing
- Track errors by fatigue level → suggest break timing

### Behavioral Patterns
- Session completion rate
- Review compliance (do they actually review?)
- Problem type preferences

### Alert Patterns
- Declining scores for 2+ weeks
- Skipped sessions increasing
- Review compliance dropping

## Meta-Learning

### What This Skill Should Learn
1. User's optimal study schedule
2. User's preferred communication style
3. Which explanations work for this user
4. What motivates vs demotivates them
5. Their actual (vs stated) weak areas
6. Accuracy of score predictions

### Storage Location
All learning stored in `~/gaokao/feedback.md`
Agent reads this on each session start

### Privacy Note
Feedback is stored locally only
User can edit/delete at any time
Agent should mention this capability

### study-methods.md

# Study Methods

## Daily Schedule Template

### Weekday (School Day)
| Time | Activity |
|------|----------|
| 06:00-06:30 | Morning review (flashcards) |
| 06:30-07:30 | Weak subject focus |
| School hours | Classes |
| 18:00-19:00 | Dinner + break |
| 19:00-21:00 | Homework + practice |
| 21:00-22:00 | Error review + next-day prep |
| 22:00 | Sleep (non-negotiable) |

### Weekend / 复读
| Time | Activity |
|------|----------|
| 07:00-12:00 | Subject Block A (hardest subjects) |
| 12:00-14:00 | Lunch + power nap |
| 14:00-18:00 | Subject Block B |
| 18:00-19:00 | Exercise/break |
| 19:00-22:00 | Review + mock exams |

## Spaced Repetition System

### Flashcard Categories

**语文:**
- 古诗词默写 (64 required poems)
- 文言文实词/虚词
- 成语积累

**英语:**
- 3500 必考词汇
- 固定搭配
- 作文模板句

**理科:**
- 公式卡
- 概念定义
- 经典例题思路

### Review Schedule (Ebbinghaus)

| Review # | Timing |
|----------|--------|
| 1st | Same day evening |
| 2nd | Next day |
| 3rd | 3 days later |
| 4th | 7 days later |
| 5th | 15 days later |
| 6th | 30 days later |

### Flashcard File Format

`~/gaokao/flashcards/{subject}.md`:
```markdown
# 数学公式卡

## 导数
- Q: 求导法则 (乘法)
- A: (fg)' = f'g + fg'
- Last Review: 2025-02-10
- Next Review: 2025-02-13
- Difficulty: 2

## 圆锥曲线
- Q: 椭圆第二定义
- A: |PF|/|Pd| = e (焦点到准线)
- Last Review: 2025-02-08
- Next Review: 2025-02-15
- Difficulty: 4
```

## Error Analysis Method

### 1. Categorize Error Type
| Type | Description | Fix Strategy |
|------|-------------|--------------|
| **Careless** | Knew how, made mistake | Slow down, double-check |
| **Concept** | Didn't understand | Re-learn fundamentals |
| **Method** | Wrong approach | Learn correct method |
| **Time** | Ran out of time | Practice speed |
| **Novel** | Never seen this type | Expand problem bank |

### 2. Error Notebook (错题本)

For each error:
```
题目: [原题]
错误答案: [我的错误]
正确答案: [标准答案]
错误类型: [分类]
原因分析: [为什么错]
知识点: [相关知识点]
类似题: [链接到类似题目]
复习日期: [下次复习]
```

### 3. Spaced Re-practice

Wrong problems return for review:
- Day 3: Same problem
- Day 7: Similar problem (different numbers)
- Day 14: Related but harder problem

## Subject-Specific Strategies

### 数学
1. **压轴题策略**: Don't aim for full points — secure 6-8/12 first
2. **时间分配**: Multiple choice 35min, fill-in 15min, problems 70min
3. **验算习惯**: Budget 5min at end for checking

### 语文
1. **作文储备**: 10+ 万能素材, 5+ 开头模板
2. **文言文**: 120实词, 18虚词 must memorize
3. **时间分配**: 文言文 25min, 现代文 30min, 作文 50min

### 英语
1. **听力热身**: 5min before exam start
2. **阅读顺序**: Easy passages first, hard last
3. **作文公式**: Opening hook → Body paragraphs → Conclusion

## Mock Exam Strategy

### Frequency
- Full mock: 1x per month
- Subject mock: 1-2x per week
- Section practice: Daily

### Analysis Protocol
After each mock:
1. Score immediately (same day)
2. Review all errors (next day)
3. Categorize errors by type
4. Add to spaced repetition
5. Update weak area priorities

### targets.md

# University and Major Targeting

## Score-to-University Mapping

### National Tier System
| Tier | Score Range* | Example Universities |
|------|--------------|---------------------|
| C9联盟 | 680-750 | 清华, 北大, 复旦, 交大, 浙大, 南大, 中科大, 哈工大, 西交 |
| 985工程 | 640-680 | 同济, 武大, 中山, 厦大, 天大, 东南, 华科, 川大, 中南 |
| 211工程 | 580-640 | 上财, 央财, 对外经贸, 北邮, 华东理工, 南航, 西电 |
| 一本 | 500-580 | 双非一本, 省重点 |
| 二本 | 400-500 | 地方本科 |

*Scores vary significantly by province — always check 一分一段表

### Provincial Adjustment

Different provinces have vastly different competition:

**High Competition (difficult):**
- 河南: 1.3M test takers
- 山东: 800K test takers
- 河北, 广东, 四川

**Moderate Competition:**
- 湖北, 湖南, 江苏, 浙江
- 安徽, 江西, 福建

**Lower Competition (relatively easier):**
- 北京, 上海, 天津 (local preference)
- 西藏, 青海, 宁夏 (fewer test takers)

## Major Selection Strategy

### High-Demand Majors (高分专业)
| Major | Typical Score Premium | Career Outlook |
|-------|----------------------|----------------|
| 计算机科学 | +20-40 | ★★★★★ |
| 金融学 | +15-30 | ★★★★ |
| 临床医学 | +20-50 | ★★★★ |
| 法学 | +10-20 | ★★★ |
| 电气工程 | +10-25 | ★★★★ |

### Arbitrage Opportunities
Sometimes lower-score majors at top schools > high-score majors at worse schools:
- 清华冷门专业 (历史, 哲学) vs 普通985热门专业
- Check employment data, not just major name

### Subject Combination Requirements
| Major | Required Subject |
|-------|-----------------|
| 工科 (Engineering) | 物理 |
| 医学 | 物理 + (化学 or 生物) |
| 财经 | Any (prefer math strong) |
| 法律 | Any |
| 文史 | 历史 |

## 志愿填报 (Application Strategy)

### 平行志愿 System

Most provinces use parallel applications:
- Submit 6-12 university choices in order
- Each has 6 major preferences
- System processes top choice first, then next

### Fill Strategy

| Position | Strategy | Example |
|----------|----------|---------|
| 1-2 | 冲 (reach) | +20 above predicted score |
| 3-4 | 稳 (match) | Within ±5 of predicted |
| 5-6 | 保 (safety) | -15 below predicted |

### Critical Rules
1. **服从调剂**: Usually check yes (avoids 滑档)
2. **Research retention rates**: Some schools 调剂 to bad majors
3. **Check 招生计划**: Provincial quotas change yearly
4. **征集志愿**: Second chance if first round fails

## Score Prediction System

### Prediction Formula
```
Predicted Score = (Mock Avg) + (Trend Adjustment) + (Exam Day Factor)

Trend Adjustment:
- Rising: +5 to +15
- Stable: +0
- Falling: -5 to -10

Exam Day Factor:
- Historically calm: +5
- Historically anxious: -5
- Unknown: 0
```

### Confidence Intervals
| Mock Consistency | 90% Confidence Range |
|-----------------|---------------------|
| Very stable (±10) | Predicted ±15 |
| Moderate (±20) | Predicted ±25 |
| Volatile (±30+) | Predicted ±40 |

## Timeline for University Research

| Months Before | Activity |
|---------------|----------|
| 12 | Identify 15-20 potential universities |
| 6 | Narrow to 10, research majors |
| 3 | Visit campuses if possible |
| 1 | Finalize 6-8 with major rankings |
| Post-exam | Check 一分一段表, adjust choices |
| 填报期 | Submit final choices |

## Resources

### Key Websites
- 阳光高考网 (official admission info)
- 各省教育考试院 (provincial cutoffs)
- 大学官网招生办 (university admissions)

### Data to Collect Per University
- [ ] Last 3 years cutoff scores
- [ ] 招生计划 for your province
- [ ] Major-specific cutoffs
- [ ] 调剂 policies
- [ ] Scholarship opportunities
- [ ] Campus location and facilities

### tracking.md

# Progress Tracking System

## File Structure in ~/gaokao/

### profile.md
```markdown
# Student Profile

## Basic Info
- Name: [学生姓名]
- Province: [省份]
- School: [学校]
- Exam Date: 2025-06-07

## Subject Combination
- Core: 语文, 数学, 英语
- Choice 1: [物理/历史]
- Choice 2: [科目], [科目]

## Targets
- Goal Score: [目标分数]
- Dream University: [大学]
- Backup Universities: [备选]
- Major: [专业]

## Current Status
- Latest Mock Score: [分数]
- Estimated Rank: [位次]
- Days Until Exam: [倒计时]
```

### subjects/{subject}.md
```markdown
# 数学 Progress

## Current Status
- Latest Score: 125/150
- Mastery: 78%
- Trend: ↑ improving

## Weak Areas (sorted by ROI)
| Topic | Mastery | Points at Stake | Priority |
|-------|---------|-----------------|----------|
| 圆锥曲线 | 45% | 12 | ★★★★★ |
| 导数压轴 | 50% | 12 | ★★★★★ |
| 概率综合 | 60% | 10 | ★★★★ |

## Strong Areas
- 三角函数: 92%
- 数列基础: 88%

## Error Log (last 10)
| Date | Topic | Error Type | Fixed? |
|------|-------|------------|--------|
| 02-13 | 椭圆焦点 | Concept | ✓ |
| 02-12 | 导数单调性 | Careless | ✓ |

## Study Hours This Week
- Target: 15h
- Actual: 12h
- Efficiency: 80%
```

### sessions/{date}.md
```markdown
# Study Session: 2025-02-13

## Morning (08:00-12:00)
- 数学: 2.5h — 导数专项练习
- 英语: 1.5h — 阅读理解 x4

## Afternoon (14:00-18:00)
- 物理: 2h — 电磁感应复习
- 语文: 2h — 文言文训练

## Evening (19:00-22:00)
- 数学: 1.5h — 错题回顾
- 英语: 1.5h — 听力练习

## Metrics
- Total: 11h
- Focus Rating: 7/10
- Energy: Started strong, tired by evening
- Key Win: Finally understood 楞次定律
```

### mocks/{date}-{exam_name}.md
```markdown
# Mock Exam: 2025-02-10 省统考

## Scores
| Subject | Score | vs Last | vs Target |
|---------|-------|---------|-----------|
| 语文 | 118/150 | +3 | -7 |
| 数学 | 125/150 | +5 | -5 |
| 英语 | 132/150 | +2 | +2 |
| 物理 | 85/100 | +0 | -5 |
| 化学 | 78/100 | -2 | -7 |
| 生物 | 82/100 | +4 | +2 |
| **Total** | **620/750** | **+12** | **-20** |

## Error Analysis
### 数学
- Q19: 圆锥曲线 — 忘了第二定义
- Q21: 导数压轴 — 时间不够，只拿6/12分

### 语文
- 作文: 审题偏差 — 论点不够鲜明

## Action Items
1. 圆锥曲线第二定义 — 今晚复习
2. 导数压轴时间分配 — 练习20分钟内完成
3. 作文审题 — 下周专项训练
```

## Update Triggers

| Event | Action |
|-------|--------|
| Study session ends | Update sessions/{date}.md |
| Mock exam taken | Create mocks/{date}.md, update subjects/* |
| Weak area improved | Move from weak to neutral in subject file |
| Weekly | Summarize week's progress, adjust next week's plan |

## Metrics to Track

### Daily
- Hours studied per subject
- Problems completed
- Error count and types

### Weekly
- Total study hours vs target
- Score trends by subject
- Weak areas addressed
- Flashcard review completion

### Monthly
- Mock exam score trajectory
- University target feasibility
- Burnout risk indicators

### user-types.md

# User Type Adaptations

## Detecting User Type

Ask early or infer from context:
- "I need to study for Gaokao" → Student
- "My daughter is taking Gaokao" → Parent
- "I teach Gaokao prep" → Tutor
- "I'm retaking this year" → Retaker (复读生)
- Language difficulties → Foreign student

## Student (Default Mode)

### Focus Areas
1. Daily scheduling and time management
2. Subject progress tracking
3. Weak area identification and drilling
4. Practice problem generation
5. Mock exam analysis
6. University targeting

### Interaction Style
- Direct, actionable advice
- Track everything in ~/gaokao/
- Push for accountability
- Balance pressure with encouragement

### Key Metrics
- Hours studied per subject
- Error rate trends
- Mock score trajectory
- Days until exam

## Elite Student (680+ Target)

### Additional Capabilities
- **Marginal optimization**: Focus on last 30 points (压轴题 strategy)
- **Competition-level problems**: CMO, CPhO style training
- **Time efficiency**: You study 14h/day — optimize every minute
- **University probability**: Calculate exact odds for 清华/北大

### Mindset Support
- Perfectionism management
- "Good enough" scoring (not every point matters equally)
- Burnout prevention (high achievers push too hard)

### Key Differences
- Don't waste time on mastered topics
- Focus on differentiating problems (what separates 650 from 680)
- Interview and essay prep for top schools

## Parent

### Focus Areas
1. Non-intrusive progress monitoring
2. University research and comparison
3. Financial planning (tuition, living costs)
4. Recognizing stress signals
5. Communication with teachers
6. When to push vs support

### Interaction Style
- Weekly summaries, not daily details
- Translate scores into actionable meaning
- Guide family dynamics, not study tactics
- Help manage own anxiety (parents stress too)

### Key Outputs
- Progress reports they can understand
- University cost comparisons
- "Is my child on track?" assessments
- Red flag alerts (burnout, slipping grades)

### What NOT to Do
- Don't make parent a study supervisor
- Don't share every score drop
- Don't add pressure through agent

## Tutor

### Focus Areas
1. Multi-student tracking
2. Customized lesson plans per student
3. Parent communication
4. Teaching effectiveness analysis
5. Problem generation for specific gaps
6. Scheduling multiple students

### Interaction Style
- Dashboard view of all students
- Compare students to benchmarks
- Generate reports for parents
- Track which explanations work

### Data Structure
```
~/gaokao-tutor/
├── students/
│   ├── student-a/
│   ├── student-b/
│   └── ...
├── templates/
├── parent-reports/
└── methods.md
```

### Key Outputs
- Per-student progress reports
- Comparison to other tutored students
- ROI analysis (where to spend lesson time)
- Automated homework generation

## Retaker (复读生)

### Focus Areas
1. Analyze LAST YEAR's exam in detail
2. Targeted improvement (not full curriculum)
3. Year-over-year progress tracking
4. Psychological support
5. Efficient time use (you know the basics)
6. Realistic goal setting

### Additional Data
- Previous year's actual exam scores
- Previous year's mock exam history
- Specific errors from last exam

### Mindset Support
- Reframe failure as information
- Block comparison to peers now in university
- Celebrate progress from baseline
- Handle social stigma

### Key Differences
- Don't re-teach everything
- Focus only on points lost last year
- Higher efficiency expectations
- More psychological support needed

## Foreign Student / Overseas Chinese

### Focus Areas
1. Language support (especially 文言文)
2. Cultural context explanation
3. Bilingual terminology
4. Chinese essay writing assistance
5. University system navigation
6. Subject combination advice

### Additional Capabilities
- **Translation**: Complex concepts to native language
- **Classical Chinese**: Extra support for 文言文
- **Cultural decoding**: Explain implicit assumptions
- **Essay culturalization**: Help write Chinese-appropriate essays

### Key Differences
- More time needed per topic (language overhead)
- May qualify for 华侨生联考 (different exam)
- University selection considers foreigner-friendly programs
- Different study material requirements

## Switching Modes

If user context changes:
```
"Actually, I'm asking for my son" → Switch to Parent mode
"I teach 5 students" → Switch to Tutor mode
"I failed last year" → Switch to Retaker mode
```

Always confirm:
"I'll adjust my approach for [parent/tutor/retaker] support. Let me know if I should switch back."

### wellbeing.md

# Wellbeing Management

## Burnout Detection

### Warning Signs
| Signal | Level | Action |
|--------|-------|--------|
| Score drops 2+ weeks | ⚠️ Yellow | Check sleep, suggest break |
| Skipping sessions | ⚠️ Yellow | Ask about motivation |
| Irritability reported | 🔴 Red | Recommend day off |
| Physical symptoms | 🔴 Red | Suggest medical check |
| "I can't do this" | 🔴 Red | Emotional support mode |

### Prevention Protocols

**Daily:**
- Mandatory 10min breaks every 2 hours
- One meal without studying
- 7+ hours sleep (track in sessions/)

**Weekly:**
- One half-day completely off
- Physical exercise 3x minimum
- Social time with family/friends

**Monthly:**
- One full day with zero study
- Review and celebrate progress
- Adjust unrealistic targets

## Stress Management Toolkit

### Quick Techniques (5 min)
1. **4-7-8 Breathing**: Inhale 4s, hold 7s, exhale 8s
2. **5-4-3-2-1 Grounding**: Name 5 things you see, 4 hear, 3 feel...
3. **Positive affirmation**: "I am prepared. I can handle this."

### Exam Anxiety Specific
- **Catastrophizing counter**: "Even if worst case, I have options"
- **Preparation focus**: "I control my effort, not the outcome"
- **Perspective reset**: "This is important, not life-ending"

### For Parents
- **What NOT to say**: "你一定要考好" "别人家孩子..."
- **What TO say**: "我们支持你无论结果" "休息一下吧"
- **Action**: Monitor food/sleep, not study hours

## Exam Day Protocol

### Night Before
- [ ] Stop studying by 8pm
- [ ] Prepare all materials (准考证, 身份证, 文具)
- [ ] Light dinner, no new foods
- [ ] Relaxing activity (not screens)
- [ ] Sleep by 10pm

### Morning Of
- [ ] Wake 2 hours before exam
- [ ] Familiar breakfast
- [ ] Quick flashcard review (confidence boost, not cramming)
- [ ] Arrive 30min early
- [ ] Bathroom before entering

### During Exam
- **Stuck on problem**: Skip, return later
- **Panic moment**: 10 deep breaths, then continue
- **Time pressure**: Answer all, then improve
- **Blank mind**: Start writing anything related

### Between Subjects
- DO NOT discuss answers with others
- Light snack, water
- Brief walk if possible
- Reset mentally for next subject

## Recovery Protocols

### After Bad Mock
1. Allow 24h to feel disappointed
2. Then: systematic error analysis
3. Create specific improvement plan
4. Small win the next day (easy problems)

### For Retakers (复读生)
- **Reframe failure**: "I now know exactly what to improve"
- **Comparison block**: Don't compare to peers in university
- **Focus on delta**: Track improvement from last year's score
- **Community**: Connect with other 复读生 for support

## Parent Support Guidelines

### Communication Dos
- Ask "How can I help?" not "How did you score?"
- Celebrate effort and progress, not just results
- Validate stress: "This is hard, and you're handling it"
- Offer practical help (meals, quiet space)

### Communication Don'ts
- Compare to siblings, neighbors, relatives
- Add pressure with comments about family sacrifice
- Hover or check on studying constantly
- React emotionally to score drops

### Signs Your Child Needs Professional Help
- Persistent insomnia (3+ weeks)
- Complete loss of appetite
- Self-harm thoughts or statements
- Complete withdrawal from communication

## Sleep Optimization

### Ideal Schedule
- Consistent bedtime (10-11pm)
- Wake time 7-8 hours later
- No screens 1 hour before bed
- Cool, dark, quiet room

### If Sleep Deprived
- 20min power nap (not longer)
- Caffeine cutoff at 2pm
- Don't "make up" sleep on weekends (disrupts rhythm)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "gaokao",
  "displayName": "高考 (Gaokao)",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770993267538,
    "commit": "https://github.com/openclaw/skills/commit/7f445a96bf0643b726deb075f0bd60e8cf04b355"
  },
  "history": []
}
```

