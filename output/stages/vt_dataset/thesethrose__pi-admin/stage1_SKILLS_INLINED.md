---
name: pi-admin
description: Raspberry Pi system administration. Monitor resources, manage services, perform updates and maintenance.
metadata: {"clawdis":{"emoji":"🥧","requires":{"bins":[]}}}
---

# Raspberry Pi Administration

Complete system monitoring and introspection for the Raspberry Pi host. Access network details, system resources, storage, services, and more.

## When to Use
- Checking Pi network configuration (IP, Tailscale)
- Monitoring system resources (CPU, memory, storage)
- Viewing running services and their status
- Checking temperature and hardware info
- Troubleshooting system issues
- Getting system overview for debugging

## Usage

```bash
# Information Commands
cd /home/srose/clawd/skills/pi-admin
./skill.sh overview
./skill.sh network
./skill.sh tailscale
./skill.sh resources
./skill.sh storage
./skill.sh services
./skill.sh hardware

# Maintenance Commands
./skill.sh update       # Update system packages
./skill.sh clean        # Clean unused packages, logs, Docker
./skill.sh reboot       # Reboot with countdown
./skill.sh restart-gateway  # Restart the Clawdis Gateway

# Complete system info
./skill.sh all
```

## Tools Available

| Tool | Description |
|------|-------------|
| `overview` | Quick system summary |
| `network` | IP addresses, hostname, network interfaces |
| `tailscale` | Tailscale status, IP, peers |
| `resources` | CPU, memory, temperature |
| `storage` | Disk usage, mount points |
| `services` | Running services, Gateway status |
| `hardware` | CPU info, Raspberry Pi model, GPU |
| `all` | Complete detailed dump |

## Examples

```bash
# Quick system check
./skill.sh overview

# Debug network issues
./skill.sh network && ./skill.sh tailscale

# Check if Gateway is running
./skill.sh services | grep gateway

# Monitor disk space
./skill.sh storage
```

## Information Collected

**Network:**
- Hostname
- Local IP addresses (eth0, wlan0)
- Network interface details
- DNS configuration

**Tailscale:**
- Status (running/stopped)
- Tailscale IP
- Connected peers
- Exit node status

**Resources:**
- CPU usage
- Memory usage (used/free/total)
- CPU temperature
- Uptime

**Storage:**
- Disk usage by mount point
- Inode usage
- Free space

**Services:**
- Gateway service status
- Docker containers
- Systemd services
- Port listeners

**Hardware:**
- CPU model and cores
- Raspberry Pi model
- GPU memory
- Total RAM

## Maintenance Commands

### `update`
Update system packages via apt:
- Updates package lists
- Shows upgradable packages
- Requires confirmation before upgrading
- Reports if reboot is needed
- **Dry run:** `./skill.sh update --dry-run` shows what would be updated

### `clean`
Clean up system to free disk space:
- Removes unused packages (autoremove)
- Clears package cache
- Cleans old journal logs (keeps 7 days)
- Optionally cleans Docker artifacts
- Shows space saved
- **Dry run:** `./skill.sh clean --dry-run` shows what would be cleaned

### `reboot`
Graceful system reboot:
- 10-second countdown
- Ctrl+C to cancel
- Uses systemctl reboot
- **Dry run:** `./skill.sh reboot --dry-run` shows countdown without rebooting

### `restart-gateway`
Restart the Clawdis Gateway service:
- Stops all running gateway processes
- Starts fresh gateway on port 18789
- Confirms port is listening
- Shows access URLs
- **Dry run:** `./skill.sh restart-gateway --dry-run` shows what would happen

### `optimize`
Apply safe system optimizations:
- Disable Bluetooth service (~50MB RAM saved)
- Disable ModemManager (~30MB RAM saved)
- Disable Avahi/Zeroconf (~20MB RAM saved)
- Set swappiness to 10 (better RAM utilization)
- **Dry run:** `./skill.sh optimize --dry-run` shows what would change
- **Undo:** `./skill.sh optimize --undo` reverts all changes

**Total RAM savings:** ~100MB
**Reversibility:** Yes, use `--undo` flag to revert

**Note:** All maintenance commands require sudo and ask for confirmation before making changes. Use `--dry-run` flag to preview changes without applying them.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "thesethrose",
  "slug": "pi-admin",
  "displayName": "Pi Admin",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1768362452803,
    "commit": "https://github.com/clawdbot/skills/commit/ba62b0e0ecf2f5d7ca1c378e2fbc26afc1984c40"
  },
  "history": []
}
```

### clean.sh

```shell
#!/bin/bash
# Clean system - remove unused packages, old logs, docker artifacts

