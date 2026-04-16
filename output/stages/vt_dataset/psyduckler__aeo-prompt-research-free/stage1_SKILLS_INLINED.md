---
name: aeo-prompt-research-free
description: >
  Discover which AI prompts and topics matter for a brand's Answer Engine Optimization (AEO)
  using only free tools. Crawls a website, analyzes the brand's positioning, generates prioritized
  prompts people ask AI assistants, and audits existing content coverage — all without paid APIs.
  Use when a user wants to: find what questions people ask AI about their industry, discover AEO
  opportunities, research prompts for content creation, audit a site's AI visibility, or build
  an AEO content strategy. No API keys required — uses web_fetch, web_search (free tier), and
  LLM reasoning only.
---

# AEO Prompt Research (Free)

> **Source:** [github.com/psyduckler/aeo-skills](https://github.com/psyduckler/aeo-skills/tree/main/aeo-prompt-research-free)
> **Part of:** [AEO Skills Suite](https://github.com/psyduckler/aeo-skills) — Prompt Research → [Content](https://github.com/psyduckler/aeo-skills/tree/main/aeo-content-free) → [Analytics](https://github.com/psyduckler/aeo-skills/tree/main/aeo-analytics-free)

Discover which prompts and topics matter for a brand's AI visibility — using zero paid APIs.

## Requirements

- `web_fetch` — crawl the target site
- `web_search` — Brave Search free tier (optional but recommended)
- LLM reasoning — the agent's own model does the heavy lifting

No API keys, no paid tools, no accounts needed.

## Workflow

### Input

The user provides:
- **Domain URL** (required) — e.g. `clearscope.io`
- **Niche/category** (optional) — e.g. "SEO software for content teams"
- **Competitors** (optional) — e.g. "Surfer SEO, MarketMuse, Frase"

### Step 1: Crawl the Site

Use `web_fetch` on key pages to understand the brand:

```
Pages to fetch (try each, skip 404s):
- / (homepage)
- /about or /about-us
- /pricing
- /products or /features or /services
- /blog (index only)
```

Alternatively, run `scripts/crawl_site.sh <domain>` for a batch crawl.

Extract from crawled content:
- Core product/service offering
- Target audience (industry, company size, persona)
- Key differentiators / value props
- Competitor mentions
- Content themes from blog titles

### Step 2: Discover the Topic Universe

Using the brand understanding, brainstorm topic categories. For methodology and category types, read `references/aeo-methodology.md`.

Core prompt categories to generate:
1. Problem-aware — "How do I solve [problem]?"
2. Solution-aware — "What tools exist for [category]?"
3. Comparison — "[Brand] vs [competitor]"
4. Best-of — "Best [category] for [use case]"
5. How-to — "How to [task the product helps with]"
6. Evaluation — "Is [brand] good for [need]?"
7. Industry — "[Industry] trends / best practices"

### Step 3: Generate Prompts

For each category, generate 5-15 specific prompts people would actually ask an AI assistant.

Guidelines:
- Write naturally — how people talk to ChatGPT, not how they Google
- Be specific — include context (company size, industry, use case)
- Vary intent — research, comparison, how-to, buying decision
- Avoid jargon-heavy or unrealistic prompts

### Step 4: Prioritize

Score each prompt (1-5) on:
- **Relevance** — How closely tied to the brand's core offering?
- **Volume potential** — How many people likely ask this?
- **Winability** — Can this brand realistically be the best answer?
- **Intent value** — Does this indicate buying/conversion intent?

Formula: `Priority = (Relevance × 2 + Volume + Winability + Intent) / 5`

Sort into Tier 1 (≥3.5), Tier 2 (2.5-3.4), Tier 3 (<2.5).

### Step 5: Audit Existing Coverage

For Tier 1 prompts, use `web_search` with `site:domain.com [topic keywords]` to check if content already exists.

Rate coverage:
- **Strong** — Dedicated page directly answers the prompt
- **Partial** — Related content exists but doesn't fully address it
- **None** — No relevant content found

### Step 6: Deliver Results

Output a structured report with:
1. Brand summary (2-3 sentences)
2. Prioritized prompt list with scores and coverage status
3. Content gap analysis (high-priority prompts with no coverage)
4. Top 5 recommended content pieces to create first

Use the output format from `references/aeo-methodology.md`.

## Tips for Better Results

- If `web_search` is unavailable, the skill still works — just skip the coverage audit or have the user manually check
- For competitor analysis, crawl competitor sites too and compare topic coverage
- Re-run quarterly — AI prompt trends shift as models and user behavior evolve
- The agent's own knowledge of the industry is a valid research input — use it

## [Additional Markdown]

### references/aeo-methodology.md

# AEO Prompt Research Methodology

## What is AEO?

Answer Engine Optimization (AEO) ensures a brand's website gets cited by AI assistants (ChatGPT, Gemini, Perplexity, Claude) when users ask questions in the brand's domain. Unlike SEO (optimizing for search engine rankings), AEO optimizes for being the *source* that AI models reference in their answers.

## Why Prompts, Not Keywords?

People talk to AI differently than they search Google:
- Google: "best crm small business"
- AI: "What's the best CRM for a 10-person startup that needs email integration?"

AEO research discovers these *conversational prompts* — the actual questions people ask AI — and identifies which ones matter for a given brand.

## The Research Process

### Phase 1: Brand Understanding

Crawl the target website to extract:
- **Core offerings** — Products, services, features
- **Target audience** — Who they serve (industry, company size, persona)
- **Value propositions** — What differentiates them
- **Content themes** — What they already write about
- **Competitors** — Who they mention or compete against

Sources: Homepage, about page, product/pricing pages, blog index, meta descriptions.

### Phase 2: Topic Universe Generation

From the brand understanding, generate the *topic universe* — all categories of questions someone might ask an AI that could lead to this brand.

Categories to explore:
1. **Problem-aware prompts** — "How do I solve [problem brand solves]?"
2. **Solution-aware prompts** — "What tools exist for [category]?"
3. **Comparison prompts** — "Compare [brand] vs [competitor]"
4. **Best-of prompts** — "Best [product category] for [use case]"
5. **How-to prompts** — "How to [task brand's product helps with]"
6. **Evaluation prompts** — "Is [brand] good for [specific need]?"
7. **Industry prompts** — "[Industry] trends/best practices"

### Phase 3: Prompt Generation

For each topic category, generate specific prompts a real person would ask an AI assistant. Prompts should be:
- **Natural** — Written how people actually talk to AI
- **Specific** — Include context (company size, industry, use case)
- **Varied** — Cover different intents (research, comparison, how-to, evaluation)
- **Realistic** — Things people actually need answers to

Generate 5-15 prompts per category, then deduplicate and merge similar ones.

### Phase 4: Prioritization

Score each prompt on:
1. **Relevance** (1-5) — How closely does this relate to the brand's core offering?
2. **Volume potential** (1-5) — How likely are many people asking this?
3. **Winability** (1-5) — Can the brand realistically be the best answer?
4. **Intent value** (1-5) — Does this prompt indicate buying/conversion intent?

Priority = (Relevance × 2 + Volume + Winability + Intent) / 5

### Phase 5: Current Coverage Audit

For the top-priority prompts, check:
- Does the brand's website already have content addressing this prompt?
- How well does existing content answer the specific question?
- What gaps exist between the prompt and available content?

Use `site:domain.com [topic]` searches to find existing content.

## Output Format

The final deliverable should include:

```markdown
## AEO Prompt Research: [Brand Name]

### Brand Summary
[2-3 sentence summary of what the brand does and who they serve]

### Priority Prompts

#### Tier 1 (High Priority)
| Prompt | Category | Score | Existing Coverage |
|--------|----------|-------|-------------------|
| "What's the best..." | Best-of | 4.2 | None |

#### Tier 2 (Medium Priority)
[...]

#### Tier 3 (Low Priority / Monitor)
[...]

### Content Gap Analysis
[Which high-priority prompts have no existing content]

### Recommended Next Steps
[Top 3-5 content pieces to create first]
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "psyduckler",
  "slug": "aeo-prompt-research-free",
  "displayName": "AEO Prompt Research (Free)",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771171444760,
    "commit": "https://github.com/openclaw/skills/commit/62e60a2de69b34e501aae72ddd83e309f07b0c8c"
  },
  "history": []
}
```

### scripts/crawl_site.sh

```shell
#!/usr/bin/env bash
# Crawl key pages of a website and output combined text for analysis.
# Usage: ./crawl_site.sh <domain> [output_file]
# Requires: curl
# Outputs markdown-formatted content from homepage, about, pricing, and blog pages.

set -euo pipefail

DOMAIN="${1:?Usage: crawl_site.sh <domain> [output_file]}"
OUTPUT="${2:-/dev/stdout}"

# Normalize domain — strip protocol and trailing slash
DOMAIN="${DOMAIN#https://}"
DOMAIN="${DOMAIN#http://}"
DOMAIN="${DOMAIN%/}"

BASE="https://${DOMAIN}"

# Common pages to crawl
PAGES=(
  "/"
  "/about"
  "/about-us"
  "/pricing"
  "/products"
  "/services"
  "/features"
  "/blog"
  "/resources"
)

echo "# Site Crawl: ${DOMAIN}" > "$OUTPUT"
echo "" >> "$OUTPUT"
echo "Crawled at: $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$OUTPUT"
echo "" >> "$OUTPUT"

for path in "${PAGES[@]}"; do
  url="${BASE}${path}"
  status=$(curl -s -o /dev/null -w "%{http_code}" -L --max-time 10 "$url" 2>/dev/null || echo "000")
  
  if [ "$status" = "200" ]; then
    echo "## ${url}" >> "$OUTPUT"
    echo "" >> "$OUTPUT"
    # Extract text content, strip HTML tags, collapse whitespace
    curl -sL --max-time 15 "$url" 2>/dev/null \
      | sed 's/<script[^>]*>.*<\/script>//g' \
      | sed 's/<style[^>]*>.*<\/style>//g' \
      | sed 's/<[^>]*>//g' \
      | sed 's/&nbsp;/ /g; s/&amp;/\&/g; s/&lt;/</g; s/&gt;/>/g' \
      | tr -s '[:space:]' '\n' \
      | head -200 \
      >> "$OUTPUT"
    echo "" >> "$OUTPUT"
    echo "---" >> "$OUTPUT"
    echo "" >> "$OUTPUT"
  fi
done

echo "Crawl complete." >> "$OUTPUT"
```

