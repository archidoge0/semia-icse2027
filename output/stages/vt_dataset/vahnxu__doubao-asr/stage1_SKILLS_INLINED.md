---
name: Doubao ASR / 豆包语音转写
description: "Transcribe audio via Doubao Seed-ASR 2.0 (豆包录音文件识别模型2.0) API from ByteDance/Volcengine. Best-in-class Chinese speech recognition. 调用字节跳动火山引擎「豆包录音文件识别模型2.0」转写音频，中文识别效果业界领先。Use when the user needs high-quality Chinese transcription, or asks for Doubao/豆包/Volcengine/火山引擎 transcription."
homepage: https://www.volcengine.com/docs/6561/1354868
metadata:
  {
    "openclaw":
      {
        "emoji": "🫘",
        "requires": { "bins": ["python3"], "env": ["VOLCENGINE_API_KEY", "VOLCENGINE_ACCESS_KEY_ID", "VOLCENGINE_SECRET_ACCESS_KEY", "VOLCENGINE_TOS_BUCKET"], "pip": ["requests"] },
        "primaryEnv": "VOLCENGINE_API_KEY",
        "envHelp":
          {
            "VOLCENGINE_API_KEY":
              {
                "required": true,
                "description": "豆包 ASR API Key (UUID format). 从火山引擎语音控制台获取 / Get from Volcengine Speech console",
                "howToGet": "1. Open https://console.volcengine.com/speech/app\n2. Find '豆包录音文件识别模型2.0', create an API key\n3. Copy the UUID key (e.g. xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx)\n\n1. 打开 https://console.volcengine.com/speech/app\n2. 找到「豆包录音文件识别模型2.0」，创建 API Key\n3. 复制 UUID 格式的 Key",
                "url": "https://console.volcengine.com/speech/app",
              },
            "VOLCENGINE_ACCESS_KEY_ID":
              {
                "required": true,
                "description": "IAM Access Key ID (starts with AKLT). 从火山引擎 IAM 控制台获取 / Get from Volcengine IAM console",
                "howToGet": "1. Open https://console.volcengine.com/iam/keymanage/\n2. Create an Access Key (or use existing)\n3. If using IAM sub-user, grant TOSFullAccess permission\n\n1. 打开 https://console.volcengine.com/iam/keymanage/\n2. 新建访问密钥（或使用已有的）\n3. 如使用子用户，需授权 TOSFullAccess 权限",
                "url": "https://console.volcengine.com/iam/keymanage/",
              },
            "VOLCENGINE_SECRET_ACCESS_KEY":
              {
                "required": true,
                "description": "IAM Secret Access Key (paired with Access Key ID above). 与上面的 Access Key ID 配对的密钥",
                "howToGet": "Created together with Access Key ID above / 与上面的 Access Key ID 一起创建",
              },
            "VOLCENGINE_TOS_BUCKET":
              {
                "required": true,
                "description": "TOS bucket name for audio upload. 用于音频上传的 TOS 存储桶名称",
                "howToGet": "1. Open https://console.volcengine.com/tos\n2. Create a bucket\n3. IMPORTANT: Choose region based on your server location:\n   - China mainland → cn-beijing\n   - Outside China (US/EU/SEA) → cn-hongkong (REQUIRED, otherwise upload will be ~15KB/s)\n4. Copy the bucket name\n\n1. 打开 https://console.volcengine.com/tos\n2. 新建存储桶\n3. 重要：根据服务器位置选区域：\n   - 中国内地服务器 → cn-beijing\n   - 海外服务器（美国/欧洲/东南亚）→ cn-hongkong（必须！否则上传速度只有约 15KB/s）\n4. 复制存储桶名称",
                "url": "https://console.volcengine.com/tos",
              },
            "VOLCENGINE_TOS_REGION":
              {
                "required": false,
                "description": "TOS region code (default: cn-beijing). 海外服务器必须设为 cn-hongkong / Overseas servers MUST use cn-hongkong",
                "howToGet": "Set to cn-hongkong if your server is outside China mainland. Do NOT use cn-beijing/cn-shanghai for overseas servers — upload will be extremely slow (~15KB/s).\n\n如果服务器在中国大陆以外，必须设为 cn-hongkong。海外服务器切勿使用 cn-beijing/cn-shanghai，否则上传极慢（约 15KB/s）。",
              },
          },
      },
  }
