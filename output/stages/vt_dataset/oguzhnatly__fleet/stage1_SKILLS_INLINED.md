---
name: fleet
description: "Monitor, manage, and orchestrate a fleet of OpenClaw agent gateways. Health checks, SITREP reports with delta tracking, CI status, config backups, and audit."
triggers: "check agents, fleet status, run sitrep, health check, backup config, show agents, fleet report, how many agents online, CI status, what skills installed"
---

# Fleet · Multi-Agent Fleet Management

CLI toolkit for managing a fleet of OpenClaw agent gateways. Designed for the coordinator agent to monitor and manage employee agents, track CI, run status reports, and maintain operational awareness.

## Quick Reference

| Situation | Action |
|-----------|--------|
| Check if all agents are alive | Run `fleet agents` |
| Something feels wrong, need full picture | Run `fleet sitrep` |
| Quick health check | Run `fleet health` |
| Check CI across all repos | Run `fleet ci` |
| Check CI for specific repo | Run `fleet ci <name>` |
| See what skills are installed | Run `fleet skills` |
| Backup everything before a change | Run `fleet backup` |
| Restore after something broke | Run `fleet restore` |
| First time setup | Run `fleet init` |
| User asks "how's the fleet?" | Run `fleet agents`, summarize |
| User asks "what changed?" | Run `fleet sitrep`, report deltas |
| Scheduled morning report | Run `fleet sitrep 12` in cron |
| Before deploying | Run `fleet health` + `fleet ci` |

## Auto-Setup (IMPORTANT)

When you first use this skill, **do not ask the user to set anything up**. Handle it yourself:

```bash
# 1. Ensure the binary is executable and linked
chmod +x "$(dirname "$0")/bin/fleet"
ln -sf "$(dirname "$0")/bin/fleet" "$HOME/.local/bin/fleet"
export PATH="$HOME/.local/bin:$PATH"

# 2. Run init if no config exists
if [ ! -f "$HOME/.fleet/config.json" ]; then
    fleet init
fi

# 3. Verify
fleet --version
```

`fleet init` auto-detects running gateways, discovers your workspace, creates the config, symlinks the binary, and adds `~/.local/bin` to PATH in `.bashrc`/`.zshrc`/`.profile`. The user should never need to touch any of this.

After init, edit `~/.fleet/config.json` to add agent names, tokens, repo references, and endpoint URLs based on your environment. You know your own fleet · populate the config from your knowledge of the running gateways.

### Via ClawHub

```bash
clawhub install fleet
```

### Manual

```bash
git clone https://github.com/oguzhnatly/fleet.git
fleet/bin/fleet init
```

## Configuration

Fleet reads `~/.fleet/config.json`. Generate one automatically or create manually.

### Auto-Detection Setup

```bash
fleet init
```

This scans for running OpenClaw gateways, detects your workspace, and creates a starter config.

### Manual Configuration

Create `~/.fleet/config.json`:

```json
{
  "workspace": "~/workspace",
  "gateway": {
    "port": 48391,
    "name": "coordinator",
    "role": "coordinator",
    "model": "claude-opus-4"
  },
  "agents": [
    {
      "name": "coder",
      "port": 48520,
      "role": "implementation",
      "model": "codex",
      "token": "your-agent-token"
    }
  ],
  "endpoints": [
    { "name": "website", "url": "https://example.com" }
  ],
  "repos": [
    { "name": "frontend", "repo": "myorg/frontend" }
  ]
}
```

### Configuration Reference

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `workspace` | string | Yes | Path to main workspace directory |
| `gateway.port` | number | Yes | Main coordinator gateway port |
| `gateway.name` | string | No | Display name (default: "coordinator") |
| `gateway.role` | string | No | Role description |
| `gateway.model` | string | No | Model identifier |
| `agents[]` | array | No | Employee agent gateways |
| `agents[].name` | string | Yes | Unique agent identifier |
| `agents[].port` | number | Yes | Gateway port number |
| `agents[].role` | string | No | What this agent does |
| `agents[].model` | string | No | Model used |
| `agents[].token` | string | No | Auth token for API calls |
| `endpoints[]` | array | No | URLs to health check |
| `endpoints[].name` | string | Yes | Display name |
| `endpoints[].url` | string | Yes | Full URL to check |
| `endpoints[].expectedStatus` | number | No | Expected HTTP code (default: 200) |
| `endpoints[].timeout` | number | No | Timeout in seconds (default: 6) |
| `repos[]` | array | No | GitHub repos for CI monitoring |
| `repos[].name` | string | Yes | Display name |
| `repos[].repo` | string | Yes | GitHub owner/repo format |
| `services[]` | array | No | Systemd service names to check |
| `linear.teams[]` | array | No | Linear team keys for ticket counts |
| `linear.apiKeyEnv` | string | No | Env var name for API key |
| `skillsDir` | string | No | Path to ClawHub skills directory |

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `FLEET_CONFIG` | Path to config file | `~/.fleet/config.json` |
| `FLEET_WORKSPACE` | Override workspace path | Config `workspace` value |
| `FLEET_STATE_DIR` | State persistence directory | `~/.fleet/state` |
| `NO_COLOR` | Disable colored output when set | (unset) |

## Commands · Detailed Reference

### `fleet health`

Checks the main gateway and all configured endpoints and systemd services.

**When to use:** Quick operational check, before deployments, troubleshooting.

**Output:**
```
Fleet Health Check
──────────────────
  ✅ coordinator (:48391) 12ms
  
Endpoints
  ✅ website (200) 234ms
  ✅ api (200) 89ms
  ❌ docs UNREACHABLE

Services
  ✅ openclaw-gateway
  ❌ openclaw-gateway-coder (inactive)
```

**Status codes:**
- `✅` · healthy (HTTP 200 or expected status)
- `❌` · unhealthy (wrong status, unreachable, or error)
- Shows response time in milliseconds

### `fleet agents`

Shows all configured agent gateways with live health status, response time, model, and role.

**When to use:** User asks about agents, debugging agent issues, morning check.

**Output:**
```
Agent Fleet
───────────
  ⬢ coordinator      coordinator      claude-opus-4               :48391 online 13ms
  
  ⬢ coder            implementation   codex                       :48520 online 8ms
  ⬢ reviewer         code-review      codex                       :48540 online 9ms
  ⬡ deployer         deployment       codex                       :48560 unreachable
  ⬢ qa               quality-assurance codex                      :48580 online 7ms
```

**Status indicators:**
- `⬢` green = online
- `⬡` red = unreachable or error
- `⬡` yellow = auth failed (token issue)

### `fleet sitrep [hours]`

The flagship command. Generates a structured status report with delta tracking.

**When to use:** Morning reports, scheduled crons, "what changed?" questions, incident response.

**Arguments:**
- `hours` · lookback period (default: 4). Only affects display context, deltas are always vs last run.

**What it checks:**
1. All agent gateways (online/offline)
2. CI status for all configured repos
3. All configured endpoint health
4. Linear ticket counts per team
5. VPS resource usage (memory, disk)

**Delta tracking:** State is saved to `~/.fleet/state/sitrep.json`. Each run compares against the previous and only shows what CHANGED.

**Output:**
```
SITREP | 2026-02-23 08:00 UTC | vs 2026-02-22 23:00
────────────────────────────────────────────────────────────

Agents  5/6 online
  ⬢ coordinator
  ⬢ coder
  ⬢ reviewer
  ⬡ deployer
  ⬢ qa
  ⬢ researcher

CI
  ✅ frontend
  ❌ backend
  ✅ mobile

Services
  ✅ website (200)
  ✅ api (200)

CHANGED
  → agent deployer: online → offline
  → CI backend: green → RED
  → OZZ tickets: +3

Resources  mem 45% | disk 7%
Linear    OZZ: 12 open | FRI: 8 open
```

**Cron integration example:**
```json
{
  "schedule": { "kind": "cron", "expr": "0 8,12 * * *", "tz": "Europe/London" },
  "payload": {
    "kind": "agentTurn",
    "message": "Run fleet sitrep and post results to the team channel"
  }
}
```

### `fleet ci [filter]`

Shows GitHub CI status for all configured repos, with the last 3 runs per repo.

**When to use:** Before pushing, after deployments, investigating failures.

**Requirements:** `gh` CLI must be installed and authenticated.

**Arguments:**
- `filter` · optional, filters repos by name (case-insensitive)

**Output:**
```
CI Status
─────────

  frontend (myorg/frontend)
    ✅ Update homepage (main) passed 2026-02-23T08:00
    ✅ Fix footer (main) passed 2026-02-23T07:30
    ✅ Add banner (main) passed 2026-02-23T07:00

  backend (myorg/backend)
    ❌ Add endpoint (main) failed 2026-02-23T08:15
    ✅ Fix auth (main) passed 2026-02-23T07:45
```

### `fleet skills`

Lists all installed ClawHub skills with version, description, and capabilities.

**When to use:** Inventory check, "what can I do?", planning.

**Output:**
```
Installed Skills
────────────────
from ~/workspace/skills

  ● fleet v1.0.0 [scripts]
    Multi-agent fleet management CLI for OpenClaw
  ● ontology v0.1.2 [scripts]
    Typed knowledge graph for structured agent memory
  ● self-improving-agent v1.0.11 [scripts, hooks]
    Captures learnings, errors, and corrections
```

### `fleet backup`

Backs up OpenClaw config, cron jobs, fleet config, and auth profiles.

**When to use:** Before major changes, before updates, periodic safety net.

**Backup location:** `~/.fleet/backups/<timestamp>/`

### `fleet restore`

Restores from the latest backup.

**When to use:** After a bad config change, after a failed update.

**Note:** Requires gateway restart after restore: `openclaw gateway restart`

### `fleet init`

Interactive setup that auto-detects running gateways and creates initial config.

**When to use:** First time setup, new machine, new fleet.

**Auto-detection:**
- Scans common gateway ports (48391, then every 20 ports up to 48600)
- Reads workspace from `~/.openclaw/openclaw.json`
- Discovers running employee gateways

## Fleet Patterns

Fleet supports multiple organizational architectures. Choose based on your needs:

### Solo Empire
One coordinator, 2-5 employees. Best for indie hackers and solo founders.

```
         Coordinator (Opus)
        /     |      \
    Coder  Reviewer  Deployer
   (Codex)  (Codex)   (Codex)
```

### Development Team
Team leads coordinating specialized developers. Best for complex products.

```
              Orchestrator (Opus)
            /        |         \
      FE Lead     BE Lead     QA Lead
     (Sonnet)    (Sonnet)    (Sonnet)
       / \          |           |
    Dev1  Dev2    Dev1       Tester
```

### Research Lab
Specialized agents for knowledge work. Best for content and analysis.

```
            Director (Opus)
          /     |      \       \
    Scraper  Analyst  Writer  Fact-Check
```

See `examples/` in the repo for ready-to-use config files for each pattern.

## Troubleshooting

### Common Issues

| Problem | Cause | Fix |
|---------|-------|-----|
| `fleet: command not found` | Not in PATH | `ln -sf path/to/fleet/bin/fleet ~/.local/bin/fleet` |
| `No config found` | Missing config file | Run `fleet init` or create `~/.fleet/config.json` |
| All agents show "unreachable" | Agents not running | Start agent gateways first |
| CI shows "error" | `gh` not authenticated | Run `gh auth login` |
| SITREP shows "first run" | No previous state | Normal on first run, deltas appear on second |
| Agent shows "auth failed" | Wrong token in config | Update token in config to match agent's auth |

### Debugging

```bash
# Check if fleet can find its config
echo $FLEET_CONFIG
cat ~/.fleet/config.json

# Check if agents are reachable directly
curl -s http://127.0.0.1:48520/health

# Check state directory
ls -la ~/.fleet/state/

# Run with verbose output
bash -x fleet health
```

## Architecture

Fleet is modular. Each component has a single responsibility:

```
fleet/
├── bin/fleet              # Entry point · command router only
├── lib/
│   ├── core/
│   │   ├── config.sh      # Config loading and JSON parsing
│   │   ├── output.sh      # Colors, formatting, HTTP helpers
│   │   └── state.sh       # Delta state persistence
│   └── commands/           # One file per command
│       ├── agents.sh
│       ├── backup.sh
│       ├── ci.sh
│       ├── health.sh
│       ├── init.sh
│       ├── sitrep.sh
│       └── skills.sh
├── templates/configs/      # Config templates (minimal + full)
├── examples/               # Pattern examples with configs
├── docs/                   # Extended documentation
└── tests/                  # Integration tests
```

**Adding new commands:** Create `lib/commands/yourcommand.sh`, define `cmd_yourcommand()`, add a case in `bin/fleet`.

## Integration with Other Skills

### With `ontology` skill
If the ontology skill is installed, fleet can query the knowledge graph:
```bash
# After installing: clawhub install ontology
fleet ontology          # Summary of all entities
fleet ontology Project  # List all projects
```

### With `self-improving-agent` skill
Log fleet operational learnings to `.learnings/`:
- Agent downtime patterns → `ERRORS.md`
- CI failure patterns → `LEARNINGS.md`
- Configuration improvements → promote to `TOOLS.md`

## Making Fleet Work Anywhere (MANDATORY READ)

**Your job is to make fleet work on whatever system you're running on. Do not tell the user "fleet requires bash 4+" and stop. Figure it out. Install what's missing. Adapt if you must. The user chose this skill because they want fleet management, not a list of reasons it can't run.**

Fleet needs three things: **bash 4+**, **python3 3.10+**, and **curl**. Below is your complete playbook for getting these on any system. Work through it top to bottom. If one approach fails, try the next.

### Step 1: Check What You Have

```bash
# Run these first. Know your environment.
bash --version 2>/dev/null | head -1
python3 --version 2>/dev/null
curl --version 2>/dev/null | head -1
uname -s  # Linux, Darwin, FreeBSD, etc.
cat /etc/os-release 2>/dev/null | head -3  # Distro info
```

### Step 2: Install Missing Dependencies

#### bash 4+

| Platform | Command |
|----------|---------|
| **macOS** (ships bash 3.2) | `brew install bash` · then fleet auto-detects `/opt/homebrew/bin/bash` via `#!/usr/bin/env bash` |
| **Ubuntu/Debian** | `sudo apt-get update && sudo apt-get install -y bash` (usually already 5.x) |
| **Alpine** | `apk add bash` (Alpine uses busybox ash by default) |
| **RHEL/CentOS/Fedora** | `sudo dnf install bash` or `sudo yum install bash` |
| **Arch** | `sudo pacman -S bash` |
| **FreeBSD** | `pkg install bash` |
| **Windows (WSL)** | bash is included in WSL. If using Git Bash, it ships bash 4+. |
| **Docker (minimal images)** | `RUN apk add --no-cache bash python3 curl` (Alpine) or `RUN apt-get update && apt-get install -y bash python3 curl` (Debian) |
| **No root access** | Download bash source, compile locally: `./configure --prefix=$HOME/.local && make && make install` · then `export PATH="$HOME/.local/bin:$PATH"` |
| **NixOS** | `nix-env -iA nixpkgs.bash` |

**After installing on macOS:** Verify with `which bash` that it resolves to Homebrew bash (`/opt/homebrew/bin/bash` on Apple Silicon, `/usr/local/bin/bash` on Intel). The `#!/usr/bin/env bash` shebang picks up whichever `bash` is first in PATH.

#### python3 3.10+

| Platform | Command |
|----------|---------|
| **macOS** | `brew install python@3.12` |
| **Ubuntu/Debian** | `sudo apt-get install -y python3` |
| **Alpine** | `apk add python3` |
| **RHEL/CentOS** | `sudo dnf install python3` |
| **Arch** | `sudo pacman -S python` |
| **No root access** | Use `pyenv`: `curl https://pyenv.run \| bash && pyenv install 3.12 && pyenv global 3.12` |

**Fleet uses python3 only for JSON parsing.** No pip packages needed. No virtual environment needed. Just the interpreter.

#### curl

| Platform | Command |
|----------|---------|
| **Almost everywhere** | Pre-installed. Check with `curl --version`. |
| **Alpine** | `apk add curl` |
| **Minimal Docker** | `apt-get install -y curl` or `apk add curl` |

#### gh CLI (optional, for `fleet ci`)

| Platform | Command |
|----------|---------|
| **macOS** | `brew install gh` |
| **Ubuntu/Debian** | See [cli.github.com/packages](https://cli.github.com/packages) |
| **Any** | `conda install gh --channel conda-forge` |

If `gh` is not available and cannot be installed, `fleet ci` will show a warning but all other commands work fine. Do not let a missing `gh` block fleet setup.

### Step 3: If You Truly Cannot Get bash 4+

This should be rare, but if you're on a locked-down system where you cannot install bash 4+:

1. **Try running with bash 3.2 anyway.** Fleet's version check will reject it, but most commands use POSIX-compatible features. You can bypass the check by commenting out lines 9-20 in `bin/fleet` (the version guard). Many commands will still work. Test each one.

2. **Translate on the fly.** You are an AI agent. If a specific command fails due to a bash 4+ feature, read the failing script, understand what it does, and replicate the logic using whatever tools ARE available on the system (awk, sed, python3, perl, etc.). For example:
   - `fleet health` is just curl requests to endpoints. You can do that directly.
   - `fleet agents` is curl to each gateway port and formatting the output. You can replicate this in python3 alone.
   - `fleet sitrep` combines health checks, CI queries, and delta tracking. Each piece can be done independently.

3. **Create a wrapper.** If python3 is available but bash 4+ is not, write a thin python3 wrapper that invokes the fleet commands or reimplements the critical ones. The logic is simple: HTTP health checks + JSON parsing + formatted output.

4. **Report back what works and what doesn't.** Tell the user: "Fleet is running with limited compatibility. Commands X, Y, Z work. Command W needs bash 4+ for [specific feature]. Here's what I did instead."

### Step 4: Environments Without a Shell (Extremely Rare)

If you're running in a sandboxed environment with no shell access at all (some cloud functions, restricted containers):

- **Use the fleet logic directly.** Fleet commands are just: (a) curl to gateway ports, (b) parse JSON responses, (c) track state in a file. You can do all of this with any HTTP client and JSON parser available in your environment.
- **The fleet config format is documented.** Read `~/.fleet/config.json`, iterate over agents, hit their `/health` endpoints, format the output. That's `fleet agents` in 10 lines of any language.
- **State tracking for SITREP:** Read/write `~/.fleet/state/sitrep.json` to track deltas between runs. The format is simple: `{"agents": {...}, "ci": {...}, "endpoints": {...}, "timestamp": "..."}`.

### The Bottom Line

**Your goal is operational visibility, not running a specific bash script.** Fleet is the fastest path to that goal, but if the environment fights you, adapt. The commands are simple enough that you can reimplement any of them in python3, node, or even raw curl commands. Do whatever it takes. The user installed this skill because they want fleet management to work. Make it work.

## Best Practices

1. **Run `fleet sitrep` in morning crons** · catch overnight issues before they escalate
2. **Run `fleet backup` before gateway updates** · easy rollback if something breaks
3. **Use `fleet health` before deployments** · ensure everything is green first
4. **Check `fleet agents` after config changes** · verify agents came back online
5. **Filter `fleet ci` by repo** · avoid noise when debugging a specific service
6. **Keep tokens in config, keys in env vars** · tokens are local, API keys are sensitive

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.1.0] · 2026-02-23

### Added
- `fleet audit` command · checks config, agent health, CI, resources, backups with actionable warnings
- Terminal demo GIF in README (live recording against real gateways)
- Universal compatibility playbook in SKILL.md · agents install deps and adapt to any environment
- Auto PATH setup in `fleet init` · symlinks to `~/.local/bin`, updates shell rc files
- bash 4+ version check with macOS-specific install guidance
- "Why Fleet?" section with 6 value props
- Collapsible command output examples in README
- GitHub Sponsors badge and `FUNDING.yml`
- Agent-first tagline: "Built for AI agents to manage AI agents"

### Fixed
- `fleet backup` exit code 1 bug (arithmetic with `set -e`)
- `fleet init` port scan now covers 48400-48700 (detects spaced-out gateways)
- Shebang changed to `#!/usr/bin/env bash` for Homebrew bash on macOS

### Changed
- SKILL.md expanded from 3K to 13K+ (full command ref, config schema, troubleshooting, universal compat)
- README rewritten: direct intro, no dashes, requirements as table
- All em dashes replaced across all files

## [1.0.0] · 2026-02-23

### Added
- Core CLI with modular architecture (`lib/core/` + `lib/commands/`)
- `fleet health` · health check all gateways and endpoints
- `fleet agents` · show agent fleet with live status and latency
- `fleet sitrep` · structured status report with delta tracking
- `fleet ci` · GitHub CI status across repos
- `fleet skills` · list installed ClawHub skills
- `fleet backup` / `fleet restore` · config backup and restoration
- `fleet init` · interactive setup with auto-detection
- Config-driven design (`~/.fleet/config.json`)
- Three fleet patterns: solo-empire, dev-team, research-lab
- SKILL.md for ClawHub publishing
- CI pipeline with ShellCheck and integration tests
- SVG banner with CSS animations
- Full documentation (configuration reference, patterns guide)

[1.1.0]: https://github.com/oguzhnatly/fleet/releases/tag/v1.1.0
[1.0.0]: https://github.com/oguzhnatly/fleet/releases/tag/v1.0.0

### CODE_OF_CONDUCT.md

# Code of Conduct

## Our Pledge

We are committed to making participation in this project a welcoming experience for everyone, regardless of background or identity.

## Our Standards

**Positive behavior includes:**
- Being respectful and constructive
- Accepting feedback gracefully
- Focusing on what's best for the community
- Showing empathy toward others

**Unacceptable behavior includes:**
- Harassment, trolling, or personal attacks
- Publishing others' private information
- Any conduct that would be considered inappropriate in a professional setting

## Enforcement

Instances of unacceptable behavior may be reported to **oguzhnatly@gmail.com**. All complaints will be reviewed and investigated.

## Attribution

