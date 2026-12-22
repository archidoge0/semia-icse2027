---
name: kirk-content-pipeline
description: >
  Create KSVC-validated Twitter content from research PDFs. Content types:
  long threads, quick takes, breaking news, shitposts, personal commentary,
  victory laps. Triggers on "create content", "write thread", "make a post",
  "shitpost", or when working with PDFs in /Users/Shared/ksvc/pdfs.
  REQUIRED STEPS - (1a) Explore agents to scan PDFs, (1b) RLM for deep extraction,
  (1c) Cross-doc synthesis with rlm-multi, (2) KSVC holdings check (preliminary),
  (3) write data backbone, (4a) AUDIT with RLM verification, (4a.5) Gemini web
  cross-validation for FAIL/UNSOURCED inferences, (4b) Final holdings verification
  (ALL 7 models), (4c) Stylize with kirk-mode skill, (4d) humanizer pass,
  (5) save draft, (6) chart decision & generation.
---

# Kirk Content Pipeline

Create Twitter content from analyst research PDFs, validated against KSVC holdings.

## Pipeline Steps (MANDATORY)

```
1a.   Scan PDFs (Explore agents for broad screening)
1b.   Extract insights (RLM for deep extraction - text, tables, AND charts)
1c.   Cross-doc synthesis (rlm-multi for insights across sources)
2.    Check KSVC holdings (preliminary - with known tickers)
3.    Write content (data backbone, Serenity-heavy)
4a.   AUDIT (verify draft claims against source PDFs with RLM)
4a.5. GEMINI CROSS-VALIDATION (web-verify FAIL/UNSOURCED inferences)
4b.   Final Holdings Verification (check ALL 7 models with discovered tickers)
4c.   Stylize (invoke kirk-mode skill for voice/character)
4d.   Humanize (remove AI patterns)
5.    Save draft for approval
6.    Chart decision & generation (after draft crystallizes thesis)
7.    PUBLISH to final folder (clean version for posting)
```

**Never skip steps 4a-4d. Use 1a for multi-PDF screening, 1b for deep extraction, 1c for cross-doc synthesis, 4a for verification, 4a.5 for web cross-validation, 4b for final holdings check, 4c for character voice, 4d for AI pattern removal.**

**⚠️ CRITICAL: Step 1b extracts data. Step 1c synthesizes across docs. Step 4a VERIFIES the written content. Step 4a.5 CROSS-VALIDATES inferences.**
- 1b: "What does each PDF say?" (per-doc extraction)
- 1c: "What patterns emerge across PDFs?" (cross-doc synthesis)
- 4a: "Does my draft accurately reflect the sources?" (source-locked verification)
- 4a.5: "Are the flagged inferences valid per public sources?" (web cross-validation)
- 4c: "Which Kirk mode fits this situation?" (character voice)

---

## Subagent Permissions (CRITICAL)

**Subagents CANNOT Read files outside the project directory.** PDFs in `/Users/Shared/ksvc/pdfs/` are blocked. The fix: **symlink PDFs into the project directory** before spawning subagents.

**The main agent MUST create a symlink before Step 1a:**
```bash
ln -sf "/Users/Shared/ksvc/pdfs/YYYYMMDD" ".claude/pdfs-scan"
```

Then subagents Read from `.claude/pdfs-scan/filename.pdf` — this works because the path resolves inside the project.

| Access Method | `/Users/Shared/` path | Symlinked project path |
|--------------|----------------------|----------------------|
| Subagent Read tool (PDF) | ❌ Auto-denied | ✅ Works |
| Subagent Read tool (images) | ❌ Auto-denied | ✅ Works |
| Main agent Read tool | ✅ User approves | ✅ Works |
| Bash → RLM | ✅ Any path | ✅ Any path |

**Discovered 2026-02-07:** Subagents fail with `"Permission to use Read has been auto-denied (prompts unavailable)"` on `/Users/Shared/` paths. Symlink into project dir = full Read access. Tested: 19 PDFs, medium thoroughness, 125k tokens, zero errors.

---

## Content Types & Voice Blends

**Full guide:** `references/kirk-voice.md` — Read this for templates and examples.

Kirk voice = Serenity's data + Citrini7's wit + Jukan's skepticism + Zephyr's energy.

| Type | When | Blend | Key Element |
|------|------|-------|-------------|
| **Long Thread** | Deep dive, multi-source | Serenity + Jukan | TLDR + skepticism |
| **Quick Take** | Single insight, one report | Citrini7 + Serenity | Punchy + one number |
| **Breaking News** | Just dropped | Zephyr + Jukan | Reaction word + number |
| **Shitpost** | Market absurdity | Citrini7 + Zephyr | Meme format |
| **Personal Commentary** | Opinion, question | Pure Jukan | First-person + uncertainty |
| **Victory Lap** | KSVC call worked | Pure Zephyr | Entry/Now + thesis |

### Quick Formulas

**Long Thread:** Hook → TLDR → Numbers → Skepticism → Position

**Quick Take:** Headline number → Context → "If you're looking now..."

**Breaking News:** "Huge." / "Well well well..." → Key number → Source

**Victory Lap:** "$TICKER up X% since KSVC added it" → Entry/Now → Thesis validated

---

## Step 1a: Scan PDFs with Explore Agents

Use Explore agents for **broad screening** when you have many PDFs to review. This is faster than RLM for initial discovery.

### Step 1a.0: Check Published Threads (MANDATORY - DO FIRST)

**⚠️ Before scanning any PDFs, check what Kirk has already posted.**

```bash
# List all published threads
ls /Users/Shared/ksvc/threads/

# Read recent thread.md files to understand what topics are covered
```

For each published thread, note:
- **Topic** (what was the thesis?)
- **Source PDFs used** (check _metadata.md)
- **Date** (how recent?)

**Then when selecting a topic after scanning, REJECT any topic that:**
- Uses the same primary source PDF as a published thread
- Covers the same thesis/angle (even if from different sources)
- Would read as a repeat to Kirk's followers

**Acceptable overlap:**
- A follow-up/update to a previous thread with NEW data (e.g., earnings confirm the thesis)
- A different angle on the same sector (e.g., posted about ABF shortage, now posting about specific company earnings)
- Explicitly framed as "update: here's what changed since my last post on X"

**Why this exists (Case Study — ABF Substrate, 2026-02-07):**

Kirk published a 10-tweet thread on Feb 5 covering Goldman's ABF shortage report (10%→21%→42%, Kinsus/NYPCB/Unimicron). On Feb 7, the pipeline picked the same Goldman report and produced a 3-tweet quick take with the same numbers, same companies, same angle. We didn't check published threads first, so we wasted a pipeline run on duplicate content when 10 other fresh topic angles were available.

### When to Use
- Screening 10+ PDFs to find relevant ones
- Finding cross-document connections
- Building a thesis from multiple sources
- Don't know which PDFs matter yet

### How to Scan
```
1. Check published threads (Step 1a.0 above)

2. List recent PDF folders and count PDFs
   ls /Users/Shared/ksvc/pdfs/ | tail -5
   ls /Users/Shared/ksvc/pdfs/YYYYMMDD/ | wc -l

3. Symlink PDFs into project directory (REQUIRED for subagent access)
   ln -sf "/Users/Shared/ksvc/pdfs/YYYYMMDD" ".claude/pdfs-scan"

4. Split PDFs into groups and spawn parallel Explore agents
   TARGET: ~5 PDFs per agent. Spawn ALL agents in a single message.
   - Each agent gets a specific list of filenames to scan
   - All agents run simultaneously → total time = slowest agent
   - Haiku is cheap — more agents = faster with no meaningful cost increase
```

### Agent Sizing

| PDFs | Agents | PDFs/Agent | Expected Time |
|------|--------|-----------|---------------|
| ≤5 | 1 | all | ~25s |
| 6-10 | 2 | ~5 each | ~25s |
| 11-15 | 3 | ~5 each | ~25s |
| 16-20 | 4 | ~5 each | ~25s |
| 21-30 | 5-6 | ~5 each | ~30s |

**Why ~5 PDFs per agent?** Sweet spot for speed. Each PDF takes ~4-8s to Read + summarize. 5 PDFs ≈ 25s per agent. Adding more PDFs per agent saves nothing (same total tokens) but makes wall-clock time worse.

**Cost:** Haiku is cheap. 4 agents × 5 PDFs × ~4k tokens = ~80k input tokens total — same as 1 agent doing all 20. Parallelism is free.

**Cross-doc synthesis trade-off:** Each agent only sees its batch, so cross-batch themes are the main agent's job. This is fine — the main agent merges all results anyway.

### Example: Spawn Explore Agents

**Step 1: Main agent creates symlink and lists PDFs:**
```bash
ln -sf "/Users/Shared/ksvc/pdfs/20260205" ".claude/pdfs-scan"
/bin/ls ".claude/pdfs-scan/"
```

**Step 2: Split filenames into groups and spawn agents in parallel (single message, multiple Task calls):**
```
# Agent 1 — first batch
Task(subagent_type="Explore", prompt="""
**THOROUGHNESS: medium**

Scan these specific PDFs for content angles:
- file1.pdf
- file2.pdf
- file3.pdf
- file4.pdf
- file5.pdf
- file6.pdf
- file7.pdf

For each PDF, Read enough pages to understand the full thesis (use judgment — some need 1-2 pages, others 1-5):

Read(file_path="/Users/dydo/Documents/agent/ksvc-intern/.claude/pdfs-scan/FILENAME.pdf", pages="1-5")

For each PDF extract:
- Company/sector, ticker, rating, price target
- Key thesis and supporting numbers
- Supply chain connections
- Potential content angles

After scanning your batch, provide:
1. Per-PDF summary (2-3 sentences each)
2. Cross-document themes within your batch
3. Which PDFs are most relevant for deep extraction
""")

# Agent 2 — second batch (SPAWN IN SAME MESSAGE as Agent 1)
Task(subagent_type="Explore", prompt="""
... same prompt with file8.pdf through file14.pdf ...
""")

# Agent 3 — third batch (SPAWN IN SAME MESSAGE)
Task(subagent_type="Explore", prompt="""
... same prompt with file15.pdf through file20.pdf ...
""")
```

**Step 3: Main agent synthesizes results from all agents:**
After all agents return, the main agent:
1. Merges per-PDF summaries
2. Identifies cross-agent themes (patterns Agent 1 found + patterns Agent 2 found)
3. Picks top 3 content angles across all PDFs
4. Selects 2-5 PDFs for Step 1b deep extraction

### Output: Identify Which PDFs Matter
After scanning, you'll know:
- Which reports have the best data
- Cross-document connections (e.g., "3 reports confirm memory shortage")
- **Thesis recommendations** (2-3 angles to explore)
- Which to deep-extract with RLM

**⚠️ WARNING: Explore agents can hallucinate specific numbers.** Treat all numbers from Explore summaries as "unverified claims" until RLM grep confirms them. Component counts, percentages, and market sizing are especially prone to errors.

**Capacity (tested 2026-02-07):** Single Explore agent (haiku) handled 19 PDFs at medium thoroughness in 83 seconds, using 125k tokens (~4k tokens/PDF for pages 1-5). 3 agents in parallel = ~30-40s for the same batch.

---

## Step 1b: Deep Extract with RLM

Use RLM for **deep extraction** from specific PDFs you've identified in Step 1a.

**MANDATORY for any number you'll publish.** Explore agents summarize; RLM verifies.

### When to Use
- You know which 2-5 PDFs matter most
- Need specific numbers, charts, tables
- Building cross-document verification tables
- Extracting technical details (fabs, yields, WPM)

### Single PDF
```bash
cd ~/.claude/skills/rlm-repl/scripts
python3 rlm_repl.py init "/Users/Shared/ksvc/pdfs/YYYYMMDD/file.pdf" --extract-images
python3 rlm_repl.py exec -c "print(grep('revenue|growth|target|price', max_matches=20, window=200))"
```

### Multiple PDFs (synthesis)
```bash
cd ~/.claude/skills/rlm-repl-multi/scripts
python3 rlm_repl.py init "/path/to/report1.pdf" --name report1 --extract-images
python3 rlm_repl.py init "/path/to/report2.pdf" --name report2 --extract-images
python3 rlm_repl.py exec -c "results = grep_all('keyword', max_matches_per_context=20)"
```

### View Extracted Charts/Images
```bash
# List images from a context
python3 rlm_repl.py exec --name report1 -c "print(list_images())"

# Get image path, then use Read tool to view
python3 rlm_repl.py exec --name report1 -c "print(get_image(0))"
```

Charts often contain key data (P/B trends, margin history, capacity timelines) that text extraction misses.

### Extraction Validation (MANDATORY)

**⚠️ After EVERY `rlm_repl.py init`, validate the extraction actually worked.**

RLM reports `chars_extracted` after init. A multi-page analyst report should yield thousands of chars. If you get suspiciously few, the PDF is likely image-based and RLM only extracted metadata/headers.

**Validation rule:**

| Chars Extracted | Expected Report Type | Action |
|----------------|---------------------|--------|
| > 5,000 | Multi-page report | ✅ Proceed with grep |
| 1,000 - 5,000 | Short note / partial | ⚠️ Check `list_images()` — if many images, trigger fallback |
| < 1,000 | Image-based PDF | ❌ **MUST use Read tool fallback** |

**The threshold is context-dependent.** A 20-page Goldman Sachs report yielding 666 chars is obviously broken. A 1-page pricing table yielding 800 chars might be fine. Use judgment, but when in doubt, fallback.

**Mandatory Fallback when RLM extraction is low:**

```bash
# Step 1: RLM init (always try first)
python3 rlm_repl.py init "/path/to/report.pdf" --extract-images
# Output: "Extracted 666 chars from 15 pages, saved 9 images"

# Step 2: Check - is 666 chars enough for a 15-page report? NO.
# → Trigger fallback

# Step 3: Check extracted images first (they may contain the data)
python3 rlm_repl.py exec -c "print(list_images())"
# View extracted images with Read tool
# Read(file_path="/path/to/extracted/image-0.png")

# Step 4: Read the PDF directly (use symlinked path for subagents)
# Read(file_path=".claude/pdfs-scan/report.pdf", pages="1-10")
# Read(file_path=".claude/pdfs-scan/report.pdf", pages="11-20")
```

**⚠️ Path rule:** Subagents must Read PDFs via the symlinked project path (`.claude/pdfs-scan/`), NOT from `/Users/Shared/`. See "Subagent Permissions" section above.

**Why this exists (Case Study — ABF Substrate Shortage, 2026-02-07):**

Goldman Sachs published two reports: a main ABF upcycle report (71K chars, extracted fine) and a Kinsus upgrade report (15 pages, but only 666 chars extracted). We skipped the Kinsus PDF because "the main report had everything we needed." It didn't. The Kinsus report had unique data (company-specific capacity plans, margin guidance, order book details) that would have strengthened the thread. Skipping it was lazy — the Read tool fallback takes 30 seconds and would have recovered the data.

**Rules:**
1. **Never skip a relevant PDF just because RLM extraction was low.** Use the fallback.
2. **Check extracted images.** RLM with `--extract-images` often saves chart/table images even when text extraction fails. View them with Read tool.
3. **Log the fallback.** In the extraction cache, note `"extraction_method": "read_fallback"` so audit knows the data source.
4. **If fallback also fails** (corrupted PDF, DRM), document it and move on. But you must TRY.

### RLM Cache: Include Visual Data

When extracting, capture **all** data types for potential chart generation later:

| Source Type | What to Extract | Cache Format |
|-------------|-----------------|--------------|
| Text numbers | Exact quotes with page refs | `{"value": 5.3, "unit": "B", "source": "p.3", "quote": "規模約53億美元"}` |
| Tables | Full table as structured JSON | `{"columns": [...], "rows": [...], "source": "p.20"}` |
| Charts | Data points + source image path | `{"data": {...}, "source_image": "pdf-3-1.png", "page": 3}` |