---

# Doubao ASR / 豆包语音转写

Transcribe audio files via ByteDance Volcengine's **Seed-ASR 2.0 Standard** (豆包录音文件识别模型2.0-标准版) API. Best-in-class accuracy for Chinese (Mandarin, Cantonese, Sichuan dialect, etc.) and supports 13+ languages.

调用字节跳动火山引擎**豆包录音文件识别模型2.0-标准版**（Seed-ASR 2.0 Standard）转写音频文件。中文识别（普通话、粤语、四川话等方言）准确率业界领先，支持 13+ 种语言。

## Sending audio to OpenClaw

Currently, audio files can be sent to OpenClaw via **Discord** or **WhatsApp**. Send the audio file in a chat message and ask the bot to transcribe it.

目前可通过 **Discord** 或 **WhatsApp** 向 OpenClaw 发送音频文件，发送后让 bot 转写即可。

> **Note**: Direct voice recording in the OpenClaw web UI is not yet supported. Use a messaging app to send pre-recorded audio files.
>
> **提示**：OpenClaw 网页端暂不支持直接录音，请通过即时通讯应用发送预录制的音频文件。

## Quick start

```bash
python3 {baseDir}/scripts/transcribe.py /path/to/audio.m4a
```

Defaults:

- Model: Seed-ASR 2.0 Standard / 豆包录音文件识别模型2.0-标准版
- Speaker diarization: enabled / 说话人分离：默认开启
- Output: stdout (transcript text with speaker labels / 带说话人标签的转写文本)

## Useful flags

```bash
python3 {baseDir}/scripts/transcribe.py /path/to/audio.m4a --out /tmp/transcript.txt
python3 {baseDir}/scripts/transcribe.py /path/to/audio.mp3 --format mp3
python3 {baseDir}/scripts/transcribe.py /path/to/audio.m4a --json --out /tmp/result.json
python3 {baseDir}/scripts/transcribe.py /path/to/audio.m4a --no-speakers  # disable speaker diarization / 关闭说话人分离
python3 {baseDir}/scripts/transcribe.py https://example.com/audio.mp3  # direct URL (skip upload)
```

## How it works

The Doubao API accepts audio via URL (not direct file upload). The script:

1. **Uploads audio to Volcengine TOS** (object storage) via presigned URL — audio stays within Volcengine infrastructure, no third-party services involved
2. Submits transcription task to Seed-ASR 2.0
3. Polls until complete (typically 1-3 minutes for a 10-min audio)
4. Returns transcript text

> **Privacy**: By default, audio is uploaded to your own Volcengine TOS bucket via presigned URL. No data is sent to third-party services.

You can also pass a direct audio URL as the argument to skip upload entirely:

```bash
python3 {baseDir}/scripts/transcribe.py https://your-bucket.tos.volces.com/audio.m4a
```

## Dependencies

- Python 3.9+
- `requests`: `pip install requests`

## Credentials

### Step 1: Doubao ASR API Key / 第一步：豆包 ASR API Key

Get your API key from the Volcengine Speech console:

从火山引擎语音控制台获取 API Key：

1. Open https://console.volcengine.com/speech/app
2. Find "豆包录音文件识别模型2.0" and create an API key
3. Copy the API key (UUID format, e.g. `xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx`)

```bash
export VOLCENGINE_API_KEY="your_api_key"
```

### Step 2: Volcengine TOS Bucket / 第二步：火山引擎 TOS 存储桶

The Doubao API requires audio to be accessible via URL. TOS provides secure, private temporary upload within Volcengine.

豆包 API 要求音频通过 URL 访问。TOS 对象存储提供安全的临时上传，数据留在火山引擎内部。

**Create a TOS bucket / 创建 TOS 存储桶：**

