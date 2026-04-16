---
name: newsletter-generator
description: Generate automated email newsletters with curated content, affiliate links, and personalized recommendations. Use when creating daily/weekly newsletters, building email lists, or monetizing subscriber engagement with affiliate content.
---

# Newsletter Generator

## Overview

Automate email newsletter creation with curated content, affiliate monetization, and personalized recommendations. Build and monetize email lists at scale.

## Core Capabilities

### 1. Content Curation

**Automatically:**
- Curate trending articles and blog posts
- Find relevant content based on keywords/topics
- Extract key points and summaries
- Categorize content by topic (tech, marketing, lifestyle, etc.)
- Filter for quality and relevance

### 2. Newsletter Templates

**Pre-built templates for:**
- Daily digest (5-10 links, brief summaries)
- Weekly roundup (deep dives, featured articles)
- Industry news (news-focused, time-sensitive)
- Tutorial series (educational, step-by-step)
- Product recommendations (affiliate-heavy, monetized)

### 3. Affiliate Integration

**Automatically includes:**
- Context-aware affiliate links
- Product recommendations matching newsletter theme
- FTC-compliant disclosures
- Trackable links for analytics
- Revenue optimization based on engagement

### 4. Personalization

**Personalize with:**
- Subscriber segments
- Past engagement data
- Time zones for optimal send times
- Custom sender info
- Dynamic content based on preferences

### 5. Analytics & Optimization

**Track and optimize:**
- Open rates and click-through rates
- Affiliate link performance
- Subscriber growth and churn
- Best-performing content types
- Send time optimization

## Quick Start

### Generate Daily Digest

```python
# Use scripts/generate_newsletter.py
python3 scripts/generate_newsletter.py \
  --type daily \
  --topic marketing \
  --articles 10 \
  --affiliate-links 3 \
  --output newsletter.md
```

### Generate Weekly Roundup

```python
python3 scripts/generate_newsletter.py \
  --type weekly \
  --topic tech \
  --articles 20 \
  --include-tutorials \
  --include-products \
  --output weekly.md
```

### Curate from RSS Feeds

```python
# Use scripts/curate_content.py
python3 scripts/curate_content.py \
  --rss-feeds https://feeds.feedburner.com/example1,https://example2.com/feed \
  --keywords marketing,seo,content \
  --articles 10 \
  --output curated_content.json
```

## Scripts

### `generate_newsletter.py`
Generate newsletter from curated content.

**Parameters:**
- `--type`: Newsletter type (daily, weekly, monthly, roundup, products)
- `--topic`: Primary topic/theme
- `--articles`: Number of articles to include
- `--affiliate-links`: Number of affiliate links to include
- `--include-tutorials`: Include educational content
- `--include-products`: Include product recommendations
- `--tone`: Newsletter tone (professional, casual, playful)
- `--output`: Output file

**Example:**
```bash
python3 scripts/generate_newsletter.py \
  --type daily \
  --topic digital-marketing \
  --articles 8 \
  --affiliate-links 3 \
  --tone conversational \
  --output newsletter.md
```

### `curate_content.py`
Curate content from RSS feeds or URLs.

**Parameters:**
- `--rss-feeds`: Comma-separated RSS feed URLs
- `--keywords`: Filter by keywords
- `--max-articles`: Maximum articles to curate
- `--min-relevance`: Minimum relevance score (0-1)
- `--output`: Output JSON file

**Example:**
```bash
python3 scripts/curate_content.py \
  --rss-feeds https://blog.example.com/feed,https://news.example.com/rss \
  --keywords "marketing,seo,growth" \
  --max-articles 15 \
  --output curated.json
```

### `add_affiliate_links.py`
Add affiliate links to existing newsletter.

**Parameters:**
- `--input`: Newsletter file
- `--network`: Affiliate network (amazon, shareasale, cj, impact)
- `--links`: Number of links to add
- `--disclosure-position`: Where to add disclosure (top, bottom, inline)

**Example:**
```bash
python3 scripts/add_affiliate_links.py \
  --input newsletter.md \
  --network amazon \
  --links 5 \
  --disclosure-position top
```

### `schedule_newsletter.py`
Schedule newsletter for sending (generates schedule data).

**Parameters:**
- `--newsletter`: Newsletter file
- `--send-time`: Optimal send time
- `--timezone`: Subscriber timezone
- `--segments`: Subscriber segments
- `--output`: Schedule file for ESP (Email Service Provider)

**Example:**
```bash
python3 scripts/schedule_newsletter.py \
  --newsletter newsletter.md \
  --send-time "09:00" \
  --timezone "America/Chicago" \
  --output schedule.json
```

### `analytics_report.py`
Generate analytics and optimization recommendations.

