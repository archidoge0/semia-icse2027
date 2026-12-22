---
name: mlx-local-inference
description: >
  Full local AI inference stack on Apple Silicon Macs via MLX.
  Includes: LLM chat (Qwen3-14B, Gemma3-12B), speech-to-text ASR (Qwen3-ASR, Whisper),
  text embeddings (Qwen3-Embedding 0.6B/4B), OCR (PaddleOCR-VL), TTS (Qwen3-TTS),
  and an automatic transcription daemon with LLM correction.
  All models run locally via MLX with OpenAI-compatible APIs.
  Use when the user needs local AI capabilities: text generation, speech recognition,
  embeddings/vector search, OCR, text-to-speech, or batch audio transcription —
  without cloud API calls.
metadata: { "openclaw": { "os": ["darwin"], "requires": { "anyBins": ["python3"] } } }
---

# MLX Local Inference Stack

Full local AI inference on Apple Silicon Macs. All services expose OpenAI-compatible APIs.

## Services Overview

| Service | Port | Access | Models |
|---------|------|--------|--------|
| **LLM + Whisper + Embedding** | 8787 | LAN (`0.0.0.0`) | qwen3-14b, gemma-3-12b, whisper-large-v3-turbo, qwen3-embedding-0.6b/4b |
| **ASR (Qwen3-ASR)** | 8788 | localhost only | Qwen3-ASR-1.7B-8bit |
| **Transcribe Daemon** | — | file-based | Uses ASR + LLM |

LaunchAgents: `com.mlx-server` (8787), `com.mlx-audio-server` (8788), `com.mlx-transcribe-daemon`

---

## 1. LLM — Local Chat Completions

### Models

| Model ID | Params | Best For |
|----------|--------|----------|
| `qwen3-14b` | 14B 4bit | Chinese, deep reasoning (built-in think mode) |
| `gemma-3-12b` | 12B 4bit | English, code generation |

### API

```bash
curl -X POST http://localhost:8787/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-14b",
    "messages": [{"role": "user", "content": "Hello"}],
    "temperature": 0.7,
    "max_tokens": 2048
  }'
```

Add `"stream": true` for streaming.

### Python

```python
from openai import OpenAI
client = OpenAI(base_url="http://localhost:8787/v1", api_key="unused")
response = client.chat.completions.create(
    model="qwen3-14b",
    messages=[{"role": "user", "content": "Hello"}],
    temperature=0.7, max_tokens=2048
)
print(response.choices[0].message.content)
```

### Qwen3 Think Mode

Qwen3 may include `<think>...</think>` chain-of-thought tags. Strip them:
```python
import re
text = re.sub(r'<think>.*?</think>\s*', '', text, flags=re.DOTALL)
```

### Model Selection Guide

| Scenario | Recommended |
|----------|-------------|
| Chinese text | `qwen3-14b` |
| Cantonese | `qwen3-14b` |
| English writing | `gemma-3-12b` |
| Code generation | Either |
| Deep reasoning | `qwen3-14b` (think mode) |
| Quick Q&A | `gemma-3-12b` |

---

## 2. ASR — Speech-to-Text

### Qwen3-ASR (best for Chinese/Cantonese)

```bash
curl -X POST http://127.0.0.1:8788/v1/audio/transcriptions \
  -F "file=@audio.wav" \
  -F "model=mlx-community/Qwen3-ASR-1.7B-8bit" \
  -F "language=zh"
```

### Whisper (multilingual, 99 languages)

```bash
curl -X POST http://localhost:8787/v1/audio/transcriptions \
  -F "file=@audio.wav" \
  -F "model=whisper-large-v3-turbo"
```

### ASR Model Comparison

| | Qwen3-ASR (port 8788) | Whisper (port 8787) |
|---|---|---|
| Chinese/Cantonese | **Strong** | Average |
| Multilingual | No | Yes (99 langs) |
| LAN access | No (localhost) | Yes |
| Loading | On-demand | Always loaded |

### Supported audio formats

wav, mp3, m4a, flac, ogg, webm

### Long audio

Split into 10-min chunks first:
```bash
ffmpeg -y -ss 0 -t 600 -i long.wav -ar 16000 -ac 1 chunk_000.wav
```

---

## 3. Embeddings — Text Vectorization

### Models

| Model ID | Size | Use Case |
|----------|------|----------|
| `qwen3-embedding-0.6b` | 0.6B 4bit | Fast retrieval, low latency |
| `qwen3-embedding-4b` | 4B 4bit | High-accuracy semantic matching |

### API

```bash
curl -X POST http://localhost:8787/v1/embeddings \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-embedding-0.6b", "input": "text to embed"}'
```

### Batch

```bash
curl -X POST http://localhost:8787/v1/embeddings \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-embedding-4b", "input": ["text 1", "text 2"]}'
```

---

## 4. OCR — Image Text Extraction

### Default Model: PaddleOCR-VL-1.5-6bit

| Item | Value |
|------|-------|
| Model ID | `paddleocr-vl-6bit` |
| Speed | ~185 t/s |
| Memory | ~3.3 GB |
| Prompt | `OCR:` |

### CLI

```bash
cd ~/.mlx-server/venv
python -m mlx_vlm.generate \
  --model mlx-community/PaddleOCR-VL-1.5-6bit \
  --image image.jpg \
  --prompt "OCR:" \
  --max-tokens 512 --temp 0.0
```

### Python

```python
from mlx_vlm import generate, load
from mlx_vlm.prompt_utils import apply_chat_template
from mlx_vlm.utils import load_config

model, processor = load("mlx-community/PaddleOCR-VL-1.5-6bit")
config = load_config("mlx-community/PaddleOCR-VL-1.5-6bit")
prompt = apply_chat_template(processor, config, "OCR:", num_images=1)
out = generate(model, processor, prompt, "image.jpg",
               max_tokens=512, temperature=0.0, verbose=False)
print(out.text if hasattr(out, "text") else out)
```

### Notes
- Prompt must be exactly `OCR:` for PaddleOCR-VL
- `temperature=0.0` for deterministic output
- RGBA images must be converted to RGB first
- Venv: `~/.mlx-server/venv`

---

## 5. TTS — Text-to-Speech

### Model: Qwen3-TTS (cached, not auto-served)

| Item | Value |
|------|-------|
| Model | Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit |
| Memory | ~2GB |
| Feature | Custom voice cloning |

### CLI

```bash
~/.mlx-server/venv/bin/mlx_audio.tts.generate \
  --model mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit \
  --text "你好，这是一段测试语音"
```

### As API (via mlx_audio.server on port 8788)