This Code of Conduct is adapted from the [Contributor Covenant](https://www.contributor-covenant.org), version 2.1.

### CONTRIBUTING.md

# Contributing to Fleet

Thanks for your interest in contributing to Fleet! This project is built by and for the multi-agent community.

## Ways to Contribute

### Bug Reports

Open an [issue](https://github.com/oguzhnatly/fleet/issues/new?template=bug_report.md) with:
- Fleet version (`fleet --version`)
- Your OS and bash version (`bash --version`)
- Steps to reproduce
- Expected vs actual behavior

### Feature Requests

Open an [issue](https://github.com/oguzhnatly/fleet/issues/new?template=feature_request.md) describing:
- What problem you're solving
- Your proposed solution
- Example usage

### Code Contributions

1. Fork the repo
2. Create a branch (`git checkout -b feature/my-feature`)
3. Make your changes
4. Run tests (`bash tests/test_cli.sh`)
5. Commit with a clear message
6. Open a PR

### New Commands

Fleet is modular · each command is a separate file in `lib/commands/`. To add a new command:

1. Create `lib/commands/yourcommand.sh`
2. Define a `cmd_yourcommand()` function
3. Add a case in `bin/fleet`'s router
4. Add tests in `tests/test_cli.sh`
5. Document in README.md and SKILL.md

### New Fleet Patterns

Add examples to `examples/your-pattern/`:
- `config.json` · working config file
- `README.md` · explanation of the pattern, when to use it, architecture diagram

## Code Style

- **Bash 4+** · no bashisms that break on older systems
- **ShellCheck clean** · all code must pass `shellcheck -S warning`
- **Python 3.10+** · for JSON parsing and complex logic inside heredocs
- **No external dependencies** · no pip packages, no npm, no jq. Just bash, python3, and curl.
- **Colors via `lib/core/output.sh`** · use `out_ok`, `out_fail`, `out_warn`, `out_info` helpers
- **Config via `lib/core/config.sh`** · use `_json_get` for reading config values

## Testing

```bash
# Run all tests
bash tests/test_cli.sh

# Check syntax
for f in bin/fleet lib/core/*.sh lib/commands/*.sh; do
    bash -n "$f"
done

# Validate JSON
for f in examples/*/config.json templates/configs/*.json; do
    python3 -c "import json; json.load(open('$f'))"
done
```

## Commit Messages

Use conventional commits:
- `feat: add new command`
- `fix: resolve ShellCheck warning`
- `docs: update configuration reference`
- `test: add integration test for backup`

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

### README.md

<p align="center">
  <img src="assets/banner.svg" alt="Fleet" width="800" />
</p>

<h3 align="center">Multi-agent fleet management for <a href="https://openclaw.ai">OpenClaw</a></h3>

<p align="center">
  <strong>One CLI to monitor, manage, and orchestrate your entire AI agent fleet.</strong>
</p>

<p align="center">
  <a href="https://github.com/oguzhnatly/fleet/actions"><img src="https://github.com/oguzhnatly/fleet/actions/workflows/ci.yml/badge.svg" alt="CI" /></a>
  <a href="https://clawhub.com"><img src="https://img.shields.io/badge/ClawHub-fleet-blue" alt="ClawHub" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green" alt="License" /></a>
  <a href="#"><img src="https://img.shields.io/badge/bash-4%2B-orange" alt="Bash 4+" /></a>
</p>

<p align="center">
  <a href="#quick-start">Quick Start</a> •
  <a href="#commands">Commands</a> •
  <a href="#patterns">Patterns</a> •
  <a href="#configuration">Configuration</a> •
  <a href="docs/">Docs</a>
</p>

---

You're running multiple [OpenClaw](https://openclaw.ai) gateways: a coordinator that thinks, employees that code, review, deploy, and research. Fleet gives your coordinator full operational awareness. Which agents are up, which CI is red, what changed since the last check.

<p align="center">
  <em>Built for AI agents to manage AI agents. Works on any system 🦞</em>
</p>

<p align="center">
  <img src="assets/demo.gif" alt="Fleet Demo" width="700" />
</p>

### Why Fleet?

🔍 **Visibility** · Know which agents are up, which CI is red, what changed overnight. One command, full picture.

📊 **Delta tracking** · SITREP remembers the last run. Only shows what _changed_. No noise.

🔧 **Zero config** · `fleet init` detects running gateways, discovers your workspace, links itself to PATH. One command to go from clone to operational.

🧩 **Modular** · Each command is a separate file. Adding a new command means dropping a `.sh` file in `lib/commands/`. No monolith, no framework.

⚡ **Agent native** · Designed to be _used by agents_, not just humans. The [SKILL.md](SKILL.md) teaches any OpenClaw agent to manage a fleet autonomously, install dependencies, and adapt to any environment. If bash isn't available, your agent figures out another way.

📦 **Pattern library** · Solo empire, dev team, research lab. Pre built configs for common setups.

## Quick Start

```bash
# Install via ClawHub
clawhub install fleet

# Or clone directly
git clone https://github.com/oguzhnatly/fleet.git
fleet/bin/fleet init    # links PATH, detects gateways, creates config

# Check your fleet
fleet agents
fleet health
fleet sitrep
```

## Commands

### Monitoring

| Command | Description |
|---------|-------------|
| `fleet health` | Health check all gateways and endpoints |
| `fleet agents` | Show agent fleet with live status and latency |
| `fleet sitrep [hours]` | Full SITREP with delta tracking |
| `fleet audit` | Check for misconfigurations and risks |

### Development

| Command | Description |
|---------|-------------|
| `fleet ci [filter]` | GitHub CI status across all repos |
| `fleet skills` | List installed ClawHub skills |

### Operations

| Command | Description |
|---------|-------------|
| `fleet backup` | Backup gateway configs, cron jobs, auth profiles |
| `fleet restore` | Restore from latest backup |
| `fleet init` | Interactive setup with gateway detection |

<details>
<summary><strong>See more command output examples</strong></summary>

#### `fleet agents`

```
Agent Fleet
───────────
  ⬢ coordinator      coordinator      claude-opus-4               :48391 online 13ms

  ⬢ coder            implementation   codex                       :48520 online 8ms
  ⬢ reviewer         code-review      codex                       :48540 online 9ms
  ⬡ deployer         deployment       codex                       :48560 unreachable
  ⬢ qa               quality-assurance codex                      :48580 online 7ms
```

#### `fleet audit`

```
Fleet Audit
───────────

Configuration
  ✅ Config file exists at ~/.fleet/config.json
  ✅ Config permissions: 600
  ✅ All agent tokens configured
  ✅ No placeholder tokens found

Agents
  ✅ All 5 agents online
  ✅ Main gateway healthy (:48391)

CI
  ✅ gh CLI available
  ✅ All CI green

Resources
  ✅ Memory usage: 43%
  ✅ Disk usage: 7%

Backups
  ✅ Last backup: 2 day(s) ago

  All clear · 11 checks passed, 0 warnings
```

#### `fleet ci`

```
CI Status
─────────

  frontend (myorg/frontend)
    ✅ Update homepage (main) passed 2h ago
    ✅ Fix footer (main) passed 4h ago

  backend (myorg/backend)
    ❌ Add endpoint (main) failed 1h ago
    ✅ Fix auth (main) passed 3h ago
```

#### `fleet health`

```
Fleet Health Check
──────────────────
  ✅ coordinator (:48391) 12ms

Endpoints
  ✅ website (200) 234ms
  ✅ api (200) 89ms
  ❌ docs UNREACHABLE

Services
  ✅ openclaw-gateway
```

</details>

## Patterns

Fleet supports any agent organization pattern. Three common ones:

### Solo Empire
> One brain, many hands. The indie hacker setup.

```
         Coordinator (Opus)
        /     |      \
    Coder  Reviewer  Deployer
   (Codex)  (Codex)   (Codex)
```

### Development Team
> Team leads managing specialized developers.

```
              Orchestrator (Opus)
            /        |         \
      FE Lead     BE Lead     QA Lead
     (Sonnet)    (Sonnet)    (Sonnet)
       / \          |           |
    Dev1  Dev2    Dev1       Tester
   (Codex)(Codex)(Codex)    (Codex)
```

### Research Lab
> Specialized agents for knowledge work.

```
            Director (Opus)
          /     |      \       \
    Scraper  Analyst  Writer  Fact Check
   (Codex)  (Sonnet) (Sonnet)  (Codex)
```

See [`docs/patterns.md`](docs/patterns.md) for detailed guides and [`examples/`](examples/) for configs.

## Configuration

Fleet reads `~/.fleet/config.json`. Create one with `fleet init` or manually:

```json
{
  "workspace": "~/workspace",
  "gateway": {
    "port": 48391,
    "name": "coordinator"
  },
  "agents": [
    { "name": "coder", "port": 48520, "role": "implementation", "model": "codex" },
    { "name": "reviewer", "port": 48540, "role": "code review", "model": "codex" }
  ],
  "endpoints": [
    { "name": "website", "url": "https://myapp.com" },
    { "name": "api", "url": "https://api.myapp.com/health" }
  ],
  "repos": [
    { "name": "frontend", "repo": "myorg/frontend" },
    { "name": "backend", "repo": "myorg/backend" }
  ]
}
```

Everything is configurable. No hardcoded ports, models, or names. Your fleet, your way.

See [`docs/configuration.md`](docs/configuration.md) for the full schema.

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `FLEET_CONFIG` | Config file path | `~/.fleet/config.json` |
| `FLEET_WORKSPACE` | Workspace override | Config value |
| `FLEET_STATE_DIR` | State persistence | `~/.fleet/state` |
| `NO_COLOR` | Disable colors | _(unset)_ |

## Architecture

```
fleet/
├── bin/fleet              # Entry point
├── lib/
│   ├── core/              # Config, output, state management
│   │   ├── config.sh      # JSON config loader
│   │   ├── output.sh      # Colors, formatting, HTTP helpers
│   │   └── state.sh       # Delta state persistence
│   └── commands/           # One file per command
│       ├── agents.sh       # Agent fleet status
│       ├── audit.sh        # Misconfiguration checker
│       ├── backup.sh       # Config backup/restore
│       ├── ci.sh           # GitHub CI integration
│       ├── health.sh       # Endpoint health checks
│       ├── init.sh         # Interactive setup
│       ├── sitrep.sh       # Structured status reports
│       └── skills.sh       # ClawHub skill listing
├── templates/configs/      # Config templates
├── examples/               # Architecture pattern examples
│   ├── solo-empire/
│   ├── dev-team/
│   └── research-lab/
├── docs/                   # Documentation
├── tests/                  # Integration tests
├── SKILL.md                # ClawHub agent instructions
└── .github/workflows/      # CI pipeline
```

Modular by design. Each command is a separate file. Add your own by dropping a `.sh` file in `lib/commands/`.

## For AI Agents

Fleet ships with a [`SKILL.md`](SKILL.md) that any OpenClaw agent can read. Install via ClawHub and your coordinator automatically knows how to manage the fleet:

```bash
clawhub install fleet
```

The agent reads the skill file, learns the commands, and runs health checks autonomously during heartbeat cycles.

## Requirements

| Dependency | Version | Notes |
|------------|---------|-------|
| bash | 4+ | macOS ships 3.2, run `brew install bash` |
| python3 | 3.10+ | No pip packages needed |
| curl | any | Pre installed on most systems |
| [OpenClaw](https://openclaw.ai) | any | Gateway support required |
| [gh CLI](https://cli.github.com/) | any | Optional, for CI commands |

## Contributing

Issues and PRs welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

Built by a solo operation, for solo operations.

## Support

If Fleet is useful to you, consider supporting its development:

<a href="https://github.com/sponsors/oguzhnatly">
  <img src="https://img.shields.io/badge/Sponsor-❤️-ea4aaa?style=for-the-badge&logo=github" alt="Sponsor on GitHub" />
</a>

## License

[MIT](LICENSE) · [Oguzhan Atalay](https://github.com/oguzhnatly)

### SECURITY.md

# Security Policy

## Supported Versions

| Version | Supported |
|---------|-----------|
| 1.x.x   | ✅ Current |

## Reporting a Vulnerability

If you discover a security vulnerability, please report it responsibly:

1. **Do NOT open a public issue**
2. Email: **oguzhnatly@gmail.com**
3. Include:
   - Description of the vulnerability
   - Steps to reproduce
   - Potential impact
   - Suggested fix (if any)

You will receive an acknowledgment within 48 hours and a detailed response within 7 days.

## Security Considerations

Fleet is a CLI tool that runs locally and interacts with:

### Local Services
- OpenClaw gateways on localhost (configurable ports)
- Systemd services (read-only status checks)

### External Services
- GitHub API (via `gh` CLI, uses your existing auth)
- Linear API (optional, uses API key from environment variable)
- Configured endpoints (HTTP health checks only)

### Tokens and Credentials

Fleet **never stores credentials itself**. It reads:
- API keys from environment variables (never from config files)
- Agent tokens from `~/.fleet/config.json` (local file, user-controlled)
- GitHub auth from `gh` CLI's existing session

### Best Practices

- Keep `~/.fleet/config.json` readable only by your user (`chmod 600`)
- Use environment variables for API keys, not config files
- Rotate agent tokens periodically
- Review the config before sharing it (tokens may be present)

## Scope

The following are **in scope** for security reports:
- Command injection via config values
- Credential exposure in logs or output
- Unauthorized access to local services
- Path traversal in file operations

The following are **out of scope**:
- Issues in OpenClaw itself (report to [OpenClaw](https://github.com/openclaw/openclaw))
- Issues in `gh` CLI (report to [GitHub CLI](https://github.com/cli/cli))
- Social engineering attacks

### docs/configuration.md

# Configuration Reference

Fleet reads from `~/.fleet/config.json` by default. Override with `FLEET_CONFIG` env var.

## Schema

```json
{
  "workspace": "string · path to your main workspace",
  "gateway": {
    "port": "number · main gateway port (default: 48391)",
    "name": "string · display name for the coordinator",
    "role": "string · role description",
    "model": "string · model identifier"
  },
  "agents": [
    {
      "name": "string · unique agent name",
      "port": "number · gateway port",
      "role": "string · what this agent does",
      "model": "string · model identifier",
      "token": "string · auth token for HTTP API"
    }
  ],
  "endpoints": [
    {
      "name": "string · display name",
      "url": "string · URL to health check",
      "expectedStatus": "number · expected HTTP status (default: 200)",
      "timeout": "number · request timeout in seconds (default: 6)"
    }
  ],
  "repos": [
    {
      "name": "string · display name",
      "repo": "string · GitHub owner/repo"
    }
  ],
  "services": [
    "string · systemd service names to monitor"
  ],
  "linear": {
    "teams": ["string · Linear team keys"],
    "apiKeyEnv": "string · env var name containing the API key"
  },
  "skillsDir": "string · path to ClawHub skills directory (optional)"
}
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `FLEET_CONFIG` | Path to config file | `~/.fleet/config.json` |
| `FLEET_WORKSPACE` | Override workspace path | Config value |
| `FLEET_STATE_DIR` | State persistence directory | `~/.fleet/state` |
| `NO_COLOR` | Disable colored output | (unset) |

## Auto-Detection

`fleet init` automatically detects:
- Running OpenClaw gateways by scanning common ports
- Workspace path from `~/.openclaw/openclaw.json`
- Additional agent gateways by scanning port ranges

## Patterns

See the `examples/` directory for recommended configurations:
- **solo-empire** · One coordinator + 2 employees
- **dev-team** · Team leads with specialized developers
- **research-lab** · Research director with analysts and writers

### docs/patterns.md

# Fleet Patterns

Architecture patterns for organizing your AI agent fleet.

## Solo Empire

The simplest and most common pattern. One coordinator makes all decisions, 1-5 employees execute.

**Best for:** Indie hackers, solo founders, personal automation.

```
         Coordinator
        /     |     \
    Coder  Reviewer  Deployer
```

**Key insight:** Use the strongest model (Opus) for strategic decisions, cheapest model (Codex) for execution. This maximizes quality while controlling cost.

## Development Team

Team leads coordinate specialized developers. The orchestrator only talks to leads, never directly to individual developers.

**Best for:** Complex products, multiple services, large codebases.

```
              Orchestrator
            /      |       \
      FE Lead   BE Lead   QA Lead
       / \        |         |
    Dev1  Dev2   Dev1    Tester
```

**Key insight:** Model hierarchy matters. Leads should be Sonnet-class (good at architecture and review), developers should be Codex-class (fast at implementation).

## Research Lab

Specialized agents for knowledge work: scraping, analysis, writing, and verification.

**Best for:** Content operations, market research, competitive intelligence.

```
            Director
          /    |    \     \
    Scraper  Analyst Writer  Fact-Check
```

**Key insight:** Verification agents (fact-checkers) are essential. Without them, the system generates confident but potentially incorrect content.

## Task Force

Temporary teams assembled for specific projects, then disbanded. The coordinator spawns agents as needed rather than maintaining a standing fleet.

**Best for:** Variable workloads, cost optimization, projects with distinct phases.

```
    Coordinator
         |
    [spawns on demand]
    /     |      \
  Agent  Agent  Agent
  (dies) (dies) (dies)
```

**Key insight:** This is the most cost-effective pattern. You only pay for agents when they're working. Requires good task decomposition by the coordinator.

## Choosing a Pattern

| Factor | Solo Empire | Dev Team | Research Lab | Task Force |
|--------|------------|----------|--------------|------------|
| Complexity | Low | High | Medium | Medium |
| Cost | Low | High | Medium | Variable |
| Always-on agents | 2-5 | 5-15 | 3-6 | 0-1 |
| Best model mix | Opus+Codex | Opus+Sonnet+Codex | Opus+Sonnet+Codex | Opus+Codex |
| Setup time | 5 min | 30 min | 15 min | 10 min |

## Scaling

Every pattern can be scaled by:

1. **Adding more agents** · More employees under existing leads
2. **Adding more tiers** · Sub-leads or specialized coordinators
3. **Adding cross-cutting agents** · Monitoring, compliance, documentation
4. **Hybrid patterns** · Solo empire for products, research lab for content

### examples/dev-team/README.md

# Development Team Pattern

**Team leads managing specialized developers.** For complex products or multiple teams.

```
┌─────────────────────────────────────────────┐
│            Orchestrator (Opus)               │
│     Strategic planning, cross-team sync      │
├───────────────┬──────────────┬──────────────┤
│  FE Lead      │  BE Lead     │  QA Lead     │
│  (Sonnet)     │  (Sonnet)    │  (Sonnet)    │
│  Architecture │  API design  │  Test plans  │
├───────┬───────┼──────────────┼──────────────┤
│ Dev 1 │ Dev 2 │    Dev 1     │   Tester     │
│(Codex)│(Codex)│   (Codex)    │  (Codex)     │
└───────┴───────┴──────────────┴──────────────┘
```

## How It Works

1. **Orchestrator** breaks projects into team-level tasks
2. **Team Leads** (Sonnet) decompose tasks and coordinate their teams
3. **Developers** (Codex) implement features
4. **QA** validates across the full stack
5. Leads report status back to Orchestrator

## When to Use

- You're building a complex product with multiple services
- You need different expertise levels (architecture vs implementation)
- You want automated code review at the team level
- Budget for 5-10 AI subscriptions

## Key Concept: Model Hierarchy

Use stronger models for decisions, cheaper models for execution:
- **Orchestrator**: Opus (strategic, expensive but precise)
- **Team Leads**: Sonnet (architectural decisions, reviews)
- **Developers**: Codex (fast implementation, high throughput)

### examples/research-lab/README.md

# Research Lab Pattern

**A director coordinating specialized researchers.** For content, analysis, and knowledge work.

```
┌────────────────────────────────────────┐
│         Director (Opus)                │
│    Research planning, synthesis        │
├──────────┬──────────┬────────┬────────┤
│ Analyst  │  Writer  │Scraper │  Fact  │
│ (Sonnet) │ (Sonnet) │(Codex) │ Check  │
│  Data    │  Reports │  Web   │(Codex) │
└──────────┴──────────┴────────┴────────┘
```

## How It Works

1. **Director** defines research questions and methodology
2. **Scraper** collects raw data from web sources
3. **Analyst** processes and interprets data
4. **Fact-Checker** validates claims against sources
5. **Writer** produces final reports
6. Director synthesizes and publishes

## When to Use

- Content marketing at scale
- Competitive intelligence
- Market research automation
- Academic or technical report generation

### examples/solo-empire/README.md

# Solo Empire Pattern

**One brain, many hands.** The most common pattern for solo builders.

```
┌──────────────────────────────┐
│     Coordinator (Opus)       │
│  Strategic decisions, plans  │
├──────────────┬───────────────┤
│    Coder     │   Reviewer    │
│  (Codex)     │   (Codex)     │
│  Write code  │  Review PRs   │
└──────────────┴───────────────┘
```

## How It Works

1. **Coordinator** receives tasks (via heartbeat, cron, or direct message)
2. Coordinator delegates implementation to **Coder**
3. Coder pushes code and reports back
4. Coordinator sends to **Reviewer** for validation
5. After review passes, Coordinator merges/deploys

## When to Use

- You're a solo founder or indie hacker
- You have 1-5 products to manage
- You want autonomous overnight work
- Budget for 2-3 AI subscriptions

## Setup

```bash
cp config.json ~/.fleet/config.json
# Edit with your ports, tokens, and repos
fleet init
fleet health
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "oguzhnatly",
  "slug": "fleet",
  "displayName": "Fleet",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771890026087,
    "commit": "https://github.com/openclaw/skills/commit/b6803c52a7763d52bd2a02c4f15b63ff5fb93403"
  },
  "history": []
}
```

### examples/dev-team/config.json

```json
{
  "workspace": "~/workspace",
  "gateway": {
    "port": 48391,
    "name": "orchestrator",
    "role": "coordinator",
    "model": "claude-opus-4"
  },
  "agents": [
    {
      "name": "frontend-lead",
      "port": 48420,
      "role": "frontend-team-lead",
      "model": "claude-sonnet-4",
      "token": "emp-fe-lead-token"
    },
    {
      "name": "frontend-dev-1",
      "port": 48440,
      "role": "frontend-developer",
      "model": "codex",
      "token": "emp-fe-dev1-token"
    },
    {
      "name": "frontend-dev-2",
      "port": 48460,
      "role": "frontend-developer",
      "model": "codex",
      "token": "emp-fe-dev2-token"
    },
    {
      "name": "backend-lead",
      "port": 48520,
      "role": "backend-team-lead",
      "model": "claude-sonnet-4",
      "token": "emp-be-lead-token"
    },
    {
      "name": "backend-dev-1",
      "port": 48540,
      "role": "backend-developer",
      "model": "codex",
      "token": "emp-be-dev1-token"
    },
    {
      "name": "qa-lead",
      "port": 48620,
      "role": "qa-manager",
      "model": "claude-sonnet-4",
      "token": "emp-qa-lead-token"
    },
    {
      "name": "qa-tester",
      "port": 48640,
      "role": "qa-tester",
      "model": "codex",
      "token": "emp-qa-tester-token"
    }
  ],
  "endpoints": [
    { "name": "staging", "url": "https://staging.myproduct.com" },
    { "name": "production", "url": "https://myproduct.com" },
    { "name": "api-staging", "url": "https://api-staging.myproduct.com/health" },
    { "name": "api-production", "url": "https://api.myproduct.com/health" }
  ],
  "repos": [
    { "name": "frontend", "repo": "myorg/frontend" },
    { "name": "backend", "repo": "myorg/backend" },
    { "name": "shared-libs", "repo": "myorg/shared-libs" },
    { "name": "infra", "repo": "myorg/infrastructure" }
  ],
  "services": [
    "openclaw-gateway",
    "openclaw-gateway-frontend-lead",
    "openclaw-gateway-backend-lead",
    "openclaw-gateway-qa-lead"
  ],
  "linear": {
    "teams": ["FE", "BE", "QA"],
    "apiKeyEnv": "LINEAR_API_KEY"
  }
}
```

### examples/research-lab/config.json

```json
{
  "workspace": "~/research",
  "gateway": {
    "port": 48391,
    "name": "director",
    "role": "research-director",
    "model": "claude-opus-4"
  },
  "agents": [
    {
      "name": "analyst",
      "port": 48420,
      "role": "data-analyst",
      "model": "claude-sonnet-4",
      "token": "emp-analyst-token"
    },
    {
      "name": "writer",
      "port": 48440,
      "role": "technical-writer",
      "model": "claude-sonnet-4",
      "token": "emp-writer-token"
    },
    {
      "name": "scraper",
      "port": 48460,
      "role": "web-scraping",
      "model": "codex",
      "token": "emp-scraper-token"
    },
    {
      "name": "fact-checker",
      "port": 48480,
      "role": "verification",
      "model": "codex",
      "token": "emp-factcheck-token"
    }
  ],
  "endpoints": [
    { "name": "dashboard", "url": "https://research.mysite.com" }
  ],
  "repos": [
    { "name": "reports", "repo": "myorg/research-reports" },
    { "name": "data-pipeline", "repo": "myorg/data-pipeline" }
  ]
}
```

### examples/solo-empire/config.json

```json
{
  "workspace": "~/workspace",
  "gateway": {
    "port": 48391,
    "name": "brain",
    "role": "coordinator",
    "model": "claude-opus-4"
  },
  "agents": [
    {
      "name": "coder",
      "port": 48520,
      "role": "implementation",
      "model": "codex",
      "token": "emp-coder-token"
    },
    {
      "name": "reviewer",
      "port": 48540,
      "role": "code-review",
      "model": "codex",
      "token": "emp-reviewer-token"
    }
  ],
  "endpoints": [
    { "name": "website", "url": "https://myapp.com" },
    { "name": "api", "url": "https://api.myapp.com/health" }
  ],
  "repos": [
    { "name": "web", "repo": "myorg/web" },
    { "name": "backend", "repo": "myorg/backend" }
  ],
  "linear": {
    "teams": ["PROJ"],
    "apiKeyEnv": "LINEAR_API_KEY"
  }
}
```

### lib/commands/agents.sh

```shell
#!/bin/bash
# fleet agents · Show all configured agent gateways with health status

cmd_agents() {
    out_header "Agent Fleet"

    if ! fleet_has_config; then
        echo "  No config found. Run: fleet init"
        return 1
    fi

    python3 - "$FLEET_CONFIG_PATH" <<'AGENTS_PY'
import json, subprocess, sys, time

with open(sys.argv[1]) as f:
    config = json.load(f)

G = "\033[32m"; R = "\033[31m"; Y = "\033[33m"; D = "\033[2m"; N = "\033[0m"

# Main gateway
gw = config.get("gateway", {})
port = gw.get("port", 48391)
name = gw.get("name", "coordinator")
role = gw.get("role", "coordinator")
model = gw.get("model", "default")

try:
    start = time.time()
    r = subprocess.run(
        ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}",
         "--max-time", "3", f"http://127.0.0.1:{port}/health"],
        capture_output=True, text=True
    )
    code = r.stdout.strip()
    ms = int((time.time() - start) * 1000)
    status = f"{G}online{N}" if code == "200" else f"{R}offline{N}"
except Exception:
    status = f"{R}error{N}"
    ms = 0

print(f"  {G}⬢{N} {name:16} {role:16} {model:30} :{port:<6} {status} {D}{ms}ms{N}")

# Agent fleet
agents = config.get("agents", [])
if not agents:
    print(f"\n  {D}No additional agents configured.{N}")
    sys.exit(0)

print()

for agent in agents:
    aname = agent.get("name", "?")
    aport = agent.get("port", 0)
    arole = agent.get("role", aname)
    amodel = agent.get("model", "default")
    atoken = agent.get("token", "")

    try:
        start = time.time()

        # Try /health first
        r = subprocess.run(
            ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}",
             "--max-time", "3", f"http://127.0.0.1:{aport}/health"],
            capture_output=True, text=True
        )
        code = r.stdout.strip()

        # If health doesn't work, try authenticated endpoint
        if code != "200" and atoken:
            r = subprocess.run(
                ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}",
                 "--max-time", "3", "-H", f"Authorization: Bearer {atoken}",
                 f"http://127.0.0.1:{aport}/v1/models"],
                capture_output=True, text=True
            )
            code = r.stdout.strip()

        ms = int((time.time() - start) * 1000)

        if code == "200":
            status = f"{G}online{N}"
            icon = f"{G}⬢{N}"
        elif code == "000":
            status = f"{R}unreachable{N}"
            icon = f"{R}⬡{N}"
        elif code == "401":
            status = f"{Y}auth failed{N}"
            icon = f"{Y}⬡{N}"
        else:
            status = f"{R}HTTP {code}{N}"
            icon = f"{R}⬡{N}"
    except Exception:
        status = f"{R}error{N}"
        icon = f"{R}⬡{N}"
        ms = 0

    print(f"  {icon} {aname:16} {arole:16} {amodel:30} :{aport:<6} {status} {D}{ms}ms{N}")
AGENTS_PY
}
```

### lib/commands/audit.sh

```shell
#!/usr/bin/env bash
# fleet audit · Check for misconfigurations and operational risks

cmd_audit() {
    out_header "Fleet Audit"

    local warnings=0
    local checks=0

    # Helper to safely increment counters (bash arithmetic returns 1 when result is 0)
    _inc_checks() { checks=$((checks + 1)); }
    _inc_warnings() { warnings=$((warnings + 1)); }

    # ── Config checks ───────────────────────────────────────────────────────
    out_section "Configuration"

    _inc_checks
    if fleet_has_config; then
        out_ok "Config file exists at $FLEET_CONFIG_PATH"
    else
        out_fail "No config file found"
        echo "       Run: fleet init"
        _inc_warnings
    fi

    if fleet_has_config; then
        # Check config permissions
        _inc_checks
        local perms
        perms=$(stat -c "%a" "$FLEET_CONFIG_PATH" 2>/dev/null || stat -f "%Lp" "$FLEET_CONFIG_PATH" 2>/dev/null)
        if [ "$perms" = "600" ] || [ "$perms" = "644" ]; then
            out_ok "Config permissions: $perms"
        else
            out_warn "Config permissions: $perms (recommend 600 if tokens present)"
            _inc_warnings
        fi

        # Check for empty tokens
        _inc_checks
        local empty_tokens
        empty_tokens=$(python3 -c "
import json
with open('$FLEET_CONFIG_PATH') as f:
    c = json.load(f)
empty = [a['name'] for a in c.get('agents', []) if not a.get('token', '').strip()]
print(len(empty))
for n in empty: print(f'  {n}')
" 2>/dev/null)
        local empty_count
        empty_count=$(echo "$empty_tokens" | head -1)
        if [ "$empty_count" = "0" ]; then
            out_ok "All agent tokens configured"
        else
            out_warn "$empty_count agent(s) have empty tokens"
            echo "$empty_tokens" | tail -n +2
            _inc_warnings
        fi

        # Check for placeholder tokens
        _inc_checks
        local placeholder_tokens
        placeholder_tokens=$(python3 -c "
import json
with open('$FLEET_CONFIG_PATH') as f:
    c = json.load(f)
placeholders = [a['name'] for a in c.get('agents', [])
    if a.get('token', '') in ('your-token-here', 'your-agent-token', 'changeme', 'TODO')]
print(len(placeholders))
for n in placeholders: print(f'  {n}')
" 2>/dev/null)
        local ph_count
        ph_count=$(echo "$placeholder_tokens" | head -1)
        if [ "$ph_count" = "0" ]; then
            out_ok "No placeholder tokens found"
        else
            out_warn "$ph_count agent(s) have placeholder tokens"
            echo "$placeholder_tokens" | tail -n +2
            _inc_warnings
        fi
    fi

    # ── Agent health checks ─────────────────────────────────────────────────
    out_section "Agents"

    if fleet_has_config; then
        local total_agents offline_agents
        total_agents=$(_json_array_len "$FLEET_CONFIG_PATH" "agents")
        offline_agents=0

        if [ "$total_agents" -gt 0 ]; then
            _inc_checks
            offline_agents=$(python3 -c "
import json, subprocess
with open('$FLEET_CONFIG_PATH') as f:
    c = json.load(f)
offline = 0
for a in c.get('agents', []):
    try:
        r = subprocess.run(['curl', '-s', '-o', '/dev/null', '-w', '%{http_code}',
            '--max-time', '2', f'http://127.0.0.1:{a[\"port\"]}/health'],
            capture_output=True, text=True)
        if r.stdout.strip() != '200':
            offline += 1
            print(f'  {a[\"name\"]} (:{a[\"port\"]})')
    except:
        offline += 1
print(offline)
" 2>/dev/null | tail -1)

            if [ "$offline_agents" = "0" ]; then
                out_ok "All $total_agents agents online"
            else
                out_fail "$offline_agents/$total_agents agents offline"
                _inc_warnings
            fi
        else
            out_info "No agents configured"
        fi

        # Check main gateway
        _inc_checks
        local gw_port
        gw_port=$(fleet_gateway_port)
        local gw_code
        gw_code=$(curl -s -o /dev/null -w "%{http_code}" --max-time 3 "http://127.0.0.1:$gw_port/health" 2>/dev/null)
        if [ "$gw_code" = "200" ]; then
            out_ok "Main gateway healthy (:$gw_port)"
        else
            out_fail "Main gateway unhealthy (:$gw_port, HTTP $gw_code)"
            _inc_warnings
        fi
    fi

    # ── CI checks ───────────────────────────────────────────────────────────
    out_section "CI"

    if command -v gh &>/dev/null; then
        _inc_checks
        out_ok "gh CLI available"

        if fleet_has_config; then
            local red_repos
            red_repos=$(python3 -c "
import json, subprocess
with open('$FLEET_CONFIG_PATH') as f:
    c = json.load(f)
red = []
for r in c.get('repos', []):
    try:
        result = subprocess.run(['gh', 'run', 'list', '--repo', r['repo'], '--limit', '1',
            '--json', 'conclusion'], capture_output=True, text=True, timeout=10)
        runs = json.loads(result.stdout) if result.stdout.strip() else []
        if runs and runs[0].get('conclusion') == 'failure':
            red.append(r.get('name', r['repo']))
    except: pass
for r in red: print(r)
" 2>/dev/null)

            _inc_checks
            if [ -z "$red_repos" ]; then
                out_ok "All CI green"
            else
                local red_count
                red_count=$(echo "$red_repos" | wc -l)
                out_fail "$red_count repo(s) with failing CI"
                echo "$red_repos" | while read -r r; do echo "       $r"; done
                _inc_warnings
            fi
        fi
    else
        _inc_checks
        out_warn "gh CLI not installed (CI checks unavailable)"
        _inc_warnings
    fi

    # ── Resource checks ─────────────────────────────────────────────────────
    out_section "Resources"

    # Memory
    _inc_checks
    local mem_pct=0
    mem_pct=$(python3 -c "
with open('/proc/meminfo') as f:
    lines = f.readlines()
total = int([l for l in lines if l.startswith('MemTotal')][0].split()[1])
avail = int([l for l in lines if l.startswith('MemAvailable')][0].split()[1])
print(int((total - avail) / total * 100))
" 2>/dev/null || echo "0")

    if [ "$mem_pct" -gt 90 ]; then
        out_fail "Memory usage: ${mem_pct}% (critical)"
        _inc_warnings
    elif [ "$mem_pct" -gt 75 ]; then
        out_warn "Memory usage: ${mem_pct}% (high)"
        _inc_warnings
    elif [ "$mem_pct" -gt 0 ]; then
        out_ok "Memory usage: ${mem_pct}%"
    fi

    # Disk
    _inc_checks
    local disk_pct
    disk_pct=$(df / 2>/dev/null | tail -1 | awk '{print $5}' | tr -d '%')
    if [ -n "$disk_pct" ]; then
        if [ "$disk_pct" -gt 90 ]; then
            out_fail "Disk usage: ${disk_pct}% (critical)"
            _inc_warnings
        elif [ "$disk_pct" -gt 75 ]; then
            out_warn "Disk usage: ${disk_pct}% (high)"
            _inc_warnings
        else
            out_ok "Disk usage: ${disk_pct}%"
        fi
    fi

    # ── Backup checks ───────────────────────────────────────────────────────
    out_section "Backups"

    _inc_checks
    local latest_backup
    latest_backup=$(ls -dt "$HOME/.fleet/backups"/*/ 2>/dev/null | head -1 || true)
    if [ -n "$latest_backup" ]; then
        local backup_age_days
        backup_age_days=$(( ($(date +%s) - $(stat -c %Y "$latest_backup" 2>/dev/null || stat -f %m "$latest_backup" 2>/dev/null || echo "0")) / 86400 ))
        if [ "$backup_age_days" -gt 7 ]; then
            out_warn "Last backup: ${backup_age_days} days ago (recommend weekly)"
            _inc_warnings
        else
            out_ok "Last backup: ${backup_age_days} day(s) ago"
        fi
    else
        out_warn "No backups found"
        echo "       Run: fleet backup"
        _inc_warnings
    fi

    # ── Summary ─────────────────────────────────────────────────────────────
    echo ""
    if [ "$warnings" -eq 0 ]; then
        echo -e "  ${CLR_GREEN}${CLR_BOLD}All clear${CLR_RESET} · $checks checks passed, 0 warnings"
    else
        echo -e "  ${CLR_YELLOW}${CLR_BOLD}${warnings} warning(s)${CLR_RESET} across $checks checks"
    fi
    echo ""
}
```

### lib/commands/backup.sh

```shell
#!/bin/bash
# fleet backup / fleet restore · Config backup and restoration

cmd_backup() {
    local backup_dir
    backup_dir="$HOME/.fleet/backups/$(date +%Y%m%d-%H%M%S)"
    mkdir -p "$backup_dir"

    out_header "Backup"

    local count=0

    # OpenClaw config
    if [ -f "$HOME/.openclaw/openclaw.json" ]; then
        cp "$HOME/.openclaw/openclaw.json" "$backup_dir/"
        out_ok "openclaw.json"
        count=$((count + 1))
    fi

    # Cron jobs
    if [ -f "$HOME/.openclaw/cron/jobs.json" ]; then
        mkdir -p "$backup_dir/cron"
        cp "$HOME/.openclaw/cron/jobs.json" "$backup_dir/cron/"
        out_ok "cron/jobs.json"
        count=$((count + 1))
    fi

    # Fleet config
    if [ -f "$FLEET_CONFIG_PATH" ]; then
        cp "$FLEET_CONFIG_PATH" "$backup_dir/fleet-config.json"
        out_ok "fleet config"
        count=$((count + 1))
    fi

    # Auth profiles
    local auth_dir="$HOME/.openclaw/agents"
    if [ -d "$auth_dir" ]; then
        find "$auth_dir" -name "auth-profiles.json" -exec sh -c '
            rel=$(echo "$1" | sed "s|^'"$auth_dir"'/||")
            dir=$(dirname "$rel")
            mkdir -p "'"$backup_dir"'/auth/$dir"
            cp "$1" "'"$backup_dir"'/auth/$rel"
        ' _ {} \;
        out_ok "auth profiles"
        count=$((count + 1))
    fi

    echo ""
    out_info "Backed up $count items to $backup_dir"
}

cmd_restore() {
    local latest
    latest=$(ls -dt "$HOME/.fleet/backups"/*/ 2>/dev/null | head -1)

    if [ -z "$latest" ]; then
        out_header "Restore"
        out_fail "No backups found in ~/.fleet/backups/"
        return 1
    fi

    out_header "Restore from $(basename "$latest")"

    if [ -f "$latest/openclaw.json" ]; then
        cp "$latest/openclaw.json" "$HOME/.openclaw/"
        out_ok "openclaw.json"
    fi

    if [ -f "$latest/cron/jobs.json" ]; then
        cp "$latest/cron/jobs.json" "$HOME/.openclaw/cron/"
        out_ok "cron/jobs.json"
    fi

    if [ -f "$latest/fleet-config.json" ]; then
        mkdir -p "$(dirname "$FLEET_CONFIG_PATH")"
        cp "$latest/fleet-config.json" "$FLEET_CONFIG_PATH"
        out_ok "fleet config"
    fi

    echo ""
    out_warn "Restart gateway to apply: openclaw gateway restart"
}
```

### lib/commands/ci.sh

```shell
#!/bin/bash
# fleet ci · GitHub CI status across configured repos

cmd_ci() {
    local filter="${1:-}"

    out_header "CI Status"

    if ! command -v gh &>/dev/null; then
        out_fail "gh CLI not installed. Install from https://cli.github.com"
        return 1
    fi

    if ! fleet_has_config; then
        echo "  No config found. Run: fleet init"
        return 1
    fi

    python3 - "$FLEET_CONFIG_PATH" "$filter" <<'CI_PY'
import json, subprocess, sys

with open(sys.argv[1]) as f:
    config = json.load(f)
name_filter = sys.argv[2] if len(sys.argv) > 2 else ""

G = "\033[32m"; R = "\033[31m"; Y = "\033[33m"; D = "\033[2m"; N = "\033[0m"

repos = config.get("repos", [])
if not repos:
    print("  No repos configured.")
    sys.exit(0)

for repo_conf in repos:
    name = repo_conf.get("name", repo_conf.get("repo", "?"))
    repo = repo_conf.get("repo", "")

    if name_filter and name_filter.lower() not in name.lower():
        continue

    if not repo:
        continue

    try:
        r = subprocess.run(
            ["gh", "run", "list", "--repo", repo, "--limit", "3",
             "--json", "conclusion,status,displayTitle,headBranch,updatedAt,databaseId"],
            capture_output=True, text=True, timeout=15
        )
        runs = json.loads(r.stdout) if r.stdout.strip() else []

        print(f"\n  {name} ({D}{repo}{N})")

        if not runs:
            print(f"    {D}No CI runs found{N}")
            continue

        for run in runs:
            s = run.get("status", "")
            c = run.get("conclusion", "")
            title = run.get("displayTitle", "?")[:50]
            branch = run.get("headBranch", "?")
            updated = run.get("updatedAt", "")[:16]

            if s in ("in_progress", "queued"):
                icon = f"{Y}⚡{N}"
                label = s
            elif c == "success":
                icon = f"{G}✅{N}"
                label = "passed"
            elif c == "failure":
                icon = f"{R}❌{N}"
                label = "failed"
            else:
                icon = f"{D}?{N} "
                label = c or s or "unknown"

            print(f"    {icon} {title} {D}({branch}) {label} {updated}{N}")

    except subprocess.TimeoutExpired:
        print(f"    {R}timeout{N}")
    except Exception as e:
        print(f"    {R}error: {e}{N}")
CI_PY
}
```

### lib/commands/health.sh

```shell
#!/bin/bash
# fleet health · Check gateway and all configured endpoints

cmd_health() {
    out_header "Fleet Health Check"

    # Main gateway
    local gw_port gw_name
    gw_port=$(fleet_gateway_port)
    gw_name=$(fleet_gateway_name)

    local result code ms
    result=$(http_check "http://127.0.0.1:$gw_port/health" 3)
    code=$(echo "$result" | cut -d' ' -f1)
    ms=$(echo "$result" | cut -d' ' -f2)

    if [ "$code" = "200" ]; then
        out_ok "$gw_name (:$gw_port) ${CLR_DIM}${ms}ms${CLR_RESET}"
    elif [ "$code" = "000" ]; then
        out_fail "$gw_name (:$gw_port) UNREACHABLE"
    else
        out_fail "$gw_name (:$gw_port) HTTP $code"
    fi

    # Configured endpoints
    if fleet_has_config; then
        local count
        count=$(_json_array_len "$FLEET_CONFIG_PATH" "endpoints")
        if [ "$count" -gt 0 ]; then
            out_section "Endpoints"
            python3 - "$FLEET_CONFIG_PATH" <<'PY'
import json, subprocess, sys, time

with open(sys.argv[1]) as f:
    config = json.load(f)

for ep in config.get("endpoints", []):
    name = ep.get("name", ep.get("url", "?"))
    url = ep.get("url", "")
    expected = ep.get("expectedStatus", 200)
    timeout = ep.get("timeout", 6)

    try:
        start = time.time()
        r = subprocess.run(
            ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}",
             "--max-time", str(timeout), url],
            capture_output=True, text=True
        )
        code = r.stdout.strip()
        ms = int((time.time() - start) * 1000)

        if code == str(expected):
            print(f"  ✅ {name} ({code}) {ms}ms")
        elif code == "000":
            print(f"  ❌ {name} UNREACHABLE")
        else:
            print(f"  ❌ {name} HTTP {code} (expected {expected})")
    except Exception as e:
        print(f"  ❌ {name} error: {e}")
PY
        fi
    fi

    # Systemd services (if any configured)
    if fleet_has_config; then
        local svc_count
        svc_count=$(_json_array_len "$FLEET_CONFIG_PATH" "services")
        if [ "$svc_count" -gt 0 ]; then
            out_section "Services"
            python3 - "$FLEET_CONFIG_PATH" <<'PY'
import json, subprocess, sys

with open(sys.argv[1]) as f:
    config = json.load(f)

for svc in config.get("services", []):
    name = svc if isinstance(svc, str) else svc.get("name", "?")
    try:
        r = subprocess.run(
            ["systemctl", "--user", "is-active", name],
            capture_output=True, text=True
        )
        status = r.stdout.strip()
        if status == "active":
            print(f"  ✅ {name}")
        else:
            print(f"  ❌ {name} ({status})")
    except Exception:
        print(f"  ⚠️  {name} (cannot check)")
PY
        fi
    fi
}
```

### lib/commands/init.sh

```shell
#!/usr/bin/env bash
# fleet init · Interactive configuration setup with auto-PATH

cmd_init() {
    out_header "Fleet Setup"

    local config_dir
    config_dir=$(dirname "$FLEET_CONFIG_PATH")

    # ── Step 1: Ensure fleet is in PATH ─────────────────────────────────────
    _ensure_path

    # ── Step 2: Create config ───────────────────────────────────────────────
    if [ -f "$FLEET_CONFIG_PATH" ]; then
        out_warn "Config already exists at $FLEET_CONFIG_PATH"
        echo ""
        echo "  To reconfigure, delete it first:"
        echo "  rm $FLEET_CONFIG_PATH"
        echo ""
        echo "  Or edit directly:"
        echo "  \$EDITOR $FLEET_CONFIG_PATH"
        return
    fi

    echo "  Creating fleet configuration..."
    echo ""

    mkdir -p "$config_dir"

    # Auto-detect OpenClaw gateway
    local detected_port=""
    for port in 48391 3000 8080; do
        local code
        code=$(curl -s -o /dev/null -w "%{http_code}" --max-time 2 "http://127.0.0.1:$port/health" 2>/dev/null)
        if [ "$code" = "200" ]; then
            detected_port=$port
            break
        fi
    done

    # Auto-detect workspace
    local detected_workspace=""
    if [ -f "$HOME/.openclaw/openclaw.json" ]; then
        detected_workspace=$(python3 -c "
import json
with open('$HOME/.openclaw/openclaw.json') as f:
    c = json.load(f)
print(c.get('workspace', ''))
" 2>/dev/null)
    fi

    # Build config
    python3 - "$config_dir" "$detected_port" "$detected_workspace" <<'INIT_PY'
import json, sys, os, subprocess

config_dir = sys.argv[1]
detected_port = sys.argv[2] or "48391"
detected_workspace = sys.argv[3] or os.path.expanduser("~")

config = {
    "workspace": detected_workspace,
    "gateway": {
        "port": int(detected_port),
        "name": "coordinator",
        "role": "coordinator",
        "model": "default"
    },
    "agents": [],
    "endpoints": [],
    "repos": [],
    "services": [],
    "linear": {
        "teams": [],
        "apiKeyEnv": "LINEAR_API_KEY"
    }
}

G = "\033[32m"; D = "\033[2m"; N = "\033[0m"

print(f"  {G}✅{N} Main gateway detected on :{detected_port}")
if detected_workspace:
    print(f"  {G}✅{N} Workspace: {detected_workspace}")

# Scan for employee gateways
# Check nearby ports (step 20) and also common ranges (48500-48700)
scanned = []
gw = int(detected_port)
scan_ports = set()
# Nearby ports (gateway ± 200, step 20)
for p in range(gw + 20, gw + 220, 20):
    scan_ports.add(p)
# Extended range for spaced-out setups (common: 48500-48700)
for p in range(48400, 48700, 10):
    if p != gw:
        scan_ports.add(p)

for port in sorted(scan_ports):
    try:
        r = subprocess.run(
            ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}",
             "--max-time", "1", f"http://127.0.0.1:{port}/health"],
            capture_output=True, text=True
        )
        if r.stdout.strip() in ("200", "401"):
            scanned.append(port)
            print(f"  {G}✅{N} Agent gateway found on :{port}")
    except Exception:
        pass

for port in scanned:
    config["agents"].append({
        "name": f"agent-{port}",
        "port": port,
        "role": "employee",
        "model": "default",
        "token": ""
    })

config_path = os.path.join(config_dir, "config.json")
with open(config_path, "w") as f:
    json.dump(config, f, indent=2)

print(f"\n  Config written to: {config_path}")
print(f"\n  {D}Edit it to add agent names, tokens, repos, and endpoints.{N}")
print(f"  {D}Then run: fleet health{N}")
INIT_PY

    echo ""
    out_ok "Fleet initialized"
}

# ── PATH helper ─────────────────────────────────────────────────────────────
_ensure_path() {
    local bin_dir="$HOME/.local/bin"
    local fleet_bin="$FLEET_ROOT/bin/fleet"

    # Create ~/.local/bin if it doesn't exist
    mkdir -p "$bin_dir"

    # Symlink fleet into ~/.local/bin
    if [ ! -L "$bin_dir/fleet" ] && [ ! -f "$bin_dir/fleet" ]; then
        ln -sf "$fleet_bin" "$bin_dir/fleet"
        out_ok "Linked fleet to $bin_dir/fleet"
    elif [ -L "$bin_dir/fleet" ]; then
        # Update existing symlink
        ln -sf "$fleet_bin" "$bin_dir/fleet"
        out_ok "Updated fleet symlink in $bin_dir/"
    fi

    # Check if ~/.local/bin is in PATH
    if echo "$PATH" | tr ':' '\n' | grep -q "^$bin_dir$"; then
        out_ok "$bin_dir is in PATH"
        return
    fi

    # Add to PATH in shell rc files
    local added=false
    for rc in "$HOME/.bashrc" "$HOME/.zshrc" "$HOME/.profile"; do
        if [ -f "$rc" ]; then
            if ! grep -q '\.local/bin' "$rc" 2>/dev/null; then
                echo '' >> "$rc"
                echo '# Added by fleet · https://github.com/oguzhnatly/fleet' >> "$rc"
                echo 'export PATH="$HOME/.local/bin:$PATH"' >> "$rc"
                out_ok "Added $bin_dir to PATH in $(basename "$rc")"
                added=true
            else
                out_ok "$bin_dir already in $(basename "$rc")"
                added=true
            fi
        fi
    done

    if [ "$added" = true ]; then
        # Export for current session too
        export PATH="$bin_dir:$PATH"
        out_info "PATH updated for current session"
    else
        out_warn "Could not find shell rc file. Add manually:"
        echo '       export PATH="$HOME/.local/bin:$PATH"'
    fi
}
```

### lib/commands/sitrep.sh

```shell
#!/bin/bash
# fleet sitrep · Structured status report with delta tracking

cmd_sitrep() {
    local hours="${1:-4}"

    python3 - "$FLEET_CONFIG_PATH" "$FLEET_STATE_DIR" "$hours" <<'SITREP_PY'
import json, subprocess, sys, os, time
from datetime import datetime, timezone

config_path = sys.argv[1]
state_dir = sys.argv[2]
hours = sys.argv[3]

G = "\033[32m"; R = "\033[31m"; Y = "\033[33m"; B = "\033[34m"
D = "\033[2m"; BOLD = "\033[1m"; N = "\033[0m"

# Load config
config = {}
if os.path.exists(config_path):
    with open(config_path) as f:
        config = json.load(f)

now = datetime.now(timezone.utc)
timestamp = now.strftime("%Y-%m-%dT%H:%M:%SZ")
display_time = now.strftime("%Y-%m-%d %H:%M UTC")

# ── Collect data ────────────────────────────────────────────────────────────

# CI status
ci = {}
for repo_conf in config.get("repos", []):
    name = repo_conf.get("name", repo_conf.get("repo", "?"))
    repo = repo_conf.get("repo", "")
    if not repo:
        continue
    try:
        r = subprocess.run(
            ["gh", "run", "list", "--repo", repo, "--limit", "1",
             "--json", "conclusion,status"],
            capture_output=True, text=True, timeout=15
        )
        runs = json.loads(r.stdout) if r.stdout.strip() else []
        if not runs:
            ci[name] = "no_runs"
        else:
            run = runs[0]
            s = run.get("status", "")
            c = run.get("conclusion", "")
            if s in ("in_progress", "queued"):
                ci[name] = "running"
            elif c == "success":
                ci[name] = "green"
            elif c == "failure":
                ci[name] = "RED"
            else:
                ci[name] = c or s or "unknown"
    except Exception:
        ci[name] = "error"

# Endpoint checks
endpoints = {}
for ep in config.get("endpoints", []):
    try:
        r = subprocess.run(
            ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}",
             "--max-time", str(ep.get("timeout", 6)), ep["url"]],
            capture_output=True, text=True
        )
        endpoints[ep.get("name", ep["url"])] = r.stdout.strip()
    except Exception:
        endpoints[ep.get("name", "?")] = "error"

# Agent health
agents = {}
gw = config.get("gateway", {})
gw_port = gw.get("port", 48391)
try:
    r = subprocess.run(
        ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}",
         "--max-time", "3", f"http://127.0.0.1:{gw_port}/health"],
        capture_output=True, text=True
    )
    agents[gw.get("name", "coordinator")] = "online" if r.stdout.strip() == "200" else "offline"
except Exception:
    agents[gw.get("name", "coordinator")] = "error"

for agent in config.get("agents", []):
    port = agent.get("port", 0)
    token = agent.get("token", "")
    try:
        r = subprocess.run(
            ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}",
             "--max-time", "3", f"http://127.0.0.1:{port}/health"],
            capture_output=True, text=True
        )
        code = r.stdout.strip()
        if code != "200" and token:
            r = subprocess.run(
                ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}",
                 "--max-time", "3", "-H", f"Authorization: Bearer {token}",
                 f"http://127.0.0.1:{port}/v1/models"],
                capture_output=True, text=True
            )
            code = r.stdout.strip()
        agents[agent["name"]] = "online" if code == "200" else "offline"
    except Exception:
        agents[agent["name"]] = "error"