# Usage: ./clean.sh [--dry-run]

DRY_RUN=false
if [ "$1" = "--dry-run" ]; then
  DRY_RUN=true
  echo "🔍 DRY RUN MODE - No changes will be made"
  echo "=========================================="
  echo ""
fi

echo "🧹 System Cleanup"
echo "=================="
echo ""

# Check for sudo (skip in dry-run mode)
if [ "$DRY_RUN" = false ]; then
  if [ "$EUID" -ne 0 ]; then
    echo "⚠️  This script requires sudo privileges"
    echo ""
    read -p "Continue with sudo? [y/N] " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
      exit 1
    fi
    SUDO="sudo"
  else
    SUDO=""
  fi
else
  # In dry-run mode, we need sudo for read operations
  SUDO="sudo"
fi

# Show space before cleanup
SPACE_BEFORE=$(df / | awk 'NR==2 {print $4}')
echo "Disk space before: $(df -h / | awk 'NR==2 {print $4}') available"
echo ""

# Remove unused packages
echo "1. Unused packages:"
if [ "$DRY_RUN" = true ]; then
  REMOVABLE=$($SUDO apt-get autoremove --dry-run 2>/dev/null | grep "^Remv" | awk '{print $2}' | wc -l)
  echo "   Would remove: $REMOVABLE packages"
  echo "   (Use --dry-run to see package list)"
else
  echo "   Removing unused packages..."
  $SUDO apt autoremove -y
fi

# Clean package cache
echo ""
echo "2. Package cache:"
if [ "$DRY_RUN" = true ]; then
  CACHE_SIZE=$($SUDO du -sh /var/cache/apt/archives 2>/dev/null | awk '{print $1}')
  echo "   Would clear: $CACHE_SIZE from cache"
else
  echo "   Cleaning package cache..."
  $SUDO apt autoclean
fi

# Clean old journal logs (keep 7 days)
echo ""
echo "3. System logs (keeping 7 days):"
if [ "$DRY_RUN" = true ]; then
  LOG_SIZE=$(journalctl --disk-usage 2>/dev/null | awk '{print $1}')
  echo "   Current journal size: $LOG_SIZE"
  echo "   Would vacuum logs older than 7 days"
else
  echo "   Cleaning old system logs..."
  $SUDO journalctl --vacuum-time=7d
fi

# Clean Docker if installed
if command -v docker &> /dev/null; then
  echo ""
  echo "4. Docker artifacts:"
  STOPPED=$(docker ps -a -q | wc -l)
  DANGLING=$(docker images -f "dangling=true" -q | wc -l)
  VOLUMES=$(docker volume ls -qf dangling=true 2>/dev/null | wc -l)
  
  echo "   Stopped containers: $STOPPED"
  echo "   Dangling images: $DANGLING"
  echo "   Unused volumes: $VOLUMES"
  
  if [ "$DRY_RUN" = false ]; then
    read -p "   Clean Docker? [y/N] " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
      docker system prune -f
    fi
  else
    echo "   Would prune: stopped containers, dangling images, unused volumes"
  fi
fi

# Clean APT cache more aggressively
echo ""
echo "5. Deep APT cache clean:"
if [ "$DRY_RUN" = false ]; then
  $SUDO apt-get clean
else
  DEEP_CACHE_SIZE=$($SUDO du -sh /var/cache/apt/archives 2>/dev/null | awk '{print $1}')
  echo "   Would deep clean: additional $DEEP_CACHE_SIZE"
fi

# Remove partial packages
echo ""
echo "6. Partial packages:"
if [ "$DRY_RUN" = false ]; then
  $SUDO apt-get autoremove --purge -y
else
  PARTIAL=$($SUDO apt-get --dry-run autoremove --purge 2>/dev/null | grep "^Remv" | wc -l)
  echo "   Would remove partial packages: $PARTIAL"
fi

# Remove old kernels (keep current + 1)
if [ -f /usr/bin/linux-purge ]; then
  echo ""
  echo "7. Old kernel packages:"
  if [ "$DRY_RUN" = false ]; then
    echo "   Removing old kernel packages..."
    $SUDO linux-purge
  else
    OLD_KERNELS=$($SUDO dpkg -l | grep -c "linux-image-.*-raspi")
    echo "   Would remove old kernels (keeping current + 1)"
  fi
fi

# Dry run exit
if [ "$DRY_RUN" = true ]; then
  echo ""
  echo "🔍 Dry run complete. Run without --dry-run to apply cleanup."
  exit 0
fi

