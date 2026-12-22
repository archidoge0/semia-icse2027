---
name: humanize-chinese
description: Detect and humanize AI-generated Chinese text with 6 style transforms (casual/zhihu/xiaohongshu/wechat/academic/literary). Removes "AI flavor" using 16 detection patterns. Pure Python, no dependencies. v1.1.0
allowed-tools:
  - Read
  - Write
  - Edit
  - exec
---

# Humanize Chinese AI Text

Comprehensive CLI for detecting and transforming Chinese AI-generated text. Makes robotic AI writing natural and human-like with 6 specialized writing style transforms.

**NEW in v1.1:** Style transforms (知乎/小红书/公众号/口语化/学术/文艺), enhanced detection (16 patterns), emotional analysis

## Quick Start

```bash
# Detect AI patterns (16 categories)
python scripts/detect_cn.py text.txt

# Humanize text
python scripts/humanize_cn.py text.txt -o clean.txt

# Scene-specific humanization
python scripts/humanize_cn.py text.txt --scene social  # Social media
python scripts/humanize_cn.py text.txt --scene tech    # Tech blog
python scripts/humanize_cn.py text.txt --scene formal  # Formal article

# NEW: Apply writing styles
python scripts/humanize_cn.py text.txt --style zhihu -o zhihu.txt
python scripts/humanize_cn.py text.txt --style xiaohongshu -o xhs.txt
python scripts/style_cn.py text.txt --style casual -o casual.txt

# List all available styles
python scripts/style_cn.py --list

# Compare before/after
python scripts/compare_cn.py text.txt -o clean.txt
```

---

## Detection Categories

The analyzer checks for **16 pattern categories** specific to Chinese AI text (v1.1 added 4 new patterns):

### Critical (Immediate AI Detection)
| Category | Examples |
|----------|----------|
| Three-Part Structure | 首先...其次...最后, 一方面...另一方面 |
| Mechanical Connectors | 值得注意的是, 综上所述, 不难发现 |
| Empty Grand Words | 赋能, 闭环, 智慧时代, 数字化转型 |

### High Signal
| Category | Examples |
|----------|----------|
| AI High-Frequency Words | 助力, 彰显, 凸显, 焕发, 深度剖析 |
| Technical Jargon Misuse | 解构, 量子纠缠, 光谱 (in non-tech context) |
| Excessive Rhetoric | 对偶句 (>2x), 排比句 (>1x), 引用句 (>4x) |

### Medium Signal
| Category | Examples |
|----------|----------|
| Punctuation Overuse | Dense em dashes, excessive semicolons |
| Obscure Metaphors | Forced, disconnected comparisons |
| Uniform Paragraphs | Equal-length paragraphs (no rhythm) |

### Style Signal
| Category | Examples |
|----------|----------|
| Low Burstiness | Monotonous sentence structure |
| Low Perplexity | Predictable word choices |
| Emotional Flatness | **NEW** Lack of emotional words and expressions |
| Repetitive Structure | **NEW** Sentence starters repeat >3 times |
| Slang Overuse | **NEW** Internet slang in formal context |
| Vocabulary Homogeneity | **NEW** Low diversity in word choice |

---

## Writing Style Transforms (NEW in v1.1)

Transform text into 6 specialized Chinese writing styles:

| Style | Name | Description | Best For |
|-------|------|-------------|----------|
| `casual` | 口语化风格 | Like chatting with friends — natural, relaxed | Social media, messaging |
| `zhihu` | 知乎风格 | Rational, in-depth, with personal opinions | Q&A platforms, thoughtful analysis |
| `xiaohongshu` | 小红书风格 | Enthusiastic, emoji-rich, product-focused | Lifestyle sharing, reviews, recommendations |
| `wechat` | 公众号风格 | Storytelling, engaging, relatable | WeChat articles, newsletters |
| `academic` | 学术风格 | Rigorous but not stiff, precise terminology | Academic papers, research reports |
| `literary` | 文艺风格 | Poetic, imagery-rich, metaphorical | Creative writing, essays |

### Usage

```bash
# Apply style directly
python scripts/style_cn.py input.txt --style zhihu -o output.txt

# Combine humanization + style
python scripts/humanize_cn.py ai_text.txt --style xiaohongshu -o natural.txt

# List all styles
python scripts/style_cn.py --list
```

### Style Features

#### Casual (口语化)
- Removes formal structure (首先/其次/最后)
- Adds colloquial connectors (说实话, 确实, 其实)
- Includes tone particles (吧, 呢, 啊)
- Light emoji usage

#### Zhihu (知乎)
- Personal opinion markers (从我的经验来看, 个人认为)
- Data/evidence support (实测发现, 根据XX调研)
- Example-driven (举个例子)
- Logical but conversational

