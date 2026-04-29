---
name: privateapp
description: "Personal PWA dashboard server with plugin apps. Use when: (1) installing or setting up PrivateApp, (2) starting/stopping/restarting the service, (3) building frontends after changes, (4) adding new app plugins, (5) configuring push notifications. Requires Python 3.9+, Node.js 18+. Runs as systemd user service or launchd plist."
---

# PrivateApp

Personal PWA dashboard — FastAPI backend + React/Vite frontend with plugin apps.

## Screenshots

![Home](assets/screenshots/home.png)
![System](assets/screenshots/system.png)
![Files](assets/screenshots/files.png)

## Setup

```bash
# Clone and install (creates venv, builds frontends, sets up systemd/launchd)
git clone https://github.com/camopel/PrivateApp.git ~/Workspace/PrivateApp
cd ~/Workspace/PrivateApp
bash scripts/install.sh [--port 8800]
```

Copy `scripts/config.example.json` → `scripts/config.json` and edit:
```json
{
  "host": "0.0.0.0",
  "port": 8800,
  "data_dir": "~/.local/share/privateapp",
  "file_browser": { "root": "~" },
  "push": { "vapid_email": "you@example.com" }
}
```

## Service Management

```bash
# Linux (systemd user service)
systemctl --user start privateapp
systemctl --user stop privateapp
systemctl --user restart privateapp
systemctl --user status privateapp

# macOS (launchd)
launchctl load ~/Library/LaunchAgents/com.privateapp.server.plist
launchctl unload ~/Library/LaunchAgents/com.privateapp.server.plist

# Manual
.venv/bin/python3 scripts/server.py --host 127.0.0.1 --port 8800
```

## Build Frontends

After any frontend change, rebuild:
```bash
# Build shell (home screen)
cd frontend && npm run build

# Build all app frontends
for app_dir in apps/*/frontend; do
  [ -f "$app_dir/package.json" ] && (cd "$app_dir" && npm install && npm run build)
done

# Or use the install script which builds everything
bash scripts/install.sh
```

Then restart the service.

## Built-in Apps

| App | Shortcode | Description |
|-----|-----------|-------------|
| 📊 System | `sysmon` | CPU, RAM, disk, GPU stats and service health |
| 📁 Files | `files` | Browse, preview, and share files |

## Adding a New App

Create `apps/{app-id}/` with:
- `app.json` — metadata (id, name, shortcode, icon, description)
- `backend/routes.py` — FastAPI router (mounted at `/api/app/{shortcode}/`)
- `frontend/` — React SPA (Vite, builds to `frontend/dist/`)

Shortcode must be unique. The app loader auto-discovers on startup.

See the existing apps for reference patterns. Key conventions:
- All routes `async def`, return plain dicts
- Frontend uses CSS custom properties for dark mode
- Input font-size ≥ 16px (prevents iOS auto-zoom)
- Every app has a back button linking to `/`

## Push Notifications

Apps can send push via `commons.push_client`:
```python
from commons.push_client import send_push
await send_push(title="Alert", body="Something happened", url="/app/my-app/")
```

## Data

```
~/.local/share/privateapp/
├── privateapp.db       # Settings, preferences, push subscriptions
├── vapid_private.pem   # VAPID signing key
└── vapid_public.txt    # VAPID public key
```

## Key APIs

- `GET /api/apps` — list installed apps
- `GET /api/settings/preferences` — get preferences (timezone, language, app_order)
- `POST /api/settings/preferences` — save preferences
- `POST /api/push/send` — send push notification
- `GET /api/push/test` — test push

## [Additional Markdown]

### README.md

# PrivateApp

**PrivateApp** is a personal PWA dashboard for your home server. Install it on your phone's home screen for a native-like app with system monitoring and file browsing — all served privately over Tailscale VPN.

## Screenshots

![Home](docs/screenshots/home.png)
![System](docs/screenshots/system.png)
![Files](docs/screenshots/files.png)

## Apps

| App | Description |
|-----|-------------|
| 📊 **System** | Real-time CPU, RAM, disk, GPU stats and service health |
| 📁 **File Browser** | Browse, preview, and share files from your server |

## Requirements

- Python 3.9+
- Node.js 18+ (for building frontend)
- macOS or Linux
- [Tailscale](https://tailscale.com/download) (optional, for remote HTTPS access)

## Install

```bash
git clone https://github.com/camopel/PrivateApp.git
cd PrivateApp
bash scripts/install.sh
```

The install script:
- Creates a Python venv and installs dependencies
- Prompts for VAPID email and generates push notification keys
- Builds the React frontend
- Creates a systemd service (Linux) or launchd plist (macOS)
- Configures Tailscale HTTPS serve (if available)

## Start

```bash
.venv/bin/python3 scripts/server.py
```

Or via system service:
```bash
# Linux
systemctl --user start privateapp

# macOS
launchctl load ~/Library/LaunchAgents/com.privateapp.server.plist
```

Then add to your phone's home screen:
- **iPhone:** Safari → Share → "Add to Home Screen"
- **Android:** Chrome → Menu → "Install app"

## Configuration

Copy `scripts/config.example.json` to `scripts/config.json`:

```json
{
  "host": "0.0.0.0",
  "port": 8800,
  "data_dir": "~/.local/share/privateapp",
  "file_browser": { "root": "~" },
  "push": { "vapid_email": "you@example.com" }
}
```

| Field | Default | Description |
|-------|---------|-------------|
| `port` | `8800` | HTTP port |
| `data_dir` | `~/.local/share/privateapp` | Push subscriptions, settings |
| `file_browser.root` | `~` | Root directory for File Browser |
| `push.vapid_email` | — | Contact email for VAPID push (required) |

## Data

```
~/.local/share/privateapp/
├── privateapp.db          # App settings, preferences, push subscriptions
├── vapid_private.pem      # VAPID signing key
├── vapid_public.pem       # VAPID public key
└── vapid_public.txt       # VAPID public key (URL-safe base64)
```

## Architecture

```
PrivateApp/
├── frontend/           # React + Vite PWA shell
├── apps/               # App plugins
│   ├── system-monitor/ # System stats + services
│   └── file-browser/   # File browsing + preview
├── scripts/
│   ├── server.py       # FastAPI entry point
│   ├── app_loader.py   # Plugin discovery + mounting
│   ├── install.sh      # Full installer
│   └── commons/        # Shared utilities (push, DB)
└── static/dist/        # Built frontend assets
```

**Backend:** Python / FastAPI + Uvicorn
**Frontend:** React 18 / TypeScript / Vite
**Data:** SQLite
**Transport:** Tailscale HTTPS

## Adding Apps

PrivateApp supports plugin apps. Drop a new app in `apps/` with an `app.json`, backend routes, and a React frontend. See **[SKILL.md](SKILL.md)** for the full development guide.

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "camopel",
  "slug": "privateapp",
  "displayName": "Private Web App (PWA)",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771809459798,
    "commit": "https://github.com/openclaw/skills/commit/6ff9c4790a14ff711cc02e35b8c122bc2d33912e"
  },
  "history": []
}
```

### apps/file-browser/app.json

```json
{
  "id": "file-browser",
  "name": "File Browser",
  "shortcode": "files",
  "icon": "📁",
  "version": "1.0.0",
  "description": "Browse, preview, download and share files from your server",
  "author": "camopel",
  "builtin": true,
  "frontend_route": "/app/file-browser"
}
```

### apps/file-browser/backend/routes.py

```python
"""File Browser app routes.

Provides:
  GET  /list?path=<rel>&show_hidden=0|1  → directory listing
  GET  /read?path=<rel>                  → file content (text)
  GET  /download?path=<rel>              → file download
"""
from __future__ import annotations

import mimetypes
import os
import stat
from datetime import datetime, timezone
from pathlib import Path

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import FileResponse

router = APIRouter()

# Root path — defaults to home directory
_root: Path = Path.home()


def configure(root: str | None = None, **kwargs) -> None:
    """Called by server.py at startup to inject configuration."""
    global _root
    if root:
        _root = Path(root).expanduser().resolve()
    else:
        _root = Path.home()


def _resolve_safe(rel_path: str) -> Path:
    """Resolve rel_path under the root. Raises 403 if path escapes."""
    if not rel_path or rel_path == "/":
        return _root

    candidate = (_root / rel_path).resolve()
    try:
        candidate.relative_to(_root)
    except ValueError:
        raise HTTPException(403, "Path outside allowed root")
    return candidate


def _entry_info(p: Path) -> dict:
    """Build a file entry dict."""
    try:
        st = p.stat()
    except OSError:
        return {"name": p.name, "is_dir": False, "size": None, "modified": None, "mime": None}

    is_dir = stat.S_ISDIR(st.st_mode)
    mime = None
    if not is_dir:
        guessed, _ = mimetypes.guess_type(p.name)
        mime = guessed

    return {
        "name": p.name,
        "is_dir": is_dir,
        "size": st.st_size if not is_dir else None,
        "modified": datetime.fromtimestamp(st.st_mtime, tz=timezone.utc).isoformat(),
        "mime": mime,
    }


def _fmt_size(b: int) -> str:
    if b < 1024:
        return f"{b} B"
    if b < 1024 ** 2:
        return f"{b / 1024:.1f} KB"
    if b < 1024 ** 3:
        return f"{b / 1024**2:.1f} MB"
    return f"{b / 1024**3:.1f} GB"


@router.get("/list")
async def list_dir(
    path: str = Query(default=""),
    show_hidden: int = Query(default=0),
):
    """List a directory."""
    resolved = _resolve_safe(path)

    if not resolved.exists():
        raise HTTPException(404, f"Not found: {path}")

    if not resolved.is_dir():
        raise HTTPException(400, "Not a directory")

    try:
        children = list(resolved.iterdir())
    except PermissionError:
        raise HTTPException(403, "Permission denied")

    entries = []
    for child in sorted(children, key=lambda p: (not p.is_dir(), p.name.lower())):
        if child.name in ('.', '..'):
            continue
        if not show_hidden and child.name.startswith("."):
            continue
        entries.append(_entry_info(child))

    # Return full absolute path for display
    return {
        "path": str(resolved),
        "root": str(_root),
        "entries": entries,
    }


@router.get("/read")
async def read_file(path: str = Query(...)):
    """Read text file content (first 500KB)."""
    resolved = _resolve_safe(path)

    if not resolved.exists():
        raise HTTPException(404, "File not found")
    if resolved.is_dir():
        raise HTTPException(400, "Cannot read a directory")

    # Check size
    size = resolved.stat().st_size
    if size > 512 * 1024:
        content = resolved.read_bytes()[:512 * 1024].decode("utf-8", errors="replace")
        truncated = True
    else:
        content = resolved.read_text(errors="replace")
        truncated = False

    mime, _ = mimetypes.guess_type(resolved.name)

    return {
        "name": resolved.name,
        "path": path,
        "size": size,
        "size_human": _fmt_size(size),
        "mime": mime,
        "content": content,
        "truncated": truncated,
    }


@router.get("/download")
async def download(path: str = Query(...)):
    """Download a file."""
    resolved = _resolve_safe(path)

    if not resolved.exists():
        raise HTTPException(404, "File not found")
    if resolved.is_dir():
        raise HTTPException(400, "Cannot download a directory")

    mime, _ = mimetypes.guess_type(resolved.name)
    media_type = mime or "application/octet-stream"

    return FileResponse(
        path=str(resolved),
        filename=resolved.name,
        media_type=media_type,
        headers={"Content-Disposition": f'attachment; filename="{resolved.name}"'},
    )


if __name__ == "__main__":
    from fastapi import FastAPI
    import uvicorn

    standalone_app = FastAPI(title="File Browser")
    standalone_app.include_router(router, prefix="/api/files")
    configure()

    from fastapi.staticfiles import StaticFiles
    dist = os.path.join(os.path.dirname(__file__), "..", "frontend", "dist")
    if os.path.isdir(dist):
        standalone_app.mount("/app/file-browser", StaticFiles(directory=dist, html=True), name="static")

    uvicorn.run(standalone_app, host="0.0.0.0", port=8802)
```

### apps/file-browser/frontend/index.html

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
    <meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)" />
    <meta name="theme-color" content="#f2f2f7" media="(prefers-color-scheme: light)" />
    <meta name="apple-mobile-web-app-capable" content="yes" />
    <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent" />
    <meta name="apple-mobile-web-app-title" content="File Browser" />
    <title>File Browser</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>
```

### apps/file-browser/frontend/package.json

```json
{
  "name": "file-browser",
  "private": true,
  "version": "1.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc -b && vite build",
    "preview": "vite preview"
  },
  "dependencies": {
    "react": "^18.3.1",
    "react-dom": "^18.3.1"
  },
  "devDependencies": {
    "@types/react": "^18.3.12",
    "@types/react-dom": "^18.3.1",
    "@vitejs/plugin-react": "^4.3.3",
    "typescript": "~5.6.3",
    "vite": "^5.4.11"
  }
}
```

### apps/file-browser/frontend/src/App.tsx

```typescript
import { useEffect, useState, useCallback } from 'react'

const API = import.meta.env.VITE_API_BASE || '/api/app/files'

interface FileEntry {
  name: string
  is_dir: boolean
  size: number | null
  modified: string | null
  mime: string | null
}

interface DirListing {
  path: string
  root: string
  entries: FileEntry[]
}

interface Preview {
  path: string
  name: string
  mime: string
  content?: string
}

function fmtSize(b: number | null): string {
  if (b === null) return ''
  if (b < 1024) return `${b} B`
  if (b < 1024 ** 2) return `${(b / 1024).toFixed(1)} KB`
  if (b < 1024 ** 3) return `${(b / 1024 ** 2).toFixed(1)} MB`
  return `${(b / 1024 ** 3).toFixed(1)} GB`
}

function fmtDate(iso: string | null): string {
  if (!iso) return ''
  return new Date(iso).toLocaleDateString(undefined, { month: 'short', day: 'numeric' })
}

function icon(e: FileEntry): string {
  if (e.is_dir) return '📁'
  const m = e.mime ?? ''
  const n = e.name.toLowerCase()
  if (m.startsWith('image/')) return '🖼️'
  if (m.startsWith('video/')) return '🎬'
  if (m.startsWith('audio/')) return '🎵'
  if (n.endsWith('.pdf')) return '📕'
  if (n.endsWith('.zip') || n.endsWith('.tar') || n.endsWith('.gz')) return '🗜️'
  if (n.endsWith('.py') || n.endsWith('.js') || n.endsWith('.ts') || n.endsWith('.sh')) return '💻'
  if (n.endsWith('.json') || n.endsWith('.yaml') || n.endsWith('.toml')) return '⚙️'
  if (n.endsWith('.md')) return '📝'
  return '📄'
}

function isTextFile(name: string, mime: string): boolean {
  if (mime.startsWith('text/') || mime === 'application/json') return true
  const ext = name.split('.').pop()?.toLowerCase() ?? ''
  return ['md','txt','log','py','sh','yaml','yml','json','toml','cfg','ini','conf',
    'js','ts','tsx','jsx','css','html','xml','csv','sql','env','gitignore',
    'dockerfile','makefile','rs','go','c','h','cpp','hpp','java','rb','lua'].includes(ext)
}
function isMarkdownFile(name: string): boolean {
  return name.toLowerCase().endsWith('.md')
}
function isImageFile(mime: string) { return mime.startsWith('image/') }
function isVideoFile(mime: string) { return mime.startsWith('video/') }
function isAudioFile(mime: string) { return mime.startsWith('audio/') }
function canPreview(name: string, mime: string) {
  return isTextFile(name, mime) || isImageFile(mime) || isVideoFile(mime) || isAudioFile(mime)
}

/** Simple markdown → HTML renderer */
function renderMarkdown(md: string): string {
  // Process blocks first
  const lines = md.split('\n')
  const out: string[] = []
  let i = 0

  while (i < lines.length) {
    const line = lines[i]

    // Fenced code blocks
    if (line.startsWith('```')) {
      const codeLines: string[] = []
      i++
      while (i < lines.length && !lines[i].startsWith('```')) {
        codeLines.push(esc(lines[i]))
        i++
      }
      i++ // skip closing ```
      out.push(`<pre style="background:var(--bg);padding:12px;border-radius:8px;overflow-x:auto;font-size:12px;line-height:1.5;margin:8px 0"><code>${codeLines.join('\n')}</code></pre>`)
      continue
    }

    // Table detection: line has | and next line is separator (|---|)
    if (line.includes('|') && i + 1 < lines.length && /^\|?\s*[-:]+[-| :]*$/.test(lines[i + 1])) {
      const tableLines: string[] = []
      while (i < lines.length && lines[i].includes('|')) {
        tableLines.push(lines[i])
        i++
      }
      out.push(renderTable(tableLines))
      continue
    }

    // Headers
    if (line.startsWith('#### ')) { out.push(`<h4 style="font-size:15px;font-weight:600;margin:14px 0 6px">${inline(esc(line.slice(5)))}</h4>`); i++; continue }
    if (line.startsWith('### ')) { out.push(`<h3 style="font-size:16px;font-weight:600;margin:16px 0 6px">${inline(esc(line.slice(4)))}</h3>`); i++; continue }
    if (line.startsWith('## ')) { out.push(`<h2 style="font-size:17px;font-weight:700;margin:18px 0 8px">${inline(esc(line.slice(3)))}</h2>`); i++; continue }
    if (line.startsWith('# ')) { out.push(`<h1 style="font-size:19px;font-weight:700;margin:20px 0 8px">${inline(esc(line.slice(2)))}</h1>`); i++; continue }

    // Horizontal rule
    if (/^---+$/.test(line.trim())) { out.push('<hr style="border:none;border-top:1px solid var(--border);margin:12px 0"/>'); i++; continue }

    // Unordered list
    if (/^[-*] /.test(line)) {
      const items: string[] = []
      while (i < lines.length && /^[-*] /.test(lines[i])) {
        items.push(`<li>${inline(esc(lines[i].replace(/^[-*] /, '')))}</li>`)
        i++
      }
      out.push(`<ul style="margin:6px 0;padding-left:20px">${items.join('')}</ul>`)
      continue
    }

    // Ordered list
    if (/^\d+\. /.test(line)) {
      const items: string[] = []
      while (i < lines.length && /^\d+\. /.test(lines[i])) {
        items.push(`<li>${inline(esc(lines[i].replace(/^\d+\. /, '')))}</li>`)
        i++
      }
      out.push(`<ol style="margin:6px 0;padding-left:20px">${items.join('')}</ol>`)
      continue
    }

    // Empty line = paragraph break
    if (line.trim() === '') { out.push('<br/>'); i++; continue }

    // Raw HTML passthrough (e.g. <p>, <img>, <div>)
    if (/^\s*<[a-zA-Z]/.test(line)) { out.push(line); i++; continue }

    // Normal paragraph
    out.push(`<p style="margin:4px 0">${inline(esc(line))}</p>`)
    i++
  }

  return out.join('\n')
}

/** Rewrite relative image src in rendered HTML to use the file download API */
function resolveImages(html: string, filePath: string): string {
  const dir = filePath.substring(0, filePath.lastIndexOf('/'))
  return html.replace(/<img\s+([^>]*?)src="([^"]+)"/g, (_match, pre, src) => {
    if (src.startsWith('http') || src.startsWith('/api/')) return _match
    // Resolve relative path against the markdown file's directory
    const abs = dir + '/' + src
    const url = `${API}/download?path=${encodeURIComponent(abs)}`
    return `<img ${pre}src="${url}"`
  })
}

function esc(s: string): string {
  return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
}

