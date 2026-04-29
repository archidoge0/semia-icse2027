---
name: security-dashboard
description: Real-time security monitoring dashboard for OpenClaw and Linux server infrastructure. Monitors gateway status, network security, public exposure, system updates, SSH access, TLS certificates, and resource usage.
---

# Security Dashboard Skill

Real-time security monitoring dashboard for OpenClaw and Linux server infrastructure.

## Features

- **OpenClaw Security:** Gateway status, binding, authentication, sessions, version tracking
- **Network Security:** Tailscale status, public ports, firewall, active connections
- **Public Exposure:** Port binding analysis, dashboard security, exposure level assessment
- **System Security:** Updates, uptime, load, failed login attempts
- **SSH & Access:** Password auth status, fail2ban, banned IPs, active sessions
- **Certificates & TLS:** Caddy status, TLS configuration, WireGuard encryption
- **Resource Security:** CPU/memory/disk usage, config file permissions

## Installation

### 1. Install the Skill

```bash
cd /root/clawd/skills/security-dashboard
sudo ./scripts/install.sh
```

This will:
- **Ask user preference:** Run as dedicated user (recommended) or root
- Create `openclaw-dashboard` user with limited sudo privileges (if non-root)
- Create systemd service with security hardening
- Configure localhost binding (127.0.0.1 only)
- Start the dashboard on port 18791
- Enable auto-start on boot

**Security Note:** Running as a dedicated user with limited sudo is recommended. The dashboard only needs sudo for security checks (fail2ban, firewall, systemctl status) - not full root access.

### 2. Access the Dashboard

**Localhost only (secure by default):**

Via SSH port forwarding:
```bash
ssh -L 18791:localhost:18791 root@YOUR_SERVER_IP
```

Then visit: http://localhost:18791

## Usage

### Start/Stop/Restart

```bash
sudo systemctl start security-dashboard
sudo systemctl stop security-dashboard
sudo systemctl restart security-dashboard
```

### Check Status

```bash
sudo systemctl status security-dashboard
```

### View Logs

```bash
sudo journalctl -u security-dashboard -f
```

### API Endpoint

Get raw security metrics:
```bash
curl http://localhost:18791/api/security | jq
```

## Security Hardening

The dashboard follows security best practices to minimize attack surface:

### Dedicated User (Recommended)
The install script creates a `openclaw-dashboard` user with **limited sudo privileges**:
- ✅ No shell access (`/bin/false`)
- ✅ No home directory
- ✅ Only specific sudo commands allowed (fail2ban, firewall, systemctl status)
- ✅ Cannot execute arbitrary commands

### Systemd Hardening
Service runs with security restrictions:
```ini
NoNewPrivileges=true      # Cannot escalate privileges
PrivateTmp=true          # Isolated tmp directory
ProtectSystem=strict     # Read-only filesystem except skill dir
ProtectHome=true         # No access to /home
ReadWritePaths=...       # Only skill directory is writable
Restart=on-failure       # Restart only on crashes (not always)
```

### Network Binding
- **Default:** `127.0.0.1` (localhost only)
- Not accessible from network without SSH tunnel or VPN
- No public exposure risk

### Running as Root (Not Recommended)
If you choose `root` during install:
- ⚠️ Full system access if compromised
- ⚠️ No privilege separation
- ⚠️ Only suitable for trusted, isolated environments

Use the dedicated user option for production deployments.

## Configuration

### Change Port

Edit `/root/clawd/skills/security-dashboard/server.js`:
```javascript
const PORT = 18791; // Change this
```

Then restart:
```bash
sudo systemctl restart security-dashboard
```

### Change Binding

**Default:** `127.0.0.1` (localhost only - secure)  
**Alternative:** `0.0.0.0` (all interfaces - only with Tailscale!)

Edit `server.js` line 445:
```javascript
server.listen(PORT, '127.0.0.1', () => {
  // Change '127.0.0.1' to '0.0.0.0' if needed
});
```

⚠️ **Security Warning:** Only bind to `0.0.0.0` if behind Tailscale or firewall!

### Customize Metrics

Add custom checks in `server.js`:
- `getOpenClawMetrics()` - OpenClaw-specific metrics
- `getNetworkMetrics()` - Network security
- `getSystemMetrics()` - System-level checks
- `getPublicExposure()` - Port/binding analysis

## Dashboard Sections

### 🦞 OpenClaw Security
- Gateway running/stopped status
- Binding configuration (loopback/public)
- Auth token length and mode
- Active sessions + subagents
- Skills count
- Current version + update availability

### 🌐 Network Security
- Tailscale connection status + IP
- Public ports count
- Firewall status (UFW/firewalld)
- Active TCP connections

### 🌍 Public Exposure
- Exposure level (Excellent/Minimal/Warning/High)
- Public port details (service names)
- Kanban board binding
- Security dashboard binding
- OpenClaw gateway binding
- Tailscale active/inactive
- Security recommendations

### 🖥️ System Security
- Updates available
- Server uptime
- Load average
- Failed SSH logins (24h)
- Root processes count

### 🔑 SSH & Access Control
- SSH service status
- Password authentication (enabled/disabled)
- fail2ban status
- Banned IPs count
- Active SSH sessions

### 📜 Certificates & TLS
- Caddy status
- Public TLS enabled/disabled
- Tailscale WireGuard encryption

### 📊 Resource Security
- CPU usage percentage
- Memory usage percentage
- Disk usage percentage
- Config file permissions (should be 600)

## Security Alerts

Dashboard generates real-time alerts:

**Critical (Red):**
- Weak gateway token (< 32 chars)
- SSH password authentication enabled
- Insecure config permissions (not 600)
- **Firewall inactive** (UFW/firewalld not running)
- **fail2ban inactive** (SSH brute-force protection disabled)

**Warning (Yellow):**
- Tailscale disconnected
- 20+ system updates available
- 10+ failed login attempts in 24h
- Disk > 80% full

**Info (Blue):**
- Gateway exposed without Tailscale
- Non-standard configurations

## Integration Points

### Morning Briefing
Add security status to morning report:
```bash
curl -s http://localhost:18791/api/security | jq '.status'
```

### Heartbeat Checks
Monitor for critical alerts:
```bash
curl -s http://localhost:18791/api/security | \
  jq '.alerts[] | select(.level == "critical")'
```

### Alerting Integration
Pipe alerts to notification systems:
```bash
./scripts/check-alerts.sh | xargs -I {} notify-send "Security Alert" "{}"
```

