# Dashboard Skill

Build and run a Kanban-style task management dashboard for your Clawdbot agent.

## Overview

This skill creates a local web dashboard that lets you:
- Manage tasks in a Kanban board (To Do → In Progress → Done → Archived)
- Monitor agent status in real-time (Online/Thinking/Ready)
- Drop notes for the agent to check on heartbeats
- View action logs and quick-access deliverables

## Quick Start

Run the setup script to install and start the dashboard:

```bash
bash /path/to/skills/dashboard/setup.sh
```

Or have your agent run it:
> Set up and start my Clawdbot dashboard

## Manual Setup

### 1. Install Dependencies

```bash
# Ubuntu/Debian
apt-get install -y python3-flask python3-flask-cors

# Or with pip
pip3 install flask flask-cors
```

### 2. Create Dashboard Directory

```bash
mkdir -p ~/clawd-dashboard/{templates,static/css,static/js,data}
```

### 3. Copy Files

Copy these files from the skill's `src/` directory:
- `app.py` → `~/clawd-dashboard/`
- `templates/index.html` → `~/clawd-dashboard/templates/`
- `static/css/style.css` → `~/clawd-dashboard/static/css/`
- `static/js/dashboard.js` → `~/clawd-dashboard/static/js/`

### 4. Start the Dashboard

```bash
cd ~/clawd-dashboard
python3 app.py
```

Dashboard runs on **http://localhost:5050**

## Configuration

### Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `CLAWD_WORKSPACE` | `/root/clawd` | Path to agent workspace |
| `DASHBOARD_PORT` | `5050` | Port to run dashboard on |

### Customization

Edit `app.py` to customize:
- **Deliverables**: Modify `get_deliverables()` to add your own folder shortcuts
- **Agent ID**: Change the session key pattern in `get_agent_status()` if your agent isn't named "clawd"

## Features

### Kanban Board
- **Drag & drop** tasks between columns
- **Color-coded** columns (red=todo, yellow=progress, green=done, gray=archived)
- **Click to edit** any task
- Tasks persist in `data/tasks.json`

### Agent Status
- Polls `clawdbot status --json` every 10 seconds
- Shows: Online/Offline, Thinking/Ready state
- Displays model name and token usage

### Notes Section
- Add instructions for your agent
- Agent can read these during heartbeat checks
- Saved to `data/notes.json`

### Action Log
- Tracks task creates/moves/deletes
- Timestamps all actions
- Last 100 entries stored in `data/action_log.json`

## Running as a Service

To keep the dashboard running after logout:

```bash
# Using systemd (recommended)
cat > /etc/systemd/system/clawd-dashboard.service << 'EOF'
[Unit]
Description=Clawd Dashboard
After=network.target

[Service]
Type=simple
WorkingDirectory=/root/clawd-dashboard
ExecStart=/usr/bin/python3 app.py
Restart=always
Environment=CLAWD_WORKSPACE=/root/clawd

[Install]
WantedBy=multi-user.target
EOF

systemctl daemon-reload
systemctl enable clawd-dashboard
systemctl start clawd-dashboard
```

## Security Notes

- Dashboard has **no authentication** by default
- Only run on trusted networks (localhost, Tailscale, VPN)
- Do NOT expose to public internet without adding auth

## Troubleshooting

### "Status shows offline"
- Check that `clawdbot status --json` works from command line
- Verify the agent ID pattern matches your setup

### "Tasks not saving"
- Check that `data/` directory exists and is writable
- Look for errors in the terminal or `/tmp/dashboard.log`

### "Port already in use"
- Change port: `python3 app.py` then edit the `app.run()` line
- Or kill existing process: `pkill -f "python3 app.py"`

## Files Reference

```
clawd-dashboard/
├── app.py                 # Flask backend (API + routes)
├── data/
│   ├── tasks.json         # Kanban tasks
│   ├── notes.json         # Notes for agent
│   └── action_log.json    # Activity history
├── static/
│   ├── css/
│   │   └── style.css      # Dark theme styles
│   └── js/
│       └── dashboard.js   # Frontend logic
└── templates/
    └── index.html         # Main page template
```

## Credits

Inspired by the "Klaus Dashboard" from Nate Herk's Clawdbot video.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "joetomasone",
  "slug": "dashboard",
  "displayName": "Clawd Dashboard",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769743150759,
    "commit": "https://github.com/clawdbot/skills/commit/2bca09997f66a48811171032c93896133cba4c27"
  },
  "history": []
}
```

### setup.sh

```shell
#!/bin/bash
# Clawd Dashboard Setup Script
# Installs and starts the Kanban task management dashboard

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DASHBOARD_DIR="${DASHBOARD_DIR:-$HOME/clawd-dashboard}"
PORT="${DASHBOARD_PORT:-5050}"

echo "🤖 Clawd Dashboard Setup"
echo "========================"
echo "Install directory: $DASHBOARD_DIR"
echo "Port: $PORT"
echo ""

# Check for Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 not found. Please install Python 3."
    exit 1
fi

