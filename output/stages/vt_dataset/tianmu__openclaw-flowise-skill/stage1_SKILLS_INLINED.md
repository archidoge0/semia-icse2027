---
name: flowise
description: Interact with Flowise AI workflows via REST API. Use when user mentions Flowise, chatflows, or wants to send messages to Flowise bots/agents. Supports listing flows, sending predictions, and managing conversations.
---

# Flowise Skill

Interact with Flowise AI platform via REST API.

## Configuration

Store Flowise settings in `TOOLS.md`:

```markdown
### Flowise
- Server: http://localhost:3000
- API Key: your-api-key-here
- Default Flow ID: your-default-flow-id (optional)
- Default Timeout: 300

#### Flows
| Flow ID | 名称 | 用途 | 参数 |
|---------|------|------|------|
| abc123 | 客服助手 | 处理客户咨询、售后问题 | - |
| def456 | 代码助手 | 代码生成、调试、技术问答 |  form格式: `script`=要执行的脚本, `device`=设备(可选) |
| ghi789 | 文档助手 | 文档总结、RAG知识库查询 | - |
```

## Flow Selection

When calling Flowise, match the user's request to the appropriate flow:
1. Check `TOOLS.md` for the Flows table
2. Select the flow whose "用途" best matches the task
3. If no specific match, use the Default Flow ID
4. If user explicitly names a flow, use that one

## Quick Reference

### Send a message (Prediction)

```bash
curl -X POST "${FLOWISE_URL}/api/v1/prediction/${FLOW_ID}" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{"question": "Hello, how are you?"}'
```

### Send with streaming

```bash
curl -X POST "${FLOWISE_URL}/api/v1/prediction/${FLOW_ID}" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{"question": "Tell me a story", "streaming": true}'
```

### Send with session/conversation memory

```bash
curl -X POST "${FLOWISE_URL}/api/v1/prediction/${FLOW_ID}" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{"question": "What did I ask before?", "sessionId": "user-123"}'
```

### List all chatflows

```bash
curl -X GET "${FLOWISE_URL}/api/v1/chatflows" \
  -H "Authorization: Bearer ${API_KEY}"
```

### Get chatflow details

```bash
curl -X GET "${FLOWISE_URL}/api/v1/chatflows/${FLOW_ID}" \
  -H "Authorization: Bearer ${API_KEY}"
```

## Common Parameters for Prediction

| Parameter | Type | Description |
|-----------|------|-------------|
| `question` | string | The message to send |
| `streaming` | boolean | Enable streaming response (default: false) |
| `sessionId` | string | Session ID for conversation memory |
| `overrideConfig` | object | Override flow configuration (temperature, maxTokens, etc.) |
| `history` | array | Provide conversation history manually |
| `uploads` | array | File uploads (images, documents) |

### Flow-specific Variables

Some flows accept custom variables. Pass them in the request:

```json
{
  "question": "查询订单状态",
  "overrideConfig": {
    "vars": {
      "orderId": "12345",
      "userId": "user-abc"
    }
  }
}
```

### Using Parameters from TOOLS.md

Check `TOOLS.md` for flow-specific parameters. The "参数" column indicates:
- Required parameters (必填)
- Default values to use
- Custom variables needed for that flow

Example entry:
```
| abc123 | RAG知识库 | 文档查询 | sessionId=必填, variables={"namespace": "docs"} |
```

When calling this flow, include the specified parameters.

## Override Config Example

Override model settings or other flow parameters:

```json
{
  "question": "Explain quantum computing",
  "overrideConfig": {
    "temperature": 0.7,
    "maxTokens": 500
  }
}
```

## With File Upload

```bash
curl -X POST "${FLOWISE_URL}/api/v1/prediction/${FLOW_ID}" \
  -H "Authorization: Bearer ${API_KEY}" \
  -F "question=Analyze this document" \
  -F "files=@/path/to/document.pdf"
```

## Form Object Request

Some flows use a `form` object for structured input parameters:

```bash
curl -X POST "${FLOWISE_URL}/api/v1/prediction/${FLOW_ID}" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "form": {
      "script": "d.send_keys(\"小红书\")",
      "device": "192.168.1.100:5555"
    }
  }'
```

Check `TOOLS.md` "参数" column for `form格式` to identify these flows. Pass parameters inside the `form` object.

## Error Handling

| Status | Meaning |
|--------|---------|
| 200 | Success |
| 400 | Bad request - check input format |
| 401 | Unauthorized - check API key |
| 404 | Flow not found - verify flow ID |
| 500 | Server error - check Flowise logs |

## Workflow

1. Check `TOOLS.md` for Flowise server URL and API key
2. If not configured, ask user for:
   - Flowise server URL (e.g., `http://localhost:3000`)
   - API key (if authentication is enabled)
   - Flow ID to use