```bash
curl -X POST http://127.0.0.1:8788/v1/audio/speech \
  -H "Content-Type: application/json" \
  -d '{
    "model": "mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit",
    "input": "你好世界"
  }' --output speech.wav
```

---

## 6. Transcribe Daemon — Automatic Batch Transcription

Drop audio files into `~/transcribe/` for automatic processing:

1. Daemon detects file (polls every 15s)
2. **Phase 1**: Transcribe via Qwen3-ASR → `filename_raw.md`
3. **Phase 2**: Correct via Qwen3-14B LLM → `filename_corrected.md`
4. Move results to `~/transcribe/done/`

### LLM Correction Rules
- Fix homophone errors (的/得/地, 在/再)
- Preserve Cantonese characters (嘅、唔、咁、喺、冇、佢)
- Add punctuation and paragraphs
- Remove filler words

### Supported formats
wav, mp3, m4a, flac, ogg, webm

---

## Service Management

```bash
# LLM + Whisper + Embedding server (port 8787)
launchctl kickstart -k gui/$(id -u)/com.mlx-server

# ASR server (port 8788)
launchctl kickstart -k gui/$(id -u)/com.mlx-audio-server

# Transcribe daemon
launchctl kickstart gui/$(id -u)/com.mlx-transcribe-daemon

# Logs
tail -f ~/.mlx-server/logs/server.log
tail -f ~/.mlx-server/logs/mlx-audio-server.err.log
tail -f ~/.mlx-server/logs/transcribe-daemon.err.log
```

## Requirements

- Apple Silicon Mac (M1/M2/M3/M4)
- Python 3.10+ with mlx, mlx-lm, mlx-audio, mlx-vlm
- Recommended: 32GB+ RAM for running multiple models

## [Additional Markdown]

### README.md

<p align="center">
  <h1 align="center">🧠 MLX Local Inference Stack</h1>
  <p align="center">
    Give your Apple Silicon Mac the power to hear, see, read, speak, think — all locally.
  </p>
  <p align="center">
    <a href="https://clawhub.ai/skills/mlx-local-inference"><img src="https://img.shields.io/badge/ClawHub-mlx--local--inference-FF5A36?style=flat-square" alt="ClawHub"></a>
    <a href="#"><img src="https://img.shields.io/badge/platform-macOS%20Apple%20Silicon-000?style=flat-square&logo=apple&logoColor=white" alt="Platform"></a>
    <a href="#"><img src="https://img.shields.io/badge/runtime-MLX-blue?style=flat-square" alt="MLX"></a>
    <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green?style=flat-square" alt="License"></a>
  </p>
  <p align="center">
    <a href="README_CN.md"><b>中文</b></a> · English
  </p>
</p>

---

## One-Line Install

If you're running [OpenClaw](https://github.com/openclaw/openclaw) (or any agent with ClawHub support), just say:

> **"Install the mlx-local-inference skill"**

Your agent will run `clawhub install mlx-local-inference` and pick it up on the next session. That's it — your Mac gains local AI superpowers.

Or install manually:

```bash
clawhub install mlx-local-inference
```

Or clone directly:

```bash
git clone https://github.com/bendusy/mlx-local-inference.git
```

## Why This Exists

Your M-series Mac has a powerful Neural Engine and unified memory sitting right there — yet most AI workflows still send every request to the cloud. That's wasteful, slow, and unnecessary for a huge number of tasks.

**MLX Local Inference Stack** turns your Mac into a fully self-contained AI workstation. We've tested and curated the best-performing MLX models across every modality — speech recognition, text generation, OCR, text-to-speech, and embeddings — so you don't have to. One install, and your Mac can **hear, see, read, speak, and think**, entirely offline.

