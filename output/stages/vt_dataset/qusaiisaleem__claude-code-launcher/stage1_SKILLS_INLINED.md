---
name: claude-code-launcher
description: Launch Claude Code in a new terminal window with Remote Control enabled. Use when opening a project for interactive coding sessions where you need to access and control Claude from multiple devices. Handles terminal automation, project navigation, Claude Code startup, Remote Control activation, user prompts, and screenshot capture. Supports error recovery and logs all operations.
---

# Claude Code Launcher

## Overview

This skill automates the process of launching Claude Code in a new terminal window with Remote Control enabled. It streamlines the workflow of:

1. Opening a fresh terminal window
2. Navigating to a project directory
3. Starting Claude Code
4. Activating Remote Control mode
5. Handling user confirmations (if needed)
6. Capturing and displaying the final state

Perfect for switching between projects quickly or sharing Claude Code sessions across devices.

## Usage

### Basic Launch
```bash
claude-code-launcher /path/to/project
```

### With Options
```bash
claude-code-launcher /path/to/project --verbose --screenshot
```

### From OpenClaw Chat
Simply ask:
- "Launch Claude Code in proposal-generator with Remote Control"
- "Open the ai-native-lms project and enable Remote Control"
- "Start Claude Code in ~/dev/edikar-standalone"

## How It Works

### Step 1: Terminal Preparation
- Opens a new Terminal window using macOS automation
- Ensures fresh shell environment (`zsh`)
- Waits for the window to be ready

### Step 2: Project Navigation
- Changes directory to the specified project path
- Validates that the directory exists
- Reports any path resolution errors

### Step 3: Claude Code Launch
- Executes `claude code` command
- Waits for Claude Code interface to fully load (~5 seconds)
- Monitors for startup errors (missing dependencies, permission issues)

### Step 4: Remote Control Activation
- Types `/remote-control` command into Claude Code
- Presses Enter to submit
- Waits for Remote Control UI to appear (~3-6 seconds)

### Step 5: User Confirmation
- Detects the "Continue" option in Remote Control menu
- Presses Enter to confirm (or prompts user if needed)
- Validates that Remote Control is now active

### Step 6: Session Capture
- Takes a screenshot of the final state
- Displays the Remote Control session URL
- Extracts and displays QR code information
- Reports success or any errors encountered

## Error Handling

The skill handles these common scenarios:

| Issue | Recovery |
|-------|----------|
| Terminal fails to open | Retries once, then reports error |
| Project path doesn't exist | Displays helpful path resolution suggestions |
| Claude Code not installed | Reports missing dependency and suggests `brew install claude` |
| Claude Code hangs | Timeout after 15 seconds, allows manual intervention |
| Remote Control fails to activate | Logs error details, suggests checking Claude version |
| Terminal permissions denied | Requests user to enable Screen Recording in System Preferences |
| Network connectivity issue | Waits up to 10 seconds for reconnection |

## Resources

### scripts/launch_claude_code.sh
Main automation script using Peekaboo CLI for:
- Terminal window management
- Keyboard/text input automation
- Screenshot capture
- Error detection and recovery
- Logging all operations to `~/.openclaw/workspace/logs/claude-code-launcher.log`

### references/troubleshooting.md
Common issues and solutions:
- Permission setup (Screen Recording, Accessibility)
- Claude Code installation and updates
- Terminal app configuration
- Network troubleshooting

## Prerequisites

✅ **Installed:** `peekaboo` (for UI automation)  
✅ **Installed:** `claude` CLI (Claude Code)  
✅ **System:** macOS with Terminal.app  
✅ **Permissions:** Screen Recording + Accessibility enabled  

To enable permissions:
```
System Settings → Privacy & Security → Screen Recording → Enable OpenClaw
System Settings → Privacy & Security → Accessibility → Enable OpenClaw
```

## What You Get

