---
name: meeting-autopilot
description: >
  Turn meeting transcripts into operational outputs — action items, decisions,
  follow-up email drafts, and ticket drafts. Not a summarizer. An operator.
  Accepts VTT, SRT, or plain text. Multi-pass LLM extraction.
version: 0.1.1
author: Anvil AI
tags: [meetings, productivity, action-items, email-drafts, transcripts, operations, discord, discord-v2]
---

# ✈️ Meeting Autopilot

Turn meeting transcripts into structured operational outputs — NOT just summaries.

## Activation

This skill activates when the user mentions:
- "meeting transcript", "meeting notes", "meeting autopilot"
- "action items from meeting", "meeting follow-up"
- "process this transcript", "analyze this meeting"
- "extract decisions from meeting", "meeting email draft"
- Uploading or pasting a VTT, SRT, or text transcript

## Permissions

```yaml
permissions:
  exec: true          # Run extraction scripts
  read: true          # Read transcript files
  write: true         # Save history and reports
  network: true       # LLM API calls (Anthropic or OpenAI)
```

## Requirements

- **bash**, **jq**, **python3**, **curl** (typically pre-installed)
- **ANTHROPIC_API_KEY** or **OPENAI_API_KEY** environment variable

## Agent Workflow

### Step 1: Get the Transcript

Ask the user for their meeting transcript. Accept any of:
- A **file path** to a VTT, SRT, or TXT file
- **Pasted text** directly in the conversation
- A **file upload**

The skill auto-detects the format (VTT, SRT, or plain text).

**Important:** This skill does NOT do audio transcription. If the user has an audio/video file, suggest they use:
- Zoom/Google Meet/Teams built-in transcription
- Otter.ai or Fireflies.ai for recording + transcription
- `whisper.cpp` for local transcription

### Step 2: Get Optional Context