This is especially useful when paired with AI agents like [OpenClaw](https://github.com/openclaw/openclaw). Instead of routing every tool call through cloud APIs, the agent can leverage your local hardware for transcription, text correction, document reading, voice output, and semantic search — making interactions faster, cheaper, and more private.

## What Your Mac Gains

| Ability | What It Does | Curated Model |
|:--------|:-------------|:--------------|
| 👂 **Hear** | Transcribe speech — Cantonese, Mandarin, English, or any mix; 99 languages total | Qwen3-ASR-1.7B · Whisper-v3-turbo |
| 👁️ **See** | Extract text from photos, screenshots, receipts, documents | PaddleOCR-VL-1.5 |
| 🧠 **Think** | Chat, reason, write code, translate, summarize | Qwen3-14B · Gemma3-12B |
| 🗣️ **Speak** | Generate natural speech with custom voice cloning | Qwen3-TTS-1.7B |
| 📐 **Understand** | Vectorize text for semantic search, RAG, and document indexing | Qwen3-Embedding 0.6B · 4B |
| 📝 **Transcribe** | Drop an audio file, get corrected transcripts automatically | ASR + LLM correction pipeline |

Every model was selected through hands-on testing for quality, speed, and memory efficiency on Apple Silicon. They're packaged together as one coherent stack — not a collection of random tools, but an integrated local AI runtime.

## How It Fits Together

```
                        ┌─────────────────┐
                        │   Your Agent    │
                        │  (OpenClaw etc) │
                        └────────┬────────┘
                                 │ OpenAI-compatible API
                 ┌───────────────┼───────────────┐
                 ▼               ▼               ▼
          ┌────────────┐  ┌───────────┐  ┌────────────┐
          │  Port 8787 │  │ Port 8788 │  │    CLI     │
          │  always-on │  │ on-demand │  │  on-demand │
          │            │  │           │  │            │
          │ · LLM      │  │ · ASR     │  │ · OCR      │
          │ · Whisper  │  │ · TTS     │  │            │
          │ · Embed    │  │           │  │            │
          └────────────┘  └───────────┘  └────────────┘
                 │               │               │
                 └───────────────┴───────────────┘
                                 │
                    ┌────────────┴────────────┐
                    │   Apple Silicon (MLX)   │
                    │   Unified Memory GPU    │
                    └─────────────────────────┘
```

### Keep-Alive & On-Demand Loading

Not everything needs to run all the time. The stack uses a hybrid strategy:

- **Always-on (Port 8787):** The main service stays resident as a launchd daemon. LLM and Whisper models are kept warm in memory for instant response. This is where your agent sends most requests.
- **On-demand (Port 8788):** Qwen3-ASR and TTS models load into memory only when called, then can be unloaded to free RAM. This is ideal for models you use less frequently.
- **CLI-only:** OCR runs as a one-shot Python command — no daemon, no memory cost when idle.

The transcription daemon coordinates this intelligently: it loads ASR for transcription, unloads it when done, then loads the LLM for correction — avoiding memory contention on 16 GB machines.

You can unload any on-demand model manually:

```bash
# Free ASR model memory
curl -X DELETE "http://localhost:8788/models?model_name=mlx-community/Qwen3-ASR-1.7B-8bit"
```

## Requirements

- Apple Silicon Mac (M1 / M2 / M3 / M4)
- macOS 14+
- Python 3.10+
- 32 GB+ RAM recommended (16 GB works with keep-alive/on-demand strategy)

## Usage

### 🧠 Think — LLM Chat

```bash
curl http://localhost:8787/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-14b",
    "messages": [{"role": "user", "content": "Explain quantum computing briefly"}]
  }'
```

<details>
<summary>Python</summary>

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8787/v1", api_key="unused")
r = client.chat.completions.create(
    model="qwen3-14b",
    messages=[{"role": "user", "content": "Hello"}],
)
print(r.choices[0].message.content)
```

</details>

Two LLMs are included: **Qwen3-14B** (strongest Chinese + reasoning with built-in chain-of-thought) and **Gemma3-12B** (fast English + code). Pick based on your task.

### 👂 Hear — Speech Recognition

```bash
# Cantonese / Mandarin / Chinese-English mix → Qwen3-ASR
curl http://localhost:8788/v1/audio/transcriptions \
  -F file=@audio.wav -F model=mlx-community/Qwen3-ASR-1.7B-8bit -F language=zh

# English or any of 99 languages → Whisper
curl http://localhost:8787/v1/audio/transcriptions \
  -F file=@audio.wav -F model=whisper-large-v3-turbo
```

**Multi-language support:** Real conversations aren't monolingual. If you mix Cantonese, English, and Mandarin in the same audio (as many people do), Qwen3-ASR handles it natively. For pure non-Chinese audio, Whisper covers 99 languages. Set the `language` parameter to guide recognition, or omit it for auto-detection.

Supported formats: `wav`, `mp3`, `m4a`, `flac`, `ogg`, `webm`

### 👁️ See — OCR

```bash
python -m mlx_vlm.generate \
  --model mlx-community/PaddleOCR-VL-1.5-6bit \
  --image document.jpg --prompt "OCR:" --max-tokens 512 --temp 0.0
```

### 🗣️ Speak — Text-to-Speech

```bash
curl http://localhost:8788/v1/audio/speech \
  -H "Content-Type: application/json" \
  -d '{"model":"mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit","input":"Hello world"}' \
  -o speech.wav
```

### 📐 Understand — Embeddings

```bash
curl http://localhost:8787/v1/embeddings \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-embedding-0.6b", "input": ["document 1", "document 2"]}'
```

Two sizes: **0.6B** for fast retrieval, **4B** for high-accuracy semantic matching.

### 📝 Transcribe — Auto Pipeline

Drop audio files into `~/transcribe/` and walk away:

1. Qwen3-ASR transcribes → `filename_raw.md`
2. Qwen3-14B corrects errors, adds punctuation → `filename_corrected.md`
3. Results archived to `~/transcribe/done/`

The correction LLM adapts to the source language — it preserves Cantonese characters (嘅/唔/咁/喺) when the audio is Cantonese, uses standard Mandarin for Mandarin input, and handles mixed-language content naturally. You can customize the correction prompt in the daemon script to match your language preferences.

## Model Selection

Every model was chosen for the best balance of quality and efficiency on Apple Silicon:

| Modality | Model | Why This One |
|:---------|:------|:-------------|
| LLM (Chinese) | Qwen3-14B 4bit | Best bilingual performance at this size; native chain-of-thought |
| LLM (English) | Gemma3-12B 4bit | Fast, strong code generation, lean memory footprint |
| ASR (Chinese) | Qwen3-ASR-1.7B 8bit | Superior Cantonese/Mandarin/mixed accuracy, on-demand loading |
| ASR (Multi) | Whisper-v3-turbo | 99 languages, always loaded, battle-tested |
| Embedding (Fast) | Qwen3-Embedding-0.6B 4bit | Low latency, good enough for most retrieval |
| Embedding (Accurate) | Qwen3-Embedding-4B 4bit | High-precision semantic matching |
| OCR | PaddleOCR-VL-1.5 6bit | ~185 tokens/s, 3.3 GB, best accuracy-to-speed ratio |
| TTS | Qwen3-TTS-1.7B 8bit | Custom voice cloning, ~2 GB |

## Upgrading Models

The MLX ecosystem moves fast — new and better quantized models appear regularly. When you want to swap in a newer model:

1. **Download the new model:**
   ```bash
   huggingface-cli download mlx-community/<new-model-name>
   ```

2. **Update the server config** (`~/.mlx-server/config.yaml`):
   ```yaml
   models:
     - model: mlx-community/<new-model-name>
       model_id: qwen3-14b  # keep the same alias for compatibility
   ```

3. **Restart the service:**
   ```bash
   launchctl kickstart -k gui/$(id -u)/com.mlx-server
   ```

Your agent and all API calls continue using the same model ID — zero client-side changes. The `references/` docs in this repo list the exact models we've tested; check [mlx-community](https://huggingface.co/mlx-community) on Hugging Face for newer releases.

**Tip:** When a major new model drops (e.g., Qwen4, Gemma4), we'll publish an updated version of this skill via ClawHub. Update with:

```bash
clawhub update mlx-local-inference
```

Or just tell your agent: **"Update the mlx-local-inference skill."**

## Service Management

```bash
# Main service (LLM + Whisper + Embedding) — always-on
launchctl kickstart -k gui/$(id -u)/com.mlx-server

# ASR + TTS service — on-demand models
launchctl kickstart -k gui/$(id -u)/com.mlx-audio-server

# Auto-transcription daemon
launchctl kickstart gui/$(id -u)/com.mlx-transcribe-daemon
```

## Project Structure

```
mlx-local-inference/
├── SKILL.md              # OpenClaw skill definition
├── README.md             # English (this file)
├── README_CN.md          # 中文
├── LICENSE
└── references/           # Detailed per-model documentation
    ├── asr-qwen3.md
    ├── asr-whisper.md
    ├── embedding-qwen3.md
    ├── llm-qwen3-14b.md
    ├── llm-gemma3-12b.md
    ├── llm-models-reference.md
    ├── ocr.md
    ├── transcribe-daemon.md
    └── tts-qwen3.md
```

## Contributing

Issues and PRs welcome. See `references/` for detailed technical documentation on each model.

## License

[MIT](LICENSE)

### README_CN.md

<p align="center">
  <h1 align="center">🧠 MLX 本地推理全家桶</h1>
  <p align="center">
    让你的 Apple Silicon Mac 学会听、看、读、说、想 — 完全本地化。
  </p>
  <p align="center">
    <a href="https://clawhub.ai/skills/mlx-local-inference"><img src="https://img.shields.io/badge/ClawHub-mlx--local--inference-FF5A36?style=flat-square" alt="ClawHub"></a>
    <a href="#"><img src="https://img.shields.io/badge/平台-macOS%20Apple%20Silicon-000?style=flat-square&logo=apple&logoColor=white" alt="Platform"></a>
    <a href="#"><img src="https://img.shields.io/badge/运行时-MLX-blue?style=flat-square" alt="MLX"></a>
    <a href="LICENSE"><img src="https://img.shields.io/badge/许可证-MIT-green?style=flat-square" alt="License"></a>
  </p>
  <p align="center">
    <a href="README.md">English</a> · <b>中文</b>
  </p>
</p>

---

## 一句话安装

如果你在用 [OpenClaw](https://github.com/openclaw/openclaw)（或任何支持 ClawHub 的智能体），直接跟它说：

> **"帮我安装 mlx-local-inference 这个 skill"**

智能体会自动执行 `clawhub install mlx-local-inference`，下个会话就生效。就这么简单 — 你的 Mac 立刻获得本地 AI 能力。

手动安装：

```bash
clawhub install mlx-local-inference
```

或直接克隆：

```bash
git clone https://github.com/bendusy/mlx-local-inference.git
```

## 为什么做这个

你的 M 系列 Mac 有强大的 Neural Engine 和统一内存，但大多数 AI 工作流仍然把每个请求发到云端 — 慢、贵、还有隐私顾虑。

**MLX Local Inference Stack** 把你的 Mac 变成一台自给自足的 AI 工作站。我们逐一测试并精选了各模态下表现最好的 MLX 模型 — 语音识别、文字生成、OCR、语音合成、向量嵌入 — 打包成一套开箱即用的本地推理方案。装上之后，你的 Mac 就拥有了**听、看、读、说、想**的完整能力，全程离线。

搭配 [OpenClaw](https://github.com/openclaw/openclaw) 等 AI 智能体使用效果尤佳：语音转录、文档识别、文本纠错、语义搜索、语音播报……这些以前依赖云端 API 的环节，现在全部在本地完成，交互更快、成本为零、数据不出机。

## 你的 Mac 获得了什么

| 能力 | 做什么 | 精选模型 |
|:-----|:-------|:---------|
| 👂 **听** | 转录语音 — 粤语、普通话、英语混合输入都行，共支持 99 种语言 | Qwen3-ASR-1.7B · Whisper-v3-turbo |
| 👁️ **看** | 从照片、截图、票据、文档中提取文字 | PaddleOCR-VL-1.5 |
| 🧠 **想** | 对话、推理、写代码、翻译、总结 | Qwen3-14B · Gemma3-12B |
| 🗣️ **说** | 生成自然语音，支持自定义音色克隆 | Qwen3-TTS-1.7B |
| 📐 **理解** | 文本向量化，语义搜索、RAG、文档索引 | Qwen3-Embedding 0.6B · 4B |
| 📝 **转录** | 丢入音频文件，自动获得校对过的文稿 | ASR + LLM 校对流水线 |

每个模型都经过实测筛选，在 Apple Silicon 上取得质量、速度、内存占用的最佳平衡。这不是六个拼凑的工具，而是一套**完整的本地 AI 运行时**。

## 整体架构

```
                        ┌─────────────────┐
                        │    你的智能体    │
                        │ (OpenClaw 等)   │
                        └────────┬────────┘
                                 │ OpenAI 兼容 API
                 ┌───────────────┼───────────────┐
                 ▼               ▼               ▼
          ┌────────────┐  ┌───────────┐  ┌────────────┐
          │  端口 8787  │  │ 端口 8788 │  │   CLI      │
          │  常驻保活   │  │  按需加载  │  │  按需调用   │
          │            │  │           │  │            │
          │ · LLM      │  │ · ASR     │  │ · OCR      │
          │ · Whisper  │  │ · TTS     │  │            │
          │ · Embed    │  │           │  │            │
          └────────────┘  └───────────┘  └────────────┘
                 │               │               │
                 └───────────────┴───────────────┘
                                 │
                    ┌────────────┴────────────┐
                    │   Apple Silicon (MLX)   │
                    │     统一内存 · GPU       │
                    └─────────────────────────┘
```

### 保活与按需加载

不是所有模型都需要常驻内存，本方案采用混合策略：

- **常驻保活（端口 8787）：** 主服务作为 launchd 守护进程常驻运行，LLM 和 Whisper 模型保持在内存中，随时响应。智能体的大部分请求都发到这里。
- **按需加载（端口 8788）：** Qwen3-ASR 和 TTS 模型仅在调用时加载到内存，用完后可卸载释放 RAM，适合使用频率较低的模型。
- **CLI 按需调用：** OCR 以 Python 命令行方式运行，不占守护进程资源，空闲时零内存开销。

转录守护进程会智能协调：先加载 ASR 完成转录，卸载 ASR 释放内存，再加载 LLM 进行校对 — 在 16GB 机器上也能顺畅运行。

手动卸载按需模型释放内存：

```bash
# 释放 ASR 模型内存
curl -X DELETE "http://localhost:8788/models?model_name=mlx-community/Qwen3-ASR-1.7B-8bit"
```

## 环境要求

- Apple Silicon Mac（M1 / M2 / M3 / M4）
- macOS 14+
- Python 3.10+
- 推荐 32GB+ 内存（16GB 配合保活/按需策略也能用）

## 使用示例

### 🧠 想 — LLM 对话

```bash
curl http://localhost:8787/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-14b",
    "messages": [{"role": "user", "content": "用一句话解释量子计算"}]
  }'
