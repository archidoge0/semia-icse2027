# Denario Skill

Wraps the **Denario** framework to automate the scientific research process. Handles environment setup and Z.ai integration automatically.

**Engine:** `scripts/wrapper.sh`
**Working Directory:** `./` (Skill Root)

---

## Trigger Phrases

| Phrase | Action |
|--------|--------|
| **"Denario idea"** | Generate research ideas (Maker/Hater loop). |
| **"Denario methods"** | Develop methodology. |
| **"Denario results"** | Generate results and analysis. |
| **"Denario paper"** | Compile full paper. |
| **"Denario citations"** | Manage citations. |

---

## Usage Guide

### 1. Generating an Idea
> **User:** "Denario idea"
> **Bot:** Runs the wrapper script to execute `test_denario.py`. First run will auto-install dependencies.

### 2. Full Pipeline
> **User:** "Denario methods", then "Denario results", then "Denario paper"
> **Bot:** Progresses through the research stages.

---

## Configuration

**API Key Required:**
You must set your Z.ai/Zhipu API key in Clawdbot's environment:
```bash
clawdbot config set env.OPENAI_API_KEY <your-key>
```

**Environment:**
Creates and manages a virtualenv at `~/.denario_skill_env` automatically.

## [Additional Markdown]

### SETUP.md

# Setup Guide for Denario Skill

This skill allows Clawdbot to run the Denario autonomous research pipeline.

## Prerequisites

1.  **Python 3.10+**: Ensure Python is installed.
2.  **Denario Environment**: You must have a Python virtual environment with \`denario\` installed.
    ```bash
    python3 -m venv ~/denario_env
    source ~/denario_env/bin/activate
    pip install denario
    ```
3.  **Project Directory**: The skill expects a working directory at \`~/denario_test\` containing your test scripts (\`test_denario.py\`, etc.).

## Configuration

The skill is pre-configured to use:
- **Python:** \`/Users/speed/denario_env/bin/python\`
- **Work Dir:** \`/Users/speed/denario_test\`

If your paths differ, update the \`SKILL.md\` file locally.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jmanhype",
  "slug": "denario-skill",
  "displayName": "Denario (Autonomous Research Pipeline)",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770156685043,
    "commit": "https://github.com/clawdbot/skills/commit/17ad51c5a31484878f9b800119804b5548247bff"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "denario-skill",
  "version": "1.0.0",
  "description": "Autonomous Research Pipeline (ARP) using Denario framework",
  "main": "SKILL.md",
  "keywords": [
    "research",
    "science",
    "autonomous",
    "agent",
    "denario"
  ],
  "author": "Speed",
  "license": "ISC",
  "files": [
    "SKILL.md",
    "SETUP.md",
    "scripts"
  ]
}
```

### scripts/test_citations.py

```python
import os
import sys
import time

# Add TinyTeX to PATH
os.environ["PATH"] = f"{os.environ['HOME']}/Library/TinyTeX/bin/universal-darwin:" + os.environ["PATH"]

# Set API credentials
if not os.environ.get("OPENAI_API_KEY"): print("Warning: OPENAI_API_KEY not set");
os.environ["OPENAI_BASE_URL"] = "https://open.bigmodel.cn/api/coding/paas/v4"
os.environ["PERPLEXITY_API_KEY"] = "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"

# Monkey-patch for rate limits
from langchain_openai import ChatOpenAI
_original_invoke = ChatOpenAI.invoke
_original_stream = ChatOpenAI.stream
def _patched_invoke(self, *args, **kwargs):
    time.sleep(2)
    return _original_invoke(self, *args, **kwargs)
def _patched_stream(self, *args, **kwargs):
    time.sleep(2)
    return _original_stream(self, *args, **kwargs)
ChatOpenAI.invoke = _patched_invoke
ChatOpenAI.stream = _patched_stream

from denario import Denario
from denario.llm import LLM

glm = LLM(name="glm-4.7", max_output_tokens=16384, temperature=0.7)

print("=== Loading Denario project ===")
d = Denario(project_dir="./denario_output", clear_project_dir=False)

print("\n=== Regenerating paper WITH citations ===")
d.get_paper(llm=glm, journal="NeurIPS", add_citations=True)

print("\n=== Done! Check paper_v3_citations.pdf ===")
```

### scripts/test_denario.py