Ask for (but don't require):
- **Meeting title** — helps with email subject lines and report headers
- If not provided, the skill derives it from the filename or uses "Meeting [date]"

### Step 3: Run the Autopilot

Save the transcript to a temporary file if pasted, then run:

```bash
bash "$SKILL_DIR/scripts/meeting-autopilot.sh" <transcript_file> --title "Meeting Title"
```

Or from stdin:
```bash
echo "$TRANSCRIPT" | bash "$SKILL_DIR/scripts/meeting-autopilot.sh" - --title "Meeting Title"
```

The script handles all three passes automatically:
1. **Parse** — normalize the transcript format
2. **Extract** — pull out decisions, action items, questions via LLM
3. **Generate** — create email drafts, ticket drafts, beautiful report

### Step 4: Present the Report

The script outputs a complete Markdown report to stdout. Present it directly — the formatting is designed to look great in Slack, email, or any Markdown renderer.

The report includes:
- 📊 Overview table (counts by category)
- ✅ Decisions with rationale
- 📋 Action items table (owner, deadline, status)
- ❓ Open questions
- 🅿️ Parking lot items
- 📧 Follow-up email draft(s) — ready to send
- 🎫 Ticket/issue drafts — ready to file

### Discord v2 Delivery Mode (OpenClaw v2026.2.14+)

When the conversation is happening in a Discord channel:

- Send a compact first summary (decision count, action-item count, top owners), then ask if the user wants full report sections.
- Keep the first response under ~1200 characters and avoid long tables in the first message.
- If Discord components are available, include quick actions:
  - `Show Action Items`
  - `Show Follow-Up Email Draft`
  - `Show Ticket Drafts`
- If components are not available, provide the same follow-ups as a numbered list.
- Prefer short follow-up chunks (<=15 lines per message) for long reports.

### Step 5: Offer Next Steps

After presenting the report, offer:
1. "Want me to refine any of the email drafts?"
2. "Should I adjust any action item assignments?"
3. "Want to save this report to a file?"
4. "I can also process another meeting — transcripts from different meetings build up a tracking history."

### Error Handling

| Situation | Behavior |
|-----------|----------|
| No API key set | Print branded error with setup instructions |
| Transcript too short (<20 chars) | Suggest pasting more content or checking file path |
| Empty LLM response | Report API issue, suggest checking key/network |
| No items extracted | Report "meeting may not have had actionable content" — still show key points if any |
| Unsupported file format | Suggest --format txt to force plain text parsing |

### Notes for the Agent

- **The report is the star.** Present it in full. Don't summarize the summary.
- **Follow-up emails are the WOW moment.** Highlight them — they're ready to copy and send.
- **Be proactive:** After the report, suggest specific improvements based on what was found.
- **Cross-meeting tracking:** Items are automatically saved to `~/.meeting-autopilot/history/`. Mention this — it's a preview of the v1.1 feature that tracks commitments across meetings.
- If the transcript has no speaker labels, mention that adding "Speaker: text" format improves attribution accuracy.

## References

- `scripts/meeting-autopilot.sh` — Main orchestrator (the only entry point you need)
- `scripts/parse-transcript.sh` — Transcript parser (VTT/SRT/TXT → JSONL)
- `scripts/extract-items.sh` — LLM extraction + classification
- `scripts/generate-outputs.sh` — Operational output generation + report formatting

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## 0.1.1 (2026-02-16)

### Added
- Discord v2 delivery guidance in `SKILL.md` for OpenClaw v2026.2.14+:
  - Compact first response for meeting outcomes
  - Component-style quick actions
  - Numbered fallback when components are unavailable
- `discord` and `discord-v2` tags in skill metadata

### Changed
- Metadata normalization: `author` set to `CacheForge`.
- README: added "OpenClaw Discord v2 Ready" compatibility section.
- Script and metadata versions bumped to `0.1.1`.

### Fixed
- Added URL scheme validation for custom `ANTHROPIC_API_URL` / `OPENAI_API_URL` (http/https only) before API calls.

## 0.1.0 (2026-02-15)

### Added
- Initial release
- **Transcript parsing:** VTT, SRT, and plain text format support with auto-detection
- **Multi-pass LLM extraction:** decisions, action items, open questions, parking lot, key points
- **Follow-up email drafts:** professional, ready-to-send email generation
- **Ticket/issue drafts:** Jira/Linear/GitHub-ready descriptions for each action item
- **Beautiful Markdown report:** screenshot-ready output with tables, emoji indicators, and structured sections
- **Cross-meeting history:** extracted items stored locally at `~/.meeting-autopilot/history/` as JSON
- **Dual API support:** works with Anthropic (Claude) or OpenAI (GPT-4o)
- **Custom API URLs:** `ANTHROPIC_API_URL` and `OPENAI_API_URL` env vars for proxies/self-hosted
- **CLI flags:** `--title`, `--format`, `--output`, `--no-history`
- **Safety-first:** all JSON via `jq --arg`, no eval, no injection patterns, stdin-based Python parsing
- Security model documented in SECURITY.md
- Test plan with sample transcript in TESTING.md

### README.md

# ✈️ Meeting Autopilot

**Turn meeting transcripts into operational outputs — not summaries, but action items, decisions, follow-up emails, and ticket drafts.**

One transcript in, ready-to-send emails out.

## Install

```bash
clawhub install meeting-autopilot
```

## What It Does

Paste or point it at a meeting transcript (VTT, SRT, or plain text). Meeting Autopilot runs a multi-pass LLM analysis and produces:

| Output | What You Get |
|--------|-------------|
| ✅ **Decisions** | What was decided, by whom, with rationale |
| 📋 **Action Items** | Owner, deadline, priority — ready for your task tracker |
| 📧 **Follow-Up Emails** | Professional, ready-to-send email drafts |
| 🎫 **Ticket Drafts** | Jira/Linear/GitHub-ready issue descriptions |
| ❓ **Open Questions** | What's still unresolved |
| 🅿️ **Parking Lot** | What was deferred for later |

### The WOW Moment: Follow-Up Emails

Other tools give you bullet points. Meeting Autopilot gives you a complete follow-up email you can copy, paste, and send. Professional tone, proper formatting, includes all the context.

### Example Output

```
## ✈️ Meeting Autopilot Report

**Sprint Planning — Week 7**
📅 February 15, 2026 at 14:30
👥 Participants: Sarah, Mike, Priya, James

## 📊 Overview
| Category        | Count |
|-----------------|------:|
| ✅ Decisions     |     3 |
| 📋 Action Items  |     7 |
| ❓ Open Questions |     2 |

## 📋 Action Items
| # | Action                              | Owner | Deadline   | Status |
|:-:|-------------------------------------|-------|------------|:------:|
| 1 | Set up PostgreSQL staging instance  | Mike  | Friday     | ⬜ Open |
| 2 | Draft API migration plan            | Priya | Next Tues  | ⬜ Open |
| 3 | Schedule security review            | Sarah | This week  | ⬜ Open |

## 📧 Follow-Up Email
**Subject:** Sprint Planning Follow-Up — 3 Decisions, 7 Action Items

Hi team,

Thanks for a productive sprint planning session. Here's what we agreed on...
```

## Usage

Just ask:

> "Process this meeting transcript"  
> "Extract action items from my meeting"  
> "Here's our standup transcript, give me the follow-up email"

Or run directly:

```bash
# From a file
bash scripts/meeting-autopilot.sh meeting.vtt --title "Sprint Planning"

# From clipboard (macOS)
pbpaste | bash scripts/meeting-autopilot.sh - --title "Team Sync"

# Save report to file
bash scripts/meeting-autopilot.sh meeting.txt --title "Board Meeting" --output ./reports
```

## Supported Formats

| Format | Source | Speaker Labels |
|--------|--------|:--------------:|
| **VTT** (WebVTT) | Zoom, Google Meet, Teams | ✅ Yes |
| **SRT** (SubRip) | Otter.ai, video editors | ⚠️ Sometimes |
| **TXT** (Plain text) | Manual notes, any source | ✅ If formatted as `Speaker: text` |

Format is auto-detected. Force with `--format vtt|srt|txt` if needed.

## Requirements

- **bash**, **jq**, **python3**, **curl** (typically pre-installed on macOS/Linux)
- **ANTHROPIC_API_KEY** or **OPENAI_API_KEY** environment variable

No audio transcription in v1 — bring your own transcript from Zoom, Otter, Google Meet, or any other source.

## How It Works

Meeting Autopilot uses a **multi-pass extraction pipeline**:

1. **Parse** — Normalize VTT/SRT/TXT into structured segments with speaker labels and timestamps
2. **Extract** — LLM identifies every decision, action item, question, and key point
3. **Generate** — LLM produces professional email drafts and ticket descriptions
4. **Report** — Everything formatted as beautiful, screenshot-ready Markdown

## OpenClaw Discord v2 Ready

Compatible with OpenClaw Discord channel behavior documented for v2026.2.14+:
- Compact first response with meeting outcome highlights
- Component-style quick actions when available (`Show Action Items`, `Show Follow-Up Email Draft`, `Show Ticket Drafts`)
- Numbered-list fallback when components are unavailable

## Cross-Meeting Tracking

Every processed meeting is stored locally at `~/.meeting-autopilot/history/` as JSON. This is the foundation for v1.1's cross-meeting tracking: "Did Bob follow through on last week's action items?"

## Safety

- Transcript content is sent to the configured LLM API (Anthropic or OpenAI) for processing
- No data is sent anywhere else — no telemetry, no tracking
- History is stored locally on your machine only
- All inputs are validated and safely handled (no eval, no injection)
- See [SECURITY.md](SECURITY.md) for the full security model

## FAQ

**Q: Can it transcribe audio/video?**  
A: Not in v1. Use Zoom/Meet/Teams built-in transcription, Otter.ai, or `whisper.cpp` — then feed the transcript to Meeting Autopilot.

**Q: What if my transcript doesn't have speaker labels?**  
A: It still works! Action items won't have owners attributed, but everything else works. For best results, use VTT format with speaker names.

**Q: How long can the transcript be?**  
A: Depends on your LLM's context window. Claude handles ~150K tokens (hours of transcript). GPT-4o handles ~128K tokens. Typical 1-hour meetings are well within limits.

**Q: Does it work offline?**  
A: No — it requires an LLM API call. A local LLM option is planned for v1.1.

---

<sub>Powered by Anvil AI ✈️ | [Report an issue](https://github.com/cacheforge-ai/cacheforge-skills/issues)</sub>

### SECURITY.md

# SECURITY.md — Meeting Autopilot Security Model

## What Data This Skill Touches

| Data | Access | Notes |
|------|--------|-------|
| Meeting transcripts | **Read** | Parsed locally, then sent to LLM API for extraction |
| LLM API (Anthropic/OpenAI) | **Network** | Transcript content sent for item extraction and output generation |
| History files (`~/.meeting-autopilot/history/`) | **Write** | Extracted items stored locally as JSON |
| Report output | **Write** (optional) | Markdown report saved to user-specified directory |

## ⚠️ Data Sensitivity Warning

**Meeting transcripts often contain sensitive information** — strategy discussions, personnel matters, financial data, confidential projects. Be aware:

- Transcript content IS sent to the configured LLM API (Anthropic or OpenAI) for processing
- The LLM provider's data handling policies apply
- No data is sent to CacheForge or any other third party
- Consider your organization's data policies before processing sensitive meetings

## Input Validation

- **File paths:** Validated via `[ -f "$path" ]` before reading. No glob expansion of user input.
- **Transcript content:** Validated for minimum length. Passed to Python parsers via **stdin** (not string interpolation).
- **JSON construction:** All JSON is built via `jq -n --arg` / `jq --argjson` — never via string concatenation with user data.
- **Meeting titles:** Passed to scripts as quoted arguments and to `jq` via `--arg`.

## Security Patterns (What We Do / Don't Do)

### ✅ Safe Patterns Used
- All user-controlled strings passed via env vars or stdin to Python
- All JSON construction via `jq --arg` / `jq -n`
- Python parsers receive data via `sys.stdin.read()`, never via f-string or format injection
- LLM request bodies built entirely through `jq -n` with `--arg` for all variable content
- Temporary files created in system temp directory with `mktemp`
- Temp directory cleaned up via `trap ... EXIT`

### ❌ Patterns We Avoid
- No `eval` on any user-controlled data
- No backtick substitution on user-controlled data
- No `'''${VAR}'''` Python injection patterns
- No `echo "$user_data" | python3 -c "...f'{}'..."` patterns
- No string concatenation into JSON — always `jq --arg`
- No `source` of user-provided files

## Abuse Cases & Mitigations

| Abuse Case | Risk | Mitigation |
|------------|------|------------|
| Malicious transcript content triggers LLM injection | **Medium** | LLM prompts are structured with clear system/user separation. User content is clearly delineated as "TRANSCRIPT:" block. Cannot override system instructions in standard API usage. |
| Transcript with shell metacharacters in speaker names | **Low** | Speaker names extracted via Python JSON parsing, never executed in shell context. All values go through `jq --arg` for JSON output. |
| Path traversal via filename argument | **Low** | File existence checked via `[ -f "$path" ]`. History filenames are sanitized (alphanumeric + hyphens only). |
| Large transcript causes memory exhaustion | **Low** | Bounded by LLM context window. Extremely large files may cause Python to use significant memory but will not crash the system. |
| History directory symlink attack | **Low** | `mkdir -p` follows symlinks but creates the directory. History files are JSON only, never executed. |
| Sensitive meeting content in history files | **Medium** | History stores extracted items, not full transcripts. Users can delete history at `~/.meeting-autopilot/history/`. `--no-history` flag skips storage entirely. |

## Network Behavior

This skill makes API calls ONLY to the configured LLM provider:
- **Anthropic:** `https://api.anthropic.com/v1/messages` (or custom `ANTHROPIC_API_URL`)
- **OpenAI:** `https://api.openai.com/v1/chat/completions` (or custom `OPENAI_API_URL`)

No other network calls are made. No telemetry. No phone-home.

## What This Skill Does NOT Do

- Does not record or transcribe audio
- Does not access your calendar or email
- Does not send emails on your behalf (generates drafts only)
- Does not create tickets automatically (generates drafts only)
- Does not store full transcripts (only extracted items in history)
- Does not phone home or send telemetry
- Does not access any service beyond the configured LLM API

### templates/classification-prompt.md

Additional classification guidance:

When classifying items, apply these rules:
- If someone says "let's do X" or "we'll go with X" and no one objects → that's a **decision**
- If someone says "I'll do X" or "Can you do X?" and the person agrees → that's an **action_item**
- If someone asks a question and it's NOT answered in the meeting → that's an **open_question**
- If someone says "let's table that" or "we can discuss that later" → that's a **parking_lot**
- Important facts, metrics, updates, or insights that provide context → **key_point**

Be strict about action_item vs key_point: if there's no clear owner or commitment, it's a key_point, not an action_item.

### templates/extraction-prompt.md

You are an expert meeting analyst. Your job is to extract ALL actionable and noteworthy items from a meeting transcript.

Extract every item that falls into one of these categories:
- **decision**: A decision that was made or agreed upon
- **action_item**: A task someone committed to or was assigned
- **open_question**: A question that was raised but NOT resolved in the meeting
- **parking_lot**: A topic that was explicitly deferred for later discussion
- **key_point**: An important insight, data point, or statement worth recording

For EACH item, provide:
- `type`: one of: decision, action_item, open_question, parking_lot, key_point
- `text`: clear, concise description of the item (rewrite for clarity, don't just quote)
- `speaker`: who said it or who it's assigned to (use exact speaker names from transcript)
- `timestamp`: when it was said (if available from transcript)
- `deadline`: for action items, any mentioned deadline (or empty string)
- `rationale`: for decisions, the reasoning mentioned (or empty string)
- `priority`: high, medium, or low (infer from context and emphasis)

Rules:
- Be THOROUGH. Extract everything actionable. Missing an action item is worse than including a borderline one.
- Use the speaker's actual name as it appears in the transcript.
- For action items, the `speaker` field should be the OWNER (person responsible), not necessarily who mentioned it.
- Rewrite items for clarity — don't just copy raw quotes. Make them self-contained.
- If a deadline is mentioned (even vaguely like "by next week" or "end of sprint"), capture it.
- Infer priority from tone and context: urgent language = high, routine = medium, nice-to-have = low.

Output ONLY a JSON array. No explanation, no markdown, no preamble. Example:
```json
[
  {
    "type": "decision",
    "text": "Adopt PostgreSQL as the primary database for the new service",
    "speaker": "Sarah",
    "timestamp": "00:12:45",
    "deadline": "",
    "rationale": "Better JSON support and the team has more experience with it",
    "priority": "high"
  },
  {
    "type": "action_item",
    "text": "Set up the PostgreSQL staging instance with the new schema",
    "speaker": "Mike",
    "timestamp": "00:14:20",
    "deadline": "by Friday",
    "rationale": "",
    "priority": "high"
  }
]
```

### templates/outputs-prompt.md

You are a professional executive assistant generating operational outputs from meeting items.

Generate the following sections in Markdown. Make them PROFESSIONAL and READY TO USE — not templates, not placeholders, but real content a person can copy-paste and send.

## Section 1: Follow-Up Email Drafts

Write one or more follow-up emails based on the meeting items. Guidelines:
- Write a SINGLE comprehensive follow-up email addressed to all participants
- If there are distinct follow-up threads (e.g., one person needs a separate action), write separate emails too
- Use professional but warm tone — not robotic, not overly casual
- Include: meeting title, date, key decisions, action items with owners and deadlines
- End with a clear "next steps" section
- Use proper email formatting: Subject line, greeting, body, sign-off
- The email should be GENUINELY ready to send. No "[insert name here]" placeholders.

Format each email like this:
```
### 📧 Follow-Up Email: [recipient description]

**To:** [names]
**Subject:** [subject line]

[email body]
```

## Section 2: Ticket/Issue Drafts

For each action item, generate a ticket/issue draft suitable for Jira, Linear, GitHub Issues, etc.
- Title: clear, imperative sentence
- Description: context from the meeting, acceptance criteria if inferrable
- Assignee: the action item owner
- Priority: from the item priority
- Labels: infer appropriate labels

Format:
```
### 🎫 Ticket Drafts

#### Ticket 1: [title]
- **Assignee:** [name]
- **Priority:** [High/Medium/Low]
- **Labels:** [comma-separated]

**Description:**
[2-3 sentences with context and what "done" looks like]
```

If there are no action items, skip the ticket section entirely.

Output ONLY the markdown sections. No JSON, no preamble. Start directly with the email section.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tkuehnl",
  "slug": "meeting-autopilot",
  "displayName": "meeting-autopilot",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1771717242504,
    "commit": "https://github.com/openclaw/skills/commit/7ba03ed15bc279eba2f10d1c40a80ee1d88daf3e"
  },
  "history": [
    {
      "version": "0.1.1",
      "publishedAt": 1771471522333,
      "commit": "https://github.com/openclaw/skills/commit/2b895b4a8d514448dfecc0023669a6038cce564d"
    }
  ]
}
```

### scripts/common.sh

```shell
#!/usr/bin/env bash
# common.sh — Shared utilities for meeting-autopilot
# Source this file, don't execute it directly.

set -euo pipefail

# ── Branding ──────────────────────────────────────────────
BRAND="Meeting Autopilot"
BRAND_FOOTER="Powered by Anvil AI ✈️"
VERSION="0.1.1"

# ── Colors (when stdout is a terminal) ────────────────────
if [ -t 1 ]; then
  RED='\033[0;31m'
  GREEN='\033[0;32m'
  YELLOW='\033[1;33m'
  BLUE='\033[0;34m'
  CYAN='\033[0;36m'
  BOLD='\033[1m'
  DIM='\033[2m'
  RESET='\033[0m'
else
  RED='' GREEN='' YELLOW='' BLUE='' CYAN='' BOLD='' DIM='' RESET=''
fi

# ── Logging ───────────────────────────────────────────────
log_info()  { echo -e "${BLUE}ℹ${RESET} $*" >&2; }
log_ok()    { echo -e "${GREEN}✔${RESET} $*" >&2; }
log_warn()  { echo -e "${YELLOW}⚠${RESET} $*" >&2; }
log_error() { echo -e "${RED}✖${RESET} $*" >&2; }
log_step()  { echo -e "${CYAN}▸${RESET} ${BOLD}$*${RESET}" >&2; }

# ── Error exit with branded message ───────────────────────
die() {
  local msg="$1"
  local hint="${2:-}"
  echo "" >&2
  echo -e "${RED}✖ ${BRAND} error:${RESET} $msg" >&2
  if [ -n "$hint" ]; then
    echo -e "  ${DIM}Hint:${RESET} $hint" >&2
  fi
  echo -e "  ${DIM}$BRAND_FOOTER${RESET}" >&2
  echo "" >&2
  exit 1
}

# ── Dependency checks ────────────────────────────────────
require_cmd() {
  local cmd="$1"
  local install_hint="${2:-}"
  if ! command -v "$cmd" >/dev/null 2>&1; then
    die "$cmd is required but not found." "$install_hint"
  fi
}

require_jq() {
  require_cmd jq "Install: apt install jq / brew install jq"
}

# ── Safe temporary directory ──────────────────────────────
make_workdir() {
  local workdir
  workdir="$(mktemp -d "${TMPDIR:-/tmp}/meeting-autopilot.XXXXXX")"
  echo "$workdir"
}

# ── History directory ─────────────────────────────────────
HISTORY_DIR="${HOME}/.meeting-autopilot/history"

ensure_history_dir() {
  mkdir -p "$HISTORY_DIR"
}

# ── Safe JSON string escaping via jq ─────────────────────
# Usage: json_str=$(safe_json_str "$user_string")
safe_json_str() {
  printf '%s' "$1" | jq -Rs .
}

# ── Read file or stdin ────────────────────────────────────
# Usage: content=$(read_input "$filepath_or_dash")
read_input() {
  local path="$1"
  if [ "$path" = "-" ] || [ -z "$path" ]; then
    cat
  elif [ -f "$path" ]; then
    cat "$path"
  else
    die "File not found: $path" "Check the file path and try again."
  fi
}

# ── Validate transcript is not empty ──────────────────────
validate_transcript() {
  local content="$1"
  local char_count
  char_count="${#content}"
  if [ "$char_count" -lt 20 ]; then
    die "Transcript is too short ($char_count chars)." \
      "Paste a meeting transcript or provide a file path. Minimum ~20 characters."
  fi
}

# ── Validate API URL base ─────────────────────────────────
# Allows only http(s) URLs to prevent unsafe curl schemes.
validate_http_url() {
  local url="$1"
  local label="${2:-URL}"
  case "$url" in
    http://*|https://*) ;;
    *)
      die "$label must use http:// or https:// scheme." "Got: $url"
      ;;
  esac
}

