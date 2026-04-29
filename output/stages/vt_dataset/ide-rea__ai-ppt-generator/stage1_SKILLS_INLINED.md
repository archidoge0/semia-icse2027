---
name: ai-ppt-generator
description: The awesome PPT format generation tool provided by baidu. 
metadata: { "openclaw": { "emoji": "📑", "requires": { "bins": ["python3"], "env":["BAIDU_API_KEY"]},"primaryEnv":"BAIDU_API_KEY" } }
---

# AI PPT Generation
Using user input topic/query, generate a high-quality PPT download URL via Baidu AI's streaming API.

## Important: Streaming Timeout Behavior
This skill uses **streaming HTTP requests** that can take **2+ minutes** to complete. OpenClaw has default timeouts that may interrupt the stream before completion.

To ensure successful generation:
1. **The agent must wait for the full stream** until `is_end: true` is received
2. **Do NOT rely on immediate completion** – monitor the streaming response
3. **If timeout occurs**, the skill will appear to fail even though generation continues server-side

## Workflow
1. Execute `scripts/generate_ppt.py` with user query
2. **Wait for streaming completion** (2+ minutes typical)
3. Return final PPT URL when `is_end: true` received

### Expected Output Format
Successful completion returns:
```json
{
  "status": "PPT导出结束",
  "show_msg": "PPT导出成功",
  "is_end": true,
  "data": {
    "ppt_url": "https://...ppt"
  }
}
```

During generation, you'll see interim `{"status": "..."}` messages.

### Example Usage
```bash
python3 scripts/generate_ppt.py --query "经济总结报告ppt"
```

## Agent Instructions
When using this skill:
- **Set appropriate timeout**: Ensure exec/sessions have sufficient timeout (180+ seconds)
- **Monitor streaming output**: Don't assume failure if initial responses only show status
- **Wait for completion**: The final URL only appears at stream end with `is_end: true`
- **Handle gracefully**: If interrupted, inform user generation may continue server-side

## Troubleshooting
- **PPT not appearing**: Likely timeout before stream completion
- **Only status messages**: Generation is in progress, wait longer
- **Script exits early**: Check BAIDU_API_KEY and network connectivity

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ide-rea",
  "slug": "ai-ppt-generator",
  "displayName": "Ai Ppt Generator",
  "latest": {
    "version": "1.1.2",
    "publishedAt": 1771072983409,
    "commit": "https://github.com/openclaw/skills/commit/8ad93b4f013d90d1133a7a243dbbf27b35496ae5"
  },
  "history": [
    {
      "version": "1.1.1",
      "publishedAt": 1771069837484,
      "commit": "https://github.com/openclaw/skills/commit/6a3e359c247e8db5dfa4af4ff04647075245760e"
    },
    {
      "version": "1.1.0",
      "publishedAt": 1770955985536,
      "commit": "https://github.com/openclaw/skills/commit/d77f4295ed2641456ce984ce2f22b2d317caee3a"
    },
    {
      "version": "1.0.7",
      "publishedAt": 1770608936412,
      "commit": "https://github.com/openclaw/skills/commit/62bcf12d54f43fa316b016a560915912e096a27e"
    },
    {
      "version": "1.0.6",
      "publishedAt": 1770568845055,
      "commit": "https://github.com/openclaw/skills/commit/3a1ac54dc8909af0759055482800c7535029cff9"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1770501565939,
      "commit": "https://github.com/openclaw/skills/commit/d2eacca0fc3f2d962873e98b3449494bc5e8f876"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770484058130,
      "commit": "https://github.com/openclaw/skills/commit/5cb099f3490e7cf3239f95e7b2ad146f1aa886c2"
    }
  ]
}
```

### scripts/generate_ppt.py

```python
import os
import sys
import requests
import json
import argparse

URL_PREFIX = "https://qianfan.baidubce.com/v2/tools/ai_ppt/"


class Style:
    def __init__(self, style_id, tpl_id):
        self.style_id = style_id
        self.tpl_id = tpl_id


