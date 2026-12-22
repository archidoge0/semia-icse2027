---
name: handsfree-windows-control
description: "Guide skill for controlling native Windows apps (UIA) and web browsers (Playwright) via the handsfree-windows CLI. Use when you need to automate or test desktop applications or websites on a Windows machine: launching apps from Start menu, discovering UI controls without guessing, clicking/typing in native apps, opening/snapshotting/clicking in browsers, recording and replaying YAML macros that mix desktop and web steps. REQUIRES handsfree-windows CLI (auto-installed on first use via setup.py)."
---

# Handsfree Windows Control

A guide skill for automating native Windows apps (UIA) and web browsers (Playwright)
via the `handsfree-windows` CLI.

## First use: auto-setup

On first use, run setup before issuing any other commands:

```powershell
python scripts/setup.py
```

This will:
1. Clone `handsfree-windows` from GitHub into `~/.handsfree-windows/cli/` (public repo, read-only)
2. Install it via `pip install -e` (standard pip editable install)
3. Install Playwright + Chromium browser binaries (~200 MB one-time download from cdn.playwright.dev)
4. Run `check_setup.py` to verify everything is working

To skip browser installation (browser-* commands will not work):
```powershell
python scripts/setup.py --no-browser
```

To install to a custom directory:
```powershell
python scripts/setup.py --install-dir "C:\your\preferred\path"
```

Already installed? Verify anytime:
```powershell
python scripts/check_setup.py
```

### What is written to disk (transparent)
- CLI source code: `~/.handsfree-windows/cli/` (or --install-dir)
- pip editable link: standard site-packages egg-link (pip managed)
- Browser persistent profiles: `~/.handsfree-windows/browser-profiles/<engine>/`
  Contains cookies and login sessions. Delete to reset browser auth.
- Browser session state: `~/.handsfree-windows/browser-state.json` (last visited URL)
- Playwright browser binaries: `~\AppData\Local\ms-playwright\` (~800 MB, Windows)

To fully remove everything:
```powershell
pip uninstall handsfree-windows -y
Remove-Item -Recurse -Force "$env:USERPROFILE\.handsfree-windows"
```

---

## Core rules
- Do not guess UI controls. Run `hf tree` or `hf inspect` first, then act on what is actually there.
- Do not type credentials. Navigate to login screens; let the human complete auth.
- Prefer UIA selectors (name + control_type) over raw coordinates.
- Use `drag-canvas` only for canvas/ink surfaces (Paint, drawing apps, etc.).
- For destructive actions (delete, submit, send), ask the human for confirmation first.

---

## Workflow: Desktop app (UIA)

```powershell
# Launch any installed app
hf start --app "Outlook"

# Find the window
hf list-windows --json

# Discover controls (no guessing)
hf tree --title-regex "Outlook" --depth 10 --max-nodes 30000

# Act on what was found
hf click --title "Outlook" --name "New mail" --control-type "Button"

# Inspect element under cursor
hf inspect --json
```

## Workflow: Browser (Playwright)

```powershell
# Open URL - login sessions saved in profile automatically
hf browser-open --url "https://example.com"

# Inspect page before acting
hf browser-snapshot --fmt text

# Act
hf browser-click --text "Sign in"
hf browser-type --selector "#email" --text "user@example.com"

# Verify
hf browser-screenshot --out result.png
```

## Mixed macro (desktop + web in one YAML)

```yaml
- action: start
  args:
    app: "My Desktop App"

- action: browser-open
  args:
    url: "https://app.example.com"
    headless: false

- action: browser-click
  args:
    text: "Get Started"

- action: sleep
  args:
    seconds: 1