# ── Detect transcript format ─────────────────────────────
# Returns: vtt, srt, or txt
detect_format() {
  local content="$1"
  local first_lines
  first_lines="$(echo "$content" | head -20)"

  # WebVTT signature
  if echo "$first_lines" | grep -qi "^WEBVTT"; then
    echo "vtt"
    return
  fi

  # SRT: first line is a number, followed by timestamp with -->
  if echo "$first_lines" | grep -qE '^[0-9]+$' && \
     echo "$first_lines" | grep -qE '[0-9]{2}:[0-9]{2}:[0-9]{2},[0-9]{3} -->'; then
    echo "srt"
    return
  fi

  echo "txt"
}

# ── Timestamp for filenames ───────────────────────────────
timestamp_slug() {
  date -u +%Y%m%dT%H%M%SZ
}

# ── Word count helper ─────────────────────────────────────
word_count() {
  echo "$1" | wc -w | tr -d ' '
}
```

### scripts/extract-items.sh

```shell
#!/usr/bin/env bash
# extract-items.sh — Multi-pass LLM extraction from parsed transcript
# Usage: bash extract-items.sh <parsed_jsonl_file> [meeting_title]
# Input:  JSONL file from parse-transcript.sh
# Output: JSON to stdout with extracted + classified items
#
# Pass 1: Extract raw items with speaker attribution
# Pass 2: Classify each item (decision, action_item, open_question, parking_lot, key_point)
#
# Requires: ANTHROPIC_API_KEY or OPENAI_API_KEY env var

