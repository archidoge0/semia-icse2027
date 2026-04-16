# SWOT Analyzer

Run a structured SWOT analysis for any business, product, or strategic decision.

## Trigger
User asks for a SWOT analysis, competitive assessment, or strategic evaluation.

## Instructions

1. **Gather context** — Ask for (or infer from conversation):
   - Business/product name
   - Industry or market
   - Specific decision or initiative (optional)
   - Key competitors (optional)

2. **Research** — If web_search is available, look up:
   - Recent industry trends and market conditions
   - Competitor moves and positioning
   - Regulatory or macro factors

3. **Build the SWOT matrix**:

### Strengths (Internal, Positive)
- What advantages does this business/product have?
- What do they do better than competitors?
- What unique resources or capabilities exist?

### Weaknesses (Internal, Negative)
- Where are the gaps in capability or resources?
- What do competitors do better?
- What limitations exist (team, tech, capital)?

### Opportunities (External, Positive)
- What market trends favor this business?
- What underserved segments or needs exist?
- What partnerships or channels are untapped?

### Threats (External, Negative)
- What competitive pressures are increasing?
- What regulatory, economic, or tech shifts pose risk?
- What could disrupt the current model?

4. **Score each item** — Rate impact (1-5) and likelihood (1-5). Calculate priority = impact × likelihood.

5. **Strategic recommendations**:
   - **SO strategies** (use Strengths to capture Opportunities)
   - **WO strategies** (address Weaknesses to unlock Opportunities)
   - **ST strategies** (use Strengths to mitigate Threats)
   - **WT strategies** (address Weaknesses to reduce Threat exposure)

6. **Output format**:

```
## SWOT Analysis: [Business/Product]

### Strengths
| # | Factor | Impact | Likelihood | Priority |
|---|--------|--------|------------|----------|
| 1 | ...    | 4      | 5          | 20       |

### Weaknesses
(same format)

### Opportunities
(same format)

### Threats
(same format)

### Strategic Moves
1. **[SO] ...** — leverage X strength to capture Y opportunity
2. **[WO] ...** — fix X weakness to unlock Y opportunity
3. **[ST] ...** — use X strength to defend against Y threat
4. **[WT] ...** — shore up X weakness before Y threat materializes

### Bottom Line
One paragraph: what's the single most important strategic move right now and why.
```

## Tips
- Be specific, not generic. "Strong brand" is weak. "73% unaided brand recall in target demo" is strong.
- Challenge assumptions. If the user says "no weaknesses," push back.
- Prioritize ruthlessly. 3 high-priority items beat 15 medium ones.
- Time-bound where possible. "Opportunity window closes Q3 2026" is actionable.

## [Additional Markdown]

### README.md

# SWOT Analyzer 🖤💛

Structured SWOT analysis for your AI agent. Drop it in and get prioritized strategic assessments with scored impact matrices and actionable recommendations.

## What it does

- Runs a full Strengths / Weaknesses / Opportunities / Threats analysis
- Scores each factor by impact × likelihood for real prioritization
- Generates SO/WO/ST/WT cross-strategies (not just a list — actual moves)
- Uses web search to pull in current market data when available
- Challenges weak inputs — no "everything is fine" analyses

## Install

```bash
clawhub install afrexai-swot-analyzer
```

## Usage

Just ask your agent to run a SWOT analysis on anything:

- "Run a SWOT on our Q2 product launch"
- "SWOT analysis for entering the healthcare vertical"
- "Analyze our competitive position vs [competitor]"

The skill handles the rest — gathering context, researching, scoring, and recommending.

## Output

You get a scored matrix with prioritized strategic moves, not just four bullet-point lists. Each item is rated impact × likelihood so you know what to act on first.

## Part of the AfrexAI toolkit

Built by the team behind [AfrexAI Context Packs](https://afrexai-cto.github.io/context-packs/) — drop-in knowledge bundles that make AI agents actually useful from day one. Industry-specific packs available for fintech, healthcare, legal, construction, and more.

Free tools:
- [AI Revenue Calculator](https://afrexai-cto.github.io/ai-revenue-calculator/) — see if AI agents make financial sense for your team
- [Agent Setup Wizard](https://afrexai-cto.github.io/agent-setup/) — get configured in 5 minutes


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "1kalin",
  "slug": "afrexai-swot-analyzer",
  "displayName": "SWOT Analyzer",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770952408674,
    "commit": "https://github.com/openclaw/skills/commit/21eee72c230af7fdbd83558c994e4896bba1b5ce"
  },
  "history": []
}
```

