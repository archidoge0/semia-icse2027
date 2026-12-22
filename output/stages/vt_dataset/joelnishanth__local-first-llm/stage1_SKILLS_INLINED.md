---
name: local-first-llm
description: "Routes LLM requests to a local model (Ollama, LM Studio, llamafile) before falling back to cloud APIs. Tracks token savings and cost avoidance in a persistent dashboard. Use when: (1) user asks to run a task with a local model first, (2) user wants to reduce cloud API costs or keep requests private, (3) user asks to see their token savings or LLM routing dashboard, (4) any request where local-vs-cloud routing should be decided automatically. Supports Ollama, LM Studio, and llamafile as local providers."
metadata: { "openclaw": { "emoji": "🏠", "requires": { "bins": ["python3"] }, "install": [] } }
---

# Local-First LLM

Route requests to a local LLM first; fall back to cloud only when necessary. Track every decision to show real token and cost savings.

## Quick Start

### 1. Check if a local LLM is running

```bash
python3 skills/local-first-llm/scripts/check_local.py
```

Returns JSON: `{ "any_available": true, "best": { "provider": "ollama", "models": [...] } }`

### 2. Route a request

```bash
python3 skills/local-first-llm/scripts/route_request.py \
  --prompt "Summarize this meeting transcript" \
  --tokens 800 \
  --local-available \
  --local-provider ollama
```

Returns: `{ "decision": "local", "reason": "...", "complexity_score": -1 }`

### 3. Log the outcome

After executing the request, record it:

```bash
python3 skills/local-first-llm/scripts/track_savings.py log \
  --tokens 800 \
  --model gpt-4o \
  --routed-to local
```

### 4. Show the dashboard

```bash
python3 skills/local-first-llm/scripts/dashboard.py
```

---

## Full Routing Workflow

```
┌─────────────────────────────────────────────────────┐
│  1. check_local.py  →  is a local provider running? │
│                                                      │
│  2. route_request.py  →  local or cloud?             │
│     - sensitivity check  (private data → local)      │
│     - complexity score   (high score → cloud)        │
│     - availability gate  (no local → cloud)          │
│                                                      │
│  3. Execute with the chosen provider                 │
│                                                      │
│  4. track_savings.py log  →  record the outcome      │
│                                                      │
│  5. dashboard.py  →  show cumulative savings         │
└─────────────────────────────────────────────────────┘
```

---

## Routing Rules (Summary)

| Condition                                                                     | Route    |
| ----------------------------------------------------------------------------- | -------- |
| No local provider available                                                   | ☁️ Cloud |
| Prompt contains sensitive data (`password`, `secret`, `api key`, `ssn`, etc.) | 🏠 Local |
| Complexity score ≥ 3                                                          | ☁️ Cloud |
| Complexity score < 3                                                          | 🏠 Local |

For full scoring details, see [references/routing-logic.md](references/routing-logic.md).

---

## Executing with a Local Provider

Once `route_request.py` returns `"decision": "local"`, send the request:

### Ollama

```bash
curl http://localhost:11434/api/generate \
  -d '{"model": "llama3.2", "prompt": "YOUR_PROMPT", "stream": false}'
```

### LM Studio / llamafile (OpenAI-compatible)

```bash
curl http://localhost:1234/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "local-model", "messages": [{"role": "user", "content": "YOUR_PROMPT"}]}'
```

---

## Dashboard

The dashboard reads from `~/.openclaw/local-first-llm/savings.json` (auto-created).

```
┌─────────────────────────────────────────┐
│    🧠  Local-First LLM — Dashboard      │
├─────────────────────────────────────────┤
│  Local LLM:  ✅  ollama (llama3.2...)   │
├─────────────────────────────────────────┤
│  Total requests:         42             │
│  Routed locally:         31  (73.8%)    │
│  Routed to cloud:        11             │
├─────────────────────────────────────────┤
│  Tokens saved:       84,200             │
│  Cost saved:           $0.4210          │
└─────────────────────────────────────────┘
```

Reset savings data:

```bash
python3 skills/local-first-llm/scripts/track_savings.py reset
```

---

## Additional References

- **Routing scoring details**: [references/routing-logic.md](references/routing-logic.md)
- **Local provider setup** (Ollama, LM Studio, llamafile): [references/local-providers.md](references/local-providers.md)
- **Token estimation & cloud cost table**: [references/token-estimation.md](references/token-estimation.md)

