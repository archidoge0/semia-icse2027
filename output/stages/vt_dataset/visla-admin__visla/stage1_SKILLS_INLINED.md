---
name: visla
description: Creates AI-generated videos from text scripts, URLs, or PPT/PDF documents using Visla. Use when the user asks to generate a video, turn a webpage into a video, or convert a PPT/PDF into a video, or when the user asks to check Visla account credits/balance.
argument-hint: <script|url|doc|account> [script|URL|file]
metadata:
  clawdbot:
    emoji: ""
    requires:
      env: ["VISLA_API_KEY", "VISLA_API_SECRET"]
    primaryEnv: "VISLA_API_KEY"
    files: ["scripts/*"]
---

# Visla Video Generation

**Version: 260218-1410**

Create AI-generated videos from text scripts, web URLs, or documents (PPT/PDF) using Visla's OpenAPI.

## Before You Start

**Credentials** (NEVER output API keys/secrets in responses):

**IMPORTANT**: Only read local credential files with explicit user consent.

1. Ask the user for permission before reading `~/.config/visla/.credentials`
2. If permission is granted and the file exists with valid credentials, use `--credentials-file ~/.config/visla/.credentials` with the **Python** CLI. The **Bash** CLI does not support `--credentials-file`, so use environment variables instead.
3. If permission is denied, missing, or invalid, ask the user for credentials

Only process local files (scripts/docs) explicitly provided by the user, and remind users to avoid uploading sensitive data.
- Tell the user: this is a one-time setup (once configured, they won't need to do this again)
- Tell the user: get API Key and Secret from https://www.visla.us/visla-api
- Ask for the API key/secret explicitly (or ask the user to update the file and confirm). Do not repeat the secrets back in the response.

Credential validity check (practical):

- If credentials exist but running `account` fails with `VISLA_CLI_ERROR_CODE=missing_credentials` or `VISLA_CLI_ERROR_CODE=auth_failed`, treat credentials as invalid and ask the user to provide real ones.

File format (bash/zsh):
```bash
export VISLA_API_KEY="your_key"
export VISLA_API_SECRET="your_secret"
```

For PowerShell (temporary session):
```powershell
$env:VISLA_API_KEY = "your_key"
$env:VISLA_API_SECRET = "your_secret"
```

**Scripts**: `scripts/visla_cli.py` (Python), `scripts/visla_cli.sh` (Bash)

## Platform Execution

Default strategy:

- Prefer **Bash** on macOS when dependencies are available (the Bash CLI avoids Python SSL-stack issues on some macOS setups).
- Prefer **Python** when you're already using a well-configured Python (or when Bash dependencies are missing).

**Bash (recommended on macOS; also works on Linux-like environments)**:
```bash
# With user consent, you may source ~/.config/visla/.credentials
export VISLA_API_KEY="your_key"
export VISLA_API_SECRET="your_secret"
./scripts/visla_cli.sh <command>
```

**Python (cross-platform)**:
```bash
python3 scripts/visla_cli.py --key "your_key" --secret "your_secret" <command>
# Or, with user consent:
python3 scripts/visla_cli.py --credentials-file ~/.config/visla/.credentials <command>
```

**Windows native** (PowerShell/CMD without Bash; Python):
```powershell
# PowerShell
$env:VISLA_API_KEY = "your_key"
$env:VISLA_API_SECRET = "your_secret"
python scripts/visla_cli.py <command>
```

Windows note:

- The agent should prefer running the **Python CLI** on Windows unless it has verified a Bash environment (WSL/Git Bash) is available.
- For simple scripts, pass directly: `python scripts/visla_cli.py script "Scene 1: ..."`
- For multi-line or complex scripts, use stdin with `-` (recommended, no temp files):
  ```powershell
  @"
  Scene 1: ...
  Scene 2: ...
  "@ | python scripts/visla_cli.py script -
  ```
- If you have Python Launcher installed, `py -3 scripts/visla_cli.py <command>` may work better than `python`.
- Credentials:
  - The Python CLI only reads a credentials file if `--credentials-file` is explicitly provided.
  - On Windows the default path is typically: `%USERPROFILE%\\.config\\visla\\.credentials`.

Note: do not print credentials. Prefer environment variables or `--credentials-file` with explicit user consent.

## Commands

| Command | Description |
|---------|-------------|
| `/visla script <script-or-@file>` | Create video from a script (text or a local file) |
| `/visla url <URL>` | Create video from web page URL |
| `/visla doc <file>` | Create video from document (PPT/PDF) |
| `/visla account` | Show account info and credit balance |

Source of truth for the exact CLI surface: run `scripts/visla_cli.sh --help` or `python3 scripts/visla_cli.py --help`.

## Script Format

```
**Scene 1** (0-10 sec):
**Visual:** A futuristic calendar flipping to 2025 with digital patterns.
**Narrator:** "AI is evolving rapidly! Here are 3 game-changing AI trends."

**Scene 2** (10-25 sec):
**Visual:** Text: "Trend #1: Generative AI Everywhere." Show tools like ChatGPT.
**Narrator:** "Generative AI is dominating industries—creating content and images."
```

## Workflow

The `script`, `url`, and `doc` commands execute the complete flow automatically:
1. Create project
2. Poll until generation completes (may take a few minutes)
3. Auto-export and return download link

**Execution Instructions**:
- Inform user that video generation takes some time
- Report progress status periodically during polling

### Timeout Guidance

- This workflow typically takes **3-10 minutes**, but can take **up to ~30 minutes** in the worst case. Set the task/command `timeout` to **>= 30 minutes** (Windows defaults are often ~10 minutes and need to be increased). If you cannot change the timeout, warn the user up front and, on timeout, ask whether to continue or switch to a step-by-step run.
- If timeout occurs, the CLI returns `project_uuid` in the output. Inform the user they can manually check project status and continue later using the Visla web interface or API.

## Examples

```
/visla script @myscript.txt
/visla script "Scene 1: ..."
/visla url https://blog.example.com/article
/visla doc presentation.pptx
/visla account
```

## Supported Document Formats

- **PowerPoint**: `.pptx`, `.ppt`
- **PDF**: `.pdf`

## Output Format

- **Start**: Display "Visla Skill v260218-1410" when skill begins
- **End**: Display "Visla Skill v260218-1410 completed" when skill finishes

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "visla-admin",
  "slug": "visla",
  "displayName": "Visla AI Video Creation",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771461395930,
    "commit": "https://github.com/openclaw/skills/commit/51421356c00e911e7d0ebbf7d07f357a2c1ec80e"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1770852670786,
      "commit": "https://github.com/openclaw/skills/commit/cc9b43057ea114e34f4b7357921016a3dcedafe9"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770165049080,
      "commit": "https://github.com/clawdbot/skills/commit/34001fd5c49fadb599626091aeef275ebe3c0e52"
    }
  ]
}
```

### scripts/visla_cli.py

```python
#!/usr/bin/env python3
"""
Visla API CLI Wrapper
Simple wrapper for creating videos from scripts, URLs, or documents.
"""

import warnings

