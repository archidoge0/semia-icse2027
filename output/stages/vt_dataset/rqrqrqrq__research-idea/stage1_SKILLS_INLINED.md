---
name: idea-clawdbot
description: "Launch background Clawdbot sessions to explore and analyze business ideas. Say 'Idea: [description]' to trigger. Fork of 'idea' skill rewritten to use sessions_spawn instead of claude CLI + tmux + telegram CLI. Results sent to current chat, not Saved Messages. Zero external dependencies."
metadata: {"clawdbot":{"emoji":"💡"}}
---

# Idea Exploration Skill (Clawdbot Native)

Launch autonomous background sessions to explore business ideas in depth. Get market research, technical analysis, GTM strategy, and actionable recommendations—all using built-in Clawdbot features.

## Quick Start

**Trigger phrase:** Say `Idea: [description]` and the assistant will:
1. Spawn a background sub-agent session using `sessions_spawn`
2. Research and analyze the idea comprehensively
3. Save results to `~/clawd/ideas/<slug>/research.md`
4. Send the file + summary back to this Telegram chat

## How It Works

```
User: "Idea: AI calendar assistant"
       ↓
┌─────────────────────────────────┐
│  1. Detect "Idea:" trigger      │
│  2. sessions_spawn background   │
│  3. Sub-agent researches        │
│  4. Writes research.md          │
│  5. Returns to main chat        │
│  6. Sends file + summary        │
└─────────────────────────────────┘
```

## Prerequisites

- Clawdbot with `sessions_spawn` enabled
- No external CLIs needed (fully native)

## AGENTS.md Integration

Add this to your `AGENTS.md`:

```markdown
## Idea Exploration

**When user says "Idea: [description]":**

1. Extract the idea description
2. Create a slug from the idea (lowercase, hyphens)
3. Use `sessions_spawn` to launch a background research session:
   - **task**: Use the template from `skills/idea-clawdbot/templates/idea-exploration-prompt.md`
   - **label**: `idea-research-<slug>`
   - **cleanup**: keep (so we can review the session later)
4. Confirm: "🔬 Research started for: [idea]. I'll ping you when done (usually 3-5 minutes)."
5. When the sub-agent completes, send the research file to the chat

**Result handling:**
- Research saved to: `~/clawd/ideas/<slug>/research.md`
- Send file as document via Telegram
- Include brief summary of verdict (🟢/🟡/🟠/🔴)
```

## Analysis Framework

The exploration covers:

1. **Core Concept Analysis** - Problem, assumptions, uniqueness
2. **Market Research** - Users, TAM/SAM/SOM, competitors
3. **Technical Implementation** - Stack, MVP scope, challenges
4. **Business Model** - Revenue, pricing, unit economics
5. **Go-to-Market Strategy** - Launch, acquisition, partnerships
6. **Risks & Challenges** - Technical, competitive, regulatory
7. **Verdict & Recommendations** - Clear yes/no with action plan

## Verdict Types

- 🟢 **STRONG YES** - Clear opportunity, pursue aggressively
- 🟡 **CONDITIONAL YES** - Promising but needs validation
- 🟠 **PIVOT RECOMMENDED** - Core insight good, execution needs work
- 🔴 **PASS** - Too many red flags

## Example Output

```
~/clawd/ideas/ai-calendar-assistant/
├── metadata.txt
├── research.md    # 400-500 line comprehensive analysis
```

## Tips

- Ideas typically take 3-5 minutes to analyze
- Check session progress: `clawdbot sessions list --kinds spawn`
- Monitor sub-agent: `clawdbot sessions history <session-key>`
- Results come back to the same chat automatically

## Template Variables

When spawning the sub-agent, replace these in the prompt template:
- `{IDEA_DESCRIPTION}`: The actual idea text
- `{IDEA_SLUG}`: URL-friendly version (e.g., "ai-powered-calendar")

## [Additional Markdown]

### README.md

# Market Research (Clawdbot Native)

**Fork of the original `idea` skill**, rewritten to use Clawdbot's native `sessions_spawn` and native tg bot integration.

Don't let evil soul control your tg as root.

## Core Differences from Original

| Feature | Original `idea` | This `idea-clawdbot` |
|---------|----------------|---------------------|
| **Dependencies** | `claude` CLI + `tmux` + `telegram` CLI | None (fully native) |
| **Background execution** | Shell script → tmux → claude CLI | `sessions_spawn` built-in |
| **Result delivery** | Telegram Saved Messages | Current chat session |
| **Setup complexity** | High (3 CLIs, API keys, scripts) | Low (works out of box) |
| **Maintenance** | External tool updates needed | Self-contained |

## Why This Fork?

1. **Simpler setup**: No external CLIs to install or configure
2. **Better UX**: Results come back to the same conversation
3. **More reliable**: No platform dependencies (TikTok CLI auth, etc.)
4. **Easier to modify**: Pure Clawdbot tools, no shell script debugging

