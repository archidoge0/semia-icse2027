---
name: xai-plus
description: |
  Search X/Twitter and the web, chat with Grok models (text + vision), and analyze X content using xAI's API.
  Use when: searching X posts/threads, web research via Grok, chatting with Grok, analyzing voice patterns,
  researching trends, or checking post quality. Triggers: grok, xai, search x, search twitter, x search,
  ask grok, grok chat, analyze voice, x trends.
metadata:
  openclaw:
    emoji: "🔎"
    requires:
      bins: ["node"]
      env: ["XAI_API_KEY"]
    primaryEnv: "XAI_API_KEY"
---

# xAI Skill

Search X (Twitter), search the web, chat with Grok models (including vision), and analyze X content patterns using xAI's API.

## Features

- **X Search**: Search posts, threads, and accounts with date/handle filters
- **Web Search**: Search the web via Grok's web_search tool
- **Chat**: Text and vision (image analysis) with Grok models
- **Analysis**: Voice patterns, trend research, post safety checks
- **Models**: List available xAI models

## Setup

### API Key

Get your xAI API key from [console.x.ai](https://console.x.ai).

```bash
# Via clawdbot config (recommended)
clawdbot config set skills.entries.xai-plus.apiKey "xai-YOUR-KEY"

# Or environment variable
export XAI_API_KEY="xai-YOUR-KEY"
```

The scripts check these locations in order:
1. `XAI_API_KEY` env var
2. `~/.clawdbot/clawdbot.json` → `env.XAI_API_KEY`
3. `~/.clawdbot/clawdbot.json` → `skills.entries.xai-plus.apiKey`
4. `~/.clawdbot/clawdbot.json` → `skills.entries["grok-search"].apiKey` (fallback)

### Default Model (Optional)

Override the default model (`grok-4-1-fast`):

```bash
# Via config
clawdbot config set skills.entries.xai-plus.model "grok-3"

# Or environment variable
export XAI_MODEL="grok-3"
```

Model priority:
1. Command-line `--model` flag (highest priority)
2. `XAI_MODEL` env var
3. `~/.clawdbot/clawdbot.json` → `env.XAI_MODEL`
4. `~/.clawdbot/clawdbot.json` → `skills.entries.xai-plus.model`
5. Default: `grok-4-1-fast`

## Search

### X Search

Search X posts and threads with optional filters.

**Basic search:**
```bash
node {baseDir}/scripts/grok_search.mjs "query" --x
```

**With date filter:**
```bash
# Last 7 days
node {baseDir}/scripts/grok_search.mjs "Claude AI" --x --days 7

# Specific date range
node {baseDir}/scripts/grok_search.mjs "AI agents" --x --from 2026-01-01 --to 2026-01-31
```

**Filter by handles:**
```bash
# Only from specific accounts
node {baseDir}/scripts/grok_search.mjs "AI news" --x --handles @AnthropicAI,@OpenAI

# Exclude accounts
node {baseDir}/scripts/grok_search.mjs "GPT" --x --exclude @spam1,@spam2
```

**Output formats:**
```bash
# JSON (default, agent-friendly)
node {baseDir}/scripts/grok_search.mjs "query" --x

# Links only
node {baseDir}/scripts/grok_search.mjs "query" --x --links-only

# Human-readable text
node {baseDir}/scripts/grok_search.mjs "query" --x --text
```

**JSON output schema:**
```json
{
  "query": "search query",
  "mode": "x",
  "results": [
    {
      "title": "@handle",
      "url": "https://x.com/handle/status/123",
      "snippet": "Post text...",
      "author": "@handle",
      "posted_at": "2026-01-15T10:30:00Z"
    }
  ],
  "citations": ["https://x.com/..."]
}
```

### Web Search

Search the web via Grok.

```bash
node {baseDir}/scripts/grok_search.mjs "TypeScript best practices 2026" --web
```

**JSON output schema:**
```json
{
  "query": "search query",
  "mode": "web",
  "results": [
    {
      "title": "Page title",
      "url": "https://example.com/page",
      "snippet": "Description...",
      "author": null,
      "posted_at": null
    }
  ],
  "citations": ["https://example.com/..."]
}
```

### Search Options

| Flag | Description | Example |
|------|-------------|---------|
| `--x` | Search X/Twitter | Required for X search |
| `--web` | Search the web | Required for web search |
| `--days N` | Last N days (X only) | `--days 7` |
| `--from YYYY-MM-DD` | Start date (X only) | `--from 2026-01-01` |
| `--to YYYY-MM-DD` | End date (X only) | `--to 2026-01-31` |
| `--handles a,b` | Only these accounts (X only) | `--handles @user1,@user2` |
| `--exclude a,b` | Exclude accounts (X only) | `--exclude @spam` |
| `--max N` | Max results | `--max 20` |
| `--model ID` | Override model | `--model grok-3` |
| `--json` | JSON output (default) | - |
| `--links-only` | Just URLs | - |
| `--text` | Human-readable | - |
| `--raw` | Include debug output | - |

See [references/search-patterns.md](references/search-patterns.md) for advanced query patterns and optimization tips.

## Chat

### Text Chat

Ask Grok anything.

```bash
node {baseDir}/scripts/chat.mjs "What is quantum computing?"
```

**With model override:**
```bash
node {baseDir}/scripts/chat.mjs --model grok-3 "Explain transformers in ML"
```

**JSON output:**
```bash
node {baseDir}/scripts/chat.mjs --json "What is TypeScript?"
```

JSON schema:
```json
{
  "model": "grok-4-1-fast",
  "prompt": "What is TypeScript?",
  "text": "TypeScript is...",
  "citations": ["https://..."]
}
```

### Vision Chat

Analyze images with Grok.

```bash
node {baseDir}/scripts/chat.mjs --image ./screenshot.png "What's in this image?"
```

**Multiple images:**
```bash
node {baseDir}/scripts/chat.mjs --image ./pic1.jpg --image ./pic2.jpg "Compare these"
```

**Supported formats:** JPG, PNG, WebP, GIF

### Chat Options

| Flag | Description | Example |
|------|-------------|---------|
| `--model ID` | Model to use | `--model grok-2-vision-1212` |
| `--image PATH` | Attach image (can repeat) | `--image ./pic.jpg` |
| `--json` | JSON output | - |
| `--raw` | Include debug output | - |

See [references/models.md](references/models.md) for model comparison and capabilities.

## Analysis

Analyze X content for voice patterns, trends, and post quality.

### Voice Analysis

Analyze an account's voice and writing patterns.

```bash
node {baseDir}/scripts/analyze.mjs voice @username
```

**Custom date range:**
```bash
# Last 60 days
node {baseDir}/scripts/analyze.mjs voice @username --days 60
```

**JSON output schema:**
```json
{
  "handle": "@username",
  "analyzed_posts": 150,
  "voice": {
    "tone": "casual, technical",
    "personality": ["curious", "direct", "helpful"],
    "perspective": "practitioner sharing lessons",
    "energy_level": "medium"
  },
  "patterns": {
    "sentence_structure": ["short declarative", "occasional fragments"],
    "vocabulary": ["technical", "accessible"],
    "formatting_quirks": ["line breaks for emphasis", "minimal punctuation"],
    "recurring_phrases": ["here's the thing", "turns out"]
  },
  "topics": ["AI", "software engineering", "startups"],
  "best_posts": [
    {
      "url": "https://x.com/username/status/123",
      "text": "Post text...",
      "why": "Authentic voice, specific example"
    }
  ],
  "anti_patterns": ["never uses em-dashes", "avoids numbered lists"]
}
```

### Trend Research

Research trends and discussions about a topic.

```bash
node {baseDir}/scripts/analyze.mjs trends "AI agents"
```

**JSON output schema:**
```json
{
  "topic": "AI agents",
  "trends": [
    {
      "pattern": "Shift from chatbots to autonomous agents",
      "description": "Discussion focuses on...",
      "example_posts": ["https://x.com/..."]
    }
  ],
  "perspectives": [
    {
      "viewpoint": "Agents will replace most SaaS",
      "supporters": ["@user1", "@user2"]
    }
  ],
  "hashtags": ["#AIAgents", "#AutonomousAI"],
  "key_accounts": ["@researcher1", "@founder2"],
  "posting_angles": [
    {
      "angle": "Practical implementation challenges",
      "hook": "Everyone talks about AI agents. Nobody talks about...",
      "target_audience": "Engineers building with AI"
    }
  ]
}
```

### Post Safety Check

Check a draft post or existing post for AI signals and platform flag patterns.

**Check draft text:**
```bash
node {baseDir}/scripts/analyze.mjs post "Your draft post text here"
```

**Check existing post:**
```bash
node {baseDir}/scripts/analyze.mjs post --url "https://x.com/user/status/123"
```

**JSON output schema:**
```json
{
  "post_text": "Your post...",
  "ai_detection_score": 3,
  "ai_signals": [
    "Contains em-dash",
    "Ends with engagement bait question"
  ],
  "platform_flag_score": 2,
  "platform_risks": [
    "Generic question could trigger spam filter"
  ],
  "quality_score": 7,
  "suggestions": [
    "Replace em-dash with period or comma",
    "Remove 'What do you think?' closer",
    "Add specific personal detail"
  ]
}
```

**Scoring:**
- **AI Detection**: 0-10 (10 = definitely AI)
- **Platform Flag Risk**: 0-10 (10 = high spam risk)
- **Quality**: 0-10 (10 = excellent)

### Analysis Options

| Flag | Description | Example |
|------|-------------|---------|
| `--days N` | Date range for analysis | `--days 60` |
| `--url URL` | Analyze existing post | `--url https://x.com/...` |
| `--model ID` | Override model | `--model grok-3` |
| `--json` | JSON output | - |
| `--raw` | Include debug output | - |

See [references/analysis-prompts.md](references/analysis-prompts.md) for detailed prompt structures and scoring criteria.

## Models

List available xAI models.

```bash
node {baseDir}/scripts/models.mjs
```

**Output:**
```
grok-2-vision-1212
grok-3
grok-4-1-fast
grok-4-fast
```

**JSON output:**
```bash
node {baseDir}/scripts/models.mjs --json
```

Quick model comparison:

| Model | Speed | Quality | Vision | Best For |
|-------|-------|---------|--------|----------|
| grok-4-1-fast | Fast | Good | No | Default (search, chat, analysis) |
| grok-4-fast | Fast | Good | No | Alternative fast model |
| grok-3 | Slower | Best | No | Complex reasoning, detailed analysis |
| grok-2-vision-1212 | Medium | Good | Yes | Image analysis |

See [references/models.md](references/models.md) for detailed model capabilities and use cases.

## Advanced Usage

### Citation Deduplication

For X searches, the tool automatically deduplicates tweet URLs, preferring canonical `/@handle/status/id` over `/i/status/id` format.

### Custom Model Selection

Override the default model for any operation:

```bash
# Search with grok-3 for better quality
node {baseDir}/scripts/grok_search.mjs "complex query" --x --model grok-3

# Chat with vision model
node {baseDir}/scripts/chat.mjs --model grok-2-vision-1212 --image pic.jpg "Describe"

# Analysis with grok-3 for deeper insights
node {baseDir}/scripts/analyze.mjs voice @username --model grok-3
```

### Debugging

Add `--raw` to any command to see the full API response:

```bash
node {baseDir}/scripts/grok_search.mjs "query" --x --raw
```

## Reference Documentation

- [API Reference](references/api-reference.md) - xAI API endpoints and parameters
- [Search Patterns](references/search-patterns.md) - Query patterns, filters, optimization tips
- [Models](references/models.md) - Model comparison and capabilities
- [Analysis Prompts](references/analysis-prompts.md) - Structured prompts and scoring criteria
- [X Algorithm](references/x-algorithm.md) - Ranking, engagement weights, spam detection

## Examples

### Research a topic
```bash
# Find recent discussions
node {baseDir}/scripts/grok_search.mjs "Claude Sonnet 4.5" --x --days 3

# Get trend analysis
node {baseDir}/scripts/analyze.mjs trends "Claude Sonnet 4.5"
```

### Analyze voice before drafting
```bash
# Study the target account
node {baseDir}/scripts/analyze.mjs voice @target_account --days 30

# Check your draft
node {baseDir}/scripts/analyze.mjs post "Your draft here"
```

### Multi-modal research
```bash
# Search web for context
node {baseDir}/scripts/grok_search.mjs "TypeScript 5.7 features" --web

# Ask follow-up
node {baseDir}/scripts/chat.mjs "What are the key TypeScript 5.7 improvements?"

# Analyze screenshot
node {baseDir}/scripts/chat.mjs --image ./code.png "Review this code"
```

## Error Handling

Common errors and solutions:

**Missing API key:**
```
Missing XAI_API_KEY
```
→ Set `XAI_API_KEY` environment variable or add to `~/.clawdbot/clawdbot.json`

**Invalid mode:**
```
Must specify --web or --x
```
→ Add `--web` or `--x` flag to search command

**Image format error:**
```
Unsupported image type
```
→ Use JPG, PNG, WebP, or GIF format

**API error:**
```
xAI API error: 401 Unauthorized
```
→ Check API key is valid and active

## Tips

- Default model (`grok-4-1-fast`) is fast and good for most tasks
- Use `grok-3` for complex analysis or when quality matters more than speed
- X searches are limited by recency (xAI x_search tool constraints)
- Web searches work best with specific, current queries
- Voice analysis needs sufficient post history (30+ posts recommended)
- Post safety checks are advisory; use judgment for final decisions
- JSON output is best for agent/script consumption
- Text output is better for terminal/human reading

## Troubleshooting

**No results from X search:**
- Try broader query or longer date range
- Check if handles exist and are public
- Remove overly restrictive filters

**Voice analysis incomplete:**
- Increase `--days` to get more post history
- Check if account is public and active
- Verify handle is correct (with or without @)

**API rate limits:**
- xAI enforces rate limits per API key
- Spread requests over time if hitting limits
- Consider upgrading xAI plan for higher limits

## Content Writing Workflow

Use the analysis tools to improve your X content:

```bash
# Research before writing
node {baseDir}/scripts/analyze.mjs trends "your topic"
node {baseDir}/scripts/grok_search.mjs "your topic" --x --days 7

# Study voice patterns
node {baseDir}/scripts/analyze.mjs voice @target_account

# Check draft before posting
node {baseDir}/scripts/analyze.mjs post "$(cat draft.txt)"
```

Use the JSON output to:
- Research current discussions and posting angles
- Learn from successful voices in your niche
- Catch AI signals and platform flags before publishing

## [Additional Markdown]

### references/analysis-prompts.md

# Analysis Prompts Reference

Structured prompts and scoring criteria for X content analysis.

## Voice Analysis

Analyze an account's writing patterns and voice.

### Input

```bash
node scripts/analyze.mjs voice @username [--days N]
```

### Prompt Structure

```
Analyze the voice and writing patterns of @{handle} on X.

Use x_search to find their recent posts (last {days} days).

Return ONLY valid JSON (no markdown) with this schema:
{
  "handle": "@{handle}",
  "analyzed_posts": number,
  "voice": {
    "tone": string,
    "personality": [string],
    "perspective": string,
    "energy_level": "high|medium|low"
  },
  "patterns": {
    "sentence_structure": [string],
    "vocabulary": [string],
    "formatting_quirks": [string],
    "recurring_phrases": [string]
  },
  "topics": [string],
  "best_posts": [
    {
      "url": string,
      "text": string,
      "why": string
    }
  ],
  "anti_patterns": [string]
}
```

### Output Schema

| Field | Type | Description |
|-------|------|-------------|
| `handle` | string | @username analyzed |
| `analyzed_posts` | number | Number of posts in analysis |
| `voice.tone` | string | Overall tone (casual, formal, technical, etc.) |
| `voice.personality` | string[] | Personality traits (curious, direct, playful, etc.) |
| `voice.perspective` | string | Writing perspective (practitioner, observer, educator, etc.) |
| `voice.energy_level` | enum | High, medium, or low energy |
| `patterns.sentence_structure` | string[] | Sentence patterns (short declarative, fragments, etc.) |
| `patterns.vocabulary` | string[] | Word choice patterns (technical, accessible, formal, etc.) |
| `patterns.formatting_quirks` | string[] | Formatting habits (line breaks, caps, punctuation) |
| `patterns.recurring_phrases` | string[] | Common phrases or expressions |
| `topics` | string[] | Main topics discussed |
| `best_posts` | object[] | Representative high-quality posts |
| `best_posts[].url` | string | Post URL |
| `best_posts[].text` | string | Post text |
| `best_posts[].why` | string | Why this post exemplifies their voice |
| `anti_patterns` | string[] | Things they never or rarely do |

### Interpretation

**Voice tone:**
- Describes overall feel of writing
- Can be multi-dimensional (e.g., "casual but technical")
- Look for consistency across posts

**Personality traits:**
- 3-5 key characteristics
- Observable from writing, not assumptions
- Should be evident in multiple posts

**Perspective:**
- How they position themselves
- Examples: expert sharing knowledge, learner documenting journey, observer commenting

**Energy level:**
- High: Exclamation marks, caps, intense language
- Medium: Balanced, varied expression
- Low: Understated, minimal punctuation

**Patterns:**
- Observable writing habits
- Should be specific and verifiable
- Help replicate the voice

**Anti-patterns:**
- Things they avoid or never do
- Useful for quality checks
- Help identify inauthenticity

### Use Cases

**Content creation:**
```bash
# Analyze target voice
node scripts/analyze.mjs voice @target --days 60 > target_voice.json

# Use output to inform writing style
```

**Account comparison:**
```bash
# Analyze multiple accounts
node scripts/analyze.mjs voice @account1 > voice1.json
node scripts/analyze.mjs voice @account2 > voice2.json

# Compare patterns
```

**Quality assurance:**
```bash
# Analyze own account periodically
node scripts/analyze.mjs voice @myaccount --days 90

# Check for voice drift over time
```

## Trend Research

Research trends and discussions about a topic.

### Input

```bash
node scripts/analyze.mjs trends "topic"
```

### Prompt Structure

```
Research trends and discussions about: {query}

Use x_search to find recent conversations (last 7 days).

Return ONLY valid JSON (no markdown) with this schema:
{
  "topic": "{query}",
  "trends": [
    {
      "pattern": string,
      "description": string,
      "example_posts": [string]
    }
  ],
  "perspectives": [
    {
      "viewpoint": string,
      "supporters": [string]
    }
  ],
  "hashtags": [string],
  "key_accounts": [string],
  "posting_angles": [
    {
      "angle": string,
      "hook": string,
      "target_audience": string
    }
  ]
}
```

### Output Schema

| Field | Type | Description |
|-------|------|-------------|
| `topic` | string | Topic researched |
| `trends` | object[] | Observed patterns in discussions |
| `trends[].pattern` | string | Trend description |
| `trends[].description` | string | Detailed explanation |
| `trends[].example_posts` | string[] | URLs demonstrating trend |
| `perspectives` | object[] | Different viewpoints on topic |
| `perspectives[].viewpoint` | string | Perspective description |
| `perspectives[].supporters` | string[] | Accounts holding this view |
| `hashtags` | string[] | Relevant hashtags |
| `key_accounts` | string[] | Influential accounts discussing topic |
| `posting_angles` | object[] | Suggested content angles |
| `posting_angles[].angle` | string | Content approach |
| `posting_angles[].hook` | string | Opening line/hook example |
| `posting_angles[].target_audience` | string | Who this angle appeals to |

### Interpretation

**Trends:**
- Patterns in how people discuss the topic
- Emerging themes or shifts in conversation
- Should be backed by multiple posts

**Perspectives:**
- Different viewpoints on the topic
- Not just pro/con, but nuanced positions
- Helps identify conversation landscape

**Key accounts:**
- Influential voices in the discussion
- Not just follower count, but engagement quality
- Good sources for further research

**Posting angles:**
- Actionable content ideas
- Based on gaps or opportunities in current discussion
- Should have clear target audience

### Use Cases

**Pre-writing research:**
```bash
# Research before creating content
node scripts/analyze.mjs trends "your topic" > trends.json

# Identify angles and gaps
jq '.posting_angles' trends.json
```

**Competitive analysis:**
```bash
# See how others discuss topic
node scripts/analyze.mjs trends "competitor product"

# Find differentiation opportunities
```

**Trend monitoring:**
```bash
# Weekly check on your domain
node scripts/analyze.mjs trends "your niche"

# Track conversation evolution
```

## Post Safety Check

Check a post for AI signals and platform flag patterns.

### Input

```bash
# Check draft text
node scripts/analyze.mjs post "Your post text"

# Check existing post
node scripts/analyze.mjs post --url "https://x.com/user/status/123"
```

### Prompt Structure (Draft Text)

```
Analyze this post draft for AI signals and platform flag patterns:

"{text}"

Check for:
1. AI detection signals (em-dashes, numbered lists, template phrases, perfect grammar, hollow depth)
2. Platform flag patterns (engagement bait, repetitive patterns, spam signals)
3. Overall authenticity and quality

Return ONLY valid JSON (no markdown) with this schema:
{
  "post_text": "{text}",
  "ai_detection_score": number (0-10, 10=definitely AI),
  "ai_signals": [string],
  "platform_flag_score": number (0-10, 10=high risk),
  "platform_risks": [string],
  "quality_score": number (0-10, 10=excellent),
  "suggestions": [string]
}
```

### Prompt Structure (Existing Post)

```
Analyze this X post for quality and safety: {url}

Use x_search to fetch the post content, then check for:
1. AI detection signals (em-dashes, numbered lists, template phrases, perfect grammar)
2. Platform flag patterns (engagement bait, repetitive patterns, spam signals)
3. Overall quality and authenticity

Return ONLY valid JSON (no markdown) with this schema:
{
  "post_url": "{url}",
  "post_text": string,
  "ai_detection_score": number (0-10, 10=definitely AI),
  "ai_signals": [string],
  "platform_flag_score": number (0-10, 10=high risk),
  "platform_risks": [string],
  "quality_score": number (0-10, 10=excellent),
  "suggestions": [string]
}
```

### Output Schema

| Field | Type | Description |
|-------|------|-------------|
| `post_text` | string | Post text analyzed |
| `post_url` | string | URL (if analyzing existing post) |
| `ai_detection_score` | number | 0-10 (10 = definitely AI) |
| `ai_signals` | string[] | Detected AI patterns |
| `platform_flag_score` | number | 0-10 (10 = high spam risk) |
| `platform_risks` | string[] | Platform flag patterns |
| `quality_score` | number | 0-10 (10 = excellent) |
| `suggestions` | string[] | Actionable improvements |

### X Algorithm Context

Understanding X's ranking and filtering mechanisms:

**Engagement Signal Weights (Relative to Like = 0.5x):**
- Like: 0.5x (baseline, low value)
- Reply to your post: 13-27x (high value)
- Reply loop (back-and-forth): 75x (extremely high value)
- Block: -148x (destroys reach, undoes ~148 likes)
- Mute/Report: Negative (less than block, but still harmful)

**Key Algorithm Behaviors:**
- **Dwell time** tracked separately from likes (posts worth re-reading rank higher)
- **Author diversity penalty**: Exponential decay when same author appears multiple times in feed
  - First post: full score
  - Each subsequent: reduced by decay factor
  - Implication: space posts 2-4 hours apart, quality > quantity
- **In-network (Thunder) vs Out-of-network (Phoenix)**: Out-of-network posts multiplied by weight factor <1.0
- **Negative signals** (blocks, "not interested", mutes) undo positive signals faster than you can build them

**Optimization Priorities:**
1. Get replies and respond fast (75x for loops)
2. Maximize dwell time (dense value, quotable lines)
3. Avoid blocks at all costs (-148x penalty)
4. Space posts to avoid author diversity decay
5. One meaningful reply > ten likes

### Scoring Criteria

**AI Detection Score (0-10):**
- 0-2: Human-like (natural, imperfect, authentic)
- 3-5: Borderline (some AI signals, but not definitive)
- 6-8: Likely AI (multiple strong signals)
- 9-10: Definitely AI (obvious patterns, no humanity)

**Platform Flag Score (0-10):**
- 0-2: Safe (natural engagement, no spam signals)
- 3-5: Low risk (minor issues, unlikely to flag)
- 6-8: Medium risk (patterns that may trigger filters)
- 9-10: High risk (will likely be flagged or suppressed)

**Quality Score (0-10):**
- 0-2: Poor (no value, generic, bad writing)
- 3-5: Below average (some issues, needs work)
- 6-8: Good (solid post, minor improvements possible)
- 9-10: Excellent (authentic, valuable, well-crafted)

### AI Detection Signals

Specific patterns that indicate AI generation (from X platform analysis):

**Dead Giveaways (+2-3 points each):**
- Em-dashes (—) in casual posts
- Numbered lists (1., 2., 3.) in non-thread content
- Engagement bait closers ("What do you think?", "Would love your thoughts", "Drop your take")
- Template structures: "It's not X — it's Y", "Here's the thing:", "Let me be clear:", "The real question is:"

**Structural Tells (+1-2 points each):**
- Perfect grammar throughout (no typos, fragments, or trailing thoughts)
- Every sentence complete and polished
- Reads like article/LinkedIn post, not a tweet
- Overly organized for casual context

**Vocabulary Red Flags (+1 point each):**
- Formal hedging: "Certainly", "Indeed", "I'd be happy to"
- Academic language: "It is important to note that"
- Corporate speak: "Leverage", "Utilize", "Facilitate"
- Robotic connectors: "Furthermore", "Additionally", "Moreover"
- Poetic but vague statements

**Content Issues (+1-2 points each):**
- Hollow depth (sounds profound, says nothing specific)
- Generic insights that apply to anything
- No specific details (names, dates, numbers, examples)
- Simulation of emotion without genuine expression
- Missing lived experience or personal context

**Missing Human Signals (-1 point each if present):**
- No typos or imperfections
- No fragments or incomplete thoughts
- No parenthetical asides
- No self-corrections mid-thought
- No "mess" in the writing

### Platform Flag Patterns

Patterns that trigger X's spam filters and algorithmic penalties (from platform analysis):

**Repetitive Patterns (High Risk):**
- Same opening phrases across multiple posts ("What are you building?", "Great point!")
- Template structures you reuse (openers, closers, question formats)
- Cookie-cutter replies that apply to any post
- Identical formatting patterns every time

**Engagement Bait (Medium-High Risk):**
- Generic questions begging for replies ("What do you think?", "Thoughts?")
- Low-effort questions adding nothing ("What kind?", "How so?")
- Ending every post with call for feedback
- Single-word low-effort replies ("This!", "Great!", "So true!")

**Promotional Spam (High Risk):**
- Mentioning your product in unrelated threads
- Subtle plugs woven into most replies
- "DM me" or invite code drops
- Self-promo in >10% of interactions

**Volume Red Flags (Algorithmic Penalties):**
- >5 replies per hour (triggers spam detection)
- >15-20 total posts+replies per day
- Burst activity (10+ replies in 30 minutes)
- Multiple replies to same thread in quick succession
- Original posts <2 hours apart (author diversity decay penalty)

**Structural Tells (Medium Risk):**
- Starting replies with "Hi!" + compliment + question + plug
- Jumping into every "what are you building" thread
- Copy-paste formats with minor word swaps
- Systematic engagement patterns

### Suggestions Format

Suggestions should be:
- Specific and actionable
- Prioritized (most important first)
- Tied to detected issues

**Good suggestions:**
- "Replace em-dash on line 2 with period"
- "Remove 'What do you think?' closer"
- "Add specific example from your experience"
- "Break up perfect grammar with fragment"

**Bad suggestions:**
- "Make it more human" (too vague)
- "Improve quality" (not actionable)
- "Fix the issues" (not specific)

### Use Cases

**Pre-publish check:**
```bash
# Check draft before posting
node scripts/analyze.mjs post "$(cat draft.txt)"

# Review scores and suggestions
```

**Batch checking:**
```bash
# Check multiple drafts
for file in drafts/*.txt; do
  echo "Checking $file"
  node scripts/analyze.mjs post "$(cat $file)" --json
done
```

**Existing post audit:**
```bash
# Check posted content
node scripts/analyze.mjs post --url "https://x.com/user/status/123"

# Learn from flagged posts
```

## General Analysis Tips

### Temperature Setting

All analysis scripts use `temperature: 0` for consistency:
- Deterministic output
- Reproducible results
- Reliable scoring

### Tool Usage

Voice and trend analysis use x_search tool:
- Date ranges filter results
- Handle filters focus analysis
- More recent = more relevant

### JSON Reliability

Request JSON explicitly in prompts:
```
Return ONLY valid JSON (no markdown) with this schema:
```

This ensures:
- Parseable output
- Structured data
- Agent-friendly format

### Model Selection

**Default (grok-4-1-fast):**
- Fast analysis
- Good quality
- Sufficient for most cases

**Upgrade to grok-3 when:**
- Need deeper insights
- Analyzing 90+ days of posts
- Complex trend research
- Quality over speed priority

### Error Handling

Analysis may fail if:
- Account is private/protected
- Too few posts in date range
- API rate limits hit
- Network issues

**Solutions:**
- Extend date range
- Verify account is public
- Retry with backoff
- Check API key validity

## Customization

### Modifying Prompts

To customize analysis behavior, edit the prompt in `scripts/analyze.mjs`:

**Example: Add sentiment analysis**
```javascript
const prompt = `Analyze the voice and writing patterns of @${handle} on X.

Use x_search to find their recent posts (last ${days} days).

// Add new field to schema:
{
  "sentiment": {
    "overall": "positive|neutral|negative",
    "consistency": number (0-10)
  }
}
```

### Adding Analysis Types

To add new analysis modes:

1. Add mode to valid modes array
2. Define prompt structure
3. Configure tools if needed
4. Handle output formatting

**Example skeleton:**
```javascript
else if (mode === "newmode") {
  prompt = `Your analysis prompt...`;
  tools = [/* tools if needed */];
}
```

### Custom Scoring

Adjust scoring weights by modifying prompt instructions:

```
ai_detection_score guidelines:
- Em-dash: +2 points
- Numbered list: +1 point
- Template phrase: +1 point each
- Perfect grammar: +1 point
- Engagement bait closer: +2 points
```

## Best Practices

1. **Run analysis before drafting**
   - Understand voice/trends first
   - Inform content strategy
   - Avoid common mistakes

2. **Check posts before publishing**
   - Catch AI signals
   - Identify platform risks
   - Improve quality

3. **Combine analysis types**
   - Voice + trends for comprehensive research
   - Post check + voice analysis for consistency
   - Trend research + competitor voice analysis

4. **Store results for comparison**
   - Track voice evolution
   - Monitor trend changes
   - Build historical dataset

5. **Use appropriate model**
   - Default for routine checks
   - grok-3 for deep analysis
   - Balance speed vs quality

## Advanced Usage

### Automated Quality Checks

```bash
#!/bin/bash
# Pre-publish check script

POST_FILE="$1"
POST_TEXT=$(cat "$POST_FILE")

# Run safety check
RESULT=$(node scripts/analyze.mjs post "$POST_TEXT" --json)

# Parse scores
AI_SCORE=$(echo "$RESULT" | jq -r '.ai_detection_score')
FLAG_SCORE=$(echo "$RESULT" | jq -r '.platform_flag_score')
QUALITY=$(echo "$RESULT" | jq -r '.quality_score')

# Decision logic
if [ "$AI_SCORE" -gt 5 ]; then
  echo "❌ AI detection too high: $AI_SCORE"
  exit 1
fi

if [ "$FLAG_SCORE" -gt 5 ]; then
  echo "❌ Platform risk too high: $FLAG_SCORE"
  exit 1
fi

if [ "$QUALITY" -lt 6 ]; then
  echo "⚠️  Quality below threshold: $QUALITY"
  exit 1
fi

echo "✓ Post passes quality checks"
```

### Periodic Voice Analysis

```bash
#!/bin/bash
# Weekly voice check

HANDLE="@myaccount"
DATE=$(date +%Y-%m-%d)
OUTPUT="voice_analysis_${DATE}.json"

node scripts/analyze.mjs voice $HANDLE --days 7 --json > "$OUTPUT"

# Track changes over time
echo "Voice analysis saved to $OUTPUT"
```

### Trend Monitoring

```bash
#!/bin/bash
# Daily trend check for your niche

TOPICS=("AI agents" "Claude Code" "automation")

for topic in "${TOPICS[@]}"; do
  echo "Researching: $topic"
  node scripts/analyze.mjs trends "$topic" --json > "trends_${topic// /_}.json"
done
```

### references/api-reference.md

# xAI API Reference

Technical reference for xAI API endpoints used by this skill.

## Base URL

```
https://api.x.ai
```

## Authentication

All requests require Bearer token authentication:

```http
Authorization: Bearer xai-...
```

### API Key Configuration

Scripts check these locations in order:
1. `XAI_API_KEY` environment variable
2. `~/.clawdbot/clawdbot.json` → `env.XAI_API_KEY`
3. `~/.clawdbot/clawdbot.json` → `skills.entries.xai-plus.apiKey`
4. `~/.clawdbot/clawdbot.json` → `skills.entries["grok-search"].apiKey` (fallback)

Set via command:
```bash
clawdbot config set skills.entries.xai-plus.apiKey "xai-YOUR-KEY"
```

### Default Model Configuration

Scripts check these locations in order:
1. Command-line `--model` flag (highest priority)
2. `XAI_MODEL` environment variable
3. `~/.clawdbot/clawdbot.json` → `env.XAI_MODEL`
4. `~/.clawdbot/clawdbot.json` → `skills.entries.xai-plus.model`
5. Default: `grok-4-1-fast`

Set via command:
```bash
clawdbot config set skills.entries.xai-plus.model "grok-3"
```

## Endpoints

### POST /v1/responses

Unified endpoint for chat, search, and analysis using tools.

**Request:**

```json
{
  "model": "grok-4-1-fast",
  "input": [
    {
      "role": "user",
      "content": [
        {
          "type": "input_text",
          "text": "Your prompt"
        }
      ]
    }
  ],
  "tools": [],
  "store": false,
  "temperature": 0
}
```

**Response:**

```json
{
  "output": [
    {
      "role": "assistant",
      "content": [
        {
          "type": "output_text",
          "text": "Response text",
          "annotations": []
        }
      ]
    }
  ],
  "output_text": "Response text (convenience field)",
  "citations": []
}
```

**Input Content Types:**

```typescript
// Text input
{
  "type": "input_text",
  "text": string
}

// Image input (vision models only)
{
  "type": "input_image",
  "image_url": string  // data:image/jpeg;base64,...
}
```

### GET /v1/models

List available models.

**Response:**

```json
{
  "data": [
    {
      "id": "grok-4-1-fast",
      "object": "model",
      "owned_by": "xai"
    }
  ]
}
```

Alternative endpoint: `/v1/language-models`

## Tools

### x_search

Search X (Twitter) posts and threads.

**Configuration:**

```json
{
  "type": "x_search",
  "x_search": {
    "from_date": "2026-01-01",
    "to_date": "2026-01-31",
    "allowed_x_handles": ["username1", "username2"],
    "excluded_x_handles": ["spam1", "spam2"]
  }
}
```

**Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `from_date` | string | No | Start date (YYYY-MM-DD) |
| `to_date` | string | No | End date (YYYY-MM-DD) |
| `allowed_x_handles` | string[] | No | Only search these accounts (no @) |
| `excluded_x_handles` | string[] | No | Exclude these accounts (no @) |

**Notes:**
- All date/handle parameters are optional
- Handles should NOT include @ symbol
- Date format must be YYYY-MM-DD
- Tool runs server-side; results depend on xAI's index freshness

### web_search

Search the web via Grok.

**Configuration:**

```json
{
  "type": "web_search"
}
```

No additional parameters supported.

## Models

### Available Models

| Model ID | Capabilities | Speed | Quality |
|----------|-------------|-------|---------|
| grok-4-1-fast | Text | Fast | Good |
| grok-4-fast | Text | Fast | Good |
| grok-3 | Text | Slower | Best |
| grok-2-vision-1212 | Text + Vision | Medium | Good |

### Model Selection

**Default (search, chat, analysis):**
```json
{
  "model": "grok-4-1-fast"
}
```

**High quality (complex reasoning):**
```json
{
  "model": "grok-3"
}
```

**Vision (image analysis):**
```json
{
  "model": "grok-2-vision-1212"
}
```

## Request Parameters

### Common Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `model` | string | Required | Model ID to use |
| `input` | array | Required | Conversation messages |
| `tools` | array | `[]` | Tools to enable |
| `store` | boolean | `false` | Store conversation |
| `temperature` | number | `1.0` | Sampling temperature (0-2) |
| `max_tokens` | number | Model max | Max output tokens |

### Temperature Guidelines

- `0.0`: Deterministic (best for search, analysis)
- `0.3-0.7`: Balanced (good for most chat)
- `1.0+`: Creative (useful for brainstorming)

## Response Handling

### Text Extraction

The response may include text in multiple places:

```javascript
// Priority order:
const text =
  data.output_text ||  // Convenience field
  data?.output
    ?.flatMap(o => Array.isArray(o?.content) ? o.content : [])
    ?.find(c => c?.type === "output_text" && typeof c?.text === "string")
    ?.text ||
  null;
```

### Citations

Citations may appear in:

1. **Top-level citations array:**
```json
{
  "citations": ["https://..."]
}
```

2. **Annotations within content:**
```json
{
  "output": [
    {
      "content": [
        {
          "type": "output_text",
          "annotations": [
            {
              "url": "https://...",
              "web_citation": {
                "url": "https://..."
              }
            }
          ]
        }
      ]
    }
  ]
}
```

### Citation Deduplication

For X searches, prefer canonical URLs:
- ✓ `https://x.com/@handle/status/123`
- ✗ `https://x.com/i/status/123`

Use tweet ID to deduplicate, keeping the canonical format.

## Error Handling

### HTTP Status Codes

| Code | Meaning | Action |
|------|---------|--------|
| 200 | Success | Process response |
| 400 | Bad Request | Check request format |
| 401 | Unauthorized | Verify API key |
| 429 | Rate Limit | Retry with backoff |
| 500 | Server Error | Retry request |

### Error Response

```json
{
  "error": {
    "message": "Error description",
    "type": "error_type",
    "code": "error_code"
  }
}
```

### Common Errors

**Invalid API key:**
```json
{
  "error": {
    "message": "Invalid authentication credentials",
    "type": "authentication_error"
  }
}
```

**Rate limit:**
```json
{
  "error": {
    "message": "Rate limit exceeded",
    "type": "rate_limit_error"
  }
}
```

**Invalid model:**
```json
{
  "error": {
    "message": "Model not found",
    "type": "invalid_request_error"
  }
}
```

## Rate Limits

xAI enforces rate limits per API key. Exact limits depend on your plan.

**Best practices:**
- Use `temperature: 0` for deterministic tasks
- Batch related searches when possible
- Cache results when appropriate
- Handle 429 responses with exponential backoff

## API Changes

This reference reflects the xAI API as of January 2026. Check [docs.x.ai](https://docs.x.ai) for updates.

**Known variations:**
- Models endpoint may be `/v1/models` or `/v1/language-models`
- Response format may include `output_text` convenience field
- Citation format may vary between model versions

### references/models.md

# xAI Models Reference

Comprehensive guide to xAI models, capabilities, and selection.

## Model Overview

| Model | Speed | Quality | Vision | Context | Best For |
|-------|-------|---------|--------|---------|----------|
| grok-4-1-fast | Fast | Good | No | Large | Default choice |
| grok-4-fast | Fast | Good | No | Large | Alternative fast |
| grok-3 | Slower | Best | No | Large | Complex reasoning |
| grok-2-vision-1212 | Medium | Good | Yes | Large | Image analysis |

## Model Details

### grok-4-1-fast

**Capabilities:**
- Text generation
- Search (X + web)
- Analysis
- Chat

**Characteristics:**
- Fast response time
- Good quality for most tasks
- Reliable for structured output
- Handles JSON well

**Best for:**
- Search queries (default)
- Chat conversations
- Quick analysis
- Routine tasks
- Cost optimization

**Not ideal for:**
- Very complex reasoning
- Tasks requiring highest quality
- Image analysis

**Example usage:**
```bash
# Default for search
node scripts/grok_search.mjs "query" --x

# Default for chat
node scripts/chat.mjs "prompt"

# Default for analysis
node scripts/analyze.mjs voice @username
```

### grok-4-fast

**Capabilities:**
- Text generation
- Search (X + web)
- Analysis
- Chat

**Characteristics:**
- Similar to grok-4-1-fast
- Alternative fast model
- Good balance of speed/quality

**Best for:**
- Same use cases as grok-4-1-fast
- A/B testing model performance
- Fallback if grok-4-1-fast unavailable

**Not ideal for:**
- Very complex reasoning
- Tasks requiring highest quality
- Image analysis

**Example usage:**
```bash
node scripts/grok_search.mjs "query" --x --model grok-4-fast
```

### grok-3

**Capabilities:**
- Text generation
- Search (X + web)
- Analysis
- Chat
- Advanced reasoning

**Characteristics:**
- Slower response time
- Highest quality output
- Better at nuanced analysis
- More reliable for complex tasks

**Best for:**
- Complex voice analysis
- Detailed trend research
- Nuanced content analysis
- Multi-step reasoning
- When quality > speed

**Not ideal for:**
- Quick lookups
- Simple queries
- Real-time interactions
- Image analysis

**Example usage:**
```bash
# Deep voice analysis
node scripts/analyze.mjs voice @username --model grok-3 --days 90

# Complex trend research
node scripts/analyze.mjs trends "topic" --model grok-3

# Detailed reasoning
node scripts/chat.mjs --model grok-3 "Complex prompt requiring reasoning"
```

### grok-2-vision-1212

**Capabilities:**
- Text generation
- Image analysis
- Multi-modal chat
- Visual content description

**Characteristics:**
- Supports image inputs
- Medium speed (slower than grok-4)
- Good quality text and vision
- Handles multiple images

**Best for:**
- Screenshot analysis
- Image description
- Visual content review
- Diagram explanation
- UI/UX feedback

**Not ideal for:**
- Text-only tasks (use faster models)
- Complex reasoning without images
- Very large image batches

**Supported formats:**
- JPEG/JPG
- PNG
- WebP
- GIF

**Example usage:**
```bash
# Single image
node scripts/chat.mjs --model grok-2-vision-1212 \
  --image screenshot.png \
  "What's in this image?"

# Multiple images
node scripts/chat.mjs --model grok-2-vision-1212 \
  --image before.png --image after.png \
  "Compare these designs"

# Screenshot + analysis
node scripts/chat.mjs --model grok-2-vision-1212 \
  --image code.png \
  "Review this code for issues"
```

## Model Selection Guide

### By Task Type

**Search (X/web):**
- Default: `grok-4-1-fast`
- High quality: `grok-3`

**Chat:**
- Quick questions: `grok-4-1-fast`
- Deep discussion: `grok-3`
- With images: `grok-2-vision-1212`

**Analysis:**
- Voice patterns: `grok-4-1-fast` (basic), `grok-3` (deep)
- Trend research: `grok-4-1-fast` (overview), `grok-3` (detailed)
- Post safety: `grok-4-1-fast` (sufficient)

### By Priority

**Speed priority:**
1. `grok-4-1-fast`
2. `grok-4-fast`
3. `grok-2-vision-1212` (if vision needed)
4. `grok-3`

**Quality priority:**
1. `grok-3`
2. `grok-4-1-fast`
3. `grok-4-fast`
4. `grok-2-vision-1212`

**Vision required:**
- Only option: `grok-2-vision-1212`

### By Use Case

**Content research:**
```bash
# Quick overview
node scripts/grok_search.mjs "topic" --x --model grok-4-1-fast

# Deep dive
node scripts/analyze.mjs trends "topic" --model grok-3
```

**Voice analysis:**
```bash
# Quick check (30 days)
node scripts/analyze.mjs voice @user --model grok-4-1-fast

# Comprehensive (90 days)
node scripts/analyze.mjs voice @user --days 90 --model grok-3
```

**Technical Q&A:**
```bash
# Simple question
node scripts/chat.mjs --model grok-4-1-fast "What is X?"

# Complex explanation
node scripts/chat.mjs --model grok-3 "Explain X architecture in detail"
```

**Visual content:**
```bash
# Always use vision model
node scripts/chat.mjs --model grok-2-vision-1212 \
  --image diagram.png "Explain this architecture"
```

## Performance Characteristics

### Response Time

Approximate response times (varies by query complexity):

| Model | Simple Query | Complex Query | With Tools |
|-------|--------------|---------------|------------|
| grok-4-1-fast | 1-2s | 3-5s | 5-10s |
| grok-4-fast | 1-2s | 3-5s | 5-10s |
| grok-3 | 3-5s | 8-15s | 15-30s |
| grok-2-vision-1212 | 2-4s | 6-10s | 10-20s |

**Note:** Tool usage (x_search, web_search) adds significant time regardless of model.

### Output Quality

Quality metrics (subjective assessment):

| Model | Accuracy | Nuance | Reliability | Structured Output |
|-------|----------|--------|-------------|-------------------|
| grok-4-1-fast | Good | Good | High | Excellent |
| grok-4-fast | Good | Good | High | Excellent |
| grok-3 | Excellent | Excellent | Very High | Excellent |
| grok-2-vision-1212 | Good | Good | High | Good |

### Cost Considerations

xAI pricing varies by model (check current pricing at console.x.ai):

**Relative cost (approximate):**
- grok-4-1-fast: 1x (baseline)
- grok-4-fast: ~1x
- grok-3: ~2-3x
- grok-2-vision-1212: ~1.5-2x

**Cost optimization:**
- Use fast models for routine tasks
- Reserve grok-3 for complex analysis
- Batch similar queries when possible
- Cache results to avoid repeat calls

## Model Capabilities

### Structured Output

All models support JSON output with proper prompting:

```javascript
// Request
{
  "model": "grok-4-1-fast",
  "input": [{
    "role": "user",
    "content": [{
      "type": "input_text",
      "text": "Return ONLY valid JSON: {\"key\": \"value\"}"
    }]
  }],
  "temperature": 0
}
```

**JSON reliability:**
- grok-4-1-fast: Excellent
- grok-4-fast: Excellent
- grok-3: Excellent
- grok-2-vision-1212: Good

### Tool Usage

All models support tools (x_search, web_search):

```javascript
{
  "model": "grok-4-1-fast",
  "tools": [
    {
      "type": "x_search",
      "x_search": {
        "from_date": "2026-01-01",
        "to_date": "2026-01-31"
      }
    }
  ]
}
```

**Tool performance:**
- Fast models (grok-4): Good for most searches
- grok-3: Better at synthesizing search results
- Vision model: Can use tools, but slower

### Context Length

All models have large context windows:

- Input: Thousands of tokens
- Output: Thousands of tokens
- Exact limits not publicly specified

**Practical implications:**
- Voice analysis: Can process 50-100+ posts
- Trend research: Can synthesize many search results
- Chat: Can maintain long conversations

### Temperature Control

All models support temperature parameter:

```javascript
{
  "temperature": 0.0  // 0 = deterministic, 2 = creative
}
```

**Recommendations:**
- Search/analysis: `0` (deterministic)
- Chat: `0.3-0.7` (balanced)
- Creative writing: `1.0+` (varied)

## Model Updates

xAI regularly updates models. Check for new versions:

```bash
node scripts/models.mjs
```

**Naming pattern:**
- `grok-[version]-[variant]`
- `grok-[version]-vision-[date]`

**Tracking changes:**
- Monitor xAI announcements
- Test new models before switching defaults
- Keep fallback to stable versions

## Troubleshooting

### Model Not Found

If a model is unavailable:

```json
{
  "error": {
    "message": "Model not found",
    "type": "invalid_request_error"
  }
}
```

**Solutions:**
- Check available models: `node scripts/models.mjs`
- Verify model ID spelling
- Update to newer model version
- Fall back to `grok-4-1-fast`

### Poor Quality Output

If output quality is insufficient:

1. **Try grok-3:**
   ```bash
   node scripts/analyze.mjs voice @user --model grok-3
   ```

2. **Improve prompt:**
   - Add more context
   - Request structured format
   - Specify output requirements

3. **Adjust temperature:**
   - Lower for deterministic tasks
   - Higher for creative tasks

### Slow Response

If responses are too slow:

1. **Use faster model:**
   ```bash
   --model grok-4-1-fast
   ```

2. **Reduce query complexity:**
   - Shorter prompts
   - Fewer tool calls
   - Smaller date ranges

3. **Optimize tool usage:**
   - Narrow search filters
   - Reduce max results

## Best Practices

### Default Strategy

Use this decision tree:

```
Need vision?
├─ Yes → grok-2-vision-1212
└─ No → Need highest quality?
    ├─ Yes → grok-3
    └─ No → grok-4-1-fast
```

### When to Upgrade

Start with `grok-4-1-fast`, upgrade to `grok-3` if:
- Output lacks nuance
- Analysis is superficial
- Reasoning is flawed
- Quality matters more than speed

### When to Use Vision

Use `grok-2-vision-1212` for:
- Screenshots
- Diagrams
- UI mockups
- Code screenshots (prefer text when possible)
- Visual content that needs description

**Don't use vision for:**
- Text-only tasks (slower, no benefit)
- Simple lookups
- Routine chat

### Testing Models

Compare models for your use case:

```bash
# Test search quality
for model in grok-4-1-fast grok-3; do
  echo "Testing $model"
  node scripts/grok_search.mjs "complex query" --x --model $model
done

# Test analysis depth
node scripts/analyze.mjs voice @user --model grok-4-1-fast > fast.json
node scripts/analyze.mjs voice @user --model grok-3 > detailed.json
diff fast.json detailed.json
```

## Future Models

xAI releases new models periodically. Stay updated:

1. **Check announcements:** xAI blog, X account
2. **List models:** `node scripts/models.mjs`
3. **Test new models:** Add `--model <new-id>` to commands
4. **Update defaults:** Modify scripts if new models outperform current

**Backward compatibility:**
- Existing models remain available
- Old model IDs continue working
- New models may have different capabilities
- Test before updating production usage

### references/search-patterns.md

# Search Patterns and Optimization

Query patterns, filters, and optimization tips for X and web search.

## X Search Patterns

### Basic Queries

**Single keyword:**
```bash
node scripts/grok_search.mjs "TypeScript" --x
```

**Multi-word phrase:**
```bash
node scripts/grok_search.mjs "AI agents deployment" --x
```

**Account mentions:**
```bash
node scripts/grok_search.mjs "@anthropic Claude" --x
```

### Date Filtering

**Recent posts (relative):**
```bash
# Last 7 days
node scripts/grok_search.mjs "product launch" --x --days 7

# Last 24 hours
node scripts/grok_search.mjs "breaking news" --x --days 1

# Last 30 days
node scripts/grok_search.mjs "trend analysis" --x --days 30
```

**Specific date range:**
```bash
node scripts/grok_search.mjs "conference" --x \
  --from 2026-01-15 --to 2026-01-20
```

**Date range best practices:**
- Recent data (1-7 days) for trending topics
- 30 days for pattern analysis
- Longer ranges may return less relevant results
- xAI's index freshness varies

### Handle Filtering

**Single account:**
```bash
node scripts/grok_search.mjs "launch" --x --handles AnthropicAI
```

**Multiple accounts:**
```bash
node scripts/grok_search.mjs "AI news" --x \
  --handles AnthropicAI,OpenAI,GoogleAI
```

**Exclude accounts:**
```bash
node scripts/grok_search.mjs "crypto" --x \
  --exclude spam_account1,spam_account2
```

**Combined filtering:**
```bash
node scripts/grok_search.mjs "startup advice" --x \
  --days 14 \
  --handles founder1,founder2,founder3 \
  --exclude promo_bot
```

### Query Optimization

**Specific beats generic:**
```bash
# ✓ Good
"Claude Sonnet 4.5 coding performance"

# ✗ Too generic
"AI"
```

**Include context:**
```bash
# ✓ Good
"TypeScript 5.7 new features"

# ✗ Missing context
"TypeScript features"
```

**Technical terms:**
```bash
# Technical audience
"transformer architecture attention mechanism"

# General audience
"how AI models work"
```

**Brand/product names:**
```bash
# Specific
"Claude Code CLI features"

# Generic
"AI coding tools"
```

### Topic Discovery

**Find experts:**
```bash
node scripts/grok_search.mjs "machine learning" --x --days 30
# Analyze top accounts from results
```

**Track hashtags:**
```bash
node scripts/grok_search.mjs "#BuildInPublic progress" --x --days 7
```

**Monitor conversations:**
```bash
node scripts/grok_search.mjs "your-brand OR your-product" --x --days 1
```

### Thread Discovery

Search often returns individual posts from threads. The URL will link to the post; navigate to view the full thread.

**Thread indicators in results:**
- Multiple posts from same author
- Sequential post timestamps
- "Thread:" or numbered posts in snippets

## Web Search Patterns

### General Queries

**Broad research:**
```bash
node scripts/grok_search.mjs "quantum computing basics" --web
```

**Current events:**
```bash
node scripts/grok_search.mjs "tech news January 2026" --web
```

**Technical documentation:**
```bash
node scripts/grok_search.mjs "FastAPI async patterns" --web
```

### Query Refinement

**Be specific:**
```bash
# ✓ Good
"Next.js 15 server actions best practices"

# ✗ Too broad
"Next.js tips"
```

**Include year for current info:**
```bash
"Rust async 2026"
"React hooks 2026"
```

**Add context:**
```bash
"Docker multi-stage builds production optimization"
```

### Use Cases

**Technical research:**
```bash
node scripts/grok_search.mjs "SQLite performance tuning large datasets" --web
```

**Best practices:**
```bash
node scripts/grok_search.mjs "TypeScript monorepo setup 2026" --web
```

**Comparisons:**
```bash
node scripts/grok_search.mjs "Bun vs Node.js performance benchmarks" --web
```

**Documentation:**
```bash
node scripts/grok_search.mjs "Anthropic Claude API streaming" --web
```

## Combined X + Web Research

Use both search modes for comprehensive research:

```bash
# 1. Check recent X discussions
node scripts/grok_search.mjs "new framework" --x --days 7

# 2. Get web documentation
node scripts/grok_search.mjs "new framework official docs" --web

# 3. Find expert opinions on X
node scripts/grok_search.mjs "new framework" --x \
  --handles expert1,expert2,expert3
```

## Output Handling

### JSON Schema

All searches return consistent JSON:

```json
{
  "query": string,
  "mode": "x" | "web",
  "results": [
    {
      "title": string | null,
      "url": string | null,
      "snippet": string | null,
      "author": string | null,      // X only
      "posted_at": string | null    // X only (ISO 8601)
    }
  ],
  "citations": [string]  // Unique URLs
}
```

### Result Limits

Default max results: 8

Override with `--max`:
```bash
node scripts/grok_search.mjs "query" --x --max 20
```

Citations cap: `max(12, results * 3)`

### Citation Quality

**X search citations:**
- Deduped by tweet ID
- Prefer `/@handle/status/id` over `/i/status/id`
- Include tweet URLs when available
- Order: result URLs first, then additional citations

**Web search citations:**
- Unique URLs from search results
- May include related pages
- Order matches relevance

## Advanced Patterns

### Monitoring

Track topics over time:

```bash
# Daily check
node scripts/grok_search.mjs "your-topic" --x --days 1

# Weekly digest
node scripts/grok_search.mjs "your-topic" --x --days 7
```

### Competitor Analysis

```bash
node scripts/grok_search.mjs "competitor-name" --x --days 30 \
  | jq '.results[] | {author, snippet}'
```

### Content Research

Before writing about a topic:

```bash
# 1. Recent discussions
node scripts/grok_search.mjs "topic" --x --days 7

# 2. Key voices
node scripts/grok_search.mjs "topic" --x \
  --handles expert1,expert2,expert3

# 3. Background research
node scripts/grok_search.mjs "topic overview 2026" --web
```

### Sentiment Analysis

Search for different perspectives:

```bash
# Positive
node scripts/grok_search.mjs "product love OR amazing OR game-changer" --x

# Negative
node scripts/grok_search.mjs "product disappointed OR broken OR bad" --x
```

## Troubleshooting

### No Results

**Possible causes:**
- Query too specific
- Date range too narrow
- Account handles misspelled or private
- Topic has no recent activity

**Solutions:**
- Broaden query terms
- Expand date range
- Remove handle filters
- Try related keywords

### Irrelevant Results

**Possible causes:**
- Query too generic
- Missing context
- Broad date range

**Solutions:**
- Add specific keywords
- Include brand/product names
- Narrow date range
- Use handle filters

### Missing Expected Posts

**X search limitations:**
- xAI's index may lag real-time
- Private/protected accounts excluded
- Deleted posts not available
- Very old posts may not be indexed

### Rate Limits

If hitting rate limits:
- Increase delay between requests
- Reduce max results per query
- Cache results locally
- Upgrade xAI plan

## Safe Posting Volumes

When creating content based on research, stay within platform safety limits:

**Daily Limits:**
- Original posts: 5-10 max
- Total posts + replies: 15-20 max
- Replies per hour: 3-5 max
- Self-promo posts: 1-2 max (10% ratio)

**Timing:**
- Space original posts 2-4 hours apart (author diversity penalty)
- Avoid burst activity (10+ in 30 min triggers spam detection)
- Don't reply to same thread multiple times quickly

**Reply Strategy:**
- Prioritize quality over quantity (1 reply loop = 75x value vs 1 like = 0.5x)
- Each reply must add genuine value
- Space replies across different threads
- Aim for reply loops (back-and-forth) when possible

**What Kills Reach:**
- Blocks: -148x (undoes ~148 likes worth of reach)
- "Not interested" clicks: negative penalty
- Repetitive patterns: spam filter trigger
- Volume violations: shadowban risk

## Best Practices

### Query Design

1. **Start broad, then narrow:**
   ```bash
   # First pass
   node scripts/grok_search.mjs "AI agents" --x --days 30

   # Refined
   node scripts/grok_search.mjs "AI agents architecture patterns" --x --days 7
   ```

2. **Use specific terminology:**
   - Technical terms for expert audiences
   - Plain language for general topics
   - Brand names for product discussions

3. **Include temporal context:**
   - Add year for current info
   - Use "latest" or "new" for recent updates
   - Specify version numbers for software

### Filter Usage

1. **Date filtering:**
   - Default to 7-30 days for most queries
   - 1-3 days for breaking news
   - Avoid very long ranges (90+ days)

2. **Handle filtering:**
   - Use for focused research
   - Combine 3-5 key accounts
   - Exclude known spam/low-quality

3. **Result limits:**
   - Default (8) for quick checks
   - 15-20 for thorough research
   - Higher counts increase API time

### Performance

1. **JSON output** (default) is fastest for programmatic use
2. **Text output** adds formatting overhead
3. **Raw output** doubles data transfer
4. Larger result sets increase processing time

### Integration

**With analysis tools:**
```bash
# Search + analyze
node scripts/grok_search.mjs "topic" --x --days 7 > results.json
node scripts/analyze.mjs trends "topic" --json > trends.json
```

**With chat:**
```bash
# Search then discuss
node scripts/grok_search.mjs "topic" --x | \
  jq -r '.citations[]' | head -5 | \
  xargs -I {} node scripts/chat.mjs "Summarize: {}"
```

**Pipeline processing:**
```bash
# Extract and process citations
node scripts/grok_search.mjs "topic" --x --links-only | \
  while read url; do
    echo "Processing $url"
    # Your processing here
  done
```

### references/x-algorithm.md

# X Algorithm Reference

Understanding how X ranks, filters, and distributes content.

## Engagement Signal Weights

Relative weights in ranking algorithm (Like = baseline 0.5x):

| Signal | Weight | Impact |
|--------|--------|--------|
| Like | 0.5x | Low value, easy to get |
| Reply | 13-27x | High value, shows engagement |
| Reply loop (back-and-forth) | 75x | Extremely high value |
| Quote tweet | High | Borrowed audience + engagement |
| Profile click | Medium | Curiosity signal |
| Follow | High | Long-term value signal |
| Dwell time | High | Separate metric, quality indicator |
| Block | -148x | Destroys reach (~148 likes to undo) |
| Mute | Negative | Less severe than block |
| "Not interested" | Negative | Suppresses content |
| Report | Negative | Spam/quality signal |

**Key insight:** One block undoes ~148 likes. One reply loop = 150 likes. Chasing likes is inefficient.

## Ranking Systems

### Thunder (In-Network)

Retrieves content from accounts you follow.

**Characteristics:**
- Full algorithmic consideration
- No penalty multiplier
- Primary content source
- Engagement signals matter most

### Phoenix (Out-of-Network)

Discovers content from accounts you don't follow via ML similarity search.

**Characteristics:**
- Content multiplied by weight factor (likely <1.0)
- Requires strong in-network engagement first
- Harder to break into
- Interest embeddings drive matching

**Breaking out of follower bubble:**
1. Get followers to engage first (in-network signals)
2. Quote tweets from larger accounts (borrowed audience)
3. High-value replies to viral posts (piggyback discovery)
4. Match interest embeddings of target audience

## Author Diversity Penalty

Algorithm downranks multiple posts from same author in short time:

```
multiplier = (1 - floor) × decay_factor^position + floor
```

**Effects:**
- First post: full score
- Each subsequent: exponentially reduced
- Floor prevents complete suppression

**Implications:**
- Space posts 2-4 hours apart
- Quality > quantity (each post competes with previous)
- Burst posting actively hurts reach
- Multiple replies to same thread: diminishing returns

## Dwell Time

Separate signal tracking how long users stay on your post.

**Optimization:**
- Posts worth re-reading rank higher
- Density of value > pure brevity
- Threads: each post should deliver value, not just tease
- Substantive replies > quick agreements
- Don't bury the lede, but reward reading to the end

**Dwell vs Engagement Bait:**
- Engagement bait: quick scroll-past (low dwell)
- Quality content: multiple re-reads (high dwell)
- Algorithm learns the difference

## Content Filtering

Never shown regardless of engagement:

- Duplicate posts
- Old/stale content
- Previously served content (to same user)
- Paywalled content user can't access
- Content from blocked/muted accounts
- Posts matching muted keywords

## Video Engagement

Video views only count after minimum duration threshold.

**Optimization:**
- Hook must beat the scroll
- Don't front-load all value in first second
- Reward viewers who stick around
- Minimum meaningful duration required
- Autoplay skip doesn't count

**What doesn't count:**
- Quick scroll-past
- Views below duration threshold
- Autoplay immediately skipped

## Negative Signal Impact

Negative signals undo positive signals faster than you can build them.

**Cascade effect:**
- Block → suppresses your content in blocker's network
- Multiple blocks → broader suppression signal
- "Not interested" → trains algorithm on what to avoid
- Reports → quality/spam indicator

**Avoidance:**
- No aggressive/inflammatory content without substance
- No persistent self-promotion
- No repetitive patterns
- No spam-like behavior
- No replying too frequently to same person

## Premium/Premium+ Effects

**What Premium+ provides:**
- Initial distribution boost
- Larger character limits (25,000)
- Higher visibility in replies

**What it doesn't fix:**
- Spam patterns still get flagged
- Negative signals still apply
- Quality still matters
- Author diversity penalty still applies

Premium gives you more runway, not immunity.

## Spam Detection Triggers

**Volume-based:**
- >5 replies per hour
- >15-20 total posts/replies per day
- Burst activity (10+ in 30 min)
- Multiple posts <2 hours apart

**Pattern-based:**
- Same opener across multiple posts
- Template structures reused
- Cookie-cutter replies
- Systematic engagement patterns

**Content-based:**
- Promotional language in every post
- "DM me" or contact requests
- Unnatural CTAs
- Too many links/mentions

**Result:** Shadowban, suppression, or complete filtering.

## Recovery from Flags

If flagged or shadowbanned:

1. **Stop the pattern** that triggered it
2. **Reduce volume** to safe limits (3-5 replies/hour max)
3. **Diversify content** (no repetition)
4. **Wait 2+ weeks** for signals to decay
5. **Gradually increase** activity if no issues

**Prevention > recovery:** Once flagged, harder to rebuild reach.

## Optimization Strategy

**Priority order:**
1. Avoid blocks at all costs (-148x)
2. Generate replies and reply loops (13-75x)
3. Maximize dwell time (quality content)
4. Space posts 2-4 hours apart (author diversity)
5. Stay within volume limits (spam prevention)
6. Avoid negative signals (not interested, mutes)

**Wrong strategy:**
- Chasing likes (0.5x value)
- High-volume posting (author diversity penalty + spam risk)
- Engagement bait (low dwell time)
- Repetitive patterns (spam detection)

**Right strategy:**
- Fewer, higher-quality posts
- Focus on generating replies
- Respond fast to create loops
- Optimize for dwell time
- Stay well under volume limits

## Measurement

**What matters:**
- Reply rate (not just like count)
- Reply loops (back-and-forth count)
- Profile clicks (curiosity generated)
- Follower growth rate
- Dwell time (inferred from engagement depth)

**What's misleading:**
- Like count alone (lowest-value signal)
- View count without engagement
- Follower count without engagement rate

**Track over time:**
- Engagement rate (replies/views)
- Reply loop frequency
- Negative signal rate (blocks, unfollows)
- Reach per post (views/followers)

## Algorithm Updates

X updates ranking algorithm periodically. Core principles remain:

- Engagement signals matter (replies > likes)
- Negative signals are powerful
- Quality > quantity
- Author diversity enforced
- Spam patterns detected

**Stay current:**
- Monitor X Engineering blog/account
- Test new content approaches
- Track performance changes
- Adjust strategy based on data


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mischasigtermans",
  "slug": "xai-plus",
  "displayName": "xAI Plus",
  "latest": {
    "version": "2.0.2",
    "publishedAt": 1770222274998,
    "commit": "https://github.com/clawdbot/skills/commit/262417ea01b35ff02f35528f8743bd4e39a58f86"
  },
  "history": []
}
```

### scripts/analyze.mjs

```
#!/usr/bin/env node
/**
 * analyze.mjs
 *
 * Analyze X content using xAI Grok:
 * - voice: Analyze account voice patterns
 * - trends: Research topic trends and angles
 * - post: Check post for AI signals and platform flags
 *
 * Examples:
 *   node {baseDir}/scripts/analyze.mjs voice @username
 *   node {baseDir}/scripts/analyze.mjs trends "AI agents"
 *   node {baseDir}/scripts/analyze.mjs post "Your draft post text"
 *   node {baseDir}/scripts/analyze.mjs post --url https://x.com/user/status/123
 */

import fs from "node:fs";
import os from "node:os";
import path from "node:path";

function usage(msg) {
  if (msg) console.error(msg);
  console.error(
    "Usage: analyze.mjs (voice|trends|post) <query> [--json] [--raw] [--model <id>] [--url <url>] [--days <n>]"
  );
  process.exit(2);
}

function readKeyFromClawdbotConfig() {
  try {
    const p = path.join(os.homedir(), ".clawdbot", "clawdbot.json");
    const raw = fs.readFileSync(p, "utf8");
    const j = JSON.parse(raw);

    return (
      process.env.XAI_API_KEY ||
      j?.env?.XAI_API_KEY ||
      j?.env?.vars?.XAI_API_KEY ||
      j?.skills?.entries?.["xai-plus"]?.apiKey ||
      j?.skills?.entries?.xai?.apiKey ||
      j?.skills?.entries?.["grok-search"]?.apiKey ||
      j?.skills?.entries?.["search-x"]?.apiKey ||
      null
    );
  } catch {
    return process.env.XAI_API_KEY || null;
  }
}

function readModelFromClawdbotConfig() {
  try {
    const p = path.join(os.homedir(), ".clawdbot", "clawdbot.json");
    const raw = fs.readFileSync(p, "utf8");
    const j = JSON.parse(raw);

    return (
      process.env.XAI_MODEL ||
      j?.env?.XAI_MODEL ||
      j?.env?.vars?.XAI_MODEL ||
      j?.skills?.entries?.["xai-plus"]?.model ||
      j?.skills?.entries?.xai?.model ||
      null
    );
  } catch {
    return process.env.XAI_MODEL || null;
  }
}

const args = process.argv.slice(2);
if (args.length < 2) usage();

const mode = args[0];
if (!["voice", "trends", "post"].includes(mode)) {
  usage(`Invalid mode: ${mode}`);
}

let queryParts = [];
let jsonOut = false;
let rawOut = false;
let model = readModelFromClawdbotConfig() || "grok-4-1-fast";
let days = 30;
let postUrl = null;

for (let i = 1; i < args.length; i++) {
  const a = args[i];
  if (a === "--json") jsonOut = true;
  else if (a === "--raw") rawOut = true;
  else if (a === "--model") {
    const v = args[++i];
    if (!v) usage("Missing value for --model");
    model = v;
  } else if (a === "--days") {
    const v = Number(args[++i]);
    if (!Number.isFinite(v) || v <= 0) usage("Bad value for --days");
    days = Math.floor(v);
  } else if (a === "--url") {
    const v = args[++i];
    if (!v) usage("Missing value for --url");
    postUrl = v;
  } else if (a.startsWith("-")) {
    usage(`Unknown flag: ${a}`);
  } else {
    queryParts.push(a);
  }
}

const query = queryParts.join(" ").trim();
if (!query && mode !== "post") usage("Missing query");
if (mode === "post" && !query && !postUrl) {
  usage("Post mode requires either text or --url");
}

const apiKey = readKeyFromClawdbotConfig();
if (!apiKey) {
  console.error(
    "Missing XAI_API_KEY. Set env var or add to ~/.clawdbot/clawdbot.json"
  );
  process.exit(1);
}

function isoDate(d) {
  const year = d.getFullYear();
  const month = String(d.getMonth() + 1).padStart(2, "0");
  const day = String(d.getDate()).padStart(2, "0");
  return `${year}-${month}-${day}`;
}

function computeDateRange(daysAgo) {
  const to = new Date();
  const from = new Date();
  from.setDate(from.getDate() - daysAgo);
  return { from_date: isoDate(from), to_date: isoDate(to) };
}

let prompt;
let tools = [];

if (mode === "voice") {
  const handle = query.replace(/^@/, "");
  const dateRange = computeDateRange(days);

  prompt = `Analyze the voice and writing patterns of @${handle} on X.

Use x_search to find their recent posts (last ${days} days).

Return ONLY valid JSON (no markdown) with this schema:
{
  "handle": "@${handle}",
  "analyzed_posts": number,
  "voice": {
    "tone": string,
    "personality": [string],
    "perspective": string,
    "energy_level": "high|medium|low"
  },
  "patterns": {
    "sentence_structure": [string],
    "vocabulary": [string],
    "formatting_quirks": [string],
    "recurring_phrases": [string]
  },
  "topics": [string],
  "best_posts": [
    {
      "url": string,
      "text": string,
      "why": string
    }
  ],
  "anti_patterns": [string]
}`;

  tools = [
    {
      type: "x_search",
      x_search: {
        from_date: dateRange.from_date,
        to_date: dateRange.to_date,
        allowed_x_handles: [handle],
      },
    },
  ];
} else if (mode === "trends") {
  const dateRange = computeDateRange(7);

  prompt = `Research trends and discussions about: ${query}

Use x_search to find recent conversations (last 7 days).

Return ONLY valid JSON (no markdown) with this schema:
{
  "topic": "${query}",
  "trends": [
    {
      "pattern": string,
      "description": string,
      "example_posts": [string]
    }
  ],
  "perspectives": [
    {
      "viewpoint": string,
      "supporters": [string]
    }
  ],
  "hashtags": [string],
  "key_accounts": [string],
  "posting_angles": [
    {
      "angle": string,
      "hook": string,
      "target_audience": string
    }
  ]
}`;

  tools = [
    {
      type: "x_search",
      x_search: {
        from_date: dateRange.from_date,
        to_date: dateRange.to_date,
      },
    },
  ];
} else if (mode === "post") {
  let postText = query;

  if (postUrl) {
    prompt = `Analyze this X post for quality and safety: ${postUrl}

Use x_search to fetch the post content, then check for:

AI DETECTION SIGNALS (score 0-10):
- Em-dashes (—) in casual posts (+2-3)
- Numbered lists in non-thread content (+2-3)
- Engagement bait closers: "What do you think?", "Would love your thoughts" (+2-3)
- Template phrases: "It's not X — it's Y", "Here's the thing:", "Let me be clear:" (+1-2)
- Perfect grammar throughout, no typos or fragments (+1-2)
- Formal vocabulary: "Certainly", "Indeed", "Furthermore" (+1 each)
- Hollow depth: sounds profound but says nothing specific (+1-2)
- Generic insights with no personal details or examples (+1-2)
- Missing human signals: no mess, no asides, no self-corrections (+1)

PLATFORM FLAG PATTERNS (score 0-10):
- Repetitive patterns across posts (high risk)
- Generic engagement bait questions (medium-high risk)
- Low-effort replies: "This!", "Great!", "So true!" (medium risk)
- Promotional spam or "DM me" (high risk)
- Template structures reused (high risk)

QUALITY SIGNALS (score 0-10):
- Specific details (names, dates, numbers, examples) (+)
- Authentic voice and genuine expression (+)
- Dense value worth re-reading (dwell time optimization) (+)
- Quotable standalone lines (+)

Return ONLY valid JSON (no markdown) with this schema:
{
  "post_url": "${postUrl}",
  "post_text": string,
  "ai_detection_score": number (0-10, 10=definitely AI),
  "ai_signals": [string],
  "platform_flag_score": number (0-10, 10=high risk),
  "platform_risks": [string],
  "quality_score": number (0-10, 10=excellent),
  "suggestions": [string]
}`;

    tools = [{ type: "x_search" }];
  } else {
    prompt = `Analyze this post draft for AI signals and platform flag patterns:

"${postText}"

AI DETECTION SIGNALS (score 0-10):
- Em-dashes (—) in casual posts (+2-3)
- Numbered lists in non-thread content (+2-3)
- Engagement bait closers: "What do you think?", "Would love your thoughts" (+2-3)
- Template phrases: "It's not X — it's Y", "Here's the thing:", "Let me be clear:" (+1-2)
- Perfect grammar throughout, no typos or fragments (+1-2)
- Formal vocabulary: "Certainly", "Indeed", "Furthermore" (+1 each)
- Hollow depth: sounds profound but says nothing specific (+1-2)
- Generic insights with no personal details or examples (+1-2)
- Missing human signals: no mess, no asides, no self-corrections (+1)

PLATFORM FLAG PATTERNS (score 0-10):
- Repetitive patterns that appear in multiple posts (high risk)
- Generic engagement bait questions (medium-high risk)
- Low-effort replies: "This!", "Great!", "So true!" (medium risk)
- Promotional spam or "DM me" (high risk)
- Template structures (high risk)

QUALITY SIGNALS (score 0-10):
- Specific details (names, dates, numbers, examples) (+)
- Authentic voice and genuine expression (+)
- Dense value worth re-reading (dwell time optimization) (+)
- Quotable standalone lines (+)

Return ONLY valid JSON (no markdown) with this schema:
{
  "post_text": "${postText.replace(/"/g, '\\"')}",
  "ai_detection_score": number (0-10, 10=definitely AI),
  "ai_signals": [string],
  "platform_flag_score": number (0-10, 10=high risk),
  "platform_risks": [string],
  "quality_score": number (0-10, 10=excellent),
  "suggestions": [string]
}`;
  }
}

const body = {
  model,
  input: [
    {
      role: "user",
      content: [{ type: "input_text", text: prompt }],
    },
  ],
  ...(tools.length ? { tools } : {}),
  store: false,
  temperature: 0,
};

const res = await fetch("https://api.x.ai/v1/responses", {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
    Authorization: `Bearer ${apiKey}`,
  },
  body: JSON.stringify(body),
});