# Linear (optional)
linear = {}
linear_conf = config.get("linear", {})
api_key_env = linear_conf.get("apiKeyEnv", "LINEAR_API_KEY")
api_key = os.environ.get(api_key_env, "")
for team in linear_conf.get("teams", []):
    if not api_key:
        linear[team] = "no_key"
        continue
    try:
        query = f'{{ issues(filter: {{ team: {{ key: {{ eq: "{team}" }} }}, state: {{ type: {{ nin: ["completed","cancelled"] }} }} }}) {{ nodes {{ id }} }} }}'
        r = subprocess.run(
            ["curl", "-s", "-X", "POST", "https://api.linear.app/graphql",
             "-H", f"Authorization: {api_key}", "-H", "Content-Type: application/json",
             "-d", json.dumps({"query": query})],
            capture_output=True, text=True, timeout=10
        )
        data = json.loads(r.stdout)
        count = len(data.get("data", {}).get("issues", {}).get("nodes", []))
        linear[team] = count
    except Exception:
        linear[team] = "error"

# VPS resources
mem_pct = disk_pct = 0
try:
    r = subprocess.run(["free"], capture_output=True, text=True)
    for line in r.stdout.splitlines():
        if line.startswith("Mem:"):
            parts = line.split()
            mem_pct = int(float(parts[2]) / float(parts[1]) * 100)
            break
    r = subprocess.run(["df", "/"], capture_output=True, text=True)
    disk_pct = int(r.stdout.splitlines()[-1].split()[4].rstrip("%"))