# Show space after cleanup
SPACE_AFTER=$(df / | awk 'NR==2 {print $4}')
SPACE_SAVED=$((SPACE_AFTER - SPACE_BEFORE))
SPACE_SAVED_MB=$((SPACE_SAVED / 1024))

echo ""
echo "Disk space after: $(df -h / | awk 'NR==2 {print $4}') available"

if [ $SPACE_SAVED -gt 0 ]; then
  echo "✅ Saved: ${SPACE_SAVED_MB}MB"
else
  echo "ℹ️  No significant space saved"
fi

echo ""
echo "✅ Cleanup complete!"
```

### hardware.sh

```shell
#!/bin/bash
# Hardware information

echo "🔩 Hardware Information"
echo "========================"
echo ""

# Raspberry Pi model
echo "Raspberry Pi Model:"
echo "-------------------"
if [ -f /proc/device-tree/model ]; then
  cat /proc/device-tree/model | tr -d '\0'
  echo ""
elif command -v vcgencmd &> /dev/null; then
  vcgencmd version | head -1
  echo ""
else
  echo "  Unable to detect Pi model"
fi

# CPU info
echo ""
echo "CPU Details:"
echo "------------"
CPU_MODEL=$(grep "model name" /proc/cpuinfo | head -1 | cut -d':' -f2- | xargs)
[ -n "$CPU_MODEL" ] && echo "  Model: $CPU_MODEL"

CORES=$(nproc 2>/dev/null)
echo "  Cores: $CORES"

THREADS=$(grep -c "^processor" /proc/cpuinfo)
echo "  Threads: $THREADS"

FREQ=$(cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_cur_freq 2>/dev/null | awk '{printf "%.0f MHz\n", $1/1000}')
[ -n "$FREQ" ] && echo "  Current Frequency: $FREQ"

MAX_FREQ=$(cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_max_freq 2>/dev/null | awk '{printf "%.0f MHz\n", $1/1000}')
[ -n "$MAX_FREQ" ] && echo "  Max Frequency: $MAX_FREQ"
echo ""

# Memory
echo "System Memory:"
echo "--------------"
TOTAL_MEM=$(grep MemTotal /proc/meminfo | awk '{printf "%.0f MB\n", $2/1024}')
echo "  Total: $TOTAL_MEM"

# GPU Memory
if command -v vcgencmd &> /dev/null; then
  GPU_MEM=$(vcgencmd get_config total_mem 2>/dev/null | grep -oP 'total_mem=\K[0-9]+')
  [ -n "$GPU_MEM" ] && echo "  GPU Memory: ${GPU_MEM}MB"
fi
echo ""

# Operating System
echo "Operating System:"
echo "-----------------"
if [ -f /etc/os-release ]; then
  . /etc/os-release
  echo "  Name: $PRETTY_NAME"
  echo "  Version: $VERSION_ID"
else
  echo "  Unable to detect OS"
fi

KERNEL=$(uname -r)
echo "  Kernel: $KERNEL"

ARCH=$(uname -m)
echo "  Architecture: $ARCH"
echo ""

# Uptime
echo "System Uptime:"
echo "--------------"
uptime -p 2>/dev/null || uptime | awk '{print "Up for: " $3, $4}'
echo ""

# USB devices
echo "USB Devices:"
echo "------------"
lsusb 2>/dev/null | head -5 | while read line; do
  echo "  $line"
done || echo "  None detected"
```

### network.sh

```shell
#!/bin/bash
# Network information

echo "🌐 Network Information"
echo "======================"
echo ""

# Hostname
echo "Hostname: $(hostname)"
echo "FQDN: $(hostname -f 2>/dev/null || echo "N/A")"
echo ""

# IP Addresses
echo "IP Addresses:"
echo "-------------"
hostname -I 2>/dev/null | tr ' ' '\n' | while read ip; do
  [ -n "$ip" ] && echo "  - $ip"
done
echo ""