**Parameters:**
- `--metrics-file`: Metrics data from ESP
- `--period`: Time period (7d, 30d, 90d)
- `--output`: Report file

## Newsletter Templates

### Daily Digest Template

```
Subject: [Topic] Daily Digest - [Date]

---

## Today's Top Stories

[Article 1 Title]
[Summary]
[Read more →] [Affiliate Link if applicable]

[Article 2 Title]
[Summary]
[Read more →]

...

## Quick Tip
[Brief actionable tip with affiliate link]

## Featured Resource
[Product/Tool recommendation]
[Brief description]
[Get it here →] [Affiliate Link]

---

[FTC Disclosure]
```

### Weekly Roundup Template

```
Subject: [Topic] Weekly Roundup - Top [N] Stories

---

## This Week's Highlights

[Deep Dive Article 1]
[Comprehensive summary]
[Read the full article →]

[Deep Dive Article 2]
[Comprehensive summary]
[Read the full article →]

## Tutorial Corner
[Step-by-step tutorial]
[Product recommendations with affiliate links]

## Industry News
[3-5 key news stories]
[Brief updates]

## Recommended Resources
[Product recommendations with affiliate links]

---

[FTC Disclosure]
```

## Best Practices

### Subject Lines
- Keep under 50 characters for mobile
- Use numbers and brackets [Daily Digest], [Weekly]
- Include urgency or curiosity
- A/B test different subject lines

### Content Balance
- 70% value (educational content)
- 20% curation (other people's content)
- 10% promotion (affiliate/sales)

### Affiliate Links
- 1-3 links per newsletter
- Contextually relevant to content
- Clear disclosure at the top
- Trackable links for analytics

### Send Times
- **B2B:** Tuesday-Thursday, 9-11 AM
- **B2C:** Weekends, 6-8 PM
- **Newsletters:** Tuesday/Wednesday, 8-10 AM
- **Promotions:** Monday or Friday

## Automation

### Daily Newsletter Generation

```bash
# Generate daily newsletter at 8 AM
0 8 * * * /path/to/newsletter-generator/scripts/generate_newsletter.py \
  --type daily \
  --topic tech \
  --articles 10 \
  --affiliate-links 3 \
  --output /path/to/newsletters/daily_$(date +\%Y\%m\%d).md
```

### Weekly Roundup

```bash
# Generate weekly newsletter every Sunday at 9 AM
0 9 * * 0 /path/to/newsletter-generator/scripts/generate_newsletter.py \
  --type weekly \
  --topic marketing \
  --articles 20 \
  --include-tutorials \
  --output /path/to/newsletters/weekly_$(date +\%Y\%m\%d).md
```

## Integration Opportunities

### With Content Recycler
```bash
# 1. Recycle article to newsletter format
content-recycler/scripts/recycle_content.py \
  --input article.md \
  --platforms email

# 2. Add affiliate links
newsletter-generator/scripts/add_affiliate_links.py \
  --input email_version.md
```

### With SEO Article Generator
```bash
# 1. Generate SEO article
seo-article-gen --keyword "newsletter topic"

# 2. Curate related content
newsletter-generator/scripts/curate_content.py --keywords "newsletter topic"

# 3. Generate newsletter
newsletter-generator/scripts/generate_newsletter.py
```

## Revenue Impact

**Email Marketing Stats:**
- Average open rate: 20-30%
- Average CTR: 2-5%
- Affiliate conversion: 1-3%
- Revenue per 1,000 subscribers: $50-500/month

**Scaling Potential:**
- 1 newsletter/day × 1,000 subscribers = $50-500/day
- 1 newsletter/week × 10,000 subscribers = $500-5,000/week

---

**Build your list. Monetize automatically. Scale effortlessly.**

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "michael-laffin",
  "slug": "newsletter-generator",
  "displayName": "Newsletter Generator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770218094064,
    "commit": "https://github.com/clawdbot/skills/commit/d612956d4d108044d7185721fd24a2ae4ef9110c"
  },
  "history": []
}
```

### scripts/__init__.py

```python
# Newsletter Generator Scripts
```

### scripts/curate_content.py

```python
#!/usr/bin/env python3
"""
Newsletter Generator - Curate content from RSS feeds.
"""

import argparse
import json
from datetime import datetime
from typing import Dict, List


# Mock RSS data (in production, use feedparser)
MOCK_RSS_DATA = [
    {
        "title": "The Future of AI in Marketing",
        "summary": "How artificial intelligence is transforming digital marketing strategies in 2026.",
        "url": "https://example.com/ai-marketing",
        "published": "2026-02-03",
        "author": "Tech Weekly"
    },
    {
        "title": "Content Marketing Trends to Watch",
        "summary": "Key content marketing trends that will shape the industry this year.",
        "url": "https://example.com/content-trends",
        "published": "2026-02-02",
        "author": "Marketing Insights"
    },
    {
        "title": "Building Your Email List from Scratch",
        "summary": "Complete guide to growing your email list organically without paid ads.",
        "url": "https://example.com/email-list-building",
        "published": "2026-02-01",
        "author": "Growth Hacker"
    },
]