## [Additional Markdown]

### references/local-providers.md

# Local LLM Provider Setup

## Ollama (Recommended)

**Install**

```bash
# macOS
brew install ollama

# Linux
curl -fsSL https://ollama.ai/install.sh | sh
```

**Start server**

```bash
ollama serve
```

**Pull recommended models**

```bash
ollama pull llama3.2          # 3B — fast, great for simple tasks
ollama pull mistral           # 7B — good balance of speed/quality
ollama pull deepseek-r1:7b    # 7B — strong reasoning
ollama pull nomic-embed-text  # embeddings
```

**Test**

```bash
curl http://localhost:11434/api/generate \
  -d '{"model":"llama3.2","prompt":"Hello","stream":false}'
```

---

## LM Studio

Download from https://lmstudio.ai

1. Install and launch LM Studio
2. Download a model from the Discover tab
3. Go to **Local Inference Server** → click **Start**
4. Default: `http://localhost:1234` (OpenAI-compatible)

**Test**

```bash
curl http://localhost:1234/v1/models
```

---

## llamafile

Download from https://github.com/Mozilla-Ocho/llamafile/releases

```bash
chmod +x phi-2.Q4_K_M.llamafile
./phi-2.Q4_K_M.llamafile --server --nobrowser --port 8080
```

**Test**

```bash
curl http://localhost:8080/v1/models
```

---

## Model Selection Guide

| Use Case             | Recommended Model | Provider  |
| -------------------- | ----------------- | --------- |
| Quick Q&A / chat     | `llama3.2:3b`     | Ollama    |
| Summarization        | `mistral:7b`      | Ollama    |
| Code tasks           | `deepseek-r1:7b`  | Ollama    |
| Reasoning / analysis | `deepseek-r1:14b` | Ollama    |
| Low-memory host      | `phi-2`           | llamafile |

---

## Checking Provider Status

Run `check_local.py` to see what's running:

```bash
python3 skills/local-first-llm/scripts/check_local.py
```

Example output:

```json
{
  "any_available": true,
  "best": {
    "provider": "ollama",
    "url": "http://localhost:11434",
    "models": ["llama3.2", "mistral"]
  },
  "providers": [
    { "available": true, "provider": "ollama", "models": ["llama3.2", "mistral"] },
    { "available": false, "provider": "lm-studio", "models": [] },
    { "available": false, "provider": "llamafile", "models": [] }
  ]
}
```

### references/routing-logic.md

# Routing Decision Logic

## Complexity Scoring

Each request is scored before routing. Higher = more complex = prefer cloud.

| Factor                                                                                                                                                                                   | Score Change |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------ |
| Keyword match: `analyze`, `synthesize`, `compare`, `reason`, `architecture`, `code review`, `multi-step`, `evaluate`, `critique`, `refactor`, `design`, `implement`, `debug`, `strategy` | +2 per match |
| Keyword match: `summarize`, `translate`, `list`, `what is`, `define`, `explain briefly`, `convert`, `format`, `reformat`, `spell check`                                                  | −1 per match |
| Token count > 4,000                                                                                                                                                                      | +2           |
| Token count < 500                                                                                                                                                                        | −1           |

## Decision Tree

```
Is a local provider available?
  → No  → ☁️  Cloud  ("No local LLM provider is running")

  → Yes → Does prompt contain sensitive keywords?
            → Yes → 🏠 Local  ("Contains sensitive data — routing locally for privacy")

            → No  → complexity score ≥ 3?
                      → Yes → ☁️  Cloud  ("High complexity — routing to cloud")
                      → No  → 🏠 Local   ("Simple/moderate — local model sufficient")
```

## Sensitivity Keywords

Any of these in the prompt forces local routing regardless of complexity:

```
password  secret  private  confidential  internal
ssn  api key  token  credential  salary  medical
```

## Adjusting Thresholds

To change the cloud-routing threshold, edit `scripts/route_request.py`:

- `complexity >= 3` → raise number to send more to local, lower to send more to cloud
- Add keywords to `COMPLEX_KEYWORDS` / `SIMPLE_KEYWORDS` / `SENSITIVE_KEYWORDS` lists

## Supported Local Providers (priority order)

| Provider  | Port  | Detection URL                     |
| --------- | ----- | --------------------------------- |
| Ollama    | 11434 | `http://localhost:11434/api/tags` |
| LM Studio | 1234  | `http://localhost:1234/v1/models` |
| llamafile | 8080  | `http://localhost:8080/v1/models` |