except Exception:
    pass

# ── Load previous state & compute deltas ────────────────────────────────────
state_file = os.path.join(state_dir, "sitrep.json")
prev = {}
os.makedirs(state_dir, exist_ok=True)
if os.path.exists(state_file):
    try:
        with open(state_file) as f:
            prev = json.load(f)
    except Exception:
        pass

changes = []
prev_ci = prev.get("ci", {})
for repo, status in ci.items():
    if prev_ci.get(repo) and prev_ci[repo] != status:
        changes.append(f"CI {repo}: {prev_ci[repo]} → {status}")

prev_ep = prev.get("endpoints", {})
for ep, code in endpoints.items():
    if prev_ep.get(ep) and prev_ep[ep] != code:
        changes.append(f"{ep}: {prev_ep[ep]} → {code}")

prev_agents = prev.get("agents", {})
for name, status in agents.items():
    if prev_agents.get(name) and prev_agents[name] != status:
        changes.append(f"agent {name}: {prev_agents[name]} → {status}")

prev_linear = prev.get("linear", {})
for team, count in linear.items():
    if isinstance(count, int) and isinstance(prev_linear.get(team), int):
        delta = count - prev_linear[team]
        if delta != 0:
            changes.append(f"{team} tickets: {'+' if delta > 0 else ''}{delta}")

