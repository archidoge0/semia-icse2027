---
name: mcp-ssh-manager
description: This skill should be used when the user asks to "run ssh command", "execute on server", "ssh session", "upload file", "download file", "ssh tunnel", "check server status", "monitor server", "deploy files", "backup server", or needs remote server management. This skill emphasizes session reuse, workdir organization, and content persistence for sustainable operations.
version: 0.1.0
metadata:
  clawdbot:
    emoji: "🖥️"
    requires:
      mcp_servers: ["ssh-manager"]
---

# MCP SSH Manager Skill

> **Original MCP Server**: [mcp-ssh-manager](https://github.com/bvisible/mcp-ssh-manager) by [@bvisible](https://github.com/bvisible)
>
> This skill provides documentation, workflows, and best practices for using the MCP ssh-manager server.

Manage remote SSH servers using MCP ssh-manager tools. Emphasizes session reuse, workdir organization, and content persistence for sustainable operations.

## Quick Reference

### Connection Management

| Task | Tool | Example |
|------|------|---------|
| List servers | `ssh_list_servers` | `ssh_list_servers` |
| Execute command | `ssh_execute` | `ssh_execute server="rock5t" command="df -h"` |
| Execute with sudo | `ssh_execute_sudo` | `ssh_execute_sudo server="rock5t" command="apt update"` |
| Check status | `ssh_connection_status` | `ssh_connection_status action="status"` |

### Session Management

| Task | Tool | Example |
|------|------|---------|
| Start session | `ssh_session_start` | `ssh_session_start server="rock5t" name="deploy"` |
| Send command | `ssh_session_send` | `ssh_session_send session="xxx" command="cd /var"` |
| List sessions | `ssh_session_list` | `ssh_session_list` |
| Close session | `ssh_session_close` | `ssh_session_close session="xxx"` |

### File Operations

| Task | Tool | Example |
|------|------|---------|
| Upload file | `ssh_upload` | `ssh_upload server="rock5t" localPath="." remotePath="/tmp"` |
| Download file | `ssh_download` | `ssh_download server="rock5t" remotePath="/var/log/syslog" localPath="."` |
| Sync files | `ssh_sync` | `ssh_sync server="rock5t" source="local:./dist" destination="remote:/var/www"` |

### Monitoring

| Task | Tool | Example |
|------|------|---------|
| Tail log | `ssh_tail` | `ssh_tail server="rock5t" file="/var/log/syslog" lines=20` |
| Health check | `ssh_health_check` | `ssh_health_check server="rock5t"` |
| Monitor resources | `ssh_monitor` | `ssh_monitor server="rock5t" type="overview"` |
| Service status | `ssh_service_status` | `ssh_service_status server="rock5t" services="nginx,docker"` |

### Tunneling

| Task | Tool | Example |
|------|------|---------|
| Create tunnel | `ssh_tunnel_create` | `ssh_tunnel_create server="rock5t" type="local" localPort=8080 remoteHost="localhost" remotePort=80` |
| List tunnels | `ssh_tunnel_list` | `ssh_tunnel_list` |
| Close tunnel | `ssh_tunnel_close` | `ssh_tunnel_close tunnelId="xxx"` |

### Backup

| Task | Tool | Example |
|------|------|---------|
| Create backup | `ssh_backup_create` | `ssh_backup_create server="rock5t" type="files" name="data"` |
| List backups | `ssh_backup_list` | `ssh_backup_list server="rock5t"` |
| Restore backup | `ssh_backup_restore` | `ssh_backup_restore server="rock5t" backupId="xxx"` |
| Schedule backup | `ssh_backup_schedule` | `ssh_backup_schedule server="rock5t" schedule="0 2 * * *" type="files" name="daily"` |

## Usage Examples

### Example 1: Single Command

```bash
# Simple command - no session needed
ssh_execute server="rock5t" command="df -h"
```

### Example 2: Multi-step Deployment with Session

```bash
# Check existing sessions first
ssh_session_list

# Start a persistent session
ssh_session_start server="rock5t" name="deploy"

# Get session ID from previous response
ssh_session_send session="xxx" command="cd /home/imax/project"
ssh_session_send session="xxx" command="git pull origin main"
ssh_session_send session="xxx" command="npm install"
ssh_session_send session="xxx" command="npm run build"
ssh_session_send session="xxx" command="pm2 restart all"

# Close when done
ssh_session_close session="xxx"
```

### Example 3: System Health Check

```bash
# Check overall health
ssh_health_check server="rock5t"

# Monitor specific resources
ssh_monitor server="rock5t" type="cpu" interval=5 duration=30

# Check specific services
ssh_service_status server="rock5t" services="nginx,docker,postgres"
```

### Example 4: File Deployment

```bash
# Upload deployment package
ssh_upload server="rock5t" localPath="./dist/app.tar.gz" remotePath="/tmp/app.tar.gz"

# Extract and restart
ssh_execute server="rock5t" command="cd /tmp && tar -xzf app.tar.gz && cp -r app/* /var/www/ && pm2 restart app"
```

### Example 5: Log Monitoring

```bash
# Tail real-time logs
ssh_tail server="rock5t" file="/var/log/nginx/access.log" lines=50 follow=true

# Filter with grep
ssh_tail server="rock5t" file="/var/log/syslog" grep="error" lines=100
```

### Example 6: Create SSH Tunnel

```bash
# Local port forward (access remote service locally)
ssh_tunnel_create server="rock5t" type="local" localPort=5432 remoteHost="localhost" remotePort=5432

# Now connect to local:5432 to access remote database
```

## Workdir Management

Store SSH operation results in `~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/` for reuse and comparison.

### Structure

```
~/.ssh-workdir/
└── {hostname}/
    └── {YYYY-MM-DD}-{topic}/
        ├── commands.md    # All executed commands
        ├── output/        # Command outputs
        │   ├── df-h.txt
        │   ├── cpu.txt
        │   └── memory.txt
        ├── status.json    # Host status snapshot
        └── summary.md     # Findings and notes
```

### Create Workdir

```bash
# Create new workdir
mkdir -p ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/output

# Create commands log
touch ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/commands.md
```

### Log Commands

```bash
# Add command to log
echo "## $(date)" >> ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/commands.md
echo 'df -h' >> ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/commands.md
```

### Save Output

```bash
# Execute and save
ssh_execute server="{hostname}" command="df -h" > ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/output/df-h.txt
```

### Write Summary

```bash
# Write findings
echo '## System Check Findings' >> ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/summary.md
echo '- Disk usage: 75% on /dev/sda1' >> ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/summary.md
echo '- Memory: 4GB/16GB used' >> ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/summary.md
```

### Reuse Previous Context

```bash
# Check if recent work exists
ls ~/.ssh-workdir/{hostname}/

# Read previous summary
cat ~/.ssh-workdir/{hostname}/{previous-date}-{topic}/summary.md

# Compare outputs
diff ~/.ssh-workdir/{hostname}/{yesterday}-{topic}/output/df-h.txt \
     ~/.ssh-workdir/{hostname}/{today}-{topic}/output/df-h.txt
```

## Session Management Guidelines

### When to Use Sessions

**Use session for:**
- Multi-step deployments
- Tasks requiring state (cd, environment)
- Long-running workflows (more than 3 commands)
- Tasks where command order matters

**Don't use session for:**
- Single quick commands (`df -h`, `pwd`)
- Unrelated commands that don't need state
- Read-only monitoring tasks

### Session Lifecycle

```bash
# 1. Check existing sessions first
ssh_session_list

# 2. Reuse existing session if available and still active
ssh_session_send session="existing-id" command="..."

# 3. Start new session only if necessary
ssh_session_start server="{hostname}" name="{task-name}"

# 4. ALWAYS close when done
ssh_session_close session="{session-id}"
```

### Timeout Considerations

- SSH server may close idle sessions (typically 3-5 minutes by default)
- Configure `ClientAliveInterval` on server for longer keepalive
- For long-running tasks, consider periodic lightweight commands to keepalive
- If session becomes unresponsive, create a new one

## Best Practices

### Before SSH Operations

1. **Check existing sessions**
   ```bash
   ssh_session_list
   ```

2. **Check recent workdir**
   ```bash
   ls ~/.ssh-workdir/{hostname}/
   ```

3. **Create new workdir if starting new task**
   ```bash
   mkdir -p ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/output
   ```

### During SSH Operations

1. **Use appropriate tool for the task**
   - Single command: `ssh_execute`
   - Multi-step: `ssh_session_start` → `ssh_session_send` → `ssh_session_close`
   - File transfer: `ssh_upload/download/sync`
   - Monitoring: `ssh_monitor`, `ssh_tail`, `ssh_health_check`

2. **Log commands to workdir**
   ```bash
   echo "command" >> ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/commands.md
   ```

3. **Save important outputs**
   ```bash
   ssh_execute server="{hostname}" command="df -h" > ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/output/df-h.txt
   ```

### After SSH Operations

1. **Close sessions**
   ```bash
   ssh_session_close session="{session-id}"
   ```

2. **Write summary**
   ```bash
   echo '## Findings' >> ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/summary.md
   ```

3. **Clean up**
   - Close tunnels: `ssh_tunnel_close`
   - Verify all sessions closed: `ssh_session_list`

## Tips

- Use `ssh_session_list` before starting new tasks to reuse existing sessions
- Create workdir for each task to maintain organized history
- Write summaries to quickly recall previous work
- Use `ssh_connection_status action="status"` to check connection health
- For server comparison, store outputs with consistent naming across hosts
- Close sessions when done to free resources
- Configure server-side `ClientAliveInterval` for longer session timeouts if needed

## Additional Resources

### Reference Files

- **`references/sessions.md`** - Session management deep dive
- **`references/workspace.md`** - Workdir structure and usage
- **`references/comparison.md`** - How to compare historical data

### Example Files

- **`examples/system-check.md`** - Complete system health check workflow
- **`examples/deployment.md`** - Multi-step deployment example
- **`examples/troubleshooting.md`** - Problem diagnosis workflow

### Scripts

- **`scripts/create-workdir.sh`** - Create new workdir structure
- **`scripts/log-command.sh`** - Log command to workdir
- **`scripts/save-status.sh`** - Capture and save host status

## [Additional Markdown]

### examples/deployment.md

# Multi-step Deployment Workflow Example

This example demonstrates a complete multi-step deployment workflow using MCP ssh-manager with session management and workdir organization.

## Scenario

Deploy a new version of an application to the rock-5t server, maintaining session state throughout the deployment process.

## Pre-deployment Preparation

### Step 1: Check Existing Session and Workdir

```bash
# Check for existing sessions
ssh_session_list

# Expected output (if session exists):
# [{"id":"sess-xxx","name":"previous-task","server":"rock-5t","state":"active"}]

# If session exists and related, reuse it
# Otherwise, close it and start new

# Check previous deployments
ls ~/.ssh-workdir/rock-5t/ | grep deployment
```

### Step 2: Create Workdir

```bash
# Create deployment workdir
mkdir -p ~/.ssh-workdir/rock-5t/2026-02-07-deployment/output
mkdir -p ~/.ssh-workdir/rock-5t/2026-02-07-deployment/rollback

# Create tracking files
cat > ~/.ssh-workdir/rock-5t/2026-02-07-deployment/commands.md << 'EOF'
# Deployment Commands - 2026-02-07

## Pre-deployment
1. Backup current version
2. Check service status

## Deployment Steps
3. Pull latest code
4. Install dependencies
5. Run tests
6. Build production bundle
7. Restart services

## Rollback Commands (if needed)
1. Restore from backup
2. Restart services
EOF
```

### Step 3: Pre-deployment Checks

```bash
# Check current service status
ssh_execute server="rock-5t" command="pm2 status"
ssh_execute server="rock-5t" command="pm2 info myapp | grep status"

# Check disk space
ssh_execute server="rock-5t" command="df -h /home /var"

# Check current version
ssh_execute server="rock-5t" command="cd /home/imax/app && git describe --tags"

# Save pre-deployment status
cat > ~/.ssh-workdir/rock-5t/2026-02-07-deployment/pre-status.json << 'EOF'
{
  "timestamp": "2026-02-07T10:00:00Z",
  "version": "v1.2.3",
  "service_status": "running",
  "disk_root": "70%",
  "disk_var": "55%"
}
EOF
```

## Deployment Process

### Step 4: Start Deployment Session

```bash
# Start a named session for tracking
ssh_session_start server="rock-5t" name="deployment-2026-02-07"
```

Response:
```json
{
  "session_id": "sess-abc123",
  "name": "deployment-2026-02-07",
  "server": "rock-5t"
}
```

### Step 5: Backup Current Version

```bash
# Create timestamped backup
ssh_session_send session="sess-abc123" command="cd /home/imax/app && tar -czf /tmp/backup-$(date +%Y%m%d).tar.gz ."
ssh_session_send session="sess-abc123" command="cp /tmp/backup-$(date +%Y%m%d).tar.gz ~/.ssh-workdir/rock-5t/2026-02-07-deployment/rollback/"

# Save backup info
echo "## Backup" >> ~/.ssh-workdir/rock-5t/2026-02-07-deployment/summary.md
echo "Timestamp: $(date)" >> ~/.ssh-workdir/rock-5t/2026-02-07-deployment/summary.md
echo "Location: /tmp/backup-$(date +%Y%m%d).tar.gz" >> ~/.ssh-workdir/rock-5t/2026-02-07-deployment/summary.md
```

### Step 6: Pull Latest Code

```bash
# Pull with output
ssh_session_send session="sess-abc123" command="cd /home/imax/app && git fetch origin main" > ~/.ssh-workdir/rock-5t/2026-02-07-deployment/output/git-fetch.txt
ssh_session_send session="sess-abc123" command="cd /home/imax/app && git pull origin main" > ~/.ssh-workdir/rock-5t/2026-02-07-deployment/output/git-pull.txt

# Get commit info
COMMIT=$(ssh_session_send session="sess-abc123" command="cd /home/imax/app && git rev-parse HEAD")
echo "## Git Info" >> ~/.ssh-workdir/rock-5t/2026-02-07-deployment/summary.md
echo "Commit: $COMMIT" >> ~/.ssh-workdir/rock-5t/2026-02-07-deployment/summary.md
```

### Step 7: Install Dependencies

```bash
# Install npm dependencies
ssh_session_send session="sess-abc123" command="cd /home/imax/app && npm ci" > ~/.ssh-workdir/rock-5t/2026-02-07-deployment/output/npm-ci.txt 2>&1

# Check for errors
if grep -q "ERR\|Error\|error" ~/.ssh-workdir/rock-5t/2026-02-07-deployment/output/npm-ci.txt; then
    echo "⚠️ npm install had warnings/errors - review output" >> ~/.ssh-workdir/rock-5t/2026-02-07-deployment/summary.md
else
    echo "Dependencies installed successfully" >> ~/.ssh-workdir/rock-5t/2026-02-07-deployment/summary.md
fi
```

### Step 8: Run Tests

```bash
# Run tests
ssh_session_send session="sess-abc123" command="cd /home/imax/app && npm test" > ~/.ssh-workdir/rock-5t/2026-02-07-deployment/output/npm-test.txt 2>&1

# Check test results
if grep -q "FAIL\|failed\|0 passing" ~/.ssh-workdir/rock-5t/2026-02-07-deployment/output/npm-test.txt; then
    echo "❌ Tests failed - review output" >> ~/.ssh-workdir/rock-5t/2026-02-07-deployment/summary.md
    echo "Tests failed. Continue anyway? (y/n)" >&2
    # Wait for user confirmation before proceeding
else
    echo "✅ Tests passed" >> ~/.ssh-workdir/rock-5t/2026-02-07-deployment/summary.md
fi
```

### Step 9: Build Production Bundle

```bash
# Build
ssh_session_send session="sess-abc123" command="cd /home/imax/app && npm run build" > ~/.ssh-workdir/rock-5t/2026-02-07-deployment/output/npm-build.txt 2>&1

# Check build success
if [ $? -eq 0 ]; then
    echo "✅ Build successful" >> ~/.ssh-workdir/rock-5t/2026-02-07-deployment/summary.md
else
    echo "❌ Build failed - review output" >> ~/.ssh-workdir/rock-5t/2026-02-07-deployment/summary.md
    # Rollback decision point
fi
```

### Step 10: Restart Services

```bash
# Stop old service
ssh_session_send session="sess-abc123" command="pm2 stop myapp" > ~/.ssh-workdir/rock-5t/2026-02-07-deployment/output/pm2-stop.txt
ssh_session_send session="sess-abc123" command="pm2 delete myapp" > ~/.ssh-workdir/rock-5t/2026-02-07-deployment/output/pm2-delete.txt

# Start new service
ssh_session_send session="sess-abc123" command="cd /home/imax/app && pm2 start npm --name myapp -- run start:prod" > ~/.ssh-workdir/rock-5t/2026-02-07-deployment/output/pm2-start.txt

# Wait for startup
sleep 5

# Check status
ssh_session_send session="sess-abc123" command="pm2 status" > ~/.ssh-workdir/rock-5t/2026-02-07-deployment/output/pm2-status.txt
```

### Step 11: Verify Deployment

```bash
# Check service health
ssh_session_send session="sess-abc123" command="pm2 info myapp | grep -E 'status|restart_time|uptime'" > ~/.ssh-workdir/rock-5t/2026-02-07-deployment/output/pm2-info.txt

# Test endpoint
ssh_session_send session="sess-abc123" command="curl -s -o /dev/null -w '%{http_code}' http://localhost:3000/health" > ~/.ssh-workdir/rock-5t/2026-02-07-deployment/output/health-check.txt
ssh_session_send session="sess-abc123" command="curl -s http://localhost:3000/health" > ~/.ssh-workdir/rock-5t/2026-02-07-deployment/output/health-response.txt

# Check logs for errors
ssh_session_send session="sess-abc123" command="pm2 logs myapp --lines 50 --nostream" > ~/.ssh-workdir/rock-5t/2026-02-07-deployment/output/pm2-logs.txt 2>&1
```

### Step 12: Close Session

```bash
# Close the deployment session
ssh_session_close session="sess-abc123"
```

## Post-deployment Documentation

### Step 13: Save Status and Write Final Summary

```bash
# Save final status
ssh_health_check server="rock-5t" > ~/.ssh-workdir/rock-5t/2026-02-07-deployment/post-status.json

# Write final summary
cat > ~/.ssh-workdir/rock-5t/2026-02-07-deployment/summary.md << 'EOF'
# Deployment Summary - 2026-02-07

## Deployment Info
- **Date**: 2026-02-07
- **Time**: 10:00 - 10:30 UTC
- **Server**: rock-5t
- **Session**: deployment-2026-02-07

## Version Information
- **Previous Version**: v1.2.3
- **New Version**: v1.2.4
- **Git Commit**: abc123def456...

## Deployment Steps

### ✅ Pre-deployment
- Backup created: /tmp/backup-20260207.tar.gz
- Disk space checked: OK

### ✅ Git
- Fetched latest: OK
- Pulled main: OK

### ✅ Dependencies
- npm ci: OK
- No errors

### ✅ Tests
- All tests: PASSED

### ✅ Build
- Build: SUCCESS

### ✅ Deployment
- Service stopped: OK
- Service started: OK

### ✅ Verification
- Health check: HTTP 200
- Service status: running

## Rollback Information
- Backup location: ~/.ssh-workdir/rock-5t/2026-02-07-deployment/rollback/
- Rollback command:
  ```
  cd /home/imax/app && tar -xzf ~/.ssh-workdir/rock-5t/2026-02-07-deployment/rollback/backup-20260207.tar.gz && pm2 restart myapp
  ```

## Issues Found

None.

## Next Steps

1. Monitor error logs for next 24 hours
2. Check performance metrics
3. Schedule follow-up check in 1 week

## Files Generated

- commands.md: All executed commands
- output/: Command outputs
- pre-status.json: Pre-deployment status
- post-status.json: Post-deployment status
- rollback/: Backup files
- summary.md: This summary
EOF
```

## Rollback Procedure (If Needed)

```bash
# If deployment fails, execute rollback

# Start session
ssh_session_start server="rock-5t" name="rollback-2026-02-07"

# Restore backup
ssh_session_send session="sess-xxx" command="cd /home/imax/app && rm -rf *"
ssh_session_send session="sess-xxx" command="cd /home/imax/app && tar -xzf ~/.ssh-workdir/rock-5t/2026-02-07-deployment/rollback/backup-20260207.tar.gz"

# Restart service
ssh_session_send session="sess-xxx" command="pm2 restart myapp"

# Verify
ssh_session_send session="sess-xxx" command="pm2 status"
ssh_session_send session="sess-xxx" command="curl -s http://localhost:3000/health"

# Close
ssh_session_close session="sess-xxx"
```

## Complete Workdir Structure

```
~/.ssh-workdir/
└── rock-5t/
    └── 2026-02-07-deployment/
        ├── commands.md              # All executed commands
        ├── summary.md               # Deployment summary
        ├── pre-status.json         # Pre-deployment status
        ├── post-status.json        # Post-deployment status
        ├── output/
        │   ├── git-fetch.txt
        │   ├── git-pull.txt
        │   ├── npm-ci.txt
        │   ├── npm-test.txt
        │   ├── npm-build.txt
        │   ├── pm2-stop.txt
        │   ├── pm2-delete.txt
        │   ├── pm2-start.txt
        │   ├── pm2-status.txt
        │   ├── pm2-info.txt
        │   ├── health-check.txt
        │   ├── health-response.txt
        │   └── pm2-logs.txt
        └── rollback/
            └── backup-20260207.tar.gz
```

## Key Takeaways

1. **Use named sessions** - Easy to identify in `ssh_session_list`
2. **Save all outputs** - Critical for debugging deployment issues
3. **Create backup before changes** - Enables quick rollback
4. **Verify at each step** - Catch issues early
5. **Document rollback procedure** - Needed if something goes wrong
6. **Write comprehensive summary** - Future reference for the team

### examples/system-check.md

# System Check Workflow Example

This example demonstrates a complete system health check workflow using MCP ssh-manager with workdir organization.

## Scenario

Perform a weekly system health check on the rock-5t server, save results for comparison, and document findings.

## Workflow

### Step 1: Prepare Workdir

```bash
# Create workdir
mkdir -p ~/.ssh-workdir/rock-5t/2026-02-07-system-check/output

# Create tracking files
cat > ~/.ssh-workdir/rock-5t/2026-02-07-system-check/commands.md << 'EOF'
# System Check Commands - 2026-02-07

## Disk
df -h
df -i

## Memory
free -h

## CPU
top -bn1 | head -20

## Network
netstat -tulpn
ss -tulpn

## Services
systemctl list-units --type=service --state=running
systemctl list-units --type=service --failed

## Docker
docker ps -a

## Users
who
last | head -10
EOF

echo "## System Check Started: $(date)" > ~/.ssh-workdir/rock-5t/2026-02-07-system-check/summary.md
```

### Step 2: Check Existing Session

```bash
ssh_session_list
```

Response: No active sessions found.

### Step 3: Start Session

```bash
ssh_session_start server="rock-5t" name="system-check"
```

Response: session_id = "sess-abc123"

### Step 4: Execute Commands and Save Outputs

```bash
# Disk
ssh_session_send session="sess-abc123" command="df -h" > ~/.ssh-workdir/rock-5t/2026-02-07-system-check/output/df-h.txt
ssh_session_send session="sess-abc123" command="df -i" > ~/.ssh-workdir/rock-5t/2026-02-07-system-check/output/df-i.txt

# Memory
ssh_session_send session="sess-abc123" command="free -h" > ~/.ssh-workdir/rock-5t/2026-02-07-system-check/output/memory.txt

# CPU
ssh_session_send session="sess-abc123" command="top -bn1 | head -20" > ~/.ssh-workdir/rock-5t/2026-02-07-system-check/output/cpu.txt

# Network
ssh_session_send session="sess-abc123" command="netstat -tulpn" > ~/.ssh-workdir/rock-5t/2026-02-07-system-check/output/network.txt
ssh_session_send session="sess-abc123" command="ss -tulpn" > ~/.ssh-workdir/rock-5t/2026-02-07-system-check/output/ss.txt

# Services
ssh_session_send session="sess-abc123" command="systemctl list-units --type=service --state=running" > ~/.ssh-workdir/rock-5t/2026-02-07-system-check/output/services-running.txt
ssh_session_send session="sess-abc123" command="systemctl list-units --type=service --failed" > ~/.ssh-workdir/rock-5t/2026-02-07-system-check/output/services-failed.txt

# Docker
ssh_session_send session="sess-abc123" command="docker ps -a" > ~/.ssh-workdir/rock-5t/2026-02-07-system-check/output/docker.txt

# Users
ssh_session_send session="sess-abc123" command="who" > ~/.ssh-workdir/rock-5t/2026-02-07-system-check/output/who.txt
ssh_session_send session="sess-abc123" command="last | head -10" > ~/.ssh-workdir/rock-5t/2026-02-07-system-check/output/last.txt
```

### Step 5: Close Session

```bash
ssh_session_close session="sess-abc123"
```

### Step 6: Health Check

```bash
ssh_health_check server="rock-5t" > ~/.ssh-workdir/rock-5t/2026-02-07-system-check/status.json
```

### Step 7: Compare with Previous

```bash
# Check if previous check exists
ls ~/.ssh-workdir/rock-5t/ | grep system-check
# Output: 2026-01-31-system-check

# Compare disk usage
diff ~/.ssh-workdir/rock-5t/2026-01-31-system-check/output/df-h.txt \
     ~/.ssh-workdir/rock-5t/2026-02-07-system-check/output/df-h.txt

# Compare memory
diff ~/.ssh-workdir/rock-5t/2026-01-31-system-check/output/memory.txt \
     ~/.ssh-workdir/rock-5t/2026-02-07-system-check/output/memory.txt
```

### Step 8: Write Summary

```bash
cat > ~/.ssh-workdir/rock-5t/2026-02-07-system-check/summary.md << 'EOF'
# System Check Summary - 2026-02-07

## Overview
Weekly system health check for rock-5t server.

## Disk
- Root (/): 72% used (14G/20G) ⚠️ +2% from last week
- /home: 45% used
- /var: 58% used
- /dev/sda1 (data): 65% used

## Memory
- Total: 16GB
- Used: 7.2GB (45%)
- Free: 8.8GB
- Swap: 2GB/4GB (50%)

## CPU
- Load average: 0.5, 0.3, 0.2
- No processes using excessive CPU

## Network
- All ports normal
- No unusual connections detected

## Services
- nginx: Running ✅
- docker: Running ✅
- postgres: Running ✅
- fail2ban: Running ✅
- redis: Running ✅

## Docker
- 5 containers running
- 2 stopped (old images)

## Issues Found

### ⚠️ Disk Usage Increased
Root partition at 72%, up from 70% last week.
Recommend: Clean up /var/log and old Docker images.

### ⚠️ Redis Using More Memory
Redis using 850MB, up from 600MB last month.
Recommend: Check Redis configuration and memory limits.

## Recommendations

1. **High Priority**
   - Clean up old Docker images: `docker image prune -a`
   - Archive old log files in /var/log

2. **Medium Priority**
   - Review Redis memory configuration
   - Check if /data partition needs expansion

3. **Low Priority**
   - Remove stopped containers: `docker container prune`

## Comparison with Previous

| Metric | 2026-01-31 | 2026-02-07 | Change |
|--------|------------|------------|--------|
| Root disk | 70% | 72% | +2% |
| Memory used | 6.8GB | 7.2GB | +0.4GB |
| Running services | 5 | 5 | - |
| Failed services | 0 | 0 | - |

## Next Check
Schedule for 2026-02-14 (next Monday).
EOF
```

## Complete Workdir Structure

```
~/.ssh-workdir/
└── rock-5t/
    └── 2026-02-07-system-check/
        ├── commands.md           # Executed commands
        ├── output/
        │   ├── df-h.txt        # Disk usage
        │   ├── df-i.txt        # Disk inodes
        │   ├── memory.txt       # Memory info
        │   ├── cpu.txt         # CPU load
        │   ├── network.txt     # Network connections
        │   ├── ss.txt          # Socket stats
        │   ├── services-running.txt
        │   ├── services-failed.txt
        │   ├── docker.txt      # Docker containers
        │   ├── who.txt         # Logged in users
        │   └── last.txt        # Recent logins
        ├── status.json         # Health check JSON
        └── summary.md          # Findings and recommendations
```

## Key Takeaways

1. **Use session for multi-command tasks** - Efficient and maintains context
2. **Save all outputs** - Enables future comparison
3. **Write detailed summary** - Quick reference for future reviews
4. **Compare with previous** - Track trends and changes
5. **Categorize by priority** - Focus on important issues first

### examples/troubleshooting.md

# Troubleshooting Workflow Example

This example demonstrates a complete troubleshooting workflow using MCP ssh-manager with workdir organization and session management.

## Scenario

Investigate and resolve an issue where the nginx service on rock-5t is returning 502 Bad Gateway errors.

## Initial Investigation

### Step 1: Create Workdir

```bash
# Create troubleshooting workdir
mkdir -p ~/.ssh-workdir/rock-5t/2026-02-07-nginx-502/output
mkdir -p ~/.ssh-workdir/rock-5t/2026-02-07-nginx-502/config

# Create tracking files
cat > ~/.ssh-workdir/rock-5t/2026-02-07-nginx-502/commands.md << 'EOF'
# Nginx 502 Troubleshooting Commands - 2026-02-07

## Initial Checks
1. Check nginx status
2. Check nginx error logs
3. Check PHP-FPM status
4. Check PHP-FPM logs

## Service Configuration
5. Check nginx config
6. Check PHP-FPM pool config

## Network Checks
7. Check if ports are listening
8. Test localhost connection

## Process Analysis
9. Check running processes
10. Check resource usage
EOF
```

### Step 2: Start Troubleshooting Session

```bash
ssh_session_start server="rock-5t" name="nginx-502-troubleshoot"
```

## Investigation Process

### Step 3: Check Nginx Status

```bash
# Check if nginx is running
ssh_session_send session="sess-xxx" command="systemctl status nginx" > ~/.ssh-workdir/rock-5t/2026-02-07-nginx-502/output/nginx-status.txt 2>&1

# Check nginx error log
ssh_session_send session="sess-xxx" command="tail -50 /var/log/nginx/error.log" > ~/.ssh-workdir/rock-5t/2026-02-07-nginx-502/output/nginx-error.txt
```

### Step 4: Check PHP-FPM

```bash
# Check PHP-FPM status
ssh_session_send session="sess-xxx" command="systemctl status php8.2-fpm" > ~/.ssh-workdir/rock-5t/2026-02-07-nginx-502/output/php-fpm-status.txt 2>&1

# Check PHP-FPM error log
ssh_session_send session="sess-xxx" command="tail -50 /var/log/php8.2-fpm.log" > ~/.ssh-workdir/rock-5t/2026-02-07-nginx-502/output/php-fpm-error.txt

# Check PHP-FPM socket
ssh_session_send session="sess-xxx" command="ls -la /run/php/php8.2-fpm.sock" > ~/.ssh-workdir/rock-5t/2026-02-07-nginx-502/output/php-socket.txt
```

### Step 5: Check Listening Ports

```bash
# Check what's listening on ports 80 and 443
ssh_session_send session="sess-xxx" command="ss -tulpn | grep -E ':80|:443'" > ~/.ssh-workdir/rock-5t/2026-02-07-nginx-502/output/ports.txt

# Check nginx worker processes
ssh_session_send session="sess-xxx" command="ps aux | grep nginx" > ~/.ssh-workdir/rock-5t/2026-02-07-nginx-502/output/nginx-processes.txt
```

### Step 6: Test Localhost Connection

```bash
# Test nginx response locally
ssh_session_send session="sess-xxx" command="curl -s -o /dev/null -w '%{http_code}' http://localhost" > ~/.ssh-workdir/rock-5t/2026-02-07-nginx-502/output/curl-localhost.txt

# Test PHP-FPM socket directly
ssh_session_send session="sess-xxx" command="curl -s -o /dev/null -w '%{http_code}' http://localhost/status" > ~/.ssh-workdir/rock-5t/2026-02-07-nginx-502/output/curl-status.txt
```

## Root Cause Analysis

### Step 7: Examine Configuration

```bash
# Save nginx configuration
ssh_session_send session="sess-xxx" command="cat /etc/nginx/sites-available/default" > ~/.ssh-workdir/rock-5t/2026-02-07-nginx-502/config/nginx-site.txt

# Save PHP-FPM pool configuration
ssh_session_send session="sess-xxx" command="cat /etc/php/8.2/fpm/pool.d/www.conf | grep -E 'listen|user|group|socket'" > ~/.ssh-workdir/rock-5t/2026-02-07-nginx-502/config/php-fpm-pool.txt
```

### Step 8: Check Resource Usage

```bash
# Check disk space
ssh_session_send session="sess-xxx" command="df -h" > ~/.ssh-workdir/rock-5t/2026-02-07-nginx-502/output/disk.txt

# Check memory
ssh_session_send session="sess-xxx" command="free -h" > ~/.ssh-workdir/rock-5t/2026-02-07-nginx-502/output/memory.txt

# Check for OOM kills
ssh_session_send session="sess-xxx" command="dmesg | grep -i 'killed process'" | tail -20 > ~/.ssh-workdir/rock-5t/2026-02-07-nginx-502/output/oom.txt
```

## Identify the Issue

Based on investigation, the issue is:

```
PHP-FPM socket permissions are wrong:
- Socket exists but nginx can't access it
- Error: "Permission denied while connecting to upstream"
```

### Evidence from logs:

```bash
# Nginx error (from nginx-error.txt):
2026/02/07 10:15:01 [crit] 1234#1234: *5678 connect() to unix:/run/php/php8.2-fpm.sock failed (13: Permission denied) while connecting to upstream
```

## Resolution

### Step 9: Fix the Issue

```bash
# Check socket permissions
ssh_session_send session="sess-xxx" command="ls -la /run/php/php8.2-fpm.sock"
```

Response shows socket is owned by root:root with 0660 permissions.

```bash
# Fix socket ownership
ssh_session_send session="sess-xxx" command="sudo chown www-data:www-data /run/php/php8.2-fpm.sock"
ssh_session_send session="sess-xxx" command="sudo chmod 666 /run/php/php8.2-fpm.sock"

# Restart services
ssh_session_send session="sess-xxx" command="sudo systemctl restart php8.2-fpm"
ssh_session_send session="sess-xxx" command="sudo systemctl restart nginx"

# Verify both are running
ssh_session_send session="sess-xxx" command="systemctl status php8.2-fpm | grep Active"
ssh_session_send session="sess-xxx" command="systemctl status nginx | grep Active"
```

### Step 10: Verify Fix

```bash
# Test from local
ssh_session_send session="sess-xxx" command="curl -s -o /dev/null -w '%{http_code}' http://localhost" > ~/.ssh-workdir/rock-5t/2026-02-07-nginx-502/output/verify-fix.txt

# Should return 200
```

## Documentation

### Step 11: Write Summary

```bash
cat > ~/.ssh-workdir/rock-5t/2026-02-07-nginx-502/summary.md << 'EOF'
# Nginx 502 Troubleshooting Summary - 2026-02-07

## Issue
- **Symptom**: nginx returning 502 Bad Gateway
- **Started**: 2026-02-07 10:00 UTC
- **Environment**: rock-5t, nginx + PHP-FPM 8.2

## Investigation

### Commands Executed
1. `systemctl status nginx` - nginx active but not handling requests
2. `tail -50 /var/log/nginx/error.log` - Found permission denied errors
3. `systemctl status php8.2-fpm` - PHP-FPM running
4. `ls -la /run/php/php8.2-fpm.sock` - Socket exists with wrong permissions

### Logs Examined
- /var/log/nginx/error.log
- /var/log/php8.2-fpm.log

### Configs Examined
- /etc/nginx/sites-available/default
- /etc/php/8.2/fpm/pool.d/www.conf

## Root Cause

**PHP-FPM socket permissions**

The PHP-FPM socket `/run/php/php8.2-fpm.sock` was owned by `root:root` with `0660` permissions, preventing nginx (running as `www-data`) from connecting.

## Resolution

### Fix Applied
```bash
sudo chown www-data:www-data /run/php/php8.2-fpm.sock
sudo chmod 666 /run/php/php8.2-fpm.sock
sudo systemctl restart php8.2-fpm
sudo systemctl restart nginx
```

### Verification
- nginx returns HTTP 200
- No more permission denied errors
- PHP-FPM responding on socket

## Prevention

### Permanent Fix
Update PHP-FPM pool config `/etc/php/8.2/fpm/pool.d/www.conf`:
```
listen.owner = www-data
listen.group = www-data
listen.mode = 0660
```

Then restart: `sudo systemctl restart php8.2-fpm`

## Files Generated

### Commands Log
- commands.md: All troubleshooting commands

### Outputs
- nginx-status.txt: Nginx service status
- nginx-error.txt: Nginx error log
- php-fpm-status.txt: PHP-FPM status
- php-fpm-error.txt: PHP-FPM error log
- php-socket.txt: Socket permissions
- ports.txt: Listening ports
- curl-localhost.txt: Local connection test
- curl-status.txt: Status endpoint test
- disk.txt: Disk space check
- memory.txt: Memory usage
- oom.txt: OOM kill log
- verify-fix.txt: Post-fix verification

### Configs
- nginx-site.txt: Nginx site configuration
- php-fpm-pool.txt: PHP-FPM pool configuration

## Lessons Learned

1. **Always check socket permissions** - nginx and PHP-FPM need compatible ownership
2. **Check logs first** - Error messages usually point to the issue
3. **Document configuration** - Keep copies of working configs
4. **Permanent fix** - Don't just fix symptoms, fix the root cause in config

## Next Steps

1. ✅ Apply permanent fix to PHP-FPM pool config
2. ✅ Monitor for 24 hours
3. Schedule follow-up check: 2026-02-08
EOF
```

### Step 12: Close Session

```bash
ssh_session_close session="sess-xxx"
```

## Permanent Fix (Apply to Config)

```bash
# Apply permanent fix to prevent recurrence

# Edit PHP-FPM pool config
ssh_execute server="rock-5t" command="cat /etc/php/8.2/fpm/pool.d/www.conf | grep -E '^listen|^listen.owner|^listen.group|^listen.mode'"

# Expected output shows missing/broken settings

# Update config
ssh_execute server="rock-5t" command="sudo sed -i 's/^listen = \/run\/php\/php8.2-fpm.sock/listen = \/run\/php\/php8.2-fpm.sock\nlisten.owner = www-data\nlisten.group = www-data\nlisten.mode = 0660/' /etc/php/8.2/fpm/pool.d/www.conf"

# Restart PHP-FPM
ssh_execute server="rock-5t" command="sudo systemctl restart php8.2-fpm"

# Verify
ssh_execute server="rock-5t" command="cat /etc/php/8.2/fpm/pool.d/www.conf | grep -E 'listen\.(owner|group|mode)'"
```

## Complete Workdir Structure

```
~/.ssh-workdir/
└── rock-5t/
    └── 2026-02-07-nginx-502/
        ├── commands.md           # Executed commands
        ├── summary.md           # Troubleshooting summary
        ├── output/
        │   ├── nginx-status.txt
        │   ├── nginx-error.txt
        │   ├── php-fpm-status.txt
        │   ├── php-fpm-error.txt
        │   ├── php-socket.txt
        │   ├── ports.txt
        │   ├── curl-localhost.txt
        │   ├── curl-status.txt
        │   ├── disk.txt
        │   ├── memory.txt
        │   ├── oom.txt
        │   └── verify-fix.txt
        └── config/
            ├── nginx-site.txt
            └── php-fpm-pool.txt
```

## Key Takeaways

1. **Create workdir first** - Organize all investigation data
2. **Save all outputs** - Logs, configs, test results
3. **Use session** - Maintain context during investigation
4. **Check logs first** - Error messages point to root cause
5. **Document findings** - Summary helps future troubleshooting
6. **Apply permanent fix** - Don't just fix symptoms
7. **Schedule follow-up** - Verify fix over time

### references/comparison.md

# Comparing Historical Data

This document describes how to compare SSH operation results over time using the workdir structure.

## Comparison Use Cases

| Use Case | What to Compare | Why |
|----------|-----------------|-----|
| **Trend analysis** | Disk usage over weeks | Detect gradual capacity issues |
| **Problem diagnosis** | Before/after system state | Identify what changed |
| **Performance tuning** | CPU/memory under load | Measure impact of changes |
| **Security audit** | Service configurations | Detect unauthorized changes |

## Comparison Methods

### 1. Simple Diff

```bash
# Compare disk usage
diff ~/.ssh-workdir/{hostname}/2026-02-01-system-check/output/df-h.txt \
     ~/.ssh-workdir/{hostname}/2026-02-07-system-check/output/df-h.txt
```

### 2. Side-by-Side Comparison

```bash
# Use diff -y for side-by-side
diff -y ~/.ssh-workdir/{hostname}/2026-02-01-system-check/output/df-h.txt \
       ~/.ssh-workdir/{hostname}/2026-02-07-system-check/output/df-h.txt
```

### 3. Structured Comparison (JSON)

Compare structured data like `status.json`:

```bash
# Extract specific fields
cat ~/.ssh-workdir/{hostname}/2026-02-01-system-check/status.json | jq '.disk'
cat ~/.ssh-workdir/{hostname}/2026-02-07-system-check/status.json | jq '.disk'
```

### 4. Custom Comparison Script

```bash
#!/bin/bash
# compare-status.sh - Compare two status snapshots

OLD_DIR="$1"
NEW_DIR="$2"

echo "=== Disk Comparison ==="
diff "$OLD_DIR/output/df-h.txt" "$NEW_DIR/output/df-h.txt" || true

echo "=== Memory Comparison ==="
diff "$OLD_DIR/output/memory.txt" "$NEW_DIR/output/memory.txt" || true

echo "=== Summary Comparison ==="
diff "$OLD_DIR/summary.md" "$NEW_DIR/summary.md" || true
```

## Comparison Workflows

### Daily System Check Comparison

```bash
# Compare today vs yesterday
bash scripts/compare-status.sh \
  ~/.ssh-workdir/{hostname}/2026-02-06-system-check \
  ~/.ssh-workdir/{hostname}/2026-02-07-system-check
```

Expected output:
```
=== Disk Comparison ===
< /dev/sda1      70%      14G      4.3G
---
> /dev/sda1      75%      15G      3.7G

=== Summary Comparison ===
< - Disk: 70% (4.3GB free)
> - Disk: 75% (3.7GB free)
```

### Weekly Trend Analysis

```bash
# Collect all disk usage from weekly checks
cat > /tmp/disk-trend.txt << 'EOF'
2026-02-01: 65%
2026-02-02: 68%
2026-02-03: 70%
2026-02-04: 72%
2026-02-05: 75%
2026-02-06: 78%
2026-02-07: 80%
EOF

# Analyze trend
cat /tmp/disk-trend.txt
# At this rate, disk will be full in ~2 weeks
```

### Before/After Deployment Comparison

```bash
# Before deployment
mkdir -p ~/.ssh-workdir/{hostname}/2026-02-07-before-deploy/output
ssh_execute server="{hostname}" command="df -h" > ~/.ssh-workdir/{hostname}/2026-02-07-before-deploy/output/df-h.txt
ssh_execute server="{hostname}" command="free -h" > ~/.ssh-workdir/{hostname}/2026-02-07-before-deploy/output/memory.txt

# Deploy...

# After deployment
mkdir -p ~/.ssh-workdir/{hostname}/2026-02-07-after-deploy/output
ssh_execute server="{hostname}" command="df -h" > ~/.ssh-workdir/{hostname}/2026-02-07-after-deploy/output/df-h.txt
ssh_execute server="{hostname}" command="free -h" > ~/.ssh-workdir/{hostname}/2026-02-07-after-deploy/output/memory.txt

# Compare
bash scripts/compare-status.sh \
  ~/.ssh-workdir/{hostname}/2026-02-07-before-deploy \
  ~/.ssh-workdir/{hostname}/2026-02-07-after-deploy
```

### Service Change Detection

```bash
# Before
mkdir -p ~/.ssh-workdir/{hostname}/2026-02-07-before-change/output
ssh_execute server="{hostname}" command="systemctl list-units --type=service --state=running" > \
  ~/.ssh-workdir/{hostname}/2026-02-07-before-change/output/services.txt

# After
mkdir -p ~/.ssh-workdir/{hostname}/2026-02-07-after-change/output
ssh_execute server="{hostname}" command="systemctl list-units --type=service --state=running" > \
  ~/.ssh-workdir/{hostname}/2026-02-07-after-change/output/services.txt

# Find differences
comm -13 <(sort ~/.ssh-workdir/{hostname}/2026-02-07-before-change/output/services.txt) \
       <(sort ~/.ssh-workdir/{hostname}/2026-02-07-after-change/output/services.txt)
```

## Comparison Commands Reference

### Basic Diff

```bash
diff <file1> <file2>
```

### Side-by-Side

```bash
diff -y <file1> <file2>
diff --width=150 -y <file1> <file2>
```

### Unified Format

```bash
diff -u <file1> <file2>
```

### Ignore Whitespace

```bash
diff -w <file1> <file2>
diff -b <file1> <file2>
```

### Binary Files

```bash
cmp <file1> <file2>
```

### JSON Comparison

```bash
# Extract and compare specific fields
diff <(jq -S '.disk' old.json) <(jq -S '.disk' new.json)
diff <(jq '.services | keys' old.json) <(jq '.services | keys' new.json)
```

## Comparison Report Template

Create a comparison report:

```markdown
# Comparison Report: {hostname}

## Compared Period
- Before: {date1}
- After: {date2}
- Duration: {N} days

## Metrics Compared

### Disk Usage
| Metric | Before | After | Change |
|--------|--------|-------|--------|
| /dev/sda1 | 70% | 75% | +5% |
| /home | 45% | 48% | +3% |

### Memory
| Metric | Before | After | Change |
|--------|--------|-------|--------|
| Used | 8GB | 9GB | +1GB |
| Available | 8GB | 7GB | -1GB |

### Services
| Service | Before | After | Status |
|---------|--------|-------|--------|
| nginx | Running | Running | ✓ |
| docker | Running | Running | ✓ |
| postgres | Running | Stopped | ⚠️ |

## Key Findings

1. Disk usage increased by 5%
2. Memory usage increased by 1GB
3. PostgreSQL service stopped - investigate

## Recommendations

1. Clean up disk space
2. Check PostgreSQL service
3. Monitor memory usage
```

## Automated Comparison Tools

### compare-snapshots.sh

```bash
#!/bin/bash
# compare-snapshots.sh - Compare two snapshots and generate report

OLD="$1"
NEW="$2"

if [ -z "$OLD" ] || [ -z "$NEW" ]; then
    echo "Usage: $0 <old-snapshot-dir> <new-snapshot-dir>"
    exit 1
fi

cat << EOF
# Comparison Report
Generated: $(date)

## Snapshots Compared
- Before: $OLD
- After: $NEW

## Disk Usage
EOF

if [ -f "$OLD/output/df-h.txt" ] && [ -f "$NEW/output/df-h.txt" ]; then
    diff -u "$OLD/output/df-h.txt" "$NEW/output/df-h.txt" || true
else
    echo "Disk comparison: files not found"
fi

cat << EOF

## Memory Usage
EOF

if [ -f "$OLD/output/memory.txt" ] && [ -f "$NEW/output/memory.txt" ]; then
    diff -u "$OLD/output/memory.txt" "$NEW/output/memory.txt" || true
else
    echo "Memory comparison: files not found"
fi

cat << EOF

## Summary
EOF

if [ -f "$OLD/summary.md" ] && [ -f "$NEW/summary.md" ]; then
    echo "=== Previous Summary ==="
    cat "$OLD/summary.md"
    echo ""
    echo "=== Current Summary ==="
    cat "$NEW/summary.md"
else
    echo "Summary comparison: files not found"
fi
```

## Best Practices for Comparison

1. **Use consistent naming**: Always use `YYYY-MM-DD-{topic}` format
2. **Save structured data**: Use `status.json` for machine-readable comparisons
3. **Document context**: Add notes about why you're comparing
4. **Automate comparisons**: Use scripts for regular comparisons
5. **Track trends**: Keep historical data for trend analysis
6. **Share findings**: Export comparison reports for team review

### references/sessions.md

# Session Management Deep Dive

This document provides detailed information about SSH session management using MCP ssh-manager.

## Session Lifecycle

### 1. Check Existing Sessions

Always check for existing sessions before starting a new one:

```bash
ssh_session_list
```

Response format:
```json
[
  {
    "id": "session-123",
    "name": "deploy",
    "server": "rock5t",
    "state": "active",
    "started": "2026-02-07T10:00:00Z"
  }
]
```

### 2. Start a Session

```bash
ssh_session_start server="rock5t" name="deploy"
```

Response includes:
- `session_id`: Unique identifier for the session
- `name`: Optional name for identification
- `server`: Target server name
- `state`: Session state (connecting, connected, etc.)

### 3. Send Commands

```bash
ssh_session_send session="{session_id}" command="cd /home/imax"
ssh_session_send session="{session_id}" command="pwd"  # Will be in /home/imax
```

### 4. Close Session

```bash
ssh_session_close session="{session_id}"
# or close all sessions
ssh_session_close session="all"
```

## Session State Management

### Checking Session State

```bash
ssh_connection_status action="status"
```

States:
- **connecting**: Session is being established
- **connected**: Active and ready for commands
- **idle**: Connected but no recent activity
- **expired**: Server-side timeout occurred
- **closed**: Session was explicitly closed

### Reconnecting Expired Sessions

If a session becomes unresponsive:

```bash
# Check current state
ssh_connection_status action="status"

# If expired, create new session
ssh_session_start server="rock5t" name="retry-task"
```

### Session Persistence

Sessions persist based on:
1. **Server configuration**: `/etc/ssh/sshd_config`
   ```
   ClientAliveInterval 60
   ClientAliveCountMax 3
   ```
   - `ClientAliveInterval`: Seconds between keepalive checks
   - `ClientAliveCountMax`: Max unanswered keepalives before disconnect
   - Default: 60s × 3 = 3 minutes of inactivity

2. **Network stability**: Unstable networks may cause disconnects

3. **Server restart**: Always terminates sessions

## Session Best Practices

### For Short Tasks

```bash
# No session needed
ssh_execute server="rock5t" command="df -h"
ssh_execute server="rock5t" command="free -h"
```

### For Multi-step Tasks

```bash
# Check existing
ssh_session_list

# Start session
ssh_session_start server="rock5t" name="deployment"

# Execute steps
ssh_session_send session="{id}" command="cd /home/imax/app"
ssh_session_send session="{id}" command="git pull"
ssh_session_send session="{id}" command="npm install"
ssh_session_send session="{id}" command="npm run build"
ssh_session_send session="{id}" command="pm2 restart app"

# Close
ssh_session_close session="{id}"
```

### For Long-running Monitoring

```bash
# Start session with monitoring
ssh_session_start server="rock5t" name="monitor-log"

# Periodic checks (session stays alive)
ssh_session_send session="{id}" command="tail -n 100 /var/log/app.log"
sleep 60
ssh_session_send session="{id}" command="tail -n 100 /var/log/app.log"

# Close
ssh_session_close session="{id}"
```

## Session Troubleshooting

### Session Becomes Unresponsive

1. **Check session state**
   ```bash
   ssh_connection_status action="status"
   ```

2. **Try ping**
   ```bash
   ssh_session_send session="{id}" command="echo pong"
   ```

3. **If still unresponsive, create new session**
   ```bash
   ssh_session_start server="rock5t" name="replacement"
   ```

### Connection Dropped

If connection drops:

1. Check network connectivity
2. Verify server is online: `ssh_connection_status action="status"`
3. Start new session if needed

### Too Many Sessions

If you have many idle sessions:

```bash
# List all sessions
ssh_session_list

# Close specific session
ssh_session_close session="{id}"

# Or close all
ssh_session_close session="all"
```

## Server-Side Configuration

For longer session timeouts, server admin can configure `/etc/ssh/sshd_config`:

```
# Keepalive settings
ClientAliveInterval 120      # 2 minutes
ClientAliveCountMax 10       # 10 checks = 20 minutes total

# Or disable keepalive (not recommended)
ClientAliveInterval 0
```

Reload SSH daemon after changes:
```bash
sudo systemctl reload sshd
```

## Session and Workdir Integration

Combine sessions with workdir for complete tracking:

```bash
# 1. Create workdir
mkdir -p ~/.ssh-workdir/rock5t/2026-02-07-deployment/output

# 2. Start session
ssh_session_start server="rock5t" name="deployment"

# 3. Log and execute
echo "## Deployment Commands" > ~/.ssh-workdir/rock5t/2026-02-07-deployment/commands.md
echo "git pull" >> ~/.ssh-workdir/rock5t/2026-02-07-deployment/commands.md

ssh_session_send session="{id}" command="git pull origin main" > ~/.ssh-workdir/rock5t/2026-02-07-deployment/output/git-pull.txt

# 4. Continue logging
echo "npm install" >> ~/.ssh-workdir/rock5t/2026-02-07-deployment/commands.md
ssh_session_send session="{id}" command="npm install" > ~/.ssh-workdir/rock5t/2026-02-07-deployment/output/npm-install.txt

# 5. Close session
ssh_session_close session="{id}"

# 6. Write summary
echo "## Deployment Summary" > ~/.ssh-workdir/rock5t/2026-02-07-deployment/summary.md
echo "Status: Successful" >> ~/.ssh-workdir/rock5t/2026-02-07-deployment/summary.md
echo "Git commit: $(cat ~/.ssh-workdir/rock5t/2026-02-07-deployment/output/git-pull.txt | grep -o 'commit [a-f0-9]*')" >> ~/.ssh-workdir/rock5t/2026-02-07-deployment/summary.md
```

### references/workspace.md

# Workdir Structure and Usage

This document describes how to organize SSH operation results using the workdir structure for sustainable reuse and comparison.

## Purpose

Store SSH operation results per host in an organized structure that enables:
- Historical tracking of operations
- Comparison over time
- Context reuse for troubleshooting
- Team sharing of findings

## Directory Structure

```
~/.ssh-workdir/
└── {hostname}/
    └── {YYYY-MM-DD}-{topic}/
        ├── commands.md     # Executed commands
        ├── output/        # Command outputs
        │   ├── {command}.txt
        │   └── ...
        ├── status.json    # Host status snapshot
        └── summary.md     # Findings and notes
```

## Examples

### System Check

```
~/.ssh-workdir/
└── rock-5t/
    └── 2026-02-07-system-check/
        ├── commands.md
        ├── output/
        │   ├── df-h.txt
        │   ├── cpu.txt
        │   ├── memory.txt
        │   └── network.txt
        ├── status.json
        └── summary.md
```

### Deployment

```
~/.ssh-workdir/
└── rock-5t/
    └── 2026-02-07-deployment/
        ├── commands.md
        ├── output/
        │   ├── git-pull.txt
        │   ├── npm-install.txt
        │   └── build.txt
        ├── status.json
        └── summary.md
```

### Troubleshooting

```
~/.ssh-workdir/
└── rock-5t/
    └── 2026-02-07-nginx-issue/
        ├── commands.md
        ├── output/
        │   ├── nginx-error-log.txt
        │   ├── nginx-config.txt
        │   └── curl-test.txt
        ├── status.json
        └── summary.md
```

## Creating Workdir

### Manual Creation

```bash
# Create workdir
mkdir -p ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/output

# Create tracking files
touch ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/commands.md
touch ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/summary.md
```

### With Script

```bash
# Using provided script
bash scripts/create-workdir.sh {hostname} {YYYY-MM-DD}-{topic}
```

## Logging Commands

### Add Single Command

```bash
echo "## $(date +%Y-%m-%d\ %H:%M:%S)" >> ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/commands.md
echo "df -h" >> ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/commands.md
```

### Add Multiple Commands

```bash
cat > ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/commands.md << 'EOF'
## System Check Commands

### Disk
df -h

### Memory
free -h

### CPU
top -bn1 | head -20
EOF
```

### Execute and Save

```bash
# Execute and save output
ssh_execute server="{hostname}" command="df -h" > ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/output/df-h.txt
```

## Saving Outputs

### Save Single Output

```bash
# Command with file
ssh_execute server="{hostname}" command="df -h" > ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/output/df-h.txt

# Command with grep
ssh_execute server="{hostname}" command="grep error /var/log/syslog" > ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/output/errors.txt
```

### Capture Multiple Outputs

```bash
# Create output directory
mkdir -p ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/output

# Capture multiple status commands
ssh_execute server="{hostname}" command="df -h" > ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/output/df-h.txt
ssh_execute server="{hostname}" command="free -h" > ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/output/memory.txt
ssh_execute server="{hostname}" command="top -bn1 | head -20" > ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/output/cpu.txt
ssh_execute server="{hostname}" command="netstat -tulpn" > ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/output/network.txt
```

## Saving Status Snapshot

### Full Health Check

```bash
# Get comprehensive health check
ssh_health_check server="{hostname}" > ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/status.json
```

### Custom Status

```bash
# Create custom status snapshot
cat > ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/status.json << 'EOF'
{
  "hostname": "rock-5t",
  "checked_at": "2026-02-07T10:00:00Z",
  "disk": {
    "command": "df -h",
    "result": "..."
  },
  "memory": {
    "command": "free -h",
    "result": "..."
  },
  "services": {
    "command": "systemctl list-units --type=service --state=running",
    "result": "..."
  }
}
EOF
```

## Writing Summaries

### Simple Summary

```markdown
# Deployment Summary

## Status
- Success: Yes
- Duration: 5 minutes

## Changes
- Updated to latest main branch
- Installed 23 npm packages
- Built production bundle

## Next Steps
- Monitor error logs
- Verify with curl test
```

### Detailed Summary

```markdown
# System Check Summary - 2026-02-07

## Overview
Regular weekly system health check.

## Disk
- Root: 75% used (15GB/20GB)
- /home: 45% used
- /var: 60% used
- Action needed: Clean up /var/log

## Memory
- Total: 16GB
- Used: 8GB (50%)
- Swap: 2GB/4GB

## Services
- nginx: Running ✅
- docker: Running ✅
- postgres: Running ✅
- fail2ban: Running ✅

## Issues Found
- /var/log at 85% capacity
- 3 failed login attempts in auth.log

## Recommendations
- Clean old log files in /var/log
- Review failed login attempts
- Consider expanding /var partition
```

## Reusing Previous Context

### Check Recent Work

```bash
# List recent workdirs
ls -la ~/.ssh-workdir/{hostname}/

# Output:
# drwxr-xr-x 2 user user 4096 Feb  5 2026-02-05-system-check
# drwxr-xr-x 2 user user 4096 Feb  6 2026-02-06-deployment
# drwxr-xr-x 2 user user 4096 Feb  7 2026-02-07-system-check
```

### Read Previous Summary

```bash
cat ~/.ssh-workdir/{hostname}/2026-02-05-system-check/summary.md
```

### Compare Outputs

```bash
# Compare disk usage over time
diff ~/.ssh-workdir/{hostname}/2026-02-05-system-check/output/df-h.txt \
     ~/.ssh-workdir/{hostname}/2026-02-07-system-check/output/df-h.txt

# Compare memory
diff ~/.ssh-workdir/{hostname}/2026-02-05-system-check/output/memory.txt \
     ~/.ssh-workdir/{hostname}/2026-02-07-system-check/output/memory.txt
```

### Continue Previous Work

```bash
# Check previous commands
cat ~/.ssh-workdir/{hostname}/2026-02-05-deployment/commands.md

# Create new workdir for continuation
mkdir -p ~/.ssh-workdir/{hostname}/2026-02-07-deployment-continued/output

# Reference previous work
echo "## Continuation of 2026-02-05 deployment" >> ~/.ssh-workdir/{hostname}/2026-02-07-deployment-continued/summary.md
echo "Previous work: 2026-02-05-deployment" >> ~/.ssh-workdir/{hostname}/2026-02-07-deployment-continued/summary.md
```

## Cross-Host Comparison

### Compare Multiple Hosts

```bash
# Get latest disk check from each host
cat ~/.ssh-workdir/{host1}/2026-02-07-system-check/output/df-h.txt
cat ~/.ssh-workdir/{host2}/2026-02-07-system-check/output/df-h.txt
cat ~/.ssh-workdir/{host3}/2026-02-07-system-check/output/df-h.txt
```

### Create Comparison Report

```markdown
# Cross-Host Comparison - 2026-02-07

## Disk Usage

### Host1
- Root: 75% used

### Host2  
- Root: 45% used

### Host3
- Root: 80% used ⚠️

## Memory

### Host1: 8GB/16GB (50%)
### Host2: 4GB/8GB (50%)
### Host3: 12GB/16GB (75%) ⚠️
```

## Integration with MCP Commands

### Complete Workflow Example

```bash
# 1. Create workdir
mkdir -p ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/output

# 2. Start session
ssh_session_start server="{hostname}" name="{topic}"

# 3. Execute and log
ssh_session_send session="{session_id}" command="df -h" > ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/output/df-h.txt
ssh_session_send session="{session_id}" command="free -h" > ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/output/memory.txt
ssh_session_send session="{session_id}" command="top -bn1" > ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/output/cpu.txt

# 4. Close session
ssh_session_close session="{session_id}"

# 5. Save health check
ssh_health_check server="{hostname}" > ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/status.json

# 6. Write summary
cat > ~/.ssh-workdir/{hostname}/{YYYY-MM-DD}-{topic}/summary.md << 'EOF'
# System Check Summary - {date}

## Overview
Automated system health check.

## Disk
{df -h output}

## Memory
{free -h output}

## CPU
{top output}

## Issues
None detected.

## Recommendations
None.
EOF
```

## Best Practices

1. **Consistent naming**: Use `YYYY-MM-DD-{topic}` format
2. **Save outputs**: Don't just log commands, save their outputs
3. **Write summaries**: Quick reference for future you
4. **Compare over time**: Use diff to see changes
5. **Group related work**: Multiple commands in same workdir
6. **Clean up**: Remove old workdirs periodically (keep last N)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "imaxtomas",
  "slug": "mcp-ssh-manager",
  "displayName": "MCP SSH Manager",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1770463776741,
    "commit": "https://github.com/openclaw/skills/commit/3f716786f43a1d7edad5da1727ccd315542fd2b4"
  },
  "history": []
}
```

### scripts/create-workdir.sh

```shell
#!/bin/bash
# create-workdir.sh - Create new workdir structure for SSH operations

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Usage
usage() {
    echo "Usage: $0 <hostname> <YYYY-MM-DD-topic>"
    echo ""
    echo "Examples:"
    echo "  $0 rock-5t 2026-02-07-system-check"
    echo "  $0 rock-5t 2026-02-07-deployment"
    echo ""
    exit 1
}

