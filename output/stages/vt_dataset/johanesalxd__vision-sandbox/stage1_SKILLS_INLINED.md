---
name: Vision Sandbox
slug: vision-sandbox
version: 1.1.0
description: Agentic Vision via Gemini's native Code Execution sandbox. Use for spatial grounding, visual math, and UI auditing.
metadata:
  openclaw:
    emoji: "🔭"
    primaryEnv: "GEMINI_API_KEY"
    requires:
      bins: ["uv"]
      env: ["GEMINI_API_KEY"]
---

# Vision Sandbox 🔭

Leverage Gemini's native code execution to analyze images with high precision. The model writes and runs Python code in a Google-hosted sandbox to verify visual data, perfect for UI auditing, spatial grounding, and visual reasoning.

## Installation

```bash
clawhub install vision-sandbox
```

## Usage

```bash
uv run vision-sandbox --image "path/to/image.png" --prompt "Identify all buttons and provide [x, y] coordinates."
```

## Pattern Library

### 📍 Spatial Grounding
Ask the model to find specific items and return coordinates.
* **Prompt:** "Locate the 'Submit' button in this screenshot. Use code execution to verify its center point and return the [x, y] coordinates in a [0, 1000] scale."

### 🧮 Visual Math
Ask the model to count or calculate based on the image.
* **Prompt:** "Count the number of items in the list. Use Python to sum their values if prices are visible."

### 🖥️ UI Audit
Check layout and readability.
* **Prompt:** "Check if the header text overlaps with any icons. Use the sandbox to calculate the bounding box intersections."

### 🖐️ Counting & Logic
Solve visual counting tasks with code verification.
* **Prompt:** "Count the number of fingers on this hand. Use code execution to identify the bounding box for each finger and return the total count."

## Integration with OpenCode
This skill is designed to provide **Visual Grounding** for automated coding agents like OpenCode.
- **Step 1:** Use `vision-sandbox` to extract UI metadata (coordinates, sizes, colors).
- **Step 2:** Pass the JSON output to OpenCode to generate or fix CSS/HTML.

## Configuration
- **GEMINI_API_KEY**: Required environment variable.
- **Model**: Defaults to `gemini-3-flash-preview`.

## [Additional Markdown]

### AGENTS.md

# Agent Guidelines for Vision Sandbox

This document provides essential information for AI agents and developers working on the `vision-sandbox` repository. It covers environment setup, build commands, testing procedures, and code style guidelines to ensure consistency and quality.

## 1. Project Overview

`vision-sandbox` is a Python-based tool designed to experiment with Agentic Vision capabilities using Gemini's native code execution sandbox. It allows users to send images and prompts to the Gemini model, which can then execute code to analyze or manipulate the inputs.

- **Primary Language:** Python 3.11+ (Locked to 3.11.x for reliability)
- **Dependency Manager:** Standard `pip` / `pyproject.toml` (compatible with `uv`)
- **Main Entry Point:** `scripts/vision_executor.py` (exposed as `vision-sandbox` script)

## 2. Environment Setup & Build

The project uses `pyproject.toml` for configuration.

### Installation

It is recommended to use a virtual environment. If using `uv` (as indicated by `uv.lock`):

```bash
# Sync dependencies from lockfile
uv sync
```

### Environment Variables

The application requires the following environment variable to be set:

- `GEMINI_API_KEY`: Your Google Gemini API key.

```bash
export GEMINI_API_KEY="your_api_key_here"
```

## 3. Build, Lint, and Test Commands

### Build

There is no complex build step. The project is a Python package.

### Linting & Formatting

This project uses `ruff` for formatting and linting.

**Recommended Commands:**

```bash
# Format code
uv run ruff format .

# Check for linting errors and fix them
uv run ruff check --fix .

# Type checking
uv run mypy .
```

### Testing

**Current Status:** No test suite is currently implemented.

**Future Testing Guidelines:**
- Use `pytest` as the testing framework.
- Place tests in a `tests/` directory or alongside source files.
- Naming convention: `test_*.py` or `*_test.py`.

**Running Tests (when implemented):**

```bash
# Run all tests
uv run pytest
```

## 4. Code Style Guidelines

Adhere to the following conventions to maintain codebase consistency.

### General

- **Python Version:** Target Python 3.11 specifically.
- **Paradigm:** Script-based functional style is currently dominant. Classes should be used where state management is complex.

### Formatting