# Install dependencies
echo "📦 Installing dependencies..."
if command -v apt-get &> /dev/null; then
    sudo apt-get install -y python3-flask python3-flask-cors 2>/dev/null || \
    pip3 install flask flask-cors --break-system-packages 2>/dev/null || \
    pip3 install flask flask-cors
elif command -v pip3 &> /dev/null; then
    pip3 install flask flask-cors
else
    echo "❌ Cannot install dependencies. Please install flask and flask-cors manually."
    exit 1
fi

# Create directory structure
echo "📁 Creating dashboard directory..."
mkdir -p "$DASHBOARD_DIR"/{templates,static/css,static/js,data}

# Copy files
echo "📋 Copying files..."
cp "$SCRIPT_DIR/src/app.py" "$DASHBOARD_DIR/"
cp "$SCRIPT_DIR/src/templates/index.html" "$DASHBOARD_DIR/templates/"
cp "$SCRIPT_DIR/src/static/css/style.css" "$DASHBOARD_DIR/static/css/"
cp "$SCRIPT_DIR/src/static/js/dashboard.js" "$DASHBOARD_DIR/static/js/"

# Update port if non-default
if [ "$PORT" != "5050" ]; then
    sed -i "s/port=5050/port=$PORT/" "$DASHBOARD_DIR/app.py"
fi

# Kill any existing dashboard
pkill -f "python3.*app.py.*$PORT" 2>/dev/null || true

# Start the dashboard
echo "🚀 Starting dashboard..."
cd "$DASHBOARD_DIR"
nohup python3 app.py > /tmp/clawd-dashboard.log 2>&1 &
sleep 2

# Check if running
if curl -s "http://localhost:$PORT/api/status" > /dev/null 2>&1; then
    echo ""
    echo "✅ Dashboard is running!"
    echo ""
    echo "Access URLs:"
    echo "  Local:     http://localhost:$PORT"
    
    # Show network IPs
    if command -v hostname &> /dev/null; then
        LOCAL_IP=$(hostname -I 2>/dev/null | awk '{print $1}')
        [ -n "$LOCAL_IP" ] && echo "  Network:   http://$LOCAL_IP:$PORT"
    fi
    
    if command -v tailscale &> /dev/null; then
        TS_IP=$(tailscale ip -4 2>/dev/null)
        [ -n "$TS_IP" ] && echo "  Tailscale: http://$TS_IP:$PORT"
    fi
    
    echo ""
    echo "Logs: /tmp/clawd-dashboard.log"
else
    echo "❌ Dashboard failed to start. Check /tmp/clawd-dashboard.log"
    exit 1
fi
```

### skill.json

```json
{
  "name": "dashboard",
  "version": "1.0.0",
  "description": "Kanban-style task management dashboard for Clawdbot agents with live status, drag-drop tasks, notes, and action logs.",
  "author": "Clawd",
  "keywords": ["dashboard", "kanban", "tasks", "ui", "web", "management"],
  "repository": "",
  "license": "MIT",
  "clawdbot": {
    "minVersion": "0.1.0"
  },
  "files": [
    "SKILL.md",
    "setup.sh",
    "src/app.py",
    "src/templates/index.html",
    "src/static/css/style.css",
    "src/static/js/dashboard.js"
  ],
  "scripts": {
    "setup": "bash setup.sh",
    "start": "cd ~/clawd-dashboard && python3 app.py",
    "stop": "pkill -f 'python3.*app.py'"
  }
}
```

### src/app.py

```python
#!/usr/bin/env python3
"""Clawd Dashboard - Agent Task Management UI"""

import json
import os
import subprocess
from datetime import datetime
from pathlib import Path
from flask import Flask, render_template, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Configuration
WORKSPACE = os.environ.get('CLAWD_WORKSPACE', '/root/clawd')
DATA_DIR = Path(__file__).parent / 'data'
TASKS_FILE = DATA_DIR / 'tasks.json'
NOTES_FILE = DATA_DIR / 'notes.json'
ACTION_LOG_FILE = DATA_DIR / 'action_log.json'

# Ensure data directory exists
DATA_DIR.mkdir(exist_ok=True)

def load_json(filepath, default=None):
    """Load JSON file or return default."""
    if default is None:
        default = {}
    try:
        if filepath.exists():
            with open(filepath) as f:
                return json.load(f)
    except (json.JSONDecodeError, IOError):
        pass
    return default

def save_json(filepath, data):
    """Save data to JSON file."""
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2, default=str)

def get_default_tasks():
    """Return default task structure."""
    return {
        'todo': [],
        'in_progress': [],
        'done': [],
        'archived': []
    }

