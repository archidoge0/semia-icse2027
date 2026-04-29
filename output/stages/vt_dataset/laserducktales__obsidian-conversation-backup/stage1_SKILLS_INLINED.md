---
name: obsidian-conversation-backup
description: Automatic conversation backup system for Obsidian with incremental snapshots, hourly breakdowns, and formatted chat-style markdown. Use when setting up conversation archival, preventing data loss from /new resets, or organizing chat history in Obsidian vault with proper formatting (colored callouts, timestamps, multi-paragraph support).
---

# Obsidian Conversation Backup

Automatically backs up Clawdbot conversations to Obsidian with beautiful chat-style formatting. Prevents data loss from `/new` resets with hourly incremental snapshots.

## Features

- **Incremental backups**: Hourly snapshots of new messages only (no duplication)
- **Chat formatting**: Obsidian callouts with emojis, timestamps, proper multi-paragraph support
- **Hourly breakdowns**: Organize conversations by clock hour for easy reference
- **Zero token cost**: Pure shell scripting, no LLM calls
- **Smart filtering**: Skips empty messages and system notifications

## Quick Setup

### Installation

```bash
# Extract the skill (if downloaded as .skill file)
unzip obsidian-conversation-backup.skill
cd obsidian-conversation-backup

# Run installer (interactive)
chmod +x install.sh
./install.sh
```

The installer will ask for:
- Obsidian vault path
- Session directory location
- Tracking files location

**Or manual setup:**

1. Copy `config.example` to `config`
2. Edit `config` with your paths
3. Make scripts executable: `chmod +x scripts/*.sh`

### Enable Automatic Backups

Add to crontab for hourly backups:

```bash
crontab -e

# Add this line (runs every hour at :00)
0 * * * * /path/to/obsidian-conversation-backup/scripts/monitor_and_save.sh
```

### Customize Chat Appearance (Optional)

Edit `scripts/format_message_v2.jq` to change:
- User emoji (default: 🐉)
- Assistant emoji (default: 🦞)  
- Callout types (default: `[!quote]` for user, `[!check]` for assistant)

## Usage

### Automatic Incremental Backups

Once configured in cron, the system runs automatically:

**Every hour:**
- Checks for new messages (≥10 lines)
- Creates incremental snapshot if found
- Saves to: `YYYY-MM-DD-HHmm-incremental.md`
- Skips if no new conversation

**Example output:**
```
2026-01-20-1500-incremental.md (messages from last save to now)
2026-01-20-1600-incremental.md (new messages since 15:00)
2026-01-20-1700-incremental.md (new messages since 16:00)
```

**Protection:** Max conversation loss = 1 hour

### On-Demand Full Snapshot

Save complete conversation anytime:

```bash
scripts/save_full_snapshot.sh [topic-name]
```

**Examples:**
```bash
scripts/save_full_snapshot.sh important-decisions
scripts/save_full_snapshot.sh bug-fix-discussion
scripts/save_full_snapshot.sh  # uses "full-conversation" as default
```

### Hourly Breakdown (Organization)

Create organized breakdown by clock hour:

```bash
scripts/create_hourly_snapshots.sh YYYY-MM-DD
```

**Example:**
```bash
scripts/create_hourly_snapshots.sh 2026-01-20
```

**Output:**
```
2026-01-20-1500-hourly.md (15:00-15:59 messages)
2026-01-20-1600-hourly.md (16:00-16:59 messages)
2026-01-20-1700-hourly.md (17:00-17:59 messages)
```

**Use case:** End-of-day organization for easy reference

## Chat Format

Messages appear as colored Obsidian callouts:

**User messages** (blue `[!quote]` callout):
```
> [!quote] 🐉 User · 15:30
> This is my message
```

**Assistant messages** (green `[!check]` callout):
```
> [!check] 🦞 Zoidbot · 15:31  
> This is the response
```

**Features:**
- Timestamps (HH:MM format)
- Multi-paragraph support (uses `<br><br>` for paragraph breaks)
- Proper line wrapping (all lines prefixed with `> `)
- Empty messages filtered out
- System notifications excluded

