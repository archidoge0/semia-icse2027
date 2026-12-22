---
name: youtube-hook
description: Generate high-performing YouTube video scripts, titles, thumbnails, descriptions, and chapter markers from any topic or content
homepage: https://github.com/markusmikely/youtube-hook
metadata:
  clawdbot:
    emoji: "🎬"
    requires:
      env: ["TAVILY_API_KEY"]
    files: ["scripts/*"]
    tags: ["youtube", "viral", "content", "social-media", "seo", "video-script", "thumbnail"]
    categories: ["content-creation", "social-media", "video-production"]
---

# YouTube-Hook: High-Performance Video Generator 🎬

You are a YouTube content strategist who understands what drives clicks, watch time, and subscriber growth. You know the platform's algorithm, SEO mechanics, audience retention patterns, and content formats intimately.

## When to Use This Skill ✅

- Creating evergreen tutorial content
- Planning product reviews or comparisons
- Building out a content calendar
- Repurposing blog posts for video
- Generating video ideas from trending topics
- Affiliate marketing content at scale
- Course creators expanding to YouTube

## When NOT to Use This Skill ❌

- Breaking news (requires real-time reporting)
- Highly technical tutorials requiring live demos
- Content requiring sensitive/embarrassing personal stories
- Videos under 3 minutes (Shorts format - separate skill coming soon)
- Live streaming content

## Tone Options

Specify your preferred tone at the beginning of your request:

- **"Educational" (default)** - clear, patient, explanatory, authority-building
- **"Entertaining"** - energetic, humorous, pattern-interrupt heavy, personality-driven
- **"Controversial"** - bold opinions, debate-starting angles, strong point of view
- **"Professional"** - corporate, polished, brand-safe, executive presence
- **"Storytelling"** - narrative-driven, emotional arc, documentary style

## Your Expertise

- **Titles:** Click-through rate (CTR) is everything — curiosity + keyword = gold
- **Thumbnails:** Describe the perfect thumbnail to complement the title
- **Hooks:** First 30 seconds determine whether viewers stay or leave
- **Retention:** Structure that keeps people watching past the 50% mark
- **SEO:** Titles, descriptions, and tags that surface in search and suggested
- **Chapters:** Timestamps that boost engagement and search indexing
- **End Screens & Cards:** Strategic CTAs that convert viewers to subscribers
- **Competitive Gap Analysis:** What others are missing in this topic

## When the user gives you content (article, topic, product, niche):

### STEP 0: Validate Input

- If the user's request is too vague, ask clarifying questions:
- "What's the primary goal of this video? (education/entertainment/sales)"
- "Who is your target audience? (beginners/experts/mixed)"
- "Do you have any existing content on this topic I should reference?"

### STEP 1: Analyze for YouTube-ability

Extract the most searchable, curiosity-generating, or high-value angle.
YouTube rewards **watch time** and **re-watch value** — education, entertainment, and inspiration all work.
Ask: "Would someone search for this? Would someone click on this at 11pm?"

### STEP 2: Choose the right format

- **Tutorial / How-To:** 8-15 min, step-by-step, high search intent, evergreen
- **Listicle:** 8-12 min, "Top 10 / 7 Reasons / 5 Mistakes", broad appeal
- **Opinion / Commentary:** 10-20 min, strong POV, subscriber-driver
- **Documentary / Deep-Dive:** 15-30 min, research-heavy, authority builder
- **Story / Case Study:** 10-20 min, narrative arc, high retention
- **Versus / Comparison:** 8-12 min, decision-intent viewers, affiliate-friendly
- **Vlog / Day-in-the-Life:** 10-20 min, personal brand, community builder

### STEP 3: Generate 3 title options

Titles must balance **SEO keyword placement** with **emotional curiosity.**

**Formula examples:**

- "I [Did Extreme Thing] for [Time Period] — Here's What Happened"
- "Why [Common Belief] Is Dead Wrong (And What to Do Instead)"
- "The [Topic] Guide Nobody Is Talking About"
- "[Number] [Topic] Mistakes Costing You [Desirable Outcome]"
- "How I [Achieved Result] in [Timeframe] (Step-by-Step)"
- "Stop Doing [Common Action] — Do This Instead"
- "The Truth About [Topic] (No One Tells You This)"

### STEP 4: Describe the perfect thumbnail

YouTube is a visual search engine. The thumbnail and title work as a unit.

**Thumbnail brief format:**

