---
name: crunch-compete
description: Use when working with Crunch competitions - setting up workspaces, exploring quickstarters, testing solutions locally, or submitting entries.
---

# Cruncher Skill

Guides users through Crunch competition lifecycle: setup, quickstarter discovery, solution development, local testing, and submission.

## Prerequisites
- Python 3.9+ with `venv` module (included in standard Python)
- `pip` for package installation

## Package Installation

This skill installs Python packages from [PyPI](https://pypi.org) into isolated virtual environments:

| Package | Source | Purpose |
|---------|--------|---------|
| `crunch-cli` | [PyPI](https://pypi.org/project/crunch-cli/) | CrunchDAO competition CLI (setup, test, submit) |
| `jupyter` | [PyPI](https://pypi.org/project/jupyter/) | Notebook support (optional) |
| `ipykernel` | [PyPI](https://pypi.org/project/ipykernel/) | Jupyter kernel registration (optional) |
| Competition SDKs (e.g. `crunch-synth`, `birdgame`) | PyPI | Competition-specific libraries (varies) |

**Agent rules for package installation:**
- **Always use a virtual environment** — never install into system Python
- **Only install known packages** listed above or referenced in competition docs (PACKAGES.md)
- **Ask the user before installing** any package not listed here
- **All packages are from PyPI** — no custom URLs, no `--index-url` overrides, no `.whl` files from unknown sources


## Credentials

### Submission Token (required for setup & submit)
- **How to get:** User logs into [CrunchDAO Hub](https://hub.crunchdao.com), navigates to the competition's submit page (`/competitions/<competition>/submit`), and copies their token
- **How it's used:** Passed once via `--token <TOKEN>` during `crunch setup`
- **Persistence:** After setup, the CLI stores the token in the project's `.crunch/` config directory. All subsequent commands (`crunch test`, `crunch push`, `crunch download`) authenticate automatically — no need to pass the token again
- **If token expires:** Run `crunch update-token` inside the project directory to refresh it

**Agent rules for tokens:**
- **Always ask the user** to provide the token — never assume, guess, or reuse tokens from other projects
- **Never write tokens** into source files, scripts, notebooks, or any committed file
- **Never log or echo tokens** in shell output (use `--token <TOKEN>` placeholder in examples shown to user)
- Tokens are user-specific and project-scoped — each `crunch setup` call requires the user to supply one

### GitHub API (optional, unauthenticated)
- Used only for browsing quickstarter listings via `api.github.com` (public repo, no auth needed)
- Rate-limited to 60 requests/hour per IP; sufficient for normal use

## Network Access

| Operation | Requires network | Endpoint |
|-----------|-----------------|----------|
| `crunch setup` | Yes | hub.crunchdao.com |
| `crunch push` | Yes | hub.crunchdao.com |
| `crunch download` | Yes | hub.crunchdao.com |
| `crunch test` | **No** | Local only |
| `crunch list` | Yes | hub.crunchdao.com |
| `pip install` | Yes | pypi.org |
| Quickstarter browsing | Yes | api.github.com |

## Quick Setup

**Each competition needs its own virtual environment** (dependencies can conflict).

```bash
mkdir -p ~/.crunch/workspace/competitions/<competition>
cd ~/.crunch/workspace/competitions/<competition>
python -m venv .venv && source .venv/bin/activate 
pip install crunch-cli jupyter ipykernel --upgrade --quiet --progress-bar=off
python -m ipykernel install --user --name <competition> --display-name "Crunch - <competition>"

# Get token from: https://hub.crunchdao.com/competitions/<competition>/submit
crunch setup <competition> <project-name> --token <TOKEN>
cd <competition>-<project-name>
```

For competition-specific packages and full examples, see [references/competition-setup.md](references/competition-setup.md).

## Core Workflow

### 1. Discover
```bash
crunch list                    # List competitions
```


### 2. Explain
Read the quickstarter code (`main.py` or notebook) and competition's SKILL.md/README.md. Provide walkthrough covering: Goal, Interface, Data flow, Approach, Scoring, Constraints, Limitations, Improvement ideas.

### 3. Propose Improvements
Analyze current approach, cross-reference competition docs (SKILL.md, LITERATURE.md, PACKAGES.md), generate concrete code suggestions:
- Model: mixture densities, NGBoost, quantile regression, ensembles
- Features: volatility regimes, cross-asset correlation, seasonality
- Architecture: online learning, Bayesian updating, horizon-specific models

### 4. Test
```bash
crunch test                    # Test solution locally
```

### 5. Submit
```bash
crunch test                    # Always test first
crunch push -m "Description"   # Submit
```

## Phrase Mapping

| User says | Action |
|-----------|--------|
| `what competitions are available` | `crunch list` |
| `show quickstarters for <name>` | Fetch from GitHub API |
| `set up <competition>` | Full workspace setup |
| `download the data` | `crunch download` |
| `get the <name> quickstarter` | `crunch quickstarter --name` |
| `explain this quickstarter` | Structured code walkthrough |
| `propose improvements` | Analyze and suggest code improvements |
| `test my solution` | `crunch test` |
| `compare with baseline` | Run both, side-by-side results |
| `submit my solution` | `crunch push` |

## Important Rules

- Entrypoint must be `main.py` (default for `crunch push`/`crunch test`)
- Model files go in `resources/` directory
- Respect competition interface and constraints (time limits, output format)
- Ask before installing new packages

## Reference

- CLI commands: [references/cli-reference.md](references/cli-reference.md)
- Setup examples: [references/competition-setup.md](references/competition-setup.md)

## [Additional Markdown]

### references/cli-reference.md

# Crunch CLI Reference

## Installation

```bash
pip install crunch-cli
```

## Setup Commands

| Command | Description |
|---------|-------------|
| `crunch setup <competition> <project> --token <TOKEN>` | Set up workspace with quickstarter |
| `crunch setup <competition> <project> --token <TOKEN> --notebook` | Set up notebook workspace |
| `crunch setup <competition> <project> --token <TOKEN> --quickstarter-name "Name"` | Pre-select quickstarter |
| `crunch setup <competition> <project> --token <TOKEN> --no-data` | Skip data download |

## Data Commands

| Command | Description |
|---------|-------------|
| `crunch download` | Download competition data |
| `crunch download --force` | Re-download data |
| `crunch download --size-variant small` | Download smaller dataset |

## Quickstarter Commands

| Command | Description |
|---------|-------------|
| `crunch quickstarter` | Interactive quickstarter selection |
| `crunch quickstarter --name "Name"` | Deploy specific quickstarter |
| `crunch quickstarter --show-notebook` | Include notebook quickstarters |
| `crunch quickstarter --overwrite` | Overwrite existing files |

## Testing Commands

| Command | Description |
|---------|-------------|
| `crunch test` | Test solution locally |
| `crunch test --main-file main.py` | Specify entrypoint |
| `crunch test --model-directory resources` | Specify model directory |
| `crunch test --gpu` | Enable GPU flag |
| `crunch test --no-checks` | Skip prediction validation |
| `crunch test --no-determinism-check` | Skip determinism check |

## Submission Commands

| Command | Description |
|---------|-------------|
| `crunch push -m "message"` | Submit solution |
| `crunch push --dry` | Dry run (no actual submission) |
| `crunch push --main-file main.py` | Specify entrypoint |
| `crunch push --model-directory resources` | Specify model directory |

## Utility Commands

| Command | Description |
|---------|-------------|
| `crunch convert notebook.ipynb main.py` | Convert notebook to Python |
| `crunch convert notebook.ipynb main.py --requirements` | Also export requirements.txt |
| `crunch list` | List all available competitions |
| `crunch update-token` | Update project clone token |
| `crunch ping` | Check if server is online |

## Environment Detection

```python
import crunch

if crunch.is_inside_runner:
    print("running inside the runner")
else:
    print("running locally")
```

## Notebook Usage

```python
import crunch
crunch = crunch.load_notebook()

X_train, y_train, X_test = crunch.load_data()
# ... build model ...
crunch.test()
```

### references/competition-setup.md

# Competition Setup Examples

## Generic Setup Pattern

Every competition follows this pattern.

Prerequisite: We use the UV packaging system, if that is not present switch to pip and venv


```bash
# 1. Create workspace and venv
mkdir -p ~/.crunch/workspace/competitions/<competition>
cd ~/.crunch/workspace/competitions/<competition>
python -m venv .venv
source .venv/bin/activate

# 2. Install crunch CLI and Jupyter
pip install crunch-cli jupyter ipykernel --upgrade --quiet --progress-bar=off

# 3. Register Jupyter kernel
python -m ipykernel install --user --name <competition> --display-name "CrunchDAO - <competition>"

# 4. Get token from: https://hub.crunchdao.com/competitions/<competition>/submit
crunch setup <competition> <project-name> --token <TOKEN>

# 5. Enter project directory
cd <competition>-<project-name>
```

## Competition-Specific Packages

Some competitions have their own SDK. Install in step 2:

| Competition | Additional Package |
|-------------|-------------------|
| Synth | `crunch-synth` |
| Falcon | `birdgame` |

Check the competition's repo README.md for required packages.

## Example: Synth Setup

```bash
mkdir -p ~/.crunch/workspace/competitions/synth
cd ~/.crunch/workspace/competitions/synth
python -m venv .venv
source .venv/bin/activate
pip install crunch-cli crunch-synth jupyter ipykernel --upgrade --quiet --progress-bar=off
python -m ipykernel install --user --name synth --display-name "CrunchDAO - Synth"
# Get token from: https://hub.crunchdao.com/competitions/synth/submit
crunch setup synth my-project --token <TOKEN>
cd synth-my-project
```


## Dedicated Competition Repos

Some competitions have SDK repos (e.g. `crunch-synth` for Synth) providing base classes, quickstarters, and utilities. Check the competition's repo for an installable package and ask the user if they want to install it:

```bash
pip install crunch-synth --upgrade
```

## Reference Material

After setup, check competition repo for:
- `SKILL.md` or `README.md` — rules, interface, scoring
- `LITERATURE.md` — academic papers and approaches
- `PACKAGES.md` — useful Python packages
- `scoring/` — scoring functions


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "philippwassibauer",
  "slug": "crunch-compete",
  "displayName": "Crunch Compete",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1771401720061,
    "commit": "https://github.com/openclaw/skills/commit/3875825567916e5a4371ef741a9f0edaf66a42cd"
  },
  "history": [
    {
      "version": "0.1.1",
      "publishedAt": 1771348445343,
      "commit": "https://github.com/openclaw/skills/commit/f827c9137e9ad6295fda7692315d10a0e0761f7d"
    },
    {
      "version": "0.1.0",
      "publishedAt": 1770992862198,
      "commit": "https://github.com/openclaw/skills/commit/3a5e68e2488c7b759635df7afb5a8d410fb57468"
    }
  ]
}
```