# Network Interfaces
echo "Network Interfaces:"
echo "-------------------"
for iface in /sys/class/net/*; do
  name=$(basename "$iface")
  if [ -f "$iface/operstate" ]; then
    state=$(cat "$iface/operstate")
    mac=$(cat "$iface/address" 2>/dev/null)
    ip=$(ip -4 addr show "$name" 2>/dev/null | grep -oP 'inet \K[0-9.]+' | head -1)
    echo "  $name: $state"
    [ -n "$ip" ] && echo "    IP: $ip"
    [ -n "$mac" ] && echo "    MAC: $mac"
  fi
done
echo ""

# DNS
echo "DNS Servers:"
echo "------------"
cat /etc/resolv.conf 2>/dev/null | grep nameserver | while read line; do
  echo "  $line"
done
echo ""

# Gateway
echo "Default Gateway:"
echo "----------------"
ip route | grep default | awk '{print "  via " $3 " dev " $5}'
```

### optimize.sh

```shell
#!/bin/bash
# Pi Optimizations - Safe reversible optimizations

# Usage: ./optimize.sh [--dry-run|--undo]

DRY_RUN=false
UNDO=false

for arg in "$@"; do
  case $arg in
    --dry-run)
      DRY_RUN=true
      shift
      ;;
    --undo)
      UNDO=true
      shift
      ;;
  esac
done

if [ "$DRY_RUN" = true ]; then
  echo "🔍 DRY RUN MODE - No changes will be made"
  echo "=========================================="
  echo ""
elif [ "$UNDO" = true ]; then
  echo "↩️  UNDO MODE - Reverting optimizations"
  echo "========================================"
  echo ""
fi

echo "⚡ Pi Optimizations"
echo "==================="
echo ""

# Check for sudo
if [ "$DRY_RUN" = false ] && [ "$UNDO" = false ]; then
  if [ "$EUID" -ne 0 ]; then
    echo "⚠️  This script requires sudo privileges"
    echo ""
    read -p "Continue with sudo? [y/N] " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
      exit 1
    fi
    SUDO="sudo"
  else
    SUDO=""
  fi
else
  SUDO="sudo"
fi

# Show current state
echo "Current State:"
echo "--------------"
echo "  Bluetooth: $(systemctl is-enabled bluetooth.service)"
echo "  ModemManager: $(systemctl is-enabled ModemManager.service)"
echo "  Avahi: $(systemctl is-enabled avahi-daemon.service)"
echo "  Swappiness: $(cat /proc/sys/vm/swappiness)"
echo ""

# RAM savings estimate
RAM_SAVED_MB=0

if [ "$(systemctl is-enabled bluetooth.service)" = "enabled" ]; then
  RAM_SAVED_MB=$((RAM_SAVED_MB + 50))
fi
if [ "$(systemctl is-enabled ModemManager.service)" = "enabled" ]; then
  RAM_SAVED_MB=$((RAM_SAVED_MB + 30))
fi
if [ "$(systemctl is-enabled avahi-daemon.service)" = "enabled" ]; then
  RAM_SAVED_MB=$((RAM_SAVED_MB + 20))
fi

echo "Potential RAM savings: ~${RAM_SAVED_MB}MB"
echo ""

# Exit early in dry-run mode
if [ "$DRY_RUN" = true ]; then
  echo "🔍 Dry run complete. These optimizations would be applied:"
  echo ""
  echo "Changes:"
  if [ "$(systemctl is-enabled bluetooth.service)" = "enabled" ]; then
    echo "  ❌ Disable Bluetooth service"
  fi
  if [ "$(systemctl is-enabled ModemManager.service)" = "enabled" ]; then
    echo "  ❌ Disable ModemManager"
  fi
  if [ "$(systemctl is-enabled avahi-daemon.service)" = "enabled" ]; then
    echo "  ❌ Disable Avahi"
  fi
  echo "  ⚙️  Set swappiness to 10 (current: $(cat /proc/sys/vm/swappiness))"
  echo ""
  echo "Run without --dry-run to apply."
  exit 0
fi

# Undo mode
if [ "$UNDO" = true ]; then
  echo "Reverting optimizations..."
  echo ""

  if [ "$(systemctl is-enabled bluetooth.service)" = "disabled" ]; then
    echo "Enabling Bluetooth..."
    $SUDO systemctl enable bluetooth.service
    echo "✅ Bluetooth enabled"
  fi

  if [ "$(systemctl is-enabled ModemManager.service)" = "disabled" ]; then
    echo "Enabling ModemManager..."
    $SUDO systemctl enable ModemManager.service
    echo "✅ ModemManager enabled"
  fi

  if [ "$(systemctl is-enabled avahi-daemon.service)" = "disabled" ]; then
    echo "Enabling Avahi..."
    $SUDO systemctl enable avahi-daemon.service
    echo "✅ Avahi enabled"
  fi

  echo "Restoring swappiness to 60..."
  $SUDO sysctl vm.swappiness=60
  echo "vm.swappiness=60" | $SUDO tee /etc/sysctl.d/99-swappiness.conf > /dev/null
  echo "✅ Swappiness restored to 60"

  echo ""
  echo "↩️  Undo complete! Restart required for full effect."
  exit 0
fi

# Apply optimizations
echo "Applying optimizations..."
echo ""

# 1. Disable Bluetooth
if [ "$(systemctl is-enabled bluetooth.service)" = "enabled" ]; then
  echo "1. Disabling Bluetooth..."
  $SUDO systemctl disable bluetooth.service
  echo "   ✅ Bluetooth disabled (~50MB RAM saved)"
else
  echo "1. Bluetooth already disabled - skipping"
fi

# 2. Disable ModemManager
if [ "$(systemctl is-enabled ModemManager.service)" = "enabled" ]; then
  echo ""
  echo "2. Disabling ModemManager..."
  $SUDO systemctl disable ModemManager.service
  echo "   ✅ ModemManager disabled (~30MB RAM saved)"
else
  echo ""
  echo "2. ModemManager already disabled - skipping"
fi

# 3. Disable Avahi
if [ "$(systemctl is-enabled avahi-daemon.service)" = "enabled" ]; then
  echo ""
  echo "3. Disabling Avahi..."
  $SUDO systemctl disable avahi-daemon.service
  echo "   ✅ Avahi disabled (~20MB RAM saved)"
else
  echo ""
  echo "3. Avahi already disabled - skipping"
fi

# 4. Set swappiness to 10
echo ""
echo "4. Setting swappiness to 10..."
CURRENT_SWAPPINESS=$(cat /proc/sys/vm/swappiness)
if [ "$CURRENT_SWAPPINESS" -ne 10 ]; then
  $SUDO sysctl vm.swappiness=10
  echo "vm.swappiness=10" | $SUDO tee /etc/sysctl.d/99-swappiness.conf > /dev/null
  echo "   ✅ Swappiness set to 10 (was $CURRENT_SWAPPINESS)"
else
  echo "   Swappiness already 10 - skipping"
fi

# Summary
echo ""
echo "✅ Optimizations applied!"
echo ""
echo "Changes made:"
echo "-------------"
if [ "$(systemctl is-enabled bluetooth.service)" = "disabled" ]; then
  echo "  ❌ Bluetooth disabled"
fi
if [ "$(systemctl is-enabled ModemManager.service)" = "disabled" ]; then
  echo "  ❌ ModemManager disabled"
fi
if [ "$(systemctl is-enabled avahi-daemon.service)" = "disabled" ]; then
  echo "  ❌ Avahi disabled"
fi
echo "  ⚙️  Swappiness set to 10"
echo ""
echo "RAM saved: ~${RAM_SAVED_MB}MB"
echo ""
echo "📝 To undo these changes, run: ./optimize.sh --undo"
echo "🔄 Restart recommended for full effect (run: ./skill.sh reboot)"
```

### overview.sh

```shell
#!/bin/bash
# Quick system overview

echo "🥧 Raspberry Pi Quick Overview"
echo "================================"
echo ""
echo "Hostname: $(hostname)"
echo "Uptime: $(uptime -p)"
echo "Users logged in: $(who | wc -l)"
echo ""
echo "Quick Load: $(uptime | awk -F'load average:' '{print $2}')"
echo "Memory: $(free -h | awk '/^Mem:/ {printf "%s used / %s total (%.0f%%)\n", $3, $2, $3/$2*100}')"
echo "Disk (/): $(df -h / | awk 'NR==2 {printf "%s used / %s total (%.0f%%)\n", $3, $2, $5}')"
echo "CPU Temp: $(vcgencmd measure_temp 2>/dev/null || echo "N/A")"
echo ""
echo "Top 5 CPU processes:"
ps aux --sort=-%cpu | head -6 | awk '{printf "%-10s %6s %s\n", $1, $3, $11}' | tail -5
```

### reboot.sh

```shell
#!/bin/bash
# Reboot system with countdown

# Usage: ./reboot.sh [--dry-run]

if [ "$1" = "--dry-run" ]; then
  echo "🔍 DRY RUN MODE - System would reboot but won't"
  echo "=================================================="
  echo ""
  echo "The system would show a 10-second countdown, then reboot."
  echo ""
  echo "To actually reboot, run without --dry-run"
  exit 0
fi

echo "🔄 System Reboot"
echo "=================="
echo ""

# Check for sudo
if [ "$EUID" -ne 0 ]; then
  SUDO="sudo"
else
  SUDO=""
fi

echo "⚠️  This will reboot the system!"
echo ""
echo "To cancel, press Ctrl+C"
echo ""

# Countdown
for i in {10..1}; do
  echo -ne "\rRebooting in $i seconds... "
  sleep 1
done

echo ""
echo ""
echo "🔄 Rebooting now..."
$SUDO reboot
```

### resources.sh

```shell
#!/bin/bash
# System resources (CPU, memory, temperature)

echo "💻 System Resources"
echo "===================="
echo ""

# CPU Load
echo "CPU Load:"
echo "---------"
uptime | awk -F'load average:' '{print "  " $2}'
echo ""

# CPU Usage per core
echo "CPU Cores:"
echo "----------"
grep '^cpu[0-9]' /proc/stat | while read line; do
  core=$(echo "$line" | awk '{print $1}')
  echo "  $core"
done
echo ""

# CPU Model
echo "CPU Model:"
echo "----------"
grep "model name" /proc/cpuinfo | head -1 | cut -d':' -f2- | xargs
echo ""

# Memory
echo "Memory:"
echo "-------"
free -h | awk '
/^Mem:/ {
  printf "  Total: %s\n", $2
  printf "  Used:  %s (%.1f%%)\n", $3, $3/$2*100
  printf "  Free:  %s\n", $4
  printf "  Cached: %s\n", $6
  printf "  Available: %s\n", $7
}'
echo ""

# Swap
echo "Swap:"
echo "-----"
free -h | awk '
/^Swap:/ {
  if ($2 != "0B") {
    printf "  Total: %s\n", $2
    printf "  Used:  %s (%.1f%%)\n", $3, $3/$2*100
    printf "  Free:  %s\n", $4
  } else {
    printf "  No swap configured\n"
  }
}'
echo ""

# Temperature
echo "Temperature:"
echo "------------"
if command -v vcgencmd &> /dev/null; then
  CPU_TEMP=$(vcgencmd measure_temp 2>/dev/null | cut -d= -f2 | cut -d\' -f1)
  if [ -n "$CPU_TEMP" ]; then
    echo "  CPU: $CPU_TEMP"
  fi
fi

# Check thermal zones
for zone in /sys/class/thermal/thermal_zone*; do
  if [ -f "$zone/type" ] && [ -f "$zone/temp" ]; then
    type=$(cat "$zone/type")
    temp=$(cat "$zone/temp" | awk '{printf "%.1f°C\n", $1/1000}')
    echo "  $type: $temp"
  fi
done
```

### restart-gateway.sh

```shell
#!/bin/bash
# Restart the Clawdis Gateway

# Usage: ./restart-gateway.sh [--dry-run]

if [ "$1" = "--dry-run" ]; then
  echo "🔍 DRY RUN MODE - Gateway would restart but won't"
  echo "===================================================="
  echo ""
  
  echo "Would stop these processes:"
  pgrep -f "clawdis gateway" 2>/dev/null | while read pid; do
    echo "  PID $pid: $(ps -p $pid -o command=)"
  done
  
  echo ""
  echo "Would start Gateway on port 18789:"
  echo "  cd /home/srose/clawdis"
  echo "  pnpm clawdis gateway --port 18790"
  echo ""
  echo "To actually restart, run without --dry-run"
  exit 0
fi

echo "🔌 Restarting Clawdis Gateway"
echo "================================"
echo ""

# Stop running gateway processes
echo "Stopping any running gateway processes..."
pkill -f "clawdis gateway" 2>/dev/null
sleep 2

# Check if processes are still running
REMAINING=$(pgrep -f "clawdis gateway" | wc -l)
if [ "$REMAINING" -gt 0 ]; then
  echo "Force stopping remaining processes..."
  pkill -9 -f "clawdis gateway" 2>/dev/null
  sleep 1
fi

echo "✅ Gateway processes stopped"
echo ""

# Start new gateway
echo "Starting Gateway on port 18789..."
cd /home/srose/clawdis

# Start in background
pnpm clawdis gateway --port 18789 > /dev/null 2>&1 &
GATEWAY_PID=$!

# Wait for startup
echo "Waiting for Gateway to start..."
sleep 3

# Check if it's running
if ps -p $GATEWAY_PID > /dev/null 2>&1; then
  echo "✅ Gateway started successfully!"
  echo "   PID: $GATEWAY_PID"
  echo ""

  # Check if port is listening
  if ss -tuln | grep -q ":18789"; then
    echo "✅ Port 18790 is listening"
    echo "   Local:  http://127.0.0.1:18790"
    echo "   Network: http://192.168.1.163:18790"
    echo "   Tailscale: http://100.73.174.80:18790"
  else
    echo "⚠️  Port 18790 not yet listening (may still be starting)"
  fi
else
  echo "❌ Failed to start Gateway"
  echo ""
  echo "Check logs:"
  echo "  cd /home/srose/clawdis && pnpm clawdis gateway --port 18789"
  exit 1
fi

echo ""
echo "Gateway is ready!"
```

### services.sh

```shell
#!/bin/bash
# Services and processes

echo "🔧 Services Information"
echo "========================"
echo ""

# Gateway service
echo "Gateway Service:"
echo "----------------"
pgrep -f "clawdis gateway" > /dev/null && echo "  ✅ Running" || echo "  ❌ Not running"
if pgrep -f "clawdis gateway" > /dev/null; then
  pids=$(pgrep -f "clawdis gateway" | tr '\n' ' ')
  echo "  PIDs: $pids"
fi
echo ""

# Systemctl services
echo "Systemd Services:"
echo "-----------------"
systemctl list-units --type=service --state=running --no-pager 2>/dev/null | grep -E "ssh|nginx|docker|pi" | head -10 | awk '{
  printf "  %-30s %s\n", $1, $4
}'
echo ""

# Docker
if command -v docker &> /dev/null; then
  echo "Docker Containers:"
  echo "------------------"
  if docker ps &> /dev/null; then
    RUNNING=$(docker ps -q | wc -l)
    TOTAL=$(docker ps -a -q | wc -l)
    echo "  Running: $RUNNING / Total: $TOTAL"
    echo ""
    docker ps --format "  table {{.Names}}\t{{.Status}}\t{{.Ports}}" 2>/dev/null | head -6
  else
    echo "  Docker daemon not running"
  fi
  echo ""
fi

# Port listeners
echo "Listening Ports:"
echo "----------------"
ss -tuln | grep LISTEN | awk '{
  printf "  %-10s %-6s %s\n", $1, $5, $6
}' | head -10
echo ""

# Recent errors in syslog
echo "Recent System Errors (last 10):"
echo "--------------------------------"
grep -i "error\|fail\|critical" /var/log/syslog 2>/dev/null | tail -10 | awk '{
  print "  " $0
}' || echo "  (Unable to read syslog)"
```

### skill.sh

```shell
#!/bin/bash
# Raspberry Pi Administration Skill
# Usage: ./skill.sh [overview|network|tailscale|resources|storage|services|hardware|all|update|clean|reboot|restart-gateway|optimize]
#        Any maintenance command can be run with --dry-run flag
#        Example: ./skill.sh update --dry-run

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Pass --dry-run to maintenance commands if provided
DRY_RUN=""
if [ "$2" = "--dry-run" ]; then
  DRY_RUN="--dry-run"
fi

case "${1:-overview}" in
  overview)
    bash "$SCRIPT_DIR/overview.sh"
    ;;
  network)
    bash "$SCRIPT_DIR/network.sh"
    ;;
  tailscale)
    bash "$SCRIPT_DIR/tailscale.sh"
    ;;
  resources)
    bash "$SCRIPT_DIR/resources.sh"
    ;;
  storage)
    bash "$SCRIPT_DIR/storage.sh"
    ;;
  services)
    bash "$SCRIPT_DIR/services.sh"
    ;;
  hardware)
    bash "$SCRIPT_DIR/hardware.sh"
    ;;
  update)
    bash "$SCRIPT_DIR/update.sh" $DRY_RUN
    ;;
  clean)
    bash "$SCRIPT_DIR/clean.sh" $DRY_RUN
    ;;
  reboot)
    bash "$SCRIPT_DIR/reboot.sh" $DRY_RUN
    ;;
  restart-gateway)
    bash "$SCRIPT_DIR/restart-gateway.sh" $DRY_RUN
    ;;
  optimize)
    bash "$SCRIPT_DIR/optimize.sh" "$@"
    ;;
  all)
    echo "=== COMPLETE SYSTEM INFO ==="
    echo ""
    echo "--- OVERVIEW ---"
    bash "$SCRIPT_DIR/overview.sh"
    echo ""
    echo "--- NETWORK ---"
    bash "$SCRIPT_DIR/network.sh"
    echo ""
    echo "--- TAILSCALE ---"
    bash "$SCRIPT_DIR/tailscale.sh"
    echo ""
    echo "--- RESOURCES ---"
    bash "$SCRIPT_DIR/resources.sh"
    echo ""
    echo "--- STORAGE ---"
    bash "$SCRIPT_DIR/storage.sh"
    echo ""
    echo "--- SERVICES ---"
    bash "$SCRIPT_DIR/services.sh"
    echo ""
    echo "--- HARDWARE ---"
    bash "$SCRIPT_DIR/hardware.sh"
    ;;
  *)
    echo "Usage: $0 [overview|network|tailscale|resources|storage|services|hardware|all]"
    exit 1
    ;;
esac
```

### storage.sh

```shell
#!/bin/bash
# Storage and disk usage

echo "💾 Storage Information"
echo "======================="
echo ""

# Disk usage by mount point
echo "Disk Usage:"
echo "-----------"
df -h | grep -E "^/dev" | awk '{
  printf "  %s\n", $6
  printf "    Device: %s\n", $1
  printf "    Total: %s\n", $2
  printf "    Used:  %s (%s)\n", $3, $5
  printf "    Free:  %s\n", $4
  printf "    Type:  %s\n\n", $7
}'

# Inode usage
echo "Inode Usage:"
echo "------------"
df -i | grep -E "^/dev" | awk '{
  if ($5 != "0%") {
    printf "  %s: %s used (%s)\n", $6, $3, $5
  }
}'
echo ""

# Mount points
echo "Mount Points:"
echo "-------------"
mount | grep -E "^/dev" | awk '{
  printf "  %s mounted on %s (%s)\n", $1, $3, $5
}'

# Check for large directories
echo ""
echo "Top 5 Largest Directories in /home:"
echo "------------------------------------"
du -sh /home/*/ 2>/dev/null | sort -hr | head -5 | while read size dir; do
  dir_name=$(basename "$dir")
  printf "  %-20s %s\n" "$dir_name:" "$size"
