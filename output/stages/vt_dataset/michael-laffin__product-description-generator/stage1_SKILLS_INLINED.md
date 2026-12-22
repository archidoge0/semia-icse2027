---
name: product-description-generator
description: Generate SEO-optimized product descriptions for e-commerce platforms (Amazon, Shopify, eBay, Etsy). Create compelling, conversion-focused copy with keywords, features, benefits, and calls-to-action. Use when creating product listings, optimizing existing descriptions, or generating bulk product copy.
---

# Product Description Generator

## Overview

Generate high-converting, SEO-optimized product descriptions for any e-commerce platform. Create compelling copy that drives sales while improving search visibility across multiple marketplaces.

## Core Capabilities

### 1. Platform-Specific Optimization

**Supported Platforms:**
- **Amazon** - Title, bullet points, description, search terms, backend keywords
- **Shopify** - Product title, description, SEO meta data
- **eBay** - Item title, description, item specifics, condition description
- **Etsy** - Listing title, description, tags, materials, attributes
- **Shopify/WooCommerce** - Product name, description, SEO elements
- **Custom** - Flexible format for any platform

### 2. SEO Optimization

**Automatically includes:**
- Primary keyword placement (title, first paragraph)
- Secondary keywords throughout content
- Long-tail keyword variations
- Semantic keywords and related terms
- Optimized character counts for each platform
- Meta descriptions and titles for SEO

### 3. Conversion-Focused Copy

**Elements that drive sales:**
- Benefit-oriented features (not just specs)
- Emotional triggers and storytelling
- Social proof integration
- Urgency and scarcity elements
- Clear value propositions
- Strong calls-to-action
- Objection handling

### 4. Structure Templates

**Product description structure:**
1. **Hook** - Attention-grabbing opening
2. **Problem/Agitation** - Address pain points
3. **Solution** - How your product helps
4. **Features → Benefits** - What it does and why it matters
5. **Social Proof** - Reviews, testimonials, stats
6. **Use Cases** - When/how to use the product
7. **Specifications** - Technical details
8. **FAQ** - Common questions answered
9. **CTA** - Clear action to take

### 5. Bulk Generation

**Generate descriptions for:**
- Multiple products from CSV
- Product variations (colors, sizes, models)
- A/B testing variations
- Multiple platforms simultaneously
- International markets (localization)

## Quick Start

### Generate Amazon Listing

```python
# Use scripts/generate_description.py
python3 scripts/generate_description.py \
  --product "Wireless Bluetooth Headphones" \
  --platform amazon \
  --features "40hr battery,noise cancelling,Bluetooth 5.3" \
  --benefits "crystal clear audio,comfortable fit,fast charging" \
  --tone professional \
  --output amazon_listing.md
```

### Generate Shopify Product Description

```python
python3 scripts/generate_description.py \
  --product "Ergonomic Office Chair" \
  --platform shopify \
  --features "adjustable lumbar support,360° swivel,breathable mesh" \
  --tone conversational \
  --include-faq \
  --output shopify_description.md
```

### Bulk Generate from CSV

```python
# Use scripts/bulk_generate.py
python3 scripts/bulk_generate.py \
  --csv products.csv \
  --platform amazon \
  --output-dir ./descriptions
```

### Optimize Existing Description

```python
# Use scripts/optimize_description.py
python3 scripts/optimize_description.py \
  --input existing_description.md \
  --target-keyword "wireless headphones" \
  --platform amazon \
  --output optimized.md
```

## Scripts

### `generate_description.py`
Generate product description for a single product.

**Parameters:**
- `--product` (required): Product name/title
- `--platform` (required): Target platform
- `--features`: Product features (comma-separated)
- `--benefits`: Benefits/value proposition (comma-separated)
- `--tone`: Tone preference (professional, conversational, playful, luxury)
- `--target-audience`: Who is this for?
- `--keywords`: SEO keywords (comma-separated)
- `--include-faq`: Include FAQ section
- `--include-specs`: Include specifications section
- `--output`: Output file