The first provider that responds is used as `"best"`.

### references/token-estimation.md

# Token Estimation & Cloud Cost Reference

## Quick Estimation

Rule of thumb: **~4 characters = 1 token** (English prose).

| Content                     | Approx. Tokens |
| --------------------------- | -------------- |
| Short question (< 20 words) | 20–40          |
| Paragraph (100 words)       | 130            |
| One page (500 words)        | 650            |
| Meeting transcript (1h)     | 5,000–15,000   |
| Small code file (100 lines) | 300–800        |
| Large code file (500 lines) | 1,500–4,000    |

## Context Window Limits (Common Local Models)

| Model           | Context Window |
| --------------- | -------------- |
| llama3.2:3b     | 128K tokens    |
| mistral:7b      | 32K tokens     |
| deepseek-r1:7b  | 128K tokens    |
| deepseek-r1:14b | 128K tokens    |
| phi-2           | 2K tokens      |
| llama3.1:8b     | 128K tokens    |

## Cloud Cost Reference (per 1K tokens, blended input+output avg)

| Model             | Blended $/1K |
| ----------------- | ------------ |
| gpt-4o            | $0.0050      |
| gpt-4o-mini       | $0.000225    |
| claude-3-5-sonnet | $0.0090      |
| claude-3-5-haiku  | $0.0010      |
| claude-3-opus     | $0.0450      |
| gemini-1.5-pro    | $0.00175     |
| gemini-1.5-flash  | $0.000125    |

> Prices as of early 2026; verify at provider pricing pages.
> `track_savings.py` uses these blended rates. Pass `--model MODEL` to log with the correct rate.

## Cost Savings Example

Routing 100 requests of ~1,000 tokens each to local instead of gpt-4o:

```
100 requests × 1,000 tokens × $0.005/1K = $0.50 saved
```

Over a month of 2,000 daily requests that could go local:

```
2,000 × 1,000 tokens × $0.005/1K × 30 days = $300/month saved
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "joelnishanth",
  "slug": "local-first-llm",
  "displayName": "Local-First LLM",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771972009391,
    "commit": "https://github.com/openclaw/skills/commit/8476e01aee2da823742ab16828a318960d070370"
  },
  "history": []
}
```

### scripts/check_local.py

```python
#!/usr/bin/env python3
"""Check which local LLM providers are running and return the best available one.

Output (JSON):
  { "any_available": bool, "best": { provider, url, models } | null, "providers": [...] }
"""
import json
import urllib.request
import urllib.error
import urllib.parse

PROVIDERS = [
    {"name": "ollama", "url": "http://localhost:11434/api/tags"},
    {"name": "lm-studio", "url": "http://localhost:1234/v1/models"},
    {"name": "llamafile", "url": "http://localhost:8080/v1/models"},
]


def check_provider(p: dict) -> dict:
    try:
        with urllib.request.urlopen(p["url"], timeout=2) as resp:
            data = json.loads(resp.read())
        if p["name"] == "ollama":
            models = [m["name"] for m in data.get("models", [])]
        else:
            models = [m["id"] for m in data.get("data", [])]
        # Strip path entirely to get scheme+host+port only
        parsed = urllib.parse.urlparse(p["url"])
        base_url = f"{parsed.scheme}://{parsed.netloc}"
        return {"available": True, "provider": p["name"], "url": base_url, "models": models}
    except Exception:
        return {"available": False, "provider": p["name"], "models": []}


results = [check_provider(p) for p in PROVIDERS]
available = [r for r in results if r["available"]]

print(json.dumps({
    "any_available": len(available) > 0,
    "best": available[0] if available else None,
    "providers": results,
}))
```

### scripts/dashboard.py