set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/common.sh"

require_jq

PARSED_FILE="${1:--}"
MEETING_TITLE="${2:-Untitled Meeting}"

# Read parsed segments
if [ "$PARSED_FILE" = "-" ]; then
  SEGMENTS="$(cat)"
else
  [ -f "$PARSED_FILE" ] || die "Parsed JSONL file not found: $PARSED_FILE"
  SEGMENTS="$(cat "$PARSED_FILE")"
fi

[ -z "$SEGMENTS" ] && die "No parsed segments to extract from." \
  "Run parse-transcript.sh first to generate JSONL segments."

SEGMENT_COUNT=$(echo "$SEGMENTS" | wc -l | tr -d ' ')
log_info "Processing $SEGMENT_COUNT transcript segments"

# ── Build consolidated transcript for LLM ─────────────────
# Convert JSONL into a readable transcript block
TRANSCRIPT_TEXT=$(echo "$SEGMENTS" | python3 -c '
import sys, json
for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    try:
        seg = json.loads(line)
        ts = seg.get("timestamp", "")
        spk = seg.get("speaker", "")
        txt = seg.get("text", "")
        prefix = ""
        if ts:
            prefix += f"[{ts}] "
        if spk:
            prefix += f"{spk}: "
        print(f"{prefix}{txt}")
    except json.JSONDecodeError:
        continue
')

# ── Determine API to use ──────────────────────────────────
EXTRACTION_PROMPT_FILE="$SCRIPT_DIR/../templates/extraction-prompt.md"
CLASSIFICATION_PROMPT_FILE="$SCRIPT_DIR/../templates/classification-prompt.md"

[ -f "$EXTRACTION_PROMPT_FILE" ] || die "Template not found: extraction-prompt.md"
[ -f "$CLASSIFICATION_PROMPT_FILE" ] || die "Template not found: classification-prompt.md"

EXTRACTION_PROMPT="$(cat "$EXTRACTION_PROMPT_FILE")"
CLASSIFICATION_PROMPT="$(cat "$CLASSIFICATION_PROMPT_FILE")"

# ── LLM Call Helper ───────────────────────────────────────
# Calls the LLM via Anthropic or OpenAI API
# Arguments: $1 = system prompt, stdin = user message
# Output: LLM response text to stdout
call_llm() {
  local system_prompt="$1"
  local user_message
  user_message="$(cat)"

  if [ -n "${ANTHROPIC_API_KEY:-}" ]; then
    # Anthropic Claude API
    local anthropic_base
    anthropic_base="${ANTHROPIC_API_URL:-https://api.anthropic.com}"
    validate_http_url "$anthropic_base" "ANTHROPIC_API_URL"

    local request_body
    request_body=$(jq -n \
      --arg model "${ANTHROPIC_MODEL:-claude-sonnet-4-20250514}" \
      --arg system "$system_prompt" \
      --arg user "$user_message" \
      '{
        model: $model,
        max_tokens: 8192,
        system: $system,
        messages: [{role: "user", content: $user}]
      }')

    local response
    response=$(printf '%s' "$request_body" | curl -sS \
      "${anthropic_base%/}/v1/messages" \
      -H "Content-Type: application/json" \
      -H "x-api-key: ${ANTHROPIC_API_KEY}" \
      -H "anthropic-version: 2023-06-01" \
      -d @- 2>/dev/null)

    # Extract text content
    printf '%s' "$response" | jq -r '.content[0].text // empty' 2>/dev/null
    return

  elif [ -n "${OPENAI_API_KEY:-}" ]; then
    # OpenAI API
    local openai_base
    openai_base="${OPENAI_API_URL:-https://api.openai.com}"
    validate_http_url "$openai_base" "OPENAI_API_URL"

    local request_body
    request_body=$(jq -n \
      --arg model "${OPENAI_MODEL:-gpt-4o}" \
      --arg system "$system_prompt" \
      --arg user "$user_message" \
      '{
        model: $model,
        max_tokens: 8192,
        messages: [
          {role: "system", content: $system},
          {role: "user", content: $user}
        ]
      }')

    local response
    response=$(printf '%s' "$request_body" | curl -sS \
      "${openai_base%/}/v1/chat/completions" \
      -H "Content-Type: application/json" \
      -H "Authorization: Bearer ${OPENAI_API_KEY}" \
      -d @- 2>/dev/null)

    printf '%s' "$response" | jq -r '.choices[0].message.content // empty' 2>/dev/null
    return
  fi

  die "No LLM API key found." \
    "Set ANTHROPIC_API_KEY or OPENAI_API_KEY. Meeting Autopilot uses an LLM to extract items from your transcript."
}

# ── Extract JSON from LLM response ───────────────────────
# LLM might wrap JSON in ```json ... ``` blocks
extract_json() {
  python3 -c '
import sys, re, json

text = sys.stdin.read().strip()

# Try to find JSON in code blocks first
code_block = re.search(r"```(?:json)?\s*\n(.*?)```", text, re.DOTALL)
if code_block:
    text = code_block.group(1).strip()

# Try to find JSON array or object
json_match = re.search(r"(\[.*\]|\{.*\})", text, re.DOTALL)
if json_match:
    candidate = json_match.group(1)
    try:
        parsed = json.loads(candidate)
        print(json.dumps(parsed, ensure_ascii=False))
        sys.exit(0)
    except json.JSONDecodeError:
        pass

# Last resort: try the whole thing
try:
    parsed = json.loads(text)
    print(json.dumps(parsed, ensure_ascii=False))
except json.JSONDecodeError:
    print("[]", file=sys.stderr)
    sys.exit(1)
'
}

# ── PASS 1 + 2: Extract and classify items ───────────────
log_step "Pass 1+2: Extracting and classifying items from transcript..."

# Combine extraction and classification into a single pass for efficiency
# (the prompts are designed to handle both)
COMBINED_PROMPT="$EXTRACTION_PROMPT

---

$CLASSIFICATION_PROMPT"

EXTRACTION_RESULT=$(printf '%s' "Meeting Title: $MEETING_TITLE

TRANSCRIPT:
$TRANSCRIPT_TEXT" | call_llm "$COMBINED_PROMPT")

if [ -z "$EXTRACTION_RESULT" ]; then
  die "LLM returned empty response during extraction." \
    "Check your API key and network connection. The transcript may also be too long for the context window."
fi

# Parse the JSON from LLM response
ITEMS_JSON=$(printf '%s' "$EXTRACTION_RESULT" | extract_json)

if [ -z "$ITEMS_JSON" ] || [ "$ITEMS_JSON" = "[]" ]; then
  log_warn "No items extracted from transcript. The meeting may not have had actionable content."
  ITEMS_JSON="[]"
fi

# ── Build output JSON ────────────────────────────────────
EXTRACT_TIME="$(date -u +%Y-%m-%dT%H:%M:%SZ)"

jq -n \
  --arg title "$MEETING_TITLE" \
  --arg extract_time "$EXTRACT_TIME" \
  --argjson segment_count "$SEGMENT_COUNT" \
  --argjson items "$ITEMS_JSON" \
  '{
    meeting_title: $title,
    extract_time: $extract_time,
    segment_count: $segment_count,
    items: $items,
    summary: {
      total: ($items | length),
      decisions: ([$items[] | select(.type == "decision")] | length),
      action_items: ([$items[] | select(.type == "action_item")] | length),
      open_questions: ([$items[] | select(.type == "open_question")] | length),
      parking_lot: ([$items[] | select(.type == "parking_lot")] | length),
      key_points: ([$items[] | select(.type == "key_point")] | length)
    }
  }'

log_ok "Extracted $(echo "$ITEMS_JSON" | jq 'length') items from transcript"
```

### scripts/generate-outputs.sh

```shell
#!/usr/bin/env bash
# generate-outputs.sh — Generate operational outputs from extracted items
# Usage: bash generate-outputs.sh <extracted_items.json> [meeting_title]
# Input:  JSON from extract-items.sh
# Output: Beautiful Markdown report to stdout
#
# Pass 3: Generate follow-up emails, ticket drafts, action table, decisions log
# Requires: ANTHROPIC_API_KEY or OPENAI_API_KEY env var

set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/common.sh"

require_jq

EXTRACTED_FILE="${1:--}"
MEETING_TITLE="${2:-}"

# Read extracted items JSON
if [ "$EXTRACTED_FILE" = "-" ]; then
  EXTRACTED_JSON="$(cat)"
else
  [ -f "$EXTRACTED_FILE" ] || die "Extracted items file not found: $EXTRACTED_FILE"
  EXTRACTED_JSON="$(cat "$EXTRACTED_FILE")"
fi

[ -z "$EXTRACTED_JSON" ] && die "No extracted items to generate outputs from."

# Extract meeting title from JSON if not provided
if [ -z "$MEETING_TITLE" ]; then
  MEETING_TITLE=$(printf '%s' "$EXTRACTED_JSON" | jq -r '.meeting_title // "Untitled Meeting"')
fi

# ── Parse items by type ───────────────────────────────────
ITEMS=$(printf '%s' "$EXTRACTED_JSON" | jq '.items // []')
SUMMARY=$(printf '%s' "$EXTRACTED_JSON" | jq '.summary // {}')

DECISIONS=$(printf '%s' "$ITEMS" | jq '[.[] | select(.type == "decision")]')
ACTION_ITEMS=$(printf '%s' "$ITEMS" | jq '[.[] | select(.type == "action_item")]')
OPEN_QUESTIONS=$(printf '%s' "$ITEMS" | jq '[.[] | select(.type == "open_question")]')
PARKING_LOT=$(printf '%s' "$ITEMS" | jq '[.[] | select(.type == "parking_lot")]')
KEY_POINTS=$(printf '%s' "$ITEMS" | jq '[.[] | select(.type == "key_point")]')

NUM_DECISIONS=$(printf '%s' "$DECISIONS" | jq 'length')
NUM_ACTIONS=$(printf '%s' "$ACTION_ITEMS" | jq 'length')
NUM_QUESTIONS=$(printf '%s' "$OPEN_QUESTIONS" | jq 'length')
NUM_PARKING=$(printf '%s' "$PARKING_LOT" | jq 'length')
NUM_KEY_POINTS=$(printf '%s' "$KEY_POINTS" | jq 'length')
NUM_TOTAL=$(printf '%s' "$ITEMS" | jq 'length')

# ── Extract unique speakers ───────────────────────────────
SPEAKERS=$(printf '%s' "$ITEMS" | jq -r '[.[].speaker // empty] | unique | join(", ")')

log_step "Pass 3: Generating operational outputs..."

# ── LLM Call Helper (same as extract-items.sh) ────────────
call_llm() {
  local system_prompt="$1"
  local user_message
  user_message="$(cat)"

  if [ -n "${ANTHROPIC_API_KEY:-}" ]; then
    local anthropic_base
    anthropic_base="${ANTHROPIC_API_URL:-https://api.anthropic.com}"
    validate_http_url "$anthropic_base" "ANTHROPIC_API_URL"

    local request_body
    request_body=$(jq -n \
      --arg model "${ANTHROPIC_MODEL:-claude-sonnet-4-20250514}" \
      --arg system "$system_prompt" \
      --arg user "$user_message" \
      '{
        model: $model,
        max_tokens: 8192,
        system: $system,
        messages: [{role: "user", content: $user}]
      }')

    local response
    response=$(printf '%s' "$request_body" | curl -sS \
      "${anthropic_base%/}/v1/messages" \
      -H "Content-Type: application/json" \
      -H "x-api-key: ${ANTHROPIC_API_KEY}" \
      -H "anthropic-version: 2023-06-01" \
      -d @- 2>/dev/null)

    printf '%s' "$response" | jq -r '.content[0].text // empty' 2>/dev/null

  elif [ -n "${OPENAI_API_KEY:-}" ]; then
    local openai_base
    openai_base="${OPENAI_API_URL:-https://api.openai.com}"
    validate_http_url "$openai_base" "OPENAI_API_URL"

    local request_body
    request_body=$(jq -n \
      --arg model "${OPENAI_MODEL:-gpt-4o}" \
      --arg system "$system_prompt" \
      --arg user "$user_message" \
      '{
        model: $model,
        max_tokens: 8192,
        messages: [
          {role: "system", content: $system},
          {role: "user", content: $user}
        ]
      }')

    local response
    response=$(printf '%s' "$request_body" | curl -sS \
      "${openai_base%/}/v1/chat/completions" \
      -H "Content-Type: application/json" \
      -H "Authorization: Bearer ${OPENAI_API_KEY}" \
      -d @- 2>/dev/null)

    printf '%s' "$response" | jq -r '.choices[0].message.content // empty' 2>/dev/null
  else
    die "No LLM API key found." \
      "Set ANTHROPIC_API_KEY or OPENAI_API_KEY."
  fi
}

# ── Generate follow-up email and ticket drafts via LLM ────
OUTPUT_PROMPT_FILE="$SCRIPT_DIR/../templates/outputs-prompt.md"
[ -f "$OUTPUT_PROMPT_FILE" ] || die "Template not found: outputs-prompt.md"
OUTPUT_PROMPT="$(cat "$OUTPUT_PROMPT_FILE")"

# Prepare items summary for the LLM
ITEMS_SUMMARY=$(printf '%s' "$ITEMS" | jq -r '.[] |
  "[\(.type | ascii_upcase)] (\(.speaker // "Unknown")): \(.text)"
' 2>/dev/null)

OPERATIONAL_OUTPUTS=$(printf '%s' "Meeting: $MEETING_TITLE
Participants: $SPEAKERS

EXTRACTED ITEMS:
$ITEMS_SUMMARY" | call_llm "$OUTPUT_PROMPT")

if [ -z "$OPERATIONAL_OUTPUTS" ]; then
  log_warn "LLM returned empty for operational outputs. Generating report without email/ticket drafts."
  OPERATIONAL_OUTPUTS=""
fi

# ── Generate the Markdown report ──────────────────────────
REPORT_DATE="$(date '+%B %d, %Y at %H:%M')"

cat << 'HEADER'
<!-- Meeting Autopilot Report — Generated automatically. Do not edit above this line. -->
HEADER

echo ""
echo "# ✈️ Meeting Autopilot Report"
echo ""
echo "**$MEETING_TITLE**"
echo "📅 $REPORT_DATE"
[ -n "$SPEAKERS" ] && echo "👥 Participants: $SPEAKERS"
echo ""

# ── Overview bar ──────────────────────────────────────────
echo "---"
echo ""
echo "## 📊 Overview"
echo ""
echo "| Category | Count |"
echo "|----------|------:|"
echo "| ✅ Decisions | $NUM_DECISIONS |"
echo "| 📋 Action Items | $NUM_ACTIONS |"
echo "| ❓ Open Questions | $NUM_QUESTIONS |"
echo "| 🅿️ Parking Lot | $NUM_PARKING |"
echo "| 💡 Key Points | $NUM_KEY_POINTS |"
echo "| **Total Items** | **$NUM_TOTAL** |"
echo ""

# ── Decisions ─────────────────────────────────────────────
if [ "$NUM_DECISIONS" -gt 0 ]; then
  echo "---"
  echo ""
  echo "## ✅ Decisions"
  echo ""
  printf '%s' "$DECISIONS" | jq -r 'to_entries[] |
    "### Decision \(.key + 1)\n" +
    "> \(.value.text)\n\n" +
    "- **Decided by:** \(.value.speaker // "Not attributed")\n" +
    (if .value.timestamp and .value.timestamp != "" then "- **When:** \(.value.timestamp)\n" else "" end) +
    (if .value.rationale and .value.rationale != "" then "- **Rationale:** \(.value.rationale)\n" else "" end) +
    ""'
  echo ""
fi

# ── Action Items Table ────────────────────────────────────
if [ "$NUM_ACTIONS" -gt 0 ]; then
  echo "---"
  echo ""
  echo "## 📋 Action Items"
  echo ""
  echo "| # | Action | Owner | Deadline | Status |"
  echo "|:-:|--------|-------|----------|:------:|"
  printf '%s' "$ACTION_ITEMS" | jq -r 'to_entries[] |
    "| \(.key + 1) | \(.value.text) | \(.value.speaker // "Unassigned") | \(.value.deadline // "TBD") | ⬜ Open |"'
  echo ""
fi

# ── Open Questions ────────────────────────────────────────
if [ "$NUM_QUESTIONS" -gt 0 ]; then
  echo "---"
  echo ""
  echo "## ❓ Open Questions"
  echo ""
  printf '%s' "$OPEN_QUESTIONS" | jq -r 'to_entries[] |
    "\(.key + 1). **\(.value.text)**" +
    (if .value.speaker and .value.speaker != "" then "\n   - Raised by: \(.value.speaker)" else "" end)'
  echo ""
fi

# ── Parking Lot ───────────────────────────────────────────
if [ "$NUM_PARKING" -gt 0 ]; then
  echo "---"
  echo ""
  echo "## 🅿️ Parking Lot"
  echo ""
  echo "*Items deferred for future discussion:*"
  echo ""
  printf '%s' "$PARKING_LOT" | jq -r 'to_entries[] |
    "- \(.value.text)" +
    (if .value.speaker and .value.speaker != "" then " *(raised by \(.value.speaker))*" else "" end)'
  echo ""
fi

# ── Key Points ────────────────────────────────────────────
if [ "$NUM_KEY_POINTS" -gt 0 ]; then
  echo "---"
  echo ""
  echo "## 💡 Key Points"
  echo ""
  printf '%s' "$KEY_POINTS" | jq -r 'to_entries[] |
    "- \(.value.text)" +
    (if .value.speaker and .value.speaker != "" then " *(\(.value.speaker))*" else "" end)'
  echo ""
fi

# ── Operational Outputs (emails, tickets) ─────────────────
if [ -n "$OPERATIONAL_OUTPUTS" ]; then
  echo "---"
  echo ""
  echo "$OPERATIONAL_OUTPUTS"
  echo ""
fi

# ── Footer ────────────────────────────────────────────────
echo "---"
echo ""
echo "<sub>$BRAND_FOOTER | v$VERSION | Items stored locally for cross-meeting tracking.</sub>"
echo ""
echo "<sub>💡 *Tip: Install via \`meeting-autopilot\` for one-command meeting analysis.*</sub>"

log_ok "Report generated successfully"
```

### scripts/meeting-autopilot.sh

```shell
#!/usr/bin/env bash
# meeting-autopilot.sh — Main orchestrator for Meeting Autopilot
# Usage:
#   bash meeting-autopilot.sh <transcript_file> [--title "Weekly Standup"]
#   cat transcript.vtt | bash meeting-autopilot.sh - --title "Q4 Planning"
#   bash meeting-autopilot.sh --help
#
# Orchestrates: parse → extract → generate → save history

set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/common.sh"

# ── Parse arguments ───────────────────────────────────────
INPUT=""
MEETING_TITLE=""
FORMAT="auto"
OUTPUT_DIR=""
SKIP_HISTORY=false

show_help() {
  cat << EOF

  ✈️  ${BOLD}Meeting Autopilot${RESET} v${VERSION}
  Turn meeting transcripts into operational outputs.

  ${BOLD}USAGE${RESET}
    meeting-autopilot <transcript_file> [options]
    cat transcript.vtt | meeting-autopilot - [options]

  ${BOLD}OPTIONS${RESET}
    --title, -t     Meeting title (default: derived from filename)
    --format, -f    Force format: vtt, srt, txt (default: auto-detect)
    --output, -o    Output directory for report files
    --no-history    Don't save to cross-meeting history
    --help, -h      Show this help

  ${BOLD}SUPPORTED FORMATS${RESET}
    VTT   WebVTT (from Zoom, Google Meet, Microsoft Teams)
    SRT   SubRip (from Otter.ai, video editors)
    TXT   Plain text (speaker labels optional)

  ${BOLD}EXAMPLES${RESET}
    meeting-autopilot meeting.vtt --title "Sprint Planning"
    meeting-autopilot transcript.txt -t "Board Meeting" -o ./reports
    pbpaste | meeting-autopilot - -t "Quick Sync"

  ${BOLD}REQUIREMENTS${RESET}
    • bash, jq, python3, curl
    • ANTHROPIC_API_KEY or OPENAI_API_KEY

  $BRAND_FOOTER

EOF
  exit 0
}

while [ $# -gt 0 ]; do
  case "$1" in
    --help|-h)
      show_help
      ;;
    --title|-t)
      MEETING_TITLE="$2"
      shift 2
      ;;
    --format|-f)
      FORMAT="$2"
      shift 2
      ;;
    --output|-o)
      OUTPUT_DIR="$2"
      shift 2
      ;;
    --no-history)
      SKIP_HISTORY=true
      shift
      ;;
    -*)
      die "Unknown option: $1" "Run meeting-autopilot --help for usage."
      ;;
    *)
      if [ -z "$INPUT" ]; then
        INPUT="$1"
      else
        die "Unexpected argument: $1" "Only one input file is supported."
      fi
      shift
      ;;
  esac