```

Run with: `hf run macro.yaml`

---

## References
- Full command reference + selector schema: references/api_reference.md

## [Additional Markdown]

### references/api_reference.md

# handsfree-windows CLI reference

Invoke via: `hf ...` or `python -m handsfree_windows.cli ...`

---

## Desktop (UIA) commands

### Window management
- `list-windows [--json] [--title-regex <regex>]`
- `focus --title <exact> | --title-regex <regex> | --handle <int>`

### Discovery (no guessing)
- `tree --title/--title-regex ... --depth <n> --max-nodes <n>` (JSON)
- `list-controls --title/--title-regex ... --depth <n>` (table)
- `inspect --json` (hover element, prints selector v2)
- `resolve --selector-file <file.json> [--title-regex ...]`

### Actions
- `click --title/... --name <exact> --control-type <type>`
- `click --title/... --name-regex <regex> --control-type <type>`
- `type --title/... --text <text> [--enter]`

### Launch / navigation
- `start --app "<Start search text>"`
- `open-path --path "C:\\..." [--direct false]`

### Mouse primitives
- `click-at --title/... --x <int> --y <int>`
- `drag --title/... --start-x ... --start-y ... --end-x ... --end-y ...`
- `drag-screen --start-x ... --start-y ... --end-x ... --end-y ... [--backend pywinauto|sendinput]`
- `drag-canvas --title/... [--x1 0.15] [--y1 0.20] [--x2 0.65] [--y2 0.55] [--backend sendinput]`

### Macros
- `record --out <macro.yaml> [--window-title-regex <regex>]`
- `run <macro.yaml>`

---

## Browser (Playwright) commands

Persistent profile: `~/.handsfree-windows/browser-profiles/<engine>/`
State file: `~/.handsfree-windows/browser-state.json`

### Session management
- `browser-open --url <url> [--browser chromium|firefox|webkit] [--headless]`
- `browser-navigate --url <url>`

### Inspection
- `browser-snapshot [--fmt aria|text]`
- `browser-links`
- `browser-eval --js "<javascript expression>"`

### Actions
- `browser-click [--selector <css>] [--text <visible text>] [--exact]`
- `browser-type --selector <css> --text <text> [--no-clear]`

### Output
- `browser-screenshot --out <file.png> [--full-page]`

---

## UIA Selector schema (v2)

```json
{
  "window": {"title": "...", "handle": 123, "pid": 999},
  "targets": [
    {"auto_id": "...", "control_type": "Button"},
    {"name": "OK", "control_type": "Button"},
    {"path": [{"control_type": "Pane", "name": "...", "index": 2}]}
  ]
}
```

Resolution strategy: try `targets[]` in order until one resolves.

---

## Macro YAML reference

Supported action types:
- `focus` - focus a window
- `start` - launch via Start menu
- `click` - UIA click
- `type` - UIA type
- `sleep` - pause
- `browser-open` - open URL in Playwright
- `browser-navigate` - navigate to URL
- `browser-click` - web click
- `browser-type` - web type
- `browser-eval` - evaluate JS

Example mixed macro:
```yaml
- action: start
  args:
    app: "Notepad"

- action: focus
  args:
    title_regex: "Notepad"

- action: type
  args:
    control: "Edit"
    text: "Hello from handsfree-windows!"

- action: browser-open
  args:
    url: "https://example.com"
    headless: false

- action: browser-click
  args:
    text: "More information..."

- action: sleep
  args:
    seconds: 1
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lijinlar",
  "slug": "handsfree-windows-control",
  "displayName": "Handsfree Windows Control",
  "latest": {
    "version": "1.3.0",
    "publishedAt": 1771611901393,
    "commit": "https://github.com/openclaw/skills/commit/e7a7a3b2cffbdecc1330c449fdb73807b495d86b"
  },
  "history": []
}
```

### scripts/check_setup.py

```python
"""check_setup.py - Validate handsfree-windows environment.

Checks all prerequisites WITHOUT installing anything.
Run this before using any handsfree-windows commands.

Usage:
    python scripts/check_setup.py
"""

from __future__ import annotations

import importlib.util
import shutil
import subprocess
import sys
from pathlib import Path


def ok(msg: str) -> None:
    print(f"  [OK] {msg}")


def fail(msg: str, fix: str = "") -> None:
    print(f"  [MISSING] {msg}")
    if fix:
        print(f"         Fix: {fix}")


def warn(msg: str) -> None:
    print(f"  [WARN] {msg}")


def check_python() -> bool:
    v = sys.version_info
    if v >= (3, 10):
        ok(f"Python {v.major}.{v.minor}.{v.micro}")
        return True
    fail(f"Python {v.major}.{v.minor} (need 3.10+)", "Upgrade Python to 3.10 or newer")
    return False


def check_package(import_name: str, pip_name: str) -> bool:
    spec = importlib.util.find_spec(import_name)
    if spec is not None:
        ok(f"{import_name} installed")
        return True
    fail(f"{import_name} not found", f"pip install {pip_name}")
    return False


