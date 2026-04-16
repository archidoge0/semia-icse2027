---
name: task-monitor
description: Real-time web dashboard for OpenClaw sessions and background tasks. Mobile-responsive with auto-refresh.
version: 0.1.0
---

# Task Monitor v0.1

Real-time monitoring dashboard for OpenClaw with web interface.

## Features

- 🌐 **Web Dashboard** - Beautiful, responsive UI accessible from any device
- 📱 **Mobile-First** - Optimized for phones and tablets
- 🔄 **Auto-Refresh** - Updates every 60 seconds
- 🎨 **Modern Design** - Gradient UI with dark theme
- 📊 **Live Data** - Main session, Discord, sub-agents, cron jobs
- 🚀 **Fast API** - JSON endpoint with intelligent caching (30s TTL)
- ⚡ **Performance** - <100ms response time (cached), ~15s cold cache

## Installation

```bash
cd skills/task-monitor
npm install
```

## Usage

### Start Web Server

```bash
./scripts/start-server.sh
```

Server will run on port **3030** (accessible on LAN).

**Access URLs:**
- Local: `http://localhost:3030`
- LAN: `http://<your-ip>:3030`

### Stop Server

```bash
./scripts/stop-server.sh
```

### API Endpoint

```bash
curl http://localhost:3030/api/status
```

Returns JSON with:
- Main session stats
- Discord session stats
- Active sub-agents (with descriptions)
- Recent cron job history

### Generate Markdown (v0.1)

Legacy markdown generator still available:

```bash
./scripts/generate-dashboard.js
```

Updates `DASHBOARD.md` in workspace root.

## Automation

CRON job runs every 5 minutes to update markdown dashboard:
`*/5 * * * *` -> Executes `generate-dashboard.js`

## Architecture

- **Backend:** Node.js + Express
- **Frontend:** Pure HTML/CSS/JS (no frameworks)
- **Data Source:** `openclaw sessions list --json` + `openclaw cron list --json`
- **Caching:** In-memory cache with 30-second TTL
  - Pre-warmed on server startup
  - Async background refresh when expired
  - Stale-while-revalidate pattern for optimal UX
- **Refresh:** Client-side polling (60s interval)

## Performance

**Without cache:**
- API response time: ~15 seconds (blocking)
- Problem: Each request blocks Node.js event loop

**With cache:**
- Cache hit: <100ms (~365x faster)
- Cache miss: ~15s (first request only)
- Stale cache: <100ms while refreshing in background
- Cache TTL: 30 seconds

The caching system ensures:
- Lightning-fast responses for most requests
- No blocking of concurrent requests
- Graceful degradation when cache expires

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to Task Monitor will be documented in this file.

## [0.1.0] - 2026-02-02

### Initial Release

#### Features
- 🌐 **Web Dashboard** - Beautiful, responsive UI accessible from any device
- 📱 **Mobile-First Design** - Optimized for phones and tablets
- 🔄 **Auto-Refresh** - Updates every 60 seconds automatically
- 🎨 **Modern UI** - Gradient design with dark theme
- 📊 **Real-Time Data** - Monitor main session, Discord, sub-agents, and cron jobs
- 🚀 **Fast API** - JSON endpoint with intelligent caching
- ⚡ **High Performance** - <100ms response time with caching, ~15s cold cache

#### Components
- **Web Server** (`server.js`) - Express-based HTTP server on port 3030
- **Dashboard Generator** (`scripts/generate-dashboard.js`) - Legacy markdown generator
- **Management Scripts**:
  - `start-server.sh` - Start the web server
  - `stop-server.sh` - Stop the web server gracefully

#### Technical Details
- **Cache System**: Two-tier caching (30s for sessions, 5min for cron jobs)
- **Async Architecture**: Non-blocking event loop for fast response times
- **Session Detection**: Automatically finds and displays all active sessions
- **Cron Integration**: Lists all scheduled jobs with next execution times
- **Mobile Optimization**: Responsive design adapts to any screen size

#### API Endpoints
- `GET /` - HTML dashboard interface
- `GET /api/status` - JSON API with session and cron data

#### Dependencies
- `express` ^4.22.1 - Web server framework

#### Platform Support
- Node.js >= 14.0.0
- Linux, macOS, Windows (WSL)

#### Usage
```bash
# Installation
cd skills/task-monitor
npm install

# Start server
./scripts/start-server.sh

# Access dashboard
http://localhost:3030          # Local
http://<your-ip>:3030         # LAN

# Stop server
./scripts/stop-server.sh
```

#### Documentation
- `README.md` - Comprehensive usage guide
- `SKILL.md` - OpenClaw skill metadata and overview
- `CHANGELOG.md` - This file

---

**License:** MIT  
**Author:** OpenClaw Community  
**Repository:** https://github.com/openclaw/clawhub