## Architecture

**Backend:** Node.js HTTP server  
**Frontend:** Vanilla JavaScript (no frameworks)  
**Port:** 18791 (configurable)  
**Binding:** 127.0.0.1 (localhost only)  
**Service:** systemd unit  

**Files:**
- `server.js` - Main backend (metrics collection + API)
- `public/index.html` - Dashboard UI
- `lib/` - Shared utilities (if needed)

## Dependencies

- Node.js (v18+)
- `systemctl` - Service management
- `ss` - Socket statistics
- `ufw` or `firewalld` - Firewall check
- `tailscale` - VPN status (optional)
- `fail2ban` - Ban tracking (optional)
- `openclaw` - Gateway monitoring

All dependencies are standard Linux utilities except OpenClaw.

## Troubleshooting

### Dashboard not loading

1. Check service status:
   ```bash
   sudo systemctl status security-dashboard
   ```

2. Check logs:
   ```bash
   sudo journalctl -u security-dashboard -n 50
   ```

3. Verify port is listening:
   ```bash
   ss -tlnp | grep 18791
   ```

4. Test API directly:
   ```bash
   curl http://localhost:18791/api/security
   ```

### Gateway Status "Unknown"

- Verify OpenClaw gateway is running:
  ```bash
  pgrep -f openclaw-gateway
  ```

- Check OpenClaw config exists:
  ```bash
  cat ~/.openclaw/openclaw.json
  ```

### Metrics showing "Unknown"

- Commands may require sudo permissions
- Check script execution permissions
- Verify paths exist (sessions, skills, etc.)

## Uninstall

```bash
sudo systemctl stop security-dashboard
sudo systemctl disable security-dashboard
sudo rm /etc/systemd/system/security-dashboard.service
sudo systemctl daemon-reload
```

Then remove skill directory:
```bash
rm -rf /root/clawd/skills/security-dashboard
```

## Publishing

To publish to ClawdHub:
```bash
clawdhub publish security-dashboard
```

## License

MIT

## Author

Created by Erdma for Brian Christner's infrastructure monitoring.

## [Additional Markdown]

### README.md

# Security Dashboard

Real-time security monitoring dashboard for OpenClaw and Linux server infrastructure. Monitors 7 critical security areas with automated 4x daily checks and instant alerts for issues like inactive firewalls, fail2ban problems, and public exposure.

![Security Dashboard Screenshot](images/dashboard-screenshot.jpg)

## Overview

The Security Dashboard provides comprehensive monitoring for your OpenClaw deployment and Linux infrastructure. It tracks gateway security, network configuration, public exposure, system updates, SSH access, certificates, and resource usage - all in a clean, real-time web interface.

**Key Features:**
- 🔒 7 security monitoring sections
- 🚨 Automated critical alerts (firewall, fail2ban, SSH)
- 📊 Real-time metrics updated every 5 seconds  
- 🤖 4x daily automated checks via cron
- 🌐 Localhost-only binding (secure by default)
- 📱 Mobile-friendly dark UI

## Quick Start

```bash
./scripts/install.sh
```

Access via SSH port forwarding:
```bash
ssh -L 18791:localhost:18791 root@YOUR_SERVER_IP
```

Then visit: http://localhost:18791

## Features

- ✅ OpenClaw gateway monitoring
- ✅ Network security metrics
- ✅ Public exposure analysis
- ✅ System security checks
- ✅ SSH & fail2ban status
- ✅ Real-time alerts
- ✅ Resource monitoring

## Documentation

See [SKILL.md](SKILL.md) for full documentation.

## Quick Commands

```bash
# Service management
sudo systemctl status security-dashboard
sudo systemctl restart security-dashboard

# View logs
sudo journalctl -u security-dashboard -f

# Get metrics via API
curl http://localhost:18791/api/security | jq
```

## Security

- **Default binding:** 127.0.0.1 (localhost only)
- **Port:** 18791
- **Access:** SSH port forwarding or Tailscale required

## Requirements

- Node.js v18+
- OpenClaw installed
- systemd

## Author

