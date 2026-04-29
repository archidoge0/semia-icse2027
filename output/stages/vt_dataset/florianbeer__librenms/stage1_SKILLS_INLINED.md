# LibreNMS Skill

Monitor network infrastructure via LibreNMS REST API. Read-only monitoring skill for device status, health sensors, port statistics, and alerts.

## Configuration

Create `~/.openclaw/credentials/librenms/config.json`:
```json
{
  "url": "https://librenms.example.com",
  "api_token": "your-api-token-here"
}
```

Or set environment variables:
- `LIBRENMS_URL` — Base URL of your LibreNMS instance
- `LIBRENMS_TOKEN` — API authentication token

## Commands

### Quick Overview
```bash
librenms summary
```
Dashboard view showing total devices, how many are up/down, and active alert count. Use this first to get a quick status overview.

### Device Management
```bash
librenms devices           # List all devices with status, IP, OS, uptime
librenms down             # Show ONLY devices that are down (critical for alerting)
librenms device <hostname> # Detailed info: hardware, serial, location, OS version
```

### Health Monitoring
```bash
librenms health <hostname> # Temperature, CPU, memory, disk usage sensors
librenms ports <hostname>  # Network interfaces with traffic stats
```

### Alerts
```bash
librenms alerts           # Show active/unresolved alerts with severity and timestamps
```

## Usage Patterns

**Daily health check:**
```bash
librenms summary && librenms down && librenms alerts
```

**Investigate specific device:**
```bash
librenms device switch-core-01
librenms health switch-core-01
librenms ports switch-core-01
```

**Quick down-device triage:**
```bash
librenms down | grep -v "UP"
```

## Important Notes

- All operations are **read-only** — no device modifications possible
- The script accepts self-signed certificates (-sk flag for curl)
- Status indicators: ● green = up, ● red = down
- Uptime is formatted as human-readable (days/hours instead of seconds)
- Traffic stats are formatted as KB/MB/GB per second

## Heartbeat Integration

Check infrastructure health periodically:
```bash
# In heartbeat script
if librenms down | grep -q "Devices Down"; then
    # Alert on down devices
    librenms down
fi

# Check for active alerts
if librenms alerts | grep -q "Active Alerts"; then
    librenms alerts
fi
```

## Dependencies

- `curl` — API calls
- `jq` — JSON parsing
- `bc` — Numeric formatting (optional, for bytes conversion)

## API Coverage

Wrapped endpoints:
- `/api/v0/devices` — All devices
- `/api/v0/devices/{hostname}` — Single device details
- `/api/v0/devices/{hostname}/health` — Health sensors
- `/api/v0/devices/{hostname}/ports` — Network ports
- `/api/v0/alerts?state=1` — Unresolved alerts

Full API docs: https://docs.librenms.org/API/

## Troubleshooting

**"Config file not found"**
Create `~/.openclaw/credentials/librenms/config.json` or set env vars.

**"API returned HTTP 401"**
Check your API token. Generate a new one in LibreNMS under Settings → API.

**"Failed to connect"**
Verify the URL is correct and the LibreNMS instance is reachable. Check firewall rules.

**Self-signed cert warnings**
The script uses `-sk` to ignore cert validation (common in LibreNMS setups). If you need strict validation, edit the script and remove the `-k` flag.

## [Additional Markdown]

### README.md

# LibreNMS Skill for OpenClaw

Monitor your network infrastructure with LibreNMS REST API integration. Read-only monitoring skill for devices, health sensors, ports, and alerts.

## Features

- 📊 **Dashboard Summary** — Quick overview of all devices, up/down counts, active alerts
- 🖥️ **Device Monitoring** — List all devices with status, uptime, and OS info
- 🚨 **Alert Management** — View active/unresolved alerts with severity levels
- 🌡️ **Health Sensors** — Temperature, CPU, memory, disk usage monitoring
- 🔌 **Port Statistics** — Network interface status and traffic rates
- ⚠️ **Down Device Filter** — Instantly see which devices need attention

## Installation