### README.md

# 🤖 Task Monitor v0.1

Real-time web dashboard for monitoring OpenClaw sessions and background tasks with a beautiful, mobile-responsive interface.

## ✨ Features

- **🌐 Web Dashboard** - Beautiful, responsive UI accessible from any device (desktop, tablet, mobile)
- **📱 Mobile-First Design** - Optimized touch-friendly interface for phones and tablets
- **🔄 Auto-Refresh** - Live updates every 60 seconds without manual intervention
- **🎨 Modern UI** - Gradient design with dark theme and glassmorphism effects
- **📊 Comprehensive Monitoring** - Track main session, Discord, sub-agents, and cron jobs
- **🚀 Fast API** - JSON endpoint with intelligent caching (30s TTL)
- **⚡ High Performance** - <100ms response time (cached), ~15s cold cache
- **💾 Smart Caching** - Stale-while-revalidate pattern ensures fast responses even when cache expires

## 📋 Prerequisites

- Node.js 14.0.0 or higher
- OpenClaw CLI installed and configured
- Access to `openclaw sessions list` and `openclaw cron list` commands

## 🚀 Installation

1. Navigate to the skill directory:
```bash
cd skills/task-monitor
```

2. Install dependencies:
```bash
npm install
```

## 📖 Usage

### Start the Web Server

```bash
./scripts/start-server.sh
```

The server will start on port **3030** and be accessible on your local network.

**Access URLs:**
- **Local:** `http://localhost:3030`
- **LAN:** `http://<your-ip>:3030`

To find your IP address:
- **Linux/Mac:** `hostname -I` or `ifconfig`
- **Windows:** `ipconfig`

### Stop the Server

```bash
./scripts/stop-server.sh
```

### View Server Logs

```bash
tail -f ~/.openclaw/task-monitor-server.log
```

### API Endpoint

The dashboard exposes a JSON API endpoint:

```bash
curl http://localhost:3030/api/status
```

**Response Example:**
```json
{
  "timestamp": "2024-02-01T23:15:00.000Z",
  "totalSessions": 5,
  "main": {
    "model": "anthropic/claude-sonnet-4",
    "totalTokens": 125000,
    "contextTokens": 50000,
    "ageMs": 3600000
  },
  "discord": {
    "model": "anthropic/claude-sonnet-4",
    "totalTokens": 85000,
    "contextTokens": 35000,
    "ageMs": 7200000
  },
  "subagents": [
    {
      "sessionId": "abc123...",
      "description": "Processing user request...",
      "model": "anthropic/claude-sonnet-4",
      "totalTokens": 15000,
      "ageMs": 300000
    }
  ],
  "recentCrons": [
    {
      "name": "heartbeat-check",
      "updatedAt": 1706827500000,
      "model": "anthropic/claude-sonnet-4"
    }
  ],
  "cached": true,
  "cacheAge": 15
}
```

### Legacy Markdown Generator (v0.1)

The original markdown generator is still available:

```bash
./scripts/generate-dashboard.js
```

This creates/updates `DASHBOARD.md` in your workspace root.

## 🏗️ Architecture

### Technology Stack
- **Backend:** Node.js + Express
- **Frontend:** Pure HTML/CSS/JavaScript (no frameworks required)
- **Data Source:** OpenClaw CLI (`sessions list`, `cron list`)
- **Caching:** In-memory cache with 30-second TTL

### Caching Strategy
- **Pre-warmed on startup** - Cache loaded immediately when server starts
- **Async background refresh** - Non-blocking cache updates
- **Stale-while-revalidate** - Returns stale data while fetching fresh data
- **Separate cron cache** - Cron jobs cached for 5 minutes (they rarely change)

### Performance Metrics

| Scenario | Response Time | Notes |
|----------|---------------|-------|
| Cache Hit | <100ms | ~365x faster than cold fetch |
| Cache Miss | ~15s | First request or expired cache |
| Stale Cache | <100ms | Returns stale data while refreshing |

## 📱 Mobile Experience

The dashboard is fully optimized for mobile devices:
- Touch-friendly card-based layout
- Responsive grid that adapts to screen size
- Readable fonts on small screens
- No horizontal scrolling
- Optimized for portrait and landscape modes

## 🔧 Configuration

### Change Port

Edit `server.js` and modify:
```javascript
const PORT = 3030; // Change to your desired port
```

### Adjust Cache TTL

Edit `server.js`:
```javascript
const CACHE_TTL_MS = 30000; // 30 seconds (adjust as needed)
const CRON_CACHE_TTL_MS = 300000; // 5 minutes (adjust as needed)
```

### Customize UI

The HTML dashboard is embedded in `server.js`. You can modify:
- Color scheme (CSS gradients)
- Refresh interval (JavaScript: `setInterval`)
- Card layout and content
- Typography and spacing

