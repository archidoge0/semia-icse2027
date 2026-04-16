---
name: seedance2-api
description: Out-of-the-box Seedance 2.0 API skill — just one API key to generate AI videos. Builds storyboards, generates reference images with Seedream 4.5, submits video tasks, and polls results. Supports both MCP and standalone Python script mode. Use when the user mentions seedance, AI video, storyboard, or video generation.
license: MIT
compatibility: Requires Python 3.8+ with requests. Works with Cursor, Claude Code, or any SKILL.md-compatible agent.
metadata:
  author: hexiaochun
  version: "1.1"
  tags: video-generation ai-video seedance storyboard bytedance seedream
---

# Seedance 2.0 Storyboard & Video Generation

End-to-end workflow from concept to final video: Storyboard → Reference images → Submit video task → Get results.

## Step 0: Determine Execution Mode (MCP or Script)

**Check MCP availability first:**

1. Check `xskill-ai` MCP service status (read `mcps/user-xskill-ai/STATUS.md`)
2. If MCP is available → use `submit_task` / `get_task` and other MCP tools
3. If MCP is unavailable or returns errors → switch to **Script Mode**

**Script mode prerequisites:**

1. Verify `XSKILL_API_KEY` environment variable is set (run `echo $XSKILL_API_KEY | head -c 10`)
2. If not set, prompt the user:
   ```
   export XSKILL_API_KEY=sk-your-api-key
   Get your API Key: https://www.xskill.ai/#/v2/api-keys
   ```
3. Verify `requests` is installed (`pip install requests`)

**Script path:** Located under this skill's directory at `scripts/seedance_api.py`:
```bash
# Find via Glob tool
glob: .cursor/skills/seedance2-api/scripts/seedance_api.py
```

> In the following steps, each API call provides both **MCP method** and **Script method**. Choose one based on the Step 0 result.

## Step 1: Understand the User's Idea

Collect the following information (proactively ask if anything is missing):

- **Story concept**: one-sentence summary of the video
- **Duration**: 4–15 seconds
- **Aspect ratio**: 16:9 / 9:16 / 1:1 / 21:9 / 4:3 / 3:4
- **Visual style**: realistic / animation / ink wash / sci-fi / cyberpunk, etc.
- **Assets**: existing images/videos/audio, or need AI generation
- **Function mode**: first & last frame control (`first_last_frames`) or default omni mode (`omni_reference`)

## Step 2: Deep Dive (5 Dimensions)

Guide the user through each dimension for richer detail:

1. **Content** – Who is the subject? What are they doing? Where?
2. **Visuals** – Lighting, color palette, texture, mood
3. **Camera** – Push in / pull out / pan / tilt / track / orbit / crane
4. **Motion** – Subject actions and pacing
5. **Audio** – Music style, sound effects, dialogue

## Step 3: Build Storyboard Structure

Break down shots along the timeline using this formula:

```
[Style] _____ style, _____ seconds, _____ ratio, _____ mood

0-Xs: [Camera movement] + [Visual content] + [Action description]
X-Ys: [Camera movement] + [Visual content] + [Action description]
...

[Audio] _____ music + _____ SFX + _____ dialogue
[References] @image_file_1 _____, @video_file_1 _____
```

See [reference.md](reference.md) for detailed templates and examples.

## Step 4: Generate Reference Images (If Needed)

If the user has no existing assets, use Seedream 4.5 to generate character art, scenes, first/last frames, etc.

### Text-to-Image

<details>
<summary><b>MCP Method</b></summary>

Call `submit_task` tool:
- model_id: `fal-ai/bytedance/seedream/v4.5/text-to-image`
- parameters:
  - prompt: detailed image description (English works best)
  - image_size: choose based on video aspect ratio
  - num_images: number needed (1–6)

</details>

<details>
<summary><b>Script Method</b></summary>

```bash
python .cursor/skills/seedance2-api/scripts/seedance_api.py submit \
  --model "fal-ai/bytedance/seedream/v4.5/text-to-image" \
  --params '{"prompt":"An astronaut in a white spacesuit...","image_size":"landscape_16_9","num_images":1}'
```

</details>

### Image Editing (Modify Existing Images)

<details>
<summary><b>MCP Method</b></summary>

Call `submit_task` tool:
- model_id: `fal-ai/bytedance/seedream/v4.5/edit`
- parameters:
  - prompt: editing instructions (use Figure 1/2/3 to reference images)
  - image_urls: array of input image URLs
  - image_size: output size

</details>

<details>
<summary><b>Script Method</b></summary>

```bash
python .cursor/skills/seedance2-api/scripts/seedance_api.py submit \
  --model "fal-ai/bytedance/seedream/v4.5/edit" \
  --params '{"prompt":"Change the background to a forest","image_urls":["https://..."],"image_size":"landscape_16_9"}'
```

</details>

### Poll Image Results

Images typically complete in 1–2 minutes.

<details>
<summary><b>MCP Method</b></summary>

Call `get_task` tool to check status:
- First query after 30 seconds
- Then every 30 seconds
- Extract image URL when status is `completed`

</details>

<details>
<summary><b>Script Method</b></summary>

**Single query:**
```bash
python .cursor/skills/seedance2-api/scripts/seedance_api.py query \
  --task-id "TASK_ID_HERE"
```

**Auto-poll (recommended for images, interval 10s, timeout 180s):**
```bash
python .cursor/skills/seedance2-api/scripts/seedance_api.py poll \
  --task-id "TASK_ID_HERE" --interval 10 --timeout 180
```

</details>

### image_size Reference

| Aspect Ratio | Recommended image_size | Note |
|--------------|------------------------|------|
| 16:9 | landscape_16_9 | Landscape |
| 9:16 | portrait_16_9 | Portrait |
| 4:3 | landscape_4_3 | Landscape |
| 3:4 | portrait_4_3 | Portrait |
| 1:1 | square_hd | Square |
| 21:9 | landscape_16_9 | Approximate ultrawide |

## Step 5: Compose the Final Prompt

Merge the storyboard structure and reference images into the final prompt:

- Use `@image_file_1`, `@image_file_2`, etc. to reference images in the image_files array
- Use `@video_file_1`, etc. to reference videos in the video_files array
- Use `@audio_file_1`, etc. to reference audio in the audio_files array

**Reference syntax example:**

```
@image_file_1 as character reference, follow @video_file_1 camera movement, with @audio_file_1 as background music
```

**Important:** The Nth URL in `image_files` maps to `@image_file_N`. `video_files` and `audio_files` are independently numbered.

## Step 6: Submit Video Task

**Handle asset URLs:**
- Seedream-generated images: URL already available, use directly
- User-provided web images: use directly
- User-provided local images: upload first to get URL (see upload methods below)