```

<details>
<summary>Python 示例</summary>

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8787/v1", api_key="unused")
r = client.chat.completions.create(
    model="qwen3-14b",
    messages=[{"role": "user", "content": "你好"}],
)
print(r.choices[0].message.content)
```

</details>

内置两个 LLM：**Qwen3-14B**（中文最强、自带思维链推理）和 **Gemma3-12B**（英文/代码快速响应），按任务选择即可。

### 👂 听 — 语音识别

```bash
# 粤语 / 普通话 / 中英混合 → Qwen3-ASR
curl http://localhost:8788/v1/audio/transcriptions \
  -F file=@audio.wav -F model=mlx-community/Qwen3-ASR-1.7B-8bit -F language=zh

# 英语或其他 99 种语言 → Whisper
curl http://localhost:8787/v1/audio/transcriptions \
  -F file=@audio.wav -F model=whisper-large-v3-turbo
```

**多语言混合输入：** 真实对话往往不是单一语言。如果你在同一段录音里混合粤语、英语、普通话（很多人的日常），Qwen3-ASR 能原生处理。纯非中文音频则用 Whisper，覆盖 99 种语言。`language` 参数可引导识别方向，也可以省略让模型自动检测。

支持格式：`wav`、`mp3`、`m4a`、`flac`、`ogg`、`webm`