#### Xiaohongshu (小红书)
- Enthusiastic openers (姐妹们！分享一下～)
- High emoji density (😊✨💯)
- Intensifiers (超级, 巨, 绝绝子, yyds)
- Hashtags (#好物分享)
- Short paragraphs

#### Wechat (公众号)
- Story-driven openings
- Questions for engagement (你有没有想过)
- Relatable scenarios
- Emotional connection

#### Academic (学术)
- Removes colloquialisms
- Precise terminology
- Formal connectors (研究表明, 数据显示)
- Reduces emotional expressions

#### Literary (文艺)
- Metaphors and imagery
- Poetic language
- Descriptive phrases (在XX的光影里)
- Artistic expressions

---

## Scripts

### detect_cn.py — Scan Chinese AI Patterns

```bash
python scripts/detect_cn.py essay.txt
python scripts/detect_cn.py essay.txt -j  # JSON output
python scripts/detect_cn.py essay.txt -s  # score only
echo "文本" | python scripts/detect_cn.py
```

**Output:**
- AI feature statistics (by category)
- AI probability score (low/medium/high/very high)
- Auto-fixable patterns marked
- Perplexity and burstiness indicators

### humanize_cn.py — Transform to Human-Like

```bash
python scripts/humanize_cn.py essay.txt
python scripts/humanize_cn.py essay.txt -o output.txt
python scripts/humanize_cn.py essay.txt --scene social  # Social media style
python scripts/humanize_cn.py essay.txt -a              # Aggressive mode
```

**Scene Parameters (--scene):**
- `social`: Social media (casual, conversational)
- `tech`: Tech blog (professional but approachable)
- `formal`: Formal article (rigorous but natural)
- `chat`: Chat/dialogue (friendly, concise)

**Auto-fixes:**
- Remove three-part structure (首先/其次/最后)
- Replace mechanical connectors (值得注意的是 → 注意/要提醒的是)
- Simplify empty words (赋能 → 帮助/提升, 闭环 → 完整流程)
- Reduce punctuation density (em dash, semicolon)
- Control rhetoric frequency (对偶, 排比, 比喻)

**Aggressive Mode (-a):**
- Add colloquial expressions
- Inject emotional color
- Vary sentence rhythm
- Add personal perspective

### compare_cn.py — Before/After Analysis

```bash
python scripts/compare_cn.py essay.txt
python scripts/compare_cn.py essay.txt --scene tech -o clean.txt
```

Shows AI feature comparison and score changes before/after transformation.

### style_cn.py — Writing Style Transform (NEW)

```bash
python scripts/style_cn.py essay.txt --style zhihu -o essay_zhihu.txt
python scripts/style_cn.py blog.txt --style xiaohongshu -o blog_xhs.txt
python scripts/style_cn.py --list  # Show all available styles
```

**Supported styles:** casual, zhihu, xiaohongshu, wechat, academic, literary

Transform text into specific Chinese writing styles with style-appropriate vocabulary, tone, and structure.

---

## Workflow

1. **Scan** for detection risk:
   ```bash
   python scripts/detect_cn.py document.txt
   ```

2. **Transform** with comparison:
   ```bash
   python scripts/compare_cn.py document.txt --scene tech -o document_v2.txt
   ```

3. **Verify** improvement:
   ```bash
   python scripts/detect_cn.py document_v2.txt -s
   ```

4. **Manual review** for content quality and scene appropriateness

---

## AI Probability Scoring

| Rating | Criteria |
|--------|----------|
| Very High | Three-part structure, mechanical connectors, or empty grand words present |
| High | >20 issues OR issue density >3% |
| Medium | >10 issues OR issue density >1.5% |
| Low | <10 issues AND density <1.5% |

---

## Scene-Specific Guidelines

### Social Media (社交媒体)
**Style:** Casual, conversational, like chatting with friends
- ✅ Short paragraphs (1-3 sentences)
- ✅ Colloquial expressions (说实话, 没想到, 真的绝了)
- ✅ Specific details (product names, locations, personal feelings)
- ✅ Emoji and hashtags
- ❌ Avoid: 值得注意的是, 总而言之
- ❌ Avoid: Long paragraphs, complex sentences

### Tech Blog (技术博客)
**Style:** Professional but approachable, can be humorous
- ✅ Specific tech stack, tool names
- ✅ Code examples, performance data
- ✅ Real experiences ("踩过的坑", "实测效果")
- ✅ Clear structure with headings (not numbered lists)
- ❌ Avoid: 赋能, 闭环, 生态
- ❌ Avoid: 首先/其次/最后structure

### Formal Article (正式文章)
**Style:** Objective, rigorous, but natural
- ✅ Clear logic with proper evidence
- ✅ Precise academic expressions
- ✅ Cited research sources
- ✅ Data and charts supporting arguments
- ❌ Avoid: Excessive rhetoric (对偶, 排比)
- ❌ Avoid: Empty grand words

### Chat/Dialogue (对话场景)
**Style:** Friendly, patient, genuine
- ✅ Concise, targeted responses
- ✅ Empathy and understanding
- ✅ Direct solutions
- ✅ Moderate emoji use
- ❌ Avoid: 很高兴为您服务 (template phrases)
- ❌ Avoid: Lengthy explanations, repetitive questions

---

## Customizing Patterns

Edit `scripts/patterns_cn.json` to add/modify:
- `ai_vocabulary_cn` — Chinese AI high-frequency words
- `filler_phrases_cn` — Clichés and replacements
- `empty_words_cn` — Empty grand vocabulary
- `rhetoric_limits` — Rhetoric frequency limits
- `scene_styles` — Scene-specific style configs

---

## Batch Processing

```bash
# Scan all files
for f in *.txt; do
  echo "=== $f ==="
  python scripts/detect_cn.py "$f" -s
done

# Transform all markdown (tech blog style)
for f in *.md; do
  python scripts/humanize_cn.py "$f" --scene tech -o "${f%.md}_clean.md"
done
```

---

## Reference

Based on comprehensive Chinese AI writing research:
- Tencent News: "Deconstructing 'AI Flavor': Why We Dislike AI Writing"
- 53AI: "Detection and Optimization of Article 'AI Flavor'"
- AIGCleaner and other Chinese de-AI tools
- Wikipedia: "Signs of AI Writing" (English reference)

Key insights:
- **Perplexity**: AI text has low perplexity (predictable word choices)
- **Burstiness**: AI text has low burstiness (uniform sentence structure)
- **Emotion**: AI text lacks strong opinions and personal color

## [Additional Markdown]

### README.md

# Humanize Chinese AI Text

Detect and transform AI-generated Chinese text to make it natural and undetectable.

## Overview

This ClawHub skill identifies "AI flavor" (AI 味) in Chinese text and rewrites it to sound human-like. Based on comprehensive research of Chinese AI writing patterns from mainstream models (ChatGPT, DeepSeek, etc.).

## Features

- **16 detection categories** specific to Chinese AI text (NEW: emotional flatness, vocabulary diversity, slang overuse, etc.)
- **Scene-specific humanization** (social media, tech blogs, formal articles, chat)
- **6 style transforms** (casual, zhihu, xiaohongshu, wechat, academic, literary) — NEW in v1.1!
- **Pure Python** — no dependencies required
- **CLI-friendly** — supports files and stdin/stdout

## Quick Start

```bash
# Detect AI patterns
python scripts/detect_cn.py text.txt

# Humanize with default settings
python scripts/humanize_cn.py text.txt -o clean.txt

# Scene-specific humanization
python scripts/humanize_cn.py text.txt --scene social -o social.txt
python scripts/humanize_cn.py text.txt --scene tech -o tech.txt

# NEW: Apply specific writing styles
python scripts/humanize_cn.py text.txt --style zhihu -o zhihu.txt
python scripts/humanize_cn.py text.txt --style xiaohongshu -o xhs.txt
python scripts/style_cn.py text.txt --style casual -o casual.txt

# Compare before/after
python scripts/compare_cn.py text.txt -o clean.txt
```

## Detection Categories

### Critical (Immediate AI Detection)
- Three-part structure (首先...其次...最后)
- Mechanical connectors (值得注意的是, 综上所述)
- Empty grand words (赋能, 闭环, 智慧时代)

### High Signal
- AI high-frequency words (助力, 彰显, 凸显)
- Technical jargon misuse (解构, 量子纠缠 in non-tech context)
- Excessive rhetoric (对偶句 >2x, 排比句 >1x)

### Medium Signal
- Punctuation overuse (em dashes, semicolons, ellipses)
- Obscure metaphors
- Uniform paragraph lengths
- Repetitive sentence structure (NEW)
- Internet slang overuse (NEW)

### Style Signal
- Low burstiness (monotonous sentence structure)
- Low perplexity (predictable word choices)
- Emotional flatness (lack of emotion) — NEW
- Vocabulary homogeneity (NEW)

## Scene Styles

| Scene | Style | Use Case |
|-------|-------|----------|
| `social` | Casual, conversational | WeChat, Weibo, Xiaohongshu |
| `tech` | Professional but approachable | Tech blogs, documentation |
| `formal` | Rigorous but natural | Reports, articles |
| `chat` | Friendly, concise | Customer service, dialogue |

## Writing Style Transforms (NEW in v1.1)

Transform your text into different Chinese writing styles:

| Style | Description | Best For |
|-------|-------------|----------|
| `casual` | 口语化风格 — Like chatting with friends | Social media, messaging |
| `zhihu` | 知乎风格 — Rational, in-depth, personal opinion | Q&A platforms, thoughtful posts |
| `xiaohongshu` | 小红书风格 — Enthusiastic, emoji-rich, product recommendations | Lifestyle sharing, product reviews |
| `wechat` | 公众号风格 — Storytelling, engaging, relatable | WeChat articles, newsletters |
| `academic` | 学术风格 — Rigorous but not stiff | Academic writing, research |
| `literary` | 文艺风格 — Poetic, imagery-rich | Creative writing, essays |

### Usage

```bash
# List all available styles
python scripts/style_cn.py --list

# Apply specific style
python scripts/style_cn.py essay.txt --style zhihu -o essay_zhihu.txt
python scripts/style_cn.py blog.txt --style xiaohongshu -o blog_xhs.txt

# Combine with humanization
python scripts/humanize_cn.py ai_text.txt --style casual -o natural.txt
```

## Examples

### Social Media Transformation

**Before (AI):**
```
在当今这个智慧时代，人工智能技术正在深刻地改变着软件开发的方方面面。
首先，AI 编程助手能够显著提升代码编写效率。其次，它可以帮助开发者快速
理解复杂的代码逻辑。最后，AI 工具在代码审查和测试方面也展现出了巨大的
潜力。值得注意的是，我们在享受 AI 带来便利的同时，也应该保持独立思考
的能力。
```

**After (Human):**
```
AI 编程助手这两年确实火了，像 Copilot、Cursor 这些工具，写代码时自动
补全、生成测试用例，省了不少时间。尤其是看别人的代码，以前得翻半天文档，
现在 AI 直接给个解释，效率提升明显。

不过也有坑。有时候 AI 生成的代码看着能跑，实际逻辑有问题，调试反而更
花时间。而且太依赖它，自己的思考能力会不会退化？这事儿得掂量掂量。
```

## Scripts

### detect_cn.py
Scan for AI patterns and calculate AI probability.

```bash
python scripts/detect_cn.py text.txt        # Full report
python scripts/detect_cn.py text.txt -s     # Score only
python scripts/detect_cn.py text.txt -j     # JSON output
echo "文本" | python scripts/detect_cn.py   # From stdin
```

### humanize_cn.py
Transform AI text to human-like.

```bash
python scripts/humanize_cn.py text.txt              # Basic
python scripts/humanize_cn.py text.txt -o out.txt   # Save to file
python scripts/humanize_cn.py text.txt --scene social  # Scene-specific
python scripts/humanize_cn.py text.txt -a           # Aggressive mode
```

### compare_cn.py
Compare detection scores before and after.

```bash
python scripts/compare_cn.py text.txt
python scripts/compare_cn.py text.txt --scene tech -o clean.txt
```

### style_cn.py (NEW)
Transform text into specific writing styles.

```bash
python scripts/style_cn.py text.txt --style zhihu -o output.txt
python scripts/style_cn.py text.txt --style xiaohongshu -o xhs.txt
python scripts/style_cn.py --list  # Show all available styles
```

**Available styles:** casual, zhihu, xiaohongshu, wechat, academic, literary

## AI Probability Scoring

| Rating | Criteria |
|--------|----------|
| Very High | Critical patterns present (three-part, mechanical connectors, empty words) |
| High | >20 issues OR density >3% |
| Medium | >10 issues OR density >1.5% |
| Low | <10 issues AND density <1.5% |

## Research Base

This skill is based on comprehensive Chinese AI writing research:
- Tencent News: "Deconstructing 'AI Flavor'"
- 53AI: "Detection and Optimization of Article 'AI Flavor'"
- AIGCleaner and other de-AI tools
- Statistical analysis of major Chinese LLMs

## License

MIT

## Author

Created for ClawHub by voidborne-d


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "swaylq",
  "slug": "humanize-chinese",
  "displayName": "Humanize Chinese",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771832233058,
    "commit": "https://github.com/openclaw/skills/commit/b6bb7d73014ea679d14091c05d5b3c33fcb0cd60"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "humanize-chinese",
  "version": "1.1.0",
  "description": "Detect and humanize AI-generated Chinese text with multiple style transforms. ClawHub skill for making AI writing natural and undetectable.",
  "main": "SKILL.md",
  "scripts": {
    "detect": "python scripts/detect_cn.py",
    "humanize": "python scripts/humanize_cn.py",
    "compare": "python scripts/compare_cn.py",
    "style": "python scripts/style_cn.py"
  },
  "keywords": [
    "ai",
    "chinese",
    "humanize",
    "detector",
    "clawhub",
    "skill",
    "ai-detector",
    "chinese-ai",
    "deai",
    "去ai化"
  ],
  "author": "voidborne-d",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/voidborne-d/humanize-chinese.git"
  },
  "bugs": {
    "url": "https://github.com/voidborne-d/humanize-chinese/issues"
  },
  "homepage": "https://github.com/voidborne-d/humanize-chinese#readme"
}
```

### scripts/compare_cn.py

```python
#!/usr/bin/env python3
"""
Compare AI detection scores before and after humanization
"""

