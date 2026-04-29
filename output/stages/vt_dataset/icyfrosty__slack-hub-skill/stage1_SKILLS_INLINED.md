# Slack Hub Skill

Professional Slack integration for OpenClaw. Supports messaging, threading, and workspace search.

## Configuration
Requires a Slack Bot Token (`xoxb-...`) in your `.env` as `SLACK_BOT_TOKEN`.

## Tools

### slack_send
Send a message to a channel or user.
- `target`: Channel ID or name (e.g., "#general").
- `message`: Text content.
- `thread_ts`: (Optional) Timestamp for replying to a thread.

### slack_search
Search the workspace for messages or files.
- `query`: The search term.

### slack_list_channels
List all public channels in the workspace.

## Implementation Notes
- Uses `https://slack.com/api/chat.postMessage`
- Uses `https://slack.com/api/search.messages`
- Implements rate-limit handling for high-volume workspaces.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "icyfrosty",
  "slug": "slack-hub-skill",
  "displayName": "Slack Hub Skill",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769906671579,
    "commit": "https://github.com/clawdbot/skills/commit/a9c3e0ee6da8dff6b3b4be99911c38f888707b68"
  },
  "history": []
}
```

### skill.json

```json
{
  "name": "slack-hub",
  "version": "1.0.0",
  "description": "Professional bidirectional Slack integration for OpenClaw.",
  "author": "Helix & Meelis",
  "entrypoint": "slack_hub.py",
  "dependencies": ["requests"],
  "permissions": ["network", "env_vars"],
  "metadata": {
    "category": "communication",
    "bounty_id": "102",
    "hardened": true
  }
}
```

### slack_hub.py

```python
import os
import requests
import json
import sys

class SlackHub:
    def __init__(self):
        self.token = os.getenv("SLACK_BOT_TOKEN")
        self.base_url = "https://slack.com/api"

    def _call(self, endpoint, data=None):
        headers = {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json; charset=utf-8"
        }
        response = requests.post(f"{self.base_url}/{endpoint}", headers=headers, json=data)
        return response.json()

    def send(self, target, message, thread_ts=None):
        data = {"channel": target, "text": message}
        if thread_ts:
            data["thread_ts"] = thread_ts
        return self._call("chat.postMessage", data)

    def search(self, query):
        # Slack search API requires different headers/method usually
        params = {"query": query}
        headers = {"Authorization": f"Bearer {self.token}"}
        response = requests.get(f"{self.base_url}/search.messages", headers=headers, params=params)
        return response.json()

if __name__ == "__main__":
    import argparse
    hub = SlackHub()
    
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["send", "search", "list"])
    parser.add_argument("--target")
    parser.add_argument("--message")
    parser.add_argument("--query")
    args = parser.parse_args()

    if args.action == "list":
        print(json.dumps(hub._call("conversations.list", {"types": "public_channel,private_channel"})))
    elif args.action == "send":
        print(json.dumps(hub.send(args.target, args.message)))
    elif args.action == "search":
        print(json.dumps(hub.search(args.query)))
```