### 👁️ 看 — OCR 文字识别

```bash
python -m mlx_vlm.generate \
  --model mlx-community/PaddleOCR-VL-1.5-6bit \
  --image document.jpg --prompt "OCR:" --max-tokens 512 --temp 0.0
```

### 🗣️ 说 — 语音合成

```bash
curl http://localhost:8788/v1/audio/speech \
  -H "Content-Type: application/json" \
  -d '{"model":"mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit","input":"你好世界"}' \
  -o speech.wav
```

### 📐 理解 — 文本向量化

```bash
curl http://localhost:8787/v1/embeddings \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-embedding-0.6b", "input": ["文档一", "文档二"]}'
```

两个规格：**0.6B** 快速检索，**4B** 高精度语义匹配。

### 📝 转录 — 自动流水线

把音频文件丢进 `~/transcribe/`，其余的交给守护进程：

1. Qwen3-ASR 转录 → `文件名_raw.md`
2. Qwen3-14B 纠错、补标点 → `文件名_corrected.md`
3. 归档至 `~/transcribe/done/`

校对 LLM 会自适应源语言 — 粤语内容保留粤语用字（嘅/唔/咁/喺），普通话内容用标准中文，混合语言也能自然处理。你可以在守护进程脚本中自定义校对 prompt 来匹配你的语言偏好。

不用敲命令，丢文件就行。

## 模型选型依据

每个模型都经过实机测试，在质量与效率之间取最佳平衡：

| 模态 | 模型 | 为什么选它 |
|:-----|:-----|:-----------|
| LLM（中文） | Qwen3-14B 4bit | 同尺寸最强中英双语，内置思维链 |
| LLM（英文） | Gemma3-12B 4bit | 响应快、代码生成强、内存占用低 |
| ASR（中文） | Qwen3-ASR-1.7B 8bit | 粤语/普通话/混合输入准确率最高，按需加载 |
| ASR（多语言） | Whisper-v3-turbo | 99 种语言，常驻内存，久经考验 |
| Embedding（快） | Qwen3-Embedding-0.6B 4bit | 低延迟，日常检索够用 |
| Embedding（精） | Qwen3-Embedding-4B 4bit | 高精度语义匹配 |
| OCR | PaddleOCR-VL-1.5 6bit | ~185 token/s，3.3 GB，精度速度比最优 |
| TTS | Qwen3-TTS-1.7B 8bit | 自定义音色克隆，约 2 GB |

## 升级与替换模型

MLX 生态更新很快，更好的量化模型会不断出现。替换模型只需三步：

1. **下载新模型：**
   ```bash
   huggingface-cli download mlx-community/<新模型名>
   ```

2. **更新服务配置**（`~/.mlx-server/config.yaml`）：
   ```yaml
   models:
     - model: mlx-community/<新模型名>
       model_id: qwen3-14b  # 保持 alias 不变，客户端零改动
   ```

3. **重启服务：**
   ```bash
   launchctl kickstart -k gui/$(id -u)/com.mlx-server
   ```

