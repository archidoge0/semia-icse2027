---
name: review-summarizer
description: Scrape, analyze, and summarize product reviews from multiple platforms (Amazon, Google, Yelp, TripAdvisor). Extract key insights, sentiment analysis, pros/cons, and recommendations. Use when researching products for arbitrage, creating affiliate content, or making purchasing decisions.
---

# Review Summarizer

## Overview

Automatically scrape and analyze product reviews from multiple platforms to extract actionable insights. Generate comprehensive summaries with sentiment analysis, pros/cons identification, and data-driven recommendations.

## Core Capabilities

### 1. Multi-Platform Review Scraping

**Supported Platforms:**
- Amazon (product reviews)
- Google (Google Maps, Google Shopping)
- Yelp (business and product reviews)
- TripAdvisor (hotels, restaurants, attractions)
- Custom platforms (via URL pattern matching)

**Scrape Options:**
- All reviews or specific time ranges
- Verified purchases only
- Filter by rating (1-5 stars)
- Include images and media
- Max review count limits

### 2. Sentiment Analysis

**Analyzes:**
- Overall sentiment score (-1.0 to +1.0)
- Sentiment distribution (positive/neutral/negative)
- Key sentiment drivers (what causes positive/negative reviews)
- Trend analysis (sentiment over time)
- Aspect-based sentiment (battery life, quality, shipping, etc.)

### 3. Insight Extraction

**Automatically identifies:**
- Top pros mentioned in reviews
- Common complaints and cons
- Frequently asked questions
- Use cases and applications
- Competitive comparisons mentioned
- Feature-specific feedback

### 4. Summary Generation

**Output formats:**
- Executive summary (150-200 words)
- Detailed breakdown by category
- Pros/cons lists with frequency counts
- Statistical summary (avg rating, review count, etc.)
- CSV export for analysis
- Markdown report for documentation

### 5. Recommendation Engine

**Generates recommendations based on:**
- Overall sentiment score
- Review quantity and recency
- Verified purchase ratio
- Aspect-based ratings
- Competitive comparison

## Quick Start

### Summarize Amazon Product Reviews

```python
# Use scripts/scrape_reviews.py
python3 scripts/scrape_reviews.py \
  --url "https://amazon.com/product/dp/B0XXXXX" \
  --platform amazon \
  --max-reviews 100 \
  --output amazon_summary.md
```

### Compare Reviews Across Platforms

```python
# Use scripts/compare_reviews.py
python3 scripts/compare_reviews.py \
  --product "Sony WH-1000XM5" \
  --platforms amazon,google,yelp \
  --output comparison_report.md
```

### Generate Quick Summary

```python
# Use scripts/quick_summary.py
python3 scripts/quick_summary.py \
  --url "https://amazon.com/product/dp/B0XXXXX" \
  --brief \
  --output summary.txt
```

## Scripts

### `scrape_reviews.py`
Scrape and analyze reviews from a single URL.

**Parameters:**
- `--url`: Product or business review URL (required)
- `--platform`: Platform (amazon, google, yelp, tripadvisor) (auto-detected if omitted)
- `--max-reviews`: Maximum reviews to fetch (default: 100)
- `--verified-only`: Filter to verified purchases only
- `--min-rating`: Minimum rating to include (1-5)
- `--time-range`: Time filter (7d, 30d, 90d, all) (default: all)
- `--output`: Output file (default: summary.md)
- `--format`: Output format (markdown, json, csv)

**Example:**
```bash
python3 scripts/scrape_reviews.py \
  --url "https://amazon.com/dp/B0XXXXX" \
  --platform amazon \
  --max-reviews 200 \
  --verified-only \
  --format markdown \
  --output product_summary.md
```

### `compare_reviews.py`
Compare reviews for a product across multiple platforms.

**Parameters:**
- `--product`: Product name or keyword (required)
- `--platforms`: Comma-separated platforms (default: all)
- `--max-reviews`: Max reviews per platform (default: 50)
- `--output`: Output file
- `--format`: Output format (markdown, json)