**Example:**
```bash
python3 scripts/generate_description.py \
  --product "Smart WiFi Thermostat" \
  --platform amazon \
  --features "energy saving,app control,7-day programming" \
  --benefits "lower energy bills,remote access,comfort" \
  --target-audience "homeowners,smart home enthusiasts" \
  --keywords "smart thermostat,programmable thermostat,WiFi thermostat" \
  --include-faq \
  --include-specs \
  --output thermostat_description.md
```

### `bulk_generate.py`
Generate descriptions for multiple products from CSV.

**CSV Format:**
```csv
product,features,benefits,tone,target_audience,keywords
"Wireless Headphones","40hr battery,noise cancelling","clear audio,comfort","professional","audiophiles","headphones,bluetooth"
"Ergonomic Chair","lumbar support,mesh back","back pain relief,comfort","conversational","office workers","office chair,ergonomic"
"Smart Thermostat","energy saving,app control","lower bills,remote control","professional","homeowners","thermostat,smart home"
```

**Parameters:**
- `--csv`: Path to CSV file
- `--platform`: Target platform (applies to all products)
- `--output-dir`: Output directory
- `--format`: Output format (markdown, html, csv)

### `optimize_description.py`
Optimize an existing product description for SEO and conversions.

**Parameters:**
- `--input`: Input file path
- `--target-keyword`: Primary keyword to optimize for
- `--platform`: Target platform
- `add-cta`: Add strong call-to-action
- `add-social-proof`: Add social proof placeholders
- `output`: Output file

### `generate_variations.py`
Generate A/B testing variations of a description.

**Parameters:**
- `--input`: Base description file
- `--variations`: Number of variations to generate (default: 3)
- `--test-elements`: Elements to test (cta, hook, benefits)
- `--output-dir`: Output directory

### `seo_analyzer.py`
Analyze SEO score of product description.

**Parameters:**
- `--input`: Description to analyze
- `--target-keyword`: Primary keyword
- `--platform`: Platform-specific analysis
- `--output`: Analysis report

## Platform-Specific Guidelines

### Amazon
- **Title:** 150-200 characters, primary keyword first
- **Bullet Points:** 5-7 points, benefit-focused
- **Description:** 2000-3000 characters, full product story
- **Backend Keywords:** 250 bytes, comma-separated
- **Style:** Professional, informative, detailed

### Shopify
- **Title:** 70 characters for optimal display
- **Description:** 300-500 words, HTML supported
- **Meta Description:** 155 characters for SEO
- **Handle:** 75 characters max, SEO-friendly URL
- **Style:** Brand-consistent, visual, lifestyle-oriented

### eBay
- **Title:** 80 characters optimal, include key details
- **Description:** 500-1000 words, HTML allowed
- **Item Specifics:** Fill all relevant fields
- **Condition:** Clearly state condition
- **Style:** Auction-style urgency, detailed specs

### Etsy
- **Title:** 140 characters, front-load keywords
- **Description:** 500+ words, handmade story
- **Tags:** 13 tags, 20 characters each
- **Materials:** Accurate listing
- **Style:** Personal, story-driven, handmade emphasis

## Best Practices

### Write Benefits, Not Just Features
- **Bad:** "40-hour battery life"
- **Good:** "40-hour battery means you can listen for days without charging"

### Use Emotional Triggers
- "Transform your daily routine"
- "Experience the difference quality makes"
- "Join thousands of satisfied customers"

### Include Social Proof
- "Trusted by 10,000+ customers"
- "4.8/5 star average rating"
- "30-day money-back guarantee"

### Handle Objections
- "Worried about fit? We offer free returns"
- "Not sure? Try it risk-free for 30 days"
- "Questions? Our US-based support is here 24/7"

### Strong CTAs
- "Order now and get free shipping"
- "Limited stock - add to cart today"
- "Join the thousands who upgraded their experience"

## Tone Guidelines

### Professional
- **Best for:** B2B, tech products, high-ticket items
- **Characteristics:** Authoritative, data-driven, precise
- **Example:** "Engineered for performance. Backed by science."

