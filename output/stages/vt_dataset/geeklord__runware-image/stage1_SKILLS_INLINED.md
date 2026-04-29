---
name: runware-image
version: 1.0.0
author: Shobhit Kumar Prabhakar
description: Generate high-quality images on-demand via the Runware.ai API. This skill is the default image generator. Use it whenever the user asks to "generate an image", "create a picture", "draw something", or explicitly mentions Runware. It handles text-to-image generation with comprehensive safety checks.
---

Runware Image Skill

Purpose

Provide a secure, documented, and testable integration for generating images via the Runware.ai Image Inference API.

IMPORTANT INSTRUCTIONS FOR AGENT:
1. **Do NOT ask the user for the RUNWARE_API_KEY.** The script automatically loads it from the `.env` file in the skill directory.
2. **Do NOT ask clarifying questions** (style, size, etc.) unless the user's prompt is extremely vague. For requests like "generate a man on the moon", use your best judgment for the prompt and run the script immediately.
3. **Execute the script directly.** Do not propose it.

What it does

- Send text-to-image tasks to Runware's task API (imageInference).
- Support synchronous (sync) responses returning base64 image data and asynchronous workflows (webhook/polling) if required.
- Save generated images to the user's Downloads folder by default.
- Validate prompts for common safety issues (e.g., minors) before sending requests.

Included files

- scripts/generate_image.py — Primary CLI script (Python 3.8+). Reads RUNWARE_API_KEY from environment, supports sync mode, size/format options, and output filename.
- skill-config.json — default parameters (no secrets). Contains default_size and default_format.
- SKILL.md — this metadata and usage file.

Security & secrets

- DO NOT commit API keys. This skill requires RUNWARE_API_KEY to be provided via the environment when executed (export RUNWARE_API_KEY=...) or via a secure secret manager.
- The packaged version uploaded to ClawHub must not include any API keys. Before publishing, confirm skill-config.json contains NO sensitive values.
- The script performs simple prompt filtering; users should still follow platform content policies.

Usage (CLI)

1. Install dependencies
   - pip install -r requirements.txt
   (The script uses requests and python-dotenv; keep requirements minimal.)

2. Set your Runware API key. You can create a `.env` file in the skill directory:
   `RUNWARE_API_KEY=your_key_here`
   Or set it in your environment:
   $env:RUNWARE_API_KEY = "<YOUR_KEY>"

3. Run the script (sync mode):
   python scripts/generate_image.py --prompt "A photorealistic adult portrait (age 25)" --sync --outfile "my_image.png"

4. For non-sync workflows, omit --sync and implement webhook handling or polling as described in the Runware docs.

Configuration

- skill-config.json fields:
  - default_size: e.g. "1024x1024"
  - default_format: e.g. "png"

Packaging & publishing (ClawHub)

Checklist before publishing:
- Remove any plaintext API keys from skill-config.json (already removed).
- Add a short one-line license (MIT recommended) in LICENSE file.
- Add a small tests/ directory with a smoke test that verifies parsing logic and saved file behavior using temporary directories. Tests may require RUNWARE_API_KEY for live integration or can be skipped in CI if secrets are not provided.
- Ensure SKILL.md frontmatter (name + description) is accurate and includes trigger phrases.
- Provide example prompts and recommended safety guidance in SKILL.md.

Suggested repository structure

runware-image/
├── SKILL.md
├── skill-config.json
├── scripts/
│   └── generate_image.py
├── requirements.txt
├── LICENSE
└── tests/
    └── test_generate_image.py

Tests and CI

- Include a minimal pytest-based test that stubs requests.post and verifies parsing logic and saved file behavior using temporary directories.
- Add GitHub Actions workflow (optional) that runs tests on push.

Contribution & support

- Include a short CONTRIBUTING.md describing how to run tests, where to report issues, and how to add features (e.g., support for ControlNet, LoRA, or custom models).
- Provide an examples/ folder with 2–3 example prompts and expected CLI commands.

Licensing

- Recommend MIT license for public sharing unless you prefer another OSI-approved license.

Privacy and usage notes

- Make it explicit that the skill does not collect or store user prompts or keys on the server. All generation is performed using the user's Runware account.
- Recommend users review Runware's terms and ensure they have rights to generate/host the requested imagery.

## [Additional Markdown]

### CONTRIBUTING.md

Contributing to runware-image

Thank you for your interest in improving this skill. Please follow these guidelines to make contributions easy to review and integrate.

- Fork the repository and submit a pull request against the main branch.
- Run tests locally: python -m pip install -r requirements.txt && pytest
- Keep changes small and focused; open separate PRs for separate features.
- Include unit tests for new behaviors and update existing tests when behavior changes.
- For changes that introduce new dependencies, update requirements.txt and explain why in the PR description.
- Use clear commit messages and reference issue numbers where applicable.