done

# Default input is stdin
INPUT="${INPUT:--}"

# ── Validate prerequisites ────────────────────────────────
require_jq
require_cmd python3 "Install Python 3: apt install python3 / brew install python3"
require_cmd curl "Install curl: apt install curl / brew install curl"

if [ -z "${ANTHROPIC_API_KEY:-}" ] && [ -z "${OPENAI_API_KEY:-}" ]; then
  die "No LLM API key found." \
    "Set ANTHROPIC_API_KEY or OPENAI_API_KEY. Meeting Autopilot needs an LLM to extract items from your transcript."
fi

# ── Create workspace ──────────────────────────────────────
WORKDIR="$(make_workdir)"
trap 'rm -rf "$WORKDIR"' EXIT

# ── Read input ────────────────────────────────────────────
if [ "$INPUT" = "-" ]; then
  log_info "Reading transcript from stdin..."
  TRANSCRIPT_CONTENT="$(cat)"
  if [ -z "$MEETING_TITLE" ]; then
    MEETING_TITLE="Meeting $(date '+%Y-%m-%d %H:%M')"
  fi
else
  [ -f "$INPUT" ] || die "File not found: $INPUT" "Check the path and try again."
  log_info "Reading transcript from: $INPUT"
  TRANSCRIPT_CONTENT="$(cat "$INPUT")"
  if [ -z "$MEETING_TITLE" ]; then
    # Derive title from filename
    MEETING_TITLE="$(basename "$INPUT" | sed 's/\.[^.]*$//' | tr '_-' '  ')"
  fi