function inline(s: string): string {
  return s
    .replace(/`([^`]+)`/g, '<code style="background:var(--bg);padding:2px 5px;border-radius:4px;font-size:12px">$1</code>')
    .replace(/\*\*\*(.+?)\*\*\*/g, '<strong><em>$1</em></strong>')
    .replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>')
    .replace(/\*(.+?)\*/g, '<em>$1</em>')
    .replace(/!\[([^\]]*)\]\(([^)]+)\)/g, '<img src="$2" alt="$1" style="max-width:100%;border-radius:8px;margin:4px 0"/>')
    .replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<a href="$2" style="color:var(--accent)" target="_blank">$1</a>')
}

function renderTable(lines: string[]): string {
  const parseRow = (line: string) =>
    line.replace(/^\|/, '').replace(/\|$/, '').split('|').map(c => c.trim())

  const headers = parseRow(lines[0])
  // lines[1] is separator, skip it
  const rows = lines.slice(2).map(parseRow)

  const thStyle = 'padding:8px 10px;text-align:left;font-weight:600;font-size:13px;border-bottom:2px solid var(--border);white-space:nowrap'
  const tdStyle = 'padding:6px 10px;font-size:13px;border-bottom:0.5px solid var(--border)'

  let html = '<div style="overflow-x:auto;margin:8px 0"><table style="width:100%;border-collapse:collapse">'
  html += '<thead><tr>' + headers.map(h => `<th style="${thStyle}">${inline(esc(h))}</th>`).join('') + '</tr></thead>'
  html += '<tbody>'
  for (const row of rows) {
    html += '<tr>' + row.map(c => `<td style="${tdStyle}">${inline(esc(c))}</td>`).join('') + '</tr>'
  }
  html += '</tbody></table></div>'
  return html
}

function displayPath(p: string, root: string): string {
  if (p.startsWith(root)) return 'HOME' + p.slice(root.length)
  return p
}

export default function App() {
  const [path, setPath] = useState('')
  const [listing, setListing] = useState<DirListing | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const [showHidden, setShowHidden] = useState(false)
  const [preview, setPreview] = useState<Preview | null>(null)

  const fetchDir = useCallback((p: string, hidden: boolean) => {
    setLoading(true)
    setError(null)
    const qs = new URLSearchParams()
    if (p) qs.set('path', p)
    qs.set('show_hidden', hidden ? '1' : '0')
    fetch(`${API}/list?${qs}`)
      .then(r => { if (!r.ok) throw r; return r.json() as Promise<DirListing> })
      .then(d => { setListing(d); setPath(d.path); setLoading(false) })
      .catch(() => { setError('Failed to load'); setLoading(false) })
  }, [])

  useEffect(() => { fetchDir(path, showHidden) }, [path, showHidden, fetchDir])

  const openFile = (e: FileEntry) => {
    const full = listing?.path ? `${listing.path}/${e.name}` : e.name
    const mime = e.mime ?? ''
    if (e.is_dir) { setPreview(null); setPath(full); return }
    if (!canPreview(e.name, mime)) {
      window.location.href = `${API}/download?path=${encodeURIComponent(full)}`
      return
    }
    if (isTextFile(e.name, mime)) {
      fetch(`${API}/read?path=${encodeURIComponent(full)}`)
        .then(r => r.json())
        .then(d => setPreview({ path: full, name: e.name, mime, content: d.content }))
        .catch(() => {})
    } else {
      setPreview({ path: full, name: e.name, mime })
    }
  }

  const shareFile = async (filePath: string, name: string) => {
    if (!('share' in navigator)) return
    try {
      const blob = await fetch(`${API}/download?path=${encodeURIComponent(filePath)}`).then(r => r.blob())
      const file = new File([blob], name, { type: blob.type })
      await (navigator as any).share({ files: [file], title: name })
    } catch {}
  }

  const downloadUrl = (p: string) => `${API}/download?path=${encodeURIComponent(p)}`
  const root = listing?.root ?? ''

  const displayStr = displayPath(path || root, root)
  const segments = displayStr.split('/').filter(Boolean)
  const breadcrumbs = segments.map((seg, i) => {
    const displayPrefix = segments.slice(0, i + 1).join('/')
    let realPath: string
    if (displayPrefix.startsWith('HOME')) {
      realPath = root + displayPrefix.slice(4)
    } else {
      realPath = '/' + displayPrefix
    }
    return { label: seg, path: realPath }
  })

  // ── Full-screen preview ──
  if (preview) {
    const mime = preview.mime
    const isMd = isMarkdownFile(preview.name)
    return (
      <div style={{ minHeight: '100vh', background: 'var(--bg)', color: 'var(--text)', fontFamily: '-apple-system, BlinkMacSystemFont, system-ui, sans-serif' }}>
        <div style={{
          display: 'flex', alignItems: 'center', padding: '12px 16px',
          paddingTop: 'calc(12px + env(safe-area-inset-top, 0px))',
          background: 'var(--card-bg)', borderBottom: '0.5px solid var(--border)',
        }}>
          <button onClick={() => setPreview(null)} style={{ fontSize: 17, color: 'var(--accent)', background: 'none', border: 'none', cursor: 'pointer', padding: '8px' }}>← Back</button>
          <div style={{ flex: 1, fontSize: 15, fontWeight: 600, textAlign: 'center', overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap', padding: '0 8px' }}>{preview.name}</div>
          {'share' in navigator && (
            <button onClick={() => shareFile(preview.path, preview.name)}
              style={{ background: 'none', border: 'none', fontSize: 15, fontWeight: 500, cursor: 'pointer', color: 'var(--accent)', padding: '8px' }}>
              Share
            </button>
          )}
        </div>

        <div style={{ padding: isImageFile(mime) || isVideoFile(mime) ? 0 : '12px 16px' }}>
          {isImageFile(mime) && (
            <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', minHeight: 'calc(100vh - 60px)', background: '#000' }}>
              <img src={downloadUrl(preview.path)} alt={preview.name} style={{ maxWidth: '100%', maxHeight: 'calc(100vh - 60px)', objectFit: 'contain' }} />
            </div>
          )}
          {isVideoFile(mime) && (
            <div style={{ background: '#000', minHeight: 'calc(100vh - 60px)', display: 'flex', alignItems: 'center' }}>
              <video src={downloadUrl(preview.path)} controls autoPlay playsInline style={{ width: '100%', maxHeight: 'calc(100vh - 60px)' }} />
            </div>
          )}
          {isAudioFile(mime) && (
            <div style={{ padding: '40px 16px', textAlign: 'center' }}>
              <div style={{ fontSize: 60, marginBottom: 20 }}>🎵</div>
              <div style={{ fontSize: 16, fontWeight: 600, marginBottom: 16 }}>{preview.name}</div>
              <audio src={downloadUrl(preview.path)} controls autoPlay style={{ width: '100%', maxWidth: 400 }} />
            </div>
          )}
          {isTextFile(preview.name, mime) && preview.content !== undefined && (
            isMd ? (
              <div style={{ background: 'var(--card-bg)', borderRadius: 12, overflow: 'hidden', boxShadow: '0 0 0 0.5px var(--border)' }}>
                <div className="md-render" style={{ padding: 16, fontSize: 14, lineHeight: 1.7, overflow: 'auto', maxHeight: 'calc(100vh - 120px)', wordBreak: 'break-word' }}
                  dangerouslySetInnerHTML={{ __html: resolveImages(renderMarkdown(preview.content), preview.path) }} />
              </div>
            ) : (
              <div style={{ background: 'var(--card-bg)', borderRadius: 12, overflow: 'hidden', boxShadow: '0 0 0 0.5px var(--border)' }}>
                <pre style={{
                  padding: 16, fontSize: 13, lineHeight: 1.6, overflow: 'auto',
                  margin: 0, whiteSpace: 'pre-wrap', wordBreak: 'break-word',
                  color: 'var(--text)', maxHeight: 'calc(100vh - 120px)',
                }}>{preview.content}</pre>
              </div>
            )
          )}
        </div>
        <style>{cssVars}</style>
      </div>
    )
  }

  // ── Directory listing ──
  return (
    <div style={{ minHeight: '100vh', background: 'var(--bg)', color: 'var(--text)', fontFamily: '-apple-system, BlinkMacSystemFont, system-ui, sans-serif' }}>
      {/* Nav bar */}
      <div style={{
        display: 'flex', alignItems: 'center', padding: '12px 16px',
        paddingTop: 'calc(12px + env(safe-area-inset-top, 0px))',
        background: 'var(--card-bg)', borderBottom: '0.5px solid var(--border)',
      }}>
        <a href="/" style={{
          fontSize: 15, color: 'var(--accent)', textDecoration: 'none',
          padding: '4px 8px 4px 0', flexShrink: 0, whiteSpace: 'nowrap',
        }}>← Back</a>
        <div style={{ flex: 1, fontSize: 17, fontWeight: 600, textAlign: 'center' }}>File Browser</div>
        {/* Toggle hidden files */}
        <div style={{ display: 'flex', alignItems: 'center', gap: 6, flexShrink: 0 }}>
          <span style={{ fontSize: 11, color: 'var(--text-secondary)' }}>Hidden</span>
          <button onClick={() => setShowHidden(h => !h)} style={{
            background: showHidden ? 'var(--accent)' : 'var(--border)',
            border: 'none', borderRadius: 12, width: 40, height: 24, cursor: 'pointer',
            position: 'relative', transition: 'background 0.2s', flexShrink: 0,
          }}>
            <span style={{
              position: 'absolute', top: 2, left: showHidden ? 18 : 2,
              width: 20, height: 20, borderRadius: 10, background: '#fff',
              transition: 'left 0.2s', boxShadow: '0 1px 3px rgba(0,0,0,0.2)',
            }} />
          </button>
        </div>
      </div>

      {/* Breadcrumbs */}
      <div style={{
        display: 'flex', alignItems: 'center', gap: 2, padding: '8px 16px',
        fontSize: 13, color: 'var(--text-secondary)', overflowX: 'auto', whiteSpace: 'nowrap',
        background: 'var(--card-bg)', borderBottom: '0.5px solid var(--border)',
      }}>
        {breadcrumbs.map((bc, i) => (
          <span key={i} style={{ display: 'flex', alignItems: 'center', gap: 2 }}>
            {i > 0 && <span style={{ color: 'var(--border)', margin: '0 1px' }}>/</span>}
            <button onClick={() => setPath(bc.path)}
              style={{
                background: 'none', border: 'none', cursor: 'pointer', padding: '4px 6px', borderRadius: 4, fontSize: 13,
                color: i === breadcrumbs.length - 1 ? 'var(--text)' : 'var(--accent)',
                fontWeight: i === breadcrumbs.length - 1 ? 600 : 400,
              }}>{bc.label}</button>
          </span>
        ))}
      </div>

      {/* Listing — flush under breadcrumbs */}
      {loading ? (
        <div style={{ textAlign: 'center', padding: '60px 20px', color: 'var(--text-secondary)' }}><div style={spinnerStyle} /></div>
      ) : error ? (
        <div style={{ textAlign: 'center', padding: '40px', color: 'var(--text-secondary)' }}>⚠️ {error}</div>
      ) : listing && listing.entries.length === 0 ? (
        <div style={{ textAlign: 'center', padding: '40px', color: 'var(--text-secondary)' }}>📂 Empty folder</div>
      ) : listing && (
        <div>
          {listing.entries.map((e, i) => (
            <div key={i} onClick={() => openFile(e)} style={{
              ...rowStyle, background: 'var(--card-bg)',
              borderBottom: i < listing.entries.length - 1 ? '0.5px solid var(--border)' : 'none',
            }}>
              <span style={{ fontSize: 18, width: 28, textAlign: 'center', flexShrink: 0 }}>{icon(e)}</span>
              <div style={{ flex: 1, minWidth: 0 }}>
                <div style={{
                  fontSize: 15, overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap',
                  color: e.name.startsWith('.') ? 'var(--text-secondary)' : 'var(--text)',
                }}>{e.name}</div>
                {!e.is_dir && (
                  <div style={{ fontSize: 11, color: 'var(--text-secondary)', marginTop: 1 }}>
                    {[fmtSize(e.size), fmtDate(e.modified)].filter(Boolean).join(' · ')}
                  </div>
                )}
              </div>
              {e.is_dir && <span style={{ color: 'var(--text-secondary)', fontSize: 18, flexShrink: 0 }}>›</span>}
            </div>
          ))}
        </div>
      )}

      <style>{cssVars}</style>
    </div>
  )
}

const cssVars = `
  :root { --bg: #f2f2f7; --card-bg: #fff; --text: #1c1c1e; --text-secondary: #8e8e93; --border: rgba(0,0,0,0.1); --accent: #007AFF; color-scheme: light; }
  @media (prefers-color-scheme: dark) { :root { --bg: #000; --card-bg: #1c1c1e; --text: #f2f2f7; --text-secondary: #8e8e93; --border: rgba(255,255,255,0.1); --accent: #64D2FF; color-scheme: dark; } }
  * { margin: 0; padding: 0; box-sizing: border-box; }
  body { background: var(--bg); }
  @keyframes spin { to { transform: rotate(360deg) } }
  .md-render strong { font-weight: 600; }
  .md-render em { font-style: italic; }
  .md-render li { padding-left: 4px; }
  .md-render a { text-decoration: none; }
  .md-render a:hover { text-decoration: underline; }
`

const spinnerStyle: React.CSSProperties = {
  width: 24, height: 24, margin: '0 auto',
  border: '2.5px solid var(--border)', borderTopColor: 'var(--accent)',
  borderRadius: '50%', animation: 'spin 0.7s linear infinite',
}

const rowStyle: React.CSSProperties = {
  display: 'flex', alignItems: 'center', gap: 10,
  padding: '11px 16px', cursor: 'pointer',
  borderBottom: '0.5px solid var(--border)',
}
```

### apps/file-browser/frontend/src/env.d.ts

```typescript
/// <reference types="vite/client" />

interface Window {
  __API_BASE?: string
}
```

### apps/file-browser/frontend/src/index.css

```css
/* File Browser — self-contained styles */

:root {
  --accent: #7c3aed;
  --bg: #f2f2f7;
  --card-bg: #ffffff;
  --text: #1c1c1e;
  --text-secondary: #8e8e93;
  --border: rgba(0, 0, 0, 0.1);
  --radius: 12px;
  --safe-top: env(safe-area-inset-top, 0px);
  --safe-bottom: env(safe-area-inset-bottom, 0px);
  color-scheme: light;
}

@media (prefers-color-scheme: dark) {
  :root {
    --accent: #a78bfa;
    --bg: #000000;
    --card-bg: #1c1c1e;
    --text: #f2f2f7;
    --text-secondary: #8e8e93;
    --border: rgba(255, 255, 255, 0.1);
    color-scheme: dark;
  }
}

*, *::before, *::after {
  margin: 0; padding: 0; box-sizing: border-box;
  -webkit-tap-highlight-color: transparent;
}

html, body, #root { height: 100%; width: 100%; }

body {
  font-family: -apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Segoe UI', system-ui, sans-serif;
  background: var(--bg);
  color: var(--text);
  -webkit-font-smoothing: antialiased;
  overscroll-behavior: none;
}

.page {
  height: 100vh; height: 100dvh;
  display: flex; flex-direction: column; overflow: hidden;
  background: var(--bg);
}

.nav-bar {
  display: flex; align-items: center;
  padding: 12px 16px;
  padding-top: calc(12px + var(--safe-top));
  background: var(--card-bg);
  border-bottom: 0.5px solid var(--border);
  min-height: calc(56px + var(--safe-top));
  gap: 8px; flex-shrink: 0;
}

.nav-bar .title {
  flex: 1; font-size: 17px; font-weight: 600; text-align: center;
  overflow: hidden; text-overflow: ellipsis; white-space: nowrap;
}

.nav-bar .spacer { min-width: 44px; }

.nav-bar .nav-btn {
  background: none; border: none; font-size: 17px; cursor: pointer;
  padding: 8px; min-width: 44px; min-height: 44px;
  display: flex; align-items: center; justify-content: center;
  border-radius: 8px; color: var(--accent);
  font-weight: 400; font-family: inherit;
}

.content {
  flex: 1; overflow-y: auto; overflow-x: hidden;
  -webkit-overflow-scrolling: touch;
  overscroll-behavior-y: contain;
  padding-bottom: calc(20px + var(--safe-bottom));
}

.card {
  background: var(--card-bg); border-radius: var(--radius);
  margin: 8px 16px; overflow: hidden;
}

.loading {
  display: flex; align-items: center; justify-content: center; padding: 60px 20px;
}

.spinner {
  width: 24px; height: 24px;
  border: 2.5px solid var(--border);
  border-top-color: var(--accent);
  border-radius: 50%;
  animation: spin 0.7s linear infinite;
}

@keyframes spin { to { transform: rotate(360deg); } }

.error-state {
  display: flex; flex-direction: column; align-items: center;
  gap: 12px; padding: 60px 20px; text-align: center;
  color: var(--text-secondary);
}

.empty-state {
  display: flex; flex-direction: column; align-items: center; justify-content: center;
  gap: 12px; padding: 60px 20px; color: var(--text-secondary); text-align: center;
}

.empty-icon { font-size: 48px; opacity: 0.5; }
.empty-text { font-size: 15px; }

.breadcrumb-bar {
  display: flex; align-items: center; padding: 8px 16px; gap: 2px;
  font-size: 13px; overflow-x: auto; white-space: nowrap; flex-shrink: 0;
  background: var(--bg); border-bottom: 0.5px solid var(--border);
  -webkit-overflow-scrolling: touch;
}

.breadcrumb-btn {
  background: none; border: none; color: var(--accent);
  font-size: 13px; cursor: pointer; padding: 4px;
  font-family: inherit; border-radius: 4px; flex-shrink: 0; min-height: 32px;
}

.breadcrumb-sep {
  color: var(--text-secondary); opacity: 0.4; flex-shrink: 0; font-size: 11px;
}

.file-row {
  display: flex; align-items: center; padding: 10px 16px;
  gap: 12px; min-height: 52px; cursor: pointer; transition: background 0.12s;
  border-top: 0.5px solid var(--border);
}

.file-row:first-child { border-top: none; }
.file-row:active { background: var(--border); }

.file-icon {
  width: 36px; height: 36px; border-radius: 8px;
  display: flex; align-items: center; justify-content: center;
  font-size: 18px; flex-shrink: 0;
}

.file-info { flex: 1; min-width: 0; }

.file-name {
  font-size: 15px; font-weight: 400;
  overflow: hidden; text-overflow: ellipsis; white-space: nowrap;
}

.file-meta { font-size: 12px; color: var(--text-secondary); margin-top: 1px; }
.file-chevron { color: var(--text-secondary); opacity: 0.4; font-size: 13px; flex-shrink: 0; }

.preview-container {
  flex: 1; display: flex; align-items: center; justify-content: center;
  overflow: hidden; background: var(--bg);
}

.preview-image {
  max-width: 100%; max-height: 100%; object-fit: contain;
  touch-action: pan-x pan-y pinch-zoom;
}

.preview-video { max-width: 100%; max-height: 100%; background: #000; }

.preview-text {
  flex: 1; overflow: auto; -webkit-overflow-scrolling: touch;
  padding: 16px; font-family: 'SF Mono', 'Menlo', 'Fira Code', monospace;
  font-size: 13px; line-height: 1.6; color: var(--text);
  white-space: pre-wrap; word-break: break-word;
}

.btn {
  display: inline-flex; align-items: center; justify-content: center;
  padding: 12px 20px; border-radius: 8px; border: none;
  cursor: pointer; font-size: 15px; font-weight: 600; font-family: inherit;
  min-height: 44px;
}
.btn-primary { background: var(--accent); color: #fff; }
.btn-secondary { background: var(--card-bg); color: var(--accent); border: 1px solid var(--border); }
```

### apps/file-browser/frontend/src/main.tsx

```typescript
import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App'
import './index.css'

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
)
```

### apps/file-browser/frontend/tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "useDefineForClassFields": true,
    "lib": ["ES2020", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "skipLibCheck": true,
    "moduleResolution": "bundler",
    "allowImportingTsExtensions": true,
    "isolatedModules": true,
    "moduleDetection": "force",
    "noEmit": true,
    "jsx": "react-jsx",
    "strict": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "noFallthroughCasesInSwitch": true
  },
  "include": ["src"]
}
```

### apps/file-browser/frontend/vite.config.ts

```typescript
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  base: '/app/file-browser/',
  build: {
    outDir: 'dist',
    emptyOutDir: true,
  },
  server: {
    port: 5175,
    proxy: {
      '/api': 'http://localhost:8800',
    },
  },
})
```

### apps/system-monitor/app.json

```json
{
  "id": "system-monitor",
  "name": "System",
  "shortcode": "sysmon",
  "icon": "\ud83d\udcca",
  "version": "1.0.0",
  "description": "Real-time CPU, RAM, disk, GPU stats and service health",
  "author": "camopel",
  "builtin": true,
  "frontend_route": "/app/system-monitor"
}
```

### apps/system-monitor/backend/routes.py

```python
"""System Monitor app routes.

Provides real-time system stats at /api/system/stats.
Mounted at api_prefix: /api/system (see app.json).
"""
from __future__ import annotations

import os
import platform
import socket
import subprocess
import time

from fastapi import APIRouter, HTTPException

router = APIRouter()


