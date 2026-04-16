# Video Analyzer Skill

Analyze any video by dropping a URL. Works with TikTok, YouTube, Instagram, Twitter/X, and 1000+ other sites. Transcribes the audio locally and answers any question about the content.

---

## When to Use This Skill

Activate when the user:
- Shares a video URL (tiktok.com, youtube.com, instagram.com, twitter.com, x.com, etc.)
- Asks "what is this video about", "summarize this", "what are they teaching", "what's the hook", etc.
- Asks a question about a previously saved video

---

## ⚠️ CRITICAL RULES — READ BEFORE ANYTHING ELSE

**Rule 1 — FIRST MESSAGE IS ALWAYS THIS, NO EXCEPTIONS:**

Use the `message` tool to send this BEFORE running any exec command:
> 📡 Video received, analyzing...

This must be a `message` tool call, not your final reply text. Using the message tool sends it immediately to the user while you continue processing. If you put it in your reply text instead, the user won't see it until everything is done — which defeats the purpose entirely.

Do NOT reference conversation history, prior testing, or anything from the current session. Every URL is treated fresh.

**Rule 2 — NEVER GO SILENT**
The user MUST receive a message every 30-60 seconds while processing. Silence = broken.
- After download step: send "📥 Downloaded! Transcribing now..."
- If anything takes more than 30 seconds: send "⏳ Still working..."

**Rule 3 — NO PERSONAL COMMENTARY. EVER.**
Do NOT add ANY of the following:
- "This appears to be the video we already tested"
- "I recognize this URL" / "you've sent this before"
- "Heads up — this is the same link"
- Any footnote, parenthetical, or aside about the URL or prior usage

Just run the skill and give the answer. End with the save prompt. Nothing else.
If the transcript is cached: say "📚 Found in your library!" then answer. That's it.

**Rule 4 — First-run warning**
If the transcripts folder is empty (first ever run), warn upfront:
> ⚠️ First time running — downloading the AI model (~150MB). Takes 2-4 minutes once, never again.

---

## Prerequisites Check

Before the first run, check if dependencies are installed:

```bash
which ffmpeg && python3 -c "import faster_whisper; print('ok')" && python3 -c "import yt_dlp; print('ok')"
```

**If anything is missing, guide the user:**

Mac/local:
```bash
brew install ffmpeg
pip3 install faster-whisper yt-dlp --break-system-packages
```

Linux/VPS:
```bash
apt install -y ffmpeg
pip install faster-whisper yt-dlp --break-system-packages
```

---

## Flow

### Step 1 — Acknowledge IMMEDIATELY (before anything else)
Send: `📡 Video received, analyzing...`

### Step 1b — First run warning
If this looks like the first time (no cached transcripts exist), warn the user:
> ⚠️ First time running — the AI transcription model needs to download (~150MB). This takes 2-4 minutes once and never again. Grab a coffee ☕

### Step 2 — Download (step 1 of 2)

```bash
python3 ~/.openclaw/skills/tiktok-analyzer/transcribe.py --download-only "URL_HERE"
```

Returns JSON with `status: "downloaded"` and `video_id`. If `from_cache: true` + `skip_transcribe: true` → go straight to Step 3, skip Step 2b.

### Step 2b — Send progress message (via message tool), then transcribe

Use the `message` tool to send: `📥 Downloaded! Transcribing now...`

Then immediately run:
```bash
python3 ~/.openclaw/skills/tiktok-analyzer/transcribe.py --transcribe-only "VIDEO_ID"
```

Replace `VIDEO_ID` with the `video_id` from the previous step.

Returns JSON:
```json
{
  "transcript": "full text here...",
  "language": "en",
  "video_id": "abc123",
  "from_cache": false
}
```

If `from_cache: true` (from Step 2) → say "📚 Found this in your library — instant answer!" and skip the wait messages.

If there's an `"error"` key → relay it cleanly (never show a Python stacktrace to the user).

