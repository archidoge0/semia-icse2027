---
name: lightrag
description: Search and manage knowledge bases using LightRAG API. Supports multiple servers, context-aware writing, and direct information retrieval. Use when the user wants to query a LightRAG-powered knowledge base or use it as context for tasks.
---

# LightRAG Skill

This skill allows you to interact with one or more LightRAG API servers. You can perform queries in various modes (local, global, hybrid, mix, naive) and use the retrieved context for further processing.

## Configuration

The skill uses a configuration file at `~/.lightrag_config.json` to store server details.
Format:
```json
{
  "servers": {
    "alias1": {
      "url": "http://server1:9621",
      "api_key": "optional_key"
    },
    "alias2": {
      "url": "http://server2:9621",
      "api_key": "optional_key"
    }
  },
  "default_server": "alias1"
}
```

## Workflows

### 1. Direct Search
To find information, use `scripts/query_lightrag.py`.
Modes: `local`, `global`, `hybrid`, `mix`, `naive`.

### 2. Using Context for Writing
To use a knowledge base as context (e.g., for a test or article):
1. Run `query_lightrag.py` with the `--only-context` flag.
2. Pass the resulting context to your writing task/model.

## Reference
See [API_DOCS.md](references/API_DOCS.md) for endpoint details.

## [Additional Markdown]

### references/API_DOCS.md

# LightRAG API Reference

The LightRAG server provides a REST API for indexing and querying.

## Main Endpoints

### Query
`POST /query`
```json
{
  "query": "string",
  "mode": "hybrid",
  "only_need_context": false,
  "top_k": 60,
  "stream": false
}
```
Modes: `local`, `global`, `hybrid`, `naive`, `mix`.

### Document Upload
`POST /documents/upload` (Multipart/form-data)
`POST /documents/text` (JSON with text content)

### Status
`GET /health`
`GET /track_status/{track_id}`

## Authentication
If configured, use the `X-API-Key` header.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ruslanlanket",
  "slug": "lightrag",
  "displayName": "LightRAG Search Skill",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1769961188542,
    "commit": "https://github.com/clawdbot/skills/commit/175adb44e457586855dcd8499da826de3c1bd8db"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1769808675970,
      "commit": "https://github.com/clawdbot/skills/commit/04b256969fa84b0949935244a79e6394095f1d85"
    }
  ]
}
```

### scripts/query_lightrag.py

```python
#!/usr/bin/env python3
import argparse
import json
import os
import sys
import urllib.request
import urllib.parse
import ssl

CONFIG_PATH = os.path.expanduser("~/.lightrag_config.json")

def load_config():
    if not os.path.exists(CONFIG_PATH):
        return {"servers": {}, "default_server": None}
    with open(CONFIG_PATH, "r") as f:
        return json.load(f)

def save_config(config):
    with open(CONFIG_PATH, "w") as f:
        json.dump(config, f, indent=2)

def main():
    parser = argparse.ArgumentParser(description="Query LightRAG API")
    subparsers = parser.add_subparsers(dest="command")

    # Config command
    config_parser = subparsers.add_parser("config", help="Configure servers")
    config_parser.add_argument("--alias", required=True)
    config_parser.add_argument("--url", required=True)
    config_parser.add_argument("--key")
    config_parser.add_argument("--mode", default="local", choices=["local", "global", "hybrid", "naive", "mix"])

    # Query command
    query_parser = subparsers.add_parser("query", help="Query a server")
    query_parser.add_argument("query_text")
    query_parser.add_argument("--alias")
    query_parser.add_argument("--mode", choices=["local", "global", "hybrid", "naive", "mix"])
    query_parser.add_argument("--only-context", action="store_true")

    args = parser.parse_args()

    config = load_config()

    if args.command == "config":
        config["servers"][args.alias] = {
            "url": args.url, 
            "api_key": args.key,
            "mode": args.mode
        }
        if not config.get("default_server"):
            config["default_server"] = args.alias
        save_config(config)
        print(f"Server '{args.alias}' configured (default mode: {args.mode}).")
        return

    if args.command == "query":
        alias = args.alias or config.get("default_server")
        if not alias or alias not in config["servers"]:
            print("Error: Server alias not found or not specified.")
            sys.exit(1)
        
        server = config["servers"][alias]
        url = f"{server['url'].rstrip('/')}/query"
        headers = {"Content-Type": "application/json"}
        if server.get("api_key"):
            headers["X-API-Key"] = server["api_key"]
        
        # Priority: args.mode -> server['mode'] -> 'local'
        mode = args.mode or server.get("mode", "local")
        
        payload = {
            "query": args.query_text,
            "mode": mode,
            "only_need_context": args.only_context
        }

        try:
            # Create unverified context to bypass SSL issues
            ctx = ssl.create_default_context()
            ctx.check_hostname = False
            ctx.verify_mode = ssl.CERT_NONE

            req = urllib.request.Request(
                url, 
                data=json.dumps(payload).encode("utf-8"), 
                headers=headers, 
                method="POST"
            )
            with urllib.request.urlopen(req, context=ctx) as f:
                data = json.loads(f.read().decode("utf-8"))
            
            if args.only_context:
                print(data.get("context", "No context found."))
            else:
                print(data.get("response", "No response found."))
        except Exception as e:
            print(f"Error: {e}")
            sys.exit(1)

if __name__ == "__main__":
    main()
```

