---
name: geo-content-optimizer
description: 'Use when the user asks to "optimize for AI", "get cited by ChatGPT", "AI optimization", "appear in AI answers", "GEO optimization", "get cited by AI", "show up in ChatGPT answers", "AI does not mention my brand", or "make content AI-quotable". Optimizes content for Generative Engine Optimization (GEO) to increase chances of being cited by AI systems like ChatGPT, Claude, Perplexity, and Google AI Overviews. Makes content AI-friendly while maintaining SEO value. For SEO-focused writing, see seo-content-writer. For entity and brand presence, see entity-optimizer.'
license: Apache-2.0
metadata:
  author: aaron-he-zhu
  version: "2.0.0"
  geo-relevance: "high"
  tags:
    - geo
    - ai optimization
    - ai citations
    - chatgpt
    - perplexity
    - google ai overviews
    - generative engine optimization
    - llm optimization
  triggers:
    - "optimize for AI"
    - "get cited by ChatGPT"
    - "AI optimization"
    - "appear in AI answers"
    - "GEO optimization"
    - "AI-friendly content"
    - "LLM citations"
    - "get cited by AI"
    - "show up in ChatGPT answers"
    - "AI doesn't mention my brand"
    - "make content AI-quotable"
---

# GEO Content Optimizer


> **[SEO & GEO Skills Library](https://skills.sh/aaron-he-zhu/seo-geo-claude-skills)** · 20 skills for SEO + GEO · Install all: `npx skills add aaron-he-zhu/seo-geo-claude-skills`

<details>
<summary>Browse all 20 skills</summary>

**Research** · [keyword-research](../../research/keyword-research/) · [competitor-analysis](../../research/competitor-analysis/) · [serp-analysis](../../research/serp-analysis/) · [content-gap-analysis](../../research/content-gap-analysis/)

**Build** · [seo-content-writer](../seo-content-writer/) · **geo-content-optimizer** · [meta-tags-optimizer](../meta-tags-optimizer/) · [schema-markup-generator](../schema-markup-generator/)

**Optimize** · [on-page-seo-auditor](../../optimize/on-page-seo-auditor/) · [technical-seo-checker](../../optimize/technical-seo-checker/) · [internal-linking-optimizer](../../optimize/internal-linking-optimizer/) · [content-refresher](../../optimize/content-refresher/)

**Monitor** · [rank-tracker](../../monitor/rank-tracker/) · [backlink-analyzer](../../monitor/backlink-analyzer/) · [performance-reporter](../../monitor/performance-reporter/) · [alert-manager](../../monitor/alert-manager/)

**Cross-cutting** · [content-quality-auditor](../../cross-cutting/content-quality-auditor/) · [domain-authority-auditor](../../cross-cutting/domain-authority-auditor/) · [entity-optimizer](../../cross-cutting/entity-optimizer/) · [memory-management](../../cross-cutting/memory-management/)

</details>

This skill optimizes content to appear in AI-generated responses. As AI systems increasingly answer user queries directly, getting cited by these systems becomes crucial for visibility.

## When to Use This Skill

- Optimizing existing content for AI citations
- Creating new content designed for both SEO and GEO
- Improving chances of appearing in AI Overviews
- Making content more quotable by AI systems
- Adding authority signals that AI systems trust
- Structuring content for AI comprehension
- Competing for visibility in the AI-first search era

## What This Skill Does

1. **Citation Optimization**: Makes content more likely to be quoted by AI
2. **Structure Enhancement**: Formats content for AI comprehension
3. **Authority Building**: Adds signals that AI systems trust
4. **Factual Enhancement**: Improves accuracy and verifiability
5. **Quote Creation**: Creates memorable, citeable statements
6. **Source Attribution**: Adds proper citations that AI can verify
7. **GEO Scoring**: Evaluates content's AI-friendliness

## How to Use

### Optimize Existing Content

```
Optimize this content for GEO/AI citations: [content or URL]
```

```
Make this article more likely to be cited by AI systems
```

### Create GEO-Optimized Content

```
Write content about [topic] optimized for both SEO and GEO
```

### GEO Audit

```
Audit this content for GEO readiness and suggest improvements
```

## Data Sources

> See [CONNECTORS.md](../../CONNECTORS.md) for tool category placeholders.

**With ~~AI monitor + ~~SEO tool connected:**
Automatically pull AI citation patterns (which content is being cited by ChatGPT, Claude, Perplexity), current AI visibility scores, competitor citation frequency, and AI Overview appearance tracking.

**With manual data only:**
Ask the user to provide:
1. Target queries where they want AI citations
2. Current content URL or full content text
3. Any known instances where competitors are being cited by AI

Proceed with the full workflow using provided data. Note in the output which metrics are from automated collection vs. user-provided data.

## Instructions

When a user requests GEO optimization:

1. **Load CORE-EEAT GEO-First Optimization Targets**

   Before optimizing, load GEO-critical items from the [CORE-EEAT Benchmark](../../references/core-eeat-benchmark.md):

   ```markdown
   ### CORE-EEAT GEO-First Targets

   These items have the highest impact on AI engine citation. Use as optimization checklist:

   **Top 6 Priority Items**:
   | Rank | ID | Standard | Why It Matters |
   |------|----|----------|---------------|
   | 1 | C02 | Direct Answer in first 150 words | All engines extract from first paragraph |
   | 2 | C09 | Structured FAQ with Schema | Directly matches AI follow-up queries |
   | 3 | O03 | Data in tables, not prose | Most extractable structured format |
   | 4 | O05 | JSON-LD Schema Markup | Helps AI understand content type |
   | 5 | E01 | Original first-party data | AI prefers exclusive, verifiable sources |
   | 6 | O02 | Key Takeaways / Summary Box | First choice for AI summary citations |

   **All GEO-First Items** (optimize for all when possible):
   C02, C04, C05, C07, C08, C09 | O02, O03, O04, O05, O06, O09
   R01, R02, R03, R04, R05, R07, R09 | E01, E02, E03, E04, E06, E08, E09, E10
   Exp10 | Ept05, Ept08 | A08

   **AI Engine Preferences**:
   | Engine | Priority Items |
   |--------|----------------|
   | Google AI Overview | C02, O03, O05, C09 |
   | ChatGPT Browse | C02, R01, R02, E01 |
   | Perplexity AI | E01, R03, R05, Ept05 |
   | Claude | R04, Ept08, Exp10, R03 |

   _Full benchmark: [references/core-eeat-benchmark.md](../../references/core-eeat-benchmark.md)_
   ```

2. **Understand GEO Fundamentals**

   ```markdown
   ### How AI Systems Select Content to Cite
   
   AI systems prioritize content that is:
   
   **Authoritative**
   - From recognized experts or trusted sources
   - Contains proper citations and references
   - Shows expertise signals (author credentials, original research)
   
   **Accurate**
   - Factually correct and verifiable
   - Up-to-date information
   - Consistent with consensus knowledge
   
   **Clear**
   - Well-structured and organized
   - Contains clear definitions and explanations
   - Uses unambiguous language
   
   **Quotable**
   - Has standalone statements that answer questions
   - Contains specific facts, statistics, and data
   - Includes memorable, concise explanations
   ```

3. **Analyze Current Content**

   ```markdown
   ## GEO Analysis: [Content Title]
   
   ### Current State Assessment
   
   | GEO Factor | Current Score (1-10) | Notes |
   |------------|---------------------|-------|
   | Clear definitions | [X] | [notes] |
   | Quotable statements | [X] | [notes] |
   | Factual density | [X] | [notes] |
   | Source citations | [X] | [notes] |
   | Q&A format | [X] | [notes] |
   | Authority signals | [X] | [notes] |
   | Content freshness | [X] | [notes] |
   | Structure clarity | [X] | [notes] |
   | **GEO Readiness** | **[avg]/10** | **Average across factors** |
   
   **Primary Weaknesses**:
   1. [Weakness 1]
   2. [Weakness 2]
   3. [Weakness 3]
   
   **Quick Wins**:
   1. [Quick improvement 1]
   2. [Quick improvement 2]
   ```

4. **Optimize for Clear Definitions**

   AI systems love clear, quotable definitions.

   ```markdown
   ### Definition Optimization
   
   **Before** (Weak for GEO):
   > SEO is really important for businesses and involves various 
   > techniques to improve visibility online through search engines.
   
   **After** (Strong for GEO):
   > **Search Engine Optimization (SEO)** is the practice of optimizing 
   > websites and content to rank higher in search engine results pages 
   > (SERPs), increasing organic traffic and visibility.
   
   **Definition Template**:
   "[Term] is [clear category/classification] that [primary function/purpose], 
   [key characteristic or benefit]."
   
   **Checklist for GEO-Optimized Definitions**:
   - [ ] Starts with the term being defined
   - [ ] Provides clear category (what type of thing it is)
   - [ ] Explains primary function or purpose
   - [ ] Uses precise, unambiguous language
   - [ ] Can stand alone as a complete answer
   - [ ] Is 25-50 words for optimal citation length
   ```

5. **Create Quotable Statements**

   ```markdown
   ### Quotable Statement Optimization
   
   AI systems cite specific, standalone statements. Transform vague 
   content into quotable facts.
   
   **Weak (Not quotable)**:
   > Email marketing is pretty effective and lots of companies use it.
   
   **Strong (Quotable)**:
   > Email marketing delivers an average ROI of $42 for every $1 spent, 
   > making it one of the highest-performing digital marketing channels.
   
   **Types of Quotable Statements**:
   
   1. **Statistics**
      - Include specific numbers
      - Cite the source
      - Add context (timeframe, comparison)
      
      Example: "According to [Source], [specific statistic] as of [date]."
   
   2. **Facts**
      - Verifiable information
      - Unambiguous language
      - Authoritative source
      
      Example: "[Subject] was [fact], according to [authoritative source]."
   
   3. **Definitions** (covered above)
   
   4. **Comparisons**
      - Clear comparison structure
      - Specific differentiators
      
      Example: "Unlike [A], [B] [specific difference], which means [implication]."
   
   5. **How-to Steps**
      - Numbered, clear steps
      - Action-oriented language
      
      Example: "To [achieve goal], [step 1], then [step 2], and finally [step 3]."
   ```

6. **Add Authority Signals**

   ```markdown
   ### Authority Signal Enhancement
   
   **Expert Attribution**
   
   Add expert quotes and credentials:
   
   > "AI will transform how we search for information," says Dr. Jane Smith, 
   > AI Research Director at Stanford University.
   
   **Source Citations**
   
   Properly cite sources that AI can verify:
   
   Before:
   > Studies show that most people prefer video content.
   
   After:
   > According to Wyzowl's 2024 Video Marketing Statistics report, 
   > 91% of consumers want to see more online video content from brands.
   
   **Authority Elements to Add**:
   - [ ] Author byline with credentials
   - [ ] Expert quotes with attribution
   - [ ] Citations to peer-reviewed research
   - [ ] References to recognized authorities
   - [ ] Original data or research
   - [ ] Case studies with named companies
   - [ ] Industry statistics with sources
   ```

7. **Optimize Content Structure**

   ```markdown
   ### Structure Optimization for GEO
   
   AI systems parse structured content more effectively.
   
   **Q&A Format**
   
   Transform content into question-answer pairs:
   
   ```html
   <h2>What is [Topic]?</h2>
   <p>[Direct answer in 40-60 words]</p>
   
   <h2>How does [Topic] work?</h2>
   <p>[Clear explanation with steps if applicable]</p>
   
   <h2>Why is [Topic] important?</h2>
   <p>[Specific reasons with evidence]</p>
   ```
   
   **Comparison Tables**
   
   For comparison queries, use clear tables:
   
   | Feature | Option A | Option B |
   |---------|----------|----------|
   | [Feature 1] | [Specific value] | [Specific value] |
   | [Feature 2] | [Specific value] | [Specific value] |
   | **Best for** | [Use case] | [Use case] |
   
   **Numbered Lists**
   
   For process or list queries:
   
   1. **Step 1: [Action]** - [Brief explanation]
   2. **Step 2: [Action]** - [Brief explanation]
   3. **Step 3: [Action]** - [Brief explanation]
   
   **Definition Boxes**
   
   Highlight key definitions:
   
   > **Key Definition**: [Term] refers to [clear definition].
   ```

8. **Enhance Factual Density**

   ```markdown
   ### Factual Density Improvement
   
   AI systems prefer fact-rich content over opinion-heavy content.
   
   **Content Transformation**:
   
   **Low factual density**:
   > Social media marketing is very popular nowadays. Many businesses 
   > use it and find it helpful for reaching customers.
   
   **High factual density**:
   > Social media marketing reaches 4.9 billion users globally (Statista, 2024). 
   > Businesses using social media marketing report 66% higher lead generation 
   > rates compared to non-users (HubSpot State of Marketing Report, 2024). 
   > The most effective platforms for B2B marketing are LinkedIn (96% usage), 
   > Twitter (82%), and Facebook (80%).
   
   **Factual Enhancement Checklist**:
   - [ ] Add specific statistics with sources
   - [ ] Include exact dates, numbers, percentages
   - [ ] Replace vague claims with verified facts
   - [ ] Add recent data (within last 2 years)
   - [ ] Include multiple data points per section
   - [ ] Cross-reference with authoritative sources
   ```

9. **Implement FAQ Schema**

   ```markdown
   ### FAQ Optimization for GEO
   
   FAQ sections are highly effective for GEO because:
   - They match question-based AI queries
   - They provide concise, structured answers
   - FAQ schema helps AI understand Q&A pairs
   
   **FAQ Structure**:
   
   ## Frequently Asked Questions
   
   ### [Question matching common query]?
   
   [Direct answer: 40-60 words]
   [Supporting detail or example]
   
   ### [Question matching common query]?
   
   [Direct answer: 40-60 words]
   [Supporting detail or example]
   
   **FAQ Schema (JSON-LD)**:
   
   ```json
   {
     "@context": "https://schema.org",
     "@type": "FAQPage",
     "mainEntity": [{
       "@type": "Question",
       "name": "[Question text]",
       "acceptedAnswer": {
         "@type": "Answer",
         "text": "[Answer text]"
       }
     }]
   }
   ```
   ```

10. **Generate GEO-Optimized Output**

   ```markdown
   ## GEO Optimization Report

   ### Changes Made

   **Definitions Added/Improved**:
   1. [Definition 1] - [location in content]
   2. [Definition 2] - [location in content]

   **Quotable Statements Created**:
   1. "[Statement 1]"
   2. "[Statement 2]"

   **Authority Signals Added**:
   1. [Expert quote/citation]
   2. [Source attribution]

   **Structural Improvements**:
   1. [Change 1]
   2. [Change 2]

   ### Before/After GEO Score

   | GEO Factor | Before (1-10) | After (1-10) | Change |
   |------------|---------------|--------------|--------|
   | Clear definitions | [X] | [X] | +[X] |
   | Quotable statements | [X] | [X] | +[X] |
   | Factual density | [X] | [X] | +[X] |
   | Source citations | [X] | [X] | +[X] |
   | Q&A format | [X] | [X] | +[X] |
   | Authority signals | [X] | [X] | +[X] |
   | **Overall GEO Score** | **[avg]/10** | **[avg]/10** | **+[X]** |

   ### AI Query Coverage

   This content is now optimized to answer:
   - "What is [topic]?" ✅
   - "How does [topic] work?" ✅
   - "Why is [topic] important?" ✅
   - "[Topic] vs [alternative]" ✅
   - "Best [topic] for [use case]" ✅
   ```

11. **CORE-EEAT GEO Self-Check**

    After optimization, verify GEO-First items:

    ```markdown
    ### CORE-EEAT GEO Post-Optimization Check

    | ID | Standard | Status | Notes |
    |----|----------|--------|-------|
    | C02 | Direct Answer in first 150 words | ✅/⚠️/❌ | [notes] |
    | C04 | Key terms defined on first use | ✅/⚠️/❌ | [notes] |
    | C09 | Structured FAQ with Schema | ✅/⚠️/❌ | [notes] |
    | O02 | Summary Box / Key Takeaways | ✅/⚠️/❌ | [notes] |
    | O03 | Comparisons in tables | ✅/⚠️/❌ | [notes] |
    | O05 | JSON-LD Schema Markup | ✅/⚠️/❌ | [notes] |
    | O06 | Section chunking (3–5 sentences) | ✅/⚠️/❌ | [notes] |
    | R01 | ≥5 precise data points with units | ✅/⚠️/❌ | [notes] |
    | R02 | ≥1 citation per 500 words | ✅/⚠️/❌ | [notes] |
    | R04 | Claims backed by evidence | ✅/⚠️/❌ | [notes] |
    | R07 | Full entity names | ✅/⚠️/❌ | [notes] |
    | E01 | Original first-party data | ✅/⚠️/❌ | [notes] |
    | Exp10 | Limitations acknowledged | ✅/⚠️/❌ | [notes] |
    | Ept08 | Reasoning transparency | ✅/⚠️/❌ | [notes] |

    **Items Needing Attention**: [list any ⚠️/❌ items]

    _For full 80-item audit, use [content-quality-auditor](../../cross-cutting/content-quality-auditor/)_
    ```

## Validation Checkpoints

### Input Validation
- [ ] Content source identified (URL, full text, or content draft)
- [ ] Target AI queries or topics clearly defined
- [ ] Current GEO baseline assessed (if optimizing existing content)

### Output Validation
- [ ] At least 3 clear, quotable definitions added
- [ ] Factual density improved with at least 5 verifiable statistics
- [ ] All claims have source citations from authoritative sources
- [ ] Q&A format sections cover top 5 user queries
- [ ] GEO score improvement of at least 50% from baseline
- [ ] Source of each data point clearly stated (~~AI monitor data, user-provided, or estimated)

## Example

**User**: "Optimize this paragraph for GEO: 'Email marketing is a good way to reach customers. It's been around for a while and many businesses use it. You can send newsletters, promotions, and other messages.'"

**Output**:

```markdown
## GEO-Optimized Version

**Email marketing** is a digital marketing strategy that uses email to promote 
products, build customer relationships, and drive conversions. According to 
the Data & Marketing Association, email marketing delivers an average ROI 
of $42 for every $1 invested, making it the highest-performing digital 
marketing channel.

### Key email marketing formats include:

1. **Newsletters**: Regular updates sharing company news, industry insights, 
   and valuable content to maintain subscriber engagement
2. **Promotional emails**: Time-sensitive offers, discounts, and product 
   announcements designed to drive immediate sales
3. **Transactional emails**: Order confirmations, shipping updates, and 
   account notifications with 8x higher open rates than marketing emails
4. **Automated sequences**: Pre-scheduled email series triggered by user 
   actions, such as welcome series or abandoned cart reminders

> **Key statistic**: 81% of small businesses rely on email as their primary 
> customer acquisition channel (Emarsys, 2024).

---

### Changes Made:

| Element | Before | After |
|---------|--------|-------|
| Definition | None | Clear definition with category |
| Statistics | None | 2 specific stats with sources |
| Structure | Single paragraph | Structured list with headers |
| Authority | None | DMA and Emarsys citations |
| Quotable statements | 0 | 3 standalone facts |

**GEO Score**: Improved from 1/10 to 8/10
```

## GEO Optimization Checklist

Use this checklist for any content:

```markdown
### GEO Readiness Checklist

**Definitions & Clarity**
- [ ] Key terms are clearly defined
- [ ] Definitions can stand alone as answers
- [ ] Language is precise and unambiguous

**Quotable Content**
- [ ] Specific statistics included
- [ ] Facts have source citations
- [ ] Memorable statements created

**Authority**
- [ ] Expert quotes or credentials present
- [ ] Authoritative sources cited
- [ ] Original data or research included

**Structure**
- [ ] Q&A format sections included
- [ ] Clear headings match common queries
- [ ] Comparison tables where relevant
- [ ] Numbered lists for processes

**Technical**
- [ ] FAQ schema markup added
- [ ] Content freshness indicated
- [ ] Sources are verifiable
```

## Tips for Success

1. **Answer the question first** - Put the answer in the first sentence
2. **Be specific** - Vague content doesn't get cited
3. **Cite sources** - AI systems trust verifiable information
4. **Stay current** - Update statistics and facts regularly
5. **Match query format** - Questions deserve direct answers
6. **Build authority** - Expert credentials increase citation likelihood

## Reference Materials

- [AI Citation Patterns](./references/ai-citation-patterns.md) - How Google AI Overviews, ChatGPT, Perplexity, and Claude select and cite sources
- [Quotable Content Examples](./references/quotable-content-examples.md) - Before/after examples of content optimized for AI citation

## Related Skills

- [seo-content-writer](../seo-content-writer/) — Create SEO content to optimize
- [schema-markup-generator](../schema-markup-generator/) — Add structured data
- [keyword-research](../../research/keyword-research/) — Identify keyword targets for GEO optimization
- [content-refresher](../../optimize/content-refresher/) — Update content for freshness
- [serp-analysis](../../research/serp-analysis/) — Analyze AI Overview patterns
- [content-quality-auditor](../../cross-cutting/content-quality-auditor/) — Full 80-item CORE-EEAT audit
- [domain-authority-auditor](../../cross-cutting/domain-authority-auditor/) — Domain-level AI citation signals (CITE C05-C08) complement page-level GEO optimization


## [Additional Markdown]

### references/ai-citation-patterns.md

# AI Citation Patterns

How different AI systems select and cite content. Understanding these patterns helps optimize content for AI visibility.

## Google AI Overviews

### Citation Behavior

**Format preferences**:
- Prefers structured, factual content
- Cites multiple sources per overview
- Shows source links as footnotes
- Displays "Sources" section at bottom

**What gets cited**:
- Clear, direct answers to queries
- Statistics with recent dates
- Step-by-step instructions
- Comparison tables
- Definition blocks
- List-formatted content

**Content structure preferences**:
- Short paragraphs (2-3 sentences)
- Bullet points and numbered lists
- Clear headings matching query intent
- Tables for comparison data
- FAQ formats

**Authority signals**:
- Domain authority (trusted sites favored)
- E-E-A-T signals (expertise, authoritativeness, trustworthiness)
- Recent publication/update dates
- Author credentials visible
- Citations to other authoritative sources

**Citation frequency**: Typically cites 3-8 sources per AI Overview

---

## ChatGPT (with Browsing)

### Citation Behavior

**Format preferences**:
- Inline citations with numbers [1], [2]
- "Sources" list at end of response
- Clickable source links
- Sometimes quotes directly with quotation marks

**What gets cited**:
- Specific facts and statistics
- Expert quotes
- Technical explanations
- Recent information (prioritizes freshness)
- Authoritative domain content
- Well-structured, scannable content

**Source selection patterns**:
- Favors .edu, .gov, .org domains
- Prioritizes recognized brands/publishers
- Values comprehensive content over thin pages
- Prefers content with clear attribution
- Looks for consensus across multiple sources

**Quoting behavior**:
- Pulls exact quotes when information is distinctive
- Paraphrases general information
- Combines information from multiple sources
- Attributes specific claims to sources

**Citation frequency**: 1-6 sources per response depending on complexity

---

## Perplexity AI

### Citation Behavior

**Format preferences**:
- Superscript numbers [1] inline
- Numbered source list with snippets
- Shows brief excerpt from each source
- Displays domain name and publish date

**What gets cited**:
- Recent content (strong freshness bias)
- Authoritative sources
- Content with clear, quotable statements
- Statistical data with sources
- Primary sources over secondary
- Content matching query intent precisely

**Content structure preferences**:
- Extremely well-structured content
- Clear topic sentences
- Quotable, standalone statements
- Factual density (stats, data, specifics)
- Headings that match question formats

**Authority signals**:
- Domain credibility
- Author expertise
- Publication reputation
- Recency of content
- Depth of coverage

**Citation frequency**: Typically 5-10 sources per response (more than others)

**Unique behavior**: Often shows "Follow-up Questions" that can reveal additional citation opportunities

---

## Claude (Knowledge-Based Responses)

### Citation Behavior

**Note**: Claude typically relies on training data rather than live web access, but understanding preferences helps create citeable content.

**Format preferences**:
- When citing, uses clear attribution phrases
- "According to [source]..."
- "Research from [source] shows..."
- May reference general knowledge without specific citations

**What gets remembered/prioritized**:
- Clear, authoritative definitions
- Widely-accepted facts and statistics
- Well-established methodologies
- Consensus information
- Content from recognized authorities

**Content characteristics valued**:
- Factual accuracy and precision
- Logical structure and clarity
- Comprehensive explanations
- Technical accuracy
- Unambiguous language

---

## Common Traits Across All AI Systems

### Universal Citation Factors

**Content quality**:
- Factual accuracy (incorrect info won't be cited)
- Clear, unambiguous language
- Proper grammar and spelling
- Comprehensive coverage
- Up-to-date information

**Structure**:
- Scannable format (headings, lists, tables)
- Logical organization
- Clear topic segmentation
- Short paragraphs
- Visual hierarchy

**Authority**:
- Domain credibility
- Author credentials
- Source citations in content
- Expertise signals
- Editorial quality

**Relevance**:
- Precise match to query intent
- Topic focus (not meandering)
- Keyword-topic alignment
- Depth of coverage on specific topic

---

## Optimal Content Structures for Citation

### 1. Definition Blocks

AI systems love clear, quotable definitions.

**Structure**:
```markdown
**[Term]** is [clear category] that [primary function], [key characteristic].
```

**Example**:
> **Search Engine Optimization (SEO)** is a digital marketing practice that improves website visibility in organic search results by optimizing content, technical elements, and authority signals.

**Why it works**: Standalone, complete, unambiguous, proper scope.

---

### 2. Statistic Blocks

Facts with sources are highly citeable.

**Structure**:
```markdown
According to [Source], [specific statistic] as of [timeframe].
```

**Example**:
> According to HubSpot's 2024 State of Marketing Report, 82% of marketers actively invest in content marketing, making it the most widely adopted digital marketing strategy.

**Why it works**: Specific, attributed, recent, verifiable.

---

### 3. Q&A Pairs

Question-answer formats match AI query patterns.

**Structure**:
```markdown
### [Question matching common query]?

[Direct answer in 40-60 words]

[Optional supporting detail]
```

**Example**:
> ### How long does SEO take to show results?
>
> SEO typically takes 3-6 months to show significant results for new websites, though this varies based on competition, domain authority, and strategy. Established sites may see improvements in 1-3 months for less competitive keywords.

**Why it works**: Matches query format, provides concise answer, includes qualifiers.

---

### 4. Comparison Tables

Structured comparisons are easy for AI to parse and cite.

**Structure**:
```markdown
| Feature | Option A | Option B |
|---------|----------|----------|
| [Factor 1] | [Specific value] | [Specific value] |
| [Factor 2] | [Specific value] | [Specific value] |
| **Best for** | [Use case] | [Use case] |
```

**Example**:
| Factor | Technical SEO | On-Page SEO |
|--------|---------------|-------------|
| Focus | Site infrastructure | Content optimization |
| Timeframe | 1-3 months | Ongoing |
| Complexity | High | Medium |
| **Best for** | Site-wide issues | Individual page improvements |

**Why it works**: Clear comparison, specific values, scannable format.

---

### 5. Step-by-Step Processes

Numbered lists for "how to" queries.

**Structure**:
```markdown
1. **[Action]** - [Brief explanation]
2. **[Action]** - [Brief explanation]
3. **[Action]** - [Brief explanation]
```

**Example**:
> To conduct keyword research:
> 1. **Identify seed keywords** - List 5-10 topics your audience searches for
> 2. **Use keyword research tools** - Expand seed keywords into hundreds of variations
> 3. **Analyze search intent** - Determine what content format each keyword requires
> 4. **Evaluate competition** - Assess ranking difficulty for each keyword
> 5. **Prioritize keywords** - Choose based on volume, difficulty, and relevance

**Why it works**: Clear process, actionable steps, logical sequence.

---

### 6. List-Based Content

Curated lists with brief explanations.

**Structure**:
```markdown
**[Item name]**: [Clear description with key benefit]
```

**Example**:
> Top on-page SEO factors:
> - **Title tags**: Most important on-page element; include primary keyword within first 60 characters
> - **Header tags**: Structure content hierarchically; use one H1, multiple H2s for main sections
> - **Meta descriptions**: Don't directly impact rankings but affect CTR; keep under 160 characters
> - **URL structure**: Use descriptive, keyword-rich URLs without unnecessary parameters

**Why it works**: Scannable, specific, actionable.

---

### 7. Before/After Examples

Concrete examples showing transformation.

**Structure**:
```markdown
**Before**: [Weak example]
**After**: [Strong example]
**Why it's better**: [Explanation]
```

**Example**:
> **Before**: "Email marketing is pretty effective."
> **After**: "Email marketing delivers an average ROI of $42 for every $1 spent, according to the Data & Marketing Association."
> **Why it's better**: Specific statistic, attributed source, quantifiable claim.

**Why it works**: Shows concrete improvement, demonstrates principle.

---

### 8. Key Insight Callouts

Highlighted important points.

**Structure**:
```markdown
> **Key insight**: [Memorable, quotable statement]
```

**Example**:
> **Key insight**: According to Google's John Mueller, internal linking is one of the most underutilized SEO tactics, with properly structured internal links often delivering faster ranking improvements than external link building.

**Why it works**: Visually distinct, authoritative, quotable.

---

## Content Optimization by Query Type

### Informational Queries ("What is...", "How does...", "Why...")

**AI citation priorities**:
1. Clear definitions
2. Comprehensive explanations
3. Expert perspectives
4. Supporting statistics
5. Real-world examples

**Optimal structure**:
- Definition in first paragraph
- "Why it matters" section
- How it works explanation
- Common use cases
- Expert quotes or citations

---

### Comparison Queries ("[A] vs [B]", "Best [category]")

**AI citation priorities**:
1. Comparison tables
2. Clear pros/cons lists
3. Use case recommendations
4. Specific differentiators
5. Verdict or recommendation

**Optimal structure**:
- Quick comparison table upfront
- Individual descriptions
- Feature-by-feature comparison
- "Choose X if..." recommendations
- Summary verdict

---

### How-To Queries ("How to...", "Steps to...")

**AI citation priorities**:
1. Numbered step-by-step processes
2. Required tools/prerequisites
3. Time estimates
4. Success indicators
5. Troubleshooting tips

**Optimal structure**:
- Prerequisites listed first
- Clear numbered steps
- Sub-steps where needed
- Visual indicators of progress
- Common problems and solutions

---

### Statistical Queries ("How much...", "How many...", "Statistics about...")

**AI citation priorities**:
1. Specific numbers with sources
2. Recent data (within 1-2 years)
3. Multiple data points
4. Context for statistics
5. Trend information

**Optimal structure**:
- Lead with key statistic
- Source attribution immediately after
- Context and interpretation
- Related statistics
- Takeaways from data

---

## Citation Likelihood Factors

### High Citation Likelihood

- [ ] Content from recognized authority domains
- [ ] Published or updated within 12 months
- [ ] Clear, standalone statements
- [ ] Proper source attribution
- [ ] Specific statistics with dates
- [ ] Structured with headings/lists/tables
- [ ] Comprehensive topic coverage
- [ ] Author credentials visible
- [ ] Technical accuracy verified
- [ ] Consensus with other sources

### Medium Citation Likelihood

- [ ] Content from less-known but quality domains
- [ ] Published 1-2 years ago
- [ ] Clear but requires slight context
- [ ] General industry claims
- [ ] Good structure but less scannable
- [ ] Moderate depth of coverage
- [ ] No author listed but quality content
- [ ] Some supporting evidence

### Low Citation Likelihood

- [ ] Content from unknown/low-authority domains
- [ ] Published 3+ years ago without updates
- [ ] Vague or ambiguous statements
- [ ] No sources cited
- [ ] Poor content structure (walls of text)
- [ ] Thin or superficial coverage
- [ ] Promotional or biased tone
- [ ] Factual inconsistencies
- [ ] No expertise signals

---

## AI System Comparison Summary

| Factor | Google AI Overviews | ChatGPT | Perplexity | Claude |
|--------|---------------------|---------|------------|--------|
| **Freshness bias** | High | Medium | Very high | N/A (training data) |
| **Authority weight** | Very high | High | High | High |
| **Structure importance** | High | Medium | Very high | Medium |
| **Citation count** | 3-8 | 1-6 | 5-10 | N/A |
| **Quotable focus** | High | Medium | Very high | High |
| **Domain trust** | Very high | High | Medium | High |
| **Factual density** | High | High | Very high | Very high |

---

## Tracking AI Citations

### Manual Monitoring

**Check if your content appears in**:
- Google AI Overviews for target keywords
- ChatGPT responses (search your domain in ChatGPT)
- Perplexity results for relevant queries
- Other AI search engines

**Test queries**:
- Exact-match questions from your FAQ
- Definitions of terms you've defined
- Statistics you've cited with attribution
- Processes you've documented

### Indicators of AI Visibility

- Increased direct traffic (AI users clicking sources)
- Traffic spikes from unusual referrers
- Engagement metrics: low bounce rate, high time-on-page
- Return visitors (AI users coming back for more depth)

---

## Optimization Checklist for AI Citations

Content ready for AI citation should have:

- [ ] At least 3 clear, quotable definitions
- [ ] 5+ specific statistics with sources and dates
- [ ] Q&A format sections covering top queries
- [ ] Comparison tables where relevant
- [ ] Numbered lists for processes
- [ ] Content published or updated within 12 months
- [ ] Author credentials visible
- [ ] External citations to authoritative sources
- [ ] Structured with clear H2/H3 headings
- [ ] Short paragraphs (2-4 sentences)
- [ ] No promotional language
- [ ] Technical accuracy verified
- [ ] Mobile-friendly formatting

### references/quotable-content-examples.md

# Quotable Content Examples

Before/after examples of content optimized for AI citation. Each example shows the transformation from generic to quotable.

## Example 1: Definition Block

### Before (Generic, Not Quotable)

> SEO is really important for businesses and involves various techniques to improve visibility online through search engines. It's been around for a while and many businesses use it to get more traffic to their websites.

**Problems**:
- Vague language ("really important", "various techniques")
- No clear classification
- Meandering structure
- Not standalone

**Citation likelihood**: 1/10

---

### After (Clear, Quotable)

> **Search Engine Optimization (SEO)** is a digital marketing practice that improves website rankings in organic search results through content optimization, technical improvements, and authority building. According to BrightEdge research, organic search drives 53% of all website traffic, making SEO the highest-impact channel for sustainable online visibility.

**Improvements**:
- Clear term + category classification
- Specific components listed
- Authoritative statistic with source
- Standalone statement
- Precise language

**Citation likelihood**: 9/10

---

## Example 2: Statistical Content

### Before (Weak)

> Email marketing is pretty effective and lots of companies use it. It has a good return on investment compared to other marketing channels.

**Problems**:
- No specific numbers
- No source attribution
- Vague comparisons ("pretty effective", "lots", "good")
- Not verifiable

**Citation likelihood**: 2/10

---

### After (Strong)

> Email marketing delivers an average ROI of $42 for every $1 spent, according to the Data & Marketing Association's 2024 research. This 4,200% return makes email the highest-performing digital marketing channel, outperforming social media (28% ROI) and paid search (23% ROI) by significant margins.

**Improvements**:
- Specific statistic with exact numbers
- Source attribution with year
- Comparative data
- Verifiable claim
- Context provided

**Citation likelihood**: 9/10

---

## Example 3: Process/How-To Content

### Before (Unclear)

> To do keyword research, you should think about what your customers might search for and then use some tools to find more keywords. Look at what your competitors are doing too. Then pick the best keywords for your content.

**Problems**:
- Vague steps ("think about", "some tools")
- No clear structure
- Missing specifics
- No actionable guidance

**Citation likelihood**: 2/10

---

### After (Clear Process)

> To conduct effective keyword research:
>
> 1. **Identify seed keywords** - List 5-10 core topics your target audience searches for
> 2. **Expand with research tools** - Use tools like Google Keyword Planner or Ahrefs to generate 100+ related keywords
> 3. **Analyze search intent** - Categorize each keyword as informational, commercial, or transactional
> 4. **Assess competition** - Evaluate ranking difficulty using domain authority and SERP analysis
> 5. **Prioritize strategically** - Select 10-15 keywords balancing search volume (1,000+ monthly searches) with achievable competition
>
> This process typically takes 2-4 hours for a comprehensive initial keyword list.

**Improvements**:
- Numbered, sequential steps
- Specific actions in each step
- Concrete numbers and tools
- Time estimate included
- Actionable guidance

**Citation likelihood**: 8/10

---

## Example 4: Comparison Content

### Before (Vague Comparison)

> WordPress and Shopify are both popular website builders. WordPress is more flexible while Shopify is easier to use. The choice depends on what you need.

**Problems**:
- No specific differentiators
- Vague claims ("more flexible", "easier")
- No clear recommendation criteria
- Not helpful for decision-making

**Citation likelihood**: 2/10

---

### After (Structured Comparison)

> | Factor | WordPress | Shopify |
> |--------|-----------|---------|
> | **Best for** | Content-heavy sites, blogs, custom needs | E-commerce, quick setup |
> | **Setup time** | 4-8 hours | 1-2 hours |
> | **Monthly cost** | $10-50 (hosting + theme) | $29-299 (subscription) |
> | **Customization** | Unlimited (50,000+ plugins) | Limited to Shopify apps |
> | **E-commerce** | Requires WooCommerce plugin | Built-in, optimized |
> | **SEO control** | Complete control | Good but limited |
>
> **Choose WordPress if**: You need maximum flexibility, run a content-first site, or have technical resources.
>
> **Choose Shopify if**: E-commerce is your primary goal, you want fast setup, or you lack technical expertise.

**Improvements**:
- Structured table format
- Specific, comparable metrics
- Clear use case recommendations
- Quantifiable differences
- Decision framework

**Citation likelihood**: 9/10

---

## Example 5: Expert Content

### Before (No Authority)

> Many people think that social media is important for SEO. It can help you get more visibility and traffic.

**Problems**:
- No expert attribution
- Vague claims ("many people think")
- No specific mechanism explained
- Weak authority signals

**Citation likelihood**: 1/10

---

### After (Expert-Backed)

> While social media doesn't directly impact search rankings, it influences SEO through indirect channels. "Social signals drive discovery, which leads to backlinks and brand searches—both powerful ranking factors," explains Rand Fishkin, founder of SparkToro and former CEO of Moz. Research from Hootsuite found that content promoted on social media earns 2.3x more backlinks than non-promoted content within the first 30 days of publication.

**Improvements**:
- Expert quote with credentials
- Specific mechanism explained
- Research data with source
- Quantifiable impact (2.3x)
- Authority signals

**Citation likelihood**: 9/10

---

## Example 6: Q&A Content

### Before (Incomplete Answer)

> **How long does SEO take?**
>
> It depends on a lot of factors. Sometimes it's fast, sometimes it takes a while. New sites usually take longer than established ones.

**Problems**:
- No specific timeframe
- "It depends" without explaining what it depends on
- Vague language ("fast", "a while", "longer")
- Not actionable

**Citation likelihood**: 1/10

---

### After (Complete Answer)

> **How long does SEO take to show results?**
>
> SEO typically takes 3-6 months to show significant results for new websites. Established sites with existing authority may see improvements in 1-3 months for less competitive keywords. Results depend on four key factors:
>
> 1. **Domain authority** - New domains take 6-12 months; established domains see faster results
> 2. **Competition level** - Low-competition keywords rank in 1-3 months; high-competition may take 12+ months
> 3. **Implementation quality** - Comprehensive optimization accelerates results
> 4. **Existing backlink profile** - Sites with 20+ quality backlinks see 40% faster improvements (Ahrefs study)
>
> Most businesses should budget 6 months for measurable ROI from SEO efforts.

**Improvements**:
- Specific timeframes with ranges
- Factors clearly explained
- Differentiated by scenario
- Supporting data with source
- Actionable planning guidance

**Citation likelihood**: 9/10

---

## Example 7: List Content

### Before (Thin List)

> Here are some important on-page SEO factors:
> - Title tags
> - Meta descriptions
> - Headers
> - Content
> - Links
> - Images

**Problems**:
- No explanations
- No prioritization
- Not actionable
- Missing context

**Citation likelihood**: 2/10

---

### After (Rich List)

> Critical on-page SEO factors ranked by impact:
>
> 1. **Title tags** - Most important on-page element; include primary keyword within first 60 characters. Title tags directly influence both rankings and CTR.
>
> 2. **Content quality and depth** - Comprehensive content (1,500+ words for competitive keywords) outranks thin content. Focus on topical authority over keyword density.
>
> 3. **Header structure (H1-H6)** - Use one H1 with primary keyword, multiple H2s for main sections. Proper hierarchy helps search engines understand content structure.
>
> 4. **Internal linking** - Link to 3-5 related pages using descriptive anchor text. Internal links distribute page authority and help search engines discover content.
>
> 5. **Image optimization** - Compress images to under 100KB, use descriptive alt text with target keywords. Page speed and accessibility both impact rankings.
>
> 6. **URL structure** - Use descriptive, keyword-rich URLs (example.com/keyword-topic) avoiding parameters. Clean URLs improve click-through rates by 25% (Backlinko study).
>
> Optimize these six factors before moving to advanced tactics.

**Improvements**:
- Prioritized ranking
- Specific guidance for each
- Actionable recommendations
- Supporting data
- Clear next step

**Citation likelihood**: 8/10

---

## Example 8: Trend/Prediction Content

### Before (Speculation)

> AI is going to change SEO a lot in the future. Things will be different and SEO professionals will need to adapt.

**Problems**:
- Vague predictions ("a lot", "different")
- No specific changes identified
- No timeframe
- No evidence

**Citation likelihood**: 1/10

---

### After (Evidence-Based Trend)

> AI is fundamentally transforming SEO search behavior. According to Gartner's 2024 research, AI-powered search will reduce traditional search engine traffic by 25% by 2026, as users increasingly rely on AI chatbots for information.
>
> Three specific shifts SEO professionals must prepare for:
>
> 1. **Zero-click content consumption** - Users get answers without visiting websites, requiring optimization for AI citations rather than clicks
>
> 2. **Conversation-based queries** - Natural language questions replace keyword-based searches, demanding content that answers specific questions
>
> 3. **Source attribution value** - Being cited by AI systems (Generative Engine Optimization/GEO) becomes as important as ranking #1
>
> Forrester predicts that by 2025, 30% of organic traffic will come from AI system citations rather than traditional search results, making GEO optimization critical for visibility.

**Improvements**:
- Specific statistics with sources
- Clear timeframes
- Concrete changes identified
- Multiple research citations
- Actionable implications

**Citation likelihood**: 9/10

---

## Example 9: Technical Explanation

### Before (Complex, Unclear)

> Core Web Vitals are metrics that Google uses to measure user experience. They look at how fast your site loads and how stable it is when people use it. You should try to improve them.

**Problems**:
- Oversimplified without specifics
- No concrete metrics
- Vague improvement guidance
- Missing thresholds

**Citation likelihood**: 2/10

---

### After (Clear, Specific)

> Core Web Vitals are three specific metrics Google uses to measure page experience:
>
> | Metric | Measures | Good Score | Impact |
> |--------|----------|------------|--------|
> | **LCP (Largest Contentful Paint)** | Loading performance | <2.5 seconds | How quickly main content appears |
> | **FID (First Input Delay)** | Interactivity | <100 milliseconds | How quickly page responds to user input |
> | **CLS (Cumulative Layout Shift)** | Visual stability | <0.1 | How much content shifts during loading |
>
> According to Google's 2024 documentation, pages meeting all three thresholds rank higher and receive 24% more clicks than pages failing these metrics. Core Web Vitals became an official ranking factor in June 2021 as part of Google's Page Experience update.
>
> Test your Core Web Vitals with ~~page speed tool.

**Improvements**:
- Three specific metrics defined
- Clear thresholds provided
- Table format for scannability
- Official data with source
- Testing tool referenced

**Citation likelihood**: 9/10

---

## Example 10: Case Study Content

### Before (Vague Results)

> We improved our client's SEO and they got more traffic. They were really happy with the results and saw an increase in their business.

**Problems**:
- No specific numbers
- No timeframe
- No methodology shared
- Not reproducible

**Citation likelihood**: 1/10

---

### After (Data-Rich Case Study)

> **Case Study: 312% Organic Traffic Increase in 6 Months**
>
> **Client**: B2B SaaS company (project management software)
>
> **Challenge**: Only 450 monthly organic visitors, ranking #20+ for target keywords
>
> **Strategy implemented**:
> 1. Created 24 pillar pages targeting high-intent keywords
> 2. Built internal linking hub connecting 150 existing pages
> 3. Optimized 80 existing pages for featured snippets
> 4. Secured 45 high-authority backlinks through expert roundups
>
> **Results (6 months)**:
> - Organic traffic: 450 → 1,854 monthly visitors (+312%)
> - Keyword rankings: 3 keywords in top 10 → 47 keywords in top 10
> - Featured snippets: 0 → 12 owned snippets
> - Lead conversions: 8 → 41 monthly leads (+412%)
>
> **Key insight**: 80% of traffic growth came from optimizing existing content rather than creating new pages, demonstrating the power of content refreshing strategies.

**Improvements**:
- Specific metrics with percentages
- Clear timeframe
- Detailed methodology
- Reproducible tactics
- Key learning identified

**Citation likelihood**: 9/10

---

## Transformation Checklist

To make any content more quotable:

**Definitions**:
- [ ] Replace vague language with precise terms
- [ ] Add clear category classification
- [ ] Make statement standalone
- [ ] Include scope and boundaries

**Statistics**:
- [ ] Add specific numbers
- [ ] Include source attribution
- [ ] Specify timeframe/date
- [ ] Add context for interpretation
- [ ] Verify accuracy

**Processes**:
- [ ] Number steps clearly
- [ ] Make each step actionable
- [ ] Add time estimates
- [ ] Include specific tools/methods
- [ ] Provide success criteria

**Comparisons**:
- [ ] Use table format
- [ ] Include specific, comparable metrics
- [ ] Add "choose if..." recommendations
- [ ] Quantify differences
- [ ] Cover key decision factors

**Lists**:
- [ ] Prioritize items
- [ ] Add explanations to each
- [ ] Include specific guidance
- [ ] Provide examples
- [ ] Make actionable

**Expert content**:
- [ ] Add attributed quotes
- [ ] Include credentials
- [ ] Reference studies/research
- [ ] Cite authoritative sources
- [ ] Quantify claims

---

## Content Optimization Pattern

**Generic → Quotable transformation follows this pattern**:

1. **Add specificity** - Replace "many" with "73%", "fast" with "under 2.5 seconds"
2. **Include attribution** - Add sources for all claims
3. **Structure clearly** - Use tables, lists, numbered steps
4. **Quantify everything** - Numbers > adjectives
5. **Make standalone** - Each statement should work in isolation
6. **Add context** - Explain why, not just what
7. **Use precise language** - Eliminate ambiguity
8. **Include timeframes** - When was this measured/true?
9. **Show authority** - Reference experts, studies, data
10. **Enable verification** - Link to sources, cite methodology

---

## Quick Quotability Test

Ask these questions about your content:

1. **Can AI quote this without additional context?** - If no, add context
2. **Does it include specific numbers?** - If no, add data
3. **Is the source clear?** - If no, add attribution
4. **Is language precise and unambiguous?** - If no, clarify
5. **Would an expert approve this?** - If no, add authority signals
6. **Is it scannable?** - If no, add structure
7. **Is it up-to-date?** - If no, update or add date context
8. **Can it be verified?** - If no, add sources
9. **Is it specific to a use case?** - If no, add context
10. **Does it answer a complete question?** - If no, expand

If you answer "yes" to 8+ questions, content is highly quotable.
If you answer "yes" to 5-7 questions, content is moderately quotable.
If you answer "yes" to fewer than 5, content needs significant optimization.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aaron-he-zhu",
  "slug": "geo-content-optimizer",
  "displayName": "Geo Content Optimizer",
  "latest": {
    "version": "2.0.0",
    "publishedAt": 1771042607949,
    "commit": "https://github.com/openclaw/skills/commit/d55a152fb2eebbddcb65a14effe853d4e01c4d5e"
  },
  "history": [
    {
      "version": "0.1.2",
      "publishedAt": 1770824138171,
      "commit": "https://github.com/openclaw/skills/commit/a93f2f21f8f0408d2accfdf413cde5c8ba233275"
    },
    {
      "version": "0.1.1",
      "publishedAt": 1770739278707,
      "commit": "https://github.com/openclaw/skills/commit/2ddf2bc0f345540fec26b748f112325eb64386f6"
    },
    {
      "version": "0.1.0",
      "publishedAt": 1770559361914,
      "commit": "https://github.com/openclaw/skills/commit/c7c8c89d918f6860e61a597b87d1fe377ed3204a"
    }
  ]
}
```