- **Indentation:** 4 spaces (PEP 8).
- **Line Length:** 88 characters (Ruff default).
- **Quotes:** Double quotes `"` are preferred for strings.

### Naming Conventions

- **Functions & Variables:** `snake_case` (e.g., `run_vision_sandbox`).
- **Classes:** `PascalCase`.
- **Constants:** `UPPER_SNAKE_CASE`.

### Imports

Group imports in the following order:
1.  **Standard Library**
2.  **Third-Party Libraries**
3.  **Local Application Imports**

### Type Hinting

- **New code must employ type hints**.
- Use `typing` module or standard types.

### Error Handling

- Use explicit `try...except` blocks for external operations (API calls, file I/O).
- Print errors to `stderr` or use `sys.exit(1)` to indicate failure.

### Documentation

- **Docstrings:** Use triple double-quotes (`"""`).
- **Comments:** Use `#` for inline comments explaining *why*.

## 5. File Structure & Organization

- **`scripts/`**: Main execution logic.
- **`sample/`**: Sample inputs.
- **`main.py`**: Lightweight wrapper.

## 6. Commit Messages

- Use imperative mood (e.g., "Add feature").
- Keep the first line under 72 characters.

---
*Generated by OpenCode Agent.*

### CONTRIBUTING.md

# Contributing to Vision Sandbox

We welcome contributions! Since this is an AI-native skill, we appreciate both human and agent-led improvements.

## How to Contribute

1. **Fork the Repository:** Visit [github.com/johanesalxd/vision-sandbox](https://github.com/johanesalxd/vision-sandbox).
2. **Local Development:**
   - Clone your fork.
   - Use `uv sync` to set up your environment.
   - Follow the guidelines in `AGENTS.md` for technical standards and code style.
3. **Submit a PR:** Provide a clear description of your changes and why they are useful.

## Areas for Improvement
- Adding more visual reasoning patterns to `SKILL.md`.
- Improving error handling for network/API failures.
- Implementing a proper test suite with `pytest`.

Thank you for helping make Agentic Vision more accessible!

### README.md

# Vision Sandbox 🔭

Agentic Vision via Gemini's native Python code execution sandbox. 

Instead of just "guessing" what's in an image, the model can write and execute code to verify spatial relationships, count objects, or perform complex visual reasoning with pixel-level precision.

## 🚀 Primary Use Cases

Designed as a core skill for **OpenClaw**, Vision Sandbox provides visual grounding for agentic workflows:
- **Spatial Grounding:** Get precise [x, y] coordinates for UI elements.
- **Visual Calculation:** Let the model use Python to calculate values from visual data.
- **UI Auditing:** Automatically check for overlaps, alignment, and accessibility.

## 🛠 Prerequisites

- [uv](https://github.com/astral-sh/uv) (Python package manager)
- Python 3.11 (Locked for stability)
- `GEMINI_API_KEY` set in your environment.

## 📦 Installation

### Via ClawHub (Recommended)
```bash
clawhub install vision-sandbox
```

### For Local Development
```bash
git clone https://github.com/johanesalxd/vision-sandbox.git
cd vision-sandbox
uv sync
```

## 📖 Quick Start

Run a vision task using the CLI:
```bash
uv run vision-sandbox --image "sample/how-many-fingers.png" --prompt "Count the fingers."
```

### Example: Visual Reasoning
```bash
uv run vision-sandbox --image "sample/how-many-fingers.png" --prompt "Count the number of fingers on this hand. Use code execution to identify the bounding box for each finger and return the total count."
```
**Result:** The model writes Python code to define bounding boxes for each digit, ensuring an accurate count rather than a visual guess.

![Verification Output](sample/sandbox_output_0_2.png)

## 🤖 OpenCode Integration

Vision Sandbox is a powerful companion for **OpenCode**.

### Installation for OpenCode
1. **Global Installation:**
   Copy `SKILL.md` to your global OpenCode skills directory:
   ```bash
   mkdir -p ~/.config/opencode/skills/vision-sandbox
   cp SKILL.md ~/.config/opencode/skills/vision-sandbox/SKILL.md
   ```

2. **Project Installation:**
   If you want the skill available only for a specific project:
   ```bash
   mkdir -p .opencode/skills/vision-sandbox
   cp SKILL.md .opencode/skills/vision-sandbox/SKILL.md
   ```

### Example Interaction
> "Hey OpenCode, run the `vision-sandbox` skill on this screenshot to find the exact padding of the login card, then update `styles.css` accordingly."

## 🧑‍💻 Development

### Linting & Formatting
This project uses `ruff` for code quality.
```bash
uv run ruff format .
uv run ruff check --fix .
```

### Running Tests
```bash
uv run pytest
```

## 📜 License
MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "johanesalxd",
  "slug": "vision-sandbox",
  "displayName": "Vision Sandbox",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1769934576198,
    "commit": "https://github.com/clawdbot/skills/commit/a13254e7bf33283b6630f3f20e4a8175aac16e06"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1769907739358,
      "commit": "https://github.com/clawdbot/skills/commit/b7548b8f418f59beb97f5dabefbdf53531b9b9e2"
    }
  ]
}
```

### main.py

```python
from scripts.vision_executor import main