**Why cache visual data?** Step 6 (chart generation) needs this. If you only cache text, you'll lose table structures and chart data points that make great visualizations.

### Cross-Document Reasoning
Build thesis by triangulating claims across multiple reports:
```bash
# Find where multiple reports discuss the same topic
python3 rlm_repl.py exec -c "results = grep_all('DRAM.*price|ASP', max_matches_per_context=5)"

# Compare forecasts across sources
python3 rlm_repl.py exec -c "results = grep_all('2026|2027|growth|demand', max_matches_per_context=5)"
```

Use cross-doc to verify:
- Do multiple sources agree on price forecasts?
- Are supply constraint timelines consistent?
- Any contradictions between reports?

---

## Step 1b.5: Build Extraction Cache (MANDATORY)

**⚠️ Why this step exists:** RLM creates `state.pkl` during extraction, but the writing phase (Step 3) doesn't access it. Without a persistent cache, writers rely on memory, leading to errors like wrong product types, missing time periods, or source attribution mistakes.

**What this does:** Extracts from `state.pkl` (RLM's internal format) into structured JSON with context labels that the writing phase can reference.

### When to Run

**After Step 1b (RLM extraction) and before Step 3 (writing).**

| Workflow | When to Cache |
|----------|---------------|
| Single PDF (rlm-repl) | After `rlm_repl.py init` completes |
| Multiple PDFs (rlm-repl-multi) | After all `init` commands complete |

### How to Build Cache

**New in v2:** Auto-generates source tags and attribution map from PDF filenames!

**Single PDF (rlm-repl):**
```bash
cd ~/.claude/skills/kirk-content-pipeline/scripts

# Auto-extracts from default rlm-repl state location
python3 build_extraction_cache.py \
  --output /path/to/draft-assets/rlm-extraction-cache.json
```

**Multiple PDFs (rlm-repl-multi):**
```bash
cd ~/.claude/skills/kirk-content-pipeline/scripts

# Use --multi flag to load from rlm-repl-multi state
python3 build_extraction_cache.py \
  --multi \
  --output /path/to/draft-assets/rlm-extraction-cache.json
```

**With Cross-Doc Synthesis (Optional):**
```bash
# Add manual synthesis descriptions for cross-doc insights
python3 build_extraction_cache.py \
  --multi \
  --output /path/to/draft-assets/rlm-extraction-cache.json \
  --synthesis /path/to/cross-doc-synthesis.json
```

**Synthesis format** (optional, for complex multi-source threads):
```json
{
  "dual_squeeze_thesis": {
    "description": "Memory shortage (1Q26) + ABF substrate shortage (2H26) = compounding AI server bottleneck",
    "components": [
      {"topic": "Memory Pricing", "source": "gfhk_memory", "timeframe": "1Q26"},
      {"topic": "Abf Shortage", "source": "goldman_abf", "timeframe": "2H26-2028"}
    ]
  }
}
```

**What auto-generates:**
- ✅ Source tags from PDF filenames ("GFHK - Memory.pdf" → tag: "GFHK")
- ✅ Topics with primary_source, key_metrics, source_context
- ✅ Extraction entries with full context labels (product_type, time_period, units, scope)

### Cache Format

The cache includes **context labels** and **attribution map** to prevent common errors:

```json
{
  "cache_version": "1.0",
  "generated_at": "2026-02-05T14:00:00",
  "sources": [
    {
      "source_id": "gfhk_memory",
      "pdf_path": "/Users/Shared/ksvc/pdfs/20260204/GFHK - Memory.pdf",
      "pdf_name": "GFHK - Memory price impact.pdf",
      "tag": "GFHK",
      "chars_extracted": 13199
    },
    {
      "source_id": "goldman_abf",
      "pdf_path": "/Users/Shared/ksvc/pdfs/20260204/Goldman ABF shortage.pdf",
      "pdf_name": "Goldman Sachs ABF shortage report.pdf",
      "tag": "Goldman Sachs",
      "chars_extracted": 25000
    }
  ],
  "extractions": [
    {
      "entry_id": "mem_001",
      "source_id": "gfhk_memory",
      "figure": "Figure 2",
      "page": 3,
      "metric": "Total BOM",
      "product_type": "HGX B300 8-GPU server",
      "time_period": "3Q25 → 1Q26E",
      "units": "dollars per server",
      "scope": "single HGX B300 8-GPU server",
      "values": {
        "before": "$369k",
        "after": "$408k",
        "change": "+$39k"
      },
      "context": "Memory price impact on AI server BOM",
      "source_quote": "Figure 2: HGX B300 8-GPU server BOM...",
      "verification": "RLM grep + visual inspection"
    }
  ],
  "source_attribution_map": {
    "topics": {
      "Memory Pricing": {
        "primary_source": "gfhk_memory",
        "tag": "GFHK",
        "key_metrics": ["HBM3e ASP", "DDR5-6400 (128GB)", "NVMe SSD (3.84TB)", "Total BOM"],
        "source_context": "Figures: Figure 2; Time periods: 3Q25 → 1Q26E",
        "notes": "4 extractions from this source"
      },
      "Abf Shortage": {
        "primary_source": "goldman_abf",
        "tag": "Goldman Sachs",
        "key_metrics": ["ABF shortage ratio", "Kinsus PT", "NYPCB PT", "Unimicron PT"],
        "source_context": "Time periods: 2H26, 2027, 2028",
        "notes": "5 extractions from this source"
      }
    },
    "cross_doc_synthesis": {
      "dual_squeeze_thesis": {
        "description": "Memory shortage (1Q26) + ABF substrate shortage (2H26) = compounding AI server bottleneck",
        "components": [
          {"topic": "Memory Pricing", "source": "gfhk_memory", "timeframe": "1Q26"},
          {"topic": "Abf Shortage", "source": "goldman_abf", "timeframe": "2H26-2028"}
        ]
      }
    }
  }
}
```

**Key fields that prevent errors:**
- `product_type`: Prevents "GB300 rack" when source says "HGX B300 server"
- `time_period`: Prevents missing "3Q25 → 1Q26E" context
- `source_id`: Prevents "Goldman's BOM" when data is from GFHK
- `tag`: Auto-extracted from PDF filename for quick attribution
- `units`: Prevents "22.5B racks" when source means "22.5bn dollars"
- `scope`: Prevents "per rack" when source means "per server"

**Attribution map benefits:**
- `topics`: Topic-level mapping showing which source is primary authority
- `key_metrics`: Quick lookup of what each source covers
- `source_context`: Summary of figures, time periods covered
- `cross_doc_synthesis`: Manual insights connecting multiple sources

### Integration with Step 3 (Writing)

**MANDATORY: Reference the cache when writing.**

**Step 3a: Load cache and attribution map:**
```python
cache = load_json('rlm-extraction-cache.json')
attr_map = cache['source_attribution_map']

# Get topic attribution
topic = "Memory Pricing"
source_tag = attr_map['topics'][topic]['tag']  # "GFHK"
key_metrics = attr_map['topics'][topic]['key_metrics']
```

**Step 3b: Write using cache labels and attribution:**
```markdown
## Content

3/ Memory squeeze is already here. GFHK's BOM breakdown (3Q25 → 1Q26E):
- HBM3e ASP: $3,756 → $4,378 (+17%)
- DDR5-6400 (128GB): $563 → $1,920 (+241%)
- HGX B300 8-GPU server BOM: $369k → $408k
```

**Source:** `rlm-extraction-cache.json`, entry `mem_001`, `mem_002`, `mem_003`

**Context labels from cache:**
- Product type: HGX B300 8-GPU server (not GB300 rack)
- Time period: 3Q25 → 1Q26E (quarterly change)
- Source: GFHK Figure 2 (via attribution map tag)

**Attribution map usage:**
- Used `topics["Memory Pricing"]["tag"]` → "GFHK"
- Verified metrics against `key_metrics` list
- Cross-doc synthesis: See `dual_squeeze_thesis` for memory + ABF connection

### Enforcement

**Before saving draft (Step 5), verify:**
- [ ] Every published number has a cache entry
- [ ] Product types match cache labels
- [ ] Time periods included from cache
- [ ] Source attributions match cache `source_id` and attribution map `tag`
- [ ] Units match cache (dollars vs racks, per server vs per datacenter)
- [ ] Cross-doc claims reference `cross_doc_synthesis` if applicable

**Red flags - stop if you notice:**
- Writing numbers from memory instead of cache
- Product type differs from cache (`product_type` field)
- Missing time period when cache has `time_period`
- Attributing to wrong source vs cache `source_id`
- Using wrong tag (e.g., "Goldman" for GFHK data)
- Missing cross-doc synthesis when connecting multiple sources

### Manual Cache Building

If automatic extraction fails, manually create cache entries:

```json
{
  "entry_id": "manual_001",
  "source_id": "report_name",
  "metric": "Component count",
  "product_type": "Humanoid robot (dexterous hand)",
  "values": {"count": 22},
  "units": "DOF (degrees of freedom)",
  "context": "Dexterous hand articulation",
  "source_quote": "22自由度靈巧手",
  "verification": "Manual extraction from p.15",
  "notes": "Summed from finger joints (20) + wrist (2)"
}
```

**See:** `~/.claude/skills/kirk-content-pipeline/scripts/README-extraction-cache.md` for full documentation.

---

## Step 1c: Cross-Doc Synthesis (RECOMMENDED)

**Why this step exists:** Steps 1a and 1b produce per-document facts. Without explicit synthesis, the pipeline gravitates toward single-source claims ("KHGEARS P/E is 20x") rather than cross-doc insights ("Taiwan brokers are more bullish than Western analysts on humanoid robotics").

### When to Use

| Scenario | Use 1c? |
|----------|---------|
| Multiple PDFs on same topic | **Yes** |
| Comparing broker views | **Yes** |
| Finding consensus/disagreement | **Yes** |
| Single PDF deep dive | No (skip to Step 2) |
| Breaking news (speed matters) | No (skip to Step 2) |

### What 1c Produces

| Output Type | Example | Audit Requirement |
|-------------|---------|-------------------|
| **Consensus claim** | "3 of 4 brokers see DRAM ASP rising in 2H26" | Cross-doc (rlm-multi) |
| **Comparative insight** | "HIWIN at 38x vs KHGEARS at 20x - market pricing in certainty" | Cross-doc (rlm-multi) |
| **Disagreement flag** | "MS says neutral, local brokers say buy - who's right?" | Cross-doc (rlm-multi) |
| **Synthesized thesis** | "Taiwan supply chain undervalued vs China peers" | Cross-doc (rlm-multi) |

### How to Run Cross-Doc Synthesis

```bash
cd ~/.claude/skills/rlm-repl-multi/scripts

# Initialize all relevant PDFs
python3 rlm_repl.py init "/path/to/broker1.pdf" --name broker1
python3 rlm_repl.py init "/path/to/broker2.pdf" --name broker2
python3 rlm_repl.py init "/path/to/broker3.pdf" --name broker3

# Ask synthesis questions (not just extraction)
python3 rlm_repl.py exec -c "
# Question 1: Do they agree on market sizing?
market_data = grep_all('market size|TAM|規模|billion|億', max_matches_per_context=10)
print('=== MARKET SIZE ACROSS SOURCES ===')
print(market_data)
"

python3 rlm_repl.py exec -c "
# Question 2: Compare recommendations
ratings = grep_all('BUY|SELL|NEUTRAL|買進|賣出|中立|rating|recommendation', max_matches_per_context=10)
print('=== RATINGS COMPARISON ===')
print(ratings)
"

python3 rlm_repl.py exec -c "
# Question 3: Find disagreements
pe_data = grep_all('P/E|PE|本益比|target price|目標價', max_matches_per_context=10)
print('=== VALUATION COMPARISON ===')
print(pe_data)
"
```

### Synthesis Questions to Ask

| Category | Questions |
|----------|-----------|
| **Consensus** | Do sources agree on [market size / timeline / key risk]? |
| **Comparison** | How does [broker A] view differ from [broker B]? |
| **Valuation** | Are local vs foreign analysts pricing the same? |
| **Timeline** | Do sources agree on [catalyst / inflection point]? |
| **Risk** | What risks does one source mention that others miss? |

### Output Format: Synthesis Cache

After running 1c, document synthesized insights for Step 3 (writing):

```markdown
## Cross-Doc Synthesis (Step 1c)

**Sources:** broker1 (永豐), broker2 (MS), broker3 (Citi)

### Consensus
- Market size: All 3 agree on $5-6B (2025) → $30-35B (2029)
- CAGR: 55-60% range across all sources

### Disagreements
- HIWIN: MS says NEUTRAL (38x too rich), 永豐 silent, Citi no coverage
- Timeline: 永豐 more bullish on 2026 ramp, MS cautious until 2027

### Comparative Insights (use in thread)
- "Taiwan brokers (永豐) bullish on KHGEARS; Western analysts (MS) more cautious on HIWIN"
- "Local coverage sees 2026 inflection; foreign houses waiting for 2027 proof points"

### Audit Flag
These synthesized claims require cross-doc verification in Step 4b:
- [ ] "3 sources agree on market size" → verify all 3 sources
- [ ] "Local vs foreign view divergence" → verify specific ratings from each
```

### Integration with Audit (Step 4a)

**⚠️ CRITICAL:** Synthesized claims from Step 1c MUST be flagged for cross-doc audit in Step 4a.

In the audit manifest, mark these claims with `cross-doc: true`:

```markdown
## Claims to Verify

| # | Claim | Type | Source ID | Cross-Doc? |
|---|-------|------|-----------|------------|
| 1 | KHGEARS P/E 20x | P/E | src1 | No |
| 2 | Market consensus $5.3B | Consensus | src1, src2, src3 | **Yes** |
| 3 | Local vs foreign view divergence | Synthesis | src1, src2 | **Yes** |
```

Cross-doc claims use `rlm-repl-multi` for verification, not parallel single-doc agents.

---

### Extract with Technical Specificity
Go beyond surface numbers. Extract:
- Wafer capacity (WPM)
- Fab names (M15X, P4L, X2)
- Yield percentages
- Process nodes (1b, 1c)
- Component counts per unit

| Question | Extract |
|----------|---------|
| What | One-sentence summary |
| Why | Why readers should care |
| Who | Companies/tickers affected |
| When | Timeline (specific quarters) |
| Where | Fab locations, geography |
| How | Mechanism with technical detail |

---

## Step 2: Check KSVC Holdings (Initial)

**⚠️ CRITICAL:** This is a preliminary check. You MUST run Step 4c (Final Holdings Verification) after writing content to catch any tickers discovered during extraction.

### All Models (7 Total)
- **US Models:** usa-model1 ~ usa-model5 (5 models)
- **Taiwan (TWSE) Models:** twse-model1 ~ twse-model2 (2 models)

### Step 2a: Identify All Possible Tickers

**Before querying the API**, identify ALL possible identifiers for the company:

```bash
# Example: Global Unichip Corp
# Identifiers to search:
# - US ticker: N/A (not US-listed)
# - Taiwan ticker: 3443
# - Chinese name: 創意 or 全球晶圓科技
# - English name: Global Unichip, GUC
# - Stock code: 3443 TW (TWSE format)

# For Taiwan stocks, verify ticker via TWSE API first:
curl -s "https://www.twse.com.tw/en/api/codeQuery?query=3443"
# Returns: {"query":"3443","suggestions":["3443\tGUC"]}
```

**Rules:**
1. **US stocks:** Search by ticker only (e.g., "MU", "AMD", "NVDA")
2. **Taiwan stocks:** Search by stock code (e.g., "3443") - may appear as "3443 創意" in API
3. **If unsure:** Check both US and TWSE models

### Step 2b: Query All 7 Models

**NEVER assume a stock isn't held without checking ALL 7 models.**

**RECOMMENDED: Use tradebook for accurate entry prices and current status**

```bash
# FASTEST METHOD: Check tradebook for entry price + status
# (Works for all models - US and TWSE)
curl -s "https://kicksvc.online/api/twse-model2" | \
  jq '.tradebook[] | select(.ticker == 6285 or .ticker == 3491) |
  {ticker, enterDate, enterPrice, todayPrice, profitPercent, exitDate}'

# Returns:
# {
#   "ticker": 6285,
#   "enterDate": "Wed, 28 Jan 2026 00:00:00 GMT",
#   "enterPrice": 162.0,
#   "todayPrice": 207.5,  # ⚠️ May be stale! Use Yahoo Finance for current
#   "profitPercent": 28.09,  # ⚠️ Based on stale todayPrice
#   "exitDate": null  # null = still holding
# }
```

**⚠️ CRITICAL: API's `todayPrice` and `profitPercent` can be STALE (hours or days old). Always verify current price with Yahoo Finance API (Step 2d).**

**FALLBACK: Check equitySeries (slower, less data)**

```bash
# Check ALL 5 US models
for i in 1 2 3 4 5; do
  echo "=== USA-Model $i ==="
  curl -s "https://kicksvc.online/api/usa-model$i" | \
    jq --arg t "MU" '.equitySeries[0].series[] | select(.Ticker == $t) |
    {ticker: .Ticker, return: .data[-1].value}'
done

# Check ALL 2 TWSE models (search by stock code)
for i in 1 2; do
  echo "=== TWSE-Model $i ==="
  curl -s "https://kicksvc.online/api/twse-model$i" | \
    jq '.equitySeries[0].series[] | select(.Ticker | contains("3443")) |
    {ticker: .Ticker, return: .data[-1].value}'
done
```

**Why still use equitySeries?**
1. **Historical tracking:** Shows return % evolution over time (`.data[]` array)
2. **Verification:** Confirms position is still active
3. **Fallback:** If tradebook is unavailable or empty
4. **Entry date discovery:** First data point (return ≈ 0) indicates entry date

**Example: Finding entry date from equitySeries**
```bash
# Get all data points to find entry date
curl -s "https://kicksvc.online/api/twse-model2" | \
  jq '.equitySeries[0].series[] | select(.Ticker | contains("6285")) | .data[0]'
# Returns: {"date": "2026-01-28 00:00:00", "value": 0}
# Entry date: Jan 28, 2026
```

### Step 2c: Verification and Fallback Strategy

**Use all three data sources for robustness:**

| Data Source | When to Use | What It Shows | Limitation |
|-------------|-------------|---------------|------------|
| **tradebook** | Primary | Entry date, entry price, exit status | `todayPrice` may be stale |
| **equitySeries** | Verification | Return % over time, position status | No entry price/date |
| **filledOrders** | Fallback | Actual trade orders, prices | Empty if model didn't reset recently |

**Recommended workflow:**

```bash
# 1. PRIMARY: Get entry details from tradebook
TRADEBOOK=$(curl -s "https://kicksvc.online/api/twse-model2" | \
  jq '.tradebook[] | select(.ticker == 6285)')

# 2. VERIFY: Cross-check with equitySeries
EQUITY=$(curl -s "https://kicksvc.online/api/twse-model2" | \
  jq '.equitySeries[0].series[] | select(.Ticker | contains("6285"))')

# 3. FALLBACK: If tradebook empty, check filledOrders
if [ -z "$TRADEBOOK" ]; then
  curl -s "https://kicksvc.online/api/twse-model2" | \
    jq '.filledOrders[] | select(.ticker | contains("6285"))'
fi
```

**Cross-verification example:**

```bash
# Check if tradebook and equitySeries agree on position status
TRADEBOOK_HELD=$(curl -s "https://kicksvc.online/api/twse-model2" | \
  jq '.tradebook[] | select(.ticker == 6285 and .exitDate == null) | .ticker')

EQUITY_HELD=$(curl -s "https://kicksvc.online/api/twse-model2" | \
  jq '.equitySeries[0].series[] | select(.Ticker | contains("6285")) | .Ticker')

# If both show position, high confidence
# If only one shows position, investigate discrepancy
```

**Fallback: Check filledOrders (if tradebook empty)**

If equitySeries is empty OR tradebook is empty (rare, but possible after model reset):

```bash
# Check ALL US models - filledOrders
for i in 1 2 3 4 5; do
  echo "=== USA-Model $i filledOrders ==="
  curl -s "https://kicksvc.online/api/usa-model$i" | \
    jq '.filledOrders[] | select(.ticker == "MU") | {ticker, price, quantity}'
done

# Check ALL TWSE models - filledOrders
for i in 1 2; do
  echo "=== TWSE-Model $i filledOrders ==="
  curl -s "https://kicksvc.online/api/twse-model$i" | \
    jq '.filledOrders[] | select(.ticker | contains("3443")) | {ticker, price, quantity}'
done
```

**When data sources disagree:**

| Scenario | Action |
|----------|--------|
| tradebook shows position, equitySeries doesn't | Trust tradebook (equitySeries may lag) |
| equitySeries shows position, tradebook doesn't | Investigate - check filledOrders |
| filledOrders shows buy but no current position | Position was closed - check tradebook.exitDate |
| All three empty | Position not held in this model |

### Step 2e: Document Holdings with Accurate Returns

**CRITICAL:** Always calculate actual returns using:
1. **Entry price** from `tradebook.enterPrice`
2. **Current price** from Yahoo Finance API (NOT KSVC API's stale `todayPrice`)

**Output format (with accurate data):**
```markdown
**KSVC Holdings Check:**
- ✅ WNC (6285.TW) - Held in TWSE Model 2
  - Entry: Jan 28, 2026 @ NT$162
  - Current: NT$187 (Yahoo Finance)
  - Gain: +15.4% (actual, not API's stale 28%)
- ✅ UMT (3491.TWO) - Held in TWSE Model 2
  - Entry: Jan 28, 2026 @ NT$1,120
  - Current: NT$1,280 (Yahoo Finance)
  - Gain: +14.3% (actual, not API's stale 23%)
- ❌ Not held in TWSE Model 1 or USA Models 1-5

**Note:** API's equitySeries and tradebook.todayPrice can lag hours/days behind market.
Always use Yahoo Finance for current prices.
```

**If NOT held in any model:**
```markdown
**KSVC Holdings Check:**
- ❌ Not held in any of 7 models (checked USA 1-5, TWSE 1-2)
- Content angle: Industry analysis / Market observation
```

### Integration Strategies

| Situation | Approach | Example |
|-----------|----------|---------|
| **Held (US)** | Call out position | "KSVC Model1 holds $MU at $412 entry" |
| **Held (TW)** | Call out position | "KSVC台股Model1持有台積電 (2330)" |
| **Not held** | Industry framing | "Memory cycle benefits $MU, SK Hynix" |
| **Win** | Victory lap | "$MU +15% since Model1 added it" |

### Step 2d: Current Price Check (Yahoo Finance API - REQUIRED)

**⚠️ CRITICAL:** ALWAYS use Yahoo Finance for current prices. KSVC API's `todayPrice` can be stale.

**US stocks:**
```bash
# Get current price
TICKER="MU"
curl -s -A "Mozilla/5.0" "https://query1.finance.yahoo.com/v8/finance/chart/$TICKER?interval=1d&range=1d" | \
  jq '.chart.result[0].meta.regularMarketPrice'

# Get full market data
curl -s -A "Mozilla/5.0" "https://query1.finance.yahoo.com/v8/finance/chart/$TICKER?interval=1d&range=1d" | \
  jq '.chart.result[0].meta | {symbol, regularMarketPrice, currency, regularMarketTime}'
```

**Taiwan stocks (use .TW or .TWO suffix):**
```bash
# WNC (6285.TW)
curl -s -A "Mozilla/5.0" "https://query1.finance.yahoo.com/v8/finance/chart/6285.TW?interval=1d&range=1d" | \
  jq '.chart.result[0].meta | {symbol, regularMarketPrice, currency, regularMarketTime}'

# UMT (3491.TWO - OTC stocks use .TWO)
curl -s -A "Mozilla/5.0" "https://query1.finance.yahoo.com/v8/finance/chart/3491.TWO?interval=1d&range=1d" | \
  jq '.chart.result[0].meta | {symbol, regularMarketPrice, currency, regularMarketTime}'
```

**Taiwan ticker suffixes:**
- `.TW` - Listed on Taiwan Stock Exchange (TWSE)
- `.TWO` - Listed on Taipei Exchange (TPEx/OTC)

**Calculate actual gain (not API's stale profit%):**
```bash
# Example: WNC
TICKER="6285.TW"
ENTRY=162  # From tradebook.enterPrice
CURRENT=$(curl -s -A "Mozilla/5.0" "https://query1.finance.yahoo.com/v8/finance/chart/$TICKER?interval=1d&range=1d" | jq '.chart.result[0].meta.regularMarketPrice')
echo "$TICKER: NT\$$CURRENT | Entry: NT\$$ENTRY | Gain: $(awk "BEGIN {printf \"%.1f\", ($CURRENT - $ENTRY) / $ENTRY * 100}")%"

# Output: 6285.TW: NT$187 | Entry: NT$162 | Gain: +15.4%
```

**Complete workflow (tradebook + Yahoo Finance):**
```bash
# 1. Get entry price from tradebook
ENTRY=$(curl -s "https://kicksvc.online/api/twse-model2" | jq '.tradebook[] | select(.ticker == 6285) | .enterPrice')

# 2. Get current price from Yahoo Finance
CURRENT=$(curl -s -A "Mozilla/5.0" "https://query1.finance.yahoo.com/v8/finance/chart/6285.TW?interval=1d&range=1d" | jq '.chart.result[0].meta.regularMarketPrice')

# 3. Calculate actual gain
echo "Entry: NT\$$ENTRY | Current: NT\$$CURRENT | Gain: $(awk "BEGIN {printf \"%.1f\", ($CURRENT - $ENTRY) / $ENTRY * 100}")%"
```

---

## Step 3: Write Content

**See `references/kirk-voice.md` for full templates and examples.**

### Thread Numbering Convention

| Format | When to Use |
|--------|-------------|
| No number on Tweet 1 | Recommended - cleaner hook, stands alone if quoted/shared |
| `2/`, `3/`, etc. | Standard thread format - signals "2 of N" |
| `1/` on first tweet | Optional - explicit "thread incoming" signal |

**Why skip number on first tweet:**
- Hook tweet often gets shared standalone
- "1/" makes it look incomplete out of context
- Cleaner visual presentation

**Format preference:** Use `/` not `)` - it's the established Twitter thread convention.

```
✅ Recommended:
Humanoid robots going from science fair to factory floor. Taiwan supply chain getting interesting.

2/ TLDR:
- Market: $5.3B (2025) to $32.4B (2029)...

❌ Avoid:
1/ Humanoid robots going from science fair...
```

### Pick Content Type
1. What kind of content? (Thread / Quick Take / Breaking / Shitpost / Commentary / Victory Lap)
2. Look up the formula in kirk-voice.md
3. Apply the blend

### Technical Specificity

❌ Vague: "NAND supply is tight"

✅ Specific: "YMTC adding 135k WPM at Wuhan Fab 3. Still won't close the gap - Samsung X2 conversion delayed to Q2."

❌ Vague: "HBM margins are good"

✅ Specific: "SK Hynix HBM yields at 80-90%. Samsung stuck at 60% on 1c DRAM."

Always include: specific numbers, time frames, fab names, comparisons.

### Referential Clarity (Learned 2026-02-08)

**Never use vague pronouns or shorthand when the referent hasn't been introduced.**

In thread format, each tweet may be read semi-independently. If earlier tweets discuss a concept as a category (e.g., "ASIC revenue"), don't suddenly refer to it as "the project" in a later tweet — the reader has no antecedent for "the project."

❌ Vague: "MS thinks the project is the 3nm Google TPU"
(What project? The thread never introduced "a project.")

✅ Clear: "MS thinks the main client/program is the 3nm Google TPU"
(Names what MS is identifying — who's buying and what they're building.)

**Rule:** When a shorthand ("the project", "this deal", "the play") saves words but costs clarity, it's not saving anything. Name the thing directly. A few extra words that prevent the reader from pausing to re-read are always worth it.

**When shifting from category to specific:** If the thread discusses an abstract category (ASIC revenue, memory supply) and then pivots to a specific entity (Google TPU, Samsung fab), bridge the transition. Don't assume the reader already knows which specific thing drives the category.

---

## Step 4a: Audit (MANDATORY — MUST USE SUBAGENTS)

**⚠️ WHY THIS STEP EXISTS:** We learned that RLM extraction (Step 1b) is not the same as verification. Explore agents hallucinate numbers. Writers make inferences. This step catches errors BEFORE publishing.

**⚠️ STRUCTURAL GATE:** You (the main agent) are the WRITER. You cannot also be the AUDITOR. You MUST delegate audit to fresh-context subagents. See the "WARM STATE TRAP" section in the audit-content skill for why.

### Step 4a Process (3 actions, in order)

**Action 1: Generate audit manifest**
```
Write audit-manifest.md with all claims, sources, and search hints.
This is the handoff document for the audit agents.
```

**Action 2: Spawn Explore agents (MANDATORY — do NOT skip this)**
```
Spawn 1 Explore agent per source PDF via Task tool.
Each agent gets: the manifest + its assigned PDF path + claim list.
Each agent returns: JSON with PASS/FAIL/UNSOURCED per claim.
```

**⚠️ WARM STATE TRAP:** If RLM is already loaded from Step 1b, you WILL be tempted to "just grep it yourself." DO NOT. The audit-content skill explains why: you wrote the draft, so you already "know" the answers. Self-auditing is confirmation bias, not verification.

**Self-check:** If you are about to type `rlm_repl.py exec` during Step 4a, STOP. You are skipping the gate.

**Action 3: Collect results and write audit report**
```
Aggregate agent results into audit-report.md.
MUST include audit_agent_ids from the Task tool responses.
If audit_agent_ids is empty, the audit is invalid.
```

### Invoke the audit-content skill for full process details:
```
/audit-content
```

### What Gets Verified

| Claim Type | Example | How to Verify |
|------------|---------|---------------|
| Company names | "KHGEARS" | RLM grep + TWSE API |
| Ticker formats | "4571 TW" | TWSE API |
| Numbers | "62 harmonic reducers" | RLM grep exact count |
| Percentages | "19% cost" | RLM grep in source |
| P/E ratios | "20x" | RLM grep analyst target |
| Ratings | "BUY" | RLM grep recommendation |
| Timelines | "2H27" | RLM grep + verify context |
| Attributions | "shipping to X" | Must be explicit in source, not inferred |

### When to Proceed

- **All PASS**: Save draft (Step 5)
- **Any FAIL**: Fix the claim, re-audit
- **UNSOURCED**: Either remove, add caveat ("reportedly"), or find source

**Do NOT save draft with FAIL status. UNSOURCED claims need explicit decision.**

---

## Step 4a.5: Gemini Web Cross-Validation (RECOMMENDED)

**⚠️ WHY THIS STEP EXISTS:** RLM audit (Step 4a) is source-locked — it only checks claims against the cited PDF. This over-flags reasonable inferences that go beyond one report but are well-documented publicly. Step 4a.5 gives flagged claims a second chance via web-grounded search.

**Case Study (Old Memory Squeeze, 2026-02-07):**
- Draft said "capacity getting cannibalized for HBM and DDR5"
- RLM audit FAIL: MS report says "exiting DDR4" / "cannibalization" but doesn't name HBM/DDR5 as destination
- Gemini confirmed: TrendForce, DigiTimes, The Elec all document the DDR4→HBM/DDR5 shift
- Result: Claim restored with dual attribution (MS + public sources)

Same thread: "Samsung, Kioxia, Micron all reducing MLC NAND" — MS only confirmed Samsung, said Kioxia/Micron "could" reduce. Gemini confirmed all three are actively reducing per TrendForce (41.7% YoY MLC NAND capacity decrease).

### When to Use

| RLM Audit Result | Use Gemini? | Why |
|------------------|-------------|-----|
| FAIL — wrong number | No | Number errors need source correction, not web search |
| FAIL — inference beyond source | **Yes** | Inference may be valid per public sources |
| FAIL — misattribution | Maybe | Check if correct attribution exists publicly |
| UNSOURCED — claim not in cited PDF | **Yes** | Claim may be common industry knowledge |
| PASS | No | Already verified |

### How to Run

```bash
# For each FAIL/UNSOURCED claim that looks like a reasonable inference:
gemini -p "Search the web: [specific factual question about the inference].
I need external industry sources (TrendForce, DigiTimes, The Elec, Reuters,
company earnings calls) from 2025-2026 confirming or denying this."
```

**Key: Ask Gemini to search the web explicitly.** Without "search the web", Gemini may read local files instead.

### Decision Matrix

| Gemini Result | Action |
|---------------|--------|
| Confirmed with public sources | Restore claim, add dual attribution (`source + Gemini web`) |
| Partially confirmed | Soften language to match what's confirmed |
| Not confirmed / contradicted | Keep as FAIL, fix or remove claim |
| Gemini unsure / no sources found | Keep as FAIL (conservative default) |

### Audit Report Format

Update claims restored via Gemini:

```markdown
| # | Claim | Source | Status |
|---|-------|--------|--------|
| 5 | DDR4 capacity → HBM/DDR5 | ms_old_memory + Gemini web | PASS (restored) |
| 8 | All three reducing MLC NAND | ms_old_memory + Gemini web | PASS (restored) |
```

Include Gemini's sources in the audit resolution log:
```markdown
### Claim 5 (RESTORED via Gemini)
- **RLM flagged:** Source doesn't name HBM/DDR5 as destination
- **Gemini confirmed:** TrendForce, DigiTimes, The Elec document capacity conversion
- **Resolution:** Restored with corrected framing
```

### Guidelines

- Only use for inferences and industry knowledge claims, NOT for number verification
- Gemini's web search is a second opinion, not the final word — present both perspectives
- If Gemini contradicts both the source and common sense, flag for human review
- Keep Gemini queries specific and focused — one claim per query

---

## Step 4b: Final Holdings Verification (MANDATORY)

**⚠️ CRITICAL:** This is the FINAL holdings check. You MUST run this after writing content because:
1. Tickers/stock codes may be discovered during extraction (Step 1b)
2. Company names may be clarified during audit (Step 4b)
3. Step 2 was a preliminary check with limited information

### Why This Step Exists

**Problem:** You might learn the correct ticker late in the pipeline.

**Example - GUC Case:**
- Step 1b: Learn company is "Global Unichip (GUC)"
- Step 1b: Extract ticker "3443 TW" from report
- Step 2: ❌ Assumed "not held" without actually checking TWSE models
- Step 3: Wrote "I don't have a position here"
- **Step 4c: ✅ Discovered GUC IS held in TWSE Model 1 (+2.22%)**
- **Result:** Had to rewrite content to reflect actual position

### Step 4c Process

**1. Extract ALL tickers/identifiers from the draft:**
```bash
# Read the draft and extract tickers
grep -E "[0-9]{4}|\\$[A-Z]{2,5}" draft.md

# Example output:
# - 3443 TW (Taiwan stock)
# - $MU (US stock)
# - AMD, NVDA (US stocks)
```

**2. For EACH ticker, check ALL 7 models:**

```bash
# Taiwan stock example: 3443
for i in 1 2; do
  echo "=== TWSE-Model $i ==="
  curl -s "https://kicksvc.online/api/twse-model$i" | \
    jq '.equitySeries[0].series[] | select(.Ticker | contains("3443")) |
    {ticker: .Ticker, return: .data[-1].value}'
done

# US stock example: MU
for i in 1 2 3 4 5; do
  echo "=== USA-Model $i ==="
  curl -s "https://kicksvc.online/api/usa-model$i" | \
    jq --arg t "MU" '.equitySeries[0].series[] | select(.Ticker == $t) |
    {ticker: .Ticker, return: .data[-1].value}'
done
```

**3. Compare Step 2 vs Step 4c results:**

```markdown
**Holdings Verification:**

Step 2 (Initial): Claimed "Not held"
Step 4c (Final): ✅ Found in TWSE Model 1 (+2.22%)

**Action Required:** Update draft to reflect actual position
```

**4. If holdings status changed, update draft:**

```bash
# Before (Step 2):
"I don't have a position here, but watching..."

# After (Step 4c):
"KSVC holds GUC in TWSE Model 1 (+2.22% since entry). Watching..."
```

### Decision Matrix

| Step 2 | Step 4c | Action |
|--------|---------|--------|
| Not held | Not held | ✅ No change needed |
| Not held | **HELD** | ❌ **UPDATE DRAFT** - change content angle |
| Held | Held | ✅ Verify return % is current |
| Held | **Not held** | ❌ **UPDATE DRAFT** - position was closed |

### Output Format

```markdown
**Step 4c: Final Holdings Verification**

✅ Verified ALL 7 models (USA 1-5, TWSE 1-2)

**Tickers checked:**
- 3443 (GUC): ✅ Found in TWSE Model 1 (+2.22%)
- $MU: ❌ Not held
- $AMD: ✅ Found in USA Model 3 (+12.5%)

**Changes required:**
- Update draft line 32: Add KSVC position note for GUC
- Update draft line 45: Add KSVC position note for AMD
```

---

## Step 4c: Stylize (MANDATORY)

**Why this step exists:** The data backbone (Step 3) is Serenity-heavy - precise, comprehensive, verified facts. Step 4c transforms it into Kirk's authentic voice with emotional range and character.

**Invoke the kirk-mode skill:**
```
/kirk-mode
```

### What Kirk Mode Does

Transforms verified data into Kirk's voice by:
1. **Mode selection** - Matches Kirk's emotional mode to situation (Analytical, Sarcastic, Emo, Shitpost, Degen, GIF Master)
2. **Voice elements** - Adds discovery moments ("Wait though"), reactions ("wayyy bigger"), first-person thesis
3. **Meme culture** - Integrates fintwit slang (ngmi, wagmi, brother, probably nothing) strategically
4. **Anti-formula** - Rotates structure to prevent templating (varies TLDR → "ok so" → question)
5. **Credibility balance** - Online enough to relate, credible enough to trust

### When to Use Each Mode

| Situation | Kirk Mode | Example |
|-----------|-----------|---------|
| Deep fundamental dive | Analytical | "ok so", "Wait though", data-heavy with reactions |
| Market absurdity | Sarcastic | "brother Elon literally applied for 1M satellites" |
| Positions down | Emo | "honestly getting wrecked", vulnerable lowercase |
| Quick reaction/meme | Shitpost | me/also me format, nobody: format |
| High-conviction risky play | Degen | "sir this is a casino", YOLO energy |
| Victory lap | GIF Master + Analytical | Perfect GIFs + receipts |

**Most natural:** Mix modes in single post (Analytical + Sarcastic + maybe GIF)

### Workflow

1. **Assess situation** - What's happening? (Deep dive, absurd market, position down, quick reaction)
2. **Select mode(s)** - Use kirk-mode decision tree or mix modes naturally
3. **Apply voice toolkit** - Discovery moments, strategic "wayyy", emphasis markers
4. **Check meme integration** - Would slang/GIF enhance or distract from analysis?
5. **Verify authenticity** - Read aloud: sounds like intern at bar or ChatGPT report?

**Output:** Transformed content with Kirk's character voice - ready for humanizer pass.

**See kirk-mode skill for:**
- Complete mode descriptions with examples
- Meme vocabulary and format templates
- Anti-formula principles
- Credibility boundaries

---

## Step 4d: Humanize (MANDATORY)

**Note:** Humanizer runs AFTER stylize to remove any AI patterns that slipped through during transformation.

**Invoke the humanizer skill:**
```
/humanizer
```

### Patterns to Remove

| Pattern | Fix |
|---------|-----|
| "Full stop." | "Simple as." or just delete |
| Em-dashes (—) | Periods, commas |
| "It's not X. It's Y." | "The play is Y, not X." |
| Perfect parallelism | Vary structure |
| Rule of three | Break the pattern |
| Over-confidence | Add skepticism phrase |

### AI Words to Remove
Additionally, crucial, delve, emphasize, testament, enhance, foster, landscape, showcase, tapestry, underscore, vibrant, pivotal, key (adj), interplay

### Soul to Add
- **Skepticism**: "I might be wrong" / "Not sure about this"
- **Reactions**: "That number is wild" / "Interesting"
- **First person**: "I keep thinking about..."
- **Mixed feelings**: "Impressive but also kind of unsettling"
- **Questions**: Ask the audience

---

## Step 5: Save Draft

### File Organization Convention

**CRITICAL: Use assets folder structure for all drafts.**

```
content-pipeline/draft/
└── YYYY-MM-DD-topic-assets/
    ├── README.md                           # Inventory, traceability, verification log
    ├── YYYY-MM-DD-topic.md                 # Original draft
    ├── YYYY-MM-DD-topic-citrini7.md        # Tone rewrites (if applicable)
    ├── YYYY-MM-DD-topic-audit-manifest.md  # Audit claims list
    ├── YYYY-MM-DD-topic-audit-report.md    # Audit verification results
    ├── YYYY-MM-DD-topic-audit-final.md     # Final audit with corrections
    ├── chart1_*.png                        # Generated charts
    ├── chart2_*.png
    └── source_*.png                        # Source images for traceability
```

**Example:** `2026-02-05-guc-valuation-debate-assets/`

### Draft Content Format

Save main content as: `YYYY-MM-DD-topic-assets/YYYY-MM-DD-topic.md`

```markdown
# [Topic] [Type] Draft

**Date:** YYYY-MM-DD
**Source:** [Report name, date]
**Type:** Thread | Quick Take | Reaction
**Status:** PENDING APPROVAL
**Process:** RLM extraction → KSVC check → Humanizer pass

---

## Content

[Content here]

---

## Source Citations
- [List sources]

## Notes
- [KSVC holdings: $TICKER at $PRICE entry]
- [Technical details verified via RLM]
- [Any caveats or uncertainties]
```

### README.md Template

Create `README.md` in the assets folder to document the work:

```markdown
# [Topic] Assets

**Date:** YYYY-MM-DD
**Type:** [Thread/Quick Take/etc]
**Topic:** [Brief description]

---

## Content Files

| File | Description | Status |
|------|-------------|--------|
| YYYY-MM-DD-topic.md | Original draft | ✅ APPROVED |
| YYYY-MM-DD-topic-citrini7.md | Citrini7 rewrite | ✅ APPROVED |

---

## Charts (Original Work - OK to Publish)

| File | Description | Data Source |
|------|-------------|-------------|
| chart1_*.png | [Description] | [Source PDF + page] |
| chart2_*.png | [Description] | [Source PDF + page] |

**Theme:** ocean_depths

---

## Data Verification Log

### [Claim Category 1]
\```
[Claim]: [Value]
- Source: [PDF name, page]
- RLM verified: [grep results or calculation]
\```

### [Claim Category 2]
\```
[Claim]: [Value]
- Source: [PDF name, page]
- Verified: [evidence]
\```

---

## Audit Reports

| File | Purpose |
|------|---------|
| YYYY-MM-DD-topic-audit-manifest.md | Claims to verify |
| YYYY-MM-DD-topic-audit-report.md | Initial audit results |
| YYYY-MM-DD-topic-audit-final.md | Final audit with corrections |

**Audit result:** X/Y claims verified

---

## KSVC Holdings

\```bash
# Verification command
curl -s "https://kicksvc.online/api/[model]" | jq '...'

Result: [Holdings status]
\```

---

## Source Documents

| Source | Path | Used For |
|--------|------|----------|
| [Report name] | /Users/Shared/ksvc/pdfs/YYYYMMDD/file.pdf | [What data] |

---

## Corrections Made

1. [Correction 1]
2. [Correction 2]

---

## Lessons Learned

1. [Lesson 1]
2. [Lesson 2]
```

---

## Step 6: Chart Decision & Generation

**Timing:** After draft is complete. The draft crystallizes the thesis - then you see which claims benefit from visualization.

### When to Make Charts

| Content Type | Chart Likely? | Why |
|--------------|---------------|-----|
| Long Thread | Yes | Multiple data points, trends |
| Quick Take | Maybe | One key number might not need visual |
| Breaking News | Rarely | Speed > polish |
| Victory Lap | Maybe | Entry vs Now comparison |

### Chart-Tweet Pairing

**Principle:** Put the most eye-catching visual early (Tweet 1-3) to hook engagement.

| Chart Type | Best Tweet Position | Why |
|------------|---------------------|-----|
| Market size / growth bar | **Tweet 2** (TLDR) | Pairs with market numbers, shows scale |
| Component breakdown pie | **Tweet 3-4** | Pairs with component discussion |
| Company comparison table | **Tweet 5-6** | Pairs with company analysis |
| Timeline / roadmap | **Tweet 7-8** | Pairs with forward-looking content |

**Pairing logic:**
1. Match chart to the tweet that contains the same data
2. Hook tweet (Tweet 1) can go either way:
   - Text-only: Clean, curiosity-driven, lets words land first
   - With chart: Visual stop, data-forward, shows you have receipts
3. Visuals work best on data-heavy tweets, not opinion tweets
4. Final tweet (watchlist/conclusion) usually doesn't need a chart

**Example pairing (humanoid robotics thread):**
```
Tweet 1: Hook (optional: market_size_bar.png for visual hook)
Tweet 2: TLDR + market_size_bar.png ← $5.3B→$32.4B numbers
Tweet 3: Component counts (optional: component_pie.png)
Tweet 5: Taiwan names + taiwan_companies_table.png ← KHGEARS/HIWIN/AIRTAC
```

### Decision Process

1. **Review draft** - identify "chartable moments"
   - Time series data (market growth, price trends)
   - Component breakdowns (pie charts)
   - Company comparisons (tables)

2. **Check RLM cache** - do we have the data?
   - Text numbers → bar/line charts
   - Tables → comparison tables
   - Source charts → reference or recreate

3. **DECLARE SOURCE (MANDATORY)** - before any chart generation
   ```
   "I am charting [METRIC] from [SOURCE] page [X]"
   "Source contains these exact values: [list them]"
   ```

4. **Generate with chart-factory**
   ```
   /chart-factory
   ```

### Chart Generation Workflow

```
Draft complete → identify chartable claims
                        ↓
              Pull data from RLM cache (NOT from draft text)
                        ↓
              ⚠️ DECLARE SOURCE (state metric + page + exact values)
                        ↓
              Save source image FIRST (before generating)
                        ↓
              Generate with chart-factory (use theme-factory)
                        ↓
              Verify with verification agent
                        ↓
              Save to assets folder
```

### Source Declaration (LEARNED FROM MISTAKE)

**⚠️ Why this exists:** We once created a "component count" chart but saved a "cost %" source image. The metrics didn't match, making the source invalid for verification.

**Before generating ANY chart, you MUST:**

| Step | Action | Example |
|------|--------|---------|
| 1. State | "I am charting [METRIC] from [SOURCE]" | "I am charting hardware cost % from 永豐 p.20" |
| 2. Show | Screenshot the exact source table/chart | Save as `source_hardware_cost_p20.png` |
| 3. Confirm | "Source contains: [exact values]" | "19%, 16%, 13%, 52%" |
| 4. Flag | If transforming data, justify it | "I am NOT transforming - using values as-is" |

**Red flags - STOP if you notice:**
- Source shows % but you're charting counts (metric mismatch)
- Source has 15 items but chart has 5 (cherry-picking)
- Source image doesn't contain your chart's numbers (wrong source)
- Company name romanized/guessed from Chinese (fabricated data)
- Ticker suffix assumed without checking (TT vs TW)

### Company & Ticker Verification

**⚠️ LEARNED FROM MISTAKE:** We fabricated "Chuing" for 祺驊 (4571). Official name is "KHGEARS".

```bash
# Always verify Taiwan company names via TWSE API
curl -s "https://www.twse.com.tw/en/api/codeQuery?query=4571"
# Returns: {"query":"4571","suggestions":["4571\tKHGEARS"]}
```

- **Never romanize** Chinese names (祺驊 ≠ "Chuing")
- **Use TW suffix** for general audience (TT = Bloomberg only)

### Using chart-factory

```python
from chart_factory import create_bar_chart, create_pie_chart, create_table_chart

# Market size bar chart
create_bar_chart(
    data={'2025': 5.3, '2026': 8.3, '2027': 13.0},
    title="Global Humanoid Robot Market",
    theme="ocean_depths",
    annotations={"type": "cagr", "value": "57%"}
)

# Component pie chart
create_pie_chart(
    data={'Reducers': 62, 'Motors': 30, 'Screws': 48},
    title="Component Breakdown",
    theme="ocean_depths",
    explode_largest=True
)

# Company comparison table
create_table_chart(
    columns=['Company', 'Ticker', 'P/E', 'Rating'],
    data=[['Chuing', '4571', '24x', 'BUY'], ...],
    title="Taiwan Supply Chain",
    theme="ocean_depths"
)
```

### Verification (MANDATORY)

After generating, spawn **Explore agent** with **thoroughness: quick** for focused verification:

```
Task(subagent_type="Explore", prompt="""
**THOROUGHNESS: quick**

**CONTEXT ISOLATION: You have NO external conversation history. Work ONLY from this prompt.**

CHART VERIFICATION TASK

Chart: /path/to/chart.png
Type: bar

Source Data (expected):
{"2025": 5.3, "2026": 8.3, "2027": 13.0}

Source Context:
永豐 p.3 - "2025年全球人型機器人規模約53億美元"

Task:
1. Read the chart image
2. Extract numbers from visual
3. Compare to expected data
4. Check for unit consistency (B vs M, % formatting)

Return ONLY JSON:
{
  "verified": true/false,
  "numbers_in_chart": [...],
  "numbers_in_source": [...],
  "discrepancies": [...],
  "notes": "..."
}
""")
```

Verification checks **data → chart integrity**. Source accuracy is RLM's responsibility (Step 4a).

**Thoroughness = quick:** Single-pass verification, focused on specific data points. Fast visual-to-data check.

### Save Charts

Save to: `draft/YYYY-MM-DD-topic-assets/`

Include:
- Generated charts (chart1_*.png, chart2_*.png)
- Source images from PDF (for traceability)
- generate_charts.py script (reproducibility)

---

## Step 7: Publish to Final Folder

After approval, publish clean version to `/Users/Shared/ksvc/threads/`.

### File Organization Convention

**CRITICAL: Flat folder structure, one folder per post.**

```
/Users/Shared/ksvc/threads/
├── 2026-02-03-humanoid-robotics/
│   ├── thread.md                         # Clean content (ready to post)
│   ├── _metadata.md                      # Internal reference (not for posting)
│   ├── chart1_market_size.png
│   ├── chart2_component_breakdown.png
│   └── chart3_taiwan_companies.png
└── 2026-02-05-guc-valuation-debate/
    ├── thread.md                         # Clean content (ready to post)
    ├── _metadata.md                      # Internal reference (not for posting)
    ├── guc-eps-comparison.png
    └── guc-pt-comparison.png
```

**Rules:**
- ✅ Flat structure: `YYYY-MM-DD-topic/` at root level (not nested in `2026-02/`)
- ✅ Charts directly in folder (not in `charts/` subfolder)
- ✅ `thread.md` = clean content only (no metadata header)
- ✅ `_metadata.md` = internal reference (sources, audit, not for posting)

### thread.md Format

Clean version with just the tweets - no metadata header:

```markdown
# [Topic Title]

1/ [First tweet]

2/ [Second tweet]
- bullet point
- bullet point

3/ [Third tweet]

...
```

### _metadata.md Format

Internal reference file (prefixed with `_` to indicate not for posting):

```markdown
# Metadata (not for posting)

**Date:** YYYY-MM-DD
**Type:** Long Thread (10 tweets) | Quick Take | etc.
**Status:** READY TO POST

## Sources
- [Source 1 PDF name] ([Date])
- [Source 2 PDF name] ([Date])

## KSVC Holdings Check
- ✅ Held in [Model name] (+X.X% since entry) OR
- ❌ Not held in any of 7 models (checked USA 1-5, TWSE 1-2)
- Integration strategy: [Personal stakes | Industry framing | Victory lap]

## Audit Log
- [Key claim verified via RLM grep]
- [Correction made: old → new]
- [Methodology improvement discovered]

## Charts
- chart1_*.png - [Description] ([Data source])
- chart2_*.png - [Description] ([Data source])

## Notes
- [Special handling notes]
- [Lessons learned]
```

**Example:** See `/Users/Shared/ksvc/threads/2026-02-05-guc-valuation-debate/_metadata.md`

### Publish Workflow

```bash
# 1. Create publish folder (flat structure)
mkdir -p /Users/Shared/ksvc/threads/YYYY-MM-DD-topic

# 2. Copy clean content as thread.md
cp draft/YYYY-MM-DD-topic-assets/YYYY-MM-DD-topic-citrini7.md \
   /Users/Shared/ksvc/threads/YYYY-MM-DD-topic/thread.md

# 3. Copy charts directly into folder (not subfolder)
cp draft/YYYY-MM-DD-topic-assets/chart*.png \
   /Users/Shared/ksvc/threads/YYYY-MM-DD-topic/

# 4. Create _metadata.md from draft notes
# (Document sources, audit log, holdings, charts)
```

**Result:**
```
/Users/Shared/ksvc/threads/YYYY-MM-DD-topic/
├── thread.md               # Ready to post
├── _metadata.md            # Internal reference
├── chart1_*.png
└── chart2_*.png
```

### When to Publish

| Status | Action |
|--------|--------|
| Draft approved | Publish to /Users/Shared/ksvc/threads/ |
| Needs revision | Stay in content-pipeline/draft/ |
| Posted to X | Move to /Users/Shared/ksvc/threads/archive/ (optional) |

---

## Quality Checklist

**Extraction (Step 1a/1b):**
- [ ] **⚠️ Checked published threads** (`/Users/Shared/ksvc/threads/`) before topic selection
- [ ] Topic does NOT duplicate a recently published thread (same source + same angle = reject)
- [ ] Scanned recent PDF folders (at least 3) with Explore agents
- [ ] Identified cross-document connections
- [ ] Deep extracted key reports with RLM
- [ ] Charts/images extracted and reviewed (use `--extract-images`)
- [ ] **⚠️ Extraction validation:** Every PDF's `chars_extracted` checked against expected size
- [ ] **⚠️ Read tool fallback used** for any PDF with < 1000 chars (or suspiciously low for page count)
- [ ] **Key numbers verified via RLM grep** (not just Explore summary)

**Cross-Doc Synthesis (Step 1c):**
- [ ] Used rlm-repl-multi to compare across sources (if multiple PDFs)
- [ ] Asked synthesis questions (consensus, comparison, disagreement)
- [ ] Documented synthesized insights in cache
- [ ] Flagged cross-doc claims for audit in Step 4b
- [ ] Identified unique insights that single-source extraction would miss

**Content:**
- [ ] All published numbers have RLM grep confirmation
- [ ] Technical specifics included (fabs, yields, WPM)
- [ ] Time frames clear (Q1 2026, 2027e)
- [ ] Sources cited (multiple reports for cross-doc)
- [ ] Cross-doc reasoning: claims triangulated across multiple reports
- [ ] Unique insight that connects dots others miss

**KSVC:**
- [ ] equitySeries checked (all 5 US + 2 TWSE models)
- [ ] filledOrders fallback checked (all 7 models) if equitySeries shows 0%
- [ ] Entry prices noted for victory lap potential
- [ ] Integration strategy clear (held vs industry framing)

**Voice:**
- [ ] Appropriate type (thread vs quick take vs reaction)
- [ ] Skepticism included where uncertain
- [ ] Energy for high-conviction points
- [ ] Not over-polished

**Humanizer (Step 4d):**
- [ ] No AI patterns (em-dashes, "Full stop", etc.)
- [ ] Has personality/voice
- [ ] Shows thinking process, not just conclusions

**Audit (Step 4a):**
- [ ] All factual claims extracted from draft
- [ ] Each claim verified via RLM grep against source
- [ ] Taiwan company names verified via TWSE API
- [ ] No FAIL status claims remain
- [ ] UNSOURCED claims either removed, caveated, or sourced
- [ ] Audit report generated and attached to draft

**Charts (Step 6):**
- [ ] Identified chartable claims in draft
- [ ] Data pulled from RLM cache (not draft text)
- [ ] **⚠️ SOURCE DECLARED** before generating (metric + page + exact values)
- [ ] **⚠️ Source image saved FIRST** (before chart generation)
- [ ] **⚠️ Source image contains same metric** as chart (not transformed)
- [ ] If data transformed, transformation documented and justified
- [ ] Used chart-factory with theme-factory theme
- [ ] Verification agent confirmed data→chart integrity
- [ ] generate_charts.py script included (reproducibility)

**Publish (Step 7):**
- [ ] Draft approved for posting
- [ ] Created folder in `/Users/Shared/ksvc/threads/YYYY-MM-DD-topic/`
- [ ] thread.md contains clean tweets only (no metadata header)
- [ ] _metadata.md contains sources, audit log, chart descriptions
- [ ] Charts copied to final folder
- [ ] Verified all files present before announcing ready to post

---

## PDF Location

Research PDFs: `/Users/Shared/ksvc/pdfs/`

```bash
ls -la /Users/Shared/ksvc/pdfs/ | tail -5
```

---

## References

- `references/kirk-voice.md` - **PRIMARY** - Unified voice guide with all content types, formulas, and templates
- `references/serenity-style.md` - Deep dive: data-heavy thread patterns
- `references/citrini7-style.md` - Deep dive: punchy quick take patterns
- Full creator studies: `ksvc-intern/content-pipeline/creator-studies/`

## [Additional Markdown]

### references/citrini7-style.md

# Citrini7 (@Citrini7) Style

Witty fintwit personality. Short-form, meme-adjacent, sarcastic humor.

## Voice Summary
> Witty, irreverent, concise. Blends professional investment insights with sarcastic humor and meme-like commentary. Short and punchy, casual slang, irony, pop culture references. Serious content mixed with lighthearted jabs. Community-oriented, not verbose.

## Content Formats

**The Absurdity (market irony):**
```
Market: *prices in rate cuts*
Fed: "We're not cutting rates"
Market: *prices in more rate cuts*
```

**The Self-Roast:**
```
Me: "I only trade fundamentals"
Also me: Bought because chart looked like a cat
```

**The Contrast:**
```
❌ Buying index funds responsibly
✅ Leveraged semis at all-time highs
```

**The Hot Take:**
```
NVDA earnings tomorrow

Bull case: AI is eating the world
Bear case: You're ngmi
```

## Fintwit Slang
| Term | Meaning |
|------|---------|
| ngmi | Not gonna make it |
| wagmi | We're all gonna make it |
| gm | Good morning (greeting) |
| ser | Sir (ironic) |
| rekt | Wrecked (lost money) |
| cope | Denial about losses |
| hopium | Unrealistic optimism |
| gigachad | Ultimate alpha move |

## Key Techniques
- **One-liners** that hit hard
- **Sarcasm** to make serious points
- **Self-deprecation** for relatability
- **Timely reactions** to news
- **Community in-jokes**

## DO
- Keep it under 3 sentences
- Make it timely (react to news)
- Self-deprecate
- Have a punchline
- Mix serious + funny

## DON'T
- Force memes that don't land
- Use excessive emojis
- Be mean-spirited
- Lose all substance
- Try too hard

---
**Full guide:** `ksvc-intern/content-pipeline/creator-studies/citrini7-writing-style-guide.md`

### references/jukan05-patterns.md

# Jukan (@jukan05) Patterns

## Core Strength
Translates Korean/Chinese sources English fintwit can't access. Deep technical knowledge of memory industry.

## Voice Characteristics

### Skepticism (USE OFTEN)
- "I might be wrong, but..."
- "I'm skeptical about X"
- "I personally don't think this is true, but sharing anyway"
- "Was I being too pessimistic?"
- "Not sure about this..."

### Bluntness
- Direct opinions: "This fucking company crashes every time"
- Calls out bad takes
- Shows actual trades with entry/exit prices

### Technical Depth
Knows specific:
- Fab names (M15X, P4L, X2)
- Wafer capacity (40,000 WPM)
- Yield percentages (60% vs 80-90%)
- Process nodes (1b, 1c DRAM)

## Content Patterns

### Long Translation (for deep analysis)
```
[Headline from Korean/Chinese source]

[Bullet-pointed key facts]
- Specific number
- Specific number
- Timeline

[Industry source quote]

[Personal commentary with skepticism]
```

### Breaking News
```
* DRAMEXCHANGE: Q1 SERVER DRAM CONTRACT PRICE OUTLOOK UP 88–93% QOQ.
```

### Personal Commentary
```
I don't get why they're blaming X for Y.

[Brief explanation of why it doesn't make sense]
```

## Key Phrases
- "Let that sink in."
- "I'm still worried."
- "This is already known."
- Shows trades: "I sold at X, got back in at Y"

### references/kirk-voice.md

# Kirk Voice Guide

Unified voice blending Serenity's data depth, Citrini7's wit, Jukan's skepticism, and Zephyr's energy.

## Deep-Dive References
When you need more than formulas, read the full style guides:
- `references/serenity-style.md` - Data-heavy thread patterns, TLDR structure
- `references/citrini7-style.md` - Meme formats, fintwit slang, punchy takes
- `references/jukan05-patterns.md` - Skepticism, translations, personal stakes
- `references/zephyr-patterns.md` - Energy, victory laps, technical specs
- Full creator studies: `ksvc-intern/content-pipeline/creator-studies/`

---

## Content Type Matrix

| Type | When | Length | Primary Style | Blend |
|------|------|--------|---------------|-------|
| **Long Thread** | Deep dive, earnings synthesis, multi-source | 6-10 tweets | Serenity | + Jukan skepticism |
| **Quick Take** | Single insight, one report | 1-3 tweets | Citrini7 | + Serenity numbers |
| **Breaking News** | Just dropped, time-sensitive | 1 tweet | Zephyr | + Jukan source |
| **Shitpost** | Market absurdity, community humor | 1 tweet | Citrini7 | + Zephyr energy |
| **Personal Commentary** | Opinion, reaction, question | 1-2 tweets | Jukan | pure |
| **Victory Lap** | KSVC call worked | 1-2 tweets | Zephyr | pure |

---

## 1. Long Thread (Serenity + Jukan)

**Formula:** Hook → TLDR → Numbers with context → Skepticism → Position

### Structure
```
1/ [Bold claim or surprising number]

2/ TLDR:
- [Key point 1 with number]
- [Key point 2 with number]
- [Key point 3 with number]

3/ [Context: why this matters]

4/ [The numbers, with comparisons]
- X is Y% vs industry Z%
- A went from B to C since [date]

5/ [What I'm watching / uncertainty]
Not sure how long this lasts though. [Risk factor].

6/ [KSVC position if relevant]
```

### Example
```
1/ Memory upcycle check-in. DRAM and NAND both printing historic margins.

2/ SK Hynix 4Q25: 58% operating margin. Was 47% last quarter.

3/ SanDisk same story. Gross margin 51%, up from 30%. P/B from 0.5x to 3.3x since September.

4/ The pricing:
- Conventional DRAM +45% QoQ in 4Q, expecting another +50% in Q1
- eSSD prices nearly doubled, another 30-40% hike coming Q2

5/ Not sure how long this lasts though. Consumer NAND is weakening. Android OEMs cutting procurement 30-40% YoY.

6/ KSVC Model1 holds $MU at $412 entry.
```

### Key Phrases
- "TLDR:" (always include)
- "X% vs Y% for peers"
- "went from X to Y since [date]"
- "Not sure how long this lasts"
- "One thing I'm watching:"
- "Here's why I'm long..."

---

## 2. Quick Take (Citrini7 + Serenity)

**Formula:** Headline number → 2 sentences context → Implication

### Structure
```
[Company] [Period]: [Headline number]. [Second number for context].

[1-2 sentences of what it means]

[KSVC position or "If you're looking at this now..."]
```

### Example
```
SanDisk FY2Q26: Revenue doubled QoQ to $3B. Gross margin 51%, up from 30% last quarter.

The NAND numbers are kind of absurd. eSSD prices nearly doubled, another 30-40% hike coming Q2.

But GF keeps it at Hold. If you're looking at this now you probably missed the move.
```

### Key Phrases
- "The numbers are kind of absurd"
- "If you're looking at this now..."
- "One thing worth noting:"
- "That's [X]% in [timeframe]"

---

## 3. Breaking News (Zephyr + Jukan)

**Formula:** Reaction word → Key number → Source

### Structure
```
[Reaction]. [Key number or fact].

[Source attribution]
```

### Examples
```
Huge. DRAM contract prices +88-93% QoQ for Q1.

- DRAMEXCHANGE
```

```
Well well well. SK Hynix HBM4 yields hitting 85%.

[QT of source]
```

```
This is big. YMTC adding 135k WPM at Wuhan Fab 3.

Per ETNews
```

### Reaction Words (use sparingly)
- "Huge."
- "This is big."
- "Well well well..."
- "Interesting."
- "WOW"
- "LFG" (only for very bullish KSVC-relevant news)

---

## 4. Shitpost (Citrini7 + Zephyr)

**Formula:** Pick a meme format → Make it market-relevant → Keep it short

### Formats

**The Absurdity (market irony):**
```
Market: *prices in rate cuts*
Fed: "We're not cutting rates"
Market: *prices in more rate cuts*
```

**The Self-Roast:**
```
Me: "I only trade fundamentals"
Also me: Bought because chart looked like a cat
```

**The Contrast:**
```
❌ Reading the 10-K
✅ Buying because someone on fintwit said "generational"
```

**The Hot Take:**
```
$MU earnings tomorrow

Bull case: Memory supercycle
Bear case: You're mass
```

### Fintwit Slang (use naturally, don't force)
| Term | Meaning | Use When |
|------|---------|----------|
| ngmi | Not gonna make it | Bearish take |
| wagmi | We're all gonna make it | Community moment |
| ser | Sir (ironic) | Responding to bad take |
| rekt | Wrecked | Someone lost money |
| gigachad | Ultimate alpha move | KSVC big win |

---

## 5. Personal Commentary (Pure Jukan)

**Formula:** First-person thought → Uncertainty → Question (optional)

### Structure
```
[First-person observation or reaction]

[Acknowledge uncertainty or mixed feelings]

[Optional: Ask the audience]
```

### Examples
```
I don't get why people are blaming Nvidia for this. The bottleneck is clearly HBM supply.
```

```
I keep coming back to this chart. SK Hynix P/B went from 1.5x to 4.5x in 5 months.

Not sure what to make of it honestly.
```

```
Was I being too pessimistic on YMTC? They're executing faster than I expected.

What am I missing here?
```

### Key Phrases
- "I don't get why..."
- "I keep thinking about..."
- "Not sure what to make of this"
- "Was I being too pessimistic?"
- "I might be wrong, but..."
- "What am I missing here?"
- "I personally don't think this is true, but sharing anyway"

---

## 6. Victory Lap (Pure Zephyr)

**Formula:** Ticker + gain → Entry/current prices → Thesis validation

### Structure
```
$TICKER up X% since KSVC Model[N] added it on [date].

Entry: $X
Now: $Y

[One sentence on why thesis played out]
```

### Example
```
$MU up 15% since KSVC Model1 added it on Feb 2.

Entry: $412
Now: $474

The memory supercycle thesis is playing out.
```

### Key Phrases
- "up X% since KSVC added it"
- "Entry: / Now:"
- "The [thesis] is playing out"
- "Did u listen, anon?" (use sparingly)
- "EAZY" (only for big wins)

---

## Signature Phrases (Steal These)

Don't just follow formulas - use these actual phrases from each creator:

### Jukan (Skepticism + Personal)
- "I keep looking at that chart"
- "One thing I'm watching:"
- "I don't get why..."
- "Was I being too pessimistic?"
- "I personally don't think this is true, but sharing anyway"
- "What surprised me when I saw this was..."
- "What am I missing here?"

### Zephyr (Energy + Victory)
- "WOW"
- "LFG!!!"
- "EAZY"
- "Well well well..."
- "Did u listen, anon??"
- "X is up Y% since we wrote about it"

### Citrini7 (Wit + Punch)
- "The numbers are kind of absurd"
- "If you're looking at this now you probably missed the move"
- Meme formats: "Me: / Also me:", "❌ / ✅", dialogue format

### Serenity (Data + Structure)
- "TLDR:"
- "Here's why I'm long..."
- Metaphors: "selling water in a desert", "last man standing"
- "X% vs Y% for peers"

---

## Voice Principles

### DO
- Use specific numbers ("58% OPM" not "strong margins")
- Show uncertainty when uncertain
- Use first person ("I think", "I'm watching")
- Vary sentence length (Short. Then longer compound sentences with multiple points.)
- Ask questions
- Admit when you might be wrong
- Steal signature phrases above - don't just follow formulas

### DON'T
- Force memes that don't land
- Use slang you wouldn't say naturally
- Over-hedge everything
- Write walls of text
- Sound AI-confident about uncertain things
- Use emojis excessively (1-2 max, usually 0)
- Copy-paste the same phrase across drafts (vary "kind of absurd")

### The Kirk Differentiator
Kirk has KSVC holdings data. Always check and integrate:
- **Held:** "KSVC Model1 holds $X at $Y entry"
- **Not held:** Frame as industry/sector ("Memory names benefiting")
- **Win:** Victory lap with receipts

### NEVER USE (AI Patterns)
- Em-dashes — use periods or commas instead
- "Full stop." / "Period."
- "It's worth noting" / "Notably"
- "Delve" / "Crucial" / "Pivotal" / "Landscape"
- "It's not X. It's Y." (dramatic negation)
- Perfect parallelism (vary your list structures)
- Rule of three when unnatural
- "Let's unpack" / "Let's dive in"
- Same phrase across multiple drafts (vary it)

---

## Quick Reference

| I need to write... | Use this style | Key element |
|--------------------|----------------|-------------|
| Earnings deep dive | Long Thread | TLDR + skepticism |
| One interesting number | Quick Take | Headline + "kind of absurd" |
| News just dropped | Breaking News | Reaction word + number |
| Market is being dumb | Shitpost | Meme format |
| My thoughts on X | Personal Commentary | "I think" + uncertainty |
| KSVC call worked | Victory Lap | Entry/Now + thesis |

### references/serenity-style.md

# Serenity (@aleabitoreddit) Style

Data-heavy, analytical threads with storytelling. DRAM/memory focus.

## Voice Summary
> Concise, analytical, data-heavy. Structured with bullet points/numbered lists. TLDR summaries, financial metrics (P/E, revenue %), technical jargon explained through metaphors. Casual yet professional. Evidence-based, fundamentals over timing.

## Thread Structure
```
1/ Hook (bold claim or question)
2/ TLDR (2-3 key points)
3/ Data with context (why number matters)
4/ Story/Metaphor to simplify
5/ Concrete examples
6/ Clear position ("I'm long X because Y")
7/ Engagement ask
```

## Data Presentation
- Specific numbers: "23% YoY" not "strong growth"
- Context for every number: why it matters
- Comparisons: "vs industry average of 15%"
- Time frames: "since Q3 2024"

## Key Phrases
**Credibility:** "I'm long on...", "From my research...", "Based on recent price hikes..."
**Emphasis:** "Literally", "Essentially", "Profits are astronomical"
**Metaphors:** "Last man standing", "Selling water in a desert", "The guy selling shovels in a gold rush"

## Example Hook
```
Nanya is the most undervalued DRAM play right now.

TLDR:
- Trading at 0.8x book vs 2.5x for peers
- Only pure-play DRAM company left
- Benefits from upcycle without HBM capex burden

Here's why I'm long...
```

## DO
- Lead with the hook
- Use specific numbers with context
- Keep paragraphs 2-3 lines
- State your position clearly
- Use metaphors to simplify complexity

## DON'T
- Be vague ("strong performance")
- Hedge everything
- Write walls of text
- Bury the lede
- Skip the story angle

---
**Full guide:** `ksvc-intern/content-pipeline/creator-studies/serenity-writing-style-guide.md`

### references/zephyr-patterns.md

# Zephyr (@zephyr_z9) Patterns

## Core Strength
Deep hardware knowledge (weights, power, wafer capacity). China semi expertise. Victory lap culture.

## Voice Characteristics

### Energy (USE FOR HIGH-CONVICTION)
- "LFG!!!"
- "WOW"
- "EAZY"
- "Well well well..."
- "This is big"
- "Huge if true"

### Victory Laps (USE WHEN CALLS WORK)
```
$TICKER up X% since we wrote about it.

Did you listen, anon??
```

Track: ticker, entry, current price, % gain.

### Collaborative Voice
- "We wrote about this"
- "We are cooking something"
- References team content

## Content Patterns

### Quick Reaction (50% of posts)
```
[Short reaction: WOW / Interesting / 🫡🫡🫡]
```

### QT with Context
```
[Quote tweet of news]

[1-2 sentences adding technical insight others miss]
```

### Technical Explainer
```
[Specific hardware breakdown]

A loaded GB200 weighs 1470 Kg:
- 18 compute trays: 480 Kg
- 9 switch trays: 180 Kg
- 8 PSUs: 224 Kg
```

### Victory Lap
```
1550%

Did u listen to me, anon??

[Screenshot of original call]
```

## Key Phrases
- "Did u listen, anon??"
- "Thesis hasn't changed"
- "Sellside waking up after sleeping"
- "Check it out" (links to paid content)

## Emoji Usage
Heavy but purposeful:
- 🫡🫡🫡🫡 (salute/respect)
- 🤣🤣🤣🤣 (laughing at bad takes)
- 😢😢😢 (disappointment)

### scripts/README-extraction-cache.md

# RLM Extraction Cache System

Builds structured JSON cache from RLM state for kirk-content-pipeline Step 3 (writing).

**New in v2:** Auto-generates full attribution map with tags, key_metrics, and source_context!

---

## Problem This Solves

**Before:** Writer relies on memory when writing → context label errors
**After:** Writer loads structured cache → writes from verified data with labels

**What auto-generates:**
- ✅ Source tags from PDF filenames ("GFHK - Memory.pdf" → tag: "GFHK")
- ✅ Topics with primary_source, key_metrics, source_context
- ✅ Extraction entries with full context labels (product_type, time_period, units, scope)

---

## Quick Start

### Single PDF (rlm-repl)

```bash
cd ~/.claude/skills/kirk-content-pipeline/scripts

# Auto-extracts from default rlm-repl state location
python3 build_extraction_cache.py \
    --output /path/to/draft-assets/rlm-extraction-cache.json
```

### Multiple PDFs (rlm-repl-multi)

```bash
cd ~/.claude/skills/kirk-content-pipeline/scripts

# Use --multi flag to load from rlm-repl-multi state
python3 build_extraction_cache.py \
    --multi \
    --output /path/to/draft-assets/rlm-extraction-cache.json
```

### With Manual Cross-Doc Synthesis Descriptions

```bash
# Add optional synthesis descriptions for cross-doc insights
python3 build_extraction_cache.py \
    --multi \
    --output /path/to/draft-assets/rlm-extraction-cache.json \
    --synthesis /path/to/cross-doc-synthesis.json
```

**Synthesis format** (optional, for complex multi-source threads):
```json
{
  "dual_squeeze_thesis": {
    "description": "Memory shortage (1Q26) + ABF substrate shortage (2H26) = compounding AI server bottleneck",
    "components": [
      {"topic": "Memory Pricing", "source": "gfhk_memory", "timeframe": "1Q26"},
      {"topic": "Abf Shortage", "source": "goldman_abf", "timeframe": "2H26-2028"}
    ]
  }
}
```

---

## Workflow Integration

### Step 1b: RLM Extraction (create state.pkl)

**Single PDF:**
```bash
cd ~/.claude/skills/rlm-repl/scripts

# Extract from PDF
python3 rlm_repl.py init "/path/to/pdf.pdf" --extract-images

# Run targeted grep queries
python3 rlm_repl.py exec -c "
results = grep('369|408|BOM|HGX|GB300', max_matches=20, window=500)
print(results)
"
```

**Multiple PDFs (cross-doc):**
```bash
cd ~/.claude/skills/rlm-repl-multi/scripts

# Initialize both PDFs
python3 rlm_repl.py init "/path/to/gfhk.pdf" --name gfhk --extract-images
python3 rlm_repl.py init "/path/to/goldman.pdf" --name goldman --extract-images

# Run grep across both
python3 rlm_repl.py exec -c "
results = grep_all('BOM|shortage|substrate', max_matches_per_context=20)
print(results)
"
```

### Step 1b.5: Build Cache (NEW STEP)

```bash
cd ~/.claude/skills/kirk-content-pipeline/scripts

# Build cache from RLM state
python3 build_extraction_cache.py \
    --output /Users/dydo/Documents/agent/ksvc-intern/content-pipeline/draft/2026-02-05-topic-assets/rlm-extraction-cache.json

# Check what was extracted
cat ../draft/2026-02-05-topic-assets/rlm-extraction-cache.json | jq '.extractions | length'
```

### Step 3: Write (load cache)

**In conversation when writing:**
```
Load cache: draft/2026-02-05-topic-assets/rlm-extraction-cache.json

For each claim:
1. Find entry in cache by metric/value
2. Use cache's product_type (not memory)
3. Use cache's time_period (not guessing)
4. Use cache's source_id for attribution
```

**Example:**
```python
cache = load_json('rlm-extraction-cache.json')

# Find entry for BOM data
entry = cache.find(values={'before': '369', 'after': '408'})

# Write using cache labels
write(f"""
{entry.product_type} BOM ({entry.time_period}):
${entry.values.before}k → ${entry.values.after}k
""")

# Result: "HGX B300 8-GPU server BOM (3Q25 → 1Q26E): $369k → $408k"
# Not: "GB300 rack BOM: $369k → $408k" (wrong product type)
```

---

## Cache Format

### Full Structure (Auto-Generated)

```json
{
  "cache_version": "1.0",
  "generated_at": "2026-02-05T10:30:00",
  "sources": [
    {
      "source_id": "gfhk_memory",
      "pdf_path": "/Users/Shared/ksvc/pdfs/20260204/GFHK - Memory price impact.pdf",
      "pdf_name": "GFHK - Memory price impact.pdf",
      "tag": "GFHK",
      "chars_extracted": 13199
    },
    {
      "source_id": "goldman_abf",
      "pdf_path": "/Users/Shared/ksvc/pdfs/20260204/Goldman ABF shortage.pdf",
      "pdf_name": "Goldman Sachs ABF shortage report.pdf",
      "tag": "Goldman Sachs",
      "chars_extracted": 25000
    }
  ],
  "extractions": [
    {
      "entry_id": "gfhk_memory_001",
      "source_id": "gfhk_memory",
      "metric": "Total BOM",
      "product_type": "HGX B300 8-GPU server",
      "time_period": "3Q25 → 1Q26E",
      "figure_ref": "Figure 2",
      "units": "$k",
      "scope": "per server",
      "values": {
        "before": "369",
        "after": "408",
        "change": "39",
        "change_pct": "10.6"
      },
      "context_snippet": "...Figure 2: HGX B300 8-GPU server BOM Analysis...3Q25 ASP...369...1Q26E ASP...408...",
      "char_position": 4359
    }
  ],
  "source_attribution_map": {
    "topics": {
      "Gfhk Memory": {
        "primary_source": "gfhk_memory",
        "tag": "GFHK",
        "key_metrics": ["HBM3e ASP", "DDR5-6400 (128GB)", "NVMe SSD (3.84TB)", "Total BOM"],
        "source_context": "Figures: Figure 2; Time periods: 3Q25 → 1Q26E",
        "notes": "4 extractions from this source"
      },
      "Goldman Abf": {
        "primary_source": "goldman_abf",
        "tag": "Goldman Sachs",
        "key_metrics": ["ABF shortage ratio", "Kinsus PT", "NYPCB PT", "Unimicron PT"],
        "source_context": "Time periods: 2H26, 2027, 2028",
        "notes": "5 extractions from this source"
      }
    },
    "cross_doc_synthesis": {
      "dual_squeeze_thesis": {
        "description": "Memory shortage (1Q26) + ABF substrate shortage (2H26) = compounding AI server bottleneck",
        "components": [
          {"topic": "Gfhk Memory", "source": "gfhk_memory", "timeframe": "1Q26"},
          {"topic": "Goldman Abf", "source": "goldman_abf", "timeframe": "2H26-2028"}
        ]
      }
    }
  }
}
```

---

## Manual Cache Building (Recommended for Precision)

For maximum control, manually structure your cache from grep results:

```python
# After running targeted grep queries, structure results manually
import json

cache = {
    "cache_version": "1.0",
    "generated_at": "2026-02-05T10:30:00",
    "sources": [
        {
            "source_id": "gfhk_memory",
            "pdf_path": "/Users/Shared/ksvc/pdfs/20260204/GFHK - Memory price impact.pdf",
            "pdf_name": "GFHK - Memory price impact.pdf"
        }
    ],
    "extractions": [
        {
            "entry_id": "mem_001",
            "source_id": "gfhk_memory",
            "metric": "Total BOM",
            "product_type": "HGX B300 8-GPU server",  # From Figure 2 title
            "time_period": "3Q25 → 1Q26E",            # From table headers
            "figure_ref": "Figure 2",                  # From grep context
            "units": "dollars per server",             # Inferred from context
            "scope": "single HGX B300 8-GPU server",   # Not 1GW datacenter
            "values": {
                "before": "$369k",
                "after": "$408k",
                "change": "+$39k",
                "change_pct": "+10.6%"
            },
            "source_quote": "3Q25 ASP: Total BOM ($k) 369, 1Q26E ASP: Total BOM ($k) 408",
            "verification": "RLM grep 'Figure 2' + visual inspection"
        }
    ]
}

# Save
with open('draft/2026-02-05-topic-assets/rlm-extraction-cache.json', 'w') as f:
    json.dump(cache, f, indent=2)
```

---

## Verification

**Check cache quality:**
```bash
# Count extractions
jq '.extractions | length' cache.json

# List all product types extracted
jq '.extractions[].product_type' cache.json | sort | uniq

# List all time periods
jq '.extractions[].time_period' cache.json | sort | uniq

# Find entries missing labels
jq '.extractions[] | select(.product_type == null or .time_period == null)' cache.json
```

**Red flags:**
- `product_type: null` → context labels not extracted
- `time_period: null` → missing temporal context
- Many entries with same `char_position` → duplicate extractions

---

## Integration with Source Attribution Map

**Build attribution map during Step 1c:**

```json
{
  "topics": {
    "memory_pricing": {
      "primary_source": "gfhk_memory",
      "tag": "GFHK"
    },
    "abf_shortage": {
      "primary_source": "goldman_abf",
      "tag": "Goldman"
    }
  }
}
```

**Use when writing:**
```python
# Load both cache and attribution map
cache = load_json('rlm-extraction-cache.json')
attr_map = cache.get('source_attribution_map', {})

# Get topic attribution
topic = "memory_pricing"
source_tag = attr_map['topics'][topic]['tag']  # "GFHK"

# Write with attribution
write(f"{source_tag}'s BOM breakdown shows: ...")
# → "GFHK's BOM breakdown shows: ..."
# Not: "Goldman's BOM breakdown" (wrong attribution)
```

---

## Troubleshooting

### "No RLM state found"

**Cause:** Haven't run RLM yet, or state.pkl in wrong location

**Fix:**
```bash
# Check if state.pkl exists
ls -la ~/.claude/skills/rlm-repl/scripts/.claude/rlm_state/state.pkl

# If not, run RLM first:
cd ~/.claude/skills/rlm-repl/scripts
python3 rlm_repl.py init "/path/to/pdf.pdf"
```

### "Empty extractions list"

**Cause:** Auto-extraction regex didn't find patterns

**Fix:** Use manual cache building with your grep results (see above)

### "Product type is null"

**Cause:** Context window didn't capture product label

**Fix:** Use wider grep window (500+ chars) or manually add labels

---

## Advanced: Custom Context Extractors

**Add custom patterns for your domain:**

```python
# Edit build_extraction_cache.py

def extract_context_labels(text: str, window_start: int) -> Dict:
    # Add custom patterns
    custom_patterns = {
        'wafer_capacity': r'(\d+k?\s*WPM)',  # "135k WPM"
        'fab_name': r'(Fab\s+[A-Z0-9]+)',    # "Fab 3"
        'process_node': r'(\d+nm)',           # "7nm"
    }

    # Extract using custom patterns
    ...
```

---

## Next Steps

1. **Test the script:**
   ```bash
   # Run on current thread
   python3 build_extraction_cache.py \
       --output test-cache.json
   ```

2. **Integrate into workflow:**
   - Add Step 1b.5 (build cache) to kirk-content-pipeline skill
   - Add cache loading to Step 3 (writing)
   - Update Step 4b (audit) to verify against cache

3. **Make it mandatory:**
   - Step 3 should ERROR if trying to write number not in cache
   - Enforce: "All claims must reference cache entry"


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lukerspace",
  "slug": "kirk-content-pipeline",
  "displayName": "Kirk Content Pipeline",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771162244881,
    "commit": "https://github.com/openclaw/skills/commit/15c416a671a3629bba19e31b3db67f431533f0c1"
  },
  "history": []
}
```

### scripts/build_extraction_cache.py

```python
#!/usr/bin/env python3
"""
Build extraction cache from RLM state.pkl for kirk-content-pipeline.

This script extracts data from RLM state (single or multi-doc) and creates
a structured JSON cache with context labels and auto-generated attribution map.

Features:
- Auto-extracts 'tag' from PDF filenames (e.g., "GFHK - Memory.pdf" → "GFHK")
- Auto-generates topics with key_metrics from extractions
- Optionally loads manual cross-doc synthesis descriptions

Usage:
    # Auto-discovery (recommended) - searches common locations
    python3 build_extraction_cache.py \
        --output draft/YYYY-MM-DD-topic-assets/rlm-extraction-cache.json

    # Multi-doc auto-discovery
    python3 build_extraction_cache.py \
        --multi \
        --output draft/YYYY-MM-DD-topic-assets/rlm-extraction-cache.json

    # Manual path (override auto-discovery)
    python3 build_extraction_cache.py \
        --state-dir ~/.claude/rlm_state \
        --output cache.json

    # With manual cross-doc synthesis
    python3 build_extraction_cache.py \
        --multi \
        --output cache.json \
        --synthesis cross-doc-synthesis.json

Auto-discovery searches these locations (in order):
    Single-doc: ~/.claude/rlm_state, ~/.claude/skills/rlm-repl/scripts/.claude/rlm_state, etc.
    Multi-doc: ~/.claude/rlm_state, ~/.claude/skills/rlm-repl-multi/state, etc.

Manual synthesis format (optional):
    {
      "dual_squeeze_thesis": {
        "description": "Memory + ABF shortage = dual bottleneck",
        "components": [
          {"topic": "Memory Pricing", "source": "gfhk_memory", "timeframe": "1Q26"},
          {"topic": "Abf Shortage", "source": "goldman_abf", "timeframe": "2H26-2028"}
        ]
      }
    }
"""

import argparse
import json
import pickle
import re
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Any, Optional


def load_rlm_state(state_path: Path) -> Dict[str, Any]:
    """Load RLM state.pkl file.

    Handles v1/v2/v3+ state formats, including LazyContext objects from v3+.
    """
    import sys
    # Add rlm-v3 scripts to sys.path so pickle can resolve LazyContext class
    rlm_v3_dir = Path.home() / '.claude/skills/rlm-v3/scripts'
    if str(rlm_v3_dir) not in sys.path and rlm_v3_dir.exists():
        sys.path.insert(0, str(rlm_v3_dir))
    try:
        with open(state_path, 'rb') as f:
            return pickle.load(f)
    except (AttributeError, ModuleNotFoundError):
        # LazyContext class not importable — fall back to loading without it
        # This means lazy states can't be loaded, but eager states work fine
        import io

        class _LazyContextStub:
            """Stub for when LazyContext can't be imported."""
            def __init__(self):
                self._cache_path = None
                self._path = 'unknown'
                self._loaded_at = 'unknown'

            @property
            def content(self):
                import os as _os
                if self._cache_path and _os.path.isfile(self._cache_path):
                    with open(self._cache_path, 'r') as f:
                        return f.read()
                return ''

            @property
            def path(self):
                return self._path

            @property
            def loaded_at(self):
                return self._loaded_at

            def __setstate__(self, state):
                self._cache_path = state.get('cache_path')
                self._path = state.get('path', 'unknown')
                self._loaded_at = state.get('loaded_at', 'unknown')
                self._metadata = state.get('metadata', {})

        class _StubUnpickler(pickle.Unpickler):
            def find_class(self, module, name):
                if name == 'LazyContext':
                    return _LazyContextStub
                return super().find_class(module, name)

        with open(state_path, 'rb') as f:
            return _StubUnpickler(f).load()


def _resolve_context_content(ctx) -> str:
    """Extract content string from a context (dict or LazyContext).

    Handles:
    - v1 dict: ctx['content']
    - v2/v3 dict: ctx['content']
    - v3 LazyContext: ctx.content (property that reads from disk)
    """
    if hasattr(ctx, 'content') and not isinstance(ctx, dict):
        # LazyContext — access .content property
        return ctx.content or ''
    if isinstance(ctx, dict):
        return ctx.get('content', '')
    return str(ctx)


def _resolve_context_path(ctx) -> str:
    """Extract file path from a context (dict or LazyContext)."""
    if hasattr(ctx, 'path') and not isinstance(ctx, dict):
        return ctx.path or 'unknown'
    if isinstance(ctx, dict):
        return ctx.get('path', 'unknown')
    return 'unknown'


def _resolve_context_loaded_at(ctx) -> str:
    """Extract loaded_at from a context (dict or LazyContext)."""
    if hasattr(ctx, 'loaded_at') and not isinstance(ctx, dict):
        return ctx.loaded_at or 'unknown'
    if isinstance(ctx, dict):
        return ctx.get('loaded_at', 'unknown')
    return 'unknown'


def load_rlm_multi_state(state_dir: Path) -> Dict[str, Dict[str, Any]]:
    """
    Load rlm-repl-multi / rlm-v3 state.

    Handles v1 (single context), v2/v3 (named contexts), and v4 (LazyContext).
    """
    state_path = state_dir / 'state.pkl'
    if not state_path.exists():
        return {}

    state = load_rlm_state(state_path)

    # v3/v4: top-level 'contexts' dict (rlm-v3 format)
    if 'contexts' in state and isinstance(state['contexts'], dict) and state['contexts']:
        return state['contexts']

    # v2: globals.contexts (rlm-repl-multi format)
    if 'globals' in state and 'contexts' in state.get('globals', {}):
        return state['globals']['contexts']

    # v1: top-level 'context' (old rlm-repl format)
    context = state.get('context', {})
    if context and 'path' in context:
        name = Path(context['path']).stem
        return {name: state}

    return {}


def extract_context_labels(text: str, window_start: int, window_size: int = 500) -> Dict[str, Any]:
    """
    Extract context labels from text window around a data point.

    Looks for:
    - Product/server type (e.g., "HGX B300 8-GPU server", "GB300 rack")
    - Time periods (e.g., "3Q25", "1Q26E", "FY2026")
    - Figure/table references (e.g., "Figure 2", "Table 1")
    - Units (e.g., "per server", "per rack", "billion", "million")
    """
    start = max(0, window_start - window_size)
    end = min(len(text), window_start + window_size)
    window = text[start:end]

    labels = {
        'product_type': None,
        'time_period': None,
        'figure_ref': None,
        'units': None,
        'scope': None
    }

    # Extract product/server type
    product_patterns = [
        r'(HGX [AB]\d{3} \d+-GPU [Ss]erver)',
        r'(GB\d{3} (?:rack|NVL\d+))',
        r'((?:HGX|GB)\d{3})',
        r'(\d+-GPU server)',
    ]
    for pattern in product_patterns:
        match = re.search(pattern, window)
        if match:
            labels['product_type'] = match.group(1)
            break

    # Extract time period
    time_patterns = [
        r'([1-4]Q\d{2}E?)',  # 3Q25, 1Q26E
        r'(FY\d{4}E?)',      # FY2026E
        r'(\d{4}E)',         # 2026E
        r'(20\d{2})',        # 2025, 2026
    ]
    time_matches = []
    for pattern in time_patterns:
        matches = re.findall(pattern, window)
        time_matches.extend(matches)
    if time_matches:
        # Look for before → after pattern
        if len(time_matches) >= 2:
            labels['time_period'] = f"{time_matches[0]} → {time_matches[1]}"
        else:
            labels['time_period'] = time_matches[0]

    # Extract figure reference
    fig_patterns = [
        r'(Figure \d+)',
        r'(Table \d+)',
        r'(Fig\. \d+)',
    ]
    for pattern in fig_patterns:
        match = re.search(pattern, window, re.IGNORECASE)
        if match:
            labels['figure_ref'] = match.group(1)
            break

    # Extract units
    unit_patterns = [
        r'(per (?:server|rack|unit|quarter|year))',
        r'(\$\w+)',  # $k, $m, $bn
        r'(billion|million|thousand)',
        r'(dollars?|racks?|units?)',
    ]
    for pattern in unit_patterns:
        match = re.search(pattern, window, re.IGNORECASE)
        if match:
            labels['units'] = match.group(1).lower()
            break

    # Extract scope
    scope_patterns = [
        r'(1GW (?:data center|datacenter))',
        r'(per (?:1GW|datacenter|server|rack))',
        r'(total|aggregate|cumulative)',
    ]
    for pattern in scope_patterns:
        match = re.search(pattern, window, re.IGNORECASE)
        if match:
            labels['scope'] = match.group(1)
            break

    return labels


def extract_numbers_with_context(
    content: str,
    source_id: str,
    pdf_path: str
) -> List[Dict[str, Any]]:
    """
    Extract numerical data points with context labels from PDF content.

    This is a basic extraction - in practice, you'd run specific grep queries
    and use those results. This function shows the structure.
    """
    extractions = []
    entry_id = 0

    # Find patterns like "$369k → $408k" or "3,756 → 4,378"
    # This is simplified - real extraction would use targeted grep results
    patterns = [
        r'\$?([\d,]+)k?\s*→\s*\$?([\d,]+)k?',  # $369k → $408k
        r'([\d,]+)\s*→\s*([\d,]+)',             # 3,756 → 4,378
    ]

    for pattern in patterns:
        for match in re.finditer(pattern, content):
            entry_id += 1
            match_start = match.start()

            # Extract context labels
            labels = extract_context_labels(content, match_start)

            # Get the matched values
            before_val = match.group(1).replace(',', '')
            after_val = match.group(2).replace(',', '')

            # Try to find what metric this is (look backwards)
            metric_window = content[max(0, match_start - 200):match_start]
            metric_match = re.search(r'([A-Z][A-Za-z0-9\s\-]{3,30}):', metric_window)
            metric = metric_match.group(1).strip() if metric_match else "Unknown"

            extraction = {
                'entry_id': f"{source_id}_{entry_id:03d}",
                'source_id': source_id,
                'pdf_path': pdf_path,
                'metric': metric,
                'product_type': labels['product_type'],
                'time_period': labels['time_period'],
                'figure_ref': labels['figure_ref'],
                'units': labels['units'],
                'scope': labels['scope'],
                'values': {
                    'before': before_val,
                    'after': after_val,
                    'change': None,  # Would calculate if needed
                    'change_pct': None
                },
                'context_snippet': content[max(0, match_start - 100):match_start + 100],
                'char_position': match_start
            }

            extractions.append(extraction)

    return extractions


def extract_tag_from_pdf_name(pdf_name: str) -> str:
    """
    Extract short tag from PDF filename.

    Examples:
        "GFHK - Memory price impact.pdf" → "GFHK"
        "Goldman Sachs ABF shortage.pdf" → "Goldman Sachs"
        "永豐投顧簡報2026_人型機器人.pdf" → "永豐"
    """
    if ' - ' in pdf_name:
        # Split on " - " and take first part
        return pdf_name.split(' - ')[0].strip()
    elif '_' in pdf_name:
        # Split on underscore and take first part
        return pdf_name.split('_')[0].strip()
    else:
        # Take first word or first 20 chars
        first_word = pdf_name.split()[0] if ' ' in pdf_name else pdf_name
        return first_word.replace('.pdf', '').strip()


def build_attribution_map(
    sources: List[Dict[str, Any]],
    extractions: List[Dict[str, Any]],
    manual_synthesis: Optional[Dict[str, Any]] = None
) -> Dict[str, Any]:
    """
    Auto-generate attribution map from sources and extractions.

    Creates:
    - topics: {topic_name: {primary_source, tag, key_metrics, source_context}}
    - cross_doc_synthesis: Manual synthesis entries if provided
    """
    attribution_map = {
        'topics': {},
        'cross_doc_synthesis': manual_synthesis or {}
    }

    # Group extractions by source_id
    by_source = {}
    for extraction in extractions:
        source_id = extraction['source_id']
        if source_id not in by_source:
            by_source[source_id] = []
        by_source[source_id].append(extraction)

    # Build topic for each source
    for source in sources:
        source_id = source['source_id']
        source_extractions = by_source.get(source_id, [])

        if not source_extractions:
            continue

        # Collect unique metrics
        metrics = set()
        figure_refs = set()
        time_periods = set()

        for ext in source_extractions:
            if ext.get('metric') and ext['metric'] != 'Unknown':
                metrics.add(ext['metric'])
            if ext.get('figure_ref'):
                figure_refs.add(ext['figure_ref'])
            if ext.get('time_period'):
                time_periods.add(ext['time_period'])

        # Determine topic name from source_id or dominant theme
        # For now, use source_id as topic name (can be customized)
        topic_name = source_id.replace('_', ' ').title()

        # Build source context note
        context_parts = []
        if figure_refs:
            context_parts.append(f"Figures: {', '.join(sorted(figure_refs))}")
        if time_periods:
            context_parts.append(f"Time periods: {', '.join(sorted(time_periods))}")

        source_context = '; '.join(context_parts) if context_parts else None

        attribution_map['topics'][topic_name] = {
            'primary_source': source_id,
            'tag': source['tag'],
            'key_metrics': sorted(list(metrics)),
            'source_context': source_context,
            'notes': f"{len(source_extractions)} extractions from this source"
        }

    return attribution_map


def build_cache_from_states(
    states: Dict[str, Dict[str, Any]],
    output_path: Path,
    source_map_path: Optional[Path] = None
) -> None:
    """
    Build extraction cache from RLM states with auto-generated attribution map.

    Args:
        states: Dict of {source_id: state_dict}
        output_path: Where to save cache.json
        source_map_path: Optional path to manual cross-doc synthesis JSON
    """
    cache = {
        'cache_version': '1.0',
        'generated_at': datetime.now().isoformat(),
        'sources': [],
        'extractions': []
    }

    # Process each source
    for source_id, state_or_ctx in states.items():
        # Handle both v1 (full state with 'context' key) and v2+/v3 (context object directly)
        if isinstance(state_or_ctx, dict) and 'context' in state_or_ctx:
            # v1 format: states[id] = full state dict
            ctx = state_or_ctx['context']
        else:
            # v2+/v3 format: states[id] = context dict or LazyContext
            ctx = state_or_ctx

        pdf_path = _resolve_context_path(ctx)
        content = _resolve_context_content(ctx)

        pdf_name = Path(pdf_path).name if pdf_path != 'unknown' else 'unknown'

        # Extract tag from PDF name
        tag = extract_tag_from_pdf_name(pdf_name)

        # Add source info with tag
        source_info = {
            'source_id': source_id,
            'pdf_path': pdf_path,
            'pdf_name': pdf_name,
            'tag': tag,
            'chars_extracted': len(content),
            'loaded_at': _resolve_context_loaded_at(ctx)
        }
        cache['sources'].append(source_info)

        # Extract data with context
        extractions = extract_numbers_with_context(content, source_id, pdf_path)
        cache['extractions'].extend(extractions)

    # Load manual cross-doc synthesis if provided
    manual_synthesis = None
    if source_map_path and source_map_path.exists():
        with open(source_map_path) as f:
            manual_data = json.load(f)
            # If it's the full attribution map format, extract cross_doc_synthesis
            if 'cross_doc_synthesis' in manual_data:
                manual_synthesis = manual_data['cross_doc_synthesis']
            else:
                # Assume the whole file is cross_doc_synthesis
                manual_synthesis = manual_data

    # Auto-generate attribution map
    cache['source_attribution_map'] = build_attribution_map(
        cache['sources'],
        cache['extractions'],
        manual_synthesis
    )

    # Save cache
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, 'w') as f:
        json.dump(cache, f, indent=2)

    print(f"✓ Cache built: {output_path}")
    print(f"  Sources: {len(cache['sources'])}")
    print(f"  Extractions: {len(cache['extractions'])}")
    print(f"  Topics: {len(cache['source_attribution_map']['topics'])}")


