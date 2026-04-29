---
name: telegram-multilingual-voice-reply
description: "Smart Telegram reply workflow for OpenClaw: if the user sends text, reply with text; if the user sends a voice note/audio, transcribe locally using the installed mlx_audio (default Qwen3-ASR on Apple Silicon), then generate a meaningful reply in the same language. Send back a Telegram voice note with a caption so the user receives ONE message containing both voice+text (the caption text must match the voice content exactly). Follow the input language (Chinese→Chinese, English→English) unless the user explicitly requests a different language."
---

# Telegram Multilingual Voice Reply（多语言语音智能回复）

目标：在 Telegram 跟 OpenClaw 聊天时实现“语音优先 + 多语言跟随”的智能回复：

- **你发文字** → 默认只发**文字回复**（不触发 ASR；默认也不触发 TTS）。
- **你发语音** → 本地 STT 转写后理解语义，生成“有意义的回复”。默认用 **一条 Voice Message + caption** 发送（语音+文字同条，且内容一致）。
- **语言跟随**：你用中文我用中文；你用英文我用英文；除非你明确要求指定语言（也支持方言/口吻要求，但 TTS 受模型限制）。

## Default models

- STT 默认：`mlx-community/Qwen3-ASR-0.6B-8bit`
- （可选）Forced alignment：`mlx-community/Qwen3-ForcedAligner-0.6B-8bit`

> 需要模型清单/更多上游用法：`references/qwen3-asr-notes.md`

## How to use (agent workflow)

### A) 输入是文字（text message）

- **永不触发 ASR**。
- 默认只发文字回复。
- 只有当用户明确说“用语音回复/发语音/voice reply”时：
  - 生成回复文本 `reply_text`
  - 生成 voice note（见下方“Telegram 单条消息”）
  - 发送 **一条** Voice Message（caption=`reply_text`，且与语音内容一致）

### B) 输入是语音（voice note / audio）

- 默认必走 ASR（否则无法“智能回复”）。
- 然后根据用户意图决定是否触发 TTS：
  - 用户说“只要文字/文字回复/不要语音” → **ASR + 文字回复**（不 TTS）。
  - 否则（默认真实场景） → **ASR + 生成回复 + 单条 voice+caption**（走 TTS）。

#### 语音→转写（本地、Apple Silicon）

```bash
python3 scripts/mlx_asr.py --audio /path/to/audio.ogg --language Chinese
```

> 注：Telegram 常见是 ogg/opus。`mlx_asr.py` 已支持 CLI fallback，并会在需要时用 ffmpeg 转 wav。

#### Telegram 单条消息（语音 + 文字在同一条）

Telegram 支持给 voice note 附带 caption，使得“语音条 + 下方文字”显示为**同一条消息**（你截图里的效果）。

1) 用 `scripts/mlx_tts_voice.py` 生成 Telegram 友好的 `.ogg/opus`：

```bash
python3 scripts/mlx_tts_voice.py --text "<reply_text>" --out /tmp/reply.ogg
```

2) 用 OpenClaw `message` 工具发送（voice note + caption）：
- `asVoice: true`
- `path/filePath`: 上一步生成的 `reply.ogg`
- `caption`: **同一段 reply_text**（必须与语音内容一致）

> 说明：OpenClaw 的 `tts` 工具通常会把语音作为单独消息发送，无法保证 caption 同条承载。

## Options / overrides

- 用户说“只用文字回复/不要语音” → 只发文字。
- 用户说“只用语音回复/不要文字” → 只发语音（仍然保持内容一致）。
- 用户说“用英文/用中文回复” → 覆盖默认语言跟随策略。

## Troubleshooting

- `failed to import mlx_audio`：当前 `python3` 环境里没有安装到 `mlx_audio`。请用安装 `mlx_audio` 的同一个解释器/venv 运行。
- 音频格式问题：Telegram 常见 voice note 是 `ogg/opus`。如转写失败，优先把音频转成 wav 再试（或确保系统具备相应解码能力）。

## [Additional Markdown]

### references/qwen3-asr-notes.md

# Qwen3-ASR (mlx_audio) quick notes (used by telegram-voice-smart-reply)

Source (upstream README): https://github.com/Blaizzy/mlx-audio/blob/main/mlx_audio/stt/models/qwen3_asr/README.md

## Models

- ASR:
  - `mlx-community/Qwen3-ASR-0.6B-8bit`
  - `mlx-community/Qwen3-ASR-1.7B-8bit`
- Forced aligner:
  - `mlx-community/Qwen3-ForcedAligner-0.6B-8bit`

## Supported languages (upstream)