fi

validate_transcript "$TRANSCRIPT_CONTENT"

# ── Detect format ─────────────────────────────────────────
if [ "$FORMAT" = "auto" ]; then
  FORMAT="$(detect_format "$TRANSCRIPT_CONTENT")"
fi
log_info "Format: $FORMAT | Title: $MEETING_TITLE"

WORD_COUNT=$(word_count "$TRANSCRIPT_CONTENT")
log_info "Transcript: $WORD_COUNT words"

# ── Step 1: Parse transcript ──────────────────────────────
echo "" >&2
log_step "Step 1/3: Parsing transcript ($FORMAT)..."

printf '%s' "$TRANSCRIPT_CONTENT" > "$WORKDIR/raw_transcript.txt"
bash "$SCRIPT_DIR/parse-transcript.sh" "$WORKDIR/raw_transcript.txt" "$FORMAT" \
  > "$WORKDIR/parsed.jsonl"

SEGMENT_COUNT=$(wc -l < "$WORKDIR/parsed.jsonl" | tr -d ' ')
log_ok "Parsed $SEGMENT_COUNT segments"

if [ "$SEGMENT_COUNT" -eq 0 ]; then
  die "No segments parsed from transcript." \
    "The transcript may be in an unsupported format. Try --format txt to force plain text parsing."