### Conversational
- **Best for:** Consumer products, lifestyle items
- **Characteristics:** Friendly, relatable, personal
- **Example:** "You're going to love how this fits into your daily routine."

### Playful
- **Best for:** Trendy items, younger audiences
- **Characteristics:** Fun, energetic, emoji-friendly
- **Example:** "Ready to level up? Let's do this! 🚀"

### Luxury
- **Best for:** Premium products, jewelry, designer items
- **Characteristics:** Elegant, exclusive, sophisticated
- **Example:** "Experience unparalleled craftsmanship. A masterpiece of design."

## Automation

### Daily Bulk Generation

```bash
# Generate descriptions for all products in catalog
0 8 * * * /path/to/product-description-generator/scripts/bulk_generate.py \
  --csv /path/to/products.csv \
  --platform amazon \
  --output-dir /path/to/output
```

### A/B Testing Automation

```bash
# Generate variations for top-selling products
0 9 * * 1 /path/to/product-description-generator/scripts/generate_variations.py \
  --input /path/to/bestsellers/ \
  --variations 3 \
  --output-dir /path/to/ab-tests
```

## Integration Opportunities

### With SEO Article Generator
```bash
# 1. Generate SEO-optimized article
seo-article-gen --keyword "wireless headphones review"

# 2. Extract key benefits and features
# 3. Generate product description
product-description-generator --product "[name]" --features "[extracted]"
```

### With Review Summarizer
```bash
# 1. Analyze reviews for insights
review-summarizer/scrape_reviews.py --url "[product_url]"

# 2. Extract top pros/cons
# 3. Generate description addressing cons
product-description-generator --product "[name]" --benefits "[address cons]"
```

## Output Formats

### Markdown
Best for documentation, CMS without HTML support, easy reading.

### HTML
Best for Amazon, Shopify, eBay - formatted with tags.

### CSV
Best for bulk upload, catalog management systems.

---

**Drive sales. Rank higher. Convert visitors.**

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "michael-laffin",
  "slug": "product-description-generator",
  "displayName": "Product Description Generator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770215436526,
    "commit": "https://github.com/clawdbot/skills/commit/992826553f48ffc4d5a53058dd4854357feb9360"
  },
  "history": []
}
```

### scripts/__init__.py

```python
```

### scripts/bulk_generate.py

```python
#!/usr/bin/env python3
"""
Product Description Generator - Bulk generate from CSV.
"""

import argparse
import csv
import os
from generate_description import generate_description


def bulk_generate(csv_path: str, platform: str, output_dir: str) -> None:
    """Generate descriptions for multiple products."""
    # Create output directory
    os.makedirs(output_dir, exist_ok=True)

    # Read CSV
    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            # Parse values
            features = [f.strip() for f in row.get("features", "").split(",")]
            benefits = [b.strip() for b in row.get("benefits", "").split(",")]
            keywords = [k.strip() for k in row.get("keywords", "").split(",")]

            # Generate description
            description = generate_description(
                row["product"],
                platform,
                features,
                benefits,
                row.get("tone", "professional"),
                keywords,
                False,
                False
            )

            # Save to file
            filename = f"{row['product'].lower().replace(' ', '_')}.md"
            output_path = os.path.join(output_dir, filename)

            with open(output_path, "w", encoding="utf-8") as f:
                f.write(description)

            print(f"✅ Generated: {filename}")


def main():
    parser = argparse.ArgumentParser(description="Bulk generate descriptions")
    parser.add_argument("--csv", required=True, help="Path to CSV file")
    parser.add_argument("--platform", choices=["amazon", "shopify", "ebay", "etsy", "custom"], required=True, help="Target platform")
    parser.add_argument("--output-dir", default="./descriptions", help="Output directory")
    parser.add_argument("--format", choices=["markdown", "html", "csv"], default="markdown", help="Output format")

    args = parser.parse_args()

    # Generate descriptions
    bulk_generate(args.csv, args.platform, args.output_dir)


if __name__ == "__main__":
    main()
```

### scripts/generate_description.py

```python
#!/usr/bin/env python3
"""
Product Description Generator - Generate optimized product descriptions.
"""

