# GitMap Skill

Version control for ArcGIS web maps — exposed as native OpenClaw tools.

## Overview

GitMap provides Git-like version control for ArcGIS Online and Enterprise Portal web maps. This skill wraps the `gitmap` CLI as thin subprocess calls, exposing branch, commit, diff, push/pull, and map discovery as callable tools.

**8 tools** | Thin CLI wrapper | No local database | Requires: `gitmap-core` Python package

---

## Prerequisites

### Install GitMap Core

```bash
pip install gitmap-core
```

### Configure Credentials

Set the following environment variables:

```bash
export PORTAL_URL="https://your-org.maps.arcgis.com"
export ARCGIS_USERNAME="your_username"
export ARCGIS_PASSWORD="your_password"
```

**Security Note:** Prefer using scoped API tokens over plaintext passwords when possible.

---

## Required environment variables

- **PORTAL_URL**: Your ArcGIS Portal or AGOL URL (e.g., `https://myorg.maps.arcgis.com`)
- **ARCGIS_USERNAME**: Portal username
- **ARCGIS_PASSWORD**: Portal password (prefer scoped API tokens over plaintext passwords)

---

## Tools

### Discovery & Status

- `gitmap_list` — List available web maps from Portal (with optional filters)
- `gitmap_status` — Show working tree status for a local GitMap repo
- `gitmap_log` — View commit history for a repo

### Versioning

- `gitmap_commit` — Commit current map state with a message
- `gitmap_branch` — List or create branches in a repo
- `gitmap_diff` — Show changes between commits or branches

### Portal Sync

- `gitmap_push` — Push committed changes to ArcGIS Portal
- `gitmap_pull` — Pull latest map from ArcGIS Portal

---

## Tool Reference

### `gitmap_list`

Discover web maps in Portal.

```python
gitmap_list(
    query=None,        # Search query (e.g., "title:MyMap")
    owner=None,        # Filter by owner username
    tag=None,          # Filter by tag
    max_results=50,    # Max results to return
    portal_url=None,   # Portal URL (or use PORTAL_URL env var)
    username=None,     # Portal username (or ARCGIS_USERNAME env var)
    password=None,     # Portal password (or ARCGIS_PASSWORD env var)
    cwd=None,          # Working directory (default: home)
)
```

### `gitmap_status`

Show repo status.

```python
gitmap_status(
    cwd,               # Path to GitMap repository (required)
)
```

### `gitmap_commit`

Commit current changes.

```python
gitmap_commit(
    message,           # Commit message (required)
    cwd,               # Path to GitMap repository (required)
    author=None,       # Override commit author
)
```

### `gitmap_branch`

List or create branches.

```python
gitmap_branch(
    cwd,               # Path to GitMap repository (required)
    name=None,         # Branch name to create (omit to list)
    delete=False,      # Delete the named branch
)
```

### `gitmap_diff`

Show changes between versions.

```python
gitmap_diff(
    cwd,               # Path to GitMap repository (required)
    branch=None,       # Compare with this branch
    commit=None,       # Compare with this commit hash
)
```

### `gitmap_push`

Push changes to Portal.

```python
gitmap_push(
    cwd,               # Path to GitMap repository (required)
    branch=None,       # Branch to push (default: current)
    portal_url=None,   # Portal URL
    username=None,     # Portal username
    password=None,     # Portal password
)
```

### `gitmap_pull`

Pull changes from Portal.

```python
gitmap_pull(
    cwd,               # Path to GitMap repository (required)
    branch=None,       # Branch to pull (default: current)
    portal_url=None,   # Portal URL
    username=None,     # Portal username
    password=None,     # Portal password
)
```

### `gitmap_log`

View commit history.

```python
gitmap_log(
    cwd,               # Path to GitMap repository (required)
    branch=None,       # Branch to show log for
    limit=None,        # Max commits to show
)
```

---

## Usage Examples

### Discover Maps and Clone

```python
# Find maps owned by a user
gitmap_list(owner="john.doe", max_results=20)
# → returns table of maps with item IDs

# Then clone manually:
# cd ~/maps && gitmap clone <item_id>
```