if __name__ == "__main__":
    main()
```

### pyproject.toml

```toml
[project]
name = "vision-sandbox"
version = "1.0.0"
description = "Agentic Vision via Gemini's native Code Execution sandbox"
readme = "README.md"
authors = [{name = "Jo"}]
repository = "https://github.com/johanesalxd/vision-sandbox"
requires-python = ">=3.11"
dependencies = [
    "google-genai>=1.0.0",
]

[project.scripts]
vision-sandbox = "scripts.vision_executor:main"

[tool.hatch.build.targets.wheel]
packages = ["scripts"]

[tool.ruff]
line-length = 88
target-version = "py311"

[tool.ruff.lint]
select = ["E", "F", "I"] # standard + imports

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[dependency-groups]
dev = [
    "ruff>=0.14.14",
]
```

### scripts/__init__.py

```python
```

### scripts/vision_executor.py

```python
import argparse
import os
import sys
from pathlib import Path

from google import genai
from google.genai import types


def run_vision_sandbox(image_path, prompt, model_id="gemini-3-flash-preview"):
    """
    Executes a vision task using Gemini's native code execution sandbox.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("Error: GEMINI_API_KEY not found in environment.")
        sys.exit(1)

    image_file = Path(image_path)
    if not image_file.exists():
        print(f"Error: Image file not found at {image_path}")
        sys.exit(1)

    client = genai.Client(api_key=api_key)

    # Load image
    with open(image_path, "rb") as f:
        image_data = f.read()

    mime_type = (
        "image/jpeg" if image_file.suffix.lower() in [".jpg", ".jpeg"] else "image/png"
    )
    image_part = types.Part.from_bytes(data=image_data, mime_type=mime_type)

    # Configure model with code execution
    config = types.GenerateContentConfig(
        tools=[types.Tool(code_execution=types.ToolCodeExecution())],
        temperature=0.0,
    )

    print(f"--- Sending request to {model_id} ---")

    try:
        response = client.models.generate_content(
            model=model_id, contents=[prompt, image_part], config=config
        )
    except Exception as e:
        print(f"Error during API call: {e}")
        sys.exit(1)

    if not response.candidates:
        print("No candidates returned from model.")
        return

    # Process response parts
    for part in response.candidates[0].content.parts:
        if part.executable_code:
            print("\n--- SANDBOX CODE ---")
            print(f"```python\n{part.executable_code.code}\n```")

        if part.code_execution_result:
            print("\n--- SANDBOX OUTPUT ---")
            print(f"```\n{part.code_execution_result.output}\n```")

        if part.text:
            print("\n--- MODEL RESPONSE ---")
            print(part.text)

    # Extract inline images if generated
    for i, candidate in enumerate(response.candidates):
        for j, part in enumerate(candidate.content.parts):
            if hasattr(part, "inline_data") and part.inline_data:
                out_path = f"sandbox_output_{i}_{j}.png"
                with open(out_path, "wb") as f:
                    f.write(part.inline_data.data)
                print(f"\nMEDIA: {os.path.abspath(out_path)}")


def main():
    parser = argparse.ArgumentParser(
        description="Vision Sandbox: Gemini Agentic Vision Executor"
    )
    parser.add_argument("-i", "--image", required=True, help="Path to input image")
    parser.add_argument(
        "-p", "--prompt", required=True, help="Instruction for the model"
    )
    parser.add_argument(
        "-m", "--model", default="gemini-3-flash-preview", help="Model ID"
    )

    args = parser.parse_args()
    run_vision_sandbox(args.image, args.prompt, args.model)


if __name__ == "__main__":
    main()
```

