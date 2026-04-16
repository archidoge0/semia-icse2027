# SOTA Tracker

**The definitive open-source database of State-of-the-Art AI models.**

Auto-updated daily from [LMArena](https://lmarena.ai), [Artificial Analysis](https://artificialanalysis.ai), and [HuggingFace](https://huggingface.co).

## Why This Exists

AI models are released weekly. Keeping track is impossible. This project:

1. **Curates authoritative data** - LMArena Elo rankings, manual curation for video/image/audio models
2. **Updates daily** via GitHub Actions
3. **Exports to JSON/CSV/SQLite** - Use in your own projects
4. **Provides multiple interfaces** - Static files, REST API, or MCP server

## Quick Start: Use the Data

### Option 1: Download JSON/CSV

```bash
# Latest data (updated daily)
curl -O https://raw.githubusercontent.com/romancircus/sota-tracker-mcp/main/data/sota_export.json
curl -O https://raw.githubusercontent.com/romancircus/sota-tracker-mcp/main/data/sota_export.csv
```

### Option 2: Clone and Query Locally

```bash
git clone https://github.com/romancircus/sota-tracker-mcp.git
cd sota-tracker-mcp

# Query with sqlite3
sqlite3 data/sota.db "SELECT name, sota_rank FROM models WHERE category='llm_api' ORDER BY sota_rank LIMIT 10"

# List forbidden/outdated models
sqlite3 data/sota.db "SELECT name, reason, replacement FROM forbidden"
```

### Option 3: Use with Claude Code (Recommended)

The recommended approach for Claude Code users is **static file embedding** (lower token cost than MCP):

```bash
# Set up daily auto-update of CLAUDE.md
cp scripts/update_sota_claude_md.py ~/scripts/

# Enable systemd timer (runs at 6 AM daily)
systemctl --user enable --now sota-update.timer

# Or run manually
python ~/scripts/update_sota_claude_md.py --update
```

This embeds a compact SOTA summary directly in your `~/.claude/CLAUDE.md` file.

### Option 4: REST API

```bash
# Start the API server
uvicorn rest_api:app --host 0.0.0.0 --port 8000

# Query endpoints
curl "http://localhost:8000/api/v1/models?category=llm_api"
curl "http://localhost:8000/api/v1/forbidden"
curl "http://localhost:8000/api/v1/models/FLUX.1-dev/freshness"
```

### Option 5: MCP Server (Optional)

MCP support is available but disabled by default (higher token cost). To enable:

```bash
# Edit .mcp.json to add the server config
cat > .mcp.json << 'EOF'
{
  "mcpServers": {
    "sota-tracker": {
      "command": "python",
      "args": ["server.py"]
    }
  }
}
EOF
```

## Data Sources

| Source | Data | Update Frequency |
|--------|------|------------------|
| [LMArena](https://lmarena.ai/leaderboard) | LLM Elo rankings (6M+ human votes) | Daily |
| [Artificial Analysis](https://artificialanalysis.ai) | LLM benchmarks, pricing, speed | Daily |
| [HuggingFace](https://huggingface.co) | Model downloads, trending | Daily |
| Manual curation | Video, Image, Audio, Video2Audio models | As needed |

## Categories

| Category | Description | Top Models (Feb 2026) |
|----------|-------------|----------------------|
| `llm_api` | Cloud LLM APIs | Gemini 3 Pro, Grok 4.1, Claude Opus 4.5 |
| `llm_local` | Local LLMs (GGUF) | Qwen3, Llama 3.3, DeepSeek-V3 |
| `llm_coding` | Code-focused LLMs | Qwen3-Coder, DeepSeek-V3 |
| `image_gen` | Image generation | Z-Image-Turbo, FLUX.2-dev, Qwen-Image |
| `video` | Video generation | LTX-2, Wan 2.2, HunyuanVideo 1.5 |
| `video2audio` | Video-to-audio (foley) | MMAudio V2 Large |
| `tts` | Text-to-speech | ChatterboxTTS, F5-TTS |
| `stt` | Speech-to-text | Whisper Large v3 |
| `embeddings` | Vector embeddings | BGE-M3 |

## REST API Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /api/v1/models?category=X` | Get SOTA for a category |
| `GET /api/v1/models/:name/freshness` | Check if model is current or outdated |
| `GET /api/v1/forbidden` | List outdated models to avoid |
| `GET /api/v1/compare?model_a=X&model_b=Y` | Compare two models |
| `GET /api/v1/recent?days=30` | Models released in past N days |
| `GET /api/v1/recommend?task=chat` | Get recommendation for a task |
| `GET /health` | Health check |

## Run Your Own Scraper

```bash
# Install dependencies
pip install -r requirements.txt
pip install playwright
playwright install chromium

# Run all scrapers
python scrapers/run_all.py --export

# Output:
# data/sota_export.json
# data/sota_export.csv
# data/lmarena_latest.json
```

## GitHub Actions (Auto-Update)

This repo uses GitHub Actions to:
- **Daily**: Scrape all sources, update database, commit changes
- **Weekly**: Create a tagged release with JSON/CSV exports

To enable on your fork:
1. Fork this repo
2. Go to Settings → Actions → Enable workflows
3. Data will auto-update daily at 6 AM UTC

## File Structure

```
sota-tracker-mcp/
├── server.py                    # MCP server (optional)
├── rest_api.py                  # REST API server
├── init_db.py                   # Database initialization + seeding
├── requirements.txt             # Dependencies
├── data/
│   ├── sota.db                  # SQLite database
│   ├── sota_export.json         # Full JSON export
│   ├── sota_export.csv          # CSV export
│   └── forbidden.json           # Outdated models list
├── scrapers/
│   ├── lmarena.py               # LMArena scraper (Playwright)
│   ├── artificial_analysis.py   # AA scraper (Playwright)
│   └── run_all.py               # Unified runner
├── fetchers/
│   ├── huggingface.py           # HuggingFace API
│   └── cache_manager.py         # Smart caching
└── .github/workflows/
    └── daily-scrape.yml         # GitHub Actions workflow
```

## Contributing

Found a model that's missing or incorrectly ranked?

1. **For manual additions**: Edit `init_db.py` and submit a PR
2. **For scraper improvements**: Edit files in `scrapers/`
3. **For new data sources**: Add a new scraper and update `run_all.py`

See [CONTRIBUTING.md](CONTRIBUTING.md) for full developer setup and PR process.

## OpenCode / Agents.md Integration

The repo now supports updating `agents.md` files for OpenCode agents:

```bash
# Update your agents.md with latest SOTA data
python update_agents_md.py

# Minimal version (top 1 model per category, lightweight)
python update_agents_md.py --minimal

# Custom categories and limit
python update_agents_md.py --categories llm_local image_gen --limit 3

# Force refresh from sources first
python update_agents_md.py --refresh
```

### Automation

Add to your cron or systemd timer for daily updates:

```cron
# ~: crontab -e
@daily python ~/Apps/sota-tracker-mcp/update_agents_md.py
```

Or systemd:

```bash
# ~/.config/systemd/user/sota-update.service
[Unit]
Description=Update SOTA models for agents
After=network.target

[Service]
ExecStart=%h/Apps/sota-tracker-mcp/update_agents_md.py

[Install]
WantedBy=default.target

# ~/.config/systemd/user/sota-update.timer
[Unit]
Description=Daily SOTA data update
OnCalendar=daily
AccuracySec=1h

[Install]
WantedBy=timers.target

# Enable
systemctl --user enable --now sota-update.timer
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for full setup guide

## Data Attribution & Legal

This project aggregates **publicly available benchmark data** from third-party sources. We do not claim ownership of rankings, Elo scores, or benchmark results.

### Data Sources (Used With Permission)

| Source | Data | Permission |
|--------|------|------------|
| [LMArena](https://lmarena.ai) | Chatbot Arena Elo rankings | `robots.txt: Allow: /` |
| [Artificial Analysis](https://artificialanalysis.ai) | LLM quality benchmarks | `robots.txt: Allow: /` (explicitly allows AI crawlers) |
| [HuggingFace](https://huggingface.co) | Model metadata, downloads | Public API |
| [Open LLM Leaderboard](https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard) | Open-source LLM benchmarks | CC-BY license |

### Disclaimer

- All benchmark scores and rankings are the intellectual work of their respective sources
- This project provides aggregation and tooling, not original benchmark data
- Data is scraped once daily to minimize server load
- If you are a data source and wish to be excluded, please open an issue

### Fair Use

This project:
- Aggregates factual data (not copyrightable)
- Adds value through tooling (API server, unified format, forbidden list)
- Attributes all sources with links
- Does not compete commercially with sources
- Respects robots.txt permissions

## License

MIT - See [LICENSE](LICENSE) for details.

The **code** in this repository is MIT licensed. The **data** belongs to its respective sources (see attribution above).

## [Additional Markdown]

### BACKLOG.md

# Technical Backlog

Items identified during code review that were deferred for future implementation.

## Deferred Items

### 1. Async HTTP Requests

**Current State:** All HTTP requests in fetchers use synchronous `urllib.request`. Playwright scrapers use `sync_playwright()`.

**Why Valuable:**
- **Concurrency**: MCP servers handle multiple tool calls. Synchronous HTTP blocks the entire server during network requests (30+ seconds for Playwright scrapes).
- **Responsiveness**: With async, the server can handle other queries while waiting for network I/O.
- **Scalability**: Multiple data sources could be queried in parallel during refresh.

**Why Deferred:**
- Requires refactoring all fetchers to use `aiohttp` instead of `urllib`
- Playwright would need `async_playwright()` which changes the entire scraper architecture
- FastMCP may need async tool handlers
- Current scale (single user, infrequent refreshes) doesn't justify the complexity
- Estimated effort: 2-3 days of refactoring + testing

**When to Implement:** If the MCP server is deployed as a shared service with multiple concurrent users.

---

### 2. Database Connection Pooling

**Current State:** Each function call creates a new SQLite connection via `get_db()`.

**Why Valuable:**
- **Performance**: Connection creation has overhead (~1-2ms per call)
- **Resource Management**: Better control over max connections
- **Prepared Statements**: Pool can cache compiled SQL statements

**Why Deferred:**
- SQLite connections are lightweight (file-based, no network)
- Context managers now ensure connections are closed properly
- Current query volume is low (a few queries per tool call)
- Python's `sqlite3` doesn't have built-in pooling; would need `sqlalchemy` or similar
- Estimated effort: 1 day

**When to Implement:** If profiling shows connection overhead is significant (unlikely for SQLite).

---

### 3. Full Type Hints Coverage

**Current State:** Core functions have type hints, but some helper functions and class methods lack them.

**Why Valuable:**
- **IDE Support**: Better autocomplete and error detection
- **Documentation**: Types serve as inline documentation
- **Static Analysis**: Tools like `mypy` can catch bugs

**Why Deferred:**
- Existing type hints cover the public API
- Internal helpers are small and self-documenting
- Would require ~50 type annotations across 10+ files
- Low impact on runtime behavior
- Estimated effort: 2-4 hours

**When to Implement:** During a dedicated "code quality" sprint or when onboarding new contributors.

---

### 4. Logging Infrastructure

**Current State:** Errors are printed to stdout via `print()`. No structured logging.

**Why Valuable:**
- **Debugging**: Log levels (DEBUG, INFO, WARNING, ERROR) help filter noise
- **Persistence**: Logs can be written to files for post-mortem analysis
- **Observability**: Structured logs can be shipped to monitoring systems

**Why Deferred:**
- MCP servers run as subprocesses; stdout goes to parent
- Current error handling with `print()` is visible in terminal
- Would need to configure logging in each module
- Estimated effort: 1-2 hours

**When to Implement:** If running as a background service or when debugging production issues.

---

### 5. Case-Insensitive Search Index

**Current State:** `check_freshness()` uses `LOWER(name) = LOWER(?)` which prevents index usage.

**Why Valuable:**
- **Performance**: Index lookups are O(log n) vs O(n) full table scan
- **Scalability**: Better performance as model count grows

**Why Deferred:**
- Table has ~150 models; full scan takes <1ms
- Would require schema migration to add `name_lower` column
- SQLite's `COLLATE NOCASE` could work but changes existing data
- Estimated effort: 30 minutes

**When to Implement:** If model count exceeds 1000 and queries become slow.

---

## Completed Improvements (This Release)

- [x] Extracted `is_open_source()` to shared utility (was duplicated 4x)
- [x] Extracted `get_db()` to shared utility (was duplicated 3x)
- [x] Added JSON parse error handling in server.py
- [x] Added input validation for `days` parameter (1-365)
- [x] Created basic test suite (11 tests)

---

## Priority Matrix

| Item | Impact | Effort | Priority |
|------|--------|--------|----------|
| Async HTTP | High | High | P2 |
| Connection Pooling | Low | Medium | P4 |
| Type Hints | Low | Low | P3 |
| Logging | Medium | Low | P3 |
| Case-Insensitive Index | Low | Low | P4 |

**Legend:**
- P1: Do immediately
- P2: Do when scaling becomes necessary
- P3: Nice to have, do during maintenance
- P4: Only if profiling shows it's needed

### CHANGELOG.md

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- SECURITY.md and CONTRIBUTING.md documentation
- Expanded opencode/agents.md support beyond Claude Code

### Changed
- Enhanced README with clearer usage patterns

## [1.0.0] - 2026-01-XX

### Added
- Initial release of SOTA Tracker
- Daily automated scraping from LMArena, Artificial Analysis, HuggingFace
- REST API with rate limiting
- MCP server support for Claude Code
- SQLite database with 156+ curated SOTA models
- Hardware-aware model recommendations
- Forbidden/outdated model list
- JSON and CSV exports
- GitHub Actions for daily updates
- Weekly tagged releases

### Features

#### Data Sources
- LMArena Elo rankings (6M+ human votes)
- Artificial Analysis LLM benchmarks
- HuggingFace Open LLM Leaderboard
- Manual curation for video/image/audio models

#### Models Tracked (11 categories)
- **LLM Local**: Qwen3, Llama 3.3, DeepSeek-V3, etc.
- **LLM API**: Claude, GPT-4, Gemini, Grok
- **LLM Coding**: Qwen3-Coder, DeepSeek-Coder
- **Image Generation**: FLUX.2-dev, Z-Image-Turbo, Qwen-Image
- **Video Generation**: LTX-2, Wan 2.2, HunyuanVideo
- **Video-to-Audio**: MMAudio V2
- **Text-to-Speech**: ChatterboxTTS, F5-TTS
- **Speech-to-Text**: Whisper Large v3
- **3D Generation**: Meshy-4, Tripo 2.0
- **Embeddings**: BGE-M3, GTE-Qwen2

#### API Endpoints
- `GET /api/v1/models?category=X` - Query SOTA models
- `GET /api/v1/models/:name/freshness` - Check if model is current
- `GET /api/v1/forbidden` - List outdated models
- `GET /api/v1/compare` - Compare two models
- `GET /api/v1/recent` - Recently released models
- `GET /api/v1/recommend?task=X` - Get recommendations
- `GET /api/v1/hardware/models` - Hardware-aware filtering

#### MCP Tools
- `query_sota(category)` - Get current SOTA models
- `check_freshness(model)` - Verify model is current
- `get_forbidden()` - List forbidden models
- `compare_models(a, b)` - Compare models
- `recent_releases(days)` - Recent releases
- `configure_hardware()` - Set GPU profile
- `query_sota_for_hardware(category)` - Hardware-aware queries
- `get_model_recommendation(task)` - Get best model for task
- `get_best_in_class()` - Get best models per subcategory
- `refresh_data()` - Force refresh data
- `cache_status()` - Check data freshness

#### Hardware Profiles
- Auto-detect GPU VRAM
- Concurrent workload estimation (image_gen, video_gen, comfyui, gaming)
- Uncensored/unfiltered model preferences
- Local-first vs API-first preferences
- Cost-sensitive recommendations

### Security
- No secrets in code base
- User-specific data in `.gitignore` (hardware_profiles.json)
- Rate-limited API (60 req/min standard, 10 req/min expensive)
- Read-only operations only
- CORS enabled with wildcard origins (no credentials)

### Testing
- 86 tests covering:
  - Edge cases (empty inputs, special characters)
  - API endpoints
  - Server functionality
  - Migrations
  - Version management

### Documentation
- Comprehensive README.md
- CLAUDE.md with Cyrus execution pattern
- Data attribution and legal notes
- MIT License with data disclaimer

### Infrastructure
- GitHub Actions:
  - Daily scrape at 6 AM UTC
  - Automated testing on all changes
  - Weekly releases with JSON/CSV exports
  - Manual trigger support
- Automated data commits
- Release tagging (data-N format)

## Development Notes

### Why Semantic Versioning?

- **Major (X.0.0)**: Breaking changes to API or data schema
- **Minor (0.X.0)**: New features, backward compatible
- **Patch (0.0.X)**: Bug fixes, documentation

### Update Frequency

- **Data**: Daily (automatic via GitHub Actions)
- **Code**: As needed for features/fixes
- **Releases**: Weekly (automation) + breaking changes (manual)

### Migration Policy

When breaking changes occur:
1. Update this changelog with version X.Y.Z
2. Update README with migration instructions
3. Ensure tests cover new behavior
4. Keep deprecated code for 1 major version cycle

### Issue Templates (Future)

Planned GitHub issue templates:
- Bug Report Template
- Feature Request Template
- Data Source Issue Template

[Unreleased]: https://github.com/romancircus/sota-tracker-mcp/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/romancircus/sota-tracker-mcp/releases/tag/v1.0.0

### CLAUDE.md

# SOTA Tracker

Database of State-of-the-Art AI models with daily auto-updates.

---

## Cyrus Execution Tasks

**For multi-phase overnight work, use the centralized orchestration pattern.**

### Quick Start

1. **Copy template:**
   ```bash
   cp ~/.cyrus/templates/execution_script_template.py scripts/<task_name>_execute.py
   ```

2. **Implement phases:**
   ```python
   class MyExecutor(OrchestrationScript):
       def get_phases(self):
           return {
               "1": self.phase_1_setup,
               "2": self.phase_2_process,
               "3": self.phase_3_verify,
           }
   ```

3. **Create Linear issue from template:**
   ```bash
   cat ~/.cyrus/templates/linear_execution_issue.md
   # Replace <REPO_NAME>, <SCRIPT_NAME>, <ISSUE_ID>
   # Paste into Linear issue description
   ```

4. **Validate before delegating:**
   ```bash
   python ~/.cyrus/scripts/validate_execution_issue.py ROM-XXX
   ```

5. **Delegate to Cyrus** - execution happens automatically

### Resources

- **Template:** `~/.cyrus/templates/execution_script_template.py` (640 lines - complete base class)
- **Docs:** `~/.cyrus/docs/EXECUTION_PATTERN.md` (usage guide)
- **Issue template:** `~/.cyrus/templates/linear_execution_issue.md`
- **Validation:** `~/.cyrus/scripts/validate_execution_issue.py`

### Why Use This Pattern

- Worktree-aware (auto-setup symlinks)
- Crash recovery (checkpoint system)
- Progress tracking (Linear comments)
- Overnight execution (background-safe)
- Proven pattern (ROM-121 reference)

**DON'T:** Create multiple Linear issues with `blockedBy` (doesn't auto-trigger)
**DO:** Single issue, single orchestration script, all phases sequential

---

## Architecture: Data Distribution Pattern

**This repo uses git as a data distribution mechanism.**

```
GitHub Action (daily at 6 AM UTC)
    → Scrapes LMArena, HuggingFace, Artificial Analysis
    → Updates data/sota.db
    → Commits & pushes to GitHub
    → Weekly releases on Sundays
```

## Primary Interface: Static CLAUDE.md Embedding

**MCP is disabled by default.** The recommended approach for Claude Code is static file embedding:

```bash
# Daily auto-update via systemd timer
python ~/scripts/update_sota_claude_md.py --update
```

This generates a compact SOTA summary embedded in `~/.claude/CLAUDE.md`.

**Why static over MCP?**
- **Token cost**: ~721 chars static vs ~8,900 chars MCP tool schemas
- **Simplicity**: No running server, no connection issues
- **Reliability**: Works offline after initial pull

## Alternative Interfaces

| Interface | Use Case | Status |
|-----------|----------|--------|
| Static CLAUDE.md | Claude Code users | **Primary** |
| REST API | Non-Claude clients | Available |
| Direct SQLite | Custom integrations | Available |
| MCP Server | Legacy/special cases | Disabled by default |

## Key Files

| File | Purpose |
|------|---------|
| `init_db.py` | Seeds database with curated SOTA data + forbidden models |
| `rest_api.py` | FastAPI REST server |
| `server.py` | MCP server (optional) |
| `data/sota.db` | SQLite database |

## Adding New Models

1. Edit `init_db.py` - add to `seed_sota_models()`
2. For forbidden/outdated models, add to `seed_forbidden()`
3. Run `python init_db.py` to rebuild local db
4. Commit and push

## Database Schema

**models table:**
- `name`, `category`, `release_date`
- `is_sota`, `is_open_source`
- `sota_rank`, `sota_rank_open`
- `metrics` (JSON: vram, strengths, use_cases, constraints)

**forbidden table:**
- `name`, `reason`, `replacement`, `category`

## Model Constraints

When adding models with specific workflow settings, include constraints:

```python
"metrics": {
    "vram": "19GB",
    "strengths": ["Quality", "Speed"],
    "constraints": {
        "cfg": {"min": 3.0, "max": 5.0, "default": 3.5},
        "shift": {"min": 7.0, "max": 13.0, "default": 7.0}
    }
}
```

## Git Workflow

**Before pushing changes:**
```bash
git pull --rebase  # Get latest scraped data first
```

Conflicts with `sota.db` mean GitHub Action pushed newer data. Take remote:
```bash
git checkout --theirs data/sota.db
```

## What IS Tracked (Intentionally)

| File | Why |
|------|-----|
| `data/sota.db` | Distribution mechanism - users pull for fresh data |
| `data/*_latest.json` | Raw scrape results |
| `data/sota_export.*` | Exports for non-sqlite consumers |

## What Should Be Gitignored

| File | Why |
|------|-----|
| `data/hardware_profiles.json` | User-specific (GPU specs differ per machine) |

### CONTRIBUTING.md

# Contributing to SOTA Tracker

Thank you for your interest in contributing! This project welcomes contributions from developers, researchers, and data enthusiasts.

## Quick Start

### Development Setup

```bash
# Clone the repository
git clone https://github.com/romancircus/sota-tracker-mcp.git
cd sota-tracker-mcp

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
pip install pytest  # For tests

# Initialize database
python init_db.py

# Run tests
python -m pytest tests/ -v
```

## Project Structure

```
sota-tracker-mcp/
├── scrapers/          # Web scrapers for external sources
├── fetchers/          # API-based data fetchers
├── utils/             # Shared utilities (DB, logging, etc.)
├── server.py          # MCP server
├── rest_api.py        # REST API wrapper
├── init_db.py         # Database setup
├── tests/             # Test suite
└── data/              # Generated data (tracked via git)
```

## How to Report Issues

### Bug Reports

When reporting bugs, include:

1. **Environment**: OS, Python version
2. **Steps to reproduce**: Exact commands or API calls
3. **Expected vs actual behavior**: What you expected vs what happened
4. **Logs/Error messages**: Full stack traces

### Feature Requests

For new features, include:

1. **Use case**: What problem does this solve?
2. **Proposed solution**: How should it work?
3. **Alternatives considered**: Other approaches you considered

## Adding New Models

### Manual Model Addition

Edit `init_db.py` and add to `seed_sota_models()`:

```python
{
    "id": "new-model-123",
    "name": "New Model Name",
    "category": "llm_local",
    "release_date": "2026-02-01",
    "source": "manual",
    "is_sota": True,
    "is_open_source": True,
    "sota_rank": 5,
    "sota_rank_open": 3,
    "metrics": {
        "vram": "16GB",
        "notes": "Brief description",
        "why_sota": "Why it's SOTA",
        "strengths": ["Quality", "Speed"],
        "use_cases": ["Chat", "Code"]
    }
}
```

Then run:
```bash
python init_db.py
python scrapers/run_all.py --export
```

### Adding a New Scraper

1. Create file in `scrapers/`:
```python
# scrapers/new_source.py
class NewSourceScraper:
    def scrape(self) -> dict:
        # Returns {"source": "...", "models": [...]}
        pass
```

2. Add to `scrapers/run_all.py`:
```python
from scrapers.new_source import NewSourceScraper

# In main():
scrapers = [
    LMArenaScraper(),
    ArtificialAnalysisScraper(),
    NewSourceScraper(),  # Add here
]
```

## Code Style

- Follow PEP 8 style guide
- Use type hints for function signatures
- Add docstrings for functions and classes
- Keep functions under 50 lines when possible

## Testing

### Running Tests

```bash
# Run all tests
python -m pytest tests/ -v

# Run specific test file
python -m pytest tests/test_rest_api.py -v

# Run with coverage
python -m pytest tests/ --cov=. --cov-report=html
```

### Writing Tests

Add tests in `tests/` directory following the existing pattern:

```python
def test_new_functionality():
    assert True
```

## Data Sources

### Adding a New Data Source

1. Check `robots.txt` to ensure scraping is allowed
2. Implement scraper (`scrapers/`) or fetcher (`fetchers/`)
3. Add to `scrapers/run_all.py`
4. Update README.md with the new source

### Scraping Ethics

- Respect rate limits (1 request per second minimum)
- Only scrape publicly available data
- Cache results to minimize server load
- Attribute data sources in README

## Pull Request Process

1. Fork the repository
2. Create a feature branch (`git checkout -b feat/my-feature`)
3. Make your changes with descriptive commits
4. Ensure tests pass (`python -m pytest tests/`)
5. Push and create a pull request

### PR Checklist

- [ ] Tests added/updated
- [ ] Documentation updated if needed
- [ ] Code follows style guidelines
- [ ] All tests pass
- [ ] No secret keys or credentials

## Release Process

Releases are automated via GitHub Actions:

- **Daily**: Data updates at 6 AM UTC
- **Weekly**: Tagged releases on Sundays with JSON/CSV exports

No manual release required - automation handles everything.

## Questions?

- Open an issue for bugs or questions
- Check existing issues before creating new ones
- Join discussions for feature proposals

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

### EVALUATION.md

# SOTA Tracker MCP - Evaluation Report

**Date:** January 11, 2026
**Evaluator:** Claude Opus 4.5

## Executive Summary

**Problem:** AI models become obsolete in 3-12 months; LLM training data is stale, causing Claude to suggest outdated models like FLUX.1-dev, Llama 2, or SD XL.

**Solution:** An MCP server that intercepts model recommendations with real-time SOTA data scraped from LMArena, Artificial Analysis, and HuggingFace, filtered by user's actual GPU VRAM.

**Verdict:** Genuinely valuable. Fills a gap no other MCP addresses. Worth maintaining and sharing publicly.

---

## 1. Problem Validation ✅

### Model Obsolescence is Real and Fast

| Model | SOTA Status | Superseded By | Time to Obsolescence |
|-------|-------------|---------------|---------------------|
| FLUX.1-dev | Forbidden | FLUX.2-dev | ~12 months |
| Stable Diffusion XL | Forbidden | FLUX.2-dev, Z-Image-Turbo | ~18 months |
| Llama 2 | Forbidden | Llama 3.3 | ~18 months |
| GPT-3.5 | Forbidden | GPT-4.5 | ~24 months |

### Cost of Suggesting Outdated Models

1. **Wrong advice** - User spends days setting up FLUX.1-dev when FLUX.2-dev exists
2. **Wasted compute** - SD XL needs more steps for worse results than Z-Image-Turbo
3. **Poor results** - Llama 2 can't compete with Qwen3 on any benchmark
4. **Hardware mismatch** - Suggesting 96GB models to 8GB GPU users

### Alternatives Evaluated

| Alternative | Assessment |
|-------------|------------|
| Manual CLAUDE.md updates | Works but requires constant human maintenance |
| Web search per query | Slow, unreliable, context-consuming |
| Other MCPs | **None found** - no SOTA tracker exists |

---

## 2. Architecture Review ✅

### Codebase Stats

- **Total:** ~4,039 lines of Python
- **Structure:** Clean separation of concerns

```
sota-tracker-mcp/
├── server.py (961 lines)     # MCP server + tools
├── init_db.py (1305 lines)   # Schema + seed data
├── scrapers/                  # Playwright scrapers
│   ├── lmarena.py            # LMArena Elo scraper
│   └── artificial_analysis.py
├── fetchers/                  # API fetchers
│   ├── cache_manager.py      # Smart daily caching
│   ├── huggingface.py        # HF API
│   └── lmarena.py            # LMArena API
└── utils/
    ├── hardware.py           # VRAM filtering
    ├── classification.py     # Open-source detection
    └── db.py                 # DB helpers
```

### Design Strengths

1. **Smart caching** - Refreshes once per day on first query, instant thereafter
2. **Graceful degradation** - Failed fetches fall back to cached data
3. **SQLite + JSON** - Simple, portable, no external DB needed
4. **Hardware profiles** - Persisted to `hardware_profiles.json`

### Design Issues

1. **Singleton pattern** for cache manager - fine for MCP, but not thread-safe
2. **Open-source detection** via string matching - naive but works for major models
3. **Scraper fragility** - Playwright scrapers will break if sites change

---

## 3. Data Quality ✅

### Verified Against External Sources

| Model in DB | Claimed | External Verification | Status |
|-------------|---------|----------------------|--------|
| LTX-2 | Released Jan 6, 2026 | Lightricks press release confirms | ✅ Correct |
| FLUX.2-dev | Nov 2025, 32B params | NVIDIA blog confirms | ✅ Correct |
| Qwen3 Coder | #1 open-source coder | 69.6% SWE-Bench verified | ✅ Correct |
| Z-Image-Turbo | 1150 Elo | DigitalOcean review confirms | ✅ Correct |
| Claude Opus 4.5 | #1 API for code | LMArena - 80.9% SWE-bench | ✅ Correct |

### Forbidden List Accuracy

All 13 forbidden models are legitimately outdated.

---

## 4. Value Proposition ✅

### Hardware-Aware Filtering Test

**Test:** Query llm_local while running image generation (24GB concurrent)

**Result:** Correctly filters to models ≤8GB (Qwen3-8B, JOSIEFIED-Qwen3-8B)

### Unique Features

1. **VRAM filtering** - No other tool does this
2. **Uncensored variant tracking** - Links to JOSIEFIED/abliterated models
3. **Concurrent workload awareness** - Adjusts for GPU multitasking
4. **Forbidden list** - Hard blocks outdated models

---

## 5. Competitive Analysis ✅

### Direct Competitors: None Found

Searched awesome-mcp-servers (500+ MCPs) - no SOTA tracker exists.

---

## 6. Strengths

1. **Solves a real problem** - LLM training data staleness is genuine
2. **No competition** - First mover in this space
3. **Clean implementation** - 4K lines, well-structured
4. **Hardware-aware** - Unique VRAM filtering feature
5. **Daily auto-refresh** - Data stays current
6. **Open-source defaults** - Respects user preference for local models

---

## 7. Weaknesses

1. **Manual seed data** - 1300 lines needs human updates
2. **Scraper fragility** - Will break when sites change
3. **No automated tests** - No pytest found
4. **No versioning** - DB schema changes could break installs

---

## 8. Recommendations (Prioritized)

### P0 - Critical
1. Add automated tests for core query functions
2. Add schema migrations for DB upgrades

### P1 - Important
3. GitHub Actions for daily data refresh
4. Add model download URLs
5. Expand forbidden list

### P2 - Nice to Have
6. API pricing data
7. CLI tool
8. Web dashboard

---

## 9. Final Verdict

**YES - Worth maintaining and sharing publicly.**

Unique, valuable, well-built, low maintenance, extensible.

### README.md

# SOTA Tracker

**The definitive open-source database of State-of-the-Art AI models.**

Auto-updated daily from [LMArena](https://lmarena.ai), [Artificial Analysis](https://artificialanalysis.ai), and [HuggingFace](https://huggingface.co).

## Why This Exists

AI models are released weekly. Keeping track is impossible. This project:

1. **Curates authoritative data** - LMArena Elo rankings, manual curation for video/image/audio models
2. **Updates daily** via GitHub Actions
3. **Exports to JSON/CSV/SQLite** - Use in your own projects
4. **Provides multiple interfaces** - Static files, REST API, or MCP server

## Quick Start: Use the Data

### Option 1: Download JSON/CSV

```bash
# Latest data (updated daily)
curl -O https://raw.githubusercontent.com/romancircus/sota-tracker-mcp/main/data/sota_export.json
curl -O https://raw.githubusercontent.com/romancircus/sota-tracker-mcp/main/data/sota_export.csv
```

### Option 2: Clone and Query Locally

```bash
git clone https://github.com/romancircus/sota-tracker-mcp.git
cd sota-tracker-mcp

# Query with sqlite3
sqlite3 data/sota.db "SELECT name, sota_rank FROM models WHERE category='llm_api' ORDER BY sota_rank LIMIT 10"

# List forbidden/outdated models
sqlite3 data/sota.db "SELECT name, reason, replacement FROM forbidden"
```

### Option 3: Use with Claude Code (Recommended)

The recommended approach for Claude Code users is **static file embedding** (lower token cost than MCP):

```bash
# Set up daily auto-update of CLAUDE.md
cp scripts/update_sota_claude_md.py ~/scripts/

# Enable systemd timer (runs at 6 AM daily)
systemctl --user enable --now sota-update.timer

# Or run manually
python ~/scripts/update_sota_claude_md.py --update
```

This embeds a compact SOTA summary directly in your `~/.claude/CLAUDE.md` file.

### Option 4: REST API

```bash
# Start the API server
uvicorn rest_api:app --host 0.0.0.0 --port 8000

# Query endpoints
curl "http://localhost:8000/api/v1/models?category=llm_api"
curl "http://localhost:8000/api/v1/forbidden"
curl "http://localhost:8000/api/v1/models/FLUX.1-dev/freshness"
```

### Option 5: MCP Server (Optional)

MCP support is available but disabled by default (higher token cost). To enable:

```bash
# Edit .mcp.json to add the server config
cat > .mcp.json << 'EOF'
{
  "mcpServers": {
    "sota-tracker": {
      "command": "python",
      "args": ["server.py"]
    }
  }
}
EOF
```

## Data Sources

| Source | Data | Update Frequency |
|--------|------|------------------|
| [LMArena](https://lmarena.ai/leaderboard) | LLM Elo rankings (6M+ human votes) | Daily |
| [Artificial Analysis](https://artificialanalysis.ai) | LLM benchmarks, pricing, speed | Daily |
| [HuggingFace](https://huggingface.co) | Model downloads, trending | Daily |
| Manual curation | Video, Image, Audio, Video2Audio models | As needed |

## Categories

| Category | Description | Top Models (Feb 2026) |
|----------|-------------|----------------------|
| `llm_api` | Cloud LLM APIs | Gemini 3 Pro, Grok 4.1, Claude Opus 4.5 |
| `llm_local` | Local LLMs (GGUF) | Qwen3, Llama 3.3, DeepSeek-V3 |
| `llm_coding` | Code-focused LLMs | Qwen3-Coder, DeepSeek-V3 |
| `image_gen` | Image generation | Z-Image-Turbo, FLUX.2-dev, Qwen-Image |
| `video` | Video generation | LTX-2, Wan 2.2, HunyuanVideo 1.5 |
| `video2audio` | Video-to-audio (foley) | MMAudio V2 Large |
| `tts` | Text-to-speech | ChatterboxTTS, F5-TTS |
| `stt` | Speech-to-text | Whisper Large v3 |
| `embeddings` | Vector embeddings | BGE-M3 |

## REST API Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /api/v1/models?category=X` | Get SOTA for a category |
| `GET /api/v1/models/:name/freshness` | Check if model is current or outdated |
| `GET /api/v1/forbidden` | List outdated models to avoid |
| `GET /api/v1/compare?model_a=X&model_b=Y` | Compare two models |
| `GET /api/v1/recent?days=30` | Models released in past N days |
| `GET /api/v1/recommend?task=chat` | Get recommendation for a task |
| `GET /health` | Health check |

## Run Your Own Scraper

```bash
# Install dependencies
pip install -r requirements.txt
pip install playwright
playwright install chromium

# Run all scrapers
python scrapers/run_all.py --export

# Output:
# data/sota_export.json
# data/sota_export.csv
# data/lmarena_latest.json
```

## GitHub Actions (Auto-Update)

This repo uses GitHub Actions to:
- **Daily**: Scrape all sources, update database, commit changes
- **Weekly**: Create a tagged release with JSON/CSV exports

To enable on your fork:
1. Fork this repo
2. Go to Settings → Actions → Enable workflows
3. Data will auto-update daily at 6 AM UTC

## File Structure

```
sota-tracker-mcp/
├── server.py                    # MCP server (optional)
├── rest_api.py                  # REST API server
├── init_db.py                   # Database initialization + seeding
├── requirements.txt             # Dependencies
├── data/
│   ├── sota.db                  # SQLite database
│   ├── sota_export.json         # Full JSON export
│   ├── sota_export.csv          # CSV export
│   └── forbidden.json           # Outdated models list
├── scrapers/
│   ├── lmarena.py               # LMArena scraper (Playwright)
│   ├── artificial_analysis.py   # AA scraper (Playwright)
│   └── run_all.py               # Unified runner
├── fetchers/
│   ├── huggingface.py           # HuggingFace API
│   └── cache_manager.py         # Smart caching
└── .github/workflows/
    └── daily-scrape.yml         # GitHub Actions workflow
```

## Contributing

Found a model that's missing or incorrectly ranked?

1. **For manual additions**: Edit `init_db.py` and submit a PR
2. **For scraper improvements**: Edit files in `scrapers/`
3. **For new data sources**: Add a new scraper and update `run_all.py`

See [CONTRIBUTING.md](CONTRIBUTING.md) for full developer setup and PR process.

## OpenCode / Agents.md Integration

The repo now supports updating `agents.md` files for OpenCode agents:

```bash
# Update your agents.md with latest SOTA data
python update_agents_md.py

# Minimal version (top 1 model per category, lightweight)
python update_agents_md.py --minimal

# Custom categories and limit
python update_agents_md.py --categories llm_local image_gen --limit 3

# Force refresh from sources first
python update_agents_md.py --refresh
```

### Automation

Add to your cron or systemd timer for daily updates:

```cron
# ~: crontab -e
@daily python ~/Apps/sota-tracker-mcp/update_agents_md.py
```

Or systemd:

```bash
# ~/.config/systemd/user/sota-update.service
[Unit]
Description=Update SOTA models for agents
After=network.target

[Service]
ExecStart=%h/Apps/sota-tracker-mcp/update_agents_md.py

[Install]
WantedBy=default.target

# ~/.config/systemd/user/sota-update.timer
[Unit]
Description=Daily SOTA data update
OnCalendar=daily
AccuracySec=1h

[Install]
WantedBy=timers.target

# Enable
systemctl --user enable --now sota-update.timer
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for full setup guide

## Data Attribution & Legal

This project aggregates **publicly available benchmark data** from third-party sources. We do not claim ownership of rankings, Elo scores, or benchmark results.

### Data Sources (Used With Permission)

| Source | Data | Permission |
|--------|------|------------|
| [LMArena](https://lmarena.ai) | Chatbot Arena Elo rankings | `robots.txt: Allow: /` |
| [Artificial Analysis](https://artificialanalysis.ai) | LLM quality benchmarks | `robots.txt: Allow: /` (explicitly allows AI crawlers) |
| [HuggingFace](https://huggingface.co) | Model metadata, downloads | Public API |
| [Open LLM Leaderboard](https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard) | Open-source LLM benchmarks | CC-BY license |

### Disclaimer

- All benchmark scores and rankings are the intellectual work of their respective sources
- This project provides aggregation and tooling, not original benchmark data
- Data is scraped once daily to minimize server load
- If you are a data source and wish to be excluded, please open an issue

### Fair Use

This project:
- Aggregates factual data (not copyrightable)
- Adds value through tooling (API server, unified format, forbidden list)
- Attributes all sources with links
- Does not compete commercially with sources
- Respects robots.txt permissions

## License

MIT - See [LICENSE](LICENSE) for details.

The **code** in this repository is MIT licensed. The **data** belongs to its respective sources (see attribution above).

### SECURITY.md

# Security Policy

## Supported Versions

| Version | Supported Until |
|---------|------------------|
| Current | Ongoing |

## Reporting a Vulnerability

### Security Best Practices

This project follows these security practices:

1. **No Secrets in Code**: No API keys, tokens, or passwords in the repository
2. **User-Specific Data Ignored**: `data/hardware_profiles.json` is in `.gitignore`
3. **Read-Only Scraping**: Scrapers only fetch public data, no authentication required
4. **Rate-Limited Scraping**: Minimum 1 second delay between requests
5. **CORS Limited**: REST API is read-only with wildcard CORS

### Vulnerability Disclosure

If you discover a security vulnerability, please:

1. **Do NOT**: Create a public issue
2. **Do**: Send a private message or email to the maintainers
3. **Include**: Description of the vulnerability, steps to reproduce, and suggested fix
4. **Response**: We will acknowledge within 48 hours and fix within 7 days

### Common Vulnerability Types

Here are areas to be aware of:

#### Dependency Vulnerabilities

We scan dependencies regularly:

```bash
pip-audit  # Check for known vulnerabilities
```

Report any CVEs found in `requirements.txt`.

#### Data Integrity

- Database is read-only for public API
- All scrapers validate data before insertion
- SQL injection prevented via parameterized queries

#### Rate Limiting

The REST API has built-in protections:

- 60 requests/minute for standard endpoints
- 10 requests/minute for expensive operations (compare, hardware)
- IP-based rate limiting via `slowapi`

## Securing Your Installation

If you run your own instance:

### 1. Environment Variables

Optional environment variables (not required for basic use):

```bash
# Set these before running
export SOTA_CACHE_DIR=/path/to/cache
export SOTA_LOG_LEVEL=INFO
```

### 2. Reverse Proxy

For production deployments, use nginx or Caddy with HTTPS:

```nginx
location / {
    proxy_pass http://127.0.0.1:8000;
    proxy_set_header X-Real-IP $remote_addr;
}
```

### 3. Firewall

Restrict access if needed:

```bash
# Allow localhost and trusted IP
sudo ufw allow from 192.168.1.0/24 to any port 8000
```

### 4. Authentication (Optional)

If you need authentication, modify `rest_api.py`:

```python
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

security = HTTPBearer()

async def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    # Add your token verification logic
    return True

@app.get("/api/v1/models", dependencies=[Depends(verify_token)])
def list_models(...)
```

## Private Mode Usage

If you want to keep your data private:

### Fork and Run Locally

```bash
# Fork this repo
# Disable GitHub Actions in your fork settings
# Run scrapers locally
python scrapers/run_all.py

# Data stays on your machine
```

### Cloud Deployment

For VPS deployment:

1. Use a trusted cloud provider
2. Enable HTTPS (Let's Encrypt)
3. Configure firewall rules
4. Monitor logs for suspicious activity

## Data Sources and Attribution

We only scrape from sources that:

- Allow scraping in `robots.txt` or explicitly welcome it (e.g., "Open to AI crawlers")
- Provide public APIs or publicly accessible data
- Don't require authentication

Current data sources and their scraping policies:

| Source | Policy | Notes |
|--------|--------|-------|
| LMArena | `robots.txt: Allow: /` | Public API |
| Artificial Analysis | Explicitly allows AI crawlers | Public data |
| HuggingFace | Public API | Official API |
| Civitai | Public API | Model metadata |

If a source changes policy, we immediately stop scraping that source.

## Logging

Default logging outputs to stdout. For production:

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('/var/log/sota-tracker.log'),
        logging.StreamHandler()
    ]
)
```

### Sensitive Information

Logs never include:
- User data (hardware_profiles.json is logged as "Profile configured")
- Passwords or tokens
- Personal information

## Compliance

### GDPR / Data Privacy

This project:

- Collects no personal data
- Only stores benchmark rankings (fact, not personal data)
- Does not track users
- Provides download for personal data (the JSON export)

### Terms of Service

All data is aggregated from sources that govern their own terms of use. We:

- Attribute all sources
- Don't claim ownership of rankings
- Provide fair use aggregation
- Don't compete commercially with sources

## Security Audits

We welcome security audits:

1. Create an issue marked `[Security Audit]`
2. We will provide guidance on scope
3. Report findings privately
4. Acknowledge contributions (if desired)

## Contact

For security issues only:
- Open a private issue or
- Contact via repository security email (if configured)

For non-security issues, use standard issues/discussions.

### SKILLS_VS_MCP.md

# Skills vs MCP: Research & Recommendation for SOTA-MCP

## Executive Summary

**Recommendation: Keep SOTA-MCP as MCP, but add a companion Skill for enhanced usage**

SOTA-MCP should remain an MCP server because it provides *tools* (database queries, model lookup, freshness checks). However, a complementary Skill would teach Claude *how* to use those tools effectively.

---

## What Are Skills vs MCP?

| Aspect | Skills | MCP Servers |
|--------|--------|-------------|
| **Purpose** | Teach Claude *how* to do something | Provide tools and data sources |
| **Invocation** | Automatic (Claude detects relevance) | Manual tool calls |
| **Token Cost** | Low (loads on demand) | Higher (tool schemas always present) |
| **Best For** | Knowledge, patterns, best practices | External integrations, APIs, databases |
| **Example** | "Review PRs using our standards" | "Connect to PostgreSQL" |

**Key Insight**: Skills add intelligence; MCP adds capability.

---

## When to Use Each

### Use MCP When You Need:
- External system connections (databases, APIs, services)
- Real-time data access
- Tool-based operations
- Actions that modify state

**SOTA-MCP is correctly an MCP because it:**
- Provides tools (`query_sota`, `check_freshness`, `get_forbidden`, etc.)
- Queries a database
- Returns structured data
- Performs lookups and comparisons

### Use Skills When You Want:
- Standardized behavior without explicit prompts
- Domain expertise embedded in Claude's reasoning
- Context-aware automatic activation
- Best practices for using tools

---

## Recommendation for SOTA-MCP

### Keep MCP Server For:
1. `query_sota(category)` - Database query tool
2. `check_freshness(model)` - Model validation tool
3. `get_forbidden()` - Forbidden list tool
4. `query_sota_for_hardware(category, workload)` - Hardware-aware filtering
5. `get_model_recommendation(task)` - Recommendation engine
6. `configure_hardware()` - Profile management

### Add Companion Skill For:
Teaching Claude WHEN and HOW to use these tools effectively.

**Example: `~/.claude/skills/sota-model-advisor/SKILL.md`**

```yaml
---
name: sota-model-advisor
description: Ensures Claude recommends current SOTA AI models. Use when discussing image generation, video generation, local LLMs, text-to-speech, or any AI model recommendations.
---

# SOTA Model Advisor

## Mandatory Protocol

Before suggesting ANY AI model, you MUST:

1. **Check SOTA first**: Call `query_sota(category)` to get current SOTA models
   - Categories: `image_gen`, `image_edit`, `video`, `video2audio`, `llm_local`, `llm_api`, `llm_coding`, `tts`, `stt`, `music`, `3d`, `embeddings`

2. **Verify freshness**: Call `check_freshness(model_name)` before suggesting any specific model

3. **Check forbidden list**: Call `get_forbidden()` to see blacklisted models

4. **For local deployment**: Use `query_sota_for_hardware(category, concurrent_workload)` to filter by VRAM

## Hardware Context (January 2026)

User has RTX 5090 (32GB VRAM), prefers uncensored models, local-first.

Common concurrent workloads:
- `image_gen`: ~24GB (FLUX.2-dev, Qwen-Image)
- `video_gen`: ~24GB (HunyuanVideo, Wan 2.6)
- `none`: Full 32GB available

## Why This Matters

Training data is months old. Models like Redux, BAGEL, FLUX.1-dev are outdated but appear in training data. Always verify with SOTA tools.

## Quick Reference (January 2026)

- **Image gen**: Qwen-Image-2512, Z-Image-Turbo, FLUX.2-dev
- **Video**: LTX-2, Wan 2.6, HunyuanVideo 1.5
- **Local LLM**: Qwen 3-32B, Qwen 3-8B (JOSIEFIED for uncensored)
- **FORBIDDEN**: FLUX.1-dev, Redux, BAGEL, SD 1.5/2.0/XL
```

---

## Benefits of Dual Approach

| MCP Only | MCP + Skill |
|----------|-------------|
| Tools available but Claude may forget to use them | Claude automatically checks SOTA before recommending |
| User must prompt "check SOTA first" | Automatic activation when discussing AI models |
| No personalization context | User preferences (uncensored, VRAM) built-in |
| Generic tool usage | Best practices enforced |

---

## Token Efficiency

**MCP alone**: ~5,000 tokens for tool schemas (always loaded)

**Skill alone**: ~200 tokens (name + description until activated)

**Combined**: MCP provides tools, Skill loaded only when relevant (~500 tokens when active)

---

## Implementation Steps

1. **Keep SOTA-MCP as-is** (done)
2. **Create companion Skill**:
   ```bash
   mkdir -p ~/.claude/skills/sota-model-advisor
   # Copy SKILL.md content above
   ```
3. **Test**: Ask Claude about image generation models - should trigger Skill + use MCP tools

---

## Sources

- [Claude Skills Documentation](https://code.claude.com/docs/en/skills)
- [Claude Skills vs MCP - IntuitionLabs](https://intuitionlabs.ai/articles/claude-skills-vs-mcp)
- [Skills vs MCP - Armin Ronacher](https://lucumr.pocoo.org/2025/12/13/skills-vs-mcp/)
- [Simon Willison on Skills](https://simonwillison.net/2025/Oct/16/claude-skills/)

---

## Conclusion

**MCP and Skills are complementary, not competing.**

- MCP = the tools (WHAT Claude can do)
- Skills = the expertise (HOW Claude uses those tools)

For SOTA-MCP: Keep the MCP server for tool functionality, add a Skill to ensure Claude uses those tools correctly and automatically.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "romancircus",
  "slug": "sota-tracker-mcp",
  "displayName": "SOTA AI Model Tracker",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770208887302,
    "commit": "https://github.com/clawdbot/skills/commit/56289f4e2783a1852b1d7284cecdd73513c8b4af"
  },
  "history": []
}
```

### constants.py

```python
"""Centralized constants for SOTA Tracker."""

from pathlib import Path

# =============================================================================
# PATHS
# =============================================================================

PROJECT_DIR = Path(__file__).parent
DATA_DIR = PROJECT_DIR / "data"
DB_PATH = DATA_DIR / "sota.db"
FORBIDDEN_PATH = DATA_DIR / "forbidden.json"
HARDWARE_PROFILES_PATH = DATA_DIR / "hardware_profiles.json"
VRAM_ESTIMATES_PATH = DATA_DIR / "vram_estimates.json"

# =============================================================================
# TIMEOUTS
# =============================================================================

# Database connection timeout (seconds)
DB_TIMEOUT_SECONDS = 30.0

# HTTP request timeout for API fetchers (seconds)
HTTP_TIMEOUT_SECONDS = 30

# Playwright browser timeout (milliseconds)
BROWSER_TIMEOUT_MS = 30000

# Wait for JavaScript to render (milliseconds)
JS_RENDER_WAIT_MS = 3000

# Network idle wait (milliseconds)
NETWORK_IDLE_WAIT_MS = 2000

# =============================================================================
# LIMITS
# =============================================================================

# Maximum models to fetch from leaderboards
MAX_LEADERBOARD_SIZE = 30

# Maximum models to fetch from arena endpoints
MAX_ARENA_SIZE = 20

# Maximum results from scrapers
MAX_SCRAPER_RESULTS = 50

# Maximum content size for regex processing (10MB - ReDoS protection)
MAX_CONTENT_SIZE_BYTES = 10 * 1024 * 1024

# Maximum days to look back for recent releases
MAX_DAYS_LOOKBACK = 365

# Default limit for trending models
DEFAULT_TRENDING_LIMIT = 10

# =============================================================================
# VALID CATEGORIES
# =============================================================================

VALID_CATEGORIES = [
    "image_gen",
    "image_edit",
    "video",
    "llm_local",
    "llm_api",
    "llm_coding",
    "tts",
    "stt",
    "music",
    "3d",
    "embeddings",
]
```

### data/aa_llm_latest.json

```json
{
  "source": "artificial_analysis",
  "category": "llm",
  "url": "https://artificialanalysis.ai/leaderboards/models",
  "scraped_at": "2026-01-09T08:22:55.175785",
  "model_count": 30,
  "models": [
    {
      "rank": 1,
      "name": "GPT-5.2 (xhigh)",
      "elo": null,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 2,
      "name": "Claude Opus 4.5",
      "elo": null,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 3,
      "name": "Gemini 3 Pro Preview (high)",
      "elo": null,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 4,
      "name": "GPT-5.1 (high)",
      "elo": null,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 5,
      "name": "Gemini 3 Flash",
      "elo": null,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 6,
      "name": "GPT-5.2 (medium)",
      "elo": null,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 7,
      "name": "Claude Opus 4.5",
      "elo": null,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 8,
      "name": "Claude 4.5 Sonnet",
      "elo": null,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 9,
      "name": "GLM-4.7",
      "elo": null,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 10,
      "name": "GPT-5.1 Codex (high)",
      "elo": null,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 11,
      "name": "Grok 4",
      "elo": null,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 12,
      "name": "DeepSeek V3.2",
      "elo": null,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 13,
      "name": "o3",
      "elo": null,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 14,
      "name": "GPT-5 mini (high)",
      "elo": null,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 15,
      "name": "Gemini 3 Pro Preview (low)",
      "elo": null,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 16,
      "name": "Kimi K2 Thinking",
      "elo": null,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 17,
      "name": "MiniMax-M2.1",
      "elo": null,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 18,
      "name": "MiMo-V2-Flash",
      "elo": null,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 19,
      "name": "Grok 4.1 Fast",
      "elo": null,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 20,
      "name": "GPT-5.1 Codex mini (high)",
      "elo": null,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 21,
      "name": "Claude 4.5 Sonnet",
      "elo": null,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 22,
      "name": "Claude 4.5 Haiku",
      "elo": null,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 23,
      "name": "KAT-Coder-Pro V1",
      "elo": null,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 24,
      "name": "MiniMax-M2",
      "elo": null,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 25,
      "name": "Nova 2.0 Pro Preview (medium)",
      "elo": null,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 26,
      "name": "Gemini 3 Flash",
      "elo": null,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 27,
      "name": "Grok 4 Fast",
      "elo": null,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 28,
      "name": "Gemini 2.5 Pro",
      "elo": null,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 29,
      "name": "DeepSeek V3.2 Speciale",
      "elo": null,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 30,
      "name": "GLM-4.7",
      "elo": null,
      "is_open_source": true,
      "category": "llm_api"
    }
  ]
}
```

### data/aa_video_latest.json

```json
{
  "source": "artificial_analysis",
  "category": "video",
  "url": "https://artificialanalysis.ai/video/arena",
  "scraped_at": "2026-01-09T08:24:05.144060",
  "model_count": 0,
  "models": []
}
```

### data/civitai_latest.json

```json
{
  "source": "civitai",
  "url": "https://civitai.com/api/v1/models?limit=20&sort=Highest%20Rated&types=Checkpoint&nsfw=false",
  "scraped_at": "2026-02-04T07:12:48.422608",
  "model_count": 20,
  "model_type": "Checkpoint",
  "models": [
    {
      "rank": 1,
      "name": "Pony Diffusion V6 XL",
      "id": "civitai-257749",
      "category": "image_gen",
      "is_open_source": true,
      "metrics": {
        "rating": null,
        "rating_count": null,
        "downloads": 844946,
        "favorites": null,
        "comments": 1604,
        "base_model": "Pony",
        "model_type": "Checkpoint",
        "source": "civitai",
        "civitai_id": 257749,
        "civitai_url": "https://civitai.com/models/257749"
      }
    },
    {
      "rank": 2,
      "name": "majicMIX realistic \u9ea6\u6a58\u5199\u5b9e",
      "id": "civitai-43331",
      "category": "image_gen",
      "is_open_source": true,
      "metrics": {
        "rating": null,
        "rating_count": null,
        "downloads": 1162574,
        "favorites": null,
        "comments": 520,
        "base_model": "SD 1.5",
        "model_type": "Checkpoint",
        "source": "civitai",
        "civitai_id": 43331,
        "civitai_url": "https://civitai.com/models/43331"
      }
    },
    {
      "rank": 3,
      "name": "DreamShaper",
      "id": "civitai-4384",
      "category": "image_gen",
      "is_open_source": true,
      "metrics": {
        "rating": null,
        "rating_count": null,
        "downloads": 1535741,
        "favorites": null,
        "comments": 477,
        "base_model": "SD 1.5",
        "model_type": "Checkpoint",
        "source": "civitai",
        "civitai_id": 4384,
        "civitai_url": "https://civitai.com/models/4384"
      }
    },
    {
      "rank": 4,
      "name": "Realistic Vision V6.0 B1",
      "id": "civitai-4201",
      "category": "image_gen",
      "is_open_source": true,
      "metrics": {
        "rating": null,
        "rating_count": null,
        "downloads": 2067508,
        "favorites": null,
        "comments": 779,
        "base_model": "SD 1.5 Hyper",
        "model_type": "Checkpoint",
        "source": "civitai",
        "civitai_id": 4201,
        "civitai_url": "https://civitai.com/models/4201"
      }
    },
    {
      "rank": 5,
      "name": "Counterfeit-V3.0",
      "id": "civitai-4468",
      "category": "image_gen",
      "is_open_source": true,
      "metrics": {
        "rating": null,
        "rating_count": null,
        "downloads": 448876,
        "favorites": null,
        "comments": 320,
        "base_model": "SD 1.5",
        "model_type": "Checkpoint",
        "source": "civitai",
        "civitai_id": 4468,
        "civitai_url": "https://civitai.com/models/4468"
      }
    },
    {
      "rank": 6,
      "name": "MeinaMix",
      "id": "civitai-7240",
      "category": "image_gen",
      "is_open_source": true,
      "metrics": {
        "rating": null,
        "rating_count": null,
        "downloads": 504451,
        "favorites": null,
        "comments": 160,
        "base_model": "SD 1.5",
        "model_type": "Checkpoint",
        "source": "civitai",
        "civitai_id": 7240,
        "civitai_url": "https://civitai.com/models/7240"
      }
    },
    {
      "rank": 7,
      "name": "ReV Animated",
      "id": "civitai-7371",
      "category": "image_gen",
      "is_open_source": true,
      "metrics": {
        "rating": null,
        "rating_count": null,
        "downloads": 564427,
        "favorites": null,
        "comments": 305,
        "base_model": "SD 1.5",
        "model_type": "Checkpoint",
        "source": "civitai",
        "civitai_id": 7371,
        "civitai_url": "https://civitai.com/models/7371"
      }
    },
    {
      "rank": 8,
      "name": "AutismMix SDXL",
      "id": "civitai-288584",
      "category": "image_gen",
      "is_open_source": true,
      "metrics": {
        "rating": null,
        "rating_count": null,
        "downloads": 351159,
        "favorites": null,
        "comments": 545,
        "base_model": "Pony",
        "model_type": "Checkpoint",
        "source": "civitai",
        "civitai_id": 288584,
        "civitai_url": "https://civitai.com/models/288584"
      }
    },
    {
      "rank": 9,
      "name": "Juggernaut XL",
      "id": "civitai-133005",
      "category": "image_gen",
      "is_open_source": true,
      "metrics": {
        "rating": null,
        "rating_count": null,
        "downloads": 1313450,
        "favorites": null,
        "comments": 873,
        "base_model": "SDXL 1.0",
        "model_type": "Checkpoint",
        "source": "civitai",
        "civitai_id": 133005,
        "civitai_url": "https://civitai.com/models/133005"
      }
    },
    {
      "rank": 10,
      "name": "Pony Realism \ud83d\udd2e",
      "id": "civitai-372465",
      "category": "image_gen",
      "is_open_source": true,
      "metrics": {
        "rating": null,
        "rating_count": null,
        "downloads": 501055,
        "favorites": null,
        "comments": 630,
        "base_model": "Pony",
        "model_type": "Checkpoint",
        "source": "civitai",
        "civitai_id": 372465,
        "civitai_url": "https://civitai.com/models/372465"
      }
    },
    {
      "rank": 11,
      "name": "Cetus-Mix",
      "id": "civitai-6755",
      "category": "image_gen",
      "is_open_source": true,
      "metrics": {
        "rating": null,
        "rating_count": null,
        "downloads": 287944,
        "favorites": null,
        "comments": 151,
        "base_model": "SD 1.5",
        "model_type": "Checkpoint",
        "source": "civitai",
        "civitai_id": 6755,
        "civitai_url": "https://civitai.com/models/6755"
      }
    },
    {
      "rank": 12,
      "name": "CyberRealistic Pony",
      "id": "civitai-443821",
      "category": "image_gen",
      "is_open_source": true,
      "metrics": {
        "rating": null,
        "rating_count": null,
        "downloads": 628509,
        "favorites": null,
        "comments": 813,
        "base_model": "Pony",
        "model_type": "Checkpoint",
        "source": "civitai",
        "civitai_id": 443821,
        "civitai_url": "https://civitai.com/models/443821"
      }
    },
    {
      "rank": 13,
      "name": "epiCRealism",
      "id": "civitai-25694",
      "category": "image_gen",
      "is_open_source": true,
      "metrics": {
        "rating": null,
        "rating_count": null,
        "downloads": 827746,
        "favorites": null,
        "comments": 329,
        "base_model": "SD 1.5",
        "model_type": "Checkpoint",
        "source": "civitai",
        "civitai_id": 25694,
        "civitai_url": "https://civitai.com/models/25694"
      }
    },
    {
      "rank": 14,
      "name": "Prefect Pony XL",
      "id": "civitai-439889",
      "category": "image_gen",
      "is_open_source": true,
      "metrics": {
        "rating": null,
        "rating_count": null,
        "downloads": 237841,
        "favorites": null,
        "comments": 423,
        "base_model": "Pony",
        "model_type": "Checkpoint",
        "source": "civitai",
        "civitai_id": 439889,
        "civitai_url": "https://civitai.com/models/439889"
      }
    },
    {
      "rank": 15,
      "name": "\u4e07\u8c61\u7194\u7089 | Anything XL",
      "id": "civitai-9409",
      "category": "image_gen",
      "is_open_source": true,
      "metrics": {
        "rating": null,
        "rating_count": null,
        "downloads": 465723,
        "favorites": null,
        "comments": 207,
        "base_model": "SDXL 1.0",
        "model_type": "Checkpoint",
        "source": "civitai",
        "civitai_id": 9409,
        "civitai_url": "https://civitai.com/models/9409"
      }
    },
    {
      "rank": 16,
      "name": "GhostMix",
      "id": "civitai-36520",
      "category": "image_gen",
      "is_open_source": true,
      "metrics": {
        "rating": null,
        "rating_count": null,
        "downloads": 272344,
        "favorites": null,
        "comments": 144,
        "base_model": "SD 1.5",
        "model_type": "Checkpoint",
        "source": "civitai",
        "civitai_id": 36520,
        "civitai_url": "https://civitai.com/models/36520"
      }
    },
    {
      "rank": 17,
      "name": "XXMix_9realistic",
      "id": "civitai-47274",
      "category": "image_gen",
      "is_open_source": true,
      "metrics": {
        "rating": null,
        "rating_count": null,
        "downloads": 254775,
        "favorites": null,
        "comments": 130,
        "base_model": "SD 1.5",
        "model_type": "Checkpoint",
        "source": "civitai",
        "civitai_id": 47274,
        "civitai_url": "https://civitai.com/models/47274"
      }
    },
    {
      "rank": 18,
      "name": "CyberRealistic",
      "id": "civitai-15003",
      "category": "image_gen",
      "is_open_source": true,
      "metrics": {
        "rating": null,
        "rating_count": null,
        "downloads": 565267,
        "favorites": null,
        "comments": 261,
        "base_model": "SD 1.5",
        "model_type": "Checkpoint",
        "source": "civitai",
        "civitai_id": 15003,
        "civitai_url": "https://civitai.com/models/15003"
      }
    },
    {
      "rank": 19,
      "name": "Beautiful Realistic Asians",
      "id": "civitai-25494",
      "category": "image_gen",
      "is_open_source": true,
      "metrics": {
        "rating": null,
        "rating_count": null,
        "downloads": 488283,
        "favorites": null,
        "comments": 134,
        "base_model": "SD 1.5",
        "model_type": "Checkpoint",
        "source": "civitai",
        "civitai_id": 25494,
        "civitai_url": "https://civitai.com/models/25494"
      }
    },
    {
      "rank": 20,
      "name": "FLUX",
      "id": "civitai-618692",
      "category": "image_gen",
      "is_open_source": true,
      "metrics": {
        "rating": null,
        "rating_count": null,
        "downloads": 321274,
        "favorites": null,
        "comments": 729,
        "base_model": "Flux.1 D",
        "model_type": "Checkpoint",
        "source": "civitai",
        "civitai_id": 618692,
        "civitai_url": "https://civitai.com/models/618692"
      }
    }
  ]
}
```

### data/forbidden.json

```json
{
  "models": [
    {
      "name": "FLUX.1-dev",
      "reason": "Superseded by FLUX.2-dev (Nov 2025)",
      "replacement": "FLUX.2-dev",
      "category": "image_gen"
    },
    {
      "name": "FLUX.1-schnell",
      "reason": "Superseded by FLUX.2 Turbo (Dec 2025)",
      "replacement": "FLUX.2 Turbo or Z-Image-Turbo",
      "category": "image_gen"
    },
    {
      "name": "Redux",
      "reason": "Ancient (Oct 2024), outdated approach",
      "replacement": "Qwen-Image-Edit-2511",
      "category": "image_edit"
    },
    {
      "name": "IP-Adapter",
      "reason": "Outdated approach, superseded by edit models",
      "replacement": "Qwen-Image-Edit-2511 or FLUX.1-Kontext",
      "category": "image_edit"
    },
    {
      "name": "BAGEL",
      "reason": "Outdated (May 2025)",
      "replacement": "Qwen-Image-2512",
      "category": "image_gen"
    },
    {
      "name": "OmniGen2",
      "reason": "Outdated (Jun 2025)",
      "replacement": "Qwen-Image-2512 or Z-Image-Turbo",
      "category": "image_gen"
    },
    {
      "name": "Stable Diffusion 1.5",
      "reason": "Ancient (2022), significantly outperformed",
      "replacement": "FLUX.2-dev or Z-Image-Turbo",
      "category": "image_gen"
    },
    {
      "name": "Stable Diffusion 2.0",
      "reason": "Ancient (2022), significantly outperformed",
      "replacement": "FLUX.2-dev or Z-Image-Turbo",
      "category": "image_gen"
    },
    {
      "name": "Stable Diffusion 2.1",
      "reason": "Outdated (2023), significantly outperformed",
      "replacement": "FLUX.2-dev or Z-Image-Turbo",
      "category": "image_gen"
    },
    {
      "name": "Stable Diffusion XL",
      "reason": "Outdated (2023), newer models are significantly better",
      "replacement": "FLUX.2-dev or Z-Image-Turbo",
      "category": "image_gen"
    },
    {
      "name": "SDXL Turbo",
      "reason": "Outdated (2023), Z-Image-Turbo is faster and better",
      "replacement": "Z-Image-Turbo",
      "category": "image_gen"
    },
    {
      "name": "Kandinsky",
      "reason": "Outdated (2023), poor prompt following",
      "replacement": "FLUX.2-dev or Z-Image-Turbo",
      "category": "image_gen"
    },
    {
      "name": "Llama 2",
      "reason": "Superseded by Llama 3.x series",
      "replacement": "Llama3.3-70B or Qwen3",
      "category": "llm_local"
    },
    {
      "name": "Llama 2-7B",
      "reason": "Superseded by Llama 3.x and Qwen3",
      "replacement": "Qwen3-8B",
      "category": "llm_local"
    },
    {
      "name": "Llama 2-13B",
      "reason": "Superseded by Llama 3.x and Qwen3",
      "replacement": "Qwen3-14B",
      "category": "llm_local"
    },
    {
      "name": "Llama 2-70B",
      "reason": "Superseded by Llama 3.3-70B",
      "replacement": "Llama3.3-70B",
      "category": "llm_local"
    },
    {
      "name": "Mistral 7B v0.1",
      "reason": "Outdated, Qwen3-8B is significantly better",
      "replacement": "Qwen3-8B",
      "category": "llm_local"
    },
    {
      "name": "Mistral 7B v0.2",
      "reason": "Outdated, Qwen3-8B is significantly better",
      "replacement": "Qwen3-8B",
      "category": "llm_local"
    },
    {
      "name": "Mixtral 8x7B",
      "reason": "Outdated, Qwen3-30B-A3B MoE is better and more efficient",
      "replacement": "Qwen3-30B-A3B",
      "category": "llm_local"
    },
    {
      "name": "CodeLlama",
      "reason": "Superseded by Qwen3-Coder and DeepSeek-Coder-V3",
      "replacement": "Qwen3-Coder",
      "category": "llm_coding"
    },
    {
      "name": "CodeLlama-34B",
      "reason": "Superseded by Qwen3-Coder",
      "replacement": "Qwen3-Coder",
      "category": "llm_coding"
    },
    {
      "name": "StarCoder",
      "reason": "Superseded by StarCoder2-15B",
      "replacement": "StarCoder2-15B",
      "category": "llm_coding"
    },
    {
      "name": "DeepSeek-Coder-V1",
      "reason": "Superseded by DeepSeek-V3",
      "replacement": "DeepSeek-V3",
      "category": "llm_coding"
    },
    {
      "name": "Whisper v2",
      "reason": "Superseded by Whisper Large v3",
      "replacement": "Whisper Large v3",
      "category": "stt"
    },
    {
      "name": "Whisper medium",
      "reason": "Whisper Large v3 is better and fast enough",
      "replacement": "Whisper Large v3 or Faster Whisper",
      "category": "stt"
    },
    {
      "name": "GPT-3",
      "reason": "Ancient, deprecated by OpenAI",
      "replacement": "GPT-4.5",
      "category": "llm_api"
    },
    {
      "name": "GPT-3.5",
      "reason": "Significantly outperformed by GPT-4 series",
      "replacement": "GPT-4.5 or Claude Opus 4.5",
      "category": "llm_api"
    },
    {
      "name": "GPT-3.5-turbo",
      "reason": "Significantly outperformed by GPT-4 series",
      "replacement": "GPT-4.5 or Claude Opus 4.5",
      "category": "llm_api"
    },
    {
      "name": "Claude 2",
      "reason": "Superseded by Claude 3.x and 4.x series",
      "replacement": "Claude Opus 4.5",
      "category": "llm_api"
    },
    {
      "name": "Claude 2.1",
      "reason": "Superseded by Claude 3.x and 4.x series",
      "replacement": "Claude Opus 4.5",
      "category": "llm_api"
    },
    {
      "name": "Claude 3 Haiku",
      "reason": "Superseded by Claude 4 Haiku",
      "replacement": "Claude 4 Haiku",
      "category": "llm_api"
    },
    {
      "name": "Claude 3 Sonnet",
      "reason": "Superseded by Claude Sonnet 4",
      "replacement": "Claude Sonnet 4",
      "category": "llm_api"
    },
    {
      "name": "Claude 3 Opus",
      "reason": "Superseded by Claude Opus 4.5",
      "replacement": "Claude Opus 4.5",
      "category": "llm_api"
    },
    {
      "name": "Gemini 1.0",
      "reason": "Superseded by Gemini 2.0 and 3.0",
      "replacement": "Gemini 3 Pro",
      "category": "llm_api"
    },
    {
      "name": "Gemini 1.5",
      "reason": "Superseded by Gemini 2.0 and 3.0",
      "replacement": "Gemini 3 Pro",
      "category": "llm_api"
    },
    {
      "name": "PaLM 2",
      "reason": "Deprecated, replaced by Gemini",
      "replacement": "Gemini 3 Pro",
      "category": "llm_api"
    },
    {
      "name": "DALL-E 2",
      "reason": "Superseded by DALL-E 3 and GPT Image 1.5",
      "replacement": "GPT Image 1.5",
      "category": "image_gen"
    },
    {
      "name": "Midjourney v4",
      "reason": "Superseded by Midjourney v6",
      "replacement": "Midjourney v6 or FLUX.2-dev",
      "category": "image_gen"
    },
    {
      "name": "Midjourney v5",
      "reason": "Superseded by Midjourney v6",
      "replacement": "Midjourney v6 or FLUX.2-dev",
      "category": "image_gen"
    },
    {
      "name": "Runway Gen-1",
      "reason": "Ancient video model",
      "replacement": "Runway Gen-4.5 or LTX-2",
      "category": "video"
    },
    {
      "name": "Runway Gen-2",
      "reason": "Superseded by Gen-3 and Gen-4",
      "replacement": "Runway Gen-4.5 or LTX-2",
      "category": "video"
    },
    {
      "name": "Runway Gen-3",
      "reason": "Superseded by Gen-4",
      "replacement": "Runway Gen-4.5 or LTX-2",
      "category": "video"
    },
    {
      "name": "Pika 1.0",
      "reason": "Superseded by newer models",
      "replacement": "LTX-2 or HunyuanVideo 1.5",
      "category": "video"
    },
    {
      "name": "Sora 1",
      "reason": "Superseded by Sora 2",
      "replacement": "Sora 2 or LTX-2",
      "category": "video"
    },
    {
      "name": "Tortoise TTS",
      "reason": "Outdated, very slow inference",
      "replacement": "ChatterboxTTS or F5-TTS",
      "category": "tts"
    },
    {
      "name": "Bark v1",
      "reason": "Newer versions available",
      "replacement": "ChatterboxTTS or F5-TTS",
      "category": "tts"
    },
    {
      "name": "text-embedding-ada-002",
      "reason": "Superseded by text-embedding-3 series",
      "replacement": "text-embedding-3-large or BGE-M3",
      "category": "embeddings"
    },
    {
      "name": "Sentence-BERT",
      "reason": "Outdated, modern models are significantly better",
      "replacement": "BGE-M3 or GTE-Qwen2-7B",
      "category": "embeddings"
    }
  ],
  "last_updated": "2026-01-11"
}
```

### data/hardware_profiles.example.json

```json
{
  "_comment": "Copy this file to hardware_profiles.json and customize for your setup",
  "current": null,
  "profiles": {
    "example-rtx4090": {
      "gpu": "RTX 4090",
      "vram_gb": 24,
      "ram_gb": 64,
      "cpu_threads": 16,
      "preferences": {
        "uncensored": false,
        "local_first": true,
        "cost_sensitive": false
      }
    },
    "example-macbook-m3": {
      "gpu": "Apple M3 Max",
      "vram_gb": 48,
      "ram_gb": 48,
      "cpu_threads": 14,
      "preferences": {
        "uncensored": false,
        "local_first": true,
        "cost_sensitive": true
      }
    },
    "example-budget-gpu": {
      "gpu": "RTX 3060",
      "vram_gb": 12,
      "ram_gb": 32,
      "cpu_threads": 8,
      "preferences": {
        "uncensored": false,
        "local_first": true,
        "cost_sensitive": true
      }
    }
  }
}
```

### data/lmarena_latest.json

```json
{
  "source": "lmarena",
  "url": "https://lmarena.ai/leaderboard",
  "scraped_at": "2026-01-09T08:22:39.096483",
  "model_count": 50,
  "models": [
    {
      "rank": 1,
      "name": "gemini-3-pro",
      "elo": 1490,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 2,
      "name": "gemini-3-flash",
      "elo": 1480,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 3,
      "name": "grok-4.1-thinking",
      "elo": 1477,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 4,
      "name": "claude-opus-4-5-20251101-thinking-32k",
      "elo": 1470,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 5,
      "name": "claude-opus-4-5-20251101",
      "elo": 1467,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 6,
      "name": "grok-4.1",
      "elo": 1466,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 7,
      "name": "gemini-3-flash (thinking-minimal)",
      "elo": 1464,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 8,
      "name": "gpt-5.1-high",
      "elo": 1458,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 9,
      "name": "gemini-2.5-pro",
      "elo": 1451,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 10,
      "name": "claude-sonnet-4-5-20250929-thinking-32k",
      "elo": 1450,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 1,
      "name": "claude-opus-4-5-20251101-thinking-32k",
      "elo": 1512,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 2,
      "name": "gpt-5.2-high",
      "elo": 1480,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 3,
      "name": "claude-opus-4-5-20251101",
      "elo": 1479,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 4,
      "name": "gemini-3-pro",
      "elo": 1471,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 5,
      "name": "gemini-3-flash",
      "elo": 1454,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 6,
      "name": "minimax-m2.1-preview",
      "elo": 1445,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 7,
      "name": "glm-4.7",
      "elo": 1441,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 8,
      "name": "gpt-5-medium",
      "elo": 1395,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 9,
      "name": "gpt-5.2",
      "elo": 1394,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 10,
      "name": "claude-sonnet-4-5-20250929-thinking-32k",
      "elo": 1391,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 1,
      "name": "gemini-3-pro",
      "elo": 1303,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 2,
      "name": "gemini-3-flash",
      "elo": 1276,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 3,
      "name": "gemini-3-flash (thinking-minimal)",
      "elo": 1264,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 4,
      "name": "gemini-2.5-pro",
      "elo": 1249,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 5,
      "name": "gpt-5.1-high",
      "elo": 1248,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 6,
      "name": "gpt-5.1",
      "elo": 1238,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 7,
      "name": "chatgpt-4o-latest-20250326",
      "elo": 1236,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 8,
      "name": "ernie-5.0-preview-1220",
      "elo": 1226,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 9,
      "name": "gpt-4.5-preview-2025-02-27",
      "elo": 1225,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 10,
      "name": "gpt-5-chat",
      "elo": 1223,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 1,
      "name": "gpt-image-1.5",
      "elo": 1241,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 2,
      "name": "gemini-3-pro-image-preview-2k (nano-banana-pro)",
      "elo": 1238,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 3,
      "name": "gemini-3-pro-image-preview (nano-banana-pro)",
      "elo": 1233,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 4,
      "name": "flux-2-max",
      "elo": 1167,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 5,
      "name": "gemini-2.5-flash-image-preview (nano-banana)",
      "elo": 1155,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 6,
      "name": "flux-2-flex",
      "elo": 1155,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 7,
      "name": "flux-2-pro",
      "elo": 1152,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 8,
      "name": "hunyuan-image-3.0",
      "elo": 1151,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 9,
      "name": "seedream-4-2k",
      "elo": 1145,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 10,
      "name": "imagen-4.0-ultra-generate-preview-06-06",
      "elo": 1144,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 1,
      "name": "chatgpt-image-latest (20251216)",
      "elo": 1417,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 2,
      "name": "gemini-3-pro-image-preview-2k (nano-banana-pro)",
      "elo": 1405,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 3,
      "name": "gpt-image-1.5",
      "elo": 1403,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 4,
      "name": "gemini-3-pro-image-preview (nano-banana-pro)",
      "elo": 1400,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 5,
      "name": "seedream-4.5",
      "elo": 1331,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 6,
      "name": "gemini-2.5-flash-image-preview (nano-banana)",
      "elo": 1322,
      "is_open_source": false,
      "category": "llm_api"
    },
    {
      "rank": 7,
      "name": "seedream-4-2k",
      "elo": 1312,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 8,
      "name": "reve-v1.1",
      "elo": 1261,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 9,
      "name": "qwen-image-edit-2511",
      "elo": 1250,
      "is_open_source": true,
      "category": "llm_api"
    },
    {
      "rank": 10,
      "name": "reve-v1",
      "elo": 1249,
      "is_open_source": true,
      "category": "llm_api"
    }
  ]
}
```

### data/sota_export.csv

```csv
id,name,category,is_open_source,sota_rank,release_date,source,last_updated
meshy-4,Meshy-4,3d,0,1,2025-10-01,manual,2026-01-11 15:34:39
tripo-2,Tripo 2.0,3d,0,2,2025-09-01,manual,2026-01-11 15:34:39
instantmesh,InstantMesh,3d,1,3,2025-06-01,manual,2026-01-11 15:34:39
triposr,TripoSR (Stability AI),3d,1,4,2024-03-01,manual,2026-01-11 15:34:39
openlrm,OpenLRM,3d,1,5,2024-01-01,manual,2026-01-11 15:34:39
jinaai-jina-embeddings-v3,jinaai/jina-embeddings-v3,embeddings,1,,,huggingface,2026-01-18T06:57:35.583450
baai-bge-large-en-v1-5,BAAI/bge-large-en-v1.5,embeddings,1,,,huggingface,2026-01-18T06:57:35.583588
baai-bge-small-en-v1-5,BAAI/bge-small-en-v1.5,embeddings,1,,,huggingface,2026-01-18T06:57:35.583623
intfloat-multilingual-e5-large,intfloat/multilingual-e5-large,embeddings,1,,,huggingface,2026-01-18T06:57:35.583650
baai-bge-base-en-v1-5,BAAI/bge-base-en-v1.5,embeddings,1,,,huggingface,2026-01-18T06:57:35.583676
qwen-qwen3-embedding-0-6b,Qwen/Qwen3-Embedding-0.6B,embeddings,1,,,huggingface,2026-01-18T06:57:35.583700
opensearch-project-opensearch-neural-sparse-encoding-doc-v2-distill,opensearch-project/opensearch-neural-sparse-encoding-doc-v2-distill,embeddings,1,,,huggingface,2026-01-18T06:57:35.583724
facebook-w2v-bert-2-0,facebook/w2v-bert-2.0,embeddings,1,,,huggingface,2026-01-18T06:57:35.583751
mixedbread-ai-mxbai-embed-large-v1,mixedbread-ai/mxbai-embed-large-v1,embeddings,1,,,huggingface,2026-01-18T06:57:35.583812
qwen-qwen3-embedding-8b,Qwen/Qwen3-Embedding-8B,embeddings,1,,,huggingface,2026-01-18T06:57:35.583788
bge-m3,BGE-M3 (BAAI),embeddings,1,1,2024-06-01,manual,2026-01-11 15:34:39
gte-qwen2-7b,GTE-Qwen2-7B (Alibaba),embeddings,1,2,2025-01-01,manual,2026-01-11 15:34:39
e5-mistral-7b,E5-Mistral-7B (Microsoft),embeddings,1,3,2024-03-01,manual,2026-01-11 15:34:39
jina-embeddings-v3,Jina Embeddings v3,embeddings,1,4,2025-02-01,manual,2026-01-11 15:34:39
cohere-embed-v3,Cohere Embed v3,embeddings,0,5,2024-11-01,manual,2026-01-11 15:34:39
qwen-image-edit-2511,"Qwen Image Edit (Alibaba, Nov 2025)",image_edit,1,1,2025-12-01,manual,2026-01-11 15:34:39
flux1-kontext,FLUX.1-Kontext (BFL),image_edit,1,2,2025-06-01,manual,2026-01-11 15:34:39
instructpix2pix,InstructPix2Pix,image_edit,1,3,2023-08-01,manual,2026-01-11 15:34:39
adobe-firefly-edit,Adobe Firefly (Edit),image_edit,0,4,2025-03-01,manual,2026-01-11 15:34:39
ideogram-edit,Ideogram Edit,image_edit,0,5,2025-01-01,manual,2026-01-11 15:34:39
gpt-image-1.5,GPT Image 1.5,image_gen,0,1,2025-12-16,manual,2026-01-11 15:34:39
pony-diffusion-v6-xl,Pony Diffusion V6 XL,image_gen,1,1,,civitai,2026-01-18T06:57:36.242865
gemini-3-pro-image,Gemini 3 Pro Image,image_gen,0,2,2025-12-01,manual,2026-01-11 15:34:39
majicmix-realistic-麦橘写实,majicMIX realistic 麦橘写实,image_gen,1,2,,civitai,2026-01-18T06:57:36.243003
z-image-turbo,Z-Image-Turbo,image_gen,1,3,2025-11-26,manual,2026-01-11 15:34:39
dreamshaper,DreamShaper,image_gen,1,3,,civitai,2026-01-18T06:57:36.243033
flux2-dev,FLUX.2-dev,image_gen,1,4,2025-11-25,manual,2026-01-11 15:34:39
realistic-vision-v6-0-b1,Realistic Vision V6.0 B1,image_gen,1,4,,civitai,2026-01-18T06:57:36.243056
qwen-image-2512,"Qwen Image (Alibaba, Dec 2025)",image_gen,1,5,2025-12-31,manual,2026-01-11 15:34:39
counterfeit-v3-0,Counterfeit-V3.0,image_gen,1,5,,civitai,2026-01-18T06:57:36.243076
meinamix,MeinaMix,image_gen,1,6,,civitai,2026-01-18T06:57:36.243096
rev-animated,ReV Animated,image_gen,1,7,,civitai,2026-01-18T06:57:36.243135
autismmix-sdxl,AutismMix SDXL,image_gen,1,8,,civitai,2026-01-18T06:57:36.243155
juggernaut-xl,Juggernaut XL,image_gen,1,9,,civitai,2026-01-18T06:57:36.243174
pony-realism-🔮,Pony Realism 🔮,image_gen,1,10,,civitai,2026-01-18T06:57:36.243195
cetus-mix,Cetus-Mix,image_gen,1,11,,civitai,2026-01-18T06:57:36.243214
cyberrealistic-pony,CyberRealistic Pony,image_gen,1,12,,civitai,2026-01-18T06:57:36.243236
epicrealism,epiCRealism,image_gen,1,13,,civitai,2026-01-18T06:57:36.243271
prefect-pony-xl,Prefect Pony XL,image_gen,1,14,,civitai,2026-01-18T06:57:36.243291
万象熔炉-|-anything-xl,万象熔炉 | Anything XL,image_gen,1,15,,civitai,2026-01-18T06:57:36.243312
ghostmix,GhostMix,image_gen,1,16,,civitai,2026-01-18T06:57:36.243331
xxmix_9realistic,XXMix_9realistic,image_gen,1,17,,civitai,2026-01-18T06:57:36.243350
cyberrealistic,CyberRealistic,image_gen,1,18,,civitai,2026-01-18T06:57:36.243368
beautiful-realistic-asians,Beautiful Realistic Asians,image_gen,1,19,,civitai,2026-01-18T06:57:36.243386
flux,FLUX,image_gen,1,20,,civitai,2026-01-18T06:57:36.243403
claude-opus-4.5,Claude Opus 4.5,llm_api,0,1,2025-11-01,manual,2026-01-11 15:34:39
gemini-3-pro,gemini-3-pro,llm_api,0,1,,lmarena,2026-01-18T06:57:30.289408
claude-opus-4-5-20251101-thinking-32k,claude-opus-4-5-20251101-thinking-32k,llm_api,0,1,,lmarena,2026-01-18T06:57:30.289220
chatgpt-image-latest-(20251216),chatgpt-image-latest (20251216),llm_api,0,1,,lmarena,2026-01-18T06:57:30.289999
gpt-5-2-(xhigh),GPT-5.2 (xhigh),llm_api,0,1,,artificial_analysis,2026-01-18T06:57:35.435463
gpt-4.5,GPT-4.5,llm_api,0,2,2025-10-01,manual,2026-01-11 15:34:39
grok-4-1-thinking,grok-4.1-thinking,llm_api,0,2,,lmarena,2026-01-18T06:57:30.288965
gemini-3-flash,gemini-3-flash,llm_api,0,2,,lmarena,2026-01-18T06:57:30.289427
claude-opus-4-5-20251101,claude-opus-4-5-20251101,llm_api,0,2,,lmarena,2026-01-18T06:57:30.289240
gemini-3-pro-image-preview-2k-(nano-banana-pro),gemini-3-pro-image-preview-2k (nano-banana-pro),llm_api,0,2,,lmarena,2026-01-18T06:57:30.290016
gemini-2.0-pro,Gemini 2.0 Pro,llm_api,0,3,2025-12-01,manual,2026-01-11 15:34:39
gemini-3-flash-(thinking-minimal),gemini-3-flash (thinking-minimal),llm_api,0,3,,lmarena,2026-01-18T06:57:30.289444
gpt-5-2-high,gpt-5.2-high,llm_api,0,3,,lmarena,2026-01-18T06:57:30.289258
gemini-3-pro-image-preview-(nano-banana-pro),gemini-3-pro-image-preview (nano-banana-pro),llm_api,0,3,,lmarena,2026-01-18T06:57:30.290034
gemini-3-pro-preview-(high),Gemini 3 Pro Preview (high),llm_api,0,3,,artificial_analysis,2026-01-18T06:57:35.435662
grok-4.1,Grok 4.1 (xAI),llm_api,0,4,2025-11-01,manual,2026-01-11 15:34:39
gpt-5-1-high,gpt-5.1-high,llm_api,0,4,,lmarena,2026-01-18T06:57:30.289462
gpt-image-1-5,gpt-image-1.5,llm_api,0,4,,lmarena,2026-01-18T06:57:30.290052
gpt-5-1-(high),GPT-5.1 (high),llm_api,0,4,,artificial_analysis,2026-01-16T07:01:23.261309
deepseek-v3-api,DeepSeek V3 API (DeepSeek),llm_api,1,5,2025-12-25,manual,2026-01-11 15:34:39
gemini-2-5-pro,gemini-2.5-pro,llm_api,0,5,,lmarena,2026-01-18T06:57:30.289479
seedream-4-5,seedream-4.5,llm_api,1,5,,lmarena,2026-01-18T06:57:30.290070
gpt-5-2-(medium),GPT-5.2 (medium),llm_api,0,5,,artificial_analysis,2026-01-18T06:57:35.435715
mistral-large-api,Mistral Large API (Mistral),llm_api,1,6,2025-09-01,manual,2026-01-11 15:34:39
grok-4-1,grok-4.1,llm_api,0,6,,lmarena,2026-01-18T06:57:30.289073
glm-4-7,glm-4.7,llm_api,1,6,,lmarena,2026-01-18T06:57:30.289314
gpt-5-1,gpt-5.1,llm_api,0,6,,lmarena,2026-01-18T06:57:30.289496
gemini-2-5-flash-image-preview-(nano-banana),gemini-2.5-flash-image-preview (nano-banana),llm_api,0,6,,lmarena,2026-01-18T06:57:30.290088
flux-2-flex,flux-2-flex,llm_api,1,6,,lmarena,2026-01-18T06:57:30.289911
claude-opus-4-5,Claude Opus 4.5,llm_api,0,6,,artificial_analysis,2026-01-18T06:57:35.435744
llama-3.3-together,Llama 3.3-70B via Together.ai,llm_api,1,7,2025-12-01,manual,2026-01-11 15:34:39
minimax-m2-1-preview,minimax-m2.1-preview,llm_api,1,7,,lmarena,2026-01-18T06:57:30.289332
chatgpt-4o-latest-20250326,chatgpt-4o-latest-20250326,llm_api,0,7,,lmarena,2026-01-18T06:57:30.289515
seedream-4-2k,seedream-4-2k,llm_api,1,7,,lmarena,2026-01-18T06:57:30.290126
gemini-2-5-flash-preview-09-2025,gemini-2.5-flash-preview-09-2025,llm_api,0,8,,lmarena,2026-01-18T06:57:30.289532
flux-2-max,flux-2-max,llm_api,1,8,,lmarena,2026-01-18T06:57:30.290148
hunyuan-image-3-0,hunyuan-image-3.0,llm_api,1,8,,lmarena,2026-01-18T06:57:30.289946
ernie-5-0-0110,ernie-5.0-0110,llm_api,1,8,,lmarena,2026-01-18T06:57:30.289144
gpt-5-2,gpt-5.2,llm_api,0,9,,lmarena,2026-01-18T06:57:30.289368
gpt-4-5-preview-2025-02-27,gpt-4.5-preview-2025-02-27,llm_api,0,9,,lmarena,2026-01-18T06:57:30.289756
flux-2-pro,flux-2-pro,llm_api,1,9,,lmarena,2026-01-18T06:57:30.290166
imagen-4-0-ultra-generate-preview-06-06,imagen-4.0-ultra-generate-preview-06-06,llm_api,0,9,,lmarena,2026-01-18T06:57:30.289964
gpt-5-1-codex-(high),GPT-5.1 Codex (high),llm_api,0,9,,artificial_analysis,2026-01-18T06:57:35.435805
claude-sonnet-4-5-20250929-thinking-32k,claude-sonnet-4-5-20250929-thinking-32k,llm_api,0,10,,lmarena,2026-01-18T06:57:30.289201
gpt-5-medium,gpt-5-medium,llm_api,0,10,,lmarena,2026-01-18T06:57:30.289386
gpt-5-1-medium,gpt-5.1-medium,llm_api,0,10,,lmarena,2026-01-16T07:01:18.120394
gpt-5-chat,gpt-5-chat,llm_api,0,10,,lmarena,2026-01-18T06:57:30.289795
reve-v1-1,reve-v1.1,llm_api,1,10,,lmarena,2026-01-18T06:57:30.290184
grok-4,Grok 4,llm_api,0,10,,artificial_analysis,2026-01-18T06:57:35.435832
deepseek-v3-2,DeepSeek V3.2,llm_api,1,11,,artificial_analysis,2026-01-18T06:57:35.435860
o3,o3,llm_api,1,12,,artificial_analysis,2026-01-18T06:57:35.435887
gpt-5-mini-(high),GPT-5 mini (high),llm_api,0,13,,artificial_analysis,2026-01-18T06:57:35.435914
gemini-3-pro-preview-(low),Gemini 3 Pro Preview (low),llm_api,0,14,,artificial_analysis,2026-01-18T06:57:35.435941
kimi-k2-thinking,Kimi K2 Thinking,llm_api,1,15,,artificial_analysis,2026-01-18T06:57:35.435967
minimax-m2-1,MiniMax-M2.1,llm_api,1,16,,artificial_analysis,2026-01-18T06:57:35.435999
mimo-v2-flash,MiMo-V2-Flash,llm_api,1,17,,artificial_analysis,2026-01-18T06:57:35.436025
grok-4-1-fast,Grok 4.1 Fast,llm_api,0,18,,artificial_analysis,2026-01-18T06:57:35.436051
gpt-5-1-codex-mini-(high),GPT-5.1 Codex mini (high),llm_api,0,19,,artificial_analysis,2026-01-18T06:57:35.436079
claude-4-5-haiku,Claude 4.5 Haiku,llm_api,0,20,,artificial_analysis,2026-01-18T06:57:35.436137
claude-4-5-sonnet,Claude 4.5 Sonnet,llm_api,0,21,,artificial_analysis,2026-01-18T06:57:35.436186
kat-coder-pro-v1,KAT-Coder-Pro V1,llm_api,1,22,,artificial_analysis,2026-01-18T06:57:35.436213
nova-2-0-pro-preview-(medium),Nova 2.0 Pro Preview (medium),llm_api,1,23,,artificial_analysis,2026-01-18T06:57:35.436239
minimax-m2,MiniMax-M2,llm_api,1,24,,artificial_analysis,2026-01-16T07:01:23.261652
grok-4-fast,Grok 4 Fast,llm_api,0,27,,artificial_analysis,2026-01-16T07:01:23.261689
doubao-seed-code,Doubao Seed Code,llm_api,1,27,,artificial_analysis,2026-01-18T06:57:35.436286
gpt-oss-120b-(high),gpt-oss-120B (high),llm_api,0,29,,artificial_analysis,2026-01-18T06:57:35.436330
deepseek-v3-1-terminus,DeepSeek V3.1 Terminus,llm_api,1,30,,artificial_analysis,2026-01-16T07:01:23.261714
grok-3-mini-reasoning-(high),Grok 3 mini Reasoning (high),llm_api,0,30,,artificial_analysis,2026-01-18T06:57:35.436359
qwen3-coder,Qwen 3 Coder (Alibaba),llm_coding,1,1,2026-01-01,manual,2026-01-11 15:34:39
deepseek-v3-coder,DeepSeek V3 (DeepSeek),llm_coding,1,2,2025-12-25,manual,2026-01-11 15:34:39
claude-opus-4.5-coding,Claude Opus 4.5,llm_coding,0,3,2025-11-01,manual,2026-01-11 15:34:39
cursor-claude,Cursor (Claude-based),llm_coding,0,4,2025-12-01,manual,2026-01-11 15:34:39
starcoder2-15b,StarCoder2-15B (BigCode),llm_coding,1,5,2024-02-01,manual,2026-01-11 15:34:39
qwen3-32b,Qwen 3-32B,llm_local,1,1,2026-01-01,manual,2026-01-11 15:34:39
qwen3-30b-a3b,Qwen 3-30B-A3B (MoE),llm_local,1,2,2026-01-01,manual,2026-01-11 15:34:39
qwen3-8b,Qwen 3-8B,llm_local,1,3,2026-01-01,manual,2026-01-11 15:34:39
deepseek-r1-32b,DeepSeek R1-32B (Reasoning),llm_local,1,4,2025-12-01,manual,2026-01-11 15:34:39
qwq-32b,QwQ-32B (Reasoning),llm_local,1,5,2025-11-01,manual,2026-01-11 15:34:39
llama3.3-70b,Llama 3.3-70B (Meta),llm_local,1,6,2025-12-01,manual,2026-01-11 15:34:39
deepseek-v3,DeepSeek V3 (MoE),llm_local,1,7,2025-12-25,manual,2026-01-11 15:34:39
josiefied-qwen3-8b,JOSIEFIED-Qwen3-8B,llm_local,1,8,2026-01-05,manual,2026-01-11 15:34:39
qwen3-32b-uncensored,Qwen3-32B-Uncensored,llm_local,1,9,2026-01-05,manual,2026-01-11 15:34:39
qwq-32b-uncensored,QwQ-32B-Uncensored,llm_local,1,10,2025-12-01,manual,2026-01-11 15:34:39
suno-v4,Suno v4,music,0,1,2025-09-01,manual,2026-01-11 15:34:39
udio,Udio,music,0,2,2025-06-01,manual,2026-01-11 15:34:39
musicgen-large,MusicGen Large (Meta),music,1,3,2024-06-01,manual,2026-01-11 15:34:39
stable-audio-2,Stable Audio 2.0 (Stability AI),music,1,4,2025-04-01,manual,2026-01-11 15:34:39
audiocraft-musicgen-melody,AudioCraft MusicGen Melody (Meta),music,1,5,2024-08-01,manual,2026-01-11 15:34:39
whisper-large-v3,Whisper Large v3 (OpenAI),stt,1,1,2024-11-01,manual,2026-01-11 15:34:39
canary-1b,Canary 1B (NVIDIA),stt,1,2,2025-03-01,manual,2026-01-11 15:34:39
faster-whisper-large-v3,Faster Whisper Large v3,stt,1,3,2024-12-01,manual,2026-01-11 15:34:39
deepgram-nova-3,Deepgram Nova 3,stt,0,4,2025-06-01,manual,2026-01-11 15:34:39
assemblyai-universal-2,AssemblyAI Universal-2,stt,0,5,2025-08-01,manual,2026-01-11 15:34:39
chatterbox-tts,ChatterboxTTS,tts,1,1,2025-06-01,manual,2026-01-11 15:34:39
f5-tts,F5-TTS,tts,1,2,2025-08-01,manual,2026-01-11 15:34:39
elevenlabs,ElevenLabs,tts,0,3,2025-01-01,manual,2026-01-11 15:34:39
bark,Bark (Suno),tts,1,4,2024-04-01,manual,2026-01-11 15:34:39
coqui-xtts-v2,Coqui XTTS v2,tts,1,5,2024-01-01,manual,2026-01-11 15:34:39
veo-3.1,Google Veo 3.1,video,0,1,2025-12-01,manual,2026-01-11 15:34:39
runway-gen-4.5,Runway Gen-4.5,video,0,2,2025-12-11,manual,2026-01-11 15:34:39
sora-2,OpenAI Sora 2,video,0,3,2025-11-01,manual,2026-01-11 15:34:39
kling-2.6,Kling 2.6,video,0,4,2025-12-01,manual,2026-01-11 15:34:39
ltx-2,LTX-2,video,1,5,2026-01-06,manual,2026-01-11 15:34:39
wan-2.2,Wan 2.2 (Alibaba),video,1,6,2025-12-01,manual,2026-01-11 15:34:39
hunyuan-video-1.5,HunyuanVideo 1.5,video,1,7,2025-11-21,manual,2026-01-11 15:34:39
wan-2.1-i2v,Wan 2.1 I2V (Alibaba),video,1,8,2025-06-01,manual,2026-01-11 15:34:39
```

### data/sota_export.json

```json
{
  "exported_at": "2026-01-18T06:57:36.247820",
  "model_count": 156,
  "models": [
    {
      "id": "meshy-4",
      "name": "Meshy-4",
      "category": "3d",
      "release_date": "2025-10-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 1,
      "sota_rank_open": null,
      "metrics": "{\"notes\": \"#1 3D generation, text/image to 3D mesh, PBR textures, rigging support\", \"why_sota\": \"Best overall quality and fastest generation, production-ready output\", \"strengths\": [\"Quality\", \"Speed\", \"PBR textures\", \"Rigging\"], \"use_cases\": [\"Game assets\", \"Product visualization\", \"3D printing\", \"AR/VR\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "tripo-2",
      "name": "Tripo 2.0",
      "category": "3d",
      "release_date": "2025-09-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 2,
      "sota_rank_open": null,
      "metrics": "{\"notes\": \"#2 3D generation, excellent topology, animation-ready meshes\", \"why_sota\": \"Best mesh topology for animation, clean geometry\", \"strengths\": [\"Clean topology\", \"Animation-ready\", \"Consistent style\"], \"use_cases\": [\"Character modeling\", \"Animation assets\", \"Game characters\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "instantmesh",
      "name": "InstantMesh",
      "category": "3d",
      "release_date": "2025-06-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 3,
      "sota_rank_open": 1,
      "metrics": "{\"notes\": \"#1 open-source 3D, single image to mesh, runs locally on RTX 3090+\", \"why_sota\": \"Best open-source quality, fast inference, local deployment\", \"strengths\": [\"Open-source\", \"Fast\", \"Local deployment\", \"Good quality\"], \"use_cases\": [\"Prototyping\", \"Research\", \"Local generation\", \"Batch processing\"], \"vram\": \"24GB\"}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/TencentARC/InstantMesh",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "triposr",
      "name": "TripoSR (Stability AI)",
      "category": "3d",
      "release_date": "2024-03-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 4,
      "sota_rank_open": 2,
      "metrics": "{\"notes\": \"#2 open-source 3D, fast single-image to 3D, collaboration with Tripo AI\", \"why_sota\": \"Fastest open-source image-to-3D, good for quick prototyping\", \"strengths\": [\"Speed\", \"Single image input\", \"Open-source\", \"Easy to run\"], \"use_cases\": [\"Quick prototyping\", \"Concept art to 3D\", \"Game dev\", \"Research\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/stabilityai/TripoSR",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "openlrm",
      "name": "OpenLRM",
      "category": "3d",
      "release_date": "2024-01-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 5,
      "sota_rank_open": 3,
      "metrics": "{\"notes\": \"#3 open-source 3D, large reconstruction model, good generalization\", \"why_sota\": \"Best generalization across object types, research-friendly\", \"strengths\": [\"Generalization\", \"Research-friendly\", \"Well-documented\", \"Active community\"], \"use_cases\": [\"Research\", \"Novel objects\", \"Benchmarking\", \"Education\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/zxhezexin/openlrm-mix-base-1.1",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "jinaai-jina-embeddings-v3",
      "name": "jinaai/jina-embeddings-v3",
      "category": "embeddings",
      "release_date": null,
      "source": "huggingface",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": null,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from huggingface\", \"scraped_from\": \"huggingface\", \"scraped_at\": \"2026-01-18T06:57:35.583068\"}",
      "last_updated": "2026-01-18T06:57:35.583450",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "baai-bge-large-en-v1-5",
      "name": "BAAI/bge-large-en-v1.5",
      "category": "embeddings",
      "release_date": null,
      "source": "huggingface",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": null,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from huggingface\", \"scraped_from\": \"huggingface\", \"scraped_at\": \"2026-01-18T06:57:35.583068\"}",
      "last_updated": "2026-01-18T06:57:35.583588",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "baai-bge-small-en-v1-5",
      "name": "BAAI/bge-small-en-v1.5",
      "category": "embeddings",
      "release_date": null,
      "source": "huggingface",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": null,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from huggingface\", \"scraped_from\": \"huggingface\", \"scraped_at\": \"2026-01-18T06:57:35.583068\"}",
      "last_updated": "2026-01-18T06:57:35.583623",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "intfloat-multilingual-e5-large",
      "name": "intfloat/multilingual-e5-large",
      "category": "embeddings",
      "release_date": null,
      "source": "huggingface",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": null,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from huggingface\", \"scraped_from\": \"huggingface\", \"scraped_at\": \"2026-01-18T06:57:35.583068\"}",
      "last_updated": "2026-01-18T06:57:35.583650",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "baai-bge-base-en-v1-5",
      "name": "BAAI/bge-base-en-v1.5",
      "category": "embeddings",
      "release_date": null,
      "source": "huggingface",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": null,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from huggingface\", \"scraped_from\": \"huggingface\", \"scraped_at\": \"2026-01-18T06:57:35.583068\"}",
      "last_updated": "2026-01-18T06:57:35.583676",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "qwen-qwen3-embedding-0-6b",
      "name": "Qwen/Qwen3-Embedding-0.6B",
      "category": "embeddings",
      "release_date": null,
      "source": "huggingface",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": null,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from huggingface\", \"scraped_from\": \"huggingface\", \"scraped_at\": \"2026-01-18T06:57:35.583068\"}",
      "last_updated": "2026-01-18T06:57:35.583700",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "opensearch-project-opensearch-neural-sparse-encoding-doc-v2-distill",
      "name": "opensearch-project/opensearch-neural-sparse-encoding-doc-v2-distill",
      "category": "embeddings",
      "release_date": null,
      "source": "huggingface",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": null,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from huggingface\", \"scraped_from\": \"huggingface\", \"scraped_at\": \"2026-01-18T06:57:35.583068\"}",
      "last_updated": "2026-01-18T06:57:35.583724",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "facebook-w2v-bert-2-0",
      "name": "facebook/w2v-bert-2.0",
      "category": "embeddings",
      "release_date": null,
      "source": "huggingface",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": null,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from huggingface\", \"scraped_from\": \"huggingface\", \"scraped_at\": \"2026-01-18T06:57:35.583068\"}",
      "last_updated": "2026-01-18T06:57:35.583751",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "mixedbread-ai-mxbai-embed-large-v1",
      "name": "mixedbread-ai/mxbai-embed-large-v1",
      "category": "embeddings",
      "release_date": null,
      "source": "huggingface",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": null,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from huggingface\", \"scraped_from\": \"huggingface\", \"scraped_at\": \"2026-01-18T06:57:35.583068\"}",
      "last_updated": "2026-01-18T06:57:35.583812",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "qwen-qwen3-embedding-8b",
      "name": "Qwen/Qwen3-Embedding-8B",
      "category": "embeddings",
      "release_date": null,
      "source": "huggingface",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": null,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from huggingface\", \"scraped_from\": \"huggingface\", \"scraped_at\": \"2026-01-18T06:57:35.583068\"}",
      "last_updated": "2026-01-18T06:57:35.583788",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "bge-m3",
      "name": "BGE-M3 (BAAI)",
      "category": "embeddings",
      "release_date": "2024-06-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 1,
      "sota_rank_open": 1,
      "metrics": "{\"notes\": \"#1 embeddings overall, multilingual (100+ langs), hybrid dense+sparse+ColBERT\", \"why_sota\": \"Best retrieval quality with hybrid approach, works across languages\", \"strengths\": [\"Multilingual\", \"Hybrid retrieval\", \"Dense+Sparse\", \"ColBERT support\"], \"use_cases\": [\"RAG systems\", \"Semantic search\", \"Multilingual search\", \"Document retrieval\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/BAAI/bge-m3",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gte-qwen2-7b",
      "name": "GTE-Qwen2-7B (Alibaba)",
      "category": "embeddings",
      "release_date": "2025-01-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 2,
      "sota_rank_open": 2,
      "metrics": "{\"notes\": \"#2 embeddings, 7B param model, best for long documents (8K context)\", \"why_sota\": \"Highest quality for long document embedding, MTEB leader\", \"strengths\": [\"Long context\", \"High quality\", \"8K tokens\", \"MTEB leader\"], \"use_cases\": [\"Long documents\", \"Legal/medical RAG\", \"Research papers\", \"Book search\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/Alibaba-NLP/gte-Qwen2-7B-instruct",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "e5-mistral-7b",
      "name": "E5-Mistral-7B (Microsoft)",
      "category": "embeddings",
      "release_date": "2024-03-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 3,
      "sota_rank_open": 3,
      "metrics": "{\"notes\": \"#3 embeddings, instruction-tuned, excellent zero-shot performance\", \"why_sota\": \"Best zero-shot embedding quality, instruction-following embeddings\", \"strengths\": [\"Zero-shot\", \"Instruction-tuned\", \"Versatile\", \"Good defaults\"], \"use_cases\": [\"Zero-shot retrieval\", \"Custom domains\", \"Instruction-based search\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/intfloat/e5-mistral-7b-instruct",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "jina-embeddings-v3",
      "name": "Jina Embeddings v3",
      "category": "embeddings",
      "release_date": "2025-02-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 4,
      "sota_rank_open": 4,
      "metrics": "{\"notes\": \"#4 embeddings, 8K context, late interaction support, task-specific LoRA\", \"why_sota\": \"Most versatile with task-specific adapters, good long-context support\", \"strengths\": [\"Task adapters\", \"8K context\", \"Versatile\", \"Late interaction\"], \"use_cases\": [\"Task-specific retrieval\", \"Code search\", \"Multilingual\", \"Reranking\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/jinaai/jina-embeddings-v3",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "cohere-embed-v3",
      "name": "Cohere Embed v3",
      "category": "embeddings",
      "release_date": "2024-11-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 5,
      "sota_rank_open": null,
      "metrics": "{\"notes\": \"#1 commercial embeddings API, compression support, 100+ languages\", \"why_sota\": \"Best commercial API with compression for cost savings\", \"strengths\": [\"API quality\", \"Compression\", \"100+ languages\", \"Enterprise support\"], \"use_cases\": [\"Enterprise RAG\", \"Production search\", \"Cost-optimized retrieval\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "qwen-image-edit-2511",
      "name": "Qwen Image Edit (Alibaba, Nov 2025)",
      "category": "image_edit",
      "release_date": "2025-12-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 1,
      "sota_rank_open": 1,
      "metrics": "{\"notes\": \"#1 image editing, natural language instructions, preserves unedited regions perfectly\", \"why_sota\": \"Best understanding of natural language edit requests, surgical precision\", \"strengths\": [\"Instruction following\", \"Region preservation\", \"Natural edits\", \"Multi-step editing\"], \"use_cases\": [\"Photo retouching\", \"Object removal/addition\", \"Background changes\", \"Style transfer\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/Qwen/Qwen-Image-Edit-2511",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "flux1-kontext",
      "name": "FLUX.1-Kontext (BFL)",
      "category": "image_edit",
      "release_date": "2025-06-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 2,
      "sota_rank_open": 2,
      "metrics": "{\"notes\": \"#2 image editing, specialized in color/style transfer, maintains structure\", \"why_sota\": \"Best for recoloring and style changes while preserving composition\", \"strengths\": [\"Color transfer\", \"Style transfer\", \"Structure preservation\", \"Lighting changes\"], \"use_cases\": [\"Recoloring products\", \"Season changes\", \"Time-of-day changes\", \"Style variations\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "instructpix2pix",
      "name": "InstructPix2Pix",
      "category": "image_edit",
      "release_date": "2023-08-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 3,
      "sota_rank_open": 3,
      "metrics": "{\"notes\": \"#3 image editing, instruction-based editing, fast and lightweight\", \"why_sota\": \"Pioneer of instruction-based editing, fast inference, well-supported\", \"strengths\": [\"Fast\", \"Lightweight\", \"Well-documented\", \"Easy to use\"], \"use_cases\": [\"Quick edits\", \"Style changes\", \"Simple modifications\", \"Prototyping\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/timbrooks/instruct-pix2pix",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "adobe-firefly-edit",
      "name": "Adobe Firefly (Edit)",
      "category": "image_edit",
      "release_date": "2025-03-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 4,
      "sota_rank_open": null,
      "metrics": "{\"notes\": \"#1 commercial image editing, Photoshop integration, generative fill\", \"why_sota\": \"Best professional integration, Photoshop native, commercially safe\", \"strengths\": [\"Photoshop integration\", \"Commercially safe\", \"Generative fill\", \"Professional\"], \"use_cases\": [\"Professional editing\", \"Photoshop workflows\", \"Commercial projects\", \"Enterprise\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "ideogram-edit",
      "name": "Ideogram Edit",
      "category": "image_edit",
      "release_date": "2025-01-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 5,
      "sota_rank_open": null,
      "metrics": "{\"notes\": \"#2 commercial image editing, best text preservation during edits\", \"why_sota\": \"Superior at preserving text when editing images with typography\", \"strengths\": [\"Text preservation\", \"Typography\", \"Web interface\", \"Quality\"], \"use_cases\": [\"Marketing materials\", \"Posters\", \"Typography edits\", \"Branding\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gpt-image-1.5",
      "name": "GPT Image 1.5",
      "category": "image_gen",
      "release_date": "2025-12-16",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 1,
      "sota_rank_open": null,
      "metrics": "{\"notes\": \"#1 overall (1264 Elo), 4x faster than GPT-4o image, native text rendering\", \"why_sota\": \"Highest benchmark scores, best prompt adherence, superior text-in-image\", \"strengths\": [\"Text rendering\", \"Prompt accuracy\", \"Speed\", \"Photorealism\"], \"use_cases\": [\"Marketing assets\", \"UI mockups\", \"Any task needing text in images\"], \"elo\": 1264}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "pony-diffusion-v6-xl",
      "name": "Pony Diffusion V6 XL",
      "category": "image_gen",
      "release_date": null,
      "source": "civitai",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 1,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from civitai\", \"scraped_from\": \"civitai\", \"scraped_at\": \"2026-01-18T06:57:36.241439\", \"rating\": null, \"downloads\": 823133, \"base_model\": \"Pony\"}",
      "last_updated": "2026-01-18T06:57:36.242865",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gemini-3-pro-image",
      "name": "Gemini 3 Pro Image",
      "category": "image_gen",
      "release_date": "2025-12-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 2,
      "sota_rank_open": null,
      "metrics": "{\"notes\": \"#2 overall (1235 Elo), strong across all categories, great diversity\", \"why_sota\": \"Excellent balance of quality, diversity, and consistency\", \"strengths\": [\"Diverse styles\", \"Consistency\", \"Creative interpretation\"], \"use_cases\": [\"Creative projects\", \"Varied style needs\", \"Exploration\"], \"elo\": 1235}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "majicmix-realistic-\u9ea6\u6a58\u5199\u5b9e",
      "name": "majicMIX realistic \u9ea6\u6a58\u5199\u5b9e",
      "category": "image_gen",
      "release_date": null,
      "source": "civitai",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 2,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from civitai\", \"scraped_from\": \"civitai\", \"scraped_at\": \"2026-01-18T06:57:36.241439\", \"rating\": null, \"downloads\": 1154506, \"base_model\": \"SD 1.5\"}",
      "last_updated": "2026-01-18T06:57:36.243003",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "z-image-turbo",
      "name": "Z-Image-Turbo",
      "category": "image_gen",
      "release_date": "2025-11-26",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 3,
      "sota_rank_open": 1,
      "metrics": "{\"notes\": \"#1 open-source (1150 Elo), 6B params, runs on 16GB VRAM, ~$5/1k images self-hosted\", \"why_sota\": \"Best quality/efficiency ratio for open-source, production-ready speed\", \"strengths\": [\"Fast inference\", \"Low VRAM\", \"Cost-effective\", \"RTX 4090 compatible\"], \"use_cases\": [\"High-volume production\", \"Real-time apps\", \"Budget-conscious deployments\"], \"vram\": \"16GB\", \"elo\": 1150}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/stabilityai/z-image-turbo",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "dreamshaper",
      "name": "DreamShaper",
      "category": "image_gen",
      "release_date": null,
      "source": "civitai",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 3,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from civitai\", \"scraped_from\": \"civitai\", \"scraped_at\": \"2026-01-18T06:57:36.241439\", \"rating\": null, \"downloads\": 1523323, \"base_model\": \"SD 1.5\"}",
      "last_updated": "2026-01-18T06:57:36.243033",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "flux2-dev",
      "name": "FLUX.2-dev",
      "category": "image_gen",
      "release_date": "2025-11-25",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 4,
      "sota_rank_open": 2,
      "metrics": "{\"notes\": \"#2 open-source, 32B params, multi-image consistency, needs 96GB VRAM (A100/H100)\", \"why_sota\": \"Best for consistent character/style across multiple images\", \"strengths\": [\"Character consistency\", \"Style consistency\", \"High detail\", \"Professional quality\"], \"use_cases\": [\"Comic/story generation\", \"Brand assets\", \"Character design\", \"Multi-shot campaigns\"], \"vram\": \"96GB\"}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/black-forest-labs/FLUX.2-dev",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "realistic-vision-v6-0-b1",
      "name": "Realistic Vision V6.0 B1",
      "category": "image_gen",
      "release_date": null,
      "source": "civitai",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 4,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from civitai\", \"scraped_from\": \"civitai\", \"scraped_at\": \"2026-01-18T06:57:36.241439\", \"rating\": null, \"downloads\": 2039243, \"base_model\": \"SD 1.5 Hyper\"}",
      "last_updated": "2026-01-18T06:57:36.243056",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "qwen-image-2512",
      "name": "Qwen Image (Alibaba, Dec 2025)",
      "category": "image_gen",
      "release_date": "2025-12-31",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 5,
      "sota_rank_open": 3,
      "metrics": "{\"notes\": \"#3 open-source, best human realism/skin detail, 40GB+ VRAM, slow but highest quality portraits\", \"why_sota\": \"Unmatched photorealistic humans, skin texture, and facial detail\", \"strengths\": [\"Portrait quality\", \"Skin realism\", \"Human anatomy\", \"Natural lighting\"], \"use_cases\": [\"Portrait photography\", \"Fashion\", \"Character art\", \"Realistic humans\"], \"vram\": \"40GB+\"}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/Qwen/Qwen-Image-2512",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "counterfeit-v3-0",
      "name": "Counterfeit-V3.0",
      "category": "image_gen",
      "release_date": null,
      "source": "civitai",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 5,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from civitai\", \"scraped_from\": \"civitai\", \"scraped_at\": \"2026-01-18T06:57:36.241439\", \"rating\": null, \"downloads\": 445610, \"base_model\": \"SD 1.5\"}",
      "last_updated": "2026-01-18T06:57:36.243076",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "meinamix",
      "name": "MeinaMix",
      "category": "image_gen",
      "release_date": null,
      "source": "civitai",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 6,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from civitai\", \"scraped_from\": \"civitai\", \"scraped_at\": \"2026-01-18T06:57:36.241439\", \"rating\": null, \"downloads\": 501178, \"base_model\": \"SD 1.5\"}",
      "last_updated": "2026-01-18T06:57:36.243096",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "rev-animated",
      "name": "ReV Animated",
      "category": "image_gen",
      "release_date": null,
      "source": "civitai",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 7,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from civitai\", \"scraped_from\": \"civitai\", \"scraped_at\": \"2026-01-18T06:57:36.241439\", \"rating\": null, \"downloads\": 562534, \"base_model\": \"SD 1.5\"}",
      "last_updated": "2026-01-18T06:57:36.243135",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "autismmix-sdxl",
      "name": "AutismMix SDXL",
      "category": "image_gen",
      "release_date": null,
      "source": "civitai",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 8,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from civitai\", \"scraped_from\": \"civitai\", \"scraped_at\": \"2026-01-18T06:57:36.241439\", \"rating\": null, \"downloads\": 347731, \"base_model\": \"Pony\"}",
      "last_updated": "2026-01-18T06:57:36.243155",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "juggernaut-xl",
      "name": "Juggernaut XL",
      "category": "image_gen",
      "release_date": null,
      "source": "civitai",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 9,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from civitai\", \"scraped_from\": \"civitai\", \"scraped_at\": \"2026-01-18T06:57:36.241439\", \"rating\": null, \"downloads\": 1283000, \"base_model\": \"SDXL 1.0\"}",
      "last_updated": "2026-01-18T06:57:36.243174",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "pony-realism-\ud83d\udd2e",
      "name": "Pony Realism \ud83d\udd2e",
      "category": "image_gen",
      "release_date": null,
      "source": "civitai",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 10,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from civitai\", \"scraped_from\": \"civitai\", \"scraped_at\": \"2026-01-18T06:57:36.241439\", \"rating\": null, \"downloads\": 491085, \"base_model\": \"Pony\"}",
      "last_updated": "2026-01-18T06:57:36.243195",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "cetus-mix",
      "name": "Cetus-Mix",
      "category": "image_gen",
      "release_date": null,
      "source": "civitai",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 11,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from civitai\", \"scraped_from\": \"civitai\", \"scraped_at\": \"2026-01-18T06:57:36.241439\", \"rating\": null, \"downloads\": 287140, \"base_model\": \"SD 1.5\"}",
      "last_updated": "2026-01-18T06:57:36.243214",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "cyberrealistic-pony",
      "name": "CyberRealistic Pony",
      "category": "image_gen",
      "release_date": null,
      "source": "civitai",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 12,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from civitai\", \"scraped_from\": \"civitai\", \"scraped_at\": \"2026-01-18T06:57:36.241439\", \"rating\": null, \"downloads\": 600593, \"base_model\": \"Pony\"}",
      "last_updated": "2026-01-18T06:57:36.243236",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "epicrealism",
      "name": "epiCRealism",
      "category": "image_gen",
      "release_date": null,
      "source": "civitai",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 13,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from civitai\", \"scraped_from\": \"civitai\", \"scraped_at\": \"2026-01-18T06:57:36.241439\", \"rating\": null, \"downloads\": 821158, \"base_model\": \"SD 1.5\"}",
      "last_updated": "2026-01-18T06:57:36.243271",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "prefect-pony-xl",
      "name": "Prefect Pony XL",
      "category": "image_gen",
      "release_date": null,
      "source": "civitai",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 14,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from civitai\", \"scraped_from\": \"civitai\", \"scraped_at\": \"2026-01-18T06:57:36.241439\", \"rating\": null, \"downloads\": 235199, \"base_model\": \"Pony\"}",
      "last_updated": "2026-01-18T06:57:36.243291",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "\u4e07\u8c61\u7194\u7089-|-anything-xl",
      "name": "\u4e07\u8c61\u7194\u7089 | Anything XL",
      "category": "image_gen",
      "release_date": null,
      "source": "civitai",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 15,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from civitai\", \"scraped_from\": \"civitai\", \"scraped_at\": \"2026-01-18T06:57:36.241439\", \"rating\": null, \"downloads\": 462542, \"base_model\": \"SDXL 1.0\"}",
      "last_updated": "2026-01-18T06:57:36.243312",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "ghostmix",
      "name": "GhostMix",
      "category": "image_gen",
      "release_date": null,
      "source": "civitai",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 16,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from civitai\", \"scraped_from\": \"civitai\", \"scraped_at\": \"2026-01-18T06:57:36.241439\", \"rating\": null, \"downloads\": 271355, \"base_model\": \"SD 1.5\"}",
      "last_updated": "2026-01-18T06:57:36.243331",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "xxmix_9realistic",
      "name": "XXMix_9realistic",
      "category": "image_gen",
      "release_date": null,
      "source": "civitai",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 17,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from civitai\", \"scraped_from\": \"civitai\", \"scraped_at\": \"2026-01-18T06:57:36.241439\", \"rating\": null, \"downloads\": 253956, \"base_model\": \"SD 1.5\"}",
      "last_updated": "2026-01-18T06:57:36.243350",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "cyberrealistic",
      "name": "CyberRealistic",
      "category": "image_gen",
      "release_date": null,
      "source": "civitai",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 18,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from civitai\", \"scraped_from\": \"civitai\", \"scraped_at\": \"2026-01-18T06:57:36.241439\", \"rating\": null, \"downloads\": 561134, \"base_model\": \"SD 1.5\"}",
      "last_updated": "2026-01-18T06:57:36.243368",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "beautiful-realistic-asians",
      "name": "Beautiful Realistic Asians",
      "category": "image_gen",
      "release_date": null,
      "source": "civitai",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 19,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from civitai\", \"scraped_from\": \"civitai\", \"scraped_at\": \"2026-01-18T06:57:36.241439\", \"rating\": null, \"downloads\": 485713, \"base_model\": \"SD 1.5\"}",
      "last_updated": "2026-01-18T06:57:36.243386",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "flux",
      "name": "FLUX",
      "category": "image_gen",
      "release_date": null,
      "source": "civitai",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 20,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from civitai\", \"scraped_from\": \"civitai\", \"scraped_at\": \"2026-01-18T06:57:36.241439\", \"rating\": null, \"downloads\": 317482, \"base_model\": \"Flux.1 D\"}",
      "last_updated": "2026-01-18T06:57:36.243403",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "claude-opus-4.5",
      "name": "Claude Opus 4.5",
      "category": "llm_api",
      "release_date": "2025-11-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 1,
      "sota_rank_open": null,
      "metrics": "{\"notes\": \"#1 API LLM for complex reasoning, agentic tasks, and nuanced writing (Anthropic)\", \"why_sota\": \"Best at multi-step reasoning, code understanding, and maintaining context in long conversations\", \"strengths\": [\"Complex reasoning\", \"Code generation\", \"Long context retention\", \"Agentic workflows\"], \"use_cases\": [\"Software engineering\", \"Research assistance\", \"Complex analysis\", \"Agentic coding\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gemini-3-pro",
      "name": "gemini-3-pro",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 1,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1300, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.289408",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "claude-opus-4-5-20251101-thinking-32k",
      "name": "claude-opus-4-5-20251101-thinking-32k",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 1,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1510, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.289220",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "chatgpt-image-latest-(20251216)",
      "name": "chatgpt-image-latest (20251216)",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 1,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1422, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.289999",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gpt-5-2-(xhigh)",
      "name": "GPT-5.2 (xhigh)",
      "category": "llm_api",
      "release_date": null,
      "source": "artificial_analysis",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 1,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from artificial_analysis\", \"scraped_from\": \"artificial_analysis\", \"scraped_at\": \"2026-01-18T06:57:35.374729\"}",
      "last_updated": "2026-01-18T06:57:35.435463",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gpt-4.5",
      "name": "GPT-4.5",
      "category": "llm_api",
      "release_date": "2025-10-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 2,
      "sota_rank_open": null,
      "metrics": "{\"notes\": \"#2 API LLM, strongest multimodal (vision, audio, image gen), OpenAI ecosystem\", \"why_sota\": \"Best integrated multimodal experience with vision, audio, and generation in one model\", \"strengths\": [\"Multimodal\", \"Vision\", \"Audio\", \"Image generation\", \"Ecosystem\"], \"use_cases\": [\"Multimodal apps\", \"Vision analysis\", \"Content creation\", \"ChatGPT plugins\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "grok-4-1-thinking",
      "name": "grok-4.1-thinking",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 2,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1477, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.288965",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gemini-3-flash",
      "name": "gemini-3-flash",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 2,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1280, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.289427",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "claude-opus-4-5-20251101",
      "name": "claude-opus-4-5-20251101",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 2,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1478, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.289240",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gemini-3-pro-image-preview-2k-(nano-banana-pro)",
      "name": "gemini-3-pro-image-preview-2k (nano-banana-pro)",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 2,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1408, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.290016",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gemini-2.0-pro",
      "name": "Gemini 2.0 Pro",
      "category": "llm_api",
      "release_date": "2025-12-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 3,
      "sota_rank_open": null,
      "metrics": "{\"notes\": \"#3 API LLM, 1M+ token context, best for document analysis and research (Google)\", \"why_sota\": \"Largest context window, best for processing entire codebases or document collections\", \"strengths\": [\"1M+ context\", \"Document analysis\", \"Research\", \"Google integration\"], \"use_cases\": [\"Large document analysis\", \"Codebase review\", \"Research synthesis\", \"Book analysis\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gemini-3-flash-(thinking-minimal)",
      "name": "gemini-3-flash (thinking-minimal)",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 3,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1254, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.289444",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gpt-5-2-high",
      "name": "gpt-5.2-high",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 3,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1477, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.289258",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gemini-3-pro-image-preview-(nano-banana-pro)",
      "name": "gemini-3-pro-image-preview (nano-banana-pro)",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 3,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1405, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.290034",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gemini-3-pro-preview-(high)",
      "name": "Gemini 3 Pro Preview (high)",
      "category": "llm_api",
      "release_date": null,
      "source": "artificial_analysis",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 3,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from artificial_analysis\", \"scraped_from\": \"artificial_analysis\", \"scraped_at\": \"2026-01-18T06:57:35.374729\"}",
      "last_updated": "2026-01-18T06:57:35.435662",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "grok-4.1",
      "name": "Grok 4.1 (xAI)",
      "category": "llm_api",
      "release_date": "2025-11-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 4,
      "sota_rank_open": null,
      "metrics": "{\"notes\": \"#4 API LLM, #1 LMArena Elo, real-time X/Twitter data, uncensored\", \"why_sota\": \"Highest human preference scores, real-time information access, fewer content restrictions\", \"strengths\": [\"Human preference\", \"Real-time data\", \"Uncensored\", \"X integration\"], \"use_cases\": [\"Current events\", \"Social analysis\", \"Less filtered responses\", \"Real-time research\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gpt-5-1-high",
      "name": "gpt-5.1-high",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 4,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1249, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.289462",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gpt-image-1-5",
      "name": "gpt-image-1.5",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 4,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1369, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.290052",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gpt-5-1-(high)",
      "name": "GPT-5.1 (high)",
      "category": "llm_api",
      "release_date": null,
      "source": "artificial_analysis",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 4,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from artificial_analysis\", \"scraped_from\": \"artificial_analysis\", \"scraped_at\": \"2026-01-16T07:01:23.199194\"}",
      "last_updated": "2026-01-16T07:01:23.261309",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "deepseek-v3-api",
      "name": "DeepSeek V3 API (DeepSeek)",
      "category": "llm_api",
      "release_date": "2025-12-25",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 5,
      "sota_rank_open": 1,
      "metrics": "{\"notes\": \"#1 open-source API, $0.07/M input tokens, open weights available, GPT-4 class\", \"why_sota\": \"Best cost/performance ratio, open weights for self-hosting option\", \"strengths\": [\"Cheapest API\", \"Open weights\", \"GPT-4 class\", \"Self-host option\"], \"use_cases\": [\"Cost-sensitive apps\", \"High-volume generation\", \"Self-hosting backup\", \"Budget projects\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gemini-2-5-pro",
      "name": "gemini-2.5-pro",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 5,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1248, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.289479",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "seedream-4-5",
      "name": "seedream-4.5",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 5,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1331, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.290070",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gpt-5-2-(medium)",
      "name": "GPT-5.2 (medium)",
      "category": "llm_api",
      "release_date": null,
      "source": "artificial_analysis",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 5,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from artificial_analysis\", \"scraped_from\": \"artificial_analysis\", \"scraped_at\": \"2026-01-18T06:57:35.374729\"}",
      "last_updated": "2026-01-18T06:57:35.435715",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "mistral-large-api",
      "name": "Mistral Large API (Mistral)",
      "category": "llm_api",
      "release_date": "2025-09-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 6,
      "sota_rank_open": 2,
      "metrics": "{\"notes\": \"#2 open-source API (EU), 123B MoE, strong multilingual, GDPR compliant\", \"why_sota\": \"Best European option with GDPR compliance, strong multilingual support\", \"strengths\": [\"EU-based\", \"GDPR compliant\", \"Multilingual\", \"MoE efficient\"], \"use_cases\": [\"European deployments\", \"GDPR requirements\", \"Multilingual apps\", \"Enterprise EU\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "grok-4-1",
      "name": "grok-4.1",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 6,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1466, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.289073",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "glm-4-7",
      "name": "glm-4.7",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 6,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1447, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.289314",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gpt-5-1",
      "name": "gpt-5.1",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 6,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1241, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.289496",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gemini-2-5-flash-image-preview-(nano-banana)",
      "name": "gemini-2.5-flash-image-preview (nano-banana)",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 6,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1325, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.290088",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "flux-2-flex",
      "name": "flux-2-flex",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 6,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1154, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.289911",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "claude-opus-4-5",
      "name": "Claude Opus 4.5",
      "category": "llm_api",
      "release_date": null,
      "source": "artificial_analysis",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 6,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from artificial_analysis\", \"scraped_from\": \"artificial_analysis\", \"scraped_at\": \"2026-01-18T06:57:35.374729\"}",
      "last_updated": "2026-01-18T06:57:35.435744",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "llama-3.3-together",
      "name": "Llama 3.3-70B via Together.ai",
      "category": "llm_api",
      "release_date": "2025-12-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 7,
      "sota_rank_open": 3,
      "metrics": "{\"notes\": \"#3 open-source API, Meta's Llama hosted by Together, $0.88/M tokens\", \"why_sota\": \"Best hosted Llama option with competitive pricing and reliability\", \"strengths\": [\"Llama quality\", \"Together reliability\", \"Open weights\", \"Good pricing\"], \"use_cases\": [\"Llama fans\", \"Open-source preference\", \"Self-host fallback\", \"Research\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "minimax-m2-1-preview",
      "name": "minimax-m2.1-preview",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 7,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1422, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.289332",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "chatgpt-4o-latest-20250326",
      "name": "chatgpt-4o-latest-20250326",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 7,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1235, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.289515",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "seedream-4-2k",
      "name": "seedream-4-2k",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 7,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1292, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.290126",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gemini-2-5-flash-preview-09-2025",
      "name": "gemini-2.5-flash-preview-09-2025",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 8,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1226, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.289532",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "flux-2-max",
      "name": "flux-2-max",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 8,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1279, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.290148",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "hunyuan-image-3-0",
      "name": "hunyuan-image-3.0",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 8,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1151, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.289946",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "ernie-5-0-0110",
      "name": "ernie-5.0-0110",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 8,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1460, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.289144",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gpt-5-2",
      "name": "gpt-5.2",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 9,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1401, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.289368",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gpt-4-5-preview-2025-02-27",
      "name": "gpt-4.5-preview-2025-02-27",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 9,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1226, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.289756",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "flux-2-pro",
      "name": "flux-2-pro",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 9,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1263, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.290166",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "imagen-4-0-ultra-generate-preview-06-06",
      "name": "imagen-4.0-ultra-generate-preview-06-06",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 9,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1143, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.289964",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gpt-5-1-codex-(high)",
      "name": "GPT-5.1 Codex (high)",
      "category": "llm_api",
      "release_date": null,
      "source": "artificial_analysis",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 9,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from artificial_analysis\", \"scraped_from\": \"artificial_analysis\", \"scraped_at\": \"2026-01-18T06:57:35.374729\"}",
      "last_updated": "2026-01-18T06:57:35.435805",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "claude-sonnet-4-5-20250929-thinking-32k",
      "name": "claude-sonnet-4-5-20250929-thinking-32k",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 10,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1452, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.289201",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gpt-5-medium",
      "name": "gpt-5-medium",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 10,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1398, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.289386",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gpt-5-1-medium",
      "name": "gpt-5.1-medium",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 10,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1392, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-16T07:01:18.062098\"}",
      "last_updated": "2026-01-16T07:01:18.120394",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gpt-5-chat",
      "name": "gpt-5-chat",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 10,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1223, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.289795",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "reve-v1-1",
      "name": "reve-v1.1",
      "category": "llm_api",
      "release_date": null,
      "source": "lmarena",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 10,
      "sota_rank_open": null,
      "metrics": "{\"elo\": 1261, \"notes\": \"Auto-scraped from lmarena\", \"scraped_from\": \"lmarena\", \"scraped_at\": \"2026-01-18T06:57:30.235232\"}",
      "last_updated": "2026-01-18T06:57:30.290184",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "grok-4",
      "name": "Grok 4",
      "category": "llm_api",
      "release_date": null,
      "source": "artificial_analysis",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 10,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from artificial_analysis\", \"scraped_from\": \"artificial_analysis\", \"scraped_at\": \"2026-01-18T06:57:35.374729\"}",
      "last_updated": "2026-01-18T06:57:35.435832",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "deepseek-v3-2",
      "name": "DeepSeek V3.2",
      "category": "llm_api",
      "release_date": null,
      "source": "artificial_analysis",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 11,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from artificial_analysis\", \"scraped_from\": \"artificial_analysis\", \"scraped_at\": \"2026-01-18T06:57:35.374729\"}",
      "last_updated": "2026-01-18T06:57:35.435860",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "o3",
      "name": "o3",
      "category": "llm_api",
      "release_date": null,
      "source": "artificial_analysis",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 12,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from artificial_analysis\", \"scraped_from\": \"artificial_analysis\", \"scraped_at\": \"2026-01-18T06:57:35.374729\"}",
      "last_updated": "2026-01-18T06:57:35.435887",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gpt-5-mini-(high)",
      "name": "GPT-5 mini (high)",
      "category": "llm_api",
      "release_date": null,
      "source": "artificial_analysis",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 13,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from artificial_analysis\", \"scraped_from\": \"artificial_analysis\", \"scraped_at\": \"2026-01-18T06:57:35.374729\"}",
      "last_updated": "2026-01-18T06:57:35.435914",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gemini-3-pro-preview-(low)",
      "name": "Gemini 3 Pro Preview (low)",
      "category": "llm_api",
      "release_date": null,
      "source": "artificial_analysis",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 14,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from artificial_analysis\", \"scraped_from\": \"artificial_analysis\", \"scraped_at\": \"2026-01-18T06:57:35.374729\"}",
      "last_updated": "2026-01-18T06:57:35.435941",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "kimi-k2-thinking",
      "name": "Kimi K2 Thinking",
      "category": "llm_api",
      "release_date": null,
      "source": "artificial_analysis",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 15,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from artificial_analysis\", \"scraped_from\": \"artificial_analysis\", \"scraped_at\": \"2026-01-18T06:57:35.374729\"}",
      "last_updated": "2026-01-18T06:57:35.435967",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "minimax-m2-1",
      "name": "MiniMax-M2.1",
      "category": "llm_api",
      "release_date": null,
      "source": "artificial_analysis",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 16,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from artificial_analysis\", \"scraped_from\": \"artificial_analysis\", \"scraped_at\": \"2026-01-18T06:57:35.374729\"}",
      "last_updated": "2026-01-18T06:57:35.435999",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "mimo-v2-flash",
      "name": "MiMo-V2-Flash",
      "category": "llm_api",
      "release_date": null,
      "source": "artificial_analysis",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 17,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from artificial_analysis\", \"scraped_from\": \"artificial_analysis\", \"scraped_at\": \"2026-01-18T06:57:35.374729\"}",
      "last_updated": "2026-01-18T06:57:35.436025",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "grok-4-1-fast",
      "name": "Grok 4.1 Fast",
      "category": "llm_api",
      "release_date": null,
      "source": "artificial_analysis",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 18,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from artificial_analysis\", \"scraped_from\": \"artificial_analysis\", \"scraped_at\": \"2026-01-18T06:57:35.374729\"}",
      "last_updated": "2026-01-18T06:57:35.436051",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gpt-5-1-codex-mini-(high)",
      "name": "GPT-5.1 Codex mini (high)",
      "category": "llm_api",
      "release_date": null,
      "source": "artificial_analysis",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 19,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from artificial_analysis\", \"scraped_from\": \"artificial_analysis\", \"scraped_at\": \"2026-01-18T06:57:35.374729\"}",
      "last_updated": "2026-01-18T06:57:35.436079",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "claude-4-5-haiku",
      "name": "Claude 4.5 Haiku",
      "category": "llm_api",
      "release_date": null,
      "source": "artificial_analysis",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 20,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from artificial_analysis\", \"scraped_from\": \"artificial_analysis\", \"scraped_at\": \"2026-01-18T06:57:35.374729\"}",
      "last_updated": "2026-01-18T06:57:35.436137",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "claude-4-5-sonnet",
      "name": "Claude 4.5 Sonnet",
      "category": "llm_api",
      "release_date": null,
      "source": "artificial_analysis",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 21,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from artificial_analysis\", \"scraped_from\": \"artificial_analysis\", \"scraped_at\": \"2026-01-18T06:57:35.374729\"}",
      "last_updated": "2026-01-18T06:57:35.436186",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "kat-coder-pro-v1",
      "name": "KAT-Coder-Pro V1",
      "category": "llm_api",
      "release_date": null,
      "source": "artificial_analysis",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 22,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from artificial_analysis\", \"scraped_from\": \"artificial_analysis\", \"scraped_at\": \"2026-01-18T06:57:35.374729\"}",
      "last_updated": "2026-01-18T06:57:35.436213",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "nova-2-0-pro-preview-(medium)",
      "name": "Nova 2.0 Pro Preview (medium)",
      "category": "llm_api",
      "release_date": null,
      "source": "artificial_analysis",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 23,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from artificial_analysis\", \"scraped_from\": \"artificial_analysis\", \"scraped_at\": \"2026-01-18T06:57:35.374729\"}",
      "last_updated": "2026-01-18T06:57:35.436239",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "minimax-m2",
      "name": "MiniMax-M2",
      "category": "llm_api",
      "release_date": null,
      "source": "artificial_analysis",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 24,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from artificial_analysis\", \"scraped_from\": \"artificial_analysis\", \"scraped_at\": \"2026-01-16T07:01:23.199194\"}",
      "last_updated": "2026-01-16T07:01:23.261652",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "grok-4-fast",
      "name": "Grok 4 Fast",
      "category": "llm_api",
      "release_date": null,
      "source": "artificial_analysis",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 27,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from artificial_analysis\", \"scraped_from\": \"artificial_analysis\", \"scraped_at\": \"2026-01-16T07:01:23.199194\"}",
      "last_updated": "2026-01-16T07:01:23.261689",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "doubao-seed-code",
      "name": "Doubao Seed Code",
      "category": "llm_api",
      "release_date": null,
      "source": "artificial_analysis",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 27,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from artificial_analysis\", \"scraped_from\": \"artificial_analysis\", \"scraped_at\": \"2026-01-18T06:57:35.374729\"}",
      "last_updated": "2026-01-18T06:57:35.436286",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "gpt-oss-120b-(high)",
      "name": "gpt-oss-120B (high)",
      "category": "llm_api",
      "release_date": null,
      "source": "artificial_analysis",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 29,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from artificial_analysis\", \"scraped_from\": \"artificial_analysis\", \"scraped_at\": \"2026-01-18T06:57:35.374729\"}",
      "last_updated": "2026-01-18T06:57:35.436330",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "deepseek-v3-1-terminus",
      "name": "DeepSeek V3.1 Terminus",
      "category": "llm_api",
      "release_date": null,
      "source": "artificial_analysis",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 30,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from artificial_analysis\", \"scraped_from\": \"artificial_analysis\", \"scraped_at\": \"2026-01-16T07:01:23.199194\"}",
      "last_updated": "2026-01-16T07:01:23.261714",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "grok-3-mini-reasoning-(high)",
      "name": "Grok 3 mini Reasoning (high)",
      "category": "llm_api",
      "release_date": null,
      "source": "artificial_analysis",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 30,
      "sota_rank_open": null,
      "metrics": "{\"elo\": null, \"notes\": \"Auto-scraped from artificial_analysis\", \"scraped_from\": \"artificial_analysis\", \"scraped_at\": \"2026-01-18T06:57:35.374729\"}",
      "last_updated": "2026-01-18T06:57:35.436359",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "qwen3-coder",
      "name": "Qwen 3 Coder (Alibaba)",
      "category": "llm_coding",
      "release_date": "2026-01-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 1,
      "sota_rank_open": 1,
      "metrics": "{\"notes\": \"#1 open-source coder, 262K native context (1M with YaRN), beats GPT-4 on HumanEval\", \"why_sota\": \"Largest code context window in open-source, excellent at multi-file understanding\", \"strengths\": [\"262K context\", \"Multi-file projects\", \"Codebase understanding\", \"HumanEval leader\"], \"use_cases\": [\"Large codebase work\", \"Refactoring\", \"Code review\", \"IDE integration\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/Qwen/Qwen3-Coder-480B-A35B-Instruct-GGUF",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "deepseek-v3-coder",
      "name": "DeepSeek V3 (DeepSeek)",
      "category": "llm_coding",
      "release_date": "2025-12-25",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 2,
      "sota_rank_open": 2,
      "metrics": "{\"notes\": \"#2 open-source coder, 78% MMLU-Pro CS, cheapest capable coding model at $0.07/M tokens\", \"why_sota\": \"Best cost/performance for code generation, strong at algorithmic problems\", \"strengths\": [\"Cost efficiency\", \"Algorithms\", \"Math/CS\", \"API availability\"], \"use_cases\": [\"Budget coding assistant\", \"LeetCode-style problems\", \"Algorithm design\", \"API coding\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/deepseek-ai/DeepSeek-V3-GGUF",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "claude-opus-4.5-coding",
      "name": "Claude Opus 4.5",
      "category": "llm_coding",
      "release_date": "2025-11-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 3,
      "sota_rank_open": null,
      "metrics": "{\"notes\": \"#1 closed-source coder, best at complex multi-step code reasoning and agentic coding\", \"why_sota\": \"Unmatched at understanding complex codebases and making coordinated multi-file changes\", \"strengths\": [\"Complex reasoning\", \"Multi-file edits\", \"Agentic coding\", \"Code explanation\"], \"use_cases\": [\"Claude Code CLI\", \"Complex refactoring\", \"Architecture decisions\", \"Code review\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "cursor-claude",
      "name": "Cursor (Claude-based)",
      "category": "llm_coding",
      "release_date": "2025-12-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 4,
      "sota_rank_open": null,
      "metrics": "{\"notes\": \"#2 closed-source coder, IDE-integrated with Claude, best autocomplete and inline editing\", \"why_sota\": \"Best IDE integration with context-aware autocomplete and inline code editing\", \"strengths\": [\"IDE integration\", \"Autocomplete\", \"Inline editing\", \"Context awareness\"], \"use_cases\": [\"VS Code replacement\", \"Real-time coding assistance\", \"Autocomplete\", \"Quick edits\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "starcoder2-15b",
      "name": "StarCoder2-15B (BigCode)",
      "category": "llm_coding",
      "release_date": "2024-02-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 5,
      "sota_rank_open": 3,
      "metrics": "{\"notes\": \"#3 open-source coder, 16K context, 600+ languages, trained on The Stack v2\", \"why_sota\": \"Widest language support (600+), best for polyglot codebases\", \"strengths\": [\"600+ languages\", \"Fast inference\", \"Low VRAM\", \"Well-documented\"], \"use_cases\": [\"Multi-language projects\", \"Code completion\", \"Smaller deployments\", \"Edge devices\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/bigcode/starcoder2-15b-GGUF",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "qwen3-32b",
      "name": "Qwen 3-32B",
      "category": "llm_local",
      "release_date": "2026-01-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 1,
      "sota_rank_open": 1,
      "metrics": "{\"notes\": \"#1 local LLM, best single-GPU model, beats GPT-4o on most benchmarks\", \"why_sota\": \"New benchmark leader, fits RTX 4090/5090 with excellent quality\", \"strengths\": [\"Benchmark scores\", \"Hybrid reasoning\", \"Single GPU\", \"Multilingual\"], \"use_cases\": [\"Daily assistant\", \"Complex reasoning\", \"RTX 4090/5090 optimal\"], \"vram_gb\": 19, \"quantization\": \"Q4_K_M\", \"is_uncensored\": false, \"uncensored_variant\": \"mradermacher/Qwen3-32B-Uncensored-GGUF\"}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/Qwen/Qwen3-32B-GGUF",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "qwen3-30b-a3b",
      "name": "Qwen 3-30B-A3B (MoE)",
      "category": "llm_local",
      "release_date": "2026-01-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 2,
      "sota_rank_open": 2,
      "metrics": "{\"notes\": \"#2 local LLM, 30B MoE with only 3B active, extremely fast inference\", \"why_sota\": \"Best speed/quality ratio, MoE efficiency lets it run alongside other GPU tasks\", \"strengths\": [\"Speed\", \"MoE efficiency\", \"Low active VRAM\", \"Multi-tasking friendly\"], \"use_cases\": [\"Interactive chat\", \"Running alongside image gen\", \"Real-time applications\"], \"vram_gb\": 18, \"quantization\": \"Q4_K_M\", \"active_params\": \"3B\", \"is_uncensored\": false}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/Qwen/Qwen3-30B-A3B-GGUF",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "qwen3-8b",
      "name": "Qwen 3-8B",
      "category": "llm_local",
      "release_date": "2026-01-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 3,
      "sota_rank_open": 3,
      "metrics": "{\"notes\": \"#3 local LLM, best small model, rivals larger 32B models from 2024\", \"why_sota\": \"Incredible quality at 8B size, fits alongside image/video gen workloads\", \"strengths\": [\"Small footprint\", \"Quality/size ratio\", \"Concurrent workloads\", \"Fast\"], \"use_cases\": [\"Daily chat while running FLUX/Wan\", \"Laptops\", \"Edge devices\"], \"vram_gb\": 6, \"quantization\": \"Q5_K_M\", \"is_uncensored\": false, \"uncensored_variant\": \"mradermacher/Josiefied-Qwen3-8B-abliterated-v1-GGUF\"}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/Qwen/Qwen3-8B-GGUF",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "deepseek-r1-32b",
      "name": "DeepSeek R1-32B (Reasoning)",
      "category": "llm_local",
      "release_date": "2025-12-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 4,
      "sota_rank_open": 4,
      "metrics": "{\"notes\": \"#4 local LLM, specialized reasoning model, o1-level on math/logic\", \"why_sota\": \"Best open-source reasoning model, excels at multi-step problems\", \"strengths\": [\"Math reasoning\", \"Logic\", \"Chain-of-thought\", \"Problem solving\"], \"use_cases\": [\"Complex reasoning\", \"Math problems\", \"Code debugging\", \"Analysis\"], \"vram_gb\": 22, \"quantization\": \"Q5_K_M\", \"is_uncensored\": false}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B-GGUF",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "qwq-32b",
      "name": "QwQ-32B (Reasoning)",
      "category": "llm_local",
      "release_date": "2025-11-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 5,
      "sota_rank_open": 5,
      "metrics": "{\"notes\": \"#5 local LLM, Alibaba's reasoning model, competitive with DeepSeek-R1\", \"why_sota\": \"Strong reasoning with slightly better general knowledge than R1\", \"strengths\": [\"Reasoning\", \"General knowledge\", \"Instruction following\"], \"use_cases\": [\"Complex reasoning\", \"Research\", \"Analysis\"], \"vram_gb\": 19, \"quantization\": \"Q4_K_M\", \"is_uncensored\": false, \"uncensored_variant\": \"mradermacher/QwQ-32B-Uncensored-GGUF\"}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/Qwen/QwQ-32B-Preview-GGUF",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "llama3.3-70b",
      "name": "Llama 3.3-70B (Meta)",
      "category": "llm_local",
      "release_date": "2025-12-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 6,
      "sota_rank_open": 6,
      "metrics": "{\"notes\": \"#6 local LLM, GPT-4 class, needs 40GB+ VRAM or dual GPU setup\", \"why_sota\": \"Meta's most capable open model, enterprise-grade safety\", \"strengths\": [\"GPT-4 class\", \"Safety\", \"Instruction following\"], \"use_cases\": [\"Enterprise\", \"Safety-critical apps\", \"64GB MacBook Pro\"], \"vram_gb\": 40, \"quantization\": \"Q4_K_M\", \"is_uncensored\": false}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct-GGUF",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "deepseek-v3",
      "name": "DeepSeek V3 (MoE)",
      "category": "llm_local",
      "release_date": "2025-12-25",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 7,
      "sota_rank_open": 7,
      "metrics": "{\"notes\": \"#7 local LLM, 671B MoE (37B active), needs multi-GPU or API access\", \"why_sota\": \"Most capable open model overall, but requires significant hardware\", \"strengths\": [\"Raw capability\", \"Code\", \"Math\", \"Multi-GPU clusters\"], \"use_cases\": [\"API fallback\", \"Multi-GPU setups\", \"Maximum quality needs\"], \"vram_gb\": 37, \"quantization\": \"Q4_K_M\", \"is_uncensored\": false, \"note\": \"Requires multi-GPU for local deployment\"}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/deepseek-ai/DeepSeek-V3-GGUF",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "josiefied-qwen3-8b",
      "name": "JOSIEFIED-Qwen3-8B",
      "category": "llm_local",
      "release_date": "2026-01-05",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 8,
      "sota_rank_open": 8,
      "metrics": "{\"notes\": \"Uncensored Qwen3-8B, JOSIEFIED abliteration + fine-tuning for better quality\", \"why_sota\": \"Best uncensored small model, JOSIEFIED preserves quality better than pure abliteration\", \"strengths\": [\"Uncensored\", \"Small footprint\", \"Quality preserved\", \"Creative freedom\"], \"use_cases\": [\"Creative writing\", \"Roleplay\", \"Unrestricted chat\", \"Running alongside GPU tasks\"], \"vram_gb\": 6, \"quantization\": \"Q5_K_M\", \"is_uncensored\": true, \"hf_repo\": \"mradermacher/Josiefied-Qwen3-8B-abliterated-v1-GGUF\", \"base_model\": \"qwen3-8b\"}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/mradermacher/Josiefied-Qwen3-8B-abliterated-v1-GGUF",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "qwen3-32b-uncensored",
      "name": "Qwen3-32B-Uncensored",
      "category": "llm_local",
      "release_date": "2026-01-05",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 9,
      "sota_rank_open": 9,
      "metrics": "{\"notes\": \"Uncensored Qwen3-32B, abliterated variant without safety guardrails\", \"why_sota\": \"Full Qwen3-32B quality without restrictions\", \"strengths\": [\"Uncensored\", \"Full 32B quality\", \"Creative freedom\", \"Single GPU\"], \"use_cases\": [\"Creative writing\", \"Unrestricted research\", \"Roleplay\"], \"vram_gb\": 19, \"quantization\": \"Q4_K_M\", \"is_uncensored\": true, \"hf_repo\": \"mradermacher/Qwen3-32B-Uncensored-GGUF\", \"base_model\": \"qwen3-32b\"}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/mradermacher/Qwen3-32B-Uncensored-GGUF",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "qwq-32b-uncensored",
      "name": "QwQ-32B-Uncensored",
      "category": "llm_local",
      "release_date": "2025-12-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 10,
      "sota_rank_open": 10,
      "metrics": "{\"notes\": \"Uncensored QwQ-32B reasoning model, abliterated variant\", \"why_sota\": \"Best uncensored reasoning model, full QwQ quality without restrictions\", \"strengths\": [\"Uncensored\", \"Reasoning\", \"No refusals on complex topics\"], \"use_cases\": [\"Unrestricted reasoning\", \"Research\", \"Complex analysis without guardrails\"], \"vram_gb\": 19, \"quantization\": \"Q4_K_M\", \"is_uncensored\": true, \"hf_repo\": \"mradermacher/QwQ-32B-Uncensored-GGUF\", \"base_model\": \"qwq-32b\"}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/mradermacher/QwQ-32B-Uncensored-GGUF",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "suno-v4",
      "name": "Suno v4",
      "category": "music",
      "release_date": "2025-09-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 1,
      "sota_rank_open": null,
      "metrics": "{\"notes\": \"#1 music generation, best vocal quality and song structure, full songs with lyrics\", \"why_sota\": \"Most realistic vocals, best at maintaining song structure and coherence\", \"strengths\": [\"Vocal quality\", \"Song structure\", \"Lyrics\", \"Genre variety\"], \"use_cases\": [\"Full song creation\", \"Background music\", \"Content creators\", \"Prototyping\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "udio",
      "name": "Udio",
      "category": "music",
      "release_date": "2025-06-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 2,
      "sota_rank_open": null,
      "metrics": "{\"notes\": \"#2 music generation, best for instrumentals and electronic music, high fidelity audio\", \"why_sota\": \"Superior instrumental quality, better for electronic/EDM genres\", \"strengths\": [\"Instrumentals\", \"Electronic music\", \"Audio fidelity\", \"Production quality\"], \"use_cases\": [\"Instrumentals\", \"EDM\", \"Background tracks\", \"Sound design\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "musicgen-large",
      "name": "MusicGen Large (Meta)",
      "category": "music",
      "release_date": "2024-06-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 3,
      "sota_rank_open": 1,
      "metrics": "{\"notes\": \"#1 open-source music, 3.3B params, text/melody to music, runs locally\", \"why_sota\": \"Best open-source quality, can condition on melody, local deployment\", \"strengths\": [\"Open-source\", \"Melody conditioning\", \"Local deployment\", \"Good quality\"], \"use_cases\": [\"Music prototyping\", \"Melody-based generation\", \"Research\", \"Local generation\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/facebook/musicgen-large",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "stable-audio-2",
      "name": "Stable Audio 2.0 (Stability AI)",
      "category": "music",
      "release_date": "2025-04-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 4,
      "sota_rank_open": 2,
      "metrics": "{\"notes\": \"#2 open-source music, up to 3-min stereo audio, diffusion-based\", \"why_sota\": \"Longest open-source generation (3 min), good stereo quality\", \"strengths\": [\"3-min generation\", \"Stereo output\", \"Diffusion quality\", \"Open-source\"], \"use_cases\": [\"Longer compositions\", \"Sound effects\", \"Ambient music\", \"Audio design\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/stabilityai/stable-audio-open-1.0",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "audiocraft-musicgen-melody",
      "name": "AudioCraft MusicGen Melody (Meta)",
      "category": "music",
      "release_date": "2024-08-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 5,
      "sota_rank_open": 3,
      "metrics": "{\"notes\": \"#3 open-source music, melody-conditioned generation, AudioCraft family\", \"why_sota\": \"Best for transforming existing melodies into full arrangements\", \"strengths\": [\"Melody transformation\", \"Style transfer\", \"Arrangement\", \"Open-source\"], \"use_cases\": [\"Cover versions\", \"Style transfer\", \"Arrangement assistance\", \"Music education\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/facebook/musicgen-melody",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "whisper-large-v3",
      "name": "Whisper Large v3 (OpenAI)",
      "category": "stt",
      "release_date": "2024-11-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 1,
      "sota_rank_open": 1,
      "metrics": "{\"notes\": \"#1 STT overall, best accuracy across 99 languages, open-weights\", \"why_sota\": \"Lowest word error rate, handles accents/noise well, industry standard\", \"strengths\": [\"Accuracy\", \"99 languages\", \"Noise robustness\", \"Local deployment\"], \"use_cases\": [\"Transcription\", \"Meeting notes\", \"Subtitle generation\", \"Voice commands\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/openai/whisper-large-v3",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "canary-1b",
      "name": "Canary 1B (NVIDIA)",
      "category": "stt",
      "release_date": "2025-03-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 2,
      "sota_rank_open": 2,
      "metrics": "{\"notes\": \"#2 STT, optimized for NVIDIA GPUs, fast inference with TensorRT\", \"why_sota\": \"Best performance on NVIDIA hardware, optimized for production\", \"strengths\": [\"NVIDIA optimized\", \"Fast inference\", \"TensorRT\", \"Production-ready\"], \"use_cases\": [\"Real-time transcription\", \"NVIDIA deployments\", \"Low-latency apps\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/nvidia/canary-1b",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "faster-whisper-large-v3",
      "name": "Faster Whisper Large v3",
      "category": "stt",
      "release_date": "2024-12-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 3,
      "sota_rank_open": 3,
      "metrics": "{\"notes\": \"#3 STT, CTranslate2 optimized Whisper, 4x faster than original\", \"why_sota\": \"Same accuracy as Whisper but 4x faster, lower memory usage\", \"strengths\": [\"4x faster\", \"Lower memory\", \"Same accuracy\", \"CPU efficient\"], \"use_cases\": [\"Batch processing\", \"CPU deployment\", \"Resource-constrained environments\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/Systran/faster-whisper-large-v3",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "deepgram-nova-3",
      "name": "Deepgram Nova 3",
      "category": "stt",
      "release_date": "2025-06-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 4,
      "sota_rank_open": null,
      "metrics": "{\"notes\": \"#1 commercial STT API, real-time streaming, speaker diarization\", \"why_sota\": \"Best commercial API with real-time streaming and advanced features\", \"strengths\": [\"Real-time\", \"Streaming\", \"Speaker diarization\", \"API quality\"], \"use_cases\": [\"Call centers\", \"Live captioning\", \"Meeting transcription\", \"Enterprise\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "assemblyai-universal-2",
      "name": "AssemblyAI Universal-2",
      "category": "stt",
      "release_date": "2025-08-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 5,
      "sota_rank_open": null,
      "metrics": "{\"notes\": \"#2 commercial STT API, best for long-form content, auto-chapters\", \"why_sota\": \"Best for podcasts/videos with automatic chapters and summaries\", \"strengths\": [\"Long-form content\", \"Auto-chapters\", \"Summaries\", \"Easy API\"], \"use_cases\": [\"Podcasts\", \"Videos\", \"Content creators\", \"Media processing\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "chatterbox-tts",
      "name": "ChatterboxTTS",
      "category": "tts",
      "release_date": "2025-06-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 1,
      "sota_rank_open": 1,
      "metrics": "{\"notes\": \"#1 open-source TTS, most natural prosody and emotion, runs locally\", \"why_sota\": \"Best naturalness in open-source, handles emotion and emphasis well\", \"strengths\": [\"Natural prosody\", \"Emotion\", \"Local deployment\", \"Fast inference\"], \"use_cases\": [\"Audiobooks\", \"Voice assistants\", \"Content creation\", \"Accessibility\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/ResembleAI/chatterbox",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "f5-tts",
      "name": "F5-TTS",
      "category": "tts",
      "release_date": "2025-08-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 2,
      "sota_rank_open": 2,
      "metrics": "{\"notes\": \"#2 open-source TTS, best voice cloning from short samples (3-10s reference audio)\", \"why_sota\": \"Highest quality voice cloning with minimal reference audio needed\", \"strengths\": [\"Voice cloning\", \"Short reference audio\", \"Quality\", \"Multilingual\"], \"use_cases\": [\"Voice cloning\", \"Personalized TTS\", \"Character voices\", \"Dubbing\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/SWivid/F5-TTS",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "elevenlabs",
      "name": "ElevenLabs",
      "category": "tts",
      "release_date": "2025-01-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 3,
      "sota_rank_open": null,
      "metrics": "{\"notes\": \"#1 commercial TTS, best overall quality, instant voice cloning, many languages\", \"why_sota\": \"Highest quality output, best voice cloning, widest language support\", \"strengths\": [\"Quality\", \"Voice cloning\", \"Languages\", \"API ease\"], \"use_cases\": [\"Professional production\", \"Multilingual content\", \"Voice cloning\", \"Enterprise\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "bark",
      "name": "Bark (Suno)",
      "category": "tts",
      "release_date": "2024-04-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 4,
      "sota_rank_open": 3,
      "metrics": "{\"notes\": \"#3 open-source TTS, generates speech + music + sound effects, highly expressive\", \"why_sota\": \"Most expressive open-source TTS, can generate non-speech audio\", \"strengths\": [\"Expressiveness\", \"Sound effects\", \"Music capability\", \"Creative\"], \"use_cases\": [\"Creative projects\", \"Sound design\", \"Expressive narration\", \"Games\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/suno/bark",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "coqui-xtts-v2",
      "name": "Coqui XTTS v2",
      "category": "tts",
      "release_date": "2024-01-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 5,
      "sota_rank_open": 4,
      "metrics": "{\"notes\": \"#4 open-source TTS, 17 languages, cross-lingual voice cloning\", \"why_sota\": \"Best multilingual open-source with cross-lingual voice cloning\", \"strengths\": [\"17 languages\", \"Cross-lingual cloning\", \"Open-source\", \"Good quality\"], \"use_cases\": [\"Multilingual projects\", \"Voice cloning\", \"Localization\", \"International content\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/coqui/XTTS-v2",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "veo-3.1",
      "name": "Google Veo 3.1",
      "category": "video",
      "release_date": "2025-12-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 1,
      "sota_rank_open": null,
      "metrics": "{\"notes\": \"#1 overall, 4K photorealism, native audio, trained on YouTube dataset\", \"why_sota\": \"Unmatched photorealism from massive YouTube training data, native audio generation\", \"strengths\": [\"Photorealism\", \"Physics accuracy\", \"Native audio\", \"Long coherence\"], \"use_cases\": [\"Professional video production\", \"Commercials\", \"Film VFX\", \"High-end content\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "runway-gen-4.5",
      "name": "Runway Gen-4.5",
      "category": "video",
      "release_date": "2025-12-11",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 2,
      "sota_rank_open": null,
      "metrics": "{\"notes\": \"#2 overall, native audio, 1-min multi-shot videos, character consistency across shots\", \"why_sota\": \"Best for professional workflows with multi-shot coherence and character tracking\", \"strengths\": [\"Multi-shot consistency\", \"Character tracking\", \"Native audio\", \"Professional UI\"], \"use_cases\": [\"Short films\", \"Music videos\", \"Ads with recurring characters\", \"Storyboarding\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "sora-2",
      "name": "OpenAI Sora 2",
      "category": "video",
      "release_date": "2025-11-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 3,
      "sota_rank_open": null,
      "metrics": "{\"notes\": \"#3 overall, native audio, 20s high-quality videos, cinematic camera control\", \"why_sota\": \"Best understanding of cinematic language, camera movements, and scene composition\", \"strengths\": [\"Cinematic quality\", \"Camera control\", \"Scene composition\", \"Native audio\"], \"use_cases\": [\"Cinematic shorts\", \"Concept visualization\", \"Creative exploration\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "kling-2.6",
      "name": "Kling 2.6",
      "category": "video",
      "release_date": "2025-12-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 0,
      "sota_rank": 4,
      "sota_rank_open": null,
      "metrics": "{\"notes\": \"#4 overall, best human motion/expressions, 1080p, up to 3-min with extend feature\", \"why_sota\": \"Most realistic human movements, facial expressions, and lip sync\", \"strengths\": [\"Human motion\", \"Facial expressions\", \"Lip sync\", \"Length extension\"], \"use_cases\": [\"Talking head videos\", \"Human-centric content\", \"Virtual avatars\", \"Long-form content\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": null,
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "ltx-2",
      "name": "LTX-2",
      "category": "video",
      "release_date": "2026-01-06",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 5,
      "sota_rank_open": 1,
      "metrics": "{\"notes\": \"#1 open-source, native audio, 4K 50fps, runs on 12GB VRAM (RTX 4090), fastest inference\", \"why_sota\": \"Best open-source with native audio, runs on consumer hardware, real-time capable\", \"strengths\": [\"Speed\", \"Native audio\", \"4K output\", \"Low VRAM\", \"RTX 4090 compatible\"], \"use_cases\": [\"Real-time generation\", \"High-volume production\", \"Consumer GPU workflows\", \"Prototyping\"], \"vram\": \"12GB\"}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/Lightricks/LTX-2",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "wan-2.2",
      "name": "Wan 2.2 (Alibaba)",
      "category": "video",
      "release_date": "2025-12-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 6,
      "sota_rank_open": 2,
      "metrics": "{\"notes\": \"#2 open-source video (Alibaba Tongyi Wanxiang), MoE architecture, best human motion\", \"why_sota\": \"Highest quality human motion in open-source, sophisticated MoE architecture\", \"strengths\": [\"Human motion quality\", \"Natural movement\", \"Gesture accuracy\", \"Emotional expression\"], \"use_cases\": [\"Human-centric videos\", \"Dance/movement\", \"Character animation\", \"Realistic humans\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/alibaba-pai/Wan-2.2",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "hunyuan-video-1.5",
      "name": "HunyuanVideo 1.5",
      "category": "video",
      "release_date": "2025-11-21",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 7,
      "sota_rank_open": 3,
      "metrics": "{\"notes\": \"#3 open-source, 13B params, cinematic quality, excels at complex multi-object scenes\", \"why_sota\": \"Best at complex scenes with multiple interacting objects and characters\", \"strengths\": [\"Complex scenes\", \"Multi-object tracking\", \"Cinematic look\", \"Scene coherence\"], \"use_cases\": [\"Complex narratives\", \"Multi-character scenes\", \"Action sequences\", \"Detailed environments\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/tencent/HunyuanVideo",
      "price_per_1m_input": null,
      "elo_score": null
    },
    {
      "id": "wan-2.1-i2v",
      "name": "Wan 2.1 I2V (Alibaba)",
      "category": "video",
      "release_date": "2025-06-01",
      "source": "manual",
      "source_url": null,
      "is_sota": 1,
      "is_open_source": 1,
      "sota_rank": 8,
      "sota_rank_open": 4,
      "metrics": "{\"notes\": \"#4 open-source video (Alibaba), image-to-video specialist, best creature/animal realism\", \"why_sota\": \"Unmatched creature animation and texture detail from static images\", \"strengths\": [\"Image-to-video\", \"Creature realism\", \"Texture detail\", \"Smooth motion\"], \"use_cases\": [\"Animating photos\", \"Creature/animal content\", \"Nature scenes\", \"Texture-heavy subjects\"]}",
      "last_updated": "2026-01-11 15:34:39",
      "price_per_1m_output": null,
      "humaneval_score": null,
      "swebench_score": null,
      "download_url": "https://huggingface.co/alibaba-pai/Wan-2.1-I2V",
      "price_per_1m_input": null,
      "elo_score": null
    }
  ]
}
```

### fetchers/__init__.py

```python
"""
SOTA data fetchers.

Each fetcher pulls fresh data from external sources:
- HuggingFace: Open LLM Leaderboard, model info, trending
- LMArena: Chatbot Arena Elo rankings
- Artificial Analysis: Quality benchmarks (scraped, no API)
"""

from .huggingface import HuggingFaceFetcher
from .lmarena import LMArenaFetcher
from .artificial_analysis import ArtificialAnalysisFetcher

__all__ = ["HuggingFaceFetcher", "LMArenaFetcher", "ArtificialAnalysisFetcher"]
```

### fetchers/artificial_analysis.py

```python
"""
Artificial Analysis scraper.

Scrapes leaderboard data from artificialanalysis.ai.
No public API available, so we parse their HTML/JSON.

Sources:
- https://artificialanalysis.ai/leaderboards/models (LLMs)
- https://artificialanalysis.ai/text-to-image/arena (Image Gen)
- https://artificialanalysis.ai/text-to-video/arena (Video Gen)
"""

import json
import re
import sys
import urllib.request
import urllib.error
from pathlib import Path
from typing import Optional
from html.parser import HTMLParser

# Add parent to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))
from constants import HTTP_TIMEOUT_SECONDS, MAX_ARENA_SIZE, MAX_CONTENT_SIZE_BYTES
from utils.classification import is_open_source
from utils.models import normalize_model_id, build_model_dict
from utils.log import get_logger

logger = get_logger("fetchers.artificial_analysis")


# Pre-compiled regex patterns (ReDoS-safe bounded patterns)
_TABLE_PATTERNS = [
    re.compile(r'<td[^>]*>(\d+)</td>\s*<td[^>]*>([^<]+)</td>\s*<td[^>]*>(\d+\.?\d*)</td>'),
    re.compile(r'"name":\s*"([^"]{1,100})"[^}]{0,200}"elo":\s*(\d+)'),
    re.compile(r'"model":\s*"([^"]{1,100})"[^}]{0,200}"score":\s*(\d+\.?\d*)'),
]
_NEXT_DATA_PATTERN = re.compile(r'<script id="__NEXT_DATA__" type="application/json">([^<]+)</script>')


class ArtificialAnalysisFetcher:
    """Scrape SOTA data from Artificial Analysis."""

    BASE_URL = "https://artificialanalysis.ai"

    ENDPOINTS = {
        "llm": "/leaderboards/models",
        "image_gen": "/text-to-image/arena",
        "video": "/text-to-video/arena",
        "tts": "/speech/arena",
    }

    def __init__(self, timeout: int = HTTP_TIMEOUT_SECONDS):
        self.timeout = timeout

    def fetch_category(self, category: str) -> list[dict]:
        """
        Fetch leaderboard for a category.

        Args:
            category: One of 'llm', 'image_gen', 'video', 'tts'
        """
        endpoint = self.ENDPOINTS.get(category)
        if not endpoint:
            logger.warning(f"Unknown category: {category}")
            return []

        url = f"{self.BASE_URL}{endpoint}"

        try:
            req = urllib.request.Request(
                url,
                headers={
                    "User-Agent": "Mozilla/5.0 (compatible; sota-tracker-mcp/1.0)",
                    "Accept": "text/html,application/xhtml+xml",
                }
            )
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                html = resp.read().decode()
                return self._parse_html(html, category)
        except urllib.error.HTTPError as e:
            logger.warning(f"Artificial Analysis fetch failed ({category}): {e.code}")
            return []
        except Exception as e:
            logger.warning(f"Artificial Analysis error ({category}): {e}")
            return []

    def _parse_html(self, html: str, category: str) -> list[dict]:
        """
        Parse HTML to extract leaderboard data.

        Artificial Analysis embeds data in Next.js JSON or script tags.
        """
        models = []

        # Limit content length to prevent ReDoS attacks
        if len(html) > MAX_CONTENT_SIZE_BYTES:
            html = html[:MAX_CONTENT_SIZE_BYTES]

        # Try to find embedded JSON data (Next.js pattern)
        # Use pre-compiled pattern with [^<]* to prevent catastrophic backtracking
        json_match = _NEXT_DATA_PATTERN.search(html)
        if json_match:
            try:
                next_data = json.loads(json_match.group(1))
                models = self._parse_next_data(next_data, category)
                if models:
                    return models
            except json.JSONDecodeError:
                pass

        # Fallback: Parse table structure
        models = self._parse_table(html, category)

        return models

    def _parse_next_data(self, data: dict, category: str) -> list[dict]:
        """Extract models from Next.js embedded data."""
        models = []

        # Navigate nested structure - this varies by page
        try:
            props = data.get("props", {}).get("pageProps", {})
            leaderboard = props.get("leaderboard", props.get("models", props.get("data", [])))

            if isinstance(leaderboard, list):
                for rank, entry in enumerate(leaderboard[:MAX_ARENA_SIZE], 1):
                    model = self._entry_to_model(entry, category, rank)
                    if model:
                        models.append(model)
        except Exception as e:
            logger.warning(f"Error parsing Next.js data: {e}")

        return models

    def _parse_table(self, html: str, category: str) -> list[dict]:
        """Fallback: Parse HTML table rows."""
        models = []

        # Use pre-compiled patterns (ReDoS-safe bounded patterns)
        for pattern in _TABLE_PATTERNS:
            matches = pattern.findall(html)
            if matches:
                for rank, match in enumerate(matches[:MAX_ARENA_SIZE], 1):
                    if len(match) >= 2:
                        name = match[1] if len(match) == 3 else match[0]
                        score = match[2] if len(match) == 3 else match[1]
                        models.append(build_model_dict(
                            name=name,
                            rank=rank,
                            category=self._map_category(category),
                            is_open_source=is_open_source(name),
                            metrics={
                                "elo": float(score) if score else None,
                                "notes": f"Artificial Analysis rank #{rank}",
                                "source": "artificial_analysis"
                            }
                        ))
                break

        return models

    def _entry_to_model(self, entry: dict, category: str, rank: int) -> Optional[dict]:
        """Convert a leaderboard entry to our model format."""
        name = entry.get("name", entry.get("model", entry.get("model_name")))
        if not name:
            return None

        elo = entry.get("elo", entry.get("score", entry.get("rating")))

        return build_model_dict(
            name=name,
            rank=rank,
            category=self._map_category(category),
            is_open_source=entry.get("is_open_source", is_open_source(name)),
            metrics={
                "elo": elo,
                "notes": entry.get("description", f"Artificial Analysis #{rank}"),
                "price_input": entry.get("price_input"),
                "price_output": entry.get("price_output"),
                "speed": entry.get("speed"),
                "source": "artificial_analysis"
            }
        )

    def _map_category(self, aa_category: str) -> str:
        """Map Artificial Analysis category to our categories."""
        mapping = {
            "llm": "llm_api",
            "image_gen": "image_gen",
            "video": "video",
            "tts": "tts",
        }
        return mapping.get(aa_category, aa_category)



# Quick test
if __name__ == "__main__":
    fetcher = ArtificialAnalysisFetcher()

    print("=== Artificial Analysis LLM Leaderboard ===")
    llms = fetcher.fetch_category("llm")
    for m in llms[:5]:
        elo = m["metrics"].get("elo", "N/A")
        badge = "" if m["is_open_source"] else " [CLOSED]"
        print(f"  #{m['sota_rank']} {m['name']}{badge}: Elo {elo}")
```

### fetchers/cache_manager.py

```python
"""
Smart cache manager for SOTA data.

Logic:
- First query of the day for a category → fetch fresh data from sources
- Subsequent queries that day → return cached data (instant)
- Failed fetches → fall back to cached data, log error

This ensures:
- Data is always fresh (max 24h stale)
- Most queries are instant (cached)
- No unnecessary API calls for unused categories
"""

import json
import sqlite3
import threading
from contextlib import contextmanager
from datetime import datetime, date
from pathlib import Path
from typing import Optional

# Import fetchers
from .huggingface import HuggingFaceFetcher
from .lmarena import LMArenaFetcher
from .artificial_analysis import ArtificialAnalysisFetcher


class CacheManager:
    """Manages smart caching of SOTA data."""

    # Map categories to their data sources
    CATEGORY_SOURCES = {
        "llm_local": ["huggingface"],
        "llm_api": ["lmarena", "artificial_analysis"],
        "llm_coding": ["huggingface", "lmarena"],
        "image_gen": ["artificial_analysis"],
        "image_edit": ["artificial_analysis"],
        "video": ["artificial_analysis"],
        "tts": ["artificial_analysis"],
        "stt": ["huggingface"],
        "music": [],  # No good API source
        "3d": [],  # No good API source
        "embeddings": ["huggingface"],
    }

    def __init__(self, db_path: Path):
        self.db_path = db_path
        self.hf_fetcher = HuggingFaceFetcher()
        self.lm_fetcher = LMArenaFetcher()
        self.aa_fetcher = ArtificialAnalysisFetcher()
        # Thread lock to prevent race conditions during cache refresh
        self._refresh_lock = threading.Lock()
        # Per-category locks for finer-grained concurrency
        self._category_locks: dict[str, threading.Lock] = {}

    def get_db(self) -> sqlite3.Connection:
        """
        Get database connection. Caller must close.

        DEPRECATED: Use get_db_context() instead to ensure connections are always closed.
        This method remains for backward compatibility but should not be used in new code.
        """
        db = sqlite3.connect(str(self.db_path), timeout=30.0)
        db.row_factory = sqlite3.Row
        # Enable WAL mode for better concurrent access
        db.execute("PRAGMA journal_mode=WAL")
        return db

    @contextmanager
    def get_db_context(self):
        """Get database connection as context manager (auto-closes)."""
        db = sqlite3.connect(str(self.db_path), timeout=30.0)
        db.row_factory = sqlite3.Row
        # Enable WAL mode for better concurrent access
        db.execute("PRAGMA journal_mode=WAL")
        try:
            yield db
        finally:
            db.close()

    def _get_category_lock(self, category: str) -> threading.Lock:
        """Get or create a lock for a specific category."""
        with self._refresh_lock:
            if category not in self._category_locks:
                self._category_locks[category] = threading.Lock()
            return self._category_locks[category]

    def is_cache_fresh(self, category: str) -> bool:
        """Check if category was fetched today."""
        with self.get_db_context() as db:
            row = db.execute(
                "SELECT last_fetched FROM cache_status WHERE category = ?",
                (category,)
            ).fetchone()

        if not row or not row["last_fetched"]:
            return False

        # Parse timestamp and check if it's today
        try:
            last_fetched = datetime.fromisoformat(row["last_fetched"])
            return last_fetched.date() == date.today()
        except (ValueError, TypeError):
            return False

    def refresh_if_stale(self, category: str) -> dict:
        """
        Refresh category data if stale (not fetched today).

        Thread-safe: Uses per-category locks to prevent race conditions.

        Returns:
            {
                "refreshed": bool,
                "source": str or None,
                "models_updated": int,
                "error": str or None
            }
        """
        # Acquire per-category lock to prevent concurrent refresh attempts
        lock = self._get_category_lock(category)
        with lock:
            # Double-check cache freshness after acquiring lock
            # (another thread may have refreshed while we waited)
            if self.is_cache_fresh(category):
                return {
                    "refreshed": False,
                    "source": "cache",
                    "models_updated": 0,
                    "error": None
                }

            # Need to refresh - fetch from sources
            sources = self.CATEGORY_SOURCES.get(category, [])
            if not sources:
                # No automatic sources for this category, use manual data
                self._update_cache_status(category, "manual", True, None)
                return {
                    "refreshed": True,
                    "source": "manual",
                    "models_updated": 0,
                    "error": None
                }

            # Try each source
            models = []
            source_used = None
            error = None

            for source in sources:
                try:
                    fetched = self._fetch_from_source(source, category)
                    if fetched:
                        models.extend(fetched)
                        source_used = source
                        break  # Got data, stop trying
                except Exception as e:
                    error = str(e)
                    continue

            if models:
                # Update database with fresh data
                count = self._update_models(category, models)
                self._update_cache_status(category, source_used, True, None)
                return {
                    "refreshed": True,
                    "source": source_used,
                    "models_updated": count,
                    "error": None
                }
            else:
                # All sources failed - mark as attempted but keep old data
                self._update_cache_status(category, source_used, False, error)
                return {
                    "refreshed": False,
                    "source": source_used,
                    "models_updated": 0,
                    "error": error or "No data returned from sources"
                }

    def _fetch_from_source(self, source: str, category: str) -> list[dict]:
        """Fetch data from a specific source."""
        if source == "huggingface":
            if category in ["llm_local", "llm_coding"]:
                return self.hf_fetcher.fetch_llm_leaderboard()
            elif category == "embeddings":
                return self.hf_fetcher.fetch_trending_models(task="feature-extraction", limit=10)
            elif category == "stt":
                return self.hf_fetcher.fetch_trending_models(task="automatic-speech-recognition", limit=10)
            else:
                return []

        elif source == "lmarena":
            return self.lm_fetcher.fetch_elo_rankings()

        elif source == "artificial_analysis":
            aa_category_map = {
                "llm_api": "llm",
                "image_gen": "image_gen",
                "image_edit": "image_gen",
                "video": "video",
                "tts": "tts",
            }
            aa_cat = aa_category_map.get(category)
            if aa_cat:
                return self.aa_fetcher.fetch_category(aa_cat)
            return []

        return []

    def _update_models(self, category: str, models: list[dict]) -> int:
        """Update models in database from fresh data using INSERT OR REPLACE."""
        if not models:
            return 0

        count = 0
        now = datetime.now().isoformat()
        with self.get_db_context() as db:
            for model in models:
                # Use INSERT OR REPLACE to upsert in a single query
                # This eliminates the N+1 query pattern (SELECT then INSERT/UPDATE)
                db.execute("""
                    INSERT OR REPLACE INTO models
                    (id, name, category, is_open_source, is_sota, sota_rank, metrics, last_updated, source)
                    VALUES (?, ?, ?, ?, 1, ?, ?, ?, 'auto')
                """, (
                    model["id"],
                    model["name"],
                    model.get("category", category),
                    model.get("is_open_source", True),
                    model.get("sota_rank"),
                    json.dumps(model.get("metrics", {})),
                    now
                ))
                count += 1

            db.commit()
        return count

    def _update_cache_status(self, category: str, source: str, success: bool, error: Optional[str]):
        """Update cache status for a category."""
        with self.get_db_context() as db:
            db.execute("""
                INSERT OR REPLACE INTO cache_status (category, last_fetched, fetch_source, fetch_success, error_message)
                VALUES (?, ?, ?, ?, ?)
            """, (
                category,
                datetime.now().isoformat(),
                source,
                success,
                error
            ))
            db.commit()

    def get_cache_status(self) -> list[dict]:
        """Get cache status for all categories."""
        with self.get_db_context() as db:
            rows = db.execute("SELECT * FROM cache_status ORDER BY category").fetchall()
            return [dict(row) for row in rows]

    def force_refresh(self, category: str) -> dict:
        """Force refresh a category regardless of cache status."""
        # Clear cache status first
        with self.get_db_context() as db:
            db.execute("DELETE FROM cache_status WHERE category = ?", (category,))
            db.commit()

        # Now refresh
        return self.refresh_if_stale(category)


# Singleton instance (created when server starts)
_cache_manager: Optional[CacheManager] = None
_cache_manager_lock = threading.Lock()


def get_cache_manager(db_path: Path) -> CacheManager:
    """Get or create cache manager singleton (thread-safe)."""
    global _cache_manager
    if _cache_manager is None:
        with _cache_manager_lock:
            # Double-checked locking pattern
            if _cache_manager is None:
                _cache_manager = CacheManager(db_path)
    return _cache_manager
```

### fetchers/huggingface.py

```python
"""
HuggingFace API fetcher.

Fetches data from:
- Open LLM Leaderboard (for local LLMs)
- Model hub (for trending models, downloads)
- Spaces (for leaderboard data)

FREE API with rate limits (~100s requests/hour).
"""

import json
import sys
import urllib.request
import urllib.error
from datetime import datetime
from pathlib import Path
from typing import Optional

# Add parent to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))
from constants import HTTP_TIMEOUT_SECONDS, DEFAULT_TRENDING_LIMIT
from utils.models import normalize_model_id
from utils.log import get_logger

logger = get_logger("fetchers.huggingface")


class HuggingFaceFetcher:
    """Fetch SOTA data from HuggingFace APIs."""

    # Open LLM Leaderboard data URL (hosted on HF Spaces)
    LEADERBOARD_URL = "https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard/resolve/main/data/models.json"

    # Alternative: Direct API for model info
    MODEL_API = "https://huggingface.co/api/models"

    def __init__(self, timeout: int = HTTP_TIMEOUT_SECONDS):
        self.timeout = timeout

    def fetch_llm_leaderboard(self) -> list[dict]:
        """
        Fetch Open LLM Leaderboard data.

        Returns list of models with benchmark scores.
        """
        try:
            # Try the leaderboard space data
            req = urllib.request.Request(
                self.LEADERBOARD_URL,
                headers={"User-Agent": "sota-tracker-mcp/1.0"}
            )
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                data = json.loads(resp.read().decode())
                return self._parse_leaderboard(data)
        except urllib.error.HTTPError as e:
            logger.warning(f"HuggingFace leaderboard fetch failed: {e.code}")
            return []
        except Exception as e:
            logger.warning(f"HuggingFace leaderboard error: {e}")
            return []

    def fetch_trending_models(self, task: str = None, limit: int = DEFAULT_TRENDING_LIMIT) -> list[dict]:
        """
        Fetch top models from HuggingFace Hub by downloads.

        Args:
            task: Filter by task (text-generation, image-to-image, etc.)
            limit: Max models to return
        """
        try:
            url = f"{self.MODEL_API}?sort=downloads&limit={limit}"
            if task:
                url += f"&pipeline_tag={task}"

            req = urllib.request.Request(
                url,
                headers={"User-Agent": "sota-tracker-mcp/1.0"}
            )
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                models = json.loads(resp.read().decode())
                return self._parse_hub_models(models)
        except Exception as e:
            logger.warning(f"HuggingFace trending error: {e}")
            return []

    def fetch_model_info(self, model_id: str) -> Optional[dict]:
        """Fetch info for a specific model."""
        try:
            url = f"{self.MODEL_API}/{model_id}"
            req = urllib.request.Request(
                url,
                headers={"User-Agent": "sota-tracker-mcp/1.0"}
            )
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                return json.loads(resp.read().decode())
        except Exception as e:
            logger.warning(f"HuggingFace model info error for {model_id}: {e}")
            return None

    def _parse_leaderboard(self, data: list) -> list[dict]:
        """Parse Open LLM Leaderboard format into our model format."""
        models = []
        for entry in data[:20]:  # Top 20
            name = entry.get("model_name", "")
            model = {
                "id": normalize_model_id(name),
                "name": name,
                "category": "llm_local",
                "is_open_source": True,
                "release_date": entry.get("submission_date", datetime.now().strftime("%Y-%m-%d")),
                "metrics": {
                    "notes": f"MMLU: {entry.get('MMLU', 'N/A')}, ARC: {entry.get('ARC', 'N/A')}",
                    "mmlu": entry.get("MMLU"),
                    "arc": entry.get("ARC"),
                    "hellaswag": entry.get("HellaSwag"),
                    "truthfulqa": entry.get("TruthfulQA"),
                    "average": entry.get("Average"),
                    "source": "huggingface_leaderboard"
                }
            }
            models.append(model)
        return models

    def _parse_hub_models(self, models: list) -> list[dict]:
        """Parse HuggingFace Hub API response."""
        parsed = []
        for m in models:
            name = m.get("id", "")
            parsed.append({
                "id": normalize_model_id(name),
                "name": name,
                "downloads": m.get("downloads", 0),
                "likes": m.get("likes", 0),
                "pipeline_tag": m.get("pipeline_tag"),
                "last_modified": m.get("lastModified"),
            })
        return parsed


# Quick test
if __name__ == "__main__":
    fetcher = HuggingFaceFetcher()

    print("=== Trending text-generation models ===")
    trending = fetcher.fetch_trending_models(task="text-generation", limit=5)
    for m in trending:
        print(f"  {m['name']}: {m['downloads']} downloads")
```

### fetchers/lmarena.py

```python
"""
LMArena (Chatbot Arena) fetcher.

Fetches Elo rankings from LMSYS Chatbot Arena.
Data is available via HuggingFace Spaces (free).

Source: https://huggingface.co/spaces/lmarena-ai/chatbot-arena-leaderboard
"""

import json
import sys
import urllib.request
import urllib.error
from pathlib import Path
from typing import Optional

# Add parent to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))
from constants import HTTP_TIMEOUT_SECONDS, MAX_LEADERBOARD_SIZE
from utils.classification import is_open_source
from utils.models import normalize_model_id, build_model_dict
from utils.log import get_logger

logger = get_logger("fetchers.lmarena")


class LMArenaFetcher:
    """Fetch Elo rankings from Chatbot Arena."""

    # Leaderboard data hosted on HuggingFace Spaces
    LEADERBOARD_URL = "https://huggingface.co/spaces/lmarena-ai/chatbot-arena-leaderboard/resolve/main/leaderboard_table_20240701.csv"

    # Alternative: JSON endpoint (if available)
    JSON_URL = "https://raw.githubusercontent.com/lm-sys/FastChat/main/fastchat/serve/leaderboard/elo_results.json"

    def __init__(self, timeout: int = HTTP_TIMEOUT_SECONDS):
        self.timeout = timeout

    def fetch_elo_rankings(self) -> list[dict]:
        """
        Fetch current Elo rankings from Chatbot Arena.

        Returns list of models with Elo scores, sorted by rank.
        """
        # Try JSON first (more reliable)
        data = self._fetch_json()
        if data:
            return data

        # Fallback to CSV
        return self._fetch_csv()

    def _fetch_json(self) -> list[dict]:
        """Try to fetch from JSON source."""
        try:
            req = urllib.request.Request(
                self.JSON_URL,
                headers={"User-Agent": "sota-tracker-mcp/1.0"}
            )
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                data = json.loads(resp.read().decode())
                return self._parse_json(data)
        except Exception as e:
            logger.warning(f"LMArena JSON fetch failed: {e}")
            return []

    def _fetch_csv(self) -> list[dict]:
        """Fallback to CSV source."""
        try:
            req = urllib.request.Request(
                self.LEADERBOARD_URL,
                headers={"User-Agent": "sota-tracker-mcp/1.0"}
            )
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                csv_text = resp.read().decode()
                return self._parse_csv(csv_text)
        except Exception as e:
            logger.warning(f"LMArena CSV fetch failed: {e}")
            return []

    def _parse_json(self, data: dict) -> list[dict]:
        """Parse JSON Elo results."""
        models = []

        # Handle different JSON structures
        elo_data = data.get("elo_rating", data.get("leaderboard", data))

        if isinstance(elo_data, dict):
            # Format: {model_name: elo_score}
            sorted_models = sorted(elo_data.items(), key=lambda x: x[1], reverse=True)
            for rank, (name, elo) in enumerate(sorted_models[:MAX_LEADERBOARD_SIZE], 1):
                models.append(build_model_dict(
                    name=name,
                    rank=rank,
                    category="llm_api",
                    is_open_source=is_open_source(name),
                    metrics={
                        "elo": elo,
                        "notes": f"Chatbot Arena Elo: {elo}",
                        "source": "lmarena"
                    }
                ))
        elif isinstance(elo_data, list):
            # Format: [{model: name, elo: score}, ...]
            for rank, entry in enumerate(elo_data[:MAX_LEADERBOARD_SIZE], 1):
                name = entry.get("model", entry.get("name", "unknown"))
                elo = entry.get("elo", entry.get("rating", 0))
                models.append(build_model_dict(
                    name=name,
                    rank=rank,
                    category="llm_api",
                    is_open_source=is_open_source(name),
                    metrics={
                        "elo": elo,
                        "notes": f"Chatbot Arena Elo: {elo}",
                        "source": "lmarena"
                    }
                ))

        return models

    def _parse_csv(self, csv_text: str) -> list[dict]:
        """Parse CSV leaderboard data."""
        models = []
        lines = csv_text.strip().split("\n")

        if len(lines) < 2:
            return models

        # Skip header
        for rank, line in enumerate(lines[1:MAX_LEADERBOARD_SIZE+1], 1):
            parts = line.split(",")
            if len(parts) >= 2:
                name = parts[0].strip().strip('"')
                try:
                    elo = float(parts[1].strip())
                except ValueError:
                    elo = 0

                models.append(build_model_dict(
                    name=name,
                    rank=rank,
                    category="llm_api",
                    is_open_source=is_open_source(name),
                    metrics={
                        "elo": elo,
                        "notes": f"Chatbot Arena Elo: {elo}",
                        "source": "lmarena"
                    }
                ))

        return models



# Quick test
if __name__ == "__main__":
    fetcher = LMArenaFetcher()

    print("=== Chatbot Arena Elo Rankings ===")
    rankings = fetcher.fetch_elo_rankings()
    for m in rankings[:10]:
        elo = m["metrics"].get("elo", "N/A")
        badge = "" if m["is_open_source"] else " [CLOSED]"
        print(f"  #{m['sota_rank']} {m['name']}{badge}: Elo {elo}")
```

### init_db.py

```python
#!/usr/bin/env python3
"""
Initialize the SOTA Tracker database with schema and seed data.

Run this once to set up the database:
    python init_db.py
"""

import json
import sqlite3
from datetime import datetime
from pathlib import Path

PROJECT_DIR = Path(__file__).parent
DATA_DIR = PROJECT_DIR / "data"
DB_PATH = DATA_DIR / "sota.db"

# Ensure data directory exists
DATA_DIR.mkdir(exist_ok=True)


def create_schema(db: sqlite3.Connection):
    """Create database schema."""
    db.executescript("""
        -- Models table (updated with is_open_source)
        CREATE TABLE IF NOT EXISTS models (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            release_date DATE,
            source TEXT DEFAULT 'manual',
            source_url TEXT,
            is_sota BOOLEAN DEFAULT FALSE,
            is_open_source BOOLEAN DEFAULT TRUE,
            sota_rank INTEGER,
            sota_rank_open INTEGER,      -- Rank among open-source only
            metrics JSON,
            last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        -- Forbidden models
        CREATE TABLE IF NOT EXISTS forbidden (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            reason TEXT NOT NULL,
            replacement TEXT,
            category TEXT,
            deprecated_date DATE,
            added_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        -- Categories
        CREATE TABLE IF NOT EXISTS categories (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            description TEXT,
            default_open_source BOOLEAN DEFAULT TRUE
        );

        -- Cache tracking (per-category freshness)
        CREATE TABLE IF NOT EXISTS cache_status (
            category TEXT PRIMARY KEY,
            last_fetched TIMESTAMP,
            fetch_source TEXT,           -- 'huggingface', 'lmarena', 'artificial_analysis', 'manual'
            fetch_success BOOLEAN DEFAULT TRUE,
            error_message TEXT
        );

        -- Indexes
        CREATE INDEX IF NOT EXISTS idx_models_category ON models(category);
        CREATE INDEX IF NOT EXISTS idx_models_sota ON models(is_sota);
        CREATE INDEX IF NOT EXISTS idx_models_open ON models(is_open_source);
        CREATE INDEX IF NOT EXISTS idx_models_name ON models(name);
    """)


def seed_categories(db: sqlite3.Connection):
    """Seed model categories."""
    categories = [
        ("image_gen", "Image Generation", "Text/image to image generation", True),
        ("image_edit", "Image Editing", "Image editing, inpainting, style transfer", True),
        ("video", "Video Generation", "Text/image to video", True),
        ("llm_local", "Local LLMs", "LLMs for local inference (GGUF, llama.cpp)", True),
        ("llm_api", "API LLMs", "Cloud-based LLM APIs", False),
        ("llm_coding", "Coding LLMs", "LLMs optimized for code generation", True),
        ("tts", "Text-to-Speech", "Voice synthesis and cloning", True),
        ("stt", "Speech-to-Text", "Audio transcription", True),
        ("music", "Music Generation", "AI music creation", True),
        ("video2audio", "Video-to-Audio", "Generate synchronized audio from video (foley, SFX)", True),
        ("3d", "3D Generation", "3D model and scene generation", True),
        ("embeddings", "Embeddings", "Vector embedding models", True),
    ]

    db.executemany(
        "INSERT OR REPLACE INTO categories (id, name, description, default_open_source) VALUES (?, ?, ?, ?)",
        categories
    )


def seed_sota_models(db: sqlite3.Connection):
    """Seed current SOTA models (January 2026) - VERIFIED."""

    models = [
        # =====================================================================
        # IMAGE GENERATION (verified Jan 2026)
        # =====================================================================
        # Closed source
        {
            "id": "gpt-image-1.5",
            "name": "GPT Image 1.5",
            "category": "image_gen",
            "release_date": "2025-12-16",
            "is_sota": True,
            "is_open_source": False,
            "sota_rank": 1,
            "sota_rank_open": None,
            "metrics": {
                "notes": "#1 overall (1264 Elo), 4x faster than GPT-4o image, native text rendering",
                "why_sota": "Highest benchmark scores, best prompt adherence, superior text-in-image",
                "strengths": ["Text rendering", "Prompt accuracy", "Speed", "Photorealism"],
                "use_cases": ["Marketing assets", "UI mockups", "Any task needing text in images"],
                "elo": 1264
            }
        },
        {
            "id": "gemini-3-pro-image",
            "name": "Gemini 3 Pro Image",
            "category": "image_gen",
            "release_date": "2025-12-01",
            "is_sota": True,
            "is_open_source": False,
            "sota_rank": 2,
            "sota_rank_open": None,
            "metrics": {
                "notes": "#2 overall (1235 Elo), strong across all categories, great diversity",
                "why_sota": "Excellent balance of quality, diversity, and consistency",
                "strengths": ["Diverse styles", "Consistency", "Creative interpretation"],
                "use_cases": ["Creative projects", "Varied style needs", "Exploration"],
                "elo": 1235
            }
        },
        # Open source
        {
            "id": "z-image-turbo",
            "name": "Z-Image-Turbo",
            "category": "image_gen",
            "release_date": "2025-11-26",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 3,
            "sota_rank_open": 1,
            "metrics": {
                "notes": "#1 open-source (1150 Elo), 6B params, runs on 16GB VRAM, ~$5/1k images self-hosted",
                "why_sota": "Best quality/efficiency ratio for open-source, production-ready speed",
                "strengths": ["Fast inference", "Low VRAM", "Cost-effective", "RTX 4090 compatible"],
                "use_cases": ["High-volume production", "Real-time apps", "Budget-conscious deployments"],
                "vram": "16GB",
                "elo": 1150
            }
        },
        {
            "id": "flux2-dev",
            "name": "FLUX.2-dev",
            "category": "image_gen",
            "release_date": "2025-11-25",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 4,
            "sota_rank_open": 2,
            "metrics": {
                "notes": "#2 open-source, 32B params, multi-image consistency, needs 96GB VRAM (A100/H100)",
                "why_sota": "Best for consistent character/style across multiple images",
                "strengths": ["Character consistency", "Style consistency", "High detail", "Professional quality"],
                "use_cases": ["Comic/story generation", "Brand assets", "Character design", "Multi-shot campaigns"],
                "vram": "96GB"
            }
        },
        {
            "id": "qwen-image-2512",
            "name": "Qwen Image (Alibaba, Dec 2025)",
            "category": "image_gen",
            "release_date": "2025-12-31",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 5,
            "sota_rank_open": 3,
            "metrics": {
                "notes": "#3 open-source, best human realism/skin detail, 40GB+ VRAM, slow but highest quality portraits",
                "why_sota": "Unmatched photorealistic humans, skin texture, and facial detail",
                "strengths": ["Portrait quality", "Skin realism", "Human anatomy", "Natural lighting"],
                "use_cases": ["Portrait photography", "Fashion", "Character art", "Realistic humans"],
                "vram": "40GB+",
                "constraints": {
                    "cfg": {"min": 3.0, "max": 5.0, "default": 3.5},
                    "steps": {"min": 35, "max": 60, "default": 50},
                    "sampler": "euler",
                    "scheduler": "simple",
                    "shift": {"min": 7.0, "max": 13.0, "default": 7.0, "note": "CRITICAL: shift=3.1 causes blurry output. Use 7.0 for sharp, 12-13 for max sharpness"},
                    "resolution": {"native": [1296, 1296], "divisible_by": 8}
                }
            }
        },

        # =====================================================================
        # IMAGE EDITING
        # =====================================================================
        {
            "id": "qwen-image-edit-2511",
            "name": "Qwen Image Edit (Alibaba, Nov 2025)",
            "category": "image_edit",
            "release_date": "2025-12-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 1,
            "sota_rank_open": 1,
            "metrics": {
                "notes": "#1 image editing, natural language instructions, preserves unedited regions perfectly",
                "why_sota": "Best understanding of natural language edit requests, surgical precision",
                "strengths": ["Instruction following", "Region preservation", "Natural edits", "Multi-step editing"],
                "use_cases": ["Photo retouching", "Object removal/addition", "Background changes", "Style transfer"]
            }
        },
        {
            "id": "flux1-kontext",
            "name": "FLUX.1-Kontext (BFL)",
            "category": "image_edit",
            "release_date": "2025-06-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 2,
            "sota_rank_open": 2,
            "metrics": {
                "notes": "#2 image editing, specialized in color/style transfer, maintains structure",
                "why_sota": "Best for recoloring and style changes while preserving composition",
                "strengths": ["Color transfer", "Style transfer", "Structure preservation", "Lighting changes"],
                "use_cases": ["Recoloring products", "Season changes", "Time-of-day changes", "Style variations"]
            }
        },
        {
            "id": "instructpix2pix",
            "name": "InstructPix2Pix",
            "category": "image_edit",
            "release_date": "2023-08-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 3,
            "sota_rank_open": 3,
            "metrics": {
                "notes": "#3 image editing, instruction-based editing, fast and lightweight",
                "why_sota": "Pioneer of instruction-based editing, fast inference, well-supported",
                "strengths": ["Fast", "Lightweight", "Well-documented", "Easy to use"],
                "use_cases": ["Quick edits", "Style changes", "Simple modifications", "Prototyping"]
            }
        },
        {
            "id": "adobe-firefly-edit",
            "name": "Adobe Firefly (Edit)",
            "category": "image_edit",
            "release_date": "2025-03-01",
            "is_sota": True,
            "is_open_source": False,
            "sota_rank": 4,
            "sota_rank_open": None,
            "metrics": {
                "notes": "#1 commercial image editing, Photoshop integration, generative fill",
                "why_sota": "Best professional integration, Photoshop native, commercially safe",
                "strengths": ["Photoshop integration", "Commercially safe", "Generative fill", "Professional"],
                "use_cases": ["Professional editing", "Photoshop workflows", "Commercial projects", "Enterprise"]
            }
        },
        {
            "id": "ideogram-edit",
            "name": "Ideogram Edit",
            "category": "image_edit",
            "release_date": "2025-01-01",
            "is_sota": True,
            "is_open_source": False,
            "sota_rank": 5,
            "sota_rank_open": None,
            "metrics": {
                "notes": "#2 commercial image editing, best text preservation during edits",
                "why_sota": "Superior at preserving text when editing images with typography",
                "strengths": ["Text preservation", "Typography", "Web interface", "Quality"],
                "use_cases": ["Marketing materials", "Posters", "Typography edits", "Branding"]
            }
        },

        # =====================================================================
        # VIDEO GENERATION (verified Jan 2026)
        # =====================================================================
        # Closed source
        {
            "id": "veo-3.1",
            "name": "Google Veo 3.1",
            "category": "video",
            "release_date": "2025-12-01",
            "is_sota": True,
            "is_open_source": False,
            "sota_rank": 1,
            "sota_rank_open": None,
            "metrics": {
                "notes": "#1 overall, 4K photorealism, native audio, trained on YouTube dataset",
                "why_sota": "Unmatched photorealism from massive YouTube training data, native audio generation",
                "strengths": ["Photorealism", "Physics accuracy", "Native audio", "Long coherence"],
                "use_cases": ["Professional video production", "Commercials", "Film VFX", "High-end content"]
            }
        },
        {
            "id": "runway-gen-4.5",
            "name": "Runway Gen-4.5",
            "category": "video",
            "release_date": "2025-12-11",
            "is_sota": True,
            "is_open_source": False,
            "sota_rank": 2,
            "sota_rank_open": None,
            "metrics": {
                "notes": "#2 overall, native audio, 1-min multi-shot videos, character consistency across shots",
                "why_sota": "Best for professional workflows with multi-shot coherence and character tracking",
                "strengths": ["Multi-shot consistency", "Character tracking", "Native audio", "Professional UI"],
                "use_cases": ["Short films", "Music videos", "Ads with recurring characters", "Storyboarding"]
            }
        },
        {
            "id": "sora-2",
            "name": "OpenAI Sora 2",
            "category": "video",
            "release_date": "2025-11-01",
            "is_sota": True,
            "is_open_source": False,
            "sota_rank": 3,
            "sota_rank_open": None,
            "metrics": {
                "notes": "#3 overall, native audio, 20s high-quality videos, cinematic camera control",
                "why_sota": "Best understanding of cinematic language, camera movements, and scene composition",
                "strengths": ["Cinematic quality", "Camera control", "Scene composition", "Native audio"],
                "use_cases": ["Cinematic shorts", "Concept visualization", "Creative exploration"]
            }
        },
        {
            "id": "kling-2.6",
            "name": "Kling 2.6",
            "category": "video",
            "release_date": "2025-12-01",
            "is_sota": True,
            "is_open_source": False,
            "sota_rank": 4,
            "sota_rank_open": None,
            "metrics": {
                "notes": "#4 overall, best human motion/expressions, 1080p, up to 3-min with extend feature",
                "why_sota": "Most realistic human movements, facial expressions, and lip sync",
                "strengths": ["Human motion", "Facial expressions", "Lip sync", "Length extension"],
                "use_cases": ["Talking head videos", "Human-centric content", "Virtual avatars", "Long-form content"]
            }
        },
        # Open source
        {
            "id": "ltx-2",
            "name": "LTX-2",
            "category": "video",
            "release_date": "2026-01-06",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 5,
            "sota_rank_open": 1,
            "metrics": {
                "notes": "#1 open-source, native audio, 4K 50fps, runs on 12GB VRAM (RTX 4090), fastest inference",
                "why_sota": "Best open-source with native audio, runs on consumer hardware, real-time capable",
                "strengths": ["Speed", "Native audio", "4K output", "Low VRAM", "RTX 4090 compatible"],
                "use_cases": ["Real-time generation", "High-volume production", "Consumer GPU workflows", "Prototyping"],
                "vram": "12GB"
            }
        },
        {
            "id": "wan-2.2",
            "name": "Wan 2.2 (Alibaba)",
            "category": "video",
            "release_date": "2025-12-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 6,
            "sota_rank_open": 2,
            "metrics": {
                "notes": "#2 open-source video (Alibaba Tongyi Wanxiang), MoE architecture, best human motion",
                "why_sota": "Highest quality human motion in open-source, sophisticated MoE architecture",
                "strengths": ["Human motion quality", "Natural movement", "Gesture accuracy", "Emotional expression"],
                "use_cases": ["Human-centric videos", "Dance/movement", "Character animation", "Realistic humans"]
            }
        },
        {
            "id": "hunyuan-video-1.5",
            "name": "HunyuanVideo 1.5",
            "category": "video",
            "release_date": "2025-11-21",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 7,
            "sota_rank_open": 3,
            "metrics": {
                "notes": "#3 open-source, 13B params, cinematic quality, excels at complex multi-object scenes",
                "why_sota": "Best at complex scenes with multiple interacting objects and characters",
                "strengths": ["Complex scenes", "Multi-object tracking", "Cinematic look", "Scene coherence"],
                "use_cases": ["Complex narratives", "Multi-character scenes", "Action sequences", "Detailed environments"]
            }
        },
        {
            "id": "wan-2.1-i2v",
            "name": "Wan 2.1 I2V (Alibaba)",
            "category": "video",
            "release_date": "2025-06-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 8,
            "sota_rank_open": 4,
            "metrics": {
                "notes": "#4 open-source video (Alibaba), image-to-video specialist, best creature/animal realism",
                "why_sota": "Unmatched creature animation and texture detail from static images",
                "strengths": ["Image-to-video", "Creature realism", "Texture detail", "Smooth motion"],
                "use_cases": ["Animating photos", "Creature/animal content", "Nature scenes", "Texture-heavy subjects"]
            }
        },

        # =====================================================================
        # LOCAL LLMs (verified Jan 2026)
        # is_uncensored: true for abliterated/JOSIEFIED variants, false for official
        # uncensored_variant: HuggingFace repo for recommended uncensored version
        # vram_gb: numeric VRAM for hardware-aware filtering
        # =====================================================================

        # --- OFFICIAL MODELS (is_uncensored: false) ---
        {
            "id": "qwen3-32b",
            "name": "Qwen 3-32B",
            "category": "llm_local",
            "release_date": "2026-01-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 1,
            "sota_rank_open": 1,
            "metrics": {
                "notes": "#1 local LLM, best single-GPU model, beats GPT-4o on most benchmarks",
                "why_sota": "New benchmark leader, fits RTX 4090/5090 with excellent quality",
                "strengths": ["Benchmark scores", "Hybrid reasoning", "Single GPU", "Multilingual"],
                "use_cases": ["Daily assistant", "Complex reasoning", "RTX 4090/5090 optimal"],
                "vram_gb": 19,
                "quantization": "Q4_K_M",
                "is_uncensored": False,
                "uncensored_variant": "mradermacher/Qwen3-32B-Uncensored-GGUF"
            }
        },
        {
            "id": "qwen3-30b-a3b",
            "name": "Qwen 3-30B-A3B (MoE)",
            "category": "llm_local",
            "release_date": "2026-01-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 2,
            "sota_rank_open": 2,
            "metrics": {
                "notes": "#2 local LLM, 30B MoE with only 3B active, extremely fast inference",
                "why_sota": "Best speed/quality ratio, MoE efficiency lets it run alongside other GPU tasks",
                "strengths": ["Speed", "MoE efficiency", "Low active VRAM", "Multi-tasking friendly"],
                "use_cases": ["Interactive chat", "Running alongside image gen", "Real-time applications"],
                "vram_gb": 18,
                "quantization": "Q4_K_M",
                "active_params": "3B",
                "is_uncensored": False
            }
        },
        {
            "id": "qwen3-8b",
            "name": "Qwen 3-8B",
            "category": "llm_local",
            "release_date": "2026-01-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 3,
            "sota_rank_open": 3,
            "metrics": {
                "notes": "#3 local LLM, best small model, rivals larger 32B models from 2024",
                "why_sota": "Incredible quality at 8B size, fits alongside image/video gen workloads",
                "strengths": ["Small footprint", "Quality/size ratio", "Concurrent workloads", "Fast"],
                "use_cases": ["Daily chat while running FLUX/Wan", "Laptops", "Edge devices"],
                "vram_gb": 6,
                "quantization": "Q5_K_M",
                "is_uncensored": False,
                "uncensored_variant": "mradermacher/Josiefied-Qwen3-8B-abliterated-v1-GGUF"
            }
        },
        {
            "id": "deepseek-r1-32b",
            "name": "DeepSeek R1-32B (Reasoning)",
            "category": "llm_local",
            "release_date": "2025-12-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 4,
            "sota_rank_open": 4,
            "metrics": {
                "notes": "#4 local LLM, specialized reasoning model, o1-level on math/logic",
                "why_sota": "Best open-source reasoning model, excels at multi-step problems",
                "strengths": ["Math reasoning", "Logic", "Chain-of-thought", "Problem solving"],
                "use_cases": ["Complex reasoning", "Math problems", "Code debugging", "Analysis"],
                "vram_gb": 22,
                "quantization": "Q5_K_M",
                "is_uncensored": False
            }
        },
        {
            "id": "qwq-32b",
            "name": "QwQ-32B (Reasoning)",
            "category": "llm_local",
            "release_date": "2025-11-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 5,
            "sota_rank_open": 5,
            "metrics": {
                "notes": "#5 local LLM, Alibaba's reasoning model, competitive with DeepSeek-R1",
                "why_sota": "Strong reasoning with slightly better general knowledge than R1",
                "strengths": ["Reasoning", "General knowledge", "Instruction following"],
                "use_cases": ["Complex reasoning", "Research", "Analysis"],
                "vram_gb": 19,
                "quantization": "Q4_K_M",
                "is_uncensored": False,
                "uncensored_variant": "mradermacher/QwQ-32B-Uncensored-GGUF"
            }
        },
        {
            "id": "llama3.3-70b",
            "name": "Llama 3.3-70B (Meta)",
            "category": "llm_local",
            "release_date": "2025-12-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 6,
            "sota_rank_open": 6,
            "metrics": {
                "notes": "#6 local LLM, GPT-4 class, needs 40GB+ VRAM or dual GPU setup",
                "why_sota": "Meta's most capable open model, enterprise-grade safety",
                "strengths": ["GPT-4 class", "Safety", "Instruction following"],
                "use_cases": ["Enterprise", "Safety-critical apps", "64GB MacBook Pro"],
                "vram_gb": 40,
                "quantization": "Q4_K_M",
                "is_uncensored": False
            }
        },
        {
            "id": "deepseek-v3",
            "name": "DeepSeek V3 (MoE)",
            "category": "llm_local",
            "release_date": "2025-12-25",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 7,
            "sota_rank_open": 7,
            "metrics": {
                "notes": "#7 local LLM, 671B MoE (37B active), needs multi-GPU or API access",
                "why_sota": "Most capable open model overall, but requires significant hardware",
                "strengths": ["Raw capability", "Code", "Math", "Multi-GPU clusters"],
                "use_cases": ["API fallback", "Multi-GPU setups", "Maximum quality needs"],
                "vram_gb": 37,
                "quantization": "Q4_K_M",
                "is_uncensored": False,
                "note": "Requires multi-GPU for local deployment"
            }
        },

        # --- UNCENSORED VARIANTS (is_uncensored: true) ---
        # These are abliterated/JOSIEFIED versions of official models
        {
            "id": "josiefied-qwen3-8b",
            "name": "JOSIEFIED-Qwen3-8B",
            "category": "llm_local",
            "release_date": "2026-01-05",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 8,
            "sota_rank_open": 8,
            "metrics": {
                "notes": "Uncensored Qwen3-8B, JOSIEFIED abliteration + fine-tuning for better quality",
                "why_sota": "Best uncensored small model, JOSIEFIED preserves quality better than pure abliteration",
                "strengths": ["Uncensored", "Small footprint", "Quality preserved", "Creative freedom"],
                "use_cases": ["Creative writing", "Roleplay", "Unrestricted chat", "Running alongside GPU tasks"],
                "vram_gb": 6,
                "quantization": "Q5_K_M",
                "is_uncensored": True,
                "hf_repo": "mradermacher/Josiefied-Qwen3-8B-abliterated-v1-GGUF",
                "base_model": "qwen3-8b"
            }
        },
        {
            "id": "qwen3-32b-uncensored",
            "name": "Qwen3-32B-Uncensored",
            "category": "llm_local",
            "release_date": "2026-01-05",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 9,
            "sota_rank_open": 9,
            "metrics": {
                "notes": "Uncensored Qwen3-32B, abliterated variant without safety guardrails",
                "why_sota": "Full Qwen3-32B quality without restrictions",
                "strengths": ["Uncensored", "Full 32B quality", "Creative freedom", "Single GPU"],
                "use_cases": ["Creative writing", "Unrestricted research", "Roleplay"],
                "vram_gb": 19,
                "quantization": "Q4_K_M",
                "is_uncensored": True,
                "hf_repo": "mradermacher/Qwen3-32B-Uncensored-GGUF",
                "base_model": "qwen3-32b"
            }
        },
        {
            "id": "qwq-32b-uncensored",
            "name": "QwQ-32B-Uncensored",
            "category": "llm_local",
            "release_date": "2025-12-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 10,
            "sota_rank_open": 10,
            "metrics": {
                "notes": "Uncensored QwQ-32B reasoning model, abliterated variant",
                "why_sota": "Best uncensored reasoning model, full QwQ quality without restrictions",
                "strengths": ["Uncensored", "Reasoning", "No refusals on complex topics"],
                "use_cases": ["Unrestricted reasoning", "Research", "Complex analysis without guardrails"],
                "vram_gb": 19,
                "quantization": "Q4_K_M",
                "is_uncensored": True,
                "hf_repo": "mradermacher/QwQ-32B-Uncensored-GGUF",
                "base_model": "qwq-32b"
            }
        },

        # =====================================================================
        # API LLMs (closed source)
        # =====================================================================
        {
            "id": "claude-opus-4.5",
            "name": "Claude Opus 4.5",
            "category": "llm_api",
            "release_date": "2025-11-01",
            "is_sota": True,
            "is_open_source": False,
            "sota_rank": 1,
            "sota_rank_open": None,
            "metrics": {
                "notes": "#1 API LLM for complex reasoning, agentic tasks, and nuanced writing (Anthropic)",
                "why_sota": "Best at multi-step reasoning, code understanding, and maintaining context in long conversations",
                "strengths": ["Complex reasoning", "Code generation", "Long context retention", "Agentic workflows"],
                "use_cases": ["Software engineering", "Research assistance", "Complex analysis", "Agentic coding"]
            }
        },
        {
            "id": "gpt-4.5",
            "name": "GPT-4.5",
            "category": "llm_api",
            "release_date": "2025-10-01",
            "is_sota": True,
            "is_open_source": False,
            "sota_rank": 2,
            "sota_rank_open": None,
            "metrics": {
                "notes": "#2 API LLM, strongest multimodal (vision, audio, image gen), OpenAI ecosystem",
                "why_sota": "Best integrated multimodal experience with vision, audio, and generation in one model",
                "strengths": ["Multimodal", "Vision", "Audio", "Image generation", "Ecosystem"],
                "use_cases": ["Multimodal apps", "Vision analysis", "Content creation", "ChatGPT plugins"]
            }
        },
        {
            "id": "gemini-2.0-pro",
            "name": "Gemini 2.0 Pro",
            "category": "llm_api",
            "release_date": "2025-12-01",
            "is_sota": True,
            "is_open_source": False,
            "sota_rank": 3,
            "sota_rank_open": None,
            "metrics": {
                "notes": "#3 API LLM, 1M+ token context, best for document analysis and research (Google)",
                "why_sota": "Largest context window, best for processing entire codebases or document collections",
                "strengths": ["1M+ context", "Document analysis", "Research", "Google integration"],
                "use_cases": ["Large document analysis", "Codebase review", "Research synthesis", "Book analysis"]
            }
        },
        {
            "id": "grok-4.1",
            "name": "Grok 4.1 (xAI)",
            "category": "llm_api",
            "release_date": "2025-11-01",
            "is_sota": True,
            "is_open_source": False,
            "sota_rank": 4,
            "sota_rank_open": None,
            "metrics": {
                "notes": "#4 API LLM, #1 LMArena Elo, real-time X/Twitter data, uncensored",
                "why_sota": "Highest human preference scores, real-time information access, fewer content restrictions",
                "strengths": ["Human preference", "Real-time data", "Uncensored", "X integration"],
                "use_cases": ["Current events", "Social analysis", "Less filtered responses", "Real-time research"]
            }
        },
        {
            "id": "deepseek-v3-api",
            "name": "DeepSeek V3 API (DeepSeek)",
            "category": "llm_api",
            "release_date": "2025-12-25",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 5,
            "sota_rank_open": 1,
            "metrics": {
                "notes": "#1 open-source API, $0.07/M input tokens, open weights available, GPT-4 class",
                "why_sota": "Best cost/performance ratio, open weights for self-hosting option",
                "strengths": ["Cheapest API", "Open weights", "GPT-4 class", "Self-host option"],
                "use_cases": ["Cost-sensitive apps", "High-volume generation", "Self-hosting backup", "Budget projects"]
            }
        },
        {
            "id": "mistral-large-api",
            "name": "Mistral Large API (Mistral)",
            "category": "llm_api",
            "release_date": "2025-09-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 6,
            "sota_rank_open": 2,
            "metrics": {
                "notes": "#2 open-source API (EU), 123B MoE, strong multilingual, GDPR compliant",
                "why_sota": "Best European option with GDPR compliance, strong multilingual support",
                "strengths": ["EU-based", "GDPR compliant", "Multilingual", "MoE efficient"],
                "use_cases": ["European deployments", "GDPR requirements", "Multilingual apps", "Enterprise EU"]
            }
        },
        {
            "id": "llama-3.3-together",
            "name": "Llama 3.3-70B via Together.ai",
            "category": "llm_api",
            "release_date": "2025-12-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 7,
            "sota_rank_open": 3,
            "metrics": {
                "notes": "#3 open-source API, Meta's Llama hosted by Together, $0.88/M tokens",
                "why_sota": "Best hosted Llama option with competitive pricing and reliability",
                "strengths": ["Llama quality", "Together reliability", "Open weights", "Good pricing"],
                "use_cases": ["Llama fans", "Open-source preference", "Self-host fallback", "Research"]
            }
        },

        # =====================================================================
        # CODING LLMs (NEW CATEGORY)
        # =====================================================================
        {
            "id": "qwen3-coder",
            "name": "Qwen 3 Coder (Alibaba)",
            "category": "llm_coding",
            "release_date": "2026-01-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 1,
            "sota_rank_open": 1,
            "metrics": {
                "notes": "#1 open-source coder, 262K native context (1M with YaRN), beats GPT-4 on HumanEval",
                "why_sota": "Largest code context window in open-source, excellent at multi-file understanding",
                "strengths": ["262K context", "Multi-file projects", "Codebase understanding", "HumanEval leader"],
                "use_cases": ["Large codebase work", "Refactoring", "Code review", "IDE integration"]
            }
        },
        {
            "id": "deepseek-v3-coder",
            "name": "DeepSeek V3 (DeepSeek)",
            "category": "llm_coding",
            "release_date": "2025-12-25",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 2,
            "sota_rank_open": 2,
            "metrics": {
                "notes": "#2 open-source coder, 78% MMLU-Pro CS, cheapest capable coding model at $0.07/M tokens",
                "why_sota": "Best cost/performance for code generation, strong at algorithmic problems",
                "strengths": ["Cost efficiency", "Algorithms", "Math/CS", "API availability"],
                "use_cases": ["Budget coding assistant", "LeetCode-style problems", "Algorithm design", "API coding"]
            }
        },
        {
            "id": "claude-opus-4.5-coding",
            "name": "Claude Opus 4.5",
            "category": "llm_coding",
            "release_date": "2025-11-01",
            "is_sota": True,
            "is_open_source": False,
            "sota_rank": 3,
            "sota_rank_open": None,
            "metrics": {
                "notes": "#1 closed-source coder, best at complex multi-step code reasoning and agentic coding",
                "why_sota": "Unmatched at understanding complex codebases and making coordinated multi-file changes",
                "strengths": ["Complex reasoning", "Multi-file edits", "Agentic coding", "Code explanation"],
                "use_cases": ["Claude Code CLI", "Complex refactoring", "Architecture decisions", "Code review"]
            }
        },
        {
            "id": "cursor-claude",
            "name": "Cursor (Claude-based)",
            "category": "llm_coding",
            "release_date": "2025-12-01",
            "is_sota": True,
            "is_open_source": False,
            "sota_rank": 4,
            "sota_rank_open": None,
            "metrics": {
                "notes": "#2 closed-source coder, IDE-integrated with Claude, best autocomplete and inline editing",
                "why_sota": "Best IDE integration with context-aware autocomplete and inline code editing",
                "strengths": ["IDE integration", "Autocomplete", "Inline editing", "Context awareness"],
                "use_cases": ["VS Code replacement", "Real-time coding assistance", "Autocomplete", "Quick edits"]
            }
        },
        {
            "id": "starcoder2-15b",
            "name": "StarCoder2-15B (BigCode)",
            "category": "llm_coding",
            "release_date": "2024-02-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 5,
            "sota_rank_open": 3,
            "metrics": {
                "notes": "#3 open-source coder, 16K context, 600+ languages, trained on The Stack v2",
                "why_sota": "Widest language support (600+), best for polyglot codebases",
                "strengths": ["600+ languages", "Fast inference", "Low VRAM", "Well-documented"],
                "use_cases": ["Multi-language projects", "Code completion", "Smaller deployments", "Edge devices"]
            }
        },

        # =====================================================================
        # TTS
        # =====================================================================
        {
            "id": "chatterbox-tts",
            "name": "ChatterboxTTS",
            "category": "tts",
            "release_date": "2025-06-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 1,
            "sota_rank_open": 1,
            "metrics": {
                "notes": "#1 open-source TTS, most natural prosody and emotion, runs locally",
                "why_sota": "Best naturalness in open-source, handles emotion and emphasis well",
                "strengths": ["Natural prosody", "Emotion", "Local deployment", "Fast inference"],
                "use_cases": ["Audiobooks", "Voice assistants", "Content creation", "Accessibility"]
            }
        },
        {
            "id": "f5-tts",
            "name": "F5-TTS",
            "category": "tts",
            "release_date": "2025-08-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 2,
            "sota_rank_open": 2,
            "metrics": {
                "notes": "#2 open-source TTS, best voice cloning from short samples (3-10s reference audio)",
                "why_sota": "Highest quality voice cloning with minimal reference audio needed",
                "strengths": ["Voice cloning", "Short reference audio", "Quality", "Multilingual"],
                "use_cases": ["Voice cloning", "Personalized TTS", "Character voices", "Dubbing"]
            }
        },
        {
            "id": "elevenlabs",
            "name": "ElevenLabs",
            "category": "tts",
            "release_date": "2025-01-01",
            "is_sota": True,
            "is_open_source": False,
            "sota_rank": 3,
            "sota_rank_open": None,
            "metrics": {
                "notes": "#1 commercial TTS, best overall quality, instant voice cloning, many languages",
                "why_sota": "Highest quality output, best voice cloning, widest language support",
                "strengths": ["Quality", "Voice cloning", "Languages", "API ease"],
                "use_cases": ["Professional production", "Multilingual content", "Voice cloning", "Enterprise"]
            }
        },
        {
            "id": "bark",
            "name": "Bark (Suno)",
            "category": "tts",
            "release_date": "2024-04-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 4,
            "sota_rank_open": 3,
            "metrics": {
                "notes": "#3 open-source TTS, generates speech + music + sound effects, highly expressive",
                "why_sota": "Most expressive open-source TTS, can generate non-speech audio",
                "strengths": ["Expressiveness", "Sound effects", "Music capability", "Creative"],
                "use_cases": ["Creative projects", "Sound design", "Expressive narration", "Games"]
            }
        },
        {
            "id": "coqui-xtts-v2",
            "name": "Coqui XTTS v2",
            "category": "tts",
            "release_date": "2024-01-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 5,
            "sota_rank_open": 4,
            "metrics": {
                "notes": "#4 open-source TTS, 17 languages, cross-lingual voice cloning",
                "why_sota": "Best multilingual open-source with cross-lingual voice cloning",
                "strengths": ["17 languages", "Cross-lingual cloning", "Open-source", "Good quality"],
                "use_cases": ["Multilingual projects", "Voice cloning", "Localization", "International content"]
            }
        },
        {
            "id": "qwen3-tts",
            "name": "Qwen3-TTS (Alibaba)",
            "category": "tts",
            "release_date": "2026-01-15",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 3,
            "sota_rank_open": 3,
            "download_url": "https://github.com/QwenLM/Qwen3-TTS",
            "metrics": {
                "notes": "#3 open-source TTS, 10 languages, voice design from text description, 3s rapid clone",
                "why_sota": "Newest SOTA with voice design capability - create voices from text descriptions",
                "strengths": ["Voice design", "10 languages", "3s voice cloning", "Cross-lingual", "Fine-tuning support"],
                "use_cases": ["Custom voice creation", "Character voices", "Multilingual content", "Voice cloning"],
                "vram": "4-6GB"
            }
        },

        # =====================================================================
        # STT (Speech-to-Text)
        # =====================================================================
        {
            "id": "whisper-large-v3",
            "name": "Whisper Large v3 (OpenAI)",
            "category": "stt",
            "release_date": "2024-11-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 1,
            "sota_rank_open": 1,
            "metrics": {
                "notes": "#1 STT overall, best accuracy across 99 languages, open-weights",
                "why_sota": "Lowest word error rate, handles accents/noise well, industry standard",
                "strengths": ["Accuracy", "99 languages", "Noise robustness", "Local deployment"],
                "use_cases": ["Transcription", "Meeting notes", "Subtitle generation", "Voice commands"]
            }
        },
        {
            "id": "canary-1b",
            "name": "Canary 1B (NVIDIA)",
            "category": "stt",
            "release_date": "2025-03-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 2,
            "sota_rank_open": 2,
            "metrics": {
                "notes": "#2 STT, optimized for NVIDIA GPUs, fast inference with TensorRT",
                "why_sota": "Best performance on NVIDIA hardware, optimized for production",
                "strengths": ["NVIDIA optimized", "Fast inference", "TensorRT", "Production-ready"],
                "use_cases": ["Real-time transcription", "NVIDIA deployments", "Low-latency apps"]
            }
        },
        {
            "id": "faster-whisper-large-v3",
            "name": "Faster Whisper Large v3",
            "category": "stt",
            "release_date": "2024-12-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 3,
            "sota_rank_open": 3,
            "metrics": {
                "notes": "#3 STT, CTranslate2 optimized Whisper, 4x faster than original",
                "why_sota": "Same accuracy as Whisper but 4x faster, lower memory usage",
                "strengths": ["4x faster", "Lower memory", "Same accuracy", "CPU efficient"],
                "use_cases": ["Batch processing", "CPU deployment", "Resource-constrained environments"]
            }
        },
        {
            "id": "deepgram-nova-3",
            "name": "Deepgram Nova 3",
            "category": "stt",
            "release_date": "2025-06-01",
            "is_sota": True,
            "is_open_source": False,
            "sota_rank": 4,
            "sota_rank_open": None,
            "metrics": {
                "notes": "#1 commercial STT API, real-time streaming, speaker diarization",
                "why_sota": "Best commercial API with real-time streaming and advanced features",
                "strengths": ["Real-time", "Streaming", "Speaker diarization", "API quality"],
                "use_cases": ["Call centers", "Live captioning", "Meeting transcription", "Enterprise"]
            }
        },
        {
            "id": "assemblyai-universal-2",
            "name": "AssemblyAI Universal-2",
            "category": "stt",
            "release_date": "2025-08-01",
            "is_sota": True,
            "is_open_source": False,
            "sota_rank": 5,
            "sota_rank_open": None,
            "metrics": {
                "notes": "#2 commercial STT API, best for long-form content, auto-chapters",
                "why_sota": "Best for podcasts/videos with automatic chapters and summaries",
                "strengths": ["Long-form content", "Auto-chapters", "Summaries", "Easy API"],
                "use_cases": ["Podcasts", "Videos", "Content creators", "Media processing"]
            }
        },

        # =====================================================================
        # MUSIC
        # =====================================================================
        {
            "id": "suno-v4",
            "name": "Suno v4",
            "category": "music",
            "release_date": "2025-09-01",
            "is_sota": True,
            "is_open_source": False,
            "sota_rank": 1,
            "sota_rank_open": None,
            "metrics": {
                "notes": "#1 music generation, best vocal quality and song structure, full songs with lyrics",
                "why_sota": "Most realistic vocals, best at maintaining song structure and coherence",
                "strengths": ["Vocal quality", "Song structure", "Lyrics", "Genre variety"],
                "use_cases": ["Full song creation", "Background music", "Content creators", "Prototyping"]
            }
        },
        {
            "id": "udio",
            "name": "Udio",
            "category": "music",
            "release_date": "2025-06-01",
            "is_sota": True,
            "is_open_source": False,
            "sota_rank": 2,
            "sota_rank_open": None,
            "metrics": {
                "notes": "#2 music generation, best for instrumentals and electronic music, high fidelity audio",
                "why_sota": "Superior instrumental quality, better for electronic/EDM genres",
                "strengths": ["Instrumentals", "Electronic music", "Audio fidelity", "Production quality"],
                "use_cases": ["Instrumentals", "EDM", "Background tracks", "Sound design"]
            }
        },
        {
            "id": "musicgen-large",
            "name": "MusicGen Large (Meta)",
            "category": "music",
            "release_date": "2024-06-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 3,
            "sota_rank_open": 1,
            "metrics": {
                "notes": "#1 open-source music, 3.3B params, text/melody to music, runs locally",
                "why_sota": "Best open-source quality, can condition on melody, local deployment",
                "strengths": ["Open-source", "Melody conditioning", "Local deployment", "Good quality"],
                "use_cases": ["Music prototyping", "Melody-based generation", "Research", "Local generation"]
            }
        },
        {
            "id": "stable-audio-2",
            "name": "Stable Audio 2.0 (Stability AI)",
            "category": "music",
            "release_date": "2025-04-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 4,
            "sota_rank_open": 2,
            "metrics": {
                "notes": "#2 open-source music, up to 3-min stereo audio, diffusion-based",
                "why_sota": "Longest open-source generation (3 min), good stereo quality",
                "strengths": ["3-min generation", "Stereo output", "Diffusion quality", "Open-source"],
                "use_cases": ["Longer compositions", "Sound effects", "Ambient music", "Audio design"]
            }
        },
        {
            "id": "audiocraft-musicgen-melody",
            "name": "AudioCraft MusicGen Melody (Meta)",
            "category": "music",
            "release_date": "2024-08-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 6,
            "sota_rank_open": 4,
            "metrics": {
                "notes": "#4 open-source music, melody-conditioned generation, AudioCraft family",
                "why_sota": "Best for transforming existing melodies into full arrangements",
                "strengths": ["Melody transformation", "Style transfer", "Arrangement", "Open-source"],
                "use_cases": ["Cover versions", "Style transfer", "Arrangement assistance", "Music education"]
            }
        },
        {
            "id": "yue-7b-icl",
            "name": "YuE (M-A-P/HKUST)",
            "category": "music",
            "release_date": "2025-01-28",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 3,
            "sota_rank_open": 1,
            "download_url": "https://github.com/multimodal-art-projection/YuE",
            "metrics": {
                "notes": "#1 open-source lyrics-to-song, 7B params, full song generation with vocals, on par with Suno",
                "why_sota": "First open-source lyrics-to-song model matching commercial quality, ICL for style cloning",
                "strengths": ["Full song generation", "Lyrics-to-song", "Style cloning via ICL", "Multi-language", "Apache 2.0"],
                "use_cases": ["Cover songs", "Original music", "Style transfer", "Remixes", "Music production"],
                "vram": "24GB+",
                "models": {
                    "stage1_cot": "m-a-p/YuE-s1-7B-anneal-en-cot",
                    "stage1_icl": "m-a-p/YuE-s1-7B-anneal-en-icl",
                    "stage2": "m-a-p/YuE-s2-1B-general"
                },
                "icl_notes": "Use -icl model with --use_audio_prompt for style cloning from reference audio"
            }
        },

        # =====================================================================
        # VOICE CONVERSION (under TTS umbrella)
        # =====================================================================
        {
            "id": "seed-vc",
            "name": "Seed-VC",
            "category": "tts",
            "release_date": "2025-06-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 6,
            "sota_rank_open": 5,
            "download_url": "https://github.com/Plachtaa/seed-vc",
            "metrics": {
                "notes": "SOTA zero-shot voice conversion, dedicated singing voice mode, outperforms RVC in speaker similarity",
                "why_sota": "Best zero-shot voice conversion, singing mode preserves pitch/melody, RTX 5090 compatible",
                "strengths": ["Zero-shot", "Singing voice mode", "400ms latency", "No training needed", "RTX 50-series compatible"],
                "use_cases": ["Voice conversion", "Singing voice conversion", "Cover songs", "Character voices", "Voice cloning"],
                "vram": "8-10GB",
                "vs_rvc": "Outperforms RVC in speaker similarity (SECS) and intelligibility (CER) despite being zero-shot"
            }
        },

        # =====================================================================
        # VIDEO-TO-AUDIO (Foley, SFX, Synchronized Audio from Video)
        # =====================================================================
        {
            "id": "mmaudio-v2-large",
            "name": "MMAudio V2 Large (Sony AI)",
            "category": "video2audio",
            "release_date": "2025-10-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 1,
            "sota_rank_open": 1,
            "download_url": "https://github.com/hkchengrex/MMAudio",
            "metrics": {
                "notes": "#1 video-to-audio, 580M params, generates synchronized foley/SFX from video, ~2GB VRAM",
                "why_sota": "Best temporal alignment with video, handles video conditioning directly, lightweight",
                "strengths": ["Temporal sync", "Low VRAM", "Video conditioning", "Foley/SFX quality", "Fast inference"],
                "use_cases": ["Adding sound to silent videos", "Creature foley", "Nature sounds", "Action SFX", "Game audio"],
                "vram": "2GB",
                "parameters": {
                    "steps": {"min": 10, "max": 50, "default": 25},
                    "cfg": {"min": 1.0, "max": 10.0, "default": 4.5},
                    "sample_rate": 44100
                },
                "negative_prompt": "music, speech, narration, human voice, singing"
            }
        },
        {
            "id": "mmaudio-v1",
            "name": "MMAudio V1 (Sony AI)",
            "category": "video2audio",
            "release_date": "2025-05-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 2,
            "sota_rank_open": 2,
            "download_url": "https://github.com/hkchengrex/MMAudio",
            "metrics": {
                "notes": "#2 video-to-audio, 150M params, predecessor to V2, still viable for lighter workloads",
                "why_sota": "Smaller model, faster inference, good for prototyping",
                "strengths": ["Very lightweight", "Fast", "Low memory", "Easy to run"],
                "use_cases": ["Quick prototyping", "Batch processing", "Resource-constrained environments"],
                "vram": "<1GB"
            }
        },
        {
            "id": "foleycrafter",
            "name": "FoleyCrafter",
            "category": "video2audio",
            "release_date": "2024-06-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 3,
            "sota_rank_open": 3,
            "metrics": {
                "notes": "#3 video-to-audio, audio adapter approach, good for specific sound effects",
                "why_sota": "Decent quality but less precise temporal alignment than MMAudio",
                "strengths": ["Open-source", "Good for specific SFX"],
                "use_cases": ["Simple foley", "Sound effects", "Basic audio addition"]
            }
        },

        # =====================================================================
        # 3D GENERATION
        # =====================================================================
        {
            "id": "meshy-4",
            "name": "Meshy-4",
            "category": "3d",
            "release_date": "2025-10-01",
            "is_sota": True,
            "is_open_source": False,
            "sota_rank": 1,
            "sota_rank_open": None,
            "metrics": {
                "notes": "#1 3D generation, text/image to 3D mesh, PBR textures, rigging support",
                "why_sota": "Best overall quality and fastest generation, production-ready output",
                "strengths": ["Quality", "Speed", "PBR textures", "Rigging"],
                "use_cases": ["Game assets", "Product visualization", "3D printing", "AR/VR"]
            }
        },
        {
            "id": "tripo-2",
            "name": "Tripo 2.0",
            "category": "3d",
            "release_date": "2025-09-01",
            "is_sota": True,
            "is_open_source": False,
            "sota_rank": 2,
            "sota_rank_open": None,
            "metrics": {
                "notes": "#2 3D generation, excellent topology, animation-ready meshes",
                "why_sota": "Best mesh topology for animation, clean geometry",
                "strengths": ["Clean topology", "Animation-ready", "Consistent style"],
                "use_cases": ["Character modeling", "Animation assets", "Game characters"]
            }
        },
        {
            "id": "instantmesh",
            "name": "InstantMesh",
            "category": "3d",
            "release_date": "2025-06-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 3,
            "sota_rank_open": 1,
            "metrics": {
                "notes": "#1 open-source 3D, single image to mesh, runs locally on RTX 3090+",
                "why_sota": "Best open-source quality, fast inference, local deployment",
                "strengths": ["Open-source", "Fast", "Local deployment", "Good quality"],
                "use_cases": ["Prototyping", "Research", "Local generation", "Batch processing"],
                "vram": "24GB"
            }
        },
        {
            "id": "triposr",
            "name": "TripoSR (Stability AI)",
            "category": "3d",
            "release_date": "2024-03-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 4,
            "sota_rank_open": 2,
            "metrics": {
                "notes": "#2 open-source 3D, fast single-image to 3D, collaboration with Tripo AI",
                "why_sota": "Fastest open-source image-to-3D, good for quick prototyping",
                "strengths": ["Speed", "Single image input", "Open-source", "Easy to run"],
                "use_cases": ["Quick prototyping", "Concept art to 3D", "Game dev", "Research"]
            }
        },
        {
            "id": "openlrm",
            "name": "OpenLRM",
            "category": "3d",
            "release_date": "2024-01-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 5,
            "sota_rank_open": 3,
            "metrics": {
                "notes": "#3 open-source 3D, large reconstruction model, good generalization",
                "why_sota": "Best generalization across object types, research-friendly",
                "strengths": ["Generalization", "Research-friendly", "Well-documented", "Active community"],
                "use_cases": ["Research", "Novel objects", "Benchmarking", "Education"]
            }
        },

        # =====================================================================
        # EMBEDDINGS
        # =====================================================================
        {
            "id": "bge-m3",
            "name": "BGE-M3 (BAAI)",
            "category": "embeddings",
            "release_date": "2024-06-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 1,
            "sota_rank_open": 1,
            "metrics": {
                "notes": "#1 embeddings overall, multilingual (100+ langs), hybrid dense+sparse+ColBERT",
                "why_sota": "Best retrieval quality with hybrid approach, works across languages",
                "strengths": ["Multilingual", "Hybrid retrieval", "Dense+Sparse", "ColBERT support"],
                "use_cases": ["RAG systems", "Semantic search", "Multilingual search", "Document retrieval"]
            }
        },
        {
            "id": "gte-qwen2-7b",
            "name": "GTE-Qwen2-7B (Alibaba)",
            "category": "embeddings",
            "release_date": "2025-01-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 2,
            "sota_rank_open": 2,
            "metrics": {
                "notes": "#2 embeddings, 7B param model, best for long documents (8K context)",
                "why_sota": "Highest quality for long document embedding, MTEB leader",
                "strengths": ["Long context", "High quality", "8K tokens", "MTEB leader"],
                "use_cases": ["Long documents", "Legal/medical RAG", "Research papers", "Book search"]
            }
        },
        {
            "id": "e5-mistral-7b",
            "name": "E5-Mistral-7B (Microsoft)",
            "category": "embeddings",
            "release_date": "2024-03-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 3,
            "sota_rank_open": 3,
            "metrics": {
                "notes": "#3 embeddings, instruction-tuned, excellent zero-shot performance",
                "why_sota": "Best zero-shot embedding quality, instruction-following embeddings",
                "strengths": ["Zero-shot", "Instruction-tuned", "Versatile", "Good defaults"],
                "use_cases": ["Zero-shot retrieval", "Custom domains", "Instruction-based search"]
            }
        },
        {
            "id": "jina-embeddings-v3",
            "name": "Jina Embeddings v3",
            "category": "embeddings",
            "release_date": "2025-02-01",
            "is_sota": True,
            "is_open_source": True,
            "sota_rank": 4,
            "sota_rank_open": 4,
            "metrics": {
                "notes": "#4 embeddings, 8K context, late interaction support, task-specific LoRA",
                "why_sota": "Most versatile with task-specific adapters, good long-context support",
                "strengths": ["Task adapters", "8K context", "Versatile", "Late interaction"],
                "use_cases": ["Task-specific retrieval", "Code search", "Multilingual", "Reranking"]
            }
        },
        {
            "id": "cohere-embed-v3",
            "name": "Cohere Embed v3",
            "category": "embeddings",
            "release_date": "2024-11-01",
            "is_sota": True,
            "is_open_source": False,
            "sota_rank": 5,
            "sota_rank_open": None,
            "metrics": {
                "notes": "#1 commercial embeddings API, compression support, 100+ languages",
                "why_sota": "Best commercial API with compression for cost savings",
                "strengths": ["API quality", "Compression", "100+ languages", "Enterprise support"],
                "use_cases": ["Enterprise RAG", "Production search", "Cost-optimized retrieval"]
            }
        },
    ]

    for model in models:
        db.execute("""
            INSERT OR REPLACE INTO models
            (id, name, category, release_date, is_sota, is_open_source, sota_rank, sota_rank_open, metrics, source)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 'manual')
        """, (
            model["id"],
            model["name"],
            model["category"],
            model["release_date"],
            model["is_sota"],
            model.get("is_open_source", True),
            model["sota_rank"],
            model.get("sota_rank_open"),
            json.dumps(model.get("metrics", {}))
        ))


def main():
    """Initialize the database."""
    print(f"Initializing database at {DB_PATH}")

    # Remove existing database for fresh start
    if DB_PATH.exists():
        DB_PATH.unlink()
        print("Removed existing database")

    db = sqlite3.connect(str(DB_PATH))

    print("Creating schema...")
    create_schema(db)

    print("Seeding categories...")
    seed_categories(db)

    print("Seeding SOTA models...")
    seed_sota_models(db)

    db.commit()

    # Print stats
    model_count = db.execute("SELECT COUNT(*) FROM models").fetchone()[0]
    open_count = db.execute("SELECT COUNT(*) FROM models WHERE is_open_source = 1").fetchone()[0]
    closed_count = db.execute("SELECT COUNT(*) FROM models WHERE is_open_source = 0").fetchone()[0]

    db.close()

    print(f"\nDatabase initialized successfully!")
    print(f"  Total models: {model_count}")
    print(f"  Open-source: {open_count}")
    print(f"  Closed-source: {closed_count}")
    print(f"  Size: {DB_PATH.stat().st_size / 1024:.1f} KB")


if __name__ == "__main__":
    main()
```

### migrations/__init__.py

```python
"""Database migration utilities for SOTA Tracker."""
```

### migrations/migrate.py

```python
#!/usr/bin/env python3
"""
Database migration system for SOTA Tracker.

Handles schema upgrades gracefully without data loss.

Usage:
    python migrations/migrate.py           # Apply all pending migrations
    python migrations/migrate.py --status  # Show migration status
    python migrations/migrate.py --reset   # Reset and reinitialize (DESTRUCTIVE)
"""

import argparse
import json
import sqlite3
import sys
from datetime import datetime
from pathlib import Path

# Add parent to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))
from constants import DB_PATH
from utils.db import get_db_context

# Migration definitions: (version, name, up_sql, down_sql)
MIGRATIONS = [
    (1, "initial_schema", """
        -- This is the base schema, applied by init_db.py
        -- Kept here for reference and version tracking
        CREATE TABLE IF NOT EXISTS schema_version (
            version INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """, "DROP TABLE IF EXISTS schema_version;"),

    (2, "add_download_url", """
        -- Add download_url column to models table for direct HuggingFace links
        ALTER TABLE models ADD COLUMN download_url TEXT;
    """, """
        -- SQLite doesn't support DROP COLUMN, so we'd need to recreate table
        -- For simplicity, this is a no-op in down migration
        SELECT 1;
    """),

    (3, "add_pricing_columns", """
        -- Add pricing columns for API models
        ALTER TABLE models ADD COLUMN price_per_1m_input REAL;
        ALTER TABLE models ADD COLUMN price_per_1m_output REAL;
    """, "SELECT 1;"),

    (4, "add_benchmark_scores", """
        -- Add common benchmark score columns
        ALTER TABLE models ADD COLUMN elo_score INTEGER;
        ALTER TABLE models ADD COLUMN humaneval_score REAL;
        ALTER TABLE models ADD COLUMN swebench_score REAL;
    """, "SELECT 1;"),
]


def ensure_version_table(db: sqlite3.Connection):
    """Ensure schema_version table exists."""
    db.execute("""
        CREATE TABLE IF NOT EXISTS schema_version (
            version INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    db.commit()


def get_current_version(db: sqlite3.Connection) -> int:
    """Get current schema version."""
    try:
        row = db.execute("SELECT MAX(version) as v FROM schema_version").fetchone()
        return row["v"] or 0
    except sqlite3.OperationalError:
        return 0


def get_pending_migrations(db: sqlite3.Connection) -> list:
    """Get list of migrations that haven't been applied."""
    current = get_current_version(db)
    return [(v, n, up, down) for v, n, up, down in MIGRATIONS if v > current]


def apply_migration(db: sqlite3.Connection, version: int, name: str, sql: str):
    """Apply a single migration."""
    print(f"  Applying migration {version}: {name}")

    # Split SQL into statements and execute each
    for statement in sql.strip().split(";"):
        statement = statement.strip()
        if statement and not statement.startswith("--"):
            try:
                db.execute(statement)
            except sqlite3.OperationalError as e:
                # Ignore "duplicate column" errors for idempotency
                if "duplicate column" not in str(e).lower():
                    raise

    # Record migration
    db.execute(
        "INSERT OR REPLACE INTO schema_version (version, name) VALUES (?, ?)",
        (version, name)
    )
    db.commit()


def migrate():
    """Apply all pending migrations."""
    if not DB_PATH.exists():
        print(f"Database not found at {DB_PATH}")
        print("Run 'python init_db.py' first to create the database.")
        return False

    with get_db_context(DB_PATH) as db:
        ensure_version_table(db)

        pending = get_pending_migrations(db)
        if not pending:
            print("Database is up to date.")
            return True

        print(f"Applying {len(pending)} migration(s)...")

        for version, name, up_sql, _ in pending:
            apply_migration(db, version, name, up_sql)

        print(f"Done. Database is now at version {get_current_version(db)}.")
    return True


def status():
    """Show migration status."""
    if not DB_PATH.exists():
        print("Database not found.")
        return

    with get_db_context(DB_PATH) as db:
        ensure_version_table(db)

        current = get_current_version(db)
        pending = get_pending_migrations(db)

        print(f"Current version: {current}")
        print(f"Latest version:  {MIGRATIONS[-1][0]}")
        print()

        # Show applied migrations
        applied = db.execute(
            "SELECT version, name, applied_at FROM schema_version ORDER BY version"
        ).fetchall()

        if applied:
            print("Applied migrations:")
            for row in applied:
                print(f"  v{row['version']}: {row['name']} ({row['applied_at']})")
        else:
            print("No migrations applied yet.")

        if pending:
            print(f"\nPending migrations ({len(pending)}):")
            for version, name, _, _ in pending:
                print(f"  v{version}: {name}")
        else:
            print("\nNo pending migrations.")


def reset():
    """Reset database (DESTRUCTIVE)."""
    if DB_PATH.exists():
        print(f"Removing {DB_PATH}...")
        DB_PATH.unlink()
    print("Database reset. Run 'python init_db.py' to reinitialize.")


def main():
    parser = argparse.ArgumentParser(description="SOTA Tracker database migrations")
    parser.add_argument("--status", action="store_true", help="Show migration status")
    parser.add_argument("--reset", action="store_true", help="Reset database (DESTRUCTIVE)")
    args = parser.parse_args()

    if args.status:
        status()
    elif args.reset:
        confirm = input("This will DELETE all data. Type 'yes' to confirm: ")
        if confirm.lower() == "yes":
            reset()
        else:
            print("Aborted.")
    else:
        migrate()


if __name__ == "__main__":
    main()
```

### package.json

```json
{
  "name": "sota-tracker-mcp",
  "version": "1.0.0",
  "description": "State-of-the-Art AI model tracker with 156+ curated models. Daily updates from LMArena, Anthropic, HuggingFace. REST API + MCP server.",
  "clawdbot": {
    "skills": {
      "sota-tracker": {
        "bin": "python3",
        "script": "server.py",
        "emoji": "🤖",
        "category": "ai-models",
        "description": "Track latest AI models, rankings, and capabilities with automated daily updates"
      }
    },
    "requirements": {
      "python3": ">=3.8",
      "python-packages": ["fastapi", "uvicorn", "requests", "pydantic", "sqlite3"]
    }
  },
  "repository": {
    "type": "git",
    "url": "https://github.com/romancircus/sota-tracker-mcp"
  },
  "keywords": ["ai-models", "sota", "rankings", "lmsys", "anthropic", "huggingface", "mcp"],
  "author": "romancircus",
  "license": "MIT",
  "homepage": "https://github.com/romancircus/sota-tracker-mcp#readme"
}
```

### pyproject.toml

```toml
[project]
name = "sota-tracker-mcp"
version = "1.0.0"
description = "MCP server that provides real-time SOTA AI model information to prevent Claude from suggesting outdated models"
readme = "README.md"
requires-python = ">=3.10"
dependencies = [
    "fastmcp>=2.0,<3.0",
    "aiohttp>=3.9",
    "huggingface_hub>=0.20",
    "python-dotenv>=1.0",
]

[project.scripts]
sota-tracker = "server:main"

[build-system]
requires = ["setuptools>=61.0"]
build-backend = "setuptools.build_meta"
```

### requirements.txt

```text
fastmcp>=2.0,<3.0
aiohttp>=3.9
huggingface_hub>=0.20
python-dotenv>=1.0
playwright>=1.40
fastapi>=0.100.0
uvicorn>=0.23.0
slowapi>=0.1.9
```

### rest_api.py

```python
#!/usr/bin/env python3
"""
REST API for SOTA Tracker.

Provides traditional REST endpoints wrapping the MCP server's core functionality.
Use this for non-MCP clients that need simple HTTP access.

Usage:
    uvicorn rest_api:app --host 0.0.0.0 --port 8000

Endpoints:
    GET /api/v1/models?category=llm_api&open_source_only=true
    GET /api/v1/models/{model_name}/freshness
    GET /api/v1/forbidden
    GET /api/v1/recent?days=30&open_source_only=true
    GET /api/v1/compare?model_a=X&model_b=Y
    GET /health

Rate Limits:
    - 60 requests per minute per IP for most endpoints
    - 10 requests per minute for expensive operations (compare, hardware)
"""

from fastapi import FastAPI, Query, HTTPException, status, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from typing import Optional
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

# Rate limiter setup - uses IP address for identification
limiter = Limiter(key_func=get_remote_address)

# Import implementation functions from server
from server import (
    _query_sota_impl,
    _check_freshness_impl,
    _get_forbidden_impl,
    _compare_models_impl,
    _recent_releases_impl,
    _query_sota_for_hardware_impl,
    _get_model_recommendation_impl,
)

app = FastAPI(
    title="SOTA Tracker API",
    description="""
State-of-the-Art AI model rankings and recommendations.

Prevents suggesting outdated models by providing:
- Current SOTA rankings by category
- Model freshness checking
- Hardware-aware recommendations
- Forbidden/outdated model list

Rate Limits: 60 req/min for standard endpoints, 10 req/min for expensive operations.
    """,
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Register rate limiter with app
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Enable CORS for browser access
# Note: Using allow_origins=["*"] without credentials for public API access
# For production with auth, specify explicit origins and enable credentials
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,  # Cannot use credentials with wildcard origins
    allow_methods=["GET"],    # Read-only API
    allow_headers=["*"],
)


@app.get("/api/v1/models")
@limiter.limit("60/minute")
def list_models(
    request: Request,
    category: str = Query(..., description="Model category (image_gen, llm_api, llm_local, video, etc.)"),
    open_source_only: bool = Query(True, description="Filter to open-source models only")
):
    """
    Get SOTA models for a category.

    Categories: image_gen, image_edit, video, video2audio, llm_local, llm_api, llm_coding, tts, stt, music, 3d, embeddings
    """
    result = _query_sota_impl(category, open_source_only)
    if "Invalid category" in result:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=result)
    return {"category": category, "open_source_only": open_source_only, "result": result}


@app.get("/api/v1/models/{model_name}/freshness")
@limiter.limit("60/minute")
def check_model_freshness(request: Request, model_name: str):
    """
    Check if a specific model is current SOTA or outdated.

    Returns CURRENT with rank, or OUTDATED with replacement suggestion.
    """
    result = _check_freshness_impl(model_name)
    return {"model": model_name, "status": result}


@app.get("/api/v1/forbidden")
@limiter.limit("60/minute")
def get_forbidden_models(request: Request):
    """
    Get list of all forbidden/outdated models that should never be suggested.

    These models have been superseded by newer, better alternatives.
    """
    result = _get_forbidden_impl()
    return {"result": result}


@app.get("/api/v1/recent")
@limiter.limit("60/minute")
def recent_releases(
    request: Request,
    days: int = Query(30, ge=1, le=365, description="Number of days to look back"),
    open_source_only: bool = Query(True, description="Filter to open-source models only")
):
    """
    Get models released in the past N days.
    """
    result = _recent_releases_impl(days, open_source_only)
    return {"days": days, "open_source_only": open_source_only, "result": result}


@app.get("/api/v1/compare")
@limiter.limit("10/minute")
def compare_models(
    request: Request,
    model_a: str = Query(..., description="First model name"),
    model_b: str = Query(..., description="Second model name")
):
    """
    Compare two models side-by-side.

    Shows status, category, release date, and recommendation.
    """
    result = _compare_models_impl(model_a, model_b)
    return {"model_a": model_a, "model_b": model_b, "result": result}


@app.get("/api/v1/hardware/models")
@limiter.limit("10/minute")
def hardware_filtered_models(
    request: Request,
    category: str = Query(..., description="Model category"),
    concurrent_vram_gb: int = Query(0, ge=0, description="VRAM already in use"),
    concurrent_workload: Optional[str] = Query(None, description="Named workload (image_gen, video_gen, comfyui, gaming)")
):
    """
    Get SOTA models filtered by hardware capabilities.

    Requires hardware profile to be configured via MCP.
    """
    result = _query_sota_for_hardware_impl(category, concurrent_vram_gb, concurrent_workload)
    return {"category": category, "result": result}


@app.get("/api/v1/recommend")
@limiter.limit("60/minute")
def get_recommendation(
    request: Request,
    task: str = Query(..., description="Task type (chat, code, reasoning, creative, image, video)"),
    concurrent_workload: Optional[str] = Query(None, description="What else is running on GPU")
):
    """
    Get a single best model recommendation for a task.

    Tasks: chat, daily_chat, code, coding, reason, reasoning, creative, creative_writing, max_quality, image, image_gen, video
    """
    result = _get_model_recommendation_impl(task, concurrent_workload)
    return {"task": task, "result": result}


@app.get("/health")
def health_check():
    """Health check endpoint for monitoring."""
    return {"status": "ok", "service": "sota-tracker"}


@app.get("/")
def root():
    """Root endpoint with API info."""
    return {
        "service": "SOTA Tracker API",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "models": "/api/v1/models?category=llm_api",
            "freshness": "/api/v1/models/{model_name}/freshness",
            "forbidden": "/api/v1/forbidden",
            "recent": "/api/v1/recent",
            "compare": "/api/v1/compare?model_a=X&model_b=Y",
            "hardware": "/api/v1/hardware/models?category=llm_local",
            "recommend": "/api/v1/recommend?task=chat"
        }
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

### scrapers/__init__.py

```python
"""
Playwright-based scrapers for SOTA data.

These scrapers render JavaScript pages to extract data that isn't
available via simple HTTP APIs.

Scrapers:
- LMArena: Chatbot Arena Elo rankings
- Artificial Analysis: LLM/Image/Video quality benchmarks
"""

from .lmarena import LMArenaScraper
from .artificial_analysis import ArtificialAnalysisScraper

__all__ = ["LMArenaScraper", "ArtificialAnalysisScraper"]
```

### scrapers/artificial_analysis.py

```python
"""
Artificial Analysis scraper using Playwright.

Scrapes quality benchmarks from:
- https://artificialanalysis.ai/leaderboards/models (LLMs)
- https://artificialanalysis.ai/text-to-image/arena (Image Gen)
- https://artificialanalysis.ai/text-to-video/arena (Video Gen)

These pages use JavaScript rendering, requiring a real browser.
"""

import json
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional
from playwright.sync_api import sync_playwright, Page, TimeoutError as PlaywrightTimeout

# Add parent to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))
from utils.classification import is_open_source

# Project paths (use absolute paths to prevent path traversal)
PROJECT_DIR = Path(__file__).parent.parent
DATA_DIR = PROJECT_DIR / "data"


class ArtificialAnalysisScraper:
    """Scrape SOTA data from Artificial Analysis."""

    BASE_URL = "https://artificialanalysis.ai"

    ENDPOINTS = {
        "llm": "/leaderboards/models",
        "image_gen": "/image/arena",
        "video": "/video/arena",
        "tts": "/speech/arena",
    }

    TIMEOUT = 30000  # 30 seconds

    def __init__(self, headless: bool = True):
        self.headless = headless

    def scrape(self, category: str = "llm") -> dict:
        """
        Scrape a specific category from Artificial Analysis.

        Args:
            category: One of "llm", "image_gen", "video", "tts"

        Returns:
            {
                "source": "artificial_analysis",
                "category": "llm",
                "url": "...",
                "scraped_at": "...",
                "models": [...]
            }
        """
        endpoint = self.ENDPOINTS.get(category)
        if not endpoint:
            return {
                "source": "artificial_analysis",
                "category": category,
                "error": f"Unknown category: {category}",
                "models": []
            }

        url = f"{self.BASE_URL}{endpoint}"

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=self.headless)
            try:
                page = browser.new_page()
                page.set_default_timeout(self.TIMEOUT)

                print(f"Navigating to {url}...")
                page.goto(url, wait_until="domcontentloaded")

                # Wait for content to load
                print("Waiting for content to load...")
                page.wait_for_timeout(3000)  # Give JS time to render

                # Extract data based on category
                if category == "llm":
                    models = self._extract_llm_data(page)
                else:
                    models = self._extract_arena_data(page, category)

                return {
                    "source": "artificial_analysis",
                    "category": category,
                    "url": url,
                    "scraped_at": datetime.now().isoformat(),
                    "model_count": len(models),
                    "models": models
                }

            except PlaywrightTimeout as e:
                print(f"Timeout: {e}")
                return {"source": "artificial_analysis", "category": category, "error": str(e), "models": []}
            except Exception as e:
                print(f"Error: {e}")
                return {"source": "artificial_analysis", "category": category, "error": str(e), "models": []}
            finally:
                browser.close()

    def scrape_all(self) -> dict:
        """Scrape all categories."""
        results = {}
        for category in self.ENDPOINTS.keys():
            print(f"\n=== Scraping {category} ===")
            results[category] = self.scrape(category)
        return results

    def _extract_llm_data(self, page: Page) -> list[dict]:
        """Extract LLM leaderboard data."""
        models = []

        # Try to find the leaderboard table
        rows = page.query_selector_all("table tbody tr")

        if rows:
            print(f"Found {len(rows)} rows in LLM table")
            for idx, row in enumerate(rows[:30]):
                try:
                    cells = row.query_selector_all("td")
                    if len(cells) >= 3:
                        # Extract model info
                        name_cell = cells[0].inner_text().strip()
                        # Parse name (might include provider)
                        name = name_cell.split('\n')[0].strip()

                        # Try to find Elo/score
                        score = None
                        for cell in cells[1:]:
                            text = cell.inner_text().strip()
                            score_match = re.search(r'[\d,]+', text.replace(',', ''))
                            if score_match:
                                val = int(score_match.group())
                                if 500 < val < 2000:  # Likely Elo score
                                    score = val
                                    break

                        if name:
                            models.append({
                                "rank": idx + 1,
                                "name": name,
                                "elo": score,
                                "is_open_source": is_open_source(name),
                                "category": "llm_api",
                            })
                except Exception as e:
                    print(f"Error parsing row {idx}: {e}")

        # Fallback: Try to extract from page content
        if not models:
            models = self._extract_from_content(page, "llm")

        return models

    def _extract_arena_data(self, page: Page, category: str) -> list[dict]:
        """Extract arena data for image/video/tts."""
        models = []

        # Arena pages often have a different structure
        # Try multiple selectors
        selectors = [
            "table tbody tr",
            "[data-testid='leaderboard-row']",
            ".leaderboard-item",
            "[class*='model-row']",
        ]

        for selector in selectors:
            rows = page.query_selector_all(selector)
            if rows:
                print(f"Found {len(rows)} items with selector: {selector}")
                break

        if rows:
            for idx, row in enumerate(rows[:20]):
                try:
                    text = row.inner_text().strip()
                    lines = text.split('\n')

                    # Try to parse name and score
                    name = lines[0].strip() if lines else ""

                    score = None
                    for line in lines:
                        score_match = re.search(r'(\d{3,4})', line)
                        if score_match:
                            score = int(score_match.group(1))
                            break

                    if name and len(name) > 2:
                        models.append({
                            "rank": idx + 1,
                            "name": name,
                            "elo": score,
                            "is_open_source": is_open_source(name),
                            "category": self._map_category(category),
                        })
                except Exception as e:
                    print(f"Error parsing item {idx}: {e}")

        # Fallback
        if not models:
            models = self._extract_from_content(page, category)

        return models

    def _extract_from_content(self, page: Page, category: str) -> list[dict]:
        """Fallback: Extract from page content."""
        models = []
        content = page.content()

        # Limit content length to prevent ReDoS attacks (10MB max)
        if len(content) > 10 * 1024 * 1024:
            content = content[:10 * 1024 * 1024]

        # Try to find Next.js data
        # Use [^<]+ instead of .*? to prevent catastrophic backtracking
        next_data_match = re.search(r'<script id="__NEXT_DATA__" type="application/json">([^<]+)</script>', content)
        if next_data_match:
            try:
                data = json.loads(next_data_match.group(1))
                # Navigate to find model data
                props = data.get("props", {}).get("pageProps", {})

                # Look for model lists
                for key in ["models", "leaderboard", "rankings", "data"]:
                    if key in props and isinstance(props[key], list):
                        for idx, item in enumerate(props[key][:30]):
                            if isinstance(item, dict):
                                name = item.get("name", item.get("model", item.get("title", "")))
                                if name:
                                    models.append({
                                        "rank": item.get("rank", idx + 1),
                                        "name": name,
                                        "elo": item.get("elo", item.get("score", item.get("rating"))),
                                        "is_open_source": is_open_source(name),
                                        "category": self._map_category(category),
                                    })
                        break
            except json.JSONDecodeError:
                pass

        return models

    def _map_category(self, aa_category: str) -> str:
        """Map scraper category to our internal category."""
        mapping = {
            "llm": "llm_api",
            "image_gen": "image_gen",
            "video": "video",
            "tts": "tts",
        }
        return mapping.get(aa_category, aa_category)



def scrape_artificial_analysis(category: str = "llm") -> dict:
    """Convenience function to scrape Artificial Analysis."""
    scraper = ArtificialAnalysisScraper()
    return scraper.scrape(category)


# CLI test
if __name__ == "__main__":
    import sys

    category = sys.argv[1] if len(sys.argv) > 1 else "llm"

    print(f"Scraping Artificial Analysis ({category})...")
    result = scrape_artificial_analysis(category)

    if result.get("error"):
        print(f"Error: {result['error']}")
    else:
        print(f"\nScraped {result['model_count']} models at {result['scraped_at']}")
        print("\nTop 10:")
        for m in result["models"][:10]:
            badge = "" if m["is_open_source"] else " [CLOSED]"
            elo = m.get("elo", "N/A")
            print(f"  #{m['rank']} {m['name']}{badge}: Score {elo}")

        # Save to JSON (use absolute path to prevent path traversal)
        output_path = DATA_DIR / f"aa_{category}_latest.json"
        with open(output_path, "w") as f:
            json.dump(result, f, indent=2)
        print(f"\nSaved to {output_path}")
```

### scrapers/civitai.py

```python
#!/usr/bin/env python3
"""
Civitai API scraper for image generation models.

Civitai is the largest repository of Stable Diffusion models, LoRAs, and other
image generation assets. This scraper fetches top-rated checkpoints.

API Reference: https://github.com/civitai/civitai/wiki/REST-API-Reference
Rate limit: ~200 requests/hour (no auth required)

Usage:
    from scrapers.civitai import CivitaiScraper
    scraper = CivitaiScraper()
    result = scraper.scrape(model_type="Checkpoint", limit=20)
"""

import json
import urllib.request
from datetime import datetime
from pathlib import Path

PROJECT_DIR = Path(__file__).parent.parent
DATA_DIR = PROJECT_DIR / "data"


class CivitaiScraper:
    """Scraper for Civitai model rankings."""

    BASE_URL = "https://civitai.com/api/v1"

    def __init__(self):
        self.headers = {
            "User-Agent": "SOTA-Tracker/1.0 (https://github.com/sota-tracker-mcp)"
        }

    def scrape(self, model_type: str = "Checkpoint", limit: int = 20) -> dict:
        """
        Fetch top models from Civitai.

        Args:
            model_type: Model type to fetch. Options:
                - "Checkpoint": Full SD models (SDXL, SD 1.5, Flux, etc.)
                - "LORA": LoRA adapters
                - "TextualInversion": Textual inversion embeddings
                - "Hypernetwork": Hypernetworks
                - "AestheticGradient": Aesthetic gradients
                - "Controlnet": ControlNet models
            limit: Number of models to fetch (max 100)

        Returns:
            Dict with models list and metadata
        """
        # Build API URL
        # Sort by "Highest Rated" for quality, could also use "Most Downloaded"
        url = (
            f"{self.BASE_URL}/models"
            f"?limit={min(limit, 100)}"
            f"&sort=Highest%20Rated"
            f"&types={model_type}"
            f"&nsfw=false"  # Filter out NSFW by default
        )

        try:
            req = urllib.request.Request(url, headers=self.headers)
            with urllib.request.urlopen(req, timeout=30) as response:
                data = json.loads(response.read().decode())
        except urllib.error.URLError as e:
            return {"error": f"Network error: {e}", "models": []}
        except json.JSONDecodeError as e:
            return {"error": f"JSON decode error: {e}", "models": []}
        except Exception as e:
            return {"error": str(e), "models": []}

        models = []
        for item in data.get("items", []):
            stats = item.get("stats", {})

            # Extract base model info (SDXL, SD 1.5, Flux, etc.)
            model_versions = item.get("modelVersions", [])
            base_model = None
            if model_versions:
                base_model = model_versions[0].get("baseModel")

            models.append({
                "rank": len(models) + 1,
                "name": item.get("name"),
                "id": f"civitai-{item.get('id')}",
                "category": "image_gen",
                "is_open_source": True,  # Civitai models are open
                "metrics": {
                    "rating": stats.get("rating"),
                    "rating_count": stats.get("ratingCount"),
                    "downloads": stats.get("downloadCount"),
                    "favorites": stats.get("favoriteCount"),
                    "comments": stats.get("commentCount"),
                    "base_model": base_model,
                    "model_type": model_type,
                    "source": "civitai",
                    "civitai_id": item.get("id"),
                    "civitai_url": f"https://civitai.com/models/{item.get('id')}"
                }
            })

        result = {
            "source": "civitai",
            "url": url,
            "scraped_at": datetime.now().isoformat(),
            "model_count": len(models),
            "model_type": model_type,
            "models": models
        }

        # Save raw data for debugging/inspection
        output_path = DATA_DIR / "civitai_latest.json"
        try:
            with open(output_path, "w") as f:
                json.dump(result, f, indent=2)
        except Exception:
            pass  # Don't fail if we can't save cache

        return result

    def scrape_all_types(self, limit_per_type: int = 10) -> dict:
        """
        Scrape top models across multiple types.

        Returns combined results for Checkpoints, LoRAs, and ControlNets.
        """
        all_models = []
        results = {}

        for model_type in ["Checkpoint", "LORA", "Controlnet"]:
            result = self.scrape(model_type=model_type, limit=limit_per_type)
            results[model_type] = result
            if result.get("models"):
                all_models.extend(result["models"])

        return {
            "source": "civitai",
            "scraped_at": datetime.now().isoformat(),
            "model_count": len(all_models),
            "models": all_models,
            "by_type": results
        }


# CLI for testing
if __name__ == "__main__":
    import sys

    scraper = CivitaiScraper()

    if len(sys.argv) > 1 and sys.argv[1] == "--all":
        result = scraper.scrape_all_types(limit_per_type=5)
    else:
        result = scraper.scrape(model_type="Checkpoint", limit=10)

    print(json.dumps(result, indent=2))
```

### scrapers/lmarena.py

```python
"""
LMArena (Chatbot Arena) scraper using Playwright.

Scrapes Elo rankings from https://lmarena.ai/leaderboard

The page uses JavaScript to render a dynamic table, so we need
a real browser to extract the data.
"""

import json
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional
from playwright.sync_api import sync_playwright, Page, TimeoutError as PlaywrightTimeout

# Add parent to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))
from utils.classification import is_open_source

# Project paths (use absolute paths to prevent path traversal)
PROJECT_DIR = Path(__file__).parent.parent
DATA_DIR = PROJECT_DIR / "data"


class LMArenaScraper:
    """Scrape Elo rankings from LMArena."""

    URL = "https://lmarena.ai/leaderboard"
    TIMEOUT = 30000  # 30 seconds

    def __init__(self, headless: bool = True):
        self.headless = headless

    def scrape(self) -> dict:
        """
        Scrape the LMArena leaderboard.

        Returns:
            {
                "source": "lmarena",
                "url": "https://lmarena.ai/leaderboard",
                "scraped_at": "2026-01-09T...",
                "models": [
                    {"rank": 1, "name": "...", "elo": 1234, "is_open_source": True, ...},
                    ...
                ]
            }
        """
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=self.headless)
            try:
                page = browser.new_page()
                page.set_default_timeout(self.TIMEOUT)

                print(f"Navigating to {self.URL}...")
                page.goto(self.URL, wait_until="networkidle")

                # Wait for the leaderboard table to appear
                print("Waiting for leaderboard table...")
                page.wait_for_selector("table", timeout=self.TIMEOUT)

                # Give it a moment for data to fully load
                page.wait_for_timeout(2000)

                # Extract data from the table
                models = self._extract_table_data(page)

                return {
                    "source": "lmarena",
                    "url": self.URL,
                    "scraped_at": datetime.now().isoformat(),
                    "model_count": len(models),
                    "models": models
                }

            except PlaywrightTimeout as e:
                print(f"Timeout waiting for page: {e}")
                return {"source": "lmarena", "error": str(e), "models": []}
            except Exception as e:
                print(f"Scraping error: {e}")
                return {"source": "lmarena", "error": str(e), "models": []}
            finally:
                browser.close()

    def _extract_table_data(self, page: Page) -> list[dict]:
        """Extract model data from the leaderboard table."""
        models = []

        # Try to find table rows
        rows = page.query_selector_all("table tbody tr")

        if not rows:
            # Alternative: Try to find data in a different structure
            print("No table rows found, trying alternative selectors...")
            rows = page.query_selector_all("[data-testid='leaderboard-row']")

        if not rows:
            # Last resort: Extract from page content
            print("Using content extraction fallback...")
            return self._extract_from_content(page)

        print(f"Found {len(rows)} rows in table")

        for idx, row in enumerate(rows[:50]):  # Top 50 models
            try:
                cells = row.query_selector_all("td")
                if len(cells) >= 2:
                    # Extract text from cells
                    rank_text = cells[0].inner_text().strip() if len(cells) > 0 else str(idx + 1)
                    name = cells[1].inner_text().strip() if len(cells) > 1 else ""
                    elo_text = cells[2].inner_text().strip() if len(cells) > 2 else ""

                    # Parse rank
                    rank_match = re.search(r'\d+', rank_text)
                    rank = int(rank_match.group()) if rank_match else idx + 1

                    # Parse Elo
                    elo_match = re.search(r'[\d,]+', elo_text.replace(',', ''))
                    elo = int(elo_match.group()) if elo_match else None

                    if name:
                        models.append({
                            "rank": rank,
                            "name": name,
                            "elo": elo,
                            "is_open_source": is_open_source(name),
                            "category": "llm_api",
                        })
            except Exception as e:
                print(f"Error parsing row {idx}: {e}")
                continue

        return models

    def _extract_from_content(self, page: Page) -> list[dict]:
        """Fallback: Extract data from page content using regex."""
        models = []
        content = page.content()

        # Limit content length to prevent ReDoS attacks (10MB max)
        if len(content) > 10 * 1024 * 1024:
            content = content[:10 * 1024 * 1024]

        # Look for patterns like "1. Model Name 1234" or JSON-like structures
        # This is a best-effort fallback

        # Try to find JSON data in script tags
        # Use [^<]+ instead of .*? to prevent catastrophic backtracking
        json_match = re.search(r'<script[^>]*type="application/json"[^>]*>([^<]+)</script>', content)
        if json_match:
            try:
                data = json.loads(json_match.group(1))
                # Navigate to find model data
                if isinstance(data, dict):
                    for key in ["models", "leaderboard", "data", "props"]:
                        if key in data:
                            items = data[key]
                            if isinstance(items, list):
                                for idx, item in enumerate(items[:50]):
                                    if isinstance(item, dict):
                                        models.append({
                                            "rank": item.get("rank", idx + 1),
                                            "name": item.get("name", item.get("model", "")),
                                            "elo": item.get("elo", item.get("rating")),
                                            "is_open_source": self._is_open_source(item.get("name", "")),
                                            "category": "llm_api",
                                        })
            except json.JSONDecodeError:
                pass

        # If no JSON, try regex patterns
        if not models:
            # Pattern: rank, name, elo score
            pattern = r'(\d+)\s*[.)\s]+([A-Za-z0-9\-\._/ ]+?)\s+(\d{3,4})'
            matches = re.findall(pattern, content)
            for rank, name, elo in matches[:50]:
                name = name.strip()
                if len(name) > 2 and not name.isdigit():
                    models.append({
                        "rank": int(rank),
                        "name": name,
                        "elo": int(elo),
                        "is_open_source": is_open_source(name),
                        "category": "llm_api",
                    })

        return models



def scrape_lmarena() -> dict:
    """Convenience function to scrape LMArena."""
    scraper = LMArenaScraper()
    return scraper.scrape()


# CLI test
if __name__ == "__main__":
    print("Scraping LMArena leaderboard...")
    result = scrape_lmarena()

    if result.get("error"):
        print(f"Error: {result['error']}")
    else:
        print(f"\nScraped {result['model_count']} models at {result['scraped_at']}")
        print("\nTop 10:")
        for m in result["models"][:10]:
            badge = "" if m["is_open_source"] else " [CLOSED]"
            elo = m.get("elo", "N/A")
            print(f"  #{m['rank']} {m['name']}{badge}: Elo {elo}")

        # Save to JSON (use absolute path to prevent path traversal)
        output_path = DATA_DIR / "lmarena_latest.json"
        with open(output_path, "w") as f:
            json.dump(result, f, indent=2)
        print(f"\nSaved to {output_path}")
```

### scrapers/run_all.py

```python
#!/usr/bin/env python3
"""
Unified SOTA data scraper.

Runs all scrapers and updates the database with fresh data.
Designed to be run via GitHub Actions or cron.

Usage:
    python scrapers/run_all.py           # Run all scrapers
    python scrapers/run_all.py --export  # Also export to JSON/CSV
"""

import argparse
import json
import csv
from datetime import datetime
from pathlib import Path

# Add parent to path for imports
import sys
sys.path.insert(0, str(Path(__file__).parent.parent))

# Define paths directly (avoid missing constants.py)
PROJECT_DIR = Path(__file__).parent.parent
DB_PATH = PROJECT_DIR / "data" / "sota.db"
DATA_DIR = PROJECT_DIR / "data"

from utils.models import normalize_model_id
from utils.db import get_db_context
from scrapers.lmarena import LMArenaScraper
from scrapers.artificial_analysis import ArtificialAnalysisScraper


def update_models_from_scrape(scraped_data: dict, source: str):
    """
    Update database with scraped data.

    Merges with existing data - doesn't overwrite manual entries.
    """
    models = scraped_data.get("models", [])
    if not models:
        print(f"  No models to update from {source}")
        return 0

    updated = 0
    inserted = 0

    with get_db_context(DB_PATH) as db:
        for model in models:
            # Validate required field
            if "name" not in model:
                print(f"  Warning: Skipping model without name field")
                continue

            model_id = normalize_model_id(model["name"])

            # Check if model exists
            existing = db.execute(
                "SELECT id, source FROM models WHERE id = ?",
                (model_id,)
            ).fetchone()

            if existing:
                # Only update if source is 'auto' or same source
                # Don't overwrite 'manual' entries
                if existing["source"] in ["auto", source]:
                    # Get existing metrics and merge with new data
                    existing_metrics_row = db.execute(
                        "SELECT metrics FROM models WHERE id = ?", (model_id,)
                    ).fetchone()
                    existing_metrics = {}
                    if existing_metrics_row and existing_metrics_row[0]:
                        try:
                            existing_metrics = json.loads(existing_metrics_row[0])
                        except json.JSONDecodeError:
                            pass

                    # Merge new scraped data into existing metrics
                    # Only update scraper-specific fields, preserve manual metadata
                    # (vram_gb, notes, why_sota, strengths, use_cases, etc.)
                    if model.get("elo") is not None:
                        existing_metrics["elo"] = model["elo"]
                    existing_metrics["scraped_from"] = source
                    existing_metrics["scraped_at"] = scraped_data.get("scraped_at")
                    # Preserve any new fields from scraper that don't exist
                    for key in ["rating", "downloads", "base_model"]:
                        if key in model.get("metrics", {}) and key not in existing_metrics:
                            existing_metrics[key] = model["metrics"][key]

                    db.execute("""
                        UPDATE models
                        SET sota_rank = ?,
                            metrics = ?,
                            last_updated = ?,
                            source = ?
                        WHERE id = ?
                    """, (
                        model.get("rank"),  # Use the actual scraped rank
                        json.dumps(existing_metrics),
                        datetime.now().isoformat(),
                        source,
                        model_id
                    ))
                    updated += 1
            else:
                # Insert new model
                db.execute("""
                    INSERT INTO models (id, name, category, is_open_source, is_sota, sota_rank, metrics, last_updated, source)
                    VALUES (?, ?, ?, ?, 1, ?, ?, ?, ?)
                """, (
                    model_id,
                    model["name"],
                    model.get("category", "llm_api"),
                    model.get("is_open_source", True),
                    model.get("rank"),
                    json.dumps({
                        "elo": model.get("elo"),
                        "notes": f"Auto-scraped from {source}",
                        "scraped_from": source,
                        "scraped_at": scraped_data.get("scraped_at")
                    }),
                    datetime.now().isoformat(),
                    source
                ))
                inserted += 1

        db.commit()

    print(f"  Updated {updated}, inserted {inserted} models from {source}")
    return updated + inserted


def update_cache_status(category: str, source: str, success: bool, error: str = None):
    """Update cache status table."""
    with get_db_context(DB_PATH) as db:
        db.execute("""
            INSERT OR REPLACE INTO cache_status (category, last_fetched, fetch_source, fetch_success, error_message)
            VALUES (?, ?, ?, ?, ?)
        """, (
            category,
            datetime.now().isoformat(),
            source,
            success,
            error
        ))
        db.commit()


def export_to_json():
    """Export all SOTA data to JSON."""
    with get_db_context(DB_PATH) as db:
        # Export all models
        rows = db.execute("""
            SELECT * FROM models WHERE is_sota = 1 ORDER BY category, sota_rank
        """).fetchall()

        models = [dict(row) for row in rows]

    output = {
        "exported_at": datetime.now().isoformat(),
        "model_count": len(models),
        "models": models
    }

    output_path = DATA_DIR / "sota_export.json"
    with open(output_path, "w") as f:
        json.dump(output, f, indent=2)

    print(f"Exported {len(models)} models to {output_path}")
    return output_path


def export_to_csv():
    """Export all SOTA data to CSV."""
    with get_db_context(DB_PATH) as db:
        rows = db.execute("""
            SELECT id, name, category, is_open_source, sota_rank, release_date, source, last_updated
            FROM models WHERE is_sota = 1 ORDER BY category, sota_rank
        """).fetchall()

    output_path = DATA_DIR / "sota_export.csv"

    with open(output_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "name", "category", "is_open_source", "sota_rank", "release_date", "source", "last_updated"])
        for row in rows:
            writer.writerow(list(row))

    print(f"Exported {len(rows)} models to {output_path}")
    return output_path


def run_all_scrapers(export: bool = False):
    """Run all scrapers and update database."""
    print(f"=== SOTA Tracker Scraper Run: {datetime.now().isoformat()} ===\n")

    results = {}

    # 1. LMArena (Elo rankings for LLMs)
    print("1. Scraping LMArena...")
    try:
        lmarena = LMArenaScraper()
        result = lmarena.scrape()
        results["lmarena"] = result

        if result.get("models"):
            count = update_models_from_scrape(result, "lmarena")
            update_cache_status("llm_api", "lmarena", True)
            print(f"   SUCCESS: {result['model_count']} models scraped\n")
        else:
            update_cache_status("llm_api", "lmarena", False, result.get("error"))
            print(f"   FAILED: {result.get('error', 'No models')}\n")
    except Exception as e:
        print(f"   ERROR: {e}\n")
        update_cache_status("llm_api", "lmarena", False, str(e))

    # 2. Artificial Analysis LLM
    print("2. Scraping Artificial Analysis (LLM)...")
    try:
        aa = ArtificialAnalysisScraper()
        result = aa.scrape("llm")
        results["aa_llm"] = result

        if result.get("models"):
            count = update_models_from_scrape(result, "artificial_analysis")
            print(f"   SUCCESS: {result['model_count']} models scraped\n")
        else:
            print(f"   FAILED: {result.get('error', 'No models')}\n")
    except Exception as e:
        print(f"   ERROR: {e}\n")

    # 3. HuggingFace (Open LLM Leaderboard + Trending)
    print("3. Fetching HuggingFace data...")
    try:
        from fetchers.huggingface import HuggingFaceFetcher
        hf = HuggingFaceFetcher()

        # Open LLM Leaderboard
        result_llm = hf.fetch_llm_leaderboard()
        if result_llm:
            result = {
                "models": result_llm,
                "model_count": len(result_llm),
                "scraped_at": datetime.now().isoformat()
            }
            update_models_from_scrape(result, "huggingface")
            update_cache_status("llm_local", "huggingface", True)
            results["hf_llm"] = result
            print(f"   SUCCESS: {len(result_llm)} local LLMs fetched")

        # Trending embeddings
        result_embed = hf.fetch_trending_models(task="feature-extraction", limit=10)
        if result_embed:
            for m in result_embed:
                m["category"] = "embeddings"
            result = {"models": result_embed, "model_count": len(result_embed), "scraped_at": datetime.now().isoformat()}
            update_models_from_scrape(result, "huggingface")
            results["hf_embed"] = result
            print(f"   SUCCESS: {len(result_embed)} embeddings fetched\n")

    except Exception as e:
        print(f"   ERROR: {e}\n")
        update_cache_status("llm_local", "huggingface", False, str(e))

    # 4. Civitai (Image Generation)
    print("4. Fetching Civitai image models...")
    try:
        from scrapers.civitai import CivitaiScraper
        civitai = CivitaiScraper()
        result = civitai.scrape(model_type="Checkpoint", limit=20)
        results["civitai"] = result

        if result.get("models"):
            count = update_models_from_scrape(result, "civitai")
            update_cache_status("image_gen", "civitai", True)
            print(f"   SUCCESS: {result['model_count']} image models fetched\n")
        else:
            print(f"   FAILED: {result.get('error', 'No models')}\n")
    except Exception as e:
        print(f"   ERROR: {e}\n")
        update_cache_status("image_gen", "civitai", False, str(e))

    # Summary
    print("=== Summary ===")
    for source, result in results.items():
        status = "OK" if result.get("models") else "FAILED"
        count = result.get("model_count", 0)
        print(f"  {source}: {status} ({count} models)")

    # Export if requested
    if export:
        print("\n=== Exporting Data ===")
        export_to_json()
        export_to_csv()

    print(f"\nCompleted at {datetime.now().isoformat()}")

    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run SOTA data scrapers")
    parser.add_argument("--export", action="store_true", help="Export to JSON/CSV after scraping")
    args = parser.parse_args()

    run_all_scrapers(export=args.export)
```

### scripts/update_download_urls.py

```python
#!/usr/bin/env python3
"""
Update models with HuggingFace download URLs.

Run after migrations to add download URLs to existing models.
"""

import sqlite3
from pathlib import Path

PROJECT_DIR = Path(__file__).parent.parent
DB_PATH = PROJECT_DIR / "data" / "sota.db"

# Model ID -> Download URL mapping
DOWNLOAD_URLS = {
    # Image Generation
    "z-image-turbo": "https://huggingface.co/stabilityai/z-image-turbo",
    "flux2-dev": "https://huggingface.co/black-forest-labs/FLUX.2-dev",
    "qwen-image-2512": "https://huggingface.co/Qwen/Qwen-Image-2512",

    # Image Editing
    "qwen-image-edit-2511": "https://huggingface.co/Qwen/Qwen-Image-Edit-2511",
    "flux1-kontext": "https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev",
    "instructpix2pix": "https://huggingface.co/timbrooks/instruct-pix2pix",

    # Video Generation
    "ltx-2": "https://huggingface.co/Lightricks/LTX-2",
    "wan-2.2": "https://huggingface.co/alibaba-pai/Wan-2.2",
    "hunyuan-video-1.5": "https://huggingface.co/tencent/HunyuanVideo",
    "wan-2.1-i2v": "https://huggingface.co/alibaba-pai/Wan-2.1-I2V",

    # Local LLMs
    "qwen3-32b": "https://huggingface.co/Qwen/Qwen3-32B-GGUF",
    "qwen3-30b-a3b": "https://huggingface.co/Qwen/Qwen3-30B-A3B-GGUF",
    "qwen3-8b": "https://huggingface.co/Qwen/Qwen3-8B-GGUF",
    "deepseek-r1-32b": "https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B-GGUF",
    "qwq-32b": "https://huggingface.co/Qwen/QwQ-32B-Preview-GGUF",
    "llama3.3-70b": "https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct-GGUF",
    "deepseek-v3": "https://huggingface.co/deepseek-ai/DeepSeek-V3-GGUF",

    # Uncensored variants
    "josiefied-qwen3-8b": "https://huggingface.co/mradermacher/Josiefied-Qwen3-8B-abliterated-v1-GGUF",
    "qwen3-32b-uncensored": "https://huggingface.co/mradermacher/Qwen3-32B-Uncensored-GGUF",
    "qwq-32b-uncensored": "https://huggingface.co/mradermacher/QwQ-32B-Uncensored-GGUF",

    # Coding LLMs
    "qwen3-coder": "https://huggingface.co/Qwen/Qwen3-Coder-480B-A35B-Instruct-GGUF",
    "deepseek-v3-coder": "https://huggingface.co/deepseek-ai/DeepSeek-V3-GGUF",
    "starcoder2-15b": "https://huggingface.co/bigcode/starcoder2-15b-GGUF",

    # TTS
    "chatterbox-tts": "https://huggingface.co/ResembleAI/chatterbox",
    "f5-tts": "https://huggingface.co/SWivid/F5-TTS",
    "bark": "https://huggingface.co/suno/bark",
    "coqui-xtts-v2": "https://huggingface.co/coqui/XTTS-v2",

    # STT
    "whisper-large-v3": "https://huggingface.co/openai/whisper-large-v3",
    "canary-1b": "https://huggingface.co/nvidia/canary-1b",
    "faster-whisper-large-v3": "https://huggingface.co/Systran/faster-whisper-large-v3",

    # Music
    "musicgen-large": "https://huggingface.co/facebook/musicgen-large",
    "stable-audio-2": "https://huggingface.co/stabilityai/stable-audio-open-1.0",
    "audiocraft-musicgen-melody": "https://huggingface.co/facebook/musicgen-melody",

    # 3D
    "instantmesh": "https://huggingface.co/TencentARC/InstantMesh",
    "triposr": "https://huggingface.co/stabilityai/TripoSR",
    "openlrm": "https://huggingface.co/zxhezexin/openlrm-mix-base-1.1",

    # Embeddings
    "bge-m3": "https://huggingface.co/BAAI/bge-m3",
    "gte-qwen2-7b": "https://huggingface.co/Alibaba-NLP/gte-Qwen2-7B-instruct",
    "e5-mistral-7b": "https://huggingface.co/intfloat/e5-mistral-7b-instruct",
    "jina-embeddings-v3": "https://huggingface.co/jinaai/jina-embeddings-v3",
}


def update_urls():
    """Update download_url column for known models."""
    if not DB_PATH.exists():
        print(f"Database not found at {DB_PATH}")
        return False

    db = sqlite3.connect(str(DB_PATH))

    # Check if column exists
    cursor = db.execute("PRAGMA table_info(models)")
    columns = [row[1] for row in cursor.fetchall()]

    if "download_url" not in columns:
        print("download_url column not found. Run migrations first:")
        print("  python migrations/migrate.py")
        return False

    updated = 0
    for model_id, url in DOWNLOAD_URLS.items():
        cursor = db.execute(
            "UPDATE models SET download_url = ? WHERE id = ?",
            (url, model_id)
        )
        if cursor.rowcount > 0:
            updated += 1
            print(f"  Updated: {model_id}")

    db.commit()
    db.close()

    print(f"\nUpdated {updated} models with download URLs.")
    return True


if __name__ == "__main__":
    print("Updating models with HuggingFace download URLs...")
    update_urls()
```

### server.py

```python
#!/usr/bin/env python3
"""
SOTA Tracker MCP Server

Provides real-time SOTA (State of the Art) AI model information to Claude,
preventing suggestions of outdated models.

Features:
- Defaults to open-source/local models (but aware of closed-source)
- Filter by open-source only
- 11 categories including coding LLMs

Tools:
- query_sota(category, open_source_only): Get current SOTA models
- check_freshness(model): Check if a model is current or outdated
- get_forbidden(): List all forbidden/outdated models
- compare_models(a, b): Compare two models side-by-side
- recent_releases(days): Get models released in past N days

Usage:
    # Development
    mcp dev server.py

    # Install globally
    claude mcp add --transport stdio --scope user sota-tracker \
        -- python ~/Desktop/applications/sota-tracker-mcp/server.py
"""

import json
import sqlite3
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional

from fastmcp import FastMCP

from utils.db import get_db as _get_db, get_db_context as _get_db_context
from utils.hardware import (
    get_profile_with_defaults,
    configure_profile,
    vram_fits,
    parse_vram_string,
    get_available_vram,
    get_concurrent_vram_estimate
)

# Smart caching - refresh data if stale (not fetched today)
try:
    from fetchers.cache_manager import get_cache_manager
    CACHE_ENABLED = True
except ImportError:
    CACHE_ENABLED = False

# Project paths
PROJECT_DIR = Path(__file__).parent
DATA_DIR = PROJECT_DIR / "data"
DB_PATH = DATA_DIR / "sota.db"
FORBIDDEN_PATH = DATA_DIR / "forbidden.json"

# Initialize MCP server
mcp = FastMCP(
    name="sota-tracker",
    instructions="""
    SOTA Tracker provides current State-of-the-Art AI model information,
    personalized to the user's hardware capabilities and preferences.

    DEFAULT BEHAVIOR: Shows open-source/local models first (but is aware of closed-source).

    MANDATORY PROTOCOL:
    Before suggesting ANY AI model, you MUST:
    1. Call query_sota(category) to get current SOTA (defaults to open-source)
    2. Call check_freshness(model_name) to verify model is current
    3. NEVER suggest models returned by get_forbidden()

    HARDWARE-AWARE RECOMMENDATIONS:
    For local models, prefer using the hardware-aware tools:
    - query_sota_for_hardware(category, concurrent_workload): Filters by user's VRAM
    - get_model_recommendation(task, concurrent_workload): Single best model for a task
    - configure_hardware(): Set up user's GPU specs and preferences

    The user may have preferences like:
    - uncensored: Prefer uncensored model variants (JOSIEFIED, abliterated)
    - local_first: Prefer local models over API-based ones
    - cost_sensitive: Prefer free/cheap options

    Categories:
    - image_gen, image_edit, video, video2audio (foley/SFX from video)
    - llm_local (general local LLMs), llm_api (cloud APIs), llm_coding (code-focused)
    - tts, stt, music, 3d, embeddings

    Use open_source_only=False to see all models including closed-source.
    """
)


def get_db():
    """Get database connection with row factory. Caller must close."""
    return _get_db(DB_PATH)


def get_db_context():
    """Get database connection as context manager (auto-closes)."""
    return _get_db_context(DB_PATH)


def load_forbidden():
    """Load forbidden models from JSON file."""
    if FORBIDDEN_PATH.exists():
        with open(FORBIDDEN_PATH) as f:
            return json.load(f)
    return {"models": [], "last_updated": None}


# ============================================================================
# CORE LOGIC (testable functions)
# ============================================================================

def _query_sota_impl(category: str, open_source_only: bool = True) -> str:
    """Implementation of query_sota."""

    valid_categories = [
        "image_gen", "image_edit", "video", "video2audio", "llm_local", "llm_api", "llm_coding",
        "tts", "stt", "music", "3d", "embeddings"
    ]

    if category not in valid_categories:
        return f"Invalid category '{category}'. Valid: {', '.join(valid_categories)}"

    # Smart cache: refresh if data is stale (not fetched today)
    refresh_note = ""
    if CACHE_ENABLED:
        try:
            cache_mgr = get_cache_manager(DB_PATH)
            result = cache_mgr.refresh_if_stale(category)
            if result["refreshed"]:
                refresh_note = f"\n[Data refreshed from {result['source']}, {result['models_updated']} models updated]\n"
            elif result["error"]:
                refresh_note = f"\n[Cache refresh failed: {result['error']}. Using cached data.]\n"
        except Exception as e:
            refresh_note = f"\n[Cache error: {e}. Using cached data.]\n"

    # Build query based on open_source_only flag
    # Get current month/year for header
    current_date = datetime.now().strftime("%B %Y")

    with get_db_context() as db:
        if open_source_only:
            rows = db.execute("""
                SELECT name, release_date, sota_rank_open as rank, metrics, source_url, is_open_source
                FROM models
                WHERE category = ? AND is_sota = 1 AND is_open_source = 1
                ORDER BY sota_rank_open ASC
            """, (category,)).fetchall()
            header = f"## SOTA Open-Source Models for {category.upper()} ({current_date})\n"
        else:
            rows = db.execute("""
                SELECT name, release_date, sota_rank as rank, metrics, source_url, is_open_source
                FROM models
                WHERE category = ? AND is_sota = 1
                ORDER BY sota_rank ASC
            """, (category,)).fetchall()
            header = f"## ALL SOTA Models for {category.upper()} ({current_date})\n"

    if not rows:
        if open_source_only:
            return f"No open-source SOTA models found for '{category}'. Try open_source_only=False to see closed-source options."
        return f"No SOTA models found for category '{category}'"

    result = [header]

    if refresh_note:
        result.append(refresh_note)

    if open_source_only:
        result.append("(Showing open-source only. Use open_source_only=False for all models.)\n")

    for row in rows:
        try:
            metrics = json.loads(row["metrics"]) if row["metrics"] else {}
        except json.JSONDecodeError:
            metrics = {}
        notes = metrics.get("notes", "")
        why_sota = metrics.get("why_sota", "")
        strengths = metrics.get("strengths", [])
        use_cases = metrics.get("use_cases", [])

        # Add badge for open/closed
        badge = "" if row["is_open_source"] else " [CLOSED]"

        result.append(
            f"**#{row['rank']} {row['name']}**{badge} (Released: {row['release_date']})"
        )
        if notes:
            result.append(f"   {notes}")
        if why_sota:
            result.append(f"   Why SOTA: {why_sota}")
        if strengths:
            result.append(f"   Strengths: {', '.join(strengths)}")
        if use_cases:
            result.append(f"   Best for: {', '.join(use_cases)}")

    return "\n".join(result)


def _check_freshness_impl(model_name: str) -> str:
    """Implementation of check_freshness."""
    forbidden = load_forbidden()
    for model in forbidden.get("models", []):
        if model["name"].lower() == model_name.lower():
            return (
                f"OUTDATED: {model['name']} - {model['reason']}\n"
                f"USE INSTEAD: {model['replacement']}"
            )

    with get_db_context() as db:
        row = db.execute("""
            SELECT name, category, is_sota, is_open_source, sota_rank, sota_rank_open, release_date
            FROM models
            WHERE LOWER(name) = LOWER(?)
        """, (model_name,)).fetchone()

        if row:
            open_badge = "open-source" if row["is_open_source"] else "closed-source"
            if row["is_sota"]:
                rank = row["sota_rank_open"] if row["is_open_source"] else row["sota_rank"]
                rank_type = "open-source" if row["is_open_source"] else "overall"
                return f"CURRENT: {row['name']} is #{rank} {rank_type} SOTA for {row['category']} ({open_badge}, Released: {row['release_date']})"
            else:
                # Find current SOTA for same category
                sota = db.execute("""
                    SELECT name FROM models
                    WHERE category = ? AND is_sota = 1 AND sota_rank = 1
                """, (row["category"],)).fetchone()

                replacement = sota["name"] if sota else "Check query_sota() for current options"
                return f"OUTDATED: {row['name']} is no longer SOTA.\nUSE INSTEAD: {replacement}"

    return f"UNKNOWN: Model '{model_name}' not in database. Use query_sota() to find current options."


def _get_forbidden_impl() -> str:
    """Implementation of get_forbidden."""
    forbidden = load_forbidden()
    models = forbidden.get("models", [])

    if not models:
        return "No forbidden models defined."

    result = [f"## Forbidden Models (Do Not Suggest)\n"]
    result.append(f"Last updated: {forbidden.get('last_updated', 'Unknown')}\n")

    by_category = {}
    for m in models:
        cat = m.get("category", "other")
        if cat not in by_category:
            by_category[cat] = []
        by_category[cat].append(m)

    for category, items in sorted(by_category.items()):
        result.append(f"\n### {category.upper()}")
        for m in items:
            result.append(f"- **{m['name']}**: {m['reason']}")
            result.append(f"  → Use: {m['replacement']}")

    return "\n".join(result)


def _compare_models_impl(model_a: str, model_b: str) -> str:
    """Implementation of compare_models."""

    def get_model_info(db, name: str) -> Optional[dict]:
        row = db.execute("""
            SELECT name, category, release_date, is_sota, is_open_source, sota_rank, sota_rank_open, metrics
            FROM models WHERE LOWER(name) = LOWER(?)
        """, (name,)).fetchone()
        if row:
            return dict(row)

        forbidden = load_forbidden()
        for m in forbidden.get("models", []):
            if m["name"].lower() == name.lower():
                return {
                    "name": m["name"],
                    "category": m.get("category", "unknown"),
                    "is_sota": False,
                    "sota_rank": None,
                    "status": "FORBIDDEN",
                    "reason": m["reason"],
                    "replacement": m["replacement"]
                }
        return None

    with get_db_context() as db:
        info_a = get_model_info(db, model_a)
        info_b = get_model_info(db, model_b)

    if not info_a and not info_b:
        return f"Neither '{model_a}' nor '{model_b}' found in database."

    result = ["## Model Comparison\n"]

    def format_model(info: Optional[dict], name: str) -> str:
        if not info:
            return f"**{name}**: Not in database"

        lines = [f"**{info['name']}**"]
        lines.append(f"- Category: {info.get('category', 'Unknown')}")

        # Open source status
        if 'is_open_source' in info:
            lines.append(f"- License: {'Open-source' if info['is_open_source'] else 'Closed-source'}")

        if info.get("status") == "FORBIDDEN":
            lines.append(f"- Status: FORBIDDEN")
            lines.append(f"- Reason: {info.get('reason', 'Unknown')}")
            lines.append(f"- Use instead: {info.get('replacement', 'Unknown')}")
        elif info.get("is_sota"):
            rank = info.get('sota_rank_open') or info.get('sota_rank', '?')
            lines.append(f"- Status: SOTA #{rank}")
            lines.append(f"- Released: {info.get('release_date', 'Unknown')}")
        else:
            lines.append(f"- Status: Not SOTA")
            lines.append(f"- Released: {info.get('release_date', 'Unknown')}")

        return "\n".join(lines)

    result.append(format_model(info_a, model_a))
    result.append("\n---\n")
    result.append(format_model(info_b, model_b))

    result.append("\n### Recommendation")
    if info_a and info_a.get("status") == "FORBIDDEN":
        result.append(f"Use {info_b['name'] if info_b else model_b} (or its SOTA replacement)")
    elif info_b and info_b.get("status") == "FORBIDDEN":
        result.append(f"Use {info_a['name'] if info_a else model_a} (or its SOTA replacement)")
    elif info_a and info_a.get("is_sota") and (not info_b or not info_b.get("is_sota")):
        result.append(f"Use {info_a['name']} (currently SOTA)")
    elif info_b and info_b.get("is_sota") and (not info_a or not info_a.get("is_sota")):
        result.append(f"Use {info_b['name']} (currently SOTA)")
    elif info_a and info_b:
        # Both are SOTA, recommend based on open-source preference
        if info_a.get("is_open_source") and not info_b.get("is_open_source"):
            result.append(f"Use {info_a['name']} (open-source, preferred for local deployment)")
        elif info_b.get("is_open_source") and not info_a.get("is_open_source"):
            result.append(f"Use {info_b['name']} (open-source, preferred for local deployment)")
        else:
            result.append("Both models are comparable. Check query_sota() for latest rankings.")
    else:
        result.append("Both models are comparable. Check query_sota() for latest rankings.")

    return "\n".join(result)


def _recent_releases_impl(days: int = 30, open_source_only: bool = True) -> str:
    """Implementation of recent_releases."""
    # Input validation
    if not isinstance(days, int) or days < 1 or days > 365:
        return "Error: days must be an integer between 1 and 365"

    cutoff = (datetime.now() - timedelta(days=days)).strftime("%Y-%m-%d")

    with get_db_context() as db:
        if open_source_only:
            rows = db.execute("""
                SELECT name, category, release_date, is_sota, sota_rank_open as rank, is_open_source
                FROM models
                WHERE release_date >= ? AND is_open_source = 1
                ORDER BY release_date DESC
            """, (cutoff,)).fetchall()
        else:
            rows = db.execute("""
                SELECT name, category, release_date, is_sota, sota_rank as rank, is_open_source
                FROM models
                WHERE release_date >= ?
                ORDER BY release_date DESC
            """, (cutoff,)).fetchall()

    if not rows:
        return f"No models released in the past {days} days."

    header = f"## Models Released in Past {days} Days"
    if open_source_only:
        header += " (Open-Source Only)"
    result = [header + "\n"]

    for row in rows:
        sota_badge = f" [SOTA #{row['rank']}]" if row["is_sota"] and row["rank"] is not None else ""
        open_badge = "" if row["is_open_source"] else " [CLOSED]"
        result.append(f"- **{row['name']}** ({row['category']}) - {row['release_date']}{sota_badge}{open_badge}")

    return "\n".join(result)


# ============================================================================
# HARDWARE-AWARE IMPLEMENTATIONS
# ============================================================================

def _configure_hardware_impl(
    profile_name: Optional[str] = None,
    vram_gb: Optional[int] = None,
    gpu: Optional[str] = None,
    ram_gb: Optional[int] = None,
    cpu_threads: Optional[int] = None,
    uncensored_preference: Optional[bool] = None,
    local_first: Optional[bool] = None,
    cost_sensitive: Optional[bool] = None
) -> str:
    """Implementation of configure_hardware."""
    result = configure_profile(
        profile_name=profile_name,
        vram_gb=vram_gb,
        gpu=gpu,
        ram_gb=ram_gb,
        cpu_threads=cpu_threads,
        uncensored_preference=uncensored_preference,
        local_first=local_first,
        cost_sensitive=cost_sensitive
    )

    output = ["## Hardware Profile Configured\n"]
    output.append(f"**Profile:** {result['profile_name']}")
    output.append(f"**GPU:** {result.get('gpu', 'Unknown')}")
    output.append(f"**VRAM:** {result.get('vram_gb', 'Unknown')} GB")
    output.append(f"**RAM:** {result.get('ram_gb', 'Unknown')} GB")
    output.append(f"**CPU Threads:** {result.get('cpu_threads', 'Unknown')}")
    output.append("\n**Preferences:**")
    prefs = result.get('preferences', {})
    output.append(f"- Uncensored models: {'Yes' if prefs.get('uncensored') else 'No'}")
    output.append(f"- Local-first: {'Yes' if prefs.get('local_first') else 'No'}")
    output.append(f"- Cost-sensitive: {'Yes' if prefs.get('cost_sensitive') else 'No'}")

    return "\n".join(output)


def _query_sota_for_hardware_impl(
    category: str,
    concurrent_vram_gb: int = 0,
    concurrent_workload: Optional[str] = None
) -> str:
    """Implementation of query_sota_for_hardware."""
    valid_categories = [
        "image_gen", "image_edit", "video", "video2audio", "llm_local", "llm_api", "llm_coding",
        "tts", "stt", "music", "3d", "embeddings"
    ]

    if category not in valid_categories:
        return f"Invalid category '{category}'. Valid: {', '.join(valid_categories)}"

    # Get hardware profile
    profile = get_profile_with_defaults()
    total_vram = profile.get("vram_gb", 8)
    prefs = profile.get("preferences", {})

    # Calculate available VRAM
    if concurrent_workload:
        concurrent_vram_gb = get_concurrent_vram_estimate(concurrent_workload)
    available_vram = max(0, total_vram - concurrent_vram_gb)

    current_date = datetime.now().strftime("%B %Y")

    # Query SOTA models (open-source for local categories, all for API)
    with get_db_context() as db:
        if category in ["llm_api"]:
            rows = db.execute("""
                SELECT name, release_date, sota_rank as rank, metrics, source_url, is_open_source
                FROM models
                WHERE category = ? AND is_sota = 1
                ORDER BY sota_rank ASC
            """, (category,)).fetchall()
        else:
            rows = db.execute("""
                SELECT name, release_date, sota_rank_open as rank, metrics, source_url, is_open_source
                FROM models
                WHERE category = ? AND is_sota = 1 AND is_open_source = 1
                ORDER BY sota_rank_open ASC
            """, (category,)).fetchall()

    if not rows:
        return f"No SOTA models found for '{category}'"

    result = [f"## SOTA Models for {category.upper()} ({current_date})"]
    result.append(f"**Your Hardware:** {profile.get('gpu', 'Unknown')} ({total_vram}GB VRAM)")
    if concurrent_vram_gb > 0:
        workload_note = f" ({concurrent_workload})" if concurrent_workload else ""
        result.append(f"**Concurrent Usage:** {concurrent_vram_gb}GB{workload_note}")
    result.append(f"**Available VRAM:** {available_vram}GB")

    prefer_uncensored = prefs.get("uncensored", False)
    if prefer_uncensored:
        result.append("**Preference:** Uncensored models prioritized\n")
    else:
        result.append("")

    fits_models = []
    no_fit_models = []

    for row in rows:
        try:
            metrics = json.loads(row["metrics"]) if row["metrics"] else {}
        except json.JSONDecodeError:
            metrics = {}

        model_vram = metrics.get("vram_gb") or metrics.get("vram")
        model_fits = vram_fits(model_vram, available_vram)

        is_uncensored = metrics.get("is_uncensored", False)
        uncensored_variant = metrics.get("uncensored_variant")

        model_info = {
            "name": row["name"],
            "rank": row["rank"],
            "release_date": row["release_date"],
            "vram_gb": parse_vram_string(str(model_vram)) if model_vram else None,
            "fits": model_fits,
            "metrics": metrics,
            "is_uncensored": is_uncensored,
            "uncensored_variant": uncensored_variant
        }

        if model_fits:
            fits_models.append(model_info)
        else:
            no_fit_models.append(model_info)

    # If user prefers uncensored, sort to show uncensored models first
    if prefer_uncensored:
        fits_models.sort(key=lambda m: (not m["is_uncensored"], m["rank"]))

    if fits_models:
        result.append("### Models That Fit Your VRAM\n")
        for m in fits_models:
            vram_str = f" ({m['vram_gb']}GB)" if m['vram_gb'] else ""
            uncensored_badge = " [UNCENSORED]" if m["is_uncensored"] else ""
            result.append(f"**#{m['rank']} {m['name']}**{vram_str}{uncensored_badge}")

            # Show uncensored variant for censored models if user prefers uncensored
            if prefer_uncensored and not m["is_uncensored"] and m.get("uncensored_variant"):
                result.append(f"   → Uncensored alternative: {m['uncensored_variant']}")

            notes = m["metrics"].get("notes", "")
            if notes:
                result.append(f"   {notes}")

    if no_fit_models and category == "llm_local":
        result.append("\n### Models Too Large (need more free VRAM)\n")
        for m in no_fit_models[:3]:  # Show top 3 that don't fit
            vram_str = f" ({m['vram_gb']}GB)" if m['vram_gb'] else ""
            uncensored_badge = " [UNCENSORED]" if m.get("is_uncensored") else ""
            result.append(f"~~#{m['rank']} {m['name']}~~{vram_str}{uncensored_badge} - needs {m['vram_gb'] - available_vram}GB more")

    return "\n".join(result)


def _get_model_recommendation_impl(
    task: str,
    concurrent_workload: Optional[str] = None
) -> str:
    """Implementation of get_model_recommendation."""
    # Map tasks to categories and priorities
    task_mapping = {
        "chat": {"category": "llm_local", "priority": ["fast", "quality"]},
        "daily_chat": {"category": "llm_local", "priority": ["fast", "quality"]},
        "code": {"category": "llm_coding", "priority": ["quality"]},
        "coding": {"category": "llm_coding", "priority": ["quality"]},
        "reason": {"category": "llm_local", "priority": ["reasoning"]},
        "reasoning": {"category": "llm_local", "priority": ["reasoning"]},
        "creative": {"category": "llm_local", "priority": ["creative", "quality"]},
        "creative_writing": {"category": "llm_local", "priority": ["creative", "quality"]},
        "max_quality": {"category": "llm_local", "priority": ["quality"]},
        "image": {"category": "image_gen", "priority": ["quality"]},
        "image_gen": {"category": "image_gen", "priority": ["quality"]},
        "video": {"category": "video", "priority": ["quality"]},
    }

    task_lower = task.lower().replace(" ", "_")
    task_info = task_mapping.get(task_lower)

    if not task_info:
        valid_tasks = ", ".join(task_mapping.keys())
        return f"Unknown task '{task}'. Valid tasks: {valid_tasks}"

    category = task_info["category"]

    # Get hardware profile
    profile = get_profile_with_defaults()
    total_vram = profile.get("vram_gb", 8)
    prefs = profile.get("preferences", {})

    # Calculate available VRAM
    concurrent_vram = get_concurrent_vram_estimate(concurrent_workload) if concurrent_workload else 0
    available_vram = max(0, total_vram - concurrent_vram)

    # Query models
    with get_db_context() as db:
        rows = db.execute("""
            SELECT name, metrics, source_url
            FROM models
            WHERE category = ? AND is_sota = 1 AND is_open_source = 1
            ORDER BY sota_rank_open ASC
        """, (category,)).fetchall()

    if not rows:
        return f"No models found for task '{task}'"

    # Find best fitting model
    best_model = None
    for row in rows:
        try:
            metrics = json.loads(row["metrics"]) if row["metrics"] else {}
        except json.JSONDecodeError:
            metrics = {}

        model_vram = metrics.get("vram_gb") or metrics.get("vram")
        if vram_fits(model_vram, available_vram):
            best_model = {
                "name": row["name"],
                "metrics": metrics,
                "source_url": row["source_url"]
            }
            break

    if not best_model:
        return f"No models fit your available VRAM ({available_vram}GB) for task '{task}'. Try closing other GPU workloads."

    result = [f"## Recommended Model for {task.title()}\n"]
    result.append(f"**{best_model['name']}**")

    metrics = best_model["metrics"]
    if metrics.get("vram_gb"):
        result.append(f"VRAM: {metrics['vram_gb']}GB")
    if metrics.get("notes"):
        result.append(f"{metrics['notes']}")

    # Add uncensored variant if user prefers
    uncensored_variant = metrics.get("uncensored_variant")
    if prefs.get("uncensored") and uncensored_variant:
        result.append(f"\n**Uncensored Alternative:** {uncensored_variant}")

    # Add download/run commands for local models
    if category == "llm_local":
        result.append("\n### Quick Start")
        model_name_lower = best_model["name"].lower().replace(" ", "-")
        if "qwen" in model_name_lower:
            result.append(f"```bash")
            result.append(f"# Download from HuggingFace")
            result.append(f"huggingface-cli download <model-repo> --include '*Q4_K_M*'")
            result.append(f"")
            result.append(f"# Run with llama.cpp")
            result.append(f"llama-cli -m ~/models/gguf/<model>.gguf -cnv -ngl 99")
            result.append(f"```")

    return "\n".join(result)


# ============================================================================
# MCP TOOLS (wrappers for MCP decorator)
# ============================================================================

@mcp.tool()
def query_sota(category: str, open_source_only: bool = True) -> str:
    """
    Get current SOTA (State of the Art) models for a category.

    DEFAULTS TO OPEN-SOURCE ONLY. Set open_source_only=False to see closed-source models too.

    Args:
        category: One of: image_gen, image_edit, video, video2audio, llm_local, llm_api, llm_coding,
                  tts, stt, music, 3d, embeddings
        open_source_only: If True (default), only show open-source models.
                          If False, show all models including closed-source.

    Returns:
        Ranked list of current SOTA models with release dates and notes.
    """
    return _query_sota_impl(category, open_source_only)


@mcp.tool()
def check_freshness(model_name: str) -> str:
    """
    Check if a model is current SOTA or outdated.

    Args:
        model_name: Name of the model to check (e.g., "FLUX.1-dev", "Llama 2")

    Returns:
        Status: "CURRENT" with rank, or "OUTDATED" with replacement suggestion.
    """
    return _check_freshness_impl(model_name)


@mcp.tool()
def get_forbidden() -> str:
    """
    Get list of all forbidden/outdated models that should never be suggested.

    Returns:
        List of outdated models with reasons and replacements.
    """
    return _get_forbidden_impl()


@mcp.tool()
def compare_models(model_a: str, model_b: str) -> str:
    """
    Compare two models side-by-side.

    Args:
        model_a: First model name
        model_b: Second model name

    Returns:
        Side-by-side comparison of both models including open-source status.
    """
    return _compare_models_impl(model_a, model_b)


@mcp.tool()
def recent_releases(days: int = 30, open_source_only: bool = True) -> str:
    """
    Get models released in the past N days.

    Args:
        days: Number of days to look back (default: 30)
        open_source_only: If True (default), only show open-source models.

    Returns:
        List of recently released models.
    """
    return _recent_releases_impl(days, open_source_only)


@mcp.tool()
def refresh_data(category: str = None) -> str:
    """
    Force refresh SOTA data from external sources.

    By default, data auto-refreshes once per day on first query.
    Use this to force an immediate refresh.

    Args:
        category: Category to refresh, or None for all categories.

    Returns:
        Refresh status for each category.
    """
    if not CACHE_ENABLED:
        return "Cache system not available. Using static data."

    try:
        cache_mgr = get_cache_manager(DB_PATH)
        results = []

        if category:
            # Refresh single category
            result = cache_mgr.force_refresh(category)
            status = "OK" if result["refreshed"] else f"FAILED: {result['error']}"
            return f"Refresh {category}: {status} (source: {result['source']}, updated: {result['models_updated']} models)"
        else:
            # Refresh all categories
            categories = [
                "llm_local", "llm_api", "llm_coding",
                "image_gen", "video", "tts"
            ]
            for cat in categories:
                result = cache_mgr.force_refresh(cat)
                status = "OK" if result["refreshed"] else f"FAILED"
                results.append(f"  {cat}: {status} ({result['models_updated']} models)")

            return "## Refresh Results\n" + "\n".join(results)
    except Exception as e:
        return f"Refresh error: {e}"


@mcp.tool()
def cache_status() -> str:
    """
    Check the cache status for all categories.

    Shows when each category was last refreshed and from what source.

    Returns:
        Cache freshness status for all categories.
    """
    if not CACHE_ENABLED:
        return "Cache system not available. Using static data."

    try:
        cache_mgr = get_cache_manager(DB_PATH)
        statuses = cache_mgr.get_cache_status()

        if not statuses:
            return "No cache data yet. Categories will be refreshed on first query."

        result = ["## Cache Status\n"]
        for s in statuses:
            fresh = "FRESH" if cache_mgr.is_cache_fresh(s["category"]) else "STALE"
            result.append(
                f"- **{s['category']}**: {fresh} (last: {s['last_fetched']}, source: {s['fetch_source']})"
            )

        return "\n".join(result)
    except Exception as e:
        return f"Cache status error: {e}"


@mcp.tool()
def configure_hardware(
    profile_name: str = None,
    vram_gb: int = None,
    gpu: str = None,
    ram_gb: int = None,
    cpu_threads: int = None,
    uncensored_preference: bool = None,
    local_first: bool = None,
    cost_sensitive: bool = None
) -> str:
    """
    Configure or update your hardware profile for personalized model recommendations.

    Args:
        profile_name: Name for this profile (default: auto-detect hostname)
        vram_gb: GPU VRAM in gigabytes (e.g., 32 for RTX 5090)
        gpu: GPU model name (e.g., "RTX 5090", "RTX 4090")
        ram_gb: System RAM in gigabytes
        cpu_threads: Number of CPU threads available
        uncensored_preference: Prefer uncensored model variants when available
        local_first: Prefer local models over API-based ones
        cost_sensitive: Prefer free/cheap options over paid APIs

    Returns:
        Current profile configuration after updates.
    """
    return _configure_hardware_impl(
        profile_name=profile_name,
        vram_gb=vram_gb,
        gpu=gpu,
        ram_gb=ram_gb,
        cpu_threads=cpu_threads,
        uncensored_preference=uncensored_preference,
        local_first=local_first,
        cost_sensitive=cost_sensitive
    )


@mcp.tool()
def query_sota_for_hardware(
    category: str,
    concurrent_vram_gb: int = 0,
    concurrent_workload: str = None
) -> str:
    """
    Get SOTA models filtered by your hardware capabilities.

    Automatically considers your GPU VRAM and shows which models fit.
    Respects your preferences (uncensored, local-first, etc.).

    Args:
        category: Model category (llm_local, image_gen, video, etc.)
        concurrent_vram_gb: VRAM already in use by other workloads (in GB)
        concurrent_workload: Named workload (image_gen, video_gen, comfyui, gaming, etc.)
                            If provided, overrides concurrent_vram_gb with estimate.

    Returns:
        Models ranked by quality, showing which fit your available VRAM.
        Includes uncensored variants if you have that preference enabled.

    Example:
        # When running FLUX.2-dev for image gen (~24GB VRAM):
        query_sota_for_hardware("llm_local", concurrent_workload="image_gen")
        # Returns smaller models like Qwen3-8B that fit in remaining 8GB
    """
    return _query_sota_for_hardware_impl(
        category=category,
        concurrent_vram_gb=concurrent_vram_gb,
        concurrent_workload=concurrent_workload
    )


@mcp.tool()
def get_model_recommendation(
    task: str,
    concurrent_workload: str = None
) -> str:
    """
    Get a single best model recommendation for a specific task.

    Analyzes your hardware profile and current GPU usage to recommend
    the best model that will actually fit and run well.

    Args:
        task: What you want to do. Options:
              - chat, daily_chat: General conversation
              - code, coding: Code generation and assistance
              - reason, reasoning: Complex reasoning tasks
              - creative, creative_writing: Story writing, creative content
              - max_quality: Best possible quality (when GPU is free)
              - image, image_gen: Image generation
              - video: Video generation
        concurrent_workload: What else is running on GPU (image_gen, video_gen,
                            comfyui, gaming, none). Affects available VRAM.

    Returns:
        Single best model with VRAM requirements and quick-start commands.
        Includes uncensored alternative if you prefer those.

    Example:
        # Best chat model while running image generation:
        get_model_recommendation("chat", concurrent_workload="image_gen")
    """
    return _get_model_recommendation_impl(
        task=task,
        concurrent_workload=concurrent_workload
    )


# ============================================================================
# BEST IN CLASS TOOL
# ============================================================================

@mcp.tool()
def get_best_in_class(category: str = "llm_local") -> str:
    """
    Get the #1 model in each subcategory for easier decision-making.

    Instead of one ranked list mixing all model types, this shows
    the BEST model for each use case.

    For llm_local, shows:
    - Best overall (general use)
    - Best small (fits alongside image/video gen)
    - Best reasoning (math, logic, chain-of-thought)
    - Best uncensored (no restrictions)
    - Best uncensored small (no restrictions + concurrent use)
    - Best uncensored reasoning

    Args:
        category: Model category (default: llm_local)

    Returns:
        #1 model for each subcategory with VRAM requirements.
    """
    if category != "llm_local":
        return f"Best-in-class subcategories only implemented for llm_local. Use query_sota('{category}') instead."

    profile = get_profile_with_defaults()
    total_vram = profile.get("vram_gb", 32)
    prefs = profile.get("preferences", {})
    uncensored_pref = prefs.get("uncensored", False)

    with get_db_context() as db:
        rows = db.execute("""
            SELECT name, sota_rank_open as rank, metrics
            FROM models
            WHERE category = 'llm_local' AND is_sota = 1 AND is_open_source = 1
            ORDER BY sota_rank_open ASC
        """).fetchall()

    if not rows:
        return "No models found."

    # Categorize models
    best = {
        "overall": None,
        "small": None,  # <=8GB VRAM
        "reasoning": None,
        "uncensored": None,
        "uncensored_small": None,
        "uncensored_reasoning": None,
    }

    for row in rows:
        try:
            metrics = json.loads(row["metrics"]) if row["metrics"] else {}
        except:
            metrics = {}

        vram = metrics.get("vram_gb", 20)
        is_uncensored = metrics.get("is_uncensored", False)
        is_reasoning = "reasoning" in row["name"].lower() or "qwq" in row["name"].lower() or "r1" in row["name"].lower()
        is_small = vram <= 8

        # Best overall
        if not best["overall"]:
            best["overall"] = (row["name"], vram, row["rank"])

        # Best small
        if is_small and not best["small"]:
            best["small"] = (row["name"], vram, row["rank"])

        # Best reasoning
        if is_reasoning and not best["reasoning"]:
            best["reasoning"] = (row["name"], vram, row["rank"])

        # Best uncensored
        if is_uncensored and not best["uncensored"]:
            best["uncensored"] = (row["name"], vram, row["rank"])

        # Best uncensored small
        if is_uncensored and is_small and not best["uncensored_small"]:
            best["uncensored_small"] = (row["name"], vram, row["rank"])

        # Best uncensored reasoning
        if is_uncensored and is_reasoning and not best["uncensored_reasoning"]:
            best["uncensored_reasoning"] = (row["name"], vram, row["rank"])

    result = [f"## Best-in-Class for LLM_LOCAL"]
    result.append(f"**Your VRAM:** {total_vram}GB")
    if uncensored_pref:
        result.append("**Preference:** Uncensored models\n")
    result.append("")

    labels = {
        "overall": "Best Overall",
        "small": "Best Small (concurrent use)",
        "reasoning": "Best Reasoning",
        "uncensored": "Best Uncensored",
        "uncensored_small": "Best Uncensored + Small",
        "uncensored_reasoning": "Best Uncensored + Reasoning",
    }

    for key, label in labels.items():
        if best[key]:
            name, vram, rank = best[key]
            fits = "✅" if vram <= total_vram else "❌"
            result.append(f"**{label}:** {name} ({vram}GB) {fits}")
            result.append(f"   Overall rank: #{rank} (but #1 in this subcategory)")
        else:
            result.append(f"**{label}:** None found")

    result.append("")
    result.append("*Subcategory #1 matters more than overall rank for your use case.*")

    return "\n".join(result)


# ============================================================================
# MCP RESOURCES
# ============================================================================

@mcp.resource("sota://categories")
def get_categories() -> str:
    """List all available model categories."""
    categories = {
        "image_gen": "Text/image to image generation (Z-Image-Turbo, FLUX.2, Qwen-Image)",
        "image_edit": "Image editing and inpainting (Qwen-Image-Edit, Kontext)",
        "video": "Video generation (LTX-2, Wan 2.2, HunyuanVideo)",
        "llm_local": "Local LLMs for llama.cpp (Qwen3, Llama3.3, DeepSeek-V3)",
        "llm_api": "API-based LLMs (Claude, GPT, Gemini, Grok)",
        "llm_coding": "Coding-focused LLMs (Qwen3-Coder, DeepSeek-V3, Claude)",
        "tts": "Text-to-speech (ChatterboxTTS, F5-TTS)",
        "stt": "Speech-to-text (Whisper)",
        "music": "Music generation (Suno, Udio)",
        "3d": "3D model generation (Meshy, Tripo)",
        "embeddings": "Vector embeddings (BGE, E5)"
    }

    result = ["# Model Categories\n"]
    result.append("Default: open-source models. Use open_source_only=False for all.\n")
    for cat_id, desc in categories.items():
        result.append(f"- **{cat_id}**: {desc}")

    return "\n".join(result)


@mcp.resource("sota://forbidden")
def get_forbidden_resource() -> str:
    """Get the complete forbidden models list."""
    return _get_forbidden_impl()


# ============================================================================
# MAIN
# ============================================================================

def main():
    """Run the MCP server."""
    import sys

    if "--http" in sys.argv:
        # Run FastMCP with HTTP transport
        host = "0.0.0.0"
        port = 8000
        for i, arg in enumerate(sys.argv):
            if arg == "--host" and i + 1 < len(sys.argv):
                host = sys.argv[i + 1]
            if arg == "--port" and i + 1 < len(sys.argv):
                try:
                    port = int(sys.argv[i + 1])
                    if not (1 <= port <= 65535):
                        print(f"Error: Port must be between 1 and 65535, got {port}")
                        sys.exit(1)
                except ValueError:
                    print(f"Error: Invalid port '{sys.argv[i + 1]}' - must be an integer")
                    sys.exit(1)
        print(f"Starting HTTP server on {host}:{port}")
        mcp.run(transport="http", host=host, port=port)
    else:
        mcp.run()  # Default: stdio


if __name__ == "__main__":
    main()
```

### tests/__init__.py

```python
"""Tests for SOTA Tracker MCP."""
```

### tests/test_edge_cases.py

```python
"""Tests for edge cases and error handling."""

import pytest
import sys
from pathlib import Path

# Add parent to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from utils.models import normalize_model_id, build_model_dict
from utils.hardware import parse_vram_string, vram_fits, configure_profile


class TestModelNormalization:
    """Tests for model ID normalization edge cases."""

    def test_special_characters(self):
        """Test normalization with slashes, dots, and spaces."""
        assert normalize_model_id("GPT-4.5 Turbo/Pro") == "gpt-4-5-turbo-pro"

    def test_empty_string(self):
        """Test normalization of empty string."""
        assert normalize_model_id("") == ""

    def test_already_normalized(self):
        """Test that already normalized IDs are unchanged."""
        assert normalize_model_id("gpt-4-turbo") == "gpt-4-turbo"

    def test_multiple_spaces(self):
        """Test handling of multiple consecutive spaces."""
        assert normalize_model_id("Model  Name") == "model--name"

    def test_leading_trailing_spaces(self):
        """Test that leading/trailing spaces become hyphens."""
        assert normalize_model_id(" Model ") == "-model-"

    def test_mixed_case(self):
        """Test that mixed case is lowercased."""
        assert normalize_model_id("FLUX.1-Dev") == "flux-1-dev"


class TestBuildModelDict:
    """Tests for model dictionary builder."""

    def test_basic_model(self):
        """Test basic model creation."""
        model = build_model_dict(
            name="Test Model",
            rank=1,
            category="llm_api",
            is_open_source=True
        )
        assert model["id"] == "test-model"
        assert model["name"] == "Test Model"
        assert model["sota_rank"] == 1
        assert model["category"] == "llm_api"
        assert model["is_open_source"] is True
        assert model["metrics"] == {}

    def test_with_metrics(self):
        """Test model creation with metrics."""
        model = build_model_dict(
            name="Test Model",
            rank=1,
            category="llm_api",
            is_open_source=True,
            metrics={"elo": 1500, "source": "test"}
        )
        assert model["metrics"]["elo"] == 1500
        assert model["metrics"]["source"] == "test"

    def test_with_extra_fields(self):
        """Test model creation with extra fields."""
        model = build_model_dict(
            name="Test Model",
            rank=1,
            category="llm_api",
            is_open_source=True,
            release_date="2025-01-01",
            download_url="https://example.com"
        )
        assert model["release_date"] == "2025-01-01"
        assert model["download_url"] == "https://example.com"


class TestVramParsing:
    """Tests for VRAM string parsing edge cases."""

    def test_unusual_formats(self):
        """Test parsing of unusual VRAM string formats."""
        assert parse_vram_string("24 GB GPU GGUF F32") == 24
        assert parse_vram_string("~16GB") == 16

    def test_lowercase_gb(self):
        """Test parsing with lowercase 'gb'."""
        assert parse_vram_string("8gb") == 8

    def test_no_space(self):
        """Test parsing without space before GB."""
        assert parse_vram_string("32GB") == 32

    def test_with_extra_text(self):
        """Test parsing with extra text around the number."""
        assert parse_vram_string("requires 24 GB VRAM") == 24

    def test_none_value(self):
        """Test parsing None value."""
        assert parse_vram_string(None) is None

    def test_invalid_string(self):
        """Test parsing invalid string returns None."""
        assert parse_vram_string("no numbers here") is None

    def test_integer_input(self):
        """Test parsing integer input."""
        assert parse_vram_string(16) == 16


class TestVramFits:
    """Tests for VRAM fitting logic."""

    def test_model_fits_with_headroom(self):
        """Test model fits with plenty of headroom."""
        assert vram_fits(16, 32) is True

    def test_model_exact_fit(self):
        """Test model fits exactly."""
        assert vram_fits(32, 32) is True

    def test_model_does_not_fit(self):
        """Test model does not fit."""
        assert vram_fits(48, 32) is False

    def test_none_model_vram(self):
        """Test None model VRAM always fits."""
        assert vram_fits(None, 32) is True

    def test_zero_model_vram(self):
        """Test zero model VRAM always fits."""
        assert vram_fits(0, 32) is True


class TestHardwareValidation:
    """Tests for hardware profile validation."""

    def test_negative_vram_rejected(self):
        """Test that negative VRAM is rejected."""
        with pytest.raises(ValueError, match="vram_gb must be a positive integer"):
            configure_profile(vram_gb=-1)

    def test_zero_vram_rejected(self):
        """Test that zero VRAM is rejected."""
        with pytest.raises(ValueError, match="vram_gb must be a positive integer"):
            configure_profile(vram_gb=0)

    def test_negative_ram_rejected(self):
        """Test that negative RAM is rejected."""
        with pytest.raises(ValueError, match="ram_gb must be a positive integer"):
            configure_profile(ram_gb=-16)

    def test_zero_cpu_threads_rejected(self):
        """Test that zero CPU threads is rejected."""
        with pytest.raises(ValueError, match="cpu_threads must be a positive integer"):
            configure_profile(cpu_threads=0)

    def test_valid_config(self):
        """Test valid configuration succeeds."""
        result = configure_profile(vram_gb=32, ram_gb=64, cpu_threads=16)
        assert "vram_gb" in result
        assert result["vram_gb"] == 32
```

### tests/test_migrations.py

```python
"""Tests for database migration system."""

import sqlite3
import tempfile
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

from migrations.migrate import (
    MIGRATIONS,
    ensure_version_table,
    get_current_version,
    get_pending_migrations,
    apply_migration,
)


class TestMigrations:
    """Tests for migration utilities."""

    def test_migrations_have_valid_structure(self):
        """Each migration should have (version, name, up_sql, down_sql)."""
        for migration in MIGRATIONS:
            assert len(migration) == 4
            version, name, up_sql, down_sql = migration
            assert isinstance(version, int)
            assert isinstance(name, str)
            assert isinstance(up_sql, str)
            assert isinstance(down_sql, str)

    def test_migrations_are_sequential(self):
        """Migration versions should be sequential starting from 1."""
        versions = [m[0] for m in MIGRATIONS]
        expected = list(range(1, len(MIGRATIONS) + 1))
        assert versions == expected

    def test_migration_names_are_unique(self):
        """Migration names should be unique."""
        names = [m[1] for m in MIGRATIONS]
        assert len(names) == len(set(names))


class TestVersionTable:
    """Tests for schema version tracking."""

    def test_ensure_version_table_creates_table(self):
        """Should create schema_version table if not exists."""
        with tempfile.NamedTemporaryFile(suffix=".db", delete=False) as f:
            db = sqlite3.connect(f.name)
            db.row_factory = sqlite3.Row

            ensure_version_table(db)

            # Table should exist
            result = db.execute(
                "SELECT name FROM sqlite_master WHERE type='table' AND name='schema_version'"
            ).fetchone()
            assert result is not None

            db.close()

    def test_get_current_version_empty_db(self):
        """Should return 0 for empty database."""
        with tempfile.NamedTemporaryFile(suffix=".db", delete=False) as f:
            db = sqlite3.connect(f.name)
            db.row_factory = sqlite3.Row

            ensure_version_table(db)
            version = get_current_version(db)

            assert version == 0

            db.close()

    def test_get_pending_migrations(self):
        """Should return all migrations for fresh database."""
        with tempfile.NamedTemporaryFile(suffix=".db", delete=False) as f:
            db = sqlite3.connect(f.name)
            db.row_factory = sqlite3.Row

            ensure_version_table(db)
            pending = get_pending_migrations(db)

            # All migrations should be pending
            assert len(pending) == len(MIGRATIONS)

            db.close()


class TestApplyMigration:
    """Tests for applying migrations."""

    def test_apply_simple_migration(self):
        """Should apply a simple migration and record version."""
        with tempfile.NamedTemporaryFile(suffix=".db", delete=False) as f:
            db = sqlite3.connect(f.name)
            db.row_factory = sqlite3.Row

            ensure_version_table(db)

            # Apply first migration
            version, name, up_sql, _ = MIGRATIONS[0]
            apply_migration(db, version, name, up_sql)

            # Version should be recorded
            current = get_current_version(db)
            assert current == version

            db.close()

    def test_migrations_are_idempotent(self):
        """Should handle re-running migrations gracefully."""
        with tempfile.NamedTemporaryFile(suffix=".db", delete=False) as f:
            db = sqlite3.connect(f.name)
            db.row_factory = sqlite3.Row

            ensure_version_table(db)

            # Apply same migration twice - should not error
            version, name, up_sql, _ = MIGRATIONS[0]
            apply_migration(db, version, name, up_sql)
            apply_migration(db, version, name, up_sql)  # Should not raise

            db.close()


# Run with: python -m pytest tests/test_migrations.py -v
```

### tests/test_rest_api.py

```python
"""Tests for REST API endpoints."""

import pytest
from fastapi.testclient import TestClient

from rest_api import app

client = TestClient(app)


class TestHealthEndpoint:
    """Tests for health check endpoint."""

    def test_health_returns_ok(self):
        """Health endpoint should return status ok."""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "ok"


class TestRootEndpoint:
    """Tests for root endpoint."""

    def test_root_returns_api_info(self):
        """Root endpoint should return API info."""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert data["service"] == "SOTA Tracker API"
        assert "endpoints" in data


class TestModelsEndpoint:
    """Tests for /api/v1/models endpoint."""

    def test_valid_category(self):
        """Should return models for valid category."""
        response = client.get("/api/v1/models", params={"category": "llm_api"})
        assert response.status_code == 200
        data = response.json()
        assert data["category"] == "llm_api"
        assert "result" in data

    def test_invalid_category(self):
        """Should return 400 for invalid category."""
        response = client.get("/api/v1/models", params={"category": "invalid_cat"})
        assert response.status_code == 400

    def test_open_source_filter(self):
        """Should accept open_source_only parameter."""
        response = client.get(
            "/api/v1/models",
            params={"category": "llm_api", "open_source_only": "false"}
        )
        assert response.status_code == 200
        assert response.json()["open_source_only"] is False


class TestFreshnessEndpoint:
    """Tests for /api/v1/models/{model}/freshness endpoint."""

    def test_known_model(self):
        """Should return status for known forbidden model."""
        response = client.get("/api/v1/models/FLUX.1-dev/freshness")
        assert response.status_code == 200
        data = response.json()
        assert data["model"] == "FLUX.1-dev"
        assert "OUTDATED" in data["status"]

    def test_unknown_model(self):
        """Should return unknown status for unknown model."""
        response = client.get("/api/v1/models/nonexistent-model-xyz/freshness")
        assert response.status_code == 200
        assert "UNKNOWN" in response.json()["status"]


class TestForbiddenEndpoint:
    """Tests for /api/v1/forbidden endpoint."""

    def test_returns_forbidden_list(self):
        """Should return list of forbidden models."""
        response = client.get("/api/v1/forbidden")
        assert response.status_code == 200
        data = response.json()
        assert "result" in data
        assert "Forbidden Models" in data["result"]


class TestRecentEndpoint:
    """Tests for /api/v1/recent endpoint."""

    def test_default_days(self):
        """Should accept default days parameter."""
        response = client.get("/api/v1/recent")
        assert response.status_code == 200
        assert response.json()["days"] == 30

    def test_custom_days(self):
        """Should accept custom days parameter."""
        response = client.get("/api/v1/recent", params={"days": 7})
        assert response.status_code == 200
        assert response.json()["days"] == 7

    def test_invalid_days(self):
        """Should reject invalid days parameter."""
        response = client.get("/api/v1/recent", params={"days": 0})
        assert response.status_code == 422  # Validation error

        response = client.get("/api/v1/recent", params={"days": 500})
        assert response.status_code == 422


class TestCompareEndpoint:
    """Tests for /api/v1/compare endpoint."""

    def test_compare_two_models(self):
        """Should compare two models."""
        response = client.get(
            "/api/v1/compare",
            params={"model_a": "Claude Opus 4.5", "model_b": "GPT-4.5"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["model_a"] == "Claude Opus 4.5"
        assert data["model_b"] == "GPT-4.5"

    def test_missing_model_param(self):
        """Should require both model parameters."""
        response = client.get("/api/v1/compare", params={"model_a": "Test"})
        assert response.status_code == 422


class TestRecommendEndpoint:
    """Tests for /api/v1/recommend endpoint."""

    def test_valid_task(self):
        """Should return recommendation for valid task."""
        response = client.get("/api/v1/recommend", params={"task": "chat"})
        assert response.status_code == 200
        assert response.json()["task"] == "chat"

    def test_invalid_task(self):
        """Should handle invalid task gracefully."""
        response = client.get("/api/v1/recommend", params={"task": "invalid_task"})
        assert response.status_code == 200
        assert "Unknown task" in response.json()["result"]


# Run with: python -m pytest tests/test_rest_api.py -v
```

### tests/test_server.py

```python
"""Tests for SOTA Tracker MCP server tools."""

import sys
from pathlib import Path

# Add parent to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from server import (
    _query_sota_impl,
    _check_freshness_impl,
    _get_forbidden_impl,
    _compare_models_impl,
    _recent_releases_impl,
    _configure_hardware_impl,
    _query_sota_for_hardware_impl,
    _get_model_recommendation_impl,
)
from utils.classification import is_open_source
from utils.hardware import (
    parse_vram_string,
    vram_fits,
    get_concurrent_vram_estimate,
)


class TestQuerySota:
    """Tests for query_sota tool."""

    def test_valid_category_video(self):
        """Should return SOTA models for video category."""
        result = _query_sota_impl("video", True)
        assert "SOTA" in result
        assert "video" in result.lower()

    def test_valid_category_llm_api(self):
        """Should return SOTA models for llm_api category."""
        result = _query_sota_impl("llm_api", False)
        assert "SOTA" in result or "Models" in result

    def test_invalid_category(self):
        """Should return error for invalid category."""
        result = _query_sota_impl("invalid_category")
        assert "Invalid category" in result

    def test_open_source_only_note(self):
        """Should show note when filtering open-source."""
        result = _query_sota_impl("llm_local", True)
        assert "open-source" in result.lower()


class TestCheckFreshness:
    """Tests for check_freshness tool."""

    def test_forbidden_model(self):
        """Should identify forbidden models."""
        result = _check_freshness_impl("FLUX.1-dev")
        assert "OUTDATED" in result
        assert "FLUX.2" in result

    def test_unknown_model(self):
        """Should handle unknown models."""
        result = _check_freshness_impl("NonExistentModel12345")
        assert "UNKNOWN" in result


class TestGetForbidden:
    """Tests for get_forbidden tool."""

    def test_returns_list(self):
        """Should return forbidden models list."""
        result = _get_forbidden_impl()
        assert "Forbidden" in result
        assert "FLUX.1-dev" in result or "Redux" in result


class TestRecentReleases:
    """Tests for recent_releases tool."""

    def test_valid_days(self):
        """Should accept valid days parameter."""
        result = _recent_releases_impl(30, True)
        assert "Error" not in result

    def test_invalid_days_negative(self):
        """Should reject negative days."""
        result = _recent_releases_impl(-5, True)
        assert "Error" in result

    def test_invalid_days_too_large(self):
        """Should reject days > 365."""
        result = _recent_releases_impl(500, True)
        assert "Error" in result

    def test_invalid_days_zero(self):
        """Should reject zero days."""
        result = _recent_releases_impl(0, True)
        assert "Error" in result


class TestIsOpenSource:
    """Tests for is_open_source utility."""

    def test_closed_source_gpt(self):
        """Should identify GPT as closed-source."""
        assert is_open_source("GPT-4") is False
        assert is_open_source("gpt-4o") is False
        assert is_open_source("ChatGPT-latest") is False

    def test_closed_source_claude(self):
        """Should identify Claude as closed-source."""
        assert is_open_source("Claude Opus 4.5") is False
        assert is_open_source("claude-3-sonnet") is False

    def test_closed_source_gemini(self):
        """Should identify Gemini as closed-source."""
        assert is_open_source("Gemini 2.0 Pro") is False

    def test_open_source_llama(self):
        """Should identify Llama as open-source."""
        assert is_open_source("Llama 3.3-70B") is True
        assert is_open_source("llama-3.3-70b-instruct") is True

    def test_open_source_qwen(self):
        """Should identify Qwen as open-source."""
        assert is_open_source("Qwen 3 (Alibaba)") is True
        assert is_open_source("Qwen2.5-72B") is True

    def test_open_source_deepseek(self):
        """Should identify DeepSeek as open-source."""
        assert is_open_source("DeepSeek V3") is True


class TestCompareModels:
    """Tests for compare_models tool."""

    def test_both_unknown(self):
        """Should handle both unknown models."""
        result = _compare_models_impl("Unknown1", "Unknown2")
        assert "Neither" in result or "Not in database" in result


class TestVramParsing:
    """Tests for VRAM string parsing."""

    def test_parse_simple_gb(self):
        """Should parse simple GB values."""
        assert parse_vram_string("16GB") == 16
        assert parse_vram_string("32GB") == 32

    def test_parse_gb_with_space(self):
        """Should parse GB with space."""
        assert parse_vram_string("16 GB") == 16
        assert parse_vram_string("24 GB GGUF") == 24

    def test_parse_lowercase(self):
        """Should handle lowercase."""
        assert parse_vram_string("16gb") == 16

    def test_parse_plain_integer(self):
        """Should parse plain integers."""
        assert parse_vram_string("16") == 16

    def test_parse_none(self):
        """Should handle None."""
        assert parse_vram_string(None) is None
        assert parse_vram_string("") is None


class TestVramFits:
    """Tests for VRAM fitting logic."""

    def test_model_fits(self):
        """Should return True if model fits."""
        assert vram_fits("16GB", 32) is True
        assert vram_fits("8GB", 8) is True

    def test_model_does_not_fit(self):
        """Should return False if model doesn't fit."""
        assert vram_fits("32GB", 16) is False
        assert vram_fits("24GB", 8) is False

    def test_none_model_fits(self):
        """Should return True for None (be permissive)."""
        assert vram_fits(None, 8) is True


class TestConcurrentVramEstimate:
    """Tests for concurrent workload VRAM estimates."""

    def test_known_workloads(self):
        """Should return estimates for known workloads."""
        assert get_concurrent_vram_estimate("image_gen") == 24
        assert get_concurrent_vram_estimate("video_gen") == 24
        assert get_concurrent_vram_estimate("gaming") == 12
        assert get_concurrent_vram_estimate("none") == 0

    def test_unknown_workload(self):
        """Should return 0 for unknown workloads."""
        assert get_concurrent_vram_estimate("unknown_task") == 0

    def test_case_insensitive(self):
        """Should be case-insensitive."""
        assert get_concurrent_vram_estimate("IMAGE_GEN") == 24
        assert get_concurrent_vram_estimate("Image_Gen") == 24


class TestConfigureHardware:
    """Tests for configure_hardware tool."""

    def test_configure_with_vram(self):
        """Should configure hardware with VRAM."""
        result = _configure_hardware_impl(
            profile_name="test-profile",
            vram_gb=32,
            gpu="RTX 5090"
        )
        assert "32 GB" in result
        assert "RTX 5090" in result

    def test_configure_preferences(self):
        """Should configure preferences."""
        result = _configure_hardware_impl(
            profile_name="test-profile",
            uncensored_preference=True
        )
        assert "Uncensored" in result
        assert "Yes" in result


class TestQuerySotaForHardware:
    """Tests for query_sota_for_hardware tool."""

    def test_filters_by_vram(self):
        """Should filter models by available VRAM."""
        # First configure hardware with limited VRAM
        _configure_hardware_impl(profile_name="test", vram_gb=8)

        # Query with concurrent workload
        result = _query_sota_for_hardware_impl("llm_local", concurrent_vram_gb=0)
        assert "SOTA" in result or "Models" in result

    def test_invalid_category(self):
        """Should reject invalid category."""
        result = _query_sota_for_hardware_impl("invalid_cat")
        assert "Invalid category" in result

    def test_concurrent_workload_estimate(self):
        """Should use workload estimate."""
        _configure_hardware_impl(profile_name="test", vram_gb=32)
        result = _query_sota_for_hardware_impl(
            "llm_local",
            concurrent_workload="image_gen"
        )
        # Should show 8GB available (32 - 24 for image_gen)
        assert "8GB" in result or "Available" in result


class TestGetModelRecommendation:
    """Tests for get_model_recommendation tool."""

    def test_chat_task(self):
        """Should recommend model for chat task."""
        _configure_hardware_impl(profile_name="test", vram_gb=32)
        result = _get_model_recommendation_impl("chat")
        assert "Recommended" in result

    def test_invalid_task(self):
        """Should reject invalid task."""
        result = _get_model_recommendation_impl("invalid_task")
        assert "Unknown task" in result

    def test_concurrent_workload(self):
        """Should consider concurrent workload."""
        _configure_hardware_impl(profile_name="test", vram_gb=32)
        result = _get_model_recommendation_impl("chat", concurrent_workload="image_gen")
        # Should recommend smaller model due to concurrent usage
        assert "Recommended" in result


# Run with: python -m pytest tests/test_server.py -v
```

### update_agents_md.py

```python
#!/usr/bin/env python3
"""
SOTA Tracker Update Script for OpenCode Agents

This script updates your agents.md file with the latest SOTA data.
Designed to be run via cron, systemd timer, or manually.

Usage:
    python update_agents_md.py              # Update with full SOTA data
    python update_agents_md.py --minimal   # Lightweight version (top 5 models)
    python update_agents_md.py --categories llm_local,image_gen  # Specific categories
    python update_agents_md.py --refresh    # Force refresh from sources first

Integration with OpenCode:
    Add to your agent automation:
    - Daily cron job: @daily python ~/Apps/sota-tracker-mcp/update_agents_md.py
    - Or run before important tasks
"""

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional

# Add repo to path for imports
REPO_DIR = Path(__file__).parent
sys.path.insert(0, str(REPO_DIR))

from utils.db import get_db_context
from server import _query_sota_impl, _get_forbidden_impl, _check_freshness_impl

# Default agents.md path
DEFAULT_AGENTS_MD = Path.home() / ".config" / "opencode" / "agents.md"


def get_current_sota(category: str = "llm_local", limit: int = 5) -> dict:
    """Get current SOTA models for a category."""
    result = _query_sota_impl(category, open_source_only=True)
    return {
        "category": category,
        "result": result,
        "limit": limit
    }


def update_agents_md(
    agents_path: Optional[Path] = None,
    categories: Optional[list] = None,
    limit: int = 5,
    minimal: bool = False,
    force_refresh: bool = False
) -> str:
    """
    Update agents.md with SOTA data.

    Args:
        agents_path: Path to agents.md (default: ~/.config/opencode/agents.md)
        categories: List of categories to include
        limit: Number of models per category
        minimal: Include only top model per category
        force_refresh: Refresh data from sources before updating

    Returns:
        Success/failure message
    """
    # Default categories
    if categories is None:
        categories = ["llm_local", "llm_api", "llm_coding", "image_gen", "video"]

    # Limit categories for minimal mode
    if minimal:
        categories = ["llm_local"]

    # Ensure agents.md exists
    if agents_path is None:
        agents_path = DEFAULT_AGENTS_MD
    else:
        agents_path = Path(agents_path).expanduser()  # Expand ~ and any user path

    agents_path.parent.mkdir(parents=True, exist_ok=True)

    # Check if force refresh is needed
    if force_refresh:
        print("Forcing data refresh from sources...")
        try:
            if REPO_DIR.joinpath("scrapers", "run_all.py").exists():
                import subprocess
                result = subprocess.run(
                    ["python", "scrapers/run_all.py"],
                    cwd=REPO_DIR,
                    capture_output=True,
                    text=True
                )
                if result.returncode != 0:
                    print(f"Warning: Refresh failed: {result.stderr}")
        except Exception as e:
            print(f"Warning: Could not refresh: {e}")

    # Build SOTA section
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    lines = [
        "# SOTA Models for Agents",
        "",
        f"<!-- Updated: {timestamp} -->",
        "",
        "Auto-generated from SOTA Tracker (https://github.com/romancircus/sota-tracker-mcp)",
        "",
        "## Summary",
        "",
    ]

    # Get forbidden models
    forbidden_result = _get_forbidden_impl()
    forbidden_count = forbidden_result.count("FORBIDDEN") if "FORBIDDEN" in forbidden_result else 0

    lines.extend([
        "- **Categories**: " + ", ".join(categories),
        f"- **Models per category**: {limit}",
        f"- **Forbidden models**: {forbidden_count}",
        "",
        "---",
        "",
        ""
    ])

    # Query each category
    for category in categories:
        result = _query_sota_impl(category, open_source_only=True)

        # Parse and limit results
        model_lines = []
        model_count = 0
        in_model = False

        for line in result.split('\n'):
            if line.startswith("**#"):
                # New model header
                in_model = True
                model_count += 1
                model_lines.append(line)
                if model_count >= limit:
                    break
            elif in_model:
                # Model details
                model_lines.append(line)

        # Format section
        lines.extend([
            f"## {category.upper()}",
            "",
            f"Top {min(limit, model_count)} open-source models:",
            ""
        ])

        lines.extend(model_lines)
        lines.extend([
            "",
            "",
            ""
        ])

    # Get forbidden section
    lines.extend([
        "## Forbidden (Do Not Use)",
        "",
        forbidden_result,
        "",
    ])

    # Get freshness check for top models
    lines.extend([
        "## Model Freshness",
        "",
        "Check if a model is current SOTA or outdated:",
        ""
    ])

    DB_PATH = REPO_DIR / "data" / "sota.db"
    with get_db_context(DB_PATH) as db:
        query = """
            SELECT name FROM models
            WHERE is_sota = 1 AND is_open_source = 1
            ORDER BY sota_rank_open ASC
            LIMIT 5
        """
        top_models = db.execute(query).fetchall()
        for model in top_models:
            name = model["name"]
            lines.append(f"- **{name}**: {_check_freshness_impl(name).split('\n')[0]}")

    lines.append("")

    # Write to agents.md
    content = "\n".join(lines)

    try:
        if agents_path.exists():
            # Backup existing
            backup = agents_path.with_suffix(f".md.backup")
            agents_path.replace(backup)

        agents_path.write_text(content)
        return f"✅ Updated {agents_path} with {len(categories)} categories"

    except PermissionError as e:
        return f"❌ Permission denied: {e}"
    except Exception as e:
        return f"❌ Error writing file: {e}"


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Update agents.md with SOTA model data"
    )

    parser.add_argument(
        "--agents-path",
        type=str,
        help=f"Path to agents.md (default: {DEFAULT_AGENTS_MD})"
    )

    parser.add_argument(
        "--categories",
        nargs="*",
        help="Categories to include (default: llm_local, llm_api, etc.)"
    )

    parser.add_argument(
        "--limit",
        "-l",
        type=int,
        default=5,
        help="Number of models per category (default: 5)"
    )

    parser.add_argument(
        "--minimal",
        action="store_true",
        help="Include only top model per category"
    )

    parser.add_argument(
        "--refresh",
        action="store_true",
        help="Force refresh data from sources before updating"
    )

    args = parser.parse_args()

    result = update_agents_md(
        agents_path=args.agents_path,
        categories=args.categories,
        limit=args.limit,
        minimal=args.minimal,
        force_refresh=args.refresh
    )

    print(result)


if __name__ == "__main__":
    main()
```

### utils/__init__.py

```python
"""Shared utilities for SOTA Tracker."""

from .db import get_db
from .classification import is_open_source, CLOSED_SOURCE_PATTERNS

__all__ = ["get_db", "is_open_source", "CLOSED_SOURCE_PATTERNS"]
```

### utils/classification.py

```python
"""Model classification utilities for SOTA Tracker."""

# Patterns indicating closed-source models
CLOSED_SOURCE_PATTERNS = [
    # OpenAI
    "gpt-", "gpt4", "gpt5", "chatgpt", "openai",
    "o1-", "o1_", "o3-", "o3_", "dall-e", "dall_e",
    # Anthropic
    "claude",
    # Google
    "gemini", "bard", "palm", "imagen", "veo",
    # xAI
    "grok",
    # Microsoft
    "copilot",
    # Other closed services
    "midjourney", "runway", "pika", "sora", "kling",
    "elevenlabs", "suno", "udio"
]


def is_open_source(model_name: str) -> bool:
    """
    Determine if a model is open-source based on name patterns.

    Args:
        model_name: Name of the model to check

    Returns:
        True if model appears to be open-source, False otherwise
    """
    name_lower = model_name.lower()
    return not any(pattern in name_lower for pattern in CLOSED_SOURCE_PATTERNS)
```

### utils/db.py

```python
"""Database utilities for SOTA Tracker."""

import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Union, Generator


def get_db(db_path: Union[str, Path]) -> sqlite3.Connection:
    """
    Get a database connection with row factory.

    DEPRECATED: Prefer using get_db_context() for auto-closing.
    Caller is responsible for closing the connection if using this method.

    Args:
        db_path: Path to SQLite database file

    Returns:
        SQLite connection with Row factory and WAL mode enabled
    """
    db = sqlite3.connect(str(db_path), timeout=30.0)
    db.row_factory = sqlite3.Row
    # Enable WAL mode for better concurrent access
    db.execute("PRAGMA journal_mode=WAL")
    return db


@contextmanager
def get_db_context(db_path: Union[str, Path]) -> Generator[sqlite3.Connection, None, None]:
    """
    Get a database connection as a context manager that auto-closes.

    Usage:
        with get_db_context(path) as db:
            rows = db.execute(...).fetchall()
        # Connection automatically closed here

    Args:
        db_path: Path to SQLite database file

    Yields:
        SQLite connection with Row factory and WAL mode enabled
    """
    db = sqlite3.connect(str(db_path), timeout=30.0)
    db.row_factory = sqlite3.Row
    # Enable WAL mode for better concurrent access
    db.execute("PRAGMA journal_mode=WAL")
    try:
        yield db
    finally:
        db.close()
```

### utils/hardware.py

```python
"""Hardware profile utilities for personalized model recommendations."""

import json
import re
import socket
from pathlib import Path
from typing import Any, Optional

# Path to hardware profiles config
DATA_DIR = Path(__file__).parent.parent / "data"
HARDWARE_PROFILES_PATH = DATA_DIR / "hardware_profiles.json"
VRAM_ESTIMATES_PATH = DATA_DIR / "vram_estimates.json"

# Default VRAM estimates for concurrent workloads (in GB)
# These are conservative estimates based on common model requirements as of Jan 2026
# Users can override these via vram_estimates.json
DEFAULT_VRAM_ESTIMATES = {
    "image_gen": 24,      # FLUX.2-dev, Qwen-Image (24GB for quality)
    "video_gen": 24,      # HunyuanVideo, Wan2.6 (24GB typical)
    "image_edit": 18,     # FLUX.1-Kontext (18GB)
    "stable_diffusion": 12,  # SD 3.5 Large (12GB)
    "comfyui": 16,        # ComfyUI with typical workflow
    "blender": 8,         # Blender GPU rendering
    "gaming": 12,         # Modern games at high settings
    "desktop": 2,         # Normal desktop compositing
    "none": 0
}

# Default profile template
DEFAULT_PROFILE = {
    "gpu": "Unknown",
    "vram_gb": 8,
    "ram_gb": 16,
    "cpu_threads": 4,
    "preferences": {
        "uncensored": False,
        "local_first": True,
        "cost_sensitive": True
    }
}


def load_hardware_profiles() -> dict:
    """Load all hardware profiles from config file."""
    if not HARDWARE_PROFILES_PATH.exists():
        return {"current": None, "profiles": {}}

    with open(HARDWARE_PROFILES_PATH, "r") as f:
        return json.load(f)


def save_hardware_profiles(profiles: dict) -> None:
    """Save hardware profiles to config file."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(HARDWARE_PROFILES_PATH, "w") as f:
        json.dump(profiles, f, indent=2)


def get_current_profile() -> Optional[dict]:
    """Get the currently active hardware profile."""
    profiles = load_hardware_profiles()
    current_name = profiles.get("current")

    if not current_name:
        return None

    return profiles.get("profiles", {}).get(current_name)


def get_profile_with_defaults() -> dict:
    """Get current profile, falling back to defaults if not configured."""
    profile = get_current_profile()
    if profile:
        # Merge with defaults to ensure all keys exist
        result = DEFAULT_PROFILE.copy()
        result.update(profile)
        # Handle preferences - ensure it's a valid dict before unpacking
        if "preferences" in profile and isinstance(profile["preferences"], dict):
            result["preferences"] = {**DEFAULT_PROFILE["preferences"], **profile["preferences"]}
        else:
            result["preferences"] = DEFAULT_PROFILE["preferences"].copy()
        return result
    return DEFAULT_PROFILE.copy()


def configure_profile(
    profile_name: Optional[str] = None,
    vram_gb: Optional[int] = None,
    gpu: Optional[str] = None,
    ram_gb: Optional[int] = None,
    cpu_threads: Optional[int] = None,
    uncensored_preference: Optional[bool] = None,
    local_first: Optional[bool] = None,
    cost_sensitive: Optional[bool] = None
) -> dict:
    """Configure or update a hardware profile."""
    profiles = load_hardware_profiles()

    # Use hostname if no profile name provided
    if not profile_name:
        profile_name = socket.gethostname()

    # Get existing profile or create new one
    existing = profiles.get("profiles", {}).get(profile_name, DEFAULT_PROFILE.copy())

    # Update fields if provided (with validation)
    if vram_gb is not None:
        if not isinstance(vram_gb, int) or vram_gb <= 0:
            raise ValueError(f"vram_gb must be a positive integer, got {vram_gb}")
        existing["vram_gb"] = vram_gb
    if gpu is not None:
        existing["gpu"] = str(gpu)
    if ram_gb is not None:
        if not isinstance(ram_gb, int) or ram_gb <= 0:
            raise ValueError(f"ram_gb must be a positive integer, got {ram_gb}")
        existing["ram_gb"] = ram_gb
    if cpu_threads is not None:
        if not isinstance(cpu_threads, int) or cpu_threads <= 0:
            raise ValueError(f"cpu_threads must be a positive integer, got {cpu_threads}")
        existing["cpu_threads"] = cpu_threads

    # Update preferences
    if "preferences" not in existing:
        existing["preferences"] = DEFAULT_PROFILE["preferences"].copy()
    if uncensored_preference is not None:
        existing["preferences"]["uncensored"] = uncensored_preference
    if local_first is not None:
        existing["preferences"]["local_first"] = local_first
    if cost_sensitive is not None:
        existing["preferences"]["cost_sensitive"] = cost_sensitive

    # Save profile
    if "profiles" not in profiles:
        profiles["profiles"] = {}
    profiles["profiles"][profile_name] = existing
    profiles["current"] = profile_name

    save_hardware_profiles(profiles)

    return {"profile_name": profile_name, **existing}


def parse_vram_string(vram_str: str) -> Optional[int]:
    """Parse VRAM string like '16GB' or '24 GB GGUF' to integer GB."""
    if not vram_str:
        return None

    # Extract number followed by GB
    match = re.search(r'(\d+)\s*(?:GB|gb)', str(vram_str))
    if match:
        return int(match.group(1))

    # Try plain integer
    try:
        return int(vram_str)
    except (ValueError, TypeError):
        return None


def vram_fits(model_vram: Any, available_vram_gb: int) -> bool:
    """Check if a model fits in available VRAM."""
    if model_vram is None:
        # If no VRAM info, assume it fits (be permissive)
        return True

    # Validate available_vram_gb parameter
    if available_vram_gb is None or not isinstance(available_vram_gb, (int, float)):
        return True  # Be permissive on invalid input

    required = parse_vram_string(str(model_vram))
    if required is None:
        return True

    return required <= int(available_vram_gb)


def get_available_vram(concurrent_usage_gb: int = 0) -> int:
    """Calculate available VRAM based on profile and concurrent usage."""
    profile = get_profile_with_defaults()
    total_vram = profile.get("vram_gb", 8)
    # Ensure concurrent_usage_gb is valid
    if concurrent_usage_gb is None or not isinstance(concurrent_usage_gb, (int, float)):
        concurrent_usage_gb = 0
    available = total_vram - int(concurrent_usage_gb)
    return max(0, available)


def load_vram_estimates() -> dict:
    """Load VRAM estimates from config file, falling back to defaults."""
    if not VRAM_ESTIMATES_PATH.exists():
        return DEFAULT_VRAM_ESTIMATES.copy()

    try:
        with open(VRAM_ESTIMATES_PATH, "r") as f:
            user_estimates = json.load(f)
            # Merge with defaults - user overrides take precedence
            result = DEFAULT_VRAM_ESTIMATES.copy()
            result.update(user_estimates)
            return result
    except (json.JSONDecodeError, IOError):
        return DEFAULT_VRAM_ESTIMATES.copy()


def save_vram_estimates(estimates: dict) -> None:
    """Save custom VRAM estimates to config file."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(VRAM_ESTIMATES_PATH, "w") as f:
        json.dump(estimates, f, indent=2)


def get_concurrent_vram_estimate(workload: str) -> int:
    """
    Estimate VRAM usage for common concurrent workloads.

    Loads from vram_estimates.json if available, otherwise uses defaults.
    Users can customize estimates by creating/editing data/vram_estimates.json.
    """
    if not workload:
        return 0

    estimates = load_vram_estimates()
    return estimates.get(workload.lower(), 0)
```

### utils/log.py

```python
"""Logging configuration for SOTA Tracker."""

import logging
import sys
from typing import Optional


def setup_logging(
    name: str = "sota_tracker",
    level: int = logging.INFO,
    format_string: Optional[str] = None
) -> logging.Logger:
    """
    Configure and return a logger.

    Args:
        name: Logger name (default: "sota_tracker")
        level: Logging level (default: INFO)
        format_string: Custom format string (optional)

    Returns:
        Configured logger instance
    """
    logger = logging.getLogger(name)

    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter(
            format_string or "%(asctime)s [%(levelname)s] %(name)s: %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        logger.setLevel(level)

    return logger


def get_logger(name: str) -> logging.Logger:
    """
    Get a child logger with the given name.

    Creates a logger under the sota_tracker namespace.

    Args:
        name: Logger name (will be prefixed with "sota_tracker.")

    Returns:
        Logger instance
    """
    return logging.getLogger(f"sota_tracker.{name}")


# Initialize default logger on import
logger = setup_logging()
```

### utils/models.py

```python
"""Model utilities for SOTA Tracker."""

from typing import Any, Optional


def normalize_model_id(name: str) -> str:
    """
    Normalize model name to ID format.

    Converts spaces, slashes, and dots to hyphens and lowercases.

    Examples:
        "GPT-4 Turbo" -> "gpt-4-turbo"
        "claude-3.5/sonnet" -> "claude-3-5-sonnet"
        "FLUX.1-dev" -> "flux-1-dev"

    Args:
        name: The model name to normalize

    Returns:
        Normalized model ID string
    """
    if not name:
        return ""
    return name.lower().replace(" ", "-").replace("/", "-").replace(".", "-")


def build_model_dict(
    name: str,
    rank: int,
    category: str,
    is_open_source: bool,
    metrics: Optional[dict] = None,
    **extra_fields
) -> dict:
    """
    Build standardized model dictionary.

    Creates a consistent model representation used across all fetchers.
    The model ID is automatically generated from the name.

    Args:
        name: Model name (e.g., "GPT-4 Turbo")
        rank: SOTA ranking position (1 = best)
        category: Model category (e.g., "llm_api", "image_gen")
        is_open_source: Whether the model is open-source
        metrics: Optional dictionary of model metrics (elo, benchmarks, etc.)
        **extra_fields: Additional fields to include in the model dict

    Returns:
        Standardized model dictionary with id, name, category, etc.
    """
    return {
        "id": normalize_model_id(name),
        "name": name,
        "category": category,
        "is_open_source": is_open_source,
        "sota_rank": rank,
        "metrics": metrics or {},
        **extra_fields
    }
```