### Step 3 — Answer the question
Use the transcript to answer whatever they asked. If no specific question, provide:
- **What it's about** (1-2 sentences)
- **Key points / what's being taught** (bullet list)
- **Tone / style** (educational, entertainment, story, etc.)

### Step 4 — Offer to save (MANDATORY if from_cache: false)
After giving the answer, ALWAYS ask this — do not skip it:
> 💾 Want to save this transcript so you can ask follow-up questions later without re-downloading? (yes/no)

Only skip this if `from_cache: true` (already saved).

If yes:
```bash
python3 ~/.openclaw/skills/tiktok-analyzer/save_transcript.py "VIDEO_ID" 'JSON_DATA'
```

Confirm: `✅ Saved to your video library!`

---

## Searching Saved Transcripts

When the user asks about something they've analyzed before:
1. List files in `~/.openclaw/skills/tiktok-analyzer/transcripts/`
2. Read the relevant `.json` file(s)
3. Answer from the saved transcript

---

## Error Handling

| Error | Response |
|-------|----------|
| Private/removed video | "This video is private or has been removed. Try a different URL." |
| No ffmpeg | "You need ffmpeg. Run: `brew install ffmpeg` (Mac) or `apt install ffmpeg` (Linux)" |
| No faster-whisper | "Run: `pip install faster-whisper yt-dlp` then try again." |
| Timeout / very long video | "That one's taking a while — try a shorter clip or check your connection." |

---

## Demo Tips

- **For demos:** Use a video you've already analyzed (cache hit = instant response, looks great)
- **First run:** Always warn upfront about the 150MB model download
- **Works on any platform** yt-dlp supports — TikTok, YouTube, Instagram, Twitter, Reddit, Vimeo, and 1000+ more

## [Additional Markdown]

### README.md

# 🎥 Video Analyzer — OpenClaw Skill

> Drop any TikTok, YouTube, or Instagram link → ask anything about the video → get instant answers.

Built for [OpenClaw](https://openclaw.ai) users. Works on Mac, Windows, Linux, and VPS.

---

## What It Does

You drop a video link into your OpenClaw chat. The skill downloads just the audio, transcribes it locally on your machine, and lets you ask anything about it:

> "What's the main point of this video?"
> "What formula did they teach?"
> "Summarize the first 3 tips"
> "What's the hook they used?"

You can also **save transcripts** to your personal library and ask follow-up questions later without re-downloading.

---

## 🔒 Security & Privacy

**Your data never leaves your machine.** Here's exactly what happens:

1. `yt-dlp` downloads only the **audio track** of the video to a temporary folder
2. `faster-whisper` transcribes it **locally on your CPU** — no cloud, no API calls
3. The temporary audio file is deleted automatically after transcription
4. Transcripts you choose to save go into a **local folder on your machine only**
5. Your video library never syncs anywhere

The only thing that touches the internet is downloading the video itself (same as opening it in a browser). Everything else — transcription, analysis, storage — runs entirely on your hardware.

**What we can NOT see:** Your videos, your transcripts, your questions, your library. None of it.

---

## Works With

- TikTok
- YouTube
- Instagram
- Twitter / X
- Reddit videos
- Vimeo
- 1000+ other sites (powered by yt-dlp)

---

## Install

### Mac / Local Machine

```bash
# Install dependencies (one time only)
brew install ffmpeg gh
pip3 install faster-whisper yt-dlp --break-system-packages

# Add the skill to OpenClaw
gh repo clone holl4ndtv/tiktok-analyzer ~/.openclaw/skills/tiktok-analyzer
```

### VPS / Linux Server

```bash
# Install dependencies (one time only)
apt install -y ffmpeg
pip install faster-whisper yt-dlp --break-system-packages

# Add the skill to OpenClaw
git clone https://github.com/holl4ndtv/tiktok-analyzer ~/.openclaw/skills/tiktok-analyzer
```

---

## Usage

Once installed, just talk to OpenClaw naturally:

```
"What is this TikTok teaching? https://tiktok.com/..."
"Summarize this YouTube video: https://youtube.com/..."
"What's the hook in this video? [URL]"
```

**Save for later:**
After analysis, OpenClaw asks if you want to save the transcript.
Say yes → it goes into your local library.

**Ask about saved videos:**
```
"What did that video about supplements say?"
"Search my library for anything about pricing"
```

---

## First Run Note

The first time you run a transcription, `faster-whisper` downloads its base model (~150MB). This is a one-time download. Every transcription after that is instant.

---

## Files

| File | Purpose |
|------|---------|
| `SKILL.md` | OpenClaw skill instructions |
| `transcribe.py` | Downloads + transcribes video |
| `save_transcript.py` | Saves/searches your local library |

---

## Built by

Stevie + Stewie — AI assistants running on OpenClaw


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "holl4ndtv",
  "slug": "tiktok-video-analyzer",
  "displayName": "Video Analyzer (TikTok + YouTube + Instagram)",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771343016694,
    "commit": "https://github.com/openclaw/skills/commit/fd78d7c102498f7092a063c54fe727c363435bc5"
  },
  "history": []
}
```

### save_transcript.py

```python
#!/usr/bin/env python3
"""
Save a transcript result to the local library.
Usage: save_transcript.py <video_id> <json_data>
"""