```python
import os
import sys
import time

# Set API credentials for Zhipu
if not os.environ.get("OPENAI_API_KEY"): print("Warning: OPENAI_API_KEY not set");
os.environ["OPENAI_BASE_URL"] = "https://open.bigmodel.cn/api/coding/paas/v4"

# Monkey-patch langchain to add delays
from langchain_openai import ChatOpenAI

_original_invoke = ChatOpenAI.invoke
_original_stream = ChatOpenAI.stream

def _patched_invoke(self, *args, **kwargs):
    time.sleep(2)  # Rate limit delay
    return _original_invoke(self, *args, **kwargs)

def _patched_stream(self, *args, **kwargs):
    time.sleep(2)  # Rate limit delay
    return _original_stream(self, *args, **kwargs)

ChatOpenAI.invoke = _patched_invoke
ChatOpenAI.stream = _patched_stream
print("Applied 2s rate limit delay to LLM calls")

from denario import Denario
from denario.llm import LLM

# Create GLM model definition
glm = LLM(name="glm-4.5-air", max_output_tokens=8192, temperature=0.7)

# Initialize project
print("\n=== Initializing Denario ===")
d = Denario(project_dir="./denario_output", clear_project_dir=True)

# Set data description
data_description = """
## Dataset: Multi-Agent AI System Performance Metrics

Performance metrics from distributed multi-agent AI on heterogeneous hardware.

### Variables:
- response_latency_ms: Time to first token
- tokens_per_second: Generation throughput  
- model_size_b: Model size (billions)
- hardware_type: GPU (3090, A100, H100)
- quantization: fp16, int8, int4

### Research Question:
Predict optimal model routing based on task complexity and hardware.

### Sample: 50,000 runs, 12 configurations
"""

print("=== Setting Data Description ===")
d.set_data_description(data_description)

print("\n=== Generating Research Idea with GLM-4.5-air ===")
print("(This will take a few minutes due to rate limiting...)")
d.get_idea(mode="fast", llm=glm)

print("\n\n=== Generated Idea ===")
d.show_idea()
```

### scripts/test_method.py

```python
import os
import sys
import time

# Set API credentials for Zhipu
if not os.environ.get("OPENAI_API_KEY"): print("Warning: OPENAI_API_KEY not set");
os.environ["OPENAI_BASE_URL"] = "https://open.bigmodel.cn/api/coding/paas/v4"

# Monkey-patch langchain to add delays
from langchain_openai import ChatOpenAI

_original_invoke = ChatOpenAI.invoke
_original_stream = ChatOpenAI.stream

def _patched_invoke(self, *args, **kwargs):
    time.sleep(2)
    return _original_invoke(self, *args, **kwargs)

def _patched_stream(self, *args, **kwargs):
    time.sleep(2)
    return _original_stream(self, *args, **kwargs)

ChatOpenAI.invoke = _patched_invoke
ChatOpenAI.stream = _patched_stream
print("Applied 2s rate limit delay")

from denario import Denario
from denario.llm import LLM

# Use GLM-4.7 this time for methodology
glm = LLM(name="glm-4.7", max_output_tokens=16384, temperature=0.7)

print("\n=== Loading existing Denario project ===")
d = Denario(project_dir="./denario_output", clear_project_dir=False)

print("\n=== Generating Methodology with GLM-4.7 ===")
print("(This will take several minutes...)")
d.get_method(mode="fast", llm=glm)

print("\n\n=== Generated Methodology ===")
d.show_method()
```

### scripts/test_paper.py

```python
import os
import sys
import time

# Add TinyTeX to PATH
os.environ["PATH"] = f"{os.environ['HOME']}/Library/TinyTeX/bin/universal-darwin:" + os.environ["PATH"]

# Set API credentials for Zhipu
if not os.environ.get("OPENAI_API_KEY"): print("Warning: OPENAI_API_KEY not set");
os.environ["OPENAI_BASE_URL"] = "https://open.bigmodel.cn/api/coding/paas/v4"

# Monkey-patch langchain to add delays
from langchain_openai import ChatOpenAI

_original_invoke = ChatOpenAI.invoke
_original_stream = ChatOpenAI.stream

def _patched_invoke(self, *args, **kwargs):
    time.sleep(2)
    return _original_invoke(self, *args, **kwargs)

def _patched_stream(self, *args, **kwargs):
    time.sleep(2)
    return _original_stream(self, *args, **kwargs)

ChatOpenAI.invoke = _patched_invoke
ChatOpenAI.stream = _patched_stream
print("Applied 2s rate limit delay")

from denario import Denario
from denario.llm import LLM

# GLM-4.7 for paper generation
glm = LLM(name="glm-4.7", max_output_tokens=16384, temperature=0.7)

print("\n=== Loading existing Denario project ===")
d = Denario(project_dir="./denario_output", clear_project_dir=False)

# Set mock results
mock_results = """
## Experimental Results

### Dataset: 50,000 inference runs across 12 configurations

### DATCER Performance
| Metric | Value |
|--------|-------|
| Model Size MAE | 2.3B |
| Quantization Acc | 87.4% |
| Optimality Gap | 8.2% |

### Improvements vs Baseline
- Latency: -34%
- Throughput: +28%  
- Cost: -41%

DATCER achieved near-oracle performance on 91.8% of test cases.
"""
d.set_results(mock_results)

print("\n=== Generating NeurIPS Paper with GLM-4.7 ===")
print("(This will take several minutes...)")
d.get_paper(llm=glm, journal="NeurIPS")

print("\n=== Paper generation complete! ===")
print("Check ~/denario_test/denario_output/paper_output/ for LaTeX files")
```