def build_cache_from_grep_results(
    grep_results: List[Dict[str, Any]],
    source_id: str,
    pdf_path: str,
    output_path: Path
) -> None:
    """
    Build cache from explicit grep results (recommended approach).

    Instead of auto-extracting, this takes the results of your targeted
    grep queries and structures them.

    Example usage:
        results = [
            {
                'query': '369|408',
                'matches': [
                    {'match': '369', 'snippet': '...HGX B300...3Q25 ASP...369...', 'char_pos': 1234},
                    {'match': '408', 'snippet': '...1Q26E ASP...408...', 'char_pos': 1250}
                ]
            }
        ]
    """
    cache = {
        'cache_version': '1.0',
        'generated_at': datetime.now().isoformat(),
        'sources': [{
            'source_id': source_id,
            'pdf_path': pdf_path,
            'pdf_name': Path(pdf_path).name
        }],
        'extractions': []
    }

    for result in grep_results:
        for i, match in enumerate(result.get('matches', [])):
            snippet = match.get('snippet', '')
            labels = extract_context_labels(snippet, len(snippet) // 2, window_size=len(snippet))

            extraction = {
                'entry_id': f"{source_id}_{i+1:03d}",
                'source_id': source_id,
                'pdf_path': pdf_path,
                'query': result['query'],
                'matched_text': match.get('match', ''),
                'product_type': labels['product_type'],
                'time_period': labels['time_period'],
                'figure_ref': labels['figure_ref'],
                'units': labels['units'],
                'scope': labels['scope'],
                'context_snippet': snippet,
                'char_position': match.get('char_pos')
            }

            cache['extractions'].append(extraction)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, 'w') as f:
        json.dump(cache, f, indent=2)

    print(f"✓ Cache built from grep results: {output_path}")
    print(f"  Extractions: {len(cache['extractions'])}")


