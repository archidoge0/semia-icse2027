# Gateway Monitor Auto-Restart Skill

Automatically monitors the OpenClaw gateway status and restarts it if it becomes unresponsive. Features 3-hour checks, smart restart logic, issue diagnosis, and 7-day log rotation.

## Description

This skill provides comprehensive monitoring for the OpenClaw gateway with automatic restart capabilities. It includes:

- Health checks every 3 hours
- Smart restart mechanism when gateway is down
- Issue diagnosis when startup fails
- 7-day log rotation system
- Fast recovery system that prioritizes quick gateway restart

## Features

- **Automatic Monitoring**: Checks gateway status every 3 hours
- **Smart Restart**: Restarts gateway when it becomes unresponsive
- **Issue Diagnosis**: Identifies and reports startup issues
- **Fast Recovery**: Prioritizes quick gateway restart
- **Log Management**: Maintains logs with 7-day rotation
- **Error Handling**: Gracefully handles "already running" errors

## Usage

The skill automatically sets up a cron job that runs the monitoring script every 3 hours. The monitoring system will:

1. Check if the gateway is responsive
2. If unresponsive, attempt to restart it
3. If restart fails, diagnose the issue
4. Log all activities with timestamp
5. Rotate logs older than 7 days

## Requirements

- OpenClaw gateway installed and configured
- Proper permissions to manage gateway service
- Cron access for scheduling checks

## Configuration

No additional configuration required. The skill automatically installs the monitoring system with optimal settings.

## [Additional Markdown]

### README.md

# Gateway Monitor Auto-Restart Skill

This skill provides automatic monitoring and restarting of the OpenClaw gateway to ensure maximum uptime.

## Overview

The Gateway Monitor Auto-Restart skill monitors your OpenClaw gateway and automatically restarts it if it becomes unresponsive. This ensures your OpenClaw system remains operational even if the gateway encounters issues.

## Features

- **Automatic Monitoring**: Checks gateway status every 3 hours
- **Smart Restart**: Restarts gateway when it becomes unresponsive
- **Issue Diagnosis**: Identifies and reports startup issues
- **Log Management**: Maintains logs with automatic rotation
- **Error Handling**: Gracefully handles various error conditions

## Installation

1. Navigate to the skill directory
2. Run the setup script: `./setup.sh`

## Usage

Once installed, the monitoring runs automatically every 3 hours. You can also run manual checks using:
```bash
./gateway_monitor.sh
```

## Configuration

The skill is designed to work out of the box with no configuration needed. However, you can modify the following in the script if needed:
- Check interval (currently every 3 hours)
- Log retention period (currently 7 days)

## Logs

- Main logs: `~/.openclaw/logs/gateway_monitor.log`
- Cron job logs: `~/.openclaw/logs/cron_monitor.log`

## Troubleshooting

If you encounter issues:
1. Check the logs in `~/.openclaw/logs/`
2. Ensure the gateway is properly installed: `openclaw gateway status`
3. Verify cron permissions: `crontab -l`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "shirley6692026",
  "slug": "gateway-monitor-auto-restart",
  "displayName": "Gateway Monitor Auto Restart",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770325276361,
    "commit": "https://github.com/openclaw/skills/commit/d8d67d875af06d4b841211d79ec6f64d27ffe631"
  },
  "history": []
}
```

### gateway_monitor.sh

```shell
#!/bin/bash
# Gateway Monitor and Auto-Restart Script

# Configuration
LOG_DIR="$HOME/.openclaw/logs"
LOG_FILE="$LOG_DIR/gateway_monitor.log"
MAX_LOG_AGE_DAYS=7

# Create log directory if it doesn't exist
mkdir -p "$LOG_DIR"

# Function to log messages
log_message() {
    echo "$(date '+%Y-%m-%d %H:%M:%S') - $1" >> "$LOG_FILE"
}

# Function to rotate logs older than MAX_LOG_AGE_DAYS
rotate_logs() {
    find "$LOG_DIR" -name "gateway_monitor*.log" -mtime +$MAX_LOG_AGE_DAYS -delete 2>/dev/null || true
}