import sys
import subprocess
import os

def run_detect(text):
    """Run detect_cn.py and get score"""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    detect_script = os.path.join(script_dir, 'detect_cn.py')
    
    try:
        result = subprocess.run(
            ['python3', detect_script, '-s'],
            input=text.encode('utf-8'),
            capture_output=True,
            timeout=10
        )
        return result.stdout.decode('utf-8').strip()
    except Exception as e:
        return f'error: {e}'

def run_humanize(text, scene='general', aggressive=False):
    """Run humanize_cn.py and get result"""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    humanize_script = os.path.join(script_dir, 'humanize_cn.py')
    
    cmd = ['python3', humanize_script, '--scene', scene]
    if aggressive:
        cmd.append('-a')
    
    try:
        result = subprocess.run(
            cmd,
            input=text.encode('utf-8'),
            capture_output=True,
            timeout=10
        )
        return result.stdout.decode('utf-8')
    except Exception as e:
        return f'error: {e}'

def main():
    # Parse arguments
    output_file = None
    scene = 'general'
    aggressive = False
    
    i = 1
    while i < len(sys.argv):
        arg = sys.argv[i]
        if arg == '-o' and i + 1 < len(sys.argv):
            output_file = sys.argv[i + 1]
            i += 2
        elif arg == '--scene' and i + 1 < len(sys.argv):
            scene = sys.argv[i + 1]
            i += 2
        elif arg == '-a':
            aggressive = True
            i += 1
        elif arg.startswith('-'):
            i += 1
        else:
            filepath = arg
            i += 1
    
    # Read input
    try:
        if 'filepath' in locals():
            with open(filepath, 'r', encoding='utf-8') as f:
                original_text = f.read()
        else:
            original_text = sys.stdin.read()
    except FileNotFoundError:
        print(f'错误: 文件未找到 {filepath}', file=sys.stderr)
        sys.exit(1)
    
    # Get original score
    print('正在检测原文...')
    original_score = run_detect(original_text)
    
    # Humanize
    print('正在人类化改写...')
    humanized_text = run_humanize(original_text, scene, aggressive)
    
    # Get new score
    print('正在检测改写后...')
    new_score = run_detect(humanized_text)
    
    # Show comparison
    print('\n=== 对比结果 ===\n')
    print(f'原文 AI 概率: {original_score}')
    print(f'改写后 AI 概率: {new_score}')
    print()
    
    # Improvement assessment
    score_levels = {'low': 0, 'medium': 1, 'high': 2, 'very high': 3}
    original_level = score_levels.get(original_score, -1)
    new_level = score_levels.get(new_score, -1)
    
    if new_level < original_level:
        improvement = original_level - new_level
        print(f'✅ 改善了 {improvement} 个等级')
    elif new_level == original_level:
        print('⚠️  等级未变化（可能需要手动优化）')
    else:
        print('❌ 检测等级上升（不太可能）')
    
    print()
    
    # Save output
    if output_file:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(humanized_text)
        print(f'改写结果已保存到: {output_file}')
    else:
        print('=== 改写后文本 ===\n')
        print(humanized_text)