done
```

### tailscale.sh

```shell
#!/bin/bash
# Tailscale information

echo "🐉 Tailscale Information"
echo "========================="
echo ""

# Check if Tailscale is installed
if ! command -v tailscale &> /dev/null; then
  echo "Tailscale is not installed"
  exit 0
fi

# Status
echo "Status:"
echo "-------"
tailscale status 2>/dev/null || echo "  Not connected or not running"
echo ""

# Tailscale IP
echo "Tailscale IPs:"
echo "--------------"
tailscale ip 2>/dev/null | while read ip; do
  echo "  - $ip"
done
echo ""

# Peers
echo "Connected Peers:"
echo "----------------"
tailscale status 2>/dev/null | grep -E "^#|^.*:.*\." | head -20
echo ""

# Exit Node
echo "Exit Node:"
echo "----------"
EXIT_NODE=$(tailscale status 2>/dev/null | grep -o "exit node .*" | cut -d':' -f2 | xargs)
if [ -n "$EXIT_NODE" ]; then
  echo "  $EXIT_NODE"
else
  echo "  No exit node configured"
fi
echo ""

# Version
echo "Version:"
echo "--------"
tailscale version 2>/dev/null | head -1
```

### update.sh

```shell
#!/bin/bash
# Update system packages

# Usage: ./update.sh [--dry-run]