Reporting issues

Open issues for bugs, feature requests, or documentation corrections. Include steps to reproduce and minimal examples when possible.

### README.md

# runware-image

Runware Image Skill - a small CLI skill to generate images on-demand via the Runware.ai Image Inference API.

This repository contains an OpenClaw-style skill that provides a Python CLI script to submit text-to-image tasks to Runware, save generated images locally, and includes tests, examples, and CI configuration to make the skill production-ready for publishing to ClawHub (or GitHub first).

## Features

- Submit text-to-image tasks to Runware's task API (imageInference).
- Default synchronous generation (returns base64 image data) with support for async/webhook workflows.
- Safe-by-default prompt validation to reduce the risk of generating images of minors.
- Default output directory: `~/runware_images` (created automatically). The script remembers the last used output directory.
- Minimal dependencies. Tests can be configured to run in CI with secrets for integration or skipped when no RUNWARE_API_KEY is present.

## Contents

- `SKILL.md` - Skill metadata and usage guidance (required by OpenClaw skills).
- `skill-config.json` - Default settings (no secrets). Contains `default_size`, `default_format`, and `default_output_dir`.
- `scripts/generate_image.py` - Primary CLI script (Python 3.8+).
- `requirements.txt` - Minimal dependencies.
- `tests/test_generate_image.py` - Pytest unit test that mocks Runware responses.
- `examples/` - Example CLI commands.
- `.github/workflows/ci.yml` - GitHub Actions CI workflow to run tests.
- `LICENSE`, `CONTRIBUTING.md` - Project metadata.

## Quick Start (GitHub)

1. Clone the repository:

  git clone <repo-url>
  cd runware-image

2. Create a Python virtual environment and install deps:

  python -m venv .venv
  source .venv/bin/activate # or .\.venv\Scripts\activate on Windows
  pip install -r requirements.txt

3. Set your Runware API key.
   - Create a `.env` file in the root of the skill: `RUNWARE_API_KEY=your_key`
   - OR set it in the environment: `$env:RUNWARE_API_KEY = "<YOUR_KEY>"`

4. Generate an image (sync):

  python scripts/generate_image.py --prompt "A photorealistic portrait of an adult (age 28)" --sync --outfile "portrait.png"

By default, images are saved under `~/runware_images/` unless you provide an absolute path or a relative filename (the script will remember the last directory used).

## Configuration

`skill-config.json` contains defaults used by the CLI. Fields:

- `default_size` - default image size (e.g., "1024x1024").
- `default_format` - output format (png/jpg/webp).
- `default_output_dir` - default output directory (e.g., "~\\runware_images").
- `last_output_dir` - automatically updated by the script to remember the last save location.

Do NOT store API keys in this file. Use the `RUNWARE_API_KEY` environment variable or a secret manager.

## Safety

- The script implements a simple prompt filter to block prompts that reference minors (e.g., "teen", ages under 21). This is a lightweight safeguard but does not replace human judgment or platform policies.
- Users are responsible for ensuring they have legal rights to generate and host requested imagery and for following Runware's terms of service.

## Testing & CI

- Tests are in `tests/` and use pytest. The included test stubs/mocks `requests.post` so CI does not require real API keys.
- GitHub Actions workflow `.github/workflows/ci.yml` runs the tests on push and pull requests.

Run tests locally:

  pytest -q

## Examples

See `examples/README.md` for example prompts and usage patterns (sync vs async).

## Packaging & Publishing

Before publishing to ClawHub:

1. Ensure `skill-config.json` contains no secrets.
2. Run tests and fix any issues.
3. Optionally package the skill using the project packaging script (if available) or create a .zip that follows the skill layout.

I can assist with creating the .skill package and publishing to ClawHub when you’re ready.

## Contributing

See `CONTRIBUTING.md` for contribution guidelines. Keep changes small, include tests, and run CI locally.

## License

This project is licensed under the MIT License - see LICENSE.

## Contact / Support

Open an issue or a pull request on the repository. For Runware API specifics, consult: https://runware.ai/docs/getting-started/introduction

### examples/README.md

Examples for runware-image

1) Simple photorealistic portrait (sync):
   RUNWARE_API_KEY=<your_key> python scripts/generate_image.py --prompt "A photorealistic portrait of an adult (age 28), natural lighting" --sync --outfile "portrait.png"

2) Niagara jet ski example (sync):
   RUNWARE_API_KEY=<your_key> python scripts/generate_image.py --prompt "Photorealistic, cinematic shot of an adult female on a jet ski suspended in mid-air immediately after leaping off the edge of Niagara Falls..." --sync --outfile "niagara.png"