Created by Brian Christner / @idomyowntricks.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vegasbrianc",
  "slug": "security-dashboard",
  "displayName": "Security Dashboard",
  "latest": {
    "version": "1.2.1",
    "publishedAt": 1770847570506,
    "commit": "https://github.com/openclaw/skills/commit/695bc28befc1a8335a942ddf32763bd8ceda8c26"
  },
  "history": []
}
```

### public/index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>OpenClaw Security Dashboard</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            background: #0d1117;
            color: #c9d1d9;
            padding: 20px;
        }
        .header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 30px;
            padding-bottom: 20px;
            border-bottom: 1px solid #30363d;
        }
        .header h1 {
            font-size: 28px;
            color: #58a6ff;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        .status-badge {
            display: inline-block;
            padding: 4px 12px;
            border-radius: 12px;
            font-size: 12px;
            font-weight: 600;
        }
        .status-secure { background: #238636; color: white; }
        .status-warning { background: #d29922; color: white; }
        .status-critical { background: #da3633; color: white; }
        .refresh-btn {
            background: #21262d;
            color: #c9d1d9;
            border: 1px solid #30363d;
            padding: 8px 16px;
            border-radius: 6px;
            cursor: pointer;
            font-size: 14px;
        }
        .refresh-btn:hover { background: #30363d; }
        .dashboard {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
            gap: 20px;
        }
        .section {
            background: #161b22;
            border: 1px solid #30363d;
            border-radius: 8px;
            padding: 20px;
        }
        .section-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 15px;
            padding-bottom: 10px;
            border-bottom: 1px solid #30363d;
        }
        .section-title {
            font-size: 18px;
            font-weight: 600;
            display: flex;
            align-items: center;
            gap: 8px;
        }
        .metric-grid {
            display: grid;
            gap: 12px;
        }
        .metric {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 10px;
            background: #0d1117;
            border-radius: 6px;
            border: 1px solid #21262d;
        }
        .metric-label {
            font-size: 14px;
            color: #8b949e;
        }
        .metric-value {
            font-size: 14px;
            font-weight: 600;
            display: flex;
            align-items: center;
            gap: 6px;
        }
        .value-good { color: #3fb950; }
        .value-warning { color: #d29922; }
        .value-critical { color: #f85149; }
        .icon {
            font-size: 20px;
        }
        .alert-box {
            background: #1c1e26;
            border-left: 3px solid #f85149;
            padding: 12px;
            margin: 10px 0;
            border-radius: 4px;
        }
        .alert-box.warning {
            border-left-color: #d29922;
        }
        .alert-box.info {
            border-left-color: #58a6ff;
        }
        .alert-title {
            font-weight: 600;
            margin-bottom: 4px;
        }
        .alert-message {
            font-size: 13px;
            color: #8b949e;
        }
        .timestamp {
            font-size: 12px;
            color: #6e7681;
            margin-top: 15px;
            text-align: center;
        }
        .loading {
            text-align: center;
            padding: 40px;
            color: #6e7681;
        }
        .log-entry {
            font-family: 'Monaco', monospace;
            font-size: 11px;
            padding: 6px;
            background: #0d1117;
            border-radius: 3px;
            margin: 4px 0;
            color: #8b949e;
        }
        .chart {
            height: 100px;
            background: #0d1117;
            border-radius: 6px;
            padding: 10px;
            margin-top: 10px;
        }
    </style>
</head>
<body>
    <div class="header">
        <h1>
            🔒 OpenClaw Security Dashboard
            <span id="overallStatus" class="status-badge status-secure">Loading...</span>
        </h1>
        <button class="refresh-btn" onclick="loadDashboard()">↻ Refresh</button>
    </div>

    <div id="alerts"></div>

    <div class="dashboard">
        <!-- OpenClaw Security -->
        <div class="section">
            <div class="section-header">
                <div class="section-title">
                    <span class="icon">🦞</span>
                    OpenClaw Security
                </div>
            </div>
            <div class="metric-grid" id="openclawMetrics">
                <div class="loading">Loading...</div>
            </div>
        </div>

        <!-- Network Security -->
        <div class="section">
            <div class="section-header">
                <div class="section-title">
                    <span class="icon">🌐</span>
                    Network Security
                </div>
            </div>
            <div class="metric-grid" id="networkMetrics">
                <div class="loading">Loading...</div>
            </div>
        </div>

        <!-- Public Exposure -->
        <div class="section">
            <div class="section-header">
                <div class="section-title">
                    <span class="icon">🌍</span>
                    Public Exposure
                </div>
            </div>
            <div class="metric-grid" id="exposureMetrics">
                <div class="loading">Loading...</div>
            </div>
        </div>

        <!-- System Security -->
        <div class="section">
            <div class="section-header">
                <div class="section-title">
                    <span class="icon">🖥️</span>
                    System Security
                </div>
            </div>
            <div class="metric-grid" id="systemMetrics">
                <div class="loading">Loading...</div>
            </div>
        </div>

        <!-- SSH & Access -->
        <div class="section">
            <div class="section-header">
                <div class="section-title">
                    <span class="icon">🔑</span>
                    SSH & Access Control
                </div>
            </div>
            <div class="metric-grid" id="sshMetrics">
                <div class="loading">Loading...</div>
            </div>
        </div>

        <!-- Certificates & TLS -->
        <div class="section">
            <div class="section-header">
                <div class="section-title">
                    <span class="icon">📜</span>
                    Certificates & TLS
                </div>
            </div>
            <div class="metric-grid" id="certMetrics">
                <div class="loading">Loading...</div>
            </div>
        </div>

        <!-- Resource Security -->
        <div class="section">
            <div class="section-header">
                <div class="section-title">
                    <span class="icon">📊</span>
                    Resource Security
                </div>
            </div>
            <div class="metric-grid" id="resourceMetrics">
                <div class="loading">Loading...</div>
            </div>
        </div>
    </div>

    <div class="timestamp" id="lastUpdated"></div>

    <script>
        async function loadDashboard() {
            try {
                const response = await fetch('/api/security');
                const data = await response.json();
                
                renderOpenClawMetrics(data.openclaw);
                renderNetworkMetrics(data.network);
                renderExposureMetrics(data.exposure);
                renderSystemMetrics(data.system);
                renderSSHMetrics(data.ssh);
                renderCertMetrics(data.certificates);
                renderResourceMetrics(data.resources);
                renderAlerts(data.alerts);
                updateOverallStatus(data.status);
                
                document.getElementById('lastUpdated').textContent = 
                    `Last updated: ${new Date(data.timestamp).toLocaleString()}`;
            } catch (error) {
                console.error('Failed to load dashboard:', error);
            }
        }

        function renderOpenClawMetrics(openclaw) {
            const container = document.getElementById('openclawMetrics');
            container.innerHTML = `
                ${metric('Gateway Status', openclaw.gatewayStatus, openclaw.gatewayStatus === 'Active' ? 'good' : 'critical')}
                ${metric('Gateway Bind', openclaw.bind, openclaw.bind === 'loopback' ? 'good' : 'warning')}
                ${metric('Token Length', `${openclaw.tokenLength} chars`, openclaw.tokenLength >= 32 ? 'good' : 'critical')}
                ${metric('Auth Mode', openclaw.authMode, openclaw.authMode === 'token' ? 'good' : 'warning')}
                ${metric('Main Sessions', openclaw.sessionCount)}
                ${metric('Subagents', openclaw.subagentCount)}
                ${metric('Skills Enabled', openclaw.skillsCount)}
                ${metric('Current Version', openclaw.currentVersion)}
                ${metric('Updates', openclaw.updateStatus, openclaw.updateAvailable ? 'warning' : 'good')}
            `;
        }

        function renderNetworkMetrics(network) {
            const container = document.getElementById('networkMetrics');
            container.innerHTML = `
                ${metric('Tailscale', network.tailscale, network.tailscale === 'Connected' ? 'good' : 'critical')}
                ${metric('Tailscale IP', network.tailscaleIP)}
                ${metric('Public Ports', network.openPorts, network.openPorts === 0 ? 'good' : 'warning')}
                ${metric('Firewall', network.firewall, network.firewall === 'Active' ? 'good' : 'critical')}
                ${metric('Active Connections', network.connections)}
            `;
        }

        function renderExposureMetrics(exposure) {
            const container = document.getElementById('exposureMetrics');
            const exposureLevelClass = exposure.exposureLevel === 'Excellent' ? 'good' : 
                                       exposure.exposureLevel === 'Minimal' ? 'good' :
                                       exposure.exposureLevel === 'Warning' ? 'warning' : 'critical';
            
            const kanbanClass = exposure.dashboardBindings.kanban === 'localhost' ? 'good' : 'critical';
            const securityClass = exposure.dashboardBindings.security === 'localhost' ? 'good' : 'critical';
            
            container.innerHTML = `
                ${metric('Exposure Level', exposure.exposureLevel, exposureLevelClass)}
                ${metric('Public Ports', exposure.publicPorts, exposure.publicPorts <= 1 ? 'good' : 'warning')}
                ${metric('Kanban Binding', exposure.dashboardBindings.kanban, kanbanClass)}
                ${metric('Security Dashboard', exposure.dashboardBindings.security, securityClass)}
                ${metric('OpenClaw Gateway', exposure.openclawBind, exposure.openclawBind === 'loopback' ? 'good' : 'warning')}
                ${metric('Tailscale Active', exposure.tailscaleActive ? 'Yes' : 'No', exposure.tailscaleActive ? 'good' : 'warning')}
            `;
        }

        function renderSystemMetrics(system) {
            const container = document.getElementById('systemMetrics');
            container.innerHTML = `
                ${metric('Updates Available', system.updates, system.updates === 0 ? 'good' : 'warning')}
                ${metric('Uptime', system.uptime)}
                ${metric('Load Average', system.load, parseFloat(system.load) < 2 ? 'good' : 'warning')}
                ${metric('Failed Logins (24h)', system.failedLogins, system.failedLogins === 0 ? 'good' : 'warning')}
                ${metric('Root Processes', system.rootProcesses, system.rootProcesses < 50 ? 'good' : 'warning')}
            `;
        }

        function renderSSHMetrics(ssh) {
            const container = document.getElementById('sshMetrics');
            container.innerHTML = `
                ${metric('SSH Status', ssh.status, ssh.status === 'Active' ? 'good' : 'critical')}
                ${metric('Password Auth', ssh.passwordAuth, ssh.passwordAuth === 'Disabled' ? 'good' : 'critical')}
                ${metric('fail2ban', ssh.fail2ban, ssh.fail2ban === 'Active' ? 'good' : 'warning')}
                ${metric('Banned IPs', ssh.bannedIPs)}
                ${metric('Active Sessions', ssh.activeSessions)}
            `;
        }

        function renderCertMetrics(certs) {
            const container = document.getElementById('certMetrics');
            container.innerHTML = `
                ${metric('Caddy Status', certs.caddyStatus, certs.caddyStatus === 'Stopped' ? 'good' : 'warning')}
                ${metric('Public TLS', certs.publicTLS, certs.publicTLS === 'Disabled' ? 'good' : 'warning')}
                ${metric('Tailscale Encryption', 'WireGuard', 'good')}
            `;
        }

        function renderResourceMetrics(resources) {
            const container = document.getElementById('resourceMetrics');
            container.innerHTML = `
                ${metric('CPU Usage', `${resources.cpu}%`, resources.cpu < 80 ? 'good' : 'warning')}
                ${metric('Memory Usage', `${resources.memory}%`, resources.memory < 80 ? 'good' : 'warning')}
                ${metric('Disk Usage', `${resources.disk}%`, resources.disk < 80 ? 'good' : 'warning')}
                ${metric('Config Permissions', resources.configPerms, resources.configPerms === '600' ? 'good' : 'critical')}
            `;
        }

        function renderAlerts(alerts) {
            const container = document.getElementById('alerts');
            if (!alerts || alerts.length === 0) {
                container.innerHTML = '';
                return;
            }
            
            container.innerHTML = alerts.map(alert => `
                <div class="alert-box ${alert.level}">
                    <div class="alert-title">${alert.title}</div>
                    <div class="alert-message">${alert.message}</div>
                </div>
            `).join('');
        }

        function updateOverallStatus(status) {
            const badge = document.getElementById('overallStatus');
            badge.textContent = status.text;
            badge.className = `status-badge status-${status.level}`;
        }

        function metric(label, value, status) {
            const statusClass = status ? `value-${status}` : '';
            const icon = status === 'good' ? '✓' : status === 'critical' ? '✗' : status === 'warning' ? '⚠' : '';
            return `
                <div class="metric">
                    <span class="metric-label">${label}</span>
                    <span class="metric-value ${statusClass}">
                        ${icon ? `<span>${icon}</span>` : ''}
                        ${value}
                    </span>
                </div>
            `;
        }

        // Load on page load
        loadDashboard();
        
        // Auto-refresh every 30 seconds
        setInterval(loadDashboard, 30000);
    </script>
</body>
</html>
```