if (!res.ok) {
  const t = await res.text().catch(() => "");
  console.error(`xAI API error: ${res.status} ${res.statusText}`);
  console.error(t.slice(0, 4000));
  process.exit(1);
}

const data = await res.json();

const text =
  data.output_text ||
  data?.output
    ?.flatMap((o) => (Array.isArray(o?.content) ? o.content : []))
    ?.find((c) => c?.type === "output_text" && typeof c?.text === "string")
    ?.text ||
  null;

if (!text) {
  if (jsonOut) {
    console.log(JSON.stringify({ mode, query, raw: data }, null, 2));
  } else {
    console.log(JSON.stringify(data, null, 2));
  }
  process.exit(0);
}

let parsed;
try {
  parsed = JSON.parse(text);
} catch {
  parsed = null;
}

if (jsonOut || !parsed) {
  console.log(parsed ? JSON.stringify(parsed, null, 2) : text.trim());
  if (rawOut) {
    console.error("\n--- RAW RESPONSE (debug) ---\n");
    console.error(JSON.stringify(data, null, 2));
  }
  process.exit(0);
}

if (mode === "voice") {
  console.log(`Voice Analysis: ${parsed.handle}`);
  console.log(`Analyzed ${parsed.analyzed_posts} posts\n`);
  console.log("Voice:");
  console.log(`  Tone: ${parsed.voice?.tone}`);
  console.log(`  Personality: ${parsed.voice?.personality?.join(", ")}`);
  console.log(`  Perspective: ${parsed.voice?.perspective}`);
  console.log(`  Energy: ${parsed.voice?.energy_level}\n`);
  console.log("Top Topics:");
  for (const t of parsed.topics || []) console.log(`  - ${t}`);
  console.log("\nBest Posts:");
  for (const p of parsed.best_posts || []) {
    console.log(`  - ${p.url}`);
    console.log(`    "${p.text}"`);
    console.log(`    Why: ${p.why}`);
  }
} else if (mode === "trends") {
  console.log(`Trend Research: ${parsed.topic}\n`);
  console.log("Trends:");
  for (const t of parsed.trends || []) {
    console.log(`  - ${t.pattern}`);
    console.log(`    ${t.description}`);
  }
  console.log("\nPosting Angles:");
  for (const a of parsed.posting_angles || []) {
    console.log(`  - ${a.angle}`);
    console.log(`    Hook: ${a.hook}`);
    console.log(`    Audience: ${a.target_audience}`);
  }
  console.log("\nKey Hashtags:", parsed.hashtags?.join(", "));
  console.log("Key Accounts:", parsed.key_accounts?.join(", "));
} else if (mode === "post") {
  console.log("Post Safety Check\n");
  console.log(`AI Detection: ${parsed.ai_detection_score}/10`);
  if (parsed.ai_signals?.length) {
    console.log("Signals:");
    for (const s of parsed.ai_signals) console.log(`  - ${s}`);
  }
  console.log(`\nPlatform Flag Risk: ${parsed.platform_flag_score}/10`);
  if (parsed.platform_risks?.length) {
    console.log("Risks:");
    for (const r of parsed.platform_risks) console.log(`  - ${r}`);
  }
  console.log(`\nQuality Score: ${parsed.quality_score}/10`);
  if (parsed.suggestions?.length) {
    console.log("Suggestions:");
    for (const s of parsed.suggestions) console.log(`  - ${s}`);
  }
}