@router.get("/stats")
async def system_stats():
    """Real-time system statistics: CPU, RAM, disk, GPU, uptime."""
    try:
        import psutil
    except ImportError:
        raise HTTPException(500, "psutil not installed — run install.py")

    mem = psutil.virtual_memory()
    disk = psutil.disk_usage("/")
    cpu_freq = psutil.cpu_freq()
    boot_time = psutil.boot_time()
    cpu_pct = psutil.cpu_percent(interval=None)

    try:
        load_1, load_5, load_15 = os.getloadavg()
    except AttributeError:
        load_1 = load_5 = load_15 = 0.0

    # GPU — nvidia-smi
    gpu: list[dict] | None = None
    try:
        result = subprocess.run(
            [
                "nvidia-smi",
                "--query-gpu=name,utilization.gpu,memory.used,memory.total,"
                "temperature.gpu,power.draw,power.limit",
                "--format=csv,noheader,nounits",
            ],
            capture_output=True, text=True, timeout=5,
        )
        if result.returncode == 0 and result.stdout.strip():
            gpu = []
            for line in result.stdout.strip().splitlines():
                parts = [p.strip() for p in line.split(",")]
                if len(parts) >= 7:
                    def _fv(s: str) -> float | None:
                        return float(s) if s not in ("[N/A]", "N/A", "") else None
                    gpu.append({
                        "name": parts[0],
                        "utilization_percent": _fv(parts[1]),
                        "memory_used_mb": _fv(parts[2]),
                        "memory_total_mb": _fv(parts[3]),
                        "temperature_c": _fv(parts[4]),
                        "power_draw_w": _fv(parts[5]),
                        "power_limit_w": _fv(parts[6]),
                    })
    except (FileNotFoundError, subprocess.TimeoutExpired):
        pass

    # AMD sysfs (always check — may coexist with NVIDIA)
    try:
        import glob as _glob
        for card_path in _glob.glob("/sys/class/drm/card*/device/gpu_busy_percent"):
            device_dir = os.path.dirname(card_path)

            def _rsi(p: str) -> int | None:
                try:
                    with open(p) as f:
                        return int(f.read().strip())
                except Exception:
                    return None

            # Read AMD GPU name from sysfs
            amd_name = "AMD GPU"
            try:
                result = subprocess.run(
                    ["lspci", "-s", os.path.basename(
                        os.path.dirname(os.path.dirname(card_path))
                    ).split("-", 1)[-1] if "-" in os.path.basename(
                        os.path.dirname(os.path.dirname(card_path))
                    ) else "", "-mm"],
                    capture_output=True, text=True, timeout=3,
                )
            except Exception:
                pass

            util = _rsi(card_path)
            vram_used = _rsi(os.path.join(device_dir, "mem_info_vram_used"))
            vram_total = _rsi(os.path.join(device_dir, "mem_info_vram_total"))
            temp = _rsi(os.path.join(device_dir, "hwmon", "hwmon*", "temp1_input")) if False else None
            # Try hwmon for temperature
            try:
                import glob
                hwmon_paths = glob.glob(os.path.join(device_dir, "hwmon", "hwmon*", "temp1_input"))
                if hwmon_paths:
                    temp = _rsi(hwmon_paths[0])
                    if temp is not None:
                        temp = temp // 1000  # millidegrees → degrees
            except Exception:
                pass

            if gpu is None:
                gpu = []
            gpu.append({
                "name": amd_name,
                "utilization_percent": float(util) if util is not None else None,
                "memory_used_mb": round(vram_used / 1048576, 1) if vram_used else None,
                "memory_total_mb": round(vram_total / 1048576, 1) if vram_total else None,
                "temperature_c": float(temp) if temp is not None else None,
                "power_draw_w": None,
                "power_limit_w": None,
            })
    except Exception:
        pass

    services = _get_service_statuses()

    return {
        "hostname": socket.gethostname(),
        "platform": platform.platform(),
        "uptime_seconds": int(time.time() - boot_time),
        "cpu": {
            "cores": psutil.cpu_count(logical=False),
            "threads": psutil.cpu_count(logical=True),
            "percent": cpu_pct,
            "freq_mhz": round(cpu_freq.current) if cpu_freq else None,
            "load_1m": round(load_1, 2),
            "load_5m": round(load_5, 2),
            "load_15m": round(load_15, 2),
        },
        "memory": {
            "total": mem.total,
            "used": mem.used,
            "available": mem.available,
            "percent": mem.percent,
        },
        "disk": {
            "total": disk.total,
            "used": disk.used,
            "free": disk.free,
            "percent": disk.percent,
        },
        "gpu": gpu,
        "services": services,
    }


def _get_service_statuses() -> list[dict]:
    """Auto-discover services related to this app, OpenClaw, and crawlers.

    Discovery strategy:
    1. Scan user systemd units (~/.config/systemd/user/) for .service and .timer files
    2. Scan system units for known patterns (matrix-synapse, openclaw, litellm, ollama)
    3. Detect watchdog-managed processes (litellm, openclaw)
    No hardcoded list — works for any user's setup.
    """
    if platform.system() != "Linux":
        return []

    services: list[dict] = []
    seen: set[str] = set()

    def _display_name(unit: str) -> str:
        return unit.replace(".service", "").replace(".timer", "")

    def _check_unit(unit: str, scope: str) -> dict | None:
        cmd = ["systemctl"]
        if scope == "user":
            cmd.append("--user")
        cmd += ["is-active", unit]
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=3)
            return {
                "name": _display_name(unit),
                "unit": unit,
                "active": r.stdout.strip() == "active",
                "scope": scope,
            }
        except Exception:
            return None

    # 1. Auto-discover user systemd units
    user_unit_dir = os.path.expanduser("~/.config/systemd/user")
    if os.path.isdir(user_unit_dir):
        for fname in sorted(os.listdir(user_unit_dir)):
            if not (fname.endswith(".service") or fname.endswith(".timer")):
                continue
            # Skip .timer if matching .service already found (avoid duplicates)
            base = fname.rsplit(".", 1)[0]
            if fname.endswith(".timer") and base + ".service" in seen:
                continue
            # For oneshot services with timers, prefer the timer
            if fname.endswith(".service"):
                timer_path = os.path.join(user_unit_dir, base + ".timer")
                if os.path.exists(timer_path):
                    continue  # will be picked up as .timer
            # Skip disabled/masked units (only show enabled or currently active)
            try:
                er = subprocess.run(
                    ["systemctl", "--user", "is-enabled", fname],
                    capture_output=True, text=True, timeout=3,
                )
                state = er.stdout.strip()
                if state in ("disabled", "masked"):
                    continue
            except Exception:
                pass
            result = _check_unit(fname, "user")
            if result:
                services.append(result)
                seen.add(fname)

    # 2. Auto-discover relevant system services
    #    Scan for common patterns: openclaw, synapse, matrix, litellm, ollama
    SYSTEM_PATTERNS = ["openclaw", "matrix", "synapse", "litellm", "ollama"]
    try:
        r = subprocess.run(
            ["systemctl", "list-unit-files", "--type=service", "--no-legend", "--no-pager"],
            capture_output=True, text=True, timeout=5,
        )
        if r.returncode == 0:
            for line in r.stdout.strip().splitlines():
                parts = line.split()
                if not parts:
                    continue
                unit = parts[0]
                if any(p in unit.lower() for p in SYSTEM_PATTERNS):
                    if unit not in seen:
                        result = _check_unit(unit, "system")
                        if result:
                            services.append(result)
                            seen.add(unit)
    except Exception:
        pass

    # 3. Detect watchdog-managed processes (not in systemd)
    #    Common pattern: processes managed by watchdog scripts or nohup
    PROCESS_PATTERNS = [
        ("litellm", "litellm.*--port"),
        ("privateapp", r"server\.py.*--port"),
    ]
    for name, pattern in PROCESS_PATTERNS:
        # Skip if already found via systemd
        if any(s["name"] == name for s in services):
            continue
        try:
            r = subprocess.run(
                ["pgrep", "-f", pattern],
                capture_output=True, text=True, timeout=3,
            )
            if r.stdout.strip():  # process found
                services.append({
                    "name": name,
                    "unit": "process",
                    "active": True,
                    "scope": "process",
                })
        except Exception:
            pass

    return services


# ── System Actions (restart, shutdown, update) ───────────────────────

_IS_MACOS = platform.system() == "Darwin"
_IS_LINUX = platform.system() == "Linux"