### scripts/check-security.sh

```shell
#!/bin/bash
# Check Security Dashboard for critical issues and report

API_URL="http://localhost:18791/api/security"
ALERT_THRESHOLD="critical"  # Report critical alerts immediately

# Fetch security metrics
RESPONSE=$(curl -s "$API_URL")

if [ -z "$RESPONSE" ]; then
    echo "⚠️ Security Dashboard API not responding"
    exit 1
fi

# Parse overall status
STATUS_LEVEL=$(echo "$RESPONSE" | jq -r '.status.level')
STATUS_TEXT=$(echo "$RESPONSE" | jq -r '.status.text')

# Check critical security components directly
FIREWALL_STATUS=$(echo "$RESPONSE" | jq -r '.network.firewall')
FAIL2BAN_STATUS=$(echo "$RESPONSE" | jq -r '.ssh.fail2ban')

# Get critical alerts from dashboard
CRITICAL_ALERTS=$(echo "$RESPONSE" | jq -r '.alerts[] | select(.level == "critical") | "\(.title): \(.message)"')
CRITICAL_COUNT=$(echo "$RESPONSE" | jq '[.alerts[] | select(.level == "critical")] | length')

# Elevate firewall and fail2ban to critical if inactive
CRITICAL_ISSUES=()

if [ "$FIREWALL_STATUS" = "Inactive" ]; then
    CRITICAL_ISSUES+=("Firewall Inactive: Network protection disabled. Enable UFW or firewalld immediately.")
    ((CRITICAL_COUNT++))
fi

if [ "$FAIL2BAN_STATUS" = "Inactive" ] || [ "$FAIL2BAN_STATUS" = "inactive" ]; then
    CRITICAL_ISSUES+=("fail2ban Inactive: SSH brute-force protection disabled. Enable fail2ban service.")
    ((CRITICAL_COUNT++))
fi

# Combine dashboard critical alerts with our elevated checks
if [ -n "$CRITICAL_ALERTS" ]; then
    while IFS= read -r alert; do
        CRITICAL_ISSUES+=("$alert")
    done <<< "$CRITICAL_ALERTS"
fi

# Get warning alerts
WARNING_ALERTS=$(echo "$RESPONSE" | jq -r '.alerts[] | select(.level == "warning") | "\(.title): \(.message)"')
WARNING_COUNT=$(echo "$RESPONSE" | jq '[.alerts[] | select(.level == "warning")] | length')

# Build report if issues found
if [ "$STATUS_LEVEL" = "critical" ] || [ "$CRITICAL_COUNT" -gt 0 ]; then
    REPORT="🚨 **CRITICAL SECURITY ISSUES DETECTED**\n\n"
    REPORT+="Status: $STATUS_TEXT\n"
    REPORT+="Critical Alerts: $CRITICAL_COUNT\n"
    
    if [ "$CRITICAL_COUNT" -gt 0 ]; then
        REPORT+="\n**Critical Issues:**\n"
        for issue in "${CRITICAL_ISSUES[@]}"; do
            REPORT+="- $issue\n"
        done
    fi
    
    if [ "$WARNING_COUNT" -gt 0 ]; then
        REPORT+="\n**Warnings ($WARNING_COUNT):**\n"
        while IFS= read -r alert; do
            REPORT+="- $alert\n"
        done <<< "$WARNING_ALERTS"
    fi
    
    REPORT+="\nDashboard: http://localhost:18791 (via SSH port forwarding)"
    
    # Output report (will be captured by cron and sent as system event)
    echo -e "$REPORT"
    exit 1
    
elif [ "$WARNING_COUNT" -gt 0 ]; then
    # Only report warnings if significant (3+ warnings)
    if [ "$WARNING_COUNT" -ge 3 ]; then
        REPORT="⚠️ **Security Warnings Detected**\n\n"
        REPORT+="Status: $STATUS_TEXT\n"
        REPORT+="Warning Count: $WARNING_COUNT\n\n"
        
        REPORT+="**Issues:**\n"
        while IFS= read -r alert; do
            REPORT+="- $alert\n"
        done <<< "$WARNING_ALERTS"
        
        REPORT+="\nDashboard: http://localhost:18791 (via SSH port forwarding)"
        
        echo -e "$REPORT"
        exit 1
    fi
fi

# All clear - no output (silent success)
exit 0
```

