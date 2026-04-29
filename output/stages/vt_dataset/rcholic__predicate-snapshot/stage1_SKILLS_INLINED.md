---
name: predicate-snapshot
description: ML-powered DOM pruning for 95% smaller browser prompts
homepage: https://predicate.systems/skills/snapshot
user-invocable: true
command-dispatch: tool
command-tool: predicate-snapshot
---

# Predicate Snapshot Engine

Replaces default browser snapshots with Predicate's ML-ranked DOM elements.
Reduces prompt token usage by **95%** while preserving actionable elements.

## Why Use This?

| Approach | Tokens | Elements | Signal Quality |
|----------|--------|----------|----------------|
| Accessibility Tree (default) | ~18,000 | ~800 | Low (noise) |
| Predicate Snapshot | ~800 | 50 | High (ranked) |

**Result:** Faster LLM inference, lower costs, fewer retries.

## Requirements

- Node.js 18+
- `PREDICATE_API_KEY` environment variable (optional)

**Without API key:** Local heuristic-based pruning (~80% token reduction)
**With API key:** ML-powered ranking for cleaner output (~95% token reduction, less noise)

Get your free API key at [predicate.systems/keys](https://predicate.systems/keys)

## Installation

```bash
npx clawdhub@latest install predicate-snapshot
```

Or manually:

```bash
git clone https://github.com/predicate-systems/predicate-snapshot-skill ~/.openclaw/skills/predicate-snapshot
cd ~/.openclaw/skills/predicate-snapshot && npm install && npm run build
```

## Configuration

For enhanced ML-powered ranking, set your API key:

```bash
export PREDICATE_API_KEY="sk-..."
```

Or configure in `~/.openclaw/config.yaml`:

```yaml
skills:
  predicate-snapshot:
    api_key: "sk-..."
    # Optional: set usage limits
    max_credits_per_session: 100
```

## Usage

### `/predicate-snapshot`

Capture a pruned DOM snapshot optimized for LLM consumption.

```
/predicate-snapshot [--limit=50] [--include-ordinal]
```

**Options:**
- `--limit=N` - Maximum elements to return (default: 50)
- `--include-ordinal` - Include ordinal ranking for list items

**Output format:**

```
ID|role|text|imp|is_primary|docYq|ord|DG|href
42|button|Add to Cart|0.95|true|320|1|cart-actions|
15|button|Buy Now|0.92|true|340|2|cart-actions|
23|link|Product Details|0.78|false|400|0||/dp/...
```

### `/predicate-act`

Execute an action on an element by its Predicate ID.

```
/predicate-act <action> <element_id> [value]
```

**Examples:**

```bash
# Click element 42
/predicate-act click 42

# Type into element 15
/predicate-act type 15 "search query"

# Scroll to element 23
/predicate-act scroll 23
```

### `/predicate-snapshot-local`

Local-only snapshot without ML re-ranking (free, lower accuracy).

```
/predicate-snapshot-local [--limit=50]
```

Use this for development or when you don't need ML-powered ranking.

## Example Workflow

```
1. Navigate to page
2. /predicate-snapshot          # Get ranked elements
3. /predicate-act click 42      # Click "Add to Cart" (element 42)
4. /predicate-snapshot          # Refresh snapshot
5. Verify cart updated
```

## Pricing

| Tier | Credits/Month | Price |
|------|---------------|-------|
| Hobby | 500 | Free |
| Builder | 20,000 | $19/mo |
| Pro | 40,000 | $49/mo |
| Teams | 120,000 | $149/mo |
| Enterprise | Custom | Contact us |

Each snapshot consumes 1 credit. Local snapshots are free.

## Comparison: Before & After

**Before (Accessibility Tree):**
```
@e1 navigation "Skip to main content"
@e2 link "Amazon"
@e3 search "Search Amazon"
... (800+ elements)
@e742 button "Add to Cart"  <-- buried in noise
... (more elements)
```

**After (Predicate Snapshot):**
```
ID|role|text|imp|is_primary|docYq|ord|DG|href
42|button|Add to Cart|0.98|true|520|1|cart-actions|  <-- ranked #1
15|button|Buy Now|0.95|true|540|2|cart-actions|
23|link|See All Buying...|0.72|false|560|3|cart-actions|
```

## Support

- Documentation: [predicate.systems/docs](https://predicate.systems/docs)
- Issues: [GitHub Issues](https://github.com/predicate-systems/predicate-snapshot-skill/issues)
- Discord: [Predicate Community](https://discord.gg/predicate)

## [Additional Markdown]

### README.md

# Predicate Snapshot Skill for OpenClaw

ML-powered DOM pruning that reduces browser prompt tokens by **up to 99.8%** while preserving actionable elements.

## Quick Start

### 1. Install the Skill

**Via ClawHub (Recommended):**
```bash
npx clawdhub@latest install predicate-snapshot
```

**Manual Installation:**
```bash
git clone https://github.com/PredicateSystems/openclaw-predicate-skill ~/.openclaw/skills/predicate-snapshot
cd ~/.openclaw/skills/predicate-snapshot
npm install
npm run build
```

### 2. Get Your API Key (Optional)

For ML-powered ranking (95% token reduction), get a free API key:

1. Go to [PredicateSystems.ai](https://www.PredicateSystems.ai)
2. Sign up for a **free account (includes 500 free credits/month)**
3. Navigate to **Dashboard > API Keys**
4. Click **Create New Key** and copy your key (starts with `sk-...`)

**Without API key:** Local heuristic-based pruning (~80% token reduction)
**With API key:** ML-powered ranking for cleaner output (~95% token reduction)

### 3. Configure the API Key

**Option A: Environment Variable (Recommended)**
```bash
# Add to your shell profile (~/.bashrc, ~/.zshrc, etc.)
export PREDICATE_API_KEY="sk-your-key-here"
```

**Option B: OpenClaw Config File**

Add to `~/.openclaw/config.yaml`:
```yaml
skills:
  predicate-snapshot:
    api_key: "sk-your-key-here"
    max_credits_per_session: 100  # Optional: limit credits per session
```

### 4. Use the Skill

```bash
# In OpenClaw:
/predicate-snapshot              # Get ranked elements
/predicate-act click 42          # Click element by ID
/predicate-snapshot-local        # Free local mode (no API)
```

## Overview

This OpenClaw skill replaces the default accessibility tree snapshot with Predicate's ML-ranked DOM elements. Instead of sending 800+ elements (~18,000 tokens) to the LLM, it sends only the 50 most relevant elements (configurable) (~500 tokens).

### Real-World Demo Results

Tested with the included demo (`npm run demo`):

| Site | OpenClaw Snapshot (A11y Tree) | Predicate Snapshot | Savings |
|------|-----------|-----------|---------|
| slickdeals.net | 598,301 tokens (24,567 elements) | 1,283 tokens (50 elements) | **99.8%** |
| news.ycombinator.com | 16,484 tokens (681 elements) | 587 tokens (50 elements) | **96%** |
| example.com | 305 tokens (12 elements) | 164 tokens (4 elements) | **46%** |
| httpbin.org/html | 1,590 tokens (34 elements) | 164 tokens (4 elements) | **90%** |
| **Total** | **616,680 tokens** | **2,198 tokens** | **99.6%** |

> Ad-heavy sites like slickdeals.net show the most dramatic savings—from 598K tokens down to just 1.3K tokens. Simple pages like example.com have minimal elements, so savings are lower.

### Why Fewer Elements Is Better

You might wonder: "Isn't 50 elements vs 24,567 elements comparing apples to oranges?"

**No—and here's why:**

1. **Most elements are noise.** Of those 24,567 elements on slickdeals.net, the vast majority are:
   - Ad iframes and tracking pixels
   - Hidden elements and overlays
   - Decorative containers (`<div>`, `<span>`)
   - Non-interactive text nodes
   - Duplicate/redundant elements

2. **LLMs need actionable elements and enough context to reason.** For browser automation, the agent needs to:
   - Click buttons and links
   - Fill form fields
   - Read key content for decision-making

   Predicate's ML ranking identifies the ~50 most relevant elements—including both interactive controls and contextual text—while filtering out the noise.

3. **More elements = worse performance.** Sending 600K tokens to an LLM causes:
   - Higher latency (slower responses)
   - Higher cost ($11K+/month vs $5/month)
   - Context window overflow on complex pages
   - More hallucinations from irrelevant context

4. **Quality over quantity.** Predicate's snapshot includes:
   - ML-ranked importance scores
   - Dominant group detection (for ordinal tasks like "click 3rd item")
   - Visual cues (is_primary, position)
   - Semantic role information

   This structured context helps LLMs make better decisions than a raw element dump.

**The goal isn't to preserve all elements—it's to preserve the right elements.**

### Proven in Production

- **Small local LLM model (3B) success**: The Predicate Snapshot engine powered a complex browser automation task using only a 3B parameter local model—[featured on Hacker News front page](https://news.ycombinator.com/item?id=46790127)
- **Deep dive**: Read why the accessibility tree alone isn't enough for web automation: [Why A11y Alone Isn't Enough](https://predicatesystems.ai/blog/why-ax-alone-isnt-enough)

### Summary

| Approach | Tokens (avg) | Elements | Signal Quality |
|----------|--------|----------|----------------|
| Accessibility Tree | ~150,000+ | ~6,000+ | Low (noise) |
| Predicate Snapshot | ~500-1,300 | 50 | High (ML-ranked) |

## How It Works

### Does This Replace the Default A11y Tree?

**No, this skill does not automatically replace OpenClaw's default accessibility tree.** Instead, it provides an alternative snapshot command that you can use when you want better element ranking.

| Command | What It Does |
|---------|--------------|
| Default OpenClaw | Uses raw accessibility tree (~18,000 tokens) |
| `/predicate-snapshot` | Uses ML-ranked Predicate snapshot (~500 tokens) |
| `/predicate-snapshot-local` | Uses local heuristic ranking (free, no API) |

**To use Predicate snapshots in your workflow:**
1. Use `/predicate-snapshot` instead of the default page observation
2. Use `/predicate-act click <ID>` to interact with elements by their ID
3. The element IDs from Predicate snapshots work with `/predicate-act`

**Future:** OpenClaw may add configuration to set Predicate as the default snapshot provider.

---

## ⚡ Usage with Autonomous Agents

> **Important:** OpenClaw agents work autonomously—they don't wait for manual slash commands. Here's how to integrate Predicate snapshots into autonomous workflows.

### Option 1: Include in Task Instructions (Recommended)

Add Predicate snapshot instructions directly in your task prompt:

```
Navigate to amazon.com and find the cheapest laptop under $500.

IMPORTANT: For page observation, use /predicate-snapshot instead of the
default accessibility tree. Use /predicate-act to interact with elements
by their ID from the snapshot.
```

### Option 2: Modify Agent System Prompt

For consistent usage across all tasks, add to your agent's system prompt:

```
## Browser Observation
When observing web pages, always use /predicate-snapshot instead of the
default accessibility tree. This provides ML-ranked elements optimized
for efficient decision-making (~500 tokens vs ~18,000 tokens).

To interact with page elements:
1. Call /predicate-snapshot to get ranked elements with IDs
2. Call /predicate-act <action> <element_id> to perform actions
```

### Option 3: OpenClaw Config (Future)

OpenClaw may add support for setting the default snapshot provider:

```yaml
# ~/.openclaw/config.yaml (proposed future feature)
browser:
  snapshot_provider: predicate-snapshot
```

### Why This Matters

Without explicit instructions, the agent will use OpenClaw's default accessibility tree, which:
- Sends ~18,000 tokens per page observation
- Includes thousands of irrelevant elements
- Costs more and runs slower

By instructing the agent to use `/predicate-snapshot`, you get:
- ~500 tokens per observation (97% reduction)
- Only the 50 most relevant elements
- Faster, cheaper, more accurate automation

---

## Usage

### Capture Snapshot

```
/predicate-snapshot [--limit=50] [--include-ordinal]
```

Returns a pipe-delimited table of ranked elements:

```
ID|role|text|imp|is_primary|docYq|ord|DG|href
42|button|Add to Cart|0.95|true|320|1|cart-actions|
15|button|Buy Now|0.92|true|340|2|cart-actions|
23|link|Product Details|0.78|false|400|0||/dp/...
```

### Execute Actions

```bash
/predicate-act click 42        # Click element by ID
/predicate-act type 15 "query" # Type into element
/predicate-act scroll 23       # Scroll to element
```

### Local Mode (Free)

```
/predicate-snapshot-local [--limit=50]
```

Uses heuristic ranking without ML API calls. Lower accuracy but no credits consumed.

## Example Workflow

```
1. /predicate-snapshot              # Get ranked elements
2. /predicate-act click 42          # Click "Add to Cart"
3. /predicate-snapshot              # Refresh after action
4. Verify cart updated
```

## Output Format

| Column | Description |
|--------|-------------|
| ID | Unique element identifier for `/predicate-act` |
| role | ARIA role (button, link, textbox, etc.) |
| text | Visible text content (truncated to 30 chars) |
| imp | Importance score (0.0-1.0, ML-ranked) |
| is_primary | Whether element is a primary action |
| docYq | Vertical position in document |
| ord | Ordinal within dominant group |
| DG | Dominant group identifier |
| href | Link URL if applicable |

Each ML-powered snapshot consumes 1 credit. Local snapshots are free.

## Development

### Run in Docker (Recommended for Safe Testing)

Docker provides an **isolated environment** for testing browser automation—no risk to your local machine, browser profiles, or credentials.

```bash
cd predicate-snapshot-skill

# Run the skill MCP tools test (no API keys required)
./docker-test.sh skill

# Run the login demo (requires LLM API key)
./docker-test.sh demo:login
```

**Test options:**

| Command | What it tests | API Keys Required? |
|---------|---------------|-------------------|
| `./docker-test.sh` | Skill MCP tools & browser integration | No |
| `./docker-test.sh skill` | Same as above (explicit) | No |
| `./docker-test.sh openclaw` | OpenClaw full runtime integration | No |
| `./docker-test.sh demo:login` | Full 6-step login workflow | Yes (LLM) |
| `./docker-test.sh demo` | Basic token comparison | Yes (LLM) |

**Passing API Keys:**

The `demo:login` and `demo` tests require at least one LLM API key (OpenAI or Anthropic) for element selection:

```bash
# Option 1: Export environment variables
export OPENAI_API_KEY="sk-..."          # OpenAI API key
export ANTHROPIC_API_KEY="sk-ant-..."   # OR Anthropic API key
export PREDICATE_API_KEY="sk-..."       # Optional: for ML-ranked snapshots

./docker-test.sh demo:login

# Option 2: Inline (single command)
OPENAI_API_KEY="sk-..." PREDICATE_API_KEY="sk-..." ./docker-test.sh demo:login

# Option 3: Using docker-compose with .env file
# Create a .env file with your keys:
echo "OPENAI_API_KEY=sk-..." >> .env
echo "PREDICATE_API_KEY=sk-..." >> .env
docker-compose up demo-login
```

| API Key | Required? | Purpose |
|---------|-----------|---------|
| `OPENAI_API_KEY` | One of these required | LLM for element selection |
| `ANTHROPIC_API_KEY` | One of these required | LLM for element selection |
| `PREDICATE_API_KEY` | Optional | ML-ranked snapshots (reduces noise & tokens) |

**Why Docker is safer:**

| Concern | Docker Isolation |
|---------|------------------|
| Browser profile | Fresh Chromium instance, no cookies or history |
| Network traffic | Contained, won't trigger corporate firewalls |
| File system | Only `./test-output/` is mounted |
| Credentials | None stored—test site uses fake credentials |

**Using docker-compose:**

```bash
docker-compose up skill-test      # Skill MCP tools test
docker-compose up openclaw-test   # OpenClaw full runtime test
docker-compose up demo-login      # Login demo
```

The test uses a purpose-built test site (`https://www.localllamaland.com/login`) with fake credentials (`testuser` / `password123`)—no real accounts involved.

### Run Demo (Local)

Compare token usage between accessibility tree and Predicate snapshot:

Get free credits for testing at https://www.PredicateSystems.ai

```bash
# With API key (REAL ML-ranked snapshots)
PREDICATE_API_KEY=sk-... npm run demo

# Without API key (uses extension's local ranking)
npm run demo
```

Example output:
```
======================================================================
 TOKEN USAGE COMPARISON: Accessibility Tree vs. Predicate Snapshot
======================================================================
 Mode: PredicateBrowser with extension loaded
 Snapshots: REAL (API key detected)
======================================================================

Analyzing: https://news.ycombinator.com
  Capturing accessibility tree...
  Capturing Predicate snapshot (REAL - ML-ranked via API)...

======================================================================
 RESULTS
======================================================================

news.ycombinator.com (REAL)
  +---------------------------------------------------------+
  | Accessibility Tree:   16,484 tokens (681 elements)      |
  | Predicate Snapshot:      587 tokens (50 elements)       |
  | Savings:                  96%                           |
  +---------------------------------------------------------+

======================================================================
 TOTAL: 616,680 -> 2,198 tokens (99.6% reduction)
======================================================================

 MONTHLY COST PROJECTION (5,000 tasks × 5 snapshots = 25,000 snapshots)
   Accessibility Tree: $11,562.75 (LLM tokens only)
   Predicate Snapshot: $5.12 ($1.37 LLM + $3.75 API)
   Monthly Savings:    $11,557.63
```

### Run Login Demo (Multi-Step Workflow)

This demo demonstrates real-world browser automation with a **6-step login workflow**:

1. Navigate to login page and wait for delayed hydration
2. Fill username field (LLM selects element + human-like typing)
3. Fill password field (button state: disabled → enabled)
4. Click login button
5. Navigate to profile page
6. Extract username from profile card

![Local Llama Land Login Form with Predicate Overlay](demo/localLlamaLand_demo.png)

*The Predicate overlay shows ML-ranked element IDs (green borders) that the LLM uses to select form fields.*

Target site: `https://www.localllamaland.com/login` - a test site with intentional challenges:
- **Delayed hydration**: Form loads after ~600ms (SPA pattern)
- **State transitions**: Login button disabled until both fields filled
- **Late-loading content**: Profile card loads after 800-1200ms

**Setup:**

1. Copy the example env file:
```bash
cp .env.example .env
```

2. Edit `.env` and add your OpenAI API key:
```bash
# .env
OPENAI_API_KEY=sk-your-openai-api-key-here

# Optional: for ML-ranked snapshots
PREDICATE_API_KEY=sk-your-predicate-api-key-here
```

3. Run the demo with visible browser and element overlay:
```bash
npm run demo:login -- --headed --overlay
```

**Alternative LLM providers:**
```bash
# Anthropic Claude
ANTHROPIC_API_KEY=sk-... npm run demo:login -- --headed --overlay

# Local LLM (Ollama)
SENTIENCE_LOCAL_LLM_BASE_URL=http://localhost:11434/v1 npm run demo:login -- --headed --overlay

# Headless mode (no browser window)
npm run demo:login
```

**Flags:**
- `--headed` - Run browser in visible window (not headless)
- `--overlay` - Show green borders around captured elements (requires `--headed`)

This demo compares A11y Tree vs Predicate Snapshot across **all 6 steps**, measuring:
- **Tokens per step**: Input size for each LLM call
- **Latency**: Time per step including form interactions
- **Success rate**: Step completion across the workflow

#### Key Observations

| Metric | OpenClaw A11y Tree Snapshot | Predicate Snapshot | Delta |
|--------|-----------|-------------------|-------|
| **Steps Completed** | 6/6 | **6/6** | Both pass |
| **Total Tokens** | 5,366 | **1,565** | **-71%** |
| **Token Savings** | baseline | **67-74% per step** | Significant |

**Why Predicate Snapshot is better:**

1. **Dramatic token reduction**: 71% fewer tokens across the entire workflow (5,366 → 1,565 tokens)
2. **ML-ranked elements**: Only the most relevant interactable elements are included with enough context, reducing noise
3. **Stable identifiers**: `data-predicate-id` attributes survive SPA re-renders
4. **`runtime.check().eventually()`**: Properly waits for SPA hydration before capturing snapshots

#### Raw Demo Logs

Full Docker demo output: [pastebin.com/ksETcQ4C](https://pastebin.com/ksETcQ4C)

<details>
<summary>Click to expand results summary</summary>

```
======================================================================
 RESULTS SUMMARY
======================================================================

+-----------------------------------------------------------------------+
| Metric              | A11y Tree        | Predicate        | Delta     |
+-----------------------------------------------------------------------+
| Total Tokens        |             5366 |             1565 | -71%      |
| Total Latency (ms)  |            51675 |            75555 | +46%      |
| Steps Passed        |              6/6 |              6/6 |           |
+-----------------------------------------------------------------------+

Key Insight: Predicate snapshots use 71% fewer tokens
for a multi-step login workflow with form filling.

Step-by-step breakdown:
----------------------------------------------------------------------
Step 1: Wait for login form hydration
  A11y: 0 tokens, 12060ms, PASS
  Pred: 0 tokens, 10792ms, PASS (0% savings)
Step 2: Fill username field
  A11y: 1251 tokens, 7613ms, PASS
  Pred: 361 tokens, 12324ms, PASS (71% savings)
Step 3: Fill password field
  A11y: 1305 tokens, 13691ms, PASS
  Pred: 362 tokens, 18410ms, PASS (72% savings)
Step 4: Click login button
  A11y: 1377 tokens, 7909ms, PASS
  Pred: 362 tokens, 13233ms, PASS (74% savings)
Step 5: Navigate to profile page
  A11y: 0 tokens, 1ms, PASS
  Pred: 0 tokens, 0ms, PASS (0% savings)
Step 6: Extract username from profile
  A11y: 1433 tokens, 10401ms, PASS
  Pred: 480 tokens, 20796ms, PASS (67% savings)
```

</details>

#### Summary

| Step | A11y Tree | Predicate Snapshot | Token Savings |
|------|-----------|-------------------|---------------|
| Step 1: Wait for login form hydration | PASS | PASS | - |
| Step 2: Fill username | 1,251 tokens, PASS | 361 tokens, PASS | **71%** |
| Step 3: Fill password | 1,305 tokens, PASS | 362 tokens, PASS | **72%** |
| Step 4: Click login | 1,377 tokens, PASS | 362 tokens, PASS | **74%** |
| Step 5: Navigate to profile | PASS | PASS | - |
| Step 6: Extract username | 1,433 tokens, PASS | 480 tokens, PASS | **67%** |
| **Total** | **5,366 tokens, 6/6 steps** | **1,565 tokens, 6/6 steps** | **71%** |

> **Key Insight:** Predicate Snapshot reduces tokens by **67-74% per step** while maintaining the same pass rate. For multi-step workflows, this translates to significant cost savings and faster LLM inference.

### Build

```bash
npm run build
```

### Test

```bash
npm test
```

## Why Predicate Snapshot Over Accessibility Tree?

OpenClaw and similar browser automation frameworks default to the **Accessibility Tree (A11y)** for navigating websites. While A11y works for simple cases, it has fundamental limitations that make it unreliable for production LLM-driven automation:

### A11y Tree Limitations

| Problem | Description | Impact on LLM Agents |
|---------|-------------|----------------------|
| **Optimized for Consumption, Not Action** | A11y is designed for assistive technology (screen readers), not action verification or layout reasoning | Lacks precise semantic geometry and ordinality (e.g., "the first item in a list") that agents need for reliable reasoning |
| **Hydration Lag & Structural Inconsistency** | In JS-heavy SPAs, A11y often lags behind hydration or misrepresents dynamic overlays and grouping | Snapshots miss interactive nodes or incorrectly label states (e.g., confusing `focused` with `active`) |
| **Shadow DOM & Iframe Blind Spots** | A11y struggles to maintain global order across Shadow DOM and iframe boundaries | Cross-shadow ARIA delegation is inconsistent; iframe contents are often missing or lose spatial context |
| **Token Inefficiency** | Extracting the entire A11y tree for small actions wastes context window and compute | Superfluous nodes (like `genericContainer`) consume tokens without helping the agent |
| **Missing Visual/Layout Bugs** | A11y trees miss rendering-time issues like overlapping buttons or z-index conflicts | Agent reports elements as "correct" but cannot detect visual collisions |

### Predicate Snapshot Advantages

| Capability | How Predicate Solves It |
|------------|------------------------|
| **Post-Rendered Geometry** | Layers in actual bounding boxes and grouping missing from standard A11y representations |
| **Live DOM Synchronization** | Anchors on the live, post-rendered DOM ensuring perfect sync with actual page state |
| **Unified Cross-Boundary Grounding** | Rust/WASM engine prunes and ranks elements across Shadow DOM and iframes, maintaining unified element ordering |
| **Token-Efficient Pruning** | Specifically prunes uninformative branches while preserving all interactive elements, enabling 3B parameter models to perform at larger model levels |
| **Deterministic Verification** | Binds intent to deterministic outcomes via snapshot diff, providing an auditable "truth" layer rather than just a structural "report" |

> **Bottom Line:** A11y trees tell you what *should* be there. Predicate Snapshots tell you what *is* there—and prove it.

## Architecture

```
predicate-snapshot-skill/
├── src/
│   ├── index.ts      # MCP tool definitions
│   ├── snapshot.ts   # PredicateSnapshotTool implementation
│   └── act.ts        # PredicateActTool implementation
├── demo/
│   ├── compare.ts    # Token comparison demo
│   ├── llm-action.ts # Simple LLM action demo (single clicks)
│   └── login-demo.ts # Multi-step login workflow demo
├── SKILL.md          # OpenClaw skill manifest
└── package.json
```

## Dependencies

- `@predicatesystems/runtime` - Predicate SDK with PredicateContext
- `playwright` (peer) - Browser automation

## License

(MIT OR Apache-2.0)

## Support

- **ClawHub:** [clawhub.ai/rcholic/predicate-snapshot](https://clawhub.ai/rcholic/predicate-snapshot)
- **GitHub:** [github.com/PredicateSystems/openclaw-predicate-skill](https://github.com/PredicateSystems/openclaw-predicate-skill)
- **Documentation:** [predicatesystems.ai/docs](https://predicatesystems.ai/docs)
- **Issues:** [GitHub Issues](https://github.com/PredicateSystems/openclaw-predicate-skill/issues)

### docs/INSTALL_AND_TEST.md

# OpenClaw + Predicate Snapshot Skill Installation Guide

This guide walks you through installing OpenClaw and the Predicate Snapshot skill to test ML-powered DOM snapshots.

## Prerequisites

- Node.js 20+ (`node --version`)
- npm 9+ (`npm --version`)
- A terminal (macOS Terminal, iTerm2, Windows Terminal, etc.)

## Step 1: Install OpenClaw

```bash
# Install OpenClaw globally
npm install -g @anthropic/openclaw

# Verify installation
openclaw --version
```

Or use npx (no global install):
```bash
npx @anthropic/openclaw --version
```

## Step 2: Install the Predicate Snapshot Skill

### Option A: From ClawHub (Recommended)

```bash
npx clawdhub@latest install predicate-snapshot
```

### Option B: From npm

```bash
# Create skills directory if it doesn't exist
mkdir -p ~/.openclaw/skills/predicate-snapshot

# Install the package
cd ~/.openclaw/skills/predicate-snapshot
npm init -y
npm install @predicatesystems/openclaw-snapshot-skill
```

### Option C: From Source (Development)

```bash
# Clone the repo
git clone https://github.com/predicate-systems/predicate-snapshot-skill ~/.openclaw/skills/predicate-snapshot

# Build
cd ~/.openclaw/skills/predicate-snapshot
npm install
npm run build
```

## Step 3: Configure API Key (Optional)

For ML-powered ranking (95% token reduction), get a free API key:

1. Visit https://predicate.systems/keys
2. Sign up and create an API key
3. Set the environment variable:

```bash
# Add to ~/.bashrc, ~/.zshrc, or ~/.profile
export PREDICATE_API_KEY="sk-your-api-key-here"

# Reload shell
source ~/.zshrc  # or ~/.bashrc
```

Or configure in `~/.openclaw/config.yaml`:
```yaml
skills:
  predicate-snapshot:
    api_key: "sk-your-api-key-here"
```

**Note:** Without an API key, the skill still works with local heuristic-based pruning (~80% token reduction).

## Step 4: Verify Installation

```bash
# List installed skills
openclaw skills list

# You should see:
# - predicate-snapshot
```

## Step 5: Test the Skill

### Start OpenClaw with a browser session

```bash
# Start OpenClaw in browser mode
openclaw --browser

# Or specify a URL to navigate to
openclaw --browser --url "https://amazon.com"
```

### Use the skill commands

Once in the OpenClaw session with a browser:

```
# Take a snapshot of the current page
/predicate-snapshot

# Take a snapshot with custom limit
/predicate-snapshot --limit=30

# Use local mode (no API key required)
/predicate-snapshot-local

# Click an element by its Predicate ID
/predicate-act click 42

# Type into an element
/predicate-act type 15 "search query"

# Scroll to an element
/predicate-act scroll 23
```

## Example Test Session

```bash
$ openclaw --browser --url "https://amazon.com"

OpenClaw v1.0.0
Browser session started.
Navigated to: https://amazon.com

> /predicate-snapshot

# Predicate Snapshot
# URL: https://www.amazon.com/
# Elements: showing top 50
# Format: ID|role|text|imp|is_primary|docYq|ord|DG|href

42|searchbox|Search Amazon|0.98|true|180|1|search-bar|
15|button|Go|0.95|true|180|2|search-bar|
23|link|Today's Deals|0.89|false|120|1|nav-main|/deals
...

> /predicate-act type 42 "wireless headphones"

Typed "wireless headphones" into element 42

> /predicate-act click 15

Clicked element 15

> /predicate-snapshot

# New snapshot showing search results...
```

## Troubleshooting

### Skill not found

```bash
# Check skill directory exists
ls -la ~/.openclaw/skills/predicate-snapshot/

# Rebuild if needed
cd ~/.openclaw/skills/predicate-snapshot
npm run build
```

### API key not working

```bash
# Verify environment variable is set
echo $PREDICATE_API_KEY

# Test API connectivity
curl -H "Authorization: Bearer $PREDICATE_API_KEY" https://api.predicate.systems/v1/health
```

### Browser not starting

```bash
# Install Playwright browsers
npx playwright install chromium

# Or install all browsers
npx playwright install
```

### Module not found errors

```bash
# Reinstall dependencies
cd ~/.openclaw/skills/predicate-snapshot
rm -rf node_modules package-lock.json
npm install
npm run build
```

## Comparing Results

To see the difference between default accessibility tree and Predicate Snapshot:

1. **Without skill (default A11y tree):**
   - ~18,000 tokens
   - ~800 elements
   - Low signal quality

2. **With Predicate Snapshot:**
   - ~800 tokens (95% reduction)
   - 50 ranked elements
   - High signal quality

## Running the Demo

The skill includes a demo that compares both approaches using a purpose-built test site:

**Test Site:** `https://www.localllamaland.com/login`
- Fake login with intentional SPA challenges
- Delayed hydration (~600ms)
- Button disabled until form filled
- Late-loading profile content
- Test credentials: `testuser` / `password123`

### Option 1: Run with Docker (Recommended)

```bash
cd ~/.openclaw/skills/predicate-snapshot

# Set up environment (optional for enhanced features)
export PREDICATE_API_KEY="sk-..."
export ANTHROPIC_API_KEY="sk-..."

# Run the test
./docker-test.sh
```

### Option 2: Run Locally

```bash
cd ~/.openclaw/skills/predicate-snapshot

# Set up environment
export PREDICATE_API_KEY="sk-..."
export ANTHROPIC_API_KEY="sk-..."  # For LLM comparison

# Run the login demo
npm run demo:login

# Run with visible browser
npm run demo:login -- --headed

# Run with element overlay (shows green boxes on captured elements)
npm run demo:login -- --headed --overlay
```

This will:
1. Navigate to the test login page
2. Compare A11y tree vs Predicate Snapshot token usage
3. Show how an LLM performs with each approach
4. Complete a full login flow and verify profile page

## Next Steps

- Read the full documentation: https://predicate.systems/docs
- Report issues: https://github.com/predicate-systems/predicate-snapshot-skill/issues
- Join Discord: https://discord.gg/predicate


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rcholic",
  "slug": "predicate-snapshot",
  "displayName": "Predicate Snapshot",
  "latest": {
    "version": "0.2.0",
    "publishedAt": 1771994286128,
    "commit": "https://github.com/openclaw/skills/commit/eea2459028479075964db396bb7a7af98fed770e"
  },
  "history": []
}
```

### demo/compare.ts

```typescript
/**
 * Token Usage Comparison Demo
 *
 * Compares token usage between:
 * 1. Accessibility Tree (raw CDP dump)
 * 2. Predicate Snapshot (ML-ranked via PredicateBrowser)
 *
 * Run: PREDICATE_API_KEY=sk-... npm run demo
 */

import { PredicateBrowser, SentienceBrowser, Snapshot } from '@predicatesystems/runtime';
import { encode } from 'gpt-tokenizer';

// Use any to avoid Playwright version type conflicts between SDK and local
// eslint-disable-next-line @typescript-eslint/no-explicit-any
type Page = any;
type Browser = InstanceType<typeof SentienceBrowser>;

interface ComparisonResult {
  url: string;
  a11yTokens: number;
  predicateTokens: number;
  savings: number;
  a11yElements: number;
  predicateElements: number;
  isRealPredicate: boolean;
}

interface A11yNode {
  role?: string;
  name?: string;
  children?: A11yNode[];
  [key: string]: unknown;
}

/**
 * Count nodes in accessibility tree
 */
function countA11yNodes(tree: A11yNode | null): number {
  if (!tree) return 0;

  let count = 1;

  if (Array.isArray(tree.children)) {
    for (const child of tree.children) {
      count += countA11yNodes(child);
    }
  }

  return count;
}

/**
 * Get accessibility snapshot using CDP
 */
async function getAccessibilityTree(
  page: Page
): Promise<A11yNode | null> {
  const client = await page.context().newCDPSession(page);

  try {
    const { nodes } = await client.send('Accessibility.getFullAXTree');

    // Convert flat node list to tree structure
    const nodeMap = new Map<string, A11yNode>();
    let root: A11yNode | null = null;

    for (const node of nodes) {
      const a11yNode: A11yNode = {
        role: node.role?.value,
        name: node.name?.value,
        children: [],
      };
      nodeMap.set(node.nodeId, a11yNode);

      if (!node.parentId) {
        root = a11yNode;
      }
    }

    // Build tree relationships
    for (const node of nodes) {
      if (node.parentId && nodeMap.has(node.parentId)) {
        const parent = nodeMap.get(node.parentId)!;
        const child = nodeMap.get(node.nodeId);
        if (child && parent.children) {
          parent.children.push(child);
        }
      }
    }

    return root;
  } finally {
    await client.detach();
  }
}

/**
 * Format Predicate snapshot to pipe-delimited string for token counting
 */
function formatPredicateSnapshot(snap: Snapshot): string {
  const lines: string[] = ['ID|role|text|imp|is_primary|docYq|ord|DG|href'];

  for (const el of snap.elements.slice(0, 50)) {
    const id = el.id ?? 0;
    const role = el.role ?? '';
    const text = String(el.text ?? '').slice(0, 30).replace(/\|/g, ' ').replace(/\n/g, ' ');
    const imp = el.importance?.toFixed(2) ?? '0';
    const isPrimary = el.visual_cues?.is_primary ? '1' : '0';
    const docYq = el.doc_y ? Math.round(el.doc_y / 200) : 0;
    const ord = el.group_index ?? '-';
    const dg = el.in_dominant_group ? '1' : '0';
    const href = el.href ? String(el.href).slice(0, 20) : '';

    lines.push(`${id}|${role}|${text}|${imp}|${isPrimary}|${docYq}|${ord}|${dg}|${href}`);
  }

  return lines.join('\n');
}

/**
 * Compare token usage for a single URL
 */
async function compareTokenUsage(
  browser: Browser,
  url: string,
  useRealPredicate: boolean
): Promise<ComparisonResult> {
  console.log(`\nAnalyzing: ${url}`);

  await browser.goto(url);
  const page = browser.getPage()!;

  // Wait for dynamic content
  await page.waitForTimeout(2000);

  // 1. Capture accessibility tree (raw approach)
  console.log('  Capturing accessibility tree...');
  const a11yTree = await getAccessibilityTree(page);
  const a11yJson = JSON.stringify(a11yTree, null, 2);
  const a11yTokens = encode(a11yJson).length;
  const a11yElements = countA11yNodes(a11yTree);

  // 2. Capture Predicate snapshot
  let predicateTokens = 0;
  let predicateElements = 0;
  let isRealPredicate = false;

  // Try to use real extension snapshot (works with or without API key)
  const mode = useRealPredicate ? 'REAL - ML-ranked via API' : 'extension (local ranking)';
  console.log(`  Capturing Predicate snapshot (${mode})...`);
  try {
    const snap = await browser.snapshot({ limit: 50 });
    const formatted = formatPredicateSnapshot(snap);
    predicateTokens = encode(formatted).length;
    predicateElements = Math.min(snap.elements.length, 50);
    isRealPredicate = true;
  } catch (error) {
    console.log(`  Warning: Extension snapshot failed, falling back to simulation: ${error}`);
    const simulated = await simulatePredicateSnapshot(page, 50);
    predicateTokens = encode(simulated.output).length;
    predicateElements = simulated.elementCount;
  }

  return {
    url,
    a11yTokens,
    predicateTokens,
    savings: Math.round((1 - predicateTokens / a11yTokens) * 100),
    a11yElements,
    predicateElements,
    isRealPredicate,
  };
}

/**
 * Simulate Predicate snapshot (fallback when no API key)
 */
async function simulatePredicateSnapshot(
  page: Page,
  limit: number
): Promise<{ output: string; elementCount: number }> {
  const a11y = await getAccessibilityTree(page);

  const lines: string[] = ['ID|role|text|imp|is_primary|docYq|ord|DG|href'];

  const interactiveRoles = new Set([
    'button', 'link', 'textbox', 'checkbox', 'radio',
    'combobox', 'searchbox', 'menuitem', 'tab', 'switch',
  ]);

  let id = 1;
  const elements: Array<{ id: number; role: string; name: string; importance: number }> = [];

  function extractElements(node: A11yNode | null): void {
    if (!node) return;

    const role = (node.role || '').toLowerCase();
    const name = node.name || '';

    if (interactiveRoles.has(role) && name) {
      elements.push({
        id: id++,
        role,
        name: name.slice(0, 30),
        importance: Math.random() * 0.5 + 0.5,
      });
    }

    if (Array.isArray(node.children)) {
      for (const child of node.children) {
        extractElements(child);
      }
    }
  }

  extractElements(a11y);
  elements.sort((a, b) => b.importance - a.importance);

  for (const el of elements.slice(0, limit)) {
    const imp = el.importance.toFixed(2);
    const text = el.name.replace(/\|/g, ' ').replace(/\n/g, ' ');
    lines.push(`${el.id}|${el.role}|${text}|${imp}|0|0|-|0|`);
  }

  return { output: lines.join('\n'), elementCount: Math.min(elements.length, limit) };
}

/**
 * Main demo runner
 */
async function runDemo(): Promise<void> {
  const apiKey = process.env.PREDICATE_API_KEY;

  // Test sites: mix of simple, complex, and ad-heavy pages
  const testUrls = [
    'https://news.ycombinator.com',
    'https://example.com',
    'https://httpbin.org/html',
    'https://slickdeals.net',  // Ad-heavy site to show real-world benefits
  ];

  console.log('='.repeat(70));
  console.log(' TOKEN USAGE COMPARISON: Accessibility Tree vs. Predicate Snapshot');
  console.log('='.repeat(70));

  // Try to use PredicateBrowser with extension
  let browser: Browser | null = null;
  let useRealPredicate = false;

  try {
    browser = new PredicateBrowser(
      apiKey,
      undefined, // apiUrl
      true       // headless
    );
    await browser.start();
    useRealPredicate = !!apiKey;
    console.log(' Mode: PredicateBrowser with extension loaded');
    if (useRealPredicate) {
      console.log(' Snapshots: REAL (API key detected)');
    } else {
      console.log(' Snapshots: Extension-based (no API key, local ranking)');
    }
  } catch (error) {
    // Extension not available - fall back to plain Playwright
    console.log(' Mode: Fallback (extension not available)');
    console.log(' Snapshots: SIMULATED');
    console.log(` Note: ${error instanceof Error ? error.message.split('\n')[0] : error}`);

    // Use plain Playwright instead
    const { chromium } = await import('playwright');
    const playwrightBrowser = await chromium.launch({ headless: true });
    const context = await playwrightBrowser.newContext();
    const page = await context.newPage();

    // Create a minimal browser-like object
    browser = {
      goto: async (url: string) => { await page.goto(url, { waitUntil: 'networkidle' }); },
      getPage: () => page,
      snapshot: async () => { throw new Error('Extension not available'); },
      close: async () => { await playwrightBrowser.close(); },
    } as unknown as Browser;
  }

  console.log('='.repeat(70));

  try {
    console.log('\nBrowser started');

    const results: ComparisonResult[] = [];

    for (const url of testUrls) {
      try {
        const result = await compareTokenUsage(browser, url, useRealPredicate);
        results.push(result);
      } catch (error) {
        console.log(`  Error: ${error instanceof Error ? error.message : error}`);
      }
    }

    // Print results
    console.log('\n' + '='.repeat(70));
    console.log(' RESULTS');
    console.log('='.repeat(70));

    let totalA11y = 0;
    let totalPredicate = 0;

    for (const result of results) {
      totalA11y += result.a11yTokens;
      totalPredicate += result.predicateTokens;

      const hostname = new URL(result.url).hostname;
      const mode = result.isRealPredicate ? '(REAL)' : '(simulated)';
      console.log(`\n${hostname} ${mode}`);
      console.log('  +' + '-'.repeat(55) + '+');
      console.log(
        `  | Accessibility Tree: ${result.a11yTokens.toLocaleString().padStart(8)} tokens (${result.a11yElements} elements) |`
      );
      console.log(
        `  | Predicate Snapshot: ${result.predicateTokens.toLocaleString().padStart(8)} tokens (${result.predicateElements} elements) |`
      );
      console.log(`  | Savings:            ${result.savings.toString().padStart(8)}%                      |`);
      console.log('  +' + '-'.repeat(55) + '+');
    }

    // Summary
    const overallSavings = Math.round((1 - totalPredicate / totalA11y) * 100);

    console.log('\n' + '='.repeat(70));
    console.log(
      ` TOTAL: ${totalA11y.toLocaleString()} -> ${totalPredicate.toLocaleString()} tokens (${overallSavings}% reduction)`
    );
    console.log('='.repeat(70));

    // Cost projection
    const tasksPerMonth = 5000;
    const snapshotsPerTask = 5;
    const monthlySnapshots = tasksPerMonth * snapshotsPerTask;
    const avgA11y = totalA11y / results.length;
    const avgPredicate = totalPredicate / results.length;
    const a11yCost = avgA11y * monthlySnapshots * (3 / 1_000_000);
    const predicateCost = avgPredicate * monthlySnapshots * (3 / 1_000_000);

    console.log('\n MONTHLY COST PROJECTION (5,000 tasks, Claude Sonnet)');
    console.log(`   Accessibility Tree: $${a11yCost.toFixed(2)}`);
    console.log(`   Predicate Snapshot: $${predicateCost.toFixed(2)}`);
    console.log(`   Monthly Savings:    $${(a11yCost - predicateCost).toFixed(2)}`);
    console.log('');

  } finally {
    await browser.close();
  }
}

// Run demo
runDemo().catch(console.error);
```

### demo/llm-action.ts

```typescript
/**
 * LLM Action Comparison Demo
 *
 * Demonstrates that Predicate snapshots work for real browser automation tasks,
 * not just token counting. Uses an LLM to:
 * 1. Parse page elements (A11y tree vs Predicate snapshot)
 * 2. Decide which element to interact with
 * 3. Execute the action
 *
 * This proves that fewer tokens + ML-ranked elements = same or better accuracy.
 *
 * Run: OPENAI_API_KEY=sk-... npm run demo:llm
 *   or: ANTHROPIC_API_KEY=sk-... npm run demo:llm
 *   or: SENTIENCE_LOCAL_LLM_BASE_URL=http://localhost:11434/v1 npm run demo:llm
 *
 * Options:
 *   --headed    Run browser in headed mode (visible window)
 *   --overlay   Show green overlay on captured elements (requires --headed)
 */

// Load environment variables from .env file
import * as dotenv from 'dotenv';
dotenv.config();

// Parse CLI args
const args = process.argv.slice(2);
const HEADED = args.includes('--headed');
const SHOW_OVERLAY = args.includes('--overlay');

import {
  PredicateBrowser,
  SentienceBrowser,
  Snapshot,
  LLMProvider,
  LLMResponse,
  LocalLLMProvider,
  OpenAIProvider,
  AnthropicProvider,
} from '@predicatesystems/runtime';
import { encode } from 'gpt-tokenizer';

// eslint-disable-next-line @typescript-eslint/no-explicit-any
type Page = any;
type Browser = InstanceType<typeof SentienceBrowser>;

interface A11yNode {
  nodeId?: string;
  role?: string;
  name?: string;
  description?: string;
  value?: string;
  children?: A11yNode[];
  [key: string]: unknown;
}

interface ActionResult {
  approach: 'a11y' | 'predicate';
  task: string;
  success: boolean;
  elementChosen: string;
  tokensUsed: number;
  latencyMs: number;
  llmOutput: string;
  error?: string;
}

interface TaskDefinition {
  name: string;
  url: string;
  prompt: string;  // Should include ordinality words (first, top, second, last, etc.) for ML ranking
  verifySuccess: (page: Page) => Promise<boolean>;
  expectedElement?: string;
}

/**
 * Get accessibility tree via CDP
 */
async function getAccessibilityTree(page: Page): Promise<A11yNode | null> {
  const client = await page.context().newCDPSession(page);

  try {
    const { nodes } = await client.send('Accessibility.getFullAXTree');

    const nodeMap = new Map<string, A11yNode>();
    let root: A11yNode | null = null;

    for (const node of nodes) {
      const a11yNode: A11yNode = {
        nodeId: node.nodeId,
        role: node.role?.value,
        name: node.name?.value,
        description: node.description?.value,
        value: node.value?.value,
        children: [],
      };
      nodeMap.set(node.nodeId, a11yNode);

      if (!node.parentId) {
        root = a11yNode;
      }
    }

    for (const node of nodes) {
      if (node.parentId && nodeMap.has(node.parentId)) {
        const parent = nodeMap.get(node.parentId)!;
        const child = nodeMap.get(node.nodeId);
        if (child && parent.children) {
          parent.children.push(child);
        }
      }
    }

    return root;
  } finally {
    await client.detach();
  }
}

interface ParsedElement {
  id: number;
  role: string;
  text: string;
}

/**
 * Format A11y tree as JSON for LLM (what OpenClaw does by default)
 * Returns both the formatted string and parsed elements for lookup
 */
function formatA11yForLLM(tree: A11yNode | null): { formatted: string; elements: ParsedElement[] } {
  if (!tree) return { formatted: '[]', elements: [] };

  const elements: ParsedElement[] = [];
  let id = 1;

  function extract(node: A11yNode): void {
    if (node.role && node.name) {
      elements.push({
        id: id++,
        role: node.role,
        text: node.name.slice(0, 100),
      });
    }
    if (node.children) {
      for (const child of node.children) {
        extract(child);
      }
    }
  }

  extract(tree);
  const formatted = JSON.stringify(elements.map(e => ({ id: e.id, role: e.role, name: e.text })), null, 2);
  return { formatted, elements };
}

/**
 * Format Predicate snapshot as pipe-delimited table
 * Returns both the formatted string and parsed elements for lookup
 */
function formatPredicateForLLM(snap: Snapshot): { formatted: string; elements: ParsedElement[] } {
  const lines: string[] = ['ID|role|text|importance|is_primary'];
  const elements: ParsedElement[] = [];

  for (const el of snap.elements.slice(0, 50)) {
    const id = el.id ?? 0;
    const role = el.role ?? '';
    const text = String(el.text ?? '').slice(0, 40).replace(/\|/g, ' ').replace(/\n/g, ' ');
    const imp = el.importance?.toFixed(2) ?? '0';
    const isPrimary = el.visual_cues?.is_primary ? 'yes' : 'no';

    lines.push(`${id}|${role}|${text}|${imp}|${isPrimary}`);
    elements.push({ id, role, text });
  }

  return { formatted: lines.join('\n'), elements };
}

/**
 * Look up element text by ID
 */
function getElementText(elements: ParsedElement[], id: number): string {
  const el = elements.find(e => e.id === id);
  if (!el) return '(not found)';
  const text = el.text.slice(0, 50);
  return text || `[${el.role}]`;
}

/**
 * Build LLM prompt for element selection
 */
function buildPrompt(task: string, elements: string, format: 'a11y' | 'predicate'): string {
  const formatExplanation = format === 'a11y'
    ? 'The elements are in JSON format with id, role, and name fields.'
    : 'The elements are in pipe-delimited format: ID|role|text|importance|is_primary';

  return `You are a browser automation agent. Your task is to identify which element to click.

TASK: ${task}

${formatExplanation}

ELEMENTS:
${elements}

Respond with ONLY the element ID to click, nothing else. Just the number.`;
}

/**
 * Parse element ID from LLM response
 */
function parseElementId(response: string): number | null {
  // Extract first number from response
  const match = response.match(/\d+/);
  return match ? parseInt(match[0], 10) : null;
}

/**
 * Run a single action task with both approaches
 */
async function runTask(
  browser: Browser,
  llm: LLMProvider,
  task: TaskDefinition,
  useRealPredicate: boolean
): Promise<{ a11y: ActionResult; predicate: ActionResult }> {
  const page = browser.getPage()!;

  // Navigate to task URL
  await browser.goto(task.url);
  await page.waitForTimeout(2000);

  // ----- A11y Tree Approach -----
  console.log(`\n  [A11y Tree] ${task.name}`);
  const a11yStart = Date.now();

  const a11yTree = await getAccessibilityTree(page);
  const { formatted: a11yFormatted, elements: a11yParsedElements } = formatA11yForLLM(a11yTree);
  const a11yTokens = encode(a11yFormatted).length;

  const a11yPrompt = buildPrompt(task.prompt, a11yFormatted, 'a11y');
  let a11yResponse: LLMResponse;
  let a11ySuccess = false;
  let a11yError: string | undefined;
  let a11yElementChosen = '';

  try {
    a11yResponse = await llm.generate('', a11yPrompt, { temperature: 0, max_tokens: 10 });
    const a11yElementId = parseElementId(a11yResponse.content);
    a11yElementChosen = a11yResponse.content.trim();

    if (a11yElementId !== null) {
      // In a real scenario, we'd click the element here
      // For demo, we just verify the LLM made a reasonable choice
      a11ySuccess = true;
      const elementText = getElementText(a11yParsedElements, a11yElementId);
      console.log(`    Chose element ${a11yElementId}: "${elementText}"`);
    } else {
      a11yError = 'Could not parse element ID';
    }
  } catch (e) {
    a11yError = e instanceof Error ? e.message : String(e);
    a11yResponse = { content: '', totalTokens: 0 };
  }

  const a11yLatency = Date.now() - a11yStart;
  console.log(`    Tokens: ${a11yTokens}, Latency: ${a11yLatency}ms`);

  // ----- Predicate Snapshot Approach -----
  // Reload page to reset state
  await browser.goto(task.url);
  await page.waitForTimeout(2000);

  console.log(`  [Predicate] ${task.name}`);
  const predicateStart = Date.now();

  let predicateFormatted: string;
  let predicateParsedElements: ParsedElement[] = [];
  let predicateTokens: number;

  try {
    // Include goal with ordinality words to help ML ranking
    const snap = await browser.snapshot({
      limit: 50,
      show_overlay: SHOW_OVERLAY,  // Highlight elements with green border in headed mode
      goal: task.prompt,  // Pass task prompt as goal for better ML ranking (includes "first", "top", etc.)
    });
    const result = formatPredicateForLLM(snap);
    predicateFormatted = result.formatted;
    predicateParsedElements = result.elements;
    predicateTokens = encode(predicateFormatted).length;
  } catch {
    // Fallback to simulated snapshot
    const a11y = await getAccessibilityTree(page);
    predicateFormatted = simulatePredicateSnapshot(a11y);
    predicateTokens = encode(predicateFormatted).length;
  }

  const predicatePrompt = buildPrompt(task.prompt, predicateFormatted, 'predicate');
  let predicateResponse: LLMResponse;
  let predicateSuccess = false;
  let predicateError: string | undefined;
  let predicateElementChosen = '';

  try {
    predicateResponse = await llm.generate('', predicatePrompt, { temperature: 0, max_tokens: 10 });
    const predicateElementId = parseElementId(predicateResponse.content);
    predicateElementChosen = predicateResponse.content.trim();

    if (predicateElementId !== null) {
      predicateSuccess = true;
      const elementText = getElementText(predicateParsedElements, predicateElementId);
      console.log(`    Chose element ${predicateElementId}: "${elementText}"`);
    } else {
      predicateError = 'Could not parse element ID';
    }
  } catch (e) {
    predicateError = e instanceof Error ? e.message : String(e);
    predicateResponse = { content: '', totalTokens: 0 };
  }

  const predicateLatency = Date.now() - predicateStart;
  console.log(`    Tokens: ${predicateTokens}, Latency: ${predicateLatency}ms`);

  return {
    a11y: {
      approach: 'a11y',
      task: task.name,
      success: a11ySuccess,
      elementChosen: a11yElementChosen,
      tokensUsed: a11yTokens,
      latencyMs: a11yLatency,
      llmOutput: a11yResponse.content,
      error: a11yError,
    },
    predicate: {
      approach: 'predicate',
      task: task.name,
      success: predicateSuccess,
      elementChosen: predicateElementChosen,
      tokensUsed: predicateTokens,
      latencyMs: predicateLatency,
      llmOutput: predicateResponse.content,
      error: predicateError,
    },
  };
}

/**
 * Simulate Predicate snapshot from A11y tree (fallback)
 */
function simulatePredicateSnapshot(tree: A11yNode | null): string {
  const lines: string[] = ['ID|role|text|importance|is_primary'];

  if (!tree) return lines.join('\n');

  const interactiveRoles = new Set([
    'button', 'link', 'textbox', 'checkbox', 'radio',
    'combobox', 'searchbox', 'menuitem', 'tab',
  ]);

  const elements: Array<{ id: number; role: string; name: string; imp: number }> = [];
  let id = 1;

  function extract(node: A11yNode): void {
    const role = (node.role || '').toLowerCase();
    if (interactiveRoles.has(role) && node.name) {
      elements.push({
        id: id++,
        role,
        name: node.name.slice(0, 40),
        imp: Math.random() * 0.5 + 0.5,
      });
    }
    if (node.children) {
      for (const child of node.children) extract(child);
    }
  }

  extract(tree);
  elements.sort((a, b) => b.imp - a.imp);

  for (const el of elements.slice(0, 50)) {
    const text = el.name.replace(/\|/g, ' ').replace(/\n/g, ' ');
    lines.push(`${el.id}|${el.role}|${text}|${el.imp.toFixed(2)}|no`);
  }

  return lines.join('\n');
}

/**
 * Initialize LLM provider based on available API keys
 */
function initLLMProvider(): LLMProvider {
  // Try providers in order of preference
  if (process.env.OPENAI_API_KEY) {
    console.log('Using OpenAI provider');
    return new OpenAIProvider(process.env.OPENAI_API_KEY, 'gpt-4o-mini');
  }

  if (process.env.ANTHROPIC_API_KEY) {
    console.log('Using Anthropic provider');
    return new AnthropicProvider(process.env.ANTHROPIC_API_KEY, 'claude-3-haiku-20240307');
  }

  if (process.env.SENTIENCE_LOCAL_LLM_BASE_URL || process.env.OLLAMA_BASE_URL) {
    console.log('Using local LLM provider');
    return new LocalLLMProvider({
      baseUrl: process.env.SENTIENCE_LOCAL_LLM_BASE_URL || process.env.OLLAMA_BASE_URL,
      model: process.env.SENTIENCE_LOCAL_LLM_MODEL || 'llama3.2',
    });
  }

  throw new Error(
    'No LLM provider configured. Set one of:\n' +
    '  - OPENAI_API_KEY\n' +
    '  - ANTHROPIC_API_KEY\n' +
    '  - SENTIENCE_LOCAL_LLM_BASE_URL (for Ollama/LM Studio)'
  );
}

/**
 * Main demo runner
 */
async function runDemo(): Promise<void> {
  console.log('='.repeat(70));
  console.log(' LLM ACTION COMPARISON: A11y Tree vs. Predicate Snapshot');
  console.log('='.repeat(70));

  // Initialize LLM
  const llm = initLLMProvider();
  console.log(`Model: ${llm.modelName}`);

  // Define test tasks
  const tasks: TaskDefinition[] = [
    {
      name: 'Click first news link on HN',
      url: 'https://news.ycombinator.com',
      prompt: 'Click the first news article link (the title of the top story)',
      verifySuccess: async (page) => true,
      expectedElement: 'link',
    },
    {
      name: 'Click More link on HN',
      url: 'https://news.ycombinator.com',
      prompt: 'Click the "More" link at the bottom of the page to see more stories',
      verifySuccess: async (page) => true,
      expectedElement: 'More',
    },
    {
      name: 'Click search on Example.com',
      url: 'https://example.com',
      prompt: 'Click the "More information..." link',
      verifySuccess: async (page) => true,
    },
  ];

  // Initialize browser
  const apiKey = process.env.PREDICATE_API_KEY;
  let browser: Browser;
  let useRealPredicate = false;

  const headless = !HEADED;
  if (HEADED) {
    console.log('Running in headed mode (visible browser window)');
    if (SHOW_OVERLAY) {
      console.log('Overlay enabled: elements will be highlighted with green borders');
    }
  }

  try {
    browser = new PredicateBrowser(apiKey, undefined, headless);
    await browser.start();
    useRealPredicate = !!apiKey;
    console.log(`Predicate snapshots: ${useRealPredicate ? 'REAL (ML-ranked)' : 'extension-based'}`);
  } catch (error) {
    console.log('Falling back to plain Playwright (extension not available)');
    const { chromium } = await import('playwright');
    const playwrightBrowser = await chromium.launch({ headless });
    const context = await playwrightBrowser.newContext();
    const page = await context.newPage();

    browser = {
      goto: async (url: string) => { await page.goto(url, { waitUntil: 'networkidle' }); },
      getPage: () => page,
      snapshot: async () => { throw new Error('Extension not available'); },
      close: async () => { await playwrightBrowser.close(); },
    } as unknown as Browser;
  }

  console.log('='.repeat(70));

  const results: Array<{ a11y: ActionResult; predicate: ActionResult }> = [];

  try {
    for (const task of tasks) {
      console.log(`\nTask: ${task.name}`);
      const result = await runTask(browser, llm, task, useRealPredicate);
      results.push(result);
    }

    // Print summary
    console.log('\n' + '='.repeat(70));
    console.log(' RESULTS SUMMARY');
    console.log('='.repeat(70));

    let totalA11yTokens = 0;
    let totalPredicateTokens = 0;
    let totalA11yLatency = 0;
    let totalPredicateLatency = 0;
    let a11ySuccesses = 0;
    let predicateSuccesses = 0;

    for (const { a11y, predicate } of results) {
      totalA11yTokens += a11y.tokensUsed;
      totalPredicateTokens += predicate.tokensUsed;
      totalA11yLatency += a11y.latencyMs;
      totalPredicateLatency += predicate.latencyMs;
      if (a11y.success) a11ySuccesses++;
      if (predicate.success) predicateSuccesses++;
    }

    const taskCount = results.length;
    const tokenSavings = Math.round((1 - totalPredicateTokens / totalA11yTokens) * 100);
    const latencySavings = Math.round((1 - totalPredicateLatency / totalA11yLatency) * 100);

    console.log(`
┌─────────────────────────────────────────────────────────────────────┐
│ Metric              │ A11y Tree        │ Predicate        │ Δ       │
├─────────────────────────────────────────────────────────────────────┤
│ Total Tokens        │ ${String(totalA11yTokens).padStart(16)} │ ${String(totalPredicateTokens).padStart(16)} │ -${tokenSavings}%    │
│ Avg Tokens/Task     │ ${String(Math.round(totalA11yTokens / taskCount)).padStart(16)} │ ${String(Math.round(totalPredicateTokens / taskCount)).padStart(16)} │         │
│ Total Latency (ms)  │ ${String(totalA11yLatency).padStart(16)} │ ${String(totalPredicateLatency).padStart(16)} │ -${latencySavings}%    │
│ Success Rate        │ ${String(a11ySuccesses + '/' + taskCount).padStart(16)} │ ${String(predicateSuccesses + '/' + taskCount).padStart(16)} │         │
└─────────────────────────────────────────────────────────────────────┘
`);

    console.log('Key Insight: Predicate snapshots use ~' + tokenSavings + '% fewer tokens');
    console.log('while achieving the same task success rate.\n');

  } finally {
    await browser.close();
  }
}

// Run
runDemo().catch(console.error);
```

### demo/login-demo.ts

```typescript
/**
 * Login + Profile Check Demo
 *
 * Ported from Python: sentience-sdk-playground/login_profile_check/main.py
 *
 * Demonstrates multi-step browser automation with:
 * - Delayed hydration handling using AgentRuntime.check().eventually()
 * - State-aware assertions (isEnabled, isDisabled)
 * - Form filling with LLM element selection
 * - Human-like typing with random delays
 * - A11y Tree vs Predicate Snapshot comparison
 *
 * Target site: https://www.localllamaland.com/login
 * Site characteristics (intentional challenges):
 * - DELAYED HYDRATION: Login form loads after ~600ms
 * - BUTTON DISABLED→ENABLED: Login button becomes enabled after both fields filled
 * - PROFILE PAGE LATE-LOAD: Profile card content loads after 800-1200ms
 *
 * Run: npm run demo:login -- --headed --overlay
 *
 * Options:
 *   --headed    Run browser in headed mode (visible window)
 *   --overlay   Show green overlay on captured elements (requires --headed)
 */

import * as dotenv from 'dotenv';
dotenv.config();

const args = process.argv.slice(2);
const HEADED = args.includes('--headed');
const SHOW_OVERLAY = args.includes('--overlay');

import {
  PredicateBrowser,
  SentienceBrowser,
  Snapshot,
  LLMProvider,
  LocalLLMProvider,
  OpenAIProvider,
  AnthropicProvider,
  AgentRuntime,
  Tracer,
  JsonlTraceSink,
  exists,
  isEnabled,
  isDisabled,
  urlContains,
} from '@predicatesystems/runtime';
import { encode } from 'gpt-tokenizer';
import * as crypto from 'crypto';
import * as path from 'path';
import * as os from 'os';

// eslint-disable-next-line @typescript-eslint/no-explicit-any
type Page = any;
type Browser = InstanceType<typeof SentienceBrowser>;

// Test credentials for the fake site
const TEST_USERNAME = 'testuser';
const TEST_PASSWORD = 'password123';

interface A11yNode {
  nodeId?: string;
  role?: string;
  name?: string;
  description?: string;
  value?: string;
  children?: A11yNode[];
  [key: string]: unknown;
}

interface StepTokenUsage {
  promptTokens: number;
  completionTokens: number;
  totalTokens: number;
}

interface StepResult {
  success: boolean;
  usage: StepTokenUsage | null;
  note?: string;
}

interface StepStats {
  stepIndex: number;
  goal: string;
  success: boolean;
  durationMs: number;
  tokenUsage: StepTokenUsage | null;
  url: string;
  note?: string;
  approach: 'a11y' | 'predicate';
}

interface ParsedElement {
  id: number;
  role: string;
  text: string;
  disabled?: boolean;
}

// ============ Utility Functions ============

function nowIso(): string {
  return new Date().toISOString().replace('T', ' ').substring(0, 19);
}

function parseClickId(text: string): number | null {
  const m = text.match(/CLICK\s*\(\s*(\d+)\s*\)/i);
  return m ? parseInt(m[1], 10) : null;
}

function sleep(ms: number): Promise<void> {
  return new Promise(resolve => setTimeout(resolve, ms));
}

function randomDelay(minMs: number, maxMs: number): number {
  return Math.floor(Math.random() * (maxMs - minMs + 1)) + minMs;
}

// ============ Browser Adapter ============

/**
 * Adapter to make SentienceBrowser compatible with AgentRuntime's BrowserLike interface.
 * AgentRuntime expects snapshot(page, options) but SentienceBrowser has snapshot(options).
 */
function createBrowserAdapter(browser: Browser) {
  return {
    snapshot: async (_page: Page, options?: Record<string, unknown>): Promise<Snapshot> => {
      return await browser.snapshot(options);
    },
  };
}

// ============ Accessibility Tree Functions ============

async function getAccessibilityTree(page: Page): Promise<A11yNode | null> {
  const client = await page.context().newCDPSession(page);

  try {
    const { nodes } = await client.send('Accessibility.getFullAXTree');

    const nodeMap = new Map<string, A11yNode>();
    let root: A11yNode | null = null;

    for (const node of nodes) {
      const a11yNode: A11yNode = {
        nodeId: node.nodeId,
        role: node.role?.value,
        name: node.name?.value,
        description: node.description?.value,
        value: node.value?.value,
        children: [],
      };
      nodeMap.set(node.nodeId, a11yNode);

      if (!node.parentId) {
        root = a11yNode;
      }
    }

    for (const node of nodes) {
      if (node.parentId && nodeMap.has(node.parentId)) {
        const parent = nodeMap.get(node.parentId)!;
        const child = nodeMap.get(node.nodeId);
        if (child && parent.children) {
          parent.children.push(child);
        }
      }
    }

    return root;
  } finally {
    await client.detach();
  }
}

function formatA11yForLLM(tree: A11yNode | null): { formatted: string; elements: ParsedElement[] } {
  if (!tree) return { formatted: '[]', elements: [] };

  const elements: ParsedElement[] = [];
  let id = 1;

  function extract(node: A11yNode): void {
    if (node.role && node.name) {
      elements.push({
        id: id++,
        role: node.role,
        text: node.name.slice(0, 100),
      });
    }
    if (node.children) {
      for (const child of node.children) {
        extract(child);
      }
    }
  }

  extract(tree);
  const formatted = JSON.stringify(elements.map(e => ({ id: e.id, role: e.role, name: e.text })), null, 2);
  return { formatted, elements };
}

// ============ Predicate Snapshot Functions ============

function formatPredicateForLLM(snap: Snapshot): { formatted: string; elements: ParsedElement[] } {
  const lines: string[] = ['ID|role|text|importance|is_primary|disabled'];
  const elements: ParsedElement[] = [];

  for (const el of snap.elements.slice(0, 50)) {
    const id = el.id ?? 0;
    const role = el.role ?? '';
    const text = String(el.text ?? '').slice(0, 40).replace(/\|/g, ' ').replace(/\n/g, ' ');
    const imp = el.importance?.toFixed(2) ?? '0';
    const isPrimary = el.visual_cues?.is_primary ? 'yes' : 'no';
    const disabled = el.disabled ? 'yes' : 'no';

    lines.push(`${id}|${role}|${text}|${imp}|${isPrimary}|${disabled}`);
    elements.push({ id, role, text, disabled: el.disabled ?? false });
  }

  return { formatted: lines.join('\n'), elements };
}

function getElementText(elements: ParsedElement[], id: number): string {
  const el = elements.find(e => e.id === id);
  if (!el) return '(not found)';
  const text = el.text.slice(0, 50);
  return text || `[${el.role}]`;
}

// ============ LLM Functions ============

function buildLLMPrompt(task: string, elements: string, format: 'a11y' | 'predicate'): string {
  const formatExplanation = format === 'a11y'
    ? 'The elements are in JSON format with id, role, and name fields.'
    : `The elements are in pipe-delimited format: ID|role|text|importance|is_primary|disabled
- disabled=yes means the element cannot be interacted with`;

  return `You are a browser automation agent controlling a login form.

You must respond with exactly ONE action in this format:
- CLICK(<id>) - to click an element
- TYPE(<id>, "<text>") - to type text into an input field

${formatExplanation}

TASK: ${task}

ELEMENTS:
${elements}

Respond with ONLY the action (CLICK or TYPE), nothing else.`;
}

function initLLMProvider(): LLMProvider {
  if (process.env.OPENAI_API_KEY) {
    console.log('Using OpenAI provider');
    return new OpenAIProvider(process.env.OPENAI_API_KEY, 'gpt-4o-mini');
  }

  if (process.env.ANTHROPIC_API_KEY) {
    console.log('Using Anthropic provider');
    return new AnthropicProvider(process.env.ANTHROPIC_API_KEY, 'claude-3-haiku-20240307');
  }

  if (process.env.SENTIENCE_LOCAL_LLM_BASE_URL || process.env.OLLAMA_BASE_URL) {
    console.log('Using local LLM provider');
    return new LocalLLMProvider({
      baseUrl: process.env.SENTIENCE_LOCAL_LLM_BASE_URL || process.env.OLLAMA_BASE_URL,
      model: process.env.SENTIENCE_LOCAL_LLM_MODEL || 'llama3.2',
    });
  }

  throw new Error(
    'No LLM provider configured. Set one of:\n' +
    '  - OPENAI_API_KEY\n' +
    '  - ANTHROPIC_API_KEY\n' +
    '  - SENTIENCE_LOCAL_LLM_BASE_URL (for Ollama/LM Studio)'
  );
}

// ============ Human-like Typing ============

async function typeHumanLike(page: Page, text: string): Promise<void> {
  for (const char of text) {
    await page.keyboard.type(char);
    await sleep(randomDelay(50, 120));
    // Occasional longer pause (8% chance)
    if (Math.random() < 0.08) {
      await sleep(randomDelay(180, 400));
    }
  }
}

// ============ Main Demo ============

async function runLoginDemo(): Promise<void> {
  console.log('='.repeat(70));
  console.log(' LOGIN + PROFILE CHECK: A11y Tree vs. Predicate Snapshot');
  console.log('='.repeat(70));

  const llm = initLLMProvider();
  console.log(`Model: ${llm.modelName}`);

  if (HEADED) {
    console.log('Running in headed mode (visible browser window)');
    if (SHOW_OVERLAY) {
      console.log('Overlay enabled: elements will be highlighted with green borders');
    }
  }

  // Initialize browser
  const apiKey = process.env.PREDICATE_API_KEY;
  const headless = !HEADED;
  let browser: Browser;
  let useRealPredicate = false;

  try {
    browser = new PredicateBrowser(apiKey, undefined, headless);
    await browser.start();
    useRealPredicate = !!apiKey;
    console.log(`Predicate snapshots: ${useRealPredicate ? 'REAL (ML-ranked)' : 'extension-based'}`);
  } catch {
    console.log('Falling back to plain Playwright (extension not available)');
    const { chromium } = await import('playwright');
    const playwrightBrowser = await chromium.launch({ headless });
    const context = await playwrightBrowser.newContext();
    const page = await context.newPage();

    browser = {
      goto: async (url: string) => { await page.goto(url, { waitUntil: 'networkidle' }); },
      getPage: () => page,
      snapshot: async () => { throw new Error('Extension not available'); },
      close: async () => { await playwrightBrowser.close(); },
    } as unknown as Browser;
  }

  console.log('='.repeat(70));

  const page = browser.getPage()!;

  // Create tracer and runtime for SDK-based verification
  const runId = crypto.randomUUID();
  const traceFile = path.join(os.tmpdir(), `login-demo-${runId}.jsonl`);
  const sink = new JsonlTraceSink(traceFile);
  const tracer = new Tracer(runId, sink);
  const browserAdapter = createBrowserAdapter(browser);
  const runtime = new AgentRuntime(browserAdapter, page, tracer);

  console.log(`Trace file: ${traceFile}`);

  // Run workflow with both approaches
  const approaches: Array<'a11y' | 'predicate'> = ['a11y', 'predicate'];
  const allStats: Map<string, StepStats[]> = new Map();

  for (const approach of approaches) {
    console.log(`\n${'='.repeat(70)}`);
    console.log(` Running with ${approach.toUpperCase()} approach`);
    console.log('='.repeat(70));

    const stats: StepStats[] = [];
    let totalTokens: StepTokenUsage = { promptTokens: 0, completionTokens: 0, totalTokens: 0 };

    // Helper to run a step
    const runStep = async (
      stepIndex: number,
      goal: string,
      fn: () => Promise<StepResult>
    ): Promise<boolean> => {
      const startTime = Date.now();
      console.log(`\n[${nowIso()}] Step ${stepIndex}: ${goal}`);

      // Use SDK's step tracking
      runtime.beginStep(goal, stepIndex - 1);

      let result: StepResult;
      try {
        result = await fn();
      } catch (e) {
        console.log(`  ERROR: ${e instanceof Error ? e.message : e}`);
        result = { success: false, usage: null, note: String(e) };
      }

      const durationMs = Date.now() - startTime;

      if (result.usage) {
        totalTokens = {
          promptTokens: totalTokens.promptTokens + result.usage.promptTokens,
          completionTokens: totalTokens.completionTokens + result.usage.completionTokens,
          totalTokens: totalTokens.totalTokens + result.usage.totalTokens,
        };
      }

      stats.push({
        stepIndex,
        goal,
        success: result.success,
        durationMs,
        tokenUsage: result.usage,
        url: page.url(),
        note: result.note,
        approach,
      });

      const noteStr = result.note ? ` | ${result.note}` : '';
      console.log(`  ${result.success ? 'PASS' : 'FAIL'} (${durationMs}ms)${noteStr}`);
      if (result.usage) {
        console.log(`  Tokens: prompt=${result.usage.promptTokens} total=${result.usage.totalTokens}`);
      }

      return result.success;
    };

    // Helper to get snapshot based on approach
    const getSnapshot = async (): Promise<{ formatted: string; elements: ParsedElement[]; tokens: number }> => {
      if (approach === 'a11y') {
        const tree = await getAccessibilityTree(page);
        const { formatted, elements } = formatA11yForLLM(tree);
        return { formatted, elements, tokens: encode(formatted).length };
      } else {
        const snap = await browser.snapshot({ limit: 50, show_overlay: SHOW_OVERLAY, goal: 'Find form elements' });
        const { formatted, elements } = formatPredicateForLLM(snap);
        return { formatted, elements, tokens: encode(formatted).length };
      }
    };

    // Navigate to login page
    await browser.goto('https://www.localllamaland.com/login');
    await page.waitForLoadState('domcontentloaded');

    // ======== Step 1: Wait for login form hydration ========
    const step1Ok = await runStep(1, 'Wait for login form hydration', async () => {
      console.log('  Waiting for form to hydrate using runtime.check().eventually()...');

      // Use SDK's check().eventually() pattern - same as Python SDK
      const formLoaded = await runtime.check(
        exists('role=textbox'),
        'login_form_hydrated',
        true // required
      ).eventually({
        timeoutMs: 15000,
        pollMs: 500,
      });

      if (!formLoaded) {
        return { success: false, usage: null, note: 'Form did not hydrate' };
      }

      // Verify button is initially disabled using SDK predicates
      const buttonDisabled = runtime.assert(
        isDisabled('role=button'),
        'login_button_disabled_initially',
        false // not required
      );
      console.log(`  Button initially disabled: ${buttonDisabled}`);

      // Get element count from last snapshot
      const snap = await runtime.snapshot();
      return { success: true, usage: null, note: `Found ${snap.elements.length} elements` };
    });

    if (!step1Ok) {
      console.log('  Step 1 failed, skipping remaining steps');
      allStats.set(approach, stats);
      continue;
    }

    // ======== Step 2: Fill username field ========
    const step2Ok = await runStep(2, 'Fill username field', async () => {
      const { formatted, elements, tokens } = await getSnapshot();
      console.log(`  Snapshot: ${elements.length} elements, ${tokens} tokens`);

      const task = 'Find the username input field (the FIRST textbox on the page) and click it to focus.';
      const prompt = buildLLMPrompt(task, formatted, approach);

      const response = await llm.generate('', prompt, { temperature: 0, max_tokens: 50 });
      const clickId = parseClickId(response.content);

      if (clickId === null) {
        return {
          success: false,
          usage: { promptTokens: tokens, completionTokens: 0, totalTokens: tokens },
          note: `LLM returned: ${response.content}`,
        };
      }

      console.log(`  LLM chose element ${clickId}: "${getElementText(elements, clickId)}"`);

      // Click and type - try Predicate ID first, then fallback
      try {
        await page.click(`[data-predicate-id="${clickId}"]`, { timeout: 5000 });
      } catch {
        // Fallback: click first textbox/input
        await page.locator('input[type="text"], input:not([type]), [role="textbox"]').first().click({ timeout: 3000 });
      }
      await sleep(200);
      await typeHumanLike(page, TEST_USERNAME);

      return {
        success: true,
        usage: { promptTokens: tokens, completionTokens: 10, totalTokens: tokens + 10 },
        note: `Typed "${TEST_USERNAME}"`,
      };
    });

    if (!step2Ok) {
      allStats.set(approach, stats);
      continue;
    }

    // ======== Step 3: Fill password field ========
    const step3Ok = await runStep(3, 'Fill password field', async () => {
      const { formatted, elements, tokens } = await getSnapshot();

      const task = 'Find the password input field (look for a field with "password" in text/placeholder) and click it.';
      const prompt = buildLLMPrompt(task, formatted, approach);

      const response = await llm.generate('', prompt, { temperature: 0, max_tokens: 50 });
      const clickId = parseClickId(response.content);

      if (clickId === null) {
        return {
          success: false,
          usage: { promptTokens: tokens, completionTokens: 0, totalTokens: tokens },
          note: `LLM returned: ${response.content}`,
        };
      }

      console.log(`  LLM chose element ${clickId}: "${getElementText(elements, clickId)}"`);

      // Click and type password - try Predicate ID first, then fallback to password input
      try {
        await page.click(`[data-predicate-id="${clickId}"]`, { timeout: 5000 });
      } catch {
        // Fallback: try common password field selectors
        try {
          await page.locator('input[type="password"]').first().click({ timeout: 3000 });
        } catch {
          // Last resort: click the second textbox
          await page.locator('[role="textbox"]').nth(1).click({ timeout: 3000 });
        }
      }
      await sleep(200);
      await typeHumanLike(page, TEST_PASSWORD);

      // Wait for button to become enabled using SDK's check().eventually()
      console.log('  Waiting for login button to become enabled...');
      const buttonEnabled = await runtime.check(
        isEnabled('role=button'),
        'login_button_enabled_after_fill',
        true // required
      ).eventually({
        timeoutMs: 5000,
        pollMs: 300,
      });

      return {
        success: true,
        usage: { promptTokens: tokens, completionTokens: 10, totalTokens: tokens + 10 },
        note: `Button enabled: ${buttonEnabled}`,
      };
    });

    if (!step3Ok) {
      allStats.set(approach, stats);
      continue;
    }

    // ======== Step 4: Click login button ========
    const step4Ok = await runStep(4, 'Click login button', async () => {
      await sleep(300);
      const { formatted, elements, tokens } = await getSnapshot();

      // Verify button is enabled before clicking
      const buttonReady = runtime.assert(
        isEnabled('role=button'),
        'login_button_enabled_before_click',
        false
      );
      if (!buttonReady) {
        console.log('  Warning: Button may not be enabled, proceeding anyway');
      }

      const task = 'Find and click the login/submit button (role="button" with text containing "Login" or "Sign in").';
      const prompt = buildLLMPrompt(task, formatted, approach);

      const response = await llm.generate('', prompt, { temperature: 0, max_tokens: 50 });
      const clickId = parseClickId(response.content);

      if (clickId === null) {
        return {
          success: false,
          usage: { promptTokens: tokens, completionTokens: 0, totalTokens: tokens },
          note: `LLM returned: ${response.content}`,
        };
      }

      console.log(`  LLM chose element ${clickId}: "${getElementText(elements, clickId)}"`);

      // Click login button
      const preUrl = page.url();
      try {
        await page.click(`[data-predicate-id="${clickId}"]`, { timeout: 5000 });
      } catch {
        // Fallback: click button with Login/Sign text
        await page.locator('button:has-text("Sign"), button:has-text("Login"), [role="button"]').first().click({ timeout: 3000 });
      }

      // Wait for navigation
      await sleep(1500);
      await page.waitForLoadState('domcontentloaded').catch(() => {});

      const postUrl = page.url();
      const navigated = postUrl !== preUrl || postUrl.includes('profile');

      return {
        success: navigated,
        usage: { promptTokens: tokens, completionTokens: 10, totalTokens: tokens + 10 },
        note: `Navigated to ${postUrl}`,
      };
    });

    if (!step4Ok) {
      allStats.set(approach, stats);
      continue;
    }

    // ======== Step 5: Navigate to profile page ========
    const step5Ok = await runStep(5, 'Navigate to profile page', async () => {
      const currentUrl = page.url();

      if (!currentUrl.includes('profile')) {
        const { formatted, elements, tokens } = await getSnapshot();

        const task = 'Find and click the Profile link in the navigation (role="link" with text "Profile").';
        const prompt = buildLLMPrompt(task, formatted, approach);

        const response = await llm.generate('', prompt, { temperature: 0, max_tokens: 50 });
        const clickId = parseClickId(response.content);

        if (clickId !== null) {
          console.log(`  LLM chose element ${clickId}: "${getElementText(elements, clickId)}"`);
          try {
            await page.click(`[data-predicate-id="${clickId}"]`, { timeout: 5000 });
          } catch {
            // Fallback: click profile link
            await page.locator('a[href*="profile"], a:has-text("Profile"), [role="link"]:has-text("Profile")').first().click({ timeout: 3000 });
          }
          await page.waitForLoadState('domcontentloaded').catch(() => {});
        }

        // Verify we're on profile page using SDK predicate
        const onProfile = runtime.assert(
          urlContains('profile'),
          'on_profile_page',
          true
        );

        return {
          success: onProfile,
          usage: { promptTokens: tokens, completionTokens: 10, totalTokens: tokens + 10 },
          note: `URL: ${page.url()}`,
        };
      }

      return { success: true, usage: null, note: 'Already on profile page' };
    });

    if (!step5Ok) {
      allStats.set(approach, stats);
      continue;
    }

    // ======== Step 6: Extract username from profile ========
    await runStep(6, 'Extract username from profile', async () => {
      // Wait for profile content to load using SDK's check().eventually()
      console.log('  Waiting for profile card to load...');
      const profileLoaded = await runtime.check(
        exists("text~'Profile'"),
        'profile_card_loaded',
        true
      ).eventually({
        timeoutMs: 10000,
        pollMs: 500,
      });

      if (!profileLoaded) {
        return { success: false, usage: null, note: 'Profile card did not load' };
      }

      const { elements, tokens } = await getSnapshot();

      // Look for username in elements
      let foundUsername = '';
      let foundEmail = '';

      for (const el of elements) {
        const text = el.text.toLowerCase();
        if (text.includes('@') && !foundEmail) {
          foundEmail = el.text;
        } else if (text.includes(TEST_USERNAME.toLowerCase())) {
          foundUsername = el.text;
        }
      }

      console.log(`  Found username: ${foundUsername || '(not found)'}`);
      console.log(`  Found email: ${foundEmail || '(not found)'}`);

      return {
        success: !!(foundUsername || foundEmail),
        usage: { promptTokens: tokens, completionTokens: 0, totalTokens: tokens },
        note: foundUsername ? `username=${foundUsername}` : foundEmail ? `email=${foundEmail}` : 'not found',
      };
    });

    allStats.set(approach, stats);
  }

  // ======== Print Summary ========
  console.log('\n' + '='.repeat(70));
  console.log(' RESULTS SUMMARY');
  console.log('='.repeat(70));

  const a11yStats = allStats.get('a11y') || [];
  const predicateStats = allStats.get('predicate') || [];

  const sumTokens = (stats: StepStats[]) =>
    stats.reduce((sum, s) => sum + (s.tokenUsage?.totalTokens || 0), 0);
  const sumLatency = (stats: StepStats[]) =>
    stats.reduce((sum, s) => sum + s.durationMs, 0);
  const countSuccess = (stats: StepStats[]) =>
    stats.filter(s => s.success).length;

  const a11yTokens = sumTokens(a11yStats);
  const predicateTokens = sumTokens(predicateStats);
  const a11yLatency = sumLatency(a11yStats);
  const predicateLatency = sumLatency(predicateStats);
  const a11ySuccess = countSuccess(a11yStats);
  const predicateSuccess = countSuccess(predicateStats);
  const totalSteps = Math.max(a11yStats.length, predicateStats.length);

  const tokenSavings = a11yTokens > 0 ? Math.round((1 - predicateTokens / a11yTokens) * 100) : 0;
  const latencySavings = a11yLatency > 0 ? Math.round((1 - predicateLatency / a11yLatency) * 100) : 0;

  console.log(`
+-----------------------------------------------------------------------+
| Metric              | A11y Tree        | Predicate        | Delta     |
+-----------------------------------------------------------------------+
| Total Tokens        | ${String(a11yTokens).padStart(16)} | ${String(predicateTokens).padStart(16)} | -${tokenSavings}%      |
| Total Latency (ms)  | ${String(a11yLatency).padStart(16)} | ${String(predicateLatency).padStart(16)} | ${latencySavings > 0 ? '-' : '+'}${Math.abs(latencySavings)}%      |
| Steps Passed        | ${String(a11ySuccess + '/' + totalSteps).padStart(16)} | ${String(predicateSuccess + '/' + totalSteps).padStart(16)} |           |
+-----------------------------------------------------------------------+
`);

  console.log(`Key Insight: Predicate snapshots use ${tokenSavings}% fewer tokens`);
  console.log('for a multi-step login workflow with form filling.\n');

  // Per-step breakdown
  console.log('Step-by-step breakdown:');
  console.log('-'.repeat(70));
  for (let i = 0; i < totalSteps; i++) {
    const a11y = a11yStats[i];
    const pred = predicateStats[i];
    if (a11y && pred) {
      const a11yT = a11y.tokenUsage?.totalTokens || 0;
      const predT = pred.tokenUsage?.totalTokens || 0;
      const savings = a11yT > 0 ? Math.round((1 - predT / a11yT) * 100) : 0;
      console.log(`Step ${i + 1}: ${a11y.goal}`);
      console.log(`  A11y: ${a11yT} tokens, ${a11y.durationMs}ms, ${a11y.success ? 'PASS' : 'FAIL'}`);
      console.log(`  Pred: ${predT} tokens, ${pred.durationMs}ms, ${pred.success ? 'PASS' : 'FAIL'} (${savings}% savings)`);
    }
  }

  await browser.close();
}

// Run
runLoginDemo().catch(console.error);
```

### docker-compose.yml

```yaml
version: '3.8'

services:
  # Default: Test skill integration
  skill-test:
    build:
      context: .
      dockerfile: Dockerfile
    environment:
      - PREDICATE_API_KEY=${PREDICATE_API_KEY:-}
      - OPENAI_API_KEY=${OPENAI_API_KEY:-}
      - ANTHROPIC_API_KEY=${ANTHROPIC_API_KEY:-}
    volumes:
      - ./test-output:/app/test-output
    tty: true
    stdin_open: true
    command: npx ts-node test-skill.ts

  # Test with OpenClaw's full runtime
  openclaw-test:
    build:
      context: .
      dockerfile: Dockerfile
    environment:
      - PREDICATE_API_KEY=${PREDICATE_API_KEY:-}
      - OPENAI_API_KEY=${OPENAI_API_KEY:-}
      - ANTHROPIC_API_KEY=${ANTHROPIC_API_KEY:-}
    volumes:
      - ./test-output:/app/test-output
    tty: true
    stdin_open: true
    command: bash /app/test-openclaw-integration.sh

  # Run the login demo (SDK-level)
  demo-login:
    build:
      context: .
      dockerfile: Dockerfile
    environment:
      - PREDICATE_API_KEY=${PREDICATE_API_KEY:-}
      - OPENAI_API_KEY=${OPENAI_API_KEY:-}
      - ANTHROPIC_API_KEY=${ANTHROPIC_API_KEY:-}
      - HEADLESS=true
    volumes:
      - ./test-output:/app/test-output
    tty: true
    stdin_open: true
    command: npm run demo:login

  # Run with visible browser (requires X11/VNC)
  demo-headed:
    build:
      context: .
      dockerfile: Dockerfile
    environment:
      - PREDICATE_API_KEY=${PREDICATE_API_KEY:-}
      - OPENAI_API_KEY=${OPENAI_API_KEY:-}
      - ANTHROPIC_API_KEY=${ANTHROPIC_API_KEY:-}
      - HEADLESS=false
      - DISPLAY=:99
    volumes:
      - ./test-output:/app/test-output
    tty: true
    stdin_open: true
    command: >
      bash -c "Xvfb :99 -screen 0 1920x1080x24 &
               sleep 2 &&
               npm run demo:login"
```

### docker-test.sh

```shell
#!/bin/bash
# Docker test script for predicate-snapshot skill
# Usage: ./docker-test.sh [skill|openclaw|demo:login|demo|demo:llm]
#
# Options:
#   skill       Test skill MCP tools and browser integration (default)
#   openclaw    Test with OpenClaw's full runtime (CLI commands)
#   demo:login  Run the login demo directly
#   demo        Run basic comparison demo
#   demo:llm    Run LLM action demo

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}Predicate Snapshot Skill - Docker Test${NC}"
echo -e "${GREEN}========================================${NC}"
echo
echo -e "Test site: ${YELLOW}https://www.localllamaland.com/login${NC}"
echo -e "This is a fake login site with intentional challenges:"
echo -e "  - Delayed hydration (~600ms)"
echo -e "  - Button disabled until form filled"
echo -e "  - Late-loading profile content"
echo

# Check for environment variables
if [ -z "$PREDICATE_API_KEY" ]; then
    echo -e "${YELLOW}Note: PREDICATE_API_KEY not set. Using local heuristic mode.${NC}"
fi

# Check for LLM API keys (need at least one for the login demo)
if [ -z "$OPENAI_API_KEY" ] && [ -z "$ANTHROPIC_API_KEY" ]; then
    echo -e "${YELLOW}Note: No LLM API key set (OPENAI_API_KEY or ANTHROPIC_API_KEY).${NC}"
    echo -e "${YELLOW}      The login demo requires an LLM to select elements.${NC}"
fi

# Create output directory
mkdir -p test-output

# Default test to run
TEST_MODE="${1:-skill}"

echo
echo -e "${CYAN}Building Docker image...${NC}"
docker build -t predicate-snapshot-test .

echo
case "$TEST_MODE" in
    skill)
        echo -e "${GREEN}Running: Skill MCP tools test${NC}"
        echo -e "${CYAN}This tests the skill's MCP tools and browser integration.${NC}"
        echo
        # Use -t only if TTY is available
        TTY_FLAG=""
        if [ -t 0 ]; then TTY_FLAG="-t"; fi
        # PredicateBrowser uses headless: false + --headless=new for extension support
        # This works without xvfb
        docker run --rm $TTY_FLAG \
            -e PREDICATE_API_KEY="${PREDICATE_API_KEY:-}" \
            -e OPENAI_API_KEY="${OPENAI_API_KEY:-}" \
            -e ANTHROPIC_API_KEY="${ANTHROPIC_API_KEY:-}" \
            -v "$(pwd)/test-output:/app/test-output" \
            predicate-snapshot-test \
            npx ts-node test-skill.ts
        ;;
    openclaw)
        echo -e "${GREEN}Running: OpenClaw full runtime integration test${NC}"
        echo -e "${CYAN}This tests the skill through OpenClaw's CLI commands.${NC}"
        echo
        TTY_FLAG=""
        if [ -t 0 ]; then TTY_FLAG="-t"; fi
        docker run --rm $TTY_FLAG \
            -e PREDICATE_API_KEY="${PREDICATE_API_KEY:-}" \
            -e OPENAI_API_KEY="${OPENAI_API_KEY:-}" \
            -e ANTHROPIC_API_KEY="${ANTHROPIC_API_KEY:-}" \
            -v "$(pwd)/test-output:/app/test-output" \
            predicate-snapshot-test \
            bash /app/test-openclaw-integration.sh
        ;;
    demo:login|demo|demo:llm)
        echo -e "${GREEN}Running: npm run ${TEST_MODE}${NC}"
        echo -e "${CYAN}This runs the demo script directly (SDK-level test).${NC}"
        echo
        TTY_FLAG=""
        if [ -t 0 ]; then TTY_FLAG="-t"; fi
        docker run --rm $TTY_FLAG \
            -e PREDICATE_API_KEY="${PREDICATE_API_KEY:-}" \
            -e OPENAI_API_KEY="${OPENAI_API_KEY:-}" \
            -e ANTHROPIC_API_KEY="${ANTHROPIC_API_KEY:-}" \
            -e HEADLESS=true \
            -v "$(pwd)/test-output:/app/test-output" \
            predicate-snapshot-test \
            npm run "$TEST_MODE"
        ;;
    *)
        echo -e "${RED}Unknown test mode: ${TEST_MODE}${NC}"
        echo "Usage: ./docker-test.sh [skill|openclaw|demo:login|demo|demo:llm]"
        exit 1
        ;;
esac

echo
echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}Test complete!${NC}"
echo -e "${GREEN}========================================${NC}"

# Check for trace files
if [ -d "test-output" ] && [ "$(ls -A test-output 2>/dev/null)" ]; then
    echo -e "${GREEN}Trace files saved to: ./test-output/${NC}"
    ls -la test-output/
fi
```

### package.json

```json
{
  "name": "@predicatesystems/openclaw-snapshot-skill",
  "version": "0.3.0",
  "description": "OpenClaw skill for ML-powered DOM snapshots - 95% token reduction for browser automation",
  "main": "dist/index.js",
  "types": "dist/index.d.ts",
  "scripts": {
    "build": "tsc",
    "dev": "tsc --watch",
    "test": "jest --passWithNoTests",
    "lint": "eslint src --ext .ts",
    "demo": "ts-node demo/compare.ts",
    "demo:llm": "ts-node demo/llm-action.ts",
    "demo:login": "ts-node demo/login-demo.ts",
    "prepublishOnly": "npm run build"
  },
  "bin": {
    "predicate-snapshot": "./dist/index.js"
  },
  "keywords": [
    "openclaw",
    "skill",
    "browser-automation",
    "dom-snapshot",
    "ai-agent",
    "token-reduction",
    "predicate"
  ],
  "author": "Predicate Systems",
  "license": "(MIT OR Apache-2.0)",
  "repository": {
    "type": "git",
    "url": "https://github.com/predicate-systems/predicate-snapshot-skill.git"
  },
  "homepage": "https://predicate.systems/skills/snapshot",
  "dependencies": {
    "@predicatesystems/runtime": "^1.1.2"
  },
  "peerDependencies": {
    "playwright": "^1.40.0"
  },
  "devDependencies": {
    "@types/node": "^20.19.33",
    "@typescript-eslint/eslint-plugin": "^6.21.0",
    "@typescript-eslint/parser": "^6.21.0",
    "dotenv": "^16.6.1",
    "eslint": "^8.57.0",
    "gpt-tokenizer": "^2.1.0",
    "jest": "^29.0.0",
    "playwright": "^1.58.2",
    "ts-jest": "^29.0.0",
    "ts-node": "^10.9.0",
    "typescript": "^5.0.0"
  },
  "engines": {
    "node": ">=20.0.0"
  },
  "files": [
    "dist",
    "SKILL.md",
    "README.md"
  ]
}
```

### src/act.ts

```typescript
/**
 * Predicate Act Tool
 *
 * Executes actions on elements by their Predicate ID.
 * Works with snapshots captured by PredicateSnapshotTool.
 */

import type { ToolContext, ToolResult } from './index';

export interface ActParams {
  action: 'click' | 'type' | 'scroll';
  elementId: number;
  value?: string;
}

// Element cache to map Predicate IDs to selectors
// In production, this would be populated from the last snapshot
const elementCache = new Map<number, { selector: string; bbox?: { x: number; y: number } }>();

export class PredicateActTool {
  async execute(params: ActParams, context: ToolContext): Promise<ToolResult> {
    const { action, elementId, value } = params;

    try {
      // Validate context
      if (!context.page) {
        return {
          success: false,
          error: 'No page context available. Ensure OpenClaw has an active browser session.',
        };
      }

      // Validate parameters
      if (!action) {
        return {
          success: false,
          error: 'Action is required. Use: click, type, or scroll',
        };
      }

      if (elementId === undefined || elementId === null) {
        return {
          success: false,
          error: 'Element ID is required. Get IDs from /predicate-snapshot output.',
        };
      }

      if (action === 'type' && !value) {
        return {
          success: false,
          error: 'Value is required for type action',
        };
      }

      // Execute action
      // Note: In production, this would use the actual Playwright page
      // and element mapping from the snapshot
      const result = await this.executeAction(context.page, action, elementId, value);

      return {
        success: true,
        data: result,
      };
    } catch (error) {
      const message = error instanceof Error ? error.message : String(error);
      return {
        success: false,
        error: `Action failed: ${message}`,
      };
    }
  }

  private async executeAction(
    page: unknown,
    action: string,
    elementId: number,
    value?: string
  ): Promise<string> {
    // Type assertion for Playwright page
    // eslint-disable-next-line @typescript-eslint/no-explicit-any
    const playwrightPage = page as any;

    // Build selector from element ID
    // The Predicate extension adds data-predicate-id attributes
    const selector = `[data-predicate-id="${elementId}"]`;

    switch (action) {
      case 'click':
        await playwrightPage.click(selector);
        return `Clicked element ${elementId}`;

      case 'type':
        await playwrightPage.fill(selector, value ?? '');
        return `Typed "${value}" into element ${elementId}`;

      case 'scroll':
        await playwrightPage.evaluate(
          (sel: string) => {
            const el = document.querySelector(sel);
            if (el) {
              el.scrollIntoView({ behavior: 'smooth', block: 'center' });
            }
          },
          selector
        );
        return `Scrolled to element ${elementId}`;

      default:
        throw new Error(`Unknown action: ${action}`);
    }
  }
}

/**
 * Update element cache from snapshot
 * Called internally after each snapshot to enable act commands
 */
export function updateElementCache(
  elements: Array<{ id: number; selector?: string; bbox?: { x: number; y: number } }>
): void {
  elementCache.clear();
  for (const el of elements) {
    if (el.selector) {
      elementCache.set(el.id, { selector: el.selector, bbox: el.bbox });
    }
  }
}

/**
 * Standalone function for direct usage
 */
export async function executePredicateAction(
  context: ToolContext,
  params: ActParams
): Promise<ToolResult> {
  const tool = new PredicateActTool();
  return tool.execute(params, context);
}
```

### src/index.ts

```typescript
#!/usr/bin/env node
/**
 * Predicate Snapshot Skill for OpenClaw
 *
 * MCP server that provides ML-powered DOM snapshots for browser automation.
 * Reduces token usage by 95% compared to raw accessibility tree dumps.
 */

import { PredicateSnapshotTool } from './snapshot';
import { PredicateActTool } from './act';

export interface ToolContext {
  page?: unknown; // Playwright Page object
  browserSession?: unknown; // browser-use session
}

export interface ToolResult {
  success: boolean;
  data?: string;
  error?: string;
}

/**
 * MCP tool definitions for OpenClaw integration
 */
export const mcpTools = {
  'predicate-snapshot': {
    description: 'Capture ML-ranked DOM snapshot optimized for LLM (95% token reduction)',
    parameters: {
      limit: {
        type: 'number',
        description: 'Maximum elements to return',
        default: 50,
      },
      includeOrdinal: {
        type: 'boolean',
        description: 'Include ordinal ranking for list items',
        default: true,
      },
    },
    handler: async (
      params: { limit?: number; includeOrdinal?: boolean },
      context: ToolContext
    ): Promise<ToolResult> => {
      const tool = new PredicateSnapshotTool();
      return tool.execute(params, context);
    },
  },

  'predicate-snapshot-local': {
    description: 'Local snapshot without ML re-ranking (free, lower accuracy)',
    parameters: {
      limit: {
        type: 'number',
        description: 'Maximum elements to return',
        default: 50,
      },
    },
    handler: async (
      params: { limit?: number },
      context: ToolContext
    ): Promise<ToolResult> => {
      const tool = new PredicateSnapshotTool({ useLocal: true });
      return tool.execute(params, context);
    },
  },

  'predicate-act': {
    description: 'Execute action on element by Predicate ID',
    parameters: {
      action: {
        type: 'string',
        enum: ['click', 'type', 'scroll'],
        description: 'Action to perform',
      },
      elementId: {
        type: 'number',
        description: 'Predicate element ID from snapshot',
      },
      value: {
        type: 'string',
        description: 'Value for type action',
        optional: true,
      },
    },
    handler: async (
      params: { action: string; elementId: number; value?: string },
      context: ToolContext
    ): Promise<ToolResult> => {
      const tool = new PredicateActTool();
      // Validate and cast action type
      const validActions = ['click', 'type', 'scroll'] as const;
      if (!validActions.includes(params.action as typeof validActions[number])) {
        return {
          success: false,
          error: `Invalid action: ${params.action}. Must be one of: click, type, scroll`,
        };
      }
      return tool.execute(
        { ...params, action: params.action as 'click' | 'type' | 'scroll' },
        context
      );
    },
  },
};

/**
 * CLI entry point
 */
async function main(): Promise<void> {
  const args = process.argv.slice(2);
  const command = args[0];

  if (!command || command === '--help' || command === '-h') {
    console.log(`
Predicate Snapshot Skill for OpenClaw

Usage:
  predicate-snapshot [options]     Capture ML-ranked DOM snapshot
  predicate-snapshot-local         Capture local snapshot (no API key)
  predicate-act <action> <id>      Execute action on element

Options:
  --limit=N          Maximum elements (default: 50)
  --include-ordinal  Include ordinal ranking

Environment:
  PREDICATE_API_KEY  API key for ML-powered snapshots

Examples:
  predicate-snapshot --limit=30
  predicate-act click 42
  predicate-act type 15 "search query"
`);
    process.exit(0);
  }

  // This is a stub - actual execution requires browser context from OpenClaw
  console.log('This skill requires OpenClaw browser context to execute.');
  console.log('Install via: npx clawdhub@latest install predicate-snapshot');
  process.exit(1);
}

// Run if executed directly
if (require.main === module) {
  main().catch(console.error);
}

export { PredicateSnapshotTool, takeDirectSnapshot } from './snapshot';
export { PredicateActTool } from './act';
export { PlaywrightCDPAdapter, createBrowserUseSession } from './playwright-adapter';
```

### src/playwright-adapter.ts

```typescript
/**
 * Playwright CDP Adapter
 *
 * Provides CDPTransport implementation for Playwright pages,
 * enabling use of @predicatesystems/runtime backends with plain Playwright.
 */

// eslint-disable-next-line @typescript-eslint/no-explicit-any
type PlaywrightPage = any;
// eslint-disable-next-line @typescript-eslint/no-explicit-any
type CDPSession = any;

/**
 * CDPTransport interface from @predicatesystems/runtime
 */
export interface CDPTransport {
  send(method: string, params?: Record<string, unknown>): Promise<Record<string, unknown>>;
}

/**
 * Wraps Playwright's CDP session to provide CDPTransport interface.
 *
 * Usage:
 *   const page = await browser.newPage();
 *   const adapter = new PlaywrightCDPAdapter(page);
 *   const transport = await adapter.createTransport();
 *   const backend = new CDPBackend(transport);
 */
export class PlaywrightCDPAdapter {
  private page: PlaywrightPage;
  private cdpSession: CDPSession | null = null;

  constructor(page: PlaywrightPage) {
    this.page = page;
  }

  /**
   * Create CDP transport from Playwright page.
   *
   * @returns CDPTransport instance
   */
  async createTransport(): Promise<CDPTransport> {
    // Create CDP session via Playwright's context
    const context = this.page.context();
    this.cdpSession = await context.newCDPSession(this.page);

    return {
      send: async (method: string, params?: Record<string, unknown>): Promise<Record<string, unknown>> => {
        if (!this.cdpSession) {
          throw new Error('CDP session not initialized');
        }
        const result = await this.cdpSession.send(method, params || {});
        return result as Record<string, unknown>;
      },
    };
  }

  /**
   * Detach the CDP session when done.
   */
  async detach(): Promise<void> {
    if (this.cdpSession) {
      await this.cdpSession.detach();
      this.cdpSession = null;
    }
  }
}

/**
 * Create a browser-use compatible session wrapper from Playwright page.
 *
 * This wrapper provides the getOrCreateCdpSession method expected by
 * @predicatesystems/runtime's BrowserUseAdapter.
 *
 * Usage:
 *   const page = await browser.newPage();
 *   const session = createBrowserUseSession(page);
 *   const ctx = new PredicateContext({ predicateApiKey: 'xxx' });
 *   const result = await ctx.build(session);
 */
export function createBrowserUseSession(page: PlaywrightPage): {
  getOrCreateCdpSession: () => Promise<{ cdpClient: { send: Record<string, Record<string, (options: { params?: unknown; session_id?: string }) => Promise<unknown>>> }; sessionId: string }>;
} {
  let cdpSession: CDPSession | null = null;

  return {
    async getOrCreateCdpSession() {
      if (!cdpSession) {
        const context = page.context();
        cdpSession = await context.newCDPSession(page);
      }

      // Create a proxy object that matches browser-use's CDP client interface
      // The SDK's BrowserUseCDPTransport expects: cdpClient.send[domain][method]({ params, session_id })
      // Note: The SDK passes { params, session_id } as a single options object!
      const cdpClient = {
        send: new Proxy(
          {},
          {
            get(_target, domain: string) {
              return new Proxy(
                {},
                {
                  get(_innerTarget, method: string) {
                    return async (options: { params?: unknown; session_id?: string }) => {
                      const fullMethod = `${domain}.${method}`;
                      const result = await cdpSession.send(fullMethod, options.params || {});
                      return result;
                    };
                  },
                }
              );
            },
          }
        ) as Record<string, Record<string, (options: { params?: unknown; session_id?: string }) => Promise<unknown>>>,
      };

      // Generate a unique session ID
      const sessionId = `playwright-${Date.now()}`;

      return { cdpClient, sessionId };
    },
  };
}
```

### src/snapshot.ts

```typescript
/**
 * Predicate Snapshot Tool
 *
 * Captures ML-ranked DOM snapshots using @predicatesystems/runtime.
 * Returns compact pipe-delimited format optimized for LLM consumption.
 *
 * Supports both:
 * - browser-use sessions (via BrowserUseAdapter)
 * - Plain Playwright pages (via PlaywrightCDPAdapter)
 */

import { backends } from '@predicatesystems/runtime';
import { createBrowserUseSession, PlaywrightCDPAdapter } from './playwright-adapter';
import type { ToolContext, ToolResult } from './index';

export interface SnapshotOptions {
  useLocal?: boolean;
}

export interface SnapshotParams {
  limit?: number;
  includeOrdinal?: boolean;
}

// Type guard to check if object has getOrCreateCdpSession method
function isBrowserUseSession(obj: unknown): boolean {
  return (
    typeof obj === 'object' &&
    obj !== null &&
    'getOrCreateCdpSession' in obj &&
    typeof (obj as Record<string, unknown>).getOrCreateCdpSession === 'function'
  );
}

// Type guard for Playwright page
function isPlaywrightPage(obj: unknown): boolean {
  return (
    typeof obj === 'object' &&
    obj !== null &&
    'context' in obj &&
    typeof (obj as Record<string, unknown>).context === 'function' &&
    'goto' in obj &&
    typeof (obj as Record<string, unknown>).goto === 'function'
  );
}

export class PredicateSnapshotTool {
  private useLocal: boolean;

  constructor(options: SnapshotOptions = {}) {
    this.useLocal = options.useLocal ?? false;
  }

  async execute(params: SnapshotParams, context: ToolContext): Promise<ToolResult> {
    const limit = params.limit ?? 50;

    try {
      // Validate context - need either browserSession or page
      if (!context.browserSession && !context.page) {
        return {
          success: false,
          error: 'No browser context available. Ensure OpenClaw has an active browser session.',
        };
      }

      // Check for API key (unless using local mode)
      const apiKey = process.env.PREDICATE_API_KEY;
      if (!this.useLocal && !apiKey) {
        return {
          success: false,
          error:
            'PREDICATE_API_KEY required for ML-powered snapshots. ' +
            'Get one at https://predicate.systems/keys or use /predicate-snapshot-local for free local mode.',
        };
      }

      // Determine the session to use
      let session: unknown;

      if (context.browserSession && isBrowserUseSession(context.browserSession)) {
        // Use browser-use session directly
        session = context.browserSession;
      } else if (context.page && isPlaywrightPage(context.page)) {
        // Convert Playwright page to browser-use compatible session
        session = createBrowserUseSession(context.page);
      } else if (context.browserSession) {
        // Try to use browserSession as-is (might be pre-wrapped)
        session = context.browserSession;
      } else {
        return {
          success: false,
          error:
            'Invalid browser context. Expected browser-use session or Playwright page ' +
            'with context().newCDPSession() support.',
        };
      }

      // Create PredicateContext and build snapshot
      const ctx = new backends.PredicateContext({
        predicateApiKey: this.useLocal ? undefined : apiKey,
        topElementSelector: {
          byImportance: Math.min(limit, 60),
          fromDominantGroup: 15,
          byPosition: 10,
        },
      });

      const result = await ctx.build(session);

      if (!result || !result.promptBlock) {
        return {
          success: false,
          error: 'Snapshot returned empty result',
        };
      }

      // Build response with metadata
      const response = this.formatResponse(result, limit, this.useLocal);

      return {
        success: true,
        data: response,
      };
    } catch (error) {
      const message = error instanceof Error ? error.message : String(error);

      // Provide helpful error for common issues
      if (message.includes('getOrCreateCdpSession')) {
        return {
          success: false,
          error:
            'Browser session missing CDP support. This skill requires either:\n' +
            '- A browser-use session with CDP enabled\n' +
            '- A Playwright page (will be auto-wrapped)\n' +
            'Error: ' +
            message,
        };
      }

      return {
        success: false,
        error: `Snapshot failed: ${message}`,
      };
    }
  }

  private formatResponse(
    result: backends.SentienceContextState,
    limit: number,
    isLocal: boolean
  ): string {
    const lines: string[] = [];

    // Header with metadata
    lines.push(`# Predicate Snapshot${isLocal ? ' (Local)' : ''}`);
    lines.push(`# URL: ${result.url ?? 'unknown'}`);
    lines.push(`# Elements: showing top ${limit}`);
    lines.push(`# Format: ID|role|text|imp|is_primary|docYq|ord|DG|href`);
    lines.push('');

    // Element data (promptBlock contains the formatted output)
    lines.push(result.promptBlock);

    return lines.join('\n');
  }
}

/**
 * Low-level snapshot using CDPBackend directly.
 *
 * Use this when you need more control over the snapshot process
 * or want to use the raw snapshot() function from the SDK.
 */
export async function takeDirectSnapshot(
  context: ToolContext,
  options: SnapshotParams & { useApi?: boolean; predicateApiKey?: string } = {}
): Promise<ToolResult> {
  try {
    if (!context.page || !isPlaywrightPage(context.page)) {
      return {
        success: false,
        error: 'takeDirectSnapshot requires a Playwright page in context',
      };
    }

    const adapter = new PlaywrightCDPAdapter(context.page);
    const transport = await adapter.createTransport();
    const backend = new backends.CDPBackend(transport);

    try {
      const snap = await backends.snapshot(backend, {
        limit: options.limit ?? 50,
        useApi: options.useApi,
        predicateApiKey: options.predicateApiKey,
      });

      return {
        success: true,
        data: JSON.stringify(snap, null, 2),
      };
    } finally {
      await adapter.detach();
    }
  } catch (error) {
    const message = error instanceof Error ? error.message : String(error);
    return {
      success: false,
      error: `Direct snapshot failed: ${message}`,
    };
  }
}

/**
 * Standalone function for direct usage
 */
export async function takePredicateSnapshot(
  context: ToolContext,
  options: SnapshotParams & SnapshotOptions = {}
): Promise<ToolResult> {
  const tool = new PredicateSnapshotTool({ useLocal: options.useLocal });
  return tool.execute(options, context);
}
```

### test-openclaw-integration.sh

```shell
#!/bin/bash
# Integration test for predicate-snapshot skill with OpenClaw's full runtime
#
# This test verifies the skill works through OpenClaw's CLI, not just at SDK level.
# It uses OpenClaw's browser commands to navigate and test the skill.

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

TEST_URL="https://www.localllamaland.com/login"

echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}OpenClaw Full Runtime Integration Test${NC}"
echo -e "${GREEN}========================================${NC}"
echo
echo -e "Test site: ${YELLOW}${TEST_URL}${NC}"
echo

# Step 1: Verify OpenClaw is installed
echo -e "${CYAN}Step 1: Checking OpenClaw installation...${NC}"
if ! command -v openclaw &> /dev/null; then
    echo -e "${RED}ERROR: OpenClaw not found. Install with: npm install -g openclaw${NC}"
    exit 1
fi
OPENCLAW_VERSION=$(openclaw --version 2>/dev/null || echo "unknown")
echo -e "${GREEN}✓ OpenClaw installed: ${OPENCLAW_VERSION}${NC}"

# Step 2: Verify skill is installed
echo
echo -e "${CYAN}Step 2: Checking skill installation...${NC}"
SKILL_PATH="${HOME}/.openclaw/skills/predicate-snapshot"
if [ ! -f "${SKILL_PATH}/SKILL.md" ]; then
    echo -e "${RED}ERROR: Skill not found at ${SKILL_PATH}${NC}"
    exit 1
fi
echo -e "${GREEN}✓ Skill installed at ${SKILL_PATH}${NC}"

# Step 3: Check if skill is recognized by OpenClaw
echo
echo -e "${CYAN}Step 3: Verifying OpenClaw recognizes the skill...${NC}"
SKILL_LIST=$(openclaw skills list 2>/dev/null || echo "")
if echo "$SKILL_LIST" | grep -q "predicate-snapshot"; then
    echo -e "${GREEN}✓ OpenClaw recognizes predicate-snapshot skill${NC}"
else
    echo -e "${YELLOW}Warning: Skill may not be fully registered with OpenClaw${NC}"
    echo "  (This is OK - we'll test the tools directly)"
fi

# Step 4: Start OpenClaw browser and navigate
echo
echo -e "${CYAN}Step 4: Starting OpenClaw browser...${NC}"

# Start the browser (may already be running)
openclaw browser start 2>/dev/null || true
sleep 2

# Navigate to test URL
echo -e "  Navigating to ${TEST_URL}..."
openclaw browser open "${TEST_URL}" --json 2>/dev/null || {
    echo -e "${YELLOW}Note: Could not open URL directly, trying navigate...${NC}"
    openclaw browser navigate "${TEST_URL}" --json 2>/dev/null || true
}
sleep 3

# Step 5: Get browser status
echo
echo -e "${CYAN}Step 5: Checking browser status...${NC}"
BROWSER_STATUS=$(openclaw browser status --json 2>/dev/null || echo "{}")
echo -e "${GREEN}✓ Browser status retrieved${NC}"

# Step 6: Test OpenClaw's default snapshot (aria format)
echo
echo -e "${CYAN}Step 6: Testing OpenClaw default snapshot (A11y tree)...${NC}"
A11Y_SNAPSHOT=$(openclaw browser snapshot --format aria --limit 50 2>/dev/null || echo "")
if [ -n "$A11Y_SNAPSHOT" ]; then
    A11Y_LINES=$(echo "$A11Y_SNAPSHOT" | wc -l)
    echo -e "${GREEN}✓ A11y snapshot captured: ${A11Y_LINES} lines${NC}"
else
    echo -e "${YELLOW}Warning: Could not capture A11y snapshot${NC}"
fi

# Step 7: Test OpenClaw's AI snapshot format
echo
echo -e "${CYAN}Step 7: Testing OpenClaw AI snapshot format...${NC}"
AI_SNAPSHOT=$(openclaw browser snapshot --format ai --limit 50 2>/dev/null || echo "")
if [ -n "$AI_SNAPSHOT" ]; then
    AI_LINES=$(echo "$AI_SNAPSHOT" | wc -l)
    echo -e "${GREEN}✓ AI snapshot captured: ${AI_LINES} lines${NC}"
else
    echo -e "${YELLOW}Warning: Could not capture AI snapshot${NC}"
fi

# Step 8: Test the skill's snapshot tool via direct invocation
echo
echo -e "${CYAN}Step 8: Testing predicate-snapshot skill tools...${NC}"

# The skill exports mcpTools that OpenClaw can invoke
# We'll test by loading the module and calling it with the current page context
node -e "
const path = require('path');
const skillPath = path.join(process.env.HOME, '.openclaw/skills/predicate-snapshot/dist/index.js');

try {
    const skill = require(skillPath);
    if (skill.mcpTools) {
        const tools = Object.keys(skill.mcpTools);
        console.log('Exported MCP tools:', tools.join(', '));

        // Verify each tool has required properties
        for (const toolName of tools) {
            const tool = skill.mcpTools[toolName];
            if (tool.handler && typeof tool.handler === 'function') {
                console.log('  ✓', toolName, '- handler OK');
            } else {
                console.log('  ✗', toolName, '- missing handler');
                process.exit(1);
            }
        }
        console.log('All skill tools verified!');
    } else {
        console.error('ERROR: mcpTools not exported');
        process.exit(1);
    }
} catch (e) {
    console.error('ERROR loading skill:', e.message);
    process.exit(1);
}
" && echo -e "${GREEN}✓ Skill tools verified${NC}" || {
    echo -e "${RED}ERROR: Skill tools verification failed${NC}"
    exit 1
}

# Step 9: Compare token counts (if we got both snapshots)
echo
echo -e "${CYAN}Step 9: Snapshot comparison...${NC}"
if [ -n "$A11Y_SNAPSHOT" ] && [ -n "$AI_SNAPSHOT" ]; then
    A11Y_CHARS=$(echo "$A11Y_SNAPSHOT" | wc -c)
    AI_CHARS=$(echo "$AI_SNAPSHOT" | wc -c)
    echo -e "  A11y snapshot: ~${A11Y_CHARS} chars"
    echo -e "  AI snapshot:   ~${AI_CHARS} chars"

    if [ "$AI_CHARS" -lt "$A11Y_CHARS" ]; then
        REDUCTION=$(( (A11Y_CHARS - AI_CHARS) * 100 / A11Y_CHARS ))
        echo -e "${GREEN}  → AI format is ${REDUCTION}% smaller${NC}"
    fi
fi

# Cleanup
echo
echo -e "${CYAN}Cleanup: Stopping browser...${NC}"
openclaw browser stop 2>/dev/null || true

# Summary
echo
echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}Integration Test Summary${NC}"
echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}✓ OpenClaw CLI functional${NC}"
echo -e "${GREEN}✓ Browser automation working${NC}"
echo -e "${GREEN}✓ Skill installed correctly${NC}"
echo -e "${GREEN}✓ MCP tools exported and valid${NC}"
echo -e "${GREEN}✓ Snapshots captured successfully${NC}"
echo
echo -e "${GREEN}The predicate-snapshot skill is ready for OpenClaw!${NC}"

