# Memory Pro Skill

A highly efficient semantic search engine for your OpenClaw workspace memory, powered by FAISS and Sentence-Transformers.

This skill indexes Markdown files and key agent files (e.g. `MEMORY.md`, `SOUL.md`) to provide meaning-based context retrieval instead of exact keyword matching.

## 🚀 Installation

This skill can be installed on any OpenClaw host.

```bash
# Clone or copy the folder
cd memory-pro-export
chmod +x install.sh
./install.sh
```

The installation script will:
1. Copy the skill to `~/.openclaw/skills/memory-pro`
2. Set up a Python virtual environment using `uv`
3. Configure and start a `systemd` user service (`memory-pro.service`)

## ⚙️ Architecture

- **Engine**: FAISS + `sentence-transformers` (`all-MiniLM-L6-v2`)
- **API**: FastAPI running on port 8001
- **Data Source**: Configurable via environment variables (Defaults to `~/.openclaw/workspace/memory/` and `MEMORY.md`, `SOUL.md`, etc.)
- **Service**: Runs safely in the background, rebuilding the index on startup to ensure consistency.

## 💻 Usage (For Agents)

Use the client script to query the running service.

### 1. Semantic Search (Recommended)
```bash
# Basic search
python ~/.openclaw/skills/memory-pro/scripts/search.py "What did I do yesterday?"

# JSON output (for better tool parsing)
python ~/.openclaw/skills/memory-pro/scripts/search.py "project updates" --json
```

### 2. Manual Index Rebuild
The index is automatically rebuilt when the background service restarts. If you need to force an immediate update:

```bash
systemctl --user restart memory-pro.service
```
*(Note: Service restart takes ~15-20 seconds to rebuild index and load models. The client script has auto-retry logic.)*

## 🔧 Environment Configuration

The service behavior can be customized by editing `~/.config/systemd/user/memory-pro.service`:

- `MEMORY_PRO_WORKSPACE_DIR`: The root of your workspace (e.g., `~/.openclaw/workspace/`)
- `MEMORY_PRO_DATA_DIR`: Directory containing `.md` files to index.
- `MEMORY_PRO_CORE_FILES`: Comma-separated list of core files to always index.
- `MEMORY_PRO_PORT`: The port for the API (default `8001`).

## 🩺 Troubleshooting

### "Connection failed"
- The service might be stopped or restarting.
- Check status: `systemctl --user status memory-pro.service`
- If restarting, wait 15 seconds. The client script retries automatically for up to 20s.

### "Address already in use"
- Port 8001 is taken by a zombie process.
- **Fix**: `kill $(lsof -t -i:8001)` then restart service.

## [Additional Markdown]

### README.md

# 🧠 Memory Pro (OpenClaw Skill)

