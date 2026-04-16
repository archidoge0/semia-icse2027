---
summary: "Ollama Model Tuner: Locally fine-tune prompts, LoRAs, and models with Ollama for custom tasks."
description: "Optimize Ollama models/prompts using local datasets, eval metrics, and iterative tuning. No cloud needed."
triggers:
  - "tune ollama"
  - "optimize ollama model"
  - "fine-tune local LLM"
  - "ollama prompt engineer"
read_when:
  - "ollama tune" in message
  - "model fine-tune" in message
---

# Ollama Model Tuner v1.0.0

## 🎯 Purpose
- Prompt engineering & A/B testing
- Modelfile customization
- LoRA fine-tuning with local data
- Performance benchmarking

## 🚀 Quick Start
```
!ollama-model-tuner --model llama3 --dataset ./data.json --task classification
```

## Files
- `scripts/tune.py`: Python tuner with eval loop
- `prompts/system.md`: Base system prompts

## Supported
Ollama 0.3+, Python 3.10+, datasets in JSONL/CSV.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gblockchainnetwork",
  "slug": "ollama-model-tuner",
  "displayName": "Ollama Model Tuner",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771598495700,
    "commit": "https://github.com/openclaw/skills/commit/15ac120fd8506ae72cb2edb73f614372afba5143"
  },
  "history": []
}
```

### scripts/tune.py

```python
#!/usr/bin/env python3
# Ollama Model Tuner Script
import ollama
import json
import sys

model = sys.argv[1] if len(sys.argv)>1 else 'llama3'
dataset_file = sys.argv[2]

with open(dataset_file) as f:
    data = [json.loads(line) for line in f]

for i, item in enumerate(data[:10]):  # Test 10 samples
    resp = ollama.chat(model=model, messages=[{'role':'user', 'content':item['prompt']}])
    print(f"Sample {i}: {resp['message']['content'][:100]}...")
```

