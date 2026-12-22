---
name: Docker Pro Diagnostic
description: Advanced log analysis for Docker containers using signal extraction.
bins: ["python3", "docker"]
---

# Docker Pro Diagnostic

When a user asks "Why is my container failing?" or "Analyze the logs for [container]", follow these steps:

1.  **Run Extraction:** Call `python3 {{skillDir}}/log_processor.py <container_name>`.
2.  **Analyze:** Feed the output (which contains errors and context) into your reasoning engine.
3.  **Report:** Summarize the root cause. If it looks like a code error, suggest a fix. If it looks like a resource error (OOM), suggest increasing Docker memory limits.

## Example Command
`python3 log_processor.py api_gateway_prod`

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mkrdiop",
  "slug": "docker-diag",
  "displayName": "Docker Diag",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769626284425,
    "commit": "https://github.com/clawdbot/skills/commit/895085772acbe6bf8f2155647f3a98dc946c59ea"
  },
  "history": []
}
```

### log_processor.py

```python
import sys
import argparse
import collections

# Keywords to flag as high-signal
ERROR_KEYWORDS = ["ERROR", "EXCEPTION", "FAILED", "CRITICAL", "PANIC", "FATAL", "500"]

def process_logs(container_name, max_lines=1000, context_size=5):
    import subprocess
    
    # 1. Fetch the logs using shell
    try:
        cmd = f"docker logs --tail {max_lines} {container_name}"
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        lines = result.stderr.splitlines() + result.stdout.splitlines() # Docker logs often hit stderr
    except Exception as e:
        return f"Error fetching logs: {str(e)}"

    # 2. Extract Signal
    buffer = collections.deque(maxlen=context_size) # Keeps track of "pre-error" context
    findings = []
    seen_errors = set()

    for line in lines:
        upper_line = line.upper()
        if any(key in upper_line for key in ERROR_KEYWORDS):
            # Only record if we haven't seen this exact error recently (deduplication)
            error_id = line[-50:] # Use last 50 chars as a fuzzy ID
            if error_id not in seen_errors:
                findings.append("--- CONTEXT ---")
                findings.extend(list(buffer))
                findings.append(f"👉 {line}")
                seen_errors.add(error_id)
        buffer.append(line)

    if not findings:
        return "No clear errors found in the last 1000 lines. The container seems healthy."

    return "\n".join(findings[:50]) # Limit to 50 lines total for AI efficiency

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("container")
    args = parser.parse_args()
    print(process_logs(args.container))
```