if __name__ == '__main__':
    main()
```

### scripts/detect_cn.py

```python
#!/usr/bin/env python3
"""
Chinese AI Text Detector
Scans for AI-generated patterns in Chinese text
"""

import sys
import json
import re
from collections import defaultdict

# Detection patterns
PATTERNS = {
    # Critical patterns
    'three_part_structure': [
        r'首先[，,].*其次[，,].*最后',
        r'一方面[，,].*另一方面',
        r'第一[，,].*第二[，,].*第三',
        r'第一点.*第二点.*第三点',
    ],
    'mechanical_connectors': [
        '值得注意的是', '综上所述', '不难发现', '总而言之',
        '与此同时', '在此基础上', '由此可见', '此外',
        '不仅如此', '换句话说', '更重要的是', '需要强调的是',
    ],
    'empty_grand_words': [
        '赋能', '闭环', '智慧时代', '数字化转型', '生态',
        '愿景', '力量', '成就', '未来展望', '战略高度',
        '顶层设计', '协同增效', '降本增效', '打通壁垒',
    ],
    
    # High signal patterns
    'ai_high_freq_words': [
        '助力', '彰显', '凸显', '焕发', '深度剖析',
        '解构', '量子纠缠', '光谱', '加持', '赛道',
        '破圈', '出圈', '内卷', '颠覆', '革新',
        '创新驱动', '深度融合', '持续赋能', '全面升级',
    ],
    'technical_jargon': [
        '解构', '量子纠缠', '赛博', '光谱', '维度',
        '范式', '路径', '矩阵', '框架', '模型',
    ],
    
    # Medium signal patterns
    'filler_phrases': [
        '值得一提的是', '需要指出的是', '不得不说',
        '毫无疑问', '显而易见', '众所周知',
        '不言而喻', '如前所述', '正如我们所知',
    ],
    
    # Punctuation patterns
    'em_dash': '—',
    'semicolon': '；',
    'colon': '：',
    'ellipsis': '……',
    
    # Emotion indicators (lack of emotion is AI signal)
    'emotional_words': [
        '愤怒', '高兴', '难过', '失望', '惊讶', '担心',
        '开心', '郁闷', '焦虑', '兴奋', '害怕', '感动',
    ],
    
    # Internet slang (overuse is AI signal when mismatched)
    'internet_slang': [
        'yyds', '绝绝子', '破防', 'emo', 'cpu',
        '拿捏', '整活', '梗', '有梗', '无语',
    ],
}

# Replacements for humanization
REPLACEMENTS = {
    '值得注意的是': ['注意', '要提醒的是', '特别说一下'],
    '综上所述': ['总之', '说到底', '简单讲'],
    '不难发现': ['可以看到', '很明显'],
    '总而言之': ['总之', '总的来说'],
    '赋能': ['帮助', '提升', '支持'],
    '闭环': ['完整流程', '全链路'],
    '深度剖析': ['深入分析', '仔细看看'],
    '此外': ['另外', '还有'],
    '与此同时': ['同时', '这时候'],
}

def count_chinese_chars(text):
    """Count Chinese characters"""
    return len(re.findall(r'[\u4e00-\u9fff]', text))

def detect_patterns(text):
    """Detect AI patterns in Chinese text"""
    issues = defaultdict(list)
    char_count = count_chinese_chars(text)
    
    # Critical: Three-part structure
    for pattern in PATTERNS['three_part_structure']:
        matches = re.findall(pattern, text, re.DOTALL)
        for match in matches:
            issues['three_part_structure'].append(match[:50])
    
    # Critical: Mechanical connectors
    for phrase in PATTERNS['mechanical_connectors']:
        count = text.count(phrase)
        if count > 0:
            issues['mechanical_connectors'].append(f'{phrase} ({count}x)')
    
    # Critical: Empty grand words
    for word in PATTERNS['empty_grand_words']:
        count = text.count(word)
        if count > 0:
            issues['empty_grand_words'].append(f'{word} ({count}x)')
    
    # High signal: AI high-frequency words
    for word in PATTERNS['ai_high_freq_words']:
        count = text.count(word)
        if count > 0:
            issues['ai_high_freq_words'].append(f'{word} ({count}x)')
    
    # High signal: Filler phrases
    for phrase in PATTERNS['filler_phrases']:
        count = text.count(phrase)
        if count > 0:
            issues['filler_phrases'].append(f'{phrase} ({count}x)')
    
    # Medium signal: Punctuation overuse and distribution
    em_dash_count = text.count(PATTERNS['em_dash'])
    semicolon_count = text.count(PATTERNS['semicolon'])
    colon_count = text.count(PATTERNS['colon'])
    ellipsis_count = text.count(PATTERNS['ellipsis'])
    
    if char_count > 0:
        em_dash_density = em_dash_count / char_count * 100
        semicolon_density = semicolon_count / char_count * 100
        ellipsis_density = ellipsis_count / char_count * 100
        
        if em_dash_density > 1.0:
            issues['punctuation_overuse'].append(f'破折号过多 ({em_dash_count})')
        if semicolon_density > 0.5:
            issues['punctuation_overuse'].append(f'分号过多 ({semicolon_count})')
        if ellipsis_density > 1.5:
            issues['punctuation_overuse'].append(f'省略号过多 ({ellipsis_count})')
    
    # Detect parallel structures (对偶句)
    parallel_pattern = r'[，,][^，,。！？]{4,10}[；;，,][^，,。！？]{4,10}[。！？]'
    parallels = re.findall(parallel_pattern, text)
    if len(parallels) > 2:
        issues['excessive_rhetoric'].append(f'对偶句过多 ({len(parallels)})')
    
    # Detect uniform paragraph lengths
    paragraphs = [p.strip() for p in text.split('\n\n') if p.strip()]
    if len(paragraphs) >= 3:
        lengths = [len(p) for p in paragraphs]
        avg_len = sum(lengths) / len(lengths)
        variance = sum((l - avg_len) ** 2 for l in lengths) / len(lengths)
        if variance < avg_len * 0.1:  # Low variance = uniform
            issues['uniform_paragraphs'].append(f'段落长度过于均匀')
    
    # NEW: Detect emotional flatness
    emotional_count = sum(text.count(word) for word in PATTERNS['emotional_words'])
    if char_count > 0:
        emotional_density = emotional_count / char_count * 100
        if emotional_density < 0.1 and char_count > 500:  # Very low emotion in long text
            issues['emotional_flatness'].append(f'情感表达不足 (密度: {emotional_density:.2f}%)')
    
    # NEW: Detect vocabulary diversity (low = AI)
    sentences = re.split(r'[。！？]', text)
    if len(sentences) > 5:
        avg_sentence_len = sum(len(s) for s in sentences) / len(sentences)
        len_variance = sum((len(s) - avg_sentence_len) ** 2 for s in sentences) / len(sentences)
        if len_variance < avg_sentence_len * 0.2:
            issues['low_burstiness'].append(f'句子长度过于均匀 (低突发性)')
    
    # NEW: Detect repetitive sentence starters
    sentence_starters = defaultdict(int)
    for sent in sentences[:20]:  # Check first 20 sentences
        sent = sent.strip()
        if len(sent) > 3:
            starter = sent[:2]
            sentence_starters[starter] += 1
    
    max_repeat = max(sentence_starters.values()) if sentence_starters else 0
    if max_repeat > 3:
        issues['repetitive_structure'].append(f'句首重复过多 (最高{max_repeat}次)')
    
    # NEW: Check for internet slang overuse (context mismatch)
    slang_count = sum(text.count(word) for word in PATTERNS['internet_slang'])
    if slang_count > 5 and '学术' not in text and '论文' not in text:
        # High slang in non-casual context
        issues['slang_overuse'].append(f'网络用语过度 ({slang_count}次)')
    
    return issues, char_count

