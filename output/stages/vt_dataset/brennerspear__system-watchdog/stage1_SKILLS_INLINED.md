---
name: system-watchdog
description: System resource monitoring that detects wasteful or suspicious processes. Outputs structured JSON for any consumer.
---

# System Watchdog

Monitor system resources and flag wasteful or suspicious processes. Works standalone as a bash script — see `openclaw.md` for scheduled cron setup.

## Standalone Usage

Run the check script directly — no OpenClaw required:

```bash
bash check.sh
```

Outputs a JSON object to stdout. Parse it however you like — pipe to `jq`, feed to an agent, integrate into your own monitoring stack.

### Output Format

```json
{
  "suspicious": true,
  "summary": {
    "ram": "12.3/31.2 GB (39%)",
    "swap": "0.5/8.0 GB (6%)",
    "load": "1.2/0.8/0.6",
    "cores": 8,
    "disk": "120/256 GB (45%)"
  },
  "issues": [
    {
      "type": "high_ram",
      "description": "claude (PID 1234) 4650MB RAM",
      "details": { "pid": 1234, "name": "claude", "cpu_pct": 2.1, "mem_mb": 4650, "elapsed": "3d" }
    }
  ],
  "top_processes": [
    { "pid": 1234, "name": "claude", "cpu_pct": 2.1, "mem_mb": 4650, "elapsed": "3d" }
  ]
}
```

- `suspicious: true` → at least one issue exceeded a threshold
- `suspicious: false` → system looks healthy

### Thresholds

| Check | Threshold | Issue Type |
|-------|-----------|------------|
| Process RAM | > 4096 MB | `high_ram` |
| Process CPU | > 50% | `high_cpu` |
| Stale processes | Running > 2 days AND using > 100 MB or > 1% CPU | `stale` |
| Disk usage | > 80% on root mount | `disk` |

### Common Offenders

- `claude` / `codex` — AI coding agents left running for days
- `whisper` / `whisper-server` — speech-to-text servers consuming GPU/RAM
- `python` / `python3` — runaway scripts or leaked processes
- `node` — dev servers or builds that never stopped

## Agent Workflow (for AI agents)

1. Run `check.sh`
2. Parse the JSON output
3. If `suspicious` is `false` → do nothing (no report needed)
4. If `suspicious` is `true` → format a concise report and notify the user

### Suggested Report Format

```
⚠️ System Watchdog Report

📊 System: RAM 12.3/31.2 GB (39%) | Swap 0.5/8.0 GB (6%) | Load 1.2/0.8/0.6
💾 Disk: / 45% (120/256 GB)

🔴 Issues Found:

HIGH RAM — claude (PID 1234)
  CPU: 2.1% | RAM: 4650 MB | Running: 3 days
  → Likely stale, safe to kill

💡 Suggested: kill 1234
```

## Platform Notes

- **macOS only** — `check.sh` uses `sysctl`, `vm_stat`, and macOS `ps` flags. It won't work on Linux without adaptation (replace with `free`, `/proc/meminfo`, etc.).
- **Intermittent jq-style parse error** — the script occasionally fails on first run due to a race in process scanning. Retry once before reporting failure.

## [Additional Markdown]

### OPENCLAW.md

# OpenClaw Integration