if (rawOut) {
  console.error("\n--- RAW RESPONSE (debug) ---\n");
  console.error(JSON.stringify(data, null, 2));
}
```

### scripts/chat.mjs

```
#!/usr/bin/env node
/**
 * chat.mjs
 *
 * Chat with xAI Grok via Responses API.
 * Supports optional image attachments.
 *
 * Examples:
 *   node {baseDir}/scripts/chat.mjs "What is xAI?"
 *   node {baseDir}/scripts/chat.mjs --model grok-4-1-fast "Summarize today's AI news"
 *   node {baseDir}/scripts/chat.mjs --image ./pic.jpg "What's in this image?"
 *   node {baseDir}/scripts/chat.mjs --json "Return a JSON object with keys a,b"
 */

import fs from "node:fs";
import os from "node:os";
import path from "node:path";

function usage(msg) {
  if (msg) console.error(msg);
  console.error(
    "Usage: chat.mjs [--model <id>] [--json] [--raw] [--image <path>]... <prompt>"
  );
  process.exit(2);
}

function readKeyFromClawdbotConfig() {
  try {
    const p = path.join(os.homedir(), ".clawdbot", "clawdbot.json");
    const raw = fs.readFileSync(p, "utf8");
    const j = JSON.parse(raw);

    return (
      process.env.XAI_API_KEY ||
      j?.env?.XAI_API_KEY ||
      j?.env?.vars?.XAI_API_KEY ||
      j?.skills?.entries?.["xai-plus"]?.apiKey ||
      j?.skills?.entries?.xai?.apiKey ||
      j?.skills?.entries?.["grok-search"]?.apiKey ||
      j?.skills?.entries?.["search-x"]?.apiKey ||
      null
    );
  } catch {
    return process.env.XAI_API_KEY || null;
  }
}

