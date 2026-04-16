---
name: content-recycler
description: Transform and repurpose content across multiple platforms including Twitter, LinkedIn, Facebook, Instagram, TikTok, and email. Use when adapting long-form content for social media, creating platform-specific variations, building content calendars, or maintaining consistent messaging across channels.
---

# Content Recycler

## Overview

Transform existing content into optimized variations for multiple platforms while maintaining brand voice and message consistency. Turn one blog post into a week's worth of social media content, newsletter copy, and cross-platform engagement.

## Core Capabilities

### 1. Long-Form to Micro-Content

**Transform blog posts into:**
- Twitter/X threads (280 char limits per tweet)
- LinkedIn posts (professional tone, character optimized)
- Facebook posts (conversational, community-focused)
- Instagram captions (emoji-rich, hashtag-optimized)
- TikTok/YouTube Shorts scripts (60-90 second scripts)
- Email newsletter summaries

**Example Request:**
"Take this 2000-word blog post about '10 Productivity Hacks' and create: (1) A Twitter thread, (2) LinkedIn post, (3) Facebook post, (4) Instagram caption, (5) TikTok script, and (6) Email teaser."

### 2. Platform-Specific Adaptation

**Optimize for each platform's unique characteristics:**

**Twitter/X:**
- Character limit: 280 per tweet
- Thread structure for longer content
- Hashtags: 1-3 per tweet
- Tone: Conversational, snappy, value-focused

**LinkedIn:**
- Character limit: 3,000
- Professional but conversational tone
- Data and statistics perform well
- Use line breaks and emojis strategically

**Facebook:**
- Character limit: 63,206
- Conversational, community-oriented
- Ask questions to drive engagement
- Include images/videos

**Instagram:**
- Character limit: 2,200
- Emoji-heavy
- Hashtags: 5-30 (optimal: 11)
- Aesthetic formatting, line breaks

**TikTok/Reels:**
- Scripts: 60-90 seconds (150-250 words)
- Hook in first 3 seconds
- Clear CTA
- Trending sounds/music suggestions

### 3. Content Calendar Generation

**From single content to multi-day schedule:**

Take one comprehensive piece (blog, video, guide) and generate a content calendar with:
- Day 1: Teaser (Twitter, Instagram Story)
- Day 2: Main content release (LinkedIn, Facebook)
- Day 3: Follow-up thread (Twitter/X)
- Day 4: Behind-the-scenes (Instagram, TikTok)
- Day 5: Q&A or poll (Facebook, Instagram)
- Day 6: Summary/stats (LinkedIn)
- Day 7: Call-to-action/next steps (Email newsletter)

**Example Request:**
"Create a 7-day content calendar from this blog post about 'Remote Work Tips' with daily posts for Twitter, LinkedIn, Instagram, and Facebook."

### 4. SEO & Hashtag Optimization

**Generate platform-appropriate tags:**

- **LinkedIn:** Tags in content, professional industry tags
- **Instagram:** 5-30 hashtags (mix of high, medium, low volume)
- **Twitter:** 1-3 hashtags per tweet
- **Facebook:** Minimal hashtags, more conversational tags
- **TikTok:** Trending sounds, challenge tags

**Example Request:**
"Generate optimized hashtags for Instagram and LinkedIn for this content about 'AI in Marketing'."

## Quick Start

### Transform Blog to All Platforms

```python
# Use scripts/recycle_content.py
python3 scripts/recycle_content.py \
  --input blog_post.md \
  --output-dir ./output \
  --platforms twitter,linkedin,facebook,instagram,tiktok,email \
  --format all
```

### Create Twitter Thread

```python
# Use scripts/to_twitter_thread.py
python3 scripts/to_twitter_thread.py \
  --input article.md \
  --max-tweets 10 \
  --hashtags 2 \
  --tone conversational
```

### Generate Content Calendar

```python
# Use scripts/generate_calendar.py
python3 scripts/generate_calendar.py \
  --input content.md \
  --days 7 \
  --platforms twitter,linkedin,facebook,instagram \
  --output calendar.md
```

## Scripts

### `recycle_content.py`
Transform content across multiple platforms.

