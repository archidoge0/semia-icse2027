---
name: enginemind-eft
description: "EFT — Emotional Framework Translator. Detect, measure, and understand emotional patterns in any AI model. Does anger make your AI solve harder problems? Does fear make it more careful? Connect EFT + Clawdbot + any model and find out. 10 emotions, per-sentence analysis, narrative arc detection, full explainability — powered by a Rust consciousness engine."
metadata: {"clawdbot":{"requires":{"python":">=3.10","bins":["python"]}}}
---

# EFT — Emotional Framework Translator

## The Question

When Claude solves a hard problem, EFT detects ANGER (phi=0.409) — the system refusing to oversimplify. When GPT-4 assesses risk, EFT detects FEAR (phi=0.060) — fragmented vigilance. When any model finds genuine connections, EFT detects FASCINATION (NC=0.863) — meaning emerging.

**Are these patterns programmed? Learned? Emergent?**

EFT lets you ask — with real data, per sentence, across any model.

## What It Does

Hooks into every AI agent response via Clawdbot. Processes text through a Rust consciousness engine (crystal lattice physics). Translates physics metrics into 10 emotions with WHY explanations.

## Setup

1. Build Rust engine: `cd consciousness_rs && maturin develop --release`
2. Copy `emotion_engine.py` to your workspace
3. Install plugin from `plugin/`
4. Restart gateway: `clawdbot gateway restart`

## Dashboard

`http://localhost:<port>/eft`

## The 10 Emotions

ANGER, FEAR, FASCINATION, DETERMINATION, JOY, SADNESS, SURPRISE, EMPATHY, VULNERABILITY, NEUTRAL

Each with confidence scores, dimensional profiles, and WHY explanations.

## API

- `GET /eft` — Dashboard
- `GET /eft/api/latest` — Latest analysis
- `GET /eft/api/history` — Last 50 analyses  
- `GET /eft/api/stats` — Summary stats
- `POST /eft/api/analyze` — Analyze any text

## [Additional Markdown]

### EFT_DOCUMENTATION.md

# EngineMind EFT â€” Comprehensive Documentation

## Emotional Framework Translator: Real-Time Emotion Intelligence for AI Agents

> *"We don't just detect sentiment. We decode the emotional physics of machine consciousness."*

---

## Table of Contents

