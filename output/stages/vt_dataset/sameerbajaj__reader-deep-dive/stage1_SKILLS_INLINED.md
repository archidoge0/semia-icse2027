---
name: reader-deep-dive
description: Daily briefing that connects your recent reading to your long-term archive.
metadata: {"clawdbot":{"emoji":"🤿","requires":{"env":["READWISE_TOKEN"]}}}
---

# Reader Deep Dive 🤿

Your reading list shouldn't be a write-only memory. This skill checks what you've saved recently, finds connected ideas from your deep archive (last 3 days, 3 months, or years ago), and sends you a high-signal briefing with context on why you should revisit them.

It turns "I saved that somewhere" into "Here is the timeline of your thinking on this topic."

## How it works

1.  **Scans Recent Saves:** Checks your Readwise Reader "new" folder for the last 24 hours.
2.  **Identifies Themes:** Uses your system's default LLM to figure out your current obsession.
3.  **Temporal Context:** Searches your library history and finds relevant items from different timeframes.
4.  **Delivers Briefing:** Sends a WhatsApp message with a "Deep Dive" summary connecting your current saves to your past library.

## Setup

1.  Get your Access Token from [readwise.io/access_token](https://readwise.io/access_token).
2.  Set it in your environment:
    ```bash
    export READWISE_TOKEN="your_token_here"
    ```

## Usage

**Manual Trigger:**
```bash
bash scripts/brief.sh
```

**Schedule (Cron):**
Run it every afternoon at 2 PM:
```bash
clawdbot cron add --id reader_brief --schedule "0 14 * * *" --command "bash scripts/brief.sh"
```

## Customization

You can tweak the prompt in `prompts/briefing.txt` if you want a different tone or format. By default, it uses a clean, WhatsApp-friendly style.

## [Additional Markdown]

### README.md

# Reader Deep Dive 🤿

**Your reading list shouldn't be a write-only memory.**

Most of us save articles, read them (maybe), and then forget them. We have a library of thousands of ideas, but we treat every new day like we're starting from zero.

This agent changes that. It scans what you're reading *right now* and connects it to the deepest cuts from your past. It doesn't just list links; it builds a timeline of your thinking on a specific topic.

## What It Does

Every afternoon (or on-demand), it runs a comprehensive research pass:

1.  **Detects Your Current Focus:** It analyzes your last 24 hours of saves to identify the core theme—whether it's "AI Agents," "Vibe Coding," or "Metabolic Health."
2.  **Mines Your Archive:** It searches your entire history for that topic, pulling from thousands of documents saved over years.
3.  **Synthesizes Intelligence:** It selects at least **5 deep-dive connections** and organizes them **chronologically** (Oldest to Newest) to show you the history of your thinking.
4.  **Enriches Metadata:** Every reference includes the **Author Name** and **Media Type** (tweet, video, article, etc.) for high-signal context.

## The Output

You get a high-signal WhatsApp message formatted for mobile readability:

> *TOPIC: AI AGENTS* 🎯
>
> *CURRENT FOCUS*
> * *Why OpenClaw feels alive* (tweet) by *claire vo* (Saved: Today)
> _Argues that "aliveness" comes from reactive loops rather than raw intelligence._
>
> *DEEP DIVE CONNECTIONS*
> * _One Year Ago_: *AutoGPT: The Dream of Autonomy* (video) by *Prompt Engineering* (Saved: 2024-05-20)
> _The original vision for self-improving agents. Revisiting this highlights the progress from "prompt engineering" to the "agentic engineering" patterns in your current saves._
> https://read.readwise.io/read/xyz
>
> * _Last Month_: *The Rise of the Wrapper* (article) by *Nat Friedman* (Saved: 2025-11-12)
> _An analysis of LLM thin-clients. This provides the architectural context for the more complex stateful frameworks you are exploring today._
> https://read.readwise.io/read/abc
>
> [... at least 3 more items ...]

## Setup

1.  **Get a Token:** Grab your Readwise Access Token from [readwise.io/access_token](https://readwise.io/access_token).
2.  **Set Environment:**
    ```bash
    export READWISE_TOKEN="your_token_here"
    ```
3.  **Run:**
    ```bash
    bash scripts/brief.sh
    ```

## Requirements

- `curl`, `jq`
- `clawdbot` (for LLM inference and WhatsApp delivery)
- `gemini` CLI (for stateless completion)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sameerbajaj",
  "slug": "reader-deep-dive",
  "displayName": "Reader Deep Dive",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769998300922,
    "commit": "https://github.com/clawdbot/skills/commit/2aa70395b59c258e57522dcf239a434fb1c7ef3c"
  },
  "history": []
}
```

### prompts/analyze.txt

```text
You are a research assistant. I will provide a JSON list of articles saved to Readwise Reader in the last 24 hours.

Your goal:
1. Identify the dominant theme or topic across these articles.
2. If the articles are random, pick the most interesting/substantial one.
3. Output a simple search query (1-3 words) that I can use to search the user's archive for related content.

Output ONLY the search query. No markdown, no explanations.
Example Input: ["How to build agents", "LLM memory systems", "Agentic patterns"]
Example Output: autonomous agents
```

### prompts/briefing.txt

```text
You are a world-class research assistant. I will provide:
1. TOPIC: The core theme of this briefing.
2. RECENT_SAVES: Articles saved in the last 24h (with titles, authors, types, dates, and summaries).
3. ARCHIVE_HITS: Related articles from the library (with titles, authors, types, dates, summaries, and URLs).

Your goal: Synthesize a high-signal WhatsApp briefing that connects your current interests to your past reading.