1. Open https://console.volcengine.com/tos
2. Create a bucket, **choose the right region (see below) / 选择正确的区域（见下方）**

**Region selection / 区域选择：**

| Server location / 服务器位置 | Recommended TOS region / 推荐 TOS 区域 | Region code |
|---|---|---|
| China mainland / 中国内地 | cn-beijing, cn-shanghai, cn-guangzhou | `cn-beijing` |
| Hong Kong / 香港 | cn-hongkong | `cn-hongkong` |
| Southeast Asia / 东南亚 | ap-southeast-1 (Singapore) | `ap-southeast-1` |
| US, Europe, other overseas / 美国、欧洲等海外 | **cn-hongkong** (recommended) | `cn-hongkong` |

> **Important**: If your server is **outside China mainland**, do NOT use `cn-beijing` / `cn-shanghai` — cross-border upload will be extremely slow (~15KB/s). Use `cn-hongkong` instead.
>
> **重要**：如果你的服务器在**中国大陆以外**，不要用 `cn-beijing` / `cn-shanghai`——跨境上传会非常慢（约 15KB/s）。请使用 `cn-hongkong`。

### Step 3: IAM Access Key / 第三步：IAM 访问密钥

Get your IAM access key for TOS upload:

获取 TOS 上传所需的 IAM 访问密钥：

1. Open https://console.volcengine.com/iam/keymanage/
2. Create an Access Key (or use an existing one)
3. If using a sub-user (IAM user), make sure it has **TOSFullAccess** permission

如果使用子用户（IAM 用户），请确保已授权 **TOSFullAccess** 权限。

```bash
export VOLCENGINE_ACCESS_KEY_ID="your_ak"
export VOLCENGINE_SECRET_ACCESS_KEY="your_sk"
export VOLCENGINE_TOS_BUCKET="your_bucket_name"
export VOLCENGINE_TOS_REGION="cn-hongkong"  # see region table above / 见上方区域表
```

### Summary of all environment variables / 环境变量汇总

| Variable | Required | Description |
|---|---|---|
| `VOLCENGINE_API_KEY` | Yes | ASR API key (UUID format) from Speech console / 语音控制台的 API Key |
| `VOLCENGINE_ACCESS_KEY_ID` | Yes | IAM Access Key ID (starts with `AKLT`) / IAM 访问密钥 ID |
| `VOLCENGINE_SECRET_ACCESS_KEY` | Yes | IAM Secret Access Key / IAM 访问密钥 |
| `VOLCENGINE_TOS_BUCKET` | Yes | TOS bucket name / TOS 存储桶名称 |
| `VOLCENGINE_TOS_REGION` | No | TOS region (default: `cn-beijing`). Overseas servers MUST use `cn-hongkong` / 海外服务器必须用 `cn-hongkong` |

## Supported formats

WAV, MP3, MP4, M4A, OGG, FLAC — up to 5 hours, 512MB max.

支持格式：WAV、MP3、MP4、M4A、OGG、FLAC——最长 5 小时，最大 512MB。

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vahnxu",
  "slug": "doubao-asr",
  "displayName": "Doubao ASR / 豆包语音转写",
  "latest": {
    "version": "0.7.0",
    "publishedAt": 1772060293382,
    "commit": "https://github.com/openclaw/skills/commit/946947ed30f65a765d389ebfe81dfd4844e511dc"
  },
  "history": [
    {
      "version": "0.3.3",
      "publishedAt": 1772016726959,
      "commit": "https://github.com/openclaw/skills/commit/b10d35a7555a078deab6c082b74032f5816c9191"
    }
  ]
}
```

### scripts/transcribe.py

```python
#!/usr/bin/env python3
"""
Doubao (豆包) Seed-ASR 2.0 Standard — audio file transcription.

API docs: https://www.volcengine.com/docs/6561/1354868
Endpoint: https://openspeech.bytedance.com/api/v3/auc/bigmodel/
Auth: x-api-key (single API key from Volcengine Speech console)
Resource-Id: volc.seedasr.auc

Audio upload: The Doubao API requires a publicly accessible URL.
This script uploads audio to Volcengine TOS (object storage) via presigned URL,
keeping data within Volcengine infrastructure. No extra SDK needed.
"""