### Upload Local Images

<details>
<summary><b>MCP Method</b></summary>

Call `upload_image` tool: image_url or image_data

</details>

<details>
<summary><b>Script Method</b></summary>

```bash
# Upload from URL
python .cursor/skills/seedance2-api/scripts/seedance_api.py upload \
  --image-url "https://example.com/image.png"

# Upload local file
python .cursor/skills/seedance2-api/scripts/seedance_api.py upload \
  --image-path "/path/to/local/image.png"
```

</details>

### Submit Seedance 2.0 Task (Omni Reference Mode)

<details>
<summary><b>MCP Method</b></summary>

Call `submit_task` tool:
- model_id: `st-ai/super-seed2`
- parameters:
  - prompt: the full prompt from Step 5
  - functionMode: `omni_reference` (default, can be omitted)
  - image_files: reference image URL array (up to 9, order matches @image_file_1/2/3...)
  - video_files: reference video URL array (up to 3, total duration ≤ 15s)
  - audio_files: reference audio URL array (up to 3)
  - ratio: aspect ratio (`16:9` / `9:16` / `1:1` / `21:9` / `4:3` / `3:4`)
  - duration: integer length (`4`–`15`)
  - model: `seedance_2.0_fast` (default, faster) or `seedance_2.0` (standard quality)

</details>

<details>
<summary><b>Script Method</b></summary>

```bash
python .cursor/skills/seedance2-api/scripts/seedance_api.py submit \
  --model "st-ai/super-seed2" \
  --params '{
    "prompt": "Cinematic realistic sci-fi style, 15 seconds, 16:9...",
    "functionMode": "omni_reference",
    "image_files": ["https://img1.png", "https://img2.png"],
    "ratio": "16:9",
    "duration": 15,
    "model": "seedance_2.0_fast"
  }'
```

</details>

### Submit Seedance 2.0 Task (First & Last Frames Mode)

<details>
<summary><b>MCP Method</b></summary>

Call `submit_task` tool:
- model_id: `st-ai/super-seed2`
- parameters:
  - prompt: video description prompt
  - functionMode: `first_last_frames`
  - filePaths: image URL array (0 = text-to-video, 1 = first frame, 2 = first & last frames)
  - ratio: aspect ratio
  - duration: integer length
  - model: `seedance_2.0_fast` or `seedance_2.0`

</details>

<details>
<summary><b>Script Method</b></summary>

```bash
python .cursor/skills/seedance2-api/scripts/seedance_api.py submit \
  --model "st-ai/super-seed2" \
  --params '{
    "prompt": "Camera smoothly transitions from first frame to last frame, fluid motion",
    "functionMode": "first_last_frames",
    "filePaths": ["https://first-frame.png", "https://last-frame.png"],
    "ratio": "16:9",
    "duration": 5,
    "model": "seedance_2.0_fast"
  }'
```

</details>

## Step 7: Poll for Video Results

Video generation takes approximately 10 minutes.

<details>
<summary><b>MCP Method</b></summary>

Polling strategy:
1. After submission, inform the user: "Video is generating, estimated ~10 minutes"
2. First query after **60 seconds** via `get_task`
3. Then every **90 seconds**
4. Report status to the user after each query

</details>

<details>
<summary><b>Script Method</b></summary>

**Recommended: auto-poll (runs in foreground, interval 30s, timeout 600s):**

```bash
python .cursor/skills/seedance2-api/scripts/seedance_api.py poll \
  --task-id "TASK_ID_HERE" --interval 30 --timeout 600
```

Progress is printed to stderr; final JSON result is printed to stdout when complete.

**Manual single query:**

```bash
python .cursor/skills/seedance2-api/scripts/seedance_api.py query \
  --task-id "TASK_ID_HERE"
```

</details>

Status reference:
- `pending` → "Queued..."
- `processing` → "Generating..."
- `completed` → Extract the video URL and present to the user
- `failed` → Report the error; suggest adjusting the prompt and retrying

## Full Workflow Example

User says: "Make a video of an astronaut walking on Mars"

### When MCP Is Available

```
1. Gather info → 15s, 16:9, cinematic sci-fi style, no existing assets

2. Generate astronaut + Mars scene images with Seedream 4.5
   submit_task("fal-ai/bytedance/seedream/v4.5/text-to-image", {...})
   → poll get_task → get image URLs

3. Compose prompt → submit video task
   submit_task("st-ai/super-seed2", {...})

4. Poll get_task, ~10 min later → get video URL
```

### When MCP Is Unavailable (Script Mode)

```
1. Gather info → 15s, 16:9, cinematic sci-fi style

2. Generate reference images:
   python scripts/seedance_api.py submit \
     --model "fal-ai/bytedance/seedream/v4.5/text-to-image" \
     --params '{"prompt":"An astronaut in white spacesuit on Mars...","image_size":"landscape_16_9"}'
   → get task_id

3. Poll for image results:
   python scripts/seedance_api.py poll --task-id "xxx" --interval 10 --timeout 180
   → get image URL

4. Submit video task:
   python scripts/seedance_api.py submit \
     --model "st-ai/super-seed2" \
     --params '{"prompt":"...storyboard prompt...","functionMode":"omni_reference","image_files":["IMAGE_URL"],"ratio":"16:9","duration":15,"model":"seedance_2.0_fast"}'
   → get task_id

5. Poll for video results:
   python scripts/seedance_api.py poll --task-id "xxx" --interval 30 --timeout 600
   → get video URL
```

## Model Parameters Quick Reference

### Seedream 4.5 Text-to-Image

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| prompt | string | Yes | Image description |
| image_size | string | No | auto_2K / auto_4K / square_hd / portrait_4_3 / portrait_16_9 / landscape_4_3 / landscape_16_9 |
| num_images | int | No | 1–6, default 1 |

### Seedream 4.5 Image Editing

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| prompt | string | Yes | Editing instructions, reference images as Figure 1/2/3 |
| image_urls | array | Yes | Input image URL list |
| image_size | string | No | Same as above |
| num_images | int | No | 1–6, default 1 |

### Seedance 2.0 Video (Omni Reference Mode)

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| prompt | string | Yes | Storyboard prompt, use @image_file_N/@video_file_N/@audio_file_N |
| functionMode | string | No | `omni_reference` (default) |
| image_files | array | No | Reference image URL array (up to 9) |
| video_files | array | No | Reference video URL array (up to 3, total ≤ 15s) |
| audio_files | array | No | Reference audio URL array (up to 3) |
| ratio | string | No | 21:9 / 16:9 / 4:3 / 1:1 / 3:4 / 9:16 |
| duration | integer | No | 4–15, default 5 |
| model | string | No | seedance_2.0_fast (default) / seedance_2.0 |