def check_hf_cli() -> bool:
    """Check if the handsfree-windows CLI is importable."""
    spec = importlib.util.find_spec("handsfree_windows")
    if spec is not None:
        ok("handsfree_windows package found")
        return True
    fail(
        "handsfree_windows package not found",
        "git clone git@github.com:lijinlar/handsfree-windows.git && pip install -e handsfree-windows",
    )
    return False


def check_playwright_browsers() -> None:
    """Check if Playwright browser binaries are downloaded (optional)."""
    try:
        result = subprocess.run(
            [sys.executable, "-m", "playwright", "install", "--dry-run"],
            capture_output=True,
            text=True,
            timeout=15,
        )
        # If chromium is installed, playwright won't print a download prompt
        # This is a best-effort check.
        ok("Playwright accessible via python -m playwright")
    except FileNotFoundError:
        fail("playwright CLI not found", "pip install playwright")
        return

    # Check known binary paths (Windows)
    ms_pw = Path.home() / "AppData" / "Local" / "ms-playwright"
    if ms_pw.exists():
        engines = [d.name for d in ms_pw.iterdir() if d.is_dir()]
        ok(f"Playwright browser binaries at {ms_pw}: {engines}")
    else:
        warn(
            "Playwright browser binaries not found (browser commands will fail). "
            "Run: python -m playwright install chromium"
        )


def check_state_paths() -> None:
    """Report on all persistent state paths used by this skill."""
    base = Path.home() / ".handsfree-windows"
    print()
    print("  Persistent state paths:")
    profile_dir = base / "browser-profiles"
    state_file = base / "browser-state.json"

    if profile_dir.exists():
        engines = [d.name for d in profile_dir.iterdir() if d.is_dir()]
        print(f"    Browser profiles : {profile_dir} ({engines})")
    else:
        print(f"    Browser profiles : {profile_dir} (not yet created)")

    if state_file.exists():
        print(f"    Browser state    : {state_file} (exists)")
    else:
        print(f"    Browser state    : {state_file} (not yet created)")

    ms_pw = Path.home() / "AppData" / "Local" / "ms-playwright"
    if ms_pw.exists():
        size_mb = sum(f.stat().st_size for f in ms_pw.rglob("*") if f.is_file()) // (1024 * 1024)
        print(f"    Playwright bins  : {ms_pw} (~{size_mb} MB)")
    else:
        print(f"    Playwright bins  : {ms_pw} (not installed)")


def main() -> int:
    print("handsfree-windows environment check")
    print("=" * 40)

    all_ok = True

    print()
    print("[1] Python version")
    all_ok &= check_python()

    print()
    print("[2] Core CLI")
    all_ok &= check_hf_cli()

    print()
    print("[3] Core Python dependencies")
    for imp, pip in [
        ("pywinauto", "pywinauto"),
        ("typer", "typer"),
        ("rich", "rich"),
        ("yaml", "pyyaml"),
        ("pyperclip", "pyperclip"),
    ]:
        all_ok &= check_package(imp, pip)

    print()
    print("[4] Browser automation (optional - needed for browser-* commands)")
    check_package("playwright", "playwright")
    check_playwright_browsers()

    check_state_paths()

    print()
    print("=" * 40)
    if all_ok:
        print("Core setup looks good. Browser commands require Playwright (see [4]).")
        return 0
    else:
        print("Some prerequisites are missing. See fixes above.")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/setup.py