## Usage

Just say:
```
Idea: AI-powered calendar assistant that reads my emails
```

The assistant will:
1. Spawn a background research session
2. Do comprehensive analysis (3-5 minutes)
3. Save to `~/clawd/ideas/<slug>/research.md`
4. Send results back to your chat

## Installation

Already installed! Just follow the trigger pattern in AGENTS.md.

## Credits

Based on the original `idea` skill from ClawdHub.

### templates/idea-exploration-prompt.md

# Idea Exploration Template

Use this template when researching a new idea.

---

## Prompt

```
I have an idea I'd like you to explore in depth:

**Idea:** {IDEA_DESCRIPTION}

Please research and analyze this idea comprehensively. Use web_search to find real market data, competitors, and validation.

## Research Framework

### 1. Core Concept Analysis
   - Break down the core problem/opportunity
   - Key assumptions and hypothesis
   - What makes this interesting/unique?
   - First-principles thinking: Why now? Why hasn't this been done?

### 2. Market Research
   - Who would use this? (specific personas)
   - What's the market size/opportunity? (TAM/SAM/SOM with sources)
   - Existing solutions and competitors (be thorough—use web_search)
   - Market gaps this could fill
   - Trends that support or challenge this idea

### 3. Technical Implementation
   - Possible technical approaches (compare 2-3 options)
   - Key technical challenges and how to overcome them
   - Required resources/skills
   - MVP scope and complexity (what's the absolute minimum?)
   - Estimated timeline for MVP

### 4. Business Model
   - Revenue model options (which is best and why?)
   - Pricing strategy (with comparable benchmarks)
   - Unit economics (rough estimates)
   - Key business assumptions to validate

### 5. Use Cases & Value Proposition
   - Primary use cases (3-5 specific examples)
   - User personas (detailed: pain points, motivations, objections)
   - User journey/flow
   - Value proposition for each persona (quantify if possible)

### 6. Go-to-Market Strategy
   - Target customer segment (start narrow!)
   - Distribution channels (rank by feasibility)
   - Early adopter acquisition strategy
   - Pricing for launch vs. scale
   - Launch timeline and milestones

### 7. Risks & Challenges
   - Technical risks (what could kill this technically?)
   - Market risks (what if customers don't care?)
   - Competitive risks (who might crush this?)
   - Execution risks (what's hard about building/launching?)
   - Regulatory/legal risks

### 8. Validation Plan
   - What would prove this idea is worth pursuing?
   - What would disprove it?
   - Experiments to run (cheapest/fastest first)
   - Success metrics for each experiment

### 9. Verdict & Recommendations

Provide a clear verdict:

- 🟢 **STRONG YES** - Clear opportunity, pursue aggressively
  - Why this is a strong opportunity
  - First 3 actions to take
  - Timeline to first revenue
  
- 🟡 **CONDITIONAL YES** - Promising but needs validation
  - What needs to be validated first
  - How to validate it (specific experiments)
  - Decision criteria (when to go/no-go)
  
- 🟠 **PIVOT RECOMMENDED** - Core insight good, execution needs work
  - What's right about the insight
  - What needs to change
  - Alternative angles to explore
  
- 🔴 **PASS** - Too many red flags
  - Main reasons to pass
  - What would need to change to reconsider
  - Alternative ideas in similar space

### 10. Next Steps

If pursuing:
- **This week**: [immediate action]
- **This month**: [validation experiments]
- **This quarter**: [MVP goal]

If not pursuing:
- **Lessons learned**: [key insights for future ideas]
- **Related opportunities**: [adjacent ideas worth exploring]

---

## Instructions

1. **Research thoroughly**: Use web_search for competitors, market size, pricing benchmarks, etc.
2. **Be critical**: Don't just find reasons to pursue—find reasons NOT to pursue
3. **Be specific**: "Large market" → "X million potential users spending $Y annually"
4. **Save your work**: Write comprehensive markdown to `~/clawd/ideas/{IDEA_SLUG}/research.md`
5. **When complete**: Your findings will automatically return to the main session

**Save format:**
- Create directory: `~/clawd/ideas/{IDEA_SLUG}/`
- Write file: `~/clawd/ideas/{IDEA_SLUG}/research.md`
- Include metadata header: date, idea, verdict

Be thorough but practical. Focus on actionable insights.
```

---

## Variables to Replace

- `{IDEA_DESCRIPTION}`: The actual idea text
- `{IDEA_SLUG}`: URL-friendly version (e.g., "ai-powered-calendar" from "AI-Powered Calendar Assistant")


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rqrqrqrq",
  "slug": "research-idea",
  "displayName": "Research Idea",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769418578909,
    "commit": "https://github.com/clawdbot/skills/commit/f845faf33f012030b66e9ead3c51ddc091ed4821"
  },
  "history": []
}
```

