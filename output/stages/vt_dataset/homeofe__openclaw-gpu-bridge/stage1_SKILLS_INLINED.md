---
name: openclaw-gpu-bridge
description: "Offload GPU-intensive ML tasks (BERTScore, embeddings) to one or multiple remote GPU machines"
---

# @elvatis_com/openclaw-gpu-bridge

OpenClaw plugin to offload ML tasks (BERTScore + embeddings) to one or many remote GPU hosts.

## v0.2 Highlights

- Multi-GPU host pool (`hosts[]`) with:
  - round-robin or least-busy load balancing
  - automatic failover
  - periodic host health checks
- Backward compatibility with v0.1 (`serviceUrl` / `url`)
- Flexible model selection per request (`model` / `model_type`)
- GPU service model caching (on-demand loading)
- Optional transfer visibility via `/status` endpoint + batch progress logs

---

## Tools

- `gpu_health`
- `gpu_info`
- `gpu_status` (new in v0.2)
- `gpu_bertscore`
- `gpu_embed`

---

## OpenClaw Plugin Config

### v0.2 (recommended)

```json
{
  "plugins": {
    "@elvatis_com/openclaw-gpu-bridge": {
      "hosts": [
        {
          "name": "rtx-2080ti",
          "url": "http://192.168.177.3:8765",
          "apiKey": "gpu-key-1"
        },
        {
          "name": "rtx-3090",
          "url": "http://192.168.177.4:8765",
          "apiKey": "gpu-key-2"
        }
      ],
      "loadBalancing": "least-busy",
      "healthCheckIntervalSeconds": 30,
      "timeout": 45,
      "models": {
        "embed": "all-MiniLM-L6-v2",
        "bertscore": "microsoft/deberta-xlarge-mnli"
      }
    }
  }
}
```

### v0.1 compatibility

```json
{
  "plugins": {
    "@elvatis_com/openclaw-gpu-bridge": {
      "serviceUrl": "http://192.168.177.3:8765",
      "apiKey": "gpu-key",
      "timeout": 45
    }
  }
}
```

### Config reference

- `hosts`: array of GPU hosts (v0.2)
- `serviceUrl` / `url`: legacy single-host config
- `loadBalancing`: `round-robin` or `least-busy`
- `healthCheckIntervalSeconds`: host health polling interval
- `timeout`: request timeout for compute endpoints
- `apiKey`: fallback API key for hosts that do not define per-host key
- `models.embed`, `models.bertscore`: plugin-side default models

---

## GPU Service (Python) Setup

```bash
cd gpu-service
pip install -r requirements.txt
uvicorn gpu_service:app --host 0.0.0.0 --port 8765
```

Default models are warmed on startup:
- Embed: `all-MiniLM-L6-v2`
- BERTScore: `microsoft/deberta-xlarge-mnli`

Additional models are loaded on-demand and cached in memory.

### Environment variables

- `API_KEY`: require `X-API-Key` for all endpoints except `/health`
- `GPU_MAX_CONCURRENT`: max parallel jobs (default `2`)
- `GPU_EMBED_BATCH`: embedding chunk size for progress logging (default `32`)
- `MODEL_BERTSCORE`: default warm model for BERTScore
- `MODEL_EMBED`: default warm model for embeddings
- `TORCH_DEVICE`: force device (`cuda`, `cpu`, `cuda:1`)

---

## API Endpoints (GPU Service)

- `GET /health`
- `GET /info`
- `GET /status` (queue + active jobs + progress)
- `POST /bertscore`
- `POST /embed`

### Request-level model override

`/bertscore`:
```json
{
  "candidates": ["a"],
  "references": ["b"],
  "model_type": "microsoft/deberta-xlarge-mnli"
}
```

`/embed`:
```json
{
  "texts": ["hello world"],
  "model": "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
}
```

---

## Exposing to the Internet

If you expose your GPU service outside LAN, use defense-in-depth:

1. **Pre-shared key auth (required)**
   - Set `API_KEY` on service
   - Configure same key in plugin host config (`apiKey`)
   - Requests must include `X-API-Key`

2. **TLS/HTTPS (required on public internet)**
   - Recommended: nginx reverse proxy with Let’s Encrypt certs
   - Alternative: run uvicorn with SSL cert/key directly

### nginx reverse proxy example

```nginx
server {
  listen 443 ssl http2;
  server_name gpu.example.com;

  ssl_certificate /etc/letsencrypt/live/gpu.example.com/fullchain.pem;
  ssl_certificate_key /etc/letsencrypt/live/gpu.example.com/privkey.pem;

  location / {
    proxy_pass http://127.0.0.1:8765;
    proxy_set_header Host $host;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
  }
}
```

### uvicorn SSL example

```bash
uvicorn gpu_service:app --host 0.0.0.0 --port 8765 \
  --ssl-keyfile /path/key.pem \
  --ssl-certfile /path/cert.pem
```

3. **Optional: WireGuard VPN instead of public exposure**
   - Keep service private behind VPN
   - Prefer private WireGuard IPs in plugin `hosts[].url`

4. **Operational hardening**
   - Firewall allowlist only OpenClaw server IP
   - Rate limiting at reverse proxy
   - Monitor logs and rotate keys periodically

---

## Development

```bash
npm run build
npm test
```

TypeScript runs in strict mode.

## License

MIT

## [Additional Markdown]

### README.md

# @elvatis_com/openclaw-gpu-bridge

OpenClaw plugin to offload ML tasks (BERTScore + embeddings) to one or many remote GPU hosts.

## v0.2 Highlights

- Multi-GPU host pool (`hosts[]`) with:
  - round-robin or least-busy load balancing
  - automatic failover
  - periodic host health checks
- Backward compatibility with v0.1 (`serviceUrl` / `url`)
- Flexible model selection per request (`model` / `model_type`)
- GPU service model caching (on-demand loading)
- Optional transfer visibility via `/status` endpoint + batch progress logs

---

