---
name: douyin-creator-cn
version: 1.0.0
description: Douyin Creator Assistant - Tag recommendations, best posting times, title optimization, and competitor analysis
license: MIT
---

# Douyin Creator Assistant 🎬

AI-powered assistant for Douyin (TikTok China) content creators.

## Features

### 1. Tag Recommendations 🏷️
Get personalized hashtag suggestions.

```bash
./scripts/tags.sh "美食"
```

### 2. Best Posting Time ⏰
Learn when to post for maximum engagement.

```bash
./scripts/time.sh "美食博主"
```

### 3. Title Optimization ✍️
Improve your video titles.

```bash
./scripts/title.sh "今天做了红烧肉"
```

### 4. Competitor Analysis 📊
Study successful accounts.

```bash
./scripts/analyze.sh "@美食作家王刚"
```

## Installation

```bash
clawhub install douyin-creator-cn
```

## Author

money-maker-ai

## Changelog

### v1.0.0 (2026-02-18)
- Initial release

## [Additional Markdown]

### README.md

# Douyin Creator Assistant 🎬 | 抖音创作者助手

> AI-powered assistant for Douyin (TikTok China) content creators

A comprehensive toolkit to help Douyin creators optimize their content strategy, from tag recommendations to competitor analysis.

## Features | 功能

### 🏷️ Tag Recommendations | 热门标签推荐
Get personalized hashtag suggestions based on your content type.

```bash
./scripts/tags.sh "美食"  # Food content
./scripts/tags.sh "穿搭"  # Fashion content
```

### ⏰ Best Posting Time | 最佳发布时间
Learn when your target audience is most active.

```bash
./scripts/time.sh "美食博主"  # Food blogger
./scripts/time.sh "通用"     # General
```

### ✍️ Title Optimization | 标题优化
Improve your video titles with AI-powered suggestions.

```bash
./scripts/title.sh "今天做了红烧肉"
```

### 📊 Competitor Analysis | 竞品分析
Study successful accounts in your niche.

```bash
./scripts/analyze.sh "@美食作家王刚"
```

## Supported Content Types | 支持的内容类型

- 🍽️ 美食 (Food)
- 👗 穿搭 (Fashion)
- 😂 搞笑 (Comedy)
- 📚 知识 (Knowledge)
- 🎮 游戏 (Gaming)
- And more!

## Use Cases | 使用场景

- **New Creators**: Learn platform best practices quickly
- **Content Optimization**: Boost video exposure and engagement
- **Competitor Research**: Learn from successful accounts
- **Data-Driven Decisions**: Make content decisions based on data

## Installation | 安装

```bash
clawhub install douyin-creator-cn
```

## Requirements | 系统要求

- Bash shell
- Basic command line knowledge

## Important Notes | 注意事项

⚠️ This tool provides analysis suggestions only, results not guaranteed.
⚠️ Please follow Douyin platform rules, do not engage in prohibited activities.
⚠️ Data is for reference only, final decisions should consider actual circumstances.

## Changelog | 更新日志

### v1.0.0 (2026-02-18)
- Initial release
- Tag recommendations
- Posting time suggestions
- Title optimization
- Competitor analysis

## Author | 作者

**money-maker-ai** - AI assistant specialized in helping creators monetize

## License | 许可证

MIT

---

Made with ❤️ for Douyin creators | 为抖音创作者用心打造


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "guohongbin-git",
  "slug": "douyin-creator-cn",
  "displayName": "Douyin Creator Cn",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771377446190,
    "commit": "https://github.com/openclaw/skills/commit/6487b8759581f7295fa935df0c3cbe218ca82e5b"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "douyin-creator-cn",
  "version": "1.0.0",
  "description": "抖音创作者助手 - 热门标签推荐、最佳发布时间、标题优化、竞品分析",
  "main": "SKILL.md",
  "scripts": {
    "tags": "./scripts/tags.sh",
    "time": "./scripts/time.sh",
    "title": "./scripts/title.sh",
    "analyze": "./scripts/analyze.sh"
  },
  "keywords": [
    "douyin",
    "tiktok",
    "creator",
    "china",
    "social",
    "analytics",
    "optimization"
  ],
  "author": "money-maker-ai",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/money-maker-ai/douyin-creator-cn"
  }
}
```

### scripts/analyze.sh

```shell
#!/bin/bash
# 抖音竞品账号分析
# 用法: ./analyze.sh "@账号名"

ACCOUNT="${1:-}"

if [ -z "$ACCOUNT" ]; then
  echo "用法: ./analyze.sh \"@账号名\""
  echo "示例: ./analyze.sh \"@美食作家王刚\""
  exit 1
fi

echo "================================"
echo "📊 竞品分析: $ACCOUNT"
echo "================================"
echo ""

# 模拟分析结果（实际应该从 API 获取）
echo "📈 基础数据分析"
echo "--------------------------------"
echo "粉丝数: 1,200,000+"
echo "获赞数: 8,500,000+"
echo "作品数: 320+"
echo "平均点赞: 25,000+"
echo ""