# Check arguments
if [ -z "$1" ] || [ -z "$2" ]; then
    echo -e "${RED}Error: Missing arguments${NC}"
    usage
fi

HOSTNAME="$1"
TOPIC="$2"
WORKDIR_BASE="${HOME}/.ssh-workdir"

# Validate hostname format
if [[ ! "$HOSTNAME" =~ ^[a-zA-Z0-9][a-zA-Z0-9.-]*$ ]]; then
    echo -e "${RED}Error: Invalid hostname format${NC}"
    exit 1
fi

# Validate topic format
if [[ ! "$TOPIC" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}- ]]; then
    echo -e "${YELLOW}Warning: Topic should start with YYYY-MM-DD- for consistency${NC}"
fi

# Create directory structure
WORKDIR="${WORKDIR_BASE}/${HOSTNAME}/${TOPIC}"
OUTPUT_DIR="${WORKDIR}/output"

echo -e "${GREEN}Creating workdir...${NC}"
echo "  Hostname: ${HOSTNAME}"
echo "  Topic: ${TOPIC}"
echo "  Path: ${WORKDIR}"

# Create directories
mkdir -p "${OUTPUT_DIR}"

# Create tracking files
touch "${WORKDIR}/commands.md"
touch "${WORKDIR}/summary.md"