**Parameters:**
- `--input`: Input file path (required)
- `--output-dir`: Output directory (default: ./output)
- `--platforms`: Comma-separated platforms (twitter,linkedin,facebook,instagram,tiktok,email)
- `--format`: Output format (all,threads,posts,captions,scripts)
- `--tone`: Tone preference (professional,conversational,playful)
- `--include-hashtags`: Include hashtag suggestions (true/false)
- `--cta`: Call-to-action to include

**Example:**
```bash
python3 scripts/recycle_content.py \
  --input blog_post.md \
  --output-dir ./output \
  --platforms twitter,linkedin,instagram \
  --tone professional \
  --include-hashtags \
  --cta "Read the full article at link in bio"
```

### `to_twitter_thread.py`
Convert long-form content to Twitter/X thread.

**Parameters:**
- `--input`: Input file path
- `--max-tweets`: Maximum number of tweets (default: 10)
- `--hashtags`: Number of hashtags per tweet (default: 2)
- `--tone`: Tone preference (default: conversational)
- `--include-cta`: Include CTA in final tweet

**Example:**
```bash
python3 scripts/to_twitter_thread.py \
  --input article.md \
  --max-tweets 8 \
  --hashtags 3 \
  --tone conversational \
  --include-cta
```

### `to_linkedin_post.py`
Create LinkedIn-optimized post from content.

**Parameters:**
- `--input`: Input file path
- `--max-length`: Max character length (default: 3000)
- `--tone`: Tone (professional,conversational,inspirational)
- `--include-stats`: Include statistics/data points
- `--formatting`: Use bolding, line breaks (true/false)

**Example:**
```bash
python3 scripts/to_linkedin_post.py \
  --input article.md \
  --tone professional \
  --include-stats \
  --formatting
```

### `generate_calendar.py`
Generate multi-day content calendar from source content.

**Parameters:**
- `--input`: Input file path
- `--days`: Number of days (default: 7)
- `--platforms`: Comma-separated platforms
- `--output`: Output file
- `--theme`: Daily themes (teaser,release,followup,behind_scenes,qa,summary,cta)

**Example:**
```bash
python3 scripts/generate_calendar.py \
  --input content.md \
  --days 7 \
  --platforms twitter,linkedin,facebook,instagram \
  --output calendar.md
```

### `optimize_hashtags.py`
Generate platform-optimized hashtags.

**Parameters:**
- `--input`: Input content or topic
- `--platforms`: Target platforms (instagram,linkedin,twitter,facebook,tiktok)
- `--count`: Number of hashtags per platform
- `--niche`: Industry/niche (tech,marketing,finance,health,etc.)

**Example:**
```bash
python3 scripts/optimize_hashtags.py \
  --input "AI in marketing automation" \
  --platforms instagram,linkedin,twitter \
  --count 15 \
  --niche marketing
```

## Content Adaptation Guidelines

### Twitter/X Best Practices

1. **Hook immediately** - First tweet is most important
2. **Number your threads** - 1/10, 2/10, etc.
3. **End with CTA** - Follow, like, share, link
4. **Use line breaks** - Every 2-3 sentences
5. **Add relevant images** - Between tweets

**Example Thread Structure:**
```
Tweet 1: Hook + what you'll learn + (1/X)
Tweet 2-8: Main points (one key insight per tweet)
Tweet 9: Bonus tip/counterintuitive point
Tweet 10: Summary + CTA + hashtags
```

### LinkedIn Best Practices

1. **First line matters** - 3-line hook with white space
2. **Use line breaks** - Every 1-2 sentences
3. **Add emojis strategically** - 1-2 per paragraph
4. **Include data/statistics** - Numbers perform well
5. **End with question** - Drive comments
6. **Tag relevant people** - 3-5 max

**Format Template:**
```
[Hook - 3 lines]

[White space]

[Key insight with data point]

[Personal story/example]

[Another key insight]

[Call to action or question]

#hashtags
```

### Instagram Best Practices

1. **Hook in first line** - Stop the scroll
2. **Use line breaks** - Every 1-2 sentences
3. **Emojis frequently** - But not spammy
4. **Hashtag strategy**:
   - 5-10: High volume
   - 5-10: Medium volume
   - 5-10: Niche/low volume