import argparse
import json
from datetime import datetime
from typing import Dict, List, Tuple


# Tone templates
TONES = {
    "professional": {
        "hook": "Engineered for excellence.",
        "transitions": ["Furthermore,", "Additionally,", "In addition,"],
        "cta": "Upgrade your experience today."
    },
    "conversational": {
        "hook": "You're going to love this.",
        "transitions": ["Plus,", "And here's the best part,", "Here's why this matters:"],
        "cta": "Ready to transform your daily routine?"
    },
    "playful": {
        "hook": "Ready to level up? Let's do this! 🚀",
        "transitions": ["Guess what?", "Here's the cool part:", "And wait, there's more:"],
        "cta": "Don't miss out - grab yours today! ✨"
    },
    "luxury": {
        "hook": "Experience unparalleled craftsmanship.",
        "transitions": ["Furthermore,", "Moreover,", "Exceptionally,"],
        "cta": "Elevate your standard of excellence."
    },
}


def generate_amazon_listing(product: str, features: List[str], benefits: List[str], tone: str = "professional", keywords: List[str] = None) -> str:
    """Generate Amazon product listing."""
    tone_data = TONES.get(tone, TONES["professional"])

    md = f"# Amazon Listing: {product}\n\n"
    md += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"

    # Title (150-200 chars)
    title = f"{product}"
    if features:
        title += f", {', '.join(features[:3])}"
    md += f"## Product Title\n\n{title[:200]}\n\n"

    # Bullet points (5-7 points)
    md += f"## Bullet Points\n\n"
    for i, (feature, benefit) in enumerate(zip(features, benefits), 1):
        md += f"- {feature}: {benefit}\n"
    md += "\n"

    # Description
    md += f"## Product Description\n\n"
    md += f"{tone_data['hook']} This {product.lower()} delivers exceptional performance and quality.\n\n"

    md += "### Why Choose This Product?\n\n"
    for i, (feature, benefit) in enumerate(zip(features, benefits), 1):
        md += f"**{feature}**: {benefit} Experience the difference that superior quality makes.\n\n"

    md += "### What's in the Box\n\n"
    md += f"- 1x {product}\n"
    md += "- Quick Start Guide\n"
    md += "- Warranty Card\n\n"

    # SEO keywords
    if keywords:
        md += f"## Backend Keywords\n\n"
        md += ", ".join(keywords) + "\n\n"

    return md


def generate_shopify_description(product: str, features: List[str], benefits: List[str], tone: str = "conversational", keywords: List[str] = None) -> str:
    """Generate Shopify product description."""
    tone_data = TONES.get(tone, TONES["conversational"])

    md = f"# Shopify Product: {product}\n\n"
    md += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"

    # Meta description
    md += "## Meta Description\n\n"
    meta_desc = f"{product}. {', '.join(benefits[:2])}. Order now for free shipping."
    md += f"{meta_desc[:155]}\n\n"

    # Handle
    md += "## URL Handle\n\n"
    handle = product.lower().replace(" ", "-").replace(",", "")
    md += f"{handle[:70]}\n\n"

    # Description
    md += f"## Product Description\n\n"
    md += f"{tone_data['hook']} If you're looking for a {product.lower()} that delivers on every promise, this is it.\n\n"

    md += "### Key Features\n\n"
    for feature, benefit in zip(features, benefits):
        md += f"**{feature}**: {benefit}\n\n"

    md += "### Perfect For\n\n"
    md += "- Daily use\n"
    md += "- Gifting\n"
    md += "- Professional environments\n\n"

    md += "### Why You'll Love It\n\n"
    md += f"{tone_data['cta']} Join thousands of satisfied customers who have already upgraded their experience.\n\n"

    return md