def calculate_score(issues, char_count):
    """Calculate AI probability score"""
    total_issues = sum(len(v) for v in issues.values())
    
    # Critical patterns trigger very high
    critical_count = (
        len(issues.get('three_part_structure', [])) +
        len(issues.get('mechanical_connectors', [])) +
        len(issues.get('empty_grand_words', []))
    )
    
    if critical_count > 0:
        return 'very high'
    
    # Calculate density
    if char_count > 0:
        density = total_issues / char_count * 100
    else:
        density = 0
    
    if total_issues > 20 or density > 3:
        return 'high'
    elif total_issues > 10 or density > 1.5:
        return 'medium'
    else:
        return 'low'

def format_output(issues, char_count, score, as_json=False, score_only=False):
    """Format detection results"""
    total_issues = sum(len(v) for v in issues.values())
    
    if score_only:
        return score
    
    if as_json:
        return json.dumps({
            'score': score,
            'char_count': char_count,
            'total_issues': total_issues,
            'issues': dict(issues)
        }, ensure_ascii=False, indent=2)
    
    # Human-readable output
    lines = []
    lines.append(f'AI 概率: {score.upper()}')
    lines.append(f'字符数: {char_count}')
    lines.append(f'问题总数: {total_issues}')
    lines.append('')
    
    # Category breakdown
    category_names = {
        'three_part_structure': '【严重】三段式套路',
        'mechanical_connectors': '【严重】机械连接词',
        'empty_grand_words': '【严重】空洞宏大词',
        'ai_high_freq_words': '【高信号】AI 高频词',
        'filler_phrases': '【中等】套话',
        'excessive_rhetoric': '【高信号】过度修辞',
        'punctuation_overuse': '【中等】标点过度',
        'uniform_paragraphs': '【中等】段落均匀',
        'emotional_flatness': '【风格】情感平淡',
        'low_burstiness': '【风格】低突发性',
        'repetitive_structure': '【中等】结构重复',
        'slang_overuse': '【中等】网络用语过度',
    }
    
    for category, name in category_names.items():
        if category in issues and issues[category]:
            lines.append(f'{name}: {len(issues[category])}')
            for item in issues[category][:3]:  # Show first 3
                lines.append(f'  - {item}')
            if len(issues[category]) > 3:
                lines.append(f'  ... 还有 {len(issues[category]) - 3} 个')
            lines.append('')
    
    return '\n'.join(lines)

def main():
    # Parse arguments
    as_json = '-j' in sys.argv
    score_only = '-s' in sys.argv
    
    # Read input
    if len(sys.argv) > 1 and sys.argv[1] not in ['-j', '-s']:
        filepath = sys.argv[1]
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                text = f.read()
        except FileNotFoundError:
            print(f'错误: 文件未找到 {filepath}', file=sys.stderr)
            sys.exit(1)
    else:
        text = sys.stdin.read()
    
    # Detect patterns
    issues, char_count = detect_patterns(text)
    score = calculate_score(issues, char_count)
    
    # Output results
    output = format_output(issues, char_count, score, as_json, score_only)
    print(output)

if __name__ == '__main__':
    main()
```

### scripts/humanize_cn.py

```python
#!/usr/bin/env python3
"""
Chinese AI Text Humanizer
Transforms AI-generated Chinese text to sound more natural
"""

import sys
import re
import random

# Replacement mappings
REPLACEMENTS = {
    '值得注意的是': ['注意', '要提醒的是', '特别说一下'],
    '综上所述': ['总之', '说到底', '简单讲'],
    '不难发现': ['可以看到', '很明显'],
    '总而言之': ['总之', '总的来说'],
    '与此同时': ['同时', '这时候'],
    '在此基础上': ['基于这个', '在这个基础上'],
    '由此可见': ['所以', '可见'],
    '此外': ['另外', '还有'],
    '需要指出的是': ['要说的是', '需要注意'],
    '值得一提的是': ['值得说的是', '还有一点'],
    '赋能': ['帮助', '提升', '支持'],
    '闭环': ['完整流程', '全链路'],
    '深度剖析': ['深入分析', '仔细看看'],
    '智慧时代': ['今天', '当下', '现在'],
    '数字化转型': ['数字化', '转型升级'],
    '助力': ['帮助', '支持'],
    '彰显': ['展现', '体现'],
    '凸显': ['突出', '显示'],
    '焕发': ['展现', '释放'],
}

# Scene-specific styles
SCENE_STYLES = {
    'social': {
        'add_casual_phrases': ['说实话', '没想到', '真的', '确实', '挺'],
        'add_emoji': True,
        'shorten_paragraphs': True,
    },
    'tech': {
        'keep_technical': True,
        'add_practical_phrases': ['实测', '踩过的坑', '实际使用中'],
    },
    'formal': {
        'keep_formal': True,
        'reduce_rhetoric': True,
    },
    'chat': {
        'conversational': True,
        'add_friendly_phrases': ['明白了', '好的', '没问题'],
    },
}