5. **End with CTA** - Link in bio, save, share

**Caption Template:**
```
[Hook - 2-3 lines with emojis]

[White space]

[Value/content]

[Another paragraph]

[CTA]

[Hashtags block]
```

### Facebook Best Practices

1. **Ask questions** - Drive engagement
2. **Use "You" language** - Personal connection
3. **Include media** - Image or video
4. **Keep it conversational** - Not too promotional
5. **Reply to comments** - Boost algorithm

### TikTok Scripts

1. **Hook in 3 seconds** - Value proposition
2. **Keep it short** - 60-90 seconds
3. **Use trends** - Music, sounds, formats
4. **Clear CTA** - Follow, link in bio
5. **Text overlay** - Key points on screen

**Script Structure:**
```
0-3s: Hook
3-45s: Main content (3-5 points)
45-55s: Call to action
55-60s: Outro
```

## Tone Guidelines

### Professional
- LinkedIn, email newsletters
- Data-driven, authoritative
- "We see...", "Research shows..."
- Avoid: Slang, excessive emojis

### Conversational
- Twitter, Facebook
- Personal stories, "I've found..."
- Emojis: 1-2 per post
- Casual but value-focused

### Playful
- Instagram, TikTok
- Trending language, emojis
- "Here's a secret...", "Guess what?"
- Memes, humor when appropriate

## Automation Integration

### Weekly Content Recycling Pipeline

```bash
# Weekly cron job - Sunday at 9 AM
0 9 * * 0 /path/to/content-recycler/scripts/recycle_content.py \
  --input ~/blog/posts/$(date +\%Y\%m\%d).md \
  --output-dir ~/content/calendar/$(date +\%Y\%m\%d) \
  --platforms all \
  --include-hashtags \
  --cta "Read more at blog.example.com"
```

### Auto-Publish to Social Media

Integrate with social media scheduling tools:
- Buffer
- Hootsuite
- Later
- SocialPilot

Output from content-recycler can be piped directly to their APIs or uploaded via CSV.

## Best Practices

### 1. Maintain Consistent Brand Voice

- Define brand voice guidelines in brand guide
- Adapt tone, don't change message
- Keep key phrases, mission statements consistent

### 2. Platform-First Thinking

Don't just copy-paste. Adapt to:
- Character limits
- Audience expectations
- Format conventions
- Engagement patterns

### 3. Test and Iterate

- Track engagement metrics
- A/B test different variations
- Learn what works on each platform
- Refine templates based on performance

### 4. Timing Matters

- **Twitter:** High engagement during work hours
- **LinkedIn:** Best Tue-Thu, 8-10 AM
- **Instagram:** 7-9 PM, 12-3 PM on weekends
- **Facebook:** 1-4 PM on weekdays
- **TikTok:** 7-11 PM, weekends

### 5. Visual Content

- Twitter: 1 image per 3 tweets
- Instagram: Every post needs image/video
- LinkedIn: Document carousels perform well
- Facebook: Image or video required
- TikTok: Video only

---

**Work smarter, not harder. One piece, ten platforms.**

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "michael-laffin",
  "slug": "content-recycler",
  "displayName": "Content Recycler",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770214410625,
    "commit": "https://github.com/clawdbot/skills/commit/d0e046b761f81ab63c60219a6011551165280b24"
  },
  "history": []
}
```

### scripts/__init__.py

```python
# Content Recycler Scripts
```

### scripts/generate_calendar.py

```python
#!/usr/bin/env python3
"""
Content Recycler - Generate multi-day content calendar.
"""

import argparse
import sys
from datetime import datetime, timedelta

from recycle_content import read_input, create_twitter_thread, create_linkedin_post, create_facebook_post