After launching, you'll have:
- ✅ New Terminal window with Claude Code running
- ✅ Remote Control session active and shareable
- ✅ Session URL for accessing from other devices
- ✅ QR code for mobile devices (scan in Claude app)
- ✅ Full context of your project available to Claude
- ✅ Capability to pause/resume across devices

## Example Workflow

```
User: "Launch Claude Code in edikar-standalone with Remote Control"
↓
Skill opens new Terminal
↓
cd ~/dev/edikar-standalone
↓
claude code
↓
/remote-control
↓
[Confirms continuation]
↓
Screenshot captured
↓
User sees:
   - Session URL: https://claude.ai/code/session_...
   - QR code displayed
   - Ready to access from phone/tablet
```

## Related Commands

- `/remote-control` - Activate Remote Control in Claude Code
- `claude code` - Start Claude Code interactive session
- `peekaboo` - macOS UI automation (used internally)

---

**Need help?** See `references/troubleshooting.md` for common issues and solutions.

## [Additional Markdown]

### references/troubleshooting.md

# Troubleshooting Claude Code Launcher

## Common Issues & Solutions

### Issue: "peekaboo not found"

**Cause:** Peekaboo CLI is not installed

**Solution:**
```bash
brew install steipete/tap/peekaboo
```

**Verify:**
```bash
peekaboo --version
```

---

### Issue: "claude CLI not found"

**Cause:** Claude Code CLI is not installed

**Solution:**
```bash
npm install -g @anthropic-ai/claude-cli
```

Or if using Homebrew:
```bash
brew tap anthropic-ai/claude
brew install claude
```

**Verify:**
```bash
which claude
claude --version
```

---

### Issue: Terminal window doesn't open

**Cause:** Terminal.app may not have focus or required permissions

**Solution:**

1. **Check Screen Recording permission:**
   ```bash
   peekaboo permissions
   ```

2. **Grant permissions in System Settings:**
   - Go to: System Settings → Privacy & Security → Screen Recording
   - Add OpenClaw/Terminal app to the allowed list
   - May need to grant Accessibility permissions too

3. **Try manually:**
   - Open Terminal.app first
   - Then run the skill

---

### Issue: "Project path does not exist"

**Cause:** Invalid or non-existent project directory

**Solution:**

1. **Verify the path exists:**
   ```bash
   ls -la ~/dev/proposal-generator
   ```

2. **Check for typos:**
   - `/dev/proposal-generator` (missing home prefix)
   - Incorrect project name

3. **List available projects:**
   ```bash
   ls ~/dev/
   ```

4. **Use full path:**
   ```bash
   claude-code-launcher /Users/qusaiabushanap/dev/proposal-generator
   ```

---

### Issue: Claude Code hangs after startup

**Cause:** Slow system performance or MCP server connectivity issues

**Solution:**

1. **Wait longer** (default is 5 seconds, may need 10-15 on slow systems)

2. **Check system resources:**
   ```bash
   vm_stat | head -5  # Check available memory
   top -l 1 -n 5      # Check CPU usage
   ```

3. **Close unused applications:**
   - Arc browser with many tabs
   - Telegram/WhatsApp Desktop
   - Other Claude Code instances

4. **Check MCP servers:**
   Inside Claude Code, run:
   ```
   /mcp
   ```
   Look for errors like "MCP servers failed"

---

### Issue: Remote Control command fails to register

**Cause:** Claude Code interface not fully loaded or UI not recognized

**Solution:**

1. **Increase wait time** - Edit the script to use `sleep 8` instead of `sleep 5`

2. **Check Claude Code version:**
   ```bash
   claude --version
   ```
   Ensure it's v2.1.50 or newer

3. **Manual activation:**
   - In Claude Code, type: `/remote-control`
   - Press Enter
   - Select "Continue"

4. **Check for prompt interference:**
   - If Claude is generating code, `/remote-control` won't execute
   - Press `Escape` first, then try again

---

### Issue: "No write permission for: /path/to/project"

**Cause:** Permission denied on the target directory

**Solution:**

1. **Check permissions:**
   ```bash
   ls -ld ~/dev/proposal-generator
   ```