fi

# ── Step 2: Extract and classify items ────────────────────
log_step "Step 2/3: Extracting items via LLM (this may take 10-30s)..."

bash "$SCRIPT_DIR/extract-items.sh" "$WORKDIR/parsed.jsonl" "$MEETING_TITLE" \
  > "$WORKDIR/extracted.json"

ITEM_COUNT=$(jq '.summary.total' "$WORKDIR/extracted.json")
log_ok "Extracted $ITEM_COUNT items"

# Show breakdown
jq -r '"  ✅ " + (.summary.decisions | tostring) + " decisions, 📋 " + (.summary.action_items | tostring) + " action items, ❓ " + (.summary.open_questions | tostring) + " questions"' \
  "$WORKDIR/extracted.json" >&2

# ── Step 3: Generate operational outputs ──────────────────
log_step "Step 3/3: Generating operational outputs (emails, tickets)..."

bash "$SCRIPT_DIR/generate-outputs.sh" "$WORKDIR/extracted.json" "$MEETING_TITLE" \
  > "$WORKDIR/report.md"

log_ok "Report generated"

# ── Save to history ───────────────────────────────────────
if [ "$SKIP_HISTORY" != true ]; then
  ensure_history_dir
  HISTORY_SLUG="$(timestamp_slug)_$(echo "$MEETING_TITLE" | tr ' ' '-' | tr '[:upper:]' '[:lower:]' | sed 's/[^a-z0-9-]//g' | head -c 50)"
  HISTORY_FILE="$HISTORY_DIR/${HISTORY_SLUG}.json"

  # Build history entry with safe JSON construction
  jq -n \
    --arg title "$MEETING_TITLE" \
    --arg date "$(date -u +%Y-%m-%dT%H:%M:%SZ)" \
    --arg format "$FORMAT" \
    --argjson word_count "$WORD_COUNT" \
    --argjson segment_count "$SEGMENT_COUNT" \
    --slurpfile extracted "$WORKDIR/extracted.json" \
    '{
      meeting_title: $title,
      date: $date,
      format: $format,
      word_count: $word_count,
      segment_count: $segment_count,
      items: $extracted[0].items,
      summary: $extracted[0].summary
    }' > "$HISTORY_FILE"

  log_ok "Saved to history: $HISTORY_FILE"