function readModelFromClawdbotConfig() {
  try {
    const p = path.join(os.homedir(), ".clawdbot", "clawdbot.json");
    const raw = fs.readFileSync(p, "utf8");
    const j = JSON.parse(raw);

    return (
      process.env.XAI_MODEL ||
      j?.env?.XAI_MODEL ||
      j?.env?.vars?.XAI_MODEL ||
      j?.skills?.entries?.["xai-plus"]?.model ||
      j?.skills?.entries?.xai?.model ||
      null
    );
  } catch {
    return process.env.XAI_MODEL || null;
  }
}

function mimeFor(filePath) {
  const ext = path.extname(filePath).toLowerCase();
  if (ext === ".jpg" || ext === ".jpeg") return "image/jpeg";
  if (ext === ".png") return "image/png";
  if (ext === ".webp") return "image/webp";
  if (ext === ".gif") return "image/gif";
  return null;
}

function toDataUrl(filePath) {
  const mime = mimeFor(filePath);
  if (!mime) throw new Error(`Unsupported image type: ${filePath}`);
  const buf = fs.readFileSync(filePath);
  return `data:${mime};base64,${buf.toString("base64")}`;
}

function collectCitations(resp) {
  const out = new Set();
  if (Array.isArray(resp?.citations)) {
    for (const u of resp.citations) if (typeof u === "string" && u) out.add(u);
  }
  if (Array.isArray(resp?.output)) {
    for (const item of resp.output) {
      const content = Array.isArray(item?.content) ? item.content : [];
      for (const c of content) {
        const ann = Array.isArray(c?.annotations) ? c.annotations : [];
        for (const a of ann) {
          const url = a?.url || a?.web_citation?.url;
          if (typeof url === "string" && url) out.add(url);
        }
      }
    }
  }
  return [...out];
}