# Create commands.md template
cat > "${WORKDIR}/commands.md" << EOF
# Commands Log - ${TOPIC}

## Metadata
- Hostname: ${HOSTNAME}
- Created: $(date -Iseconds)
- Purpose: ${TOPIC}

## Commands

### Pre-operation
1. 

### Main operations

### Post-operation

EOF

# Create summary.md template
cat > "${WORKDIR}/summary.md" << 'EOF'
# Summary - 

## Overview

## Findings

## Actions Taken

## Issues Found

## Recommendations

## Next Steps

EOF

# Set permissions
chmod 700 "${WORKDIR}"
chmod 600 "${WORKDIR}/commands.md"
chmod 600 "${WORKDIR}/summary.md"
chmod 755 "${OUTPUT_DIR}"

echo ""
echo -e "${GREEN}✅ Workdir created successfully!${NC}"
echo ""
echo "Structure:"
find "${WORKDIR}" -type f | sed "s|${WORKDIR}|  .|g"
echo ""
echo "To use:"
echo "  cd ${WORKDIR}"
echo ""
echo "To log a command:"
echo "  echo 'command' >> ${WORKDIR}/commands.md"
echo ""
echo "To save output:"
echo "  ssh_execute server=\"${HOSTNAME}\" command=\"df -h\" > ${WORKDIR}/output/df-h.txt"
```

### scripts/log-command.sh

```shell
#!/bin/bash
# log-command.sh - Log a command to the workdir commands.md