### Seedance 2.0 Video (First & Last Frames Mode)

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| prompt | string | Yes | Video description prompt |
| functionMode | string | Yes | `first_last_frames` |
| filePaths | array | No | Image URL array (0 = text-to-video, 1 = first frame, 2 = first & last) |
| ratio | string | No | 21:9 / 16:9 / 4:3 / 1:1 / 3:4 / 9:16 |
| duration | integer | No | 4–15, default 5 |
| model | string | No | seedance_2.0_fast (default) / seedance_2.0 |

## Tools Quick Reference

### MCP Tools

| Action | Tool | Key Parameters |
|--------|------|----------------|
| Submit task | submit_task | model_id, parameters |
| Query result | get_task | task_id |
| Upload image | upload_image | image_url or image_data |
| Check balance | get_balance | (none) |

### Script Commands (When MCP Is Unavailable)

| Action | Command | Description |
|--------|---------|-------------|
| Submit task | `python scripts/seedance_api.py submit --model MODEL --params '{...}'` | Returns task_id |
| Single query | `python scripts/seedance_api.py query --task-id ID` | Returns current status |
| Auto-poll | `python scripts/seedance_api.py poll --task-id ID --interval N --timeout N` | Blocks until done |
| Check balance | `python scripts/seedance_api.py balance` | Returns account balance |
| Upload image | `python scripts/seedance_api.py upload --image-url URL` or `--image-path PATH` | Returns image URL |

> **Script path note:** The `scripts/seedance_api.py` path above is relative to `.cursor/skills/seedance2-api/`. Use the full path `.cursor/skills/seedance2-api/scripts/seedance_api.py` when executing, or `cd` into the skill directory first.

## Seedance 2.0 Limitations

- Realistic human face uploads are not supported
- Maximum 12 files: images ≤ 9 + videos ≤ 3 + audio ≤ 3
- Total video/audio reference duration ≤ 15 seconds
- Video references consume more credits

## More Resources

See [reference.md](reference.md) for detailed storyboard templates, full examples, and camera movement glossary.

## [Additional Markdown]

### README.md

**English** | **[中文](README_CN.md)**

# Seedance 2.0 API Guide

API integration examples for the Seedance 2.0 all-in-one model. Access ByteDance's next-generation AI video generation model through the [Xskill AI](https://www.xskill.ai/#/v2/models?model=st-ai%2Fsuper-seed2) platform.

## Model Overview

**Model ID:** `st-ai/super-seed2`

Seedance 2.0 is ByteDance's next-generation AI video generation model with the following core capabilities:

- **Multi-modal Mixed Input** — Supports mixed input of images/videos/audio (up to 9 images + 3 videos + 3 audio clips)
- **@ Reference Syntax** — Precisely control each asset's role using `@image_file_1`, `@video_file_1`, `@audio_file_1` (backward compatible with `@图片1`, `@视频1`)
- **Two Function Modes** — Omni Reference (multi-modal mixing) and First/Last Frames (image-to-video)
- **Native Audio-Visual Sync** — Phoneme-level lip sync support (8+ languages)
- **Multi-shot Narrative** — Generate multi-shot coherent narratives from a single prompt
- **Cinema-grade Quality** — Up to 2K resolution output, 4-15 seconds duration, ~60 seconds to generate

## Pricing

| Mode | Price |
|------|-------|
| Base price | 40 credits/completion |
| Fast 5s (text-to-video) | 50 credits |
| Fast 5s (with video input) | 100 credits |
| Standard 5s (with video input) | 200 credits |

> Billed per second: Fast without video 10/sec, with video 20/sec; Standard without video 20/sec, with video 40/sec (4-15 sec)

## Prerequisites