Chinese, Cantonese, English, German, Spanish, French, Italian, Portuguese, Russian, Korean, Japanese

## Upstream CLI examples

```bash
uv run mlx_audio.stt.generate --model mlx-community/Qwen3-ASR-0.6B-8bit --audio audio.wav --output-path output
uv run mlx_audio.stt.generate --model mlx-community/Qwen3-ASR-1.7B-8bit --audio audio.wav --output-path output --language English
uv run mlx_audio.stt.generate --model mlx-community/Qwen3-ASR-0.6B-8bit --audio audio.wav --output-path output --stream

uv run mlx_audio.stt.generate --model mlx-community/Qwen3-ForcedAligner-0.6B-8bit --audio audio.wav --text "The transcript to align" --language English
```

## Python API shape (upstream)

- `from mlx_audio.stt import load`
- `model = load(<model_id>)`
- `result = model.generate(<audio>, language=...)`
- `result.text` is the full transcription
- `result.segments` contains `[{"text": ..., "start": ..., "end": ...}, ...]`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "pengling9405",
  "slug": "telegram-multilingual-voice-reply",
  "displayName": "Telegram Multilingual Voice Reply",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771666909514,
    "commit": "https://github.com/openclaw/skills/commit/7efe75ca48b7b63b34293f794b91c043dc684c1e"
  },
  "history": []
}
```

### scripts/mlx_asr.py

```python
#!/usr/bin/env python3
"""Local wrapper for mlx_audio (default Qwen3-ASR) used by telegram-voice-smart-reply.

Goal: provide a stable, scriptable entrypoint for STT (and optional forced alignment)
that works with either:
- Python import install: `pip install mlx-audio` (importable as `mlx_audio`), OR
- uv tool install: `uv tool install mlx-audio` (CLI entrypoints exist but import may not).

Outputs:
- text: prints transcript
- json: prints a structured payload
- srt/vtt: requires Python API (segments).

Telegram voice notes are often .ogg/.opus; if CLI fallback is used, we best-effort
convert to 16k mono wav with ffmpeg.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List


def _segments_to_srt(segments: List[Dict[str, Any]]) -> str:
    def fmt_ts(sec: float) -> str:
        ms = int(round(sec * 1000))
        s = ms // 1000
        ms = ms % 1000
        hh = s // 3600
        mm = (s % 3600) // 60
        ss = s % 60
        return f"{hh:02d}:{mm:02d}:{ss:02d},{ms:03d}"

    out: List[str] = []
    for i, seg in enumerate(segments, start=1):
        start = float(seg.get("start", 0.0))
        end = float(seg.get("end", 0.0))
        text = str(seg.get("text", "")).strip()
        if not text:
            continue
        out.append(str(i))
        out.append(f"{fmt_ts(start)} --> {fmt_ts(end)}")
        out.append(text)
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def _segments_to_vtt(segments: List[Dict[str, Any]]) -> str:
    def fmt_ts(sec: float) -> str:
        ms = int(round(sec * 1000))
        s = ms // 1000
        ms = ms % 1000
        hh = s // 3600
        mm = (s % 3600) // 60
        ss = s % 60
        return f"{hh:02d}:{mm:02d}:{ss:02d}.{ms:03d}"

    out: List[str] = ["WEBVTT", ""]
    for seg in segments:
        start = float(seg.get("start", 0.0))
        end = float(seg.get("end", 0.0))
        text = str(seg.get("text", "")).strip()
        if not text:
            continue
        out.append(f"{fmt_ts(start)} --> {fmt_ts(end)}")
        out.append(text)
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def _ffmpeg_to_wav(src: Path) -> Path:
    """Convert audio to 16k mono wav using ffmpeg (best-effort)."""
    import subprocess
    import tempfile

    out = Path(tempfile.mkstemp(prefix="mlx_asr_", suffix=".wav")[1])
    cmd = ["ffmpeg", "-y", "-i", str(src), "-ac", "1", "-ar", "16000", str(out)]
    p = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if p.returncode != 0 or not out.exists():
        raise RuntimeError("ffmpeg conversion failed")
    return out


def _run_cli(model_id: str, audio_file: Path, language: str | None, want_format: str) -> Dict[str, Any]:
    """Run mlx_audio CLI (uv-tool style) and return a payload."""
    import subprocess
    import tempfile

    cli = "mlx_audio.stt.generate"
    fallback = Path.home() / ".local" / "bin" / "mlx_audio.stt.generate"
    if fallback.exists():
        cli = str(fallback)

    # mlx_audio CLI treats --output-path as a FILE PREFIX and appends .txt/.json
    out_prefix = Path(tempfile.mkdtemp(prefix="mlx_asr_out_")) / "out"

    fmt = "txt" if want_format in ("text", "srt", "vtt") else "json"

    cmd = [
        cli,
        "--model",
        model_id,
        "--audio",
        str(audio_file),
        "--output-path",
        str(out_prefix),
        "--format",
        fmt,
    ]
    if language:
        cmd += ["--language", language]

    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(p.stderr.strip() or p.stdout.strip() or "mlx_audio CLI failed")

    txt_path = Path(str(out_prefix) + ".txt")
    json_path = Path(str(out_prefix) + ".json")
    if txt_path.exists():
        text = txt_path.read_text(encoding="utf-8", errors="replace").strip()
        return {"kind": "asr", "model": model_id, "audio": str(audio_file), "language": language, "text": text, "segments": None}
    if json_path.exists():
        payload = json.loads(json_path.read_text(encoding="utf-8", errors="replace"))
        payload.setdefault("kind", "asr")
        payload.setdefault("model", model_id)
        payload.setdefault("audio", str(audio_file))
        payload.setdefault("language", language)
        return payload

    return {"kind": "asr", "model": model_id, "audio": str(audio_file), "language": language, "text": (p.stdout or "").strip(), "segments": None}


def main() -> int:
    ap = argparse.ArgumentParser(description="Transcribe audio with mlx_audio (Qwen3-ASR) or do forced alignment.")
    ap.add_argument("--audio", required=True, help="Path to audio file (wav/mp3/m4a/ogg/opus/...) ")
    ap.add_argument("--model", default="mlx-community/Qwen3-ASR-0.6B-8bit", help="ASR model id (HuggingFace).")
    ap.add_argument("--language", default=None, help='Language name like "English" / "Chinese". If omitted, model may auto-detect.')
    ap.add_argument("--format", default="text", choices=["text", "json", "srt", "vtt"], help="Output format for ASR. (Forced alignment always outputs JSON.)")
    ap.add_argument("--text", default=None, help="If provided, run forced alignment for this transcript instead of ASR.")
    ap.add_argument("--align-model", default="mlx-community/Qwen3-ForcedAligner-0.6B-8bit", help="Forced aligner model id.")
    ap.add_argument("--pretty", action="store_true", help="Pretty-print JSON output.")

    args = ap.parse_args()

    audio_path = Path(args.audio).expanduser()
    if not audio_path.exists():
        print(f"ERROR: audio file not found: {audio_path}", file=sys.stderr)
        return 2

    # Try Python API
    load = None
    try:
        from mlx_audio.stt import load as _load  # type: ignore

        load = _load
    except Exception:
        load = None

    if load is not None:
        if args.text is not None:
            model = load(args.align_model)
            result = model.generate(audio=str(audio_path), text=args.text, language=args.language)

            items = []
            for item in getattr(result, "items", result):
                items.append(
                    {
                        "text": getattr(item, "text", None),
                        "start_time": float(getattr(item, "start_time", 0.0)),
                        "end_time": float(getattr(item, "end_time", 0.0)),
                    }
                )

            payload = {"kind": "forced_alignment", "model": args.align_model, "audio": str(audio_path), "language": args.language, "items": items}
            if args.pretty:
                print(json.dumps(payload, ensure_ascii=False, indent=2))
            else:
                print(json.dumps(payload, ensure_ascii=False))
            return 0

        # ASR
        model = load(args.model)
        result = model.generate(str(audio_path), language=args.language)

        text = getattr(result, "text", "")
        segments = getattr(result, "segments", None)

        if args.format == "text":
            sys.stdout.write(text.rstrip() + "\n")
            return 0

        payload = {
            "kind": "asr",
            "model": args.model,
            "audio": str(audio_path),
            "language": args.language,
            "text": text,
            "segments": segments,
            "stats": {
                "prompt_tokens": getattr(result, "prompt_tokens", None),
                "generation_tokens": getattr(result, "generation_tokens", None),
                "total_tokens": getattr(result, "total_tokens", None),
                "total_time": getattr(result, "total_time", None),
                "prompt_tps": getattr(result, "prompt_tps", None),
                "generation_tps": getattr(result, "generation_tps", None),
            },
        }

        if args.format == "json":
            if args.pretty:
                print(json.dumps(payload, ensure_ascii=False, indent=2))
            else:
                print(json.dumps(payload, ensure_ascii=False))
            return 0

        if not isinstance(segments, list):
            print("ERROR: model output did not include segments; cannot render srt/vtt.", file=sys.stderr)
            return 4

        if args.format == "srt":
            sys.stdout.write(_segments_to_srt(segments))
            return 0

        if args.format == "vtt":
            sys.stdout.write(_segments_to_vtt(segments))
            return 0

        print("ERROR: unreachable", file=sys.stderr)
        return 5

    # CLI fallback
    if args.text is not None:
        print("ERROR: forced alignment requires mlx_audio importable in this python interpreter.", file=sys.stderr)
        return 3

    try:
        audio_for_cli = audio_path
        if audio_for_cli.suffix.lower() in {".ogg", ".opus"}:
            audio_for_cli = _ffmpeg_to_wav(audio_for_cli)
        payload = _run_cli(args.model, audio_for_cli, args.language, args.format)
    except Exception as e:
        print(f"ERROR: mlx_audio import unavailable and CLI fallback failed: {e}", file=sys.stderr)
        return 3

    if args.format == "text":
        sys.stdout.write(str(payload.get("text", "")).rstrip() + "\n")
        return 0

    if args.format == "json":
        if args.pretty:
            print(json.dumps(payload, ensure_ascii=False, indent=2))
        else:
            print(json.dumps(payload, ensure_ascii=False))
        return 0

    print("ERROR: srt/vtt output requires mlx_audio importable in this python interpreter.", file=sys.stderr)
    return 4


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/mlx_tts_voice.py

```python
#!/usr/bin/env python3
"""Generate a Telegram-friendly voice note file from text using mlx_audio.

