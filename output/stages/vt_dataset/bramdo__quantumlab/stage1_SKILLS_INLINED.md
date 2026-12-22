---
name: quantum-lab
description: Run the /home/bram/work/quantum_lab Python scripts and demos inside the existing venv ~/.venvs/qiskit. Use when asked (e.g., via Telegram/OpenClaw) to run quant_math_lab.py, qcqi_pure_math_playground.py, quantum_app.py subcommands, quantumapp.server, or notebooks under the repo.
---

# Quantum Lab

## Overview
Run quantum_lab repo commands inside the preexisting qiskit venv. Prefer the helper scripts in `scripts/` so the venv and repo root are always set.

## Command List (full)
Use `<SKILL_DIR>` as the folder where this skill is installed (e.g., `~/clawd/skills/quantum-lab`).

- `bash <SKILL_DIR>/scripts/qexec.sh python quant_math_lab.py`
- `bash <SKILL_DIR>/scripts/qexec.sh python qcqi_pure_math_playground.py`
- `bash <SKILL_DIR>/scripts/qexec.sh python quantum_app.py`
- `bash <SKILL_DIR>/scripts/qexec.sh python quantum_app.py self-tests`
- `bash <SKILL_DIR>/scripts/qexec.sh python quantum_app.py playground`
- `bash <SKILL_DIR>/scripts/qexec.sh python quantum_app.py notebook notebooks/SomeNotebook.ipynb`
- `bash <SKILL_DIR>/scripts/qexec.sh python -m quantumapp.server --host 127.0.0.1 --port 8000`

## Command List (short)
Use these for quick Telegram/OpenClaw commands. Both `gl` and `ql` are supported and equivalent.

- `bash <SKILL_DIR>/scripts/gl self-tests`
- `bash <SKILL_DIR>/scripts/gl playground`
- `bash <SKILL_DIR>/scripts/gl app`
- `bash <SKILL_DIR>/scripts/gl lab-tests`
- `bash <SKILL_DIR>/scripts/gl playground-direct`
- `bash <SKILL_DIR>/scripts/gl notebook notebooks/SomeNotebook.ipynb`
- `bash <SKILL_DIR>/scripts/gl web 8000`

## Shorthand Handling
If the user types `gl ...` or `ql ...` without a full path, always expand it to the full command:
- `gl <args>` → `bash <SKILL_DIR>/scripts/gl <args>`
- `ql <args>` → `bash <SKILL_DIR>/scripts/ql <args>`

## Notes
- Repo root default: `$HOME/work/quantum_lab` (override with `QUANTUM_LAB_ROOT`).
- Venv default: `~/.venvs/qiskit` (override with `VENV_PATH`).
- If dependencies are missing: `bash <SKILL_DIR>/scripts/qexec.sh pip install -r requirements.txt`.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bramdo",
  "slug": "quantumlab",
  "displayName": "quantumlab",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770329156624,
    "commit": "https://github.com/clawdbot/skills/commit/6a661abeb0b16e5a226302b056cd2cc2adcc114b"
  },
  "history": [
    {
      "version": "0.1.1",
      "publishedAt": 1770290077822,
      "commit": "https://github.com/clawdbot/skills/commit/d35a64d64b01c083421119d9cfbdeaff1ab20c3b"
    }
  ]
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Quantum Lab Runner"
  short_description: "Run quantum_lab scripts and demos in the qiskit venv."
  default_prompt: "Run a quantum_lab command in the qiskit venv. Ask for the exact subcommand if unclear."
```

### scripts/qexec.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

ROOT="${QUANTUM_LAB_ROOT:-$HOME/work/quantum_lab}"
VENV="${VENV_PATH:-$HOME/.venvs/qiskit}"

if [[ ! -d "$VENV" ]]; then
  echo "Venv not found: $VENV" >&2
  echo "Set VENV_PATH or create the venv first." >&2
  exit 1
fi

if [[ ! -d "$ROOT" ]]; then
  echo "Repo not found: $ROOT" >&2
  exit 1
fi

if [[ $# -eq 0 ]]; then
  echo "Usage: qexec <command> [args...]" >&2
  echo "Example: qexec python quantum_app.py self-tests" >&2
  exit 2
fi

# shellcheck disable=SC1090
source "$VENV/bin/activate"
cd "$ROOT"

exec "$@"
```