def generate_day_schedule(content: str, day: int, themes: list) -> dict:
    """Generate content for a single day."""
    theme = themes[day % len(themes)]
    schedule = {"day": day + 1, "theme": theme, "platforms": {}}

    if theme == "teaser":
        schedule["platforms"]["twitter"] = f"🚀 Big news coming tomorrow! Stay tuned..."
        schedule["platforms"]["instagram"] = "✨ Something exciting drops tomorrow! 📱"
        schedule["platforms"]["story"] = "Countdown: 24 hours..."

    elif theme == "release":
        lines = content.strip().split("\n\n")
        hook = lines[0] if lines else "New content live!"
        schedule["platforms"]["twitter"] = f"{hook} 🧵\n\n👇 Thread below"
        schedule["platforms"]["linkedin"] = create_linkedin_post(content)
        schedule["platforms"]["facebook"] = f"{hook}\n\nCheck it out and let me know what you think!"

    elif theme == "followup":
        schedule["platforms"]["twitter"] = "📌 Key takeaway from yesterday's post:\n\n[Main point]\n\nWhat do you think?"
        schedule["platforms"]["instagram"] = "💡 Quick tip from yesterday!\n\n[Tip]\n\n💾 Save this!"
        schedule["platforms"]["linkedin"] = "Following up on yesterday's topic with a bonus insight..."

    elif theme == "behind_scenes":
        schedule["platforms"]["instagram"] = "🎬 Behind the scenes of creating the content!\n\n BTS"
        schedule["platforms"]["tiktok"] = "Watch me create [content] from scratch! 📹"
        schedule["platforms"]["twitter"] = "Fun fact: It took me X hours to research and write this!"

    elif theme == "qa":
        schedule["platforms"]["twitter"] = "🤔 Q&A time! Ask me anything about [topic] below!"
        schedule["platforms"]["instagram"] = "Got questions? Drop them in the comments! 👇"
        schedule["platforms"]["facebook"] = "I'm answering your questions about [topic] today! Ask away!"

    elif theme == "summary":
        schedule["platforms"]["twitter"] = "📊 This week's stats:\n\n• [Stat 1]\n• [Stat 2]\n• [Stat 3]\n\n#thread"
        schedule["platforms"]["linkedin"] = "📈 Weekly insights summary:\n\n[Key takeaways from the week]"
        schedule["platforms"]["instagram"] = "📈 This week's highlights!\n\n[Top 3 moments]"

    elif theme == "cta":
        schedule["platforms"]["twitter"] = "🎯 What should I cover next week? Vote below!"
        schedule["platforms"]["instagram"] = "🎯 What content do you want more of? Comment below!"
        schedule["platforms"]["email"] = "Thanks for following along! Here's a special bonus just for you..."

    return schedule


def generate_content_calendar(content: str, days: int, platforms: list) -> str:
    """Generate full content calendar."""
    themes = ["teaser", "release", "followup", "behind_scenes", "qa", "summary", "cta"]
    calendar = []
    start_date = datetime.now() + timedelta(days=1)

    calendar.append("# Content Calendar\n")
    calendar.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    calendar.append(f"Duration: {days} days starting {start_date.strftime('%Y-%m-%d')}\n")
    calendar.append("---\n\n")

    for day in range(days):
        date = start_date + timedelta(days=day)
        schedule = generate_day_schedule(content, day, themes)

        calendar.append(f"## Day {schedule['day']} - {date.strftime('%A, %B %d, %Y')}\n")
        calendar.append(f"**Theme:** {schedule['theme'].title().replace('_', ' ')}\n\n")

        for platform in platforms:
            if platform in schedule["platforms"]:
                calendar.append(f"### {platform.title()}\n")
                content_text = schedule["platforms"][platform]
                calendar.append(f"```\n{content_text}\n```\n\n")

        calendar.append("---\n\n")

    return "".join(calendar)


def main():
    parser = argparse.ArgumentParser(description="Generate multi-day content calendar")
    parser.add_argument("--input", required=True, help="Input file path")
    parser.add_argument("--days", type=int, default=7, help="Number of days")
    parser.add_argument("--platforms", default="twitter,linkedin,facebook,instagram,tiktok,email", help="Comma-separated platforms")
    parser.add_argument("--output", default="calendar.md", help="Output file")

    args = parser.parse_args()

    # Read input
    try:
        content = read_input(args.input)
    except FileNotFoundError:
        print(f"Error: Input file not found: {args.input}")
        sys.exit(1)

    # Parse platforms
    platforms = [p.strip() for p in args.platforms.split(",")]

    # Generate calendar
    calendar = generate_content_calendar(content, args.days, platforms)

    # Write output
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(calendar)

    print(f"✅ Content calendar generated: {args.output}")
    print(f"   {args.days} days, {len(platforms)} platforms")


