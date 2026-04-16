---
name: acc-error-memory
description: "Error pattern tracking for AI agents. Detects corrections, escalates recurring mistakes, learns mitigations. The 'something's off' detector from the AI Brain series."
metadata:
  openclaw:
    emoji: "⚡"
    version: "1.0.0"
    author: "ImpKind"
    repo: "https://github.com/ImpKind/acc-error-memory"
    requires:
      os: ["darwin", "linux"]
      bins: ["python3", "jq"]
    tags: ["memory", "monitoring", "ai-brain", "error-detection"]
---

# Anterior Cingulate Memory ⚡

**Conflict detection and error monitoring for AI agents.** Part of the AI Brain series.

The anterior cingulate cortex (ACC) monitors for errors and conflicts. This skill gives your AI agent the ability to learn from mistakes — tracking error patterns over time and becoming more careful in contexts where it historically fails.

## The Problem

AI agents make mistakes:
- Misunderstand user intent
- Give wrong information
- Use the wrong tone
- Miss context from earlier in conversation

Without tracking, the same mistakes repeat. The ACC detects and logs these errors, building awareness that persists across sessions.

## The Solution

Track error patterns with:
- **Pattern detection** — recurring error types get escalated
- **Severity levels** — normal (1x), warning (2x), critical (3+)
- **Resolution tracking** — patterns clear after 30+ days
- **Watermark system** — incremental processing, no re-analysis

## Configuration

### ACC_MODELS (Model Agnostic)

The LLM screening and calibration scripts are model-agnostic. Set `ACC_MODELS` to use any CLI-accessible model:

```bash
# Default (Anthropic Claude via CLI)
export ACC_MODELS="claude --model haiku -p,claude --model sonnet -p"

# Ollama (local)
export ACC_MODELS="ollama run llama3,ollama run mistral"

# OpenAI
export ACC_MODELS="openai chat -m gpt-4o-mini,openai chat -m gpt-4o"

# Single model (no fallback)
export ACC_MODELS="claude --model haiku -p"
```

**Format:** Comma-separated CLI commands. Each command is invoked with the prompt appended as the final argument. Models are tried in order — if the first fails/times out (45s), the next is used as fallback.

**Scripts that use ACC_MODELS:**
- `haiku-screen.sh` — LLM confirmation of regex-filtered error candidates
- `calibrate-patterns.sh` — Pattern calibration via LLM classification

## Quick Start

### 1. Install

```bash
cd ~/.openclaw/workspace/skills/anterior-cingulate-memory
./install.sh --with-cron
```

This will:
- Create `memory/acc-state.json` with empty patterns
- Generate `ACC_STATE.md` for session context
- Set up cron for analysis 3x daily (4 AM, 12 PM, 8 PM)

### 2. Check current state

```bash
./scripts/load-state.sh
# ⚡ ACC State Loaded:
# Active patterns: 2
# - tone_mismatch: 2x (warning)
# - missed_context: 1x (normal)
```

### 3. Manual error logging

```bash
./scripts/log-error.sh \
  --pattern "factual_error" \
  --context "Stated Python 3.9 was latest when it's 3.12" \
  --mitigation "Always web search for version numbers"
```

### 4. Check for resolved patterns

```bash
./scripts/resolve-check.sh
# Checks patterns not seen in 30+ days
```

## Scripts

| Script | Purpose |
|--------|---------|
| `preprocess-errors.sh` | Extract user+assistant exchanges since watermark |
| `encode-pipeline.sh` | Run full preprocessing pipeline |
| `log-error.sh` | Log an error with pattern, context, mitigation |
| `load-state.sh` | Human-readable state for session context |
| `resolve-check.sh` | Check for patterns ready to resolve (30+ days) |
| `update-watermark.sh` | Update processing watermark |
| `sync-state.sh` | Generate ACC_STATE.md from acc-state.json |
| `log-event.sh` | Log events for brain analytics |

## How It Works

### 1. Preprocessing Pipeline

The `encode-pipeline.sh` extracts exchanges from session transcripts:

```bash
./scripts/encode-pipeline.sh --no-spawn
# ⚡ ACC Encode Pipeline
# Step 1: Extracting exchanges...
# Found 47 exchanges to analyze
```

Output: `pending-errors.json` with user+assistant pairs:
```json
[
  {
    "assistant_text": "The latest Python version is 3.9",
    "user_text": "Actually it's 3.12 now",
    "timestamp": "2026-02-11T10:00:00Z"
  }
]
```

### 2. Error Analysis (via Cron Agent)

An LLM (configured via `ACC_MODELS`) analyzes each exchange for:
- Direct corrections ("no", "wrong", "that's not right")
- Implicit corrections ("actually...", "I meant...")
- Frustration signals ("you're not understanding")
- User confusion caused by the agent

### 3. Pattern Tracking

Errors are logged with pattern names:
```bash
./scripts/log-error.sh --pattern "factual_error" --context "..." --mitigation "..."
```

Patterns escalate with repetition:
- **1x** → normal (noted)
- **2x** → warning (watch for this)
- **3+** → critical (actively avoid!)

### 4. Resolution

Patterns not seen for 30+ days move to resolved:
```bash
./scripts/resolve-check.sh
# ✓ Resolved: version_numbers (32 days clear)
```

## Cron Schedule

Default: 3x daily for faster feedback loop

```bash
# Add to cron
openclaw cron add --name acc-analysis \
  --cron "0 4,12,20 * * *" \
  --session isolated \
  --agent-turn "Run ACC analysis pipeline..."
```

## State File Format

```json
{
  "version": "2.0",
  "lastUpdated": "2026-02-11T12:00:00Z",
  "activePatterns": {
    "factual_error": {
      "count": 3,
      "severity": "critical",
      "firstSeen": "2026-02-01T10:00:00Z",
      "lastSeen": "2026-02-10T15:00:00Z",
      "context": "Stated outdated version numbers",
      "mitigation": "Always verify versions with web search"
    }
  },
  "resolved": {
    "tone_mismatch": {
      "count": 2,
      "resolvedAt": "2026-02-11T04:00:00Z",
      "daysClear": 32
    }
  },
  "stats": {
    "totalErrorsLogged": 15
  }
}
```

## Event Logging

Track ACC activity over time:

```bash
./scripts/log-event.sh analysis errors_found=2 patterns_active=3 patterns_resolved=1
```

Events append to `~/.openclaw/workspace/memory/brain-events.jsonl`:
```json
{"ts":"2026-02-11T12:00:00Z","type":"acc","event":"analysis","errors_found":2,"patterns_active":3}
```

## Integration with OpenClaw

### Add to session startup (AGENTS.md)

```markdown
## Every Session
1. Load hippocampus: `./scripts/load-core.sh`
2. Load emotional state: `./scripts/load-emotion.sh`
3. **Load error patterns:** `~/.openclaw/workspace/skills/anterior-cingulate-memory/scripts/load-state.sh`
```

### Behavior Guidelines

When you see patterns in ACC state:
- 🔴 **Critical (3+)** — actively verify before responding in this area
- ⚠️ **Warning (2x)** — be extra careful
- ✅ **Resolved** — lesson learned, don't repeat

## Future: Amygdala Integration

*Planned:* Connect ACC to amygdala so errors affect emotional state:
- Errors → lower valence, higher alertness
- Clean runs → maintain positive state
- Pattern resolution → sense of accomplishment

## AI Brain Series