```python
#!/usr/bin/env python3
"""Print a terminal dashboard showing local LLM status and cumulative token savings."""
import json
import os
import subprocess
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PY = sys.executable


def run(args: list) -> dict:
    try:
        result = subprocess.run(
            [PY] + args, capture_output=True, text=True, timeout=5
        )
        return json.loads(result.stdout) if result.returncode == 0 and result.stdout.strip() else {}
    except Exception:
        return {}


local = run([f"{SCRIPT_DIR}/check_local.py"])
savings = run([f"{SCRIPT_DIR}/track_savings.py", "summary"])

W = 45  # box width

def row(label: str, value: str) -> str:
    # 2 + 22 + 21 = 45 = W, keeping content flush with box edges
    content = f"  {label:<22}{value:>21}"
    return f"│{content}│"

def divider() -> str:
    return "├" + "─" * W + "┤"

def top() -> str:
    return "┌" + "─" * W + "┐"

def bottom() -> str:
    return "└" + "─" * W + "┘"

def title(text: str) -> str:
    padded = text.center(W)
    return f"│{padded}│"


print()
print(top())
print(title("🧠  Local-First LLM  ·  Dashboard"))
print(divider())

# Local LLM status
if local.get("any_available"):
    best = local["best"]
    models = best.get("models", [])
    model_str = models[0] if models else "unknown"
    if len(model_str) > 16:
        model_str = model_str[:13] + "..."
    status = f"✅  {best['provider']} ({model_str})"
else:
    status = "❌  Not running"
label = "Local LLM:"
content = f"  {label:<12}{status}"
# Use ljust with a byte-width-safe length (emoji chars are wide; keep it simple)
print(f"│  {label:<12}{status:<{W - 14}}│")

# Available models (up to 3)
if local.get("any_available"):
    models = local["best"].get("models", [])
    for m in models[:3]:
        display = m if len(m) <= W - 6 else m[:W - 9] + "..."
        print(f"│    · {display:<{W - 6}}│")

print(divider())

# Request counts
total = savings.get("total_requests", 0)
local_req = savings.get("local_requests", 0)
cloud_req = savings.get("cloud_requests", 0)
pct = savings.get("pct_local", 0.0)

print(row("Total requests:", str(total)))
print(row("Routed locally:", f"{local_req}  ({pct}%)"))
print(row("Routed to cloud:", str(cloud_req)))
print(divider())

# Savings
tokens_saved = savings.get("tokens_saved", 0)
cost_saved = savings.get("cost_saved_usd", 0.0)

print(row("Tokens saved:", f"{tokens_saved:,}"))
print(row("Cost saved (USD):", f"${cost_saved:.4f}"))
print(bottom())
print()

if total == 0:
    print("  No requests tracked yet. Start routing requests with this skill.")
    print("  Run: python3 skills/local-first-llm/scripts/track_savings.py --help")
    print()
```

### scripts/route_request.py

```python
#!/usr/bin/env python3
"""Decide whether to route an LLM request to a local provider or the cloud.

Usage:
  python3 route_request.py --prompt "..." [--tokens N]
    [--local-available] [--local-provider NAME] [--sensitive]

Output (JSON):
  { "decision": "local"|"cloud", "reason": str, "complexity_score": int,
    "sensitive": bool, "estimated_tokens": int, "local_provider": str|null }
"""
import argparse
import json

# Keywords that raise/lower complexity score
COMPLEX_KEYWORDS = [
    "analyze", "synthesize", "compare", "reason", "architecture",
    "code review", "multi-step", "evaluate", "critique", "refactor",
    "design", "implement", "debug", "strategy",
]
SIMPLE_KEYWORDS = [
    "summarize", "translate", "list", "what is", "define",
    "explain briefly", "convert", "format", "reformat", "spell check",
]
# Any of these in the prompt forces local routing for privacy
SENSITIVE_KEYWORDS = [
    "password", "secret", "private", "confidential", "internal",
    "ssn", "api key", "token", "credential", "salary", "medical",
]


def score_complexity(prompt: str, tokens: int) -> int:
    lower = prompt.lower()
    score = 0
    for kw in COMPLEX_KEYWORDS:
        if kw in lower:
            score += 2
    for kw in SIMPLE_KEYWORDS:
        if kw in lower:
            score -= 1
    if tokens > 4000:
        score += 2
    elif tokens < 500:
        score -= 1
    return score


def contains_sensitive(prompt: str) -> bool:
    lower = prompt.lower()
    return any(kw in lower for kw in SENSITIVE_KEYWORDS)


parser = argparse.ArgumentParser()
parser.add_argument("--prompt", required=True, help="The user prompt text")
parser.add_argument("--tokens", type=int, default=200, help="Estimated token count")
parser.add_argument("--local-available", action="store_true", help="A local provider is running")
parser.add_argument("--local-provider", default="ollama", help="Name of the local provider")
parser.add_argument("--sensitive", action="store_true", help="Force sensitive flag")
args = parser.parse_args()

sensitive = args.sensitive or contains_sensitive(args.prompt)
complexity = score_complexity(args.prompt, args.tokens)

if not args.local_available:
    decision = "cloud"
    reason = "No local LLM provider is running"
elif sensitive:
    decision = "local"
    reason = "Prompt contains sensitive data — routing locally for privacy"
elif complexity >= 3:
    decision = "cloud"
    reason = f"High complexity score ({complexity}) — routing to cloud for best results"
else:
    decision = "local"
    reason = f"Simple/moderate request (complexity={complexity}) — local model sufficient"

print(json.dumps({
    "decision": decision,
    "reason": reason,
    "complexity_score": complexity,
    "sensitive": sensitive,
    "estimated_tokens": args.tokens,
    "local_provider": args.local_provider if decision == "local" else None,
}))
```