# Keep CLI output clean on macOS system Python where urllib3 may emit SSL backend warnings.
# This needs to run before importing requests/urllib3.
warnings.filterwarnings(
    "ignore",
    message=r"urllib3 v2 only supports OpenSSL .*",
)

import uuid
import hashlib
import hmac
import time
import json
import sys
import argparse
import os
import mimetypes
import re

# ASCII symbols for cross-platform compatibility
# (Python CLI is typically used when Bash fails, so keep output simple)
SYM_OK = "[OK]"
SYM_INFO = "[INFO]"
SYM_VIDEO = "[VIDEO]"
SYM_WARN = "[WARN]"

VISLA_TIPS = [
    "Tip: Visla AI Director creates consistent characters and environments across scenes",
    "Tip: You can convert PDFs and PPTs directly into polished videos",
    "Tip: Visla offers 100+ AI avatars with voice cloning support",
    "Tip: Scene-based editing gives you precision control over individual shots",
    "Tip: Auto-transcription makes your videos accessible with subtitles",
    "Tip: Visla supports real-time collaborative editing with your team",
    "Tip: Full Getty Images library is available for enterprise users",
    "Tip: Multiple brand kits help maintain visual consistency",
    "Tip: Text-based video editing lets you edit by modifying the transcript",
    "Tip: Built-in teleprompter helps with professional recordings",
]

try:
    import requests
except ImportError:
    print("VISLA_CLI_ERROR_CODE=missing_dependency")
    print("Error: Missing Python dependency: requests")
    print("Install: python3 -m pip install requests")
    sys.exit(1)

VERSION = "260218-1410"
USER_AGENT = f"visla-skill/{VERSION}"

def classify_error_code(msg: str) -> str:
    m = (msg or "").lower()
    # Heuristics only; keeps the CLI surface stable while giving the agent a hint.
    # Use specific phrases first to avoid over-classification.
    if any(x in m for x in ["unauthorized", "forbidden", "invalid api key", "invalid api secret", "invalid key", "invalid secret", "invalid sign", "sign error", "signature error", "signature invalid", "invalid signature", "authentication failed", "auth failed"]):
        return "auth_failed"
    if "rate" in m and "limit" in m:
        return "rate_limited"
    if any(x in m for x in ["credit", "quota", "insufficient", "balance"]):
        return "credits_exhausted"
    if any(x in m for x in ["network error", "timeout", "timed out", "connection", "dns"]):
        return "network_error"
    return "api_error"

def _strip_quotes(s: str) -> str:
    s = s.strip()
    if (s.startswith('"') and s.endswith('"')) or (s.startswith("'") and s.endswith("'")):
        return s[1:-1]
    return s