1. Clone or copy this skill to your OpenClaw skills directory:
   ```bash
   cd ~/.openclaw/skills/
   git clone <this-repo> librenms
   # or copy the librenms/ folder
   ```

2. Install dependencies:
   ```bash
   # Most systems already have these
   sudo apt install curl jq bc  # Debian/Ubuntu
   sudo yum install curl jq bc  # RHEL/CentOS
   brew install curl jq         # macOS
   ```

3. Create configuration file:
   ```bash
   mkdir -p ~/.openclaw/credentials/librenms
   cat > ~/.openclaw/credentials/librenms/config.json << EOF
   {
     "url": "https://librenms.example.com",
     "api_token": "your-api-token-here"
   }
   EOF
   chmod 600 ~/.openclaw/credentials/librenms/config.json
   ```

4. Get your API token:
   - Log into LibreNMS web UI
   - Go to Settings → API Settings
   - Click "Create API Token"
   - Copy the token to your config.json

## Usage

### Quick Start

```bash
# Dashboard overview
librenms summary

# List all devices
librenms devices

# Show only devices that are down
librenms down

# Check active alerts
librenms alerts
```

### Device Details

```bash
# Get detailed info for a specific device
librenms device router-core-01

# Check health sensors (temp, CPU, memory, disk)
librenms health router-core-01

# View port/interface statistics
librenms ports router-core-01
```

### Example Output

**Summary:**
```
=== LibreNMS Summary ===

Devices:
  Total: 42
  Up:    40 ●
  Down:  2 ●

Active Alerts: 3
```

**Down Devices:**
```
=== Devices Down ===

STS  HOSTNAME                       IP                   LAST SEEN      
---  --------                       --                   ---------      
●    switch-edge-12                 192.168.1.12         2026-02-14 17:45
●    ap-warehouse-3                 10.20.5.33           2026-02-14 16:22
```

## Commands Reference

| Command | Description |
|---------|-------------|
| `summary` | Dashboard view: devices up/down, alert count |
| `devices` | List all monitored devices |
| `down` | Show only devices that are down |
| `device <hostname>` | Detailed info for a specific device |
| `health <hostname>` | Health sensors (temperature, CPU, RAM, disk) |
| `ports <hostname>` | Network interfaces and traffic statistics |
| `alerts` | Active/unresolved alerts |

## Configuration Options

**Config file** (`~/.openclaw/credentials/librenms/config.json`):
```json
{
  "url": "https://librenms.example.com",
  "api_token": "abc123def456"
}
```

**Environment variables** (override config file):
```bash
export LIBRENMS_URL="https://librenms.example.com"
export LIBRENMS_TOKEN="abc123def456"
librenms summary
```

## Integration Ideas

### Heartbeat Monitoring
Add to your OpenClaw heartbeat script:
```bash
# Check for down devices
if librenms down | grep -q "●"; then
    notify "Infrastructure Alert" "$(librenms down)"
fi

# Check for active alerts
alert_count=$(librenms summary | grep "Active Alerts" | awk '{print $3}')
if [[ $alert_count -gt 0 ]]; then
    notify "LibreNMS Alerts" "$(librenms alerts)"
fi
```

### Daily Reports
```bash
# Morning infrastructure summary
librenms summary > /tmp/daily-infra.txt
librenms down >> /tmp/daily-infra.txt
librenms alerts >> /tmp/daily-infra.txt
```

### Specific Device Monitoring
```bash
# Monitor critical devices
for device in router-core-01 switch-dist-01 fw-perimeter; do
    echo "=== $device ==="
    librenms health $device
    echo
done
```

## Security Notes

- This skill is **read-only** — no device modifications are possible
- API token is stored locally in `~/.openclaw/credentials/`
- The script uses `-k` flag for curl to accept self-signed certificates (common in LibreNMS)
- Restrict file permissions on config.json: `chmod 600 config.json`

## Troubleshooting

**Authentication Failed (HTTP 401)**
- Verify your API token is correct
- Check that the token hasn't expired
- Ensure the user associated with the token has API access