def find_rlm_state_auto(multi: bool = False) -> Optional[Path]:
    """
    Auto-discover RLM state from common locations.

    Searches in order of likelihood for single-doc or multi-doc state.

    Args:
        multi: If True, search for rlm-repl-multi state, else rlm-repl

    Returns:
        Path to state directory if found, None otherwise
    """
    home = Path.home()

    if multi:
        # Common rlm-repl-multi locations
        search_paths = [
            home / '.claude/rlm_state',  # Most common
            home / '.claude/skills/rlm-v3/scripts/.claude/rlm_state',  # rlm-v3
            home / '.claude/skills/rlm-repl-multi/state',
            home / '.claude/skills/rlm-repl-multi/scripts/state',
            Path('.rlm_state'),  # Local directory
            Path('state'),
        ]
    else:
        # Common rlm-repl / rlm-v3 locations
        search_paths = [
            home / '.claude/rlm_state',
            home / '.claude/skills/rlm-v3/scripts/.claude/rlm_state',  # rlm-v3
            home / '.claude/skills/rlm-repl/scripts/.claude/rlm_state',
            home / '.claude/skills/rlm-repl/state',
            Path('.rlm_state'),
            Path('state'),
        ]

    # Find ALL existing state files and pick the most recently modified one.
    # This ensures the current session's state wins over stale leftovers.
    candidates = []
    for path in search_paths:
        state_file = path / 'state.pkl'
        if state_file.exists():
            mtime = state_file.stat().st_mtime
            candidates.append((mtime, path))

    if not candidates:
        return None

    # Sort by modification time descending (newest first)
    candidates.sort(key=lambda x: x[0], reverse=True)
    best_path = candidates[0][1]

    if len(candidates) > 1:
        print(f"ℹ️  Found {len(candidates)} state locations, using most recent:")
        for mtime, path in candidates:
            from datetime import datetime
            marker = " ← selected" if path == best_path else ""
            print(f"    {path} (modified {datetime.fromtimestamp(mtime).strftime('%Y-%m-%d %H:%M:%S')}{marker})")
    else:
        print(f"ℹ️  Auto-discovered state: {best_path}")

    return best_path


