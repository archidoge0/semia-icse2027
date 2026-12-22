---
summary: "VPS Health Auditor: Automated healthchecks for VPS/servers with Ollama-powered reports and recommendations."
description: "Runs comprehensive diagnostics (CPU, RAM, disk, network, services, uptime) via SSH/local exec, analyzes with Ollama LLM for actionable insights."
triggers:
  - "audit my VPS"
  - "check VPS health"
  - "server health report"
  - "VPS auditor"
read_when:
  - "VPS health" in message
  - "server check" in message
---

# VPS Health Auditor v1.0.0

## 🎯 Purpose
Detect issues on Linux VPS/servers early. Checks:
- System resources (CPU, mem, disk usage)
- Network latency/bandwidth
- Key services (SSH, web server, DB)
- Uptime & logs
Generates PDF/HTML report via Ollama.

## 🚀 Quick Start
```
!vps-health-auditor --host example.com --user root --key ~/.ssh/id_rsa
```

## Files
- `scripts/healthcheck.sh`: Multi-platform audit script (Ubuntu/CentOS/Debian)
- `reports/template.md`: Ollama prompt for report gen

## Customization
Edit `scripts/healthcheck.sh` for custom checks. Add Ollama model in triggers.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gblockchainnetwork",
  "slug": "vps-health-auditor",
  "displayName": "VPS Health Auditor",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771598486345,
    "commit": "https://github.com/openclaw/skills/commit/306ef01ef94d4a4426d9d156b63c066c51b1998b"
  },
  "history": []
}
```

### scripts/healthcheck.sh

```shell
#!/bin/bash
# VPS Healthcheck Script
HOST=$1
USER=$2
KEY=$3

ssh -i $KEY -o StrictHostKeyChecking=no $USER@$HOST << EOF
echo "=== CPU ==="
top -bn1 | head -20
echo "=== Memory ==="
free -h
echo "=== Disk ==="
df -h
echo "=== Network ==="
ifconfig || ip addr
echo "=== Uptime ==="
uptime
echo "=== Services ==="
systemctl status ssh nginx mysql --no-pager || service --status-all | head -20
EOF
```