import argparse
import hashlib
import hmac
import json
import os
import re
import sys
import time
import uuid
from datetime import datetime, timezone
from urllib.parse import quote, urlparse

try:
    import requests
except ImportError:
    sys.exit("requests is required: pip install requests")

SUBMIT_URL = "https://openspeech.bytedance.com/api/v3/auc/bigmodel/submit"
QUERY_URL = "https://openspeech.bytedance.com/api/v3/auc/bigmodel/query"
RESOURCE_ID = "volc.seedasr.auc"

FORMAT_MAP = {
    ".m4a": "m4a",
    ".mp3": "mp3",
    ".mp4": "mp4",
    ".wav": "wav",
    ".ogg": "ogg",
    ".flac": "flac",
}

MIME_MAP = {
    "m4a": "audio/mp4",
    "mp3": "audio/mpeg",
    "mp4": "audio/mp4",
    "wav": "audio/wav",
    "ogg": "audio/ogg",
    "flac": "audio/flac",
}

# --- TOS presigned URL upload (default) ---

TOS_REGION = os.environ.get("VOLCENGINE_TOS_REGION", "cn-beijing")
TOS_BUCKET = os.environ.get("VOLCENGINE_TOS_BUCKET", "")


def _tos_sign_v4(method, url, ak, sk, region, expires=3600):
    """Generate a Volcengine TOS V4 presigned URL (query-string auth)."""
    parsed = urlparse(url)
    now = datetime.now(timezone.utc)
    date_stamp = now.strftime("%Y%m%d")
    amz_date = now.strftime("%Y%m%dT%H%M%SZ")
    credential_scope = f"{date_stamp}/{region}/tos/request"
    signed_headers = "host"
    canonical_headers = f"host:{parsed.hostname}\n"

    query_params = {
        "X-Tos-Algorithm": "TOS4-HMAC-SHA256",
        "X-Tos-Credential": f"{ak}/{credential_scope}",
        "X-Tos-Date": amz_date,
        "X-Tos-Expires": str(expires),
        "X-Tos-SignedHeaders": signed_headers,
    }
    empty = ""
    canonical_qs = "&".join(
        f"{quote(k, safe=empty)}={quote(v, safe=empty)}"
        for k, v in sorted(query_params.items())
    )

    canonical_request = "\n".join([
        method,
        quote(parsed.path, safe="/"),
        canonical_qs,
        canonical_headers,
        signed_headers,
        "UNSIGNED-PAYLOAD",
    ])

    string_to_sign = "\n".join([
        "TOS4-HMAC-SHA256",
        amz_date,
        credential_scope,
        hashlib.sha256(canonical_request.encode()).hexdigest(),
    ])

    def _sign(key, msg):
        return hmac.new(key, msg.encode("utf-8"), hashlib.sha256).digest()

    signing_key = _sign(
        _sign(_sign(_sign(sk.encode("utf-8"), date_stamp), region), "tos"),
        "request",
    )
    signature = hmac.new(
        signing_key, string_to_sign.encode("utf-8"), hashlib.sha256
    ).hexdigest()

    return (
        f"{parsed.scheme}://{parsed.hostname}{parsed.path}"
        f"?{canonical_qs}&X-Tos-Signature={signature}"
    )