def get_agent_status():
    """Get Clawdbot agent status."""
    try:
        result = subprocess.run(
            ['clawdbot', 'status', '--json'],
            capture_output=True,
            text=True,
            timeout=10
        )
        if result.returncode == 0:
            data = json.loads(result.stdout)
            # Extract relevant status info - sessions are in .sessions.recent[]
            sessions = data.get('sessions', {}).get('recent', [])
            main_session = None
            for s in sessions:
                if 'clawd:main' in s.get('key', ''):
                    main_session = s
                    break
            
            if main_session:
                # Check if recently active (within last 60 seconds = likely thinking)
                age = main_session.get('age', 999999)  # age in ms
                state = 'thinking' if age < 60000 else 'ready'
                
                return {
                    'status': 'online',
                    'state': state,
                    'model': main_session.get('model', 'unknown'),
                    'tokens': main_session.get('totalTokens', 0),
                    'contextTokens': main_session.get('contextTokens', 0),
                    'percentUsed': main_session.get('percentUsed', 0),
                    'lastActive': main_session.get('updatedAt', 0)
                }
            return {'status': 'online', 'state': 'ready'}
        return {'status': 'offline', 'state': 'error', 'error': 'status command failed'}
    except Exception as e:
        return {'status': 'offline', 'state': 'error', 'error': str(e)}

def log_action(action, details=None):
    """Log an action to the action log."""
    log = load_json(ACTION_LOG_FILE, [])
    log.insert(0, {
        'timestamp': datetime.now().isoformat(),
        'action': action,
        'details': details
    })
    # Keep only last 100 entries
    log = log[:100]
    save_json(ACTION_LOG_FILE, log)

# Routes
@app.route('/')
def index():
    """Main dashboard page."""
    return render_template('index.html')

@app.route('/api/status')
def api_status():
    """Get agent status."""
    return jsonify(get_agent_status())

@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    """Get all tasks."""
    tasks = load_json(TASKS_FILE, get_default_tasks())
    return jsonify(tasks)

@app.route('/api/tasks', methods=['POST'])
def create_task():
    """Create a new task."""
    data = request.json
    tasks = load_json(TASKS_FILE, get_default_tasks())
    
    new_task = {
        'id': datetime.now().strftime('%Y%m%d%H%M%S%f'),
        'title': data.get('title', 'Untitled'),
        'description': data.get('description', ''),
        'created': datetime.now().isoformat(),
        'column': data.get('column', 'todo')
    }
    
    column = new_task['column']
    if column not in tasks:
        tasks[column] = []
    tasks[column].append(new_task)
    
    save_json(TASKS_FILE, tasks)
    log_action('Task created', new_task['title'])
    
    return jsonify(new_task)

@app.route('/api/tasks/<task_id>', methods=['PUT'])
def update_task(task_id):
    """Update a task (including moving between columns)."""
    data = request.json
    tasks = load_json(TASKS_FILE, get_default_tasks())
    
    # Find and remove task from current column
    task = None
    old_column = None
    for col, items in tasks.items():
        for i, t in enumerate(items):
            if t['id'] == task_id:
                task = items.pop(i)
                old_column = col
                break
        if task:
            break
    
    if not task:
        return jsonify({'error': 'Task not found'}), 404
    
    # Update task fields
    task['title'] = data.get('title', task['title'])
    task['description'] = data.get('description', task.get('description', ''))
    new_column = data.get('column', old_column)
    task['column'] = new_column
    
    # Add to new column
    if new_column not in tasks:
        tasks[new_column] = []
    
    # Insert at specified position or append
    position = data.get('position', len(tasks[new_column]))
    tasks[new_column].insert(position, task)
    
    save_json(TASKS_FILE, tasks)
    
    if old_column != new_column:
        log_action(f'Task moved to {new_column}', task['title'])
    else:
        log_action('Task updated', task['title'])
    
    return jsonify(task)

@app.route('/api/tasks/<task_id>', methods=['DELETE'])
def delete_task(task_id):
    """Delete a task."""
    tasks = load_json(TASKS_FILE, get_default_tasks())
    
    for col, items in tasks.items():
        for i, t in enumerate(items):
            if t['id'] == task_id:
                deleted = items.pop(i)
                save_json(TASKS_FILE, tasks)
                log_action('Task deleted', deleted['title'])
                return jsonify({'success': True})
    
    return jsonify({'error': 'Task not found'}), 404

@app.route('/api/notes', methods=['GET'])
def get_notes():
    """Get notes for the agent."""
    notes = load_json(NOTES_FILE, {'content': ''})
    return jsonify(notes)

@app.route('/api/notes', methods=['POST'])
def save_notes():
    """Save notes for the agent."""
    data = request.json
    notes = {'content': data.get('content', ''), 'updated': datetime.now().isoformat()}
    save_json(NOTES_FILE, notes)
    log_action('Notes updated')
    return jsonify(notes)

@app.route('/api/action-log')
def get_action_log():
    """Get recent action log."""
    log = load_json(ACTION_LOG_FILE, [])
    return jsonify(log[:50])  # Return last 50 entries

@app.route('/api/deliverables')
def get_deliverables():
    """Get deliverables/folders."""
    # These could be configured or read from a file
    deliverables = [
        {'id': '1', 'name': 'Daily Notes', 'icon': '📝', 'path': f'{WORKSPACE}/memory/', 'type': 'folder'},
        {'id': '2', 'name': 'Scripts', 'icon': '⚡', 'path': f'{WORKSPACE}/scripts/', 'type': 'folder'},
        {'id': '3', 'name': 'Skills', 'icon': '🛠️', 'path': f'{WORKSPACE}/skills/', 'type': 'folder'},
        {'id': '4', 'name': 'Channel Logs', 'icon': '💬', 'path': f'{WORKSPACE}/memory/channel-logs/', 'type': 'folder'},
    ]
    return jsonify(deliverables)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5050, debug=True)