### scripts/test_results.py

```python
import os
import sys
import time

# Set API credentials for Zhipu
if not os.environ.get("OPENAI_API_KEY"): print("Warning: OPENAI_API_KEY not set");
os.environ["OPENAI_BASE_URL"] = "https://open.bigmodel.cn/api/coding/paas/v4"

# Monkey-patch langchain to add delays
from langchain_openai import ChatOpenAI

_original_invoke = ChatOpenAI.invoke
_original_stream = ChatOpenAI.stream

def _patched_invoke(self, *args, **kwargs):
    time.sleep(2)
    return _original_invoke(self, *args, **kwargs)

def _patched_stream(self, *args, **kwargs):
    time.sleep(2)
    return _original_stream(self, *args, **kwargs)

ChatOpenAI.invoke = _patched_invoke
ChatOpenAI.stream = _patched_stream
print("Applied 2s rate limit delay")

from denario import Denario
from denario.llm import LLM

# GLM models for different agents
glm47 = LLM(name="glm-4.7", max_output_tokens=16384, temperature=0.7)
glm46 = LLM(name="glm-4.6", max_output_tokens=16384, temperature=0.5)

print("\n=== Loading existing Denario project ===")
d = Denario(project_dir="./denario_output", clear_project_dir=False)

print("\n=== Generating Results with GLM-4.7/4.6 ===")
print("(This may take several minutes - uses multi-agent system...)")
d.get_results(
    engineer_model=glm47,
    researcher_model=glm46,
    planner_model=glm47,
    plan_reviewer_model=glm46,
    orchestration_model=glm47,
    formatter_model=glm46,
    max_n_attempts=5,
    max_n_steps=4
)

print("\n\n=== Generated Results ===")
d.show_results()
```

### scripts/wrapper.sh

```shell
#!/bin/bash
set -e

# Configuration
SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SCRIPTS_DIR="$SKILL_DIR/scripts"
VENV_DIR="$HOME/.denario_skill_env"

# 1. Environment Setup
if [ ! -d "$VENV_DIR" ]; then
    echo "First run: Creating Denario environment in $VENV_DIR..."
    python3 -m venv "$VENV_DIR"
    echo "Installing dependencies (this may take a few minutes)..."
    "$VENV_DIR/bin/pip" install -q denario langchain-openai
    echo "Environment ready."
fi

# 2. Check API Key
if [ -z "$OPENAI_API_KEY" ]; then
    echo "❌ Error: OPENAI_API_KEY is not set."
    echo "Please set it for Z.ai/Zhipu access via Clawdbot config:"
    echo "  clawdbot config set env.OPENAI_API_KEY <your-key>"
    exit 1
fi

# 3. Execute Command
COMMAND=$1
shift

case $COMMAND in
    idea)
        SCRIPT="test_denario.py"
        ;;
    methods)
        SCRIPT="test_method.py"
        ;;
    results)
        SCRIPT="test_results.py"
        ;;
    paper)
        SCRIPT="test_paper.py"
        ;;
    citations)
        SCRIPT="test_citations.py"
        ;;
    *)
        echo "Usage: $0 {idea|methods|results|paper|citations}"
        exit 1
        ;;
esac

echo "🚀 Running Denario: $COMMAND"
# Run with unbuffered output
"$VENV_DIR/bin/python" -u "$SCRIPTS_DIR/$SCRIPT" "$@"
```