const args = process.argv.slice(2);
if (!args.length) usage();

let model = readModelFromClawdbotConfig() || process.env.GROK_MODEL || "grok-4-1-fast";
let jsonOut = false;
let rawOut = false;
let images = [];
let promptParts = [];

for (let i = 0; i < args.length; i++) {
  const a = args[i];
  if (a === "--model") {
    const v = args[++i];
    if (!v) usage("Missing value for --model");
    model = v;
  } else if (a === "--json") jsonOut = true;
  else if (a === "--raw") rawOut = true;
  else if (a === "--image") {
    const v = args[++i];
    if (!v) usage("Missing value for --image");
    images.push(v);
  } else if (a.startsWith("-")) usage(`Unknown flag: ${a}`);
  else promptParts.push(a);
}

const prompt = promptParts.join(" ").trim();
if (!prompt) usage("Missing <prompt>");

const apiKey = readKeyFromClawdbotConfig();
if (!apiKey) {
  console.error("Missing XAI_API_KEY.");
  process.exit(1);
}

const content = [{ type: "input_text", text: prompt }];
for (const img of images) {
  content.push({ type: "input_image", image_url: toDataUrl(img) });
}

const body = {
  model,
  input: [{ role: "user", content }],
  store: false,
};

const res = await fetch("https://api.x.ai/v1/responses", {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
    Authorization: `Bearer ${apiKey}`,
  },
  body: JSON.stringify(body),
});