Why this exists:
- OpenClaw's `tts` tool may send voice/audio as a separate message and may not
  support attaching a caption in the same Telegram voice message.
- Telegram UX often expects: a *single voice message* with text shown under it.

This script generates an audio file you can send via the OpenClaw `message` tool
with `asVoice: true` and `caption: <same text>`.

It uses the mlx_audio CLI entrypoint (works with `uv tool install mlx-audio`).
Then it converts to OGG/OPUS (Telegram voice note friendly) via ffmpeg.

Example:
  python3 scripts/mlx_tts_voice.py --text "你好" --out voice.ogg
"""

from __future__ import annotations

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser(description="Generate voice note audio (ogg/opus) from text using mlx_audio TTS.")
    ap.add_argument("--text", required=True, help="Text to speak")
    ap.add_argument(
        "--model",
        default="mlx-community/Qwen3-TTS-12Hz-0.6B-Base-bf16",
        help="TTS model id (HuggingFace).",
    )
    ap.add_argument("--voice", default="Chelsie", help="Voice name (model-dependent).")
    ap.add_argument("--language", default=None, help="Optional language hint, e.g. English/Chinese (model-dependent).")
    ap.add_argument("--speed", default="1.0", help="Speed multiplier (string/float, model-dependent).")
    ap.add_argument("--out", required=True, help="Output path (.ogg recommended)")

    args = ap.parse_args()

    out_path = Path(args.out).expanduser().resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)

    # Locate mlx_audio CLI entrypoint
    cli = "mlx_audio.tts.generate"
    fallback = Path.home() / ".local" / "bin" / "mlx_audio.tts.generate"
    if fallback.exists():
        cli = str(fallback)

    tmpdir = Path(tempfile.mkdtemp(prefix="mlx_tts_"))
    mp3_path = tmpdir / "reply.mp3"

    cmd = [
        cli,
        "--model",
        args.model,
        "--text",
        args.text,
        "--voice",
        args.voice,
        "--speed",
        str(args.speed),
        "--output_path",
        str(tmpdir),
        "--file_prefix",
        "reply",
        "--audio_format",
        "mp3",
        "--join_audio",
    ]
    # language arg differs across models; the CLI supports --lang_code and some models accept --language.
    # We avoid guessing; only pass if user supplied it.
    if args.language:
        cmd += ["--language", args.language]

    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        print("ERROR: mlx_audio.tts.generate failed", file=sys.stderr)
        print(p.stderr or p.stdout, file=sys.stderr)
        return 3

    if not mp3_path.exists() or mp3_path.stat().st_size == 0:
        print(f"ERROR: TTS output missing/empty: {mp3_path}", file=sys.stderr)
        return 4

    # Convert to ogg/opus for Telegram voice notes
    ff = subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-i",
            str(mp3_path),
            "-c:a",
            "libopus",
            "-b:a",
            "24k",
            "-vbr",
            "on",
            "-application",
            "voip",
            str(out_path),
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    if ff.returncode != 0 or not out_path.exists() or out_path.stat().st_size == 0:
        print("ERROR: ffmpeg opus conversion failed", file=sys.stderr)
        return 5

    print(str(out_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