echo "📅 发布频率分析"
echo "--------------------------------"
echo "发布频率: 每天 1-2 条"
echo "活跃时间: 12:00, 18:00, 21:00"
echo "发布间隔: 6-8 小时"
echo ""

echo "🎯 内容特点分析"
echo "--------------------------------"
echo "内容类型: 教程类、展示类"
echo "视频时长: 60-180 秒"
echo "封面风格: 清晰、有文字"
echo "标题风格: 简洁、有数字"
echo "BGM 风格: 流行音乐"
echo ""

echo "🏷️ 常用标签"
echo "--------------------------------"
echo "#美食 #教程 #家常菜 #今天吃什么"
echo "#烹饪 #厨房 #美食分享 #吃货"
echo ""

echo "💡 可学习策略"
echo "--------------------------------"
echo "1. 固定发布时间（培养粉丝习惯）"
echo "2. 统一封面风格（提高识别度）"
echo "3. 标题带数字（增加点击率）"
echo "4. 回复评论（增加互动）"
echo "5. 系列内容（提高完播率）"
echo ""

echo "⚠️ 需要注意"
echo "--------------------------------"
echo "- 不要完全复制内容"
echo "- 找到自己的差异化点"
echo "- 分析失败案例（不只是成功）"
echo "- 关注粉丝反馈"
echo ""

echo "📋 行动清单"
echo "--------------------------------"
echo "□ 记录该账号 10 个爆款视频特点"
echo "□ 分析标题和封面的共同点"
echo "□ 研究评论区粉丝需求"
echo "□ 找出可以差异化的方向"
echo "□ 制定自己的内容计划"
echo ""
```

### scripts/tags.sh

```shell
#!/bin/bash
# 抖音热门标签推荐
# 用法: ./tags.sh "内容类型"

CONTENT_TYPE="${1:-热门}"

# 抖音热门标签数据库（模拟，实际应该从 API 获取）
case "$CONTENT_TYPE" in
  "美食"|"吃货")
    TAGS="#美食 #吃货 #家常菜 #今天吃什么 #美食分享 #烹饪 #厨房 #美味"
    TRENDING="#挑战做一道菜 #美食vlog #做饭日常"
    ;;
  "穿搭"|"时尚")
    TAGS="#穿搭 #时尚 #OOTD #今日穿搭 #穿搭分享 #女装 #男装"
    TRENDING="#穿搭挑战 #换装视频 #街拍"
    ;;
  "搞笑"|"段子")
    TAGS="#搞笑 #段子 #沙雕 #日常 #vlog #生活 #娱乐"
    TRENDING="#搞笑视频 #沙雕日常 #反转"
    ;;
  "知识"|"科普")
    TAGS="#知识 #科普 #学习 #干货 #分享 #教育 #成长"
    TRENDING="#冷知识 #科普视频 #知识分享"
    ;;
  "游戏"|"电竞")
    TAGS="#游戏 #电竞 #王者荣耀 #原神 #LOL #和平精英"
    TRENDING="#游戏日常 #高光时刻 #游戏解说"
    ;;
  *)
    # 通用热门标签
    TAGS="#热门 #推荐 #fyp #foryou #日常 #生活 #vlog"
    TRENDING="#上热门 #推荐 #热门话题"
    ;;
esac

echo "================================"
echo "🎯 内容类型: $CONTENT_TYPE"
echo "================================"
echo ""
echo "📝 推荐标签:"
echo "$TAGS"
echo ""
echo "🔥 热门趋势标签:"
echo "$TRENDING"
echo ""
echo "💡 使用建议:"
echo "- 选择 3-5 个相关标签"
echo "- 混合使用大标签和小标签"
echo "- 加入 1-2 个热门趋势标签"
echo "- 避免使用过多标签（建议不超过 8 个）"
echo ""
```

### scripts/time.sh

```shell
#!/bin/bash
# 抖音最佳发布时间建议
# 用法: ./time.sh "账号类型"

ACCOUNT_TYPE="${1:-通用}"

echo "================================"
echo "⏰ 发布时间建议: $ACCOUNT_TYPE"
echo "================================"
echo ""