| Part | Function | Status |
|------|----------|--------|
| [hippocampus](https://www.clawhub.ai/skills/hippocampus) | Memory formation, decay, reinforcement | ✅ Live |
| [amygdala-memory](https://www.clawhub.ai/skills/amygdala-memory) | Emotional processing | ✅ Live |
| [vta-memory](https://www.clawhub.ai/skills/vta-memory) | Reward and motivation | ✅ Live |
| **anterior-cingulate-memory** | Conflict detection, error monitoring | ✅ Live |
| [basal-ganglia-memory](https://www.clawhub.ai/skills/basal-ganglia-memory) | Habit formation | 🚧 Development |
| [insula-memory](https://www.clawhub.ai/skills/insula-memory) | Internal state awareness | 🚧 Development |

## Philosophy

The ACC in the human brain creates that "something's off" feeling — the pre-conscious awareness that you've made an error. This skill gives AI agents a similar capability: persistent awareness of mistake patterns that influences future behavior.

Mistakes aren't failures. They're data. The ACC turns that data into learning.

---

*Built with ⚡ by the OpenClaw community*

## [Additional Markdown]

### README.md

# ACC Error Memory ⚡

> Error pattern tracking for AI agents — the "something's off" detector

Part of the [AI Brain series](https://clawhub.ai/skills?tag=ai-brain) — giving AI agents human-like cognitive components.

## What It Does

Track errors and learn from mistakes:

- **Detects** when users correct or express frustration
- **Logs** error patterns with context and mitigations
- **Escalates** recurring patterns (normal → warning → critical)
- **Resolves** patterns that haven't recurred in 30+ days

## Quick Install

```bash
clawhub install acc-error-memory
cd ~/.openclaw/workspace/skills/acc-error-memory
./install.sh --with-cron
```

## How It Works

1. **Preprocessing** — Extracts user+assistant exchanges from transcripts
2. **Analysis** — LLM detects corrections, frustration, confusion
3. **Logging** — Errors logged with pattern names
4. **Tracking** — Patterns escalate with repetition

```
Exchange: "The latest Python is 3.9" → "Actually it's 3.12"
         ↓
Pattern: factual_error (now at 2x = warning)
         ↓
Mitigation: "Always verify versions with web search"
```

## At Session Start

Load ACC state to see what to watch for:

```bash
./scripts/load-state.sh

# ⚡ ACC State:
# 🔴 factual_error: 3x (critical) — verify before stating facts
# ⚠️ tone_mismatch: 2x (warning) — match user's emotional state
# ✅ missed_context: resolved 32 days ago
```

## Related Skills

| Skill | Function |
|-------|----------|
| [hippocampus](https://clawhub.ai/skills/hippocampus) | Memory with decay/reinforcement |
| [amygdala-memory](https://clawhub.ai/skills/amygdala-memory) | Emotional state tracking |
| [vta-memory](https://clawhub.ai/skills/vta-memory) | Motivation/reward system |

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "impkind",
  "slug": "acc-error-memory",
  "displayName": "ACC Error Memory",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770833752017,
    "commit": "https://github.com/openclaw/skills/commit/42d714c7d8553d3d23b685d0370d6083a5356b27"
  },
  "history": []
}
```

### install.sh

```shell
#!/bin/bash
# Install ACC (Anterior Cingulate Memory) skill
#
# Usage:
#   ./install.sh              # Basic install
#   ./install.sh --with-cron  # Install + set up cron jobs

set -e

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
SKILL_DIR="$(cd "$(dirname "$0")" && pwd)"
STATE_FILE="$WORKSPACE/memory/acc-state.json"
WATERMARK_FILE="$WORKSPACE/memory/acc-watcher-watermark.json"
STATE_MD="$WORKSPACE/ACC_STATE.md"

WITH_CRON=false
while [[ $# -gt 0 ]]; do
    case $1 in
        --with-cron) WITH_CRON=true; shift ;;
        *) shift ;;
    esac
done

echo "⚡ Installing ACC (Anterior Cingulate Memory)"
echo "============================================="
echo ""

# Create memory directory
mkdir -p "$WORKSPACE/memory"

# Initialize state file if not exists
if [ ! -f "$STATE_FILE" ]; then
    echo "Creating acc-state.json..."
    cat > "$STATE_FILE" << 'EOF'
{
  "version": "2.0",
  "lastUpdated": null,
  "activePatterns": {},
  "resolved": {},
  "stats": {
    "totalErrorsLogged": 0,
    "totalScreened": 0,
    "totalAnalyzed": 0
  }
}
EOF
fi

# Initialize watermark if not exists
if [ ! -f "$WATERMARK_FILE" ]; then
    echo "Creating watermark file..."
    cat > "$WATERMARK_FILE" << EOF
{
  "session": null,
  "line": 0,
  "timestamp": "$(date -u +"%Y-%m-%dT%H:%M:%SZ")"
}
EOF
fi

# Generate initial state markdown
echo "Generating ACC_STATE.md..."
"$SKILL_DIR/scripts/sync-state.sh" 2>/dev/null || true

# Make scripts executable
chmod +x "$SKILL_DIR/scripts/"*.sh 2>/dev/null || true

echo ""
echo "✅ ACC installed!"
echo ""
echo "Files created:"
echo "  - $STATE_FILE"
echo "  - $WATERMARK_FILE"
echo "  - $STATE_MD"
echo ""

if [ "$WITH_CRON" = true ]; then
    echo "Setting up cron jobs..."
    echo ""
    echo "Add this cron job (runs 3x daily at 4 AM, 12 PM, 8 PM):"
    echo ""
    echo "  openclaw cron add --name acc-analysis \\"
    echo "    --cron '0 4,12,20 * * *' \\"
    echo "    --session isolated \\"
    echo "    --agent-turn 'Run ACC error analysis: encode-pipeline.sh, analyze exchanges, log errors, update watermark'"
    echo ""
fi

echo "┌─────────────────────────────────────────────┐"
echo "│  Load at session start:                     │"
echo "│  $SKILL_DIR/scripts/load-state.sh           │"
echo "└─────────────────────────────────────────────┘"
```

### scripts/analyze-day.sh

```shell
#!/bin/bash
# ACC: Analyze yesterday's transcript for errors
# Called by daily cron job

set -e

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
STATE_FILE="$WORKSPACE/memory/acc-state.json"
TRANSCRIPTS_DIR="$HOME/.openclaw/sessions"

echo "⚡ ACC Daily Analysis"
echo "===================="

# Find yesterday's main session transcript
YESTERDAY=$(date -v-1d +%Y-%m-%d 2>/dev/null || date -d 'yesterday' +%Y-%m-%d)
echo "Analyzing: $YESTERDAY"

# Get list of transcript files modified yesterday or today (to catch spanning sessions)
# The cron agent will read these and analyze them

echo ""
echo "📋 Transcript files to analyze:"
find "$TRANSCRIPTS_DIR" -name "*.jsonl" -mtime -2 2>/dev/null | head -10

echo ""
echo "📊 Current ACC State:"
cat "$STATE_FILE" | python3 -c "
import json, sys
state = json.load(sys.stdin)
active = state.get('activePatterns', {})
resolved = state.get('resolved', {})
print(f'Active patterns: {len(active)}')
print(f'Resolved patterns: {len(resolved)}')
for name, data in active.items():
    print(f'  - {name}: {data.get(\"count\", 0)}x ({data.get(\"severity\", \"normal\")})')
"

echo ""
echo "🔍 Analysis task for agent:"
echo "1. Read recent transcripts"
echo "2. Look for: user corrections, 'no/wrong', frustration, confusion"
echo "3. Identify error patterns"
echo "4. Call log-error.sh for each found"
echo "5. Run resolve-check.sh to archive old patterns"
```

### scripts/calibrate-patterns.sh

```shell
#!/bin/bash
# ACC Pattern Calibration — Self-improving regex system
# Samples exchanges, sends to LLM, compares against regex coverage.
# Learns new patterns from gaps between regex and LLM classification.
#
# Usage:
#   calibrate-patterns.sh <pending-errors.json>
#   calibrate-patterns.sh <pending-errors.json> 0.20   # 20% sample
#
# Output: Stats to stderr, updates learned-patterns.json in place

set -e

INPUT_FILE="${1:?Usage: calibrate-patterns.sh <pending-errors.json> [sample_rate]}"
SAMPLE_RATE="${2:-0.15}"

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
LEARNED_FILE="$WORKSPACE/memory/learned-patterns.json"
CALIBRATION_STATE="$WORKSPACE/memory/calibration-state.json"

if [ ! -f "$INPUT_FILE" ]; then
    echo "No input file, skipping calibration" >&2
    exit 0
fi

ACC_MODELS="${ACC_MODELS:-claude --model haiku -p,claude --model sonnet -p}"
export INPUT_FILE SAMPLE_RATE LEARNED_FILE CALIBRATION_STATE ACC_MODELS

python3 << 'PYTHON'
import json
import random
import re
import subprocess
import sys
import os
from datetime import datetime, timezone

input_file = os.environ['INPUT_FILE']
sample_rate = float(os.environ['SAMPLE_RATE'])
learned_file = os.environ['LEARNED_FILE']
calibration_state_file = os.environ['CALIBRATION_STATE']

# --- Load data ---

try:
    with open(input_file) as f:
        all_exchanges = json.load(f)
except (json.JSONDecodeError, FileNotFoundError):
    print("Cannot read input file, skipping calibration", file=sys.stderr)
    sys.exit(0)

if not isinstance(all_exchanges, list) or len(all_exchanges) < 5:
    print(f"Too few exchanges ({len(all_exchanges) if isinstance(all_exchanges, list) else 0}), skipping calibration", file=sys.stderr)
    sys.exit(0)

try:
    with open(learned_file) as f:
        learned_data = json.load(f)
except (json.JSONDecodeError, FileNotFoundError):
    learned_data = {"patterns": [], "maxPatterns": 50, "version": 1}

try:
    with open(calibration_state_file) as f:
        cal_state = json.load(f)
except (json.JSONDecodeError, FileNotFoundError):
    cal_state = {
        "runCount": 0, "calibrationInterval": 10, "lastCalibration": None,
        "stats": {"calibrationRuns": 0, "samplesAnalyzed": 0, "regexMisses": 0, "patternsAdded": 0}
    }

# --- Hardcoded patterns (same as prefilter-exchanges.sh) ---

HARDCODED_PATTERNS = [
    # Corrections
    r'\bno,', r'^no\s', r'\bwrong\b', r'\bactually[,.\s]',
    r'\bnot what i\b', r'\bthats not\b', r"\bthat\'s not\b", r'\bthat is not\b',
    r'\bshould be\b', r'\bshould have\b', r'\bwhy did you\b', r"\bwhy didn\'?t you\b",
    r'\bnot right\b', r'\bmistake\b', r'\bincorrect\b',
    # Frustration
    r'\byou missed\b', r'\bi already said\b', r'\bi already told\b',
    r'\bagain\b', r'\bstill not\b', r'\bcheck again\b', r'\btry again\b',
    r'\bfix\b', r'\bfixed\b',
    # Confusion
    r"\bi don\'?t understand\b", r'\bwhat do you mean\b', r'\bhuh\?', r'\bwhat\?',
]

def get_all_patterns():
    """Combine hardcoded + learned patterns."""
    all_p = list(HARDCODED_PATTERNS)
    for entry in learned_data.get("patterns", []):
        all_p.append(entry["pattern"])
    return all_p

def regex_would_catch(user_text, patterns):
    """Check if any pattern matches the user text."""
    for p in patterns:
        try:
            if re.search(p, user_text, re.IGNORECASE):
                return True
        except re.error:
            continue
    return False

# --- Sample exchanges ---

sample_size = max(3, int(len(all_exchanges) * sample_rate))
sample_size = min(sample_size, len(all_exchanges))
sample = random.sample(all_exchanges, sample_size)

print(f"CALIBRATION: Sampling {sample_size}/{len(all_exchanges)} exchanges ({sample_rate*100:.0f}%)", file=sys.stderr)

# --- LLM classification (bypass regex, send raw to LLM) ---

CLASSIFY_PROMPT = """You are classifying a conversation exchange. The user message follows an assistant message.

Assistant said:
{assistant_text}

User replied:
{user_text}

Is the user's message a correction, complaint, or expression of frustration with the assistant? Answer YES or NO only."""

# Parse models from ACC_MODELS env var (comma-separated CLI commands)
acc_models_str = os.environ.get('ACC_MODELS', 'claude --model haiku -p,claude --model sonnet -p')
MODELS = []
for i, cmd_str in enumerate(acc_models_str.split(',')):
    cmd_parts = cmd_str.strip().split()
    if cmd_parts:
        model_name = f"model_{i+1}" if len(MODELS) > 0 else cmd_parts[0]
        MODELS.append((model_name, cmd_parts))

def llm_classify(assistant_text, user_text):
    """Classify via LLM. Returns True if error, False if not, None if failed."""
    prompt = CLASSIFY_PROMPT.format(
        assistant_text=assistant_text[:500],
        user_text=user_text[:500]
    )
    for model_name, cmd_prefix in MODELS:
        try:
            result = subprocess.run(
                cmd_prefix + [prompt],
                capture_output=True, text=True, timeout=45
            )
            if result.returncode == 0 and result.stdout.strip():
                return 'YES' in result.stdout.strip().upper()
        except (subprocess.TimeoutExpired, Exception):
            continue
    return None

# Classify each sample exchange
llm_errors = []      # LLM says YES
llm_non_errors = []  # LLM says NO

for exchange in sample:
    user_text = exchange.get('user_text', '')
    assistant_text = exchange.get('assistant_text', '')
    if not user_text:
        continue

    is_error = llm_classify(assistant_text, user_text)
    if is_error is None:
        print(f"  LLM failed on exchange, skipping", file=sys.stderr)
        continue
    if is_error:
        llm_errors.append(exchange)
    else:
        llm_non_errors.append(exchange)

print(f"CALIBRATION: LLM classified {len(llm_errors)} errors, {len(llm_non_errors)} non-errors from {sample_size} samples", file=sys.stderr)

# --- Find regex misses (LLM found error but regex wouldn't catch it) ---

all_patterns = get_all_patterns()
regex_misses = []

for exchange in llm_errors:
    user_text = exchange.get('user_text', '')
    if not regex_would_catch(user_text, all_patterns):
        regex_misses.append(exchange)

print(f"CALIBRATION: {len(regex_misses)} regex misses (LLM caught but regex missed)", file=sys.stderr)

# --- Extract patterns from misses ---

# Strong keywords that signal errors
STRONG_KEYWORDS = [
    'hallucinated', 'outdated', 'broken', 'borked', 'nonsense',
    'fabricated', 'invented', 'terrible', 'useless', 'disappeared',
    'doesnt work', "doesn't work", 'not working', 'stopped working',
    'you forgot', 'you broke', 'you deleted', 'you removed',
    'thats wrong', "that's wrong", 'completely wrong',
]

# Phrase templates to try
PHRASE_TEMPLATES = [
    r"you \w+ed",
    r"thats \w+",
    r"that's \w+",
    r"this is \w+",
    r"not \w+ing",
    r"why didn'?t",
    r"where is the \w+",
    r"where did the \w+",
]

def extract_candidate_patterns(user_text):
    """Try to extract a useful pattern from user text."""
    text_lower = user_text.lower()
    candidates = []

    # Check for strong keywords
    for kw in STRONG_KEYWORDS:
        if kw in text_lower:
            # Build a word-boundary pattern from the keyword
            escaped = re.escape(kw)
            pattern = r'\b' + escaped + r'\b'
            candidates.append(pattern)

    # Check phrase templates
    for template in PHRASE_TEMPLATES:
        match = re.search(template, text_lower)
        if match:
            # Use the matched phrase as a pattern
            matched_text = match.group()
            # Only if it's specific enough (>5 chars)
            if len(matched_text) > 5:
                candidates.append(r'\b' + re.escape(matched_text) + r'\b')

    return candidates

def validate_pattern(pattern, non_errors, max_false_positives=2):
    """Reject if pattern matches too many non-errors."""
    false_positives = 0
    try:
        compiled = re.compile(pattern, re.IGNORECASE)
    except re.error:
        return False

    for exchange in non_errors:
        user_text = exchange.get('user_text', '')
        if compiled.search(user_text):
            false_positives += 1
            if false_positives > max_false_positives:
                return False
    return True

def pattern_already_exists(pattern, existing_patterns):
    """Check if pattern is already in learned or hardcoded patterns."""
    for p in existing_patterns:
        if p == pattern:
            return True
    return False

new_patterns_added = 0
max_patterns = learned_data.get("maxPatterns", 50)

for exchange in regex_misses:
    user_text = exchange.get('user_text', '')
    candidates = extract_candidate_patterns(user_text)

    for candidate in candidates:
        # Skip if already known
        if pattern_already_exists(candidate, all_patterns):
            continue

        # Validate against non-errors
        if not validate_pattern(candidate, llm_non_errors):
            print(f"  REJECTED (false positives): {candidate}", file=sys.stderr)
            continue

        # Check max patterns cap
        if len(learned_data["patterns"]) >= max_patterns:
            print(f"  SKIPPED (max patterns reached): {candidate}", file=sys.stderr)
            break

        # Add the pattern
        learned_data["patterns"].append({
            "pattern": candidate,
            "source_text": user_text[:200],
            "added": datetime.now(timezone.utc).isoformat(),
            "calibration_run": cal_state["stats"]["calibrationRuns"] + 1
        })
        all_patterns.append(candidate)
        new_patterns_added += 1
        print(f"  LEARNED: {candidate}", file=sys.stderr)

# --- Update state files ---

cal_state["stats"]["calibrationRuns"] += 1
cal_state["stats"]["samplesAnalyzed"] += len(sample)
cal_state["stats"]["regexMisses"] += len(regex_misses)
cal_state["stats"]["patternsAdded"] += new_patterns_added
cal_state["lastCalibration"] = datetime.now(timezone.utc).isoformat()

with open(learned_file, 'w') as f:
    json.dump(learned_data, f, indent=2)
    f.write('\n')

with open(calibration_state_file, 'w') as f:
    json.dump(cal_state, f, indent=2)
    f.write('\n')

# --- Save confirmed errors for pipeline to use ---
# This allows calibration runs to skip Haiku screening
workspace = os.environ.get('WORKSPACE', os.path.expanduser('~/.openclaw/workspace'))
calib_errors_file = os.path.join(workspace, 'memory', 'calibration-errors.json')
with open(calib_errors_file, 'w') as f:
    json.dump(llm_errors, f, indent=2)
    f.write('\n')

# --- Report ---

print(f"", file=sys.stderr)
print(f"CALIBRATION COMPLETE:", file=sys.stderr)
print(f"  Samples analyzed: {len(sample)}", file=sys.stderr)
print(f"  LLM errors found: {len(llm_errors)}", file=sys.stderr)
print(f"  Regex misses: {len(regex_misses)}", file=sys.stderr)
print(f"  New patterns learned: {new_patterns_added}", file=sys.stderr)
print(f"  Total learned patterns: {len(learned_data['patterns'])}", file=sys.stderr)
PYTHON
```

### scripts/encode-pipeline.sh

```shell
#!/bin/bash
# ACC Encode Pipeline — Preprocess exchanges for error analysis
# Run this before the cron agent analyzes errors
#
# Usage:
#   encode-pipeline.sh                 # Normal incremental run
#   encode-pipeline.sh --no-spawn      # Just preprocess, don't spawn agent
#   encode-pipeline.sh --full          # Process all history

set -e

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
SKILL_DIR="$(dirname "$0")/.."
PENDING_FILE="$WORKSPACE/memory/pending-errors.json"
CALIBRATION_STATE="$WORKSPACE/memory/calibration-state.json"

echo "⚡ ACC Encode Pipeline"
echo "====================="

# --- Run counter & calibration check ---
RUN_COUNT=0
CAL_INTERVAL=10
if [ -f "$CALIBRATION_STATE" ]; then
    RUN_COUNT=$(python3 -c "import json; d=json.load(open('$CALIBRATION_STATE')); print(d.get('runCount',0))")
    CAL_INTERVAL=$(python3 -c "import json; d=json.load(open('$CALIBRATION_STATE')); print(d.get('calibrationInterval',10))")
fi
RUN_COUNT=$((RUN_COUNT + 1))
# Update runCount in state file
python3 -c "
import json
try:
    with open('$CALIBRATION_STATE') as f: d=json.load(f)
except: d={'runCount':0,'calibrationInterval':10,'lastCalibration':None,'stats':{'calibrationRuns':0,'samplesAnalyzed':0,'regexMisses':0,'patternsAdded':0}}
d['runCount']=$RUN_COUNT
with open('$CALIBRATION_STATE','w') as f: json.dump(d,f,indent=2); f.write('\n')
"
IS_CALIBRATION=false
if [ $((RUN_COUNT % CAL_INTERVAL)) -eq 0 ]; then
    IS_CALIBRATION=true
    echo "🔬 CALIBRATION RUN (#$RUN_COUNT)"
fi
echo "Run #$RUN_COUNT (calibration every $CAL_INTERVAL runs)"
echo ""

# Parse arguments
NO_SPAWN=false
EXTRA_ARGS=""
while [[ $# -gt 0 ]]; do
    case $1 in
        --no-spawn) NO_SPAWN=true; shift ;;
        --full) EXTRA_ARGS="--full"; shift ;;
        *) shift ;;
    esac
done

# Step 1: Preprocess
echo ""
echo "Step 1: Extracting exchanges..."
"$SKILL_DIR/scripts/preprocess-errors.sh" $EXTRA_ARGS

# Step 2: Check results
if [ ! -f "$PENDING_FILE" ]; then
    echo "No pending exchanges file created"
    exit 0
fi

TOTAL_COUNT=$(python3 -c "import json; print(len(json.load(open('$PENDING_FILE'))))")
echo ""
echo "Step 2: Found $TOTAL_COUNT total exchanges"

if [ "$TOTAL_COUNT" -eq 0 ]; then
    echo "Nothing to analyze"
    rm -f "$PENDING_FILE"
    exit 0
fi

# Step 2.5: Calibration (if this is a calibration run)
if [ "$IS_CALIBRATION" = true ]; then
    echo ""
    echo "Step 2.5: 🔬 Running pattern calibration..."
    # Calibration outputs confirmed errors to calibration-errors.json
    "$SKILL_DIR/scripts/calibrate-patterns.sh" "$PENDING_FILE" 0.15 || echo "Calibration failed (non-fatal)"
    
    # Use calibration results directly (skip regex + LLM screening)
    CALIB_ERRORS="$WORKSPACE/memory/calibration-errors.json"
    if [ -f "$CALIB_ERRORS" ]; then
        COUNT=$(python3 -c "import json; print(len(json.load(open('$CALIB_ERRORS'))))")
        if [ "$COUNT" -gt 0 ]; then
            cp "$CALIB_ERRORS" "$PENDING_FILE"
            echo ""
            echo "Step 3: Using $COUNT errors from calibration (skipping regex+LLM)"
            echo ""
            echo "Pending file: $PENDING_FILE"
            echo ""
            echo "Ready for cron agent to analyze."
            exit 0
        fi
    fi
    echo "No errors from calibration — nothing to analyze"
    rm -f "$PENDING_FILE"
    exit 0
fi

# --- Normal run (non-calibration) ---

# Step 3: Pre-filter for cost optimization
echo ""
echo "Step 3: Pre-filtering for error signals..."
FILTERED=$("$SKILL_DIR/scripts/prefilter-exchanges.sh" "$PENDING_FILE")
echo "$FILTERED" > "$PENDING_FILE"

REGEX_COUNT=$(python3 -c "import json; print(len(json.load(open('$PENDING_FILE'))))")
echo "Filtered $TOTAL_COUNT exchanges → $REGEX_COUNT candidates ($(( (TOTAL_COUNT - REGEX_COUNT) * 100 / TOTAL_COUNT ))% reduction)"

if [ "$REGEX_COUNT" -eq 0 ]; then
    echo "No error signals detected — nothing to analyze"
    rm -f "$PENDING_FILE"
    exit 0
fi

# Step 4: LLM screening (confirmation via ACC_MODELS)
echo ""
echo "Step 4: LLM screening ($REGEX_COUNT candidates)..."
SCREENED=$("$SKILL_DIR/scripts/haiku-screen.sh" "$PENDING_FILE")
echo "$SCREENED" > "$PENDING_FILE"

COUNT=$(python3 -c "import json; print(len(json.load(open('$PENDING_FILE'))))")
echo "LLM confirmed $REGEX_COUNT → $COUNT errors"

if [ "$COUNT" -eq 0 ]; then
    echo "LLM rejected all candidates — nothing to analyze"
    rm -f "$PENDING_FILE"
    exit 0
fi

echo ""
echo "Step 5: $COUNT exchanges ready for analysis"
echo ""
echo "Pending file: $PENDING_FILE"
echo ""
echo "Ready for cron agent to analyze. Run:"
echo "  cat $PENDING_FILE"
```

### scripts/get-lessons.sh

```shell
#!/bin/bash
# ACC: Retrieve lessons learned from resolved patterns
# Use this to check what worked before making decisions in similar contexts
#
# Usage:
#   get-lessons.sh                    # List all lessons
#   get-lessons.sh --pattern "name"   # Get specific lesson
#   get-lessons.sh --json             # Output raw JSON

set -e

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
STATE_FILE="$WORKSPACE/memory/acc-state.json"

PATTERN=""
JSON_MODE=false

while [[ $# -gt 0 ]]; do
    case $1 in
        --pattern) PATTERN="$2"; shift 2 ;;
        --json) JSON_MODE=true; shift ;;
        *) echo "Unknown option: $1"; exit 1 ;;
    esac
done

export PATTERN JSON_MODE

python3 << 'PYTHON'
import json
import os
import sys

workspace = os.environ.get('WORKSPACE', os.path.expanduser('~/.openclaw/workspace'))
state_file = os.path.join(workspace, 'memory', 'acc-state.json')
pattern_filter = os.environ.get('PATTERN', '')
json_mode = os.environ.get('JSON_MODE', 'false') == 'true'

with open(state_file) as f:
    state = json.load(f)

resolved = state.get('resolved', {})

if not resolved:
    print("No resolved patterns yet. Lessons accumulate as error patterns are resolved (30+ days clear).")
    sys.exit(0)

# Filter if pattern specified
if pattern_filter:
    if pattern_filter in resolved:
        resolved = {pattern_filter: resolved[pattern_filter]}
    else:
        # Fuzzy match
        matches = {k: v for k, v in resolved.items() if pattern_filter.lower() in k.lower()}
        if matches:
            resolved = matches
        else:
            print(f"No resolved pattern matching '{pattern_filter}'")
            sys.exit(1)

if json_mode:
    print(json.dumps(resolved, indent=2))
    sys.exit(0)

# Human-readable output
print(f"📚 Lessons Learned ({len(resolved)} resolved pattern(s))")
print("=" * 50)

for name, data in resolved.items():
    print(f"\n🎓 {name}")
    print(f"   Context: {data.get('context', 'unknown')}")
    count = data.get('count', 0)
    days_clear = data.get('daysClear', 0)
    print(f"   Occurred {count}x, clear for {days_clear} days")

    lesson = data.get('lesson', {})
    if isinstance(lesson, dict) and lesson:
        print(f"   What worked: {lesson.get('mitigation', 'unknown')}")
        print(f"   Resolution type: {lesson.get('resolutionType', 'unknown')}")
        insight = lesson.get('insight', '')
        if insight:
            print(f"   Insight: {insight}")
        note = lesson.get('note', '')
        if note:
            print(f"   Note: {note}")
    else:
        # Legacy format
        lesson_text = data.get('lessonLearned', str(lesson) if lesson else 'unknown')
        print(f"   Lesson: {lesson_text}")

    resolved_on = data.get('resolvedOn', 'unknown')
    if resolved_on != 'unknown':
        print(f"   Resolved: {resolved_on[:10]}")
PYTHON
```

### scripts/haiku-screen.sh

```shell
#!/bin/bash
# ACC LLM Screening — Multi-model error signal classification
# Uses configurable models (primary → fallback) to confirm whether regex-filtered
# exchanges are actual errors.
#
# Usage:
#   haiku-screen.sh <pending-errors.json>
#
# Environment:
#   ACC_MODELS  Comma-separated CLI commands to try in order (each invoked with prompt as final arg)
#               Default: "claude --model haiku -p,claude --model sonnet -p"
#               Example: "ollama run llama3 -p,openai gpt-4 -p"
#
# Output: Filtered JSON array to stdout (only confirmed errors)
# Logs screening stats to stderr (including which models were used)

set -e

INPUT_FILE="${1:?Usage: haiku-screen.sh <pending-errors.json>}"

if [ ! -f "$INPUT_FILE" ]; then
    echo "[]"
    exit 0
fi

ACC_MODELS="${ACC_MODELS:-claude --model haiku -p,claude --model sonnet -p}"
export INPUT_FILE ACC_MODELS

python3 << 'PYTHON'
import json
import subprocess
import sys
import os

input_file = os.environ.get('INPUT_FILE', '')

try:
    with open(input_file) as f:
        exchanges = json.load(f)
except (json.JSONDecodeError, FileNotFoundError):
    print("[]")
    sys.exit(0)

if not isinstance(exchanges, list) or len(exchanges) == 0:
    print("[]")
    sys.exit(0)

PROMPT_TEMPLATE = """You are classifying a conversation exchange. The user message follows an assistant message.

Assistant said:
{assistant_text}

User replied:
{user_text}

Is the user's message a correction, complaint, or expression of frustration with the assistant? Answer YES or NO only."""

# Parse models from ACC_MODELS env var (comma-separated CLI commands)
# Default: "claude --model haiku -p,claude --model sonnet -p"
acc_models_str = os.environ.get('ACC_MODELS', 'claude --model haiku -p,claude --model sonnet -p')
MODELS = []
for i, cmd_str in enumerate(acc_models_str.split(',')):
    cmd_parts = cmd_str.strip().split()
    if cmd_parts:
        model_name = f"model_{i+1}" if len(MODELS) > 0 else cmd_parts[0]
        MODELS.append((model_name, cmd_parts))

def classify_exchange(prompt):
    """Try models in order until one succeeds."""
    for model_name, cmd_prefix in MODELS:
        try:
            result = subprocess.run(
                cmd_prefix + [prompt],
                capture_output=True, text=True, timeout=45
            )
            if result.returncode == 0 and result.stdout.strip():
                return model_name, result.stdout.strip().upper()
        except subprocess.TimeoutExpired:
            print(f"{model_name} timed out, trying fallback...", file=sys.stderr)
            continue
        except Exception as e:
            print(f"{model_name} error: {e}, trying fallback...", file=sys.stderr)
            continue
    return None, None

confirmed = []
model_stats = {}

for exchange in exchanges:
    assistant_text = exchange.get('assistant_text', '')[:500]
    user_text = exchange.get('user_text', '')[:500]

    if not user_text:
        continue

    prompt = PROMPT_TEMPLATE.format(
        assistant_text=assistant_text,
        user_text=user_text
    )

    model_used, answer = classify_exchange(prompt)
    
    if model_used:
        model_stats[model_used] = model_stats.get(model_used, 0) + 1
        if 'YES' in answer:
            confirmed.append(exchange)
    else:
        # All models failed — keep the exchange as safety fallback
        print(f"All models failed, keeping exchange as fallback", file=sys.stderr)
        confirmed.append(exchange)
        model_stats['fallback'] = model_stats.get('fallback', 0) + 1

total = len(exchanges)
kept = len(confirmed)
print(json.dumps(confirmed, indent=2), file=sys.stdout)

# Report stats
stats_str = ", ".join(f"{k}:{v}" for k, v in sorted(model_stats.items()))
print(f"LLM screening: {total} → {kept} confirmed errors (models: {stats_str})", file=sys.stderr)
PYTHON
```

### scripts/load-state.sh

```shell
#!/bin/bash
# ACC: Load state at session start
# Shows current error patterns and lessons learned

set -e

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
STATE_FILE="$WORKSPACE/memory/acc-state.json"
STATE_MD="$WORKSPACE/ACC_STATE.md"

# Check if state file exists
if [ ! -f "$STATE_FILE" ]; then
    echo "⚡ ACC: No state file yet (fresh start)"
    exit 0
fi

# Check if markdown state exists
if [ ! -f "$STATE_MD" ]; then
    echo "⚡ ACC: State exists but no ACC_STATE.md — run sync-state.sh"
    exit 0
fi

# Output the markdown state for context
echo "⚡ ACC State Loaded:"
echo ""
cat "$STATE_MD"
```

### scripts/log-error.sh

```shell
#!/bin/bash
# ACC: Log an error pattern
# Usage: log-error.sh --pattern "name" --context "what happened" [--mitigation "how to avoid"]

set -e

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
STATE_FILE="$WORKSPACE/memory/acc-state.json"

# Parse arguments
PATTERN=""
CONTEXT=""
MITIGATION=""

while [[ $# -gt 0 ]]; do
    case $1 in
        --pattern) PATTERN="$2"; shift 2 ;;
        --context) CONTEXT="$2"; shift 2 ;;
        --mitigation) MITIGATION="$2"; shift 2 ;;
        *) echo "Unknown option: $1"; exit 1 ;;
    esac
done

if [ -z "$PATTERN" ]; then
    echo "Usage: log-error.sh --pattern 'name' --context 'what happened' [--mitigation 'how to avoid']"
    exit 1
fi

PATTERN="$PATTERN" CONTEXT="$CONTEXT" MITIGATION="$MITIGATION" python3 << 'PYTHON'
import json
from datetime import datetime, timezone
from pathlib import Path
import os

workspace = os.environ.get('WORKSPACE', os.path.expanduser('~/.openclaw/workspace'))
state_file = Path(workspace) / 'memory' / 'acc-state.json'

pattern = os.environ.get('PATTERN', '')
context = os.environ.get('CONTEXT', '')
mitigation = os.environ.get('MITIGATION', '')

# Load state
with open(state_file) as f:
    state = json.load(f)

now = datetime.now(timezone.utc).isoformat()
active = state.setdefault('activePatterns', {})
resolved = state.setdefault('resolved', {})
config = state.get('config', {})
stats = state.setdefault('stats', {})

# Check if this was a resolved pattern (regression!)
regression = False
if pattern in resolved:
    print(f"⚠️ REGRESSION: '{pattern}' was resolved but occurred again!")
    # Extract lesson from old resolved data (supports both old and new format)
    old_data = resolved[pattern]
    old_lesson = old_data.get('lesson', {})
    old_mitigation = ''
    if isinstance(old_lesson, dict):
        old_mitigation = old_lesson.get('mitigation', '')
    if not old_mitigation:
        old_mitigation = old_data.get('lessonLearned', old_data.get('mitigation', ''))
    # Move back to active
    old_data_copy = resolved.pop(pattern)
    active[pattern] = {
        'count': old_data_copy.get('count', 0) + 1,
        'severity': 'critical',  # Regressions are always critical
        'firstSeen': old_data_copy.get('firstSeen', now),
        'lastSeen': now,
        'context': context or old_data_copy.get('context', ''),
        'mitigation': mitigation or old_mitigation,
        'regression': True,
        'previouslyResolvedOn': old_data_copy.get('resolvedOn'),
        'failedLesson': old_lesson if isinstance(old_lesson, dict) else {'mitigation': old_mitigation},
    }
    if isinstance(old_lesson, dict) and old_lesson:
        print(f"   Previous lesson was: {old_lesson.get('mitigation', 'unknown')}")
        print(f"   Resolution type was: {old_lesson.get('resolutionType', 'unknown')}")
    stats['totalRegressions'] = stats.get('totalRegressions', 0) + 1
    regression = True

elif pattern in active:
    # Existing pattern - increment
    data = active[pattern]
    data['count'] = data.get('count', 0) + 1
    data['lastSeen'] = now
    if context:
        data['context'] = context
    if mitigation:
        data['mitigation'] = mitigation
    
    # Update severity based on count
    count = data['count']
    if count >= config.get('criticalThreshold', 3):
        data['severity'] = 'critical'
    elif count >= config.get('warningThreshold', 2):
        data['severity'] = 'warning'
    
    print(f"📈 Error pattern '{pattern}' count: {count} (severity: {data['severity']})")

else:
    # New pattern
    active[pattern] = {
        'count': 1,
        'severity': 'normal',
        'firstSeen': now,
        'lastSeen': now,
        'context': context,
        'mitigation': mitigation or 'be more careful'
    }
    print(f"📝 New error pattern logged: '{pattern}'")

stats['totalErrorsLogged'] = stats.get('totalErrorsLogged', 0) + 1
state['lastUpdated'] = now

with open(state_file, 'w') as f:
    json.dump(state, f, indent=2)

# Check if we should alert (5+ occurrences)
if pattern in active:
    count = active[pattern].get('count', 0)
    if count >= config.get('alertThreshold', 5) and count % 5 == 0:
        print(f"🔴 ALERT: Error pattern '{pattern}' has occurred {count} times!")
        print(f"   Consider structural fix.")
PYTHON

# Sync state to markdown
"$WORKSPACE/skills/anterior-cingulate-memory/scripts/sync-state.sh"
```

### scripts/log-event.sh

```shell
#!/bin/bash
# log-event.sh — Log ACC events to brain-events.jsonl
# Part of the anterior-cingulate-memory skill (ClawHub: @ImpKind/anterior-cingulate-memory)
#
# Usage: log-event.sh <event> [key=value ...]
# Events: analysis, error_logged, pattern_resolved
#
# Examples:
#   log-event.sh analysis errors_found=1 patterns_active=3 patterns_resolved=0
#   log-event.sh error_logged pattern=tone_mismatch count=2
#   log-event.sh pattern_resolved pattern=version_numbers days_clear=30

set -e

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
LOG_FILE="$WORKSPACE/memory/brain-events.jsonl"

# Ensure log directory exists
mkdir -p "$(dirname "$LOG_FILE")"

# Arguments
EVENT="${1:-unknown}"
shift 1 2>/dev/null || true

# Build JSON object
TS=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
JSON="{\"ts\":\"$TS\",\"type\":\"acc\",\"event\":\"$EVENT\""

# Add any key=value pairs
for arg in "$@"; do
    KEY="${arg%%=*}"
    VALUE="${arg#*=}"
    if [[ "$VALUE" =~ ^-?[0-9]+\.?[0-9]*$ ]]; then
        JSON="$JSON,\"$KEY\":$VALUE"
    else
        VALUE="${VALUE//\"/\\\"}"
        JSON="$JSON,\"$KEY\":\"$VALUE\""
    fi
done

JSON="$JSON}"

echo "$JSON" >> "$LOG_FILE"
```

### scripts/prefilter-exchanges.sh

```shell
#!/bin/bash
# ACC Pre-filter — Cost optimization for error analysis pipeline
# Filters exchanges to only those containing error signals before sending to LLM
#
# Usage:
#   prefilter-exchanges.sh <pending-errors.json>
#   prefilter-exchanges.sh /path/to/pending-errors.json
#
# Output: Filtered JSON array to stdout
# Expects input: array of {assistant_text, user_text, timestamp, ...}

set -e

INPUT_FILE="${1:?Usage: prefilter-exchanges.sh <pending-errors.json>}"

if [ ! -f "$INPUT_FILE" ]; then
    echo "[]"
    exit 0
fi

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
LEARNED_FILE="$WORKSPACE/memory/learned-patterns.json"

export INPUT_FILE LEARNED_FILE

python3 << 'PYTHON'
import json
import re
import sys
import os

input_file = os.environ.get('INPUT_FILE', '')
learned_file = os.environ.get('LEARNED_FILE', '')

try:
    with open(input_file) as f:
        exchanges = json.load(f)
except (json.JSONDecodeError, FileNotFoundError):
    print("[]")
    sys.exit(0)

if not isinstance(exchanges, list):
    print("[]")
    sys.exit(0)

# Error signal patterns (case-insensitive)
# Corrections: user is telling assistant it was wrong
corrections = [
    r'\bno,',
    r'^no\s',
    r'\bwrong\b',
    r'\bactually[,.\s]',
    r'\bnot what i\b',
    r'\bthats not\b',
    r'\bthat\'s not\b',
    r'\bthat is not\b',
    r'\bshould be\b',
    r'\bshould have\b',
    r'\bwhy did you\b',
    r'\bwhy didn\'?t you\b',
    r'\bnot right\b',
    r'\bmistake\b',
    r'\bincorrect\b',
]

# Frustration: user is annoyed at repeated mistakes
frustration = [
    r'\byou missed\b',
    r'\bi already said\b',
    r'\bi already told\b',
    r'\bagain\b',
    r'\bstill not\b',
    r'\bcheck again\b',
    r'\btry again\b',
    r'\bfix\b',
    r'\bfixed\b',
]

# Confusion: user doesn't understand assistant's response
confusion = [
    r'\bi don\'?t understand\b',
    r'\bwhat do you mean\b',
    r'\bhuh\?',
    r'\bwhat\?',
]

all_patterns = corrections + frustration + confusion

# Load learned patterns from calibration system
learned_patterns = []
if learned_file:
    try:
        with open(learned_file) as f:
            learned_data = json.load(f)
        for entry in learned_data.get("patterns", []):
            learned_patterns.append(entry["pattern"])
    except (json.JSONDecodeError, FileNotFoundError, KeyError):
        pass

if learned_patterns:
    print(f"Loaded {len(learned_patterns)} learned patterns", file=sys.stderr)

all_patterns = all_patterns + learned_patterns
compiled = [re.compile(p, re.IGNORECASE) for p in all_patterns]

filtered = []
for exchange in exchanges:
    user_text = exchange.get('user_text', '')
    if not user_text:
        continue
    for pattern in compiled:
        if pattern.search(user_text):
            filtered.append(exchange)
            break

total = len(exchanges)
kept = len(filtered)
print(json.dumps(filtered, indent=2), file=sys.stdout)
print(f"Filtered {total} exchanges to {kept} candidates", file=sys.stderr)
PYTHON
```

### scripts/preprocess-errors.sh

```shell
#!/bin/bash
# Preprocess session transcripts to extract user+assistant exchanges for ACC analysis
# Finds pairs where user might be correcting/frustrated with the assistant
#
# Usage:
#   preprocess-errors.sh                # Process exchanges after watermark
#   preprocess-errors.sh --full         # Process ALL exchanges (ignore watermark)
#   preprocess-errors.sh --limit N      # Limit to last N exchanges
#
# Output: pending-errors.json with exchanges to analyze

set -e

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
AGENT_ID="${AGENT_ID:-main}"
TRANSCRIPT_DIR="$HOME/.openclaw/agents/$AGENT_ID/sessions"
OUTPUT="$WORKSPACE/memory/pending-errors.json"
WATERMARK_FILE="$WORKSPACE/memory/acc-watcher-watermark.json"

# Parse arguments
FULL_MODE=false
LIMIT=""
while [[ $# -gt 0 ]]; do
    case $1 in
        --full) FULL_MODE=true; shift ;;
        --limit) LIMIT="$2"; shift 2 ;;
        *) shift ;;
    esac
done

# Count session files
SESSION_COUNT=$(ls "$TRANSCRIPT_DIR"/*.jsonl 2>/dev/null | wc -l | tr -d ' ')
if [ "$SESSION_COUNT" -eq 0 ]; then
    echo "No session transcripts found in $TRANSCRIPT_DIR"
    exit 1
fi

echo "⚡ ACC Preprocess: Extracting exchanges from $SESSION_COUNT session files"
echo "Mode: $([ "$FULL_MODE" = true ] && echo 'FULL' || echo 'incremental')"

export TRANSCRIPT_DIR OUTPUT WATERMARK_FILE FULL_MODE LIMIT

python3 << 'PYTHON_SCRIPT'
import os
import sys
import json
from datetime import datetime
from glob import glob

transcript_dir = os.environ.get('TRANSCRIPT_DIR', '')
output_file = os.environ.get('OUTPUT', '')
watermark_file = os.environ.get('WATERMARK_FILE', '')
full_mode = os.environ.get('FULL_MODE', 'false') == 'true'
limit_str = os.environ.get('LIMIT', '')
limit = int(limit_str) if limit_str and limit_str.isdigit() else None

# Get watermark timestamp
watermark_ts = None
if not full_mode and os.path.exists(watermark_file):
    try:
        with open(watermark_file, 'r') as f:
            wm = json.load(f)
        ts_str = wm.get('timestamp')
        if ts_str:
            watermark_ts = datetime.fromisoformat(ts_str.replace('Z', '+00:00'))
            print(f"Watermark: {ts_str}")
    except:
        pass

if watermark_ts is None and not full_mode:
    print("Watermark: (none - starting fresh)")

# Collect all messages from all sessions
all_messages = []
session_files = glob(os.path.join(transcript_dir, '*.jsonl'))

for session_file in session_files:
    session_name = os.path.basename(session_file)
    line_num = 0
    try:
        with open(session_file, 'r', encoding='utf-8', errors='replace') as f:
            for line in f:
                line_num += 1
                line = line.strip()
                if not line:
                    continue
                
                try:
                    data = json.loads(line)
                except json.JSONDecodeError:
                    continue
                
                if data.get('type') != 'message':
                    continue
                
                msg = data.get('message', {})
                role = msg.get('role', '')
                if role not in ('user', 'assistant'):
                    continue
                
                ts_str = data.get('timestamp', '')
                if not ts_str:
                    continue
                
                try:
                    ts = datetime.fromisoformat(ts_str.replace('Z', '+00:00'))
                except:
                    continue
                
                # Filter by watermark
                if not full_mode and watermark_ts and ts <= watermark_ts:
                    continue
                
                # Extract text
                content = msg.get('content', [])
                text = ''
                if isinstance(content, list):
                    for item in content:
                        if isinstance(item, dict) and item.get('type') == 'text':
                            text = item.get('text', '')
                            break
                elif isinstance(content, str):
                    text = content
                
                # Clean and limit
                text = text[:1000].strip()
                if len(text) < 5:
                    continue
                
                # Skip system/cron messages
                if text.startswith('System:') and 'Cron:' in text:
                    continue
                
                all_messages.append({
                    'timestamp': ts_str,
                    'ts_parsed': ts,
                    'role': role,
                    'text': text,
                    'session': session_name,
                    'line': line_num
                })
    except Exception as e:
        continue

# Sort by timestamp
all_messages.sort(key=lambda x: x['ts_parsed'])

# Extract exchanges (assistant followed by user)
exchanges = []
for i, msg in enumerate(all_messages):
    if msg['role'] == 'assistant' and i + 1 < len(all_messages):
        next_msg = all_messages[i + 1]
        if next_msg['role'] == 'user':
            exchanges.append({
                'assistant_text': msg['text'][:500],
                'user_text': next_msg['text'][:500],
                'timestamp': next_msg['timestamp'],
                'session': next_msg['session'],
                'line': next_msg['line']
            })

# Apply limit
if limit and len(exchanges) > limit:
    exchanges = exchanges[-limit:]

# Write output
with open(output_file, 'w', encoding='utf-8') as f:
    json.dump(exchanges, f, indent=2, ensure_ascii=False)

print(f"Found {len(exchanges)} exchanges to analyze")
if exchanges:
    print(f"Latest: {exchanges[-1]['timestamp']}")
PYTHON_SCRIPT
```

### scripts/quick-check.sh

```shell
#!/bin/bash
# ACC Quick Check — Lightweight real-time error signal detection
# Runs inline during conversation (no LLM, pure pattern matching)
#
# Usage:
#   quick-check.sh --user "user's message" [--assistant "your last response"]
#   quick-check.sh --user "No, that's wrong. I meant the other file."
#
# Output:
#   JSON with signal level (none/low/medium/high) and matched indicators
#   Exit code: 0 = no signal, 1 = low, 2 = medium, 3 = high
#
# Design: Fast heuristic only. For deep analysis, use the full cron pipeline.

set -e

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
STATE_FILE="$WORKSPACE/memory/acc-state.json"

# Parse arguments
USER_TEXT=""
ASSISTANT_TEXT=""

while [[ $# -gt 0 ]]; do
    case $1 in
        --user) USER_TEXT="$2"; shift 2 ;;
        --assistant) ASSISTANT_TEXT="$2"; shift 2 ;;
        *) echo "Unknown option: $1"; exit 1 ;;
    esac
done

if [ -z "$USER_TEXT" ]; then
    echo '{"signal":"none","reason":"no input provided"}'
    exit 0
fi

export USER_TEXT ASSISTANT_TEXT

python3 << 'PYTHON'
import re
import json
import sys
import os

user_text = os.environ.get('USER_TEXT', '')
assistant_text = os.environ.get('ASSISTANT_TEXT', '')

# Normalize for matching
user_lower = user_text.lower().strip()

# Skip very short messages or obvious non-corrections
if len(user_lower) < 3:
    print(json.dumps({"signal": "none", "reason": "message too short"}))
    sys.exit(0)

# === SIGNAL PATTERNS ===
# Each pattern has a weight. We sum weights to determine signal level.

signals = []
weight = 0

# --- HIGH weight indicators (direct corrections) ---
high_patterns = [
    (r'\bno[,.]?\s+(that\'s |it\'s |you\'re )?(not |in)?correct\b', 'direct correction'),
    (r'\bthat\'s (wrong|incorrect|not right|not what)\b', 'direct correction'),
    (r'\byou\'re wrong\b', 'direct correction'),
    (r'\bwrong\b.{0,20}\b(answer|response|file|approach)\b', 'wrong answer'),
    (r'^no[.!,]', 'starts with no'),
    (r'\bstop\b.{0,15}\b(doing|that)\b', 'stop command'),
    (r'\bi (said|asked|meant|wanted)\b.{0,30}\bnot\b', 'user restating intent'),
    (r'\bdon\'t (do|change|touch|delete|modify|remove)\b', 'prohibition'),
    (r'\bundo\b|\brevert\b|\broll\s*back\b', 'undo request'),
    (r'\byou (broke|messed|screwed|ruined)\b', 'blame signal'),
]

for pattern, label in high_patterns:
    if re.search(pattern, user_lower):
        signals.append({"indicator": label, "weight": "high"})
        weight += 3

# --- MEDIUM weight indicators (implicit corrections) ---
medium_patterns = [
    (r'\bactually[,.]?\s', 'implicit correction (actually)'),
    (r'\bi meant\b', 'clarification (i meant)'),
    (r'\bnot what i\b', 'not what i wanted'),
    (r'\bthat\'s not\b', 'negation'),
    (r'\bplease (re-?read|look again|try again)\b', 'retry request'),
    (r'\bi already (said|told|mentioned|asked)\b', 'repeated instruction'),
    (r'\byou (missed|forgot|ignored|skipped|overlooked)\b', 'oversight signal'),
    (r'\bwhy (did you|are you|would you)\b', 'questioning decision'),
    (r'\bthat doesn\'t (work|make sense|help)\b', 'failure signal'),
    (r'\bstill (wrong|broken|not working|failing)\b', 'persistent error'),
]

for pattern, label in medium_patterns:
    if re.search(pattern, user_lower):
        signals.append({"indicator": label, "weight": "medium"})
        weight += 2

# --- LOW weight indicators (possible dissatisfaction) ---
low_patterns = [
    (r'^(no|nope|nah)\b', 'negative opener'),
    (r'\b(confused|confusing|unclear)\b', 'confusion signal'),
    (r'\bwhat\?\s*$', 'confused reaction'),
    (r'\bhuh\?\s*$', 'confused reaction'),
    (r'\b(sigh|ugh|ffs|smh)\b', 'frustration expression'),
    (r'\bnever\s*mind\b', 'giving up'),
    (r'\bforget (it|about)\b', 'giving up'),
    (r'\blet me (just |try to )?do it (myself|manually)\b', 'taking over'),
    (r'[!?]{2,}', 'emphatic punctuation'),
    (r'\.\.\.\s*$', 'trailing off (possible frustration)'),
]

for pattern, label in low_patterns:
    if re.search(pattern, user_lower):
        signals.append({"indicator": label, "weight": "low"})
        weight += 1

# --- Context boost: check against active patterns ---
# If user text matches context of an existing active pattern, boost the signal
workspace = os.environ.get('WORKSPACE', os.path.expanduser('~/.openclaw/workspace'))
state_file = os.path.join(workspace, 'memory', 'acc-state.json')
matched_patterns = []
try:
    with open(state_file) as f:
        state = json.load(f)
    for name, data in state.get('activePatterns', {}).items():
        context_words = data.get('context', '').lower().split()
        # Check if 2+ context words appear in user message
        matches = sum(1 for w in context_words if len(w) > 3 and w in user_lower)
        if matches >= 2:
            matched_patterns.append(name)
            weight += 2
except:
    pass

# === DETERMINE SIGNAL LEVEL ===
if weight >= 5:
    signal = "high"
    exit_code = 3
elif weight >= 3:
    signal = "medium"
    exit_code = 2
elif weight >= 1:
    signal = "low"
    exit_code = 1
else:
    signal = "none"
    exit_code = 0

result = {
    "signal": signal,
    "weight": weight,
    "indicators": signals,
}

if matched_patterns:
    result["matchedActivePatterns"] = matched_patterns

# Add suggestion for high signals
if signal == "high":
    result["suggestion"] = "Strong error signal. Consider acknowledging the mistake and adjusting approach."
elif signal == "medium":
    result["suggestion"] = "Possible correction detected. Double-check your last response."

print(json.dumps(result, indent=2))
sys.exit(exit_code)
PYTHON
```

### scripts/resolve-check.sh

```shell
#!/bin/bash
# ACC: Check for patterns that should be resolved (30+ days without occurrence)
# Run as part of daily analysis

set -e

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
STATE_FILE="$WORKSPACE/memory/acc-state.json"

python3 << 'PYTHON'
import json
from datetime import datetime, timezone, timedelta
from pathlib import Path
import os

workspace = os.environ.get('WORKSPACE', os.path.expanduser('~/.openclaw/workspace'))
state_file = Path(workspace) / 'memory' / 'acc-state.json'

with open(state_file) as f:
    state = json.load(f)

now = datetime.now(timezone.utc)
active = state.get('activePatterns', {})
resolved = state.setdefault('resolved', {})
config = state.get('config', {})
stats = state.setdefault('stats', {})

threshold_days = config.get('resolutionThresholdDays', 30)
to_resolve = []

for name, data in list(active.items()):
    last_seen_str = data.get('lastSeen', '')
    if not last_seen_str:
        continue
    
    try:
        last_seen = datetime.fromisoformat(last_seen_str.replace('Z', '+00:00'))
        days_since = (now - last_seen).days
        
        if days_since >= threshold_days:
            to_resolve.append((name, data, days_since))
    except:
        continue

if not to_resolve:
    print("✅ No patterns ready for resolution")
else:
    for name, data, days_since in to_resolve:
        print(f"🎓 Resolving '{name}' — {days_since} days without error")

        # Analyze what likely led to resolution
        mitigation = data.get('mitigation', '')
        context = data.get('context', '')
        count = data.get('count', 0)
        severity = data.get('severity', 'normal')
        first_seen = data.get('firstSeen', '')
        last_seen = data.get('lastSeen', '')
        was_regression = data.get('regression', False)

        # Derive resolution analysis
        # How long was the pattern active before it stopped?
        active_duration_days = 0
        if first_seen and last_seen:
            try:
                fs = datetime.fromisoformat(first_seen.replace('Z', '+00:00'))
                ls = datetime.fromisoformat(last_seen.replace('Z', '+00:00'))
                active_duration_days = (ls - fs).days
            except:
                pass

        # Classify resolution type based on available data
        if count == 1 and active_duration_days == 0:
            resolution_type = 'one-off'
            resolution_insight = 'Single occurrence that never repeated. Likely situational rather than systematic.'
        elif was_regression:
            resolution_type = 'regression-fixed'
            resolution_insight = f'Pattern regressed but was corrected again. Mitigation needed reinforcement.'
        elif severity == 'critical':
            resolution_type = 'critical-resolved'
            resolution_insight = f'Repeated {count}x over {active_duration_days} day(s) before being resolved. The mitigation strategy worked after sustained effort.'
        elif count >= 2:
            resolution_type = 'pattern-broken'
            resolution_insight = f'Occurred {count}x over {active_duration_days} day(s). Behavioral change took hold.'
        else:
            resolution_type = 'natural'
            resolution_insight = 'Pattern resolved through normal behavioral adjustment.'

        # Build lesson learned object
        lesson = {
            'mitigation': mitigation or 'learned to avoid this',
            'resolutionType': resolution_type,
            'insight': resolution_insight,
            'activeDurationDays': active_duration_days,
            'peakSeverity': severity,
            'totalOccurrences': count,
        }

        if was_regression:
            lesson['previouslyResolvedOn'] = data.get('previouslyResolvedOn', '')
            lesson['note'] = 'This pattern regressed before being resolved again. Extra vigilance recommended.'

        # Move to resolved with enriched data
        resolved[name] = {
            'count': count,
            'severity': severity,
            'firstSeen': first_seen,
            'lastSeen': last_seen,
            'resolvedOn': now.isoformat(),
            'daysClear': days_since,
            'context': context,
            'lesson': lesson,
        }

        print(f"   Type: {resolution_type}")
        print(f"   Lesson: {resolution_insight}")
        if mitigation:
            print(f"   Mitigation: {mitigation}")

        # Remove from active
        del active[name]
        stats['totalResolved'] = stats.get('totalResolved', 0) + 1

    state['lastUpdated'] = now.isoformat()

    with open(state_file, 'w') as f:
        json.dump(state, f, indent=2)

    print(f"\n✅ Resolved {len(to_resolve)} pattern(s)")
PYTHON

# Sync state
"$WORKSPACE/skills/anterior-cingulate-memory/scripts/sync-state.sh"
```

### scripts/sync-state-to-md.sh

```shell
#!/bin/bash
# Syncs acc-state.json → ACC_STATE.md for prompt injection

STATE_JSON="$HOME/.openclaw/workspace/memory/acc-state.json"
STATE_MD="$HOME/.openclaw/workspace/memory/ACC_STATE.md"

if [ ! -f "$STATE_JSON" ]; then
    echo "No acc-state.json found"
    exit 0
fi

# Extract data from JSON
LAST_UPDATED=$(jq -r '.lastUpdated // "unknown"' "$STATE_JSON")
TOTAL_ERRORS=$(jq -r '.stats.totalErrorsLogged // 0' "$STATE_JSON")
TOTAL_RESOLVED=$(jq -r '.stats.totalResolved // 0' "$STATE_JSON")

# Build the markdown
cat > "$STATE_MD" << 'HEADER'
# ACC_STATE.md — Error Patterns & Lessons

*Auto-generated from acc-state.json*

## Active Error Patterns

HEADER

# Add active patterns
jq -r '.activePatterns | to_entries[] | "### " + (if .value.severity == "critical" then "🔴 CRITICAL" elif .value.severity == "warning" then "⚠️ WARNING" else "📝" end) + ": " + .key + " (" + (.value.count|tostring) + " occurrences)\n**Last seen:** " + .value.lastSeen + "\n**Context:** " + (.value.context | split("\n")[0] | .[0:100]) + "...\n"' "$STATE_JSON" >> "$STATE_MD"

cat >> "$STATE_MD" << FOOTER

---

## How This Works

The ACC watches for correction signals ("no that's wrong", "???", etc.) and tracks patterns.

**Before responding:** Am I about to repeat a known error pattern?

---

## Stats
- Total errors logged: $TOTAL_ERRORS
- Patterns resolved: $TOTAL_RESOLVED
- Last updated: $LAST_UPDATED
FOOTER

echo "✅ Synced ACC_STATE.md"
```

### scripts/sync-state.sh

```shell
#!/bin/bash
# ACC: Generate ACC_STATE.md from acc-state.json
# Creates human-readable state for context injection

set -e

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
STATE_FILE="$WORKSPACE/memory/acc-state.json"
STATE_MD="$WORKSPACE/ACC_STATE.md"

if [ ! -f "$STATE_FILE" ]; then
    echo "No acc-state.json found"
    exit 1
fi

# Generate markdown using Python for JSON parsing
python3 << 'PYTHON'
import json
from datetime import datetime, timezone
from pathlib import Path
import os

workspace = os.environ.get('WORKSPACE', os.path.expanduser('~/.openclaw/workspace'))
state_file = Path(workspace) / 'memory' / 'acc-state.json'
state_md = Path(workspace) / 'ACC_STATE.md'

with open(state_file) as f:
    state = json.load(f)

now = datetime.now(timezone.utc)
lines = []
lines.append(f"# ACC State — {now.strftime('%b %d, %Y %H:%M')} UTC")
lines.append("")

active = state.get('activePatterns', {})
resolved = state.get('resolved', {})
config = state.get('config', {})

# Sort active by severity and count
critical = {k: v for k, v in active.items() if v.get('severity') == 'critical'}
warning = {k: v for k, v in active.items() if v.get('severity') == 'warning'}
normal = {k: v for k, v in active.items() if v.get('severity') not in ('critical', 'warning')}

if critical:
    lines.append("## 🔴 REPEATED ERRORS — Act on these!")
    lines.append("")
    lines.append("| Pattern | Count | Last | Mitigation |")
    lines.append("|---------|-------|------|------------|")
    for name, data in sorted(critical.items(), key=lambda x: -x[1].get('count', 0)):
        count = data.get('count', 0)
        last = data.get('lastSeen', 'unknown')[:10]
        mitigation = data.get('mitigation', 'be careful')
        regression = " ⚠️ REGRESSION" if data.get('regression') else ""
        lines.append(f"| {name}{regression} | {count}x | {last} | {mitigation} |")
    lines.append("")

if warning:
    lines.append("## ⚠️ Emerging Patterns (2x)")
    lines.append("")
    lines.append("| Pattern | Count | Last | Watch for |")
    lines.append("|---------|-------|------|-----------|")
    for name, data in sorted(warning.items(), key=lambda x: -x[1].get('count', 0)):
        count = data.get('count', 0)
        last = data.get('lastSeen', 'unknown')[:10]
        context = data.get('context', 'unknown situation')
        lines.append(f"| {name} | {count}x | {last} | {context} |")
    lines.append("")

if normal:
    lines.append("## 📝 Recent Errors (1x)")
    lines.append("")
    for name, data in normal.items():
        last = data.get('lastSeen', 'unknown')[:10]
        context = data.get('context', '')
        lines.append(f"- **{name}** ({last}): {context}")
    lines.append("")

if resolved:
    lines.append("## ✅ Resolved — Lessons Learned")
    lines.append("")
    for name, data in resolved.items():
        was_count = data.get('count', 0)
        days_clear = data.get('daysClear', 0)
        context = data.get('context', '')
        lesson = data.get('lesson', {})
        # Support both old format (lessonLearned string) and new format (lesson object)
        if isinstance(lesson, dict) and lesson:
            mitigation = lesson.get('mitigation', 'learned to avoid')
            resolution_type = lesson.get('resolutionType', 'unknown')
            insight = lesson.get('insight', '')
            peak = lesson.get('peakSeverity', 'normal')
            lines.append(f"### {name}")
            lines.append(f"- **Was:** {was_count}x (peak: {peak}) | **Clear:** {days_clear}d | **Type:** {resolution_type}")
            if context:
                lines.append(f"- **Context:** {context}")
            lines.append(f"- **What worked:** {mitigation}")
            if insight:
                lines.append(f"- **Insight:** {insight}")
            if lesson.get('note'):
                lines.append(f"- **Note:** {lesson['note']}")
            lines.append("")
        else:
            # Legacy format fallback
            lesson_text = data.get('lessonLearned', str(lesson) if lesson else 'learned to avoid')
            lines.append(f"- **{name}** ({was_count}x, {days_clear}d clear): {lesson_text}")
            lines.append("")

if not active and not resolved:
    lines.append("## ✨ Clean Slate")
    lines.append("")
    lines.append("No error patterns detected yet. This will populate as the daily analysis runs.")
    lines.append("")

# Stats
stats = state.get('stats', {})
lines.append("---")
lines.append(f"*Total errors logged: {stats.get('totalErrorsLogged', 0)} | Resolved: {stats.get('totalResolved', 0)} | Regressions: {stats.get('totalRegressions', 0)}*")

with open(state_md, 'w') as f:
    f.write('\n'.join(lines))

print(f"✅ ACC_STATE.md updated")
PYTHON
```

### scripts/update-watermark.sh

```shell
#!/bin/bash
# Update ACC watermark after processing
#
# Usage:
#   update-watermark.sh --timestamp "2026-02-11T10:00:00Z"
#   update-watermark.sh --from-pending    # Use latest timestamp from pending-errors.json

set -e

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
WATERMARK_FILE="$WORKSPACE/memory/acc-watcher-watermark.json"
PENDING_FILE="$WORKSPACE/memory/pending-errors.json"

TIMESTAMP=""

while [[ $# -gt 0 ]]; do
    case $1 in
        --timestamp) TIMESTAMP="$2"; shift 2 ;;
        --from-pending)
            if [ -f "$PENDING_FILE" ]; then
                TIMESTAMP=$(python3 -c "
import json
data = json.load(open('$PENDING_FILE'))
if data:
    print(data[-1]['timestamp'])
" 2>/dev/null || echo "")
            fi
            shift
            ;;
        *) shift ;;
    esac
done

if [ -z "$TIMESTAMP" ]; then
    # Use current time as fallback
    TIMESTAMP=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
fi

# Update watermark
python3 << PYTHON
import json
from datetime import datetime

watermark = {
    "session": None,
    "line": 0,
    "timestamp": "$TIMESTAMP"
}

with open("$WATERMARK_FILE", "w") as f:
    json.dump(watermark, f, indent=2)

print(f"✓ Watermark updated: $TIMESTAMP")
PYTHON
```