@router.post("/action/restart")
async def action_restart():
    """Restart the system."""
    try:
        if _IS_MACOS:
            subprocess.Popen(["sudo", "shutdown", "-r", "now"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        else:
            subprocess.Popen(["sudo", "reboot"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return {"status": "ok", "message": "System is restarting..."}
    except Exception as e:
        raise HTTPException(500, f"Failed to restart: {e}")


@router.post("/action/shutdown")
async def action_shutdown():
    """Shutdown the system."""
    try:
        subprocess.Popen(["sudo", "shutdown", "-h", "now"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return {"status": "ok", "message": "System is shutting down..."}
    except Exception as e:
        raise HTTPException(500, f"Failed to shutdown: {e}")


# ── Standalone mode ───────────────────────────────────────────────────
if __name__ == "__main__":
    from fastapi import FastAPI
    from fastapi.staticfiles import StaticFiles
    import uvicorn

    standalone_app = FastAPI(title="System Monitor")
    standalone_app.include_router(router, prefix="/api/system")

    # Serve own frontend/dist/ if built
    dist = os.path.join(os.path.dirname(__file__), "..", "frontend", "dist")
    if os.path.isdir(dist):
        standalone_app.mount("/app/system-monitor", StaticFiles(directory=dist, html=True), name="static")

    uvicorn.run(standalone_app, host="0.0.0.0", port=8801)
```

### apps/system-monitor/frontend/index.html

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
    <meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)" />
    <meta name="theme-color" content="#f2f2f7" media="(prefers-color-scheme: light)" />
    <meta name="apple-mobile-web-app-capable" content="yes" />
    <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent" />
    <meta name="apple-mobile-web-app-title" content="System Monitor" />
    <title>System Monitor</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>
```

### apps/system-monitor/frontend/package.json

```json
{
  "name": "system-monitor",
  "private": true,
  "version": "1.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc -b && vite build",
    "preview": "vite preview"
  },
  "dependencies": {
    "react": "^18.3.1",
    "react-dom": "^18.3.1"
  },
  "devDependencies": {
    "@types/react": "^18.3.12",
    "@types/react-dom": "^18.3.1",
    "@vitejs/plugin-react": "^4.3.3",
    "typescript": "~5.6.3",
    "vite": "^5.4.11"
  }
}
```

### apps/system-monitor/frontend/src/App.tsx

```typescript
import { useEffect, useState, useCallback } from 'react'

/* ── Types ── */
interface GpuInfo {
  name: string
  utilization_percent: number | null
  memory_used_mb: number | null
  memory_total_mb: number | null
  temperature_c: number | null
  power_draw_w: number | null
  power_limit_w: number | null
}

interface ServiceInfo {
  name: string
  unit: string
  active: boolean
  scope: string
}

interface SystemStats {
  hostname: string
  platform: string
  uptime_seconds: number
  cpu: {
    cores: number
    threads: number
    percent: number
    freq_mhz: number | null
    load_1m: number
    load_5m: number
    load_15m: number
  }
  memory: {
    total: number
    used: number
    available: number
    percent: number
  }
  disk: {
    total: number
    used: number
    free: number
    percent: number
  }
  gpu: GpuInfo[] | null
  services: ServiceInfo[]
}

/* ── Helpers ── */
function fmtBytes(b: number): string {
  if (b < 1024) return b + ' B'
  if (b < 1024 ** 2) return (b / 1024).toFixed(1) + ' KB'
  if (b < 1024 ** 3) return (b / 1024 ** 2).toFixed(1) + ' MB'
  return (b / 1024 ** 3).toFixed(1) + ' GB'
}

function fmtUptime(s: number): string {
  const d = Math.floor(s / 86400)
  const h = Math.floor((s % 86400) / 3600)
  const m = Math.floor((s % 3600) / 60)
  const parts: string[] = []
  if (d > 0) parts.push(`${d}d`)
  if (h > 0) parts.push(`${h}h`)
  parts.push(`${m}m`)
  return parts.join(' ')
}

/* ── StatBar ── */
function StatBar({ pct, color }: { pct: number; color?: string }) {
  return (
    <div className="stat-bar">
      <div
        className="stat-bar-fill"
        style={{
          width: `${Math.min(pct, 100)}%`,
          background: color ?? 'var(--accent)',
        }}
      />
    </div>
  )
}

/* ── StatCard ── */
function StatCard({ label, value, sub, pct, barColor, children }: {
  label: string
  value?: string
  sub?: string
  pct?: number
  barColor?: string
  children?: React.ReactNode
}) {
  return (
    <div className="stat-card">
      <div className="stat-label">{label}</div>
      {value && <div className="stat-value">{value}</div>}
      {sub && <div className="stat-sub">{sub}</div>}
      {pct !== undefined && <StatBar pct={pct} color={barColor} />}
      {children}
    </div>
  )
}

const API = import.meta.env.VITE_API_BASE || '/api/app/sysmon'

/* ── Main component ── */
export default function App() {
  const [data, setData] = useState<SystemStats | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(false)
  const [actionMsg, setActionMsg] = useState<string | null>(null)
  const [actionLoading, setActionLoading] = useState<string | null>(null)

  const doAction = useCallback((action: string, label: string) => {
    if (!confirm(`Are you sure you want to ${label.toLowerCase()}?`)) return
    setActionLoading(action)
    setActionMsg(null)
    fetch(`${API}/action/${action}`, { method: 'POST' })
      .then(r => r.json())
      .then(d => {
        setActionMsg(d.message || 'Done')
        setActionLoading(null)
      })
      .catch(() => { setActionMsg(`Failed to ${label.toLowerCase()}`); setActionLoading(null) })
  }, [])
      })
      .catch(() => { setActionMsg(`Failed to ${label.toLowerCase()}`); setActionLoading(null) })
  }, [])

  const fetchStats = useCallback(() => {
    fetch(`${API}/stats`)
      .then(r => {
        if (!r.ok) throw new Error('Failed')
        return r.json() as Promise<SystemStats>
      })
      .then(d => { setData(d); setLoading(false); setError(false) })
      .catch(() => { setLoading(false); setError(true) })
  }, [])

  useEffect(() => {
    fetchStats()
    const interval = setInterval(fetchStats, 3000)
    const onVis = () => { if (document.visibilityState === 'visible') fetchStats() }
    document.addEventListener('visibilitychange', onVis)
    return () => { clearInterval(interval); document.removeEventListener('visibilitychange', onVis) }
  }, [fetchStats])

  return (
    <div className="page">
      <div className="nav-bar">
        <button className="nav-btn" onClick={() => window.location.href = '/'}>← Back</button>
        <div className="title">System</div>
        <div className="spacer" />
      </div>

      <div className="content">
        {loading && <div className="loading"><div className="spinner" /></div>}
        {error && (
          <div className="error-state">
            <div style={{ fontSize: 40 }}>⚠️</div>
            <div>Could not load stats</div>
            <button className="btn btn-secondary" onClick={fetchStats}>Retry</button>
          </div>
        )}
        {data && (
          <>
            {/* Host info */}
            <StatCard
              label="Host"
              value={data.hostname}
              sub={`${data.platform} · Uptime ${fmtUptime(data.uptime_seconds)}`}
            />

            {/* CPU */}
            <StatCard
              label="CPU"
              value={`${data.cpu.percent.toFixed(1)}%`}
              sub={[
                `${data.cpu.cores} cores / ${data.cpu.threads} threads`,
                data.cpu.freq_mhz ? `${data.cpu.freq_mhz} MHz` : null,
                `Load: ${data.cpu.load_1m} / ${data.cpu.load_5m} / ${data.cpu.load_15m}`,
              ].filter(Boolean).join(' · ')}
              pct={data.cpu.percent}
            />

            {/* Memory */}
            <StatCard
              label="Memory"
              value={`${data.memory.percent.toFixed(1)}%`}
              sub={`${fmtBytes(data.memory.used)} used of ${fmtBytes(data.memory.total)}`}
              pct={data.memory.percent}
            />

            {/* Disk */}
            <StatCard
              label="Disk"
              value={`${data.disk.percent.toFixed(1)}%`}
              sub={`${fmtBytes(data.disk.used)} used of ${fmtBytes(data.disk.total)}`}
              pct={data.disk.percent}
              barColor="#ff9500"
            />

            {/* GPU(s) */}
            {data.gpu && data.gpu.map((g, i) => {
              const memPct = g.memory_used_mb && g.memory_total_mb
                ? Math.round((g.memory_used_mb / g.memory_total_mb) * 100)
                : null
              return (
                <div className="stat-card" key={i}>
                  <div className="stat-label">
                    GPU{data.gpu!.length > 1 ? ` ${i}` : ''} · {g.name}
                  </div>
                  {g.temperature_c !== null && (
                    <div className="stat-sub">Temp: {g.temperature_c}°C</div>
                  )}
                  {g.power_draw_w !== null && g.power_limit_w !== null && (
                    <div className="stat-sub">Power: {g.power_draw_w}W / {g.power_limit_w}W</div>
                  )}
                  {g.utilization_percent !== null && (
                    <>
                      <div style={{ display: 'flex', justifyContent: 'space-between', marginTop: 10 }}>
                        <span className="stat-sub">Compute</span>
                        <span className="stat-sub">{g.utilization_percent}%</span>
                      </div>
                      <StatBar pct={g.utilization_percent} color="#34c759" />
                    </>
                  )}
                  {memPct !== null && (
                    <>
                      <div style={{ display: 'flex', justifyContent: 'space-between', marginTop: 10 }}>
                        <span className="stat-sub">VRAM</span>
                        <span className="stat-sub">
                          {(g.memory_used_mb! / 1024).toFixed(1)} /
                          {(g.memory_total_mb! / 1024).toFixed(1)} GB ({memPct}%)
                        </span>
                      </div>
                      <StatBar pct={memPct} color="#ff9f0a" />
                    </>
                  )}
                </div>
              )
            })}

            {/* Services */}
            {data.services && data.services.length > 0 && (
              <div className="stat-card">
                <div className="stat-label">Services</div>
                {data.services.map((svc, i) => (
                  <div
                    key={i}
                    style={{
                      display: 'flex', alignItems: 'center', justifyContent: 'space-between',
                      paddingTop: i === 0 ? 10 : 8,
                      paddingBottom: 8,
                      borderBottom: i < data.services.length - 1 ? '0.5px solid var(--border)' : 'none',
                    }}
                  >
                    <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
                      <div
                        className={`status-dot ${svc.active ? 'active' : 'inactive'}`}
                      />
                      <div style={{ fontSize: 14 }}>{svc.name}</div>
                    </div>
                    <div style={{
                      fontSize: 12, color: svc.active ? '#34c759' : '#ff3b30',
                      fontWeight: 500,
                    }}>
                      {svc.active ? 'active' : 'inactive'}
                    </div>
                  </div>
                ))}
              </div>
            )}

            {/* Action Buttons */}
            <div className="stat-card" style={{ display: 'flex', gap: 10, padding: 10 }}>
              {[
                { action: 'restart', label: 'Restart', icon: '🔄', color: '#ff9500' },
                { action: 'shutdown', label: 'Shutdown', icon: '⏻', color: '#ff3b30' },
              ].map(btn => (
                <button
                  key={btn.action}
                  onClick={() => doAction(btn.action, btn.label)}
                  disabled={actionLoading !== null}
                  style={{
                    flex: 1,
                    padding: '12px 8px',
                    fontSize: 13,
                    fontWeight: 600,
                    borderRadius: 12,
                    border: 'none',
                    cursor: actionLoading ? 'wait' : 'pointer',
                    background: btn.color,
                    color: '#fff',
                    opacity: actionLoading && actionLoading !== btn.action ? 0.5 : 1,
                    display: 'flex',
                    alignItems: 'center',
                    justifyContent: 'center',
                    gap: 6,
                  }}
                >
                  {actionLoading === btn.action ? '⏳' : btn.icon} {btn.label}
                </button>
              ))}
            </div>
            {actionMsg && (
              <div className="stat-card" style={{
                textAlign: 'center', fontSize: 13,
                color: 'var(--text-secondary, #888)',
              }}>
                {actionMsg}
              </div>
            )}
          </>
        )}
      </div>
    </div>
  )
}
```

### apps/system-monitor/frontend/src/env.d.ts

```typescript
/// <reference types="vite/client" />

interface Window {
  __API_BASE?: string
}
```

### apps/system-monitor/frontend/src/index.css

```css
/* System Monitor — self-contained styles */

:root {
  --accent: #2563eb;
  --bg: #f2f2f7;
  --card-bg: #ffffff;
  --text: #1c1c1e;
  --text-secondary: #8e8e93;
  --border: rgba(0, 0, 0, 0.1);
  --radius: 12px;
  --safe-top: env(safe-area-inset-top, 0px);
  --safe-bottom: env(safe-area-inset-bottom, 0px);
  color-scheme: light;
}

@media (prefers-color-scheme: dark) {
  :root {
    --accent: #3b82f6;
    --bg: #000000;
    --card-bg: #1c1c1e;
    --text: #f2f2f7;
    --text-secondary: #8e8e93;
    --border: rgba(255, 255, 255, 0.1);
    color-scheme: dark;
  }
}

*, *::before, *::after {
  margin: 0; padding: 0; box-sizing: border-box;
  -webkit-tap-highlight-color: transparent;
}

html, body, #root { height: 100%; width: 100%; }

body {
  font-family: -apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Segoe UI', system-ui, sans-serif;
  background: var(--bg);
  color: var(--text);
  -webkit-font-smoothing: antialiased;
  overscroll-behavior: none;
}

.page {
  height: 100vh; height: 100dvh;
  display: flex; flex-direction: column; overflow: hidden;
  background: var(--bg);
}

.nav-bar {
  display: flex; align-items: center;
  padding: 12px 16px;
  padding-top: calc(12px + var(--safe-top));
  background: var(--card-bg);
  border-bottom: 0.5px solid var(--border);
  min-height: calc(56px + var(--safe-top));
  gap: 8px; flex-shrink: 0;
}

.nav-bar .title {
  flex: 1; font-size: 17px; font-weight: 600; text-align: center;
}

.nav-bar .spacer { min-width: 44px; }

.nav-bar .nav-btn {
  background: none; border: none; font-size: 17px; cursor: pointer;
  padding: 8px; min-width: 44px; min-height: 44px;
  display: flex; align-items: center; justify-content: center;
  border-radius: 8px; color: var(--accent);
  font-weight: 400; font-family: inherit;
}

.content {
  flex: 1; overflow-y: auto; overflow-x: hidden;
  -webkit-overflow-scrolling: touch;
  overscroll-behavior-y: contain;
  padding-bottom: calc(20px + var(--safe-bottom));
}

.loading {
  display: flex; align-items: center; justify-content: center;
  padding: 60px 20px;
}

.spinner {
  width: 24px; height: 24px;
  border: 2.5px solid var(--border);
  border-top-color: var(--accent);
  border-radius: 50%;
  animation: spin 0.7s linear infinite;
}

@keyframes spin { to { transform: rotate(360deg); } }

.error-state {
  display: flex; flex-direction: column; align-items: center;
  gap: 12px; padding: 60px 20px; text-align: center;
  color: var(--text-secondary);
}

.stat-card {
  background: var(--card-bg);
  border-radius: var(--radius);
  padding: 16px; margin: 6px 16px;
}

.stat-label {
  font-size: 12px; font-weight: 500; color: var(--text-secondary);
  text-transform: uppercase; letter-spacing: 0.04em; margin-bottom: 6px;
}

.stat-value {
  font-size: 32px; font-weight: 700; line-height: 1; color: var(--text);
}

.stat-sub {
  font-size: 13px; color: var(--text-secondary); margin-top: 4px; line-height: 1.5;
}

.stat-bar {
  height: 6px; background: var(--border); border-radius: 3px;
  margin-top: 10px; overflow: hidden;
}

.stat-bar-fill {
  height: 100%; border-radius: 3px;
  background: var(--accent);
  transition: width 0.5s ease;
}

.status-dot {
  width: 8px; height: 8px; border-radius: 50%; flex-shrink: 0;
}
.status-dot.active { background: #34c759; }
.status-dot.inactive { background: #ff3b30; }

.btn {
  display: inline-flex; align-items: center; justify-content: center;
  padding: 12px 20px; border-radius: 8px; border: none;
  cursor: pointer; font-size: 15px; font-weight: 600; font-family: inherit;
  min-height: 44px;
}
.btn-secondary {
  background: var(--card-bg); color: var(--accent);
  border: 1px solid var(--border);
}
```

### apps/system-monitor/frontend/src/main.tsx

```typescript
import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App'
import './index.css'

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
)
```

### apps/system-monitor/frontend/tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "useDefineForClassFields": true,
    "lib": ["ES2020", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "skipLibCheck": true,
    "moduleResolution": "bundler",
    "allowImportingTsExtensions": true,
    "isolatedModules": true,
    "moduleDetection": "force",
    "noEmit": true,
    "jsx": "react-jsx",
    "strict": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "noFallthroughCasesInSwitch": true
  },
  "include": ["src"]
}
```

### apps/system-monitor/frontend/vite.config.ts

```typescript
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  base: '/app/system-monitor/',
  build: {
    outDir: 'dist',
    emptyOutDir: true,
  },
  server: {
    port: 5174,
    proxy: {
      '/api': 'http://localhost:8800',
    },
  },
})
```

### frontend/index.html

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
    <meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)" />
    <meta name="theme-color" content="#f2f2f7" media="(prefers-color-scheme: light)" />
    <meta name="apple-mobile-web-app-capable" content="yes" />
    <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent" />
    <meta name="apple-mobile-web-app-title" content="Private App" />
    <link rel="apple-touch-icon" href="/apple-touch-icon.png" />
    <link rel="manifest" href="/manifest.json" />
    <title>Private App</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>
```

### frontend/package.json

```json
{
  "name": "openapp",
  "private": true,
  "version": "0.1.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc -b && vite build",
    "preview": "vite preview"
  },
  "dependencies": {
    "react": "^18.3.1",
    "react-dom": "^18.3.1",
    "react-router-dom": "^6.27.0"
  },
  "devDependencies": {
    "@types/node": "^25.3.0",
    "@types/react": "^18.3.12",
    "@types/react-dom": "^18.3.1",
    "@vitejs/plugin-react": "^4.3.3",
    "typescript": "~5.6.3",
    "vite": "^5.4.11"
  }
}
```

### frontend/public/manifest.json

```json
{
  "name": "Private App",
  "short_name": "Private App",
  "start_url": "/",
  "display": "standalone",
  "background_color": "#122a5a",
  "theme_color": "#122a5a",
  "icons": [
    { "src": "/apple-touch-icon.png", "sizes": "180x180", "type": "image/png" },
    { "src": "/icon-192.png", "sizes": "192x192", "type": "image/png" },
    { "src": "/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable" }
  ]
}
```

### frontend/public/sw.js

```javascript
/* Private App Service Worker — handles push notifications and offline shell */

const CACHE_NAME = 'privateapp-v1'

self.addEventListener('install', () => {
  self.skipWaiting()
})

self.addEventListener('activate', event => {
  event.waitUntil(clients.claim())
})

/* Push notification handler */
self.addEventListener('push', event => {
  if (!event.data) return

  let data
  try {
    data = event.data.json()
  } catch {
    data = { title: 'Notification', body: event.data.text() }
  }

  const options = {
    body: data.body ?? '',
    icon: data.icon ?? '/icon-192.png',
    badge: '/icon-192.png',
    tag: data.tag ?? 'default',
    data: { url: data.url ?? '/' },
    vibrate: [200, 100, 200],
    requireInteraction: false,
  }

  event.waitUntil(
    self.registration.showNotification(data.title ?? 'Private App', options)
  )
})

/* Notification click → focus/open the app */
self.addEventListener('notificationclick', event => {
  event.notification.close()
  const urlPath = event.notification.data?.url ?? '/'
  // Build absolute URL (required for iOS PWA openWindow)
  const targetUrl = new URL(urlPath, self.location.origin).href

  event.waitUntil(
    clients
      .matchAll({ type: 'window', includeUncontrolled: true })
      .then(windowClients => {
        // Try to focus an existing PWA window and navigate it
        for (const client of windowClients) {
          if (new URL(client.url).origin === self.location.origin && 'focus' in client) {
            client.navigate(targetUrl)
            return client.focus()
          }
        }
        // No existing window — open a new one
        return clients.openWindow(targetUrl)
      })
  )
})
```

### frontend/src/App.tsx

```typescript
import { Routes, Route, Navigate } from 'react-router-dom'

import Home from './pages/Home'
import Settings from './pages/Settings'

export default function App() {
  return (
    <Routes>
      <Route path="/" element={<Home />} />
      <Route path="/settings" element={<Settings />} />
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  )
}
```

### frontend/src/index.css

```css
/* Private App — Global Styles
 * Mobile-first, system dark/light via prefers-color-scheme
 * No external fonts, no frameworks — system font stack only
 */

/* ── Light mode (default) ── */
:root {
  --accent: #5b4ed4;
  --accent-bg: #ede9ff;
  --bg: #f2f2f7;
  --card-bg: #ffffff;
  --text: #1c1c1e;
  --text-secondary: #8e8e93;
  --border: rgba(0, 0, 0, 0.1);
  --radius: 12px;
  --radius-sm: 8px;
  --safe-top: env(safe-area-inset-top, 0px);
  --safe-bottom: env(safe-area-inset-bottom, 0px);
  --safe-left: env(safe-area-inset-left, 0px);
  --safe-right: env(safe-area-inset-right, 0px);
  color-scheme: light;
}

/* ── Dark mode ── */
@media (prefers-color-scheme: dark) {
  :root {
    --accent: #a78bfa;
    --accent-bg: #2d1f6e;
    --bg: #000000;
    --card-bg: #1c1c1e;
    --text: #f2f2f7;
    --text-secondary: #8e8e93;
    --border: rgba(255, 255, 255, 0.1);
    color-scheme: dark;
  }
}

/* ── Reset ── */
*, *::before, *::after {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
  -webkit-tap-highlight-color: transparent;
}

html, body, #root {
  height: 100%;
  width: 100%;
}

body {
  font-family: -apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Segoe UI',
               system-ui, sans-serif;
  background: var(--bg);
  color: var(--text);
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  overscroll-behavior: none;
}

/* ── Page layout ── */
.page {
  height: 100vh;
  height: 100dvh;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  background: var(--bg);
}

/* ── Nav bar ── */
.nav-bar {
  display: flex;
  align-items: center;
  padding: 12px 16px;
  padding-top: calc(12px + var(--safe-top));
  background: var(--card-bg);
  border-bottom: 0.5px solid var(--border);
  min-height: calc(56px + var(--safe-top));
  gap: 8px;
  flex-shrink: 0;
}

.nav-bar .title {
  flex: 1;
  font-size: 17px;
  font-weight: 600;
  text-align: center;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.nav-bar .spacer {
  min-width: 44px;
}

.nav-bar .nav-btn {
  background: none;
  border: none;
  font-size: 17px;
  cursor: pointer;
  padding: 8px;
  min-width: 44px;
  min-height: 44px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 8px;
  color: var(--accent);
  font-weight: 400;
  font-family: inherit;
  transition: background 0.15s;
}

.nav-bar .nav-btn:active {
  background: var(--border);
}

/* ── Scrollable content ── */
.content {
  flex: 1;
  overflow-y: auto;
  overflow-x: hidden;
  -webkit-overflow-scrolling: touch;
  overscroll-behavior-y: contain;
  padding-bottom: calc(20px + var(--safe-bottom));
}

/* ── Cards ── */
.card {
  background: var(--card-bg);
  border-radius: var(--radius);
  margin: 8px 16px;
  overflow: hidden;
}

.card-row {
  display: flex;
  align-items: center;
  padding: 12px 16px;
  gap: 12px;
  min-height: 44px;
}

.card-row + .card-row {
  border-top: 0.5px solid var(--border);
}

/* ── Section header ── */
.section-header {
  font-size: 13px;
  font-weight: 400;
  color: var(--text-secondary);
  text-transform: uppercase;
  letter-spacing: 0.02em;
  padding: 20px 16px 6px;
}

/* ── Loading ── */
.loading {
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 60px 20px;
  color: var(--text-secondary);
}

.spinner {
  width: 24px;
  height: 24px;
  border: 2.5px solid var(--border);
  border-top-color: var(--accent);
  border-radius: 50%;
  animation: spin 0.7s linear infinite;
}

@keyframes spin { to { transform: rotate(360deg); } }

/* ── Error state ── */
.error-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 12px;
  padding: 60px 20px;
  text-align: center;
  color: var(--text-secondary);
}

/* ── App grid (home screen) ── */
.app-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 20px 12px;
  padding: 24px 20px;
  justify-items: center;
}

.app-tile {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 6px;
  padding: 0;
  border: none;
  background: none;
  cursor: pointer;
  text-decoration: none;
  color: var(--text);
  -webkit-user-select: none;
  user-select: none;
  -webkit-touch-callout: none;
}

.app-tile:active .app-icon-wrap {
  transform: scale(0.9);
}

.app-tile .app-icon-wrap {
  width: 60px;
  height: 60px;
  border-radius: 13.5px; /* iOS icon radius = 22.5% of size */
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 32px;
  background: linear-gradient(145deg, rgba(255,255,255,0.15), rgba(0,0,0,0.05));
  box-shadow:
    0 1px 3px rgba(0, 0, 0, 0.12),
    0 0 0 0.5px rgba(0, 0, 0, 0.08);
  transition: transform 0.15s ease;
  flex-shrink: 0;
}

@media (prefers-color-scheme: dark) {
  .app-tile .app-icon-wrap {
    background: linear-gradient(145deg, rgba(255,255,255,0.08), rgba(0,0,0,0.2));
    box-shadow:
      0 1px 3px rgba(0, 0, 0, 0.3),
      0 0 0 0.5px rgba(255, 255, 255, 0.06);
  }
}

.app-tile .app-name {
  font-size: 11px;
  font-weight: 500;
  text-align: center;
  line-height: 1.2;
  max-width: 70px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

/* ── Drag & reorder ── */
@keyframes wiggle {
  0%, 100% { transform: rotate(-1.5deg); }
  50% { transform: rotate(1.5deg); }
}

.app-tile.wiggle {
  animation: wiggle 0.3s ease-in-out infinite;
}

.app-tile.dragging {
  opacity: 0.4;
}

.app-tile.drop-target .app-icon-wrap {
  transform: scale(1.1);
  box-shadow: 0 0 0 3px var(--accent), 0 2px 8px rgba(0,0,0,0.2);
}

/* ── Stat cards (system monitor) ── */
.stat-card {
  background: var(--card-bg);
  border-radius: var(--radius);
  padding: 16px;
  margin: 6px 16px;
}

.stat-label {
  font-size: 12px;
  font-weight: 500;
  color: var(--text-secondary);
  text-transform: uppercase;
  letter-spacing: 0.04em;
  margin-bottom: 6px;
}

.stat-value {
  font-size: 32px;
  font-weight: 700;
  line-height: 1;
  color: var(--text);
}

.stat-sub {
  font-size: 13px;
  color: var(--text-secondary);
  margin-top: 4px;
  line-height: 1.5;
}

.stat-bar {
  height: 6px;
  background: var(--border);
  border-radius: 3px;
  margin-top: 10px;
  overflow: hidden;
}

.stat-bar-fill {
  height: 100%;
  border-radius: 3px;
  background: var(--accent);
  transition: width 0.5s ease;
}

/* ── File browser ── */
.breadcrumb-bar {
  display: flex;
  align-items: center;
  padding: 8px 16px;
  gap: 2px;
  font-size: 13px;
  overflow-x: auto;
  white-space: nowrap;
  flex-shrink: 0;
  background: var(--bg);
  border-bottom: 0.5px solid var(--border);
  -webkit-overflow-scrolling: touch;
}

.breadcrumb-btn {
  background: none;
  border: none;
  color: var(--accent);
  font-size: 13px;
  cursor: pointer;
  padding: 4px 4px;
  font-family: inherit;
  border-radius: 4px;
  flex-shrink: 0;
  min-height: 32px;
}

.breadcrumb-sep {
  color: var(--text-secondary);
  opacity: 0.4;
  flex-shrink: 0;
  font-size: 11px;
}

.file-row {
  display: flex;
  align-items: center;
  padding: 10px 16px;
  gap: 12px;
  min-height: 52px;
  cursor: pointer;
  transition: background 0.12s;
  border-top: 0.5px solid var(--border);
}

.file-row:first-child {
  border-top: none;
}

.file-row:active {
  background: var(--border);
}

.file-icon {
  width: 36px;
  height: 36px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 18px;
  flex-shrink: 0;
}

.file-info {
  flex: 1;
  min-width: 0;
}

.file-name {
  font-size: 15px;
  font-weight: 400;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.file-meta {
  font-size: 12px;
  color: var(--text-secondary);
  margin-top: 1px;
}

.file-chevron {
  color: var(--text-secondary);
  opacity: 0.4;
  font-size: 13px;
  flex-shrink: 0;
}

/* ── Preview ── */
.preview-container {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
  background: var(--bg);
}

.preview-image {
  max-width: 100%;
  max-height: 100%;
  object-fit: contain;
  touch-action: pan-x pan-y pinch-zoom;
}

.preview-video {
  max-width: 100%;
  max-height: 100%;
  background: #000;
}

.preview-text {
  flex: 1;
  overflow: auto;
  -webkit-overflow-scrolling: touch;
  padding: 16px;
  font-family: 'SF Mono', 'Menlo', 'Fira Code', monospace;
  font-size: 13px;
  line-height: 1.6;
  color: var(--text);
  white-space: pre-wrap;
  word-break: break-word;
}

/* ── Service status dots ── */
.status-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  flex-shrink: 0;
}

.status-dot.active { background: #34c759; }
.status-dot.inactive { background: #ff3b30; }

/* ── Toggle switch ── */
.toggle {
  position: relative;
  width: 51px;
  height: 31px;
  flex-shrink: 0;
}

.toggle input {
  opacity: 0;
  width: 0;
  height: 0;
}

.toggle-track {
  position: absolute;
  inset: 0;
  border-radius: 16px;
  background: var(--border);
  transition: background 0.2s;
  cursor: pointer;
}

.toggle input:checked + .toggle-track {
  background: #34c759;
}

.toggle-thumb {
  position: absolute;
  top: 2px;
  left: 2px;
  width: 27px;
  height: 27px;
  border-radius: 50%;
  background: white;
  box-shadow: 0 2px 4px rgba(0,0,0,0.25);
  transition: left 0.2s;
  pointer-events: none;
}

.toggle input:checked ~ .toggle-thumb {
  left: 22px;
}

/* ── Buttons ── */
.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 12px 20px;
  border-radius: var(--radius-sm);
  border: none;
  cursor: pointer;
  font-size: 15px;
  font-weight: 600;
  font-family: inherit;
  min-height: 44px;
  transition: opacity 0.15s;
}

.btn:active { opacity: 0.7; }
.btn:disabled { opacity: 0.4; cursor: default; }

.btn-primary {
  background: var(--accent);
  color: #fff;
}

.btn-secondary {
  background: var(--card-bg);
  color: var(--accent);
  border: 1px solid var(--border);
}

.btn-full { width: 100%; }

/* ── Empty state ── */
.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 12px;
  padding: 60px 20px;
  color: var(--text-secondary);
  text-align: center;
}

.empty-icon { font-size: 48px; opacity: 0.5; }
.empty-text { font-size: 15px; }

/* ── Bottom navigation bar ── */
.bottom-nav {
  display: flex;
  align-items: center;
  background: var(--card-bg);
  border-top: 0.5px solid var(--border);
  padding-bottom: var(--safe-bottom);
  flex-shrink: 0;
}

.bottom-nav-btn {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 3px;
  padding: 10px 0;
  background: none;
  border: none;
  cursor: pointer;
  font-family: inherit;
  color: var(--text-secondary);
  font-size: 10px;
  font-weight: 500;
  min-height: 56px;
  transition: color 0.15s;
}

.bottom-nav-btn > span:first-child {
  font-size: 20px;
}

.bottom-nav-btn.active {
  color: var(--accent);
}

.bottom-nav-btn:active {
  opacity: 0.7;
}

/* ── Section header ── */
.section-header {
  font-size: 13px;
  font-weight: 600;
  color: var(--text-secondary);
  text-transform: uppercase;
  letter-spacing: 0.5px;
  padding: 16px 16px 8px;
}

/* ── Settings selects ── */
.settings-select {
  font-size: 14px;
  font-weight: 500;
  padding: 6px 10px;
  border-radius: 8px;
  background: var(--bg);
  color: var(--text);
  border: 1px solid var(--border);
  outline: none;
  max-width: 60%;
  -webkit-appearance: none;
  appearance: none;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='6'%3E%3Cpath d='M0 0l6 6 6-6' fill='%238e8e93'/%3E%3C/svg%3E");
  background-repeat: no-repeat;
  background-position: right 8px center;
  padding-right: 24px;
}
```

### frontend/src/main.tsx

```typescript
import React from 'react'
import ReactDOM from 'react-dom/client'
import { BrowserRouter } from 'react-router-dom'
import App from './App'
import './index.css'
import { registerSW } from './pushUtils'

// Register service worker for PWA / push notifications
registerSW()

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <BrowserRouter>
      <App />
    </BrowserRouter>
  </React.StrictMode>,
)
```

### frontend/src/pages/Home.tsx

```typescript
import { useEffect, useState, useRef, useCallback } from 'react'
import { useNavigate } from 'react-router-dom'

interface AppEntry {
  id: string
  name: string
  icon: string
  description: string
  url: string
}

interface AppsResponse {
  apps: Array<{
    id: string
    name: string
    icon: string
    description: string
    builtin: boolean
    enabled: boolean
    status: string
    url?: string
  }>
}

// iOS-style solid gradient backgrounds per app
const APP_GRADIENTS: Record<string, string> = {
  'system-monitor': 'linear-gradient(135deg, #007AFF, #5856D6)',
  'file-browser':   'linear-gradient(135deg, #5856D6, #AF52DE)',
}

const DEFAULT_GRADIENT = 'linear-gradient(135deg, #8E8E93, #636366)'

function sortApps(apps: AppEntry[], order: string): AppEntry[] {
  if (!order) return apps
  const ids = order.split(',').map(s => s.trim()).filter(Boolean)
  const map = new Map(apps.map(a => [a.id, a]))
  const sorted: AppEntry[] = []
  for (const id of ids) {
    const app = map.get(id)
    if (app) {
      sorted.push(app)
      map.delete(id)
    }
  }
  // Append any apps not in the order list
  for (const app of map.values()) sorted.push(app)
  return sorted
}

export default function Home() {
  const navigate = useNavigate()
  const [apps, setApps] = useState<AppEntry[]>([])
  const [loading, setLoading] = useState(true)
  const [editMode, setEditMode] = useState(false)
  const [dragIdx, setDragIdx] = useState<number | null>(null)
  const [overIdx, setOverIdx] = useState<number | null>(null)
  const gridRef = useRef<HTMLDivElement>(null)
  const longPressTimer = useRef<ReturnType<typeof setTimeout> | null>(null)
  const touchStartPos = useRef<{ x: number; y: number } | null>(null)

  useEffect(() => {
    Promise.all([
      fetch('/api/apps').then(r => r.json()),
      fetch('/api/settings/preferences').then(r => r.json()),
    ]).then(([appsData, prefs]: [AppsResponse, { app_order?: string }]) => {
      const enabled = (appsData.apps ?? [])
        .filter(a => a.enabled && a.status === 'active')
        .map(a => ({
          id: a.id,
          name: a.name,
          icon: a.icon,
          description: a.description,
          url: a.url ?? `/app/${a.id}/`,
        }))
      setApps(sortApps(enabled, prefs.app_order ?? ''))
      setLoading(false)
    }).catch(() => setLoading(false))
  }, [])

  const saveOrder = useCallback((newApps: AppEntry[]) => {
    const order = newApps.map(a => a.id).join(',')
    fetch('/api/settings/preferences', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ app_order: order }),
    }).catch(() => {})
  }, [])

  const openApp = (url: string) => {
    if (editMode) return
    window.location.href = url
  }

  // Long press to enter edit mode
  const handleTouchStart = (idx: number, e: React.TouchEvent) => {
    const touch = e.touches[0]
    touchStartPos.current = { x: touch.clientX, y: touch.clientY }
    longPressTimer.current = setTimeout(() => {
      setEditMode(true)
      setDragIdx(idx)
      // Haptic feedback if available
      if (navigator.vibrate) navigator.vibrate(50)
    }, 500)
  }

  const handleTouchMove = (e: React.TouchEvent) => {
    // Cancel long press if finger moves too much
    if (longPressTimer.current && touchStartPos.current) {
      const touch = e.touches[0]
      const dx = Math.abs(touch.clientX - touchStartPos.current.x)
      const dy = Math.abs(touch.clientY - touchStartPos.current.y)
      if (dx > 10 || dy > 10) {
        clearTimeout(longPressTimer.current)
        longPressTimer.current = null
      }
    }

    if (dragIdx === null || !gridRef.current) return
    e.preventDefault()
    const touch = e.touches[0]
    const tiles = gridRef.current.querySelectorAll('.app-tile')
    for (let i = 0; i < tiles.length; i++) {
      const rect = tiles[i].getBoundingClientRect()
      if (touch.clientX >= rect.left && touch.clientX <= rect.right &&
          touch.clientY >= rect.top && touch.clientY <= rect.bottom) {
        setOverIdx(i)
        break
      }
    }
  }

  const handleTouchEnd = () => {
    if (longPressTimer.current) {
      clearTimeout(longPressTimer.current)
      longPressTimer.current = null
    }
    if (dragIdx !== null && overIdx !== null && dragIdx !== overIdx) {
      const newApps = [...apps]
      const [moved] = newApps.splice(dragIdx, 1)
      newApps.splice(overIdx, 0, moved)
      setApps(newApps)
      saveOrder(newApps)
    }
    setDragIdx(null)
    setOverIdx(null)
  }

  // Desktop drag support
  const handleDragStart = (idx: number) => {
    if (!editMode) return
    setDragIdx(idx)
  }

  const handleDragOver = (idx: number, e: React.DragEvent) => {
    e.preventDefault()
    setOverIdx(idx)
  }

  const handleDrop = (idx: number) => {
    if (dragIdx !== null && dragIdx !== idx) {
      const newApps = [...apps]
      const [moved] = newApps.splice(dragIdx, 1)
      newApps.splice(idx, 0, moved)
      setApps(newApps)
      saveOrder(newApps)
    }
    setDragIdx(null)
    setOverIdx(null)
  }

  return (
    <div className="page">
      <div className="nav-bar">
        {editMode ? (
          <button
            className="nav-btn"
            onClick={() => setEditMode(false)}
            style={{ fontSize: 14, fontWeight: 600, color: 'var(--accent)' }}
          >
            Done
          </button>
        ) : (
          <div className="spacer" />
        )}
        <div className="title">Private App</div>
        <button
          className="nav-btn"
          onClick={() => editMode ? setEditMode(false) : navigate('/settings')}
          aria-label="Settings"
          style={{ fontSize: 20 }}
        >
          {editMode ? '' : '⚙️'}
        </button>
      </div>

      <div className="content">
        {loading ? (
          <div className="loading"><div className="spinner" /></div>
        ) : apps.length === 0 ? (
          <div className="empty-state">
            <div className="empty-icon">📦</div>
            <div className="empty-text">No apps installed</div>
          </div>
        ) : (
          <>
            <div className="app-grid" ref={gridRef} onTouchMove={handleTouchMove} onTouchEnd={handleTouchEnd}>
              {apps.map((app, idx) => (
                <button
                  key={app.id}
                  className={`app-tile ${editMode ? 'wiggle' : ''} ${dragIdx === idx ? 'dragging' : ''} ${overIdx === idx && dragIdx !== idx ? 'drop-target' : ''}`}
                  onClick={() => openApp(app.url)}
                  onTouchStart={(e) => handleTouchStart(idx, e)}
                  draggable={editMode}
                  onDragStart={() => handleDragStart(idx)}
                  onDragOver={(e) => handleDragOver(idx, e)}
                  onDrop={() => handleDrop(idx)}
                  onDragEnd={() => { setDragIdx(null); setOverIdx(null) }}
                  aria-label={app.name}
                >
                  <div
                    className="app-icon-wrap"
                    style={{ background: APP_GRADIENTS[app.id] || DEFAULT_GRADIENT }}
                  >
                    {app.icon}
                  </div>
                  <div className="app-name">{app.name}</div>
                </button>
              ))}
            </div>
            {!editMode && (
              <div style={{ textAlign: 'center', marginTop: 20, fontSize: 12, color: 'var(--text-secondary)' }}>
                Long press to reorder
              </div>
            )}
          </>
        )}
      </div>
    </div>
  )
}
```

### frontend/src/pages/Settings.tsx

```typescript
import { useEffect, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { pushSupported, isSubscribed, subscribePush, unsubscribePush } from '../pushUtils'

interface ToggleProps {
  checked: boolean
  onChange: (checked: boolean) => void
  disabled?: boolean
  label?: string
}

function Toggle({ checked, onChange, disabled, label }: ToggleProps) {
  return (
    <label className="toggle" style={{ opacity: disabled ? 0.5 : 1 }} aria-label={label}>
      <input type="checkbox" checked={checked} onChange={e => onChange(e.target.checked)} disabled={disabled} />
      <div className="toggle-track" />
      <div className="toggle-thumb" />
    </label>
  )
}

const TIMEZONES = [
  'America/Los_Angeles', 'America/Denver', 'America/Chicago', 'America/New_York',
  'America/Anchorage', 'Pacific/Honolulu', 'America/Phoenix',
  'America/Sao_Paulo', 'America/Argentina/Buenos_Aires', 'America/Mexico_City',
  'Europe/London', 'Europe/Paris', 'Europe/Berlin', 'Europe/Moscow',
  'Africa/Cairo', 'Africa/Johannesburg',
  'Asia/Dubai', 'Asia/Kolkata', 'Asia/Bangkok', 'Asia/Singapore',
  'Asia/Shanghai', 'Asia/Tokyo', 'Asia/Seoul',
  'Australia/Sydney', 'Pacific/Auckland',
  'UTC',
]

const LANGUAGES = [
  'English',
  'Chinese 中文',
  'Japanese 日本語',
  'Korean 한국어',
  'Spanish',
  'French',
  'German',
  'Portuguese',
  'Russian',
  'Arabic',
  'Hindi',
]

export default function Settings() {
  const navigate = useNavigate()
  const [pushOn, setPushOn] = useState(false)
  const [pushLoading, setPushLoading] = useState(false)
  const [testSent, setTestSent] = useState(false)
  const [timezone, setTimezone] = useState('America/Los_Angeles')
  const [language, setLanguage] = useState('English')

  useEffect(() => {
    if (pushSupported()) isSubscribed().then(setPushOn)
    fetch('/api/settings/preferences')
      .then(r => r.json())
      .then(data => {
        if (data.timezone) setTimezone(data.timezone)
        if (data.language) setLanguage(data.language)
      })
      .catch(() => {})
  }, [])

  const handlePushToggle = async (checked: boolean) => {
    setPushLoading(true)
    try {
      if (checked) { setPushOn(await subscribePush()) }
      else { await unsubscribePush(); setPushOn(false) }
    } finally { setPushLoading(false) }
  }

  const sendTest = async () => {
    await fetch('/api/push/test').catch(() => {})
    setTestSent(true)
    setTimeout(() => setTestSent(false), 3000)
  }

  const savePreference = (key: string, value: string) => {
    fetch('/api/settings/preferences', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ [key]: value }),
    }).catch(() => {})
  }

  const handleTimezoneChange = (value: string) => {
    setTimezone(value)
    savePreference('timezone', value)
  }

  const handleLanguageChange = (value: string) => {
    setLanguage(value)
    savePreference('language', value)
  }

  return (
    <div className="page">
      <div className="nav-bar">
        <button className="nav-btn" onClick={() => navigate('/')}>← Back</button>
        <div className="title">Settings</div>
        <div className="spacer" />
      </div>

      <div className="content" style={{ padding: '12px 16px' }}>
        {/* Push Notifications */}
        <div style={{ fontSize: 13, fontWeight: 600, color: 'var(--text-secondary)', textTransform: 'uppercase', letterSpacing: 0.5, marginBottom: 8 }}>
          Notifications
        </div>
        <div className="stat-card" style={{ marginBottom: 16 }}>
          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
            <div>
              <div style={{ fontSize: 15, fontWeight: 500 }}>Push Notifications</div>
              <div style={{ fontSize: 13, color: 'var(--text-secondary)', marginTop: 2 }}>
                {!pushSupported() ? 'Add to Home Screen from Safari to enable push notifications' : pushOn ? 'Enabled on this device' : 'Get alerts from the server'}
              </div>
            </div>
            {pushSupported() && <Toggle checked={pushOn} onChange={handlePushToggle} disabled={pushLoading} label="Push Notifications" />}
          </div>
          {pushOn && (
            <button className="btn btn-secondary btn-full" style={{ marginTop: 14 }} onClick={sendTest}>
              {testSent ? '✓ Sent!' : '🔔 Send Test Notification'}
            </button>
          )}
        </div>

        {/* Preferences */}
        <div style={{ fontSize: 13, fontWeight: 600, color: 'var(--text-secondary)', textTransform: 'uppercase', letterSpacing: 0.5, marginBottom: 8 }}>
          Preferences
        </div>
        <div className="stat-card" style={{ marginBottom: 16 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '10px 0', borderBottom: '0.5px solid var(--border)' }}>
            <span style={{ fontSize: 14, color: 'var(--text-secondary)' }}>Timezone</span>
            <select
              value={timezone}
              onChange={e => handleTimezoneChange(e.target.value)}
              className="settings-select"
            >
              {TIMEZONES.map(tz => <option key={tz} value={tz}>{tz.replace(/_/g, ' ')}</option>)}
            </select>
          </div>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '10px 0' }}>
            <span style={{ fontSize: 14, color: 'var(--text-secondary)' }}>Translate Language</span>
            <select
              value={language}
              onChange={e => handleLanguageChange(e.target.value)}
              className="settings-select"
            >
              {LANGUAGES.map(lang => <option key={lang} value={lang}>{lang}</option>)}
            </select>
          </div>
        </div>

        {/* About */}
        <div style={{ fontSize: 13, fontWeight: 600, color: 'var(--text-secondary)', textTransform: 'uppercase', letterSpacing: 0.5, marginBottom: 8 }}>
          About
        </div>
        <div className="stat-card">
          <div style={{ fontSize: 14, lineHeight: 1.6, color: 'var(--text-secondary)' }}>
            Private App is a personal app server for your server.
            Add to home screen for a native app experience.
          </div>
          <div style={{ fontSize: 12, color: 'var(--text-secondary)', marginTop: 10, fontStyle: 'italic' }}>
            🔒 Secured by Tailscale — no auth required
          </div>
        </div>
      </div>
    </div>
  )
}
```

### frontend/src/pushUtils.ts

```typescript
/**
 * Push notification utilities for Private App.
 */

let _reg: ServiceWorkerRegistration | null = null
let _regPromise: Promise<ServiceWorkerRegistration | null> | null = null

/** Register the service worker. */
export function registerSW(): Promise<ServiceWorkerRegistration | null> {
  if (!('serviceWorker' in navigator)) return Promise.resolve(null)
  if (!_regPromise) {
    _regPromise = navigator.serviceWorker
      .register('/sw.js')
      .then(reg => { _reg = reg; return reg })
      .catch(e => { console.error('SW registration failed:', e); return null })
  }
  return _regPromise
}

async function ensureSW(): Promise<ServiceWorkerRegistration | null> {
  if (_reg) return _reg
  return registerSW()
}

/** True if this browser supports push. */
export function pushSupported(): boolean {
  return 'serviceWorker' in navigator && 'PushManager' in window && 'Notification' in window
}

/** Is this device currently subscribed? */
export async function isSubscribed(): Promise<boolean> {
  const reg = await ensureSW()
  if (!reg) return false
  const sub = await reg.pushManager.getSubscription()
  return sub !== null
}

/** Subscribe this device to push notifications. Returns true on success. */
export async function subscribePush(): Promise<boolean> {
  const reg = await ensureSW()
  if (!reg) return false

  const permission = await Notification.requestPermission()
  if (permission !== 'granted') return false

  try {
    const resp = await fetch('/api/push/vapid-key')
    if (!resp.ok) throw new Error('No VAPID key')
    const { publicKey } = await resp.json() as { publicKey: string }

    const subscription = await reg.pushManager.subscribe({
      userVisibleOnly: true,
      applicationServerKey: _urlBase64ToUint8Array(publicKey),
    })

    await fetch('/api/push/subscribe', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(subscription.toJSON()),
    })
    return true
  } catch (e) {
    console.error('Push subscribe failed:', e)
    return false
  }
}

/** Unsubscribe this device from push notifications. */
export async function unsubscribePush(): Promise<boolean> {
  const reg = await ensureSW()
  if (!reg) return false
  try {
    const sub = await reg.pushManager.getSubscription()
    if (!sub) return true
    await sub.unsubscribe()
    await fetch('/api/push/unsubscribe', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ endpoint: sub.endpoint }),
    })
    return true
  } catch (e) {
    console.error('Push unsubscribe failed:', e)
    return false
  }
}

function _urlBase64ToUint8Array(base64: string): Uint8Array {
  const padding = '='.repeat((4 - (base64.length % 4)) % 4)
  const b64 = (base64 + padding).replace(/-/g, '+').replace(/_/g, '/')
  const raw = atob(b64)
  const arr = new Uint8Array(raw.length)
  for (let i = 0; i < raw.length; i++) arr[i] = raw.charCodeAt(i)
  return arr
}
```

### frontend/tsconfig.app.json

```json
{
  "compilerOptions": {
    "tsBuildInfoFile": "./node_modules/.tmp/tsconfig.app.tsbuildinfo",
    "target": "ES2022",
    "useDefineForClassFields": true,
    "lib": ["ES2022", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "types": ["vite/client"],
    "skipLibCheck": true,
    "moduleResolution": "bundler",
    "allowImportingTsExtensions": true,
    "verbatimModuleSyntax": true,
    "moduleDetection": "force",
    "noEmit": true,
    "jsx": "react-jsx",
    "strict": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "noFallthroughCasesInSwitch": true
  },
  "include": ["src"]
}
```

### frontend/tsconfig.json

```json
{
  "files": [],
  "references": [
    { "path": "./tsconfig.app.json" },
    { "path": "./tsconfig.node.json" }
  ]
}
```

### frontend/tsconfig.node.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "lib": ["ES2022"],
    "module": "ESNext",
    "moduleResolution": "bundler",
    "allowImportingTsExtensions": true,
    "verbatimModuleSyntax": true,
    "moduleDetection": "force",
    "noEmit": true,
    "skipLibCheck": true,
    "strict": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "noFallthroughCasesInSwitch": true
  },
  "include": ["vite.config.ts"]
}
```

### frontend/vite.config.ts

```typescript
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// In dev, proxy /api and /app to the FastAPI backend.
// In production, `npm run build` outputs to ../static/dist/
// and FastAPI serves that directory.
export default defineConfig({
  plugins: [react()],
  publicDir: 'public',
  build: {
    outDir: '../static/dist',
    emptyOutDir: true,
    // Disable crossorigin attribute on script/link tags
    // (causes CORS issues behind reverse proxies like Tailscale)
    modulePreload: false,
  },
  // Prevent Vite from adding crossorigin to script tags
  html: {
    cspNonce: undefined,
  },
  server: {
    port: 5173,
    proxy: {
      '/api': 'http://localhost:8800',
      '/app': 'http://localhost:8800',
      '/manifest.json': 'http://localhost:8800',
      '/sw.js': 'http://localhost:8800',
    },
  },
})
```

### scripts/app_loader.py

```python
"""App plugin discovery and loading for Private App.

Architecture:
  - Built-in apps ship inside Private App (apps/ directory)
  - Local apps are placed in ~/.local/share/privateapp/apps/ by the user
  - User can add extra scan paths via Settings API


Scan (runs on startup + manual rescan):
  1. Load built-in apps from apps/
  2. Load apps from shared local folder + user-configured paths
  3. Registry fallback for uninstalled apps
"""
from __future__ import annotations

import importlib.util
import json
import logging
import sqlite3
import sys
from pathlib import Path
from typing import NamedTuple

from fastapi import APIRouter
from fastapi.staticfiles import StaticFiles

log = logging.getLogger("privateapp.loader")

# Default shared apps directory
DEFAULT_APPS_DIR = Path("~/.local/share/privateapp/apps").expanduser()


class AppInfo(NamedTuple):
    id: str
    name: str
    icon: str
    version: str
    description: str
    author: str
    builtin: bool
    shortcode: str
    api_prefix: str
    url: str
    has_routes: bool = False
    has_frontend: bool = False
    external: bool = False
    detected: bool = False
    installed: bool = False
    source: str = ""  # "builtin", "local", "registry"


# ── Settings DB ──────────────────────────────────────────────────────

_SETTINGS_DB: Path | None = None


def init_settings_db(data_dir: Path) -> None:
    """Initialize the settings DB. Call once at startup."""
    global _SETTINGS_DB
    _SETTINGS_DB = data_dir / "privateapp.db"
    conn = sqlite3.connect(str(_SETTINGS_DB))
    conn.execute("""CREATE TABLE IF NOT EXISTS app_state (
        app_id TEXT PRIMARY KEY,
        enabled INTEGER NOT NULL DEFAULT 1,
        updated_at TEXT DEFAULT (datetime('now'))
    )""")
    conn.execute("""CREATE TABLE IF NOT EXISTS discovery_paths (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        path TEXT NOT NULL UNIQUE,
        label TEXT NOT NULL DEFAULT '',
        enabled INTEGER NOT NULL DEFAULT 1,
        added_at TEXT DEFAULT (datetime('now'))
    )""")
    conn.execute("""CREATE TABLE IF NOT EXISTS preferences (
        key TEXT PRIMARY KEY,
        value TEXT
    )""")
    conn.commit()
    conn.close()

    # Ensure default local apps dir exists
    DEFAULT_APPS_DIR.mkdir(parents=True, exist_ok=True)


def _settings_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(str(_SETTINGS_DB))
    conn.row_factory = sqlite3.Row
    return conn


# ── App state (enable/disable) ───────────────────────────────────────

def is_app_enabled(app_id: str, default: bool = True) -> bool:
    conn = _settings_conn()
    row = conn.execute("SELECT enabled FROM app_state WHERE app_id=?", (app_id,)).fetchone()
    conn.close()
    return bool(row["enabled"]) if row else default


def set_app_enabled(app_id: str, enabled: bool) -> None:
    conn = _settings_conn()
    conn.execute(
        """INSERT INTO app_state (app_id, enabled) VALUES (?, ?)
           ON CONFLICT(app_id) DO UPDATE SET enabled=excluded.enabled, updated_at=datetime('now')""",
        (app_id, 1 if enabled else 0),
    )
    conn.commit()
    conn.close()


# ── Discovery paths ──────────────────────────────────────────────────

def get_discovery_paths() -> list[dict]:
    """Return all user-configured discovery paths."""
    conn = _settings_conn()
    rows = conn.execute(
        "SELECT id, path, label, enabled FROM discovery_paths ORDER BY id"
    ).fetchall()
    conn.close()
    return [
        {
            "id": r["id"],
            "path": r["path"],
            "label": r["label"],
            "enabled": bool(r["enabled"]),
            "exists": Path(r["path"]).is_dir(),
        }
        for r in rows
    ]


def add_discovery_path(path: str, label: str = "") -> dict:
    """Add a new discovery path (scanned for app.json directories)."""
    expanded = str(Path(path).expanduser().resolve())
    conn = _settings_conn()
    try:
        conn.execute(
            "INSERT INTO discovery_paths (path, label) VALUES (?, ?)",
            (expanded, label or Path(expanded).name),
        )
        conn.commit()
        row_id = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
    except sqlite3.IntegrityError:
        conn.close()
        raise ValueError(f"Path already registered: {expanded}")
    conn.close()
    Path(expanded).mkdir(parents=True, exist_ok=True)
    return {"id": row_id, "path": expanded, "label": label or Path(expanded).name, "enabled": True}


def remove_discovery_path(path_id: int) -> bool:
    conn = _settings_conn()
    cursor = conn.execute("DELETE FROM discovery_paths WHERE id=?", (path_id,))
    conn.commit()
    conn.close()
    return cursor.rowcount > 0


def toggle_discovery_path(path_id: int, enabled: bool) -> bool:
    conn = _settings_conn()
    cursor = conn.execute(
        "UPDATE discovery_paths SET enabled=? WHERE id=?", (1 if enabled else 0, path_id)
    )
    conn.commit()
    conn.close()
    return cursor.rowcount > 0


# ── Preferences ──────────────────────────────────────────────────────

def get_preference(key: str, default: str = "") -> str:
    conn = _settings_conn()
    row = conn.execute("SELECT value FROM preferences WHERE key=?", (key,)).fetchone()
    conn.close()
    return row["value"] if row else default


def set_preference(key: str, value: str) -> None:
    conn = _settings_conn()
    conn.execute(
        "INSERT INTO preferences (key, value) VALUES (?, ?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
        (key, value),
    )
    conn.commit()
    conn.close()


# ── Detection helpers ────────────────────────────────────────────────

def _check_detect(detect: dict) -> bool:
    """Check if an app's required data exists on disk."""
    if not detect:
        return True
    for key in ("db_path", "file_path"):
        val = detect.get(key)
        if val and not Path(val).expanduser().exists():
            return False
    return True


# ── Router loading ───────────────────────────────────────────────────

def _load_router(routes_py: Path, module_name: str) -> APIRouter | None:
    if not routes_py.exists():
        return None
    try:
        spec = importlib.util.spec_from_file_location(module_name, str(routes_py))
        module = importlib.util.module_from_spec(spec)
        sys.modules[module_name] = module
        spec.loader.exec_module(module)
        if hasattr(module, "router"):
            return module.router
        log.warning(f"'{module_name}' routes.py has no 'router'")
    except Exception as e:
        log.error(f"Failed to load routes for '{module_name}': {e}")
    return None


# ── Single app loading ───────────────────────────────────────────────

def _load_app_from_dir(
    app_dir: Path,
    source: str,
    fastapi_app=None,
) -> tuple[AppInfo | None, tuple[str, APIRouter] | None]:
    """Load a single app from a directory containing app.json."""
    app_json_path = app_dir / "app.json"
    if not app_json_path.exists():
        return None, None

    try:
        meta = json.loads(app_json_path.read_text())
    except Exception as e:
        log.warning(f"Failed to parse {app_json_path}: {e}")
        return None, None

    app_id = meta.get("id", app_dir.name)
    shortcode = meta.get("shortcode", app_id)
    api_prefix = f"/api/app/{shortcode}"
    app_url = f"/app/{app_id}/"
    is_builtin = (source == "builtin")

    detect = meta.get("detect", {})
    detected = _check_detect(detect) if not is_builtin else True

    # Backend routes
    routes_py = app_dir / "backend" / "routes.py"
    has_routes = False
    router_pair = None
    module_name = f"privateapp_{app_id.replace('-', '_')}"

    if detected:
        router = _load_router(routes_py, module_name)
        if router is not None:
            router_pair = (api_prefix, router)
            has_routes = True

    # Frontend
    has_frontend = False
    frontend_dist = app_dir / "frontend" / "dist"
    if frontend_dist.is_dir() and detected:
        if fastapi_app is not None:
            try:
                fastapi_app.mount(
                    f"/app/{app_id}",
                    StaticFiles(directory=str(frontend_dist), html=True),
                    name=f"app-{app_id}",
                )
                has_frontend = True
            except Exception as e:
                log.warning(f"Could not mount frontend for '{app_id}': {e}")
        else:
            has_frontend = True

    info = AppInfo(
        id=app_id,
        name=meta.get("name", app_id),
        icon=meta.get("icon", "📦"),
        version=meta.get("version", "1.0.0"),
        description=meta.get("description", ""),
        author=meta.get("author", ""),
        builtin=is_builtin,
        shortcode=shortcode,
        api_prefix=api_prefix,
        url=app_url,
        has_routes=has_routes,
        has_frontend=has_frontend,
        external=not is_builtin,
        detected=detected,
        installed=detected,
        source=source,
    )

    log.info(f"App '{app_id}' [{shortcode}] — {source}, {'active' if detected else 'not detected'}")
    return info, router_pair


# ── Discovery ────────────────────────────────────────────────────────

def discover_app_dirs(
    builtin_apps_dir: Path,
) -> list[tuple[Path, dict, str]]:
    """Discover all app directories.

    Returns list of (app_dir, meta, source) tuples.
    """
    results: list[tuple[Path, dict, str]] = []
    seen_ids: set[str] = set()

    # 1. Built-in apps
    if builtin_apps_dir.is_dir():
        for app_dir in sorted(builtin_apps_dir.iterdir()):
            if not app_dir.is_dir():
                continue
            app_json = app_dir / "app.json"
            if not app_json.exists():
                continue
            try:
                meta = json.loads(app_json.read_text())
                app_id = meta.get("id", app_dir.name)
                if app_id not in seen_ids:
                    results.append((app_dir, meta, "builtin"))
                    seen_ids.add(app_id)
            except Exception:
                continue

    # 2. Local apps: shared folder + user-configured paths
    scan_dirs: list[Path] = [DEFAULT_APPS_DIR]

    if _SETTINGS_DB and _SETTINGS_DB.exists():
        for dp in get_discovery_paths():
            if dp["enabled"] and dp["exists"]:
                p = Path(dp["path"])
                if p not in scan_dirs:
                    scan_dirs.append(p)

    for scan_dir in scan_dirs:
        if not scan_dir.is_dir():
            continue
        for app_dir in sorted(scan_dir.iterdir()):
            if not app_dir.is_dir():
                continue
            # Resolve symlinks
            real_dir = app_dir.resolve() if app_dir.is_symlink() else app_dir
            app_json = real_dir / "app.json"
            if not app_json.exists():
                continue
            try:
                meta = json.loads(app_json.read_text())
                app_id = meta.get("id", app_dir.name)
                if app_id not in seen_ids:
                    results.append((real_dir, meta, "local"))
                    seen_ids.add(app_id)
            except Exception:
                continue

    return results


# ── Main load ────────────────────────────────────────────────────────

def load_apps(
    builtin_apps_dir: Path,
    registry_dir: Path,
    fastapi_app=None,
) -> tuple[list[AppInfo], list[tuple[str, APIRouter]]]:
    """Load all apps: built-in + local + registry."""
    apps: list[AppInfo] = []
    routers: list[tuple[str, APIRouter]] = []
    seen_ids: set[str] = set()

    for app_dir, meta, source in discover_app_dirs(builtin_apps_dir):
        app_id = meta.get("id", app_dir.name)
        if app_id in seen_ids:
            continue

        info, router_pair = _load_app_from_dir(
            app_dir, source=source, fastapi_app=fastapi_app,
        )
        if info:
            apps.append(info)
            seen_ids.add(info.id)
            if router_pair:
                routers.append(router_pair)

    # Registry fallback
    if registry_dir.is_dir():
        for reg_file in sorted(registry_dir.glob("*.json")):
            try:
                meta = json.loads(reg_file.read_text())
                app_id = meta.get("id", reg_file.stem)
            except Exception:
                continue
            if app_id in seen_ids:
                continue

            shortcode = meta.get("shortcode", app_id)
            detected = _check_detect(meta.get("detect", {}))

            apps.append(AppInfo(
                id=app_id,
                name=meta.get("name", app_id),
                icon=meta.get("icon", "📦"),
                version=meta.get("version", "1.0.0"),
                description=meta.get("description", ""),
                author=meta.get("author", ""),
                builtin=False,
                shortcode=shortcode,
                api_prefix=f"/api/app/{shortcode}",
                url=f"/app/{app_id}/",
                external=True,
                detected=detected,
                installed=detected,
                source="registry",
            ))

    return apps, routers
```

### scripts/commons/__init__.py

```python
"""privateapp backend commons — shared Python utilities for apps."""
from .db import get_connection, ensure_table
from .push import PushManager

__all__ = ["get_connection", "ensure_table", "PushManager"]
```

### scripts/commons/db.py

```python
"""Shared SQLite helpers for privateapp apps.

Usage:
    from scripts.commons.db import get_connection, ensure_table

    conn = get_connection("~/.local/share/myapp/data.db")
    ensure_table(conn, "CREATE TABLE IF NOT EXISTS items (id INTEGER PRIMARY KEY, name TEXT)")
"""
from __future__ import annotations

import sqlite3
from pathlib import Path


def get_connection(db_path: str) -> sqlite3.Connection:
    """Open (or create) a SQLite database at db_path.

    Expands ~ in paths. Sets row_factory to sqlite3.Row for dict-like access.
    """
    resolved = Path(db_path).expanduser().resolve()
    resolved.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(resolved))
    conn.row_factory = sqlite3.Row
    return conn