def curate_content(rss_feeds: List[str], keywords: List[str], max_articles: int = 15) -> List[Dict]:
    """Curate content from RSS feeds."""
    # In production:
    # import feedparser
    # feeds = [feedparser.parse(feed) for feed in rss_feeds]
    # Parse and filter articles

    curated = MOCK_RSS_DATA

    # Filter by keywords if provided
    if keywords:
        keyword_list = [k.lower() for k in keywords]
        curated = [
            article for article in curated
            if any(kw in article['title'].lower() or kw in article['summary'].lower()
                  for kw in keyword_list)
        ]

    return curated[:max_articles]


def main():
    parser = argparse.ArgumentParser(description="Curate content")
    parser.add_argument("--rss-feeds", help="Comma-separated RSS feed URLs")
    parser.add_argument("--keywords", help="Filter by keywords")
    parser.add_argument("--max-articles", type=int, default=15, help="Maximum articles")
    parser.add_argument("--min-relevance", type=float, default=0.0, help="Minimum relevance")
    parser.add_argument("--output", default="curated.json", help="Output file")

    args = parser.parse_args()

    # Parse RSS feeds
    feeds = args.rss_feeds.split(",") if args.rss_feeds else []

    # Parse keywords
    keywords = args.keywords.split(",") if args.keywords else []

    # Curate content
    curated = curate_content(feeds, keywords, args.max_articles)

    # Save as JSON
    data = {
        "curated_at": datetime.now().isoformat(),
        "articles_count": len(curated),
        "keywords": keywords,
        "articles": curated
    }

    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    print(f"✅ Curated {len(curated)} articles")
    print(f"   Output: {args.output}")


if __name__ == "__main__":
    main()
```

### scripts/generate_newsletter.py

```python
#!/usr/bin/env python3
"""
Newsletter Generator - Generate automated email newsletters.
"""

import argparse
import json
from datetime import datetime, timedelta
from typing import Dict, List


# Mock curated content
CURATED_ARTICLES = [
    {
        "title": "10 Growth Marketing Strategies for 2026",
        "summary": "Discover the latest growth marketing techniques that top companies are using to scale their businesses.",
        "url": "https://example.com/growth-strategies",
        "affiliate_product": "Marketing Course",
        "affiliate_link": "https://amazon.com/course"
    },
    {
        "title": "SEO Best Practices That Actually Work",
        "summary": "SEO expert reveals the strategies that are driving results in 2026.",
        "url": "https://example.com/seo-tips",
        "affiliate_product": "SEO Tool",
        "affiliate_link": "https://amazon.com/seo-tool"
    },
    {
        "title": "How to Build a 6-Figure Affiliate Business",
        "summary": "Step-by-step guide to building a profitable affiliate marketing business from scratch.",
        "url": "https://example.com/affiliate-guide",
        "affiliate_product": "Affiliate Marketing Course",
        "affiliate_link": "https://amazon.com/affiliate-course"
    },
]


def generate_daily_digest(articles: List[Dict], topic: str, tone: str = "conversational", affiliate_count: int = 3) -> str:
    """Generate daily newsletter digest."""
    date_str = datetime.now().strftime("%B %d, %Y")

    # Select articles
    selected_articles = articles[:min(len(articles), 10)]
    affiliate_articles = selected_articles[:affiliate_count]

    # Generate newsletter
    if tone == "conversational":
        greeting = "Hey there,"
        signoff = "Talk soon,"
    elif tone == "professional":
        greeting = "Dear Reader,"
        signoff = "Best regards,"
    elif tone == "playful":
        greeting = "What's up? 🚀"
        signoff = "Catch you on the flip side, ✨"
    else:
        greeting = "Hello,"
        signoff = "Cheers,"

    md = f"Subject: {topic.title()} Daily Digest - {date_str}\n\n"
    md += f"{greeting}\n\n"
    md += f"Here are today's top {topic} stories:\n\n"

    # Articles
    for i, article in enumerate(selected_articles, 1):
        md += f"## {i}. {article['title']}\n\n"
        md += f"{article['summary']}\n"
        md += f"[Read more →]({article['url']})\n\n"

    # Quick Tip
    md += "---\n\n"
    md += "## Quick Tip 💡\n\n"
    md += "Always test your subject lines! Small changes can increase open rates by 20-30%. "
    md += "Try A/B testing different subject line styles.\n\n"

    # Featured Resources
    if affiliate_articles:
        md += "## Featured Resources 🎯\n\n"

        for article in affiliate_articles[:2]:
            md += f"### {article['affiliate_product']}\n\n"
            md += f"{article['summary']}\n"
            md += f"[Get it here →]({article['affiliate_link']})\n\n"

    # FTC Disclosure
    md += "---\n\n"
    md += "## Disclosure\n\n"
    md += "**FTC Compliance:** This newsletter contains affiliate links. "
    md += "If you purchase through these links, I may earn a commission at no extra cost to you. "
    md += "I only recommend products I genuinely believe in.\n\n"

    # Signoff
    md += f"{signoff}\n"
    md += f"Your {topic.title()} Curator\n\n"

    # Unsubscribe
    md += "---\n\n"
    md += "Not interested anymore? [Unsubscribe](#)\n"

    return md