客户端和智能体继续用同样的 model ID 调用，完全无感切换。`references/` 目录记录了当前测试过的模型，新模型可以在 [mlx-community](https://huggingface.co/mlx-community) 上找到。

**重大版本更新（如 Qwen4、Gemma4）** 时，我们会通过 ClawHub 发布新版本。更新方式：

```bash
clawhub update mlx-local-inference
```

或者直接跟你的智能体说：**"帮我更新 mlx-local-inference"**。

## 服务管理

```bash
# 主服务（LLM + Whisper + Embedding）— 常驻保活
launchctl kickstart -k gui/$(id -u)/com.mlx-server

# ASR + TTS 服务 — 模型按需加载
launchctl kickstart -k gui/$(id -u)/com.mlx-audio-server

# 自动转录守护进程
launchctl kickstart gui/$(id -u)/com.mlx-transcribe-daemon
```

## 目录结构

```
mlx-local-inference/
├── SKILL.md              # OpenClaw 技能定义
├── README.md             # English
├── README_CN.md          # 中文（本文件）
├── LICENSE
└── references/           # 各模型详细技术文档
    ├── asr-qwen3.md
    ├── asr-whisper.md
    ├── embedding-qwen3.md
    ├── llm-qwen3-14b.md
    ├── llm-gemma3-12b.md
    ├── llm-models-reference.md
    ├── ocr.md
    ├── transcribe-daemon.md
    └── tts-qwen3.md
```

## 贡献

欢迎提 Issue 和 PR。各模型的详细技术文档见 `references/` 目录。

## 许可证

[MIT](LICENSE)

### references/asr-qwen3.md

# Qwen3-ASR 语音识别服务

## 基本信息

| 项目 | 值 |
|------|-----|
| 模型 | `mlx-community/Qwen3-ASR-1.7B-8bit` |
| 服务进程 | `mlx_audio.server` |
| 监听地址 | `127.0.0.1:8788`（仅本机访问） |
| 协议 | OpenAI-compatible API |
| 运行环境 | `~/.mlx-server/venv/` |
| 启动脚本 | `~/.mlx-server/start-mlx-audio-server.sh` |
| launchd 服务 | `com.mlx-audio-server` |

## API 调用

### 转录音频

```bash
curl -X POST http://127.0.0.1:8788/v1/audio/transcriptions \
  -F "file=@audio.wav" \
  -F "model=mlx-community/Qwen3-ASR-1.7B-8bit" \
  -F "language=zh"
```

### 响应格式

```json
{
  "text": "转录出的文本内容"
}
```

### Python 调用示例

```python
import httpx

ASR_API = "http://127.0.0.1:8788/v1"
ASR_MODEL = "mlx-community/Qwen3-ASR-1.7B-8bit"

with open("audio.wav", "rb") as f:
    response = httpx.post(
        f"{ASR_API}/audio/transcriptions",
        files={"file": ("audio.wav", f, "audio/wav")},
        data={"model": ASR_MODEL, "language": "zh"},
        timeout=600.0
    )
    print(response.json()["text"])
```

## 支持的音频格式

wav, mp3, m4a, flac, ogg, webm

## 特点

- 擅长普通话和粤语识别
- 支持中英混合语音
- 8bit 量化，内存占用约 2.3GB
- 模型按需加载，首次调用会有加载延迟

## 卸载模型（释放内存）

```bash
curl -X DELETE "http://127.0.0.1:8788/models?model_name=mlx-community/Qwen3-ASR-1.7B-8bit"
```

## 管理命令

```bash
# 启动服务
launchctl kickstart gui/$(id -u)/com.mlx-audio-server

# 停止服务
launchctl kill SIGTERM gui/$(id -u)/com.mlx-audio-server

# 查看状态
launchctl print gui/$(id -u)/com.mlx-audio-server

# 查看日志
tail -f ~/.mlx-server/logs/mlx-audio-server.err.log
```

## 注意事项

- 此服务绑定 `127.0.0.1`，仅限本机调用，局域网设备无法直接访问
- 端口 8788 与 Whisper UI（Gradio）共用，可能存在冲突
- 长音频建议先用 ffmpeg 切分为 10 分钟片段再逐段调用

### references/asr-whisper.md

# Whisper 语音识别服务

## 基本信息

| 项目 | 值 |
|------|-----|
| 模型 | `mlx-community/whisper-large-v3-turbo` |
| 模型 ID | `whisper-large-v3-turbo` |
| 服务进程 | `mlx-openai-server` |
| 监听地址 | `0.0.0.0:8787` |
| 本机地址 | `http://localhost:8787` |
| 协议 | OpenAI-compatible API |
| launchd 服务 | `com.mlx-server` |

## API 调用

### 转录音频

```bash
curl -X POST http://localhost:8787/v1/audio/transcriptions \
  -F "file=@audio.wav" \
  -F "model=whisper-large-v3-turbo"
```

### 响应格式

```json
{
  "text": "转录出的文本内容"
}
```

### Python 调用示例（OpenAI SDK）

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8787/v1", api_key="unused")

with open("audio.wav", "rb") as f:
    transcription = client.audio.transcriptions.create(
        model="whisper-large-v3-turbo",
        file=f
    )
    print(transcription.text)
```

## 与 Qwen3-ASR 的区别

| | Whisper | Qwen3-ASR |
|---|---|---|
| 端口 | 8787（局域网可访问） | 8788（仅本机） |
| 多语言 | 支持 99 种语言 | 中英为主 |
| 粤语能力 | 一般 | 较强 |
| 加载方式 | 随主服务常驻 | 按需加载 |

## Whisper Web UI

另有 Gradio 网页界面可用于手动上传转录：

| 项目 | 值 |
|------|-----|
| 地址 | `http://localhost:8788` |
| launchd 服务 | `com.mlx-whisper-ui` |
| 功能 | 上传音频 → Whisper 转录 → Qwen3-14B 校对 |

## 管理命令

Whisper 模型挂载在主 LLM 服务下，管理命令见 `llm-qwen3-14b.md` 中的服务管理部分。

### references/embedding-qwen3.md

# Qwen3 Embedding 向量化服务

## 基本信息

本机提供两个不同规模的 Embedding 模型，均通过主 LLM 服务器暴露。

| 项目 | 小模型 | 大模型 |
|------|--------|--------|
| 模型 | `mlx-community/Qwen3-Embedding-0.6B-4bit-DWQ` | `mlx-community/Qwen3-Embedding-4B-4bit-DWQ` |
| 模型 ID | `qwen3-embedding-0.6b` | `qwen3-embedding-4b` |
| 参数量 | 0.6B | 4B |
| 适用场景 | 快速检索、低延迟 | 高精度语义匹配 |

### 共用服务信息

| 项目 | 值 |
|------|-----|
| 服务进程 | `mlx-openai-server` |
| 监听地址 | `0.0.0.0:8787` |
| 本机地址 | `http://localhost:8787` |
| 协议 | OpenAI-compatible API |
| launchd 服务 | `com.mlx-server` |

## API 调用

### 生成向量

```bash
curl -X POST http://localhost:8787/v1/embeddings \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-embedding-0.6b",
    "input": "要向量化的文本"
  }'
```

### 批量向量化

```bash
curl -X POST http://localhost:8787/v1/embeddings \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-embedding-4b",
    "input": ["文本一", "文本二", "文本三"]
  }'
```

### 响应格式

```json
{
  "object": "list",
  "data": [
    {
      "object": "embedding",
      "index": 0,
      "embedding": [0.0123, -0.0456, ...]
    }
  ],
  "model": "qwen3-embedding-0.6b",
  "usage": {
    "prompt_tokens": 5,
    "total_tokens": 5
  }
}
```

### Python 调用示例（OpenAI SDK）

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8787/v1", api_key="unused")

# 单条
response = client.embeddings.create(
    model="qwen3-embedding-0.6b",
    input="要向量化的文本"
)
vector = response.data[0].embedding

# 批量
response = client.embeddings.create(
    model="qwen3-embedding-4b",
    input=["文本一", "文本二", "文本三"]
)
vectors = [d.embedding for d in response.data]
```

## 选型建议

- **qwen3-embedding-0.6b**：日常检索、RAG pipeline 中的文档索引，速度快、内存占用低
- **qwen3-embedding-4b**：需要高精度语义匹配的场景，如细粒度相似度排序

### references/llm-gemma3-12b.md

# Gemma 3 12B 本地推理服务

## 基本信息

| 项目 | 值 |
|------|-----|
| 模型 | `mlx-community/gemma-3-text-12b-it-4bit` |
| 模型 ID | `gemma-3-12b` |
| 参数量 | 12B（4bit 量化） |
| 服务进程 | `mlx-openai-server` |
| 监听地址 | `0.0.0.0:8787` |
| 本机地址 | `http://localhost:8787` |
| 协议 | OpenAI-compatible API |
| 最大并发 | 2 |
| Prompt 缓存 | 10 条 |
| launchd 服务 | `com.mlx-server` |

## API 调用

### Chat Completions

```bash
curl -X POST http://localhost:8787/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemma-3-12b",
    "messages": [
      {"role": "user", "content": "Explain recursion in simple terms"}
    ],
    "temperature": 0.7,
    "max_tokens": 2048
  }'
```

### Python 调用示例（OpenAI SDK）

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8787/v1", api_key="unused")

response = client.chat.completions.create(
    model="gemma-3-12b",
    messages=[{"role": "user", "content": "Explain recursion in simple terms"}],
    temperature=0.7,
    max_tokens=2048
)
print(response.choices[0].message.content)
```

## 模型特点

- Google Gemma 3 系列，text-only 版本（纯文本推理，不含视觉能力）
- 英文能力突出，适合英文写作、代码生成、逻辑推理
- Instruction-tuned（it），可直接对话使用
- 4bit 量化，Apple Silicon 上运行流畅

## 与 Qwen3-14B 的选型建议

| | Qwen3-14B | Gemma 3 12B |
|---|---|---|
| 中文能力 | 强 | 一般 |
| 英文能力 | 强 | 强 |
| 代码生成 | 强 | 强 |
| 思维链推理 | 内置 think 模式 | 无 |
| 参数量 | 14B | 12B |
| 推荐场景 | 中文任务、需要深度推理 | 英文任务、快速响应 |

## 服务管理

与 Qwen3-14B 共用同一服务进程，管理命令见 `llm-qwen3-14b.md`。

### references/llm-models-reference.md

# LLM Model Comparison

## Qwen3-14B (`qwen3-14b`)

| Item | Value |
|------|-------|
| Full path | `Qwen/Qwen3-14B-MLX-4bit` |
| Parameters | 14B (4bit quantized) |
| Max concurrency | 2 |
| Prompt cache | 10 |

**Strengths**: Chinese/English bilingual, built-in chain-of-thought reasoning (`<think>` mode), long context, strong instruction following.

**Best for**: Chinese tasks, deep reasoning, text correction/proofreading, translation, complex analysis.

## Gemma 3 12B (`gemma-3-12b`)

| Item | Value |
|------|-------|
| Full path | `mlx-community/gemma-3-text-12b-it-4bit` |
| Parameters | 12B (4bit quantized) |
| Max concurrency | 2 |
| Prompt cache | 10 |

**Strengths**: Strong English, code generation, logical reasoning, instruction-tuned.

**Best for**: English tasks, code generation, fast responses, straightforward Q&A.

## Selection Guide

| Scenario | Recommended |
|----------|-------------|
| Chinese text processing | `qwen3-14b` |
| Cantonese content | `qwen3-14b` |
| English writing | `gemma-3-12b` |
| Code generation | Either (both strong) |
| Deep multi-step reasoning | `qwen3-14b` (think mode) |
| Quick factual Q&A | `gemma-3-12b` |
| Translation (any direction) | `qwen3-14b` |

## Also Cached (Not Loaded)

These models are downloaded but not currently served:

- `mlx-community/gemma-3-12b-it-qat-4bit` — alternative Gemma 3 quantization
- `moxin-org/MiniCPM4-SALA-9B-8bit-mlx` — MiniCPM4 9B

To serve them, add entries to `~/.mlx-server/config.yaml` and restart the service.

### references/llm-qwen3-14b.md

# Qwen3-14B 本地推理服务

## 基本信息

| 项目 | 值 |
|------|-----|
| 模型 | `Qwen/Qwen3-14B-MLX-4bit` |
| 模型 ID | `qwen3-14b` |
| 参数量 | 14B（4bit 量化） |
| 服务进程 | `mlx-openai-server` |
| 监听地址 | `0.0.0.0:8787` |
| 本机地址 | `http://localhost:8787` |
| 协议 | OpenAI-compatible API |
| 最大并发 | 2 |
| Prompt 缓存 | 10 条 |
| launchd 服务 | `com.mlx-server` |
| 配置文件 | `~/.mlx-server/config.yaml` |

## API 调用

### Chat Completions

```bash
curl -X POST http://localhost:8787/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-14b",
    "messages": [
      {"role": "system", "content": "你是一个有帮助的助手。"},
      {"role": "user", "content": "你好"}
    ],
    "temperature": 0.7,
    "max_tokens": 2048
  }'
```

### 流式输出

```bash
curl -X POST http://localhost:8787/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-14b",
    "messages": [{"role": "user", "content": "写一首诗"}],
    "stream": true
  }'
```

### Python 调用示例（OpenAI SDK）

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8787/v1", api_key="unused")

# 普通调用
response = client.chat.completions.create(
    model="qwen3-14b",
    messages=[
        {"role": "system", "content": "你是一个有帮助的助手。"},
        {"role": "user", "content": "解释量子计算"}
    ],
    temperature=0.7,
    max_tokens=2048
)
print(response.choices[0].message.content)

# 流式调用
stream = client.chat.completions.create(
    model="qwen3-14b",
    messages=[{"role": "user", "content": "写一首诗"}],
    stream=True
)
for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="")
```

## 模型特点

- Qwen3 系列旗舰模型，支持思维链推理（think 模式）
- 中英双语能力强，擅长中文理解和生成
- 支持长上下文
- 4bit 量化，Apple Silicon 上运行流畅

## 注意事项

- 模型默认启用思维链，响应中可能包含 `<think>...</think>` 标签，使用时建议正则过滤：
  ```python
  import re
  text = re.sub(r'<think>.*?</think>\s*', '', text, flags=re.DOTALL)
  ```
- `api_key` 参数必须传但值随意，填 `"unused"` 即可

## 服务管理

```bash
# 启动
launchctl kickstart gui/$(id -u)/com.mlx-server

