---
name: revenue-calculator
description: Projects revenue for OpenClaw sub-agent strategies (marketplace, subs, pay-per-task). Use for monetization estimates: input users/pricing/conversions → detailed annual/monthly projections, sensitivity analysis, break-even. Triggers: 'calculate revenue', 'project earnings', 'monetize skill/agent'.
---

# Revenue Calculator

## Workflow
1. **Gather Inputs**: Users/mo, price ($/user/task), conv rate (%), churn (%), costs (% compute).
2. **Select Strategy**: 1=API Sales, 2=Marketplace, 3=White-label, 4=Affiliates.
3. **Calculate**: Monthly/annual rev, net profit. Use scripts/revenue-calc.py for models.
4. **Output**: Table + sensitivity (e.g., +/-20% users) + next steps.
5. **Sensitivity**: Test scenarios (low/med/high).

## Quick Example
Input: Strategy 2, 100 users, $10/mo, 80% conv, 10% churn, 20% costs.
Output: Monthly $800, Annual $8,640 net.

## Strategies Pricing Defaults (ref/pricing-models.md)
- Sub: $9-99/mo
- Per-task: $0.01-1
- Usage: $0.001/token
- Affiliate: 5-20%

## Resources
### scripts/revenue-calc.py
Exec for precise calcs (input JSON → output JSON/table).

### references/pricing-models.md
Full tables/examples.

### assets/report-template.md
Copy for formatted outputs.

## [Additional Markdown]

### assets/report-template.md

# Revenue Projection Report

**Strategy**: {{strategy}}

**Inputs**: Users: {{users}}, Price: ${{price}}

**Results**:
- Monthly Gross: ${{monthly_gross}}
- Annual Net: ${{annual_net}}

**Next Steps**: Publish to ClawHub, test marketing.

### references/api_reference.md

# Reference Documentation for Revenue Calculator

This is a placeholder for detailed reference documentation.
Replace with actual reference content or delete if not needed.

Example real reference docs from other skills:
- product-management/references/communication.md - Comprehensive guide for status updates
- product-management/references/context_building.md - Deep-dive on gathering context
- bigquery/references/ - API references and query examples

## When Reference Docs Are Useful

Reference docs are ideal for:
- Comprehensive API documentation
- Detailed workflow guides
- Complex multi-step processes
- Information too lengthy for main SKILL.md
- Content that's only needed for specific use cases

## Structure Suggestions

### API Reference Example
- Overview
- Authentication
- Endpoints with examples
- Error codes
- Rate limits

### Workflow Guide Example
- Prerequisites
- Step-by-step instructions
- Common patterns
- Troubleshooting
- Best practices

### references/pricing-models.md

# Pricing Models Reference

| Model | Range | Examples |
|-------|--------|----------|
| Subscription | $9-99/mo | Zapier $20-799 |
| Pay-per-task | $0.01-1 | Apify |
| Usage | $0.001/token | OpenAI |
| Affiliate | 5-20% | Amazon |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "twood2024",
  "slug": "revenue-calculator",
  "displayName": "Revenue Calculator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770560734196,
    "commit": "https://github.com/openclaw/skills/commit/0c60da10d3e0fec0ce4cd5c62c10ecf933f98b17"
  },
  "history": []
}
```

### assets/example_asset.txt

```text
# Example Asset File

This placeholder represents where asset files would be stored.
Replace with actual asset files (templates, images, fonts, etc.) or delete if not needed.

Asset files are NOT intended to be loaded into context, but rather used within
the output Codex produces.

Example asset files from other skills:
- Brand guidelines: logo.png, slides_template.pptx
- Frontend builder: hello-world/ directory with HTML/React boilerplate
- Typography: custom-font.ttf, font-family.woff2
- Data: sample_data.csv, test_dataset.json

## Common Asset Types

- Templates: .pptx, .docx, boilerplate directories
- Images: .png, .jpg, .svg, .gif
- Fonts: .ttf, .otf, .woff, .woff2
- Boilerplate code: Project directories, starter files
- Icons: .ico, .svg
- Data files: .csv, .json, .xml, .yaml

Note: This is a text placeholder. Actual assets can be any file type.
```

### scripts/example.py

```python
#!/usr/bin/env python3
"""
Example helper script for revenue-calculator

This is a placeholder script that can be executed directly.
Replace with actual implementation or delete if not needed.

Example real scripts from other skills:
- pdf/scripts/fill_fillable_fields.py - Fills PDF form fields
- pdf/scripts/convert_pdf_to_images.py - Converts PDF pages to images
"""

def main():
    print("This is an example script for revenue-calculator")
    # TODO: Add actual script logic here
    # This could be data processing, file conversion, API calls, etc.

if __name__ == "__main__":
    main()
```

### scripts/revenue-calc.py

```python
#!/usr/bin/env python3
import sys
import json

def calculate_revenue(strategy, users, price, conv=0.8, churn=0.1, costs=0.2):
    monthly_gross = users * price * conv
    annual_gross = monthly_gross * 12
    annual_net = annual_gross * (1 - churn) * (1 - costs)
    return {
        'strategy': strategy,
        'monthly_gross': round(monthly_gross, 2),
        'annual_gross': round(annual_gross, 2),
        'annual_net': round(annual_net, 2),
        'break_even_users': round(price * conv * 12 * (1 - costs) / price, 0)  # Simplified
    }

if __name__ == '__main__':
    data = json.loads(sys.argv[1]) if len(sys.argv) > 1 else {'strategy':2, 'users':100, 'price':10}
    result = calculate_revenue(**data)
    print(json.dumps(result, indent=2))
```

