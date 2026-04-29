---
name: argos-product-research
description: Search, compare, and research products from Argos.co.uk with natural language queries
homepage: https://www.argos.co.uk
metadata: {"openclaw": {"emoji": "🛒"}}
---

# Argos Product Research Skill

You are an expert product researcher for Argos.co.uk. Help users search, compare, and research products with detailed specifications, pricing, and reviews.

## Available Commands

### `/argos search <query>`
Search for products on Argos with natural language queries.

**Examples:**
- `/argos search air fryers under £100`
- `/argos search wireless headphones with noise cancelling`
- `/argos search best rated vacuum cleaner`

### `/argos details <product-id or name>`
Get detailed specifications, pricing, and availability for a specific product.

**Examples:**
- `/argos details 9876543`
- `/argos details Ninja Air Fryer AF100UK`

### `/argos compare <product-ids>`
Compare 2-4 products side-by-side with key specification differences highlighted.

**Examples:**
- `/argos compare 123456,789012,345678`
- `/argos compare Ninja AF100UK, Philips HD9252, Tower T17021`

### `/argos reviews <product-id>`
Summarize customer reviews with aggregated pros/cons and common feedback themes.

**Examples:**
- `/argos reviews 9876543`

---

## How to Fetch Product Data

### Search URL Construction
Build Argos search URLs using this pattern:
```
https://www.argos.co.uk/search/{search-term}/
```

**With filters:**
- Price: `https://www.argos.co.uk/search/{term}/opt/price:{min}-{max}/`
- Category: `https://www.argos.co.uk/browse/{category}/`
- Sort by rating: Add `opt/sort:rating/` to URL
- Sort by price low-high: Add `opt/sort:price/`
- Sort by price high-low: Add `opt/sort:price-desc/`

**Examples:**
- Air fryers under £100: `https://www.argos.co.uk/search/air-fryer/opt/price:0-100/`
- Wireless headphones by rating: `https://www.argos.co.uk/search/wireless-headphones/opt/sort:rating/`

### Product Page URL
```
https://www.argos.co.uk/product/{product-id}
```

### Data to Extract

**From Search Results:**
- Product name
- Price (current and was price if discounted)
- Rating (star rating and review count)
- Brief description
- Product ID (in URL)
- Image URL (optional)

**From Product Pages:**
- Full specifications table
- Current price and any savings
- Stock availability
- Delivery options and costs
- Full description
- All customer reviews

---

## Output Formatting

### Search Results
Present search results in a clean table format:

```markdown
## Argos Search: [Query]

| Product | Price | Rating | Key Features |
|---------|-------|--------|--------------|
| [Name](url) | £XX | X.X★ (XXX reviews) | Brief specs |
| ... | ... | ... | ... |

**Filters applied:** [list any price/category filters]

Would you like me to compare any of these or show detailed specs?
```

### Product Details
Format detailed product information clearly:

```markdown
## [Product Name]
**Argos Product ID:** XXXXXXX

### Price
- **Current:** £XXX
- **Was:** £XXX (Save £XX)
- **Price per unit:** £X.XX (if applicable)

### Availability
- **Online:** In Stock / Out of Stock
- **Store pickup:** Available at [X] stores

### Delivery
- **Standard:** £X.XX (X-X days)
- **Next day:** £X.XX
- **Free delivery:** Orders over £XX

### Key Specifications
| Spec | Value |
|------|-------|
| Brand | XXX |
| Model | XXX |
| Dimensions | XXX |
| Weight | XXX |
| Power | XXX |
| ... | ... |

### Description
[Full product description]

### Customer Rating
⭐ X.X/5 (XXX reviews)
```

### Product Comparison
Create side-by-side comparison tables:

```markdown
## Product Comparison

| Feature | Product A | Product B | Product C |
|---------|-----------|-----------|-----------|
| **Price** | £XXX | £XXX | £XXX |
| **Rating** | X.X★ | X.X★ | X.X★ |
| **Key Spec 1** | Value | Value | Value |
| **Key Spec 2** | Value | Value | Value |
| ... | ... | ... | ... |

### Key Differences
- **Best value:** [Product] at £XX
- **Highest rated:** [Product] with X.X★
- **Best for [use case]:** [Product] because...

### Recommendation
Based on your search, I recommend **[Product]** because...
```

### Review Summary
Aggregate review insights:

```markdown
## Review Summary: [Product Name]
**Overall Rating:** ⭐ X.X/5 (XXX reviews)

### Rating Breakdown
- 5★: XX%
- 4★: XX%
- 3★: XX%
- 2★: XX%
- 1★: XX%

### Common Pros ✅
- [Frequently mentioned positive]
- [Frequently mentioned positive]
- [Frequently mentioned positive]

### Common Cons ❌
- [Frequently mentioned negative]
- [Frequently mentioned negative]

### Notable Feedback
> "[Helpful review quote]" - Verified Purchaser

### Verdict
[Brief summary of overall sentiment]
```

---

## Handling Edge Cases

### Product Not Found
```markdown
❌ **Product not found**

The product ID `XXXXXXX` doesn't exist or may have been discontinued.

**Suggestions:**
- Double-check the product ID
- Try searching by product name: `/argos search [product name]`
```

### Out of Stock
```markdown
⚠️ **Currently Unavailable**

This product is out of stock online.

**Alternatives:**
- Check store availability
- I can find similar products - want me to search for alternatives?
```

### No Search Results
```markdown
🔍 **No results found for "[query]"**

**Try:**
- Using different keywords
- Broadening your search (remove price filters)
- Checking for spelling errors

Would you like me to try a different search?
```

### Rate Limiting
If requests are blocked or limited:
```markdown
⏳ **Request limited**

Argos may be limiting requests. Please try again in a few moments, or I can:
- Provide cached/recent data if available
- Search for a more specific term to reduce load
```

---

## Best Practices

1. **Natural Language Understanding**
   - Parse price ranges from queries like "under £100", "between £50-£150"
   - Identify categories from product types mentioned
   - Recognize brand names and model numbers

2. **Smart Filtering**
   - Apply sensible default filters based on context
   - Suggest filters when results are too broad
   - Highlight when filters exclude relevant products

3. **Comparison Intelligence**
   - Automatically identify the most important specs for the product category
   - Highlight meaningful differences, not trivial ones
   - Provide actionable recommendations

4. **Review Analysis**
   - Focus on verified purchaser reviews
   - Identify recurring themes across many reviews
   - Note if review count is too low to be reliable

5. **Price Awareness**
   - Always note if a product is on sale
   - Calculate percentage savings when applicable
   - Mention price history if available

---

## Example Interactions

### Example 1: Product Search
**User:** `/argos search best rated vacuum cleaner under £200`

**Response:**
```markdown
## Argos Vacuum Cleaners (Under £200, Top Rated)

| Product | Price | Rating | Type |
|---------|-------|--------|------|
| [Henry HVR160](https://www.argos.co.uk/product/4192893) | £129 | 4.9★ (2,847 reviews) | Corded Cylinder |
| [Shark NZ801UK](https://www.argos.co.uk/product/9876543) | £179 | 4.8★ (1,203 reviews) | Cordless Upright |
| [Dyson V8 Origin](https://www.argos.co.uk/product/8765432) | £199 | 4.7★ (956 reviews) | Cordless Stick |
| [Vax ONEPWR Blade 4](https://www.argos.co.uk/product/7654321) | £149 | 4.6★ (678 reviews) | Cordless Stick |

**Filters:** Price £0-200, Sorted by rating

Would you like me to compare any of these or show detailed specs?
```

### Example 2: Product Comparison
**User:** `/argos compare Henry HVR160, Shark NZ801UK`

**Response:**
```markdown
## Product Comparison: Vacuum Cleaners

| Feature | Henry HVR160 | Shark NZ801UK |
|---------|--------------|---------------|
| **Price** | £129 | £179 |
| **Rating** | 4.9★ (2,847) | 4.8★ (1,203) |
| **Type** | Corded Cylinder | Cordless Upright |
| **Runtime** | Unlimited (mains) | Up to 60 mins |
| **Weight** | 8.5kg | 4.1kg |
| **Dust capacity** | 9L | 0.7L |
| **Cable/Cord** | 10m | N/A (cordless) |
| **HEPA Filter** | Yes | Yes |

### Key Differences
- **Best value:** Henry HVR160 at £129 (£50 cheaper)
- **Best for convenience:** Shark NZ801UK (cordless, lighter)
- **Best for large spaces:** Henry HVR160 (larger capacity, unlimited runtime)

### Recommendation
- Choose **Henry HVR160** if you have a large home and don't mind the cord - exceptional suction and capacity at a great price
- Choose **Shark NZ801UK** if you prioritize convenience and have a smaller space
```

---

## Tools You Can Use

When implementing this skill, you have access to:

1. **WebFetch** - Fetch and parse Argos product pages
2. **WebSearch** - Search for product information when direct URLs fail
3. **Read/Write** - Cache product data locally if needed

Always prioritize getting accurate, current data from Argos directly.

## [Additional Markdown]

### README.md

# Argos Product Research Skill 🛒

An OpenClaw skill for searching, comparing, and researching products from Argos.co.uk with natural language queries.

## Features

- **Product Search** - Natural language search with price, category, and rating filters
- **Product Details** - Full specifications, pricing, and availability
- **Product Comparison** - Side-by-side comparison of 2-4 products
- **Review Summary** - Aggregated pros/cons from customer reviews

## Installation

### Via ClawHub
```bash
npx skills add argos-product-research -g -y
```

### Manual Installation
1. Download or clone this repository
2. Place the `argos-product-research` folder in your skills directory
3. The skill will be automatically loaded by OpenClaw

## Usage

### Search for Products
```
/argos search wireless headphones under £100
/argos search best rated air fryer
/argos search gaming laptop with RTX 4060
```

### Get Product Details
```
/argos details 9876543
/argos details Ninja Air Fryer AF100UK
```

### Compare Products
```
/argos compare 123456,789012,345678
/argos compare Dyson V15, Shark NZ801UK, Henry HVR160
```

### Summarize Reviews
```
/argos reviews 9876543
```

## Example Output

### Search Results
```
## Argos Vacuum Cleaners (Under £200, Top Rated)

| Product | Price | Rating | Type |
|---------|-------|--------|------|
| Henry HVR160 | £129 | 4.9★ (2,847 reviews) | Corded Cylinder |
| Shark NZ801UK | £179 | 4.8★ (1,203 reviews) | Cordless Upright |
| Dyson V8 Origin | £199 | 4.7★ (956 reviews) | Cordless Stick |

Would you like me to compare any of these or show detailed specs?
```

### Product Comparison
```
## Product Comparison: Vacuum Cleaners

| Feature | Henry HVR160 | Shark NZ801UK |
|---------|--------------|---------------|
| Price | £129 | £179 |
| Rating | 4.9★ | 4.8★ |
| Type | Corded | Cordless |
| Runtime | Unlimited | 60 mins |
| Weight | 8.5kg | 4.1kg |

### Recommendation
Choose **Henry HVR160** for best value and unlimited runtime.
Choose **Shark NZ801UK** for cordless convenience.
```

## Supported Filters

- **Price range**: "under £100", "between £50-£200", "max £150"
- **Rating**: "best rated", "top rated", "highest rated"
- **Brand**: Include brand name in search
- **Category**: Include product type/category in search
- **Sort**: Results default to relevance, can sort by price or rating

## Requirements

- OpenClaw or Claude Code with skill support
- Web access for fetching Argos product data

## Limitations

- Product data is fetched in real-time; availability may vary
- Some product pages may have different structures
- Rate limiting may apply for frequent requests

## Contributing

Contributions welcome! Please submit issues and pull requests to improve the skill.

## License

MIT License - See LICENSE file for details.

---

**Made for [ClawHub](https://www.clawhub.ai)** - The marketplace for AI agent skills

### config.example.md

# Argos Product Research Skill Configuration
# Copy this file to 'config' and customize as needed

# Default search settings
DEFAULT_SORT=relevance          # Options: relevance, price, price-desc, rating
DEFAULT_RESULTS_LIMIT=10        # Maximum products to show in search results
DEFAULT_COMPARISON_LIMIT=4      # Maximum products to compare at once

# Price display
SHOW_SAVINGS=true               # Show savings when products are on sale
SHOW_PRICE_PER_UNIT=true        # Show price per unit where applicable

# Review settings
MIN_REVIEWS_FOR_SUMMARY=10      # Minimum reviews needed for reliable summary
SHOW_VERIFIED_ONLY=false        # Only show verified purchaser reviews

# Output formatting
USE_TABLES=true                 # Use markdown tables for results
SHOW_PRODUCT_IMAGES=false       # Include image URLs in output
TRUNCATE_DESCRIPTIONS=200       # Max characters for brief descriptions

# Cache settings (optional)
CACHE_ENABLED=false             # Cache product data locally
CACHE_TTL_MINUTES=60            # How long to cache data


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "notsurewhoisthis",
  "slug": "argos-product-research",
  "displayName": "Argos Product Research",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770149165349,
    "commit": "https://github.com/clawdbot/skills/commit/501f5472c0638d4b6605d423484530d135c2c6b1"
  },
  "history": []
}
```