```

### src/static/css/style.css

```css
/* Clawd Dashboard - Dark Theme */
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

:root {
    --bg-dark: #0d0d0d;
    --bg-card: #1a1a1a;
    --bg-column: #141414;
    --bg-hover: #252525;
    --border-color: #2a2a2a;
    --text-primary: #ffffff;
    --text-secondary: #888888;
    --accent-green: #4ade80;
    --accent-yellow: #fbbf24;
    --accent-blue: #60a5fa;
    --accent-red: #f87171;
    --accent-purple: #a78bfa;
    --todo-color: #ef4444;
    --progress-color: #f59e0b;
    --done-color: #22c55e;
    --archived-color: #6b7280;
}

body {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
    background: var(--bg-dark);
    color: var(--text-primary);
    min-height: 100vh;
}

.dashboard {
    display: flex;
    min-height: 100vh;
}

/* Sidebar */
.sidebar {
    width: 200px;
    background: var(--bg-card);
    border-right: 1px solid var(--border-color);
    padding: 20px;
    display: flex;
    flex-direction: column;
    align-items: center;
}

.agent-profile {
    text-align: center;
}

.avatar {
    width: 80px;
    height: 80px;
    background: linear-gradient(135deg, #fbbf24 0%, #f59e0b 100%);
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 40px;
    margin-bottom: 12px;
    box-shadow: 0 4px 20px rgba(251, 191, 36, 0.3);
}

.agent-name {
    font-size: 1.25rem;
    font-weight: 600;
    margin-bottom: 8px;
}

.status-indicators {
    display: flex;
    align-items: center;
    gap: 6px;
    font-size: 0.85rem;
}

.status-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: var(--accent-yellow);
    animation: pulse 2s infinite;
}

.status-dot.online { background: var(--accent-green); }
.status-dot.thinking { background: var(--accent-yellow); animation: pulse 1s infinite; }
.status-dot.offline { background: var(--accent-red); animation: none; }

@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.5; }
}

.status-text {
    color: var(--text-secondary);
}

.status-detail {
    margin-top: 8px;
    font-size: 0.75rem;
    color: var(--text-secondary);
}

/* Main Content */
.main-content {
    flex: 1;
    padding: 20px;
    overflow-x: auto;
}

/* Header */
.header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 24px;
    padding-bottom: 16px;
    border-bottom: 1px solid var(--border-color);
}

.header-left {
    display: flex;
    align-items: center;
    gap: 16px;
}

.header-left h1 {
    font-size: 1.5rem;
    font-weight: 600;
}

.online-badge {
    background: rgba(74, 222, 128, 0.15);
    color: var(--accent-green);
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 0.85rem;
}

.online-badge.offline {
    background: rgba(248, 113, 113, 0.15);
    color: var(--accent-red);
}

.last-sync {
    color: var(--text-secondary);
    font-size: 0.85rem;
}

/* Kanban Board */
.kanban-board {
    display: flex;
    gap: 16px;
    margin-bottom: 24px;
    overflow-x: auto;
    padding-bottom: 8px;
}

.kanban-column {
    min-width: 280px;
    max-width: 320px;
    background: var(--bg-column);
    border-radius: 12px;
    padding: 16px;
    border: 1px solid var(--border-color);
}

.column-header {
    display: flex;
    align-items: center;
    gap: 8px;
    margin-bottom: 16px;
    padding-bottom: 12px;
    border-bottom: 1px solid var(--border-color);
}

.column-icon {
    font-size: 1.1rem;
}

.column-header h3 {
    flex: 1;
    font-size: 0.95rem;
    font-weight: 600;
}

.task-count {
    background: var(--bg-hover);
    padding: 2px 8px;
    border-radius: 10px;
    font-size: 0.75rem;
    color: var(--text-secondary);
}

.task-list {
    min-height: 100px;
    max-height: 400px;
    overflow-y: auto;
}

/* Task Cards */
.task-card {
    background: var(--bg-card);
    border-radius: 8px;
    padding: 12px;
    margin-bottom: 8px;
    cursor: grab;
    border: 1px solid var(--border-color);
    transition: all 0.2s ease;
}

.task-card:hover {
    background: var(--bg-hover);
    border-color: #3a3a3a;
}

.task-card.dragging {
    opacity: 0.5;
    cursor: grabbing;
}

.task-card .task-title {
    font-size: 0.9rem;
    font-weight: 500;
    margin-bottom: 4px;
}

.task-card .task-date {
    font-size: 0.75rem;
    color: var(--text-secondary);
}

.task-card .task-desc {
    font-size: 0.8rem;
    color: var(--text-secondary);
    margin-top: 6px;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
}

/* Column-specific task borders */
[data-column="todo"] .task-card { border-left: 3px solid var(--todo-color); }
[data-column="in_progress"] .task-card { border-left: 3px solid var(--progress-color); }
[data-column="done"] .task-card { border-left: 3px solid var(--done-color); }
[data-column="archived"] .task-card { border-left: 3px solid var(--archived-color); }