## Token Monitoring

The `monitor_and_save.sh` script also tracks token usage:

**Warnings via Telegram:**
- **800k tokens (80%)**: "Consider /new soon"
- **900k tokens (90%)**: "Run /new NOW"

**Implementation:**
```bash
# Sends warning only when crossing threshold (one-time)
# No repeated warnings
# Resets when back under 800k
```

## File Structure

```
scripts/
├── monitor_and_save.sh           # Hourly incremental backup + token monitoring
├── save_full_snapshot.sh         # On-demand full conversation save
├── create_hourly_snapshots.sh    # Organize by clock hour
└── format_message_v2.jq          # Chat formatting logic
```

## Configuration

### Tracking Files

The system uses hidden files to track state:

```bash
/root/clawd/.last_save_line_count       # For token monitoring
/root/clawd/.last_snapshot_timestamp    # For incremental saves
/root/clawd/.token_warning_sent         # For warning deduplication
```

**Note:** Do not delete these files or incremental backups may duplicate content

### Session File Location

Default: `/root/.clawdbot/agents/main/sessions/*.jsonl`

If your session files are elsewhere, update the `SESSION_FILE` path in each script.

## Troubleshooting

### No snapshots being created

1. Check cron is running: `crontab -l`
2. Verify script has execute permission: `chmod +x scripts/*.sh`
3. Check logs: Run manually to see errors

### Messages breaking out of callouts

- Ensure `format_message_v2.jq` has the `gsub("\n\n"; "<br><br>")` line
- Check that all lines have `> ` prefix
- Verify jq is installed: `jq --version`

### Duplicated content in snapshots

- Delete tracking files and let system reset:
  ```bash
  rm /root/clawd/.last_snapshot_timestamp
  ```

### Empty callout boxes appearing

- Update `format_message_v2.jq` to filter empty messages
- Check for the `if ($text_content | length) > 0` condition

## Requirements

- **jq**: JSON parsing (`apt-get install jq`)
- **cron**: For automatic backups
- **Obsidian vault**: Target directory for markdown files

## Advanced Customization

### Change Backup Frequency

Edit crontab:
```bash
# Every 2 hours
0 */2 * * * /path/to/monitor_and_save.sh

# Every 30 minutes
*/30 * * * * /path/to/monitor_and_save.sh

# Specific times only (9am, 12pm, 6pm, 9pm)
0 9,12,18,21 * * * /path/to/monitor_and_save.sh
```

### Change Minimum Message Threshold

Edit `monitor_and_save.sh`:
```bash
# Change from 10 to 5 messages minimum
if [[ $new_lines -lt 5 ]]; then
```

### Add More Callout Styles

Obsidian callout types:
- `[!quote]` - Blue
- `[!check]` - Green
- `[!note]` - Cyan
- `[!tip]` - Purple
- `[!warning]` - Orange
- `[!danger]` - Red

### Customize Telegram Notifications

Edit `monitor_and_save.sh` to change warning text or add custom notifications.

## Best Practices

1. **Run hourly breakdown at end of day** - Use as organizational tool, not backup
2. **Keep incremental backups running** - This is your safety net
3. **Test scripts after setup** - Run manually first to verify output
4. **Backup tracking files** - Include `.last_snapshot_timestamp` in vault backups
5. **Use descriptive topic names** - For full snapshots, use meaningful names

## Example Workflow

**Daily routine:**
1. Automatic incremental backups run hourly (no action needed)
2. At end of day: `scripts/create_hourly_snapshots.sh 2026-01-20`
3. Review organized hourly files in Obsidian
4. Delete old incrementals if desired (hourly breakdown covers them)

**Before /new reset:**
1. Optional: `scripts/save_full_snapshot.sh before-reset`
2. Run `/new` safely - conversation is backed up
3. Continue chatting - incrementals resume automatically

## Integration with Clawdbot

This skill works with:
- **HEARTBEAT.md**: Automatic token monitoring
- **MEMORY.md**: Conversation archival system
- **Telegram integration**: Warning notifications
- **Any Obsidian vault**: Works with existing vaults