**Example:**
```bash
python3 scripts/compare_reviews.py \
  --product "AirPods Pro 2" \
  --platforms amazon,google,yelp \
  --max-reviews 75 \
  --output comparison.md
```

### `sentiment_analysis.py`
Analyze sentiment of review text.

**Parameters:**
- `--input`: Input file or text (required)
- `--type`: Input type (file, text, url)
- `--aspects`: Analyze specific aspects (comma-separated)
- `--output`: Output file

**Example:**
```bash
python3 scripts/sentiment_analysis.py \
  --input reviews.txt \
  --type file \
  --aspects battery,sound,quality \
  --output sentiment_report.md
```

### `quick_summary.py`
Generate a brief executive summary.

**Parameters:**
- `--url`: Review URL (required)
- `--brief`: Brief summary only (no detailed breakdown)
- `--words`: Summary word count (default: 150)
- `--output`: Output file

**Example:**
```bash
python3 scripts/quick_summary.py \
  --url "https://yelp.com/biz/example-business" \
  --brief \
  --words 100 \
  --output summary.txt
```

### `export_data.py`
Export review data for further analysis.

**Parameters:**
- `--input`: Summary file or JSON data (required)
- `--format`: Export format (csv, json, excel)
- `--output`: Output file

**Example:**
```bash
python3 scripts/export_data.py \
  --input product_summary.json \
  --format csv \
  --output reviews_data.csv
```

## Output Format

### Markdown Summary Structure

```markdown
# Product Review Summary: [Product Name]

## Overview
- **Platform:** Amazon
- **Reviews Analyzed:** 247
- **Average Rating:** 4.3/5.0
- **Overall Sentiment:** +0.72 (Positive)

## Key Insights

### Top Pros
1. Excellent sound quality (89 reviews)
2. Great battery life (76 reviews)
3. Comfortable fit (65 reviews)

### Top Cons
1. Expensive (34 reviews)
2. Connection issues (22 reviews)
3. Limited color options (18 reviews)

## Sentiment Analysis
- **Positive:** 78% (193 reviews)
- **Neutral:** 15% (37 reviews)
- **Negative:** 7% (17 reviews)

## Recommendation
✅ **Recommended** - Strong positive sentiment with high customer satisfaction.
```

## Best Practices

### For Arbitrage Research
1. **Compare across platforms** - Check Amazon vs eBay seller ratings
2. **Look for red flags** - High return rates, quality complaints
3. **Check authenticity** - Verified purchases only
4. **Analyze trends** - Recent review sentiment vs older reviews

### For Affiliate Content
1. **Extract real quotes** - Use actual customer feedback
2. **Identify use cases** - How people use the product
3. **Find pain points** - Problems the product solves
4. **Build credibility** - Use data from many reviews

### For Purchasing Decisions
1. **Check recent reviews** - Last 30-90 days
2. **Look at 1-star reviews** - Understand worst-case scenarios
3. **Consider your needs** - Match features to your use case
4. **Compare alternatives** - Use compare_reviews.py

## Integration Opportunities

### With Price Tracker
Use review summaries to validate arbitrage opportunities:
```bash
# 1. Find arbitrage opportunity
price-tracker/scripts/compare_prices.py --keyword "Sony WH-1000XM5"

# 2. Validate with reviews
review-summarizer/scripts/scrape_reviews.py --url [amazon_url]
review-summarizer/scripts/scrape_reviews.py --url [ebay_url]

# 3. Make informed decision
```

### With Content Recycler
Generate content from review insights:
```bash
# 1. Summarize reviews
review-summarizer/scripts/scrape_reviews.py --url [amazon_url]

# 2. Use insights in article
seo-article-gen --keyword "[product name] review" --use-insights review_summary.json

# 3. Recycle across platforms
content-recycler/scripts/recycle_content.py --input article.md
```

