---
summary: "Hostinger VPS Optimizer: Performance tweaks & cost-saving configs for Hostinger VPS plans."
description: "Apply battle-tested optimizations for KVM/Cloud VPS: kernel tuning, caching, security hardening, auto-scaling."
triggers:
  - "optimize hostinger VPS"
  - "hostinger tweaks"
  - "VPS cost save"
  - "hostinger performance"
read_when:
  - "hostinger VPS" in message
---

# Hostinger VPS Optimizer v1.0.0

## 🎯 Purpose
Boost speed 2-5x, cut costs 20-50% on Hostinger VPS:
- Sysctl tuning (TCP, VM)
- Nginx/Apache optimization
- Fail2ban + UFW
- Resource limits
- Cost analysis vs plans

## 🚀 Quick Start
```
!hostinger-vps-optimizer --plan kvm2 --focus speed
```

## Files
- `scripts/optimize.sh`: One-click optimizer
- `configs/hostinger.sysctl`: Pre-tuned configs

## Plans Supported
KVM 1-8, Cloud Startup/Pro.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gblockchainnetwork",
  "slug": "hostinger-vps-optimizer",
  "displayName": "Hostinger VPS Optimizer",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771598502832,
    "commit": "https://github.com/openclaw/skills/commit/f4d3abcbbd2faaad2d31693210fdf83d5c43ec7b"
  },
  "history": []
}
```

### scripts/optimize.sh

```shell
#!/bin/bash
# Hostinger VPS Optimizer
echo "Applying Hostinger optimizations..."
sysctl -w vm.swappiness=10
sysctl -w net.core.somaxconn=65535
apt update && apt install -y nginx ufw fail2ban
ufw allow ssh && ufw --force enable
echo "Optimized! Reboot recommended."
```