## Credits

Created by the Clawdbot community for reliable conversation backup and beautiful Obsidian formatting.

## [Additional Markdown]

### README.md

# Obsidian Conversation Backup for Clawdbot

🦞 Automatic conversation backup system with beautiful chat-style Obsidian formatting.

## Features

- ⚡ **Zero token cost** - Pure shell scripting, no LLM calls
- 💾 **Incremental backups** - Hourly snapshots of new messages only
- 💬 **Chat formatting** - Colored Obsidian callouts with emojis and timestamps
- 📊 **Token monitoring** - Telegram warnings at 800k/900k tokens
- 📅 **Hourly breakdowns** - Organize conversations by clock hour
- 🎯 **Smart filtering** - Skips empty messages and system notifications

## Quick Start

```bash
# Install the skill
clawdbot skills install YOUR-USERNAME/clawdbot-obsidian-backup

# Run installer
cd ~/.clawdbot/skills/obsidian-conversation-backup
./install.sh

# Add to crontab for automatic hourly backups
crontab -e
# Add: 0 * * * * /path/to/scripts/monitor_and_save.sh
```

## What It Does

Protects your Clawdbot conversations from data loss when running `/new` by automatically backing up to Obsidian vault with beautiful formatting.

**In Obsidian, conversations look like:**

![Chat format example](https://via.placeholder.com/600x300.png?text=User+%28blue%29+%7C+Assistant+%28green%29+with+timestamps)

🐉 **User** messages in blue callouts  
🦞 **Zoidbot** messages in green callouts

## Documentation

See [SKILL.md](SKILL.md) for complete documentation, configuration options, and advanced usage.

## Requirements

- Clawdbot
- Obsidian vault
- `jq` (JSON parser)
- `cron` (for automatic backups)

## License

MIT License - See LICENSE file

## Contributing

Issues and pull requests welcome!


## [Inlined Source Files]

### LICENSE.txt

```text
MIT License

Copyright (c) 2026 Laserducktales

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### _meta.json

```json
{
  "owner": "laserducktales",
  "slug": "obsidian-conversation-backup",
  "displayName": "Backup of conversations to Obsidian",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1768955240317,
    "commit": "https://github.com/clawdbot/skills/commit/a103e17491167f0c4433f0d9fd9d64fb8804bbcc"
  },
  "history": []
}
```

### config.example.txt

```text
# Obsidian Conversation Backup - Configuration
# Copy this file to 'config' and edit the paths

# Where to save markdown snapshots
VAULT_DIR="/root/ObsidianVault/Clawd Markdowns"

# Where Clawdbot session files are stored
SESSION_DIR="/root/.clawdbot/agents/main/sessions"

# Where to store tracking files (.last_save_line_count, etc.)
TRACKING_DIR="/root/clawd"

# Telegram bot token (for warning notifications)
# Leave empty if not using Telegram warnings
BOT_TOKEN=""

# Your Telegram chat ID (for warnings)
# Leave empty if not using Telegram warnings
CHAT_ID="440263016"
```

### install.sh

```shell
#!/bin/bash
# Installation script for Obsidian Conversation Backup skill

echo "🦞 Obsidian Conversation Backup - Installation"
echo "=============================================="
echo ""

# Get configuration from user
read -p "Obsidian vault path [/root/ObsidianVault/Clawd Markdowns]: " VAULT_PATH
VAULT_PATH=${VAULT_PATH:-/root/ObsidianVault/Clawd Markdowns}

read -p "Session directory [/root/.clawdbot/agents/main/sessions]: " SESSION_DIR
SESSION_DIR=${SESSION_DIR:-/root/.clawdbot/agents/main/sessions}

read -p "Tracking directory [/root/clawd]: " TRACKING_DIR
TRACKING_DIR=${TRACKING_DIR:-/root/clawd}

echo ""
echo "Configuration:"
echo "  Vault: $VAULT_PATH"
echo "  Sessions: $SESSION_DIR"
echo "  Tracking: $TRACKING_DIR"
echo ""
read -p "Continue? (y/n) " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "Installation cancelled"
    exit 1