def remove_three_part_structure(text):
    """Remove 首先...其次...最后 patterns"""
    # Replace with natural transitions
    text = re.sub(r'首先[，,]\s*', '', text)
    text = re.sub(r'其次[，,]\s*', '另外，', text)
    text = re.sub(r'最后[，,]\s*', '还有，', text)
    
    # Remove 第一...第二...第三
    text = re.sub(r'第一[，,]\s*', '', text)
    text = re.sub(r'第二[，,]\s*', '接着，', text)
    text = re.sub(r'第三[，,]\s*', '然后，', text)
    
    return text

def replace_phrases(text, aggressive=False):
    """Replace AI phrases with natural alternatives"""
    for phrase, alternatives in REPLACEMENTS.items():
        if phrase in text:
            # Use random alternative for variety
            replacement = random.choice(alternatives) if aggressive else alternatives[0]
            text = text.replace(phrase, replacement)
    
    return text

def reduce_punctuation(text):
    """Reduce excessive punctuation"""
    # Limit em dashes
    segments = text.split('—')
    if len(segments) > 3:
        # Keep only first 2 em dashes
        text = segments[0] + '—' + segments[1] + '，' + '，'.join(segments[2:])
    
    # Replace excessive semicolons with commas
    text = re.sub(r'；', '，', text)
    
    return text

def vary_sentence_structure(text, aggressive=False):
    """Add variety to sentence structure"""
    if not aggressive:
        return text
    
    # Split into sentences
    sentences = re.split(r'([。！？])', text)
    result = []
    
    for i in range(0, len(sentences) - 1, 2):
        sentence = sentences[i]
        punct = sentences[i + 1] if i + 1 < len(sentences) else ''
        
        # Randomly add casual connectors
        if i > 0 and random.random() < 0.3:
            casual_connectors = ['不过', '但是', '而且', '另外']
            sentence = random.choice(casual_connectors) + '，' + sentence
        
        result.append(sentence + punct)
    
    return ''.join(result)

def add_colloquial_expressions(text, scene='general'):
    """Add colloquial expressions based on scene"""
    if scene == 'social':
        # Add casual phrases
        casual_phrases = ['说实话', '没想到', '确实']
        if random.random() < 0.3:
            first_sentence = text.split('。')[0]
            text = text.replace(first_sentence, random.choice(casual_phrases) + '，' + first_sentence, 1)
    
    elif scene == 'tech':
        # Add practical phrases
        practical = ['实测', '从经验来看', '实际使用中']
        if random.random() < 0.3:
            text = re.sub(r'(经过|通过)测试', random.choice(practical), text)
    
    return text

def shorten_paragraphs(text):
    """Break long paragraphs into shorter ones"""
    paragraphs = text.split('\n\n')
    result = []
    
    for para in paragraphs:
        if len(para) > 300:  # Long paragraph
            # Split at sentence boundaries
            sentences = re.split(r'([。！？])', para)
            chunks = []
            current_chunk = ''
            
            for i in range(0, len(sentences) - 1, 2):
                sentence = sentences[i] + (sentences[i + 1] if i + 1 < len(sentences) else '')
                if len(current_chunk) + len(sentence) > 150:
                    chunks.append(current_chunk)
                    current_chunk = sentence
                else:
                    current_chunk += sentence
            
            if current_chunk:
                chunks.append(current_chunk)
            
            result.append('\n\n'.join(chunks))
        else:
            result.append(para)
    
    return '\n\n'.join(result)

def humanize(text, scene='general', aggressive=False):
    """Apply all humanization transformations"""
    # Step 1: Remove three-part structure
    text = remove_three_part_structure(text)
    
    # Step 2: Replace AI phrases
    text = replace_phrases(text, aggressive)
    
    # Step 3: Reduce punctuation
    text = reduce_punctuation(text)
    
    # Step 4: Vary sentence structure (if aggressive)
    if aggressive:
        text = vary_sentence_structure(text, aggressive)
    
    # Step 5: Add colloquial expressions
    text = add_colloquial_expressions(text, scene)
    
    # Step 6: Shorten paragraphs for social media
    if scene == 'social':
        text = shorten_paragraphs(text)
    
    return text

def main():
    # Parse arguments
    output_file = None
    scene = 'general'
    style = None
    aggressive = False
    
    i = 1
    while i < len(sys.argv):
        arg = sys.argv[i]
        if arg == '-o' and i + 1 < len(sys.argv):
            output_file = sys.argv[i + 1]
            i += 2
        elif arg == '--scene' and i + 1 < len(sys.argv):
            scene = sys.argv[i + 1]
            i += 2
        elif arg == '--style' and i + 1 < len(sys.argv):
            style = sys.argv[i + 1]
            i += 2
        elif arg == '-a':
            aggressive = True
            i += 1
        elif arg.startswith('-'):
            i += 1
        else:
            filepath = arg
            i += 1
    
    # Read input
    try:
        if 'filepath' in locals():
            with open(filepath, 'r', encoding='utf-8') as f:
                text = f.read()
        else:
            text = sys.stdin.read()
    except FileNotFoundError:
        print(f'错误: 文件未找到 {filepath}', file=sys.stderr)
        sys.exit(1)
    
    # Humanize text
    result = humanize(text, scene, aggressive)
    
    # Apply style if specified
    if style:
        # Import and apply style transformation
        import os
        import subprocess
        script_dir = os.path.dirname(os.path.abspath(__file__))
        style_script = os.path.join(script_dir, 'style_cn.py')
        
        if os.path.exists(style_script):
            # Save intermediate result
            import tempfile
            with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False, encoding='utf-8') as tmp:
                tmp.write(result)
                tmp_path = tmp.name
            
            try:
                # Apply style transformation
                proc = subprocess.run(
                    ['python3', style_script, tmp_path, '--style', style],
                    capture_output=True,
                    text=True,
                    encoding='utf-8'
                )
                if proc.returncode == 0:
                    result = proc.stdout
                else:
                    print(f'警告: 风格转换失败: {proc.stderr}', file=sys.stderr)
            finally:
                os.unlink(tmp_path)
        else:
            print(f'警告: 未找到风格转换脚本 {style_script}', file=sys.stderr)
    
    # Output
    if output_file:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(result)
        style_info = f' (风格: {style})' if style else ''
        print(f'已保存到 {output_file}{style_info}')
    else:
        print(result)

if __name__ == '__main__':
    main()
```

### scripts/style_cn.py

```python
#!/usr/bin/env python3
"""
Chinese Text Style Transformer
将文本转换为不同的中文写作风格
支持：口语化、知乎、小红书、公众号、学术、文艺等风格
"""

import sys
import re
import random