**Connection Failed**
- Verify the LibreNMS URL is correct and reachable
- Check firewall rules allow API access
- Test manually: `curl -k https://your-librenms/api/v0/devices`

**No Data Returned**
- Some devices may not have health sensors configured
- Check that the device is being polled successfully in LibreNMS
- Verify the hostname is exact (case-sensitive)

## API Documentation

Full LibreNMS API documentation: https://docs.librenms.org/API/

## License

MIT License — Free to use, modify, and distribute.

## Author

OpenClaw Community

## Contributing

Contributions welcome! Submit issues or pull requests on GitHub.

---

**Version:** 1.0.0  
**Dependencies:** curl, jq, bc (optional)  
**LibreNMS API:** v0  
**Platform:** Linux, macOS, Windows (WSL)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "florianbeer",
  "slug": "librenms",
  "displayName": "LibreNMS",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771088619329,
    "commit": "https://github.com/openclaw/skills/commit/8d8394699bd55d97c42a306a49f638292f95e892"
  },
  "history": []
}
```

### config.example.json

```json
{
  "url": "https://librenms.example.com",
  "api_token": "your-api-token-here"
}
```

### scripts/librenms.sh

```shell
#!/bin/bash
# LibreNMS CLI wrapper for OpenClaw
# Read-only monitoring/infrastructure skill

set -euo pipefail

# Colors for status indicators
GREEN="●"
RED="●"
YELLOW="●"
BLUE="●"

# Load configuration
load_config() {
    # Environment variables take precedence
    if [[ -n "${LIBRENMS_URL:-}" && -n "${LIBRENMS_TOKEN:-}" ]]; then
        API_URL="$LIBRENMS_URL"
        API_TOKEN="$LIBRENMS_TOKEN"
        return 0
    fi
    
    # Fall back to config file
    local config_file="$HOME/.openclaw/credentials/librenms/config.json"
    if [[ ! -f "$config_file" ]]; then
        echo "ERROR: Config file not found at $config_file" >&2
        echo "Create the file with: {\"url\": \"https://librenms.example.com\", \"api_token\": \"your-token\"}" >&2
        echo "Or set LIBRENMS_URL and LIBRENMS_TOKEN environment variables" >&2
        return 1
    fi
    
    if ! command -v jq &>/dev/null; then
        echo "ERROR: jq is required but not installed" >&2
        return 1
    fi
    
    API_URL=$(jq -r '.url' "$config_file")
    API_TOKEN=$(jq -r '.api_token' "$config_file")
    
    if [[ "$API_URL" == "null" || "$API_TOKEN" == "null" ]]; then
        echo "ERROR: Invalid config file. Required keys: url, api_token" >&2
        return 1
    fi
    
    # Remove trailing slash from URL
    API_URL="${API_URL%/}"
}

# Make API call
api_call() {
    local endpoint="$1"
    local url="${API_URL}/api/v0${endpoint}"
    
    local response
    local http_code
    
    response=$(curl -sk -w "\n%{http_code}" \
        -H "X-Auth-Token: $API_TOKEN" \
        -H "Accept: application/json" \
        "$url" 2>&1) || {
        echo "ERROR: Failed to connect to LibreNMS API at $url" >&2
        return 1
    }
    
    http_code=$(echo "$response" | tail -n1)
    local body=$(echo "$response" | sed '$d')
    
    if [[ "$http_code" != "200" ]]; then
        echo "ERROR: API returned HTTP $http_code" >&2
        echo "$body" | jq -r '.message // .error // "Unknown error"' 2>/dev/null || echo "$body" >&2
        return 1
    fi
    
    echo "$body"
}

# Format uptime
format_uptime() {
    local seconds="$1"
    if [[ -z "$seconds" || "$seconds" == "null" ]]; then
        echo "N/A"
        return
    fi
    
    local days=$((seconds / 86400))
    local hours=$(( (seconds % 86400) / 3600 ))
    local minutes=$(( (seconds % 3600) / 60 ))
    
    if [[ $days -gt 0 ]]; then
        echo "${days}d ${hours}h"
    elif [[ $hours -gt 0 ]]; then
        echo "${hours}h ${minutes}m"
    else
        echo "${minutes}m"
    fi
}