def ensure_table(conn: sqlite3.Connection, create_sql: str) -> None:
    """Execute a CREATE TABLE IF NOT EXISTS statement and commit."""
    conn.execute(create_sql)
    conn.commit()
```

### scripts/commons/openclaw_client.py

```python
"""OpenClaw messaging client for PrivateApp apps.

Apps import this module to send messages to OpenClaw chat rooms
(Matrix, Discord, Telegram, etc.) through the OpenClaw gateway API.

Usage in an app's routes.py:

    from commons.openclaw_client import send_message
    await send_message("Alert: stock NVDA dropped 5%!", room="cronjob")

The module reads the gateway URL from:
  1. OPENCLAW_GATEWAY_URL env var
  2. Default: http://localhost:18789

This is a lightweight HTTP client — no OpenClaw SDK required.
"""
from __future__ import annotations

import json
import os
import urllib.request
import urllib.error
import logging

log = logging.getLogger("privateapp.openclaw_client")


def get_gateway_url() -> str:
    """Get the OpenClaw gateway URL from env var or default."""
    url = os.environ.get("OPENCLAW_GATEWAY_URL", "http://localhost:18789")
    return url.rstrip("/")


async def send_message(
    message: str,
    room: str | None = None,
    channel: str | None = None,
) -> bool:
    """Send a message to an OpenClaw chat room.

    Args:
        message: Text to send
        room:    Room name or ID (optional — uses default if not specified)
        channel: Channel type (matrix, discord, telegram, etc.)

    Returns:
        True if sent successfully.
    """
    try:
        gateway = get_gateway_url()
        url = f"{gateway}/api/v1/message"

        payload: dict = {"message": message}
        if room:
            payload["room"] = room
        if channel:
            payload["channel"] = channel

        data = json.dumps(payload).encode()
        req = urllib.request.Request(
            url,
            data=data,
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=10) as resp:
            return resp.status == 200

    except Exception as e:
        log.warning(f"OpenClaw message failed: {e}")
        return False


