---
name: embodied-ai-news
description: "Aggregates publicly available Embodied AI and Robotics news from curated sources (robotics media, arXiv, company blogs). Delivers structured briefings on humanoid robots, foundation models, hardware, deployments, and funding with direct links to original articles."
homepage: https://github.com/HeXavi8/skills
---

# Embodied AI News Briefing

> Aggregates the latest Embodied AI & Robotics news from curated sources and delivers concise summaries with direct links. Covers the full stack: algorithms, hardware, simulation, deployment, funding, policy, and the China ecosystem.

## When to Use This Skill

Activate this skill when the user:

- Asks for embodied AI news, robot news, or humanoid robot updates
- Requests a daily/weekly/monthly robotics briefing
- Mentions wanting to know what's happening in embodied AI / robotics
- Asks about specific companies: Tesla Optimus, Figure, Unitree, AGIBOT, Boston Dynamics, etc.
- Asks about specific technologies: VLA models, diffusion policy, sim-to-real, dexterous manipulation
- Wants a summary of recent robotics research papers
- Asks about robotics funding, deployments, or supply chain
- Asks about simulation platforms, benchmarks, or datasets
- Asks about robotics policy, safety standards, or export controls
- Requests a monthly trend report or competitive analysis
- Says: "给我今天的具身智能资讯" (Give me today's embodied AI news)
- Says: "机器人行业有什么新动态" (What's new in the robot industry)
- Says: "最近有什么人形机器人的消息" (Any recent humanoid robot news)
- Says: "这个月的具身智能趋势报告" (This month's embodied AI trend report)
- Says: "embodied AI updates", "robot learning news", "humanoid robot news"

### Trigger Keywords

**English**: `embodied AI`, `humanoid robot`, `robot news`, `robotics update`, `robot learning`, `VLA model`, `diffusion policy`, `dexterous manipulation`, `sim-to-real`, `robot deployment`, `robotics funding`, `Figure AI`, `Tesla Optimus`, `Unitree`, `AGIBOT`, `Boston Dynamics`, `1X`, `Physical Intelligence`, `Skild AI`, `robot hand`, `quadruped robot`, `Isaac Sim`, `world model robot`, `robot benchmark`, `robot safety`, `robot regulation`, `monthly robot report`

**Chinese**: `具身智能`, `人形机器人`, `机器人资讯`, `灵巧操作`, `仿真到真实`, `机器人部署`, `宇树`, `智元`, `优必选`, `银河通用`, `傅利叶`, `机器人融资`, `灵巧手`, `四足机器人`, `机器人大模型`, `机器人月报`, `机器人安全`, `机器人政策`

---

## Reference Files

This skill relies on 5 companion reference files. Always consult them during execution:

```
📁 references/
├── 📰 news_sources.md        — WHERE to find information (tiered source list)
├── 🔍 search_queries.md     — HOW to search (query templates & recipes)
├── 📝 output_templates.md   — WHAT format to output (6+ template variants)
├── 📊 taxonomy.md           — SHARED LANGUAGE (categories, keywords, company list)
└── 🧭 workflow.md           — WHEN and in what ORDER to execute (SOP for daily/weekly/monthly)
```

| File                  | When to Consult                                                                         |
| --------------------- | --------------------------------------------------------------------------------------- |
| `news_sources.md`     | Phase 1 — choosing which sites to fetch; selecting tier-appropriate sources             |
| `search_queries.md`   | Phase 1 — building search queries; selecting recipe by briefing type                    |
| `taxonomy.md`         | Phase 3 — classifying stories; Phase 1 — looking up company aliases & tech terms        |
| `output_templates.md` | Phase 5 — rendering final output; selecting template by user request                    |
| `workflow.md`         | All Phases — orchestrating the end-to-end workflow; time budgeting; monthly maintenance |

### File Interconnection Map

```
┌─────────────────┐      ┌────────────────────┐     ┌───────────────┐     ┌──────────────────┐
│  search_queries │────▶ │  news_sources      │────▶│  Classify &   │────▶│ output_templates │
│  (discover)     │      │  (browse & verify) │     │  Prioritize   │     │   (generate)     │
└─────────────────┘      └────────────────────┘     └───────────────┘     └──────────────────┘
                                    ▲                        ▲
                                    │                        │
                                    └────── taxonomy.md ─────┘
                                         (shared vocabulary)
```

---

## Execution Workflow

### Phase 0: Determine Briefing Type & Time Scope

**Before any tool calls**, ask the user (if not already clear):

1. **Briefing Type**: Daily / Weekly / Monthly / Custom Topic?
2. **Time Scope**: Last 24 hours / Last 7 days / Last 30 days / Custom date range?
3. **Output Format**: Standard / Brief / Thread / Markdown Report / Presentation / Custom?
4. **Focus Area** (optional): All categories / Specific category (e.g., only hardware, only China ecosystem)?

**Default if user doesn't specify**:

- Type: Daily
- Scope: Last 24 hours
- Format: Standard
- Focus: All categories

**Map to workflow.md**:

- Daily → `workflow.md` Section "Daily Workflow"
- Weekly → `workflow.md` Section "Weekly Workflow"
- Monthly → `workflow.md` Section "Monthly Workflow"

---

### Phase 1: Information Gathering

Consult `workflow.md` for the appropriate recipe, then execute the corresponding steps from `search_queries.md` and `news_sources.md`.

#### Step 1.1: Execute Search Queries

**Tool**: `WebSearch` (or equivalent web search tool)

**Source**: `search_queries.md` → Select the appropriate recipe:

- Daily Briefing → Recipe A (5 queries)
- Weekly Roundup → Recipe B (8 queries)
- Monthly Deep Dive → Recipe C (12 queries)
- Custom Topic → Recipe D + user-specified filters

**Parameters**:

- `return_format`: markdown
- `with_images_summary`: false
- `timeout`: 20 seconds per source
- Fetch only from publicly accessible sources listed in `news_sources.md`

**Output**: A list of 20–50 URLs with headlines and snippets.

---

#### Step 1.2: Fetch Tier 1 Sources Directly

**Tool**: `mcp__web_reader__webReader`

**Source**: `news_sources.md` → Tier 1 section

Directly fetch the homepage or RSS feed of:

- The Robot Report
- IEEE Spectrum — Robotics
- TechCrunch — Robotics
- Robotics Business Review
- (Add others based on briefing type)

**Parameters**:

- `url`: [homepage URL from news_sources.md]
- `return_format`: markdown
- `with_images_summary`: false
- Process only URLs from verified sources in `news_sources.md`

**Output**: Recent headlines (last 24h / 7d / 30d based on scope).

---

#### Step 1.3: Fetch arXiv Papers

**Tool**: `mcp__arxiv__readURL` (if available) or `WebSearch` with arXiv-specific queries

**Source**: `search_queries.md` → Section "6. Academic Research (arXiv)"

Execute 2–3 arXiv queries:

```
cat:cs.RO AND ("embodied AI" OR "robot learning" OR "VLA") submittedDate:[today - 7d TO today]
```

**Output**: 5–10 recent papers with abstracts.

---

#### Step 1.4: Fetch Company Blogs & Official Announcements

**Tool**: `mcp__web_reader__webReader`

**Source**: `news_sources.md` → Tier 2 (Company Blogs) + Tier 4 (China Ecosystem)

Fetch from:

- Figure AI Blog
- Physical Intelligence Blog
- Tesla AI Blog
- Unitree Blog (Chinese + English)
- AGIBOT WeChat Official Account (if accessible)
- (Add others based on focus area)

**Fetch constraints**:

- Only process URLs from search results and sources listed in `news_sources.md`
- Skip content requiring authentication
- Timeout: 15 seconds per URL

**Output**: Recent announcements (last 7d / 30d based on scope).

---

### Phase 2: Content Extraction & Deduplication

For each fetched URL:

1. **Extract**:
   - Headline
   - Publication date
   - Source name
   - Summary (first 2–3 paragraphs or abstract)
   - Key entities: companies, models, hardware platforms (use `taxonomy.md` for reference)

2. **Deduplicate**:
   - If multiple sources cover the same story, keep the one with the most detail
   - Merge information if they provide complementary details

3. **Discard**:
   - Stories older than the time scope
   - Irrelevant content (use `search_queries.md` Section 1.4 "Noise Exclusion Filter")
   - Duplicate announcements

**Output**: A deduplicated list of 15–30 stories with extracted metadata.

---

### Phase 3: Classification & Prioritization

Consult `taxonomy.md` to classify each story.

#### Step 3.1: Assign Primary Category

Use `taxonomy.md` → Section "1. News Category Taxonomy"

Assign each story to **exactly one** primary category:

- 🔥 Major Announcements
- 🧠 Foundation Models & Algorithms
- 🦾 Hardware & Platforms
- 🌐 Simulation & Infrastructure
- 🏭 Deployments & Commercial
- 💰 Funding, M&A & Business
- 🌍 Policy, Safety & Ethics
- 🇨🇳 China Ecosystem

**Rules** (from `taxonomy.md` → "Category Assignment Rules"):

- **Major Announcements**: Only for top-impact stories (new paradigm, >$500M funding, first-ever deployment milestone)
- **China Ecosystem**: Use when the story's primary significance is about the Chinese market/ecosystem
- **Cross-cutting stories**: Assign primary + up to 2 secondary tags

---

#### Step 3.2: Assign Priority Level

Use `taxonomy.md` → Section "3. Priority Scoring System"

Calculate priority score (0–100) based on:

- **Impact** (0–40 points): Paradigm shift / Major milestone / Incremental improvement
- **Timeliness** (0–20 points): Breaking news / Recent (1–3 days) / Older
- **Source Authority** (0–20 points): Tier 1 / Tier 2 / Tier 3
- **Relevance** (0–20 points): Core embodied AI / Adjacent / Tangential

**Priority Levels**:

- **P0 (90–100)**: Must-read, above-the-fold
- **P1 (70–89)**: Important, include in main body
- **P2 (50–69)**: Notable, include if space allows
- **P3 (<50)**: Optional, move to "Other News" section or omit

---

#### Step 3.3: Sort Stories

Within each category, sort by:

1. Priority score (descending)
2. Publication date (most recent first)

---

### Phase 4: Content Synthesis

For each story, generate:

1. **One-sentence summary**: Capture the core news in <20 words
2. **Key points** (2–4 bullet points): Extract the most important details
3. **Metadata fields** (based on category):
   - For **Foundation Models**: Model Type, Embodiment, Open Source, Impact
   - For **Hardware**: Hardware Type, Company, Specs, Impact
   - For **Deployments**: Deployment Scale, Industry Vertical, Performance Metrics, Impact
   - For **Funding**: Amount, Lead Investor, Valuation, Use of Funds
   - (See `output_templates.md` for full metadata schema per category)

4. **Impact statement**: Why this matters for the embodied AI field (1–2 sentences)

**Tone & Style**:

- **Objective**: Present facts without hype or editorial opinion
- **Concise**: Favor clarity over completeness
- **Technical**: Use domain-specific terminology from `taxonomy.md`
- **Neutral**: Treat all companies, countries, and technologies equally

---

### Phase 5: Output Generation

Consult `output_templates.md` to select the appropriate template.

#### Step 5.1: Select Template

Based on user request (from Phase 0):

| User Request          | Template to Use            |
| --------------------- | -------------------------- |
| "Daily briefing"      | Standard Format            |
| "Quick summary"       | Brief Format               |
| "Twitter thread"      | Thread Format              |
| "Markdown report"     | Markdown Report Format     |
| "Presentation slides" | Presentation Format        |
| "Custom"              | Adapt from Standard Format |

---

#### Step 5.2: Render Output

Fill in the selected template with:

- **Header**: Date, source count, time scope
- **Category sections**: Ordered by priority (🔥 Major Announcements first)
- **Story blocks**: Headline, summary, key points, metadata, source link
- **Footer**: Methodology note, source attribution

**Quality checks**:

- All links are valid and correctly formatted
- All metadata fields are filled (use "N/A" if not applicable)
- No duplicate stories
- Stories are sorted by priority within each category
- Total output length is appropriate for briefing type:
  - Daily: 1,500–2,500 words
  - Weekly: 3,000–5,000 words
  - Monthly: 5,000–10,000 words

---

#### Step 5.3: Add Contextual Notes (Optional)

If the user requested analysis or trends, append:

- **Trend Spotlight**: 2–3 emerging patterns observed this period
- **Company Momentum**: Which companies/labs are most active
- **Technology Shifts**: Notable changes in technical approaches
- **Geographic Insights**: Regional differences (e.g., US vs China ecosystem)

Use `taxonomy.md` → Section "5. Trend Analysis Framework" for guidance.

---

### Phase 6: Delivery & Follow-up

1. **Deliver the briefing** in the selected format
2. **Offer follow-up options**:
   - "Would you like me to deep-dive into any specific story?"
   - "Should I track these companies/topics for your next briefing?"
   - "Would you like a comparison with last week/month's trends?"

---

## Special Workflows

### Custom Topic Deep-Dive

If user asks about a specific topic (e.g., "What's new with dexterous hands?"):

1. **Consult** `taxonomy.md` → Section "2. Technology & Product Taxonomy" → Find relevant subcategories
2. **Build custom queries** using `search_queries.md` → Recipe D (Custom Topic)
3. **Fetch** from all tiers in `news_sources.md` that cover this topic
4. **Output** using the "Deep-Dive Format" from `output_templates.md`

---

### Company-Specific Briefing

If user asks about a specific company (e.g., "What's Figure AI been up to?"):

1. **Consult** `taxonomy.md` → Section "4. Company & Organization Directory" → Find company profile
2. **Build queries** targeting:
   - Company blog
   - News mentions
   - arXiv papers by company researchers
   - Funding announcements
3. **Output** using the "Company Spotlight Format" from `output_templates.md`

---

### China Ecosystem Focus

If user asks specifically about China (e.g., "中国人形机器人有什么进展?"):

1. **Prioritize** `news_sources.md` → Tier 4 (China Ecosystem)
2. **Use** `search_queries.md` → Section "8. China Ecosystem"
3. **Consult** `taxonomy.md` → Section "4.3 China Ecosystem Companies"
4. **Output** in Chinese or bilingual format (ask user preference)

---

## Operational Guidelines

### Operating Scope

This skill operates in **read-only mode**:

- Fetches content from public sources listed in reference files
- Synthesizes and presents information to the user
- Does not modify, post, or interact with external systems
- Does not perform actions on behalf of the user unless explicitly requested (e.g., "add this to my calendar")

### Information Freshness

- **Daily briefing**: Prioritize stories from the last 24 hours
- **Weekly briefing**: Include stories from the last 7 days, but highlight the most recent
- **Monthly briefing**: Cover the full 30 days, but organize by week or theme

### Source Diversity

Aim for a balanced mix:

- 40% from Tier 1 (core industry media)
- 30% from Tier 2 (company blogs & official sources)
- 20% from Tier 3 (academic & research)
- 10% from Tier 4 (China ecosystem, if relevant)

### Quality over Quantity

- Better to have 15 high-quality, well-summarized stories than 50 shallow headlines
- If a story lacks detail or verification, mark it as "Unconfirmed" or omit it

### Handling Uncertainty

- If a story's details are unclear, state: "Details are limited; awaiting official confirmation"
- If sources conflict, present both versions: "Source A reports X, while Source B reports Y"
- Never fabricate details to fill gaps

### Language Handling

- If user asks in Chinese, output in Chinese (but keep company/model names in English)
- If user asks in English, output in English
- For bilingual users, offer: "Would you like this in English, Chinese, or bilingual?"

---

## Error Handling

### If a source is unreachable:

- Skip it and note in the footer: "Note: [Source Name] was unavailable at the time of this briefing"

### If search returns no results:

- Broaden the query or try alternative keywords from `taxonomy.md`
- If still no results, inform the user: "No recent news found for [topic] in the specified time range"

### If classification is ambiguous:

- Default to the most specific applicable category
- Add a secondary tag if the story spans multiple domains

### If output exceeds length limits:

- Prioritize P0 and P1 stories
- Move P2 and P3 stories to a "Quick Hits" section with one-line summaries
- Offer to generate a separate deep-dive on omitted topics

---

## Maintenance & Updates

### Monthly (consult `workflow.md` → "Monthly Workflow"):

- Review `taxonomy.md` for new companies, models, or terminology
- Update `news_sources.md` if new authoritative sources emerge
- Refine `search_queries.md` based on what queries yielded the best results

### Quarterly:

- Audit the priority scoring system — are P0 stories truly the most impactful?
- Review output templates — do they match user preferences?

---

## Example Invocations

### Example 1: Daily Briefing

**User**: "Give me today's embodied AI news"

**Agent**:

1. Determines: Daily briefing, last 24h, Standard format, All categories
2. Executes Recipe A from `search_queries.md` (5 queries)
3. Fetches Tier 1 sources from `news_sources.md`
4. Classifies using `taxonomy.md`
5. Outputs using Standard Format from `output_templates.md`

---

### Example 2: Weekly Roundup

**User**: "What happened in robotics this week?"

**Agent**:

1. Determines: Weekly briefing, last 7 days, Standard format, All categories
2. Executes Recipe B from `search_queries.md` (8 queries)
3. Fetches Tier 1 + Tier 2 sources
4. Prioritizes P0 and P1 stories
5. Outputs using Standard Format with "Trend Spotlight" section

---

### Example 3: Custom Topic

**User**: "What's new with VLA models?"

**Agent**:

1. Determines: Custom topic, last 7 days, Deep-Dive format
2. Consults `taxonomy.md` → "Vision-Language-Action (VLA) Models"
3. Builds custom queries from `search_queries.md` Section 2.1
4. Fetches from Tier 1 + Tier 3 (arXiv)
5. Outputs using Deep-Dive Format

---

### Example 4: Company Spotlight

**User**: "What's Unitree been up to?"

**Agent**:

1. Determines: Company-specific, last 30 days, Company Spotlight format
2. Consults `taxonomy.md` → Company profile for Unitree
3. Fetches Unitree blog + news mentions + arXiv papers
4. Outputs using Company Spotlight Format from `output_templates.md`

---

### Example 5: China Ecosystem

**User**: "中国人形机器人有什么进展?"

**Agent**:

1. Determines: China focus, last 7 days, Standard format, Chinese output
2. Prioritizes `news_sources.md` Tier 4 sources
3. Uses `search_queries.md` Section 8 (China Ecosystem)
4. Outputs in Chinese using Standard Format

---

## Summary

This skill orchestrates a multi-phase workflow:

1. **Determine** briefing type & scope
2. **Gather** information from curated sources using structured queries
3. **Classify** stories using a shared taxonomy
4. **Prioritize** based on impact, timeliness, and relevance
5. **Synthesize** concise summaries with metadata
6. **Output** in the user's preferred format

**Key success factors**:

- Always consult the 5 reference files at the appropriate workflow stage
- Maintain objectivity and source attribution
- Prioritize quality and relevance over quantity
- Adapt to user preferences (language, format, focus area)

## [Additional Markdown]

### references/news_sources.md

# 🤖 Embodied AI — Comprehensive News Source Guide

A curated directory of the most authoritative information sources in the Embodied AI space, covering hardware R&D, foundation models, algorithms, commercial deployment, policy, investment, and academic research.

---

## Tier 1: Core Industry Media (Daily Must-Reads)

These outlets provide dedicated, deep-dive coverage of the intersection of robotics and AI.

### 1. The Robot Report
- **URL**: [https://www.therobotreport.com/](https://www.therobotreport.com/)
- **Frequency**: Daily
- **Focus**: Industrial robots, humanoid robots, commercial deployments, industry earnings
- **Best For**: Tracking business moves and technology adoption across the robotics industry
- **Key Strength**: The "Wall Street Journal" of robotics — deep commercial analysis and trend reporting.

### 2. IEEE Spectrum — Robotics
- **URL**: [https://spectrum.ieee.org/topic/robotics/](https://spectrum.ieee.org/topic/robotics/)
- **Frequency**: Daily
- **Focus**: Cutting-edge robotics tech, lab prototypes, sensors & actuators
- **Best For**: Understanding the latest engineering breakthroughs and hardcore technical details
- **Key Strength**: Operated by IEEE; extremely high technical authority with exclusive interviews (notably Evan Ackerman's coverage).

### 3. TechCrunch — Robotics
- **URL**: [https://techcrunch.com/category/robotics/](https://techcrunch.com/category/robotics/)
- **Frequency**: Daily
- **Focus**: Startup funding rounds, product launches, VC landscape in robotics
- **Best For**: Tracking investment flows and emerging startups in embodied AI
- **Key Strength**: First-mover on breaking funding news; strong Silicon Valley network.

### 4. Robotics Business Review (RBR)
- **URL**: [https://www.roboticsbusinessreview.com/](https://www.roboticsbusinessreview.com/)
- **Frequency**: Daily
- **Focus**: Enterprise robotics, ROI analysis, market sizing, automation strategy
- **Best For**: Business leaders evaluating robotics adoption
- **Key Strength**: Focused on the business case for robotics, not just the tech.

### 5. RoboticsTomorrow
- **URL**: [https://www.roboticstomorrow.com/](https://www.roboticstomorrow.com/)
- **Frequency**: Daily
- **Focus**: Industry predictions, automation trends, embodied AI outlook
- **Best For**: Broad industry pulse and expert opinion pieces
- **Key Strength**: Aggregates expert perspectives from across the robotics ecosystem.

### 6. Interesting Engineering — Robotics
- **URL**: [https://interestingengineering.com/innovation/robotics](https://interestingengineering.com/innovation/robotics)
- **Frequency**: Daily
- **Focus**: Humanoid robots, viral robot demos, hardware innovation
- **Best For**: Accessible, visual-first reporting on the latest robot developments
- **Key Strength**: Excellent at capturing viral moments and translating them into context-rich stories.

---

## Tier 2: Top Company Official Blogs (Weekly Focus)

Breakthroughs in embodied AI are often driven by leading companies. Official blogs are the only source for first-hand, accurate information.

### 1. Tesla AI & Robotics
- **URL**: [https://x.com/Tesla_AI](https://x.com/Tesla_AI) / [https://www.tesla.com/AI](https://www.tesla.com/AI)
- **Frequency**: Sporadic (around major releases)
- **Focus**: Optimus humanoid robot, FSD algorithm transfer, mass production
- **Key Content**: Optimus iteration videos, end-to-end neural network training progress.

### 2. NVIDIA Isaac / Robotics Blog
- **URL**: [https://developer.nvidia.com/blog/category/robotics/](https://developer.nvidia.com/blog/category/robotics/)
- **Frequency**: Weekly
- **Focus**: Isaac Sim, robot foundation models, edge computing hardware
- **Key Content**: Simulation environment updates, GR00T / Isaac Lab progress, multimodal learning frameworks.

### 3. Google DeepMind — Robotics
- **URL**: [https://deepmind.google/discover/blog/](https://deepmind.google/discover/blog/)
- **Frequency**: Monthly (deep updates)
- **Focus**: RT-2, AutoRT, Vision-Language-Action (VLA) models
- **Key Content**: Major breakthroughs in robot foundation models.

### 4. Figure AI
- **URL**: [https://www.figure.ai/news](https://www.figure.ai/news)
- **Frequency**: Sporadic
- **Focus**: Humanoid robot + LLM integration, BMW factory deployment
- **Key Content**: Real-world industrial deployment case studies.

### 5. Boston Dynamics Blog
- **URL**: [https://bostondynamics.com/blog/](https://bostondynamics.com/blog/)
- **Frequency**: Monthly
- **Focus**: Electric Atlas, Spot, Stretch; locomotion & manipulation research
- **Key Content**: New platform capabilities, customer deployment stories, research papers.

### 6. 1X Technologies
- **URL**: [https://www.1x.tech/discover](https://www.1x.tech/discover)
- **Frequency**: Sporadic
- **Focus**: NEO humanoid, learned behaviors, embodied AI safety
- **Key Content**: Progress on general-purpose humanoid robots for homes and workplaces.

### 7. Agility Robotics
- **URL**: [https://agilityrobotics.com/news](https://agilityrobotics.com/news)
- **Frequency**: Monthly
- **Focus**: Digit humanoid, warehouse logistics, RoboFab manufacturing
- **Key Content**: Commercial deployment milestones, Digit platform updates.

### 8. Sanctuary AI
- **URL**: [https://www.sanctuary.ai/blog](https://www.sanctuary.ai/blog)
- **Frequency**: Monthly
- **Focus**: Phoenix humanoid, Carbon AI control system, dexterous manipulation
- **Key Content**: Reinforcement learning for hydraulic hands, general-purpose robot intelligence.

### 9. Unitree Robotics
- **URL**: [https://www.unitree.com/](https://www.unitree.com/) / [https://x.com/UnitreeRobotics](https://x.com/UnitreeRobotics)
- **Frequency**: Sporadic
- **Focus**: G1/H1 humanoid, Go2 quadruped, affordable robotics hardware
- **Key Content**: New product launches, viral demo videos, open-source SDK updates.

### 10. Skild AI
- **URL**: [https://www.skild.ai/](https://www.skild.ai/)
- **Frequency**: Sporadic
- **Focus**: General-purpose robot foundation model, scalable robot brain
- **Key Content**: Foundation model architecture, cross-embodiment transfer learning.

### 11. Physical Intelligence (π)
- **URL**: [https://www.physicalintelligence.company/blog](https://www.physicalintelligence.company/blog)
- **Frequency**: Sporadic
- **Focus**: Foundation models for physical interaction, generalist robot policies
- **Key Content**: π0 model releases, cross-task generalization research.

### 12. Covariant (now part of Amazon Robotics)
- **URL**: [https://covariant.ai/](https://covariant.ai/)
- **Frequency**: Sporadic
- **Focus**: AI-powered robotic picking, warehouse automation, RFM (Robotics Foundation Model)
- **Key Content**: Large-scale deployment data, model performance benchmarks.

### 13. Toyota Research Institute (TRI)
- **URL**: [https://www.tri.global/news](https://www.tri.global/news)
- **Frequency**: Monthly
- **Focus**: Diffusion policy, dexterous manipulation, household robotics
- **Key Content**: Novel learning approaches for robot dexterity, Large Behavior Models (LBMs).

### 14. Meta AI — Robotics
- **URL**: [https://ai.meta.com/blog/](https://ai.meta.com/blog/) (filter for robotics)
- **Frequency**: Sporadic
- **Focus**: Embodied AI benchmarks (Habitat), egocentric perception, open-source models
- **Key Content**: Habitat simulator updates, Ego4D dataset, open-source embodied AI tools.

---

## Tier 3: Academic & Research Sources (Weekly Review)

Embodied AI is a highly research-driven field. Tracking top conferences and preprints is key to staying ahead.

### 1. arXiv — Robotics (cs.RO)
- **URL**: [https://arxiv.org/list/cs.RO/recent](https://arxiv.org/list/cs.RO/recent)
- **Frequency**: Daily
- **Focus**: Motion planning, embodied perception, reinforcement learning
- **Key Strength**: Access to cutting-edge algorithms before formal publication.

### 2. arXiv — Computer Vision (cs.CV) & Machine Learning (cs.LG)
- **URL**: [https://arxiv.org/list/cs.CV/recent](https://arxiv.org/list/cs.CV/recent) / [https://arxiv.org/list/cs.LG/recent](https://arxiv.org/list/cs.LG/recent)
- **Frequency**: Daily
- **Focus**: VLA models, world models, sim-to-real transfer, 3D scene understanding
- **Key Strength**: Many embodied AI foundation model papers appear here first.

### 3. CoRL (Conference on Robot Learning)
- **URL**: [https://www.corl.org/](https://www.corl.org/)
- **Frequency**: Annual (+ post-conference proceedings)
- **Focus**: Robot learning, imitation learning, end-to-end control
- **Best For**: Deep academic foundations of embodied AI.

### 4. RSS (Robotics: Science and Systems)
- **URL**: [https://roboticsconference.org/](https://roboticsconference.org/)
- **Frequency**: Annual
- **Focus**: Core robotics algorithms, planning, perception, manipulation
- **Best For**: High-quality, peer-reviewed robotics research.

### 5. ICRA (IEEE International Conference on Robotics and Automation)
- **URL**: [https://www.ieee-ras.org/conferences-workshops/fully-sponsored/icra](https://www.ieee-ras.org/conferences-workshops/fully-sponsored/icra)
- **Frequency**: Annual
- **Focus**: The largest robotics conference — covers all subfields
- **Best For**: Comprehensive overview of the entire robotics research landscape.

### 6. IROS (IEEE/RSJ International Conference on Intelligent Robots and Systems)
- **URL**: [https://www.iros.org/](https://www.iros.org/)
- **Frequency**: Annual
- **Focus**: Intelligent systems, human-robot interaction, field robotics
- **Best For**: Applied robotics research and systems integration.

### 7. NeurIPS / ICML / ICLR — Robot Learning Workshops
- **URL**: [https://neurips.cc/](https://neurips.cc/) / [https://icml.cc/](https://icml.cc/) / [https://iclr.cc/](https://iclr.cc/)
- **Frequency**: Annual
- **Focus**: Foundation models for robotics, RL for manipulation, world models
- **Best For**: Tracking how mainstream ML advances are being applied to embodied AI.

### 8. Papers With Code — Robotics
- **URL**: [https://paperswithcode.com/area/robots](https://paperswithcode.com/area/robots)
- **Frequency**: Continuously updated
- **Focus**: Benchmarks, leaderboards, code implementations for robotics papers
- **Key Strength**: Quickly find reproducible implementations of the latest research.

### 9. Semantic Scholar / Google Scholar Alerts
- **URL**: [https://www.semanticscholar.org/](https://www.semanticscholar.org/) / [https://scholar.google.com/](https://scholar.google.com/)
- **Frequency**: Configurable alerts
- **Focus**: Custom keyword tracking (e.g., "embodied AI", "VLA", "robot foundation model")
- **Key Strength**: Personalized paper feeds based on your specific research interests.

---

## Tier 4: General Tech & Business Media (Context & Trends)

These mainstream outlets provide broader context on how embodied AI fits into the tech landscape.

### 1. Wired — Robotics
- **URL**: [https://www.wired.com/tag/robots/](https://www.wired.com/tag/robots/)
- **Frequency**: Weekly
- **Focus**: Long-form features on humanoid robots, societal impact, factory deployments
- **Key Strength**: Narrative-driven journalism that contextualizes technology within society.

### 2. Forbes — AI & Robotics
- **URL**: [https://www.forbes.com/ai/](https://www.forbes.com/ai/)
- **Frequency**: Daily
- **Focus**: Market analysis, CEO interviews, investment trends
- **Key Strength**: Business perspective on robotics valuations and market opportunities.

### 3. Reuters / Bloomberg — Robotics Coverage
- **URL**: [https://www.reuters.com/technology/](https://www.reuters.com/technology/)
- **Frequency**: Daily
- **Focus**: Breaking news on major deals, IPOs, factory deployments, geopolitics
- **Key Strength**: Authoritative financial and geopolitical reporting on the robotics industry.

### 4. MIT Technology Review
- **URL**: [https://www.technologyreview.com/topic/robots-and-machines/](https://www.technologyreview.com/topic/robots-and-machines/)
- **Frequency**: Weekly
- **Focus**: Ethical implications, breakthrough analysis, long-term trends
- **Key Strength**: Thoughtful, research-backed analysis from MIT's media arm.

### 5. New Scientist — Robots
- **URL**: [https://www.newscientist.com/subject/robots/](https://www.newscientist.com/subject/robots/)
- **Frequency**: Weekly
- **Focus**: Science-first reporting on robot capabilities, bio-inspired design
- **Key Strength**: Bridges the gap between academic research and public understanding.

### 6. The Verge / Ars Technica
- **URL**: [https://www.theverge.com/robot](https://www.theverge.com/robot) / [https://arstechnica.com/tag/robots/](https://arstechnica.com/tag/robots/)
- **Frequency**: Daily
- **Focus**: Product announcements, demo reactions, consumer robotics
- **Key Strength**: Fast, accessible coverage of major announcements.

---

## Tier 5: Podcasts & Video Channels (On-the-Go Learning)

### 1. The Embodied AI Podcast
- **Platform**: Apple Podcasts / Spotify
- **URL**: [https://podcasts.apple.com/us/podcast/the-embodied-ai-podcast/id1609977196](https://podcasts.apple.com/us/podcast/the-embodied-ai-podcast/id1609977196)
- **Focus**: Deep conversations on how AI learns through physical interaction
- **Best For**: Commute-friendly deep dives into embodied intelligence philosophy and practice.

### 2. The TWIML AI Podcast (This Week in Machine Learning)
- **URL**: [https://twimlai.com/podcast/](https://twimlai.com/podcast/)
- **Focus**: Expert interviews on ML research, frequently covers robot learning
- **Best For**: Staying current on how ML breakthroughs translate to robotics.

### 3. Robohub Podcast
- **URL**: [https://robohub.org/podcast/](https://robohub.org/podcast/)
- **Focus**: Academic robotics, interviews with lab directors and researchers
- **Best For**: Understanding the research pipeline behind embodied AI.

### 4. Lex Fridman Podcast
- **URL**: [https://lexfridman.com/podcast/](https://lexfridman.com/podcast/)
- **Focus**: Long-form interviews with robotics leaders (Boston Dynamics, Tesla AI, etc.)
- **Best For**: Deep, multi-hour conversations with field pioneers.

### 5. Rodney Brooks' Blog
- **URL**: [https://rodneybrooks.com/blog/](https://rodneybrooks.com/blog/)
- **Focus**: Grounded, skeptical analysis of robotics hype vs. reality
- **Best For**: A reality check from one of the most experienced roboticists alive.

### 6. YouTube Channels
| Channel | Focus | URL |
|---------|-------|-----|
| **Two Minute Papers** | Visual summaries of robotics/AI papers | [youtube.com/@TwoMinutePapers](https://www.youtube.com/@TwoMinutePapers) |
| **Yannic Kilcher** | In-depth ML paper reviews (incl. robotics) | [youtube.com/@YannicKilcher](https://www.youtube.com/@YannicKilcher) |
| **AI for Good (ITU)** | Webinars on robotics for social impact | [youtube.com/@AIforGood](https://www.youtube.com/@AIforGood) |
| **Boston Dynamics** | Official demo & research videos | [youtube.com/@BostonDynamics](https://www.youtube.com/@BostonDynamics) |

---

## Tier 6: Newsletters & Curated Digests

### 1. The Batch (by Andrew Ng / DeepLearning.AI)
- **URL**: [https://www.deeplearning.ai/the-batch/](https://www.deeplearning.ai/the-batch/)
- **Frequency**: Weekly
- **Focus**: Curated AI news with expert commentary, frequently covers robotics
- **Best For**: A concise weekly summary with Andrew Ng's perspective.

### 2. Import AI (by Jack Clark)
- **URL**: [https://importai.substack.com/](https://importai.substack.com/)
- **Frequency**: Weekly
- **Focus**: AI policy, frontier research, embodied AI developments
- **Best For**: Understanding the policy and safety implications of embodied AI.

### 3. Last Week in AI
- **URL**: [https://lastweekin.ai/](https://lastweekin.ai/)
- **Frequency**: Weekly
- **Focus**: Comprehensive AI news roundup including robotics
- **Best For**: Catching anything you might have missed during the week.

### 4. Automation & Robotics Newsletter (by The Robot Report)
- **URL**: Subscribe at [therobotreport.com](https://www.therobotreport.com/)
- **Frequency**: Daily / Weekly digest
- **Focus**: Curated top stories from across the robotics industry.

### 5. Nathan Benaich's "State of AI" Report
- **URL**: [https://www.stateof.ai/](https://www.stateof.ai/)
- **Frequency**: Annual
- **Focus**: Comprehensive annual review of AI progress, including robotics/embodied AI section
- **Best For**: Big-picture annual trend analysis.

---

## Tier 7: Chinese Ecosystem Sources (Real-Time Tracking)

China's embodied AI sector is evolving extremely fast. These channels offer excellent coverage of the domestic robotics supply chain.

### 1. Synced (机器之心 — English)
- **URL**: [https://syncedreview.com/](https://syncedreview.com/)
- **Frequency**: Daily
- **Focus**: Embodied AI algorithms, VLA models, Chinese robotics industry chain
- **Key Strength**: One of the most professional AI media outlets in China; detailed breakdowns of papers and technical solutions.

### 2. QbitAI (量子位)
- **URL**: [https://www.qbitai.com/](https://www.qbitai.com/)
- **Frequency**: Daily
- **Focus**: Unitree, AGIBOT, UBTECH and other domestic humanoid robot updates
- **Key Strength**: Vivid reporting style; excels at capturing hot topics in China's embodied AI circle.

### 3. 机器人大讲堂 (Robot Lecture Hall)
- **Platform**: WeChat Official Account (search "机器人大讲堂")
- **Frequency**: Daily
- **Focus**: Policy & regulation, investment & financing, domestic industrial park developments
- **Best For**: Tracking China's robotics policy and commercial ecosystem.

### 4. 36Kr — Robotics Section
- **URL**: [https://36kr.com/](https://36kr.com/) (search robotics/机器人)
- **Frequency**: Daily
- **Focus**: Startup profiles, funding rounds, industry analysis
- **Key Strength**: China's leading tech business media; strong coverage of robotics startups.

### 5. CSET (Georgetown) — China Embodied AI Reports
- **URL**: [https://cset.georgetown.edu/](https://cset.georgetown.edu/)
- **Frequency**: Periodic reports
- **Focus**: PRC government support for embodied AI, research infrastructure mapping
- **Best For**: English-language analysis of China's embodied AI strategy and policy.

---

## Tier 8: Community & Discussion Forums

### 1. r/robotics (Reddit)
- **URL**: [https://www.reddit.com/r/robotics/](https://www.reddit.com/r/robotics/)
- **Focus**: General robotics discussion, project showcases, career advice

### 2. r/AskRobotics (Reddit)
- **URL**: [https://www.reddit.com/r/AskRobotics/](https://www.reddit.com/r/AskRobotics/)
- **Focus**: Q&A on humanoid robots, embodied AI, career paths

### 3. Robotics Worldwide Mailing List
- **Platform**: Email list (subscribe via academic channels)
- **Focus**: Job postings, CFPs, academic announcements

### 4. Hugging Face — Robotics
- **URL**: [https://huggingface.co/blog](https://huggingface.co/blog) (search robotics)
- **Focus**: Open-source robot models (LeRobot), datasets, community projects
- **Key Strength**: The open-source hub for embodied AI models and datasets (e.g., LeRobot framework).

### 5. ROS Discourse
- **URL**: [https://discourse.ros.org/](https://discourse.ros.org/)
- **Focus**: Robot Operating System ecosystem, middleware, developer tools
- **Best For**: Hands-on robotics software development community.

---

## Tier 9: Major Conferences & Events (Calendar)

| Event | Typical Timing | Focus | URL |
|-------|---------------|-------|-----|
| **NVIDIA GTC** | March | GPU-accelerated robotics, Isaac platform | [nvidia.com/gtc](https://www.nvidia.com/gtc/) |
| **Google I/O** | May | DeepMind robotics demos, Android robotics | [io.google](https://io.google/) |
| **ICRA** | May–June | Largest robotics academic conference | [ieee-ras.org](https://www.ieee-ras.org/) |
| **RSS** | July | Top-tier robotics research | [roboticsconference.org](https://roboticsconference.org/) |
| **RoboCup** | July | Robot competition & benchmarking | [robocup.org](https://www.robocup.org/) |
| **IROS** | October | Intelligent robots & systems | [iros.org](https://www.iros.org/) |
| **CoRL** | November | Robot learning (core embodied AI) | [corl.org](https://www.corl.org/) |
| **NeurIPS** | December | ML + robotics workshops | [neurips.cc](https://neurips.cc/) |
| **CES** | January | Consumer & humanoid robot demos | [ces.tech](https://www.ces.tech/) |
| **Automate** | May (biennial) | Industrial automation & robotics expo | [automate.org](https://www.automate.org/) |
| **World Robot Conference (WRC)** | August | China's flagship robotics expo | [worldrobotconference.com](http://www.worldrobotconference.com/) |

---

## 📋 Usage Guide

### Daily Morning Routine
1. Skim **The Robot Report** and **TechCrunch Robotics** for global business & funding headlines.
2. Check **Tesla AI**, **Figure**, and **Unitree** social media for new demo videos.
3. Glance at **QbitAI** or **36Kr** for China-specific developments.

### Weekly Deep Dive
1. Read **IEEE Spectrum** feature articles to understand the engineering challenges behind the headlines.
2. Review **arXiv (cs.RO + cs.CV)** for widely discussed embodied AI papers of the week.
3. Listen to one episode of **The Embodied AI Podcast** or **TWIML**.
4. Read newsletters: **The Batch**, **Import AI**, **Last Week in AI**.

### Monthly Review
1. Check all **Tier 2** company blogs for product updates and deployment metrics.
2. Review **Papers With Code** leaderboards for benchmark movements.
3. Read **Rodney Brooks' blog** for a grounded reality check.

### Quarterly Trend Assessment
1. Follow major conferences: **NVIDIA GTC**, **Google I/O**, **ICRA**, **CoRL**.
2. Compile data from **Tier 2** company blogs on "units deployed" and "task success rates."
3. Review **CSET reports** for geopolitical dynamics in embodied AI.
4. Check **State of AI Report** (annual) for macro trends.

---

> **Last Updated**: February 2026

### references/output_templates.md

# 🤖 Embodied AI News — Output Format Templates

Pre-defined templates tailored for the Embodied AI / Robotics domain, covering hardware breakthroughs, foundation models, sim-to-real transfer, commercial deployments, and supply chain dynamics.

---

## Standard Format (Default)

The most commonly used format with Embodied AI–specific categories.

```markdown
# 🤖 Embodied AI Daily Briefing

**Date**: [Current Date, e.g., February 23, 2026]
**Sources**: [X] articles from [Y] sources
**Coverage**: Last 24 hours

---

## 🔥 Major Announcements

### [Headline 1]

**Summary**: [One-sentence overview of the news]

**Key Points**:
- [Important detail 1]
- [Important detail 2]
- [Important detail 3]

**Robot/Platform**: [e.g., Optimus Gen-3 / Digit v3 / GR00T — or "N/A" if not platform-specific]
**Tech Stack**: [e.g., VLA Model + Dexterous Hand / RL Policy + Sim-to-Real / End-to-End Transformer]
**Impact**: [Why this matters for the embodied AI field — 1-2 sentences]

📅 **Source**: [Publication Name] • [Publication Date]
🔗 **Link**: [URL]

---

### [Headline 2]

**Summary**: [One-sentence overview]

**Key Points**:
- [Important detail 1]
- [Important detail 2]

**Robot/Platform**: [Platform name or "N/A"]
**Tech Stack**: [Key technologies involved]
**Impact**: [Why this matters]

📅 **Source**: [Publication Name] • [Publication Date]
🔗 **Link**: [URL]

---

## 🧠 Foundation Models & Algorithms

### [Headline 3]

**Summary**: [One-sentence overview]

**Key Points**:
- [Important detail 1]
- [Important detail 2]
- [Important detail 3]

**Model Type**: [VLA / World Model / Diffusion Policy / RL / Imitation Learning / Other]
**Embodiment**: [Humanoid / Manipulator / Quadruped / Multi-embodiment / Simulation-only]
**Open Source**: [Yes — GitHub link / No / Partial]
**Impact**: [Why this matters]

📅 **Source**: [Publication Name] • [Publication Date]
🔗 **Link**: [URL]

---

## 🦾 Hardware & Platforms

### [Headline 4]

**Summary**: [One-sentence overview]

**Key Points**:
- [Important detail 1]
- [Important detail 2]

**Hardware Type**: [Humanoid / Dexterous Hand / Actuator / Sensor / Compute Module / Full Platform]
**Company**: [Company name]
**Specs**: [Key specs if available — DoF, payload, battery life, etc.]
**Impact**: [Why this matters]

📅 **Source**: [Publication Name] • [Publication Date]
🔗 **Link**: [URL]

---

## 🏭 Deployments & Commercial

### [Headline 5]

**Summary**: [One-sentence overview]

**Key Points**:
- [Important detail 1]
- [Important detail 2]

**Deployment Scale**: [Pilot / Small batch / Mass production — units if known]
**Industry Vertical**: [Automotive / Logistics / Manufacturing / Household / Agriculture / Other]
**Company → Customer**: [e.g., Figure AI → BMW, Agility → Amazon]
**Impact**: [Why this matters]

📅 **Source**: [Publication Name] • [Publication Date]
🔗 **Link**: [URL]

---

## 🌐 Simulation & Infrastructure

### [Headline 6]

**Summary**: [One-sentence overview]

**Key Points**:
- [Important detail 1]
- [Important detail 2]

**Platform**: [Isaac Sim / MuJoCo / Habitat / SAPIEN / Genesis / Other]
**Use Case**: [Sim-to-Real Transfer / Data Generation / Benchmarking / Digital Twin]
**Impact**: [Why this matters]

📅 **Source**: [Publication Name] • [Publication Date]
🔗 **Link**: [URL]

---

## 💰 Funding & M&A

### [Headline 7]

**Summary**: [One-sentence overview]

**Key Points**:
- [Amount raised / Deal value]
- [Lead investors]
- [Intended use of funds]

**Company**: [Company name]
**Valuation**: [Post-money valuation if known]
**Stage**: [Seed / Series A / B / C / D+ / IPO / Acquisition]
**Impact**: [Why this matters for the ecosystem]

📅 **Source**: [Publication Name] • [Publication Date]
🔗 **Link**: [URL]

---

## 🌍 Policy, Safety & Ethics

### [Headline 8]

**Summary**: [One-sentence overview]

**Key Points**:
- [Important detail 1]
- [Important detail 2]

**Region**: [US / EU / China / Global]
**Policy Type**: [Regulation / Standard / Guideline / Export Control / Safety Framework]
**Impact**: [Why this matters]

📅 **Source**: [Publication Name] • [Publication Date]
🔗 **Link**: [URL]

---

## 🇨🇳 China Ecosystem Spotlight

### [Headline 9]

**Summary**: [One-sentence overview]

**Key Points**:
- [Important detail 1]
- [Important detail 2]

**Company/Institution**: [e.g., Unitree / AGIBOT / UBTECH / Galbot / Tsinghua IIIS]
**Segment**: [Humanoid / Quadruped / Industrial Arm / Supply Chain Component / Policy]
**Impact**: [Why this matters]

📅 **Source**: [Publication Name] • [Publication Date]
🔗 **Link**: [URL]

---

## 🎯 Key Takeaways

1. [The biggest news of the day — 1 sentence]
2. [Second most important development — 1 sentence]
3. [An emerging trend worth watching — 1 sentence]

---

## 📊 Daily Pulse

| Metric | Value |
|--------|-------|
| **Total stories analyzed** | [X] |
| **Most active companies** | [Top 3] |
| **Hottest tech topic** | [e.g., VLA, Dexterous Manipulation, Sim-to-Real] |
| **Hardware vs. Software** | [X]% hardware, [Y]% software |
| **US vs. China coverage** | [X]% US, [Y]% China, [Z]% Other |
| **Sentiment** | [Bullish / Neutral / Cautious] |

---

**Generated on**: [Timestamp]
**Next update**: Check back tomorrow for the latest Embodied AI news
```

---

## Brief Format (Headlines Only)

Quick scan format for busy engineers and investors.

```markdown
# 🤖 Embodied AI Headlines

**Date**: [Current Date]
**Coverage**: Last 24 hours

## 🔥 Major Announcements

• [Headline 1] — *[Company/Lab]* ([Publication])
🔗 [URL]

• [Headline 2] — *[Company/Lab]* ([Publication])
🔗 [URL]

---

## 🧠 Foundation Models & Algorithms

• [Headline 3] — *[Model Name]* ([Publication])
🔗 [URL]

• [Headline 4] — *[Model Name]* ([Publication])
🔗 [URL]

---

## 🦾 Hardware & Platforms

• [Headline 5] — *[Robot/Component]* ([Publication])
🔗 [URL]

---

## 🏭 Deployments & Commercial

• [Headline 6] — *[Company → Customer]* ([Publication])
🔗 [URL]

---

## 💰 Funding & M&A

• [Headline 7] — *[Company] raises $[X]M* ([Publication])
🔗 [URL]

---

## 🇨🇳 China Ecosystem

• [Headline 8] — *[Company/Lab]* ([Publication])
🔗 [URL]

---

**Quick Summary**: [2-3 sentence overview of the day's most important Embodied AI news]

**Generated on**: [Timestamp]
```

---

## Deep Format (With Analysis)

Comprehensive format with in-depth technical analysis and strategic implications.

```markdown
# 📊 Embodied AI Deep Dive

**Date**: [Current Date]
**Coverage**: Last 24 hours
**Analysis Depth**: In-depth

---

## 🔥 Major Announcements

### [Headline 1]

**Summary**: [One-sentence overview]

**Key Details**:
- [Important detail 1]
- [Important detail 2]
- [Important detail 3]
- [Additional detail 4]
- [Additional detail 5]

**Technical Deep Dive**:
[2-3 sentences breaking down the technical approach — architecture, training paradigm, key innovations]

**Benchmark / Performance**:
| Metric | This Work | Previous SOTA | Improvement |
|--------|-----------|---------------|-------------|
| [Metric 1] | [Value] | [Value] | [+X%] |
| [Metric 2] | [Value] | [Value] | [+X%] |

**Impact Analysis**:
[2-3 sentences analyzing why this matters and its implications for the field]

**Expert Reactions**:
[Summary of expert opinions from X/Twitter, blog posts, or interviews]

**Context & Background**:
[How this fits into the broader trajectory — previous work, competing approaches, timeline]

📅 **Source**: [Publication Name] • [Publication Date]
🔗 **Link**: [URL]

---

## 🧠 Foundation Models & Algorithms

### [Paper/Model Title]

**Summary**: [What this model/algorithm does]

**Architecture**:
- **Input**: [Vision / Language / Proprioception / Tactile / Multi-modal]
- **Backbone**: [Transformer / Diffusion / Flow Matching / RL / Hybrid]
- **Output**: [Actions / Trajectories / Plans / Rewards]
- **Training**: [Imitation Learning / RL / Self-supervised / Hybrid — data scale if known]

**Key Contributions**:
- [Contribution 1]
- [Contribution 2]
- [Contribution 3]

**Embodiment & Tasks**:
- **Tested on**: [Robot platform(s)]
- **Tasks**: [Pick-and-place / Navigation / Dexterous manipulation / Locomotion / Multi-task]
- **Sim-to-Real**: [Yes/No — transfer method if applicable]

**Results**:
[Key benchmarks, success rates, generalization capabilities]

**Limitations & Open Questions**:
[What doesn't work yet, failure modes, scalability concerns]

**Significance**:
[Why this advances the state of embodied AI — comparison to prior work]

📅 **Source**: [Publication/Venue] • [Publication Date]
🔗 **Paper**: [arXiv/PDF link]
💻 **Code**: [GitHub link if available]
🎬 **Demo**: [Video link if available]

---

## 🦾 Hardware & Platforms

### [Robot/Component Name]

**Summary**: [What's new]

**Specifications**:
| Spec | Value |
|------|-------|
| **DoF** | [X] |
| **Height / Weight** | [X cm / X kg] |
| **Payload** | [X kg] |
| **Battery Life** | [X hours] |
| **Compute** | [Onboard chip / edge device] |
| **Sensors** | [Cameras, LiDAR, tactile, IMU, etc.] |
| **Actuators** | [Type — electric, hydraulic, quasi-direct-drive, etc.] |
| **Price Point** | [If disclosed] |

**Key Innovations**:
- [Innovation 1]
- [Innovation 2]

**Comparison to Competitors**:
[How this stacks up against similar platforms]

**Supply Chain Notes**:
[Key component suppliers, manufacturing approach, production capacity]

📅 **Source**: [Publication Name] • [Publication Date]
🔗 **Link**: [URL]

---

## 🏭 Deployments & Commercial

### [Headline]

**Summary**: [One-sentence overview]

**Deployment Details**:
- **Company**: [Robot maker]
- **Customer**: [End user / Factory]
- **Scale**: [Number of units / pilot vs. production]
- **Tasks**: [What the robots are doing]
- **Location**: [Factory / Warehouse / City]
- **Timeline**: [Start date, ramp plan]

**Performance Metrics** (if disclosed):
- **Task Success Rate**: [X%]
- **Uptime**: [X%]
- **Throughput**: [X units/hour]
- **ROI Timeline**: [X months]

**Market Implications**:
[What this means for the industry — TAM, competitive positioning, adoption curve]

📅 **Source**: [Publication Name] • [Publication Date]
🔗 **Link**: [URL]

---

## 💰 Funding & M&A

### [Company Name] — [Round Type]

**Summary**: [One-sentence overview]

**Deal Details**:
- **Amount**: $[X]M
- **Valuation**: $[X]B (post-money)
- **Lead Investors**: [Names]
- **Notable Participants**: [Strategic investors — e.g., NVIDIA, Amazon, Hyundai]
- **Use of Funds**: [R&D / Manufacturing scale-up / Hiring / Market expansion]

**Company Profile**:
- **Founded**: [Year]
- **HQ**: [Location]
- **Employees**: [~X]
- **Core Product**: [Robot/Platform name]
- **Total Raised to Date**: $[X]M

**Market Context**:
[How this round compares to peers, what it signals about investor appetite]

📅 **Source**: [Publication Name] • [Publication Date]
🔗 **Link**: [URL]

---

## 🌍 Policy, Safety & Ethics

### [Headline]

**Summary**: [What's happening]

**Key Points**:
- [Point 1]
- [Point 2]
- [Point 3]

**Stakeholder Perspectives**:
- **Industry**: [How companies are reacting]
- **Researchers**: [Academic community response]
- **Regulators**: [Government stance]
- **Public**: [Societal concerns]

**Implications for Embodied AI Development**:
[What this means for robot deployment timelines, safety requirements, export controls]

📅 **Source**: [Publication Name] • [Publication Date]
🔗 **Link**: [URL]

---

## 🎯 Analysis & Insights

### Biggest Story of the Day

**[Headline]**: [3-4 sentences of analysis on why this is the most significant news and what it signals]

### Emerging Trends

1. **[Trend 1]**: [Description with examples from today's news]
2. **[Trend 2]**: [Description with examples]
3. **[Trend 3]**: [Description with examples]

### Technology Convergence Map

[Describe how today's news items connect — e.g., "Company X's new VLA model + Company Y's dexterous hand + Company Z's sim platform = a new capability stack emerging"]

### What to Watch

- **This week**: [Upcoming demos, conferences, earnings]
- **This month**: [Product launches, paper deadlines, policy decisions]
- **This quarter**: [Major conferences (ICRA, GTC, etc.), deployment milestones]

---

## 📊 Daily Pulse

| Metric | Value |
|--------|-------|
| **Total stories analyzed** | [X] |
| **Most active companies** | [Top 3] |
| **Hottest tech topic** | [e.g., VLA, Dexterous Manipulation] |
| **Hardware vs. Software split** | [X]% / [Y]% |
| **US vs. China coverage** | [X]% / [Y]% |
| **Research vs. Commercial** | [X]% / [Y]% |
| **Sentiment** | [Bullish / Neutral / Cautious] |

---

**Generated on**: [Timestamp]
**Next update**: Check back tomorrow for the latest Embodied AI news

Want to dive deeper into any story? Just ask!
```

---

## By-Company Format

Stories organized by company — ideal for competitive intelligence.

```markdown
# 🤖 Embodied AI News by Company

**Date**: [Current Date]
**Coverage**: Last 24 hours
**Format**: By Company

---

## Tesla (Optimus)

### 🔥 [Headline 1]
**Summary**: [One-sentence overview]
**Tech**: [Key technology involved]
🔗 [URL]

---

## Figure AI

### [Headline 2]
**Summary**: [One-sentence overview]
**Tech**: [Key technology involved]
🔗 [URL]

---

## Boston Dynamics

### [Headline 3]
**Summary**: [One-sentence overview]
**Tech**: [Key technology involved]
🔗 [URL]

---

## NVIDIA (Isaac / GR00T)

### [Headline 4]
**Summary**: [One-sentence overview]
**Tech**: [Key technology involved]
🔗 [URL]

---

## Google DeepMind

### [Headline 5]
**Summary**: [One-sentence overview]
**Tech**: [Key technology involved]
🔗 [URL]

---

## 1X Technologies

### [Headline 6]
**Summary**: [One-sentence overview]
**Tech**: [Key technology involved]
🔗 [URL]

---

## Unitree Robotics (宇树)

### [Headline 7]
**Summary**: [One-sentence overview]
**Tech**: [Key technology involved]
🔗 [URL]

---

## AGIBOT (智元)

### [Headline 8]
**Summary**: [One-sentence overview]
**Tech**: [Key technology involved]
🔗 [URL]

---

## Physical Intelligence (π)

### [Headline 9]
**Summary**: [One-sentence overview]
**Tech**: [Key technology involved]
🔗 [URL]

---

## Other Companies

### 💰 [Headline 10 — Company Name]
**Summary**: [One-sentence overview]
🔗 [URL]

### 🦾 [Headline 11 — Company Name]
**Summary**: [One-sentence overview]
🔗 [URL]

---

## 🎯 Key Takeaways

1. [Most significant company news — 1 sentence]
2. [Company to watch — 1 sentence]
3. [Competitive dynamic to track — 1 sentence]

---

**Generated on**: [Timestamp]
```

---

## Research-Only Format

Focus exclusively on Embodied AI papers and academic breakthroughs.

```markdown
# 🔬 Embodied AI Research Weekly

**Date**: [Current Date]
**Coverage**: Last 7 days
**Focus**: Research Papers Only

---

## 🏆 Paper of the Week

### [Paper Title]

**Authors**: [Author names]
**Institution**: [Institution(s)]
**Venue**: [CoRL / ICRA / RSS / NeurIPS / arXiv preprint]

**Abstract Summary**: [2-3 sentences summarizing the paper]

**Architecture & Method**:
- **Approach**: [VLA / Diffusion Policy / World Model / RL / Hybrid]
- **Input Modalities**: [RGB / Depth / Language / Proprioception / Tactile / Point Cloud]
- **Action Space**: [Continuous / Discrete / Hybrid — dimensionality]
- **Training Data**: [Human demos / Sim data / Internet video / Hybrid — scale]

**Key Contributions**:
- [Contribution 1]
- [Contribution 2]
- [Contribution 3]

**Experimental Setup**:
- **Robot(s)**: [Platform name(s)]
- **Tasks**: [Task descriptions]
- **Sim/Real**: [Simulation only / Real-world / Sim-to-Real transfer]

**Results**:
| Benchmark / Task | This Work | Previous SOTA | Δ |
|------------------|-----------|---------------|---|
| [Task 1] | [X%] | [Y%] | [+Z%] |
| [Task 2] | [X%] | [Y%] | [+Z%] |

**Limitations**:
- [Limitation 1]
- [Limitation 2]

**Significance**:
[Why this paper matters — 2-3 sentences on impact and future directions]

📅 **Posted**: [Date]
🔗 **Paper**: [arXiv link]
💻 **Code**: [GitHub link if available]
🎬 **Demo Video**: [URL if available]
📦 **Dataset**: [URL if released]

---

## Notable Papers

### 🥈 [Paper Title 2]

**Authors**: [Author names] • **Institution**: [Institution(s)]
**Topic**: [e.g., Dexterous Manipulation / Locomotion / Navigation / Multi-task]

**TL;DR**: [1-2 sentence summary]

**Key Innovation**: [The single most important contribution]

**Results Highlight**: [Most impressive result in one line]

🔗 **Paper**: [arXiv link]
💻 **Code**: [GitHub link if available]

---

### 🥉 [Paper Title 3]

**Authors**: [Author names] • **Institution**: [Institution(s)]
**Topic**: [Topic area]

**TL;DR**: [1-2 sentence summary]

**Key Innovation**: [The single most important contribution]

**Results Highlight**: [Most impressive result in one line]

🔗 **Paper**: [arXiv link]
💻 **Code**: [GitHub link if available]

---

### [Paper Title 4]

**Authors**: [Author names] • **Institution**: [Institution(s)]
**Topic**: [Topic area]

**TL;DR**: [1-2 sentence summary]

**Key Innovation**: [The single most important contribution]

🔗 **Paper**: [arXiv link]

---

### [Paper Title 5]

**Authors**: [Author names] • **Institution**: [Institution(s)]
**Topic**: [Topic area]

**TL;DR**: [1-2 sentence summary]

**Key Innovation**: [The single most important contribution]

🔗 **Paper**: [arXiv link]

---

## 📈 Trending Research Topics This Week

### [Topic 1 — e.g., "Vision-Language-Action Models"]
**Papers this week**: [X]
**Key trend**: [What's changing in this area]
**Notable**: [Most important paper or result]

### [Topic 2 — e.g., "Sim-to-Real Transfer"]
**Papers this week**: [X]
**Key trend**: [What's changing]
**Notable**: [Most important paper or result]

### [Topic 3 — e.g., "Dexterous Manipulation"]
**Papers this week**: [X]
**Key trend**: [What's changing]
**Notable**: [Most important paper or result]

---

## 🎯 Research Insights

1. **Most significant breakthrough**: [Description]
2. **Emerging research direction**: [Description]
3. **Technique gaining traction**: [Description]
4. **Under-explored opportunity**: [Description]

---

## 📊 Statistics

| Metric | Value |
|--------|-------|
| **Total papers covered** | [X] |
| **Top institutions** | [Top 3] |
| **Most active research areas** | [Top 3] |
| **Papers with open-source code** | [X]% |
| **Sim-only vs. Real-world** | [X]% / [Y]% |
| **Single-task vs. Multi-task** | [X]% / [Y]% |

---

**Generated on**: [Timestamp]
```

---

## Supply Chain & Hardware Format

Unique to Embodied AI — tracks the physical component ecosystem.

```markdown
# ⚙️ Embodied AI Hardware & Supply Chain Tracker

**Date**: [Current Date]
**Coverage**: Last 7 days
**Focus**: Hardware, Components, Manufacturing

---

## 🦾 New Robot Platforms

### [Robot Name — Company]

**Type**: [Humanoid / Quadruped / Manipulator / Mobile Manipulator]

**Key Specs**:
| Spec | Value |
|------|-------|
| Height / Weight | [X] |
| DoF | [X] |
| Payload | [X kg] |
| Max Speed | [X m/s] |
| Battery | [X Wh / X hours] |
| Onboard Compute | [Chip model] |
| Price | [If disclosed] |

**What's New**: [Key improvements over previous generation]

🔗 [URL]

---

## 🖐️ End Effectors & Dexterous Hands

### [Product Name — Company]

**Specs**: [DoF, grip force, tactile sensors, weight]
**Innovation**: [What makes this notable]
**Compatible Platforms**: [Which robots it works with]

🔗 [URL]

---

## 🔧 Actuators & Motors

### [Product/Development — Company]

**Type**: [Quasi-direct-drive / Harmonic / Planetary / Hydraulic / SEA]
**Specs**: [Torque, weight, bandwidth, efficiency]
**Significance**: [Why this matters for embodied AI]

🔗 [URL]

---

## 👁️ Sensors & Perception Hardware

### [Product — Company]

**Type**: [Depth Camera / LiDAR / Tactile Sensor / IMU / Force-Torque]
**Specs**: [Resolution, range, refresh rate, etc.]
**Use Case**: [How it's being used in embodied AI]

🔗 [URL]

---

## 💻 Compute & Edge AI

### [Chip/Module — Company]

**Specs**: [TOPS, power consumption, form factor]
**Target**: [Onboard robot inference / Cloud offload / Hybrid]
**Significance**: [Performance vs. power trade-off implications]

🔗 [URL]

---

## �icing Supply Chain Moves

### [Headline — Company]

**Type**: [New factory / Partnership / Vertical integration / Component shortage]
**Details**: [Key facts]
**Impact on Embodied AI**: [How this affects robot cost, availability, or capability]

🔗 [URL]

---

## 📊 Market Snapshot

| Metric | Value |
|--------|-------|
| **Humanoid robots shipped (est.)** | [X units YTD] |
| **Average humanoid price trend** | [↑/↓/→ vs. last quarter] |
| **Key component bottleneck** | [e.g., Harmonic drives, tactile sensors] |
| **Most active hardware region** | [US / China / Japan / Korea] |

---

**Generated on**: [Timestamp]
```

---

## Template Selection Guide

| Format | Use When | Length | Detail Level | Unique Value |
|--------|----------|--------|--------------|--------------|
| **Standard** | Default daily briefing | Medium | Summaries + key points | Balanced across all categories |
| **Brief** | Quick scan, time-constrained | Short | Headlines only | 30-second overview |
| **Deep** | Research & strategy sessions | Long | Full analysis + benchmarks | Technical depth + market context |
| **By-Company** | Competitive intelligence | Medium | Company-organized | Track specific players |
| **Research-Only** | Academic focus, R&D teams | Medium | Papers + benchmarks | Reproducibility focus |
| **Supply Chain** | Hardware teams, investors | Medium | Specs + components | Physical ecosystem tracking |

---

## Customization Elements

These modular sections can be added to **any** template above:

### 🎬 Demo of the Day
```markdown
## 🎬 Demo of the Day
**[Title]**: [1-sentence description]
🎥 **Video**: [URL]
**Why it matters**: [1 sentence]
```

### 📐 Architecture Diagram Reference
```markdown
## 📐 Architecture Spotlight
**Model**: [Name]
**Pipeline**: [Input] → [Encoder] → [Policy/Planner] → [Action Decoder] → [Robot]
**Key Insight**: [What's novel about this architecture]
```

### 🗺️ Geo Tracker
```markdown
## 🗺️ Geographic Activity
- **🇺🇸 US**: [X stories — top: Company A, Company B]
- **🇨🇳 China**: [X stories — top: Company C, Company D]
- **🇪🇺 EU**: [X stories — top: Company E]
- **🇯🇵 Japan / 🇰🇷 Korea**: [X stories]
```

### 📅 Upcoming Events
```markdown
## 📅 Coming Up
- **[Date]**: [Event name — what to expect]
- **[Date]**: [Event name — what to expect]
```

### 🔗 Cross-Reference Tags
```markdown
**Tags**: #VLA #HumanoidRobot #SimToReal #DexterousManipulation #FoundationModel #Deployment #Funding #China #OpenSource
```

---

## Notes for Template Users

1. **Category flexibility**: Not every daily briefing will have news in all categories. Skip empty sections rather than forcing filler content.
2. **China section**: Can be merged into main categories if there's only 1-2 China-specific stories; break it out when there are 3+ stories.
3. **Demo videos**: Embodied AI is uniquely visual. Always include video links when available — they often convey more than text.
4. **Benchmark tables**: Use sparingly in Standard format but always include in Deep and Research formats.
5. **Supply Chain format**: Best used as a weekly or bi-weekly supplement rather than daily.

### references/search_queries.md

# 🔍 Embodied AI — Search Query Templates

Pre-defined search query templates for discovering Embodied AI news across hardware, algorithms, deployments, funding, and academic research.

---

## Date Variables

Use dynamic date insertion based on current date:
- **Today**: `[today]` (e.g., 2026-02-23)
- **Yesterday**: `[today - 1d]` (e.g., 2026-02-22)
- **This week**: `[today - 7d]` (e.g., 2026-02-16)
- **This month**: `[today - 30d]` (e.g., 2026-01-24)

---

## 1. General Embodied AI News

### 1.1 Daily Overview
```
("embodied AI" OR "embodied intelligence" OR "humanoid robot") AND ("news" OR "announcement" OR "launch") after:[today - 1d]
```

### 1.2 Weekly Roundup
```
("embodied AI" OR "robot learning" OR "humanoid robot") AND ("breakthrough" OR "milestone" OR "update") after:[today - 7d]
```

### 1.3 Broad Robotics + AI Intersection
```
("robot foundation model" OR "robotics AI" OR "physical AI" OR "physical intelligence") after:[today - 1d]
```

### 1.4 Noise Exclusion Filter
> Append to any query above to reduce irrelevant results:
```
NOT "Roomba" NOT "chatbot" NOT "crypto" NOT "blockchain" NOT "RPA" NOT "software robot"
```

---

## 2. Foundation Models & Algorithms

### 2.1 Vision-Language-Action (VLA) Models
```
("vision language action" OR "VLA model" OR "VLA policy") AND ("robot" OR "embodied") after:[today - 7d]
```

### 2.2 Diffusion Policy & Flow Matching
```
("diffusion policy" OR "action diffusion" OR "flow matching policy") AND ("robot" OR "manipulation") after:[today - 7d]
```

### 2.3 World Models for Robotics
```
("world model" OR "video prediction model") AND ("robot" OR "embodied" OR "physical") after:[today - 7d]
```

### 2.4 Imitation Learning & Teleoperation Data
```
("imitation learning" OR "learning from demonstration" OR "teleoperation" OR "human demonstration") AND ("robot") after:[today - 7d]
```

### 2.5 Reinforcement Learning for Robotics
```
("reinforcement learning" OR "RL policy" OR "reward shaping") AND ("robot" OR "locomotion" OR "manipulation") after:[today - 7d]
```

### 2.6 Sim-to-Real Transfer
```
("sim-to-real" OR "sim2real" OR "domain randomization" OR "simulation transfer") AND ("robot") after:[today - 7d]
```

### 2.7 End-to-End Robot Control
```
("end-to-end" OR "visuomotor policy" OR "sensorimotor") AND ("robot control" OR "robot learning") after:[today - 7d]
```

### 2.8 Large Behavior Models / Generalist Policies
```
("generalist robot" OR "generalist policy" OR "large behavior model" OR "cross-embodiment") after:[today - 7d]
```

### 2.9 3D / Spatial Understanding
```
("3D scene understanding" OR "spatial reasoning" OR "NeRF" OR "3D Gaussian" OR "point cloud") AND ("robot" OR "embodied") after:[today - 7d]
```

### 2.10 Language-Conditioned Robotics
```
("language conditioned" OR "instruction following" OR "LLM planning") AND ("robot" OR "manipulation" OR "navigation") after:[today - 7d]
```

---

## 3. Hardware & Platforms

### 3.1 Humanoid Robots (General)
```
("humanoid robot" OR "bipedal robot" OR "full-body humanoid") AND ("new" OR "launch" OR "update" OR "demo") after:[today - 7d]
```

### 3.2 Dexterous Hands & Grippers
```
("dexterous hand" OR "robot hand" OR "robotic gripper" OR "tactile manipulation") AND ("new" OR "breakthrough" OR "launch") after:[today - 7d]
```

### 3.3 Actuators & Motors
```
("robot actuator" OR "quasi-direct-drive" OR "harmonic drive" OR "electric actuator" OR "torque motor") AND ("new" OR "breakthrough") after:[today - 7d]
```

### 3.4 Tactile & Force Sensors
```
("tactile sensor" OR "force torque sensor" OR "GelSight" OR "tactile sensing") AND ("robot") after:[today - 7d]
```

### 3.5 Quadruped / Legged Robots
```
("quadruped robot" OR "legged robot" OR "robot dog") AND ("new" OR "update" OR "demo") after:[today - 7d]
```

### 3.6 Mobile Manipulators
```
("mobile manipulator" OR "mobile manipulation" OR "wheeled robot arm") after:[today - 7d]
```

### 3.7 Robot Compute & Edge AI Hardware
```
("robot compute" OR "edge AI chip" OR "onboard inference") AND ("robot" OR "NVIDIA Jetson" OR "Orin") after:[today - 7d]
```

### 3.8 Robot Supply Chain & Manufacturing
```
("robot manufacturing" OR "robot supply chain" OR "robot production line" OR "robot component") after:[today - 7d]
```

---

## 4. Simulation & Infrastructure

### 4.1 Simulation Platforms
```
("Isaac Sim" OR "Isaac Lab" OR "MuJoCo" OR "SAPIEN" OR "Genesis simulator") AND ("robot" OR "update" OR "release") after:[today - 7d]
```

### 4.2 Digital Twins for Robotics
```
("digital twin" OR "synthetic data") AND ("robot" OR "factory" OR "warehouse") after:[today - 7d]
```

### 4.3 Benchmarks & Evaluation
```
("robot benchmark" OR "manipulation benchmark" OR "SIMPLER" OR "RoboCasa" OR "ManiSkill") after:[today - 7d]
```

### 4.4 Robot Datasets
```
("robot dataset" OR "Open X-Embodiment" OR "DROID dataset" OR "robot demonstration data") after:[today - 30d]
```

### 4.5 Robot Operating System & Middleware
```
("ROS 2" OR "robot middleware" OR "robot software framework") AND ("update" OR "release") after:[today - 30d]
```

---

## 5. Deployments & Commercial

### 5.1 Factory & Warehouse Deployments
```
("robot deployment" OR "robot factory" OR "warehouse robot" OR "logistics robot") AND ("humanoid" OR "embodied AI") after:[today - 7d]
```

### 5.2 Task Success & Performance Metrics
```
("task success rate" OR "robot performance" OR "robot uptime" OR "pick rate") AND ("deployment" OR "production") after:[today - 7d]
```

### 5.3 Household & Service Robots
```
("household robot" OR "home robot" OR "service robot" OR "domestic robot") AND ("AI" OR "embodied") after:[today - 7d]
```

### 5.4 Healthcare & Medical Robotics
```
("surgical robot" OR "medical robot" OR "rehabilitation robot") AND ("AI" OR "learning") after:[today - 7d]
```

### 5.5 Agriculture & Field Robotics
```
("agriculture robot" OR "farming robot" OR "field robot" OR "harvesting robot") AND ("AI") after:[today - 7d]
```

### 5.6 Construction & Inspection Robots
```
("construction robot" OR "inspection robot" OR "infrastructure robot") AND ("AI" OR "autonomous") after:[today - 7d]
```

---

## 6. Funding, M&A & Business

### 6.1 Robotics Funding Rounds
```
("robotics funding" OR "robot startup funding" OR "humanoid robot investment") after:[today - 7d]
```

### 6.2 Embodied AI Startup News
```
("embodied AI startup" OR "robotics startup" OR "humanoid startup") AND ("funding" OR "launch" OR "raise") after:[today - 7d]
```

### 6.3 M&A and Partnerships
```
("robotics acquisition" OR "robot company acquired" OR "robotics partnership") after:[today - 7d]
```

### 6.4 IPO & Public Markets
```
("robotics IPO" OR "robot company public" OR "robotics SPAC" OR "robotics stock") after:[today - 30d]
```

### 6.5 Market Sizing & Forecasts
```
("humanoid robot market" OR "robotics market size" OR "embodied AI TAM") AND ("forecast" OR "billion" OR "trillion") after:[today - 30d]
```

---

## 7. Policy, Safety & Ethics

### 7.1 Robot Safety Standards
```
("robot safety" OR "robot safety standard" OR "ISO 10218" OR "ISO 13482" OR "collaborative robot safety") after:[today - 30d]
```

### 7.2 AI & Robotics Regulation
```
("robot regulation" OR "AI regulation" OR "EU AI Act") AND ("robot" OR "embodied" OR "physical AI") after:[today - 30d]
```

### 7.3 Export Controls & Geopolitics
```
("robot export control" OR "chip export" OR "robotics sanctions") AND ("China" OR "US") after:[today - 30d]
```

### 7.4 Robot Ethics & Labor Impact
```
("robot ethics" OR "robot labor" OR "automation job displacement" OR "robot workforce") after:[today - 30d]
```

---

## 8. Company-Specific Queries

### 🇺🇸 US Companies

#### Tesla Optimus
```
("Tesla Optimus" OR "Tesla robot" OR "Tesla humanoid" OR "Tesla Bot") after:[today - 7d]
```

#### Figure AI
```
("Figure AI" OR "Figure 02" OR "Figure humanoid" OR "Figure robot") after:[today - 7d]
```

#### Boston Dynamics
```
("Boston Dynamics" OR "Atlas robot" OR "Spot robot" OR "Stretch robot") after:[today - 7d]
```

#### Agility Robotics
```
("Agility Robotics" OR "Digit robot" OR "RoboFab") after:[today - 7d]
```

#### 1X Technologies
```
("1X Technologies" OR "NEO robot" OR "1X humanoid") after:[today - 7d]
```

#### Physical Intelligence (π)
```
("Physical Intelligence" OR "pi zero" OR "π0" OR "physical intelligence company") AND ("robot") after:[today - 7d]
```

#### Skild AI
```
("Skild AI" OR "Skild robot" OR "Skild foundation model") after:[today - 7d]
```

#### Apptronik
```
("Apptronik" OR "Apollo robot" OR "Apptronik humanoid") after:[today - 7d]
```

#### Sanctuary AI
```
("Sanctuary AI" OR "Phoenix robot" OR "Carbon AI system") after:[today - 7d]
```

#### Toyota Research Institute
```
("Toyota Research Institute" OR "TRI robot" OR "TRI manipulation" OR "TRI diffusion policy") after:[today - 7d]
```

---

### 🇨🇳 Chinese Companies & Labs

#### Unitree (宇树)
```
("Unitree" OR "Unitree G1" OR "Unitree H1" OR "Unitree humanoid" OR "宇树") after:[today - 7d]
```

#### AGIBOT / Zhiyuan (智元)
```
("AGIBOT" OR "Zhiyuan robot" OR "智元机器人" OR "AGIBOT humanoid") after:[today - 7d]
```

#### UBTECH (优必选)
```
("UBTECH" OR "Walker robot" OR "优必选" OR "UBTECH humanoid") after:[today - 7d]
```

#### Galbot (银河通用)
```
("Galbot" OR "银河通用" OR "Galbot robot") after:[today - 7d]
```

#### Fourier Intelligence (傅利叶)
```
("Fourier Intelligence" OR "Fourier GR" OR "傅利叶" OR "Fourier humanoid") after:[today - 7d]
```

#### Xiaomi CyberOne / Robotics
```
("Xiaomi robot" OR "CyberOne" OR "Xiaomi humanoid" OR "小米机器人") after:[today - 7d]
```

#### Huawei / Peng Cheng Lab
```
("Huawei robot" OR "Peng Cheng Lab" OR "鹏城实验室") AND ("embodied" OR "robot") after:[today - 7d]
```

#### Chinese Embodied AI Policy
```
("China humanoid robot" OR "China robot policy" OR "中国人形机器人" OR "具身智能政策") after:[today - 30d]
```

---

### 🌐 Platform & Infra Companies

#### NVIDIA Robotics
```
("NVIDIA Isaac" OR "NVIDIA GR00T" OR "NVIDIA robot" OR "NVIDIA Isaac Lab" OR "NVIDIA Cosmos") after:[today - 7d]
```

#### Google DeepMind Robotics
```
("DeepMind robot" OR "RT-2" OR "AutoRT" OR "Google robot" OR "DeepMind embodied") after:[today - 7d]
```

#### Meta Robotics
```
("Meta robot" OR "Meta embodied" OR "Habitat simulator" OR "Meta AI robot") after:[today - 7d]
```

#### Hugging Face Robotics
```
("LeRobot" OR "Hugging Face robot" OR "Hugging Face robotics") after:[today - 7d]
```

---

## 9. Academic & Research Queries

### 9.1 arXiv Robotics
```
site:arxiv.org ("cs.RO" OR "robotics") AND ("embodied" OR "manipulation" OR "humanoid" OR "VLA") after:[today - 7d]
```

### 9.2 arXiv — Vision-Language-Action
```
site:arxiv.org ("vision language action" OR "VLA" OR "visuomotor") AND ("robot") after:[today - 7d]
```

### 9.3 arXiv — World Models for Robotics
```
site:arxiv.org ("world model" OR "video prediction") AND ("robot" OR "embodied" OR "manipulation") after:[today - 7d]
```

### 9.4 Conference Papers
```
("CoRL 2026" OR "ICRA 2026" OR "RSS 2026" OR "IROS 2026") AND ("robot learning" OR "embodied") after:[today - 30d]
```

### 9.5 Top Lab Publications
```
("Stanford" OR "CMU" OR "MIT" OR "Berkeley" OR "Tsinghua" OR "PKU") AND ("robot" OR "embodied AI") AND ("paper" OR "research") after:[today - 7d]
```

### 9.6 Open-Source Robot Models & Code
```
("open source" OR "GitHub") AND ("robot model" OR "robot policy" OR "robot learning" OR "embodied AI") after:[today - 7d]
```

---

## 10. Source-Specific Queries

### 10.1 Core Robotics Media
```
site:therobotreport.com ("humanoid" OR "embodied AI" OR "robot deployment") after:[today - 1d]
```
```
site:spectrum.ieee.org ("robot" OR "humanoid" OR "manipulation") after:[today - 7d]
```

### 10.2 Tech Business Media
```
site:techcrunch.com ("robotics" OR "humanoid robot" OR "embodied AI") after:[today - 7d]
```
```
site:reuters.com ("humanoid robot" OR "robotics" OR "robot factory") after:[today - 7d]
```

### 10.3 Company Blogs
```
site:developer.nvidia.com/blog ("robotics" OR "Isaac" OR "GR00T") after:[today - 30d]
```
```
site:deepmind.google ("robot" OR "embodied" OR "manipulation") after:[today - 30d]
```
```
site:bostondynamics.com/blog after:[today - 30d]
```

### 10.4 Chinese Media (English Coverage)
```
site:syncedreview.com ("robot" OR "embodied" OR "humanoid") after:[today - 7d]
```
```
("China robot" OR "Chinese humanoid") AND ("news" OR "launch" OR "funding") after:[today - 7d]
```

---

## 11. Query Combination Recipes

### 📰 Recipe A: Daily Briefing (5 queries, ~15 min)
```
Q1: ("embodied AI" OR "humanoid robot") AND ("news" OR "announcement") after:[today - 1d]
Q2: ("robot foundation model" OR "VLA" OR "diffusion policy") AND ("new" OR "paper") after:[today - 1d]
Q3: ("Tesla Optimus" OR "Figure AI" OR "Boston Dynamics" OR "Unitree") after:[today - 1d]
Q4: ("robotics funding" OR "robot startup") AND ("raise" OR "funding") after:[today - 7d]
Q5: site:therobotreport.com OR site:spectrum.ieee.org ("robot") after:[today - 1d]
```

### 🔬 Recipe B: Weekly Research Deep Dive (4 queries, ~30 min)
```
Q1: site:arxiv.org ("cs.RO") AND ("embodied" OR "VLA" OR "manipulation" OR "humanoid") after:[today - 7d]
Q2: ("diffusion policy" OR "world model" OR "imitation learning") AND ("robot") after:[today - 7d]
Q3: ("sim-to-real" OR "sim2real" OR "cross-embodiment" OR "generalist policy") after:[today - 7d]
Q4: ("open source" OR "GitHub") AND ("robot model" OR "robot policy") after:[today - 7d]
```

### 🏭 Recipe C: Commercial & Deployment Tracker (4 queries, ~20 min)
```
Q1: ("robot deployment" OR "robot factory" OR "warehouse robot") AND ("humanoid" OR "embodied") after:[today - 7d]
Q2: ("robotics funding" OR "robotics acquisition" OR "robotics IPO") after:[today - 7d]
Q3: ("humanoid robot market" OR "robotics market") AND ("forecast" OR "billion") after:[today - 30d]
Q4: ("robot supply chain" OR "actuator" OR "dexterous hand") AND ("new" OR "production") after:[today - 7d]
```

### 🇨🇳 Recipe D: China Ecosystem Focus (4 queries, ~15 min)
```
Q1: ("Unitree" OR "AGIBOT" OR "UBTECH" OR "Galbot" OR "Fourier") after:[today - 7d]
Q2: ("China humanoid robot" OR "China robot policy" OR "China embodied AI") after:[today - 7d]
Q3: site:syncedreview.com ("robot" OR "embodied") after:[today - 7d]
Q4: ("中国人形机器人" OR "具身智能" OR "机器人政策") after:[today - 7d]
```

### 🦾 Recipe E: Hardware & Supply Chain (4 queries, ~20 min)
```
Q1: ("humanoid robot" OR "bipedal robot") AND ("new" OR "launch" OR "specs" OR "demo") after:[today - 7d]
Q2: ("dexterous hand" OR "robot hand" OR "tactile sensor") AND ("new" OR "breakthrough") after:[today - 7d]
Q3: ("robot actuator" OR "harmonic drive" OR "quasi-direct-drive") after:[today - 30d]
Q4: ("NVIDIA Jetson" OR "edge AI" OR "onboard compute") AND ("robot") after:[today - 7d]
```

---

## 12. Query Optimization Tips for Embodied AI

### Terminology Precision
| ❌ Too Broad | ✅ Precise |
|-------------|-----------|
| `"robot news"` | `"humanoid robot" OR "embodied AI"` |
| `"AI model"` | `"VLA model" OR "diffusion policy" OR "robot foundation model"` |
| `"robot arm"` | `"dexterous manipulation" OR "mobile manipulator"` |
| `"simulation"` | `"Isaac Sim" OR "MuJoCo" OR "sim-to-real"` |

### Noise Exclusion Patterns
```
# Exclude industrial-only / non-AI robotics
NOT "Roomba" NOT "RPA" NOT "software robot" NOT "chatbot" NOT "trading bot"

# Exclude adjacent but different fields
NOT "autonomous vehicle" NOT "self-driving" NOT "drone delivery"
(unless specifically tracking these intersections)
```

### Chinese Content Search Tips
- Use **both English and Chinese** terms for Chinese companies: `"Unitree" OR "宇树"`
- For policy: `"具身智能" OR "人形机器人" OR "embodied AI China"`
- Best Chinese search engines: **Baidu News**, **WeChat Search (搜狗微信)**
- For English coverage of China: `site:syncedreview.com` or `"China" AND "humanoid robot"`

### Date Range Guidelines
| Content Type | Recommended Range | Rationale |
|-------------|-------------------|-----------|
| Breaking news & demos | `after:[today - 1d]` | Fast-moving announcements |
| Research papers | `after:[today - 7d]` | Papers accumulate weekly |
| Funding rounds | `after:[today - 7d]` | Deal flow is weekly cadence |
| Hardware launches | `after:[today - 7d]` | Product cycles are slower |
| Policy & regulation | `after:[today - 30d]` | Policy moves slowly |
| Market reports | `after:[today - 30d]` | Published monthly/quarterly |
| Supply chain | `after:[today - 30d]` | Long-cycle industry |

### references/taxonomy.md

# 📊 Embodied AI — Taxonomy & Glossary

A unified classification system and keyword dictionary for the Embodied AI news tracking system.
Ensures consistent categorization across `search_queries.md`, `output_templates.md`, and `workflow.md`.

---

## How to Use This File

| Who | How |
|-----|-----|
| **Search** (`search_queries.md`) | Use the keyword lists to build/refine queries; use aliases to avoid missing results |
| **Classification** (`workflow.md` Step 3) | Use the category tree to assign each story to the correct bucket |
| **Output** (`output_templates.md`) | Use the metadata fields per category to fill template fields consistently |
| **Monthly Maintenance** | Add new terms, retire obsolete ones, re-classify as the field evolves |

---

## 1. News Category Taxonomy

The primary classification system for all news stories. Every story must be assigned to **exactly one** primary category and may have **0–2** secondary tags.

```
📰 Embodied AI News
│
├── 🔥 Major Announcements          ← Cross-cutting; reserved for top-impact stories
│
├── 🧠 Foundation Models & Algorithms
│   ├── Vision-Language-Action (VLA) Models
│   ├── Diffusion / Flow-based Policies
│   ├── World Models
│   ├── Reinforcement Learning
│   ├── Imitation Learning & Teleoperation
│   ├── Sim-to-Real Transfer
│   ├── Language-Conditioned Robotics
│   ├── 3D / Spatial Understanding
│   ├── Generalist / Cross-Embodiment Policies
│   └── Multimodal Perception (Vision, Tactile, Audio)
│
├── 🦾 Hardware & Platforms
│   ├── Humanoid Robots (Full-body Bipedal)
│   ├── Quadruped / Legged Robots
│   ├── Mobile Manipulators
│   ├── Dexterous Hands & Grippers
│   ├── Actuators & Transmission
│   ├── Sensors (Tactile, Force-Torque, Vision)
│   ├── Compute & Edge AI Hardware
│   └── Supply Chain & Manufacturing
│
├── 🌐 Simulation & Infrastructure
│   ├── Simulation Platforms
│   ├── Digital Twins
│   ├── Benchmarks & Evaluation
│   ├── Datasets
│   ├── Robot OS & Middleware
│   └── Cloud Robotics & Fleet Management
│
├── 🏭 Deployments & Commercial
│   ├── Factory & Warehouse
│   ├── Household & Service
│   ├── Healthcare & Medical
│   ├── Agriculture & Field
│   ├── Construction & Inspection
│   ├── Retail & Hospitality
│   └── Performance Metrics & Benchmarks
│
├── 💰 Funding, M&A & Business
│   ├── Funding Rounds
│   ├── M&A & Partnerships
│   ├── IPO & Public Markets
│   ├── Market Sizing & Forecasts
│   └── Talent & Hiring
│
├── 🌍 Policy, Safety & Ethics
│   ├── Safety Standards
│   ├── Government Regulation
│   ├── Export Controls & Geopolitics
│   ├── Ethics & Labor Impact
│   └── Industry Consortia & Standards Bodies
│
└── 🇨🇳 China Ecosystem
    ├── Company News (Unitree, AGIBOT, UBTECH, Galbot, Fourier, etc.)
    ├── Policy & Subsidies
    ├── Supply Chain & Manufacturing
    ├── Academic & Research
    └── Market & Competition
```

### Category Assignment Rules

| Rule | Description |
|------|-------------|
| **Single Primary** | Every story gets exactly one primary category |
| **Major Announcements** | Only for stories that would be "above the fold" — new paradigm, >$500M funding, first-ever deployment milestone, etc. Also assign a secondary category |
| **China Ecosystem** | Use when the story's primary significance is about the Chinese market/ecosystem. If a Chinese company publishes a technical paper, primary = 🧠, secondary = 🇨🇳 |
| **Cross-cutting stories** | A story about "Unitree raises $500M to scale humanoid production" → Primary: 💰, Secondary: 🇨🇳, 🦾 |
| **When in doubt** | Ask: "What is the reader most interested in learning from this story?" — that determines the primary category |

---

## 2. Technology Taxonomy

### 2.1 Learning Paradigms

```
Learning Paradigms
│
├── Imitation Learning (IL)
│   ├── Behavioral Cloning (BC)
│   ├── Inverse Reinforcement Learning (IRL)
│   ├── DAgger / Interactive IL
│   └── One-Shot / Few-Shot IL
│
├── Reinforcement Learning (RL)
│   ├── Model-Free RL (PPO, SAC, TD3)
│   ├── Model-Based RL
│   ├── Offline RL / Batch RL
│   ├── Sim-to-Real RL
│   ├── Reward Shaping / Reward Learning
│   └── Curriculum Learning
│
├── Foundation Model Approaches
│   ├── Vision-Language-Action (VLA)
│   ├── Vision-Language Models for Planning (VLM)
│   ├── Large Language Model Planning (LLM-as-Planner)
│   ├── World Models / Video Prediction
│   ├── Diffusion Policy
│   ├── Flow Matching Policy
│   ├── Action Chunking (ACT)
│   ├── Generalist Policy / Cross-Embodiment
│   └── Large Behavior Models (LBM)
│
├── Sim-to-Real Transfer
│   ├── Domain Randomization
│   ├── Domain Adaptation
│   ├── System Identification
│   ├── Real-to-Sim-to-Real
│   └── Digital Twin Transfer
│
└── Data Collection & Curation
    ├── Teleoperation (VR, Exoskeleton, Puppet)
    ├── Human Video Demonstration
    ├── Synthetic Data Generation
    ├── Autonomous Data Collection (AutoRT-style)
    ├── Cross-Embodiment Datasets
    └── Data Scaling Laws
```

### 2.2 Model Architecture Taxonomy

```
Model Architectures
│
├── Vision-Language-Action (VLA)
│   ├── RT-2 / RT-2-X (Google DeepMind)
│   ├── Octo (Berkeley)
│   ├── OpenVLA (Stanford/Berkeley)
│   ├── π0 / π0-FAST (Physical Intelligence)
│   ├── GR00T (NVIDIA)
│   ├── RoboVLM
│   ├── SpatialVLA
│   └── [Emerging: company-specific VLAs]
│
├── Diffusion-Based Policies
│   ├── Diffusion Policy (Chi et al.)
│   ├── 3D Diffusion Policy (DP3)
│   ├── Consistency Policy
│   └── Flow Matching Policy
│
├── Action Chunking
│   ├── ACT (Action Chunking with Transformers)
│   └── ACT variants (BiACT, etc.)
│
├── World Models
│   ├── Video Prediction Models (UniSim, Cosmos, etc.)
│   ├── Latent World Models
│   ├── Physics-Informed World Models
│   └── Action-Conditioned Video Generation
│
├── LLM / VLM Planners
│   ├── SayCan / Inner Monologue
│   ├── Code-as-Policy
│   ├── VoxPoser
│   └── Task and Motion Planning (TAMP) + LLM
│
└── Classical / Hybrid
    ├── Model Predictive Control (MPC)
    ├── Whole-Body Control (WBC)
    ├── Trajectory Optimization
    └── Hybrid Learning + Control
```

### 2.3 Perception Stack

```
Perception
│
├── Visual Perception
│   ├── RGB Camera (Monocular, Stereo)
│   ├── Depth Sensors (Structured Light, ToF, LiDAR)
│   ├── Object Detection & Segmentation
│   ├── 6D Pose Estimation
│   ├── Open-Vocabulary Detection (OWL-ViT, Grounding DINO)
│   └── Visual Foundation Models (DINOv2, SAM, etc.)
│
├── 3D / Spatial Perception
│   ├── Point Cloud Processing
│   ├── NeRF / 3D Gaussian Splatting
│   ├── Occupancy Networks
│   ├── Scene Graphs
│   └── Spatial Reasoning
│
├── Tactile Perception
│   ├── Vision-Based Tactile (GelSight, DIGIT, Taxim)
│   ├── Capacitive / Resistive Arrays
│   ├── Tactile-Visual Fusion
│   └── Slip Detection
│
├── Proprioception
│   ├── Joint Encoders
│   ├── IMU / Inertial Measurement
│   ├── Force-Torque Sensors
│   └── Current-Based Torque Estimation
│
└── Multimodal Fusion
    ├── Vision-Language Grounding
    ├── Vision-Tactile Fusion
    ├── Audio-Visual Fusion
    └── Cross-Modal Representation
```

---

## 3. Hardware Taxonomy

### 3.1 Robot Form Factors

```
Robot Form Factors
│
├── Humanoid (Bipedal, Full-Body)
│   ├── Full-Size (>150cm): Atlas, Optimus, Figure 02, Walker S
│   ├── Mid-Size (100–150cm): GR-2, H1, NEO, Phoenix
│   ├── Compact (<100cm): G1, GR-1
│   └── Upper-Body Only (Torso + Arms): ALOHA, Mobile ALOHA
│
├── Quadruped / Legged
│   ├── Spot (Boston Dynamics)
│   ├── Go2 / B2 (Unitree)
│   ├── ANYmal (ANYbotics)
│   └── Custom Research Platforms
│
├── Mobile Manipulator
│   ├── Wheeled Base + Arm(s)
│   ├── Stretch (Hello Robot)
│   ├── TIAGo (PAL Robotics)
│   └── Custom Lab Platforms
│
├── Tabletop / Fixed-Base Arm
│   ├── Franka Emika (Panda)
│   ├── Universal Robots (UR series)
│   ├── xArm / Flexiv Rizon
│   ├── ALOHA (Bimanual)
│   └── Low-Cost Arms (Koch, SO-100, Gello, etc.)
│
└── Specialized
    ├── Surgical Robots
    ├── Agricultural Robots
    ├── Underwater Robots
    └── Aerial Manipulators
```

### 3.2 Key Components

```
Key Components
│
├── Actuators & Transmission
│   ├── Harmonic Drive / Strain Wave
│   ├── Planetary Gearbox
│   ├── Quasi-Direct-Drive (QDD)
│   ├── Linear Actuators
│   ├── Series Elastic Actuators (SEA)
│   ├── Hydraulic Actuators
│   ├── Tendon-Driven Mechanisms
│   ├── BLDC Motors
│   └── Frameless Motors
│
├── Dexterous Hands
│   ├── Anthropomorphic (5-finger)
│   │   ├── Shadow Hand
│   │   ├── Ability Hand (PSYONIC)
│   │   ├── Inspire Hand
│   │   ├── Leap Hand
│   │   └── Company-specific (Figure, Tesla, AGIBOT, etc.)
│   ├── Under-Actuated Grippers
│   ├── Soft Grippers
│   └── Parallel Jaw Grippers
│
├── Sensors
│   ├── Cameras (RGB, Depth, Event)
│   ├── LiDAR
│   ├── Tactile Sensors
│   ├── Force-Torque Sensors (F/T)
│   ├── IMU
│   ├── Joint Encoders (Absolute, Incremental)
│   └── Proximity Sensors
│
├── Compute Platforms
│   ├── NVIDIA Jetson (Orin, Thor)
│   ├── Qualcomm Robotics RB series
│   ├── Intel / AMD Embedded
│   ├── Custom ASICs
│   └── Cloud Offloading
│
└── Power Systems
    ├── Battery (LiFePO4, Li-ion)
    ├── Battery Management System (BMS)
    └── Power Distribution
```

---

## 4. Company & Organization Taxonomy

### 4.1 Humanoid Robot Companies

| Company | HQ | Latest Robot | Key Tech | Aliases & Search Terms |
|---------|-----|-------------|----------|----------------------|
| **Tesla** | 🇺🇸 Austin, TX | Optimus Gen 3 | End-to-end NN, FSD transfer | `Tesla Optimus`, `Tesla Bot`, `Tesla humanoid` |
| **Figure AI** | 🇺🇸 Sunnyvale, CA | Figure 02 | VLA + LLM (OpenAI collab) | `Figure AI`, `Figure 02`, `Figure robot` |
| **Boston Dynamics** | 🇺🇸 Waltham, MA | Electric Atlas | Whole-body athletic | `Boston Dynamics`, `Atlas`, `Electric Atlas` |
| **Agility Robotics** | 🇺🇸 Corvallis, OR | Digit | Warehouse logistics | `Agility Robotics`, `Digit`, `RoboFab` |
| **1X Technologies** | 🇳🇴 Moss, Norway | NEO Gamma | Tendon-driven, embodied AI | `1X Technologies`, `NEO`, `1X robot` |
| **Apptronik** | 🇺🇸 Austin, TX | Apollo | Modular, Mercedes collab | `Apptronik`, `Apollo robot` |
| **Sanctuary AI** | 🇨🇦 Vancouver, BC | Phoenix | Carbon AI control system | `Sanctuary AI`, `Phoenix robot`, `Carbon` |
| **Physical Intelligence** | 🇺🇸 San Francisco, CA | — (software) | π0, π0-FAST | `Physical Intelligence`, `pi zero`, `π0` |
| **Skild AI** | 🇺🇸 Pittsburgh, PA | — (software) | Scalable robot foundation model | `Skild AI`, `Skild robot` |
| **Unitree** | 🇨🇳 Hangzhou | G1, H1, B2-W | Low-cost, mass production | `Unitree`, `宇树`, `Unitree G1`, `Unitree H1` |
| **AGIBOT (Zhiyuan)** | 🇨🇳 Shanghai | A2, GENIE | Full-stack, VLA model | `AGIBOT`, `智元`, `智元机器人`, `Zhiyuan` |
| **UBTECH** | 🇨🇳 Shenzhen | Walker S2 | Public company, factory deploy | `UBTECH`, `优必选`, `Walker S` |
| **Galbot** | 🇨🇳 Shanghai | Galbot G1 | Mobile manipulation | `Galbot`, `银河通用`, `银河通用机器人` |
| **Fourier Intelligence** | 🇨🇳 Shanghai | GR-2 | Rehab origin, open platform | `Fourier Intelligence`, `傅利叶`, `Fourier GR` |
| **Xiaomi** | 🇨🇳 Beijing | CyberOne 2 | Consumer electronics crossover | `Xiaomi robot`, `CyberOne`, `小米机器人` |
| **XPeng Robotics** | 🇨🇳 Guangzhou | Iron | Auto industry crossover | `XPeng robot`, `小鹏机器人`, `Iron robot` |
| **Kepler** | 🇨🇳 Shanghai | Forerunner K2 | Industrial focus | `Kepler robot`, `开普勒`, `Forerunner` |
| **Robot Era** | 🇨🇳 Beijing | STAR1 | Agile locomotion | `Robot Era`, `星动纪元`, `STAR1` |
| **Booster Robotics** | 🇨🇳 Shenzhen | Booster T1 | Lightweight bipedal | `Booster Robotics`, `加速进化` |
| **LimX Dynamics** | 🇨🇳 Shenzhen | CL-2 | Legged locomotion | `LimX Dynamics`, `逐际动力` |
| **Noetix** | 🇨🇳 Beijing | N1 | Tsinghua spin-off | `Noetix`, `星海图` |

### 4.2 Platform & Infrastructure Companies

| Company | Role | Key Products | Search Terms |
|---------|------|-------------|-------------|
| **NVIDIA** | GPU + Sim + Foundation Model | Isaac Sim/Lab, GR00T, Cosmos, Jetson | `NVIDIA Isaac`, `NVIDIA GR00T`, `NVIDIA Cosmos` |
| **Google DeepMind** | Research + Models | RT-2, AutoRT, Gemini Robotics | `DeepMind robot`, `RT-2`, `Gemini Robotics` |
| **Meta FAIR** | Research + Open Source | Habitat, embodied research | `Meta robot`, `Habitat`, `Meta embodied` |
| **Hugging Face** | Open-Source Hub | LeRobot, model hosting | `LeRobot`, `Hugging Face robot` |
| **Toyota Research (TRI)** | Research + Demos | Diffusion Policy, LBM | `TRI robot`, `Toyota Research Institute` |
| **Amazon / Lab126** | Deployment + Research | Warehouse robotics | `Amazon robot`, `Sparrow`, `Lab126` |

### 4.3 Academic Labs (Tier 1)

| Lab | Affiliation | Focus Areas | Key People |
|-----|------------|-------------|-----------|
| **IRIS Lab** | Stanford | VLA, Diffusion Policy, ALOHA | Chelsea Finn, Sergey Levine (adj.) |
| **RAIL** | UC Berkeley | Robot learning, open-source models | Sergey Levine, Pieter Abbeel |
| **Robotic Exploration Lab** | CMU | Locomotion, manipulation | Deepak Pathak |
| **CSAIL** | MIT | Manipulation, soft robotics | Pulkit Agrawal, Russ Tedrake |
| **PAIR Lab** | Tsinghua | Embodied AI, humanoid | Hao Dong (董豪) |
| **IIIS** | Tsinghua | Robot learning | Yi Wu, Huazhe Xu |
| **CFCS** | PKU | Embodied intelligence | He Wang, Hao Su |
| **CLOVER Lab** | Shanghai AI Lab | VLA, embodied foundation model | — |
| **Robotics @ DeepMind** | Google DeepMind | RT-X, AutoRT, Gemini Robotics | Kanishka Rao |
| **TRI Robotics** | Toyota | Diffusion Policy, LBM, dexterous | Russ Tedrake, Ben Burchfiel |

---

## 5. Application Domain Taxonomy

```
Application Domains
│
├── Industrial / Manufacturing
│   ├── Assembly Line (pick-and-place, screw driving, insertion)
│   ├── Quality Inspection
│   ├── Material Handling
│   ├── Packaging & Palletizing
│   └── Machine Tending
│
├── Logistics & Warehouse
│   ├── Order Picking
│   ├── Sorting
│   ├── Goods-to-Person
│   ├── Last-Mile Delivery
│   └── Inventory Management
│
├── Household & Consumer
│   ├── Tidying / Cleaning
│   ├── Kitchen / Cooking
│   ├── Laundry (Folding, Sorting)
│   ├── Elderly Care / Assistance
│   └── Entertainment / Companionship
│
├── Healthcare & Medical
│   ├── Surgical Assistance
│   ├── Rehabilitation
│   ├── Hospital Logistics
│   ├── Nursing Assistance
│   └── Lab Automation
│
├── Agriculture & Food
│   ├── Harvesting
│   ├── Weeding / Spraying
│   ├── Livestock Management
│   └── Food Processing
│
├── Construction & Infrastructure
│   ├── Bricklaying / 3D Printing
│   ├── Welding / Cutting
│   ├── Inspection (Bridge, Pipeline, Power Line)
│   └── Demolition
│
├── Retail & Hospitality
│   ├── Shelf Stocking
│   ├── Customer Service
│   ├── Food Service / Delivery
│   └── Hotel Service
│
└── Research & Education
    ├── Lab Research Platform
    ├── STEM Education
    └── Competition (RoboCup, DARPA)
```

---

## 6. Simulation & Benchmark Taxonomy

### 6.1 Simulation Platforms

| Platform | Developer | Physics Engine | Key Strengths | Search Terms |
|----------|-----------|---------------|---------------|-------------|
| **Isaac Sim / Isaac Lab** | NVIDIA | PhysX 5 | GPU-parallel, photorealistic | `Isaac Sim`, `Isaac Lab`, `Isaac Gym` |
| **MuJoCo** | Google DeepMind | MuJoCo | Fast contact, research standard | `MuJoCo` |
| **SAPIEN** | UC San Diego / Hillbot | PhysX 5 | Articulated objects, ManiSkill | `SAPIEN`, `ManiSkill` |
| **Genesis** | Genesis Team | Custom | Differentiable, fast | `Genesis simulator` |
| **PyBullet** | Erwin Coumans | Bullet | Lightweight, open-source | `PyBullet` |
| **Gazebo** | Open Robotics | ODE/Bullet/DART | ROS integration | `Gazebo` |
| **Habitat** | Meta | Custom | Navigation, embodied QA | `Habitat simulator` |
| **RoboCasa** | UT Austin | MuJoCo | Household tasks | `RoboCasa` |
| **LIBERO** | UT Austin | MuJoCo | Lifelong learning benchmark | `LIBERO benchmark` |
| **RLBench** | Stephen James | CoppeliaSim | 100 manipulation tasks | `RLBench` |
| **Calvin** | Uni Freiburg | PyBullet | Language-conditioned | `CALVIN benchmark` |

### 6.2 Datasets

| Dataset | Scale | Content | Search Terms |
|---------|-------|---------|-------------|
| **Open X-Embodiment** | 1M+ episodes, 22 robots | Cross-embodiment manipulation | `Open X-Embodiment`, `OXE` |
| **DROID** | 76K episodes | Bimanual manipulation, diverse | `DROID dataset` |
| **BridgeData V2** | 60K+ trajectories | Tabletop manipulation | `BridgeData` |
| **RH20T** | 110K+ episodes | Chinese lab, diverse tasks | `RH20T` |
| **RoboSet** | 100K+ trajectories | Multi-skill manipulation | `RoboSet` |
| **ALOHA Datasets** | Various | Bimanual fine manipulation | `ALOHA dataset` |
| **RoboMIND** | 55K+ episodes | AGIBOT, real-world | `RoboMIND` |

---

## 7. Conference & Venue Taxonomy

### 7.1 Tier 1 — Must Track

| Conference | Full Name | Typical Date | Focus |
|-----------|-----------|-------------|-------|
| **CoRL** | Conference on Robot Learning | Oct–Nov | Robot learning (core venue) |
| **ICRA** | IEEE Intl. Conf. on Robotics & Automation | May–Jun | Broad robotics |
| **RSS** | Robotics: Science and Systems | Jul | Top-tier robotics theory |
| **IROS** | IEEE/RSJ Intl. Conf. on Intelligent Robots & Systems | Oct | Broad robotics |
| **NeurIPS** | Neural Information Processing Systems | Dec | ML (robot learning track) |
| **ICML** | Intl. Conf. on Machine Learning | Jul | ML (robot learning track) |
| **ICLR** | Intl. Conf. on Learning Representations | Apr–May | ML (growing robot track) |
| **CVPR** | Computer Vision and Pattern Recognition | Jun | Vision (embodied track) |

### 7.2 Tier 2 — Important

| Conference | Focus |
|-----------|-------|
| **HRI** | Human-Robot Interaction |
| **WAFR** | Algorithmic Foundations of Robotics |
| **Humanoids** | IEEE-RAS Intl. Conf. on Humanoid Robots |
| **RoboCup** | Robot competition |
| **ACL** | NLP (language grounding for robots) |
| **ECCV / ICCV** | Vision (embodied perception) |

### 7.3 Industry Events

| Event | Typical Date | Why It Matters |
|-------|-------------|---------------|
| **CES** | Jan | Consumer robot reveals |
| **NVIDIA GTC** | Mar | Isaac / GR00T announcements |
| **Google I/O** | May | DeepMind robotics demos |
| **Automate** | May | Industrial robotics trade show |
| **WRC (World Robot Conference)** | Aug | China ecosystem showcase |
| **CIFTIS** | Sep | China service trade (robot demos) |

---

## 8. Keyword Dictionary

A comprehensive bilingual (EN/CN) keyword list for search and classification.

### 8.1 Core Concepts

| English | Chinese | Aliases / Variants |
|---------|---------|-------------------|
| Embodied AI | 具身智能 | Embodied Intelligence, Physical AI |
| Humanoid Robot | 人形机器人 | Bipedal Robot, Android |
| Foundation Model | 基础模型 / 大模型 | Base Model, Pretrained Model |
| Vision-Language-Action | 视觉-语言-动作 | VLA |
| Diffusion Policy | 扩散策略 | Action Diffusion |
| World Model | 世界模型 | Predictive Model, Video Prediction Model |
| Imitation Learning | 模仿学习 | Learning from Demonstration, LfD |
| Reinforcement Learning | 强化学习 | RL |
| Sim-to-Real | 仿真到真实 | Sim2Real, Simulation Transfer |
| Teleoperation | 遥操作 | Remote Control, Puppet Control |
| Dexterous Manipulation | 灵巧操作 | In-Hand Manipulation, Fine Manipulation |
| Locomotion | 运动控制 | Walking, Bipedal Locomotion |
| Whole-Body Control | 全身控制 | WBC |
| Grasping | 抓取 | Grasp Planning |
| Mobile Manipulation | 移动操作 | Navigate-and-Manipulate |
| Cross-Embodiment | 跨本体 | Multi-Robot, Embodiment-Agnostic |
| Generalist Policy | 通用策略 | General-Purpose Policy |
| Large Behavior Model | 大行为模型 | LBM |
| Action Chunking | 动作分块 | ACT |
| Open Vocabulary | 开放词汇 | Zero-Shot Detection |

### 8.2 Hardware Terms

| English | Chinese | Aliases / Variants |
|---------|---------|-------------------|
| Actuator | 执行器 / 驱动器 | Motor, Drive |
| Harmonic Drive | 谐波减速器 | Strain Wave Gear |
| Planetary Gearbox | 行星减速器 | Planetary Reducer |
| Quasi-Direct-Drive | 准直驱 | QDD |
| BLDC Motor | 无刷直流电机 | Brushless DC Motor |
| Dexterous Hand | 灵巧手 | Robot Hand, Anthropomorphic Hand |
| Tactile Sensor | 触觉传感器 | Tactile Array |
| Force-Torque Sensor | 力矩传感器 | F/T Sensor, 6-axis F/T |
| End Effector | 末端执行器 | Gripper, Tool |
| Degrees of Freedom | 自由度 | DoF |
| Payload | 负载 | Load Capacity |
| Battery Life | 续航 | Runtime |
| Edge Computing | 边缘计算 | Onboard Compute |

### 8.3 Deployment & Business Terms

| English | Chinese | Aliases / Variants |
|---------|---------|-------------------|
| Deployment | 部署 / 落地 | Rollout, Go-Live |
| Pilot Program | 试点项目 | PoC, Proof of Concept |
| Units Shipped | 出货量 | Shipments |
| Task Success Rate | 任务成功率 | Completion Rate |
| Mean Time Between Failures | 平均故障间隔 | MTBF |
| Total Cost of Ownership | 总拥有成本 | TCO |
| Bill of Materials | 物料清单 | BOM |
| Series A/B/C | A/B/C轮融资 | Funding Round |
| Valuation | 估值 | Pre-money, Post-money |
| Total Addressable Market | 总可寻址市场 | TAM |
| Annual Recurring Revenue | 年度经常性收入 | ARR |
| Robot-as-a-Service | 机器人即服务 | RaaS |

### 8.4 Policy & Safety Terms

| English | Chinese | Aliases / Variants |
|---------|---------|-------------------|
| ISO 10218 | — | Industrial Robot Safety |
| ISO 13482 | — | Personal Care Robot Safety |
| ISO/TS 15066 | — | Collaborative Robot Safety |
| EU AI Act | 欧盟人工智能法案 | European AI Regulation |
| CE Marking | CE认证 | European Conformity |
| Export Control | 出口管制 | Sanctions, Entity List |
| Functional Safety | 功能安全 | SIL, Safety Integrity Level |
| Risk Assessment | 风险评估 | Hazard Analysis |

---

## 9. Relationship Maps

### 9.1 Technology Stack (Bottom-Up)

```
┌─────────────────────────────────────────────────────────┐
│                    APPLICATION LAYER                     │
│  Factory │ Warehouse │ Household │ Healthcare │ Agri    │
├─────────────────────────────────────────────────────────┤
│                    INTELLIGENCE LAYER                    │
│  VLA │ Diffusion Policy │ World Model │ RL │ LLM Plan  │
├─────────────────────────────────────────────────────────┤
│                    PERCEPTION LAYER                      │
│  RGB │ Depth │ Tactile │ Proprioception │ Language      │
├─────────────────────────────────────────────────────────┤
│                    CONTROL LAYER                         │
│  Whole-Body Control │ Impedance │ MPC │ Joint PD        │
├─────────────────────────────────────────────────────────┤
│                    HARDWARE LAYER                        │
│  Actuators │ Sensors │ Compute │ Power │ Structure      │
├─────────────────────────────────────────────────────────┤
│                    INFRASTRUCTURE LAYER                  │
│  Simulation │ Datasets │ Benchmarks │ ROS │ Cloud       │
└─────────────────────────────────────────────────────────┘
```

### 9.2 Data Flywheel

```
┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│  Collect Data │────▶│  Train Model │────▶│   Deploy     │
│  (Teleop/Sim) │     │  (VLA/RL/IL) │     │  (Real World)│
└──────────────┘     └──────────────┘     └──────┬───────┘
       ▲                                          │
       │              ┌──────────────┐            │
       └──────────────│  More Data   │◀───────────┘
                      │  (Auto-Collect)│
                      └──────────────┘
```

### 9.3 Company Landscape Map

```
┌─────────────────────────────────────────────────────────────────┐
│                        FULL-STACK                                │
│  (Hardware + Software + Deployment)                             │
│                                                                 │
│  Tesla Optimus │ Figure │ 1X │ Agility │ Apptronik │ Sanctuary │
│  AGIBOT │ UBTECH │ Unitree │ Fourier │ Galbot │ Kepler        │
├─────────────────────────────────────────────────────────────────┤
│                     SOFTWARE / BRAIN                             │
│  (Foundation Models & Intelligence)                             │
│                                                                 │
│  Physical Intelligence │ Skild AI │ DeepMind │ TRI │ Covariant │
│  HuggingFace (LeRobot) │ Shanghai AI Lab (CLOVER)              │
├─────────────────────────────────────────────────────────────────┤
│                     PLATFORM / INFRA                             │
│  (Simulation, Compute, Tools)                                   │
│                                                                 │
│  NVIDIA (Isaac/GR00T) │ Meta (Habitat) │ MuJoCo │ ROS/Open Rob │
├─────────────────────────────────────────────────────────────────┤
│                     COMPONENTS / SUPPLY CHAIN                    │
│  (Actuators, Sensors, Hands)                                    │
│                                                                 │
│  Harmonic Drive │ 绿的谐波 │ 双环传动 │ PSYONIC │ Inspire Hand │
│  GelSight │ Robotiq │ OnRobot                                   │
└─────────────────────────────────────────────────────────────────┘
```

---

## 10. Versioning & Maintenance

### Current Version
- **Version**: 1.0
- **Created**: February 2026
- **Last Updated**: February 2026

### Maintenance Schedule
- **Weekly**: Add new model names, company names, product names as they appear
- **Monthly**: Review category tree structure; add/merge/split categories if needed
- **Quarterly**: Full taxonomy audit; update company table; refresh conference dates

### Changelog Template
```
## Changelog

### v1.1 — [Date]
- Added: [new term/company/category]
- Changed: [reclassified X from Y to Z]
- Removed: [deprecated term]
- Notes: [reason for change]
```

### Known Gaps (To Be Filled)
- [ ] Detailed supply chain component taxonomy (bearings, encoders, cables)
- [ ] Comprehensive Chinese academic lab list
- [ ] Emerging companies tracker (pre-Series A, stealth mode)
- [ ] Detailed safety standards mapping per region (US/EU/CN/JP/KR)
- [ ] Humanoid robot spec comparison table (height, weight, DoF, payload, battery, price)

---

> **This file is the "shared language" of the entire system.**
> When in doubt about how to classify a story, consult this file first.
> When a new term appears that doesn't fit, add it here before using it elsewhere.

### references/workflow.md

# 🧭 Embodied AI News — Workflow SOP

A step-by-step Standard Operating Procedure that connects all system files into an executable daily/weekly/monthly workflow.

---

## System File Map

```
📁 Embodied AI News System
│
├── 📰 news_sources.md         — WHERE to find information
├── 🔍 search_queries.md       — HOW to search for information
├── 📝 output_templates.md     — WHAT format to output
└── 🧭 workflow.md             — WHEN and in what ORDER to do it (this file)
```

**How they connect:**

```
┌─────────────────┐     ┌──────────────────┐     ┌───────────────┐     ┌──────────────────┐
│  search_queries  │────▶│  news_sources     │────▶│  Classify &   │────▶│ output_templates  │
│  (discover)      │     │  (browse & verify) │     │  Prioritize   │     │  (generate)       │
└─────────────────┘     └──────────────────┘     └───────────────┘     └──────────────────┘
```

---

## Daily Workflow (~30 minutes)

**Goal**: Produce a daily briefing covering the last 24 hours.
**Output Template**: `Standard Format` or `Brief Format`
**Best Time**: Morning (8:00–9:00 AM)

---

### Step 1: Search & Discover (10 min)

**Use**: `search_queries.md` → **Recipe A: Daily Briefing**

Execute the 5 queries in order:

| # | Query Focus | Action |
|---|-------------|--------|
| Q1 | General embodied AI news | Scan top 10 results, bookmark relevant |
| Q2 | Foundation model / algorithm news | Scan top 10, bookmark papers & announcements |
| Q3 | Key company names | Scan top 10, bookmark demos & updates |
| Q4 | Funding & startup news | Scan top 10, bookmark deals |
| Q5 | Core media sites | Scan headlines on Robot Report & IEEE Spectrum |

**Output of this step**: A raw list of 10–20 bookmarked URLs.

---

### Step 2: Browse Priority Sources (10 min)

**Use**: `news_sources.md` → **Tier 1 (Core Media)** + **Tier 2 (Company Blogs)**

| Source | Action | Time |
|--------|--------|------|
| The Robot Report | Scan homepage headlines | 2 min |
| IEEE Spectrum Robotics | Scan latest articles | 2 min |
| TechCrunch Robotics | Check for funding/launch news | 1 min |
| Tesla AI (X/Twitter) | Check for Optimus updates | 1 min |
| Figure AI / 1X / Unitree (X) | Check for new demos | 2 min |
| QbitAI (量子位) | Scan for China ecosystem news | 2 min |

**Output of this step**: Additional 5–10 URLs added to the raw list. Duplicates removed.

---

### Step 3: Classify & Prioritize (5 min)

Sort all collected stories into the following categories:

| Category | Icon | Priority Criteria |
|----------|------|-------------------|
| Major Announcements | 🔥 | New product launch, major demo, paradigm shift |
| Foundation Models & Algorithms | 🧠 | New model release, SOTA result, open-source drop |
| Hardware & Platforms | 🦾 | New robot, component breakthrough, spec upgrade |
| Deployments & Commercial | 🏭 | Real-world deployment, customer announcement |
| Simulation & Infrastructure | 🌐 | Sim platform update, new benchmark, dataset |
| Funding & M&A | 💰 | Funding round, acquisition, IPO |
| Policy, Safety & Ethics | 🌍 | Regulation, safety standard, export control |
| China Ecosystem | 🇨🇳 | China-specific company, policy, or supply chain |

**Prioritization rules:**
1. **Lead story**: The single most impactful news item → goes to "Major Announcements"
2. **Must-include**: Any story with >3 sources covering it
3. **Skip**: Press releases with no substance, duplicate coverage, tangentially related stories
4. **Target**: 5–8 stories total for a daily briefing

**Output of this step**: A classified, prioritized list of 5–8 stories with categories assigned.

---

### Step 4: Generate Output (5 min)

**Use**: `output_templates.md` → **Standard Format** (default) or **Brief Format** (if time-constrained)

For each story, fill in the template fields:

```
For Standard Format, each story needs:
├── Headline
├── Summary (1 sentence)
├── Key Points (2-3 bullets)
├── Domain-specific metadata
│   ├── Robot/Platform (if applicable)
│   ├── Tech Stack (if applicable)
│   ├── Model Type / Hardware Type / Deployment Scale (by category)
│   └── Open Source status (for research stories)
├── Impact (1-2 sentences)
├── Source + Date
└── Link
```

**Final checks before publishing:**
- [ ] All links are working
- [ ] Dates are accurate
- [ ] No duplicate stories
- [ ] Key Takeaways section is filled (3 bullets)
- [ ] Daily Pulse stats table is populated

---

## Weekly Workflow (~90 minutes)

**Goal**: Produce a comprehensive weekly analysis.
**Output Template**: `Deep Format`
**Best Time**: Friday afternoon or Saturday morning

---

### Step 1: Aggregate the Week's Daily Briefings (10 min)

- Review all 5 daily briefings from the week
- Identify the **top 3 stories** that had the most lasting impact
- Note any **developing stories** that evolved across multiple days
- Flag stories that deserve deeper analysis

---

### Step 2: Research Deep Dive (30 min)

**Use**: `search_queries.md` → **Recipe B: Weekly Research Deep Dive**

| # | Query Focus | Action |
|---|-------------|--------|
| Q1 | arXiv cs.RO embodied AI papers | Identify top 3-5 papers by discussion volume |
| Q2 | Specific algorithm topics | Find notable diffusion policy / world model papers |
| Q3 | Sim-to-real & generalist policies | Track cross-embodiment transfer progress |
| Q4 | Open-source releases | Check for new code/model drops |

**Paper evaluation criteria:**
- Cited/discussed on X/Twitter by >5 researchers
- From a top lab (DeepMind, TRI, Stanford, CMU, Berkeley, Tsinghua)
- Introduces a new benchmark or achieves clear SOTA
- Includes open-source code or model weights

---

### Step 3: Commercial & Deployment Tracking (20 min)

**Use**: `search_queries.md` → **Recipe C: Commercial & Deployment Tracker**

Track and update:
- [ ] New deployment announcements (company → customer, scale, tasks)
- [ ] Funding rounds closed this week (amount, valuation, investors)
- [ ] Partnership or M&A activity
- [ ] Supply chain developments (new components, manufacturing capacity)

---

### Step 4: China Ecosystem Check (15 min)

**Use**: `search_queries.md` → **Recipe D: China Ecosystem Focus**

- [ ] Check Unitree, AGIBOT, UBTECH, Galbot, Fourier for updates
- [ ] Scan QbitAI and Synced Review for China-specific stories
- [ ] Check for policy announcements (subsidies, standards, industrial parks)
- [ ] Note any supply chain or export control developments

---

### Step 5: Generate Weekly Deep Dive (15 min)

**Use**: `output_templates.md` → **Deep Format**

Additional sections to fill for weekly output:
- [ ] **Benchmark / Performance tables** for research stories
- [ ] **Expert Reactions** section (check X/Twitter, blog posts)
- [ ] **Analysis & Insights** section:
  - Biggest story of the week
  - 3 emerging trends
  - Technology convergence map
  - What to watch (this week / this month / this quarter)
- [ ] **Daily Pulse** stats table with weekly aggregates

---

## Monthly Workflow (~3 hours)

**Goal**: Produce a monthly trend report and update the system itself.
**Output Template**: `Deep Format` + custom monthly summary section
**Best Time**: First Monday of the new month

---

### Part A: Monthly Trend Report (2 hours)

#### Step 1: Review All Weekly Reports (20 min)
- Identify the **top 5 stories** of the month
- Track **recurring themes** across weeks
- Note **surprises** — things that weren't on the radar at month start

#### Step 2: Thematic Deep Dives (60 min)

Choose 2–3 themes for deeper analysis. Common monthly themes:

| Theme | What to Analyze |
|-------|----------------|
| **Model Architecture Trends** | Which approaches are gaining traction? VLA vs. Diffusion vs. World Model? |
| **Hardware Race** | Who launched new platforms? How do specs compare? Price trends? |
| **Deployment Scoreboard** | Total units deployed across companies. New verticals entered. |
| **Funding Landscape** | Total $ raised. Valuation trends. New entrants vs. follow-on rounds. |
| **China vs. US** | Capability gap analysis. Policy divergence. Supply chain dynamics. |
| **Open Source Momentum** | New open-source releases. Community adoption metrics. |

#### Step 3: Generate Monthly Report (40 min)

Structure:
```
# 📊 Embodied AI Monthly Report — [Month Year]

## Executive Summary (5 bullets)
## Top 5 Stories of the Month
## Thematic Deep Dive 1: [Theme]
## Thematic Deep Dive 2: [Theme]
## Thematic Deep Dive 3: [Theme]
## Funding & Deal Tracker (table)
## Deployment Tracker (table)
## Paper Highlights (top 5 papers)
## What to Watch Next Month
## Monthly Statistics Dashboard
```

---

### Part B: System Maintenance (1 hour)

#### Step 1: Update `news_sources.md` (20 min)
- [ ] **Add** new sources discovered during the month
- [ ] **Remove** sources that have gone inactive or dropped quality
- [ ] **Re-tier** sources if their relevance has changed
- [ ] **Add** new company blogs for emerging players
- [ ] **Verify** all URLs still work

#### Step 2: Update `search_queries.md` (20 min)
- [ ] **Add** new company names that emerged this month
- [ ] **Add** new technical terms (e.g., a new model architecture name)
- [ ] **Retire** queries that consistently return noise
- [ ] **Tune** queries that return too few or too many results
- [ ] **Update** conference names with current year (e.g., "CoRL 2026" → "CoRL 2027")

#### Step 3: Update `output_templates.md` (10 min)
- [ ] **Add** new metadata fields if a new category of information has become important
- [ ] **Adjust** category names if the field's taxonomy has shifted
- [ ] **Review** whether the current template set covers all use cases

#### Step 4: Update `workflow.md` (10 min)
- [ ] **Adjust** time estimates based on actual experience
- [ ] **Add/remove** steps based on what's working
- [ ] **Update** priority sources if the landscape has shifted

---

## Quarterly Workflow (Half Day)

**Goal**: Strategic review and system overhaul.
**Best Time**: First week of Q1/Q2/Q3/Q4

---

### Step 1: Conference Season Alignment (30 min)

Check upcoming conferences and align tracking:

| Quarter | Key Events | Action |
|---------|-----------|--------|
| **Q1** (Jan–Mar) | CES, NVIDIA GTC | Track product demos, platform announcements |
| **Q2** (Apr–Jun) | ICRA, Google I/O, Automate | Track academic papers, Google robotics updates |
| **Q3** (Jul–Sep) | RSS, RoboCup, WRC (China) | Track research results, China ecosystem |
| **Q4** (Oct–Dec) | IROS, CoRL, NeurIPS | Track robot learning papers, year-end reviews |

- [ ] Add conference-specific queries to `search_queries.md`
- [ ] Set calendar reminders for key dates
- [ ] Identify which companies are likely to announce at each event

---

### Step 2: Competitive Landscape Update (60 min)

Build/update a company tracker:

```
| Company | Latest Robot | Gen | Units Deployed | Last Funding | Valuation | Key Tech |
|---------|-------------|-----|----------------|-------------|-----------|----------|
| Tesla | Optimus Gen-X | X | ~X,XXX | N/A (public) | — | End-to-end NN |
| Figure | Figure 0X | X | ~XXX | $X.XB Series X | $XXB | VLA + LLM |
| ... | ... | ... | ... | ... | ... | ... |
```

---

### Step 3: Technology Roadmap Review (60 min)

Assess progress on key technical milestones:

| Capability | Status | Key Blockers | Leading Approaches |
|-----------|--------|-------------|-------------------|
| Reliable bipedal walking | ✅ Solved | — | Model-based + RL |
| Dexterous in-hand manipulation | 🟡 Emerging | Tactile sensing, sim gap | RL + Tactile + Sim-to-Real |
| Language-conditioned task execution | 🟡 Emerging | Grounding, long-horizon | VLA, LLM planning |
| Generalist multi-task policy | 🔴 Early | Data scale, generalization | Cross-embodiment pretraining |
| Household autonomy (>1 hour) | 🔴 Early | Long-horizon, recovery | World models, hierarchical |

---

### Step 4: System Overhaul (60 min)

- [ ] Full review of all 4 system files
- [ ] Archive outdated content
- [ ] Restructure categories if the field has shifted
- [ ] Write a "Quarterly State of Embodied AI" summary (1 page)

---

## Quick Reference: Which Workflow When?

| Cadence | Time | Template | Recipe | Key Deliverable |
|---------|------|----------|--------|----------------|
| **Daily** | 30 min | Standard / Brief | Recipe A | Daily Briefing |
| **Weekly** | 90 min | Deep | Recipe A+B+C+D | Weekly Analysis |
| **Monthly** | 3 hours | Deep + Custom | All Recipes | Monthly Trend Report + System Update |
| **Quarterly** | Half day | Custom | All Recipes | Strategic Review + System Overhaul |

---

## Automation Opportunities

### What Can Be Automated
| Task | Tool / Method | Difficulty |
|------|--------------|------------|
| Query execution | Google Alerts, RSS feeds, custom scripts | Easy |
| arXiv paper monitoring | Semantic Scholar alerts, arxiv-sanity | Easy |
| Social media monitoring | X/Twitter lists, Nuzzel-like tools | Easy |
| Story deduplication | URL matching, title similarity | Medium |
| Category classification | LLM-based classification prompt | Medium |
| Template filling | LLM with structured output | Medium |
| Trend detection | Keyword frequency analysis over time | Hard |

### Recommended Automation Stack
```
Layer 1 — Ingestion:
├── Google Alerts (general queries, daily email digest)
├── RSS Reader (Feedly / Inoreader) for Tier 1 & Tier 2 sources
├── Semantic Scholar Alerts (arXiv paper tracking)
└── X/Twitter Lists (company accounts + key researchers)

Layer 2 — Processing:
├── LLM (classify, summarize, extract metadata)
├── Deduplication (URL + title matching)
└── Priority scoring (source tier × recency × discussion volume)

Layer 3 — Output:
├── Template rendering (fill output_templates.md)
├── Distribution (email, Slack, Notion, blog)
└── Archive (searchable database of past briefings)
```

---

## Troubleshooting

| Problem | Cause | Solution |
|---------|-------|---------|
| Too few results | Queries too narrow | Expand date range; use broader terms; check more sources |
| Too many results | Queries too broad | Add NOT filters; narrow date range; add domain-specific terms |
| Missing China news | English-only queries | Add Chinese keywords; check QbitAI/Synced directly |
| Stale company blogs | Infrequent posting | Rely on X/Twitter + media coverage instead |
| Duplicate stories | Multiple outlets covering same event | Deduplicate by topic, keep the most detailed source |
| Can't assess paper importance | No citation data yet (preprint) | Use X/Twitter discussion volume as a proxy |
| Template too long | Too many stories included | Use Brief format; raise the inclusion threshold to top 5 only |

---

> **Last Updated**: February 2026
> **Review Cycle**: Monthly (Part B of Monthly Workflow)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hexavi8",
  "slug": "embodied-ai-news",
  "displayName": "Embodied Ai News",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771859439063,
    "commit": "https://github.com/openclaw/skills/commit/8a84a3a9f43b08d30ac5cc9c1b240fe8e7b498c4"
  },
  "history": []
}
```