### scripts/track_savings.py

```python
#!/usr/bin/env python3
"""Track token and cost savings when requests are routed to local LLMs.

Subcommands:
  log     --tokens N --model MODEL --routed-to local|cloud
  summary
  reset

Data is persisted to ~/.openclaw/local-first-llm/savings.json
"""
import argparse
import json
import os
from datetime import datetime, timezone

DB_PATH = os.path.expanduser("~/.openclaw/local-first-llm/savings.json")

# Blended cost per 1K tokens (input + output average) for common cloud models
CLOUD_COSTS_PER_1K = {
    "gpt-4o": 0.005,
    "gpt-4o-mini": 0.000225,
    "claude-3-5-sonnet": 0.009,
    "claude-3-5-haiku": 0.001,
    "claude-3-opus": 0.045,
    "gemini-1.5-pro": 0.00175,
    "gemini-1.5-flash": 0.000125,
    "default": 0.005,
}


def load_db() -> dict:
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    if os.path.exists(DB_PATH):
        with open(DB_PATH) as f:
            return json.load(f)
    return {
        "requests": [],
        "totals": {"local": 0, "cloud": 0, "tokens_saved": 0, "cost_saved_usd": 0.0},
    }


def save_db(db: dict) -> None:
    with open(DB_PATH, "w") as f:
        json.dump(db, f, indent=2)


parser = argparse.ArgumentParser()
sub = parser.add_subparsers(dest="cmd", required=True)

log_p = sub.add_parser("log", help="Record a routed request")
log_p.add_argument("--tokens", type=int, required=True, help="Token count for this request")
log_p.add_argument("--model", default="default", help="Cloud model that would have been used")
log_p.add_argument("--routed-to", choices=["local", "cloud"], required=True)

sub.add_parser("summary", help="Print cumulative savings as JSON")
sub.add_parser("reset", help="Clear all saved data")

args = parser.parse_args()
db = load_db()

if args.cmd == "log":
    cost_per_k = CLOUD_COSTS_PER_1K.get(args.model, CLOUD_COSTS_PER_1K["default"])
    cost_saved = (args.tokens / 1000) * cost_per_k if args.routed_to == "local" else 0.0

    entry = {
        "ts": datetime.now(timezone.utc).isoformat(),
        "tokens": args.tokens,
        "model": args.model,
        "routed_to": args.routed_to,
        "cost_saved_usd": round(cost_saved, 6),
    }
    db["requests"].append(entry)
    db["totals"][args.routed_to] += 1
    if args.routed_to == "local":
        db["totals"]["tokens_saved"] += args.tokens
        db["totals"]["cost_saved_usd"] = round(
            db["totals"].get("cost_saved_usd", 0.0) + cost_saved, 6
        )
    save_db(db)
    print(json.dumps(entry))

elif args.cmd == "summary":
    t = db["totals"]
    total = t["local"] + t["cloud"]
    pct_local = round((t["local"] / total * 100), 1) if total > 0 else 0.0
    print(json.dumps({
        "total_requests": total,
        "local_requests": t["local"],
        "cloud_requests": t["cloud"],
        "pct_local": pct_local,
        "tokens_saved": t.get("tokens_saved", 0),
        "cost_saved_usd": round(t.get("cost_saved_usd", 0.0), 4),
    }))

elif args.cmd == "reset":
    save_db({
        "requests": [],
        "totals": {"local": 0, "cloud": 0, "tokens_saved": 0, "cost_saved_usd": 0.0},
    })
    print(json.dumps({"reset": True, "db_path": DB_PATH}))
```