### Typical Edit → Commit → Push Loop

```python
# Check what changed
gitmap_status(cwd="~/maps/MyWebMap")

# Commit changes
gitmap_commit(message="Updated layer symbology", cwd="~/maps/MyWebMap")

# Push to Portal
gitmap_push(cwd="~/maps/MyWebMap")
```

### Feature Branch Workflow

```python
# List branches
gitmap_branch(cwd="~/maps/MyWebMap")

# Create a feature branch
gitmap_branch(name="feature/new-basemap", cwd="~/maps/MyWebMap")

# After editing, commit and push feature branch
gitmap_commit(message="Added satellite basemap", cwd="~/maps/MyWebMap")
gitmap_push(cwd="~/maps/MyWebMap", branch="feature/new-basemap")
```

### Review History

```python
# Recent commits
gitmap_log(cwd="~/maps/MyWebMap", limit=10)

# What changed since main?
gitmap_diff(cwd="~/maps/MyWebMap", branch="main")
```

---

## Server

HTTP server at `localhost:7400` (when running):

```bash
python server.py
```

Endpoints:
- `POST /tools/{tool_name}` — Call a tool with JSON body
- `GET /health` — Health check

---

## Installation

**Install command:**

```bash
pip install gitmap-core
```

The skill uses the `gitmap_core` Python package directly for API access.

---

## Notes & Known Limitations

- **Working directory is required** for most commands — GitMap repos are directory-based like Git.
- **Portal credentials** can be passed per-call or via environment variables (PORTAL_URL, ARCGIS_USERNAME, ARCGIS_PASSWORD).
- **`gitmap list`** doesn't require a local repo — it queries Portal directly.
- **Output is raw CLI text** — parsed lightly for structured responses where possible.
 NOT implement `clone`, `init`,- This skill does `merge`, `checkout`, `l`, or `setupsm`, `context-repos` — call the CLI directly for those.

---

## Related

- GitMap Project: https://github.com/14-TR/gitmap

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "14-tr",
  "slug": "gitmap",
  "displayName": "Git-Map",
  "latest": {
    "version": "0.1.3",
    "publishedAt": 1771460170114,
    "commit": "https://github.com/openclaw/skills/commit/eecf8bf4e9a63c0aa97377041cf710393bf2ec86"
  },
  "history": [
    {
      "version": "0.1.2",
      "publishedAt": 1771460044092,
      "commit": "https://github.com/openclaw/skills/commit/56195cc3edef8671c3210ea95f0b8cc9e576a3c8"
    }
  ]
}
```

### server.py

```python
#!/usr/bin/env python3
"""
GitMap Skill Server

Exposes GitMap CLI commands as HTTP tool endpoints for OpenClaw.
Run with: python3 server.py
Access at: http://localhost:7400

Endpoints:
    GET  /health              — Health check
    GET  /tools               — List available tools
    POST /tools/{tool_name}   — Call a tool with JSON body
"""

from __future__ import annotations

import json
import sys
import urllib.parse
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

# ---- Startup Check -------------------------------------------------------------------
try:
    import gitmap_core
except ImportError:
    print("ERROR: gitmap-core not installed. Run: pip install gitmap-core")
    sys.exit(1)

# Add skill dir to path for sibling imports
sys.path.insert(0, str(Path(__file__).parent))

import tools as gitmap_tools

PORT = 7400

# ---- Tool registry -------------------------------------------------------------------