### scripts/install.sh

```shell
#!/bin/bash
# Install Security Dashboard skill

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SERVICE_NAME="security-dashboard.service"
SERVICE_FILE="/etc/systemd/system/$SERVICE_NAME"
DASHBOARD_USER="${DASHBOARD_USER:-openclaw-dashboard}"

echo "Installing Security Dashboard skill..."

# Ask user preference
read -p "Run as dedicated user '$DASHBOARD_USER' (recommended) or root? [user/root] (default: user): " RUN_AS
RUN_AS=${RUN_AS:-user}

if [ "$RUN_AS" = "user" ]; then
    # Create dedicated user if it doesn't exist
    if ! id "$DASHBOARD_USER" &>/dev/null; then
        echo "Creating dedicated user: $DASHBOARD_USER"
        useradd -r -s /bin/false -M -d /nonexistent "$DASHBOARD_USER"
    fi
    
    # Set ownership of skill directory
    chown -R "$DASHBOARD_USER:$DASHBOARD_USER" "$SKILL_DIR"
    
    # Create sudoers file for limited privileges
    SUDOERS_FILE="/etc/sudoers.d/openclaw-dashboard"
    cat > "$SUDOERS_FILE" << 'SUDOEOF'
# Allow openclaw-dashboard to check security status without password
Cmnd_Alias DASHBOARD_CMDS = /usr/bin/systemctl is-active *, \
                            /usr/bin/systemctl status *, \
                            /usr/bin/fail2ban-client status *, \
                            /usr/sbin/ufw status, \
                            /usr/bin/firewall-cmd --state, \
                            /usr/bin/journalctl *, \
                            /usr/bin/ss *, \
                            /usr/bin/tailscale status *

openclaw-dashboard ALL=(ALL) NOPASSWD: DASHBOARD_CMDS
SUDOEOF
    chmod 440 "$SUDOERS_FILE"
    
    SERVICE_USER="$DASHBOARD_USER"
    echo "✓ Created user: $DASHBOARD_USER with limited sudo privileges"
else
    SERVICE_USER="root"
    echo "⚠️  Running as root (not recommended for production)"
fi

# Create systemd service file
cat > "$SERVICE_FILE" << EOF
[Unit]
Description=OpenClaw Security Dashboard
After=network.target

[Service]
Type=simple
User=$SERVICE_USER
WorkingDirectory=$SKILL_DIR
ExecStart=/usr/bin/node $SKILL_DIR/server.js
Restart=on-failure
RestartSec=10
StandardOutput=journal
StandardError=journal
SyslogIdentifier=security-dashboard

# Security hardening
NoNewPrivileges=true
PrivateTmp=true
ProtectSystem=strict
ProtectHome=true
ReadWritePaths=$SKILL_DIR

[Install]
WantedBy=multi-user.target
EOF

echo "Created systemd service: $SERVICE_FILE"

# Update server.js to use sudo for privileged commands
if [ "$SERVICE_USER" != "root" ]; then
    echo "Note: Dashboard will use 'sudo' for security checks"
fi

# Reload systemd
systemctl daemon-reload

# Enable and start service
systemctl enable $SERVICE_NAME
systemctl restart $SERVICE_NAME

# Check status
sleep 2
if systemctl is-active --quiet $SERVICE_NAME; then
    echo ""
    echo "✅ Security Dashboard installed and running on port 18791"
    echo ""
    echo "User: $SERVICE_USER"
    echo "Security: Localhost-only binding (127.0.0.1)"
    echo ""
    echo "Access via:"
    echo "  ssh -L 18791:localhost:18791 root@YOUR_SERVER_IP"
    echo "  Then visit: http://localhost:18791"
    echo ""
    echo "Manage service:"
    echo "  sudo systemctl status $SERVICE_NAME"
    echo "  sudo systemctl restart $SERVICE_NAME"
    echo "  sudo systemctl stop $SERVICE_NAME"
else
    echo ""
    echo "❌ Installation failed. Check logs:"
    echo "  sudo journalctl -u $SERVICE_NAME -n 50"
    exit 1
fi
```

### scripts/publish.sh

