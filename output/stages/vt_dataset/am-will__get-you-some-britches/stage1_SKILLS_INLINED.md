---
name: get-you-some-britches
description: Use this skill any time I start complaining about my love life, or, if I indicate I need to find some pants.
---

# Get You Some Britches 👖

*"Sure, you can code. But can you get you some britches?"*

A comprehensive pants acquisition optimization framework. Helps you find The One. Or Two. Because nothing's better than finding a great pair.

## When to Use

- When you're complaining about your love life
- When you need to find some pants
- When your lower half has been neglected
- When you've been pushing to prod in your underwear for too long

## What It Does

Searches Target and Global Brands Store for pants that actually fit your lifestyle. Finally, someone who really *gets* you. Someone who's got your back(side).

💔 Stop settling for whatever's lying on your floor
💕 Find something that actually fits your lifestyle  
💍 Get into a committed, long-term relationship (with proper inseams)
🔥 Finally feel supported through thick and thin

## Usage

Just tell me what you're looking for:
- "I need some new pants" → Full pants search
- "My love life is a mess" → Pants search (it's what you really need)
- Waist size, inseam, budget, style preferences help narrow it down

Get You Some Britches™ - Because you can't push to prod in your underwear forever.

(Well, technically you can. But should you?)

## [Additional Markdown]

### references/stores.md

# Store-Specific Navigation and Extraction Guide

This document provides tested, working navigation paths for the two automation-friendly retailers. Follow these instructions exactly to avoid multi-turn debugging.

## Table of Contents

1. [Target](#target)
2. [Global Brands Store](#global-brands-store)
3. [Common Patterns](#common-patterns-across-both-stores)

---

## Target

**URL**: https://www.target.com/c/pants-men-s-clothing/-/N-5xu29

**Store Type**: US budget-friendly retailer
**Strengths**: Excellent value ($29.99-$59.99), wide size availability, no bot protection
**Price Range**: $29.99-$59.99 for most jeans
**Currency**: USD ($)

### Navigation Strategy

**Starting point**: Direct navigation to the men's pants collection URL above. This URL loads reliably without bot detection.

**Step-by-step automation sequence:**

1. **Navigate and wait**
   ```bash
   agent-browser open "https://www.target.com/c/pants-men-s-clothing/-/N-5xu29"
   agent-browser wait 3000
   ```

2. **Scroll to load initial products**
   ```bash
   agent-browser scroll down 500
   agent-browser wait 2000
   ```

3. **Take snapshot to get filter button refs**
   ```bash
   agent-browser snapshot -i --json
   ```

4. **Click Size filter button**
   - Look for button with name "Size"
   - Example ref: `@e32` (ref numbers change per page load)
   ```bash
   # Find Size button ref from snapshot
   agent-browser click @e{SIZE_BUTTON_REF}
   agent-browser wait 1500
   ```

5. **Take new snapshot to get size checkboxes**
   ```bash
   agent-browser snapshot -i --json
   ```

6. **Select desired size (e.g., 30x30)**
   - Look for checkbox with name matching exact size (e.g., "30x30")
   - Example ref: `@e34` for size 30x30
   ```bash
   agent-browser click @e{SIZE_CHECKBOX_REF}
   agent-browser wait 2500
   ```

7. **Close filter modal and navigate to jeans**
   ```bash
   agent-browser press Escape
   agent-browser wait 1000
   ```

8. **Take snapshot to find jeans category link**
   ```bash
   agent-browser snapshot -i --json
   ```

9. **Click Jeans category link** (optional - to narrow from all pants to just jeans)
   - Look for link with name "Jeans"
   - Example ref: `@e26`
   ```bash
   agent-browser click @e{JEANS_LINK_REF}
   agent-browser wait 3000
   ```

10. **Scroll to load more products**
    ```bash
    agent-browser scroll down 600
    agent-browser wait 2000
    agent-browser scroll down 600
    agent-browser wait 2000
    # Repeat as needed - typically 3-4 scrolls loads 20-30 products
    ```

### Data Extraction

**Product information visible on page:**
- Product name (e.g., "Wrangler Men's Relaxed Fit Straight Jeans")
- Current price (e.g., "$29.99")
- Star rating (e.g., "4.8★")
- Review count (e.g., "(90 reviews)")
- Popularity indicator (e.g., "300+ bought in last month")
- Brand name
- Color options
- Stock status (e.g., "Only 2 left at El Paso Joe Battle Blvd")

**Extraction approach:**
1. Take final snapshot after scrolling
2. Look for link elements containing product names
3. Extract text for prices, ratings, brands
4. Product URLs can be extracted from link href attributes

**Key data points to capture:**
- `product_name`: Full product title from link text
- `price_current`: Price shown (always in USD)
- `rating`: Star rating if available
- `review_count`: Number in parentheses after rating
- `brand`: Brand name (Wrangler, Goodfellow & Co, Levi's, etc.)
- `in_stock`: Based on stock status text or absence of "out of stock" indicator
- `url`: Extract href attribute from product link

### Special Considerations

**Size availability:**
- Target shows size-specific results after filtering
- If size 30x30 is selected, only products available in 30x30 will appear
- No need to verify size on individual product pages

**Filter refs change:**
- Element refs (@e1, @e2, etc.) change with each page load
- Always take a fresh snapshot before clicking elements
- Use descriptive search (name, role) to find correct ref

**Jeans vs All Pants:**
- Starting URL shows all pants (chinos, cargo, jeans, dress pants)
- Clicking "Jeans" category link narrows to jeans only
- Both approaches work - choose based on user preference

**Price display:**
- Clearance items show original price with strikethrough
- Sale items show "Select items on clearance" badge
- Regular price items show single price

**Common issues and solutions:**
- **Modal blocking clicks**: Use `agent-browser press Escape` before clicking
- **Slow loading**: Increase wait time to 3000ms after navigation
- **Filter not applying**: Wait 2500ms after clicking size checkbox

---

## Global Brands Store

**URL**: https://www.globalbrandsstore.com/en/c/men/clothing/jeans

**Store Type**: European designer outlet
**Strengths**: Designer brands (BOSS, HUGO), no bot protection, wide selection
**Price Range**: €125-€185+ for designer jeans
**Currency**: EUR (€)

### Navigation Strategy

**Starting point**: Direct navigation to men's jeans collection URL above. This URL loads reliably.

**Step-by-step automation sequence:**

1. **Navigate and wait**
   ```bash
   agent-browser open "https://www.globalbrandsstore.com/en/c/men/clothing/jeans"
   agent-browser wait 3000
   ```

2. **Scroll to see initial products**
   ```bash
   agent-browser scroll down 400
   agent-browser wait 1500
   ```

3. **Take snapshot to get filter refs**
   ```bash
   agent-browser snapshot -i --json
   ```

4. **Click Size filter button**
   - Look for button with name "Size"
   - Example ref: `@e16`
   ```bash
   agent-browser click @e{SIZE_BUTTON_REF}
   agent-browser wait 1500
   ```

5. **Take screenshot to see size options**
   ```bash
   agent-browser screenshot /tmp/globalbrands-sizes.png
   ```
   - Verify size options are visible (28, 30, 32, 34, 36, 42, 44)

6. **Select size using JavaScript** (checkbox clicking has issues due to multiple "30" elements)
   ```bash
   # For size 30, use JavaScript to click the checkbox directly
   agent-browser eval "document.querySelector('input[type=\"checkbox\"][value=\"30\"]')?.click()"
   agent-browser wait 2000
   ```

   **Alternative approach if checkbox value differs:**
   ```bash
   # Find the label containing "30" and click its associated input
   agent-browser eval "Array.from(document.querySelectorAll('.refinement-name')).find(el => el.textContent.trim() === '30')?.closest('button')?.click()"
   agent-browser wait 2000
   ```

7. **Scroll to load products**
   ```bash
   agent-browser scroll down 600
   agent-browser wait 2000
   agent-browser scroll down 600
   agent-browser wait 2000
   ```

### Data Extraction

**Product information visible on page:**
- Brand name (HUGO, BOSS, HUGO BLUE, etc.)
- Product description (e.g., "Relaxed fit jeans in dark blue denim")
- Price in Euros (e.g., "€ 154.99")
- Product images
- Size labels (28, 30, 32, etc.)

**Extraction approach:**
1. Take snapshot after scrolling
2. Look for product card elements
3. Extract brand, description, and price
4. Product links can be extracted from href attributes

**Key data points to capture:**
- `store_name`: "Global Brands Store"
- `brand`: Brand name (HUGO, BOSS, etc.)
- `product_name`: Combine brand + description
- `price_current`: Price in Euros (€)
- `price_usd`: Convert EUR to USD (approximate rate: €1 = $1.09)
- `sizes_available`: Size shown in UK/USA format
- `url`: Extract href from product card
- `in_stock`: Assume in stock if displayed after filter

### Special Considerations

**Currency conversion:**
- All prices are in Euros (€)
- Provide USD conversion for comparison: multiply EUR by ~1.09
- Example: €125.00 ≈ $136.25 USD
- Note exchange rate in output

**Size selection challenges:**
- Multiple "30" text elements on page (price ranges, size filters, etc.)
- Using `agent-browser find text "30" click` fails with strict mode violation
- **Solution**: Use JavaScript eval to target specific checkbox
- Alternative: Use CSS selectors to target the size filter section specifically

**Size format:**
- Uses UK/USA sizing (28, 30, 32, 34, 36)
- Does not use inseam (no 30x30 format)
- Standard European sizing approach

**Brand importance:**
- Designer brands are the main selling point
- Always include brand name prominently in results
- BOSS and HUGO are premium brands worth highlighting

**International shipping:**
- European retailer - may have higher shipping costs to US
- Mention this limitation when presenting results
- Delivery times may be longer than US retailers

**Product display:**
- Shows model wearing jeans
- Color swatches available for some products
- "New" badges for recent arrivals
- Sale badges (e.g., "-20%") for discounted items

**Common issues and solutions:**
- **Multiple "30" matches**: Use JavaScript eval with specific selector
- **Checkbox not clicking**: Target input element directly, not label
- **Products not loading**: Scroll incrementally (400-600px at a time)
- **Filter not applying**: Wait 2000ms after clicking size

---

## Common Patterns Across Both Stores

### General Automation Best Practices

**1. Wait times:**
- After navigation: 3000ms minimum
- After clicking filters: 1500-2500ms
- After scrolling: 1500-2000ms
- Between actions: 1000ms minimum

**2. Snapshot strategy:**
- Always take fresh snapshot after navigation or filter changes
- Use `-i` flag for interactive elements only (faster)
- Use `--json` flag for machine-readable output
- Parse JSON to find specific refs by name or role

**3. Scrolling for lazy-loaded content:**
```bash
# Standard scroll pattern
agent-browser scroll down 500-600
agent-browser wait 2000
# Repeat 3-4 times for 20-30 products
```

**4. Modal/overlay handling:**
```bash
agent-browser press Escape
agent-browser wait 1000
```

**5. Finding elements by name/role:**
```bash
# Example: Find Size button
agent-browser snapshot -i --json 2>/dev/null | jq -r '.data.refs | to_entries[] | select(.value.name == "Size") | "\(.key)"'
```

### Error Prevention

**Multi-turn debugging issues we solved:**

1. **"Element is blocked by another element"**
   - Solution: Press Escape to close modals before clicking
   - Wait 1000ms after Escape

2. **"Strict mode violation: resolved to X elements"**
   - Solution: Don't use generic text like "30" with `find text` command
   - Use specific selectors or JavaScript eval

3. **"Timeout waiting for networkidle"**
   - Solution: Skip networkidle wait, use fixed time waits instead
   - 3000ms is reliable for both stores

4. **Refs not found after filter change**
   - Solution: Always retake snapshot after clicking filters
   - Refs change when DOM updates

5. **Size not applying**
   - Solution: Wait longer (2500ms) after clicking size checkbox
   - Verify with screenshot before proceeding

### Data Quality Checks

Before presenting results to user:
- ✅ Verify price is numeric and reasonable
- ✅ Check product name is not empty or truncated
- ✅ Confirm size matches user request
- ✅ Ensure URLs are complete and valid
- ✅ For Global Brands Store: Convert EUR to USD
- ✅ Include stock status if available
- ✅ Add ratings/reviews if available (Target)

### Output Format

Present results in this order:
1. Store name
2. Brand + Product name
3. Price (with currency)
4. Size confirmation
5. Additional details (rating, reviews, stock)
6. Direct link
7. Brief value proposition

**Example:**
```
1. Target - Wrangler Men's Relaxed Fit Straight Jeans
   $29.99
   Size 30x30 IN STOCK
   Rating: 4.8★ (90 reviews)
   → https://www.target.com/...
   Why: Unbeatable value - classic Wrangler quality
```

---

## Troubleshooting Quick Reference

| Issue | Store | Solution |
|-------|-------|----------|
| Modal blocking clicks | Target | `agent-browser press Escape && wait 1000` |
| Size filter not opening | Both | Increase wait to 2000ms after click |
| Multiple "30" matches | Global Brands | Use JavaScript eval with specific selector |
| Products not loading | Both | Scroll incrementally, wait 2000ms between scrolls |
| Refs not found | Both | Retake snapshot after DOM changes |
| Page blank/loading | Both | Wait 3000ms after navigation |
| Filter not applying | Target | Wait 2500ms after size checkbox click |

---

## Testing Checklist

Before deploying changes, verify:
- [ ] Target URL loads without "Access Denied"
- [ ] Global Brands Store URL loads without blocking
- [ ] Size filter can be clicked on both stores
- [ ] Size 30 can be selected on both stores
- [ ] Products load after filtering
- [ ] Can extract product names and prices
- [ ] Scrolling loads additional products
- [ ] No multi-turn debugging required
- [ ] First-try success on both stores


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "am-will",
  "slug": "get-you-some-britches",
  "displayName": "Get You Some Britches",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1768851885145,
    "commit": "https://github.com/clawdbot/skills/commit/040284abcf653ef5e4e8a278ebe03d27bdb1926e"
  },
  "history": []
}
```

### scripts/aggregate_results.py

```python
#!/usr/bin/env python3
"""
Aggregate and rank pants search results from multiple retailers.

This script compiles product data from multiple retailers and ranks them
according to value optimization algorithms considering budget, size availability,
discount percentage, and quality indicators.
"""

import json
import sys
from typing import List, Dict, Any
from dataclasses import dataclass, asdict


@dataclass
class PantsProduct:
    """Standardized pants product data structure."""
    store_name: str
    product_name: str
    price_current: float
    url: str
    sizes_available: List[str]
    in_stock: bool
    price_original: float = None
    discount_percent: int = None
    fabric_composition: str = None
    fit_type: str = None
    color: str = None
    image_url: str = None

    def calculate_discount(self) -> int:
        """Calculate discount percentage if not already set."""
        if self.discount_percent is None and self.price_original:
            discount = ((self.price_original - self.price_current) / self.price_original) * 100
            self.discount_percent = round(discount)
        return self.discount_percent or 0

    def get_value_score(self, user_budget: float, premium_brands: List[str]) -> float:
        """
        Calculate value score for ranking.

        Higher score = better value proposition.

        Factors:
        - Budget compliance (critical)
        - Size availability (critical)
        - Discount percentage (higher is better)
        - Price competitiveness (lower price = higher score within budget)
        - Premium brand bonus
        """
        # Must be in budget and in stock
        if self.price_current > user_budget or not self.in_stock:
            return 0.0

        score = 100.0  # Base score

        # Discount bonus (up to 30 points for 50%+ discount)
        discount = self.calculate_discount()
        score += min(discount * 0.6, 30)

        # Price competitiveness (up to 30 points for being under budget)
        budget_utilization = self.price_current / user_budget
        if budget_utilization <= 0.5:  # 50% under budget
            score += 30
        elif budget_utilization <= 0.75:  # 25% under budget
            score += 20
        elif budget_utilization <= 0.9:  # 10% under budget
            score += 10

        # Premium brand bonus (up to 20 points)
        is_premium = any(brand.lower() in self.product_name.lower() or
                        brand.lower() in self.store_name.lower()
                        for brand in premium_brands)
        if is_premium:
            score += 20

        # Store credibility bonus
        store_bonus = {
            "Levi's": 15,
            "Nordstrom Rack": 12,
            "Bonobos": 12,
            "Old Navy": 8,
            "H&M": 5,
            "Marshall's": 10
        }
        score += store_bonus.get(self.store_name, 5)

        return score


def load_results(filepath: str = None) -> List[PantsProduct]:
    """Load product results from JSON file or stdin."""
    if filepath:
        with open(filepath, 'r') as f:
            data = json.load(f)
    else:
        data = json.load(sys.stdin)

    products = []
    for item in data.get('products', []):
        try:
            products.append(PantsProduct(**item))
        except TypeError as e:
            print(f"Warning: Skipping malformed product: {e}", file=sys.stderr)
            continue

    return products


def filter_and_rank(
    products: List[PantsProduct],
    user_budget: float,
    user_size: str = None,
    max_results: int = 15
) -> List[PantsProduct]:
    """
    Filter products by budget and size, then rank by value score.

    Args:
        products: List of product objects
        user_budget: Maximum budget in USD
        user_size: Required size (e.g., "32x30"). If None, include all.
        max_results: Maximum number of results to return

    Returns:
        Ranked list of products (best value first)
    """
    # Premium brands for scoring bonus
    premium_brands = [
        "Bonobos", "Levi's", "Calvin Klein", "DKNY", "Theory",
        "Hugo Boss", "J.Crew", "Brooks Brothers", "Banana Republic"
    ]

    # Filter by budget
    filtered = [p for p in products if p.price_current <= user_budget]

    # Filter by size if specified
    if user_size:
        filtered = [p for p in filtered if p.in_stock and user_size in p.sizes_available]

    # Calculate value scores
    for product in filtered:
        product.value_score = product.get_value_score(user_budget, premium_brands)

    # Sort by value score (descending)
    ranked = sorted(filtered, key=lambda p: p.value_score, reverse=True)

    return ranked[:max_results]


def format_output(products: List[PantsProduct], include_reasoning: bool = True) -> str:
    """
    Format ranked products for display.

    Args:
        products: Ranked list of products
        include_reasoning: Include "Why" recommendations

    Returns:
        Formatted string ready for display
    """
    if not products:
        return "No pants found matching your criteria.\n\nSuggestions:\n- Increase your budget\n- Try a different size\n- Check back later for new inventory"

    output = ["TOP PANTS ACQUISITION OPPORTUNITIES\n"]

    for i, product in enumerate(products, 1):
        # Header: Rank and product name
        output.append(f"{i}. {product.store_name} - {product.product_name}")

        # Price info with discount if applicable
        if product.price_original and product.calculate_discount() > 0:
            output.append(
                f"   ${product.price_current:.2f} "
                f"(Originally ${product.price_original:.2f}, "
                f"{product.calculate_discount()}% off)"
            )
        else:
            output.append(f"   ${product.price_current:.2f}")

        # Stock status
        if product.in_stock:
            output.append(f"   ✓ IN STOCK")
        else:
            output.append(f"   ✗ OUT OF STOCK")

        # Fabric info if available
        if product.fabric_composition:
            output.append(f"   Fabric: {product.fabric_composition}")

        # Fit info if available
        if product.fit_type:
            output.append(f"   Fit: {product.fit_type}")

        # URL
        output.append(f"   → {product.url}")

        # Reasoning (why this product)
        if include_reasoning:
            reason = generate_recommendation_reason(product, i)
            output.append(f"   Why: {reason}")

        output.append("")  # Blank line between products

    return "\n".join(output)


def generate_recommendation_reason(product: PantsProduct, rank: int) -> str:
    """Generate contextual recommendation reason for a product."""
    reasons = []

    discount = product.calculate_discount()

    if rank == 1:
        if discount >= 30:
            reasons.append(f"Outstanding {discount}% discount")
        if product.price_current < 40:
            reasons.append("Exceptional value")
        if any(brand in product.product_name.lower() for brand in ["bonobos", "levi's"]):
            reasons.append("Premium brand at competitive price")
        if not reasons:
            reasons.append("Best overall value in search results")

    elif rank <= 3:
        if discount >= 25:
            reasons.append(f"Strong {discount}% discount")
        if "stretch" in product.product_name.lower() or "flex" in product.product_name.lower():
            reasons.append("Comfort features")
        if product.store_name == "Nordstrom Rack":
            reasons.append("Designer quality at outlet pricing")

    else:
        if discount > 0:
            reasons.append(f"{discount}% off")
        if product.store_name == "Levi's":
            reasons.append("Premium denim quality")
        if product.price_current < 35:
            reasons.append("Budget-friendly option")

    return "; ".join(reasons) if reasons else "Solid option meeting your criteria"


def main():
    """Main execution function."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Aggregate and rank pants search results"
    )
    parser.add_argument(
        '--input', '-i',
        help='Input JSON file (default: stdin)',
        default=None
    )
    parser.add_argument(
        '--budget', '-b',
        type=float,
        required=True,
        help='Maximum budget in USD'
    )
    parser.add_argument(
        '--size', '-s',
        help='Required size (e.g., 32x30)',
        default=None
    )
    parser.add_argument(
        '--max-results', '-m',
        type=int,
        default=15,
        help='Maximum results to return (default: 15)'
    )
    parser.add_argument(
        '--json-output', '-j',
        action='store_true',
        help='Output as JSON instead of formatted text'
    )

    args = parser.parse_args()

    # Load products
    try:
        products = load_results(args.input)
    except Exception as e:
        print(f"Error loading results: {e}", file=sys.stderr)
        sys.exit(1)

    # Filter and rank
    ranked = filter_and_rank(
        products,
        args.budget,
        args.size,
        args.max_results
    )

    # Output
    if args.json_output:
        # JSON output for programmatic use
        output = [asdict(p) for p in ranked]
        print(json.dumps(output, indent=2))
    else:
        # Formatted text output for user display
        print(format_output(ranked, include_reasoning=True))


if __name__ == '__main__':
    main()
```

### scripts/size_converter.py

```python
#!/usr/bin/env python3
"""
Pants size conversion utilities for international sizing standards.

Handles conversions between US, EU, and UK pant sizing systems.
Primary use case: H&M uses EU sizing which needs conversion for US customers.
"""

from typing import Optional, Dict, Tuple


# Conversion mappings
US_TO_EU_WAIST: Dict[int, int] = {
    26: 36,
    27: 38,
    28: 38,
    29: 40,
    30: 40,
    31: 42,
    32: 44,
    33: 46,
    34: 48,
    36: 50,
    38: 52,
    40: 54,
    42: 56,
    44: 58,
}

EU_TO_US_WAIST: Dict[int, int] = {v: k for k, v in US_TO_EU_WAIST.items()}
# Handle duplicate EU sizes (map to middle US size)
EU_TO_US_WAIST.update({
    38: 28,
    40: 30,
})

US_TO_UK_WAIST: Dict[int, int] = {
    # US and UK waist sizes are generally the same for men's pants
    # Include mapping for completeness
    k: k for k in range(26, 46, 2)
}


class SizeConverter:
    """Utility class for converting pants sizes between US, EU, and UK standards."""

    @staticmethod
    def us_to_eu(us_waist: int) -> Optional[int]:
        """
        Convert US waist size to EU size.

        Args:
            us_waist: US waist size in inches (e.g., 32)

        Returns:
            EU waist size (e.g., 44) or None if no conversion available
        """
        return US_TO_EU_WAIST.get(us_waist)

    @staticmethod
    def eu_to_us(eu_waist: int) -> Optional[int]:
        """
        Convert EU waist size to US size.

        Args:
            eu_waist: EU waist size (e.g., 44)

        Returns:
            US waist size in inches (e.g., 32) or None if no conversion available
        """
        return EU_TO_US_WAIST.get(eu_waist)

    @staticmethod
    def us_to_uk(us_waist: int) -> int:
        """
        Convert US waist size to UK size.

        Note: US and UK men's waist sizes are typically the same.

        Args:
            us_waist: US waist size in inches

        Returns:
            UK waist size (same as US for men's pants)
        """
        return us_waist

    @staticmethod
    def parse_size_string(size_str: str) -> Optional[Tuple[int, Optional[int]]]:
        """
        Parse a size string into waist and inseam components.

        Handles formats like:
        - "32x30" -> (32, 30)
        - "32" -> (32, None)
        - "32W 30L" -> (32, 30)
        - "W32 L30" -> (32, 30)

        Args:
            size_str: Size string to parse

        Returns:
            Tuple of (waist, inseam) where inseam may be None
        """
        size_str = size_str.upper().replace(" ", "")

        # Format: 32x30
        if 'X' in size_str:
            parts = size_str.split('X')
            try:
                waist = int(parts[0])
                inseam = int(parts[1]) if len(parts) > 1 else None
                return (waist, inseam)
            except ValueError:
                return None

        # Format: 32W30L or W32L30
        if 'W' in size_str and 'L' in size_str:
            try:
                w_idx = size_str.index('W')
                l_idx = size_str.index('L')

                if w_idx < l_idx:
                    # 32W30L format
                    waist = int(size_str[:w_idx] if w_idx > 0 else size_str[w_idx+1:l_idx])
                    inseam = int(size_str[l_idx+1:])
                else:
                    # W32L30 format
                    waist = int(size_str[w_idx+1:l_idx])
                    inseam = int(size_str[l_idx+1:])

                return (waist, inseam)
            except (ValueError, IndexError):
                return None

        # Format: Just waist (32)
        try:
            waist = int(size_str)
            return (waist, None)
        except ValueError:
            return None

    @staticmethod
    def format_size(waist: int, inseam: Optional[int] = None, style: str = "us") -> str:
        """
        Format waist and inseam into standard size string.

        Args:
            waist: Waist size
            inseam: Inseam length (optional)
            style: Format style - "us" (32x30), "label" (32W 30L), or "waist_only" (32)

        Returns:
            Formatted size string
        """
        if style == "label":
            if inseam:
                return f"{waist}W {inseam}L"
            return f"{waist}W"
        elif style == "waist_only":
            return str(waist)
        else:  # "us" default
            if inseam:
                return f"{waist}x{inseam}"
            return str(waist)

    @staticmethod
    def convert_size_string(size_str: str, target_system: str) -> Optional[str]:
        """
        Convert a complete size string to a different sizing system.

        Args:
            size_str: Input size string (e.g., "32x30")
            target_system: Target system - "eu", "uk", or "us"

        Returns:
            Converted size string or None if conversion fails
        """
        parsed = SizeConverter.parse_size_string(size_str)
        if not parsed:
            return None

        waist, inseam = parsed

        if target_system.lower() == "eu":
            eu_waist = SizeConverter.us_to_eu(waist)
            if eu_waist is None:
                return None
            return SizeConverter.format_size(eu_waist, inseam, style="us")

        elif target_system.lower() == "uk":
            uk_waist = SizeConverter.us_to_uk(waist)
            return SizeConverter.format_size(uk_waist, inseam, style="us")

        elif target_system.lower() == "us":
            # Already in US, just format consistently
            return SizeConverter.format_size(waist, inseam, style="us")

        return None

    @staticmethod
    def get_eu_size_for_filtering(us_waist: int, inseam: Optional[int] = None) -> str:
        """
        Get EU size formatted for use in H&M filtering.

        Args:
            us_waist: US waist size
            inseam: Optional inseam length

        Returns:
            EU size string for filtering (e.g., "44" or "44x30")
        """
        eu_waist = SizeConverter.us_to_eu(us_waist)
        if eu_waist is None:
            raise ValueError(f"Cannot convert US size {us_waist} to EU")

        if inseam:
            return f"{eu_waist}x{inseam}"
        return str(eu_waist)

    @staticmethod
    def convert_hm_size_to_us(hm_size: str) -> Optional[str]:
        """
        Convert H&M size display to US size.

        H&M may show sizes as "44" (EU) which should convert to "32" (US).

        Args:
            hm_size: H&M size string (EU format)

        Returns:
            US size string or None if conversion fails
        """
        parsed = SizeConverter.parse_size_string(hm_size)
        if not parsed:
            return None

        waist, inseam = parsed

        # If waist is in EU range (typically 36-58), convert to US
        if waist >= 36:
            us_waist = SizeConverter.eu_to_us(waist)
            if us_waist:
                return SizeConverter.format_size(us_waist, inseam, style="us")

        # Otherwise assume already US
        return SizeConverter.format_size(waist, inseam, style="us")


def main():
    """CLI interface for size conversion."""
    import argparse
    import sys

    parser = argparse.ArgumentParser(description="Convert pants sizes between US, EU, and UK")
    parser.add_argument('size', help='Size to convert (e.g., 32, 32x30)')
    parser.add_argument(
        '--to',
        choices=['eu', 'us', 'uk'],
        required=True,
        help='Target sizing system'
    )
    parser.add_argument(
        '--from',
        dest='from_system',
        choices=['eu', 'us', 'uk'],
        default='us',
        help='Source sizing system (default: us)'
    )

    args = parser.parse_args()

    # Parse the input size
    parsed = SizeConverter.parse_size_string(args.size)
    if not parsed:
        print(f"Error: Could not parse size '{args.size}'", file=sys.stderr)
        sys.exit(1)

    waist, inseam = parsed

    # Convert waist based on source and target systems
    if args.from_system == 'us' and args.to == 'eu':
        converted_waist = SizeConverter.us_to_eu(waist)
    elif args.from_system == 'eu' and args.to == 'us':
        converted_waist = SizeConverter.eu_to_us(waist)
    elif args.from_system == 'us' and args.to == 'uk':
        converted_waist = SizeConverter.us_to_uk(waist)
    elif args.from_system == args.to:
        converted_waist = waist
    else:
        print(f"Error: Conversion from {args.from_system} to {args.to} not fully supported", file=sys.stderr)
        sys.exit(1)

    if converted_waist is None:
        print(f"Error: No conversion available for waist size {waist}", file=sys.stderr)
        sys.exit(1)

    # Format output
    result = SizeConverter.format_size(converted_waist, inseam, style="us")
    print(result)


if __name__ == '__main__':
    main()
```