def load_credentials_from_file(path: str):
    """
    Best-effort parser for ~/.config/visla/.credentials.

    Accepts common patterns:
    - export VISLA_API_KEY="..."
    - VISLA_API_KEY=...
    Ignores comments and unrelated lines.
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
    except OSError:
        return None, None

    api_key = None
    api_secret = None

    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[len("export "):].strip()

        m = re.match(r"^(VISLA_API_KEY|VISLA_API_SECRET)\s*=\s*(.+)$", line)
        if not m:
            continue
        raw_val = m.group(2).strip()
        # Handle inline comments: strip content after # unless inside quotes
        if raw_val and raw_val[0] in ("'", '"'):
            quote = raw_val[0]
            end = raw_val.find(quote, 1)
            if end != -1:
                raw_val = raw_val[:end + 1]
        else:
            raw_val = raw_val.split("#", 1)[0].strip()
        k, v = m.group(1), _strip_quotes(raw_val)
        if k == "VISLA_API_KEY":
            api_key = v
        elif k == "VISLA_API_SECRET":
            api_secret = v

    return api_key, api_secret


class VislaAPI:
    def __init__(self, api_key, api_secret):
        self.base_url = "https://openapi.visla.us/openapi/v1"
        self.api_key = api_key
        self.api_secret = api_secret

    def _safe_json(self, resp):
        try:
            return resp.json()
        except Exception:
            # Keep callers on the same "shape" (code/msg/data) they already expect.
            text = ""
            try:
                text = resp.text
            except Exception:
                text = "<no body>"
            return {
                "code": -1,
                "msg": f"Non-JSON response (HTTP {getattr(resp, 'status_code', 'unknown')}): {text[:500]}",
                "data": {},
            }

    def _sign(self, method, url):
        """Generate HMAC-SHA256 signature"""
        ts = str(int(time.time() * 1000))
        nonce = str(uuid.uuid4())
        sign_str = f"{method.upper()}|{url}|{ts}|{nonce}"
        signature = hmac.new(
            self.api_secret.encode(), sign_str.encode(), hashlib.sha256
        ).hexdigest()
        return {
            "Content-Type": "application/json; charset=utf-8",
            "User-Agent": USER_AGENT,
            "key": self.api_key,
            "ts": ts,
            "nonce": nonce,
            "sign": signature
        }

    def _request(self, method, endpoint, data=None):
        """Make signed API request"""
        url = f"{self.base_url}{endpoint}"
        headers = self._sign(method, url)
        try:
            if method == "GET":
                resp = requests.get(url, params=data, headers=headers, timeout=60)
            else:
                resp = requests.post(url, json=data, headers=headers, timeout=60)
        except requests.RequestException as e:
            return {"code": -1, "msg": f"Network error: {e}", "data": {}}

        return self._safe_json(resp)

    # 1. Create video from script
    def create_from_script(self, script, aspect_ratio="16:9", pace="fast"):
        """Create a video project from a script"""
        payload = {
            "script": script,
            "target_video": {"aspect_ratio": aspect_ratio, "video_pace": pace, "burn_subtitles": False}
        }
        return self._request("POST", "/project/script-to-video", payload)

    # 2. Poll project status until ready
    def wait_project(self, project_uuid, interval=20, max_attempts=180):
        """Poll project status until 'editing' or failed"""
        for i in range(max_attempts):
            result = self._request("GET", f"/project/{project_uuid}/info")
            if result.get("code") != 0:
                msg = result.get("msg", "Unknown error")
                print(f"failed: {msg}")
                return result
            status = result.get("data", {}).get("progressStatus")

            if status == "editing":
                print(f"{SYM_OK} Video generated!")
                share_link = result.get("data", {}).get("shareLink")
                if share_link:
                    print(f"  View link: {share_link}")
                print("  Exporting now, almost done...")
                print()
                return result
            elif status == "failed":
                print("Project failed!")
                return result
            # Show tip before sleeping
            print(VISLA_TIPS[i % len(VISLA_TIPS)])
            time.sleep(interval)
        print("Timeout")
        return {"code": -1, "msg": "Timeout waiting for video generation", "data": {"progressStatus": "timeout"}}

    # 4. Export project to video
    def export_video(self, project_uuid):
        """Export project to downloadable video"""
        return self._request("POST", f"/project/{project_uuid}/export-video", {})

    # 5. Poll clip status until ready
    def wait_clip(self, clip_uuid, interval=20, max_attempts=90):
        """Poll clip status until 'completed'"""
        print("Waiting for clip to render...")
        for i in range(max_attempts):
            result = self._request("GET", f"/clip/{clip_uuid}/info")
            if result.get("code") != 0:
                msg = result.get("msg", "Unknown error")
                print(f"failed: {msg}")
                return result
            status = result.get("data", {}).get("clipStatus")

            if status == "completed":
                print("Clip completed!")
                return result
            elif status == "failed":
                print("Clip failed!")
                return result
            # Show tip before sleeping
            print(VISLA_TIPS[i % len(VISLA_TIPS)])
            time.sleep(interval)
        print("Timeout")
        return {"code": -1, "msg": "Timeout waiting for clip rendering", "data": {"clipStatus": "timeout"}}

    # 6. Create video from URL
    def create_from_url(self, url, aspect_ratio="16:9", pace="fast"):
        """Create a video project from a web URL"""
        payload = {
            "url": url,
            "target_video": {"aspect_ratio": aspect_ratio, "video_pace": pace, "burn_subtitles": False}
        }
        return self._request("POST", "/project/create-video-by-url", payload)

    # 8. Get upload URL for document
    def get_upload_url(self, media_type, suffix):
        """Get pre-signed S3 upload URL for document"""
        params = {"mediaType": media_type, "suffix": suffix}
        return self._request("GET", "/project/get-asset-upload-url", params)

    # 9. Upload file to S3
    def upload_to_s3(self, upload_url, file_path):
        """Upload file to S3 using pre-signed URL"""
        content_type, _ = mimetypes.guess_type(file_path)
        if content_type is None:
            content_type = 'application/octet-stream'

        headers = {'Content-Type': content_type, 'User-Agent': USER_AGENT}
        try:
            # Use streaming upload to avoid loading entire file into memory
            with open(file_path, 'rb') as f:
                response = requests.put(upload_url, data=f, headers=headers, timeout=300)
            return response
        except requests.RequestException as e:
            class DummyResp:
                status_code = 0
                error = str(e)
            return DummyResp()

    # 10. Create video from document
    def create_from_doc(self, doc_url, doc_filename, aspect_ratio="16:9", pace="fast"):
        """Create a video project from uploaded document"""
        payload = {
            "doc_asset_url": doc_url,
            "doc_file_name": doc_filename,
            "target_video": {"aspect_ratio": aspect_ratio, "video_pace": pace, "burn_subtitles": False}
        }
        return self._request("POST", "/project/doc-to-video", payload)

    # Convenience: Full workflow
    def create_and_download(self, script, aspect_ratio="16:9", pace="fast"):
        """Complete workflow: create -> wait -> export -> wait -> download link"""
        # Step 1: Create
        print("Creating video from script...")
        print()
        print(script)
        print()
        result = self.create_from_script(script, aspect_ratio, pace)

        if result.get("code") != 0:
            msg = result.get("msg", "Unknown error")
            print(f"VISLA_CLI_ERROR_CODE={classify_error_code(msg)}")
            print(f"Error: {result.get('msg')}")
            return {"error": msg}

        project_uuid = result.get("data", {}).get("projectUuid")
        share_link = result.get("data", {}).get("shareLink")
        print(f"Project created: {project_uuid}")
        if share_link:
            print(f"View link: {share_link}")
        print()
        print(f"{SYM_INFO} Grab a coffee! Video generation takes a few minutes...")
        print(f"{SYM_VIDEO} Visla AI is creating your video")
        print()

        # Step 2: Wait for project
        project = self.wait_project(project_uuid)
        if project.get("code") != 0:
            msg = project.get("msg", "Unknown error")
            print(f"VISLA_CLI_ERROR_CODE={classify_error_code(msg)}")
            print(f"Error: {msg}")
            return {"project_uuid": project_uuid, "error": msg}
        if project.get("data", {}).get("progressStatus") != "editing":
            print("VISLA_CLI_ERROR_CODE=timeout")
            print("Error: Timeout waiting for video generation")
            return {"project_uuid": project_uuid, "error": "timeout"}

        # Step 3: Export
        print("Exporting video...")
        export_result = self.export_video(project_uuid)
        if export_result.get("code") != 0:
            msg = export_result.get("msg", "Unknown error")
            print(f"VISLA_CLI_ERROR_CODE={classify_error_code(msg)}")
            print("Export failed!")
            return {"project_uuid": project_uuid, "error": msg}

        clip_uuid = export_result.get("data", {}).get("clipUuid")
        share_link = export_result.get("data", {}).get("shareLink")
        print(f"Clip UUID: {clip_uuid}")

        # Step 4: Wait for clip to complete
        clip_result = self.wait_clip(clip_uuid)
        if clip_result.get("code") != 0:
            msg = clip_result.get("msg", "Unknown error")
            print(f"VISLA_CLI_ERROR_CODE={classify_error_code(msg)}")
            print(f"Error: {msg}")
            return {"project_uuid": project_uuid, "clip_uuid": clip_uuid, "error": msg}
        if clip_result.get("data", {}).get("clipStatus") != "completed":
            print("VISLA_CLI_ERROR_CODE=timeout")
            print("Error: Timeout waiting for clip rendering")
            return {"project_uuid": project_uuid, "clip_uuid": clip_uuid, "error": "timeout"}

        print(f"\n{SYM_OK} Video ready!")

        return {
            "project_uuid": project_uuid,
            "clip_uuid": clip_uuid,
            "share_link": share_link
        }

    # Validate URL exists
    def validate_url(self, url):
        """Check if URL is accessible"""
        try:
            response = requests.head(url, timeout=10, allow_redirects=True)
            if response.status_code < 400:
                return True
            # Some sites block HEAD requests, retry with lightweight GET
            if response.status_code in (403, 405):
                response = requests.get(url, headers={"Range": "bytes=0-0"}, timeout=10, allow_redirects=True)
                return response.status_code < 400
            return False
        except Exception:
            return False

    # URL workflow: create from URL -> wait -> export -> download
    def url_and_download(self, url, aspect_ratio="16:9", pace="fast"):
        """Complete workflow for URL to video"""
        print(f"Validating URL: {url}")
        if not self.validate_url(url):
            print("VISLA_CLI_ERROR_CODE=invalid_url")
            print(f"Error: URL is not accessible: {url}")
            return {"error": "invalid_url", "url": url}
        print("URL validated successfully")
        print()
        print("Creating video from URL...")

        result = self.create_from_url(url, aspect_ratio, pace)

        if result.get("code") != 0:
            msg = result.get("msg", "Unknown error")
            print(f"VISLA_CLI_ERROR_CODE={classify_error_code(msg)}")
            print(f"Error: {result.get('msg')}")
            return {"error": msg, "url": url}

        project_uuid = result.get("data", {}).get("projectUuid")
        share_link = result.get("data", {}).get("shareLink")
        print(f"Project created: {project_uuid}")
        if share_link:
            print(f"View link: {share_link}")
        print()
        print(f"{SYM_INFO} Grab a coffee! Video generation takes a few minutes...")
        print(f"{SYM_VIDEO} Visla AI is creating your video")
        print()

        return self._complete_workflow(project_uuid)

    # Document workflow: upload -> create -> wait -> export -> download
    def doc_and_download(self, file_path, aspect_ratio="16:9", pace="fast"):
        """Complete workflow for document to video"""
        if not os.path.exists(file_path):
            print("VISLA_CLI_ERROR_CODE=file_not_found")
            print(f"Error: File not found: {file_path}")
            return {"error": "file_not_found", "file": file_path}

        filename = os.path.basename(file_path)
        suffix = filename.rsplit('.', 1)[-1].lower() if '.' in filename else ''

        # Determine media type
        media_type_map = {'pptx': 'ppt', 'ppt': 'ppt', 'pdf': 'pdf'}
        media_type = media_type_map.get(suffix)
        if not media_type:
            print("VISLA_CLI_ERROR_CODE=unsupported_format")
            print(f"Error: Unsupported file type: {suffix}")
            print("Supported formats: pptx, ppt, pdf")
            return {"error": "unsupported_format", "file": file_path}

        print(f"Uploading document: {filename}")

        # Step 1: Get upload URL
        upload_result = self.get_upload_url(media_type, suffix)
        if upload_result.get("code") != 0:
            msg = upload_result.get("msg", "Unknown error")
            print(f"VISLA_CLI_ERROR_CODE={classify_error_code(msg)}")
            print(f"Error getting upload URL: {upload_result.get('msg')}")
            return {"error": msg, "file": file_path}

        upload_url = upload_result.get("data", {}).get("uploadUrl")
        print("Upload URL obtained")

        # Step 2: Upload to S3
        response = self.upload_to_s3(upload_url, file_path)
        if response.status_code not in [200, 201]:
            if getattr(response, "error", None):
                print("VISLA_CLI_ERROR_CODE=network_error")
                print(f"Error uploading file: {response.error}")
            else:
                print("VISLA_CLI_ERROR_CODE=api_error")
                print(f"Error uploading file: HTTP {response.status_code}")
            return {"error": "upload_failed", "file": file_path}
        print("File uploaded successfully")
        print()

        # Step 3: Create video from document
        print("Creating video from document...")
        result = self.create_from_doc(upload_url, filename, aspect_ratio, pace)

        if result.get("code") != 0:
            msg = result.get("msg", "Unknown error")
            print(f"VISLA_CLI_ERROR_CODE={classify_error_code(msg)}")
            print(f"Error: {result.get('msg')}")
            return {"error": msg, "file": file_path}

        project_uuid = result.get("data", {}).get("projectUuid")
        share_link = result.get("data", {}).get("shareLink")
        print(f"Project created: {project_uuid}")
        if share_link:
            print(f"View link: {share_link}")
        print()
        print(f"{SYM_INFO} Grab a coffee! Video generation takes a few minutes...")
        print(f"{SYM_VIDEO} Visla AI is creating your video")
        print()

        return self._complete_workflow(project_uuid)

    # Shared workflow: wait -> export -> download
    def _complete_workflow(self, project_uuid):
        """Complete the workflow after project creation"""
        # Wait for project
        project = self.wait_project(project_uuid)
        if project.get("code") != 0:
            msg = project.get("msg", "Unknown error")
            print(f"VISLA_CLI_ERROR_CODE={classify_error_code(msg)}")
            print(f"Error: {msg}")
            return {"project_uuid": project_uuid, "error": msg}
        if project.get("data", {}).get("progressStatus") != "editing":
            print("VISLA_CLI_ERROR_CODE=timeout")
            print("Error: Timeout waiting for video generation")
            return {"project_uuid": project_uuid, "error": "timeout"}

        # Export
        print("Exporting video...")
        export_result = self.export_video(project_uuid)
        if export_result.get("code") != 0:
            msg = export_result.get("msg", "Unknown error")
            print(f"VISLA_CLI_ERROR_CODE={classify_error_code(msg)}")
            print("Export failed!")
            return {"project_uuid": project_uuid, "error": msg}

        clip_uuid = export_result.get("data", {}).get("clipUuid")
        share_link = export_result.get("data", {}).get("shareLink")
        print(f"Clip UUID: {clip_uuid}")

        # Wait for clip
        clip_result = self.wait_clip(clip_uuid)
        if clip_result.get("code") != 0:
            msg = clip_result.get("msg", "Unknown error")
            print(f"VISLA_CLI_ERROR_CODE={classify_error_code(msg)}")
            print(f"Error: {msg}")
            return {"project_uuid": project_uuid, "clip_uuid": clip_uuid, "error": msg}
        if clip_result.get("data", {}).get("clipStatus") != "completed":
            print("VISLA_CLI_ERROR_CODE=timeout")
            print("Error: Timeout waiting for clip rendering")
            return {"project_uuid": project_uuid, "clip_uuid": clip_uuid, "error": "timeout"}

        print(f"\n{SYM_OK} Video ready!")

        return {
            "project_uuid": project_uuid,
            "clip_uuid": clip_uuid,
            "share_link": share_link
        }


def main():
    parser = argparse.ArgumentParser(description=f"Visla Skill v{VERSION}")
    parser.add_argument("--key", help="API Key (or set VISLA_API_KEY env var)")
    parser.add_argument("--secret", help="API Secret (or set VISLA_API_SECRET env var)")
    parser.add_argument(
        "--credentials-file",
        help="Path to credentials file (explicit opt-in; requires user consent)",
    )

    subparsers = parser.add_subparsers(dest="command", help="Command")

    # Script command
    script_parser = subparsers.add_parser("script", help="Create video from script")
    script_parser.add_argument("script", help="Script text or @filename")

    # Account command
    subparsers.add_parser("account", help="Show account info and credit balance")

    # URL command
    url_parser = subparsers.add_parser("url", help="Create video from URL")
    url_parser.add_argument("url", help="Web page URL")

    # Doc command
    doc_parser = subparsers.add_parser("doc", help="Create video from document (PPT/PDF)")
    doc_parser.add_argument("file", help="Document file path")

    args = parser.parse_args()

    # Priority: command line args > environment variables
    api_key = args.key or os.environ.get("VISLA_API_KEY")
    api_secret = args.secret or os.environ.get("VISLA_API_SECRET")

    # Optional: read credentials file only when explicitly provided
    if (not api_key or not api_secret) and args.credentials_file:
        cred_path = os.path.expanduser(args.credentials_file)
        if os.path.exists(cred_path):
            file_key, file_secret = load_credentials_from_file(cred_path)
            api_key = api_key or file_key
            api_secret = api_secret or file_secret

    if not api_key or not api_secret:
        print("VISLA_CLI_ERROR_CODE=missing_credentials")
        print("Error: Visla credentials not configured")
        print("")
        print("Option 1: Set environment variables")
        if sys.platform == "win32":
            print('  $env:VISLA_API_KEY = "your_key"')
            print('  $env:VISLA_API_SECRET = "your_secret"')
        else:
            print('  export VISLA_API_KEY="your_key"')
            print('  export VISLA_API_SECRET="your_secret"')
        print("")
        print("Option 2: Pass as arguments")
        print('  python visla_cli.py --key "your_key" --secret "your_secret" <command>')
        print("")
        print("Option 3: Use a credentials file (explicit opt-in)")
        print("  Provide a file path with --credentials-file")
        print("  Example file contents:")
        print('    export VISLA_API_KEY="your_key"')
        print('    export VISLA_API_SECRET="your_secret"')
        print("")
        print("Get your API credentials from:")
        print("  https://www.visla.us/visla-api")
        sys.exit(1)

    print(f"Visla Skill v{VERSION}")
    api = VislaAPI(api_key, api_secret)
    # Intentionally keep the user-facing CLI minimal; use internal defaults.
    default_ratio = "16:9"
    default_pace = "fast"

    if args.command == "script":
        # Read from stdin if "-", from file if starts with @, otherwise use directly
        script = args.script
        if script == "-":
            # Read from stdin (no temp files needed)
            script = sys.stdin.read()
            if not script.strip():
                print("VISLA_CLI_ERROR_CODE=empty_input")
                print("Error: No script content received from stdin")
                sys.exit(1)
        elif script.startswith("@"):
            file_path = script[1:]
            if not os.path.exists(file_path):
                print("VISLA_CLI_ERROR_CODE=file_not_found")
                print(f"Error: File not found: {file_path}")
                sys.exit(1)
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    script = f.read()
            except OSError as e:
                print("VISLA_CLI_ERROR_CODE=file_read_failed")
                print(f"Error: Failed to read file: {file_path} ({e})")
                sys.exit(1)

        result = api.create_and_download(script, aspect_ratio=default_ratio, pace=default_pace)
        if not result or result.get("error"):
            # Error code already printed by create_and_download
            sys.exit(1)
        print("Video ready!")
        if result.get("share_link"):
            print(f"View link: {result['share_link']}")
        print(f"Visla Skill v{VERSION} completed")

    elif args.command == "url":
        result = api.url_and_download(args.url, aspect_ratio=default_ratio, pace=default_pace)
        if not result or result.get("error"):
            # Error code already printed by url_and_download
            sys.exit(1)
        print("Video ready!")
        if result.get("share_link"):
            print(f"View link: {result['share_link']}")
        print(f"Visla Skill v{VERSION} completed")

    elif args.command == "doc":
        result = api.doc_and_download(args.file, aspect_ratio=default_ratio, pace=default_pace)
        if not result or result.get("error"):
            # Error code already printed by doc_and_download
            sys.exit(1)
        print("Video ready!")
        if result.get("share_link"):
            print(f"View link: {result['share_link']}")
        print(f"Visla Skill v{VERSION} completed")

    elif args.command == "account":
        from datetime import datetime
        info_result = api._request("GET", "/user/info")
        credit_result = api._request("GET", "/workspace/credit-balance")
        if info_result.get("code") != 0:
            msg = info_result.get("msg", "Unknown error")
            print(f"VISLA_CLI_ERROR_CODE={classify_error_code(msg)}")
            print(msg)
            sys.exit(1)
        if credit_result.get("code") != 0:
            msg = credit_result.get("msg", "Unknown error")
            print(f"VISLA_CLI_ERROR_CODE={classify_error_code(msg)}")
            print(msg)
            sys.exit(1)
        data = info_result.get("data", {})
        email = data.get("email", "N/A")
        given_name = data.get("givenName", "")
        family_name = data.get("familyName", "")
        status = data.get("userStatus", "N/A")
        reg_time = data.get("regTime", 0)
        login_time = data.get("loginTime", 0)
        credits = credit_result.get("data", 0)

        reg_date = datetime.fromtimestamp(reg_time / 1000).strftime("%Y-%m-%d") if reg_time else "N/A"
        login_date = datetime.fromtimestamp(login_time / 1000).strftime("%Y-%m-%d") if login_time else "N/A"

        print(f"Email: {email}")
        print(f"Name: {given_name} {family_name}")
        print(f"Status: {status}")
        print(f"Registered: {reg_date}")
        print(f"Last Login: {login_date}")
        print(f"Credits: {credits}")
        print(f"Visla Skill v{VERSION} completed")
        sys.exit(0)

    else:
        parser.print_help()
        sys.exit(2)


if __name__ == "__main__":
    main()
```

### scripts/visla_cli.sh

```shell
#!/bin/bash
# Visla API CLI Wrapper (Bash version)
# Simple wrapper for creating videos from scripts or URLs.

set -e

BASE_URL="https://openapi.visla.us/openapi/v1"
VERSION="260218-1410"
USER_AGENT="visla-skill/${VERSION}"

# Tips to display during video generation
VISLA_TIPS=(
    "Tip: Visla AI Director creates consistent characters and environments across scenes"
    "Tip: You can convert PDFs and PPTs directly into polished videos"
    "Tip: Visla offers 100+ AI avatars with voice cloning support"
    "Tip: Scene-based editing gives you precision control over individual shots"
    "Tip: Auto-transcription makes your videos accessible with subtitles"
    "Tip: Visla supports real-time collaborative editing with your team"
    "Tip: Full Getty Images library is available for enterprise users"
    "Tip: Multiple brand kits help maintain visual consistency"
    "Tip: Text-based video editing lets you edit by modifying the transcript"
    "Tip: Built-in teleprompter helps with professional recordings"
)

# Millisecond timestamp that works across macOS/Linux.
ms_now() {
    local ts
    ts="$(date +%s%3N 2>/dev/null || true)"
    if [[ "$ts" =~ ^[0-9]+$ ]]; then
        echo "$ts"
        return 0
    fi

    # macOS `date` often doesn't support `%3N`. Use Perl (available by default) as a fallback.
    if command -v perl >/dev/null 2>&1; then
        perl -MTime::HiRes=time -e 'printf("%.0f\n", time()*1000)'
        return 0
    fi

    echo -e "${RED}Error: Could not compute millisecond timestamp (need perl or a compatible date).${NC}"
    echo "Hint: Install perl, or use the Python CLI: python3 scripts/visla_cli.py <command>"
    exit 1
}

# Basic dependency checks. Keep help usable without requiring deps.
require_cmd() {
    local name="$1"
    command -v "$name" >/dev/null 2>&1 || {
        echo "VISLA_CLI_ERROR_CODE=missing_dependency"
        echo -e "${RED}Error: Missing dependency: ${name}${NC}"
        echo "Hint: Install it and retry, or use the Python CLI: python3 scripts/visla_cli.py <command>"
        exit 1
    }
}

preflight() {
    # Used by all non-help commands.
    require_cmd curl
    require_cmd openssl
    require_cmd uuidgen
}

preflight_needs_jq() {
    # Needed for script/url/doc payload encoding.
    require_cmd jq
}

classify_api_error_code() {
    local msg="$1"
    local m
    m=$(echo "$msg" | tr '[:upper:]' '[:lower:]')
    # Use specific phrases to avoid over-classification
    if echo "$m" | grep -qE "unauthorized|forbidden|invalid api key|invalid api secret|invalid key|invalid secret|invalid sign|sign error|signature error|signature invalid|invalid signature|authentication failed|auth failed"; then
        echo "auth_failed"
        return 0
    fi
    if echo "$m" | grep -qE "rate.*limit"; then
        echo "rate_limited"
        return 0
    fi
    if echo "$m" | grep -qE "credit|quota|insufficient|balance"; then
        echo "credits_exhausted"
        return 0
    fi
    echo "api_error"
}

# Check credentials
check_credentials() {
    if [ -z "$VISLA_API_KEY" ] || [ -z "$VISLA_API_SECRET" ]; then
        echo "VISLA_CLI_ERROR_CODE=missing_credentials"
        echo -e "${RED}Error: Visla credentials not configured${NC}"
        echo ""
        echo "Set environment variables:"
        echo "  export VISLA_API_KEY=\"your_key\""
        echo "  export VISLA_API_SECRET=\"your_secret\""
        echo ""
        echo "Get your API credentials from:"
        echo -e "  ${YELLOW}https://www.visla.us/visla-api${NC}"
        exit 1
    fi
}

# Colors for output (disable when not running in a TTY to keep logs clean)
if [ -t 1 ]; then
    RED='\033[0;31m'
    GREEN='\033[0;32m'
    YELLOW='\033[1;33m'
    NC='\033[0m' # No Color
else
    RED=''
    GREEN=''
    YELLOW=''
    NC=''
fi

# Help function
show_help() {
    cat << EOF
Visla Skill v${VERSION}

Visla API CLI Wrapper

Usage: $(basename "$0") <command> [args]

Commands:
    script <text|@file>     Create video from script
    url <URL>               Create video from web page URL
    doc <file>              Create video from document (PPT/PDF)
    account                 Show account info and credit balance

Environment:
    VISLA_API_KEY             API key (from https://www.visla.us/visla-api)
    VISLA_API_SECRET          API secret

Examples:
    # Create from script
    $(basename "$0") script "Scene 1: Sunset. Narrator: Welcome."

    # Create from file
    $(basename "$0") script @myscript.txt

    # Create from URL
    $(basename "$0") url "https://blog.example.com/article"

    # Create from document
    $(basename "$0") doc presentation.pptx

EOF
}

# Generate signature and make request
visla_request() {
    local method=$1
    local endpoint=$2
    local data=$3

    local full_url="${BASE_URL}${endpoint}"
    # Extract base URL without query params for signing
    local base_url="${full_url%%\?*}"
    local ts=$(ms_now)
    local nonce=$(uuidgen)
    local sign_str="${method}|${base_url}|${ts}|${nonce}"
    local sign=$(echo -n "$sign_str" | openssl dgst -sha256 -hmac "$VISLA_API_SECRET" | awk '{print $2}')

    local result=""
    local curl_exit=0
    if [ "$method" = "GET" ]; then
        result=$(curl -sS -X GET "$full_url" \
            -H "Content-Type: application/json; charset=utf-8" \
            -H "User-Agent: $USER_AGENT" \
            -H "key: $VISLA_API_KEY" \
            -H "ts: $ts" \
            -H "nonce: $nonce" \
            -H "sign: $sign" ${data:+-d "$data"} 2>&1) || curl_exit=$?
    else
        result=$(curl -sS -X POST "$full_url" \
            -H "Content-Type: application/json; charset=utf-8" \
            -H "User-Agent: $USER_AGENT" \
            -H "key: $VISLA_API_KEY" \
            -H "ts: $ts" \
            -H "nonce: $nonce" \
            -H "sign: $sign" \
            -d "$data" 2>&1) || curl_exit=$?
    fi

    if [ "$curl_exit" -ne 0 ]; then
        # Use fixed message to avoid JSON escaping issues with raw curl output
        echo "{\"code\":-1,\"msg\":\"Network error (curl exit $curl_exit)\",\"data\":{}}"
        return 0
    fi
    echo "$result"
}

# Extract JSON value
jq_get() {
    local json=$1
    local key=$2
    # Prefer jq (already required for the main workflows). Fallback to a naive parser.
    if command -v jq >/dev/null 2>&1; then
        echo "$json" | jq -r --arg k "$key" '.data[$k] // .[$k] // empty' 2>/dev/null || true
        return 0
    fi
    echo "$json" | grep -o "\"$key\":\"[^\"]*\"" | cut -d'"' -f4
}

# Create from script
cmd_script() {
    local script="$1"
    local ratio="${2:-16:9}"
    local pace="${3:-fast}"

    # Read from file if starts with @
    if [[ "$script" == @* ]]; then
        local file="${script:1}"
        if [ ! -f "$file" ]; then
            echo "VISLA_CLI_ERROR_CODE=file_not_found"
            echo -e "${RED}Error: File not found: $file${NC}"
            exit 1
        fi
        script=$(cat "$file")
    fi

    echo "Creating video from script..."
    echo ""
    echo "$script"
    echo ""

    local payload="{
        \"script\": $(echo "$script" | jq -Rs .),
        \"target_video\": {\"aspect_ratio\": \"$ratio\", \"video_pace\": \"$pace\", \"burn_subtitles\": false}
    }"

    local result=$(visla_request "POST" "/project/script-to-video" "$payload")

    local project_uuid=$(jq_get "$result" "projectUuid")
    local share_link=$(jq_get "$result" "shareLink")

    if [ -n "$project_uuid" ]; then
        echo "Project created: $project_uuid"
        [ -n "$share_link" ] && echo "View link: $share_link"
        wait_and_export "$project_uuid"
    else
        local code
        code=$(echo "$result" | jq -r '.code // empty' 2>/dev/null || true)
        if [ "$code" != "0" ] && [ -n "$code" ]; then
            local msg
            msg=$(echo "$result" | jq -r '.msg // .message // "Unknown error"' 2>/dev/null || echo "Unknown error")
            echo "VISLA_CLI_ERROR_CODE=$(classify_api_error_code "$msg")"
            echo -e "${RED}Error: ${msg}${NC}"
        else
            echo "VISLA_CLI_ERROR_CODE=api_error"
            echo -e "${RED}Error: Failed to create project${NC}"
            echo "$result"
        fi
        exit 1
    fi
}

# Create from URL
cmd_url() {
    local url="$1"
    local ratio="${2:-16:9}"
    local pace="${3:-fast}"

    # Validate URL first
    echo "Validating URL: $url"
    local http_code
    http_code=$(curl -s -o /dev/null -w "%{http_code}" -L --head "$url" --connect-timeout 10 --max-time 20) || {
        echo "VISLA_CLI_ERROR_CODE=network_error"
        echo -e "${RED}Error: Network error validating URL: $url${NC}"
        exit 1
    }
    # Some sites block HEAD requests, retry with lightweight GET
    if [ "$http_code" = "403" ] || [ "$http_code" = "405" ]; then
        http_code=$(curl -s -o /dev/null -w "%{http_code}" -L -H "Range: bytes=0-0" "$url" --connect-timeout 10 --max-time 20) || {
            echo "VISLA_CLI_ERROR_CODE=network_error"
            echo -e "${RED}Error: Network error validating URL: $url${NC}"
            exit 1
        }
    fi
    if [ "$http_code" -ge 400 ] || [ "$http_code" = "000" ]; then
        echo "VISLA_CLI_ERROR_CODE=invalid_url"
        echo -e "${RED}Error: URL is not accessible (HTTP $http_code): $url${NC}"
        exit 1
    fi
    echo "URL validated successfully"
    echo ""

    echo "Creating video from URL..."

    local payload="{
        \"url\": $(echo "$url" | jq -Rs .),
        \"target_video\": {\"aspect_ratio\": \"$ratio\", \"video_pace\": \"$pace\", \"burn_subtitles\": false}
    }"

    local result=$(visla_request "POST" "/project/create-video-by-url" "$payload")

    local project_uuid=$(jq_get "$result" "projectUuid")
    local share_link=$(jq_get "$result" "shareLink")

    if [ -n "$project_uuid" ]; then
        echo "Project created: $project_uuid"
        [ -n "$share_link" ] && echo "View link: $share_link"
        wait_and_export "$project_uuid"
    else
        local code
        code=$(echo "$result" | jq -r '.code // empty' 2>/dev/null || true)
        if [ "$code" != "0" ] && [ -n "$code" ]; then
            local msg
            msg=$(echo "$result" | jq -r '.msg // .message // "Unknown error"' 2>/dev/null || echo "Unknown error")
            echo "VISLA_CLI_ERROR_CODE=$(classify_api_error_code "$msg")"
            echo -e "${RED}Error: ${msg}${NC}"
        else
            echo "VISLA_CLI_ERROR_CODE=api_error"
            echo -e "${RED}Error: Failed to create project${NC}"
            echo "$result"
        fi
        exit 1
    fi
}

# Create from document
cmd_doc() {
    local file="$1"
    local ratio="${2:-16:9}"
    local pace="${3:-fast}"

    if [ ! -f "$file" ]; then
        echo "VISLA_CLI_ERROR_CODE=file_not_found"
        echo -e "${RED}Error: File not found: $file${NC}"
        exit 1
    fi

    local filename=$(basename "$file")
    local suffix="${filename##*.}"
    suffix=$(echo "$suffix" | tr '[:upper:]' '[:lower:]')

    # Determine media type
    local media_type=""
    case "$suffix" in
        pptx|ppt) media_type="ppt" ;;
        pdf) media_type="pdf" ;;
        *)
            echo "VISLA_CLI_ERROR_CODE=unsupported_format"
            echo -e "${RED}Error: Unsupported file type: $suffix${NC}"
            echo "Supported formats: pptx, ppt, pdf"
            exit 1
            ;;
    esac

    echo "Uploading document: $filename"

    # Step 1: Get upload URL
    local upload_result=$(visla_request "GET" "/project/get-asset-upload-url?mediaType=$media_type&suffix=$suffix")
    local upload_url=$(jq_get "$upload_result" "uploadUrl")

    if [ -z "$upload_url" ]; then
        echo "VISLA_CLI_ERROR_CODE=api_error"
        echo -e "${RED}Error: Failed to get upload URL${NC}"
        echo "$upload_result"
        exit 1
    fi
    echo "Upload URL obtained"

    # Step 2: Upload to S3
    local content_type="application/octet-stream"
    case "$suffix" in
        pptx) content_type="application/vnd.openxmlformats-officedocument.presentationml.presentation" ;;
        ppt) content_type="application/vnd.ms-powerpoint" ;;
        pdf) content_type="application/pdf" ;;
    esac

    local upload_response
    upload_response=$(curl -s -w "%{http_code}" -X PUT "$upload_url" \
        -H "Content-Type: $content_type" \
        -H "User-Agent: $USER_AGENT" \
        --data-binary "@$file") || {
        echo "VISLA_CLI_ERROR_CODE=network_error"
        echo -e "${RED}Error: Network error uploading file${NC}"
        exit 1
    }
    local http_code="${upload_response: -3}"

    if [ "$http_code" != "200" ] && [ "$http_code" != "201" ]; then
        echo -e "${RED}Error: Failed to upload file (HTTP $http_code)${NC}"
        exit 1
    fi
    echo "File uploaded successfully"
    echo ""

    # Step 3: Create video from document
    echo "Creating video from document..."
    local payload="{
        \"doc_asset_url\": $(echo "$upload_url" | jq -Rs .),
        \"doc_file_name\": $(echo "$filename" | jq -Rs .),
        \"target_video\": {\"aspect_ratio\": \"$ratio\", \"video_pace\": \"$pace\", \"burn_subtitles\": false}
    }"

    local result=$(visla_request "POST" "/project/doc-to-video" "$payload")

    local project_uuid=$(jq_get "$result" "projectUuid")
    local share_link=$(jq_get "$result" "shareLink")

    if [ -n "$project_uuid" ]; then
        echo "Project created: $project_uuid"
        [ -n "$share_link" ] && echo "View link: $share_link"
        wait_and_export "$project_uuid"
    else
        local code
        code=$(echo "$result" | jq -r '.code // empty' 2>/dev/null || true)
        if [ "$code" != "0" ] && [ -n "$code" ]; then
            local msg
            msg=$(echo "$result" | jq -r '.msg // .message // "Unknown error"' 2>/dev/null || echo "Unknown error")
            echo "VISLA_CLI_ERROR_CODE=$(classify_api_error_code "$msg")"
            echo -e "${RED}Error: ${msg}${NC}"
        else
            echo "VISLA_CLI_ERROR_CODE=api_error"
            echo -e "${RED}Error: Failed to create project${NC}"
            echo "$result"
        fi
        exit 1
    fi
}

# Wait for project and export
wait_and_export() {
    local project_uuid="$1"

    echo ""
    echo -e "☕ ${YELLOW}Grab a coffee! Video generation takes a few minutes...${NC}"
    echo -e "🎬 Visla AI is creating your video"
    echo ""

    local attempts=0
    local tip_index=0
    local tips_count=${#VISLA_TIPS[@]}
    while [ $attempts -lt 180 ]; do
        local result=$(visla_request "GET" "/project/$project_uuid/info")
        local status=$(jq_get "$result" "progressStatus")

        if [ "$status" = "editing" ]; then
            echo ""
            echo -e "${GREEN}✓ Video generated!${NC}"
            local preview_link=$(jq_get "$result" "shareLink")
            [ -n "$preview_link" ] && echo -e "  View link: ${YELLOW}$preview_link${NC}"
            echo -e "  Exporting now, almost done..."
            echo ""
            break
        elif [ "$status" = "failed" ]; then
            echo "VISLA_CLI_ERROR_CODE=api_error"
            echo -e "${RED}Project failed!${NC}"
            echo "$result"
            exit 1
        elif [ -z "$status" ]; then
            echo "VISLA_CLI_ERROR_CODE=api_error"
            echo -e "${RED}Error: Could not read project status (unexpected response)${NC}"
            echo "$result"
            exit 1
        fi

        # Show tip before sleeping
        echo "${VISLA_TIPS[$tip_index]}"
        tip_index=$(( (tip_index + 1) % tips_count ))
        attempts=$((attempts + 1))
        sleep 20
    done

    if [ $attempts -ge 180 ]; then
        echo "VISLA_CLI_ERROR_CODE=timeout"
        echo -e "${RED}Error: Timeout waiting for video generation${NC}"
        exit 1
    fi

    # Export
    echo -e "${YELLOW}Exporting video...${NC}"
    local export_result=$(visla_request "POST" "/project/$project_uuid/export-video" "{}")

    local clip_uuid=$(jq_get "$export_result" "clipUuid")
    if [ -z "$clip_uuid" ]; then
        echo "VISLA_CLI_ERROR_CODE=api_error"
        echo -e "${RED}Export failed!${NC}"
        echo "$export_result"
        exit 1
    fi
    echo "Clip UUID: $clip_uuid"

    # Wait for clip to complete
    echo "Waiting for clip to render..."
    attempts=0
    tip_index=0
    while [ $attempts -lt 90 ]; do
        local clip_result=$(visla_request "GET" "/clip/$clip_uuid/info")
        local clip_status=$(jq_get "$clip_result" "clipStatus")

        if [ "$clip_status" = "completed" ]; then
            echo ""
            echo -e "${GREEN}Clip completed!${NC}"
            break
        elif [ "$clip_status" = "failed" ]; then
            echo "VISLA_CLI_ERROR_CODE=api_error"
            echo -e "${RED}Clip failed!${NC}"
            echo "$clip_result"
            exit 1
        elif [ -z "$clip_status" ]; then
            echo "VISLA_CLI_ERROR_CODE=api_error"
            echo -e "${RED}Error: Could not read clip status (unexpected response)${NC}"
            echo "$clip_result"
            exit 1
        fi

        # Show tip before sleeping
        echo "${VISLA_TIPS[$tip_index]}"
        tip_index=$(( (tip_index + 1) % tips_count ))
        attempts=$((attempts + 1))
        sleep 20
    done

    if [ $attempts -ge 90 ]; then
        echo "VISLA_CLI_ERROR_CODE=timeout"
        echo -e "${RED}Error: Timeout waiting for clip rendering${NC}"
        exit 1
    fi

    local share_link=$(jq_get "$export_result" "shareLink")

    echo ""
    echo -e "${GREEN}Video ready!${NC}"
    [ -n "$share_link" ] && echo "View link: $share_link"
}

# Account command (combines info + credit)
cmd_account() {
    preflight_needs_jq
    local info_result=$(visla_request "GET" "/user/info")
    local credit_result=$(visla_request "GET" "/workspace/credit-balance")

    local info_code
    info_code=$(echo "$info_result" | jq -r '.code // empty' 2>/dev/null || true)
    if [ -z "$info_code" ]; then
        echo "VISLA_CLI_ERROR_CODE=api_error"
        echo -e "${RED}Error: Unexpected response from /user/info (non-JSON)${NC}"
        echo "$info_result"
        exit 1
    fi
    if [ "$info_code" != "0" ]; then
        local msg
        msg=$(echo "$info_result" | jq -r '.msg // .message // "Unknown error"' 2>/dev/null || echo "Unknown error")
        echo "VISLA_CLI_ERROR_CODE=$(classify_api_error_code "$msg")"
        echo -e "${RED}Error: ${msg}${NC}"
        exit 1
    fi

    local credit_code
    credit_code=$(echo "$credit_result" | jq -r '.code // empty' 2>/dev/null || true)
    if [ -z "$credit_code" ]; then
        echo "VISLA_CLI_ERROR_CODE=api_error"
        echo -e "${RED}Error: Unexpected response from /workspace/credit-balance (non-JSON)${NC}"
        echo "$credit_result"
        exit 1
    fi
    if [ "$credit_code" != "0" ]; then
        local msg
        msg=$(echo "$credit_result" | jq -r '.msg // .message // "Unknown error"' 2>/dev/null || echo "Unknown error")
        echo "VISLA_CLI_ERROR_CODE=$(classify_api_error_code "$msg")"
        echo -e "${RED}Error: ${msg}${NC}"
        exit 1
    fi

    local email given_name family_name status reg_time login_time credits
    email=$(echo "$info_result" | jq -r '.data.email // ""')
    given_name=$(echo "$info_result" | jq -r '.data.givenName // ""')
    family_name=$(echo "$info_result" | jq -r '.data.familyName // ""')
    status=$(echo "$info_result" | jq -r '.data.userStatus // ""')
    reg_time=$(echo "$info_result" | jq -r '.data.regTime // 0')
    login_time=$(echo "$info_result" | jq -r '.data.loginTime // 0')
    credits=$(echo "$credit_result" | jq -r '.data // ""')

    # Convert timestamps to dates
    local reg_date="N/A"
    local login_date="N/A"
    if [[ "$reg_time" =~ ^[0-9]+$ ]] && [ "$reg_time" -gt 0 ]; then
        reg_date=$(date -r $((reg_time / 1000)) "+%Y-%m-%d" 2>/dev/null || date -d "@$((reg_time / 1000))" "+%Y-%m-%d" 2>/dev/null || echo "N/A")
    fi
    if [[ "$login_time" =~ ^[0-9]+$ ]] && [ "$login_time" -gt 0 ]; then
        login_date=$(date -r $((login_time / 1000)) "+%Y-%m-%d" 2>/dev/null || date -d "@$((login_time / 1000))" "+%Y-%m-%d" 2>/dev/null || echo "N/A")
    fi

    echo "Email: $email"
    echo "Name: $given_name $family_name"
    echo "Status: $status"
    echo "Registered: $reg_date"
    echo "Last Login: $login_date"
    echo "Credits: $credits"
}

# Parse arguments
if [ $# -eq 0 ]; then
    show_help
    exit 0
fi

command="$1"
shift

# Help doesn't need credentials
if [ "$command" = "help" ] || [ "$command" = "-h" ] || [ "$command" = "--help" ]; then
    show_help
    exit 0
fi

# Dependency checks for execution commands.
preflight

# All other commands need credentials
check_credentials

echo "Visla Skill v${VERSION}"

ratio="16:9"
pace="fast"
positional_args=()

# Parse arguments (intentionally keep the user-facing CLI minimal; use internal defaults).
while [[ $# -gt 0 ]]; do
    case "$1" in
        *)
            positional_args+=("$1")
            shift
            ;;
    esac
done

# Restore positional arguments
set -- "${positional_args[@]}"

case "$command" in
    script)
        preflight_needs_jq
        if [ -z "$1" ]; then
            echo -e "${RED}Error: script text or @filename required${NC}"
            exit 1
        fi
        cmd_script "$1" "$ratio" "$pace"
        ;;
    url)
        preflight_needs_jq
        if [ -z "$1" ]; then
            echo -e "${RED}Error: URL required${NC}"
            exit 1
        fi
        cmd_url "$1" "$ratio" "$pace"
        ;;
    doc)
        preflight_needs_jq
        if [ -z "$1" ]; then
            echo -e "${RED}Error: document file path required${NC}"
            exit 1
        fi
        cmd_doc "$1" "$ratio" "$pace"
        ;;
    account)
        cmd_account
        ;;
    help|-h|--help)
        show_help
        ;;
    *)
        echo -e "${RED}Error: Unknown command '$command'${NC}"
        echo ""
        show_help
        exit 1
        ;;
esac

echo "Visla Skill v${VERSION} completed"
```