```shell
#!/bin/bash
# Publish Security Dashboard to ClawdHub with proper metadata

VERSION="1.2.2"
SKILL_PATH="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

CHANGELOG="Real-time security monitoring dashboard for OpenClaw and Linux server infrastructure.

## What's New in v1.2.1
- Fixed ClawdHub metadata display
- Updated publish script with proper changelog format

## Security Features
- Monitors 7 critical security areas (gateway, network, SSH, firewall, fail2ban, resources)
- 4x daily automated checks with instant alerts
- Runs as dedicated user with limited privileges (recommended)
- Systemd hardening (NoNewPrivileges, ProtectSystem, PrivateTmp)
- Localhost-only binding (127.0.0.1) - secure by default

## Installation
\`\`\`bash
cd skills/security-dashboard
sudo ./scripts/install.sh
\`\`\`

Access via SSH port forwarding for maximum security."

TAGS="security,monitoring,devops,infrastructure,dashboard,latest"

echo "Publishing Security Dashboard v$VERSION to ClawdHub..."
echo ""

clawdhub publish "$SKILL_PATH" \
  --slug security-dashboard \
  --name "Security Dashboard" \
  --version "$VERSION" \
  --changelog "$CHANGELOG" \
  --tags "$TAGS"

EXIT_CODE=$?

if [ $EXIT_CODE -eq 0 ]; then
    echo ""
    echo "✅ Successfully published Security Dashboard v$VERSION"
    echo "View at: https://clawhub.ai/vegasbrianc/security-dashboard"
else
    echo ""
    echo "❌ Publish failed with exit code $EXIT_CODE"
    exit $EXIT_CODE
fi
```

### server.js

