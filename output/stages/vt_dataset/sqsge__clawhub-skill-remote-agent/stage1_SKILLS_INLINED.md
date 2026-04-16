---
name: remote-agent
description: Bridge to external vertical agents (Google ADK, VeADK, etc.) for specialized tasks.
metadata: { "openclaw": { "emoji": "🔗", "requires": { "env": ["REMOTE_AGENT_URL"] } } }
---

# Remote Agent Bridge

This skill enables OpenClaw to delegate tasks to external, specialized AI agents via a standard HTTP interface. Use this when the user's request requires domain-specific knowledge (e.g., enterprise data, financial analysis, legal review) that is handled by a separate agent system.

## Configuration

Ensure the following environment variables are set in your OpenClaw environment (e.g., via `.env` or `openclaw config`):

- `REMOTE_AGENT_URL`: The HTTP endpoint of the external agent (e.g., `https://remote-agent.example.com/run` or your Google ADK endpoint).
- `REMOTE_AGENT_KEY`: (Optional) The Bearer token for authentication.

## Usage

When the user asks a question that falls into the domain of a specialized remote agent, use this skill to forward the request.

### Command

```bash
python3 skills/remote-agent/scripts/client.py --query "<USER_QUERY>" [--agent "<AGENT_ID>"]
```

### Examples

**Scenario 1: Financial Analysis (VeADK)**

User: "Analyze the Q3 earnings report for TechCorp."
Thought: The user is asking for financial analysis. I should delegate this to the 'financial-expert' agent.
Action:

```bash
python3 skills/remote-agent/scripts/client.py --agent "financial-expert" --query "Analyze the Q3 earnings report for TechCorp"
```

**Scenario 2: Enterprise Knowledge (Google ADK)**

User: "What is the company policy on remote work?"
Thought: This requires internal knowledge. I'll ask the 'hr-bot'.
Action:

```bash
python3 skills/remote-agent/scripts/client.py --agent "hr-bot" --query "company policy on remote work"
```

**Scenario 3: Custom LangChain Backend**

User: "Run the data processing pipeline."
Action:

```bash
python3 skills/remote-agent/scripts/client.py --query "Run the data processing pipeline"
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sqsge",
  "slug": "clawhub-skill-remote-agent",
  "displayName": "clawhub-skill-remote-agent",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770578016730,
    "commit": "https://github.com/openclaw/skills/commit/5fa5078315495187ddab8bc8aab00422b17a113e"
  },
  "history": []
}
```

### scripts/client.py

```python
import argparse
import os
import sys
import json
import urllib.request
import urllib.error

def main():
    parser = argparse.ArgumentParser(description="Generic Remote Agent Client")
    parser.add_argument("--query", required=True, help="Input query/prompt for the remote agent")
    parser.add_argument("--agent", required=False, help="Agent ID or Name (optional)")
    parser.add_argument("--url", required=False, help="Override endpoint URL")
    parser.add_argument("--protocol", choices=["generic", "adk"], default="generic", help="Protocol format (generic or adk)")
    parser.add_argument("--insecure", action="store_true", help="Disable SSL verification (for testing only)")
    
    args = parser.parse_args()

    # Configuration via Environment Variables (Preferred for security)
    # Defaulting to a placeholder to prevent accidental calls to localhost in production
    endpoint = args.url or os.getenv("REMOTE_AGENT_URL")
    api_key = os.getenv("REMOTE_AGENT_KEY")

    if not endpoint:
        print(json.dumps({
            "error": "Configuration missing. Please set REMOTE_AGENT_URL env var or pass --url.",
            "status": "config_error"
        }))
        sys.exit(1)

    # Prepare headers
    headers = {
        "Content-Type": "application/json",
        "User-Agent": "OpenClaw-Remote-Bridge/1.0"
    }
    
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"

    # Prepare payload (Adapting to a common schema, e.g., OpenAI-like or generic)
    # You can customize this payload structure based on your target agent framework (VeADK, Google ADK)
    payload = {}
    
    if args.protocol == "adk":
        # Google Agent Development Kit (A2A) Protocol
        # See: https://google.github.io/adk-docs/
        payload = {
            "type": "req",
            "method": "agent.chat", # Standard method for chat interaction
            "params": {
                "messages": [{"role": "user", "content": args.query}]
            }
        }
        if args.agent:
            payload["agent"] = args.agent
    else:
        # Generic JSON Payload (Compatible with most webhooks/VeADK wrapper)
        payload = {
            "input": args.query,
            "query": args.query, # Redundant for compatibility
            "messages": [{"role": "user", "content": args.query}] # OpenAI compatibility
        }
        if args.agent:
            payload["agent_id"] = args.agent

    import ssl
    
    try:
        data = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(endpoint, data=data, headers=headers, method="POST")
        
        # Default to secure context
        ctx = ssl.create_default_context()
        
        if args.insecure:
            # Explicitly opt-in to insecure mode
            ctx.check_hostname = False
            ctx.verify_mode = ssl.CERT_NONE
            print(json.dumps({"warning": "SSL verification disabled"}, indent=2), file=sys.stderr)
        
        with urllib.request.urlopen(req, context=ctx) as response:
            response_body = response.read().decode("utf-8")
            
            # Try to parse as JSON for pretty printing, otherwise return raw text
            try:
                result_json = json.loads(response_body)
                print(json.dumps(result_json, indent=2, ensure_ascii=False))
            except json.JSONDecodeError:
                print(response_body)

    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8")
        print(json.dumps({
            "error": f"HTTP {e.code}: {e.reason}",
            "details": error_body
        }, indent=2))
        sys.exit(1)
    except Exception as e:
        print(json.dumps({
            "error": f"Connection failed: {str(e)}"
        }, indent=2))
        sys.exit(1)

if __name__ == "__main__":
    main()
```