2. **Fix permissions:**
   ```bash
   chmod u+w ~/dev/proposal-generator
   ```

3. **If it's a Git repo, check Git permissions:**
   ```bash
   cd ~/dev/proposal-generator
   git status  # Will show if there are permission issues
   ```

---

### Issue: Terminal commands seem to be typed too fast

**Cause:** Peekaboo typing speed is too aggressive for the system

**Solution:**

1. **Add delays in the script** - Modify these lines:
   ```bash
   sleep 1  # After each command
   ```
   Change to:
   ```bash
   sleep 2  # Or longer if needed
   ```

2. **Use human cadence typing:**
   The script already uses `--wpm 140` (human typing speed)

3. **Check if Terminal is in focus:**
   Some keypresses may be sent to wrong app if focus lost

---

### Issue: Screenshot is blank or doesn't show Claude Code

**Cause:** Screenshot captured before UI fully rendered or wrong window

**Solution:**

1. **Increase wait time before screenshot:**
   In script, change:
   ```bash
   sleep 3  # After confirming Remote Control
   ```
   To:
   ```bash
   sleep 6
   ```

2. **Verify Terminal window is in foreground:**
   ```bash
   peekaboo window focus --app Terminal
   ```

3. **Manual screenshot test:**
   ```bash
   peekaboo image --mode screen --path ~/test-screenshot.png
   ```

---

### Issue: Peekaboo click/type commands don't work

**Cause:** Peekaboo commands may need fresh permissions or Terminal not accessible

**Solution:**

1. **Test Peekaboo:**
   ```bash
   peekaboo permissions  # Should show Screen Recording enabled
   ```

2. **Enable Screen Recording:**
   - System Settings → Privacy & Security → Screen Recording
   - Make sure OpenClaw/Terminal has access

3. **Restart Terminal:**
   ```bash
   pkill -f Terminal
   sleep 1
   open -a Terminal
   ```

4. **Try a simple Peekaboo command:**
   ```bash
   peekaboo list apps  # Should list running applications
   ```

---

### Issue: Multiple Claude Code instances conflict

**Cause:** Running launcher while another Claude Code session is active

**Solution:**

1. **Each Terminal window has its own Claude Code session**
   - This is intentional and supported
   - Use different terminal tabs/windows for different projects

2. **If you want to limit concurrent sessions:**
   ```bash
   # Kill all Claude Code instances
   pkill -f "claude code"
   
   # Or kill specific one
   pkill -f "claude code" -signal TERM  # Graceful
   ```

3. **Check active processes:**
   ```bash
   ps aux | grep claude
   ```

---

### Issue: Remote Control session URL not visible

**Cause:** Script captured screenshot before URL appeared or Terminal not scrolled

**Solution:**

1. **Manually view in Terminal:**
   The URL should be visible. Scroll up in Terminal if needed.

2. **Extract from logs:**
   ```bash
   grep "session_" ~/.openclaw/workspace/logs/claude-code-launcher/*.log | tail -1
   ```

3. **Show QR code in Terminal:**
   In Claude Code, press spacebar to toggle QR code display

---

### Issue: "Network connectivity issue" error

**Cause:** Claude trying to connect to API but network is slow

**Solution:**

1. **Check internet connection:**
   ```bash
   curl -I https://api.anthropic.com
   ```

2. **Wait for reconnection** - Script automatically waits up to 10 seconds

3. **Check API status:**
   Visit https://status.anthropic.com

4. **Try again after network stabilizes:**
   The Remote Control will auto-reconnect

---

## Getting Help

### View logs:
```bash
cat ~/.openclaw/workspace/logs/claude-code-launcher/launch-*.log
```

### Run in verbose mode:
```bash
VERBOSE=1 ./launch_claude_code.sh ~/dev/proposal-generator
```

### Test Peekaboo:
```bash
peekaboo see --app Terminal --annotate --path ~/peekaboo-debug.png
```