.add-task-btn {
    width: 100%;
    padding: 10px;
    background: transparent;
    border: 1px dashed var(--border-color);
    border-radius: 8px;
    color: var(--text-secondary);
    cursor: pointer;
    font-size: 0.85rem;
    transition: all 0.2s;
}

.add-task-btn:hover {
    background: var(--bg-hover);
    border-color: var(--text-secondary);
    color: var(--text-primary);
}

/* Bottom Section */
.bottom-section {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 20px;
}

.deliverables-section, .notes-log-section {
    background: var(--bg-column);
    border-radius: 12px;
    padding: 16px;
    border: 1px solid var(--border-color);
}

.deliverables-section h3, .notes-panel h3, .action-log-panel h3 {
    font-size: 0.95rem;
    margin-bottom: 12px;
    display: flex;
    align-items: center;
    gap: 8px;
}

.deliverables-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
    gap: 12px;
}

.deliverable-card {
    background: var(--bg-card);
    border-radius: 8px;
    padding: 12px;
    cursor: pointer;
    border: 1px solid var(--border-color);
    transition: all 0.2s;
}

.deliverable-card:hover {
    background: var(--bg-hover);
    border-color: #3a3a3a;
}

.deliverable-card .icon {
    font-size: 1.5rem;
    margin-bottom: 8px;
}

.deliverable-card .name {
    font-size: 0.85rem;
    font-weight: 500;
}

.deliverable-card .type {
    font-size: 0.75rem;
    color: var(--text-secondary);
}

/* Notes and Action Log */
.notes-log-section {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 16px;
}

.notes-panel, .action-log-panel {
    min-height: 200px;
}

.notes-hint {
    font-size: 0.75rem;
    color: var(--text-secondary);
    margin-bottom: 8px;
}

#notesContent {
    width: 100%;
    height: 120px;
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: 8px;
    padding: 10px;
    color: var(--text-primary);
    font-size: 0.85rem;
    resize: vertical;
}

#notesContent:focus {
    outline: none;
    border-color: var(--accent-blue);
}

.save-btn {
    margin-top: 8px;
    padding: 8px 16px;
    background: var(--accent-blue);
    color: white;
    border: none;
    border-radius: 6px;
    cursor: pointer;
    font-size: 0.85rem;
}

.save-btn:hover {
    background: #4a90e2;
}

.action-log-list {
    max-height: 180px;
    overflow-y: auto;
}

.action-log-item {
    padding: 8px 0;
    border-bottom: 1px solid var(--border-color);
    font-size: 0.8rem;
}

.action-log-item:last-child {
    border-bottom: none;
}

.action-log-item .timestamp {
    color: var(--accent-blue);
    margin-right: 8px;
}

.action-log-item .action {
    color: var(--text-primary);
}

.action-log-item .details {
    color: var(--text-secondary);
    font-size: 0.75rem;
}

/* Modal */
.modal {
    display: none;
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: rgba(0, 0, 0, 0.7);
    justify-content: center;
    align-items: center;
    z-index: 1000;
}

.modal.active {
    display: flex;
}

.modal-content {
    background: var(--bg-card);
    border-radius: 12px;
    padding: 24px;
    width: 90%;
    max-width: 400px;
    border: 1px solid var(--border-color);
}

.modal-content h3 {
    margin-bottom: 16px;
}

.modal-content input[type="text"],
.modal-content textarea {
    width: 100%;
    background: var(--bg-dark);
    border: 1px solid var(--border-color);
    border-radius: 8px;
    padding: 10px;
    color: var(--text-primary);
    font-size: 0.9rem;
    margin-bottom: 12px;
}

.modal-content textarea {
    height: 80px;
    resize: vertical;
}

.modal-content input:focus,
.modal-content textarea:focus {
    outline: none;
    border-color: var(--accent-blue);
}

.modal-buttons {
    display: flex;
    justify-content: flex-end;
    gap: 8px;
    margin-top: 8px;
}

.modal-buttons button {
    padding: 8px 16px;
    border: none;
    border-radius: 6px;
    cursor: pointer;
    font-size: 0.85rem;
}

.cancel-btn {
    background: var(--bg-hover);
    color: var(--text-primary);
}

.confirm-btn {
    background: var(--accent-green);
    color: black;
}

.delete-btn {
    background: var(--accent-red);
    color: white;
    margin-right: auto;
}

/* Scrollbar */
::-webkit-scrollbar {
    width: 6px;
    height: 6px;
}

::-webkit-scrollbar-track {
    background: var(--bg-dark);
}

::-webkit-scrollbar-thumb {
    background: var(--border-color);
    border-radius: 3px;
}

::-webkit-scrollbar-thumb:hover {
    background: #3a3a3a;
}

/* Responsive */
@media (max-width: 1200px) {
    .bottom-section {
        grid-template-columns: 1fr;
    }
}

@media (max-width: 768px) {
    .sidebar {
        width: 80px;
        padding: 12px;
    }
    
    .agent-name, .status-text, .status-detail {
        display: none;
    }
    
    .notes-log-section {
        grid-template-columns: 1fr;
    }
}
```

### src/static/js/dashboard.js

```javascript
// Clawd Dashboard - Frontend Logic