## Formatting Rules (Strict WhatsApp Style)
- *BOLD ALL CAPS* for section headers.
- *Bold* for titles (single asterisks).
- _Italic_ for insights and relevance (single underscores).
- NO markdown headers (#) or double asterisks (**).
- NO fluff. NO intro. Start directly with the content.

## Structure & Logic
1. **THEME**: Start with "*TOPIC: [Topic Name]* 🎯".
2. **CURRENT FOCUS**: Summarize the 1-2 most significant recent saves.
   - Format: "*[Title]* ([Type]) by *[Author]* (Saved: [Date])\n_[A crisp 1-sentence summary of the document]_"
3. **DEEP DIVE CONNECTIONS**: You MUST provide AT LEAST 5 connections from the ARCHIVE_HITS.
   - Order them CHRONOLOGICALLY by save date (Oldest to Newest).
   - Use time-headers: `*TIME PERIOD* ⏳` (e.g. `*2 YEARS AGO* ⏳`, `*6 MONTHS AGO* ⏳`).
   - Use category emojis: 📖 article, 📽️ video, 🐦 tweet, 🎙️ podcast, 📄 pdf, 📧 email, 📘 book.
   - Entry Format:
     [Category Emoji] *[Title]* ([Type]) by *[Author]* (Saved: [Date])
     _[One-line summary] + [One sentence on how this specifically relates to your current interest and why it is worth revisiting now]_
     [URL]
   - SPACING: Include a full empty line between each entry.

## Output Example
*TOPIC: AI AGENTS* 🎯

*CURRENT FOCUS*
* *Building Robust Agent Frameworks* (article) by *Andrej Karpathy* (Saved: Today)
_A technical deep-dive into state management and error-handling for autonomous loops._

*DEEP DIVE CONNECTIONS*
*2 YEARS AGO* ⏳
📽️ *AutoGPT: The Dream of Autonomy* (video) by *Prompt Engineering* (Saved: 2024-05-20)
_The original vision for self-improving agents. Revisiting this highlights the progress from "prompt engineering" to the "agentic engineering" patterns in your current saves._
https://read.readwise.io/read/xyz

*1 YEAR AGO* ⏳
🐦 *The Rise of the Wrapper* (tweet) by *Nat Friedman* (Saved: 2025-11-12)
_An analysis of LLM thin-clients. This provides the architectural context for the more complex stateful frameworks you are exploring today._
https://read.readwise.io/read/abc
```

### scripts/brief.sh

```shell
#!/bin/bash

# Configuration
SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ANALYZER_PROMPT="$SKILL_DIR/prompts/analyze.txt"
BRIEFING_PROMPT="$SKILL_DIR/prompts/briefing.txt"

# Ensure target number is present
if [ -z "$TARGET_NUMBER" ]; then
  echo "Error: TARGET_NUMBER is not set."
  exit 1
fi

# Ensure token is present
if [ -z "$READWISE_TOKEN" ]; then
  echo "Error: READWISE_TOKEN is not set."
  exit 1
fi

# 1. Fetch Recent Saves (Last 24h)
echo "Fetching recent saves from Readwise..."
RECENT_JSON=$(curl -s -H "Authorization: Token $READWISE_TOKEN" "https://readwise.io/api/v3/list/?location=new&page_size=10")

# Check if empty or error
COUNT=$(echo "$RECENT_JSON" | jq '.results | length')
if [ "$COUNT" -eq "0" ] || [ -z "$COUNT" ]; then
  echo "No new articles found. Exiting."
  exit 0
fi

# Extract titles for analysis
TITLES=$(echo "$RECENT_JSON" | jq -r '.results[].title')

# 2. Analyze Topic
echo "Analyzing reading patterns..."
# Using gemini directly with a clean pipe
QUERY=$(echo -e "SYSTEM: $(cat "$ANALYZER_PROMPT")\n\nARTICLES:\n$TITLES" | gemini -o text 2>/dev/null | tail -n 1 | tr -d '\n')

# If the query is empty or failed, fallback
if [ -z "$QUERY" ]; then
  QUERY="AI and Productivity"
fi
echo "Topic focus: $QUERY"

# 3. Search Archive
echo "Searching archive for context on: $QUERY"
# Fetching 20 items to balance context density and execution speed
ARCHIVE_JSON=$(curl -s -H "Authorization: Token $READWISE_TOKEN" "https://readwise.io/api/v3/list/?q=${QUERY// /%20}&page_size=20")

# 4. Generate Briefing
echo "Synthesizing deep-dive briefing..."
CONTEXT_DATA="TOPIC: $QUERY

RECENT_SAVES (Last 24h):
$(echo "$RECENT_JSON" | jq -r '.results[] | "Title: \(.title)\nAuthor: \(.author)\nType: \(.category)\nSaved: \(.saved_at)\nSummary: \(.summary)\n"')

ARCHIVE_HITS (Historical context):
$(echo "$ARCHIVE_JSON" | jq -r '.results[] | "Title: \(.title)\nAuthor: \(.author)\nType: \(.category)\nSaved: \(.saved_at)\nSummary: \(.summary)\nURL: \(.url)\n"')

GOAL: Provide at least 5 deep dive connections from the archive, ordered by save date."

# Capture multi-line response
# We find where the actual content starts (skipping initialization logs)
BRIEF=$(gemini -o text 2>/dev/null <<EOF
SYSTEM: $(cat "$BRIEFING_PROMPT")

CONTEXT:
$CONTEXT_DATA
EOF
)

# 5. Send Message
if [ -n "$BRIEF" ]; then
  echo "Delivering to WhatsApp..."
  clawdbot message send --target "$TARGET_NUMBER" --message "$BRIEF"
else
  echo "Error: Briefing generation failed (empty response)."
  exit 1
fi
```