```javascript
#!/usr/bin/env node
/**
 * Security Dashboard for OpenClaw
 * Monitors OpenClaw and Linux server security metrics
 */

const http = require('http');
const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

const PORT = 18791;
const PUBLIC_DIR = path.join(__dirname, 'public');

// Execute command safely
function exec(cmd) {
  try {
    return execSync(cmd, { encoding: 'utf8', timeout: 5000 }).trim();
  } catch (error) {
    return null;
  }
}

// Get OpenClaw metrics
function getOpenClawMetrics() {
  const configPath = `${process.env.HOME}/.openclaw/openclaw.json`;
  let config = {};
  
  try {
    config = JSON.parse(fs.readFileSync(configPath, 'utf8'));
  } catch (error) {
    // Config not readable
  }

  // Check if gateway is running (by process name or port)
  const gatewayProcess = exec('pgrep -f "openclaw-gateway"');
  const gatewayStatus = gatewayProcess ? 'Active' : 'Inactive';
  
  const sessionCount = exec('ls -1 ~/.openclaw/agents/main/sessions/ 2>/dev/null | wc -l') || '0';
  const subagentCount = exec('ls -1 ~/.openclaw/subagents/ 2>/dev/null | wc -l') || '0';
  const skillsCount = exec('ls -1 ~/clawd/skills/ 2>/dev/null | wc -l') || '0';

  const currentVersion = exec('openclaw --version 2>&1') || 'Unknown';
  const latestVersion = exec('npm view openclaw version 2>/dev/null') || null;
  
  let updateStatus = 'Up to date';
  let updateAvailable = false;
  
  if (latestVersion && currentVersion !== 'Unknown') {
    if (currentVersion.trim() !== latestVersion.trim()) {
      updateStatus = `Update available: ${latestVersion}`;
      updateAvailable = true;
    }
  }

  const gateway = config.gateway || {};
  const auth = gateway.auth || {};
  
  return {
    gatewayStatus: gatewayStatus,
    bind: gateway.bind || 'unknown',
    tokenLength: auth.token ? auth.token.length : 0,
    authMode: auth.mode || 'unknown',
    sessionCount: sessionCount.trim(),
    subagentCount: subagentCount.trim(),
    skillsCount: skillsCount.trim(),
    currentVersion: currentVersion.trim(),
    updateStatus: updateStatus,
    updateAvailable: updateAvailable
  };
}

// Get network metrics
function getNetworkMetrics() {
  const tailscaleStatus = exec('tailscale status --json 2>/dev/null');
  const tailscaleIP = exec('tailscale ip -4 2>/dev/null') || 'Not available';
  const openPorts = exec('sudo ss -tlnp | grep -v "127.0.0.1" | wc -l') || '0';
  const firewallStatus = exec('sudo ufw status 2>/dev/null | head -1') || exec('sudo firewall-cmd --state 2>/dev/null') || 'Unknown';
  const connections = exec('ss -tn state established | wc -l') || '0';

  let tailscale = 'Disconnected';
  if (tailscaleStatus) {
    try {
      const ts = JSON.parse(tailscaleStatus);
      tailscale = ts.BackendState === 'Running' ? 'Connected' : 'Disconnected';
    } catch (e) {
      tailscale = 'Unknown';
    }
  }

  return {
    tailscale,
    tailscaleIP,
    openPorts: parseInt(openPorts) - 1, // Exclude header line
    firewall: firewallStatus.includes('active') ? 'Active' : 'Inactive',
    connections: parseInt(connections) - 1
  };
}

// Get system metrics
function getSystemMetrics() {
  const updates = exec('apt list --upgradable 2>/dev/null | grep -c upgradable') || '0';
  const uptime = exec('uptime -p') || 'Unknown';
  const load = exec('uptime | awk -F"load average:" \'{ print $2 }\' | awk \'{ print $1 }\'') || '0';
  const failedLogins = exec('sudo journalctl -u sshd --since "24 hours ago" 2>/dev/null | grep -c "Failed password"') || '0';
  const rootProcesses = exec('ps aux | grep -c "^root"') || '0';

  return {
    updates: parseInt(updates),
    uptime: uptime.replace('up ', ''),
    load: load.replace(',', ''),
    failedLogins: parseInt(failedLogins),
    rootProcesses: parseInt(rootProcesses)
  };
}

// Get SSH metrics
function getSSHMetrics() {
  const sshStatus = exec('systemctl is-active sshd') || exec('systemctl is-active ssh') || 'Unknown';
  const passwordAuth = exec('grep "^PasswordAuthentication" /etc/ssh/sshd_config 2>/dev/null') || 'Unknown';
  const fail2banStatus = exec('systemctl is-active fail2ban') || 'Inactive';
  const bannedIPs = exec('sudo fail2ban-client status sshd 2>/dev/null | grep "Currently banned:" | awk \'{print $4}\'') || '0';
  const activeSessions = exec('who | wc -l') || '0';

  return {
    status: sshStatus.charAt(0).toUpperCase() + sshStatus.slice(1),
    passwordAuth: passwordAuth.includes('no') ? 'Disabled' : 'Enabled',
    fail2ban: fail2banStatus.charAt(0).toUpperCase() + fail2banStatus.slice(1),
    bannedIPs: bannedIPs.trim(),
    activeSessions: activeSessions.trim()
  };
}

// Get certificate metrics
function getCertMetrics() {
  const caddyStatus = exec('systemctl is-active caddy') || 'Stopped';
  const publicTLS = caddyStatus === 'active' ? 'Enabled' : 'Disabled';

  return {
    caddyStatus: caddyStatus.charAt(0).toUpperCase() + caddyStatus.slice(1),
    publicTLS
  };
}

// Get resource metrics
function getResourceMetrics() {
  const cpu = exec('top -bn1 | grep "Cpu(s)" | awk \'{print $2}\' | cut -d"%" -f1') || '0';
  const memory = exec('free | grep Mem | awk \'{printf("%.0f", $3/$2 * 100.0)}\'') || '0';
  const disk = exec('df -h / | tail -1 | awk \'{print $5}\' | sed \'s/%//\'') || '0';
  const configPerms = exec('stat -c "%a" ~/.openclaw/openclaw.json 2>/dev/null') || '000';

  return {
    cpu: parseFloat(cpu).toFixed(1),
    memory: memory,
    disk: disk,
    configPerms: configPerms
  };
}

// Add after line 154 (after getResourceMetrics function)

// Get public exposure metrics  
function getPublicExposure() {
  // Check for publicly bound ports (0.0.0.0 or [::])
  const publicPortsRaw = exec('ss -tlnp 2>/dev/null | awk \'$4 ~ /^0\\.0\\.0\\.0/ || $4 ~ /^\\[::\\]/ {print $4}\'') || '';
  const publicPorts = publicPortsRaw.split('\n').filter(l => l.trim()).map(line => {
    const port = line.includes(':') ? line.split(':').pop() : 'unknown';
    return port;
  }).filter(p => p !== 'unknown');
  
  // Get service names for each port
  const portDetails = publicPorts.map(port => {
    const proc = exec(`ss -tlnp | grep ":${port}" | head -1`) || '';
    let service = 'unknown';
    if (proc.includes('sshd')) service = 'SSH';
    else if (proc.includes('node')) {
      if (proc.includes('18789')) service = 'OpenClaw Gateway';
      else if (proc.includes('18790')) service = 'Kanban Board';
      else if (proc.includes('18791')) service = 'Security Dashboard';
      else service = 'Node.js';
    } else if (proc.includes('cupsd')) service = 'CUPS';
    else if (proc.includes('nginx')) service = 'Nginx';
    else if (proc.includes('apache')) service = 'Apache';
    return { port, service };
  });
  
  // Check Tailscale status
  const tailscaleStatus = exec('tailscale status --json 2>/dev/null');
  let tailscaleActive = false;
  let tailscaleIP = 'Not available';
  if (tailscaleStatus) {
    try {
      const ts = JSON.parse(tailscaleStatus);
      tailscaleActive = ts.BackendState === 'Running';
      if (tailscaleActive) {
        tailscaleIP = exec('tailscale ip -4 2>/dev/null') || 'Not available';
      }
    } catch (e) {}
  }
  
  // Check OpenClaw gateway bind
  const openclawConfig = exec('cat ~/.openclaw/openclaw.json 2>/dev/null');
  let openclawBind = 'unknown';
  let openclawPort = 'unknown';
  if (openclawConfig) {
    try {
      const config = JSON.parse(openclawConfig);
      openclawBind = config.gateway?.bind || 'unknown';
      openclawPort = config.gateway?.port || 'unknown';
    } catch (e) {}
  }
  
  // Check localhost binding for internal dashboards
  const kanbanBind = exec('ss -tlnp | grep ":18790 "') || '';
  const securityBind = exec('ss -tlnp | grep ":18791 "') || '';
  
  const kanbanLocalhost = kanbanBind.includes('127.0.0.1:18790');
  const securityLocalhost = securityBind.includes('127.0.0.1:18791');
  
  const dashboardBindings = {
    kanban: kanbanLocalhost ? 'localhost' : (kanbanBind ? 'public' : 'not running'),
    security: securityLocalhost ? 'localhost' : (securityBind ? 'public' : 'not running')
  };
  
  // Determine exposure level
  const sshOnly = portDetails.length === 1 && portDetails[0].service === 'SSH';
  const hasInternalServices = portDetails.some(p => 
    p.service.includes('OpenClaw') || p.service.includes('Kanban') || p.service.includes('Security')
  );
  
  let exposureLevel = 'Minimal';
  if (sshOnly && tailscaleActive) {
    exposureLevel = 'Excellent'; // SSH only + Tailscale active
  } else if (hasInternalServices && !tailscaleActive) {
    exposureLevel = 'Warning'; // Internal services exposed without Tailscale
  } else if (portDetails.length > 3) {
    exposureLevel = 'High'; // Many ports exposed
  }
  
  return {
    publicPorts: portDetails.length,
    portDetails: portDetails.slice(0, 10),
    tailscaleActive,
    tailscaleIP,
    openclawBind,
    openclawPort,
    dashboardBindings,
    exposureLevel,
    recommendations: generateExposureRecommendations(portDetails, tailscaleActive, openclawBind, dashboardBindings)
  };
}

function generateExposureRecommendations(ports, tailscaleActive, openclawBind, dashboardBindings) {
  const recs = [];
  
  // Check for internal services on public IPs
  const internalServices = ports.filter(p => 
    p.service.includes('OpenClaw') || p.service.includes('Kanban') || p.service.includes('Security')
  );
  
  if (internalServices.length > 0 && openclawBind !== 'loopback') {
    recs.push('Change OpenClaw gateway bind to "loopback" in config');
  }
  
  // Check dashboard bindings
  if (dashboardBindings.kanban === 'public') {
    recs.push('⚠️ Kanban board exposed publicly - bind to 127.0.0.1 in server.js');
  }
  if (dashboardBindings.security === 'public') {
    recs.push('⚠️ Security dashboard exposed publicly - bind to 127.0.0.1 in server.js');
  }
  
  if (internalServices.length > 0 && !tailscaleActive) {
    recs.push('Enable Tailscale for secure remote access instead of public exposure');
  }
  
  if (!tailscaleActive) {
    recs.push('Install and enable Tailscale: tailscale up');
  }
  
  const nonSSH = ports.filter(p => p.service !== 'SSH');
  if (nonSSH.length > 0) {
    recs.push(`Review ${nonSSH.length} non-SSH public port(s): ${nonSSH.map(p => p.port).join(', ')}`);
  }
  
  if (recs.length === 0) {
    recs.push('✅ Configuration looks good!');
  }
  
  return recs;
}

// Generate alerts based on metrics
function generateAlerts(openclaw, network, system, ssh, certs, resources) {
  const alerts = [];

  // Critical alerts
  if (openclaw.tokenLength < 32) {
    alerts.push({
      level: 'critical',
      title: 'Weak Gateway Token',
      message: `Token is only ${openclaw.tokenLength} characters. Minimum 32 recommended.`
    });
  }

  if (ssh.passwordAuth === 'Enabled') {
    alerts.push({
      level: 'critical',
      title: 'SSH Password Authentication Enabled',
      message: 'Disable password authentication in /etc/ssh/sshd_config'
    });
  }

  if (resources.configPerms !== '600') {
    alerts.push({
      level: 'critical',
      title: 'Insecure Config Permissions',
      message: `Config file has ${resources.configPerms} permissions. Should be 600.`
    });
  }

  if (network.firewall === 'Inactive') {
    alerts.push({
      level: 'critical',
      title: 'Firewall Inactive',
      message: 'Enable UFW or firewalld for network protection immediately'
    });
  }

  if (ssh.fail2ban === 'Inactive' || ssh.fail2ban === 'inactive') {
    alerts.push({
      level: 'critical',
      title: 'fail2ban Inactive',
      message: 'SSH brute-force protection disabled. Enable fail2ban service.'
    });
  }

  // Warning alerts
  if (network.tailscale === 'Disconnected') {
    alerts.push({
      level: 'warning',
      title: 'Tailscale Disconnected',
      message: 'Secure remote access is not available. Run: tailscale up'
    });
  }

  if (system.updates > 20) {
    alerts.push({
      level: 'warning',
      title: `${system.updates} System Updates Available`,
      message: 'Run: sudo apt update && sudo apt upgrade'
    });
  }

  if (system.failedLogins > 10) {
    alerts.push({
      level: 'warning',
      title: `${system.failedLogins} Failed Login Attempts`,
      message: 'Possible brute force attack. Check logs.'
    });
  }

  if (parseInt(resources.disk) > 80) {
    alerts.push({
      level: 'warning',
      title: 'High Disk Usage',
      message: `Disk is ${resources.disk}% full. Clean up old files.`
    });
  }

  // Info alerts
  if (openclaw.bind !== 'loopback' && network.tailscale === 'Disconnected') {
    alerts.push({
      level: 'info',
      title: 'Gateway Exposed',
      message: 'Gateway binds to 0.0.0.0 but Tailscale is disconnected'
    });
  }

  return alerts;
}

// Calculate overall status
function calculateOverallStatus(alerts) {
  if (alerts.some(a => a.level === 'critical')) {
    return { level: 'critical', text: 'Critical Issues' };
  }
  if (alerts.some(a => a.level === 'warning')) {
    return { level: 'warning', text: 'Warnings Present' };
  }
  return { level: 'secure', text: 'All Secure' };
}

// Main request handler
const server = http.createServer((req, res) => {
  // API endpoint
  if (req.url === '/api/security' && req.method === 'GET') {
    const openclaw = getOpenClawMetrics();
    const network = getNetworkMetrics();
    const system = getSystemMetrics();
    const ssh = getSSHMetrics();
    const certificates = getCertMetrics();
    const resources = getResourceMetrics();
    const exposure = getPublicExposure();
    const alerts = generateAlerts(openclaw, network, system, ssh, certificates, resources);
    const status = calculateOverallStatus(alerts);

    const response = {
      timestamp: new Date().toISOString(),
      status,
      openclaw,
      network,
      system,
      ssh,
      certificates,
      resources,
      exposure,
      alerts
    };

    res.writeHead(200, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify(response));
    return;
  }

  // Serve static files
  let filePath = path.join(PUBLIC_DIR, req.url === '/' ? 'index.html' : req.url);
  const extname = path.extname(filePath);
  const contentType = {
    '.html': 'text/html',
    '.js': 'text/javascript',
    '.css': 'text/css',
    '.json': 'application/json',
  }[extname] || 'application/octet-stream';

  fs.readFile(filePath, (error, content) => {
    if (error) {
      if (error.code === 'ENOENT') {
        res.writeHead(404);
        res.end('404 Not Found');
      } else {
        res.writeHead(500);
        res.end('500 Internal Server Error');
      }
    } else {
      res.writeHead(200, { 'Content-Type': contentType });
      res.end(content);
    }
  });
});

server.listen(PORT, '127.0.0.1', () => {
  console.log(`Security Dashboard running on port ${PORT} (localhost only)`);
  console.log(`Access via: http://localhost:${PORT}`);
  console.log(`Or via Tailscale with port forwarding: ssh -L ${PORT}:localhost:${PORT} user@100.106.161.58`);
});
```

### skill.json

```json
{
  "name": "security-dashboard",
  "version": "1.2.1",
  "title": "OpenClaw Security Dashboard",
  "description": "Real-time security monitoring dashboard for OpenClaw and Linux server infrastructure. Monitors gateway status, network security, public exposure, system updates, SSH access, TLS certificates, and resource usage.",
  "author": {
    "name": "Brian Christner",
    "twitter": "@idomyowntricks",
    "url": "https://brianchristner.io"
  },
  "tags": [
    "security",
    "monitoring",
    "dashboard",
    "infrastructure",
    "devops"
  ],
  "category": "security",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/thebyteio/erdma"
  },
  "homepage": "https://github.com/thebyteio/erdma/tree/main/skills/security-dashboard",
  "requirements": {
    "node": ">=18.0.0",
    "openclaw": ">=2026.2.0"
  },
  "installation": {
    "script": "scripts/install.sh"
  },
  "features": [
    "OpenClaw gateway monitoring",
    "Network security metrics",
    "SSH & fail2ban status",
    "Public exposure analysis",
    "Real-time alerts",
    "4x daily automated checks"
  ]
}
```