const API_BASE = '';
let tasks = { todo: [], in_progress: [], done: [], archived: [] };
let draggedTask = null;

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    loadStatus();
    loadTasks();
    loadNotes();
    loadDeliverables();
    loadActionLog();
    
    // Refresh data periodically
    setInterval(loadStatus, 10000);  // Every 10 seconds
    setInterval(loadActionLog, 30000);  // Every 30 seconds
    
    // Setup drag and drop
    setupDragDrop();
});

// API Helpers
async function api(endpoint, options = {}) {
    const response = await fetch(API_BASE + endpoint, {
        headers: { 'Content-Type': 'application/json' },
        ...options
    });
    return response.json();
}

// Status
async function loadStatus() {
    try {
        const status = await api('/api/status');
        updateStatusDisplay(status);
    } catch (e) {
        console.error('Failed to load status:', e);
        updateStatusDisplay({ status: 'offline', state: 'error' });
    }
}

function updateStatusDisplay(status) {
    const dot = document.getElementById('statusDot');
    const text = document.getElementById('statusText');
    const badge = document.getElementById('onlineBadge');
    const detail = document.getElementById('statusDetail');
    const syncEl = document.getElementById('lastSync');
    
    // Update status dot
    dot.className = 'status-dot ' + (status.status === 'online' ? status.state || 'online' : 'offline');
    
    // Update status text
    const stateMap = {
        'ready': 'Ready',
        'thinking': 'Thinking...',
        'working': 'Working...',
        'idle': 'Idle',
        'error': 'Error'
    };
    text.textContent = stateMap[status.state] || status.state || 'Unknown';
    
    // Update badge
    if (status.status === 'online') {
        badge.textContent = '● Online';
        badge.className = 'online-badge';
    } else {
        badge.textContent = '● Offline';
        badge.className = 'online-badge offline';
    }
    
    // Update detail
    if (status.model) {
        const tokens = status.tokens || 0;
        const ctx = status.contextTokens || 200000;
        const pct = Math.round((tokens / ctx) * 100);
        detail.textContent = `${status.model.split('/').pop()} • ${Math.round(tokens/1000)}k/${Math.round(ctx/1000)}k (${pct}%)`;
    }
    
    // Update sync time
    syncEl.textContent = 'Last sync: ' + new Date().toLocaleTimeString();
}

// Tasks
async function loadTasks() {
    try {
        tasks = await api('/api/tasks');
        renderTasks();
    } catch (e) {
        console.error('Failed to load tasks:', e);
    }
}

function renderTasks() {
    const columns = ['todo', 'in_progress', 'done', 'archived'];
    
    columns.forEach(col => {
        const list = document.getElementById(col + 'List');
        const count = document.getElementById(col + 'Count');
        const items = tasks[col] || [];
        
        list.innerHTML = items.map(task => `
            <div class="task-card" draggable="true" data-id="${task.id}" onclick="editTask('${task.id}')">
                <div class="task-title">${escapeHtml(task.title)}</div>
                <div class="task-date">${formatDate(task.created)}</div>
                ${task.description ? `<div class="task-desc">${escapeHtml(task.description)}</div>` : ''}
            </div>
        `).join('');
        
        count.textContent = items.length;
    });
    
    // Re-attach drag listeners
    setupDragDrop();
}