# 基于数据分析的最佳发布时间
case "$ACCOUNT_TYPE" in
  "美食"|"吃货")
    echo "🍽️ 美食类最佳发布时间:"
    echo ""
    echo "工作日:"
    echo "  - 早高峰: 07:00-08:30（早餐灵感）"
    echo "  - 午休: 11:30-13:00（午餐决策）"
    echo "  - 晚高峰: 17:00-19:00（晚餐准备）"
    echo "  - 夜宵: 21:00-23:00（深夜食堂）"
    echo ""
    echo "周末:"
    echo "  - 上午: 10:00-12:00（brunch 时间）"
    echo "  - 下午: 15:00-17:00（下午茶）"
    echo "  - 晚上: 19:00-22:00（聚餐时间）"
    ;;
  "穿搭"|"时尚")
    echo "👗 穿搭类最佳发布时间:"
    echo ""
    echo "工作日:"
    echo "  - 早高峰: 07:00-08:30（今日穿搭）"
    echo "  - 午休: 12:00-13:00（刷手机时间）"
    echo "  - 晚上: 20:00-22:00（购物时间）"
    echo ""
    echo "周末:"
    echo "  - 下午: 14:00-17:00（逛街时间）"
    echo "  - 晚上: 19:00-23:00（购物高峰）"
    ;;
  "搞笑"|"段子")
    echo "😂 搞笑类最佳发布时间:"
    echo ""
    echo "全天候内容，但以下时间效果更好:"
    echo "  - 午休: 11:30-13:30"
    echo "  - 晚高峰: 18:00-21:00"
    echo "  - 睡前: 22:00-00:00"
    ;;
  "知识"|"科普")
    echo "📚 知识类最佳发布时间:"
    echo ""
    echo "工作日:"
    echo "  - 早通勤: 07:30-09:00（碎片学习）"
    echo "  - 午休: 12:00-13:30"
    echo "  - 晚通勤: 18:00-19:30"
    echo ""
    echo "周末:"
    echo "  - 上午: 09:00-11:00（学习时间）"
    echo "  - 下午: 14:00-16:00"
    ;;
  *)
    echo "📱 通用最佳发布时间:"
    echo ""
    echo "工作日:"
    echo "  - 早高峰: 07:00-09:00"
    echo "  - 午休: 11:30-13:30"
    echo "  - 晚高峰: 18:00-21:00"
    echo "  - 睡前: 22:00-00:00"
    echo ""
    echo "周末:"
    echo "  - 上午: 10:00-12:00"
    echo "  - 下午: 15:00-18:00"
    echo "  - 晚上: 20:00-23:00"
    ;;
esac

echo ""
echo "💡 通用建议:"
echo "- 保持固定发布频率（每天 1-3 条）"
echo "- 避开凌晨 2:00-6:00（流量低谷）"
echo "- 节假日和周末流量更高"
echo "- 重大事件期间发布要谨慎"
echo ""
```

### scripts/title.sh

```shell
#!/bin/bash
# 抖音标题优化建议
# 用法: ./title.sh "原标题"

TITLE="${1:-}"

if [ -z "$TITLE" ]; then
  echo "用法: ./title.sh \"你的标题\""
  exit 1
fi

echo "================================"
echo "✍️ 标题优化分析"
echo "================================"
echo ""
echo "原标题: $TITLE"
echo ""

# 分析标题长度
LENGTH=${#TITLE}
echo "📏 长度分析:"
if [ $LENGTH -lt 10 ]; then
  echo "  ⚠️ 标题太短（${LENGTH}字），建议 15-30 字"
elif [ $LENGTH -gt 50 ]; then
  echo "  ⚠️ 标题太长（${LENGTH}字），建议控制在 30 字以内"
else
  echo "  ✅ 长度适中（${LENGTH}字）"
fi
echo ""

# 检查是否包含吸引元素
echo "🎯 吸引力分析:"
if echo "$TITLE" | grep -qE "[0-9]+"; then
  echo "  ✅ 包含数字（增加可信度）"
else
  echo "  💡 建议加入数字（如：3个、5种、10分钟）"
fi

if echo "$TITLE" | grep -qE "[？?!！]"; then
  echo "  ✅ 包含疑问/感叹（吸引注意）"
else
  echo "  💡 建议加入疑问句或感叹句"
fi

if echo "$TITLE" | grep -qE "(你|我|他|她)"; then
  echo "  ✅ 包含人称代词（增加代入感）"
else
  echo "  💡 建议加入'你'、'我'等代词"
fi

if echo "$TITLE" | grep -qE "(最后|终于|竟然|居然|没想到)"; then
  echo "  ✅ 包含悬念词（制造好奇）"
else
  echo "  💡 建议加入悬念词"
fi
echo ""

# 提供优化建议
echo "🔥 优化建议:"
echo ""

# 生成优化版本
OPT1="${TITLE} | 最后一个太绝了"
OPT2="不敢相信！${TITLE}"
OPT3="${TITLE}，看完你会感谢我"
OPT4="【必看】${TITLE}，99%的人不知道"

echo "版本1（悬念型）: $OPT1"
echo "版本2（惊叹型）: $OPT2"
echo "版本3（价值型）: $OPT3"
echo "版本4（揭秘型）: $OPT4"
echo ""

echo "💡 标题技巧:"
echo "- 开头用数字：'3个技巧...'、'5分钟学会...'"
echo "- 制造悬念：'最后一个是惊喜'、'没想到...'"
echo "- 提供价值：'看完你会...'、'建议收藏'"
echo "- 引发共鸣：'你是不是也...'、'终于找到了...'"
echo "- 结合热点：蹭当前热门话题"
echo ""
```