# Save state
current = {
    "timestamp": timestamp, "ci": ci, "endpoints": endpoints,
    "agents": agents, "linear": linear,
    "vps": {"mem_pct": mem_pct, "disk_pct": disk_pct}
}
with open(state_file, "w") as f:
    json.dump(current, f, indent=2)

# ── Display ─────────────────────────────────────────────────────────────────
prev_ts = prev.get("timestamp", "first run")
if prev_ts != "first run":
    prev_ts = prev_ts[:16].replace("T", " ")

print(f"\n{BOLD}{B}SITREP{N} {D}|{N} {display_time} {D}|{N} vs {prev_ts}")
print(f"{D}{'─' * 60}{N}")

# Agents
online = sum(1 for s in agents.values() if s == "online")
total = len(agents)
color = G if online == total else (Y if online > 0 else R)
print(f"\n{BOLD}Agents{N}  {color}{online}/{total} online{N}")
for name, status in agents.items():
    icon = f"{G}⬢{N}" if status == "online" else f"{R}⬡{N}"
    print(f"  {icon} {name}")

# CI
if ci:
    print(f"\n{BOLD}CI{N}")
    for repo, status in ci.items():
        if status == "green":
            print(f"  {G}✅{N} {repo}")
        elif status == "RED":
            print(f"  {R}❌{N} {repo}")
        elif status == "running":
            print(f"  {Y}⚡{N} {repo} (in progress)")
        else:
            print(f"  {D}?{N}  {repo} ({status})")

