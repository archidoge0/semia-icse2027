---
name: tdd-helper
description: Lightweight helper to enforce TDD-style loops for non-deterministic agents.
metadata:
  {
    "openclaw": {
      "requires": { "bins": ["python3", "pytest"] },
      "category": "development"
    }
  }
---

# tdd-helper

Lightweight helper to enforce TDD-style loops for non-deterministic agents.

## Features
- `tdd.py` wraps a task: fails if tests are absent or failing, refuses to run "prod" code first.
- Watches for lint/warnings (optional) and blocks on warnings-as-errors.
- Simple config via env or JSON.

## Usage
```bash
# Define tests in tests/ or specify via --tests
python tdd.py --tests tests/ --run "python your_script.py"
```

## [Additional Markdown]

### README.md

# Skill: tdd-helper (forcing function for agents)

Lightweight helper to enforce TDD-style loops for non-deterministic agents.

## Features
- `tdd.py` wraps a task: fails if tests are absent or failing, refuses to run "prod" code first.
- Watches for lint/warnings (optional) and blocks on warnings-as-errors.
- Simple config via env or JSON.

## Usage
```bash
# Define tests in tests/ or specify via --tests
python tdd.py --tests tests/ --run "python your_script.py"
```

If tests fail or missing -> stops. If tests pass -> runs the command.

## Config
- `--tests` path (default: tests/)
- `--run` command to execute after tests are green
- `WARN_AS_ERROR=1` to block on pylint/ruff warnings (optional hook)

## Why
For agents whose output varies, TDD is the forcing function to keep quality deterministic: red → green → refactor. This helper makes “no tests, no run” the default.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cerbug45",
  "slug": "agents-skill-tdd-helper",
  "displayName": "Tdd Helper",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771354076603,
    "commit": "https://github.com/openclaw/skills/commit/a6bca69afd5454699550ded81b25590fa68eac71"
  },
  "history": []
}
```

### skill.json

```json
{
  "name": "tdd-helper",
  "slug": "tdd-helper",
  "version": "1.0.0",
  "description": "Lightweight helper to enforce TDD-style loops for non-deterministic agents.",
  "author": "Zeki",
  "repository": "https://github.com/cerbug45/agents-skill-tdd-helper"
}
```

### tdd.py

```python
import argparse, subprocess, sys, os

parser = argparse.ArgumentParser()
parser.add_argument('--tests', default='tests', help='Path to tests (dir or file)')
parser.add_argument('--run', required=True, help='Command to run after tests pass')
args = parser.parse_args()

TEST_CMD = os.getenv('TEST_CMD') or f"pytest {args.tests}" if os.path.isdir(args.tests) else f"pytest {args.tests}"

print(f"Running tests: {TEST_CMD}")
res = subprocess.run(TEST_CMD, shell=True)
if res.returncode != 0:
    print("Tests failed or missing. Aborting run.")
    sys.exit(res.returncode or 1)

if os.getenv('WARN_AS_ERROR') == '1':
    lint = os.getenv('LINT_CMD') or "ruff ."
    print(f"Running lint: {lint}")
    lint_res = subprocess.run(lint, shell=True)
    if lint_res.returncode != 0:
        print("Lint/warnings failed. Aborting run.")
        sys.exit(lint_res.returncode or 1)

print("Tests green. Running target...")
run_res = subprocess.run(args.run, shell=True)
sys.exit(run_res.returncode)
```