function formatDate(dateStr) {
    if (!dateStr) return '';
    const date = new Date(dateStr);
    return date.toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' });
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// Add Task
function showAddTask(column) {
    document.getElementById('newTaskColumn').value = column;
    document.getElementById('newTaskTitle').value = '';
    document.getElementById('newTaskDesc').value = '';
    document.getElementById('addTaskModal').classList.add('active');
    document.getElementById('newTaskTitle').focus();
}

function hideAddTask() {
    document.getElementById('addTaskModal').classList.remove('active');
}

async function addTask() {
    const title = document.getElementById('newTaskTitle').value.trim();
    const desc = document.getElementById('newTaskDesc').value.trim();
    const column = document.getElementById('newTaskColumn').value;
    
    if (!title) return;
    
    try {
        await api('/api/tasks', {
            method: 'POST',
            body: JSON.stringify({ title, description: desc, column })
        });
        hideAddTask();
        loadTasks();
        loadActionLog();
    } catch (e) {
        console.error('Failed to add task:', e);
    }
}

// Edit Task
function editTask(taskId) {
    // Find task
    let task = null;
    let column = null;
    for (const [col, items] of Object.entries(tasks)) {
        const found = items.find(t => t.id === taskId);
        if (found) {
            task = found;
            column = col;
            break;
        }
    }
    
    if (!task) return;
    
    document.getElementById('editTaskId').value = task.id;
    document.getElementById('editTaskColumn').value = column;
    document.getElementById('editTaskTitle').value = task.title;
    document.getElementById('editTaskDesc').value = task.description || '';
    document.getElementById('editTaskModal').classList.add('active');
    document.getElementById('editTaskTitle').focus();
}

function hideEditTask() {
    document.getElementById('editTaskModal').classList.remove('active');
}

async function updateTask() {
    const id = document.getElementById('editTaskId').value;
    const title = document.getElementById('editTaskTitle').value.trim();
    const desc = document.getElementById('editTaskDesc').value.trim();
    const column = document.getElementById('editTaskColumn').value;
    
    if (!title) return;
    
    try {
        await api(`/api/tasks/${id}`, {
            method: 'PUT',
            body: JSON.stringify({ title, description: desc, column })
        });
        hideEditTask();
        loadTasks();
        loadActionLog();
    } catch (e) {
        console.error('Failed to update task:', e);
    }
}

async function deleteTask() {
    const id = document.getElementById('editTaskId').value;
    
    if (!confirm('Delete this task?')) return;
    
    try {
        await api(`/api/tasks/${id}`, { method: 'DELETE' });
        hideEditTask();
        loadTasks();
        loadActionLog();
    } catch (e) {
        console.error('Failed to delete task:', e);
    }
}

// Drag and Drop
function setupDragDrop() {
    const cards = document.querySelectorAll('.task-card');
    const lists = document.querySelectorAll('.task-list');
    
    cards.forEach(card => {
        card.addEventListener('dragstart', handleDragStart);
        card.addEventListener('dragend', handleDragEnd);
    });
    
    lists.forEach(list => {
        list.addEventListener('dragover', handleDragOver);
        list.addEventListener('drop', handleDrop);
        list.addEventListener('dragleave', handleDragLeave);
    });
}

function handleDragStart(e) {
    draggedTask = e.target;
    e.target.classList.add('dragging');
    e.dataTransfer.effectAllowed = 'move';
    e.dataTransfer.setData('text/plain', e.target.dataset.id);
}

function handleDragEnd(e) {
    e.target.classList.remove('dragging');
    draggedTask = null;
    
    // Remove all drop indicators
    document.querySelectorAll('.task-list').forEach(list => {
        list.style.background = '';
    });
}

function handleDragOver(e) {
    e.preventDefault();
    e.dataTransfer.dropEffect = 'move';
    e.currentTarget.style.background = 'rgba(96, 165, 250, 0.1)';
}

function handleDragLeave(e) {
    e.currentTarget.style.background = '';
}

async function handleDrop(e) {
    e.preventDefault();
    e.currentTarget.style.background = '';
    
    const taskId = e.dataTransfer.getData('text/plain');
    const targetColumn = e.currentTarget.closest('.kanban-column').dataset.column;
    
    try {
        await api(`/api/tasks/${taskId}`, {
            method: 'PUT',
            body: JSON.stringify({ column: targetColumn })
        });
        loadTasks();
        loadActionLog();
    } catch (e) {
        console.error('Failed to move task:', e);
    }
}

// Notes
async function loadNotes() {
    try {
        const notes = await api('/api/notes');
        document.getElementById('notesContent').value = notes.content || '';
    } catch (e) {
        console.error('Failed to load notes:', e);
    }
}

async function saveNotes() {
    const content = document.getElementById('notesContent').value;
    
    try {
        await api('/api/notes', {
            method: 'POST',
            body: JSON.stringify({ content })
        });
        loadActionLog();
        
        // Show save confirmation
        const btn = document.querySelector('.save-btn');
        btn.textContent = 'Saved!';
        setTimeout(() => btn.textContent = 'Save Notes', 1500);
    } catch (e) {
        console.error('Failed to save notes:', e);
    }
}

// Deliverables
async function loadDeliverables() {
    try {
        const items = await api('/api/deliverables');
        const grid = document.getElementById('deliverablesList');
        
        grid.innerHTML = items.map(d => `
            <div class="deliverable-card" onclick="openDeliverable('${d.path}')">
                <div class="icon">${d.icon}</div>
                <div class="name">${d.name}</div>
                <div class="type">${d.type}</div>
            </div>
        `).join('');
    } catch (e) {
        console.error('Failed to load deliverables:', e);
    }
}

function openDeliverable(path) {
    // Could open in file manager or show contents
    alert('Path: ' + path);
}

// Action Log
async function loadActionLog() {
    try {
        const log = await api('/api/action-log');
        const list = document.getElementById('actionLogList');
        
        list.innerHTML = log.slice(0, 20).map(item => {
            const time = new Date(item.timestamp).toLocaleTimeString('en-US', {
                hour: 'numeric',
                minute: '2-digit',
                hour12: true
            });
            const date = new Date(item.timestamp).toLocaleDateString('en-US', {
                month: 'short',
                day: 'numeric'
            });
            
            return `
                <div class="action-log-item">
                    <span class="timestamp">${date}, ${time}</span>
                    <span class="action">${item.action}</span>
                    ${item.details ? `<div class="details">${escapeHtml(item.details)}</div>` : ''}
                </div>
            `;
        }).join('');
    } catch (e) {
        console.error('Failed to load action log:', e);
    }
}

// Keyboard shortcuts
document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
        hideAddTask();
        hideEditTask();
    }
    
    if (e.key === 'Enter' && !e.shiftKey) {
        if (document.getElementById('addTaskModal').classList.contains('active')) {
            addTask();
        } else if (document.getElementById('editTaskModal').classList.contains('active')) {
            updateTask();
        }
    }
});