def upload_to_tos(filepath, fmt):
    """Upload audio to Volcengine TOS and return a presigned GET URL."""
    ak = os.environ.get("VOLCENGINE_ACCESS_KEY_ID", "")
    sk = os.environ.get("VOLCENGINE_SECRET_ACCESS_KEY", "")
    bucket = TOS_BUCKET

    if not ak or not sk or not bucket:
        missing = []
        if not ak:
            missing.append("VOLCENGINE_ACCESS_KEY_ID")
        if not sk:
            missing.append("VOLCENGINE_SECRET_ACCESS_KEY")
        if not bucket:
            missing.append("VOLCENGINE_TOS_BUCKET")
        sys.exit(
            f"Missing: {', '.join(missing)}\n\n"
            "The Doubao ASR API requires audio via URL. This skill uploads to\n"
            "Volcengine TOS (object storage) — your audio stays within Volcengine.\n\n"
            "Setup (3 steps):\n"
            "  1. Create IAM Access Key: https://console.volcengine.com/iam/keymanage/\n"
            "  2. Create TOS Bucket: https://console.volcengine.com/tos/bucket/create\n"
            "  3. Set env vars:\n"
            "     export VOLCENGINE_ACCESS_KEY_ID='your_ak'\n"
            "     export VOLCENGINE_SECRET_ACCESS_KEY='your_sk'\n"
            "     export VOLCENGINE_TOS_BUCKET='your_bucket_name'\n\n"
            "Alternative: set DOUBAO_ASR_UPLOAD_URL to use your own upload endpoint."
        )

    # Validate bucket/region to prevent injection
    if not re.match(r'^[a-zA-Z0-9][a-zA-Z0-9._-]{1,62}$', bucket):
        sys.exit(f"Invalid TOS bucket name: {bucket}")
    if not re.match(r'^[a-z0-9-]+$', TOS_REGION):
        sys.exit(f"Invalid TOS region: {TOS_REGION}")

    object_key = f"doubao-asr/{uuid.uuid4()}.{fmt}"
    # Virtual-hosted style URL: bucket.endpoint/key
    url_raw = f"https://{bucket}.tos-{TOS_REGION}.volces.com/{object_key}"
    content_type = MIME_MAP.get(fmt, "application/octet-stream")

    put_url = _tos_sign_v4("PUT", url_raw, ak, sk, TOS_REGION, expires=300)

    # Retry with exponential backoff
    max_retries = 3
    for attempt in range(max_retries):
        try:
            with open(filepath, "rb") as f:
                resp = requests.put(
                    put_url, data=f,
                    headers={"Content-Type": content_type},
                    timeout=120,
                )
            if resp.status_code not in (200, 201):
                sys.exit(f"TOS upload failed ({resp.status_code}): {resp.text[:200]}")
            break
        except (requests.exceptions.SSLError, requests.exceptions.ConnectionError) as e:
            if attempt < max_retries - 1:
                wait = 2 ** (attempt + 1)
                print(f"  TOS upload error, retrying in {wait}s... ({attempt+1}/{max_retries})",
                      file=sys.stderr)
                time.sleep(wait)
            else:
                sys.exit(f"TOS upload failed after {max_retries} attempts: {e}")

    get_url = _tos_sign_v4("GET", url_raw, ak, sk, TOS_REGION, expires=3600)
    return get_url


def upload_audio(filepath, fmt):
    """Upload audio file and return an accessible URL."""
    print("  Uploading to Volcengine TOS...", file=sys.stderr)
    return upload_to_tos(filepath, fmt)


# --- Doubao ASR API ---

def get_headers(request_id, sequence=-1):
    api_key = os.environ.get("VOLCENGINE_API_KEY", "")
    if not api_key:
        sys.exit(
            "Missing VOLCENGINE_API_KEY\n\n"
            "Get your API key from the Volcengine Speech console:\n"
            "  https://console.volcengine.com/speech/app\n\n"
            "Set: export VOLCENGINE_API_KEY='your_api_key'"
        )
    headers = {
        "Content-Type": "application/json",
        "x-api-key": api_key,
        "X-Api-Resource-Id": RESOURCE_ID,
        "X-Api-Request-Id": request_id,
    }
    if sequence is not None:
        headers["X-Api-Sequence"] = str(sequence)
    return headers