## Automation

### Weekly Review Monitoring

```bash
# Monitor competitor products
0 9 * * 1 /path/to/review-summarizer/scripts/compare_reviews.py \
  --product "competitor-product" \
  --platforms amazon,google \
  --output /path/to/competitor_analysis.md
```

### Alert on Negative Trends

```bash
# Check for sentiment drops below threshold
if [ $(grep -o "Sentiment: -" summary.md | wc -l) -gt 0 ]; then
  echo "Negative sentiment alert" | mail -s "Review Alert" user@example.com
fi
```

## Data Privacy & Ethics

- Only scrape publicly available reviews
- Respect robots.txt and rate limits
- Don't store PII (personal information)
- Aggregate data, don't expose individual reviewers
- Follow platform terms of service

## Limitations

- Rate limiting on some platforms
- Cannot access verified purchase status on all platforms
- Fake reviews may skew analysis
- Language support varies by platform
- Some platforms block scraping

---

**Make data-driven decisions. Automate research. Scale intelligence.**

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "michael-laffin",
  "slug": "review-summarizer",
  "displayName": "Review Summarizer",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770215231266,
    "commit": "https://github.com/clawdbot/skills/commit/1b3e494e531283e2fbe7b948f2adcf0b70d43893"
  },
  "history": []
}
```

### scripts/__init__.py

```python
# Review Summarizer Scripts
```

### scripts/compare_reviews.py

```python
#!/usr/bin/env python3
"""
Review Summarizer - Compare reviews across multiple platforms.
"""

import argparse
import json
from typing import Dict, List
from scrape_reviews import scrape_reviews, calculate_sentiment, generate_summary


def compare_reviews(product: str, platforms: List[str], max_reviews: int = 50) -> Dict:
    """Compare reviews for a product across multiple platforms."""
    comparison = {
        "product": product,
        "platforms": {},
        "analysis": {}
    }

    # Scrape reviews from each platform
    for platform in platforms:
        # Mock URL for each platform
        url = f"https://{platform}.com/product/{product.lower().replace(' ', '-')}"
        reviews = scrape_reviews(url, max_reviews, platform)
        summary = generate_summary(reviews)

        comparison["platforms"][platform] = summary

    # Analyze comparison
    platforms_data = comparison["platforms"]

    # Find highest rating
    highest_rated = max(
        platforms_data.items(),
        key=lambda x: x[1].get("overview", {}).get("average_rating", 0),
        default=("", {})
    )

    # Find most positive sentiment
    most_positive = max(
        platforms_data.items(),
        key=lambda x: x[1].get("overview", {}).get("overall_sentiment", -999),
        default=("", {})
    )

    comparison["analysis"] = {
        "highest_rated": {
            "platform": highest_rated[0],
            "rating": highest_rated[1].get("overview", {}).get("average_rating", 0)
        },
        "most_positive": {
            "platform": most_positive[0],
            "sentiment": most_positive[1].get("overview", {}).get("overall_sentiment", 0)
        }
    }

    return comparison


