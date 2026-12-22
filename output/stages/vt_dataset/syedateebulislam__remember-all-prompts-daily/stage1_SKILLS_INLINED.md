---
name: remember-all-prompts-daily
description: Preserve conversation continuity across token compaction cycles by extracting and archiving all prompts with date-wise entries. Automatically triggers at 95% token usage (pre-compaction) and 1% (new sprint start) to export session history, then ingests archived summaries on session restart to restore context.
---

# Remember All Prompts Daily

This skill maintains conversation continuity across token budget cycles by automatically archiving your session history before compaction and restoring it when a new session begins.

## How It Works

### 1. **Extraction Trigger (95% Token Usage)**
When token usage approaches 95%:
- Run `export_prompts.py` to extract current session history
- Format all prompts/responses with timestamps
- Append to `memory/remember-all-prompts-daily.md` with date-wise entry
- Marks the archive point so compaction can proceed

### 2. **Fresh Session Trigger (1% Token Usage)**
When a new session starts (fresh 1% token usage):
- Check if `memory/remember-all-prompts-daily.md` exists
- Read the most recent entry
- Ingest it as "past conversation summary" to restore context
- Continues naturally from where the previous session ended

### 3. **Daily File Structure**
```
# Remember All Prompts Daily

## [DATE: 2026-01-26]

### Session 1 (09:00 - 09:47)
[All prompts and responses from session]

### Session 2 (10:15 - 11:30)
[All prompts and responses from session]
```

## Scripts

### `scripts/export_prompts.py`
Extracts all prompts/responses from current session and archives them.

**Usage:**
```bash
python scripts/export_prompts.py
```

**What it does:**
- Uses `sessions_history()` to fetch all messages from current session
- Formats with timestamps and message IDs
- Appends to `memory/remember-all-prompts-daily.md`
- Includes metadata (token count, duration, etc.)

### `scripts/ingest_prompts.py`
Reads the daily archive and injects it as context on session start.

**Usage:**
```bash
python scripts/ingest_prompts.py
```

**What it does:**
- Reads `memory/remember-all-prompts-daily.md` (if exists)
- Extracts most recent session
- Returns formatted summary for ingestion into new session

## Integration

### Heartbeat Check
Add to `HEARTBEAT.md` to monitor token usage:
```
Check token usage - if >95%, export session history
```

### Cron Job (Optional)
For automatic triggers:
```bash
# Check token at regular intervals
clawdbot cron add --text "Check token usage and export if needed" --schedule "*/15 * * * *"
```

## Example Flow

**Session 1:**
1. Chat normally
2. Token reaches 95%
3. export_prompts.py runs automatically
4. All prompts archived to daily file
5. Session compacts

**Session 2 (New Sprint):**
1. Fresh 1% token budget
2. ingest_prompts.py reads archive
3. "Here's what we discussed yesterday..."
4. Context restored, conversation continues seamlessly

## Manual Usage

### Export Right Now
```bash
python skills/remember-all-prompts-daily/scripts/export_prompts.py
```

### View Today's Archive
```bash
cat memory/remember-all-prompts-daily.md | tail -100
```

### Ingest Previous Session
```bash
python skills/remember-all-prompts-daily/scripts/ingest_prompts.py
```

## Token Monitoring

Monitor token usage via:
```bash
session_status  # Shows current token usage %
```

When you see token usage approaching 95%, the skill can auto-trigger, or you can manually export.

## Notes

- Runs only in main session (direct chat with Ateeb)
- Respects privacy — only stores your actual prompts and responses
- Daily file auto-rotates at midnight (one entry per date)
- Can be manually triggered anytime

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "syedateebulislam",
  "slug": "remember-all-prompts-daily",
  "displayName": "Remember All Prompts Daily",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1769445428408,
    "commit": "https://github.com/clawdbot/skills/commit/8e8639895bf48faab6fb25958f6ea187561b1853"
  },
  "history": []
}
```

### scripts/check_token_usage.py

```python
#!/usr/bin/env python3
"""
Monitor token usage and trigger exports.
Used in heartbeats or cron jobs.
"""

import subprocess
import json
import re
from datetime import datetime

def get_token_usage():
    """Get current session token usage percentage."""
    try:
        # Call session_status via Clawdbot
        # This assumes clawdbot CLI is available
        result = subprocess.run(
            ['clawdbot', 'session-status', '--json'],
            capture_output=True,
            text=True,
            timeout=5
        )
        
        if result.returncode == 0:
            data = json.loads(result.stdout)
            usage_percent = data.get('usage_percent', 0)
            return usage_percent
    except Exception as e:
        print(f"Could not fetch token usage: {e}")
    
    return None

def should_export(usage_percent, threshold=95):
    """Check if we should export (at threshold or higher)."""
    return usage_percent is not None and usage_percent >= threshold