## Tools

- `gpu_health`
- `gpu_info`
- `gpu_status` (new in v0.2)
- `gpu_bertscore`
- `gpu_embed`

---

## OpenClaw Plugin Config

### v0.2 (recommended)

```json
{
  "plugins": {
    "@elvatis_com/openclaw-gpu-bridge": {
      "hosts": [
        {
          "name": "rtx-2080ti",
          "url": "http://192.168.177.3:8765",
          "apiKey": "gpu-key-1"
        },
        {
          "name": "rtx-3090",
          "url": "http://192.168.177.4:8765",
          "apiKey": "gpu-key-2"
        }
      ],
      "loadBalancing": "least-busy",
      "healthCheckIntervalSeconds": 30,
      "timeout": 45,
      "models": {
        "embed": "all-MiniLM-L6-v2",
        "bertscore": "microsoft/deberta-xlarge-mnli"
      }
    }
  }
}
```

### v0.1 compatibility

```json
{
  "plugins": {
    "@elvatis_com/openclaw-gpu-bridge": {
      "serviceUrl": "http://192.168.177.3:8765",
      "apiKey": "gpu-key",
      "timeout": 45
    }
  }
}
```

### Config reference

- `hosts`: array of GPU hosts (v0.2)
- `serviceUrl` / `url`: legacy single-host config
- `loadBalancing`: `round-robin` or `least-busy`
- `healthCheckIntervalSeconds`: host health polling interval
- `timeout`: request timeout for compute endpoints
- `apiKey`: fallback API key for hosts that do not define per-host key
- `models.embed`, `models.bertscore`: plugin-side default models

---

## GPU Service (Python) Setup

```bash
cd gpu-service
pip install -r requirements.txt
uvicorn gpu_service:app --host 0.0.0.0 --port 8765
```

Default models are warmed on startup:
- Embed: `all-MiniLM-L6-v2`
- BERTScore: `microsoft/deberta-xlarge-mnli`

Additional models are loaded on-demand and cached in memory.

### Environment variables

- `API_KEY`: require `X-API-Key` for all endpoints except `/health`
- `GPU_MAX_CONCURRENT`: max parallel jobs (default `2`)
- `GPU_EMBED_BATCH`: embedding chunk size for progress logging (default `32`)
- `MODEL_BERTSCORE`: default warm model for BERTScore
- `MODEL_EMBED`: default warm model for embeddings
- `TORCH_DEVICE`: force device (`cuda`, `cpu`, `cuda:1`)

---

## API Endpoints (GPU Service)

- `GET /health`
- `GET /info`
- `GET /status` (queue + active jobs + progress)
- `POST /bertscore`
- `POST /embed`

### Request-level model override

`/bertscore`:
```json
{
  "candidates": ["a"],
  "references": ["b"],
  "model_type": "microsoft/deberta-xlarge-mnli"
}
```

`/embed`:
```json
{
  "texts": ["hello world"],
  "model": "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
}
```

---

## Exposing to the Internet

If you expose your GPU service outside LAN, use defense-in-depth:

1. **Pre-shared key auth (required)**
   - Set `API_KEY` on service
   - Configure same key in plugin host config (`apiKey`)
   - Requests must include `X-API-Key`

2. **TLS/HTTPS (required on public internet)**
   - Recommended: nginx reverse proxy with Let’s Encrypt certs
   - Alternative: run uvicorn with SSL cert/key directly

### nginx reverse proxy example

```nginx
server {
  listen 443 ssl http2;
  server_name gpu.example.com;

  ssl_certificate /etc/letsencrypt/live/gpu.example.com/fullchain.pem;
  ssl_certificate_key /etc/letsencrypt/live/gpu.example.com/privkey.pem;

  location / {
    proxy_pass http://127.0.0.1:8765;
    proxy_set_header Host $host;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
  }
}
```

### uvicorn SSL example

```bash
uvicorn gpu_service:app --host 0.0.0.0 --port 8765 \
  --ssl-keyfile /path/key.pem \
  --ssl-certfile /path/cert.pem
```

3. **Optional: WireGuard VPN instead of public exposure**
   - Keep service private behind VPN
   - Prefer private WireGuard IPs in plugin `hosts[].url`

4. **Operational hardening**
   - Firewall allowlist only OpenClaw server IP
   - Rate limiting at reverse proxy
   - Monitor logs and rotate keys periodically

---

## Development

```bash
npm run build
npm test
```

TypeScript runs in strict mode.

## License

MIT

### gpu-service/README.md

# GPU Service — FastAPI Backend

Runs on the GPU machine (Windows or Linux) and exposes ML inference via REST.

## Hardware Requirements

- **GPU:** NVIDIA with ≥8GB VRAM (tested: RTX 2080 Ti 11GB)
- **CUDA:** 12.1+ recommended
- **RAM:** 16GB+ system RAM
- **Python:** 3.10+

## Windows Setup (Recommended for v0.1)

### 1. Install Python 3.10+