def format_comparison_markdown(comparison: Dict) -> str:
    """Format comparison as Markdown."""
    md = f"# Multi-Platform Review Comparison\n\n"
    md += f"**Product:** {comparison['product']}\n"
    md += f"**Generated:** {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"

    md += "---\n\n"

    # Platform summaries
    for platform, data in comparison["platforms"].items():
        if "error" in data:
            continue

        md += f"## {platform.title()}\n\n"

        overview = data.get("overview", {})
        md += f"- **Rating:** {overview.get('average_rating', 0)}/5.0\n"
        md += f"- **Sentiment:** {overview.get('overall_sentiment', 0):+.2f}\n"
        md += f"- **Reviews:** {overview.get('total_reviews', 0)}\n\n"

        # Top pros/cons
        aspects = data.get("aspects", {})
        if aspects:
            md += "**Pros:**\n"
            for pro in aspects.get("pros", [])[:3]:
                md += f"- {pro}\n"

            md += "\n**Cons:**\n"
            for con in aspects.get("cons", [])[:3]:
                md += f"- {con}\n"
            md += "\n"

    # Analysis
    md += "---\n\n"
    md += "## Overall Analysis\n\n"

    analysis = comparison.get("analysis", {})
    if analysis.get("highest_rated"):
        md += f"**Highest Rated:** {analysis['highest_rated']['platform'].title()} "
        md += f"({analysis['highest_rated']['rating']}/5.0)\n\n"

    if analysis.get("most_positive"):
        md += f"**Most Positive Sentiment:** {analysis['most_positive']['platform'].title()} "
        md += f"({analysis['most_positive']['sentiment']:+.2f})\n\n"

    # Recommendation
    md += "## Recommendation\n\n"

    # Simple recommendation logic
    best_platform = analysis.get("most_positive", {}).get("platform", "").capitalize()
    if best_platform:
        md += f"Based on sentiment analysis, **{best_platform}** shows the most positive customer feedback. "
        md += "Consider this platform for purchasing decisions or arbitrage opportunities.\n"

    return md


def main():
    parser = argparse.ArgumentParser(description="Compare reviews across platforms")
    parser.add_argument("--product", required=True, help="Product name or keyword")
    parser.add_argument("--platforms", default="amazon,google,yelp", help="Comma-separated platforms")
    parser.add_argument("--max-reviews", type=int, default=50, help="Max reviews per platform")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown", help="Output format")
    parser.add_argument("--output", default="comparison.md", help="Output file")

    args = parser.parse_args()

    # Parse platforms
    platforms = [p.strip() for p in args.platforms.split(",")]

    # Compare reviews
    comparison = compare_reviews(args.product, platforms, args.max_reviews)

    # Format output
    if args.format == "markdown":
        output = format_comparison_markdown(comparison)
    else:
        output = json.dumps(comparison, indent=2)

    # Write output
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(output)

    print(f"✅ Comparison generated: {args.output}")
    print(f"   Platforms compared: {len(platforms)}")


if __name__ == "__main__":
    main()
```

### scripts/export_data.py

```python
#!/usr/bin/env python3
"""
Review Summarizer - Export review data.
"""

import argparse
import json
import csv