Run system-watchdog as a scheduled cron job in [OpenClaw](https://github.com/openclaw/openclaw).

## Setup

Install the cron job from the provided definition:

```bash
openclaw cron add < openclaw-cron.json
```

## Customize Before Installing

Edit `openclaw-cron.json` to match your setup:

- **`schedule.expr`** — cron expression (default: `0 4 * * *` = daily at 4 AM)
- **`schedule.tz`** — your timezone (default: `America/New_York`)
- **`payload.message`** — replace `<SKILL_DIR>` with the actual path to this skill directory
- **Notification channel** — update the task instructions in `payload.message` to specify where reports should be sent (Discord, Telegram, Slack, etc. via the `message` tool)

## What It Does

- Runs `check.sh` on the configured schedule
- If `suspicious: false` → replies `SKIP` (no notification, minimal cost)
- If `suspicious: true` → formats a report and sends it to your configured channel
- Uses Sonnet by default (cheap, reliable for tool calls)

## Example: Change to Every 6 Hours

```json
"schedule": {
  "kind": "cron",
  "expr": "0 */6 * * *",
  "tz": "America/New_York"
}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "brennerspear",
  "slug": "system-watchdog",
  "displayName": "System Watchdog",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771989492206,
    "commit": "https://github.com/openclaw/skills/commit/bdc9e42f76838cddb4b737554b0464200f9ac7fd"
  },
  "history": []
}
```

### check.sh

```shell
#!/usr/bin/env bash
# System Watchdog — check.sh (macOS)
# Delegates to Python for reliable JSON generation.
set -euo pipefail
export PATH="/usr/sbin:/sbin:$PATH"

python3 << 'PYEOF'
import subprocess, json, re

THRESH_RAM_MB = 4096
THRESH_CPU_PCT = 50
THRESH_STALE_DAYS = 2
THRESH_DISK_PCT = 80

SKIP = {"launchd","kernel_task","WindowServer","loginwindow","opendirectoryd",
    "mds_stores","mds","Finder","Dock","SystemUIServer","airportd","bluetoothd",
    "coreduetd","fseventsd","logd","notifyd","powerd","securityd","syslogd",
    "trustd","configd","distnoted","UserEventAgent","tailscaled","sshd","cron",
    "syncthing","coreaudiod","swd","remoted","symptomsd","watchdogd","sandboxd",
    "diskarbitrationd","timed","node","openclaw","bun","openclaw-gatewa",
    "containermanage","runningboardd","rapportd","sharingd","suggestd","nsurlsessiond"}

def parse_elapsed(s):
    """Parse ps etime like '2-03:15:30' or '03:15' to seconds."""
    s = s.strip()
    days = 0
    if '-' in s:
        d, s = s.split('-', 1)
        days = int(d)
    parts = s.split(':')
    parts = [int(p) for p in parts]
    if len(parts) == 3:
        return days*86400 + parts[0]*3600 + parts[1]*60 + parts[2]
    elif len(parts) == 2:
        return days*86400 + parts[0]*60 + parts[1]
    return days*86400 + parts[0]

def human_elapsed(secs):
    if secs >= 86400: return f"{secs//86400}d"
    if secs >= 3600: return f"{secs//3600}h"
    if secs >= 60: return f"{secs//60}m"
    return f"{secs}s"

# System stats
ram_total = int(subprocess.check_output(["sysctl", "-n", "hw.memsize"]).strip())
vm = subprocess.check_output(["vm_stat"]).decode()
page_size = int(re.search(r'(\d+)', vm.split('\n')[0]).group(1))
def vm_val(label):
    m = re.search(rf'{label}:\s+(\d+)', vm)
    return int(m.group(1)) if m else 0
ram_used = (vm_val("Pages active") + vm_val("Pages wired down") + vm_val("Pages occupied by compressor")) * page_size
ram_pct = round(ram_used * 100 / ram_total, 1)

swap = subprocess.check_output(["sysctl", "-n", "vm.swapusage"]).decode()
swap_total = float(re.search(r'total = ([\d.]+)M', swap).group(1)) if 'total' in swap else 0
swap_used = float(re.search(r'used = ([\d.]+)M', swap).group(1)) if 'used' in swap else 0

load = subprocess.check_output(["sysctl", "-n", "vm.loadavg"]).decode().strip().strip('{}').split()
cores = int(subprocess.check_output(["sysctl", "-n", "hw.ncpu"]).strip())

# Disk
df_out = subprocess.check_output(["df", "-g", "/"]).decode().split('\n')[1].split()
disk_total, disk_used = int(df_out[1]), int(df_out[2])
disk_pct = int(df_out[4].rstrip('%'))

# Processes
ps_out = subprocess.check_output(["ps", "axo", "pid=,pcpu=,rss=,etime=,ucomm=", "-r"]).decode()
issues = []
top_procs = []

for i, line in enumerate(ps_out.strip().split('\n')):
    parts = line.split(None, 4)
    if len(parts) < 5: continue
    pid, cpu, rss, elapsed, name = int(parts[0]), float(parts[1]), int(parts[2]), parts[3], parts[4].strip()
    mem_mb = rss // 1024
    try:
        elapsed_secs = parse_elapsed(elapsed)
    except:
        elapsed_secs = 0
    elapsed_h = human_elapsed(elapsed_secs)
    
    proc = {"pid": pid, "name": name, "cpu_pct": cpu, "mem_mb": mem_mb, "elapsed": elapsed_h}
    
    if i < 10:
        top_procs.append(proc)
    
    if name in SKIP or pid < 100:
        continue
    
    if mem_mb > THRESH_RAM_MB:
        issues.append({"type": "high_ram", "description": f"{name} (PID {pid}) {mem_mb}MB RAM", "details": proc})
    if cpu > THRESH_CPU_PCT:
        issues.append({"type": "high_cpu", "description": f"{name} (PID {pid}) {cpu}% CPU", "details": proc})
    if elapsed_secs > THRESH_STALE_DAYS * 86400 and (mem_mb > 100 or cpu > 1):
        issues.append({"type": "stale", "description": f"{name} (PID {pid}) running {elapsed_h}, {mem_mb}MB", "details": proc})

if disk_pct > THRESH_DISK_PCT:
    issues.append({"type": "disk", "description": f"Root disk at {disk_pct}%", "details": {"mount": "/", "used_pct": disk_pct, "used_gb": disk_used, "total_gb": disk_total}})

result = {
    "suspicious": len(issues) > 0,
    "summary": {
        "ram": f"{ram_used/1073741824:.1f}/{ram_total/1073741824:.1f} GB ({ram_pct}%)",
        "swap": f"{swap_used/1024:.1f}/{swap_total/1024:.1f} GB ({swap_used*100/max(swap_total,1):.0f}%)",
        "load": f"{load[0]}/{load[1]}/{load[2]}",
        "cores": cores,
        "disk": f"{disk_used}/{disk_total} GB ({disk_pct}%)",
    },
    "issues": issues,
    "top_processes": top_procs,
}
print(json.dumps(result, indent=2))
PYEOF
```

### openclaw-cron.json

```json
{
  "name": "system-watchdog",
  "description": "Nightly system resource check. Runs check.sh, parses JSON output, and sends a report only when issues are found.",
  "schedule": {
    "kind": "cron",
    "expr": "0 4 * * *",
    "tz": "America/New_York"
  },
  "sessionTarget": "isolated",
  "payload": {
    "kind": "agentTurn",
    "message": "Run the system watchdog check:\n\n1. Run: `bash <SKILL_DIR>/check.sh`\n2. Parse the JSON output.\n3. If `suspicious` is `false` → reply SKIP (nothing to report).\n4. If `suspicious` is `true` → format a concise report and send it to the user using the `message` tool.\n\nReport format:\n```\n⚠️ System Watchdog Report\n\n📊 System: RAM {ram} | Swap {swap} | Load {load}\n💾 Disk: {disk}\n\n🔴 Issues Found:\n\n{issue_type} — {process_name} (PID {pid})\n  CPU: {cpu}% | RAM: {mem_mb} MB | Running: {elapsed}\n  → {recommendation}\n\n💡 Suggested: kill {pids}\n```\n\nIf check.sh fails with a JSON parse error, retry once before reporting failure.",
    "model": "anthropic/claude-sonnet-4-5",
    "timeoutSeconds": 120
  },
  "delivery": {
    "mode": "none"
  }
}
```