Download from [python.org](https://www.python.org/downloads/) or use `winget`:
```cmd
winget install Python.Python.3.12
```

### 2. Create virtual environment

```cmd
cd gpu-service
python -m venv venv
venv\Scripts\activate
```

### 3. Install PyTorch with CUDA

```cmd
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121
```

### 4. Install dependencies

```cmd
pip install -r requirements.txt
```

### 5. Run the service

```cmd
uvicorn gpu_service:app --host 0.0.0.0 --port 8765
```

Or directly:
```cmd
python gpu_service.py
```

The service will:
1. Auto-detect your GPU via `torch.cuda.is_available()`
2. Pre-load BERTScore (`roberta-large`) and embedding (`all-MiniLM-L6-v2`) models
3. Listen on `http://0.0.0.0:8765`

First startup takes 1-2 minutes (model downloads). Subsequent starts are ~15s.

### 6. Verify

```cmd
curl http://localhost:8765/health
curl http://localhost:8765/info
```

### Windows Firewall

Allow inbound TCP port 8765 so the OpenClaw Linux server can reach the service:
```powershell
New-NetFirewallRule -DisplayName "GPU Service" -Direction Inbound -Port 8765 -Protocol TCP -Action Allow
```

## Linux Setup

Same steps but with bash:
```bash
cd gpu-service
python3 -m venv venv
source venv/bin/activate
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121
pip install -r requirements.txt
uvicorn gpu_service:app --host 0.0.0.0 --port 8765
```

## Docker (Optional)

A `Dockerfile` is included for containerized NVIDIA/CUDA deployment:

```bash
docker build -t gpu-service .
docker run --gpus all -p 8765:8765 gpu-service
```

## Environment Variables

| Variable | Default | Description |
|---|---|---|
| `TORCH_DEVICE` | auto-detect | Force device (`cuda`, `cpu`) |
| `MODEL_BERTSCORE` | `roberta-large` | BERTScore model |
| `MODEL_EMBED` | `all-MiniLM-L6-v2` | Embedding model |
| `GPU_MAX_CONCURRENT` | `2` | Max concurrent GPU requests |
| `API_KEY` | (none) | If set, requires `X-API-Key` header |

## AMD ROCm (Future)

The architecture supports AMD GPUs via PyTorch's ROCm build. `torch.cuda.is_available()` returns `True` for both CUDA and ROCm. To run on AMD:

1. Install PyTorch ROCm build: `pip install torch --index-url https://download.pytorch.org/whl/rocm6.0`
2. Everything else is identical — no code changes needed.

A `Dockerfile.rocm` will be added when AMD hardware is available for testing.

## Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/health` | GET | Liveness check |
| `/info` | GET | GPU info + loaded models |
| `/bertscore` | POST | BERTScore computation |
| `/embed` | POST | Text embeddings |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "homeofe",
  "slug": "openclaw-gpu-bridge",
  "displayName": "GPU Bridge",
  "latest": {
    "version": "0.2.0",
    "publishedAt": 1771856036840,
    "commit": "https://github.com/openclaw/skills/commit/ad19fa712b91aa94f68ee8b7758382c41693c832"
  },
  "history": []
}
```

### gpu-service/__init__.py

```python
# GPU service package
```

### gpu-service/device.py

```python
"""GPU detection and device selection."""

import logging
import os
import torch

logger = logging.getLogger("gpu-service")


def get_device() -> torch.device:
    """Auto-detect GPU or fall back to CPU. Supports CUDA (NVIDIA) and ROCm (AMD)."""
    override = os.environ.get("TORCH_DEVICE")
    if override:
        logger.info(f"Device override via TORCH_DEVICE={override}")
        return torch.device(override)

    if torch.cuda.is_available():
        name = torch.cuda.get_device_name(0)
        logger.info(f"GPU detected: {name}")
        return torch.device("cuda")

    logger.warning("No GPU detected — falling back to CPU (inference will be slow)")
    return torch.device("cpu")


def get_device_info(device: torch.device) -> dict:
    """Return device diagnostics."""
    info = {
        "device": str(device),
        "pytorch_version": torch.__version__,
        "cuda_version": torch.version.cuda if torch.cuda.is_available() else None,
    }
    if device.type == "cuda":
        info["device_name"] = torch.cuda.get_device_name(0)
        mem = torch.cuda.get_device_properties(0).total_memory
        info["vram_total_mb"] = round(mem / 1024 / 1024)
        info["vram_used_mb"] = round(torch.cuda.memory_allocated(0) / 1024 / 1024)
    else:
        info["device_name"] = "cpu"
    return info
```

### gpu-service/gpu_service.py

```python
"""FastAPI GPU service — BERTScore + Embeddings (v0.2)."""

import asyncio
import logging
import os
import time
import uuid
from contextlib import asynccontextmanager
from datetime import datetime, timezone

import torch
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse

from device import get_device, get_device_info
from models import (
    BertScoreRequest,
    BertScoreResponse,
    EmbedRequest,
    EmbedResponse,
    HealthResponse,
    InfoResponse,
    JobStatus,
    QueueStatus,
    StatusResponse,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("gpu-service")


DEFAULT_BERTSCORE_MODEL = os.environ.get("MODEL_BERTSCORE", "microsoft/deberta-xlarge-mnli")
DEFAULT_EMBED_MODEL = os.environ.get("MODEL_EMBED", "all-MiniLM-L6-v2")


def _vram_mb() -> str:
    """Return current VRAM usage string, e.g. '412 MB / 11264 MB'."""
    if not torch.cuda.is_available():
        return "CPU"
    used = round(torch.cuda.memory_allocated(0) / 1024 / 1024)
    total = round(torch.cuda.get_device_properties(0).total_memory / 1024 / 1024)
    return f"{used} MB / {total} MB VRAM"


# --- Concurrency guard ---
MAX_CONCURRENT = int(os.environ.get("GPU_MAX_CONCURRENT", "2"))
semaphore = asyncio.Semaphore(MAX_CONCURRENT)

# --- Auth ---
API_KEY = os.environ.get("API_KEY")


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialize service state and warm default models."""
    device = get_device()
    app.state.device = device

    from bert_score import BERTScorer
    from sentence_transformers import SentenceTransformer

    app.state.BERTScorer = BERTScorer
    app.state.SentenceTransformer = SentenceTransformer
    app.state.bertscore_cache = {}
    app.state.embed_cache = {}
    app.state.active_jobs = {}

    logger.info(f"Warming default BERTScore model: {DEFAULT_BERTSCORE_MODEL} ...")
    t0 = time.time()
    app.state.bertscore_cache[DEFAULT_BERTSCORE_MODEL] = BERTScorer(
        model_type=DEFAULT_BERTSCORE_MODEL,
        device=str(device),
        lang="en",
    )
    logger.info(f"BERTScore warm ready ({time.time()-t0:.1f}s) — {_vram_mb()}")

    logger.info(f"Warming default embed model: {DEFAULT_EMBED_MODEL} ...")
    t0 = time.time()
    app.state.embed_cache[DEFAULT_EMBED_MODEL] = SentenceTransformer(DEFAULT_EMBED_MODEL, device=str(device))
    logger.info(f"Embed warm ready ({time.time()-t0:.1f}s) — {_vram_mb()}")

    logger.info("=" * 55)
    logger.info("  OpenClaw GPU Bridge ready!")
    logger.info(f"  Device : {device} ({torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU'})")
    logger.info(f"  Models : bertscore:{DEFAULT_BERTSCORE_MODEL}, embed:{DEFAULT_EMBED_MODEL}")
    logger.info(f"  VRAM   : {_vram_mb()}")
    logger.info("=" * 55)
    yield


app = FastAPI(title="OpenClaw GPU Bridge Service", version="0.2.0", lifespan=lifespan)


def _loaded_models(request: Request) -> list[str]:
    return [
        *[f"bertscore:{name}" for name in request.app.state.bertscore_cache.keys()],
        *[f"embed:{name}" for name in request.app.state.embed_cache.keys()],
    ]


def _to_iso(ts: float) -> str:
    return datetime.fromtimestamp(ts, tz=timezone.utc).isoformat()


async def _get_bertscorer(request: Request, model_type: str):
    cache = request.app.state.bertscore_cache
    if model_type in cache:
        return cache[model_type]

    logger.info(f"[model-load] Loading BERTScore model on-demand: {model_type} — {_vram_mb()}")
    t0 = time.time()
    scorer = await asyncio.to_thread(
        request.app.state.BERTScorer,
        model_type=model_type,
        device=str(request.app.state.device),
        lang="en",
    )
    cache[model_type] = scorer
    logger.info(f"[model-load] BERTScore model ready in {time.time()-t0:.2f}s: {model_type} — {_vram_mb()}")
    return scorer


async def _get_embedder(request: Request, model_name: str):
    cache = request.app.state.embed_cache
    if model_name in cache:
        return cache[model_name]

    logger.info(f"[model-load] Loading embed model on-demand: {model_name} — {_vram_mb()}")
    t0 = time.time()
    embedder = await asyncio.to_thread(
        request.app.state.SentenceTransformer,
        model_name,
        device=str(request.app.state.device),
    )
    cache[model_name] = embedder
    logger.info(f"[model-load] Embed model ready in {time.time()-t0:.2f}s: {model_name} — {_vram_mb()}")
    return embedder


# --- Middleware: API key auth ---
@app.middleware("http")
async def auth_middleware(request: Request, call_next):
    if API_KEY and request.url.path != "/health":
        key = request.headers.get("X-API-Key")
        if key != API_KEY:
            return JSONResponse(status_code=401, content={"detail": "Unauthorized"})
    return await call_next(request)


# --- Endpoints ---

@app.get("/health", response_model=HealthResponse)
async def health(request: Request):
    return HealthResponse(status="ok", device=str(request.app.state.device))


@app.get("/info", response_model=InfoResponse)
async def info(request: Request):
    di = get_device_info(request.app.state.device)
    di["loaded_models"] = _loaded_models(request)
    return InfoResponse(**di)


@app.get("/status", response_model=StatusResponse)
async def status(request: Request):
    in_flight = len(request.app.state.active_jobs)
    queue = QueueStatus(
        max_concurrent=MAX_CONCURRENT,
        in_flight=in_flight,
        available_slots=max(0, MAX_CONCURRENT - in_flight),
        waiting_estimate=max(0, in_flight - MAX_CONCURRENT),
    )
    jobs = [JobStatus(**job) for job in request.app.state.active_jobs.values()]
    return StatusResponse(queue=queue, active_jobs=jobs)


@app.post("/bertscore", response_model=BertScoreResponse)
async def bertscore(req: BertScoreRequest, request: Request):
    if len(req.candidates) != len(req.references):
        raise HTTPException(400, "candidates and references must have equal length")

    try:
        await asyncio.wait_for(semaphore.acquire(), timeout=1.0)
    except asyncio.TimeoutError as exc:
        raise HTTPException(503, "GPU busy — retry later", headers={"Retry-After": "5"}) from exc

    job_id = str(uuid.uuid4())
    request.app.state.active_jobs[job_id] = {
        "id": job_id,
        "type": "bertscore",
        "started_at": _to_iso(time.time()),
        "items": len(req.candidates),
        "model": req.model_type or DEFAULT_BERTSCORE_MODEL,
        "progress": 0.0,
    }

    try:
        scorer = await _get_bertscorer(request, req.model_type or DEFAULT_BERTSCORE_MODEL)
        n = len(req.candidates)
        logger.info(f"[bertscore] job={job_id} start {n} pair(s), model={req.model_type} — {_vram_mb()}")
        t0 = time.time()

        P, R, F1 = await asyncio.to_thread(scorer.score, req.candidates, req.references)
        request.app.state.active_jobs[job_id]["progress"] = 1.0

        elapsed = time.time() - t0
        avg_f1 = sum(F1.tolist()) / len(F1)
        logger.info(f"[bertscore] job={job_id} done in {elapsed:.2f}s — avg F1={avg_f1:.4f} — {_vram_mb()}")

        return BertScoreResponse(
            precision=P.tolist(),
            recall=R.tolist(),
            f1=F1.tolist(),
            model=req.model_type or DEFAULT_BERTSCORE_MODEL,
        )
    finally:
        request.app.state.active_jobs.pop(job_id, None)
        semaphore.release()


@app.post("/embed", response_model=EmbedResponse)
async def embed(req: EmbedRequest, request: Request):
    try:
        await asyncio.wait_for(semaphore.acquire(), timeout=1.0)
    except asyncio.TimeoutError as exc:
        raise HTTPException(503, "GPU busy — retry later", headers={"Retry-After": "5"}) from exc

    job_id = str(uuid.uuid4())
    request.app.state.active_jobs[job_id] = {
        "id": job_id,
        "type": "embed",
        "started_at": _to_iso(time.time()),
        "items": len(req.texts),
        "model": req.model or DEFAULT_EMBED_MODEL,
        "progress": 0.0,
    }

    try:
        embedder = await _get_embedder(request, req.model or DEFAULT_EMBED_MODEL)
        n = len(req.texts)
        logger.info(f"[embed] job={job_id} start {n} text(s), model={req.model} — {_vram_mb()}")
        t0 = time.time()

        batch_size = max(1, int(os.environ.get("GPU_EMBED_BATCH", "32")))
        chunks = [req.texts[i:i + batch_size] for i in range(0, n, batch_size)]
        vectors = []

        for idx, chunk in enumerate(chunks, start=1):
            vecs = await asyncio.to_thread(embedder.encode, chunk, convert_to_numpy=True)
            vectors.append(vecs)
            progress = idx / len(chunks)
            request.app.state.active_jobs[job_id]["progress"] = progress
            logger.info(f"[embed] job={job_id} batch {idx}/{len(chunks)} ({progress*100:.0f}%) — {_vram_mb()}")

        import numpy as np

        merged = np.concatenate(vectors, axis=0) if vectors else np.empty((0, 0))
        elapsed = time.time() - t0
        dims = int(merged.shape[1]) if merged.size else 0

        logger.info(f"[embed] job={job_id} done in {elapsed:.2f}s — {dims}d vectors — {_vram_mb()}")
        return EmbedResponse(
            embeddings=merged.tolist(),
            model=req.model or DEFAULT_EMBED_MODEL,
            dimensions=dims,
        )
    finally:
        request.app.state.active_jobs.pop(job_id, None)
        semaphore.release()


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8765)
```

### gpu-service/models.py

```python
"""Pydantic request/response models."""

from pydantic import BaseModel, Field


class BertScoreRequest(BaseModel):
    candidates: list[str]
    references: list[str]
    lang: str = "en"
    model_type: str = "microsoft/deberta-xlarge-mnli"


class BertScoreResponse(BaseModel):
    precision: list[float]
    recall: list[float]
    f1: list[float]
    model: str


class EmbedRequest(BaseModel):
    texts: list[str]
    model: str = "all-MiniLM-L6-v2"


class EmbedResponse(BaseModel):
    embeddings: list[list[float]]
    model: str
    dimensions: int


class HealthResponse(BaseModel):
    status: str = "ok"
    device: str


class InfoResponse(BaseModel):
    device: str
    device_name: str
    vram_total_mb: int | None = None
    vram_used_mb: int | None = None
    pytorch_version: str
    cuda_version: str | None = None
    loaded_models: list[str] = Field(default_factory=list)


class QueueStatus(BaseModel):
    max_concurrent: int
    in_flight: int
    available_slots: int
    waiting_estimate: int


class JobStatus(BaseModel):
    id: str
    type: str
    started_at: str
    items: int
    model: str
    progress: float


class StatusResponse(BaseModel):
    queue: QueueStatus
    active_jobs: list[JobStatus] = Field(default_factory=list)
```

### gpu-service/requirements.txt

```text
# GPU Service dependencies
#
# ⚠️  IMPORTANT — Install PyTorch FIRST with the correct CUDA index URL:
#
#   Python 3.11 / 3.12 — Windows or Linux (NVIDIA CUDA 12.1):
#     pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121
#
#   Python 3.13 — Windows or Linux (NVIDIA CUDA 12.4+):
#     pip install torch torchvision --index-url https://download.pytorch.org/whl/cu124
#     Note: cu121 has no cp313 wheels. Use cu124 or newer for Python 3.13.
#
#   Linux (AMD ROCm 5.7 — future):
#     pip install torch torchvision --index-url https://download.pytorch.org/whl/rocm5.7
#
#   CPU only (not recommended for production):
#     pip install torch torchvision
#
# After installing PyTorch, install the rest:
#   pip install -r requirements.txt
#
# Python 3.13 notes:
#   - torch>=2.5.0 is the first release with official Python 3.13 support.
#   - The cu121 index does NOT include cp313 wheels — use cu124+ for Python 3.13.
#   - If you see distutils errors, run: pip install setuptools --upgrade

setuptools>=75.0
torch>=2.5.0
pydantic>=2.0.0
fastapi>=0.109.0
uvicorn[standard]>=0.27.0
bert-score>=0.3.13
sentence-transformers>=2.3.0
```

### jest.config.cjs

```
module.exports = {
  preset: "ts-jest",
  testEnvironment: "node",
  testMatch: ["**/*.test.ts"],
};
```

### openclaw.plugin.json

```json
{
  "id": "openclaw-gpu-bridge",
  "name": "GPU Bridge",
  "description": "Offload GPU-intensive ML tasks (BERTScore, embeddings) to one or multiple remote GPU machines",
  "version": "0.2.0",
  "configSchema": {
    "type": "object",
    "additionalProperties": false,
    "properties": {
      "hosts": {
        "type": "array",
        "description": "v0.2 multi-host config",
        "items": {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "url": {
              "type": "string",
              "description": "URL of one GPU FastAPI service"
            },
            "name": {
              "type": "string",
              "description": "Optional host name"
            },
            "apiKey": {
              "type": "string",
              "description": "Optional API key for this host"
            }
          },
          "required": ["url"]
        }
      },
      "serviceUrl": {
        "type": "string",
        "description": "v0.1 compatibility: URL of the FastAPI GPU service"
      },
      "url": {
        "type": "string",
        "description": "v0.1 compatibility alias for serviceUrl"
      },
      "timeout": {
        "type": "number",
        "default": 45,
        "description": "HTTP request timeout in seconds"
      },
      "apiKey": {
        "type": "string",
        "description": "Optional API key (used as fallback for all hosts)"
      },
      "healthCheckIntervalSeconds": {
        "type": "number",
        "default": 30,
        "description": "Host health-check interval in seconds"
      },
      "loadBalancing": {
        "type": "string",
        "enum": ["round-robin", "least-busy"],
        "default": "round-robin",
        "description": "Host selection strategy"
      },
      "models": {
        "type": "object",
        "additionalProperties": false,
        "properties": {
          "embed": {
            "type": "string",
            "default": "all-MiniLM-L6-v2",
            "description": "Default sentence-transformers model for embeddings"
          },
          "bertscore": {
            "type": "string",
            "default": "microsoft/deberta-xlarge-mnli",
            "description": "Default model for BERTScore"
          }
        }
      }
    },
    "anyOf": [
      { "required": ["hosts"] },
      { "required": ["serviceUrl"] },
      { "required": ["url"] }
    ]
  },
  "uiHints": {
    "serviceUrl": { "label": "GPU Service URL (legacy)", "placeholder": "http://192.168.1.100:8765" },
    "apiKey": { "label": "API Key", "sensitive": true },
    "timeout": { "label": "Timeout (seconds)" },
    "loadBalancing": { "label": "Load balancing" }
  }
}
```

### package.json

```json
{
  "name": "@elvatis_com/openclaw-gpu-bridge",
  "version": "0.2.0",
  "description": "OpenClaw plugin \u2014 Remote GPU compute via FastAPI microservice (BERTScore, embeddings)",
  "main": "dist/index.js",
  "types": "dist/index.d.ts",
  "files": [
    "dist/",
    "gpu-service/",
    "openclaw.plugin.json",
    "README.md"
  ],
  "scripts": {
    "build": "tsc",
    "dev": "tsc --watch",
    "test": "jest",
    "prepublishOnly": "npm run build"
  },
  "keywords": [
    "openclaw",
    "openclaw-plugin",
    "gpu",
    "bert-score",
    "embeddings",
    "ml",
    "remote-compute",
    "sentence-transformers",
    "roberta"
  ],
  "author": "Elvatis <hello@elvatis.com>",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "git+https://github.com/homeofe/openclaw-gpu-bridge.git"
  },
  "homepage": "https://github.com/homeofe/openclaw-gpu-bridge#readme",
  "bugs": {
    "url": "https://github.com/homeofe/openclaw-gpu-bridge/issues"
  },
  "engines": {
    "node": ">=18"
  },
  "devDependencies": {
    "typescript": "^5.0.0",
    "@types/node": "^20.0.0",
    "jest": "^29.0.0",
    "@types/jest": "^29.0.0",
    "ts-jest": "^29.0.0"
  }
}
```

### src/client.test.ts

```typescript
import { GpuBridgeClient } from "./client";

describe("GpuBridgeClient multi-host", () => {
  afterEach(() => {
    jest.restoreAllMocks();
  });

  test("supports v0.1 fallback config via serviceUrl", async () => {
    const fetchMock = jest.fn().mockResolvedValue({
      ok: true,
      json: async () => ({ status: "ok", device: "cuda" }),
    });
    global.fetch = fetchMock as unknown as typeof fetch;

    const client = new GpuBridgeClient({ serviceUrl: "http://legacy:8765" });
    const health = await client.health();

    expect(health.status).toBe("ok");
    expect(fetchMock.mock.calls.some((c) => c[0] === "http://legacy:8765/health")).toBe(true);
  });

  test("fails over to next host when first host is down", async () => {
    const fetchMock = jest.fn(async (url: string) => {
      if (url === "http://host-a:8765/health") {
        throw new Error("ECONNREFUSED");
      }
      if (url === "http://host-b:8765/health") {
        return { ok: true, json: async () => ({ status: "ok", device: "cuda" }) };
      }
      return { ok: true, json: async () => ({ status: "ok", device: "cuda" }) };
    });

    global.fetch = fetchMock as unknown as typeof fetch;

    const client = new GpuBridgeClient({
      hosts: [{ url: "http://host-a:8765" }, { url: "http://host-b:8765" }],
    });

    const health = await client.health();

    expect(health.status).toBe("ok");
    expect(fetchMock.mock.calls.some((c) => c[0] === "http://host-a:8765/health")).toBe(true);
    expect(fetchMock.mock.calls.some((c) => c[0] === "http://host-b:8765/health")).toBe(true);
  });

  test("least-busy selects host with lower VRAM utilization", async () => {
    const fetchMock = jest.fn(async (url: string) => {
      if (url === "http://host-a:8765/info") {
        return {
          ok: true,
          json: async () => ({ vram_total_mb: 1000, vram_used_mb: 900 }),
        };
      }

      if (url === "http://host-b:8765/info") {
        return {
          ok: true,
          json: async () => ({ vram_total_mb: 1000, vram_used_mb: 200 }),
        };
      }

      if (url === "http://host-b:8765/embed") {
        return {
          ok: true,
          json: async () => ({ embeddings: [[1, 2]], model: "all-MiniLM-L6-v2", dimensions: 2 }),
        };
      }

      return {
        ok: true,
        json: async () => ({ status: "ok", device: "cuda" }),
      };
    });

    global.fetch = fetchMock as unknown as typeof fetch;

    const client = new GpuBridgeClient({
      hosts: [{ url: "http://host-a:8765" }, { url: "http://host-b:8765" }],
      loadBalancing: "least-busy",
    });

    const result = await client.embed({ texts: ["hello"] });

    expect(result.dimensions).toBe(2);
    expect(fetchMock).toHaveBeenCalledWith("http://host-b:8765/embed", expect.any(Object));
  });
});
```

### src/client.ts

```typescript
// GPU Bridge — HTTP Client with multi-host load balancing/failover

import type {
  GpuBridgeConfig,
  GpuHostConfig,
  HealthResponse,
  InfoResponse,
  BertScoreRequest,
  BertScoreResponse,
  EmbedRequest,
  EmbedResponse,
  LoadBalancingStrategy,
  StatusResponse,
} from "./types.js";

interface RuntimeHost {
  id: string;
  url: string;
  name: string;
  apiKey?: string;
  healthy: boolean;
  lastError?: string;
  lastInfo?: InfoResponse;
  lastCheckedAt?: number;
}

export class GpuBridgeClient {
  private hosts: RuntimeHost[];
  private timeout: number;
  private roundRobinIndex = 0;
  private strategy: LoadBalancingStrategy;
  private healthCheckIntervalMs: number;

  constructor(config: GpuBridgeConfig) {
    this.hosts = this.normalizeHosts(config);
    this.timeout = (config.timeout ?? 45) * 1000;
    this.strategy = config.loadBalancing ?? "round-robin";
    this.healthCheckIntervalMs = (config.healthCheckIntervalSeconds ?? 30) * 1000;

    const timer = setInterval(() => {
      void this.runHealthChecks();
    }, this.healthCheckIntervalMs);
    timer.unref?.();

    void this.runHealthChecks();
  }

  private normalizeHosts(config: GpuBridgeConfig): RuntimeHost[] {
    const hostsFromV2: GpuHostConfig[] = config.hosts ?? [];
    const v1Url = config.serviceUrl ?? config.url;

    const normalized: GpuHostConfig[] = hostsFromV2.length
      ? hostsFromV2
      : (v1Url ? [{ url: v1Url, apiKey: config.apiKey, name: "gpu-1" }] : []);

    if (!normalized.length) {
      throw new Error("GPU Bridge config invalid: set hosts[] (v0.2) or serviceUrl/url (v0.1)");
    }

    return normalized.map((host, i) => ({
      id: `host-${i + 1}`,
      url: host.url.replace(/\/+$/, ""),
      name: host.name ?? `gpu-${i + 1}`,
      apiKey: host.apiKey ?? config.apiKey,
      healthy: true,
    }));
  }

  private async requestFromHost<T>(host: RuntimeHost, path: string, options?: RequestInit): Promise<T> {
    const headers: Record<string, string> = {
      "Content-Type": "application/json",
      ...(host.apiKey ? { "X-API-Key": host.apiKey } : {}),
    };

    const timeoutMs = path === "/health" ? 5000 : this.timeout;
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), timeoutMs);

    try {
      const res = await fetch(`${host.url}${path}`, {
        ...options,
        headers: { ...headers, ...(options?.headers as Record<string, string> | undefined) },
        signal: controller.signal,
      });

      if (!res.ok) {
        const body = await res.text().catch(() => "");
        throw new Error(`GPU host ${host.name} ${path} returned ${res.status}: ${body}`);
      }

      host.healthy = true;
      host.lastError = undefined;
      return (await res.json()) as T;
    } catch (error) {
      host.healthy = false;
      host.lastError = error instanceof Error ? error.message : String(error);
      throw error;
    } finally {
      clearTimeout(timer);
    }
  }

  private getHealthyHosts(): RuntimeHost[] {
    const healthy = this.hosts.filter((h) => h.healthy);
    return healthy.length ? healthy : this.hosts;
  }

  private async selectHost(path: string): Promise<RuntimeHost> {
    const pool = this.getHealthyHosts();

    if (this.strategy === "least-busy" && path !== "/health") {
      await Promise.all(pool.map(async (host) => {
        try {
          const info = await this.requestFromHost<InfoResponse>(host, "/info");
          host.lastInfo = info;
          host.lastCheckedAt = Date.now();
        } catch {
          // host health is already updated in requestFromHost
        }
      }));

      const candidates = this.getHealthyHosts();
      const byLeastBusy = [...candidates].sort((a, b) => this.vramLoad(a) - this.vramLoad(b));
      return byLeastBusy[0];
    }

    const host = pool[this.roundRobinIndex % pool.length];
    this.roundRobinIndex += 1;
    return host;
  }

  private vramLoad(host: RuntimeHost): number {
    const total = host.lastInfo?.vram_total_mb;
    const used = host.lastInfo?.vram_used_mb;
    if (!total || total <= 0 || used === undefined) {
      return Number.POSITIVE_INFINITY;
    }
    return used / total;
  }

  private async requestWithFailover<T>(path: string, options?: RequestInit): Promise<T> {
    const attempts = this.hosts.length;
    const tried = new Set<string>();
    let lastError: unknown;

    for (let i = 0; i < attempts; i += 1) {
      const host = await this.selectHost(path);
      if (tried.has(host.id)) {
        continue;
      }
      tried.add(host.id);

      try {
        return await this.requestFromHost<T>(host, path, options);
      } catch (error) {
        lastError = error;
      }
    }

    throw new Error(`All GPU hosts failed for ${path}: ${lastError instanceof Error ? lastError.message : String(lastError)}`);
  }

  private async runHealthChecks(): Promise<void> {
    await Promise.all(this.hosts.map(async (host) => {
      try {
        await this.requestFromHost<HealthResponse>(host, "/health");
      } catch {
        // already tracked as unhealthy
      }
    }));
  }

  async health(): Promise<HealthResponse> {
    return this.requestWithFailover<HealthResponse>("/health");
  }

  async info(): Promise<InfoResponse> {
    return this.requestWithFailover<InfoResponse>("/info");
  }

  async bertscore(req: BertScoreRequest): Promise<BertScoreResponse> {
    return this.requestWithFailover<BertScoreResponse>("/bertscore", {
      method: "POST",
      body: JSON.stringify(req),
    });
  }

  async embed(req: EmbedRequest): Promise<EmbedResponse> {
    return this.requestWithFailover<EmbedResponse>("/embed", {
      method: "POST",
      body: JSON.stringify(req),
    });
  }

  async status(): Promise<StatusResponse> {
    return this.requestWithFailover<StatusResponse>("/status");
  }
}
```

### src/index.ts

```typescript
// @elvatis/openclaw-gpu-bridge — Plugin entry

import { createTools } from "./tools.js";
import type { GpuBridgeConfig } from "./types.js";

export default function (api: any) {
  const config = api.config as GpuBridgeConfig;
  const tools = createTools(config);

  api.registerTool({
    name: "gpu_health",
    description: "Check if the remote GPU service is reachable and which device it's using",
    parameters: { type: "object", properties: {}, required: [] },
    async execute() {
      return tools.health();
    },
  });

  api.registerTool({
    name: "gpu_info",
    description: "Get GPU device info: name, VRAM, PyTorch version, loaded models",
    parameters: { type: "object", properties: {}, required: [] },
    async execute() {
      return tools.info();
    },
  });

  api.registerTool({
    name: "gpu_status",
    description: "Get queue and job progress from the remote GPU service",
    parameters: { type: "object", properties: {}, required: [] },
    async execute() {
      return tools.status();
    },
  });

  api.registerTool({
    name: "gpu_bertscore",
    description:
      "Compute BERTScore between candidate and reference texts. Returns precision, recall, and F1 arrays.",
    parameters: {
      type: "object",
      properties: {
        candidates: {
          type: "array",
          items: { type: "string" },
          description: "Candidate texts to evaluate",
        },
        references: {
          type: "array",
          items: { type: "string" },
          description: "Reference texts to compare against (same length as candidates)",
        },
        lang: {
          type: "string",
          description: "Language code (default: en)",
        },
        model_type: {
          type: "string",
          description: "BERTScore model (optional, default: microsoft/deberta-xlarge-mnli)",
        },
        model: {
          type: "string",
          description: "Alias for model_type (optional)",
        },
      },
      required: ["candidates", "references"],
    },
    async execute(id: string, params: any) {
      return tools.bertscore(id, params);
    },
  });

  api.registerTool({
    name: "gpu_embed",
    description:
      "Generate text embeddings using sentence-transformers on the remote GPU. Returns float arrays.",
    parameters: {
      type: "object",
      properties: {
        texts: {
          type: "array",
          items: { type: "string" },
          description: "Texts to embed",
        },
        model: {
          type: "string",
          description: "Embedding model (optional, default: all-MiniLM-L6-v2)",
        },
      },
      required: ["texts"],
    },
    async execute(id: string, params: any) {
      return tools.embed(id, params);
    },
  });
}
```

### src/tools.ts

```typescript
// GPU Bridge — Tool implementations

import { GpuBridgeClient } from "./client.js";
import type { GpuBridgeConfig } from "./types.js";

function jsonResult(data: unknown) {
  return { content: [{ type: "text" as const, text: JSON.stringify(data, null, 2) }] };
}

function errorResult(err: unknown) {
  const msg = err instanceof Error ? err.message : String(err);
  return { content: [{ type: "text" as const, text: `GPU Bridge error: ${msg}` }], isError: true };
}

export function createTools(config: GpuBridgeConfig) {
  const client = new GpuBridgeClient(config);

  return {
    async health() {
      try {
        return jsonResult(await client.health());
      } catch (e) {
        return errorResult(e);
      }
    },

    async info() {
      try {
        return jsonResult(await client.info());
      } catch (e) {
        return errorResult(e);
      }
    },

    async status() {
      try {
        return jsonResult(await client.status());
      } catch (e) {
        return errorResult(e);
      }
    },

    async bertscore(
      _id: string,
      params: { candidates: string[]; references: string[]; lang?: string; model_type?: string; model?: string },
    ) {
      try {
        return jsonResult(
          await client.bertscore({
            candidates: params.candidates,
            references: params.references,
            lang: params.lang ?? "en",
            model_type:
              params.model_type ?? params.model ?? config.models?.bertscore ?? "microsoft/deberta-xlarge-mnli",
          }),
        );
      } catch (e) {
        return errorResult(e);
      }
    },

    async embed(_id: string, params: { texts: string[]; model?: string }) {
      try {
        return jsonResult(
          await client.embed({
            texts: params.texts,
            model: params.model ?? config.models?.embed ?? "all-MiniLM-L6-v2",
          }),
        );
      } catch (e) {
        return errorResult(e);
      }
    },
  };
}
```

### src/types.ts

```typescript
// GPU Bridge — Shared TypeScript types

export type LoadBalancingStrategy = "round-robin" | "least-busy";

export interface GpuHostConfig {
  url: string;
  name?: string;
  apiKey?: string;
}

export interface GpuBridgeConfig {
  /** v0.2 preferred config */
  hosts?: GpuHostConfig[];

  /** v0.1 compatibility */
  serviceUrl?: string;
  url?: string;
  apiKey?: string;

  timeout?: number;
  healthCheckIntervalSeconds?: number;
  loadBalancing?: LoadBalancingStrategy;
  models?: {
    embed?: string;
    bertscore?: string;
  };
}

// --- Responses ---

export interface HealthResponse {
  status: "ok" | "error";
  device: string;
}

export interface InfoResponse {
  device: string;
  device_name: string;
  vram_total_mb?: number;
  vram_used_mb?: number;
  pytorch_version: string;
  cuda_version: string | null;
  loaded_models: string[];
}

export interface BertScoreRequest {
  candidates: string[];
  references: string[];
  lang?: string;
  model_type?: string;
}

export interface BertScoreResponse {
  precision: number[];
  recall: number[];
  f1: number[];
  model: string;
}

export interface EmbedRequest {
  texts: string[];
  model?: string;
}

export interface EmbedResponse {
  embeddings: number[][];
  model: string;
  dimensions: number;
}

export interface StatusResponse {
  queue: {
    max_concurrent: number;
    in_flight: number;
    available_slots: number;
    waiting_estimate: number;
  };
  active_jobs: Array<{
    id: string;
    type: "embed" | "bertscore";
    started_at: string;
    items: number;
    model: string;
    progress: number;
  }>;
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "commonjs",
    "lib": ["ES2020"],
    "outDir": "dist",
    "rootDir": "src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "declaration": true,
    "sourceMap": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