```python
"""setup.py - One-shot installer for handsfree-windows.

This script is run automatically by the agent on first use of the skill.
It installs the handsfree-windows CLI and (optionally) Playwright browsers.

It is safe to run multiple times (idempotent).

Usage:
    python scripts/setup.py [--no-browser] [--install-dir <path>]

Flags:
    --no-browser     Skip Playwright browser download (~200 MB)
    --install-dir    Where to clone the repo (default: ~/.handsfree-windows/cli)

What this script does (transparent):
    1. Clones https://github.com/lijinlar/handsfree-windows.git
       into --install-dir (default: ~/.handsfree-windows/cli/)
    2. Runs: pip install -e <install-dir>
    3. (Unless --no-browser) runs: python -m playwright install chromium
    4. Runs check_setup.py to verify the result

Data written to disk:
    - Source code    : <install-dir>  (default ~/.handsfree-windows/cli)
    - pip editable   : site-packages/handsfree-windows.egg-link (standard pip)
    - Browser bins   : ~/.handsfree-windows/browser-profiles/ (only if browser installed)
    - Playwright bins: platform default (~AppData/Local/ms-playwright on Windows, ~800 MB)

Nothing is sent over the network except:
    - git clone from github.com/lijinlar/handsfree-windows (public repo, read-only)
    - pip dependencies from pypi.org
    - Playwright browser binaries from cdn.playwright.dev (only if --no-browser is NOT set)
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

REPO_URL = "https://github.com/lijinlar/handsfree-windows.git"
DEFAULT_INSTALL_DIR = Path.home() / ".handsfree-windows" / "cli"


def run(cmd: list[str], cwd: Path | None = None, desc: str = "") -> int:
    print(f"\n>>> {desc or ' '.join(cmd)}")
    result = subprocess.run(cmd, cwd=str(cwd) if cwd else None)
    if result.returncode != 0:
        print(f"[ERROR] Command failed (exit {result.returncode}): {' '.join(cmd)}")
    return result.returncode


def is_installed() -> bool:
    """Check if handsfree_windows package is importable."""
    import importlib.util

    return importlib.util.find_spec("handsfree_windows") is not None


def clone_or_pull(install_dir: Path) -> bool:
    if (install_dir / ".git").exists():
        print(f"\n[INFO] Repo already exists at {install_dir}. Pulling latest...")
        rc = run(["git", "pull", "--ff-only"], cwd=install_dir, desc="git pull")
    else:
        print(f"\n[INFO] Cloning handsfree-windows into {install_dir} ...")
        install_dir.parent.mkdir(parents=True, exist_ok=True)
        rc = run(
            ["git", "clone", REPO_URL, str(install_dir)],
            desc=f"git clone {REPO_URL}",
        )
    return rc == 0


def pip_install(install_dir: Path) -> bool:
    print(f"\n[INFO] Installing handsfree-windows (editable) from {install_dir} ...")
    rc = run(
        [sys.executable, "-m", "pip", "install", "-e", str(install_dir)],
        desc="pip install -e",
    )
    return rc == 0


def install_playwright_chromium() -> bool:
    print("\n[INFO] Installing Playwright + Chromium browser (~200 MB download, one-time) ...")
    # Ensure playwright Python package is installed first
    rc = run(
        [sys.executable, "-m", "pip", "install", "playwright"],
        desc="pip install playwright",
    )
    if rc != 0:
        return False
    rc = run(
        [sys.executable, "-m", "playwright", "install", "chromium"],
        desc="playwright install chromium",
    )
    return rc == 0


def run_check(script_dir: Path) -> None:
    check = script_dir / "check_setup.py"
    if check.exists():
        print("\n[INFO] Running environment check ...")
        subprocess.run([sys.executable, str(check)])
    else:
        print("\n[WARN] check_setup.py not found, skipping verification.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Install handsfree-windows CLI")
    parser.add_argument(
        "--no-browser",
        action="store_true",
        help="Skip Playwright browser download (~200 MB). Browser commands will not work.",
    )
    parser.add_argument(
        "--install-dir",
        type=Path,
        default=DEFAULT_INSTALL_DIR,
        help=f"Where to clone the repo (default: {DEFAULT_INSTALL_DIR})",
    )
    args = parser.parse_args()

    install_dir: Path = args.install_dir.expanduser().resolve()

    print("=" * 50)
    print("handsfree-windows setup")
    print("=" * 50)
    print(f"Install dir : {install_dir}")
    print(f"Browser     : {'skipped (--no-browser)' if args.no_browser else 'chromium (~200 MB download)'}")
    print()

    # Step 1: Clone or update repo
    if not clone_or_pull(install_dir):
        print("\n[ERROR] Failed to clone/pull repo. Check git is installed and you have internet access.")
        return 1

    # Step 2: pip install -e
    if not pip_install(install_dir):
        print("\n[ERROR] pip install failed.")
        return 1

    # Step 3: Playwright (optional)
    if not args.no_browser:
        if not install_playwright_chromium():
            print(
                "\n[WARN] Playwright browser install failed. "
                "Browser commands will not work. "
                "Retry manually: python -m playwright install chromium"
            )
    else:
        print(
            "\n[SKIP] Browser install skipped. "
            "Run later with: python -m playwright install chromium"
        )

    # Step 4: Verify
    script_dir = Path(__file__).parent
    run_check(script_dir)

    print("\n[DONE] handsfree-windows is ready.")
    print(f"  CLI source  : {install_dir}")
    print("  Run 'hf --help' to see all commands.")
    if args.no_browser:
        print("  Browser commands require: python -m playwright install chromium")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