# 风格配置
STYLES = {
    'casual': {
        'name': '口语化风格',
        'description': '像朋友聊天，适合社交媒体',
        'connectors': ['说实话', '没想到', '确实', '挺', '真的', '其实', '不过'],
        'sentence_starters': ['你看', '我觉得', '说起来', '话说', '讲真'],
        'intensifiers': ['真的', '超级', '特别', '非常', '相当', '蛮'],
        'endings': ['吧', '呢', '啊', '哦', '嘛'],
        'avoid_formal': True,
        'use_emoji': True,
        'short_paragraphs': True,
    },
    
    'zhihu': {
        'name': '知乎风格',
        'description': '理性、有深度、带个人观点',
        'connectors': ['从我的经验来看', '实际上', '具体来说', '举个例子'],
        'sentence_starters': ['我认为', '个人觉得', '依我看', '说实在的'],
        'data_phrases': ['数据显示', '根据XX调研', '实测发现', '对比后发现'],
        'opinion_markers': ['我不这么认为', '这种说法有待商榷', '更准确的说法是'],
        'use_examples': True,
        'use_data': True,
        'logical_depth': True,
    },
    
    'xiaohongshu': {
        'name': '小红书风格',
        'description': '活泼、emoji多、种草感',
        'connectors': ['姐妹们', '真的绝了', '爱了爱了', '太好用了', '必须推荐'],
        'sentence_starters': ['分享一下', '来说说', '强烈推荐', '今天要说的是'],
        'intensifiers': ['超级', '巨', '绝绝子', 'yyds', '神仙', '宝藏'],
        'emoji_density': 'high',
        'use_hashtags': True,
        'enthusiastic': True,
        'short_sentences': True,
    },
    
    'wechat': {
        'name': '公众号风格',
        'description': '有故事感、引人入胜',
        'openings': ['你有没有想过', '曾经有这样一个故事', '最近发生了一件事', '很多人都经历过'],
        'connectors': ['这让我想起了', '说到这里', '你可能会问', '答案是'],
        'storytelling': True,
        'emotional': True,
        'relatable': True,
        'use_questions': True,
    },
    
    'academic': {
        'name': '学术风格',
        'description': '严谨但不死板',
        'connectors': ['研究表明', '数据显示', '实验结果表明', '根据XX理论'],
        'avoid_colloquial': True,
        'use_citations': True,
        'precise_terms': True,
        'logical_structure': True,
        'reduce_emotion': True,
    },
    
    'literary': {
        'name': '文艺风格',
        'description': '有文学感、意境',
        'connectors': ['仿佛', '犹如', '宛如', '恰似'],
        'descriptive_phrases': ['在XX的光影里', '伴随着XX的气息', '如同XX般'],
        'use_metaphor': True,
        'use_imagery': True,
        'poetic': True,
        'emotional_depth': True,
    },
}

# 通用替换规则
FORMAL_TO_CASUAL = {
    '首先': '首先',  # 直接删除或替换
    '其次': '再说',
    '最后': '最后',
    '值得注意的是': '注意',
    '综上所述': '总之',
    '不难发现': '可以看到',
    '总而言之': '总的来说',
    '与此同时': '同时',
    '在此基础上': '基于这个',
    '由此可见': '所以',
    '此外': '另外',
    '然而': '但是',
    '因此': '所以',
    '并且': '而且',
}

# Emoji库（按情感分类）
EMOJIS = {
    'positive': ['😊', '👍', '❤️', '🎉', '✨', '💪', '🔥', '👏', '💯', '🌟'],
    'thinking': ['🤔', '💭', '💡', '🧐', '👀'],
    'warning': ['⚠️', '❗', '⚡', '🚨'],
    'casual': ['😂', '💀', '😅', '🙃', '😎'],
}

def remove_formal_structure(text):
    """移除正式的三段式结构"""
    # 删除"首先、其次、最后"
    text = re.sub(r'首先[，,]\s*', '', text)
    text = re.sub(r'其次[，,]\s*', '', text)
    text = re.sub(r'最后[，,]\s*', '', text)
    
    # 删除"第一、第二、第三"
    text = re.sub(r'第[一二三四五][，,、]\s*', '', text)
    
    return text

def add_casual_connectors(text, style_config):
    """添加口语化连接词"""
    if 'connectors' not in style_config:
        return text
    
    sentences = re.split(r'([。！？])', text)
    result = []
    
    for i in range(0, len(sentences) - 1, 2):
        sentence = sentences[i]
        punct = sentences[i + 1] if i + 1 < len(sentences) else ''
        
        # 随机在句首添加连接词
        if i > 0 and random.random() < 0.2:
            connector = random.choice(style_config['connectors'])
            sentence = connector + '，' + sentence
        
        result.append(sentence + punct)
    
    return ''.join(result)

def add_emojis(text, density='medium'):
    """添加emoji表情"""
    if density == 'none':
        return text
    
    sentences = re.split(r'([。！？])', text)
    result = []
    emoji_prob = {'low': 0.1, 'medium': 0.2, 'high': 0.4}.get(density, 0.2)
    
    for i in range(0, len(sentences) - 1, 2):
        sentence = sentences[i]
        punct = sentences[i + 1] if i + 1 < len(sentences) else ''
        
        # 在句尾添加emoji
        if random.random() < emoji_prob:
            # 根据句子情感选择emoji类型
            if '?' in punct or '吗' in sentence:
                emoji = random.choice(EMOJIS['thinking'])
            elif '!' in punct or any(w in sentence for w in ['太', '超', '很', '特别']):
                emoji = random.choice(EMOJIS['positive'])
            else:
                emoji = random.choice(EMOJIS['casual'])
            
            sentence = sentence + ' ' + emoji
        
        result.append(sentence + punct)
    
    return ''.join(result)

def transform_xiaohongshu(text):
    """小红书风格转换"""
    # 移除正式结构
    text = remove_formal_structure(text)
    
    # 替换正式用词
    for formal, casual in FORMAL_TO_CASUAL.items():
        text = text.replace(formal, casual)
    
    # 添加种草用语
    grass_phrases = ['真的绝了', '爱了爱了', '强烈推荐', '必须安利', 'yyds']
    sentences = text.split('。')
    if len(sentences) > 1:
        sentences[0] = random.choice(['姐妹们！', '分享一下～']) + sentences[0]
    
    text = '。'.join(sentences)
    
    # 添加大量emoji
    text = add_emojis(text, density='high')
    
    # 添加话题标签
    if '##' not in text:
        tags = '\n\n#好物分享 #种草 #实用推荐'
        text += tags
    
    # 分段（短段落）
    text = shorten_paragraphs(text, max_length=100)
    
    return text