TOOL_REGISTRY = {
    "gitmap_list": {
        "fn": gitmap_tools.gitmap_list,
        "description": "List available web maps from Portal or ArcGIS Online",
        "params": {
            "query": "Search query (e.g., 'title:MyMap')",
            "owner": "Filter by owner username",
            "tag": "Filter by tag",
            "max_results": "Max results (default 50)",
            "portal_url": "Portal URL",
            "username": "Portal username",
            "password": "Portal password",
            "cwd": "Working directory (optional)",
        },
    },
    "gitmap_status": {
        "fn": gitmap_tools.gitmap_status,
        "description": "Show working tree status for a GitMap repo",
        "params": {
            "cwd": "Path to GitMap repository (required)",
        },
    },
    "gitmap_commit": {
        "fn": gitmap_tools.gitmap_commit,
        "description": "Commit current map state",
        "params": {
            "message": "Commit message (required)",
            "cwd": "Path to GitMap repository (required)",
            "author": "Override commit author (optional)",
        },
    },
    "gitmap_branch": {
        "fn": gitmap_tools.gitmap_branch,
        "description": "List or create branches in a repo",
        "params": {
            "cwd": "Path to GitMap repository (required)",
            "name": "Branch name to create (omit to list)",
            "delete": "If true, delete the named branch",
        },
    },
    "gitmap_diff": {
        "fn": gitmap_tools.gitmap_diff,
        "description": "Show changes between working tree and a branch or commit",
        "params": {
            "cwd": "Path to GitMap repository (required)",
            "branch": "Compare with this branch",
            "commit": "Compare with this commit hash",
        },
    },
    "gitmap_push": {
        "fn": gitmap_tools.gitmap_push,
        "description": "Push committed changes to ArcGIS Portal",
        "params": {
            "cwd": "Path to GitMap repository (required)",
            "branch": "Branch to push (default: current)",
            "portal_url": "Portal URL override",
            "username": "Portal username override",
            "password": "Portal password override",
        },
    },
    "gitmap_pull": {
        "fn": gitmap_tools.gitmap_pull,
        "description": "Pull latest map from ArcGIS Portal",
        "params": {
            "cwd": "Path to GitMap repository (required)",
            "branch": "Branch to pull (default: current)",
            "portal_url": "Portal URL override",
            "username": "Portal username override",
            "password": "Portal password override",
        },
    },
    "gitmap_log": {
        "fn": gitmap_tools.gitmap_log,
        "description": "View commit history for a repo",
        "params": {
            "cwd": "Path to GitMap repository (required)",
            "branch": "Branch to show log for",
            "limit": "Max commits to show",
        },
    },
}


# ---- HTTP Handler --------------------------------------------------------------------

class GitMapHandler(BaseHTTPRequestHandler):
    """Handle tool call requests."""

    def send_json(self, data: dict, status: int = 200) -> None:
        """Send a JSON response."""
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()
        self.wfile.write(body)

    def read_body(self) -> dict:
        """Read and parse the JSON request body."""
        length = int(self.headers.get("Content-Length", 0))
        if length:
            raw = self.rfile.read(length)
            try:
                return json.loads(raw.decode())
            except json.JSONDecodeError:
                return {}
        return {}

    def do_OPTIONS(self) -> None:
        """Handle CORS preflight."""
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_GET(self) -> None:
        """Handle GET requests."""
        path = urllib.parse.urlparse(self.path).path.rstrip("/")

        if path == "/health":
            self.send_json({"ok": True, "service": "gitmap-skill", "port": PORT})

        elif path == "/tools":
            tool_list = [
                {
                    "name": name,
                    "description": info["description"],
                    "params": info["params"],
                }
                for name, info in TOOL_REGISTRY.items()
            ]
            self.send_json({"tools": tool_list, "count": len(tool_list)})

        else:
            self.send_json({"error": f"Not found: {path}"}, 404)

    def do_POST(self) -> None:
        """Handle POST tool calls: POST /tools/{tool_name}"""
        path = urllib.parse.urlparse(self.path).path.rstrip("/")

        if not path.startswith("/tools/"):
            self.send_json({"error": "Not found"}, 404)
            return

        tool_name = path[len("/tools/"):]

        if tool_name not in TOOL_REGISTRY:
            self.send_json(
                {
                    "error": f"Unknown tool: {tool_name}",
                    "available": list(TOOL_REGISTRY.keys()),
                },
                404,
            )
            return

        params = self.read_body()
        tool_fn = TOOL_REGISTRY[tool_name]["fn"]

        try:
            result = tool_fn(**params)
            self.send_json(result)
        except TypeError as type_error:
            self.send_json(
                {
                    "ok": False,
                    "error": f"Invalid parameters: {type_error}",
                    "params": TOOL_REGISTRY[tool_name]["params"],
                },
                400,
            )
        except Exception as general_error:
            self.send_json(
                {
                    "ok": False,
                    "error": f"Tool error: {general_error}",
                },
                500,
            )

    def log_message(self, fmt: str, *args) -> None:  # noqa: D102
        """Custom log prefix."""
        print(f"[GitMap] {args[0]}")