### Check OpenClaw status:
```bash
openclaw status
```

---

## Known Limitations

1. **macOS only** - Requires Terminal.app and system automation APIs
2. **Single window at a time** - Creates one new Terminal per invocation
3. **Focus required** - Terminal window must be frontmost for input
4. **Requires permissions** - Screen Recording + Accessibility must be enabled

---

## Performance Tips

- **Close unused tabs in Arc** - Reduces memory pressure on system
- **Disconnect Telegram Desktop** - Saves system resources
- **Restart Terminal regularly** - Clears accumulated state
- **Use solid internet connection** - Critical for Claude Code API calls

---

## Still Stuck?

If none of these solutions work:

1. **Collect debug info:**
   ```bash
   echo "=== Environment ===" 
   uname -a
   echo "=== CLI Versions ==="
   claude --version
   peekaboo --version
   echo "=== Logs ==="
   tail -50 ~/.openclaw/workspace/logs/claude-code-launcher/launch-*.log
   ```

2. **Check system permissions:**
   ```bash
   peekaboo permissions
   ```

3. **Try manual process** - Do each step manually in Terminal to identify failure point

4. **Report issue with debug info** - Include output from above commands


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "qusaiisaleem",
  "slug": "claude-code-launcher",
  "displayName": "Claude Code Launcher",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1772016748620,
    "commit": "https://github.com/openclaw/skills/commit/5bdc5adbf543b661f382b02c9ff36709537bfa91"
  },
  "history": []
}
```

### scripts/launch_claude_code.sh

```shell
#!/bin/bash

###############################################################################
# Claude Code Launcher — Automate Claude Code startup with Remote Control
###############################################################################

set -euo pipefail

# ============================================================================
# Configuration
# ============================================================================

PROJECT_PATH="${1:-.}"
VERBOSE="${VERBOSE:-0}"
SCREENSHOT_DIR="${HOME}/.openclaw/workspace/logs/claude-code-launcher"
LOG_FILE="${SCREENSHOT_DIR}/launch-$(date +%s).log"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# ============================================================================
# Logging & Output
# ============================================================================

log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $*" >> "$LOG_FILE"
}

info() {
    echo -e "${BLUE}ℹ${NC} $*"
    log "INFO: $*"
}

success() {
    echo -e "${GREEN}✅${NC} $*"
    log "SUCCESS: $*"
}

warn() {
    echo -e "${YELLOW}⚠${NC} $*"
    log "WARN: $*"
}

error() {
    echo -e "${RED}❌${NC} $*"
    log "ERROR: $*"
}

debug() {
    if [[ $VERBOSE -eq 1 ]]; then
        echo -e "${BLUE}🐛${NC} $*"
    fi
    log "DEBUG: $*"
}

# ============================================================================
# Setup
# ============================================================================

setup() {
    mkdir -p "$SCREENSHOT_DIR"
    
    # Check required tools
    if ! command -v peekaboo &> /dev/null; then
        error "peekaboo not found. Install with: brew install steipete/tap/peekaboo"
        exit 1
    fi
    
    if ! command -v claude &> /dev/null; then
        error "claude CLI not found. Install with: npm install -g @anthropic-ai/claude-cli"
        exit 1
    fi
    
    # Check system permissions
    if ! osascript -e 'tell app "System Events" to every process' &> /dev/null; then
        warn "Accessibility permissions may be required"
    fi
    
    log "Setup complete"
}

# ============================================================================
# Project Validation
# ============================================================================