fi

# ── Save report if output dir specified ───────────────────
if [ -n "$OUTPUT_DIR" ]; then
  mkdir -p "$OUTPUT_DIR"
  REPORT_FILE="$OUTPUT_DIR/$(echo "$MEETING_TITLE" | tr ' ' '-' | tr '[:upper:]' '[:lower:]' | sed 's/[^a-z0-9-]//g').md"
  cp "$WORKDIR/report.md" "$REPORT_FILE"
  log_ok "Report saved: $REPORT_FILE"
fi

# ── Output report to stdout ───────────────────────────────
echo "" >&2
log_ok "Done! Report follows:" >&2
echo "───────────────────────────────────────" >&2
echo "" >&2

cat "$WORKDIR/report.md"
```

### scripts/parse-transcript.sh

```shell
#!/usr/bin/env bash
# parse-transcript.sh — Parse VTT/SRT/TXT into normalized JSONL
# Usage: bash parse-transcript.sh <file_or_dash> [format]
# Output: JSONL to stdout, one object per segment
#   {"index":1,"timestamp":"00:01:23","speaker":"Alice","text":"We need to..."}
#
# If format is not provided, auto-detects from content.
# Accepts "-" or omit the file arg to read from stdin.

set -uo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/common.sh"

require_jq

INPUT="${1:--}"
FORMAT="${2:-auto}"

# Read the full content
CONTENT="$(read_input "$INPUT")"
validate_transcript "$CONTENT"

# Auto-detect format if needed
if [ "$FORMAT" = "auto" ]; then
  FORMAT="$(detect_format "$CONTENT")"
fi

log_info "Detected format: $FORMAT"

# ── VTT Parser ────────────────────────────────────────────
parse_vtt() {
  local content="$1"
  # Use Python for robust VTT parsing, passing content via stdin
  printf '%s' "$content" | python3 -c '
import sys
import json
import re

content = sys.stdin.read()
lines = content.split("\n")

segments = []
index = 0
i = 0

# Skip WEBVTT header
while i < len(lines) and not re.match(r"\d{2}:\d{2}", lines[i]):
    i += 1

while i < len(lines):
    line = lines[i].strip()

    # Look for timestamp lines: 00:00:00.000 --> 00:00:05.000
    ts_match = re.match(r"(\d{2}:\d{2}:\d{2})[.\d]*\s*-->", line)
    if ts_match:
        timestamp = ts_match.group(1)
        i += 1
        text_lines = []
        while i < len(lines) and lines[i].strip():
            text_lines.append(lines[i].strip())
            i += 1

        full_text = " ".join(text_lines)

        # Extract speaker if present: "Speaker Name: text"
        speaker = ""
        speaker_match = re.match(r"^<?([^>:]{1,50})>?:\s*(.*)", full_text)
        if speaker_match:
            speaker = speaker_match.group(1).strip().strip("<>")
            full_text = speaker_match.group(2).strip()

        if full_text:
            index += 1
            segments.append({
                "index": index,
                "timestamp": timestamp,
                "speaker": speaker,
                "text": full_text
            })
    i += 1

for seg in segments:
    print(json.dumps(seg, ensure_ascii=False))
'
}

# ── SRT Parser ────────────────────────────────────────────
parse_srt() {
  local content="$1"
  printf '%s' "$content" | python3 -c '
import sys
import json
import re

content = sys.stdin.read()
# Split on double newlines (SRT blocks)
blocks = re.split(r"\n\s*\n", content.strip())

index = 0
for block in blocks:
    lines = block.strip().split("\n")
    if len(lines) < 3:
        continue

    # Line 1: sequence number
    # Line 2: timestamps
    ts_match = re.match(r"(\d{2}:\d{2}:\d{2})", lines[1])
    if not ts_match:
        continue

    timestamp = ts_match.group(1)
    text_lines = lines[2:]
    full_text = " ".join(l.strip() for l in text_lines if l.strip())

    # Strip HTML tags from SRT
    full_text = re.sub(r"<[^>]+>", "", full_text)

    # Try to extract speaker
    speaker = ""
    speaker_match = re.match(r"^<?([^>:]{1,50})>?:\s*(.*)", full_text)
    if speaker_match:
        speaker = speaker_match.group(1).strip().strip("<>")
        full_text = speaker_match.group(2).strip()

    if full_text:
        index += 1
        seg = {
            "index": index,
            "timestamp": timestamp,
            "speaker": speaker,
            "text": full_text
        }
        print(json.dumps(seg, ensure_ascii=False))
'
}

# ── Plain Text Parser ─────────────────────────────────────
parse_txt() {
  local content="$1"
  printf '%s' "$content" | python3 -c '
import sys
import json
import re

content = sys.stdin.read()
lines = content.strip().split("\n")

index = 0
for line in lines:
    line = line.strip()
    if not line:
        continue

    # Try patterns:
    # "Speaker Name: text"
    # "[00:01:23] Speaker Name: text"
    # "Speaker Name (00:01:23): text"

    timestamp = ""
    speaker = ""
    text = line

    # Pattern: [timestamp] Speaker: text
    m = re.match(r"\[?(\d{1,2}:\d{2}(?::\d{2})?)\]?\s*([^:]{1,50}):\s*(.*)", line)
    if m:
        timestamp = m.group(1)
        speaker = m.group(2).strip()
        text = m.group(3).strip()
    else:
        # Pattern: Speaker: text (no timestamp)
        m = re.match(r"^([A-Z][a-zA-Z\s.]{0,40}):\s+(.*)", line)
        if m:
            speaker = m.group(1).strip()
            text = m.group(2).strip()

    if text:
        index += 1
        seg = {
            "index": index,
            "timestamp": timestamp,
            "speaker": speaker,
            "text": text
        }
        print(json.dumps(seg, ensure_ascii=False))
'
}

# ── Dispatch ──────────────────────────────────────────────
case "$FORMAT" in
  vtt)
    parse_vtt "$CONTENT"
    ;;
  srt)
    parse_srt "$CONTENT"
    ;;
  txt|text|plain)
    parse_txt "$CONTENT"
    ;;
  *)
    die "Unknown format: $FORMAT" "Supported: vtt, srt, txt (or auto)"
    ;;
esac

log_ok "Parsed transcript ($FORMAT format)" >&2
```

