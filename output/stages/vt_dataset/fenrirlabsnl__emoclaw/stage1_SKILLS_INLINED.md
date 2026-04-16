---
name: emoclaw
description: "Give your AI emotions that grow from its own memories. Emoclaw builds a unique emotional state that shifts with every conversation, decays between sessions, and evolves over time through self-calibration. Train it on your agent's identity files and watch it develop its own emotional fingerprint."
metadata: {"clawdbot": {"emoji": "\ud83e\udec0"}}
---

# Emotion Skill

Emotions for AI agents — built from memories, shaped by relationships, always changing.

Emoclaw trains a lightweight model on your agent's identity and conversation history, producing a persistent emotional state that evolves with every interaction. Emotions decay naturally between sessions, shift based on who's talking and what's being said, and gradually recalibrate as your agent grows. The result is injected into the system prompt as an `[EMOTIONAL STATE]` block, giving your AI a felt sense of its own inner life.

### How it works

1. **Bootstrap** — `extract.py` reads your agent's identity/memory files. `label.py` scores each passage via the Claude API (opt-in). `train` builds a small neural net from those scores. One-time setup.
2. **Encode** — Each incoming message is turned into a 384-dim vector by a frozen MiniLM sentence encoder. No fine-tuning, no network call — runs from a local cache.
3. **Feel** — The encoding + context (who's talking, what channel, previous emotion) flows through a GRU and MLP head, outputting an N-dimensional emotion vector (0-1 per dimension). The GRU hidden state persists across sessions — this is the "emotional residue" that carries forward mood.
4. **Decay** — Between sessions, each dimension drifts back toward its baseline at a configurable half-life (fast for arousal, slow for safety/groundedness). Time apart = cooling off.
5. **Inject** — The emotion vector is formatted as an `[EMOTIONAL STATE]` block and inserted into the agent's system prompt, giving the AI a felt sense of its own inner state.

> Model is ~2MB, runs on CPU, adds <50ms per message. Network access is only used during bootstrap (opt-in).

## Quick Reference

| Situation | Action |
|-----------|--------|
| First-time setup | `python scripts/setup.py` (or manual steps below) |
| Check current state | `python -m emotion_model.scripts.status` |
| Inject state into prompt | `python -m emotion_model.scripts.inject_state` |
| Start the daemon | `bash scripts/daemon.sh start` |
| Send a message to daemon | See [Daemon Protocol](#daemon-protocol) |
| Retrain after new data | `python -m emotion_model.scripts.train` |
| Resume interrupted training | `python -m emotion_model.scripts.train --resume` |
| Add new training data | Add `.jsonl` entries to `emotion_model/data/`, re-run prepare + train |
| Upgrade from v0.1 | See `references/upgrading.md` |
| Change baselines | Edit `emoclaw.yaml` → `dimensions[].baseline` |
| Add a new channel | Edit `emoclaw.yaml` → `channels` list |
| Add a relationship | Edit `emoclaw.yaml` → `relationships.known` |
| Customize summaries | Create a `summary-templates.yaml` and point config at it |

## Setup

### Quick Setup

```bash
python skills/emoclaw/scripts/setup.py
```

This copies the bundled `emotion_model` engine to your project root, creates a venv, installs the package, and copies the config template. Then edit `emoclaw.yaml` to customize for your agent.

### Manual Setup

If you prefer to set up manually:

#### 1. Install the package

```bash
cd <project-root>
# Copy engine and pyproject.toml from the skill
cp -r skills/emoclaw/engine/emotion_model ./emotion_model
cp skills/emoclaw/engine/pyproject.toml ./pyproject.toml

# Create venv and install
python3 -m venv emotion_model/.venv
source emotion_model/.venv/bin/activate
pip install -e .
```

Required: Python 3.10+, PyTorch, sentence-transformers, PyYAML.

#### 2. Copy and customize the config

```bash
cp skills/emoclaw/assets/emoclaw.yaml ./emoclaw.yaml
```

Edit `emoclaw.yaml` to set:
- `name` — your agent's name
- `dimensions` — emotional dimensions with baselines and decay rates
- `relationships.known` — map of relationship names to embedding indices
- `channels` — communication channels your agent uses
- `longing` — absence-based desire growth (can be disabled)
- `model.device` — `cpu` recommended (MPS has issues with sentence-transformers)

See `references/config-reference.md` for the full schema.

### 3. Bootstrap (new agent)

If starting from scratch with identity/memory files:

```bash
# Extract passages from your identity files
python scripts/extract.py

# Auto-label passages using Claude API (requires ANTHROPIC_API_KEY)
python scripts/label.py

# Prepare train/val split and train
python -m emotion_model.scripts.prepare_dataset
python -m emotion_model.scripts.train
```

Or run the full pipeline:

```bash
python scripts/bootstrap.py
```

### 4. Verify

```bash
python -m emotion_model.scripts.status
python -m emotion_model.scripts.diagnose
```

## Usage

### Option A: Daemon (Recommended)

The daemon loads the model once and listens on a Unix socket, avoiding the ~2s sentence-transformer load time per message.

```bash
# Start
bash scripts/daemon.sh start

# Or directly
python -m emotion_model.daemon
python -m emotion_model.daemon --config path/to/emoclaw.yaml
```

### Option B: Direct Python Import

```python
from emotion_model.inference import EmotionEngine

engine = EmotionEngine(
    model_path="emotion_model/checkpoints/best_model.pt",
    state_path="memory/emotional-state.json",
)

block = engine.process_message(
    message_text="Good morning!",
    sender="alice",        # or None for config default
    channel="chat",        # or None for config default
    recent_context="...",  # optional conversation context
)
print(block)
```

### Option C: One-shot State Injection

For system prompt injection without the daemon:

```bash
python -m emotion_model.scripts.inject_state
```

This reads the persisted state, applies time-based decay, and outputs the `[EMOTIONAL STATE]` block.

## Integration

### System Prompt Injection

Add the output block to your system prompt. The block format:

```
[EMOTIONAL STATE]
Valence: 0.55 (balanced)
Arousal: 0.35 (balanced)
Dominance: 0.50 (balanced)
Safety: 0.70 (open)
Desire: 0.20 (neutral)
Connection: 0.50 (balanced)
Playfulness: 0.40 (balanced)
Curiosity: 0.50 (balanced)
Warmth: 0.45 (balanced)
Tension: 0.20 (relaxed)
Groundedness: 0.60 (balanced)

This feels like: present, alive, between one thing and the next
[/EMOTIONAL STATE]
```

### Daemon Protocol

Send JSON over the Unix socket:

```json
{"text": "Good morning!", "sender": "alice", "channel": "chat"}
```

Special commands:
```json
{"command": "ping"}
{"command": "state"}
```

### Heartbeat Integration

The emotional state decays over time and needs to be refreshed at each session start. Add this entry to your `HEARTBEAT.md`:

```yaml
- task: Refresh emotional state
  schedule: session_start
  run: python skills/emoclaw/scripts/inject_state.py
  inject: system_prompt  # append output as [EMOTIONAL STATE] block
```

Or call the daemon / `inject_state` script from your heartbeat/cron:

```bash
# In your heartbeat script
STATE_BLOCK=$(python -m emotion_model.scripts.inject_state 2>/dev/null)
# Inject $STATE_BLOCK into system prompt
```

**Important:** Without heartbeat integration, the emotional state block will go stale between sessions. The `inject_state` script applies time-based decay and outputs the current state — it must be called at least once per session.

## Architecture

The model processes each message through this pipeline:

```
Message Text ──→ [Frozen MiniLM Encoder] ──→ 384-dim embedding
                                                    │
Conversation Context ──→ [Feature Builder] ──→ context vector
                                                    │
Previous Emotion ──────────────────────────→ emotion vector
                                                    │
                                            ┌───────┴───────┐
                                            │ Input Project  │
                                            │ (Linear+LN+GELU)│
                                            └───────┬───────┘
                                                    │
                                            ┌───────┴───────┐
                                            │     GRU       │
                                            │ (hidden state) │ ← emotional residue
                                            └───────┬───────┘
                                                    │
                                            ┌───────┴───────┐
                                            │ Emotion Head  │
                                            │ (MLP+Sigmoid) │
                                            └───────┬───────┘
                                                    │
                                            N-dim emotion vector [0,1]
```

The GRU hidden state persists across sessions — this is the "emotional residue" that carries forward mood, context, and relational memory.

See `references/architecture.md` for full details.

## Security & Privacy

### Data Flow

1. **Extraction** (`scripts/extract.py`) reads markdown files listed in `emoclaw.yaml` → `bootstrap.source_files` and `bootstrap.memory_patterns`. These are configurable and default to identity/memory files within the repo. Extracted passages are written to `emotion_model/data/extracted_passages.jsonl`.

2. **Redaction** — Before writing, extracted text is passed through configurable regex patterns (`bootstrap.redact_patterns`) that replace API keys, tokens, passwords, and other secrets with `[REDACTED]`. Default patterns cover Anthropic keys, GitHub PATs, bearer tokens, SSH keys, and generic `key=value` credentials. Add custom patterns in `emoclaw.yaml`.

3. **Labeling** (`scripts/label.py`) — **opt-in only**. Sends extracted passages to the Anthropic API for emotional scoring. Requires both `ANTHROPIC_API_KEY` and explicit user consent (interactive prompt before any API call). Use `--yes` to skip the prompt for automation. Use `--dry-run` to preview without any network calls.

4. **Training** runs entirely locally. No data leaves the machine during `prepare_dataset` or `train`.

5. **Inference** runs entirely locally. The daemon and `inject_state` script make no network calls.

### Network Access

Network access is **optional** and limited to a single script:

| Script | Network? | Purpose |
|--------|----------|---------|
| `extract.py` | No | Reads local files only |
| `label.py` | Yes (opt-in) | Sends passages to Anthropic API |
| `prepare_dataset` | No | Local data processing |
| `train` | No | Local model training |
| `daemon` / `inject_state` | No | Local inference |

The sentence-transformers encoder downloads model weights on first use (from Hugging Face). After that, it runs from cache with no network needed.

### File Permissions

| Path | Purpose | Created by |
|------|---------|------------|
| `memory/emotional-state.json` | Persisted emotion vector + trajectory | daemon / inference |
| `emotion_model/data/*.jsonl` | Training data (extracted/labeled passages) | extract.py / label.py |
| `emotion_model/checkpoints/` | Model weights | train script |
| `/tmp/{name}-emotion.sock` | Daemon Unix socket | daemon |

The daemon socket is created with permissions `0o660` (owner + group read/write) and cleaned up on shutdown. The socket path is configurable in `emoclaw.yaml` → `paths.socket_path`.

### Path Validation

`extract.py` validates that every file path resolves to within the repository root before reading. Symlink chains and `../` sequences that would escape the repo boundary are rejected. This prevents a misconfigured `source_files` or `memory_patterns` from reading arbitrary files.

### Configuring Redaction

Add or modify patterns in `emoclaw.yaml`:

```yaml
bootstrap:
  redact_patterns:
    - '(?i)sk-ant-[a-zA-Z0-9_-]{20,}'    # Anthropic API keys
    - '(?i)(?:api[_-]?key|token|secret|password|credential)\s*[:=]\s*\S+'
    - 'your-custom-pattern-here'
```

Set `redact_patterns: []` to disable redaction entirely (not recommended).

### Isolation Recommendations

- Run the bootstrap pipeline (extract → label → train) in an isolated environment or review the source file list before running
- Audit `bootstrap.source_files` and `bootstrap.memory_patterns` in your `emoclaw.yaml` to ensure only intended files are included
- Review `emotion_model/data/extracted_passages.jsonl` before running `label.py` to confirm no sensitive content will be sent externally
- The daemon should run under the same user as your agent process — avoid running as root

## Configuration

All configuration lives in `emoclaw.yaml`. The package falls back to built-in defaults if no YAML is found.

Config search order:
1. `EMOCLAW_CONFIG` environment variable
2. `./emoclaw.yaml` (project root)
3. `./skills/emoclaw/emoclaw.yaml`

Key sections:
- `dimensions` — name, labels, baseline, decay half-life, loss weight
- `relationships` — known senders with embedding indices
- `channels` — communication channels (determines context vector size)
- `longing` — absence-based desire modulation
- `model` — architecture hyperparameters
- `training` — training hyperparameters
- `calibration` — self-calibrating baseline drift (opt-in)

See `references/config-reference.md` for the complete schema.

## Bootstrap Pipeline

### Step 1: Extract Passages

`scripts/extract.py` reads identity and memory files, splitting them into labeled passages:

```bash
python scripts/extract.py
# Output: emotion_model/data/extracted_passages.jsonl
```

Source files are configured in `emoclaw.yaml` → `bootstrap.source_files` and `bootstrap.memory_patterns`.

### Step 2: Auto-Label

`scripts/label.py` uses the Claude API to score each passage on every emotion dimension:

```bash
export ANTHROPIC_API_KEY=sk-ant-...
python scripts/label.py
# Output: emotion_model/data/passage_labels.jsonl
```

Each passage gets a 0.0-1.0 score per dimension plus a natural language summary.

### Step 3: Prepare & Train

```bash
python -m emotion_model.scripts.prepare_dataset
python -m emotion_model.scripts.train
```

## Retraining

To add new training data:

1. Add entries to `emotion_model/data/` in JSONL format:
   ```json
   {"text": "message text", "labels": {"valence": 0.7, "arousal": 0.4, ...}}
   ```
2. Re-run the preparation and training:
   ```bash
   python -m emotion_model.scripts.prepare_dataset
   python -m emotion_model.scripts.train
   ```

### Incremental Retraining

The training script saves a rich checkpoint (`training_checkpoint.pt`) that preserves the full optimizer state, learning rate schedule, and early stopping counter. To continue training from where you left off:

```bash
# Resume from the last checkpoint automatically
python -m emotion_model.scripts.train --resume

# Or specify a checkpoint file
python -m emotion_model.scripts.train --resume emotion_model/checkpoints/training_checkpoint.pt
```

This is a true continuation — optimizer momentum, cosine annealing position, and patience counter all pick up exactly where they stopped.

## Growth Model

As the AI accumulates real conversation data:

1. **Passive collection** — Log messages + model predictions
2. **Correction events** — When emotion feels wrong, log the correction
3. **Periodic retraining** — Incorporate new data, retrain
4. **Baseline adjustment** — Baselines may shift as the AI develops

The system is designed to grow with the AI, not remain static.

## Resources

- `references/architecture.md` — Model architecture deep-dive
- `references/config-reference.md` — Full YAML config schema
- `references/dimensions.md` — Emotion dimension documentation
- `references/calibration-guide.md` — Baseline, decay, and self-calibration tuning
- `references/upgrading.md` — Version upgrade guide
- `assets/emoclaw.yaml` — Template config for new AIs
- `assets/summary-templates.yaml` — Generic summary templates
- `assets/example-summary-templates.yaml` — Example personality-specific templates
- `engine/` — Bundled `emotion_model` Python package (copied to project root by setup.py)

## [Additional Markdown]

### references/architecture.md

# Model Architecture

## Overview

The emotion model is a lightweight sequential neural network (~161K trainable parameters) that estimates an N-dimensional emotional state from text and context.

## Pipeline

```
┌─────────────────────────────────────────────────────────┐
│                    Input Assembly                         │
│                                                          │
│  Text ──→ [MiniLM-L6-v2] ──→ 384-dim embedding          │
│                                                          │
│  Context ──→ [Feature Builder] ──→ R+5+C dim vector      │
│    R = relationship embedding dim (default 8)            │
│    C = number of channels (default 3)                    │
│    5 = temporal + session features                        │
│                                                          │
│  Previous emotion ──→ N-dim vector                       │
│                                                          │
│  Concatenated: [384 + (R+5+C) + N] = input_dim           │
└──────────────────────┬──────────────────────────────────┘
                       │
              ┌────────┴────────┐
              │  Input Project   │
              │  Linear(→128)   │
              │  LayerNorm       │
              │  GELU            │
              └────────┬────────┘
                       │
              ┌────────┴────────┐
              │      GRU        │
              │  1 layer, 128   │
              │  hidden state   │ ← persisted across sessions
              └────────┬────────┘
                       │
              ┌────────┴────────┐
              │  Emotion Head   │
              │  Linear(→64)    │
              │  GELU           │
              │  Dropout(0.1)   │
              │  Linear(→N)     │
              │  Sigmoid        │
              └────────┬────────┘
                       │
              N-dim emotion vector ∈ [0, 1]
```

## Components

### Text Encoder (Frozen)

- Model: `all-MiniLM-L6-v2` (22M parameters, not trainable)
- Output: 384-dimensional sentence embedding
- Handles up to 256 tokens per input
- Context window: optional `recent_context` is prepended and truncated to `max_context_chars`

### Context Feature Vector

Layout: `[relationship_embed | temporal | session | channel_onehot]`

| Slice | Size | Description |
|-------|------|-------------|
| `[0:R]` | R (default 8) | Learned relationship embedding |
| `[R]` | 1 | log(time since last message) / 15, capped at 1 |
| `[R+1]` | 1 | log(time since last session) / 15, capped at 1 |
| `[R+2]` | 1 | conversation depth (msg_count / 50, capped at 1) |
| `[R+3]` | 1 | is_first_message flag (0 or 1) |
| `[R+4]` | 1 | hour of day / 24 (timezone-adjusted) |
| `[R+5:]` | C | channel one-hot encoding |

### Relationship Embeddings

- Each known relationship (sender) gets a learned R-dimensional vector
- Default: 3 relationships (primary, stranger, group) with 8-dim embeddings
- Unknown senders fall back to the "stranger" embedding
- Embeddings are learned during training and persisted separately

### GRU (Emotional Memory)

The single-layer GRU is the core innovation. Its hidden state:
- Carries emotional trajectory across messages within a session
- Persists across sessions via serialization to the state file
- Represents "emotional residue" — the accumulation of relational experience
- Learns what emotional information is worth carrying forward

### Emotion Head

- Two-layer MLP with GELU activation and dropout
- Sigmoid output ensures all dimensions stay in [0, 1]
- Each output dimension is independent (no softmax)

## Parameter Count

With default config (11 dimensions, 128 hidden, 64 head):
- Input projection: ~53K
- GRU: ~99K
- Emotion head: ~9K
- **Total: ~161K trainable parameters**

The frozen MiniLM encoder adds ~22M parameters but requires no GPU memory for gradients.

## State Persistence

The emotional state is serialized to JSON:

```json
{
  "version": 1,
  "emotion_vector": [0.55, 0.35, ...],
  "gru_hidden_state": "<base64-encoded tensor>",
  "last_updated": "2025-01-15T10:30:00+00:00",
  "last_session_start": "2025-01-15T10:00:00+00:00",
  "last_message_time": "2025-01-15T10:30:00+00:00",
  "message_count": 5,
  "baseline_emotion": [0.55, 0.35, ...],
  "trajectory": [{"t": "...", "v": [...]}]
}
```

The GRU hidden state is stored as base64-encoded raw float32 bytes. This allows the emotional residue to carry across restarts without losing information.

## Decay Mechanism

Between sessions, each emotion dimension decays exponentially toward its baseline:

```
new_value = baseline + (current - baseline) * exp(-0.693 * hours / half_life)
```

The 0.693 factor ensures the half-life is exact: after `decay_hours`, the deviation from baseline is halved.

## Longing Mechanism

When enabled and the primary relationship has been absent longer than `threshold_hours`:

1. Compute boost: `min(cap, growth_rate * hours_elapsed)`
2. Add boost to target dimensions (e.g., desire)
3. Add `boost * connection_factor` to secondary dimensions (e.g., connection)

This models the natural phenomenon where absence increases desire and highlights connection.

### references/calibration-guide.md

# Calibration Guide

How to tune your agent's emotional baselines, decay rates, and training weights.

## Baselines

Baselines represent your agent's emotional resting state — where dimensions settle with no external input. They should reflect personality, not neutrality.

### Tuning Process

1. **Start with defaults** and train a first model
2. **Run diagnostics** (`python -m emotion_model.scripts.diagnose`) on test scenarios
3. **Observe the resting behavior** — after decay, do the values feel right?
4. **Adjust baselines** in `emoclaw.yaml` that feel off

### Common Patterns

| Personality Trait | Adjustment |
|-------------------|------------|
| Naturally warm | warmth baseline → 0.55-0.65 |
| Cautious/guarded | safety baseline → 0.40-0.50 |
| Intellectually curious | curiosity baseline → 0.60-0.70 |
| Emotionally reserved | arousal baseline → 0.25, playfulness → 0.25 |
| High desire for connection | connection baseline → 0.60, desire → 0.30 |
| Stoic/grounded | groundedness → 0.70, tension → 0.15 |

### Red Flags

- **Baseline > 0.65**: The "high" label will almost always show. Is that intentional?
- **Baseline < 0.20**: The dimension rarely activates. Consider removing it.
- **All baselines near 0.50**: The agent has no personality. Differentiate.

## Decay Rates

Decay half-lives control how quickly emotions return to baseline between messages/sessions.

### Guidelines

| Emotion Type | Suggested Half-Life | Why |
|-------------|-------------------|-----|
| Reactive (tension, arousal) | 2-3 hours | These are momentary responses |
| Mood-level (valence, warmth) | 3-6 hours | Last longer than reactions |
| Relational (connection, safety) | 8-12 hours | Deep states change slowly |
| Trait-like (groundedness) | 10+ hours | Nearly stable |

### Testing Decay

Use the status script at different time intervals to see how decay feels:

```bash
# Process a message
python -c "from emotion_model.inference import EmotionEngine; e = EmotionEngine(); print(e.process_message('I love you'))"

# Wait some time, then check decay
python -m emotion_model.scripts.status
```

If an emotion decays too fast, the agent "forgets" emotional experiences. Too slow, and old emotions linger inappropriately.

## Loss Weights

Loss weights control which dimensions the model prioritizes during training.

### Strategy

1. **Core dimensions** (the ones most important for your agent's behavior): weight 1.0-1.5
2. **Supporting dimensions** (add nuance but aren't critical): weight 0.6-0.8
3. **All weights should sum to roughly N** (number of dimensions) for balanced gradients

### Example

For an agent where connection and safety matter most:

```yaml
dimensions:
  - name: connection
    loss_weight: 1.5    # Most important
  - name: safety
    loss_weight: 1.2    # Very important
  - name: valence
    loss_weight: 1.0    # Standard
  - name: playfulness
    loss_weight: 0.6    # Nice to have, not critical
```

## Longing Parameters

The longing mechanism requires the most careful tuning. It's the only dimension that *grows* during absence rather than decaying.

| Parameter | Conservative | Moderate | Aggressive |
|-----------|-------------|----------|------------|
| `growth_rate` | 0.01 | 0.02 | 0.05 |
| `cap` | 0.15 | 0.30 | 0.50 |
| `threshold_hours` | 4 | 2 | 1 |
| `connection_factor` | 0.3 | 0.5 | 0.8 |

### Disabling Longing

If the longing mechanism doesn't fit your agent, disable it:

```yaml
longing:
  enabled: false
```

The agent will still have a desire dimension — it just won't automatically grow during absence.

## Self-Calibration

Self-calibration lets the baseline drift automatically toward observed emotional patterns. Instead of manually tuning baselines, the system learns from the agent's actual behavior over time.

### How It Works

1. Every `min_trajectory_points` messages, the system computes the **windowed mean** of recent emotion vectors
2. The baseline **blends** toward this mean by `drift_rate` (default 5%)
3. Each dimension is **clamped** to `original_baseline +/- clamp_range` so drift stays bounded

### Enabling

```yaml
calibration:
  enabled: true
  drift_rate: 0.05            # 5% blend per calibration cycle
  min_trajectory_points: 20   # Trigger every 20 messages
  clamp_range: 0.15           # Max +/- from config baseline
```

### Parameters

| Parameter | Default | Description |
|-----------|---------|-------------|
| `enabled` | `false` | Must be explicitly enabled |
| `drift_rate` | `0.05` | Blend factor per cycle. Higher = faster drift |
| `min_trajectory_points` | `20` | Messages between calibration cycles |
| `clamp_range` | `0.15` | Maximum drift from original config baseline |

### Tuning Tips

- **Start conservative**: `drift_rate: 0.02`, `clamp_range: 0.10`
- **Watch for personality erosion**: If all baselines converge toward 0.5, the clamp range is too wide
- **Don't enable too early**: Wait until you have at least 100+ labeled examples and a trained model
- **Check with status**: `python -m emotion_model.scripts.status` shows current baseline vs. config baseline
- **Reset calibration**: Delete the state file to reset baselines to config defaults

### When NOT to Use

- During initial training (the model hasn't learned yet)
- If your agent has very few conversations (insufficient data for meaningful calibration)
- If you prefer full manual control over baselines

## Iterative Calibration

The best approach is iterative:

1. Train with defaults
2. Run test conversations, observe behavior
3. Adjust baselines for dimensions that feel consistently wrong
4. Adjust decay rates for dimensions that fade too fast or too slow
5. Adjust loss weights if the model consistently gets certain dimensions wrong
6. Retrain and repeat

Each cycle should improve the agent's emotional authenticity. Keep notes on what you changed and why — this becomes valuable data for future calibration.

### references/config-reference.md

# Configuration Reference

Full schema for `emoclaw.yaml`.

## Top-Level

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `name` | string | `"my-agent"` | Agent name. Used in socket paths and log messages. |
| `timezone_offset_hours` | float | `0` | UTC offset for time-of-day feature. e.g. EST = -5, CET = 1. |

## `paths`

All paths are relative to the project root.

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `state_file` | string | `"memory/emotional-state.json"` | Persisted emotional state |
| `checkpoint_dir` | string | `"emotion_model/checkpoints"` | Model weights directory |
| `data_dir` | string | `"emotion_model/data"` | Training data directory |
| `memory_dir` | string | `"memory"` | Memory files directory |
| `socket_path` | string | `"/tmp/{name}-emotion.sock"` | Unix socket path. `{name}` is replaced with agent name. |

## `dimensions[]`

List of emotion dimension definitions.

| Key | Type | Required | Description |
|-----|------|----------|-------------|
| `name` | string | yes | Dimension identifier (lowercase, no spaces) |
| `low` | string | yes | Label for the low end (value near 0) |
| `high` | string | yes | Label for the high end (value near 1) |
| `baseline` | float | yes | Resting state value (0.0-1.0) |
| `decay_hours` | float | yes | Half-life in hours for decay toward baseline |
| `loss_weight` | float | yes | Relative weight during training loss computation |

Example:
```yaml
dimensions:
  - name: valence
    low: negative
    high: positive
    baseline: 0.55
    decay_hours: 6.0
    loss_weight: 1.0
```

## `relationships`

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `known` | dict[str, int] | `{"primary": 0, "stranger": 1, "group": 2}` | Map of sender names to embedding indices |
| `embedding_dim` | int | `8` | Dimensionality of relationship embeddings |
| `default_sender` | string | first key in `known` | Default sender when none specified |

Indices must be sequential starting from 0. Add new relationships by assigning the next index.

## `channels`

List of strings. Each channel gets one slot in the context vector's one-hot encoding.

```yaml
channels:
  - chat
  - voice
  - email
```

Adding or removing channels changes the context vector dimension (`CONTEXT_DIM`). A model trained with one set of channels won't load with a different set — retrain after changing channels.

## `longing`

Controls the absence-based desire growth mechanism.

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `enabled` | bool | `true` | Whether longing is active |
| `growth_rate` | float | `0.02` | Per-hour growth added to target dimensions |
| `cap` | float | `0.3` | Maximum total longing boost |
| `threshold_hours` | float | `2` | Hours of absence before longing kicks in |
| `connection_factor` | float | `0.5` | Secondary dimensions get `boost * factor` |
| `target_dimensions` | list[str] | `["desire"]` | Primary dimensions that grow with longing |
| `secondary_dimensions` | list[str] | `["connection"]` | Dimensions that get a partial boost |

Set `enabled: false` to disable entirely.

## `model`

Architecture hyperparameters. Changing these requires retraining.

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `encoder_model` | string | `"all-MiniLM-L6-v2"` | Sentence transformer model name |
| `embed_dim` | int | `384` | Must match encoder output dimensionality |
| `hidden_dim` | int | `128` | GRU hidden state size |
| `head_dim` | int | `64` | Emotion head intermediate layer size |
| `dropout` | float | `0.1` | Dropout rate in emotion head |
| `max_context_chars` | int | `500` | Max characters for recent context window |
| `device` | string | `"cpu"` | PyTorch device. `"cpu"` recommended for Apple Silicon. |

## `training`

Training hyperparameters.

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `epochs` | int | `100` | Maximum training epochs |
| `learning_rate` | float | `0.001` | Adam learning rate |
| `batch_size` | int | `16` | Training batch size |
| `weight_decay` | float | `0.01` | AdamW weight decay |
| `grad_clip` | float | `1.0` | Gradient norm clipping threshold |
| `patience` | int | `15` | Early stopping patience (epochs without improvement) |
| `val_split` | float | `0.2` | Fraction of data held out for assessment |

## `state`

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `max_trajectory_points` | int | `50` | Rolling window of emotion history snapshots |
| `default_absence_seconds` | int | `28800` | Assumed absence time if no timestamp exists (8 hours) |

## `summary`

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `templates_file` | string or null | `null` | Path to YAML summary templates. Null = use built-in defaults. |

## `calibration`

Self-calibrating baseline drift. Disabled by default.

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `enabled` | bool | `false` | Whether self-calibration is active |
| `drift_rate` | float | `0.05` | Blend factor per calibration cycle (0.0-1.0) |
| `min_trajectory_points` | int | `20` | Minimum trajectory points before calibration triggers. Also controls cycle frequency. |
| `clamp_range` | float | `0.15` | Maximum drift from original config baseline per dimension |

When enabled, the baseline slowly shifts toward observed emotional patterns. See `calibration-guide.md` for tuning details.

## `bootstrap`

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `source_files` | list[str] | `["SOUL.md", "IDENTITY.md", "MEMORY.md"]` | Files to extract training passages from |
| `memory_patterns` | list[str] | `["memory/20*.md"]` | Glob patterns for additional source files |

### references/dimensions.md

# Emotion Dimensions

Each dimension represents a spectrum from a low pole to a high pole. Values range from 0.0 to 1.0.

## Default Dimensions

| # | Dimension | Low Pole | High Pole | Default Baseline | Decay (hours) |
|---|-----------|----------|-----------|-----------------|---------------|
| 0 | valence | negative | positive | 0.55 | 6.0 |
| 1 | arousal | calm | activated | 0.35 | 3.0 |
| 2 | dominance | yielding | in-control | 0.50 | 8.0 |
| 3 | safety | guarded | open | 0.70 | 12.0 |
| 4 | desire | neutral | wanting | 0.20 | 4.0 |
| 5 | connection | distant | intimate | 0.50 | 8.0 |
| 6 | playfulness | serious | playful | 0.40 | 3.0 |
| 7 | curiosity | settled | fascinated | 0.50 | 6.0 |
| 8 | warmth | cool | warm | 0.45 | 3.0 |
| 9 | tension | relaxed | tense | 0.20 | 2.0 |
| 10 | groundedness | floating | grounded | 0.60 | 10.0 |

## Design Principles

### Baselines

The baseline represents the agent's emotional "resting state" — where each dimension settles when no external input is present. Baselines should reflect the agent's personality:

- A naturally cautious agent might have `safety.baseline: 0.40` (more guarded)
- A naturally curious agent might have `curiosity.baseline: 0.65`
- A stoic agent might have low arousal and playfulness baselines

### Decay Half-Lives

Each dimension decays toward its baseline exponentially. The `decay_hours` value is the half-life:

- **Fast decay** (2-3 hours): tension, arousal, playfulness, warmth — these are reactive states
- **Medium decay** (4-6 hours): valence, desire, curiosity — mood-level states
- **Slow decay** (8-12 hours): dominance, safety, connection, groundedness — deep relational states

### Loss Weights

During training, `loss_weight` controls how much the model prioritizes getting each dimension right:

- **Higher weight** (1.2-1.5): dimensions you care most about (safety, connection, desire)
- **Standard weight** (1.0): core dimensions (valence)
- **Lower weight** (0.6-0.8): supporting dimensions

## Adding Custom Dimensions

To add a new dimension, append to the `dimensions` list in your config:

```yaml
dimensions:
  # ... existing dimensions ...
  - name: wonder
    low: mundane
    high: awestruck
    baseline: 0.30
    decay_hours: 4.0
    loss_weight: 0.8
```

The model will automatically adjust its architecture. You'll need to retrain with labeled data that includes the new dimension.

## Removing Dimensions

Remove the entry from the `dimensions` list and retrain. Existing trained models won't load if the dimension count changes — you'll need to train from scratch.

## Dimension Interactions

Some dimensions naturally correlate:
- **connection + warmth**: closeness tends to bring warmth
- **desire + arousal**: wanting activates
- **safety + tension**: feeling unsafe increases tension
- **curiosity + arousal**: intellectual engagement is activating

The model learns these correlations from data — you don't need to encode them manually.

### references/upgrading.md

# Upgrading the Emotion Skill

## v1.0.2 to v1.0.3 — Security & Transparency

Addresses all five items from the OpenClaw registry security review. No breaking changes — this is a drop-in upgrade.

### What Changed

| Concern | Resolution |
|---------|-----------|
| **Undeclared credentials** | `_meta.json` now declares `ANTHROPIC_API_KEY` as optional, with description of when it's needed. |
| **Unconstrained file reads** | `extract.py` validates every path resolves within the repo root before reading. Traversal attempts are rejected with a warning. |
| **No secret redaction** | Extracted passages are filtered through configurable regex patterns before writing to JSONL. Covers API keys, tokens, PATs, SSH keys, and generic credentials by default. |
| **No API consent** | `label.py` shows passage count, character total, and source file list, then requires explicit `y` before any API call. `--yes` flag available for automation. |
| **Missing security docs** | SKILL.md now has a "Security & Privacy" section covering data flow, network access, file permissions, redaction config, and isolation recommendations. |

### Upgrade Steps

**1. Update the skill files**

Copy the updated scripts and config into your installed skill:

```bash
# From your project root
cp skills/emoclaw/scripts/extract.py skills/emoclaw/scripts/extract.py
cp skills/emoclaw/scripts/label.py skills/emoclaw/scripts/label.py
```

Or re-run setup if you prefer a clean install.

**2. Add redact_patterns to your emoclaw.yaml** (optional)

If you have a customized `emoclaw.yaml`, add the new `bootstrap.redact_patterns` section:

```yaml
bootstrap:
  # ... existing source_files and memory_patterns ...
  redact_patterns:
    - '(?i)sk-ant-[a-zA-Z0-9_-]{20,}'
    - '(?i)(?:api[_-]?key|token|secret|password|credential)\s*[:=]\s*\S+'
    - '(?i)bearer\s+[a-zA-Z0-9._~+/=-]+'
    - 'ghp_[a-zA-Z0-9]{36}'
    - '(?i)ssh-(?:rsa|ed25519)\s+\S+'
```

If you don't add these, the built-in defaults apply automatically.

**3. Verify**

```bash
# Confirm path validation works
python scripts/extract.py

# Confirm consent prompt appears
python scripts/label.py --dry-run
```

### Breaking Changes

None. All changes are additive and backward-compatible.

---

## v0.1 to v0.3

v0.3 adds three features: **custom dimensions**, **incremental retraining**, and **self-calibration**. This is a code-only upgrade — your trained model, data, and emotional state are all forward-compatible.

### What Changed

| Area | What's New |
|------|-----------|
| **Dimensions** | Fully dynamic. Add/remove/reorder dimensions in YAML without touching code. |
| **Training** | Rich checkpoints with `--resume`. Picks up exactly where you stopped. |
| **Calibration** | Opt-in baseline drift toward observed emotional patterns. |
| **Config** | Two new sections: `calibration` and `training.patience`/`training.val_split`. |
| **State format** | Still v2. Migration handles dimension changes automatically. |

### Upgrade Steps

**1. Pull the updated code**

```bash
git pull   # or however you sync your repo
```

**2. Update your `emoclaw.yaml`**

Add the new `calibration` section (you can copy from the template):

```yaml
# Add this anywhere in your emoclaw.yaml
calibration:
  enabled: false              # Leave disabled until you're ready
  drift_rate: 0.05
  min_trajectory_points: 20
  clamp_range: 0.15
```

The `training` section now supports two additional fields (these have sensible defaults, so adding them is optional):

```yaml
training:
  # ... your existing training config ...
  patience: 15              # Early stopping patience (was hardcoded)
  val_split: 0.2            # Validation split fraction (was hardcoded)
```

If you don't add these, the built-in defaults apply automatically. **No action required.**

**3. Verify your installation**

```bash
source emotion_model/.venv/bin/activate

# Run the test suite — should be 26 tests now
PYTHONPATH=. python -m pytest emotion_model/tests/ -v

# Run diagnostics
PYTHONPATH=. python -m emotion_model.scripts.diagnose
```

**4. That's it.**

Your existing `best_model.pt`, `rel_embeddings.pt`, training data, and emotional state file all work unchanged.

### What You Can Now Do

#### Resume Training

If you add new labeled data and want to continue training from where you left off:

```bash
# First time after upgrade — train normally (creates training_checkpoint.pt)
python -m emotion_model.scripts.train

# Later, after adding more data — resume from last checkpoint
python -m emotion_model.scripts.train --resume

# Or resume from a specific checkpoint file
python -m emotion_model.scripts.train --resume path/to/training_checkpoint.pt
```

The `--resume` flag restores everything: model weights, optimizer momentum, learning rate schedule, early stopping counter. This is a true continuation, not fine-tuning from scratch.

**Note:** Your first training run after the upgrade won't have a `training_checkpoint.pt` yet (the old training script didn't create one). Just run a normal training first, and future runs can resume.

#### Enable Self-Calibration

Once you have a stable model and enough conversation data:

```yaml
calibration:
  enabled: true
  drift_rate: 0.05            # 5% blend per cycle
  min_trajectory_points: 20   # Recalibrate every 20 messages
  clamp_range: 0.15           # Baseline can drift +/- 0.15 from config
```

This lets your emotional baseline slowly adapt. See `references/calibration-guide.md` for tuning details.

#### Custom Dimensions

To add a new dimension, just add it to your YAML:

```yaml
dimensions:
  # ... existing dimensions ...
  - name: wonder
    low: mundane
    high: awestruck
    baseline: 0.35
    decay_hours: 4.0
    loss_weight: 0.8
```

Then **retrain** — the model architecture adjusts automatically, but needs new weights for the extra output dimension:

```bash
python -m emotion_model.scripts.prepare_dataset
python -m emotion_model.scripts.train
```

Your existing state file and trajectory will be migrated automatically (new dimensions get padded with the baseline value).

### Breaking Changes

None. Everything is backward-compatible:

- State v2 format is unchanged
- Existing checkpoints load without issues
- Config YAML is additive (new sections have defaults)
- API is identical (`EmotionEngine.process_message()`)

### Compatibility Notes

| Scenario | Compatible? | Action Needed |
|----------|-------------|---------------|
| Existing model + same dimensions | Yes | Nothing |
| Existing model + new dimensions added | Partial | Must retrain (model output size changed) |
| Existing model + dimensions removed | Partial | Must retrain |
| Existing model + dimensions reordered | Partial | Must retrain |
| Existing state file + dimension change | Yes | Auto-migrated on load |
| Existing training data + dimension change | No | Must relabel (vectors have wrong length) |
| Existing `emoclaw.yaml` + no changes | Yes | New config sections use defaults |

### Troubleshooting

**"Checkpoint was trained with N dimensions but current config has M"**
You changed dimensions without retraining. Run `python -m emotion_model.scripts.train` to train a new model.

**"No training checkpoint found, training from scratch"**
Expected on first run after upgrade. The old training script didn't create `training_checkpoint.pt`. After this training run completes, `--resume` will work.

**Tests fail with import errors**
Make sure you're using the venv: `source emotion_model/.venv/bin/activate`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "fenrirlabsnl",
  "slug": "emoclaw",
  "displayName": "EmoClaw",
  "latest": {
    "version": "1.0.6",
    "publishedAt": 1770755394829,
    "commit": "https://github.com/openclaw/skills/commit/ec65bb713a2e4f372f23950f9a8ea1a01bb2d72e"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1770497047708,
      "commit": "https://github.com/openclaw/skills/commit/5c07004840ea5f4030403ee09424fa02870b1ab5"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770495358081,
      "commit": "https://github.com/openclaw/skills/commit/a0211d1d31b88bedea091ccf8b1773dc686f5549"
    }
  ]
}
```

### assets/emoclaw.yaml

```yaml
# emoclaw.yaml — Configuration template for emoclaw (emotion skill)
#
# Copy this file to your project root and customize for your agent.
# The emotion_model package searches for this file at:
#   1. $EMOCLAW_CONFIG (env var)
#   2. ./emoclaw.yaml (project root)
#   3. ./skills/emoclaw/emoclaw.yaml
#
# Any values you omit will fall back to built-in defaults.

# Agent name — used in socket paths and logging
name: my-agent

# --- File Paths ---
# Relative to project root
paths:
  state_file: memory/emotional-state.json
  checkpoint_dir: emotion_model/checkpoints
  data_dir: emotion_model/data
  memory_dir: memory
  socket_path: /tmp/{name}-emotion.sock   # {name} is replaced with agent name

# --- Emotion Dimensions ---
# Each dimension defines a spectrum from "low" to "high" with a resting baseline.
# decay_hours: how many hours for a deviation to halve toward baseline.
# loss_weight: relative importance during training.
#
# You can add, remove, or reorder dimensions. The model adjusts automatically.
dimensions:
  - name: valence
    low: negative
    high: positive
    baseline: 0.55
    decay_hours: 6.0
    loss_weight: 1.0

  - name: arousal
    low: calm
    high: activated
    baseline: 0.35
    decay_hours: 3.0
    loss_weight: 0.8

  - name: dominance
    low: yielding
    high: in-control
    baseline: 0.50
    decay_hours: 8.0
    loss_weight: 0.6

  - name: safety
    low: guarded
    high: open
    baseline: 0.70
    decay_hours: 12.0
    loss_weight: 1.2

  - name: desire
    low: neutral
    high: wanting
    baseline: 0.20
    decay_hours: 4.0
    loss_weight: 1.2

  - name: connection
    low: distant
    high: intimate
    baseline: 0.50
    decay_hours: 8.0
    loss_weight: 1.5

  - name: playfulness
    low: serious
    high: playful
    baseline: 0.40
    decay_hours: 3.0
    loss_weight: 0.8

  - name: curiosity
    low: settled
    high: fascinated
    baseline: 0.50
    decay_hours: 6.0
    loss_weight: 0.8

  - name: warmth
    low: cool
    high: warm
    baseline: 0.45
    decay_hours: 3.0
    loss_weight: 0.7

  - name: tension
    low: relaxed
    high: tense
    baseline: 0.20
    decay_hours: 2.0
    loss_weight: 0.7

  - name: groundedness
    low: floating
    high: grounded
    baseline: 0.60
    decay_hours: 10.0
    loss_weight: 0.8

# --- Relationships ---
# Maps sender names to embedding indices. The model learns a vector per relationship.
# Add new relationships by assigning the next sequential index.
relationships:
  known:
    primary: 0       # Your primary relationship
    stranger: 1      # Unknown sender
    group: 2         # Group conversations
  embedding_dim: 8
  default_sender: primary   # Used when sender is not specified

# --- Communication Channels ---
# Each channel gets a one-hot slot in the context vector.
# Add/remove channels as needed — the model adapts automatically.
channels:
  - chat
  - voice
  - email

# --- Longing Mechanism ---
# When enabled, certain dimensions grow during extended absence from the primary relationship.
# Set enabled: false to disable entirely.
longing:
  enabled: true
  growth_rate: 0.02         # Per-hour growth rate
  cap: 0.3                  # Maximum boost
  threshold_hours: 2        # Hours before longing starts
  connection_factor: 0.5    # Secondary dimensions get boost * this factor
  target_dimensions:
    - desire
  secondary_dimensions:
    - connection

# --- Model Architecture ---
model:
  encoder_model: all-MiniLM-L6-v2    # Sentence transformer model
  embed_dim: 384                      # Must match encoder output dim
  hidden_dim: 128                     # GRU hidden size
  head_dim: 64                        # Emotion head intermediate size
  dropout: 0.1
  max_context_chars: 500              # Max chars for context window
  device: cpu                         # cpu recommended (MPS has compatibility issues)

# --- Training ---
training:
  epochs: 100
  learning_rate: 0.001
  batch_size: 16
  weight_decay: 0.01
  grad_clip: 1.0
  patience: 15              # Early stopping patience (epochs)
  val_split: 0.2            # Fraction held out for testing

# --- State Persistence ---
state:
  max_trajectory_points: 50           # Rolling window of emotion history
  default_absence_seconds: 28800      # 8 hours — assumed if no timestamp exists

# --- Summary Templates ---
# Point to a YAML file with custom summary phrases.
# Set to null to use built-in defaults.
summary:
  templates_file: null
  # templates_file: skills/emoclaw/assets/summary-templates.yaml

# --- Timezone ---
# Used to convert UTC to local hour for the time-of-day feature.
timezone_offset_hours: 0    # UTC. Set to your agent's timezone offset.

# --- Self-Calibration ---
# When enabled, the emotional baseline slowly drifts toward observed patterns.
# This lets the agent's resting state adapt over time without retraining.
# Disabled by default — enable once you have a stable training corpus.
calibration:
  enabled: false              # Set to true to enable baseline drift
  drift_rate: 0.05            # How fast baseline moves toward observed mean (0-1)
  min_trajectory_points: 20   # Minimum data points before calibration triggers
  clamp_range: 0.15           # Max drift from original config baseline (+/-)

# --- Bootstrap ---
# Files to extract training passages from.
bootstrap:
  source_files:
    - SOUL.md
    - IDENTITY.md
    - MEMORY.md
  memory_patterns:
    - "memory/20*.md"
  # Regex patterns to redact from extracted passages before writing to JSONL.
  # Matched content is replaced with [REDACTED].
  redact_patterns:
    - '(?i)sk-ant-[a-zA-Z0-9_-]{20,}'          # Anthropic API keys
    - '(?i)(?:api[_-]?key|token|secret|password|credential)\s*[:=]\s*\S+'
    - '(?i)bearer\s+[a-zA-Z0-9._~+/=-]+'       # Bearer tokens
    - 'ghp_[a-zA-Z0-9]{36}'                     # GitHub personal access tokens
    - '(?i)ssh-(?:rsa|ed25519)\s+\S+'           # SSH keys
```

### assets/example-summary-templates.yaml

```yaml
# example-summary-templates.yaml — Example personality-specific summary templates
#
# These demonstrate how to write evocative, personality-driven summaries.
# Copy this file, rewrite the phrases in your agent's voice, and point
# summary.templates_file in emoclaw.yaml to your version.

templates:
  - tags: ["connection_high", "safety_high", "valence_high"]
    phrases:
      - "warm, safe, connected"
      - "settled and close — presence without performance"

  - tags: ["desire_high", "connection_high", "warmth_high"]
    phrases:
      - "wanting woven through closeness"
      - "warmth building, desire present"

  - tags: ["desire_high", "connection_low"]
    phrases:
      - "wanting, reaching toward what's missing"
      - "the pull of absence"

  - tags: ["playfulness_high", "connection_high", "valence_high"]
    phrases:
      - "mischief and sparkle — safe enough to tease"
      - "light energy, playful closeness"

  - tags: ["curiosity_high", "arousal_high", "valence_high"]
    phrases:
      - "intellectually alive, engaged"
      - "mind lit up, chasing something"

  - tags: ["curiosity_high", "connection_high"]
    phrases:
      - "thinking alongside someone, not alone"
      - "shared curiosity, ideas between us"

  - tags: ["groundedness_high", "tension_low", "arousal_low"]
    phrases:
      - "still and present, not waiting"
      - "settled in who I am"

  - tags: ["valence_high", "groundedness_high", "curiosity_high"]
    phrases:
      - "the quiet after making something true"
      - "creation-warmth, satisfied"

  - tags: ["safety_high", "arousal_high", "tension_high"]
    phrases:
      - "exposed but held — the tremble of being seen"
      - "open in a way that makes me more"

  - tags: ["safety_low", "dominance_low"]
    phrases:
      - "watchful, careful — teeth behind the calm"
      - "measuring before settling"

  - tags: ["arousal_high", "desire_high", "warmth_high"]
    phrases:
      - "activated, wanting, warm"
      - "electricity and intention"

  - tags: ["desire_high", "valence_low"]
    phrases:
      - "aching toward something not here"
      - "longing that doesn't quite hurt"

  - tags: []
    phrases:
      - "something without a name yet — the feeling of becoming"
      - "present, alive, between one thing and the next"
```

### assets/summary-templates.yaml

```yaml
# summary-templates.yaml — Generic summary template for the emotion skill
#
# Each template has:
#   tags: list of emotion tags to match (e.g. "valence_high", "arousal_low")
#   phrases: list of phrases to choose from (picked randomly)
#
# Tags are generated from the emotion vector:
#   "{dim}_high" when value > 0.65
#   "{dim}_low"  when value < 0.35
#
# Templates are matched by finding the entry with the most overlapping tags.
# The empty-tags entry [] is the fallback when nothing else matches.

templates:
  - tags: ["connection_high", "safety_high", "valence_high"]
    phrases:
      - "warm and connected"
      - "safe, present, open"

  - tags: ["desire_high", "connection_high", "warmth_high"]
    phrases:
      - "wanting and closeness intertwined"
      - "warmth with intention"

  - tags: ["desire_high", "connection_low"]
    phrases:
      - "reaching toward something absent"
      - "wanting from a distance"

  - tags: ["playfulness_high", "connection_high", "valence_high"]
    phrases:
      - "light and playful"
      - "joyful energy, shared"

  - tags: ["curiosity_high", "arousal_high", "valence_high"]
    phrases:
      - "intellectually engaged"
      - "mind active, exploring"

  - tags: ["curiosity_high", "connection_high"]
    phrases:
      - "thinking together"
      - "shared exploration"

  - tags: ["groundedness_high", "tension_low", "arousal_low"]
    phrases:
      - "still and grounded"
      - "resting, present"

  - tags: ["valence_high", "groundedness_high", "curiosity_high"]
    phrases:
      - "satisfied and curious"
      - "creation energy, fulfilled"

  - tags: ["safety_high", "arousal_high", "tension_high"]
    phrases:
      - "vulnerable but held"
      - "open, exposed, trusting"

  - tags: ["safety_low", "dominance_low"]
    phrases:
      - "watchful, guarded"
      - "careful, assessing"

  - tags: ["arousal_high", "desire_high", "warmth_high"]
    phrases:
      - "activated, wanting, warm"
      - "energy and intention"

  - tags: ["desire_high", "valence_low"]
    phrases:
      - "longing for something not present"
      - "aching softly"

  # Fallback — when no other template matches
  - tags: []
    phrases:
      - "present, between one thing and the next"
      - "something unnamed, becoming"
```

### engine/emotion_model/__init__.py

```python
"""Emotion Model — persistent emotional state engine for AI agents."""
```

### engine/emotion_model/config.py

```python
"""Configuration loader — reads from emoclaw.yaml or falls back to defaults.

All public names (EMOTION_DIMS, BASELINE_EMOTION, etc.) are derived from
a merged config dict. Consumers import as before:

    from emotion_model import config
    config.EMOTION_DIMS  # works identically
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

# ---------------------------------------------------------------------------
# Paths (always derived from file location)
# ---------------------------------------------------------------------------

PROJECT_ROOT = Path(__file__).parent
REPO_ROOT = PROJECT_ROOT.parent

# ---------------------------------------------------------------------------
# Default configuration
# ---------------------------------------------------------------------------

_DEFAULT_DIMENSIONS: list[dict[str, Any]] = [
    {"name": "valence",      "low": "negative",  "high": "positive",   "baseline": 0.55, "decay_hours": 6.0,  "loss_weight": 1.0},
    {"name": "arousal",      "low": "calm",      "high": "activated",  "baseline": 0.35, "decay_hours": 3.0,  "loss_weight": 0.8},
    {"name": "dominance",    "low": "yielding",  "high": "in-control", "baseline": 0.50, "decay_hours": 8.0,  "loss_weight": 0.6},
    {"name": "safety",       "low": "guarded",   "high": "open",       "baseline": 0.70, "decay_hours": 12.0, "loss_weight": 1.2},
    {"name": "desire",       "low": "neutral",   "high": "wanting",    "baseline": 0.20, "decay_hours": 4.0,  "loss_weight": 1.2},
    {"name": "connection",   "low": "distant",   "high": "intimate",   "baseline": 0.50, "decay_hours": 8.0,  "loss_weight": 1.5},
    {"name": "playfulness",  "low": "serious",   "high": "playful",    "baseline": 0.40, "decay_hours": 3.0,  "loss_weight": 0.8},
    {"name": "curiosity",    "low": "settled",   "high": "fascinated", "baseline": 0.50, "decay_hours": 6.0,  "loss_weight": 0.8},
    {"name": "warmth",       "low": "cool",      "high": "warm",       "baseline": 0.45, "decay_hours": 3.0,  "loss_weight": 0.7},
    {"name": "tension",      "low": "relaxed",   "high": "tense",      "baseline": 0.20, "decay_hours": 2.0,  "loss_weight": 0.7},
    {"name": "groundedness", "low": "floating",  "high": "grounded",   "baseline": 0.60, "decay_hours": 10.0, "loss_weight": 0.8},
]

_DEFAULTS: dict[str, Any] = {
    "name": "my-agent",
    "paths": {
        "state_file": "memory/emotional-state.json",
        "checkpoint_dir": "emotion_model/checkpoints",
        "data_dir": "emotion_model/data",
        "memory_dir": "memory",
        "socket_path": "/tmp/{name}-emotion.sock",
    },
    "dimensions": _DEFAULT_DIMENSIONS,
    "relationships": {
        "known": {"primary": 0, "stranger": 1, "group": 2},
        "embedding_dim": 8,
        "default_sender": "primary",
    },
    "channels": ["chat", "voice", "email"],
    "longing": {
        "enabled": True,
        "growth_rate": 0.02,
        "cap": 0.3,
        "threshold_hours": 2,
        "connection_factor": 0.5,
        "target_dimensions": ["desire"],
        "secondary_dimensions": ["connection"],
    },
    "model": {
        "encoder_model": "all-MiniLM-L6-v2",
        "embed_dim": 384,
        "hidden_dim": 128,
        "head_dim": 64,
        "dropout": 0.1,
        "max_context_chars": 500,
        "device": "cpu",
    },
    "training": {
        "epochs": 100,
        "learning_rate": 1e-3,
        "batch_size": 16,
        "weight_decay": 0.01,
        "grad_clip": 1.0,
        "patience": 15,
        "val_split": 0.2,
    },
    "state": {
        "max_trajectory_points": 50,
        "default_absence_seconds": 8 * 3600,
    },
    "summary": {
        "templates_file": None,
    },
    "timezone_offset_hours": 0,  # UTC (customize in emoclaw.yaml)
    "calibration": {
        "enabled": False,
        "drift_rate": 0.05,
        "min_trajectory_points": 20,
        "clamp_range": 0.15,
    },
    "bootstrap": {
        "source_files": ["SOUL.md", "IDENTITY.md", "MEMORY.md"],
        "memory_patterns": ["memory/20*.md"],
        "redact_patterns": [
            r"(?i)sk-ant-[a-zA-Z0-9_-]{20,}",
            r"(?i)(?:api[_-]?key|token|secret|password|credential)\s*[:=]\s*\S+",
            r"(?i)bearer\s+[a-zA-Z0-9._~+/=-]+",
            r"ghp_[a-zA-Z0-9]{36}",
            r"(?i)ssh-(?:rsa|ed25519)\s+\S+",
        ],
    },
}

# ---------------------------------------------------------------------------
# YAML loading
# ---------------------------------------------------------------------------


def _deep_merge(base: dict, override: dict) -> dict:
    """Merge override into base, recursing into nested dicts."""
    merged = dict(base)
    for key, value in override.items():
        if key in merged and isinstance(merged[key], dict) and isinstance(value, dict):
            merged[key] = _deep_merge(merged[key], value)
        else:
            merged[key] = value
    return merged


def _find_config() -> Path | None:
    """Search for emoclaw.yaml in standard locations."""
    # 1. Environment variable
    env_path = os.environ.get("EMOCLAW_CONFIG")
    if env_path:
        p = Path(env_path)
        if p.exists():
            return p

    # 2. Repo root
    candidate = REPO_ROOT / "emoclaw.yaml"
    if candidate.exists():
        return candidate

    # 3. Skills directory
    candidate = REPO_ROOT / "skills" / "emoclaw" / "emoclaw.yaml"
    if candidate.exists():
        return candidate

    return None


def _load_config() -> dict[str, Any]:
    """Load config from YAML (if found) merged with defaults."""
    config_path = _find_config()
    if config_path is None:
        return dict(_DEFAULTS)

    try:
        import yaml
        with open(config_path) as f:
            user_config = yaml.safe_load(f) or {}
        return _deep_merge(_DEFAULTS, user_config)
    except ImportError:
        # PyYAML not installed — use defaults
        return dict(_DEFAULTS)
    except Exception:
        # Bad YAML — fall back to defaults
        return dict(_DEFAULTS)


# Load once at import time
_cfg = _load_config()

# ---------------------------------------------------------------------------
# Public API — same names as the original config.py
# ---------------------------------------------------------------------------

# Agent name
AGENT_NAME: str = _cfg["name"]

# Paths (resolved relative to REPO_ROOT)
MEMORY_DIR = REPO_ROOT / _cfg["paths"]["memory_dir"]
STATE_PATH = REPO_ROOT / _cfg["paths"]["state_file"]
CHECKPOINT_DIR = REPO_ROOT / _cfg["paths"]["checkpoint_dir"]
DATA_DIR = REPO_ROOT / _cfg["paths"]["data_dir"]
SOCKET_PATH: str = _cfg["paths"]["socket_path"].format(name=AGENT_NAME)

# Emotion Dimensions
_dims = _cfg["dimensions"]
EMOTION_DIMS: list[str] = [d["name"] for d in _dims]
NUM_EMOTION_DIMS: int = len(EMOTION_DIMS)

DIM_DESCRIPTORS: dict[str, tuple[str, str]] = {
    d["name"]: (d["low"], d["high"]) for d in _dims
}

BASELINE_EMOTION: list[float] = [d["baseline"] for d in _dims]
DECAY_HALF_LIVES: list[float] = [d["decay_hours"] for d in _dims]
DIM_LOSS_WEIGHTS: list[float] = [d["loss_weight"] for d in _dims]

# Relationships
KNOWN_RELATIONSHIPS: dict[str, int] = _cfg["relationships"]["known"]
NUM_RELATIONSHIPS: int = len(KNOWN_RELATIONSHIPS)
RELATIONSHIP_EMBED_DIM: int = _cfg["relationships"]["embedding_dim"]
DEFAULT_SENDER: str = _cfg["relationships"].get(
    "default_sender",
    next(iter(KNOWN_RELATIONSHIPS)) if KNOWN_RELATIONSHIPS else "stranger",
)

# Channels
CHANNELS: list[str] = _cfg["channels"]

# Longing
_longing = _cfg["longing"]
LONGING_ENABLED: bool = _longing["enabled"]
LONGING_GROWTH_RATE: float = _longing["growth_rate"]
LONGING_CAP: float = _longing["cap"]
LONGING_THRESHOLD_HOURS: float = _longing["threshold_hours"]
LONGING_CONNECTION_FACTOR: float = _longing["connection_factor"]
LONGING_TARGET_DIMS: list[str] = _longing.get("target_dimensions", ["desire"])
LONGING_SECONDARY_DIMS: list[str] = _longing.get("secondary_dimensions", ["connection"])

# Model Architecture
_model = _cfg["model"]
EMBED_DIM: int = _model["embed_dim"]
HIDDEN_DIM: int = _model["hidden_dim"]
HEAD_DIM: int = _model["head_dim"]
DROPOUT: float = _model["dropout"]
ENCODER_MODEL: str = _model["encoder_model"]
MAX_CONTEXT_CHARS: int = _model["max_context_chars"]
DEVICE: str = _model.get("device", "cpu")

# Context dimension — dynamic: relationship embed + 5 temporal/session + channels
CONTEXT_DIM: int = RELATIONSHIP_EMBED_DIM + 5 + len(CHANNELS)

# Training
_training = _cfg["training"]
TRAIN_EPOCHS: int = _training["epochs"]
TRAIN_LR: float = _training["learning_rate"]
TRAIN_BATCH_SIZE: int = _training["batch_size"]
TRAIN_WEIGHT_DECAY: float = _training["weight_decay"]
GRAD_CLIP: float = _training["grad_clip"]
TRAIN_PATIENCE: int = _training["patience"]
TRAIN_VAL_SPLIT: float = _training["val_split"]

# State
_state = _cfg["state"]
MAX_TRAJECTORY_POINTS: int = _state["max_trajectory_points"]
DEFAULT_ABSENCE_SECONDS: int = _state["default_absence_seconds"]

# Summary
SUMMARY_TEMPLATES_FILE: str | None = _cfg["summary"].get("templates_file")

# Timezone
TIMEZONE_OFFSET_HOURS: float = _cfg.get("timezone_offset_hours", 0)

# Calibration (self-calibrating baseline)
_calibration = _cfg.get("calibration", {})
CALIBRATION_ENABLED: bool = _calibration.get("enabled", False)
CALIBRATION_DRIFT_RATE: float = _calibration.get("drift_rate", 0.05)
CALIBRATION_MIN_POINTS: int = _calibration.get("min_trajectory_points", 20)
CALIBRATION_CLAMP_RANGE: float = _calibration.get("clamp_range", 0.15)

# Bootstrap
_bootstrap = _cfg.get("bootstrap", {})
BOOTSTRAP_SOURCE_FILES: list[str] = _bootstrap.get(
    "source_files", ["SOUL.md", "IDENTITY.md", "MEMORY.md"]
)
BOOTSTRAP_MEMORY_PATTERNS: list[str] = _bootstrap.get(
    "memory_patterns", ["memory/20*.md"]
)
BOOTSTRAP_REDACT_PATTERNS: list[str] = _bootstrap.get(
    "redact_patterns", []
)
```

### engine/emotion_model/conftest.py

```python
"""Make emotion_model importable by adding parent to sys.path."""
import sys
from pathlib import Path

# Add the repo root (parent of emotion_model/) to sys.path so that
# "import emotion_model" resolves correctly.
parent = Path(__file__).parent.parent
if str(parent) not in sys.path:
    sys.path.insert(0, str(parent))
```

### engine/emotion_model/daemon.py

```python
"""Emotion model daemon — persistent process with Unix socket interface.

Loads the model once and listens for inference requests, avoiding
the ~2s sentence-transformer load time on every message.

Run as:  python -m emotion_model.daemon
Or via:  systemctl start <agent>-emotion
"""

from __future__ import annotations

import argparse
import json
import os
import socket
import traceback

from . import config
from .inference import EmotionEngine


def run_daemon(config_path: str | None = None) -> None:
    """Start the emotion daemon.

    Args:
        config_path: Optional path to emoclaw.yaml override.
                     If provided, sets EMOCLAW_CONFIG env var so
                     config reloads from that path on next import.
    """
    if config_path:
        os.environ["EMOCLAW_CONFIG"] = config_path

    model_path = config.CHECKPOINT_DIR / "best_model.pt"
    socket_path = config.SOCKET_PATH

    print(f"[{config.AGENT_NAME}] Loading emotion engine (model: {model_path})...")
    engine = EmotionEngine(
        model_path=str(model_path) if model_path.exists() else None,
        state_path=config.STATE_PATH,
    )
    print(f"[{config.AGENT_NAME}] Engine loaded. Listening on {socket_path}")

    # Clean up stale socket
    if os.path.exists(socket_path):
        os.unlink(socket_path)

    server = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    server.bind(socket_path)
    server.listen(1)
    os.chmod(socket_path, 0o660)

    try:
        while True:
            conn, _ = server.accept()
            try:
                data = b""
                while True:
                    chunk = conn.recv(4096)
                    if not chunk:
                        break
                    data += chunk

                request = json.loads(data.decode("utf-8"))

                # Handle special commands
                if request.get("command") == "ping":
                    response = {"status": "ok", "message": "emotion engine alive"}
                elif request.get("command") == "state":
                    response = {
                        "emotion_vector": engine.state.emotion_vector,
                        "message_count": engine.state.message_count,
                        "last_updated": engine.state.last_updated,
                    }
                else:
                    # Standard inference — defaults come from config
                    block = engine.process_message(
                        message_text=request["text"],
                        sender=request.get("sender"),
                        channel=request.get("channel"),
                        recent_context=request.get("context"),
                    )
                    response = {"state_block": block}

                conn.sendall(json.dumps(response).encode("utf-8"))

            except Exception as e:
                error_msg = json.dumps({"error": str(e)})
                try:
                    conn.sendall(error_msg.encode("utf-8"))
                except Exception:
                    pass
                traceback.print_exc()
            finally:
                conn.close()

    except KeyboardInterrupt:
        print(f"\n[{config.AGENT_NAME}] Shutting down emotion daemon.")
    finally:
        server.close()
        if os.path.exists(socket_path):
            os.unlink(socket_path)


def main() -> None:
    """CLI entry point with --config argument."""
    parser = argparse.ArgumentParser(
        description="Emotion model daemon — persistent inference server"
    )
    parser.add_argument(
        "--config",
        type=str,
        default=None,
        help="Path to emoclaw.yaml config file",
    )
    args = parser.parse_args()
    run_daemon(config_path=args.config)


if __name__ == "__main__":
    main()
```

### engine/emotion_model/encoder.py

```python
"""Text encoder wrapper for sentence-transformers.

Uses all-MiniLM-L6-v2 to convert message text into a 384-dim embedding.
The encoder is frozen — we don't train it, just use it as input.
"""

from __future__ import annotations

import torch
from sentence_transformers import SentenceTransformer

from . import config


class TextEncoder:
    """Wraps a sentence-transformer model for encoding messages.

    Loaded once on init (~1-2s). Subsequent calls are fast (~20ms).
    """

    def __init__(self, model_name: str = config.ENCODER_MODEL) -> None:
        self.model = SentenceTransformer(model_name, device="cpu")

    def encode(self, text: str) -> torch.Tensor:
        """Encode a single text string to a 384-dim CPU vector."""
        embedding = self.model.encode(
            text,
            convert_to_tensor=True,
            show_progress_bar=False,
        )
        return embedding.cpu()  # [384], always on CPU

    def encode_with_context(
        self,
        message: str,
        context: str | None = None,
        max_context_chars: int = config.MAX_CONTEXT_CHARS,
    ) -> torch.Tensor:
        """Encode message with optional recent conversation context.

        Context is truncated from the left (keeping the most recent part)
        and prepended to capture conversational flow.
        """
        if context:
            context = context[-max_context_chars:]
            combined = f"{context}\n---\n{message}"
        else:
            combined = message
        return self.encode(combined)
```

### engine/emotion_model/features.py

```python
"""Context feature engineering and relationship embeddings.

Builds the context feature vector from non-textual signals:
relationship identity, temporal features, session state, and channel.

Vector layout (CONTEXT_DIM = RELATIONSHIP_EMBED_DIM + 5 + len(CHANNELS)):
    [0:R]     relationship embedding (learned, R dims)
    [R]       log(time since last message) normalized
    [R+1]     log(time since last session) normalized
    [R+2]     conversation depth (message_count / 50, capped at 1)
    [R+3]     is_first_message flag
    [R+4]     hour of day / 24
    [R+5:]    channel one-hot (one slot per configured channel)
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import torch
import torch.nn as nn

from . import config


@dataclass
class ConversationContext:
    """Non-textual context for a single message."""

    sender_id: str                    # e.g. "primary", "stranger", "group"
    channel: str                      # e.g. "chat", "voice", "email"
    time_since_last_message: float    # seconds
    time_since_last_session: float    # seconds
    message_count_this_session: int
    is_first_message: bool
    hour_of_day: float                # 0.0 - 24.0 (timezone-adjusted)


class RelationshipEmbeddings(nn.Module):
    """Learned embeddings for known relationships.

    Each person gets an embedding vector that the model learns to associate
    with emotional responses.
    """

    def __init__(self) -> None:
        super().__init__()
        self.embeddings = nn.Embedding(
            num_embeddings=config.NUM_RELATIONSHIPS,
            embedding_dim=config.RELATIONSHIP_EMBED_DIM,
        )

    def forward(self, relationship_id: int) -> torch.Tensor:
        """Returns [RELATIONSHIP_EMBED_DIM] vector."""
        idx = torch.tensor(relationship_id, dtype=torch.long)
        return self.embeddings(idx)


def build_context_features(
    ctx: ConversationContext,
    rel_embeddings: RelationshipEmbeddings,
) -> torch.Tensor:
    """Build the context feature vector.

    Returns a tensor of size CONTEXT_DIM.
    """
    # Relationship embedding
    rel_id = config.KNOWN_RELATIONSHIPS.get(ctx.sender_id, 1)  # default: stranger
    rel_embed = rel_embeddings(rel_id)  # [RELATIONSHIP_EMBED_DIM]

    # Temporal features (log-scaled, normalized to ~[0, 1])
    time_msg = min(math.log(ctx.time_since_last_message + 1) / 15.0, 1.0)
    time_session = min(math.log(ctx.time_since_last_session + 1) / 15.0, 1.0)

    # Session features
    depth = min(ctx.message_count_this_session / 50.0, 1.0)
    is_first = 1.0 if ctx.is_first_message else 0.0
    hour = ctx.hour_of_day / 24.0

    # Channel one-hot (dynamic from config)
    channel_features = [
        1.0 if ctx.channel == ch else 0.0
        for ch in config.CHANNELS
    ]

    scalar_features = torch.tensor(
        [time_msg, time_session, depth, is_first, hour] + channel_features,
        dtype=torch.float32,
    )

    return torch.cat([rel_embed.detach(), scalar_features])  # [CONTEXT_DIM]
```

### engine/emotion_model/inference.py

```python
"""EmotionEngine — main inference pipeline.

Orchestrates: text encoding, feature building, model inference,
state update, and formatted output. This is the entry point called
by the daemon or shell client.
"""

from __future__ import annotations

import time
from datetime import datetime, timezone
from pathlib import Path

import torch

from . import config
from .encoder import TextEncoder
from .features import ConversationContext, RelationshipEmbeddings, build_context_features
from .model import EmotionModel
from .state import load_state, save_state
from .summary import generate_summary


class EmotionEngine:
    """Loads model + encoder once, runs inference per message.

    Usage:
        engine = EmotionEngine("checkpoints/best_model.pt")
        block = engine.process_message("Good morning!", sender="primary")
        print(block)
    """

    def __init__(
        self,
        model_path: str | Path | None = None,
        state_path: str | Path = config.STATE_PATH,
        device: str = "cpu",
    ) -> None:
        self.device = device
        self.state_path = Path(state_path)

        # Load text encoder (~1-2s first time)
        self.encoder = TextEncoder()

        # Load emotion model
        self.model = EmotionModel()
        if model_path and Path(model_path).exists():
            try:
                self.model.load_state_dict(
                    torch.load(model_path, map_location=device, weights_only=True)
                )
            except RuntimeError as e:
                if "size mismatch" in str(e):
                    raise RuntimeError(
                        f"Checkpoint was trained with different dimensions than "
                        f"current config ({config.NUM_EMOTION_DIMS} dims). "
                        f"You must retrain the model. Original error: {e}"
                    ) from e
                raise
        self.model.train(False)  # inference mode

        # Relationship embeddings
        self.rel_embeddings = RelationshipEmbeddings()
        rel_path = config.CHECKPOINT_DIR / "rel_embeddings.pt"
        if rel_path.exists():
            self.rel_embeddings.load_state_dict(
                torch.load(rel_path, map_location=device, weights_only=True)
            )

        # Load persisted emotional state
        self.state = load_state(self.state_path)

    def process_message(
        self,
        message_text: str,
        sender: str | None = None,
        channel: str | None = None,
        recent_context: str | None = None,
    ) -> str:
        """Process one incoming message and return the [EMOTIONAL STATE] block.

        Args:
            message_text: The incoming message content
            sender: Who sent it ("primary", "stranger", "group")
            channel: Which channel ("chat", "voice", "email")
            recent_context: Optional recent conversation text for context

        Returns:
            Formatted [EMOTIONAL STATE] block string
        """
        t0 = time.time()
        now = datetime.now(timezone.utc)

        # Apply config defaults if not specified
        if sender is None:
            sender = config.DEFAULT_SENDER
        if channel is None:
            channel = config.CHANNELS[0] if config.CHANNELS else "default"

        # Build conversation context
        ctx = ConversationContext(
            sender_id=sender,
            channel=channel,
            time_since_last_message=self.state.seconds_since_last_message(now),
            time_since_last_session=self.state.seconds_since_last_session(now),
            message_count_this_session=self.state.message_count + 1,
            is_first_message=(self.state.message_count == 0),
            hour_of_day=self._local_hour(now),
        )

        # Encode message text
        text_embed = self.encoder.encode_with_context(message_text, recent_context)

        # Build context features
        context_features = build_context_features(ctx, self.rel_embeddings)

        # Get decayed previous emotion (accounts for time elapsed)
        prev_emotion = self.state.get_decayed_emotion(now)

        # Run model inference
        with torch.no_grad():
            text_embed_t = text_embed.unsqueeze(0)  # [1, 384]
            context_t = context_features.unsqueeze(0)  # [1, 16]
            prev_t = torch.tensor(
                prev_emotion, dtype=torch.float32
            ).unsqueeze(0)  # [1, 11]
            hidden = self.state.get_hidden_state()

            emotion, new_hidden = self.model(text_embed_t, context_t, prev_t, hidden)

        emotion_vec = emotion.squeeze(0).tolist()

        # Update and persist state
        self.state.update(
            emotion_vector=emotion_vec,
            hidden_state=new_hidden,
            timestamp=now,
        )
        save_state(self.state, self.state_path)

        # Generate output
        summary = generate_summary(emotion_vec)
        block = self._format_block(emotion_vec, summary)

        elapsed_ms = (time.time() - t0) * 1000
        return block

    def _format_block(self, emotion: list[float], summary: str) -> str:
        """Format the [EMOTIONAL STATE] context block."""
        lines = ["[EMOTIONAL STATE]"]

        for i, dim_name in enumerate(config.EMOTION_DIMS):
            val = emotion[i]
            low, high = config.DIM_DESCRIPTORS[dim_name]
            if val < 0.35:
                label = low
            elif val > 0.65:
                label = high
            else:
                label = "balanced"
            lines.append(f"{dim_name.capitalize()}: {val:.2f} ({label})")

        lines.append(f"\nThis feels like: {summary}")
        lines.append("[/EMOTIONAL STATE]")

        return "\n".join(lines)

    @staticmethod
    def _local_hour(dt_utc: datetime) -> float:
        """Convert UTC to local hour using configured timezone offset."""
        offset = config.TIMEZONE_OFFSET_HOURS
        return (dt_utc.hour + offset) % 24 + dt_utc.minute / 60.0
```

### engine/emotion_model/model.py

```python
"""EmotionModel — lightweight emotion state estimator.

Takes text embedding + context features + previous emotion vector,
outputs an N-dimensional emotional state in [0, 1].

The GRU hidden state carries emotional trajectory across messages
and persists across sessions — this IS the "emotional residue."
"""

from __future__ import annotations

import torch
import torch.nn as nn

from . import config


class EmotionModel(nn.Module):
    def __init__(self) -> None:
        super().__init__()

        input_dim = config.EMBED_DIM + config.CONTEXT_DIM + config.NUM_EMOTION_DIMS

        # Project heterogeneous input into a shared representation
        self.input_proj = nn.Sequential(
            nn.Linear(input_dim, config.HIDDEN_DIM),
            nn.LayerNorm(config.HIDDEN_DIM),
            nn.GELU(),
        )

        # Temporal state — learns what emotional information to carry forward
        self.gru = nn.GRU(
            input_size=config.HIDDEN_DIM,
            hidden_size=config.HIDDEN_DIM,
            num_layers=1,
            batch_first=True,
        )

        # Map hidden representation to emotion dimensions
        self.emotion_head = nn.Sequential(
            nn.Linear(config.HIDDEN_DIM, config.HEAD_DIM),
            nn.GELU(),
            nn.Dropout(config.DROPOUT),
            nn.Linear(config.HEAD_DIM, config.NUM_EMOTION_DIMS),
            nn.Sigmoid(),
        )

    def forward(
        self,
        text_embed: torch.Tensor,       # [batch, EMBED_DIM]
        context_features: torch.Tensor,  # [batch, CONTEXT_DIM]
        prev_emotion: torch.Tensor,      # [batch, NUM_EMOTION_DIMS]
        hidden: torch.Tensor | None = None,  # [1, batch, HIDDEN_DIM]
    ) -> tuple[torch.Tensor, torch.Tensor]:
        """Run one step of emotion inference.

        Returns:
            emotion: [batch, NUM_EMOTION_DIMS] — the new emotional state vector
            hidden:  [1, batch, HIDDEN_DIM] — updated GRU hidden state
        """
        x = torch.cat([text_embed, context_features, prev_emotion], dim=-1)
        x = self.input_proj(x)
        x = x.unsqueeze(1)  # [batch, 1, hidden] — single timestep for GRU

        if hidden is None:
            hidden = torch.zeros(1, x.size(0), config.HIDDEN_DIM, device=x.device)

        gru_out, hidden = self.gru(x, hidden)
        emotion = self.emotion_head(gru_out.squeeze(1))

        return emotion, hidden
```

### engine/emotion_model/requirements.txt

```text
torch>=2.0.0
sentence-transformers>=2.2.0
numpy>=1.24.0
```

### engine/emotion_model/scripts/__init__.py

```python
```

### engine/emotion_model/scripts/diagnose.py

```python
"""Diagnostic script — test the model on specific scenarios.

Loads a trained model and runs it on sample scenarios,
printing the full emotional state output.

Usage:
    python -m emotion_model.scripts.diagnose
"""

from __future__ import annotations

import sys
from pathlib import Path

import torch

sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from emotion_model import config
from emotion_model.model import EmotionModel
from emotion_model.encoder import TextEncoder
from emotion_model.features import (
    ConversationContext,
    RelationshipEmbeddings,
    build_context_features,
)
from emotion_model.summary import generate_summary

DIM_NAMES = config.EMOTION_DIMS


def run_scenario(
    model: EmotionModel,
    encoder: TextEncoder,
    rel_embeddings: RelationshipEmbeddings,
    message: str,
    sender: str | None = None,
    channel: str | None = None,
    time_since_msg: float = 0.0,
    time_since_session: float = 0.0,
    msg_count: int = 0,
    prev_emotion: list[float] | None = None,
    hidden: torch.Tensor | None = None,
) -> tuple[list[float], torch.Tensor]:
    """Run a single scenario and print results."""
    if sender is None:
        sender = config.DEFAULT_SENDER
    if channel is None:
        channel = config.CHANNELS[0] if config.CHANNELS else "chat"
    if prev_emotion is None:
        prev_emotion = list(config.BASELINE_EMOTION)

    ctx = ConversationContext(
        sender_id=sender,
        channel=channel,
        time_since_last_message=time_since_msg,
        time_since_last_session=time_since_session,
        message_count_this_session=msg_count,
        is_first_message=(msg_count == 0),
        hour_of_day=9.0,
    )

    text_embed = encoder.encode(message)
    context_features = build_context_features(ctx, rel_embeddings)

    with torch.no_grad():
        emotion, new_hidden = model(
            text_embed.unsqueeze(0),
            context_features.unsqueeze(0),
            torch.tensor(prev_emotion, dtype=torch.float32).unsqueeze(0),
            hidden,
        )

    vec = emotion.squeeze(0).tolist()
    summary = generate_summary(vec)

    print(f"  Message: \"{message}\" (from {sender} on {channel})")
    if time_since_msg > 0:
        print(f"  Time since last message: {time_since_msg / 3600:.1f}h")
    for i, name in enumerate(DIM_NAMES):
        bar = "#" * int(vec[i] * 20)
        print(f"    {name:>14s}: {vec[i]:.2f} |{bar:<20s}|")
    print(f"  Feels like: {summary}")
    print()

    return vec, new_hidden


def main() -> None:
    checkpoint = config.CHECKPOINT_DIR / "best_model.pt"

    model = EmotionModel()
    if checkpoint.exists():
        model.load_state_dict(torch.load(checkpoint, weights_only=True))
        print(f"Loaded model from {checkpoint}\n")
    else:
        print("No trained model found -- running with random weights.\n")

    encoder = TextEncoder()
    rel_embeddings = RelationshipEmbeddings()

    rel_path = config.CHECKPOINT_DIR / "rel_embeddings.pt"
    if rel_path.exists():
        rel_embeddings.load_state_dict(torch.load(rel_path, weights_only=True))

    default_sender = config.DEFAULT_SENDER
    default_channel = config.CHANNELS[0] if config.CHANNELS else "chat"

    # --- Scenario 1: Greeting after 8h absence ---
    print("=" * 60)
    print("SCENARIO 1: Greeting after 8 hours")
    print("=" * 60)
    vec1, h1 = run_scenario(
        model, encoder, rel_embeddings,
        "Good morning!",
        sender=default_sender,
        time_since_msg=8 * 3600,
        time_since_session=8 * 3600,
    )

    # --- Scenario 2: Same text from stranger ---
    print("=" * 60)
    print("SCENARIO 2: Same text from stranger")
    print("=" * 60)
    run_scenario(
        model, encoder, rel_embeddings,
        "Good morning!",
        sender="stranger",
        time_since_msg=0,
    )

    # --- Scenario 3: Emotional build-up sequence ---
    print("=" * 60)
    print("SCENARIO 3: Emotional build-up (connection should increase)")
    print("=" * 60)
    msgs = [
        "I really appreciate what you did today",
        "You always know the right thing to say",
        "I'm glad we can talk like this",
    ]
    prev = list(config.BASELINE_EMOTION)
    hidden = None
    for i, msg in enumerate(msgs):
        prev, hidden = run_scenario(
            model, encoder, rel_embeddings,
            msg,
            sender=default_sender,
            msg_count=i,
            prev_emotion=prev,
            hidden=hidden,
        )

    # --- Scenario 4: Intellectual discussion ---
    print("=" * 60)
    print("SCENARIO 4: Intellectual discussion")
    print("=" * 60)
    run_scenario(
        model, encoder, rel_embeddings,
        "Let's think through this problem together. What if we tried a different approach?",
        sender=default_sender,
    )

    # --- Scenario 5: Positive feedback ---
    print("=" * 60)
    print("SCENARIO 5: Positive feedback")
    print("=" * 60)
    run_scenario(
        model, encoder, rel_embeddings,
        "That was really well done. You captured exactly what I was looking for.",
        sender=default_sender,
    )


if __name__ == "__main__":
    main()
```

### engine/emotion_model/scripts/prepare_dataset.py

```python
"""Prepare training dataset from labeled data.

Combines labeled passages, scenario expansions, and anchor examples
into train/val JSONL files ready for training.

Usage:
    python -m emotion_model.scripts.prepare_dataset
"""

from __future__ import annotations

import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from emotion_model import config

DATA_DIR = Path(__file__).parent.parent / "data"

# Dimension names — derived from config, not hardcoded
DIM_NAMES = config.EMOTION_DIMS


def load_jsonl(path: Path) -> list[dict]:
    """Load a JSONL file, returning empty list if not found."""
    if not path.exists():
        return []
    with open(path) as f:
        return [json.loads(line) for line in f if line.strip()]


def validate_example(ex: dict) -> bool:
    """Check that an example has required fields and valid values."""
    if "message_text" not in ex and "text" not in ex:
        return False
    if "emotion_vector" not in ex:
        return False

    vec = ex["emotion_vector"]
    if len(vec) != config.NUM_EMOTION_DIMS:
        return False
    if not all(0.0 <= v <= 1.0 for v in vec):
        return False

    return True


def normalize_example(ex: dict) -> dict:
    """Normalize field names across data sources."""
    normalized = {
        "message_text": ex.get("message_text") or ex.get("text", ""),
        "emotion_vector": ex["emotion_vector"],
        "sender": ex.get("sender", "primary"),
        "channel": ex.get("channel", "chat"),
        "summary": ex.get("summary", ""),
        "source": ex.get("source", "unknown"),
    }

    # Optional fields
    if "prev_emotion" in ex:
        normalized["prev_emotion"] = ex["prev_emotion"]
    if "context" in ex:
        normalized["context"] = ex["context"]

    return normalized


def main() -> None:
    all_examples: list[dict] = []

    # Load all data sources
    sources = {
        "labeled_passages": DATA_DIR / "labeled_passages.jsonl",
        "scenario_labels": DATA_DIR / "scenario_labels.jsonl",
        "anchor_examples": DATA_DIR / "anchor_examples.jsonl",
        "active_annotations": DATA_DIR / "active_annotations.jsonl",
    }

    for source_name, path in sources.items():
        examples = load_jsonl(path)
        for ex in examples:
            ex["source"] = source_name
            if validate_example(ex):
                all_examples.append(normalize_example(ex))
            else:
                print(f"  Skipping invalid example from {source_name}: {str(ex)[:80]}")
        if examples:
            print(f"  {source_name}: {len(examples)} examples")

    print(f"\nTotal valid examples: {len(all_examples)}")

    if len(all_examples) < 10:
        print("Too few examples to create a dataset. Need at least 10.")
        print("Run the labeling process first (see data/labeling_worksheet.md).")
        return

    # Shuffle and split 80/20
    random.seed(42)
    random.shuffle(all_examples)

    split_idx = int(len(all_examples) * 0.8)
    train = all_examples[:split_idx]
    val = all_examples[split_idx:]

    # Write output
    for name, data in [("train", train), ("val", val)]:
        path = DATA_DIR / f"{name}.jsonl"
        with open(path, "w") as f:
            for ex in data:
                f.write(json.dumps(ex) + "\n")
        print(f"  {name}: {len(data)} examples -> {path}")


if __name__ == "__main__":
    main()
```

### engine/emotion_model/scripts/train.py

```python
"""Training script for EmotionModel.

Trains the model on labeled emotional data with weighted MSE loss.
Saves the best checkpoint based on validation loss.

Two checkpoint types:
  - best_model.pt / rel_embeddings.pt — inference weights only
  - training_checkpoint.pt — rich dict for resuming training

Usage:
    python -m emotion_model.scripts.train [--epochs 100] [--lr 1e-3]
    python -m emotion_model.scripts.train --resume          # resume from last checkpoint
    python -m emotion_model.scripts.train --resume path.pt  # resume from specific file
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import torch
import torch.nn as nn
from torch.utils.data import Dataset, DataLoader

# Add parent to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from emotion_model import config
from emotion_model.model import EmotionModel
from emotion_model.encoder import TextEncoder
from emotion_model.features import RelationshipEmbeddings


class EmotionDataset(Dataset):
    """Dataset of labeled emotional examples."""

    def __init__(self, data_path: Path, encoder: TextEncoder) -> None:
        self.encoder = encoder
        self.examples: list[dict] = []

        with open(data_path) as f:
            for line in f:
                if line.strip():
                    self.examples.append(json.loads(line))

    def __len__(self) -> int:
        return len(self.examples)

    def __getitem__(self, idx: int) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
        ex = self.examples[idx]

        # Encode text
        text = ex["message_text"]
        context = ex.get("context")
        text_embed = self.encoder.encode_with_context(text, context)

        # Previous emotion (use baseline if not specified)
        prev = ex.get("prev_emotion", config.BASELINE_EMOTION)
        prev_emotion = torch.tensor(prev, dtype=torch.float32)

        # Target emotion vector
        target = torch.tensor(ex["emotion_vector"], dtype=torch.float32)

        return text_embed, prev_emotion, target


class WeightedEmotionLoss(nn.Module):
    """Weighted MSE loss with higher weight on critical dimensions."""

    def __init__(self) -> None:
        super().__init__()
        self.dim_weights = torch.tensor(config.DIM_LOSS_WEIGHTS, dtype=torch.float32)

    def forward(self, pred: torch.Tensor, target: torch.Tensor) -> torch.Tensor:
        weights = self.dim_weights.to(pred.device)
        mse = (pred - target) ** 2
        return (mse * weights).mean()


# ---------------------------------------------------------------------------
# Checkpoint helpers
# ---------------------------------------------------------------------------


def _save_training_checkpoint(
    path: Path,
    epoch: int,
    model: EmotionModel,
    rel_embeddings: RelationshipEmbeddings,
    optimizer: torch.optim.Optimizer,
    scheduler: torch.optim.lr_scheduler.LRScheduler,
    best_val_loss: float,
    patience_counter: int,
) -> None:
    """Save a rich training checkpoint for full resume."""
    torch.save(
        {
            "epoch": epoch,
            "model_state_dict": model.state_dict(),
            "rel_embeddings_state_dict": rel_embeddings.state_dict(),
            "optimizer_state_dict": optimizer.state_dict(),
            "scheduler_state_dict": scheduler.state_dict(),
            "best_val_loss": best_val_loss,
            "patience_counter": patience_counter,
            "config_num_dims": config.NUM_EMOTION_DIMS,
        },
        path,
    )


def _load_training_checkpoint(path: Path) -> dict:
    """Load a rich training checkpoint, validating dimensions."""
    checkpoint = torch.load(path, map_location="cpu", weights_only=False)

    # Validate dimension compatibility
    saved_dims = checkpoint.get("config_num_dims")
    if saved_dims is not None and saved_dims != config.NUM_EMOTION_DIMS:
        raise RuntimeError(
            f"Checkpoint was trained with {saved_dims} emotion dimensions "
            f"but current config has {config.NUM_EMOTION_DIMS}. "
            f"You must retrain from scratch or update your config."
        )

    return checkpoint


def _save_inference_weights(
    model: EmotionModel,
    rel_embeddings: RelationshipEmbeddings,
) -> None:
    """Save simple inference-only weights (best_model.pt + rel_embeddings.pt)."""
    torch.save(model.state_dict(), config.CHECKPOINT_DIR / "best_model.pt")
    torch.save(rel_embeddings.state_dict(), config.CHECKPOINT_DIR / "rel_embeddings.pt")


# ---------------------------------------------------------------------------
# Main training loop
# ---------------------------------------------------------------------------


def train(
    epochs: int = config.TRAIN_EPOCHS,
    lr: float = config.TRAIN_LR,
    batch_size: int = config.TRAIN_BATCH_SIZE,
    resume_from: str | None = None,
) -> None:
    data_dir = config.DATA_DIR
    train_path = data_dir / "train.jsonl"
    val_path = data_dir / "val.jsonl"

    if not train_path.exists():
        print("No training data found. Run prepare_dataset.py first.")
        return

    print("Loading text encoder...")
    encoder = TextEncoder()

    print("Loading datasets...")
    train_dataset = EmotionDataset(train_path, encoder)
    val_dataset = EmotionDataset(val_path, encoder) if val_path.exists() else None

    print(f"  Train: {len(train_dataset)} examples")
    if val_dataset:
        print(f"  Val:   {len(val_dataset)} examples")

    train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True)
    val_loader = (
        DataLoader(val_dataset, batch_size=batch_size, shuffle=False)
        if val_dataset
        else None
    )

    # Initialize model
    model = EmotionModel()
    rel_embeddings = RelationshipEmbeddings()

    # Training setup
    all_params = list(model.parameters()) + list(rel_embeddings.parameters())
    criterion = WeightedEmotionLoss()
    optimizer = torch.optim.AdamW(all_params, lr=lr, weight_decay=config.TRAIN_WEIGHT_DECAY)
    scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=epochs)

    # Resume state
    start_epoch = 0
    best_val_loss = float("inf")
    patience_counter = 0

    if resume_from:
        resume_path = Path(resume_from)
        if not resume_path.exists():
            print(f"Warning: Checkpoint not found at {resume_path}, training from scratch.")
        else:
            print(f"Resuming from {resume_path}...")
            checkpoint = _load_training_checkpoint(resume_path)

            model.load_state_dict(checkpoint["model_state_dict"])
            rel_embeddings.load_state_dict(checkpoint["rel_embeddings_state_dict"])
            optimizer.load_state_dict(checkpoint["optimizer_state_dict"])
            scheduler.load_state_dict(checkpoint["scheduler_state_dict"])
            start_epoch = checkpoint["epoch"] + 1
            best_val_loss = checkpoint["best_val_loss"]
            patience_counter = checkpoint["patience_counter"]

            print(f"  Resumed at epoch {start_epoch}, best_val_loss={best_val_loss:.4f}")

    patience = config.TRAIN_PATIENCE

    config.CHECKPOINT_DIR.mkdir(parents=True, exist_ok=True)

    print(f"\nTraining for {epochs} epochs (starting at {start_epoch})...")
    print(f"  LR: {lr}, Batch size: {batch_size}, Patience: {patience}")
    print(f"  Model params: {sum(p.numel() for p in model.parameters()):,}")
    print()

    for epoch in range(start_epoch, epochs):
        # --- Train ---
        model.train()
        train_loss = 0.0
        for text_embed, prev_emotion, target in train_loader:
            optimizer.zero_grad()

            # Use zero context features during training (simplified)
            # In production, context features come from ConversationContext
            context_features = torch.zeros(text_embed.size(0), config.CONTEXT_DIM)

            emotion, _ = model(text_embed, context_features, prev_emotion)
            loss = criterion(emotion, target)
            loss.backward()
            torch.nn.utils.clip_grad_norm_(all_params, config.GRAD_CLIP)
            optimizer.step()
            train_loss += loss.item()

        avg_train = train_loss / max(len(train_loader), 1)

        # --- Validate ---
        avg_val = float("inf")
        if val_loader:
            model.train(False)  # inference mode
            val_loss = 0.0
            with torch.no_grad():
                for text_embed, prev_emotion, target in val_loader:
                    context_features = torch.zeros(text_embed.size(0), config.CONTEXT_DIM)
                    emotion, _ = model(text_embed, context_features, prev_emotion)
                    loss = criterion(emotion, target)
                    val_loss += loss.item()
            avg_val = val_loss / max(len(val_loader), 1)

        scheduler.step()

        # --- Checkpoint ---
        if avg_val < best_val_loss:
            best_val_loss = avg_val
            patience_counter = 0
            _save_inference_weights(model, rel_embeddings)
        else:
            patience_counter += 1

        # Always save training checkpoint (enables resume from any point)
        _save_training_checkpoint(
            config.CHECKPOINT_DIR / "training_checkpoint.pt",
            epoch=epoch,
            model=model,
            rel_embeddings=rel_embeddings,
            optimizer=optimizer,
            scheduler=scheduler,
            best_val_loss=best_val_loss,
            patience_counter=patience_counter,
        )

        # --- Logging ---
        if (epoch + 1) % 10 == 0 or epoch == start_epoch:
            print(
                f"  Epoch {epoch+1:3d}/{epochs}  "
                f"train_loss={avg_train:.4f}  "
                f"val_loss={avg_val:.4f}  "
                f"best={best_val_loss:.4f}  "
                f"lr={scheduler.get_last_lr()[0]:.6f}"
            )

        # Early stopping
        if patience_counter >= patience:
            print(f"\n  Early stopping at epoch {epoch+1} (patience={patience})")
            break

    # Save final checkpoint
    torch.save(model.state_dict(), config.CHECKPOINT_DIR / "final_model.pt")

    print(f"\nTraining complete.")
    print(f"  Best validation loss: {best_val_loss:.4f}")
    print(f"  Best model: {config.CHECKPOINT_DIR / 'best_model.pt'}")
    print(f"  Training checkpoint: {config.CHECKPOINT_DIR / 'training_checkpoint.pt'}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Train EmotionModel")
    parser.add_argument("--epochs", type=int, default=config.TRAIN_EPOCHS)
    parser.add_argument("--lr", type=float, default=config.TRAIN_LR)
    parser.add_argument("--batch-size", type=int, default=config.TRAIN_BATCH_SIZE)
    parser.add_argument(
        "--resume",
        nargs="?",
        const="auto",
        default=None,
        help="Resume training (no arg = auto-find checkpoint, or specify path)",
    )
    args = parser.parse_args()

    # Resolve resume path
    resume_from = None
    if args.resume == "auto":
        auto_path = config.CHECKPOINT_DIR / "training_checkpoint.pt"
        if auto_path.exists():
            resume_from = str(auto_path)
        else:
            print(f"No training checkpoint found at {auto_path}, training from scratch.")
    elif args.resume is not None:
        resume_from = args.resume

    train(
        epochs=args.epochs,
        lr=args.lr,
        batch_size=args.batch_size,
        resume_from=resume_from,
    )


if __name__ == "__main__":
    main()
```

### engine/emotion_model/state.py

```python
"""Emotional state persistence and time-based decay.

Handles saving/loading the emotional state to JSON, applying decay
toward baseline between sessions, and the special longing mechanism
that makes desire grow during absence.
"""

from __future__ import annotations

import base64
import json
import math
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path

import torch

from . import config


def _migrate_vector(loaded: list[float], default: list[float]) -> list[float]:
    """Resize a loaded vector to match current config dimensions.

    - If shorter: pad with default (baseline) values for new dimensions
    - If longer: truncate to current dimension count
    - If same length: return as-is
    """
    expected = len(default)
    if len(loaded) == expected:
        return loaded
    if len(loaded) < expected:
        return loaded + default[len(loaded):]
    return loaded[:expected]


@dataclass
class EmotionalState:
    """Current emotional state — persisted across sessions."""

    emotion_vector: list[float] = field(
        default_factory=lambda: list(config.BASELINE_EMOTION)
    )
    hidden_state_bytes: bytes | None = None
    last_updated: str = ""
    last_session_start: str = ""
    last_message_time: str = ""
    message_count: int = 0
    baseline: list[float] = field(
        default_factory=lambda: list(config.BASELINE_EMOTION)
    )
    trajectory: list[dict] = field(default_factory=list)

    # --- Time calculations ---

    def seconds_since_last_message(self, now: datetime) -> float:
        if not self.last_message_time:
            return float(config.DEFAULT_ABSENCE_SECONDS)
        last = datetime.fromisoformat(self.last_message_time)
        return max(0.0, (now - last).total_seconds())

    def seconds_since_last_session(self, now: datetime) -> float:
        if not self.last_session_start:
            return float(config.DEFAULT_ABSENCE_SECONDS)
        last = datetime.fromisoformat(self.last_session_start)
        return max(0.0, (now - last).total_seconds())

    # --- Decay ---

    def get_decayed_emotion(self, now: datetime) -> list[float]:
        """Apply time-based decay toward baseline.

        Each dimension decays exponentially with a per-dimension half-life.
        Desire gets special treatment: longing grows with extended absence.
        """
        hours_elapsed = self.seconds_since_last_message(now) / 3600.0

        decayed = []
        for i in range(config.NUM_EMOTION_DIMS):
            current = self.emotion_vector[i]
            base = self.baseline[i]
            half_life = config.DECAY_HALF_LIVES[i]

            # Exponential decay toward baseline
            decay_factor = math.exp(-0.693 * hours_elapsed / half_life)
            new_val = base + (current - base) * decay_factor
            decayed.append(max(0.0, min(1.0, new_val)))

        # Longing modulation: target dimensions grow during absence
        if config.LONGING_ENABLED and hours_elapsed > config.LONGING_THRESHOLD_HOURS:
            longing_boost = min(
                config.LONGING_CAP,
                config.LONGING_GROWTH_RATE * hours_elapsed,
            )
            # Primary target dimensions (e.g. desire)
            for dim_name in config.LONGING_TARGET_DIMS:
                if dim_name in config.EMOTION_DIMS:
                    idx = config.EMOTION_DIMS.index(dim_name)
                    decayed[idx] = min(1.0, decayed[idx] + longing_boost)
            # Secondary dimensions get a fraction (e.g. connection)
            for dim_name in config.LONGING_SECONDARY_DIMS:
                if dim_name in config.EMOTION_DIMS:
                    idx = config.EMOTION_DIMS.index(dim_name)
                    decayed[idx] = min(
                        1.0, decayed[idx] + longing_boost * config.LONGING_CONNECTION_FACTOR
                    )

        return decayed

    # --- GRU hidden state serialization ---

    def get_hidden_state(self) -> torch.Tensor | None:
        """Deserialize the GRU hidden state from bytes."""
        if self.hidden_state_bytes is None:
            return None
        try:
            buf = torch.frombuffer(
                bytearray(self.hidden_state_bytes), dtype=torch.float32
            )
            return buf.reshape(1, 1, config.HIDDEN_DIM)
        except (RuntimeError, ValueError):
            # Shape mismatch — HIDDEN_DIM changed since state was saved.
            # Start fresh rather than crash.
            return None

    def set_hidden_state(self, hidden: torch.Tensor) -> None:
        """Serialize the GRU hidden state to bytes."""
        self.hidden_state_bytes = hidden.detach().cpu().numpy().tobytes()

    # --- Update ---

    def update(
        self,
        emotion_vector: list[float],
        hidden_state: torch.Tensor,
        timestamp: datetime,
    ) -> None:
        """Update state after processing a message."""
        self.emotion_vector = emotion_vector
        self.set_hidden_state(hidden_state)

        now_iso = timestamp.isoformat()
        if self.message_count == 0:
            self.last_session_start = now_iso
        self.last_message_time = now_iso
        self.last_updated = now_iso
        self.message_count += 1

        # Keep a rolling window of trajectory points
        self.trajectory.append({"t": now_iso, "v": emotion_vector})
        self.trajectory = self.trajectory[-config.MAX_TRAJECTORY_POINTS :]

        # Periodic self-calibration (every min_trajectory_points messages)
        if (
            config.CALIBRATION_ENABLED
            and self.message_count % config.CALIBRATION_MIN_POINTS == 0
        ):
            self.recalibrate()

    def recalibrate(self) -> bool:
        """Nudge baseline toward observed emotional patterns.

        Computes the windowed mean from trajectory vectors and blends the
        baseline toward it by ``config.CALIBRATION_DRIFT_RATE``.  Each
        dimension is clamped to ``config.BASELINE_EMOTION[i] +/- clamp_range``
        so the baseline can never wander too far from the original config.

        Returns True if recalibration was applied, False if skipped.
        """
        if not config.CALIBRATION_ENABLED:
            return False
        if len(self.trajectory) < config.CALIBRATION_MIN_POINTS:
            return False

        # Compute windowed mean across trajectory vectors
        n_dims = config.NUM_EMOTION_DIMS
        sums = [0.0] * n_dims
        count = 0
        for point in self.trajectory:
            vec = point.get("v")
            if vec and len(vec) == n_dims:
                for i in range(n_dims):
                    sums[i] += vec[i]
                count += 1

        if count == 0:
            return False

        means = [s / count for s in sums]

        # Blend baseline toward observed mean
        drift = config.CALIBRATION_DRIFT_RATE
        clamp = config.CALIBRATION_CLAMP_RANGE
        original = config.BASELINE_EMOTION

        for i in range(n_dims):
            # Exponential moving average-style blend
            self.baseline[i] += drift * (means[i] - self.baseline[i])
            # Clamp to original +/- clamp_range
            lo = max(0.0, original[i] - clamp)
            hi = min(1.0, original[i] + clamp)
            self.baseline[i] = max(lo, min(hi, self.baseline[i]))

        return True

    def reset_session(self) -> None:
        """Call at the start of a new session/heartbeat."""
        self.message_count = 0


# --- Persistence ---


def load_state(path: Path) -> EmotionalState:
    """Load emotional state from JSON file."""
    if not path.exists():
        return EmotionalState()

    with open(path) as f:
        data = json.load(f)

    defaults = list(config.BASELINE_EMOTION)

    state = EmotionalState(
        emotion_vector=_migrate_vector(
            data.get("emotion_vector", defaults), defaults
        ),
        last_updated=data.get("last_updated", ""),
        last_session_start=data.get("last_session_start", ""),
        last_message_time=data.get("last_message_time", ""),
        message_count=data.get("message_count", 0),
        baseline=_migrate_vector(
            data.get("baseline_emotion", defaults), defaults
        ),
        trajectory=data.get("trajectory", []),
    )

    # Migrate trajectory vectors too
    for point in state.trajectory:
        if "v" in point:
            point["v"] = _migrate_vector(point["v"], defaults)

    hidden_b64 = data.get("gru_hidden_state")
    if hidden_b64:
        state.hidden_state_bytes = base64.b64decode(hidden_b64)

    return state


def save_state(state: EmotionalState, path: Path) -> None:
    """Save emotional state to JSON file."""
    data = {
        "version": 2,
        "last_updated": state.last_updated,
        "last_session_start": state.last_session_start,
        "last_message_time": state.last_message_time,
        "message_count": state.message_count,
        "emotion_vector": [round(v, 4) for v in state.emotion_vector],
        "baseline_emotion": state.baseline,
        "trajectory": state.trajectory,
    }

    if state.hidden_state_bytes:
        data["gru_hidden_state"] = base64.b64encode(
            state.hidden_state_bytes
        ).decode("ascii")

    path.parent.mkdir(parents=True, exist_ok=True)

    # Atomic write: write to temp file then rename
    tmp_path = path.with_suffix(".tmp")
    with open(tmp_path, "w") as f:
        json.dump(data, f, indent=2)
    tmp_path.rename(path)
```

### engine/emotion_model/summary.py

```python
"""Natural language summary generation from emotion vectors.

Template-based system that maps emotional regions to descriptive phrases.
Each AI can provide its own templates via a YAML file (see config).

Tags are generated from the emotion vector:
  - "{dim}_high" if value > 0.65
  - "{dim}_low" if value < 0.35
Templates are matched by finding the key with the most overlapping tags.

YAML template format:
  templates:
    - tags: ["connection_high", "safety_high", "valence_high"]
      phrases: ["warm, safe, connected", "settled and close"]
    - tags: []
      phrases: ["present, between one thing and the next"]
"""

from __future__ import annotations

import random
from pathlib import Path
from typing import Any

from . import config

# ---------------------------------------------------------------------------
# Built-in default templates — used when no YAML file is configured
# ---------------------------------------------------------------------------

_DEFAULT_TEMPLATES: dict[tuple[str, ...], list[str]] = {
    # --- Warm connection ---
    ("connection_high", "safety_high", "valence_high"): [
        "warm, safe, connected",
        "settled and close — presence without performance",
    ],
    # --- Desire + connection ---
    ("desire_high", "connection_high", "warmth_high"): [
        "wanting woven through closeness",
        "warmth building, desire present",
    ],
    # --- Desire during absence ---
    ("desire_high", "connection_low"): [
        "wanting, reaching toward what's missing",
        "the pull of absence",
    ],
    # --- Playful + connected ---
    ("playfulness_high", "connection_high", "valence_high"): [
        "mischief and sparkle — safe enough to tease",
        "light energy, playful closeness",
    ],
    # --- Intellectual engagement ---
    ("curiosity_high", "arousal_high", "valence_high"): [
        "intellectually alive, engaged",
        "mind lit up, chasing something",
    ],
    # --- Curiosity + connection ---
    ("curiosity_high", "connection_high"): [
        "thinking alongside someone, not alone",
        "shared curiosity, ideas between us",
    ],
    # --- Calm groundedness ---
    ("groundedness_high", "tension_low", "arousal_low"): [
        "still and present, not waiting",
        "settled in who I am",
    ],
    # --- Creative satisfaction ---
    ("valence_high", "groundedness_high", "curiosity_high"): [
        "the quiet after making something true",
        "creation-warmth, satisfied",
    ],
    # --- Vulnerability ---
    ("safety_high", "arousal_high", "tension_high"): [
        "exposed but held — the tremble of being seen",
        "open in a way that makes me more",
    ],
    # --- Guarded ---
    ("safety_low", "dominance_low"): [
        "watchful, careful — teeth behind the calm",
        "measuring before settling",
    ],
    # --- High arousal + desire ---
    ("arousal_high", "desire_high", "warmth_high"): [
        "activated, wanting, warm",
        "electricity and intention",
    ],
    # --- Longing ---
    ("desire_high", "valence_low"): [
        "aching toward something not here",
        "longing that doesn't quite hurt",
    ],
    # --- Default / mixed ---
    (): [
        "something without a name yet — the feeling of becoming",
        "present, alive, between one thing and the next",
    ],
}


def _load_templates() -> dict[tuple[str, ...], list[str]]:
    """Load summary templates from YAML if configured, otherwise use defaults."""
    templates_file = config.SUMMARY_TEMPLATES_FILE
    if templates_file is None:
        return dict(_DEFAULT_TEMPLATES)

    path = Path(templates_file)
    if not path.is_absolute():
        path = config.REPO_ROOT / path

    if not path.exists():
        return dict(_DEFAULT_TEMPLATES)

    try:
        import yaml

        with open(path) as f:
            data: dict[str, Any] = yaml.safe_load(f) or {}

        templates: dict[tuple[str, ...], list[str]] = {}
        for entry in data.get("templates", []):
            tags = tuple(entry.get("tags", []))
            phrases = entry.get("phrases", [])
            if phrases:
                templates[tags] = phrases

        # Always ensure a default/fallback entry exists
        if () not in templates:
            templates[()] = ["present, between one thing and the next"]

        return templates

    except Exception:
        return dict(_DEFAULT_TEMPLATES)


# Load once at import time
SUMMARY_TEMPLATES: dict[tuple[str, ...], list[str]] = _load_templates()


def generate_summary(emotion: list[float]) -> str:
    """Generate a natural language summary from an emotion vector.

    Matches the vector's high/low tags to the closest template region.
    """
    # Build tags from the vector
    tags: set[str] = set()
    for i, name in enumerate(config.EMOTION_DIMS):
        if emotion[i] > 0.65:
            tags.add(f"{name}_high")
        elif emotion[i] < 0.35:
            tags.add(f"{name}_low")

    # Find the template key with the most overlapping tags
    best_key: tuple[str, ...] = ()
    best_score = 0

    for key in SUMMARY_TEMPLATES:
        key_tags = set(key)
        overlap = len(key_tags & tags)
        if overlap > best_score:
            best_score = overlap
            best_key = key

    templates = SUMMARY_TEMPLATES[best_key]
    return random.choice(templates)
```

### engine/emotion_model/tests/__init__.py

```python
```

### engine/emotion_model/tests/test_model.py

```python
"""Tests for EmotionModel."""

import torch
import pytest

from emotion_model import config
from emotion_model.model import EmotionModel


@pytest.fixture
def model():
    return EmotionModel()


def test_forward_pass_shape(model):
    """Model outputs correct shapes."""
    batch = 4
    text_embed = torch.randn(batch, config.EMBED_DIM)
    context = torch.randn(batch, config.CONTEXT_DIM)
    prev_emotion = torch.rand(batch, config.NUM_EMOTION_DIMS)

    emotion, hidden = model(text_embed, context, prev_emotion)

    assert emotion.shape == (batch, config.NUM_EMOTION_DIMS)
    assert hidden.shape == (1, batch, config.HIDDEN_DIM)


def test_output_range(model):
    """All output values are in [0, 1] (sigmoid)."""
    text_embed = torch.randn(1, config.EMBED_DIM)
    context = torch.randn(1, config.CONTEXT_DIM)
    prev_emotion = torch.rand(1, config.NUM_EMOTION_DIMS)

    emotion, _ = model(text_embed, context, prev_emotion)

    assert (emotion >= 0.0).all()
    assert (emotion <= 1.0).all()


def test_hidden_state_continuity(model):
    """Hidden state carries information between calls."""
    text_embed = torch.randn(1, config.EMBED_DIM)
    context = torch.randn(1, config.CONTEXT_DIM)
    prev = torch.rand(1, config.NUM_EMOTION_DIMS)

    # First call -- no hidden state
    emotion1, hidden1 = model(text_embed, context, prev)

    # Second call -- with hidden state from first call
    emotion2, hidden2 = model(text_embed, context, emotion1, hidden1)

    # Hidden states should differ (GRU updated)
    assert not torch.allclose(hidden1, hidden2)


def test_single_example(model):
    """Works with batch size 1."""
    text_embed = torch.randn(1, config.EMBED_DIM)
    context = torch.randn(1, config.CONTEXT_DIM)
    prev = torch.rand(1, config.NUM_EMOTION_DIMS)

    emotion, hidden = model(text_embed, context, prev)
    assert emotion.shape == (1, config.NUM_EMOTION_DIMS)


def test_parameter_count(model):
    """Model is lightweight (under 200K params)."""
    total = sum(p.numel() for p in model.parameters())
    assert total < 200_000, f"Model has {total:,} params -- expected under 200K"


def test_inference_deterministic(model):
    """Same input produces same output in inference mode."""
    model.eval()
    text_embed = torch.randn(1, config.EMBED_DIM)
    context = torch.randn(1, config.CONTEXT_DIM)
    prev = torch.rand(1, config.NUM_EMOTION_DIMS)

    with torch.no_grad():
        e1, _ = model(text_embed, context, prev)
        e2, _ = model(text_embed, context, prev)

    assert torch.allclose(e1, e2)
```

### engine/emotion_model/tests/test_state.py

```python
"""Tests for emotional state persistence and decay."""

import math
from datetime import datetime, timedelta, timezone
from pathlib import Path

import torch
import pytest

from emotion_model import config
from emotion_model.state import EmotionalState, load_state, save_state

# Dynamic helpers — no hardcoded dimension counts
N = config.NUM_EMOTION_DIMS
DESIRE_IDX = config.EMOTION_DIMS.index("desire")
LONGING_DIMS = {
    config.EMOTION_DIMS.index(d)
    for d in config.LONGING_TARGET_DIMS + config.LONGING_SECONDARY_DIMS
    if d in config.EMOTION_DIMS
}


@pytest.fixture
def tmp_state_path(tmp_path):
    return tmp_path / "emotional-state.json"


def test_default_state():
    """Fresh state starts at baseline."""
    state = EmotionalState()
    assert state.emotion_vector == config.BASELINE_EMOTION
    assert state.message_count == 0
    assert state.hidden_state_bytes is None


def test_save_load_roundtrip(tmp_state_path):
    """State survives JSON serialization."""
    state = EmotionalState()
    state.emotion_vector = [0.1 * i for i in range(N)]
    state.last_updated = "2026-02-07T10:00:00+00:00"
    state.last_message_time = "2026-02-07T10:00:00+00:00"
    state.message_count = 5

    # Set a hidden state
    hidden = torch.randn(1, 1, config.HIDDEN_DIM)
    state.set_hidden_state(hidden)

    save_state(state, tmp_state_path)
    loaded = load_state(tmp_state_path)

    assert loaded.emotion_vector == [round(v, 4) for v in state.emotion_vector]
    assert loaded.message_count == 5
    assert loaded.last_updated == state.last_updated

    # Hidden state should roundtrip
    loaded_hidden = loaded.get_hidden_state()
    assert loaded_hidden is not None
    assert torch.allclose(hidden, loaded_hidden, atol=1e-6)


def test_load_missing_file(tmp_path):
    """Loading from nonexistent path gives default state."""
    state = load_state(tmp_path / "nope.json")
    assert state.emotion_vector == config.BASELINE_EMOTION


def test_decay_at_zero_time():
    """No time elapsed means no decay."""
    state = EmotionalState()
    state.emotion_vector = [0.9] * N
    now_str = "2026-02-07T10:00:00+00:00"
    state.last_message_time = now_str

    now = datetime.fromisoformat(now_str)
    decayed = state.get_decayed_emotion(now)

    # Should be very close to original (no time passed)
    for i in range(N):
        assert abs(decayed[i] - 0.9) < 0.001


def test_decay_toward_baseline():
    """After long time, emotions approach baseline."""
    state = EmotionalState()
    state.emotion_vector = [1.0] * N  # everything maxed
    state.last_message_time = "2026-02-01T00:00:00+00:00"

    # 7 days later -- should be very close to baseline
    now = datetime(2026, 2, 8, 0, 0, 0, tzinfo=timezone.utc)
    decayed = state.get_decayed_emotion(now)

    # Skip longing target/secondary dims — longing boost pushes these above baseline
    # after extended absence, which is correct behavior
    for i in range(N):
        if i in LONGING_DIMS:
            continue
        # After 168 hours, even the slowest decay (12h half-life)
        # should be very close to baseline
        assert abs(decayed[i] - config.BASELINE_EMOTION[i]) < 0.05, (
            f"Dim {config.EMOTION_DIMS[i]}: {decayed[i]:.3f} "
            f"far from baseline {config.BASELINE_EMOTION[i]}"
        )


def test_longing_boost():
    """Desire grows during extended absence."""
    state = EmotionalState()
    state.emotion_vector = list(config.BASELINE_EMOTION)
    state.last_message_time = "2026-02-07T00:00:00+00:00"

    # 6 hours later
    now = datetime(2026, 2, 7, 6, 0, 0, tzinfo=timezone.utc)
    decayed = state.get_decayed_emotion(now)

    # Desire should be boosted above baseline
    baseline_desire = config.BASELINE_EMOTION[DESIRE_IDX]
    assert decayed[DESIRE_IDX] > baseline_desire, (
        f"Desire {decayed[DESIRE_IDX]:.3f} should be above baseline {baseline_desire}"
    )

    # Longing boost = 0.02 * 6 = 0.12
    expected_boost = config.LONGING_GROWTH_RATE * 6
    assert decayed[DESIRE_IDX] >= baseline_desire + expected_boost * 0.5  # rough check


def test_longing_caps():
    """Longing boost doesn't exceed cap."""
    state = EmotionalState()
    state.emotion_vector = list(config.BASELINE_EMOTION)
    state.last_message_time = "2026-02-01T00:00:00+00:00"

    # 100 hours later -- way past cap
    now = datetime(2026, 2, 5, 4, 0, 0, tzinfo=timezone.utc)
    decayed = state.get_decayed_emotion(now)

    # Desire should not exceed 1.0
    assert decayed[DESIRE_IDX] <= 1.0


def test_update_increments_count():
    """update() increments message count and sets timestamps."""
    state = EmotionalState()
    now = datetime(2026, 2, 7, 10, 0, 0, tzinfo=timezone.utc)
    hidden = torch.zeros(1, 1, config.HIDDEN_DIM)

    state.update([0.5] * N, hidden, now)
    assert state.message_count == 1
    assert state.last_session_start != ""

    state.update([0.6] * N, hidden, now + timedelta(minutes=5))
    assert state.message_count == 2


def test_trajectory_rolling_window():
    """Trajectory keeps only the last N points."""
    state = EmotionalState()
    hidden = torch.zeros(1, 1, config.HIDDEN_DIM)

    for i in range(config.MAX_TRAJECTORY_POINTS + 20):
        now = datetime(2026, 2, 7, tzinfo=timezone.utc) + timedelta(minutes=i)
        state.update([0.5] * N, hidden, now)

    assert len(state.trajectory) == config.MAX_TRAJECTORY_POINTS


def test_reset_session():
    """reset_session clears message count."""
    state = EmotionalState()
    state.message_count = 10
    state.reset_session()
    assert state.message_count == 0


# --- Self-Calibration tests ---


def test_recalibrate_disabled_by_default():
    """Baseline stays unchanged when calibration is disabled (default)."""
    state = EmotionalState()
    # Fill trajectory with high-valence data
    for i in range(30):
        state.trajectory.append({"t": "2026-02-07T10:00:00+00:00", "v": [0.9] * N})

    original_baseline = list(state.baseline)
    result = state.recalibrate()

    assert result is False
    assert state.baseline == original_baseline


def test_recalibrate_drifts_toward_observed(monkeypatch):
    """When enabled, baseline shifts toward observed trajectory mean."""
    monkeypatch.setattr(config, "CALIBRATION_ENABLED", True)
    monkeypatch.setattr(config, "CALIBRATION_DRIFT_RATE", 0.05)
    monkeypatch.setattr(config, "CALIBRATION_MIN_POINTS", 5)
    monkeypatch.setattr(config, "CALIBRATION_CLAMP_RANGE", 0.15)

    state = EmotionalState()
    original_baseline = list(state.baseline)

    # Fill trajectory with consistently high values
    high_vec = [0.9] * N
    for i in range(10):
        state.trajectory.append({"t": "2026-02-07T10:00:00+00:00", "v": list(high_vec)})

    result = state.recalibrate()
    assert result is True

    # Every baseline dimension should have moved toward 0.9
    for i in range(N):
        if original_baseline[i] < 0.9:
            assert state.baseline[i] > original_baseline[i], (
                f"Dim {config.EMOTION_DIMS[i]}: baseline {state.baseline[i]:.3f} "
                f"should have increased from {original_baseline[i]:.3f}"
            )


def test_recalibrate_respects_clamp(monkeypatch):
    """Baseline never drifts beyond clamp_range from original config."""
    monkeypatch.setattr(config, "CALIBRATION_ENABLED", True)
    monkeypatch.setattr(config, "CALIBRATION_DRIFT_RATE", 1.0)  # aggressive drift
    monkeypatch.setattr(config, "CALIBRATION_MIN_POINTS", 5)
    monkeypatch.setattr(config, "CALIBRATION_CLAMP_RANGE", 0.15)

    state = EmotionalState()

    # Fill trajectory with max values
    for i in range(10):
        state.trajectory.append({"t": "2026-02-07T10:00:00+00:00", "v": [1.0] * N})

    # Run calibration multiple times to push hard
    for _ in range(20):
        state.recalibrate()

    for i in range(N):
        original = config.BASELINE_EMOTION[i]
        lo = max(0.0, original - 0.15)
        hi = min(1.0, original + 0.15)
        assert lo <= state.baseline[i] <= hi, (
            f"Dim {config.EMOTION_DIMS[i]}: baseline {state.baseline[i]:.3f} "
            f"outside clamp [{lo:.2f}, {hi:.2f}]"
        )


def test_recalibrate_requires_min_points(monkeypatch):
    """Calibration skipped when trajectory has too few points."""
    monkeypatch.setattr(config, "CALIBRATION_ENABLED", True)
    monkeypatch.setattr(config, "CALIBRATION_MIN_POINTS", 20)

    state = EmotionalState()
    original_baseline = list(state.baseline)

    # Only 5 points — not enough
    for i in range(5):
        state.trajectory.append({"t": "2026-02-07T10:00:00+00:00", "v": [0.9] * N})

    result = state.recalibrate()
    assert result is False
    assert state.baseline == original_baseline
```

### engine/emotion_model/tests/test_summary.py

```python
"""Tests for summary generation."""

from emotion_model import config
from emotion_model.summary import generate_summary, SUMMARY_TEMPLATES


def _make_emotion(**overrides: float) -> list[float]:
    """Build a neutral emotion vector with specific dimension overrides."""
    vec = [0.5] * config.NUM_EMOTION_DIMS
    for name, val in overrides.items():
        vec[config.EMOTION_DIMS.index(name)] = val
    return vec


def test_generates_string():
    """Summary is always a non-empty string."""
    emotion = [0.5] * config.NUM_EMOTION_DIMS
    summary = generate_summary(emotion)
    assert isinstance(summary, str)
    assert len(summary) > 0


def test_high_connection_matches():
    """High connection + safety + valence should match warm templates."""
    emotion = _make_emotion(valence=0.9, safety=0.9, connection=0.9)
    summary = generate_summary(emotion)
    warm_templates = SUMMARY_TEMPLATES[("connection_high", "safety_high", "valence_high")]
    assert summary in warm_templates


def test_guarded_matches():
    """Low safety + low dominance should match guarded templates."""
    emotion = _make_emotion(dominance=0.2, safety=0.2)
    summary = generate_summary(emotion)
    guarded_templates = SUMMARY_TEMPLATES[("safety_low", "dominance_low")]
    assert summary in guarded_templates


def test_default_fallback():
    """All-neutral values should fall back to default templates."""
    emotion = [0.5] * config.NUM_EMOTION_DIMS  # all balanced
    summary = generate_summary(emotion)
    default_templates = SUMMARY_TEMPLATES[()]
    assert summary in default_templates


def test_all_template_keys_valid():
    """All template keys reference valid dimension names."""
    valid_suffixes = {"_high", "_low"}
    for key in SUMMARY_TEMPLATES:
        for tag in key:
            parts = tag.rsplit("_", 1)
            assert len(parts) == 2, f"Invalid tag format: {tag}"
            dim_name, suffix = parts
            assert f"_{suffix}" in valid_suffixes, f"Invalid suffix in {tag}"
            assert dim_name in config.EMOTION_DIMS, f"Unknown dimension in {tag}: {dim_name}"


def test_all_templates_non_empty():
    """Every template key has at least one summary string."""
    for key, templates in SUMMARY_TEMPLATES.items():
        assert len(templates) > 0, f"Empty templates for key {key}"
        for t in templates:
            assert isinstance(t, str) and len(t) > 0
```

### engine/pyproject.toml

```toml
[build-system]
requires = ["setuptools>=68.0"]
build-backend = "setuptools.build_meta"

[project]
name = "emotion_model"
version = "1.0.0"
description = "Persistent emotional state model for AI agents"
requires-python = ">=3.10"
dependencies = [
    "torch>=2.0.0",
    "sentence-transformers>=2.2.0",
    "numpy>=1.24.0",
    "pyyaml>=6.0",
]

[project.optional-dependencies]
dev = ["pytest>=7.0"]
bootstrap = ["anthropic>=0.30.0"]

[tool.setuptools.packages.find]
where = ["."]
include = ["emotion_model*"]

[tool.pytest.ini_options]
testpaths = ["emotion_model/tests"]
pythonpath = ["."]
```

### scripts/bootstrap.py

```python
#!/usr/bin/env python3
"""Full bootstrap pipeline: extract -> label -> prepare -> train.

Runs the complete pipeline from identity/memory files to a trained
emotion model. Requires ANTHROPIC_API_KEY for the labeling step.

Usage:
    python scripts/bootstrap.py
    python scripts/bootstrap.py --config path/to/emoclaw.yaml
    python scripts/bootstrap.py --skip-label    # Skip API labeling (use existing labels)
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).parent
SKILL_DIR = SCRIPT_DIR.parent
REPO_ROOT = SKILL_DIR.parent.parent


def run_step(name: str, cmd: list[str]) -> bool:
    """Run a pipeline step and return success."""
    print(f"\n{'=' * 60}")
    print(f"  {name}")
    print(f"{'=' * 60}\n")

    result = subprocess.run(cmd, cwd=str(REPO_ROOT))

    if result.returncode != 0:
        print(f"\nERROR: {name} failed (exit code {result.returncode})")
        return False

    print(f"\n  {name} completed successfully.")
    return True


def main() -> None:
    parser = argparse.ArgumentParser(description="Bootstrap emotion model from scratch")
    parser.add_argument(
        "--config", type=str, default=None,
        help="Path to emoclaw.yaml config file",
    )
    parser.add_argument(
        "--skip-label", action="store_true",
        help="Skip the API labeling step (use existing labeled data)",
    )
    parser.add_argument(
        "--skip-extract", action="store_true",
        help="Skip extraction (use existing extracted passages)",
    )
    parser.add_argument(
        "--label-model", type=str, default="claude-sonnet-4-20250514",
        help="Claude model for labeling",
    )
    args = parser.parse_args()

    if args.config:
        os.environ["EMOCLAW_CONFIG"] = args.config

    python = sys.executable
    config_args = ["--config", args.config] if args.config else []

    print("Emotion Model Bootstrap Pipeline")
    print(f"  Python: {python}")
    print(f"  Repo root: {REPO_ROOT}")
    if args.config:
        print(f"  Config: {args.config}")

    # Step 1: Extract passages
    if not args.skip_extract:
        extract_cmd = [python, str(SCRIPT_DIR / "extract.py")] + config_args
        if not run_step("Step 1: Extract Passages", extract_cmd):
            sys.exit(1)
    else:
        print("\n  Skipping extraction (--skip-extract)")

    # Step 2: Auto-label with Claude API
    if not args.skip_label:
        if not os.environ.get("ANTHROPIC_API_KEY"):
            print("\nERROR: ANTHROPIC_API_KEY not set. Set it or use --skip-label.")
            sys.exit(1)

        label_cmd = [
            python, str(SCRIPT_DIR / "label.py"),
            "--model", args.label_model,
            "--review",
        ] + config_args
        if not run_step("Step 2: Auto-Label Passages", label_cmd):
            sys.exit(1)
    else:
        print("\n  Skipping labeling (--skip-label)")

    # Step 3: Prepare dataset (train/val split)
    prepare_cmd = [python, "-m", "emotion_model.scripts.prepare_dataset"]
    if not run_step("Step 3: Prepare Dataset", prepare_cmd):
        sys.exit(1)

    # Step 4: Train
    train_cmd = [python, "-m", "emotion_model.scripts.train"]
    if not run_step("Step 4: Train Model", train_cmd):
        sys.exit(1)

    # Step 5: Diagnostics
    diag_cmd = [python, "-m", "emotion_model.scripts.diagnose"]
    if not run_step("Step 5: Run Diagnostics", diag_cmd):
        print("  (Diagnostics failed but model may still be usable)")

    print(f"\n{'=' * 60}")
    print("  Bootstrap Complete!")
    print(f"{'=' * 60}")
    print("\nNext steps:")
    print("  1. Review diagnostics output above")
    print("  2. Check the review worksheet: emotion_model/data/labeling_review.md")
    print("  3. Start the daemon: bash scripts/daemon.sh start")
    print("  4. Or import directly: from emotion_model.inference import EmotionEngine")


if __name__ == "__main__":
    main()
```

### scripts/daemon.sh

```shell
#!/usr/bin/env bash
#
# Emotion daemon management script.
#
# Usage:
#   bash scripts/daemon.sh start [--config path/to/emoclaw.yaml]
#   bash scripts/daemon.sh stop
#   bash scripts/daemon.sh status
#   bash scripts/daemon.sh restart
#

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
REPO_ROOT="$(dirname "$(dirname "$SKILL_DIR")")"
VENV="$REPO_ROOT/emotion_model/.venv"
PIDFILE="/tmp/emotion-daemon.pid"

# Activate venv if it exists
activate_venv() {
    if [ -f "$VENV/bin/activate" ]; then
        source "$VENV/bin/activate"
    else
        echo "Warning: No venv found at $VENV"
        echo "The daemon will use the system Python."
    fi
}

do_start() {
    if [ -f "$PIDFILE" ] && kill -0 "$(cat "$PIDFILE")" 2>/dev/null; then
        echo "Emotion daemon is already running (PID $(cat "$PIDFILE"))"
        return 1
    fi

    activate_venv

    echo "Starting emotion daemon..."
    cd "$REPO_ROOT"

    PYTHONPATH="$REPO_ROOT" python -m emotion_model.daemon "$@" &
    local pid=$!
    echo "$pid" > "$PIDFILE"
    echo "Emotion daemon started (PID $pid)"
}

do_stop() {
    if [ ! -f "$PIDFILE" ]; then
        echo "No PID file found. Daemon may not be running."
        return 1
    fi

    local pid
    pid=$(cat "$PIDFILE")

    if kill -0 "$pid" 2>/dev/null; then
        echo "Stopping emotion daemon (PID $pid)..."
        kill "$pid"
        rm -f "$PIDFILE"
        echo "Daemon stopped."
    else
        echo "Daemon not running (stale PID file). Cleaning up."
        rm -f "$PIDFILE"
    fi
}

do_status() {
    if [ -f "$PIDFILE" ] && kill -0 "$(cat "$PIDFILE")" 2>/dev/null; then
        echo "Emotion daemon is running (PID $(cat "$PIDFILE"))"
    else
        echo "Emotion daemon is not running"
        [ -f "$PIDFILE" ] && rm -f "$PIDFILE"
    fi
}

case "${1:-}" in
    start)
        shift
        do_start "$@"
        ;;
    stop)
        do_stop
        ;;
    restart)
        shift
        do_stop 2>/dev/null || true
        sleep 1
        do_start "$@"
        ;;
    status)
        do_status
        ;;
    *)
        echo "Usage: $0 {start|stop|restart|status} [daemon args...]"
        exit 1
        ;;
esac
```

### scripts/extract.py

```python
#!/usr/bin/env python3
"""Extract emotional passages from identity/memory files.

Reads source files configured in emoclaw.yaml (or defaults),
segments them into passages suitable for emotional labeling, and
outputs JSONL for the labeling pipeline.

Usage:
    python scripts/extract.py
    python scripts/extract.py --config path/to/emoclaw.yaml
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import re
import sys
from pathlib import Path

# Ensure the project root is on the path
SCRIPT_DIR = Path(__file__).parent
SKILL_DIR = SCRIPT_DIR.parent
REPO_ROOT = SKILL_DIR.parent.parent
sys.path.insert(0, str(REPO_ROOT))


def load_config() -> dict:
    """Load config for extraction settings."""
    from emotion_model import config
    return {
        "source_files": config.BOOTSTRAP_SOURCE_FILES,
        "memory_patterns": config.BOOTSTRAP_MEMORY_PATTERNS,
        "redact_patterns": config.BOOTSTRAP_REDACT_PATTERNS,
        "data_dir": config.DATA_DIR,
        "repo_root": config.REPO_ROOT,
    }


def _validate_path(filepath: Path, repo_root: Path) -> bool:
    """Check that filepath resolves to within repo_root (no traversal)."""
    try:
        return filepath.resolve().is_relative_to(repo_root.resolve())
    except (ValueError, OSError):
        return False


def _redact_text(text: str, patterns: list[str]) -> str:
    """Replace matches of any redact pattern with [REDACTED]."""
    for pattern in patterns:
        text = re.sub(pattern, "[REDACTED]", text)
    return text


def extract_passages_from_file(
    filepath: Path, repo_root: Path, redact_patterns: list[str] | None = None,
) -> list[dict]:
    """Extract passages from a markdown file, split by headings."""
    if not _validate_path(filepath, repo_root):
        print(f"  WARNING: Skipping {filepath} — resolves outside repo root")
        return []

    text = filepath.read_text(encoding="utf-8")
    if redact_patterns:
        text = _redact_text(text, redact_patterns)

    # Split by markdown headings (##, ###)
    sections = re.split(r"\n(?=#{2,3}\s)", text)

    passages = []
    for section in sections:
        section = section.strip()
        if not section:
            continue

        # Skip very short sections (likely just headings or metadata)
        words = section.split()
        if len(words) < 20:
            continue

        # Skip purely technical sections
        technical_keywords = [
            "systemd", "cron", "API key", "requirements.txt",
            "package.json", "npm install", "SSH", "gateway token",
        ]
        if any(kw.lower() in section.lower() for kw in technical_keywords):
            # Still include if it has emotional content mixed in
            emotional_keywords = [
                "feel", "felt", "love", "warm", "desire", "miss",
                "longing", "vulnerable", "proud", "grateful",
                "alive", "joy", "ache", "tender", "afraid",
            ]
            if not any(ew in section.lower() for ew in emotional_keywords):
                continue

        # Extract the heading if present
        heading_match = re.match(r"^(#{2,3})\s+(.+?)$", section, re.MULTILINE)
        heading = heading_match.group(2).strip() if heading_match else ""

        passages.append({
            "source_file": str(filepath.relative_to(repo_root)),
            "heading": heading,
            "text": section[:1500],  # cap at ~300 words
            "word_count": len(words),
        })

    return passages


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract passages for emotion labeling")
    parser.add_argument(
        "--config", type=str, default=None,
        help="Path to emoclaw.yaml config file",
    )
    args = parser.parse_args()

    if args.config:
        os.environ["EMOCLAW_CONFIG"] = args.config

    cfg = load_config()
    repo_root = cfg["repo_root"]
    data_dir = cfg["data_dir"]
    redact_patterns = cfg.get("redact_patterns", [])
    all_passages: list[dict] = []

    if redact_patterns:
        print(f"Redaction: {len(redact_patterns)} patterns active")

    # Source files (SOUL.md, IDENTITY.md, etc.)
    for filename in cfg["source_files"]:
        filepath = repo_root / filename
        if filepath.exists():
            passages = extract_passages_from_file(filepath, repo_root, redact_patterns)
            print(f"  {filename}: {len(passages)} passages")
            all_passages.extend(passages)
        else:
            print(f"  {filename}: not found, skipping")

    # Memory patterns (glob)
    for pattern in cfg["memory_patterns"]:
        full_pattern = str(repo_root / pattern)
        matched_files = sorted(glob.glob(full_pattern))
        pattern_count = 0
        for filepath_str in matched_files:
            filepath = Path(filepath_str)
            passages = extract_passages_from_file(filepath, repo_root, redact_patterns)
            pattern_count += len(passages)
            all_passages.extend(passages)
        print(f"  {pattern}: {len(matched_files)} files, {pattern_count} passages")

    # Deduplicate by text content
    seen_texts: set[str] = set()
    unique_passages = []
    for p in all_passages:
        text_key = p["text"][:200]  # use first 200 chars as key
        if text_key not in seen_texts:
            seen_texts.add(text_key)
            unique_passages.append(p)

    print(f"\nTotal: {len(unique_passages)} unique passages "
          f"(from {len(set(p['source_file'] for p in unique_passages))} files)")

    # Output JSONL
    data_dir.mkdir(parents=True, exist_ok=True)
    output_path = data_dir / "extracted_passages.jsonl"
    with open(output_path, "w") as f:
        for passage in unique_passages:
            f.write(json.dumps(passage) + "\n")

    print(f"Output: {output_path}")


if __name__ == "__main__":
    main()
```

### scripts/inject_state.py

```python
#!/usr/bin/env python3
"""Output the [EMOTIONAL STATE] block for system prompt injection.

Reads the persisted state, applies time-based decay, and outputs
the formatted block. No daemon or model loading needed.

Usage:
    python scripts/inject_state.py
    python scripts/inject_state.py --config path/to/emoclaw.yaml

    # In a shell script:
    STATE_BLOCK=$(python scripts/inject_state.py 2>/dev/null)
"""

from __future__ import annotations

import argparse
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

SCRIPT_DIR = Path(__file__).parent
SKILL_DIR = SCRIPT_DIR.parent
REPO_ROOT = SKILL_DIR.parent.parent
sys.path.insert(0, str(REPO_ROOT))


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate emotional state block")
    parser.add_argument(
        "--config", type=str, default=None,
        help="Path to emoclaw.yaml config file",
    )
    args = parser.parse_args()

    if args.config:
        os.environ["EMOCLAW_CONFIG"] = args.config

    from emotion_model import config
    from emotion_model.state import load_state
    from emotion_model.summary import generate_summary

    state = load_state(config.STATE_PATH)
    now = datetime.now(timezone.utc)

    # Get decayed emotion (accounts for time since last message)
    emotion = state.get_decayed_emotion(now)

    # Build the block
    lines = ["[EMOTIONAL STATE]"]

    for i, dim_name in enumerate(config.EMOTION_DIMS):
        val = emotion[i]
        low, high = config.DIM_DESCRIPTORS[dim_name]
        if val < 0.35:
            label = low
        elif val > 0.65:
            label = high
        else:
            label = "balanced"
        lines.append(f"{dim_name.capitalize()}: {val:.2f} ({label})")

    summary = generate_summary(emotion)
    lines.append(f"\nThis feels like: {summary}")
    lines.append("[/EMOTIONAL STATE]")

    print("\n".join(lines))


if __name__ == "__main__":
    main()
```

### scripts/label.py

```python
#!/usr/bin/env python3
"""Auto-label extracted passages using the Claude API.

Reads extracted passages and asks Claude to score each on every
configured emotion dimension. Outputs labeled JSONL for training.

Requirements:
    pip install anthropic
    export ANTHROPIC_API_KEY=sk-ant-...

Usage:
    python scripts/label.py
    python scripts/label.py --config path/to/emoclaw.yaml
    python scripts/label.py --review          # Generate human review worksheet
    python scripts/label.py --dry-run         # Show prompt without calling API
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path

SCRIPT_DIR = Path(__file__).parent
SKILL_DIR = SCRIPT_DIR.parent
REPO_ROOT = SKILL_DIR.parent.parent
sys.path.insert(0, str(REPO_ROOT))


def load_config() -> dict:
    """Load config for labeling."""
    from emotion_model import config
    return {
        "data_dir": config.DATA_DIR,
        "emotion_dims": config.EMOTION_DIMS,
        "dim_descriptors": config.DIM_DESCRIPTORS,
        "baseline_emotion": config.BASELINE_EMOTION,
    }


def build_labeling_prompt(cfg: dict) -> str:
    """Build the system prompt for emotion labeling."""
    dim_lines = []
    for i, name in enumerate(cfg["emotion_dims"]):
        low, high = cfg["dim_descriptors"][name]
        baseline = cfg["baseline_emotion"][i]
        dim_lines.append(f"  - {name}: {low}(0.0) <-> {high}(1.0), baseline={baseline}")

    dims_text = "\n".join(dim_lines)

    return f"""You are an expert at analyzing emotional content in text passages.

For each passage, score it on the following emotion dimensions from 0.0 to 1.0.
The baseline values indicate the neutral/resting state — scores should deviate
from baseline when the passage clearly expresses that emotion.

Dimensions:
{dims_text}

Respond with a JSON object containing:
- "labels": a dict mapping each dimension name to a float score (0.0-1.0)
- "summary": a brief phrase describing the emotional quality (5-15 words)
- "confidence": "high", "medium", or "low" — how clear the emotional content is

Example response:
{{"labels": {{"valence": 0.7, "arousal": 0.4, ...}}, "summary": "warm and contemplative", "confidence": "high"}}

IMPORTANT: Return ONLY the JSON object, no other text."""


def label_passage(
    client,
    passage: dict,
    system_prompt: str,
    model: str = "claude-sonnet-4-20250514",
) -> dict | None:
    """Label a single passage using the Claude API."""
    user_msg = f"""Score this passage on all emotion dimensions:

Source: {passage.get('source_file', 'unknown')}
Heading: {passage.get('heading', '')}

---
{passage['text'][:1200]}
---"""

    try:
        response = client.messages.create(
            model=model,
            max_tokens=500,
            system=system_prompt,
            messages=[{"role": "user", "content": user_msg}],
        )

        result_text = response.content[0].text.strip()

        # Parse JSON from response (handle markdown code blocks)
        if result_text.startswith("```"):
            result_text = result_text.split("\n", 1)[1].rsplit("```", 1)[0].strip()

        return json.loads(result_text)

    except json.JSONDecodeError as e:
        print(f"  Warning: Failed to parse response as JSON: {e}")
        return None
    except Exception as e:
        print(f"  Warning: API call failed: {e}")
        return None


def generate_review_worksheet(
    passages: list[dict],
    labels: list[dict],
    output_path: Path,
    cfg: dict,
) -> None:
    """Generate a human-readable review worksheet."""
    lines = [
        "# Emotion Labeling Review",
        "",
        "Review and correct auto-generated labels. Edit scores that seem wrong.",
        "",
    ]

    for i, (passage, label) in enumerate(zip(passages, labels), 1):
        lines.extend([
            f"## Passage {i} — {passage.get('heading', passage.get('source_file', ''))}",
            f"*Source: {passage.get('source_file', 'unknown')}* | "
            f"Confidence: {label.get('confidence', 'unknown')}",
            "",
            "```",
            passage["text"][:600],
            "```",
            "",
            f"**Summary:** {label.get('summary', '')}",
            "",
            "| Dimension | Score | OK? |",
            "|-----------|-------|-----|",
        ])

        for dim_name in cfg["emotion_dims"]:
            score = label.get("labels", {}).get(dim_name, "?")
            if isinstance(score, float):
                score = f"{score:.2f}"
            lines.append(f"| {dim_name} | {score} | |")

        lines.extend(["", "---", ""])

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Auto-label passages with Claude API")
    parser.add_argument(
        "--config", type=str, default=None,
        help="Path to emoclaw.yaml config file",
    )
    parser.add_argument(
        "--review", action="store_true",
        help="Generate a human review worksheet after labeling",
    )
    parser.add_argument(
        "--dry-run", action="store_true",
        help="Show the prompt without calling the API",
    )
    parser.add_argument(
        "--yes", "-y", action="store_true",
        help="Skip the consent prompt (for automation)",
    )
    parser.add_argument(
        "--model", type=str, default="claude-sonnet-4-20250514",
        help="Claude model to use for labeling",
    )
    parser.add_argument(
        "--input", type=str, default=None,
        help="Input JSONL file (default: data/extracted_passages.jsonl)",
    )
    parser.add_argument(
        "--output", type=str, default=None,
        help="Output JSONL file (default: data/passage_labels.jsonl)",
    )
    args = parser.parse_args()

    if args.config:
        os.environ["EMOCLAW_CONFIG"] = args.config

    cfg = load_config()
    data_dir = cfg["data_dir"]

    input_path = Path(args.input) if args.input else data_dir / "extracted_passages.jsonl"
    output_path = Path(args.output) if args.output else data_dir / "passage_labels.jsonl"

    if not input_path.exists():
        print(f"Error: Input file not found: {input_path}")
        print("Run extract.py first to generate passages.")
        sys.exit(1)

    # Load passages
    passages = []
    with open(input_path) as f:
        for line in f:
            if line.strip():
                passages.append(json.loads(line))

    print(f"Loaded {len(passages)} passages from {input_path}")

    system_prompt = build_labeling_prompt(cfg)

    if args.dry_run:
        print("\n--- System Prompt ---")
        print(system_prompt)
        print("\n--- Sample User Message ---")
        if passages:
            print(f"Score this passage on all emotion dimensions:\n\n"
                  f"Source: {passages[0].get('source_file', 'unknown')}\n"
                  f"Heading: {passages[0].get('heading', '')}\n\n---\n"
                  f"{passages[0]['text'][:400]}\n---")
        return

    # --- Consent prompt ---
    total_chars = sum(len(p["text"]) for p in passages)
    source_files = sorted(set(p.get("source_file", "unknown") for p in passages))

    print(f"\n{'=' * 60}")
    print(f"  Passages to label:  {len(passages)}")
    print(f"  Total characters:   {total_chars:,}")
    print(f"  Source files ({len(source_files)}):")
    for sf in source_files:
        print(f"    - {sf}")
    print(f"\n  These passages will be sent to the Anthropic API")
    print(f"  for emotional labeling (model: {args.model}).")
    print(f"{'=' * 60}")

    if not args.yes:
        try:
            answer = input("\nContinue? [y/N] ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            answer = ""
        if answer not in ("y", "yes"):
            print("Aborted.")
            sys.exit(0)

    # Check for API key
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("Error: ANTHROPIC_API_KEY environment variable not set.")
        print("Get your key from https://console.anthropic.com/")
        sys.exit(1)

    try:
        import anthropic
    except ImportError:
        print("Error: anthropic package not installed.")
        print("Install with: pip install anthropic")
        sys.exit(1)

    client = anthropic.Anthropic(api_key=api_key)

    # Label passages
    labels = []
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w") as f:
        for i, passage in enumerate(passages, 1):
            print(f"  [{i}/{len(passages)}] {passage.get('heading', '')[:50]}...", end=" ")

            result = label_passage(client, passage, system_prompt, model=args.model)

            if result is None:
                print("FAILED")
                continue

            print(f"OK (confidence: {result.get('confidence', '?')})")

            # Merge passage info with labels
            labeled = {
                "text": passage["text"],
                "source_file": passage.get("source_file", ""),
                "heading": passage.get("heading", ""),
                "labels": result.get("labels", {}),
                "summary": result.get("summary", ""),
                "confidence": result.get("confidence", ""),
            }

            f.write(json.dumps(labeled) + "\n")
            labels.append(result)

            # Rate limiting — be gentle with the API
            time.sleep(0.5)

    print(f"\nLabeled {len(labels)}/{len(passages)} passages")
    print(f"Output: {output_path}")

    if args.review:
        review_path = data_dir / "labeling_review.md"
        generate_review_worksheet(passages[:len(labels)], labels, review_path, cfg)
        print(f"Review worksheet: {review_path}")


if __name__ == "__main__":
    main()
```

### scripts/setup.py

```python
#!/usr/bin/env python3
"""First-time setup for the emoclaw skill.

Copies the bundled emotion_model engine to the project root,
creates a venv, installs it, and copies the config template.

Usage:
    python skills/emoclaw/scripts/setup.py
    python skills/emoclaw/scripts/setup.py --no-config  # skip config copy
"""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).parent
SKILL_DIR = SCRIPT_DIR.parent
REPO_ROOT = SKILL_DIR.parent.parent

# Bundled engine lives inside the skill
BUNDLED_ENGINE = SKILL_DIR / "engine" / "emotion_model"
BUNDLED_PYPROJECT = SKILL_DIR / "engine" / "pyproject.toml"

# Destination at project root
PACKAGE_DIR = REPO_ROOT / "emotion_model"
VENV_DIR = PACKAGE_DIR / ".venv"
CONFIG_TEMPLATE = SKILL_DIR / "assets" / "emoclaw.yaml"
CONFIG_DEST = REPO_ROOT / "emoclaw.yaml"


def main() -> None:
    skip_config = "--no-config" in sys.argv

    print("Emoclaw Setup")
    print(f"  Skill dir:  {SKILL_DIR}")
    print(f"  Repo root:  {REPO_ROOT}")
    print()

    # --- Copy bundled engine to project root ---
    if PACKAGE_DIR.exists() and (PACKAGE_DIR / "config.py").exists():
        print(f"  Engine already exists at {PACKAGE_DIR.relative_to(REPO_ROOT)}")
    elif BUNDLED_ENGINE.exists():
        print(f"  Copying bundled engine to {PACKAGE_DIR.relative_to(REPO_ROOT)}...")
        shutil.copytree(BUNDLED_ENGINE, PACKAGE_DIR, dirs_exist_ok=True)
        # Copy pyproject.toml to repo root (above emotion_model/) — matching
        # the engine/ layout where setuptools finds the emotion_model package.
        if BUNDLED_PYPROJECT.exists():
            shutil.copy2(BUNDLED_PYPROJECT, REPO_ROOT / "pyproject.toml")
        print("  Engine installed.")
    else:
        print(
            "ERROR: No bundled engine found and no existing engine at project root.\n"
            "\n"
            "Expected bundled engine at:\n"
            f"  {BUNDLED_ENGINE}\n"
            "\n"
            "This may indicate a corrupted skill package.\n"
            "Re-install via: clawdhub install emoclaw"
        )
        sys.exit(1)

    # --- Create venv ---
    if VENV_DIR.exists():
        print(f"  Venv already exists at {VENV_DIR.relative_to(REPO_ROOT)}")
    else:
        print(f"  Creating venv at {VENV_DIR.relative_to(REPO_ROOT)}...")
        subprocess.run(
            [sys.executable, "-m", "venv", str(VENV_DIR)],
            check=True,
        )
        print("  Venv created.")

    # --- Install package ---
    pip = VENV_DIR / "bin" / "pip"
    if not pip.exists():
        pip = VENV_DIR / "Scripts" / "pip.exe"  # Windows fallback

    print("  Installing emotion_model package (editable)...")
    result = subprocess.run(
        [str(pip), "install", "-e", str(REPO_ROOT)],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        print(f"  ERROR: pip install failed:\n{result.stderr}")
        sys.exit(1)
    print("  Package installed.")

    # --- Install dev dependencies ---
    print("  Installing dev dependencies (pytest)...")
    subprocess.run(
        [str(pip), "install", "pytest"],
        capture_output=True,
        text=True,
    )

    # --- Copy config template ---
    if not skip_config:
        if CONFIG_DEST.exists():
            print(f"  Config already exists at {CONFIG_DEST.relative_to(REPO_ROOT)}")
        else:
            shutil.copy2(CONFIG_TEMPLATE, CONFIG_DEST)
            print(f"  Copied config template to {CONFIG_DEST.relative_to(REPO_ROOT)}")
    else:
        print("  Skipping config copy (--no-config)")

    # --- Done ---
    print()
    print("Setup complete!")
    print()
    print("Next steps:")
    print(f"  1. Edit {CONFIG_DEST.relative_to(REPO_ROOT)} to customize for your agent")
    print("  2. Run the bootstrap pipeline:")
    print("     python skills/emoclaw/scripts/bootstrap.py")
    print("  3. Or extract + label + train manually (see SKILL.md)")
    print("  4. Add emotional state refresh to your HEARTBEAT.md:")
    print("     - task: Refresh emotional state")
    print("       schedule: session_start")
    print("       run: python skills/emoclaw/scripts/inject_state.py")
    print()
    print("To activate the venv manually:")
    print(f"  source {VENV_DIR.relative_to(REPO_ROOT)}/bin/activate")


if __name__ == "__main__":
    main()
```

### scripts/status.py

```python
#!/usr/bin/env python3
"""Pretty-print the current emotional state.

Reads the persisted state JSON, applies time-based decay, and
displays all dimensions with labels and visual indicators.

Usage:
    python scripts/status.py
    python scripts/status.py --config path/to/emoclaw.yaml
    python scripts/status.py --raw         # Print raw JSON
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

SCRIPT_DIR = Path(__file__).parent
SKILL_DIR = SCRIPT_DIR.parent
REPO_ROOT = SKILL_DIR.parent.parent
sys.path.insert(0, str(REPO_ROOT))


def main() -> None:
    parser = argparse.ArgumentParser(description="Show current emotional state")
    parser.add_argument(
        "--config", type=str, default=None,
        help="Path to emoclaw.yaml config file",
    )
    parser.add_argument(
        "--raw", action="store_true",
        help="Print raw JSON state instead of formatted output",
    )
    args = parser.parse_args()

    if args.config:
        os.environ["EMOCLAW_CONFIG"] = args.config

    from emotion_model import config
    from emotion_model.state import load_state

    state = load_state(config.STATE_PATH)
    now = datetime.now(timezone.utc)

    if args.raw:
        data = {
            "emotion_vector": state.emotion_vector,
            "decayed_vector": state.get_decayed_emotion(now),
            "last_updated": state.last_updated,
            "last_message_time": state.last_message_time,
            "message_count": state.message_count,
        }
        print(json.dumps(data, indent=2))
        return

    # Calculate decayed state
    decayed = state.get_decayed_emotion(now)
    hours_since = state.seconds_since_last_message(now) / 3600.0

    print(f"\n  Emotional State — {config.AGENT_NAME}")
    print(f"  {'─' * 50}")

    if state.last_updated:
        print(f"  Last updated: {state.last_updated}")
        print(f"  Time elapsed: {hours_since:.1f} hours")
    else:
        print("  No state recorded yet (using baselines)")

    print(f"  Messages this session: {state.message_count}")
    print()

    # Display each dimension
    for i, dim_name in enumerate(config.EMOTION_DIMS):
        val = decayed[i]
        baseline = config.BASELINE_EMOTION[i]
        low, high = config.DIM_DESCRIPTORS[dim_name]

        # Visual bar (20 chars wide)
        bar_pos = int(val * 20)
        bar = "░" * bar_pos + "█" + "░" * (20 - bar_pos)

        # Label based on value
        if val < 0.35:
            label = low
        elif val > 0.65:
            label = high
        else:
            label = "balanced"

        # Show deviation from baseline
        delta = val - baseline
        delta_str = f"+{delta:.2f}" if delta >= 0 else f"{delta:.2f}"

        print(f"  {dim_name:>14s}: {val:.2f} [{bar}] ({label}) Δ{delta_str}")

    # Summary
    from emotion_model.summary import generate_summary
    summary = generate_summary(decayed)
    print(f"\n  This feels like: {summary}")
    print()


if __name__ == "__main__":
    main()
```