// Close modals on background click
document.querySelectorAll('.modal').forEach(modal => {
    modal.addEventListener('click', (e) => {
        if (e.target === modal) {
            modal.classList.remove('active');
        }
    });
});
```

### src/templates/index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Clawd Dashboard</title>
    <link rel="stylesheet" href="/static/css/style.css">
    <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>🤖</text></svg>">
</head>
<body>
    <div class="dashboard">
        <!-- Sidebar -->
        <aside class="sidebar">
            <div class="agent-profile">
                <div class="avatar">🤖</div>
                <h2 class="agent-name">Clawd</h2>
                <div class="status-indicators">
                    <span class="status-dot" id="statusDot"></span>
                    <span class="status-text" id="statusText">Connecting...</span>
                </div>
                <div class="status-detail" id="statusDetail"></div>
            </div>
        </aside>

        <!-- Main Content -->
        <main class="main-content">
            <!-- Header -->
            <header class="header">
                <div class="header-left">
                    <h1>🤖 Clawd Dashboard</h1>
                    <span class="online-badge" id="onlineBadge">● Online</span>
                </div>
                <div class="header-right">
                    <span class="last-sync" id="lastSync">Last sync: --</span>
                </div>
            </header>

            <!-- Kanban Board -->
            <section class="kanban-board">
                <div class="kanban-column" data-column="todo">
                    <div class="column-header">
                        <span class="column-icon">📋</span>
                        <h3>To Do</h3>
                        <span class="task-count" id="todoCount">0</span>
                    </div>
                    <div class="task-list" id="todoList"></div>
                    <button class="add-task-btn" onclick="showAddTask('todo')">+ Add Task</button>
                </div>

                <div class="kanban-column" data-column="in_progress">
                    <div class="column-header">
                        <span class="column-icon">⚡</span>
                        <h3>In Progress</h3>
                        <span class="task-count" id="in_progressCount">0</span>
                    </div>
                    <div class="task-list" id="in_progressList"></div>
                    <button class="add-task-btn" onclick="showAddTask('in_progress')">+ Add Task</button>
                </div>

                <div class="kanban-column" data-column="done">
                    <div class="column-header">
                        <span class="column-icon">✅</span>
                        <h3>Done</h3>
                        <span class="task-count" id="doneCount">0</span>
                    </div>
                    <div class="task-list" id="doneList"></div>
                </div>

                <div class="kanban-column" data-column="archived">
                    <div class="column-header">
                        <span class="column-icon">📦</span>
                        <h3>Archived</h3>
                        <span class="task-count" id="archivedCount">0</span>
                    </div>
                    <div class="task-list" id="archivedList"></div>
                </div>
            </section>

            <!-- Bottom Section -->
            <section class="bottom-section">
                <!-- Deliverables -->
                <div class="deliverables-section">
                    <h3>📁 Deliverables</h3>
                    <div class="deliverables-grid" id="deliverablesList"></div>
                </div>

                <!-- Notes and Action Log -->
                <div class="notes-log-section">
                    <div class="notes-panel">
                        <h3>📝 Notes for Clawd</h3>
                        <p class="notes-hint">Add tasks here — Clawd checks on every heartbeat</p>
                        <textarea id="notesContent" placeholder="Drop instructions or information here..."></textarea>
                        <button class="save-btn" onclick="saveNotes()">Save Notes</button>
                    </div>

                    <div class="action-log-panel">
                        <h3>📜 Action Log</h3>
                        <div class="action-log-list" id="actionLogList"></div>
                    </div>
                </div>
            </section>
        </main>
    </div>

    <!-- Add Task Modal -->
    <div class="modal" id="addTaskModal">
        <div class="modal-content">
            <h3>Add New Task</h3>
            <input type="text" id="newTaskTitle" placeholder="Task title..." autofocus>
            <textarea id="newTaskDesc" placeholder="Description (optional)..."></textarea>
            <input type="hidden" id="newTaskColumn" value="todo">
            <div class="modal-buttons">
                <button class="cancel-btn" onclick="hideAddTask()">Cancel</button>
                <button class="confirm-btn" onclick="addTask()">Add Task</button>
            </div>
        </div>
    </div>

    <!-- Edit Task Modal -->
    <div class="modal" id="editTaskModal">
        <div class="modal-content">
            <h3>Edit Task</h3>
            <input type="text" id="editTaskTitle" placeholder="Task title...">
            <textarea id="editTaskDesc" placeholder="Description..."></textarea>
            <input type="hidden" id="editTaskId">
            <input type="hidden" id="editTaskColumn">
            <div class="modal-buttons">
                <button class="delete-btn" onclick="deleteTask()">Delete</button>
                <button class="cancel-btn" onclick="hideEditTask()">Cancel</button>
                <button class="confirm-btn" onclick="updateTask()">Save</button>
            </div>
        </div>
    </div>

    <script src="/static/js/dashboard.js"></script>
</body>
</html>
```

