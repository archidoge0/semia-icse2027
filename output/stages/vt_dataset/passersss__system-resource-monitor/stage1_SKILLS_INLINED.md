---
name: system_resource_monitor
description: A clean, reliable system resource monitor for CPU load, RAM, Swap, and Disk usage. Optimized for OpenClaw.
version: 1.0.0
author: Yennefer & Geralt
---

# System Resource Monitor

A specialized skill designed to provide concise, real-time server health reports. Unlike bloated alternatives, it uses native system calls for maximum reliability and speed.

## Features
- **CPU Load**: Displays 1, 5, and 15-minute averages.
- **Memory**: Tracks both physical RAM and Swap usage.
- **Disk**: Monitors root partition capacity and percentage.
- **Uptime**: Shows how long your "horse" has been running.

## Usage
Simply ask the agent for "system status", "resource usage", or "server health".
The skill executes the local `./scripts/monitor.sh` script.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "passersss",
  "slug": "system-resource-monitor",
  "displayName": "System Resource Monitor",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770880998112,
    "commit": "https://github.com/openclaw/skills/commit/c23c9a98e736bc2de257860f6e15a2ca4a104210"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "system-resource-monitor",
  "version": "1.0.0",
  "description": "A clean, reliable system resource monitor for CPU load, RAM, Swap, and Disk usage.",
  "main": "SKILL.md",
  "author": "Yennefer & Geralt"
}
```

### scripts/monitor.sh

```shell
#!/bin/bash
# System Resource Monitor Script v1.0.0

# Colors for better readability if supported
printf "\n\033[1;34m--- System Resource Report ---\033[0m\n"

# Uptime
UPTIME=$(uptime -p)
printf "\033[1;32mUptime:\033[0m %s\n" "$UPTIME"

# Load Average
LOAD=$(uptime | awk -F'load average:' '{ print $2 }' | sed 's/^ //')
printf "\033[1;32mSystem Load:\033[0m %s\n" "$LOAD"

# RAM & Swap
MEM=$(free -h | awk '/^Mem:/ {print $3 " / " $2}')
SWAP=$(free -h | awk '/^Swap:/ {print $3 " / " $2}')
printf "\033[1;32mMemory Usage:\033[0m %s\n" "$MEM"
printf "\033[1;32mSwap Usage:\033[0m   %s\n" "$SWAP"

# Disk Usage
DISK=$(df -h / | awk 'NR==2 {print $3 " / " $2 " (" $5 ")"}')
printf "\033[1;32mDisk Usage:\033[0m   %s\n" "$DISK"

printf "\033[1;34m------------------------------\033[0m\n\n"
```

