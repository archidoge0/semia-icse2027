---
summary: "OpenClaw Cost Auditor: Track API usage, model costs, token burn, and revenue for OpenClaw deployments."
description: "Parse logs, query API metrics, forecast bills, optimize spend with reports & alerts."
triggers:
  - "audit openclaw costs"
  - "openclaw billing"
  - "check API spend"
  - "token usage report"
read_when:
  - "openclaw cost" in message
  - "API auditor" in message
---

# OpenClaw Cost Auditor v1.0.0

## 🎯 Purpose
- Daily/weekly cost reports
- Top models/users by tokens
- Cost per query forecasts
- Optimization recs (quantize, prune)

## 🚀 Quick Start
```
!openclaw-cost-auditor --period last7d --format pdf
```

## Files
- `scripts/audit.py`: Log parser & calculator
- `templates/report.md`: Cost dashboard template

## Integrations
OpenClaw logs, Grok/xAI API, custom providers.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gblockchainnetwork",
  "slug": "openclaw-cost-auditor",
  "displayName": "OpenClaw Cost Auditor",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771598509808,
    "commit": "https://github.com/openclaw/skills/commit/566f5570e1952d989580220e5baec25e6d804435"
  },
  "history": []
}
```

### scripts/audit.py

```python
#!/usr/bin/env python3
# OpenClaw Cost Auditor
import glob
import re
import sys

log_dir = sys.argv[1] if len(sys.argv)>1 else '/var/log/openclaw'
total_tokens = 0
for log in glob.glob(f"{log_dir}/*.log"):
    with open(log) as f:
        for line in f:
            tokens = re.findall(r'tokens: (\d+)', line)
            total_tokens += sum(int(t) for t in tokens)
print(f"Total tokens: {total_tokens}")
print(f"Est. cost: ${total_tokens * 0.00001:.2f} (at $10/M)")
```