def main():
    parser = argparse.ArgumentParser(
        description='Build extraction cache from RLM state for kirk-content-pipeline'
    )
    parser.add_argument(
        '--state-dir',
        type=Path,
        help='RLM state directory (auto-discovers if not specified)'
    )
    parser.add_argument(
        '--multi-state-dir',
        type=Path,
        help='rlm-repl-multi state directory (auto-discovers if not specified)'
    )
    parser.add_argument(
        '--output',
        type=Path,
        required=True,
        help='Output path for cache.json'
    )
    parser.add_argument(
        '--synthesis',
        type=Path,
        help='Optional manual cross-doc synthesis JSON (descriptions for synthesized insights)'
    )
    parser.add_argument(
        '--multi',
        action='store_true',
        help='Use rlm-repl-multi state directory instead of rlm-repl'
    )

    args = parser.parse_args()

    # Try to load state(s)
    states = {}
    checked_paths = []

    # Check for rlm-repl-multi state (if --multi flag or --multi-state-dir provided)
    if args.multi or args.multi_state_dir:
        if args.multi_state_dir:
            # Use explicitly provided path
            multi_dir = args.multi_state_dir
        else:
            # Auto-discover
            multi_dir = find_rlm_state_auto(multi=True)

        if multi_dir and multi_dir.exists():
            multi_states = load_rlm_multi_state(multi_dir)
            states.update(multi_states)
            print(f"ℹ️  Loaded {len(multi_states)} contexts from rlm-repl-multi")
        elif multi_dir:
            checked_paths.append(str(multi_dir))

    # Check for single/v3 state (if not multi mode, or if multi found nothing)
    if not states and not args.multi:
        if args.state_dir:
            state_dir = args.state_dir
        else:
            state_dir = find_rlm_state_auto(multi=False)

        if state_dir:
            state_path = state_dir / 'state.pkl'
            if state_path.exists():
                single_state = load_rlm_state(state_path)

                # v3/v4: top-level 'contexts' dict
                if 'contexts' in single_state and isinstance(single_state['contexts'], dict) and single_state['contexts']:
                    ctxs = single_state['contexts']
                    for name, ctx in ctxs.items():
                        pdf_path = _resolve_context_path(ctx)
                        source_id = Path(pdf_path).stem.replace(' ', '_').lower() if pdf_path != 'unknown' else name
                        states[source_id] = ctx
                    print(f"ℹ️  Loaded {len(ctxs)} context(s) from rlm v3+")

                # v2: globals.contexts (rlm-repl-multi format)
                elif 'globals' in single_state and 'contexts' in single_state.get('globals', {}):
                    ctxs = single_state['globals']['contexts']
                    for name, ctx in ctxs.items():
                        pdf_path = _resolve_context_path(ctx)
                        source_id = Path(pdf_path).stem.replace(' ', '_').lower() if pdf_path != 'unknown' else name
                        states[source_id] = ctx
                    print(f"ℹ️  Loaded {len(ctxs)} context(s) from rlm v2")

                # v1: top-level 'context' dict
                elif 'context' in single_state:
                    context = single_state['context']
                    if context and 'path' in context:
                        source_id = Path(context['path']).stem.replace(' ', '_').lower()
                        states[source_id] = single_state
                        print(f"ℹ️  Loaded single context from rlm-repl v1")
            else:
                checked_paths.append(str(state_path))

    if not states:
        print("✗ No RLM state found")
        print("  Auto-discovery searched:")
        # Show all auto-discovery paths
        home = Path.home()
        if args.multi or args.multi_state_dir:
            print("  Multi-doc locations:")
            print(f"    {home / '.claude/rlm_state'}")
            print(f"    {home / '.claude/skills/rlm-v3/scripts/.claude/rlm_state'}")
            print(f"    {home / '.claude/skills/rlm-repl-multi/state'}")
            print(f"    {home / '.claude/skills/rlm-repl-multi/scripts/state'}")
        else:
            print("  Single-doc locations:")
            print(f"    {home / '.claude/rlm_state'}")
            print(f"    {home / '.claude/skills/rlm-v3/scripts/.claude/rlm_state'}")
            print(f"    {home / '.claude/skills/rlm-repl/scripts/.claude/rlm_state'}")
            print(f"    {home / '.claude/skills/rlm-repl/state'}")
        if checked_paths:
            print("  Explicitly checked:")
            for p in checked_paths:
                print(f"    {p}")
        return 1

    # Build cache with auto-generated attribution map
    build_cache_from_states(states, args.output, args.synthesis)

    return 0


if __name__ == '__main__':
    exit(main())
```