1. Register an account at [Xskill AI](https://www.xskill.ai)
2. Create an API Key on the [API Key page](https://www.xskill.ai/#/v2/api-key)
3. Obtain credits for API calls

## API Reference

### Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v3/tasks/create` | POST | Create a task, returns task_id |
| `/api/v3/tasks/query` | POST | Query task status and results |

**Base URL:** `https://api.xskill.ai`

### Authentication

Add the API Key to the request header:

```
Authorization: Bearer sk-your-api-key
```

### Function Modes

Seedance 2.0 supports two function modes:

| Mode | Description | Asset Parameters |
|------|-------------|-----------------|
| `omni_reference` | **Omni Reference (default)** — Multi-modal mixing with separate image/video/audio arrays | `image_files`, `video_files`, `audio_files` |
| `first_last_frames` | **First/Last Frames** — Text-to-video or image-to-video with first/last frame control | `filePaths` |

### Request Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `model` | string | Yes | Model ID, fixed as `st-ai/super-seed2` |
| `params.model` | string | No | Speed mode: `seedance_2.0_fast` (fast, default) / `seedance_2.0` (standard) |
| `params.prompt` | string | Yes | Prompt text. Supports `@image_file_1`, `@video_file_1`, `@audio_file_1` to reference assets (also compatible with `@图片1`, `@视频1`, `@音频1`) |
| `params.functionMode` | string | No | Function mode: `omni_reference` (default) / `first_last_frames` |
| `params.ratio` | string | No | Aspect ratio: `21:9` / `16:9` / `4:3` / `1:1` / `3:4` / `9:16` |
| `params.duration` | integer | No | Video duration (seconds), 4-15 integer. Default `5` |
| `params.image_files` | array | No | Reference image URL array (omni_reference mode, max 9). Array element N corresponds to `@image_file_N` |
| `params.video_files` | array | No | Reference video URL array (omni_reference mode, max 3, total ≤ 15s). Array element N corresponds to `@video_file_N` |
| `params.audio_files` | array | No | Reference audio URL array (omni_reference mode, max 3). Array element N corresponds to `@audio_file_N` |
| `params.filePaths` | array | No | Image URL array (first_last_frames mode). 0 items: text-to-video; 1 item: first frame; 2 items: first + last frame |

### cURL Example

```bash
# Example 1: Omni Reference mode (image + video)
curl -X POST "https://api.xskill.ai/api/v3/tasks/create" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer sk-your-api-key" \
  -d '{
    "model": "st-ai/super-seed2",
    "params": {
      "model": "seedance_2.0_fast",
      "prompt": "@image_file_1 character performs following @video_file_1 motion and camera style, cinematic lighting",
      "functionMode": "omni_reference",
      "image_files": [
        "https://your-character-image.png"
      ],
      "video_files": [
        "https://your-reference-video.mp4"
      ],
      "ratio": "16:9",
      "duration": 5
    }
  }'

# Example 2: First/Last Frames mode
curl -X POST "https://api.xskill.ai/api/v3/tasks/create" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer sk-your-api-key" \
  -d '{
    "model": "st-ai/super-seed2",
    "params": {
      "model": "seedance_2.0_fast",
      "prompt": "Smooth cinematic transition from first frame to last frame, elegant lighting",
      "functionMode": "first_last_frames",
      "filePaths": [
        "https://your-first-frame.png",
        "https://your-last-frame.png"
      ],
      "ratio": "16:9",
      "duration": 5
    }
  }'

# Query task result (using the returned task_id)
curl -X POST "https://api.xskill.ai/api/v3/tasks/query" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer sk-your-api-key" \
  -d '{"task_id": "your-task-id"}'
```

### Python Example

```python
import requests
import time

url = "https://api.xskill.ai/api/v3/tasks/create"
headers = {
    "Content-Type": "application/json",
    "Authorization": "Bearer sk-your-api-key"
}

# Omni Reference mode: image + video
payload = {
    "model": "st-ai/super-seed2",
    "params": {
        "model": "seedance_2.0_fast",
        "prompt": "@image_file_1 character performs following @video_file_1 motion and camera style, cinematic lighting",
        "functionMode": "omni_reference",
        "image_files": [
            "https://your-character-image.png"
        ],
        "video_files": [
            "https://your-reference-video.mp4"
        ],
        "ratio": "16:9",
        "duration": 5
    }
}

# Create task
response = requests.post(url, json=payload, headers=headers)
result = response.json()
print("Task created:", result)

# Get task_id
task_id = result["data"]["task_id"]

# Poll for task result
query_url = "https://api.xskill.ai/api/v3/tasks/query"
while True:
    query_response = requests.post(query_url, json={"task_id": task_id}, headers=headers)
    query_result = query_response.json()
    status = query_result["data"]["status"]
    print(f"Task status: {status}")

    if status == "completed":
        video_url = query_result["data"]["result"]["output"]["images"][0]
        print(f"Video URL: {video_url}")
        break
    elif status == "failed":
        print("Task failed")
        break

    time.sleep(5)  # Poll every 5 seconds
```

### JavaScript Example

```javascript
const API_KEY = "sk-your-api-key";
const BASE_URL = "https://api.xskill.ai";

// Create task (Omni Reference mode)
async function createTask() {
  const response = await fetch(`${BASE_URL}/api/v3/tasks/create`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "Authorization": `Bearer ${API_KEY}`
    },
    body: JSON.stringify({
      model: "st-ai/super-seed2",
      params: {
        model: "seedance_2.0_fast",
        prompt: "@image_file_1 character performs following @video_file_1 motion and camera style, cinematic lighting",
        functionMode: "omni_reference",
        image_files: [
          "https://your-character-image.png"
        ],
        video_files: [
          "https://your-reference-video.mp4"
        ],
        ratio: "16:9",
        duration: 5
      }
    })
  });

  const result = await response.json();
  console.log("Task created:", result);
  return result.data.task_id;
}

// Query task result
async function queryTask(taskId) {
  const response = await fetch(`${BASE_URL}/api/v3/tasks/query`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "Authorization": `Bearer ${API_KEY}`
    },
    body: JSON.stringify({ task_id: taskId })
  });

  return await response.json();
}

// Main flow: create and poll
async function main() {
  const taskId = await createTask();

  while (true) {
    const result = await queryTask(taskId);
    const status = result.data.status;
    console.log(`Task status: ${status}`);

    if (status === "completed") {
      console.log("Video URL:", result.data.result.output.images[0]);
      break;
    } else if (status === "failed") {
      console.log("Task failed");
      break;
    }

    await new Promise(resolve => setTimeout(resolve, 5000)); // Poll every 5 seconds
  }
}

main();
```

### Response Format

**Task created successfully:**

```json
{
  "code": 200,
  "data": {
    "task_id": "task_xxx",
    "price": 10
  }
}
```

**Task query result:**

```json
{
  "code": 200,
  "data": {
    "status": "completed",
    "result": {
      "output": {
        "images": [
          "https://your-video-output-url.mp4"
        ]
      }
    }
  }
}
```

> **Status values:** `pending` (queued), `processing` (in progress), `completed` (done), `failed` (error)

---

## MCP Integration

Seedance 2.0 supports invocation via MCP (Model Context Protocol) directly in AI editors, without writing API code manually.

### Option 1: One-click Install

Copy and run the command below in your terminal to automatically configure the MCP environment:

**Mac / Linux:**

```bash
curl -fsSL https://api.xskill.ai/install-mcp.sh | bash -s -- YOUR_API_KEY
```

**Windows (PowerShell):**

```powershell
irm https://api.xskill.ai/install-mcp.ps1 | iex
```

### Option 2: Manual Editor Configuration

#### Cursor Configuration

1. Open Cursor Settings (`Cmd/Ctrl + ,`)
2. Search for "MCP" and enable the MCP feature
3. Create a `.cursor/mcp.json` file in the project root
4. Paste the following configuration:

```json
{
  "mcpServers": {
    "xskill-ai": {
      "command": "npx",
      "args": [
        "-y",
        "@anthropic/mcp-client",
        "https://api.xskill.ai/api/v3/mcp-http"
      ],
      "env": {
        "XSKILL_API_KEY": "YOUR_API_KEY"
      }
    }
  }
}
```

#### Claude Desktop Configuration

Add the same MCP server configuration in Claude Desktop settings.

### MCP HTTP Endpoint

To call the MCP HTTP endpoint directly:

```
GET https://api.xskill.ai/api/v3/mcp-http
Authorization: Bearer YOUR_API_KEY
```

### MCP Usage

Once configured, simply chat in the AI editor to use it:

> **User:** Generate a video using st-ai/super-seed2
>
> **Agent:** Sure, I'll call st-ai/super-seed2 to generate the video...

**Tips:**
- MCP automatically identifies model capabilities and calls the corresponding tools
- No need to manually pass parameters — the Agent extracts them intelligently
- Supports multi-turn conversations for iterative refinement

---

## MCP + Cursor Skills: AI-Powered Storyboard Creation

Beyond calling the API directly via MCP, you can install **Cursor Skills** to let the AI Agent automate the entire workflow from idea to finished video — no manual coding or parameters required.

### What are Cursor Skills?

Cursor Skills are reusable AI workflow templates for the Cursor editor. Once installed, the AI Agent automatically recognizes your intent and guides you through a professional storyboarding process:

```
Your Idea → Info Gathering → Storyboard Design → Generate Reference Images → Build Prompt → Submit Video Task → Poll Results → Return Video
```

### Install the Skill

**Option 1: One-command install via skills.sh (recommended)**

Run in your **project root** directory. The skill will be installed to `.cursor/skills/seedance2-api/` automatically:

```bash
npx skills add hexiaochun/seedance2-api
```

The CLI will prompt you to select target agents (Cursor, Claude Code, Windsurf, etc.). Use `--yes` to skip prompts:

```bash
npx skills add hexiaochun/seedance2-api --yes
```

> Browse on skills.sh: [hexiaochun/seedance2-api](https://skills.sh/hexiaochun/seedance2-api/seedance2-api)

**Option 2: One-command install via agentskill.sh**

Type in your Cursor / Claude Code chat:

```
/learn @hexiaochun/seedance2-api
```

> Browse on agentskill.sh: search [seedance2-api](https://agentskill.sh/q/seedance2-api)

**Option 3: Clone the repository**

```bash
# Clone this repo
git clone https://github.com/hexiaochun/seedance2-api.git

# Copy the skill to your project
cp -r seedance2-api/.cursor/skills/seedance2-api/ your-project/.cursor/skills/seedance2-api/
```

**Option 4: Manual setup**

Create a `.cursor/skills/seedance2-api/` directory in your project and copy `SKILL.md`, `reference.md`, and `scripts/` from this repo into it.

> **Prerequisites:** Cursor editor installed, MCP configured (see "MCP Integration" section above) or set `XSKILL_API_KEY` env var for script fallback mode. Xskill AI account with sufficient credits.

### How to Use

Once configured, simply describe your creative idea in natural language within Cursor:

```
User: Create a 15-second sci-fi clip of an astronaut walking on Mars

Agent automatically:
1. Gathers info (duration, aspect ratio, style, available assets)
2. Generates astronaut and Mars landscape reference images with Seedream 4.5
3. Builds professional storyboard prompts (timeline + camera language + sound design)
4. Submits Seedance 2.0 video generation task
5. Polls and returns the generated video
```

### Full Workflow

| Step | Description | Model/Tool |
|------|-------------|------------|
| Info Gathering | Collect duration, aspect ratio, style, assets | Agent conversation |
| Reference Image Generation | Generate character, scene, first/last frame images | Seedream 4.5 (text-to-image / image editing) |
| Storyboard Construction | Write professional shot list with timeline | Built-in storyboard templates |
| Video Generation | Submit final prompt and assets | Seedance 2.0 |
| Result Retrieval | Auto-poll task status | MCP get_task |

### Conversation Example

```
User: Make a 15-second high-end coffee brand commercial

Agent: Sure! Let me confirm a few details:
  - Aspect ratio: 16:9 recommended for landscape ads
  - Do you have existing product photos?
  - Brand name and slogan?

User: 16:9, no existing photos, brand is Lucky Coffee

Agent:
  1. Generating coffee cup close-up and brand scene images with Seedream 4.5...
  2. Images ready. Building storyboard:
     0-3s: Macro close-up, coffee slowly pouring into cup, steam rising
     3-6s: Medium orbit shot, hand holding coffee cup, sunlight on table
     6-10s: Push into coffee beans, a single bean falling from above
     10-12s: Black screen transition
     12-15s: Brand text fades in "Lucky Coffee"
  3. Submitting Seedance 2.0 video task...
  4. Video generating, estimated 10 minutes...
  5. Video complete! [Video URL]
```

### Supported Creative Scenarios

| Scenario | Description | Example |
|----------|-------------|---------|
| Narrative Story | Emotional shorts, micro-films | "A heartwarming story of a man coming home" |
| Product Commercial | Brand promotion, e-commerce video | "15-second coffee brand ad" |
| Character Action | Martial arts, sci-fi, dance | "Wuxia-style sword duel" |
| Scenic Travel | Nature, cityscape, travel vlog | "Sunset beach walk" |
| Video Extension | Continue from an existing video | "Extend this video by 10 seconds" |
| Plot Twist | Modify an existing video's story | "Change the ending to a plot twist" |
| Creative Transition | Multi-scene traversal | "Sci-fi world portal transitions" |
| First/Last Frames | Control start and end frames | "Sunrise to sunset time-lapse" |

> **Tip:** The Skill includes rich storyboard templates (narrative, product, action, scenic, etc.) and a camera movement glossary. The Agent automatically selects the best-fitting template for your needs.

---

## Use Cases

### Case 1: Character Motion Transfer (Omni Reference — Image + Video)

Make the character in an image perform actions following a reference video's motion and camera style.

```json
{
  "model": "st-ai/super-seed2",
  "params": {
    "prompt": "@image_file_1 character performs following @video_file_1 motion and camera style, cinematic lighting",
    "functionMode": "omni_reference",
    "image_files": ["https://your-character-image.png"],
    "video_files": ["https://your-reference-video.mp4"],
    "ratio": "16:9",
    "duration": 5
  }
}
```

### Case 2: Single Image to Video (Omni Reference)

Generate a dynamic video from a single image.

```json
{
  "model": "st-ai/super-seed2",
  "params": {
    "prompt": "@image_file_1 character walks slowly through a forest, sunlight filters through leaves casting dappled shadows, breeze gently moves hair",
    "functionMode": "omni_reference",
    "image_files": ["https://your-character-image.png"],
    "ratio": "9:16",
    "duration": 8
  }
}
```

### Case 3: First/Last Frame Video

Generate a video that transitions from a first frame image to a last frame image.

```json
{
  "model": "st-ai/super-seed2",
  "params": {
    "prompt": "Smooth cinematic transition, elegant camera movement, natural lighting changes",
    "functionMode": "first_last_frames",
    "filePaths": [
      "https://your-first-frame.png",
      "https://your-last-frame.png"
    ],
    "ratio": "16:9",
    "duration": 5
  }
}
```

### Case 4: Audio-driven Lip Sync (Omni Reference — Image + Audio)

```json
{
  "model": "st-ai/super-seed2",
  "params": {
    "prompt": "@image_file_1 character speaks naturally, matching @audio_file_1 content with expressive lip sync",
    "functionMode": "omni_reference",
    "image_files": ["https://your-character-image.png"],
    "audio_files": ["https://your-audio-file.mp3"],
    "ratio": "16:9",
    "duration": 5
  }
}
```

### More Examples

| Scenario | Prompt Example | Function Mode | Input Assets |
|----------|---------------|---------------|--------------|
| Motion transfer | `@image_file_1 character performs following @video_file_1 actions` | omni_reference | image_files + video_files |
| Single image animation | `@image_file_1 character slowly turns head and smiles, breeze moves hair` | omni_reference | image_files |
| Multi-character interaction | `@image_file_1 and @image_file_2 two characters talking face to face` | omni_reference | image_files |
| Audio-driven lip sync | `@image_file_1 character speaks, matching @audio_file_1 content` | omni_reference | image_files + audio_files |
| Scene transition | `Smooth transition from @image_file_1 scene to @image_file_2 scene` | omni_reference | image_files |
| First/last frame | `Cinematic transition from start to end` | first_last_frames | filePaths |
| Text-to-video | `A sunset over the ocean, waves gently crashing` | first_last_frames | (none) |

---

## Links

- [Xskill AI Website](https://www.xskill.ai)
- [Seedance 2.0 Model Page](https://www.xskill.ai/#/v2/models?model=st-ai%2Fsuper-seed2)
- [API Key Management](https://www.xskill.ai/#/v2/api-key)
- [Task List](https://www.xskill.ai/#/v2/tasks)

## License

MIT

### reference.md

# Seedance 2.0 分镜参考手册

## 提示词公式

```
【风格】_____风格，_____秒，_____比例，_____氛围

【时间轴】
0-X秒：[镜头] + [画面] + [动作] + [特效]
X-Y秒：[镜头] + [画面] + [动作] + [特效]
...

【声音】_____配乐 + _____音效 + _____对白

【参考】@image_file_1 _____，@video_file_1 _____
```

---

## 分镜模板

### 模板一：叙事故事类

```
【风格】电影级写实/动画/水墨/科幻风格
【时长】15秒
【画幅】16:9 / 9:16 / 2.35:1电影宽屏

0-3秒：[镜头运动]，[场景建立]，[主体引入]
3-7秒：[镜头运动]，[情节发展]，[动作描述]
7-11秒：[镜头运动]，[高潮/冲突]，[情绪爆发]
11-13秒：[镜头运动]，[转折/过渡]
13-15秒：[镜头运动]，[结尾/落版]

【声音】配乐风格 + 音效 + 对白
【参考】@image_file_1 作为首帧，@video_file_1 参考运镜
```

### 模板二：产品展示类

```
【风格】商业广告/极简/高端/科技感
【时长】10-15秒

0-2秒：开场抓眼球，产品特写或悬念设置
2-5秒：产品全景展示，运镜环绕/推拉
5-8秒：产品细节特写，材质/工艺展示
8-12秒：使用场景，产品在实际环境中的应用
12-15秒：品牌落版，slogan展示

【声音】大气恢宏/轻快时尚/科技感配乐
【参考】@image_file_1 产品外观，@image_file_2 材质参考
```

### 模板三：角色动作类

```
【风格】根据角色设定（武侠/科幻/现代/奇幻）
【时长】15秒

0-3秒：角色亮相，定格或缓慢展示造型
3-6秒：动作起始，准备姿势
6-11秒：核心动作展示（打斗/舞蹈/特技）
11-13秒：动作收尾，pose定格
13-15秒：特效/氛围强化，画面落版

【声音】动作音效 + 氛围配乐
【参考】@image_file_1 角色形象，@video_file_1 动作参考
```

### 模板四：风景旅拍类

```
【风格】电影级纪录片/治愈系/史诗感
【时长】15秒

0-3秒：大景别建立镜头，展示环境全貌
3-6秒：中景推进，引入人物或细节
6-10秒：多角度切换，展示环境不同面貌
10-13秒：特写细节，光影变化
13-15秒：回到大景别或意境落版

【声音】环境音 + 氛围配乐
【参考】@image_file_1-5 场景参考
```

### 模板五：视频延长/续拍

```
将@video_file_1延长X秒（生成长度选择X秒）

延续前视频的风格和主体：
0-X秒：[新内容描述]，与前视频无缝衔接
[继续描述新增内容的时间轴]

【要求】保持角色一致性，动作连贯流畅
```

### 模板六：视频编辑/改剧情

```
基于@video_file_1进行编辑：

【保留】原视频的运镜/部分动作/场景
【修改】[具体修改点1]
【修改】[具体修改点2]
【颠覆】[剧情反转描述]

【要求】保持镜头连贯，只在指定位置修改
```

### 模板七：首尾帧视频

```
【功能模式】first_last_frames
【首帧】@filePaths[0] 描述
【尾帧】@filePaths[1] 描述

镜头从首帧的[描述]缓缓过渡到尾帧的[描述]，
中间过程：[运镜和变化描述]

【声音】配乐风格 + 音效
```

---

## 完整示例

### 示例一：情感叙事类

**场景**：男人下班回家的温情故事

```
电影级写实风格，15秒，2.35:1电影宽屏，温馨家庭氛围

0-3秒：中景跟随镜头，男人疲惫地走在走廊，脚步逐渐变缓，最后停在家门口
3-5秒：脸部特写，男人深呼吸，调整情绪，收起负面情绪，表情变得轻松
5-7秒：特写手部动作，翻找出钥匙，插入门锁，门打开
7-12秒：室内中景，小女儿和宠物狗欢快地跑过来迎接，男人蹲下拥抱他们
12-15秒：近景，男人脸上洋溢着幸福的笑容，室内暖光营造温馨氛围

【声音】轻缓的钢琴配乐，环境音效（脚步声、开门声、孩子的笑声）
【参考】@image_file_1 男人形象，@image_file_2 女儿形象，@image_file_3 宠物狗形象
```

### 示例二：武侠动作类

**场景**：武侠风格双人对打

```
中国水墨武侠风格，15秒，16:9，枫叶飘落的秋季场景

0-2秒：远景，两位侠客对峙，一人持长枪（参考@image_file_1 @image_file_2），一人持双刀（参考@image_file_3 @image_file_4）
2-4秒：快速推近，两人眼神交锋，杀气弥漫
4-9秒：中景快速剪辑，长枪突刺，双刀格挡，武器碰撞火花四溅，模仿@video_file_1的动作节奏
9-12秒：环绕镜头，展示激烈打斗，枫叶被气浪卷起飞舞
12-15秒：定格pose，两人武器相交，画面渐隐

【声音】金属碰撞音效 + 古风激昂配乐
【参考】@image_file_1-4 角色造型，@image_file_5 枫叶林场景，@video_file_1 动作参考
```

### 示例三：产品广告类

**场景**：咖啡品牌广告

```
高端商业广告风格，15秒，16:9，暖色调晨光氛围

0-3秒：微距特写，咖啡液缓缓注入杯中，油脂丰富，蒸汽升腾
3-6秒：中景环绕，手握咖啡杯，阳光透过窗户洒在桌面
6-10秒：推镜头至咖啡豆，一粒咖啡豆从上方飘落，镜头跟随推进
10-12秒：画面黑屏转场
12-15秒：文字渐显，第一行"Lucky Coffee"，第二行"Breakfast"，第三行"AM 7:00-10:00"

【声音】咖啡倒入声 + 轻松的爵士乐
【参考】@image_file_1 咖啡杯，@image_file_2 品牌logo
```

### 示例四：创意转场类

**场景**：科幻世界穿梭

```
赛博朋克科幻风格，15秒，16:9，霓虹光效

0-2秒：首帧@image_file_1，人物戴上虚拟科幻眼镜，特写
2-5秒：极速环绕镜头，从第三人称变成人物主观视角，在AI虚拟眼镜中穿梭
5-8秒：镜头推进至深邃蓝色宇宙（参考@image_file_2），几架飞船穿梭向远方，镜头跟随
8-11秒：飞船急速穿梭到像素世界（参考@image_file_3），低空飞过像素山林，树木生长
11-13秒：视角仰拍，急速穿梭到浅绿色纹理星球（参考@image_file_4）
13-15秒：镜头掠过星球表面，画面定格

【声音】电子音效 + 科幻氛围配乐
【参考】@image_file_1 首帧人物，@image_file_2-4 场景图，@video_file_1 运镜参考
```

### 示例五：一镜到底类

**场景**：追踪镜头穿越多个场景

```
谍战片风格，15秒，2.35:1电影宽屏，紧张氛围

0-3秒：首帧@image_file_1，镜头正面跟拍红衣女特工向前走，全景，路人不断遮挡
3-5秒：镜头跟随到拐角处（参考@image_file_2），固定镜头，女子离开画面
5-8秒：戴面具女孩（参考@image_file_3）在拐角处躲着恶狠狠盯着，镜头往前摇向红衣女子
8-12秒：红衣女子走进豪宅（参考@image_file_4）消失不见
12-15秒：镜头推近豪宅大门，画面定格

【要求】全程不要切镜头，一镜到底，保持紧张节奏
【参考】@image_file_1 首帧，@image_file_2 拐角，@image_file_3 面具女孩，@image_file_4 豪宅
```

### 示例六：视频延长类

**场景**：延长已有视频

```
将@video_file_1延长10秒（生成长度选择10秒）

延续前视频向日葵滑板的治愈风格：
0-3秒：温暖的午后光线，镜头从街角遮阳篷慢慢下移到墙根小雏菊
3-6秒：主人公的红色板鞋入镜，他蹲在街边花摊前，笑着把向日葵拢进怀里
6-8秒：花瓣蹭过白T恤，他转身踏上滑板，花摊老板笑着喊话
8-10秒：他冲老板挥手，开始滑行，金黄花瓣落在滑板板面

【要求】与前视频保持色调一致，动作连贯流畅
【参考】@video_file_1 原视频
```

---

## 镜头运动词汇表

| 中文 | 英文 | 效果 |
|------|------|------|
| 推镜头 | push in / zoom in | 强调主体，营造紧张感 |
| 拉镜头 | pull out / zoom out | 展现场景，营造疏离感 |
| 摇镜头 | pan | 左右/上下展示环境 |
| 移镜头 | dolly / truck | 平行移动，跟随主体 |
| 跟镜头 | follow | 跟随主体移动 |
| 环绕镜头 | orbit / circle | 360度展示主体 |
| 升降镜头 | crane up/down | 从上往下或从下往上 |
| 希区柯克变焦 | dolly zoom | 背景压缩/拉伸效果 |
| 手持晃动 | handheld | 纪实感/紧张感 |
| 一镜到底 | one shot | 不换镜头，连续拍摄 |

---

## 氛围关键词速查

**光影**：逆光、侧光、顶光、伦勃朗光、剪影、轮廓光、体积光、丁达尔效应

**色调**：暖色调、冷色调、高饱和、低饱和、黑白、赛博朋克、复古胶片

**质感**：电影级、纪录片风格、广告质感、MV风格、油画感、水墨感

**情绪**：温馨、紧张、悬疑、欢快、忧伤、史诗、治愈、惊悚

---

## 多模态引用语法

### 全能模式（omni_reference）

图片、视频、音频使用**独立编号**，分别对应各自数组中的顺序：

```
@image_file_1 作为首帧                    → image_files[0]
@image_file_2 作为角色形象参考             → image_files[1]
@image_file_3 作为场景参考                 → image_files[2]
@video_file_1 参考运镜方式                 → video_files[0]
@video_file_2 参考动作节奏                 → video_files[1]
@audio_file_1 用于配乐                    → audio_files[0]
@audio_file_2 用于对白参考                 → audio_files[1]
```

> **兼容旧版语法：** `@图片1` = `@image_file_1`，`@视频1` = `@video_file_1`，`@音频1` = `@audio_file_1`

### 首尾帧模式（first_last_frames）

```
filePaths[0] → 首帧图片
filePaths[1] → 尾帧图片（可选）
```

- 0 张图片：纯文生视频
- 1 张图片：图生视频（首帧）
- 2 张图片：首尾帧视频

---

## 常见场景写法

### 视频延长
```
将@video_file_1延长X秒（生成长度选X秒）
0-X秒：[新内容]，与前视频无缝衔接
```

### 剧情颠覆
```
基于@video_file_1进行编辑：
【保留】原视频的_____
【修改】[具体改动]
```

### 角色替换
```
将@video_file_1中的人物换成@image_file_1
保持@video_file_1的运镜和动作
```

### 音乐卡点
```
参考@video_file_1的节奏
0-2秒：[内容]
2-4秒：音乐重拍，[内容]
```

### 首尾帧过渡
```
【功能模式】first_last_frames
镜头从首帧缓缓过渡到尾帧，[过渡方式描述]
```

---

## Seedream 4.5 画图提示词技巧

生成 Seedance 2.0 参考图时的最佳实践：

1. **使用英文提示词**：Seedream 4.5 对英文理解更好
2. **明确描述细节**：包括人物外貌、服装、姿势、表情、环境
3. **指定画面构图**：如 "full body shot"、"close-up portrait"、"wide angle landscape"
4. **风格一致性**：所有参考图使用相同的风格描述词，确保视频画面统一
5. **匹配视频比例**：image_size 与目标视频的 ratio 保持一致

**角色图提示词模板：**
```
[character description], [clothing], [pose], [expression], [art style], high quality, detailed, [aspect description]
```

**场景图提示词模板：**
```
[environment description], [time of day], [weather/atmosphere], [lighting], [art style], cinematic composition, high quality
```

---

## 优质提示词检查清单

- [ ] 时间轴清晰（0-X秒）
- [ ] 镜头语言明确（推/拉/摇/移）
- [ ] 动作描述具体
- [ ] 多模态引用规范（@image_file_N / @video_file_N / @audio_file_N）
- [ ] 声音设计完整
- [ ] 参考素材标注清楚
- [ ] image_files / video_files / audio_files 数组顺序与 @ 引用对应
- [ ] 选择了正确的功能模式（omni_reference / first_last_frames）


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tony6830377-arch",
  "slug": "seedance2-api",
  "displayName": "Seedance 2.0 API",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771468630190,
    "commit": "https://github.com/openclaw/skills/commit/712cffbd8ea68a44eba8a7e462867aa5543f2eaf"
  },
  "history": []
}
```

### scripts/seedance_api.py

```python
"""
Seedance 分镜 Skill 通用 API 脚本

供 Cursor Agent 在 MCP 不可用时通过 Shell 调用。
API Key 通过环境变量 XSKILL_API_KEY 读取。

用法:
  python seedance_api.py submit  --model MODEL_ID --params '{"prompt":"..."}' 
  python seedance_api.py query   --task-id TASK_ID
  python seedance_api.py poll    --task-id TASK_ID [--interval 5] [--timeout 600]
  python seedance_api.py balance
"""

import argparse
import json
import os
import sys
import time

import requests

BASE_URL = os.environ.get("XSKILL_BASE_URL", "https://api.xskill.ai")
API_KEY = os.environ.get("XSKILL_API_KEY", "")

CREATE_URL = f"{BASE_URL}/api/v3/tasks/create"
QUERY_URL = f"{BASE_URL}/api/v3/tasks/query"
BALANCE_URL = f"{BASE_URL}/api/v3/user/balance"
UPLOAD_URL = f"{BASE_URL}/api/v3/upload/image"


def _headers():
    if not API_KEY:
        print("错误: 环境变量 XSKILL_API_KEY 未设置", file=sys.stderr)
        print("  export XSKILL_API_KEY=sk-your-api-key", file=sys.stderr)
        print("  获取 API Key: https://www.xskill.ai/#/v2/api-keys", file=sys.stderr)
        sys.exit(1)
    return {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}",
    }


# ------------------------------------------------------------------
# submit: 创建任务
# ------------------------------------------------------------------
def cmd_submit(args):
    params = json.loads(args.params)
    payload = {"model": args.model, "params": params}
    resp = requests.post(CREATE_URL, json=payload, headers=_headers(), timeout=30)
    result = resp.json()

    if result.get("code") != 200:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        sys.exit(1)

    task_id = result["data"]["task_id"]
    price = result["data"].get("price", "?")
    print(json.dumps({
        "task_id": task_id,
        "price": price,
        "status": "submitted",
        "raw": result,
    }, ensure_ascii=False, indent=2))


# ------------------------------------------------------------------
# query: 查询任务状态
# ------------------------------------------------------------------
def cmd_query(args):
    resp = requests.post(QUERY_URL, json={"task_id": args.task_id}, headers=_headers(), timeout=30)
    result = resp.json()
    data = result.get("data", {})
    status = data.get("status", "unknown")

    output_urls = []
    if status == "completed":
        output = data.get("result", {}).get("output", {})
        output_urls = output.get("images", []) or output.get("videos", []) or []

    print(json.dumps({
        "task_id": args.task_id,
        "status": status,
        "output_urls": output_urls,
        "error": data.get("error", ""),
        "raw": result,
    }, ensure_ascii=False, indent=2))


# ------------------------------------------------------------------
# poll: 轮询等待任务完成
# ------------------------------------------------------------------
def cmd_poll(args):
    interval = args.interval
    timeout = args.timeout
    elapsed = 0

    print(f"[轮询] task_id={args.task_id}  间隔={interval}s  超时={timeout}s", file=sys.stderr)

    while elapsed < timeout:
        resp = requests.post(QUERY_URL, json={"task_id": args.task_id}, headers=_headers(), timeout=30)
        result = resp.json()
        data = result.get("data", {})
        status = data.get("status", "unknown")
        print(f"[轮询] {elapsed}s - {status}", file=sys.stderr)

        if status == "completed":
            output = data.get("result", {}).get("output", {})
            output_urls = output.get("images", []) or output.get("videos", []) or []
            print(json.dumps({
                "task_id": args.task_id,
                "status": "completed",
                "output_urls": output_urls,
                "raw": result,
            }, ensure_ascii=False, indent=2))
            return

        if status == "failed":
            print(json.dumps({
                "task_id": args.task_id,
                "status": "failed",
                "error": data.get("error", "未知错误"),
                "raw": result,
            }, ensure_ascii=False, indent=2))
            sys.exit(1)

        time.sleep(interval)
        elapsed += interval

    print(json.dumps({
        "task_id": args.task_id,
        "status": "timeout",
        "error": f"等待 {timeout}s 后仍未完成",
    }, ensure_ascii=False, indent=2))
    sys.exit(1)


# ------------------------------------------------------------------
# balance: 查询余额
# ------------------------------------------------------------------
def cmd_balance(args):
    resp = requests.get(BALANCE_URL, headers=_headers(), timeout=30)
    result = resp.json()
    print(json.dumps(result, ensure_ascii=False, indent=2))


# ------------------------------------------------------------------
# upload: 上传图片
# ------------------------------------------------------------------
def cmd_upload(args):
    payload = {}
    if args.image_url:
        payload["image_url"] = args.image_url
    elif args.image_path:
        import base64
        with open(args.image_path, "rb") as f:
            payload["image_data"] = base64.b64encode(f.read()).decode()
    else:
        print("错误: 需要 --image-url 或 --image-path", file=sys.stderr)
        sys.exit(1)

    resp = requests.post(UPLOAD_URL, json=payload, headers=_headers(), timeout=60)
    result = resp.json()
    print(json.dumps(result, ensure_ascii=False, indent=2))


# ------------------------------------------------------------------
# CLI 入口
# ------------------------------------------------------------------
def main():
    parser = argparse.ArgumentParser(description="Seedance Storyboard API CLI")
    sub = parser.add_subparsers(dest="command")

    p_submit = sub.add_parser("submit", help="创建任务")
    p_submit.add_argument("--model", required=True, help="模型 ID")
    p_submit.add_argument("--params", required=True, help="参数 JSON 字符串")

    p_query = sub.add_parser("query", help="查询任务")
    p_query.add_argument("--task-id", required=True, help="任务 ID")

    p_poll = sub.add_parser("poll", help="轮询等待任务完成")
    p_poll.add_argument("--task-id", required=True, help="任务 ID")
    p_poll.add_argument("--interval", type=int, default=5, help="轮询间隔（秒）")
    p_poll.add_argument("--timeout", type=int, default=600, help="超时时间（秒）")

    sub.add_parser("balance", help="查询余额")

    p_upload = sub.add_parser("upload", help="上传图片")
    p_upload.add_argument("--image-url", help="网络图片 URL")
    p_upload.add_argument("--image-path", help="本地图片路径")

    args = parser.parse_args()

    commands = {
        "submit": cmd_submit,
        "query": cmd_query,
        "poll": cmd_poll,
        "balance": cmd_balance,
        "upload": cmd_upload,
    }

    if args.command not in commands:
        parser.print_help()
        sys.exit(1)

    commands[args.command](args)


if __name__ == "__main__":
    main()
```