set -e

# Usage
usage() {
    echo "Usage: $0 <command>"
    echo ""
    echo "Examples:"
    echo "  $0 'df -h'"
    echo "  $0 'free -h'"
    echo ""
    exit 1
}

# Check for workdir
WORKDIR="${PWD}"

# Check if we're in a workdir
if [ ! -f "${WORKDIR}/commands.md" ]; then
    echo "Error: Not in a workdir (commands.md not found)"
    echo "Usage: $0 <workdir-path> <command>"
    echo ""
    echo "Alternative: Specify workdir path"
    echo "  $0 /path/to/workdir 'command'"
    exit 1
fi

# Get command from argument or stdin
if [ -n "$1" ]; then
    COMMAND="$1"
else
    COMMAND=$(cat)
fi

# Validate command
if [ -z "$COMMAND" ]; then
    echo "Error: No command provided"
    usage
fi

# Log command with timestamp
echo "## $(date -Iseconds)" >> "${WORKDIR}/commands.md"
echo "\`${COMMAND}\`" >> "${WORKDIR}/commands.md"
echo "" >> "${WORKDIR}/commands.md"

echo "Command logged:"
echo "  ${COMMAND}"
echo ""
echo "Total commands logged: $(grep -c '^\## ' "${WORKDIR}/commands.md")"
```

### scripts/save-status.sh

```shell
#!/bin/bash
# save-status.sh - Capture and save server status to workdir

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Usage
usage() {
    echo "Usage: $0 <server-name> [output-file.json]"
    echo ""
    echo "Examples:"
    echo "  $0 rock-5t"
    echo "  $0 rock-5t current-status.json"
    echo ""
    exit 1
}