fi

# Make scripts executable
chmod +x scripts/*.sh
# Rename .txt files back to original extensions
mv config.example.txt config.example 2>/dev/null
mv scripts/format_message_v2.jq.txt scripts/format_message_v2.jq 2>/dev/null

# Update paths in scripts
for script in scripts/*.sh; do
    sed -i "s|VAULT_DIR=\".*\"|VAULT_DIR=\"$VAULT_PATH\"|g" "$script"
    sed -i "s|/root/.clawdbot/agents/main/sessions|$SESSION_DIR|g" "$script"
    sed -i "s|/root/clawd|$TRACKING_DIR|g" "$script"
done

# Create vault directory if needed
mkdir -p "$VAULT_PATH"

# Create tracking directory if needed
mkdir -p "$TRACKING_DIR"

echo ""
echo "✓ Scripts configured and made executable"
echo ""
echo "Next steps:"
echo "1. Test: ./scripts/save_full_snapshot.sh test"
echo "2. Add to crontab for hourly backups:"
echo "   crontab -e"
echo "   # Add this line:"
echo "   0 * * * * $(pwd)/scripts/monitor_and_save.sh"
echo ""
echo "Installation complete! 🎉"
```

### scripts/create_hourly_snapshots.sh

```shell
#!/bin/bash
# Create hourly conversation snapshots for a specific day

DATE="${1:-2026-01-20}"
SESSION_FILE=$(ls -t /root/.clawdbot/agents/main/sessions/*.jsonl 2>/dev/null | head -1)
VAULT_DIR="/root/ObsidianVault/Clawd Markdowns"

if [[ ! -f "$SESSION_FILE" ]]; then
    echo "No session file found"
    exit 1
fi

# Get list of hours that have messages for this date
HOURS=$(grep '"type":"message"' "$SESSION_FILE" | jq -r "select(.timestamp | startswith(\"$DATE\")) | .timestamp | split(\"T\")[1] | split(\":\")[0]" | sort -u)

for HOUR in $HOURS; do
    OUTPUT_FILE="$VAULT_DIR/$DATE-${HOUR}00-hourly.md"
    
    echo "Creating $DATE hour $HOUR:00..."
    
    # Count messages in this hour
    MSG_COUNT=$(grep '"type":"message"' "$SESSION_FILE" | jq -r "select(.timestamp | startswith(\"${DATE}T${HOUR}:\")) | .timestamp" | wc -l)
    
    # Create file header
    cat > "$OUTPUT_FILE" <<EOF
# Conversation Hour: $DATE ${HOUR}:00

**Hour**: ${HOUR}:00 - ${HOUR}:59 UTC
**Messages**: $MSG_COUNT
**Session**: $(basename "$SESSION_FILE")

---

EOF
    
    # Extract and format messages for this hour
    grep '"type":"message"' "$SESSION_FILE" | while IFS= read -r line; do
        # Filter for this hour and format
        TIMESTAMP=$(echo "$line" | jq -r '.timestamp // ""')
        if [[ "$TIMESTAMP" == ${DATE}T${HOUR}:* ]]; then
            echo "$line" | jq -r -f /root/clawd/format_message_v2.jq.txt 2>/dev/null
        fi
    done >> "$OUTPUT_FILE"
    
    echo "  ✓ Created: $OUTPUT_FILE ($MSG_COUNT messages)"
done

echo ""
echo "Done! Created hourly snapshots for $DATE"
```

### scripts/format_message_v2.jq.txt

```text
# Extract timestamp
(if .timestamp then 
    (.timestamp | split("T")[1] | split(".")[0] | .[0:5])
else 
    "00:00"
end) as $time |

# Get text content
([.message.content[]? | select(.type == "text") | .text] | join("\n\n")) as $text_content |

# Only output if there's actual text content AND it's not a system message
if ($text_content | length) > 0 and ($text_content | startswith("System:") | not) then
    if .message.role == "user" then
        # Get text content, replace paragraph breaks with <br><br>, then add > to all lines
        ($text_content |
         gsub("\n\n"; "<br><br>") |  # Paragraph breaks
         gsub("\n"; "\n> ")) as $formatted |  # Line breaks
        # User message in blue callout
        "> [!quote] 🐉 User · " + $time + "\n> " + $formatted + "\n"
        
    elif .message.role == "assistant" then
        # Get text content, replace paragraph breaks with <br><br>, then add > to all lines
        ($text_content |
         gsub("\n\n"; "<br><br>") |  # Paragraph breaks
         gsub("\n"; "\n> ")) as $formatted |  # Line breaks
        # Zoidbot message in green callout
        "> [!check] 🦞 Zoidbot · " + $time + "\n> " + $formatted + "\n"
    else
        empty
    end
else
    empty
end
```

### scripts/monitor_and_save.sh

```shell
#!/bin/bash
# Token-free conversation monitoring and auto-save
# Runs via cron, no LLM calls unless warning needed

SESSION_DIR="/root/.clawdbot/agents/main/sessions"
VAULT_DIR="/root/ObsidianVault/Clawd Markdowns"
LAST_SAVE_FILE="/root/clawd/.last_save_line_count"
LAST_SNAPSHOT_FILE="/root/clawd/.last_snapshot_timestamp"
WARNING_SENT_FILE="/root/clawd/.token_warning_sent"

# Get most recent session file
get_latest_session() {
    ls -t "$SESSION_DIR"/*.jsonl 2>/dev/null | head -1
}

# Estimate tokens (rough: 1 token ≈ 4 chars)
estimate_tokens() {
    local file="$1"
    if [[ ! -f "$file" ]]; then
        echo 0
        return
    fi
    local chars=$(wc -c < "$file")
    echo $((chars / 4))
}

# Get current line count (for detecting new messages)
get_line_count() {
    local file="$1"
    if [[ ! -f "$file" ]]; then
        echo 0
        return
    fi
    wc -l < "$file"
}

# Convert JSONL to readable markdown conversation (Obsidian chat format - FIXED)
jsonl_to_markdown() {
    local jsonl_file="$1"
    local start_line="${2:-1}"  # Default to line 1 if not specified
    
    # Use jq to parse JSONL properly, starting from specific line
    tail -n +$start_line "$jsonl_file" | while IFS= read -r line; do
        echo "$line" | jq -r -f /root/clawd/format_message_v2.jq.txt 2>/dev/null
    done
}

# Save conversation snapshot as readable transcript (INCREMENTAL)
save_snapshot() {
    local timestamp=$(date +"%Y-%m-%d-%H%M")
    local snapshot_file="$VAULT_DIR/$timestamp-incremental.md"
    local session_file=$(get_latest_session)
    
    if [[ ! -f "$session_file" ]]; then
        return
    fi
    
    local tokens=$(estimate_tokens "$session_file")
    local total_lines=$(wc -l < "$session_file")
    
    # Get the line number where we left off last time
    local last_saved_line=$(cat "$LAST_SNAPSHOT_FILE" 2>/dev/null || echo 0)
    local new_lines=$((total_lines - last_saved_line))
    
    # Only save if there are new messages (at least 10 new lines)
    if [[ $new_lines -lt 10 ]]; then
        return
    fi
    
    # Calculate which line to start from
    local start_line=$((last_saved_line + 1))
    
    cat > "$snapshot_file" <<EOF
# Incremental Conversation - $timestamp

**Auto-saved**: $(date '+%Y-%m-%d %H:%M %Z')
**Token estimate**: ${tokens}k/1,000,000 ($(( (tokens * 100) / 1000000 ))%)
**New messages since last save**: Lines $start_line to $total_lines
**Session file**: $(basename "$session_file")

---

EOF
    
    # Convert only NEW messages to markdown
    jsonl_to_markdown "$session_file" "$start_line" >> "$snapshot_file"
    
    # Update tracking file
    echo "$total_lines" > "$LAST_SNAPSHOT_FILE"
    
    echo "$snapshot_file"
}

# Main logic
SESSION_FILE=$(get_latest_session)

if [[ ! -f "$SESSION_FILE" ]]; then
    exit 0
fi

TOKENS=$(estimate_tokens "$SESSION_FILE")
CURRENT_LINES=$(get_line_count "$SESSION_FILE")
LAST_SAVE_LINES=$(cat "$LAST_SAVE_FILE" 2>/dev/null || echo 0)

# Auto-save incremental snapshot if new messages
SAVED_FILE=$(save_snapshot)

# Update the line count tracker (used for other purposes)
if [[ $CURRENT_LINES -gt $((LAST_SAVE_LINES + 10)) ]]; then
    echo $CURRENT_LINES > "$LAST_SAVE_FILE"
fi

# Token warnings (only when thresholds crossed)
if [[ $TOKENS -gt 900000 ]]; then
    if [[ ! -f "$WARNING_SENT_FILE" ]] || [[ $(cat "$WARNING_SENT_FILE") != "900k" ]]; then
        # Send urgent warning via Telegram
        BOT_TOKEN=$(jq -r '.telegram.token' /root/.clawdbot/clawdbot.json 2>/dev/null)
        if [[ -n "$BOT_TOKEN" && -n "$CHAT_ID" ]]; then
            curl -s -X POST "https://api.telegram.org/bot${BOT_TOKEN}/sendMessage" \
                -d "chat_id=${CHAT_ID}" \
                -d "text=🚨 URGENT: Context at ${TOKENS}k/1M (90%+) - Run /new NOW" > /dev/null
        fi
        echo "900k" > "$WARNING_SENT_FILE"
    fi
elif [[ $TOKENS -gt 800000 ]]; then
    if [[ ! -f "$WARNING_SENT_FILE" ]] || [[ $(cat "$WARNING_SENT_FILE") != "800k" ]]; then
        BOT_TOKEN=$(jq -r '.telegram.token' /root/.clawdbot/clawdbot.json 2>/dev/null)
        if [[ -n "$BOT_TOKEN" && -n "$CHAT_ID" ]]; then
            curl -s -X POST "https://api.telegram.org/bot${BOT_TOKEN}/sendMessage" \
                -d "chat_id=${CHAT_ID}" \
                -d "text=⚠️ TOKEN WARNING: Context at ${TOKENS}k/1M (80%+) - Consider /new soon" > /dev/null
        fi
        echo "800k" > "$WARNING_SENT_FILE"
    fi
else
    # Reset warning flag when back under threshold
    rm -f "$WARNING_SENT_FILE" 2>/dev/null
fi

exit 0
```

### scripts/save_full_snapshot.sh

```shell
#!/bin/bash
# Create a full conversation snapshot on demand
# Usage: ./save_full_snapshot.sh [optional-topic-name]

VAULT_DIR="/root/ObsidianVault/Clawd Markdowns"
SESSION_FILE=$(ls -t /root/.clawdbot/agents/main/sessions/*.jsonl 2>/dev/null | head -1)

if [[ ! -f "$SESSION_FILE" ]]; then
    echo "No session file found"
    exit 1
fi

TIMESTAMP=$(date +"%Y-%m-%d-%H%M")
TOPIC="${1:-full-conversation}"
SNAPSHOT_FILE="$VAULT_DIR/$TIMESTAMP-$TOPIC.md"

# Estimate tokens
CHARS=$(wc -c < "$SESSION_FILE")
TOKENS=$((CHARS / 4))

cat > "$SNAPSHOT_FILE" <<EOF
# Full Conversation Snapshot - $TOPIC

**Saved**: $(date '+%Y-%m-%d %H:%M %Z')
**Token estimate**: ${TOKENS}k/1,000,000 ($(( (TOKENS * 100) / 1000000 ))%)
**Session file**: $(basename "$SESSION_FILE")

---

EOF

# Parse JSONL to markdown (Obsidian chat format - FIXED)
cat "$SESSION_FILE" | while IFS= read -r line; do
    echo "$line" | jq -r -f /root/clawd/format_message_v2.jq.txt 2>/dev/null
done >> "$SNAPSHOT_FILE"

echo "✅ Saved full snapshot: $SNAPSHOT_FILE"
```