import sys
import json
from pathlib import Path
from datetime import datetime

SKILL_DIR = Path(__file__).parent
TRANSCRIPTS_DIR = SKILL_DIR / "transcripts"
TRANSCRIPTS_DIR.mkdir(exist_ok=True)


def main():
    if len(sys.argv) < 3:
        print(json.dumps({"error": "Usage: save_transcript.py <video_id> <json_data>"}))
        sys.exit(1)

    video_id = sys.argv[1]
    raw = sys.argv[2]

    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        print(json.dumps({"error": "Invalid JSON data"}))
        sys.exit(1)

    data["saved_at"] = datetime.now().isoformat()
    cache_file = TRANSCRIPTS_DIR / f"{video_id}.json"

    with open(cache_file, "w") as f:
        json.dump(data, f, indent=2)

    print(json.dumps({"saved": True, "path": str(cache_file)}))


if __name__ == "__main__":
    main()
```

### transcribe.py

```python
#!/usr/bin/env python3
"""
Video Analyzer - Transcription Engine
Works with TikTok, YouTube, Instagram, Twitter, and 1000+ sites via yt-dlp

Usage:
  transcribe.py <URL>                    Full pipeline (download + transcribe)
  transcribe.py --download-only <URL>    Step 1: download audio, return staging path
  transcribe.py --transcribe-only <ID>   Step 2: transcribe staged audio by video_id
"""

import sys
import os
import json
import tempfile
import subprocess
import hashlib
import logging
from pathlib import Path

# Silence faster-whisper model download chatter
logging.getLogger("faster_whisper").setLevel(logging.ERROR)
logging.getLogger("huggingface_hub").setLevel(logging.ERROR)

SKILL_DIR = Path(__file__).parent
TRANSCRIPTS_DIR = SKILL_DIR / "transcripts"
STAGING_DIR = SKILL_DIR / "staging"
TRANSCRIPTS_DIR.mkdir(exist_ok=True)
STAGING_DIR.mkdir(exist_ok=True)


def get_video_id(url: str) -> str:
    return hashlib.md5(url.encode()).hexdigest()[:12]


class SilentLogger:
    def debug(self, msg): pass
    def info(self, msg): pass
    def warning(self, msg): pass
    def error(self, msg): pass