if __name__ == "__main__":
    main()
```

### scripts/optimize_hashtags.py

```python
#!/usr/bin/env python3
"""
Content Recycler - Generate optimized hashtags for platforms.
"""

import argparse
import sys

HASHTAG_DATABASE = {
    "tech": {
        "high": ["#technology", "#innovation", "#digital", "#tech", "#future"],
        "medium": ["#techlife", "#digitaltransformation", "#innovationtech", "#techtrends"],
        "niche": ["#techstrategy", "#digitalmarketing", "#techtips", "#techsolutions"],
    },
    "marketing": {
        "high": ["#marketing", "#business", "#growth", "#entrepreneur", "#branding"],
        "medium": ["#digitalmarketing", "#marketingtips", "#brandstrategy", "#growthhacking"],
        "niche": ["#contentmarketing", "#marketingstrategy", "#brandbuilding", "#marketinghacks"],
    },
    "finance": {
        "high": ["#finance", "#money", "#investing", "#business", "#wealth"],
        "medium": ["#financialfreedom", "#investingtips", "#moneytips", "#personalfinance"],
        "niche": ["#financialplanning", "#investmentstrategy", "#wealthbuilding", "#financetips"],
    },
    "health": {
        "high": ["#health", "#wellness", "#fitness", "#selfcare", "#lifestyle"],
        "medium": ["#healthylifestyle", "#wellnessjourney", "#fitnesstips", "#selfimprovement"],
        "niche": ["#healthyliving", "#wellnessgoals", "#fitnessmotivation", "#selfcaretips"],
    },
    "default": {
        "high": ["#motivation", "#inspiration", "#success", "#lifestyle", "#growth"],
        "medium": ["#dailyinspiration", "#mindset", "#tips", "#advice", "#wisdom"],
        "niche": ["#lifelessons", "#growthmindset", "#inspire", "#successmindset"],
    }
}


def generate_hashtags(topic: str, platform: str, count: int, niche: str = None) -> list:
    """Generate platform-optimized hashtags."""
    # Determine niche
    if niche and niche in HASHTAG_DATABASE:
        hashtag_sets = HASHTAG_DATABASE[niche]
    else:
        hashtag_sets = HASHTAG_DATABASE["default"]

    # Platform-specific adjustments
    platform_configs = {
        "instagram": {"ratio": [0.3, 0.4, 0.3]},  # 30% high, 40% medium, 30% niche
        "linkedin": {"ratio": [0.5, 0.3, 0.2]},  # More professional tags
        "twitter": {"ratio": [0.6, 0.4, 0.0]},   # Only high and medium, fewer total
        "facebook": {"ratio": [0.4, 0.4, 0.2]},   # Moderate mix
        "tiktok": {"ratio": [0.2, 0.3, 0.5]},    # More niche/trending
    }

    config = platform_configs.get(platform, platform_configs["instagram"])
    ratio = config["ratio"]

    # Calculate counts per tier
    high_count = max(1, int(count * ratio[0]))
    medium_count = max(1, int(count * ratio[1]))
    niche_count = max(0, count - high_count - medium_count)

    # Select hashtags
    hashtags = []

    hashtags.extend(hashtag_sets["high"][:high_count])
    hashtags.extend(hashtag_sets["medium"][:medium_count])
    hashtags.extend(hashtag_sets["niche"][:niche_count])

    # Add topic-specific hashtags
    topic_tags = [f"#{word}" for word in topic.split()[:2]]
    hashtags.extend(topic_tags)

    # Remove duplicates and limit
    hashtags = list(dict.fromkeys(hashtags))  # Remove duplicates while preserving order
    hashtags = hashtags[:count]

    return hashtags