def transform_zhihu(text):
    """知乎风格转换"""
    # 移除过度正式的结构
    text = remove_formal_structure(text)
    
    # 添加个人观点标记
    opinion_markers = ['从我的经验来看', '个人认为', '依我看', '说实在的']
    sentences = text.split('。')
    if len(sentences) > 2:
        # 在第一段后添加个人观点
        sentences[1] = random.choice(opinion_markers) + '，' + sentences[1]
    
    text = '。'.join(sentences)
    
    # 添加实例引导
    text = re.sub(r'例如[，,]', '举个例子，', text)
    
    # 添加数据/经验支撑
    if '数据' not in text and '实测' not in text:
        data_phrases = ['从实际使用来看', '根据我的观察', '实测发现']
        if random.random() < 0.3:
            text = random.choice(data_phrases) + '，' + text
    
    return text

def transform_wechat(text):
    """公众号风格转换"""
    # 故事化开头
    openings = [
        '你有没有想过这样一个问题：',
        '最近发生了一件有意思的事。',
        '很多人都经历过这样的困境：',
        '说起来，这事儿挺有意思的。'
    ]
    
    # 如果开头太直接，添加故事化引入
    if not any(text.startswith(op[:5]) for op in openings):
        text = random.choice(openings) + '\n\n' + text
    
    # 添加提问和互动
    sentences = text.split('。')
    if len(sentences) > 3:
        # 在中间添加反问
        mid = len(sentences) // 2
        questions = ['你可能会问', '这是为什么呢', '答案可能会让你意外']
        sentences[mid] = random.choice(questions) + '？' + sentences[mid]
    
    text = '。'.join(sentences)
    
    return text

def transform_academic(text):
    """学术风格转换"""
    # 移除口语化表达
    casual_words = {
        '很': '较为',
        '非常': '显著',
        '特别': '尤其',
        '挺': '相对',
        '蛮': '较为',
    }
    
    for casual, formal in casual_words.items():
        text = text.replace(casual, formal)
    
    # 移除emoji
    text = re.sub(r'[😀-🙏🌀-🗿🚀-🛿✀-➿]', '', text)
    
    # 确保逻辑连接词的准确性
    text = text.replace('所以，', '因此，')
    text = text.replace('但是，', '然而，')
    
    # 移除过度情感化表达
    emotional_phrases = ['真的', '确实', '说实话', '没想到']
    for phrase in emotional_phrases:
        text = text.replace(phrase + '，', '')
        text = text.replace(phrase, '')
    
    return text

def transform_literary(text):
    """文艺风格转换"""
    # 添加意象和比喻
    metaphors = [
        ('开始', '如同晨曦初现'),
        ('结束', '宛如落日余晖'),
        ('变化', '恰似流水无痕'),
        ('时间', '岁月如梭'),
    ]
    
    for literal, metaphor in metaphors:
        if literal in text and random.random() < 0.2:
            text = text.replace(literal, metaphor, 1)
    
    # 添加描写性短语
    text = re.sub(r'在([^，。]{2,6})[中里]', r'在\1的光影里', text, count=1)
    
    return text

def transform_casual(text):
    """口语化风格转换"""
    # 移除正式结构
    text = remove_formal_structure(text)
    
    # 替换为口语化表达
    for formal, casual in FORMAL_TO_CASUAL.items():
        text = text.replace(formal, casual)
    
    # 添加口语化连接词
    casual_connectors = ['说实话', '确实', '其实', '不过', '讲真']
    sentences = text.split('。')
    if len(sentences) > 1:
        sentences[0] = random.choice(['你看', '说起来']) + '，' + sentences[0]
    
    text = '。'.join(sentences)
    
    # 添加语气词
    text = re.sub(r'([。！？])', lambda m: random.choice(['', '吧', '呢', '啊']) + m.group(1) if random.random() < 0.2 else m.group(1), text)
    
    # 添加少量emoji
    text = add_emojis(text, density='low')
    
    return text

def shorten_paragraphs(text, max_length=150):
    """缩短段落长度"""
    paragraphs = text.split('\n\n')
    result = []
    
    for para in paragraphs:
        if len(para) > max_length:
            sentences = re.split(r'([。！？])', para)
            chunks = []
            current = ''
            
            for i in range(0, len(sentences) - 1, 2):
                sent = sentences[i] + (sentences[i + 1] if i + 1 < len(sentences) else '')
                if len(current) + len(sent) > max_length and current:
                    chunks.append(current)
                    current = sent
                else:
                    current += sent
            
            if current:
                chunks.append(current)
            
            result.append('\n\n'.join(chunks))
        else:
            result.append(para)
    
    return '\n\n'.join(result)

def apply_style(text, style_name):
    """应用指定风格转换"""
    if style_name not in STYLES:
        print(f'错误: 不支持的风格 "{style_name}"', file=sys.stderr)
        print(f'支持的风格: {", ".join(STYLES.keys())}', file=sys.stderr)
        sys.exit(1)
    
    # 根据风格应用不同的转换
    if style_name == 'xiaohongshu':
        return transform_xiaohongshu(text)
    elif style_name == 'zhihu':
        return transform_zhihu(text)
    elif style_name == 'wechat':
        return transform_wechat(text)
    elif style_name == 'academic':
        return transform_academic(text)
    elif style_name == 'literary':
        return transform_literary(text)
    elif style_name == 'casual':
        return transform_casual(text)
    
    return text

def list_styles():
    """列出所有可用风格"""
    print('可用的文本风格：\n')
    for style_id, config in STYLES.items():
        print(f'  {style_id:15s} - {config["name"]:12s} ({config["description"]})')
    print('\n使用方法: python style_cn.py input.txt --style <风格名>')

def main():
    # 解析参数
    if len(sys.argv) < 2 or '--help' in sys.argv or '-h' in sys.argv:
        print('用法: python style_cn.py <input.txt> --style <风格> [-o output.txt]')
        print('\n示例: python style_cn.py essay.txt --style zhihu -o essay_zhihu.txt')
        print()
        list_styles()
        sys.exit(0)
    
    if sys.argv[1] == '--list':
        list_styles()
        sys.exit(0)
    
    # 读取参数
    input_file = None
    output_file = None
    style = None
    
    i = 1
    while i < len(sys.argv):
        arg = sys.argv[i]
        if arg == '--style' and i + 1 < len(sys.argv):
            style = sys.argv[i + 1]
            i += 2
        elif arg == '-o' and i + 1 < len(sys.argv):
            output_file = sys.argv[i + 1]
            i += 2
        elif not arg.startswith('-'):
            input_file = arg
            i += 1
        else:
            i += 1
    
    # 检查必要参数
    if not style:
        print('错误: 必须指定 --style 参数', file=sys.stderr)
        list_styles()
        sys.exit(1)
    
    # 读取输入
    if input_file:
        try:
            with open(input_file, 'r', encoding='utf-8') as f:
                text = f.read()
        except FileNotFoundError:
            print(f'错误: 文件未找到 {input_file}', file=sys.stderr)
            sys.exit(1)
    else:
        text = sys.stdin.read()
    
    # 应用风格转换
    result = apply_style(text, style)
    
    # 输出
    if output_file:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(result)
        print(f'✓ 已保存到 {output_file} (风格: {STYLES[style]["name"]})')
    else:
        print(result)

if __name__ == '__main__':
    main()
```