# Format bytes
format_bytes() {
    local bytes="$1"
    if [[ -z "$bytes" || "$bytes" == "null" ]]; then
        echo "N/A"
        return
    fi
    
    if [[ $bytes -gt 1099511627776 ]]; then
        echo "$(echo "scale=2; $bytes / 1099511627776" | bc)TB"
    elif [[ $bytes -gt 1073741824 ]]; then
        echo "$(echo "scale=2; $bytes / 1073741824" | bc)GB"
    elif [[ $bytes -gt 1048576 ]]; then
        echo "$(echo "scale=2; $bytes / 1048576" | bc)MB"
    elif [[ $bytes -gt 1024 ]]; then
        echo "$(echo "scale=2; $bytes / 1024" | bc)KB"
    else
        echo "${bytes}B"
    fi
}

# Command: summary
cmd_summary() {
    echo "=== LibreNMS Summary ==="
    echo
    
    local devices_data
    devices_data=$(api_call "/devices") || return 1
    
    local alerts_data
    alerts_data=$(api_call "/alerts?state=1") || return 1
    
    local total=$(echo "$devices_data" | jq -r '.count // (.devices | length)')
    local up=$(echo "$devices_data" | jq '[.devices[] | select(.status == "1" or .status == 1)] | length')
    local down=$(echo "$devices_data" | jq '[.devices[] | select(.status != "1" and .status != 1)] | length')
    local alerts=$(echo "$alerts_data" | jq -r '.count // (.alerts | length)')
    
    echo "Devices:"
    echo "  Total: $total"
    echo "  Up:    $up $GREEN"
    echo "  Down:  $down $RED"
    echo
    echo "Active Alerts: $alerts"
}