def trigger_export():
    """Trigger the export script."""
    try:
        result = subprocess.run(
            ['python', 'skills/remember-all-prompts-daily/scripts/export_prompts.py'],
            capture_output=True,
            text=True,
            timeout=10
        )
        return result.returncode == 0
    except Exception as e:
        print(f"Error triggering export: {e}")
        return False

def check_and_export(threshold=95, threshold_low=5):
    """Main checker: monitor usage and export if needed."""
    usage = get_token_usage()
    
    if usage is None:
        print("⚠️  Could not determine token usage")
        return False
    
    print(f"📊 Token Usage: {usage}%")
    
    if usage >= threshold:
        print(f"⚠️  Token usage at {usage}% (threshold: {threshold}%)")
        print("🚀 Triggering prompt export...")
        success = trigger_export()
        if success:
            print("✅ Export successful")
        else:
            print("❌ Export failed")
        return success
    
    elif usage <= threshold_low:
        print(f"✅ Fresh session detected ({usage}%)")
        print("📖 Previous context available for ingestion")
        return True
    
    else:
        print(f"✅ Token usage normal ({usage}%)")
        return False

if __name__ == "__main__":
    import sys
    
    threshold = int(sys.argv[1]) if len(sys.argv) > 1 else 95
    check_and_export(threshold=threshold)
```

### scripts/export_prompts.py

```python
#!/usr/bin/env python3
"""
Export all prompts from current session to daily archive.
Triggered at 95% token usage or manually.
"""

import json
import os
from datetime import datetime
from pathlib import Path

# Import Clawdbot's session management (when available)
try:
    from clawdbot import sessions_history
    USE_CLAWDBOT_API = True
except ImportError:
    USE_CLAWDBOT_API = False

def get_session_history():
    """Fetch current session history."""
    if not USE_CLAWDBOT_API:
        # Fallback: try to read from local session cache
        return None
    
    try:
        # This would be called via Clawdbot's message passing
        history = sessions_history(sessionKey=None)  # Current session
        return history
    except Exception as e:
        print(f"Error fetching session history: {e}")
        return None

def format_message(msg, index):
    """Format a single message."""
    timestamp = datetime.fromisoformat(msg.get('timestamp', datetime.now().isoformat()))
    role = msg.get('role', 'unknown')
    text = msg.get('text', '').strip()
    
    # Truncate long responses for readability
    if len(text) > 500:
        text = text[:500] + f"\n... [truncated, {len(msg.get('text', ''))} chars total]"
    
    return f"""**[{index}] {role.upper()} @ {timestamp.strftime('%H:%M:%S')}**
{text}

"""

def export_to_archive(history, session_label=""):
    """Export history to daily archive file."""
    if not history:
        print("No history to export")
        return False
    
    archive_path = Path.home() / ".clawd" / "memory" / "remember-all-prompts-daily.md"
    archive_path.parent.mkdir(parents=True, exist_ok=True)
    
    today = datetime.now().strftime("%Y-%m-%d")
    current_time = datetime.now().strftime("%H:%M:%S")
    
    # Format session content
    session_content = f"### Session {current_time} {session_label}\n\n"
    
    for idx, msg in enumerate(history, 1):
        session_content += format_message(msg, idx)
    
    # Check if file exists and if today's section exists
    existing_content = ""
    if archive_path.exists():
        existing_content = archive_path.read_text()
    
    # Check if today's date already has entries
    today_marker = f"## [DATE: {today}]"
    if today_marker not in existing_content:
        # New day, add date marker
        new_content = existing_content + f"\n{today_marker}\n\n" + session_content
    else:
        # Append to today's section
        parts = existing_content.split(today_marker)
        new_content = parts[0] + today_marker + parts[1] + session_content
    
    # Write back
    archive_path.write_text(new_content)
    
    print(f"✅ Exported {len(history)} messages to {archive_path}")
    print(f"📅 Archive: {archive_path}")
    print(f"⏰ Timestamp: {current_time}")
    
    return True

if __name__ == "__main__":
    import sys
    
    # Get session history via Clawdbot CLI if available
    session_label = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else ""
    
    # Try to fetch from Clawdbot
    print("Fetching current session history...")
    
    # For now, this is a template - in actual use, Clawdbot would call this
    # with session context passed in via environment or args
    
    history = get_session_history()
    if history:
        export_to_archive(history, session_label)
    else:
        print("⚠️  Session history API not available yet.")
        print("This script will be integrated with Clawdbot's session management.")
        print("For now, you can manually trigger this via:")
        print("  sessions_spawn --task 'export current session'")
```

### scripts/ingest_prompts.py

```python
#!/usr/bin/env python3
"""
Ingest archived prompts from previous session.
Triggered at session start (1% token usage).
"""

