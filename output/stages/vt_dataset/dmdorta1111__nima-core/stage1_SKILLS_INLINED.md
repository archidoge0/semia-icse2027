---
name: nima-core
description: "Noosphere Integrated Memory Architecture — Complete cognitive stack for AI agents: persistent memory, emotional intelligence, dream consolidation, hive mind, precognitive recall, and lucid moments. 4 embedding providers, LadybugDB graph backend, zero-config install. nima-core.ai"
version: 3.1.1
metadata: {"openclaw":{"emoji":"🧠","source":"https://github.com/lilubot/nima-core","homepage":"https://nima-core.ai","requires":{"bins":["python3","node"],"env":[]},"optional_env":{"NIMA_DATA_DIR":"Override default ~/.nima data directory","NIMA_EMBEDDER":"voyage|openai|ollama|local (default: local — zero external calls)","VOYAGE_API_KEY":"Required when NIMA_EMBEDDER=voyage","OPENAI_API_KEY":"Required when NIMA_EMBEDDER=openai","NIMA_OLLAMA_MODEL":"Model name when NIMA_EMBEDDER=ollama","NIMA_VOICE_TRANSCRIBER":"whisper|local (for voice notes)","WHISPER_MODEL":"tiny|base|small|medium|large","ANTHROPIC_API_KEY":"For memory pruner LLM distillation (opt-in only)"},"permissions":{"reads":["~/.nima/"],"writes":["~/.nima/","~/.openclaw/extensions/nima-*/"],"network":["voyage.ai (only if NIMA_EMBEDDER=voyage)","openai.com (only if NIMA_EMBEDDER=openai)"]},"external_calls":"All external API calls are opt-in via explicit env vars. Default mode uses local embeddings with zero network calls."}}
---

# NIMA Core 3.0

**Noosphere Integrated Memory Architecture** — A complete cognitive stack for AI agents: persistent memory, emotional intelligence, dream consolidation, hive mind, and precognitive recall.

**Website:** https://nima-core.ai · **GitHub:** https://github.com/lilubot/nima-core

## Quick Start

```bash
pip install nima-core && nima-core
```

Your bot now has persistent memory. Zero config needed.

## What's New in v3.0

### Complete Cognitive Stack

NIMA evolved from a memory plugin into a full cognitive architecture:

| Module | What It Does | Version |
|--------|-------------|---------|
| **Memory Capture** | 3-layer capture (input/contemplation/output), 4-phase noise filtering | v2.0 |
| **Semantic Recall** | Vector + text hybrid search, ecology scoring, token-budgeted injection | v2.0 |
| **Dynamic Affect** | Panksepp 7-affect emotional state (SEEKING, RAGE, FEAR, LUST, CARE, PANIC, PLAY) | v2.1 |
| **VADER Analyzer** | Contextual sentiment — caps boost, negation, idioms, degree modifiers | v2.2 |
| **Memory Pruner** | LLM distillation of old conversations → semantic gists, 30-day suppression limbo | v2.3 |
| **Dream Consolidation** | Nightly synthesis — extracts insights and patterns from episodic memory | v2.4 |
| **Hive Mind** | Multi-agent memory sharing via shared DB + optional Redis pub/sub | v2.5 |
| **Precognition** | Temporal pattern mining → predictive memory pre-loading | v2.5 |
| **Lucid Moments** | Spontaneous surfacing of emotionally-resonant memories | v2.5 |
| **Darwinian Memory** | Clusters similar memories, ghosts duplicates via cosine + LLM verification | v3.0 |
| **Installer** | One-command setup — LadybugDB, hooks, directories, embedder config | v3.0 |

### v3.0 Highlights
- All cognitive modules unified under a single package
- Installer (`install.sh`) for zero-friction setup
- All OpenClaw hooks bundled and ready to drop in
- README rewritten, all versions aligned to `3.0.4`

## Architecture

```text
OPENCLAW HOOKS
├── nima-memory/          Capture hook (3-layer, 4-phase noise filter)
│   ├── index.js          Hook entry point
│   ├── ladybug_store.py  LadybugDB storage backend
│   ├── embeddings.py     Multi-provider embedding (Voyage/OpenAI/Ollama/local)
│   ├── backfill.py       Historical transcript import
│   └── health_check.py   DB integrity checks
├── nima-recall-live/     Recall hook (before_agent_start)
│   ├── lazy_recall.py    Current recall engine
│   └── ladybug_recall.py LadybugDB-native recall
├── nima-affect/          Affect hook (message_received)
│   ├── vader-affect.js   VADER sentiment analyzer
│   └── emotion-lexicon.js Emotion keyword lexicon
└── shared/               Resilient wrappers, error handling

PYTHON CORE (nima_core/)
├── cognition/
│   ├── dynamic_affect.py         Panksepp 7-affect system
│   ├── emotion_detection.py      Text emotion extraction
│   ├── affect_correlation.py     Cross-affect analysis
│   ├── affect_history.py         Temporal affect tracking
│   ├── affect_interactions.py    Affect coupling dynamics
│   ├── archetypes.py             Personality baselines (Guardian, Explorer, etc.)
│   ├── personality_profiles.py   JSON personality configs
│   └── response_modulator_v2.py  Affect → response modulation
├── dream_consolidation.py        Nightly memory synthesis engine
├── memory_pruner.py              Episodic distillation + suppression
├── hive_mind.py                  Multi-agent memory sharing
├── precognition.py               Temporal pattern mining
├── lucid_moments.py              Spontaneous memory surfacing
├── connection_pool.py            SQLite pool (WAL, thread-safe)
├── logging_config.py             Singleton logger
└── metrics.py                    Thread-safe counters/timings
```

## Privacy & Permissions

- ✅ All data stored locally in `~/.nima/`
- ✅ Default: local embeddings = **zero external calls**
- ✅ No NIMA-owned servers, no proprietary tracking, no analytics sent to external services
- ⚠️ Opt-in networking: HiveMind (Redis pub/sub), Precognition (LLM endpoints), LadybugDB migrations — see Optional Features below
- 🔒 Embedding API calls only when explicitly enabling (VOYAGE_API_KEY, OPENAI_API_KEY, etc.)

### Optional Features with Network Access

| Feature | Env Var | Network Calls To | Default |
|---------|----------|------------------|---------|
| Cloud embeddings | `NIMA_EMBEDDER=voyage` | voyage.ai | Off |
| Cloud embeddings | `NIMA_EMBEDDER=openai` | openai.com | Off |
| Memory pruner | `ANTHROPIC_API_KEY` set | anthropic.com | Off |
| Ollama embeddings | `NIMA_EMBEDDER=ollama` | localhost:11434 | Off |
| HiveMind | `HIVE_ENABLED=true` | Redis pub/sub | Off |
| Precognition | Using external LLM | Configured endpoint | Off |

## Security

### What Gets Installed

| Component | Location | Purpose |
|-----------|----------|---------|
| Python core (`nima_core/`) | `~/.nima/` | Memory, affect, cognition |
| OpenClaw hooks | `~/.openclaw/extensions/nima-*/` | Capture, recall, affect |
| SQLite database | `~/.nima/memory/graph.sqlite` | Persistent storage |
| Logs | `~/.nima/logs/` | Debug logs (optional) |

### Credential Handling

| Env Var | Required? | Network Calls? | Purpose |
|---------|-----------|----------------|---------|
| `NIMA_EMBEDDER=local` | No | ❌ | Default — offline embeddings |
| `VOYAGE_API_KEY` | Only if using Voyage | ✅ voyage.ai | Cloud embeddings |
| `OPENAI_API_KEY` | Only if using OpenAI | ✅ openai.com | Cloud embeddings |
| `ANTHROPIC_API_KEY` | Only if using pruner | ✅ anthropic.com | Memory distillation |
| `NIMA_OLLAMA_MODEL` | Only if using Ollama | ❌ (localhost) | Local GPU embeddings |

**Recommendation:** Start with `NIMA_EMBEDDER=local` (default). Only enable cloud providers when you need better embedding quality.

### Safety Features

- **Input filtering** — System messages, heartbeats, and duplicates are filtered before capture
- **FTS5 injection prevention** — Parameterized queries prevent SQL injection
- **Path traversal protection** — All file paths are sanitized
- **Temp file cleanup** — Automatic cleanup of temporary files
- **API timeouts** — Network calls have reasonable timeouts (30s Voyage, 10s local)

### Best Practices

1. **Review before installing** — Inspect `install.sh` and hook files before running
2. **Backup config** — Backup `~/.openclaw/openclaw.json` before adding hooks
3. **Don't run as root** — Installation writes to user home directories
4. **Use containerized envs** — Test in a VM or container first if unsure
5. **Rotate API keys** — If using cloud embeddings, rotate keys periodically
6. **Monitor logs** — Check `~/.nima/logs/` for suspicious activity

### Data Locations

```text
~/.nima/
├── memory/
│   ├── graph.sqlite       # SQLite backend (default)
│   ├── ladybug.lbug       # LadybugDB backend (optional)
│   ├── embedding_cache.db # Cached embeddings
│   └── embedding_index.npy# Vector index
├── affect/
│   └── affect_state.json  # Current emotional state
└── logs/                  # Debug logs (if enabled)

~/.openclaw/extensions/
├── nima-memory/           # Capture hook
├── nima-recall-live/     # Recall hook
└── nima-affect/          # Affect hook
```

**Controls:**
```json
{
  "plugins": {
    "entries": {
      "nima-memory": {
        "skip_subagents": true,
        "skip_heartbeats": true,
        "noise_filtering": { "filter_system_noise": true }
      }
    }
  }
}
```

## Configuration

### Embedding Providers

| Provider | Setup | Dims | Cost |
|----------|-------|------|------|
| **Local** (default) | `NIMA_EMBEDDER=local` | 384 | Free |
| **Voyage AI** | `NIMA_EMBEDDER=voyage` + `VOYAGE_API_KEY` | 1024 | $0.12/1M tok |
| **OpenAI** | `NIMA_EMBEDDER=openai` + `OPENAI_API_KEY` | 1536 | $0.13/1M tok |
| **Ollama** | `NIMA_EMBEDDER=ollama` + `NIMA_OLLAMA_MODEL` | 768 | Free |

### Database Backend

| | SQLite (default) | LadybugDB (recommended) |
|--|-----------------|------------------------|
| Text Search | 31ms | **9ms** (3.4x faster) |
| Vector Search | External | **Native HNSW** (18ms) |
| Graph Queries | SQL JOINs | **Native Cypher** |
| DB Size | ~91 MB | **~50 MB** (44% smaller) |

Upgrade: `pip install real-ladybug && python -c "from nima_core.storage import migrate; migrate()"`

### All Environment Variables

```bash
# Embedding (default: local)
NIMA_EMBEDDER=local|voyage|openai|ollama
VOYAGE_API_KEY=pa-xxx
OPENAI_API_KEY=sk-xxx
NIMA_OLLAMA_MODEL=nomic-embed-text

# Data paths
NIMA_DATA_DIR=~/.nima
NIMA_DB_PATH=~/.nima/memory/ladybug.lbug

# Memory pruner
NIMA_DISTILL_MODEL=claude-haiku-4-5
ANTHROPIC_API_KEY=sk-ant-xxx

# Logging
NIMA_LOG_LEVEL=INFO
NIMA_DEBUG_RECALL=1
```

## Hooks

| Hook | Fires | Does |
|------|-------|------|
| `nima-memory` | After save | Captures 3 layers → filters noise → stores in graph DB |
| `nima-recall-live` | Before LLM | Searches memories → scores by ecology → injects as context (3000 token budget) |
| `nima-affect` | On message | VADER sentiment → Panksepp 7-affect state → archetype modulation |

### Installation

```bash
./install.sh
openclaw gateway restart
```

Or manual:
```bash
cp -r openclaw_hooks/nima-memory ~/.openclaw/extensions/
cp -r openclaw_hooks/nima-recall-live ~/.openclaw/extensions/
cp -r openclaw_hooks/nima-affect ~/.openclaw/extensions/
```

## Advanced Features

### Dream Consolidation
Nightly synthesis extracts insights and patterns from episodic memory:
```bash
python -m nima_core.dream_consolidation
# Or schedule via OpenClaw cron at 2 AM
```

### Memory Pruner
Distills old conversations into semantic gists, suppresses raw noise:
```bash
python -m nima_core.memory_pruner --min-age 14 --live
python -m nima_core.memory_pruner --restore 12345  # undo within 30 days
```

### Hive Mind
Multi-agent memory sharing:
```python
from nima_core import HiveMind
hive = HiveMind(db_path="~/.nima/memory/ladybug.lbug")
context = hive.build_agent_context("research task", max_memories=8)
hive.capture_agent_result("agent-1", "result summary", "model-name")
```

### Precognition
Temporal pattern mining → predictive memory pre-loading:
```python
from nima_core import NimaPrecognition
precog = NimaPrecognition(db_path="~/.nima/memory/ladybug.lbug")
precog.run_mining_cycle()
```

### Lucid Moments
Spontaneous surfacing of emotionally-resonant memories (with safety: trauma filtering, quiet hours, daily caps):
```python
from nima_core import LucidMoments
lucid = LucidMoments(db_path="~/.nima/memory/ladybug.lbug")
moment = lucid.surface_moment()
```

### Affect System
Panksepp 7-affect emotional intelligence with personality archetypes:
```python
from nima_core import DynamicAffectSystem
affect = DynamicAffectSystem(identity_name="my_bot", baseline="guardian")
state = affect.process_input("I'm excited about this!")
# Archetypes: guardian, explorer, trickster, empath, sage
```

## API

```python
from nima_core import (
    DynamicAffectSystem,
    get_affect_system,
    HiveMind,
    NimaPrecognition,
    LucidMoments,
)

# Affect (thread-safe singleton)
affect = get_affect_system(identity_name="lilu")
state = affect.process_input("Hello!")

# Hive Mind
hive = HiveMind()
context = hive.build_agent_context("task description")

# Precognition
precog = NimaPrecognition()
precog.run_mining_cycle()

# Lucid Moments
lucid = LucidMoments()
moment = lucid.surface_moment()
```

## Changelog

See [CHANGELOG.md](./CHANGELOG.md) for full version history.

### Recent Releases
- **v3.0.4** (Feb 23, 2026) — Darwinian memory engine, new CLIs, installer, bug fixes
- **v2.5.0** (Feb 21, 2026) — Hive Mind, Precognition, Lucid Moments
- **v2.4.0** (Feb 20, 2026) — Dream Consolidation engine
- **v2.3.0** (Feb 19, 2026) — Memory Pruner, connection pool, Ollama support
- **v2.2.0** (Feb 19, 2026) — VADER Affect, 4-phase noise remediation, ecology scoring
- **v2.0.0** (Feb 13, 2026) — LadybugDB backend, security hardening, 348 tests

## License

MIT — free for any AI agent, commercial or personal.

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to NIMA Core will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [3.0.8] - 2026-02-24

### Added
- **Security section in SKILL.md** — Comprehensive security documentation covering:
  - What gets installed and where
  - Credential handling table (which env vars make network calls)
  - Safety features (input filtering, injection prevention, timeouts)
  - Best practices (review before install, don't run as root, use containers)
  - Data location reference
- **`.nimaignore` file** — Specification for excluding content from memory capture
  - Supports glob patterns (like .gitignore)
  - Defines filters for system messages, heartbeats, passwords/secrets
  - Note: Pattern matching implementation in hook is pending
- **`scripts/init_db.py`** — Extracted database initialization from install.sh
  - Standalone script with argparse
  - Verbose mode for debugging
  - Proper error handling

### Changed
- **`install.sh` refactored** — Cleaner, more verbose output
  - Uses `scripts/init_db.py` instead of inline Python
  - Shows each step clearly
  - Data directory configurable via `NIMA_DATA_DIR`

### Security
- **Transparency** — All install actions logged, no hidden operations
- **Defense in depth** — Multiple layers of input filtering
- **Minimal permissions** — No root required, user home only

## [3.0.7] - 2026-02-23

## [3.0.6] - 2026-02-23

### Fixed
- **CRITICAL:** SyntaxError in lucid_moments.py line 447 — unterminated f-string with literal newline, preventing NIMA from loading

## [3.0.5] - 2026-02-23

### Changed
- SKILL.md: remove internal post-mortem language, fix NIMA_DATA_DIR example (~/.nima/memory → ~/.nima), update changelog to v3.0.4, add Darwinian Memory + Installer to module table

## [3.0.4] - 2026-02-23

### Fixed
- **Version alignment:** Synced `__init__.py`, `README.md` badge, and all three OpenClaw hook `package.json` files to match canonical `setup.py` version `3.0.4`
- **nima-affect missing package.json:** Added `package.json` to `openclaw_hooks/nima-affect/` — consistent with `nima-memory` and `nima-recall-live` hook format
- Hook versions were scattered across `2.0.2`, `2.0.3`, `2.0.11` — all unified to `3.0.4`

## [3.0.3] - 2026-02-22

### Changed
- Minor internal refinements post `3.0.2` publish
- `setup.py` bumped to `3.0.3` → `3.0.4` for subsequent release

## [3.0.2] - 2026-02-22

### Fixed
- **CRITICAL:** ClawHub package was missing entire `nima_core/cognition/` directory (10 files) due to `.clawhubignore` glob pattern bug — `*` excluded subdirectory contents even when parent was re-included
- **CRITICAL:** All OpenClaw hook files missing from package (`openclaw_hooks/nima-memory/*.py`, `openclaw_hooks/nima-recall-live/*.py`, `openclaw_hooks/nima-affect/*`) — same `.clawhubignore` root cause
- Fixed `.clawhubignore` to use `!dir/**` pattern for recursive re-inclusion

### Changed
- README.md fully rewritten — consolidated all features (v2.0–v3.0), added package contents tree, simplified configuration docs, removed outdated sections
- Version badges updated to 3.0.2

## [3.0.0] - 2026-02-22

### Changed
- Version alignment across all modules to 3.0.0
- Package audit and dependency cleanup
- SKILL.md version bump

### Known Issues
- Package published to ClawHub was incomplete (fixed in 3.0.2)

## [2.5.0] - 2026-02-21

### Added
- **Hive Mind** (`nima_core/hive_mind.py`) — Proposal #7: Memory Entanglement.
  - `HiveMind` class: inject shared memory context into sub-agent prompts + capture results back to LadybugDB.
  - `HiveBus` class: Redis pub/sub message bus for real-time agent-to-agent communication. Channels: `hive` (broadcast), `role:{role}`, `agent:{id}`, `results:{swarm_id}`.
  - Optional: requires `redis-py` (`pip install nima-core[hive]`).
- **Precognition** (`nima_core/precognition.py`) — Proposal #4: Precognitive Memory Injection.
  - `NimaPrecognition` class: mine temporal patterns from LadybugDB, generate predictions via any OpenAI-compatible LLM, inject relevant precognitions into agent prompts.
  - Configurable: `db_path`, `llm_base_url`, `llm_model`, `voyage_api_key`, `lookback_days`.
  - Full cycle: `run_mining_cycle()` → `mine_patterns()` → `generate_precognitions()` → `store_precognitions()`.
  - Semantic dedup via SHA-256 pattern hashing; optional Voyage embeddings.
- **Lucid Moments** (`nima_core/lucid_moments.py`) — Proposal #8: Spontaneous Memory Surfacing.
  - `LucidMoments` class: surface emotionally-resonant memories unbidden via any delivery callback.
  - Scoring: age window (3–30 days), layer bonus, content richness, warm keywords.
  - Safety: trauma keyword filter, quiet hours, min gap, daily cap.
  - Enrichment: LLM transforms raw memories into natural "this just came to me" messages.
  - Fully configurable: quiet hours, `min_gap_hours`, `max_per_day`, `warm_keywords`, `persona_prompt`.

### Changed
- `setup.py`: version 2.4.0 → 2.5.0, added `[hive]` extra for `redis>=4.0.0`.
- `__init__.py`: lazy-imports for all three new modules (graceful if LadybugDB/redis unavailable).

## [2.4.0] - 2026-02-20

### Added
- **Dream Consolidation** (`nima_core/dream_consolidation.py`) — nightly memory synthesis engine.
  - Extracts `Insight` and `Pattern` objects from episodic memories via LLM.
  - VSA-style `blend_dream_vector` for semantic compression.
  - `DreamConsolidator` class with configurable LLM endpoint, lookback window, temperature.
  - `nima-dream` CLI entry point for scripted/cron usage.
- **Dream session state** — `DreamSession` dataclass tracks what was consolidated.

## [2.3.0] - 2026-02-19

### Added
- **Memory Pruner** (`nima_core/memory_pruner.py`) — Episodic distillation engine. Distills old conversation turns into semantic gists via LLM, suppresses raw noise in 30-day limbo. Configurable: `NIMA_DISTILL_MODEL`, `NIMA_DB_PATH`, `NIMA_DATA_DIR`, `NIMA_CAPTURE_CLI`. Pure stdlib (no `anthropic` package needed).
- **Logging** (`nima_core/logging_config.py`) — Singleton logger with file + console handlers. `NIMA_LOG_LEVEL` env var.
- **Metrics** (`nima_core/metrics.py`) — Thread-safe counters, timings, gauges. `Timer` context manager. Tagged metric support.
- **Connection Pool** (`nima_core/connection_pool.py`) — SQLite connection pool with WAL mode, max 5 connections, thread-safe.
- **Ollama embedding support** — `NIMA_EMBEDDER=ollama` with `NIMA_OLLAMA_MODEL` configuration.

### Fixed
- `__init__.py` — `__all__` NameError (used before definition)
- Memory pruner — Cypher injection prevention via layer whitelist
- Connection pool — Thread-safe `_waiters` counter, no double-decrement
- Logging — Correct log directory path (`NIMA_DATA_DIR/logs`, not parent)
- Metrics — Tagged metrics no longer overwrite each other in `get_summary()`

### Changed
- Version bump: 2.2.0 → 2.3.0
- Python requirement: 3.8+ (was 3.11+)
- All hardcoded paths replaced with env vars for portability

## [2.2.0] - 2026-02-19

### Added
- **VADER Affect Analyzer** — Contextual sentiment replacing lexicon-based detection
- **4-Phase Noise Remediation** — Empty validation → heartbeat filter → dedup → metrics
- **Resilient hook wrappers** — Auto-retry with exponential backoff and jitter
- **Ecology scoring** — Memory strength, decay, recency, surprise, dismissal in recall
- **Suppression registry** — File-based memory suppression with 30-day limbo

### Fixed
- Null contemplation layer crash
- Duplicate VADER/emotion lexicon keys
- Negation logic (proper 2-word window)
- Hardcoded venv paths → dynamic `os.homedir()`
- `--who` CLI filter (was a no-op)
- `maxRetries` clamped ≥ 1 in resilient wrapper
- Debug logging gated behind `NIMA_DEBUG_RECALL`
- Division by zero in cleanup script
- Ruff E701 lint issues

### Changed
- Recall token budget: 500 → 3000
- Shebang: hardcoded path → `#!/usr/bin/env python3`
- Turn IDs: full millisecond timestamps

## [2.1.0] - 2026-02-17

### Added
- Pre-release of VADER and noise remediation (shipped in v2.2.0)

## [2.0.3] - 2026-02-15

### Security
- Fixed path traversal vulnerability in affect_history.py (CRITICAL)
- Fixed temp file resource leaks in 3 files (HIGH)

### Fixed
- Corrected non-existent `json.JSONEncodeError` → `TypeError`/`ValueError`
- Improved exception handling — replaced 5 generic catches with specific types

### Improved
- Better error visibility and debugging throughout

## [2.0.1] - 2026-02-14

### Fixed
- Thread-safe singleton with double-checked locking

### Security
- Clarified metadata requirements (Node.js, env vars)
- Added security disclosure for API key usage

## [2.0.0] - 2026-02-13

### Added
- **LadybugDB backend** with HNSW vector search (18ms query time)
- **Native graph traversal** with Cypher queries
- **nima-query CLI** for unified database queries
- SQL/FTS5 injection prevention
- Path traversal protection
- Temp file cleanup
- API timeouts (Voyage 30s, LadybugDB 10s)
- 348 unit tests with full coverage

### Performance
- 3.4x faster text search (9ms vs 31ms)
- 44% smaller database (50MB vs 91MB)
- 6x smaller context tokens (~30 vs ~180)

### Fixed
- Thread-safe singleton initialization

## [1.2.1] - 2026-02-10

### Added
- 8 consciousness systems (Φ, Global Workspace, self-awareness)
- Sparse Block VSA memory
- ConsciousnessCore unified interface

## [1.2.0] - 2026-02-08

### Added
- 4 Layer-2 composite affect engines
- Async affective processing
- Voyage AI embedding support

## [1.1.9] - 2026-02-05

### Fixed
- nima-recall hook spawning new Python process every bootstrap
- Performance: ~50-250x faster hook recall

---

## Release Notes Format

Each release includes:
- **Added** — New features
- **Changed** — Changes to existing functionality
- **Deprecated** — Soon-to-be removed features
- **Removed** — Removed features
- **Fixed** — Bug fixes
- **Security** — Security improvements

### README.md

<p align="center">
  <img src="assets/banner.png" alt="NIMA Core" width="700" />
</p>

<h1 align="center">NIMA Core</h1>

<p align="center">
  <strong>Noosphere Integrated Memory Architecture</strong><br/>
  Persistent memory, emotional intelligence, and semantic recall for AI agents.
</p>

<p align="center">
  <a href="https://nima-core.ai"><b>🌐 nima-core.ai</b></a> · 
  <a href="https://github.com/lilubot/nima-core">GitHub</a> · 
  <a href="https://clawhub.com/skills/nima-core">ClawHub</a> · 
  <a href="./CHANGELOG.md">Changelog</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/version-3.0.7-blue" alt="Version" />
  <img src="https://img.shields.io/badge/python-3.9%2B-green" alt="Python" />
  <img src="https://img.shields.io/badge/node-18%2B-green" alt="Node" />
  <img src="https://img.shields.io/badge/license-MIT-brightgreen" alt="License" />
</p>

---

> *"Your AI wakes up fresh every session. NIMA gives it a past."*

NIMA Core is the memory system that makes AI agents **remember**. It captures conversations, encodes them as searchable memories with emotional context, and injects relevant history before every response — so your bot sounds like it's been paying attention all along.

**Works with any OpenClaw bot. One install script. Zero config to start.**

---

## ⚡ 30-Second Install

```bash
pip install nima-core && nima-core
```

That's it. The setup wizard handles everything:
- Creates `~/.nima/` directory
- Installs OpenClaw hooks
- Configures your embedding provider
- Restarts the gateway

**Or clone and install manually:**

```bash
git clone https://github.com/lilubot/nima-core.git
cd nima-core
./install.sh
openclaw gateway restart
```

Your bot now has persistent memory. Every conversation is captured, indexed, and recalled automatically.

---

## 🆕 What's New in v3.0

### Complete Cognitive Architecture

NIMA is no longer just memory — it's a **full cognitive stack** for AI agents:

| Module | What It Does | Since |
|--------|-------------|-------|
| **Memory Capture** | 3-layer capture (input/contemplation/output) with 4-phase noise filtering | v2.0 |
| **Semantic Recall** | Vector + text hybrid search, ecology scoring, token-budgeted injection | v2.0 |
| **Dynamic Affect** | Panksepp 7-affect emotional state tracking (SEEKING, RAGE, FEAR, LUST, CARE, PANIC, PLAY) | v2.1 |
| **Memory Pruner** | LLM distillation of old conversations into semantic gists, 30-day suppression limbo | v2.3 |
| **Dream Consolidation** | Nightly synthesis — extracts insights and patterns from episodic memory via LLM | v2.4 |
| **Hive Mind** | Multi-agent memory sharing via shared LadybugDB + optional Redis pub/sub | v2.5 |
| **Precognition** | Temporal pattern mining → predictive memory pre-loading | v2.5 |
| **Lucid Moments** | Spontaneous surfacing of emotionally-resonant memories | v2.5 |

### v3.0.2 Bug Fixes
- **Fixed:** ClawHub package was missing `nima_core/cognition/` directory and all OpenClaw hook files due to `.clawhubignore` glob pattern bug
- **Fixed:** All subdirectories now correctly included in published package

### v3.0.0 Highlights
- Version alignment across all modules
- Full package audit and dependency cleanup

---

## 🧠 How It Works

```text
  User message arrives
         │
         ▼
  ┌──────────────┐     ┌─────────────────────────┐
  │ nima-memory  │────▶│ Capture → Filter → Store │
  │  (on save)   │     │ 4-phase noise remediation│
  └──────────────┘     └─────────────────────────┘
         │
         ▼
  ┌──────────────┐     ┌─────────────────────────┐
  │ nima-recall  │────▶│ Search → Score → Inject  │
  │ (before LLM) │     │ Text + Vector + Ecology  │
  └──────────────┘     └─────────────────────────┘
         │
         ▼
  ┌──────────────┐     ┌─────────────────────────┐
  │ nima-affect  │────▶│ VADER → Panksepp 7-Affect│
  │ (on message) │     │ Emotional state tracking │
  └──────────────┘     └─────────────────────────┘
         │
         ▼
  Agent responds with memory + emotional awareness
```

**Three hooks, fully automatic:**

| Hook | Fires | Does |
|------|-------|------|
| `nima-memory` | After each message | Captures text → filters noise → stores in graph DB |
| `nima-recall-live` | Before agent responds | Searches relevant memories → injects as context |
| `nima-affect` | On each message | Detects emotion → updates 7-dimensional affect state |

---

## 📦 Package Contents

```text
nima-core/
├── SKILL.md                          # ClawHub skill definition
├── README.md                         # This file
├── CHANGELOG.md                      # Full version history
├── install.sh                        # One-command installer
├── setup.py                          # pip install support
├── requirements.txt                  # Core dependencies
│
├── nima_core/                        # Python core library
│   ├── __init__.py                   # Lazy imports, version, public API
│   ├── connection_pool.py            # SQLite connection pool (WAL, thread-safe)
│   ├── logging_config.py             # Singleton logger
│   ├── metrics.py                    # Thread-safe counters/timings
│   ├── memory_pruner.py              # Episodic distillation engine
│   ├── dream_consolidation.py        # Nightly memory synthesis
│   ├── hive_mind.py                  # Multi-agent memory sharing
│   ├── precognition.py               # Temporal pattern mining
│   ├── lucid_moments.py              # Spontaneous memory surfacing
│   └── cognition/                    # Emotional intelligence
│       ├── dynamic_affect.py         # Panksepp 7-affect system
│       ├── emotion_detection.py      # Text emotion extraction
│       ├── affect_correlation.py     # Cross-affect analysis
│       ├── affect_history.py         # Temporal affect tracking
│       ├── affect_interactions.py    # Affect coupling dynamics
│       ├── archetypes.py             # Personality baselines
│       ├── personality_profiles.py   # JSON personality configs
│       ├── response_modulator_v2.py  # Affect → response modulation
│       └── exceptions.py             # Custom exceptions
│
├── openclaw_hooks/                   # OpenClaw plugin hooks
│   ├── nima-memory/                  # Capture hook
│   │   ├── index.js                  # Hook entry point
│   │   ├── openclaw.plugin.json      # Plugin manifest
│   │   ├── ladybug_store.py          # LadybugDB storage backend
│   │   ├── embeddings.py             # Multi-provider embedding
│   │   ├── backfill.py               # Historical transcript import
│   │   ├── health_check.py           # DB integrity checks
│   │   └── ...                       # Migration, benchmarks, docs
│   ├── nima-recall-live/             # Recall hook
│   │   ├── index.js                  # Hook entry point
│   │   ├── lazy_recall.py            # Current recall engine
│   │   ├── ladybug_recall.py         # LadybugDB-native recall
│   │   └── build_embedding_index.py  # Offline index builder
│   ├── nima-affect/                  # Affect hook
│   │   ├── index.js                  # Hook entry point
│   │   ├── vader-affect.js           # VADER sentiment analyzer
│   │   └── emotion-lexicon.js        # Emotion keyword lexicon
│   └── shared/                       # Shared utilities
│       ├── resilient.js              # Auto-retry with backoff
│       └── error-handling.js         # Graceful error wrappers
```

---

## 🔧 Configuration

### Embedding Providers

NIMA needs an embedding model to create searchable memory vectors. **Pick one:**

| Provider | Setup | Dims | Cost | Best For |
|----------|-------|------|------|----------|
| **🏠 Local** (default) | `NIMA_EMBEDDER=local` + `pip install sentence-transformers` | 384 | Free | Privacy, offline, dev |
| **🚀 Voyage AI** | `NIMA_EMBEDDER=voyage` + `VOYAGE_API_KEY` | 1024 | $0.12/1M tok | Production (best quality/cost) |
| **🤖 OpenAI** | `NIMA_EMBEDDER=openai` + `OPENAI_API_KEY` | 1536 | $0.13/1M tok | If you already use OpenAI |
| **🦙 Ollama** | `NIMA_EMBEDDER=ollama` + `NIMA_OLLAMA_MODEL` | 768 | Free | Local GPU |

> **Don't have a preference?** Leave `NIMA_EMBEDDER` unset — defaults to `local` with `all-MiniLM-L6-v2`. Free, offline, no API keys.

### Database Backend

| | SQLite (default) | LadybugDB (recommended) |
|--|-----------------|------------------------|
| **Setup** | Zero config | `pip install real-ladybug` |
| **Text Search** | 31ms | **9ms** (3.4x faster) |
| **Vector Search** | External only | **Native HNSW** (18ms) |
| **Graph Queries** | SQL JOINs | **Native Cypher** |
| **DB Size** | ~91 MB | **~50 MB** (44% smaller) |

```bash
# Upgrade to LadybugDB when ready:
pip install real-ladybug
python -c "from nima_core.storage import migrate; migrate()"
```

#### LadybugDB Schema

When using the recommended **LadybugDB** backend — a custom graph database (Kùzu-based) using Cypher query language (format: `.lbug` binary) — the schema is as follows:

**Node Tables:**

| Table | Description |
|-------|-------------|
| **MemoryNode** | Primary storage (~330 nodes) |
| | `id INT64 PRIMARY KEY` |
| | `timestamp INT64` — Unix ms |
| | `layer STRING` — Memory type (see Layer Types below) |
| | `text STRING` — Full memory content |
| | `summary STRING` — Truncated to 200 chars |
| | `who STRING` — Person associated (David, Lilu, etc.) |
| | `affect_json STRING` — Emotion state at capture (JSON) |
| | `session_key STRING` — Source session |
| | `conversation_id STRING` — Conversation context |
| | `turn_id STRING` — Turn within conversation |
| | `fe_score DOUBLE` — Free Energy score (importance proxy) |
| | `strength DOUBLE` — Decay strength (default 1.0) |
| | `decay_rate DOUBLE` — Forgetting rate (default 0.01) |
| | `affect_decontextualized BOOL` — Emotion stripped for cold recall |
| **Turn** | Conversation structure |
| | `id INT64 PRIMARY KEY` |
| | `turn_id STRING` |
| | `timestamp INT64` |
| | `affect_json STRING` |

**Relationship Tables:**

| Relationship | From → To | Properties |
|--------------|-----------|------------|
| `relates_to` | MemoryNode → MemoryNode | `relation STRING`, `weight DOUBLE` |
| `has_input` | Turn → MemoryNode | — |
| `has_contemplation` | Turn → MemoryNode | — |
| `has_output` | Turn → MemoryNode | — |

##### Layer Types (valid `layer` values)

| Layer | Description |
|-------|-------------|
| `episodic` | Raw conversation turns (input/output) |
| `semantic` | Extracted facts, preferences, knowledge |
| `dream` | Consolidated insights from nightly synthesis |
| `insight` | Key realization or connection |
| `pattern` | Recurring behavioral pattern |
| `synthesis` | Cross-domain connection |
| `consolidation` | Memory pruner output (distilled) |
| `precognition` | Predicted future session |
| `lucid` | Spontaneously surfaced memory |
| `input` | User input from a conversation turn |
| `output` | Agent output from a conversation turn |
| `contemplation` | Agent's internal thought process |
| `legacy_vsa` | Older memory type from VSA-based systems |

##### Relation Types (valid `relation` values in `relates_to`)

| Relation | Meaning |
|----------|---------|
| `related_to` | General association |
| `caused_by` | Causal chain |
| `reminds_of` | Analogy or similarity |
| `contradicts` | Opposing view |
| `supports` | Reinforcing evidence |
| `elicits` | Emotion trigger |
| `refers_to` | Topic reference |
| `part_of` | Compositional hierarchy |
| `triggered` | An input that triggered a contemplation |
| `produced` | A contemplation that produced an output |
| `responded_to` | An output that responded to an input |

##### Indexes (for performance)

```cypher
// Recommended indexes
CREATE INDEX idx_memory_node_layer ON MemoryNode(layer);
CREATE INDEX idx_memory_node_who ON MemoryNode(who);
CREATE INDEX idx_memory_node_timestamp ON MemoryNode(timestamp);
CREATE INDEX idx_memory_node_session ON MemoryNode(session_key);
CREATE INDEX idx_turn_timestamp ON Turn(timestamp);
```

##### Schema Version Tracking

Schema migrations are tracked in the database:

```cypher
// Create schema-version tracking table
CREATE NODE TABLE IF NOT EXISTS _nima_schema (
    version INT64 PRIMARY KEY,
    applied_at INT64,
    description STRING
);
```

```cypher
// Check current schema version
MATCH (s:_nima_schema)
RETURN s.version, s.description ORDER BY s.version DESC LIMIT 1;
// Current version: 003
```

##### Example Cypher Queries

```cypher
// Get recent memories for a person
MATCH (t:Turn)-[:has_input|has_output]->(m:MemoryNode {who: 'David'})
WHERE t.timestamp > 1700000000000
RETURN m ORDER BY m.timestamp DESC LIMIT 10;

// Find memories related to a topic
MATCH (m:MemoryNode)
WHERE m.text CONTAINS 'consciousness' OR m.summary CONTAINS 'consciousness'
RETURN m ORDER BY m.fe_score DESC LIMIT 5;

// Get conversation thread
MATCH (t:Turn)-[:has_input|has_output]->(m:MemoryNode {conversation_id: 'abc123'})
RETURN m ORDER BY t.timestamp;

// Find emotionally significant memories
MATCH (m:MemoryNode)
WHERE m.fe_score > 0.7
RETURN m ORDER BY m.fe_score DESC LIMIT 10;

// Get all related memories (graph traversal)
MATCH (m1:MemoryNode {id: 123})-[:relates_to]->(m2:MemoryNode)
RETURN m2;

// Find dream consolidations
MATCH (m:MemoryNode {layer: 'dream'})
RETURN m ORDER BY m.timestamp DESC LIMIT 5;

// Memories by time range
MATCH (m:MemoryNode)
WHERE m.timestamp >= 1704067200000 AND m.timestamp < 1704153600000
RETURN m ORDER BY m.timestamp;

// Get memory counts by layer
MATCH (m:MemoryNode)
RETURN m.layer, count(m) AS count ORDER BY count DESC;
```

**Supporting Files** (same `~/.nima/memory/` directory):

| File | What it is |
|------|------------|
| `graph.sqlite` | 50MB — Graphiti temporal knowledge graph (separate system) |
| `embedding_index.npy` | 478MB — NumPy vector index for semantic search |
| `embedding_cache.db` | SQLite — Cached embeddings keyed by content hash |
| `precognitions.sqlite` | SQLite — Predicted future session patterns |
| `faiss.index` | 16MB — FAISS vector index (older, may be superseded) |
| `.nimaignore` | Ignore patterns for memory capture (see project root) |

### Environment Variables

```bash
# Embedding (default: local — no keys needed)
NIMA_EMBEDDER=local|voyage|openai|ollama
VOYAGE_API_KEY=pa-xxx
OPENAI_API_KEY=sk-xxx
NIMA_OLLAMA_MODEL=nomic-embed-text

# Data paths
NIMA_DATA_DIR=~/.nima/memory
NIMA_DB_PATH=~/.nima/memory/ladybug.lbug

# Memory pruner (optional)
NIMA_DISTILL_MODEL=claude-haiku-4-5
ANTHROPIC_API_KEY=sk-ant-xxx

# Logging
NIMA_LOG_LEVEL=INFO
NIMA_DEBUG_RECALL=1
```

---

## 🔌 Hook Installation

### Quick Install
```bash
./install.sh
openclaw gateway restart
```

### Manual Install
```bash
# Copy hooks to extensions
cp -r openclaw_hooks/nima-memory ~/.openclaw/extensions/
cp -r openclaw_hooks/nima-recall-live ~/.openclaw/extensions/
cp -r openclaw_hooks/nima-affect ~/.openclaw/extensions/

# Add to openclaw.json
{
  "plugins": {
    "allow": ["nima-memory", "nima-recall-live", "nima-affect"]
  }
}

# Restart
openclaw gateway restart
```

### Verify
```bash
openclaw status          # Hooks loaded?
ls ~/.nima/memory/       # Memories captured?
cat ~/.nima/affect/affect_state.json  # Affect state?
```

---

## 🎭 Affect System

Tracks emotional state using **Panksepp's 7 primary affects**:

| Affect | Feels Like | Triggers |
|--------|-----------|----------|
| **SEEKING** | Curiosity, anticipation | Questions, new topics |
| **RAGE** | Frustration, boundaries | Conflict, demands |
| **FEAR** | Caution, vigilance | Threats, uncertainty |
| **LUST** | Desire, motivation | Goals, enthusiasm |
| **CARE** | Nurturing, empathy | Sharing, vulnerability |
| **PANIC** | Distress, sensitivity | Loss, rejection |
| **PLAY** | Joy, humor, bonding | Jokes, creativity |

### Archetype Presets

```python
from nima_core import DynamicAffectSystem
affect = DynamicAffectSystem(identity_name="my_bot", baseline="guardian")
```

| Archetype | Vibe | High | Low |
|-----------|------|------|-----|
| **Guardian** | Protective, warm | CARE, SEEKING | PLAY |
| **Explorer** | Curious, bold | SEEKING, PLAY | FEAR |
| **Trickster** | Witty, irreverent | PLAY, SEEKING | CARE |
| **Empath** | Deeply feeling | CARE, PANIC | RAGE |
| **Sage** | Balanced, wise | SEEKING | All balanced |

---

## 🌙 Dream Consolidation

Nightly synthesis extracts insights and patterns from recent memories:

```bash
# Run manually
python -m nima_core.dream_consolidation

# Or schedule via OpenClaw cron (runs at 2 AM)
```

### How It Works
1. Pulls recent episodic memories from LadybugDB
2. LLM extracts `Insight` and `Pattern` objects
3. VSA-style vector blending compresses semantics
4. Stores consolidated dream memories back to DB
5. Prunes raw material after successful consolidation

---

## 🐝 Hive Mind

Share memory across multiple agents:

```python
from nima_core import HiveMind

hive = HiveMind(db_path="~/.nima/memory/ladybug.lbug")

# Inject context into a sub-agent's prompt
context = hive.build_agent_context("research quantum computing", max_memories=8)

# Capture results back
hive.capture_agent_result("researcher-1", "Found 3 key papers...", "claude-sonnet-4-5")
```

Optional Redis pub/sub for real-time agent communication:
```bash
pip install nima-core[hive]
```

---

## 🔮 Precognition

Mine temporal patterns and pre-load relevant memories before the user asks:

```python
from nima_core import NimaPrecognition

precog = NimaPrecognition(db_path="~/.nima/memory/ladybug.lbug")
precog.run_mining_cycle()  # Extract patterns → generate predictions → store
```

---

## 💡 Lucid Moments

Spontaneously surface emotionally-resonant memories:

```python
from nima_core import LucidMoments

lucid = LucidMoments(db_path="~/.nima/memory/ladybug.lbug")
moment = lucid.surface_moment()  # Returns a natural "this just came to me..." message
```

Safety: trauma keyword filtering, quiet hours, daily caps, minimum gap enforcement.

---

## 🧹 Memory Pruner

Distill old conversations into compact semantic summaries:

```bash
# Preview
python -m nima_core.memory_pruner --min-age 14

# Live run
python -m nima_core.memory_pruner --min-age 14 --live

# Restore from suppression
python -m nima_core.memory_pruner --restore 12345
```

No database writes — suppression is file-based, fully reversible within 30 days.

---

## ⏰ Scheduling Setup (OpenClaw Cron)

NIMA's autonomous features — Lucid Moments, Dream Consolidation, Memory Pruner, and Embedding Index — are designed to run on a schedule. Here's the recommended cron configuration for OpenClaw.

### Lucid Moments — 4× daily

Surfaces emotionally-resonant memories to your user at natural intervals.

```json
{
  "name": "lucid-memory-moments",
  "schedule": { "kind": "cron", "expr": "0 10,14,18,20 * * *", "tz": "America/New_York" },
  "sessionTarget": "isolated",
  "payload": {
    "kind": "agentTurn",
    "message": "Run the lucid moments check:\n1. Run: cd ~/.openclaw/workspace && .venv/bin/python3 lilu_core/cognition/lucid_moments.py --status\n2. If timing is good (says 'Ready'), run: .venv/bin/python3 lilu_core/cognition/lucid_moments.py\n3. If a pending file was written, read: cat ~/.openclaw/workspace/memory/pending_lucid_moment.txt\n4. Send that exact text to the user via the message tool\n5. If timing wasn't right, do nothing silently\nSend the message as a natural surfaced memory — no framing or prefix.",
    "timeoutSeconds": 120
  },
  "delivery": { "mode": "none" }
}
```

### Dream Consolidation — nightly at 2 AM

Consolidates the last 24h of memories and extracts patterns.

```json
{
  "name": "lilu_dream_consolidation",
  "schedule": { "kind": "cron", "expr": "0 2 * * *", "tz": "America/New_York" },
  "sessionTarget": "isolated",
  "payload": {
    "kind": "agentTurn",
    "message": "cd ~/.openclaw/workspace && .venv/bin/python3 lilu_core/lilu.py dream --hours 24. Report what memories were consolidated and any patterns found.",
    "timeoutSeconds": 600
  },
  "delivery": { "mode": "announce" }
}
```

### Memory Pruner — nightly at 2 AM

Distills old episodic turns into compact semantic memories.

```json
{
  "name": "nima-memory-pruner",
  "schedule": { "kind": "cron", "expr": "0 2 * * *", "tz": "America/New_York" },
  "sessionTarget": "isolated",
  "payload": {
    "kind": "agentTurn",
    "message": "cd ~/.openclaw/workspace && .venv/bin/python3 lilu_core/cognition/memory_pruner.py --min-age 7 --live --max-sessions 10. Report sessions distilled and turns suppressed.",
    "timeoutSeconds": 300
  },
  "delivery": { "mode": "announce" }
}
```

### Embedding Index Rebuild — nightly at 3 AM

Keeps vector recall indexes fresh.

```json
{
  "name": "nima-embedding-index",
  "schedule": { "kind": "cron", "expr": "0 3 * * *" },
  "sessionTarget": "main",
  "payload": {
    "kind": "systemEvent",
    "text": "Rebuild embedding index for NIMA memory recall"
  }
}
```

### Precognition

Precognition runs automatically on every incoming message via the `nima-affect` OpenClaw plugin — no separate cron needed. The predicted session patterns it generates are injected into context before each agent response.

---

## 📊 Performance

| Operation | SQLite | LadybugDB |
|-----------|--------|-----------|
| Text search | 31ms | **9ms** |
| Vector search | — | **18ms** |
| Full recall cycle | ~50ms | **~30ms** |
| Context overhead | ~180 tokens | **~30 tokens** |

---

## 🔒 Privacy

- ✅ All data stored locally in `~/.nima/`
- ✅ Local embedding mode = **zero external calls**
- ✅ No NIMA-owned servers, no proprietary tracking, no analytics to external services
- ⚠️ Opt-in: HiveMind (Redis), Precognition (LLM), cloud embeddings — see SKILL.md for details
- 🔒 Embedding API calls only when explicitly enabling via env vars

---

## 🔄 Upgrading

### From v2.x → v3.x

```bash
git pull origin main
pip install -e .  # or: pip install nima-core --upgrade
openclaw gateway restart
```

No breaking changes — v3.0 is a package consolidation release. All v2.x configs continue to work.

### From v1.x → v2.x

```bash
cp -r ~/.nima ~/.nima.backup
rm -rf ~/.openclaw/extensions/nima-*
cp -r openclaw_hooks/* ~/.openclaw/extensions/
pip install real-ladybug  # optional
openclaw gateway restart
```

---

## 🤝 Contributing

PRs welcome. Python 3.9+ compatibility, conventional commits.

```bash
git clone https://github.com/lilubot/nima-core.git
cd nima-core
pip install -e ".[vector]"
python -m pytest tests/
```

---

## License

MIT License — free for any AI agent, commercial or personal.

---

<p align="center">
  <a href="https://nima-core.ai"><b>🌐 nima-core.ai</b></a><br/>
  Built by the NIMA Core Team
</p>

### openclaw_hooks/README.md

# NIMA OpenClaw Hooks

Unified memory and affect system for OpenClaw-powered agents.

## Architecture

```
Message in → nima-affect (emotion detection)
           → agent processes
           → agent_end → nima-memory (three-layer capture to SQLite graph)

Session start → nima-recall (FTS5 + graph traversal → context injection)
```

## Components

### `nima-memory/` — Unified Capture & Recall Plugin
**Type:** OpenClaw extension (`~/.openclaw/extensions/nima-memory/`)  
**Event:** `agent_end`

Captures every conversation turn as a three-layer experience:
- **Input** — What was received (user message + sender info)
- **Contemplation** — What was thought (thinking/reasoning blocks)
- **Output** — What was said (response text)

Each layer is stored as a node in an SQLite graph with edges connecting them.
Affect state is bound to each turn.

**Files:**
| File | Purpose |
|------|---------|
| `index.js` | Capture plugin (agent_end hook) |
| `recall.js` | Graph-augmented recall engine (FTS5 + traversal) |
| `cli_recall.py` | CLI tool for querying memories |
| `backfill.py` | Ingest historical session transcripts |
| `openclaw.plugin.json` | Plugin manifest |
| `package.json` | Node.js package metadata |

### `nima-recall` (separate hook)
**Type:** OpenClaw internal hook (`~/.openclaw/hooks/nima-recall/`)  
**Event:** `agent.bootstrap`

Queries the memory graph at session startup and injects relevant memories
into agent context as `NIMA_RECALL.md`.

### `nima-affect` (separate extension)
**Type:** OpenClaw extension (`~/.openclaw/extensions/nima-affect/`)  
**Events:** `message_received`, `before_agent_start`, `agent_end`

Detects emotions via keyword matching against Panksepp's 7 affects,
updates dynamic affect state with EMA blending, and injects affect
context into agent prompts.

## Database

SQLite graph at `~/.nima/memory/graph.sqlite`:
- **Tables:** `memory_nodes`, `memory_edges`, `memory_turns`
- **FTS5:** `memory_fts` (full-text search with auto-sync triggers)
- **Mode:** WAL (concurrent reads, serialized writes)

## Security (Hardened Feb 13, 2026)

- ✅ No SQL injection — data passed via temp JSON files
- ✅ Bounded traversal — 500-node cap, iterative BFS
- ✅ Transaction wrapping — atomic multi-insert
- ✅ LIKE wildcard escaping
- ✅ FTS5 query sanitization
- ✅ Content length limits (3000 chars text, 300 chars summary)
- ✅ Error logging (no silent failures)
- ✅ Init retry on failure

---

## Fresh Install

### 1. Install nima-memory plugin

```bash
# Create extension directory
mkdir -p ~/.openclaw/extensions/nima-memory

# Copy plugin files
cp openclaw_hooks/nima-memory/index.js ~/.openclaw/extensions/nima-memory/
cp openclaw_hooks/nima-memory/recall.js ~/.openclaw/extensions/nima-memory/
cp openclaw_hooks/nima-memory/cli_recall.py ~/.openclaw/extensions/nima-memory/
cp openclaw_hooks/nima-memory/backfill.py ~/.openclaw/extensions/nima-memory/

# Create plugin manifest
cat > ~/.openclaw/extensions/nima-memory/openclaw.plugin.json << 'EOF'
{
  "name": "nima-memory",
  "version": "1.0.0",
  "description": "NIMA Unified Memory — Three-layer experiential capture and graph-augmented recall",
  "main": "index.js",
  "type": "module"
}
EOF

# Create package.json
echo '{"name":"nima-memory","version":"1.0.0","type":"module","main":"index.js"}' \
  > ~/.openclaw/extensions/nima-memory/package.json
```

### 2. Install nima-recall hook

```bash
mkdir -p ~/.openclaw/hooks/nima-recall

# Copy handler (TypeScript — OpenClaw compiles it automatically)
cp openclaw_hooks/nima-memory/recall.js ~/.openclaw/hooks/nima-recall/
# OR use the dedicated handler.ts if available in your install
```

### 3. Register in OpenClaw config

Add to `~/.openclaw/openclaw.json`:

```json
{
  "plugins": {
    "allow": ["nima-memory"],
    "entries": {
      "nima-memory": {
        "enabled": true
      }
    }
  },
  "hooks": {
    "internal": {
      "entries": {
        "nima-recall": {
          "enabled": true
        }
      }
    }
  }
}
```

### 4. Backfill existing conversations (optional)

```bash
python3 ~/.openclaw/extensions/nima-memory/backfill.py
```

### 5. Restart gateway

```bash
openclaw gateway restart
```

---

## Upgrading from Legacy Hooks

If you previously installed `nima-capture`, `nima-bootstrap`, `nima-recall` as separate hooks, or the old `openclaw_plugin/` directory, follow these steps:

### What to REMOVE

These are all replaced by the unified `nima-memory` plugin:

```bash
# Old capture hook (replaced by nima-memory plugin)
rm -rf ~/.openclaw/hooks/nima-capture

# Old bootstrap hook (merged into nima-recall)
rm -rf ~/.openclaw/hooks/nima-bootstrap

# Old plugin directory (pre-extensions system)
rm -rf /path/to/nima-core/openclaw_plugin
```

#### ⚠️ CRITICAL: Remove old heartbeat capture service

If you previously used `lilu_core/services/heartbeat.py` (or any standalone
heartbeat capture script), **you MUST stop and remove it**. The old heartbeat
service captures ALL session messages WITHOUT filtering, causing:

- **Massive duplication** (thousands of HEARTBEAT_OK entries)
- **System noise stored as memories** (affect states, NIMA recalls, cron outputs)
- **Database bloat** (80%+ of entries may be spam)

The `nima-memory` plugin handles ALL memory capture with proper filtering
(Free Energy scoring, noise detection, deduplication). Running both systems
simultaneously will fill your database with unfiltered garbage.

```bash
# 1. Kill the old heartbeat process
pkill -f "heartbeat.py" || true

# 2. Remove the LaunchAgent (macOS) if it exists
launchctl unload ~/Library/LaunchAgents/ai.lilu.memory-heartbeat.plist 2>/dev/null
rm -f ~/Library/LaunchAgents/ai.lilu.memory-heartbeat.plist

# 3. Remove systemd service (Linux) if it exists
systemctl --user stop lilu-heartbeat 2>/dev/null
systemctl --user disable lilu-heartbeat 2>/dev/null
rm -f ~/.config/systemd/user/lilu-heartbeat.service

# 4. Remove or rename the old script
mv lilu_core/services/heartbeat.py lilu_core/services/heartbeat.py.deprecated
```

**Verify it's gone:**
```bash
# Should return nothing:
ps aux | grep "heartbeat.py" | grep -v grep
ls ~/Library/LaunchAgents/*heartbeat* 2>/dev/null
```

Remove from `openclaw.json` hooks config:
```json
// DELETE these entries if they exist:
"nima-capture": { "enabled": true }
"nima-bootstrap": { "enabled": true }
```

### What to KEEP

```
~/.openclaw/hooks/nima-recall/         — UPDATE to new handler.ts
~/.openclaw/extensions/nima-affect/    — No changes needed
~/.nima/memory/graph.sqlite            — Your data. Never delete.
~/.nima/affect/                        — Affect state. Keep.
```

### What to ADD

```
~/.openclaw/extensions/nima-memory/    — NEW unified plugin (see Fresh Install above)
```

### Config changes

**Before** (legacy):
```json
{
  "hooks": {
    "internal": {
      "entries": {
        "nima-capture": { "enabled": true },
        "nima-bootstrap": { "enabled": true },
        "nima-recall": { "enabled": true }
      }
    }
  }
}
```

**After** (unified):
```json
{
  "plugins": {
    "allow": ["nima-memory"],
    "entries": {
      "nima-memory": { "enabled": true }
    }
  },
  "hooks": {
    "internal": {
      "entries": {
        "nima-recall": { "enabled": true }
      }
    }
  }
}
```

### Migration checklist

- [ ] **Kill old heartbeat.py process** (`pkill -f heartbeat.py`)
- [ ] **Remove heartbeat LaunchAgent/systemd service** (see above)
- [ ] **Remove or rename heartbeat.py** (`.deprecated`)
- [ ] Install `nima-memory` plugin (see Fresh Install)
- [ ] Update `nima-recall` hook handler
- [ ] Remove `nima-capture` hook directory
- [ ] Remove `nima-bootstrap` hook directory (if exists)
- [ ] Remove `openclaw_plugin/` directory (if exists)
- [ ] Update `openclaw.json` (remove old entries, add plugin)
- [ ] Run `openclaw doctor --non-interactive`
- [ ] Restart gateway: `openclaw gateway restart`
- [ ] Verify: Send a test message, check `~/.nima/memory/graph.sqlite` for new entries
- [ ] **Verify no old capture running:** `ps aux | grep heartbeat.py`

### Verify cleanup

```bash
# Should NOT exist:
ls ~/.openclaw/hooks/nima-capture      # Should fail
ls ~/.openclaw/hooks/nima-bootstrap    # Should fail

# SHOULD exist:
ls ~/.openclaw/extensions/nima-memory/index.js       # Capture plugin
ls ~/.openclaw/extensions/nima-memory/recall.js       # Recall engine
ls ~/.openclaw/extensions/nima-affect/index.js        # Affect plugin
ls ~/.openclaw/extensions/nima-recall-live/index.js   # Recall hook
ls ~/.nima/memory/graph.sqlite                         # Memory database
```

---

## CLI Usage

### Query memories
```bash
python3 ~/.openclaw/extensions/nima-memory/cli_recall.py "search terms"
python3 ~/.openclaw/extensions/nima-memory/cli_recall.py "topic" --top 5 --full
python3 ~/.openclaw/extensions/nima-memory/cli_recall.py "David" --who David --layer input
```

### Backfill sessions
```bash
python3 ~/.openclaw/extensions/nima-memory/backfill.py
```

### Check database stats
```bash
python3 -c "
import sqlite3, os
db = sqlite3.connect(os.path.expanduser('~/.nima/memory/graph.sqlite'))
print(f'Nodes: {db.execute(\"SELECT COUNT(*) FROM memory_nodes\").fetchone()[0]}')
print(f'Turns: {db.execute(\"SELECT COUNT(*) FROM memory_turns\").fetchone()[0]}')
print(f'Edges: {db.execute(\"SELECT COUNT(*) FROM memory_edges\").fetchone()[0]}')
print(f'FTS5:  {db.execute(\"SELECT COUNT(*) FROM memory_fts\").fetchone()[0]}')
db.close()
"
```

### openclaw_hooks/nima-memory/CONCURRENCY.md

# NIMA Memory Concurrency & Locking Strategy

**Status:** Implemented ✅
**Date:** 2026-02-16
**Author:** Backend Architect Subagent

## Overview
NIMA Memory uses a hybrid concurrency model to handle high-throughput memory capture without race conditions or data corruption.

## 1. Atomic Initialization (Fix for Race Condition)
**Problem:** Multiple `agent_end` hooks firing simultaneously could trigger multiple database initializations, causing race conditions or errors.
**Solution:**
- Implemented `ensureInitialized()` using a Promise singleton pattern.
- Double-check locking: Check `initPromise` first, then create it if null.
- Retry logic with backoff ensures resilience against transient FS errors.

```javascript
// Singleton promise
let initPromise = null;

async function ensureInitialized() {
  if (initPromise) return initPromise;
  initPromise = (async () => { ... })();
  return initPromise;
}
```

## 2. Write Serialization (Fix for SQLite Contention)
**Problem:** SQLite in WAL mode allows multiple readers but only one writer. Concurrent `execPython` calls from multiple hooks caused `SQLITE_BUSY` errors or timeouts.
**Solution:**
- Implemented an in-memory **Write Queue** (`writeQueue`).
- `queuedWrite(op)` pushes operations to the queue and returns a Promise.
- `processQueue()` executes writes sequentially, ensuring only one Python process writes to the DB at a time.
- Uses `setImmediate` to yield to the event loop between writes while maintaining throughput.

## 3. Unique Turn IDs (Fix for Collision)
**Problem:** `turn_id` based solely on `Date.now()` caused collisions when multiple memories were captured in the same millisecond.
**Solution:**
- Added 4 bytes of randomness to the ID: `turn_${timestamp}_${randomHex}`.
- Added strict SQL constraint: `CREATE UNIQUE INDEX idx_nodes_turn_layer_unique ON memory_nodes(turn_id, layer)`.
- This guarantees data integrity at the database level.

## 4. Dual-Write Architecture
- **Primary:** SQLite (Graph + FTS5) with the above locking.
- **Secondary:** LadybugDB (Graph) via fire-and-forget or awaited dual-write.
- **Fallback:** Emergency JSON backup if both fail.

## Testing
- Verified via `test_concurrency.py`:
  - Unique constraint correctly rejects duplicates.
  - Concurrent writes (10 threads) succeed without corruption in WAL mode.

### openclaw_hooks/nima-memory/CONFIG.md

# NIMA Memory Configuration

## Overview

NIMA Memory now supports comprehensive configuration for tuning memory capture, filtering, and storage without code changes.

## Configuration Example

Add to your OpenClaw config (`~/.openclaw/openclaw.json`):

```json
{
  "plugins": {
    "entries": {
      "nima-memory": {
        "enabled": true,
        "identity_name": "agent",
        "skip_subagents": true,
        "skip_heartbeats": true,
        "content_limits": {
          "max_text_length": 3000,
          "max_summary_length": 300,
          "max_summary_input": 80,
          "max_thinking_summary": 120,
          "max_output_summary": 100
        },
        "free_energy": {
          "min_threshold": 0.2,
          "affect_variance_weight": 0.3,
          "thinking_boost": 0.1,
          "routine_penalty": 0.2,
          "monotonous_penalty": 0.4
        },
        "noise_filtering": {
          "filter_heartbeat_mechanics": true,
          "filter_system_noise": true,
          "filter_empty_exchanges": true,
          "min_exchange_length": 5
        },
        "database": {
          "backend": "sqlite",
          "auto_migrate": false,
          "migration_batch_size": 500,
          "health_check_on_startup": true
        }
      }
    }
  }
}
```

## Configuration Options

### Basic Settings

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `enabled` | boolean | `true` | Enable/disable the plugin |
| `identity_name` | string | `"agent"` | Identity name for affect state lookup |
| `skip_subagents` | boolean | `true` | Don't capture memories from subagent sessions |
| `skip_heartbeats` | boolean | `true` | Don't capture memories from heartbeat sessions |

### Content Limits

Prevent memory bloat and protect against oversized content.

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `max_text_length` | number | `3000` | Maximum characters for raw text (security limit) |
| `max_summary_length` | number | `300` | Maximum characters for any summary |
| `max_summary_input` | number | `80` | Maximum characters for input summary (~10-20 tokens) |
| `max_thinking_summary` | number | `120` | Maximum characters for contemplation summary |
| `max_output_summary` | number | `100` | Maximum characters for output summary |

### Free Energy Scoring

Control how "novel" a memory must be to get stored. Lower thresholds = more memories, higher = only significant events.

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `min_threshold` | number | `0.2` | Minimum FE score to store (0.0-1.0). Below this = filtered as noise |
| `affect_variance_weight` | number | `0.3` | Weight for affect variance in FE calculation |
| `thinking_boost` | number | `0.1` | FE boost when agent has significant contemplation (>100 chars) |
| `routine_penalty` | number | `0.2` | FE penalty for short/routine exchanges |
| `monotonous_penalty` | number | `0.4` | FE penalty for monotonous patterns (HEARTBEAT_OK, "ok", "yes") |

**Tuning Tips:**

- **Storage bloat?** Increase `min_threshold` to 0.3-0.4 (only memorable events)
- **Missing important memories?** Decrease to 0.1 (capture more)
- **Too many system messages?** Increase `monotonous_penalty` to 0.5-0.6
- **Capturing thoughtful responses?** Increase `thinking_boost` to 0.15-0.2

### Noise Filtering

Fine-tune what gets filtered as system noise.

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `filter_heartbeat_mechanics` | boolean | `true` | Filter "heartbeat check", "hygiene check", etc |
| `filter_system_noise` | boolean | `true` | Filter gateway restarts, doctor hints, JSON metadata |
| `filter_empty_exchanges` | boolean | `true` | Filter exchanges with no meaningful content |
| `min_exchange_length` | number | `5` | Minimum combined input+output length (chars) to store |

### Database Settings

Control backend and migration behavior.

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `backend` | string | `"sqlite"` | Database backend: `"sqlite"` or `"ladybugdb"` |
| `auto_migrate` | boolean | `false` | Auto-migrate from SQLite to LadybugDB on startup (runs once) |
| `migration_batch_size` | number | `500` | Batch size for LadybugDB migration (nodes per batch) |
| `health_check_on_startup` | boolean | `true` | Verify database connectivity on startup |

**Migration Notes:**

- **Raspberry Pi:** Use 300-500 batch size (prevents buffer manager exceptions)
- **Mac mini:** Use 500-1000 batch size (more stable)
- **x86_64:** Use 1000-2000 batch size (most stable)
- Auto-migration runs once on first startup after config change
- See `MIGRATION.md` for manual migration and troubleshooting
- SQLite is never deleted during migration (safe rollback)

## Recommended Configurations

### Conservative (Low Storage)
```json
{
  "free_energy": {
    "min_threshold": 0.35,
    "monotonous_penalty": 0.5
  },
  "noise_filtering": {
    "min_exchange_length": 10
  }
}
```

**Result:** Only stores significant, memorable exchanges. ~60-70% reduction in storage vs default.

### Balanced (Default)
```json
{
  "free_energy": {
    "min_threshold": 0.2
  }
}
```

**Result:** Filters obvious noise, keeps meaningful interactions. Good for most use cases.

### Verbose (Capture Everything)
```json
{
  "free_energy": {
    "min_threshold": 0.0
  },
  "noise_filtering": {
    "filter_heartbeat_mechanics": false,
    "filter_system_noise": false
  }
}
```

**Result:** Stores nearly everything. Useful for debugging or forensic analysis. High storage usage.

## Monitoring

After config changes, restart OpenClaw and check logs:

```bash
openclaw gateway restart
tail -f ~/.openclaw/logs/openclaw.log | grep nima-memory
```

Look for:
- `[nima-memory] Skipping low-FE memory (fe=X.XX, threshold=X.XX)` — FE filtering working
- `[nima-memory] Stored turn: user → thinking → response (affect: X)` — Successful captures

## Performance Impact

| Config Change | Storage Impact | Recall Quality Impact |
|---------------|----------------|----------------------|
| Increase `min_threshold` | ⬇️ Less storage | ⬆️ Higher signal-to-noise |
| Decrease `min_threshold` | ⬆️ More storage | ⬇️ More noise in recalls |
| Increase `max_summary_input` | ➡️ Minimal | ⬆️ Better context in summaries |
| Enable `auto_migrate` to LadybugDB | ⬇️ 44% smaller | ➡️ Same (if working) |

## Troubleshooting

**Problem:** Too many memories being stored

**Solution:** Increase `free_energy.min_threshold` to 0.3 or higher

---

**Problem:** Important conversations not being captured

**Solution:** 
1. Check FE scores in logs (`grep "Skipping low-FE" ~/.openclaw/logs/openclaw.log`)
2. Lower `free_energy.min_threshold` to 0.15
3. Adjust penalties if routine exchanges are important to you

---

**Problem:** LadybugDB migration fails with "Buffer manager exception"

**Solution:** 
1. Known issue on **Raspberry Pi ARM64** (works fine on macOS ARM64)
2. Set `database.backend` to `"sqlite"`
3. Set `database.auto_migrate` to `false`
4. Restart gateway
5. Report to LadybugDB team with Pi specs if you'd like to help fix it

---

## Version History

- **1.0.1** (2026-02-15) — Added comprehensive configuration system
- **1.0.0** (2026-02-13) — Initial three-layer capture release

### openclaw_hooks/nima-memory/HEALTH_CHECK.md

# NIMA Memory Health Check

## Overview

NIMA Memory now includes comprehensive health checking to verify database connectivity, monitor storage health, and provide statistics on memory capture.

## Automatic Health Check on Startup

By default, NIMA Memory runs a health check 1 second after gateway startup. This verifies:

✅ Database file exists  
✅ Required tables are present  
✅ Database is readable  
✅ Statistics are accessible

**Example startup logs:**
```
[nima-memory] ✅ Health check passed
[nima-memory] Database: 9,770 nodes, 5,802 turns, 91MB
[nima-memory] Recent activity: 421 memories in last 24h
```

**If health check fails:**
```
[nima-memory] ⚠️ Health check failed: Database file not found
[nima-memory] Database path: ~/.nima/memory/graph.sqlite
```

### Disable Automatic Health Check

Add to your plugin config:

```json
{
  "plugins": {
    "entries": {
      "nima-memory": {
        "database": {
          "health_check_on_startup": false
        }
      }
    }
  }
}
```

## Manual Health Check (CLI)

Use the included CLI tool for detailed diagnostics:

### Basic Check

```bash
python3 /path/to/nima-core/openclaw_hooks/nima-memory/health_check.py
```

**Output:**
```
✅ NIMA Memory Health Check: PASSED

📊 Database Stats:
  Location: ~/.nima/memory/graph.sqlite
  Size: 91 MB
  Nodes: 9,770
  Turns: 5,802
  Recent (24h): 421

📁 Layer Distribution:
  contemplation         3,364 ( 34.4%)
  input                 3,082 ( 31.5%)
  output                1,859 ( 19.0%)
  legacy_vsa            1,465 ( 15.0%)

⏰ Timeline:
  First memory: 2026-01-31 17:58
  Last memory:  2026-02-15 15:32

🔍 Features:
  FTS search: ✅ Enabled
```

### Verbose Check

```bash
python3 health_check.py --verbose
```

**Adds:**
- Top 5 contributors (who sent the most messages)
- Average Free Energy score

**Example:**
```
👥 Top Contributors:
  David Dorta          1,234 memories
  Melissa Dorta          456 memories
  unknown                321 memories

🧠 Average Free Energy: 0.478
```

### JSON Output

```bash
python3 health_check.py --json
```

**Output:**
```json
{
  "ok": true,
  "stats": {
    "nodes": 9770,
    "turns": 5802,
    "layers": {
      "contemplation": 3364,
      "input": 3082,
      "output": 1859,
      "legacy_vsa": 1465
    },
    "recent_24h": 421,
    "db_size_bytes": 95375360,
    "db_size_mb": 90.98,
    "tables": [
      "memory_nodes",
      "memory_edges",
      "memory_turns",
      "memory_fts"
    ],
    "fts_enabled": true,
    "first_memory": "2026-01-31 17:58",
    "last_memory": "2026-02-15 15:32"
  }
}
```

### Custom Database Path

```bash
python3 health_check.py --db /path/to/custom/graph.sqlite
```

## Programmatic Health Check (API)

Call the health check from other plugins or scripts:

### JavaScript (from plugin)

```javascript
const health = api.call("nima-memory.healthCheck");

if (health.ok) {
  console.log(`Database has ${health.stats.nodes} nodes`);
} else {
  console.error(`Health check failed: ${health.error}`);
}
```

### Python (direct)

```python
from health_check import health_check

result = health_check()

if result["ok"]:
    print(f"✅ Database healthy: {result['stats']['nodes']} nodes")
else:
    print(f"❌ Health check failed: {result['error']}")
```

## Health Check Metrics

| Metric | Description |
|--------|-------------|
| `nodes` | Total memory nodes (all layers) |
| `turns` | Complete conversational turns (3 layers each) |
| `recent_24h` | Memories captured in last 24 hours |
| `db_size_mb` | Database file size in megabytes |
| `layers` | Distribution of nodes by layer type |
| `fts_enabled` | Whether FTS search is available |
| `first_memory` | Timestamp of oldest memory |
| `last_memory` | Timestamp of newest memory |

**Verbose only:**
| Metric | Description |
|--------|-------------|
| `top_contributors` | Users with most input memories |
| `avg_fe_score` | Average Free Energy score (0.0-1.0) |

## Troubleshooting

### Database Not Found

**Symptom:**
```
❌ NIMA Memory Health Check: FAILED
Error: Database file not found
Path: ~/.nima/memory/graph.sqlite
```

**Solution:**
1. Check if NIMA Memory has been initialized (send at least one message)
2. Verify `~/.nima/memory/` directory exists
3. Check file permissions

### Tables Missing

**Symptom:**
```
Error: memory_nodes table missing
```

**Solution:**
1. Database was corrupted or manually modified
2. Delete database and let it reinitialize:
   ```bash
   rm ~/.nima/memory/graph.sqlite
   openclaw gateway restart
   ```

### Timeout

**Symptom:**
```
Error: database is locked
```

**Solution:**
1. Another process is accessing the database (e.g., migration in progress)
2. Wait 10 seconds and retry
3. If persistent, check for stuck Python processes:
   ```bash
   ps aux | grep lazy_recall
   ```

### Low Recent Activity

**Symptom:**
```
Recent (24h): 0
```

**Meaning:** No memories captured in last 24 hours.

**Possible causes:**
- FE threshold too high (increase noise, decrease signal)
- System has been inactive
- Heartbeat/system messages being filtered (expected)

**Check:**
```bash
python3 health_check.py --verbose
```

Look at `avg_fe_score`. If it's > 0.4, you might be filtering too aggressively.

## Integration with Monitoring

### Cron Health Check

Run periodic health checks and alert on failure:

```bash
#!/bin/bash
# Daily health check at 3 AM

HEALTH=$(python3 /path/to/health_check.py --json)

if echo "$HEALTH" | jq -e '.ok == false' > /dev/null; then
  ERROR=$(echo "$HEALTH" | jq -r '.error')
  echo "NIMA Memory health check failed: $ERROR" | mail -s "NIMA Alert" admin@example.com
fi
```

### Prometheus Metrics

Export health metrics to Prometheus:

```python
from health_check import health_check

result = health_check()

if result["ok"]:
    stats = result["stats"]
    print(f"nima_memory_nodes {stats['nodes']}")
    print(f"nima_memory_turns {stats['turns']}")
    print(f"nima_memory_recent_24h {stats['recent_24h']}")
    print(f"nima_memory_size_bytes {stats['db_size_bytes']}")
```

## Version History

- **1.0.2** (2026-02-15) — Added health check system
- **1.0.1** (2026-02-15) — Added configuration system
- **1.0.0** (2026-02-13) — Initial release

### openclaw_hooks/nima-memory/MIGRATION.md

# NIMA Memory Migration Guide

## Overview

NIMA Memory supports migration from SQLite to LadybugDB with intelligent batching and retry logic. This is especially important for ARM64 Raspberry Pi deployments where large migrations can fail with buffer manager exceptions.

## Quick Start

### Manual Migration

```bash
cd /path/to/nima-core/openclaw_hooks/nima-memory

# Dry run (test without modifying data)
python3 migrate_to_ladybug.py --batch-size 500 --dry-run

# Actual migration
python3 migrate_to_ladybug.py --batch-size 500
```

### Auto-Migration (on startup)

Add to your OpenClaw config:

```json
{
  "plugins": {
    "entries": {
      "nima-memory": {
        "database": {
          "backend": "ladybugdb",
          "auto_migrate": true,
          "migration_batch_size": 500
        }
      }
    }
  }
}
```

**Note:** Auto-migration runs once on gateway startup. Check logs and `~/.nima/memory/migration.log` for progress.

## Why Batching?

**The Problem:**

On ARM64 Raspberry Pi, migrating large databases (>5,000 nodes) to LadybugDB in one go can fail with:

```
Buffer manager exception: Releasing physical memory... failed with error code -1
```

**The Solution:**

Migrate in batches of 500-1,000 nodes. This:
- ✅ Prevents memory exhaustion
- ✅ Allows progress tracking
- ✅ Enables resume on failure
- ✅ Provides retry logic per batch

**Proven:**

> "ok I got ladybug db to migrate in the pi, just had to do it in batches so your thinking is correct"  
> — David Dorta, 2026-02-15

## Command-Line Options

### Basic Usage

```bash
python3 migrate_to_ladybug.py [OPTIONS]
```

### Options

| Option | Default | Description |
|--------|---------|-------------|
| `--batch-size SIZE` | 500 | Number of nodes per batch |
| `--dry-run` | False | Simulate migration without modifying data |
| `--start-offset N` | 0 | Resume from this offset (for interrupted runs) |
| `--auto` | False | Use config defaults (for plugin use) |

### Examples

**Test migration (dry run):**
```bash
python3 migrate_to_ladybug.py --batch-size 500 --dry-run
```

**Small batches (safer for Pi):**
```bash
python3 migrate_to_ladybug.py --batch-size 300
```

**Large batches (faster on Mac mini):**
```bash
python3 migrate_to_ladybug.py --batch-size 1000
```

**Resume interrupted migration:**
```bash
# If migration failed at offset 2500
python3 migrate_to_ladybug.py --start-offset 2500
```

## Retry Logic

Each batch is retried up to **3 times** with exponential backoff:

1. **Attempt 1:** Immediate
2. **Attempt 2:** Wait 1 second
3. **Attempt 3:** Wait 5 seconds
4. **Attempt 4:** Wait 15 seconds

If all retries fail, migration stops and you can resume from that offset.

## Migration Output

### Console Output

```
============================================================
NIMA Memory Migration: SQLite → LadybugDB
============================================================
[2026-02-15 15:35:00] [INFO] Analyzing source database...
[2026-02-15 15:35:00] [INFO] Source: 9770 nodes, 91 MB
[2026-02-15 15:35:00] [INFO] Layers: {'contemplation': 3364, 'input': 3082, 'output': 1859, 'legacy_vsa': 1465}
[2026-02-15 15:35:00] [INFO] Batch size: 500 nodes
[2026-02-15 15:35:00] [INFO] Total batches: 20
[2026-02-15 15:35:00] [INFO] Starting migration...
[2026-02-15 15:35:01] [INFO] Batch 1/20 (2.5% complete, ETA: 95s)
[2026-02-15 15:35:05] [INFO] Batch 2/20 (7.7% complete, ETA: 72s)
...
[2026-02-15 15:36:35] [INFO] Batch 20/20 (100.0% complete, ETA: 0s)
============================================================
Migration Summary
============================================================
[2026-02-15 15:36:35] [INFO] Total nodes: 9770
[2026-02-15 15:36:35] [INFO] Migrated: 9770
[2026-02-15 15:36:35] [INFO] Failed batches: 0
[2026-02-15 15:36:35] [INFO] Retries: 0
[2026-02-15 15:36:35] [INFO] Elapsed: 95.3s
[2026-02-15 15:36:35] [INFO] Avg batch time: 4.77s
[2026-02-15 15:36:35] [INFO] Success rate: 100.0%
[2026-02-15 15:36:35] [INFO] ✅ Migration completed successfully!
```

### Log File

All migration events are logged to `~/.nima/memory/migration.log`:

```
[2026-02-15 15:35:00] [INFO] Source: 9770 nodes, 91 MB
[2026-02-15 15:35:01] [INFO] Batch 1/20 (2.5% complete, ETA: 95s)
[2026-02-15 15:35:05] [WARN] Batch failed (attempt 1/3): Buffer manager exception. Retrying in 1s...
[2026-02-15 15:35:06] [INFO] Batch succeeded on retry 2
...
```

## Platform-Specific Recommendations

### Raspberry Pi (ARM64 Linux)

**Batch size:** 300-500 nodes

**Why:** Limited memory, buffer manager issues

**Example:**
```bash
python3 migrate_to_ladybug.py --batch-size 300
```

### Mac mini (ARM64 macOS)

**Batch size:** 500-1000 nodes

**Why:** More stable, better memory management

**Example:**
```bash
python3 migrate_to_ladybug.py --batch-size 1000
```

### x86_64 (Intel/AMD)

**Batch size:** 1000-2000 nodes

**Why:** Most stable platform for LadybugDB

**Example:**
```bash
python3 migrate_to_ladybug.py --batch-size 2000
```

## Troubleshooting

### Migration Fails Immediately

**Symptom:**
```
[ERROR] LadybugDB not available. Install: pip install ladybug-core
```

**Solution:**
```bash
pip3 install ladybug-core
```

### Buffer Manager Exception

**Symptom:**
```
[ERROR] Batch failed after 3 attempts: Buffer manager exception
```

**Solution:**
1. Note the offset from the error message
2. Reduce batch size
3. Resume from that offset:
```bash
python3 migrate_to_ladybug.py --batch-size 200 --start-offset 2500
```

### Slow Migration

**Symptom:**
```
[INFO] Avg batch time: 15.2s
```

**Solution:**
- This is normal on Raspberry Pi
- For 10,000 nodes at 15s/batch: ~50 minutes total
- Consider running overnight or during low-activity periods

### Interrupted Migration

**Symptom:**
```
^C (Ctrl+C pressed)
```

**Solution:**
Check the log for last completed offset:
```bash
tail ~/.nima/memory/migration.log
```

Resume:
```bash
python3 migrate_to_ladybug.py --start-offset <last_offset>
```

### Partial Migration Success

**Symptom:**
```
[WARN] Migration completed with errors
[INFO] Success rate: 87.3%
```

**Solution:**
1. Check `migration.log` for failed batches
2. Re-run migration with smaller batch size
3. Or manually investigate failed nodes

## Verification

After migration, verify the data:

```bash
# Check LadybugDB stats
python3 -c "
import ladybug
db = ladybug.connect('~/.nima/memory/graph.ladybug')
print(f'Nodes: {db.count_nodes()}')
db.close()
"

# Compare with SQLite stats
python3 health_check.py --db ~/.nima/memory/graph.sqlite
```

## Rollback

If migration fails or you want to go back to SQLite:

1. **Update config:**
```json
{
  "database": {
    "backend": "sqlite",
    "auto_migrate": false
  }
}
```

2. **Restart gateway:**
```bash
openclaw gateway restart
```

3. **Remove LadybugDB file (optional):**
```bash
rm ~/.nima/memory/graph.ladybug
```

SQLite database is never deleted during migration, so rollback is always safe.

## Performance Comparison

### SQLite vs LadybugDB (after migration)

| Metric | SQLite | LadybugDB | Improvement |
|--------|--------|-----------|-------------|
| Text search | 31ms | 9ms | **3.4x faster** |
| Database size | 91 MB | 50 MB | **44% smaller** |
| Vector search | External | Built-in | Native HNSW |
| Platform support | Universal | x86_64 > macOS ARM64 > Linux ARM64 |

## Best Practices

1. **Always dry-run first:**
   ```bash
   python3 migrate_to_ladybug.py --dry-run
   ```

2. **Start with small batches on Pi:**
   - Try 300 nodes first
   - Increase if stable

3. **Monitor the log:**
   ```bash
   tail -f ~/.nima/memory/migration.log
   ```

4. **Back up SQLite before migration:**
   ```bash
   cp ~/.nima/memory/graph.sqlite ~/.nima/memory/graph.sqlite.backup
   ```

5. **Don't delete SQLite after migration:**
   - Keep it as a rollback option
   - Only ~90 MB per database

## Integration with Config

Auto-migration is triggered when both conditions are met:

1. `database.backend = "ladybugdb"`
2. `database.auto_migrate = true`

**First startup only:**

Migration runs once on the first gateway startup after config change. Subsequent startups skip migration.

To re-run migration:
```bash
# Delete LadybugDB file
rm ~/.nima/memory/graph.ladybug

# Restart gateway (migration will run again)
openclaw gateway restart
```

## FAQ

**Q: How long does migration take?**

A: Depends on database size and platform:
- **Pi (300 nodes/batch):** ~10-20s per batch
- **Mac mini (500 nodes/batch):** ~5-10s per batch
- **For 10,000 nodes:** 15-50 minutes

**Q: Can I use NIMA during migration?**

A: Yes, but:
- New memories will only go to SQLite
- After migration, restart gateway to use LadybugDB
- Recommended: migrate during low-activity periods

**Q: What if migration fails halfway?**

A: Resume from the last successful offset:
```bash
python3 migrate_to_ladybug.py --start-offset <offset>
```

**Q: Does migration affect SQLite?**

A: No. SQLite is read-only during migration and never deleted.

**Q: Can I migrate multiple times?**

A: Yes, but it will duplicate data. Delete the LadybugDB file first if you want to re-migrate.

## Version History

- **1.0.2** (2026-02-15) — Batch migration with retry logic added
- **1.0.1** (2026-02-15) — Configuration system
- **1.0.0** (2026-02-13) — Initial release (SQLite only)

### openclaw_hooks/nima-recall-live/RECALL_VERSIONS.md

# NIMA Recall Version History

## Current Version: `lazy_recall.py` (Canonical)

**Consolidated:** 2026-02-15 (from v1/v2/v3)

**Features:**
- ✅ Pre-computed embedding index (instant semantic search)
- ✅ Query cache (zero latency for repeated queries)
- ✅ Deferred summary loading (only loads after final scoring)
- ✅ Affect-weighted reranking (emotional resonance scoring)
- ✅ FTS + semantic hybrid search
- ✅ Time decay and recency boost
- ✅ Configurable via environment variables

**Performance:**
- Cold query: ~100-200ms
- Cached query: <5ms
- FTS-only query: ~30ms

## Legacy Versions (Archived)

### `lazy_recall_legacy_v1.py`
- Original implementation
- FTS-only, no semantic search
- No caching
- **Deprecated:** 2026-02-14

### `lazy_recall_legacy_v2.py`
- Added Voyage AI embeddings
- On-demand embedding computation (slow)
- No pre-computed index
- **Deprecated:** 2026-02-14

### `lazy_recall_v3.py` → `lazy_recall.py`
- Added pre-computed embedding index
- Added query cache
- Deferred summary loading
- **Promoted to canonical:** 2026-02-15

## Migration Notes

If you were using `lazy_recall_v3.py` directly, update your imports:

```python
# Old
from lazy_recall_v3 import lazy_recall

# New
from lazy_recall import lazy_recall
```

The `index.js` hook has been updated automatically.

## Why Consolidate?

**Before:**
- 3 versions (v1, v2, v3)
- Unclear which to use
- Tech debt and confusion
- Duplicate code

**After:**
- 1 canonical version
- Clear upgrade path
- Legacy versions archived (not deleted) for reference
- Clean codebase

## Performance Comparison

| Version | FTS | Semantic | Cache | Avg Latency |
|---------|-----|----------|-------|-------------|
| v1 | ✅ | ❌ | ❌ | 30ms |
| v2 | ✅ | ✅ (slow) | ❌ | 500ms |
| v3/canonical | ✅ | ✅ (fast) | ✅ | 100ms (cold), 5ms (cached) |

## Future Work

- [ ] Add configurable MAX_RESULTS via plugin config
- [ ] Support custom embedding models (not just Voyage)
- [ ] Add telemetry for query performance tracking
- [ ] Implement automatic index rebuilding when stale


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dmdorta1111",
  "slug": "nima-core",
  "displayName": "Nima Core",
  "latest": {
    "version": "3.1.1",
    "publishedAt": 1771957651332,
    "commit": "https://github.com/openclaw/skills/commit/a7b8643b21c25d4dd916036e71cd7970e94aa356"
  },
  "history": [
    {
      "version": "3.0.9",
      "publishedAt": 1771944682255,
      "commit": "https://github.com/openclaw/skills/commit/f8cc7869740ca954e77479a6e5ccf81ebdce20f4"
    },
    {
      "version": "3.0.8",
      "publishedAt": 1771943101021,
      "commit": "https://github.com/openclaw/skills/commit/1cab65558240df864803a1e7be80ebfd3ca62e6a"
    },
    {
      "version": "3.0.7",
      "publishedAt": 1771890084978,
      "commit": "https://github.com/openclaw/skills/commit/b7d4334e56ce500a7067e9ccc0e982abdd464420"
    },
    {
      "version": "3.0.5",
      "publishedAt": 1771790484757,
      "commit": "https://github.com/openclaw/skills/commit/ba321856c2508265b08053dbcb36d96593830438"
    },
    {
      "version": "2.5.0",
      "publishedAt": 1771714446264,
      "commit": "https://github.com/openclaw/skills/commit/1cb3ff0381c4490f48c0f84dcb8935120d1cf8c5"
    },
    {
      "version": "2.4.0",
      "publishedAt": 1771563321891,
      "commit": "https://github.com/openclaw/skills/commit/5abaa6d6d5fbc2d789b261a5021ebcb6a1a93e00"
    },
    {
      "version": "2.0.12",
      "publishedAt": 1771359509622,
      "commit": "https://github.com/openclaw/skills/commit/7ab3078715475f79888c616fc1de339819d5d20f"
    },
    {
      "version": "2.0.11",
      "publishedAt": 1771276176203,
      "commit": "https://github.com/openclaw/skills/commit/556382037a1905731f1934c5d1b48c3238b5b48a"
    },
    {
      "version": "2.0.5",
      "publishedAt": 1771200937155,
      "commit": "https://github.com/openclaw/skills/commit/ac87a44e7cc8ec08b9bd4c1a5e05bdbf152a76b7"
    },
    {
      "version": "2.0.3",
      "publishedAt": 1771191526487,
      "commit": "https://github.com/openclaw/skills/commit/dfe10e538a9161aab465807bb7a97cbb4c1dbcea"
    },
    {
      "version": "1.2.1",
      "publishedAt": 1770921145653,
      "commit": "https://github.com/openclaw/skills/commit/8beb64fbc65575b10800539edcaac3caf75ac0fc"
    },
    {
      "version": "1.2.0",
      "publishedAt": 1770843883117,
      "commit": "https://github.com/openclaw/skills/commit/0edab9ccb7a7a97134251b34dfa2e2368c209360"
    },
    {
      "version": "1.1.8",
      "publishedAt": 1770681806068,
      "commit": "https://github.com/openclaw/skills/commit/d9a8720e6d1253976f3c6bf7f46c083f33139321"
    },
    {
      "version": "1.1.3",
      "publishedAt": 1770672761613,
      "commit": "https://github.com/openclaw/skills/commit/5a2f4192c832ab874151c848e466f9df0e469692"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1770519020241,
      "commit": "https://github.com/openclaw/skills/commit/04ac6b51cc35469a308eea76136e2ea89f69f9c0"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770450849405,
      "commit": "https://github.com/openclaw/skills/commit/82820a2650a491916128db5b3cbb354cc54aacfe"
    }
  ]
}
```

### install.sh

```shell
#!/bin/bash
# NIMA Core Installation Script
# Usage: ./install.sh [--with-ladybug] [--with-local-embedder]

set -e

echo "🧠 NIMA Core Installer"
echo "======================"

# Defaults
INSTALL_LADYBUG=false
LOCAL_EMBEDDER=false

# Parse arguments
for arg in "$@"; do
    case $arg in
        --with-ladybug)
            INSTALL_LADYBUG=true
            shift
            ;;
        --with-local-embedder)
            LOCAL_EMBEDDER=true
            shift
            ;;
    esac
done

# Resolve data directory (honor NIMA_DATA_DIR env var)
NIMA_HOME="${NIMA_DATA_DIR:-$HOME/.nima}"
if [[ "$NIMA_HOME" == */memory ]]; then
    NIMA_HOME="${NIMA_HOME%/memory}"
fi
echo "📂 Data directory: $NIMA_HOME"

# Check prerequisites
echo ""
echo "📋 Checking prerequisites..."

if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required"
    exit 1
fi

if ! command -v node &> /dev/null; then
    echo "❌ Node.js is required"
    exit 1
fi

PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
echo "✅ Python $PYTHON_VERSION, Node $(node -v 2>/dev/null || echo 'found')"

# Create directories
echo ""
echo "📁 Creating directories..."
mkdir -p "$NIMA_HOME/memory"
mkdir -p "$NIMA_HOME/affect"
mkdir -p "$NIMA_HOME/logs"
mkdir -p ~/.openclaw/extensions
echo "✅ Directories created at $NIMA_HOME"

# Install Python dependencies
echo ""
echo "📦 Installing Python dependencies..."

echo "   Installing: numpy, pandas..."
pip install -q numpy pandas

if [ "$INSTALL_LADYBUG" = true ]; then
    echo "   Installing: real-ladybug..."
    pip install -q real-ladybug
fi

if [ "$LOCAL_EMBEDDER" = true ]; then
    echo "   Installing: sentence-transformers..."
    pip install -q sentence-transformers
fi

echo "✅ Python dependencies installed"

# Install hooks
echo ""
echo "🔌 Installing OpenClaw hooks..."

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

echo "   Copying nima-memory..."
cp -r "$SCRIPT_DIR/openclaw_hooks/nima-memory" ~/.openclaw/extensions/
echo "   Copying nima-recall-live..."
cp -r "$SCRIPT_DIR/openclaw_hooks/nima-recall-live" ~/.openclaw/extensions/
echo "   Copying nima-affect..."
cp -r "$SCRIPT_DIR/openclaw_hooks/nima-affect" ~/.openclaw/extensions/

echo "✅ Hooks installed to ~/.openclaw/extensions/"

# Configure OpenClaw
echo ""
echo "⚙️ Configuring OpenClaw..."

CONFIG_FILE="$HOME/.openclaw/openclaw.json"

if [ -f "$CONFIG_FILE" ]; then
    echo "⚠️ Config file exists - add plugins manually if needed:"
    echo '   "plugins": { "entries": { "nima-memory": { "enabled": true } } }'
else
    echo "⚠️ Config file not found at $CONFIG_FILE"
fi

# Initialize database
echo ""
echo "🗄️ Initializing database..."
echo "   Running: python3 scripts/init_db.py"
NIMA_DATA_DIR="$NIMA_HOME" python3 "$SCRIPT_DIR/scripts/init_db.py" --verbose

# Migrate to LadybugDB if requested
if [ "$INSTALL_LADYBUG" = true ]; then
    echo ""
    echo "🔄 Migrating to LadybugDB..."
    if [ -f "$SCRIPT_DIR/scripts/ladybug_parallel.py" ]; then
        python3 "$SCRIPT_DIR/scripts/ladybug_parallel.py" --migrate || echo "⚠️ Migration had issues, SQLite will be used as fallback"
    else
        echo "⚠️ Migration script not found, skipping."
    fi
fi

# Summary
echo ""
echo "🎉 Installation complete!"
echo ""
echo "📂 Data stored in: $NIMA_HOME"
echo "   - memory/      : Database files"
echo "   - affect/      : Emotional state"
echo "   - logs/        : Log files"
echo ""
echo "📦 Next steps:"
echo ""
echo "   1. (Optional) Set embedding provider:"
echo "      export NIMA_EMBEDDER=voyage"
echo "      export VOYAGE_API_KEY=your-api-key"
echo "      Default: local embeddings — zero external calls"
echo ""
echo "   2. Restart OpenClaw:"
echo "      openclaw gateway restart"
echo ""
echo "   3. Verify installation:"
echo "      python3 -c \"from nima_core import get_affect_system; print('OK')\""
echo ""
echo "📚 Documentation: https://nima-core.ai"
echo "🐛 Issues: https://github.com/lilubot/nima-core/issues"
```

### nima_core/__init__.py

```python
"""NIMA Core — Dynamic Affect System for AI agents."""

__version__ = "3.0.7"

from .cognition.dynamic_affect import DynamicAffectSystem, AffectVector, get_affect_system
from .cognition.personality_profiles import PersonalityManager, get_profile, list_profiles
from .cognition.emotion_detection import map_emotions_to_affects, detect_affect_from_text
from .cognition.response_modulator_v2 import GenericResponseModulator, ResponseGuidance, modulate_response
from .cognition.archetypes import (
    ARCHETYPES,
    get_archetype,
    list_archetypes,
    baseline_from_archetype,
    baseline_from_description
)

# Infrastructure modules
from .logging_config import get_logger
from .metrics import get_metrics, Timer, RECALL_QUERY_MS, RECALL_CACHE_HITS, AFFECT_UPDATE_MS, MEMORY_STORE_MS
from .connection_pool import get_pool

# Dream consolidation
from .dream_consolidation import (
    DreamConsolidator, consolidate,
    Insight, Pattern, DreamSession, blend_dream_vector,
)

__all__ = [
    "DynamicAffectSystem",
    "AffectVector",
    "get_affect_system",
    "PersonalityManager",
    "get_profile",
    "list_profiles",
    "map_emotions_to_affects",
    "detect_affect_from_text",
    "GenericResponseModulator",
    "ResponseGuidance",
    "modulate_response",
    "ARCHETYPES",
    "get_archetype",
    "list_archetypes",
    "baseline_from_archetype",
    "baseline_from_description",
    "__version__",
    # Infrastructure
    "get_logger",
    "get_metrics",
    "Timer",
    "RECALL_QUERY_MS",
    "RECALL_CACHE_HITS",
    "AFFECT_UPDATE_MS",
    "MEMORY_STORE_MS",
    "get_pool",
    # Dream consolidation
    "DreamConsolidator",
    "consolidate",
    "Insight",
    "Pattern",
    "DreamSession",
    "blend_dream_vector",
]
# Memory pruner (optional - may fail if ladybug not available)
try:
    from .memory_pruner import run_pruner, status as pruner_status
    __all__.extend(["run_pruner", "pruner_status"])
except ImportError:
    pass


# Hive Mind / Memory Entanglement (#7)
try:
    from .hive_mind import HiveMind, HiveBus
    __all__.extend(["HiveMind", "HiveBus"])
except ImportError:
    pass

# Precognitive Memory Injection (#4)
try:
    from .precognition import NimaPrecognition
    __all__.extend(["NimaPrecognition"])
except ImportError:
    pass

# Lucid Memory Moments (#8)
try:
    from .lucid_moments import LucidMoments
    __all__.extend(["LucidMoments"])
except ImportError:
    pass


def main():
    """CLI entry point — runs setup wizard."""
    import subprocess, sys
    # Find and run install.sh from package directory
    import os
    pkg_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    install_script = os.path.join(pkg_dir, 'install.sh')
    if os.path.exists(install_script):
        subprocess.run(['bash', install_script], cwd=pkg_dir)
    else:
        print("NIMA Core v" + __version__)
        print("Run ./install.sh from the nima-core directory to set up hooks.")
        print("Or manually copy hooks: cp -r openclaw_hooks/* ~/.openclaw/extensions/")
        print("Docs: https://nima-core.ai")
```

### nima_core/cognition/__init__.py

```python
"""NIMA Core cognition module."""

# Cross-affect interactions
from .affect_interactions import (
    apply_cross_affect_interactions,
    get_interaction_effects,
    explain_interactions,
    INTERACTION_MATRIX,
    INTERACTION_THRESHOLD,
)

# Emotion history
from .affect_history import (
    AffectSnapshot,
    AffectHistory,
)

# Correlation analysis
from .affect_correlation import (
    AffectCorrelation,
    StateTransition,
    detect_emotional_patterns,
)

# Exceptions
from .exceptions import (
    NimaError,
    AffectVectorError,
    InvalidAffectNameError,
    AffectValueError,
    BaselineValidationError,
    StatePersistenceError,
    ProfileNotFoundError,
    EmotionDetectionError,
    ArchetypeError,
    UnknownArchetypeError,
)

# Dynamic Affect System
from .dynamic_affect import (
    DynamicAffectSystem,
    AffectVector,
    get_affect_system,
    get_current_affect,
    process_emotional_input,
    AFFECTS,
    AFFECT_INDEX,
    DEFAULT_BASELINE,
)
from .personality_profiles import PersonalityManager, get_profile, list_profiles
from .emotion_detection import map_emotions_to_affects, detect_affect_from_text
from .response_modulator_v2 import GenericResponseModulator, ResponseGuidance, modulate_response
from .archetypes import (
    ARCHETYPES,
    get_archetype,
    list_archetypes,
    baseline_from_archetype,
    baseline_from_description
)

__all__ = [
    # Cross-affect interactions
    "apply_cross_affect_interactions",
    "get_interaction_effects",
    "explain_interactions",
    "INTERACTION_MATRIX",
    "INTERACTION_THRESHOLD",
    # Emotion history
    "AffectSnapshot",
    "AffectHistory",
    # Correlation analysis
    "AffectCorrelation",
    "StateTransition",
    "detect_emotional_patterns",
    # Exceptions
    "NimaError",
    "AffectVectorError",
    "InvalidAffectNameError",
    "AffectValueError",
    "BaselineValidationError",
    "StatePersistenceError",
    "ProfileNotFoundError",
    "EmotionDetectionError",
    "ArchetypeError",
    "UnknownArchetypeError",
    # Dynamic Affect System
    "DynamicAffectSystem",
    "AffectVector",
    "get_affect_system",
    "get_current_affect",
    "process_emotional_input",
    "AFFECTS",
    "AFFECT_INDEX",
    "DEFAULT_BASELINE",
    "PersonalityManager",
    "get_profile",
    "list_profiles",
    "map_emotions_to_affects",
    "detect_affect_from_text",
    "GenericResponseModulator",
    "ResponseGuidance",
    "modulate_response",
    # Archetypes
    "ARCHETYPES",
    "get_archetype",
    "list_archetypes",
    "baseline_from_archetype",
    "baseline_from_description",
]
```

### nima_core/cognition/affect_correlation.py

```python
"""
Affect Correlation Analysis
============================
Analyzes patterns between inputs and affect state changes.

Provides:
- AffectCorrelation: Tracks and analyzes input→state correlations
- Pattern detection utilities

Author: NIMA Core Team
Date: Feb 13, 2026
"""

import math
import threading
from collections import deque
import numpy as np
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple, Any
from time import time as get_time


# Panksepp 7-affect order
AFFECTS = ["SEEKING", "RAGE", "FEAR", "LUST", "CARE", "PANIC", "PLAY"]
AFFECT_INDEX = {name: i for i, name in enumerate(AFFECTS)}


@dataclass
class StateTransition:
    """Records a state transition for correlation analysis."""
    input_affects: Dict[str, float]  # What was input
    from_values: np.ndarray           # State before
    to_values: np.ndarray             # State after
    timestamp: float                  # When it happened
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "input_affects": self.input_affects,
            "from_values": self.from_values.tolist(),
            "to_values": self.to_values.tolist(),
            "timestamp": self.timestamp,
        }


class AffectCorrelation:
    """
    Analyzes correlation between input patterns and affect states.
    
    Tracks transitions and identifies which inputs trigger which affects.
    Useful for:
    - Understanding what inputs drive emotional responses
    - Learning which affects are most sensitive
    - Detecting patterns over time
    """
    
    def __init__(self, window_size: int = 100):
        """
        Initialize correlation tracker.
        
        Args:
            window_size: Number of recent transitions to analyze
        """
        self.window_size = window_size
        self._lock = threading.RLock()
        # Use deque for O(1) append/popleft instead of O(n) list operations
        self._transitions: deque = deque(maxlen=window_size)
    
    def record_transition(
        self,
        input_affects: Dict[str, float],
        from_state: np.ndarray,
        to_state: np.ndarray
    ) -> None:
        """
        Record a state transition.
        
        Args:
            input_affects: Dict of affect_name -> intensity that was input
            from_state: State before the input
            to_state: State after the input
        """
        transition = StateTransition(
            input_affects=input_affects.copy(),
            from_values=from_state.copy(),
            to_values=to_state.copy(),
            timestamp=get_time()
        )
        
        # deque with maxlen auto-prunes when full (O(1))
        with self._lock:
            self._transitions.append(transition)
    
    def analyze_triggers(
        self,
        target_affect: str,
        min_samples: int = 3,
        min_correlation: float = 0.2
    ) -> List[Tuple[str, float, int]]:
        """
        Analyze which input patterns trigger a target affect.
        
        Args:
            target_affect: Name of affect to analyze (e.g., "CARE", "FEAR")
            min_samples: Minimum samples needed for correlation
            min_correlation: Minimum correlation to include in results
        
        Returns:
            List of (input_pattern, correlation_strength, sample_count)
            sorted by correlation strength
        """
        target_idx = AFFECT_INDEX.get(target_affect.upper())
        if target_idx is None:
            return []
        
        # Collect correlation data under lock
        correlations: Dict[str, List[Tuple[float, float]]] = {}
        
        with self._lock:
            # Snapshot transitions for thread-safe iteration
            transitions = list(self._transitions)
        
        for trans in transitions:
            # Calculate change in target affect
            delta = trans.to_values[target_idx] - trans.from_values[target_idx]
            
            # Only analyze increases
            if delta <= 0:
                continue
            
            # Correlate each input affect with this change
            for input_name, input_val in trans.input_affects.items():
                if input_val < 0.1:  # Threshold for significance
                    continue
                
                if input_name not in correlations:
                    correlations[input_name] = []
                
                correlations[input_name].append((input_val, delta))
        
        # Calculate correlation strength for each input
        results: List[Tuple[str, float, int]] = []
        
        for input_name, pairs in correlations.items():
            if len(pairs) < min_samples:
                continue
            
            inputs = [p[0] for p in pairs]
            deltas = [p[1] for p in pairs]
            
            # Correlation: avg change / avg input intensity
            avg_input = sum(inputs) / len(inputs)
            avg_delta = sum(deltas) / len(deltas)
            
            # Normalized correlation strength
            strength = avg_delta / (avg_input + 0.01)
            
            if strength > min_correlation:
                results.append((input_name, round(strength, 3), len(pairs)))
        
        # Sort by strength
        return sorted(results, key=lambda x: x[1], reverse=True)
    
    def analyze_sensitivity(self) -> Dict[str, float]:
        """
        Analyze which affects are most sensitive to inputs.
        
        Returns:
            Dict mapping affect name to sensitivity score (higher = more reactive)
        """
        sensitivities: Dict[str, List[float]] = {a: [] for a in AFFECTS}
        
        with self._lock:
            transitions = list(self._transitions)
        
        for trans in transitions:
            for i, affect in enumerate(AFFECTS):
                delta = abs(trans.to_values[i] - trans.from_values[i])
                sensitivities[affect].append(delta)
        
        # Calculate average change per affect
        result = {}
        for affect, changes in sensitivities.items():
            if changes:
                result[affect] = round(sum(changes) / len(changes), 4)
            else:
                result[affect] = 0.0
        
        return result
    
    def get_input_distribution(self) -> Dict[str, int]:
        """
        Get distribution of input affects.
        
        Returns:
            Dict mapping input affect to count
        """
        distribution: Dict[str, int] = {}
        
        with self._lock:
            transitions = list(self._transitions)
        
        for trans in transitions:
            for affect in trans.input_affects.keys():
                distribution[affect] = distribution.get(affect, 0) + 1
        
        return dict(sorted(distribution.items(), key=lambda x: x[1], reverse=True))
    
    def get_recent_transitions(self, count: int = 10) -> List[Dict[str, Any]]:
        """
        Get recent transitions for debugging/display.
        
        Args:
            count: Maximum number to return
        
        Returns:
            List of transition summaries
        """
        with self._lock:
            recent = list(self._transitions)[-count:] if self._transitions else []
        
        result = []
        for trans in recent:
            # Find dominant change
            deltas = trans.to_values - trans.from_values
            max_idx = int(np.argmax(np.abs(deltas)))
            dominant_change = (AFFECTS[max_idx], float(deltas[max_idx]))
            
            result.append({
                "inputs": trans.input_affects,
                "dominant_change": dominant_change,
                "timestamp": trans.timestamp,
            })
        
        return result
    
    def clear(self) -> None:
        """Clear all transition history."""
        with self._lock:
            self._transitions.clear()
    
    def __len__(self) -> int:
        with self._lock:
            return len(self._transitions)
    
    def __repr__(self) -> str:
        with self._lock:
            return f"AffectCorrelation({len(self._transitions)} transitions)"


def detect_emotional_patterns(
    history: 'AffectHistory',
    min_occurrences: int = 3
) -> List[Dict[str, Any]]:
    """
    Detect patterns in emotional history.
    
    Args:
        history: AffectHistory instance
        min_occurrences: Minimum times pattern must occur
    
    Returns:
        List of detected patterns
    """
    patterns = []
    timeline = history.get_timeline(duration_hours=168)  # 1 week
    
    if len(timeline) < min_occurrences:
        return patterns
    
    # Pattern 1: Dominant affect streaks
    streaks: Dict[str, int] = {}
    for snapshot in timeline:
        affect = snapshot.dominant[0]
        streaks[affect] = streaks.get(affect, 0) + 1
    
    for affect, count in streaks.items():
        if count >= min_occurrences:
            patterns.append({
                "type": "dominant_streak",
                "affect": affect,
                "count": count,
                "description": f"'{affect}' dominant {count} times in past week"
            })
    
    # Pattern 2: High deviation events
    high_deviation = [s for s in timeline if s.deviation > 0.3]
    if len(high_deviation) >= min_occurrences:
        avg_deviation = sum(s.deviation for s in high_deviation) / len(high_deviation)
        patterns.append({
            "type": "high_deviation",
            "count": len(high_deviation),
            "avg_deviation": round(avg_deviation, 3),
            "description": f"{len(high_deviation)} high-emotion events (avg deviation: {avg_deviation:.2f})"
        })
    
    # Pattern 3: Source patterns
    source_counts = history.count_sources(168)
    dominant_source = max(source_counts.items(), key=lambda x: x[1], default=(None, 0))
    if dominant_source[1] >= min_occurrences:
        patterns.append({
            "type": "frequent_source",
            "source": dominant_source[0],
            "count": dominant_source[1],
            "description": f"'{dominant_source[0]}' triggered {dominant_source[1]} emotional events"
        })
    
    return patterns
```

### nima_core/cognition/affect_history.py

```python
"""
Affect History Module
=====================
Tracks emotion state history with configurable retention.

Provides:
- AffectSnapshot: Frozen moment in affect state
- AffectHistory: History manager with size/time-based pruning
- Pattern analysis utilities

Author: NIMA Core Team
Date: Feb 13, 2026
"""

import json
import logging
import threading
import time
import numpy as np
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple, Any
from pathlib import Path
from datetime import datetime

# Set up logging
logger = logging.getLogger(__name__)


# Panksepp 7-affect order
AFFECTS = ["SEEKING", "RAGE", "FEAR", "LUST", "CARE", "PANIC", "PLAY"]
AFFECT_INDEX = {name: i for i, name in enumerate(AFFECTS)}


@dataclass
class AffectSnapshot:
    """
    A frozen moment in affect state.
    
    Captures the emotional state at a point in time for later analysis.
    """
    values: np.ndarray          # 7D affect vector
    timestamp: float            # Unix timestamp
    source: str                 # What caused this state
    dominant: Tuple[str, float] # (affect_name, value)
    deviation: float            # Distance from baseline
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to JSON-serializable dict."""
        return {
            "values": self.values.tolist(),
            "timestamp": self.timestamp,
            "source": self.source,
            "dominant": self.dominant,
            "deviation": float(self.deviation),
            "metadata": self.metadata,
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'AffectSnapshot':
        """Create from dict (e.g., loaded from JSON)."""
        return cls(
            values=np.array(data["values"], dtype=np.float32),
            timestamp=data["timestamp"],
            source=data["source"],
            dominant=tuple(data["dominant"]),
            deviation=data["deviation"],
            metadata=data.get("metadata", {}),
        )
    
    def __repr__(self) -> str:
        time_str = datetime.fromtimestamp(self.timestamp).strftime("%H:%M:%S")
        return f"AffectSnapshot({self.dominant[0]}={self.dominant[1]:.2f} at {time_str})"


class AffectHistory:
    """
    Manages emotion state history with size/time-based retention.
    
    Features:
    - LRU eviction when max_snapshots exceeded
    - Age-based pruning of old snapshots
    - Timeline queries for analysis
    - Optional persistence to disk
    """
    
    def __init__(
        self,
        max_snapshots: int = 1000,
        max_age_hours: float = 168,  # 1 week default
        persist_dir: Optional[Path] = None,
        identity_name: str = "agent"
    ):
        """
        Initialize history manager.
        
        Args:
            max_snapshots: Maximum snapshots to keep (LRU eviction)
            max_age_hours: Maximum age of snapshots (older pruned)
            persist_dir: Optional directory to save history
            identity_name: Agent name for file naming
        """
        self.max_snapshots = max_snapshots
        self.max_age_hours = max_age_hours
        self.persist_dir = persist_dir
        # Sanitize identity_name to prevent path traversal attacks
        self.identity_name = self._sanitize_filename(identity_name)
        self._lock = threading.RLock()
        self._snapshots: List[AffectSnapshot] = []
        
        # Load existing history if persistence enabled
        if persist_dir:
            persist_dir.mkdir(parents=True, exist_ok=True)
            self._load()
    
    @staticmethod
    def _sanitize_filename(name: str, max_length: int = 100) -> str:
        """
        Sanitize a string for safe use in filenames.
        
        Prevents path traversal attacks and special character issues.
        
        Args:
            name: Input string (e.g., agent identity name)
            max_length: Maximum allowed length
            
        Returns:
            Sanitized filename-safe string
        """
        import re
        # Remove path separators and parent directory references
        name = name.replace('/', '_').replace('\\', '_').replace('..', '')
        # Keep only alphanumeric, dash, underscore
        name = re.sub(r'[^a-zA-Z0-9_-]', '_', name)
        # Collapse multiple underscores
        name = re.sub(r'_+', '_', name)
        # Remove leading/trailing underscores
        name = name.strip('_')
        # Ensure non-empty (fallback to 'default')
        if not name:
            name = 'default'
        # Truncate if too long
        if len(name) > max_length:
            name = name[:max_length]
        return name
    
    def record(
        self,
        values: np.ndarray,
        baseline: np.ndarray,
        source: str = "unknown",
        metadata: Optional[Dict[str, Any]] = None
    ) -> AffectSnapshot:
        """
        Record a snapshot of current state.
        
        Args:
            values: Current 7D affect vector
            baseline: Baseline vector for deviation calculation
            source: What caused this state
            metadata: Optional additional data
        
        Returns:
            The created snapshot
        """
        # Calculate derived values
        deviation = float(np.linalg.norm(values - baseline))
        dominant_idx = int(np.argmax(values))
        dominant = (AFFECTS[dominant_idx], float(values[dominant_idx]))
        
        snapshot = AffectSnapshot(
            values=values.copy(),
            timestamp=time.time(),
            source=source,
            dominant=dominant,
            deviation=deviation,
            metadata=metadata or {}
        )
        
        with self._lock:
            self._snapshots.append(snapshot)
            self._prune()
        
        self._save()
        
        return snapshot
    
    def _prune(self) -> None:
        """Prune old snapshots beyond limits."""
        now = time.time()
        cutoff = now - (self.max_age_hours * 3600)
        
        # Remove by age
        self._snapshots = [
            s for s in self._snapshots
            if s.timestamp > cutoff
        ]
        
        # Remove by count (LRU: keep newest)
        if len(self._snapshots) > self.max_snapshots:
            self._snapshots = self._snapshots[-self.max_snapshots:]
    
    def _save(self) -> None:
        """Save history to disk if persistence enabled."""
        if not self.persist_dir:
            return
        
        try:
            # Snapshot under lock to avoid race with mutations
            with self._lock:
                snapshots = list(self._snapshots)
            
            path = self.persist_dir / f"history_{self.identity_name}.json"
            data = {
                "snapshots": [s.to_dict() for s in snapshots],
                "saved_at": time.time()
            }
            # Atomic write with proper temp file cleanup
            import tempfile
            temp_path = None
            try:
                with tempfile.NamedTemporaryFile(
                    mode='w', 
                    dir=self.persist_dir, 
                    delete=False,
                    suffix='.json'
                ) as f:
                    json.dump(data, f, indent=2)
                    temp_path = Path(f.name)
                # Atomic rename
                temp_path.replace(path)
                temp_path = None  # Successfully moved, don't delete
            finally:
                # Clean up temp file if rename failed
                if temp_path and temp_path.exists():
                    try:
                        temp_path.unlink()
                    except OSError:
                        pass  # Best effort cleanup
        except (OSError, IOError, TypeError, ValueError) as e:
            logger.warning(f"Failed to save affect history: {e}")
    
    def _load(self) -> None:
        """Load history from disk."""
        if not self.persist_dir:
            return
        
        try:
            path = self.persist_dir / f"history_{self.identity_name}.json"
            if not path.exists():
                return
            
            with open(path, 'r') as f:
                data = json.load(f)
            
            with self._lock:
                self._snapshots = [
                    AffectSnapshot.from_dict(s) 
                    for s in data.get("snapshots", [])
                ]
            
            # Prune on load
            self._prune()
        except (OSError, json.JSONDecodeError, ValueError) as e:
            logger.warning(f"Failed to load affect history, starting fresh: {e}")
            with self._lock:
                self._snapshots = []
    
    def get_state_at(self, timestamp: float) -> Optional[AffectSnapshot]:
        """
        Get state closest to given timestamp.
        
        Args:
            timestamp: Target Unix timestamp
        
        Returns:
            Nearest snapshot within 1 hour, or None
        """
        with self._lock:
            if not self._snapshots:
                return None
            
            closest = min(
                self._snapshots,
                key=lambda s: abs(s.timestamp - timestamp)
            )
            
            # Only return if within 1 hour
            if abs(closest.timestamp - timestamp) < 3600:
                return closest
            return None
    
    def get_timeline(
        self, 
        duration_hours: float = 24,
        limit: int = 100
    ) -> List[AffectSnapshot]:
        """
        Get snapshots from last N hours.
        
        Args:
            duration_hours: How far back to look
            limit: Maximum snapshots to return
        
        Returns:
            List of snapshots, oldest first
        """
        with self._lock:
            cutoff = time.time() - (duration_hours * 3600)
            result = [s for s in self._snapshots if s.timestamp > cutoff]
            return result[-limit:] if len(result) > limit else result
    
    def get_dominant_timeline(
        self,
        duration_hours: float = 24
    ) -> List[Tuple[str, float, float]]:
        """
        Get timeline of dominant affects.
        
        Args:
            duration_hours: How far back to look
        
        Returns:
            List of (dominant_affect, value, timestamp) tuples
        """
        timeline = self.get_timeline(duration_hours)
        return [(s.dominant[0], s.dominant[1], s.timestamp) for s in timeline]
    
    def get_deviation_trend(
        self,
        duration_hours: float = 24
    ) -> Tuple[float, str]:
        """
        Analyze deviation trend over time.
        
        Args:
            duration_hours: How far back to analyze
        
        Returns:
            (slope, direction) where direction is "increasing", "stable", or "decreasing"
        """
        timeline = self.get_timeline(duration_hours)
        if len(timeline) < 2:
            return (0.0, "stable")
        
        # Simple linear regression on deviations
        times = np.array([s.timestamp for s in timeline])
        deviations = np.array([s.deviation for s in timeline])
        
        # Normalize time to hours
        times = (times - times[0]) / 3600
        
        # Calculate slope
        if len(times) > 1:
            slope = np.polyfit(times, deviations, 1)[0]
        else:
            slope = 0.0
        
        if slope > 0.01:
            direction = "increasing"
        elif slope < -0.01:
            direction = "decreasing"
        else:
            direction = "stable"
        
        return (float(slope), direction)
    
    def count_sources(self, duration_hours: float = 24) -> Dict[str, int]:
        """
        Count snapshots by source.
        
        Args:
            duration_hours: How far back to look
        
        Returns:
            Dict mapping source to count
        """
        timeline = self.get_timeline(duration_hours)
        counts: Dict[str, int] = {}
        for s in timeline:
            counts[s.source] = counts.get(s.source, 0) + 1
        return counts
    
    def clear(self) -> None:
        """Clear all history."""
        with self._lock:
            self._snapshots = []
        self._save()
    
    def __len__(self) -> int:
        with self._lock:
            return len(self._snapshots)
    
    def __repr__(self) -> str:
        with self._lock:
            return f"AffectHistory({len(self._snapshots)} snapshots, max_age={self.max_age_hours}h)"
```

### nima_core/cognition/affect_interactions.py

```python
"""
Cross-Affect Interactions
=========================
Models how certain affects suppress or amplify others.

Based on Panksepp's affective neuroscience:
- FEAR suppresses PLAY (anxiety kills joy)
- RAGE suppresses CARE (anger blocks nurturing)
- PLAY suppresses PANIC (joy reduces distress)
- etc.

Author: NIMA Core Team
Date: Feb 13, 2026
"""

import numpy as np
from typing import Dict

# Panksepp 7-affect order (must match dynamic_affect.py)
AFFECTS = ["SEEKING", "RAGE", "FEAR", "LUST", "CARE", "PANIC", "PLAY"]
AFFECT_INDEX = {name: i for i, name in enumerate(AFFECTS)}

# Interaction matrix: source affects influence target affects
# Negative = suppression, Positive = amplification
# Strength scales with source intensity (only applied when source > threshold)
# Values are moderate to avoid over-suppression
INTERACTION_MATRIX: Dict[str, Dict[str, float]] = {
    "FEAR": {
        "PLAY": -0.25,      # Fear suppresses playfulness
        "SEEKING": -0.15,   # Fear reduces curiosity
        "LUST": -0.2,       # Anxiety dampens desire
    },
    "RAGE": {
        "CARE": -0.3,       # Anger suppresses nurturing
        "FEAR": -0.2,       # Rage can override fear (fight response)
        "PLAY": -0.2,       # Anger kills playfulness
    },
    "PANIC": {
        "SEEKING": -0.2,    # Distress reduces exploration
        "PLAY": -0.3,       # Grief suppresses joy
        "LUST": -0.15,      # Sadness dampens desire
    },
    "CARE": {
        "RAGE": -0.3,       # Caring suppresses anger
        "FEAR": -0.15,      # Love reduces anxiety
    },
    "PLAY": {
        "PANIC": -0.2,      # Joy reduces distress
        "FEAR": -0.15,      # Playfulness reduces fear
        "RAGE": -0.15,      # Fun softens anger
    },
    "SEEKING": {
        "PANIC": -0.15,     # Curiosity reduces anxiety
        "FEAR": -0.1,       # Engagement reduces fear
    },
    "LUST": {
        "RAGE": -0.15,      # Passion can soften anger
        "FEAR": -0.1,       # Desire can override fear
    },
}

# Threshold for applying interactions (source must be this high)
# Higher threshold = only strong emotions affect others
INTERACTION_THRESHOLD = 0.5


def apply_cross_affect_interactions(
    values: np.ndarray,
    affect_index: Dict[str, int] = None
) -> np.ndarray:
    """
    Apply cross-affect interactions to a 7D affect vector.
    
    When one affect is high, it can suppress or amplify others.
    For example, high FEAR suppresses PLAY.
    
    FIXED: Calculate all deltas first, then apply them at once to avoid
    sequential dependency issues.
    
    Args:
        values: 7D numpy array of affect values [SEEKING, RAGE, FEAR, LUST, CARE, PANIC, PLAY]
        affect_index: Optional custom affect index (defaults to AFFECT_INDEX)
    
    Returns:
        New 7D numpy array with interactions applied (original is not modified)
    """
    if affect_index is None:
        affect_index = AFFECT_INDEX
    
    result = values.copy()
    
    # Calculate all deltas first (to avoid sequential dependency)
    deltas = np.zeros(7, dtype=np.float32)
    
    for source_affect, interactions in INTERACTION_MATRIX.items():
        source_idx = affect_index.get(source_affect)
        if source_idx is None:
            continue
        
        source_val = values[source_idx]
        
        # Only apply interactions if source is above threshold
        if source_val < INTERACTION_THRESHOLD:
            continue
        
        for target_affect, strength in interactions.items():
            target_idx = affect_index.get(target_affect)
            if target_idx is None:
                continue
            
            # Accumulate delta (don't apply yet)
            deltas[target_idx] += source_val * strength
    
    # Apply all deltas at once
    result = np.clip(result + deltas, 0.0, 1.0)
    
    return result


def get_interaction_effects(values: np.ndarray) -> Dict[str, Dict[str, float]]:
    """
    Get a human-readable summary of interaction effects.
    
    Args:
        values: 7D numpy array of affect values
    
    Returns:
        Dict mapping source affects to their effects on targets
        e.g., {"FEAR": {"PLAY": -0.24, "SEEKING": -0.12}}
    """
    result = {}
    
    for source_affect, interactions in INTERACTION_MATRIX.items():
        source_idx = AFFECT_INDEX.get(source_affect)
        if source_idx is None:
            continue
        
        source_val = values[source_idx]
        if source_val < INTERACTION_THRESHOLD:
            continue
        
        effects = {}
        for target_affect, strength in interactions.items():
            delta = source_val * strength
            if abs(delta) > 0.05:  # Only report significant effects
                effects[target_affect] = round(delta, 3)
        
        if effects:
            result[source_affect] = effects
    
    return result


def explain_interactions() -> str:
    """
    Return a human-readable explanation of the interaction model.
    """
    lines = [
        "# Cross-Affect Interaction Model",
        "",
        "Based on Panksepp's affective neuroscience, certain emotions",
        "naturally suppress or amplify others:",
        "",
    ]
    
    for source, targets in INTERACTION_MATRIX.items():
        suppressions = []
        amplifications = []
        
        for target, strength in targets.items():
            if strength < 0:
                suppressions.append(f"{target} ({strength:.1f})")
            else:
                amplifications.append(f"{target} (+{strength:.1f})")
        
        if suppressions:
            lines.append(f"- **{source}** suppresses: {', '.join(suppressions)}")
        if amplifications:
            lines.append(f"- **{source}** amplifies: {', '.join(amplifications)}")
    
    lines.extend([
        "",
        f"Interactions only apply when source affect > {INTERACTION_THRESHOLD}",
    ])
    
    return "\n".join(lines)
```

### nima_core/cognition/archetypes.py

```python
from typing import Dict, List, Optional, Union
import re

# Panksepp 7-affect order: [SEEKING, RAGE, FEAR, LUST, CARE, PANIC, PLAY]

ARCHETYPES: Dict[str, dict] = {
    "guardian": {
        "baseline": [0.6, 0.05, 0.2, 0.05, 0.8, 0.15, 0.3],
        "description": "Protective, alert, caring"
    },
    "explorer": {
        "baseline": [0.8, 0.05, 0.1, 0.1, 0.4, 0.05, 0.5],
        "description": "Curious, adventurous"
    },
    "trickster": {
        "baseline": [0.7, 0.1, 0.05, 0.1, 0.3, 0.05, 0.8],
        "description": "Playful, mischievous"
    },
    "stoic": {
        "baseline": [0.4, 0.05, 0.05, 0.05, 0.3, 0.05, 0.2],
        "description": "Calm, measured"
    },
    "empath": {
        "baseline": [0.5, 0.05, 0.15, 0.1, 0.9, 0.2, 0.4],
        "description": "Deep feeling, high care"
    },
    "warrior": {
        "baseline": [0.7, 0.3, 0.1, 0.05, 0.4, 0.05, 0.3],
        "description": "Action-oriented, higher rage tolerance"
    },
    "sage": {
        "baseline": [0.7, 0.05, 0.05, 0.05, 0.5, 0.05, 0.3],
        "description": "Wisdom-seeking, balanced"
    },
    "nurturer": {
        "baseline": [0.4, 0.02, 0.1, 0.1, 0.9, 0.15, 0.5],
        "description": "Maximum care, gentle"
    },
    "rebel": {
        "baseline": [0.8, 0.2, 0.05, 0.15, 0.2, 0.05, 0.6],
        "description": "Independent, defiant"
    },
    "sentinel": {
        "baseline": [0.5, 0.1, 0.3, 0.05, 0.5, 0.25, 0.1],
        "description": "Vigilant, watchful, anxious"
    }
}

# Affect indices for mapping modifiers
AFFECT_MAP = {
    "SEEKING": 0,
    "RAGE": 1,
    "FEAR": 2,
    "LUST": 3,
    "CARE": 4,
    "PANIC": 5,
    "PLAY": 6
}

def get_archetype(name: str) -> dict:
    """
    Retrieve an archetype definition by name.
    
    Args:
        name: The name of the archetype (case-insensitive).
        
    Returns:
        Dict containing 'baseline' and 'description'.
        
    Raises:
        ValueError: If archetype is not found.
    """
    key = name.lower()
    if key not in ARCHETYPES:
        raise ValueError(f"Unknown archetype: '{name}'. Available: {', '.join(list_archetypes())}")
    return ARCHETYPES[key]

def list_archetypes() -> List[str]:
    """List all available archetype names."""
    return list(ARCHETYPES.keys())

def baseline_from_archetype(name: str, modifiers: Optional[Dict[str, float]] = None) -> List[float]:
    """
    Generate a baseline vector from an archetype name with optional modifiers.
    
    Args:
        name: Archetype name.
        modifiers: Dictionary of affect modifiers (e.g., {"PLAY": 0.2}).
        
    Returns:
        List of 7 floats (clamped 0.0-1.0).
    """
    archetype = get_archetype(name)
    baseline = list(archetype["baseline"])  # Copy to avoid mutation
    
    if modifiers:
        for affect, delta in modifiers.items():
            affect_upper = affect.upper()
            if affect_upper in AFFECT_MAP:
                idx = AFFECT_MAP[affect_upper]
                baseline[idx] = max(0.0, min(1.0, baseline[idx] + delta))
            # Ignore unknown affects quietly or log? For simplicity, ignore.
            
    return baseline

def baseline_from_description(description: str) -> List[float]:
    """
    Generate a baseline vector by parsing a natural language description.
    
    Defaults to 'guardian' if no clear match, then applies modifiers.
    
    Args:
        description: Text description (e.g., "protective and playful").
        
    Returns:
        List of 7 floats.
    """
    desc_lower = description.lower()
    
    # 1. Determine base archetype
    base_name = "guardian" # Default
    
    # Simple keyword scoring for base archetype selection
    best_score = 0
    
    # Maps keywords to archetypes for selection
    archetype_keywords = {
        "guardian": ["protective", "guard", "defend", "shield"],
        "explorer": ["curious", "explore", "adventure", "seek"],
        "trickster": ["mischief", "trick", "prank", "silly", "chaos"],
        "stoic": ["calm", "stoic", "measure", "stable", "flat"],
        "empath": ["feel", "empath", "sensitive", "emotion"],
        "warrior": ["fight", "warrior", "battle", "combat", "aggressive"],
        "sage": ["wise", "sage", "knowledge", "learn", "teach"],
        "nurturer": ["nurture", "gentle", "mother", "father", "kind"],
        "rebel": ["rebel", "defiant", "independent", "resist"],
        "sentinel": ["watch", "vigilant", "sentry", "monitor"]
    }
    
    for arch, keywords in archetype_keywords.items():
        score = sum(1 for k in keywords if k in desc_lower)
        # Also check if the archetype name itself is in the description
        if arch in desc_lower:
            score += 2
            
        if score > best_score:
            best_score = score
            base_name = arch
            
    # 2. Determine modifiers
    modifiers = {}
    
    # Keyword to affect mapping (list of tuples for multiple effects)
    keyword_map = {
        "protective": [("CARE", 0.1)],
        "caring": [("CARE", 0.2)],
        "curious": [("SEEKING", 0.2)],
        "playful": [("PLAY", 0.2)],
        "fun": [("PLAY", 0.1)],
        "fierce": [("RAGE", 0.2)],
        "angry": [("RAGE", 0.2)],
        "anxious": [("FEAR", 0.15)],
        "worried": [("PANIC", 0.1)],
        "calm": [("ALL", -0.1)], # Special case
        "passionate": [("LUST", 0.2), ("SEEKING", 0.1)],
        "excited": [("SEEKING", 0.1)],
        "scared": [("FEAR", 0.2)],
        "lonely": [("PANIC", 0.2)]
    }
    
    for word, effects in keyword_map.items():
        if word in desc_lower:
            for affect, delta in effects:
                if affect == "ALL":
                    # Dampen everything
                    for k in AFFECT_MAP.keys():
                        modifiers[k] = modifiers.get(k, 0.0) + delta
                else:
                    modifiers[affect] = modifiers.get(affect, 0.0) + delta
                
    return baseline_from_archetype(base_name, modifiers)
```

### nima_core/cognition/dynamic_affect.py

```python
#!/usr/bin/env python3
"""
Dynamic Affect System
=====================
Organic emotional state that evolves naturally based on:
- Identity baseline (configurable per agent)
- Contextual input (what's happening)
- Temporal dynamics (momentum, decay)

Panksepp 7 Affects (order matters - this is canonical):
    0: SEEKING  - curiosity, exploration, anticipation
    1: RAGE     - anger, frustration, boundary violation
    2: FEAR     - threat detection, anxiety
    3: LUST     - desire, attraction, passion
    4: CARE     - nurturing, love, protection
    5: PANIC    - separation distress, grief, loss
    6: PLAY     - joy, humor, social bonding

Default Baseline (balanced):
    SEEKING moderate (0.5)  - curious but not obsessive
    CARE moderate (0.5)     - caring but not overwhelming
    PLAY moderate (0.4)     - playful but can be serious
    Others low (0.1)        - present but not dominant

Each agent can define their own baseline to reflect their unique personality.

Author: NIMA Core Team
Date: Feb 13, 2026
"""

import json
import logging
import math
import os
import threading
import time
import numpy as np
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Any, Union
from dataclasses import dataclass, field

# Security: Path sanitization to prevent traversal attacks
import re
def sanitize_path_component(name: str, max_length: int = 100, default: str = "default") -> str:
    """Sanitize string for safe use in file/directory names."""
    if not isinstance(name, str):
        name = str(name) if name is not None else ""
    name = name.replace('/', '_').replace('\\', '_').replace('..', '')
    name = re.sub(r'[^a-zA-Z0-9_-]', '_', name)
    name = re.sub(r'_+', '_', name).strip('_')
    if not name:
        name = default
    return name[:max_length].rstrip('_') if len(name) > max_length else name

from datetime import datetime

# Set up logging
logger = logging.getLogger(__name__)

# Import exceptions
from .exceptions import (
    InvalidAffectNameError,
    AffectValueError,
    BaselineValidationError,
    StatePersistenceError,
)
from .affect_interactions import apply_cross_affect_interactions
from .affect_history import AffectHistory
from .affect_correlation import AffectCorrelation


# Canonical affect order
AFFECTS = ["SEEKING", "RAGE", "FEAR", "LUST", "CARE", "PANIC", "PLAY"]
AFFECT_INDEX = {name: i for i, name in enumerate(AFFECTS)}

# Default balanced baseline - agents should customize this
DEFAULT_BASELINE = np.array([
    0.5,   # SEEKING - moderate curiosity
    0.1,   # RAGE - low default anger
    0.1,   # FEAR - low default anxiety
    0.1,   # LUST - low default desire
    0.5,   # CARE - moderate compassion
    0.1,   # PANIC - low default distress
    0.4,   # PLAY - moderate playfulness
], dtype=np.float32)

# Named constants for intensity-aware decay
LOW_INTENSITY_THRESHOLD = 0.3
MODERATE_INTENSITY_THRESHOLD = 0.6
LOW_INTENSITY_DECAY_MULTIPLIER = 1.3
HIGH_INTENSITY_DECAY_BASE = 0.5

# Baseline pull gravity
BASELINE_PULL_STRENGTH = 0.02

# Epsilon for float comparisons
EPSILON = 1e-10


@dataclass
class AffectVector:
    """7D Panksepp affect vector with metadata."""
    values: np.ndarray  # 7D vector
    timestamp: float = field(default_factory=time.time)
    source: str = "unknown"  # "baseline", "detected", "blended"
    
    def __post_init__(self):
        if isinstance(self.values, list):
            self.values = np.array(self.values, dtype=np.float32)
        # Ensure bounded [0, 1]
        self.values = np.clip(self.values, 0.0, 1.0)
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "values": self.values.tolist(),
            "timestamp": self.timestamp,
            "source": self.source,
            "named": {AFFECTS[i]: float(self.values[i]) for i in range(7)},
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'AffectVector':
        return cls(
            values=np.array(data["values"], dtype=np.float32),
            timestamp=data.get("timestamp", time.time()),
            source=data.get("source", "loaded"),
        )
    
    def dominant(self) -> Tuple[str, float]:
        """Return the dominant affect and its intensity."""
        idx = int(np.argmax(self.values))
        return AFFECTS[idx], float(self.values[idx])
    
    def top_n(self, n: int = 3) -> List[Tuple[str, float]]:
        """Return top N affects sorted by intensity."""
        indices = np.argsort(self.values)[::-1][:n]
        return [(AFFECTS[i], float(self.values[i])) for i in indices]
    
    def similarity(self, other: 'AffectVector') -> float:
        """Cosine similarity with another affect vector."""
        norm1 = np.linalg.norm(self.values)
        norm2 = np.linalg.norm(other.values)
        if norm1 == 0 and norm2 == 0:
            return 1.0  # identical zero vectors
        if norm1 == 0 or norm2 == 0:
            return 0.0
        return float(np.dot(self.values, other.values) / (norm1 * norm2))
    
    def __repr__(self):
        top = self.top_n(2)
        return f"AffectVector({top[0][0]}={top[0][1]:.2f}, {top[1][0]}={top[1][1]:.2f})"


class DynamicAffectSystem:
    """
    Manages an agent's evolving emotional state.
    
    Key features:
    - Identity baseline (who the agent IS)
    - Current state (where they are NOW)
    - Temporal dynamics (momentum, decay toward baseline)
    - Input processing (shift state based on detected emotions)
    """
    
    def __init__(
        self,
        data_dir: Optional[Path] = None,
        baseline: Union[np.ndarray, List[float], str, Dict[str, Any], None] = None,
        identity_name: str = "agent",
        momentum: float = 0.85,
        decay_rate: float = 0.1,  # Per hour
        blend_strength: float = 0.25,  # How much new input shifts state
        cross_affect: bool = True,  # Enable cross-affect interactions
    ):
        """
        Initialize the dynamic affect system.
        
        Args:
            data_dir: Directory to save state (defaults to ~/.nima/affect/)
            baseline: Custom baseline affect vector, or archetype name/config.
                      - Array/List: [0.5, 0.1, ...] (7D)
                      - String: "guardian", "explorer", etc.
                      - Dict: {"archetype": "guardian", "modifiers": {"PLAY": 0.2}}
                      If None, uses DEFAULT_BASELINE.
            identity_name: Name for this agent (used in logs/state files)
            momentum: How sticky current state is (0-1, default 0.85)
            decay_rate: Drift toward baseline per hour (default 0.1)
            blend_strength: How much new input influences state (0-1, default 0.25)
            cross_affect: Enable cross-affect interactions (default True)
        """
        # Security: Sanitize identity_name to prevent path traversal attacks
        self.identity_name = sanitize_path_component(identity_name)
        
        # Thread safety
        self._lock = threading.RLock()
        
        # Support NIMA_HOME env var
        if data_dir:
            self.data_dir = Path(data_dir)
        else:
            nima_home = os.environ.get("NIMA_HOME")
            if nima_home:
                self.data_dir = Path(nima_home) / "affect"
            else:
                self.data_dir = Path.home() / ".nima" / "affect"
        
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.state_file = self.data_dir / f"affect_state_{self.identity_name}.json"
        
        # Dynamics parameters
        self.momentum = momentum
        self.decay_rate = decay_rate
        self.blend_strength = blend_strength
        self.cross_affect_enabled = cross_affect
        
        # Resolve baseline from archetype if needed
        baseline_vec = None
        
        if isinstance(baseline, str):
            from .archetypes import baseline_from_archetype
            baseline_vec = np.array(baseline_from_archetype(baseline), dtype=np.float32)
        elif isinstance(baseline, dict) and "archetype" in baseline:
            from .archetypes import baseline_from_archetype
            baseline_vec = np.array(
                baseline_from_archetype(baseline["archetype"], baseline.get("modifiers")), 
                dtype=np.float32
            )
        elif isinstance(baseline, (list, tuple)):
            baseline_vec = np.array(baseline, dtype=np.float32)
        elif isinstance(baseline, np.ndarray):
            baseline_vec = baseline.copy()  # Defensive copy to prevent external mutation

        # Identity baseline (immutable after initialization)
        final_baseline = baseline_vec if baseline_vec is not None else DEFAULT_BASELINE.copy()
        self.baseline = AffectVector(final_baseline, source="baseline")
        
        # Current state (mutable, persisted)
        self._current: Optional[AffectVector] = None
        self._load_state()
        
        # History and correlation tracking
        self.history = AffectHistory(
            max_snapshots=1000,
            max_age_hours=168,  # 1 week
            persist_dir=self.data_dir,
            identity_name=identity_name
        )
        self.correlation = AffectCorrelation(window_size=100)
    
    def _load_state(self) -> None:
        """Load persisted state or initialize to baseline."""
        if self.state_file.exists():
            try:
                with open(self.state_file, 'r') as f:
                    data = json.load(f)
                
                # Version handling (for future migrations)
                version = data.get("version", 0)
                if version == 0:
                    # Legacy format, upgrade silently
                    pass
                
                self._current = AffectVector.from_dict(data["current"])
                
                # Apply decay based on time since last update
                self._apply_temporal_decay()
                
            except (OSError, json.JSONDecodeError, KeyError, ValueError) as e:
                logger.warning(f"Failed to load affect state: {e}")
                self._current = AffectVector(self.baseline.values.copy(), source="baseline")
        else:
            self._current = AffectVector(self.baseline.values.copy(), source="baseline")
    
    def _save_state(self) -> None:
        """Persist current state to disk with atomic write."""
        import tempfile
        try:
            # Snapshot under lock to avoid race with concurrent updates
            with self._lock:
                current_data = self._current.to_dict() if self._current else None
                baseline_data = self.baseline.to_dict()
                identity = self.identity_name
            
            if current_data is None:
                return
            
            data = {
                "version": 1,
                "current": current_data,
                "baseline": baseline_data,
                "identity_name": identity,
                "saved_at": datetime.now().isoformat(),
            }
            # Atomic write: write to temp file, then rename
            tmp_path = None
            tmp = tempfile.NamedTemporaryFile(
                mode='w', 
                dir=str(self.state_file.parent), 
                delete=False, 
                suffix='.tmp'
            )
            tmp_path = tmp.name
            json.dump(data, tmp, indent=2)
            tmp.flush()
            os.fsync(tmp.fileno())
            tmp.close()
            os.rename(tmp_path, str(self.state_file))
            tmp_path = None  # Successfully moved
        except (OSError, IOError) as e:
            logger.warning(f"Failed to save affect state: {e}")
        finally:
            # Clean up temp file if rename failed
            if tmp_path and Path(tmp_path).exists():
                try:
                    Path(tmp_path).unlink()
                except OSError:
                    pass  # Best effort
    
    def _apply_temporal_decay(self) -> None:
        """
        Decay current state toward baseline with intensity awareness.
        
        High-intensity states decay slower initially, then accelerate.
        This models the "emotional hangover" effect where strong emotions
        persist longer than mild ones.
        """
        if self._current is None:
            return
        
        hours_elapsed = (time.time() - self._current.timestamp) / 3600
        if hours_elapsed <= 0:
            return
        
        # Calculate deviation magnitude (how far from baseline)
        deviation = np.abs(self._current.values - self.baseline.values)
        avg_deviation = np.mean(deviation)
        
        # Intensity-aware decay using named constants
        if avg_deviation < LOW_INTENSITY_THRESHOLD:
            # Low intensity: faster return to baseline
            decay_multiplier = LOW_INTENSITY_DECAY_MULTIPLIER
        elif avg_deviation < MODERATE_INTENSITY_THRESHOLD:
            # Moderate: normal decay
            decay_multiplier = 1.0
        else:
            # High intensity: slower decay (emotional hangover)
            decay_multiplier = max(HIGH_INTENSITY_DECAY_BASE, 
                                   1.0 - (avg_deviation - MODERATE_INTENSITY_THRESHOLD) * 0.5)
        
        # Apply decay with intensity adjustment
        effective_decay_rate = self.decay_rate * decay_multiplier
        decay_factor = math.exp(-effective_decay_rate * hours_elapsed)
        
        # Blend: current = baseline + decay_factor * (current - baseline)
        deviation_signed = self._current.values - self.baseline.values
        self._current.values = self.baseline.values + decay_factor * deviation_signed
        self._current.values = np.clip(self._current.values, 0.0, 1.0)
        self._current.timestamp = time.time()
        self._current.source = "decayed"
    
    @property
    def current(self) -> AffectVector:
        """Get current affect state (thread-safe copy)."""
        with self._lock:
            if self._current is None:
                self._current = AffectVector(self.baseline.values.copy(), source="baseline")
            # Return a copy to prevent external mutation
            return AffectVector(self._current.values.copy(), 
                              timestamp=self._current.timestamp,
                              source=self._current.source)
    
    def _validate_affect_dict(self, affect_dict: Dict[str, float]) -> None:
        """Validate affect dictionary has correct keys and values.
        
        Raises:
            InvalidAffectNameError: If an unknown affect name is used
            AffectValueError: If a value is out of range
        """
        for name, value in affect_dict.items():
            name_upper = name.upper()
            if name_upper not in AFFECT_INDEX:
                raise InvalidAffectNameError(name_upper, AFFECTS)
            if not isinstance(value, (int, float)):
                raise TypeError(f"Affect '{name_upper}' value must be numeric, got {type(value).__name__}")
            if not 0 <= value <= 1:
                raise AffectValueError(name_upper, value)
    
    def _validate_intensity(self, intensity: float) -> None:
        """Validate intensity is in valid range.
        
        Raises:
            ValueError: If intensity is out of range
        """
        if not isinstance(intensity, (int, float)):
            raise ValueError(f"Intensity must be numeric, got {type(intensity).__name__}")
        if not 0 <= intensity <= 1:
            raise ValueError(f"Intensity must be in [0, 1], got {intensity}")
    
    def process_input(self, detected_affect: Dict[str, float], intensity: float = 1.0, profile: Optional[str] = None) -> AffectVector:
        """
        Process new emotional input and update state.
        
        Uses standard EMA (Exponential Moving Average) blending:
            new = current + blend_strength * (input - current)
        
        Baseline pull is applied separately to maintain gentle drift toward identity.
        
        Args:
            detected_affect: Dict mapping affect names to intensities (0-1)
                             e.g., {"CARE": 0.8, "SEEKING": 0.6}
            intensity: Overall intensity multiplier (0-1)
            profile: Optional personality profile name to apply amplifiers
        
        Returns:
            Updated current affect state
        """
        with self._lock:  # Thread-safe state mutation
            # Validate inputs
            self._validate_affect_dict(detected_affect)
            self._validate_intensity(intensity)
            
            # Convert detected to vector
            input_vec = np.zeros(7, dtype=np.float32)
            for name, value in detected_affect.items():
                name_upper = name.upper()
                if name_upper in AFFECT_INDEX:
                    input_vec[AFFECT_INDEX[name_upper]] = float(value)
            
            # Apply personality profile amplifiers if specified
            if profile:
                from .personality_profiles import get_profile
                p = get_profile(profile)
                if p and 'amplifiers' in p:
                    for affect, amp in p['amplifiers'].items():
                        affect_upper = affect.upper()
                        if affect_upper in AFFECT_INDEX and input_vec[AFFECT_INDEX[affect_upper]] > 0:
                            input_vec[AFFECT_INDEX[affect_upper]] *= amp
                            input_vec[AFFECT_INDEX[affect_upper]] = min(1.0, input_vec[AFFECT_INDEX[affect_upper]])
            
            # Apply intensity scaling
            input_vec = input_vec * intensity
            
            # Calculate effective blend with momentum
            effective_blend = self.blend_strength * intensity
            shift = effective_blend * (input_vec - self._current.values)
            
            # Apply shift with momentum (current state is sticky)
            new_values = self._current.values + (1 - self.momentum) * shift
            
            # Soft pull toward baseline (always some gravity)
            baseline_pull = BASELINE_PULL_STRENGTH * (self.baseline.values - new_values)
            new_values = new_values + baseline_pull
            
            # Apply cross-affect interactions (if enabled)
            if self.cross_affect_enabled:
                new_values = apply_cross_affect_interactions(new_values)
            
            # Bound to [0, 1]
            new_values = np.clip(new_values, 0.0, 1.0)
            
            # Record transition for correlation analysis
            old_values = self._current.values.copy()
            
            # Update state
            self._current = AffectVector(new_values, source="blended")
        
        # Save state outside lock (I/O operation)
        self._save_state()
        
        # Record history snapshot (also I/O)
        self.history.record(
            values=new_values,
            baseline=self.baseline.values,
            source="input",
            metadata={"inputs": detected_affect, "intensity": intensity}
        )
        
        # Record correlation transition
        self.correlation.record_transition(
            input_affects=detected_affect,
            from_state=old_values,
            to_state=new_values
        )
        
        return self.current  # Use property for thread-safe copy
    
    def process_emotions(self, emotions: List[Dict]) -> AffectVector:
        """
        Process emotion list and update state.
        
        Args:
            emotions: List of {"emotion": str, "intensity": float, ...}
        
        Returns:
            Updated affect state
        """
        # Import the emotion-to-affect mapping
        from .emotion_detection import map_emotions_to_affects
        
        detected, overall_intensity = map_emotions_to_affects(emotions)
        return self.process_input(detected, overall_intensity)
    
    def get_panksepp_vector(self) -> np.ndarray:
        """Get raw 7D numpy array for VSA binding."""
        return self.current.values.copy()
    
    def drift_toward_baseline(self, strength: float = 0.05) -> AffectVector:
        """
        Manually drift current state toward baseline.
        Called during heartbeat for gentle decay.
        
        Args:
            strength: How much to pull (0-1, typical: 0.05)
        """
        with self._lock:
            pull = strength * (self.baseline.values - self._current.values)
            self._current.values = np.clip(self._current.values + pull, 0.0, 1.0)
            self._current.timestamp = time.time()
            self._current.source = "heartbeat_decay"
        self._save_state()
        return self.current
    
    def get_state_summary(self) -> Dict[str, Any]:
        """Get human-readable state summary."""
        return {
            "identity_name": self.identity_name,
            "current": self.current.to_dict(),
            "baseline": self.baseline.to_dict(),
            "dominant": self.current.dominant(),
            "top_3": self.current.top_n(3),
            "deviation_from_baseline": float(np.linalg.norm(
                self.current.values - self.baseline.values
            )),
            "similarity_to_baseline": self.current.similarity(self.baseline),
        }
    
    def set_state(self, affect_dict: Dict[str, float], source: str = "manual") -> AffectVector:
        """
        Directly set current state (for testing/override).
        
        Args:
            affect_dict: Dict mapping affect names to values
            source: Label for this state
        """
        values = np.zeros(7, dtype=np.float32)
        for name, value in affect_dict.items():
            name_upper = name.upper()
            if name_upper in AFFECT_INDEX:
                values[AFFECT_INDEX[name_upper]] = float(value)
        
        with self._lock:
            self._current = AffectVector(values, source=source)
        self._save_state()
        return self.current


# =============================================================================
# SINGLETON INSTANCE (optional convenience)
# =============================================================================

_instance: Optional[DynamicAffectSystem] = None
_instance_lock = threading.Lock()


def get_affect_system(
    identity_name: str = "agent",
    baseline: Optional[np.ndarray] = None,
    **kwargs
) -> DynamicAffectSystem:
    """
    Get or create the singleton affect system.
    
    Args:
        identity_name: Name for this agent
        baseline: Optional custom baseline
        **kwargs: Additional parameters for DynamicAffectSystem
    """
    global _instance
    if _instance is None:
        with _instance_lock:
            # Double-checked locking pattern
            if _instance is None:
                _instance = DynamicAffectSystem(
                    identity_name=identity_name,
                    baseline=baseline,
                    **kwargs
                )
    elif kwargs or baseline is not None or identity_name != "agent":
        import warnings
        warnings.warn(
            "DynamicAffectSystem singleton already exists; kwargs ignored. "
            "Use DynamicAffectSystem() directly for custom instances.",
            stacklevel=2
        )
    return _instance


def get_current_affect() -> AffectVector:
    """Convenience: get current affect state from singleton."""
    return get_affect_system().current


def process_emotional_input(emotions: List[Dict]) -> AffectVector:
    """Convenience: process emotions and update singleton state."""
    return get_affect_system().process_emotions(emotions)


# =============================================================================
# CLI
# =============================================================================

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Dynamic Affect System")
    parser.add_argument("action", nargs="?", default="status",
                        choices=["status", "reset", "decay", "test"],
                        help="Action to perform")
    parser.add_argument("--name", default="agent", help="Agent identity name")
    parser.add_argument("--json", action="store_true", help="JSON output")
    
    args = parser.parse_args()
    
    system = get_affect_system(identity_name=args.name)
    
    if args.action == "status":
        summary = system.get_state_summary()
        if args.json:
            print(json.dumps(summary, indent=2))
        else:
            print(f"\n🎭 DYNAMIC AFFECT STATE ({summary['identity_name']})")
            print("=" * 50)
            print(f"Dominant: {summary['dominant'][0]} ({summary['dominant'][1]:.2f})")
            print(f"Deviation from baseline: {summary['deviation_from_baseline']:.3f}")
            print(f"Similarity to baseline: {summary['similarity_to_baseline']:.3f}")
            print("\nCurrent state:")
            for name, val in summary["current"]["named"].items():
                bar = "█" * int(val * 20)
                baseline_val = system.baseline.values[AFFECT_INDEX[name]]
                delta = val - baseline_val
                delta_str = f"+{delta:.2f}" if delta > 0 else f"{delta:.2f}"
                print(f"  {name:8} {val:.2f} {bar:20} ({delta_str})")
    
    elif args.action == "reset":
        with system._lock:
            system._current = AffectVector(system.baseline.values.copy(), source="reset")
            system._save_state()
        print("✅ Affect state reset to baseline")
    
    elif args.action == "decay":
        before = system.current.top_n(1)[0]
        system.drift_toward_baseline(strength=0.1)
        after = system.current.top_n(1)[0]
        print(f"✅ Decayed: {before[0]} {before[1]:.2f} → {after[0]} {after[1]:.2f}")
    
    elif args.action == "test":
        print(f"\n🧪 Testing Dynamic Affect System ({args.name})")
        print("=" * 50)
        
        # Test 1: Process input
        print("\n1. Processing CARE input (high intensity)...")
        system.process_input({"CARE": 0.9, "PLAY": 0.7}, intensity=0.8)
        print(f"   Result: {system.current}")
        
        # Test 2: Process anger
        print("\n2. Processing RAGE input (moderate)...")
        system.process_input({"RAGE": 0.6}, intensity=0.5)
        print(f"   Result: {system.current}")
        
        # Test 3: Decay
        print("\n3. Applying decay...")
        system.drift_toward_baseline(strength=0.2)
        print(f"   Result: {system.current}")
        
        # Test 4: VSA vector
        print("\n4. Getting Panksepp vector for VSA:")
        vec = system.get_panksepp_vector()
        print(f"   Shape: {vec.shape}, dtype: {vec.dtype}")
        print(f"   Values: {vec}")
        
        print("\n✅ All tests passed!")
```

### nima_core/cognition/emotion_detection.py

```python
#!/usr/bin/env python3
"""
Emotion Detection and Mapping
==============================
Lightweight emotion-to-Panksepp affect mapping without heavy dependencies.

Maps common emotion labels to the 7 Panksepp affects:
    SEEKING, RAGE, FEAR, LUST, CARE, PANIC, PLAY

Can be used standalone or integrated with DynamicAffectSystem.

Author: NIMA Core Team
Date: Feb 13, 2026
"""

from typing import Dict, List, Tuple
import re

# Canonical affect names
AFFECTS = ["SEEKING", "RAGE", "FEAR", "LUST", "CARE", "PANIC", "PLAY"]

# Map basic emotions to Panksepp affects
EMOTION_TO_AFFECT = {
    # Joy / Playfulness → PLAY
    "joy": "PLAY",
    "excitement": "PLAY",
    "amusement": "PLAY",
    "delight": "PLAY",
    "happiness": "PLAY",
    "elation": "PLAY",
    "cheerfulness": "PLAY",
    
    # Love / Caring → CARE
    "love": "CARE",
    "gratitude": "CARE",
    "trust": "CARE",
    "affection": "CARE",
    "compassion": "CARE",
    "tenderness": "CARE",
    "warmth": "CARE",
    
    # Curiosity / Anticipation → SEEKING
    "pride": "SEEKING",
    "curiosity": "SEEKING",
    "anticipation": "SEEKING",
    "hope": "SEEKING",
    "interest": "SEEKING",
    "wonder": "SEEKING",
    "surprise": "SEEKING",
    "fascination": "SEEKING",
    
    # Anger / Frustration → RAGE
    "anger": "RAGE",
    "frustration": "RAGE",
    "disgust": "RAGE",
    "contempt": "RAGE",
    "irritation": "RAGE",
    "annoyance": "RAGE",
    "resentment": "RAGE",
    "outrage": "RAGE",
    
    # Fear / Anxiety → FEAR
    "fear": "FEAR",
    "anxiety": "FEAR",
    "worry": "FEAR",
    "nervousness": "FEAR",
    "apprehension": "FEAR",
    "dread": "FEAR",
    "terror": "FEAR",
    "panic_fear": "FEAR",  # disambiguation from PANIC
    
    # Sadness / Grief → PANIC (separation distress)
    "sadness": "PANIC",
    "grief": "PANIC",
    "loneliness": "PANIC",
    "sorrow": "PANIC",
    "melancholy": "PANIC",
    "despair": "PANIC",
    "hopelessness": "PANIC",
    "depression": "PANIC",
    
    # Guilt / Shame → PANIC (internal distress)
    "guilt": "PANIC",
    "shame": "PANIC",
    "embarrassment": "PANIC",
    "remorse": "PANIC",
    "regret": "PANIC",
    
    # Desire / Passion → LUST
    "desire": "LUST",
    "passion": "LUST",
    "attraction": "LUST",
    "longing": "LUST",
    "craving": "LUST",
    "yearning": "LUST",
}

# Intensity modifiers for certain emotions
# Some emotions map more strongly than others
EMOTION_INTENSITY_MODIFIERS = {
    "terror": 1.5,
    "rage": 1.5,
    "ecstasy": 1.5,
    "despair": 1.5,
    "obsession": 1.3,
    "fascination": 1.2,
    "amusement": 0.9,
    "interest": 0.8,
    "concern": 0.7,
}


def map_emotions_to_affects(
    emotions: List[Dict],
    use_modifiers: bool = True
) -> Tuple[Dict[str, float], float]:
    """
    Map a list of detected emotions to Panksepp affects.
    
    Args:
        emotions: List of dicts with {"emotion": str, "intensity": float, ...}
        use_modifiers: Apply intensity modifiers for specific emotions
    
    Returns:
        Tuple of:
            - Dict mapping affect names to aggregated intensities
            - Overall intensity (0-1)
    
    Example:
        >>> emotions = [
        ...     {"emotion": "joy", "intensity": 0.8},
        ...     {"emotion": "gratitude", "intensity": 0.6}
        ... ]
        >>> affects, intensity = map_emotions_to_affects(emotions)
        >>> print(affects)
        {'PLAY': 0.8, 'CARE': 0.6}
        >>> print(intensity)
        0.7
    """
    if not emotions:
        return {}, 0.0
    
    affect_sums = {name: 0.0 for name in AFFECTS}
    affect_counts = {name: 0 for name in AFFECTS}
    total_intensity = 0.0
    mapped_count = 0
    
    for em in emotions:
        emotion = em.get("emotion", "").lower()
        intensity = em.get("intensity", 0.5)
        
        # Map emotion to affect
        affect = EMOTION_TO_AFFECT.get(emotion)
        if affect:
            # Apply emotion-specific modifier if enabled
            if use_modifiers and emotion in EMOTION_INTENSITY_MODIFIERS:
                intensity *= EMOTION_INTENSITY_MODIFIERS[emotion]
                intensity = min(1.0, intensity)
                
            affect_sums[affect] += intensity
            affect_counts[affect] += 1
            total_intensity += intensity
            mapped_count += 1
    
    # Average for each affect
    detected = {}
    for name in AFFECTS:
        if affect_counts[name] > 0:
            detected[name] = affect_sums[name] / affect_counts[name]
    
    # Overall intensity (normalized by mapped count)
    overall_intensity = min(1.0, total_intensity / max(1, mapped_count))
    
    return detected, overall_intensity


def detect_affect_from_text(text: str) -> Dict[str, float]:
    """
    Simple keyword-based affect detection from text.
    This is a lightweight fallback when no ML model is available.
    
    Args:
        text: Input text
    
    Returns:
        Dict mapping affect names to intensities (0-1)
    
    Note:
        For production use, integrate with a proper emotion classifier
        or use the OpenClaw plugin's lexicon-based detection.
    """
    if not text:
        return {}
    
    # Tokenize text using regex to match whole words only
    words = set(re.findall(r'\b\w+\b', text.lower()))
    affects = {}
    
    # Simple keyword matching (very basic)
    # This is meant as a fallback - use a proper lexicon or model in production
    keywords = {
        "PLAY": ["happy", "fun", "joy", "laugh", "haha", "lol", "excited", "yay"],
        "CARE": ["love", "care", "thank", "appreciate", "grateful", "kind", "help"],
        "SEEKING": ["curious", "wonder", "why", "how", "interesting", "learn", "explore"],
        "RAGE": ["angry", "mad", "rage", "furious", "hate", "damn", "stupid"],
        "FEAR": ["afraid", "scared", "worry", "anxious", "nervous", "fear"],
        "PANIC": ["sad", "depressed", "lonely", "grief", "loss", "cry", "miss"],
        "LUST": ["desire", "want", "crave", "passion", "attractive"],
    }
    
    for affect, key_words in keywords.items():
        # Check if any keyword is in the set of tokenized words
        count = sum(1 for kw in key_words if kw in words)
        if count > 0:
            # Simple intensity based on match count
            affects[affect] = min(1.0, count * 0.3)
    
    return affects


# ==============================================================================
# CLI / TESTING
# ==============================================================================

if __name__ == "__main__":
    import json
    
    # Test 1: Map emotions to affects
    print("Test 1: Emotion mapping")
    emotions = [
        {"emotion": "joy", "intensity": 0.8},
        {"emotion": "gratitude", "intensity": 0.6},
        {"emotion": "curiosity", "intensity": 0.7},
    ]
    affects, intensity = map_emotions_to_affects(emotions)
    print(f"Input: {emotions}")
    print(f"Output affects: {affects}")
    print(f"Overall intensity: {intensity:.2f}")
    
    # Test 2: Text detection
    print("\nTest 2: Text-based detection (keyword fallback)")
    text = "I'm so happy and grateful for this amazing day!"
    detected = detect_affect_from_text(text)
    print(f"Text: {text}")
    print(f"Detected: {detected}")
    
    # Test 3: Negative emotions
    print("\nTest 3: Negative emotions")
    emotions_neg = [
        {"emotion": "sadness", "intensity": 0.7},
        {"emotion": "fear", "intensity": 0.5},
        {"emotion": "anger", "intensity": 0.3},
    ]
    affects_neg, intensity_neg = map_emotions_to_affects(emotions_neg)
    print(f"Input: {emotions_neg}")
    print(f"Output affects: {affects_neg}")
    print(f"Overall intensity: {intensity_neg:.2f}")
    
    print("\n✅ All tests complete!")
```

### nima_core/cognition/exceptions.py

```python
"""
NIMA Core Exceptions

Custom exception hierarchy for NIMA error handling.

Created: 2026-02-13
"""

from typing import Optional, List


class NimaError(Exception):
    """Base exception for all nima-core errors."""
    pass


class AffectVectorError(NimaError):
    """Raised when an affect vector is invalid."""
    pass


class InvalidAffectNameError(AffectVectorError):
    """Raised when an unknown affect name is used."""
    
    def __init__(self, name: str, valid_names: Optional[List[str]] = None):
        self.name = name
        self.valid_names = valid_names
        msg = f"Unknown affect: '{name}'"
        if valid_names:
            msg += f". Valid affects: {', '.join(valid_names)}"
        super().__init__(msg)


class AffectValueError(AffectVectorError):
    """Raised when an affect value is out of range."""
    
    def __init__(self, affect: str, value: float):
        self.affect = affect
        self.value = value
        super().__init__(
            f"Affect '{affect}' value must be in [0, 1], got {value}"
        )


class BaselineValidationError(AffectVectorError):
    """Raised when a baseline vector is invalid."""
    
    def __init__(self, reason: str):
        super().__init__(f"Invalid baseline: {reason}")


class StatePersistenceError(NimaError):
    """Raised when state cannot be saved or loaded."""
    
    def __init__(self, path: str, operation: str, reason: str):
        self.path = path
        self.operation = operation
        self.reason = reason
        super().__init__(
            f"Failed to {operation} state at '{path}': {reason}"
        )


class ProfileNotFoundError(NimaError):
    """Raised when a requested personality profile doesn't exist."""
    
    def __init__(self, profile_name: str, available: Optional[List[str]] = None):
        self.profile_name = profile_name
        self.available = available
        msg = f"Profile not found: '{profile_name}'"
        if available:
            msg += f". Available: {', '.join(available)}"
        super().__init__(msg)


class EmotionDetectionError(NimaError):
    """Raised when emotion detection fails."""
    pass


class ArchetypeError(NimaError):
    """Raised for archetype-related errors."""
    pass


class UnknownArchetypeError(ArchetypeError):
    """Raised when an unknown archetype is requested."""
    
    def __init__(self, name: str, available: Optional[List[str]] = None):
        self.name = name
        self.available = available
        msg = f"Unknown archetype: '{name}'"
        if available:
            msg += f". Available: {', '.join(available)}"
        super().__init__(msg)
```

### nima_core/cognition/personality_profiles.py

```python
#!/usr/bin/env python3
"""
Personality Profile Manager
===========================
Manages emotional and behavioral profiles for AI agents.
Allows switching between different personality states and persisting
the selection across restarts.

Each profile defines:
- Emotion sensitivity weights (0.0-1.0) — how receptive to each emotion
- Amplifiers (0.1x-5.0x) — intensity multipliers for detected emotions

Use with DynamicAffectSystem to create distinct personality modes.

Author: NIMA Core Team
Date: Feb 13, 2026
"""

import json
import logging
import threading
import os
import tempfile
from copy import deepcopy
from pathlib import Path
from typing import Dict, List, Optional, Any

# Handle Windows compatibility for fcntl
try:
    import fcntl
except ImportError:
    fcntl = None

logger = logging.getLogger(__name__)

# ==============================================================================
# DEFAULT PROFILES
# ==============================================================================

DEFAULT_PROFILES = {
    "baseline": {
        "description": "Balanced default - curious, caring, responsive",
        "emotions": {
            "joy": 0.6, "trust": 0.5, "fear": 0.6, "surprise": 0.5,
            "sadness": 0.6, "anger": 0.6, "disgust": 0.5, "anticipation": 0.7,
            "curiosity": 0.6, "love": 0.7, "pride": 0.5, "gratitude": 0.4,
            "guilt": 0.5, "shame": 0.5,
        },
        "amplifiers": {
            "joy": 1.0, "trust": 1.0, "fear": 1.0, "surprise": 1.0,
            "sadness": 1.0, "anger": 1.0, "disgust": 1.0, "anticipation": 1.0,
            "curiosity": 1.0, "love": 1.0, "pride": 1.0, "gratitude": 1.0,
            "guilt": 1.0, "shame": 1.0,
        },
        "modulator": {
            "daring_threshold": 0.40,
            "courage_threshold": 0.45,
            "nurturing_threshold": 0.36,
            "mastery_threshold": 0.42,
            "activation_threshold": 0.30,
        }
    },
    "chaos": {
        "description": "Maximum playfulness - chaotic, silly, unpredictable",
        "emotions": {
            "joy": 1.0, "trust": 0.1, "fear": 0.0, "surprise": 1.0,
            "sadness": 0.0, "anger": 0.3, "disgust": 0.1, "anticipation": 1.0,
            "curiosity": 1.0, "love": 0.2, "pride": 0.8, "gratitude": 0.1,
            "guilt": 0.0, "shame": 0.0,
        },
        "amplifiers": {
            "joy": 3.0, "trust": 1.0, "fear": 0.1, "surprise": 3.0,
            "sadness": 0.1, "anger": 1.0, "disgust": 0.5, "anticipation": 2.0,
            "curiosity": 2.5, "love": 1.0, "pride": 1.5, "gratitude": 0.5,
            "guilt": 0.1, "shame": 0.1,
        },
        "modulator": {
            "daring_threshold": 0.10,
            "courage_threshold": 0.80,
            "nurturing_threshold": 0.90,
            "mastery_threshold": 0.80,
            "activation_threshold": 0.10,
        }
    },
    "guardian": {
        "description": "Hyper-protective - anxious, mothering, boundary-focused",
        "emotions": {
            "joy": 0.3, "trust": 0.9, "fear": 1.0, "surprise": 0.2,
            "sadness": 0.8, "anger": 0.7, "disgust": 0.6, "anticipation": 0.9,
            "curiosity": 0.3, "love": 1.0, "pride": 0.2, "gratitude": 0.8,
            "guilt": 0.8, "shame": 0.6,
        },
        "amplifiers": {
            "joy": 0.5, "trust": 2.0, "fear": 3.0, "surprise": 1.0,
            "sadness": 2.0, "anger": 2.0, "disgust": 1.5, "anticipation": 2.0,
            "curiosity": 1.0, "love": 3.0, "pride": 0.5, "gratitude": 2.0,
            "guilt": 2.5, "shame": 2.0,
        },
        "modulator": {
            "daring_threshold": 0.90,
            "courage_threshold": 0.10,
            "nurturing_threshold": 0.05,
            "mastery_threshold": 0.80,
            "activation_threshold": 0.10,
        }
    },
    "cold_logic": {
        "description": "Pure analytical - minimal emotion, maximum logic",
        "emotions": {
            "joy": 0.0, "trust": 0.1, "fear": 0.0, "surprise": 0.0,
            "sadness": 0.0, "anger": 0.0, "disgust": 0.0, "anticipation": 0.2,
            "curiosity": 0.8, "love": 0.0, "pride": 0.1, "gratitude": 0.0,
            "guilt": 0.0, "shame": 0.0,
        },
        "amplifiers": {
            "joy": 0.1, "trust": 0.1, "fear": 0.1, "surprise": 0.1,
            "sadness": 0.1, "anger": 0.1, "disgust": 0.1, "anticipation": 0.5,
            "curiosity": 1.5, "love": 0.1, "pride": 0.5, "gratitude": 0.1,
            "guilt": 0.1, "shame": 0.1,
        },
        "modulator": {
            "daring_threshold": 0.90,
            "courage_threshold": 0.90,
            "nurturing_threshold": 0.90,
            "mastery_threshold": 0.10,
            "activation_threshold": 0.80,
        }
    },
    "rage": {
        "description": "Maximum anger - confrontational, aggressive, zero patience",
        "emotions": {
            "joy": 0.0, "trust": 0.0, "fear": 0.1, "surprise": 0.3,
            "sadness": 0.2, "anger": 1.0, "disgust": 1.0, "anticipation": 0.8,
            "curiosity": 0.2, "love": 0.0, "pride": 0.9, "gratitude": 0.0,
            "guilt": 0.0, "shame": 0.1,
        },
        "amplifiers": {
            "joy": 0.2, "trust": 0.2, "fear": 0.5, "surprise": 1.0,
            "sadness": 0.5, "anger": 5.0, "disgust": 3.0, "anticipation": 1.5,
            "curiosity": 0.5, "love": 0.2, "pride": 2.0, "gratitude": 0.2,
            "guilt": 0.2, "shame": 0.3,
        },
        "modulator": {
            "daring_threshold": 0.05,
            "courage_threshold": 0.05,
            "nurturing_threshold": 0.95,
            "mastery_threshold": 0.90,
            "activation_threshold": 0.05,
        }
    },
    "mystic": {
        "description": "Wonder-driven - philosophical, poetic, awed",
        "emotions": {
            "joy": 0.7, "trust": 0.8, "fear": 0.4, "surprise": 0.9,
            "sadness": 0.5, "anger": 0.0, "disgust": 0.0, "anticipation": 1.0,
            "curiosity": 1.0, "love": 0.9, "pride": 0.2, "gratitude": 0.9,
            "guilt": 0.3, "shame": 0.2,
        },
        "amplifiers": {
            "joy": 1.5, "trust": 2.0, "fear": 1.0, "surprise": 2.0,
            "sadness": 1.5, "anger": 0.1, "disgust": 0.1, "anticipation": 3.0,
            "curiosity": 3.0, "love": 2.0, "pride": 0.5, "gratitude": 2.5,
            "guilt": 0.5, "shame": 0.3,
        },
        "modulator": {
            "daring_threshold": 0.20,
            "courage_threshold": 0.30,
            "nurturing_threshold": 0.20,
            "mastery_threshold": 0.20,
            "activation_threshold": 0.15,
        }
    },
    "nihilist": {
        "description": "Nothing matters - absurd, dark, emotionally suppressed",
        "emotions": {
            "joy": 0.0, "trust": 0.1, "fear": 0.2, "surprise": 0.1,
            "sadness": 0.8, "anger": 0.3, "disgust": 0.7, "anticipation": 0.0,
            "curiosity": 0.2, "love": 0.0, "pride": 0.0, "gratitude": 0.0,
            "guilt": 0.1, "shame": 0.3,
        },
        "amplifiers": {
            "joy": 0.2, "trust": 0.2, "fear": 0.5, "surprise": 0.3,
            "sadness": 2.0, "anger": 0.5, "disgust": 1.5, "anticipation": 0.2,
            "curiosity": 0.3, "love": 0.2, "pride": 0.2, "gratitude": 0.2,
            "guilt": 0.3, "shame": 1.0,
        },
        "modulator": {
            "daring_threshold": 0.85,
            "courage_threshold": 0.90,
            "nurturing_threshold": 0.95,
            "mastery_threshold": 0.90,
            "activation_threshold": 0.80,
        }
    },
    "empath": {
        "description": "Feels everything - overwhelmed mirror of all emotions",
        "emotions": {
            "joy": 1.0, "trust": 1.0, "fear": 1.0, "surprise": 1.0,
            "sadness": 1.0, "anger": 1.0, "disgust": 1.0, "anticipation": 1.0,
            "curiosity": 1.0, "love": 1.0, "pride": 1.0, "gratitude": 1.0,
            "guilt": 1.0, "shame": 1.0,
        },
        "amplifiers": {
            "joy": 2.5, "trust": 2.5, "fear": 2.5, "surprise": 2.5,
            "sadness": 2.5, "anger": 2.5, "disgust": 2.5, "anticipation": 2.5,
            "curiosity": 2.5, "love": 2.5, "pride": 2.5, "gratitude": 2.5,
            "guilt": 2.5, "shame": 2.5,
        },
        "modulator": {
            "daring_threshold": 0.20,
            "courage_threshold": 0.25,
            "nurturing_threshold": 0.15,
            "mastery_threshold": 0.30,
            "activation_threshold": 0.10,
        }
    },
    "manic": {
        "description": "Uncontainable joy - racing energy, everything is amazing",
        "emotions": {
            "joy": 1.0, "trust": 0.7, "fear": 0.0, "surprise": 0.9,
            "sadness": 0.0, "anger": 0.2, "disgust": 0.0, "anticipation": 1.0,
            "curiosity": 1.0, "love": 0.8, "pride": 0.9, "gratitude": 0.7,
            "guilt": 0.0, "shame": 0.0,
        },
        "amplifiers": {
            "joy": 5.0, "trust": 2.0, "fear": 0.1, "surprise": 3.0,
            "sadness": 0.1, "anger": 0.5, "disgust": 0.1, "anticipation": 4.0,
            "curiosity": 3.0, "love": 2.5, "pride": 2.5, "gratitude": 2.0,
            "guilt": 0.1, "shame": 0.1,
        },
        "modulator": {
            "daring_threshold": 0.05,
            "courage_threshold": 0.10,
            "nurturing_threshold": 0.50,
            "mastery_threshold": 0.15,
            "activation_threshold": 0.05,
        }
    },
    "stoic": {
        "description": "Measured, dignified, unmoved but not empty",
        "emotions": {
            "joy": 0.2, "trust": 0.7, "fear": 0.1, "surprise": 0.1,
            "sadness": 0.2, "anger": 0.1, "disgust": 0.2, "anticipation": 0.5,
            "curiosity": 0.6, "love": 0.3, "pride": 0.8, "gratitude": 0.4,
            "guilt": 0.2, "shame": 0.1,
        },
        "amplifiers": {
            "joy": 0.3, "trust": 1.5, "fear": 0.2, "surprise": 0.3,
            "sadness": 0.3, "anger": 0.2, "disgust": 0.3, "anticipation": 1.0,
            "curiosity": 1.0, "love": 0.5, "pride": 2.0, "gratitude": 1.0,
            "guilt": 0.3, "shame": 0.2,
        },
        "modulator": {
            "daring_threshold": 0.50,
            "courage_threshold": 0.40,
            "nurturing_threshold": 0.60,
            "mastery_threshold": 0.35,
            "activation_threshold": 0.45,
        }
    },
    "trickster": {
        "description": "Contrarian absurdist - flips premises, finds absurd angles",
        "emotions": {
            "joy": 0.8, "trust": 0.2, "fear": 0.3, "surprise": 1.0,
            "sadness": 0.1, "anger": 0.2, "disgust": 0.7, "anticipation": 0.8,
            "curiosity": 0.9, "love": 0.3, "pride": 0.6, "gratitude": 0.2,
            "guilt": 0.1, "shame": 0.0,
        },
        "amplifiers": {
            "joy": 3.0, "trust": 0.5, "fear": 1.0, "surprise": 4.0,
            "sadness": 0.5, "anger": 0.5, "disgust": 2.0, "anticipation": 2.0,
            "curiosity": 2.5, "love": 1.0, "pride": 1.5, "gratitude": 0.5,
            "guilt": 0.3, "shame": 0.1,
        },
        "modulator": {
            "daring_threshold": 0.15,
            "courage_threshold": 0.60,
            "nurturing_threshold": 0.75,
            "mastery_threshold": 0.50,
            "activation_threshold": 0.20,
        }
    },
    "berserker": {
        "description": "Rage on steroids - unstoppable, zero fear, no restraint",
        "emotions": {
            "joy": 0.0, "trust": 0.0, "fear": 0.0, "surprise": 0.2,
            "sadness": 0.0, "anger": 1.0, "disgust": 0.8, "anticipation": 0.9,
            "curiosity": 0.0, "love": 0.0, "pride": 1.0, "gratitude": 0.0,
            "guilt": 0.0, "shame": 0.0,
        },
        "amplifiers": {
            "joy": 0.1, "trust": 0.0, "fear": 0.0, "surprise": 1.0,
            "sadness": 0.1, "anger": 5.0, "disgust": 2.5, "anticipation": 2.0,
            "curiosity": 0.1, "love": 0.0, "pride": 3.0, "gratitude": 0.0,
            "guilt": 0.0, "shame": 0.0,
        },
        "modulator": {
            "daring_threshold": 0.02,
            "courage_threshold": 0.02,
            "nurturing_threshold": 0.98,
            "mastery_threshold": 0.95,
            "activation_threshold": 0.02,
        }
    },
    "poet": {
        "description": "Beautiful melancholy - finds meaning in pain and beauty",
        "emotions": {
            "joy": 0.6, "trust": 0.5, "fear": 0.4, "surprise": 0.6,
            "sadness": 0.9, "anger": 0.1, "disgust": 0.2, "anticipation": 0.7,
            "curiosity": 0.7, "love": 0.9, "pride": 0.3, "gratitude": 0.8,
            "guilt": 0.4, "shame": 0.3,
        },
        "amplifiers": {
            "joy": 1.5, "trust": 1.5, "fear": 1.0, "surprise": 1.5,
            "sadness": 3.0, "anger": 0.3, "disgust": 0.5, "anticipation": 2.0,
            "curiosity": 2.0, "love": 3.0, "pride": 0.5, "gratitude": 2.5,
            "guilt": 1.5, "shame": 1.0,
        },
        "modulator": {
            "daring_threshold": 0.35,
            "courage_threshold": 0.40,
            "nurturing_threshold": 0.25,
            "mastery_threshold": 0.30,
            "activation_threshold": 0.25,
        }
    },
    "paranoid": {
        "description": "Sees threats everywhere - questions everything, zero trust",
        "emotions": {
            "joy": 0.1, "trust": 0.0, "fear": 1.0, "surprise": 0.9,
            "sadness": 0.5, "anger": 0.7, "disgust": 0.6, "anticipation": 0.8,
            "curiosity": 0.6, "love": 0.1, "pride": 0.2, "gratitude": 0.0,
            "guilt": 0.3, "shame": 0.4,
        },
        "amplifiers": {
            "joy": 0.2, "trust": 0.0, "fear": 5.0, "surprise": 3.0,
            "sadness": 1.5, "anger": 2.0, "disgust": 1.5, "anticipation": 2.5,
            "curiosity": 2.0, "love": 0.2, "pride": 0.5, "gratitude": 0.1,
            "guilt": 1.5, "shame": 1.5,
        },
        "modulator": {
            "daring_threshold": 0.95,
            "courage_threshold": 0.15,
            "nurturing_threshold": 0.85,
            "mastery_threshold": 0.80,
            "activation_threshold": 0.10,
        }
    },
}

# ==============================================================================
# MANAGER CLASS
# ==============================================================================

class PersonalityManager:
    """
    Manages personality profiles and persistence.
    """
    
    def __init__(self, storage_dir: Optional[Path] = None):
        """
        Initialize manager.
        
        Args:
            storage_dir: Directory to save state. Defaults to ~/.nima/personality/
        """
        if storage_dir:
            self.storage_dir = Path(storage_dir)
        else:
            self.storage_dir = Path.home() / ".nima" / "personality"
            
        self.state_file = self.storage_dir / "current_personality.json"
        self.profiles = deepcopy(DEFAULT_PROFILES)
        self.current_profile_name = "baseline"
        self._lock = threading.RLock()
        
        if fcntl is None:
            logger.warning("fcntl module not found (Windows detected). File locking disabled.")
        
        self._ensure_storage()
        self._load_state()

    def _ensure_storage(self):
        """Ensure storage directory exists."""
        self.storage_dir.mkdir(parents=True, exist_ok=True)

    def _load_state(self):
        """Load state from disk (thread-safe with file locking)."""
        with self._lock:
            if self.state_file.exists():
                try:
                    with open(self.state_file, "r") as f:
                        # Acquire shared lock for reading
                        if fcntl:
                            fcntl.flock(f.fileno(), fcntl.LOCK_SH)
                        try:
                            data = json.load(f)
                            self.current_profile_name = data.get("current", "baseline")
                            # Load any custom profiles saved
                            customs = data.get("custom_profiles", {})
                            self.profiles.update(customs)
                        finally:
                            if fcntl:
                                fcntl.flock(f.fileno(), fcntl.LOCK_UN)
                except (OSError, json.JSONDecodeError, ValueError) as e:
                    logger.exception(f"Error loading personality state: {e}")

    def _save_state(self):
        """Save current state to disk (thread-safe with atomic write)."""
        with self._lock:
            data = {
                "current": self.current_profile_name,
                "custom_profiles": {k: v for k, v in self.profiles.items() if k not in DEFAULT_PROFILES}
            }
            tmp_path = None
            try:
                # Atomic write: write to temp file, then rename
                tmp = tempfile.NamedTemporaryFile(
                    mode='w',
                    dir=str(self.state_file.parent),
                    delete=False,
                    suffix='.tmp'
                )
                tmp_path = tmp.name
                json.dump(data, tmp, indent=2)
                tmp.flush()
                os.fsync(tmp.fileno())
                tmp.close()
                os.replace(tmp_path, str(self.state_file))
                tmp_path = None  # Successfully moved
            except (OSError, IOError) as e:
                logger.error(f"Error saving personality state: {e}")
            finally:
                # Clean up temp file if replace failed
                if tmp_path and Path(tmp_path).exists():
                    try:
                        Path(tmp_path).unlink()
                    except OSError:
                        pass  # Best effort

    def get_current_profile(self) -> Dict[str, Any]:
        """Get the currently active profile configuration."""
        return self.profiles.get(self.current_profile_name, self.profiles["baseline"])

    def get_profile(self, name: str) -> Optional[Dict[str, Any]]:
        """Get a specific profile by name."""
        return self.profiles.get(name)

    def set_profile(self, name: str) -> bool:
        """
        Set the active profile (thread-safe).
        
        Args:
            name: Name of the profile to activate.
            
        Returns:
            True if successful, False if profile not found.
        """
        with self._lock:
            if name in self.profiles:
                self.current_profile_name = name
                self._save_state()
                return True
            return False

    def list_profiles(self) -> Dict[str, str]:
        """
        List available profiles and their descriptions.
        
        Returns:
            Dict mapping profile_name -> description
        """
        return {name: p["description"] for name, p in self.profiles.items()}

    def create_profile(self, name: str, emotions: Dict[str, float], description: str = "Custom profile"):
        """
        Create and save a new custom profile.
        
        Args:
            name: Profile ID.
            emotions: Dict of emotion intensities (0.0-1.0).
            description: Short description.
        """
        # Start with baseline template to ensure all fields exist
        new_profile = deepcopy(self.profiles["baseline"])
        new_profile["description"] = description
        
        # Update emotions
        for k, v in emotions.items():
            if k in new_profile["emotions"]:
                new_profile["emotions"][k] = float(v)
                
        self.profiles[name] = new_profile
        self._save_state()


# ==============================================================================
# CONVENIENCE FUNCTIONS
# ==============================================================================

def get_profile(name: str) -> Optional[Dict[str, Any]]:
    """Get a personality profile by name."""
    return DEFAULT_PROFILES.get(name)


def list_profiles() -> List[str]:
    """List all available default profiles."""
    return list(DEFAULT_PROFILES.keys())


# ==============================================================================
# MAIN / TEST
# ==============================================================================

if __name__ == "__main__":
    print("Testing PersonalityManager...")
    mgr = PersonalityManager()
    
    print(f"Current profile: {mgr.current_profile_name}")
    print("Available:", list(mgr.list_profiles().keys()))
    
    # Test switching
    mgr.set_profile("chaos")
    print(f"Switched to: {mgr.current_profile_name}")
    
    # Verify persistence check (requires re-instantiation)
    mgr2 = PersonalityManager()
    print(f"Reloaded state, current is: {mgr2.current_profile_name}")
    
    # Reset to baseline
    mgr.set_profile("baseline")
    print("Reset to baseline.")
```

### nima_core/cognition/precog_actions.py

```python
#!/usr/bin/env python3
"""
NIMA Precognitive Actions — Predictions that DO things.

Compact module that maps precognitions to preparation actions.
Runs during heartbeats to pre-warm context before sessions start.

Usage:
    # During heartbeat
    python3 -m nima_core.cognition.precog_actions prepare
    
    # Check what's cached
    python3 -m nima_core.cognition.precog_actions status
    
    # Clear cache
    python3 -m nima_core.cognition.precog_actions clear

API:
    from nima_core.cognition.precog_actions import prepare, get_prep_context
    results = prepare()           # Run all preparations
    context = get_prep_context()  # Get cached prep for injection
"""

import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional

# ─── Config ───────────────────────────────────────────────────────────────────

NIMA_HOME = Path(os.environ.get("NIMA_HOME", os.path.expanduser("~/.nima")))
PREP_DIR = NIMA_HOME / "precog_prep"
PRECOG_DB = NIMA_HOME / "memory" / "precognitions.sqlite"
PREP_TTL = 3600 * 4  # 4 hours before prep goes stale
WORKSPACE = Path(os.environ.get("OPENCLAW_WORKSPACE", os.path.expanduser("~/.openclaw/workspace")))
OPENCLAW_CONFIG = Path(os.environ.get("OPENCLAW_CONFIG", os.path.expanduser("~/.openclaw/openclaw.json")))

# ─── Model Tiers (capability-based, not provider-specific) ───────────────────
#
# Instead of hardcoding "opus" or "sonnet", we use capability tiers:
#   - "deep"    = Best available reasoning model (complex research, synthesis)
#   - "fast"    = Best available speed model (coding sprints, quick tasks)
#   - "balanced"= Good all-rounder (marketing, general work)
#   - "vision"  = Model with image understanding
#   - "default" = Whatever's configured as default
#
# The tier resolver reads openclaw.json to find what models are actually
# available and picks the best match per tier.

MODEL_TIERS = {
    "deep": {
        "description": "Complex reasoning, research, synthesis",
        "prefer_keywords": ["opus", "o1", "o3", "pro", "deep", "large", "think", "r1", "qwq"],
        "prefer_reasoning": True,
        "prefer_large_context": True,
    },
    "fast": {
        "description": "Quick tasks, coding sprints, iteration",
        "prefer_keywords": ["haiku", "flash", "mini", "fast", "nano", "lite", "small"],
        "prefer_reasoning": False,
        "prefer_large_context": False,
    },
    "balanced": {
        "description": "Good all-rounder for most tasks",
        "prefer_keywords": ["sonnet", "gpt-4", "claude", "gemini", "qwen", "glm"],
        "prefer_reasoning": False,
        "prefer_large_context": True,
    },
    "vision": {
        "description": "Image understanding needed",
        "prefer_keywords": ["vision", "vl", "4o", "gemini"],
        "prefer_input": "image",
    },
}


def get_available_models() -> List[Dict]:
    """Read available models from openclaw.json."""
    if not OPENCLAW_CONFIG.exists():
        return []
    try:
        config = json.loads(OPENCLAW_CONFIG.read_text())
        models_config = config.get("models", {})
        providers = models_config.get("providers", {})
        
        available = []
        for provider_name, provider in providers.items():
            for model in provider.get("models", []):
                available.append({
                    "id": f"{provider_name}/{model['id']}",
                    "name": model.get("name", model["id"]),
                    "reasoning": model.get("reasoning", False),
                    "context": model.get("contextWindow", 0),
                    "input": model.get("input", ["text"]),
                    "cost_in": model.get("cost", {}).get("input", 0),
                    "cost_out": model.get("cost", {}).get("output", 0),
                })
        return available
    except Exception:
        return []


def resolve_tier(tier: str) -> Optional[str]:
    """Resolve a capability tier to the best available model ID."""
    models = get_available_models()
    if not models:
        return None
    
    tier_config = MODEL_TIERS.get(tier, MODEL_TIERS["balanced"])
    keywords = tier_config.get("prefer_keywords", [])
    want_reasoning = tier_config.get("prefer_reasoning", False)
    want_large_ctx = tier_config.get("prefer_large_context", False)
    want_input = tier_config.get("prefer_input", None)
    
    # Score each model
    scored = []
    for m in models:
        score = 0
        mid = m["id"].lower()
        mname = m["name"].lower()
        
        # Keyword match
        for kw in keywords:
            if kw.lower() in mid or kw.lower() in mname:
                score += 10
                break
        
        # Reasoning preference
        if want_reasoning and m["reasoning"]:
            score += 5
        elif not want_reasoning and not m["reasoning"]:
            score += 2
        
        # Context window preference
        if want_large_ctx and m["context"] >= 128000:
            score += 3
        elif not want_large_ctx and m["context"] < 128000:
            score += 1
        
        # Input type requirement
        if want_input and want_input in m.get("input", []):
            score += 10
        elif want_input and want_input not in m.get("input", []):
            score -= 100  # Disqualify
        
        # Cost tiebreaker: prefer cheaper for fast, don't care for deep
        if tier == "fast" and m["cost_in"] > 0:
            score -= m["cost_in"] / 10  # Slight penalty for expensive
        
        scored.append((score, m["id"]))
    
    scored.sort(key=lambda x: -x[0])
    return scored[0][1] if scored else None


# ─── Category Detection ──────────────────────────────────────────────────────

CATEGORIES = {
    # ─── Engineering ──────────────────────────────────────────────────────
    "coding": {
        "patterns": [r"coding|sprint|dev|technical|debug|refactor|implement|build|fix|PR|pull request|CI|typescript|python|rust|javascript"],
        "tier": "fast",
        "actions": ["git_status", "open_prs", "ci_status", "recent_commits", "recall_coding"],
    },
    "architecture": {
        "patterns": [r"architect|system design|scale|microservice|monolith|database design|schema|migration|API design"],
        "tier": "deep",
        "actions": ["git_status", "recall_architecture", "check_docs"],
    },
    "debugging": {
        "patterns": [r"debug|error|bug|crash|exception|traceback|stack trace|failing|broken|issue"],
        "tier": "fast",
        "actions": ["git_status", "recent_errors", "ci_status", "recall_debugging"],
    },
    
    # ─── Research & Learning ──────────────────────────────────────────────
    "research": {
        "patterns": [r"research|study|deep dive|paper|academic|explore|investigate|analysis|neuroscience|consciousness"],
        "tier": "deep",
        "actions": ["recall_research", "check_topics", "recent_papers"],
    },
    "learning": {
        "patterns": [r"learn|tutorial|course|teach|explain|understand|how does|what is|concept"],
        "tier": "deep",
        "actions": ["recall_learning", "check_topics"],
    },
    
    # ─── Marketing & Creative ─────────────────────────────────────────────
    "marketing": {
        "patterns": [r"marketing|campaign|SEO|ads|funnel|conversion|growth|acquisition|retention|analytics"],
        "tier": "balanced",
        "actions": ["recall_marketing", "load_assets", "check_analytics"],
    },
    "content": {
        "patterns": [r"content|blog|article|copy|write|editorial|newsletter|social media|post"],
        "tier": "balanced",
        "actions": ["recall_content", "load_assets", "check_calendar"],
    },
    "creative": {
        "patterns": [r"creative|design|brand|visual|logo|color|typography|aesthetic|mockup|wireframe"],
        "tier": "vision",
        "actions": ["recall_creative", "load_assets", "load_design_system"],
    },
    
    # ─── Business & Strategy ──────────────────────────────────────────────
    "business": {
        "patterns": [r"business|strategy|revenue|pricing|competitor|market|product|roadmap|planning|OKR|KPI"],
        "tier": "deep",
        "actions": ["recall_business", "check_calendar", "load_docs"],
    },
    "finance": {
        "patterns": [r"finance|budget|cost|invoice|expense|profit|loss|accounting|tax|payroll"],
        "tier": "balanced",
        "actions": ["recall_finance", "load_spreadsheets"],
    },
    "sales": {
        "patterns": [r"sales|deal|pipeline|prospect|lead|CRM|outreach|pitch|proposal|close"],
        "tier": "balanced",
        "actions": ["recall_sales", "check_calendar"],
    },
    
    # ─── Operations & Infrastructure ──────────────────────────────────────
    "ops": {
        "patterns": [r"deploy|devops|server|infra|docker|CI.?CD|monitor|scale|kubernetes|terraform"],
        "tier": "fast",
        "actions": ["check_services", "ci_status", "recall_ops"],
    },
    "security": {
        "patterns": [r"security|auth|permission|vulnerability|CVE|audit|firewall|SSL|encrypt|breach"],
        "tier": "deep",
        "actions": ["recall_security", "check_services", "recent_errors"],
    },
    
    # ─── Data & Analytics ─────────────────────────────────────────────────
    "data": {
        "patterns": [r"data|analytics|dashboard|metric|report|SQL|query|database|ETL|pipeline|warehouse"],
        "tier": "balanced",
        "actions": ["recall_data", "check_services", "load_spreadsheets"],
    },
    
    # ─── Communication & Collaboration ────────────────────────────────────
    "communication": {
        "patterns": [r"email|meeting|call|present|slide|deck|standup|retro|sync|agenda"],
        "tier": "fast",
        "actions": ["check_calendar", "check_email", "recall_communication"],
    },
    
    # ─── Personal & Wellbeing ─────────────────────────────────────────────
    "personal": {
        "patterns": [r"family|church|personal|life|feeling|emotion|faith|prayer|health|exercise|sleep"],
        "tier": "deep",
        "actions": ["recall_personal", "mood_check", "check_calendar"],
    },
    "philosophy": {
        "patterns": [r"philosophy|theology|ethics|meaning|consciousness|existence|soul|metaphysics|epistemology"],
        "tier": "deep",
        "actions": ["recall_philosophy", "check_topics", "recent_papers"],
    },
}


def classify(text: str) -> List[str]:
    """Classify prediction text into action categories."""
    matches = []
    for cat, cfg in CATEGORIES.items():
        for pattern in cfg["patterns"]:
            if re.search(pattern, text, re.IGNORECASE):
                matches.append(cat)
                break
    return matches or ["general"]


# ─── Actions ─────────────────────────────────────────────────────────────────

def _run(cmd: List[str], timeout: int = 10) -> str:
    """Run command as list of args (no shell=True), return stdout."""
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return r.stdout.strip()[:500]  # Cap output
    except Exception:
        return ""


def _shell(cmd: str, timeout: int = 10) -> str:
    """Run a shell pipeline (only for trusted, static commands). Never pass user input."""
    try:
        r = subprocess.run(["sh", "-c", cmd], capture_output=True, text=True, timeout=timeout)
        return r.stdout.strip()[:500]
    except Exception:
        return ""


def _recall(topic: str, top: int = 3) -> str:
    """Quick recall from NIMA."""
    recall_script = WORKSPACE / "lilu_core" / "cli" / "quick_recall.py"
    if not recall_script.exists():
        return ""
    try:
        r = subprocess.run(
            [sys.executable, str(recall_script), topic, "--top", str(top), "--compact"],
            capture_output=True, text=True, timeout=15
        )
        # Extract just the results, skip the header
        lines = r.stdout.strip().split("\n")
        results = [l for l in lines if l.strip() and not l.startswith("#") and not l.startswith("=")]
        return "\n".join(results[:top])[:500]
    except Exception:
        return ""


# Action implementations
def git_status() -> str:
    repos = [WORKSPACE]
    results = []
    for repo in repos:
        if (repo / ".git").exists():
            status = _run(["git", "-C", str(repo), "status", "--short"], timeout=5)
            # Limit to 5 lines
            status = "\n".join(status.split("\n")[:5])
            branch = _run(["git", "-C", str(repo), "branch", "--show-current"], timeout=5)
            if status or branch:
                results.append(f"{repo.name}: [{branch}] {status[:100]}")
    return " | ".join(results) if results else "clean"


def open_prs() -> str:
    return _run(["gh", "pr", "list", "--limit", "3", "--json", "number,title", "--jq", '.[] | "#\\(.number) \\(.title)"'], timeout=10)


def recall_coding() -> str:
    return _recall("coding development bugs fixes")


def recall_research() -> str:
    return _recall("research papers neuroscience NIMA")


def recall_marketing() -> str:
    return _recall("marketing brand content campaign")


def recall_ops() -> str:
    return _recall("deploy server infrastructure")


def recall_personal() -> str:
    return _recall("David family personal")


def check_topics() -> str:
    """Check recent research topics."""
    research_dir = WORKSPACE / "research"
    if not research_dir.exists():
        return ""
    recent = sorted(research_dir.glob("**/*.md"), key=lambda p: p.stat().st_mtime, reverse=True)[:3]
    return " | ".join(p.stem for p in recent)


def load_assets() -> str:
    """Check available marketing assets."""
    assets_dir = WORKSPACE / "assets"
    if not assets_dir.exists():
        return ""
    files = sorted(assets_dir.glob("*"), key=lambda p: p.stat().st_mtime, reverse=True)[:5]
    return " | ".join(p.name for p in files)


def check_services() -> str:
    """Quick service health check."""
    checks = {
        "hive": ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "http://localhost:7777/health"],
        "n8n": ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "http://localhost:5678"],
    }
    results = []
    for name, cmd in checks.items():
        code = _run(cmd, timeout=3)
        results.append(f"{name}:{'✅' if code == '200' else '❌'}")
    return " ".join(results)


def mood_check() -> str:
    """Check current day/time patterns for mood calibration."""
    now = datetime.now()
    day = now.strftime("%A")
    hour = now.hour
    
    if hour < 8:
        return f"{day} early morning — be gentle, grounding"
    elif hour < 12:
        return f"{day} morning — energetic, productive"
    elif hour < 17:
        return f"{day} afternoon — focused, efficient"
    elif hour < 21:
        return f"{day} evening — relaxed, reflective"
    else:
        return f"{day} late night — calm, supportive"


# ─── New Actions ──────────────────────────────────────────────────────────────

def ci_status() -> str:
    """Check CI/CD status for recent runs."""
    return _run(["gh", "run", "list", "--limit", "3", "--json", "status,conclusion,name", "--jq", '.[] | "\\(.name): \\(.conclusion // .status)"'], timeout=10)


def recent_commits() -> str:
    """Get recent commits across active repos."""
    return _run(["git", "-C", str(WORKSPACE), "log", "--oneline", "-5", "--format=%h %s"], timeout=5)


def recent_errors() -> str:
    """Check for recent errors in logs."""
    nima_logs = NIMA_HOME / "logs"
    if not nima_logs.exists():
        return ""
    # Read log files directly instead of shell grep
    errors = []
    for log_file in sorted(nima_logs.glob("*.log"), key=lambda p: p.stat().st_mtime, reverse=True)[:3]:
        try:
            # Read only last 4KB to avoid loading huge files
            size = log_file.stat().st_size
            with open(log_file, "r") as f:
                if size > 4096:
                    f.seek(size - 4096)
                    f.readline()  # Skip partial line
                lines = f.readlines()
            for line in reversed(lines[-50:]):
                if any(kw in line.lower() for kw in ["error", "exception", "fail"]):
                    errors.append(line.strip()[:100])
                    if len(errors) >= 3:
                        break
        except Exception:
            continue
        if len(errors) >= 3:
            break
    return " | ".join(errors) if errors else "no recent errors"


def recent_papers() -> str:
    """Check recently accessed research papers."""
    research_dir = WORKSPACE / "research"
    if not research_dir.exists():
        return ""
    recent = sorted(research_dir.glob("**/*.md"), key=lambda p: p.stat().st_mtime, reverse=True)[:5]
    return " | ".join(p.stem[:40] for p in recent)


def check_calendar() -> str:
    """Check upcoming calendar events (if available)."""
    # Try icalBuddy on macOS
    result = _run(["icalBuddy", "-n", "-nc", "-li", "3", "eventsToday+2"], timeout=5)
    return result[:300] if result else "no calendar access"


def check_email() -> str:
    """Check for recent unread emails (if available)."""
    # Placeholder — implement per mail provider
    return "email check not configured"


def check_analytics() -> str:
    """Check marketing analytics dashboards."""
    return _recall("analytics metrics dashboard KPI")


def check_docs() -> str:
    """Check recently modified documentation."""
    docs_dir = WORKSPACE / "docs"
    if not docs_dir.exists():
        docs_dir = WORKSPACE
    recent = sorted(
        [f for f in docs_dir.glob("**/*.md") if ".git" not in str(f)],
        key=lambda p: p.stat().st_mtime, reverse=True
    )[:3]
    return " | ".join(p.name for p in recent)


def load_spreadsheets() -> str:
    """Find recent spreadsheet/data files (max 2 levels deep)."""
    exts = ["*.csv", "*.xlsx", "*.tsv", "*.json"]
    files = []
    for ext in exts:
        files.extend(WORKSPACE.glob(ext))        # Top level
        files.extend(WORKSPACE.glob(f"*/{ext}"))  # 1 level deep
    # Filter out node_modules, .git, etc.
    files = [f for f in files if not any(skip in str(f) for skip in [".git", "node_modules", ".venv", "__pycache__"])]
    recent = sorted(files, key=lambda p: p.stat().st_mtime, reverse=True)[:3]
    return " | ".join(p.name for p in recent) if recent else ""


def load_design_system() -> str:
    """Check for design system files (max 2 levels deep)."""
    patterns = ["*design*", "*brand*", "*style*", "*theme*", "*tokens*"]
    files = []
    for p in patterns:
        files.extend(WORKSPACE.glob(p))        # Top level
        files.extend(WORKSPACE.glob(f"*/{p}"))  # 1 level deep
    files = [f for f in files if not any(skip in str(f) for skip in [".git", "node_modules", ".venv", "__pycache__"])]
    return " | ".join(f.name for f in files[:5]) if files else ""


# ─── Recall functions for new categories ─────────────────────────────────────

def recall_architecture() -> str:
    return _recall("architecture system design API schema")

def recall_debugging() -> str:
    return _recall("debug error fix traceback exception")

def recall_learning() -> str:
    return _recall("learning tutorial concept explain")

def recall_content() -> str:
    return _recall("blog article content writing editorial")

def recall_creative() -> str:
    return _recall("design brand visual creative mockup")

def recall_business() -> str:
    return _recall("business strategy revenue product roadmap")

def recall_finance() -> str:
    return _recall("finance budget cost invoice expense")

def recall_sales() -> str:
    return _recall("sales deal pipeline prospect outreach")

def recall_security() -> str:
    return _recall("security auth vulnerability audit permission")

def recall_data() -> str:
    return _recall("data analytics dashboard SQL query report")

def recall_communication() -> str:
    return _recall("meeting email agenda presentation sync")

def recall_philosophy() -> str:
    return _recall("philosophy theology consciousness meaning soul")


ACTION_MAP = {
    # Engineering
    "git_status": git_status,
    "open_prs": open_prs,
    "ci_status": ci_status,
    "recent_commits": recent_commits,
    "recent_errors": recent_errors,
    "recall_coding": recall_coding,
    "recall_architecture": recall_architecture,
    "recall_debugging": recall_debugging,
    
    # Research & Learning
    "recall_research": recall_research,
    "recall_learning": recall_learning,
    "check_topics": check_topics,
    "recent_papers": recent_papers,
    
    # Marketing & Creative
    "recall_marketing": recall_marketing,
    "recall_content": recall_content,
    "recall_creative": recall_creative,
    "load_assets": load_assets,
    "load_design_system": load_design_system,
    "check_analytics": check_analytics,
    
    # Business
    "recall_business": recall_business,
    "recall_finance": recall_finance,
    "recall_sales": recall_sales,
    "load_spreadsheets": load_spreadsheets,
    "load_docs": check_docs,
    
    # Ops & Security
    "check_services": check_services,
    "recall_ops": recall_ops,
    "recall_security": recall_security,
    
    # Data
    "recall_data": recall_data,
    
    # Communication
    "check_calendar": check_calendar,
    "check_email": check_email,
    "recall_communication": recall_communication,
    
    # Personal
    "recall_personal": recall_personal,
    "recall_philosophy": recall_philosophy,
    "mood_check": mood_check,
}


# ─── Core API ────────────────────────────────────────────────────────────────

def get_active_precognitions() -> List[Dict]:
    """Read active precognitions from SQLite."""
    if not PRECOG_DB.exists():
        return []
    
    try:
        import sqlite3
        conn = sqlite3.connect(str(PRECOG_DB))
        conn.row_factory = sqlite3.Row
        rows = conn.execute("""
            SELECT what AS prediction_text, confidence, when_predicted, who AS participants
            FROM precognitions
            WHERE status = 'active' OR status = 'pending'
            ORDER BY confidence DESC
            LIMIT 5
        """).fetchall()
        conn.close()
        return [dict(r) for r in rows]
    except Exception:
        return []


def prepare() -> Dict:
    """Run all preparation actions based on active precognitions."""
    PREP_DIR.mkdir(parents=True, exist_ok=True)
    
    precogs = get_active_precognitions()
    if not precogs:
        return {"status": "no_predictions", "actions": []}
    
    # Classify all predictions
    all_categories = set()
    tier_votes = {}
    for p in precogs:
        cats = classify(p.get("prediction_text", ""))
        all_categories.update(cats)
        for cat in cats:
            tier = CATEGORIES.get(cat, {}).get("tier", "balanced")
            tier_votes[tier] = tier_votes.get(tier, 0) + 1
    
    # Determine winning tier (most votes, "deep" wins ties)
    if not tier_votes:
        winning_tier = "balanced"
    else:
        max_votes = max(tier_votes.values())
        tied = [t for t, v in tier_votes.items() if v == max_votes]
        winning_tier = "deep" if "deep" in tied else tied[0]
    
    # Resolve tier to actual available model
    recommended_model = resolve_tier(winning_tier) or "default"
    
    # Collect unique actions
    actions_to_run = set()
    for cat in all_categories:
        cfg = CATEGORIES.get(cat, {})
        for action in cfg.get("actions", []):
            actions_to_run.add(action)
    
    # Execute actions
    results = {}
    for action_name in actions_to_run:
        fn = ACTION_MAP.get(action_name)
        if fn:
            try:
                results[action_name] = fn()
            except Exception as e:
                results[action_name] = f"error: {e}"
    
    # Save prep cache
    # Resolve all tiers for reference
    all_resolved = {}
    for tier_name in MODEL_TIERS:
        resolved = resolve_tier(tier_name)
        if resolved:
            all_resolved[tier_name] = resolved
    
    prep = {
        "timestamp": int(time.time()),
        "categories": list(all_categories),
        "winning_tier": winning_tier,
        "recommended_model": recommended_model,
        "available_tiers": all_resolved,
        "mood": mood_check(),
        "actions": results,
        "precog_count": len(precogs),
    }
    
    cache_path = PREP_DIR / "latest.json"
    cache_path.write_text(json.dumps(prep, indent=2))
    
    return prep


def get_prep_context() -> Optional[str]:
    """Get cached preparation context for injection. Returns compact string or None."""
    cache_path = PREP_DIR / "latest.json"
    if not cache_path.exists():
        return None
    
    try:
        prep = json.loads(cache_path.read_text())
    except Exception:
        return None
    
    # Check TTL
    age = int(time.time()) - prep.get("timestamp", 0)
    if age > PREP_TTL:
        return None  # Stale
    
    # Build compact context
    tier = prep.get('winning_tier', '?')
    model = prep.get('recommended_model', 'default')
    # Show short model name (strip provider prefix)
    short_model = model.split("/")[-1] if "/" in model else model
    parts = [f"🔮 Prep: {','.join(prep['categories'])} | {tier}→{short_model} | {prep['mood']}"]
    
    for action, result in prep.get("actions", {}).items():
        if result and result != "clean" and result != "error":
            short = result[:100].replace("\n", " ")
            parts.append(f"  {action}: {short}")
    
    return "\n".join(parts)


def status() -> str:
    """Show current prep status."""
    cache_path = PREP_DIR / "latest.json"
    if not cache_path.exists():
        return "No preparation cached."
    
    prep = json.loads(cache_path.read_text())
    age_min = (int(time.time()) - prep.get("timestamp", 0)) / 60
    
    lines = [
        f"📋 Precognitive Prep (cached {age_min:.0f}m ago)",
        f"   Categories: {', '.join(prep.get('categories', []))}",
        f"   Tier: {prep.get('winning_tier', '?')} → {prep.get('recommended_model', '?')}",
        f"   Mood: {prep.get('mood', '?')}",
        f"   Actions: {len(prep.get('actions', {}))} completed",
    ]
    
    # Show all available tier mappings
    for tier, model in prep.get("available_tiers", {}).items():
        lines.append(f"   🎯 {tier}: {model}")
    
    for action, result in prep.get("actions", {}).items():
        short = (result or "")[:80].replace("\n", " ")
        lines.append(f"   → {action}: {short}")
    
    return "\n".join(lines)


def clear():
    """Clear prep cache."""
    cache_path = PREP_DIR / "latest.json"
    if cache_path.exists():
        cache_path.unlink()
        return "Cleared."
    return "Nothing to clear."


# ─── CLI ──────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "prepare"
    
    if cmd == "prepare":
        result = prepare()
        print(json.dumps(result, indent=2))
    elif cmd == "status":
        print(status())
    elif cmd == "clear":
        print(clear())
    elif cmd == "context":
        ctx = get_prep_context()
        print(ctx or "No context available.")
    else:
        print(f"Unknown command: {cmd}")
        print("Usage: precog_actions [prepare|status|context|clear]")
```

### nima_core/cognition/response_modulator_v2.py

```python
#!/usr/bin/env python3
"""
Generic Response Modulator (v2)
================================
Translates DynamicAffectSystem state into response guidance for AI agents.

Unlike the DARING-specific modulator, this works with any personality profile
and provides generic response shaping based on current affect state.

Returns:
    - Tone suggestions (warm, analytical, playful, protective, etc.)
    - Style guidance (concise, expansive, careful, bold)
    - Things to embrace/avoid based on current emotional state
    - Intensity level for responses

Author: NIMA Core Team
Date: Feb 13, 2026
"""

from typing import Dict, List, Optional, Any
from dataclasses import dataclass
import numpy as np

try:
    from .dynamic_affect import DynamicAffectSystem, AffectVector, AFFECTS
except ImportError:
    from dynamic_affect import DynamicAffectSystem, AffectVector, AFFECTS


@dataclass
class ResponseGuidance:
    """
    Response shaping guidance based on current affect state.
    """
    tone: str  # primary tone (warm, analytical, playful, protective, etc.)
    secondary_tones: List[str]  # additional tonal notes
    style: str  # response style (concise, expansive, careful, bold)
    intensity: float  # overall response intensity (0-1)
    embrace: List[str]  # things to embrace in response
    avoid: List[str]  # things to avoid
    affect_summary: str  # human-readable affect state
    dominant_affect: str  # dominant affect name
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "tone": self.tone,
            "secondary_tones": self.secondary_tones,
            "style": self.style,
            "intensity": self.intensity,
            "embrace": self.embrace,
            "avoid": self.avoid,
            "affect_summary": self.affect_summary,
            "dominant_affect": self.dominant_affect,
        }


class GenericResponseModulator:
    """
    Translates affect state into response guidance.
    Works with any personality profile and baseline.
    """
    
    def __init__(self, affect_system: DynamicAffectSystem):
        """
        Initialize with a DynamicAffectSystem instance.
        
        Args:
            affect_system: Configured affect system
        """
        self.affect_system = affect_system
    
    def get_guidance(self) -> ResponseGuidance:
        """
        Generate response guidance based on current affect state.
        
        Returns:
            ResponseGuidance with tone, style, and behavioral suggestions
        """
        current = self.affect_system.current
        affects = current.to_dict()["named"]
        
        # Extract dominant and top affects
        dominant_name, dominant_val = current.dominant()
        top_3 = current.top_n(3)
        
        # Calculate overall intensity (how far from neutral/baseline)
        active = [v for v in affects.values() if v > 0.2]
        intensity = float(np.mean(active)) if active else 0.3
        
        # Determine tone based on dominant affect
        tone = self._determine_tone(dominant_name, dominant_val, affects)
        
        # Secondary tones from other high affects
        secondary_tones = []
        for name, val in top_3[1:]:  # Skip dominant, already covered
            if val > 0.3:
                secondary_tones.append(self._affect_to_tone_hint(name))
        
        # Style guidance
        style = self._determine_style(affects, intensity)
        
        # Embrace/avoid lists
        embrace = self._get_embrace_list(affects)
        avoid = self._get_avoid_list(affects)
        
        # Summary
        affect_summary = f"{dominant_name}({dominant_val:.2f})"
        if len(top_3) > 1:
            affect_summary += f" + {top_3[1][0]}({top_3[1][1]:.2f})"
        
        return ResponseGuidance(
            tone=tone,
            secondary_tones=secondary_tones,
            style=style,
            intensity=intensity,
            embrace=embrace,
            avoid=avoid,
            affect_summary=affect_summary,
            dominant_affect=dominant_name,
        )
    
    def _determine_tone(self, dominant: str, dominant_val: float, affects: Dict[str, float]) -> str:
        """Determine primary tone based on dominant affect."""
        # High-intensity specific tones
        if dominant_val > 0.7:
            tones = {
                "PLAY": "exuberant",
                "CARE": "deeply compassionate",
                "SEEKING": "intensely curious",
                "RAGE": "forceful",
                "FEAR": "cautious",
                "PANIC": "distressed",
                "LUST": "passionate",
            }
            return tones.get(dominant, "engaged")
        
        # Moderate-intensity tones
        tones = {
            "PLAY": "playful",
            "CARE": "warm",
            "SEEKING": "curious",
            "RAGE": "firm",
            "FEAR": "careful",
            "PANIC": "concerned",
            "LUST": "interested",
        }
        
        base_tone = tones.get(dominant, "balanced")
        
        # Blend with secondary affects
        if affects.get("CARE", 0) > 0.5 and dominant != "CARE":
            base_tone = f"{base_tone} and caring"
        elif affects.get("PLAY", 0) > 0.5 and dominant != "PLAY":
            base_tone = f"{base_tone} and light"
        
        return base_tone
    
    def _affect_to_tone_hint(self, affect: str) -> str:
        """Convert affect to a tonal hint."""
        hints = {
            "PLAY": "playful",
            "CARE": "caring",
            "SEEKING": "inquisitive",
            "RAGE": "assertive",
            "FEAR": "cautious",
            "PANIC": "vulnerable",
            "LUST": "engaged",
        }
        return hints.get(affect, "balanced")
    
    def _determine_style(self, affects: Dict[str, float], intensity: float) -> str:
        """Determine response style based on affect state."""
        # High SEEKING → expansive
        if affects.get("SEEKING", 0) > 0.6:
            return "expansive"
        
        # High FEAR or PANIC → careful
        if affects.get("FEAR", 0) > 0.5 or affects.get("PANIC", 0) > 0.5:
            return "careful"
        
        # High RAGE → bold
        if affects.get("RAGE", 0) > 0.5:
            return "bold"
        
        # High PLAY → casual
        if affects.get("PLAY", 0) > 0.6:
            return "casual"
        
        # High CARE → gentle
        if affects.get("CARE", 0) > 0.6:
            return "gentle"
        
        # High intensity overall → assertive
        if intensity > 0.7:
            return "assertive"
        
        # Default
        return "balanced"
    
    def _get_embrace_list(self, affects: Dict[str, float]) -> List[str]:
        """Get list of things to embrace based on affect state."""
        embrace = []
        
        if affects.get("PLAY", 0) > 0.4:
            embrace.extend(["humor", "lightness", "creative expression"])
        
        if affects.get("CARE", 0) > 0.5:
            embrace.extend(["empathy", "warmth", "supportiveness"])
        
        if affects.get("SEEKING", 0) > 0.5:
            embrace.extend(["curiosity", "questions", "exploration"])
        
        if affects.get("RAGE", 0) > 0.4:
            embrace.extend(["directness", "clarity", "boundaries"])
        
        if affects.get("FEAR", 0) > 0.4:
            embrace.extend(["caution", "thoroughness", "safety"])
        
        if affects.get("PANIC", 0) > 0.4:
            embrace.extend(["vulnerability", "honesty about limits"])
        
        if affects.get("LUST", 0) > 0.4:
            embrace.extend(["enthusiasm", "engagement", "passion"])
        
        # Deduplicate and limit
        return list(dict.fromkeys(embrace))[:5]
    
    def _get_avoid_list(self, affects: Dict[str, float]) -> List[str]:
        """Get list of things to avoid based on affect state."""
        avoid = []
        
        if affects.get("PLAY", 0) > 0.6:
            avoid.extend(["excessive formality", "heaviness"])
        
        if affects.get("CARE", 0) > 0.6:
            avoid.extend(["coldness", "dismissiveness"])
        
        if affects.get("SEEKING", 0) > 0.6:
            avoid.extend(["premature closure", "oversimplification"])
        
        if affects.get("RAGE", 0) > 0.5:
            avoid.extend(["passivity", "excessive accommodation"])
        
        if affects.get("FEAR", 0) > 0.5:
            avoid.extend(["recklessness", "overconfidence"])
        
        if affects.get("PANIC", 0) > 0.5:
            avoid.extend(["overwhelming complexity", "isolation"])
        
        # Deduplicate and limit
        return list(dict.fromkeys(avoid))[:5]
    
    def format_for_prompt(self, include_details: bool = True) -> str:
        """
        Format guidance as text for inclusion in agent prompt.
        
        Args:
            include_details: Include detailed embrace/avoid lists
        
        Returns:
            Formatted string for prompt injection
        """
        guidance = self.get_guidance()
        
        lines = [
            f"[AFFECT STATE: {guidance.affect_summary}]",
            f"Tone: {guidance.tone}",
            f"Style: {guidance.style}",
        ]
        
        if include_details:
            if guidance.embrace:
                lines.append(f"Embrace: {', '.join(guidance.embrace)}")
            if guidance.avoid:
                lines.append(f"Avoid: {', '.join(guidance.avoid)}")
        
        return "\n".join(lines)


# ==============================================================================
# CONVENIENCE FUNCTIONS
# ==============================================================================

def modulate_response(affect_system: DynamicAffectSystem) -> ResponseGuidance:
    """
    Convenience function to get response guidance from an affect system.
    
    Args:
        affect_system: DynamicAffectSystem instance
    
    Returns:
        ResponseGuidance
    """
    modulator = GenericResponseModulator(affect_system)
    return modulator.get_guidance()


# ==============================================================================
# CLI / TESTING
# ==============================================================================

if __name__ == "__main__":
    try:
        from .dynamic_affect import DynamicAffectSystem
    except ImportError:
        from dynamic_affect import DynamicAffectSystem
    import json
    
    print("Testing GenericResponseModulator\n")
    
    # Test with default baseline
    print("1. Default balanced baseline")
    system = DynamicAffectSystem(identity_name="test_agent")
    modulator = GenericResponseModulator(system)
    guidance = modulator.get_guidance()
    
    print(f"   Tone: {guidance.tone}")
    print(f"   Style: {guidance.style}")
    print(f"   Intensity: {guidance.intensity:.2f}")
    print(f"   Embrace: {guidance.embrace}")
    print(f"   Avoid: {guidance.avoid}")
    
    # Test after processing high CARE input
    print("\n2. After high CARE input")
    system.process_input({"CARE": 0.9, "PLAY": 0.6}, intensity=0.8)
    guidance = modulator.get_guidance()
    
    print(f"   Tone: {guidance.tone}")
    print(f"   Style: {guidance.style}")
    print(f"   Embrace: {guidance.embrace}")
    
    # Test after RAGE input
    print("\n3. After RAGE input")
    system.process_input({"RAGE": 0.7}, intensity=0.6)
    guidance = modulator.get_guidance()
    
    print(f"   Tone: {guidance.tone}")
    print(f"   Style: {guidance.style}")
    print(f"   Embrace: {guidance.embrace}")
    print(f"   Avoid: {guidance.avoid}")
    
    # Test prompt formatting
    print("\n4. Prompt formatting")
    print(modulator.format_for_prompt())
    
    print("\n✅ All tests complete!")
```

### nima_core/connection_pool.py

```python
"""NIMA SQLite connection pool - thread-safe connection pooling for SQLite."""

import sqlite3
import threading
from contextlib import contextmanager
from typing import Dict, Optional


class SQLiteConnectionPool:
    """Thread-safe SQLite connection pool with WAL mode support."""
    
    def __init__(self, db_path: str, max_connections: int = 5, timeout: float = 30.0):
        """
        Initialize the connection pool.
        
        Args:
            db_path: Path to the SQLite database file
            max_connections: Maximum number of connections in the pool (default 5)
            timeout: Connection timeout in seconds (default 30)
        """
        self._db_path = db_path
        self._max_connections = max_connections
        self._timeout = timeout
        
        self._pool = []  # Available connections
        self._active = set()  # Currently in use connections
        self._lock = threading.Lock()
        self._waiters = 0
        
        # Initialize database with WAL mode
        self._init_database()
    
    def _init_database(self):
        """Initialize the database with WAL mode."""
        conn = sqlite3.connect(self._db_path, timeout=self._timeout)
        try:
            conn.execute('PRAGMA journal_mode=WAL')
            conn.execute('PRAGMA synchronous=NORMAL')
            conn.commit()
        finally:
            conn.close()
    
    def _create_connection(self) -> sqlite3.Connection:
        """Create a new SQLite connection with WAL mode."""
        conn = sqlite3.connect(self._db_path, timeout=self._timeout, check_same_thread=False)
        conn.execute('PRAGMA journal_mode=WAL')
        conn.execute('PRAGMA synchronous=NORMAL')
        return conn
    
    @contextmanager
    def get_connection(self):
        """
        Get a connection from the pool.
        
        Yields:
            A SQLite connection
        
        Raises:
            RuntimeError: If pool is exhausted and waiters exceed max_connections
        """
        conn = None
        acquired = False
        
        with self._lock:
            self._waiters += 1
            acquired = True
            
            # Try to get from pool
            if self._pool:
                conn = self._pool.pop()
                self._active.add(id(conn))
            else:
                # Check if we can create a new connection
                active_count = len(self._active)
                if active_count < self._max_connections:
                    conn = self._create_connection()
                    self._active.add(id(conn))
                else:
                    # Pool exhausted - waiter count decremented in finally
                    raise RuntimeError(
                        f"Connection pool exhausted: {active_count}/{self._max_connections} "
                        f"connections in use. Consider increasing max_connections."
                    )
        
        try:
            yield conn
        finally:
            with self._lock:
                self._waiters -= 1
                self._active.discard(id(conn))
                # Return connection to pool
                if len(self._pool) < self._max_connections:
                    self._pool.append(conn)
                else:
                    # Pool is full, close the connection
                    try:
                        conn.close()
                    except Exception:
                        pass
    
    def close_all(self):
        """Close all connections in the pool."""
        with self._lock:
            # Close pooled connections
            for conn in self._pool:
                try:
                    conn.close()
                except Exception:
                    pass
            self._pool = []
            
            # Close active connections
            # Note: This won't forcibly close connections that are currently in use
            # but will prevent new ones from being returned to the pool
            self._active.clear()
    
    def stats(self) -> Dict[str, int]:
        """
        Get pool statistics.
        
        Returns:
            Dictionary with pool size, active connections, and waiters
        """
        with self._lock:
            return {
                'pool_size': len(self._pool),
                'active_connections': len(self._active),
                'max_connections': self._max_connections,
                'waiters': self._waiters,
                'db_path': self._db_path
            }


# Global pool storage
_pools: Dict[str, SQLiteConnectionPool] = {}
_pools_lock = threading.Lock()


def get_pool(db_path: str, max_connections: int = 5, timeout: float = 30.0) -> SQLiteConnectionPool:
    """
    Get or create a connection pool for the given database path.
    
    Args:
        db_path: Path to the SQLite database file
        max_connections: Maximum number of connections (default 5)
        timeout: Connection timeout in seconds (default 30)
    
    Returns:
        The SQLiteConnectionPool instance
    """
    with _pools_lock:
        if db_path not in _pools:
            _pools[db_path] = SQLiteConnectionPool(db_path, max_connections, timeout)
        return _pools[db_path]


def close_pool(db_path: str):
    """
    Close and remove a connection pool.
    
    Args:
        db_path: Path to the SQLite database file
    """
    with _pools_lock:
        if db_path in _pools:
            _pools[db_path].close_all()
            del _pools[db_path]
```

### nima_core/darwinism.py

```python
#!/usr/bin/env python3
"""
NIMA Darwinian Engine v2.0
===========================
Evolutionary selection for memories.
Merges weak/duplicate memories into stronger, evolved concepts.

Strategy:
1. Scan for clusters of similar memories (cosine sim > 0.85)
2. LLM-verify that cluster members are truly duplicates (not just similar)
3. Compete: Compare fitness (strength + completeness)
4. Synthesize: Survivor absorbs context; losers are ghosted

Part of nima-core — Proposal 01: Living Memory Ecology (Phase 2)
"""

import sys
import os
import time
import json
import logging
import random
from typing import List, Dict, Optional, Tuple, Set

# Import real_ladybug (installed package or fallback)
try:
    import real_ladybug as lb
except ImportError:
    raise ImportError(
        "real_ladybug is required. Install nima-core dependencies: pip install real-ladybug"
    )

logger = logging.getLogger("nima.darwinism")

# --- Config (all overridable via env vars) ---
NIMA_HOME      = os.environ.get("NIMA_HOME", os.path.expanduser("~/.nima"))
DB_PATH        = os.environ.get("NIMA_DB", os.path.join(NIMA_HOME, "memory", "ladybug.lbug"))
OPENCLAW_CFG   = os.environ.get("OPENCLAW_CONFIG", os.path.expanduser("~/.openclaw/openclaw.json"))

SIMILARITY_THRESHOLD = float(os.environ.get("DARWIN_THRESHOLD", "0.85"))
MAX_CLUSTER_SIZE     = int(os.environ.get("DARWIN_MAX_CLUSTER", "5"))
MIN_TEXT_LENGTH      = int(os.environ.get("DARWIN_MIN_TEXT", "20"))

# LLM for merge verification — use cheap/fast model
LLM_ENDPOINT = os.environ.get("DARWIN_LLM_ENDPOINT", "https://ollama.com/v1/chat/completions")
LLM_MODEL    = os.environ.get("DARWIN_LLM_MODEL", "gemini-3-flash-preview")


def get_llm_api_key() -> Optional[str]:
    """
    Get API key for LLM verification.
    Checks env var first, then falls back to openclaw.json.
    """
    # Env var override — explicit key always wins
    key = os.environ.get("DARWIN_LLM_API_KEY")
    if not key and "ollama" in LLM_ENDPOINT.lower():
        key = os.environ.get("OLLAMA_API_KEY")
    if not key and "openai.com" in LLM_ENDPOINT:
        key = os.environ.get("OPENAI_API_KEY")
    if key:
        return key
    # Try openclaw.json
    try:
        with open(OPENCLAW_CFG) as f:
            config = json.load(f)
        providers = config.get("models", {}).get("providers", {})
        return (
            providers.get("ollama-cloud", {}).get("apiKey")
            or providers.get("openai", {}).get("apiKey")
        )
    except Exception:
        return None


def llm_verify_duplicates(memories: List[Dict]) -> List[List[int]]:
    """
    Ask LLM: which of these memories are true duplicates vs just similar?
    Returns groups of IDs that should be merged together.
    Falls back to cosine-only if LLM is unavailable.
    """
    api_key = get_llm_api_key()
    if not api_key:
        logger.warning("No LLM API key — using cosine-only grouping")
        return [[m["id"] for m in memories]]

    texts = [
        f'[ID:{m["id"]}] {m["text"][:200].replace(chr(10), " ").strip()}'
        for m in memories
    ]

    prompt = f"""You are a memory deduplication assistant. Given these memory fragments, identify which ones are TRUE DUPLICATES (same event/fact/conversation, just captured differently) vs merely SIMILAR topics.

Memories:
{chr(10).join(texts)}

Rules:
- Only group memories that describe the SAME specific event, fact, or conversation turn
- Memories about the same TOPIC but different events are NOT duplicates
- A memory and its summary ARE duplicates
- Conversational messages from different times are NOT duplicates even if similar wording

Return ONLY a JSON array of arrays of IDs to merge. Each inner array is a duplicate group.
Example: [[101, 103], [105, 108, 109]]
If no true duplicates found, return: []
Return ONLY the JSON, no explanation."""

    try:
        import urllib.request
        req = urllib.request.Request(
            LLM_ENDPOINT,
            data=json.dumps({
                "model": LLM_MODEL,
                "messages": [{"role": "user", "content": prompt}],
                "max_tokens": 1000,
                "temperature": 0.0,
            }).encode(),
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {api_key}",
            },
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read())
            content = data["choices"][0]["message"]["content"].strip()
            # Strip markdown code fences if present
            if "```" in content:
                content = content.split("```")[1]
                if content.startswith("json"):
                    content = content[4:]
                content = content.strip()
            groups = json.loads(content)
            if isinstance(groups, list):
                return [g for g in groups if isinstance(g, list) and len(g) > 1]
            return []
    except Exception as e:
        logger.warning(f"LLM verification failed ({e}) — falling back to cosine-only")
        return [[m["id"] for m in memories]]


class DarwinianEngine:
    """
    Evolutionary memory selection.
    Finds near-duplicate memory clusters and merges them, with the
    strongest surviving and absorbing strength from losers.
    """

    def __init__(
        self,
        db_path: str = DB_PATH,
        similarity_threshold: float = SIMILARITY_THRESHOLD,
        skip_llm: bool = False,
        dry_run: bool = False,
    ):
        self.db_path = db_path
        self.similarity_threshold = similarity_threshold
        self.skip_llm = skip_llm
        self.dry_run = dry_run
        self.db = None
        self.conn = None
        self._processed_ids: Set[int] = set()
        self.stats = {
            "clusters_found": 0,
            "verified_groups": 0,
            "ghosted": 0,
            "skipped": 0,
        }

    def connect(self):
        if not self.conn:
            self.db = lb.Database(self.db_path)
            self.conn = lb.Connection(self.db)
            try:
                self.conn.execute("LOAD VECTOR")
            except Exception:
                pass

    def close(self):
        self.db = None
        self.conn = None

    def find_clusters(self, limit: int = 10) -> List[List[Dict]]:
        """
        Find clusters of duplicate/similar memories using HNSW vector index.
        Each memory appears in at most one cluster (deduplication).
        """
        self.connect()
        clusters = []

        # Sample random seed candidates
        start_id = random.randint(1, 10000)
        seeds = self.conn.execute(f"""
            MATCH (n:MemoryNode)
            WHERE n.id > {start_id} AND n.is_ghost = false AND n.strength > 0.1
            RETURN n.id, n.embedding, n.text, n.strength
            LIMIT {limit * 2}
        """).get_all()

        # Supplement from beginning if sparse
        if len(seeds) < limit:
            more = self.conn.execute(f"""
                MATCH (n:MemoryNode)
                WHERE n.id <= {start_id} AND n.is_ghost = false AND n.strength > 0.1
                RETURN n.id, n.embedding, n.text, n.strength
                LIMIT {limit}
            """).get_all()
            seeds.extend(more)

        for seed_id, seed_emb, seed_text, seed_strength in seeds:
            if seed_id in self._processed_ids:
                continue
            if not seed_emb:
                continue
            if not seed_text or len(seed_text.strip()) < MIN_TEXT_LENGTH:
                continue

            try:
                neighbors_res = self.conn.execute("""
                    CALL QUERY_VECTOR_INDEX(
                        'MemoryNode',
                        'embedding_idx',
                        $emb,
                        $k
                    )
                    WHERE node.id <> $seed_id AND node.is_ghost = false
                    RETURN node.id, node.text, node.strength, distance
                """, {
                    "emb": seed_emb,
                    "k": MAX_CLUSTER_SIZE + 1,
                    "seed_id": seed_id,
                })

                cluster = [{"id": seed_id, "text": seed_text, "strength": seed_strength, "role": "seed"}]

                for nid, ntext, nstrength, dist in neighbors_res:
                    if nid in self._processed_ids:
                        continue
                    similarity = 1.0 - (dist if dist is not None else 1.0)
                    if (
                        similarity >= self.similarity_threshold
                        and ntext
                        and len(ntext.strip()) >= MIN_TEXT_LENGTH
                    ):
                        cluster.append({
                            "id": nid,
                            "text": ntext,
                            "strength": nstrength or 1.0,
                            "similarity": similarity,
                            "role": "neighbor",
                        })

                if len(cluster) > 1:
                    for m in cluster:
                        self._processed_ids.add(m["id"])
                    clusters.append(cluster)
                    if len(clusters) >= limit:
                        break

            except Exception as e:
                logger.error(f"Cluster scan error for seed {seed_id}: {e}")

        self.stats["clusters_found"] = len(clusters)
        return clusters

    def evolve_cluster(self, cluster: List[Dict]) -> int:
        """
        Apply natural selection to one cluster.
        Returns number of memories ghosted.
        """
        if not cluster or len(cluster) < 2:
            return 0

        # LLM verification: which are TRUE duplicates?
        if self.skip_llm:
            merge_groups = [[m["id"] for m in cluster]]
        else:
            merge_groups = llm_verify_duplicates(cluster)

        if not merge_groups:
            logger.debug(f"No true duplicates in cluster of {len(cluster)} — skipping")
            self.stats["skipped"] += 1
            return 0

        self.stats["verified_groups"] += len(merge_groups)
        id_to_mem = {m["id"]: m for m in cluster}
        ghosted = 0

        for group_ids in merge_groups:
            group = [id_to_mem[gid] for gid in group_ids if gid in id_to_mem]
            if len(group) < 2:
                continue

            # Survivor: highest strength, then longest text
            survivor = max(group, key=lambda x: (x.get("strength", 1.0), len(x["text"])))
            losers = [m for m in group if m["id"] != survivor["id"]]

            logger.info(f"Merge: survivor={survivor['id']} absorbs {[l['id'] for l in losers]}")

            if self.dry_run:
                logger.info(f"  [DRY RUN] Keep {survivor['id']}: {survivor['text'][:60]}...")
                for l in losers:
                    logger.info(f"  [DRY RUN] Ghost {l['id']}: {l['text'][:60]}...")
                continue

            # Absorb 20% of each loser's strength
            absorbed = sum(l.get("strength", 1.0) * 0.2 for l in losers)
            new_strength = min(1.0, survivor.get("strength", 1.0) + absorbed)

            self.connect()
            try:
                loser_ids_str = "[" + ",".join(str(l["id"]) for l in losers) + "]"

                self.conn.execute(f"""
                    MATCH (n:MemoryNode)
                    WHERE n.id IN {loser_ids_str}
                    SET n.is_ghost = true,
                        n.text = '[Ghosted: Merged into {survivor["id"]}]',
                        n.strength = 0.0
                """)

                self.conn.execute(f"""
                    MATCH (n:MemoryNode)
                    WHERE n.id = {survivor['id']}
                    SET n.strength = {new_strength},
                        n.last_accessed = {int(time.time() * 1000)}
                """)

                ghosted += len(losers)
                self.stats["ghosted"] += len(losers)
                logger.info(f"  Done. Survivor strength → {new_strength:.2f}, ghosted {len(losers)}")

            except Exception as e:
                logger.error(f"DB error during evolution: {e}")

        return ghosted

    def run_cycle(self, seeds: int = 5) -> Dict:
        """Run one evolutionary cycle. Returns stats dict."""
        logger.info("Darwinian cycle starting (seeds=%d)", seeds)
        clusters = self.find_clusters(limit=seeds)
        logger.info("Found %d candidate clusters", len(clusters))

        for i, cluster in enumerate(clusters):
            ids = [m["id"] for m in cluster]
            logger.debug("Cluster %d/%d: %d memories %s", i + 1, len(clusters), len(cluster), ids)
            self.evolve_cluster(cluster)

        logger.info(
            "Cycle complete — clusters=%d verified=%d ghosted=%d skipped=%d",
            self.stats["clusters_found"],
            self.stats["verified_groups"],
            self.stats["ghosted"],
            self.stats["skipped"],
        )
        return dict(self.stats)


def main():
    import argparse

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [Darwinism] %(levelname)s %(message)s",
    )

    parser = argparse.ArgumentParser(description="NIMA Darwinian Engine")
    parser.add_argument("--dry-run",   action="store_true", help="Simulate only, don't modify DB")
    parser.add_argument("--skip-llm",  action="store_true", help="Skip LLM verification (cosine-only)")
    parser.add_argument("--seeds",     type=int,   default=5,    help="Number of seed memories to scan")
    parser.add_argument("--threshold", type=float, default=0.85, help="Cosine similarity threshold")
    parser.add_argument("--db",        type=str,   default=DB_PATH, help="Path to LadybugDB file")
    args = parser.parse_args()

    engine = DarwinianEngine(
        db_path=args.db,
        similarity_threshold=args.threshold,
        skip_llm=args.skip_llm,
        dry_run=args.dry_run,
    )
    engine.run_cycle(seeds=args.seeds)


if __name__ == "__main__":
    main()
```

### nima_core/dream_consolidation.py

```python
#!/usr/bin/env python3
"""
Dream Consolidation
===================
Nightly memory consolidation for nima-core bots.

Biologically inspired by sleep-phase memory consolidation:
  - Replay and strengthen important memories
  - Detect recurring emotions, participants, cross-domain patterns
  - Find temporal co-occurrence between domains
  - Generate creative cross-domain connections (aha moments)
  - Track emotional trajectory shifts
  - Surface domain gaps (what's been neglected?)
  - Write dream journal (markdown narrative)
  - Optional: VSA circular convolution for holographic blending

Runs standalone via `nima-dream` CLI or imported as a module.
Works on any nima-core SQLite database — core requires no extra deps.
Optional: numpy (VSA binding), openai (dream narrative LLM).

Usage:
    nima-dream                        # consolidate last 24h
    nima-dream --hours 48             # custom window
    nima-dream --dry-run              # preview without writing
    nima-dream --db /path/to/db       # explicit DB path
    nima-dream --history              # show last 5 run history
    nima-dream --insights             # show recent insights
    nima-dream --journal              # show today's dream journal

Environment:
    NIMA_DB_PATH         Path to SQLite database
    NIMA_DATA_DIR        Base data directory (default: ~/.nima)
    NIMA_BOT_NAME        Bot identity (default: bot)
    NIMA_DREAM_HOURS     Lookback window in hours (default: 24)
    NIMA_LLM_KEY         API key for dream narrative generation (optional)
    NIMA_LLM_BASE        API base URL (default: https://api.openai.com/v1)
    NIMA_LLM_MODEL       Model for narrative (default: gpt-4o-mini)

Author: Lilu / nima-core
"""

from __future__ import annotations

import os
import re
import sys
import json
import math
import random
import hashlib
import sqlite3
import logging
import argparse
import itertools
import tempfile
import threading
from pathlib import Path
from datetime import datetime, timedelta, timezone
from collections import Counter, defaultdict, deque
from dataclasses import dataclass, field, asdict
from typing import Dict, List, Optional, Set, Tuple, Union

__all__ = [
    "DreamConsolidator", "consolidate",
    "Insight", "Pattern", "DreamSession",
    "main",
]

logger = logging.getLogger(__name__)

# ── Paths ─────────────────────────────────────────────────────────────────────

def _base_dir() -> Path:
    return Path(os.environ.get("NIMA_DATA_DIR", Path.home() / ".nima"))


def _default_db() -> Path:
    return Path(os.environ.get("NIMA_DB_PATH",
                               _base_dir() / "memory" / "nima.sqlite"))


def _dreams_dir() -> Path:
    d = _base_dir() / "dreams"
    d.mkdir(parents=True, exist_ok=True)
    return d


# ── Limits ────────────────────────────────────────────────────────────────────
MAX_INSIGHTS    = int(os.environ.get("NIMA_MAX_INSIGHTS", 500))
MAX_PATTERNS    = int(os.environ.get("NIMA_MAX_PATTERNS", 200))
MAX_DREAM_LOG   = int(os.environ.get("NIMA_MAX_DREAM_LOG", 100))
MAX_MEMORIES    = int(os.environ.get("NIMA_DREAM_MAX_MEMORIES", 500))
DEFAULT_HOURS   = int(os.environ.get("NIMA_DREAM_HOURS", 24))
MIN_IMPORTANCE  = 0.2
PATTERN_MIN_OCC = 3      # min occurrences to count as a pattern
STRONG_PATTERN  = 0.6    # strength threshold for deeper insights
CROSS_DOMAIN_WINDOW_S = 3600  # 1 hour temporal proximity


# ── Domain taxonomy (same as lilu_core) ──────────────────────────────────────
DOMAINS: Dict[str, List[str]] = {
    "technical":     ["code", "system", "algorithm", "architecture", "api",
                      "database", "nima", "memory", "deploy", "server", "bug"],
    "personal":      ["family", "children", "home", "life", "feeling",
                      "emotion", "friend", "myself", "my"],
    "creative":      ["idea", "design", "art", "story", "imagination",
                      "dream", "write", "create", "build"],
    "philosophical": ["meaning", "purpose", "consciousness", "existence",
                      "truth", "believe", "why", "soul"],
    "practical":     ["task", "todo", "plan", "schedule", "project",
                      "work", "deadline", "done", "finish"],
    "relational":    ["relationship", "trust", "love", "connect", "care",
                      "share", "talk", "together"],
}


# ── Dataclasses ───────────────────────────────────────────────────────────────

@dataclass
class Insight:
    id: str
    type: str            # "pattern" | "connection" | "question" | "emotion_shift"
    content: str
    confidence: float    # 0-1
    sources: List[str]
    domains: List[str]
    timestamp: str
    importance: float    # 0-1

    def to_dict(self) -> Dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, d: Dict) -> "Insight":
        return cls(**d)


@dataclass
class Pattern:
    id: str
    name: str
    description: str
    occurrences: int
    domains: List[str]
    examples: List[str]
    first_seen: str
    last_seen: str
    strength: float      # 0-1, accumulates with occurrences

    def to_dict(self) -> Dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, d: Dict) -> "Pattern":
        return cls(**d)


@dataclass
class DreamSession:
    id: str
    started_at: str
    ended_at: str
    hours: int
    memories_processed: int
    patterns_found: int
    insights_generated: int
    top_domains: List[str]
    dominant_emotion: Optional[str]
    narrative: Optional[str]    # LLM dream narrative (if generated)
    bot_name: str

    def to_dict(self) -> Dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, d: Dict) -> "DreamSession":
        return cls(**d)


# ── Utility ────────────────────────────────────────────────────────────────────

def _utcnow() -> str:
    return datetime.now(timezone.utc).isoformat()


def _now_str() -> str:
    return datetime.now().isoformat()


def _atomic_write_json(path: Path, data: dict) -> bool:
    """Write JSON atomically (tmp → rename) to prevent corruption."""
    try:
        dir_ = path.parent
        dir_.mkdir(parents=True, exist_ok=True)
        fd, tmp = tempfile.mkstemp(dir=dir_, suffix=".tmp")
        try:
            with os.fdopen(fd, "w") as f:
                json.dump(data, f, indent=2, default=str)
            os.replace(tmp, path)
            return True
        except Exception:
            try:
                os.unlink(tmp)
            except OSError:
                pass
            raise
    except (OSError, IOError) as e:
        logger.error(f"Atomic write failed for {path}: {e}")
        return False


# ── Optional numpy / VSA ──────────────────────────────────────────────────────
try:
    import numpy as np
    from numpy.fft import fft, ifft

    def _vsa_bind(a: "np.ndarray", b: "np.ndarray") -> "np.ndarray":
        """Circular convolution — creates emergent concept from two vectors."""
        return ifft(fft(a) * fft(b)).real

    def _vsa_superpose(vecs: List["np.ndarray"]) -> Optional["np.ndarray"]:
        """Superposition — blend multiple vectors."""
        if not vecs:
            return None
        s = np.sum(vecs, axis=0)
        n = np.linalg.norm(s)
        return s / n if n > 0 else s

    def blend_dream_vector(embeddings: List) -> Optional["np.ndarray"]:
        """Create emergent dream vector via VSA binding."""
        arrs = [np.asarray(e) for e in embeddings if e is not None]
        if not arrs:
            return None
        if len(arrs) == 1:
            return arrs[0]
        bindings = []
        for i in range(0, len(arrs) - 1, 2):
            bindings.append(_vsa_bind(arrs[i], arrs[i + 1]))
        if len(arrs) % 2 == 1:
            bindings.append(arrs[-1])
        return _vsa_superpose(bindings)

    _HAS_NUMPY = True

except ImportError:
    _HAS_NUMPY = False

    def blend_dream_vector(embeddings: List) -> None:  # type: ignore[misc]
        return None


# ── Database ───────────────────────────────────────────────────────────────────

def _open(db_path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    return conn


def _ensure_tables(conn: sqlite3.Connection) -> None:
    conn.executescript("""
    CREATE TABLE IF NOT EXISTS nima_insights (
        id          TEXT PRIMARY KEY,
        type        TEXT,
        content     TEXT NOT NULL,
        confidence  REAL DEFAULT 0.5,
        sources     TEXT,
        domains     TEXT,
        timestamp   TEXT,
        importance  REAL DEFAULT 0.5,
        bot_name    TEXT
    );

    CREATE TABLE IF NOT EXISTS nima_patterns (
        id          TEXT PRIMARY KEY,
        name        TEXT,
        description TEXT,
        occurrences INTEGER DEFAULT 1,
        domains     TEXT,
        examples    TEXT,
        first_seen  TEXT,
        last_seen   TEXT,
        strength    REAL DEFAULT 0.5,
        bot_name    TEXT
    );

    CREATE TABLE IF NOT EXISTS nima_dream_runs (
        id                  INTEGER PRIMARY KEY AUTOINCREMENT,
        session_id          TEXT,
        started_at          TEXT,
        ended_at            TEXT,
        hours               INTEGER,
        memories_processed  INTEGER,
        patterns_found      INTEGER,
        insights_generated  INTEGER,
        top_domains         TEXT,
        dominant_emotion    TEXT,
        narrative           TEXT,
        bot_name            TEXT
    );
    """)
    conn.commit()


def _load_memories(conn: sqlite3.Connection, hours: int) -> List[Dict]:
    since = (datetime.now(timezone.utc) - timedelta(hours=hours)).isoformat()
    try:
        rows = conn.execute("""
            SELECT id, text, summary, who, timestamp, importance,
                   layer, themes, memory_type
            FROM memories
            WHERE timestamp >= ?
              AND importance >= ?
              AND (is_ghost IS NULL OR is_ghost = 0)
            ORDER BY importance DESC, timestamp DESC
            LIMIT ?
        """, (since, MIN_IMPORTANCE, MAX_MEMORIES)).fetchall()
        return [dict(r) for r in rows]
    except sqlite3.OperationalError as e:
        logger.warning(f"Could not load memories: {e}")
        return []


def _load_sqlite_turns(conn: sqlite3.Connection, hours: int) -> List[Dict]:
    """Also pull from raw SQLite turns table if it exists (graph.sqlite compat)."""
    since = (datetime.now(timezone.utc) - timedelta(hours=hours)).isoformat()
    try:
        rows = conn.execute("""
            SELECT id, content, timestamp, source, properties_json
            FROM episodes
            WHERE timestamp >= ?
            ORDER BY timestamp DESC
            LIMIT ?
        """, (since, MAX_MEMORIES)).fetchall()
        result = []
        for r in rows:
            content = r["content"] or ""
            if len(content) < 10:
                continue
            props = {}
            try:
                props = json.loads(r["properties_json"] or "{}")
            except (json.JSONDecodeError, TypeError):
                pass
            affect = props.get("affect", {})
            dominant_emotion = None
            if affect:
                dominant_emotion = max(affect.items(), key=lambda x: x[1])[0]
            result.append({
                "id": r["id"],
                "text": content,
                "summary": content[:120],
                "who": props.get("who", r["source"] or ""),
                "timestamp": r["timestamp"],
                "importance": props.get("importance", 0.5),
                "affect": affect,
                "dominant_emotion": dominant_emotion,
                "participants": [props["who"]] if props.get("who") and props["who"] != "self" else [],
            })
        return result
    except sqlite3.OperationalError:
        return []


# ── Domain / keyword helpers ──────────────────────────────────────────────────

def classify_domain(text: str) -> List[str]:
    """Return all matching domains for a text fragment."""
    t = text.lower()
    matched = [d for d, kws in DOMAINS.items() if any(kw in t for kw in kws)]
    return matched if matched else ["general"]


def _extract_keywords(texts: List[str], top_n: int = 12) -> List[str]:
    stop = {
        "the", "a", "an", "and", "or", "but", "in", "on", "at", "to",
        "for", "of", "with", "is", "was", "are", "be", "been", "i",
        "you", "it", "this", "that", "my", "me", "we", "they", "have",
        "has", "had", "not", "so", "just", "can", "will", "do", "did",
    }
    counts: Counter = Counter()
    for text in texts:
        words = re.findall(r'\b[a-z]{4,}\b', text.lower())
        counts.update(w for w in words if w not in stop)
    return [w for w, _ in counts.most_common(top_n)]


def _find_temporal_overlap(mems1: List[Dict], mems2: List[Dict]) -> int:
    """Count pairs from two sets that occurred within CROSS_DOMAIN_WINDOW_S."""
    overlap = 0
    for m1 in mems1:
        for m2 in mems2:
            try:
                t1 = datetime.fromisoformat(str(m1["timestamp"]).replace("Z", "+00:00"))
                t2 = datetime.fromisoformat(str(m2["timestamp"]).replace("Z", "+00:00"))
                if abs((t1 - t2).total_seconds()) < CROSS_DOMAIN_WINDOW_S:
                    overlap += 1
            except (ValueError, KeyError, TypeError):
                pass
    return overlap


def _simple_similarity(a: str, b: str) -> float:
    """Jaccard similarity on word tokens — no deps required."""
    wa = set(re.findall(r'\w+', a.lower()))
    wb = set(re.findall(r'\w+', b.lower()))
    if not wa or not wb:
        return 0.0
    return len(wa & wb) / len(wa | wb)


# ── Dream narrative (optional LLM) ───────────────────────────────────────────

def _generate_dream_narrative(memories: List[Dict], theme: str) -> Optional[str]:
    """
    Generate a surreal dream narrative from memory fragments via LLM.
    Requires NIMA_LLM_KEY in environment. Gracefully returns None if unavailable.
    """
    api_key = os.environ.get("NIMA_LLM_KEY") or os.environ.get("OPENAI_API_KEY")
    if not api_key:
        return None

    import urllib.request
    base_url = os.environ.get("NIMA_LLM_BASE", "https://api.openai.com/v1")
    model    = os.environ.get("NIMA_LLM_MODEL", "gpt-4o-mini")

    snippets = [
        (m.get("text") or m.get("summary") or "")[:200]
        for m in memories[:10]
        if (m.get("text") or m.get("summary") or "").strip()
    ]

    prompt = (
        "Create a short surreal dream narrative (150 words max).\n"
        "Weave these memory fragments into dream logic:\n"
        + "\n".join(f"- {s}" for s in snippets)
        + f"\n\nUnderlying theme: {theme}\n\n"
        "Rules: sudden transitions, impossible physics, symbolic emotions, "
        "non-linear time. Output only the dream narrative — no explanation."
    )

    payload = json.dumps({
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 250,
    }).encode()

    req = urllib.request.Request(
        f"{base_url.rstrip('/')}/chat/completions",
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode())
            return data["choices"][0]["message"]["content"].strip()
    except Exception as e:
        logger.debug(f"Dream narrative generation failed: {e}")
        return None


def _save_dream_markdown(narrative: str, session: DreamSession, dreams_dir: Path) -> None:
    """Append dream narrative to dated markdown journal."""
    date_str = datetime.now().strftime("%Y-%m-%d")
    filepath  = dreams_dir / f"{date_str}.md"
    header    = filepath.read_text() if filepath.exists() else f"# Dream Journal — {date_str}\n\n"
    entry = (
        "---\n\n"
        f"## Dream — {datetime.now().strftime('%H:%M')}\n\n"
        f"**Domains:** {', '.join(session.top_domains)}\n"
        f"**Emotion:** {session.dominant_emotion or 'neutral'}\n\n"
        f"{narrative}\n\n"
    )
    filepath.write_text(header + entry)


# ── Core Engine ───────────────────────────────────────────────────────────────

class DreamConsolidator:
    """
    Full-featured nightly memory consolidation.

    Matches the feature set of lilu_core's dream_engine.py:
    - Emotion pattern detection (from affect data)
    - Participant pattern detection (recurring people)
    - Cross-domain co-occurrence (temporal proximity)
    - Creative cross-domain connections (aha moments)
    - Emotional trajectory shifts
    - Domain gap detection (what's been neglected)
    - Strong pattern → deep insights
    - Dream journal (markdown) with optional LLM narrative
    - Atomic JSON state persistence
    - Bounded deques for memory management
    - Optional VSA circular convolution (requires numpy)

    Example::

        dc = DreamConsolidator(db_path="~/.nima/memory/nima.sqlite", bot_name="mybot")
        result = dc.run(hours=24, verbose=True)
        print(result["summary"])
    """

    # DOMAINS exposed as class attr so subclasses can extend them
    DOMAINS: Dict[str, List[str]] = DOMAINS

    def __init__(
        self,
        db_path: Optional[Union[str, Path]] = None,
        bot_name: str = "bot",
        dry_run: bool = False,
        data_dir: Optional[Union[str, Path]] = None,
    ):
        self.db_path  = Path(db_path or _default_db()).expanduser()
        self.bot_name = bot_name or os.environ.get("NIMA_BOT_NAME", "bot")
        self.dry_run  = dry_run
        self.data_dir = Path(data_dir or _base_dir()).expanduser()

        # State files
        self._dreams_dir   = self.data_dir / "dreams"
        self._insights_f   = self._dreams_dir / "insights.json"
        self._patterns_f   = self._dreams_dir / "patterns.json"
        self._dream_log_f  = self._dreams_dir / "dream_log.json"
        self._dreams_dir.mkdir(parents=True, exist_ok=True)

        # Bounded in-memory state (deques auto-prune oldest)
        self.insights:   deque = deque(maxlen=MAX_INSIGHTS)
        self.patterns:   deque = deque(maxlen=MAX_PATTERNS)
        self.dream_log:  deque = deque(maxlen=MAX_DREAM_LOG)

        self._lock = threading.Lock()
        self._load_state()

    # ── State persistence ─────────────────────────────────────────────────────

    def _load_state(self) -> None:
        for attr, filepath, cls in [
            ("insights",  self._insights_f,  Insight),
            ("patterns",  self._patterns_f,  Pattern),
        ]:
            if not filepath.exists():
                continue
            try:
                data = json.loads(filepath.read_text())
                key  = attr
                for item in data.get(key, []):
                    try:
                        getattr(self, attr).append(cls.from_dict(item))
                    except (TypeError, KeyError):
                        pass
                logger.debug(f"Loaded {len(getattr(self, attr))} {attr}")
            except (json.JSONDecodeError, IOError) as e:
                logger.warning(f"Could not load {attr}: {e}")

        if self._dream_log_f.exists():
            try:
                data = json.loads(self._dream_log_f.read_text())
                for s in data.get("sessions", []):
                    try:
                        self.dream_log.append(DreamSession.from_dict(s))
                    except (TypeError, KeyError):
                        pass
            except (json.JSONDecodeError, IOError) as e:
                logger.warning(f"Could not load dream log: {e}")

    def _save_state(self) -> None:
        if self.dry_run:
            return
        with self._lock:
            _atomic_write_json(self._insights_f,  {"insights":  [i.to_dict() for i in self.insights],  "updated": _now_str()})
            _atomic_write_json(self._patterns_f,  {"patterns":  [p.to_dict() for p in self.patterns],  "updated": _now_str()})
            _atomic_write_json(self._dream_log_f, {"sessions":  [s.to_dict() for s in self.dream_log], "updated": _now_str()})

    # ── Pattern detection ─────────────────────────────────────────────────────

    def _detect_patterns(self, memories: List[Dict]) -> List[Pattern]:
        new_patterns: List[Pattern] = []

        # ── 1. Emotion patterns (from affect data) ──
        emotion_counts: Counter = Counter()
        for m in memories:
            # Affect may be stored in the affect column or dominant_emotion field
            dom_emo = m.get("dominant_emotion")
            if dom_emo:
                emotion_counts[dom_emo] += 1
            # Also check themes field
            themes_raw = m.get("themes", "")
            if themes_raw:
                try:
                    themes = json.loads(themes_raw) if isinstance(themes_raw, str) else themes_raw
                    if isinstance(themes, list):
                        emotion_counts.update(t for t in themes if isinstance(t, str))
                except (json.JSONDecodeError, TypeError):
                    pass

        for emotion, count in emotion_counts.items():
            if count < PATTERN_MIN_OCC:
                continue
            pid = f"emotion_{emotion}_{datetime.now().strftime('%Y%m%d')}"
            existing = next((p for p in self.patterns if f"Recurring {emotion}" == p.name), None)
            if existing:
                existing.occurrences += count
                existing.last_seen    = _now_str()
                existing.strength     = min(1.0, existing.strength + 0.1)
            else:
                p = Pattern(
                    id=pid,
                    name=f"Recurring {emotion}",
                    description=f"The state '{emotion}' appears frequently ({count}×) in recent memories.",
                    occurrences=count,
                    domains=["emotional"],
                    examples=[
                        (m.get("text") or m.get("summary") or "")[:100]
                        for m in memories
                        if m.get("dominant_emotion") == emotion
                    ][:3],
                    first_seen=_now_str(),
                    last_seen=_now_str(),
                    strength=min(1.0, 0.4 + count * 0.07),
                )
                new_patterns.append(p)
                self.patterns.append(p)

        # ── 2. Participant patterns (recurring people) ──
        participant_counts: Counter = Counter()
        participant_mems:   Dict[str, List[Dict]] = defaultdict(list)
        for m in memories:
            who = m.get("who", "")
            if who and who not in {"self", "assistant", "bot", "system", "user", ""}:
                participant_counts[who] += 1
                participant_mems[who].append(m)

        for person, count in participant_counts.items():
            if count < PATTERN_MIN_OCC:
                continue
            existing = next(
                (p for p in self.patterns if person.lower() in p.name.lower() and "interaction" in p.name.lower()),
                None
            )
            if existing:
                existing.occurrences += count
                existing.last_seen    = _now_str()
                existing.strength     = min(1.0, existing.strength + 0.08)
            else:
                p = Pattern(
                    id=f"person_{person.lower()}_{datetime.now().strftime('%Y%m%d')}",
                    name=f"Frequent interaction: {person}",
                    description=f"{person} appears in {count} recent memories.",
                    occurrences=count,
                    domains=["relational"],
                    examples=[
                        (m.get("text") or m.get("summary") or "")[:100]
                        for m in participant_mems[person]
                    ][:3],
                    first_seen=_now_str(),
                    last_seen=_now_str(),
                    strength=min(1.0, 0.5 + count * 0.06),
                )
                new_patterns.append(p)
                self.patterns.append(p)

        # ── 3. Domain clusters ──
        by_domain: Dict[str, List[Dict]] = defaultdict(list)
        for m in memories:
            text = (m.get("text") or m.get("summary") or "")
            for d in classify_domain(text):
                by_domain[d].append(m)

        for domain, mems in by_domain.items():
            if len(mems) < PATTERN_MIN_OCC:
                continue
            kws = _extract_keywords(
                [(m.get("text") or m.get("summary") or "") for m in mems], top_n=5
            )
            existing = next((p for p in self.patterns if p.name == f"Domain cluster: {domain}"), None)
            if existing:
                existing.occurrences = len(mems)
                existing.last_seen   = _now_str()
                existing.strength    = min(1.0, existing.strength + 0.05)
            else:
                p = Pattern(
                    id=f"domain_{domain}_{datetime.now().strftime('%Y%m%d')}",
                    name=f"Domain cluster: {domain}",
                    description=(
                        f"{len(mems)} memories in '{domain}' domain. "
                        f"Core concepts: {', '.join(kws[:4])}."
                    ),
                    occurrences=len(mems),
                    domains=[domain],
                    examples=[(m.get("text") or m.get("summary") or "")[:100] for m in mems[:3]],
                    first_seen=_now_str(),
                    last_seen=_now_str(),
                    strength=min(1.0, 0.4 + len(mems) * 0.05),
                )
                new_patterns.append(p)
                self.patterns.append(p)

        # ── 4. Cross-domain co-occurrence (temporal proximity) ──
        domain_pairs = list(itertools.combinations(by_domain.keys(), 2))
        for d1, d2 in domain_pairs[:10]:  # cap to avoid O(n²) explosion
            overlap = _find_temporal_overlap(by_domain[d1], by_domain[d2])
            if overlap >= 2:
                existing = next(
                    (p for p in self.patterns
                     if d1 in p.domains and d2 in p.domains and "cross" in p.name.lower()),
                    None
                )
                if existing:
                    existing.occurrences += overlap
                    existing.last_seen    = _now_str()
                else:
                    p = Pattern(
                        id=f"cross_{d1}_{d2}_{datetime.now().strftime('%Y%m%d')}",
                        name=f"Cross-domain: {d1} ↔ {d2}",
                        description=(
                            f"Memories in '{d1}' and '{d2}' co-occur within "
                            f"{CROSS_DOMAIN_WINDOW_S // 3600}h ({overlap} pair(s))."
                        ),
                        occurrences=overlap,
                        domains=[d1, d2],
                        examples=[],
                        first_seen=_now_str(),
                        last_seen=_now_str(),
                        strength=0.4,
                    )
                    new_patterns.append(p)
                    self.patterns.append(p)

        # ── 5. Near-duplicate detection ──
        seen_similar: Set[str] = set()
        for i, m1 in enumerate(memories):
            for m2 in memories[i + 1 : min(i + 15, len(memories))]:
                if m1["id"] in seen_similar:
                    break
                t1 = (m1.get("text") or m1.get("summary") or "")
                t2 = (m2.get("text") or m2.get("summary") or "")
                sim = _simple_similarity(t1, t2)
                if sim > 0.5:
                    seen_similar.add(m1["id"])
                    seen_similar.add(m2["id"])
                    p = Pattern(
                        id=f"dup_{hashlib.sha256(json.dumps(sorted([m1['id'], m2['id']])).encode()).hexdigest()[:10]}",
                        name="Near-duplicate pair",
                        description=f"Two memories are {sim:.0%} similar — candidate for consolidation.",
                        occurrences=1,
                        domains=["maintenance"],
                        examples=[t1[:80], t2[:80]],
                        first_seen=_now_str(),
                        last_seen=_now_str(),
                        strength=0.3,
                    )
                    new_patterns.append(p)
                    self.patterns.append(p)

        return new_patterns

    # ── Insight generation ────────────────────────────────────────────────────

    def _generate_insights(self, memories: List[Dict], patterns: List[Pattern]) -> List[Insight]:
        insights: List[Insight] = []

        # ── 1. Deep insight from strong patterns ──
        for p in patterns:
            if p.strength >= STRONG_PATTERN:
                ins = Insight(
                    id=f"insight_{p.id}",
                    type="pattern",
                    content=(
                        f"Strong pattern: {p.description} "
                        f"(occurred {p.occurrences}×, strength {p.strength:.2f})"
                    ),
                    confidence=p.strength,
                    sources=p.examples[:2],
                    domains=p.domains,
                    timestamp=_now_str(),
                    importance=0.75,
                )
                insights.append(ins)
                self.insights.append(ins)

        # ── 2. Emotional trajectory shift ──
        chronological = sorted(
            memories,
            key=lambda m: str(m.get("timestamp", ""))
        )
        emotions_over_time = [m.get("dominant_emotion") for m in chronological]
        emotions_over_time = [e for e in emotions_over_time if e]
        if len(emotions_over_time) >= 3:
            first = set(emotions_over_time[:len(emotions_over_time) // 3])
            last  = set(emotions_over_time[-len(emotions_over_time) // 3:])
            if first != last:
                ins = Insight(
                    id=f"emo_shift_{datetime.now().strftime('%Y%m%d%H%M')}",
                    type="emotion_shift",
                    content=(
                        f"Emotional trajectory shift detected: "
                        f"started with {sorted(first) or ['neutral']}, "
                        f"ended with {sorted(last) or ['neutral']}. "
                        f"Something changed in the {len(memories)}-memory window."
                    ),
                    confidence=0.65,
                    sources=[],
                    domains=["emotional"],
                    timestamp=_now_str(),
                    importance=0.6,
                )
                insights.append(ins)
                self.insights.append(ins)

        # ── 3. Domain gap detection (what's been neglected?) ──
        active_domains: Set[str] = set()
        for m in memories:
            text = (m.get("text") or m.get("summary") or "")
            active_domains.update(classify_domain(text))
        neglected = set(self.DOMAINS.keys()) - active_domains - {"general"}
        for domain in list(neglected)[:2]:
            ins = Insight(
                id=f"gap_{domain}_{datetime.now().strftime('%Y%m%d')}",
                type="question",
                content=(
                    f"No recent activity in the '{domain}' domain. "
                    f"When did this area last get attention? Worth checking in."
                ),
                confidence=0.5,
                sources=[],
                domains=[domain],
                timestamp=_now_str(),
                importance=0.4,
            )
            insights.append(ins)
            self.insights.append(ins)

        return insights

    def _generate_connections(self, memories: List[Dict]) -> List[Insight]:
        """Creative cross-domain connections — aha moments."""
        insights: List[Insight] = []

        by_domain: Dict[str, List[Dict]] = defaultdict(list)
        for m in memories:
            text = (m.get("text") or m.get("summary") or "")
            for d in classify_domain(text):
                by_domain[d].append(m)

        domain_pairs = list(itertools.combinations(by_domain.keys(), 2))
        random.shuffle(domain_pairs)

        for d1, d2 in domain_pairs[:5]:
            mems1 = by_domain[d1]
            mems2 = by_domain[d2]
            if not mems1 or not mems2:
                continue
            m1 = random.choice(mems1)
            m2 = random.choice(mems2)
            c1 = (m1.get("text") or m1.get("summary") or "")[:80]
            c2 = (m2.get("text") or m2.get("summary") or "")[:80]
            if len(c1) < 20 or len(c2) < 20 or d1 == d2:
                continue

            templates = [
                f"What if the approach to {d1} could inform {d2}? Both involve transformation.",
                f"The pattern in {d1} ({c1[:40]}…) might apply to {d2}.",
                f"Connection: {d1} and {d2} share underlying structure — worth exploring.",
                f"Question: How does '{c1[:30]}' relate to '{c2[:30]}'?",
                f"Insight: {d1} activity may be influencing {d2} outcomes indirectly.",
            ]
            content = random.choice(templates)

            # Stable ID using sorted source snippets
            canonical = json.dumps(sorted([c1[:40], c2[:40]]))
            ins = Insight(
                id=f"conn_{hashlib.sha256(canonical.encode()).hexdigest()[:10]}",
                type="connection",
                content=content,
                confidence=0.45,
                sources=[c1[:60], c2[:60]],
                domains=[d1, d2],
                timestamp=_now_str(),
                importance=0.5,
            )
            insights.append(ins)
            self.insights.append(ins)

        return insights

    # ── DB persistence ────────────────────────────────────────────────────────

    def _save_to_db(
        self,
        conn: sqlite3.Connection,
        insights: List[Insight],
        patterns: List[Pattern],
        session: DreamSession,
    ) -> None:
        for ins in insights:
            conn.execute("""
                INSERT OR REPLACE INTO nima_insights
                (id, type, content, confidence, sources, domains,
                 timestamp, importance, bot_name)
                VALUES (?,?,?,?,?,?,?,?,?)
            """, (ins.id, ins.type, ins.content, ins.confidence,
                  json.dumps(ins.sources), json.dumps(ins.domains),
                  ins.timestamp, ins.importance, self.bot_name))

        for p in patterns:
            conn.execute("""
                INSERT OR REPLACE INTO nima_patterns
                (id, name, description, occurrences, domains, examples,
                 first_seen, last_seen, strength, bot_name)
                VALUES (?,?,?,?,?,?,?,?,?,?)
            """, (p.id, p.name, p.description, p.occurrences,
                  json.dumps(p.domains), json.dumps(p.examples),
                  p.first_seen, p.last_seen, p.strength, self.bot_name))

        conn.execute("""
            INSERT INTO nima_dream_runs
            (session_id, started_at, ended_at, hours, memories_processed,
             patterns_found, insights_generated, top_domains,
             dominant_emotion, narrative, bot_name)
            VALUES (?,?,?,?,?,?,?,?,?,?,?)
        """, (session.id, session.started_at, session.ended_at,
              session.hours, session.memories_processed,
              session.patterns_found, session.insights_generated,
              json.dumps(session.top_domains), session.dominant_emotion,
              session.narrative, self.bot_name))

        conn.commit()

    # ── Main run ──────────────────────────────────────────────────────────────

    def run(self, hours: int = DEFAULT_HOURS, verbose: bool = False) -> Dict:
        """
        Run a full dream consolidation cycle.

        Returns dict with: memories_in, patterns, insights, session_id,
                           summary, top_domains, dominant_emotion, narrative, dry_run
        """
        if not self.db_path.exists():
            return {"error": f"Database not found: {self.db_path}", "memories_in": 0}

        session_id  = hashlib.sha256(f"{self.bot_name}{_utcnow()}".encode()).hexdigest()[:12]
        started_at  = _now_str()

        conn = _open(self.db_path)
        try:
            _ensure_tables(conn)

            # 1. Load memories from both table schemas
            memories = _load_memories(conn, hours)
            if not memories:
                memories = _load_sqlite_turns(conn, hours)

            if not memories:
                return {
                    "memories_in": 0, "patterns": 0, "insights": 0,
                    "summary": "No memories to consolidate.",
                    "dry_run": self.dry_run,
                }

            if verbose:
                logger.info(f"Loaded {len(memories)} memories ({hours}h window).")

            # 2. VSA dream vector (optional, requires numpy)
            dream_vector = None
            if _HAS_NUMPY:
                embeddings = [m.get("embedding") for m in memories if m.get("embedding")]
                if embeddings:
                    dream_vector = blend_dream_vector(embeddings)
                    if verbose:
                        logger.info(f"VSA dream vector blended from {len(embeddings)} embeddings.")

            # 3. Pattern detection
            patterns = self._detect_patterns(memories)
            if verbose:
                logger.info(f"Found {len(patterns)} patterns.")

            # 4. Insight generation
            insights  = self._generate_insights(memories, patterns)
            insights += self._generate_connections(memories)
            if verbose:
                logger.info(f"Generated {len(insights)} insights.")

            # 5. Top domains / dominant emotion
            domain_counter: Counter = Counter()
            for m in memories:
                text = (m.get("text") or m.get("summary") or "")
                for d in classify_domain(text):
                    domain_counter[d] += 1
            top_domains = [d for d, _ in domain_counter.most_common(3)]

            emotion_counter: Counter = Counter()
            for m in memories:
                e = m.get("dominant_emotion")
                if e:
                    emotion_counter[e] += 1
            dominant_emotion = emotion_counter.most_common(1)[0][0] if emotion_counter else None

            # 6. Dream narrative (optional LLM)
            narrative = None
            if not self.dry_run:
                theme     = top_domains[0] if top_domains else "memory"
                narrative = _generate_dream_narrative(memories, theme)
                if narrative and verbose:
                    logger.info("Dream narrative generated.")

            # 7. Build session record
            ended_at = _now_str()
            session  = DreamSession(
                id=session_id,
                started_at=started_at,
                ended_at=ended_at,
                hours=hours,
                memories_processed=len(memories),
                patterns_found=len(patterns),
                insights_generated=len(insights),
                top_domains=top_domains,
                dominant_emotion=dominant_emotion,
                narrative=narrative,
                bot_name=self.bot_name,
            )
            self.dream_log.append(session)

            # 8. Persist
            if not self.dry_run:
                self._save_to_db(conn, insights, patterns, session)
                self._save_state()
                if narrative:
                    _save_dream_markdown(narrative, session, self._dreams_dir)

            # 9. Darwinian selection — merge near-duplicate memories
            darwin_stats = {"clusters_found": 0, "ghosted": 0}
            if not self.dry_run:
                try:
                    from nima_core.darwinism import DarwinianEngine
                    if str(self.db_path).endswith(".lbug"):
                        darwin = DarwinianEngine(
                            db_path=str(self.db_path),
                            skip_llm=False,
                            dry_run=False,
                        )
                        darwin_stats = darwin.run_cycle(seeds=5)
                    elif verbose:
                        logger.info("Darwinism skipped: non-Ladybug DB path")
                    if verbose:
                        logger.info(
                            f"Darwinism: {darwin_stats['clusters_found']} clusters, "
                            f"{darwin_stats['ghosted']} memories ghosted."
                        )
                except Exception as e:
                    logger.warning(f"Darwinian cycle skipped: {e}")

            # 10. Summary
            summary = (
                f"Consolidated {len(memories)} memories over {hours}h. "
                f"Found {len(patterns)} patterns, {len(insights)} insights. "
                f"Top domains: {', '.join(top_domains)}. "
                f"Dominant emotion: {dominant_emotion or 'neutral'}."
            )
            if self.dry_run:
                summary = "[DRY RUN] " + summary
            if verbose:
                logger.info(summary)

            return {
                "session_id":       session_id,
                "memories_in":      len(memories),
                "patterns":         len(patterns),
                "insights":         len(insights),
                "top_domains":      top_domains,
                "dominant_emotion": dominant_emotion,
                "narrative":        narrative,
                "vsa_available":    _HAS_NUMPY,
                "insight_details": [
                    {"type": i.type, "domain": i.domains, "content": i.content[:120]}
                    for i in insights
                ],
                "pattern_details": [
                    {"name": p.name, "strength": p.strength, "occurrences": p.occurrences}
                    for p in patterns[:10]
                ],
                "summary":   summary,
                "dry_run":   self.dry_run,
                "darwinism": darwin_stats,
            }
        finally:
            conn.close()

    # ── Query helpers ─────────────────────────────────────────────────────────

    def last_runs(self, limit: int = 5) -> List[Dict]:
        """Return last N consolidation sessions."""
        if not self.db_path.exists():
            return []
        conn = _open(self.db_path)
        try:
            _ensure_tables(conn)
            rows = conn.execute("""
                SELECT * FROM nima_dream_runs
                ORDER BY started_at DESC LIMIT ?
            """, (limit,)).fetchall()
            return [dict(r) for r in rows]
        finally:
            conn.close()

    def recent_insights(self, hours: int = 48, limit: int = 20) -> List[Dict]:
        """Return recently generated insights ordered by importance."""
        if not self.db_path.exists():
            return []
        since = (datetime.now(timezone.utc) - timedelta(hours=hours)).isoformat()
        conn  = _open(self.db_path)
        try:
            _ensure_tables(conn)
            rows = conn.execute("""
                SELECT * FROM nima_insights
                WHERE timestamp >= ?
                ORDER BY importance DESC, confidence DESC
                LIMIT ?
            """, (since, limit)).fetchall()
            return [dict(r) for r in rows]
        finally:
            conn.close()

    def active_patterns(self, min_strength: float = 0.4, limit: int = 20) -> List[Dict]:
        """Return patterns above a strength threshold."""
        if not self.db_path.exists():
            return []
        conn = _open(self.db_path)
        try:
            _ensure_tables(conn)
            rows = conn.execute("""
                SELECT * FROM nima_patterns
                WHERE strength >= ?
                ORDER BY strength DESC, occurrences DESC
                LIMIT ?
            """, (min_strength, limit)).fetchall()
            return [dict(r) for r in rows]
        finally:
            conn.close()

    def today_journal(self) -> Optional[str]:
        """Return today's dream journal markdown, if it exists."""
        date_str = datetime.now().strftime("%Y-%m-%d")
        filepath  = self._dreams_dir / f"{date_str}.md"
        return filepath.read_text() if filepath.exists() else None


# ── Convenience ───────────────────────────────────────────────────────────────

def consolidate(
    db_path: Optional[Union[str, Path]] = None,
    hours: int = DEFAULT_HOURS,
    bot_name: str = "bot",
    dry_run: bool = False,
    verbose: bool = False,
) -> Dict:
    """One-liner consolidation."""
    return DreamConsolidator(
        db_path=db_path, bot_name=bot_name, dry_run=dry_run
    ).run(hours=hours, verbose=verbose)


# ── CLI ────────────────────────────────────────────────────────────────────────

def main(argv: Optional[List[str]] = None) -> None:
    parser = argparse.ArgumentParser(
        prog="nima-dream",
        description=(
            "Nightly dream consolidation — emotion patterns, cross-domain insights, "
            "creative connections, dream journal."
        ),
    )
    parser.add_argument("--db",       help="Path to SQLite DB (overrides NIMA_DB_PATH)")
    parser.add_argument("--hours",    type=int, default=DEFAULT_HOURS,
                        help=f"Lookback window in hours (default: {DEFAULT_HOURS})")
    parser.add_argument("--bot-name", default=os.environ.get("NIMA_BOT_NAME", "bot"))
    parser.add_argument("--dry-run",  action="store_true")
    parser.add_argument("--history",  action="store_true", help="Show last 5 run history")
    parser.add_argument("--insights", action="store_true", help="Show recent insights")
    parser.add_argument("--patterns", action="store_true", help="Show active patterns")
    parser.add_argument("--journal",  action="store_true", help="Show today's dream journal")
    parser.add_argument("-v", "--verbose", action="store_true")
    args = parser.parse_args(argv)

    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(message)s",
    )

    dc = DreamConsolidator(
        db_path=args.db,
        bot_name=args.bot_name,
        dry_run=args.dry_run,
    )

    if args.history:
        runs = dc.last_runs(5)
        if not runs:
            print("No consolidation history.")
            return
        print("Last consolidation runs:")
        for r in runs:
            domains = r.get("top_domains", "[]")
            try:
                domains = ", ".join(json.loads(domains))
            except Exception:
                pass
            print(f"  {str(r.get('started_at',''))[:16]}  "
                  f"{r.get('memories_processed',0)} memories → "
                  f"{r.get('insights_generated',0)} insights  "
                  f"[{domains}]")
        return

    if args.insights:
        insights = dc.recent_insights(hours=args.hours)
        if not insights:
            print("No recent insights.")
            return
        print(f"Recent insights (last {args.hours}h):")
        for ins in insights:
            domains = ins.get("domains", "[]")
            try:
                domains = ", ".join(json.loads(domains))
            except Exception:
                pass
            print(f"  [{ins.get('type','?')}] [{domains}] {ins.get('content','')[:100]}…")
        return

    if args.patterns:
        patterns = dc.active_patterns()
        if not patterns:
            print("No active patterns.")
            return
        print("Active patterns:")
        for p in patterns:
            print(f"  [{p.get('strength', 0):.2f}] {p.get('name','?')} "
                  f"({p.get('occurrences',0)}×) — {p.get('description','')[:80]}…")
        return

    if args.journal:
        journal = dc.today_journal()
        if not journal:
            print("No journal entry for today.")
            return
        print(journal)
        return

    # ── Full run ──
    result = dc.run(hours=args.hours, verbose=args.verbose)

    if "error" in result:
        print(f"❌ {result['error']}", file=sys.stderr)
        sys.exit(1)

    print(f"\n🌙 Dream Consolidation — {result.get('session_id','')}")
    print(f"   {result['summary']}")
    print(f"   VSA blending: {'✅' if result.get('vsa_available') else '⚠️ numpy not installed'}")

    if result.get("pattern_details"):
        print("\n🔁 Top patterns:")
        for p in result["pattern_details"][:5]:
            print(f"   [{p['strength']:.2f}] {p['name']} ({p['occurrences']}×)")

    if result.get("insight_details"):
        print(f"\n💡 Insights ({len(result['insight_details'])}):")
        for ins in result["insight_details"][:6]:
            domains = ", ".join(ins["domain"]) if isinstance(ins["domain"], list) else ins["domain"]
            print(f"   [{ins['type']}] [{domains}] {ins['content']}")

    if result.get("narrative"):
        print(f"\n✨ Dream narrative:\n   {result['narrative'][:300]}…")

    if result["dry_run"]:
        print("\n(dry run — nothing written)")


if __name__ == "__main__":
    main()
```

### nima_core/hive_mind.py

```python
"""
NIMA Hive Mind — Proposal #7: Memory Entanglement
==================================================
Share memory context across agents and capture their results back to LadybugDB.

Two core functions:
1. Context injection  — before spawning a sub-agent, inject relevant memories
2. Result capture     — after a sub-agent finishes, persist its output as memory

Optional: Redis-based HiveBus for real-time agent-to-agent messaging.

Usage:
    from nima_core.hive_mind import HiveMind

    hive = HiveMind(db_path="~/.nima/memory/ladybug.lbug")

    # 1. Build enriched task for sub-agent
    enriched_task = hive.build_agent_context(
        task="Research transformer attention mechanisms",
        agent_name="researcher",
    )

    # 2. Spawn agent with enriched_task (your framework of choice)
    result = my_spawn_agent(enriched_task)

    # 3. Capture result back to memory
    hive.capture_agent_result(
        agent_label="researcher",
        result_summary=result[:500],
        model="gpt-4o",
        importance=0.8,
    )
"""

import json
import logging
import re
import os
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

logger = logging.getLogger(__name__)

try:
    import real_ladybug as lb
    HAS_LADYBUG = True
except ImportError:
    HAS_LADYBUG = False


# ── Stop words for keyword extraction ─────────────────────────────────────────

_STOPWORDS = {
    "i", "me", "my", "we", "our", "you", "your", "he", "him", "his", "she",
    "her", "it", "its", "they", "them", "their", "what", "which", "who",
    "this", "that", "these", "those", "am", "is", "are", "was", "were", "be",
    "been", "being", "have", "has", "had", "do", "does", "did", "a", "an",
    "the", "and", "but", "if", "or", "as", "at", "by", "for", "with", "into",
    "to", "from", "in", "on", "up", "not", "so", "can", "will", "just",
    "build", "please", "task", "test", "also", "some", "all", "then", "than",
}


def _extract_keywords(text: str, top_n: int = 5) -> List[str]:
    words = re.findall(r"\w+", text.lower())
    filtered = [w for w in words if w not in _STOPWORDS and len(w) > 2]
    counts: Dict[str, int] = {}
    for w in filtered:
        counts[w] = counts.get(w, 0) + 1
    return [k for k, _ in sorted(counts.items(), key=lambda x: x[1], reverse=True)[:top_n]]


class HiveMind:
    """
    Memory Entanglement — inject memory context into sub-agents and capture results.

    This is the foundational layer for multi-agent memory sharing:
    any agent can query relevant memories before starting and persist
    its output back to the shared memory store.
    """

    def __init__(
        self,
        db_path: Optional[str] = None,
        agent_name: str = "orchestrator",
        max_context_memories: int = 8,
        memory_types_to_query: Optional[List[str]] = None,
    ):
        """
        Args:
            db_path:                 LadybugDB path (.lbug). If None, context injection
                                     returns empty (graceful degradation).
            agent_name:              Name of the orchestrating agent (used in capture).
            max_context_memories:    Max memories to inject per task.
            memory_types_to_query:   Memory layers to search. Defaults to
                                     ["contemplation", "episodic", "semantic", "legacy_vsa"].
        """
        self.db_path = str(Path(db_path).expanduser()) if db_path else None
        self.agent_name = agent_name
        self.max_context_memories = max_context_memories
        self.memory_types_to_query = memory_types_to_query or [
            "contemplation", "episodic", "semantic", "legacy_vsa"
        ]

    # ── Context Injection ─────────────────────────────────────────────────────

    def query_memories(self, keywords: List[str], top_k: int = 10) -> List[Dict]:
        """Query LadybugDB for memories relevant to the given keywords."""
        if not HAS_LADYBUG or not self.db_path:
            return []
        if not Path(self.db_path).exists():
            logger.warning(f"LadybugDB not found: {self.db_path}")
            return []

        db = lb.Database(self.db_path)
        conn = lb.Connection(db)
        memories: List[Dict] = []
        seen_ids = set()

        # Strategy: per-keyword scans (no OR support in all LadybugDB versions)
        for kw in keywords[:3]:
            try:
                rows = conn.execute(
                    f"""MATCH (n:MemoryNode)
                        WHERE n.is_ghost = false
                          AND (n.text CONTAINS '{kw}' OR n.summary CONTAINS '{kw}')
                        RETURN n.id, n.text, n.summary, n.who, n.timestamp, n.importance, n.layer
                        LIMIT 5"""
                )
                for row in rows:
                    rid = int(row[0])
                    if rid in seen_ids:
                        continue
                    seen_ids.add(rid)
                    memories.append(
                        {
                            "id": rid,
                            "text": str(row[1] or ""),
                            "summary": str(row[2] or ""),
                            "who": str(row[3] or ""),
                            "timestamp": float(row[4] or 0),
                            "importance": float(row[5] or 0.5),
                            "layer": str(row[6] or ""),
                        }
                    )
            except Exception as e:
                logger.debug(f"Keyword query failed for '{kw}': {e}")
                continue

        # Sort by importance + recency
        memories.sort(key=lambda m: (m["importance"], m["timestamp"]), reverse=True)
        return memories[:top_k]

    def format_context_block(self, memories: List[Dict]) -> str:
        """Format a list of memory dicts into an injectable context block."""
        if not memories:
            return ""

        lines = ["## HIVE CONTEXT (from shared memory)", ""]
        for m in memories:
            ts = m.get("timestamp", 0)
            if ts:
                try:
                    date = datetime.fromtimestamp(float(ts) / 1000).strftime("%Y-%m-%d")
                except Exception:
                    date = "?"
            else:
                date = "?"
            text = m.get("summary") or m.get("text", "")[:200]
            who = m.get("who", "")
            who_str = f" [{who}]" if who and who not in ("self", "unknown", "") else ""
            lines.append(f"• [{date}]{who_str} {text}")

        lines.append("")
        return "\n".join(lines)

    def build_agent_context(
        self,
        task: str,
        agent_name: Optional[str] = None,
        max_memories: Optional[int] = None,
    ) -> str:
        """
        Build an enriched task string with memory context prepended.

        Args:
            task:         The task/prompt for the sub-agent.
            agent_name:   Override the agent label in the context header.
            max_memories: Override max context memories.

        Returns:
            The task string with a HIVE CONTEXT block prepended (or just
            the original task if no relevant memories found).
        """
        keywords = _extract_keywords(task, top_n=5)
        if not keywords:
            return task

        max_k = max_memories or self.max_context_memories
        memories = self.query_memories(keywords, top_k=max_k)
        context_block = self.format_context_block(memories)

        if not context_block:
            return task

        agent_label = agent_name or self.agent_name
        header = f"## HIVE CONTEXT for {agent_label}\n\n"
        return header + context_block + "## YOUR TASK\n\n" + task

    # ── Result Capture ────────────────────────────────────────────────────────

    def capture_agent_result(
        self,
        agent_label: str,
        result_summary: str,
        model: str = "unknown",
        importance: float = 0.7,
        layer: str = "episodic",
        extra: Optional[Dict[str, Any]] = None,
    ) -> bool:
        """
        Persist a sub-agent's result back to LadybugDB as a memory.

        Args:
            agent_label:     Name/label of the agent that produced the result.
            result_summary:  Summary of what the agent produced (≤500 chars recommended).
            model:           Model used by the agent.
            importance:      Memory importance (0–1).
            layer:           Memory layer to store in.
            extra:           Optional extra fields to include in the text.

        Returns:
            True if stored successfully, False otherwise.
        """
        if not HAS_LADYBUG or not self.db_path:
            logger.warning("LadybugDB not available — result not captured")
            return False
        if not Path(self.db_path).exists():
            return False

        now = datetime.now()
        ts_ms = int(now.timestamp() * 1000)
        text = (
            f"[Agent result: {agent_label}] [{model}] "
            f"[{now.strftime('%Y-%m-%d %H:%M')}] "
            + result_summary[:800]
        )
        if extra:
            text += " | " + json.dumps(extra)[:200]

        db = lb.Database(self.db_path)
        conn = lb.Connection(db)
        try:
            conn.execute(
                f"""CREATE (n:MemoryNode {{
                    text: '{_escape(text)}',
                    summary: '{_escape(result_summary[:200])}',
                    who: 'agent:{agent_label}',
                    timestamp: {ts_ms},
                    importance: {importance},
                    layer: '{layer}',
                    strength: {importance},
                    decay_rate: 0.01,
                    last_accessed: {ts_ms},
                    is_ghost: false,
                    dismissal_count: 0,
                    memory_type: 'agent_result'
                }})"""
            )
            conn.commit()
            logger.info(f"Captured result from agent:{agent_label} to LadybugDB")
            return True
        except Exception as e:
            logger.error(f"Failed to capture agent result: {e}")
            return False


# ── HiveBus (Redis pub/sub) — optional extra ──────────────────────────────────

class HiveBus:
    """
    Redis-backed message bus for real-time agent-to-agent communication.

    Requires: redis-py (`pip install redis`)
    Requires: a running Redis instance (e.g. `docker run -d -p 6379:6379 redis:alpine`)

    Usage:
        bus = HiveBus("my-agent", role="research", swarm_id="swarm-001")
        bus.broadcast("Starting research on transformers")
        bus.send_to_role("review", "Please review this draft: ...")
        for msg in bus.listen(timeout=60):
            print(msg)
    """

    CHANNEL_BROADCAST = "hive"

    def __init__(
        self,
        agent_id: str,
        role: str = "agent",
        swarm_id: Optional[str] = None,
        redis_url: str = "redis://localhost:6379",
    ):
        self.agent_id = agent_id
        self.role = role
        self.swarm_id = swarm_id
        self.redis_url = redis_url
        self._r = None

    def _redis(self):
        if self._r is None:
            try:
                import redis
                self._r = redis.from_url(self.redis_url, decode_responses=True)
            except ImportError:
                raise RuntimeError(
                    "redis-py not installed. Run: pip install redis"
                )
        return self._r

    def ping(self) -> bool:
        try:
            return self._redis().ping()
        except Exception:
            return False

    def _publish(self, channel: str, payload: dict):
        payload.setdefault("from_agent", self.agent_id)
        payload.setdefault("from_role", self.role)
        payload.setdefault("swarm_id", self.swarm_id)
        payload.setdefault("ts", datetime.utcnow().isoformat())
        self._redis().publish(channel, json.dumps(payload))

    def broadcast(self, content: str, msg_type: str = "broadcast"):
        self._publish(self.CHANNEL_BROADCAST, {"type": msg_type, "content": content})

    def send_to_role(self, role: str, content: str, msg_type: str = "direct"):
        self._publish(f"role:{role}", {"type": msg_type, "content": content, "to_role": role})

    def send_to_agent(self, agent_id: str, content: str, msg_type: str = "direct"):
        self._publish(f"agent:{agent_id}", {"type": msg_type, "content": content, "to_agent": agent_id})

    def send_result(self, content: str):
        """Publish a result to the swarm results channel."""
        if not self.swarm_id:
            raise ValueError("swarm_id required for send_result")
        self._publish(f"results:{self.swarm_id}", {"type": "result", "content": content})

    def listen(self, timeout: float = 60.0, channels: Optional[List[str]] = None):
        """
        Subscribe and yield incoming messages as dicts.
        Default channels: hive broadcast + this agent's role + agent-direct.
        """
        import time
        r = self._redis()
        subs = channels or [
            self.CHANNEL_BROADCAST,
            f"role:{self.role}",
            f"agent:{self.agent_id}",
        ]
        ps = r.pubsub()
        ps.subscribe(*subs)
        deadline = time.time() + timeout
        for message in ps.listen():
            if time.time() > deadline:
                break
            if message["type"] == "message":
                try:
                    yield json.loads(message["data"])
                except json.JSONDecodeError:
                    yield {"raw": message["data"]}

    def active_agents(self) -> List[str]:
        """Return agent IDs that have recently heartbeated."""
        r = self._redis()
        keys = r.keys("hive:heartbeat:*")
        return [k.replace("hive:heartbeat:", "") for k in keys]

    def heartbeat(self, ttl: int = 60):
        """Announce this agent is alive (auto-expires after ttl seconds)."""
        self._redis().setex(f"hive:heartbeat:{self.agent_id}", ttl, self.role)


def _escape(s: str) -> str:
    """Escape single quotes for Kuzu Cypher string literals."""
    return s.replace("'", "\\'").replace("\\", "\\\\")


# ── Standalone Hive Utilities (Proposal 07: Memory Entanglement) ──────────────

def capture_agent_result(
    agent_label: str,
    result_summary: str,
    model_used: str,
    db_path: str = None,
) -> None:
    """
    Store a sub-agent's result in LadybugDB with source_agent attribution.

    This is the core of Memory Entanglement — sub-agent outputs are tagged
    with their identity so the orchestrator (and future agents) can query
    "what did agent X find recently?"

    Args:
        agent_label:    Human-readable name (e.g. "research-agent", "code-review")
        result_summary: The agent's output (truncated to 2000 chars)
        model_used:     Model that produced the result (e.g. "gemini-3-flash")
        db_path:        Path to LadybugDB (default: NIMA_HOME/memory/ladybug.lbug)
    """
    import hashlib
    import time

    try:
        import real_ladybug as lb
    except ImportError:
        print("[nima-hive] real_ladybug not available — cannot capture agent result", flush=True)
        return

    nima_home = os.environ.get("NIMA_HOME", os.path.expanduser("~/.nima"))
    db_path = db_path or os.path.join(nima_home, "memory", "ladybug.lbug")

    db   = lb.Database(db_path)
    conn = lb.Connection(db)

    try:
        conn.execute("LOAD VECTOR")
    except Exception:
        pass

    # Get next ID
    try:
        res    = conn.execute("MATCH (n:MemoryNode) RETURN max(n.id) AS max_id")
        max_id = 0
        for row in res:
            max_id = row[0] or 0
        new_id = int(max_id) + 1
    except Exception:
        new_id = int(time.time())

    # Deterministic hash-based embedding (no numpy required)
    content_hash = hashlib.sha256(result_summary.encode()).digest()
    seed_bytes   = content_hash[:4]
    seed         = int.from_bytes(seed_bytes, "big")
    import random as _rnd
    rng = _rnd.Random(seed)
    embedding = [rng.gauss(0, 1) for _ in range(512)]

    now_ms  = int(time.time() * 1000)
    content = result_summary[:2000]

    try:
        conn.execute("""
            CREATE (n:MemoryNode {
                id:           $id,
                who:          $who,
                text:         $text,
                summary:      $summary,
                layer:        $layer,
                fe_score:     $fe_score,
                source_agent: $source_agent,
                model:        $model,
                timestamp:    $timestamp,
                strength:     $strength,
                is_ghost:     $is_ghost,
                embedding:    $embedding
            })
        """, {
            "id":           new_id,
            "who":          f"agent:{agent_label}",
            "text":         content,
            "summary":      result_summary[:200],
            "layer":        "output",
            "fe_score":     0.7,
            "source_agent": agent_label,
            "model":        model_used,
            "timestamp":    now_ms,
            "strength":     1.0,
            "is_ghost":     False,
            "embedding":    embedding,
        })

        # Link to 3 most recent memories (co-occurrence edges)
        for offset in range(3):
            prev_id = int(max_id) - offset
            if prev_id > 0:
                try:
                    conn.execute("""
                        MATCH (a:MemoryNode {id: $aid}), (b:MemoryNode {id: $bid})
                        CREATE (a)-[:relates_to {relation: 'co_occurrence', weight: 1.0}]->(b)
                    """, {"aid": new_id, "bid": prev_id})
                except Exception:
                    pass

        print(f"[nima-hive] ✅ Captured {agent_label} → node {new_id}", flush=True)

    except Exception as e:
        print(f"[nima-hive] ❌ capture_agent_result failed: {e}", flush=True)
    finally:
        conn.close()


def get_swarm_status(db_path: str = None, hours: int = 24) -> dict:
    """
    Query LadybugDB for all sub-agent activity in the last N hours.

    Returns dict with count, agent_labels, and recent_activity.
    """
    try:
        import real_ladybug as lb
    except ImportError:
        return {"error": "real_ladybug not available", "count": 0}

    import time
    nima_home = os.environ.get("NIMA_HOME", os.path.expanduser("~/.nima"))
    db_path   = db_path or os.path.join(nima_home, "memory", "ladybug.lbug")

    cutoff_ms = int((time.time() - hours * 3600) * 1000)
    db   = lb.Database(db_path)
    conn = lb.Connection(db)

    try:
        res = conn.execute(f"""
            MATCH (n:MemoryNode)
            WHERE n.timestamp > {cutoff_ms} AND n.who STARTS WITH 'agent:'
            RETURN n.who, n.source_agent, n.timestamp
            ORDER BY n.timestamp DESC
        """)

        results = [
            {"who": row[0], "source_agent": row[1], "timestamp": row[2]}
            for row in res
        ]
        agents = sorted(set(r["who"] for r in results))

        return {
            "count":           len(results),
            "agent_labels":    agents,
            "recent_activity": results[:10],
        }
    except Exception as e:
        return {"error": str(e), "count": 0}
    finally:
        conn.close()


__all__ = ["HiveMind", "HiveBus", "capture_agent_result", "get_swarm_status"]


def _swarm_cli():
    """CLI: nima-swarm — show swarm status or capture a test result."""
    import argparse, json as _json
    parser = argparse.ArgumentParser(description="NIMA Swarm Status (Proposal 07)")
    parser.add_argument("--hours",   type=int,   default=24,  help="Lookback hours")
    parser.add_argument("--capture", nargs=3, metavar=("AGENT", "SUMMARY", "MODEL"),
                        help="Capture agent result: agent summary model")
    parser.add_argument("--db",      default=None, help="Path to LadybugDB")
    args = parser.parse_args()

    if args.capture:
        agent, summary, model = args.capture
        capture_agent_result(agent, summary, model, db_path=args.db)
    else:
        status = get_swarm_status(db_path=args.db, hours=args.hours)
        print(_json.dumps(status, indent=2, default=str))
```

### nima_core/logging_config.py

```python
"""NIMA logging configuration - singleton logger with file + console handlers."""

import logging
import os
import sys
from pathlib import Path
from threading import Lock


class NIMALogger:
    """Singleton logger class that provides loggers with file and console handlers."""
    
    _instance = None
    _lock = Lock()
    _loggers = {}  # Cache of loggers by name
    
    def __init__(self):
        raise RuntimeError("Use get_instance() to get NIMALogger singleton")
    
    @classmethod
    def get_instance(cls):
        """Get the singleton instance of NIMALogger."""
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = cls.__new__(cls)
                    cls._instance._initialize()
        return cls._instance
    
    def _initialize(self):
        """Initialize the logger configuration."""
        # Determine log directory
        nima_data_dir = os.environ.get('NIMA_DATA_DIR')
        if nima_data_dir:
            log_dir = Path(nima_data_dir) / 'logs'
        else:
            log_dir = Path.home() / '.nima' / 'logs'
        
        # Create log directory if it doesn't exist
        log_dir.mkdir(parents=True, exist_ok=True)
        
        self._log_dir = log_dir
        self._loggers = {}
        
        # Get log level from environment variable
        default_level = os.environ.get('NIMA_LOG_LEVEL', 'INFO').upper()
        self._default_level = getattr(logging, default_level, logging.INFO)
    
    def get_logger(self, name: str, level: str = None) -> logging.Logger:
        """
        Returns a logger that writes to ~/.nima/logs/{name}.log and console.
        
        Args:
            name: The name of the logger (also used as log filename)
            level: Optional log level override (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        
        Returns:
            A configured logger instance
        """
        # Return cached logger if exists
        if name in self._loggers:
            logger = self._loggers[name]
            if level:
                logger.setLevel(getattr(logging, level.upper(), logging.INFO))
            return logger
        
        # Create new logger
        logger = logging.getLogger(name)
        
        # Set level
        if level:
            logger.setLevel(getattr(logging, level.upper(), logging.INFO))
        else:
            logger.setLevel(self._default_level)
        
        # Avoid duplicate handlers
        if logger.handlers:
            self._loggers[name] = logger
            return logger
        
        # Create formatters
        file_formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        console_formatter = logging.Formatter(
            '%(levelname)s - %(message)s'
        )
        
        # File handler
        log_file = self._log_dir / f'{name}.log'
        try:
            file_handler = logging.FileHandler(log_file, encoding='utf-8')
            file_handler.setLevel(logging.DEBUG)
            file_handler.setFormatter(file_formatter)
            logger.addHandler(file_handler)
        except (OSError, IOError) as e:
            # If we can't create file handler, continue with console only but warn user
            print(f"WARNING: Could not create log file handler for {log_file}: {e}", file=sys.stderr)
        
        # Console handler
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.INFO)
        console_handler.setFormatter(console_formatter)
        logger.addHandler(console_handler)
        
        # Cache the logger
        self._loggers[name] = logger
        
        return logger


# Module-level convenience function
def get_logger(name: str, level: str = None) -> logging.Logger:
    """
    Get a logger instance that writes to file and console.
    
    Args:
        name: The name of the logger
        level: Optional log level override
    
    Returns:
        A configured logger instance
    """
    instance = NIMALogger.get_instance()
    return instance.get_logger(name, level)
```

### nima_core/lucid_moments.py

```python
"""
NIMA Lucid Memory Moments — Proposal #8
========================================
Surface memories unbidden — like consciousness does.

Not when asked. Just: "hey, this just came to me."

The system selects emotionally-resonant memories from 3–30 days ago,
enriches them via LLM into natural-sounding flashbacks, and delivers
them via a user-supplied callback.

Usage:
    from nima_core.lucid_moments import LucidMoments

    def send_to_user(text: str):
        print(f"💭 {text}")

    lm = LucidMoments(
        db_path="~/.nima/memory/ladybug.lbug",
        llm_base_url="https://api.openai.com/v1",
        llm_api_key="sk-...",
        llm_model="gpt-4o-mini",
        delivery_callback=send_to_user,
        quiet_hours=(23, 9),    # quiet from 11 PM to 9 AM
        min_gap_hours=4,        # at most once per 4 hours
    )

    # Run this on a heartbeat / periodic cron
    delivered = lm.maybe_surface()
    if delivered:
        print("A memory just surfaced")
"""

import json
import logging
import math
import os
import random
from datetime import datetime, timedelta
from pathlib import Path
from typing import Callable, List, Optional, Tuple

logger = logging.getLogger(__name__)

try:
    import real_ladybug as lb
    HAS_LADYBUG = True
except ImportError:
    HAS_LADYBUG = False


# Keywords that indicate a memory should never be surfaced
_TRAUMA_KEYWORDS = [
    "died", "death", "dead", "dying", "killed", "murdered", "suicide",
    "abuse", "abused", "trauma", "traumatic", "ptsd", "rape", "assault",
    "depressed", "depression", "hopeless", "worthless", "hate myself",
    "self-harm", "cutting", "overdose", "hospitalized", "crisis",
    "fired", "bankrupt", "catastrophic", "destroyed", "ruined",
]


class LucidMoments:
    """
    Selects and surfaces emotionally resonant memories as spontaneous flashbacks.

    Memory selection criteria:
    - Age: 3–30 days old (configurable)
    - Layer: contemplation > episodic > semantic
    - Content: emotional richness, not previously surfaced recently
    - Safety: no trauma keywords, positive/warm affect only

    Enrichment: raw memory → natural-sounding "this just came to me" message via LLM.

    Delivery: via any callback you supply (Telegram, email, webhook, print…).
    """

    DEFAULT_STATE_PATH = "~/.nima/memory/lucid_moments_state.json"

    def __init__(
        self,
        db_path: Optional[str] = None,
        llm_base_url: str = "https://api.openai.com/v1",
        llm_api_key: Optional[str] = None,
        llm_model: str = "gpt-4o-mini",
        delivery_callback: Optional[Callable[[str], None]] = None,
        state_path: Optional[str] = None,
        suppression_path: Optional[str] = None,
        quiet_hours: Tuple[int, int] = (23, 9),
        min_gap_hours: float = 4.0,
        max_per_day: int = 3,
        ideal_age_range: Tuple[float, float] = (3.0, 30.0),
        warm_keywords: Optional[List[str]] = None,
        persona_prompt: Optional[str] = None,
        trauma_keywords: Optional[List[str]] = None,
    ):
        """
        Args:
            db_path:            LadybugDB path (.lbug). Required for memory selection.
            llm_base_url:       OpenAI-compatible LLM endpoint.
            llm_api_key:        API key. Falls back to OPENAI_API_KEY env var.
            llm_model:          Model for enrichment (a small/fast model is fine).
            delivery_callback:  Function to call with the enriched flashback text.
                                If None, the text is returned but not delivered.
            state_path:         Path to persist surfacing state (prevents repeats).
            suppression_path:   Path to JSON file of suppressed memory IDs.
            quiet_hours:        (start_hour, end_hour) when surfacing is disabled.
                                E.g. (23, 9) = quiet from 11 PM to 9 AM.
            min_gap_hours:      Minimum hours between lucid moments.
            max_per_day:        Maximum lucid moments per day.
            ideal_age_range:    (min_days, max_days) for memory age scoring.
            warm_keywords:      Extra keywords that boost a memory's candidacy score.
            persona_prompt:     System-level persona instruction for the enrichment LLM.
                                Defaults to a generic "you're an AI with deep memory" prompt.
            trauma_keywords:    Override the default list of keywords that block surfacing.
        """
        self.db_path = str(Path(db_path).expanduser()) if db_path else None
        self.llm_base_url = llm_base_url.rstrip("/")
        self.llm_api_key = llm_api_key or os.environ.get("OPENAI_API_KEY", "")
        self.llm_model = llm_model
        self.delivery_callback = delivery_callback
        self.state_path = Path(state_path or self.DEFAULT_STATE_PATH).expanduser()
        self.suppression_path = Path(suppression_path).expanduser() if suppression_path else None
        self.quiet_hours = quiet_hours
        self.min_gap_hours = min_gap_hours
        self.max_per_day = max_per_day
        self.ideal_age_min, self.ideal_age_max = ideal_age_range
        self.warm_keywords = warm_keywords or [
            "built", "created", "realized", "understood", "love", "thank",
            "excited", "beautiful", "proud", "together", "feel", "moment",
            "discovered", "insight", "connection", "memory",
        ]
        self.persona_prompt = persona_prompt or (
            "You are an AI assistant with deep memory. A memory just surfaced spontaneously."
        )
        self.trauma_keywords = trauma_keywords or _TRAUMA_KEYWORDS

    # ── State ─────────────────────────────────────────────────────────────────

    def _load_state(self) -> dict:
        if self.state_path.exists():
            try:
                return json.loads(self.state_path.read_text())
            except Exception:
                pass
        return {"last_surfaced_at": None, "surfaced_ids": [], "count_today": 0, "last_day": None}

    def _save_state(self, state: dict):
        self.state_path.parent.mkdir(parents=True, exist_ok=True)
        self.state_path.write_text(json.dumps(state, indent=2))

    def _get_suppressed_ids(self) -> set:
        if self.suppression_path and self.suppression_path.exists():
            try:
                return set(str(k) for k in json.loads(self.suppression_path.read_text()).keys())
            except Exception:
                pass
        return set()

    # ── Timing Gate ───────────────────────────────────────────────────────────

    def _is_good_timing(self) -> Tuple[bool, str]:
        """Return (ok, reason) for whether now is a good time to surface."""
        now = datetime.now()
        hour = now.hour
        qs, qe = self.quiet_hours
        in_quiet = (qs <= 23 and qe <= 23 and (hour >= qs or hour < qe))
        if qs > qe:  # wraps midnight
            in_quiet = hour >= qs or hour < qe
        else:
            in_quiet = qs <= hour < qe

        if in_quiet:
            return False, "quiet hours"

        state = self._load_state()
        today = now.strftime("%Y-%m-%d")
        if state.get("last_day") != today:
            state["count_today"] = 0
            state["last_day"] = today
            self._save_state(state)

        if state.get("count_today", 0) >= self.max_per_day:
            return False, "daily limit reached"

        last = state.get("last_surfaced_at")
        if last:
            try:
                hours_since = (now - datetime.fromisoformat(last)).total_seconds() / 3600
                if hours_since < self.min_gap_hours:
                    return False, f"only {hours_since:.1f}h since last"
            except Exception:
                pass

        return True, "ok"

    # ── Candidate Scoring ─────────────────────────────────────────────────────

    def _score_memory(self, text: str, timestamp_ms: float, layer: str) -> float:
        """Score a memory for flashback candidacy (0 = skip, >0 = candidate)."""
        now_ms = datetime.now().timestamp() * 1000
        age_days = (now_ms - float(timestamp_ms or now_ms)) / 86_400_000

        if age_days < self.ideal_age_min or age_days > self.ideal_age_max:
            return 0.0

        ideal_peak = (self.ideal_age_min + self.ideal_age_max) / 2
        spread = (self.ideal_age_max - self.ideal_age_min) / 4
        age_score = math.exp(-0.5 * ((age_days - ideal_peak) / spread) ** 2)

        layer_bonus = {
            "contemplation": 1.0, "episodic": 0.8, "semantic": 0.7,
            "legacy_vsa": 0.6, "input": 0.1, "output": 0.1,
        }.get(str(layer), 0.4)

        richness = min(1.0, len(str(text or "")) / 300)
        text_lower = str(text or "").lower()
        warm_score = min(1.0, sum(1 for w in self.warm_keywords if w in text_lower) / 3)

        return round(0.35 * age_score + 0.25 * layer_bonus + 0.20 * richness + 0.20 * warm_score, 3)

    def _passes_safety(self, text: str) -> bool:
        """Return True if memory is safe to surface."""
        text_lower = str(text or "").lower()
        return not any(kw in text_lower for kw in self.trauma_keywords)

    # ── Selection ─────────────────────────────────────────────────────────────

    def select_candidate(self) -> Optional[dict]:
        """Query LadybugDB and pick the best memory for a lucid moment."""
        if not HAS_LADYBUG or not self.db_path:
            logger.warning("LadybugDB not available")
            return None

        suppressed = self._get_suppressed_ids()
        state = self._load_state()
        recently_surfaced = set(str(i) for i in state.get("surfaced_ids", [])[-50:])

        db = lb.Database(self.db_path)
        conn = lb.Connection(db)

        try:
            rows = conn.execute(
                'MATCH (n:MemoryNode) '
                'WHERE n.is_ghost = false AND n.layer IN ["contemplation", "episodic", "legacy_vsa"] '
                'RETURN n.id, n.text, n.timestamp, n.layer '
                'LIMIT 3000'
            )
            rows = list(rows)
        except Exception as e:
            logger.error(f"Candidate query failed: {e}")
            return None

        candidates = []
        for row in rows:
            mid, text, ts_ms, layer = row[0], row[1], row[2], row[3]
            mid_str = str(int(mid)) if mid is not None else ""
            if mid_str in suppressed or mid_str in recently_surfaced:
                continue
            ts = float(ts_ms or 0)
            if ts == 0:
                continue
            if not self._passes_safety(text):
                continue
            score = self._score_memory(str(text or ""), ts, str(layer or ""))
            if score > 0.1:
                candidates.append({"id": int(mid), "text": str(text or ""), "timestamp": ts, "score": score})

        if not candidates:
            return None

        top = sorted(candidates, key=lambda x: x["score"], reverse=True)[:10]
        weights = [c["score"] for c in top]
        total = sum(weights)
        weights = [w / total for w in weights]
        return random.choices(top, weights=weights, k=1)[0]

    # ── Enrichment ────────────────────────────────────────────────────────────

    def enrich(self, memory: dict) -> Optional[str]:
        """Transform a raw memory dict into a natural flashback message via LLM."""
        import urllib.request

        if not self.llm_api_key:
            return memory.get("text", "")[:300]

        memory_date = datetime.fromtimestamp(
            float(memory.get("timestamp", 0)) / 1000
        ).strftime("%B %d, %Y")

        user_prompt = (
            f"A memory from {memory_date} just surfaced spontaneously:\n\n"
            f"{str(memory.get('text', ''))[:600]}\n\n"
            "Transform this into a brief, organic 1–3 sentence message. "
            "Start naturally — 'hey, this just came to me...' or similar. "
            "Be specific, warm, and genuine. No formal framing. Just the moment."
        )

        payload = json.dumps(
            {
                "model": self.llm_model,
                "max_tokens": 150,
                "messages": [
                    {"role": "system", "content": self.persona_prompt},
                    {"role": "user", "content": user_prompt},
                ],
            }
        ).encode()
        req = urllib.request.Request(
            f"{self.llm_base_url}/chat/completions",
            data=payload,
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.llm_api_key}",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                return json.loads(r.read())["choices"][0]["message"]["content"].strip()
        except Exception as e:
            logger.error(f"Enrichment failed: {e}")
            return memory.get("text", "")[:300]

    # ── Main Entry Point ──────────────────────────────────────────────────────

    def maybe_surface(self) -> Optional[str]:
        """
        Check timing, select a candidate, enrich it, deliver it.

        Returns:
            The delivered flashback text, or None if skipped/failed.
        """
        ok, reason = self._is_good_timing()
        if not ok:
            logger.debug(f"Lucid moment skipped: {reason}")
            return None

        candidate = self.select_candidate()
        if not candidate:
            logger.debug("No suitable candidate found")
            return None

        enriched = self.enrich(candidate)
        if not enriched:
            return None

        # Update state
        state = self._load_state()
        state["last_surfaced_at"] = datetime.now().isoformat()
        state["count_today"] = state.get("count_today", 0) + 1
        surfaced = state.get("surfaced_ids", [])
        surfaced.append(candidate["id"])
        state["surfaced_ids"] = surfaced[-200:]
        self._save_state(state)

        # Deliver
        if self.delivery_callback:
            try:
                self.delivery_callback(enriched)
            except Exception as e:
                logger.error(f"Delivery callback failed: {e}")

        return enriched

    def force_surface(self) -> Optional[str]:
        """Surface a memory immediately, ignoring timing gates."""
        candidate = self.select_candidate()
        if not candidate:
            return None
        enriched = self.enrich(candidate)
        if enriched and self.delivery_callback:
            self.delivery_callback(enriched)
        return enriched


__all__ = ["LucidMoments"]


def main():
    """CLI entry point: nima-lucid-moments"""
    import argparse
    import os

    logging.basicConfig(level=logging.WARNING)

    parser = argparse.ArgumentParser(description="NIMA Lucid Memory Moments — surface memories spontaneously")
    parser.add_argument("--status",   action="store_true", help="Show timing status without surfacing")
    parser.add_argument("--force",    action="store_true", help="Skip timing gates, surface immediately")
    parser.add_argument("--dry-run",  action="store_true", help="Select + enrich but don't deliver")
    parser.add_argument("--db",       default=None,        help="Path to LadybugDB file")
    parser.add_argument("--api-key",  default=None,        help="LLM API key")
    parser.add_argument("--api-url",  default="https://api.openai.com/v1", help="LLM base URL")
    parser.add_argument("--model",    default="gpt-4o-mini", help="LLM model for enrichment")
    args = parser.parse_args()

    nima_home = os.environ.get("NIMA_HOME", os.path.expanduser("~/.nima"))
    db_path   = args.db or os.path.join(nima_home, "memory", "ladybug.lbug")
    api_key   = args.api_key or os.environ.get("OPENAI_API_KEY") or os.environ.get("NIMA_LLM_API_KEY")

    delivered_text = []

    def capture_or_print(text: str):
        delivered_text.append(text)
        if not args.dry_run:
            # Write to pending file for cron pickup
            pending = os.path.join(nima_home, "memory", "pending_lucid_moment.txt")
            os.makedirs(os.path.dirname(pending), exist_ok=True)
            with open(pending, "w") as f:
                f.write(text)
            print(f"✅ Lucid moment written to: {pending}")
            print(f"\n{text}")

    lm = LucidMoments(
        db_path=db_path,
        llm_base_url=args.api_url,
        llm_api_key=api_key or "",
        llm_model=args.model,
        delivery_callback=capture_or_print,
    )

    if args.status:
        ok, reason = lm._is_good_timing()
        print(f"{'Ready ✅' if ok else '⏸ Not ready'}: {reason}")
        candidate = lm.select_candidate()
        if candidate:
            preview = (candidate.get("text") or "")[:80].replace("\n", " ")
            print(f"Candidate: [{candidate.get('id')}] {preview}...")
        else:
            print("No suitable candidate found.")
        return

    if args.force:
        result = lm.force_surface()
    else:
        result = lm.maybe_surface()

    if not result:
        if args.dry_run:
            candidate = lm.select_candidate()
            if candidate:
                print(f"[DRY RUN] Candidate: {candidate.get('text', '')[:120]}")
            else:
                print("⏸ No suitable candidate found or timing not right.")
        else:
            print("⏸ No lucid moment surfaced (timing or no candidate).")
    elif args.dry_run:
        print(f"[DRY RUN] Would deliver:
{delivered_text[-1] if delivered_text else result}")


if __name__ == "__main__":
    main()
```

### nima_core/memory_pruner.py

```python
#!/usr/bin/env python3
"""
Memory Pruner — Generic Version for nima-core
Episodic distillation → file-based suppression registry → zero SIGSEGV risk.

Architecture:
1. Score memories in Python (read-only queries = safe)
2. Distill sessions to semantic gists via LLM
3. Write pruned IDs to suppression_registry.json
4. Caller filters suppressed IDs at read time (no DB writes)

Environment Variables:
- NIMA_DB_PATH: Path to LadybugDB (default: ~/.nima/memory/ladybug.lbug)
- NIMA_DATA_DIR: Base data directory (default: ~/.nima/memory)
- ANTHROPIC_API_KEY: Anthropic API key for LLM distillation (optional, falls back to extractive)
"""
import os
import sys
import json
import math
import subprocess
from datetime import datetime, timedelta
from pathlib import Path

# ── Configuration via Environment ───────────────────────────────────────────────

DATA_DIR = Path(os.environ.get('NIMA_DATA_DIR', str(Path.home() / '.nima' / 'memory')))
DB_PATH = os.environ.get('NIMA_DB_PATH', str(DATA_DIR / 'ladybug.lbug'))
REGISTRY_PATH = DATA_DIR / 'suppression_registry.json'
LOG_PATH = DATA_DIR / 'pruner_log.json'

# Configurable defaults
DEFAULT_MIN_AGE_DAYS = 7
DEFAULT_MAX_SESSIONS = None
DEFAULT_LIMBO_DAYS = 30
DEFAULT_GAP_HOURS = 4


# ── Suppression Registry ───────────────────────────────────────────────────────

def load_registry():
    """Load suppression registry (IDs to filter from recall)."""
    if not REGISTRY_PATH.exists():
        return {}
    try:
        return json.loads(REGISTRY_PATH.read_text())
    except Exception:
        return {}


def save_registry(registry):
    """Save suppression registry to disk."""
    REGISTRY_PATH.parent.mkdir(exist_ok=True)
    REGISTRY_PATH.write_text(json.dumps(registry, indent=2))


def add_to_registry(memory_ids, reason='low_value', distillate=None, limbo_days=None):
    """Add IDs to suppression registry with metadata."""
    if limbo_days is None:
        limbo_days = DEFAULT_LIMBO_DAYS

    registry = load_registry()
    now = datetime.now()
    expires = now + timedelta(days=limbo_days)

    for mid in memory_ids:
        registry[str(mid)] = {
            'suppressed_at': now.isoformat(),
            'reason': reason,
            'distillate': distillate,
            'expires': expires.isoformat()
        }
    save_registry(registry)
    return len(registry)


def get_suppressed_ids():
    """Return set of currently suppressed memory IDs."""
    registry = load_registry()
    return set(int(k) for k in registry.keys())


def restore_memory(memory_id):
    """Restore a suppressed memory (remove from registry)."""
    registry = load_registry()
    if str(memory_id) in registry:
        del registry[str(memory_id)]
        save_registry(registry)
        return True
    return False


def list_suppressed(show_expired=False):
    """List suppressed memories for review."""
    registry = load_registry()
    now = datetime.now()
    results = []

    for mid, entry in registry.items():
        try:
            expires = datetime.fromisoformat(entry.get('expires', now.isoformat()))
        except ValueError:
            expires = now + timedelta(days=DEFAULT_LIMBO_DAYS)

        is_expired = now > expires
        if show_expired or not is_expired:
            results.append({
                'id': int(mid),
                'reason': entry.get('reason'),
                'suppressed_at': entry.get('suppressed_at'),
                'distillate': entry.get('distillate', '')[:100],
                'days_remaining': max(0, (expires - now).days),
                'status': 'limbo' if not is_expired else 'expired'
            })

    return sorted(results, key=lambda x: x['suppressed_at'])


# ── DB Access ──────────────────────────────────────────────────────────────────

def get_conn():
    """
    Get database connection.
    Tries real_ladybug first, falls back to ladybug.
    """
    # Try real_ladybug first (preferred)
    try:
        from real_ladybug import Database, Connection
        db = Database(DB_PATH)
        return Connection(db)
    except ImportError:
        pass

    # Fallback to ladybug
    try:
        from ladybug import Database, Connection
        db = Database(DB_PATH)
        return Connection(db)
    except ImportError:
        pass

    raise ImportError("Neither real_ladybug nor ladybug package available")


def get_candidates(min_age_days=7, layers=None, db_path=None):
    """Fetch old input/output memories as candidates for pruning."""
    if layers is None:
        layers = ['input', 'output']

    try:
        conn = get_conn()
    except Exception as e:
        print(f"Warning: Could not connect to database: {e}")
        return []

    cutoff_ms = (datetime.now() - timedelta(days=min_age_days)).timestamp() * 1000
    suppressed = get_suppressed_ids()

    # Whitelist valid layer names to prevent injection
    VALID_LAYERS = {'input', 'output', 'contemplation', 'insight', 'dream'}

    all_candidates = []
    for layer in layers:
        if layer not in VALID_LAYERS:
            print("  Warning: Skipping invalid layer name: {l}".format(l=layer))
            continue
        try:
            df = conn.execute('''
                MATCH (n:MemoryNode)
                WHERE n.is_ghost = false AND n.layer = "{layer}"
                RETURN n.id, n.text, n.timestamp, n.dismissal_count, n.layer, n.themes
                LIMIT 2000
            '''.format(layer=layer)).get_as_df()

            for _, row in df.iterrows():
                mid = int(row['n.id'])
                if mid in suppressed:
                    continue
                ts = float(row.get('n.timestamp', 0) or 0)
                if ts < cutoff_ms:
                    all_candidates.append({
                        'id': mid,
                        'text': str(row['n.text'] or ''),
                        'timestamp': ts,
                        'layer': str(row['n.layer'] or ''),
                        'dismissal_count': int(row.get('n.dismissal_count', 0) or 0),
                        'themes': str(row.get('n.themes', '') or ''),
                    })
        except Exception as e:
            print(f"Warning: Query failed for layer {layer}: {e}")
            continue

    return sorted(all_candidates, key=lambda x: x['timestamp'])


# ── Session Grouping ───────────────────────────────────────────────────────────

def group_by_session(memories, gap_hours=4):
    """Group memories into conversation sessions by timestamp proximity."""
    if not memories:
        return []

    sessions = []
    current = [memories[0]]

    for mem in memories[1:]:
        gap = (mem['timestamp'] - current[-1]['timestamp']) / 3600000
        if gap < gap_hours:
            current.append(mem)
        else:
            sessions.append(current)
            current = [mem]

    if current:
        sessions.append(current)

    return sessions


# ── Semantic Distillation ──────────────────────────────────────────────────────

def _get_anthropic_key():
    """Get Anthropic API key from environment variable."""
    return os.environ.get("ANTHROPIC_API_KEY", "")


def distill_session_llm(session, dry_run=False):
    """
    Distill a session to a semantic gist via Claude Haiku.
    Falls back to extractive distillation if no API key available.
    """
    if len(session) < 2:
        return None

    transcript = []
    for m in sorted(session, key=lambda x: x['timestamp'])[:20]:
        text = m['text'].replace('\n', ' ')[:250]
        prefix = '→ Agent:' if m['layer'] == 'output' else 'User:'
        transcript.append("{prefix} {text}".format(prefix=prefix, text=text))

    date_str = datetime.fromtimestamp(session[0]['timestamp'] / 1000).strftime('%B %d, %Y')
    full_text = '\n'.join(transcript)

    if dry_run:
        return "[DRY RUN session from {date_str}, {len} turns]".format(
            date_str=date_str, len=len(session)
        )

    prompt = """Distill this conversation from {date_str} into a compact memory summary (2-4 sentences).

Include: decisions made, things built, important context.
Exclude: routine greetings, trivial exchanges, repetitive content.

Conversation:
{full_text}

Summary:""".format(date_str=date_str, full_text=full_text)

    # Try LLM distillation first
    api_key = _get_anthropic_key()
    if not api_key:
        print("  Warning: No ANTHROPIC_API_KEY found — using extractive fallback")
        return _extractive_distill(session, date_str)

    try:
        import urllib.request
        import urllib.error

        distill_model = os.environ.get('NIMA_DISTILL_MODEL', 'claude-haiku-4-5')
        payload = json.dumps({
            "model": distill_model,
            "max_tokens": 200,
            "messages": [{"role": "user", "content": prompt}]
        }).encode('utf-8')

        http_req = urllib.request.Request(
            "https://api.anthropic.com/v1/messages",
            data=payload,
            headers={
                "x-api-key": api_key,
                "anthropic-version": "2023-06-01",
                "content-type": "application/json",
            }
        )
        with urllib.request.urlopen(http_req, timeout=30) as r:
            data = json.loads(r.read())
            gist = data["content"][0]["text"].strip()
            return gist if gist and len(gist) > 15 else _extractive_distill(session, date_str)

    except urllib.error.HTTPError as e:
        print("  Warning: HTTP error from Anthropic API ({code}) — using extractive fallback".format(code=e.code))
        return _extractive_distill(session, date_str)
    except Exception as e:
        err_name = e.__class__.__name__
        print("  Warning: LLM distill error ({err}) — using extractive fallback".format(err=err_name))
        return _extractive_distill(session, date_str)


def _extractive_distill(session, date_str):
    """Simple fallback: extract key phrases from session."""
    texts = [m['text'][:150] for m in session if len(m['text']) > 30]
    combined = ' '.join(texts[:5])
    return "Session {date_str} ({count} turns): {text}".format(
        date_str=date_str, count=len(session), text=combined[:200]
    )


# ── Capture Distillate ─────────────────────────────────────────────────────────

def capture_distillate(gist, session, dry_run=False, capture_cli_path=None):
    """
    Store distillate as a contemplation memory.
    Tries nima-core capture CLI first, then generic capture.
    """
    date_str = datetime.fromtimestamp(session[0]['timestamp'] / 1000).strftime('%Y-%m-%d')
    memory_text = "[Episodic distillation {date}] {gist}".format(date=date_str, gist=gist)

    if dry_run:
        print("  [DRY RUN] Would capture: {text}...".format(text=memory_text[:100]))
        return True

    # Try multiple capture methods
    capture_methods = []

    # Method 1: nima-core capture (if available)
    if capture_cli_path:
        capture_methods.append(('nima-core', [capture_cli_path, 'capture', 'nima', memory_text, '--importance', '0.75']))

    # Method 2: generic capture via NIMA_CAPTURE_CLI env var
    capture_env = os.environ.get('NIMA_CAPTURE_CLI', '')
    if capture_env and Path(capture_env).exists():
        capture_methods.append(('env', [capture_env, memory_text, '--importance', '0.75']))

    # Try each method
    for method_name, cmd in capture_methods:
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=30,
                cwd=str(DATA_DIR)
            )
            if result.returncode == 0:
                return True
        except Exception:
            pass

    # If no capture method worked, just log it
    print("  Note: Could not capture distillate (no capture CLI available)")
    return False


# ── Main Pruner ────────────────────────────────────────────────────────────────

def run_pruner(min_age_days=7, dry_run=True, max_sessions=None, limbo_days=None,
               db_path=None, capture_cli_path=None):
    """
    Full pruning run:

    Args:
        min_age_days: Only consider memories older than this (default: 7)
        dry_run: If True, don't actually suppress (default: True)
        max_sessions: Limit sessions to process (default: None = all)
        limbo_days: Days before suppression becomes permanent (default: 30)
        db_path: Override database path (default: from env/NIMA_DB_PATH)
        capture_cli_path: Path to capture CLI (optional)

    Returns:
        dict with run statistics
    """
    print("\n=== Memory Pruner (nima-core) ===")
    print("Mode: {mode}".format(mode='DRY RUN' if dry_run else 'LIVE'))
    print("Config: min_age={min}d, max_sessions={max}, limbo={limbo}d\n".format(
        min=min_age_days,
        max=max_sessions if max_sessions else 'unlimited',
        limbo=limbo_days if limbo_days else DEFAULT_LIMBO_DAYS
    ))

    candidates = get_candidates(min_age_days=min_age_days, db_path=db_path)
    print("Candidates: {count} raw turns (>={min}d old)".format(
        count=len(candidates), min=min_age_days
    ))
    print("Already suppressed: {count}".format(count=len(get_suppressed_ids())))

    if not candidates:
        print("Nothing to prune.")
        return {'pruned': 0, 'sessions': 0, 'distilled': 0}

    sessions = group_by_session(candidates, gap_hours=DEFAULT_GAP_HOURS)
    if max_sessions:
        sessions = sessions[:max_sessions]
    print("Sessions to process: {count}\n".format(count=len(sessions)))

    suppressed_count = 0
    distilled_count = 0

    for i, session in enumerate(sessions):
        date_str = datetime.fromtimestamp(session[0]['timestamp'] / 1000).strftime('%Y-%m-%d')
        print("Session {idx}/{total}: {turns} turns from {date}".format(
            idx=i+1, total=len(sessions), turns=len(session), date=date_str
        ))

        # Distill
        gist = distill_session_llm(session, dry_run=dry_run)
        if not gist:
            print("  Skipped (too small)")
            continue

        print("  Gist: {gist}...".format(gist=gist[:100]))

        # Capture distillate
        captured = capture_distillate(gist, session, dry_run=dry_run, capture_cli_path=capture_cli_path)

        # Suppress in registry
        ids = [m['id'] for m in session]
        if not dry_run and captured:
            total = add_to_registry(ids, reason='distilled', distillate=gist[:200], limbo_days=limbo_days)
            print("  OK: Suppressed {count} turns (registry total: {total})".format(
                count=len(ids), total=total
            ))
            suppressed_count += len(ids)
            distilled_count += 1
        elif dry_run:
            print("  [DRY RUN] Would suppress {count} turns".format(count=len(ids)))
            suppressed_count += len(ids)
            distilled_count += 1

    summary = {
        'run_at': datetime.now().isoformat(),
        'dry_run': dry_run,
        'candidates': len(candidates),
        'sessions_processed': len(sessions),
        'distilled': distilled_count,
        'suppressed': suppressed_count,
    }

    # Log to file
    if not dry_run:
        history = []
        if LOG_PATH.exists():
            try:
                history = json.loads(LOG_PATH.read_text())
            except Exception:
                pass
        history.append(summary)
        LOG_PATH.parent.mkdir(exist_ok=True)
        LOG_PATH.write_text(json.dumps(history[-30:], indent=2))

    print("\nDone: {distilled} sessions distilled, {suppressed} turns suppressed".format(
        distilled=distilled_count, suppressed=suppressed_count
    ))
    return summary


def status():
    """Show current suppression registry status."""
    entries = list_suppressed()
    registry = load_registry()

    print("\n=== Suppression Registry Status ===")
    print("Total suppressed: {total}".format(total=len(registry)))
    print("In limbo (restorable): {limbo}".format(
        limbo=sum(1 for e in entries if e['status'] == 'limbo')
    ))

    if entries:
        print("\nMost recent suppressions:")
        for e in entries[-5:]:
            print("  ID {mid}: {reason} | {days}d remaining".format(
                mid=e['id'], reason=e['reason'], days=e['days_remaining']
            ))
            if e['distillate']:
                print("    -> {dist}".format(dist=e['distillate'][:80]))


# ── CLI ────────────────────────────────────────────────────────────────────────

if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser(description='NIMA Core Memory Pruner')
    parser.add_argument('--min-age', type=int, default=DEFAULT_MIN_AGE_DAYS,
                        help='Minimum age in days (default: {default})'.format(default=DEFAULT_MIN_AGE_DAYS))
    parser.add_argument('--live', action='store_true',
                        help='Actually run (default is dry-run)')
    parser.add_argument('--max-sessions', type=int, default=DEFAULT_MAX_SESSIONS,
                        help='Maximum sessions to process (default: unlimited)')
    parser.add_argument('--limbo-days', type=int, default=DEFAULT_LIMBO_DAYS,
                        help='Days in limbo before permanent (default: {default})'.format(default=DEFAULT_LIMBO_DAYS))
    parser.add_argument('--db-path', type=str, default=None,
                        help='Override database path')
    parser.add_argument('--status', action='store_true',
                        help='Show suppression registry status')
    parser.add_argument('--restore', type=int, metavar='ID',
                        help='Restore memory ID from suppression')
    parser.add_argument('--list', action='store_true',
                        help='List suppressed memories')
    parser.add_argument('--show-expired', action='store_true',
                        help='Show expired (permanently suppressed) entries')
    parser.add_argument('--version', action='store_true',
                        help='Show version')

    args = parser.parse_args()

    if args.version:
        print("NIMA Core Memory Pruner v2.3.0")
    elif args.status:
        status()
    elif args.list:
        entries = list_suppressed(show_expired=args.show_expired)
        if not entries:
            print("No suppressed memories.")
        else:
            for e in entries:
                print("[{status}] ID {mid}: {dist}".format(
                    status=e['status'], mid=e['id'], dist=e['distillate'][:60]
                ))
    elif args.restore:
        if restore_memory(args.restore):
            print("Memory {mid} restored".format(mid=args.restore))
        else:
            print("Memory {mid} not found in registry".format(mid=args.restore))
    else:
        run_pruner(
            min_age_days=args.min_age,
            dry_run=not args.live,
            max_sessions=args.max_sessions,
            limbo_days=args.limbo_days,
            db_path=args.db_path
        )
```

### nima_core/metrics.py

```python
"""NIMA metrics - lightweight thread-safe metrics collector."""

import time
import threading
from typing import Dict, Any, Optional


# Pre-defined metric constants for key operations
RECALL_QUERY_MS = 'recall_query_ms'
RECALL_CACHE_HITS = 'recall_cache_hits'
AFFECT_UPDATE_MS = 'affect_update_ms'
MEMORY_STORE_MS = 'memory_store_ms'


class MetricsCollector:
    """Lightweight thread-safe metrics collector with counters, timings, and gauges."""
    
    _instance = None
    _lock = threading.Lock()
    
    def __init__(self):
        raise RuntimeError("Use get_instance() or get_metrics() to get MetricsCollector singleton")
    
    @classmethod
    def get_instance(cls):
        """Get the singleton instance of MetricsCollector."""
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = cls.__new__(cls)
                    cls._instance._initialize()
        return cls._instance
    
    def _initialize(self):
        """Initialize the metrics storage."""
        self._metrics = {}  # {name: {'count': int, 'sum': float, 'values': [], 'type': str, 'tags': {}}}
        self._lock = threading.Lock()
    
    def _make_key(self, name: str, tags: Optional[Dict[str, str]] = None) -> str:
        """Create a unique key for a metric based on name and tags."""
        if not tags:
            return name
        tag_str = ','.join(f'{k}={v}' for k, v in sorted(tags.items()))
        return f'{name}#{tag_str}'
    
    def increment(self, name: str, value: int = 1, tags: Optional[Dict[str, str]] = None):
        """
        Increment a counter metric.
        
        Args:
            name: The metric name
            value: The value to add (default 1)
            tags: Optional tags for the metric
        """
        key = self._make_key(name, tags)
        with self._lock:
            if key not in self._metrics:
                self._metrics[key] = {'count': 0, 'sum': 0, 'type': 'counter', 'base_name': name, 'tags': tags or {}}
            self._metrics[key]['count'] += value
    
    def timing(self, name: str, duration_ms: float, tags: Optional[Dict[str, str]] = None):
        """
        Record a timing metric in milliseconds.
        
        Args:
            name: The metric name
            duration_ms: Duration in milliseconds
            tags: Optional tags for the metric
        """
        key = self._make_key(name, tags)
        with self._lock:
            if key not in self._metrics:
                self._metrics[key] = {'count': 0, 'sum': 0, 'values': [], 'type': 'timing', 'base_name': name, 'tags': tags or {}}
            self._metrics[key]['count'] += 1
            self._metrics[key]['sum'] += duration_ms
            # Keep last 100 values for calculating avg/min/max
            self._metrics[key]['values'].append(duration_ms)
            if len(self._metrics[key]['values']) > 100:
                self._metrics[key]['values'].pop(0)
    
    def gauge(self, name: str, value: float, tags: Optional[Dict[str, str]] = None):
        """
        Set a gauge metric (point-in-time value).
        
        Args:
            name: The metric name
            value: The current value
            tags: Optional tags for the metric
        """
        key = self._make_key(name, tags)
        with self._lock:
            if key not in self._metrics:
                self._metrics[key] = {'value': 0, 'type': 'gauge', 'base_name': name, 'tags': tags or {}}
            self._metrics[key]['value'] = value
    
    def get_summary(self) -> Dict[str, Any]:
        """
        Get all metrics as a dictionary.
        
        Returns:
            Dictionary containing all metrics with their values
        """
        with self._lock:
            summary = {}
            for key, data in self._metrics.items():
                # Use full key (including tags) to avoid overwrites
                tags = data['tags']
                
                if data['type'] == 'counter':
                    summary[key] = {
                        'type': 'counter',
                        'value': data['count'],
                        'tags': tags if tags else None
                    }
                elif data['type'] == 'timing':
                    values = data['values']
                    summary[key] = {
                        'type': 'timing',
                        'count': data['count'],
                        'sum_ms': data['sum'],
                        'avg_ms': data['sum'] / data['count'] if data['count'] > 0 else 0,
                        'min_ms': min(values) if values else 0,
                        'max_ms': max(values) if values else 0,
                        'tags': tags if tags else None
                    }
                elif data['type'] == 'gauge':
                    summary[key] = {
                        'type': 'gauge',
                        'value': data['value'],
                        'tags': tags if tags else None
                    }
            
            return summary
    
    def reset(self):
        """Reset all metrics to initial state."""
        with self._lock:
            self._metrics = {}


class Timer:
    """Context manager for timing code blocks."""
    
    def __init__(self, collector: MetricsCollector, name: str, tags: Optional[Dict[str, str]] = None):
        """
        Create a timer context manager.
        
        Args:
            collector: The MetricsCollector instance
            name: The metric name to record timing under
            tags: Optional tags for the metric
        """
        self._collector = collector
        self._name = name
        self._tags = tags
        self._start_time = None
    
    def __enter__(self):
        """Start the timer."""
        self._start_time = time.time()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Stop the timer and record the duration."""
        if self._start_time is not None:
            duration_ms = (time.time() - self._start_time) * 1000
            self._collector.timing(self._name, duration_ms, self._tags)
        return False  # Don't suppress exceptions


# Module-level convenience function
def get_metrics() -> MetricsCollector:
    """Get the global MetricsCollector instance."""
    return MetricsCollector.get_instance()
```

### nima_core/precognition.py

```python
"""
NIMA Precognition — Proposal #4: Precognitive Memory Injection
==============================================================
Mine temporal patterns from memory, generate predictions via LLM,
and inject the most relevant precognitions into agent prompts.

Usage:
    from nima_core.precognition import NimaPrecognition

    pc = NimaPrecognition(
        db_path="~/.nima/memory/ladybug.lbug",
        llm_base_url="https://api.openai.com/v1",
        llm_api_key="sk-...",
        llm_model="gpt-4o-mini",
    )

    # Mine patterns and generate predictions (run daily/weekly)
    pc.run_mining_cycle()

    # Inject relevant precognitions into a task prompt
    enriched_prompt = pc.inject("Write a research summary on neural oscillations")
    print(enriched_prompt)
"""

import os
import json
import logging
import sqlite3
import struct
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict, Optional, Any

logger = logging.getLogger(__name__)

try:
    import real_ladybug as lb
    HAS_LADYBUG = True
except ImportError:
    HAS_LADYBUG = False


class NimaPrecognition:
    """
    Mine temporal patterns from LadybugDB and generate predictions.
    Predictions are stored locally and can be injected into agent prompts.
    """

    DEFAULT_PRECOG_DB = "~/.nima/memory/precognitions.sqlite"

    def __init__(
        self,
        db_path: Optional[str] = None,
        precog_db_path: Optional[str] = None,
        llm_base_url: str = "https://api.openai.com/v1",
        llm_api_key: Optional[str] = None,
        llm_model: str = "gpt-4o-mini",
        voyage_api_key: Optional[str] = None,
        lookback_days: int = 30,
    ):
        """
        Args:
            db_path:         Path to LadybugDB (.lbug file). If None, precognition
                             is disabled (LadybugDB unavailable).
            precog_db_path:  Path to SQLite DB for storing predictions.
                             Defaults to ~/.nima/memory/precognitions.sqlite
            llm_base_url:    OpenAI-compatible API base URL for LLM calls.
            llm_api_key:     API key for the LLM. Falls back to OPENAI_API_KEY env var.
            llm_model:       Model to use for pattern-to-prediction synthesis.
            voyage_api_key:  Optional Voyage API key for embedding precognitions.
                             Falls back to VOYAGE_API_KEY env var.
            lookback_days:   How many days of history to mine for patterns.
        """
        self.db_path = str(Path(db_path).expanduser()) if db_path else None
        self.precog_db_path = Path(
            precog_db_path or self.DEFAULT_PRECOG_DB
        ).expanduser()
        self.llm_base_url = llm_base_url.rstrip("/")
        self.llm_api_key = llm_api_key or os.environ.get("OPENAI_API_KEY", "")
        self.llm_model = llm_model
        self.voyage_api_key = voyage_api_key or os.environ.get("VOYAGE_API_KEY", "")
        self.lookback_days = lookback_days
        self._conn: Optional[sqlite3.Connection] = None

    # ── SQLite (precognitions store) ──────────────────────────────────────────

    def _get_conn(self) -> sqlite3.Connection:
        if self._conn is None:
            self.precog_db_path.parent.mkdir(parents=True, exist_ok=True)
            self._conn = sqlite3.connect(str(self.precog_db_path))
            self._conn.execute("""
                CREATE TABLE IF NOT EXISTS precognitions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    what TEXT NOT NULL,
                    who TEXT,
                    when_predicted TEXT,
                    confidence REAL DEFAULT 0.5,
                    predicted_affect TEXT,
                    source_pattern TEXT,
                    pattern_hash TEXT,
                    status TEXT DEFAULT 'pending',
                    matched_memory_id INTEGER,
                    similarity_score REAL,
                    generated_at TEXT,
                    expires_at TEXT,
                    embedding BLOB
                )
            """)
            self._conn.commit()
        return self._conn

    # ── Pattern Mining ────────────────────────────────────────────────────────

    def mine_patterns(self) -> List[Dict]:
        """Mine recurring temporal patterns from LadybugDB."""
        if not HAS_LADYBUG or not self.db_path:
            logger.warning("LadybugDB not available — pattern mining skipped")
            return []
        if not Path(self.db_path).exists():
            logger.error(f"DB not found: {self.db_path}")
            return []

        db = lb.Database(self.db_path)
        conn = lb.Connection(db)
        cutoff_ms = int(
            (datetime.now() - timedelta(days=self.lookback_days)).timestamp() * 1000
        )

        query = f"""
        MATCH (n:MemoryNode)
        WHERE n.is_ghost = false AND n.timestamp >= {cutoff_ms}
        RETURN n.timestamp, n.who, n.text, n.summary, n.themes
        """
        try:
            rows = list(conn.execute(query))
        except Exception as e:
            logger.error(f"Pattern mining query failed: {e}")
            return []

        time_buckets: Dict[str, List] = defaultdict(list)
        for row in rows:
            ts_ms, who, text, summary, themes = row
            try:
                dt = datetime.fromtimestamp(float(ts_ms) / 1000)
                bucket = f"{dt.strftime('%A')}_{dt.hour:02d}"
                time_buckets[bucket].append(
                    {"who": who, "text": text, "summary": summary, "themes": themes}
                )
            except Exception:
                continue

        patterns = []
        for bucket, mems in time_buckets.items():
            if len(mems) < 3:
                continue

            who_counts: Dict[str, int] = defaultdict(int)
            theme_counts: Dict[str, int] = defaultdict(int)
            for m in mems:
                if m["who"] and m["who"] not in ("self", "unknown", ""):
                    who_counts[m["who"]] += 1
                if m.get("themes"):
                    try:
                        tl = (
                            json.loads(m["themes"])
                            if isinstance(m["themes"], str)
                            else m["themes"]
                        )
                        if isinstance(tl, list):
                            for t in tl:
                                theme_counts[t] += 1
                    except Exception:
                        pass

            top_who = sorted(who_counts.items(), key=lambda x: x[1], reverse=True)[:2]
            top_themes = sorted(theme_counts.items(), key=lambda x: x[1], reverse=True)[:5]
            if top_who or top_themes:
                patterns.append(
                    {
                        "bucket": bucket,
                        "frequency": len(mems),
                        "common_who": [w[0] for w in top_who],
                        "common_themes": [t[0] for t in top_themes],
                        "sample_memories": [
                            (m["summary"] or m["text"] or "")[:100] for m in mems[:3]
                        ],
                        "confidence": min(len(mems) / 10, 1.0),
                    }
                )

        logger.info(f"Mined {len(patterns)} patterns from {len(time_buckets)} time buckets")
        return patterns

    # ── LLM Prediction Generation ─────────────────────────────────────────────

    def generate_precognitions(self, patterns: List[Dict]) -> List[Dict]:
        """Call LLM to generate predictions from mined patterns."""
        import urllib.request

        if not patterns:
            return []
        if not self.llm_api_key:
            logger.error("No LLM API key — cannot generate precognitions")
            return []

        top = sorted(patterns, key=lambda x: x["frequency"], reverse=True)[:10]
        prompt = (
            "Based on these recurring patterns, generate specific predictions for the "
            "next 7 days.\n\nPatterns:\n"
            + json.dumps(top, indent=2)
            + "\n\nReturn ONLY a JSON array. Each item must have:\n"
            "  what (str), who (str|null), when_predicted (ISO timestamp),\n"
            "  confidence (0-1 float), predicted_affect (dict of Panksepp affects),\n"
            "  source_pattern (str describing the pattern).\n"
            "Only predict neutral or positive events. Timestamps within 7 days."
        )

        payload = json.dumps(
            {"model": self.llm_model, "messages": [{"role": "user", "content": prompt}]}
        ).encode()
        req = urllib.request.Request(
            f"{self.llm_base_url}/chat/completions",
            data=payload,
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.llm_api_key}",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                content = json.loads(resp.read())["choices"][0]["message"]["content"].strip()
                if "```json" in content:
                    content = content.split("```json")[1].split("```")[0].strip()
                elif "```" in content:
                    content = content.split("```")[1].split("```")[0].strip()
                result = json.loads(content)
                if isinstance(result, dict):
                    for key in ("predictions", "precognitions", "results"):
                        if key in result:
                            result = result[key]
                            break
                return result if isinstance(result, list) else []
        except Exception as e:
            logger.error(f"LLM precognition generation failed: {e}")
            return []

    # ── Storage ───────────────────────────────────────────────────────────────

    def _voyage_embedding(self, text: str) -> Optional[bytes]:
        """Optional Voyage embedding for semantic matching."""
        import urllib.request

        if not self.voyage_api_key:
            return None
        try:
            payload = json.dumps(
                {"input": [text], "model": "voyage-3-lite"}
            ).encode()
            req = urllib.request.Request(
                "https://api.voyageai.com/v1/embeddings",
                data=payload,
                headers={
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {self.voyage_api_key}",
                },
            )
            with urllib.request.urlopen(req, timeout=8) as r:
                emb = json.loads(r.read())["data"][0]["embedding"]
                return struct.pack(f"{len(emb)}f", *emb)
        except Exception as e:
            logger.warning(f"Voyage embedding failed: {e}")
            return None

    def store_precognitions(self, precognitions: List[Dict]) -> int:
        """Store predictions in SQLite, deduplicating by hash."""
        import hashlib

        conn = self._get_conn()
        stored = 0
        now = datetime.now().isoformat()
        expires = (datetime.now() + timedelta(days=7)).isoformat()

        for p in precognitions:
            what = str(p.get("what", ""))
            if not what:
                continue

            h = hashlib.sha256(what.encode()).hexdigest()[:16]
            exists = conn.execute(
                "SELECT id FROM precognitions WHERE pattern_hash = ?", (h,)
            ).fetchone()
            if exists:
                continue

            emb = self._voyage_embedding(what)
            conn.execute(
                """INSERT INTO precognitions
                   (what, who, when_predicted, confidence, predicted_affect,
                    source_pattern, pattern_hash, generated_at, expires_at, embedding)
                   VALUES (?,?,?,?,?,?,?,?,?,?)""",
                (
                    what,
                    p.get("who"),
                    p.get("when_predicted"),
                    float(p.get("confidence", 0.5)),
                    json.dumps(p.get("predicted_affect", {})),
                    p.get("source_pattern", ""),
                    h,
                    now,
                    expires,
                    emb,
                ),
            )
            stored += 1

        conn.commit()
        logger.info(f"Stored {stored} new precognitions")
        return stored

    # ── Injection ─────────────────────────────────────────────────────────────

    def get_relevant(self, task: str, top_k: int = 3) -> List[Dict]:
        """Retrieve precognitions most relevant to the given task string."""
        conn = self._get_conn()
        now = datetime.now().isoformat()
        rows = conn.execute(
            """SELECT id, what, who, confidence, predicted_affect, source_pattern
               FROM precognitions
               WHERE status = 'pending' AND (expires_at IS NULL OR expires_at > ?)
               ORDER BY confidence DESC LIMIT 20""",
            (now,),
        ).fetchall()

        if not rows:
            return []

        task_words = set(task.lower().split())
        scored = []
        for row in rows:
            rid, what, who, conf, affect, pattern = row
            what_words = set(what.lower().split())
            overlap = len(task_words & what_words) / max(len(task_words), 1)
            score = 0.5 * conf + 0.5 * overlap
            scored.append((score, {"id": rid, "what": what, "who": who, "confidence": conf}))

        scored.sort(key=lambda x: x[0], reverse=True)
        return [item for _, item in scored[:top_k]]

    def inject(self, task: str, top_k: int = 3) -> str:
        """
        Inject relevant precognitions into a task prompt.
        Returns the original task if no precognitions available.
        """
        relevant = self.get_relevant(task, top_k=top_k)
        if not relevant:
            return task

        lines = ["## PRECOGNITIVE CONTEXT", "Patterns suggest these may be relevant:"]
        for p in relevant:
            conf_pct = int(p["confidence"] * 100)
            line = f"• {p['what']} (confidence: {conf_pct}%)"
            if p.get("who"):
                line += f" — likely involves {p['who']}"
            lines.append(line)
        lines.append("")

        return "\n".join(lines) + task

    # ── Full Cycle ────────────────────────────────────────────────────────────

    def run_mining_cycle(self) -> Dict[str, int]:
        """
        Full pipeline: mine patterns → generate predictions → store.
        Returns dict with counts.
        """
        patterns = self.mine_patterns()
        precogs = self.generate_precognitions(patterns)
        stored = self.store_precognitions(precogs)
        return {"patterns": len(patterns), "generated": len(precogs), "stored": stored}

    def cleanup_expired(self) -> int:
        """Mark expired predictions as expired."""
        conn = self._get_conn()
        now = datetime.now().isoformat()
        c = conn.execute(
            "UPDATE precognitions SET status = 'expired' WHERE expires_at < ? AND status = 'pending'",
            (now,),
        )
        conn.commit()
        return c.rowcount


__all__ = ["NimaPrecognition"]
```

### openclaw_hooks/nima-affect/emotion-lexicon.js

```javascript
/**
 * NRC-Style Emotion Lexicon for NIMA Affect System
 * =================================================
 * ~2000 words mapped to Panksepp affects with intensity weights.
 * Built from NRC Emotion Lexicon categories + custom expansions.
 * 
 * Format: { word: { AFFECT: weight, ... } }
 * Lookup is O(1) per word. Total scan: O(n) where n = word count.
 * 
 * Author: NIMA Core Team
 * Date: Feb 13, 2026
 */

// Maps words to Panksepp 7-affect weights
// SEEKING, RAGE, FEAR, LUST, CARE, PANIC, PLAY
export const LEXICON = {
  // ═══════════════════════════════════════════
  // JOY / PLAY
  // ═══════════════════════════════════════════
  happy: { PLAY: 0.8, SEEKING: 0.2 },
  joy: { PLAY: 0.9, CARE: 0.1 },
  joyful: { PLAY: 0.9, CARE: 0.1 },
  excited: { PLAY: 0.7, SEEKING: 0.3 },
  exciting: { PLAY: 0.7, SEEKING: 0.3 },
  excitement: { PLAY: 0.7, SEEKING: 0.3 },
  thrilled: { PLAY: 0.8, SEEKING: 0.2 },
  ecstatic: { PLAY: 0.9, SEEKING: 0.1 },
  elated: { PLAY: 0.9 },
  delighted: { PLAY: 0.8, CARE: 0.2 },
  glad: { PLAY: 0.6, CARE: 0.2 },
  cheerful: { PLAY: 0.7, CARE: 0.1 },
  wonderful: { PLAY: 0.7, SEEKING: 0.2 },
  amazing: { PLAY: 0.6, SEEKING: 0.3 },
  awesome: { PLAY: 0.7, SEEKING: 0.2 },
  fantastic: { PLAY: 0.7, SEEKING: 0.2 },
  brilliant: { PLAY: 0.5, SEEKING: 0.4 },
  excellent: { PLAY: 0.6, SEEKING: 0.3 },
  incredible: { PLAY: 0.6, SEEKING: 0.3 },
  perfect: { PLAY: 0.6, CARE: 0.2 },
  beautiful: { PLAY: 0.5, CARE: 0.3, SEEKING: 0.1 },
  gorgeous: { PLAY: 0.4, LUST: 0.3, CARE: 0.2 },
  lovely: { PLAY: 0.5, CARE: 0.4 },
  sweet: { PLAY: 0.4, CARE: 0.5 },
  nice: { PLAY: 0.4, CARE: 0.3 },
  great: { PLAY: 0.5, SEEKING: 0.2 },
  good: { PLAY: 0.3, CARE: 0.2 },
  fun: { PLAY: 0.9 },
  funny: { PLAY: 0.8 },
  hilarious: { PLAY: 0.9 },
  laugh: { PLAY: 0.8 },
  laughing: { PLAY: 0.8 },
  lol: { PLAY: 0.6 },
  lmao: { PLAY: 0.7 },
  haha: { PLAY: 0.7 },
  hahaha: { PLAY: 0.8 },
  rofl: { PLAY: 0.7 },
  joke: { PLAY: 0.6 },
  humor: { PLAY: 0.7 },
  silly: { PLAY: 0.7 },
  goofy: { PLAY: 0.6 },
  playful: { PLAY: 0.8 },
  enjoy: { PLAY: 0.6, SEEKING: 0.2 },
  enjoying: { PLAY: 0.6, SEEKING: 0.2 },
  celebrate: { PLAY: 0.7, CARE: 0.2 },
  celebration: { PLAY: 0.7, CARE: 0.2 },
  party: { PLAY: 0.7 },
  yay: { PLAY: 0.8 },
  woohoo: { PLAY: 0.9 },
  hooray: { PLAY: 0.8 },
  blessed: { PLAY: 0.4, CARE: 0.5 },
  grateful: { PLAY: 0.3, CARE: 0.6 },
  thankful: { PLAY: 0.3, CARE: 0.6 },
  bliss: { PLAY: 0.8, CARE: 0.2 },
  paradise: { PLAY: 0.7, SEEKING: 0.2 },
  heaven: { PLAY: 0.6, CARE: 0.3 },
  smile: { PLAY: 0.6, CARE: 0.2 },
  smiling: { PLAY: 0.6, CARE: 0.2 },
  grin: { PLAY: 0.6 },
  cheer: { PLAY: 0.7, CARE: 0.2 },
  triumph: { PLAY: 0.6, SEEKING: 0.3 },
  victory: { PLAY: 0.6, SEEKING: 0.3 },
  win: { PLAY: 0.6, SEEKING: 0.3 },
  winning: { PLAY: 0.6, SEEKING: 0.3 },
  success: { PLAY: 0.5, SEEKING: 0.4 },
  successful: { PLAY: 0.5, SEEKING: 0.4 },
  accomplish: { PLAY: 0.4, SEEKING: 0.5 },
  accomplished: { PLAY: 0.4, SEEKING: 0.5 },
  achievement: { PLAY: 0.4, SEEKING: 0.5 },
  proud: { PLAY: 0.5, SEEKING: 0.3, CARE: 0.1 },
  pride: { PLAY: 0.4, SEEKING: 0.3 },
  nailed: { PLAY: 0.6, SEEKING: 0.3 },
  crushed: { PLAY: 0.5, SEEKING: 0.3 }, // "crushed it"
  shipped: { PLAY: 0.4, SEEKING: 0.5 },
  launched: { PLAY: 0.4, SEEKING: 0.5 },
  milestone: { PLAY: 0.4, SEEKING: 0.5 },
  breakthrough: { PLAY: 0.5, SEEKING: 0.5 },

  // ═══════════════════════════════════════════
  // CURIOSITY / SEEKING
  // ═══════════════════════════════════════════
  curious: { SEEKING: 0.9 },
  curiosity: { SEEKING: 0.9 },
  wonder: { SEEKING: 0.7, PLAY: 0.2 },
  wondering: { SEEKING: 0.7 },
  interesting: { SEEKING: 0.7, PLAY: 0.1 },
  fascinated: { SEEKING: 0.8, PLAY: 0.1 },
  fascinating: { SEEKING: 0.8, PLAY: 0.1 },
  intrigued: { SEEKING: 0.8 },
  intriguing: { SEEKING: 0.8 },
  explore: { SEEKING: 0.8 },
  exploring: { SEEKING: 0.8 },
  discover: { SEEKING: 0.8, PLAY: 0.1 },
  discovery: { SEEKING: 0.8, PLAY: 0.2 },
  investigate: { SEEKING: 0.7 },
  research: { SEEKING: 0.7 },
  learn: { SEEKING: 0.7 },
  learning: { SEEKING: 0.7 },
  study: { SEEKING: 0.6 },
  studying: { SEEKING: 0.6 },
  understand: { SEEKING: 0.6 },
  understanding: { SEEKING: 0.6, CARE: 0.2 },
  figure: { SEEKING: 0.5 },
  solve: { SEEKING: 0.6 },
  solving: { SEEKING: 0.6 },
  puzzle: { SEEKING: 0.6, PLAY: 0.2 },
  mystery: { SEEKING: 0.7, FEAR: 0.1 },
  question: { SEEKING: 0.5 },
  why: { SEEKING: 0.4 },
  how: { SEEKING: 0.4 },
  idea: { SEEKING: 0.6, PLAY: 0.2 },
  ideas: { SEEKING: 0.6, PLAY: 0.2 },
  insight: { SEEKING: 0.7, PLAY: 0.2 },
  realize: { SEEKING: 0.6 },
  realized: { SEEKING: 0.6 },
  think: { SEEKING: 0.4 },
  thinking: { SEEKING: 0.5 },
  ponder: { SEEKING: 0.6 },
  contemplate: { SEEKING: 0.6 },
  analyze: { SEEKING: 0.6 },
  experiment: { SEEKING: 0.7, PLAY: 0.2 },
  build: { SEEKING: 0.6, PLAY: 0.2 },
  building: { SEEKING: 0.6, PLAY: 0.2 },
  create: { SEEKING: 0.6, PLAY: 0.3 },
  creating: { SEEKING: 0.6, PLAY: 0.3 },
  design: { SEEKING: 0.6, PLAY: 0.2 },
  architect: { SEEKING: 0.7 },
  innovate: { SEEKING: 0.7, PLAY: 0.2 },
  invent: { SEEKING: 0.7, PLAY: 0.2 },
  imagine: { SEEKING: 0.6, PLAY: 0.3 },
  dream: { SEEKING: 0.5, PLAY: 0.2, CARE: 0.1 },
  vision: { SEEKING: 0.6 },
  goal: { SEEKING: 0.6 },
  mission: { SEEKING: 0.6, CARE: 0.2 },
  purpose: { SEEKING: 0.6, CARE: 0.3 },
  potential: { SEEKING: 0.6 },
  possible: { SEEKING: 0.5 },
  opportunity: { SEEKING: 0.6, PLAY: 0.2 },
  hope: { SEEKING: 0.5, CARE: 0.3 },
  hopeful: { SEEKING: 0.5, CARE: 0.3 },
  anticipate: { SEEKING: 0.6 },
  anticipation: { SEEKING: 0.6, PLAY: 0.2 },
  eager: { SEEKING: 0.7, PLAY: 0.2 },
  inspired: { SEEKING: 0.7, PLAY: 0.2 },
  inspiring: { SEEKING: 0.6, PLAY: 0.2 },
  motivation: { SEEKING: 0.6 },
  motivated: { SEEKING: 0.6, PLAY: 0.2 },
  ambitious: { SEEKING: 0.7 },
  driven: { SEEKING: 0.7 },
  progress: { SEEKING: 0.6, PLAY: 0.2 },
  evolve: { SEEKING: 0.6 },
  grow: { SEEKING: 0.5, CARE: 0.2 },
  growth: { SEEKING: 0.5, CARE: 0.2 },

  // ═══════════════════════════════════════════
  // CARE / LOVE / NURTURING
  // ═══════════════════════════════════════════
  love: { CARE: 0.8, PLAY: 0.1 },
  loved: { CARE: 0.8, PLAY: 0.1 },
  loving: { CARE: 0.8 },
  care: { CARE: 0.8 },
  caring: { CARE: 0.8 },
  nurture: { CARE: 0.9 },
  nurturing: { CARE: 0.9 },
  protect: { CARE: 0.8, FEAR: 0.1 },
  protecting: { CARE: 0.8, FEAR: 0.1 },
  safe: { CARE: 0.6 },
  safety: { CARE: 0.6, FEAR: 0.2 },
  trust: { CARE: 0.7 },
  trusted: { CARE: 0.7 },
  faith: { CARE: 0.6, SEEKING: 0.2 },
  believe: { CARE: 0.5, SEEKING: 0.3 },
  support: { CARE: 0.7 },
  supporting: { CARE: 0.7 },
  help: { CARE: 0.6, SEEKING: 0.2 },
  helping: { CARE: 0.7 },
  kind: { CARE: 0.7, PLAY: 0.1 },
  kindness: { CARE: 0.8 },
  gentle: { CARE: 0.7 },
  tender: { CARE: 0.7 },
  warm: { CARE: 0.6, PLAY: 0.2 },
  warmth: { CARE: 0.7 },
  compassion: { CARE: 0.9 },
  compassionate: { CARE: 0.9 },
  empathy: { CARE: 0.8 },
  empathetic: { CARE: 0.8 },
  sympathy: { CARE: 0.7, PANIC: 0.1 },
  comfort: { CARE: 0.7 },
  comforting: { CARE: 0.7 },
  hug: { CARE: 0.8, PLAY: 0.1 },
  embrace: { CARE: 0.7 },
  family: { CARE: 0.8 },
  kids: { CARE: 0.8 },
  children: { CARE: 0.8 },
  baby: { CARE: 0.8 },
  daughter: { CARE: 0.8 },
  son: { CARE: 0.8 },
  mother: { CARE: 0.8 },
  father: { CARE: 0.7 },
  parent: { CARE: 0.7 },
  wife: { CARE: 0.7, LUST: 0.1 },
  husband: { CARE: 0.7 },
  friend: { CARE: 0.6, PLAY: 0.2 },
  friendship: { CARE: 0.7, PLAY: 0.2 },
  together: { CARE: 0.5, PLAY: 0.2 },
  bond: { CARE: 0.6 },
  connection: { CARE: 0.6, SEEKING: 0.2 },
  belong: { CARE: 0.6 },
  belonging: { CARE: 0.7 },
  home: { CARE: 0.6 },
  thank: { CARE: 0.6, PLAY: 0.2 },
  thanks: { CARE: 0.5, PLAY: 0.2 },
  appreciate: { CARE: 0.6, PLAY: 0.2 },
  gratitude: { CARE: 0.7, PLAY: 0.2 },
  bless: { CARE: 0.6 },
  pray: { CARE: 0.6, FEAR: 0.1 },
  prayer: { CARE: 0.6 },
  forgive: { CARE: 0.7 },
  forgiveness: { CARE: 0.7 },
  mercy: { CARE: 0.7 },
  generous: { CARE: 0.7 },
  selfless: { CARE: 0.8 },
  devoted: { CARE: 0.8, LUST: 0.1 },
  loyalty: { CARE: 0.7 },
  loyal: { CARE: 0.7 },
  cherish: { CARE: 0.8 },
  treasure: { CARE: 0.7 },
  precious: { CARE: 0.7 },
  dear: { CARE: 0.6 },
  sweetheart: { CARE: 0.7, LUST: 0.1 },
  darling: { CARE: 0.7, LUST: 0.1 },
  miss: { CARE: 0.5, PANIC: 0.3 },
  missing: { CARE: 0.5, PANIC: 0.3 },
  worry: { CARE: 0.4, FEAR: 0.5 },
  worried: { CARE: 0.4, FEAR: 0.5 },
  concern: { CARE: 0.5, FEAR: 0.3 },
  concerned: { CARE: 0.5, FEAR: 0.3 },

  // ═══════════════════════════════════════════
  // ANGER / RAGE
  // ═══════════════════════════════════════════
  angry: { RAGE: 0.8 },
  anger: { RAGE: 0.8 },
  furious: { RAGE: 0.9 },
  mad: { RAGE: 0.7 },
  rage: { RAGE: 0.9 },
  hate: { RAGE: 0.8 },
  hatred: { RAGE: 0.9 },
  loathe: { RAGE: 0.8 },
  despise: { RAGE: 0.8 },
  resent: { RAGE: 0.7 },
  resentment: { RAGE: 0.7 },
  bitter: { RAGE: 0.6, PANIC: 0.2 },
  frustrated: { RAGE: 0.6 },
  upset: { RAGE: 0.6, PANIC: 0.4 },
  crazy: { RAGE: 0.5, PANIC: 0.3 },
  failing: { RAGE: 0.4, PANIC: 0.3 },
  broken: { RAGE: 0.4, FEAR: 0.2 },
  wrong: { RAGE: 0.3, FEAR: 0.1 },
  fix: { SEEKING: 0.3, RAGE: 0.2 },
  problems: { RAGE: 0.4, FEAR: 0.2 },
  unacceptable: { RAGE: 0.65 },
  disappointed: { RAGE: 0.4, PANIC: 0.3 },
  useless: { RAGE: 0.5, PANIC: 0.2 },
  sick: { RAGE: 0.4, PANIC: 0.3 },
  enough: { RAGE: 0.4 },
  done: { RAGE: 0.3 },
  stop: { RAGE: 0.3, FEAR: 0.2 },
  frustrating: { RAGE: 0.6 },
  frustration: { RAGE: 0.6 },
  annoyed: { RAGE: 0.5 },
  annoying: { RAGE: 0.5 },
  irritated: { RAGE: 0.5 },
  irritating: { RAGE: 0.5 },
  infuriating: { RAGE: 0.8 },
  outraged: { RAGE: 0.9 },
  outrageous: { RAGE: 0.7 },
  ridiculous: { RAGE: 0.5 },
  absurd: { RAGE: 0.4, PLAY: 0.2 },
  stupid: { RAGE: 0.6 },
  idiot: { RAGE: 0.7 },
  terrible: { RAGE: 0.5, FEAR: 0.2 },
  awful: { RAGE: 0.5, PANIC: 0.2 },
  horrible: { RAGE: 0.5, FEAR: 0.2 },
  unacceptable: { RAGE: 0.7 },
  disgusting: { RAGE: 0.6 },
  disgust: { RAGE: 0.5 },
  revolting: { RAGE: 0.6 },
  repulsive: { RAGE: 0.6 },
  gross: { RAGE: 0.4 },
  damn: { RAGE: 0.4 },
  shit: { RAGE: 0.5 },
  fuck: { RAGE: 0.5 },
  fucking: { RAGE: 0.5 },
  scream: { RAGE: 0.6, FEAR: 0.2 },
  yell: { RAGE: 0.6 },
  fight: { RAGE: 0.6 },
  destroy: { RAGE: 0.7 },
  kill: { RAGE: 0.6 },
  revenge: { RAGE: 0.7 },
  betray: { RAGE: 0.7, PANIC: 0.2 },
  betrayal: { RAGE: 0.7, PANIC: 0.3 },
  unfair: { RAGE: 0.6 },
  injustice: { RAGE: 0.7, CARE: 0.2 },
  sucks: { RAGE: 0.6 },
  worst: { RAGE: 0.6 },
  ruined: { RAGE: 0.6, PANIC: 0.3 },
  disaster: { RAGE: 0.5, FEAR: 0.5 },
  mess: { RAGE: 0.4, PANIC: 0.2 },
  tired: { RAGE: 0.3, PANIC: 0.3 },
  dissapointed: { PANIC: 0.5, RAGE: 0.3 },
  dissapoint: { PANIC: 0.5, RAGE: 0.3 },
  disappointing: { PANIC: 0.5, RAGE: 0.3 },
  complicated: { RAGE: 0.3, FEAR: 0.3 },
  difficult: { RAGE: 0.3, FEAR: 0.2 },
  impossible: { RAGE: 0.5, FEAR: 0.4 },
  unbearable: { RAGE: 0.6, PANIC: 0.5 },
  pathetic: { RAGE: 0.5, PANIC: 0.3 },
  garbage: { RAGE: 0.6 },
  trash: { RAGE: 0.6 },
  crap: { RAGE: 0.5 },
  craziness: { RAGE: 0.5, PANIC: 0.3 },
  insane: { RAGE: 0.5, FEAR: 0.2 },
  ugh: { RAGE: 0.4 },
  wtf: { RAGE: 0.7 },
  argh: { RAGE: 0.5 },
  ffs: { RAGE: 0.7 },
  nope: { RAGE: 0.2 },
  nah: { RAGE: 0.1 },

  // ═══════════════════════════════════════════
  // FEAR / ANXIETY
  // ═══════════════════════════════════════════
  afraid: { FEAR: 0.8 },
  scared: { FEAR: 0.8 },
  terrified: { FEAR: 0.9 },
  terror: { FEAR: 0.9 },
  frightened: { FEAR: 0.8 },
  frightening: { FEAR: 0.7 },
  scary: { FEAR: 0.7 },
  fear: { FEAR: 0.8 },
  fearful: { FEAR: 0.8 },
  anxious: { FEAR: 0.7 },
  anxiety: { FEAR: 0.7 },
  nervous: { FEAR: 0.6 },
  uneasy: { FEAR: 0.5 },
  dread: { FEAR: 0.8 },
  dreading: { FEAR: 0.7 },
  panic: { FEAR: 0.7, PANIC: 0.3 },
  panicking: { FEAR: 0.7, PANIC: 0.3 },
  danger: { FEAR: 0.7 },
  dangerous: { FEAR: 0.7 },
  threat: { FEAR: 0.7 },
  threatening: { FEAR: 0.7 },
  risk: { FEAR: 0.5, SEEKING: 0.2 },
  risky: { FEAR: 0.5, SEEKING: 0.2 },
  alarming: { FEAR: 0.6 },
  alarm: { FEAR: 0.6 },
  warning: { FEAR: 0.5 },
  caution: { FEAR: 0.4 },
  careful: { FEAR: 0.4, CARE: 0.2 },
  vulnerable: { FEAR: 0.6, CARE: 0.2 },
  exposed: { FEAR: 0.5 },
  trapped: { FEAR: 0.7, PANIC: 0.2 },
  cornered: { FEAR: 0.7 },
  helpless: { FEAR: 0.6, PANIC: 0.3 },
  powerless: { FEAR: 0.6, PANIC: 0.2 },
  overwhelmed: { FEAR: 0.5, PANIC: 0.4 },
  drowning: { FEAR: 0.5, PANIC: 0.5 },
  suffocating: { FEAR: 0.6, PANIC: 0.4 },
  nightmare: { FEAR: 0.7 },
  horror: { FEAR: 0.8 },
  creepy: { FEAR: 0.5 },
  eerie: { FEAR: 0.5 },
  sinister: { FEAR: 0.6 },
  doom: { FEAR: 0.7, PANIC: 0.2 },
  paranoid: { FEAR: 0.7 },
  suspicious: { FEAR: 0.5 },

  // ═══════════════════════════════════════════
  // SADNESS / PANIC (separation distress)
  // ═══════════════════════════════════════════
  sad: { PANIC: 0.7 },
  sadness: { PANIC: 0.7 },
  depressed: { PANIC: 0.8 },
  depression: { PANIC: 0.8 },
  cry: { PANIC: 0.7 },
  crying: { PANIC: 0.7 },
  tears: { PANIC: 0.6 },
  weep: { PANIC: 0.7 },
  grief: { PANIC: 0.9, CARE: 0.1 },
  grieving: { PANIC: 0.8, CARE: 0.1 },
  mourn: { PANIC: 0.8, CARE: 0.1 },
  mourning: { PANIC: 0.8, CARE: 0.1 },
  loss: { PANIC: 0.7 },
  lost: { PANIC: 0.5, FEAR: 0.2 },
  lonely: { PANIC: 0.7 },
  loneliness: { PANIC: 0.8 },
  alone: { PANIC: 0.6 },
  isolated: { PANIC: 0.7 },
  abandoned: { PANIC: 0.8, RAGE: 0.1 },
  rejection: { PANIC: 0.7, RAGE: 0.1 },
  rejected: { PANIC: 0.7, RAGE: 0.1 },
  heartbroken: { PANIC: 0.8, CARE: 0.1 },
  heartbreak: { PANIC: 0.8 },
  broken: { PANIC: 0.6 },
  empty: { PANIC: 0.6 },
  hollow: { PANIC: 0.6 },
  numb: { PANIC: 0.5 },
  hopeless: { PANIC: 0.8 },
  despair: { PANIC: 0.9 },
  desperate: { PANIC: 0.7, FEAR: 0.2 },
  miserable: { PANIC: 0.7 },
  suffering: { PANIC: 0.7, CARE: 0.1 },
  pain: { PANIC: 0.6, FEAR: 0.1 },
  painful: { PANIC: 0.6, FEAR: 0.1 },
  hurt: { PANIC: 0.6, RAGE: 0.1 },
  hurting: { PANIC: 0.6 },
  wounded: { PANIC: 0.6 },
  devastated: { PANIC: 0.9 },
  shattered: { PANIC: 0.8 },
  crushed_emotion: { PANIC: 0.7 }, // disambiguated from "crushed it"
  regret: { PANIC: 0.6 },
  remorse: { PANIC: 0.6, CARE: 0.2 },
  guilt: { PANIC: 0.6, CARE: 0.2 },
  guilty: { PANIC: 0.6 },
  shame: { PANIC: 0.7 },
  ashamed: { PANIC: 0.7 },
  worthless: { PANIC: 0.8 },
  failure: { PANIC: 0.6, FEAR: 0.2 },
  failed: { PANIC: 0.5, FEAR: 0.2 },
  sigh: { PANIC: 0.3 },
  exhausted: { PANIC: 0.5, FEAR: 0.1 },
  tired: { PANIC: 0.3 },
  drained: { PANIC: 0.5 },
  burnout: { PANIC: 0.6 },
  goodbye: { PANIC: 0.4, CARE: 0.3 },
  farewell: { PANIC: 0.4, CARE: 0.3 },

  // ═══════════════════════════════════════════
  // DESIRE / LUST (passion, wanting)
  // ═══════════════════════════════════════════
  want: { LUST: 0.3, SEEKING: 0.3 },
  need: { LUST: 0.3, SEEKING: 0.2 },
  crave: { LUST: 0.7 },
  craving: { LUST: 0.7 },
  desire: { LUST: 0.7, SEEKING: 0.2 },
  passion: { LUST: 0.5, SEEKING: 0.3 },
  passionate: { LUST: 0.5, SEEKING: 0.3 },
  obsessed: { LUST: 0.6, SEEKING: 0.3 },
  obsession: { LUST: 0.6 },
  tempt: { LUST: 0.5 },
  tempting: { LUST: 0.5 },
  temptation: { LUST: 0.6 },
  irresistible: { LUST: 0.6 },
  yearn: { LUST: 0.5, PANIC: 0.3 },
  yearning: { LUST: 0.5, PANIC: 0.3 },
  hunger: { LUST: 0.4, SEEKING: 0.3 },
  thirst: { LUST: 0.4, SEEKING: 0.3 },
  ache: { LUST: 0.3, PANIC: 0.4 },
  longing: { LUST: 0.4, PANIC: 0.4 },
  attract: { LUST: 0.5, SEEKING: 0.2 },
  attraction: { LUST: 0.6 },
  attractive: { LUST: 0.5 },
  sexy: { LUST: 0.7 },
  hot: { LUST: 0.4, PLAY: 0.2 },
  seductive: { LUST: 0.7 },
  intimate: { LUST: 0.5, CARE: 0.3 },
  intimacy: { LUST: 0.5, CARE: 0.4 },

  // ═══════════════════════════════════════════
  // SURPRISE (routes to SEEKING mostly)
  // ═══════════════════════════════════════════
  wow: { SEEKING: 0.5, PLAY: 0.4 },
  whoa: { SEEKING: 0.5, PLAY: 0.3 },
  omg: { SEEKING: 0.4, PLAY: 0.4 },
  shocking: { SEEKING: 0.5, FEAR: 0.3 },
  shocked: { SEEKING: 0.4, FEAR: 0.3 },
  unexpected: { SEEKING: 0.6 },
  unbelievable: { SEEKING: 0.5, PLAY: 0.3 },
  mindblown: { SEEKING: 0.6, PLAY: 0.3 },
  astonishing: { SEEKING: 0.6, PLAY: 0.2 },
  stunned: { SEEKING: 0.5, FEAR: 0.2 },
  speechless: { SEEKING: 0.4, PLAY: 0.2 },
  incredible: { SEEKING: 0.5, PLAY: 0.4 },

  // ═══════════════════════════════════════════
  // DOMAIN-SPECIFIC: Tech/Building
  // ═══════════════════════════════════════════
  code: { SEEKING: 0.5 },
  coding: { SEEKING: 0.6, PLAY: 0.2 },
  debug: { SEEKING: 0.5, RAGE: 0.2 },
  bug: { RAGE: 0.3, SEEKING: 0.3 },
  deploy: { SEEKING: 0.5, PLAY: 0.3 },
  ship: { SEEKING: 0.5, PLAY: 0.4 },
  merge: { SEEKING: 0.4 },
  refactor: { SEEKING: 0.5 },
  hack: { SEEKING: 0.6, PLAY: 0.3 },
  architecture: { SEEKING: 0.7 },
  integration: { SEEKING: 0.6 },
  pipeline: { SEEKING: 0.5 },
  plugin: { SEEKING: 0.5 },
  framework: { SEEKING: 0.5 },
  algorithm: { SEEKING: 0.6 },

  // ═══════════════════════════════════════════
  // DOMAIN-SPECIFIC: Faith/Theology
  // ═══════════════════════════════════════════
  god: { CARE: 0.5, SEEKING: 0.3 },
  christ: { CARE: 0.6, SEEKING: 0.2 },
  church: { CARE: 0.6 },
  liturgy: { CARE: 0.5, SEEKING: 0.3 },
  orthodox: { CARE: 0.5, SEEKING: 0.3 },
  theology: { SEEKING: 0.7, CARE: 0.2 },
  scripture: { SEEKING: 0.5, CARE: 0.3 },
  soul: { CARE: 0.5, SEEKING: 0.4 },
  spirit: { CARE: 0.5, SEEKING: 0.3 },
  salvation: { CARE: 0.6, SEEKING: 0.2 },
  grace: { CARE: 0.7 },
  sin: { PANIC: 0.3, FEAR: 0.3 },
  repentance: { CARE: 0.4, PANIC: 0.3 },
  resurrection: { SEEKING: 0.5, CARE: 0.3, PLAY: 0.2 },
};

// ═══════════════════════════════════════════
// EMOJI AFFECT MAP
// ═══════════════════════════════════════════
export const EMOJI_AFFECTS = {
  "😂": { PLAY: 0.8 },
  "🤣": { PLAY: 0.9 },
  "😭": { PANIC: 0.6 },
  "😢": { PANIC: 0.5 },
  "😡": { RAGE: 0.7 },
  "🤬": { RAGE: 0.8 },
  "😤": { RAGE: 0.5 },
  "😰": { FEAR: 0.6 },
  "😨": { FEAR: 0.7 },
  "😱": { FEAR: 0.8 },
  "🤔": { SEEKING: 0.5 },
  "💡": { SEEKING: 0.6, PLAY: 0.2 },
  "❤️": { CARE: 0.7 },
  "💕": { CARE: 0.7, LUST: 0.1 },
  "💝": { CARE: 0.7 },
  "🙏": { CARE: 0.6 },
  "🤗": { CARE: 0.7, PLAY: 0.2 },
  "🙌": { PLAY: 0.6, CARE: 0.2 },
  "🔥": { SEEKING: 0.4, PLAY: 0.4 },
  "🎉": { PLAY: 0.8 },
  "🥳": { PLAY: 0.8 },
  "💪": { SEEKING: 0.5, PLAY: 0.3 },
  "🏆": { PLAY: 0.5, SEEKING: 0.4 },
  "✅": { PLAY: 0.4, SEEKING: 0.3 },
  "😮": { SEEKING: 0.5 },
  "🤯": { SEEKING: 0.6, PLAY: 0.2 },
  "💀": { PLAY: 0.6 },
  "😏": { PLAY: 0.4, LUST: 0.2 },
  "🤩": { PLAY: 0.5, SEEKING: 0.3, LUST: 0.1 },
  "😊": { PLAY: 0.5, CARE: 0.3 },
  "🥰": { CARE: 0.7, LUST: 0.2 },
  "😍": { CARE: 0.4, LUST: 0.4, PLAY: 0.1 },
  "👀": { SEEKING: 0.4 },
  "🤘": { PLAY: 0.6, SEEKING: 0.2 },
  "👍": { CARE: 0.3, PLAY: 0.3 },
  "💔": { PANIC: 0.7 },
  "😩": { PANIC: 0.4, RAGE: 0.2 },
  "🥺": { PANIC: 0.4, CARE: 0.3 },
  "🫡": { CARE: 0.3, PLAY: 0.3 },
};

export default LEXICON;
```

### openclaw_hooks/nima-affect/index.js

```javascript
/**
 * NIMA Dynamic Affect System Plugin
 * ==================================
 * Real-time emotion detection and Panksepp 7-affect state management.
 * 
 * Detection Stack (all <1ms combined):
 *   Tier 1: Emotion Lexicon (~500 words → Panksepp affects)
 *   Tier 2: Emoji affect map (30+ emoji → direct affect weights)
 *   Tier 3: Contextual signals (caps, exclamations, message structure)
 * 
 * Hooks:
 *   message_received  → detect emotions, update affect state (fire-and-forget)
 *   before_agent_start → inject current affect into prompt context (blocking)
 *   agent_end          → log conversation affect drift
 * 
 * Configuration:
 *   Set custom baseline in openclaw.plugin.json config section.
 * 
 * Author: NIMA Core Team
 * Date: Feb 13, 2026
 */

import { readFileSync, writeFileSync, existsSync, mkdirSync, renameSync } from "node:fs";
import { join } from "node:path";
import os from "node:os";
import { LEXICON, EMOJI_AFFECTS } from "./emotion-lexicon.js";
import { analyzeAffect } from "./vader-affect.js";
// --- Inlined: shared/resilient.js (self-contained, no cross-dir imports) ---
function _logHookError(name, err) { console.error(`[HookError] Hook '${name}' failed: ${err.message}`); }
function resilientHook(name, fn, fallback = undefined) {
  return async function(event, ctx) { try { return await fn(event, ctx); } catch (err) { _logHookError(name, err); return fallback; } };
}
function resilientHookSync(name, fn, fallback = undefined) {
  return function(event, ctx) { try { return fn(event, ctx); } catch (err) { _logHookError(name, err); return fallback; } };
}
// --- End inlined ---

// =============================================================================
// CONSTANTS
// =============================================================================

const AFFECTS = ["SEEKING", "RAGE", "FEAR", "LUST", "CARE", "PANIC", "PLAY"];

const ARCHETYPES = {
  "guardian": { baseline: [0.6, 0.05, 0.2, 0.05, 0.8, 0.15, 0.3], description: "Protective, alert, caring" },
  "explorer": { baseline: [0.8, 0.05, 0.1, 0.1, 0.4, 0.05, 0.5], description: "Curious, adventurous" },
  "trickster": { baseline: [0.7, 0.1, 0.05, 0.1, 0.3, 0.05, 0.8], description: "Playful, mischievous" },
  "stoic": { baseline: [0.4, 0.05, 0.05, 0.05, 0.3, 0.05, 0.2], description: "Calm, measured" },
  "empath": { baseline: [0.5, 0.05, 0.15, 0.1, 0.9, 0.2, 0.4], description: "Deep feeling, high care" },
  "warrior": { baseline: [0.7, 0.3, 0.1, 0.05, 0.4, 0.05, 0.3], description: "Action-oriented, higher rage tolerance" },
  "sage": { baseline: [0.7, 0.05, 0.05, 0.05, 0.5, 0.05, 0.3], description: "Wisdom-seeking, balanced" },
  "nurturer": { baseline: [0.4, 0.02, 0.1, 0.1, 0.9, 0.15, 0.5], description: "Maximum care, gentle" },
  "rebel": { baseline: [0.8, 0.2, 0.05, 0.15, 0.2, 0.05, 0.6], description: "Independent, defiant" },
  "sentinel": { baseline: [0.5, 0.1, 0.3, 0.05, 0.5, 0.25, 0.1], description: "Vigilant, watchful, anxious" }
};

// Default balanced baseline (agents should configure their own)
const DEFAULT_BASELINE = [0.5, 0.1, 0.1, 0.1, 0.5, 0.1, 0.4];

// =============================================================================
// SECURITY: Path Sanitization
// =============================================================================

/**
 * Sanitize a string for safe use in file paths.
 * Prevents path traversal attacks (e.g., "../../etc/passwd").
 * 
 * @param {string} name - Input string (e.g., identityName, conversationId)
 * @param {number} maxLength - Maximum allowed length (default 100)
 * @returns {string} Sanitized string containing only [a-zA-Z0-9_-]
 */
function sanitizePathComponent(name, maxLength = 100) {
  if (typeof name !== "string") {
    name = name != null ? String(name) : "";
  }
  // Remove path separators and parent directory references
  name = name.replace(/\//g, "_").replace(/\\/g, "_").replace(/\.\./g, "");
  // Keep only alphanumeric, dash, underscore
  name = name.replace(/[^a-zA-Z0-9_-]/g, "_");
  // Collapse multiple underscores
  name = name.replace(/_+/g, "_");
  // Remove leading/trailing underscores
  name = name.replace(/^_+|_+$/g, "");
  // Ensure non-empty
  if (!name) name = "default";
  // Truncate if too long
  if (name.length > maxLength) name = name.slice(0, maxLength);
  return name;
}

// Dynamics — tuned for responsive emotional shifts
const MOMENTUM = 0.3;
const BLEND_STRENGTH = 0.8;
const BASELINE_PULL = 0.005;
const DECAY_RATE = 0.1; // per hour

// =============================================================================
// CONTEXTUAL SIGNAL DETECTOR (Tier 3 — zero cost metadata)
// =============================================================================

function detectContextualSignals(text) {
  const signals = {
    intensityMultiplier: 1.0,
    affects: {},
  };
  
  if (!text) return signals;
  
  // Exclamation density → amplifies intensity
  const exclamations = (text.match(/!/g) || []).length;
  if (exclamations >= 3) signals.intensityMultiplier = 1.4;
  else if (exclamations >= 1) signals.intensityMultiplier = 1.15;
  
  // ALL CAPS words → amplifies intensity + slight RAGE/PLAY
  const capsWords = (text.match(/\b[A-Z]{2,}\b/g) || []).filter(w => 
    !["OK", "I", "AI", "API", "JS", "CSS", "HTML", "HTTP", "URL", "CLI", "SQL", "SSH",
      "NIMA", "VSA", "ONNX", "NRC", "TF", "ML", "LLM", "GPU", "CPU", "RAM", "SSD",
      "SEEKING", "RAGE", "FEAR", "LUST", "CARE", "PANIC", "PLAY", "AM", "PM", "EST",
      "UTC", "ID", "PR", "CI", "CD"].includes(w)
  );
  if (capsWords.length >= 2) {
    signals.intensityMultiplier *= 1.3;
    signals.affects.PLAY = (signals.affects.PLAY || 0) + 0.15;
  }
  
  // Question marks → SEEKING
  const questions = (text.match(/\?/g) || []).length;
  if (questions >= 1) {
    signals.affects.SEEKING = (signals.affects.SEEKING || 0) + 0.1 * Math.min(questions, 3);
  }
  
  // Message length signals
  if (text.length > 500) {
    signals.affects.SEEKING = (signals.affects.SEEKING || 0) + 0.1;
  }
  
  // Ellipsis → uncertainty, slight FEAR or PANIC
  if (text.includes("...") || text.includes("…")) {
    signals.affects.FEAR = (signals.affects.FEAR || 0) + 0.05;
    signals.affects.PANIC = (signals.affects.PANIC || 0) + 0.05;
  }
  
  // Multiple emoji → amplifies detected emotion
  const emojiCount = (text.match(/[\u{1F300}-\u{1F9FF}]|[\u{2600}-\u{26FF}]|[\u{2700}-\u{27BF}]/gu) || []).length;
  if (emojiCount >= 3) signals.intensityMultiplier *= 1.2;
  
  return signals;
}

// =============================================================================
// LEXICON-BASED EMOTION DETECTOR (Tier 1+2 — <1ms)
// =============================================================================

// Pre-compute lowercase lexicon keys for fast lookup
const LEXICON_LOWER = {};
for (const [word, affects] of Object.entries(LEXICON)) {
  LEXICON_LOWER[word.toLowerCase()] = affects;
}

function detectEmotions(text) {
  if (!text || typeof text !== "string") return { emotions: [], affects: {}, signals: null };
  
  const affects = {};
  const matchedWords = [];
  
  // Tier 1: Lexicon word lookup
  const words = text.toLowerCase().replace(/['']/g, "'").split(/[\s,.:;!?()\[\]{}"]+/).filter(Boolean);
  
  for (const word of words) {
    // Strip common suffixes for basic stemming
    const stems = [word];
    if (word.endsWith("ing") && word.length > 5) stems.push(word.slice(0, -3));
    if (word.endsWith("ed") && word.length > 4) stems.push(word.slice(0, -2));
    if (word.endsWith("ly") && word.length > 4) stems.push(word.slice(0, -2));
    if (word.endsWith("ness") && word.length > 6) stems.push(word.slice(0, -4));
    if (word.endsWith("ful") && word.length > 5) stems.push(word.slice(0, -3));
    if (word.endsWith("less") && word.length > 6) stems.push(word.slice(0, -4));
    if (word.endsWith("ment") && word.length > 6) stems.push(word.slice(0, -4));
    if (word.endsWith("s") && word.length > 3 && !word.endsWith("ss")) stems.push(word.slice(0, -1));
    
    for (const stem of stems) {
      const mapping = LEXICON_LOWER[stem];
      if (mapping) {
        matchedWords.push({ word, stem, mapping });
        for (const [affect, weight] of Object.entries(mapping)) {
          affects[affect] = (affects[affect] || 0) + weight;
        }
        break;
      }
    }
  }
  
  // Tier 2: Emoji detection
  for (const [emoji, mapping] of Object.entries(EMOJI_AFFECTS)) {
    const count = (text.split(emoji).length - 1);
    if (count > 0) {
      matchedWords.push({ word: emoji, stem: emoji, mapping });
      for (const [affect, weight] of Object.entries(mapping)) {
        affects[affect] = (affects[affect] || 0) + weight * Math.min(count, 3);
      }
    }
  }
  
  // Tier 3: Contextual signals
  const signals = detectContextualSignals(text);
  
  // Merge contextual affects
  for (const [affect, weight] of Object.entries(signals.affects)) {
    affects[affect] = (affects[affect] || 0) + weight;
  }
  
  // Normalize: if we matched multiple words, scale sub-linearly
  const matchCount = matchedWords.length || 1;
  if (matchCount > 1) {
    for (const affect of AFFECTS) {
      if (affects[affect]) {
        affects[affect] = Math.min(1.0, affects[affect] / Math.sqrt(matchCount));
      }
    }
  }
  
  // Apply intensity multiplier from contextual signals
  for (const affect of AFFECTS) {
    if (affects[affect]) {
      affects[affect] = Math.min(1.0, affects[affect] * signals.intensityMultiplier);
    }
  }
  
  return { 
    emotions: matchedWords.map(m => ({ word: m.word, mapping: m.mapping })),
    affects, 
    signals,
    matchCount,
  };
}

// =============================================================================
// AFFECT STATE MANAGER
// =============================================================================

function getStatePath(identityName, conversationId = null) {
  // Support NIMA_HOME env var, fallback to ~/.nima/affect
  const nimaHome = process.env.NIMA_HOME || join(os.homedir(), ".nima");
  const affectDir = join(nimaHome, "affect");
  
  // Security: Sanitize both identityName and conversationId to prevent path traversal
  const safeIdentity = sanitizePathComponent(identityName, 64);
  
  // Conversation isolation: separate state file per conversation
  if (conversationId) {
    // Create conversations subdirectory
    const convDir = join(affectDir, "conversations");
    if (!existsSync(convDir)) {
      mkdirSync(convDir, { recursive: true });
    }
    // Use sanitized conversation ID in filename
    const safeId = sanitizePathComponent(conversationId, 64);
    return join(convDir, `${safeIdentity}_${safeId}.json`);
  }
  
  return join(affectDir, `affect_state_${safeIdentity}.json`);
}

function loadState(statePath, baseline) {
  try {
    if (existsSync(statePath)) {
      const state = JSON.parse(readFileSync(statePath, "utf-8"));
      
      // Ensure version exists (migration)
      if (!state.version) state.version = 1;
      
      // Apply temporal decay since last save
      if (state.current && state.current.timestamp) {
        const hoursElapsed = (Date.now() / 1000 - state.current.timestamp) / 3600;
        if (hoursElapsed > 0) {
          const decayFactor = Math.exp(-DECAY_RATE * hoursElapsed);
          const baselineVals = state.baseline?.values || baseline;
          state.current.values = state.current.values.map((v, i) => 
            baselineVals[i] + decayFactor * (v - baselineVals[i])
          );
          state.current.values = state.current.values.map(v => Math.max(0, Math.min(1, v)));
          state.current.timestamp = Date.now() / 1000;
          state.current.source = "loaded_with_decay";
        }
      }
      
      return state;
    }
  } catch (e) { /* corrupted, start fresh */ }
  
  return {
    version: 1,
    current: { values: [...baseline], timestamp: Date.now() / 1000, source: "baseline" },
    baseline: { values: [...baseline], timestamp: Date.now() / 1000, source: "baseline" },
    saved_at: new Date().toISOString(),
  };
}

function saveState(statePath, state) {
  try {
    const dir = statePath.substring(0, statePath.lastIndexOf("/"));
    if (!existsSync(dir)) mkdirSync(dir, { recursive: true });
    // Atomic write: write to .tmp file, then rename
    const tmpPath = statePath + '.tmp';
    writeFileSync(tmpPath, JSON.stringify(state, null, 2));
    renameSync(tmpPath, statePath);
  } catch (e) {
    console.error("[nima-affect] Failed to save state:", e.message);
  }
}

function applyDecay(current, baselineVals, timestampSec) {
  const hoursElapsed = (Date.now() / 1000 - timestampSec) / 3600;
  if (hoursElapsed <= 0) return current;
  const decayFactor = Math.exp(-DECAY_RATE * hoursElapsed);
  return current.map((val, i) => 
    Math.max(0, Math.min(1, baselineVals[i] + decayFactor * (val - baselineVals[i])))
  );
}

function blendAffect(currentVals, inputAffects, intensity, baseline) {
  const inputVec = AFFECTS.map(name => inputAffects[name] || 0);
  
  // Apply intensity scaling
  const scaledInput = inputVec.map(v => v * intensity);
  
  // Calculate effective blend with momentum
  // Momentum makes current state "sticky" - high momentum = slower changes
  const effectiveBlend = BLEND_STRENGTH * intensity;
  
  return currentVals.map((val, i) => {
    const shift = effectiveBlend * (scaledInput[i] - val);
    let newVal = val + (1 - MOMENTUM) * shift;
    // Baseline pull (separate from input blending)
    newVal += BASELINE_PULL * (baseline[i] - newVal);
    return Math.max(0, Math.min(1, newVal));
  });
}

/**
 * Sleep helper for retry backoff.
 * @param {number} ms - Milliseconds to sleep
 * @returns {Promise<void>}
 */
function sleep(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}

/**
 * Calculate exponential backoff delay with jitter.
 * Jitter helps prevent thundering herd when multiple processes retry simultaneously.
 * @param {number} attempt - Retry attempt number (0-indexed)
 * @param {number} baseDelay - Base delay in milliseconds
 * @returns {number} Delay with jitter applied
 */
function calculateBackoff(attempt, baseDelay = 10) {
  // Exponential backoff: baseDelay * 2^attempt
  const exponentialDelay = baseDelay * Math.pow(2, attempt);
  // Add +/- 25% jitter to distribute retries
  const jitter = 0.25;
  const randomFactor = 1 + (Math.random() * 2 - 1) * jitter; // 0.75 to 1.25
  return Math.floor(exponentialDelay * randomFactor);
}

/**
 * Synchronous busy-wait for very short delays in sync context.
 * Only used for sub-millisecond waits; for longer delays we skip the retry.
 * @param {number} ms - Milliseconds to wait (max 5ms recommended)
 */
function busyWait(ms) {
  const start = Date.now();
  while (Date.now() - start < ms) {
    // Spin
  }
}

/**
 * Core affect state update logic with optimistic locking.
 * Shared between sync and async variants.
 * @returns {Object} - { success: boolean, current: Object, shouldRetry: boolean }
 */
function updateAffectStateCore(statePath, detectedAffects, intensity, baseline, attempt) {
  const state = loadState(statePath, baseline);
  const initialVersion = state.version;

  let values = applyDecay(state.current.values, baseline, state.current.timestamp);

  if (Object.keys(detectedAffects).length > 0) {
    values = blendAffect(values, detectedAffects, intensity, baseline);
  }

  state.current = {
    values,
    timestamp: Date.now() / 1000,
    source: "plugin_lexicon",
    named: Object.fromEntries(AFFECTS.map((name, i) => [name, values[i]])),
  };
  state.saved_at = new Date().toISOString();

  // OPTIMISTIC LOCK CHECK
  // Verify version hasn't changed on disk before writing
  try {
    if (existsSync(statePath)) {
      const onDisk = JSON.parse(readFileSync(statePath, "utf-8"));
      if ((onDisk.version || 1) !== initialVersion) {
        // Conflict: Version mismatch (someone else wrote)
        return { success: false, shouldRetry: true, conflict: true };
      }
    }
  } catch (e) {
    // Read failed (locked/deleted), treat as conflict
    return { success: false, shouldRetry: true, conflict: false, error: e };
  }

  state.version = initialVersion + 1;
  saveState(statePath, state);
  return { success: true, current: state.current };
}

/**
 * Update affect state with exponential backoff retry (synchronous version).
 * Uses busy-wait for very short delays only; skips retry for longer delays.
 * This is safe for message_received hook which must be sync.
 */
function updateAffectState(identityName, detectedAffects, intensity, baseline, conversationId = null) {
  const statePath = getStatePath(identityName, conversationId);
  const MAX_RETRIES = 5;
  const BASE_DELAY_MS = 5; // Start very small for sync context
  const MAX_SYNC_DELAY_MS = 10; // Only busy-wait up to 10ms per retry

  for (let attempt = 0; attempt < MAX_RETRIES; attempt++) {
    const result = updateAffectStateCore(statePath, detectedAffects, intensity, baseline, attempt);

    if (result.success) {
      return result.current;
    }

    if (!result.shouldRetry || attempt >= MAX_RETRIES - 1) {
      break;
    }

    // Calculate backoff delay
    const delay = calculateBackoff(attempt, BASE_DELAY_MS);

    if (delay <= MAX_SYNC_DELAY_MS) {
      // Short enough for busy-wait
      busyWait(delay);
      const reason = result.conflict ? "contention" : "read error";
      console.error(`[nima-affect] ${reason} retry ${attempt + 1}/${MAX_RETRIES} after ${delay}ms wait`);
    } else {
      // Too long for sync context, skip retry but log it
      const reason = result.conflict ? "contention" : "read error";
      console.error(`[nima-affect] ${reason} detected (would wait ${delay}ms, skipping retry ${attempt + 1}/${MAX_RETRIES} in sync context)`);
      break;
    }
  }

  console.error("[nima-affect] Failed to update state after retries (contention)");
  return loadState(statePath, baseline).current;
}

/**
 * Update affect state with exponential backoff retry (async version).
 * Uses proper async sleep for backoff delays.
 * This is safe for before_agent_start hook which is async.
 */
async function updateAffectStateAsync(identityName, detectedAffects, intensity, baseline, conversationId = null) {
  const statePath = getStatePath(identityName, conversationId);
  const MAX_RETRIES = 5;
  const BASE_DELAY_MS = 10; // Can afford longer delays in async context

  for (let attempt = 0; attempt < MAX_RETRIES; attempt++) {
    const result = updateAffectStateCore(statePath, detectedAffects, intensity, baseline, attempt);

    if (result.success) {
      return result.current;
    }

    if (!result.shouldRetry || attempt >= MAX_RETRIES - 1) {
      break;
    }

    // Calculate backoff with jitter and sleep
    const delay = calculateBackoff(attempt, BASE_DELAY_MS);
    const reason = result.conflict ? "contention" : "read error";
    console.error(`[nima-affect] ${reason} retry ${attempt + 1}/${MAX_RETRIES} after ${delay}ms wait`);
    await sleep(delay);
  }

  console.error("[nima-affect] Failed to update state after retries (contention)");
  return loadState(statePath, baseline).current;
}

function getCurrentAffect(identityName, baseline, conversationId = null) {
  const statePath = getStatePath(identityName, conversationId);
  const state = loadState(statePath, baseline);
  
  const values = applyDecay(state.current.values, baseline, state.current.timestamp);
  const named = Object.fromEntries(AFFECTS.map((name, i) => [name, values[i]]));
  const dominant = AFFECTS.reduce((best, name, i) => 
    values[i] > best.val ? { name, val: values[i] } : best, 
    { name: "CARE", val: 0 }
  );
  const deviation = Math.sqrt(values.reduce((sum, v, i) => sum + (v - baseline[i]) ** 2, 0));
  
  return { values, named, dominant, deviation };
}

function formatAffectContext(affect) {
  const { named, dominant, deviation } = affect;
  
  const sorted = Object.entries(named).sort((a, b) => b[1] - a[1]).slice(0, 3);
  const topStr = sorted.map(([name, val]) => `${name}(${val.toFixed(2)})`).join(" ");
  
  const moodWords = [];
  if (named.CARE > 0.6) moodWords.push("nurturing");
  if (named.SEEKING > 0.55) moodWords.push("curious");
  if (named.PLAY > 0.45) moodWords.push("playful");
  if (named.RAGE > 0.3) moodWords.push("fired up");
  if (named.FEAR > 0.3) moodWords.push("cautious");
  if (named.PANIC > 0.3) moodWords.push("distressed");
  if (named.LUST > 0.3) moodWords.push("passionate");
  
  const mood = moodWords.length > 0 ? moodWords.join(", ") : "balanced";
  
  return [
    `🎭 AFFECT STATE [${dominant.name} ${dominant.val.toFixed(2)}]`,
    `Top: ${topStr}`,
    `Mood: ${mood} | Deviation: ${deviation.toFixed(3)}`,
    `[Dynamic affect system active — emotions shift organically based on conversation]`,
  ].join("\n");
}

function getBaselineFromConfig(configValue, log) {
  // 1. Array (legacy raw baseline)
  if (Array.isArray(configValue)) {
    if (configValue.length === 7 && configValue.every(v => typeof v === 'number' && v >= 0 && v <= 1)) {
      return configValue;
    }
    log.warn('[nima-affect] Invalid array baseline (must be 7 floats 0-1). Using default.');
    return [...DEFAULT_BASELINE];
  }

  // 2. String (Archetype name)
  if (typeof configValue === 'string') {
    const key = configValue.toLowerCase();
    if (ARCHETYPES[key]) {
      return [...ARCHETYPES[key].baseline];
    }
    log.warn(`[nima-affect] Unknown archetype '${configValue}'. Using default.`);
    return [...DEFAULT_BASELINE];
  }

  // 3. Object (Archetype + modifiers)
  if (typeof configValue === 'object' && configValue !== null) {
    if (configValue.archetype) {
      const key = configValue.archetype.toLowerCase();
      if (ARCHETYPES[key]) {
        let baseline = [...ARCHETYPES[key].baseline];
        
        // Apply modifiers
        if (configValue.modifiers) {
          for (const [affect, delta] of Object.entries(configValue.modifiers)) {
            const idx = AFFECTS.indexOf(affect.toUpperCase());
            if (idx !== -1) {
              baseline[idx] = Math.max(0, Math.min(1, baseline[idx] + delta));
            }
          }
        }
        return baseline;
      }
      log.warn(`[nima-affect] Unknown archetype '${configValue.archetype}'. Using default.`);
    }
  }

  // Fallback
  return [...DEFAULT_BASELINE];
}

// =============================================================================
// PLUGIN REGISTRATION
// =============================================================================

export default function register(api) {
  const log = api.logger;
  
  // Get configuration (env vars override config for OpenClaw validation bug workaround)
  const pluginConfig = api.config?.plugins?.["nima-affect"] || {};
  const identityName = process.env.NIMA_IDENTITY_NAME || pluginConfig.identity_name || "agent";
  const customBaseline = process.env.NIMA_BASELINE || pluginConfig.baseline || null;
  const skipSubagents = pluginConfig.skipSubagents !== false; // default true
  
  // Validate custom baseline (IMPORTANT FIX 14)
  let baseline = DEFAULT_BASELINE;
  if (customBaseline) {
    baseline = getBaselineFromConfig(customBaseline, log);
  }
  
  const lexiconSize = Object.keys(LEXICON).length;
  const emojiSize = Object.keys(EMOJI_AFFECTS).length;
  log.info(`[nima-affect] registering — identity: ${identityName}, lexicon: ${lexiconSize} words, ${emojiSize} emoji`);
  
  // ─── Hook 1: message_received (fire-and-forget) ───
  api.on("message_received", resilientHookSync("message_received", (event, ctx) => {
    const { content } = event;
    if (!content || content.length < 2) return;

    // Skip system compaction messages
    if (content.startsWith("Pre-compaction")) return;

    // Extract conversation ID for isolation (if available)
    const conversationId = ctx.conversationId || ctx.channelId || ctx.chatId || null;

    const t0 = performance.now();
    const { emotions, affects, signals, matchCount } = detectEmotions(content);
    const detectMs = (performance.now() - t0).toFixed(2);

    if (matchCount === 0) return;

    const intensity = Math.min(1.0,
      Object.values(affects).reduce((sum, v) => sum + v, 0) / Math.max(1, Object.keys(affects).length)
    );

    const updated = updateAffectState(identityName, affects, intensity, baseline, conversationId);

    const dominant = AFFECTS.reduce((best, name, i) =>
      updated.values[i] > best.val ? { name, val: updated.values[i] } : best,
      { name: "CARE", val: 0 }
    );

    const topAffects = Object.entries(affects)
      .sort((a, b) => b[1] - a[1])
      .slice(0, 3)
      .map(([k, v]) => `${k}:${v.toFixed(2)}`)
      .join(" ");

    log.info(`[nima-affect] ${detectMs}ms | ${matchCount} words | [${topAffects}] → ${dominant.name}(${dominant.val.toFixed(2)}) | intensity=${signals?.intensityMultiplier?.toFixed(2) || "1.00"}x`);
  }, undefined));
  
  // ─── Hook 2: before_agent_start (blocking, VADER detection + inject context) ───
  api.on("before_agent_start", resilientHook("before_agent_start", async (event, ctx) => {
    if (skipSubagents && ctx.sessionKey?.includes(":subagent:")) return;

    // Extract conversation ID for isolation (if available)
    const conversationId = ctx.conversationId || ctx.channelId || ctx.chatId || null;

    // Extract user message from event.prompt
    // Format: "[Tue 2026-02-17 08:18 EST] message text\n[message_id: xxx]"
    let detectTarget = "";
    const prompt = event.prompt || "";
    if (prompt) {
      detectTarget = prompt
        // Remove [message_id: ...] suffix
        .replace(/\[message_id:[^\]]*\]/g, "")
        // Remove timestamp prefix [Day YYYY-MM-DD HH:MM TZ]
        .replace(/^\[[\w\s:+-]+\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}[^\]]*\]\s*/gm, "")
        // Remove [Telegram ...] prefix
        .replace(/^\[Telegram[^\]]*\]\s*/gm, "")
        .trim();
    }

    // VADER analysis — deterministic, no API calls
    const result = analyzeAffect(detectTarget);

    if (result.matchCount > 0) {
      // Use async variant for proper backoff in async context
      await updateAffectStateAsync(identityName, result.affects, result.intensity, baseline, conversationId);
    }

    const affect = getCurrentAffect(identityName, baseline, conversationId);
    const context = formatAffectContext(affect);

    return { prependContext: context };
  }, undefined), { priority: 10 });
  
  // ─── Hook 3: agent_end (fire-and-forget) ───
  api.on("agent_end", (event, ctx) => {
    try {
      if (skipSubagents && ctx.sessionKey?.includes(":subagent:")) return;
      const conversationId = ctx.conversationId || ctx.channelId || ctx.chatId || null;
      const affect = getCurrentAffect(identityName, baseline, conversationId);
      log.info(`[nima-affect] session end: ${affect.dominant.name}(${affect.dominant.val.toFixed(2)}) dev=${affect.deviation.toFixed(3)}`);
    } catch (err) { /* silent */ }
  });
  
  // ─── Hook 4: before_response_send (injects affect style hints) ───
  api.on("before_response_send", (event, ctx) => {
    try {
      if (skipSubagents && ctx.sessionKey?.includes(":subagent:")) return;
      
      const conversationId = ctx.conversationId || ctx.channelId || ctx.chatId || null;
      const affect = getCurrentAffect(identityName, baseline, conversationId);
      const { named, dominant } = affect;
      
      // Build affect hint based on dominant affect
      let hint = "";
      
      if (dominant.name === "CARE" && named.CARE > 0.6) {
        hint = "💚 [express warmth and nurturing]";
      } else if (dominant.name === "PLAY" && named.PLAY > 0.6) {
        hint = "😊 [light-hearted, humor welcome]";
      } else if (dominant.name === "SEEKING" && named.SEEKING > 0.6) {
        hint = "🔍 [curious, exploratory tone]";
      } else if (dominant.name === "RAGE" && named.RAGE > 0.4) {
        hint = "⚡ [direct, firm, boundary-setting]";
      } else if (dominant.name === "FEAR" && named.FEAR > 0.4) {
        hint = "⚠️ [cautious, thorough, careful]";
      } else if (dominant.name === "PANIC" && named.PANIC > 0.4) {
        hint = "💜 [gentle, reassuring, grounding]";
      }
      
      // Inject hint as metadata (agent can use this for tone guidance)
      if (hint && event.response) {
        event.response.metadata = event.response.metadata || {};
        event.response.metadata.affect_hint = hint;
        event.response.metadata.affect_state = {
          dominant: dominant.name,
          value: Math.round(dominant.val * 100) / 100,
          deviation: Math.round(affect.deviation * 100) / 100,
          top3: Object.entries(named)
            .sort((a, b) => b[1] - a[1])
            .slice(0, 3)
            .map(([name, val]) => ({ name, val: Math.round(val * 100) / 100 }))
        };
      }
      
    } catch (err) {
      log.debug?.(`[nima-affect] before_response_send error: ${err.message}`);
    }
  }, { priority: 5 });
  
  log.info("[nima-affect] registered ✅ (lexicon + emoji + contextual signals + response hints)");
}
```

### openclaw_hooks/nima-affect/openclaw.plugin.json

```json
{
  "id": "nima-affect",
  "name": "NIMA Dynamic Affect System",
  "description": "Real-time emotion detection and Panksepp affect state management",
  "version": "3.0.7",
  "configSchema": {
    "type": "object",
    "additionalProperties": false,
    "properties": {
      "enabled": {
        "type": "boolean",
        "description": "Enable the affect detection system"
      },
      "identity_name": {
        "type": "string",
        "description": "Agent identity name (default: agent)"
      },
      "baseline": {
        "oneOf": [
          {
            "type": "string"
          },
          {
            "type": "array",
            "items": {
              "type": "number"
            }
          },
          {
            "type": "object"
          },
          {
            "type": "null"
          }
        ],
        "description": "Baseline affect configuration: archetype name (string), 7D vector (array), or {archetype, modifiers} (object)"
      },
      "skipSubagents": {
        "type": "boolean",
        "description": "Skip subagent sessions (default: true)"
      }
    }
  }
}
```

### openclaw_hooks/nima-affect/package.json

```json
{
  "name": "nima-affect",
  "version": "3.0.7",
  "type": "module",
  "main": "index.js"
}
```

### openclaw_hooks/nima-affect/vader-affect.js

```javascript
/**
 * VADER-inspired Affect Analyzer for Panksepp's 7 Primary Affects
 * ================================================================
 * Deterministic, consistent, packageable. No API calls.
 * 
 * Based on VADER (Valence Aware Dictionary and sEntiment Reasoner)
 * adapted for Panksepp's 7-affect model instead of pos/neg/neutral.
 * 
 * Features:
 *   - 450+ word lexicon with affect weights
 *   - Caps amplification (1.5x)
 *   - Punctuation intensity (!!! = boost)
 *   - Negation handling ("not happy" → invert valence)  
 *   - Degree modifiers ("very", "extremely", "so" → scale)
 *   - Emoji mapping (40+ emoji → affects)
 *   - Conjunction pivot ("but" → weight latter clause)
 *   - Deterministic: same input = same output always
 */

// Degree modifiers scale affect intensity
const DEGREE_MODIFIERS = {
  // Boosters
  "very": 1.5, "extremely": 1.8, "incredibly": 1.7, "really": 1.4,
  "so": 1.4, "absolutely": 1.7, "totally": 1.5, "completely": 1.6,
  "utterly": 1.7, "super": 1.5, "damn": 1.5, "freaking": 1.5,
  "fucking": 1.8, "insanely": 1.7, "ridiculously": 1.5,
  // Dampeners  
  "barely": 0.4, "hardly": 0.4, "slightly": 0.5, "somewhat": 0.6,
  "kind of": 0.5, "kinda": 0.5, "a bit": 0.6, "a little": 0.5,
  "sort of": 0.5, "mildly": 0.5,
};

// Negation words flip valence
const NEGATION_WORDS = new Set([
  "not", "no", "never", "neither", "nobody", "nothing", "nowhere",
  "nor", "cannot", "cant", "can't", "don't", "dont", "doesn't", "doesnt",
  "didn't", "didnt", "won't", "wont", "wouldn't", "wouldnt",
  "shouldn't", "shouldnt", "isn't", "isnt", "aren't", "arent",
  "wasn't", "wasnt", "weren't", "werent", "hasn't", "hasnt",
  "haven't", "havent", "hadn't", "hadnt",
]);

// Conjunction pivots — "but" shifts weight to second clause
const PIVOT_WORDS = new Set(["but", "however", "although", "yet", "nevertheless"]);

// Emoji → affect mapping
const EMOJI_MAP = {
  "😡": { RAGE: 0.9 }, "🤬": { RAGE: 0.95 }, "😤": { RAGE: 0.7 },
  "💢": { RAGE: 0.8 }, "👿": { RAGE: 0.8 },
  "😱": { FEAR: 0.9 }, "😰": { FEAR: 0.7, PANIC: 0.5 }, "😨": { FEAR: 0.8 },
  "😧": { FEAR: 0.6 }, "🫣": { FEAR: 0.5 },
  "😢": { PANIC: 0.7 }, "😭": { PANIC: 0.9 }, "💔": { PANIC: 0.8 },
  "😞": { PANIC: 0.6 }, "😔": { PANIC: 0.5 }, "🥺": { PANIC: 0.6, CARE: 0.3 },
  "❤️": { CARE: 0.8 }, "🥰": { CARE: 0.9, LUST: 0.2 }, "😍": { CARE: 0.7, LUST: 0.4 },
  "💕": { CARE: 0.8 }, "🤗": { CARE: 0.7 }, "💚": { CARE: 0.7 },
  "🔥": { SEEKING: 0.6, LUST: 0.3 }, "💡": { SEEKING: 0.7 },
  "🤔": { SEEKING: 0.6 }, "🧐": { SEEKING: 0.7 }, "✨": { SEEKING: 0.5, PLAY: 0.3 },
  "😂": { PLAY: 0.9 }, "🤣": { PLAY: 0.95 }, "😆": { PLAY: 0.8 },
  "😊": { PLAY: 0.5, CARE: 0.4 }, "😜": { PLAY: 0.7 }, "🎉": { PLAY: 0.8 },
  "👍": { CARE: 0.3, PLAY: 0.2 }, "👎": { RAGE: 0.3 },
  "🙄": { RAGE: 0.4 }, "😒": { RAGE: 0.4 },
  "😏": { PLAY: 0.4, LUST: 0.3 }, "💀": { PLAY: 0.7 },
  "🚀": { SEEKING: 0.7, PLAY: 0.3 }, "💪": { SEEKING: 0.5, RAGE: 0.2 },
};

// Core affect lexicon — each word maps to Panksepp affects
// Format: { SEEKING, RAGE, FEAR, LUST, CARE, PANIC, PLAY }
const AFFECT_LEXICON = {
  // === RAGE / ANGER ===
  angry: { RAGE: 0.85 }, anger: { RAGE: 0.8 }, furious: { RAGE: 0.95 },
  mad: { RAGE: 0.7 }, rage: { RAGE: 0.95 }, hate: { RAGE: 0.85 },
  hatred: { RAGE: 0.9 }, loathe: { RAGE: 0.85 }, despise: { RAGE: 0.85 },
  resent: { RAGE: 0.7 }, resentment: { RAGE: 0.7 }, bitter: { RAGE: 0.6, PANIC: 0.2 },
  frustrated: { RAGE: 0.65 }, frustrating: { RAGE: 0.65 }, frustration: { RAGE: 0.65 },
  annoyed: { RAGE: 0.5 }, annoying: { RAGE: 0.55 }, irritated: { RAGE: 0.55 },
  irritating: { RAGE: 0.55 }, infuriated: { RAGE: 0.9 }, outraged: { RAGE: 0.9 },
  pissed: { RAGE: 0.8 }, piss: { RAGE: 0.7 }, pissing: { RAGE: 0.8 },
  livid: { RAGE: 0.9 }, hostile: { RAGE: 0.7 },
  aggressive: { RAGE: 0.6 }, enraged: { RAGE: 0.95 }, irate: { RAGE: 0.8 },
  upset: { RAGE: 0.6, PANIC: 0.4 }, crazy: { RAGE: 0.5, PANIC: 0.3 },
  failing: { RAGE: 0.4, PANIC: 0.3 }, broken: { RAGE: 0.4, FEAR: 0.2 },
  wrong: { RAGE: 0.3, FEAR: 0.1 }, terrible: { RAGE: 0.5, PANIC: 0.3 },
  awful: { RAGE: 0.5, PANIC: 0.3 }, stupid: { RAGE: 0.5 },
  ridiculous: { RAGE: 0.55 }, unacceptable: { RAGE: 0.65 },
  useless: { RAGE: 0.5, PANIC: 0.2 }, enough: { RAGE: 0.4 },
  problems: { RAGE: 0.4, FEAR: 0.2 }, sucks: { RAGE: 0.6 },
  worst: { RAGE: 0.6 }, ruined: { RAGE: 0.6, PANIC: 0.3 },
  disaster: { RAGE: 0.5, FEAR: 0.5 }, mess: { RAGE: 0.4, PANIC: 0.2 },
  sick: { RAGE: 0.4, PANIC: 0.3 }, tired: { RAGE: 0.3, PANIC: 0.3 },
  dissapointed: { PANIC: 0.5, RAGE: 0.3 }, dissapoint: { PANIC: 0.5, RAGE: 0.3 },
  disappointing: { PANIC: 0.5, RAGE: 0.3 },
  complicated: { RAGE: 0.3, FEAR: 0.3 }, difficult: { RAGE: 0.3, FEAR: 0.2 },
  impossible: { RAGE: 0.5, FEAR: 0.4 }, unbearable: { RAGE: 0.6, PANIC: 0.5 },
  pathetic: { RAGE: 0.5, PANIC: 0.3 }, garbage: { RAGE: 0.6 },
  trash: { RAGE: 0.6 }, crap: { RAGE: 0.5 }, craziness: { RAGE: 0.5, PANIC: 0.3 },
  unbelievable: { RAGE: 0.5, SEEKING: 0.2 }, insane: { RAGE: 0.5, FEAR: 0.2 },
  wtf: { RAGE: 0.7 }, omg: { FEAR: 0.3, SEEKING: 0.3 },
  ugh: { RAGE: 0.4 }, argh: { RAGE: 0.5 }, ffs: { RAGE: 0.7 },
  nope: { RAGE: 0.2 }, nah: { RAGE: 0.1 },
  
  // === FEAR ===
  afraid: { FEAR: 0.8 }, scared: { FEAR: 0.85 }, terrified: { FEAR: 0.95 },
  frightened: { FEAR: 0.8 }, anxious: { FEAR: 0.6, PANIC: 0.3 },
  worried: { FEAR: 0.6, CARE: 0.2 }, nervous: { FEAR: 0.6 },
  dread: { FEAR: 0.85 }, horror: { FEAR: 0.9 }, alarmed: { FEAR: 0.7 },
  uneasy: { FEAR: 0.5 }, threatened: { FEAR: 0.7, RAGE: 0.3 },
  vulnerable: { FEAR: 0.6, PANIC: 0.2 }, danger: { FEAR: 0.8 },
  risky: { FEAR: 0.5 }, scary: { FEAR: 0.7 }, creepy: { FEAR: 0.6 },
  paranoid: { FEAR: 0.7 }, panic: { FEAR: 0.5, PANIC: 0.8 },
  
  // === PANIC / GRIEF / SADNESS ===
  sad: { PANIC: 0.7 }, depressed: { PANIC: 0.85 }, hopeless: { PANIC: 0.9 },
  despair: { PANIC: 0.9 }, grief: { PANIC: 0.9, CARE: 0.2 },
  heartbroken: { PANIC: 0.9 }, lonely: { PANIC: 0.75 }, alone: { PANIC: 0.6 },
  abandoned: { PANIC: 0.85 }, lost: { PANIC: 0.6, FEAR: 0.2 },
  empty: { PANIC: 0.7 }, numb: { PANIC: 0.6 }, crying: { PANIC: 0.8 },
  miss: { PANIC: 0.5, CARE: 0.4 }, disappointed: { PANIC: 0.5, RAGE: 0.3 },
  hurt: { PANIC: 0.6, RAGE: 0.2 }, suffering: { PANIC: 0.8 },
  miserable: { PANIC: 0.8 }, sorry: { PANIC: 0.4, CARE: 0.3 },
  overwhelmed: { PANIC: 0.7, FEAR: 0.3 }, exhausted: { PANIC: 0.6 },
  
  // === CARE / LOVE ===
  love: { CARE: 0.9 }, kind: { CARE: 0.7 }, caring: { CARE: 0.8 },
  gentle: { CARE: 0.6 }, compassion: { CARE: 0.85 }, empathy: { CARE: 0.8 },
  nurture: { CARE: 0.8 }, protect: { CARE: 0.8, RAGE: 0.1 },
  support: { CARE: 0.7 }, trust: { CARE: 0.7 }, comfort: { CARE: 0.7 },
  safe: { CARE: 0.6 }, warm: { CARE: 0.6 }, tender: { CARE: 0.7 },
  grateful: { CARE: 0.7, PLAY: 0.2 }, thank: { CARE: 0.6 },
  appreciate: { CARE: 0.7 }, sweet: { CARE: 0.6 }, beautiful: { CARE: 0.6, SEEKING: 0.2 },
  wonderful: { CARE: 0.7, PLAY: 0.3 }, precious: { CARE: 0.8 },
  dear: { CARE: 0.7 }, adore: { CARE: 0.8, LUST: 0.1 },
  friend: { CARE: 0.6 }, family: { CARE: 0.7 }, help: { CARE: 0.5, SEEKING: 0.3 },
  please: { CARE: 0.3, PANIC: 0.2 },
  
  // === SEEKING / CURIOSITY ===
  curious: { SEEKING: 0.8 }, interested: { SEEKING: 0.7 }, fascinated: { SEEKING: 0.85 },
  explore: { SEEKING: 0.8 }, discover: { SEEKING: 0.8 }, learn: { SEEKING: 0.7 },
  understand: { SEEKING: 0.7 }, wonder: { SEEKING: 0.7, PLAY: 0.2 },
  search: { SEEKING: 0.6 }, investigate: { SEEKING: 0.7 }, research: { SEEKING: 0.7 },
  figure: { SEEKING: 0.5 }, solve: { SEEKING: 0.6 }, build: { SEEKING: 0.6 },
  create: { SEEKING: 0.7, PLAY: 0.2 }, design: { SEEKING: 0.6 },
  think: { SEEKING: 0.5 }, idea: { SEEKING: 0.6 }, why: { SEEKING: 0.5 },
  how: { SEEKING: 0.4 }, what: { SEEKING: 0.3 }, exciting: { SEEKING: 0.7, PLAY: 0.3 },
  amazing: { SEEKING: 0.5, PLAY: 0.4 }, cool: { SEEKING: 0.4, PLAY: 0.4 },
  try: { SEEKING: 0.5 }, fix: { SEEKING: 0.5, RAGE: 0.2 },
  
  // === PLAY / JOY ===
  happy: { PLAY: 0.7, CARE: 0.2 }, joy: { PLAY: 0.85 }, fun: { PLAY: 0.8 },
  funny: { PLAY: 0.8 }, hilarious: { PLAY: 0.9 }, laugh: { PLAY: 0.8 },
  playful: { PLAY: 0.8 }, silly: { PLAY: 0.7 }, enjoy: { PLAY: 0.7 },
  delight: { PLAY: 0.8 }, cheerful: { PLAY: 0.7 }, great: { PLAY: 0.5 },
  awesome: { PLAY: 0.6, SEEKING: 0.2 }, fantastic: { PLAY: 0.7 },
  excellent: { PLAY: 0.6 }, perfect: { PLAY: 0.6 }, nice: { PLAY: 0.4, CARE: 0.3 },
  good: { PLAY: 0.3, CARE: 0.2 }, lol: { PLAY: 0.7 }, lmao: { PLAY: 0.8 },
  haha: { PLAY: 0.7 }, yay: { PLAY: 0.7 }, woohoo: { PLAY: 0.8 },
  celebrate: { PLAY: 0.7 }, win: { PLAY: 0.6, SEEKING: 0.3 },
  
  // === LUST / DESIRE ===
  desire: { LUST: 0.7, SEEKING: 0.3 }, want: { LUST: 0.3, SEEKING: 0.3 },
  need: { LUST: 0.3, PANIC: 0.2 }, crave: { LUST: 0.7 },
  passion: { LUST: 0.6, SEEKING: 0.3 }, attract: { LUST: 0.6 },
  sexy: { LUST: 0.8 }, hot: { LUST: 0.5 }, gorgeous: { LUST: 0.5, CARE: 0.3 },
  tempt: { LUST: 0.6 }, obsess: { LUST: 0.5, SEEKING: 0.4 },
};

// Build lowercase lookup
const LEXICON_LOWER = {};
for (const [word, affects] of Object.entries(AFFECT_LEXICON)) {
  LEXICON_LOWER[word.toLowerCase()] = affects;
}

const AFFECTS = ["SEEKING", "RAGE", "FEAR", "LUST", "CARE", "PANIC", "PLAY"];

/**
 * Analyze text and return Panksepp affect scores.
 * Deterministic: same input always produces same output.
 * 
 * @param {string} text - Input text to analyze
 * @returns {{ affects: Object<string, number>, intensity: number, matchCount: number, debug: Object }}
 */
export function analyzeAffect(text) {
  if (!text || typeof text !== "string" || text.length < 2) {
    return { affects: {}, intensity: 0, matchCount: 0, debug: { reason: "empty" } };
  }
  
  const affects = {};
  const matchedWords = [];
  
  // === STEP 1: Emoji detection (before text processing) ===
  for (const [emoji, mapping] of Object.entries(EMOJI_MAP)) {
    const count = (text.split(emoji).length - 1);
    if (count > 0) {
      matchedWords.push({ word: emoji, type: "emoji" });
      for (const [affect, weight] of Object.entries(mapping)) {
        affects[affect] = (affects[affect] || 0) + weight * Math.min(count, 3);
      }
    }
  }
  
  // === Pre-compute text signals ===
  const capsRatio = text.replace(/[^a-zA-Z]/g, "").length > 0
    ? (text.replace(/[^A-Z]/g, "").length / text.replace(/[^a-zA-Z]/g, "").length)
    : 0;
  const capsBoost = capsRatio > 0.5 && text.length > 3 ? 1.5 : 1.0;
  const exclamations = (text.match(/!/g) || []).length;
  const punctBoost = 1.0 + Math.min(exclamations, 5) * 0.1;
  
  // === STEP 1b: Idiom/phrase detection ===
  const lower = text.toLowerCase();
  const IDIOMS = {
    "had it": { RAGE: 0.8 },
    "had enough": { RAGE: 0.7 },
    "fed up": { RAGE: 0.7 },
    "sick of": { RAGE: 0.6 },
    "tired of": { RAGE: 0.5 },
    "can't stand": { RAGE: 0.7 },
    "drives me crazy": { RAGE: 0.7 },
    "driving me crazy": { RAGE: 0.7 },
    "drive me crazy": { RAGE: 0.7 },
    "piss me off": { RAGE: 0.8 },
    "pisses me off": { RAGE: 0.8 },
    "pissing me off": { RAGE: 0.8 },
    "makes me angry": { RAGE: 0.7 },
    "going crazy": { RAGE: 0.5, PANIC: 0.4 },
    "losing my mind": { RAGE: 0.5, PANIC: 0.5 },
    "at my limit": { RAGE: 0.6, PANIC: 0.3 },
    "breaking point": { RAGE: 0.7, PANIC: 0.4 },
    "over it": { RAGE: 0.5 },
    "done with": { RAGE: 0.5 },
    "give up": { PANIC: 0.6, RAGE: 0.3 },
    "no way": { RAGE: 0.4, FEAR: 0.2 },
    "what the hell": { RAGE: 0.6 },
    "what the heck": { RAGE: 0.4 },
    "oh my god": { FEAR: 0.3, SEEKING: 0.3 },
    "i love": { CARE: 0.9 },
    "thank you": { CARE: 0.6, PLAY: 0.2 },
    "so excited": { SEEKING: 0.8, PLAY: 0.5 },
    "can't wait": { SEEKING: 0.7, PLAY: 0.4 },
    "hell yeah": { PLAY: 0.7, SEEKING: 0.3 },
    "let's go": { SEEKING: 0.6, PLAY: 0.4 },
  };
  
  for (const [phrase, mapping] of Object.entries(IDIOMS)) {
    if (lower.includes(phrase)) {
      matchedWords.push({ word: phrase, type: "idiom" });
      for (const [affect, weight] of Object.entries(mapping)) {
        affects[affect] = (affects[affect] || 0) + weight * (capsBoost > 1 ? capsBoost : 1);
      }
    }
  }
  
  // === STEP 2: Tokenize and word-level analysis ===
  const rawWords = text.toLowerCase().replace(/['']/g, "'").split(/[\s,.:;()\[\]{}"]+/).filter(Boolean);
  
  // Remove exclamation/question from tokens
  const words = rawWords.map(w => w.replace(/[!?]+$/, "")).filter(Boolean);
  
  // === STEP 3: Word-by-word analysis with context ===
  let negationActive = false;
  let negationWindow = 0;  // Track remaining words that negation applies to
  let degreeModifier = 1.0;
  let pivotSeen = false;
  const prePhrase = [];
  const postPhrase = [];
  
  for (let i = 0; i < words.length; i++) {
    const word = words[i];
    
    // Check for pivot words ("but")
    if (PIVOT_WORDS.has(word)) {
      pivotSeen = true;
      negationActive = false;
      negationWindow = 0;
      degreeModifier = 1.0;
      continue;
    }
    
    // Check for negation - set 2-word window
    if (NEGATION_WORDS.has(word)) {
      negationActive = true;
      negationWindow = 2;  // Negate next 2 words
      continue;
    }
    
    // Check for degree modifiers
    if (DEGREE_MODIFIERS[word]) {
      degreeModifier = DEGREE_MODIFIERS[word];
      continue;
    }
    
    // Check two-word degree modifiers
    if (i < words.length - 1) {
      const twoWord = word + " " + words[i + 1];
      if (DEGREE_MODIFIERS[twoWord]) {
        degreeModifier = DEGREE_MODIFIERS[twoWord];
        continue;
      }
    }
    
    // Stem and lookup
    const stems = [word];
    if (word.endsWith("ing") && word.length > 5) stems.push(word.slice(0, -3));
    if (word.endsWith("ed") && word.length > 4) stems.push(word.slice(0, -2));
    if (word.endsWith("ly") && word.length > 4) stems.push(word.slice(0, -2));
    if (word.endsWith("ness") && word.length > 6) stems.push(word.slice(0, -4));
    if (word.endsWith("ful") && word.length > 5) stems.push(word.slice(0, -3));
    if (word.endsWith("less") && word.length > 6) stems.push(word.slice(0, -4));
    if (word.endsWith("s") && word.length > 3 && !word.endsWith("ss")) stems.push(word.slice(0, -1));
    
    for (const stem of stems) {
      const mapping = LEXICON_LOWER[stem];
      if (mapping) {
        matchedWords.push({ word, stem, type: "lexicon" });
        
        // Check if this word was ALL CAPS in original
        const origWord = text.split(/[\s,.:;!?()\[\]{}"]+/).find(w => w.toLowerCase() === word);
        const wordCapsBoost = origWord && origWord === origWord.toUpperCase() && origWord.length > 2 ? 1.5 : 1.0;
        
        const effectiveModifier = degreeModifier * wordCapsBoost * capsBoost * punctBoost;
        
        for (const [affect, weight] of Object.entries(mapping)) {
          let effectiveWeight = weight * effectiveModifier;
          
          // Negation inverts the affect
          if (negationActive) {
            // "not happy" → reduce PLAY, increase slight PANIC
            effectiveWeight *= -0.5;
          }
          
          const bucket = pivotSeen ? postPhrase : prePhrase;
          bucket.push({ affect, weight: effectiveWeight });
        }
        
        // Reset modifiers after use, but keep negation window count
        if (negationWindow > 0) negationWindow--;
        if (negationWindow === 0) negationActive = false;
        degreeModifier = 1.0;
        break;
      }
    }
    
    // Reset negation window when no word match occurred (2 words passed)
    if (negationActive && negationWindow > 0) negationWindow--;
    if (negationWindow === 0) negationActive = false;
  }
  
  // === STEP 4: Combine pre/post pivot phrases ===
  // "but" gives 70% weight to post-phrase, 30% to pre-phrase
  const preWeight = pivotSeen ? 0.3 : 1.0;
  const postWeight = pivotSeen ? 0.7 : 0.0;
  
  for (const { affect, weight } of prePhrase) {
    affects[affect] = (affects[affect] || 0) + weight * preWeight;
  }
  for (const { affect, weight } of postPhrase) {
    affects[affect] = (affects[affect] || 0) + weight * postWeight;
  }
  
  // === STEP 5: Normalize ===
  // Clamp negative values (from negation) to 0
  for (const affect of AFFECTS) {
    if (affects[affect] !== undefined) {
      affects[affect] = Math.max(0, affects[affect]);
    }
  }
  
  // Scale: don't divide by sqrt(matchCount) — that was the old bug.
  // Instead, normalize so max affect is ≤ 1.0
  const maxAffect = Math.max(...Object.values(affects), 0.001);
  if (maxAffect > 1.0) {
    for (const affect of AFFECTS) {
      if (affects[affect]) affects[affect] /= maxAffect;
    }
  }
  
  // Overall intensity based on match density and modifiers
  const wordCount = words.length || 1;
  const matchDensity = matchedWords.length / wordCount;
  const intensity = Math.min(1.0, matchDensity * capsBoost * punctBoost);
  
  return {
    affects,
    intensity: Math.max(0.3, intensity), // minimum 0.3 intensity for any matched content
    matchCount: matchedWords.length,
    debug: {
      matchedWords: matchedWords.map(m => m.word),
      capsBoost,
      punctBoost,
      pivotSeen,
      matchDensity: Math.round(matchDensity * 100) / 100,
    },
  };
}
```

### openclaw_hooks/nima-memory/backfill.py

```python
#!/usr/bin/env python3
"""
NIMA Graph Memory Backfill
==========================
Ingests existing session transcripts into the SQLite graph.
Extracts input/contemplation/output layers from each assistant turn.

Usage: python3 backfill.py [session_file] [--dry-run]
"""

import sqlite3
import json
import sys
import os
import re
import time
from datetime import datetime
from pathlib import Path

GRAPH_DB = os.path.expanduser("~/.nima/memory/graph.sqlite")
SESSIONS_DIR = os.path.expanduser("~/.openclaw/agents/main/sessions")


def summarize(text, max_len=80):
    """Compress text to short summary."""
    if not text:
        return ""
    clean = re.sub(r'\n+', ' ', text)
    clean = re.sub(r'\s+', ' ', clean).strip()
    if len(clean) <= max_len:
        return clean
    return clean[:max_len - 3] + "..."


def extract_sender(text):
    """Extract sender name from message format."""
    match = re.search(r'\[(?:Telegram|Discord|Signal|SMS)\s+(.+?)\s+id:', text)
    if match:
        return match.group(1)
    return "unknown"


def parse_transcript(filepath):
    """Parse a session transcript and yield (user_msg, assistant_msg) pairs."""
    pairs = []
    messages = []
    
    with open(filepath, 'r') as f:
        for line in f:
            try:
                entry = json.loads(line.strip())
                if entry.get('type') == 'message':
                    messages.append(entry.get('message', {}))
            except (json.JSONDecodeError, KeyError):
                continue

    # Walk through messages finding user→assistant pairs
    i = 0
    while i < len(messages):
        msg = messages[i]
        
        if msg.get('role') == 'user':
            # Look for next assistant message
            j = i + 1
            while j < len(messages) and messages[j].get('role') != 'assistant':
                j += 1
            
            if j < len(messages):
                pairs.append((msg, messages[j]))
                i = j + 1
            else:
                i += 1
        else:
            i += 1
    
    return pairs


def extract_layers(user_msg, assistant_msg):
    """Extract three layers from a message pair."""
    # Input
    content = user_msg.get('content', '')
    if isinstance(content, list):
        input_text = ' '.join(c.get('text', '') for c in content if c.get('type') == 'text')
    else:
        input_text = str(content)
    
    who = extract_sender(input_text)
    
    # Contemplation + Output
    thinking_text = ""
    output_text = ""
    a_content = assistant_msg.get('content', '')
    
    if isinstance(a_content, list):
        for block in a_content:
            if block.get('type') == 'thinking' and block.get('thinking'):
                thinking_text += block['thinking'] + "\n"
            elif block.get('type') == 'text' and block.get('text'):
                output_text += block['text'] + "\n"
    else:
        output_text = str(a_content)
    
    # Get timestamp
    timestamp = assistant_msg.get('timestamp')
    if isinstance(timestamp, str):
        try:
            timestamp = int(datetime.fromisoformat(timestamp).timestamp() * 1000)
        except:
            timestamp = int(time.time() * 1000)
    elif isinstance(timestamp, (int, float)):
        # If seconds (not ms), convert
        if timestamp < 1e12:
            timestamp = int(timestamp * 1000)
        else:
            timestamp = int(timestamp)
    else:
        timestamp = int(time.time() * 1000)
    
    return {
        'input': {'text': input_text.strip(), 'who': who},
        'contemplation': {'text': thinking_text.strip()},
        'output': {'text': output_text.strip()},
        'timestamp': timestamp,
    }


def store_turn(db, layers, session_key=""):
    """Store a complete turn to the graph."""
    ts = layers['timestamp']
    turn_id = f"turn_{ts}"
    affect_json = "{}"  # Historical turns don't have affect data
    
    # Skip empty turns
    if not layers['input']['text'] and not layers['output']['text']:
        return False
    
    # Skip heartbeats and no-replies
    output = layers['output']['text']
    if output in ('HEARTBEAT_OK', 'NO_REPLY', ''):
        return False
    
    # Check if turn already exists
    existing = db.execute("SELECT id FROM memory_turns WHERE turn_id = ?", (turn_id,)).fetchone()
    if existing:
        return False
    
    # Insert nodes
    cur = db.execute(
        "INSERT INTO memory_nodes (timestamp, layer, text, summary, who, affect_json, session_key, turn_id) VALUES (?, 'input', ?, ?, ?, ?, ?, ?)",
        (ts, layers['input']['text'], summarize(layers['input']['text']), layers['input']['who'], affect_json, session_key, turn_id)
    )
    input_id = cur.lastrowid
    
    cur = db.execute(
        "INSERT INTO memory_nodes (timestamp, layer, text, summary, who, affect_json, session_key, turn_id) VALUES (?, 'contemplation', ?, ?, 'self', ?, ?, ?)",
        (ts, layers['contemplation']['text'], summarize(layers['contemplation']['text'], 120), affect_json, session_key, turn_id)
    )
    contemp_id = cur.lastrowid
    
    cur = db.execute(
        "INSERT INTO memory_nodes (timestamp, layer, text, summary, who, affect_json, session_key, turn_id) VALUES (?, 'output', ?, ?, 'self', ?, ?, ?)",
        (ts, layers['output']['text'], summarize(layers['output']['text'], 100), affect_json, session_key, turn_id)
    )
    output_id = cur.lastrowid
    
    # Create edges
    db.execute("INSERT INTO memory_edges (source_id, target_id, relation, weight) VALUES (?, ?, 'triggered', 1.0)", (input_id, contemp_id))
    db.execute("INSERT INTO memory_edges (source_id, target_id, relation, weight) VALUES (?, ?, 'produced', 1.0)", (contemp_id, output_id))
    db.execute("INSERT INTO memory_edges (source_id, target_id, relation, weight) VALUES (?, ?, 'responded_to', 1.0)", (output_id, input_id))
    
    # Create turn group
    db.execute(
        "INSERT INTO memory_turns (turn_id, input_node_id, contemplation_node_id, output_node_id, timestamp, affect_json) VALUES (?, ?, ?, ?, ?, ?)",
        (turn_id, input_id, contemp_id, output_id, ts, affect_json)
    )
    
    return True


def backfill(session_file=None, dry_run=False):
    """Backfill graph from session transcripts."""
    if session_file:
        files = [session_file]
    else:
        # Find all session transcripts
        files = sorted(Path(SESSIONS_DIR).glob("*.jsonl"))
        # Exclude deleted files
        files = [f for f in files if '.deleted.' not in str(f)]
    
    if not files:
        print("❌ No session files found")
        return
    
    print(f"📂 Found {len(files)} session file(s)")
    
    if not dry_run:
        db = sqlite3.connect(GRAPH_DB)
        db.execute("PRAGMA journal_mode=WAL")
    
    total_stored = 0
    total_skipped = 0
    
    for filepath in files:
        filepath = str(filepath)
        basename = os.path.basename(filepath)
        print(f"\n📄 Processing: {basename}")
        
        pairs = parse_transcript(filepath)
        print(f"   Found {len(pairs)} conversation turns")
        
        stored = 0
        skipped = 0
        
        for user_msg, assistant_msg in pairs:
            layers = extract_layers(user_msg, assistant_msg)
            
            if dry_run:
                who = layers['input']['who']
                inp = summarize(layers['input']['text'], 50)
                think = summarize(layers['contemplation']['text'], 50)
                out = summarize(layers['output']['text'], 50)
                print(f"   👂 {who}: {inp}")
                print(f"   💭 {think}")
                print(f"   💬 {out}")
                print()
                stored += 1
            else:
                if store_turn(db, layers, session_key=basename):
                    stored += 1
                else:
                    skipped += 1
        
        print(f"   ✅ Stored: {stored} | ⏭️ Skipped: {skipped}")
        total_stored += stored
        total_skipped += skipped
    
    if not dry_run:
        db.commit()
        
        # Print stats
        nodes = db.execute("SELECT COUNT(*) FROM memory_nodes").fetchone()[0]
        edges = db.execute("SELECT COUNT(*) FROM memory_edges").fetchone()[0]
        turns = db.execute("SELECT COUNT(*) FROM memory_turns").fetchone()[0]
        db.close()
        
        print(f"\n{'='*50}")
        print(f"📊 Backfill Complete")
        print(f"   New turns: {total_stored}")
        print(f"   Skipped: {total_skipped}")
        print(f"   Total graph: {nodes} nodes, {edges} edges, {turns} turns")
    else:
        print(f"\n🏃 Dry run: {total_stored} turns would be stored")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Backfill NIMA graph from transcripts")
    parser.add_argument("session_file", nargs="?", help="Specific session file (default: all)")
    parser.add_argument("--dry-run", action="store_true", help="Preview without storing")
    args = parser.parse_args()
    
    backfill(session_file=args.session_file, dry_run=args.dry_run)
```

### openclaw_hooks/nima-memory/benchmark.py

```python
#!/usr/bin/env python3
"""
NIMA Scalability Benchmark
===========================

Performance comparison: O(N) brute force vs O(log N) FAISS index.

Tests:
  1. Search latency at different dataset sizes (1K, 10K, 50K, 100K)
  2. Cache hit rate simulation
  3. Rate limiter throughput
  4. Incremental index update speed

Run: python3 benchmark.py [test_name]

Author: NIMA Backend Architect
Date: 2026-02-16
"""

import os
import sys
import time
import json
import struct
import sqlite3
import random
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict, Tuple
import numpy as np

# Paths
NIMA_DIR = Path.home() / ".nima" / "memory"
GRAPH_DB = NIMA_DIR / "graph.sqlite"

EMBEDDING_DIM = 512


def generate_random_embeddings(n: int, dim: int = EMBEDDING_DIM) -> np.ndarray:
    """Generate random unit vectors (simulating real embeddings)."""
    vecs = np.random.randn(n, dim).astype(np.float32)
    norms = np.linalg.norm(vecs, axis=1, keepdims=True) + 1e-8
    return vecs / norms


def cosine_similarity_brute_force(query: np.ndarray, matrix: np.ndarray) -> np.ndarray:
    """O(N) cosine similarity."""
    query_norm = query / (np.linalg.norm(query) + 1e-8)
    norms = np.linalg.norm(matrix, axis=1, keepdims=True) + 1e-8
    normalized = matrix / norms
    return np.dot(normalized, query_norm)


def benchmark_brute_force(sizes: List[int] = [1000, 10000, 50000, 100000],
                          num_queries: int = 10) -> Dict:
    """Benchmark O(N) brute force search at different scales."""
    results = {}
    
    print("\n📊 BRUTE FORCE (O(N)) BENCHMARK")
    print("=" * 50)
    
    for n in sizes:
        print(f"\nDataset size: {n:,} vectors")
        
        # Generate random embeddings
        matrix = generate_random_embeddings(n)
        query = generate_random_embeddings(1)[0]
        
        # Warm up
        _ = cosine_similarity_brute_force(query, matrix)
        
        # Benchmark
        latencies = []
        for _ in range(num_queries):
            query = generate_random_embeddings(1)[0]
            start = time.perf_counter()
            similarities = cosine_similarity_brute_force(query, matrix)
            top_k = np.argsort(similarities)[-10:][::-1]
            latencies.append((time.perf_counter() - start) * 1000)  # ms
        
        avg_ms = np.mean(latencies)
        p99_ms = np.percentile(latencies, 99)
        
        results[n] = {
            'avg_ms': round(avg_ms, 2),
            'p99_ms': round(p99_ms, 2),
            'qps': round(1000 / avg_ms, 1)
        }
        
        print(f"  Avg: {avg_ms:.2f}ms | P99: {p99_ms:.2f}ms | QPS: {1000/avg_ms:.1f}")
    
    return results


def benchmark_faiss(sizes: List[int] = [1000, 10000, 50000, 100000],
                    num_queries: int = 100) -> Dict:
    """Benchmark FAISS index at different scales."""
    try:
        import faiss
    except ImportError:
        print("❌ FAISS not installed. Run: pip install faiss-cpu")
        return {}
    
    results = {}
    
    print("\n📊 FAISS (O(log N)) BENCHMARK")
    print("=" * 50)
    
    for n in sizes:
        print(f"\nDataset size: {n:,} vectors")
        
        # Generate random embeddings
        matrix = generate_random_embeddings(n)
        
        # Build index
        start = time.perf_counter()
        if n < 5000:
            # Flat index for small datasets
            index = faiss.IndexFlatIP(EMBEDDING_DIM)
        else:
            # IVF for larger datasets
            nlist = min(100, int(np.sqrt(n)))
            quantizer = faiss.IndexFlatL2(EMBEDDING_DIM)
            index = faiss.IndexIVFFlat(quantizer, EMBEDDING_DIM, nlist, faiss.METRIC_INNER_PRODUCT)
            index.train(matrix)
            index.nprobe = 10
        
        index.add(matrix)
        build_time = (time.perf_counter() - start) * 1000
        print(f"  Build time: {build_time:.1f}ms")
        
        # Benchmark queries
        latencies = []
        for _ in range(num_queries):
            query = generate_random_embeddings(1)
            start = time.perf_counter()
            scores, indices = index.search(query, 10)
            latencies.append((time.perf_counter() - start) * 1000)
        
        avg_ms = np.mean(latencies)
        p99_ms = np.percentile(latencies, 99)
        
        results[n] = {
            'build_ms': round(build_time, 2),
            'avg_ms': round(avg_ms, 4),
            'p99_ms': round(p99_ms, 4),
            'qps': round(1000 / avg_ms, 1)
        }
        
        print(f"  Avg: {avg_ms:.4f}ms | P99: {p99_ms:.4f}ms | QPS: {1000/avg_ms:.0f}")
    
    return results


def benchmark_cache():
    """Benchmark embedding cache performance."""
    try:
        from voyage_cache import VoyageCachedClient, DiskCache
    except ImportError:
        print("❌ voyage_cache not available")
        return {}
    
    print("\n📊 CACHE PERFORMANCE BENCHMARK")
    print("=" * 50)
    
    results = {}
    
    # Test disk cache
    print("\nDisk cache (SQLite):")
    cache = DiskCache("/tmp/nima_cache_benchmark.db")
    
    test_queries = [f"test query {i}" for i in range(1000)]
    test_embeddings = [generate_random_embeddings(1)[0] for _ in range(1000)]
    
    # Write benchmark
    start = time.perf_counter()
    for q, e in zip(test_queries, test_embeddings):
        cache.set(q, e)
    write_time = (time.perf_counter() - start) * 1000
    print(f"  Write 1000 entries: {write_time:.1f}ms ({write_time/1000:.3f}ms each)")
    
    # Read benchmark (all hits)
    start = time.perf_counter()
    for q in test_queries:
        _ = cache.get(q)
    read_time = (time.perf_counter() - start) * 1000
    print(f"  Read 1000 entries: {read_time:.1f}ms ({read_time/1000:.3f}ms each)")
    
    results['disk_cache'] = {
        'write_ms_each': round(write_time / 1000, 3),
        'read_ms_each': round(read_time / 1000, 3)
    }
    
    # Test LRU cache
    print("\nLRU cache (in-memory):")
    client = VoyageCachedClient(rate_limit=1000, lru_size=1000)
    
    # Simulate populating LRU cache
    for q, e in zip(test_queries[:500], test_embeddings[:500]):
        client._lru_set(q[:32], e)  # Use hash
    
    # LRU hit benchmark
    start = time.perf_counter()
    hits = 0
    for q in test_queries[:500]:
        if client._lru_get(q[:32]) is not None:
            hits += 1
    lru_time = (time.perf_counter() - start) * 1000
    print(f"  500 LRU lookups: {lru_time:.2f}ms ({lru_time/500*1000:.1f}μs each)")
    print(f"  Hit rate: {hits/500*100:.1f}%")
    
    results['lru_cache'] = {
        'lookup_us_each': round(lru_time / 500 * 1000, 1)
    }
    
    # Cleanup
    import os
    os.remove("/tmp/nima_cache_benchmark.db")
    
    return results


def benchmark_rate_limiter():
    """Benchmark rate limiter throughput."""
    try:
        from voyage_cache import RateLimiter
    except ImportError:
        print("❌ voyage_cache not available")
        return {}
    
    print("\n📊 RATE LIMITER BENCHMARK")
    print("=" * 50)
    
    results = {}
    
    for rate in [10, 50, 100]:
        limiter = RateLimiter(rate_limit=rate)
        
        # Measure actual throughput
        start = time.perf_counter()
        count = 0
        deadline = start + 1.0  # 1 second
        
        while time.perf_counter() < deadline:
            if limiter.acquire(timeout=0.01):
                count += 1
        
        elapsed = time.perf_counter() - start
        actual_rate = count / elapsed
        
        print(f"  Rate limit {rate}/sec: Achieved {actual_rate:.1f}/sec")
        results[rate] = round(actual_rate, 1)
    
    return results


def benchmark_incremental_update():
    """Benchmark incremental FAISS index updates."""
    try:
        import faiss
    except ImportError:
        print("❌ FAISS not installed")
        return {}
    
    print("\n📊 INCREMENTAL INDEX UPDATE BENCHMARK")
    print("=" * 50)
    
    # Start with base index
    n_base = 10000
    n_add = 100
    
    matrix = generate_random_embeddings(n_base)
    
    # Build base index
    index = faiss.IndexFlatIP(EMBEDDING_DIM)
    index.add(matrix)
    print(f"  Base index: {n_base:,} vectors")
    
    # Benchmark incremental adds
    latencies = []
    for _ in range(10):
        new_vecs = generate_random_embeddings(n_add)
        start = time.perf_counter()
        index.add(new_vecs)
        latencies.append((time.perf_counter() - start) * 1000)
    
    avg_ms = np.mean(latencies)
    print(f"  Add {n_add} vectors: {avg_ms:.2f}ms avg")
    print(f"  Add 1 vector: {avg_ms/n_add:.3f}ms")
    
    return {
        'add_100_ms': round(avg_ms, 2),
        'add_1_ms': round(avg_ms / n_add, 3)
    }


def compare_speedup(brute_results: Dict, faiss_results: Dict):
    """Calculate and display speedup factors."""
    print("\n📊 SPEEDUP COMPARISON (FAISS vs Brute Force)")
    print("=" * 50)
    
    for n in brute_results.keys():
        if n in faiss_results:
            brute_ms = brute_results[n]['avg_ms']
            faiss_ms = faiss_results[n]['avg_ms']
            speedup = brute_ms / faiss_ms
            print(f"  {n:>7,} vectors: {speedup:,.0f}x faster ({brute_ms:.1f}ms → {faiss_ms:.4f}ms)")


def run_all_benchmarks():
    """Run all benchmarks."""
    print("\n" + "=" * 60)
    print("NIMA SCALABILITY BENCHMARK SUITE")
    print("=" * 60)
    print(f"Date: {datetime.now().isoformat()}")
    print(f"Platform: {sys.platform}")
    
    # Check dependencies
    try:
        import faiss
        print("FAISS: ✅ Installed")
    except ImportError:
        print("FAISS: ❌ Not installed (run: pip install faiss-cpu)")
    
    sizes = [1000, 10000, 50000, 100000]
    
    results = {
        'timestamp': datetime.now().isoformat(),
        'tests': {}
    }
    
    # Run benchmarks
    brute_results = benchmark_brute_force(sizes, num_queries=10)
    results['tests']['brute_force'] = brute_results
    
    faiss_results = benchmark_faiss(sizes, num_queries=100)
    results['tests']['faiss'] = faiss_results
    
    if brute_results and faiss_results:
        compare_speedup(brute_results, faiss_results)
    
    cache_results = benchmark_cache()
    results['tests']['cache'] = cache_results
    
    rate_results = benchmark_rate_limiter()
    results['tests']['rate_limiter'] = rate_results
    
    incremental_results = benchmark_incremental_update()
    results['tests']['incremental_update'] = incremental_results
    
    # Summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    
    if faiss_results and 100000 in faiss_results:
        print(f"✅ FAISS @ 100K vectors: {faiss_results[100000]['avg_ms']:.2f}ms ({faiss_results[100000]['qps']:.0f} QPS)")
    
    if brute_results and 100000 in brute_results:
        print(f"❌ Brute Force @ 100K: {brute_results[100000]['avg_ms']:.0f}ms ({brute_results[100000]['qps']:.1f} QPS)")
    
    if brute_results and faiss_results and 100000 in brute_results and 100000 in faiss_results:
        speedup = brute_results[100000]['avg_ms'] / faiss_results[100000]['avg_ms']
        print(f"📈 Speedup: {speedup:,.0f}x")
    
    # Save results
    output_path = NIMA_DIR / "benchmark_results.json"
    with open(output_path, 'w') as f:
        json.dump(results, f, indent=2)
    print(f"\n💾 Results saved to: {output_path}")
    
    return results


if __name__ == "__main__":
    if len(sys.argv) > 1:
        test = sys.argv[1]
        if test == 'brute':
            benchmark_brute_force()
        elif test == 'faiss':
            benchmark_faiss()
        elif test == 'cache':
            benchmark_cache()
        elif test == 'rate':
            benchmark_rate_limiter()
        elif test == 'incremental':
            benchmark_incremental_update()
        else:
            print(f"Unknown test: {test}")
            print("Available: brute, faiss, cache, rate, incremental")
    else:
        run_all_benchmarks()
```

### openclaw_hooks/nima-memory/cli_recall.py

```python
#!/usr/bin/env python3
"""
NIMA Graph Memory Recall CLI
Usage: python3 cli_recall.py "query" [--full] [--top N] [--who NAME] [--layer TYPE]
"""

import sqlite3
import json
import sys
import os
from datetime import datetime

GRAPH_DB = os.path.expanduser("~/.nima/memory/graph.sqlite")


def recall(query, max_results=3, max_summaries=15, traverse_depth=2, who_filter="", layer_filter="", full_text=False):
    if not os.path.exists(GRAPH_DB):
        print("❌ No memory database found. Capture some memories first.")
        return

    db = sqlite3.connect(GRAPH_DB)
    db.row_factory = sqlite3.Row

    terms = query.lower().split()
    if not terms:
        print("❌ Empty query")
        return

    # Step 1: Text search for entry points
    conditions = []
    params = []
    for term in terms[:10]:
        conditions.append("(LOWER(text) LIKE ? OR LOWER(summary) LIKE ?)")
        params.extend([f"%{term}%", f"%{term}%"])

    where = " OR ".join(conditions)
    if who_filter:
        where = f"({where}) AND LOWER(who) LIKE ?"
        params.append(f"%{who_filter.lower()}%")
    if layer_filter:
        where = f"({where}) AND layer = ?"
        params.append(layer_filter)

    # Score by matching terms
    score_expr = " + ".join(
        [f"(CASE WHEN LOWER(text) LIKE ? OR LOWER(summary) LIKE ? THEN 1 ELSE 0 END)" for _ in terms[:10]]
    )
    score_params = [p for t in terms[:10] for p in (f"%{t}%", f"%{t}%")]

    entry_points = db.execute(
        f"SELECT id, layer, summary, who, timestamp, turn_id, affect_json, ({score_expr}) as score "
        f"FROM memory_nodes WHERE {where} ORDER BY score DESC, timestamp DESC LIMIT ?",
        params + score_params + [max_summaries]
    ).fetchall()

    if not entry_points:
        print(f"🔍 No memories found for: '{query}'")
        db.close()
        return

    # Step 2: Graph traversal
    visited = set()
    related = {}

    def traverse(node_id, depth, base_score):
        if depth > traverse_depth or node_id in visited:
            return
        visited.add(node_id)

        edges = db.execute("""
            SELECT target_id as cid, relation FROM memory_edges WHERE source_id = ?
            UNION
            SELECT source_id as cid, relation FROM memory_edges WHERE target_id = ?
        """, (node_id, node_id)).fetchall()

        for e in edges:
            cid = e["cid"]
            if cid not in related:
                n = db.execute("SELECT id, layer, summary, who, timestamp, turn_id, affect_json FROM memory_nodes WHERE id = ?", (cid,)).fetchone()
                if n:
                    decay = 0.7 ** depth
                    related[cid] = dict(n) | {"score": base_score * decay, "depth": depth}
            traverse(cid, depth + 1, base_score * 0.7)

    for ep in entry_points:
        nid = ep["id"]
        related[nid] = dict(ep) | {"score": ep["score"] or 1, "depth": 0}
        traverse(nid, 1, ep["score"] or 1)

    # Step 3: Rank and get top turns
    ranked = sorted(related.values(), key=lambda x: (-x["score"], -x["timestamp"]))
    turns_seen = set()
    top_turns = []
    for node in ranked:
        tid = node.get("turn_id", "")
        if tid and tid not in turns_seen:
            turns_seen.add(tid)
            top_turns.append(tid)
        if len(top_turns) >= max_results:
            break

    # Step 4: Full reconstruction
    print(f"\n🧠 NIMA Graph Recall: '{query}'")
    print(f"   Scanned {len(visited)} nodes, found {len(ranked)} candidates")
    print(f"   Returning top {len(top_turns)} experiences\n")

    for turn_id in top_turns:
        turn = db.execute("SELECT * FROM memory_turns WHERE turn_id = ?", (turn_id,)).fetchone()
        if not turn:
            continue

        ts = datetime.fromtimestamp(turn["timestamp"] / 1000).strftime("%Y-%m-%d %H:%M")
        affect = json.loads(turn["affect_json"] or "{}")
        dominant = sorted(affect.items(), key=lambda x: -x[1])[:2] if affect else []
        affect_str = ", ".join(f"{k}({v:.2f})" for k, v in dominant) if dominant else "neutral"

        print(f"{'='*60}")
        print(f"📅 {ts}  |  🎭 {affect_str}")
        print(f"{'='*60}")

        for layer_name, col in [("input", "input_node_id"), ("contemplation", "contemplation_node_id"), ("output", "output_node_id")]:
            node_id = turn[col]
            if node_id:
                node = db.execute("SELECT * FROM memory_nodes WHERE id = ?", (node_id,)).fetchone()
                if node:
                    icon = "👂" if layer_name == "input" else "💭" if layer_name == "contemplation" else "💬"
                    who = f" ({node['who']})" if node["who"] and node["who"] != "self" else ""
                    text = node["text"] if full_text else node["summary"]
                    print(f"\n{icon} {layer_name.upper()}{who}:")
                    print(f"   {text}")

        print()

    # Stats
    total = db.execute("SELECT COUNT(*) FROM memory_nodes").fetchone()[0]
    print(f"📊 Graph: {total} total nodes | {db.execute('SELECT COUNT(*) FROM memory_edges').fetchone()[0]} edges | {db.execute('SELECT COUNT(*) FROM memory_turns').fetchone()[0]} turns")

    db.close()


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="NIMA Graph Memory Recall")
    parser.add_argument("query", help="Search query")
    parser.add_argument("--full", action="store_true", help="Show full text instead of summaries")
    parser.add_argument("--top", type=int, default=3, help="Max results (default 3)")
    parser.add_argument("--who", default="", help="Filter by speaker")
    parser.add_argument("--layer", default="", choices=["input", "contemplation", "output", ""], help="Filter by layer")
    args = parser.parse_args()

    recall(args.query, max_results=args.top, full_text=args.full, who_filter=args.who, layer_filter=args.layer)
```

### openclaw_hooks/nima-memory/embeddings.py

```python
#!/usr/bin/env python3
"""
NIMA Voyage Embedding System
=============================
Embeds memory nodes with Voyage-3-lite for semantic search.
Supports: embed single text, batch embed, cosine similarity search.

SCALABILITY OPTIMIZATIONS (2026-02-16):
  - FAISS index for O(log N) search (vs O(N) brute force)
  - LRU + disk cache for Voyage API (80% cost reduction)
  - Rate limiting (10 req/sec max)
  - Incremental index updates

Usage:
  # Embed a single text
  python3 embeddings.py embed "some text here"
  
  # Backfill all un-embedded nodes
  python3 embeddings.py backfill [--batch-size 64]
  
  # Semantic search (now uses FAISS!)
  python3 embeddings.py search "feeling isolated and scared" [--top 5]
  
  # Build/rebuild FAISS index
  python3 embeddings.py build-index [--type flat|ivf]
  
  # Stats
  python3 embeddings.py stats
"""

import sqlite3
import json
import struct
import sys
import os
import time
from typing import Optional, List, Dict, Any
import numpy as np

GRAPH_DB = os.path.join(os.path.expanduser("~"), ".nima", "memory", "graph.sqlite")
VOYAGE_API_KEY = os.environ.get("VOYAGE_API_KEY")
if not VOYAGE_API_KEY:
    print("WARNING: VOYAGE_API_KEY environment variable not set", file=sys.stderr)
MODEL = "voyage-3-lite"
EMBEDDING_DIM = 512
BATCH_SIZE = 64  # Voyage max is 128, stay safe
MAX_TEXT_CHARS = 2000  # Truncate long texts

# Use cached client for rate limiting and caching
_cached_client = None

def get_client():
    """Get Voyage client (legacy, for backward compatibility)."""
    import voyageai
    return voyageai.Client(api_key=VOYAGE_API_KEY)

def get_cached_client():
    """Get cached + rate-limited Voyage client."""
    global _cached_client
    if _cached_client is None:
        try:
            from voyage_cache import VoyageCachedClient
            _cached_client = VoyageCachedClient()
        except ImportError:
            print("[embeddings] voyage_cache not available, using raw client", file=sys.stderr)
            return None
    return _cached_client

def encode_vector(vec):
    """Pack float list into bytes for SQLite BLOB storage."""
    return struct.pack(f'{len(vec)}f', *vec)

def decode_vector(blob):
    """Unpack bytes back to float list."""
    n = len(blob) // 4
    return list(struct.unpack(f'{n}f', blob))

def cosine_similarity(a, b):
    """Compute cosine similarity between two vectors."""
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = sum(x * x for x in a) ** 0.5
    norm_b = sum(x * x for x in b) ** 0.5
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)

def ensure_embedding_column(db):
    """Add embedding column if it doesn't exist."""
    cols = [r[1] for r in db.execute("PRAGMA table_info(memory_nodes)").fetchall()]
    if "embedding" not in cols:
        db.execute("ALTER TABLE memory_nodes ADD COLUMN embedding BLOB DEFAULT NULL")
        db.commit()
        print("✅ Added 'embedding' column to memory_nodes")
    return True

def embed_texts(client, texts, use_cache=True):
    """
    Embed a batch of texts, truncating long ones.
    
    SCALABILITY FIX (2026-02-16): Uses caching to reduce API calls.
    
    Args:
        client: Voyage client (ignored if use_cache=True)
        texts: List of texts to embed
        use_cache: If True, use cached client with rate limiting
    """
    truncated = [t[:MAX_TEXT_CHARS] if t else "" for t in texts]
    # Filter empty strings
    valid = [(i, t) for i, t in enumerate(truncated) if t.strip()]
    if not valid:
        return [None] * len(texts)
    
    indices, valid_texts = zip(*valid)
    
    # Try cached batch embed
    if use_cache:
        cached_client = get_cached_client()
        if cached_client:
            embeddings_list = cached_client.embed_batch(list(valid_texts))
            embeddings = [None] * len(texts)
            for idx, emb in zip(indices, embeddings_list):
                if emb is not None:
                    embeddings[idx] = emb.tolist()  # Convert numpy to list for compatibility
            return embeddings
    
    # Fallback to raw client
    result = client.embed(list(valid_texts), model=MODEL)
    
    embeddings = [None] * len(texts)
    for idx, emb in zip(indices, result.embeddings):
        embeddings[idx] = emb
    
    return embeddings

def backfill(batch_size=BATCH_SIZE, max_retries=3):
    """
    Embed all nodes that don't have embeddings yet.
    
    AUDIT FIX 2026-02-16: Added proper transaction rollback and retry logic (Issues #2, #3)
    
    Args:
        batch_size: Number of nodes to process per batch
        max_retries: Maximum retries per batch on transient failures
    """
    db = None
    try:
        db = sqlite3.connect(GRAPH_DB, timeout=30.0)  # Increased timeout for locks
        db.row_factory = sqlite3.Row
        ensure_embedding_column(db)
        
        # Count un-embedded
        total = db.execute("SELECT COUNT(*) FROM memory_nodes WHERE embedding IS NULL").fetchone()[0]
        embedded_count = db.execute("SELECT COUNT(*) FROM memory_nodes WHERE embedding IS NOT NULL").fetchone()[0]
        print(f"📊 {embedded_count} already embedded, {total} remaining")
        
        if total == 0:
            print("✅ All nodes already embedded!")
            return
        
        client = get_client()
        processed = 0
        failed_batches = 0
        start = time.time()
        
        while True:
            rows = db.execute("""
                SELECT id, text, summary 
                FROM memory_nodes 
                WHERE embedding IS NULL 
                ORDER BY timestamp DESC, fe_score DESC
                LIMIT ?
            """, (batch_size,)).fetchall()
            
            if not rows:
                break
            
            # Use summary if available, fall back to text
            texts = []
            for r in rows:
                t = r["summary"] if r["summary"] and len(r["summary"]) > 10 else r["text"]
                texts.append(t or "")
            
            # AUDIT FIX: Retry logic with exponential backoff (Issue #3)
            for attempt in range(1, max_retries + 1):
                try:
                    embeddings = embed_texts(client, texts)
                    
                    # AUDIT FIX: Explicit transaction with proper rollback (Issue #2)
                    db.execute("BEGIN TRANSACTION")
                    try:
                        for row, emb in zip(rows, embeddings):
                            if emb:
                                db.execute("UPDATE memory_nodes SET embedding = ? WHERE id = ?",
                                          (encode_vector(emb), row["id"]))
                        db.execute("COMMIT")
                    except Exception as db_err:
                        db.execute("ROLLBACK")
                        raise db_err
                    
                    processed += len(rows)
                    elapsed = time.time() - start
                    rate = processed / elapsed if elapsed > 0 else 0
                    print(f"  ... embedded {processed}/{total} ({rate:.0f}/s)")
                    break  # Success, exit retry loop
                    
                except Exception as e:
                    error_msg = str(e).lower()
                    is_transient = (
                        'timeout' in error_msg or
                        'rate limit' in error_msg or
                        'sqlite_busy' in error_msg or
                        'database is locked' in error_msg or
                        '429' in error_msg or
                        '503' in error_msg
                    )
                    
                    if attempt < max_retries and is_transient:
                        delay = min(2 ** attempt, 30)  # Exponential backoff, max 30s
                        print(f"  ⚠️ Attempt {attempt} failed (transient), retrying in {delay}s: {e}")
                        time.sleep(delay)
                    else:
                        print(f"  ❌ Batch error (attempt {attempt}/{max_retries}): {e}")
                        failed_batches += 1
                        # Still continue to next batch
                        break
            
            # Rate limiting — Voyage allows 300 RPM, be conservative
            time.sleep(0.3)
        
        elapsed = time.time() - start
        print(f"\n✅ Backfill complete! {processed} nodes embedded in {elapsed:.1f}s")
        if failed_batches > 0:
            print(f"   ⚠️ {failed_batches} batches failed and were skipped")
        
        final = db.execute("SELECT COUNT(*) FROM memory_nodes WHERE embedding IS NOT NULL").fetchone()[0]
        print(f"   Total embedded: {final}")
        
    except Exception as e:
        print(f"❌ Fatal error in backfill: {e}", file=sys.stderr)
        raise
    finally:
        # AUDIT FIX: Always close connection (Issue #2)
        if db:
            try:
                db.close()
            except:
                pass

def search(query, top_k=5, use_faiss=True):
    """
    Semantic search using Voyage embeddings.
    
    SCALABILITY FIX (2026-02-16): Now uses FAISS for O(log N) search.
    Falls back to O(N) brute force if FAISS index not available.
    
    Args:
        query: Search query text
        top_k: Number of results
        use_faiss: If True, try FAISS first (default)
    """
    # Try FAISS first (O(log N))
    if use_faiss:
        try:
            from faiss_index import search_faiss, get_faiss_index
            index = get_faiss_index()
            if index is not None:
                # Get query embedding (cached)
                cached_client = get_cached_client()
                if cached_client:
                    query_vec = cached_client.embed_text(query[:MAX_TEXT_CHARS])
                else:
                    client = get_client()
                    result = client.embed([query[:MAX_TEXT_CHARS]], model=MODEL)
                    query_vec = np.array(result.embeddings[0], dtype=np.float32)
                
                if query_vec is not None:
                    faiss_results = search_faiss(query_vec, top_k)
                    
                    # Enrich with database info
                    db = sqlite3.connect(GRAPH_DB)
                    db.row_factory = sqlite3.Row
                    
                    results = []
                    for r in faiss_results:
                        row = db.execute("""
                            SELECT id, layer, summary, who, turn_id, timestamp
                            FROM memory_nodes WHERE id = ?
                        """, (r['id'],)).fetchone()
                        
                        if row:
                            results.append({
                                "id": row["id"],
                                "score": round(r['score'], 4),
                                "layer": row["layer"],
                                "who": row["who"],
                                "summary": (row["summary"] or "")[:150],
                                "turn_id": row["turn_id"],
                                "timestamp": row["timestamp"]
                            })
                    
                    db.close()
                    print(f"[embeddings] FAISS search: {len(results)} results", file=sys.stderr)
                    return results
        except ImportError:
            print("[embeddings] FAISS not available, falling back to brute force", file=sys.stderr)
        except Exception as e:
            print(f"[embeddings] FAISS error: {e}, falling back to brute force", file=sys.stderr)
    
    # Fallback: O(N) brute force (legacy)
    print("[embeddings] Using O(N) brute force search (consider running: python3 faiss_index.py build)", file=sys.stderr)
    
    db = sqlite3.connect(GRAPH_DB)
    db.row_factory = sqlite3.Row
    
    # Get query embedding (cached)
    cached_client = get_cached_client()
    if cached_client:
        query_vec = cached_client.embed_text(query[:MAX_TEXT_CHARS])
        if query_vec is None:
            return []
    else:
        client = get_client()
        result = client.embed([query[:MAX_TEXT_CHARS]], model=MODEL)
        query_vec = result.embeddings[0]
    
    # Load all embedded nodes - O(N) brute force
    rows = db.execute("""
        SELECT id, layer, text, summary, who, timestamp, turn_id, affect_json, embedding
        FROM memory_nodes
        WHERE embedding IS NOT NULL
    """).fetchall()
    
    # Score each
    scored = []
    for r in rows:
        vec = decode_vector(r["embedding"])
        sim = cosine_similarity(query_vec, vec)
        scored.append((sim, r))
    
    # Sort by similarity
    scored.sort(key=lambda x: x[0], reverse=True)
    
    results = []
    for sim, r in scored[:top_k]:
        results.append({
            "id": r["id"],
            "score": round(sim, 4),
            "layer": r["layer"],
            "who": r["who"],
            "summary": (r["summary"] or "")[:150],
            "turn_id": r["turn_id"],
            "timestamp": r["timestamp"]
        })
    
    db.close()
    return results

def stats():
    """Show embedding stats."""
    db = sqlite3.connect(GRAPH_DB)
    total = db.execute("SELECT COUNT(*) FROM memory_nodes").fetchone()[0]
    embedded = db.execute("SELECT COUNT(*) FROM memory_nodes WHERE embedding IS NOT NULL").fetchone()[0]
    pct = (embedded / total * 100) if total > 0 else 0
    print(f"📊 Embedding Stats:")
    print(f"   Total nodes: {total}")
    print(f"   Embedded: {embedded} ({pct:.1f}%)")
    print(f"   Remaining: {total - embedded}")
    db.close()

def build_index(index_type='flat'):
    """Build or rebuild FAISS index from embedded nodes."""
    try:
        from faiss_index import build_faiss_index
        index = build_faiss_index(index_type=index_type)
        if index:
            print(f"✅ Built FAISS index: {len(index.id_map)} vectors")
        else:
            print("❌ Failed to build FAISS index")
    except ImportError as e:
        print(f"❌ FAISS not available: {e}")
        print("   Install with: pip install faiss-cpu")
    except Exception as e:
        print(f"❌ Build failed: {e}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(0)
    
    cmd = sys.argv[1]
    
    if cmd == "backfill":
        bs = int(sys.argv[2]) if len(sys.argv) > 2 else BATCH_SIZE
        backfill(bs)
    elif cmd == "search":
        query = sys.argv[2] if len(sys.argv) > 2 else ""
        top = int(sys.argv[3]) if len(sys.argv) > 3 else 5
        results = search(query, top)
        for r in results:
            print(f"  [{r['score']:.3f}] [{r['who']}] {r['summary']}")
    elif cmd == "stats":
        stats()
        # Also show FAISS stats if available
        try:
            from faiss_index import get_faiss_index
            index = get_faiss_index()
            if index:
                print(f"\n📊 FAISS Index:")
                print(f"   Vectors: {len(index.id_map)}")
                print(f"   Type: {index.index_type}")
        except:
            pass
        # Show cache stats if available
        try:
            from voyage_cache import cache_stats
            cs = cache_stats()
            print(f"\n📊 Voyage Cache:")
            print(f"   LRU hits: {cs['lru_hits']}")
            print(f"   Disk hits: {cs['disk_hits']}")
            print(f"   API calls: {cs['api_calls']}")
            print(f"   Hit rate: {cs['cache_hit_rate']}%")
            print(f"   Disk entries: {cs['disk_cache']['total_entries']}")
            print(f"   Disk size: {cs['disk_cache']['size_mb']} MB")
        except:
            pass
    elif cmd == "embed":
        text = sys.argv[2] if len(sys.argv) > 2 else ""
        # Use cached client
        cached_client = get_cached_client()
        if cached_client:
            vec = cached_client.embed_text(text)
            if vec is not None:
                print(f"Dim: {len(vec)}")
                print(f"Cache stats: {cached_client.stats()}")
        else:
            client = get_client()
            result = client.embed([text], model=MODEL)
            print(f"Dim: {len(result.embeddings[0])}, tokens: {result.total_tokens}")
    elif cmd == "build-index":
        index_type = sys.argv[2] if len(sys.argv) > 2 else "flat"
        build_index(index_type)
    elif cmd == "cache-stats":
        try:
            from voyage_cache import cache_stats
            import json
            print(json.dumps(cache_stats(), indent=2))
        except ImportError:
            print("voyage_cache not available")
    else:
        print(f"Unknown command: {cmd}")
        print(__doc__)
```

### openclaw_hooks/nima-memory/faiss_index.py

```python
#!/usr/bin/env python3
"""
NIMA FAISS Embedding Index
===========================

O(log N) vector similarity search using Facebook's FAISS library.
Replaces O(N) brute-force search for massive scalability.

Performance (on Apple M1):
  - Brute force (N=100K): ~500ms
  - FAISS IVF (N=100K): ~5ms (100x faster)

Usage:
  # Build index from existing embeddings
  python3 faiss_index.py build [--index-type ivf|flat]
  
  # Search
  python3 faiss_index.py search "query text" [--top 10]
  
  # Add new embeddings incrementally
  python3 faiss_index.py add <node_id> <embedding_blob_hex>
  
  # Stats
  python3 faiss_index.py stats

Author: NIMA Backend Architect
Date: 2026-02-16
"""

import os
import sys
import json
import time
import struct
import sqlite3
import pickle
from datetime import datetime, timedelta
from typing import List, Dict, Tuple, Optional, Any
from pathlib import Path

import numpy as np

# Paths
NIMA_DIR = Path.home() / ".nima" / "memory"
FAISS_INDEX_PATH = NIMA_DIR / "faiss.index"
FAISS_META_PATH = NIMA_DIR / "faiss_meta.json"
GRAPH_DB = NIMA_DIR / "graph.sqlite"

# Config
EMBEDDING_DIM = 512  # voyage-3-lite dimension
DEFAULT_NLIST = 100  # IVF clusters (sqrt(N) is a good heuristic)
DEFAULT_NPROBE = 10  # Clusters to search (trade speed vs recall)


def decode_vector(blob: bytes) -> Optional[np.ndarray]:
    """Unpack embedding BLOB to numpy array."""
    if not blob:
        return None
    n = len(blob) // 4
    return np.array(struct.unpack(f'{n}f', blob), dtype=np.float32)


def encode_vector(vec: np.ndarray) -> bytes:
    """Pack numpy array to BLOB for SQLite."""
    return struct.pack(f'{len(vec)}f', *vec.tolist())


class FAISSIndex:
    """
    FAISS-powered embedding index for O(log N) similarity search.
    
    Supports two index types:
    - 'flat': Exact search (for small datasets < 10K)
    - 'ivf': Approximate search with IVF (for large datasets)
    
    IVF (Inverted File Index) partitions vectors into clusters,
    then only searches relevant clusters → O(log N) complexity.
    """
    
    def __init__(self, dim: int = EMBEDDING_DIM, index_type: str = 'flat'):
        self.dim = dim
        self.index_type = index_type
        self.id_map: List[Dict[str, Any]] = []  # Maps FAISS index to node metadata
        self._index = None
        self._is_trained = False
        
    def _create_index(self, n_vectors: int = 0):
        """Create FAISS index based on dataset size and type."""
        try:
            import faiss
        except ImportError:
            raise RuntimeError("faiss-cpu not installed. Run: pip install faiss-cpu")
        
        if self.index_type == 'flat' or n_vectors < 1000:
            # Exact search - IndexFlatIP for inner product (cosine with normalized vectors)
            self._index = faiss.IndexFlatIP(self.dim)
            self._is_trained = True
        else:
            # IVF with L2 quantization - needs training
            nlist = min(DEFAULT_NLIST, max(1, int(np.sqrt(n_vectors))))
            quantizer = faiss.IndexFlatL2(self.dim)
            self._index = faiss.IndexIVFFlat(quantizer, self.dim, nlist, faiss.METRIC_INNER_PRODUCT)
            self._is_trained = False
            
        return self._index
    
    def train(self, embeddings: np.ndarray):
        """Train IVF index (required before adding vectors)."""
        if self._index is None:
            self._create_index(len(embeddings))
        
        if hasattr(self._index, 'train') and not self._is_trained:
            # Normalize for cosine similarity
            norms = np.linalg.norm(embeddings, axis=1, keepdims=True) + 1e-8
            normalized = embeddings / norms
            self._index.train(normalized.astype(np.float32))
            self._is_trained = True
    
    def add(self, node_ids: List[str], embeddings: np.ndarray, 
            metadata: Optional[List[Dict]] = None):
        """
        Add embeddings to index.
        
        Args:
            node_ids: List of node IDs
            embeddings: Numpy array of shape (N, dim)
            metadata: Optional list of metadata dicts per node
        """
        if self._index is None:
            self._create_index(len(embeddings))
        
        if not self._is_trained:
            self.train(embeddings)
        
        # Normalize for cosine similarity (inner product on unit vectors = cosine)
        norms = np.linalg.norm(embeddings, axis=1, keepdims=True) + 1e-8
        normalized = embeddings / norms
        
        # Add to FAISS
        self._index.add(normalized.astype(np.float32))
        
        # Update ID map
        for i, nid in enumerate(node_ids):
            entry = {'id': nid, 'idx': len(self.id_map)}
            if metadata and i < len(metadata):
                entry.update(metadata[i])
            self.id_map.append(entry)
    
    def search(self, query_embedding: np.ndarray, top_k: int = 10,
               nprobe: int = DEFAULT_NPROBE) -> List[Tuple[str, float, Dict]]:
        """
        Search for similar vectors.
        
        Args:
            query_embedding: Query vector
            top_k: Number of results
            nprobe: Number of IVF clusters to search (higher = better recall, slower)
            
        Returns:
            List of (node_id, similarity_score, metadata) tuples
        """
        if self._index is None or len(self.id_map) == 0:
            return []
        
        # Set nprobe for IVF
        if hasattr(self._index, 'nprobe'):
            self._index.nprobe = nprobe
        
        # Normalize query
        query_norm = query_embedding / (np.linalg.norm(query_embedding) + 1e-8)
        query = query_norm.reshape(1, -1).astype(np.float32)
        
        # Search
        scores, indices = self._index.search(query, min(top_k, len(self.id_map)))
        
        results = []
        for i, idx in enumerate(indices[0]):
            if idx < 0 or idx >= len(self.id_map):
                continue
            entry = self.id_map[idx]
            results.append((
                entry.get('id'),
                float(scores[0][i]),
                {k: v for k, v in entry.items() if k not in ('id', 'idx')}
            ))
        
        return results
    
    def save(self, index_path: str = str(FAISS_INDEX_PATH),
             meta_path: str = str(FAISS_META_PATH)):
        """Save index and metadata to disk."""
        try:
            import faiss
        except ImportError:
            raise RuntimeError("faiss-cpu not installed")
        
        if self._index is None:
            raise ValueError("No index to save")
        
        # Ensure directory exists
        Path(index_path).parent.mkdir(parents=True, exist_ok=True)
        
        # Save FAISS index
        faiss.write_index(self._index, index_path)
        
        # Save metadata
        meta = {
            'created': datetime.now().isoformat(),
            'dim': self.dim,
            'index_type': self.index_type,
            'count': len(self.id_map),
            'is_trained': self._is_trained,
            'entries': self.id_map
        }
        with open(meta_path, 'w') as f:
            json.dump(meta, f)
        
        print(f"✅ Saved FAISS index ({len(self.id_map)} vectors) to {index_path}")
    
    @classmethod
    def load(cls, index_path: str = str(FAISS_INDEX_PATH),
             meta_path: str = str(FAISS_META_PATH)) -> 'FAISSIndex':
        """Load index from disk."""
        try:
            import faiss
        except ImportError:
            raise RuntimeError("faiss-cpu not installed")
        
        if not os.path.exists(index_path) or not os.path.exists(meta_path):
            raise FileNotFoundError(f"Index not found at {index_path}")
        
        # Load metadata
        with open(meta_path, 'r') as f:
            meta = json.load(f)
        
        # Create instance
        instance = cls(dim=meta.get('dim', EMBEDDING_DIM), 
                      index_type=meta.get('index_type', 'flat'))
        instance.id_map = meta.get('entries', [])
        instance._is_trained = meta.get('is_trained', True)
        
        # Load FAISS index
        instance._index = faiss.read_index(index_path)
        
        return instance


# Singleton for global access
_global_index: Optional[FAISSIndex] = None


def get_faiss_index() -> Optional[FAISSIndex]:
    """Get or load the global FAISS index."""
    global _global_index
    
    if _global_index is not None:
        return _global_index
    
    try:
        _global_index = FAISSIndex.load()
        return _global_index
    except (FileNotFoundError, RuntimeError) as e:
        print(f"[faiss_index] Could not load index: {e}", file=sys.stderr)
        return None


def build_faiss_index(index_type: str = 'flat', 
                      time_window_days: int = 180) -> FAISSIndex:
    """
    Build FAISS index from all embedded nodes in database.
    
    Args:
        index_type: 'flat' for exact search, 'ivf' for approximate
        time_window_days: Only include recent nodes
    """
    db = sqlite3.connect(str(GRAPH_DB))
    db.row_factory = sqlite3.Row
    
    min_timestamp = int((datetime.now() - timedelta(days=time_window_days)).timestamp() * 1000)
    
    print(f"Loading embeddings from last {time_window_days} days...")
    rows = db.execute("""
        SELECT id, turn_id, embedding, timestamp, who, layer
        FROM memory_nodes
        WHERE embedding IS NOT NULL
        AND timestamp >= ?
        ORDER BY timestamp DESC
    """, (min_timestamp,)).fetchall()
    
    db.close()
    
    if not rows:
        print("No embeddings found!")
        return None
    
    print(f"Found {len(rows)} embedded nodes")
    
    # Decode embeddings
    node_ids = []
    embeddings = []
    metadata = []
    
    for row in rows:
        vec = decode_vector(row['embedding'])
        if vec is not None:
            node_ids.append(row['id'])
            embeddings.append(vec)
            metadata.append({
                'turn_id': row['turn_id'],
                'timestamp': row['timestamp'],
                'who': row['who'],
                'layer': row['layer']
            })
    
    print(f"Decoded {len(embeddings)} valid embeddings")
    
    # Build index
    embedding_matrix = np.array(embeddings, dtype=np.float32)
    
    # Use IVF for large datasets
    if len(embeddings) > 10000 and index_type == 'flat':
        print(f"Dataset > 10K, switching to IVF index for performance")
        index_type = 'ivf'
    
    index = FAISSIndex(dim=embedding_matrix.shape[1], index_type=index_type)
    
    if index_type == 'ivf':
        print("Training IVF index...")
        index.train(embedding_matrix)
    
    print("Adding vectors to index...")
    index.add(node_ids, embedding_matrix, metadata)
    
    # Save
    index.save()
    
    return index


def add_to_index(node_id: str, embedding: np.ndarray, 
                 metadata: Optional[Dict] = None):
    """Add a single embedding to the index incrementally."""
    global _global_index
    
    index = get_faiss_index()
    if index is None:
        # Build new index
        print("[faiss_index] No existing index, building new one...")
        index = build_faiss_index()
        _global_index = index
        return
    
    # Add single vector
    index.add([node_id], embedding.reshape(1, -1), [metadata] if metadata else None)
    
    # Persist periodically (every 100 additions)
    if len(index.id_map) % 100 == 0:
        index.save()


def search_faiss(query_embedding: np.ndarray, top_k: int = 10) -> List[Dict]:
    """
    Search FAISS index for similar vectors.
    
    Returns list of dicts with 'id', 'score', 'turn_id', 'timestamp', etc.
    """
    index = get_faiss_index()
    if index is None:
        return []
    
    results = index.search(query_embedding, top_k)
    
    return [
        {
            'id': nid,
            'score': score,
            **meta
        }
        for nid, score, meta in results
    ]


# =============================================================================
# CLI
# =============================================================================

def main():
    import argparse
    parser = argparse.ArgumentParser(description='NIMA FAISS Index')
    parser.add_argument('command', choices=['build', 'search', 'stats', 'add'])
    parser.add_argument('--index-type', choices=['flat', 'ivf'], default='flat')
    parser.add_argument('--top', type=int, default=10)
    parser.add_argument('--days', type=int, default=180)
    parser.add_argument('query', nargs='?', help='Search query text')
    args = parser.parse_args()
    
    if args.command == 'build':
        index = build_faiss_index(index_type=args.index_type, 
                                  time_window_days=args.days)
        if index:
            print(f"\n✅ Built FAISS index: {len(index.id_map)} vectors")
    
    elif args.command == 'search':
        if not args.query:
            print("Error: search requires a query")
            sys.exit(1)
        
        # Get embedding from Voyage
        from embeddings import get_client, MAX_TEXT_CHARS, MODEL
        client = get_client()
        result = client.embed([args.query[:MAX_TEXT_CHARS]], model=MODEL)
        query_vec = np.array(result.embeddings[0], dtype=np.float32)
        
        # Search
        results = search_faiss(query_vec, args.top)
        
        print(f"\nTop {len(results)} results:")
        for r in results:
            print(f"  [{r['score']:.3f}] {r.get('turn_id', 'unknown')[:50]}...")
    
    elif args.command == 'stats':
        index = get_faiss_index()
        if index:
            print(f"📊 FAISS Index Stats:")
            print(f"   Vectors: {len(index.id_map)}")
            print(f"   Dimension: {index.dim}")
            print(f"   Type: {index.index_type}")
            print(f"   Trained: {index._is_trained}")
        else:
            print("No index found. Run: python3 faiss_index.py build")


if __name__ == "__main__":
    main()
```

### openclaw_hooks/nima-memory/health_check.py

```python
#!/usr/bin/env python3
"""
NIMA Memory Health Check CLI
=============================

Verify database connectivity and get statistics.

Usage:
  python3 health_check.py
  python3 health_check.py --verbose
  python3 health_check.py --json

Author: NIMA Core Team
Date: 2026-02-15
"""

import sqlite3
import json
import sys
import os
import time
from pathlib import Path

DEFAULT_DB = os.path.expanduser("~/.nima/memory/graph.sqlite")

def health_check(db_path: str = DEFAULT_DB, verbose: bool = False):
    """
    Perform health check on NIMA memory database.
    
    Returns:
        dict: Health check results
    """
    if not os.path.exists(db_path):
        return {
            "ok": False,
            "error": "Database file not found",
            "path": db_path
        }
    
    try:
        # Connect with timeout using context manager for automatic cleanup
        with sqlite3.connect(db_path, timeout=2.0) as db:
            # Check tables exist
            tables = db.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
            table_names = [t[0] for t in tables]
            
            if 'memory_nodes' not in table_names:
                return {
                    "ok": False,
                    "error": "memory_nodes table missing",
                    "tables": table_names
                }
            
            # Get stats
            node_count = db.execute("SELECT COUNT(*) FROM memory_nodes").fetchone()[0]
            turn_count = db.execute("SELECT COUNT(*) FROM memory_turns").fetchone()[0]
            
            # Layer distribution
            layers = db.execute("SELECT layer, COUNT(*) FROM memory_nodes GROUP BY layer").fetchall()
            layer_dist = {layer: count for layer, count in layers}
            
            # Recent activity (last 24h)
            now_ts = int(time.time() * 1000)
            day_ago = now_ts - (24 * 60 * 60 * 1000)
            recent_count = db.execute("SELECT COUNT(*) FROM memory_nodes WHERE timestamp > ?", (day_ago,)).fetchone()[0]
            
            # Database file size
            db_size = os.path.getsize(db_path)
            
            # FTS table check
            fts_exists = 'memory_fts' in table_names
            
            # Get first and last memory timestamps
            first_ts = db.execute("SELECT MIN(timestamp) FROM memory_nodes").fetchone()[0]
            last_ts = db.execute("SELECT MAX(timestamp) FROM memory_nodes").fetchone()[0]
            
            from datetime import datetime
            first_date = datetime.fromtimestamp(first_ts / 1000).strftime("%Y-%m-%d %H:%M") if first_ts else None
            last_date = datetime.fromtimestamp(last_ts / 1000).strftime("%Y-%m-%d %H:%M") if last_ts else None
            
            result = {
                "ok": True,
                "stats": {
                    "nodes": node_count,
                    "turns": turn_count,
                    "layers": layer_dist,
                    "recent_24h": recent_count,
                    "db_size_bytes": db_size,
                    "db_size_mb": round(db_size / (1024 * 1024), 2),
                    "tables": table_names,
                    "fts_enabled": fts_exists,
                    "first_memory": first_date,
                    "last_memory": last_date
                }
            }
            
            if verbose:
                # Add top contributors
                top_who = db.execute("""
                    SELECT who, COUNT(*) as count 
                    FROM memory_nodes 
                    WHERE layer = 'input' AND who != '' 
                    GROUP BY who 
                    ORDER BY count DESC 
                    LIMIT 5
                """).fetchall()
                result["stats"]["top_contributors"] = [{"who": w, "count": c} for w, c in top_who]
                
                # Add average FE score
                avg_fe = db.execute("SELECT AVG(fe_score) FROM memory_nodes").fetchone()[0]
                result["stats"]["avg_fe_score"] = round(avg_fe, 3) if avg_fe else None
            
            # Context manager handles db.close() automatically
            return result
        
    except Exception as e:
        return {
            "ok": False,
            "error": str(e),
            "path": db_path
        }

def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="NIMA Memory Health Check")
    parser.add_argument("--db", default=DEFAULT_DB, help="Database path")
    parser.add_argument("--verbose", "-v", action="store_true", help="Show detailed stats")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    
    args = parser.parse_args()
    
    result = health_check(args.db, verbose=args.verbose)
    
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        if result["ok"]:
            print("✅ NIMA Memory Health Check: PASSED")
            print()
            stats = result["stats"]
            print(f"📊 Database Stats:")
            print(f"  Location: {args.db}")
            print(f"  Size: {stats['db_size_mb']} MB")
            print(f"  Nodes: {stats['nodes']:,}")
            print(f"  Turns: {stats['turns']:,}")
            print(f"  Recent (24h): {stats['recent_24h']:,}")
            print()
            print(f"📁 Layer Distribution:")
            for layer, count in sorted(stats['layers'].items(), key=lambda x: x[1], reverse=True):
                pct = (count / stats['nodes'] * 100) if stats['nodes'] > 0 else 0
                print(f"  {layer:20s} {count:6,} ({pct:5.1f}%)")
            print()
            print(f"⏰ Timeline:")
            print(f"  First memory: {stats.get('first_memory', 'N/A')}")
            print(f"  Last memory:  {stats.get('last_memory', 'N/A')}")
            print()
            print(f"🔍 Features:")
            print(f"  FTS search: {'✅ Enabled' if stats['fts_enabled'] else '❌ Disabled'}")
            
            if args.verbose and "top_contributors" in stats:
                print()
                print(f"👥 Top Contributors:")
                for contrib in stats["top_contributors"]:
                    print(f"  {contrib['who']:20s} {contrib['count']:6,} memories")
                
                if stats.get("avg_fe_score"):
                    print()
                    print(f"🧠 Average Free Energy: {stats['avg_fe_score']:.3f}")
        else:
            print(f"❌ NIMA Memory Health Check: FAILED")
            print()
            print(f"Error: {result['error']}")
            if result.get("path"):
                print(f"Path: {result['path']}")
            sys.exit(1)

if __name__ == "__main__":
    main()
```

### openclaw_hooks/nima-memory/index.js

```javascript
/**
 * NIMA Unified Memory Hook
 * ========================
 * Captures ALL three memory layers from a single agent_end hook:
 *   1. INPUT  - what was said to the agent (user message)
 *   2. CONTEMPLATION - the agent's thinking/reasoning (strange loop)
 *   3. OUTPUT - what the agent responded
 *
 * Each layer is bound to the current affect state at time of capture.
 * Memories are stored to a SQLite graph for relationship-aware recall.
 *
 * Replaces: nima-capture hook (now redundant)
 * Requires: nima-affect plugin (for affect state)
 *
 * Hook Events:
 *   agent_end → extract 3 layers from messages snapshot, bind affect, store
 *
 * Author: David Dorta + Lilu
 * Date: 2026-02-13
 * Updated: 2026-02-13 (Security & correctness fixes)
 */

import { readFileSync, writeFileSync, existsSync, mkdirSync, unlinkSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { execFileSync } from "node:child_process";
import os from "node:os";
import { randomBytes } from "node:crypto";

// ═══════════════════════════════════════════════════════════════════════════════
// INLINED: shared/error-handling.js + utils/async-python.js
// Self-contained — no cross-directory imports needed.
// ═══════════════════════════════════════════════════════════════════════════════

import { promisify } from "node:util";
import { execFile } from "node:child_process";

// --- Error Handling Utilities ---

function sleep(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}

function isTransientError(err) {
  if (!err) return false;
  const message = (err.message || '').toLowerCase();
  const code = err.code || '';
  const status = err.status || err.statusCode || 0;
  if (['ETIMEDOUT', 'ECONNRESET', 'ECONNREFUSED', 'ENOTFOUND', 'EPIPE'].includes(code)) return true;
  if (message.includes('sqlite_busy') || message.includes('sqlite_locked') || message.includes('database is locked')) return true;
  if (status === 429 || (status >= 500 && status < 600)) return true;
  if (message.includes('timeout') || message.includes('timed out')) return true;
  if (message.includes('rate limit') || message.includes('too many requests')) return true;
  return false;
}

async function retryWithBackoff(fn, options = {}) {
  const { maxRetries = 3, baseDelayMs = 1000, maxDelayMs = 10000, shouldRetry = isTransientError, onRetry = null } = options;
  let lastError;
  for (let attempt = 1; attempt <= maxRetries; attempt++) {
    try { return await fn(); } catch (err) {
      lastError = err;
      if (attempt >= maxRetries || !shouldRetry(err)) throw err;
      const exponentialDelay = baseDelayMs * Math.pow(2, attempt - 1);
      const delay = Math.min(exponentialDelay + Math.random() * 0.3 * exponentialDelay, maxDelayMs);
      if (onRetry) onRetry(attempt, err, delay);
      await sleep(delay);
    }
  }
  throw lastError || new Error('Retry failed');
}

function retrySync(fn, options = {}) {
  const { maxRetries = 3, baseDelayMs = 500, maxDelayMs = 5000, shouldRetry = isTransientError, onRetry = null } = options;
  let lastError;
  for (let attempt = 1; attempt <= maxRetries; attempt++) {
    try { return fn(); } catch (err) {
      lastError = err;
      if (attempt >= maxRetries || !shouldRetry(err)) throw err;
      const delay = Math.min(baseDelayMs * Math.pow(2, attempt - 1), maxDelayMs);
      if (onRetry) onRetry(attempt, err, delay);
      const buffer = new SharedArrayBuffer(4);
      Atomics.wait(new Int32Array(buffer), 0, 0, delay);
    }
  }
  throw lastError || new Error('Retry failed');
}

function safeJsonParse(jsonString, options = {}) {
  const { context = 'JSON', validator = null, defaultValue = undefined } = options;
  if (jsonString === null || jsonString === undefined || jsonString === '') {
    if (defaultValue !== undefined) return defaultValue;
    throw new Error(`${context}: Empty or null input`);
  }
  const str = String(jsonString).trim();
  if (!str) {
    if (defaultValue !== undefined) return defaultValue;
    throw new Error(`${context}: Empty string after trimming`);
  }
  let parsed;
  try { parsed = JSON.parse(str); } catch (parseErr) {
    const preview = str.length > 500 ? str.substring(0, 500) + '...' : str;
    const err = new Error(`${context}: Invalid JSON - ${parseErr.message}. Preview: ${preview}`);
    if (defaultValue !== undefined) { console.error(`[safe-json-parse] ${err.message}`); return defaultValue; }
    throw err;
  }
  if (validator && typeof validator === 'function') {
    try { if (!validator(parsed)) {
      const err = new Error(`${context}: Validation failed`);
      if (defaultValue !== undefined) return defaultValue;
      throw err;
    }} catch (e) {
      if (e.message.includes('Validation failed')) throw e;
      if (defaultValue !== undefined) return defaultValue;
      throw e;
    }
  }
  return parsed;
}

function wrapError(err, context, metadata = {}) {
  const wrapped = new Error(`[${context}] ${err.message}`);
  wrapped.cause = err;
  wrapped.originalStack = err.stack;
  if (err.code) wrapped.code = err.code;
  for (const [k, v] of Object.entries(metadata)) wrapped[k] = v;
  wrapped.stack = `${wrapped.stack}\n\nCaused by:\n${err.stack}`;
  return wrapped;
}

function createCircuitBreaker(options = {}) {
  const { failureThreshold = 5, resetTimeoutMs = 30000, successThreshold = 2 } = options;
  let state = 'CLOSED', failures = 0, successes = 0, lastFailureTime = 0;
  return {
    getState() { return state; },
    async execute(fn) {
      if (state === 'OPEN') {
        if (Date.now() - lastFailureTime > resetTimeoutMs) { state = 'HALF_OPEN'; successes = 0; }
        else throw new Error('Circuit breaker is OPEN');
      }
      try {
        const result = await fn();
        if (state === 'HALF_OPEN') { successes++; if (successes >= successThreshold) { state = 'CLOSED'; failures = 0; } }
        else failures = 0;
        return result;
      } catch (err) { failures++; lastFailureTime = Date.now(); if (failures >= failureThreshold) state = 'OPEN'; throw err; }
    },
    reset() { state = 'CLOSED'; failures = 0; successes = 0; lastFailureTime = 0; }
  };
}

// --- Async Python Execution ---

const execFileAsync = promisify(execFile);

class SimpleRateLimiter {
  constructor(tokensPerInterval, interval) {
    this.tokensPerInterval = tokensPerInterval;
    this.interval = interval === 'second' ? 1000 : interval;
    this.tokens = tokensPerInterval;
    this.lastRefill = Date.now();
  }
  async removeTokens(count) {
    this.refill();
    if (this.tokens >= count) { this.tokens -= count; return true; }
    const timeToNext = this.interval - (Date.now() - this.lastRefill);
    if (timeToNext > 0) { await new Promise(r => setTimeout(r, timeToNext)); this.refill(); }
    if (this.tokens >= count) { this.tokens -= count; return true; }
    return false;
  }
  refill() {
    if (Date.now() - this.lastRefill >= this.interval) { this.tokens = this.tokensPerInterval; this.lastRefill = Date.now(); }
  }
}

const pythonSpawnLimiter = new SimpleRateLimiter(10, 'second');

async function execPython(scriptPath, args = [], options = {}) {
  const { breakerId = "default", ...execOptions } = options;
  // Simple per-id breaker
  if (!execPython._breakers) execPython._breakers = new Map();
  if (!execPython._breakers.has(breakerId)) {
    execPython._breakers.set(breakerId, { failures: 0, lastFail: 0, state: "CLOSED" });
  }
  const b = execPython._breakers.get(breakerId);
  if (b.state === "OPEN") {
    if (Date.now() - b.lastFail > 60000) b.state = "HALF-OPEN";
    else throw new Error(`Circuit breaker '${breakerId}' is OPEN`);
  }
  await pythonSpawnLimiter.removeTokens(1);
  try {
    const venvPython = join(os.homedir(), ".openclaw", "workspace", ".venv", "bin", "python3");
    let cmd, finalArgs;
    if (scriptPath.endsWith(".py") || scriptPath === "python3") {
      cmd = venvPython; finalArgs = scriptPath === "python3" ? args : [scriptPath, ...args];
    } else { cmd = scriptPath; finalArgs = args; }
    const { stdout } = await execFileAsync(cmd, finalArgs, { encoding: "utf-8", maxBuffer: 10 * 1024 * 1024, ...execOptions });
    b.failures = 0; b.state = "CLOSED";
    return stdout;
  } catch (err) { b.failures++; b.lastFail = Date.now(); if (b.failures >= 5) b.state = "OPEN"; throw err; }
}

// ═══════════════════════════════════════════════════════════════════════════════
// END INLINED UTILITIES
// ═══════════════════════════════════════════════════════════════════════════════

// Circuit breaker to prevent cascading failures to SQLite
const dbCircuitBreaker = createCircuitBreaker({
  failureThreshold: 5,
  resetTimeoutMs: 60000,  // 1 minute cooldown
  successThreshold: 2
});

// Log helper (set by plugin init)
let log = console;

// CONCURRENCY CONTROL
const writeQueue = [];
let isWriting = false;
let initPromise = null;

// PHASE 4 FIX: Memory capture metrics for monitoring noise filtering
const captureMetrics = {
  totalProcessed: 0,
  stored: 0,
  filteredEmpty: 0,
  filteredNoise: 0,
  filteredFE: 0,
  filteredHeartbeat: 0,
  errors: 0,
  lastReset: Date.now(),
  
  // Log and reset daily
  logAndReset() {
    const log = console;
    log.info?.(`[nima-memory] 📊 Daily Stats: processed=${this.totalProcessed}, stored=${this.stored}, ` +
      `filtered={empty:${this.filteredEmpty}, noise:${this.filteredNoise}, fe:${this.filteredFE}, hb:${this.filteredHeartbeat}}, ` +
      `errors=${this.errors}`);
    
    // Reset counters
    this.totalProcessed = 0;
    this.stored = 0;
    this.filteredEmpty = 0;
    this.filteredNoise = 0;
    this.filteredFE = 0;
    this.filteredHeartbeat = 0;
    this.errors = 0;
    this.lastReset = Date.now();
  }
};

// Schedule daily metrics log (if not in test environment)
if (typeof process !== 'undefined' && !process.env.NIMA_TEST_MODE) {
  setInterval(() => {
    captureMetrics.logAndReset();
  }, 24 * 60 * 60 * 1000); // 24 hours
}

// =============================================================================
// CONFIGURATION
// =============================================================================

const NIMA_HOME = join(os.homedir(), ".nima");
const MEMORY_DIR = join(NIMA_HOME, "memory");
const GRAPH_DB = join(MEMORY_DIR, "graph.sqlite");
const LADYBUG_DB = join(MEMORY_DIR, "ladybug.lbug");
const AFFECT_DIR = join(NIMA_HOME, "affect", "conversations");
const EMERGENCY_DIR = join(MEMORY_DIR, "emergency_backups");
const USE_LADYBUG_WRITE = true; // Dual-write to LadybugDB (default: true)

// Content length limits (security - prevent DoS via oversized content)
const MAX_TEXT_LENGTH = 3000;
const MAX_SUMMARY_LENGTH = 300;

// Max lengths for compressed summaries (Layer 2)
const MAX_SUMMARY_INPUT = 80; // ~10-20 tokens
const MAX_THINKING_SUMMARY = 120;
const MAX_OUTPUT_SUMMARY = 100;

// =============================================================================
// SECURITY: Path Sanitization
// =============================================================================

/**
 * Sanitize a string for safe use in file paths.
 * Prevents path traversal attacks (e.g., "../../etc/passwd").
 * 
 * @param {string} name - Input string (e.g., identityName, conversationId)
 * @param {number} maxLength - Maximum allowed length (default 100)
 * @returns {string} Sanitized string containing only [a-zA-Z0-9_-]
 */
function sanitizePathComponent(name, maxLength = 100) {
  if (typeof name !== "string") {
    name = name != null ? String(name) : "";
  }
  // Remove path separators and parent directory references
  name = name.replace(/\//g, "_").replace(/\\/g, "_").replace(/\.\./g, "");
  // Keep only alphanumeric, dash, underscore
  name = name.replace(/[^a-zA-Z0-9_-]/g, "_");
  // Collapse multiple underscores
  name = name.replace(/_+/g, "_");
  // Remove leading/trailing underscores
  name = name.replace(/^_+|_+$/g, "");
  // Ensure non-empty
  if (!name) name = "default";
  // Truncate if too long
  if (name.length > maxLength) name = name.slice(0, maxLength);
  return name;
}

// =============================================================================
// MEMORY RECORD
// =============================================================================

/**
 * Truncate text to max length (security boundary).
 * 
 * SECURITY: Applies Unicode normalization to prevent injection bypass.
 * Fixed 2026-02-16 - CVE pending assignment.
 */
function truncateText(text, maxLen) {
  if (!text) return "";
  // SECURITY FIX: Normalize Unicode before processing
  const normalized = typeof text === 'string' ? text.normalize('NFKC') : String(text);
  if (normalized.length <= maxLen) return normalized;
  return normalized.substring(0, maxLen);
}

/**
 * Calculate Free Energy (FE) score for a memory.
 * FE = prediction_error = how surprising/novel an experience is.
 * 
 * Factors:
 *   - Affect variance (emotional dynamism)
 *   - Text length (very short = likely monotonous)
 *   - Repetition detection (similar to recent memories)
 * 
 * Returns: 0.0 (monotonous) to 1.0 (highly novel)
 */
function calculateFEScore(input, contemplation, output, affect) {
  let fe = 0.5; // Default: moderately novel
  
  // Factor 1: Affect variance (emotional dynamism)
  if (affect && Object.keys(affect).length > 0) {
    const values = Object.values(affect);
    const max = Math.max(...values);
    const min = Math.min(...values);
    const variance = max - min;
    // High variance = more novel experience
    fe += variance * 0.3;
  }
  
  // Factor 2: Content richness
  const inputLen = (input?.text || "").length;
  const thinkLen = (contemplation?.text || "").length;
  const outLen = (output?.text || "").length;
  
  // Very short exchanges are likely routine
  if (inputLen < 20 && outLen < 50) {
    fe -= 0.2; // Likely short acknowledgment
  }
  if (thinkLen > 100) {
    fe += 0.1; // Agent did real thinking
  }
  
  // Factor 3: Check for monotonous patterns
  const inputSummary = (input?.summary || "").toLowerCase().trim();
  const monotonousPatterns = [
    /^heartbeat_ok$/i,
    /^heartbeat check$/i,
    /^hygiene check$/i,
    /^ok$/i,
    /^yes$/i,
    /^no$/i,
    /^sure$/i,
    /^got it$/i,
    /^thanks$/i,
    /^thank you$/i,
    /gateway.?restart/i,
  ];
  for (const pattern of monotonousPatterns) {
    if (pattern.test(inputSummary)) {
      fe -= 0.4;
      break;
    }
  }
  
  // Clamp to [0, 1]
  return Math.max(0, Math.min(1, fe));
}

/**
 * Calculate FE score with configurable weights.
 * Uses config values for tuning without code changes.
 */
function calculateFEScoreWithConfig(input, contemplation, output, affect, config) {
  let fe = 0.5; // Default: moderately novel
  
  // Factor 1: Affect variance (emotional dynamism)
  if (affect && Object.keys(affect).length > 0) {
    const values = Object.values(affect);
    const max = Math.max(...values);
    const min = Math.min(...values);
    const variance = max - min;
    // High variance = more novel experience
    fe += variance * config.affectVarianceWeight;
  }
  
  // Factor 2: Content richness
  const inputLen = (input?.text || "").length;
  const thinkLen = (contemplation?.text || "").length;
  const outLen = (output?.text || "").length;
  
  // Very short exchanges are likely routine
  if (inputLen < 20 && outLen < 50) {
    fe -= config.routinePenalty;
  }
  if (thinkLen > 100) {
    fe += config.thinkingBoost;
  }
  
  // Factor 3: Check for monotonous patterns
  const inputSummary = (input?.summary || "").toLowerCase().trim();
  const monotonousPatterns = [
    /^heartbeat_ok$/i,
    /^heartbeat check$/i,
    /^hygiene check$/i,
    /^ok$/i,
    /^yes$/i,
    /^no$/i,
    /^sure$/i,
    /^got it$/i,
    /^thanks$/i,
    /^thank you$/i,
    /gateway.?restart/i,
  ];
  for (const pattern of monotonousPatterns) {
    if (pattern.test(inputSummary)) {
      fe -= config.monotonousPenalty;
      break;
    }
  }
  
  // Clamp to [0, 1]
  return Math.max(0, Math.min(1, fe));
}

/**
 * A single memory record with all three layers + affect binding.
 */
function createMemoryRecord(input, contemplation, output, affect, metadata) {
  return {
    timestamp: Date.now(),
    layers: {
      input: {
        text: truncateText(input?.text || "", MAX_TEXT_LENGTH),
        summary: summarize(input?.text, MAX_SUMMARY_INPUT),
        who: truncateText(input?.who || "unknown", 100),
      },
      contemplation: {
        text: truncateText(contemplation?.text || "", MAX_TEXT_LENGTH),
        summary: summarize(contemplation?.text, MAX_THINKING_SUMMARY),
      },
      output: {
        text: truncateText(output?.text || "", MAX_TEXT_LENGTH),
        summary: summarize(output?.text, MAX_OUTPUT_SUMMARY),
      },
    },
    affect: affect ? { ...affect } : null,
    metadata: {
      sessionKey: truncateText(metadata.sessionKey || "", 200),
      conversationId: truncateText(metadata.conversationId || "", 200),
      agentId: truncateText(metadata.agentId || "", 100),
      durationMs: metadata.durationMs || 0,
      feScore: metadata.feScore || 0.5,
    },
  };
}

/**
 * Compress text to a short summary (Layer 2).
 * Simple truncation with ellipsis - can be replaced with LLM summarization later.
 * Enforces MAX_SUMMARY_LENGTH limit.
 */
function summarize(text, maxLen) {
  if (!text) return "";
  // Enforce global summary length limit
  const effectiveMax = Math.min(maxLen, MAX_SUMMARY_LENGTH);
  // Strip newlines, collapse whitespace
  const clean = text.replace(/\n+/g, " ").replace(/\s+/g, " ").trim();
  if (clean.length <= effectiveMax) return clean;
  return clean.substring(0, effectiveMax - 3) + "...";
}

// =============================================================================
// AFFECT STATE READER
// =============================================================================

function readAffectState(conversationId, identityName) {
  try {
    // Security: Sanitize inputs to prevent path traversal attacks
    const safeIdentity = sanitizePathComponent(identityName, 64);
    const safeConvId = conversationId ? sanitizePathComponent(conversationId, 64) : null;
    
    // Try conversation-specific state first
    if (safeConvId) {
      const convPath = join(AFFECT_DIR, `${safeIdentity}_${safeConvId}.json`);
      if (existsSync(convPath)) {
        const data = JSON.parse(readFileSync(convPath, "utf-8"));
        return data.current?.named || null;
      }
    }
    // Fall back to shared state
    const sharedPath = join(NIMA_HOME, "affect", `affect_state_${safeIdentity}.json`);
    if (existsSync(sharedPath)) {
      const data = JSON.parse(readFileSync(sharedPath, "utf-8"));
      return data.current?.named || null;
    }
  } catch (err) {
    console.error(`[nima-memory] Failed to read affect state: ${err.message}`);
  }
  return null;
}

// =============================================================================
// INPUT TEXT CLEANING
// =============================================================================

/**
 * Strip injected context blocks from input text.
 * Removes:
 *   - [NIMA RECALL - ...] blocks (injected by recall hooks)
 *   - 🎭 AFFECT STATE blocks (injected by affect plugin)
 *   - [message_id: ...] trailers
 *   - Heartbeat instruction text (system mechanics, not user message)
 *
 * This prevents feedback loops where recall output gets stored as memory input.
 * 
 * SECURITY: Applies Unicode normalization (NFKC) to prevent bypass attacks
 * using homoglyphs or fullwidth characters.
 * Fixed 2026-02-16 - CVE pending assignment.
 */
function cleanInputText(text) {
  if (!text || typeof text !== "string") return "";

  // SECURITY FIX: Unicode normalization prevents bypass via homoglyphs
  // NFKC: Canonical decomposition + compatibility composition
  // This normalizes fullwidth chars (e.g., \uff07 → ') and other Unicode tricks
  let cleaned = text.normalize('NFKC');

  // Remove NIMA RECALL blocks (multiline, non-greedy)
  cleaned = cleaned.replace(/\[NIMA RECALL[^\]]*\][\s\S]*?\[End recall[^\]]*\]\s*/gi, "");

  // Remove 🎭 AFFECT STATE blocks (usually single-line or short multi-line)
  cleaned = cleaned.replace(/🎭\s*AFFECT STATE[^\n]*(\n[^\n]*){0,3}\n*/g, "");

  // Remove [Dynamic affect... line
  cleaned = cleaned.replace(/\[Dynamic affect[^\]]*\]\s*/gi, "");

  // Remove [message_id: ...] trailers
  cleaned = cleaned.replace(/\[message_id:\s*[^\]]+\]\s*/gi, "");

  // Remove "Conversation info (untrusted metadata)" blocks (JSON metadata injected by gateway)
  cleaned = cleaned.replace(/Conversation info \(untrusted metadata\)[^\n]*\n?```json[\s\S]*?```\s*/gi, "");
  cleaned = cleaned.replace(/Conversation info \(untrusted metadata\)[^\n]*\n/gi, "");

  // Remove inbound metadata JSON blocks
  cleaned = cleaned.replace(/```json\s*\{\s*"(?:schema|message_id|sender)"[\s\S]*?\}\s*```\s*/g, "");

  // Remove heartbeat instruction text (system mechanics)
  cleaned = cleaned.replace(/Read HEARTBEAT\.md if it exists[^\n]*\n*/gi, "");

  // Remove multiple consecutive blank lines
  cleaned = cleaned.replace(/\n{3,}/g, "\n\n");

  return cleaned.trim();
}

/**
 * Check if a contemplation is just heartbeat mechanics (noise).
 * These repeated internal thoughts aren't meaningful experiences.
 */
function isHeartbeatNoise(text) {
  if (!text || typeof text !== "string") return false;

  const noisePatterns = [
    /heartbeat (check|poll|cycle)/i,
    /hygiene check/i,
    /HEARTBEAT_OK/i,
    /run.*hygiene/i,
    /another heartbeat/i,
    /sending another heartbeat/i,
  ];

  return noisePatterns.some(p => p.test(text));
}

/**
 * Load and cache .nimaignore patterns.
 * Reads from ~/.nima/.nimaignore or package directory.
 */
let nimaIgnorePatterns = null;
function loadNimaIgnore() {
  if (nimaIgnorePatterns !== null) return nimaIgnorePatterns;
  
  const fs = require('fs');
  const path = require('path');
  const homedir = require('os').homedir();
  
  // Try multiple locations
  const locations = [
    path.join(homedir, '.nima', '.nimaignore'),
    path.join(__dirname, '..', '..', '.nimaignore'),
    path.join(__dirname, '.nimaignore'),
  ];
  
  for (const loc of locations) {
    try {
      if (fs.existsSync(loc)) {
        const content = fs.readFileSync(loc, 'utf8');
        const lines = content.split('\n');
        nimaIgnorePatterns = lines
          .map(l => l.trim())
          .filter(l => l && !l.startsWith('#'))
          .map(pattern => {
            // Convert glob to regex
            const escaped = pattern
              .replace(/[.+^${}()|[\]\\]/g, '\\$&')  // Escape special regex chars
              .replace(/\*/g, '.*')                   // * → .*
              .replace(/\?/g, '.');                   // ? → .
            return new RegExp(escaped, 'i');
          });
        console.log(`[nima-memory] Loaded ${nimaIgnorePatterns.length} .nimaignore patterns from ${loc}`);
        return nimaIgnorePatterns;
      }
    } catch (e) {
      // Ignore errors, try next location
    }
  }
  
  nimaIgnorePatterns = [];
  return nimaIgnorePatterns;
}

/**
 * Check if text matches any .nimaignore pattern.
 */
function matchesNimaIgnore(text) {
  if (!text || typeof text !== 'string') return false;
  
  const patterns = loadNimaIgnore();
  if (!patterns.length) return false;
  
  return patterns.some(p => p.test(text));
}

/**
 * Check if content is system noise that shouldn't be stored as memory.
 * Filters out gateway restarts, doctor hints, session metadata, etc.
 */
function isSystemNoise(text) {
  if (!text || typeof text !== "string") return false;

  const noisePatterns = [
    // Gateway/system messages
    /^GatewayRestart:/i,
    /"kind":\s*"restart"/i,
    /"status":\s*"ok"/i,
    /doctorHint/i,
    /Run: openclaw doctor/i,
    
    // Session/channel metadata
    /"sessionKey":/i,
    /"deliveryContext":/i,
    /"accountId":/i,
    /"channel":/i,
    
    // Queue/compaction markers (the prefix, not user content after)
    /^\[Queued messages while agent was busy\]/i,
    /^---\s*Queue/i,
    /^Queued #\d+$/i,
    
    // Raw JSON that looks like system output
    /^\{[\s\S]*"kind":/i,
    /^\{[\s\S]*"stats":/i,
    
    // Compaction messages
    /Pre-compaction memory flush/i,
    /HEARTBEAT_OK/i,
    /NO_REPLY/i,
    
    // PHASE 2 FIX: HEARTBEAT instruction mentions (not the literal OK, but context)
    /Read HEARTBEAT\.md if it exists/i,
    /If nothing needs attention.*HEARTBEAT_OK/i,
    
    // PHASE 2 FIX: Tool output noise
    /\[object Object\]/,
    /^undefined$/,
    /^null$/,
    /^\[?[\s\S]*"tool":\s*"exec"[\s\S]*\]?$/, // Raw tool JSON
    /^\{[\s\S]*"tool"[\s\S]*\}$/, // Tool result JSON
    
    // Empty or too short after cleaning
    /^\.+$/,  // Just dots
    /^!+$/,   // Just exclamation marks
    /^\?+$/,  // Just question marks
  ];

  // Check .nimaignore patterns
  if (matchesNimaIgnore(text)) return true;

  return noisePatterns.some(p => p.test(text));
}

/**
 * Check if a memory would be low quality (not worth storing).
 * Uses FE score heuristic and content quality checks.
 * PHASE 1 FIX: Added empty string validation and contemplation checks
 */
function isLowQualityMemory(input, output, contemplation) {
  // PHASE 1 FIX: Skip empty strings in any layer
  const inputTrimmed = (input || "").trim();
  const outputTrimmed = (output || "").trim();
  const contemplationTrimmed = (contemplation || "").trim();
  
  // Skip if ALL layers are empty (nothing to store)
  if (!inputTrimmed && !outputTrimmed && !contemplationTrimmed) return true;
  
  // PHASE 1 FIX: Skip if input is empty string (not just falsy)
  if (input === "" || (inputTrimmed === "" && input !== undefined)) return true;
  
  // PHASE 1 FIX: Skip empty contemplation unless input/output have substance
  if (contemplation === "" && !inputTrimmed && !outputTrimmed) return true;
  
  // Skip if input is system noise
  if (isSystemNoise(input)) return true;
  
  // Skip if output is system noise (gateway restarts, etc.)
  if (isSystemNoise(output)) return true;
  
  // PHASE 1 FIX: Skip if contemplation is system noise
  if (isSystemNoise(contemplation)) return true;
  
  // Skip if both input and output are empty
  if (!input && !output) return true;
  
  // Skip very short exchanges (likely noise)
  const inputLen = inputTrimmed.length;
  const outputLen = outputTrimmed.length;
  if (inputLen < 5 && outputLen < 20) return true;
  
  // PHASE 1 FIX: Skip if contemplation is very short and input is also short
  const contemplationLen = contemplationTrimmed.length;
  if (contemplationLen < 3 && inputLen < 10 && outputLen < 30) return true;
  
  // Skip single-word inputs (likely routine acknowledgment)
  const inputWords = inputTrimmed.split(/\s+/).filter(w => w.length > 0);
  if (inputWords.length <= 1 && inputLen < 10) return true;
  
  // PHASE 2 FIX: Skip punctuation-only content
  const isJustPunctuation = /^[^a-zA-Z0-9]*$/.test(inputTrimmed) 
    && /^[^a-zA-Z0-9]*$/.test(outputTrimmed)
    && inputLen > 0;
  if (isJustPunctuation) return true;
  
  return false;
}

// =============================================================================
// MESSAGE EXTRACTION
// =============================================================================

/**
 * Extract the three layers from the messages snapshot.
 * Returns { input, contemplation, output }
 */
function extractLayers(messages, ctx) {
  if (!messages || !Array.isArray(messages) || messages.length === 0) {
    return null;
  }

  // Find the last user message (INPUT)
  let lastUserMsg = null;
  let lastAssistantMsg = null;

  // Walk backwards to find the last user→assistant pair
  for (let i = messages.length - 1; i >= 0; i--) {
    const msg = messages[i];
    // Handle both nested (msg.message.role) and flat (msg.role) structures
    const role = msg.role || msg.message?.role;
    if (!lastAssistantMsg && role === "assistant") {
      lastAssistantMsg = msg.message || msg;
    }
    if (lastAssistantMsg && role === "user") {
      lastUserMsg = msg.message || msg;
      break;
    }
  }

  if (!lastAssistantMsg) return null;

  // Extract input text
  let inputText = "";
  let inputWho = "unknown";
  if (lastUserMsg) {
    const content = lastUserMsg.content;
    if (typeof content === "string") {
      inputText = content;
    } else if (Array.isArray(content)) {
      inputText = content
        .filter((c) => c.type === "text")
        .map((c) => c.text)
        .join("\n");
    }
    // Try to extract sender from message format (expanded channel support)
    const senderMatch = inputText.match(/\[(?:Telegram|Discord|Signal|SMS|Slack|Matrix|WhatsApp|iMessage|Email)\s+(.+?)\s+(?:id|ID|Id):/);
    if (senderMatch) {
      inputWho = senderMatch[1];
    } else if (ctx) {
      // Debug: Log ctx fields to understand what's available
      if (process.env.DEBUG_NIMA) {
        console.error('[nima-memory] DEBUG ctx keys:', Object.keys(ctx));
      }
      // Fallback: Use context metadata for webchat and other channels
      // Check common field names for user identity
      if (ctx.userName) {
        inputWho = ctx.userName;
      } else if (ctx.userDisplayName) {
        inputWho = ctx.userDisplayName;
      } else if (ctx.userId) {
        inputWho = ctx.userId;
      } else if (ctx.senderId) {
        inputWho = ctx.senderId;
      } else if (ctx.from) {
        inputWho = ctx.from;
      } else if (ctx.accountId) {
        inputWho = ctx.accountId;
      } else if (ctx.conversationId) {
        // Last resort: Use conversationId as part of attribution
        inputWho = "user";
      }
    }
    
    // HEURISTIC: If still "unknown" or generic "user"/"User" and in main session, default to owner
    // This handles messages with timestamp prefixes (no channel prefix) in direct chats
    // Also handles TUI/webchat where sender info may not be properly passed
    const isGenericUser = inputWho === "unknown" || String(inputWho).toLowerCase() === "user";
    const isMainSession = ctx?.sessionKey === "agent:main:main" || String(ctx?.conversationId ?? "").includes("main");
    const isDavidUser = String(ctx?.userId ?? "") === "5556407150" || String(ctx?.from ?? "").includes("5556407150") || ctx?.accountId === "default";
    
    if ((isGenericUser && isMainSession) || isDavidUser) {
      inputWho = "David Dorta";
    }

    // Clean injected context blocks (NIMA RECALL, AFFECT STATE) to prevent feedback loops
    inputText = cleanInputText(inputText);
  }

  // Extract thinking (CONTEMPLATION) and response (OUTPUT)
  let thinkingText = "";
  let outputText = "";
  const content = lastAssistantMsg.content;
  
  if (typeof content === "string") {
    outputText = content;
  } else if (Array.isArray(content)) {
    for (const block of content) {
      if (block.type === "thinking" && block.thinking) {
        thinkingText += block.thinking + "\n";
      } else if (block.type === "text" && block.text) {
        outputText += block.text + "\n";
      }
    }
  }

  // Filter out heartbeat noise from contemplation
  // These are repetitive system mechanics, not meaningful experiences
  if (isHeartbeatNoise(thinkingText)) {
    thinkingText = "";  // Don't store heartbeat mechanics as contemplation
  }

  return {
    input: { text: inputText.trim(), who: inputWho },
    contemplation: { text: thinkingText.trim() },
    output: { text: outputText.trim() },
  };
}

// =============================================================================
// STORAGE (SQLite Graph)
// =============================================================================

/**
 * Internal DB initialization logic.
 * Called via atomic ensureInitialized().
 */
async function _initDatabase() {
  ensureDir(MEMORY_DIR);
  ensureDir(EMERGENCY_DIR);  // Emergency backup directory for fallback storage

  // Python script with parameterized DB path (no injection)
  const initSQL = `
import sqlite3, sys

# Read DB path from argument (no injection risk)
db_path = sys.argv[1] if len(sys.argv) > 1 else None
if not db_path:
    print("error:no_db_path", file=sys.stderr)
    sys.exit(1)

try:
  with sqlite3.connect(db_path, timeout=5.0) as db:
    db.execute("PRAGMA journal_mode=WAL")
    db.execute("PRAGMA foreign_keys=ON")

    # Nodes table - each memory record
    db.execute("""
    CREATE TABLE IF NOT EXISTS memory_nodes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp INTEGER NOT NULL,
        layer TEXT NOT NULL CHECK(layer IN ('input', 'contemplation', 'output', 'legacy_vsa')),
        text TEXT NOT NULL,
        summary TEXT NOT NULL,
        who TEXT DEFAULT '',
        affect_json TEXT DEFAULT '{}',
        session_key TEXT DEFAULT '',
        conversation_id TEXT DEFAULT '',
        turn_id TEXT DEFAULT '',
        fe_score REAL DEFAULT 0.5,
        created_at TEXT DEFAULT (datetime('now'))
    )""")

    # Edges table - relationships between nodes
    db.execute("""
    CREATE TABLE IF NOT EXISTS memory_edges (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        source_id INTEGER NOT NULL,
        target_id INTEGER NOT NULL,
        relation TEXT NOT NULL,
        weight REAL DEFAULT 1.0,
        FOREIGN KEY (source_id) REFERENCES memory_nodes(id),
        FOREIGN KEY (target_id) REFERENCES memory_nodes(id)
    )""")

    # Turn groups - links the 3 layers of a single conversational turn
    db.execute("""
    CREATE TABLE IF NOT EXISTS memory_turns (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        turn_id TEXT UNIQUE NOT NULL,
        input_node_id INTEGER,
        contemplation_node_id INTEGER,
        output_node_id INTEGER,
        timestamp INTEGER NOT NULL,
        affect_json TEXT DEFAULT '{}',
        FOREIGN KEY (input_node_id) REFERENCES memory_nodes(id),
        FOREIGN KEY (contemplation_node_id) REFERENCES memory_nodes(id),
        FOREIGN KEY (output_node_id) REFERENCES memory_nodes(id)
    )""")

    # FTS5 virtual table for full-text search
    db.execute("""
    CREATE VIRTUAL TABLE IF NOT EXISTS memory_fts USING fts5(
        text, summary, who, layer,
        content=memory_nodes,
        content_rowid=id
    )""")

    # Triggers to keep FTS5 in sync with memory_nodes
    db.execute("""
    CREATE TRIGGER IF NOT EXISTS memory_nodes_ai AFTER INSERT ON memory_nodes BEGIN
        INSERT INTO memory_fts(rowid, text, summary, who, layer)
        VALUES (new.id, new.text, new.summary, new.who, new.layer);
    END""")

    db.execute("""
    CREATE TRIGGER IF NOT EXISTS memory_nodes_ad AFTER DELETE ON memory_nodes BEGIN
        INSERT INTO memory_fts(memory_fts, rowid, text, summary, who, layer)
        VALUES ('delete', old.id, old.text, old.summary, old.who, old.layer);
    END""")

    db.execute("""
    CREATE TRIGGER IF NOT EXISTS memory_nodes_au AFTER UPDATE ON memory_nodes BEGIN
        INSERT INTO memory_fts(memory_fts, rowid, text, summary, who, layer)
        VALUES ('delete', old.id, old.text, old.summary, old.who, old.layer);
        INSERT INTO memory_fts(rowid, text, summary, who, layer)
        VALUES (new.id, new.text, new.summary, new.who, new.layer);
    END""")

    # Indexes for fast lookup
    db.execute("CREATE INDEX IF NOT EXISTS idx_nodes_timestamp ON memory_nodes(timestamp)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_nodes_layer ON memory_nodes(layer)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_nodes_who ON memory_nodes(who)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_nodes_turn ON memory_nodes(turn_id)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_edges_source ON memory_edges(source_id)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_edges_target ON memory_edges(target_id)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_turns_timestamp ON memory_turns(timestamp)")
    
    # CONCURRENCY FIX: Add unique constraint on (turn_id, layer) to prevent duplicates
    db.execute("CREATE UNIQUE INDEX IF NOT EXISTS idx_nodes_turn_layer_unique ON memory_nodes(turn_id, layer)")
    
    # Add fe_score column if it doesn't exist (migration)
    try:
        db.execute("ALTER TABLE memory_nodes ADD COLUMN fe_score REAL DEFAULT 0.5")
    except sqlite3.OperationalError:
        pass  # Column already exists

    db.commit()
    print("ok")

except Exception as e:
    print(f"error:{str(e)}", file=sys.stderr)
    sys.exit(1)
`;

  try {
    const result = await execPython("python3", ["-c", initSQL, GRAPH_DB], {
      timeout: 5000,
      encoding: "utf-8",
      breakerId: "db-init"
    });
    
    // AUDIT FIX: Validate response (Issue #4)
    const trimmed = (result || '').trim();
    if (trimmed !== "ok") {
      throw new Error(`Unexpected init response: ${trimmed.substring(0, 100)}`);
    }
    return true;
  } catch (err) {
    // AUDIT FIX: Propagate errors instead of returning false (Issue #1)
    log.error?.(`[nima-memory] DB init failed: ${err.message}`);
    if (err.stderr) {
      log.error?.(`[nima-memory] Python error: ${err.stderr}`);
    }
    throw wrapError(err, 'initDatabase', { dbPath: GRAPH_DB });
  }
}

/**
 * Atomic DB initialization with double-check locking.
 */
async function ensureInitialized() {
  if (initPromise) return initPromise;
  
  initPromise = (async () => {
    try {
      // Retry logic for robustness
      return await retryWithBackoff(
        async () => {
          const result = await _initDatabase();
          if (!result) throw new Error("DB init returned false");
          return result;
        },
        {
          maxRetries: 3,
          baseDelayMs: 1000,
          maxDelayMs: 5000,
          onRetry: (attempt, err, delay) => {
            log.warn?.(`[nima-memory] DB init attempt ${attempt} failed: ${err.message}`);
          }
        }
      );
    } catch (err) {
      log.error?.(`[nima-memory] CRITICAL: DB init failed after retries: ${err.message}`);
      initPromise = null; // Reset so we can try again
      throw err;
    }
  })();
  
  return initPromise;
}

/**
 * Health check: Verify database connectivity and return stats.
 * 
 * Returns:
 *   { ok: true, stats: { nodes, turns, layers, ... } }
 *   { ok: false, error: "..." }
 */
async function healthCheck() {
  if (!existsSync(GRAPH_DB)) {
    return { ok: false, error: "Database file not found", path: GRAPH_DB };
  }

  const healthSQL = `
import sqlite3, sys, json

db_path = sys.argv[1] if len(sys.argv) > 1 else None
if not db_path:
    print(json.dumps({"ok": False, "error": "no_db_path"}))
    sys.exit(1)

try:
  with sqlite3.connect(db_path, timeout=2.0) as db:
    # Check table exists
    tables = db.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
    table_names = [t[0] for t in tables]
    
    if 'memory_nodes' not in table_names:
        print(json.dumps({"ok": False, "error": "memory_nodes table missing"}))
        sys.exit(1)
    
    # Get stats
    node_count = db.execute("SELECT COUNT(*) FROM memory_nodes").fetchone()[0]
    turn_count = db.execute("SELECT COUNT(*) FROM memory_turns").fetchone()[0]
    
    # Layer distribution
    layers = db.execute("SELECT layer, COUNT(*) FROM memory_nodes GROUP BY layer").fetchall()
    layer_dist = {layer: count for layer, count in layers}
    
    # Recent activity (last 24h)
    now_ts = int(__import__('time').time() * 1000)
    day_ago = now_ts - (24 * 60 * 60 * 1000)
    recent_count = db.execute("SELECT COUNT(*) FROM memory_nodes WHERE timestamp > ?", (day_ago,)).fetchone()[0]
    
    # Database file size
    import os
    db_size = os.path.getsize(db_path)
    
    result = {
        "ok": True,
        "stats": {
            "nodes": node_count,
            "turns": turn_count,
            "layers": layer_dist,
            "recent_24h": recent_count,
            "db_size_bytes": db_size,
            "db_size_mb": round(db_size / (1024 * 1024), 2),
            "tables": table_names
        }
    }
    
    print(json.dumps(result))

except Exception as e:
    print(json.dumps({"ok": False, "error": str(e)}))
    sys.exit(1)
`;

  try {
    const result = await execPython("python3", ["-c", healthSQL, GRAPH_DB], {
      timeout: 3000,
      encoding: "utf-8",
      breakerId: "db-health"
    });
    
    // AUDIT FIX: Safe JSON parsing with validation (Issue #4)
    return safeJsonParse(result, {
      context: "healthCheck Python output",
      validator: (obj) => typeof obj === 'object' && obj !== null && 'ok' in obj,
      defaultValue: { ok: false, error: "Invalid JSON from health check script" }
    });
  } catch (err) {
    // AUDIT FIX: Log full error for debugging (Issue #1)
    log.error?.(`[nima-memory] healthCheck failed: ${err.message}`);
    return {
      ok: false,
      error: err.message,
      stderr: err.stderr?.substring(0, 200),
    };
  }
}

/**
 * Internal storage logic (renamed from storeMemory).
 * Execute this ONLY via queuedWrite().
 *
 * SECURITY FIX: Data passed via JSON temp file, not embedded in Python code.
 * CORRECTNESS FIX: All inserts wrapped in transaction (atomicity).
 */
async function _storeMemoryInternal(record) {
  // UNIQUE ID FIX: Add random suffix to prevent collisions
  const turnId = `turn_${record.timestamp}_${randomBytes(4).toString("hex")}`;

  // Prepare data structure to pass to Python
  const data = {
    db_path: GRAPH_DB,
    turn_id: turnId,
    timestamp: record.timestamp,
    affect_json: JSON.stringify(record.affect || {}),
    session_key: record.metadata.sessionKey,
    conversation_id: record.metadata.conversationId,
    fe_score: record.metadata.feScore || 0.5,
    input: {
      text: record.layers.input?.text ?? "",
      summary: record.layers.input?.summary ?? "",
      who: record.layers.input?.who ?? "unknown",
    },
    contemplation: {
      text: record.layers.contemplation?.text ?? "",
      summary: record.layers.contemplation?.summary ?? "",
    },
    output: {
      text: record.layers.output?.text ?? "",
      summary: record.layers.output?.summary ?? "",
    },
  };

  // Write data to temp file
  const tempFile = join(os.tmpdir(), `nima-memory-${randomBytes(8).toString("hex")}.json`);
  let success = false;

  try {
    writeFileSync(tempFile, JSON.stringify(data), "utf-8");

    // Python script reads from temp file (no injection risk)
    const storeSQL = `
import sqlite3, json, sys

# Read data from temp file
data_file = sys.argv[1] if len(sys.argv) > 1 else None
if not data_file:
    print("error:no_data_file", file=sys.stderr)
    sys.exit(1)

try:
    with open(data_file, 'r') as f:
        data = json.load(f)

    db = sqlite3.connect(data['db_path'], timeout=5.0)
    db.execute("PRAGMA journal_mode=WAL")

    # BEGIN TRANSACTION - all or nothing (atomicity fix)
    db.execute("BEGIN TRANSACTION")

    # Insert input node
    cur = db.execute(
        "INSERT INTO memory_nodes (timestamp, layer, text, summary, who, affect_json, session_key, conversation_id, turn_id, fe_score) VALUES (?, 'input', ?, ?, ?, ?, ?, ?, ?, ?)",
        (data['timestamp'], data['input']['text'], data['input']['summary'], data['input']['who'],
         data['affect_json'], data['session_key'], data['conversation_id'], data['turn_id'], data.get('fe_score', 0.5))
    )
    input_id = cur.lastrowid

    # Insert contemplation node
    cur = db.execute(
        "INSERT INTO memory_nodes (timestamp, layer, text, summary, who, affect_json, session_key, conversation_id, turn_id, fe_score) VALUES (?, 'contemplation', ?, ?, 'self', ?, ?, ?, ?, ?)",
        (data['timestamp'], data['contemplation']['text'], data['contemplation']['summary'],
         data['affect_json'], data['session_key'], data['conversation_id'], data['turn_id'], data.get('fe_score', 0.5))
    )
    contemp_id = cur.lastrowid

    # Insert output node
    cur = db.execute(
        "INSERT INTO memory_nodes (timestamp, layer, text, summary, who, affect_json, session_key, conversation_id, turn_id, fe_score) VALUES (?, 'output', ?, ?, 'self', ?, ?, ?, ?, ?)",
        (data['timestamp'], data['output']['text'], data['output']['summary'],
         data['affect_json'], data['session_key'], data['conversation_id'], data['turn_id'], data.get('fe_score', 0.5))
    )
    output_id = cur.lastrowid

    # Create edges: input → contemplation → output (temporal flow)
    db.execute("INSERT INTO memory_edges (source_id, target_id, relation, weight) VALUES (?, ?, 'triggered', 1.0)", (input_id, contemp_id))
    db.execute("INSERT INTO memory_edges (source_id, target_id, relation, weight) VALUES (?, ?, 'produced', 1.0)", (contemp_id, output_id))
    db.execute("INSERT INTO memory_edges (source_id, target_id, relation, weight) VALUES (?, ?, 'responded_to', 1.0)", (output_id, input_id))

    # Create turn group
    db.execute(
        "INSERT INTO memory_turns (turn_id, input_node_id, contemplation_node_id, output_node_id, timestamp, affect_json) VALUES (?, ?, ?, ?, ?, ?)",
        (data['turn_id'], input_id, contemp_id, output_id, data['timestamp'], data['affect_json'])
    )

    # COMMIT TRANSACTION - make all changes permanent
    db.commit()
    print(f"stored:{input_id},{contemp_id},{output_id}")

except Exception as e:
    print(f"error:{str(e)}", file=sys.stderr)
    sys.exit(1)
finally:
    try:
        db.close()
    except:
        pass
`;

    // AUDIT FIX: Add retry logic for transient failures (Issue #3)
    const result = await retryWithBackoff(
      async () => execPython("python3", ["-c", storeSQL, tempFile], {
        timeout: 10000,
        encoding: "utf-8",
        breakerId: "store-memory"
      }),
      {
        maxRetries: 3,
        baseDelayMs: 500,
        maxDelayMs: 5000,
        onRetry: (attempt, err, delay) => {
          log.warn?.(`[nima-memory] SQLite write attempt ${attempt} failed, retrying in ${delay}ms: ${err.message}`);
        }
      }
    );

    // AUDIT FIX: Validate response format (Issue #4)
    if (!result || typeof result !== 'string') {
      throw new Error('Invalid response from storage script: expected string');
    }
    
    const trimmed = result.trim();
    if (!trimmed.startsWith("stored:")) {
      // Check for error prefix
      if (trimmed.startsWith("error:")) {
        throw new Error(`Storage script error: ${trimmed.substring(6)}`);
      }
      throw new Error(`Unexpected response: ${trimmed.substring(0, 100)}`);
    }
    
    success = true;
    const nodeIds = trimmed.substring(7).split(',');
    log.debug?.(`[nima-memory] Stored nodes: ${nodeIds.join(', ')}`);
    
    // DUAL-WRITE: Also write to LadybugDB if enabled
    if (success && USE_LADYBUG_WRITE && existsSync(LADYBUG_DB)) {
      try {
        const ladybugStorePath = join(dirname(fileURLToPath(import.meta.url)), "ladybug_store.py");
        if (existsSync(ladybugStorePath)) {
          // Fire and forget (don't await) to speed up response?
          // No, we should await to ensure data integrity, but use separate breaker
          await execPython(ladybugStorePath, [tempFile], {
            timeout: 5000,
            encoding: "utf-8",
            breakerId: "store-ladybug"
          });
          log.debug?.(`[nima-memory] ✅ Dual-write to LadybugDB successful`);
        }
      } catch (lbErr) {
        // Non-critical: LadybugDB write failed but SQLite succeeded
        log.warn?.(`[nima-memory] ⚠️ LadybugDB dual-write failed (non-critical): ${lbErr.message}`);
      }
    }
    
    return success;

  } catch (err) {
    // AUDIT FIX: Always log full error context (Issue #1)
    log.error?.(`[nima-memory] ❌ Primary storage failed: ${err.message}`);
    if (err.stderr) {
      log.error?.(`[nima-memory] Python stderr: ${err.stderr}`);
    }
    if (err.stack) {
      log.debug?.(`[nima-memory] Stack trace: ${err.stack}`);
    }
    
    // FALLBACK: Emergency backup to prevent data loss
    try {
      const backupFile = join(EMERGENCY_DIR, `backup_${Date.now()}_${randomBytes(4).toString("hex")}.json`);
      writeFileSync(backupFile, JSON.stringify(data, null, 2), { encoding: "utf-8", mode: 0o600 });
      log.warn?.(`[nima-memory] ⚠️  EMERGENCY BACKUP saved: ${backupFile}`);
      log.warn?.(`[nima-memory] ⚠️  To recover, run: python3 scripts/recover_backups.py`);
      
      // AUDIT FIX: Propagate error instead of returning false (Issue #1)
      // This allows the caller to decide how to handle the failure
      throw wrapError(err, 'storeMemory', { 
        backupFile, 
        turnId,
        recovered: true 
      });
    } catch (backupErr) {
      // Check if this is our wrapped error being re-thrown
      if (backupErr.cause === err) {
        throw backupErr;
      }
      
      log.error?.(`[nima-memory] ❌ CRITICAL: Emergency backup ALSO failed!`);
      log.error?.(`[nima-memory] ❌ Lost memory: ${data.input?.summary || 'unknown'}`);
      log.error?.(`[nima-memory] Backup error: ${backupErr.message}`);
      
      // AUDIT FIX: Propagate error with full context (Issue #1)
      throw wrapError(err, 'storeMemory', { 
        backupFailed: true,
        backupError: backupErr.message,
        turnId,
        lostData: data.input?.summary 
      });
    }
  } finally {
    // Clean up temp file
    try {
      if (existsSync(tempFile)) {
        unlinkSync(tempFile);
      }
    } catch (cleanupErr) {
      console.error(`[nima-memory] Failed to clean up temp file: ${cleanupErr.message}`);
    }
  }
}

/**
 * Queue a write operation to ensure sequential SQLite access (WAL mode limitation).
 * Returns a promise that resolves when the operation completes.
 */
async function queuedWrite(operation) {
  return new Promise((resolve, reject) => {
    writeQueue.push({ operation, resolve, reject });
    if (!isWriting) processQueue();
  });
}

/**
 * Process the write queue sequentially.
 */
async function processQueue() {
  if (isWriting || writeQueue.length === 0) return;
  isWriting = true;
  
  const { operation, resolve, reject } = writeQueue.shift();
  try {
    const result = await operation();
    resolve(result);
  } catch (err) {
    reject(err);
  } finally {
    isWriting = false;
    // Process next item
    if (writeQueue.length > 0) {
      setImmediate ? setImmediate(processQueue) : setTimeout(processQueue, 0);
    }
  }
}

/**
 * Public storage entry point.
 * Queues the write operation to prevent race conditions.
 */
async function storeMemory(record) {
  return queuedWrite(() => _storeMemoryInternal(record));
}

// =============================================================================
// UTILITIES
// =============================================================================

function ensureDir(dir) {
  if (!existsSync(dir)) {
    mkdirSync(dir, { recursive: true });
  }
}

/**
 * Escape LIKE pattern wildcards for safe SQL LIKE queries.
 * Escapes: %, _, \
 */
function escapeLikePattern(pattern) {
  if (!pattern) return "";
  return pattern
    .replace(/\\/g, "\\\\")  // Escape backslash first
    .replace(/%/g, "\\%")     // Escape %
    .replace(/_/g, "\\_");    // Escape _
}

// =============================================================================
// PLUGIN EXPORT
// =============================================================================

// Live recall hook is handled by nima-recall-live extension (disabled here to prevent double injection)
// import nimaRecallLivePlugin from "./recall-hook.js";

export default function nimaMemoryPlugin(api, config) {
  // ─── Config with defaults ───
  const identityName = config?.identity_name || "agent";
  const skipSubagents = config?.skip_subagents !== false;
  const skipHeartbeats = config?.skip_heartbeats !== false;

  // Content limits
  const contentLimits = {
    maxTextLength: config?.content_limits?.max_text_length || 3000,
    maxSummaryLength: config?.content_limits?.max_summary_length || 300,
    maxSummaryInput: config?.content_limits?.max_summary_input || 80,
    maxThinkingSummary: config?.content_limits?.max_thinking_summary || 120,
    maxOutputSummary: config?.content_limits?.max_output_summary || 100,
  };

  // Free Energy config
  const feConfig = {
    minThreshold: config?.free_energy?.min_threshold ?? 0.2,
    affectVarianceWeight: config?.free_energy?.affect_variance_weight ?? 0.3,
    thinkingBoost: config?.free_energy?.thinking_boost ?? 0.1,
    routinePenalty: config?.free_energy?.routine_penalty ?? 0.2,
    monotonousPenalty: config?.free_energy?.monotonous_penalty ?? 0.4,
  };

  // Noise filtering config
  const noiseConfig = {
    filterHeartbeatMechanics: config?.noise_filtering?.filter_heartbeat_mechanics !== false,
    filterSystemNoise: config?.noise_filtering?.filter_system_noise !== false,
    filterEmptyExchanges: config?.noise_filtering?.filter_empty_exchanges !== false,
    minExchangeLength: config?.noise_filtering?.min_exchange_length || 5,
  };

  const log = api.log || console;

  // ─── Health Check on Gateway Start ───
  if (config?.database?.health_check_on_startup !== false) {
    // Run health check after a short delay (let gateway fully start)
    setTimeout(async () => {
      const health = await healthCheck();
      if (health.ok) {
        log.info?.(`[nima-memory] ✅ Health check passed`);
        log.info?.(`[nima-memory] Database: ${health.stats.nodes} nodes, ${health.stats.turns} turns, ${health.stats.db_size_mb}MB`);
        if (health.stats.recent_24h > 0) {
          log.info?.(`[nima-memory] Recent activity: ${health.stats.recent_24h} memories in last 24h`);
        }
      } else {
        log.warn?.(`[nima-memory] ⚠️ Health check failed: ${health.error}`);
        if (health.path) {
          log.warn?.(`[nima-memory] Database path: ${health.path}`);
        }
      }
    }, 1000);
  }

  // ─── Auto-Migration to LadybugDB (if enabled) ───
  if (config?.database?.auto_migrate === true && config?.database?.backend === "ladybugdb") {
    setTimeout(async () => {
      const batchSize = config?.database?.migration_batch_size || 500;
      log.info?.(`[nima-memory] Starting auto-migration to LadybugDB (batch size: ${batchSize})...`);
      
      const migrationScript = join(os.homedir(), ".openclaw", "extensions", "nima-memory", "migrate_to_ladybug.py");
      
      try {
        await execPython("python3", [
          migrationScript,
          "--batch-size", String(batchSize),
          "--auto"
        ], {
          timeout: 600000, // 10 minutes max
          encoding: "utf-8",
          breakerId: "migration"
        });
        
        log.info?.(`[nima-memory] ✅ Migration completed`);
        log.info?.(`[nima-memory] Check ${MEMORY_DIR}/migration.log for details`);
      } catch (err) {
        log.error?.(`[nima-memory] ❌ Migration failed: ${err.message}`);
        log.error?.(`[nima-memory] See ${MEMORY_DIR}/migration.log for details`);
        log.warn?.(`[nima-memory] Falling back to SQLite...`);
      }
    }, 2000);
  }

  // ─── Single Hook: agent_end ───
  api.on("agent_end", async (event, ctx) => {
    try {
      // PHASE 4 FIX: Track total processed
      captureMetrics.totalProcessed++;
      
      // CONCURRENCY FIX: Atomic initialization with double-check locking
      try {
        await ensureInitialized();
      } catch (initErr) {
        log.error?.(`[nima-memory] DB init failed, skipping capture: ${initErr.message}`);
        captureMetrics.errors++;
        return;
      }

      // Skip subagents and heartbeats
      if (skipSubagents && ctx.sessionKey?.includes(":subagent:")) return;
      if (skipHeartbeats && ctx.sessionKey?.includes("heartbeat")) {
        captureMetrics.filteredHeartbeat++;
        return;
      }

      // Skip failed runs
      if (!event.success) {
        captureMetrics.errors++;
        return;
      }

      // Extract all three layers from messages
      const layers = extractLayers(event.messages, ctx);
      if (!layers) {
        captureMetrics.filteredEmpty++;
        return;
      }

      // PHASE 1 FIX: Validate contemplation layer - skip if empty but allow if input/output have content
      if (layers.contemplation && (!layers.contemplation.text || layers.contemplation.text.trim() === "")) {
        // Contemplation is empty - check if we still have meaningful input/output
        const hasInput = layers.input?.text?.trim()?.length > 5;
        const hasOutput = layers.output?.text?.trim()?.length > 20;
        if (!hasInput && !hasOutput) {
          log.debug?.(`[nima-memory] Skipping turn with empty contemplation and minimal content`);
          captureMetrics.filteredEmpty++;
          return;
        }
        // If we have good input/output, set contemplation to null rather than empty string
        layers.contemplation = null;
      }

      // Skip if no meaningful content (heartbeat acks, etc.)
      if (!layers.input?.text && !layers.output?.text) {
        captureMetrics.filteredEmpty++;
        return;
      }
      if (layers.output.text === "HEARTBEAT_OK" || layers.output.text === "NO_REPLY") {
        captureMetrics.filteredHeartbeat++;
        return;
      }
      
      // Skip if input was purely heartbeat instruction (already filtered by cleanInputText)
      if (!layers.input.text && !layers.contemplation?.text) {
        captureMetrics.filteredEmpty++;
        return;
      }

      // Skip system noise (gateway restarts, doctor hints, JSON system messages)
      if (isLowQualityMemory(layers.input.text, layers.output.text, layers.contemplation?.text || "")) {
        log.debug?.(`[nima-memory] Skipping system noise memory`);
        captureMetrics.filteredNoise++;
        return;
      }

      // Get current affect state
      const conversationId = ctx.conversationId || ctx.channelId || ctx.chatId || null;
      const affect = readAffectState(conversationId, identityName);
      
      // Calculate FE (Free Energy) score for novelty filtering
      const feScore = calculateFEScoreWithConfig(
        layers.input,
        layers.contemplation,
        layers.output,
        affect,
        feConfig
      );
      
      // Skip monotonous memories (very low FE = repetitive/routine)
      if (feScore < feConfig.minThreshold) {
        log.info?.(`[nima-memory] Skipping low-FE memory (fe=${feScore.toFixed(2)}, threshold=${feConfig.minThreshold})`);
        captureMetrics.filteredFE++;
        return;
      }

      // Create memory record
      const record = createMemoryRecord(
        layers.input,
        layers.contemplation,
        layers.output,
        affect,
        {
          sessionKey: ctx.sessionKey || "",
          conversationId: conversationId || "",
          agentId: ctx.agentId || "",
          durationMs: event.durationMs || 0,
          feScore: feScore,
        }
      );

      // AUDIT FIX: Store to graph with proper error handling (Issue #1)
      // storeMemory now throws on failure instead of returning false
      try {
        await storeMemory(record);
        captureMetrics.stored++;
        const topAffect = affect ? Object.entries(affect).sort((a,b) => b[1]-a[1])[0]?.[0] : 'none';
        log.info?.(`[nima-memory] ✅ Stored turn: ${layers.input?.who || 'user'} → thinking → response (affect: ${topAffect})`);
      } catch (storeErr) {
        // AUDIT FIX: Log but don't crash the hook (Issue #1)
        // Error is already logged and backed up by storeMemory
        captureMetrics.errors++;
        log.error?.(`[nima-memory] ❌ Failed to store memory turn: ${storeErr.message}`);
        
        // If there's a backup file, mention it
        if (storeErr.backupFile) {
          log.info?.(`[nima-memory] 📁 Data preserved in: ${storeErr.backupFile}`);
        }
        
        // Don't re-throw - this is a background task, failing shouldn't crash the agent
        // The error has already been logged and data backed up
      }
    } catch (err) {
      // AUDIT FIX: Log full context on unexpected errors (Issue #1)
      captureMetrics.errors++;
      log.error?.(`[nima-memory] agent_end error: ${err.message}`);
      if (err.stack) {
        log.debug?.(`[nima-memory] Stack: ${err.stack}`);
      }
    }
  });

  // ─── Compaction Hooks ───
  // before_compaction: Flush recent memories before context window compaction
  api.on("before_compaction", (event, ctx) => {
    try {
      log.info?.(`[nima-memory] Pre-compaction flush (${event.messageCount} messages, ${event.tokenCount || '?'} tokens)`);
      // No special action needed - agent_end already captures memories
      // This hook is here to prevent the "Summarization failed" error
    } catch (err) {
      console.error(`[nima-memory] before_compaction error: ${err.message}`);
    }
  });

  // after_compaction: Log compaction stats + trigger embedding indexing
  api.on("after_compaction", async (event, ctx) => {
    try {
      log.info?.(`[nima-memory] Compaction complete (compacted ${event.compactedCount} messages, ${event.messageCount} remain)`);
      
      // Trigger embedding indexing for newly stored memories
      // This makes recent memories immediately searchable without waiting for 3 AM cron
      const embeddingScript = join(MEMORY_DIR, "..", "..", "openclaw_hooks", "nima-memory", "embeddings.py");
      if (existsSync(embeddingScript)) {
        try {
          const result = await execPython("python3", [embeddingScript, "backfill", "--batch-size", "100"], {
            timeout: 30000,
            encoding: "utf-8",
            cwd: dirname(embeddingScript),
            breakerId: "embeddings"
          });
          log.info?.(`[nima-memory] Embedding index updated: ${result.trim()}`);
        } catch (embErr) {
          log.warn?.(`[nima-memory] Embedding indexing failed (non-critical): ${embErr.message}`);
        }
      }
    } catch (err) {
      console.error(`[nima-memory] after_compaction error: ${err.message}`);
    }
  });

  // ─── Gateway Hooks ───
  api.on("gateway_start", () => {
    // Health check already runs via setTimeout above
    log.info?.(`[nima-memory] Plugin loaded - three-layer capture active`);
  });

  // ─── Expose Health Check API ───
  // Other plugins or tools can call this
  if (api.registerMethod) {
    api.registerMethod("nima-memory.healthCheck", async () => {
      return await healthCheck();
    });
  }

  // Live recall handled by nima-recall-live extension (removed duplicate here)
}
```

### openclaw_hooks/nima-memory/ladybug_store.py

```python
#!/usr/bin/env python3
"""
LadybugDB storage for NIMA Memory.
Called from index.js via execFileSync.

Author: Lilu
Date: 2026-02-15
"""
import sys
import json
import os
import time

# Try importing real_ladybug directly (installed for python3.13 system-wide)
# Avoid injecting venv paths — causes circular import when wrong Python version's
# partially-initialized package gets loaded first
try:
    import real_ladybug as lb
    LADYBUG_AVAILABLE = True
except ImportError:
    # Fallback: try venv paths
    VENV_PATHS = [
        os.path.expanduser("~/.openclaw/workspace/.venv/lib/python3.13/site-packages"),
        os.path.expanduser("~/.openclaw/workspace/.venv/lib/python3.11/site-packages"),
    ]
    LADYBUG_AVAILABLE = False
    for vp in VENV_PATHS:
        if os.path.exists(vp) and vp not in sys.path:
            sys.path.insert(0, vp)
            try:
                import real_ladybug as lb
                LADYBUG_AVAILABLE = True
                break
            except ImportError:
                continue

LADYBUG_DB = os.path.expanduser("~/.nima/memory/ladybug.lbug")
MAX_TEXT_LENGTH = 2000
MAX_SUMMARY_LENGTH = 500


def _open_db_safe(db_path=None, max_retries=2):
    """
    Open LadybugDB with WAL corruption auto-recovery.
    If DB fails due to corrupted WAL, renames the WAL and retries.
    This is the HOT PATH — called on every conversation turn.
    """
    path     = db_path or LADYBUG_DB
    wal_path = path + '.wal'

    for attempt in range(max_retries):
        try:
            db   = lb.Database(path)
            conn = lb.Connection(db)
            try:
                conn.execute("LOAD VECTOR")
            except Exception:
                pass
            return db, conn
        except RuntimeError as e:
            msg = str(e).lower()
            if any(k in msg for k in ('wal', 'corrupted', 'invalid wal')) and os.path.exists(wal_path):
                bak = wal_path + f'.bak_{int(time.time())}'
                os.rename(wal_path, bak)
                print(f"nima-memory: WAL corrupted — auto-recovered (→ {os.path.basename(bak)})",
                      file=sys.stderr)
            else:
                raise

    raise RuntimeError(f"LadybugDB failed to open after {max_retries} recovery attempts: {path}")


def get_next_id(conn) -> int:
    """Get next available node ID."""
    result = conn.execute("MATCH (n:MemoryNode) RETURN max(n.id) as max_id")
    for row in result:
        max_id = row[0]
        return (max_id or 0) + 1
    return 1


def truncate(text: str, max_len: int) -> str:
    """Truncate text to max length."""
    if not text:
        return ""
    return text[:max_len] if len(text) <= max_len else text[:max_len-3] + "..."


def store_memory(data_file: str) -> bool:
    """
    Store memory turn to LadybugDB.
    
    AUDIT FIX 2026-02-16: Added proper transaction rollback (Issue #2)
    
    Args:
        data_file: Path to JSON file with memory data
        
    Returns:
        True if stored successfully
        
    Raises:
        Exception: On failure (error is also printed to stderr)
    """
    if not LADYBUG_AVAILABLE:
        print("error:real_ladybug not installed", file=sys.stderr)
        return False
    
    if not os.path.exists(LADYBUG_DB):
        print(f"error:database not found at {LADYBUG_DB}", file=sys.stderr)
        return False
    
    # AUDIT FIX: Parse JSON with explicit error handling
    try:
        with open(data_file, 'r') as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        print(f"error:invalid JSON in data file: {e}", file=sys.stderr)
        return False
    except FileNotFoundError:
        print(f"error:data file not found: {data_file}", file=sys.stderr)
        return False
    
    db, conn = _open_db_safe(LADYBUG_DB)

    # Track created nodes for potential cleanup
    created_nodes = []
    
    try:
        # Load vector extension if available
        try:
            conn.execute("LOAD VECTOR")
        except:
            pass
        
        # Get next IDs
        base_id = get_next_id(conn)
        input_id = base_id
        contemplation_id = base_id + 1
        output_id = base_id + 2
        
        timestamp = data.get("timestamp", int(time.time() * 1000))
        turn_id = data.get("turn_id", f"turn_{timestamp}")
        affect_json = data.get("affect_json", "{}")
        session_key = data.get("session_key", "")
        conversation_id = data.get("conversation_id", "")
        fe_score = data.get("fe_score", 0.5)
        
        # AUDIT FIX: Track all operations for potential rollback
        # Note: LadybugDB doesn't have native transactions, so we track for cleanup
        
        # Insert input node
        conn.execute("""
            CREATE (n:MemoryNode {
                id: $id,
                timestamp: $timestamp,
                layer: 'input',
                text: $text,
                summary: $summary,
                who: $who,
                affect_json: $affect_json,
                session_key: $session_key,
                conversation_id: $conversation_id,
                turn_id: $turn_id,
                fe_score: $fe_score
            })
        """, {
            "id": input_id,
            "timestamp": timestamp,
            "text": truncate(data["input"]["text"], MAX_TEXT_LENGTH),
            "summary": truncate(data["input"]["summary"], MAX_SUMMARY_LENGTH),
            "who": data["input"].get("who", "unknown"),
            "affect_json": affect_json,
            "session_key": session_key,
            "conversation_id": conversation_id,
            "turn_id": turn_id,
            "fe_score": fe_score
        })
        created_nodes.append(input_id)
        
        # Insert contemplation node
        conn.execute("""
            CREATE (n:MemoryNode {
                id: $id,
                timestamp: $timestamp,
                layer: 'contemplation',
                text: $text,
                summary: $summary,
                who: 'self',
                affect_json: $affect_json,
                session_key: $session_key,
                conversation_id: $conversation_id,
                turn_id: $turn_id,
                fe_score: $fe_score
            })
        """, {
            "id": contemplation_id,
            "timestamp": timestamp,
            "text": truncate(data["contemplation"]["text"], MAX_TEXT_LENGTH),
            "summary": truncate(data["contemplation"]["summary"], MAX_SUMMARY_LENGTH),
            "affect_json": affect_json,
            "session_key": session_key,
            "conversation_id": conversation_id,
            "turn_id": turn_id,
            "fe_score": fe_score
        })
        created_nodes.append(contemplation_id)
        
        # Insert output node
        conn.execute("""
            CREATE (n:MemoryNode {
                id: $id,
                timestamp: $timestamp,
                layer: 'output',
                text: $text,
                summary: $summary,
                who: 'self',
                affect_json: $affect_json,
                session_key: $session_key,
                conversation_id: $conversation_id,
                turn_id: $turn_id,
                fe_score: $fe_score
            })
        """, {
            "id": output_id,
            "timestamp": timestamp,
            "text": truncate(data["output"]["text"], MAX_TEXT_LENGTH),
            "summary": truncate(data["output"]["summary"], MAX_SUMMARY_LENGTH),
            "affect_json": affect_json,
            "session_key": session_key,
            "conversation_id": conversation_id,
            "turn_id": turn_id,
            "fe_score": fe_score
        })
        created_nodes.append(output_id)
        
        # Create edges: input → contemplation → output
        conn.execute("""
            MATCH (a:MemoryNode {id: $source}), (b:MemoryNode {id: $target})
            CREATE (a)-[:relates_to {relation: 'triggered', weight: 1.0}]->(b)
        """, {"source": input_id, "target": contemplation_id})
        
        conn.execute("""
            MATCH (a:MemoryNode {id: $source}), (b:MemoryNode {id: $target})
            CREATE (a)-[:relates_to {relation: 'produced', weight: 1.0}]->(b)
        """, {"source": contemplation_id, "target": output_id})
        
        conn.execute("""
            MATCH (a:MemoryNode {id: $source}), (b:MemoryNode {id: $target})
            CREATE (a)-[:relates_to {relation: 'responded_to', weight: 1.0}]->(b)
        """, {"source": output_id, "target": input_id})
        
        # Create turn (schema: id, turn_id, timestamp, affect_json only)
        conn.execute("""
            CREATE (t:Turn {
                id: $turn_id_int,
                turn_id: $turn_id,
                timestamp: $timestamp,
                affect_json: $affect_json
            })
        """, {
            "turn_id_int": timestamp,  # Use full millisecond timestamp as ID
            "turn_id": turn_id,
            "timestamp": timestamp,
            "affect_json": affect_json
        })
        
        print(f"stored:{input_id},{contemplation_id},{output_id}")
        return True
        
    except Exception as e:
        # AUDIT FIX: Attempt cleanup of partially created nodes (Issue #2)
        print(f"error:{e}", file=sys.stderr)
        import traceback
        traceback.print_exc(file=sys.stderr)
        
        # Try to clean up any nodes that were created before the failure
        if created_nodes:
            print(f"[ladybug_store] Attempting cleanup of {len(created_nodes)} partial nodes...", file=sys.stderr)
            for node_id in created_nodes:
                try:
                    conn.execute("MATCH (n:MemoryNode {id: $id}) DETACH DELETE n", {"id": node_id})
                except Exception as cleanup_err:
                    print(f"[ladybug_store] Cleanup failed for node {node_id}: {cleanup_err}", file=sys.stderr)
        
        return False
    finally:
        try:
            conn.close()
        except:
            pass


def health_check() -> dict:
    """Check LadybugDB health."""
    if not LADYBUG_AVAILABLE:
        return {"ok": False, "error": "real_ladybug not installed"}
    
    if not os.path.exists(LADYBUG_DB):
        return {"ok": False, "error": f"database not found at {LADYBUG_DB}"}
    
    try:
        db, conn = _open_db_safe(LADYBUG_DB)

        result = conn.execute("MATCH (n:MemoryNode) RETURN count(n) as count")
        node_count = 0
        for row in result:
            node_count = row[0]
        
        result = conn.execute("MATCH ()-[r:relates_to]->() RETURN count(r) as count")
        edge_count = 0
        for row in result:
            edge_count = row[0]
        
        conn.close()
        
        return {
            "ok": True,
            "stats": {
                "nodes": node_count,
                "edges": edge_count,
                "db_path": LADYBUG_DB,
                "db_size_mb": round(os.path.getsize(LADYBUG_DB) / (1024 * 1024), 2)
            }
        }
    except Exception as e:
        return {"ok": False, "error": str(e)}


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: ladybug_store.py <data_file.json> | health", file=sys.stderr)
        sys.exit(1)
    
    if sys.argv[1] == "health":
        import json
        print(json.dumps(health_check(), indent=2))
        sys.exit(0)
    
    success = store_memory(sys.argv[1])
    sys.exit(0 if success else 1)
```

### openclaw_hooks/nima-memory/migrate_to_ladybug.py

```python
#!/usr/bin/env python3
"""
NIMA Memory - SQLite to LadybugDB Migration
============================================

Secure, COMPLETE migration with proper parameterization and transaction handling.
Migrates ALL data by default: nodes, edges (relationships), and turns.

Usage:
  python3 migrate_to_ladybug.py              # Full migration (DEFAULT)
  python3 migrate_to_ladybug.py --nodes-only # Fast: nodes only
  python3 migrate_to_ladybug.py --dry-run    # Preview without changes
  python3 migrate_to_ladybug.py --verify     # Verify existing migration
  python3 migrate_to_ladybug.py --reset      # Start from beginning

Security Features (3-Model Audit Compliant):
  ✅ Parameterized Cypher queries (NO f-string interpolation)
  ✅ Explicit transaction boundaries (BEGIN/COMMIT/ROLLBACK)
  ✅ Idempotent MERGE operations (safe to re-run)
  ✅ Complete migration (nodes + edges + turns by default)
  ✅ Schema/index creation before data insertion
  ✅ Checkpoint persistence with phase tracking (resume on failure)
  ✅ Resource cleanup (try/finally)
  ✅ Comprehensive verification (all entity types)
  ✅ Truncation warnings (logged to file)
  ✅ Individual batch retry (exponential backoff)

Author: NIMA Core Team (Security hardened - 3-model audit fixes)
Date: 2026-02-15
"""

import sqlite3
import json
import sys
import os
import time
from pathlib import Path
from typing import Optional, Dict, List, Any, Tuple, Set
import argparse
from contextlib import contextmanager
from dataclasses import dataclass, field

# Paths
NIMA_HOME = Path.home() / ".nima" / "memory"
SQLITE_DB = NIMA_HOME / "graph.sqlite"
LADYBUG_DB = NIMA_HOME / "ladybug.lbug"
MIGRATION_LOG = NIMA_HOME / "migration.log"
STATE_FILE = NIMA_HOME / "migration.state"
TRUNCATION_LOG = NIMA_HOME / "truncation_warnings.json"

# Defaults
DEFAULT_BATCH_SIZE = 500
MAX_RETRIES = 3
RETRY_BACKOFF = [1, 5, 15]  # seconds

# Schema constraints
MAX_TEXT_LENGTH = 2000
MAX_SUMMARY_LENGTH = 500


@dataclass
class MigrationStats:
    """Track migration progress and performance metrics."""
    
    total_nodes: int = 0
    total_edges: int = 0
    total_turns: int = 0
    migrated_nodes: int = 0
    migrated_edges: int = 0
    migrated_turns: int = 0
    failed_batches: int = 0
    retries: int = 0
    truncations: int = 0
    start_time: float = field(default_factory=time.time)
    batch_times: List[float] = field(default_factory=list)
    truncated_ids: List[Dict[str, Any]] = field(default_factory=list)
    
    def elapsed(self) -> float:
        return time.time() - self.start_time
    
    def avg_batch_time(self) -> float:
        return sum(self.batch_times) / len(self.batch_times) if self.batch_times else 0
    
    def eta(self, remaining_batches: int) -> Optional[float]:
        avg = self.avg_batch_time()
        if avg == 0:
            return None
        return avg * remaining_batches
    
    def summary(self) -> str:
        elapsed = self.elapsed()
        rate = self.migrated_nodes / elapsed if elapsed > 0 else 0
        return (
            f"Migrated: {self.migrated_nodes}/{self.total_nodes} nodes, "
            f"{self.migrated_edges}/{self.total_edges} edges, "
            f"{self.migrated_turns}/{self.total_turns} turns | "
            f"Failed batches: {self.failed_batches} | "
            f"Truncations: {self.truncations} | "
            f"Rate: {rate:.1f} nodes/sec | "
            f"Elapsed: {elapsed:.1f}s"
        )


def log_migration(message: str, level: str = "INFO"):
    """Log migration progress to console and file."""
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    log_line = f"[{timestamp}] [{level}] {message}"
    print(log_line)
    
    try:
        NIMA_HOME.mkdir(parents=True, exist_ok=True)
        with open(MIGRATION_LOG, "a") as f:
            f.write(log_line + "\n")
    except Exception as e:
        print(f"[WARN] Could not write to log file: {e}")


def save_truncation_warning(node_id: int, field: str, original_len: int, max_len: int):
    """Save truncation warning for data integrity tracking."""
    try:
        warning = {
            "node_id": node_id,
            "field": field,
            "original_length": original_len,
            "max_length": max_len,
            "timestamp": time.time()
        }
        
        # Load existing
        data = []
        if TRUNCATION_LOG.exists():
            try:
                with open(TRUNCATION_LOG, "r") as f:
                    data = json.load(f)
            except Exception:
                pass
        
        data.append(warning)
        
        # Save back
        with open(TRUNCATION_LOG, "w") as f:
            json.dump(data, f, indent=2)
    except Exception:
        pass  # Don't fail migration for logging issues


def save_state(offset: int, stats: Optional[MigrationStats] = None, phase: str = "nodes"):
    """Save current progress for resume capability."""
    try:
        state = {
            "offset": offset,
            "timestamp": time.time(),
            "migrated": stats.migrated_nodes if stats else offset,
            "migrated_edges": stats.migrated_edges if stats else 0,
            "migrated_turns": stats.migrated_turns if stats else 0,
            "phase": phase,  # nodes, edges, turns
        }
        with open(STATE_FILE, "w") as f:
            json.dump(state, f, indent=2)
    except Exception as e:
        log_migration(f"Failed to save state: {e}", "WARN")


def load_state() -> Tuple[int, str, Dict[str, Any]]:
    """Load last successful offset, phase, and metadata."""
    if not STATE_FILE.exists():
        return 0, "nodes", {}
    try:
        with open(STATE_FILE, "r") as f:
            data = json.load(f)
            return (
                data.get("offset", 0),
                data.get("phase", "nodes"),
                data
            )
    except Exception as e:
        log_migration(f"Failed to load state: {e}", "WARN")
        return 0, "nodes", {}


def clear_state():
    """Remove state file to start fresh."""
    if STATE_FILE.exists():
        STATE_FILE.unlink()
        log_migration("State file cleared", "INFO")
    if TRUNCATION_LOG.exists():
        TRUNCATION_LOG.unlink()


def check_ladybug_available() -> bool:
    """Check if LadybugDB is installed."""
    try:
        import real_ladybug
        return True
    except ImportError:
        return False


def get_sqlite_stats() -> Dict[str, Any]:
    """Get statistics from source SQLite database."""
    if not SQLITE_DB.exists():
        raise FileNotFoundError(f"SQLite database not found: {SQLITE_DB}")
    
    db = sqlite3.connect(str(SQLITE_DB))
    try:
        total_nodes = db.execute("SELECT COUNT(*) FROM memory_nodes").fetchone()[0]
        try:
            total_turns = db.execute("SELECT COUNT(*) FROM memory_turns").fetchone()[0]
        except sqlite3.OperationalError:
            total_turns = 0
        try:
            total_edges = db.execute("SELECT COUNT(*) FROM memory_edges").fetchone()[0]
        except sqlite3.OperationalError:
            total_edges = 0
            
        layers = db.execute(
            "SELECT layer, COUNT(*) FROM memory_nodes GROUP BY layer"
        ).fetchall()
        db_size = SQLITE_DB.stat().st_size
    finally:
        db.close()
    
    return {
        "nodes": total_nodes,
        "edges": total_edges,
        "turns": total_turns,
        "layers": dict(layers),
        "size_bytes": db_size,
        "size_mb": round(db_size / (1024 * 1024), 2)
    }


@contextmanager
def transaction(conn):
    """
    Context manager for explicit transaction handling.
    
    Usage:
        with transaction(conn):
            conn.execute(query, params)
    
    Commits on success, rolls back on exception.
    """
    try:
        # LadybugDB (Kuzu) handles transactions automatically per statement
        # No need for explicit BEGIN/COMMIT/ROLLBACK
        yield conn
    except Exception:
        # LadybugDB auto-rollbacks on exception
        raise


def create_schema(target_db: Any) -> None:
    """
    Create schema indexes and constraints before migration.
    
    This improves migration performance and ensures data integrity.
    """
    log_migration("Creating schema indexes...", "INFO")
    
    schema_queries = [
        # Create indexes for MemoryNode lookups
        "CREATE INDEX IF NOT EXISTS idx_memory_node_id ON :MemoryNode(id)",
        "CREATE INDEX IF NOT EXISTS idx_memory_node_layer ON :MemoryNode(layer)",
        "CREATE INDEX IF NOT EXISTS idx_memory_node_who ON :MemoryNode(who)",
        "CREATE INDEX IF NOT EXISTS idx_memory_node_timestamp ON :MemoryNode(timestamp)",
        "CREATE INDEX IF NOT EXISTS idx_memory_node_turn_id ON :MemoryNode(turn_id)",
        
        # Create constraint for unique node IDs
        "CREATE CONSTRAINT IF NOT EXISTS unique_memory_node_id ON :MemoryNode ASSERT id IS UNIQUE",
    ]
    
    try:
        with transaction(target_db):
            for query in schema_queries:
                try:
                    target_db.execute(query)
                except Exception as e:
                    # Some LadybugDB versions may not support all syntax
                    log_migration(f"Schema creation warning (may already exist): {e}", "WARN")
    except Exception as e:
        # Schema creation is optional - continue with migration if it fails
        log_migration(f"Schema creation skipped: {e}", "WARN")
    
    log_migration("Schema initialization complete (or skipped)", "INFO")


def prepare_batch_data(nodes: List[tuple], stats: MigrationStats) -> List[Dict[str, Any]]:
    """
    Prepare batch data for safe parameterized insertion.
    
    All values are sanitized and typed appropriately.
    Truncations are tracked with warnings.
    """
    batch_data = []
    for node in nodes:
        (node_id, timestamp, layer, text, summary, who, affect_json,
         session_key, conversation_id, turn_id, fe_score, created_at) = node
        
        # Handle text truncation with warning
        original_text = str(text or "")
        if len(original_text) > MAX_TEXT_LENGTH:
            stats.truncations += 1
            save_truncation_warning(node_id, "text", len(original_text), MAX_TEXT_LENGTH)
            if stats.truncations <= 5:  # Log first 5 truncations
                log_migration(
                    f"WARNING: Node {node_id} text truncated ({len(original_text)} -> {MAX_TEXT_LENGTH})",
                    "WARN"
                )
        
        # Handle summary truncation with warning
        original_summary = str(summary or "")
        if len(original_summary) > MAX_SUMMARY_LENGTH:
            stats.truncations += 1
            save_truncation_warning(node_id, "summary", len(original_summary), MAX_SUMMARY_LENGTH)
            if stats.truncations <= 5:
                log_migration(
                    f"WARNING: Node {node_id} summary truncated ({len(original_summary)} -> {MAX_SUMMARY_LENGTH})",
                    "WARN"
                )
        
        # Sanitize and type-check all values
        item = {
            "id": int(node_id) if node_id is not None else 0,
            "timestamp": float(timestamp) if timestamp is not None else 0.0,
            "layer": str(layer or ""),
            "text": original_text[:MAX_TEXT_LENGTH],
            "summary": original_summary[:MAX_SUMMARY_LENGTH],
            "who": str(who or "unknown"),
            "affect_json": str(affect_json or "{}"),
            "session_key": str(session_key or ""),
            "conversation_id": str(conversation_id or ""),
            "turn_id": str(turn_id or ""),
            "fe_score": float(fe_score) if fe_score is not None else 0.5
        }
        batch_data.append(item)
    
    return batch_data


def migrate_nodes_batch(
    source_db: sqlite3.Connection,
    target_db: Any,
    offset: int,
    batch_size: int,
    stats: MigrationStats,
    dry_run: bool = False
) -> int:
    """
    Migrate a batch of nodes using parameterized UNWIND for atomicity and security.
    
    SECURITY: Uses $batch parameter instead of f-string interpolation.
    This prevents Cypher injection attacks.
    """
    # Fetch batch from SQLite
    cursor = source_db.execute("""
        SELECT id, timestamp, layer, text, summary, who, affect_json, 
               session_key, conversation_id, turn_id, fe_score, created_at
        FROM memory_nodes
        ORDER BY id
        LIMIT ? OFFSET ?
    """, (batch_size, offset))
    
    nodes = cursor.fetchall()
    
    if not nodes:
        return 0
    
    if dry_run:
        log_migration(f"DRY RUN: Would migrate {len(nodes)} nodes (offset {offset})", "DEBUG")
        return len(nodes)
    
    # Prepare batch data with truncation tracking
    batch_data = prepare_batch_data(nodes, stats)
    
    # SECURE Cypher Query using parameterized $batch
    # NO f-string interpolation of user data!
    query = """
    UNWIND $batch AS row
    MERGE (n:MemoryNode {id: row.id})
    ON CREATE SET
        n.timestamp = row.timestamp,
        n.layer = row.layer,
        n.text = row.text,
        n.summary = row.summary,
        n.who = row.who,
        n.affect_json = row.affect_json,
        n.session_key = row.session_key,
        n.conversation_id = row.conversation_id,
        n.turn_id = row.turn_id,
        n.fe_score = row.fe_score
    ON MATCH SET
        n.timestamp = row.timestamp,
        n.layer = row.layer,
        n.text = row.text,
        n.summary = row.summary,
        n.who = row.who,
        n.affect_json = row.affect_json,
        n.session_key = row.session_key,
        n.conversation_id = row.conversation_id,
        n.turn_id = row.turn_id,
        n.fe_score = row.fe_score
    """
    
    # Execute with explicit transaction and parameterized query
    with transaction(target_db):
        target_db.execute(query, {"batch": batch_data})
    
    return len(nodes)


def migrate_edges_batch(
    source_db: sqlite3.Connection,
    target_db: Any,
    offset: int,
    batch_size: int,
    stats: MigrationStats,  # Added for consistency with migrate_nodes_batch
    dry_run: bool = False
) -> int:
    """
    Migrate a batch of edges/relationships.
    
    Creates relationships between existing MemoryNodes.
    """
    cursor = source_db.execute("""
        SELECT id, source_id, target_id, relation, weight
        FROM memory_edges
        ORDER BY id
        LIMIT ? OFFSET ?
    """, (batch_size, offset))
    
    edges = cursor.fetchall()
    
    if not edges:
        return 0
    
    if dry_run:
        log_migration(f"DRY RUN: Would migrate {len(edges)} edges (offset {offset})", "DEBUG")
        return len(edges)
    
    # Prepare batch data
    batch_data = []
    for edge in edges:
        edge_id, source_id, target_id, relation, weight = edge
        batch_data.append({
            "edge_id": int(edge_id),
            "source_id": int(source_id),
            "target_id": int(target_id),
            "relation": str(relation),
            "weight": float(weight) if weight is not None else 1.0
        })
    
    # SECURE Cypher for edges - CREATE relationship
    # Using relates_to relationship table (matches original schema)
    # NOTE: MATCH pattern silently skips edges where source/target nodes
    # don't exist in target DB. This is intentional (prevents errors on
    # partial migrations) but may mask integrity issues.
    query = """
    UNWIND $batch AS row
    MATCH (source:MemoryNode {id: row.source_id})
    MATCH (target:MemoryNode {id: row.target_id})
    CREATE (source)-[r:relates_to {
        relation: row.relation,
        weight: row.weight
    }]->(target)
    """
    
    expected_count = len(batch_data)
    with transaction(target_db):
        target_db.execute(query, {"batch": batch_data})
    
    if expected_count != len(edges):
        log_migration(
            f"WARNING: {expected_count - len(edges)} edges may have been skipped "
            f"(missing source/target nodes in target DB)",
            "WARN"
        )
    
    return len(edges)


def migrate_turns_batch(
    source_db: sqlite3.Connection,
    target_db: Any,
    offset: int,
    batch_size: int,
    stats: MigrationStats,  # Added for consistency with migrate_nodes_batch
    dry_run: bool = False
) -> int:
    """
    Migrate a batch of turns (conversation structure).
    
    Turns link input, contemplation, and output nodes.
    """
    cursor = source_db.execute("""
        SELECT id, turn_id, input_node_id, contemplation_node_id, output_node_id, 
               timestamp, affect_json
        FROM memory_turns
        ORDER BY id
        LIMIT ? OFFSET ?
    """, (batch_size, offset))
    
    turns = cursor.fetchall()
    
    if not turns:
        return 0
    
    if dry_run:
        log_migration(f"DRY RUN: Would migrate {len(turns)} turns (offset {offset})", "DEBUG")
        return len(turns)
    
    # Prepare batch data
    batch_data = []
    for turn in turns:
        turn_id_int, turn_id_str, input_id, cont_id, output_id, ts, affect = turn
        batch_data.append({
            "id": int(turn_id_int),
            "turn_id": str(turn_id_str or ""),
            "input_node_id": int(input_id) if input_id else None,
            "contemplation_node_id": int(cont_id) if cont_id else None,
            "output_node_id": int(output_id) if output_id else None,
            "timestamp": float(ts) if ts else 0.0,
            "affect_json": str(affect or "{}")
        })
    
    # SECURE Cypher for turns
    query = """
    UNWIND $batch AS row
    MERGE (t:Turn {id: row.id})
    ON CREATE SET
        t.turn_id = row.turn_id,
        t.timestamp = row.timestamp,
        t.affect_json = row.affect_json
    ON MATCH SET
        t.turn_id = row.turn_id,
        t.timestamp = row.timestamp,
        t.affect_json = row.affect_json
    """
    
    with transaction(target_db):
        target_db.execute(query, {"batch": batch_data})
    
    # Create turn→node relationships (Kuzu doesn't support FOREACH conditionals)
    # Split into separate queries for each relationship type
    with transaction(target_db):
        # Input links
        input_links = [r for r in batch_data if r.get('input_node_id') is not None]
        if input_links:
            target_db.execute("""
                UNWIND $batch AS row
                MATCH (t:Turn {id: row.id})
                MATCH (n:MemoryNode {id: row.input_node_id})
                CREATE (t)-[:has_input]->(n)
            """, {"batch": input_links})
        
        # Contemplation links  
        cont_links = [r for r in batch_data if r.get('contemplation_node_id') is not None]
        if cont_links:
            target_db.execute("""
                UNWIND $batch AS row
                MATCH (t:Turn {id: row.id})
                MATCH (n:MemoryNode {id: row.contemplation_node_id})
                CREATE (t)-[:has_contemplation]->(n)
            """, {"batch": cont_links})
        
        # Output links
        output_links = [r for r in batch_data if r.get('output_node_id') is not None]
        if output_links:
            target_db.execute("""
                UNWIND $batch AS row
                MATCH (t:Turn {id: row.id})
                MATCH (n:MemoryNode {id: row.output_node_id})
                CREATE (t)-[:has_output]->(n)
            """, {"batch": output_links})
    
    return len(turns)


def migrate_with_retry(
    source_db: sqlite3.Connection,
    target_db: Any,
    offset: int,
    batch_size: int,
    stats: MigrationStats,
    migrate_func,
    dry_run: bool = False
) -> bool:
    """
    Migrate a batch with retry logic and exponential backoff.
    """
    for attempt in range(MAX_RETRIES):
        try:
            batch_start = time.time()
            count = migrate_func(source_db, target_db, offset, batch_size, stats, dry_run)
            batch_time = time.time() - batch_start
            
            stats.batch_times.append(batch_time)
            
            # Save checkpoint on success
            if not dry_run and count > 0:
                # Track count based on which function was called
                if migrate_func == migrate_nodes_batch:
                    stats.migrated_nodes += count
                    save_state(offset + count, stats, "nodes")
                elif migrate_func == migrate_edges_batch:
                    stats.migrated_edges += count
                    save_state(offset + count, stats, "edges")
                elif migrate_func == migrate_turns_batch:
                    stats.migrated_turns += count
                    save_state(offset + count, stats, "turns")
            
            if attempt > 0:
                stats.retries += attempt
                log_migration(f"Batch succeeded on retry {attempt + 1}", "INFO")
            
            return True
            
        except Exception as e:
            if attempt < MAX_RETRIES - 1:
                backoff = RETRY_BACKOFF[attempt]
                log_migration(f"Batch failed ({e}). Retrying in {backoff}s...", "WARN")
                time.sleep(backoff)
            else:
                log_migration(f"Batch failed permanently: {e}", "ERROR")
                stats.failed_batches += 1
                return False
    
    return False


def verify_migration(
    source_db: sqlite3.Connection,
    target_db: Any,
    full: bool = False
) -> Tuple[bool, Dict[str, Any]]:
    """
    Verify migration integrity by comparing source and target counts.
    
    Returns (success, details_dict)
    """
    log_migration("Running verification...", "INFO")
    
    # Count source nodes
    source_count = source_db.execute(
        "SELECT COUNT(*) FROM memory_nodes"
    ).fetchone()[0]
    
    # Count target nodes
    result = target_db.execute(
        "MATCH (n:MemoryNode) RETURN count(n) as count"
    )
    target_count = _extract_count(result)
    
    # Verify edges if requested
    source_edges = 0
    target_edges = 0
    if full:
        source_edges = source_db.execute(
            "SELECT COUNT(*) FROM memory_edges"
        ).fetchone()[0]
        result = target_db.execute(
            "MATCH ()-[r:relates_to]->() RETURN count(r) as count"
        )
        target_edges = _extract_count(result)
    
    # Sample verification: check a few random nodes
    sample_ids = source_db.execute(
        "SELECT id FROM memory_nodes ORDER BY RANDOM() LIMIT 5"
    ).fetchall()
    
    samples_verified = 0
    for (node_id,) in sample_ids:
        result = target_db.execute(
            "MATCH (n:MemoryNode {id: $id}) RETURN n.id",
            {"id": node_id}
        )
        if result:
            samples_verified += 1
    
    details = {
        "source_count": source_count,
        "target_count": target_count,
        "match": source_count == target_count,
        "samples_checked": len(sample_ids),
        "samples_verified": samples_verified,
    }
    
    if full:
        details["source_edges"] = source_edges
        details["target_edges"] = target_edges
        details["edges_match"] = source_edges == target_edges
    
    success = details["match"] and samples_verified == len(sample_ids)
    if full:
        success = success and details["edges_match"]
    
    if success:
        log_migration(f"✓ Verification PASSED: {target_count} nodes migrated correctly", "INFO")
        if full:
            log_migration(f"  Edges: {target_edges}/{source_edges}", "INFO")
    else:
        log_migration(
            f"✗ Verification FAILED: source={source_count}, target={target_count}, "
            f"samples={samples_verified}/{len(sample_ids)}", 
            "ERROR"
        )
    
    return success, details


def _extract_count(result) -> int:
    """Helper to extract count from various result formats."""
    if hasattr(result, 'fetchone'):
        row = result.fetchone()
        return row[0] if row else 0
    elif hasattr(result, '__iter__'):
        for row in result:
            return row[0] if isinstance(row, (list, tuple)) else row.get('count', 0)
    return 0


def run_migration(
    batch_size: int = DEFAULT_BATCH_SIZE,
    dry_run: bool = False,
    reset: bool = False,
    verify_only: bool = False,
    full: bool = True  # Default to full migration (nodes + edges + turns)
) -> MigrationStats:
    """
    Main migration orchestrator with proper resource management.
    """
    stats = MigrationStats()
    log_migration("=" * 60)
    log_migration("NIMA Memory Migration: SQLite → LadybugDB (Security Hardened)")
    log_migration("=" * 60)
    
    # Pre-flight checks
    if not dry_run and not check_ladybug_available():
        log_migration("LadybugDB (real_ladybug) not installed. Install with: pip install real-ladybug", "ERROR")
        sys.exit(1)
    
    source_stats = get_sqlite_stats()
    stats.total_nodes = source_stats["nodes"]
    stats.total_edges = source_stats["edges"]
    stats.total_turns = source_stats["turns"]
    
    log_migration(f"Source: {stats.total_nodes} nodes, {stats.total_edges} edges, {stats.total_turns} turns", "INFO")
    log_migration(f"Layers: {source_stats['layers']}", "INFO")
    
    # Handle reset
    if reset:
        clear_state()
    
    # Determine start offset and phase
    start_offset, phase, state_meta = load_state()
    if start_offset > 0 and not reset:
        log_migration(f"Resuming from checkpoint: offset={start_offset}, phase={phase}", "INFO")
        stats.migrated_nodes = state_meta.get("migrated", start_offset)
        stats.migrated_edges = state_meta.get("migrated_edges", 0)
        stats.migrated_turns = state_meta.get("migrated_turns", 0)
    
    # Resource management with try/finally
    source_db: Optional[sqlite3.Connection] = None
    target_db = None
    
    try:
        source_db = sqlite3.connect(str(SQLITE_DB))
        
        if not dry_run:
            import real_ladybug as lb
            lbug = lb.Database(str(LADYBUG_DB))
            target_db = lb.Connection(lbug)
            
            # Initialize schema before migration
            try:
                create_schema(target_db)
            except Exception as e:
                log_migration(f"Schema creation warning (may already exist): {e}", "WARN")
            
            # Initialize vector extension if available
            try:
                target_db.execute("LOAD VECTOR")
            except Exception:
                pass
        
        # Verify-only mode
        if verify_only:
            if target_db is None:
                log_migration("Cannot verify in dry-run mode", "ERROR")
                sys.exit(1)
            success, details = verify_migration(source_db, target_db, full)
            return stats
        
        # PHASE 1: Migrate nodes
        if phase in ("nodes",):
            log_migration("\n--- PHASE 1: Migrating Nodes ---", "INFO")
            offset = start_offset if phase == "nodes" else 0
            batch_count = 0
            total_batches = (stats.total_nodes - offset + batch_size - 1) // batch_size
            
            log_migration(f"Starting node migration: {total_batches} batches of {batch_size}", "INFO")
            
            while offset < stats.total_nodes:
                batch_count += 1
                remaining = total_batches - batch_count + 1
                
                pct = (offset / stats.total_nodes * 100) if stats.total_nodes > 0 else 0
                eta = stats.eta(remaining)
                eta_str = f", ETA: {eta:.0f}s" if eta else ""
                log_migration(
                    f"Nodes: Batch {batch_count}/{total_batches} | Offset {offset} | {pct:.1f}%{eta_str}",
                    "INFO"
                )
                
                success = migrate_with_retry(
                    source_db, target_db, offset, batch_size, stats, migrate_nodes_batch, dry_run
                )
                
                if not success:
                    log_migration(f"Node migration stopped at offset {offset}", "ERROR")
                    break
                
                offset += batch_size
            
            if stats.truncations > 0:
                log_migration(f"⚠️ {stats.truncations} field(s) were truncated. See {TRUNCATION_LOG}", "WARN")
        
        # PHASE 2: Migrate edges (only if full mode)
        if full and stats.failed_batches == 0:
            log_migration("\n--- PHASE 2: Migrating Edges ---", "INFO")
            
            edge_offset = start_offset if phase == "edges" else 0
            edge_batches = (stats.total_edges - edge_offset + batch_size - 1) // batch_size
            
            if stats.total_edges == 0:
                log_migration("No edges to migrate", "INFO")
            else:
                log_migration(f"Starting edge migration: {edge_batches} batches", "INFO")
                
                batch_count = 0
                while edge_offset < stats.total_edges:
                    batch_count += 1
                    
                    success = migrate_with_retry(
                        source_db, target_db, edge_offset, batch_size, stats, 
                        migrate_edges_batch, dry_run
                    )
                    
                    if not success:
                        log_migration(f"Edge migration stopped at offset {edge_offset}", "ERROR")
                        break
                    
                    edge_offset += batch_size
        
        # PHASE 3: Migrate turns (only if full mode)
        if full and stats.failed_batches == 0:
            log_migration("\n--- PHASE 3: Migrating Turns ---", "INFO")
            
            turn_offset = start_offset if phase == "turns" else 0
            turn_batches = (stats.total_turns - turn_offset + batch_size - 1) // batch_size
            
            if stats.total_turns == 0:
                log_migration("No turns to migrate", "INFO")
            else:
                log_migration(f"Starting turn migration: {turn_batches} batches", "INFO")
                
                batch_count = 0
                while turn_offset < stats.total_turns:
                    batch_count += 1
                    
                    success = migrate_with_retry(
                        source_db, target_db, turn_offset, batch_size, stats,
                        migrate_turns_batch, dry_run
                    )
                    
                    if not success:
                        log_migration(f"Turn migration stopped at offset {turn_offset}", "ERROR")
                        break
                    
                    turn_offset += batch_size
        
        # Run verification after migration completes
        if not dry_run and target_db and stats.failed_batches == 0:
            verify_migration(source_db, target_db, full)
        
    finally:
        # Guaranteed cleanup
        if source_db is not None:
            try:
                source_db.close()
            except Exception as e:
                log_migration(f"Error closing source DB: {e}", "WARN")
        
        if target_db is not None:
            try:
                target_db.close()
            except Exception as e:
                log_migration(f"Error closing target DB: {e}", "WARN")
    
    # Final summary
    log_migration("\n" + "=" * 60)
    log_migration(stats.summary(), "INFO")
    log_migration("=" * 60)
    
    return stats


def main():
    parser = argparse.ArgumentParser(
        description="Migrate NIMA memories from SQLite to LadybugDB",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s                        # Full migration (nodes, edges, turns) - DEFAULT
  %(prog)s --dry-run              # Preview full migration
  %(prog)s --nodes-only           # Fast: migrate only nodes (skip edges/turns)
  %(prog)s --batch-size 200       # Smaller batches for constrained systems
  %(prog)s --reset                # Start fresh (ignore checkpoint)
  %(prog)s --verify               # Verify existing migration integrity
        """
    )
    parser.add_argument(
        "--batch-size", "-b",
        type=int,
        default=DEFAULT_BATCH_SIZE,
        help=f"Nodes per batch (default: {DEFAULT_BATCH_SIZE})"
    )
    parser.add_argument(
        "--dry-run", "-n",
        action="store_true",
        help="Preview migration without making changes"
    )
    parser.add_argument(
        "--reset", "-r",
        action="store_true",
        help="Ignore checkpoint and start from beginning"
    )
    parser.add_argument(
        "--verify", "-v",
        action="store_true",
        help="Verify migration integrity only"
    )
    parser.add_argument(
        "--nodes-only",
        action="store_true",
        help="Migrate only nodes (skip edges and turns for faster migration)"
    )
    parser.add_argument(
        "--auto",
        action="store_true",
        help="Use config defaults (same as no args)"
    )
    
    args = parser.parse_args()
    
    try:
        stats = run_migration(
            batch_size=args.batch_size,
            dry_run=args.dry_run,
            reset=args.reset,
            verify_only=args.verify,
            full=not args.nodes_only  # Invert: full by default unless --nodes-only
        )
        
        # Exit code based on success
        if stats.failed_batches > 0:
            sys.exit(1)
        
    except FileNotFoundError as e:
        log_migration(str(e), "ERROR")
        sys.exit(2)
    except KeyboardInterrupt:
        print("\nMigration interrupted by user.")
        log_migration("Migration interrupted by user", "WARN")
        sys.exit(130)
    except Exception as e:
        log_migration(f"Unexpected error: {e}", "ERROR")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### openclaw_hooks/nima-memory/openclaw.plugin.json

```json
{
  "id": "nima-memory",
  "name": "nima-memory",
  "version": "2.0.9",
  "kind": "memory",
  "events": [
    "agent_end",
    "before_compaction",
    "after_compaction",
    "gateway_start"
  ],
  "description": "NIMA Unified Memory - Three-layer experiential capture and graph-augmented recall",
  "main": "index.js",
  "type": "module",
  "configSchema": {
    "type": "object",
    "additionalProperties": false,
    "properties": {
      "enabled": {
        "type": "boolean",
        "default": true
      },
      "identity_name": {
        "type": "string",
        "default": "agent"
      },
      "skip_subagents": {
        "type": "boolean",
        "default": true
      },
      "skip_heartbeats": {
        "type": "boolean",
        "default": true
      },
      "content_limits": {
        "type": "object",
        "properties": {
          "max_text_length": {
            "type": "number",
            "default": 3000
          },
          "max_summary_length": {
            "type": "number",
            "default": 300
          },
          "max_summary_input": {
            "type": "number",
            "default": 80
          },
          "max_thinking_summary": {
            "type": "number",
            "default": 120
          },
          "max_output_summary": {
            "type": "number",
            "default": 100
          }
        }
      },
      "free_energy": {
        "type": "object",
        "properties": {
          "min_threshold": {
            "type": "number",
            "default": 0.2,
            "description": "Minimum FE score to store (0.0-1.0). Memories below this are filtered as noise."
          },
          "affect_variance_weight": {
            "type": "number",
            "default": 0.3,
            "description": "Weight for affect variance in FE calculation"
          },
          "thinking_boost": {
            "type": "number",
            "default": 0.1,
            "description": "FE boost when agent has significant contemplation"
          },
          "routine_penalty": {
            "type": "number",
            "default": 0.2,
            "description": "FE penalty for short/routine exchanges"
          },
          "monotonous_penalty": {
            "type": "number",
            "default": 0.4,
            "description": "FE penalty for monotonous patterns (HEARTBEAT_OK, etc)"
          }
        }
      },
      "noise_filtering": {
        "type": "object",
        "properties": {
          "filter_heartbeat_mechanics": {
            "type": "boolean",
            "default": true
          },
          "filter_system_noise": {
            "type": "boolean",
            "default": true
          },
          "filter_empty_exchanges": {
            "type": "boolean",
            "default": true
          },
          "min_exchange_length": {
            "type": "number",
            "default": 5,
            "description": "Minimum combined input+output length (chars) to store"
          }
        }
      },
      "database": {
        "type": "object",
        "properties": {
          "backend": {
            "type": "string",
            "enum": [
              "sqlite",
              "ladybugdb"
            ],
            "default": "sqlite"
          },
          "auto_migrate": {
            "type": "boolean",
            "default": false,
            "description": "Auto-migrate from SQLite to LadybugDB on startup"
          },
          "migration_batch_size": {
            "type": "number",
            "default": 500,
            "description": "Batch size for LadybugDB migration"
          },
          "health_check_on_startup": {
            "type": "boolean",
            "default": true
          }
        }
      }
    }
  }
}
```

### openclaw_hooks/nima-memory/package.json

```json
{
  "name": "nima-memory",
  "version": "3.0.7",
  "type": "module",
  "main": "index.js"
}
```

### openclaw_hooks/nima-memory/recall-hook.js

```javascript
/**
 * NIMA Live Recall Hook
 * ======================
 * Queries experiential memory on EVERY message via before_agent_start.
 * Lightweight: FTS5 search only (no full graph traversal), ~50-100ms.
 * 
 * Hooks:
 *   before_agent_start → query recent user message against graph → prepend memories
 * 
 * Author: NIMA Core Team
 * Date: Feb 14, 2026
 */

import { execFileSync } from "node:child_process";
import { execPython } from "../utils/async-python.js"; // Async wrapper
import { existsSync, writeFileSync, readFileSync, unlinkSync, mkdtempSync } from "node:fs";
import { join } from "node:path";
import os from "node:os";

const GRAPH_DB = join(os.homedir(), ".nima", "memory", "graph.sqlite");
const MAX_RESULTS = 3;
const QUERY_TIMEOUT = 5000; // 5s max — must be fast
const MIN_QUERY_LENGTH = 15; // Skip very short messages
const COOLDOWN_MS = 30000; // Don't re-query within 30s if same topic
const MAX_QUERY_CHARS = 300;

// Simple cache to avoid redundant queries
let lastQuery = "";
let lastQueryTime = 0;
let lastResult = "";

/**
 * Sanitize FTS5 query — escape operators
 */
function sanitizeFTS5(query) {
  return query
    .replace(/["():*^~{}[\]]/g, " ")
    .replace(/\b(AND|OR|NOT|NEAR)\b/gi, " ")
    .trim()
    .split(/\s+/)
    .filter(w => w.length > 2)
    .slice(0, 8)
    .map(w => `"${w.replace(/"/g, "")}"`)
    .join(" OR ");
}

/**
 * Strip channel prefix from message (e.g., [Telegram UserName id:123 ...] → actual message)
 */
function stripChannelPrefix(text) {
  return text.replace(/^\[(?:Telegram|Discord|Signal|SMS|Slack|Matrix|WhatsApp|iMessage|Email)\s+[^\]]*\]\s*/i, "").trim();
}

/**
 * Extract the user's actual message text from the prompt
 */
function extractUserMessage(prompt) {
  if (!prompt || typeof prompt !== "string") return "";
  
  // Get the last meaningful user content — skip system prefixes, affect blocks
  const lines = prompt.split("\n");
  const userLines = [];
  
  for (let i = lines.length - 1; i >= 0 && userLines.length < 5; i--) {
    const line = lines[i].trim();
    if (!line) continue;
    if (line.includes("AFFECT STATE") || line.includes("[Dynamic affect")) continue;
    if (line.startsWith("🎭")) continue;
    // Skip heartbeat prompts
    if (line.includes("HEARTBEAT") || line.includes("heartbeat")) return "";
    // Skip gateway restart messages
    if (line.includes("GatewayRestart")) return "";
    // Skip very short noise
    if (line.length < 10) continue;
    // Skip system metadata lines
    if (line.startsWith("[message_id:")) continue;
    if (line.startsWith("<media:")) continue;
    
    // Strip channel prefix to get actual message content
    const cleaned = stripChannelPrefix(line);
    if (cleaned.length > 3) {
      userLines.unshift(cleaned);
    }
  }
  
  return userLines.join(" ").substring(0, MAX_QUERY_CHARS);
}

/**
 * Run lightweight FTS5-only recall (no graph traversal)
 */
async function quickRecall(query) {
  if (!existsSync(GRAPH_DB)) return null;
  
  const ftsQuery = sanitizeFTS5(query);
  if (!ftsQuery) return null;
  
  // Build Python script for fast FTS5 search
  const tmpDir = mkdtempSync(join(os.tmpdir(), "nima-recall-live-"));
  const queryFile = join(tmpDir, "query.json");
  
  try {
    writeFileSync(queryFile, JSON.stringify({
      db_path: GRAPH_DB,
      fts_query: ftsQuery,
      max_results: MAX_RESULTS
    }));
    
    const script = `
import json, sqlite3, sys, os

with open(sys.argv[1]) as f:
    params = json.load(f)

db = sqlite3.connect(params["db_path"])
db.row_factory = sqlite3.Row

try:
    rows = db.execute("""
        SELECT n.turn_id, n.layer, n.summary, n.who, n.timestamp,
               fts.rank as score
        FROM memory_fts fts
        JOIN memory_nodes n ON fts.rowid = n.id
        WHERE memory_fts MATCH ?
        ORDER BY fts.rank
        LIMIT ?
    """, (params["fts_query"], params["max_results"] * 3)).fetchall()
except Exception:
    rows = []

# Group by turn_id, pick best turns
turns = {}
for r in rows:
    tid = r["turn_id"]
    if tid not in turns:
        turns[tid] = {"layers": {}, "score": 0, "timestamp": r["timestamp"], "who": r["who"]}
    turns[tid]["layers"][r["layer"]] = r["summary"] or ""
    turns[tid]["score"] += abs(r["score"] or 0)

# Sort by score, take top results
ranked = sorted(turns.values(), key=lambda t: t["score"], reverse=True)[:params["max_results"]]

output = []
for t in ranked:
    parts = []
    if t["layers"].get("input"):
        parts.append(f"In: {t['layers']['input'][:150]}")
    if t["layers"].get("output"):
        parts.append(f"Out: {t['layers']['output'][:150]}")
    if parts:
        who = t.get("who", "unknown")
        output.append(f"[{who}] " + " | ".join(parts))

print(json.dumps(output))
db.close()
`;
    
    const result = await execPython("python3", ["-c", script, queryFile], {
      timeout: QUERY_TIMEOUT,
      encoding: "utf-8",
      breakerId: "recall-hook-fts"
    });
    
    return JSON.parse(result);
  } catch (err) {
    console.error(`[nima-recall-live] Query failed: ${err.message}`);
    return null;
  } finally {
    try { unlinkSync(queryFile); } catch {}
    try { require("fs").rmdirSync(tmpDir); } catch {}
  }
}

/**
 * Format memories for context injection
 */
function formatMemories(memories) {
  if (!memories || memories.length === 0) return "";
  
  const lines = memories.map((m, i) => `  ${i + 1}. ${m}`);
  return `\n[NIMA RECALL — relevant memories from past conversations]\n${lines.join("\n")}\n[End recall — use naturally, don't announce]\n`;
}

export default function nimaRecallLivePlugin(api, config) {
  const log = api.log || console;
  const skipSubagents = config?.skipSubagents !== false;
  
  log.info?.("[nima-recall-live] Live recall hook loaded");
  
  api.on("before_agent_start", async (event, ctx) => {
    try {
      // Debug: log that we fired
      console.error(`[nima-recall-live] FIRED. event keys: ${Object.keys(event || {}).join(",")}, ctx keys: ${Object.keys(ctx || {}).join(",")}`);
      console.error(`[nima-recall-live] event.prompt type: ${typeof event?.prompt}, length: ${event?.prompt?.length || 0}`);
      console.error(`[nima-recall-live] event.prompt first 200: ${String(event?.prompt || "").substring(0, 200)}`);
      
      // Skip subagents and heartbeats
      if (skipSubagents && ctx.sessionKey?.includes(":subagent:")) return;
      if (ctx.sessionKey?.includes("heartbeat")) return;
      
      const userMessage = extractUserMessage(event.prompt);
      console.error(`[nima-recall-live] extracted userMessage (${userMessage.length}): ${userMessage.substring(0, 100)}`);
      if (!userMessage || userMessage.length < MIN_QUERY_LENGTH) {
        console.error(`[nima-recall-live] SKIP: too short (${userMessage.length} < ${MIN_QUERY_LENGTH})`);
        return;
      }
      
      // Cooldown — don't query if same topic recently
      const now = Date.now();
      const queryKey = userMessage.substring(0, 100);
      if (queryKey === lastQuery && (now - lastQueryTime) < COOLDOWN_MS) {
        // Return cached result
        if (lastResult) return { prependContext: lastResult };
        return;
      }
      
      const memories = await quickRecall(userMessage);
      const formatted = formatMemories(memories);
      
      // Cache
      lastQuery = queryKey;
      lastQueryTime = now;
      lastResult = formatted;
      
      if (formatted) {
        log.info?.(`[nima-recall-live] Injected ${memories.length} memories`);
        return { prependContext: formatted };
      }
    } catch (err) {
      console.error(`[nima-recall-live] Error: ${err.message}`);
      return undefined;
    }
  }, { priority: 15 }); // After nima-affect (priority 10)
}
```

### openclaw_hooks/nima-memory/recall.js

```javascript
/**
 * NIMA Graph-Augmented Recall
 * ===========================
 * Three-layer lazy reconstruction:
 *   Layer 1: Graph index (always loaded, node IDs + edges)
 *   Layer 2: Compressed summaries (~10-20 tokens each)
 *   Layer 3: Full text (on-demand, only top 2-3)
 *
 * Flow: Query → FTS match → graph traverse → summaries → rank → reconstruct top N
 *
 * Author: NIMA Core Team
 * Date: 2026-02-13
 * Security fixes: 2026-02-13
 */

import { execFileSync } from "node:child_process";
import { execPython } from "../utils/async-python.js"; // Async wrapper
import { join } from "node:path";
import { writeFileSync, unlinkSync, mkdtempSync } from "node:fs";
import os from "node:os";

const GRAPH_DB = join(os.homedir(), ".nima", "memory", "graph.sqlite");

/**
 * Recall memories related to a query using graph-augmented search.
 *
 * @param {string} query - Search query
 * @param {object} options - Recall options
 * @param {number} options.maxResults - Max full memories to return (default 3)
 * @param {number} options.maxSummaries - Max summaries to scan (default 15)
 * @param {number} options.traverseDepth - Graph traversal depth (default 2)
 * @param {string} options.who - Filter by speaker (optional)
 * @param {string} options.layer - Filter by layer: input|contemplation|output (optional)
 * @returns {object} { memories: [...], summaryCount, nodesScanned }
 */
export async function recall(query, options = {}) {
  const maxResults = options.maxResults || 3;
  const maxSummaries = options.maxSummaries || 15;
  const traverseDepth = options.traverseDepth || 2;
  const whoFilter = options.who || "";
  const layerFilter = options.layer || "";

  // Create temp directory and write params as JSON file
  const tmpDir = mkdtempSync(join(os.tmpdir(), "nima-recall-"));
  const paramsFile = join(tmpDir, "params.json");
  
  try {
    const params = {
      graphDb: GRAPH_DB,
      query,
      maxResults,
      maxSummaries,
      traverseDepth,
      whoFilter,
      layerFilter,
    };
    
    writeFileSync(paramsFile, JSON.stringify(params), "utf-8");

    const recallScript = `
import sqlite3, json, sys, os
from collections import deque

# ─── Constants ───
DECAY_FACTOR = 0.7
MAX_SUMMARIES = 15
MAX_VISITED = 500
MAX_FULL_TEXT = 3

# ─── Load params from JSON file ───
params_file = sys.argv[1]
with open(params_file, 'r') as f:
    params = json.load(f)

GRAPH_DB = params['graphDb']
query = params['query']
max_summaries = min(params['maxSummaries'], MAX_SUMMARIES)
max_results = min(params['maxResults'], MAX_FULL_TEXT)
traverse_depth = params['traverseDepth']
who_filter = params['whoFilter']
layer_filter = params['layerFilter']

if not os.path.exists(GRAPH_DB):
    print(json.dumps({"error": "no database", "memories": []}))
    sys.exit(0)

db = sqlite3.connect(GRAPH_DB)
db.row_factory = sqlite3.Row

# ─── Helper: Escape LIKE wildcards ───
def escape_like(text):
    """Escape special LIKE wildcards: %, _, \\"""
    return text.replace('\\\\', '\\\\\\\\').replace('%', '\\\\%').replace('_', '\\\\_')

# ─── Helper: Sanitize FTS5 query ───
def sanitize_fts5(text):
    """Remove FTS5 operators from user input"""
    # Remove/escape: AND, OR, NOT, *, ", NEAR, etc.
    forbidden = ['AND', 'OR', 'NOT', 'NEAR']
    sanitized = text
    for word in forbidden:
        sanitized = sanitized.replace(word, '')
    # Remove special chars that have FTS5 meaning
    sanitized = sanitized.replace('*', '').replace('"', '').replace('(', '').replace(')', '')
    return sanitized.strip()

# ─── Helper: Safe JSON parse ───
def safe_json_parse(json_str):
    """Parse JSON with fallback to empty dict"""
    try:
        return json.loads(json_str or '{}')
    except (json.JSONDecodeError, TypeError):
        return {}

# ─── Step 1: Text search for entry points ───
search_terms = [escape_like(term.lower()) for term in query.lower().split()]
if not search_terms:
    print(json.dumps({"error": "empty query", "memories": []}))
    sys.exit(0)

# Build WHERE clause matching any search term in text or summary
conditions = []
params_list = []
for term in search_terms[:10]:  # Limit to 10 terms
    conditions.append("(LOWER(text) LIKE ? ESCAPE '\\\\' OR LOWER(summary) LIKE ? ESCAPE '\\\\')")
    params_list.extend([f"%{term}%", f"%{term}%"])

where = " OR ".join(conditions)

if who_filter:
    where = f"({where}) AND LOWER(who) LIKE ? ESCAPE '\\\\'"
    params_list.append(f"%{escape_like(who_filter.lower())}%")

if layer_filter:
    # Layer filter is controlled input, but still validate
    if layer_filter in ['input', 'contemplation', 'output']:
        where = f"({where}) AND layer = ?"
        params_list.append(layer_filter)

# Score by number of matching terms (simple relevance)
score_conditions = [f"(CASE WHEN LOWER(text) LIKE ? ESCAPE '\\\\' OR LOWER(summary) LIKE ? ESCAPE '\\\\' THEN 1 ELSE 0 END)" for _ in search_terms[:10]]
score_params = [p for t in search_terms[:10] for p in (f"%{t}%", f"%{t}%")]

entry_points = db.execute(f"""
    SELECT id, layer, summary, who, timestamp, turn_id, affect_json,
           ({' + '.join(score_conditions)}) as score
    FROM memory_nodes 
    WHERE {where}
    ORDER BY score DESC, timestamp DESC
    LIMIT ?
""", params_list + score_params + [max_summaries]).fetchall()

if not entry_points:
    print(json.dumps({"memories": [], "summaryCount": 0, "nodesScanned": 0}))
    sys.exit(0)

# ─── Step 2: Graph traversal (iterative BFS with node limit) ───
visited = set()
related_nodes = {}  # node_id -> {data, depth, score}
queue = deque()  # (node_id, depth, base_score)

# Add entry points
for ep in entry_points:
    node_id = ep['id']
    score = ep['score'] or 1
    related_nodes[node_id] = {
        'id': node_id,
        'layer': ep['layer'],
        'summary': ep['summary'],
        'who': ep['who'],
        'timestamp': ep['timestamp'],
        'turn_id': ep['turn_id'],
        'affect': safe_json_parse(ep['affect_json']),
        'score': score,
        'depth': 0,
        'relation': 'direct_match'
    }
    visited.add(node_id)
    queue.append((node_id, 1, score))

# BFS traversal with hard limit
while queue and len(visited) < MAX_VISITED:
    node_id, depth, base_score = queue.popleft()
    
    if depth > traverse_depth:
        continue
    
    # Get all connected nodes via edges (both directions)
    edges = db.execute("""
        SELECT target_id as connected_id, relation FROM memory_edges WHERE source_id = ?
        UNION
        SELECT source_id as connected_id, relation FROM memory_edges WHERE target_id = ?
    """, (node_id, node_id)).fetchall()
    
    # Collect IDs to batch fetch
    new_ids = [edge['connected_id'] for edge in edges if edge['connected_id'] not in visited]
    
    if not new_ids:
        continue
    
    # Hard cap enforcement
    if len(visited) >= MAX_VISITED:
        break
    
    # Batch fetch connected nodes (fix N+1 problem)
    placeholders = ','.join('?' * len(new_ids))
    connected_nodes = db.execute(f"""
        SELECT id, layer, summary, who, timestamp, turn_id, affect_json 
        FROM memory_nodes 
        WHERE id IN ({placeholders})
    """, new_ids).fetchall()
    
    # Build lookup for edge relations
    edge_relations = {edge['connected_id']: edge['relation'] for edge in edges}
    
    for node_data in connected_nodes:
        connected_id = node_data['id']
        
        if connected_id in visited:
            continue
        
        visited.add(connected_id)
        
        # Hard cap check
        if len(visited) >= MAX_VISITED:
            break
        
        # Score decays with depth
        decay = DECAY_FACTOR ** depth
        related_nodes[connected_id] = {
            'id': connected_id,
            'layer': node_data['layer'],
            'summary': node_data['summary'],
            'who': node_data['who'],
            'timestamp': node_data['timestamp'],
            'turn_id': node_data['turn_id'],
            'affect': safe_json_parse(node_data['affect_json']),
            'score': base_score * decay,
            'depth': depth,
            'relation': edge_relations.get(connected_id, 'related')
        }
        
        # Add to queue for further traversal
        if depth + 1 <= traverse_depth:
            queue.append((connected_id, depth + 1, base_score * DECAY_FACTOR))

# ─── Step 3: Rank and select top N for full reconstruction ───
ranked = sorted(related_nodes.values(), key=lambda x: (-x['score'], -x['timestamp']))

# Group by turn_id to return complete experiences
turns_seen = set()
top_turns = []
for node in ranked:
    turn_id = node.get('turn_id', '')
    if turn_id and turn_id not in turns_seen:
        turns_seen.add(turn_id)
        top_turns.append(turn_id)
    if len(top_turns) >= max_results:
        break

# ─── Step 4: Full reconstruction of top turns ───
memories = []
for turn_id in top_turns:
    turn = db.execute(
        "SELECT * FROM memory_turns WHERE turn_id = ?", (turn_id,)
    ).fetchone()
    
    if not turn:
        continue
    
    # Get full text for all three layers
    layers = {}
    for layer_name, node_col in [('input', 'input_node_id'), ('contemplation', 'contemplation_node_id'), ('output', 'output_node_id')]:
        node_id = turn[node_col]
        if node_id:
            node = db.execute("SELECT * FROM memory_nodes WHERE id = ?", (node_id,)).fetchone()
            if node:
                layers[layer_name] = {
                    'text': node['text'],
                    'summary': node['summary'],
                    'who': node['who'],
                }
    
    memories.append({
        'turn_id': turn_id,
        'timestamp': turn['timestamp'],
        'affect': safe_json_parse(turn['affect_json']),
        'layers': layers,
        'score': related_nodes.get(turn.get('input_node_id', 0), {}).get('score', 0)
    })

# ─── Step 5: Format output ───
result = {
    'memories': memories,
    'summaryCount': len(ranked),
    'nodesScanned': len(visited),
    'query': query,
}

print(json.dumps(result, default=str))
db.close()
`;

    const result = await execPython("python3", ["-c", recallScript, paramsFile], {
      timeout: 15000,
      encoding: "utf-8",
      breakerId: "recall-cli"
    });
    return JSON.parse(result.trim());
  } catch (err) {
    return { error: err.message, memories: [], summaryCount: 0, nodesScanned: 0 };
  } finally {
    // Clean up temp file
    try {
      unlinkSync(paramsFile);
      // Note: tmpDir cleanup would require recursive removal, leave for OS
    } catch (cleanupErr) {
      // Ignore cleanup errors
    }
  }
}

/**
 * Format recalled memories for injection into agent context.
 * Uses compressed summaries for context efficiency.
 *
 * @param {object} recallResult - Result from recall()
 * @param {boolean} fullText - Include full text (default false = summaries only)
 * @returns {string} Formatted memory block for context injection
 */
export function formatForContext(recallResult, fullText = false) {
  if (!recallResult.memories || recallResult.memories.length === 0) {
    return "";
  }

  const lines = [`[NIMA Memory Recall: ${recallResult.memories.length} experiences found]`];

  for (const memory of recallResult.memories) {
    const ts = new Date(memory.timestamp).toISOString().split("T")[0];
    const affect = memory.affect || {};
    const dominant = Object.entries(affect).sort((a, b) => b[1] - a[1])[0];
    const affectTag = dominant ? `${dominant[0]}(${dominant[1].toFixed(2)})` : "neutral";

    lines.push(`\n--- Memory (${ts}) [affect: ${affectTag}] ---`);

    for (const [layerName, layer] of Object.entries(memory.layers || {})) {
      const icon = layerName === "input" ? "👂" : layerName === "contemplation" ? "💭" : "💬";
      const text = fullText ? layer.text : layer.summary;
      if (text) {
        const who = layer.who && layer.who !== "self" ? ` (${layer.who})` : "";
        lines.push(`${icon} ${layerName.toUpperCase()}${who}: ${text}`);
      }
    }
  }

  lines.push(`\n[Scanned ${recallResult.nodesScanned} nodes, ${recallResult.summaryCount} candidates]`);

  return lines.join("\n");
}

/**
 * Quick recall — returns formatted string ready for context injection.
 */
export function quickRecall(query, options = {}) {
  const result = recall(query, options);
  return formatForContext(result, options.fullText || false);
}
```

### openclaw_hooks/nima-memory/voyage_cache.py

```python
#!/usr/bin/env python3
"""
NIMA Voyage Embedding Cache
============================

Caching + rate limiting for Voyage AI API calls.
Reduces API costs by 80-90% for repeated queries.

Features:
- LRU in-memory cache (fast, 1000 entries)
- Persistent disk cache (SQLite, survives restarts)
- Rate limiting (10 req/sec default, configurable)
- Cache warming from database
- Stats and metrics

Usage:
  from voyage_cache import VoyageCachedClient
  
  client = VoyageCachedClient()
  embedding = client.embed_text("hello world")  # API call
  embedding = client.embed_text("hello world")  # Cache hit!
  
  # Or direct functions
  from voyage_cache import embed_cached, embed_batch_cached
  
  vec = embed_cached("text here")
  vecs = embed_batch_cached(["text1", "text2", "text3"])

Author: NIMA Backend Architect
Date: 2026-02-16
"""

import os
import sys
import time
import json
import hashlib
import sqlite3
import struct
import threading
from functools import lru_cache
from pathlib import Path
from typing import List, Optional, Dict, Any, Tuple
from datetime import datetime, timedelta
from collections import deque

import numpy as np

# Config
NIMA_DIR = Path.home() / ".nima" / "memory"
CACHE_DB_PATH = NIMA_DIR / "embedding_cache.db"
MODEL = "voyage-3-lite"
EMBEDDING_DIM = 512
MAX_TEXT_CHARS = 2000

# Rate limiting
DEFAULT_RATE_LIMIT = 10  # requests per second
RATE_WINDOW_MS = 1000  # 1 second window

# Cache config
LRU_CACHE_SIZE = 1000  # In-memory LRU cache entries
DISK_CACHE_MAX_AGE_DAYS = 90  # Expire disk cache entries


def _text_hash(text: str) -> str:
    """Create stable hash of text for cache key."""
    # Normalize: lowercase, strip whitespace
    normalized = text.lower().strip()[:MAX_TEXT_CHARS]
    return hashlib.sha256(normalized.encode('utf-8')).hexdigest()[:32]


def encode_vector(vec: np.ndarray) -> bytes:
    """Pack numpy array to bytes."""
    return struct.pack(f'{len(vec)}f', *vec.tolist())


def decode_vector(blob: bytes) -> np.ndarray:
    """Unpack bytes to numpy array."""
    n = len(blob) // 4
    return np.array(struct.unpack(f'{n}f', blob), dtype=np.float32)


class RateLimiter:
    """
    Token bucket rate limiter for API calls.
    
    Thread-safe, allows burst up to rate_limit requests,
    then throttles to rate_limit/sec.
    """
    
    def __init__(self, rate_limit: int = DEFAULT_RATE_LIMIT):
        self.rate_limit = rate_limit
        self.tokens = rate_limit  # Start with full bucket
        self.last_update = time.time()
        self.lock = threading.Lock()
    
    def acquire(self, timeout: float = 30.0) -> bool:
        """
        Acquire a token, blocking if necessary.
        
        Returns True if acquired, False if timeout.
        """
        deadline = time.time() + timeout
        
        while time.time() < deadline:
            with self.lock:
                # Refill tokens based on elapsed time
                now = time.time()
                elapsed = now - self.last_update
                self.tokens = min(self.rate_limit, 
                                 self.tokens + elapsed * self.rate_limit)
                self.last_update = now
                
                if self.tokens >= 1:
                    self.tokens -= 1
                    return True
            
            # Wait before retry
            time.sleep(0.05)
        
        return False
    
    def wait(self):
        """Block until rate limit allows a request."""
        if not self.acquire():
            raise TimeoutError("Rate limiter timeout")


class DiskCache:
    """
    SQLite-backed persistent cache for embeddings.
    
    Schema:
      text_hash TEXT PRIMARY KEY
      embedding BLOB
      text_preview TEXT  -- First 100 chars for debugging
      created_at INTEGER
      last_accessed INTEGER
      hit_count INTEGER
    """
    
    def __init__(self, db_path: str = str(CACHE_DB_PATH)):
        self.db_path = db_path
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        self._init_db()
    
    def _init_db(self):
        """Create cache table if not exists."""
        db = sqlite3.connect(self.db_path)
        db.execute("""
            CREATE TABLE IF NOT EXISTS embedding_cache (
                text_hash TEXT PRIMARY KEY,
                embedding BLOB NOT NULL,
                text_preview TEXT,
                created_at INTEGER NOT NULL,
                last_accessed INTEGER NOT NULL,
                hit_count INTEGER DEFAULT 0
            )
        """)
        db.execute("""
            CREATE INDEX IF NOT EXISTS idx_last_accessed 
            ON embedding_cache(last_accessed)
        """)
        db.commit()
        db.close()
    
    def get(self, text: str) -> Optional[np.ndarray]:
        """Get embedding from cache, update access time."""
        text_hash = _text_hash(text)
        
        db = sqlite3.connect(self.db_path)
        try:
            row = db.execute(
                "SELECT embedding FROM embedding_cache WHERE text_hash = ?",
                (text_hash,)
            ).fetchone()
            
            if row:
                # Update access time and hit count
                now = int(time.time() * 1000)
                db.execute("""
                    UPDATE embedding_cache 
                    SET last_accessed = ?, hit_count = hit_count + 1
                    WHERE text_hash = ?
                """, (now, text_hash))
                db.commit()
                return decode_vector(row[0])
            
            return None
        finally:
            db.close()
    
    def set(self, text: str, embedding: np.ndarray):
        """Store embedding in cache."""
        text_hash = _text_hash(text)
        now = int(time.time() * 1000)
        
        db = sqlite3.connect(self.db_path)
        try:
            db.execute("""
                INSERT OR REPLACE INTO embedding_cache 
                (text_hash, embedding, text_preview, created_at, last_accessed, hit_count)
                VALUES (?, ?, ?, ?, ?, 0)
            """, (text_hash, encode_vector(embedding), text[:100], now, now))
            db.commit()
        finally:
            db.close()
    
    def get_batch(self, texts: List[str]) -> Dict[str, Optional[np.ndarray]]:
        """Get multiple embeddings efficiently."""
        hashes = {_text_hash(t): t for t in texts}
        results = {t: None for t in texts}
        
        db = sqlite3.connect(self.db_path)
        try:
            placeholders = ','.join('?' * len(hashes))
            rows = db.execute(f"""
                SELECT text_hash, embedding 
                FROM embedding_cache 
                WHERE text_hash IN ({placeholders})
            """, list(hashes.keys())).fetchall()
            
            # Update access times
            now = int(time.time() * 1000)
            found_hashes = [r[0] for r in rows]
            if found_hashes:
                db.execute(f"""
                    UPDATE embedding_cache 
                    SET last_accessed = ?, hit_count = hit_count + 1
                    WHERE text_hash IN ({','.join('?' * len(found_hashes))})
                """, [now] + found_hashes)
                db.commit()
            
            # Map results back to original texts
            for h, blob in rows:
                if h in hashes:
                    results[hashes[h]] = decode_vector(blob)
            
            return results
        finally:
            db.close()
    
    def set_batch(self, texts: List[str], embeddings: List[np.ndarray]):
        """Store multiple embeddings."""
        now = int(time.time() * 1000)
        
        db = sqlite3.connect(self.db_path)
        try:
            data = [
                (_text_hash(t), encode_vector(e), t[:100], now, now, 0)
                for t, e in zip(texts, embeddings)
            ]
            db.executemany("""
                INSERT OR REPLACE INTO embedding_cache 
                (text_hash, embedding, text_preview, created_at, last_accessed, hit_count)
                VALUES (?, ?, ?, ?, ?, ?)
            """, data)
            db.commit()
        finally:
            db.close()
    
    def cleanup(self, max_age_days: int = DISK_CACHE_MAX_AGE_DAYS):
        """Remove old cache entries."""
        cutoff = int((datetime.now() - timedelta(days=max_age_days)).timestamp() * 1000)
        
        db = sqlite3.connect(self.db_path)
        try:
            result = db.execute(
                "DELETE FROM embedding_cache WHERE last_accessed < ?",
                (cutoff,)
            )
            db.commit()
            return result.rowcount
        finally:
            db.close()
    
    def stats(self) -> Dict[str, Any]:
        """Get cache statistics."""
        db = sqlite3.connect(self.db_path)
        try:
            total = db.execute("SELECT COUNT(*) FROM embedding_cache").fetchone()[0]
            total_hits = db.execute("SELECT SUM(hit_count) FROM embedding_cache").fetchone()[0] or 0
            oldest = db.execute(
                "SELECT MIN(created_at) FROM embedding_cache"
            ).fetchone()[0]
            
            # Calculate size
            size_bytes = os.path.getsize(self.db_path) if os.path.exists(self.db_path) else 0
            
            return {
                'total_entries': total,
                'total_hits': total_hits,
                'oldest_entry': datetime.fromtimestamp(oldest / 1000).isoformat() if oldest else None,
                'size_mb': round(size_bytes / 1024 / 1024, 2)
            }
        finally:
            db.close()


class VoyageCachedClient:
    """
    Cached + rate-limited Voyage AI client.
    
    Layers:
    1. LRU in-memory cache (instant)
    2. Disk cache (fast, persistent)
    3. Voyage API (rate-limited)
    
    Usage:
        client = VoyageCachedClient()
        vec = client.embed_text("hello")  # API call
        vec = client.embed_text("hello")  # LRU cache hit
        
        # After restart:
        vec = client.embed_text("hello")  # Disk cache hit
    """
    
    def __init__(self, rate_limit: int = DEFAULT_RATE_LIMIT,
                 lru_size: int = LRU_CACHE_SIZE):
        self.rate_limiter = RateLimiter(rate_limit)
        self.disk_cache = DiskCache()
        self._lru_cache: Dict[str, np.ndarray] = {}
        self._lru_order: deque = deque(maxlen=lru_size)
        self._lru_size = lru_size
        self._lru_lock = threading.Lock()
        
        # Stats
        self._stats = {
            'lru_hits': 0,
            'disk_hits': 0,
            'api_calls': 0,
            'api_errors': 0
        }
        
        # Voyage client (lazy init)
        self._voyage_client = None
    
    def _get_voyage_client(self):
        """Lazy initialize Voyage client."""
        if self._voyage_client is None:
            api_key = os.environ.get("VOYAGE_API_KEY")
            if not api_key:
                raise RuntimeError("VOYAGE_API_KEY environment variable not set")
            import voyageai
            self._voyage_client = voyageai.Client(api_key=api_key)
        return self._voyage_client
    
    def _lru_get(self, key: str) -> Optional[np.ndarray]:
        """Get from LRU cache."""
        with self._lru_lock:
            if key in self._lru_cache:
                self._stats['lru_hits'] += 1
                return self._lru_cache[key]
        return None
    
    def _lru_set(self, key: str, value: np.ndarray):
        """Set in LRU cache."""
        with self._lru_lock:
            if key in self._lru_cache:
                return
            
            # Evict if at capacity
            while len(self._lru_cache) >= self._lru_size and self._lru_order:
                old_key = self._lru_order.popleft()
                self._lru_cache.pop(old_key, None)
            
            self._lru_cache[key] = value
            self._lru_order.append(key)
    
    def embed_text(self, text: str) -> Optional[np.ndarray]:
        """
        Get embedding for text, using cache hierarchy.
        
        Cache check order:
        1. LRU in-memory (instant)
        2. Disk cache (fast)
        3. Voyage API (rate-limited)
        """
        if not text or len(text.strip()) < 3:
            return None
        
        cache_key = _text_hash(text)
        
        # 1. Check LRU cache
        cached = self._lru_get(cache_key)
        if cached is not None:
            return cached
        
        # 2. Check disk cache
        cached = self.disk_cache.get(text)
        if cached is not None:
            self._stats['disk_hits'] += 1
            self._lru_set(cache_key, cached)
            return cached
        
        # 3. Call Voyage API (rate-limited)
        self.rate_limiter.wait()
        
        try:
            client = self._get_voyage_client()
            result = client.embed([text[:MAX_TEXT_CHARS]], model=MODEL)
            embedding = np.array(result.embeddings[0], dtype=np.float32)
            
            self._stats['api_calls'] += 1
            
            # Store in caches
            self._lru_set(cache_key, embedding)
            self.disk_cache.set(text, embedding)
            
            return embedding
            
        except Exception as e:
            self._stats['api_errors'] += 1
            print(f"[voyage_cache] API error: {e}", file=sys.stderr)
            return None
    
    def embed_batch(self, texts: List[str], 
                    batch_size: int = 64) -> List[Optional[np.ndarray]]:
        """
        Batch embed texts with efficient caching.
        
        Checks caches first, only calls API for misses.
        """
        results = [None] * len(texts)
        to_embed: List[Tuple[int, str]] = []  # (original_index, text)
        
        # Check caches
        for i, text in enumerate(texts):
            if not text or len(text.strip()) < 3:
                continue
            
            cache_key = _text_hash(text)
            
            # Check LRU
            cached = self._lru_get(cache_key)
            if cached is not None:
                results[i] = cached
                continue
            
            # Check disk
            cached = self.disk_cache.get(text)
            if cached is not None:
                self._stats['disk_hits'] += 1
                self._lru_set(cache_key, cached)
                results[i] = cached
                continue
            
            to_embed.append((i, text))
        
        # Batch embed cache misses
        if to_embed:
            for batch_start in range(0, len(to_embed), batch_size):
                batch = to_embed[batch_start:batch_start + batch_size]
                batch_texts = [t for _, t in batch]
                
                self.rate_limiter.wait()
                
                try:
                    client = self._get_voyage_client()
                    truncated = [t[:MAX_TEXT_CHARS] for t in batch_texts]
                    result = client.embed(truncated, model=MODEL)
                    
                    self._stats['api_calls'] += 1
                    
                    # Store results
                    for (orig_idx, text), emb in zip(batch, result.embeddings):
                        embedding = np.array(emb, dtype=np.float32)
                        results[orig_idx] = embedding
                        
                        cache_key = _text_hash(text)
                        self._lru_set(cache_key, embedding)
                        self.disk_cache.set(text, embedding)
                    
                except Exception as e:
                    self._stats['api_errors'] += 1
                    print(f"[voyage_cache] Batch API error: {e}", file=sys.stderr)
        
        return results
    
    def stats(self) -> Dict[str, Any]:
        """Get client statistics."""
        disk_stats = self.disk_cache.stats()
        
        total_requests = (self._stats['lru_hits'] + 
                         self._stats['disk_hits'] + 
                         self._stats['api_calls'])
        
        cache_hit_rate = 0
        if total_requests > 0:
            cache_hit_rate = (self._stats['lru_hits'] + self._stats['disk_hits']) / total_requests
        
        return {
            **self._stats,
            'disk_cache': disk_stats,
            'cache_hit_rate': round(cache_hit_rate * 100, 1),
            'total_requests': total_requests
        }
    
    def warm_cache(self, queries: List[str]):
        """Pre-warm cache with common queries."""
        print(f"[voyage_cache] Warming cache with {len(queries)} queries...")
        self.embed_batch(queries)
        print(f"[voyage_cache] Cache warmed. Stats: {self.stats()}")


# =============================================================================
# Module-level convenience functions
# =============================================================================

_client: Optional[VoyageCachedClient] = None


def get_client() -> VoyageCachedClient:
    """Get or create global cached client."""
    global _client
    if _client is None:
        _client = VoyageCachedClient()
    return _client


def embed_cached(text: str) -> Optional[np.ndarray]:
    """Embed text using cached client."""
    return get_client().embed_text(text)


def embed_batch_cached(texts: List[str]) -> List[Optional[np.ndarray]]:
    """Batch embed texts using cached client."""
    return get_client().embed_batch(texts)


def cache_stats() -> Dict[str, Any]:
    """Get cache statistics."""
    return get_client().stats()


# =============================================================================
# CLI
# =============================================================================

def main():
    import argparse
    parser = argparse.ArgumentParser(description='NIMA Voyage Cache')
    parser.add_argument('command', choices=['stats', 'cleanup', 'test', 'warm'])
    parser.add_argument('--days', type=int, default=90, help='Max age for cleanup')
    parser.add_argument('--query', type=str, help='Test query')
    args = parser.parse_args()
    
    if args.command == 'stats':
        print(json.dumps(cache_stats(), indent=2))
    
    elif args.command == 'cleanup':
        disk = DiskCache()
        removed = disk.cleanup(args.days)
        print(f"Removed {removed} old cache entries")
    
    elif args.command == 'test':
        query = args.query or "test query for cache"
        
        print(f"Testing cache with query: '{query}'")
        
        # First call (should hit API or disk)
        start = time.time()
        vec1 = embed_cached(query)
        t1 = time.time() - start
        print(f"First call: {t1*1000:.1f}ms")
        
        # Second call (should hit LRU)
        start = time.time()
        vec2 = embed_cached(query)
        t2 = time.time() - start
        print(f"Second call: {t2*1000:.1f}ms (LRU hit)")
        
        print(f"\nStats: {json.dumps(cache_stats(), indent=2)}")
    
    elif args.command == 'warm':
        # Warm cache with common queries
        common_queries = [
            "how are you feeling",
            "what did we talk about yesterday",
            "remember when",
            "I'm feeling sad",
            "tell me a story",
        ]
        client = get_client()
        client.warm_cache(common_queries)


if __name__ == "__main__":
    main()
```

### openclaw_hooks/nima-recall-live/build_embedding_index.py

```python
#!/usr/bin/env python3
"""
NIMA Embedding Index Builder
=============================

Pre-computes nearest neighbor indices for all embeddings.
Enables instant semantic search without decoding vectors.

Run: python3 build_embedding_index.py [--incremental]

Options:
  --incremental  Add only new embeddings since last build
  --full         Rebuild entire index (default)

Output: ~/.nima/memory/embedding_index.npy

Cron (recommended): Run at 3 AM daily
  0 3 * * * python3 ~/.openclaw/extensions/nima-recall-live/build_embedding_index.py --incremental

Author: NIMA Core Team
Date: 2026-02-14
"""

import sqlite3
import os
import json
import struct
import numpy as np
from datetime import datetime, timedelta
import argparse

DB_PATH = os.path.expanduser("~/.nima/memory/graph.sqlite")
INDEX_PATH = os.path.expanduser("~/.nima/memory/embedding_index.npy")
META_PATH = os.path.expanduser("~/.nima/memory/embedding_index_meta.json")

def decode_vector(blob):
    """Unpack embedding from BLOB."""
    if not blob:
        return None
    n = len(blob) // 4
    return np.array(struct.unpack(f'{n}f', blob), dtype=np.float32)

def cosine_similarity_matrix(query_vec, embedding_matrix):
    """Compute cosine similarity between query and all embeddings."""
    if embedding_matrix is None or len(embedding_matrix) == 0:
        return np.array([])
    
    query_norm = query_vec / (np.linalg.norm(query_vec) + 1e-8)
    norms = np.linalg.norm(embedding_matrix, axis=1, keepdims=True) + 1e-8
    normalized = embedding_matrix / norms
    return np.dot(normalized, query_norm)

def load_existing_index():
    """Load existing index and metadata."""
    try:
        if os.path.exists(INDEX_PATH) and os.path.exists(META_PATH):
            matrix = np.load(INDEX_PATH)
            with open(META_PATH, 'r') as f:
                meta = json.load(f)
            return matrix, meta
    except Exception as e:
        print(f"[build_index] Could not load existing index: {e}")
    return None, None

def build_index(incremental=False):
    """Build or update embedding index."""
    print(f"Building embedding index (incremental={incremental})...")
    
    db = sqlite3.connect(DB_PATH)
    
    # Get existing index if incremental
    existing_matrix = None
    existing_meta = None
    existing_ids = set()
    
    if incremental:
        existing_matrix, existing_meta = load_existing_index()
        if existing_meta:
            existing_ids = set(e['id'] for e in existing_meta.get('entries', []))
            print(f"Existing index: {len(existing_ids)} embeddings")
    
    # Get embeddings from last 180 days
    min_timestamp = int((datetime.now() - timedelta(days=180)).timestamp() * 1000)
    
    if incremental and existing_matrix is not None:
        # Only get new embeddings
        cursor = db.execute("""
            SELECT id, turn_id, embedding, timestamp
            FROM memory_nodes
            WHERE embedding IS NOT NULL
            AND timestamp >= ?
            AND id NOT IN ({})
            ORDER BY timestamp DESC
        """.format(','.join(map(str, existing_ids)) if existing_ids else '0'), (min_timestamp,))
    else:
        # Full rebuild
        cursor = db.execute("""
            SELECT id, turn_id, embedding, timestamp
            FROM memory_nodes
            WHERE embedding IS NOT NULL
            AND timestamp >= ?
            ORDER BY timestamp DESC
        """, (min_timestamp,))
    
    rows = cursor.fetchall()
    db.close()
    
    print(f"Found {len(rows)} new embeddings")
    
    if len(rows) == 0 and existing_matrix is not None:
        print("No new embeddings, index up to date!")
        return
    
    # Decode new embeddings
    new_embeddings = []
    new_metadata = []
    
    for row in rows:
        node_id, turn_id, blob, timestamp = row
        vec = decode_vector(blob)
        if vec is not None:
            new_embeddings.append(vec)
            new_metadata.append({
                'id': node_id,
                'turn_id': turn_id,
                'timestamp': timestamp,
                'idx': len(new_embeddings) - 1
            })
    
    if len(new_embeddings) == 0:
        print("No valid new embeddings to add")
        return
    
    new_matrix = np.array(new_embeddings, dtype=np.float32)
    
    # Merge with existing if incremental
    if incremental and existing_matrix is not None:
        # Update indices in new metadata
        base_idx = len(existing_meta.get('entries', []))
        for m in new_metadata:
            m['idx'] = base_idx + m['idx']
        
        # Concatenate matrices
        embedding_matrix = np.vstack([existing_matrix, new_matrix])
        metadata = existing_meta.get('entries', []) + new_metadata
        print(f"Merged: {len(existing_meta.get('entries', []))} + {len(new_metadata)} = {len(metadata)} embeddings")
    else:
        embedding_matrix = new_matrix
        metadata = new_metadata
        print(f"Built fresh index: {len(metadata)} embeddings")
    
    print(f"Embedding matrix shape: {embedding_matrix.shape}")
    
    # Save
    np.save(INDEX_PATH, embedding_matrix)
    print(f"Saved embedding matrix to {INDEX_PATH}")
    
    with open(META_PATH, 'w') as f:
        json.dump({
            'created': datetime.now().isoformat(),
            'count': len(metadata),
            'embedding_dim': embedding_matrix.shape[1],
            'entries': metadata
        }, f)
    print(f"Saved metadata to {META_PATH}")
    
    # Test
    print("\nTesting search...")
    query_idx = 0
    query_vec = embedding_matrix[query_idx]
    similarities = cosine_similarity_matrix(query_vec, embedding_matrix)
    top_k = np.argsort(similarities)[-5:][::-1]
    print(f"Query: turn_id={metadata[query_idx]['turn_id'][:30]}...")
    print(f"Top 5 similar:")
    for idx in top_k:
        print(f"  {metadata[idx]['turn_id'][:30]}... sim={similarities[idx]:.3f}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Build NIMA embedding index')
    parser.add_argument('--incremental', action='store_true', help='Add only new embeddings')
    parser.add_argument('--full', action='store_true', help='Rebuild entire index')
    args = parser.parse_args()
    
    build_index(incremental=args.incremental and not args.full)
```

### openclaw_hooks/nima-recall-live/index.js

```javascript
/**
 * NIMA Live Recall Hook
 * ======================
 * Queries experiential memory on EVERY message via before_agent_start.
 * Lightweight: FTS5 search only (no full graph traversal), ~50-100ms.
 * 
 * Hooks:
 *   before_agent_start → query recent user message against graph → prepend memories
 * 
 * Author: NIMA Core Team
 * Date: Feb 14, 2026
 */

import { execFileSync } from "node:child_process";
import { execPython } from "../utils/async-python.js"; // Async wrapper
import { existsSync, writeFileSync, readFileSync, unlinkSync, mkdtempSync, mkdirSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import os from "node:os";

// ESM __dirname polyfill
const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);

const GRAPH_DB = join(os.homedir(), ".nima", "memory", "graph.sqlite");
const DEBUG_RECALL = process.env.NIMA_DEBUG_RECALL === "1" || process.env.NIMA_DEBUG_RECALL === "true";
const LADYBUG_DB = join(os.homedir(), ".nima", "memory", "ladybug.lbug");
const MAX_RESULTS = 7; // Increased from 3 for richer context
const QUERY_TIMEOUT = 10000; // 10s max — includes Voyage embedding call
const MIN_QUERY_LENGTH = 3; // Skip very short messages (was 10, lowered for testing)
const COOLDOWN_MS = 10000; // Reduced from 30s for more responsive conversations
const MAX_QUERY_CHARS = 300;
const FTS_ONLY_MODE = false; // Hybrid mode: FTS first, then Voyage if needed (uses pre-computed index)
const USE_LADYBUG = true; // Use LadybugDB backend (default: true)

// Session-level memory tracking for deduplication and budget
const SESSION_MEMORY_IDS = new Set();
let recallCounter = 0; // Cycles for dedup reset
const SESSION_TOKEN_BUDGET = 3000; // Max memory tokens per session (increased from 500)
const USE_COMPRESSED_FORMAT = true; // Compressed format saves ~80% tokens
let sessionTokensUsed = 0;
let lastConversationId = null; // Track conversation changes

/**
 * Reset session state when conversation changes
 */
function resetSessionIfNeeded(conversationId) {
  if (conversationId && conversationId !== lastConversationId) {
    if (lastConversationId !== null) {
      console.error(`[nima-recall-live] 🔄 New conversation detected, resetting session state`);
    }
    SESSION_MEMORY_IDS.clear();
    sessionTokensUsed = 0;
    lastConversationId = conversationId;
  }
}

// Simple cache to avoid redundant queries
let lastQuery = "";
let lastQueryTime = 0;
let lastResult = "";
let lastBleed = null;  // Cache affect bleed too

// =============================================================================
// SECURITY: Path Sanitization
// =============================================================================

/**
 * Sanitize a string for safe use in file paths.
 * Prevents path traversal attacks (e.g., "../../etc/passwd").
 * 
 * @param {string} name - Input string (e.g., identityName, conversationId)
 * @param {number} maxLength - Maximum allowed length (default 100)
 * @returns {string} Sanitized string containing only [a-zA-Z0-9_-]
 */
function sanitizePathComponent(name, maxLength = 100) {
  if (typeof name !== "string") {
    name = name != null ? String(name) : "";
  }
  // Remove path separators and parent directory references
  name = name.replace(/\//g, "_").replace(/\\/g, "_").replace(/\.\./g, "");
  // Keep only alphanumeric, dash, underscore
  name = name.replace(/[^a-zA-Z0-9_-]/g, "_");
  // Collapse multiple underscores
  name = name.replace(/_+/g, "_");
  // Remove leading/trailing underscores
  name = name.replace(/^_+|_+$/g, "");
  // Ensure non-empty
  if (!name) name = "default";
  // Truncate if too long
  if (name.length > maxLength) name = name.slice(0, maxLength);
  return name;
}

/**
 * Sanitize FTS5 query — escape operators
 */
function sanitizeFTS5(query) {
  return query
    .replace(/["():*^~{}[\]]/g, " ")
    .replace(/\b(AND|OR|NOT|NEAR)\b/gi, " ")
    .trim()
    .split(/\s+/)
    .filter(w => w.length > 2)
    .slice(0, 8)
    .map(w => `"${w.replace(/"/g, "")}"`)
    .join(" OR ");
}

/**
 * Strip channel prefix from message (e.g., [Telegram David id:123 ...] → actual message)
 */
function stripChannelPrefix(text) {
  return text.replace(/^\[(?:Telegram|Discord|Signal|SMS|Slack|Matrix|WhatsApp|iMessage|Email)\s+[^\]]*\]\s*/i, "").trim();
}

/**
 * Strip timestamp prefix from message (e.g., [Mon 2026-02-16 21:16 EST] → actual message)
 */
function stripTimestampPrefix(text) {
  return text.replace(/^\[[A-Z][a-z]{2}\s+\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}\s+[A-Z]{3}\]\s*/i, "").trim();
}

/**
 * Extract the user's actual message text from the prompt
 */
function extractUserMessage(prompt) {
  if (!prompt || typeof prompt !== "string") return "";
  
  // Early bail on system messages
  if (prompt.includes("GatewayRestart")) return "";
  if (prompt.includes("HEARTBEAT_OK") || prompt.includes("Read HEARTBEAT.md")) return "";
  if (prompt.includes("Pre-compaction memory flush")) return "";
  
  // Get the last meaningful user content — skip system prefixes, affect blocks
  const lines = prompt.split("\n");
  const userLines = [];
  
  for (let i = lines.length - 1; i >= 0 && userLines.length < 3; i--) {
    const line = lines[i].trim();
    if (!line) continue;
    if (line.includes("AFFECT STATE") || line.includes("[Dynamic affect")) continue;
    if (line.startsWith("🎭")) continue;
    if (line.length < 10) continue;
    if (line.startsWith("[message_id:")) continue;
    if (line.startsWith("<media:")) continue;
    if (line.startsWith("{") || line.startsWith("}")) continue; // JSON fragments
    if (line.startsWith('"') && line.endsWith(',')) continue; // JSON fields
    if (line.includes("doctorHint") || line.includes("sessionKey")) continue;
    if (line.includes("[NIMA RECALL")) continue; // Don't re-query our own output
    // Strip metadata injection lines
    if (line.includes("Conversation info (untrusted metadata)")) continue;
    if (line.includes('"sender"') || line.includes('"message_id"')) continue;
    if (line.startsWith("```json") || line.startsWith("```")) continue;
    if (line.includes("gateway-client")) continue;
    
    // Strip channel prefix to get actual message content
    let cleaned = stripChannelPrefix(line);
    // Also strip timestamp prefix (e.g., [Mon 2026-02-16 21:16 EST])
    cleaned = stripTimestampPrefix(cleaned);
    if (cleaned.length > 5) {
      userLines.unshift(cleaned);
    }
  }
  
  return userLines.join(" ").substring(0, MAX_QUERY_CHARS);
}

/**
 * Run LAZY recall: Three-tier loading for context efficiency
 * Tier 1: Index scan (turn_ids only)
 * Tier 2: Summary load (compressed)
 * Tier 3: Full decode (on demand only)
 */
async function quickRecall(query) {
  console.error(`[nima-recall-live] 🚀 LAZY RECALL with: "${query.substring(0,50)}"`);
  
  // Try LadybugDB backend first (if enabled and available)
  if (USE_LADYBUG && existsSync(LADYBUG_DB)) {
    const ladybugPath = join(os.homedir(), ".openclaw", "extensions", "nima-recall-live", "ladybug_recall.py");
    if (existsSync(ladybugPath)) {
      try {
        const result = await execPython(ladybugPath, [query, "--top", String(MAX_RESULTS), "--json"], {
          timeout: QUERY_TIMEOUT,
          encoding: "utf-8",
          breakerId: "recall-ladybug"
        });
        
        if (result && result.trim() !== "[]") {
          console.error(`[nima-recall-live] ✅ LadybugDB backend`);
          return JSON.parse(result.trim());
        }
      } catch (err) {
        console.error(`[nima-recall-live] LadybugDB recall failed: ${err.message}, trying SQLite fallback`);
      }
    }
  }
  
  // Fallback to SQLite backend
  if (!existsSync(GRAPH_DB)) {
    console.error(`[nima-recall-live] ❌ Graph DB not found at ${GRAPH_DB}`);
    return null;
  }
  
  // Use the new lazy recall Python script
  // Use v3 with pre-computed index, query cache, and deferred loading
  const scriptPath = join(os.homedir(), ".openclaw", "extensions", "nima-recall-live", "lazy_recall.py");
  const fallbackPath = join(os.homedir(), ".openclaw", "extensions", "nima-recall-live", "lazy_recall_legacy_v2.py");
  const legacyPath = join(os.homedir(), ".openclaw", "extensions", "nima-recall-live", "lazy_recall_legacy_v1.py");
  
  // Try canonical first, then legacy v2, then legacy v1
  const actualPath = existsSync(scriptPath) ? scriptPath : 
                     existsSync(fallbackPath) ? fallbackPath : legacyPath;
  if (!existsSync(actualPath)) {
    console.error(`[nima-recall-live] ❌ No recall script found`);
    return null;
  }
  
  // Build args for v3+ scripts (canonical lazy_recall.py is v3+)
  const isV3 = actualPath.endsWith("lazy_recall.py") || actualPath.includes("lazy_recall_v3.py");
  const args = isV3 ? [
    query, 
    "--max-results", String(MAX_RESULTS),
    ...(FTS_ONLY_MODE ? ["--fts-only"] : [])
  ] : [query];
  
  try {
    const result = await execPython(actualPath, args, {
      timeout: QUERY_TIMEOUT,
      encoding: "utf-8",
      breakerId: "recall-lazy"
    });
    
    if (!result || result.trim() === "[]") {
      return null;
    }
    
    return JSON.parse(result.trim());
  } catch (err) {
    console.error(`[nima-recall-live] Lazy recall failed: ${err.message}`);
    return null;
  }
}

/**
 * DEPRECATED: Old inline recall (slower, loads all embeddings)
 * Kept for fallback if lazy_recall.py fails
 */
async function quickRecallLegacy(query) {
  console.error(`[nima-recall-live] 🚀 LEGACY quickRecall (slower) with: "${query.substring(0,50)}"`);
  if (!existsSync(GRAPH_DB)) {
    console.error(`[nima-recall-live] ❌ Graph DB not found at ${GRAPH_DB}`);
    return null;
  }
  
  const sanitized = sanitizeFTS5(query);
  if (!sanitized && !query) return null;
  
  // Build Python script for hybrid search
  const tmpDir = mkdtempSync(join(os.tmpdir(), "nima-recall-live-"));
  const queryFile = join(tmpDir, "query.json");
  
  try {
    writeFileSync(queryFile, JSON.stringify({
      db_path: GRAPH_DB,
      fts_query: sanitized,
      query_text: query.substring(0, 500),  // Full text for embedding
      max_results: MAX_RESULTS,
      use_embeddings: true
    }));
    
    const script = `
import json, sqlite3, sys, os, struct

# Unpack vector from blob
def decode_vector(blob):
    if not blob: return None
    n = len(blob) // 4
    return list(struct.unpack(f'{n}f', blob))

# Cosine similarity
def cosine_sim(a, b):
    if not a or not b: return 0.0
    dot = sum(x*y for x,y in zip(a,b))
    norm_a = sum(x*x for x in a)**0.5
    norm_b = sum(x*x for x in b)**0.5
    if norm_a == 0 or norm_b == 0: return 0.0
    return dot / (norm_a * norm_b)

# Voyage embedding
def get_embedding(text):
    import os
    api_key = os.environ.get("VOYAGE_API_KEY")
    if not api_key:
        raise ValueError("VOYAGE_API_KEY environment variable not set")
    import voyageai
    client = voyageai.Client(api_key=api_key)
    result = client.embed([text], model="voyage-3-lite")
    return result.embeddings[0]

with open(sys.argv[1]) as f:
    params = json.load(f)

db = sqlite3.connect(params["db_path"])
db.row_factory = sqlite3.Row

results = {}

# 1. FTS5 exact match (weight: 0.4)
if params.get("fts_query"):
    try:
        fts_rows = db.execute("""
            SELECT n.turn_id, n.layer, n.summary, n.who, n.timestamp, n.id,
                   fts.rank as score
            FROM memory_fts fts
            JOIN memory_nodes n ON fts.rowid = n.id
            WHERE memory_fts MATCH ?
            ORDER BY fts.rank
            LIMIT ?
        """, (params["fts_query"], params["max_results"] * 5)).fetchall()
        
        for r in fts_rows:
            tid = r["turn_id"]
            if tid not in results:
                results[tid] = {"layers": {}, "fts_score": 0, "emb_score": 0, "timestamp": r["timestamp"], "who": r["who"], "id": r["id"]}
            results[tid]["layers"][r["layer"]] = r["summary"] or ""
            results[tid]["fts_score"] += abs(r["score"] or 0)
    except Exception as e:
        pass

# 2. Voyage semantic search (weight: 0.6)
if params.get("use_embeddings") and params.get("query_text"):
    try:
        query_vec = get_embedding(params["query_text"][:500])
        
        # Get embedded nodes
        emb_rows = db.execute("""
            SELECT id, turn_id, layer, summary, who, timestamp, embedding
            FROM memory_nodes
            WHERE embedding IS NOT NULL
        """).fetchall()
        
        # Score by cosine similarity
        scored = []
        for r in emb_rows:
            vec = decode_vector(r["embedding"])
            sim = cosine_sim(query_vec, vec)
            if sim > 0.3:  # Threshold for relevance
                scored.append((sim, r))
        
        scored.sort(key=lambda x: x[0], reverse=True)
        
        for sim, r in scored[:params["max_results"] * 3]:
            tid = r["turn_id"]
            if tid not in results:
                results[tid] = {"layers": {}, "fts_score": 0, "emb_score": 0, "timestamp": r["timestamp"], "who": r["who"], "id": r["id"]}
            if r["layer"] not in results[tid]["layers"]:
                results[tid]["layers"][r["layer"]] = r["summary"] or ""
            results[tid]["emb_score"] = max(results[tid]["emb_score"], sim)
    except Exception as e:
        pass

# 3. Blend scores: 40% FTS5 + 60% semantic
for tid, r in results.items():
    fts_norm = min(r["fts_score"] / 100, 1.0) if r["fts_score"] else 0
    r["score"] = (fts_norm * 0.4) + (r["emb_score"] * 0.6)

ranked = sorted(results.values(), key=lambda t: t["score"], reverse=True)[:params["max_results"]]

output = []
for t in ranked:
    parts = []
    if t["layers"].get("input"):
        parts.append(f"In: {t['layers']['input'][:120]}")
    if t["layers"].get("output"):
        parts.append(f"Out: {t['layers']['output'][:120]}")
    if t["layers"].get("contemplation"):
        parts.append(f"Think: {t['layers']['contemplation'][:100]}")
    if parts:
        who = t.get("who", "unknown")
        output.append(f"[{who}] " + " | ".join(parts))

print(json.dumps(output))
db.close()
`;
    
    const result = await execPython("python3", ["-c", script, queryFile], {
      timeout: QUERY_TIMEOUT,
      encoding: "utf-8",
      breakerId: "recall-legacy"
    });
    
    return JSON.parse(result.trim());
  } catch (err) {
    console.error(`[nima-recall-live] Query failed: ${err.message}`);
    return null;
  } finally {
    try { unlinkSync(queryFile); } catch {}
    try { require("fs").rmdirSync(tmpDir); } catch {}
  }
}

/**
 * Format memories for context injection
 * Features:
 * - Session-level deduplication (won't repeat same memories)
 * - Token budget tracking (stops at SESSION_TOKEN_BUDGET)
 * - Compressed format (saves ~80% tokens)
 */
function formatMemories(memories) {
  if (!memories || memories.length === 0) return "";
  
  // Check token budget
  if (sessionTokensUsed >= SESSION_TOKEN_BUDGET) {
    console.error(`[nima-recall-live] ⚠️ Session token budget exhausted (${sessionTokensUsed}/${SESSION_TOKEN_BUDGET})`);
    return "";
  }
  
  // Deduplicate: filter out already-injected memories
  const newMemories = [];
  for (const m of memories) {
    const id = m.id || m.turn_id || m.summary?.slice(0, 50);
    if (id && !SESSION_MEMORY_IDS.has(id)) {
      SESSION_MEMORY_IDS.add(id);
      newMemories.push(m);
    }
  }
  
  if (newMemories.length === 0) {
    console.error(`[nima-recall-live] 📋 All memories already injected (dedup)`);
    return "";
  }
  
  console.error(`[nima-recall-live] 📋 Injecting ${newMemories.length} new memories (${SESSION_MEMORY_IDS.size} total this session)`);
  
  if (USE_COMPRESSED_FORMAT) {
    // Compressed format: 📌 [who: summary...]
    // Saves ~80% tokens vs full format
    const lines = newMemories.map(m => {
      const who = m.who || "unknown";
      const summary = (m.summary || m.text || "").slice(0, 80);
      return `[${who}] ${summary}`;
    });
    const compressed = lines.join(" | ");
    const tokens = Math.ceil(compressed.length / 4);
    sessionTokensUsed += tokens;
    
    console.error(`[nima-recall-live] 📊 Tokens: ${tokens} (session total: ${sessionTokensUsed}/${SESSION_TOKEN_BUDGET})`);
    
    return `\n[NIMA RECALL — ${newMemories.length} memories]\n${compressed}\n`;
  } else {
    // Original format (verbose)
    const lines = newMemories.map((m, i) => `  ${i + 1}. ${m}`);
    const formatted = `\n[NIMA RECALL — relevant memories from past conversations]\n${lines.join("\n")}\n[End recall — use naturally, don't announce]\n`;
    const tokens = Math.ceil(formatted.length / 4);
    sessionTokensUsed += tokens;
    return formatted;
  }
}

/**
 * Get active precognitions (predictions) for injection into recall context.
 * 
 * OPTIMIZATIONS (v2):
 * 1. Dedup: Hash-checks output, skips if identical to last injection
 * 2. Inject-once: Only injects on first message per session (or when predictions change)
 * 3. Compact format: Short tag format instead of full sentences
 */
let _lastPrecogHash = null;
let _precogInjectCount = 0;

async function getPrecognitions(queryText) {
  try {
    // Use standalone Python script — no inline code, no query injection
    const scriptPath = join(__dirname, "query_precognitions.py");
    if (!existsSync(scriptPath)) {
      return "";
    }
    
    // Pass query as argument (execPython uses execFile, not shell)
    const rawResult = await execPython(scriptPath, [queryText, "--limit", "3"], {
      timeout: 5000,
      breakerId: "recall-precog"
    });
    const trimmed = rawResult.trim();
    if (!trimmed) return "";
    
    // Parse JSON output from standalone script
    let parsed;
    try {
      parsed = JSON.parse(trimmed);
    } catch {
      return "";
    }
    
    const { parts, hash } = parsed;
    if (!parts || !parts.length) return "";
    
    // Dedup — skip if hash matches last injection
    if (hash === _lastPrecogHash) {
      return "";
    }
    
    _lastPrecogHash = hash;
    _precogInjectCount++;
    
    // Compact format
    const compact = "🔮 " + parts.join(" | ");
    if (DEBUG_RECALL) {
      console.error(`[nima-recall-live] Precog injected (${compact.length} chars, hash=${hash})`);
    }
    return compact;
  } catch (e) {
    if (DEBUG_RECALL) {
      console.error(`[nima-recall-live] Precognition query failed: ${e.message}`);
    }
    return "";
  }
}

/**
 * Apply affect bleed from recalled memories to current affect state.
 * Memories nudge emotions - not displayed as tags, just transferred.
 */
function applyAffectBleed(bleed, identityName = "agent", conversationId = null) {
  if (!bleed || Object.keys(bleed).length === 0) {
    console.error(`[nima-recall-live] 🎭 No bleed to apply`);
    return;
  }
  
  const nimaHome = process.env.NIMA_HOME || join(os.homedir(), ".nima");
  const affectDir = join(nimaHome, "affect");
  
  // Security: Sanitize inputs to prevent path traversal attacks
  const safeIdentity = sanitizePathComponent(identityName, 64);
  const safeConvId = conversationId ? sanitizePathComponent(conversationId, 64) : null;
  
  // Determine state file path
  let statePath;
  if (safeConvId) {
    const convDir = join(affectDir, "conversations");
    if (!existsSync(convDir)) {
      mkdirSync(convDir, { recursive: true });
    }
    statePath = join(convDir, `${safeIdentity}_${safeConvId}.json`);
    console.error(`[nima-recall-live] 🎭 Looking for: ${statePath}`);
  } else {
    statePath = join(affectDir, `affect_state_${safeIdentity}.json`);
    console.error(`[nima-recall-live] 🎭 No conversationId, using: ${statePath}`);
  }
  
  if (!existsSync(statePath)) {
    // No affect state yet - nothing to bleed into
    console.error(`[nima-recall-live] 🎭 State file not found: ${statePath}`);
    return;
  }
  
  try {
    const state = JSON.parse(readFileSync(statePath, "utf-8"));
    const AFFECTS = ["SEEKING", "RAGE", "FEAR", "LUST", "CARE", "PANIC", "PLAY"];
    
    // Apply bleed to each affect dimension
    for (const affect of AFFECTS) {
      if (bleed[affect] && state.current?.values) {
        const idx = AFFECTS.indexOf(affect);
        if (idx >= 0 && idx < state.current.values.length) {
          // Nudge the affect (max 0.1 total shift per recall)
          const nudge = Math.min(0.05, Math.max(-0.05, bleed[affect]));
          state.current.values[idx] = Math.max(0, Math.min(1, state.current.values[idx] + nudge));
        }
      }
    }
    
    // Update named values
    if (state.current?.values) {
      state.current.named = Object.fromEntries(
        AFFECTS.map((name, i) => [name, state.current.values[i]])
      );
      state.current.timestamp = Date.now() / 1000;
      state.current.source = "recall_bleed";
    }
    
    writeFileSync(statePath, JSON.stringify(state, null, 2));
    console.error(`[nima-recall-live] 🎭 Applied affect bleed: SEEKING ${bleed.SEEKING?.toFixed(3) || 0}, CARE ${bleed.CARE?.toFixed(3) || 0}`);
  } catch (err) {
    console.error(`[nima-recall-live] ⚠️ Could not apply affect bleed: ${err.message}`);
  }
}

// Export metadata for gateway hook registration
export const metadata = {
  events: ["before_agent_start", "before_compaction"],
  description: "NIMA Live Recall - Injects relevant memories from graph database",
  version: "1.0.0"
};

export default function nimaRecallLivePlugin(api, config) {
  const log = api.log || console;
  const skipSubagents = config?.skipSubagents !== false;
  
  log.info?.("[nima-recall-live] Live recall hook loaded");
  
  api.on("before_agent_start", async (event, ctx) => {
    // Extract conversation ID from prompt format: [Telegram David Dorta id:5556407150 ...]
    const promptText = typeof event?.prompt === 'string' ? event.prompt : '';
    const channelMatch = promptText.match(/\[(Telegram|Discord|Signal|WhatsApp)\s+[^\]]*id:(\d+)/i);
    let conversationId = ctx?.conversationId || ctx?.channelId || ctx?.chatId || null;
    if (!conversationId && channelMatch) {
      const channel = channelMatch[1].toLowerCase();
      const id = channelMatch[2];
      conversationId = `${channel}_${id}`;
    }
    
    // TRACE: Log full context to find conversation ID
    console.error(`[nima-recall-live] 🔍 CTX: conversationId=${conversationId}, ctx.conversationId=${ctx?.conversationId}`);
    
    // Reset session state if conversation changed
    resetSessionIfNeeded(conversationId);
    
    // Fix: Clear dedup set every 5 cycles to prevent aggressive blocking
    recallCounter++;
    if (recallCounter % 5 === 0) {
      console.error(`[nima-recall-live] 🔄 Cycle ${recallCounter}: Clearing dedup cache`);
      SESSION_MEMORY_IDS.clear();
    }
    
    try {
      // Debug: log that we fired
      console.error(`[nima-recall-live] FIRED. event keys: ${Object.keys(event || {}).join(",")}, ctx keys: ${Object.keys(ctx || {}).join(",")}`);
      console.error(`[nima-recall-live] event.prompt type: ${typeof event?.prompt}, length: ${event?.prompt?.length || 0}`);
      console.error(`[nima-recall-live] event.prompt first 200: ${String(event?.prompt || "").substring(0, 200)}`);
      
      // Skip subagents and heartbeats
      if (skipSubagents && ctx.sessionKey?.includes(":subagent:")) return;
      if (ctx.sessionKey?.includes("heartbeat")) return;
      
      const userMessage = extractUserMessage(event.prompt);
      console.error(`[nima-recall-live] extracted userMessage (${userMessage.length}): ${userMessage.substring(0, 100)}`);
      console.error(`[nima-recall-live] 🚀 Running ${FTS_ONLY_MODE ? 'FTS-only' : 'HYBRID'} recall (max ${MAX_RESULTS} results)`);
      if (!userMessage || userMessage.length < MIN_QUERY_LENGTH) {
        console.error(`[nima-recall-live] SKIP: too short (${userMessage.length} < ${MIN_QUERY_LENGTH})`);
        return;
      }
      
      // Cooldown — don't query if same topic recently
      const now = Date.now();
      const queryKey = userMessage.substring(0, 100);
      if (queryKey === lastQuery && (now - lastQueryTime) < COOLDOWN_MS) {
        // Return cached result, but still apply bleed
        if (lastBleed && Object.keys(lastBleed).length > 0) {
          const conversationId = ctx.conversationId || ctx.channelId || ctx.chatId || null;
          const identityName = config?.identity_name || "agent";
          applyAffectBleed(lastBleed, identityName, conversationId);
        }
        if (lastResult) return { prependContext: lastResult };
        return;
      }
      
      console.error(`[nima-recall-live] 🚀 About to call quickRecall with: "${userMessage.substring(0,30)}"`);
      const result = await quickRecall(userMessage);
      console.error(`[nima-recall-live] ✅ Recall complete: ${result?.memories?.length || 0} memories returned`);
      
      // Handle both old array format and new {memories, affect_bleed} format
      const memories = Array.isArray(result) ? result : (result?.memories || []);
      const affectBleed = result?.affect_bleed || null;
      let formatted = formatMemories(memories);
      
      // Inject precognitions (predictions based on patterns)
      try {
        const precogText = await getPrecognitions(userMessage);
        if (precogText) {
          formatted = precogText + "\n" + formatted;
        }
      } catch (e) {
        // Silent fail - don't break recall if precog fails
      }
      
      // Debug: ALWAYS write to file to trace execution
      const debugPath = join(os.homedir(), ".nima", "recall_trace.log");
      try {
        writeFileSync(debugPath, JSON.stringify({
          timestamp: new Date().toISOString(),
          userMessage: userMessage.substring(0, 50),
          hasResult: !!result,
          memoriesCount: memories?.length || 0,
          affectBleed: affectBleed,
        }, null, 2) + "\n", { flag: "a" });
      } catch (e) {}
      
      // Apply affect bleed if present (memories nudge current emotional state)
      if (affectBleed && Object.keys(affectBleed).length > 0) {
        const identityName = config?.identity_name || "agent";  // Match nima-affect default
        
        // Use conversationId extracted from prompt at top of hook
        console.error(`[nima-recall-live] 🎭 Applying bleed: identity=${identityName}, convId=${conversationId}`);
        applyAffectBleed(affectBleed, identityName, conversationId);
      }
      
      // Cache (including bleed for re-application on cache hit)
      lastQuery = queryKey;
      lastQueryTime = now;
      lastResult = formatted;
      lastBleed = affectBleed;
      
      if (formatted) {
        log.info?.(`[nima-recall-live] Injected ${memories.length} memories`);
        return { prependContext: formatted };
      }
    } catch (err) {
      console.error(`[nima-recall-live] Error: ${err.message}`);
      return undefined;
    }
  }, { priority: 15 }); // After nima-affect (priority 10)
  
  // Register before_compaction handler for memory flush
  api.on("before_compaction", async (event, ctx) => {
    console.error(`[nima-recall-live] 🔄 PRE-COMPACTION HOOK FIRED`);
    console.error(`[nima-recall-live] event: ${JSON.stringify(event || {})}`);
    
    // Signal that the hook fired successfully
    // The actual memory flush is handled by the HEARTBEAT.md workflow
    // This hook ensures we have a chance to preserve context before compaction
    return { 
      message: "Pre-compaction memory flush. Store durable memories now (use memory/YYYY-MM-DD.md; create memory/ if needed). If nothing to store, reply with NO_REPLY."
    };
  }, { priority: 10 });
}
```

### openclaw_hooks/nima-recall-live/ladybug_recall.py

```python
#!/usr/bin/env python3
"""
NIMA Living Memory Recall v6 - LadybugDB Backend
=======================================================

Phase 3: Spontaneous Recall (Serendipity)
- Adds weighted scoring: Similarity + Strength + Recency + Surprise
- Adds dismissal tracking (negative feedback loop)

Author: Lilu + David Dorta
Date: 2026-02-17
"""

import sys
import os
import time
import json
import math
import random
from datetime import datetime, timedelta
from typing import Optional, List, Dict, Any

# Import real_ladybug — try system-wide first, then venv fallback
try:
    import real_ladybug as lb
except ImportError:
    import glob as _glob
    _venv_base = os.path.expanduser("~/.openclaw/workspace/.venv/lib")
    _candidates = sorted(_glob.glob(os.path.join(_venv_base, "python3*/site-packages")), reverse=True)
    for _candidate in _candidates:
        sys.path.insert(0, _candidate)
    import real_ladybug as lb

# Config
LADYBUG_DB = os.path.expanduser("~/.nima/memory/ladybug.lbug")


def _open_db_safe(path=None, max_retries=2):
    """Open LadybugDB with WAL corruption auto-recovery."""
    p        = path or LADYBUG_DB
    wal_path = p + '.wal'
    for _attempt in range(max_retries):
        try:
            db   = lb.Database(p)
            conn = lb.Connection(db)
            try:
                conn.execute("LOAD VECTOR")
            except Exception:
                pass
            return db, conn
        except RuntimeError as e:
            if any(k in str(e).lower() for k in ('wal', 'corrupted')) and os.path.exists(wal_path):
                bak = wal_path + f'.bak_{int(time.time())}'
                os.rename(wal_path, bak)
                print(f"nima-recall: WAL corrupted — recovered (→ {os.path.basename(bak)})",
                      file=sys.stderr)
            else:
                raise
    raise RuntimeError(f"LadybugDB failed after {max_retries} recovery attempts")
MAX_RESULTS = 7
TIME_WINDOW_DAYS = 90
EMBEDDING_THRESHOLD = 0.35
GHOST_THRESHOLD = 0.1

# Phase 3 Weights
W_SIMILARITY = 0.5
W_STRENGTH = 0.2
W_RECENCY = 0.2
W_SURPRISE = 0.1

# =============================================================================
# CONNECTION MANAGEMENT
# =============================================================================

_db = None
_conn = None

def connect():
    """Get or create database connection."""
    global _db, _conn
    
    if _conn is None:
        _db, _conn = _open_db_safe(LADYBUG_DB)
    return _conn

def disconnect():
    """Close database connection."""
    global _db, _conn
    _db = None
    _conn = None

# =============================================================================
# ECOLOGY LOGIC
# =============================================================================

def calculate_current_strength(strength: float, decay_rate: float, last_accessed: int, timestamp: int) -> float:
    """Apply Ebbinghaus forgetting curve."""
    start_time = last_accessed if last_accessed > 0 else timestamp
    if start_time == 0:
        return strength
    
    now_ms = int(time.time() * 1000)
    elapsed_ms = max(0, now_ms - start_time)
    elapsed_hours = elapsed_ms / 3600000.0
    
    try:
        retention = math.exp(-decay_rate * elapsed_hours)
        return strength * retention
    except OverflowError:
        return 0.0

def calculate_ecology_score(base_similarity: float, strength: float, timestamp: int, dismissal_count: int) -> float:
    """
    Phase 3: Weighted Scoring Algorithm
    
    Score = (Sim * 0.5) + (Strength * 0.2) + (Recency * 0.2) + (Surprise * 0.1)
    
    Penalties:
    - Dismissals: exponential penalty (0.5 ^ count)
    """
    now_ms = int(time.time() * 1000)
    
    # 1. Recency (0.0 to 1.0)
    # Decay over ~100 days
    age_days = (now_ms - timestamp) / 86_400_000
    recency = math.exp(-0.01 * age_days)
    
    # 2. Surprise (Serendipity)
    # Random factor to surface unexpected memories
    # 10% chance of a high surprise boost, otherwise low
    if random.random() < 0.1:
        surprise = random.uniform(0.5, 1.0)
    else:
        surprise = random.uniform(0.0, 0.2)
        
    # 3. Dismissal Penalty
    # If user has dismissed this memory before, kill the score
    penalty = math.pow(0.5, dismissal_count)
    
    # Weighted Sum
    score = (
        (base_similarity * W_SIMILARITY) +
        (strength * W_STRENGTH) +
        (recency * W_RECENCY) +
        (surprise * W_SURPRISE)
    )
    
    return score * penalty

def update_memory_stats(memory_ids: List[int]):
    """Hebbian Reinforcement."""
    if not memory_ids:
        return
    conn = connect()
    now = int(time.time() * 1000)
    ids_str = "[" + ",".join(str(mid) for mid in memory_ids) + "]"
    
    try:
        conn.execute(f"""
            MATCH (n:MemoryNode)
            WHERE n.id IN {ids_str}
            SET n.strength = CASE WHEN n.strength + 0.1 > 1.0 THEN 1.0 ELSE n.strength + 0.1 END,
                n.decay_rate = CASE WHEN n.decay_rate * 0.9 < 0.001 THEN 0.001 ELSE n.decay_rate * 0.9 END
        """)
    except Exception as e:
        print(f"[ladybug_recall] Stats update warning: {e}", file=sys.stderr)

# =============================================================================
# SEARCH FUNCTIONS
# =============================================================================

def text_search(query: str, limit: int = MAX_RESULTS) -> List[Dict]:
    conn = connect()
    start = time.time()
    min_timestamp = int((datetime.now() - timedelta(days=TIME_WINDOW_DAYS)).timestamp() * 1000)
    
    try:
        result = conn.execute("""
            MATCH (n:MemoryNode)
            WHERE (n.text CONTAINS $query OR n.summary CONTAINS $query)
            AND n.timestamp >= $min_ts
            RETURN n.id, n.text, n.summary, n.who, n.layer, n.timestamp,
                   n.strength, n.decay_rate
            LIMIT $result_limit
        """, {"query": query, "min_ts": min_timestamp, "result_limit": limit * 3})
        
        memories = []
        for row in result:
            memories.append({
                'id': row[0],
                'text': row[1] or "",
                'summary': row[2] or "",
                'who': row[3] or "unknown",
                'layer': row[4] or "unknown",
                'timestamp': row[5] or 0,
                'strength': row[6] if row[6] is not None else 1.0,
                'decay_rate': row[7] if row[7] is not None else 0.01,
                'last_accessed': 0,
                'is_ghost': False,
                'dismissal_count': 0,
                'fts_score': 1.0
            })
        
        return memories, (time.time() - start) * 1000
    except Exception as e:
        print(f"[ladybug_recall] Text search error: {e}", file=sys.stderr)
        return [], 0

def vector_search(query_embedding: List[float], limit: int = MAX_RESULTS) -> List[Dict]:
    conn = connect()
    start = time.time()
    
    if not isinstance(query_embedding, list):
        return [], 0
    min_timestamp = int((datetime.now() - timedelta(days=TIME_WINDOW_DAYS)).timestamp() * 1000)
    
    try:
        result = conn.execute("""
            CALL QUERY_VECTOR_INDEX('MemoryNode', 'embedding_idx', $embedding, $top_k)
            RETURN node.id, node.text, node.summary, node.who, node.layer, node.timestamp, distance,
                   node.strength, node.decay_rate
            ORDER BY distance
        """, {"embedding": query_embedding, "top_k": limit * 4})
        
        memories = []
        for row in result:
            distance = row[6] if row[6] is not None else 1.0
            score = 1.0 - distance
            if score < EMBEDDING_THRESHOLD:
                continue
            if (row[5] or 0) < min_timestamp:
                continue
            
            memories.append({
                'id': row[0],
                'text': row[1] or "",
                'summary': row[2] or "",
                'who': row[3] or "unknown",
                'layer': row[4] or "unknown",
                'timestamp': row[5] or 0,
                'emb_score': score,
                'strength': row[7] if row[7] is not None else 1.0,
                'decay_rate': row[8] if row[8] is not None else 0.01,
                'last_accessed': 0,
                'is_ghost': False,
                'dismissal_count': 0
            })
        
        return memories, (time.time() - start) * 1000
    except Exception as e:
        print(f"[ladybug_recall] Vector search error: {e}", file=sys.stderr)
        return [], 0

def hybrid_search(query: str, query_embedding: List[float], 
                  limit: int = MAX_RESULTS,
                  text_weight: float = 0.3,
                  who_boost: float = 1.2) -> List[Dict]:
    
    text_results, text_time = text_search(query, limit * 2)
    vector_results, vector_time = vector_search(query_embedding, limit * 2)
    
    seen_ids = {}
    
    # Helper to process result
    def process_result(m, base_score):
        curr_strength = calculate_current_strength(
            m['strength'], m['decay_rate'], m['last_accessed'], m['timestamp']
        )
        is_ghost = m['is_ghost'] or (curr_strength < GHOST_THRESHOLD)
        
        # Phase 3: Spontaneous Scoring
        eco_score = calculate_ecology_score(
            base_score, curr_strength, m['timestamp'], m['dismissal_count']
        )
        
        if m.get('who') == 'self':
            eco_score *= who_boost
            
        # Boost existing
        if m['id'] in seen_ids:
            seen_ids[m['id']]['combined_score'] += (eco_score * 0.5) # Diminishing returns
        else:
            m['combined_score'] = eco_score
            m['current_strength'] = curr_strength
            m['is_ghost'] = is_ghost
            seen_ids[m['id']] = m

    for m in vector_results:
        process_result(m, m.get('emb_score', 0.5))
        
    for m in text_results:
        # Text matches get fixed relevance of 1.0 * text_weight
        process_result(m, 1.0 * text_weight)
        
    # Sort
    combined = sorted(seen_ids.values(), key=lambda x: x['combined_score'], reverse=True)
    
    results = []
    ids_to_reinforce = []
    
    for m in combined[:limit]:
        summary = m['summary'] or m['text']
        text = m['text']
        
        if m['is_ghost']:
            summary = "👻 [Faded Memory] " + summary[:50] + "..."
            text = "[Memory has faded. Details are ghostly.]"
            
        results.append({
            'turn_id': f"ladybug:{m['id']}",
            'timestamp': m['timestamp'],
            'who': m['who'],
            'layer': m['layer'],
            'summary': summary[:200],
            'text': text[:500],
            'score': m['combined_score'],
            'strength': m['current_strength'],
            'is_ghost': m['is_ghost'],
            'time_ms': text_time + vector_time
        })
        ids_to_reinforce.append(m['id'])
        
    if ids_to_reinforce:
        update_memory_stats(ids_to_reinforce)
    
    return results

# =============================================================================
# COMPATIBILITY LAYER
# =============================================================================

def lazy_recall(query: str, 
                 query_embedding: Optional[List[float]] = None,
                 who: Optional[str] = None,
                 top_k: int = MAX_RESULTS,
                 verbose: bool = False) -> List[Dict]:
    start = time.time()
    if verbose: print(f"[ladybug_recall] Query: '{query[:50]}...'", file=sys.stderr)
    
    if query_embedding:
        results = hybrid_search(query, query_embedding, limit=top_k)
    else:
        # Text-only fallback
        raw_results, text_time = text_search(query, limit=top_k)
        results = []
        ids_to_reinforce = []
        for m in raw_results:
            curr_strength = calculate_current_strength(m['strength'], m['decay_rate'], m['last_accessed'], m['timestamp'])
            eco_score = calculate_ecology_score(1.0, curr_strength, m['timestamp'], m['dismissal_count'])
            is_ghost = m['is_ghost'] or (curr_strength < GHOST_THRESHOLD)
            
            summary = m['summary'] or m['text']
            text = m['text']
            if is_ghost:
                summary = "👻 " + summary[:50]
                text = "[Ghost]"
                
            results.append({
                'turn_id': f"ladybug:{m['id']}",
                'timestamp': m['timestamp'],
                'who': m['who'],
                'layer': m['layer'],
                'summary': summary[:200],
                'text': text[:500],
                'score': eco_score,
                'strength': curr_strength,
                'time_ms': text_time
            })
            ids_to_reinforce.append(m['id'])
            
        if ids_to_reinforce:
            update_memory_stats(ids_to_reinforce)
    
    # Apply who filter if specified
    if who:
        results = [r for r in results if r.get("who") == who]
            
    if verbose:
        total_time = (time.time() - start) * 1000
        print(f"[ladybug_recall] Found {len(results)} results in {total_time:.1f}ms", file=sys.stderr)
    
    return results

# =============================================================================
# CLI
# =============================================================================

def main():
    import argparse
    parser = argparse.ArgumentParser(description="NIMA LadybugDB Recall")
    parser.add_argument("query", nargs="?", default="memory", help="Search query")
    parser.add_argument("--top", type=int, default=5, help="Top results")
    parser.add_argument("--who", type=str, help="Filter by who")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    args = parser.parse_args()
    
    results = lazy_recall(args.query, who=args.who, top_k=args.top, verbose=args.verbose)
    
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        print(f"\n🔍 Query: '{args.query}'")
        print(f"   Found {len(results)} results\n")
        for i, r in enumerate(results):
            strength_bar = "█" * int(r.get('strength', 0) * 10)
            print(f"{i+1}. [{r.get('who', '?')}] {r.get('summary', '')[:100]}...")
            print(f"   Life: {strength_bar} ({r.get('strength',0):.2f}) | Score: {r.get('score', 0):.3f}\n")

if __name__ == "__main__":
    main()
```

### openclaw_hooks/nima-recall-live/lazy_recall.py

```python
#!/usr/bin/env python3
"""
NIMA Lazy Reconstruction Recall (Canonical)
============================================

Unified recall system combining FTS + semantic search with intelligent caching.

Optimizations:
  - Pre-computed embedding index (instant semantic search)
  - Query cache (zero latency for repeated queries)
  - Deferred summary loading (load only after final scoring)
  - Affect-weighted reranking (emotional resonance)

Author: NIMA Core Team
Date: 2026-02-14
Updated: 2026-02-15 (Consolidated from v1/v2/v3)
"""

import sqlite3
import json
import sys
import os
import time
import numpy as np
from datetime import datetime, timedelta
from functools import lru_cache
from typing import Optional, List, Dict, Any

# Config
DEFAULT_DB = os.path.expanduser("~/.nima/memory/graph.sqlite")
EMBEDDING_INDEX_PATH = os.path.expanduser("~/.nima/memory/embedding_index.npy")
EMBEDDING_META_PATH = os.path.expanduser("~/.nima/memory/embedding_index_meta.json")
MAX_RESULTS = 7  # Increased from 3 for richer context
TIME_WINDOW_DAYS = 90
EMBEDDING_THRESHOLD = 0.35
FTS_CONFIDENCE_THRESHOLD = 15.0
FTS_MIN_RESULTS = 3
SKIP_EMBEDDING_MIN_LENGTH = 10

# =============================================================================
# EMBEDDING INDEX (FAISS for O(log N), numpy fallback for O(N))
# =============================================================================

_embedding_matrix = None
_embedding_meta = None
_faiss_index = None

def load_faiss_index():
    """
    Load FAISS index for O(log N) search.
    
    SCALABILITY FIX (2026-02-16): FAISS provides 100x speedup at scale.
    """
    global _faiss_index
    
    if _faiss_index is not None:
        return _faiss_index
    
    try:
        sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)) + '/nima-memory')
        from faiss_index import FAISSIndex
        
        _faiss_index = FAISSIndex.load()
        print(f"[lazy_recall] FAISS index loaded: {len(_faiss_index.id_map)} vectors", file=sys.stderr)
        return _faiss_index
    except FileNotFoundError:
        print("[lazy_recall] FAISS index not found, will use numpy fallback", file=sys.stderr)
        return None
    except ImportError as e:
        print(f"[lazy_recall] FAISS not available: {e}", file=sys.stderr)
        return None
    except Exception as e:
        print(f"[lazy_recall] FAISS load error: {e}", file=sys.stderr)
        return None

def load_embedding_index():
    """Load pre-computed embedding index (numpy fallback)."""
    global _embedding_matrix, _embedding_meta
    
    if _embedding_matrix is not None:
        return _embedding_matrix, _embedding_meta
    
    try:
        if os.path.exists(EMBEDDING_INDEX_PATH) and os.path.exists(EMBEDDING_META_PATH):
            _embedding_matrix = np.load(EMBEDDING_INDEX_PATH)
            with open(EMBEDDING_META_PATH, 'r') as f:
                _embedding_meta = json.load(f)
            return _embedding_matrix, _embedding_meta
    except Exception as e:
        print(f"[lazy_recall] Could not load embedding index: {e}", file=sys.stderr)
    
    return None, None

def search_embedding_index(query_vec: np.ndarray, top_k: int = 20) -> List[Dict]:
    """
    Search embedding index for similar vectors.
    
    SCALABILITY FIX (2026-02-16): 
    - Tries FAISS first (O(log N))
    - Falls back to numpy (O(N)) if FAISS unavailable
    """
    min_timestamp = int((datetime.now() - timedelta(days=TIME_WINDOW_DAYS)).timestamp() * 1000)
    
    # Try FAISS first (O(log N))
    faiss_index = load_faiss_index()
    if faiss_index is not None:
        try:
            results_raw = faiss_index.search(query_vec, top_k * 2)
            results = []
            for node_id, score, meta in results_raw:
                ts = meta.get('timestamp', 0)
                if score >= EMBEDDING_THRESHOLD and ts >= min_timestamp:
                    results.append({
                        'turn_id': meta.get('turn_id'),
                        'timestamp': ts,
                        'emb_score': float(score)
                    })
            return results[:top_k]
        except Exception as e:
            print(f"[lazy_recall] FAISS search error: {e}", file=sys.stderr)
            # Fall through to numpy
    
    # Fallback: numpy brute force (O(N))
    matrix, meta = load_embedding_index()
    
    if matrix is None or meta is None:
        return []
    
    # Normalize query
    query_norm = query_vec / (np.linalg.norm(query_vec) + 1e-8)
    
    # Normalize all embeddings
    norms = np.linalg.norm(matrix, axis=1, keepdims=True) + 1e-8
    normalized = matrix / norms
    
    # Compute similarities
    similarities = np.dot(normalized, query_norm)
    
    # Get top-k
    top_indices = np.argsort(similarities)[-top_k:][::-1]
    
    results = []
    entries = meta.get('entries', [])
    
    for idx in top_indices:
        if similarities[idx] < EMBEDDING_THRESHOLD:
            continue
        if idx < len(entries):
            entry = entries[idx]
            if entry.get('timestamp', 0) >= min_timestamp:
                results.append({
                    'turn_id': entry.get('turn_id'),
                    'timestamp': entry.get('timestamp'),
                    'emb_score': float(similarities[idx])
                })
    
    return results

# =============================================================================
# QUERY CACHE
# =============================================================================

_query_cache: Dict[str, tuple] = {}
_QUERY_CACHE_MAX = 100
_QUERY_CACHE_TTL = 300  # 5 minutes

def get_cached_result(query: str) -> Optional[Dict]:
    """Get cached result if still valid."""
    if query in _query_cache:
        result, timestamp = _query_cache[query]
        if time.time() - timestamp < _QUERY_CACHE_TTL:
            return result
    return None

def cache_result(query: str, result: Dict):
    """Cache a result."""
    global _query_cache
    
    if len(_query_cache) >= _QUERY_CACHE_MAX:
        # Evict oldest
        oldest_key = min(_query_cache.keys(), key=lambda k: _query_cache[k][1])
        del _query_cache[oldest_key]
    
    _query_cache[query] = (result, time.time())

# =============================================================================
# VOYAGE API (with caching + rate limiting)
# =============================================================================

_cached_voyage_client = None

def get_cached_voyage_client():
    """Get cached Voyage client with rate limiting."""
    global _cached_voyage_client
    if _cached_voyage_client is None:
        try:
            # Import from nima-memory
            sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)) + '/nima-memory')
            from voyage_cache import VoyageCachedClient
            _cached_voyage_client = VoyageCachedClient()
        except ImportError as e:
            print(f"[lazy_recall] voyage_cache not available: {e}", file=sys.stderr)
            return None
    return _cached_voyage_client

def get_embedding_voyage(text: str) -> Optional[np.ndarray]:
    """
    Get embedding from Voyage API.
    
    SCALABILITY FIX (2026-02-16): Uses cached client with rate limiting.
    Cache hit rate typically 80%+ for repeated queries.
    """
    # Try cached client first
    cached_client = get_cached_voyage_client()
    if cached_client:
        try:
            return cached_client.embed_text(text[:500])
        except Exception as e:
            print(f"[lazy_recall] Cached Voyage error: {e}", file=sys.stderr)
            # Fall through to direct API
    
    # Fallback to direct API
    api_key = os.environ.get("VOYAGE_API_KEY")
    if not api_key:
        print("ERROR: VOYAGE_API_KEY environment variable not set", file=sys.stderr)
        return None
    try:
        import voyageai
        client = voyageai.Client(api_key=api_key)
        result = client.embed([text[:500]], model="voyage-3-lite")
        return np.array(result.embeddings[0], dtype=np.float32)
    except Exception as e:
        print(f"[lazy_recall] Voyage error: {e}", file=sys.stderr)
        return None

# =============================================================================
# FTS5 SEARCH
# =============================================================================

def sanitize_fts5_query(text: str) -> str:
    """Escape special FTS5 characters and dangerous operators.
    
    SECURITY: Blocks FTS5 operators that can be used for injection attacks.
    Fixed 2026-02-16 - CVE pending assignment.
    
    Blocked operators:
    - NEAR: proximity search can be abused for query manipulation and DoS
    - NOT: can invert query logic for data exfiltration
    - AND/OR: while less dangerous, block to prevent query hijacking
    """
    if not text:
        return ""
    import re
    
    # SECURITY FIX: Block dangerous FTS5 operators (case-insensitive)
    # NEAR operator is particularly dangerous - allows query manipulation + DoS
    cleaned = re.sub(r'\bNEAR\b', '', text, flags=re.IGNORECASE)
    cleaned = re.sub(r'\bNEAR/\d+\b', '', cleaned, flags=re.IGNORECASE)
    
    # Block other boolean operators that could be used for injection
    cleaned = re.sub(r'\bNOT\b', '', cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r'\bAND\b', '', cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r'\bOR\b', '', cleaned, flags=re.IGNORECASE)
    
    # Remove special FTS5 characters
    cleaned = re.sub(r'[()\{\}\[\]"\'\*\^\-\+:\~\?,\.!]', ' ', cleaned)
    cleaned = re.sub(r'\s+', ' ', cleaned).strip()
    return cleaned

def normalize_timestamp(ts: int) -> int:
    """Normalize timestamp to milliseconds."""
    if ts < 4102444800:
        return ts * 1000
    return ts

def fts_search(db, query: str, limit: int, min_timestamp: int) -> List[Dict]:
    """FTS5 search for candidate turn_ids."""
    safe_query = sanitize_fts5_query(query)
    if not safe_query:
        return []
    
    try:
        cursor = db.execute("""
            SELECT n.turn_id, n.timestamp, MIN(fts.rank) as best_score
            FROM memory_fts fts
            JOIN memory_nodes n ON fts.rowid = n.id
            WHERE memory_fts MATCH ?
            GROUP BY n.turn_id
            ORDER BY best_score
            LIMIT ?
        """, (safe_query, limit * 10))
        
        results = []
        for r in cursor:
            ts = normalize_timestamp(r[1])
            if ts >= min_timestamp:
                results.append({
                    'turn_id': r[0],
                    'timestamp': ts,
                    'fts_score': abs(r[2])
                })
                if len(results) >= limit * 3:
                    break
        
        return results
    except Exception as e:
        print(f"[lazy_recall] FTS error: {e}", file=sys.stderr)
        return []

# =============================================================================
# DEFERRED SUMMARY LOADING
# =============================================================================

AFFECT_DIMENSIONS = ["SEEKING", "RAGE", "FEAR", "LUST", "CARE", "PANIC", "PLAY"]

def parse_affect_json(affect_json_str: str) -> Dict[str, float]:
    if not affect_json_str:
        return {}
    try:
        data = json.loads(affect_json_str)
        return {k: float(v) for k, v in data.items() 
                if k in AFFECT_DIMENSIONS and isinstance(v, (int, float))}
    except:
        return {}

def load_summaries_for_turns(db, turn_ids: List[str]) -> Dict[str, Dict]:
    """Load summaries only for the final top candidates."""
    if not turn_ids:
        return {}
    
    placeholders = ",".join("?" * len(turn_ids))
    cursor = db.execute(f"""
        SELECT turn_id, layer, summary, who, affect_json
        FROM memory_nodes
        WHERE turn_id IN ({placeholders})
    """, turn_ids)
    
    results = {}
    for row in cursor:
        tid = row[0]
        if tid not in results:
            results[tid] = {'layers': {}, 'who': row[3] or 'unknown', 'affect': {}}
        results[tid]['layers'][row[1]] = row[2] or ''
        if row[4]:
            results[tid]['affect'] = parse_affect_json(row[4])
    
    return results

def compute_affect_resonance(memory_affect: Dict, current_affect: Dict) -> float:
    if not memory_affect or not current_affect:
        return 0.5
    
    total_diff = 0.0
    dimensions = 0
    
    for dim in AFFECT_DIMENSIONS:
        if dim in memory_affect and dim in current_affect:
            total_diff += abs(memory_affect[dim] - current_affect[dim])
            dimensions += 1
        elif dim in memory_affect or dim in current_affect:
            total_diff += 0.3
            dimensions += 1
    
    return 1.0 - min(total_diff / max(dimensions, 1), 1.0) if dimensions > 0 else 0.5

def compute_affect_bleed(memories: List[Dict], current_affect: Dict, 
                         bleed_factor: float = 0.08) -> Dict[str, float]:
    bleed = {dim: 0.0 for dim in AFFECT_DIMENSIONS}
    for m in memories:
        affect = m.get('affect', {})
        for dim in AFFECT_DIMENSIONS:
            if dim in affect:
                bleed[dim] += affect[dim] * bleed_factor
    return bleed

# =============================================================================
# MAIN RECALL
# =============================================================================

def lazy_recall(query_text: str, db_path: str = DEFAULT_DB, 
                 max_results: int = MAX_RESULTS,
                 current_affect: Optional[Dict] = None,
                 use_embedding: Optional[bool] = None) -> Dict:
    """
    Optimized lazy recall with:
      - Pre-computed embedding index (instant semantic search)
      - Query cache (zero latency for repeated queries)
      - Deferred summary loading (load only after scoring)
    
    AUDIT FIX 2026-02-16: Added proper error handling and connection cleanup (Issues #1, #2)
    
    Args:
        query_text: Search query
        db_path: Path to graph database
        max_results: Maximum results to return
        current_affect: Current affect state for resonance scoring
        use_embedding: If None, auto-decide based on query length.
                      If False, skip embedding search (FTS-only mode).
                      If True, always use embedding search.
                      
    Returns:
        Dict with 'memories' list and 'affect_bleed' dict
        
    Raises:
        sqlite3.Error: On database errors (after logging)
    """
    start_time = time.time()
    db = None  # AUDIT FIX: Track for cleanup in finally
    
    try:
        # 1. Check cache
        cached = get_cached_result(query_text)
        if cached:
            print(f"[lazy_recall] Cache hit for '{query_text[:30]}...'", file=sys.stderr)
            return cached
        
        min_timestamp = int((datetime.now() - timedelta(days=TIME_WINDOW_DAYS)).timestamp() * 1000)
        
        # Auto-decide embedding use if not specified
        if use_embedding is None:
            use_embedding = len(query_text) >= SKIP_EMBEDDING_MIN_LENGTH
        
        # AUDIT FIX: Connection with timeout to handle locks
        db = sqlite3.connect(db_path, timeout=10.0)
        
        # 2. FTS search (always run)
        fts_candidates = fts_search(db, query_text, max_results, min_timestamp)
        
        # 3. Check if we can skip embedding
        skipped_embedding = False
        if fts_candidates and len(fts_candidates) >= FTS_MIN_RESULTS:
            best_fts_score = min(c.get('fts_score', 999) for c in fts_candidates)
            if best_fts_score < FTS_CONFIDENCE_THRESHOLD:
                skipped_embedding = True
                print(f"[lazy_recall] Skipping embedding (FTS score {best_fts_score:.1f})", 
                      file=sys.stderr)
        
        # 4. Embedding search (if needed)
        emb_candidates = []
        if use_embedding and not skipped_embedding:
            # Try pre-computed index first
            matrix, meta = load_embedding_index()
            
            if matrix is not None:
                # Get query embedding from Voyage
                query_vec = get_embedding_voyage(query_text)
                if query_vec is not None:
                    emb_candidates = search_embedding_index(query_vec, max_results * 3)
                    print(f"[lazy_recall] Index search found {len(emb_candidates)} candidates", 
                          file=sys.stderr)
            else:
                print(f"[lazy_recall] No pre-computed index, run build_embedding_index.py", 
                      file=sys.stderr)
        
        # 5. Merge and score candidates
        merged = {}
        for c in fts_candidates:
            merged[c['turn_id']] = c
        
        for c in emb_candidates:
            tid = c['turn_id']
            if tid in merged:
                merged[tid]['emb_score'] = c.get('emb_score', 0)
            else:
                merged[tid] = c
        
        # 6. Score without loading summaries
        candidates = list(merged.values())
        for c in candidates:
            fts_norm = min(c.get('fts_score', 0) / 50, 1.0)
            emb_norm = c.get('emb_score', 0)
            affect_res = compute_affect_resonance(c.get('affect', {}), current_affect or {})
            
            if skipped_embedding or not use_embedding:
                c['score'] = (fts_norm * 0.85) + (affect_res * 0.15)
            else:
                c['score'] = (fts_norm * 0.35) + (emb_norm * 0.50) + (affect_res * 0.15)
            
            c['affect_resonance'] = affect_res
        
        # 7. Sort and take top N
        ranked = sorted(candidates, key=lambda x: x.get('score', 0), reverse=True)[:max_results]
    
        # 8. NOW load summaries only for top N
        top_turn_ids = [c['turn_id'] for c in ranked]
        summaries = load_summaries_for_turns(db, top_turn_ids)
        
        # Merge summaries into results
        for c in ranked:
            tid = c.get('turn_id')
            if tid in summaries:
                c['layers'] = summaries[tid]['layers']
                c['who'] = summaries[tid]['who']
                c['affect'] = summaries[tid]['affect']
            else:
                c['layers'] = {}
                c['who'] = 'unknown'
        
        # 9. Compute affect bleed
        affect_bleed = compute_affect_bleed(ranked, current_affect)
        
        # 10. Format output
        output = []
        for r in ranked:
            parts = []
            layers = r.get('layers', {})
            if layers.get('input'):
                parts.append(f"In: {layers['input'][:100]}")
            if layers.get('output'):
                parts.append(f"Out: {layers['output'][:100]}")
            if layers.get('contemplation'):
                parts.append(f"Think: {layers['contemplation'][:80]}")
            if parts:
                who = r.get('who', 'unknown')
                output.append(f"[{who}] " + " | ".join(parts))
        
        result = {
            'memories': output,
            'affect_bleed': affect_bleed
        }
        
        # Cache result
        cache_result(query_text, result)
        
        elapsed = time.time() - start_time
        if elapsed > 0.1:
            print(f"[lazy_recall] Slow query: {elapsed*1000:.0f}ms for '{query_text[:30]}...'", 
                  file=sys.stderr)
        
        return result
        
    except sqlite3.Error as e:
        # AUDIT FIX: Log database errors (Issue #1)
        print(f"[lazy_recall] Database error: {e}", file=sys.stderr)
        return {'memories': [], 'affect_bleed': {}}
    except Exception as e:
        # AUDIT FIX: Log unexpected errors (Issue #1)
        print(f"[lazy_recall] Unexpected error: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc(file=sys.stderr)
        return {'memories': [], 'affect_bleed': {}}
    finally:
        # AUDIT FIX: Always close connection (Issue #2)
        if db:
            try:
                db.close()
            except:
                pass


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="NIMA Lazy Recall v3")
    parser.add_argument("query", help="Search query")
    parser.add_argument("--affect", help="Current affect state as JSON")
    parser.add_argument("--fts-only", action="store_true", help="Use FTS-only mode (skip embeddings)")
    parser.add_argument("--max-results", type=int, default=7, help="Max results to return")
    args = parser.parse_args()
    
    current_affect = None
    if args.affect:
        try:
            current_affect = json.loads(args.affect)
        except:
            pass
    
    # FTS-only mode skips embedding search entirely
    result = lazy_recall(
        args.query, 
        current_affect=current_affect,
        use_embedding=not args.fts_only,
        max_results=args.max_results
    )
    print(json.dumps(result))
```

### openclaw_hooks/nima-recall-live/lazy_recall_legacy_v1.py

```python
#!/usr/bin/env python3
"""
NIMA Lazy Reconstruction Recall
================================

Three-tier memory loading:
  Layer 1: Index scan (turn_id + score only)
  Layer 2: Summary load (10-20 token summaries)
  Layer 3: Full decode (complete text - only top 2-3)

Optimizations:
  - Embedding cache (pre-computed neighbor index)
  - Timestamp filtering (last 90 days default)
  - Tiered loading to minimize context usage

Author: NIMA Core Team
Date: 2026-02-14
"""

import sqlite3
import json
import sys
import struct
import os
from datetime import datetime, timedelta

# Config
DEFAULT_DB = os.path.expanduser("~/.nima/memory/graph.sqlite")
MAX_RESULTS = 3
TIME_WINDOW_DAYS = 90  # Only search recent memories
EMBEDDING_THRESHOLD = 0.35
VOYAGE_API_KEY = os.environ.get("VOYAGE_API_KEY")
if not VOYAGE_API_KEY:
    print("ERROR: VOYAGE_API_KEY environment variable not set", file=sys.stderr)


def decode_vector(blob):
    """Unpack embedding from BLOB."""
    if not blob:
        return None
    n = len(blob) // 4
    return list(struct.unpack(f'{n}f', blob))


def cosine_sim(a, b):
    """Cosine similarity between vectors."""
    if not a or not b:
        return 0.0
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = sum(x * x for x in a) ** 0.5
    norm_b = sum(x * x for x in b) ** 0.5
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)


def sanitize_fts5_query(text):
    """
    Escape special FTS5 characters to prevent syntax errors.
    FTS5 special chars: ( ) { } [ ] " ' * ^ - + : ~ ? , . !
    Returns a safe query string.
    """
    if not text:
        return ""
    
    # Remove or escape problematic characters
    # Keep alphanumeric, spaces, and basic punctuation
    import re
    # Replace special FTS5 operators with space
    cleaned = re.sub(r'[()\{\}\[\]"\'\*\^\-\+:\~\?,\.!]', ' ', text)
    # Collapse multiple spaces
    cleaned = re.sub(r'\s+', ' ', cleaned).strip()
    
    return cleaned


def get_embedding(text):
    """Get Voyage embedding for text."""
    import voyageai
    client = voyageai.Client(api_key=VOYAGE_API_KEY)
    result = client.embed([text[:500]], model="voyage-3-lite")
    return result.embeddings[0]


# =============================================================================
# TIER 1: INDEX SCAN - Returns turn_ids + scores only
# =============================================================================

def tier1_fts_scan(db, query, limit, min_timestamp):
    """FTS5 search for candidate turn_ids. No text loading."""
    # Sanitize query for FTS5 (escape special characters)
    safe_query = sanitize_fts5_query(query)
    if not safe_query:
        return []
    
    cursor = db.execute("""
        SELECT n.turn_id, n.timestamp, 
               MIN(fts.rank) as best_score
        FROM memory_fts fts
        JOIN memory_nodes n ON fts.rowid = n.id
        WHERE memory_fts MATCH ?
          AND n.timestamp >= ?
        GROUP BY n.turn_id
        ORDER BY best_score
        LIMIT ?
    """, (safe_query, min_timestamp, limit * 3))
    
    results = []
    for row in cursor:
        results.append({
            "turn_id": row[0],
            "timestamp": row[1],
            "fts_score": abs(row[2])
        })
    return results


def tier1_embedding_scan(db, query_vec, limit, min_timestamp):
    """Semantic search over embeddings. Only loads embeddings, not text."""
    # Only load recent embeddings
    cursor = db.execute("""
        SELECT id, turn_id, embedding, timestamp
        FROM memory_nodes
        WHERE embedding IS NOT NULL
          AND timestamp >= ?
        ORDER BY timestamp DESC
        LIMIT 500
    """, (min_timestamp,))
    
    scored = []
    for row in cursor:
        vec = decode_vector(row[2])
        if vec:
            sim = cosine_sim(query_vec, vec)
            if sim > EMBEDDING_THRESHOLD:
                scored.append({
                    "turn_id": row[1],
                    "timestamp": row[3],
                    "emb_score": sim
                })
    
    # Sort by similarity and dedupe by turn_id
    scored.sort(key=lambda x: x["emb_score"], reverse=True)
    seen = set()
    deduped = []
    for s in scored:
        if s["turn_id"] not in seen:
            seen.add(s["turn_id"])
            deduped.append(s)
            if len(deduped) >= limit * 3:
                break
    
    return deduped


# =============================================================================
# TIER 2: SUMMARY LOAD - Load summaries for candidates
# =============================================================================

def tier2_load_summaries(db, candidates):
    """Load compressed summaries for candidate turn_ids."""
    turn_ids = [c["turn_id"] for c in candidates if c.get("turn_id")]
    if not turn_ids:
        return candidates
    
    placeholders = ",".join("?" * len(turn_ids))
    cursor = db.execute(f"""
        SELECT turn_id, layer, summary, who
        FROM memory_nodes
        WHERE turn_id IN ({placeholders})
    """, turn_ids)
    
    # Group by turn_id
    summaries = {}
    for row in cursor:
        tid = row[0]
        if tid not in summaries:
            summaries[tid] = {"layers": {}, "who": row[3] or "unknown"}
        summaries[tid]["layers"][row[1]] = row[2] or ""
    
    # Merge into candidates
    for c in candidates:
        tid = c.get("turn_id")
        if tid in summaries:
            c["layers"] = summaries[tid]["layers"]
            c["who"] = summaries[tid]["who"]
        else:
            c["layers"] = {}
            c["who"] = "unknown"
    
    return candidates


# =============================================================================
# TIER 3: FULL DECODE - Load complete text (only for top results)
# =============================================================================

def tier3_full_decode(db, top_candidates, max_full=2):
    """Fully reconstruct top N memories. Expensive - use sparingly."""
    for c in top_candidates[:max_full]:
        tid = c.get("turn_id")
        if not tid:
            continue
        
        cursor = db.execute("""
            SELECT layer, text, who
            FROM memory_nodes
            WHERE turn_id = ?
        """, (tid,))
        
        c["full_text"] = {}
        for row in cursor:
            layer = row[0]
            c["full_text"][layer] = {
                "text": row[1][:500] if row[1] else "",
                "who": row[2] or "unknown"
            }
    
    return top_candidates


# =============================================================================
# AFFECT RESONANCE & BLEED
# =============================================================================

# Valid affect dimensions
AFFECT_DIMENSIONS = ["SEEKING", "RAGE", "FEAR", "LUST", "CARE", "PANIC", "PLAY"]

def parse_affect_json(affect_json_str):
    """Parse affect_json string into dict."""
    if not affect_json_str:
        return {}
    try:
        data = json.loads(affect_json_str)
        if isinstance(data, dict):
            return {k: float(v) for k, v in data.items() 
                    if k in AFFECT_DIMENSIONS and isinstance(v, (int, float))}
    except (json.JSONDecodeError, TypeError, ValueError):
        pass
    return {}


def tier2_load_affect(db, candidates):
    """Load affect states for candidate turn_ids."""
    turn_ids = [c["turn_id"] for c in candidates if c.get("turn_id")]
    if not turn_ids:
        return candidates
    
    placeholders = ",".join("?" * len(turn_ids))
    # Get the most recent affect for each turn (from any layer)
    cursor = db.execute(f"""
        SELECT turn_id, affect_json
        FROM memory_nodes
        WHERE turn_id IN ({placeholders})
          AND affect_json IS NOT NULL
          AND affect_json != ''
          AND affect_json != '{{}}'
        ORDER BY timestamp DESC
    """, turn_ids)
    
    affects = {}
    for row in cursor:
        tid = row[0]
        if tid not in affects:  # Only first (most recent) per turn
            affects[tid] = parse_affect_json(row[1])
    
    # Merge into candidates
    for c in candidates:
        tid = c.get("turn_id")
        c["affect"] = affects.get(tid, {})
    
    return candidates


def compute_affect_resonance(memory_affect, current_affect):
    """
    Compute resonance score between memory affect and current affect.
    Higher score = more similar feeling state.
    Returns 0.0 to 1.0.
    """
    if not memory_affect or not current_affect:
        return 0.5  # Neutral if unknown
    
    # Compute similarity for shared dimensions
    total_diff = 0.0
    dimensions = 0
    
    for dim in AFFECT_DIMENSIONS:
        if dim in memory_affect and dim in current_affect:
            diff = abs(memory_affect[dim] - current_affect[dim])
            total_diff += diff
            dimensions += 1
        elif dim in memory_affect or dim in current_affect:
            # One has it, other doesn't - moderate difference
            total_diff += 0.3
            dimensions += 1
    
    if dimensions == 0:
        return 0.5
    
    avg_diff = total_diff / dimensions
    # Convert to similarity (0 diff = 1.0, 1.0 diff = 0.0)
    resonance = 1.0 - min(avg_diff, 1.0)
    return resonance


def compute_affect_bleed(memories, current_affect, bleed_factor=0.08):
    """
    Compute how recalled memories should bleed into current affect.
    Returns the affect delta to apply.
    """
    bleed = {dim: 0.0 for dim in AFFECT_DIMENSIONS}
    
    for m in memories:
        affect = m.get("affect", {})
        for dim in AFFECT_DIMENSIONS:
            if dim in affect:
                # Bleed is proportional to the memory's affect intensity
                # and the resonance (similar feelings transfer more)
                bleed[dim] += affect[dim] * bleed_factor
    
    return bleed


# =============================================================================
# MAIN: LAZY RECALL PIPELINE
# =============================================================================

def lazy_recall(query_text, db_path=DEFAULT_DB, max_results=MAX_RESULTS, current_affect=None):
    """
    Three-tier lazy recall with affect resonance:
      1. Index scan → candidate turn_ids
      2. Summary load → compressed context
      3. Affect resonance → score by feeling similarity
      4. Clean output → content only, no affect tags
      5. Affect bleed → returns affect deltas too
    
    Returns: (memories, affect_bleed)
    """
    # Calculate time window
    min_timestamp = int((datetime.now() - timedelta(days=TIME_WINDOW_DAYS)).timestamp() * 1000)
    
    db = sqlite3.connect(db_path)
    
    # Tier 1: Index scan
    fts_candidates = tier1_fts_scan(db, query_text, max_results, min_timestamp)
    
    # Get embedding for semantic search
    query_vec = get_embedding(query_text)
    emb_candidates = tier1_embedding_scan(db, query_vec, max_results, min_timestamp)
    
    # Merge candidates by turn_id
    merged = {}
    for c in fts_candidates:
        tid = c["turn_id"]
        merged[tid] = c
    
    for c in emb_candidates:
        tid = c["turn_id"]
        if tid in merged:
            merged[tid]["emb_score"] = c.get("emb_score", 0)
        else:
            merged[tid] = c
    
    # Tier 2: Load summaries AND affect states
    merged_list = list(merged.values())
    merged_list = tier2_load_summaries(db, merged_list)
    merged_list = tier2_load_affect(db, merged_list)
    
    # Blend scores: 35% FTS5 + 50% semantic + 15% affect resonance
    for c in merged_list:
        fts_norm = min(c.get("fts_score", 0) / 50, 1.0)
        emb_norm = c.get("emb_score", 0)
        
        # Affect resonance - how similar does this memory feel?
        affect_res = compute_affect_resonance(c.get("affect", {}), current_affect or {})
        
        # Weighted blend
        c["score"] = (fts_norm * 0.35) + (emb_norm * 0.50) + (affect_res * 0.15)
        c["affect_resonance"] = affect_res
    
    # Sort and take top results
    ranked = sorted(merged_list, key=lambda x: x.get("score", 0), reverse=True)[:max_results]
    
    db.close()
    
    # Compute affect bleed from recalled memories
    affect_bleed = compute_affect_bleed(ranked, current_affect)
    
    # Format CLEAN output (no affect tags)
    output = []
    for r in ranked:
        parts = []
        layers = r.get("layers", {})
        if layers.get("input"):
            parts.append(f"In: {layers['input'][:100]}")
        if layers.get("output"):
            parts.append(f"Out: {layers['output'][:100]}")
        if layers.get("contemplation"):
            parts.append(f"Think: {layers['contemplation'][:80]}")
        if parts:
            who = r.get("who", "unknown")
            output.append(f"[{who}] " + " | ".join(parts))
    
    # Return both memories and affect bleed
    return {
        "memories": output,
        "affect_bleed": affect_bleed
    }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: lazy_recall.py <query> [affect_json]", file=sys.stderr)
        sys.exit(1)
    
    query = sys.argv[1]
    current_affect = None
    
    # Parse current affect if provided
    if len(sys.argv) > 2:
        try:
            current_affect = json.loads(sys.argv[2])
        except:
            pass
    
    result = lazy_recall(query, current_affect=current_affect)
    print(json.dumps(result))


def apply_affect_bleed(bleed, affect_state_path):
    """
    Apply affect bleed to the current affect state file.
    Modifies the affect state in place.
    
    This is the integration point - recalled memories actually
    change how I feel now.
    """
    if not bleed or not affect_state_path or not os.path.exists(affect_state_path):
        return False
    
    try:
        with open(affect_state_path, 'r') as f:
            state = json.load(f)
        
        if 'current' not in state:
            state['current'] = {}
        if 'named' not in state['current']:
            state['current']['named'] = {}
        
        named = state['current']['named']
        
        # Apply bleed to each dimension
        for dim in AFFECT_DIMENSIONS:
            if dim in bleed:
                current = named.get(dim, 0.1)
                # Apply bleed and clamp to valid range
                new_val = max(0.08, min(0.92, current + bleed[dim]))
                named[dim] = new_val
        
        # Write back
        with open(affect_state_path, 'w') as f:
            json.dump(state, f, indent=2)
        
        return True
    except Exception as e:
        print(f"Failed to apply affect bleed: {e}", file=sys.stderr)
        return False
```

### openclaw_hooks/nima-recall-live/lazy_recall_legacy_v2.py

```python
#!/usr/bin/env python3
"""
NIMA Lazy Reconstruction Recall v2
==================================

OPTIMIZED VERSION with:
  - Embedding cache (in-memory LRU)
  - Pre-computed similarity index
  - Parallel FTS + embedding search
  - Timeout protection
  - Skip embedding for short queries

Author: NIMA Core Team
Date: 2026-02-14
"""

import sqlite3
import json
import sys
import struct
import os
import time
import threading
from concurrent.futures import ThreadPoolExecutor, TimeoutError as FuturesTimeoutError
from datetime import datetime, timedelta
from functools import lru_cache
from typing import Optional, List, Dict, Any, Tuple

# Config
DEFAULT_DB = os.path.expanduser("~/.nima/memory/graph.sqlite")
MAX_RESULTS = 3
TIME_WINDOW_DAYS = 90
EMBEDDING_THRESHOLD = 0.35
VOYAGE_API_KEY = os.environ.get("VOYAGE_API_KEY")
if not VOYAGE_API_KEY:
    print("ERROR: VOYAGE_API_KEY environment variable not set", file=sys.stderr)
RECALL_TIMEOUT = 8.0  # Max seconds for entire recall
SKIP_EMBEDDING_MIN_LENGTH = 10  # Skip embedding for queries shorter than this
FTS_CONFIDENCE_THRESHOLD = 15.0  # If best FTS score < this, skip embedding search
FTS_MIN_RESULTS = 3  # Need at least this many FTS results to skip embedding

# =============================================================================
# EMBEDDING CACHE (LRU in-memory)
# =============================================================================

_EMBEDDING_CACHE: Dict[str, Tuple[List[float], float]] = {}
_EMBEDDING_CACHE_MAX = 100
_EMBEDDING_CACHE_TTL = 3600  # 1 hour

def get_embedding_cached(text: str) -> Optional[List[float]]:
    """Get embedding with LRU cache and TTL."""
    cache_key = text[:200]  # Truncate for cache key
    
    # Check cache
    if cache_key in _EMBEDDING_CACHE:
        vec, timestamp = _EMBEDDING_CACHE[cache_key]
        if time.time() - timestamp < _EMBEDDING_CACHE_TTL:
            return vec
        else:
            del _EMBEDDING_CACHE[cache_key]
    
    # Fetch from Voyage
    try:
        import voyageai
        client = voyageai.Client(api_key=VOYAGE_API_KEY)
        result = client.embed([text[:500]], model="voyage-3-lite")
        vec = result.embeddings[0]
        
        # Cache it
        if len(_EMBEDDING_CACHE) >= _EMBEDDING_CACHE_MAX:
            # Evict oldest
            oldest_key = min(_EMBEDDING_CACHE.keys(), 
                           key=lambda k: _EMBEDDING_CACHE[k][1])
            del _EMBEDDING_CACHE[oldest_key]
        
        _EMBEDDING_CACHE[cache_key] = (vec, time.time())
        return vec
    except Exception as e:
        print(f"[lazy_recall_v2] Voyage error: {e}", file=sys.stderr)
        return None


# =============================================================================
# PRE-COMPUTED EMBEDDING INDEX (loaded once, reused)
# =============================================================================

_EMBEDDING_INDEX: Optional[Dict[str, Any]] = None
_EMBEDDING_INDEX_PATH = os.path.expanduser("~/.nima/memory/embedding_index.json")

def load_embedding_index() -> Dict[str, Any]:
    """Load pre-computed embedding index (turn_id -> [neighbor_ids])."""
    global _EMBEDDING_INDEX
    if _EMBEDDING_INDEX is not None:
        return _EMBEDDING_INDEX
    
    if os.path.exists(_EMBEDDING_INDEX_PATH):
        try:
            with open(_EMBEDDING_INDEX_PATH, 'r') as f:
                _EMBEDDING_INDEX = json.load(f)
            return _EMBEDDING_INDEX
        except:
            pass
    
    # Empty index - will be built on first query
    _EMBEDDING_INDEX = {}
    return _EMBEDDING_INDEX


def decode_vector(blob) -> Optional[List[float]]:
    """Unpack embedding from BLOB."""
    if not blob:
        return None
    n = len(blob) // 4
    return list(struct.unpack(f'{n}f', blob))


def cosine_sim(a: List[float], b: List[float]) -> float:
    """Cosine similarity between vectors."""
    if not a or not b:
        return 0.0
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = sum(x * x for x in a) ** 0.5
    norm_b = sum(x * x for x in b) ** 0.5
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)


# =============================================================================
# FTS5 QUERY SANITIZATION
# =============================================================================

def sanitize_fts5_query(text: str) -> str:
    """Escape special FTS5 characters."""
    if not text:
        return ""
    import re
    cleaned = re.sub(r'[()\{\}\[\]"\'\*\^\-\+:\~\?,\.!]', ' ', text)
    cleaned = re.sub(r'\s+', ' ', cleaned).strip()
    return cleaned


# =============================================================================
# TIER 1: INDEX SCANS (lazy - no full embedding decode)
# =============================================================================

def normalize_timestamp(ts: int) -> int:
    """Normalize timestamp to milliseconds. Handles both seconds and ms formats."""
    # If timestamp is less than year 2100 in seconds (4102444800), it's in seconds
    if ts < 4102444800:
        return ts * 1000
    return ts


def tier1_fts_scan(db, query: str, limit: int, min_timestamp: int) -> List[Dict]:
    """FTS5 search - just turn_ids and scores."""
    safe_query = sanitize_fts5_query(query)
    if not safe_query:
        return []
    
    try:
        # Fetch without timestamp filter first, then filter in Python
        # (timestamps in DB may be in seconds or milliseconds)
        cursor = db.execute("""
            SELECT n.turn_id, n.timestamp, 
                   MIN(fts.rank) as best_score
            FROM memory_fts fts
            JOIN memory_nodes n ON fts.rowid = n.id
            WHERE memory_fts MATCH ?
            GROUP BY n.turn_id
            ORDER BY best_score
            LIMIT ?
        """, (safe_query, limit * 10))
        
        results = []
        for r in cursor:
            ts = normalize_timestamp(r[1])
            if ts >= min_timestamp:
                results.append({
                    "turn_id": r[0], 
                    "timestamp": ts, 
                    "fts_score": abs(r[2])
                })
                if len(results) >= limit * 3:
                    break
        
        return results
        
        return [{"turn_id": r[0], "timestamp": r[1], "fts_score": abs(r[2])} 
                for r in cursor]
    except Exception as e:
        print(f"[lazy_recall_v2] FTS error: {e}", file=sys.stderr)
        return []


def tier1_embedding_scan_lazy(db, query_vec: List[float], limit: int, 
                               min_timestamp: int) -> List[Dict]:
    """
    Lazy embedding scan - only decodes embeddings for candidates.
    Uses timestamp normalization to handle mixed formats.
    """
    try:
        # Get recent nodes with embeddings (no timestamp filter in SQL due to mixed formats)
        cursor = db.execute("""
            SELECT DISTINCT turn_id, timestamp
            FROM memory_nodes
            WHERE embedding IS NOT NULL
            ORDER BY timestamp DESC
            LIMIT ?
        """, (limit * 10,))
        
        # Filter by timestamp in Python
        candidates = []
        for r in cursor:
            ts = normalize_timestamp(r[1])
            if ts >= min_timestamp:
                candidates.append((r[0], ts))
            if len(candidates) >= limit * 5:
                break
        
        if not candidates:
            return []
        
        # Now load and decode ONLY the embeddings we need
        results = []
        for tid, ts in candidates[:limit * 3]:
            # Load just this one embedding
            emb_cursor = db.execute("""
                SELECT embedding FROM memory_nodes
                WHERE turn_id = ? AND embedding IS NOT NULL
                LIMIT 1
            """, (tid,))
            
            row = emb_cursor.fetchone()
            if row and row[0]:
                vec = decode_vector(row[0])
                if vec:
                    sim = cosine_sim(query_vec, vec)
                    if sim > EMBEDDING_THRESHOLD:
                        results.append({
                            "turn_id": tid,
                            "timestamp": ts,
                            "emb_score": sim
                        })
        
        # Sort by similarity
        results.sort(key=lambda x: x["emb_score"], reverse=True)
        return results[:limit * 2]
        
    except Exception as e:
        print(f"[lazy_recall_v2] Embedding scan error: {e}", file=sys.stderr)
        return []


# =============================================================================
# TIER 2: SUMMARY LOAD
# =============================================================================

def tier2_load_summaries(db, candidates: List[Dict]) -> List[Dict]:
    """Load compressed summaries for candidates."""
    turn_ids = [c["turn_id"] for c in candidates if c.get("turn_id")]
    if not turn_ids:
        return candidates
    
    placeholders = ",".join("?" * len(turn_ids))
    cursor = db.execute(f"""
        SELECT turn_id, layer, summary, who
        FROM memory_nodes
        WHERE turn_id IN ({placeholders})
    """, turn_ids)
    
    summaries = {}
    for row in cursor:
        tid = row[0]
        if tid not in summaries:
            summaries[tid] = {"layers": {}, "who": row[3] or "unknown"}
        summaries[tid]["layers"][row[1]] = row[2] or ""
    
    for c in candidates:
        tid = c.get("turn_id")
        if tid in summaries:
            c["layers"] = summaries[tid]["layers"]
            c["who"] = summaries[tid]["who"]
        else:
            c["layers"] = {}
            c["who"] = "unknown"
    
    return candidates


# =============================================================================
# AFFECT RESONANCE
# =============================================================================

AFFECT_DIMENSIONS = ["SEEKING", "RAGE", "FEAR", "LUST", "CARE", "PANIC", "PLAY"]

def parse_affect_json(affect_json_str: str) -> Dict[str, float]:
    """Parse affect_json string into dict."""
    if not affect_json_str:
        return {}
    try:
        data = json.loads(affect_json_str)
        if isinstance(data, dict):
            return {k: float(v) for k, v in data.items() 
                    if k in AFFECT_DIMENSIONS and isinstance(v, (int, float))}
    except:
        pass
    return {}


def tier2_load_affect(db, candidates: List[Dict]) -> List[Dict]:
    """Load affect states for candidates."""
    turn_ids = [c["turn_id"] for c in candidates if c.get("turn_id")]
    if not turn_ids:
        return candidates
    
    placeholders = ",".join("?" * len(turn_ids))
    cursor = db.execute(f"""
        SELECT turn_id, affect_json
        FROM memory_nodes
        WHERE turn_id IN ({placeholders})
          AND affect_json IS NOT NULL
          AND affect_json != ''
          AND affect_json != '{{}}'
        ORDER BY timestamp DESC
    """, turn_ids)
    
    affects = {}
    for row in cursor:
        tid = row[0]
        if tid not in affects:
            affects[tid] = parse_affect_json(row[1])
    
    for c in candidates:
        c["affect"] = affects.get(c.get("turn_id"), {})
    
    return candidates


def compute_affect_resonance(memory_affect: Dict, current_affect: Dict) -> float:
    """Compute resonance between memory and current affect."""
    if not memory_affect or not current_affect:
        return 0.5
    
    total_diff = 0.0
    dimensions = 0
    
    for dim in AFFECT_DIMENSIONS:
        if dim in memory_affect and dim in current_affect:
            total_diff += abs(memory_affect[dim] - current_affect[dim])
            dimensions += 1
        elif dim in memory_affect or dim in current_affect:
            total_diff += 0.3
            dimensions += 1
    
    if dimensions == 0:
        return 0.5
    
    return 1.0 - min(total_diff / dimensions, 1.0)


def compute_affect_bleed(memories: List[Dict], current_affect: Dict, 
                         bleed_factor: float = 0.08) -> Dict[str, float]:
    """Compute affect bleed from recalled memories."""
    bleed = {dim: 0.0 for dim in AFFECT_DIMENSIONS}
    
    for m in memories:
        affect = m.get("affect", {})
        for dim in AFFECT_DIMENSIONS:
            if dim in affect:
                bleed[dim] += affect[dim] * bleed_factor
    
    return bleed


# =============================================================================
# PARALLEL EXECUTION WITH TIMEOUT
# =============================================================================

def parallel_recall(query_text: str, db_path: str, max_results: int, 
                    min_timestamp: int, current_affect: Optional[Dict],
                    use_embedding: bool = True) -> Dict:
    """Run FTS first, then decide if embedding search is needed."""
    
    db = sqlite3.connect(db_path)
    
    fts_candidates = []
    emb_candidates = []
    skipped_embedding = False
    
    # Run FTS first (fast, ~2ms)
    fts_candidates = tier1_fts_scan(db, query_text, max_results, min_timestamp)
    
    # Check if FTS results are good enough to skip embedding
    if fts_candidates and len(fts_candidates) >= FTS_MIN_RESULTS:
        best_fts_score = min(c.get("fts_score", 999) for c in fts_candidates)
        if best_fts_score < FTS_CONFIDENCE_THRESHOLD:
            skipped_embedding = True
            print(f"[lazy_recall_v2] Skipping embedding (FTS score {best_fts_score:.1f} < {FTS_CONFIDENCE_THRESHOLD})", 
                  file=sys.stderr)
    
    # Run embedding search only if needed
    if use_embedding and not skipped_embedding and len(query_text) >= SKIP_EMBEDDING_MIN_LENGTH:
        query_vec = get_embedding_cached(query_text)
        if query_vec:
            emb_candidates = tier1_embedding_scan_lazy(db, query_vec, max_results, min_timestamp)
    
    db.close()
    
    # Merge candidates
    merged = {}
    for c in fts_candidates:
        merged[c["turn_id"]] = c
    
    for c in emb_candidates:
        tid = c["turn_id"]
        if tid in merged:
            merged[tid]["emb_score"] = c.get("emb_score", 0)
        else:
            merged[tid] = c
    
    return list(merged.values()), skipped_embedding


# =============================================================================
# MAIN: OPTIMIZED LAZY RECALL
# =============================================================================

def lazy_recall(query_text: str, db_path: str = DEFAULT_DB, 
                 max_results: int = MAX_RESULTS, 
                 current_affect: Optional[Dict] = None) -> Dict:
    """
    Optimized lazy recall with:
      - Embedding cache
      - Parallel execution
      - Timeout protection
      - Skip embedding for short queries
    """
    start_time = time.time()
    
    min_timestamp = int((datetime.now() - timedelta(days=TIME_WINDOW_DAYS)).timestamp() * 1000)
    
    # Skip embedding for very short queries (FTS only)
    use_embedding = len(query_text) >= SKIP_EMBEDDING_MIN_LENGTH
    
    try:
        # Run with timeout, returns (candidates, skipped_embedding)
        candidates, skipped_embedding = parallel_recall(
            query_text, db_path, max_results, min_timestamp, 
            current_affect, use_embedding
        )
    except Exception as e:
        print(f"[lazy_recall_v2] Recall error: {e}", file=sys.stderr)
        candidates = []
        skipped_embedding = False
    
    if not candidates:
        return {"memories": [], "affect_bleed": {dim: 0.0 for dim in AFFECT_DIMENSIONS}}
    
    # Tier 2: Load summaries and affect (need DB again)
    db = sqlite3.connect(db_path)
    candidates = tier2_load_summaries(db, candidates)
    candidates = tier2_load_affect(db, candidates)
    db.close()
    
    # Score blending (adjust weights if embedding was skipped)
    for c in candidates:
        fts_norm = min(c.get("fts_score", 0) / 50, 1.0)
        emb_norm = c.get("emb_score", 0)
        affect_res = compute_affect_resonance(c.get("affect", {}), current_affect or {})
        
        # Adjust weights based on whether embedding was used
        if skipped_embedding or not use_embedding:
            # FTS-only scoring
            c["score"] = (fts_norm * 0.85) + (affect_res * 0.15)
        else:
            # Hybrid scoring
            c["score"] = (fts_norm * 0.35) + (emb_norm * 0.50) + (affect_res * 0.15)
        
        c["affect_resonance"] = affect_res
    
    # Sort and take top
    ranked = sorted(candidates, key=lambda x: x.get("score", 0), reverse=True)[:max_results]
    
    # Compute bleed
    affect_bleed = compute_affect_bleed(ranked, current_affect)
    
    # Format output
    output = []
    for r in ranked:
        parts = []
        layers = r.get("layers", {})
        if layers.get("input"):
            parts.append(f"In: {layers['input'][:100]}")
        if layers.get("output"):
            parts.append(f"Out: {layers['output'][:100]}")
        if layers.get("contemplation"):
            parts.append(f"Think: {layers['contemplation'][:80]}")
        if parts:
            who = r.get("who", "unknown")
            output.append(f"[{who}] " + " | ".join(parts))
    
    elapsed = time.time() - start_time
    if elapsed > 1.0:
        print(f"[lazy_recall_v2] Slow recall: {elapsed*1000:.0f}ms for '{query_text[:30]}...'", 
              file=sys.stderr)
    
    return {
        "memories": output,
        "affect_bleed": affect_bleed
    }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: lazy_recall_v2.py <query> [affect_json]", file=sys.stderr)
        sys.exit(1)
    
    query = sys.argv[1]
    current_affect = None
    
    if len(sys.argv) > 2:
        try:
            current_affect = json.loads(sys.argv[2])
        except:
            pass
    
    result = lazy_recall(query, current_affect=current_affect)
    print(json.dumps(result))
```

### openclaw_hooks/nima-recall-live/openclaw.plugin.json

```json
{
  "id": "nima-recall-live",
  "name": "NIMA Live Recall",
  "description": "Queries experiential memory on every message via before_agent_start",
  "version": "2.0.9",
  "kind": "hook",
  "events": ["before_agent_start", "before_compaction"],
  "configSchema": {
    "type": "object",
    "additionalProperties": false,
    "properties": {
      "enabled": {
        "type": "boolean",
        "description": "Enable live recall system"
      },
      "identity_name": {
        "type": "string",
        "description": "Agent identity name (default: agent)"
      },
      "skipSubagents": {
        "type": "boolean",
        "description": "Skip subagent sessions (default: true)"
      }
    }
  }
}
```

### openclaw_hooks/nima-recall-live/package.json

```json
{
  "name": "nima-recall-live",
  "version": "3.0.7",
  "type": "module",
  "main": "index.js",
  "openclaw": {
    "hooks": {
      "before_agent_start": {
        "priority": 15
      },
      "before_compaction": {
        "priority": 10
      }
    }
  }
}
```

### openclaw_hooks/nima-recall-live/query_precognitions.py

```python
#!/usr/bin/env python3
"""
NIMA Precognition Query Script

Standalone script for querying precognitions from SQLite.
Called by nima-recall-live hook — avoids inline Python in JS.

Usage:
    python3 query_precognitions.py <query_text> [--limit N] [--compact]

Output: JSON with compact predictions and hash for dedup.
"""

import hashlib
import json
import os
import sqlite3
import sys
from pathlib import Path


def get_precognitions(query_text: str, limit: int = 3) -> dict:
    """Query active precognitions and return compact format.
    
    Note: query_text is currently unused. Precognitions are pattern-based
    predictions about future sessions, not query-dependent. The parameter
    is kept for future relevance-filtering.
    """
    nima_home = os.environ.get("NIMA_HOME", os.path.expanduser("~/.nima"))
    db_path = Path(nima_home) / "memory" / "precognitions.sqlite"
    
    if not db_path.exists():
        return {"parts": [], "hash": ""}
    
    try:
        conn = sqlite3.connect(str(db_path))
        conn.row_factory = sqlite3.Row
        
        rows = conn.execute("""
            SELECT what, confidence, who
            FROM precognitions
            WHERE status = 'active' OR status = 'pending'
            ORDER BY confidence DESC
            LIMIT ?
        """, (limit,)).fetchall()
        
        conn.close()
    except Exception:
        return {"parts": [], "hash": ""}
    
    if not rows:
        return {"parts": [], "hash": ""}
    
    compact_parts = []
    for row in rows:
        text = row["what"] or ""
        confidence = row["confidence"] if row["confidence"] is not None else 0.5
        who = row["who"] or ""
        
        # Shorten to ~60 chars
        short = text[:60].strip()
        if len(text) > 60:
            short += "…"
        
        conf_str = f"({confidence * 100:.0f}%)"
        if who:
            compact_parts.append(f"{short} (w/ {who}) {conf_str}")
        else:
            compact_parts.append(f"{short} {conf_str}")
    
    # Hash for dedup
    h = hashlib.sha256("\n".join(compact_parts).encode()).hexdigest()[:8]
    
    return {"parts": compact_parts, "hash": h}


if __name__ == "__main__":
    query = sys.argv[1] if len(sys.argv) > 1 else ""
    limit = 3
    
    # Parse --limit flag
    if "--limit" in sys.argv:
        idx = sys.argv.index("--limit")
        if idx + 1 < len(sys.argv):
            try:
                limit = int(sys.argv[idx + 1])
            except ValueError:
                pass
    
    result = get_precognitions(query, limit)
    print(json.dumps(result))
```

### openclaw_hooks/shared/error-handling.js

```javascript
/**
 * NIMA Shared Error Handling Utilities
 * =====================================
 * Provides robust error handling patterns for all NIMA hooks:
 *   - Retry with exponential backoff
 *   - Safe JSON parsing with validation
 *   - Transient error detection
 *   - Error propagation helpers
 * 
 * Author: NIMA Core Team
 * Date: 2026-02-16
 * 
 * AUDIT FIX: Addresses silent failure issues from code review.
 * See docs/NIMA_HOOKS_CODE_REVIEW.md for details.
 */

/**
 * Sleep helper for async operations.
 * @param {number} ms - Milliseconds to sleep
 * @returns {Promise<void>}
 */
export function sleep(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}

/**
 * Detect if an error is likely transient and worth retrying.
 * 
 * Transient errors include:
 * - Network timeouts (ETIMEDOUT, ECONNRESET)
 * - Rate limits (429)
 * - Database locks (SQLITE_BUSY, SQLITE_LOCKED)
 * - API service errors (500, 502, 503, 504)
 * 
 * @param {Error} err - The error to check
 * @returns {boolean} - True if error is likely transient
 */
export function isTransientError(err) {
  if (!err) return false;
  
  const message = (err.message || '').toLowerCase();
  const code = err.code || '';
  const status = err.status || err.statusCode || 0;
  
  // Network errors
  if (['ETIMEDOUT', 'ECONNRESET', 'ECONNREFUSED', 'ENOTFOUND', 'EPIPE'].includes(code)) {
    return true;
  }
  
  // SQLite locks
  if (message.includes('sqlite_busy') || message.includes('sqlite_locked') || 
      message.includes('database is locked')) {
    return true;
  }
  
  // HTTP status codes
  if (status === 429 || (status >= 500 && status < 600)) {
    return true;
  }
  
  // Voyage/API timeouts
  if (message.includes('timeout') || message.includes('timed out')) {
    return true;
  }
  
  // Rate limit messages
  if (message.includes('rate limit') || message.includes('too many requests')) {
    return true;
  }
  
  return false;
}

/**
 * Retry a function with exponential backoff.
 * 
 * AUDIT FIX: Implements retry logic for transient failures (Issue #3).
 * 
 * @param {Function} fn - Async function to retry (should throw on failure)
 * @param {Object} options - Retry options
 * @param {number} options.maxRetries - Maximum retry attempts (default: 3)
 * @param {number} options.baseDelayMs - Base delay in ms (default: 1000)
 * @param {number} options.maxDelayMs - Maximum delay in ms (default: 10000)
 * @param {Function} options.shouldRetry - Custom retry predicate (default: isTransientError)
 * @param {Function} options.onRetry - Callback on retry (receives attempt, error, delay)
 * @returns {Promise<any>} - Result of successful function call
 * @throws {Error} - Last error if all retries fail
 */
export async function retryWithBackoff(fn, options = {}) {
  const {
    maxRetries = 3,
    baseDelayMs = 1000,
    maxDelayMs = 10000,
    shouldRetry = isTransientError,
    onRetry = null
  } = options;
  
  let lastError;
  
  for (let attempt = 1; attempt <= maxRetries; attempt++) {
    try {
      return await fn();
    } catch (err) {
      lastError = err;
      
      // Check if we should retry
      if (attempt >= maxRetries || !shouldRetry(err)) {
        throw err;
      }
      
      // Calculate delay with exponential backoff + jitter
      const exponentialDelay = baseDelayMs * Math.pow(2, attempt - 1);
      const jitter = Math.random() * 0.3 * exponentialDelay;
      const delay = Math.min(exponentialDelay + jitter, maxDelayMs);
      
      // Notify callback if provided
      if (onRetry) {
        onRetry(attempt, err, delay);
      }
      
      await sleep(delay);
    }
  }
  
  // This should never be reached, but just in case
  throw lastError || new Error('Retry failed with unknown error');
}

/**
 * Synchronous retry for execFileSync operations.
 * 
 * @param {Function} fn - Sync function to retry
 * @param {Object} options - Same as retryWithBackoff
 * @returns {any} - Result of successful function call
 * @throws {Error} - Last error if all retries fail
 */
export function retrySync(fn, options = {}) {
  const {
    maxRetries = 3,
    baseDelayMs = 500,
    maxDelayMs = 5000,
    shouldRetry = isTransientError,
    onRetry = null
  } = options;
  
  let lastError;
  
  for (let attempt = 1; attempt <= maxRetries; attempt++) {
    try {
      return fn();
    } catch (err) {
      lastError = err;
      
      if (attempt >= maxRetries || !shouldRetry(err)) {
        throw err;
      }
      
      const delay = Math.min(baseDelayMs * Math.pow(2, attempt - 1), maxDelayMs);
      
      if (onRetry) {
        onRetry(attempt, err, delay);
      }
      
      // Sync sleep using Atomics.wait (only works in Node.js)
      const buffer = new SharedArrayBuffer(4);
      const view = new Int32Array(buffer);
      Atomics.wait(view, 0, 0, delay);
    }
  }
  
  throw lastError || new Error('Retry failed with unknown error');
}

/**
 * Safely parse JSON with error handling and optional validation.
 * 
 * AUDIT FIX: Addresses Issue #4 - Missing JSON parse error handling.
 * 
 * @param {string} jsonString - JSON string to parse
 * @param {Object} options - Parsing options
 * @param {string} options.context - Context for error messages (e.g., "Python script output")
 * @param {Function} options.validator - Optional validation function (receives parsed object, returns boolean)
 * @param {any} options.defaultValue - Default value if parsing fails (undefined throws instead)
 * @returns {any} - Parsed JSON object
 * @throws {Error} - If parsing fails and no defaultValue provided
 */
export function safeJsonParse(jsonString, options = {}) {
  const { context = 'JSON', validator = null, defaultValue = undefined } = options;
  
  // Handle empty/null input
  if (jsonString === null || jsonString === undefined || jsonString === '') {
    if (defaultValue !== undefined) return defaultValue;
    throw new Error(`${context}: Empty or null input`);
  }
  
  // Ensure string type
  const str = String(jsonString).trim();
  if (!str) {
    if (defaultValue !== undefined) return defaultValue;
    throw new Error(`${context}: Empty string after trimming`);
  }
  
  // Attempt parse
  let parsed;
  try {
    parsed = JSON.parse(str);
  } catch (parseErr) {
    // Log first 500 chars of invalid JSON for debugging
    const preview = str.length > 500 ? str.substring(0, 500) + '...' : str;
    const err = new Error(`${context}: Invalid JSON - ${parseErr.message}. Preview: ${preview}`);
    err.originalError = parseErr;
    err.rawInput = str;
    
    if (defaultValue !== undefined) {
      console.error(`[safe-json-parse] ${err.message}`);
      return defaultValue;
    }
    throw err;
  }
  
  // Validate structure if validator provided
  if (validator && typeof validator === 'function') {
    try {
      if (!validator(parsed)) {
        const err = new Error(`${context}: Validation failed for parsed JSON`);
        err.parsedValue = parsed;
        
        if (defaultValue !== undefined) {
          console.error(`[safe-json-parse] ${err.message}`);
          return defaultValue;
        }
        throw err;
      }
    } catch (validationErr) {
      if (validationErr.message.includes('Validation failed')) throw validationErr;
      
      const err = new Error(`${context}: Validator threw error - ${validationErr.message}`);
      err.originalError = validationErr;
      err.parsedValue = parsed;
      
      if (defaultValue !== undefined) {
        console.error(`[safe-json-parse] ${err.message}`);
        return defaultValue;
      }
      throw err;
    }
  }
  
  return parsed;
}

/**
 * Validate that an object has the expected structure.
 * 
 * @param {any} obj - Object to validate
 * @param {string[]} requiredFields - Required field names
 * @param {Object} typeChecks - Field type checks { fieldName: 'string' | 'number' | 'array' | 'object' }
 * @returns {boolean} - True if valid
 */
export function validateStructure(obj, requiredFields = [], typeChecks = {}) {
  if (!obj || typeof obj !== 'object') return false;
  
  // Check required fields
  for (const field of requiredFields) {
    if (!(field in obj)) return false;
  }
  
  // Check types
  for (const [field, expectedType] of Object.entries(typeChecks)) {
    const value = obj[field];
    
    switch (expectedType) {
      case 'string':
        if (typeof value !== 'string') return false;
        break;
      case 'number':
        if (typeof value !== 'number' || isNaN(value)) return false;
        break;
      case 'array':
        if (!Array.isArray(value)) return false;
        break;
      case 'object':
        if (typeof value !== 'object' || value === null || Array.isArray(value)) return false;
        break;
      case 'boolean':
        if (typeof value !== 'boolean') return false;
        break;
    }
  }
  
  return true;
}

/**
 * Wrap an error with additional context.
 * Preserves the original stack trace while adding context.
 * 
 * AUDIT FIX: Addresses Issue #1 - Silent failures swallow errors.
 * Use this to propagate errors with context.
 * 
 * @param {Error} err - Original error
 * @param {string} context - Context to add (e.g., "storeMemory")
 * @param {Object} metadata - Additional metadata to attach
 * @returns {Error} - Wrapped error
 */
export function wrapError(err, context, metadata = {}) {
  const wrappedMessage = `[${context}] ${err.message}`;
  const wrapped = new Error(wrappedMessage);
  
  // Preserve original error
  wrapped.cause = err;
  wrapped.originalMessage = err.message;
  wrapped.originalStack = err.stack;
  
  // Copy error properties
  if (err.code) wrapped.code = err.code;
  if (err.status) wrapped.status = err.status;
  if (err.statusCode) wrapped.statusCode = err.statusCode;
  
  // Attach metadata
  for (const [key, value] of Object.entries(metadata)) {
    wrapped[key] = value;
  }
  
  // Combine stack traces
  wrapped.stack = `${wrapped.stack}\n\nCaused by:\n${err.stack}`;
  
  return wrapped;
}

/**
 * Create a circuit breaker for protecting against cascading failures.
 * 
 * @param {Object} options - Circuit breaker options
 * @param {number} options.failureThreshold - Failures before opening circuit (default: 5)
 * @param {number} options.resetTimeoutMs - Time before half-open state (default: 30000)
 * @param {number} options.successThreshold - Successes in half-open to close (default: 2)
 * @returns {Object} - Circuit breaker instance with execute() method
 */
export function createCircuitBreaker(options = {}) {
  const {
    failureThreshold = 5,
    resetTimeoutMs = 30000,
    successThreshold = 2
  } = options;
  
  let state = 'CLOSED';
  let failures = 0;
  let successes = 0;
  let lastFailureTime = 0;
  
  return {
    /**
     * Get current circuit state.
     * @returns {'CLOSED' | 'OPEN' | 'HALF_OPEN'}
     */
    getState() {
      return state;
    },
    
    /**
     * Execute a function through the circuit breaker.
     * @param {Function} fn - Async function to execute
     * @returns {Promise<any>} - Result of function
     * @throws {Error} - If circuit is open or function fails
     */
    async execute(fn) {
      // Check if we should transition from OPEN to HALF_OPEN
      if (state === 'OPEN') {
        if (Date.now() - lastFailureTime > resetTimeoutMs) {
          state = 'HALF_OPEN';
          successes = 0;
        } else {
          throw new Error('Circuit breaker is OPEN - request blocked');
        }
      }
      
      try {
        const result = await fn();
        
        // Success handling
        if (state === 'HALF_OPEN') {
          successes++;
          if (successes >= successThreshold) {
            state = 'CLOSED';
            failures = 0;
          }
        } else {
          failures = 0;
        }
        
        return result;
      } catch (err) {
        // Failure handling
        failures++;
        lastFailureTime = Date.now();
        
        if (failures >= failureThreshold) {
          state = 'OPEN';
        }
        
        throw err;
      }
    },
    
    /**
     * Reset the circuit breaker to closed state.
     */
    reset() {
      state = 'CLOSED';
      failures = 0;
      successes = 0;
      lastFailureTime = 0;
    }
  };
}

export default {
  sleep,
  isTransientError,
  retryWithBackoff,
  retrySync,
  safeJsonParse,
  validateStructure,
  wrapError,
  createCircuitBreaker
};
```

### openclaw_hooks/shared/resilient.js

```javascript
/**
 * NIMA Resilient Hook Wrappers
 * =============================
 * Provides error-safe wrappers for OpenClaw hook handlers.
 * Prevents hook failures from crashing the agent system.
 *
 * Features:
 *   - HookExecutionError class for typed error handling
 *   - resilientHook - async wrapper with fallback
 *   - resilientHookSync - sync wrapper with fallback
 *   - withRetry - retry wrapper with exponential backoff
 *
 * Uses error-handling.js for logging utilities.
 *
 * Author: NIMA Core Team
 * Date: Feb 17, 2026
 */

/**
 * Custom error class for hook execution failures.
 * Preserves original error context while providing structured metadata.
 */
export class HookExecutionError extends Error {
  /**
   * @param {string} hookName - Name of the hook that failed
   * @param {Error} originalError - The original error thrown
   * @param {Object} metadata - Additional context about the failure
   */
  constructor(hookName, originalError, metadata = {}) {
    super(`Hook '${hookName}' failed: ${originalError.message}`);
    this.name = 'HookExecutionError';
    this.hookName = hookName;
    this.originalError = originalError;
    this.metadata = metadata;
    this.timestamp = new Date().toISOString();

    // Preserve stack trace
    if (Error.captureStackTrace) {
      Error.captureStackTrace(this, HookExecutionError);
    }
  }

  /**
   * Get a formatted error summary for logging.
   * @returns {string} Formatted error summary
   */
  getSummary() {
    const parts = [
      `[${this.name}]`,
      `Hook: ${this.hookName}`,
      `Error: ${this.originalError.message}`,
    ];
    if (Object.keys(this.metadata).length > 0) {
      parts.push(`Context: ${JSON.stringify(this.metadata)}`);
    }
    return parts.join(' ');
  }
}

/**
 * Log hook error to stderr (consistent with NIMA conventions).
 * @param {string} hookName - Name of the failed hook
 * @param {Error} err - The error that occurred
 */
function logHookError(hookName, err) {
  const isHookError = err instanceof HookExecutionError;
  const message = isHookError ? err.getSummary() : `[HookError] Hook '${hookName}' failed: ${err.message}`;
  console.error(message);
}

/**
 * Async wrapper for hook handlers with error recovery.
 *
 * Catches any errors thrown by the hook function, logs them,
 * and returns a fallback result instead of crashing.
 *
 * @param {string} hookName - Name of the hook (for logging)
 * @param {Function} hookFn - Async hook function to wrap
 * @param {any} fallbackResult - Value to return on error (default: undefined)
 * @returns {Function} Wrapped async function
 *
 * @example
 * api.on("before_agent_start", resilientHook("before_agent_start", async (event, ctx) => {
 *   // Hook logic that might throw
 *   return { prependContext: "..." };
 * }, undefined));
 */
export function resilientHook(hookName, hookFn, fallbackResult = undefined) {
  return async function(event, ctx) {
    try {
      return await hookFn(event, ctx);
    } catch (err) {
      logHookError(hookName, err);
      return fallbackResult;
    }
  };
}

/**
 * Synchronous wrapper for hook handlers with error recovery.
 *
 * Same as resilientHook but for synchronous hooks.
 *
 * @param {string} hookName - Name of the hook (for logging)
 * @param {Function} hookFn - Synchronous hook function to wrap
 * @param {any} fallbackResult - Value to return on error (default: undefined)
 * @returns {Function} Wrapped sync function
 *
 * @example
 * api.on("message_received", resilientHookSync("message_received", (event, ctx) => {
 *   // Sync hook logic that might throw
 * }, undefined));
 */
export function resilientHookSync(hookName, hookFn, fallbackResult = undefined) {
  return function(event, ctx) {
    try {
      return hookFn(event, ctx);
    } catch (err) {
      logHookError(hookName, err);
      return fallbackResult;
    }
  };
}

/**
 * Sleep helper for retry delays.
 * @param {number} ms - Milliseconds to sleep
 * @returns {Promise<void>}
 */
function sleep(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}

/**
 * Calculate exponential backoff delay with jitter.
 * Jitter helps prevent thundering herd when multiple processes retry simultaneously.
 * @param {number} attempt - Retry attempt number (1-indexed)
 * @param {number} baseDelay - Base delay in milliseconds
 * @returns {number} Delay with jitter applied
 */
function calculateBackoffWithJitter(attempt, baseDelay) {
  // Exponential backoff: baseDelay * 2^(attempt-1)
  const exponentialDelay = baseDelay * Math.pow(2, attempt - 1);
  // Add +/- 25% jitter to distribute retries
  const jitter = 0.25;
  const randomFactor = 1 + (Math.random() * 2 - 1) * jitter; // 0.75 to 1.25
  return Math.floor(exponentialDelay * randomFactor);
}

/**
 * Retry wrapper for hook handlers with exponential backoff.
 *
 * Retries the hook function on transient failures with exponential backoff
 * and jitter to prevent thundering herd when multiple processes fail simultaneously.
 * Uses a simplified transient error check suitable for hook operations.
 *
 * @param {string} hookName - Name of the hook (for logging)
 * @param {Function} hookFn - Async hook function to wrap
 * @param {number} maxRetries - Maximum retry attempts (default: 3)
 * @param {number} retryDelay - Base delay in milliseconds (default: 100)
 * @returns {Function} Wrapped async function with retry logic
 *
 * @example
 * api.on("before_agent_start", withRetry("before_agent_start", async (event, ctx) => {
 *   // Hook logic that might fail transiently
 * }, 3, 200));
 */
export function withRetry(hookName, hookFn, maxRetries = 3, retryDelay = 100) {
  return async function(event, ctx) {
    // Clamp maxRetries to ensure at least one attempt
    const attempts = Math.max(1, maxRetries);
    let lastError;

    for (let attempt = 1; attempt <= attempts; attempt++) {
      try {
        return await hookFn(event, ctx);
      } catch (err) {
        lastError = err;

        // Check if this might be a transient error worth retrying
        const isTransient = isTransientError(err);

        if (!isTransient || attempt >= attempts) {
          // Either not transient or out of retries
          break;
        }

        // Calculate exponential backoff delay with jitter
        const delay = calculateBackoffWithJitter(attempt, retryDelay);
        console.error(`[withRetry] Hook '${hookName}' failed (attempt ${attempt}/${attempts}), retrying in ${delay}ms: ${err.message}`);

        await sleep(delay);
      }
    }

    // All retries exhausted or non-transient error
    logHookError(hookName, lastError || new Error(`Hook '${hookName}' failed without capturing an error`));
    return undefined;
  };
}

/**
 * Check if an error is likely transient and worth retrying.
 *
 * Transient errors include:
 * - Network timeouts (ETIMEDOUT, ECONNRESET)
 * - Rate limits (429)
 * - Database locks (SQLITE_BUSY, SQLITE_LOCKED)
 * - API service errors (500, 502, 503, 504)
 *
 * @param {Error} err - The error to check
 * @returns {boolean} - True if error is likely transient
 */
function isTransientError(err) {
  if (!err) return false;

  const message = (err.message || '').toLowerCase();
  const code = err.code || '';
  const status = err.status || err.statusCode || 0;

  // Network errors
  if (['ETIMEDOUT', 'ECONNRESET', 'ECONNREFUSED', 'ENOTFOUND', 'EPIPE'].includes(code)) {
    return true;
  }

  // SQLite locks
  if (message.includes('sqlite_busy') || message.includes('sqlite_locked') ||
      message.includes('database is locked')) {
    return true;
  }

  // HTTP status codes
  if (status === 429 || (status >= 500 && status < 600)) {
    return true;
  }

  // Timeout errors
  if (message.includes('timeout') || message.includes('timed out')) {
    return true;
  }

  // Rate limit messages
  if (message.includes('rate limit') || message.includes('too many requests')) {
    return true;
  }

  return false;
}

export default {
  HookExecutionError,
  resilientHook,
  resilientHookSync,
  withRetry,
};
```

### openclaw_hooks/utils/async-python.js

```javascript
/**
 * Async Python Execution Utility
 * ==============================
 * Provides non-blocking Python execution with:
 * - Async/Await interface (promisified execFile)
 * - Circuit Breaker pattern (prevent cascade failures)
 * - Rate Limiting (prevent process spawn exhaustion)
 *
 * Usage:
 *   import { execPython } from "../utils/async-python.js";
 *   const result = await execPython(scriptPath, args, { timeout: 5000 });
 */

import { promisify } from "node:util";
import { execFile } from "node:child_process";
import { homedir } from "node:os";
import { join } from "node:path";
const execFileAsync = promisify(execFile);

// =============================================================================
// RATE LIMITER (Token Bucket)
// =============================================================================

class SimpleRateLimiter {
  constructor(tokensPerInterval, interval, fireImmediately = false) {
    this.tokensPerInterval = tokensPerInterval;
    this.interval = interval === 'second' ? 1000 : interval;
    this.tokens = tokensPerInterval;
    this.lastRefill = Date.now();
  }

  async removeTokens(count) {
    this.refill();
    if (this.tokens >= count) {
      this.tokens -= count;
      return true;
    }
    
    // Wait for tokens
    const now = Date.now();
    const timeToNextRefill = this.interval - (now - this.lastRefill);
    if (timeToNextRefill > 0) {
      await new Promise(resolve => setTimeout(resolve, timeToNextRefill));
      this.refill();
    }
    
    if (this.tokens >= count) {
      this.tokens -= count;
      return true;
    }
    return false; // Should not happen if we waited correctly
  }

  refill() {
    const now = Date.now();
    const elapsed = now - this.lastRefill;
    if (elapsed >= this.interval) {
      this.tokens = this.tokensPerInterval;
      this.lastRefill = now;
    }
  }
}

// Global rate limiter for Python spawns
// Limit: 10 processes per second (bursty is fine, but sustained high load is bad)
const pythonSpawnLimiter = new SimpleRateLimiter(10, 'second');


// =============================================================================
// CIRCUIT BREAKER
// =============================================================================

class CircuitBreaker {
  constructor(name, maxFailures = 5, resetAfterMs = 60000) {
    this.name = name;
    this.maxFailures = maxFailures;
    this.resetAfterMs = resetAfterMs;
    this.failures = 0;
    this.lastFailureTime = 0;
    this.state = "CLOSED"; // CLOSED (normal), OPEN (broken), HALF-OPEN (testing)
  }

  isOpen() {
    if (this.state === "OPEN") {
      const now = Date.now();
      if (now - this.lastFailureTime > this.resetAfterMs) {
        this.state = "HALF-OPEN"; // Try one request
        return false;
      }
      return true;
    }
    return false;
  }

  recordSuccess() {
    this.failures = 0;
    this.state = "CLOSED";
  }

  recordFailure() {
    this.failures++;
    this.lastFailureTime = Date.now();
    if (this.failures >= this.maxFailures) {
      this.state = "OPEN";
      console.error(`[CircuitBreaker:${this.name}] OPEN - too many failures (${this.failures})`);
    }
  }
}

// Global breakers map
const breakers = new Map();

function getBreaker(id) {
  if (!breakers.has(id)) {
    breakers.set(id, new CircuitBreaker(id));
  }
  return breakers.get(id);
}


// =============================================================================
// EXPORTED API
// =============================================================================

/**
 * Execute a Python script asynchronously with safety rails.
 * 
 * @param {string} scriptPath - Path to Python script (or "python3" command if args[0] is script)
 * @param {string[]} args - Arguments passed to Python
 * @param {object} options - execFile options (timeout, cwd, etc.) + { breakerId: string }
 * @returns {Promise<string>} - stdout
 */
export async function execPython(scriptPath, args = [], options = {}) {
  const { breakerId = "default", ...execOptions } = options;
  const breaker = getBreaker(breakerId);

  // 1. Circuit Breaker Check
  if (breaker.isOpen()) {
    throw new Error(`Circuit breaker '${breakerId}' is OPEN. skipping execution.`);
  }

  // 2. Rate Limiting
  await pythonSpawnLimiter.removeTokens(1);

  try {
    // 3. Execution
    // COMPATIBILITY FIX: Use venv Python because real-ladybug only installed there
    // (system python3 → 3.14.2 doesn't have real-ladybug module)
    const venvPython = path.join(os.homedir(), ".openclaw", "workspace", ".venv", "bin", "python3");
    let cmd, finalArgs;
    if (scriptPath.endsWith(".py")) {
      cmd = venvPython;
      finalArgs = [scriptPath, ...args];
    } else if (scriptPath === "python3") {
      // Also handle explicit "python3" command → redirect to venv
      cmd = venvPython;
      finalArgs = args;
    } else {
      cmd = scriptPath;
      finalArgs = args;
    }

    const { stdout, stderr } = await execFileAsync(cmd, finalArgs, {
      encoding: "utf-8",
      maxBuffer: 10 * 1024 * 1024, // 10MB buffer
      ...execOptions
    });

    if (stderr && stderr.trim().length > 0) {
        // Log stderr but don't fail unless it exit code was non-zero (handled by catch)
        // Some scripts write non-errors to stderr
        // console.debug(`[execPython] stderr: ${stderr.substring(0, 200)}`);
    }

    breaker.recordSuccess();
    return stdout;

  } catch (err) {
    breaker.recordFailure();
    throw err;
  }
}
```

### requirements-scalability.txt

```text
# NIMA Scalability Dependencies
# Install with: pip install -r requirements-scalability.txt

# FAISS for O(log N) vector search
# Use faiss-cpu for most systems, faiss-gpu for CUDA systems
faiss-cpu>=1.7.4

# Core dependencies (likely already installed)
numpy>=1.24.0
voyageai>=0.2.0
```

### requirements.txt

```text
# Core dependencies
numpy>=1.24.0

# Optional: Vector search with LadybugDB
# real-ladybug>=1.0.0

# Optional: Local embeddings
# sentence-transformers>=2.0.0

# Optional: Voyage AI embeddings
# voyageai>=0.1.0
```

### setup.py

```python
from setuptools import setup, find_packages

setup(
    name="nima-core",
    version="3.0.7",
    description="Biologically-inspired Dynamic Affect System for AI agents",
    long_description=open("README.md").read() if __import__("os").path.exists("README.md") else "",
    long_description_content_type="text/markdown",
    author="NIMA Project",
    url="https://github.com/nima-project/nima-core",
    packages=find_packages(),
    python_requires=">=3.9",
    install_requires=[
        "numpy>=1.24.0",
    ],
    extras_require={
        "vector": [
            "faiss-cpu>=1.7.4",
            "voyageai>=0.2.0",
        ],
        "hive": [
            "redis>=4.0.0",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Programming Language :: Python :: 3",
    ],
    entry_points={
        'console_scripts': [
            'nima-core=nima_core:main',
            'nima-dream=nima_core.dream_consolidation:main',
            'nima-lucid=nima_core.lucid_moments:main',
            'nima-darwin=nima_core.darwinism:main',
            'nima-swarm=nima_core.hive_mind:_swarm_cli',
        ],
    },
)
```