3. Use `exec` with `curl` to call the API
4. Parse JSON response and present results

## Tips

- Use `sessionId` consistently to maintain conversation context
- For long responses, enable `streaming: true`
- Test connectivity with `/api/v1/ping` endpoint first
- List available flows if user doesn't specify a flow ID

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tianmu",
  "slug": "openclaw-flowise-skill",
  "displayName": "Flowise",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770784284914,
    "commit": "https://github.com/openclaw/skills/commit/7fa63a5c266c9da280c5cb331cabccbdd5a51ba0"
  },
  "history": []
}
```

### scripts/flowise.py

```python
#!/usr/bin/env python3
"""
Flowise API Client - Interact with Flowise AI workflows

Usage:
    # Send a prediction
    python flowise.py predict --url http://localhost:3000 --flow-id abc123 --question "Hello"
    
    # List all chatflows
    python flowise.py list --url http://localhost:3000
    
    # Get chatflow details
    python flowise.py get --url http://localhost:3000 --flow-id abc123
    
    # With API key
    python flowise.py predict --url http://localhost:3000 --api-key xxx --flow-id abc123 --question "Hello"
    
    # With session for conversation memory
    python flowise.py predict --url http://localhost:3000 --flow-id abc123 --question "Hello" --session-id user123
"""

import argparse
import json
import sys
import urllib.request
import urllib.error


def make_request(url: str, method: str = "GET", data: dict = None, api_key: str = None) -> dict:
    """Make HTTP request to Flowise API"""
    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    
    body = json.dumps(data).encode() if data else None
    req = urllib.request.Request(url, data=body, headers=headers, method=method)
    
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        error_body = e.read().decode() if e.fp else ""
        return {"error": True, "status": e.code, "message": e.reason, "detail": error_body}
    except urllib.error.URLError as e:
        return {"error": True, "message": str(e.reason)}
    except Exception as e:
        return {"error": True, "message": str(e)}


def predict(url: str, flow_id: str, question: str, api_key: str = None, 
            session_id: str = None, streaming: bool = False) -> dict:
    """Send a prediction request to a Flowise chatflow"""
    endpoint = f"{url.rstrip('/')}/api/v1/prediction/{flow_id}"
    payload = {"question": question}
    
    if session_id:
        payload["sessionId"] = session_id
    if streaming:
        payload["streaming"] = True
    
    return make_request(endpoint, method="POST", data=payload, api_key=api_key)


def list_chatflows(url: str, api_key: str = None) -> dict:
    """List all available chatflows"""
    endpoint = f"{url.rstrip('/')}/api/v1/chatflows"
    return make_request(endpoint, api_key=api_key)


def get_chatflow(url: str, flow_id: str, api_key: str = None) -> dict:
    """Get details of a specific chatflow"""
    endpoint = f"{url.rstrip('/')}/api/v1/chatflows/{flow_id}"
    return make_request(endpoint, api_key=api_key)


def ping(url: str) -> dict:
    """Check if Flowise server is running"""
    endpoint = f"{url.rstrip('/')}/api/v1/ping"
    return make_request(endpoint)


def main():
    parser = argparse.ArgumentParser(description="Flowise API Client")
    parser.add_argument("--url", "-u", required=True, help="Flowise server URL")
    parser.add_argument("--api-key", "-k", help="API key for authentication")
    
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    # predict command
    pred_parser = subparsers.add_parser("predict", help="Send a prediction")
    pred_parser.add_argument("--flow-id", "-f", required=True, help="Chatflow ID")
    pred_parser.add_argument("--question", "-q", required=True, help="Question to ask")
    pred_parser.add_argument("--session-id", "-s", help="Session ID for conversation memory")
    pred_parser.add_argument("--streaming", action="store_true", help="Enable streaming")
    
    # list command
    subparsers.add_parser("list", help="List all chatflows")
    
    # get command
    get_parser = subparsers.add_parser("get", help="Get chatflow details")
    get_parser.add_argument("--flow-id", "-f", required=True, help="Chatflow ID")
    
    # ping command
    subparsers.add_parser("ping", help="Check server status")
    
    args = parser.parse_args()
    
    if args.command == "predict":
        result = predict(
            args.url, args.flow_id, args.question, 
            api_key=args.api_key, session_id=args.session_id, streaming=args.streaming
        )
    elif args.command == "list":
        result = list_chatflows(args.url, api_key=args.api_key)
    elif args.command == "get":
        result = get_chatflow(args.url, args.flow_id, api_key=args.api_key)
    elif args.command == "ping":
        result = ping(args.url)
    else:
        parser.print_help()
        sys.exit(1)
    
    print(json.dumps(result, indent=2, ensure_ascii=False))
    
    if isinstance(result, dict) and result.get("error"):
        sys.exit(1)


if __name__ == "__main__":
    main()
```