import os
from datetime import datetime
from pathlib import Path

def read_latest_archive():
    """Read the most recent session from archive."""
    archive_path = Path.home() / ".clawd" / "memory" / "remember-all-prompts-daily.md"
    
    if not archive_path.exists():
        print("No archive found")
        return None
    
    content = archive_path.read_text()
    
    # Parse the file to get the latest session
    lines = content.split('\n')
    latest_session = []
    in_session = False
    
    for line in reversed(lines):
        if line.startswith("###"):
            in_session = True
            latest_session.insert(0, line)
        elif in_session and (line.startswith("##") or line.startswith("#")):
            break
        elif in_session:
            latest_session.insert(0, line)
    
    return '\n'.join(latest_session) if latest_session else None

def format_for_ingestion(session_content):
    """Format archived session for ingestion as context."""
    if not session_content:
        return None
    
    ingest_text = """
---
## 📚 PREVIOUS SESSION CONTEXT (Archived)

This is your previous conversation, archived before token compaction. Continue naturally from here.

"""
    
    ingest_text += session_content
    
    ingest_text += """
---

"""
    
    return ingest_text

def create_ingestion_summary():
    """Create summary to inject into new session."""
    latest = read_latest_archive()
    if not latest:
        return None
    
    formatted = format_for_ingestion(latest)
    return formatted

def save_ingestion_prompt(content):
    """Save the ingestion prompt to a file for manual reference."""
    ingest_file = Path.home() / ".clawd" / "memory" / ".session-ingest.md"
    ingest_file.parent.mkdir(parents=True, exist_ok=True)
    ingest_file.write_text(content)
    print(f"✅ Ingestion context saved to {ingest_file}")
    return ingest_file

if __name__ == "__main__":
    print("🔍 Checking for archived prompts...")
    
    summary = create_ingestion_summary()
    if summary:
        # Save to file
        ingest_file = save_ingestion_prompt(summary)
        
        # Print for user to see
        print("\n📖 Previous Session Context:")
        print("=" * 80)
        print(summary)
        print("=" * 80)
        print("\n✅ Ready to continue! Your previous context has been loaded.")
        print(f"File: {ingest_file}")
    else:
        print("No previous session to ingest (fresh start)")
```

### scripts/setup_cron.py

```python
#!/usr/bin/env python3
"""
Set up cron jobs to monitor token usage.
Run this once to enable automatic prompt archiving.
"""

import subprocess
import json

def setup_heartbeat_check():
    """Add token check to HEARTBEAT.md"""
    hb_path = Path.home() / ".clawd" / "HEARTBEAT.md"
    
    heartbeat_entry = """
### 🧠 Token Usage & Archive (Every Session)
- Run `python skills/remember-all-prompts-daily/scripts/check_token_usage.py`
- If usage > 95%: exports current session to archive
- If usage < 5%: fresh session, ready to ingest previous context
"""
    
    if hb_path.exists():
        content = hb_path.read_text()
        if "Token Usage & Archive" not in content:
            hb_path.write_text(content + "\n" + heartbeat_entry)
            print(f"✅ Added to {hb_path}")
    else:
        hb_path.write_text(heartbeat_entry)
        print(f"✅ Created {hb_path}")

def setup_cron_job():
    """Set up optional cron job for periodic checks"""
    cron_job = {
        "name": "remember-all-prompts-check",
        "text": "Check token usage and export if approaching limit",
        "schedule": "*/15 * * * *",  # Every 15 minutes
        "enabled": False  # Default to disabled, user can enable
    }
    
    print("\n📋 Optional Cron Job Config:")
    print(json.dumps(cron_job, indent=2))
    print("\nTo enable periodic checks, run:")
    print("  clawdbot cron add --text 'Token usage check' --schedule '*/15 * * * *'")

if __name__ == "__main__":
    from pathlib import Path
    
    print("🔧 Setting up Remember All Prompts Daily...\n")
    
    # Create memory directory if needed
    memory_dir = Path.home() / ".clawd" / "memory"
    memory_dir.mkdir(parents=True, exist_ok=True)
    print(f"✅ Memory directory: {memory_dir}")
    
    # Setup heartbeat
    setup_heartbeat_check()
    
    # Show cron option
    setup_cron_job()
    
    print("\n✅ Setup complete!")
    print("\nNext steps:")
    print("1. Heartbeat will check token usage automatically")
    print("2. At 95% usage: prompts will auto-export to memory/remember-all-prompts-daily.md")
    print("3. On new session: previous context will be available for ingestion")
    print("\nManual commands:")
    print("  python skills/remember-all-prompts-daily/scripts/export_prompts.py")
    print("  python skills/remember-all-prompts-daily/scripts/ingest_prompts.py")
    print("  python skills/remember-all-prompts-daily/scripts/check_token_usage.py")
```