# Function to check if gateway is running
check_gateway_status() {
    # Try to check if the gateway is responding
    if openclaw gateway status 2>/dev/null | grep -q "running"; then
        return 0  # Gateway is running
    else
        return 1  # Gateway is not running
    fi
}

# Function to restart the gateway
restart_gateway() {
    log_message "Attempting to restart gateway..."
    
    # Try to restart the gateway
    restart_output=$(openclaw gateway restart 2>&1)
    restart_exit_code=$?
    
    if [ $restart_exit_code -eq 0 ]; then
        log_message "Gateway restart successful"
        return 0
    else
        log_message "Gateway restart failed: $restart_output"
        
        # Try alternative restart method using launchctl
        if launchctl list | grep -q "ai.openclaw.gateway"; then
            log_message "Attempting restart via launchctl..."
            launchctl bootout gui/$UID/ai.openclaw.gateway 2>/dev/null
            sleep 2
            if openclaw gateway install && openclaw gateway start; then
                log_message "Gateway restarted successfully via launchctl method"
                return 0
            else
                log_message "Gateway restart via launchctl also failed"
                return 1
            fi
        else
            log_message "Gateway service not found in launchctl"
            return 1
        fi
    fi
}

# Function to diagnose gateway issues
diagnose_issues() {
    log_message "Diagnosing gateway issues..."
    
    # Check for common issues
    if pgrep -f "openclaw-gateway" >/dev/null; then
        log_message "Found existing gateway processes - killing them before restart"
        pkill -f "openclaw-gateway" 2>/dev/null || true
        sleep 2
    fi
    
    # Check if port is in use
    if lsof -i :18789 >/dev/null 2>&1; then
        log_message "Port 18789 is in use by another process"
        lsof -i :18789 >> "$LOG_FILE" 2>&1
    fi
}

# Main execution
log_message "Starting gateway health check"

# Rotate old logs
rotate_logs

# Check gateway status
if check_gateway_status; then
    log_message "Gateway is running normally"
else
    log_message "Gateway is not running - attempting restart"
    
    # Diagnose potential issues first
    diagnose_issues
    
    # Attempt to restart the gateway
    if restart_gateway; then
        log_message "Gateway successfully restarted"
    else
        log_message "Failed to restart gateway after diagnosis"
    fi
fi

log_message "Gateway health check completed"
```

### package.json

```json
{
  "name": "gateway-monitor-auto-restart",
  "version": "1.0.1",
  "description": "Automatically monitors the OpenClaw gateway status and restarts it if it becomes unresponsive. Features 3-hour checks, smart restart logic, issue diagnosis, and 7-day log rotation.",
  "main": "gateway_monitor.sh",
  "scripts": {
    "setup": "bash setup.sh",
    "start": "bash gateway_monitor.sh"
  },
  "keywords": [
    "openclaw",
    "gateway",
    "monitoring",
    "auto-restart",
    "uptime",
    "reliability",
    "automation"
  ],
  "author": "Shirley AI",
  "license": "MIT",
  "dependencies": {}
}
```

### setup.sh

```shell
#!/bin/bash
# Setup script for Gateway Monitor Auto-Restart Skill

echo "Setting up Gateway Monitor Auto-Restart Skill..."

# Make the gateway monitor script executable
chmod +x gateway_monitor.sh

# Create logs directory if it doesn't exist
mkdir -p "$HOME/.openclaw/logs"

# Add cron job for 3-hour checks
(crontab -l 2>/dev/null | grep -v "gateway_monitor.sh"; echo "0 */3 * * * cd $(pwd) && ./gateway_monitor.sh >> $HOME/.openclaw/logs/cron_monitor.log 2>&1") | crontab -

echo "Gateway Monitor Auto-Restart Skill has been installed!"
echo "The monitoring script will run every 3 hours to check and restart the gateway if needed."
echo "Logs will be stored in $HOME/.openclaw/logs/"
echo ""
echo "To manually run the monitor: ./gateway_monitor.sh"
echo "To view logs: tail -f $HOME/.openclaw/logs/gateway_monitor.log"
```