# ---- Entry Point ---------------------------------------------------------------------

def run_server() -> None:
    """Start the GitMap skill HTTP server."""
    server = HTTPServer(("localhost", PORT), GitMapHandler)
    print(f"🗺️  GitMap skill server running at http://localhost:{PORT}")
    print()
    print(f"   Health:  http://localhost:{PORT}/health")
    print(f"   Tools:   http://localhost:{PORT}/tools")
    print(f"   Call:    POST http://localhost:{PORT}/tools/gitmap_status")
    print()
    print("Press Ctrl+C to stop")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down...")
        server.shutdown()


if __name__ == "__main__":
    run_server()
```

### tools.py

```python
"""
GitMap Tools — OpenClaw skill wrappers for the GitMap CLI.

Thin subprocess wrappers around the `gitmap` CLI. Each function builds
the appropriate CLI args and returns structured output.

Key Features:
    - Auto-detects gitmap CLI (PATH → direct Python fallback)
    - Passes Portal credentials via CLI flags or env vars
    - Returns dict with stdout, stderr, returncode, and parsed data

Dependencies:
    - gitmap-core (pip install gitmap-core)

Metadata:
    Author: OpenClaw
    Version: 1.0.1
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
from pathlib import Path
from typing import Optional


# ---- Helpers -------------------------------------------------------------------------

def _find_gitmap() -> list[str]:
    """
    Locate the gitmap executable or fallback command.

    Returns:
        list[str]: Command prefix to run gitmap (e.g., ["gitmap"] or
                   ["python3", "-m", "gitmap_cli.main"]).
    """
    # Check if gitmap is in PATH
    if shutil.which("gitmap"):
        return ["gitmap"]

    # Last resort: try the module directly
    python = shutil.which("python3") or shutil.which("python") or "python3"
    return [python, "-m", "gitmap_cli.main"]


def _run(
        args: list[str],
        cwd: Optional[str | Path] = None,
        extra_env: Optional[dict[str, str]] = None,
        timeout: int = 60,
) -> dict:
    """
    Run a gitmap CLI command and return structured output.

    Args:
        args: CLI arguments (e.g., ["status"] or ["commit", "-m", "msg"]).
        cwd: Working directory (GitMap repo path).
        extra_env: Extra environment variables to merge in.
        timeout: Seconds before subprocess is killed.

    Returns:
        dict with keys: ok, returncode, stdout, stderr, output (combined).
    """
    cmd_prefix = _find_gitmap()
    full_cmd = cmd_prefix + args

    env = os.environ.copy()
    if extra_env:
        env.update(extra_env)

    try:
        result = subprocess.run(
            full_cmd,
            cwd=str(cwd) if cwd else None,
            capture_output=True,
            text=True,
            timeout=timeout,
            env=env,
        )
        return {
            "ok": result.returncode == 0,
            "returncode": result.returncode,
            "stdout": result.stdout.strip(),
            "stderr": result.stderr.strip(),
            "output": (result.stdout + result.stderr).strip(),
        }
    except subprocess.TimeoutExpired:
        return {
            "ok": False,
            "returncode": -1,
            "stdout": "",
            "stderr": f"Command timed out after {timeout}s",
            "output": f"Command timed out after {timeout}s",
        }
    except FileNotFoundError as not_found_error:
        msg = "gitmap CLI not found. Run: pip install gitmap-core"
        return {
            "ok": False,
            "returncode": -1,
            "stdout": "",
            "stderr": msg,
            "output": msg,
        }
    except Exception as general_error:
        return {
            "ok": False,
            "returncode": -1,
            "stdout": "",
            "stderr": f"Unexpected error: {general_error}",
            "output": f"Unexpected error: {general_error}",
        }


def _portal_flags(
        portal_url: Optional[str],
        username: Optional[str],
        password: Optional[str],
) -> list[str]:
    """
    Build Portal credential CLI flags.

    Args:
        portal_url: Portal or ArcGIS Online URL.
        username: Portal username.
        password: Portal password.

    Returns:
        list[str]: CLI flags to append (may be empty).
    """
    flags: list[str] = []
    if portal_url:
        flags += ["--url", portal_url]
    if username:
        flags += ["--username", username]
    if password:
        flags += ["--password", password]
    return flags


# ---- Tools ---------------------------------------------------------------------------

def gitmap_list(
        query: Optional[str] = None,
        owner: Optional[str] = None,
        tag: Optional[str] = None,
        max_results: int = 50,
        portal_url: Optional[str] = None,
        username: Optional[str] = None,
        password: Optional[str] = None,
        cwd: Optional[str] = None,
) -> dict:
    """
    List available web maps from Portal or ArcGIS Online.

    Uses the Python API directly for better performance and structured output.

    Args:
        query: Search query to filter maps (e.g., 'title:MyMap').
        owner: Filter by owner username.
        tag: Filter by tag.
        max_results: Maximum number of results to return.
        portal_url: Portal URL (defaults to PORTAL_URL env var).
        username: Portal username (or ARCGIS_USERNAME env var).
        password: Portal password (or ARCGIS_PASSWORD env var).
        cwd: Working directory (optional; uses home if not set).

    Returns:
        dict: ok, output (raw CLI text), and any parsed map info.
    """
    try:
        from gitmap_core.connection import get_connection
        from gitmap_core.maps import list_webmaps

        # Get credentials from args or environment
        portal_url = portal_url or os.environ.get("PORTAL_URL")
        username = username or os.environ.get("ARCGIS_USERNAME")
        password = password or os.environ.get("ARCGIS_PASSWORD")

        if not portal_url:
            return {
                "ok": False,
                "returncode": -1,
                "stdout": "",
                "stderr": "PORTAL_URL is required",
                "output": "PORTAL_URL is required",
            }

        # Get connection and list webmaps
        conn = get_connection(portal_url, username, password)
        maps = list_webmaps(
            connection=conn,
            query=query,
            owner=owner,
            tag=tag,
            max_results=max_results,
        )

        # Format output
        map_list = []
        for m in maps:
            map_list.append({
                "id": getattr(m, "id", None),
                "title": getattr(m, "title", None),
                "owner": getattr(m, "owner", None),
                "type": getattr(m, "type", None),
                "tags": getattr(m, "tags", None),
                "modified": str(getattr(m, "modified", None)),
            })

        return {
            "ok": True,
            "returncode": 0,
            "stdout": str(map_list),
            "stderr": "",
            "output": str(map_list),
            "maps": map_list,
        }
    except ImportError as e:
        return {
            "ok": False,
            "returncode": -1,
            "stdout": "",
            "stderr": f"Failed to import gitmap_core: {e}. Run: pip install gitmap-core",
            "output": f"Failed to import gitmap_core: {e}. Run: pip install gitmap-core",
        }
    except Exception as e:
        return {
            "ok": False,
            "returncode": -1,
            "stdout": "",
            "stderr": str(e),
            "output": str(e),
        }


def gitmap_status(
        cwd: str,
) -> dict:
    """
    Show the working tree status for a local GitMap repository.

    Args:
        cwd: Path to the GitMap repository directory.

    Returns:
        dict: ok, output (status text from CLI).
    """
    return _run(["status"], cwd=cwd)


def gitmap_commit(
        message: str,
        cwd: str,
        author: Optional[str] = None,
) -> dict:
    """
    Commit the current map state.

    Args:
        message: Commit message (required).
        cwd: Path to the GitMap repository directory.
        author: Override commit author (optional).

    Returns:
        dict: ok, output (CLI response).
    """
    args = ["commit", "--message", message]
    if author:
        args += ["--author", author]
    return _run(args, cwd=cwd)


def gitmap_branch(
        cwd: str,
        name: Optional[str] = None,
        delete: bool = False,
) -> dict:
    """
    List all branches or create/delete a branch.

    Args:
        cwd: Path to the GitMap repository directory.
        name: Branch name to create or delete (omit to list branches).
        delete: If True, delete the named branch.

    Returns:
        dict: ok, output (branch list or confirmation).
    """
    args = ["branch"]
    if delete and name:
        args += ["--delete", name]
    elif name:
        args.append(name)
    return _run(args, cwd=cwd)


def gitmap_diff(
        cwd: str,
        branch: Optional[str] = None,
        commit: Optional[str] = None,
) -> dict:
    """
    Show changes between the working tree and a branch or commit.

    Args:
        cwd: Path to the GitMap repository directory.
        branch: Compare with this branch name.
        commit: Compare with this commit hash.

    Returns:
        dict: ok, output (diff text from CLI).
    """
    args = ["diff"]
    if branch:
        args += ["--branch", branch]
    if commit:
        args += ["--commit", commit]
    return _run(args, cwd=cwd)


def gitmap_push(
        cwd: str,
        branch: Optional[str] = None,
        portal_url: Optional[str] = None,
        username: Optional[str] = None,
        password: Optional[str] = None,
) -> dict:
    """
    Push committed changes to ArcGIS Portal.

    Args:
        cwd: Path to the GitMap repository directory.
        branch: Branch to push (defaults to current branch).
        portal_url: Portal URL override.
        username: Portal username override.
        password: Portal password override.

    Returns:
        dict: ok, output (push result from CLI).
    """
    args = ["push"]
    if branch:
        args += ["--branch", branch]
    args += _portal_flags(portal_url, username, password)
    return _run(args, cwd=cwd, timeout=120)


def gitmap_pull(
        cwd: str,
        branch: Optional[str] = None,
        portal_url: Optional[str] = None,
        username: Optional[str] = None,
        password: Optional[str] = None,
) -> dict:
    """
    Pull the latest map state from ArcGIS Portal.

    Args:
        cwd: Path to the GitMap repository directory.
        branch: Branch to pull (defaults to current branch).
        portal_url: Portal URL override.
        username: Portal username override.
        password: Portal password override.

    Returns:
        dict: ok, output (pull result from CLI).
    """
    args = ["pull"]
    if branch:
        args += ["--branch", branch]
    args += _portal_flags(portal_url, username, password)
    return _run(args, cwd=cwd, timeout=120)


def gitmap_log(
        cwd: str,
        branch: Optional[str] = None,
        limit: Optional[int] = None,
) -> dict:
    """
    View commit history for a GitMap repository.

    Uses the Python API directly for better performance and structured output.

    Args:
        cwd: Path to the GitMap repository directory.
        branch: Show log for this branch (defaults to current).
        limit: Maximum number of commits to show.

    Returns:
        dict: ok, output (commit log from CLI).
    """
    try:
        from gitmap_core.repository import find_repository

        # Find the repository
        repo = find_repository(cwd)
        if not repo:
            return {
                "ok": False,
                "returncode": -1,
                "stdout": "",
                "stderr": f"No GitMap repository found at {cwd}",
                "output": f"No GitMap repository found at {cwd}",
            }

        # Get commit history
        commits = repo.get_commit_history(branch=branch, limit=limit or 50)

        # Format output
        commit_list = []
        for c in commits:
            commit_list.append({
                "id": getattr(c, "id", None),
                "message": getattr(c, "message", None),
                "author": getattr(c, "author", None),
                "timestamp": str(getattr(c, "timestamp", None)),
                "branch": getattr(c, "branch", None),
            })

        return {
            "ok": True,
            "returncode": 0,
            "stdout": str(commit_list),
            "stderr": "",
            "output": str(commit_list),
            "commits": commit_list,
        }
    except ImportError as e:
        return {
            "ok": False,
            "returncode": -1,
            "stdout": "",
            "stderr": f"Failed to import gitmap_core: {e}. Run: pip install gitmap-core",
            "output": f"Failed to import gitmap_core: {e}. Run: pip install gitmap-core",
        }
    except Exception as e:
        return {
            "ok": False,
            "returncode": -1,
            "stdout": "",
            "stderr": str(e),
            "output": str(e),
        }
```