# Command: devices
cmd_devices() {
    local devices_data
    devices_data=$(api_call "/devices") || return 1
    
    echo "=== All Devices ==="
    echo
    printf "%-4s %-25s %-15s %-15s %-12s\n" "STS" "HOSTNAME" "IP" "OS" "UPTIME"
    printf "%-4s %-25s %-15s %-15s %-12s\n" "---" "--------" "--" "--" "------"
    
    echo "$devices_data" | jq -r '.devices[] | 
        [
            (if .status == "1" or .status == 1 then "UP" else "DOWN" end),
            .hostname,
            .ip // "N/A",
            (.os // "unknown"),
            (.uptime // "0")
        ] | @tsv' | while IFS=$'\t' read -r status hostname ip os uptime; do
        
        local status_icon
        if [[ "$status" == "UP" ]]; then
            status_icon="$GREEN"
        else
            status_icon="$RED"
        fi
        
        local uptime_fmt=$(format_uptime "$uptime")
        
        printf "%-4s %-25s %-15s %-15s %-12s\n" \
            "$status_icon" \
            "${hostname:0:25}" \
            "${ip:0:15}" \
            "${os:0:15}" \
            "$uptime_fmt"
    done
}

# Command: down
cmd_down() {
    local devices_data
    devices_data=$(api_call "/devices") || return 1
    
    echo "=== Devices Down ==="
    echo
    
    local down_devices
    down_devices=$(echo "$devices_data" | jq -r '[.devices[] | select(.status != "1" and .status != 1)]')
    
    local count=$(echo "$down_devices" | jq 'length')
    
    if [[ "$count" == "0" ]]; then
        echo "All devices are up! $GREEN"
        return 0
    fi
    
    printf "%-4s %-30s %-20s %-15s\n" "STS" "HOSTNAME" "IP" "LAST SEEN"
    printf "%-4s %-30s %-20s %-15s\n" "---" "--------" "--" "---------"
    
    echo "$down_devices" | jq -r '.[] | 
        [
            .hostname,
            .ip // "N/A",
            (.last_polled // "never")
        ] | @tsv' | while IFS=$'\t' read -r hostname ip last_seen; do
        
        printf "%-4s %-30s %-20s %-15s\n" \
            "$RED" \
            "${hostname:0:30}" \
            "${ip:0:20}" \
            "${last_seen:0:15}"
    done
}

# Command: device <hostname>
cmd_device() {
    local hostname="$1"
    
    local device_data
    device_data=$(api_call "/devices/$hostname") || return 1
    
    echo "=== Device: $hostname ==="
    echo
    
    echo "$device_data" | jq -r '.devices[0] | 
        "Status:       " + (if .status == "1" or .status == 1 then "UP ●" else "DOWN ●" end) + "\n" +
        "IP:           " + (.ip // "N/A") + "\n" +
        "Hardware:     " + (.hardware // "N/A") + "\n" +
        "OS:           " + (.os // "unknown") + " " + (.version // "") + "\n" +
        "Serial:       " + (.serial // "N/A") + "\n" +
        "Location:     " + (.location // "N/A") + "\n" +
        "Uptime:       " + (.uptime | tostring) + "s\n" +
        "Last Polled:  " + (.last_polled // "never") + "\n" +
        "Type:         " + (.type // "N/A") + "\n" +
        "Purpose:      " + (.purpose // "N/A")
    '
}

# Command: health <hostname>
cmd_health() {
    local hostname="$1"
    
    local health_data
    health_data=$(api_call "/devices/$hostname/health") || return 1
    
    echo "=== Health: $hostname ==="
    echo
    
    # Check if we have any health data
    local has_data
    has_data=$(echo "$health_data" | jq '
        (.sensors.temperature // []) + 
        (.sensors.processor // []) + 
        (.sensors.mempool // []) + 
        (.sensors.storage // []) | length')
    
    if [[ "$has_data" == "0" ]]; then
        echo "No health sensor data available for this device."
        return 0
    fi
    
    # Temperature sensors
    local temp_count
    temp_count=$(echo "$health_data" | jq '(.sensors.temperature // []) | length')
    if [[ "$temp_count" != "0" ]]; then
        echo "Temperature Sensors:"
        echo "$health_data" | jq -r '.sensors.temperature[] | 
            "  " + .sensor_descr + ": " + (.sensor_current | tostring) + "°C"'
        echo
    fi
    
    # Processor
    local proc_count
    proc_count=$(echo "$health_data" | jq '(.sensors.processor // []) | length')
    if [[ "$proc_count" != "0" ]]; then
        echo "Processor:"
        echo "$health_data" | jq -r '.sensors.processor[] | 
            "  " + .sensor_descr + ": " + (.sensor_current | tostring) + "%"'
        echo
    fi
    
    # Memory
    local mem_count
    mem_count=$(echo "$health_data" | jq '(.sensors.mempool // []) | length')
    if [[ "$mem_count" != "0" ]]; then
        echo "Memory:"
        echo "$health_data" | jq -r '.sensors.mempool[] | 
            "  " + .mempool_descr + ": " + (.mempool_perc | tostring) + "% used"'
        echo
    fi
    
    # Storage
    local stor_count
    stor_count=$(echo "$health_data" | jq '(.sensors.storage // []) | length')
    if [[ "$stor_count" != "0" ]]; then
        echo "Storage:"
        echo "$health_data" | jq -r '.sensors.storage[] | 
            "  " + .storage_descr + ": " + (.storage_perc | tostring) + "% used (" + 
            (.storage_used | tostring) + "/" + (.storage_size | tostring) + " bytes)"'
        echo
    fi
}

# Command: ports <hostname>
cmd_ports() {
    local hostname="$1"
    
    local ports_data
    ports_data=$(api_call "/devices/$hostname/ports") || return 1
    
    echo "=== Ports: $hostname ==="
    echo
    
    printf "%-20s %-10s %-12s %-12s %-12s\n" "INTERFACE" "STATUS" "SPEED" "IN" "OUT"
    printf "%-20s %-10s %-12s %-12s %-12s\n" "---------" "------" "-----" "--" "---"
    
    echo "$ports_data" | jq -r '.ports[] | 
        [
            .ifName // .ifDescr,
            (if .ifOperStatus == "up" then "UP" else "DOWN" end),
            (.ifSpeed // "0"),
            (.ifInOctets_rate // "0"),
            (.ifOutOctets_rate // "0")
        ] | @tsv' | while IFS=$'\t' read -r iface status speed in_rate out_rate; do
        
        local status_icon
        if [[ "$status" == "UP" ]]; then
            status_icon="$GREEN"
        else
            status_icon="$RED"
        fi
        
        # Format speed
        local speed_fmt
        if [[ "$speed" == "0" || "$speed" == "null" ]]; then
            speed_fmt="N/A"
        else
            speed_fmt=$(format_bytes "$speed")
        fi
        
        local in_fmt=$(format_bytes "$in_rate")
        local out_fmt=$(format_bytes "$out_rate")
        
        printf "%-20s %-10s %-12s %-12s %-12s\n" \
            "${iface:0:20}" \
            "$status_icon" \
            "$speed_fmt" \
            "$in_fmt/s" \
            "$out_fmt/s"
    done
}

# Command: alerts
cmd_alerts() {
    local alerts_data
    alerts_data=$(api_call "/alerts?state=1") || return 1
    
    echo "=== Active Alerts ==="
    echo
    
    local count
    count=$(echo "$alerts_data" | jq -r '.count // (.alerts | length)')
    
    if [[ "$count" == "0" ]]; then
        echo "No active alerts $GREEN"
        return 0
    fi
    
    echo "$alerts_data" | jq -r '.alerts[] | 
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n" +
        "Device:    " + (.hostname // .device_id | tostring) + "\n" +
        "Rule:      " + (.rule // "N/A") + "\n" +
        "Severity:  " + (.severity // "unknown") + "\n" +
        "Timestamp: " + (.timestamp // "N/A") + "\n" +
        "State:     " + (.state | tostring)
    '
}

# Main command dispatcher
main() {
    if [[ $# -eq 0 ]]; then
        echo "Usage: librenms <command> [args]"
        echo
        echo "Commands:"
        echo "  summary              Dashboard overview (devices up/down, alerts)"
        echo "  devices              List all devices"
        echo "  down                 Show only devices that are down"
        echo "  device <hostname>    Detailed info for a device"
        echo "  health <hostname>    Health sensors (temp, CPU, memory, disk)"
        echo "  ports <hostname>     Network interfaces and traffic stats"
        echo "  alerts               List active/unresolved alerts"
        echo
        echo "Configuration:"
        echo "  File: ~/.openclaw/credentials/librenms/config.json"
        echo "  Env:  LIBRENMS_URL, LIBRENMS_TOKEN"
        return 1
    fi
    
    # Load config first
    load_config || return 1
    
    local command="$1"
    shift
    
    case "$command" in
        summary)
            cmd_summary "$@"
            ;;
        devices)
            cmd_devices "$@"
            ;;
        down)
            cmd_down "$@"
            ;;
        device)
            if [[ $# -eq 0 ]]; then
                echo "ERROR: device command requires a hostname" >&2
                return 1
            fi
            cmd_device "$@"
            ;;
        health)
            if [[ $# -eq 0 ]]; then
                echo "ERROR: health command requires a hostname" >&2
                return 1
            fi
            cmd_health "$@"
            ;;
        ports)
            if [[ $# -eq 0 ]]; then
                echo "ERROR: ports command requires a hostname" >&2
                return 1
            fi
            cmd_ports "$@"
            ;;
        alerts)
            cmd_alerts "$@"
            ;;
        *)
            echo "ERROR: Unknown command: $command" >&2
            echo "Run 'librenms' without arguments to see usage" >&2
            return 1
            ;;
    esac
}

main "$@"
```

### skill.json

```json
{
  "name": "librenms",
  "version": "1.0.0",
  "description": "Monitor infrastructure via LibreNMS. Check device status, alerts, health sensors, and port stats.",
  "author": "openclaw",
  "setup": {
    "env": ["LIBRENMS_URL", "LIBRENMS_TOKEN"],
    "credentials": "librenms/config.json",
    "deps": ["curl", "jq"]
  }
}
```