# 停止
launchctl kill SIGTERM gui/$(id -u)/com.mlx-server

# 重启
launchctl kickstart -k gui/$(id -u)/com.mlx-server

# 查看状态
launchctl print gui/$(id -u)/com.mlx-server

# 查看日志
tail -f ~/.mlx-server/logs/server.log
```

## 同服务下的其他模型

此服务（端口 8787）同时托管以下模型，详见各自文档：

- `gemma-3-12b` → 见 `llm-gemma3-12b.md`
- `whisper-large-v3-turbo` → 见 `asr-whisper.md`
- `qwen3-embedding-0.6b` / `qwen3-embedding-4b` → 见 `embedding-qwen3.md`

### references/ocr.md

---
name: local-ocr
description: >
  Local OCR (optical character recognition) on this Mac (localhost) via MLX.
  Default model: PaddleOCR-VL-1.5-6bit (fastest, lowest memory, best accuracy).
  Supports Chinese, English, mixed text, scene text, receipts, documents.
  Use when the user needs to extract text from images, do OCR on photos/screenshots/scans/PDFs,
  read text in pictures, digitize documents, or any image-to-text task that should run locally.
---

# Local OCR

Host IP: `localhost` | Port: `8787` | LAN accessible

## Default Model

| Item | Value |
|------|-------|
| Model | PaddleOCR-VL-1.5-6bit |
| Model ID | `paddleocr-vl-6bit` |
| HuggingFace path | `mlx-community/PaddleOCR-VL-1.5-6bit` |
| Speed | ~185 t/s |
| Memory | ~3.3 GB |
| Prompt | `OCR:` |

Also available: `paddleocr-vl-8bit` (same accuracy, slightly slower).

## Python (mlx-vlm direct)

```python
from mlx_vlm import generate, load
from mlx_vlm.prompt_utils import apply_chat_template
from mlx_vlm.utils import load_config