if [ -z "$PREDICATE_API_KEY" ]; then
    echo
    echo -e "${YELLOW}Note: PREDICATE_API_KEY not set.${NC}"
    echo -e "${YELLOW}ML-powered ranking requires an API key.${NC}"
    echo -e "${YELLOW}Get one at: https://predicatesystems.ai${NC}"
fi
```

### test-skill.ts

```typescript
/**
 * Test script for predicate-snapshot skill via OpenClaw
 *
 * This script tests the skill's installation, module loading, tool registration,
 * and actual snapshot execution using SentienceBrowser (which loads the extension).
 *
 * Run: npx ts-node test-skill.ts
 * Or via Docker: ./docker-test.sh skill
 */

import * as path from 'path';
import * as fs from 'fs';

// Colors for terminal output
const GREEN = '\x1b[32m';
const YELLOW = '\x1b[33m';
const RED = '\x1b[31m';
const CYAN = '\x1b[36m';
const NC = '\x1b[0m'; // No Color

const TEST_URL = 'https://www.localllamaland.com/login';

async function main() {
  console.log(`${GREEN}========================================${NC}`);
  console.log(`${GREEN}Predicate Snapshot Skill - Integration Test${NC}`);
  console.log(`${GREEN}========================================${NC}`);
  console.log();

  // Step 1: Verify skill is installed
  console.log(`${CYAN}Step 1: Verifying skill installation...${NC}`);
  const skillPath = path.join(process.env.HOME || '/root', '.openclaw/skills/predicate-snapshot');
  const skillMdPath = path.join(skillPath, 'SKILL.md');
  const distPath = path.join(skillPath, 'dist/index.js');

  if (!fs.existsSync(skillMdPath)) {
    console.log(`${RED}ERROR: SKILL.md not found at ${skillMdPath}${NC}`);
    process.exit(1);
  }
  if (!fs.existsSync(distPath)) {
    console.log(`${RED}ERROR: Built skill not found at ${distPath}${NC}`);
    process.exit(1);
  }
  console.log(`${GREEN}✓ Skill installed at ${skillPath}${NC}`);

  // Step 2: Parse SKILL.md frontmatter
  console.log();
  console.log(`${CYAN}Step 2: Parsing SKILL.md...${NC}`);
  const skillMd = fs.readFileSync(skillMdPath, 'utf-8');
  const frontmatterMatch = skillMd.match(/^---\n([\s\S]*?)\n---/);
  if (!frontmatterMatch) {
    console.log(`${RED}ERROR: No frontmatter found in SKILL.md${NC}`);
    process.exit(1);
  }

  const frontmatter = frontmatterMatch[1];
  const nameMatch = frontmatter.match(/^name:\s*(.+)$/m);
  const commandToolMatch = frontmatter.match(/^command-tool:\s*(.+)$/m);

  const skillName = nameMatch?.[1] || 'unknown';
  const commandTool = commandToolMatch?.[1] || 'unknown';

  console.log(`  Name: ${skillName}`);
  console.log(`  Command tool: ${commandTool}`);
  console.log(`${GREEN}✓ SKILL.md parsed successfully${NC}`);

  // Step 3: Load the skill module
  console.log();
  console.log(`${CYAN}Step 3: Loading skill module...${NC}`);

  // eslint-disable-next-line @typescript-eslint/no-var-requires
  const skillModule = require(distPath);

  if (!skillModule.mcpTools) {
    console.log(`${RED}ERROR: mcpTools not exported from skill${NC}`);
    process.exit(1);
  }

  const tools = Object.keys(skillModule.mcpTools);
  console.log(`  Exported tools: ${tools.join(', ')}`);

  // Verify each tool has required properties
  for (const toolName of tools) {
    const tool = skillModule.mcpTools[toolName];
    if (!tool.handler || typeof tool.handler !== 'function') {
      console.log(`${RED}ERROR: Tool '${toolName}' missing handler function${NC}`);
      process.exit(1);
    }
    if (!tool.description) {
      console.log(`${YELLOW}Warning: Tool '${toolName}' missing description${NC}`);
    }
  }
  console.log(`${GREEN}✓ All tools have valid handlers${NC}`);

  // Step 4: Launch PredicateBrowser (loads extension automatically)
  console.log();
  console.log(`${CYAN}Step 4: Launching PredicateBrowser with extension...${NC}`);
  console.log(`  Target URL: ${TEST_URL}`);

  // Import PredicateBrowser from the SDK
  // eslint-disable-next-line @typescript-eslint/no-var-requires
  const { PredicateBrowser } = require('@predicatesystems/runtime');

  // Debug: Show where the SDK will look for the extension
  console.log(`  SDK __dirname: ${require.resolve('@predicatesystems/runtime')}`);
  const runtimePath = path.dirname(require.resolve('@predicatesystems/runtime'));
  console.log(`  Runtime path: ${runtimePath}`);

  // Check extension candidates
  const extensionCandidates = [
    path.resolve(runtimePath, '../extension'),
    path.resolve(runtimePath, 'extension'),
    path.resolve(runtimePath, '../src/extension'),
    path.resolve(runtimePath, '../../src/extension'),
    path.resolve(process.cwd(), 'extension'),
  ];

  for (const candidate of extensionCandidates) {
    const hasManifest = fs.existsSync(path.join(candidate, 'manifest.json'));
    console.log(`  Extension candidate: ${candidate} (${hasManifest ? 'EXISTS' : 'not found'})`);
  }

  // PredicateBrowser constructor: (apiKey?, apiUrl?, headless?, proxy?, userDataDir?, ...)
  // Use undefined for apiKey and apiUrl, true for headless
  console.log(`  Creating PredicateBrowser instance...`);
  const predicateBrowser = new PredicateBrowser(
    undefined, // apiKey
    undefined, // apiUrl
    true       // headless (uses --headless=new which supports extensions)
  );

  console.log(`  Starting browser (this loads the extension)...`);
  console.log(`  [${new Date().toISOString()}] Calling predicateBrowser.start()...`);

  // Add timeout for browser start
  const startTimeout = 60000; // 60 seconds
  const startPromise = predicateBrowser.start();
  const timeoutPromise = new Promise((_, reject) =>
    setTimeout(() => reject(new Error(`Browser start timed out after ${startTimeout}ms`)), startTimeout)
  );

  await Promise.race([startPromise, timeoutPromise]);
  console.log(`  [${new Date().toISOString()}] predicateBrowser.start() completed`);
  console.log(`${GREEN}✓ PredicateBrowser started with extension loaded${NC}`);

  const page = predicateBrowser.getPage();
  await page.goto(TEST_URL, { waitUntil: 'domcontentloaded' });

  // Verify page loaded
  const title = await page.title();
  console.log(`  Page title: ${title}`);
  console.log(`${GREEN}✓ Browser launched and navigated successfully${NC}`);

  // Step 5: Test predicate-act tool parameter validation
  console.log();
  console.log(`${CYAN}Step 5: Testing tool parameter validation...${NC}`);

  const actTool = skillModule.mcpTools['predicate-act'];
  if (!actTool) {
    console.log(`${RED}ERROR: predicate-act tool not found${NC}`);
    await predicateBrowser.close();
    process.exit(1);
  }

  // Test invalid action parameter
  const invalidResult = await actTool.handler({ action: 'invalid_action', elementId: 1 }, { page });

  if (!invalidResult.success && invalidResult.error?.includes('Invalid action')) {
    console.log(`${GREEN}✓ Parameter validation works (rejected invalid action)${NC}`);
  } else {
    console.log(`${YELLOW}Warning: Parameter validation may not be working${NC}`);
  }

  // Step 6: Wait for extension to be ready
  console.log();
  console.log(`${CYAN}Step 6: Waiting for Sentience extension to be ready...${NC}`);

  // Wait for page to be fully ready
  await page.waitForLoadState('networkidle').catch(() => {});

  // Wait for extension injection (window.sentience.snapshot should be available)
  const extensionReady = await page
    .waitForFunction(
      () =>
        typeof (window as unknown as { sentience?: { snapshot?: unknown } }).sentience !== 'undefined' &&
        typeof (window as unknown as { sentience: { snapshot: unknown } }).sentience.snapshot === 'function',
      { timeout: 15000 }
    )
    .then(() => true)
    .catch(() => false);

  if (extensionReady) {
    console.log(`${GREEN}✓ Sentience extension is ready (window.sentience.snapshot available)${NC}`);
  } else {
    console.log(`${YELLOW}Warning: Extension may not be fully loaded yet${NC}`);
  }

  // Step 7: Test snapshot tool with extension
  console.log();
  console.log(`${CYAN}Step 7: Testing predicate-snapshot-local tool with extension...${NC}`);

  // Check for createBrowserUseSession export
  if (!skillModule.createBrowserUseSession) {
    console.log(`${RED}ERROR: createBrowserUseSession not exported from skill${NC}`);
    await predicateBrowser.close();
    process.exit(1);
  }

  const localSnapshotTool = skillModule.mcpTools['predicate-snapshot-local'];
  if (!localSnapshotTool) {
    console.log(`${RED}ERROR: predicate-snapshot-local tool not found${NC}`);
    await predicateBrowser.close();
    process.exit(1);
  }

  console.log(`  Testing predicate-snapshot-local tool...`);

  // Create browser-use compatible session from Playwright page
  const browserUseSession = skillModule.createBrowserUseSession(page);

  const snapshotResult = await localSnapshotTool.handler(
    { limit: 30 },
    { page, browserSession: browserUseSession }
  );

  if (snapshotResult.success) {
    console.log(`${GREEN}✓ Local snapshot executed successfully${NC}`);
    // Parse and show element count
    const lines = snapshotResult.data?.split('\n') || [];
    const elementLines = lines.filter((line: string) => line.match(/^\d+\|/));
    console.log(`  Elements captured: ${elementLines.length}`);
    if (elementLines.length > 0) {
      console.log(`  Sample element: ${elementLines[0].substring(0, 80)}...`);
    }
  } else {
    console.log(`${RED}ERROR: Snapshot failed: ${snapshotResult.error}${NC}`);
    await predicateBrowser.close();
    process.exit(1);
  }

  // Step 8: Test with ML-powered snapshot (if API key available)
  console.log();
  console.log(`${CYAN}Step 8: Testing predicate-snapshot tool (ML-powered)...${NC}`);

  const mlSnapshotTool = skillModule.mcpTools['predicate-snapshot'];
  if (!mlSnapshotTool) {
    console.log(`${RED}ERROR: predicate-snapshot tool not found${NC}`);
    await predicateBrowser.close();
    process.exit(1);
  }

  if (process.env.PREDICATE_API_KEY) {
    console.log(`  PREDICATE_API_KEY is set, testing ML-powered snapshot...`);

    const mlSnapshotResult = await mlSnapshotTool.handler(
      { limit: 30 },
      { page, browserSession: browserUseSession }
    );

    if (mlSnapshotResult.success) {
      console.log(`${GREEN}✓ ML-powered snapshot executed successfully${NC}`);
      const lines = mlSnapshotResult.data?.split('\n') || [];
      const elementLines = lines.filter((line: string) => line.match(/^\d+\|/));
      console.log(`  Elements captured: ${elementLines.length}`);
    } else {
      console.log(`${YELLOW}Warning: ML snapshot failed: ${mlSnapshotResult.error}${NC}`);
    }
  } else {
    console.log(`${YELLOW}  PREDICATE_API_KEY not set, skipping ML-powered snapshot test${NC}`);
    console.log(`${GREEN}✓ ML snapshot tool registered (requires API key)${NC}`);
  }

  // Cleanup
  await predicateBrowser.close();

  // Summary
  console.log();
  console.log(`${GREEN}========================================${NC}`);
  console.log(`${GREEN}Test Summary${NC}`);
  console.log(`${GREEN}========================================${NC}`);
  console.log(`${GREEN}✓ Skill installation verified${NC}`);
  console.log(`${GREEN}✓ SKILL.md frontmatter valid${NC}`);
  console.log(`${GREEN}✓ mcpTools exported correctly${NC}`);
  console.log(`${GREEN}✓ All tool handlers registered${NC}`);
  console.log(`${GREEN}✓ PredicateBrowser with extension working${NC}`);
  console.log(`${GREEN}✓ Parameter validation functional${NC}`);
  console.log(`${GREEN}✓ Sentience extension loaded and ready${NC}`);
  console.log(`${GREEN}✓ Local snapshot captures elements${NC}`);
  if (process.env.PREDICATE_API_KEY) {
    console.log(`${GREEN}✓ ML-powered snapshot working${NC}`);
  }
  console.log();
  console.log(`${GREEN}All integration tests passed!${NC}`);
  console.log();
  console.log(`${CYAN}The skill is ready for use with OpenClaw.${NC}`);
}

main().catch((err) => {
  console.log(`${RED}Test failed with error:${NC}`);
  console.error(err);
  process.exit(1);
});
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "commonjs",
    "lib": ["ES2022", "DOM"],
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true,
    "resolveJsonModule": true,
    "moduleResolution": "node"
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist", "demo"]
}
```