DRY_RUN=false
if [ "$1" = "--dry-run" ]; then
  DRY_RUN=true
  echo "🔍 DRY RUN MODE - No changes will be made"
  echo "=========================================="
  echo ""
fi

echo "🔄 System Update"
echo "=================="
echo ""

# Check for sudo (skip in dry-run mode)
if [ "$DRY_RUN" = false ]; then
  if [ "$EUID" -ne 0 ]; then
    echo "⚠️  This script requires sudo privileges"
    echo ""
    read -p "Continue with sudo? [y/N] " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
      exit 1
    fi
    SUDO="sudo"
  else
    SUDO=""
  fi
else
  # In dry-run mode, we need sudo for read operations
  SUDO="sudo"
fi

# Update package lists
echo "Updating package lists..."
$SUDO apt update

# Show upgradable packages
echo ""
echo "Upgradable packages:"
echo "--------------------"
$SUDO apt list --upgradable 2>/dev/null | grep -v "^Listing" | head -20

# Count packages
COUNT=$($SUDO apt list --upgradable 2>/dev/null | grep -v "^Listing" | wc -l)

if [ "$COUNT" -eq 0 ]; then
  echo ""
  echo "✅ System is up to date!"
  exit 0
fi

echo ""
echo "Found $COUNT upgradable package(s)"
echo ""

# Exit early in dry run mode
if [ "$DRY_RUN" = true ]; then
  echo "🔍 Dry run complete. These packages would be updated."
  echo "   Run without --dry-run to apply updates."
  exit 0
fi

# Ask for confirmation
read -p "Proceed with upgrade? [y/N] " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
  echo "Upgrade cancelled."
  exit 0
fi

# Perform upgrade
echo ""
echo "Upgrading packages..."
echo "--------------------"
$SUDO apt upgrade -y

echo ""
echo "✅ Update complete!"

# Show if reboot is needed
if [ -f /var/run/reboot-required ]; then
  echo ""
  echo "⚠️  A reboot is required!"
  echo "   Run: ./skill.sh reboot"
else
  echo ""
  echo "✅ No reboot required"
fi
```