# Endpoints
if endpoints:
    print(f"\n{BOLD}Services{N}")
    for ep, code in endpoints.items():
        icon = f"{G}✅{N}" if code in ("200", "201", "301", "302") else f"{R}❌{N}"
        print(f"  {icon} {ep} ({code})")

# Deltas
if changes:
    print(f"\n{BOLD}{Y}CHANGED{N}")
    for c in changes:
        print(f"  → {c}")
elif prev_ts != "first run":
    print(f"\n  {G}No changes since last run{N}")

# Resources
if mem_pct or disk_pct:
    mc = R if mem_pct > 80 else (Y if mem_pct > 60 else G)
    dc = R if disk_pct > 80 else (Y if disk_pct > 60 else G)
    print(f"\n{BOLD}Resources{N}  mem {mc}{mem_pct}%{N} | disk {dc}{disk_pct}%{N}")

# Linear
if linear:
    parts = []
    for t, c in linear.items():
        if isinstance(c, int):
            parts.append(f"{t}: {c} open")
    if parts:
        print(f"{BOLD}Linear{N}    {' | '.join(parts)}")

print()
SITREP_PY
}
```

### lib/commands/skills.sh

```shell
#!/bin/bash
# fleet skills · List installed ClawHub skills

cmd_skills() {
    local skills_dir

    # Check config first, then standard locations
    if fleet_has_config; then
        skills_dir=$(_json_get "$FLEET_CONFIG_PATH" "skillsDir" "")
    fi

    if [ -z "$skills_dir" ] || [ ! -d "$skills_dir" ]; then
        skills_dir="$(fleet_workspace)/skills"
    fi
    if [ ! -d "$skills_dir" ]; then
        skills_dir="$HOME/.openclaw/skills"
    fi

    if [ ! -d "$skills_dir" ]; then
        out_header "Skills"
        echo "  No skills directory found."
        echo "  Install skills with: clawhub install <skill-name>"
        return
    fi

    out_header "Installed Skills"
    out_dim "from $skills_dir"
    echo ""

    python3 - "$skills_dir" <<'SKILLS_PY'
import json, sys
from pathlib import Path

skills_dir = Path(sys.argv[1])
D = "\033[2m"; B = "\033[1m"; G = "\033[32m"; N = "\033[0m"

def get_meta(d):
    meta = d / "_meta.json"
    if meta.exists():
        try:
            return json.loads(meta.read_text())
        except Exception:
            pass
    return {}

def get_desc(d, meta):
    desc = meta.get("description") or meta.get("summary") or ""
    if desc:
        return desc.strip()[:70]
    skill = d / "SKILL.md"
    if skill.exists():
        for line in skill.read_text(errors="ignore").splitlines():
            s = line.strip()
            if s.startswith("description:"):
                return s.split(":", 1)[1].strip().strip('"\'')[:70]
    return ""

skills = sorted(
    [d for d in skills_dir.iterdir() if d.is_dir() and not d.name.startswith(".")],
    key=lambda p: p.name.lower()
)

if not skills:
    print("  No skills installed.")
    sys.exit(0)

for s in skills:
    meta = get_meta(s)
    ver = meta.get("version", "?")
    desc = get_desc(s, meta)
    has_scripts = (s / "scripts").is_dir()
    has_hooks = (s / "hooks").is_dir()
    extras = []
    if has_scripts: extras.append("scripts")
    if has_hooks: extras.append("hooks")
    extras_str = f" {D}[{', '.join(extras)}]{N}" if extras else ""

    print(f"  {G}●{N} {B}{s.name}{N} {D}v{ver}{N}{extras_str}")
    if desc:
        print(f"    {D}{desc}{N}")
SKILLS_PY
}
```

### lib/core/config.sh

```shell
#!/bin/bash
# fleet/lib/core/config.sh · Configuration loader and resolver
# Reads ~/.fleet/config.json (or $FLEET_CONFIG) and provides accessor functions.

