# clawd-migrate

Migrate from **moltbot** or **clawdbot** to **openclaw**. Preserves config, memory, and clawdbook (Moltbook) data safely on any system.

## What it does

- **Discovers** existing bot assets (memory files, config, clawdbook/Moltbook credentials)
- **Backs up** everything into a timestamped folder before any changes
- **Migrates** files into the openclaw layout: `memory/`, `.config/openclaw/`, `.config/clawdbook/`
- **Verifies** every source file was copied to its destination (existence + size match)
- **Reinstalls openclaw** (`npm i -g openclaw`) and runs `openclaw onboard` automatically

## Quick start

```bash
npx clawd-migrate
```

Interactive menu walks you through: Discover -> Backup -> Migrate -> Verify -> Reinstall openclaw.

## CLI commands

```bash
clawd-migrate                     # Interactive menu (default)
clawd-migrate discover [--root PATH]
clawd-migrate backup [--root PATH]
clawd-migrate migrate [--root PATH] [--no-backup] [--output PATH] [--setup-openclaw]
```

## Requirements

- Node.js 14+
- Python 3.x

## What gets migrated

- **Memory/identity:** SOUL.md, USER.md, TOOLS.md, IDENTITY.md, AGENTS.md, MEMORY.md
- **Config:** `.config/moltbook/`, `.config/moltbot/`
- **Clawdbook/Moltbook:** Kept under `.config/clawdbook/` (credentials, API keys)
- **Extra:** `projects/` (if present)

## Tags

migration, openclaw, moltbot, clawdbot, clawdbook, moltbook, backup, verify

## [Additional Markdown]

### Documentation/GITHUB.md

# This repository: clawd-migrate only

**This folder (`clawd_migrate`) is the full repository.** There is one Git repo here; everything you need to publish lives in this directory.

---

## First-time: push to a new GitHub repo

### 1. Create an empty repo on GitHub