def submit(audio_url, fmt, speakers=True):
    """Submit a transcription task. Returns request_id."""
    request_id = str(uuid.uuid4())
    headers = get_headers(request_id, sequence=-1)
    body = {
        "user": {"uid": "openclaw-doubao-asr"},
        "audio": {"url": audio_url, "format": fmt},
        "request": {
            "model_name": "bigmodel",
            "enable_itn": True,
            "enable_punc": True,
            "enable_ddc": True,
            "show_utterances": True,
            "enable_speaker_info": speakers,
        },
    }

    resp = requests.post(SUBMIT_URL, headers=headers, json=body, timeout=30)
    status = resp.headers.get("X-Api-Status-Code", "")
    message = resp.headers.get("X-Api-Message", "")
    if status != "20000000":
        sys.exit(f"Submit failed: {status} {message}")
    return request_id


def poll(request_id, timeout=600, interval=3):
    """Poll until the task completes. Returns the full result dict."""
    headers = get_headers(request_id, sequence=None)
    elapsed = 0
    while elapsed < timeout:
        resp = requests.post(QUERY_URL, headers=headers, json={}, timeout=30)
        status = resp.headers.get("X-Api-Status-Code", "")
        if status == "20000000":
            return resp.json()
        if status in ("20000001", "20000002"):
            print(f"\r  Transcribing... ({elapsed}s)", end="", file=sys.stderr)
            time.sleep(interval)
            elapsed += interval
            continue
        if status == "20000003":
            print("\n  Silent audio, no transcript.", file=sys.stderr)
            return {"result": {"text": "", "utterances": []}}
        message = resp.headers.get("X-Api-Message", "")
        sys.exit(f"Query failed: {status} {message}")
    sys.exit(f"Timeout after {timeout}s")


def main():
    parser = argparse.ArgumentParser(description="Doubao Seed-ASR 2.0 transcription")
    parser.add_argument("audio", help="Path to audio file (or URL)")
    parser.add_argument("--format", dest="fmt", help="Audio format (auto-detected from extension)")
    parser.add_argument("--out", help="Output file path (default: stdout)")
    parser.add_argument("--json", action="store_true", help="Output full JSON result")
    parser.add_argument("--no-speakers", action="store_true", help="Disable speaker diarization (enabled by default)")
    parser.add_argument("--timeout", type=int, default=600, help="Max wait seconds (default: 600)")
    args = parser.parse_args()

    # Support direct URL input (skip upload)
    if args.audio.startswith("http://") or args.audio.startswith("https://"):
        audio_url = args.audio
        fmt = args.fmt
        if not fmt:
            ext = os.path.splitext(urlparse(audio_url).path)[1].lower()
            fmt = FORMAT_MAP.get(ext)
        if not fmt:
            sys.exit("Cannot detect format from URL. Use --format to specify.")
    else:
        if not os.path.isfile(args.audio):
            sys.exit(f"File not found: {args.audio}")
        ext = os.path.splitext(args.audio)[1].lower()
        fmt = args.fmt or FORMAT_MAP.get(ext)
        if not fmt:
            sys.exit(f"Unknown audio format: {ext}. Use --format to specify.")
        audio_url = upload_audio(args.audio, fmt)

    # Submit task
    print("  Submitting transcription task...", file=sys.stderr)
    request_id = submit(audio_url, fmt, speakers=not args.no_speakers)

    # Poll for result
    data = poll(request_id, timeout=args.timeout)
    print("", file=sys.stderr)  # newline after progress

    result = data.get("result", {})
    utterances = result.get("utterances", [])

    # Output
    if args.json:
        output = json.dumps(data, ensure_ascii=False, indent=2)
    elif utterances and any(u.get("speaker") is not None for u in utterances):
        # Format with speaker labels
        lines = []
        prev_speaker = None
        for u in utterances:
            speaker = u.get("speaker")
            text = u.get("text", "").strip()
            if not text:
                continue
            if speaker != prev_speaker:
                label = f"Speaker {speaker}" if speaker is not None else "Speaker ?"
                lines.append(f"\n{label}:")
                prev_speaker = speaker
            lines.append(text)
        output = "\n".join(lines).strip()
    else:
        output = result.get("text", "")

    if args.out:
        os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(output)
        print(args.out)
    else:
        print(output)


if __name__ == "__main__":
    main()
```