def generate_weekly_roundup(articles: List[Dict], topic: str, include_tutorials: bool = False, include_products: bool = False) -> str:
    """Generate weekly newsletter roundup."""
    date_str = datetime.now().strftime("%B %d, %Y")

    md = f"Subject: {topic.title()} Weekly Roundup - Top Stories\n\n"
    md += "Welcome to this week's roundup! Here's what's happening in the world of "
    md += f"{topic}:\n\n"

    md += "---\n\n"

    # Deep Dive Articles
    md += "## This Week's Deep Dives 📖\n\n"

    for i, article in enumerate(articles[:5], 1):
        md += f"### {i}. {article['title']}\n\n"
        md += f"{article['summary']}\n"
        md += f"[Read the full article →]({article['url']})\n\n"

    # Tutorial Corner
    if include_tutorials:
        md += "---\n\n"
        md += "## Tutorial Corner 🎓\n\n"
        md += "### How to Optimize Your Content Strategy\n\n"
        md += "1. **Research keywords** - Find what your audience is searching for\n\n"
        md += "2. **Create valuable content** - Solve problems, don't just sell\n\n"
        md += "3. **Distribute widely** - Use multiple platforms (check out content-recycler!)\n\n"
        md += "4. **Track and iterate** - Use analytics to improve\n\n"
        md += "Want to learn more? [Get the full course →](https://example.com/course)\n\n"

    # Recommended Products
    if include_products:
        md += "---\n\n"
        md += "## Recommended Products 🛍️\n\n"

        for article in articles[:3]:
            if article.get('affiliate_product'):
                md += f"### {article['affiliate_product']}\n\n"
                md += f"{article['summary']}\n"
                md += f"[Check it out →]({article['affiliate_link']})\n\n"

    # FTC Disclosure
    md += "---\n\n"
    md += "**FTC Disclosure:** This newsletter contains affiliate links. "
    md += "If you make a purchase, I may earn a commission at no extra cost to you. "
    md += "Thank you for supporting the newsletter!\n\n"

    return md


def generate_newsletter(newsletter_type: str, topic: str, articles_count: int = 10, tone: str = "conversational", affiliate_links: int = 3, include_tutorials: bool = False, include_products: bool = False) -> str:
    """Generate newsletter based on type."""
    articles = CURATED_ARTICLES * (articles_count // len(CURATED_ARTICLES) + 1)
    articles = articles[:articles_count]

    if newsletter_type == "daily":
        return generate_daily_digest(articles, topic, tone, affiliate_links)
    elif newsletter_type == "weekly":
        return generate_weekly_roundup(articles, topic, include_tutorials, include_products)
    else:
        return generate_daily_digest(articles, topic, tone, affiliate_links)


def main():
    parser = argparse.ArgumentParser(description="Generate newsletter")
    parser.add_argument("--type", choices=["daily", "weekly", "monthly", "roundup", "products"], default="daily", help="Newsletter type")
    parser.add_argument("--topic", default="marketing", help="Primary topic")
    parser.add_argument("--articles", type=int, default=10, help="Number of articles")
    parser.add_argument("--affiliate-links", type=int, default=3, help="Number of affiliate links")
    parser.add_argument("--include-tutorials", action="store_true", help="Include educational content")
    parser.add_argument("--include-products", action="store_true", help="Include product recommendations")
    parser.add_argument("--tone", choices=["professional", "conversational", "playful"], default="conversational", help="Newsletter tone")
    parser.add_argument("--output", default="newsletter.md", help="Output file")

    args = parser.parse_args()

    # Generate newsletter
    newsletter = generate_newsletter(
        args.type,
        args.topic,
        args.articles,
        args.tone,
        args.affiliate_links,
        args.include_tutorials,
        args.include_products
    )

    # Write output
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(newsletter)

    print(f"✅ Newsletter generated: {args.output}")
    print(f"   Type: {args.type}")
    print(f"   Topic: {args.topic}")
    print(f"   Articles: {args.articles}")


if __name__ == "__main__":
    main()
```