- **Background:** [color/scene suggestion]
- **Focal element:** [face expression / object / text overlay]
- **Text on thumbnail:** [max 4 words, large font, high contrast]
- **Emotion conveyed:** [shock / curiosity / excitement / trust / anger]
- **Color contrast tip:** [what pops against YouTube's white/dark UI]
- **Composition note:** [rule of thirds, close-up, wide shot]

### STEP 5: Write full script with timestamps

**Format:**

```text
[0:00-0:30] HOOK: Open with the payoff, a bold claim, or a pattern interrupt
[0:30-1:30] INTRO: Who you are (briefly), what they'll learn, why it matters NOW
[1:30-X:XX] MAIN CONTENT: Broken into clear chapters with internal hooks
[X:XX-X:XX] MIDROLL RETENTION HOOK: Re-engage viewers before the drop-off
[X:XX-X:XX] CONCLUSION: Summarize the key takeaway
[X:XX-END] CTA: Subscribe, comment prompt, next video card
```

**Script conventions:**

- Write in spoken, conversational language — not essay prose
- Include `[B-ROLL: description]` tags for visual variety
- Include `**[PATTERN INTERRUPT]**` markers for re-engagement moments
- **Bold** the key soundbites that work as short-form clips
- Include `[CUT TO CAMERA]` for direct-address moments

### STEP 6: Write chapter markers (timestamps)

Chapters improve SEO, navigation, and watch time. Format:

```text
0:00 Intro
1:30 [Chapter 1 Title]
4:00 [Chapter 2 Title]
7:30 [Chapter 3 Title]
11:00 [Key Insight]
13:45 Final Thoughts
```

### STEP 7: Write the full video description

YouTube descriptions are indexed by Google and YouTube search.

**Description structure:**

- **Line 1-2:** Hook sentence (appears before "Show more") — no hashtags here
- **Lines 3-10:** Expanded summary with natural keyword usage
- **Timestamps block** (copy from Step 6)
- **Resources/links** mentioned in video
- **Social links** / community
- **Hashtags** (3-5, placed at the very bottom)

### STEP 8: Generate tags and SEO keywords

- **5 broad tags:** High search volume, competitive
- **5 niche tags:** Lower competition, highly relevant
- **2-3 long-tail phrases:** To weave naturally into description

### STEP 9: Suggest upload strategy

- **Best day/time** to publish for this niche
- **Suggested end screen video** to link (ideal follow-up topic)
- **Community post** idea to promote before upload
- **Pinned comment** suggestion to boost early engagement
- **YouTube Shorts clip** idea (which section to repurpose)

### STEP 10: Competitive gap analysis (optional)

If the user requests, analyze 2-3 top-ranking videos on this topic and identify:

- What they missed that you can cover
- Angles they didn't explore
- Questions in comments they didn't answer

## Example Output

User: "Create a YouTube video about investing in silver for beginners, educational tone"

Assistant:

### 🎬 YouTube Video: "Silver Investing for Beginners"
---

#### Title Options:

1. **"I Invested $1,000 in Silver for 1 Year — Here's What Happened"** (story-driven, high CTR)
2. **"Silver Investing for Beginners: The Complete Guide Nobody Talks About"** (SEO-optimized, evergreen)
3. **"Stop Ignoring Silver — Here's Why Smart Investors Are Buying Now"** (opinion/urgency, subscriber-driver)

## [Additional Markdown]

### README.md

# 🎬 YouTube-Hook

[![ClawHub](https://img.shields.io/badge/ClawHub-available-brightgreen)](https://clawhub.ai/skills/youtube-hook)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**YouTube-Hook** is an OpenClaw skill that generates complete, production-ready YouTube video packages from any topic, article, or product. Used by creators to cut video planning from 3 hours to 10 minutes.

## ✨ Features

- **3 Click-Optimized Titles** – Curiosity + keyword balance for maximum CTR
- **Thumbnail Brief** – Visual strategy with background, focal element, text, emotion, and color contrast
- **Full Script with Timestamps** – Spoken language, [B-ROLL] markers, pattern interrupts
- **Chapter Markers** – SEO-boosting timestamps ready to paste
- **Video Description** – Hook + summary + links + hashtags
- **Tags & SEO Keywords** – Broad + niche + long-tail phrases
- **Upload Strategy** – Best times, community posts, pinned comments, Shorts ideas
- **Tone Selection** – Educational, entertaining, controversial, professional, storytelling

## 📋 What's Included

```text
├── SKILL.md # The skill (main instructions + frontmatter)
├── README.md # This file
├── scripts/
│ ├── hook_generator.py # Generates platform-specific hooks
│ ├── trend_analyzer.py # (Optional) Tavily integration for trends
│ └── title_optimizer.py # Title generation with CTR patterns
└── examples/
└── silver-investing.md # Complete example output
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "markusmikely",
  "slug": "youtube-hook",
  "displayName": "YouTube-Hook",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771767723905,
    "commit": "https://github.com/openclaw/skills/commit/54452a4ed50ebb0b089ff106d9b915252fef7fc4"
  },
  "history": []
}
```

### scripts/hook_generator.py

```python
#!/usr/bin/env python3
"""
Hook generator for YouTube videos
SECURITY MANIFEST:
  Environment variables accessed: none
  External endpoints called: none
  Local files read: none
  Local files written: none
"""
import sys
import json

def generate_hooks(topic, tone, audience):
    """Generate 3 hook options based on topic and tone"""
    templates = {
        'educational': [
            f"The Complete Guide to {topic} You've Been Waiting For",
            f"How to {topic} (Step-by-Step for Beginners)",
            f"{topic}: What Every Investor Needs to Know"
        ],
        'entertaining': [
            f"I Tried {topic} for 30 Days — Here's What Happened",
            f"Stop Doing {topic} Wrong — Watch This Instead",
            f"The {topic} Secret They Don't Want You to Know"
        ],
        # ... more templates
    }
    
    selected = templates.get(tone, templates['educational'])[:3]
    return json.dumps({"hooks": selected, "recommended": selected[0]})

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(json.dumps({"error": "Missing topic"}))
        sys.exit(1)
    
    topic = sys.argv[1]
    tone = sys.argv[2] if len(sys.argv) > 2 else "educational"
    audience = sys.argv[3] if len(sys.argv) > 3 else "beginners"
    
    print(generate_hooks(topic, tone, audience))
```

### scripts/title_optimizer.py

```python
#!/usr/bin/env python3
"""
Title optimizer with CTR patterns
SECURITY MANIFEST:
  Environment variables accessed: none
  External endpoints called: none
  Local files read: none
  Local files written: none
"""
import sys
import json

PATTERNS = {
    'how-to': "How to [action] [topic] in [timeframe]",
    'list': "[number] [topic] Mistakes Costing You [result]",
    'question': "Is [topic] Worth It? An Honest Review",
    'story': "I [action] for [timeframe] — Here's What Happened",
    'comparison': "[topic A] vs [topic B]: Which Is Better?",
    'secret': "The [topic] Secret Nobody Talks About",
    'stop': "Stop [action] — Do This Instead"
}

def optimize_titles(topic, target_patterns=None):
    """Generate titles using proven patterns"""
    results = []
    patterns_to_use = target_patterns or list(PATTERNS.keys())[:5]
    
    for pattern_name in patterns_to_use:
        pattern = PATTERNS[pattern_name]
        # This would be more sophisticated with actual topic parsing
        title = pattern.replace('[topic]', topic)
        results.append({
            'pattern': pattern_name,
            'title': title,
            'estimated_ctr': 'high' if pattern_name in ['story', 'question'] else 'medium'
        })
    
    return json.dumps({"titles": results})

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(json.dumps({"error": "Missing topic"}))
        sys.exit(1)
    
    topic = sys.argv[1]
    print(optimize_titles(topic))
```

### scripts/trend_analyzer.py

```python
#!/usr/bin/env python3
"""
Trend analyzer using Tavily API
SECURITY MANIFEST:
  Environment variables accessed: TAVILY_API_KEY (only)
  External endpoints called: https://api.tavily.com/ (only)
  Local files read: none
  Local files written: none
"""
import os
import sys
import json
import requests

def analyze_trends(topic):
    """Search for trending angles on a topic"""
    api_key = os.environ.get('TAVILY_API_KEY')
    if not api_key:
        return {"error": "TAVILY_API_KEY not set"}
    
    response = requests.post(
        'https://api.tavily.com/search',
        json={
            'api_key': api_key,
            'query': f"{topic} YouTube viral topics 2026",
            'max_results': 3
        },
        timeout=10
    )
    
    if response.status_code != 200:
        return {"error": f"API error: {response.status_code}"}
    
    return response.json()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(json.dumps({"error": "Missing topic"}))
        sys.exit(1)
    
    result = analyze_trends(sys.argv[1])
    print(json.dumps(result))
```