model, processor = load("mlx-community/PaddleOCR-VL-1.5-6bit")
config = load_config("mlx-community/PaddleOCR-VL-1.5-6bit")

prompt = apply_chat_template(processor, config, "OCR:", num_images=1)
out = generate(model, processor, prompt, "image.jpg",
               max_tokens=512, temperature=0.0, verbose=False)
print(out.text if hasattr(out, "text") else out)
```

## CLI

```bash
cd ~/.mlx-server/venv
python -m mlx_vlm.generate \
  --model mlx-community/PaddleOCR-VL-1.5-6bit \
  --image image.jpg \
  --prompt "OCR:" \
  --max-tokens 512 \
  --temp 0.0
```

## Batch OCR

```python
from pathlib import Path
from mlx_vlm import generate, load
from mlx_vlm.prompt_utils import apply_chat_template
from mlx_vlm.utils import load_config

model, processor = load("mlx-community/PaddleOCR-VL-1.5-6bit")
config = load_config("mlx-community/PaddleOCR-VL-1.5-6bit")

for img in sorted(Path("images/").glob("*.jpg")):
    prompt = apply_chat_template(processor, config, "OCR:", num_images=1)
    out = generate(model, processor, prompt, str(img),
                   max_tokens=512, temperature=0.0, verbose=False)
    text = out.text if hasattr(out, "text") else str(out)
    print(f"{img.name}: {text}")
```

## Notes

- Venv: `~/.mlx-server/venv` (activate or use full path to python)
- Prompt must be exactly `OCR:` for PaddleOCR-VL models
- `temperature=0.0` for deterministic output
- RGBA images (alpha-only content) must be converted to RGB first:
  ```python
  from PIL import Image
  img = Image.open("rgba.png").convert("RGB")
  img.save("rgb.jpg")
  ```
- High-res images (>3MB) may take longer; resize if speed matters

## Service Management

```bash
launchctl kickstart -k gui/$(id -u)/com.mlx-server
```

### references/transcribe-daemon.md

# 自动转录守护进程

## 基本信息

| 项目 | 值 |
|------|-----|
| 功能 | 监听目录，自动转录音频并 LLM 校对 |
| 监听目录 | `~/transcribe/` |
| 输出目录 | `~/transcribe/done/` |
| 服务进程 | `transcribe-daemon.py` |
| launchd 服务 | `com.mlx-transcribe-daemon` |
| 脚本路径 | `~/.mlx-server/transcribe-daemon.py` |

## 使用方式

将音频文件放入 `~/transcribe/` 目录，守护进程会自动处理：

1. **Phase 1 - ASR 转录**：调用 Qwen3-ASR（端口 8788）将音频转为文字，生成 `文件名_raw.md`
2. **Phase 2 - LLM 校对**：卸载 ASR 模型释放内存，调用 Qwen3-14B（端口 8787）校对文本，生成 `文件名_corrected.md`
3. **归档**：将原始音频和结果移入 `~/transcribe/done/`

## 支持的音频格式

wav, mp3, m4a, flac, ogg, webm

## 处理参数

| 参数 | 值 |
|------|-----|
| 轮询间隔 | 15 秒 |
| 长音频切片 | 10 分钟/段 |
| LLM 校对分块 | 每块约 2000 字符 |
| LLM temperature | 0.3 |

## 依赖服务

- `com.mlx-audio-server`（端口 8788）— Qwen3-ASR 转录
- `com.mlx-server`（端口 8787）— Qwen3-14B 校对

两个服务都需要运行，守护进程才能完成全流程。

## 校对规则

- 修正同音字错误（的/得/地，在/再，他/她）
- 粤语内容保留粤语用字（嘅、唔、咁、喺、冇、佢、啲、嘢）
- 添加标点和分段
- 去除语气词和重复
- 修正领域专有名词

## 管理命令

```bash
# 启动
launchctl kickstart gui/$(id -u)/com.mlx-transcribe-daemon

# 停止
launchctl kill SIGTERM gui/$(id -u)/com.mlx-transcribe-daemon

# 查看日志
tail -f ~/.mlx-server/logs/transcribe-daemon.err.log
```

## 注意事项

- 为避免内存争用，ASR 和 LLM 不会同时加载，转录完所有文件后才开始校对
- 文件写入过程中不会被处理（通过文件大小稳定性检测）
- 处理中的文件会生成 `.processing` 标记，异常退出后重启会自动清理

### references/tts-qwen3.md

# Qwen3-TTS 语音合成（未启用）

## 基本信息

| 项目 | 值 |
|------|-----|
| 模型 | `mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit` |
| 状态 | 已下载，未部署服务 |
| 缓存路径 | `~/.cache/huggingface/hub/models--mlx-community--Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit/` |

## 当前状态

模型权重已缓存在本机，但未配置到任何运行中的服务。如需启用，可通过 `mlx-audio` 加载：

### 命令行调用

```bash
~/.mlx-server/venv/bin/mlx_audio.tts.generate \
  --model mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit \
  --text "你好，这是一段测试语音"
```

### Python 调用

```python
from mlx_audio.tts import generate

generate(
    model="mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit",
    text="你好，这是一段测试语音"
)
```

### 如需作为 API 服务运行

可通过 `mlx_audio.server` 提供 TTS 能力，目前该服务仅配置了 ASR，如需同时提供 TTS 需调整启动参数。

## 备注

此模型为 CustomVoice 版本，支持自定义音色克隆。8bit 量化，内存占用约 2GB。


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bendusy",
  "slug": "mlx-local-inference",
  "displayName": "MLX Local Inference Stack",
  "latest": {
    "version": "2.2.0",
    "publishedAt": 1772009423760,
    "commit": "https://github.com/openclaw/skills/commit/ac7b98c7bbf55e90864f48298b83912e4a73ebf5"
  },
  "history": [
    {
      "version": "2.0.0",
      "publishedAt": 1772006380738,
      "commit": "https://github.com/openclaw/skills/commit/6c1161922e6ee67c695df092220f46f6aec7b38f"
    }
  ]
}
```