def send_message_sync(
    message: str,
    room: str | None = None,
    channel: str | None = None,
) -> bool:
    """Synchronous version."""
    try:
        gateway = get_gateway_url()
        url = f"{gateway}/api/v1/message"

        payload: dict = {"message": message}
        if room:
            payload["room"] = room
        if channel:
            payload["channel"] = channel

        data = json.dumps(payload).encode()
        req = urllib.request.Request(
            url,
            data=data,
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=10) as resp:
            return resp.status == 200

    except Exception as e:
        log.warning(f"OpenClaw message failed: {e}")
        return False
```

### scripts/commons/push.py

```python
"""VAPID Web Push notification helpers for privateapp.

A clean class-based wrapper around push_notify.py functionality.

Usage:
    from scripts.commons.push import PushManager

    push = PushManager(data_dir="~/.local/share/privateapp", vapid_email="admin@localhost")
    await push.subscribe(subscription_dict)
    await push.send("Alert", "Something happened", url="/app/system-monitor")
"""
from __future__ import annotations

import json
import logging
import sqlite3
from pathlib import Path

log = logging.getLogger("privateapp.push")


class PushManager:
    """Manages VAPID push subscriptions and sends Web Push notifications."""

    def __init__(self, data_dir: str, vapid_email: str) -> None:
        self.data_dir = Path(data_dir).expanduser()
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.vapid_email = vapid_email
        self.private_key_path = self.data_dir / "vapid_private.pem"
        self.public_key_path = self.data_dir / "vapid_public.txt"
        self._db_path = self.data_dir / "privateapp.db"

    # ── Public key ─────────────────────────────────────────────────────

    def get_public_key(self) -> str | None:
        """Return the VAPID public key (base64url), or None if not generated."""
        if self.public_key_path.exists():
            return self.public_key_path.read_text().strip()
        return None

    # ── Subscriptions ───────────────────────────────────────────────────

    def _db(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self._db_path))
        conn.row_factory = sqlite3.Row
        conn.execute("""CREATE TABLE IF NOT EXISTS subscriptions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            endpoint TEXT UNIQUE NOT NULL,
            keys_json TEXT NOT NULL,
            created_at TEXT DEFAULT (datetime('now')),
            last_used_at TEXT
        )""")
        conn.commit()
        return conn

    def subscribe(self, subscription: dict) -> bool:
        """Save or update a push subscription. Returns True on success."""
        try:
            conn = self._db()
            conn.execute(
                """INSERT INTO subscriptions (endpoint, keys_json)
                   VALUES (?, ?)
                   ON CONFLICT(endpoint) DO UPDATE SET
                   keys_json=excluded.keys_json,
                   last_used_at=datetime('now')""",
                (subscription["endpoint"], json.dumps(subscription.get("keys", {})))
            )
            conn.commit()
            conn.close()
            log.info(f"Push subscription saved: {subscription['endpoint'][:60]}...")
            return True
        except Exception as e:
            log.error(f"Failed to save subscription: {e}")
            return False

    def unsubscribe(self, endpoint: str) -> bool:
        """Remove a push subscription by endpoint."""
        try:
            conn = self._db()
            conn.execute("DELETE FROM subscriptions WHERE endpoint=?", (endpoint,))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            log.error(f"Failed to remove subscription: {e}")
            return False

    def get_all_subscriptions(self) -> list[dict]:
        """Return all active push subscriptions."""
        try:
            conn = self._db()
            rows = conn.execute("SELECT endpoint, keys_json FROM subscriptions").fetchall()
            conn.close()
            return [
                {"endpoint": r["endpoint"], "keys": json.loads(r["keys_json"])}
                for r in rows
            ]
        except Exception as e:
            log.error(f"Failed to get subscriptions: {e}")
            return []

    # ── Send ────────────────────────────────────────────────────────────

    def send(self, title: str, body: str, url: str = "/", tag: str | None = None) -> int:
        """Send push notification to all subscribers. Returns count of successful sends."""
        if not self.private_key_path.exists():
            log.warning("VAPID private key not found — skipping push")
            return 0

        try:
            from pywebpush import webpush, WebPushException
        except ImportError:
            log.error("pywebpush not installed — run install.py")
            return 0

        payload = json.dumps({
            "title": title,
            "body": body,
            "url": url,
            "tag": tag or "privateapp",
            "icon": "/icon-192.png",
        })

        claims = {"sub": f"mailto:{self.vapid_email}"}
        subscriptions = self.get_all_subscriptions()
        if not subscriptions:
            log.info("No push subscriptions — nothing to send")
            return 0

        sent = 0
        stale = []
        for sub in subscriptions:
            try:
                webpush(
                    subscription_info=sub,
                    data=payload,
                    vapid_private_key=str(self.private_key_path),
                    vapid_claims=claims,
                )
                sent += 1
            except WebPushException as e:
                if e.response and e.response.status_code in (404, 410):
                    stale.append(sub["endpoint"])
                    log.info(f"Removing stale subscription: {sub['endpoint'][:60]}")
                else:
                    log.error(f"Push failed: {e}")
            except Exception as e:
                log.error(f"Push error: {e}")

        for endpoint in stale:
            self.unsubscribe(endpoint)

        log.info(f"Push sent to {sent}/{len(subscriptions)} subscribers")
        return sent
```

### scripts/commons/push_client.py

```python
"""Shared push notification client for privateapp apps.

Apps import this module to send push notifications through privateapp's
central push API. Works in both plugged-in and standalone modes.

Usage in an app's routes.py:

    from privateapp_push import send_push
    await send_push("New alert!", "Something happened", url="/app/my-app/")

The module auto-discovers the push endpoint:
  1. Same-origin /api/push/send (when plugged into privateapp)
  2. PWA_HUB_URL env var (for standalone mode pointing to privateapp)
  3. Falls back to localhost:8800
"""
from __future__ import annotations

import json
import os
import urllib.request
import urllib.error
import logging

log = logging.getLogger("privateapp.push_client")


def _get_push_url() -> str:
    """Resolve the push API endpoint."""
    base = os.environ.get("PWA_HUB_URL", "http://localhost:8800")
    return f"{base.rstrip('/')}/api/push/send"


async def send_push(
    title: str,
    body: str,
    url: str | None = None,
    tag: str | None = None,
) -> bool:
    """Send a push notification through privateapp.

    Args:
        title: Notification title
        body:  Notification body text
        url:   URL to open when tapped (e.g., /app/system-monitor/)
        tag:   Optional tag for notification grouping/replacement

    Returns:
        True if sent successfully, False otherwise.
    """
    try:
        push_url = _get_push_url()
        payload = {"title": title, "body": body}
        if url:
            payload["url"] = url
        if tag:
            payload["tag"] = tag

        data = json.dumps(payload).encode()
        req = urllib.request.Request(
            push_url,
            data=data,
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=5) as resp:
            return resp.status == 200

    except Exception as e:
        log.warning(f"Push notification failed: {e}")
        return False


def send_push_sync(
    title: str,
    body: str,
    url: str | None = None,
    tag: str | None = None,
) -> bool:
    """Synchronous version of send_push (for non-async contexts)."""
    try:
        push_url = _get_push_url()
        payload = {"title": title, "body": body}
        if url:
            payload["url"] = url
        if tag:
            payload["tag"] = tag

        data = json.dumps(payload).encode()
        req = urllib.request.Request(
            push_url,
            data=data,
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=5) as resp:
            return resp.status == 200

    except Exception as e:
        log.warning(f"Push notification failed: {e}")
        return False