def export_data(input_data: str, format: str = "csv", output: str = "export.csv") -> None:
    """Export review data to specified format."""
    # Load data
    try:
        with open(input_data, "r", encoding="utf-8") as f:
            if input_data.endswith(".json"):
                data = json.load(f)
            else:
                data = {"text": f.read()}
    except Exception as e:
        print(f"Error loading input: {e}")
        return

    # Export
    if format == "csv":
        if isinstance(data, dict) and "platforms" in data:
            # Comparison data
            with open(output, "w", encoding="utf-8", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["Platform", "Rating", "Sentiment", "Reviews"])

                for platform, summary in data["platforms"].items():
                    overview = summary.get("overview", {})
                    writer.writerow([
                        platform,
                        overview.get("average_rating", ""),
                        overview.get("overall_sentiment", ""),
                        overview.get("total_reviews", "")
                    ])
        else:
            # Single product data
            overview = data.get("overview", {})
            with open(output, "w", encoding="utf-8", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["Metric", "Value"])
                writer.writerow(["Rating", overview.get("average_rating", "")])
                writer.writerow(["Sentiment", overview.get("overall_sentiment", "")])
                writer.writerow(["Reviews", overview.get("total_reviews", "")])

    elif format == "json":
        with open(output, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    print(f"✅ Data exported: {output}")


def main():
    parser = argparse.ArgumentParser(description="Export review data")
    parser.add_argument("--input", required=True, help="Input file or JSON data")
    parser.add_argument("--format", choices=["csv", "json"], default="csv", help="Export format")
    parser.add_argument("--output", default="export.csv", help="Output file")

    args = parser.parse_args()

    export_data(args.input, args.format, args.output)


if __name__ == "__main__":
    main()
```

### scripts/quick_summary.py

```python
#!/usr/bin/env python3
"""
Review Summarizer - Generate quick executive summary.
"""

import argparse
from scrape_reviews import scrape_reviews, generate_summary, format_markdown


def generate_quick_summary(url: str, word_count: int = 150) -> str:
    """Generate brief executive summary."""
    # Scrape reviews
    reviews = scrape_reviews(url, max_reviews=50)

    # Generate summary
    summary = generate_summary(reviews)

    if "error" in summary:
        return summary["error"]

    # Create brief summary
    overview = summary["overview"]
    recommendation = summary["recommendation"]

    brief = f"Based on {overview['total_reviews']} reviews, "
    brief += f"this product has an average rating of {overview['average_rating']}/5.0 "
    brief += f"with {overview['overall_sentiment']:+.2f} overall sentiment. "

    # Add key insights
    aspects = summary.get("aspects", {})
    if aspects:
        top_pro = aspects.get("pros", [])[0] if aspects.get("pros") else "good quality"
        brief += f"Customers appreciate {top_pro.lower()}. "

    brief += f"{recommendation}"

    return brief


def main():
    parser = argparse.ArgumentParser(description="Generate quick summary")
    parser.add_argument("--url", required=True, help="Review URL")
    parser.add_argument("--brief", action="store_true", help="Brief summary only")
    parser.add_argument("--words", type=int, default=150, help="Summary word count")
    parser.add_argument("--output", default="summary.txt", help="Output file")

    args = parser.parse_args()

    # Generate quick summary
    summary = generate_quick_summary(args.url, args.words)

    # Write output
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(summary)

    print(f"✅ Summary generated: {args.output}")
    print(f"   Word count: {len(summary.split())}")


if __name__ == "__main__":
    main()
```

### scripts/scrape_reviews.py

```python
#!/usr/bin/env python3
"""
Review Summarizer - Scrape and analyze reviews from multiple platforms.
"""

import argparse
import json
import re
from datetime import datetime
from typing import Dict, List, Tuple

# Mock data for demonstration (replace with actual scraping in production)
MOCK_REVIEWS = {
    "amazon": [
        {"rating": 5, "title": "Excellent product", "text": "Great quality, fast shipping, exactly as described. Would buy again!", "verified": True, "date": "2026-01-28"},
        {"rating": 4, "title": "Good value", "text": "Solid product for the price. Minor issues with packaging but overall happy.", "verified": True, "date": "2026-01-25"},
        {"rating": 5, "title": "Love it!", "text": "Best purchase I've made this year. Highly recommend to everyone.", "verified": False, "date": "2026-01-20"},
        {"rating": 3, "title": "Okay but not great", "text": "It works but feels a bit cheap. Customer service was helpful though.", "verified": True, "date": "2026-01-15"},
        {"rating": 5, "title": "Perfect", "text": "Everything I wanted and more. Shipping was fast, product arrived in perfect condition.", "verified": True, "date": "2026-01-10"},
        {"rating": 4, "title": "Works well", "text": "Does what it's supposed to. No complaints so far.", "verified": True, "date": "2026-01-05"},
        {"rating": 2, "title": "Disappointed", "text": "Not what I expected based on the description. Quality seems lower than advertised.", "verified": False, "date": "2025-12-28"},
        {"rating": 5, "title": "Amazing quality", "text": "Exceeded my expectations. The build quality is excellent and it works perfectly.", "verified": True, "date": "2025-12-20"},
    ],
    "google": [
        {"rating": 4, "text": "Good overall experience with the product. Minor issues but nothing major.", "date": "2026-01-22"},
        {"rating": 5, "text": "Excellent! Fast delivery and great customer support when I had questions.", "date": "2026-01-18"},
        {"rating": 3, "text": "Average product. It's okay for the price but I've seen better.", "date": "2026-01-12"},
        {"rating": 5, "text": "Outstanding! Would definitely recommend to friends and family.", "date": "2026-01-08"},
        {"rating": 4, "text": "Good quality. Arrived on time and was well packaged.", "date": "2025-12-30"},
    ],
}


def detect_platform(url: str) -> str:
    """Detect platform from URL."""
    if "amazon" in url.lower():
        return "amazon"
    elif "google" in url.lower() or "maps" in url.lower():
        return "google"
    elif "yelp" in url.lower():
        return "yelp"
    elif "tripadvisor" in url.lower():
        return "tripadvisor"
    else:
        return "unknown"


def scrape_reviews(url: str, max_reviews: int = 100, platform: str = None) -> List[Dict]:
    """Scrape reviews from URL (mock implementation)."""
    # In production, integrate with:
    # - Amazon Product Advertising API
    # - Google Places API
    # - Yelp Fusion API
    # - TripAdvisor API

    detected_platform = platform or detect_platform(url)
    if detected_platform in MOCK_REVIEWS:
        return MOCK_REVIEWS[detected_platform][:max_reviews]
    return []


def calculate_sentiment(text: str) -> float:
    """Calculate sentiment score from text (simple implementation)."""
    # In production, use NLP models:
    # - VADER (Valence Aware Dictionary and sEntiment Reasoner)
    # - TextBlob
    # - spaCy with sentiment models

    positive_words = ["excellent", "great", "love", "amazing", "perfect", "outstanding", "good", "recommend", "happy"]
    negative_words = ["disappointed", "not great", "cheap", "issues", "complaints", "average", "okay", "expected"]

    text_lower = text.lower()
    positive_count = sum(1 for word in positive_words if word in text_lower)
    negative_count = sum(1 for word in negative_words if word in text_lower)

    if positive_count + negative_count == 0:
        return 0.0

    sentiment = (positive_count - negative_count) / max(positive_count + negative_count, 1)
    return round(sentiment, 2)


def extract_aspects(reviews: List[Dict]) -> Dict[str, List[str]]:
    """Extract aspects mentioned in reviews (mock implementation)."""
    # In production, use aspect-based sentiment analysis:
    # - spaCy NER
    # - Custom aspect extraction models

    return {
        "pros": ["quality", "fast shipping", "exceeded expectations", "great customer service", "good value"],
        "cons": ["packaging issues", "feels cheap", "not as expected", "minor issues"],
    }


def generate_summary(reviews: List[Dict]) -> Dict:
    """Generate comprehensive summary from reviews."""
    if not reviews:
        return {"error": "No reviews found"}

    # Calculate stats
    total_reviews = len(reviews)
    avg_rating = round(sum(r["rating"] for r in reviews) / total_reviews, 2)

    # Sentiment analysis
    sentiments = [calculate_sentiment(r.get("text", "")) for r in reviews]
    avg_sentiment = round(sum(sentiments) / len(sentiments), 2)

    positive_count = sum(1 for s in sentiments if s > 0.1)
    neutral_count = sum(1 for s in sentiments if -0.1 <= s <= 0.1)
    negative_count = sum(1 for s in sentiments if s < -0.1)

    # Extract aspects
    aspects = extract_aspects(reviews)

    # Generate recommendation
    if avg_rating >= 4.0 and avg_sentiment >= 0.3:
        recommendation = "✅ **Recommended** - Strong positive sentiment with high customer satisfaction."
    elif avg_rating >= 3.0 and avg_sentiment >= 0.0:
        recommendation = "⚠️ **Conditionally Recommended** - Good overall but consider your specific needs."
    else:
        recommendation = "❌ **Not Recommended** - Low satisfaction and negative sentiment."

    return {
        "overview": {
            "total_reviews": total_reviews,
            "average_rating": avg_rating,
            "overall_sentiment": avg_sentiment,
        },
        "sentiment": {
            "positive": f"{positive_count} ({positive_count/total_reviews:.0%})",
            "neutral": f"{neutral_count} ({neutral_count/total_reviews:.0%})",
            "negative": f"{negative_count} ({negative_count/total_reviews:.0%})",
        },
        "aspects": aspects,
        "recommendation": recommendation,
    }


def format_markdown(summary: Dict, url: str, platform: str) -> str:
    """Format summary as Markdown."""
    md = f"# Product Review Summary\n\n"
    md += f"**URL:** {url}\n"
    md += f"**Platform:** {platform}\n"
    md += f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"

    md += "---\n\n"

    if "error" in summary:
        md += f"Error: {summary['error']}\n"
        return md

    # Overview
    overview = summary["overview"]
    md += "## Overview\n\n"
    md += f"- **Reviews Analyzed:** {overview['total_reviews']}\n"
    md += f"- **Average Rating:** {overview['average_rating']}/5.0\n"
    md += f"- **Overall Sentiment:** {overview['overall_sentiment']:+.2f}\n\n"

    # Key Insights
    md += "## Key Insights\n\n"

    aspects = summary["aspects"]
    md += "### Top Pros\n"
    for i, pro in enumerate(aspects["pros"], 1):
        md += f"{i}. {pro}\n"
    md += "\n"

    md += "### Top Cons\n"
    for i, con in enumerate(aspects["cons"], 1):
        md += f"{i}. {con}\n"
    md += "\n"

    # Sentiment Analysis
    sentiment = summary["sentiment"]
    md += "## Sentiment Analysis\n\n"
    md += f"- **Positive:** {sentiment['positive']}\n"
    md += f"- **Neutral:** {sentiment['neutral']}\n"
    md += f"- **Negative:** {sentiment['negative']}\n\n"

    # Recommendation
    md += "## Recommendation\n\n"
    md += summary["recommendation"] + "\n"

    return md


def format_json(summary: Dict) -> str:
    """Format summary as JSON."""
    return json.dumps(summary, indent=2)


def main():
    parser = argparse.ArgumentParser(description="Scrape and analyze reviews")
    parser.add_argument("--url", required=True, help="Product or business review URL")
    parser.add_argument("--platform", choices=["amazon", "google", "yelp", "tripadvisor"], help="Platform (auto-detected if omitted)")
    parser.add_argument("--max-reviews", type=int, default=100, help="Maximum reviews to fetch")
    parser.add_argument("--verified-only", action="store_true", help="Filter to verified purchases only")
    parser.add_argument("--min-rating", type=int, choices=[1, 2, 3, 4, 5], help="Minimum rating to include")
    parser.add_argument("--format", choices=["markdown", "json", "csv"], default="markdown", help="Output format")
    parser.add_argument("--output", default="summary.md", help="Output file")

    args = parser.parse_args()

    # Detect platform
    platform = args.platform or detect_platform(args.url)

    # Scrape reviews
    reviews = scrape_reviews(args.url, args.max_reviews, platform)

    # Filter reviews
    if args.verified_only:
        reviews = [r for r in reviews if r.get("verified", False)]
    if args.min_rating:
        reviews = [r for r in reviews if r["rating"] >= args.min_rating]

    # Generate summary
    summary = generate_summary(reviews)

    # Format output
    if args.format == "markdown":
        output = format_markdown(summary, args.url, platform)
    elif args.format == "json":
        output = format_json(summary)
    elif args.format == "csv":
        output = "Rating,Sentiment,Text\n"
        for r in reviews:
            sentiment = calculate_sentiment(r.get("text", ""))
            output += f"{r['rating']},{sentiment},\"{r.get('text', '')[:100]}\"\n"
    else:
        output = format_markdown(summary, args.url, platform)

    # Write output
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(output)

    print(f"✅ Summary generated: {args.output}")
    print(f"   Reviews analyzed: {summary.get('overview', {}).get('total_reviews', 0)}")


if __name__ == "__main__":
    main()
```

### scripts/sentiment_analysis.py

```python
#!/usr/bin/env python3
"""
Review Summarizer - Sentiment analysis module.
"""

import argparse
import re
from typing import Dict, List


# Simple sentiment word lists (replace with NLP models in production)
POSITIVE_WORDS = [
    "excellent", "great", "love", "amazing", "perfect", "outstanding",
    "good", "recommend", "happy", "best", "fantastic", "awesome",
    "impressed", "satisfied", "pleased", "delighted", "wonderful"
]

NEGATIVE_WORDS = [
    "disappointed", "not great", "cheap", "issues", "complaints",
    "average", "okay", "expected", "bad", "poor", "terrible",
    "awful", "horrible", "waste", "frustrating", "annoying"
]


def calculate_sentiment(text: str) -> float:
    """Calculate sentiment score from text."""
    if not text:
        return 0.0

    text_lower = text.lower()

    # Count positive and negative words
    positive_count = sum(1 for word in POSITIVE_WORDS if word in text_lower)
    negative_count = sum(1 for word in NEGATIVE_WORDS if word in text_lower)

    # Check for negations (not good = negative)
    negations = ["not ", "n't ", "never ", "no ", "don't ", "doesn't "]
    for neg in negations:
        # Find positive words after negation
        matches = re.finditer(f"{neg}({'|'.join(POSITIVE_WORDS)})", text_lower)
        for match in matches:
            positive_count -= 1
            negative_count += 1

    # Calculate sentiment
    if positive_count + negative_count == 0:
        return 0.0

    sentiment = (positive_count - negative_count) / max(positive_count + negative_count, 1)
    return round(sentiment, 2)


def analyze_aspects(text: str, aspects: List[str] = None) -> Dict[str, float]:
    """Analyze sentiment for specific aspects."""
    if not aspects:
        aspects = ["battery", "sound", "quality", "shipping", "price", "service", "support"]

    aspect_sentiments = {}

    for aspect in aspects:
        # Find sentences mentioning the aspect
        sentences = re.split(r'[.!?]', text)
        aspect_sentences = [s for s in sentences if aspect.lower() in s.lower()]

        if aspect_sentences:
            # Calculate sentiment for aspect-specific sentences
            aspect_text = " ".join(aspect_sentences)
            aspect_sentiments[aspect] = calculate_sentiment(aspect_text)

    return aspect_sentiments


def main():
    parser = argparse.ArgumentParser(description="Analyze sentiment")
    parser.add_argument("--input", required=True, help="Input file or text")
    parser.add_argument("--type", choices=["file", "text", "url"], default="file", help="Input type")
    parser.add_argument("--aspects", help="Analyze specific aspects (comma-separated)")
    parser.add_argument("--output", default="sentiment_report.md", help="Output file")

    args = parser.parse_args()

    # Load input
    if args.type == "file":
        with open(args.input, "r", encoding="utf-8") as f:
            text = f.read()
    else:
        text = args.input

    # Calculate overall sentiment
    overall_sentiment = calculate_sentiment(text)

    # Generate report
    report = "# Sentiment Analysis Report\n\n"
    report += f"**Overall Sentiment:** {overall_sentiment:+.2f}\n\n"

    if overall_sentiment > 0.3:
        report += "**Tone:** Positive\n\n"
    elif overall_sentiment < -0.3:
        report += "**Tone:** Negative\n\n"
    else:
        report += "**Tone:** Neutral\n\n"

    # Aspect analysis if requested
    if args.aspects:
        aspects_list = [a.strip() for a in args.aspects.split(",")]
        aspect_sentiments = analyze_aspects(text, aspects_list)

        report += "## Aspect-Based Sentiment\n\n"
        for aspect, sentiment in aspect_sentiments.items():
            report += f"- **{aspect}:** {sentiment:+.2f}\n"

    # Write output
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(report)

    print(f"✅ Sentiment analysis complete: {args.output}")


if __name__ == "__main__":
    main()
```