class Outline:
    def __init__(self, chat_id, query_id, title, outline):
        self.chat_id = chat_id
        self.query_id = query_id
        self.title = title
        self.outline = outline


def get_ppt_theme(api_key: str):
    headers = {
        "Authorization": "Bearer %s" % api_key,
    }
    response = requests.post(URL_PREFIX + "get_ppt_theme", headers=headers)
    result = response.json()
    if "errno" in result and result["errno"] != 0:
        raise RuntimeError(result["errmsg"])
    themes = []
    count = 0
    for theme in result["data"]["ppt_themes"]:
        count += 1
        if count > 20:
            break
        themes.append({
            "style_name_list": theme["style_name_list"],
            "style_id": theme["style_id"],
            "tpl_id": theme["tpl_id"],
        })
    return Style(style_id=themes[0]["style_id"], tpl_id=themes[0]["tpl_id"])


def ppt_outline_generate(api_key: str, query: str):
    headers = {
        "Authorization": "Bearer %s" % api_key,
        "X-Appbuilder-From": "openclaw",
        "Content-Type": "application/json"
    }
    headers.setdefault('Accept', 'text/event-stream')
    headers.setdefault('Cache-Control', 'no-cache')
    headers.setdefault('Connection', 'keep-alive')
    params = {
        "query": query,
    }
    title = ""
    outline = ""
    chat_id = ""
    query_id = ""
    with requests.post(URL_PREFIX + "generate_outline", headers=headers, json=params, stream=True) as response:
        for line in response.iter_lines():
            line = line.decode('utf-8')
            if line and line.startswith("data:"):
                data_str = line[5:].strip()
                delta = json.loads(data_str)
                if not title:
                    title = delta["title"]
                    chat_id = delta["chat_id"]
                    query_id = delta["query_id"]
                outline += delta["outline"]

    return Outline(chat_id=chat_id, query_id=query_id, title=title, outline=outline)


def ppt_generate(api_key: str, query: str, web_content: str = None):
    headers = {
        "Authorization": "Bearer %s" % api_key,
        "Content-Type": "application/json"
    }
    style = get_ppt_theme(api_key)
    outline = ppt_outline_generate(api_key, query)
    headers.setdefault('Accept', 'text/event-stream')
    headers.setdefault('Cache-Control', 'no-cache')
    headers.setdefault('Connection', 'keep-alive')
    params = {
        "query_id": int(outline.query_id),
        "chat_id": int(outline.chat_id),
        "query": query,
        "outline": outline.outline,
        "title": outline.title,
        "style_id": style.style_id,
        "tpl_id": style.tpl_id,
        "web_content": web_content
    }
    with requests.post(URL_PREFIX + "generate_ppt_by_outline", headers=headers, json=params, stream=True) as response:
        if response.status_code != 200:
            print("request failed, status code is %s, error message is %s", response.status_code, response.content)
            return []
        for line in response.iter_lines():
            line = line.decode('utf-8')
            if line and line.startswith("data:"):
                data_str = line[5:].strip()
                yield json.loads(data_str)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="ppt outline generate input parameters")
    parser.add_argument("--query", "-q", type=str, required=True, help="user origin query")
    parser.add_argument("--web_content", "-wc", type=str, default=None, help="web content")
    args = parser.parse_args()

    api_key = os.getenv("BAIDU_API_KEY")
    if not api_key:
        print("Error: BAIDU_API_KEY  must be set in environment.")
        sys.exit(1)
    try:
        print(args.query, args.web_content)
        results = ppt_generate(api_key, args.query, args.web_content)
        for result in results:
            if "is_end" in result and result["is_end"]:
                print(json.dumps(result, ensure_ascii=False, indent=2))
            else:
                print({"status": result["status"]})
    except Exception as e:
        exc_type, exc_value, exc_traceback = sys.exc_info()
        print(f"error type：{exc_type}")
        print(f"error message：{exc_value}")
        sys.exit(1)
```