if (!res.ok) {
  const t = await res.text().catch(() => "");
  console.error(`xAI API error: ${res.status} ${res.statusText}`);
  console.error(t.slice(0, 4000));
  process.exit(1);
}

const data = await res.json();
const text =
  data.output_text ||
  data?.output
    ?.flatMap((o) => (Array.isArray(o?.content) ? o.content : []))
    ?.find((c) => c?.type === "output_text" && typeof c?.text === "string")
    ?.text ||
  "";

if (jsonOut) {
  console.log(JSON.stringify({ model, prompt, text, citations: collectCitations(data) }, null, 2));
  if (rawOut) console.error(JSON.stringify(data, null, 2));
  process.exit(0);
}

console.log(text.trim());
const cites = collectCitations(data);
if (cites.length) {
  console.log("\nCitations:");
  for (const c of cites) console.log(`- ${c}`);
}

if (rawOut) {
  console.error("\n--- RAW RESPONSE (debug) ---\n");
  console.error(JSON.stringify(data, null, 2));
}
```

### scripts/grok_search.mjs

```
#!/usr/bin/env node
/**
 * grok_search.mjs
 *
 * Minimal xAI (Grok) search wrapper.
 * - Uses xAI Responses API (OpenAI-compatible)
 * - Lets Grok run server-side tools:
 *   - web_search (web)
 *   - x_search (X/Twitter)
 *
 * Usage:
 *   node scripts/grok_search.mjs "query" --web --json
 *   node scripts/grok_search.mjs "query" --x --days 7 --handles @clawdbot --json
 *   node scripts/grok_search.mjs "query" --x --from 2026-01-01 --to 2026-01-27 --json
 *   node scripts/grok_search.mjs "query" --x --links-only
 *   node scripts/grok_search.mjs "query" --x --raw --json
 */