## 🔄 Automation

### Optional: CRON Integration

You can set up a cron job to keep the markdown dashboard updated:

```bash
openclaw cron add "*/5 * * * *" "cd ~/clawd/skills/task-monitor && ./scripts/generate-dashboard.js" --name "dashboard-update"
```

This updates `DASHBOARD.md` every 5 minutes.

## 🐛 Troubleshooting

### Server won't start
- Check if port 3030 is already in use: `lsof -i :3030`
- Verify Node.js is installed: `node --version`
- Check logs: `cat ~/.openclaw/task-monitor-server.log`

### Empty dashboard
- Ensure OpenClaw CLI is working: `openclaw sessions list --json`
- Verify you have active sessions
- Check browser console for JavaScript errors

### Performance issues
- Increase cache TTL if data freshness isn't critical
- Check if `openclaw` commands are slow (try running manually)
- Monitor server logs for errors

## 📝 License

MIT License - Free to use, modify, and distribute.

## 🤝 Contributing

Contributions welcome! This skill is part of the OpenClaw ecosystem.

## 🔗 Related Skills

- **session-manager** - Manage OpenClaw sessions
- **cron-helper** - Advanced cron job management
- **log-viewer** - View and search OpenClaw logs

## 📚 Learn More

- [OpenClaw Documentation](https://openclaw.org/docs)
- [ClawHub](https://clawhub.org)
- [OpenClaw GitHub](https://github.com/openclaw)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jorgermp",
  "slug": "task-monitor",
  "displayName": "Task Monitor",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770049062894,
    "commit": "https://github.com/clawdbot/skills/commit/4f8dc79c6c121c08aa533fce7afd5530d542d5da"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "task-monitor",
  "version": "0.1.0",
  "description": "Real-time web dashboard for OpenClaw sessions and background tasks. Mobile-responsive with auto-refresh.",
  "main": "server.js",
  "scripts": {
    "start": "node server.js",
    "dev": "node server.js"
  },
  "dependencies": {
    "express": "^4.22.1"
  },
  "keywords": [
    "monitoring",
    "dashboard",
    "web",
    "express",
    "mobile-responsive",
    "openclaw",
    "real-time",
    "sessions",
    "task-management"
  ],
  "author": "OpenClaw Community",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/openclaw/clawhub"
  },
  "engines": {
    "node": ">=14.0.0"
  }
}
```

### scripts/generate-dashboard.js

```javascript
#!/usr/bin/env node

const { execSync } = require('child_process');
const fs = require('fs');
const path = require('path');

try {
  // 1. Get sessions
  const output = execSync('openclaw sessions list --json', { encoding: 'utf-8' });
  const data = JSON.parse(output);
  const sessions = data.sessions || [];

  // 2. Filter & Sort
  // Sort by updatedAt descending
  sessions.sort((a, b) => b.updatedAt - a.updatedAt);

  // 3. Generate Markdown
  let md = '# 🚀 OpenClaw Task Dashboard\n\n';
  md += `**Last Updated:** ${new Date().toLocaleString()}\n`;
  md += `**Total Sessions:** ${data.count}\n\n`;

  // Active Sub-agents (Tasks)
  const subagents = sessions.filter(s => s.key.includes(':subagent:'));
  
  if (subagents.length > 0) {
    md += '## 🛠️ Active Background Tasks\n\n';
    
    subagents.forEach(s => {
      const age = formatAge(s.ageMs);
      const status = s.abortedLastRun ? '❌ Aborted' : '✅ Running/Idle';
      const shortId = s.sessionId.substring(0, 8);
      const description = getTaskDescription(s.sessionId);
      
      md += `### 📌 Task: \`${shortId}\`\n`;
      md += `**Description:** ${description}\n`;
      md += `**Model:** ${s.model} | **Age:** ${age} | **Status:** ${status} | **Tokens:** ${s.totalTokens}\n\n`;
    });
  } else {
    md += '## 🛠️ Active Background Tasks\n\n_No active sub-agents._\n\n';
  }

  // Cron Jobs (Recent)
  const crons = sessions.filter(s => s.key.includes(':cron:'));
  if (crons.length > 0) {
    md += '## 🕒 Recent Cron Jobs\n\n';
    md += '| Job ID | Last Run | Model |\n';
    md += '|--------|----------|-------|\n';
    
    crons.slice(0, 5).forEach(s => { // Show top 5
       const jobId = s.key.split(':').pop();
       const date = new Date(s.updatedAt).toLocaleString();
       md += `| \`${jobId}\` | ${date} | ${s.model} |\n`;
    });
    md += '\n';
  }

  // Write to file
  const dashboardPath = path.resolve(process.env.HOME, 'clawd', 'DASHBOARD.md');
  fs.writeFileSync(dashboardPath, md);
  
  console.log(`Dashboard updated at: ${dashboardPath}`);

} catch (error) {
  console.error('Error generating dashboard:', error);
  process.exit(1);
}

function formatAge(ms) {
  const sec = Math.floor(ms / 1000);
  const min = Math.floor(sec / 60);
  const hr = Math.floor(min / 60);
  
  if (hr > 0) return `${hr}h ${min % 60}m`;
  if (min > 0) return `${min}m ${sec % 60}s`;
  return `${sec}s`;
}

function getTaskDescription(sessionId) {
  try {
    const transcriptPath = path.join(
      process.env.HOME,
      '.openclaw/agents/main/sessions',
      `${sessionId}.jsonl`
    );
    
    if (!fs.existsSync(transcriptPath)) {
      return 'Unknown task (transcript not found)';
    }
    
    // Read first line of JSONL (user's initial message)
    const content = fs.readFileSync(transcriptPath, 'utf-8');
    const lines = content.trim().split('\n');
    
    if (lines.length === 0) return 'Empty transcript';
    
    const firstMessage = JSON.parse(lines[0]);
    
    // Look for user message
    if (firstMessage.role === 'user' && firstMessage.content) {
      // Truncate to 80 chars
      const text = firstMessage.content.substring(0, 80);
      return text + (firstMessage.content.length > 80 ? '...' : '');
    }
    
    return 'Task description unavailable';
  } catch (error) {
    return `Error reading task: ${error.message}`;
  }
}
```

### scripts/start-server.sh

```shell
#!/bin/bash

# Task Monitor Web Server Startup Script

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SERVER_SCRIPT="$SCRIPT_DIR/../server.js"
LOG_FILE="$HOME/.openclaw/task-monitor-server.log"
PID_FILE="$HOME/.openclaw/task-monitor-server.pid"

# Check if already running
if [ -f "$PID_FILE" ]; then
  PID=$(cat "$PID_FILE")
  if ps -p "$PID" > /dev/null 2>&1; then
    echo "Server already running with PID $PID"
    exit 0
  else
    rm "$PID_FILE"
  fi
fi

# Start server in background
echo "Starting Task Monitor Web Server..."
nohup node "$SERVER_SCRIPT" >> "$LOG_FILE" 2>&1 &
echo $! > "$PID_FILE"

echo "Server started with PID $(cat "$PID_FILE")"
echo "Logs: $LOG_FILE"
echo "Access: http://localhost:3030 (or http://<your-ip>:3030 on LAN)"
```

### scripts/stop-server.sh

```shell
#!/bin/bash

PID_FILE="$HOME/.openclaw/task-monitor-server.pid"

if [ ! -f "$PID_FILE" ]; then
  echo "Server not running (no PID file)"
  exit 0
fi

PID=$(cat "$PID_FILE")

if ps -p "$PID" > /dev/null 2>&1; then
  echo "Stopping server (PID $PID)..."
  kill "$PID"
  rm "$PID_FILE"
  echo "Server stopped"
else
  echo "Server not running (stale PID file)"
  rm "$PID_FILE"
fi
```

### server.js

```javascript
#!/usr/bin/env node

const express = require('express');
const { exec } = require('child_process');
const { promisify } = require('util');
const fs = require('fs');
const path = require('path');

const execAsync = promisify(exec);

const app = express();
const PORT = 3030;
const HOST = '0.0.0.0';

// Cache configuration
const CACHE_TTL_MS = 30000; // 30 seconds
const CRON_CACHE_TTL_MS = 300000; // 5 minutes (cron jobs change rarely)
let cache = {
  data: null,
  timestamp: 0,
  isRefreshing: false
};
let cronJobsCache = {
  jobs: [],
  timestamp: 0
};

// Fetch fresh data
async function fetchStatusData() {
  try {
    const { stdout: output } = await execAsync('openclaw sessions list --json', { timeout: 10000 });
    const data = JSON.parse(output);
    const sessions = data.sessions || [];

    // Get cron job names (with persistent cache)
    let cronJobs = cronJobsCache.jobs; // Start with cached value
    const cronCacheAge = Date.now() - cronJobsCache.timestamp;
    
    // Only refresh if cache is old or empty
    if (cronJobsCache.jobs.length === 0 || cronCacheAge > CRON_CACHE_TTL_MS) {
      try {
        const { stdout: cronOutput } = await execAsync('openclaw cron list --json', { timeout: 10000 });
        const cronData = JSON.parse(cronOutput);
        const freshJobs = cronData.jobs || [];
        
        if (freshJobs.length > 0) {
          cronJobsCache.jobs = freshJobs;
          cronJobsCache.timestamp = Date.now();
          cronJobs = freshJobs;
          console.log(`Cron cache updated: ${freshJobs.length} jobs (age was ${Math.round(cronCacheAge / 1000)}s)`);
        } else {
          console.warn('Cron list returned empty, keeping cached data');
        }
      } catch (e) {
        console.warn(`Failed to load cron jobs (using cached: ${cronJobsCache.jobs.length}):`, e.message);
        // Keep existing cronJobs from cache
      }
    } else {
      console.log(`Using cached cron jobs (${cronJobs.length}, age: ${Math.round(cronCacheAge / 1000)}s)`);
    }

    // Sort by updatedAt descending
    sessions.sort((a, b) => b.updatedAt - a.updatedAt);

    // Classify sessions
    const mainSession = sessions.find(s => s.key === 'agent:main:main');
    const discordSession = sessions.find(s => s.key.includes(':discord:channel:'));
    const subagents = sessions.filter(s => s.key.includes(':subagent:'));
    const cronSessions = sessions.filter(s => s.key.includes(':cron:')).slice(0, 5);

    // Enhance subagents with descriptions
    const enhancedSubagents = subagents.map(s => ({
      ...s,
      description: getTaskDescription(s.sessionId)
    }));

    // Enhance cron sessions with job names
    const enhancedCrons = cronSessions.map(s => {
      const jobId = s.key.split(':cron:')[1];
      const cronJob = cronJobs.find(j => j.id === jobId);
      const name = cronJob ? cronJob.name : 'Unknown Job';
      if (!cronJob && cronJobs.length > 0) {
        console.log(`No match for jobId: ${jobId}, available IDs: ${cronJobs.slice(0, 3).map(j => j.id).join(', ')}`);
      }
      return {
        ...s,
        name: name
      };
    });

    return {
      timestamp: new Date().toISOString(),
      totalSessions: data.count,
      main: mainSession,
      discord: discordSession,
      subagents: enhancedSubagents,
      recentCrons: enhancedCrons
    };
  } catch (error) {
    console.error('Error fetching status data:', error);
    throw error;
  }
}

// Background refresh
async function refreshCache() {
  if (cache.isRefreshing) return;
  
  cache.isRefreshing = true;
  try {
    const data = await fetchStatusData();
    cache.data = data;
    cache.timestamp = Date.now();
    console.log(`Cache refreshed at ${new Date().toISOString()}`);
  } catch (error) {
    console.error('Cache refresh failed:', error.message);
  } finally {
    cache.isRefreshing = false;
  }
}

// API endpoint with caching
app.get('/api/status', async (req, res) => {
  try {
    const now = Date.now();
    const cacheAge = now - cache.timestamp;
    
    // Return cached data if valid
    if (cache.data && cacheAge < CACHE_TTL_MS) {
      console.log(`Cache hit (age: ${Math.round(cacheAge / 1000)}s)`);
      return res.json({
        ...cache.data,
        cached: true,
        cacheAge: Math.round(cacheAge / 1000)
      });
    }
    
    // Cache expired or missing - trigger refresh
    if (!cache.isRefreshing) {
      refreshCache(); // Fire and forget
    }
    
    // If we have stale data, return it while refreshing in background
    if (cache.data) {
      console.log(`Returning stale cache (age: ${Math.round(cacheAge / 1000)}s) while refreshing`);
      return res.json({
        ...cache.data,
        cached: true,
        cacheAge: Math.round(cacheAge / 1000),
        refreshing: true
      });
    }
    
    // No cache at all - wait for fresh data
    console.log('No cache available, fetching fresh data...');
    const data = await fetchStatusData();
    cache.data = data;
    cache.timestamp = Date.now();
    
    res.json({
      ...data,
      cached: false
    });
  } catch (error) {
    console.error('Error in /api/status:', error);
    res.status(500).json({ 
      error: error.message,
      timestamp: new Date().toISOString()
    });
  }
});

// HTML Dashboard
app.get('/', (req, res) => {
  res.send(`<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>🤖 Task Monitor</title>
  <style>
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
    }
    body {
      font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      color: #fff;
      padding: 1rem;
      min-height: 100vh;
    }
    .container {
      max-width: 1200px;
      margin: 0 auto;
    }
    header {
      text-align: center;
      margin-bottom: 2rem;
      padding: 1rem;
      background: rgba(255,255,255,0.1);
      border-radius: 12px;
      backdrop-filter: blur(10px);
    }
    h1 {
      font-size: 2rem;
      margin-bottom: 0.5rem;
    }
    .timestamp {
      font-size: 0.9rem;
      opacity: 0.8;
    }
    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
      gap: 1rem;
      margin-bottom: 1rem;
    }
    .card {
      background: rgba(255,255,255,0.15);
      border-radius: 12px;
      padding: 1.5rem;
      backdrop-filter: blur(10px);
      box-shadow: 0 8px 32px rgba(0,0,0,0.1);
    }
    .card h2 {
      font-size: 1.3rem;
      margin-bottom: 1rem;
      display: flex;
      align-items: center;
      gap: 0.5rem;
    }
    .stat {
      margin-bottom: 0.8rem;
      padding-bottom: 0.8rem;
      border-bottom: 1px solid rgba(255,255,255,0.2);
    }
    .stat:last-child {
      border-bottom: none;
    }
    .stat-label {
      font-size: 0.85rem;
      opacity: 0.8;
      margin-bottom: 0.3rem;
    }
    .stat-value {
      font-size: 1.1rem;
      font-weight: 600;
    }
    .badge {
      display: inline-block;
      padding: 0.25rem 0.75rem;
      border-radius: 12px;
      font-size: 0.8rem;
      font-weight: 600;
      background: rgba(255,255,255,0.2);
    }
    .badge-success {
      background: rgba(76, 217, 100, 0.3);
    }
    .badge-warning {
      background: rgba(255, 204, 0, 0.3);
    }
    .badge-error {
      background: rgba(255, 59, 48, 0.3);
    }
    .task-item {
      margin-bottom: 1rem;
      padding: 1rem;
      background: rgba(255,255,255,0.1);
      border-radius: 8px;
    }
    .task-item:last-child {
      margin-bottom: 0;
    }
    .task-desc {
      font-size: 0.9rem;
      opacity: 0.9;
      margin: 0.5rem 0;
    }
    .task-meta {
      font-size: 0.8rem;
      opacity: 0.7;
      display: flex;
      gap: 1rem;
      flex-wrap: wrap;
    }
    .empty {
      text-align: center;
      opacity: 0.6;
      padding: 2rem;
      font-style: italic;
    }
    @media (max-width: 768px) {
      body {
        padding: 0.5rem;
      }
      h1 {
        font-size: 1.5rem;
      }
      .grid {
        grid-template-columns: 1fr;
      }
      .card {
        padding: 1rem;
      }
    }
    .loading {
      text-align: center;
      padding: 2rem;
      opacity: 0.7;
    }
  </style>
</head>
<body>
  <div class="container">
    <header>
      <h1>🤖 OpenClaw Task Monitor</h1>
      <div class="timestamp" id="timestamp">Loading...</div>
    </header>
    
    <div id="content">
      <div class="loading">⏳ Loading status...</div>
    </div>
  </div>

  <script>
    async function fetchStatus() {
      try {
        const response = await fetch('/api/status');
        const data = await response.json();
        renderDashboard(data);
      } catch (error) {
        document.getElementById('content').innerHTML = 
          '<div class="card"><h2>❌ Error</h2><p>' + error.message + '</p></div>';
      }
    }

    function renderDashboard(data) {
      const timestamp = new Date(data.timestamp).toLocaleString();
      let statusText = 'Last updated: ' + timestamp;
      if (data.cached) {
        statusText += ' (cached: ' + data.cacheAge + 's ago';
        if (data.refreshing) {
          statusText += ', refreshing...';
        }
        statusText += ')';
      }
      document.getElementById('timestamp').textContent = statusText;

      let html = '<div class="grid">';

      // Main Session Card
      if (data.main) {
        const age = formatAge(data.main.ageMs);
        html += \`
          <div class="card">
            <h2>💻 Main Session</h2>
            <div class="stat">
              <div class="stat-label">Model</div>
              <div class="stat-value">\${data.main.model}</div>
            </div>
            <div class="stat">
              <div class="stat-label">Tokens</div>
              <div class="stat-value">\${(data.main.totalTokens / 1000).toFixed(1)}k / \${(data.main.contextTokens / 1000).toFixed(0)}k</div>
            </div>
            <div class="stat">
              <div class="stat-label">Age</div>
              <div class="stat-value">\${age}</div>
            </div>
          </div>
        \`;
      }

      // Discord Session Card
      if (data.discord) {
        const age = formatAge(data.discord.ageMs);
        html += \`
          <div class="card">
            <h2>💬 Discord Session</h2>
            <div class="stat">
              <div class="stat-label">Model</div>
              <div class="stat-value">\${data.discord.model}</div>
            </div>
            <div class="stat">
              <div class="stat-label">Tokens</div>
              <div class="stat-value">\${(data.discord.totalTokens / 1000).toFixed(1)}k / \${(data.discord.contextTokens / 1000).toFixed(0)}k</div>
            </div>
            <div class="stat">
              <div class="stat-label">Age</div>
              <div class="stat-value">\${age}</div>
            </div>
          </div>
        \`;
      }

      // Summary Card
      html += \`
        <div class="card">
          <h2>📊 Summary</h2>
          <div class="stat">
            <div class="stat-label">Total Sessions</div>
            <div class="stat-value">\${data.totalSessions}</div>
          </div>
          <div class="stat">
            <div class="stat-label">Active Tasks</div>
            <div class="stat-value">\${data.subagents.length}</div>
          </div>
          <div class="stat">
            <div class="stat-label">Recent Crons</div>
            <div class="stat-value">\${data.recentCrons.length}</div>
          </div>
        </div>
      \`;

      html += '</div>';

      // Background Tasks
      html += '<div class="card">';
      html += '<h2>🛠️ Background Tasks</h2>';
      if (data.subagents.length > 0) {
        data.subagents.forEach(task => {
          const age = formatAge(task.ageMs);
          const status = task.abortedLastRun ? 
            '<span class="badge badge-error">Aborted</span>' : 
            '<span class="badge badge-success">Running</span>';
          html += \`
            <div class="task-item">
              <div><strong>Task \${task.sessionId.substring(0, 8)}</strong> \${status}</div>
              <div class="task-desc">\${task.description}</div>
              <div class="task-meta">
                <span>Model: \${task.model}</span>
                <span>Age: \${age}</span>
                <span>Tokens: \${task.totalTokens}</span>
              </div>
            </div>
          \`;
        });
      } else {
        html += '<div class="empty">No active background tasks</div>';
      }
      html += '</div>';

      // Recent Cron Jobs
      html += '<div class="card">';
      html += '<h2>🕒 Recent Cron Jobs</h2>';
      if (data.recentCrons.length > 0) {
        data.recentCrons.forEach(cron => {
          const lastRun = new Date(cron.updatedAt).toLocaleString();
          const status = cron.abortedLastRun ? 
            '<span class="badge badge-error">Error</span>' : 
            '<span class="badge badge-success">OK</span>';
          const jobName = cron.name || 'Unknown Job';
          html += \`
            <div class="task-item">
              <div><strong>\${jobName}</strong> \${status}</div>
              <div class="task-meta">
                <span>Last run: \${lastRun}</span>
                <span>Model: \${cron.model}</span>
              </div>
            </div>
          \`;
        });
      } else {
        html += '<div class="empty">No recent cron jobs</div>';
      }
      html += '</div>';

      document.getElementById('content').innerHTML = html;
    }

    function formatAge(ms) {
      const sec = Math.floor(ms / 1000);
      const min = Math.floor(sec / 60);
      const hr = Math.floor(min / 60);
      const day = Math.floor(hr / 24);

      if (day > 0) return \`\${day}d \${hr % 24}h\`;
      if (hr > 0) return \`\${hr}h \${min % 60}m\`;
      if (min > 0) return \`\${min}m \${sec % 60}s\`;
      return \`\${sec}s\`;
    }

    // Initial fetch
    fetchStatus();

    // Auto-refresh every 60 seconds
    setInterval(fetchStatus, 60000);
  </script>
</body>
</html>`);
});

// Helper function
function getTaskDescription(sessionId) {
  try {
    const transcriptPath = path.join(
      process.env.HOME,
      '.openclaw/agents/main/sessions',
      `${sessionId}.jsonl`
    );

    if (!fs.existsSync(transcriptPath)) {
      return 'Unknown task (transcript not found)';
    }

    const content = fs.readFileSync(transcriptPath, 'utf-8');
    const lines = content.trim().split('\n');

    if (lines.length === 0) return 'Empty transcript';

    // Find first user message in new format
    for (const line of lines) {
      const entry = JSON.parse(line);
      
      // New format: { type: "message", message: { role: "user", content: [...] } }
      if (entry.type === 'message' && entry.message?.role === 'user') {
        const contentArray = entry.message.content;
        if (Array.isArray(contentArray) && contentArray.length > 0) {
          const textContent = contentArray.find(c => c.type === 'text');
          if (textContent?.text) {
            const text = textContent.text.substring(0, 100);
            return text + (textContent.text.length > 100 ? '...' : '');
          }
        }
      }
      
      // Old format fallback: { role: "user", content: "..." }
      if (entry.role === 'user' && entry.content) {
        const text = entry.content.substring(0, 100);
        return text + (entry.content.length > 100 ? '...' : '');
      }
    }

    return 'Task description unavailable';
  } catch (error) {
    return `Error: ${error.message}`;
  }
}

// Start server
app.listen(PORT, HOST, async () => {
  console.log(`🤖 Task Monitor running at http://${HOST}:${PORT}`);
  console.log(`Local access: http://localhost:${PORT}`);
  console.log(`LAN access: http://<your-ip>:${PORT}`);
  
  // Pre-warm cache on startup
  console.log('Pre-warming cache...');
  await refreshCache();
  console.log('Cache ready');
});
```

### update-dashboard.js

```javascript
#!/usr/bin/env node
/**
 * update-dashboard.js
 * 
 * Actualiza DASHBOARD.md con el estado actual de las sesiones de OpenClaw.
 * Este script se ejecuta vía cron para mantener el dashboard sincronizado.
 */

const fs = require('fs');
const path = require('path');

const DASHBOARD_PATH = path.join(__dirname, '../../DASHBOARD.md');
const SESSION_DATA_PATH = process.argv[2]; // Opcional: ruta a JSON con datos de sesiones

/**
 * Formatea un timestamp a fecha legible
 */
function formatDate(timestamp) {
  if (!timestamp) return 'N/A';
  const date = new Date(timestamp);
  return date.toISOString().replace('T', ' ').substring(0, 19) + ' UTC';
}

/**
 * Genera el contenido del dashboard
 */
function generateDashboard(sessions) {
  const now = new Date().toISOString().replace('T', ' ').substring(0, 19) + ' UTC';
  
  let md = `# DASHBOARD.md\n\n`;
  md += `**Última actualización:** ${now}\n\n`;
  md += `---\n\n`;
  md += `## Sesiones Activas (${sessions.count})\n\n`;

  if (sessions.count === 0) {
    md += `*No hay sesiones activas.*\n\n`;
    return md;
  }

  // Agrupar por tipo
  const byType = {
    'cron': [],
    'main': [],
    'discord': [],
    'subagent': [],
    'other': []
  };

  sessions.sessions.forEach(s => {
    if (s.key.includes('cron:')) byType.cron.push(s);
    else if (s.key.includes('discord:')) byType.discord.push(s);
    else if (s.key.includes('subagent:')) byType.subagent.push(s);
    else if (s.key === 'agent:main:main') byType.main.push(s);
    else byType.other.push(s);
  });

  // Main session
  if (byType.main.length > 0) {
    md += `### 🏠 Sesión Principal\n\n`;
    byType.main.forEach(s => {
      md += `- **${s.displayName || s.key}**\n`;
      md += `  - Modelo: \`${s.model || 'N/A'}\`\n`;
      md += `  - Tokens: ${s.totalTokens || 0}\n`;
      md += `  - Última actividad: ${formatDate(s.updatedAt)}\n\n`;
    });
  }

  // Discord sessions
  if (byType.discord.length > 0) {
    md += `### 💬 Sesiones Discord\n\n`;
    byType.discord.forEach(s => {
      md += `- **${s.displayName || s.key}**\n`;
      md += `  - Tokens: ${s.totalTokens || 0}\n`;
      md += `  - Última actividad: ${formatDate(s.updatedAt)}\n\n`;
    });
  }

  // Cron jobs
  if (byType.cron.length > 0) {
    md += `### ⏱️ Tareas Programadas (Cron)\n\n`;
    byType.cron.forEach(s => {
      const jobId = s.key.split(':').pop();
      md += `- **Cron Job:** \`${jobId.substring(0, 8)}...\`\n`;
      md += `  - Modelo: \`${s.model || 'N/A'}\`\n`;
      md += `  - Tokens: ${s.totalTokens || 0}\n`;
      md += `  - Última ejecución: ${formatDate(s.updatedAt)}\n\n`;
    });
  }

  // Subagents
  if (byType.subagent.length > 0) {
    md += `### 🤖 Sub-agentes\n\n`;
    byType.subagent.forEach(s => {
      md += `- **${s.displayName || s.key}**\n`;
      md += `  - Tokens: ${s.totalTokens || 0}\n`;
      md += `  - Última actividad: ${formatDate(s.updatedAt)}\n\n`;
    });
  }

  // Other
  if (byType.other.length > 0) {
    md += `### 📋 Otras Sesiones\n\n`;
    byType.other.forEach(s => {
      md += `- **${s.displayName || s.key}**\n`;
      md += `  - Tokens: ${s.totalTokens || 0}\n`;
      md += `  - Última actividad: ${formatDate(s.updatedAt)}\n\n`;
    });
  }

  md += `---\n\n`;
  md += `*Dashboard generado automáticamente por task-monitor*\n`;

  return md;
}

/**
 * Main
 */
async function main() {
  let sessions;

  if (SESSION_DATA_PATH && fs.existsSync(SESSION_DATA_PATH)) {
    // Leer desde archivo JSON
    const data = fs.readFileSync(SESSION_DATA_PATH, 'utf8');
    sessions = JSON.parse(data);
  } else {
    // Leer desde stdin (tool result)
    console.error('ERROR: No session data provided');
    process.exit(1);
  }

  const dashboardContent = generateDashboard(sessions);
  fs.writeFileSync(DASHBOARD_PATH, dashboardContent, 'utf8');
  
  console.log(`✅ DASHBOARD.md actualizado: ${sessions.count} sesiones`);
}

main().catch(err => {
  console.error('ERROR:', err.message);
  process.exit(1);
});
```