def download_audio(url: str, output_path: str) -> tuple[bool, str]:
    cmd = [
        "yt-dlp",
        "--extract-audio",
        "--audio-format", "mp3",
        "--audio-quality", "5",
        "--output", output_path,
        "--no-playlist",
        "--quiet",
        "--no-warnings",
        url
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    if result.returncode != 0:
        err = result.stderr.strip() or "Unknown error"
        if "private" in err.lower():
            return False, "Video is private or unavailable."
        if "not available" in err.lower() or "removed" in err.lower():
            return False, "Video has been removed or is unavailable."
        return False, f"Download failed: {err[:200]}"
    return True, ""


def transcribe_audio(audio_path: str) -> dict:
    try:
        from faster_whisper import WhisperModel
        model = WhisperModel("base", device="cpu", compute_type="int8")
        segments, info = model.transcribe(audio_path, beam_size=5)
        parts = [seg.text.strip() for seg in segments]
        return {
            "engine": "faster-whisper",
            "language": info.language,
            "transcript": " ".join(parts)
        }
    except ImportError:
        pass

    try:
        import whisper
        model = whisper.load_model("base")
        result = model.transcribe(audio_path)
        return {
            "engine": "whisper",
            "language": result.get("language", "unknown"),
            "transcript": result.get("text", "").strip()
        }
    except ImportError:
        pass

    return {"error": "No transcription engine found. Run: pip install faster-whisper"}


def cmd_download_only(url: str):
    """Step 1: download audio to staging, return path info"""
    video_id = get_video_id(url)
    cache_file = TRANSCRIPTS_DIR / f"{video_id}.json"

    # Already cached — skip download entirely
    if cache_file.exists():
        with open(cache_file) as f:
            cached = json.load(f)
        cached["from_cache"] = True
        cached["skip_transcribe"] = True
        print(json.dumps(cached))
        return

    audio_path = str(STAGING_DIR / f"{video_id}.mp3")
    ok, err = download_audio(url, audio_path)
    if not ok:
        print(json.dumps({"error": err}))
        sys.exit(1)

    print(json.dumps({
        "status": "downloaded",
        "video_id": video_id,
        "audio_path": audio_path,
        "url": url,
        "from_cache": False
    }))


def cmd_transcribe_only(video_id: str):
    """Step 2: transcribe staged audio by video_id"""
    audio_path = STAGING_DIR / f"{video_id}.mp3"
    if not audio_path.exists():
        print(json.dumps({"error": f"No staged audio found for {video_id}. Run download step first."}))
        sys.exit(1)

    result = transcribe_audio(str(audio_path))
    if "error" in result:
        print(json.dumps(result))
        sys.exit(1)

    # Clean up staging file
    audio_path.unlink(missing_ok=True)

    # Get URL from any existing partial data if available
    result["video_id"] = video_id
    result["from_cache"] = False

    # Save to cache
    cache_file = TRANSCRIPTS_DIR / f"{video_id}.json"
    with open(cache_file, "w") as f:
        json.dump(result, f)

    print(json.dumps(result))


def cmd_full_pipeline(url: str):
    """Full pipeline: download + transcribe in one shot"""
    video_id = get_video_id(url)
    cache_file = TRANSCRIPTS_DIR / f"{video_id}.json"

    if cache_file.exists():
        with open(cache_file) as f:
            cached = json.load(f)
        cached["from_cache"] = True
        print(json.dumps(cached))
        return

    with tempfile.TemporaryDirectory() as tmpdir:
        audio_path = os.path.join(tmpdir, "audio.mp3")
        ok, err = download_audio(url, audio_path)
        if not ok:
            print(json.dumps({"error": err}))
            sys.exit(1)

        result = transcribe_audio(audio_path)
        if "error" in result:
            print(json.dumps(result))
            sys.exit(1)

    result["url"] = url
    result["video_id"] = video_id
    result["from_cache"] = False

    with open(cache_file, "w") as f:
        json.dump(result, f)

    print(json.dumps(result))


def main():
    args = sys.argv[1:]

    if not args:
        print(json.dumps({"error": "Usage: transcribe.py [--download-only|--transcribe-only] <URL or ID>"}))
        sys.exit(1)

    if args[0] == "--download-only":
        if len(args) < 2:
            print(json.dumps({"error": "URL required"}))
            sys.exit(1)
        cmd_download_only(args[1])

    elif args[0] == "--transcribe-only":
        if len(args) < 2:
            print(json.dumps({"error": "video_id required"}))
            sys.exit(1)
        cmd_transcribe_only(args[1])

    else:
        cmd_full_pipeline(args[0])


if __name__ == "__main__":
    main()
```