import fs from "node:fs";
import os from "node:os";
import path from "node:path";

function usage(msg) {
  if (msg) console.error(msg);
  console.error(
    "Usage: grok_search.mjs <query> (--web|--x) [--json] [--text|--links-only] [--raw] [--model <id>] [--max <n>] [--days <n>] [--from YYYY-MM-DD] [--to YYYY-MM-DD] [--handles a,b] [--exclude a,b]"
  );
  process.exit(2);
}

function readKeyFromClawdbotConfig() {
  // Priority:
  // 1) env var
  // 2) clawdbot.json env.XAI_API_KEY
  // 3) clawdbot.json skills.entries.xai-plus.apiKey
  // 4) clawdbot.json skills.entries.xai.apiKey (fallback)
  // 5) clawdbot.json skills.entries.grok-search.apiKey (fallback)
  try {
    const p = path.join(os.homedir(), ".clawdbot", "clawdbot.json");
    const raw = fs.readFileSync(p, "utf8");
    const j = JSON.parse(raw);

    return (
      process.env.XAI_API_KEY ||
      j?.env?.XAI_API_KEY ||
      j?.env?.vars?.XAI_API_KEY ||
      j?.skills?.entries?.["xai-plus"]?.apiKey ||
      j?.skills?.entries?.xai?.apiKey ||
      j?.skills?.entries?.["grok-search"]?.apiKey ||
      j?.skills?.entries?.["search-x"]?.apiKey ||
      null
    );
  } catch {
    return process.env.XAI_API_KEY || null;
  }
}

function readModelFromClawdbotConfig() {
  // Priority:
  // 1) env var XAI_MODEL
  // 2) clawdbot.json env.XAI_MODEL
  // 3) clawdbot.json skills.entries.xai-plus.model
  // 4) clawdbot.json skills.entries.xai.model (fallback)
  try {
    const p = path.join(os.homedir(), ".clawdbot", "clawdbot.json");
    const raw = fs.readFileSync(p, "utf8");
    const j = JSON.parse(raw);

    return (
      process.env.XAI_MODEL ||
      j?.env?.XAI_MODEL ||
      j?.env?.vars?.XAI_MODEL ||
      j?.skills?.entries?.["xai-plus"]?.model ||
      j?.skills?.entries?.xai?.model ||
      null
    );
  } catch {
    return process.env.XAI_MODEL || null;
  }
}

const args = process.argv.slice(2);
if (args.length === 0) usage();

let queryParts = [];
let mode = null; // 'web' | 'x'
let jsonOut = false;
let rawOut = false;
let format = "json"; // json|text|links
let model = readModelFromClawdbotConfig() || "grok-4-1-fast";
let maxResults = 8;

// X-search filters
let days = null; // number
let fromDate = null; // YYYY-MM-DD
let toDate = null; // YYYY-MM-DD
let handles = []; // array of handles (no @)
let excludeHandles = [];

for (let i = 0; i < args.length; i++) {
  const a = args[i];
  if (a === "--web") mode = "web";
  else if (a === "--x") mode = "x";
  else if (a === "--json") jsonOut = true;
  else if (a === "--raw") rawOut = true;
  else if (a === "--links-only") format = "links";
  else if (a === "--text") format = "text";
  else if (a === "--model") {
    const v = args[++i];
    if (!v) usage("Missing value for --model");
    model = v;
  } else if (a === "--max") {
    const v = Number(args[++i]);
    if (!Number.isFinite(v) || v <= 0) usage("Bad value for --max");
    maxResults = Math.floor(v);
  } else if (a === "--days") {
    const v = Number(args[++i]);
    if (!Number.isFinite(v) || v <= 0) usage("Bad value for --days");
    days = Math.floor(v);
  } else if (a === "--from") {
    const v = args[++i];
    if (!v) usage("Missing value for --from");
    fromDate = v;
  } else if (a === "--to") {
    const v = args[++i];
    if (!v) usage("Missing value for --to");
    toDate = v;
  } else if (a === "--handles") {
    const v = args[++i];
    if (!v) usage("Missing value for --handles");
    handles = v
      .split(",")
      .map((h) => h.trim().replace(/^@/, ""))
      .filter(Boolean);
  } else if (a === "--exclude") {
    const v = args[++i];
    if (!v) usage("Missing value for --exclude");
    excludeHandles = v
      .split(",")
      .map((h) => h.trim().replace(/^@/, ""))
      .filter(Boolean);
  } else if (a.startsWith("-")) {
    usage(`Unknown flag: ${a}`);
  } else {
    queryParts.push(a);
  }
}