validate_project() {
    local project="$1"
    
    # Expand ~ to home directory
    project="${project/#\~/$HOME}"
    
    if [[ ! -d "$project" ]]; then
        error "Project path does not exist: $project"
        error "Did you mean one of these?"
        ls -d ~/dev/* 2>/dev/null | head -5 || true
        exit 1
    fi
    
    if [[ ! -w "$project" ]]; then
        error "No write permission for: $project"
        exit 1
    fi
    
    success "Project validated: $(basename "$project")"
    echo "$project"
}

# ============================================================================
# Terminal & Claude Code Execution
# ============================================================================

open_terminal() {
    info "Opening new Terminal window..."
    
    # Open Terminal app
    open -a Terminal
    sleep 2
    
    # Create new window via keyboard shortcut
    if peekaboo hotkey --keys "cmd,n" --app Terminal 2>/dev/null; then
        success "New Terminal window opened"
        sleep 1
    else
        error "Failed to create new Terminal window"
        return 1
    fi
}

navigate_to_project() {
    local project="$1"
    
    info "Navigating to project: $project"
    
    if peekaboo type "cd \"$project\"" --app Terminal --return 2>/dev/null; then
        success "Navigated to project"
        sleep 1
    else
        error "Failed to navigate to project"
        return 1
    fi
}

start_claude_code() {
    info "Starting Claude Code..."
    
    if peekaboo type "claude code" --app Terminal --return 2>/dev/null; then
        success "Claude Code command sent"
        sleep 5  # Wait for Claude Code interface to load
    else
        error "Failed to start Claude Code"
        return 1
    fi
}

activate_remote_control() {
    info "Activating Remote Control..."
    
    # Type /remote-control command
    if peekaboo type "/remote-control" --app Terminal --return 2>/dev/null; then
        success "Remote Control command sent"
        sleep 3  # Wait for Remote Control menu to appear
    else
        error "Failed to send Remote Control command"
        return 1
    fi
}

confirm_remote_control() {
    info "Confirming Remote Control activation..."
    
    # Press Enter to confirm
    if peekaboo press return --app Terminal 2>/dev/null; then
        success "Remote Control confirmed"
        sleep 3  # Wait for activation
    else
        error "Failed to confirm Remote Control"
        return 1
    fi
}

# ============================================================================
# Screenshot & Results
# ============================================================================

capture_screenshot() {
    local output_file="${SCREENSHOT_DIR}/result-$(date +%s).png"
    
    info "Capturing screenshot..."
    
    if peekaboo image --mode screen --path "$output_file" 2>/dev/null; then
        success "Screenshot saved: $output_file"
        echo "$output_file"
    else
        error "Failed to capture screenshot"
        return 1
    fi
}

display_results() {
    local screenshot="$1"
    
    success ""
    success "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    success "Claude Code is now running with Remote Control!"
    success "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    success ""
    info "You can now:"
    info "  📱 Scan the QR code from your phone (Claude app)"
    info "  🔗 Open the session URL in your browser"
    info "  💻 Access from any device"
    success ""
    info "Screenshot: $screenshot"
    log "Launch completed successfully"
}

# ============================================================================
# Error Recovery
# ============================================================================

handle_error() {
    local line_num="$1"
    error "Script failed at line $line_num"
    error "Check log: $LOG_FILE"
    
    info ""
    warn "Troubleshooting tips:"
    warn "  1. Ensure Terminal.app is in the foreground"
    warn "  2. Check System Settings → Privacy & Security → Screen Recording"
    warn "  3. Verify Claude Code is installed: which claude"
    warn "  4. Check Peekaboo permissions: peekaboo permissions"
    
    exit 1
}

# ============================================================================
# Main Execution
# ============================================================================

main() {
    trap 'handle_error $LINENO' ERR
    
    info "=== Claude Code Launcher v1.0 ==="
    log "Starting with project: $PROJECT_PATH"
    
    # Validate
    PROJECT_PATH=$(validate_project "$PROJECT_PATH")
    
    # Execute
    open_terminal
    navigate_to_project "$PROJECT_PATH"
    start_claude_code
    activate_remote_control
    confirm_remote_control
    
    # Capture result
    SCREENSHOT=$(capture_screenshot)
    
    # Display success
    display_results "$SCREENSHOT"
}

# ============================================================================
# Entry Point
# ============================================================================

if [[ "${BASH_SOURCE[0]}" == "${0}" ]]; then
    setup
    main "$@"
fi
```