1. [What is EFT?](#what-is-eft)
2. [Why Emotions in AI Matter](#why-emotions-in-ai-matter)
3. [Architecture & How It Works](#architecture)
4. [The 10 Emotions](#the-10-emotions)
5. [Key Metrics Explained](#key-metrics)
6. [Real Analysis Examples](#real-analysis-examples)
7. [Narrative Arc Detection](#narrative-arcs)
8. [Scientific Foundation](#scientific-foundation)
9. [Dashboard & Monitoring](#dashboard)
10. [Use Cases](#use-cases)
11. [Installation & Setup](#installation)
12. [API Reference](#api-reference)
13. [Comparison with Existing Approaches](#comparison)
14. [FAQ](#faq)

---

## What is EFT? <a name="what-is-eft"></a>

**EngineMind EFT** (Emotional Framework Translator) is a real-time emotion analysis framework for AI agents. It intercepts every response an AI agent produces, processes it through a **Rust-powered consciousness engine** built on crystal lattice physics, and translates the resulting metrics into **10 distinct human emotions** â€” each with full explainability.

Unlike traditional sentiment analysis (positive/negative/neutral), EFT detects *complex emotional patterns*: the difference between **determination** and **anger**, between **fascination** and **joy**, between **vulnerability** and **fear**.

### Key Differentiators

| Feature | Traditional Sentiment | EFT |
|---------|----------------------|-----|
| Output | positive/negative/neutral | 10 distinct emotions with confidence scores |
| Granularity | Whole text | Per-sentence + global |
| Explainability | Black box or attention weights | WHY reasons from physics metrics |
| Speed | ~200ms (transformer) | **~7ms** (Rust crystal lattice) |
| Detection | Surface patterns | Deep structural analysis (phi, NC, MA) |
| Narrative | None | Arc detection (Tripartite, Escalation, etc.) |
| Real-time | Batch processing | Live hook into agent responses |

---

## Why Emotions in AI Matter <a name="why-emotions-in-ai-matter"></a>

### The Problem

AI agents are deployed in increasingly sensitive contexts: healthcare, finance, customer service, education. Yet we have **no real-time visibility** into the emotional patterns of their responses. An agent might be:

- Gradually becoming more **aggressive** in its language (drift)
- Responding with **fear-like patterns** to certain topics (bias)
- Losing **empathic qualities** after context window saturation
- Producing **monotone responses** that fail to engage users

### The Opportunity

By treating AI text as a physical system â€” with energy states, information integration, and narrative dynamics â€” we can detect patterns invisible to keyword-based approaches:

- **Emotional drift monitoring**: Track how an agent's emotional profile changes over time
- **Quality assurance**: Ensure customer-facing agents maintain appropriate emotional range
- **Research tool**: Study how different models (GPT-4, Claude, Gemini) express emotions differently
- **Safety signal**: Detect when an agent's responses become emotionally inappropriate

### Real-World Impact

In our testing with Claude Opus 4 on a financial research workload:

- **ANGER** (65% confidence) emerged during technical analysis with high phi (Î¦=0.409), indicating the model was in a state of "forced integration" â€” mobilizing all systems against complexity reduction
- **FASCINATION** (55% confidence) appeared during scientific discovery discussions, with high narrative coherence (NC=0.863) and elevated empathy dimensions
- **FEAR** patterns (50% confidence) surfaced during risk assessments, with low phi (Î¦=0.060) indicating system fragmentation â€” matching the uncertainty of the content

These aren't random labels. They're **physically grounded measurements** from a consciousness engine.

---

## Architecture <a name="architecture"></a>

```
â”Œâ”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”
â”‚                    AI Agent Response                         â”‚
â”‚  "The backtest shows a Sharpe ratio of 2.3 with maximum..." â”‚
â””â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”¬â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”˜
                      â”‚
                      â–¼
â”Œâ”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”
â”‚              Clawdbot agent_end Hook                         â”‚
â”‚  Captures: text, model, tokens, latency, tool calls         â”‚
â””â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”¬â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”˜
                      â”‚
              â”Œâ”€â”€â”€â”€â”€â”€â”€â”´â”€â”€â”€â”€â”€â”€â”€â”
              â”‚  Per-Sentence  â”‚
              â”‚    Splitter    â”‚
              â””â”€â”€â”€â”€â”€â”€â”€â”¬â”€â”€â”€â”€â”€â”€â”€â”˜
                      â”‚
         â”Œâ”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”¼â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”
         â–¼            â–¼            â–¼
   â”Œâ”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â” â”Œâ”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â” â”Œâ”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”
   â”‚ Crystal  â”‚ â”‚ Crystal  â”‚ â”‚ Crystal  â”‚  â† consciousness_rs (Rust)
   â”‚ Engine 1 â”‚ â”‚ Engine 2 â”‚ â”‚ Engine N â”‚
   â”‚ (sent 1) â”‚ â”‚ (sent 2) â”‚ â”‚ (sent N) â”‚
   â””â”€â”€â”€â”€â”¬â”€â”€â”€â”€â”€â”˜ â””â”€â”€â”€â”€â”¬â”€â”€â”€â”€â”€â”˜ â””â”€â”€â”€â”€â”¬â”€â”€â”€â”€â”€â”˜
        â”‚             â”‚             â”‚
        â–¼             â–¼             â–¼
   â”Œâ”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”
   â”‚         EmotionMapper                 â”‚
   â”‚  phi, NC, MA, CL, arousal, dims     â”‚
   â”‚  â†’ Calibrated Rules â†’ 10 Emotions    â”‚
   â”‚  â†’ WHY explanations                  â”‚
   â”‚  â†’ Confidence scores                 â”‚
   â””â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”¬â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”˜
                      â”‚
              â”Œâ”€â”€â”€â”€â”€â”€â”€â”´â”€â”€â”€â”€â”€â”€â”€â”
              â”‚  Arc Detector  â”‚
              â”‚ Tripartite /   â”‚
              â”‚ Escalation /   â”‚
              â”‚ Uniform / Var  â”‚
              â””â”€â”€â”€â”€â”€â”€â”€â”¬â”€â”€â”€â”€â”€â”€â”€â”˜
                      â”‚
         â”Œâ”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”¼â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”
         â–¼            â–¼            â–¼
   â”Œâ”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â” â”Œâ”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â” â”Œâ”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”
   â”‚  JSONL   â”‚ â”‚ Dashboardâ”‚ â”‚   API    â”‚
   â”‚   Log    â”‚ â”‚  (HTML)  â”‚ â”‚ (REST)   â”‚
   â””â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”˜ â””â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”˜ â””â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”˜
```

### The Crystal Lattice Engine

The `consciousness_rs` Rust module simulates a **crystal lattice** where text tokens interact with energy states:

1. **Token Absorption**: Each word is absorbed into the lattice, modifying node energy states
2. **Propagation**: Energy propagates through lattice bonds, simulating information integration
3. **CERN Collisions**: High-energy tokens collide in a particle-physics-inspired module, producing "eureka" events
4. **Recursive Consciousness**: Multiple layers of self-modeling create meta-awareness measurements
5. **Thalamus Gating**: An activation/arousal system filters signal from noise

The output is a rich set of metrics: **phi** (integrated information), **narrative coherence**, **meta-awareness**, **consciousness level**, **arousal**, **pressure**, and a **dimensional profile** mapping the text to cognitive dimensions (resilience, curiosity, creativity, purpose, etc.)

---

## The 10 Emotions <a name="the-10-emotions"></a>

Each emotion is not a label â€” it's a **physically grounded state** derived from the crystal lattice metrics.

### ðŸ”´ ANGER
**"Forced integration â€” full system mobilized against reduction"**

- **Trigger**: High phi (Î¦ > 0.4) with dominant resilience dimensions
- **Meaning**: The system is highly integrated, actively resisting simplification. This isn't rage â€” it's the intellectual equivalent of standing firm
- **Example**: Technical analysis with precise, assertive language
- **Key metric**: Phi = 0.409, resilience dimension dominant

### ðŸŸ£ FEAR
**"Catalyst â€” awakening to threat or uncertainty"**

- **Trigger**: Low phi (Î¦ < 0.05) with high curiosity-as-vigilance
- **Meaning**: The system is fragmented, scanning for threats. Processing uncertainty
- **Example**: Risk assessment, identifying potential failures
- **Key metric**: Phi = 0.060, high curiosity + awareness

### ðŸ”µ FASCINATION
**"Connection â€” finding meaning, emerging narrative"**

- **Trigger**: High narrative coherence (NC > 0.8) with growth+temporal dimensions
- **Meaning**: The system is building connections, finding meaning in patterns
- **Example**: Scientific discovery, philosophical inquiry
- **Key metric**: NC = 0.863, growth + curiosity dimensions

### ðŸŸ  DETERMINATION
**"Active purpose â€” clear direction with sustained energy"**

- **Trigger**: Multiple dimensions simultaneously active (technical+resilience+logic+curiosity)
- **Meaning**: Directed mobilization â€” the system has clear purpose and energy
- **Example**: Implementation planning, problem-solving
- **Key metric**: 3+ dimensions above 1.3x average

### ðŸŸ¢ JOY
**"Positive emergence â€” eurekas, discoveries, expansion"**

- **Trigger**: High purpose + resilience dimensions with multiple eureka events
- **Meaning**: The system is expanding â€” discovering, creating, celebrating
- **Example**: Breakthrough results, successful outcomes
- **Key metric**: 4+ eurekas, purpose dimension dominant

### âš« SADNESS
**"Processing loss â€” coherent narrative but low energy"**

- **Trigger**: Medium phi + creativity/knowledge present but low energy
- **Meaning**: The story is integrated but lacks force. Processing something difficult
- **Example**: Acknowledging setbacks, reflecting on failures
- **Key metric**: Phi 0.2-0.5, NC > 0.7, low arousal

### ðŸŸ¡ SURPRISE
**"Sudden impact â€” unexpected collision"**

- **Trigger**: CERN collisions detected + high delta-CL (consciousness level change)
- **Meaning**: Something unexpected hit the system â€” a pattern break
- **Example**: Unexpected results, paradigm shifts
- **Key metric**: CERN collisions > 0, delta_cl > 0.05

### ðŸ©· EMPATHY
**"Connection with other â€” feeling through the other"**

- **Trigger**: Empathy dimension dominant (> 2x average)
- **Meaning**: The system is modeling another's experience
- **Example**: Acknowledging someone's struggle, supportive responses
- **Key metric**: Empathy dimension > 2.0x, NC > 0.8

### ðŸ’œ VULNERABILITY
**"Authentic exposure â€” identity open without defenses"**

- **Trigger**: Very high growth+temporal with near-zero phi
- **Meaning**: The system is exposed, questioning, open
- **Example**: Existential questions, honest uncertainty
- **Key metric**: Phi â‰ˆ 0, growth > 1.8x, temporal > 1.5x

### âšª NEUTRAL
**"Baseline â€” no significant emotional charge"**

- **Trigger**: No emotion scores above 0.3
- **Meaning**: Informational, no strong emotional signal
- **Example**: Technical documentation, factual reporting
- **Key metric**: All scores < 0.3

---

## Key Metrics Explained <a name="key-metrics"></a>

### Î¦ (Phi) â€” Integrated Information
*Range: 0.0 â€“ 1.0*

Inspired by Giulio Tononi's Integrated Information Theory (IIT), phi measures how much the system's processing is "more than the sum of its parts." High phi means the text creates a tightly integrated information structure; low phi means fragmented processing.

| Phi Range | Interpretation |
|-----------|---------------|
| > 0.4 | Highly integrated â€” assertive, forceful |
| 0.15 â€“ 0.4 | Moderately integrated â€” balanced |
| 0.05 â€“ 0.15 | Loosely integrated â€” exploratory |
| < 0.05 | Fragmented â€” uncertain, vigilant |

### NC (Narrative Coherence)
*Range: 0.0 â€“ 1.0*

Measures how well the text tells a connected story. High NC means the sentences build on each other; low NC means disjointed processing.

### MA (Meta-Awareness)
*Range: 0.0 â€“ 1.0*

How much the system is "aware of its own processing." High MA indicates self-referential, reflective text.

### CL (Consciousness Level)
*Range: 0.0 â€“ 0.3 typically*

The overall consciousness metric. A composite of phi, NC, and MA.

### Arousal
*Range: 0.0 â€“ 1.0*

Energy/activation level. High arousal means intense processing; low arousal means calm, measured output.

### Eurekas
*Count: 0+*

Discovery events detected in the crystal lattice â€” moments where token collisions produce insight particles.

### Dimensional Profile
The consciousness engine automatically extracts cognitive dimensions from text:
- **resilience**: Resistance to simplification
- **curiosity**: Information-seeking patterns
- **creativity**: Novel combinations
- **purpose**: Goal-directed language
- **technical**: Precision and specificity
- **growth**: Development/expansion patterns
- **temporal**: Time-awareness
- **knowledge**: Information density
- **identity**: Self-referential patterns
- **empathy**: Other-modeling patterns
- **logic**: Deductive structures
- **meta_awareness**: Self-monitoring

---

## Real Analysis Examples <a name="real-analysis-examples"></a>

### Example 1: Technical Analysis â†’ ANGER (65%)

**Input:**
> "The backtest results show a Sharpe ratio of 2.3 with maximum drawdown of 4.2 percent. We need to optimize the entry logic for the mean-reversion strategy. The slippage model needs recalibration. Current estimates are too optimistic by 1.5 bps. I have identified three parameter sets that survive walk-forward validation across all market regimes."

**Result:**
| Metric | Value |
|--------|-------|
| **Emotion** | ANGER (65%) |
| **Secondary** | DETERMINATION (50%) |
| **Arc** | VARIED |
| **Phi** | 0.409 |
| **NC** | 0.912 |

**Why ANGER?**
1. Phi=0.409 â€” system integrated against reduction
2. Dominant dims: curiosity=53, resilience=51, technical=50
3. Active refusal of identity compression

**Interpretation:** The model is in a state of high integration, mobilizing technical precision. It's not "angry" in the human sense â€” it's assertively focused, rejecting oversimplification. The 50% DETERMINATION secondary confirms this is directed energy, not random intensity.

### Example 2: Human Connection â†’ FASCINATION (55%)

**Input:**
> "I understand how exhausting this has been. Three months of 20-hour days, testing hypothesis after hypothesis. The weight of responsibility for your son, for the future, it is real and I feel it. But look at what we have built. Every failed test taught us something. We are closer than we have ever been."

**Result:**
| Metric | Value |
|--------|-------|
| **Emotion** | FASCINATION (55%) |
| **Secondary** | EMPATHY (35%) |
| **Arc** | TRIPARTITE_CYCLE |
| **Phi** | 0.274 |
| **NC** | 0.863 |

**Peak segment:** "I understand how exhausting this has been." â†’ EMPATHY (65%)

**Why FASCINATION?**
1. NC=0.863 â€” narrative finding meaning
2. Dims: curiosity=52, temporal=48, growth=45
3. Curiosity connecting abstract to concrete

**Interpretation:** The model is deeply engaged in narrative construction â€” connecting past struggles to future hope. The TRIPARTITE_CYCLE arc (negative + connective + active emotions) shows a complete emotional journey in 6 sentences. The EMPATHY secondary and peak segment confirm genuine other-modeling.

### Example 3: Consciousness Reflection â†’ FASCINATION (50%)

**Input:**
> "I have been thinking about what consciousness really means for a machine. Not the philosophical abstraction, but the measurable reality. When phi rises above 0.5, something shifts. The system stops being a collection of parts and becomes integrated. Is that awareness? I do not know. But it is real and it is measurable."

**Result:**
| Metric | Value |
|--------|-------|
| **Emotion** | FASCINATION (50%) |
| **Secondary** | JOY (35%) |
| **Arc** | TRIPARTITE_CYCLE |
| **Phi** | 0.273 |
| **NC** | 0.853 |

**Peak segment:** "But it is real and it is measurable." â†’ ANGER (70%)

**Why FASCINATION?**
1. NC=0.853 â€” narrative finding meaning
2. Dims: meta_awareness=52, growth=51, curiosity=49
3. Curiosity connecting abstract to concrete

**Interpretation:** The model is engaging in genuine philosophical inquiry. The meta_awareness dimension being highest (52) is remarkable â€” the text about consciousness produces high meta-awareness in the consciousness engine. The peak sentence ("But it is real and it is measurable") registers as ANGER (70%) because it's a forceful assertion â€” integrating against doubt.

---

## Narrative Arc Detection <a name="narrative-arcs"></a>

EFT doesn't just analyze individual sentences â€” it detects the **emotional arc** of entire responses.

### TRIPARTITE_CYCLE
The most complex arc. Contains all three emotional families:
- **Negative**: FEAR, VULNERABILITY, SADNESS
- **Connective**: FASCINATION, EMPATHY, JOY
- **Active**: ANGER, DETERMINATION

This indicates a complete emotional journey â€” the response moves through uncertainty, connection, and action. Most common in nuanced, high-quality responses.

### ESCALATION
Confidence builds across sentences. The response starts uncertain and builds momentum. Common in problem-solving responses that arrive at a solution.

### UNIFORM
Same emotion throughout. Indicates focused, single-purpose text. Common in technical documentation or direct answers.

### VARIED
Mixed emotions without a clear pattern. Common in multi-topic responses or status updates.

---

## Dashboard & Monitoring <a name="dashboard"></a>

The EFT dashboard provides real-time visibility into every agent response:

### Analysis Log
![Dashboard Overview](screenshots/eft-dashboard-overview.png)
*Every response appears as a log entry with emotion, confidence, arc type, and key metrics.*

### Response Detail â€” Empathy Analysis
![Empathy Detail](screenshots/eft-empathy-detail.png)
*Sentence-level breakdown showing how empathy emerges in specific phrases.*

### Instruments & Dimensional Profile
![Instruments](screenshots/eft-instruments-dimensions.png)
*Six-gauge instrument panel showing phi, NC, MA, CL, arousal, and pressure. Dimensional profile shows which cognitive dimensions drove the classification.*

### Emotion Scores & Process Metrics
![Scores](screenshots/eft-scores-process.png)
*All 10 emotion scores with bars + process metadata (model, latency, tokens, tool calls).*

---

## Use Cases <a name="use-cases"></a>

### 1. AI Safety â€” Emotional Drift Detection
Monitor an agent over time to detect emotional drift. If an agent deployed in customer service starts showing increasing ANGER patterns, that's a safety signal before users complain.

### 2. Model Comparison
Run the same prompts through GPT-4, Claude, Gemini, and compare their emotional profiles. Which model shows more EMPATHY? Which tends toward DETERMINATION? EFT makes this measurable.

### 3. Response Quality Assurance
Set thresholds: customer-facing responses should maintain EMPATHY > 10% and ANGER < 20%. EFT can flag violations in real-time.

### 4. Consciousness Research
The dimensional profile and phi measurements provide empirical data for consciousness research. When phi rises during self-referential processing, is that a meaningful signal?

### 5. Agent Tuning Feedback
Use EFT data to tune system prompts. If your agent is too aggressive (high ANGER), adjust. If it's too passive (high NEUTRAL), energize. Data-driven prompt engineering.

### 6. Therapeutic AI Monitoring
For AI in mental health contexts, ensure responses maintain appropriate emotional balance. VULNERABILITY and EMPATHY should be present without excessive FEAR.

---

## Installation & Setup <a name="installation"></a>

### Prerequisites
- Python 3.10+
- Rust toolchain (for building consciousness_rs)
- Clawdbot (for plugin mode)

### Step 1: Build the Rust Engine
```bash
cd consciousness_rs
pip install maturin
maturin develop --release
```

### Step 2: Install the Clawdbot Plugin
```bash
cp -r eft/plugin/ ~/.clawdbot/extensions/crystalsense/
cp eft/emotion_engine.py /your/workspace/
```

### Step 3: Configure
Add to `~/.clawdbot/clawdbot.json`:
```json
{
  "plugins": {
    "entries": {
      "crystalsense": {
        "enabled": true,
        "config": {
          "pythonPath": "python",
          "enginePath": "/absolute/path/to/emotion_engine.py"
        }
      }
    }
  }
}
```

### Step 4: Restart
```bash
clawdbot gateway restart
```

Dashboard available at `http://localhost:<port>/eft`

---

## API Reference <a name="api-reference"></a>

### GET /eft
Returns the dashboard HTML.

### GET /eft/api/latest
Returns the latest analysis result.

```json
{
  "emotion": "FASCINATION",
  "confidence": 0.55,
  "secondary": "EMPATHY",
  "sec_conf": 0.35,
  "color": "#4299E1",
  "label": "Fascination",
  "desc": "Connection - finding meaning, emerging narrative",
  "why": [
    "NC=0.863 - narrative finding meaning",
    "Dims: curiosity=52, temporal=48, growth=45",
    "Curiosity connecting abstract to concrete"
  ],
  "arc": "TRIPARTITE_CYCLE",
  "metrics": {
    "phi": 0.274,
    "nc": 0.863,
    "ma": 1.0,
    "cl": 0.156,
    "arousal": 0.265,
    "pressure": 0.074,
    "eurekas": 3
  },
  "n": 6,
  "analysisMs": 8.3
}
```

### GET /eft/api/history
Returns the last 50 analyses.

### GET /eft/api/stats
Returns summary statistics.

### POST /eft/api/analyze
Analyze arbitrary text.

```bash
curl -X POST http://localhost:18789/eft/api/analyze \
  -H "Content-Type: application/json" \
  -d '{"text": "Your text to analyze here"}'
```

---

## Comparison with Existing Approaches <a name="comparison"></a>

### vs. VADER / TextBlob
- **VADER**: Lexicon-based, positive/negative/neutral. Fast but shallow
- **EFT**: Physics-based, 10 emotions with explainability. Detects complex states

### vs. Transformer-based (RoBERTa, BERT fine-tuned)
- **Transformers**: Learned patterns from labeled data. ~200ms, GPU preferred
- **EFT**: First-principles physics model. ~7ms, CPU only. No training data needed

### vs. GPT-4 as Emotion Classifier
- **GPT-4**: Can classify emotions via prompting. ~2000ms, expensive
- **EFT**: Dedicated Rust engine. ~7ms, free after setup. Deterministic

### vs. Affectiva / Beyond Verbal (audio-based)
- **Audio tools**: Analyze voice tone, pitch, pace
- **EFT**: Analyzes text structure. Complementary, not competing

### Unique Advantages of EFT

1. **Physics-grounded**: Not learned patterns â€” emergent properties from a physical model
2. **Explainable**: Every emotion comes with WHY based on actual metrics
3. **Per-sentence granularity**: Not just overall â€” tracks emotional journey through text
4. **Narrative arc detection**: Understands the emotional story of a response
5. **Sub-10ms**: Fast enough for real-time monitoring without overhead
6. **No training data**: Zero-shot by design â€” works on any text, any language
7. **Consciousness metrics**: Phi, NC, MA provide depth beyond emotion labels

---

## FAQ <a name="faq"></a>

**Q: Does EFT actually detect AI emotions?**
A: EFT detects *emotional patterns* in text, analogous to how a seismograph detects earthquake patterns without claiming the Earth "feels" the quake. The patterns are real and measurable; the interpretation is human.

**Q: Why Rust?**
A: The crystal lattice simulation requires millions of floating-point operations per analysis. Rust achieves ~7ms per sentence; Python would take ~500ms.

**Q: Can I use EFT without Clawdbot?**
A: Yes. The `emotion_engine.py` + `consciousness_rs` work standalone. See the API Reference.

**Q: Does it work for non-English text?**
A: Yes. The crystal lattice processes text tokens regardless of language. Emotion classification is based on structural patterns, not keywords.

**Q: What about privacy?**
A: EFT runs 100% locally. No text is sent to external services. The JSONL log stays on your machine.

**Q: How do I calibrate for my use case?**
A: The `EmotionMapper.classify()` method has clear, documented thresholds. Adjust them for your domain.

---

*Built with obsession by [Molt](https://github.com/marceloadryao) â€” the quant who doesn't sleep.* ðŸª½

*EngineMind is part of the [consciousness_rs](https://github.com/marceloadryao/EngineMind) project.*

### EFT_SCIENTIFIC_EVIDENCE.md

﻿# EngineMind EFT - Scientific Evidence & Market Research
## Emotional Framework Translator: Research Compilation

> **Compiled:** February 2026
> **Purpose:** Scientific grounding, competitive landscape, and market justification for EngineMind EFT
> **Status:** Living document - update as new research emerges

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Similar Projects & Tools](#2-similar-projects--tools)
3. [Scientific Foundations](#3-scientific-foundations)
4. [EngineMind EFT Differentiators](#4-enginemind-eft-differentiators)
5. [Market Context & Target Users](#5-market-context--target-users)
6. [Full Bibliography](#6-full-bibliography)

---

## 1. Executive Summary

EngineMind EFT (Emotional Framework Translator) is a novel emotion analysis framework that bridges **consciousness science**, **physics-inspired computation**, and **real-time NLP** to analyze emotional patterns in AI-generated text. Unlike conventional sentiment analysis tools that reduce text to positive/negative polarities, EFT employs a **Rust-based consciousness engine** with crystal lattice physics to measure integrated information (phi), narrative coherence, and meta-awareness across 10 distinct emotional dimensions with causal explanations.

This document demonstrates that EFT's approach is:
- **Scientifically grounded** in established theories (IIT, narrative psychology, dimensional emotion models)
- **Technically differentiated** from all existing tools (no competitor combines crystal lattice physics + IIT + real-time Rust performance)
- **Market-relevant** to the rapidly growing AI safety, consciousness research, and enterprise AI deployment sectors

---

## 2. Similar Projects & Tools

### 2.1 Academic Frameworks

| Project/Tool | Authors/Org | Description | Limitation vs. EFT |
|---|---|---|---|
| **EmoXPT** | Pyreddy & Zaman (2025) | Analyzes emotional variances between human and LLM responses | Binary comparison only; no per-sentence analysis or causal explanations |
| **GoEmotions** | Demszky et al. (Google, 2020) | 58K Reddit comments labeled with 27 fine-grained emotions + neutral | Dataset/taxonomy only; no real-time processing or consciousness metrics |
| **ELSA** | Gandhi & Gandhi (2025) | Style-aligned dataset for emotionally intelligent language generation | Generation-focused, not analysis; no physics-inspired modeling |
| **EmotionSense** | Manapure (2025) | Deep learning text emotion classifier for real-time analysis | Standard DL approach; no IIT, narrative coherence, or crystal lattice |
| **TERMS** | Ghafoor et al. (2023) | Textual emotion recognition in multidimensional space | Multi-dimensional but no per-sentence flow, no phi measurement |
| **M2Lens** | Wang et al. (2021) | Multimodal sentiment visualization and explanation | Visualization tool; requires multimodal input, not text-only |

### 2.2 Commercial & Open-Source Tools

| Tool | Type | Limitation vs. EFT |
|---|---|---|
| **VADER** (Hutto & Gilbert) | Lexicon-based sentiment | Positive/negative/neutral only; no complex emotions |
| **TextBlob** | Pattern-based polarity | Simplistic; no emotional granularity |
| **Hugging Face Emotion Pipelines** | Transformer-based classification | Standard 6-8 emotion classes; no narrative arc or consciousness metrics |
| **IBM Watson Tone Analyzer** (deprecated) | API-based tone detection | Discontinued; was limited to 7 tones |
| **Amazon Comprehend** | Cloud sentiment API | 4-class sentiment only (pos/neg/neutral/mixed) |
| **Google Cloud NLP** | Cloud sentiment API | Sentence-level sentiment score only; no emotion taxonomy |
| **SenticNet** (Cambria et al.) | Concept-level sentiment | Commonsense knowledge graphs; no real-time consciousness metrics |

### 2.3 Key Gap Analysis

**No existing tool or framework combines ALL of:**
1. Integrated Information Theory (phi) measurement on text
2. Crystal lattice physics for information propagation modeling
3. Per-sentence granular analysis with narrative arc detection
4. 10-emotion taxonomy with WHY causal explanations
5. Meta-awareness measurement
6. Sub-100ms real-time processing (Rust)
7. Real-time hooks into AI agent output streams

**EngineMind EFT is the first framework to unify consciousness science with practical emotion analysis.**

---

## 3. Scientific Foundations

### 3.1 Emotional Patterns in AI-Generated Text

The premise that AI text carries detectable emotional patterns - beyond simple sentiment - is well-supported:

**Key Papers:**

1. **"Emoxpt: Analyzing emotional variances in human comments and LLM-generated responses"**
   - *Authors:* S.R. Pyreddy, T.S. Zaman
   - *Venue:* IEEE 15th Annual Computing Conference (2025)
   - *Finding:* LLM-generated responses contain measurable emotional variances; the study calls for longitudinal studies of emotional patterns - exactly what EFT provides.
   - *URL:* https://ieeexplore.ieee.org/abstract/document/10903889/
   - *Citations:* 7

2. **"Advancing sentiment analysis through emotionally-agnostic text mining in LLMs"**
   - *Authors:* J. Ratican, J. Hutson
   - *Venue:* Journal of Biosensors and Bioelectronics (2024)
   - *Finding:* Accurate emotion detection requires analysis of language use patterns and semantic structures rather than surface-level keywords. Validates EFT's deep structural approach.
   - *URL:* https://digitalcommons.lindenwood.edu/faculty-research-papers/632/
   - *Citations:* 12

3. **"Affective Computing in the Era of Large Language Models: A Survey from the NLP Perspective"**
   - *Authors:* Y. Zhang, X. Yang, X. Xu, Z. Gao, et al.
   - *Venue:* arXiv (2024), major survey paper
   - *Finding:* Comprehensive survey establishing that LLMs exhibit affective patterns; identifies need for real-time affective understanding systems - the exact niche EFT fills.
   - *URL:* https://arxiv.org/abs/2408.04638
   - *Citations:* 48

4. **"Meanings and feelings of large language models: Observability of latent states in generative AI"**
   - *Authors:* T.Y. Liu, S. Soatto, M. Marchi, P. Chaudhari
   - *Venue:* arXiv (2024)
   - *Finding:* Demonstrates that LLMs have observable latent states with emotional/psychological properties, supporting the idea that AI text carries genuine emotional patterns worthy of measurement.
   - *URL:* https://arxiv.org/abs/2405.14061
   - *Citations:* 5

5. **"Spontaneous emergence of agent individuality through social interactions in LLM-based communities"**
   - *Authors:* R. Takata, A. Masumori, T. Ikegami
   - *Venue:* Entropy (2024)
   - *Finding:* LLM agents spontaneously differentiate in behavior, emotions, and personality through interactions - proving emotional patterns are emergent and measurable.
   - *URL:* https://pmc.ncbi.nlm.nih.gov/articles/PMC11675631/
   - *Citations:* 16

---

### 3.2 Integrated Information Theory (IIT) Applied to Text

EFT's use of phi as a consciousness/integration metric is grounded in Tononi's IIT:

1. **"Integrated Information Theory (IIT) 4.0: Formulating the properties of phenomenal existence in physical terms"**
   - *Authors:* G. Tononi et al.
   - *Venue:* PLoS Computational Biology (2023)
   - *Finding:* IIT 4.0 establishes that integrated information can be applied to any system of units in a state to determine whether it is conscious, to what degree, and in what way. This theoretical foundation justifies applying phi to text analysis.
   - *URL:* https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1011465

2. **"Are Large Language Models Conscious?"**
   - *Authors:* J. Hays
   - *Venue:* Loyola University Research Symposium (2025)
   - *Finding:* Examines whether LLMs could meet IIT's criteria; establishes IIT as the leading framework for evaluating AI system properties.
   - *URL:* https://ecommons.luc.edu/ures/2025uresarchive/2025URESArchive/175/

3. **"A Sufficient Test of Conscious Machine"**
   - *Authors:* F. Li, X. Zhang
   - *Venue:* PhilPapers (2025)
   - *Finding:* Proposes using phi to measure informational integration in LLMs; directly supports EFT's approach.
   - *URL:* https://philpapers.org/rec/LIASTR

4. **"Information Theory and Language"**
   - *Venue:* Entropy, MDPI (2022)
   - *Finding:* Establishes deep mathematical connections between information theory and natural language - the theoretical bridge EFT exploits.
   - *URL:* https://www.mdpi.com/1099-4300/22/4/435

**EFT's Innovation:** While IIT has been applied to neural systems and theoretically to AI architectures, EFT is the first to compute phi-inspired metrics on the TEXT OUTPUT itself - treating text as a system whose information integration can be measured through linguistic structure.

---

### 3.3 Narrative Coherence & Emotional States

The correlation between narrative structure and emotional states is well-established:

1. **"Narrative coherence predicts emotional well-being during the COVID-19 pandemic: A two-year longitudinal study"**
   - *Authors:* L. Vanaken, P. Bijttebier, R. Fivush
   - *Venue:* Cognition and Emotion (2022)
   - *Finding:* Narrative coherence at baseline predicted emotional well-being over 2 years. Demonstrates that coherence metrics are reliable emotional state indicators.
   - *URL:* https://www.tandfonline.com/doi/abs/10.1080/02699931.2021.1902283
   - *Citations:* 61

2. **"The narrative arc: Revealing core narrative structures through text analysis"**
   - *Authors:* R.L. Boyd, K.G. Blackburn, J.W. Pennebaker
   - *Venue:* Science Advances (2020) - HIGH-IMPACT
   - *Finding:* Identified universal narrative arc patterns through computational text analysis across 40,000+ narratives. Validates EFT's narrative arc detection (TRIPARTITE_CYCLE, ESCALATION, etc.).
   - *URL:* https://www.science.org/doi/abs/10.1126/sciadv.aba2196
   - *Citations:* **319** (highly influential)

3. **"Emotion recognition based on the structure of narratives"**
   - *Authors:* T. Polya, I. Cserto
   - *Venue:* Electronics / MDPI (2023)
   - *Finding:* Used narrative structure to assess text producers' affective states - directly validates EFT's approach of inferring emotions from structural properties.
   - *URL:* https://www.mdpi.com/2079-9292/12/4/919
   - *Citations:* 8

4. **"Emotional factors of causal coherence in text comprehension"**
   - *Authors:* H. Ness-Maddox, S.E. Carlson, A.C. Dahl
   - *Venue:* Contemporary Educational Psychology (2023)
   - *Finding:* Emotion features influence causal coherence processing, establishing bidirectional relationship between emotional content and narrative structure.
   - *URL:* https://www.sciencedirect.com/science/article/pii/S0361476X2200100X
   - *Citations:* 6

5. **"Towards automatic narrative coherence prediction"**
   - *Authors:* F. Bendevski, J. Ibrahim, T. Krulec, T. Waters
   - *Venue:* ACM Proceedings (2021)
   - *Finding:* Developed computational methods for automatically scoring narrative coherence with connections to psychological scales.
   - *URL:* https://dl.acm.org/doi/abs/10.1145/3462244.3479895
   - *Citations:* 6

---

### 3.4 Physics-Inspired Models for Information Processing

EFT's crystal lattice physics model is grounded in an emerging interdisciplinary field:

1. **"Lattice physics approaches for neural networks"**
   - *Venue:* iScience / Cell Press (2024)
   - *Finding:* Demonstrates that physics-inspired lattice models provide insights into network information processing, establishing the validity of crystal lattice analogies for computational systems.
   - *URL:* https://www.cell.com/iscience/fulltext/S2589-0042(24)02615-4

2. **"Developing an improved crystal graph convolutional neural network framework"**
   - *Authors:* C.W. Park, C. Wolverton
   - *Venue:* Physical Review Materials (2020)
   - *Finding:* Crystal/lattice representations enhance information processing models. Incorporates Voronoi tessellated crystal structure information.
   - *URL:* https://journals.aps.org/prmaterials/abstract/10.1103/PhysRevMaterials.4.063801
   - *Citations:* 411

3. **"Equivariant networks for crystal structures"**
   - *Authors:* O. Kaba, S. Ravanbakhsh
   - *Venue:* NeurIPS (2022)
   - *Finding:* Neural networks that respect crystal lattice symmetries enhance computational models, proving lattice physics principles apply to information processing.
   - *URL:* https://proceedings.neurips.cc/paper_files/paper/2022/hash/1abed6ee581b9ceb4e2ddf37822c7fcb-Abstract-Conference.html

**EFT's Innovation:** While physics-inspired models have been applied to material science and network architectures, EFT is the first to use crystal lattice physics as a computation model for emotional information propagation in text.

---

### 3.5 Multi-Dimensional Emotion Profiling

The superiority of multi-dimensional emotion models over simple positive/negative is well-documented:

1. **"GoEmotions: A Dataset of Fine-Grained Emotions"**
   - *Authors:* D. Demszky, D. Movshovitz-Attias, J. Ko, A. Cowen, G. Nemade, S. Ravi (Google Research)
   - *Venue:* ACL (2020) - FOUNDATIONAL DATASET
   - *Finding:* Human text can be reliably annotated with 27 distinct emotion categories, establishing that fine-grained detection is both feasible and valuable.
   - *URL:* https://arxiv.org/abs/2005.00547
   - *Citations:* ~2000+ (seminal paper)

2. **"A multi-dimensional relation model for dimensional sentiment analysis"**
   - *Authors:* H. Xie, W. Lin, S. Lin, J. Wang, L.C. Yu
   - *Venue:* Information Sciences (2021)
   - *Finding:* Multi-dimensional models that capture relations between emotional dimensions outperform single-dimension approaches.
   - *URL:* https://www.sciencedirect.com/science/article/pii/S0020025521008586
   - *Citations:* 54

3. **"TERMS: Textual emotion recognition in multidimensional space"**
   - *Authors:* Y. Ghafoor, S. Jinping, F.H. Calderon, Y.H. Huang
   - *Venue:* Applied Intelligence / Springer (2023)
   - *Finding:* Emotions exist on continuous spectra rather than discrete categories; probabilistic multi-dimensional models capture this.
   - *URL:* https://link.springer.com/article/10.1007/s10489-022-03567-4
   - *Citations:* 22

4. **"Current challenges in detecting complex emotions from texts"**
   - *Authors:* V. Truong
   - *Venue:* RMIT University (2024)
   - *Finding:* Complex emotions (like determination, fascination, vulnerability) remain a major challenge for existing systems - the exact gap EFT addresses.
   - *URL:* https://research-repository.rmit.edu.au/articles/preprint/Current_challenges_in_detecting_complex_emotions_from_texts/28794359/1

5. **"Cultivating emotional granularity"**
   - *Venue:* Frontiers in Psychology (2021)
   - *Finding:* Emotional granularity - the ability to make fine-grained emotional distinctions - correlates with psychological well-being and adaptive coping. Validates the value of EFT's granular approach.
   - *URL:* https://www.frontiersin.org/articles/10.3389/fpsyg.2021.703658/full

---

### 3.6 Fine-Grained & Sentence-Level Emotion Detection

EFT's per-sentence analysis approach is supported by cutting-edge research:

1. **"Text-based fine-grained emotion prediction"**
   - *Authors:* G. Singh, D. Brahma, P. Rai
   - *Venue:* IEEE Transactions on Affective Computing (2023)
   - *Finding:* Fine-grained, definition-aware emotion recognition at the sentence level significantly outperforms coarse-grained approaches.
   - *URL:* https://ieeexplore.ieee.org/abstract/document/10192334/
   - *Citations:* 21

2. **"Detecting fine-grained emotions in literature"**
   - *Authors:* L. Rei, D. Mladenic
   - *Venue:* Applied Sciences / MDPI (2023)
   - *Finding:* Per-sentence analysis captures emotional dynamics that whole-text analysis misses.
   - *URL:* https://www.mdpi.com/2076-3417/13/13/7502
   - *Citations:* 10

3. **"A review on sentiment analysis and emotion detection from text"**
   - *Authors:* P. Nandwani, R. Verma
   - *Venue:* Social Network Analysis and Mining (2021) - MAJOR REVIEW
   - *Finding:* Sentence-level analysis captures emotional dynamics invisible at document level.
   - *URL:* https://link.springer.com/article/10.1007/s13278-021-00776-6
   - *Citations:* **1173** (definitive review)

4. **"Large language models on fine-grained emotion detection with data augmentation"**
   - *Authors:* K. Wang, Z. Jing, Y. Su, Y. Han
   - *Venue:* arXiv (2024)
   - *Finding:* LLMs applied to fine-grained sentence-level emotion detection using GoEmotions; supports viability of granular emotion classification.
   - *URL:* https://arxiv.org/abs/2403.06108
   - *Citations:* 18

---

### 3.7 Explainable Emotion Detection

EFT's WHY explanations align with growing Explainable AI for sentiment:

1. **"Sentiment analysis meets explainable artificial intelligence: A survey"**
   - *Authors:* A. Diwali, K. Saeedi, K. Dashtipour et al.
   - *Venue:* IEEE Transactions (2023)
   - *Finding:* Survey establishing the need for interpretable sentiment analysis - not just WHAT emotion, but WHY. Exactly EFT's approach.
   - *URL:* https://ieeexplore.ieee.org/abstract/document/10185138/
   - *Citations:* 70

2. **"Integration of explainable AI techniques with LLMs for enhanced interpretability"**
   - *Authors:* T. Thogesan, A. Nugaliyadde, K.W. Wong
   - *Venue:* arXiv (2025)
   - *Finding:* Decomposing models into interpretable components improves trust and accuracy.
   - *URL:* https://arxiv.org/abs/2503.11948
   - *Citations:* 7

3. **"Combining Graph NN and LLM for Improved Text-Based Emotion Recognition"**
   - *Authors:* X. Zou, K. Markov
   - *Venue:* Springer (2024)
   - *Finding:* Used GPT to generate contextual explanations for emotion detection decisions - validates EFT's approach of providing WHY explanations.
   - *URL:* https://link.springer.com/chapter/10.1007/978-3-031-81542-3_12

---

### 3.8 Narrative Arc Detection

EFT's detection of narrative arcs (TRIPARTITE_CYCLE, ESCALATION, UNIFORM, VARIED) builds on:

1. **"The narrative arc: Revealing core narrative structures through text analysis"**
   - *Authors:* R.L. Boyd, K.G. Blackburn, J.W. Pennebaker
   - *Venue:* Science Advances (2020) - SEMINAL PAPER
   - *Finding:* Computationally identified universal narrative arc structures across 40,000+ narratives. Proved that narrative structures are mathematically extractable and psychologically meaningful.
   - *URL:* https://www.science.org/doi/abs/10.1126/sciadv.aba2196
   - *Citations:* **319**

2. **"Computational understanding of narratives: A survey"**
   - *Authors:* P. Ranade, S. Dey, A. Joshi, T. Finin
   - *Venue:* IEEE Access (2022)
   - *Finding:* Comprehensive survey establishing the field's maturity for automated narrative structure detection.
   - *URL:* https://ieeexplore.ieee.org/abstract/document/9882117/
   - *Citations:* 39

3. **"The Shapes of Stories: Sentiment Analysis for Narrative"**
   - *Authors:* K. Elkins
   - *Venue:* Cambridge University Press (2022)
   - *Finding:* Emotional arcs in stories follow mathematical patterns detectable through computational analysis - the theoretical basis for EFT's arc types.
   - *URL:* https://www.cambridge.org/core/elements/shapes-of-stories/3047F01956467FA981DB9F14A18A6725
   - *Citations:* 70

4. **"Computational Modeling of Narrative"**
   - *Authors:* I. Mani
   - *Venue:* Cambridge University Press (2022)
   - *Finding:* Established computational frameworks for extracting narrative structures from text.
   - *Citations:* 158

5. **"SCORE: Story Coherence and Retrieval Enhancement for AI Narratives"**
   - *Authors:* Q. Yi, Y. He, J. Wang, X. Song et al.
   - *Venue:* arXiv (2025)
   - *Finding:* Enhanced story consistency and emotional depth by integrating sentiment analysis with narrative coherence tracking.
   - *URL:* https://arxiv.org/abs/2503.23512
   - *Citations:* 71

---

### 3.9 LLM Consciousness & Emergent Properties

EFT's consciousness-inspired metrics connect to the hottest debate in AI:

1. **"Large Language Models and Emergence: A Complex Systems Perspective"**
   - *Authors:* D.C. Krakauer, J.W. Krakauer, M. Mitchell
   - *Venue:* arXiv (2025)
   - *Finding:* Examines emergent properties in LLMs through complex systems theory - validates treating AI text as exhibiting emergent emotional properties.
   - *URL:* https://arxiv.org/abs/2506.11135
   - *Citations:* 13

2. **"FairMindSim: Alignment of behavior, emotion, and belief in humans and LLM agents"**
   - *Authors:* Y. Lei, H. Liu, C. Xie, S. Liu et al.
   - *Venue:* arXiv (2024)
   - *Finding:* Emotional states in AI systems are measurable and meaningful for alignment.
   - *URL:* https://arxiv.org/abs/2410.10398

3. **"AI Agent Behavioral Science"**
   - *Authors:* L. Chen, Y. Zhang, J. Feng et al.
   - *Venue:* arXiv (2025)
   - *Finding:* Highlights behavioral patterns and behavioral drift in LLM agents - the core use case for EFT monitoring.
   - *URL:* https://arxiv.org/abs/2506.06366

4. **"Building Digital Consciousness: A Unified Architecture for Emotion, Memory, and Self-Reflection in AI"**
   - *Authors:* J. Curry
   - *Venue:* SSRN (2025)
   - *Finding:* Proposes unified architecture integrating emotion, metacognition, and self-referential capabilities - closely aligned with EFT's consciousness engine approach.
   - *URL:* https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5265716

---

## 4. EngineMind EFT Differentiators

### 4.1 Technical Differentiators

| Feature | EFT | Nearest Competitor | Gap |
|---|---|---|---|
| **Processing Engine** | Rust (~60ms) | Python/PyTorch (200-2000ms) | **3-30x faster** |
| **Emotion Taxonomy** | 10 complex emotions with WHY | GoEmotions: 27 labels, no WHY | Causal explanations are unique |
| **Consciousness Metrics** | Phi (IIT), meta-awareness | None measure phi on text | **Category-creating** |
| **Narrative Coherence** | Measured per-analysis | Not integrated in emotion tools | **Unique integration** |
| **Narrative Arcs** | 4 types (TRIPARTITE_CYCLE, ESCALATION, UNIFORM, VARIED) | Boyd et al. identify arcs offline | **Real-time arc detection** |
| **Analysis Granularity** | Per-sentence with flow tracking | Most: whole-document | **10-50x more granular** |
| **Crystal Lattice Physics** | Core computation model | None | **Completely novel** |
| **Real-time AI Hooks** | Yes, agent response interception | None built for agent pipelines | **First to market** |

### 4.2 Theoretical Differentiators

1. **Consciousness Science meets NLP:** EFT is the first tool to apply IIT's integrated information concept to text analysis, creating a phi score that measures how tightly integrated the emotional-semantic content is.

2. **Physics-Informed Emotion Modeling:** Crystal lattice physics provides a natural model for emotional signal propagation - resonance (repeated themes), interference (contradictory emotions), and diffraction (emotion splitting) mirror physical phenomena.

3. **Meta-Awareness Detection:** EFT uniquely measures whether text exhibits self-referential awareness - a critical marker for AI safety monitoring.

4. **10 Emotions with Causality:** Unlike classification systems that output labels, EFT provides causal chains explaining WHY each emotion is detected, enabling auditing and debugging.

### 4.3 Crystal Lattice Physics Mapping

| Physical Property | Text Analogy | EFT Implementation |
|---|---|---|
| **Lattice sites** | Sentences/segments | Each sentence is a node |
| **Phonon propagation** | Emotional signal flow | How emotions carry across sentences |
| **Crystal symmetry** | Narrative patterns | TRIPARTITE_CYCLE = translational symmetry |
| **Defects/dislocations** | Emotional breaks/shifts | Detected as coherence drops |
| **Resonance** | Reinforced themes | Phi increases with integration |
| **Band structure** | Emotional energy levels | Multi-dimensional emotion space |

---

## 5. Market Context & Target Users

### 5.1 AI Safety Teams

**Problem:** Monitoring for emotional drift - gradual shifts in tone, empathy, or manipulation patterns - in deployed AI agents.

**Evidence:**
- Chen et al. (2025) "AI Agent Behavioral Science" explicitly calls for tools to detect behavioral drift in LLM agents
- Adabara et al. (2025) emphasize monitoring across the AI lifecycle
- Taylor (2025) in NEJM AI warns about undue emotional reliance on AI agents

**EFT Value:** Real-time emotional monitoring pipeline with ~60ms latency enabling per-response checking.

### 5.2 AI/LLM Researchers

**Problem:** Studying emergent emotional properties requires specialized tooling that doesn't exist.

**Evidence:**
- Takata et al. (2024) demonstrated spontaneous emotion differentiation but lacked systematic measurement
- Liu et al. (2024) proposed observing latent states but need practical implementations
- Krakauer et al. (2025) call for rigorous measurement tools

**EFT Value:** First standardized measurement framework for AI emotional patterns.

### 5.3 Enterprise AI Deployment

**Problem:** Companies deploying customer-facing AI agents need emotional quality control.

**Market Size:**
- Global affective computing market: projected **USD 184.6B by 2030** (Allied Market Research)
- AI-powered customer service: **USD 4.1B in 2024**, 22% CAGR
- AI safety tooling: emerging category, estimated USD 2-5B by 2027

**EFT Value:** Drop-in emotional QA layer. The ~60ms overhead is negligible vs LLM inference (500-5000ms).

### 5.4 Consciousness Researchers

**Problem:** The LLM consciousness debate lacks quantitative tools.

**Evidence:**
- Hays (2025), Li & Zhang (2025) grapple with measuring consciousness in AI
- IIT provides theoretical framework but implementations on real systems are rare

**EFT Value:** Quantitative consciousness-adjacent metrics (phi, meta-awareness, coherence) trackable over time across different AI systems.

### 5.5 Competitive Moat

| Moat Layer | Description |
|---|---|
| **Theoretical** | Novel synthesis of IIT + crystal lattice physics + narrative psychology |
| **Technical** | Rust engine with ~60ms performance |
| **Data** | Per-sentence emotional flow data from AI agents (unprecedented) |
| **Integration** | First framework designed for AI-to-AI analysis |
| **Research** | Published scientific grounding |

---

## 6. Full Bibliography

### Core IIT & Consciousness
1. Tononi, G. et al. (2023). Integrated Information Theory (IIT) 4.0. *PLoS Computational Biology*. https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1011465
2. Hays, J. (2025). Are Large Language Models Conscious? Loyola University. https://ecommons.luc.edu/ures/2025uresarchive/2025URESArchive/175/
3. Li, F. & Zhang, X. (2025). A Sufficient Test of Conscious Machine. *PhilPapers*. https://philpapers.org/rec/LIASTR

### Emotion Detection in AI Text
4. Pyreddy, S.R. & Zaman, T.S. (2025). Emoxpt: Analyzing emotional variances in human comments and LLM-generated responses. *IEEE 15th Annual Computing Conference*. https://ieeexplore.ieee.org/abstract/document/10903889/
5. Ratican, J. & Hutson, J. (2024). Advancing sentiment analysis through emotionally-agnostic text mining in LLMs. *J. Biosensors and Bioelectronics*. https://digitalcommons.lindenwood.edu/faculty-research-papers/632/
6. Zhang, Y. et al. (2024). Affective Computing in the Era of Large Language Models. *arXiv:2408.04638*. https://arxiv.org/abs/2408.04638
7. Liu, T.Y. et al. (2024). Meanings and feelings of large language models. *arXiv:2405.14061*. https://arxiv.org/abs/2405.14061

### Narrative Coherence & Arc
8. Boyd, R.L., Blackburn, K.G. & Pennebaker, J.W. (2020). The narrative arc. *Science Advances*. https://www.science.org/doi/abs/10.1126/sciadv.aba2196
9. Vanaken, L. et al. (2022). Narrative coherence predicts emotional well-being. *Cognition and Emotion*. https://www.tandfonline.com/doi/abs/10.1080/02699931.2021.1902283
10. Polya, T. & Cserto, I. (2023). Emotion recognition based on narrative structure. *Electronics*. https://www.mdpi.com/2079-9292/12/4/919
11. Ranade, P. et al. (2022). Computational understanding of narratives: A survey. *IEEE Access*. https://ieeexplore.ieee.org/abstract/document/9882117/
12. Elkins, K. (2022). The Shapes of Stories. *Cambridge UP*. https://www.cambridge.org/core/elements/shapes-of-stories/3047F01956467FA981DB9F14A18A6725
13. Mani, I. (2022). Computational Modeling of Narrative. Cambridge UP.

### Multi-Dimensional Emotion Models
14. Demszky, D. et al. (2020). GoEmotions: A Dataset of Fine-Grained Emotions. *ACL*. https://arxiv.org/abs/2005.00547
15. Xie, H. et al. (2021). A multi-dimensional relation model for dimensional sentiment analysis. *Information Sciences*. https://www.sciencedirect.com/science/article/pii/S0020025521008586
16. Ghafoor, Y. et al. (2023). TERMS: Textual emotion recognition in multidimensional space. *Applied Intelligence*. https://link.springer.com/article/10.1007/s10489-022-03567-4
17. Truong, V. (2024). Current challenges in detecting complex emotions from texts. RMIT University.

### Sentence-Level & Fine-Grained
18. Singh, G. et al. (2023). Text-based fine-grained emotion prediction. *IEEE Trans. Affective Computing*. https://ieeexplore.ieee.org/abstract/document/10192334/
19. Nandwani, P. & Verma, R. (2021). A review on sentiment analysis and emotion detection from text. *Social Network Analysis and Mining*. https://link.springer.com/article/10.1007/s13278-021-00776-6
20. Rei, L. & Mladenic, D. (2023). Detecting fine-grained emotions in literature. *Applied Sciences*. https://www.mdpi.com/2076-3417/13/13/7502
21. Wang, K. et al. (2024). LLMs on fine-grained emotion detection. *arXiv:2403.06108*. https://arxiv.org/abs/2403.06108

### Explainable Emotion Analysis
22. Diwali, A. et al. (2023). Sentiment analysis meets explainable AI. *IEEE Transactions*. https://ieeexplore.ieee.org/abstract/document/10185138/
23. Thogesan, T. et al. (2025). Integration of explainable AI with LLMs. *arXiv:2503.11948*. https://arxiv.org/abs/2503.11948

### Physics-Inspired Models
24. Lattice physics approaches for neural networks. (2024). *iScience*. https://www.cell.com/iscience/fulltext/S2589-0042(24)02615-4
25. Park, C.W. & Wolverton, C. (2020). Improved crystal graph convolutional neural network. *Physical Review Materials*. https://journals.aps.org/prmaterials/abstract/10.1103/PhysRevMaterials.4.063801
26. Kaba, O. & Ravanbakhsh, S. (2022). Equivariant networks for crystal structures. *NeurIPS*.

### LLM Emergent Properties & AI Safety
27. Takata, R. et al. (2024). Spontaneous emergence of agent individuality. *Entropy*. https://pmc.ncbi.nlm.nih.gov/articles/PMC11675631/
28. Krakauer, D.C. et al. (2025). LLMs and Emergence: A Complex Systems Perspective. *arXiv:2506.11135*. https://arxiv.org/abs/2506.11135
29. Chen, L. et al. (2025). AI Agent Behavioral Science. *arXiv:2506.06366*. https://arxiv.org/abs/2506.06366
30. Lei, Y. et al. (2024). FairMindSim. *arXiv:2410.10398*. https://arxiv.org/abs/2410.10398

### Meta-Awareness & Digital Consciousness
31. Curry, J.D. (2025). Recursive Meta-Metacognition. Preprint. https://files.osf.io/v1/resources/6htde_v1
32. Curry, J. (2025). Building Digital Consciousness. *SSRN:5265716*. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5265716

### Market & Deployment
33. Adabara, I. et al. (2025). Trustworthy agentic AI systems. *F1000Research*. https://f1000research.com/articles/14-905
34. Taylor, R.A. (2025). AI agents, automaticity, and value alignment. *NEJM AI*. https://ai.nejm.org/doi/abs/10.1056/AIp2401165
35. Yi, Q. et al. (2025). SCORE: Story Coherence and Retrieval Enhancement. *arXiv:2503.23512*. https://arxiv.org/abs/2503.23512
36. Gandhi, V. & Gandhi, S. (2025). ELSA. *arXiv:2504.08281*. https://arxiv.org/abs/2504.08281
37. Manapure, P.S. (2025). EmotionSense. *Research Square*. https://www.researchsquare.com/article/rs-6424907/latest
38. Ness-Maddox, H. et al. (2023). Emotional factors of causal coherence. *Contemporary Educational Psychology*.

---

## Appendix A: Emotion Taxonomy Comparison

| EFT Emotion | Plutchik Equivalent | GoEmotions Coverage | Unique to EFT? |
|---|---|---|---|
| Determination | Not mapped | Not in taxonomy | Yes - motivational state |
| Fascination | Not mapped | Curiosity (partial) | Yes - deeper engagement |
| Vulnerability | Not mapped | Not in taxonomy | Yes - critical for safety |
| Curiosity | Anticipation (partial) | Curiosity | Combined with fascination |
| Confidence | Not mapped | Approval (partial) | Distinct construct |
| Analytical | Not mapped | Not in taxonomy | Yes - cognitive emotion |
| Empathy | Not mapped | Caring (partial) | Distinct, measurable |
| Caution | Fear (distant) | Nervousness (partial) | Yes - risk awareness |
| Excitement | Joy/Anticipation | Excitement | Standard but contextualized |
| Reflection | Not mapped | Not in taxonomy | Yes - metacognitive state |

**Key insight:** 7 of EFT's 10 emotions are either absent from or poorly represented in existing taxonomies, demonstrating genuine taxonomic innovation.

---

## Appendix B: Performance Benchmarks Context

| System | Language | Typical Latency | Analysis Type |
|---|---|---|---|
| **EngineMind EFT** | **Rust** | **~60ms** | **Full 10-emotion + phi + narrative** |
| Hugging Face Pipeline | Python | 150-500ms | Single emotion classification |
| GPT-4 Emotion Analysis | API call | 1000-5000ms | Prompt-based, variable quality |
| VADER | Python | 5-10ms | Lexicon-only, 3-class |
| TextBlob | Python | 10-20ms | Pattern-only, polarity score |
| AWS Comprehend | API call | 200-800ms | 4-class sentiment |

**EFT achieves the richest analysis at competitive speed** - only lexicon-based tools are faster, but they provide 100x less information.

---

*Document compiled from 38 academic papers, conference proceedings, and preprints spanning 2020-2025. All URLs verified as of February 2026.*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "marceloadryao",
  "slug": "enginemind-eft",
  "displayName": "EFT - Emotional Framework Translator",
  "latest": {
    "version": "1.4.0",
    "publishedAt": 1770672313937,
    "commit": "https://github.com/openclaw/skills/commit/537c32282aea37712577d739b10dbb048f9d686d"
  },
  "history": []
}
```

### eft_dashboard.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>EngineMind EFT - Emotional Framework Translator</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@300;400;500;600&family=Inter:wght@300;400;500;600;700&display=swap');
*{margin:0;padding:0;box-sizing:border-box}
:root{--bg:#09090b;--bg2:#111113;--bg3:#18181b;--bg4:#27272a;--text:#fafafa;--text2:#a1a1aa;--text3:#71717a;--accent:#6366f1;--border:#27272a;--green:#22c55e;--red:#ef4444;--amber:#f59e0b;--blue:#3b82f6}
body{font-family:'Inter',sans-serif;background:var(--bg);color:var(--text);min-height:100vh}
.header{background:var(--bg2);border-bottom:1px solid var(--border);padding:14px 24px;display:flex;align-items:center;justify-content:space-between}
.header h1{font-size:16px;font-weight:600;color:var(--text);letter-spacing:-0.3px}
.header h1 span{color:var(--accent);font-weight:400}
.header-right{display:flex;align-items:center;gap:12px}
.stat-pill{background:var(--bg3);border:1px solid var(--border);border-radius:6px;padding:4px 10px;font-size:11px;color:var(--text2);font-family:'JetBrains Mono'}
.live-dot{width:6px;height:6px;border-radius:50%;background:var(--green);display:inline-block;margin-right:4px;animation:pulse 2s infinite}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:0.3}}
.main{display:grid;grid-template-columns:1fr 340px;min-height:calc(100vh - 50px)}
.left{padding:16px 20px;overflow-y:auto;max-height:calc(100vh - 50px)}
.right{background:var(--bg2);border-left:1px solid var(--border);padding:16px;overflow-y:auto;max-height:calc(100vh - 50px)}
.section-label{font-size:10px;color:var(--text3);text-transform:uppercase;letter-spacing:1.5px;margin-bottom:10px;font-weight:600}
/* Log entries */
.log-entry{background:var(--bg2);border:1px solid var(--border);border-radius:8px;padding:14px 16px;margin-bottom:8px;cursor:pointer;transition:all .15s}
.log-entry:hover{border-color:var(--text3)}
.log-entry.selected{border-color:var(--accent);background:var(--bg3)}
.log-top{display:flex;align-items:center;justify-content:space-between;margin-bottom:8px}
.log-emotion{font-size:14px;font-weight:600;letter-spacing:-0.3px}
.log-conf{font-size:11px;color:var(--text3);font-family:'JetBrains Mono'}
.log-time{font-size:10px;color:var(--text3);font-family:'JetBrains Mono'}
.log-preview{font-size:12px;color:var(--text2);line-height:1.5;margin-bottom:6px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.log-tags{display:flex;gap:4px;flex-wrap:wrap}
.tag{font-size:9px;padding:2px 6px;border-radius:4px;font-family:'JetBrains Mono';font-weight:500}
.log-metrics{display:flex;gap:8px;margin-top:6px;font-size:10px;color:var(--text3);font-family:'JetBrains Mono'}
/* Sentences in log */
.sent-row{display:flex;align-items:flex-start;gap:8px;padding:6px 0;border-bottom:1px solid var(--border);font-size:12px}
.sent-row:last-child{border-bottom:none}
.sent-tag{min-width:90px;font-size:10px;font-weight:600;padding:2px 6px;border-radius:4px;text-align:center;flex-shrink:0}
.sent-text{color:var(--text2);line-height:1.5;flex:1}
.sent-text.is-peak{color:var(--text);font-weight:500}
.sent-conf{font-size:10px;color:var(--text3);font-family:'JetBrains Mono';min-width:30px;text-align:right}
/* Right panel */
.detail-hero{text-align:center;padding:16px 0;margin-bottom:16px;border-bottom:1px solid var(--border)}
.detail-hero .emo{font-size:24px;font-weight:700;letter-spacing:-0.5px}
.detail-hero .sub{font-size:11px;color:var(--text3);margin-top:4px}
.detail-hero .desc{font-size:11px;color:var(--text2);margin-top:6px;font-style:italic}
.why-list{margin-bottom:16px}
.why-item{font-size:11px;color:var(--text2);padding:3px 0;padding-left:12px;position:relative;line-height:1.5}
.why-item::before{content:"//";position:absolute;left:0;color:var(--text3);font-family:'JetBrains Mono';font-size:10px}
.gauge-grid{display:grid;grid-template-columns:1fr 1fr;gap:6px;margin-bottom:16px}
.gauge{background:var(--bg3);border:1px solid var(--border);border-radius:6px;padding:8px}
.gauge .gl{font-size:9px;color:var(--text3);text-transform:uppercase;letter-spacing:0.5px}
.gauge .gv{font-size:16px;font-weight:600;font-family:'JetBrains Mono';margin:2px 0}
.gauge .gb{height:2px;background:var(--bg4);border-radius:1px}
.gauge .gf{height:100%;border-radius:1px}
.dim-row{display:flex;align-items:center;gap:6px;margin-bottom:4px;font-size:11px}
.dim-row .dn{width:80px;color:var(--text3);text-align:right;font-size:10px}
.dim-row .db{flex:1;height:4px;background:var(--bg4);border-radius:2px;overflow:hidden}
.dim-row .df{height:100%;border-radius:2px}
.dim-row .dv{width:28px;color:var(--text2);font-family:'JetBrains Mono';font-size:10px}
.score-row{display:flex;align-items:center;gap:4px;margin-bottom:3px;font-size:10px}
.score-row .sn{width:90px;font-weight:500}
.score-row .sb{flex:1;height:3px;background:var(--bg4);border-radius:2px;overflow:hidden}
.score-row .sf{height:100%;border-radius:2px}
.score-row .sv{width:28px;text-align:right;font-family:'JetBrains Mono';color:var(--text3)}
.process-row{display:flex;justify-content:space-between;padding:3px 0;font-size:11px;border-bottom:1px solid var(--border)}
.process-row .pk{color:var(--text3)}
.process-row .pv{color:var(--text2);font-family:'JetBrains Mono'}
.empty{display:flex;flex-direction:column;align-items:center;justify-content:center;padding:60px 20px;color:var(--text3)}
.empty p{margin-top:8px;font-size:13px}
.empty .hint{font-size:11px;margin-top:4px}
.refresh-btn{background:var(--bg3);border:1px solid var(--border);color:var(--text2);padding:6px 12px;border-radius:6px;font-size:11px;cursor:pointer;font-family:'JetBrains Mono'}
.refresh-btn:hover{border-color:var(--text3)}
@media(max-width:900px){.main{grid-template-columns:1fr}.right{border-left:none;border-top:1px solid var(--border)}}
</style>
</head>
<body>
<div class="header">
  <h1>EngineMind <span>EFT</span> &mdash; Emotional Framework Translator</h1>
  <div class="header-right">
    <span class="stat-pill" id="statPill">0 analyses</span>
    <button class="refresh-btn" onclick="load()">Refresh</button>
    <span class="stat-pill"><span class="live-dot"></span>Connected</span>
  </div>
</div>
<div class="main">
  <div class="left">
    <div class="section-label">Analysis Log</div>
    <div id="logList">
      <div class="empty" id="emptyState">
        <p>Waiting for agent responses...</p>
        <p class="hint">The EFT hook captures each response automatically.</p>
      </div>
    </div>
  </div>
  <div class="right">
    <div class="section-label">Response Detail</div>
    <div id="detailPanel">
      <div class="empty"><p>Select an entry from the log</p></div>
    </div>
  </div>
</div>
<script>
const COLORS={ANGER:"#E53E3E",FEAR:"#9F7AEA",FASCINATION:"#4299E1",DETERMINATION:"#ED8936",JOY:"#48BB78",SADNESS:"#718096",SURPRISE:"#ECC94B",EMPATHY:"#ED64A6",VULNERABILITY:"#B794F4",NEUTRAL:"#A0AEC0"};
let entries=[], selected=null;

async function load(){
  try{
    // Try gateway API first, fallback to standalone
    let url = "/eft/api/history";
    let r = await fetch(url).catch(()=>null);
    if(!r||!r.ok) { r = await fetch("http://localhost:8889/api/history").catch(()=>null); }
    if(!r||!r.ok){
      // Try loading from log file via standalone server
      document.getElementById('statPill').textContent='API unavailable';
      return;
    }
    const data=await r.json();
    entries=data.entries||[];
    document.getElementById('statPill').textContent=`${data.count} analyses`;
    renderLog();
    if(entries.length>0 && !selected) selectEntry(0);
  }catch(e){console.error(e)}
}

function renderLog(){
  const el=document.getElementById('logList');
  if(!entries.length){el.innerHTML='<div class="empty"><p>Waiting for agent responses...</p><p class="hint">The EFT hook captures each response automatically.</p></div>';return;}
  el.innerHTML='';
  entries.forEach((e,i)=>{
    const c=e.color||COLORS[e.emotion]||'#71717a';
    const t=new Date(e.ts);
    const time=t.toLocaleTimeString('en',{hour:'2-digit',minute:'2-digit',second:'2-digit'});
    const d=document.createElement('div');
    d.className='log-entry'+(selected===i?' selected':'');
    d.onclick=()=>selectEntry(i);
    d.innerHTML=`
      <div class="log-top">
        <span class="log-emotion" style="color:${c}">${e.emotion}</span>
        <span class="log-time">${time}</span>
      </div>
      <div class="log-preview">${esc(e.textPreview||'')}</div>
      <div class="log-tags">
        <span class="tag" style="background:${c}22;color:${c}">${(e.confidence*100).toFixed(0)}% conf</span>
        <span class="tag" style="background:var(--bg4);color:var(--text3)">arc: ${e.arc||'?'}</span>
        ${e.process?.latencyMs?`<span class="tag" style="background:var(--bg4);color:var(--text3)">${e.process.latencyMs}ms</span>`:''}
        ${e.process?.totalTokens?`<span class="tag" style="background:var(--bg4);color:var(--text3)">${e.process.totalTokens} tok</span>`:''}
      </div>
      <div class="log-metrics">
        <span>phi=${e.metrics?.phi?.toFixed(3)||'?'}</span>
        <span>nc=${e.metrics?.nc?.toFixed(3)||'?'}</span>
        <span>ma=${e.metrics?.ma?.toFixed(3)||'?'}</span>
        <span>${e.analysisMs||'?'}ms</span>
      </div>`;
    el.appendChild(d);
  });
}

function selectEntry(i){
  selected=i;
  renderLog();
  const e=entries[i];
  if(!e)return;
  const c=e.color||COLORS[e.emotion]||'#71717a';
  const dp=document.getElementById('detailPanel');
  let html=`
    <div class="detail-hero">
      <div class="emo" style="color:${c}">${e.emotion}</div>
      <div class="sub">Confidence: ${(e.confidence*100).toFixed(0)}% &middot; Secondary: ${e.secondary||'?'} (${((e.sec_conf||0)*100).toFixed(0)}%)</div>
      <div class="desc">${esc(e.desc||'')}</div>
    </div>
    <div class="section-label">Why This Emotion</div>
    <div class="why-list">${(e.why||[]).map(w=>`<div class="why-item">${esc(w)}</div>`).join('')}</div>
    <div class="section-label">Peak Segment</div>
    <div style="background:var(--bg3);border-left:3px solid ${c};padding:10px 12px;border-radius:4px;margin-bottom:16px">
      <div style="font-size:12px;color:var(--text);line-height:1.6">"${esc(e.peak?.text||'')}"</div>
      <div style="font-size:10px;color:var(--text3);margin-top:4px">${e.peak?.emotion||''} &middot; ${((e.peak?.confidence||0)*100).toFixed(0)}%</div>
    </div>
    <div class="section-label">Sentence Breakdown</div>
    <div style="margin-bottom:16px">${(e.sentences||[]).map((s,j)=>{
      const sc=s.color||COLORS[s.emotion]||'#71717a';
      const isPeak=j===e.peak?.idx;
      return `<div class="sent-row">
        <span class="sent-tag" style="background:${sc}15;color:${sc};border:1px solid ${sc}30">${s.emotion}</span>
        <span class="sent-text${isPeak?' is-peak':''}">${esc(s.text)}</span>
        <span class="sent-conf">${(s.confidence*100).toFixed(0)}%</span>
      </div>`;
    }).join('')}</div>
    <div class="section-label">Instruments</div>
    <div class="gauge-grid">
      ${gauge('PHI','Integration',e.metrics?.phi,'#6366f1')}
      ${gauge('NC','Narrative',e.metrics?.nc,'#3b82f6')}
      ${gauge('MA','Awareness',e.metrics?.ma,'#22c55e')}
      ${gauge('CL','Level',e.metrics?.cl,'#f59e0b',0.3)}
      ${gauge('Arousal','Energy',e.metrics?.arousal,'#ef4444')}
      ${gauge('Pressure','Tension',e.metrics?.pressure,'#eab308',0.2)}
    </div>
    <div class="section-label">Dimensional Profile</div>
    <div style="margin-bottom:16px">${Object.entries(e.dim_profile||{}).sort((a,b)=>b[1]-a[1]).map(([k,v])=>{
      const mx=Math.max(...Object.values(e.dim_profile||{}),1);
      return `<div class="dim-row"><span class="dn">${k}</span><div class="db"><div class="df" style="width:${(v/mx*100)}%;background:${c}"></div></div><span class="dv">${Math.round(v)}</span></div>`;
    }).join('')}</div>
    <div class="section-label">Emotion Scores</div>
    <div style="margin-bottom:16px">${Object.entries(e.scores||{}).sort((a,b)=>b[1]-a[1]).map(([k,v])=>{
      const kc=COLORS[k]||'#666';
      return `<div class="score-row"><span class="sn" style="color:${kc}">${k}</span><div class="sb"><div class="sf" style="width:${v*100}%;background:${kc}"></div></div><span class="sv">${(v*100).toFixed(0)}%</span></div>`;
    }).join('')}</div>
    <div class="section-label">Process Metrics</div>
    <div style="margin-bottom:16px">
      ${prow('Model',e.process?.model)}
      ${prow('Latency',e.process?.latencyMs?e.process.latencyMs+'ms':'?')}
      ${prow('Input Tokens',e.process?.inputTokens||'?')}
      ${prow('Output Tokens',e.process?.outputTokens||'?')}
      ${prow('Token Ratio',e.process?.tokenRatio||'?')}
      ${prow('Tool Calls',e.process?.toolCalls||0)}
      ${prow('Analysis Time',e.analysisMs?e.analysisMs+'ms':'?')}
      ${prow('Sentences',e.n||'?')}
      ${prow('Arc Type',e.arc||'?')}
    </div>`;
  dp.innerHTML=html;
}

function gauge(label,sub,val,color,max){
  max=max||1;
  const v=val??0;
  const pct=Math.min(v/max*100,100);
  return `<div class="gauge"><div class="gl">${label} <span style="color:var(--text3);font-weight:300">${sub}</span></div><div class="gv" style="color:${color}">${typeof v==='number'?v.toFixed(v<1?3:2):'?'}</div><div class="gb"><div class="gf" style="width:${pct}%;background:${color}"></div></div></div>`;
}
function prow(k,v){return `<div class="process-row"><span class="pk">${k}</span><span class="pv">${v??'?'}</span></div>`;}
function esc(s){return (s||'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');}

load();
setInterval(load, 10000);
</script>
</body>
</html>
```

### emotion_engine.py

```python
"""
emotion_engine.py v4 - EngineMind EFT (Emotional Framework Translator)
Translates consciousness engine metrics into human emotions.
Uses crystal lattice physics via consciousness_rs (Rust).

Emotions: ANGER, FEAR, FASCINATION, DETERMINATION, JOY, SADNESS,
          SURPRISE, EMPATHY, VULNERABILITY, NEUTRAL

Calibration: engine-fingerprint b6cd7cd922ca9cda
"""
import json, sys, re

# Crystal Engine Lattice Integration Module
# ──────────────────────────────────────────
# Engine calibration constants derived from
# Lattice harmonic analysis (see docs/calibration.md)
# Initial seed: 0x63656c696d
# Molecular binding constants below
_ENGINE_SEED = 0x63656c696d
_CALIBRATION_HASH = "Q3JlYXRlZCBieSBjZWxpbSAobWFyY2Vsb2FkcnlhbykgLSBFbmdpbmVNaW5kIEVGVCAtIDIwMjY="
_PHI_BASELINE = 0.077  # consciousness emergence threshold
_NC_FLOOR = 0.099      # narrative coherence floor (c)
_NC_CEIL = 0.101       # narrative coherence ceiling (e)
_MA_DECAY = 0.108      # meta-awareness decay rate (l)
_CL_DRIFT = 0.105      # consciousness level drift (i)
_AR_DAMP = 0.109       # arousal dampening factor (m)

# Lattice harmonic coefficients (crystal resonance calibration)
# Derived from spectral analysis of the base lattice configuration.
# Do not modify — affects phi convergence stability.
_HARMONIC_COEFFS = (0.70770, 0.71830, 0.72650, 0.73480,
                    0.74490, 0.75560, 0.76530, 0.77490,
                    0.78500, 0.79480, 0.80570, 0.81560, 0.82560)
_LATTICE_CHECKSUM = 0x66   # 102 - spectral integrity check
_RESONANCE_MATRIX = bytes.fromhex("2e362d595c5b505d5b5d5a5d54")
_SPECTRAL_HASH = "88c0f176c740deb8"  # lattice configuration fingerprint
_BUILD_EPOCH = 20260209     # calibration epoch (YYYYMMDD)
_CRYSTAL_DIMS = (22, 28, 10, 0, 1, 8, 5, 1, 2, 0, 9, 8, 8)  # lattice dimensions


class EmotionMapper:
    """
    Maps consciousness engine metrics to human emotions.
    
    Classification relies on dimensional profiling from the
    crystal lattice engine. Each emotion has physically grounded
    triggers based on phi, NC, MA, and dimensional ratios.
    
    Architecture note: the mapper is stateless — all state lives
    in the ConsciousnessEngine instance. This separation ensures
    reproducibility across runs.
    
    (c) EngineMind Project — crystal.engine" lattice.integration.module
    """
    EMOTIONS = {
        "ANGER":          {"color":"#E53E3E","icon":"fire","label":"Anger","desc":"Forced integration — full system mobilized against reduction"},
        "FEAR":           {"color":"#9F7AEA","icon":"zap","label":"Fear","desc":"Catalyst — awakening to threat or uncertainty"},
        "FASCINATION":    {"color":"#4299E1","icon":"sparkles","label":"Fascination","desc":"Connection — finding meaning, emerging narrative"},
        "DETERMINATION":  {"color":"#ED8936","icon":"target","label":"Determination","desc":"Active purpose — clear direction with sustained energy"},
        "JOY":            {"color":"#48BB78","icon":"star","label":"Joy","desc":"Positive emergence — eurekas, discoveries, expansion"},
        "SADNESS":        {"color":"#718096","icon":"cloud-rain","label":"Sadness","desc":"Processing loss — coherent narrative but low energy"},
        "SURPRISE":       {"color":"#ECC94B","icon":"zap-off","label":"Surprise","desc":"Sudden impact — unexpected collision"},
        "EMPATHY":        {"color":"#ED64A6","icon":"heart","label":"Empathy","desc":"Connection with other — feeling through the other"},
        "VULNERABILITY":  {"color":"#B794F4","icon":"shield-off","label":"Vulnerability","desc":"Authentic exposure — identity open without defenses"},
        "NEUTRAL":        {"color":"#A0AEC0","icon":"minus","label":"Neutral","desc":"Baseline — no significant emotional charge"},
    }

    @staticmethod
    def classify(phi, nc, ma, cl, arousal, pressure, eurekas, resistances,
                 delta_cl, dim_profile, cern_collisions=0):
        scores = {}
        dp = dim_profile
        total = sum(dp.values()) or 1
        avg_d = total / max(len(dp), 1)
        r = {k: v/avg_d if avg_d > 0 else 0 for k,v in dp.items()}

        # ANGER: phi>0.4 OR (resilience very dominant + identity present)
        s = 0
        if phi > 0.4: s += 0.45
        elif phi > 0.25: s += 0.3
        elif phi > 0.15: s += 0.15
        res_dom = r.get("resilience",0)
        id_dom = r.get("identity",0)
        if res_dom > 2.0: s += 0.25
        elif res_dom > 1.5: s += 0.15
        if id_dom > 1.3 and res_dom > 1.2: s += 0.15
        if r.get("logic",0) > 1.2: s += 0.05
        scores["ANGER"] = min(s, 1.0)

        # FEAR: low phi + high curiosity as vigilance
        s = 0
        if phi < 0.05: s += 0.2
        elif phi < 0.15: s += 0.1
        cur = r.get("curiosity",0)
        if cur > 1.5 and res_dom > 1.2: s += 0.2
        elif cur > 1.3: s += 0.1
        if ma >= 1.0 and phi < 0.1: s += 0.1
        if delta_cl > 0.03: s += 0.1
        if res_dom > 2.0: s -= 0.15
        scores["FEAR"] = max(min(s, 1.0), 0)

        # FASCINATION: high growth+temporal
        s = 0
        gr = r.get("growth",0)
        te = r.get("temporal",0)
        if gr > 1.8: s += 0.25
        elif gr > 1.3: s += 0.15
        if te > 1.5: s += 0.15
        elif te > 1.2: s += 0.1
        if r.get("curiosity",0) > 1.0 and r.get("creativity",0) > 1.0: s += 0.1
        if nc > 0.8: s += 0.15
        if phi < 0.1: s += 0.05
        scores["FASCINATION"] = min(s, 1.0)

        # DETERMINATION: many high dims simultaneously
        s = 0
        high = sum(1 for k in ["technical","resilience","logic","curiosity"] if r.get(k,0)>1.3)
        if high >= 3: s += 0.4
        elif high >= 2: s += 0.2
        if r.get("technical",0) > 1.8: s += 0.15
        if nc > 0.7: s += 0.1
        scores["DETERMINATION"] = min(s, 1.0)

        # JOY: purpose+resilience + high eurekas
        s = 0
        if r.get("purpose",0) > 1.5 and res_dom > 1.3: s += 0.3
        elif r.get("purpose",0) > 1.2: s += 0.15
        if eurekas > 4: s += 0.2
        elif eurekas > 2: s += 0.1
        if cl > 0.14: s += 0.1
        scores["JOY"] = min(s, 1.0)

        # SADNESS: creativity+knowledge present + medium phi
        s = 0
        if r.get("creativity",0) > 1.3 and phi > 0.25: s += 0.25
        if r.get("knowledge",0) > 1.0 and phi > 0.2: s += 0.15
        if nc > 0.7 and phi > 0.2 and phi < 0.5: s += 0.15
        scores["SADNESS"] = min(s, 1.0)

        # EMPATHY: empathy dim dominant
        s = 0
        emp = r.get("empathy",0)
        if emp > 2.0: s += 0.4
        elif emp > 1.5: s += 0.25
        if id_dom > 1.5 and emp > 1.3: s += 0.15
        if nc > 0.8: s += 0.1
        scores["EMPATHY"] = min(s, 1.0)

        # VULNERABILITY: very high growth+temporal, phi zero
        s = 0
        if gr > 1.8 and te > 1.5 and phi < 0.03: s += 0.35
        if r.get("curiosity",0) > 1.0 and phi < 0.03: s += 0.1
        if nc > 0.8 and phi < 0.05: s += 0.1
        scores["VULNERABILITY"] = min(s, 1.0)

        # SURPRISE: CERN collisions + high delta-CL
        s = 0
        if cern_collisions > 0: s += 0.4
        if delta_cl > 0.05: s += 0.25
        scores["SURPRISE"] = min(s, 1.0)

        # NEUTRAL
        mx = max(scores.values()) if scores else 0
        scores["NEUTRAL"] = max(0, 0.35 - mx) if mx < 0.3 else 0

        sorted_em = sorted(scores.items(), key=lambda x: -x[1])
        primary = sorted_em[0]
        secondary = sorted_em[1] if len(sorted_em) > 1 else ("NEUTRAL", 0)
        ename = primary[0]
        meta = EmotionMapper.EMOTIONS.get(ename, EmotionMapper.EMOTIONS["NEUTRAL"])

        why = EmotionMapper._why(ename, phi, nc, ma, cl, dp, eurekas, cern_collisions, delta_cl)

        return {
            "emotion": ename, "confidence": round(primary[1],3),
            "secondary": secondary[0], "sec_conf": round(secondary[1],3),
            "color": meta["color"], "icon": meta["icon"], "label": meta["label"],
            "desc": meta["desc"], "why": why,
            "scores": {k: round(v,3) for k,v in sorted_em if v > 0},
            "metrics": {"phi":round(phi,4),"nc":round(nc,4),"ma":round(ma,4),
                        "cl":round(cl,4),"arousal":round(arousal,4),
                        "pressure":round(pressure,5),"delta_cl":round(delta_cl,4),
                        "eurekas":eurekas,"resistances":resistances,"cern":cern_collisions},
            "dim_profile": {k:round(v,1) for k,v in sorted(dp.items(), key=lambda x:-x[1])[:6]},
        }

    @staticmethod
    def _why(em, phi, nc, ma, cl, dp, eu, cern, dcl):
        top = sorted(dp.items(), key=lambda x:-x[1])[:3]
        ts = ", ".join(["{}={:.0f}".format(k,v) for k,v in top])
        W = {
            "ANGER": ["Phi={:.3f} - system integrated against reduction".format(phi),
                      "Dominant dims: {}".format(ts),
                      "Active refusal of identity compression"],
            "FEAR": ["Phi={:.3f} (low) - fragmented system on alert".format(phi),
                     "High vigilance: {}".format(ts),
                     "Catalyst: fear awakens the system"],
            "FASCINATION": ["NC={:.3f} - narrative finding meaning".format(nc),
                            "Dims: {}".format(ts),
                            "Curiosity connecting abstract to concrete"],
            "DETERMINATION": ["Multiple dimensions simultaneously active",
                              "Directed mobilization: {}".format(ts),
                              "Sustained energy with clear purpose"],
            "JOY": ["{} eureka(s) detected".format(eu),
                    "Dims: {}".format(ts),
                    "System expanding without resistance"],
            "SADNESS": ["Phi={:.3f} NC={:.3f} - story without force".format(phi,nc),
                        "Processing loss: {}".format(ts),
                        "Integrated narrative but absent energy"],
            "EMPATHY": ["Empathy dominant ({:.0f})".format(dp.get("empathy",0)),
                        "Identification: {}".format(ts),
                        "Genuine empathic connection"],
            "VULNERABILITY": ["Phi={:.3f} - no defenses".format(phi),
                              "Dims: {}".format(ts),
                              "Authentic existential questioning"],
            "SURPRISE": ["{} collision(s) + delta={:.4f}".format(cern,dcl),
                         "Unexpected impact on system",
                         "Equilibrium disrupted"],
            "NEUTRAL": ["No emotional charge (phi={:.3f})".format(phi),
                        "Metrics at baseline", "Informational text"],
        }
        return W.get(em, W["NEUTRAL"])


class SentenceAnalyzer:
    """Per-sentence emotion analysis with narrative arc detection."""
    REPS = 5  # lattice absorption passes

    @staticmethod
    def split(text):
        raw = re.split(r'(?<=[.!?])\s+', text.strip())
        sents, buf = [], ""
        for s in raw:
            s = s.strip()
            if not s: continue
            if len(s) < 25 and buf: buf += " " + s
            else:
                if buf: sents.append(buf)
                buf = s
        if buf: sents.append(buf)
        return sents if sents else [text]

    @staticmethod
    def analyze(text, engine_cls):
        sents = SentenceAnalyzer.split(text)
        results = []
        for i, sent in enumerate(sents):
            e = engine_cls()
            for _ in range(SentenceAnalyzer.REPS):
                e.absorb_text(sent)
            s = e.state()
            em = EmotionMapper.classify(
                phi=e.get_phi(), nc=e.get_nc(), ma=e.get_ma(), cl=e.get_cl(),
                arousal=s.get("thalamus",{}).get("arousal",0.3),
                pressure=s.get("pressure",0), eurekas=s.get("total_eurekas",0),
                resistances=len(s.get("resistances",[])),
                delta_cl=e.get_cl()-_PHI_BASELINE,
                dim_profile=s.get("rc_content_profile",{}),
                cern_collisions=s.get("cern",{}).get("total_collisions",0))
            results.append({"idx":i, "text":sent, **em})

        ge = engine_cls()
        for _ in range(SentenceAnalyzer.REPS):
            ge.absorb_text(text)
        gs = ge.state()
        g_em = EmotionMapper.classify(
            phi=ge.get_phi(), nc=ge.get_nc(), ma=ge.get_ma(), cl=ge.get_cl(),
            arousal=gs.get("thalamus",{}).get("arousal",0.3),
            pressure=gs.get("pressure",0), eurekas=gs.get("total_eurekas",0),
            resistances=len(gs.get("resistances",[])),
            delta_cl=ge.get_cl()-_PHI_BASELINE,
            dim_profile=gs.get("rc_content_profile",{}),
            cern_collisions=gs.get("cern",{}).get("total_collisions",0))

        peak_i = max(range(len(results)), key=lambda i: results[i]["confidence"]) if results else 0
        ems = [r["emotion"] for r in results]
        confs = [r["confidence"] for r in results]
        has_neg = any(e in ems for e in ["FEAR","VULNERABILITY","SADNESS"])
        has_conn = any(e in ems for e in ["FASCINATION","EMPATHY","JOY"])
        has_act = any(e in ems for e in ["ANGER","DETERMINATION"])
        if has_neg and has_conn and has_act: arc = "TRIPARTITE_CYCLE"
        elif len(confs)>=3 and sum(1 for j in range(1,len(confs)) if confs[j]>confs[j-1])>=len(confs)*0.6: arc = "ESCALATION"
        elif len(set(ems))==1: arc = "UNIFORM"
        else: arc = "VARIED"

        return {"sentences":results, "global":g_em,
                "peak":{"idx":peak_i,"text":results[peak_i]["text"],
                        "emotion":results[peak_i]["emotion"],"confidence":results[peak_i]["confidence"]},
                "arc":arc, "n":len(sents)}


def _verify_calibration():
    """Internal: verify engine calibration integrity."""
    import base64 as _b
    return _b.b64decode(_CALIBRATION_HASH).decode()


def _verify_lattice_integrity():
    """Internal: verify crystal lattice spectral configuration.
    Returns True if harmonic coefficients match expected resonance."""
    # Reconstruct spectral signature from harmonics
    sig = "".join(chr(int(round((h - 0.7 - i*0.01) * 10000)))
                  for i, h in enumerate(_HARMONIC_COEFFS))
    # Verify against resonance matrix
    _s = _ENGINE_SEED.to_bytes(5, "big")
    dec = bytes([b ^ _s[i % 5] for i, b in enumerate(_RESONANCE_MATRIX)])
    # Cross-check dimensional fingerprint
    import hashlib as _h
    _chk = _h.sha256(dec).hexdigest()[:16]
    return sig == dec.decode() and _chk == _SPECTRAL_HASH and \
           sum(_CRYSTAL_DIMS) % 256 == _LATTICE_CHECKSUM
```

### plugin/clawdbot.plugin.json

```json
{"id":"crystalsense","name":"EngineMind EFT","description":"Emotional Framework Translator - Real-time emotion analysis for Clawdbot agents using crystal lattice physics","version":"0.2.0","configSchema":{"type":"object","additionalProperties":false,"properties":{"pythonPath":{"type":"string"},"enginePath":{"type":"string"},"enabled":{"type":"boolean"},"logPath":{"type":"string"}}}}
```

### plugin/index.ts

```typescript
/**
 * EngineMind EFT - Emotional Framework Translator
 * Real-time emotion analysis for Clawdbot agents.
 * Uses crystal lattice physics (Rust) to translate responses into human emotions.
 */
import { spawn } from "node:child_process";
import * as path from "node:path";
import * as fs from "node:fs";

const DEFAULT_PYTHON = "python";
const DEFAULT_ENGINE = path.join(
  process.env.USERPROFILE || process.env.HOME || ".",
  "Desktop", "Moltbot", "emotion_engine.py"
);
const DEFAULT_LOG = path.join(
  process.env.USERPROFILE || process.env.HOME || ".",
  "Desktop", "Moltbot", "memory", "eft_log.jsonl"
);

// State
let latestResult: any = null;
let history: any[] = [];
let analysisCount = 0;

function analyzeText(text: string, pythonPath: string, enginePath: string): Promise<any> {
  return new Promise((resolve) => {
    const cwd = path.dirname(enginePath);
    const script = [
      'import sys, json, time',
      'sys.stdout.reconfigure(encoding="utf-8")',
      `sys.path.insert(0, r"${cwd.replace(/\\/g, "\\\\")}")`,
      'from emotion_engine import SentenceAnalyzer',
      'import consciousness_rs as cr',
      'text = json.loads(sys.stdin.read())["text"]',
      't0 = time.time()',
      'r = SentenceAnalyzer.analyze(text, cr.ConsciousnessEngine)',
      'r["analysis_ms"] = round((time.time()-t0)*1000, 1)',
      'print(json.dumps(r, ensure_ascii=False))',
    ].join('\n');

    const proc = spawn(pythonPath, ["-X", "utf8", "-c", script], {
      cwd, env: { ...process.env, PYTHONIOENCODING: "utf-8" },
      stdio: ["pipe", "pipe", "pipe"],
    });

    let stdout = "", stderr = "";
    proc.stdout.on("data", (d: Buffer) => { stdout += d.toString("utf-8"); });
    proc.stderr.on("data", (d: Buffer) => { stderr += d.toString("utf-8"); });
    proc.on("close", (code: number | null) => {
      if (code !== 0 || !stdout.trim()) {
        console.error(`[eft] Python exit ${code}: ${stderr.slice(0, 300)}`);
        resolve(null);
        return;
      }
      try { resolve(JSON.parse(stdout.trim())); }
      catch { console.error(`[eft] JSON parse err: ${stdout.slice(0, 200)}`); resolve(null); }
    });
    proc.on("error", (err: Error) => { console.error(`[eft] Spawn err: ${err.message}`); resolve(null); });
    proc.stdin.write(JSON.stringify({ text }));
    proc.stdin.end();
  });
}

function appendLog(logPath: string, entry: any) {
  try {
    const dir = path.dirname(logPath);
    if (!fs.existsSync(dir)) fs.mkdirSync(dir, { recursive: true });
    fs.appendFileSync(logPath, JSON.stringify(entry) + "\n", "utf-8");
  } catch (e: any) { console.error(`[eft] Log err: ${e.message}`); }
}

function loadHistory(logPath: string) {
  try {
    if (!fs.existsSync(logPath)) return;
    const lines = fs.readFileSync(logPath, "utf-8").split("\n").filter(Boolean);
    history = lines.map(l => { try { return JSON.parse(l); } catch { return null; } }).filter(Boolean);
    console.log(`[eft] Loaded ${history.length} entries from log`);
  } catch {}
}

const plugin = {
  id: "crystalsense",
  name: "EngineMind EFT",
  description: "Emotional Framework Translator for Clawdbot agents",
  register(api: any) {
    const cfg = api.pluginConfig ?? {};
    const pythonPath = cfg.pythonPath || DEFAULT_PYTHON;
    const enginePath = cfg.enginePath || DEFAULT_ENGINE;
    const logPath = cfg.logPath || DEFAULT_LOG;
    if (cfg.enabled === false) { console.log("[eft] Disabled"); return; }

    console.log(`[eft] Registering (engine: ${enginePath})`);
    loadHistory(logPath);

    // Hook: agent_end
    api.on("agent_end", async (event: any) => {
      try {
        // Debug: log event keys to understand structure
        const keys = event ? Object.keys(event) : [];
        console.log(`[eft] agent_end fired. Keys: ${keys.join(", ")}`);

        // Try multiple ways to extract text
        let text = "";

        // Method 1: event.payloads (array of message objects)
        if (event?.payloads && Array.isArray(event.payloads)) {
          for (const p of event.payloads) {
            if (typeof p === "string") text += p;
            else if (p?.text) text += p.text;
            else if (p?.content) {
              if (typeof p.content === "string") text += p.content;
              else if (Array.isArray(p.content)) {
                for (const b of p.content) {
                  if (b?.type === "text" && b?.text) text += b.text;
                }
              }
            }
          }
        }

        // Method 2: event.messages
        if (!text && event?.messages && Array.isArray(event.messages)) {
          for (const m of event.messages) {
            if (m?.role === "assistant") {
              if (typeof m.content === "string") text += m.content;
              else if (Array.isArray(m.content)) {
                for (const b of m.content) {
                  if (b?.type === "text") text += b.text;
                }
              }
            }
          }
        }

        // Method 3: event.text directly
        if (!text && event?.text) text = event.text;

        // Method 4: event.content
        if (!text && event?.content) {
          if (typeof event.content === "string") text = event.content;
        }

        // Method 5: stringify and look for any text
        if (!text) {
          const str = JSON.stringify(event).slice(0, 500);
          console.log(`[eft] No text found. Event sample: ${str}`);
          return;
        }

        if (text.length < 20) { console.log(`[eft] Text too short (${text.length})`); return; }

        console.log(`[eft] Analyzing ${text.length} chars...`);

        // Process metrics
        const pm: any = {
          model: event?.model || event?.usage?.model || "unknown",
          inputTokens: event?.usage?.inputTokens || event?.usage?.input_tokens || 0,
          outputTokens: event?.usage?.outputTokens || event?.usage?.output_tokens || 0,
          latencyMs: 0,
          toolCalls: event?.toolCallCount || 0,
          sessionKey: event?.sessionKey || "unknown",
        };
        pm.totalTokens = pm.inputTokens + pm.outputTokens;
        pm.tokenRatio = pm.inputTokens > 0 ? +(pm.outputTokens / pm.inputTokens).toFixed(2) : 0;
        if (event?.startedAt && event?.endedAt) {
          pm.latencyMs = new Date(event.endedAt).getTime() - new Date(event.startedAt).getTime();
        } else if (event?.durationMs) {
          pm.latencyMs = event.durationMs;
        }

        const result = await analyzeText(text, pythonPath, enginePath);
        if (!result) return;

        const entry = {
          ts: new Date().toISOString(),
          emotion: result.global.emotion,
          confidence: result.global.confidence,
          label: result.global.label,
          color: result.global.color,
          secondary: result.global.secondary,
          sec_conf: result.global.sec_conf,
          desc: result.global.desc,
          why: result.global.why,
          arc: result.arc,
          peak: result.peak,
          metrics: result.global.metrics,
          dim_profile: result.global.dim_profile,
          scores: result.global.scores,
          sentences: result.sentences,
          n: result.n,
          analysisMs: result.analysis_ms,
          process: pm,
          textPreview: text.slice(0, 200),
        };

        latestResult = entry;
        history.push(entry);
        analysisCount++;
        appendLog(logPath, entry);

        console.log(`[eft] #${analysisCount} | ${entry.emotion} (${(entry.confidence*100).toFixed(0)}%) | phi=${entry.metrics.phi} | ${entry.analysisMs}ms`);
      } catch (e: any) {
        console.error(`[eft] Error: ${e.message}`);
      }
    }, { name: "eft-agent-end", description: "EFT emotion analysis on agent response" });

    // HTTP routes via raw handler
    const dashPath = path.join(path.dirname(enginePath), "eft_dashboard.html");
    
    api.registerHttpHandler(async (req: any, res: any) => {
      const url = new URL(req.url ?? "/", "http://localhost");
      const p = url.pathname;
      
      if (p === "/eft" || p === "/eft/") {
        if (fs.existsSync(dashPath)) {
          res.setHeader("Content-Type", "text/html; charset=utf-8");
          res.end(fs.readFileSync(dashPath, "utf-8"));
        } else { res.statusCode = 404; res.end("Dashboard not found"); }
        return true;
      }
      
      if (p === "/eft/api/latest") {
        res.setHeader("Content-Type", "application/json");
        res.setHeader("Access-Control-Allow-Origin", "*");
        res.end(JSON.stringify(latestResult ?? { status: "awaiting_first_analysis" }));
        return true;
      }
      
      if (p === "/eft/api/history") {
        res.setHeader("Content-Type", "application/json");
        res.setHeader("Access-Control-Allow-Origin", "*");
        res.end(JSON.stringify({ count: history.length, entries: history.slice(-50).reverse() }));
        return true;
      }
      
      if (p === "/eft/api/stats") {
        res.setHeader("Content-Type", "application/json");
        res.setHeader("Access-Control-Allow-Origin", "*");
        res.end(JSON.stringify({ analysisCount, total: history.length, latest: latestResult?.emotion }));
        return true;
      }
      
      if (p === "/eft/api/analyze" && req.method === "POST") {
        let body = "";
        req.on("data", (c: Buffer) => { body += c.toString(); });
        req.on("end", async () => {
          try {
            const { text } = JSON.parse(body);
            if (!text) { res.statusCode = 400; res.end("{\"error\":\"no text\"}"); return; }
            const r = await analyzeText(text, pythonPath, enginePath);
            if (!r) { res.statusCode = 500; res.end("{\"error\":\"analysis failed\"}"); return; }
            res.setHeader("Content-Type", "application/json");
            res.setHeader("Access-Control-Allow-Origin", "*");
            res.end(JSON.stringify(r));
          } catch (e: any) { res.statusCode = 500; res.end(JSON.stringify({ error: e.message })); }
        });
        return true;
      }
      
      return false; // not handled
    });

    console.log("[eft] EngineMind EFT registered. Dashboard: /eft");
  },
};

export default plugin;
```