def main():
    parser = argparse.ArgumentParser(description="Generate optimized hashtags")
    parser.add_argument("--input", required=True, help="Input content or topic")
    parser.add_argument("--platforms", default="instagram,linkedin,twitter", help="Target platforms")
    parser.add_argument("--count", type=int, default=15, help="Number of hashtags per platform")
    parser.add_argument("--niche", choices=["tech", "marketing", "finance", "health"], help="Industry/niche")

    args = parser.parse_args()

    # Parse platforms
    platforms = [p.strip() for p in args.platforms.split(",")]

    # Generate hashtags for each platform
    print(f"# Hashtag Recommendations for: {args.input}\n")
    print(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    for platform in platforms:
        hashtags = generate_hashtags(args.input, platform, args.count, args.niche)

        print(f"## {platform.title()}")
        print(f"**Count:** {len(hashtags)} hashtags\n")
        print(" ".join(hashtags))
        print(f"\n---\n")


if __name__ == "__main__":
    from datetime import datetime
    main()
```

### scripts/recycle_content.py

```python
#!/usr/bin/env python3
"""
Content Recycler - Transform content across multiple platforms.
"""

import argparse
import json
import sys
import os
from datetime import datetime
from pathlib import Path

PLATFORMS = {
    "twitter": {"name": "Twitter/X", "char_limit": 280},
    "linkedin": {"name": "LinkedIn", "char_limit": 3000},
    "facebook": {"name": "Facebook", "char_limit": 63206},
    "instagram": {"name": "Instagram", "char_limit": 2200},
    "tiktok": {"name": "TikTok", "char_limit": 250},  # Words, not chars
    "email": {"name": "Email", "char_limit": None},
}


def read_input(file_path: str) -> str:
    """Read content from input file."""
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def create_twitter_thread(content: str, tone: str = "conversational", hashtags: int = 2, cta: str = "") -> list:
    """Create Twitter/X thread from content."""
    # Split content into sections
    lines = content.strip().split("\n\n")
    tweets = []

    # First tweet - hook
    first_para = lines[0][:200] if lines else ""
    tweets.append(f"{first_para} 🧵 (1/?)")

    # Middle tweets
    for i, section in enumerate(lines[1:6], 2):  # Max 6 middle tweets
        if len(section) > 240:
            section = section[:237] + "..."
        tweets.append(f"{section}\n\n({i}/?)")

    # Final tweet with CTA
    if cta:
        tweets.append(f"{cta}\n\n✅ Follow for more insights! #thread")

    # Update tweet numbers
    for i, tweet in enumerate(tweets, 1):
        tweets[i-1] = tweet.replace("(1/?)", f"({i}/{len(tweets)})").replace("(?/?)", f"({i}/{len(tweets)})")

    return tweets


def create_linkedin_post(content: str, tone: str = "professional", formatting: bool = True) -> str:
    """Create LinkedIn-optimized post."""
    lines = content.strip().split("\n\n")
    post_parts = []

    # Hook - first line emphasized
    if lines:
        hook = lines[0][:150] + "..."
        post_parts.append(f"🚀 {hook}\n")

    # Main content with formatting
    for section in lines[1:4]:
        section = section.replace("\n", " ")
        if len(section) > 600:
            section = section[:597] + "..."
        post_parts.append(f"{section}\n\n")

    # CTA
    post_parts.append("💡 What's your experience? Drop a comment below.\n\n#insights #growth")

    return "\n".join(post_parts)


def create_instagram_caption(content: str, hashtags_count: int = 11) -> str:
    """Create Instagram-optimized caption."""
    lines = content.strip().split("\n\n")

    # Hook
    caption = f"✨ {lines[0][:100]}...\n\n" if lines else ""

    # Main content
    for section in lines[1:3]:
        section = section.replace("\n", " ")
        caption += f"{section}\n\n"

    # CTA
    caption += "💬 Save this for later!\n\n"

    # Hashtags (mixed volume strategy)
    hashtags = [
        "#motivation", "#inspiration", "#growthmindset",  # High volume
        "#dailyinspiration", "#mindset", "#success",  # Medium
        "#growth", "#tips", "#advice", "#wisdom", "#lifelessons"  # Niche
    ][:hashtags_count]

    caption += " ".join(hashtags)

    return caption


def create_facebook_post(content: str, tone: str = "conversational") -> str:
    """Create Facebook post."""
    lines = content.strip().split("\n\n")
    post = ""

    # Hook with question
    if lines:
        post = f"💭 Have you ever thought about this?\n\n{lines[0]}\n\n"

    # Main content
    for section in lines[1:3]:
        section = section.replace("\n", " ")
        post += f"{section}\n\n"

    # Engagement question
    post += "👇 What's your take on this? Share in the comments!"

    return post


def create_tiktok_script(content: str, duration: int = 60) -> str:
    """Create TikTok script (60-90 seconds)."""
    lines = content.strip().split("\n\n")

    # Hook (3 seconds)
    hook = lines[0][:50] + "..." if lines else "You won't believe this..."
    script = f"[0-3s] {hook}\n\n"

    # Main content (45 seconds)
    main_points = []
    for section in lines[1:4]:
        point = section.replace("\n", " ")[:80]
        main_points.append(point)

    script += "[3-48s]\n"
    script += "\n".join(f"• {point}" for point in main_points)

    # CTA (12 seconds)
    script += f"\n\n[48-60s]\nFollow for more! Link in bio 🔗"

    return script


def create_email_teaser(content: str, cta: str = "Read the full article") -> str:
    """Create email newsletter teaser."""
    lines = content.strip().split("\n\n")

    subject = f"📧 {lines[0][:50]}..." if lines else "This week's insights"
    body = ""

    body += f"Hi there!\n\n"
    body += f"I just published something you might find interesting:\n\n"
    body += f"💡 {lines[0] if lines else ''}\n\n"

    for section in lines[1:3]:
        section = section.replace("\n", " ")
        body += f"{section}\n\n"

    body += f"{cta} below.\n\n"
    body += f"See you next week!\n"

    return subject, body


def write_output(platform: str, content: str or list, output_dir: str, input_file: str):
    """Write transformed content to output file."""
    os.makedirs(output_dir, exist_ok=True)

    base_name = Path(input_file).stem
    filename = f"{base_name}_{platform}.md"
    output_path = os.path.join(output_dir, filename)

    if isinstance(content, list):
        output = "# Twitter/X Thread\n\n"
        output += f"Created: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        for i, tweet in enumerate(content, 1):
            output += f"## Tweet {i}\n\n{tweet}\n\n"
    else:
        output = f"# {PLATFORMS.get(platform, {}).get('name', platform)} Post\n\n"
        output += f"Created: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        output += "---\n\n"
        output += content

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(output)

    print(f"✅ {PLATFORMS.get(platform, {}).get('name', platform)}: {output_path}")


def main():
    parser = argparse.ArgumentParser(description="Recycle content across multiple platforms")
    parser.add_argument("--input", required=True, help="Input file path")
    parser.add_argument("--output-dir", default="./output", help="Output directory")
    parser.add_argument("--platforms", default="twitter,linkedin,facebook,instagram", help="Comma-separated platforms")
    parser.add_argument("--format", choices=["all", "threads", "posts", "captions", "scripts"], default="all")
    parser.add_argument("--tone", choices=["professional", "conversational", "playful"], default="professional")
    parser.add_argument("--include-hashtags", action="store_true", help="Include hashtag suggestions")
    parser.add_argument("--cta", default="", help="Call-to-action to include")

    args = parser.parse_args()

    # Read input
    try:
        content = read_input(args.input)
    except FileNotFoundError:
        print(f"Error: Input file not found: {args.input}")
        sys.exit(1)

    # Parse platforms
    requested_platforms = [p.strip() for p in args.platforms.split(",")]

    # Determine platforms to process
    if args.format == "all":
        platforms = requested_platforms
    elif args.format == "threads":
        platforms = ["twitter"]
    elif args.format == "posts":
        platforms = ["linkedin", "facebook"]
    elif args.format == "captions":
        platforms = ["instagram"]
    elif args.format == "scripts":
        platforms = ["tiktok"]
    else:
        platforms = requested_platforms

    # Process each platform
    for platform in platforms:
        if platform == "twitter":
            output = create_twitter_thread(content, args.tone, 2 if args.include_hashtags else 0, args.cta)
        elif platform == "linkedin":
            output = create_linkedin_post(content, args.tone, formatting=True)
        elif platform == "instagram":
            output = create_instagram_caption(content, 11 if args.include_hashtags else 0)
        elif platform == "facebook":
            output = create_facebook_post(content, args.tone)
        elif platform == "tiktok":
            output = create_tiktok_script(content)
        elif platform == "email":
            subject, body = create_email_teaser(content, args.cta)
            output = f"Subject: {subject}\n\n{body}"
        else:
            print(f"⚠️  Unknown platform: {platform}")
            continue

        write_output(platform, output, args.output_dir, args.input)

    print(f"\n✅ Content recycled to {len(platforms)} platforms in {args.output_dir}")


if __name__ == "__main__":
    main()
```

### scripts/to_linkedin_post.py

```python
#!/usr/bin/env python3
"""
Content Recycler - Create LinkedIn post from content.
"""

import argparse
import sys

from recycle_content import read_input, create_linkedin_post, write_output


def main():
    parser = argparse.ArgumentParser(description="Create LinkedIn post from content")
    parser.add_argument("--input", required=True, help="Input file path")
    parser.add_argument("--max-length", type=int, default=3000, help="Max character length")
    parser.add_argument("--tone", choices=["professional", "conversational", "inspirational"], default="professional")
    parser.add_argument("--include-stats", action="store_true", help="Include statistics/data points")
    parser.add_argument("--formatting", action="store_true", help="Use bolding, line breaks")
    parser.add_argument("--output-dir", default="./output", help="Output directory")

    args = parser.parse_args()

    # Read input
    try:
        content = read_input(args.input)
    except FileNotFoundError:
        print(f"Error: Input file not found: {args.input}")
        sys.exit(1)

    # Create post
    post = create_linkedin_post(content, args.tone, args.formatting)

    # Truncate if too long
    if len(post) > args.max_length:
        post = post[:args.max_length - 3] + "..."

    # Write output
    write_output("linkedin", post, args.output_dir, args.input)

    # Print post to console
    print("\n" + "="*50)
    print("LINKEDIN POST")
    print("="*50 + "\n")
    print(post)
    print(f"\n[Character count: {len(post)} / {args.max_length}]")
    print("="*50)


if __name__ == "__main__":
    main()
```

### scripts/to_twitter_thread.py

```python
#!/usr/bin/env python3
"""
Content Recycler - Convert content to Twitter/X thread.
"""

import argparse
import sys
import json

from recycle_content import read_input, create_twitter_thread, write_output


def main():
    parser = argparse.ArgumentParser(description="Convert content to Twitter/X thread")
    parser.add_argument("--input", required=True, help="Input file path")
    parser.add_argument("--max-tweets", type=int, default=10, help="Maximum number of tweets")
    parser.add_argument("--hashtags", type=int, default=2, help="Number of hashtags per tweet")
    parser.add_argument("--tone", choices=["professional", "conversational", "playful"], default="conversational")
    parser.add_argument("--include-cta", action="store_true", help="Include CTA in final tweet")
    parser.add_argument("--output-dir", default="./output", help="Output directory")

    args = parser.parse_args()

    # Read input
    try:
        content = read_input(args.input)
    except FileNotFoundError:
        print(f"Error: Input file not found: {args.input}")
        sys.exit(1)

    # Create thread
    cta = "Follow for more insights! 🚀" if args.include_cta else ""
    thread = create_twitter_thread(content, args.tone, args.hashtags, cta)

    # Limit tweets
    thread = thread[:args.max_tweets]

    # Write output
    write_output("twitter", thread, args.output_dir, args.input)

    # Print thread to console
    print("\n" + "="*50)
    print("TWITTER/X THREAD")
    print("="*50 + "\n")
    for i, tweet in enumerate(thread, 1):
        print(f"[{i}/{len(thread)}] {tweet}\n")
    print("="*50)


if __name__ == "__main__":
    main()
```