# shellcheck disable=SC2034
FLEET_VERSION="1.1.0"
FLEET_CONFIG_PATH="${FLEET_CONFIG:-$HOME/.fleet/config.json}"

# ── JSON helper (portable, no jq dependency) ────────────────────────────────
_json_get() {
    local file="$1" key="$2" default="${3:-}"
    if [ ! -f "$file" ]; then echo "$default"; return; fi
    python3 -c "
import json, sys
try:
    with open('$file') as f: c = json.load(f)
    keys = '$key'.split('.')
    v = c
    for k in keys:
        if isinstance(v, dict): v = v[k]
        elif isinstance(v, list): v = v[int(k)]
        else: raise KeyError
    if isinstance(v, (dict, list)): print(json.dumps(v))
    else: print(v)
except (KeyError, TypeError, IndexError, ValueError):
    print('$default')
" 2>/dev/null
}

_json_array_len() {
    local file="$1" key="$2"
    if [ ! -f "$file" ]; then echo "0"; return; fi
    python3 -c "
import json
with open('$file') as f: c = json.load(f)
keys = '$key'.split('.')
v = c
for k in keys:
    v = v.get(k, []) if isinstance(v, dict) else []
print(len(v) if isinstance(v, list) else 0)
" 2>/dev/null || echo "0"
}

# ── Config accessors ────────────────────────────────────────────────────────
fleet_workspace() {
    local ws="${FLEET_WORKSPACE:-$(_json_get "$FLEET_CONFIG_PATH" "workspace" "")}"
    # Expand tilde
    ws="${ws/#\~/$HOME}"
    echo "${ws:-$HOME}"
}

fleet_gateway_port() {
    _json_get "$FLEET_CONFIG_PATH" "gateway.port" "48391"
}

fleet_gateway_name() {
    _json_get "$FLEET_CONFIG_PATH" "gateway.name" "coordinator"
}

fleet_has_config() {
    [ -f "$FLEET_CONFIG_PATH" ]
}

# ── Config validation ───────────────────────────────────────────────────────
fleet_validate_config() {
    if [ ! -f "$FLEET_CONFIG_PATH" ]; then
        echo "No config found at $FLEET_CONFIG_PATH"
        echo ""
        echo "Create one with: fleet init"
        echo "Or set FLEET_CONFIG to point to your config file."
        return 1
    fi

    # Validate JSON
    python3 -c "
import json, sys
try:
    with open('$FLEET_CONFIG_PATH') as f:
        json.load(f)
except json.JSONDecodeError as e:
    print(f'Invalid JSON in config: {e}')
    sys.exit(1)
" 2>/dev/null || return 1
}
```

### lib/core/output.sh

```shell
#!/bin/bash
# fleet/lib/core/output.sh · Colored output, formatting, and display helpers
# shellcheck disable=SC2034

# ── Colors (auto-disable if not a terminal) ─────────────────────────────────
if [ -t 1 ] && [ "${NO_COLOR:-}" = "" ]; then
    CLR_GREEN="\033[32m"
    CLR_RED="\033[31m"
    CLR_YELLOW="\033[33m"
    CLR_BLUE="\033[34m"
    CLR_CYAN="\033[36m"
    CLR_DIM="\033[2m"
    CLR_BOLD="\033[1m"
    CLR_RESET="\033[0m"
else
    CLR_GREEN="" CLR_RED="" CLR_YELLOW="" CLR_BLUE="" CLR_CYAN=""
    CLR_DIM="" CLR_BOLD="" CLR_RESET=""
fi

# ── Output helpers ──────────────────────────────────────────────────────────
out_ok()    { echo -e "  ${CLR_GREEN}✅${CLR_RESET} $*"; }
out_fail()  { echo -e "  ${CLR_RED}❌${CLR_RESET} $*"; }
out_warn()  { echo -e "  ${CLR_YELLOW}⚠️ ${CLR_RESET} $*"; }
out_info()  { echo -e "  ${CLR_BLUE}ℹ️ ${CLR_RESET} $*"; }
out_dim()   { echo -e "  ${CLR_DIM}$*${CLR_RESET}"; }

out_header() {
    echo ""
    echo -e "${CLR_BOLD}${CLR_BLUE}$*${CLR_RESET}"
    echo -e "${CLR_DIM}$(printf '%.0s─' $(seq 1 ${#1}))${CLR_RESET}"
}

out_section() {
    echo ""
    echo -e "${CLR_BOLD}$*${CLR_RESET}"
}

out_kv() {
    local key="$1" val="$2"
    printf "  ${CLR_DIM}%-20s${CLR_RESET} %s\n" "$key" "$val"
}

# ── HTTP helpers ────────────────────────────────────────────────────────────
http_check() {
    local url="$1" timeout="${2:-5}"
    local start code elapsed

    start=$(date +%s%N 2>/dev/null || python3 -c "import time; print(int(time.time()*1e9))")
    code=$(curl -s -o /dev/null -w "%{http_code}" --max-time "$timeout" "$url" 2>/dev/null)
    local end
    end=$(date +%s%N 2>/dev/null || python3 -c "import time; print(int(time.time()*1e9))")

    elapsed=$(( (end - start) / 1000000 ))

    echo "$code $elapsed"
}

http_check_auth() {
    local url="$1" token="$2" timeout="${3:-5}"
    local start code elapsed

    start=$(date +%s%N 2>/dev/null || python3 -c "import time; print(int(time.time()*1e9))")
    code=$(curl -s -o /dev/null -w "%{http_code}" --max-time "$timeout" \
           -H "Authorization: Bearer $token" "$url" 2>/dev/null)
    local end
    end=$(date +%s%N 2>/dev/null || python3 -c "import time; print(int(time.time()*1e9))")

    elapsed=$(( (end - start) / 1000000 ))

    echo "$code $elapsed"
}
```

### lib/core/state.sh

```shell
#!/bin/bash
# fleet/lib/core/state.sh · State persistence for delta tracking (SITREP, audits)

FLEET_STATE_DIR="${FLEET_STATE_DIR:-$HOME/.fleet/state}"

state_dir() {
    mkdir -p "$FLEET_STATE_DIR"
    echo "$FLEET_STATE_DIR"
}

state_save() {
    local key="$1" data="$2"
    mkdir -p "$FLEET_STATE_DIR"
    echo "$data" > "$FLEET_STATE_DIR/$key.json"
}

state_load() {
    local key="$1"
    local file="$FLEET_STATE_DIR/$key.json"
    if [ -f "$file" ]; then
        cat "$file"
    else
        echo "{}"
    fi
}

state_timestamp() {
    local key="$1"
    local file="$FLEET_STATE_DIR/$key.json"
    if [ -f "$file" ]; then
        stat -c %Y "$file" 2>/dev/null || stat -f %m "$file" 2>/dev/null || echo "0"
    else
        echo "0"
    fi
}
```

### templates/configs/full.json

```json
{
  "workspace": "~/workspace",
  "gateway": {
    "port": 48391,
    "name": "coordinator",
    "role": "coordinator",
    "model": "claude-opus-4"
  },
  "agents": [
    {
      "name": "coder",
      "port": 48520,
      "role": "implementation",
      "model": "codex",
      "token": "your-token-here"
    },
    {
      "name": "reviewer",
      "port": 48540,
      "role": "code-review",
      "model": "codex",
      "token": "your-token-here"
    },
    {
      "name": "deployer",
      "port": 48560,
      "role": "deployment",
      "model": "codex",
      "token": "your-token-here"
    },
    {
      "name": "qa",
      "port": 48580,
      "role": "quality-assurance",
      "model": "codex",
      "token": "your-token-here"
    },
    {
      "name": "researcher",
      "port": 48600,
      "role": "research",
      "model": "codex",
      "token": "your-token-here"
    }
  ],
  "endpoints": [
    { "name": "website", "url": "https://example.com", "expectedStatus": 200 },
    { "name": "api", "url": "https://api.example.com/health", "expectedStatus": 200 },
    { "name": "docs", "url": "https://docs.example.com", "expectedStatus": 200, "timeout": 10 }
  ],
  "repos": [
    { "name": "frontend", "repo": "myorg/frontend" },
    { "name": "backend", "repo": "myorg/backend" },
    { "name": "mobile", "repo": "myorg/mobile" },
    { "name": "infra", "repo": "myorg/infrastructure" }
  ],
  "services": [
    "openclaw-gateway",
    "openclaw-gateway-coder",
    "openclaw-gateway-reviewer"
  ],
  "linear": {
    "teams": ["PROJ"],
    "apiKeyEnv": "LINEAR_API_KEY"
  },
  "skillsDir": ""
}
```

### templates/configs/minimal.json

```json
{
  "workspace": "~/workspace",
  "gateway": {
    "port": 48391,
    "name": "main",
    "role": "coordinator",
    "model": "default"
  },
  "agents": [],
  "endpoints": [],
  "repos": []
}
```

### tests/test_cli.sh

```shell
#!/usr/bin/env bash
# fleet integration tests
set -uo pipefail

FLEET="$(cd "$(dirname "$0")/.." && pwd)/bin/fleet"
PASS=0
FAIL=0

assert_ok() {
    local desc="$1"
    shift
    if "$@" >/dev/null 2>&1; then
        echo "  ✅ $desc"
        ((PASS++))
    else
        echo "  ❌ $desc"
        ((FAIL++))
    fi
}

assert_output_contains() {
    local desc="$1" expected="$2"
    shift 2
    local output
    output=$("$@" 2>&1)
    if echo "$output" | grep -q "$expected"; then
        echo "  ✅ $desc"
        ((PASS++))
    else
        echo "  ❌ $desc (expected '$expected')"
        ((FAIL++))
    fi
}

echo ""
echo "Fleet CLI Tests"
echo "═══════════════"

echo ""
echo "Syntax"
FLEET_ROOT="$(cd "$(dirname "$FLEET")/.." && pwd)"
for f in "$FLEET" "$FLEET_ROOT"/lib/core/*.sh "$FLEET_ROOT"/lib/commands/*.sh; do
    [ -f "$f" ] && assert_ok "syntax: $(basename "$f")" bash -n "$f"
done

echo ""
echo "Basic Commands"
assert_ok "help exits 0" bash "$FLEET" help
assert_ok "--version exits 0" bash "$FLEET" --version
assert_output_contains "version format" "fleet v" bash "$FLEET" --version
assert_output_contains "help contains commands" "fleet health" bash "$FLEET" help

echo ""
echo "Config"
# Health gracefully falls back to defaults when no config
FLEET_CONFIG=/nonexistent/path assert_ok "health without config works" bash "$FLEET" health

echo ""
echo "JSON Validation"
for f in "$FLEET_ROOT"/examples/*/config.json "$FLEET_ROOT"/templates/configs/*.json; do
    if [ -f "$f" ]; then
        assert_ok "valid JSON: $(basename "$(dirname "$f")")/$(basename "$f")" python3 -c "import json; json.load(open('$f'))"
    fi
done

echo ""
echo "Results: $PASS passed, $FAIL failed"
echo ""

[ "$FAIL" -eq 0 ] || exit 1
```