// default output is JSON (agent-friendly)
if (!jsonOut && format === "json") jsonOut = true;

const query = queryParts.join(" ").trim();
if (!query) usage("Missing <query>");
if (!mode) usage("Must specify --web or --x");

const apiKey = readKeyFromClawdbotConfig();
if (!apiKey) {
  console.error(
    "Missing XAI_API_KEY. Set env var or add env.XAI_API_KEY in ~/.clawdbot/clawdbot.json"
  );
  process.exit(1);
}

const toolType = mode === "x" ? "x_search" : "web_search";

function isoDate(d) {
  const year = d.getFullYear();
  const month = String(d.getMonth() + 1).padStart(2, "0");
  const day = String(d.getDate()).padStart(2, "0");
  return `${year}-${month}-${day}`;
}

function computeDateRange() {
  if (fromDate || toDate) {
    return {
      from_date: fromDate || undefined,
      to_date: toDate || undefined,
    };
  }
  if (days) {
    const to = new Date();
    const from = new Date();
    from.setDate(from.getDate() - days);
    return { from_date: isoDate(from), to_date: isoDate(to) };
  }
  return {};
}

const dateRange = computeDateRange();

// Prefer server-side tool params for X filtering (days/handles/exclude)
const tools =
  mode === "x"
    ? [
        {
          type: "x_search",
          x_search: {
            ...(dateRange.from_date ? { from_date: dateRange.from_date } : {}),
            ...(dateRange.to_date ? { to_date: dateRange.to_date } : {}),
            ...(handles.length ? { allowed_x_handles: handles } : {}),
            ...(excludeHandles.length
              ? { excluded_x_handles: excludeHandles }
              : {}),
          },
        },
      ]
    : [{ type: "web_search" }];

// We ask Grok to use the tool, and return strict JSON.
const prompt = `Use the provided ${toolType} tool to research: ${JSON.stringify(
  query
)}

Return ONLY valid JSON (no markdown) in this schema:
{
  "query": string,
  "mode": "${mode}",
  "results": [
    {
      "title": string|null,
      "url": string|null,
      "snippet": string|null,
      "author": string|null,
      "posted_at": string|null
    }
  ],
  "citations": [string]
}

Rules:
- results length <= ${maxResults}
- citations must be unique URLs
- for mode="x":
  - urls should be x.com links to the posts whenever possible
  - title can be "@handle" and snippet should contain the tweet text
  - posted_at should be ISO date/time if you can infer it, else null
- if you cannot find anything, return empty arrays (still valid JSON).`;

const body = {
  model,
  input: [
    {
      role: "user",
      content: [{ type: "input_text", text: prompt }],
    },
  ],
  tools,
  store: false,
  temperature: 0,
};

const res = await fetch("https://api.x.ai/v1/responses", {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
    Authorization: `Bearer ${apiKey}`,
  },
  body: JSON.stringify(body),
});

if (!res.ok) {
  const t = await res.text().catch(() => "");
  console.error(`xAI API error: ${res.status} ${res.statusText}`);
  console.error(t.slice(0, 4000));
  process.exit(1);
}

const data = await res.json();

// Try to extract the model's text.
const text =
  data.output_text ||
  // xAI responses: output is an array of events; the assistant message is usually later.
  data?.output
    ?.flatMap((o) => (Array.isArray(o?.content) ? o.content : []))
    ?.find((c) => c?.type === "output_text" && typeof c?.text === "string")
    ?.text ||
  null;

if (!text) {
  // fallback: emit whole response
  if (jsonOut) {
    console.log(JSON.stringify({ query, mode, raw: data }, null, 2));
  } else {
    console.log(JSON.stringify(data, null, 2));
  }
  process.exit(0);
}

function dedupeXCitations(urls) {
  // Dedupe by tweet id. Prefer canonical /<handle>/status/<id> over /i/status/<id>.
  function tweetInfo(u) {
    const m1 = u.match(/https?:\/\/(?:x\.com|twitter\.com)\/[^\/]+\/status\/(\d+)/i);
    if (m1) return { id: m1[1], kind: "status" };
    const m2 = u.match(/https?:\/\/(?:x\.com|twitter\.com)\/i\/status\/(\d+)/i);
    if (m2) return { id: m2[1], kind: "i" };
    return null;
  }

  // First pass: pick best URL per tweet id (first status wins; else first i/status).
  const best = new Map(); // id -> { url, kind }
  for (const u of urls) {
    const info = tweetInfo(u);
    if (!info) continue;
    const cur = best.get(info.id);
    if (!cur) best.set(info.id, { url: u, kind: info.kind });
    else if (cur.kind === "i" && info.kind === "status") best.set(info.id, { url: u, kind: info.kind });
  }

  // Second pass: preserve original order, emit only best url per id.
  const out = [];
  const seen = new Set();
  for (const u of urls) {
    const info = tweetInfo(u);
    if (info) {
      const b = best.get(info.id);
      if (b?.url === u && !seen.has(b.url)) {
        out.push(u);
        seen.add(b.url);
      }
      continue;
    }

    if (!seen.has(u)) {
      out.push(u);
      seen.add(u);
    }
  }

  return out;
}

function collectCitations(resp) {
  const out = new Set();

  // Some responses include a top-level citations array.
  if (Array.isArray(resp?.citations)) {
    for (const u of resp.citations) {
      if (typeof u === "string" && u) out.add(u);
    }
  }

  // Annotations inside output_text.
  if (Array.isArray(resp?.output)) {
    for (const item of resp.output) {
      if (!item) continue;
      const content = Array.isArray(item.content) ? item.content : [];
      for (const c of content) {
        const ann = Array.isArray(c?.annotations) ? c.annotations : [];
        for (const a of ann) {
          const url = a?.url || a?.web_citation?.url;
          if (typeof url === "string" && url) out.add(url);
        }
      }
    }
  }

  // Prefer X links for x_search when available.
  if (mode === "x") {
    const xLinks = [...out].filter((u) => /https?:\/\/(x\.com|twitter\.com)\//i.test(u));
    if (xLinks.length) return dedupeXCitations(xLinks);
  }

  return [...out];
}

function normalizeParsed(parsedObj) {
  const resultsRaw = Array.isArray(parsedObj?.results) ? parsedObj.results : [];
  const results = resultsRaw.slice(0, maxResults).map((r) => {
    const obj = r && typeof r === "object" ? r : {};
    return {
      title: obj.title ?? null,
      url: obj.url ?? null,
      snippet: obj.snippet ?? null,
      author: obj.author ?? null,
      posted_at: obj.posted_at ?? null,
    };
  });

  const citationsRaw = Array.isArray(parsedObj?.citations) ? parsedObj.citations : [];
  const citationsFromResp = collectCitations(data);
  let citationsMerged = [...new Set([...citationsRaw, ...citationsFromResp].filter(Boolean))];

  // Prefer citations that correspond to returned results, and cap the list.
  const resultUrls = results.map((r) => r?.url).filter((u) => typeof u === "string" && u);

  if (mode === "x") citationsMerged = dedupeXCitations(citationsMerged);

  const citations = [];
  const seen = new Set();
  for (const u of resultUrls) {
    if (!seen.has(u)) {
      citations.push(u);
      seen.add(u);
    }
  }
  for (const u of citationsMerged) {
    if (!seen.has(u)) {
      citations.push(u);
      seen.add(u);
    }
  }

  const cap = Math.max(12, maxResults * 3);
  const capped = citations.slice(0, cap);

  return {
    query: parsedObj?.query ?? query,
    mode: parsedObj?.mode ?? mode,
    results,
    citations: capped,
  };
}

// If the model complied, `text` should be JSON.
let parsed;
try {
  parsed = JSON.parse(text);
} catch {
  parsed = null;
}

if (jsonOut) {
  if (parsed) {
    console.log(JSON.stringify(normalizeParsed(parsed), null, 2));
  } else {
    // fallback: pass through
    console.log(text.trim());
  }
  if (rawOut) {
    console.error("\n--- RAW RESPONSE (debug) ---\n");
    console.error(JSON.stringify(data, null, 2));
  }
  process.exit(0);
}

if (!parsed) {
  console.log(text.trim());
  if (rawOut) console.error(JSON.stringify(data, null, 2));
  process.exit(0);
}

const normalized = normalizeParsed(parsed);
const citations = normalized.citations;
const results = normalized.results;

if (format === "links") {
  for (const c of citations) console.log(c);
  process.exit(0);
}

// Pretty, human output for terminal usage.
const lines = [];
lines.push(`Query: ${normalized.query}`);
lines.push(`Mode: ${normalized.mode}`);
lines.push("");

if (results.length) {
  lines.push("Results:");
  for (const r of results) {
    const title = r?.title || (r?.author ? String(r.author) : "(no title)");
    const url = r?.url || "";
    const snip = r?.snippet || "";
    const when = r?.posted_at ? `\n  ${r.posted_at}` : "";
    lines.push(`- ${title}${when}${url ? `\n  ${url}` : ""}${snip ? `\n  ${snip}` : ""}`);
  }
} else {
  lines.push("Results: (none)");
}

if (format !== "text" && citations.length) {
  lines.push("");
  lines.push("Citations:");
  for (const c of citations) lines.push(`- ${c}`);
}

console.log(lines.join("\n"));
if (rawOut) {
  console.error("\n--- RAW RESPONSE (debug) ---\n");
  console.error(JSON.stringify(data, null, 2));
}
```

### scripts/models.mjs

```
#!/usr/bin/env node
/**
 * models.mjs
 *
 * List available xAI models.
 *
 * Examples:
 *   node {baseDir}/scripts/models.mjs
 *   node {baseDir}/scripts/models.mjs --json
 */

import fs from "node:fs";
import os from "node:os";
import path from "node:path";

function usage(msg) {
  if (msg) console.error(msg);
  console.error("Usage: models.mjs [--json] [--raw]");
  process.exit(2);
}

function readKeyFromClawdbotConfig() {
  try {
    const p = path.join(os.homedir(), ".clawdbot", "clawdbot.json");
    const raw = fs.readFileSync(p, "utf8");
    const j = JSON.parse(raw);

    return (
      process.env.XAI_API_KEY ||
      j?.env?.XAI_API_KEY ||
      j?.env?.vars?.XAI_API_KEY ||
      j?.skills?.entries?.["xai-plus"]?.apiKey ||
      j?.skills?.entries?.xai?.apiKey ||
      j?.skills?.entries?.["grok-search"]?.apiKey ||
      j?.skills?.entries?.["search-x"]?.apiKey ||
      null
    );
  } catch {
    return process.env.XAI_API_KEY || null;
  }
}

const args = process.argv.slice(2);
let jsonOut = false;
let rawOut = false;
for (let i = 0; i < args.length; i++) {
  const a = args[i];
  if (a === "--json") jsonOut = true;
  else if (a === "--raw") rawOut = true;
  else if (a.startsWith("-")) usage(`Unknown flag: ${a}`);
}

const apiKey = readKeyFromClawdbotConfig();
if (!apiKey) {
  console.error("Missing XAI_API_KEY.");
  process.exit(1);
}

async function fetchJson(url) {
  const res = await fetch(url, {
    headers: {
      Authorization: `Bearer ${apiKey}`,
    },
  });
  const t = await res.text();
  if (!res.ok) throw new Error(`${res.status} ${res.statusText}: ${t.slice(0, 400)}`);
  return JSON.parse(t);
}

let data;
try {
  data = await fetchJson("https://api.x.ai/v1/language-models");
} catch {
  data = await fetchJson("https://api.x.ai/v1/models");
}

if (jsonOut) {
  console.log(JSON.stringify(data, null, 2));
  process.exit(0);
}

const rows = [];
if (Array.isArray(data?.data)) {
  for (const m of data.data) rows.push({ id: m.id, owned_by: m.owned_by, object: m.object });
} else if (Array.isArray(data)) {
  for (const m of data) rows.push({ id: m.id, owned_by: m.owned_by, object: m.object });
} else if (Array.isArray(data?.models)) {
  for (const m of data.models) rows.push({ id: m.id ?? m.model ?? m.name, owned_by: m.owned_by, object: m.object });
}

rows.sort((a, b) => String(a.id).localeCompare(String(b.id)));
for (const r of rows) console.log(r.id);

if (rawOut) {
  console.error("\n--- RAW ---\n");
  console.error(JSON.stringify(data, null, 2));
}
```