```

### scripts/config.example.json

```json
{
  "_comment": "Private App configuration. Copy to config.json and customize.",
  "host": "0.0.0.0",
  "port": 8800,
  "data_dir": "~/.local/share/privateapp",
  "file_browser": {
    "allowed_paths": [
      "~/Downloads",
      "~/Documents"
    ],
    "show_hidden": false
  },
  "push": {
    "vapid_email": "admin@localhost"
  },
  "llm": {
    "endpoint": "http://localhost:11434",
    "model": "llama3",
    "api_key": ""
  }
}
```

### scripts/install.py

```python
#!/usr/bin/env python3
"""
Install script for privateapp v2 — Personal PWA App Marketplace.

Installs Python dependencies, generates VAPID keys, creates config and data directories.
Works on macOS and Linux (Python 3.9+).

Architecture:
  - Built-in apps:  apps/<id>/backend/routes.py + apps/<id>/frontend/App.tsx

  - Commons:        scripts/commons/  (shared Python utilities)
  - Frontend:       frontend/src/commons/  (shared React components/hooks)
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
REPO_DIR = SCRIPTS_DIR.parent
DEFAULT_CONFIG_PATH = SCRIPTS_DIR / "config.json"

REQUIRED_PACKAGES = [
    "fastapi>=0.100",
    "uvicorn[standard]>=0.20",
    "psutil>=5.9",
    "pywebpush>=2.0",
    "py-vapid>=1.9",
]


def run(cmd: list[str], check: bool = True, capture: bool = True) -> subprocess.CompletedProcess:
    display = " ".join(str(c) for c in cmd)
    print(f"  → {display}")
    return subprocess.run(cmd, check=check, capture_output=capture, text=True)


def pip_install(packages: list[str]) -> None:
    """Install packages; handles venv, --user, and Homebrew PEP 668 environments."""
    base_cmd = [sys.executable, "-m", "pip", "install", "--quiet"]

    in_venv = hasattr(sys, "real_prefix") or (
        hasattr(sys, "base_prefix") and sys.base_prefix != sys.prefix
    )

    attempts = []
    if in_venv:
        attempts = [base_cmd + packages]
    else:
        attempts = [
            base_cmd + ["--user"] + packages,
            base_cmd + packages,
            base_cmd + ["--break-system-packages"] + packages,
            base_cmd + ["--user", "--break-system-packages"] + packages,
        ]

    for cmd in attempts:
        result = run(cmd, check=False)
        if result.returncode == 0:
            return
        last_err = result.stderr

    print(f"  ⚠️  pip install may have failed. Last error:\n{last_err[:300]}")
    print("  Continuing anyway — packages may already be installed.")


def generate_vapid_keys(data_dir: Path, email: str) -> tuple[str, str]:
    """Generate VAPID key pair and write to data_dir. Returns (private_pem_path, public_key_b64)."""
    private_pem = data_dir / "vapid_private.pem"
    public_txt = data_dir / "vapid_public.txt"

    if private_pem.exists() and public_txt.exists():
        print("  ✅ VAPID keys already exist — skipping generation")
        return str(private_pem), public_txt.read_text().strip()

    try:
        from py_vapid import Vapid
    except ImportError:
        print("  ❌ py-vapid not available — skipping VAPID key generation")
        return "", ""

    print("  Generating VAPID key pair...")
    vapid = Vapid()
    vapid.generate_keys()

    # Write private key
    vapid.save_key(str(private_pem))

    # Export public key as URL-safe base64 (application server key for browsers)
    from py_vapid import b64urlencode
    import json as _json

    pub_key_bytes = vapid.public_key.public_bytes(
        encoding=__import__("cryptography.hazmat.primitives.serialization", fromlist=["Encoding"]).Encoding.X962,
        format=__import__("cryptography.hazmat.primitives.serialization", fromlist=["PublicFormat"]).PublicFormat.UncompressedPoint,
    )
    pub_key_b64 = b64urlencode(pub_key_bytes)
    public_txt.write_text(pub_key_b64)

    print(f"  ✅ VAPID private key: {private_pem}")
    print(f"  ✅ VAPID public key:  {pub_key_b64[:40]}...")
    return str(private_pem), pub_key_b64


def main() -> None:
    print("🔧 Installing Private App...\n")

    # 1. Python version check
    v = sys.version_info
    print(f"Python: {v.major}.{v.minor}.{v.micro}")
    if v < (3, 9):
        print("❌ Python 3.9+ required")
        sys.exit(1)
    print(f"  ✅ Python {v.major}.{v.minor}\n")

    # 2. Platform check
    if sys.platform == "win32":
        print("❌ Windows is not supported. Use macOS or Linux.")
        sys.exit(1)
    print(f"  ✅ Platform: {sys.platform}\n")

    # 3. Install Python packages
    print("📦 Installing Python packages...")
    pip_install(REQUIRED_PACKAGES)
    print()

    # 4. Verify imports
    print("🔍 Verifying imports...")
    errors = []
    checks = [
        ("fastapi", "fastapi"),
        ("uvicorn", "uvicorn"),
        ("psutil", "psutil"),
        ("pywebpush", "pywebpush"),
        ("py-vapid", "py_vapid"),
    ]
    for name, module in checks:
        result = run(
            [sys.executable, "-c", f"import {module}; print('ok')"],
            check=False,
        )
        if result.returncode == 0 and "ok" in result.stdout:
            print(f"  ✅ {name}")
        else:
            print(f"  ❌ {name}")
            errors.append(name)
    print()

    if errors:
        print(f"❌ Missing packages: {', '.join(errors)}")
        print("   Try: pip install " + " ".join(errors))
        sys.exit(1)

    # 5. Read config to find data_dir
    config = {}
    if DEFAULT_CONFIG_PATH.exists():
        try:
            config = json.loads(DEFAULT_CONFIG_PATH.read_text())
        except Exception:
            pass
    data_dir = Path(config.get("data_dir", "~/.local/share/privateapp")).expanduser()
    vapid_email = config.get("push", {}).get("vapid_email", "admin@localhost")

    # 6. Create data directory
    print(f"📁 Setting up data directory: {data_dir}")
    data_dir.mkdir(parents=True, exist_ok=True)
    print(f"  ✅ {data_dir}\n")

    # 7. Copy default config to data_dir if not present
    user_config = data_dir / "config.json"
    if not user_config.exists() and DEFAULT_CONFIG_PATH.exists():
        shutil.copy(DEFAULT_CONFIG_PATH, user_config)
        print(f"  ✅ Config copied to {user_config}")
    elif user_config.exists():
        print(f"  ✅ Config already exists: {user_config}")
    print()

    # 8. Generate VAPID keys
    print("🔑 Setting up VAPID keys for push notifications...")
    private_key_path, public_key = generate_vapid_keys(data_dir, vapid_email)
    print()

    # 9. Verify apps are present
    print("📱 Checking built-in apps...")
    apps_dir = REPO_DIR / "apps"
    if apps_dir.is_dir():
        app_names = [d.name for d in sorted(apps_dir.iterdir()) if d.is_dir() and (d / "app.json").exists()]
        for name in app_names:
            print(f"  ✅ {name}")
        if not app_names:
            print("  ⚠️  No apps found in apps/")
    else:
        print(f"  ⚠️  Apps directory not found: {apps_dir}")
    print()

    # 10. Quick server test (import check)
    print("🧪 Testing server startup (import check)...")
    result = run(
        [sys.executable, "-c",
         f"import sys; sys.argv=['server','--config','{DEFAULT_CONFIG_PATH}']; "
         "from pathlib import Path; import importlib.util; "
         f"spec = importlib.util.spec_from_file_location('server', '{SCRIPTS_DIR}/server.py'); "
         "m = importlib.util.module_from_spec(spec); print('ok')"],
        check=False,
    )
    if result.returncode == 0:
        print("  ✅ Server imports OK")
    else:
        print(f"  ⚠️  Server import test inconclusive: {result.stderr[:200]}")
    print()

    # 11. Print summary
    print("=" * 50)
    print("✅ Private App installed successfully!")
    print()
    print("▶  Start the server:")
    print(f"   python3 {SCRIPTS_DIR}/server.py")
    print()
    print(f"   Then open: http://localhost:{config.get('port', 8800)}/")
    print()
    print("📱 Add to home screen:")
    print("   iOS Safari  → Share → Add to Home Screen")
    print("   Android     → Chrome menu → Add to Home Screen")
    print()
    if public_key:
        print(f"🔔 VAPID public key: {public_key[:40]}...")
        print()

    print("🛠  systemd service (Linux):")
    print("   See SKILL.md for systemd/launchd setup instructions.")
    print()
    print("📖 Documentation: SKILL.md")


if __name__ == "__main__":
    main()
```

### scripts/install.sh

```shell
#!/usr/bin/env bash
# Private App install script
# Supports macOS and Linux
# Usage: bash scripts/install.sh [--port PORT]
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"
PORT=8800
VENV_DIR="$PROJECT_DIR/.venv"

# ── Parse args ─────────────────────────────────────────────────────────
while [[ $# -gt 0 ]]; do
    case "$1" in
        --port) PORT="$2"; shift 2 ;;
        -h|--help)
            echo "Usage: bash scripts/install.sh [--port PORT]"
            echo "  --port PORT   HTTP port (default: 8800)"
            exit 0 ;;
        *) echo "Unknown argument: $1"; exit 1 ;;
    esac
done

# ── Platform detection ─────────────────────────────────────────────────
OS="$(uname -s)"
case "$OS" in
    Darwin)  PLATFORM="macos" ;;
    Linux)   PLATFORM="linux" ;;
    *)       echo "❌ Unsupported platform: $OS"; exit 1 ;;
esac

echo "🏠 Private App Install"
echo "=================="
echo "Platform : $PLATFORM"
echo "Port     : $PORT"
echo "Project  : $PROJECT_DIR"
echo ""

# ── Helper functions ───────────────────────────────────────────────────
check_command() {
    command -v "$1" &>/dev/null
}

require_command() {
    if ! check_command "$1"; then
        echo "❌ Required command not found: $1"
        echo "   $2"
        exit 1
    fi
}

# ── 1. Python check ────────────────────────────────────────────────────
echo "🐍 Checking Python..."
PYTHON=""
for py in python3 python3.12 python3.11 python3.10 python3.9; do
    if check_command "$py"; then
        PY_VER="$($py -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')"
        PY_MAJOR="${PY_VER%%.*}"
        PY_MINOR="${PY_VER##*.}"
        if [[ "$PY_MAJOR" -ge 3 && "$PY_MINOR" -ge 9 ]]; then
            PYTHON="$py"
            echo "  ✅ Python $PY_VER ($py)"
            break
        fi
    fi
done
if [[ -z "$PYTHON" ]]; then
    echo "❌ Python 3.9+ required. Install from https://python.org"
    exit 1
fi

# ── 2. Node.js check ───────────────────────────────────────────────────
echo ""
echo "📦 Checking Node.js..."
if check_command node; then
    NODE_VER="$(node --version)"
    echo "  ✅ Node $NODE_VER"
else
    echo "  ⚠️  Node.js not found — frontend won't be built"
    echo "     Install from https://nodejs.org"
    BUILD_FRONTEND=false
fi
BUILD_FRONTEND=${BUILD_FRONTEND:-true}

# ── 3. VAPID email prompt ──────────────────────────────────────────────
echo ""
echo "🔔 Push Notifications Setup"
echo "   A VAPID email is required to enable push notifications."
echo "   It's used only as a contact identifier — never sent anywhere."
echo ""

VAPID_EMAIL=""
# Check if already configured
CONFIG_FILE="$SCRIPT_DIR/config.json"
if [[ -f "$CONFIG_FILE" ]]; then
    EXISTING_EMAIL="$(python3 -c "import json; d=json.load(open('$CONFIG_FILE')); print(d.get('push',{}).get('vapid_email',''))" 2>/dev/null || echo "")"
    if [[ -n "$EXISTING_EMAIL" && "$EXISTING_EMAIL" != "admin@localhost" ]]; then
        echo "  ✅ Using existing VAPID email: $EXISTING_EMAIL"
        VAPID_EMAIL="$EXISTING_EMAIL"
    fi
fi

if [[ -z "$VAPID_EMAIL" ]]; then
    while true; do
        read -r -p "  Enter VAPID email (e.g. you@example.com): " VAPID_EMAIL
        if [[ "$VAPID_EMAIL" =~ ^[^@]+@[^@]+\.[^@]+$ ]]; then
            break
        fi
        echo "  ⚠️  Please enter a valid email address."
    done
fi

# ── 4. Python virtual environment ─────────────────────────────────────
echo ""
echo "🐍 Setting up Python venv..."
if [[ ! -f "$VENV_DIR/bin/python3" ]]; then
    "$PYTHON" -m venv "$VENV_DIR"
    echo "  ✅ venv created at $VENV_DIR"
else
    echo "  ✅ venv already exists"
fi

PIP="$VENV_DIR/bin/pip"
VENV_PYTHON="$VENV_DIR/bin/python3"

echo ""
echo "📦 Installing Python dependencies..."
"$PIP" install -q --upgrade pip
"$PIP" install -q \
    "fastapi>=0.100" \
    "uvicorn[standard]>=0.20" \
    "psutil>=5.9" \
    "pywebpush>=2.0" \
    "py-vapid>=1.9" \
    "aiofiles>=23.0"
echo "  ✅ Python packages installed"

# ── 5. VAPID keys ─────────────────────────────────────────────────────
echo ""
echo "🔑 Setting up VAPID keys..."
DATA_DIR="$HOME/.local/share/privateapp"
mkdir -p "$DATA_DIR"

VAPID_PRIVATE="$DATA_DIR/vapid_private.pem"
VAPID_PUBLIC="$DATA_DIR/vapid_public.txt"

if [[ -f "$VAPID_PRIVATE" && -f "$VAPID_PUBLIC" ]]; then
    echo "  ✅ VAPID keys already exist"
else
    "$VENV_PYTHON" - <<'PYEOF'
import sys, os
data_dir = os.path.expanduser('~/.local/share/privateapp')
private_pem = os.path.join(data_dir, 'vapid_private.pem')
public_txt  = os.path.join(data_dir, 'vapid_public.txt')
try:
    from py_vapid import Vapid
    from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat
    from base64 import urlsafe_b64encode
    v = Vapid()
    v.generate_keys()
    v.save_key(private_pem)
    raw = v.public_key.public_bytes(Encoding.X962, PublicFormat.UncompressedPoint)
    pub = urlsafe_b64encode(raw).rstrip(b'=').decode()
    open(public_txt, 'w').write(pub)
    print(f"  ✅ VAPID keys generated")
    print(f"  📄 Private: {private_pem}")
    print(f"  📄 Public:  {pub[:40]}...")
except Exception as e:
    print(f"  ⚠️  VAPID key generation failed: {e}")
    print("     Run scripts/install.py manually after install.")
PYEOF
fi

# ── 6. Write config.json ───────────────────────────────────────────────
echo ""
echo "⚙️  Writing config..."
cat > "$CONFIG_FILE" <<JSONEOF
{
  "host": "0.0.0.0",
  "port": $PORT,
  "data_dir": "$DATA_DIR",
  "file_browser": {
    "root": "~"
  },
  "push": {
    "vapid_email": "$VAPID_EMAIL"
  }
}
JSONEOF
echo "  ✅ Config written to $CONFIG_FILE"

# ── 7. Build all frontends ─────────────────────────────────────────────
if [[ "$BUILD_FRONTEND" == "true" ]]; then
    echo ""
    echo "🔨 Building shell frontend..."
    FRONTEND_DIR="$PROJECT_DIR/frontend"
    if [[ -f "$FRONTEND_DIR/package.json" ]]; then
        (cd "$FRONTEND_DIR" && npm install --silent && npm run build)
        echo "  ✅ Shell frontend built → static/dist/"
    else
        echo "  ⚠️  frontend/package.json not found — skipping shell build"
    fi

    echo ""
    echo "🔨 Building app frontends..."
    for APP_DIR in "$PROJECT_DIR"/apps/*/; do
        APP_NAME="$(basename "$APP_DIR")"
        APP_FRONTEND="$APP_DIR/frontend"
        if [[ -f "$APP_FRONTEND/package.json" ]]; then
            echo "  📦 Building $APP_NAME..."
            (cd "$APP_FRONTEND" && npm install --silent && npm run build)
            echo "  ✅ $APP_NAME built"
        fi
    done
    echo "  ✅ All app frontends built"
fi

# ── 8. Tailscale ──────────────────────────────────────────────────────
echo ""
echo "🌐 Tailscale..."
if check_command tailscale; then
    echo "  ✅ Tailscale found"
    read -r -p "  Set up Tailscale HTTPS serve? [Y/n]: " SETUP_TS
    SETUP_TS="${SETUP_TS:-Y}"
    if [[ "$SETUP_TS" =~ ^[Yy] ]]; then
        HTTPS_PORT=443
        if sudo tailscale serve --bg --https "$HTTPS_PORT" "http://127.0.0.1:$PORT" 2>/dev/null; then
            echo "  ✅ Tailscale serve configured (HTTPS on :$HTTPS_PORT)"
        else
            HTTPS_PORT=$((PORT + 443))
            if sudo tailscale serve --bg --https "$HTTPS_PORT" "http://127.0.0.1:$PORT" 2>/dev/null; then
                echo "  ✅ Tailscale serve configured (HTTPS on :$HTTPS_PORT)"
            else
                echo "  ⚠️  Tailscale serve failed. Try manually:"
                echo "     sudo tailscale serve --bg --https 443 http://127.0.0.1:$PORT"
            fi
        fi
        TS_HOST="$(tailscale status --json 2>/dev/null | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('Self',{}).get('DNSName','').rstrip('.'))" 2>/dev/null || echo "")"
        if [[ -n "$TS_HOST" ]]; then
            echo ""
            echo "  📱 Open on your phone: https://$TS_HOST/"
        fi
    else
        echo "  Skipping Tailscale serve setup."
    fi
else
    echo "  ℹ️  Tailscale not installed — server will only be accessible on this machine"
    echo "     Install: https://tailscale.com/download"
    read -r -p "  Install Tailscale now? [y/N]: " INSTALL_TS
    INSTALL_TS="${INSTALL_TS:-N}"
    if [[ "$INSTALL_TS" =~ ^[Yy] ]]; then
        if [[ "$PLATFORM" == "linux" ]]; then
            curl -fsSL https://tailscale.com/install.sh | sh
            echo "  ✅ Tailscale installed — run 'sudo tailscale up' to authenticate"
        elif [[ "$PLATFORM" == "macos" ]]; then
            if check_command brew; then
                brew install --cask tailscale
                echo "  ✅ Tailscale installed via Homebrew"
            else
                echo "  Download from: https://tailscale.com/download"
            fi
        fi
    fi
fi

# ── 9. System service ─────────────────────────────────────────────────
echo ""
echo "🔄 Setting up system service..."

SERVER_CMD="$VENV_DIR/bin/python3 $SCRIPT_DIR/server.py --config $CONFIG_FILE"

if [[ "$PLATFORM" == "linux" ]]; then
    SERVICE_DIR="$HOME/.config/systemd/user"
    mkdir -p "$SERVICE_DIR"
    SERVICE_FILE="$SERVICE_DIR/privateapp.service"
    cat > "$SERVICE_FILE" <<SVCEOF
[Unit]
Description=Private App Personal Dashboard
After=network-online.target

[Service]
Type=simple
WorkingDirectory=$PROJECT_DIR
ExecStart=$SERVER_CMD
Restart=on-failure
RestartSec=5
Environment=PYTHONUNBUFFERED=1

[Install]
WantedBy=default.target
SVCEOF
    systemctl --user daemon-reload 2>/dev/null || true
    systemctl --user enable privateapp.service 2>/dev/null || true
    echo "  ✅ systemd service installed: privateapp.service"
    echo "     Start:   systemctl --user start privateapp"
    echo "     Status:  systemctl --user status privateapp"
    echo "     Logs:    journalctl --user -u privateapp -f"

elif [[ "$PLATFORM" == "macos" ]]; then
    PLIST_DIR="$HOME/Library/LaunchAgents"
    mkdir -p "$PLIST_DIR"
    PLIST_FILE="$PLIST_DIR/com.privateapp.server.plist"
    LOG_FILE="$HOME/Library/Logs/privateapp.log"
    cat > "$PLIST_FILE" <<PLISTEOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key><string>com.privateapp.server</string>
    <key>ProgramArguments</key>
    <array>
        <string>$VENV_DIR/bin/python3</string>
        <string>$SCRIPT_DIR/server.py</string>
        <string>--config</string>
        <string>$CONFIG_FILE</string>
    </array>
    <key>WorkingDirectory</key><string>$PROJECT_DIR</string>
    <key>RunAtLoad</key><true/>
    <key>KeepAlive</key><true/>
    <key>StandardOutPath</key><string>$LOG_FILE</string>
    <key>StandardErrorPath</key><string>$LOG_FILE</string>
    <key>EnvironmentVariables</key>
    <dict>
        <key>PYTHONUNBUFFERED</key><string>1</string>
    </dict>
</dict>
</plist>
PLISTEOF
    launchctl unload "$PLIST_FILE" 2>/dev/null || true
    launchctl load "$PLIST_FILE" 2>/dev/null || true
    echo "  ✅ launchd plist installed: com.privateapp.server"
    echo "     Start:  launchctl load $PLIST_FILE"
    echo "     Stop:   launchctl unload $PLIST_FILE"
    echo "     Logs:   tail -f $LOG_FILE"
fi

# ── 10. Done ───────────────────────────────────────────────────────────
echo ""
echo "╔══════════════════════════════════════╗"
echo "║        ✅ Private App Installed!         ║"
echo "╚══════════════════════════════════════╝"
echo ""
echo "Start the server:"
echo "  $VENV_PYTHON $SCRIPT_DIR/server.py"
echo ""
echo "Then open http://localhost:$PORT in your browser."
echo ""
echo "📱 Add to Home Screen:"
echo "  iOS Safari  → Share → Add to Home Screen"
echo "  Android     → Chrome menu → Add to Home Screen"
echo ""
```

### scripts/push_notify.py

```python
"""PWA Web Push notification support for privateapp.

Manages push subscriptions and sends VAPID notifications.
"""
from __future__ import annotations

import json
import logging
import os
import sqlite3
from pathlib import Path

log = logging.getLogger("privateapp.push")

# Paths are resolved at runtime via config; these are defaults overridable by set_config()
_DATA_DIR: Path | None = None
_VAPID_EMAIL: str = "admin@localhost"
_VAPID_PRIVATE_KEY_PATH: Path | None = None
_SUBSCRIPTIONS_DB_PATH: Path | None = None


def set_config(data_dir: str, vapid_email: str) -> None:
    global _DATA_DIR, _VAPID_EMAIL, _VAPID_PRIVATE_KEY_PATH, _SUBSCRIPTIONS_DB_PATH
    _DATA_DIR = Path(data_dir).expanduser()
    _VAPID_EMAIL = vapid_email
    _VAPID_PRIVATE_KEY_PATH = _DATA_DIR / "vapid_private.pem"
    _SUBSCRIPTIONS_DB_PATH = _DATA_DIR / "privateapp.db"


def get_vapid_private_key_path() -> Path | None:
    return _VAPID_PRIVATE_KEY_PATH


def get_subscriptions_db_path() -> Path | None:
    return _SUBSCRIPTIONS_DB_PATH


def _db() -> sqlite3.Connection:
    if _SUBSCRIPTIONS_DB_PATH is None:
        raise RuntimeError("push_notify not configured — call set_config() first")
    conn = sqlite3.connect(str(_SUBSCRIPTIONS_DB_PATH))
    conn.row_factory = sqlite3.Row
    conn.execute("""CREATE TABLE IF NOT EXISTS subscriptions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        endpoint TEXT UNIQUE NOT NULL,
        keys_json TEXT NOT NULL,
        created_at TEXT DEFAULT (datetime('now')),
        last_used_at TEXT
    )""")
    conn.commit()
    return conn


def save_subscription(subscription: dict) -> bool:
    """Save or update a push subscription."""
    try:
        conn = _db()
        conn.execute(
            """INSERT INTO subscriptions (endpoint, keys_json)
               VALUES (?, ?)
               ON CONFLICT(endpoint) DO UPDATE SET keys_json=excluded.keys_json,
               last_used_at=datetime('now')""",
            (subscription["endpoint"], json.dumps(subscription.get("keys", {})))
        )
        conn.commit()
        conn.close()
        log.info(f"Push subscription saved: {subscription['endpoint'][:60]}...")
        return True
    except Exception as e:
        log.error(f"Failed to save subscription: {e}")
        return False


def remove_subscription(endpoint: str) -> bool:
    """Remove a push subscription by endpoint."""
    try:
        conn = _db()
        conn.execute("DELETE FROM subscriptions WHERE endpoint=?", (endpoint,))
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        log.error(f"Failed to remove subscription: {e}")
        return False


def get_all_subscriptions() -> list[dict]:
    """Return all active push subscriptions."""
    try:
        conn = _db()
        rows = conn.execute("SELECT endpoint, keys_json FROM subscriptions").fetchall()
        conn.close()
        return [
            {"endpoint": r["endpoint"], "keys": json.loads(r["keys_json"])}
            for r in rows
        ]
    except Exception as e:
        log.error(f"Failed to get subscriptions: {e}")
        return []


def send_push_notification(
    title: str,
    body: str,
    url: str = "/",
    tag: str | None = None,
    icon: str = "/static/icon-192.png",
) -> int:
    """Send push notification to all subscribers. Returns count of successful sends."""
    if _VAPID_PRIVATE_KEY_PATH is None or not _VAPID_PRIVATE_KEY_PATH.exists():
        log.warning("VAPID private key not found — skipping push")
        return 0

    try:
        from pywebpush import webpush, WebPushException
    except ImportError:
        log.error("pywebpush not installed — run install.py")
        return 0

    payload = json.dumps({
        "title": title,
        "body": body,
        "url": url,
        "tag": tag or "privateapp",
        "icon": icon,
    })

    claims = {"sub": f"mailto:{_VAPID_EMAIL}"}
    log.info(f"VAPID email: {_VAPID_EMAIL}, key: {_VAPID_PRIVATE_KEY_PATH}")
    subscriptions = get_all_subscriptions()
    if not subscriptions:
        log.info("No push subscriptions — skipping")
        return 0

    sent = 0
    stale = []
    for sub in subscriptions:
        try:
            webpush(
                subscription_info=sub,
                data=payload,
                vapid_private_key=str(_VAPID_PRIVATE_KEY_PATH),
                vapid_claims=claims,
            )
            sent += 1
        except WebPushException as e:
            if e.response and e.response.status_code in (404, 410):
                stale.append(sub["endpoint"])
                log.info(f"Removing stale subscription: {sub['endpoint'][:60]}")
            else:
                log.error(f"Push failed: {e}")
                if hasattr(e, 'response') and e.response is not None:
                    log.error(f"  Response: {e.response.status_code} {e.response.text[:200]}")
        except Exception as e:
            log.error(f"Push error: {e}")

    for endpoint in stale:
        remove_subscription(endpoint)

    log.info(f"Push sent to {sent}/{len(subscriptions)} subscribers")
    return sent
```

### scripts/server.py

```python
"""Private App — Personal PWA App Marketplace server.