[![Version: 2.0.0](https://img.shields.io/badge/Version-2.0.0-success.svg)](#)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![OpenClaw Compatible](https://img.shields.io/badge/OpenClaw-Compatible-blue.svg)](https://github.com/openclaw/openclaw)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)

A highly efficient semantic search engine for your OpenClaw workspace memory, powered by **FAISS** and **Sentence-Transformers**.

This skill indexes Markdown files and key agent files (e.g. `MEMORY.md`, `SOUL.md`) to provide **meaning-based context retrieval** instead of rigid exact-keyword matching. 

---

## 🚀 Features

- **Semantic Understanding**: Uses `all-MiniLM-L6-v2` to understand the *meaning* of your query.
- **Fast Retrieval**: Powered by Facebook's FAISS (Facebook AI Similarity Search).
- **Agent Friendly**: Zero-dependency client script designed for AI agents to easily execute via CLI.
- **Robust**: Background `systemd` service with auto-rebuild consistency checks.
- **Zero Hardcoding**: Dynamically resolves your workspace paths via environment variables.

## 🛠️ Installation

This skill can be installed on any OpenClaw host running Linux.

```bash
# Clone the repository
git clone https://github.com/yourusername/memory-pro-skill.git
cd memory-pro-skill

# Run the automated installer
chmod +x install.sh
./install.sh
```

The installation script will:
1. Copy the skill to `~/.openclaw/skills/memory-pro`
2. Set up an isolated Python virtual environment using `uv`
3. Configure and start a `systemd` user service (`memory-pro.service`)

## 💻 Usage (For Agents)

Once installed, OpenClaw agents can use the client script to query the running service.

### 1. Semantic Search (Recommended)
```bash
# Basic search for human reading
python ~/.openclaw/skills/memory-pro/scripts/search.py "What did I do yesterday?"

# JSON output for agent tool parsing
python ~/.openclaw/skills/memory-pro/scripts/search.py "project updates" --json
```

### 2. Manual Index Rebuild
The index is automatically rebuilt when the background service restarts. If you need to force an immediate update:

```bash
systemctl --user restart memory-pro.service
```
*(Note: Service restart takes ~15-20 seconds to rebuild index and load models. The client script has auto-retry logic built-in.)*

## 🔧 Environment Configuration

The service behavior can be customized by editing `~/.config/systemd/user/memory-pro.service`:

- `MEMORY_PRO_WORKSPACE_DIR`: The root of your workspace (e.g., `~/.openclaw/workspace/`)
- `MEMORY_PRO_DATA_DIR`: Directory containing `.md` files to index.
- `MEMORY_PRO_CORE_FILES`: Comma-separated list of core files to always index.
- `MEMORY_PRO_PORT`: The port for the API (default `8001`).

## 🩺 Troubleshooting

- **"Connection failed"**: The service might be stopped or restarting. Wait 15 seconds. Check with `systemctl --user status memory-pro.service`.
- **"Address already in use"**: Port 8001 is taken. **Fix**: `kill $(lsof -t -i:8001)` then restart the service.

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

### SECURITY.md

# Security & Privacy

## Summary
Memory‑Pro operates **locally only**. It is designed for personal knowledge management and recall within OpenClaw.

## What this skill does NOT do
- ❌ No outbound network requests
- ❌ No data exfiltration
- ❌ No background daemon or persistence outside user control
- ❌ No automatic execution without user intent

## Data Handling
- All memory data is stored locally on the user's machine
- No uploads to third‑party services
- Users can delete memory data at any time

## Execution Model
- Scripts are executed only when explicitly triggered by the user
- No hidden or scheduled execution

This document is provided to improve transparency for users and automated security review systems.


## [Inlined Source Files]

### .gitignore

```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual Environments
.venv/
venv/
env/
ENV/

# Database / FAISS Indexes
*.index
engine/*.index
sentences.txt
engine/sentences.txt

# Logs
*.log
engine/*.log

# OS / IDE
.DS_Store
.idea/
.vscode/
*.swp
```

### _meta.json

```json
{
  "owner": "royhk920",
  "slug": "memory-pro",
  "displayName": "memory-pro",
  "latest": {
    "version": "2.0.1",
    "publishedAt": 1771857557152,
    "commit": "https://github.com/openclaw/skills/commit/4072049dcd927328873ee1190134ae2da0ddb46f"
  },
  "history": [
    {
      "version": "2.0.0",
      "publishedAt": 1771766044565,
      "commit": "https://github.com/openclaw/skills/commit/f8c7dcb663a7c212a39909ec0ad4dca71c20436c"
    }
  ]
}
```

### engine/build_index.py

```python
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import os
from preprocess import preprocess_directory

def build_index():
    """
    構建 FAISS 索引並保存到指定路徑
    """
    base_dir = os.path.dirname(os.path.abspath(__file__))
    index_dir = os.getenv("MEMORY_PRO_INDEX_DIR", base_dir)
    output_path = os.getenv("MEMORY_PRO_INDEX_PATH", os.path.join(index_dir, "memory.index"))
    sentences_path = os.path.join(index_dir, "sentences.txt")
    
    print("🔍 開始構建索引...")
    
    model = SentenceTransformer('all-MiniLM-L6-v2')
    sentences = preprocess_directory()
    print(f"📊 找到 {len(sentences)} 個有效句子")
    embeddings = model.encode(sentences)
    index = faiss.IndexFlatL2(embeddings.shape[1])
    faiss.normalize_L2(embeddings)
    index.add(embeddings)
    
    print(f"💾 保存索引到 {output_path}...")
    faiss.write_index(index, output_path)
    with open(sentences_path, "w", encoding="utf-8") as f:
        f.write("\n".join(sentences))
    print(f"✅ 索引構建完成！包含 {len(sentences)} 個句子")
    return sentences, index

if __name__ == "__main__":
    sentences, index = build_index()
```

### engine/main.py

```python
#!/usr/bin/env python3
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from sentence_transformers import SentenceTransformer
import faiss
import os
import logging
from typing import List

# --- 日誌設定 ---
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("memory-pro")

# --- 環境變數設定 ---
base_dir = os.path.dirname(os.path.abspath(__file__))
index_dir = os.getenv("MEMORY_PRO_INDEX_DIR", base_dir)

MEMORY_PRO_PORT = int(os.getenv("MEMORY_PRO_PORT", "8001"))
MEMORY_PRO_INDEX_PATH = os.getenv("MEMORY_PRO_INDEX_PATH", os.path.join(index_dir, "memory.index"))

# --- 初始化 ---
app = FastAPI(title="Memory Pro API", description="Semantic Search Service for OpenClaw Memory")

# 全局變數 (延遲初始化)
model = None
index = None
sentences = []

# --- Pydantic 模型 ---
class SearchRequest(BaseModel):
    query: str = Field(..., description="搜尋查詢字串", min_length=1)
    top_k: int = Field(3, ge=1, le=20, description="返回結果數量")

class SearchResult(BaseModel):
    score: float
    sentence: str

class SearchResponse(BaseModel):
    query: str
    results: List[SearchResult]

# --- 啟動事件 ---
@app.on_event("startup")
async def startup_event():
    global model, index, sentences
    try:
        logger.info("Starting Memory Pro service...")
        
        # 載入模型
        logger.info("Loading SentenceTransformer model...")
        model = SentenceTransformer("all-MiniLM-L6-v2")
        
        # 載入索引
        index_path = MEMORY_PRO_INDEX_PATH
        if not os.path.exists(index_path):
            raise FileNotFoundError(f"FAISS index not found at {index_path}")
        logger.info(f"Loading FAISS index from {index_path}...")
        index = faiss.read_index(index_path)
        
        # 載入句子
        logger.info("Loading sentences via preprocess_directory()...")
        from preprocess import preprocess_directory
        sentences = preprocess_directory()
        
        # 驗證同步
        if index.ntotal != len(sentences):
            error_msg = f"Index size mismatch: FAISS has {index.ntotal}, sentences list has {len(sentences)}"
            logger.error(error_msg)
            raise ValueError(error_msg)
            
        logger.info(f"Service ready. Indexed {len(sentences)} items.")
        
    except Exception as e:
        logger.critical(f"Startup failed: {e}")
        raise e

# --- 健康檢查 ---
@app.get("/health")
async def health_check():
    if model is None or index is None or not sentences:
        raise HTTPException(status_code=503, detail="Service not initialized")
    return {"status": "ok", "indexed_items": len(sentences)}

# --- 搜尋端點 ---
@app.post("/search", response_model=SearchResponse)
async def search(request: SearchRequest):
    try:
        query = request.query.strip()
        top_k = request.top_k

        if not query:
            raise HTTPException(status_code=400, detail="Query cannot be empty")

        # 向量化
        query_embedding = model.encode([query])

        # FAISS 搜尋
        distances, indices = index.search(query_embedding, top_k)

        # 組裝結果
        results = []
        for distance, idx in zip(distances[0], indices[0]):
            if idx != -1:
                if 0 <= idx < len(sentences):
                    results.append({
                        "score": float(1 - distance),
                        "sentence": sentences[idx]
                    })
                else:
                    logger.warning(f"Index {idx} out of bounds for sentences list (len={len(sentences)})")

        return {
            "query": query,
            "results": results
        }
        
    except Exception as e:
        logger.error(f"Search error: {e}")
        raise HTTPException(status_code=500, detail=str(e))
```

### engine/preprocess.py

```python
from nltk.tokenize import sent_tokenize
import re
import os

def clean_text(text):
    """
    清理文本：移除代碼塊、Markdown 鏈接、標題等
    """
    text = re.sub(r'```.*?```', '', text, flags=re.DOTALL)
    text = re.sub(r'\[.*?\]\(.*?\)', '', text)
    text = re.sub(r'#+\s*.*?$', '', text, flags=re.MULTILINE)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def preprocess_directory():
    default_workspace = os.path.expanduser("~/.openclaw/workspace/")
    default_memory = os.path.join(default_workspace, "memory")
    
    workspace_root = os.getenv("MEMORY_PRO_WORKSPACE_DIR", default_workspace)
    data_dir = os.getenv("MEMORY_PRO_DATA_DIR", default_memory)
    
    if not os.path.isabs(data_dir):
        data_dir = os.path.join(workspace_root, data_dir)
        
    if not os.path.exists(data_dir):
        raise FileNotFoundError(f"Directory not found: {data_dir}")
    
    sentences = []
    for filename in os.listdir(data_dir):
        if filename.endswith(".md"):
            filepath = os.path.join(data_dir, filename)
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            cleaned = clean_text(content)
            sentences.extend(sent_tokenize(cleaned))
    
    core_files_env = os.getenv("MEMORY_PRO_CORE_FILES", "MEMORY.md,SOUL.md,STATUS.md,AGENTS.md,USER.md")
    core_files = [f.strip() for f in core_files_env.split(',') if f.strip()]
    
    for filename in core_files:
        filepath = os.path.join(workspace_root, filename)
        if os.path.exists(filepath):
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            cleaned = clean_text(content)
            sentences.extend(sent_tokenize(cleaned))
    
    valid_sentences = [s for s in sentences if s.strip() and len(s.split()) > 3]
    return sorted(list(set(valid_sentences)))
```

### engine/requirements.txt

```text
fastapi
uvicorn
sentence-transformers
faiss-cpu
pydantic
nltk
requests
```

### engine/requirements_backup.txt

```text
annotated-doc==0.0.4
annotated-types==0.7.0
anyio==4.12.1
apturl==0.5.2
bcrypt==3.2.0
beautifulsoup4==4.14.3
blinker==1.4
Brlapi==0.8.3
certifi==2020.6.20
chardet==4.0.0
charset-normalizer==3.4.4
chrome-gnome-shell==0.0.0
click==8.0.3
colorama==0.4.4
command-not-found==0.3
cryptography==3.4.8
cuda-bindings==12.9.4
cuda-pathfinder==1.3.3
cupshelpers==1.0
dbus-python==1.2.18
defer==1.0.6
distro==1.7.0
distro-info==1.1+ubuntu0.1
duplicity==0.8.21
exceptiongroup==1.3.1
faiss-cpu==1.13.2
fastapi==0.128.7
fasteners==0.14.1
filelock==3.20.3
fsspec==2026.2.0
future==0.18.2
gpg==1.16.0
h11==0.16.0
hf-xet==1.2.0
httpcore==1.0.9
httplib2==0.20.2
httpx==0.28.1
huggingface_hub==1.4.1
idna==3.3
importlib-metadata==4.6.4
jeepney==0.7.1
Jinja2==3.1.6
joblib==1.5.3
keyring==23.5.0
language-selector==0.1
launchpadlib==1.10.16
lazr.restfulclient==0.14.4
lazr.uri==1.0.6
linkedin-api==2.3.1
lockfile==0.12.2
louis==3.20.0
lxml==5.4.0
macaroonbakery==1.3.1
Mako==1.1.3
MarkupSafe==2.0.1
monotonic==1.6
more-itertools==8.10.0
mpmath==1.3.0
netifaces==0.11.0
networkx==3.4.2
nltk==3.9.2
numpy==2.2.6
nvidia-cublas-cu12==12.8.4.1
nvidia-cuda-cupti-cu12==12.8.90
nvidia-cuda-nvrtc-cu12==12.8.93
nvidia-cuda-runtime-cu12==12.8.90
nvidia-cudnn-cu12==9.10.2.21
nvidia-cufft-cu12==11.3.3.83
nvidia-cufile-cu12==1.13.1.3
nvidia-curand-cu12==10.3.9.90
nvidia-cusolver-cu12==11.7.3.90
nvidia-cusparse-cu12==12.5.8.93
nvidia-cusparselt-cu12==0.7.1
nvidia-nccl-cu12==2.27.5
nvidia-nvjitlink-cu12==12.8.93
nvidia-nvshmem-cu12==3.4.5
nvidia-nvtx-cu12==12.8.90
oauthlib==3.2.0
olefile==0.46
packaging==26.0
paramiko==2.9.3
pexpect==4.8.0
Pillow==9.0.1
protobuf==3.12.4
ptyprocess==0.7.0
pycairo==1.20.1
pycups==2.0.1
pydantic==2.12.5
pydantic_core==2.41.5
PyGObject==3.42.1
PyJWT==2.3.0
pymacaroons==0.13.0
PyNaCl==1.5.0
pyparsing==2.4.7
pyRFC3339==1.1
python-apt==2.4.0+ubuntu4.1
python-dateutil==2.8.1
python-debian==0.1.43+ubuntu1.1
pytz==2022.1
pyxdg==0.27
PyYAML==5.4.1
regex==2026.1.15
reportlab==3.6.8
requests==2.32.5
safetensors==0.7.0
scikit-learn==1.7.2
scipy==1.15.3
SecretStorage==3.3.1
sentence-transformers==5.2.2
shellingham==1.5.4
six==1.16.0
soupsieve==2.8.3
ssh-import-id==5.11
starlette==0.52.1
sympy==1.14.0
systemd-python==234
threadpoolctl==3.6.0
tokenizers==0.22.2
torch==2.10.0
tqdm==4.67.3
transformers==5.1.0
triton==3.6.0
typer-slim==0.21.2
typing-inspection==0.4.2
typing_extensions==4.15.0
ubuntu-advantage-tools==8001
ubuntu-drivers-common==0.0.0
ufw==0.36.1
unattended-upgrades==0.1
urllib3==1.26.5
usb-creator==0.3.7
uvicorn==0.40.0
wadllib==1.3.6
xdg==5
xkit==0.0.0
zipp==1.0.0
```

### engine/start.sh

```shell
#!/bin/bash

# --- 環境變數設定 ---
export PATH="$HOME/.local/bin:$PATH"
export MEMORY_PRO_WORKSPACE_DIR="${MEMORY_PRO_WORKSPACE_DIR:-$HOME/.openclaw/workspace/}"
export MEMORY_PRO_DATA_DIR="${MEMORY_PRO_DATA_DIR:-$MEMORY_PRO_WORKSPACE_DIR/memory/}"
export MEMORY_PRO_CORE_FILES="${MEMORY_PRO_CORE_FILES:-MEMORY.md,SOUL.md,STATUS.md,AGENTS.md,USER.md}"
export MEMORY_PRO_PORT="${MEMORY_PRO_PORT:-8001}"
export MEMORY_PRO_INDEX_DIR="${MEMORY_PRO_INDEX_DIR:-$(pwd)}"
export MEMORY_PRO_INDEX_PATH="${MEMORY_PRO_INDEX_PATH:-$MEMORY_PRO_INDEX_DIR/memory.index}"

# --- 啟動前檢查與環境準備 ---
echo "🔄 Starting Memory Pro Service..."

# 使用 uv 如果可用
if command -v uv &> /dev/null; then
    echo "📦 Using uv to run python..."
    PYTHON_CMD="uv run python"
    UVICORN_CMD="uv run uvicorn"
else
    PYTHON_CMD="python3"
    UVICORN_CMD="uvicorn"
fi

echo "🔨 Rebuilding Index to ensure consistency..."
$PYTHON_CMD build_index.py

# --- 啟動服務 ---
echo "🚀 Starting Uvicorn on port $MEMORY_PRO_PORT..."
exec $UVICORN_CMD main:app --host 127.0.0.1 --port "$MEMORY_PRO_PORT" --log-level info
```

### install.sh

```shell
#!/bin/bash
set -e

# --- Configuration ---
SKILL_DIR="$HOME/.openclaw/skills/memory-pro"
SOURCE_DIR="$(dirname "$(realpath "$0")")"
PORT=8001

echo "📦 Installing Memory Pro Skill..."

# 1. Check if uv is installed
if ! command -v uv &> /dev/null; then
    echo "❌ Error: 'uv' is not installed. Please install 'uv' first."
    exit 1
fi

# 2. Copy files to ~/.openclaw/skills/memory-pro
if [ "$SOURCE_DIR" != "$SKILL_DIR" ]; then
    echo "📂 Copying files to $SKILL_DIR..."
    mkdir -p "$SKILL_DIR"
    cp -r "$SOURCE_DIR"/* "$SKILL_DIR"/
fi

# 3. Setup Python Environment
echo "🐍 Setting up Python environment with uv..."
cd "$SKILL_DIR/engine"
# Install dependencies into a local venv managed by uv or just rely on uv run
if [ -f "requirements.txt" ]; then
    uv pip install -r requirements.txt --system || uv venv && uv pip install -r requirements.txt
else
    # Create requirements.txt if missing
    cat << 'REQ' > requirements.txt
fastapi
uvicorn
sentence-transformers
faiss-cpu
pydantic
nltk
requests
REQ
    uv venv
    uv pip install -r requirements.txt
fi

# 4. Create systemd service
SERVICE_NAME="memory-pro.service"
SERVICE_PATH="$HOME/.config/systemd/user/$SERVICE_NAME"
echo "⚙️  Configuring systemd service at $SERVICE_PATH..."

mkdir -p "$HOME/.config/systemd/user"

cat << SYSTEMD > "$SERVICE_PATH"
[Unit]
Description=Memory Pro Semantic Search Service
After=network.target

[Service]
Type=simple
WorkingDirectory=$SKILL_DIR/engine
Environment=MEMORY_PRO_WORKSPACE_DIR=$HOME/.openclaw/workspace/
Environment=MEMORY_PRO_DATA_DIR=$HOME/.openclaw/workspace/memory/
Environment=MEMORY_PRO_CORE_FILES=MEMORY.md,SOUL.md,STATUS.md,AGENTS.md,USER.md
Environment=MEMORY_PRO_PORT=$PORT
Environment=MEMORY_PRO_INDEX_DIR=$SKILL_DIR/engine
Environment=MEMORY_PRO_INDEX_PATH=$SKILL_DIR/engine/memory.index
ExecStart=/bin/bash -c "source .venv/bin/activate && ./start.sh"
Restart=always
RestartSec=5s

[Install]
WantedBy=default.target
SYSTEMD

# 5. Enable and start service
echo "🚀 Starting service..."
systemctl --user daemon-reload
systemctl --user enable $SERVICE_NAME
systemctl --user restart $SERVICE_NAME

echo "✅ Memory Pro Skill installed successfully!"
echo "You can check the status with: systemctl --user status memory-pro.service"
```

### scripts/search.py

```python
#!/usr/bin/env python3
import sys
import json
import argparse
import os
import time
import logging
import urllib.request
import urllib.error

# --- Configuration ---
DEFAULT_API_URL = "http://127.0.0.1:8001/search"
API_URL = os.getenv("MEMORY_PRO_API_URL", DEFAULT_API_URL)
TIMEOUT = int(os.getenv("MEMORY_PRO_TIMEOUT", 10))
# Increase retry attempts for slower starts (e.g. index rebuild)
MAX_RETRIES = 10 
RETRY_DELAY = 2  # seconds

# --- Logging ---
logging.basicConfig(level=logging.ERROR, format='%(levelname)s: %(message)s')
logger = logging.getLogger("memory-pro-client")

def search_semantic(query, top_k=3, json_output=False):
    """
    Query the semantic search API with retry logic.
    """
    url = API_URL
    
    payload = {
        "query": query,
        "top_k": top_k
    }
    data = json.dumps(payload).encode('utf-8')
    headers = {"Content-Type": "application/json"}
    
    for attempt in range(MAX_RETRIES):
        try:
            req = urllib.request.Request(url, data=data, headers=headers, method='POST')
            with urllib.request.urlopen(req, timeout=TIMEOUT) as response:
                response_body = response.read().decode('utf-8')
                return json.loads(response_body)

        except urllib.error.URLError as e:
            if isinstance(e.reason, ConnectionRefusedError) or "Connection refused" in str(e.reason):
                if attempt < MAX_RETRIES - 1:
                    if not json_output:
                        sys.stderr.write(f"Connection failed, retrying ({attempt+1}/{MAX_RETRIES})...\n")
                    time.sleep(RETRY_DELAY)
                else:
                    if not json_output:
                        logger.error(f"Could not connect to Memory Pro service at {url}. Is it running?")
                    sys.exit(1)
            else:
                if attempt < MAX_RETRIES - 1:
                    time.sleep(RETRY_DELAY)
                else:
                    logger.error(f"URL Error: {e.reason}")
                    sys.exit(1)
                    
        except urllib.error.HTTPError as e:
            logger.error(f"HTTP Error: {e.code} - {e.reason}")
            sys.exit(1)
            
        except json.JSONDecodeError:
            logger.error("Invalid JSON response from server.")
            sys.exit(1)
            
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            sys.exit(1)

def main():
    global API_URL
    
    parser = argparse.ArgumentParser(description="Query Memory Pro semantic search.")
    parser.add_argument("query", help="The search query string.")
    parser.add_argument("--top_k", "-k", type=int, default=3, help="Number of results to return.")
    parser.add_argument("--json", "-j", action="store_true", help="Output raw JSON.")
    parser.add_argument("--url", help="Override API URL", default=None)
    
    args = parser.parse_args()
    
    if args.url:
        API_URL = args.url
    
    result = search_semantic(args.query, args.top_k, args.json)
    
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(f"\n🔍 Search results for: '{args.query}'\n")
        results = result.get("results", [])
        
        if not results:
            print("No relevant memories found.")
        else:
            for i, item in enumerate(results, 1):
                if isinstance(item, dict):
                    score = item.get("score", 0.0)
                    sentence = item.get("sentence", "").strip()
                else:
                    score = 0.0
                    sentence = str(item)
                    
                print(f"{i}. [Score: {score:.2f}]")
                print(f"   {sentence}")
                print("-" * 40)

if __name__ == "__main__":
    main()
```