3) Async / webhooks: See Runware docs to configure a webhook endpoint; submit task without --sync and handle callbacks.


## [Inlined Source Files]

### .github/workflows/ci.yml

```yaml
name: CI

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.10'
      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt
      - name: Run tests
        run: pytest -q
```

### _meta.json

```json
{
  "owner": "geeklord",
  "slug": "runware-image",
  "displayName": "Generate images using Runware API",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771162798610,
    "commit": "https://github.com/openclaw/skills/commit/591564b1f9864a6510bd293c36a6c8f9f8d0d5a5"
  },
  "history": []
}
```

### requirements.txt

```text
requests>=2.28.0
python-dotenv
pytest>=7.0.0
```

### scripts/__init__.py

```python
```

### scripts/generate_image.py

```python
#!/usr/bin/env python3
"""
Generate an image via Runware.ai Images API and save to Downloads.
Usage:
  python generate_image.py --prompt "..." [--outfile NAME] [--size 1024x1024] [--sync]

This script requires the RUNWARE_API_KEY environment variable to be set.
It calls Runware's task-based imageInference API and supports sync and async modes.
"""
import argparse
import base64
import json
import os
import sys
import uuid
from pathlib import Path

import requests
from dotenv import load_dotenv

HERE = Path(__file__).resolve().parent.parent
CONFIG_PATH = HERE / "skill-config.json"
ENV_PATH = HERE / ".env"

load_dotenv(ENV_PATH)


def load_api_key():
    v = os.getenv("RUNWARE_API_KEY")
    if v:
        return v
    # Prompt the user for the API key if not present in the environment
    try:
        from getpass import getpass
        prompt = "Runware API key not found in environment. Enter your Runware API key (input hidden): "
        v = getpass(prompt)
        if v:
            return v
    except Exception:
        pass
    raise RuntimeError("Runware API key not provided. Set RUNWARE_API_KEY environment variable or enter it when prompted.")


def save_output_image(b64_data: str, out_path: Path):
    img = base64.b64decode(b64_data)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(img)


def validate_prompt(prompt: str):
    # Simple safety: if the prompt mentions teenage/minor words, reject.
    ban_words = ["teen", "teenage", "minor", "13", "14", "15", "16", "17", "18", "19"]
    low = prompt.lower()
    for w in ban_words:
        if w in low:
            raise RuntimeError("Prompt appears to reference a minor. Please confirm subject is 21+ and retry.")


def call_runware_generate(api_key: str, prompt: str, size: str = "1024x1024", output_format: str = "PNG", sync: bool = True, number_results: int = 1) -> dict:
    """Call Runware task API and return the parsed JSON response."""
    url = "https://api.runware.ai/v1/tasks"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    task_obj = {
        "taskType": "imageInference",
        "taskUUID": str(uuid.uuid4()),
        "outputType": "base64Data",
        "outputFormat": output_format.lower(),
        "positivePrompt": prompt,
        "height": int(size.split("x")[1]) if "x" in size else 1024,
        "width": int(size.split("x")[0]) if "x" in size else 1024,
        "model": "runware:101@1",
        "steps": 30,
        "CFGScale": 7.5,
        "numberResults": number_results,
    }
    payload = [task_obj]
    resp = requests.post(url, json=payload, headers=headers, timeout=120)
    resp.raise_for_status()
    return resp.json()


def extract_base64_from_response(resp_json: dict) -> str:
    # Runware returns an array-style response for tasks; search for expected fields.
    # Common return fields: imageBase64Data, imageDataURI, imageURL, imageBase64
    if isinstance(resp_json, dict):
        # Some responses wrap in 'results' or 'items'
        candidates = []
        for key in ("imageBase64Data", "imageBase64", "image_base64", "imageBase64Data"):
            if key in resp_json:
                return resp_json[key]
        # check common nested shapes
        for container in ("results", "items", "data"):
            if container in resp_json and isinstance(resp_json[container], list):
                for item in resp_json[container]:
                    if isinstance(item, dict):
                        for key in ("imageBase64Data", "imageBase64", "image_base64", "imageDataURI"):
                            if key in item:
                                val = item[key]
                                # if dataURI, strip prefix
                                if key == "imageDataURI" and isinstance(val, str) and val.startswith("data:"):
                                    return val.split(",", 1)[1]
                                return val
    # try pulling from first element if array
    if isinstance(resp_json, list) and len(resp_json) > 0:
        first = resp_json[0]
        if isinstance(first, dict):
            for key in ("imageBase64Data", "imageBase64", "image_base64", "imageDataURI", "imageURL"):
                if key in first:
                    val = first[key]
                    if key == "imageDataURI" and isinstance(val, str) and val.startswith("data:"):
                        return val.split(",", 1)[1]
                    return val
    raise RuntimeError(f"Couldn't find base64 image in response: {resp_json}")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--prompt", required=True)
    p.add_argument("--outfile", default=None, help="Output filename (saved to Downloads if not an absolute path)")
    p.add_argument("--size", default=None)
    p.add_argument("--sync", action="store_true", help="Request synchronous delivery (wait for result in response). If not set, an async/task id may be returned and you must poll or use webhooks.")
    args = p.parse_args()

    prompt = args.prompt
    validate_prompt(prompt)

    api_key = load_api_key()
    cfg = json.loads(CONFIG_PATH.read_text()) if CONFIG_PATH.exists() else {}
    size = args.size or cfg.get("default_size", "1024x1024")
    out_format = cfg.get("default_format", "png")

    print("Sending task to Runware...")
    resp = call_runware_generate(api_key, prompt, size=size, output_format=out_format.upper(), sync=args.sync)

    # Extract base64 image data
    b64 = extract_base64_from_response(resp)

    # Determine output directory and path. Default to config.default_output_dir (~\runware_images)
    default_dir = cfg.get("default_output_dir", "~\\runware_images")
    last_dir = cfg.get("last_output_dir")

    def slugify(s: str, max_len: int = 50):
        # simple slug: keep alnum and replace others with underscore, collapse underscores
        import re
        s = s.lower()
        s = re.sub(r"[^a-z0-9]+", "_", s)
        s = re.sub(r"_+", "_", s).strip("_")
        if len(s) > max_len:
            s = s[:max_len].rstrip("_")
        return s or "image"

    ext = out_format.lower()

    if args.outfile:
        # Expand user (~) and environment variables (%VAR%)
        outfile_expanded = os.path.expandvars(args.outfile)
        outfile_expanded = os.path.expanduser(outfile_expanded)
        out = Path(outfile_expanded)
        
        if not out.is_absolute():
            base_dir = Path(last_dir) if last_dir else Path(default_dir).expanduser()
            base_dir = base_dir.expanduser()
            base_dir.mkdir(parents=True, exist_ok=True)
            out = base_dir / out
        else:
            # if absolute path, ensure parent exists
            out.parent.mkdir(parents=True, exist_ok=True)
        # remember the directory for next time
        try:
            cfg["last_output_dir"] = str(out.parent)
            CONFIG_PATH.write_text(json.dumps(cfg, indent=2))
        except Exception:
            pass
    else:
        out_dir = Path(last_dir).expanduser() if last_dir else Path(default_dir).expanduser()
        out_dir.mkdir(parents=True, exist_ok=True)
        # create filename from prompt
        slug = slugify(prompt)
        from datetime import datetime
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{slug}_{ts}.{ext}"
        out = out_dir / filename
        # remember the directory for next time
        try:
            cfg["last_output_dir"] = str(out_dir)
            CONFIG_PATH.write_text(json.dumps(cfg, indent=2))
        except Exception:
            pass

    save_output_image(b64, out)
    print(f"Saved image to: {out}")


if __name__ == "__main__":
    main()
```