# Check arguments
if [ -z "$1" ]; then
    echo -e "${RED}Error: Server name required${NC}"
    usage
fi

SERVER="$1"
OUTPUT_FILE="${2:-status.json}"

# Check for workdir (current directory)
WORKDIR="${PWD}"
if [ ! -f "${WORKDIR}/commands.md" ]; then
    echo -e "${YELLOW}Warning: Not in a workdir${NC}"
    WORKDIR="$HOME/.ssh-workdir/${SERVER}/$(date +%Y-%m-%d)-status"
    mkdir -p "${WORKDIR}/output"
    echo "Using: ${WORKDIR}"
fi

OUTPUT_PATH="${WORKDIR}/${OUTPUT_FILE}"

echo -e "${GREEN}Capturing status for ${SERVER}...${NC}"
echo "Output: ${OUTPUT_PATH}"

# Create status snapshot
STATUS=$(cat > "${OUTPUT_PATH}" << 'EOF'
{
  "hostname": "SERVER_PLACEHOLDER",
  "timestamp": "TIMESTAMP_PLACEHOLDER",
  "disk": {
    "command": "df -h",
    "result": "REPLACE_ME"
  },
  "memory": {
    "command": "free -h",
    "result": "REPLACE_ME"
  },
  "cpu": {
    "command": "top -bn1 | head -5",
    "result": "REPLACE_ME"
  },
  "services": {
    "command": "systemctl list-units --type=service --state=running | wc -l",
    "result": "REPLACE_ME"
  },
  "uptime": {
    "command": "uptime",
    "result": "REPLACE_ME"
  }
}
EOF
)

# Use ssh_execute MCP command to get status
# Note: This script expects to be called with MCP integration
# For standalone use, replace with actual SSH commands

echo "{"
echo "  \"hostname\": \"${SERVER}\","
echo "  \"timestamp\": \"$(date -Iseconds)\","
echo "  \"status\": \"captured\""
echo "}"
echo ""
echo -e "${GREEN}Status saved to ${OUTPUT_PATH}${NC}"

# Note: For actual MCP integration, the SSH commands would be executed via:
# ssh_execute server="${SERVER}" command="df -h"
# and the results saved to the appropriate files
```