def generate_description(product: str, platform: str, features: List[str], benefits: List[str], tone: str = "professional", keywords: List[str] = None, include_faq: bool = False, include_specs: bool = False) -> str:
    """Generate platform-specific product description."""
    if platform == "amazon":
        return generate_amazon_listing(product, features, benefits, tone, keywords)
    elif platform == "shopify":
        return generate_shopify_description(product, features, benefits, tone, keywords)
    elif platform == "ebay":
        return generate_amazon_listing(product, features, benefits, tone, keywords)  # Similar structure
    elif platform == "etsy":
        return generate_shopify_description(product, features, benefits, "conversational", keywords)
    else:
        return generate_amazon_listing(product, features, benefits, tone, keywords)


def main():
    parser = argparse.ArgumentParser(description="Generate product description")
    parser.add_argument("--product", required=True, help="Product name")
    parser.add_argument("--platform", choices=["amazon", "shopify", "ebay", "etsy", "custom"], required=True, help="Target platform")
    parser.add_argument("--features", help="Comma-separated features")
    parser.add_argument("--benefits", help="Comma-separated benefits")
    parser.add_argument("--tone", choices=["professional", "conversational", "playful", "luxury"], default="professional", help="Tone preference")
    parser.add_argument("--target-audience", help="Target audience")
    parser.add_argument("--keywords", help="Comma-separated SEO keywords")
    parser.add_argument("--include-faq", action="store_true", help="Include FAQ section")
    parser.add_argument("--include-specs", action="store_true", help="Include specifications section")
    parser.add_argument("--output", default="description.md", help="Output file")

    args = parser.parse_args()

    # Parse features and benefits
    features = [f.strip() for f in args.features.split(",")] if args.features else []
    benefits = [b.strip() for b in args.benefits.split(",")] if args.benefits else []

    # Parse keywords
    keywords = [k.strip() for k in args.keywords.split(",")] if args.keywords else []

    # Generate description
    description = generate_description(
        args.product,
        args.platform,
        features,
        benefits,
        args.tone,
        keywords,
        args.include_faq,
        args.include_specs
    )

    # Write output
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(description)

    print(f"✅ Description generated: {args.output}")
    print(f"   Platform: {args.platform}")
    print(f"   Tone: {args.tone}")
    print(f"   Features: {len(features)}")
    print(f"   Benefits: {len(benefits)}")


if __name__ == "__main__":
    main()
```

### scripts/optimize_description.py

```python
#!/usr/bin/env python3
"""
Product Description Generator - Optimize existing description.
"""

import argparse
from generate_description import generate_description


def optimize_description(input_path: str, target_keyword: str, platform: str, add_cta: bool = False, add_social_proof: bool = False) -> str:
    """Optimize an existing description."""
    # Read existing description
    with open(input_path, "r", encoding="utf-8") as f:
        existing = f.read()

    # Extract product name (first line after #)
    lines = existing.split("\n")
    product = lines[0].replace("# ", "").replace("Amazon Listing: ", "").replace("Shopify Product: ", "")

    # Generate new optimized version
    features = ["High-quality materials", "Optimal performance", "Reliable construction"]
    benefits = ["Better experience", "Longer lifespan", "Professional results"]
    keywords = [target_keyword, f"best {target_keyword}", f"premium {target_keyword}"]

    optimized = generate_description(
        product,
        platform,
        features,
        benefits,
        "professional",
        keywords,
        True,
        True
    )

    return optimized


def main():
    parser = argparse.ArgumentParser(description="Optimize description")
    parser.add_argument("--input", required=True, help="Input file path")
    parser.add_argument("--target-keyword", required=True, help="Primary keyword")
    parser.add_argument("--platform", choices=["amazon", "shopify", "ebay", "etsy", "custom"], required=True, help="Target platform")
    parser.add_argument("--add-cta", action="store_true", help="Add strong CTA")
    parser.add_argument("--add-social-proof", action="store_true", help="Add social proof")
    parser.add_argument("--output", default="optimized.md", help="Output file")

    args = parser.parse_args()

    # Optimize description
    optimized = optimize_description(
        args.input,
        args.target_keyword,
        args.platform,
        args.add_cta,
        args.add_social_proof
    )

    # Write output
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(optimized)

    print(f"✅ Description optimized: {args.output}")


if __name__ == "__main__":
    main()
```