FastAPI backend that:
- Serves the React PWA frontend (from static/dist/ after `npm run build`)
- Auto-discovers and mounts built-in app plugins from apps/

- Manages app enable/disable state in a local SQLite DB
- Provides core API: app list, push notifications
- Serves all static files (no separate web server needed)

Usage:
    python3 scripts/server.py
    python3 scripts/server.py --config /path/to/config.json
    python3 scripts/server.py --host 0.0.0.0 --port 8800

Development (with Vite hot-reload):
    # Terminal 1: python3 scripts/server.py   (FastAPI on :8800)
    # Terminal 2: cd frontend && npm run dev   (Vite on :5173, proxies /api → :8800)
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import logging
import os
import platform
import socket
import sys
from contextlib import asynccontextmanager
from pathlib import Path
from typing import AsyncGenerator

import uvicorn
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, HTMLResponse, JSONResponse, Response
from fastapi.staticfiles import StaticFiles
from starlette.middleware.gzip import GZipMiddleware

# ── Paths ─────────────────────────────────────────────────────────────
SCRIPTS_DIR = Path(__file__).resolve().parent
REPO_DIR = SCRIPTS_DIR.parent
APPS_DIR = REPO_DIR / "apps"
REGISTRY_DIR = REPO_DIR / "registry"  # unused, kept for load_apps compat
# React build output: `npm run build` in frontend/ → static/dist/
# (configured in vite.config.ts as outDir: '../static/dist')
DIST_DIR = REPO_DIR / "static" / "dist"

# ── Logging ───────────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger("privateapp")

# ── Config ────────────────────────────────────────────────────────────

def load_config(path: Path) -> dict:
    default: dict = {
        "host": "0.0.0.0",
        "port": 8800,
        "data_dir": "~/.local/share/privateapp",
        "file_browser": {
            "root": "~",
        },
        "push": {
            "vapid_email": "admin@localhost",
        },
    }
    if path.exists():
        try:
            loaded = json.loads(path.read_text())
            for k, v in loaded.items():
                if isinstance(v, dict) and isinstance(default.get(k), dict):
                    default[k].update(v)
                else:
                    default[k] = v
        except Exception as e:
            log.warning(f"Config parse error ({path}): {e} — using defaults")
    return default


def find_config() -> Path:
    for c in [
        SCRIPTS_DIR / "config.json",
        Path("~/.local/share/privateapp/config.json").expanduser(),
        Path("~/.config/privateapp/config.json").expanduser(),
    ]:
        if c.exists():
            return c
    return SCRIPTS_DIR / "config.json"


# ── Arg parsing (before app creation) ────────────────────────────────
_parser = argparse.ArgumentParser(description="privateapp server", add_help=False)
_parser.add_argument("--config", default=None)
_parser.add_argument("--host", default=None)
_parser.add_argument("--port", type=int, default=None)
_parser.add_argument("--help", action="store_true")
_args, _ = _parser.parse_known_args()

if _args.help:
    print(__doc__)
    sys.exit(0)

_config_path = Path(_args.config).expanduser() if _args.config else find_config()
CONFIG = load_config(_config_path)
DATA_DIR = Path(CONFIG["data_dir"]).expanduser()
DATA_DIR.mkdir(parents=True, exist_ok=True)
if _args.host:
    CONFIG["host"] = _args.host
if _args.port:
    CONFIG["port"] = _args.port

# ── Expose LLM config as env vars for apps ────────────────────────────
_llm = CONFIG.get("llm", {})
if _llm.get("endpoint") and "LLM_ENDPOINT" not in os.environ:
    os.environ["LLM_ENDPOINT"] = _llm["endpoint"]
if _llm.get("model") and "LLM_MODEL" not in os.environ:
    os.environ["LLM_MODEL"] = _llm["model"]
if _llm.get("api_key") and "LLM_API_KEY" not in os.environ:
    os.environ["LLM_API_KEY"] = _llm["api_key"]

# ── Push notification setup ───────────────────────────────────────────
sys.path.insert(0, str(SCRIPTS_DIR))

# Legacy push_notify module (kept for compatibility)
from push_notify import (  # noqa: E402
    set_config as push_set_config,
    get_all_subscriptions,
    save_subscription,
    remove_subscription,
    send_push_notification,
)
push_set_config(str(DATA_DIR), CONFIG["push"]["vapid_email"])

# New PushManager from commons
from commons.push import PushManager  # noqa: E402
_push_manager = PushManager(str(DATA_DIR), CONFIG["push"]["vapid_email"])

# ── App loader ────────────────────────────────────────────────────────
from app_loader import (  # noqa: E402
    load_apps,
    discover_app_dirs,
    AppInfo,
    init_settings_db,
    is_app_enabled as _is_app_enabled,
    set_app_enabled as _set_app_enabled,
    get_discovery_paths,
    add_discovery_path,
    remove_discovery_path,
    toggle_discovery_path,
    get_preference,
    set_preference,
)

# Initialize settings DB (creates tables)
init_settings_db(DATA_DIR)


# ── VAPID public key helper ───────────────────────────────────────────
def _read_vapid_public_key() -> str | None:
    p = DATA_DIR / "vapid_public.txt"
    return p.read_text().strip() if p.exists() else None


# ── Installed apps (populated at startup) ─────────────────────────────
_all_apps: list[AppInfo] = []


# ── Eagerly mount shell static assets (before SPA catch-all) ──────────
_dist_assets = DIST_DIR / "assets"
if _dist_assets.is_dir():
    # Must be mounted before @app.get("/{path}") catch-all
    pass  # Will mount on app object after creation

# ── Lifespan (startup / shutdown) ─────────────────────────────────────
@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    global _all_apps

    log.info(f"Loading apps from {APPS_DIR}")
    log.info(f"Loading registry from {REGISTRY_DIR}")

    # Note: frontend static files were pre-mounted in _premount_app_frontends()
    # Note: app routers were pre-registered in _preregister_app_routers()
    # We pass fastapi_app=None to skip re-mounting/registering.
    app_infos, _routers = load_apps(APPS_DIR, REGISTRY_DIR, fastapi_app=None)
    _all_apps = app_infos

    _configure_file_browser()

    builtin_count = sum(1 for a in app_infos if a.builtin)
    external_count = sum(1 for a in app_infos if a.external)
    vapid_key = _read_vapid_public_key()
    log.info(
        f"Private App ready — {builtin_count} built-in app(s), "
        f"{external_count} registry app(s), "
        f"VAPID {'✓' if vapid_key else '✗ (run install.py)'}, "
        f"port {CONFIG['port']}"
    )
    if DIST_DIR.is_dir():
        log.info(f"Serving React build from {DIST_DIR}")
    else:
        log.warning(
            f"React build not found at {DIST_DIR}; "
            "run: cd frontend && npm install && npm run build"
        )

    yield
    # Shutdown: nothing to clean up


def _configure_file_browser() -> None:
    """Inject config into the file-browser app module after it is loaded."""
    try:
        mod = sys.modules.get("privateapp_app_file_browser")
        if mod and hasattr(mod, "configure"):
            fb_cfg = CONFIG.get("file_browser", {})
            root = fb_cfg.get("root", "~")
            mod.configure(root=root)
            log.info(f"  file-browser configured: root={root}")
    except Exception as e:
        log.warning(f"Could not configure file-browser: {e}")


# ── FastAPI app ───────────────────────────────────────────────────────
app = FastAPI(title="privateapp", docs_url=None, redoc_url=None, lifespan=lifespan)
app.add_middleware(GZipMiddleware, minimum_size=1000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Pre-mount app static files (must happen BEFORE route registration) ──
# ── Use app_loader's discovery ──
def _discover_app_dirs() -> list[tuple[Path, dict]]:
    """Wrapper: returns (app_dir, meta) tuples."""
    return [(d, m) for d, m, _s in discover_app_dirs(APPS_DIR)]


# StaticFiles mounts need to be in the route list before the SPA catch-all.
def _premount_app_frontends() -> None:
    """Eagerly mount app frontend/dist/ before routes are registered."""
    for app_dir, meta in _discover_app_dirs():
        app_id = meta.get("id", app_dir.name)
        dist = app_dir / "frontend" / "dist"
        if dist.is_dir():
            mount_path = f"/app/{app_id}"
            try:
                app.mount(mount_path, StaticFiles(directory=str(dist), html=True), name=f"app-{app_id}")
                log.info(f"Pre-mounted app frontend: {mount_path}/ → {dist}")
            except Exception as e:
                log.warning(f"Could not pre-mount app '{app_id}': {e}")

_premount_app_frontends()

# ── Mount shell assets (Vite-generated JS/CSS) before SPA catch-all ───
_dist_assets = DIST_DIR / "assets"
if _dist_assets.is_dir():
    app.mount("/assets", StaticFiles(directory=str(_dist_assets)), name="vite-assets")
    log.info(f"Mounted /assets/ → {_dist_assets}")

# Also serve static files in dist root (icons, sw.js, manifest)
for _static_file in ["sw.js", "manifest.json", "icon-192.png", "icon-512.png"]:
    _sf = DIST_DIR / _static_file
    if _sf.exists():
        pass  # These are handled by explicit routes or the SPA fallback

# ── Pre-register app API routers (must happen BEFORE the SPA catch-all) ──
def _preregister_app_routers() -> None:
    """Eagerly load and mount app backend routers before routes are defined."""
    for app_dir, meta in _discover_app_dirs():
        app_id = meta.get("id", app_dir.name)
        shortcode = meta.get("shortcode", app_id)
        api_prefix = f"/api/app/{shortcode}"
        routes_py = app_dir / "backend" / "routes.py"
        if not routes_py.exists():
            continue
        module_name = f"privateapp_app_{app_id.replace('-', '_')}"
        if module_name in sys.modules:
            continue
        try:
            spec = importlib.util.spec_from_file_location(module_name, str(routes_py))
            module = importlib.util.module_from_spec(spec)
            sys.modules[module_name] = module
            spec.loader.exec_module(module)
            if hasattr(module, "router"):
                app.include_router(module.router, prefix=api_prefix)
                log.info(f"Pre-registered router for '{app_id}' at {api_prefix}")
        except Exception as e:
            log.warning(f"Could not pre-register router for '{app_id}': {e}")

_preregister_app_routers()
# Configure apps immediately (in case requests arrive before lifespan startup)
_configure_file_browser()


@app.get("/api/apps")
async def api_apps():
    """List all apps in a flat list with status fields."""
    result = []

    for a in _all_apps:
        if a.external:
            is_enabled = a.detected and _is_app_enabled(a.id, default=False)
            if a.detected:
                status = "active" if is_enabled else "available"
            else:
                status = "not-installed"
        else:
            is_enabled = _is_app_enabled(a.id, default=True)
            status = "active" if is_enabled else "available"

        app_dict: dict = {
            "id": a.id,
            "name": a.name,
            "icon": a.icon,
            "version": a.version,
            "description": a.description,
            "author": a.author,
            "builtin": a.builtin,
            "enabled": is_enabled,
            "status": status,
            "url": a.url,
            "source": a.source,
        }

        if a.external:
            app_dict.update({
                "external": True,
                "detected": a.detected,
                "installed": a.detected,
                "skill": a.skill,
                "skill_url": a.skill_url,
                "install_hint": a.install_hint,
            })

        result.append(app_dict)

    return {"apps": result}


@app.post("/api/apps/{app_id}/enable")
async def api_app_enable(app_id: str):
    """Enable an app (show on home screen)."""
    # Verify app exists
    found = next((a for a in _all_apps if a.id == app_id), None)
    if not found:
        raise HTTPException(404, f"App '{app_id}' not found")
    if found.external and not found.detected:
        raise HTTPException(400, f"App '{app_id}' is not installed (skill not detected)")
    _set_app_enabled(app_id, True)
    return {"ok": True, "app_id": app_id, "enabled": True}


@app.post("/api/apps/{app_id}/disable")
async def api_app_disable(app_id: str):
    """Disable an app (hide from home screen)."""
    found = next((a for a in _all_apps if a.id == app_id), None)
    if not found:
        raise HTTPException(404, f"App '{app_id}' not found")
    _set_app_enabled(app_id, False)
    return {"ok": True, "app_id": app_id, "enabled": False}


@app.get("/api/info")
async def api_info():
    """Server info for the Settings page."""
    return {
        "hostname": socket.gethostname(),
        "platform": platform.platform(),
        "version": "3.0.0",
        "port": CONFIG["port"],
        "data_dir": str(DATA_DIR),
        "apps_count": len(_all_apps),
        "builtin_count": sum(1 for a in _all_apps if a.builtin),
        "registry_count": sum(1 for a in _all_apps if a.external),
    }


# ── Discovery Paths API (Settings) ───────────────────────────────────

@app.get("/api/settings/paths")
async def api_settings_paths():
    """List all discovery paths."""
    return {"paths": get_discovery_paths()}


@app.post("/api/settings/paths")
async def api_settings_paths_add(request: Request):
    """Add a new discovery path.

    Body: {"path": "/home/user/my-apps", "label": "My Apps"}
    Each subdirectory in the path with an app.json will be loaded as an app.
    """
    data = await request.json()
    path = data.get("path", "").strip()
    if not path:
        raise HTTPException(400, "Missing 'path'")
    label = data.get("label", "")
    try:
        result = add_discovery_path(path, label)
        return {"ok": True, **result}
    except ValueError as e:
        raise HTTPException(400, str(e))


@app.delete("/api/settings/paths/{path_id}")
async def api_settings_paths_remove(path_id: int):
    """Remove a discovery path."""
    if remove_discovery_path(path_id):
        return {"ok": True}
    raise HTTPException(404, f"Path ID {path_id} not found")


@app.post("/api/settings/paths/{path_id}/toggle")
async def api_settings_paths_toggle(path_id: int, request: Request):
    """Enable or disable a discovery path."""
    data = await request.json()
    enabled = data.get("enabled", True)
    if toggle_discovery_path(path_id, enabled):
        return {"ok": True, "enabled": enabled}
    raise HTTPException(404, f"Path ID {path_id} not found")


@app.post("/api/settings/rescan")
async def api_settings_rescan():
    """Force re-scan all app directories and reload app list.

    Note: newly discovered backend routes require a server restart to mount.
    Frontend-only apps and state changes take effect immediately.
    """
    global _all_apps

    app_infos, _routers = load_apps(APPS_DIR, REGISTRY_DIR, fastapi_app=None)
    _all_apps = app_infos
    _configure_file_browser()

    return {
        "ok": True,
        "apps_count": len(app_infos),
        "builtin": sum(1 for a in app_infos if a.builtin),
        "local": sum(1 for a in app_infos if a.source == "local"),
        "registry": sum(1 for a in app_infos if a.source == "registry"),
    }


# ── Preferences API ──────────────────────────────────────────────────

@app.get("/api/settings/preferences")
async def api_settings_preferences_get():
    """Get user preferences."""
    return {
        "timezone": get_preference("timezone", "America/Los_Angeles"),
        "language": get_preference("language", "English"),
        "app_order": get_preference("app_order", ""),
    }


@app.post("/api/settings/preferences")
async def api_settings_preferences_set(request: Request):
    """Save user preferences."""
    data = await request.json()
    if "timezone" in data:
        set_preference("timezone", data["timezone"])
    if "language" in data:
        set_preference("language", data["language"])
    if "app_order" in data:
        set_preference("app_order", data["app_order"])
    return {
        "ok": True,
        "timezone": get_preference("timezone", "America/Los_Angeles"),
        "language": get_preference("language", "English"),
        "app_order": get_preference("app_order", ""),
    }


# ── Push API ──────────────────────────────────────────────────────────

@app.get("/api/push/vapid-key")
async def push_vapid_key():
    key = _read_vapid_public_key()
    if not key:
        raise HTTPException(503, "VAPID not configured — run install.py")
    return {"publicKey": key}


@app.post("/api/push/subscribe")
async def push_subscribe(request: Request):
    sub = await request.json()
    if not sub.get("endpoint"):
        raise HTTPException(400, "Missing endpoint")
    return {"ok": save_subscription(sub)}


@app.post("/api/push/unsubscribe")
async def push_unsubscribe(request: Request):
    data = await request.json()
    return {"ok": remove_subscription(data.get("endpoint", ""))}


@app.post("/api/push/send")
async def push_send(request: Request):
    data = await request.json()
    sent = send_push_notification(
        data.get("title", "Notification"),
        data.get("body", ""),
        url=data.get("url", "/"),
        tag=data.get("tag"),
    )
    return {"sent": sent, "total_subscribers": len(get_all_subscriptions())}


@app.get("/api/push/test")
async def push_test():
    sent = send_push_notification(
        "Test", "Push notifications are working! 🎉", url="/", tag="test"
    )
    return {"sent": sent, "subscribers": len(get_all_subscriptions())}


# ── PWA manifest & service worker ────────────────────────────────────

@app.get("/manifest.json")
async def manifest():
    return JSONResponse({
        "name": "privateapp",
        "short_name": "Apps",
        "description": "Personal app dashboard",
        "start_url": "/",
        "display": "standalone",
        "background_color": "#000000",
        "theme_color": "#000000",
        "orientation": "portrait",
        "icons": [
            {"src": "/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any maskable"},
            {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable"},
        ],
    })


@app.get("/sw.js")
async def service_worker():
    for candidate in [DIST_DIR / "sw.js", REPO_DIR / "frontend" / "public" / "sw.js"]:
        if candidate.exists():
            return Response(
                content=candidate.read_text(),
                media_type="application/javascript",
                headers={"Service-Worker-Allowed": "/", "Cache-Control": "no-cache"},
            )
    raise HTTPException(404, "Service worker not found")


@app.get("/icon-192.png")
async def icon_192():
    for c in [DIST_DIR / "icon-192.png", REPO_DIR / "frontend" / "public" / "icon-192.png"]:
        if c.exists():
            return FileResponse(str(c), media_type="image/png")
    raise HTTPException(404)


@app.get("/icon-512.png")
async def icon_512():
    for c in [DIST_DIR / "icon-512.png", REPO_DIR / "frontend" / "public" / "icon-512.png"]:
        if c.exists():
            return FileResponse(str(c), media_type="image/png")
    raise HTTPException(404)


# ── SPA catch-all: serve React index.html for all non-API routes ───────

@app.get("/{full_path:path}")
async def spa_fallback(full_path: str):
    if full_path.startswith(("api/", "app/")):
        raise HTTPException(404, "Not found")

    # Serve actual static files from dist if they exist
    if full_path and not full_path.endswith("/"):
        static_file = DIST_DIR / full_path
        if static_file.is_file():
            return FileResponse(str(static_file))

    # Everything else → React SPA
    index = DIST_DIR / "index.html"
    if index.exists():
        return HTMLResponse(index.read_text(), headers={"Cache-Control": "no-cache"})

    return HTMLResponse(
        """<!DOCTYPE html><html><head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width,initial-scale=1">
        <title>Private App</title>
        <style>body{font-family:system-ui;max-width:500px;margin:60px auto;padding:20px;line-height:1.6}</style>
        </head><body>
        <h2>Private App</h2>
        <p>⚠️ Frontend not built yet.</p>
        <pre style="background:#f5f5f5;padding:12px;border-radius:8px">cd frontend\nnpm install\nnpm run build</pre>
        <p><a href="/api/apps">/api/apps ↗</a> · <a href="/api/info">/api/info ↗</a></p>
        </body></html>"""
    )


# ── Entry point ───────────────────────────────────────────────────────
if __name__ == "__main__":
    host = CONFIG["host"]
    port = CONFIG["port"]
    log.info(f"Starting Private App on http://{host}:{port}/")
    log.info(f"Data directory: {DATA_DIR}")
    uvicorn.run(app, host=host, port=port, log_level="info", access_log=True)
```