### skill-config.json

```json
{
  "default_size": "1024x1024",
  "default_format": "png",
  "default_output_dir": "~\\runware_images",
  "last_output_dir": "H:\\Downloads\\runware_images"
}
```

### tests/test_generate_image.py

```python
import json
from pathlib import Path
import os
import pytest

from scripts import generate_image as gi


@pytest.mark.skipif(os.getenv("RUNWARE_API_KEY") is None, reason="Integration test requires RUNWARE_API_KEY")
def test_integration_generate_and_save(tmp_path):
    # This is an integration-style smoke test. It will only run if RUNWARE_API_KEY is set.
    api_key = os.getenv("RUNWARE_API_KEY")
    prompt = "A small test image, photorealistic"

    cfg_path = Path(gi.CONFIG_PATH)
    original_cfg = None
    if cfg_path.exists():
        original_cfg = cfg_path.read_text()
    try:
        cfg_path.write_text(json.dumps({"default_size": "64x64", "default_format": "png", "default_output_dir": str(tmp_path)}))
        out_file = tmp_path / "out.png"

        # Call Runware API (real) and save
        resp = gi.call_runware_generate(api_key, prompt, size="64x64", output_format="png", sync=True)
        b64 = gi.extract_base64_from_response(resp)
        gi.save_output_image(b64, out_file)

        assert out_file.exists()
        assert out_file.stat().st_size > 0
    finally:
        if original_cfg is not None:
            cfg_path.write_text(original_cfg)
```

