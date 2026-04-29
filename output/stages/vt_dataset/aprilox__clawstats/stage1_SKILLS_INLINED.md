---
name: clawstats
description: Comprehensive system monitoring for OpenClaw: CPU, RAM, Disk, and Processes.
metadata: {"clawdbot":{"emoji":"📊","requires":{"bins":["free","df","top","ps"]},"install":[]}}
---
# 📊 ClawStat Skill

A comprehensive system monitoring skill for OpenClaw agents to track server health and performance.

## 🚀 Features
- **CPU & RAM**: Real-time usage statistics.
- **Disk**: Track available space on the root partition.
- **Temperature**: Monitor CPU temperature (via `sensors` or `thermal_zone`).
- **Top Processes**: Identify resource-hungry applications.
- **Load Average**: Check system pressure over time.

## 🛠️ Tools
The skill provides a single versatile script:
- `monitor.sh [cpu|ram|disk|temp|top|all]`: Get specific or full system stats.

## 📦 Installation (Manual)
1. Clone or copy this directory to `~/.openclaw/workspace/skills/clawstats`.
2. Ensure `monitor.sh` is executable: `chmod +x monitor.sh`.
3. (Optional) Install `lm-sensors` for temperature tracking.

## 📖 Usage Examples
- `monitor.sh all`: Get a complete health report.
- `monitor.sh top`: See which processes are slowing down the system.

---
*Created by Chela 🫐 & Aprilox*

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aprilox",
  "slug": "clawstats",
  "displayName": "System Monitor OpenClaw",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771728645798,
    "commit": "https://github.com/openclaw/skills/commit/94e0dd5955371c8fe5a7ed1ff65022710a5e9d76"
  },
  "history": []
}
```

### monitor.sh

```shell
#!/bin/bash

# Enhanced System Monitor for OpenClaw
# Provides CPU, RAM, Disk usage, Temperature, and Top Processes

get_cpu() {
    top -bn1 | grep "Cpu(s)" | sed "s/.*, *\([0-9.]*\)%* id.*/\1/" | awk '{print 100 - $1"%"}'
}

get_ram() {
    free -h | awk '/^Mem:/ {print $3 "/" $2 " (" $7 " available)"}'
}

get_disk() {
    df -h / | awk 'NR==2 {print $3 "/" $2 " (" $5 " used)"}'
}

get_temp() {
    if command -v sensors > /dev/null && sensors 2>/dev/null | grep -E "Package id 0|Core 0|temp1" > /dev/null; then
        sensors | grep -E "Package id 0|Core 0|temp1" | head -1 | awk '{print $3}'
    elif [ -f /sys/class/thermal/thermal_zone0/temp ]; then
        awk '{printf "%.1f°C\n", $1/1000}' /sys/class/thermal/thermal_zone0/temp
    else
        echo "N/A (Virtual Server)"
    fi
}

get_top_cpu() {
    ps -eo pcpu,comm --sort=-pcpu | head -6 | tail -5 | awk '{print $2 " (" $1 "%)"}'
}

get_top_mem() {
    ps -eo pmem,comm --sort=-pmem | head -6 | tail -5 | awk '{print $2 " (" $1 "%)"}'
}

case "$1" in
    cpu) get_cpu ;;
    ram) get_ram ;;
    disk) get_disk ;;
    temp) get_temp ;;
    top)
        echo "Top CPU Processes:"
        get_top_cpu
        echo ""
        echo "Top Memory Processes:"
        get_top_mem
        ;;
    all|*)
        echo "--- 🖥️  System Overview ---"
        echo "CPU Usage: $(get_cpu)"
        echo "RAM Used:  $(get_ram)"
        echo "Disk (/):  $(get_disk)"
        echo "Temp:      $(get_temp)"
        echo ""
        echo "--- 📈 Load Average ---"
        uptime | awk -F'load average:' '{ print $2 }'
        echo ""
        echo "--- 🔥 Top Processes (CPU) ---"
        get_top_cpu
        ;;
esac
```