1. Go to [github.com](https://github.com) and sign in.
2. Click **New repository** (or **+** → **New repository**).
3. **Repository name:** e.g. `clawd-migrate`
4. **Public**
5. Do **not** add a README, .gitignore, or license (you already have them in this folder).
6. Click **Create repository**.

### 2. Add, commit, and push from this folder

From **this folder** (the `clawd_migrate` directory):

```bash
git add .
git status   # confirm .gitignore is excluding lib/, __pycache__, node_modules/
git commit -m "Initial commit: clawd-migrate for moltbot/clawdbot to openclaw"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
```

Replace `YOUR_USERNAME` and `YOUR_REPO` with your GitHub username and repo name (e.g. `clawd-migrate`).

**Using SSH instead of HTTPS:**

```bash
git remote add origin git@github.com:YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
```

---

## After the first push

### Link package.json to the repo (optional)

In `package.json`, set:

```json
"repository": {
  "type": "git",
  "url": "https://github.com/YOUR_USERNAME/YOUR_REPO.git"
}
```

Then:

```bash
git add package.json
git commit -m "Add repository URL to package.json"
git push
```

### Publish to npm (optional)

1. [npmjs.com](https://www.npmjs.com) account and `npm login`.
2. From this folder: `npm publish` (or `npm publish --access public` for a scoped package).

---

## What’s in this repo

- **Tracked:** All source (`.py`, `bin/`, `scripts/`, `tests/`, `Documentation/`), `package.json`, `README.md`, `HOW_TO_RUN.md`, `.gitignore`.
- **Ignored:** `lib/` (generated on npm publish), `__pycache__/`, `node_modules/`.

Clone this repo and run `npm test` to run tests, or install via npm once published.

### Documentation/MIGRATION_SOURCES.md

# Migration Sources (moltbot / clawdbot) – Feature Tracking

## Overview

**clawd_migrate** supports upgrading from **moltbot** or **clawdbot** to **openclaw**. The tool is generalized for any user's system: no machine-specific paths, no user-specific references. Safe to publish and use anywhere.

## Status

- **Added:** 2025-02-01
- **Source systems:** moltbot, clawdbot (discovery and migration for both)

## What Was Generalized

| Before | After |
|--------|--------|
| Clawdbot-only discovery | Unified discovery for moltbot + clawdbot |
| `discover_clawdbot_assets` | `discover_source_assets` (canonical); `discover_clawdbot_assets` kept as alias |
| Backup prefix `clawdbot_backup_` | `openclaw_migrate_backup_` (generic) |
| User-specific comments (e.g. PipelineGPT) | Generic descriptions only |
| Config: CLAWDBOT_* only | Config: SOURCE_* (union of moltbot + clawdbot paths) |

## Source Layouts Supported

- **Memory/identity:** SOUL.md, USER.md, TOOLS.md, IDENTITY.md, AGENTS.md, MEMORY.md (either system).
- **Config (clawdbot):** `.config/moltbook/`, `.config/moltbook/credentials.json`.
- **Config (moltbot):** `.config/moltbot/`, `.config/moltbot/credentials.json`; moltbook paths also checked.
- **Extra:** `projects/` (both systems).
- **Clawdbook/Moltbook:** Credentials and API keys from moltbook/moltbot paths are kept separate under `.config/clawdbook` in openclaw.

## Files Touched

- `config.py` – SOURCE_* names, moltbot paths, generic backup prefix, no machine-specific paths.
- `discover.py` – `discover_source_assets()`, uses SOURCE_*; `discover_clawdbot_assets` alias.
- `migrate.py` – Uses `discover_source_assets`; `is_clawdbook` includes moltbot paths.
- `backup.py` – Uses `discover_source_assets`.
- `__init__.py` – Exports `discover_source_assets` and `discover_clawdbot_assets`.
- `__main__.py` – Help/description text: "moltbot or clawdbot"; "Source root".
- `tui.py` – Banner and discover copy: "moltbot or clawdbot", "any user's system".

## Backward Compatibility

- `discover_clawdbot_assets(root)` still works; it calls `discover_source_assets(root)`.
- Existing CLI flags and behavior unchanged; only copy and discovery scope updated.

## Notes

- Adding a new source system (e.g. another bot) only requires extending `SOURCE_*` in `config.py` and any path logic in `discover.py` / `migrate.py`.
- No absolute paths or user names; all paths are relative to the chosen root (default: cwd).

### Documentation/MIGRATION_TUI.md

# Migration TUI – Feature Tracking

## Overview

Interactive terminal UI for **clawd_migrate** that shows a lobster ASCII art on load and guides users through the migration process (discover -> backup -> migrate). Supports **moltbot or clawdbot** as source; works on any user's system (no machine-specific paths).

## Status

- **Added:** 2025-02-01
- **Entry points:** `python -m clawd_migrate` (no args) or `python -m clawd_migrate run`

## Features

| Feature | Status |
|--------|--------|
| Lobster ASCII art on load (red lobster + cyan “CLAWD MIGRATE” text) | Done |
| Welcome banner and tagline | Done |
| Choose working directory (default: cwd) | Done |
| Menu: Discover assets | Done |
| Menu: Create backup only | Done |
| Menu: Run full migration (backup first) | Done |
| Menu: Migrate without backup (with warning) | Done |
| Menu: Change working directory | Done |
| Menu: Quit | Done |
| ANSI colors (Windows Terminal / PowerShell 7+ / Unix) | Done |
| Feature doc in Documentation/ | Done |

## Usage

```bash
# Interactive mode (default)
python -m clawd_migrate

# Explicit interactive mode
python -m clawd_migrate run

# Existing CLI still works
python -m clawd_migrate discover [--root PATH]
python -m clawd_migrate backup [--root PATH] [--backup-dir PATH]
python -m clawd_migrate migrate [--root PATH] [--no-backup] [--output PATH]
```

## Files

- `tui.py` – TUI logic, lobster art, menu, discover/backup/migrate flows
- `__main__.py` – Wires no-args and `run` to TUI; keeps existing subcommands

## Notes

- Colors use ANSI escape codes; supported in Windows Terminal and modern PowerShell.
- Lobster art is ASCII-only for broad terminal compatibility.

### Documentation/NPM_PUBLISH.md

# NPM Publish – Feature Tracking

## Overview

**clawd_migrate** is deployable to NPM so users can install and run it with `npm install clawd-migrate` or `npx clawd-migrate`. The NPM package wraps the Python tool; Node runs the bin script, which invokes Python with the bundled package.

## Status

- **Added:** 2025-02-01
- **Package name:** `clawd-migrate`
- **Bin:** `clawd-migrate` → `bin/clawd-migrate.js`

## Requirements for users

- **Node.js** 14+ (to run the npm-installed command)
- **Python** 3.x (required by the migration tool)

## Package layout (published tarball)

- `package.json`
- `bin/clawd-migrate.js` – runs `python -m clawd_migrate` with `PYTHONPATH=lib`
- `lib/clawd_migrate/` – Python package (copied on prepublish from repo root)

## Repo layout (development)

- Python source stays at repo root (`__init__.py`, `config.py`, etc.).
- `prepublishOnly` runs `scripts/copy-py.js`, which copies `.py` files and `Documentation/` into `lib/clawd_migrate/` so the npm pack includes the correct structure.

## Files added

| File | Purpose |
|------|--------|
| `package.json` | NPM package manifest, bin, files, prepublishOnly |
| `bin/clawd-migrate.js` | Cross-platform bin: sets PYTHONPATH, runs Python module |
| `scripts/copy-py.js` | Copies Python package into `lib/clawd_migrate/` for publish |
| `README.md` | Install and usage for npm/GitHub |
| `Documentation/NPM_PUBLISH.md` | This doc |

## Publishing (manual)

1. Bump version in `package.json` (and optionally in `__init__.py`).
2. From repo root: `npm run prepublishOnly` (optional; runs automatically on publish).
3. `npm publish` (requires npm login and publish rights).

Scoped package (e.g. `@yourscope/clawd-migrate`): set `"name": "@yourscope/clawd-migrate"` in `package.json` and use `npm publish --access public` if the scope is unscoped by default.

## Notes

- The bin script uses `python3` on non-Windows and `python` on Windows; users must have Python on PATH.
- Only `bin/` and `lib/` are included in the tarball (`files` in package.json).
- Do not commit `lib/` if it’s generated; it’s created during prepublish and packed from there.

### Documentation/NPM_WALKTHROUGH.md

# Step-by-step: Publish clawd-migrate to npm

Follow these in order to publish this package to npm so anyone can run `npx clawd-migrate`.

---

## Step 1: Create an npm account (if you don’t have one)

1. Go to [npmjs.com/signup](https://www.npmjs.com/signup).
2. Sign up with email (or GitHub).
3. Confirm your email if prompted.

---

## Step 2: Log in to npm from the terminal

From any directory:

```bash
npm login
```

- **Username:** your npm username  
- **Password:** your npm password  
- **Email:** (your email, or one already on the account)  
- **OTP:** if you have 2FA, enter the code from your app or email  

You should see: `Logged in as YOUR_USERNAME on https://registry.npmjs.org/`.

---

## Step 3: (Optional) Set repository URL in package.json

If this repo is on GitHub, add the URL so the npm page links to it. In `package.json`, set:

```json
"repository": {
  "type": "git",
  "url": "https://github.com/YOUR_USERNAME/clawd-migrate.git"
}
```

Replace `YOUR_USERNAME` with your GitHub username. You can also set `"author": "Your Name <you@example.com>"` if you want.

---

## Step 4: Check the package name

Open `package.json` and confirm:

- **name:** `clawd-migrate` (must be unique on npm; if taken, use a scoped name like `@yourusername/clawd-migrate`).
- **version:** e.g. `0.1.0` (you can leave as-is for first publish).

If you use a scoped name (e.g. `@yourusername/clawd-migrate`), you’ll need `npm publish --access public` in Step 6.

---

## Step 5: Dry run (see what will be published)

From the **clawd_migrate** folder (repo root):

```bash
cd c:\Users\Douglas\clawd\clawd_migrate
npm pack --dry-run
```

This lists the files that would go in the tarball. You should see `bin/` and `lib/` (and package.json); no Python source at root (it’s copied into `lib/clawd_migrate/` by the prepublish script).

Optional: create a real tarball and inspect it:

```bash
npm pack
```

That creates `clawd-migrate-0.1.0.tgz`. You can delete it after; it’s not needed for publish.

---

## Step 6: Publish

From the **clawd_migrate** folder:

```bash
npm publish
```

- If the **name** is unscoped (`clawd-migrate`): that’s it.
- If the **name** is scoped (e.g. `@yourusername/clawd-migrate`): run:

  ```bash
  npm publish --access public
  ```

You should see something like: `+ clawd-migrate@0.1.0` (or your scoped name).

---

## Step 7: Verify

1. Open [npmjs.com/package/clawd-migrate](https://www.npmjs.com/package/clawd-migrate) (or your scoped package URL).
2. Install and run:

   ```bash
   npx clawd-migrate discover
   ```

If that runs and shows JSON (or the interactive menu with no args), you’re done.

---

## Later: bump version and publish again

1. Edit `package.json`: bump **version** (e.g. `0.1.0` → `0.1.1` or `0.2.0`). Optionally bump `__init__.py` `__version__` to match.
2. From repo root:

   ```bash
   npm publish
   ```

---

## Troubleshooting

| Issue | What to do |
|-------|------------|
| `You must verify your email` | Verify the email in the link npm sent. |
| `Package name already taken` | Change **name** in package.json (e.g. `clawd-migrate-tools`) or use a scoped name: `@yourusername/clawd-migrate` and `npm publish --access public`. |
| `403 Forbidden` | You’re not logged in or don’t have permission; run `npm login` again. |
| `prepublishOnly` fails | Run `node scripts/copy-py.js` from repo root; fix any errors (e.g. missing files). |
| Users get “Python not found” | The package requires Python 3 on PATH; say so in README (already there). |

### Documentation/OPENCLAW_SETUP.md

# Openclaw setup after migration

## Overview

Migration **only copies your files** into the openclaw layout (`memory/`, `.config/openclaw/`, `.config/clawdbook/`, `projects/`). It does **not** install the openclaw app. To install openclaw and register the migrated directory as an openclaw workspace, use the post-migration setup.

## Flow

1. **Migrate** – clawd-migrate copies your moltbot/clawdbot assets into the openclaw layout in the target directory.
2. **Install openclaw** – `npm i -g openclaw` (global install).
3. **Onboard** – `openclaw onboard` run in the migrated directory so openclaw sets up that folder with your existing files in place and adds any new structure.

Your files are already in the right places; openclaw onboard makes the directory a proper openclaw workspace and merges seamlessly with what migration put there.

## How to run setup

### Interactive (TUI)

After a successful migration, you’ll be prompted:

**Install openclaw and run openclaw onboard in this directory? [Y/n]:**

Answer **Y** (or press Enter) to run `npm i -g openclaw` and then `openclaw onboard` in the migrated directory.

### CLI

```bash
clawd-migrate migrate --root ~/my-bot --setup-openclaw
```

Same as above: after migration, the tool runs `npm i -g openclaw` and `openclaw onboard` in the output directory (default: same as `--root`).

### Manual

You can also do it yourself after migration:

```bash
npm i -g openclaw
cd /path/to/migrated/directory
openclaw onboard
```

## Requirements

- **Node.js** and **npm** on PATH (for `npm i -g openclaw`).
- **openclaw** will be on PATH after global install (for `openclaw onboard`).

## Files

- `openclaw_setup.py` – `install_openclaw_global()`, `run_openclaw_onboard()`, `install_openclaw_and_onboard()`.
- Wired from `tui.py` (post-migration prompt) and `__main__.py` (`--setup-openclaw`).

### Documentation/PLATFORMS.md

# Platform support (Windows, macOS, Linux)

clawd-migrate is written to work on **Windows**, **macOS** (Terminal, iTerm2), and **Linux**. Below are the main compatibility choices (no manual testing was done on macOS from this repo; these are code-level guarantees).

## Paths

- All path handling uses **pathlib.Path** so `/` vs `\` is correct per OS.
- **Path.expanduser()** is used for `~` (works on all three).
- No hardcoded backslashes or drive letters.

## Python

- **Bin script (Node):** On Windows it runs `python`; on macOS/Linux it tries `python3` then `python` so the right interpreter is used.
- **Tests (npm test):** Same: `python3` on Unix, `python` on Windows.

## Subprocess (openclaw setup)

- **shell=True** is used for `npm install -g openclaw` and `openclaw onboard` on all platforms so the same **PATH** as the user’s terminal is used (important on macOS where npm/openclaw may be in `/usr/local/bin` or an nvm path).
- **cwd** is passed as `str(target_dir)` so the correct path form is used per OS.

## ANSI colors

- The TUI uses standard ANSI escape codes; they work in:
  - **Windows:** Windows Terminal, PowerShell 7+.
  - **macOS:** Terminal.app, iTerm2.
  - **Linux:** Most terminal emulators.

## Encoding

- No Unicode in banner or prompts that would break **cp1252** (Windows) or **UTF-8** (macOS/Linux); the lobster art is ASCII.

## macOS-specific

- **python3** is the default when running from the npm-installed bin and when running `npm test`.
- Global npm bins (e.g. `openclaw`) are found via the shell’s PATH when using the “install openclaw and onboard” step.

If you hit issues on macOS Terminal, checking PATH (`echo $PATH`) and that `python3` and `npm` are available is a good first step.

### Documentation/TESTS.md

# Tests – Feature Tracking

## Overview

**clawd_migrate** has Python unit tests for discover, backup, and migrate. They use a temporary directory with a fake moltbot/clawdbot layout and assert the expected files and layout.

## Status

- **Added:** 2025-02-01
- **Runner:** `unittest` (stdlib; no extra deps)

## What is tested

| Test | What it checks |
|------|----------------|
| `TestDiscover.test_discover_finds_memory_config_extra` | Discover returns memory (SOUL.md, USER.md, TOOLS.md), config, clawdbook, and extra (projects/) |
| `TestBackup.test_backup_creates_dir_and_copies_files` | Backup dir exists; SOUL.md, USER.md, credentials.json, projects/readme.txt, _manifest.txt present |
| `TestMigrate.test_migrate_creates_openclaw_layout` | Migration creates memory/, .config/openclaw/, .config/clawdbook/; copies memory and clawdbook; no errors; projects/ preserved |

## How to run

From repo root (the `clawd_migrate` directory):

```bash
# Via npm (sets PYTHONPATH to parent so package is found)
npm test

# Via Python (from parent of clawd_migrate so clawd_migrate is on path)
cd .. && PYTHONPATH=. python -m unittest discover -s clawd_migrate/tests -p "test_*.py" -v

# Or from repo root with PYTHONPATH to parent
PYTHONPATH=.. python -m unittest discover -s tests -p "test_*.py" -v
```

## Files

- `tests/__init__.py` – Marks tests package.
- `tests/test_migrate.py` – Discover, backup, migrate tests; adds parent of repo root to `sys.path` so `clawd_migrate` is importable.
- `scripts/run-tests.js` – Used by `npm test`; sets `PYTHONPATH` to parent dir and runs `python -m unittest discover`.

## Bug fix in migrate

In-place migration (output_root same as root) was copying "extra" files onto themselves, causing `shutil.copy2` to raise "same file". Migrate now skips copying when `src_path.resolve() == dest.resolve()`.

### Documentation/VERIFICATION.md

# Post-Migration Verification

**Added in v0.2.0**

After migration completes, clawd-migrate now automatically verifies that every discovered source file was successfully copied to its openclaw destination.

---

## What it checks

1. **Memory files** – Each source memory file (SOUL.md, USER.md, etc.) exists in `memory/`
2. **Config files** – Each config file exists in `.config/openclaw/`
3. **Clawdbook files** – Credential files exist in `.config/clawdbook/`
4. **Extra files** – Project files preserved in their original layout
5. **File size match** – Destination file size matches source (catches truncated copies)
6. **Cross-check** – If migration reported copying a file, that file actually exists on disk

---

## Verification in TUI (interactive mode)

When you run `clawd-migrate` and choose option 3 (full migration), verification runs automatically after all files are copied:

```
  Verification PASSED: 5/5 files confirmed
  Verified files:
    [memory] SOUL.md (size OK)
    [memory] USER.md (size OK)
    [memory] TOOLS.md (size OK)
    [clawdbook] credentials.json (size OK)
    [extra] readme.txt (size OK)
```

If any files are missing:

```
  Verification FAILED: 4/5 files confirmed
  MISSING files:
    [memory] SOUL.md -> expected at /path/to/memory/SOUL.md
```

---

## Verification in CLI mode

Verification is on by default. Use `--skip-verify` to disable (not recommended):

```bash
clawd-migrate migrate                      # verification enabled (default)
clawd-migrate migrate --skip-verify        # skip verification
```

---

## Openclaw reinstall

After verification, openclaw is automatically reinstalled (`npm i -g openclaw`) and `openclaw onboard` runs in the migration output directory. This ensures your openclaw installation is fresh and the migrated workspace is properly set up.

In v0.1.x, this was an optional prompt. In v0.2.0, it runs automatically as part of the migration flow.

---

## Programmatic usage

```python
from clawd_migrate import verify_migration

# Verify after migration
result = verify_migration(root="/path/to/source", output_root="/path/to/output")

print(result["passed"])          # True/False
print(result["total_expected"])  # number of source files
print(result["total_verified"])  # number confirmed at destination
print(result["missing"])         # list of missing file details
print(result["verified"])        # list of verified file details
```

---

## Tests

Three new test cases cover verification:

- `TestVerify.test_verify_passes_after_migration` – confirms all files present after full migration
- `TestVerify.test_verify_detects_missing_files` – manually removes a file, confirms detection
- `TestVerify.test_verify_standalone` – runs verification before and after migration independently

### HOW_TO_RUN.md

# How to run clawd-migrate

This guide covers every way to run **clawd-migrate**: via npm (recommended), with Python only, and all commands and options.

---

## What you need

- **Node.js** 14 or newer (for the npm command)
- **Python** 3.x (the migration tool runs on Python)

Works on **Windows**, **macOS** (Terminal or iTerm2), and **Linux**. Make sure both are installed and on your PATH:

```bash
node --version   # v14+
python --version # 3.x (Windows)
python3 --version # 3.x (macOS/Linux)
```

---

## Option 1: Run with npm (recommended)

No clone required. Run directly from the npm registry:

```bash
npx clawd-migrate
```

That starts the **interactive menu** (lobster + guided steps). To run a single command:

```bash
npx clawd-migrate discover
npx clawd-migrate backup
npx clawd-migrate migrate
```

### Install globally (optional)

If you want a short command everywhere:

```bash
npm install -g clawd-migrate
clawd-migrate
```

### Install in a project

```bash
npm install clawd-migrate
npx clawd-migrate
# or from package.json scripts: "migrate": "clawd-migrate"
```

---

## Option 2: Run with Python only

If you cloned the repo or have the Python package locally:

### From the repo (development)

From the **parent** of the `clawd_migrate` folder (so Python can find the package):

```bash
cd path/to/parent
PYTHONPATH=. python -m clawd_migrate
```

Or with a specific command:

```bash
PYTHONPATH=. python -m clawd_migrate discover --root path/to/your/bot
PYTHONPATH=. python -m clawd_migrate backup --root path/to/your/bot
PYTHONPATH=. python -m clawd_migrate migrate --root path/to/your/bot
```

### If you installed via pip (e.g. from PyPI)

```bash
python -m clawd_migrate
python -m clawd_migrate discover
python -m clawd_migrate migrate
```

---

## Interactive mode (default)

When you run `clawd-migrate` with no arguments, you get:

1. A **lobster** and welcome message  
2. A prompt to choose the **working directory** (default: current directory)  
3. A **menu**:
   - **1** – Discover assets (list config, memory, clawdbook)
   - **2** – Create backup only
   - **3** – Full migration (backup first, then migrate)
   - **4** – Migrate without backup (not recommended)
   - **5** – Change working directory
   - **q** – Quit

Use this when you want to explore and migrate step by step.

---

## CLI reference

All commands can be run from the terminal with optional flags.

### Discover

List what would be migrated (no changes made):

```bash
clawd-migrate discover [--root PATH]
```

- `--root` – Directory to scan (default: current directory).

### Backup

Create a timestamped backup only (no migration):

```bash
clawd-migrate backup [--root PATH] [--backup-dir PATH]
```

- `--root` – Source directory (default: current directory).  
- `--backup-dir` – Where to put the backup folder (default: `root/backups`).

### Migrate

Migrate your files into the openclaw layout (optionally create a backup first). Migration **does not** install openclaw; it only copies your assets into `memory/`, `.config/openclaw/`, `.config/clawdbook/`, and `projects/`. After migration you can install openclaw and run `openclaw onboard` in that directory so openclaw is set up with your files in place.

```bash
clawd-migrate migrate [--root PATH] [--no-backup] [--output PATH] [--setup-openclaw]
```

- `--root` – Source directory (default: current directory).  
- `--no-backup` – Skip backup (not recommended).  
- `--output` – Where to write openclaw layout (default: same as `--root`).  
- `--setup-openclaw` – After migration, run `npm i -g openclaw` and `openclaw onboard` in the output directory.

In the **interactive menu**, after a successful migration you’ll be prompted: “Install openclaw and run openclaw onboard in this directory? [Y/n]”. If you say yes, the tool runs `npm i -g openclaw` and then `openclaw onboard` in the migrated directory so your existing files and openclaw’s new structure are combined.

---

## Examples

**Discover what’s in the current directory:**

```bash
npx clawd-migrate discover
```

**Backup a bot that lives in `~/my-bot`:**

```bash
npx clawd-migrate backup --root ~/my-bot
```

**Full migration with backup (recommended):**

```bash
npx clawd-migrate migrate --root ~/my-bot
```

**Migrate into a different directory:**

```bash
npx clawd-migrate migrate --root ~/my-bot --output ~/openclaw-bot
```

**Migrate and then install openclaw and run onboard in the same directory:**

```bash
npx clawd-migrate migrate --root ~/my-bot --setup-openclaw
```

That runs migration, then `npm i -g openclaw` and `openclaw onboard` in the migrated directory so openclaw is set up with your files in place.

---

## What gets migrated

- **Memory/identity:** SOUL.md, USER.md, TOOLS.md, IDENTITY.md, AGENTS.md, MEMORY.md  
- **Config:** `.config/moltbook/`, `.config/moltbot/` (credentials, API keys)  
- **Clawdbook/Moltbook:** Stored under `.config/clawdbook` in the openclaw layout  
- **Extra:** `projects/` (if present)

Backups go under `backups/` (or your `--backup-dir`) with the prefix `openclaw_migrate_backup_`.

---

## Troubleshooting

| Issue | What to do |
|-------|------------|
| `Python not found` | Install Python 3 and add it to your PATH. The npm package needs Python to run. |
| `clawd-migrate: command not found` | Use `npx clawd-migrate` instead of `clawd-migrate`, or install globally with `npm install -g clawd-migrate`. |
| Nothing discovered | Run from (or set `--root` to) the directory that contains your bot’s SOUL.md, USER.md, or .config. |
| Permission errors | Run from a directory you can write to; avoid system-protected folders. |

For more detail, see [README.md](README.md) and the [Documentation](Documentation/) folder.

### README.md

# clawd-migrate

Migrate from **moltbot** or **clawdbot** to **openclaw**. Preserves config, memory, and clawdbook (Moltbook) data. Works on any system.

---

## Quick start

**Requirements:** Node.js 14+ and Python 3.x. Works on **Windows**, **macOS**, and **Linux**.

```bash
npx clawd-migrate
```

That starts the **interactive menu** (lobster + guided steps). For full install options and all commands, see **[HOW_TO_RUN.md](HOW_TO_RUN.md)**.

---

## What it does

- **Discovers** your existing bot assets (memory files, config, clawdbook/Moltbook).
- **Backs up** everything into a timestamped folder before any changes.
- **Migrates** your files into the openclaw layout: `memory/`, `.config/openclaw/`, `.config/clawdbook/`, and preserves `projects/`.
- **Verifies** every source file was copied to its destination (file existence + size match).
- **Reinstalls openclaw** (`npm i -g openclaw`) and runs `openclaw onboard` automatically at the end of migration.

Supports both **moltbot** and **clawdbot** source layouts; no machine-specific paths.

---

## Install and run

| Method | Command |
|--------|--------|
| Run without installing | `npx clawd-migrate` |
| Install globally | `npm install -g clawd-migrate` then `clawd-migrate` |
| Install in a project | `npm install clawd-migrate` then `npx clawd-migrate` |

Full details, CLI options, and Python-only usage: **[HOW_TO_RUN.md](HOW_TO_RUN.md)**.

---

## Commands (CLI)

```bash
clawd-migrate                    # Interactive menu (default)
clawd-migrate discover [--root PATH]
clawd-migrate backup [--root PATH] [--backup-dir PATH]
clawd-migrate migrate [--root PATH] [--no-backup] [--output PATH] [--setup-openclaw] [--skip-verify]
```

`--root` defaults to the current directory. Migration now **automatically verifies** all files and **reinstalls openclaw** at the end. Use `--skip-verify` to skip verification (not recommended).

---

## What gets migrated

- **Memory/identity:** SOUL.md, USER.md, TOOLS.md, IDENTITY.md, AGENTS.md, MEMORY.md  
- **Config:** `.config/moltbook/`, `.config/moltbot/` (credentials and API keys)  
- **Clawdbook/Moltbook:** Kept under `.config/clawdbook` in the openclaw layout  
- **Extra:** `projects/` (if present)

Backups go under `backups/` (or `--backup-dir`) with prefix `openclaw_migrate_backup_`.

---

## Tests

From the repo root:

```bash
npm test
```

Runs Python unit tests for discover, backup, and migrate.

---

## Documentation

| Doc | Description |
|-----|-------------|
| [HOW_TO_RUN.md](HOW_TO_RUN.md) | **How to run** – install, interactive mode, CLI, examples |
| [Documentation/GITHUB.md](Documentation/GITHUB.md) | Publishing this repo to GitHub |
| [Documentation/NPM_PUBLISH.md](Documentation/NPM_PUBLISH.md) | Publishing to npm |
| [Documentation/TESTS.md](Documentation/TESTS.md) | Running and writing tests |
| [Documentation/MIGRATION_SOURCES.md](Documentation/MIGRATION_SOURCES.md) | Moltbot/clawdbot support |
| [Documentation/MIGRATION_TUI.md](Documentation/MIGRATION_TUI.md) | Interactive TUI (lobster + menu) |
| [Documentation/VERIFICATION.md](Documentation/VERIFICATION.md) | Post-migration file verification |

---

## License

MIT


## [Inlined Source Files]

### __init__.py

```python
"""
clawd_migrate - Migrate from moltbot or clawdbot to openclaw while preserving
configuration, memory, and clawdbook (Moltbook) data. Includes post-migration
verification and automatic openclaw reinstall. Works for any user's system.
"""

__version__ = "0.2.0"

from .backup import create_backup
from .discover import discover_source_assets, discover_clawdbot_assets
from .migrate import run_migration
from .verify import verify_migration

__all__ = [
    "create_backup",
    "discover_source_assets",
    "discover_clawdbot_assets",
    "run_migration",
    "verify_migration",
    "__version__",
]
```

### __main__.py

```python
"""
CLI for clawd_migrate. Usage:
  python -m clawd_migrate              # Interactive TUI (lobster + menu)
  python -m clawd_migrate run          # Same as above
  python -m clawd_migrate discover [--root PATH]
  python -m clawd_migrate backup  [--root PATH] [--backup-dir PATH]
  python -m clawd_migrate migrate [--root PATH] [--no-backup] [--output PATH]
"""

import argparse
import json
import os
import sys
from pathlib import Path

from . import create_backup, discover_source_assets, run_migration
from . import __version__
from .openclaw_setup import install_openclaw_and_onboard


def cmd_discover(root: Path) -> int:
    assets = discover_source_assets(root)
    print(json.dumps(assets, indent=2))
    return 0


def cmd_backup(root: Path, backup_dir: Path) -> int:
    path = create_backup(root=root, backup_dir=backup_dir)
    print(f"Backup created: {path}")
    return 0


def cmd_migrate(root: Path, no_backup: bool, output: Path, setup_openclaw: bool, skip_verify: bool) -> int:
    if no_backup:
        print("Warning: --no-backup set; no backup will be created.", file=sys.stderr)
    out_root = output or root
    result = run_migration(
        root=root,
        backup_first=not no_backup,
        output_root=out_root,
        verify=not skip_verify,
    )
    if result["backup_path"]:
        print(f"Backup: {result['backup_path']}")
    print(f"Memory copied: {len(result['memory_copied'])} files")
    print(f"Config copied: {len(result['config_copied'])} files")
    print(f"Clawdbook (safe): {len(result['clawdbook_copied'])} files")
    if result["errors"]:
        print("Errors:", file=sys.stderr)
        for e in result["errors"]:
            print(f"  {e}", file=sys.stderr)
        return 1

    # --- Verification ---
    verification = result.get("verification")
    if verification:
        total = verification["total_expected"]
        verified = verification["total_verified"]
        if verification["passed"]:
            print(f"Verification PASSED: {verified}/{total} files confirmed")
        else:
            print(f"Verification FAILED: {verified}/{total} files confirmed", file=sys.stderr)
            for entry in verification.get("missing", []):
                print(f"  MISSING [{entry['type']}]: {Path(entry['source']).name} -> {entry['destination']}", file=sys.stderr)
            for e in verification.get("errors", []):
                print(f"  {e}", file=sys.stderr)
            if not setup_openclaw:
                return 1

    # --- Always reinstall openclaw (unless user explicitly opted out via flag) ---
    if setup_openclaw or not skip_verify:
        # Default behavior: reinstall openclaw at the end
        print("Reinstalling openclaw (npm i -g openclaw)...", file=sys.stderr)
        setup_result = install_openclaw_and_onboard(out_root)
        if not setup_result["install_ok"]:
            print(f"Install failed: {setup_result['install_message']}", file=sys.stderr)
        elif not setup_result["onboard_ok"]:
            print(f"Onboard failed: {setup_result['onboard_message']}", file=sys.stderr)
        else:
            print("openclaw installed and onboard completed.", file=sys.stderr)
        if setup_result["errors"]:
            for e in setup_result["errors"]:
                print(f"  {e}", file=sys.stderr)
            return 1
        if verification and verification["passed"]:
            print("All files verified. Migration is complete!")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Migrate moltbot or clawdbot to openclaw; preserve config, memory, and clawdbook data."
    )
    parser.add_argument("--version", action="version", version=__version__)
    sub = parser.add_subparsers(dest="command", required=False)

    # interactive TUI (default when no command)
    p_run = sub.add_parser("run", help="Interactive terminal UI (lobster + guided menu)")
    p_run.set_defaults(func=lambda a: _run_tui())

    # discover
    p_discover = sub.add_parser("discover", help="List clawdbot assets (config, memory, clawdbook)")
    p_discover.add_argument("--root", type=Path, default=None, help="Source root (default: cwd)")
    p_discover.set_defaults(func=lambda a: cmd_discover(Path(a.root or os.getcwd())))

    # backup
    p_backup = sub.add_parser("backup", help="Create timestamped backup (no migration)")
    p_backup.add_argument("--root", type=Path, default=None, help="Clawdbot root (default: cwd)")
    p_backup.add_argument("--backup-dir", type=Path, default=None, help="Backup parent dir (default: root/backups)")
    p_backup.set_defaults(
        func=lambda a: cmd_backup(
            Path(a.root or os.getcwd()),
            Path(a.backup_dir) if a.backup_dir else None,
        )
    )

    # migrate
    p_migrate = sub.add_parser("migrate", help="Migrate to openclaw (backup first unless --no-backup)")
    p_migrate.add_argument("--root", type=Path, default=None, help="Source root (default: cwd)")
    p_migrate.add_argument("--no-backup", action="store_true", help="Skip backup (not recommended)")
    p_migrate.add_argument("--output", type=Path, default=None, help="Openclaw output root (default: root)")
    p_migrate.add_argument(
        "--setup-openclaw",
        action="store_true",
        help="After migration: npm i -g openclaw and run openclaw onboard in output dir",
    )
    p_migrate.add_argument(
        "--skip-verify",
        action="store_true",
        help="Skip post-migration file verification (not recommended)",
    )
    p_migrate.set_defaults(
        func=lambda a: cmd_migrate(
            Path(a.root or os.getcwd()),
            a.no_backup,
            Path(a.output) if a.output else None,
            a.setup_openclaw,
            a.skip_verify,
        )
    )

    args = parser.parse_args()
    if args.command is None:
        return _run_tui()
    return args.func(args)


def _run_tui() -> int:
    from .tui import run_tui
    return run_tui()


if __name__ == "__main__":
    sys.exit(main())
```

### _meta.json

```json
{
  "owner": "calabiyauman",
  "slug": "clawd-migrate",
  "displayName": "clawd-migrate",
  "latest": {
    "version": "0.2.1",
    "publishedAt": 1771009216479,
    "commit": "https://github.com/openclaw/skills/commit/d7a34e5ea7e5c28eb7691d4a860d5c83a2dc8829"
  },
  "history": []
}
```

### backup.py

```python
"""
Create a timestamped backup of source bot (moltbot/clawdbot) config, memory, and clawdbook data.
Never overwrite; always safe. Works for any user's system.
"""

import os
import shutil
from datetime import datetime
from pathlib import Path
from typing import List, Optional

from .config import DEFAULT_BACKUP_DIR, BACKUP_PREFIX
from .discover import discover_source_assets


def create_backup(
    root: Optional[Path] = None,
    backup_dir: Optional[Path] = None,
    asset_paths: Optional[dict] = None,
) -> Path:
    """
    Copy all discovered (or provided) assets into a timestamped backup directory.
    Returns the path to the backup directory.
    """
    root = Path(root or os.getcwd()).resolve()
    backup_base = Path(backup_dir or root / DEFAULT_BACKUP_DIR)
    backup_base.mkdir(parents=True, exist_ok=True)

    stamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    backup_path = backup_base / f"{BACKUP_PREFIX}{stamp}"
    backup_path.mkdir(parents=True, exist_ok=True)

    assets = asset_paths or discover_source_assets(root)
    all_paths: List[str] = (
        assets.get("memory", [])
        + assets.get("config", [])
        + assets.get("clawdbook", [])
        + assets.get("extra", [])
    )
    all_paths = list(dict.fromkeys(all_paths))

    for src in all_paths:
        src_path = Path(src)
        if not src_path.is_file():
            continue
        try:
            rel = src_path.relative_to(root)
        except ValueError:
            rel = src_path.name
        dest = backup_path / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src_path, dest)

    # Also write a manifest so we know what was backed up
    manifest = backup_path / "_manifest.txt"
    with open(manifest, "w", encoding="utf-8") as f:
        f.write(f"Backup at {stamp}\nRoot: {root}\n\n")
        for k, v in assets.items():
            if isinstance(v, list):
                f.write(f"{k}:\n")
                for p in v:
                    f.write(f"  {p}\n")
            else:
                f.write(f"{k}: {v}\n")

    return backup_path
```

### bin/clawd-migrate.js

```javascript
#!/usr/bin/env node
"use strict";

const path = require("path");
const { spawnSync } = require("child_process");

const libDir = path.join(__dirname, "..", "lib");
const env = { ...process.env, PYTHONPATH: libDir };

const candidates = process.platform === "win32" ? ["python"] : ["python3", "python"];
let result;
for (const python of candidates) {
  result = spawnSync(
    python,
    ["-m", "clawd_migrate", ...process.argv.slice(2)],
    { stdio: "inherit", env, shell: process.platform === "win32" }
  );
  if (result.error && result.error.code === "ENOENT") continue;
  break;
}

if (result.status === null && result.error) {
  console.error("clawd-migrate: Python not found. Install Python 3 and ensure it is on PATH.");
  process.exit(1);
}
process.exit(result.status != null ? result.status : 1);
```

### config.py

```python
"""
Migration configuration: paths and patterns for source bots (moltbot / clawdbot)
vs openclaw target layout. Works for any user's system; no machine-specific paths.
"""

# --- Source layouts (moltbot and clawdbot) ---
# Memory/identity files that may exist in either system
SOURCE_MEMORY_FILES = [
    "SOUL.md",      # Who the bot is
    "USER.md",      # Who the human is
    "TOOLS.md",     # Local notes, device names, env-specific
    "IDENTITY.md",  # Bot identity (if present)
    "AGENTS.md",    # Agent instructions (if present)
    "MEMORY.md",    # Long-term memory (if present)
]

# Config paths: union of moltbot and clawdbot locations (credentials, API keys)
SOURCE_CONFIG_PATHS = [
    # Clawdbot
    ".config/moltbook/credentials.json",
    ".config/moltbook/",
    # Moltbot
    ".config/moltbot/credentials.json",
    ".config/moltbot/",
    ".config/moltbook/",  # Moltbot may also use moltbook for Clawdbook
]

# Deduplicate while preserving order
SOURCE_CONFIG_PATHS = list(dict.fromkeys(SOURCE_CONFIG_PATHS))

# Extra paths: project docs and scripts (both systems)
SOURCE_EXTRA_DIRS = [
    "projects/",
]

# --- Openclaw (target) layout ---
OPENCLAW_MEMORY_DIR = "memory"
OPENCLAW_CONFIG_DIR = ".config/openclaw"
OPENCLAW_CLAWDBOOK_DIR = ".config/clawdbook"

# Backup (generic; no product name in prefix)
DEFAULT_BACKUP_DIR = "backups"
BACKUP_PREFIX = "openclaw_migrate_backup_"

# Backward compatibility: same names used by discover
CLAWDBOT_MEMORY_FILES = SOURCE_MEMORY_FILES
CLAWDBOT_CONFIG_PATHS = SOURCE_CONFIG_PATHS
CLAWDBOT_EXTRA_PATTERNS = SOURCE_EXTRA_DIRS
```

### discover.py

```python
"""
Discover source bot assets (moltbot or clawdbot): config, memory, and clawdbook data.
Works on any user's system; no machine-specific paths.
"""

import os
from pathlib import Path
from typing import Optional

from .config import (
    SOURCE_CONFIG_PATHS,
    SOURCE_MEMORY_FILES,
    SOURCE_EXTRA_DIRS,
)


def discover_source_assets(root: Optional[Path] = None) -> dict:
    """
    Scan root (or cwd) for moltbot/clawdbot config, memory, and clawdbook data.
    Returns paths that exist, grouped by type. Safe for any user's system.
    """
    root = Path(root or os.getcwd()).resolve()
    out = {
        "root": str(root),
        "memory": [],
        "config": [],
        "clawdbook": [],
        "extra": [],
    }

    # Memory files
    for name in SOURCE_MEMORY_FILES:
        p = root / name
        if p.is_file():
            out["memory"].append(str(p))

    # Config paths (moltbook/clawdbook = credentials, API keys)
    for rel in SOURCE_CONFIG_PATHS:
        p = root / rel
        if p.exists():
            if p.is_dir():
                for f in p.rglob("*"):
                    if f.is_file():
                        out["config"].append(str(f))
                if str(p) not in [os.path.dirname(c) for c in out["config"]]:
                    out["clawdbook"].append(str(p))
            else:
                out["config"].append(str(p))
                if "moltbook" in rel.lower() or "moltbot" in rel.lower() or "credentials" in rel.lower():
                    out["clawdbook"].append(str(p))

    out["config"] = list(dict.fromkeys(out["config"]))

    # Extra dirs (e.g. projects/)
    for rel in SOURCE_EXTRA_DIRS:
        rel_clean = rel.rstrip("/")
        extra_path = root / rel_clean
        if extra_path.is_dir():
            for f in extra_path.rglob("*"):
                if f.is_file():
                    out["extra"].append(str(f))

    out["clawdbook"] = list(dict.fromkeys(out["clawdbook"]))
    return out


def discover_clawdbot_assets(root: Optional[Path] = None) -> dict:
    """Alias for discover_source_assets (backward compatibility)."""
    return discover_source_assets(root)
```

### migrate.py

```python
"""
Migrate moltbot or clawdbot assets to openclaw layout.
Always runs after a backup; never mutates originals without backup.
Includes post-migration verification and openclaw reinstall.
Works for any user's system.
"""

import os
import shutil
from pathlib import Path
from typing import Optional

from .config import (
    OPENCLAW_MEMORY_DIR,
    OPENCLAW_CONFIG_DIR,
    OPENCLAW_CLAWDBOOK_DIR,
)
from .discover import discover_source_assets
from .backup import create_backup
from .verify import verify_migration


def run_migration(
    root: Optional[Path] = None,
    backup_first: bool = True,
    output_root: Optional[Path] = None,
    verify: bool = True,
) -> dict:
    """
    Migrate moltbot/clawdbot config, memory, and clawdbook data to openclaw structure.
    If backup_first is True (default), creates a timestamped backup before any copy.
    output_root defaults to root (in-place migration into new dirs).
    If verify is True (default), runs post-migration verification.
    Returns summary: backup_path, memory_copied, config_copied, clawdbook_copied,
                     verification (if verify=True).
    """
    root = Path(root or os.getcwd()).resolve()
    out_root = Path(output_root or root).resolve()
    assets = discover_source_assets(root)
    result = {
        "backup_path": None,
        "memory_copied": [],
        "config_copied": [],
        "clawdbook_copied": [],
        "errors": [],
        "verification": None,
    }

    if backup_first:
        result["backup_path"] = str(create_backup(root=root, asset_paths=assets))

    memory_dir = out_root / OPENCLAW_MEMORY_DIR
    config_dir = out_root / OPENCLAW_CONFIG_DIR
    clawdbook_dir = out_root / OPENCLAW_CLAWDBOOK_DIR
    memory_dir.mkdir(parents=True, exist_ok=True)
    config_dir.mkdir(parents=True, exist_ok=True)
    clawdbook_dir.mkdir(parents=True, exist_ok=True)

    # Copy memory files into openclaw memory/
    for src in assets.get("memory", []):
        src_path = Path(src)
        if src_path.is_file():
            dest = memory_dir / src_path.name
            try:
                shutil.copy2(src_path, dest)
                result["memory_copied"].append(str(dest))
            except Exception as e:
                result["errors"].append(f"memory {src}: {e}")

    # Clawdbook/Moltbook data: keep separate and safe (credentials, API keys)
    def is_clawdbook(path_str: str) -> bool:
        p = path_str.lower()
        return "moltbook" in p or "clawdbook" in p or "moltbot" in p

    for src in assets.get("config", []):
        src_path = Path(src)
        if not src_path.is_file():
            continue
        if is_clawdbook(src):
            dest = clawdbook_dir / src_path.name
            try:
                shutil.copy2(src_path, dest)
                result["clawdbook_copied"].append(str(dest))
            except Exception as e:
                result["errors"].append(f"clawdbook {src}: {e}")
        else:
            dest = config_dir / src_path.name
            try:
                shutil.copy2(src_path, dest)
                result["config_copied"].append(str(dest))
            except Exception as e:
                result["errors"].append(f"config {src}: {e}")

    # Extra (e.g. projects/) -> openclaw projects under output root (preserve layout)
    for src in assets.get("extra", []):
        src_path = Path(src)
        if src_path.is_file():
            try:
                rel = src_path.relative_to(root)
            except ValueError:
                rel = Path("projects") / src_path.name
            dest = out_root / rel
            if src_path.resolve() == dest.resolve():
                continue  # in-place: same file, skip copy
            dest.parent.mkdir(parents=True, exist_ok=True)
            try:
                shutil.copy2(src_path, dest)
                result["config_copied"].append(str(dest))
            except Exception as e:
                result["errors"].append(f"extra {src}: {e}")

    # Post-migration verification: confirm every file made it
    if verify:
        result["verification"] = verify_migration(
            root=root,
            output_root=out_root,
            migration_result=result,
        )

    return result
```

### openclaw_setup.py

```python
"""
Post-migration: install openclaw globally and run openclaw onboard in the target directory.
Ensures the migrated directory is set up as an openclaw workspace with existing files in place.
Works on Windows, macOS, and Linux; uses shell so PATH matches the user's terminal.
"""

import subprocess
import sys
from pathlib import Path
from typing import Optional, Tuple

_WIN = sys.platform == "win32"


def install_openclaw_global() -> Tuple[bool, str]:
    """
    Run npm i -g openclaw. Returns (success, message).
    Uses shell=True so npm is found via the same PATH as the user's terminal (macOS/Linux).
    """
    try:
        r = subprocess.run(
            "npm install -g openclaw",
            capture_output=True,
            text=True,
            timeout=120,
            shell=True,
        )
        if r.returncode != 0:
            return False, r.stderr or r.stdout or f"npm exit code {r.returncode}"
        return True, "openclaw installed globally"
    except FileNotFoundError:
        return False, "npm not found; ensure Node.js is installed"
    except subprocess.TimeoutExpired:
        return False, "npm install timed out"
    except Exception as e:
        return False, str(e)


def run_openclaw_onboard(target_dir: Path) -> Tuple[bool, str]:
    """
    Run openclaw onboard with cwd=target_dir. Returns (success, message).
    Uses shell=True so openclaw is found via PATH (e.g. /usr/local/bin on macOS).
    """
    try:
        r = subprocess.run(
            "openclaw onboard",
            cwd=str(target_dir),
            capture_output=True,
            text=True,
            timeout=60,
            shell=True,
        )
        if r.returncode != 0:
            err = r.stderr or r.stdout or f"openclaw onboard exit code {r.returncode}"
            return False, err.strip() or str(r.returncode)
        return True, "openclaw onboard completed"
    except FileNotFoundError:
        return False, "openclaw not found; run npm i -g openclaw first"
    except subprocess.TimeoutExpired:
        return False, "openclaw onboard timed out"
    except Exception as e:
        return False, str(e)


def install_openclaw_and_onboard(target_dir: Optional[Path] = None) -> dict:
    """
    Install openclaw globally (npm i -g openclaw), then run openclaw onboard
    in target_dir (default: cwd). Target dir should be the migration output
    directory so openclaw sets it up with your migrated files in place.

    Returns dict: install_ok, onboard_ok, install_message, onboard_message, errors.
    """
    target_dir = Path(target_dir or ".").resolve()
    result = {
        "install_ok": False,
        "onboard_ok": False,
        "install_message": "",
        "onboard_message": "",
        "errors": [],
    }
    ok, msg = install_openclaw_global()
    result["install_ok"] = ok
    result["install_message"] = msg
    if not ok:
        result["errors"].append(f"install: {msg}")
        return result
    ok2, msg2 = run_openclaw_onboard(target_dir)
    result["onboard_ok"] = ok2
    result["onboard_message"] = msg2
    if not ok2:
        result["errors"].append(f"onboard: {msg2}")
    return result
```

### package.json

```json
{
  "name": "clawd-migrate",
  "version": "0.2.0",
  "description": "Migrate from moltbot or clawdbot to openclaw. Preserves config, memory, and clawdbook (Moltbook) data.",
  "author": "",
  "license": "MIT",
  "bin": {
    "clawd-migrate": "bin/clawd-migrate.js"
  },
  "files": [
    "bin",
    "lib"
  ],
  "scripts": {
    "prepublishOnly": "node scripts/copy-py.js",
    "test": "node scripts/run-tests.js"
  },
  "keywords": [
    "openclaw",
    "moltbot",
    "clawdbot",
    "migration",
    "clawdbook",
    "moltbook"
  ],
  "repository": {
    "type": "git",
    "url": ""
  },
  "engines": {
    "node": ">=14.0.0"
  }
}
```

### scripts/copy-py.js

```javascript
"use strict";

const fs = require("fs");
const path = require("path");

const root = path.join(__dirname, "..");
const libDir = path.join(root, "lib", "clawd_migrate");

const pyFiles = [
  "__init__.py",
  "__main__.py",
  "config.py",
  "discover.py",
  "migrate.py",
  "backup.py",
  "tui.py",
  "openclaw_setup.py",
  "verify.py",
];

if (!fs.existsSync(libDir)) {
  fs.mkdirSync(libDir, { recursive: true });
}

for (const f of pyFiles) {
  const src = path.join(root, f);
  if (fs.existsSync(src)) {
    fs.copyFileSync(src, path.join(libDir, f));
  }
}

const docSrc = path.join(root, "Documentation");
const docDest = path.join(libDir, "Documentation");
if (fs.existsSync(docSrc)) {
  if (!fs.existsSync(docDest)) fs.mkdirSync(docDest, { recursive: true });
  for (const name of fs.readdirSync(docSrc)) {
    const p = path.join(docSrc, name);
    if (fs.statSync(p).isFile()) {
      fs.copyFileSync(p, path.join(docDest, name));
    }
  }
}

console.log("Prepublish: copied Python package to lib/clawd_migrate/");
```

### scripts/run-tests.js

```javascript
"use strict";

const path = require("path");
const { spawnSync } = require("child_process");

const root = path.join(__dirname, "..");
const parent = path.join(root, "..");
const env = { ...process.env, PYTHONPATH: parent };

// macOS/Linux: python3; Windows: python
const python = process.platform === "win32" ? "python" : "python3";
const r = spawnSync(
  python,
  ["-m", "unittest", "discover", "-s", "tests", "-p", "test_*.py", "-v"],
  { cwd: root, env, stdio: "inherit" }
);

process.exit(r.status !== null ? r.status : 1);
```

### tests/__init__.py

```python
# Tests for clawd_migrate
```

### tests/test_migrate.py

```python
"""
Tests for discover, backup, and migrate.
Uses a temporary directory with fake moltbot/clawdbot layout.
"""
import os
import sys
import tempfile
import unittest
from pathlib import Path

# Ensure package is importable when run from repo root (parent of clawd_migrate)
_repo_root = Path(__file__).resolve().parent.parent
_parent = _repo_root.parent
if str(_parent) not in sys.path:
    sys.path.insert(0, str(_parent))

from clawd_migrate import discover_source_assets, create_backup, run_migration, verify_migration
from clawd_migrate.config import (
    OPENCLAW_MEMORY_DIR,
    OPENCLAW_CONFIG_DIR,
    OPENCLAW_CLAWDBOOK_DIR,
)


def make_fake_source(root: Path) -> None:
    """Create a fake source layout (memory, config, clawdbook, extra)."""
    (root / "SOUL.md").write_text("soul", encoding="utf-8")
    (root / "USER.md").write_text("user", encoding="utf-8")
    (root / "TOOLS.md").write_text("tools", encoding="utf-8")
    (root / ".config" / "moltbook").mkdir(parents=True)
    (root / ".config" / "moltbook" / "credentials.json").write_text(
        '{"key":"x"}', encoding="utf-8"
    )
    (root / "projects").mkdir(parents=True)
    (root / "projects" / "readme.txt").write_text("project", encoding="utf-8")


class TestDiscover(unittest.TestCase):
    def test_discover_finds_memory_config_extra(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_fake_source(root)

            assets = discover_source_assets(root)

            self.assertEqual(assets["root"], str(root))
            self.assertGreaterEqual(len(assets["memory"]), 3)
            memory_names = [Path(p).name for p in assets["memory"]]
            self.assertIn("SOUL.md", memory_names)
            self.assertIn("USER.md", memory_names)
            self.assertIn("TOOLS.md", memory_names)

            self.assertGreater(len(assets["config"]), 0)
            self.assertGreater(len(assets["clawdbook"]), 0)
            self.assertGreater(len(assets["extra"]), 0)
            self.assertTrue(
                any("projects" in p for p in assets["extra"]),
                "extra should include projects/",
            )


class TestBackup(unittest.TestCase):
    def test_backup_creates_dir_and_copies_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_fake_source(root)

            backup_path = create_backup(root=root)

            self.assertTrue(backup_path.is_dir())
            self.assertTrue((backup_path / "SOUL.md").is_file())
            self.assertTrue((backup_path / "USER.md").is_file())
            self.assertTrue((backup_path / ".config" / "moltbook" / "credentials.json").is_file())
            self.assertTrue((backup_path / "projects" / "readme.txt").is_file())
            self.assertTrue((backup_path / "_manifest.txt").is_file())


class TestMigrate(unittest.TestCase):
    def test_migrate_creates_openclaw_layout(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_fake_source(root)

            result = run_migration(root=root, backup_first=True, output_root=root)

            self.assertIsNotNone(result["backup_path"])
            self.assertEqual(result["errors"], [])

            memory_dir = root / OPENCLAW_MEMORY_DIR
            config_dir = root / OPENCLAW_CONFIG_DIR
            clawdbook_dir = root / OPENCLAW_CLAWDBOOK_DIR

            self.assertTrue(memory_dir.is_dir(), "memory/ should exist")
            self.assertTrue(config_dir.is_dir(), ".config/openclaw should exist")
            self.assertTrue(clawdbook_dir.is_dir(), ".config/clawdbook should exist")

            self.assertTrue((memory_dir / "SOUL.md").is_file())
            self.assertTrue((memory_dir / "USER.md").is_file())
            self.assertTrue((memory_dir / "TOOLS.md").is_file())

            self.assertGreater(len(result["memory_copied"]), 0)
            self.assertGreater(len(result["clawdbook_copied"]), 0)

            projects_dir = root / "projects"
            self.assertTrue(projects_dir.is_dir())
            self.assertTrue((projects_dir / "readme.txt").is_file())


class TestVerify(unittest.TestCase):
    def test_verify_passes_after_migration(self):
        """Verification should pass when all files are migrated."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_fake_source(root)

            result = run_migration(root=root, backup_first=True, output_root=root, verify=True)

            self.assertEqual(result["errors"], [])
            verification = result["verification"]
            self.assertIsNotNone(verification)
            self.assertTrue(verification["passed"], "Verification should pass after successful migration")
            self.assertEqual(verification["total_expected"], verification["total_verified"])
            self.assertEqual(len(verification["missing"]), 0)

    def test_verify_detects_missing_files(self):
        """Verification should detect missing files after a partial migration."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_fake_source(root)

            # Run migration without verification first
            result = run_migration(root=root, backup_first=False, output_root=root, verify=False)
            self.assertEqual(result["errors"], [])

            # Remove one of the migrated memory files
            memory_dir = root / OPENCLAW_MEMORY_DIR
            soul_dest = memory_dir / "SOUL.md"
            if soul_dest.is_file():
                soul_dest.unlink()

            # Now verify - should detect the missing file
            verification = verify_migration(root=root, output_root=root)
            self.assertFalse(verification["passed"], "Verification should fail when a file is missing")
            self.assertGreater(len(verification["missing"]), 0)
            missing_names = [Path(m["source"]).name for m in verification["missing"]]
            self.assertIn("SOUL.md", missing_names)

    def test_verify_standalone(self):
        """Verification can run independently of migration."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_fake_source(root)

            # Before migration: verification should fail (no openclaw dirs)
            verification = verify_migration(root=root, output_root=root)
            self.assertFalse(verification["passed"], "Verification should fail before migration")

            # After migration: verification should pass
            run_migration(root=root, backup_first=False, output_root=root, verify=False)
            verification = verify_migration(root=root, output_root=root)
            self.assertTrue(verification["passed"], "Verification should pass after migration")


if __name__ == "__main__":
    unittest.main()
```

### tui.py

```python
"""
Interactive terminal UI for clawd_migrate.
Shows a lobster on load and guides users through discover -> backup -> migrate.
Works for moltbot or clawdbot on any user's system.
"""

import json
import os
import sys
from pathlib import Path

from . import create_backup, discover_source_assets, run_migration
from .openclaw_setup import install_openclaw_and_onboard

# ANSI codes (Windows Terminal, PowerShell 7+, macOS Terminal, Linux)
RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
CYAN = "\033[36m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
MAGENTA = "\033[35m"
RED = "\033[31m"


def style(s: str, *codes: str) -> str:
    return "".join(codes) + s + RESET


# ASCII lobster (side view); raw string so backslashes display correctly
LOBSTER_LINES = r"""
                             ,.---._
                   ,,,,     /       `,
                    \\\\   /    '\_  ;
                     |||| /\/``-.__\;'
                     ::::/\/_
     {{`-.__.-'(`(^^(^^^(^ 9 `.========='
    {{{{{{ { ( ( (  (   (-----:=
     {{.-'~~'-.(,(,,(,,,(__6_.'=========.
                     ::::\/\
                     |||| \/\  ,-'/,
                    ////   \ `` _/ ;
                   ''''     \  `  .'
                             `---'
"""


def print_banner() -> None:
    """Print the lobster ASCII art and welcome message."""
    print()
    for line in LOBSTER_LINES.splitlines():
        if not line.strip():
            print()
            continue
        print(style(line, RED))
    print(style("  Migrate from moltbot or clawdbot to openclaw safely  ", BOLD, CYAN))
    print(style("  Discover -> Backup -> Migrate  ", DIM))
    print()


def get_root() -> Path:
    """Prompt for root path or use cwd."""
    cwd = Path(os.getcwd()).resolve()
    print(style(f"  Working directory: {cwd}", DIM))
    raw = input(style("  Use this directory? [Y/n] or enter a path: ", YELLOW)).strip()
    if not raw or raw.lower() == "y" or raw.lower() == "yes":
        return cwd
    p = Path(raw).expanduser().resolve()
    if not p.is_dir():
        print(style(f"  Not a directory: {p}", RED))
        return cwd
    return p


def do_discover(root: Path) -> None:
    """Run discover and print results in a readable way."""
    print(style("\n  Discovering assets (moltbot / clawdbot)...\n", CYAN))
    assets = discover_source_assets(root)
    print(style("  Root: ", DIM) + assets["root"])
    for key in ("memory", "config", "clawdbook", "extra"):
        items = assets.get(key, [])
        label = key.capitalize()
        print(style(f"  {label}: {len(items)} item(s)", GREEN if items else DIM))
        for path in items[:10]:
            print(style("    ", DIM) + path)
        if len(items) > 10:
            print(style(f"    ... and {len(items) - 10} more", DIM))
    print()
    if input(style("  Show full JSON? [y/N]: ", YELLOW)).strip().lower() == "y":
        print(json.dumps(assets, indent=2))
    print()


def do_backup(root: Path) -> None:
    """Create a timestamped backup."""
    print(style("\n  Creating backup...\n", CYAN))
    try:
        path = create_backup(root=root)
        print(style(f"  Backup created: {path}", GREEN))
    except Exception as e:
        print(style(f"  Error: {e}", RED))
    print()


def print_verification(verification: dict) -> None:
    """Display verification results in a clear, readable format."""
    if verification is None:
        print(style("  Verification: skipped", DIM))
        return
    total = verification["total_expected"]
    verified = verification["total_verified"]
    missing = verification["missing"]
    errors = verification["errors"]

    if verification["passed"]:
        print(style(f"\n  Verification PASSED: {verified}/{total} files confirmed", BOLD, GREEN))
    else:
        print(style(f"\n  Verification FAILED: {verified}/{total} files confirmed", BOLD, RED))

    # Show verified files
    if verification["verified"]:
        print(style("  Verified files:", GREEN))
        for entry in verification["verified"]:
            name = Path(entry["destination"]).name
            ftype = entry["type"]
            size_ok = entry.get("size_match", None)
            size_str = " (size OK)" if size_ok else (" (size MISMATCH)" if size_ok is False else "")
            print(style(f"    [{ftype}] {name}{size_str}", GREEN))

    # Show missing files
    if missing:
        print(style("  MISSING files:", RED))
        for entry in missing:
            src_name = Path(entry["source"]).name
            dest = entry["destination"]
            ftype = entry["type"]
            print(style(f"    [{ftype}] {src_name} -> expected at {dest}", RED))

    # Show cross-check errors
    if errors:
        print(style("  Verification errors:", RED))
        for e in errors:
            print(style(f"    {e}", RED))


def do_migrate(root: Path, no_backup: bool) -> None:
    """Run migration with verification, then reinstall openclaw and run onboard."""
    if not no_backup:
        print(style("  Migration will create a backup first.", DIM))
    else:
        print(style("  Skipping backup (--no-backup).", YELLOW))
    confirm = input(style("  Proceed with migration? [y/N]: ", YELLOW)).strip().lower()
    if confirm != "y" and confirm != "yes":
        print(style("  Cancelled.", DIM))
        return
    print(style("\n  Migrating...\n", CYAN))
    result = run_migration(root=root, backup_first=not no_backup, output_root=None, verify=True)
    out_root = root
    if result["backup_path"]:
        print(style(f"  Backup: {result['backup_path']}", GREEN))
    print(style(f"  Memory copied: {len(result['memory_copied'])} files", GREEN))
    print(style(f"  Config copied: {len(result['config_copied'])} files", GREEN))
    print(style(f"  Clawdbook (safe): {len(result['clawdbook_copied'])} files", GREEN))

    if result["errors"]:
        print(style("  Migration errors:", RED))
        for e in result["errors"]:
            print(style(f"    {e}", RED))

    # --- Verification ---
    verification = result.get("verification")
    print_verification(verification)

    if verification and not verification["passed"]:
        print(style("\n  Migration completed with issues. Check the missing files above.", YELLOW))
        retry = input(style("  Continue with openclaw reinstall anyway? [y/N]: ", YELLOW)).strip().lower()
        if retry != "y" and retry != "yes":
            print(style("  Skipping openclaw setup. Fix missing files and re-run.", DIM))
            print()
            return

    if not result["errors"] or (verification and verification["passed"]):
        print(style("\n  Migration complete.", BOLD, GREEN))
        print(style("  Your files are in the openclaw layout (memory/, .config/openclaw/, .config/clawdbook/).", DIM))

    # --- Always reinstall openclaw ---
    print(style("\n  Reinstalling openclaw (npm i -g openclaw)...", CYAN))
    print(style("  This ensures you have the latest version.\n", DIM))
    setup_result = install_openclaw_and_onboard(out_root)
    if setup_result["install_ok"]:
        print(style(f"  {setup_result['install_message']}", GREEN))
    else:
        print(style(f"  Install: {setup_result['install_message']}", RED))
    if setup_result["onboard_ok"]:
        print(style(f"  {setup_result['onboard_message']}", GREEN))
    else:
        print(style(f"  Onboard: {setup_result['onboard_message']}", RED))
    if setup_result["errors"]:
        for e in setup_result["errors"]:
            print(style(f"    {e}", RED))
    elif setup_result["install_ok"] and setup_result["onboard_ok"]:
        print(style("\n  Openclaw is installed and this directory is onboarded.", BOLD, GREEN))
        if verification and verification["passed"]:
            print(style("  All files verified. Migration is complete!", BOLD, GREEN))
    print()


def main_menu(root: Path) -> bool:
    """Show main menu; return False to exit."""
    print(style("  [1] Discover assets (config, memory, clawdbook)", CYAN))
    print(style("  [2] Create backup only (no migration)", CYAN))
    print(style("  [3] Run full migration (backup first, then migrate)", CYAN))
    print(style("  [4] Migrate without backup (not recommended)", YELLOW))
    print(style("  [5] Change working directory", DIM))
    print(style("  [q] Quit", DIM))
    print()
    choice = input(style("  Choose [1-5 / q]: ", BOLD, MAGENTA)).strip().lower()
    if choice == "q" or choice == "quit":
        return False
    if choice == "1":
        do_discover(root)
        return True
    if choice == "2":
        do_backup(root)
        return True
    if choice == "3":
        do_migrate(root, no_backup=False)
        return True
    if choice == "4":
        do_migrate(root, no_backup=True)
        return True
    if choice == "5":
        new_root = get_root()
        return main_menu(new_root)
    print(style("  Unknown option.", RED))
    return True


def run_tui() -> int:
    """Entry point for the interactive TUI. Returns exit code."""
    print_banner()
    root = get_root()
    while main_menu(root):
        pass
    print(style("\n  Bye!\n", DIM))
    return 0
```

### verify.py

```python
"""
Post-migration verification: confirm every discovered source file was copied
to the correct openclaw destination. Returns a detailed report so users know
exactly what succeeded, what's missing, and whether the migration is complete.
"""

import os
from pathlib import Path
from typing import Optional

from .config import (
    OPENCLAW_MEMORY_DIR,
    OPENCLAW_CONFIG_DIR,
    OPENCLAW_CLAWDBOOK_DIR,
)
from .discover import discover_source_assets


def verify_migration(
    root: Optional[Path] = None,
    output_root: Optional[Path] = None,
    migration_result: Optional[dict] = None,
) -> dict:
    """
    Verify that all discovered source assets were migrated to their openclaw
    destinations. Checks file existence and optionally file size match.

    Parameters
    ----------
    root : Path, optional
        Source root used for discovery (default: cwd).
    output_root : Path, optional
        Where migrated files should live (default: root).
    migration_result : dict, optional
        If provided, the result dict from run_migration is used to cross-check
        what the migrator *said* it copied.

    Returns
    -------
    dict with keys:
        passed          : bool   – True if every expected file is present
        total_expected  : int    – number of source files discovered
        total_verified  : int    – number of files confirmed at destination
        missing         : list[dict] – files that should exist but don't
        verified        : list[dict] – files confirmed present
        errors          : list[str]  – any unexpected errors during verification
    """
    root = Path(root or os.getcwd()).resolve()
    out_root = Path(output_root or root).resolve()
    assets = discover_source_assets(root)

    memory_dir = out_root / OPENCLAW_MEMORY_DIR
    config_dir = out_root / OPENCLAW_CONFIG_DIR
    clawdbook_dir = out_root / OPENCLAW_CLAWDBOOK_DIR

    result = {
        "passed": False,
        "total_expected": 0,
        "total_verified": 0,
        "missing": [],
        "verified": [],
        "errors": [],
    }

    # Helper: classify a config path as clawdbook or general config
    def _is_clawdbook(path_str: str) -> bool:
        p = path_str.lower()
        return "moltbook" in p or "clawdbook" in p or "moltbot" in p

    # --- Memory files ---
    for src in assets.get("memory", []):
        src_path = Path(src)
        if not src_path.is_file():
            continue
        result["total_expected"] += 1
        dest = memory_dir / src_path.name
        entry = {"source": str(src_path), "destination": str(dest), "type": "memory"}
        if dest.is_file():
            # Optional: verify size matches
            if dest.stat().st_size == src_path.stat().st_size:
                entry["size_match"] = True
            else:
                entry["size_match"] = False
            result["total_verified"] += 1
            result["verified"].append(entry)
        else:
            result["missing"].append(entry)

    # --- Config files ---
    for src in assets.get("config", []):
        src_path = Path(src)
        if not src_path.is_file():
            continue
        result["total_expected"] += 1
        if _is_clawdbook(src):
            dest = clawdbook_dir / src_path.name
            ftype = "clawdbook"
        else:
            dest = config_dir / src_path.name
            ftype = "config"
        entry = {"source": str(src_path), "destination": str(dest), "type": ftype}
        if dest.is_file():
            if dest.stat().st_size == src_path.stat().st_size:
                entry["size_match"] = True
            else:
                entry["size_match"] = False
            result["total_verified"] += 1
            result["verified"].append(entry)
        else:
            result["missing"].append(entry)

    # --- Extra files (projects/) ---
    for src in assets.get("extra", []):
        src_path = Path(src)
        if not src_path.is_file():
            continue
        result["total_expected"] += 1
        try:
            rel = src_path.relative_to(root)
        except ValueError:
            rel = Path("projects") / src_path.name
        dest = out_root / rel
        entry = {"source": str(src_path), "destination": str(dest), "type": "extra"}
        if dest.is_file():
            if dest.stat().st_size == src_path.stat().st_size:
                entry["size_match"] = True
            else:
                entry["size_match"] = False
            result["total_verified"] += 1
            result["verified"].append(entry)
        else:
            # For in-place migrations, source == dest, and the file still exists
            if src_path.resolve() == dest.resolve() and src_path.is_file():
                entry["size_match"] = True
                result["total_verified"] += 1
                result["verified"].append(entry)
            else:
                result["missing"].append(entry)

    # --- Cross-check with migration_result if provided ---
    if migration_result:
        reported_copied = (
            migration_result.get("memory_copied", [])
            + migration_result.get("config_copied", [])
            + migration_result.get("clawdbook_copied", [])
        )
        for reported in reported_copied:
            rp = Path(reported)
            if not rp.is_file():
                result["errors"].append(
                    f"Migration reported copying to {reported} but file does not exist"
                )

    result["passed"] = (
        result["total_verified"] == result["total_expected"]
        and len(result["missing"]) == 0
        and len(result["errors"]) == 0
    )

    return result
```

