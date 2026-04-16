---
name: nim
description: >
  Invoke various LLMs (GLM-5, Kimi-k2.5, Llama 3.1, etc.) via NVIDIA NIM API 
  to save main agent tokens and leverage specialized model capabilities.
---

# NVIDIA NIM Skill for OpenClaw

This skill allows OpenClaw to delegate tasks to external models hosted on the NVIDIA NIM platform.

## Setup

1. **Get API Key**: Register at [build.nvidia.com](https://build.nvidia.com) and get your `nvapi-...` key.
2. **Set Environment Variable**:
   ```bash
   export NVIDIA_API_KEY="your_api_key_here"
   ```

## Usage

### Direct Command
```bash
python3 scripts/nim_call.py <model_alias> "<prompt>"
```

### Supported Aliases
- `glm5`: Zhipu AI GLM-5
- `kimi`: Moonshot Kimi-k2.5
- `r1`: DeepSeek R1 (Llama-8B Distill)
- `llama`: Llama 3.1 405B
- `phi`: Microsoft Phi-4

## Integration with CLAUDE.md
Add this to your project's `CLAUDE.md`:
```markdown
- /nim <model> <prompt>: Call NVIDIA NIM models.
```

## [Additional Markdown]

### README.md

# OpenClaw NVIDIA NIM Skill

🚀 **Token-Saving Superpower for OpenClaw/Claude Code**

This skill integrates the **NVIDIA NIM (Inference Microservices)** platform into your OpenClaw environment. It allows you to "outsource" heavy tasks like summarization, long-form explanation, or deep reasoning to specialized models (GLM-5, Kimi-k2.5, DeepSeek R1, etc.) for FREE, saving up to 90%+ of your main agent's context tokens.

## 🌟 Features

- **Multi-Model Support**: Switch between top Chinese and Global models instantly.
- **Zero Dependencies**: Pure Python implementation using `urllib`.
- **Token Efficiency**: Keeps your main conversation lean by handling long inputs/outputs externally.

## 📦 Installation

1. Clone this repo into your `skills/` directory.
2. Get your free API Key from [NVIDIA Build](https://build.nvidia.com/).
3. Add `export NVIDIA_API_KEY="your-key"` to your `.zshrc` or `.bashrc`.

## 🛠 Usage

In your OpenClaw session:
> "Use /nim with kimi to summarize this long file: [path]"

Or via CLI:
```bash
python3 scripts/nim_call.py kimi "Summarize the history of AI"
```

## 📜 License
MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "d-wwei",
  "slug": "openclaw-nim-skill",
  "displayName": "NVIDIA NIM Skill",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771828356203,
    "commit": "https://github.com/openclaw/skills/commit/8fd7c9789f0471c20368d63fbcbf33a79f8ff22c"
  },
  "history": []
}
```

### scripts/nim_call.py

```python
import urllib.request
import json
import ssl
import sys
import os

def call_nim(model_alias, prompt):
    # 模型映射表
    MODEL_MAP = {
        "glm5": "z-ai/glm5",
        "kimi": "moonshotai/kimi-k2.5",
        "minimax": "minimaxai/minimax-m2.1",
        "llama": "meta/llama-3.1-405b-instruct",
        "phi": "microsoft/phi-4-mini-instruct",
        "r1": "deepseek-ai/deepseek-r1-distill-llama-8b"
    }
    
    model_id = MODEL_MAP.get(model_alias.lower(), model_alias)
    
    # 从环境变量读取 API Key
    api_key = os.getenv("NVIDIA_API_KEY")
    if not api_key:
        return "Error: NVIDIA_API_KEY not found in environment variables."
        
    url = "https://integrate.api.nvidia.com/v1/chat/completions"
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    data = {
        "model": model_id,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.7,
        "max_tokens": 2048
    }
    
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    try:
        req = urllib.request.Request(url, data=json.dumps(data).encode(), headers=headers)
        with urllib.request.urlopen(req, context=ctx) as response:
            result = json.loads(response.read().decode())
            return result['choices'][0]['message']['content']
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python3 nim_call.py <model_alias> <prompt>")
    else:
        alias = sys.argv[1]
        task = " ".join(sys.argv[2:])
        print(call_nim(alias, task))
```

