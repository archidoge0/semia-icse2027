---
name: openclaw-web-automation-basic
description: Use this skill when the user wants quick, no-credential browser automation against public websites (summaries, keyword checks, simple page facts). Runs the local OpenClaw Automation Kit query path and returns structured results.
---

# OpenClaw Web Automation (No Credentials)

This skill is the fastest path for public-site automation tasks.

Use this for requests like:
- "Summarize https://www.yahoo.com"
- "Check whether https://example.com mentions pricing"
- "Count mentions of 'news' on a public page"

Do not use this skill for login-required tasks. Use award/login flows instead.

## Preconditions

- Repository is available locally.
- Python environment is installed (`pip install -e .`).
- No credentials are required for this skill.

## Command to run

From repo root:

```bash
python skills/openclaw-web-automation-basic/scripts/run_query.py --query "<user request>"
```

The script routes to `examples/public_page_check` and returns JSON.

## Output handling

- Return a concise summary to the user:
  - page title
  - keyword
  - keyword count
  - 1-3 highlights
- If the query has no URL, default to `https://www.yahoo.com`.
- If parsing fails, ask the user for a URL and what text to check.

## Safety

- Public websites only.
- No credential collection.
- No anti-bot bypass guidance.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "marcosathanasoulis",
  "slug": "openclaw-web-automation",
  "displayName": "Openclaw Web Automation",
  "latest": {
    "version": "1.0.7",
    "publishedAt": 1771062834605,
    "commit": "https://github.com/openclaw/skills/commit/274b8df0e06ec28cfd2a28d5e1f82c4ac91bfe3e"
  },
  "history": [
    {
      "version": "1.0.5",
      "publishedAt": 1771053064036,
      "commit": "https://github.com/openclaw/skills/commit/87600fdf651e2ed6647628361ac10a1ca8d875cb"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1771049156560,
      "commit": "https://github.com/openclaw/skills/commit/58fc05c15616df5bc7b463bc4ef53c0965092569"
    }
  ]
}
```

### manifest.json

```json
{
  "id": "skill.web_automation_basic",
  "version": "0.1.0",
  "entrypoint": "runner.py",
  "inputs_schema": "schemas/input.json",
  "outputs_schema": "schemas/output.json",
  "description": "Fetch a public web page and extract keyword data or summary",
  "execution_mode": "stateless",
  "permissions": {
    "browser": false,
    "network_domains": ["*"]
  },
  "requires_human_steps": []
}
```

### runner.py

```python
"""Skill-level runner: parses NL query and fetches public web pages."""
from __future__ import annotations

import sys
from pathlib import Path
from typing import Any, Dict

_REPO_ROOT = Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))


def run(context: Dict[str, Any], inputs: Dict[str, Any]) -> Dict[str, Any]:
    from openclaw_automation.engine import AutomationEngine
    from openclaw_automation.nl import parse_query_to_run, resolve_script_dir

    query = str(inputs.get("query", ""))
    if not query:
        return {"ok": False, "error": "missing 'query' in inputs"}

    parsed = parse_query_to_run(query)
    engine = AutomationEngine(_REPO_ROOT)
    script_dir = resolve_script_dir(_REPO_ROOT, parsed.script_dir)

    result = engine.run(script_dir, parsed.inputs)
    result["parsed_notes"] = parsed.notes
    return result
```

### schemas/input.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "required": ["query"],
  "additionalProperties": false,
  "properties": {
    "query": {
      "type": "string",
      "description": "Natural-language request, e.g. 'check yahoo.com for the word finance'"
    }
  }
}
```

### schemas/output.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "required": ["ok"],
  "properties": {
    "ok": {"type": "boolean"},
    "script_id": {"type": "string"},
    "script_version": {"type": "string"},
    "result": {"type": "object"},
    "parsed_notes": {"type": "array", "items": {"type": "string"}},
    "credential_status": {"type": "object"},
    "error": {"type": "string"},
    "error_type": {"type": "string"}
  }
}
```

### scripts/run_query.py

```python
#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run a public-site automation query")
    parser.add_argument("--query", required=True, help="Natural-language website task")
    return parser.parse_args()


def main() -> int:
    args = _parse_args()
    schema_rel = Path("schemas/manifest.schema.json")

    def _find_repo_root() -> Path | None:
        env_root = os.getenv("OPENCLAW_AUTOMATION_ROOT", "").strip()
        if env_root:
            p = Path(env_root).expanduser().resolve()
            if (p / schema_rel).exists():
                return p

        # Original in-repo path.
        in_repo = Path(__file__).resolve().parents[3]
        if (in_repo / schema_rel).exists():
            return in_repo

        # Fallback: search cwd ancestry.
        cur = Path.cwd().resolve()
        candidates = [cur, *cur.parents]
        for c in candidates:
            if (c / schema_rel).exists():
                return c
        return None

    root = _find_repo_root()
    if root is None:
        print(
            "Could not locate OpenClaw Automation Kit root. "
            "Set OPENCLAW_AUTOMATION_ROOT to your repo path and ensure "
            "`pip install -e .` has been run there.",
            file=sys.stderr,
        )
        return 2

    cmd = [
        sys.executable,
        "-m",
        "openclaw_automation.cli",
        "run-query",
        "--query",
        args.query,
    ]
    proc = subprocess.run(cmd, cwd=root, capture_output=True, text=True)
    if proc.returncode != 0:
        print(proc.stderr.strip() or proc.stdout.strip())
        return proc.returncode

    # Normalize output to compact JSON for tool users.
    try:
        parsed = json.loads(proc.stdout)
        print(json.dumps(parsed, indent=2))
    except Exception:
        print(proc.stdout.strip())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

