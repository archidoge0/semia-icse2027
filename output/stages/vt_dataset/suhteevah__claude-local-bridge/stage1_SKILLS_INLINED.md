---
name: claude-local-bridge
version: 0.1.0
summary: Access local repos from Claude on your phone via approval-gated MCP bridge
tags:
  - mcp
  - file-access
  - remote-development
  - code-bridge
  - approval-gating
  - developer-tools
author: suhteevah
repository: https://github.com/suhteevah/claude-local-bridge
license: MIT
install:
  - pip install -r requirements.txt
env: []
---

# Claude Local Bridge

Access your local repos from Claude on your phone. Secure MCP bridge server with approval gating.

## What it does

Runs a local MCP server (over SSE) that gives Claude access to your files — but only after you explicitly approve each request from a real-time dashboard.

## Tools

- **browse_files** — List workspace file tree (no approval needed)
- **request_file_access** — Request approval to read/write files (blocks until you decide)
- **read_file** — Read an approved file's contents
- **write_file** — Write to an approved file
- **list_approvals** — See all current approvals
- **revoke_approval** — Revoke access
- **view_audit_log** — View access history

## Quick Start

```bash
git clone https://github.com/suhteevah/claude-local-bridge.git
cd claude-local-bridge
pip install -r requirements.txt
python -m app.main --roots ~/projects
```

Then connect Claude to `http://localhost:9120/mcp/sse`

## Security

- Sandboxed to whitelisted directories only
- Extension blocklist (.env, .pem, .key, etc.)
- Path traversal prevention
- Bearer token auth
- Every file access requires human approval
- Full audit trail

## Remote Access

Use Tailscale (free), Cloudflare Tunnel (free), or NetBird (FOSS) to access from your phone. See [tunnel.md](https://github.com/suhteevah/claude-local-bridge/blob/main/tunnel.md).

## [Additional Markdown]

### README.md

# Claude Local Bridge

Access your local repos from Claude on your phone. No more being chained to your PC.

A secure bridge server that lets Claude (web, mobile, desktop) read and write files on your machine through an approval-gated MCP server. Every file access requires your explicit OK — nothing touches disk without you saying so.

```
┌──────────────────┐                          ┌────────────────────────┐
│  Claude Mobile   │    tunnel / LAN / VPN    │  Claude Local Bridge   │
│  Claude Web      │ ◄──────────────────────► │  (your PC)             │
│  Claude Desktop  │      MCP over SSE        │                        │
└──────────────────┘                          └──────────┬─────────────┘
                                                         │
                                               ┌─────────▼──────────┐
                                               │   Approval Gate    │
                                               │  (you approve each │
                                               │   file via dashboard│
                                               │   or phone)        │
                                               └─────────┬──────────┘
                                                         │
                                               ┌─────────▼──────────┐
                                               │   Local Files      │
                                               │  (sandboxed to     │
                                               │   workspace roots) │
                                               └────────────────────┘
```

## Features

- **MCP Server** — 7 tools Claude can call: browse, read, write, request access, list/revoke approvals, view audit log
- **Approval Gate** — every file read/write blocks until you approve via the dashboard
- **Real-time Dashboard** — industrial-themed web UI for managing approvals, browsing files, viewing audit logs
- **Sandboxed** — only directories you whitelist are accessible
- **Token Auth** — bearer token generated at startup for pairing
- **Audit Trail** — every access logged with timestamp, action, path, and outcome
- **WebSocket** — live push notifications for approval requests
- **Tunnel-ready** — works with Tailscale, Cloudflare Tunnel, NetBird, or any reverse proxy

## Quick Start

```bash
# Clone and install
git clone https://github.com/suhteevah/claude-local-bridge.git
cd claude-local-bridge
pip install -r requirements.txt

# Start the bridge (expose your project directories)
python -m app.main --roots ~/projects ~/code
```

The server starts and prints:

```
🔗 Bridge Ready
  HTTP API:   http://127.0.0.1:9120
  MCP (SSE):  http://127.0.0.1:9120/mcp/sse
  Dashboard:  http://127.0.0.1:9120/
  Token:      a1b2c3d4e5f6...
```

## Connect Claude

### Claude Desktop / Claude Code

Add to your MCP settings (`claude_desktop_config.json` or `.claude/settings.json`):

```json
{
  "mcpServers": {
    "local-bridge": {
      "url": "http://localhost:9120/mcp/sse"
    }
  }
}
```

### Claude Mobile (via tunnel)

Set up a tunnel (see [tunnel.md](tunnel.md)) so your phone can reach the server, then use the tunnel URL as the MCP endpoint.

**Quickest option** (no account needed):

```bash
# In a second terminal
cloudflared tunnel --url http://localhost:9120
# Gives you: https://random-words.trycloudflare.com
# Use: https://random-words.trycloudflare.com/mcp/sse
```

## MCP Tools

| Tool | Description |
|------|-------------|
| `browse_files` | List the workspace file tree (no approval needed) |
| `request_file_access` | Request approval to read/write — blocks until you decide |
| `read_file` | Read a file (requires active READ approval) |
| `write_file` | Write to a file (requires active WRITE approval) |
| `list_approvals` | See all current approvals and their status |
| `revoke_approval` | Revoke an existing approval |
| `view_audit_log` | View the access history |

### How it works

1. Claude calls `browse_files` to see your project structure
2. Claude calls `request_file_access` with a reason ("I need to read src/main.py to fix the bug")
3. **Your dashboard shows the request** — you approve or deny
4. If approved, Claude can now `read_file` or `write_file` within the approved scope
5. Everything is logged in the audit trail

## Dashboard

The built-in web dashboard at `http://localhost:9120/` lets you:

- **Approve/deny** access requests in real-time (WebSocket-powered)
- **Browse** your workspace file tree
- **View** the full audit log with filtering
- **Monitor** server status and active approvals
- **Revoke** approvals at any time

Mobile-friendly design — manage approvals from your phone while Claude works.

## HTTP API

The full REST API is also available for custom integrations:

| Method | Path | Auth | Description |
|--------|------|------|-------------|
| `GET` | `/health` | No | Server status and config |
| `GET` | `/files/tree` | Token | Directory tree listing |
| `GET` | `/files/read?path=...` | Token | Read file contents |
| `PUT` | `/files/write` | Token | Write file contents |
| `POST` | `/approvals/request` | Token | Request file access (blocking) |
| `GET` | `/approvals/` | No | List all approvals |
| `GET` | `/approvals/pending` | No | List pending requests |
| `POST` | `/approvals/{id}/decide` | No | Approve or deny |
| `DELETE` | `/approvals/{id}` | No | Revoke approval |
| `GET` | `/audit/` | No | Recent audit entries |
| `GET` | `/audit/path?path=...` | No | Audit for specific path |
| `WS` | `/ws/approvals` | No | Real-time approval WebSocket |

## Tunnel Options

See [tunnel.md](tunnel.md) for detailed setup guides. Summary:

| Solution | FOSS | Cost | Best For |
|----------|------|------|----------|
| **Tailscale** | Client: BSD-3 / [Headscale](https://github.com/juanfont/headscale) = full FOSS | Free | Personal phone access |
| **Cloudflare Tunnel** | Client: Apache 2.0 | Free | Sharing with others, public URL |
| **NetBird** | Full FOSS (BSD-3) | Free self-hosted | Full FOSS purity |
| **FRP** | Apache 2.0 | Free (needs VPS) | Self-hosted everything |

## CLI Options

```
python -m app.main --roots DIR [DIR ...] [OPTIONS]

Options:
  --roots           Workspace directories to expose (required, multiple allowed)
  --host            Bind address (default: 127.0.0.1, use 0.0.0.0 for LAN/tunnel)
  --port            Port number (default: 9120)
  --max-file-size-mb  Max file size limit in MB (default: 10)
```

## Security

- **Sandboxed roots** — only directories you explicitly pass via `--roots` are accessible
- **Extension blocklist** — `.env`, `.pem`, `.key`, `.p12`, `.pfx`, `.secret` are always blocked
- **Path traversal prevention** — `../` attacks are caught and rejected
- **Bearer token auth** — API endpoints require the token generated at startup
- **Approval gating** — every file read/write needs explicit human approval
- **Backup on write** — automatic `.bak` file created before any overwrite
- **Audit logging** — full trail of every access attempt (successful or not)

## Project Structure

```
claude-local-bridge/
├── app/
│   ├── main.py              # Entry point, FastAPI + MCP setup
│   ├── mcp/
│   │   └── server.py        # MCP tools (browse, read, write, approve...)
│   ├── middleware/
│   │   └── auth.py          # Bearer token authentication
│   ├── models/
│   │   └── schemas.py       # Pydantic models and enums
│   ├── routers/
│   │   ├── approvals.py     # Approval CRUD endpoints
│   │   ├── audit.py         # Audit log endpoints
│   │   ├── files.py         # File read/write endpoints
│   │   └── ws.py            # WebSocket for real-time approvals
│   └── services/
│       ├── approval_service.py  # Approval state management
│       ├── audit_service.py     # In-memory audit log
│       └── file_service.py      # Sandboxed file operations
├── dashboard/
│   ├── index.html           # Dashboard shell
│   ├── style.css            # Industrial console theme
│   └── bridge.js            # API client + WebSocket
├── requirements.txt
├── tunnel.md                # Tunnel setup guide
└── README.md
```

## License

MIT

### tunnel.md

# Tunnel Setup Guide

Access your Claude Local Bridge from anywhere — phone, tablet, or another machine.

---

## Option 1: Tailscale (Recommended for personal use)

**What:** Encrypted WireGuard mesh VPN. Your phone and PC join the same private network.
**Cost:** Free for up to 100 devices.
**FOSS:** Client is BSD-3 licensed. For fully FOSS, use [Headscale](https://github.com/juanfont/headscale) as the control server.

### Setup

1. Install Tailscale on your PC: https://tailscale.com/download
2. Install Tailscale on your phone (iOS/Android)
3. Sign in with the same account on both
4. Start the bridge binding to all interfaces:
   ```bash
   python -m app.main --roots /your/projects --host 0.0.0.0
   ```
5. From your phone browser, go to: `http://<your-pc-tailscale-ip>:9120`
   - Find the IP: run `tailscale ip -4` on your PC

### With Headscale (fully FOSS)

If you want zero proprietary components, self-host [Headscale](https://github.com/juanfont/headscale) on a VPS and point your Tailscale clients at it.

---

## Option 2: Cloudflare Tunnel (Best for sharing with others)

**What:** Gives you a public HTTPS URL that routes to your localhost.
**Cost:** Free tier. No credit card needed.
**FOSS:** `cloudflared` client is Apache 2.0.

### Quick start (no account needed)

```bash
# Install cloudflared
# Windows: winget install cloudflare.cloudflared
# Mac: brew install cloudflared
# Linux: See https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/downloads/

# Start a quick tunnel (gives you a random URL)
cloudflared tunnel --url http://localhost:9120
```

This prints a URL like `https://random-words.trycloudflare.com` — open it on your phone.

### Persistent named tunnel (with account)

```bash
cloudflared tunnel login
cloudflared tunnel create bridge
cloudflared tunnel route dns bridge bridge.yourdomain.com
cloudflared tunnel run --url http://localhost:9120 bridge
```

---

## Option 3: NetBird (Fully FOSS alternative)

**What:** Open-source WireGuard mesh VPN, similar to Tailscale.
**Cost:** Free self-hosted. Managed free tier also available.
**FOSS:** BSD-3-Clause. Entire stack is open source.

### Setup

1. Install: https://netbird.io/install
2. Sign up / self-host the management server
3. Connect both devices: `netbird up`
4. Start bridge with `--host 0.0.0.0` and access via NetBird IP

---

## Option 4: FRP (Fast Reverse Proxy)

**What:** Self-hosted reverse proxy tunneling. Requires a VPS.
**Cost:** Free (you need a VPS though, ~$3-5/month).
**FOSS:** Apache 2.0.
**Repo:** https://github.com/fatedier/frp

### Setup

On your VPS (frps.ini):
```ini
[common]
bind_port = 7000
vhost_http_port = 80
```

On your PC (frpc.ini):
```ini
[common]
server_addr = your-vps-ip
server_port = 7000

[bridge]
type = http
local_port = 9120
custom_domains = bridge.yourdomain.com
```

---

## Security Notes

- **Always use the bearer token** — anyone with the URL can browse your files without it
- **Approval gating** prevents file reads/writes without your explicit OK
- **For public tunnels:** consider adding IP allowlists or basic auth in front
- **Tailscale/NetBird** are inherently private — only your devices see the traffic
- **Cloudflare Tunnel** is publicly accessible — protect with Cloudflare Access (free) for extra security


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "suhteevah",
  "slug": "claude-local-bridge",
  "displayName": "Claude Local Bridge",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771053353691,
    "commit": "https://github.com/openclaw/skills/commit/87d0574f52e444c67349925601886be6905757fb"
  },
  "history": []
}
```

### app/__init__.py

```python
```

### app/__main__.py

```python
from app.main import main

main()
```

### app/main.py

```python
"""Claude Local Bridge — main entry point.

Usage:
    python -m app.main --roots ~/projects ~/code
    python -m app.main --roots . --port 9120
"""

from __future__ import annotations

import argparse
import pathlib
import sys

import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.middleware.auth import set_token
from app.models.schemas import BridgeConfig
from app.routers import approvals, audit, files, ws
from app.services.approval_service import ApprovalService
from app.services.audit_service import AuditService
from app.services.file_service import FileService


def create_app(config: BridgeConfig) -> FastAPI:
    app = FastAPI(
        title="Claude Local Bridge",
        description="Secure local API for Claude mobile app to access code files with approval gating.",
        version="0.1.0",
    )

    # CORS — allow Claude mobile / web to connect
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # Lock down in production
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # ── Services ──────────────────────────────────────────────────────────
    approval_svc = ApprovalService()
    file_svc = FileService(config)
    audit_svc = AuditService()

    # ── Auth ──────────────────────────────────────────────────────────────
    set_token(config.token)

    # ── Wire up HTTP routers ─────────────────────────────────────────────
    files.init(file_svc, approval_svc, audit_svc)
    approvals.init(
        approval_svc,
        file_svc,
        audit_svc,
        notify_callback=ws.broadcast_approval_request,
    )
    audit.init(audit_svc)
    ws.init(approval_svc)

    app.include_router(files.router)
    app.include_router(approvals.router)
    app.include_router(audit.router)
    app.include_router(ws.router)

    # ── MCP Server (mounted on /mcp) ────────────────────────────────────
    try:
        from app.mcp.server import mcp as mcp_server, init as mcp_init

        mcp_init(
            file_svc=file_svc,
            approval_svc=approval_svc,
            audit_svc=audit_svc,
            notify_callback=ws.broadcast_approval_request,
        )

        # Mount the MCP SSE app as a sub-application
        mcp_app = mcp_server.sse_app()
        app.mount("/mcp", mcp_app)

    except ImportError as e:
        import logging
        logging.getLogger("bridge").warning(
            f"MCP server not available (missing deps?): {e}. "
            "Install with: pip install 'mcp[cli]>=1.2.0'"
        )

    # ── Health ────────────────────────────────────────────────────────────
    @app.get("/health", tags=["system"])
    async def health():
        return {
            "status": "ok",
            "workspace_roots": config.workspace_roots,
            "version": "0.1.0",
            "mcp_endpoint": f"http://{config.host}:{config.port}/mcp/sse",
        }

    # ── Dashboard static files (must be last — catch-all mount) ─────────
    dashboard_dir = pathlib.Path(__file__).resolve().parent.parent / "dashboard"
    if dashboard_dir.is_dir():
        app.mount("/", StaticFiles(directory=str(dashboard_dir), html=True), name="dashboard")

    # Store config on app for reference
    app.state.config = config

    return app


def parse_args() -> BridgeConfig:
    parser = argparse.ArgumentParser(description="Claude Local Bridge API")
    parser.add_argument(
        "--roots",
        nargs="+",
        required=True,
        help="Workspace root directories to expose",
    )
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=9120)
    parser.add_argument("--max-file-size-mb", type=int, default=10)
    args = parser.parse_args()

    return BridgeConfig(
        workspace_roots=args.roots,
        host=args.host,
        port=args.port,
        max_file_size_mb=args.max_file_size_mb,
    )


def main():
    config = parse_args()
    app = create_app(config)

    mcp_port = config.port
    mcp_url = f"http://{config.host}:{mcp_port}/mcp/sse"

    # Pretty startup banner
    try:
        from rich.console import Console
        from rich.panel import Panel

        console = Console()
        console.print(Panel.fit(
            f"[bold green]Claude Local Bridge[/bold green]\n\n"
            f"  HTTP API:   http://{config.host}:{config.port}\n"
            f"  MCP (SSE):  {mcp_url}\n"
            f"  Dashboard:  http://{config.host}:{config.port}/\n"
            f"  Roots:      {', '.join(config.workspace_roots)}\n"
            f"  Token:      [bold yellow]{config.token}[/bold yellow]\n\n"
            f"[dim]Add this MCP config to your claude_desktop_config.json:[/dim]\n"
            f'[dim]{{"mcpServers": {{"local-bridge": {{"url": "{mcp_url}"}}}}}}[/dim]',
            title="🔗 Bridge Ready",
            border_style="blue",
        ))
    except ImportError:
        print(f"\n=== Claude Local Bridge ===")
        print(f"  HTTP API:  http://{config.host}:{config.port}")
        print(f"  MCP (SSE): {mcp_url}")
        print(f"  Dashboard: http://{config.host}:{config.port}/")
        print(f"  Token:     {config.token}")
        print(f"  Roots:     {', '.join(config.workspace_roots)}\n")

    uvicorn.run(app, host=config.host, port=config.port, log_level="info")


if __name__ == "__main__":
    main()
```

### app/mcp/__init__.py

```python
"""MCP (Model Context Protocol) server for Claude Local Bridge."""
```

### app/mcp/server.py

```python
"""MCP Server for Claude Local Bridge.

Exposes local file operations as MCP tools with approval gating.
Runs alongside the FastAPI HTTP server, sharing the same services.

Uses the FastMCP library for protocol handling.
Transport: SSE (Server-Sent Events) for remote access from Claude web/mobile.
"""

from __future__ import annotations

import asyncio
import json
import logging
from typing import Any, Optional

from mcp.server.fastmcp import FastMCP

from app.models.schemas import (
    AccessLevel,
    ApprovalRequest,
    ApprovalScope,
    ApprovalStatus,
    AuditAction,
    FileWriteRequest,
)
from app.services.approval_service import ApprovalService
from app.services.audit_service import AuditService
from app.services.file_service import FileService

logger = logging.getLogger("bridge.mcp")

# ── FastMCP instance ─────────────────────────────────────────────────────────

mcp = FastMCP(
    "Claude Local Bridge",
    instructions=(
        "Bridge to a developer's local workspace. You can browse, read, and "
        "write files — but EVERY file access requires explicit approval from "
        "the workspace owner first. Always request approval before reading or "
        "writing. Approvals are scoped: file, directory, or directory_shallow. "
        "Check existing approvals before making redundant requests."
    ),
)

# ── Service references (set by init()) ────────────────────────────────────────

_file_svc: Optional[FileService] = None
_approval_svc: Optional[ApprovalService] = None
_audit_svc: Optional[AuditService] = None
_notify_callback = None


def init(
    file_svc: FileService,
    approval_svc: ApprovalService,
    audit_svc: AuditService,
    notify_callback=None,
):
    """Wire up services. Called once from main.py before the server starts."""
    global _file_svc, _approval_svc, _audit_svc, _notify_callback
    _file_svc = file_svc
    _approval_svc = approval_svc
    _audit_svc = audit_svc
    _notify_callback = notify_callback


# ═════════════════════════════════════════════════════════════════════════════
#  TOOLS
# ═════════════════════════════════════════════════════════════════════════════


@mcp.tool()
async def browse_files(
    path: Optional[str] = None,
    depth: int = 3,
) -> str:
    """Browse the workspace file tree.

    Returns a directory listing showing files and folders in the connected
    workspace. No approval is needed to browse — this only shows names and
    structure, not file contents.

    Args:
        path: Subdirectory to list (omit to list all workspace roots).
        depth: How many levels deep to traverse (1-10, default 3).
    """
    depth = max(1, min(10, depth))

    def checker(p: str) -> bool:
        return _approval_svc.is_approved(p, AccessLevel.READ)

    try:
        nodes = _file_svc.list_tree(
            root_path=path, max_depth=depth, approved_checker=checker
        )
    except PermissionError as e:
        return f"Error: {e}"

    _audit_svc.log(AuditAction.LIST, path or "<all roots>")
    return _format_tree(nodes)


@mcp.tool()
async def request_file_access(
    path: str,
    scope: str = "file",
    access: str = "read",
    reason: str = "",
    ttl_minutes: int = 60,
) -> str:
    """Request approval to access a file or directory.

    The workspace owner must approve before you can read or write.
    This call BLOCKS until the owner approves, denies, or it times out (5 min).

    Args:
        path: File or directory path to request access for.
        scope: "file" for a single file, "directory" for recursive access,
               or "directory_shallow" for one level only.
        access: "read", "write", or "read_write".
        reason: Explain WHY you need access (shown to the workspace owner).
        ttl_minutes: Auto-expire the approval after N minutes (default 60).
    """
    # Validate enums
    try:
        scope_enum = ApprovalScope(scope)
    except ValueError:
        return f"Error: invalid scope '{scope}'. Use: file, directory, directory_shallow"
    try:
        access_enum = AccessLevel(access)
    except ValueError:
        return f"Error: invalid access '{access}'. Use: read, write, read_write"

    # Resolve path
    try:
        resolved = str(_file_svc.resolve_and_validate(path))
    except PermissionError as e:
        return f"Error: {e}"

    # Check if already approved
    existing = _approval_svc.get_approval_for(resolved, access_enum)
    if existing:
        return (
            f"Already approved! Approval {existing.id} covers this path.\n"
            f"  Scope: {existing.scope.value}\n"
            f"  Access: {existing.access.value}\n"
            f"  Expires: {existing.expires_at or 'never'}"
        )

    # Create request
    req = ApprovalRequest(
        path=path,
        scope=scope_enum,
        access=access_enum,
        reason=reason,
        ttl_minutes=ttl_minutes,
    )
    approval = _approval_svc.create_request(req, resolved)
    _audit_svc.log(AuditAction.APPROVAL_REQUESTED, resolved, detail=reason)

    # Notify dashboard
    if _notify_callback:
        try:
            await _notify_callback(approval)
        except Exception:
            pass

    # Wait for decision
    try:
        result = await _approval_svc.wait_for_decision(approval.id, timeout=300)
    except asyncio.TimeoutError:
        return (
            "Timed out — the workspace owner did not respond within 5 minutes.\n"
            "Try again, or ask them to open the dashboard."
        )

    if result.status == ApprovalStatus.APPROVED:
        return (
            f"Approved! You now have {result.access.value} access.\n"
            f"  Path: {result.resolved_path}\n"
            f"  Scope: {result.scope.value}\n"
            f"  Expires: {result.expires_at or 'never'}\n"
            f"  Approval ID: {result.id}"
        )
    else:
        return f"Denied. The workspace owner declined access to {path}."


@mcp.tool()
async def read_file(path: str) -> str:
    """Read the contents of a file.

    Requires an active READ approval. If you don't have one, use
    request_file_access first.

    Args:
        path: Path to the file to read.
    """
    try:
        resolved = str(_file_svc.resolve_and_validate(path))
    except PermissionError as e:
        return f"Error: {e}"

    if not _approval_svc.is_approved(resolved, AccessLevel.READ):
        _audit_svc.log(
            AuditAction.READ, resolved, detail="DENIED — no approval", success=False
        )
        return (
            f"No active read approval for {path}.\n"
            f"Use request_file_access to get approval first."
        )

    try:
        result = _file_svc.read_file(path)
    except FileNotFoundError as e:
        return f"Error: {e}"
    except ValueError as e:
        return f"Error: {e}"

    _audit_svc.log(AuditAction.READ, resolved)

    header = f"── {result.path} ({result.size} bytes"
    if result.language:
        header += f", {result.language}"
    header += ") ──"

    return f"{header}\n{result.content}"


@mcp.tool()
async def write_file(
    path: str,
    content: str,
    create_if_missing: bool = False,
    backup: bool = True,
) -> str:
    """Write content to a file.

    Requires an active WRITE or READ_WRITE approval. If you don't have one,
    use request_file_access first.

    Args:
        path: Path to the file to write.
        content: The full content to write.
        create_if_missing: Create the file if it doesn't exist (default False).
        backup: Create a .bak backup before overwriting (default True).
    """
    try:
        resolved = str(_file_svc.resolve_and_validate(path))
    except PermissionError as e:
        return f"Error: {e}"

    if not _approval_svc.is_approved(resolved, AccessLevel.WRITE):
        _audit_svc.log(
            AuditAction.WRITE, resolved, detail="DENIED — no approval", success=False
        )
        return (
            f"No active write approval for {path}.\n"
            f"Use request_file_access with access='write' first."
        )

    req = FileWriteRequest(
        path=path, content=content, create_if_missing=create_if_missing, backup=backup
    )
    try:
        result = _file_svc.write_file(req)
    except (FileNotFoundError, PermissionError) as e:
        return f"Error: {e}"

    _audit_svc.log(
        AuditAction.WRITE, resolved, detail=f"{result.bytes_written} bytes"
    )

    msg = f"Wrote {result.bytes_written} bytes to {result.path}"
    if result.backup_path:
        msg += f"\nBackup saved: {result.backup_path}"
    return msg


@mcp.tool()
async def list_approvals(include_expired: bool = False) -> str:
    """List all current approvals.

    Shows which files/directories are approved, pending, or denied.

    Args:
        include_expired: Include expired and revoked approvals (default False).
    """
    all_approvals = _approval_svc.list_all(include_expired=include_expired)

    if not all_approvals:
        return "No approvals found. Use request_file_access to request access."

    lines = [f"{'ID':<14} {'Status':<10} {'Access':<12} {'Scope':<18} Path"]
    lines.append("─" * 80)

    for a in all_approvals:
        lines.append(
            f"{a.id:<14} {a.status.value:<10} {a.access.value:<12} "
            f"{a.scope.value:<18} {a.resolved_path}"
        )

    return "\n".join(lines)


@mcp.tool()
async def revoke_approval(approval_id: str) -> str:
    """Revoke an existing approval.

    After revoking, you'll need to request access again.

    Args:
        approval_id: The approval ID to revoke (from list_approvals).
    """
    try:
        approval = _approval_svc.revoke(approval_id)
    except KeyError:
        return f"Error: Approval '{approval_id}' not found."

    _audit_svc.log(AuditAction.APPROVAL_REVOKED, approval.resolved_path)
    return f"Revoked approval {approval_id} for {approval.resolved_path}."


@mcp.tool()
async def view_audit_log(limit: int = 50, path: Optional[str] = None) -> str:
    """View the audit log of all file access events.

    Shows who accessed what, when, and whether it succeeded.

    Args:
        limit: Max entries to return (default 50).
        path: Filter to a specific file path (optional).
    """
    if path:
        entries = _audit_svc.for_path(path, limit)
    else:
        entries = _audit_svc.recent(limit)

    if not entries:
        return "No audit entries yet."

    lines = [f"{'Time':<22} {'Action':<22} {'OK':<5} Path"]
    lines.append("─" * 90)

    for e in entries:
        ts = e.timestamp.strftime("%Y-%m-%d %H:%M:%S")
        ok = "yes" if e.success else "NO"
        lines.append(f"{ts:<22} {e.action.value:<22} {ok:<5} {e.path}")
        if e.detail:
            lines.append(f"{'':>22} └─ {e.detail}")

    return "\n".join(lines)


# ═════════════════════════════════════════════════════════════════════════════
#  RESOURCES
# ═════════════════════════════════════════════════════════════════════════════


@mcp.resource("bridge://status")
async def bridge_status() -> str:
    """Current bridge server status and configuration."""
    roots = [str(r) for r in _file_svc.roots] if _file_svc else []
    all_approvals = _approval_svc.list_all() if _approval_svc else []
    pending = [a for a in all_approvals if a.status == ApprovalStatus.PENDING]
    active = [a for a in all_approvals if a.status == ApprovalStatus.APPROVED]

    return json.dumps({
        "server": "Claude Local Bridge",
        "workspace_roots": roots,
        "pending_approvals": len(pending),
        "active_approvals": len(active),
        "total_audit_entries": len(_audit_svc.recent(5000)) if _audit_svc else 0,
    }, indent=2)


# ═════════════════════════════════════════════════════════════════════════════
#  HELPERS
# ═════════════════════════════════════════════════════════════════════════════


def _format_tree(nodes: list, indent: int = 0) -> str:
    """Format FileNode list into a readable tree string."""
    lines = []
    for node in nodes:
        prefix = "  " * indent
        if node.is_dir:
            approved_mark = " [approved]" if node.approved else ""
            lines.append(f"{prefix}📁 {node.name}/{approved_mark}")
            if node.children:
                lines.append(_format_tree(node.children, indent + 1))
        else:
            size_str = f" ({node.size} B)" if node.size is not None else ""
            approved_mark = " ✓" if node.approved else ""
            lines.append(f"{prefix}📄 {node.name}{size_str}{approved_mark}")
    return "\n".join(lines)
```

### app/middleware/__init__.py

```python
from .auth import require_token, set_token
```

### app/middleware/auth.py

```python
"""Bearer token authentication middleware."""

from __future__ import annotations

from fastapi import Depends, HTTPException, Security, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

_bearer = HTTPBearer()

# Will be set at startup from config
_valid_token: str = ""


def set_token(token: str) -> None:
    global _valid_token
    _valid_token = token


async def require_token(
    creds: HTTPAuthorizationCredentials = Security(_bearer),
) -> str:
    """Dependency — rejects requests without a valid bearer token."""
    if creds.credentials != _valid_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing bearer token",
        )
    return creds.credentials
```

### app/models/__init__.py

```python
from .schemas import *
```

### app/models/schemas.py

```python
"""Data models for the Claude Local Bridge API."""

from __future__ import annotations

import uuid
from datetime import datetime
from enum import Enum
from pathlib import Path
from typing import Optional

from pydantic import BaseModel, Field


# ── Enums ─────────────────────────────────────────────────────────────────────

class ApprovalScope(str, Enum):
    FILE = "file"
    DIRECTORY = "directory"            # recursive
    DIRECTORY_SHALLOW = "directory_shallow"  # single level only


class ApprovalStatus(str, Enum):
    PENDING = "pending"
    APPROVED = "approved"
    DENIED = "denied"
    REVOKED = "revoked"
    EXPIRED = "expired"


class AccessLevel(str, Enum):
    READ = "read"
    WRITE = "write"
    READ_WRITE = "read_write"


class AuditAction(str, Enum):
    READ = "read"
    WRITE = "write"
    LIST = "list"
    APPROVAL_REQUESTED = "approval_requested"
    APPROVAL_GRANTED = "approval_granted"
    APPROVAL_DENIED = "approval_denied"
    APPROVAL_REVOKED = "approval_revoked"


# ── Approval Models ───────────────────────────────────────────────────────────

class ApprovalRequest(BaseModel):
    """Inbound request from Claude to access a file or directory."""
    path: str = Field(..., description="Absolute or workspace-relative path")
    scope: ApprovalScope = ApprovalScope.FILE
    access: AccessLevel = AccessLevel.READ
    reason: str = Field("", description="Why Claude needs access (shown to user)")
    ttl_minutes: Optional[int] = Field(
        60, description="Auto-expire approval after N minutes (null = permanent)"
    )


class Approval(BaseModel):
    """A stored approval record."""
    id: str = Field(default_factory=lambda: uuid.uuid4().hex[:12])
    path: str
    resolved_path: str = ""
    scope: ApprovalScope
    access: AccessLevel
    status: ApprovalStatus = ApprovalStatus.PENDING
    reason: str = ""
    created_at: datetime = Field(default_factory=datetime.utcnow)
    resolved_at: Optional[datetime] = None
    expires_at: Optional[datetime] = None
    file_patterns: list[str] = Field(
        default_factory=list,
        description="Glob patterns to restrict within a directory approval, e.g. ['*.py', '*.js']",
    )


class ApprovalDecision(BaseModel):
    """User's response to an approval request."""
    approved: bool
    file_patterns: list[str] = Field(
        default_factory=list,
        description="Optionally restrict directory approval to specific patterns",
    )
    ttl_minutes: Optional[int] = None  # Override the requested TTL


# ── File Models ───────────────────────────────────────────────────────────────

class FileNode(BaseModel):
    """Single node in a file tree listing."""
    name: str
    path: str
    is_dir: bool
    size: Optional[int] = None
    modified: Optional[datetime] = None
    children: list[FileNode] = Field(default_factory=list)
    approved: bool = False


class FileReadResponse(BaseModel):
    path: str
    content: str
    size: int
    encoding: str = "utf-8"
    modified: datetime
    language: Optional[str] = None  # Detected language hint


class FileWriteRequest(BaseModel):
    path: str
    content: str
    create_if_missing: bool = False
    backup: bool = True  # Create .bak before overwriting


class FileWriteResponse(BaseModel):
    path: str
    bytes_written: int
    backup_path: Optional[str] = None


# ── Audit Models ──────────────────────────────────────────────────────────────

class AuditEntry(BaseModel):
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    action: AuditAction
    path: str
    detail: str = ""
    success: bool = True


# ── Config ────────────────────────────────────────────────────────────────────

class BridgeConfig(BaseModel):
    """Runtime configuration."""
    workspace_roots: list[str] = Field(
        default_factory=list,
        description="Directories the bridge is allowed to serve files from",
    )
    host: str = "127.0.0.1"
    port: int = 9120
    token: str = Field(default_factory=lambda: uuid.uuid4().hex)
    max_file_size_mb: int = 10
    default_ttl_minutes: int = 60
    denied_extensions: list[str] = Field(
        default_factory=lambda: [".env", ".pem", ".key", ".p12", ".pfx", ".secret"]
    )
```

### app/routers/__init__.py

```python
from . import files, approvals, audit, ws
```

### app/routers/approvals.py

```python
"""Approval management endpoints.

Claude requests approval → user is notified (via WS or polling) → user approves/denies.
"""

from __future__ import annotations

import asyncio

from fastapi import APIRouter, Depends, HTTPException, Query, status

from app.middleware.auth import require_token
from app.models.schemas import (
    Approval,
    ApprovalDecision,
    ApprovalRequest,
    ApprovalStatus,
    AuditAction,
)
from app.services.approval_service import ApprovalService
from app.services.audit_service import AuditService
from app.services.file_service import FileService

router = APIRouter(prefix="/approvals", tags=["approvals"])

_approval_svc: ApprovalService = None  # type: ignore
_file_svc: FileService = None  # type: ignore
_audit_svc: AuditService = None  # type: ignore

# Callback for notifying the local UI (terminal or web dashboard)
_notify_callback = None


def init(
    approval_svc: ApprovalService,
    file_svc: FileService,
    audit_svc: AuditService,
    notify_callback=None,
):
    global _approval_svc, _file_svc, _audit_svc, _notify_callback
    _approval_svc = approval_svc
    _file_svc = file_svc
    _audit_svc = audit_svc
    _notify_callback = notify_callback


# ── Claude-facing (token-protected) ──────────────────────────────────────────

@router.post("/request", response_model=Approval, dependencies=[Depends(require_token)])
async def request_approval(req: ApprovalRequest, wait: bool = Query(True)):
    """Claude requests access to a file or directory.

    If wait=true (default), the call blocks until the user decides or timeout.
    If wait=false, returns immediately with status=PENDING.
    """
    try:
        resolved = str(_file_svc.resolve_and_validate(req.path))
    except PermissionError as e:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(e))

    # Check if already approved
    existing = _approval_svc.get_approval_for(resolved, req.access)
    if existing:
        return existing

    approval = _approval_svc.create_request(req, resolved)
    _audit_svc.log(AuditAction.APPROVAL_REQUESTED, resolved, detail=req.reason)

    # Notify local user
    if _notify_callback:
        await _notify_callback(approval)

    if not wait:
        return approval

    # Block until user decides (5 min timeout)
    try:
        resolved_approval = await _approval_svc.wait_for_decision(approval.id, timeout=300)
        return resolved_approval
    except asyncio.TimeoutError:
        raise HTTPException(
            status_code=status.HTTP_408_REQUEST_TIMEOUT,
            detail="Approval request timed out — user did not respond within 5 minutes",
        )


# ── User-facing (local dashboard, no token needed for localhost) ─────────────

@router.get("/", response_model=list[Approval])
async def list_approvals(include_expired: bool = Query(False)):
    """List all approval records."""
    return _approval_svc.list_all(include_expired=include_expired)


@router.get("/pending", response_model=list[Approval])
async def list_pending():
    """List only pending approval requests awaiting user decision."""
    return [
        a for a in _approval_svc.list_all() if a.status == ApprovalStatus.PENDING
    ]


@router.post("/{approval_id}/decide", response_model=Approval)
async def decide_approval(approval_id: str, decision: ApprovalDecision):
    """User approves or denies an access request."""
    try:
        approval = _approval_svc.resolve(approval_id, decision)
    except KeyError:
        raise HTTPException(status_code=404, detail="Approval not found")

    action = (
        AuditAction.APPROVAL_GRANTED if decision.approved else AuditAction.APPROVAL_DENIED
    )
    _audit_svc.log(action, approval.resolved_path)
    return approval


@router.delete("/{approval_id}", response_model=Approval)
async def revoke_approval(approval_id: str):
    """Revoke an existing approval."""
    try:
        approval = _approval_svc.revoke(approval_id)
    except KeyError:
        raise HTTPException(status_code=404, detail="Approval not found")

    _audit_svc.log(AuditAction.APPROVAL_REVOKED, approval.resolved_path)
    return approval
```

### app/routers/audit.py

```python
"""Audit log endpoint."""

from fastapi import APIRouter, Query

from app.models.schemas import AuditEntry
from app.services.audit_service import AuditService

router = APIRouter(prefix="/audit", tags=["audit"])

_audit_svc: AuditService = None  # type: ignore


def init(audit_svc: AuditService):
    global _audit_svc
    _audit_svc = audit_svc


@router.get("/", response_model=list[AuditEntry])
async def get_audit_log(limit: int = Query(100, ge=1, le=1000)):
    return _audit_svc.recent(limit)


@router.get("/path", response_model=list[AuditEntry])
async def get_audit_for_path(path: str, limit: int = Query(50)):
    return _audit_svc.for_path(path, limit)
```

### app/routers/files.py

```python
"""File access endpoints — all gated behind approval checks."""

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, Query, status

from app.middleware.auth import require_token
from app.models.schemas import (
    AccessLevel,
    AuditAction,
    FileNode,
    FileReadResponse,
    FileWriteRequest,
    FileWriteResponse,
)
from app.services.approval_service import ApprovalService
from app.services.audit_service import AuditService
from app.services.file_service import FileService

router = APIRouter(prefix="/files", tags=["files"], dependencies=[Depends(require_token)])

# These get injected at app startup via router.state or app.state
_file_svc: FileService = None  # type: ignore
_approval_svc: ApprovalService = None  # type: ignore
_audit_svc: AuditService = None  # type: ignore


def init(file_svc: FileService, approval_svc: ApprovalService, audit_svc: AuditService):
    global _file_svc, _approval_svc, _audit_svc
    _file_svc, _approval_svc, _audit_svc = file_svc, approval_svc, audit_svc


@router.get("/tree", response_model=list[FileNode])
async def list_tree(
    path: str | None = Query(None, description="Subdirectory to list (default: all roots)"),
    depth: int = Query(3, ge=1, le=10),
):
    """List the file tree. Nodes are annotated with approval status."""

    def checker(p: str) -> bool:
        return _approval_svc.is_approved(p, AccessLevel.READ)

    try:
        nodes = _file_svc.list_tree(root_path=path, max_depth=depth, approved_checker=checker)
    except PermissionError as e:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(e))

    _audit_svc.log(AuditAction.LIST, path or "<all roots>")
    return nodes


@router.get("/read", response_model=FileReadResponse)
async def read_file(path: str = Query(...)):
    """Read a file's contents. Requires an active READ approval."""
    try:
        resolved = str(_file_svc.resolve_and_validate(path))
    except PermissionError as e:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(e))

    if not _approval_svc.is_approved(resolved, AccessLevel.READ):
        _audit_svc.log(AuditAction.READ, resolved, detail="DENIED — no approval", success=False)
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"No active read approval for {path}. Request approval first via POST /approvals/request",
        )

    try:
        result = _file_svc.read_file(path)
    except FileNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE, detail=str(e))

    _audit_svc.log(AuditAction.READ, resolved)
    return result


@router.put("/write", response_model=FileWriteResponse)
async def write_file(req: FileWriteRequest):
    """Write content to a file. Requires an active WRITE or READ_WRITE approval."""
    try:
        resolved = str(_file_svc.resolve_and_validate(req.path))
    except PermissionError as e:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(e))

    if not _approval_svc.is_approved(resolved, AccessLevel.WRITE):
        _audit_svc.log(AuditAction.WRITE, resolved, detail="DENIED — no approval", success=False)
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"No active write approval for {req.path}. Request approval first.",
        )

    try:
        result = _file_svc.write_file(req)
    except (FileNotFoundError, PermissionError) as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    _audit_svc.log(AuditAction.WRITE, resolved, detail=f"{result.bytes_written} bytes")
    return result
```

### app/routers/ws.py

```python
"""WebSocket endpoint for real-time approval flow.

The local dashboard (or terminal UI) connects here to receive approval requests
and can send back decisions without polling.
"""

from __future__ import annotations

import json
from typing import Set

from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app.models.schemas import Approval, ApprovalDecision
from app.services.approval_service import ApprovalService

router = APIRouter(tags=["websocket"])

_approval_svc: ApprovalService = None  # type: ignore
_connected_clients: Set[WebSocket] = set()


def init(approval_svc: ApprovalService):
    global _approval_svc
    _approval_svc = approval_svc


async def broadcast_approval_request(approval: Approval):
    """Push a new approval request to all connected dashboard clients."""
    payload = json.dumps({
        "type": "approval_request",
        "data": approval.model_dump(mode="json"),
    })
    disconnected = set()
    for ws in _connected_clients:
        try:
            await ws.send_text(payload)
        except Exception:
            disconnected.add(ws)
    _connected_clients -= disconnected


@router.websocket("/ws/approvals")
async def ws_approvals(ws: WebSocket):
    """WebSocket for the local approval dashboard.

    Receives: { "type": "decide", "approval_id": "...", "approved": true/false, "file_patterns": [], "ttl_minutes": null }
    Sends:    { "type": "approval_request", "data": { ...approval... } }
    """
    await ws.accept()
    _connected_clients.add(ws)

    try:
        while True:
            raw = await ws.receive_text()
            msg = json.loads(raw)

            if msg.get("type") == "decide":
                decision = ApprovalDecision(
                    approved=msg["approved"],
                    file_patterns=msg.get("file_patterns", []),
                    ttl_minutes=msg.get("ttl_minutes"),
                )
                try:
                    result = _approval_svc.resolve(msg["approval_id"], decision)
                    await ws.send_text(json.dumps({
                        "type": "decision_result",
                        "data": result.model_dump(mode="json"),
                    }))
                except KeyError as e:
                    await ws.send_text(json.dumps({
                        "type": "error",
                        "detail": str(e),
                    }))

    except WebSocketDisconnect:
        _connected_clients.discard(ws)
    except Exception:
        _connected_clients.discard(ws)
```

### app/services/__init__.py

```python
from .approval_service import ApprovalService
from .file_service import FileService
from .audit_service import AuditService
```

### app/services/approval_service.py

```python
"""Approval management service.

Handles creating, resolving, checking, and expiring file-access approvals.
Stores state in memory (easily swappable to SQLite or file-backed store).
"""

from __future__ import annotations

import fnmatch
import asyncio
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional

from app.models.schemas import (
    AccessLevel,
    Approval,
    ApprovalDecision,
    ApprovalRequest,
    ApprovalScope,
    ApprovalStatus,
)


class ApprovalService:
    def __init__(self) -> None:
        self._approvals: dict[str, Approval] = {}
        # Callbacks awaiting user decisions — maps approval_id → Future
        self._pending_futures: dict[str, asyncio.Future] = {}

    # ── Create ────────────────────────────────────────────────────────────

    def create_request(
        self, req: ApprovalRequest, resolved_path: str
    ) -> Approval:
        """Register a new approval request (status=PENDING)."""
        approval = Approval(
            path=req.path,
            resolved_path=resolved_path,
            scope=req.scope,
            access=req.access,
            reason=req.reason,
            status=ApprovalStatus.PENDING,
        )
        if req.ttl_minutes:
            approval.expires_at = datetime.utcnow() + timedelta(minutes=req.ttl_minutes)

        self._approvals[approval.id] = approval

        # Create a future the caller can await for the user decision
        loop = asyncio.get_event_loop()
        self._pending_futures[approval.id] = loop.create_future()

        return approval

    # ── Resolve (user accepts / denies) ───────────────────────────────────

    def resolve(self, approval_id: str, decision: ApprovalDecision) -> Approval:
        """Mark an approval as approved or denied."""
        approval = self._approvals.get(approval_id)
        if not approval:
            raise KeyError(f"Approval {approval_id} not found")

        approval.status = (
            ApprovalStatus.APPROVED if decision.approved else ApprovalStatus.DENIED
        )
        approval.resolved_at = datetime.utcnow()

        if decision.approved:
            approval.file_patterns = decision.file_patterns
            if decision.ttl_minutes is not None:
                approval.expires_at = datetime.utcnow() + timedelta(
                    minutes=decision.ttl_minutes
                )

        # Unblock any waiters
        future = self._pending_futures.pop(approval_id, None)
        if future and not future.done():
            future.set_result(approval)

        return approval

    # ── Wait for decision (async) ─────────────────────────────────────────

    async def wait_for_decision(
        self, approval_id: str, timeout: float = 300
    ) -> Approval:
        """Await user decision on a pending approval (used by /approvals/request)."""
        future = self._pending_futures.get(approval_id)
        if not future:
            return self._approvals[approval_id]
        return await asyncio.wait_for(future, timeout=timeout)

    # ── Revoke ────────────────────────────────────────────────────────────

    def revoke(self, approval_id: str) -> Approval:
        approval = self._approvals.get(approval_id)
        if not approval:
            raise KeyError(f"Approval {approval_id} not found")
        approval.status = ApprovalStatus.REVOKED
        approval.resolved_at = datetime.utcnow()
        return approval

    # ── Check access ──────────────────────────────────────────────────────

    def is_approved(self, resolved_path: str, access: AccessLevel) -> bool:
        """Check whether a resolved path is currently approved for the given access."""
        self._expire_stale()
        target = Path(resolved_path)

        for a in self._approvals.values():
            if a.status != ApprovalStatus.APPROVED:
                continue
            if not self._access_sufficient(a.access, access):
                continue
            if self._path_matches(a, target):
                return True
        return False

    def get_approval_for(
        self, resolved_path: str, access: AccessLevel
    ) -> Optional[Approval]:
        """Return the active approval covering this path, if any."""
        self._expire_stale()
        target = Path(resolved_path)

        for a in self._approvals.values():
            if a.status != ApprovalStatus.APPROVED:
                continue
            if not self._access_sufficient(a.access, access):
                continue
            if self._path_matches(a, target):
                return a
        return None

    # ── List ──────────────────────────────────────────────────────────────

    def list_all(self, include_expired: bool = False) -> list[Approval]:
        self._expire_stale()
        if include_expired:
            return list(self._approvals.values())
        return [
            a
            for a in self._approvals.values()
            if a.status in (ApprovalStatus.PENDING, ApprovalStatus.APPROVED)
        ]

    # ── Internals ─────────────────────────────────────────────────────────

    @staticmethod
    def _access_sufficient(granted: AccessLevel, requested: AccessLevel) -> bool:
        if granted == AccessLevel.READ_WRITE:
            return True
        return granted == requested

    @staticmethod
    def _path_matches(approval: Approval, target: Path) -> bool:
        approved = Path(approval.resolved_path)

        if approval.scope == ApprovalScope.FILE:
            return target == approved

        # Directory scopes
        try:
            rel = target.relative_to(approved)
        except ValueError:
            return False

        if approval.scope == ApprovalScope.DIRECTORY_SHALLOW:
            if len(rel.parts) > 1:
                return False

        # Check glob patterns if set
        if approval.file_patterns:
            return any(
                fnmatch.fnmatch(target.name, pat) for pat in approval.file_patterns
            )
        return True

    def _expire_stale(self) -> None:
        now = datetime.utcnow()
        for a in self._approvals.values():
            if (
                a.status == ApprovalStatus.APPROVED
                and a.expires_at
                and a.expires_at < now
            ):
                a.status = ApprovalStatus.EXPIRED
```

### app/services/audit_service.py

```python
"""Simple in-memory audit log for file access events."""

from __future__ import annotations

from collections import deque
from datetime import datetime

from app.models.schemas import AuditAction, AuditEntry


class AuditService:
    def __init__(self, max_entries: int = 5000) -> None:
        self._log: deque[AuditEntry] = deque(maxlen=max_entries)

    def log(
        self,
        action: AuditAction,
        path: str,
        detail: str = "",
        success: bool = True,
    ) -> AuditEntry:
        entry = AuditEntry(
            action=action, path=path, detail=detail, success=success
        )
        self._log.append(entry)
        return entry

    def recent(self, limit: int = 100) -> list[AuditEntry]:
        return list(self._log)[-limit:]

    def for_path(self, path: str, limit: int = 50) -> list[AuditEntry]:
        return [e for e in self._log if e.path == path][-limit:]
```

### app/services/file_service.py

```python
"""Sandboxed file operations.

All paths are resolved against configured workspace roots.
No path traversal or access outside roots is permitted.
"""

from __future__ import annotations

import mimetypes
import shutil
from datetime import datetime
from pathlib import Path
from typing import Optional

from app.models.schemas import (
    BridgeConfig,
    FileNode,
    FileReadResponse,
    FileWriteRequest,
    FileWriteResponse,
)

# Language detection by extension (subset — extend as needed)
EXT_LANG_MAP = {
    ".py": "python", ".js": "javascript", ".ts": "typescript", ".jsx": "jsx",
    ".tsx": "tsx", ".rs": "rust", ".go": "go", ".java": "java", ".kt": "kotlin",
    ".rb": "ruby", ".php": "php", ".c": "c", ".cpp": "cpp", ".h": "c",
    ".cs": "csharp", ".swift": "swift", ".sh": "bash", ".yml": "yaml",
    ".yaml": "yaml", ".json": "json", ".toml": "toml", ".md": "markdown",
    ".html": "html", ".css": "css", ".sql": "sql", ".r": "r",
}


class FileService:
    def __init__(self, config: BridgeConfig) -> None:
        self.config = config
        self.roots = [Path(r).resolve() for r in config.workspace_roots]

    # ── Path safety ───────────────────────────────────────────────────────

    def resolve_and_validate(self, raw_path: str) -> Path:
        """Resolve a path, ensuring it falls within an allowed workspace root."""
        p = Path(raw_path).expanduser().resolve()

        # Check extension deny-list
        if p.suffix.lower() in self.config.denied_extensions:
            raise PermissionError(f"File type {p.suffix} is blocked for security")

        for root in self.roots:
            try:
                p.relative_to(root)
                return p
            except ValueError:
                continue

        raise PermissionError(
            f"Path {p} is outside all workspace roots: {[str(r) for r in self.roots]}"
        )

    # ── Directory listing ─────────────────────────────────────────────────

    def list_tree(
        self,
        root_path: Optional[str] = None,
        max_depth: int = 3,
        approved_checker=None,
    ) -> list[FileNode]:
        """List files/dirs. If root_path is None, list all workspace roots."""
        targets = (
            [self.resolve_and_validate(root_path)]
            if root_path
            else self.roots
        )
        nodes = []
        for t in targets:
            nodes.append(self._walk(t, depth=0, max_depth=max_depth, checker=approved_checker))
        return nodes

    def _walk(
        self, path: Path, depth: int, max_depth: int, checker=None
    ) -> FileNode:
        is_dir = path.is_dir()
        stat = path.stat() if path.exists() else None
        approved = checker(str(path)) if checker else False

        node = FileNode(
            name=path.name or str(path),
            path=str(path),
            is_dir=is_dir,
            size=stat.st_size if stat and not is_dir else None,
            modified=datetime.fromtimestamp(stat.st_mtime) if stat else None,
            approved=approved,
        )

        if is_dir and depth < max_depth:
            try:
                for child in sorted(path.iterdir()):
                    if child.name.startswith("."):
                        continue  # skip hidden
                    if child.name in ("node_modules", "__pycache__", ".git", "venv", ".venv"):
                        continue
                    node.children.append(
                        self._walk(child, depth + 1, max_depth, checker)
                    )
            except PermissionError:
                pass

        return node

    # ── Read ──────────────────────────────────────────────────────────────

    def read_file(self, raw_path: str) -> FileReadResponse:
        p = self.resolve_and_validate(raw_path)
        if not p.is_file():
            raise FileNotFoundError(f"{p} is not a file")

        size = p.stat().st_size
        if size > self.config.max_file_size_mb * 1024 * 1024:
            raise ValueError(
                f"File exceeds max size of {self.config.max_file_size_mb}MB"
            )

        content = p.read_text(encoding="utf-8")
        lang = EXT_LANG_MAP.get(p.suffix.lower())

        return FileReadResponse(
            path=str(p),
            content=content,
            size=size,
            modified=datetime.fromtimestamp(p.stat().st_mtime),
            language=lang,
        )

    # ── Write ─────────────────────────────────────────────────────────────

    def write_file(self, req: FileWriteRequest) -> FileWriteResponse:
        p = self.resolve_and_validate(req.path)

        if not p.exists() and not req.create_if_missing:
            raise FileNotFoundError(
                f"{p} does not exist (set create_if_missing=true to create)"
            )

        backup_path = None
        if p.exists() and req.backup:
            backup = p.with_suffix(p.suffix + ".bak")
            shutil.copy2(p, backup)
            backup_path = str(backup)

        p.parent.mkdir(parents=True, exist_ok=True)
        written = p.write_text(req.content, encoding="utf-8")

        return FileWriteResponse(
            path=str(p),
            bytes_written=written,
            backup_path=backup_path,
        )
```

### dashboard/bridge.js

```javascript
/* =============================================================
   BRIDGE COMMAND — Dashboard Controller
   Connects to FastAPI backend at localhost:9120
   ============================================================= */

(function () {
  'use strict';

  // ---- Config ----
  const API_BASE = localStorage.getItem('bridge_api_base') || 'http://localhost:9120';
  let TOKEN = localStorage.getItem('bridge_token') || '';
  let ws = null;
  let wsRetryTimer = null;
  let wsRetries = 0;
  const WS_MAX_RETRIES = 20;
  const WS_RETRY_DELAY = 3000;

  // ---- DOM refs ----
  const $ = (sel, ctx = document) => ctx.querySelector(sel);
  const $$ = (sel, ctx = document) => [...ctx.querySelectorAll(sel)];

  const statusDot      = $('#statusDot');
  const statusLabel    = $('#statusLabel');
  const tokenModal     = $('#tokenModal');
  const tokenInput     = $('#tokenInput');
  const pendingBadge   = $('#pendingBadge');
  const approvalList   = $('#approvalList');
  const emptyApprovals = $('#emptyApprovals');
  const fileTree       = $('#fileTree');
  const auditLog       = $('#auditLog');
  const toastContainer = $('#toastContainer');

  // ---- State ----
  let approvals = [];
  let showAll = true;

  // ===========================================================
  //  API HELPERS
  // ===========================================================

  function headers() {
    return {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${TOKEN}`
    };
  }

  async function api(path, opts = {}) {
    const url = `${API_BASE}${path}`;
    try {
      const res = await fetch(url, { headers: headers(), ...opts });
      if (!res.ok) {
        const text = await res.text();
        throw new Error(`${res.status}: ${text}`);
      }
      return await res.json();
    } catch (err) {
      console.error(`[API] ${path}:`, err);
      throw err;
    }
  }

  // ===========================================================
  //  TOKEN / AUTH
  // ===========================================================

  function openTokenModal() {
    tokenInput.value = TOKEN;
    tokenModal.classList.add('modal--open');
    setTimeout(() => tokenInput.focus(), 100);
  }

  function closeTokenModal() {
    tokenModal.classList.remove('modal--open');
  }

  function saveToken() {
    TOKEN = tokenInput.value.trim();
    localStorage.setItem('bridge_token', TOKEN);
    closeTokenModal();
    toast('Token saved', 'success');
    connectWs();
    refreshAll();
  }

  $('#tokenBtn').addEventListener('click', openTokenModal);
  $('#tokenCancel').addEventListener('click', closeTokenModal);
  $('#tokenSave').addEventListener('click', saveToken);
  tokenInput.addEventListener('keydown', e => { if (e.key === 'Enter') saveToken(); });
  $('.modal__backdrop', tokenModal).addEventListener('click', closeTokenModal);

  // ===========================================================
  //  WEBSOCKET
  // ===========================================================

  function setConnectionStatus(state) {
    statusDot.className = 'status-dot';
    if (state === 'connected') {
      statusDot.classList.add('status-dot--connected');
      statusLabel.textContent = 'CONNECTED';
      $('#wsStatus').textContent = 'LIVE';
      $('#wsStatus').className = 'status-card__value status-card__value--ok';
    } else if (state === 'error') {
      statusDot.classList.add('status-dot--error');
      statusLabel.textContent = 'DISCONNECTED';
      $('#wsStatus').textContent = 'DOWN';
      $('#wsStatus').className = 'status-card__value status-card__value--error';
    } else {
      statusLabel.textContent = 'CONNECTING';
      $('#wsStatus').textContent = '...';
      $('#wsStatus').className = 'status-card__value';
    }
  }

  function connectWs() {
    if (ws) {
      ws.onclose = null;
      ws.close();
    }
    if (!TOKEN) {
      setConnectionStatus('error');
      return;
    }

    const wsBase = API_BASE.replace(/^http/, 'ws');
    const wsUrl = `${wsBase}/ws/approvals?token=${encodeURIComponent(TOKEN)}`;

    setConnectionStatus('connecting');

    try {
      ws = new WebSocket(wsUrl);
    } catch {
      setConnectionStatus('error');
      scheduleWsRetry();
      return;
    }

    ws.onopen = () => {
      wsRetries = 0;
      setConnectionStatus('connected');
    };

    ws.onmessage = (evt) => {
      try {
        const msg = JSON.parse(evt.data);
        handleWsMessage(msg);
      } catch { /* ignore non-JSON */ }
    };

    ws.onerror = () => {
      setConnectionStatus('error');
    };

    ws.onclose = () => {
      setConnectionStatus('error');
      scheduleWsRetry();
    };
  }

  function scheduleWsRetry() {
    if (wsRetryTimer) clearTimeout(wsRetryTimer);
    if (wsRetries >= WS_MAX_RETRIES) return;
    wsRetries++;
    wsRetryTimer = setTimeout(connectWs, WS_RETRY_DELAY);
  }

  function handleWsMessage(msg) {
    // Server sends approval updates via WS
    if (msg.type === 'new_request' || msg.type === 'approval_update') {
      toast(`New access request: ${shortenPath(msg.data?.resolved_path || msg.data?.path || 'unknown')}`, 'info');
      loadApprovals();
    } else if (msg.type === 'decision') {
      loadApprovals();
    }
    // Fallback: treat any message as a signal to refresh
    else {
      loadApprovals();
    }
  }

  // ===========================================================
  //  TABS
  // ===========================================================

  $$('.nav__tab').forEach(tab => {
    tab.addEventListener('click', () => {
      const target = tab.dataset.tab;
      $$('.nav__tab').forEach(t => {
        t.classList.remove('nav__tab--active');
        t.setAttribute('aria-selected', 'false');
      });
      tab.classList.add('nav__tab--active');
      tab.setAttribute('aria-selected', 'true');

      $$('.panel').forEach(p => {
        p.hidden = true;
        p.classList.remove('panel--active');
      });
      const panel = $(`#panel-${target}`);
      panel.hidden = false;
      panel.classList.add('panel--active');

      // Lazy load
      if (target === 'files') loadFileTree();
      if (target === 'audit') loadAudit();
      if (target === 'status') loadStatus();
    });
  });

  // ===========================================================
  //  APPROVALS
  // ===========================================================

  async function loadApprovals() {
    try {
      const data = await api('/approvals/');
      approvals = Array.isArray(data) ? data : (data.approvals || []);
      renderApprovals();
    } catch (err) {
      approvalList.innerHTML = '';
      emptyApprovals.style.display = '';
      approvalList.appendChild(emptyApprovals);
    }
  }

  function renderApprovals() {
    approvalList.innerHTML = '';

    let filtered = approvals;
    if (!showAll) {
      filtered = approvals.filter(a => a.status === 'pending');
    }

    // Sort: pending first, then by created_at desc
    filtered.sort((a, b) => {
      if (a.status === 'pending' && b.status !== 'pending') return -1;
      if (b.status === 'pending' && a.status !== 'pending') return 1;
      return new Date(b.created_at || 0) - new Date(a.created_at || 0);
    });

    const pendingCount = approvals.filter(a => a.status === 'pending').length;
    if (pendingCount > 0) {
      pendingBadge.textContent = pendingCount;
      pendingBadge.hidden = false;
    } else {
      pendingBadge.hidden = true;
    }

    if (filtered.length === 0) {
      emptyApprovals.style.display = '';
      approvalList.appendChild(emptyApprovals);
      return;
    }

    emptyApprovals.style.display = 'none';

    filtered.forEach(approval => {
      const card = document.createElement('div');
      const statusClass = approval.status || 'pending';
      card.className = `approval-card approval-card--${statusClass}`;

      const path = approval.resolved_path || approval.path || 'unknown';
      const scope = approval.scope || 'file';
      const access = approval.access || approval.access_level || 'read';
      const reason = approval.reason || '';
      const created = approval.created_at ? formatTime(approval.created_at) : '';
      const expires = approval.expires_at ? formatTime(approval.expires_at) : '';

      card.innerHTML = `
        <div class="approval-card__top">
          <div class="approval-card__meta">
            <div class="approval-card__path">${escapeHtml(shortenPath(path))}</div>
            <div class="approval-card__tags">
              <span class="tag tag--scope">${escapeHtml(scope)}</span>
              <span class="tag tag--access">${escapeHtml(access)}</span>
              <span class="tag tag--status tag--${statusClass}">${escapeHtml(approval.status || 'pending')}</span>
            </div>
          </div>
        </div>
        ${reason ? `<div class="approval-card__reason">"${escapeHtml(reason)}"</div>` : ''}
        <div class="approval-card__time">
          ${created ? `Requested: ${created}` : ''}
          ${expires ? ` &middot; Expires: ${expires}` : ''}
        </div>
        <div class="approval-card__actions" id="actions-${approval.id}"></div>
      `;

      const actionsEl = card.querySelector(`#actions-${approval.id}`);

      if (approval.status === 'pending') {
        const approveBtn = createBtn('APPROVE', 'btn--approve', () => decideApproval(approval.id, 'approved'));
        const denyBtn = createBtn('DENY', 'btn--deny', () => decideApproval(approval.id, 'denied'));
        actionsEl.appendChild(approveBtn);
        actionsEl.appendChild(denyBtn);
      } else if (approval.status === 'approved') {
        const revokeBtn = createBtn('REVOKE', 'btn--revoke', () => revokeApproval(approval.id));
        actionsEl.appendChild(revokeBtn);
      }

      approvalList.appendChild(card);
    });
  }

  async function decideApproval(id, decision) {
    try {
      await api(`/approvals/${id}/decide`, {
        method: 'POST',
        body: JSON.stringify({ decision })
      });
      toast(`${decision === 'approved' ? 'Approved' : 'Denied'} access`, decision === 'approved' ? 'success' : 'error');
      loadApprovals();
    } catch (err) {
      toast(`Failed: ${err.message}`, 'error');
    }
  }

  async function revokeApproval(id) {
    try {
      await api(`/approvals/${id}`, { method: 'DELETE' });
      toast('Approval revoked', 'info');
      loadApprovals();
    } catch (err) {
      toast(`Revoke failed: ${err.message}`, 'error');
    }
  }

  $('#refreshApprovals').addEventListener('click', loadApprovals);
  $('#showAllApprovals').addEventListener('change', (e) => {
    showAll = e.target.checked;
    renderApprovals();
  });

  // ===========================================================
  //  FILE TREE
  // ===========================================================

  async function loadFileTree() {
    const depth = parseInt($('#depthSelect').value) || 3;
    try {
      fileTree.innerHTML = '<div class="skeleton skeleton--card"></div><div class="skeleton skeleton--card"></div>';
      const data = await api(`/files/tree?depth=${depth}`);
      renderTree(data);
    } catch (err) {
      fileTree.innerHTML = `<div class="empty-state">
        <div class="empty-state__icon">&#9888;</div>
        <div class="empty-state__text">Failed to load file tree</div>
        <div class="empty-state__sub">${escapeHtml(err.message)}</div>
      </div>`;
    }
  }

  function renderTree(data) {
    fileTree.innerHTML = '';
    const roots = Array.isArray(data) ? data : (data.roots || data.children || [data]);
    roots.forEach(root => {
      const el = buildTreeNode(root, true);
      fileTree.appendChild(el);
    });
  }

  function buildTreeNode(node, isRoot = false) {
    const container = document.createElement('div');
    container.className = `tree-node${isRoot ? ' tree-node--root' : ''}`;

    const isDir = node.is_dir || node.type === 'directory' || (node.children && node.children.length > 0);
    const hasChildren = node.children && node.children.length > 0;

    const item = document.createElement('div');
    item.className = 'tree-item';

    if (isDir && hasChildren) {
      const toggle = document.createElement('span');
      toggle.className = 'tree-item__toggle';
      toggle.textContent = '\u25B6';
      item.appendChild(toggle);

      const childrenContainer = document.createElement('div');
      childrenContainer.className = 'tree-children';

      node.children.forEach(child => {
        childrenContainer.appendChild(buildTreeNode(child));
      });

      toggle.addEventListener('click', () => {
        toggle.classList.toggle('tree-item__toggle--open');
        childrenContainer.classList.toggle('tree-children--open');
      });

      // Auto-expand roots
      if (isRoot) {
        toggle.classList.add('tree-item__toggle--open');
        childrenContainer.classList.add('tree-children--open');
      }

      const icon = document.createElement('span');
      icon.className = 'tree-item__icon tree-item__icon--dir';
      icon.textContent = '\u25A0';
      item.appendChild(icon);

      const name = document.createElement('span');
      name.className = 'tree-item__name tree-item__name--dir';
      name.textContent = node.name || node.path || 'root';
      item.appendChild(name);

      container.appendChild(item);
      container.appendChild(childrenContainer);
    } else {
      const spacer = document.createElement('span');
      spacer.style.width = '14px';
      spacer.style.display = 'inline-block';
      item.appendChild(spacer);

      const icon = document.createElement('span');
      icon.className = 'tree-item__icon tree-item__icon--file';
      icon.textContent = getFileIcon(node.name || '');
      item.appendChild(icon);

      const name = document.createElement('span');
      name.className = 'tree-item__name';
      name.textContent = node.name || node.path || '?';
      item.appendChild(name);

      if (node.language) {
        const lang = document.createElement('span');
        lang.className = 'tag tag--scope';
        lang.textContent = node.language;
        lang.style.marginLeft = '8px';
        item.appendChild(lang);
      }

      container.appendChild(item);
    }

    return container;
  }

  function getFileIcon(name) {
    const ext = name.split('.').pop().toLowerCase();
    const icons = {
      py: '\u{1F40D}', js: '\u26A1', ts: '\u{1F535}', json: '{}',
      md: '\u{1F4DD}', html: '\u{1F310}', css: '\u{1F3A8}', yml: '\u2699',
      yaml: '\u2699', toml: '\u2699', txt: '\u{1F4C4}', rs: '\u{1F980}',
      go: '\u{1F439}', java: '\u2615', rb: '\u{1F48E}', sh: '$',
      sql: '\u{1F4CA}', xml: '<>', lock: '\u{1F512}', env: '\u{1F6AB}'
    };
    return icons[ext] || '\u25CB';
  }

  $('#refreshTree').addEventListener('click', loadFileTree);
  $('#depthSelect').addEventListener('change', loadFileTree);

  // ===========================================================
  //  AUDIT LOG
  // ===========================================================

  async function loadAudit() {
    try {
      auditLog.innerHTML = '<div class="skeleton skeleton--line"></div>'.repeat(6);
      const data = await api('/audit/?limit=100');
      renderAudit(Array.isArray(data) ? data : (data.entries || []));
    } catch (err) {
      auditLog.innerHTML = `<div class="empty-state">
        <div class="empty-state__icon">&#9888;</div>
        <div class="empty-state__text">Failed to load audit log</div>
        <div class="empty-state__sub">${escapeHtml(err.message)}</div>
      </div>`;
    }
  }

  function renderAudit(entries) {
    auditLog.innerHTML = '';
    if (entries.length === 0) {
      auditLog.innerHTML = `<div class="empty-state">
        <div class="empty-state__icon">&#128220;</div>
        <div class="empty-state__text">No audit entries</div>
        <div class="empty-state__sub">File access events will be logged here</div>
      </div>`;
      return;
    }

    entries.forEach(entry => {
      const row = document.createElement('div');
      row.className = 'audit-entry';

      const actionClass = getActionClass(entry.action);

      row.innerHTML = `
        <span class="audit-entry__action audit-entry__action--${actionClass}">${escapeHtml(entry.action || '?')}</span>
        <span class="audit-entry__path">${escapeHtml(shortenPath(entry.path || entry.resolved_path || ''))}</span>
        <span class="audit-entry__time">${entry.timestamp ? formatTime(entry.timestamp) : ''}</span>
      `;

      auditLog.appendChild(row);
    });
  }

  function getActionClass(action) {
    if (!action) return 'request';
    const a = action.toLowerCase();
    if (a.includes('read')) return 'read';
    if (a.includes('write')) return 'write';
    if (a.includes('approv')) return 'approve';
    if (a.includes('den')) return 'deny';
    if (a.includes('revok')) return 'revoke';
    return 'request';
  }

  let auditFilterTimeout;
  $('#auditSearch').addEventListener('input', (e) => {
    clearTimeout(auditFilterTimeout);
    auditFilterTimeout = setTimeout(() => {
      const q = e.target.value.trim().toLowerCase();
      $$('.audit-entry', auditLog).forEach(el => {
        const path = el.querySelector('.audit-entry__path')?.textContent?.toLowerCase() || '';
        el.style.display = path.includes(q) || !q ? '' : 'none';
      });
    }, 200);
  });

  $('#refreshAudit').addEventListener('click', loadAudit);

  // ===========================================================
  //  STATUS
  // ===========================================================

  async function loadStatus() {
    try {
      const data = await api('/health');
      $('#serverStatus').textContent = 'ONLINE';
      $('#serverStatus').className = 'status-card__value status-card__value--ok';

      const roots = data.workspace_roots || data.roots || [];
      const workspaceItems = $('#workspaceItems');
      workspaceItems.innerHTML = '';

      roots.forEach(root => {
        const item = document.createElement('div');
        item.className = 'workspace-item';
        item.innerHTML = `<span class="workspace-item__icon">&#128193;</span><span>${escapeHtml(root)}</span>`;
        workspaceItems.appendChild(item);
      });

      if (roots.length === 0) {
        workspaceItems.innerHTML = '<div class="empty-state__sub">No workspace roots configured</div>';
      }

      // Active approvals count
      try {
        const appData = await api('/approvals/');
        const all = Array.isArray(appData) ? appData : (appData.approvals || []);
        const active = all.filter(a => a.status === 'approved').length;
        $('#activeCount').textContent = active;
      } catch {
        $('#activeCount').textContent = '?';
      }

    } catch (err) {
      $('#serverStatus').textContent = 'OFFLINE';
      $('#serverStatus').className = 'status-card__value status-card__value--error';
    }
  }

  $('#refreshStatus').addEventListener('click', loadStatus);

  // ===========================================================
  //  UTILITIES
  // ===========================================================

  function createBtn(text, className, handler) {
    const btn = document.createElement('button');
    btn.className = `btn ${className}`;
    btn.textContent = text;
    btn.addEventListener('click', handler);
    return btn;
  }

  function escapeHtml(str) {
    const div = document.createElement('div');
    div.textContent = str;
    return div.innerHTML;
  }

  function shortenPath(path) {
    if (!path) return '';
    // Keep last 3 segments
    const parts = path.replace(/\\/g, '/').split('/');
    if (parts.length <= 4) return path;
    return '.../' + parts.slice(-3).join('/');
  }

  function formatTime(ts) {
    try {
      const d = new Date(ts);
      const now = new Date();
      const diff = now - d;

      if (diff < 60000) return 'just now';
      if (diff < 3600000) return `${Math.floor(diff / 60000)}m ago`;
      if (diff < 86400000) return `${Math.floor(diff / 3600000)}h ago`;

      return d.toLocaleDateString(undefined, { month: 'short', day: 'numeric' }) +
        ' ' + d.toLocaleTimeString(undefined, { hour: '2-digit', minute: '2-digit' });
    } catch {
      return ts;
    }
  }

  function toast(message, type = 'info') {
    const el = document.createElement('div');
    el.className = `toast toast--${type}`;
    el.textContent = message;
    toastContainer.appendChild(el);

    setTimeout(() => {
      el.classList.add('toast--exit');
      setTimeout(() => el.remove(), 300);
    }, 3500);
  }

  function refreshAll() {
    loadApprovals();
    // Other panels load lazily on tab switch
  }

  // ===========================================================
  //  INIT
  // ===========================================================

  function init() {
    if (!TOKEN) {
      openTokenModal();
    } else {
      connectWs();
      refreshAll();
    }

    // Poll approvals every 15s as fallback
    setInterval(() => {
      if (TOKEN) loadApprovals();
    }, 15000);
  }

  init();

})();
```

### dashboard/index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=no">
  <title>BRIDGE // Command</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@300;400;500;600;700&family=IBM+Plex+Sans:wght@300;400;500;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="style.css">
  <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>&#x1F517;</text></svg>">
</head>
<body>
  <!-- Scanline overlay -->
  <div class="scanlines" aria-hidden="true"></div>

  <!-- Noise texture -->
  <div class="noise" aria-hidden="true"></div>

  <!-- Top bar -->
  <header class="topbar">
    <div class="topbar__brand">
      <div class="topbar__logo">
        <span class="topbar__logo-glyph">&laquo;</span>
        <span class="topbar__logo-glyph topbar__logo-glyph--flip">&raquo;</span>
      </div>
      <div class="topbar__title">
        <span class="topbar__title-main">BRIDGE</span>
        <span class="topbar__title-sub">COMMAND</span>
      </div>
    </div>
    <div class="topbar__status">
      <div class="status-dot" id="statusDot"></div>
      <span class="status-label" id="statusLabel">CONNECTING</span>
    </div>
    <button class="topbar__token-btn" id="tokenBtn" title="Enter API Token">
      <svg width="16" height="16" viewBox="0 0 16 16" fill="none"><path d="M8 1L10 5.5L15 6.5L11.5 10L12.5 15L8 12.5L3.5 15L4.5 10L1 6.5L6 5.5L8 1Z" stroke="currentColor" stroke-width="1.2"/></svg>
    </button>
  </header>

  <!-- Token modal -->
  <div class="modal" id="tokenModal">
    <div class="modal__backdrop"></div>
    <div class="modal__content">
      <div class="modal__header">AUTHENTICATE</div>
      <p class="modal__desc">Enter the bearer token displayed in your terminal when the bridge server starts.</p>
      <input type="password" class="modal__input" id="tokenInput" placeholder="paste token here" autocomplete="off" spellcheck="false">
      <div class="modal__actions">
        <button class="btn btn--ghost" id="tokenCancel">CANCEL</button>
        <button class="btn btn--primary" id="tokenSave">CONNECT</button>
      </div>
    </div>
  </div>

  <!-- Navigation tabs -->
  <nav class="nav" role="tablist">
    <button class="nav__tab nav__tab--active" data-tab="approvals" role="tab" aria-selected="true">
      <span class="nav__tab-icon">&#9632;</span>
      <span class="nav__tab-label">APPROVALS</span>
      <span class="nav__tab-badge" id="pendingBadge" hidden>0</span>
    </button>
    <button class="nav__tab" data-tab="files" role="tab" aria-selected="false">
      <span class="nav__tab-icon">&#9776;</span>
      <span class="nav__tab-label">FILES</span>
    </button>
    <button class="nav__tab" data-tab="audit" role="tab" aria-selected="false">
      <span class="nav__tab-icon">&#9881;</span>
      <span class="nav__tab-label">AUDIT</span>
    </button>
    <button class="nav__tab" data-tab="status" role="tab" aria-selected="false">
      <span class="nav__tab-icon">&#9673;</span>
      <span class="nav__tab-label">STATUS</span>
    </button>
  </nav>

  <!-- Main content area -->
  <main class="content">

    <!-- APPROVALS PANEL -->
    <section class="panel panel--active" id="panel-approvals" role="tabpanel">
      <div class="panel__header">
        <h2 class="panel__title">Pending Requests</h2>
        <div class="panel__controls">
          <button class="btn btn--small btn--ghost" id="refreshApprovals">REFRESH</button>
          <label class="toggle">
            <input type="checkbox" id="showAllApprovals" checked>
            <span class="toggle__label">ALL</span>
          </label>
        </div>
      </div>
      <div class="approval-list" id="approvalList">
        <div class="empty-state" id="emptyApprovals">
          <div class="empty-state__icon">&#128274;</div>
          <div class="empty-state__text">No pending requests</div>
          <div class="empty-state__sub">Approval requests from Claude will appear here in real-time</div>
        </div>
      </div>
    </section>

    <!-- FILES PANEL -->
    <section class="panel" id="panel-files" role="tabpanel" hidden>
      <div class="panel__header">
        <h2 class="panel__title">Workspace Explorer</h2>
        <div class="panel__controls">
          <button class="btn btn--small btn--ghost" id="refreshTree">REFRESH</button>
          <select class="select" id="depthSelect">
            <option value="1">Depth: 1</option>
            <option value="2">Depth: 2</option>
            <option value="3" selected>Depth: 3</option>
            <option value="5">Depth: 5</option>
          </select>
        </div>
      </div>
      <div class="file-tree" id="fileTree">
        <div class="empty-state">
          <div class="empty-state__icon">&#128193;</div>
          <div class="empty-state__text">Connect to browse files</div>
          <div class="empty-state__sub">Authenticate with your bridge token to explore workspace roots</div>
        </div>
      </div>
    </section>

    <!-- AUDIT PANEL -->
    <section class="panel" id="panel-audit" role="tabpanel" hidden>
      <div class="panel__header">
        <h2 class="panel__title">Audit Trail</h2>
        <div class="panel__controls">
          <button class="btn btn--small btn--ghost" id="refreshAudit">REFRESH</button>
          <input type="text" class="search-input" id="auditSearch" placeholder="filter by path...">
        </div>
      </div>
      <div class="audit-log" id="auditLog">
        <div class="empty-state">
          <div class="empty-state__icon">&#128220;</div>
          <div class="empty-state__text">No audit entries</div>
          <div class="empty-state__sub">File access events will be logged here</div>
        </div>
      </div>
    </section>

    <!-- STATUS PANEL -->
    <section class="panel" id="panel-status" role="tabpanel" hidden>
      <div class="panel__header">
        <h2 class="panel__title">System Status</h2>
        <div class="panel__controls">
          <button class="btn btn--small btn--ghost" id="refreshStatus">REFRESH</button>
        </div>
      </div>
      <div class="status-grid" id="statusGrid">
        <div class="status-card">
          <div class="status-card__label">SERVER</div>
          <div class="status-card__value" id="serverStatus">--</div>
        </div>
        <div class="status-card">
          <div class="status-card__label">UPTIME</div>
          <div class="status-card__value" id="serverUptime">--</div>
        </div>
        <div class="status-card">
          <div class="status-card__label">WEBSOCKET</div>
          <div class="status-card__value" id="wsStatus">--</div>
        </div>
        <div class="status-card">
          <div class="status-card__label">ACTIVE APPROVALS</div>
          <div class="status-card__value" id="activeCount">--</div>
        </div>
      </div>
      <div class="workspace-list" id="workspaceList">
        <h3 class="section-title">Workspace Roots</h3>
        <div id="workspaceItems" class="workspace-items"></div>
      </div>
    </section>

  </main>

  <!-- Toast container -->
  <div class="toast-container" id="toastContainer"></div>

  <script src="bridge.js"></script>
</body>
</html>
```

### dashboard/style.css

```css
/* ============================================================
   BRIDGE COMMAND — Industrial Console Dashboard
   Aesthetic: Submarine control room × terminal × amber glow
   ============================================================ */

:root {
  /* Core palette */
  --bg-deep:        #0a0c0f;
  --bg-surface:     #10131a;
  --bg-elevated:    #161b26;
  --bg-hover:       #1c2233;

  /* Amber system — primary accent */
  --amber-100:      #fff8e1;
  --amber-300:      #ffd54f;
  --amber-400:      #ffca28;
  --amber-500:      #f5a623;
  --amber-600:      #e09100;
  --amber-glow:     rgba(245, 166, 35, 0.15);
  --amber-glow-strong: rgba(245, 166, 35, 0.3);

  /* Signal colors */
  --green-400:      #4cdf7a;
  --green-500:      #2ecc40;
  --green-glow:     rgba(46, 204, 64, 0.15);
  --red-400:        #ff6b6b;
  --red-500:        #e74c3c;
  --red-glow:       rgba(231, 76, 60, 0.15);
  --blue-400:       #64b5f6;
  --blue-500:       #42a5f5;

  /* Text */
  --text-primary:   #e8e6e3;
  --text-secondary: #8a8f9b;
  --text-muted:     #4a5068;
  --text-amber:     var(--amber-400);

  /* Borders */
  --border:         #1e2436;
  --border-amber:   rgba(245, 166, 35, 0.25);

  /* Type scale */
  --font-mono:      'JetBrains Mono', 'Fira Code', 'SF Mono', monospace;
  --font-sans:      'IBM Plex Sans', -apple-system, BlinkMacSystemFont, sans-serif;

  /* Spacing */
  --sp-1: 4px;
  --sp-2: 8px;
  --sp-3: 12px;
  --sp-4: 16px;
  --sp-5: 20px;
  --sp-6: 24px;
  --sp-8: 32px;

  /* Radii */
  --radius-sm: 4px;
  --radius-md: 6px;
  --radius-lg: 10px;
}

/* ---- RESET ---- */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html {
  font-size: 15px;
  -webkit-text-size-adjust: 100%;
  -webkit-tap-highlight-color: transparent;
}

body {
  font-family: var(--font-mono);
  background: var(--bg-deep);
  color: var(--text-primary);
  min-height: 100dvh;
  overflow-x: hidden;
  line-height: 1.5;
  position: relative;
}

/* ---- ATMOSPHERIC LAYERS ---- */

.scanlines {
  position: fixed;
  inset: 0;
  z-index: 9999;
  pointer-events: none;
  background: repeating-linear-gradient(
    0deg,
    transparent,
    transparent 2px,
    rgba(0, 0, 0, 0.03) 2px,
    rgba(0, 0, 0, 0.03) 4px
  );
}

.noise {
  position: fixed;
  inset: 0;
  z-index: 9998;
  pointer-events: none;
  opacity: 0.025;
  background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 256 256' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)' opacity='1'/%3E%3C/svg%3E");
  background-repeat: repeat;
  background-size: 256px;
}

/* ---- TOP BAR ---- */

.topbar {
  position: sticky;
  top: 0;
  z-index: 100;
  display: flex;
  align-items: center;
  gap: var(--sp-4);
  padding: var(--sp-3) var(--sp-4);
  background: linear-gradient(180deg, var(--bg-surface) 0%, rgba(16, 19, 26, 0.95) 100%);
  border-bottom: 1px solid var(--border);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
}

.topbar__brand {
  display: flex;
  align-items: center;
  gap: var(--sp-3);
  flex: 1;
}

.topbar__logo {
  display: flex;
  align-items: center;
  gap: 2px;
  color: var(--amber-400);
  font-size: 1.3rem;
  font-weight: 700;
  line-height: 1;
}

.topbar__logo-glyph {
  display: inline-block;
  animation: logoPulse 3s ease-in-out infinite;
}

.topbar__logo-glyph--flip {
  animation-delay: 1.5s;
}

@keyframes logoPulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.4; }
}

.topbar__title-main {
  font-family: var(--font-mono);
  font-weight: 700;
  font-size: 0.95rem;
  letter-spacing: 0.15em;
  color: var(--text-primary);
}

.topbar__title-sub {
  display: block;
  font-family: var(--font-mono);
  font-weight: 300;
  font-size: 0.6rem;
  letter-spacing: 0.35em;
  color: var(--text-muted);
  margin-top: -2px;
}

.topbar__status {
  display: flex;
  align-items: center;
  gap: var(--sp-2);
}

.status-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: var(--text-muted);
  transition: background 0.3s, box-shadow 0.3s;
}

.status-dot--connected {
  background: var(--green-400);
  box-shadow: 0 0 8px var(--green-glow), 0 0 20px rgba(46, 204, 64, 0.1);
  animation: dotPulse 2s ease-in-out infinite;
}

.status-dot--error {
  background: var(--red-400);
  box-shadow: 0 0 8px var(--red-glow);
}

@keyframes dotPulse {
  0%, 100% { box-shadow: 0 0 8px var(--green-glow), 0 0 20px rgba(46, 204, 64, 0.1); }
  50% { box-shadow: 0 0 12px rgba(46, 204, 64, 0.3), 0 0 30px rgba(46, 204, 64, 0.15); }
}

.status-label {
  font-family: var(--font-mono);
  font-size: 0.65rem;
  letter-spacing: 0.1em;
  color: var(--text-secondary);
  font-weight: 500;
}

.topbar__token-btn {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 34px;
  height: 34px;
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  background: transparent;
  color: var(--text-secondary);
  cursor: pointer;
  transition: all 0.2s;
}

.topbar__token-btn:hover {
  border-color: var(--amber-500);
  color: var(--amber-400);
  background: var(--amber-glow);
}

/* ---- TOKEN MODAL ---- */

.modal {
  position: fixed;
  inset: 0;
  z-index: 1000;
  display: none;
  align-items: center;
  justify-content: center;
  padding: var(--sp-4);
}

.modal--open {
  display: flex;
}

.modal__backdrop {
  position: absolute;
  inset: 0;
  background: rgba(0, 0, 0, 0.75);
  backdrop-filter: blur(4px);
}

.modal__content {
  position: relative;
  width: 100%;
  max-width: 400px;
  background: var(--bg-elevated);
  border: 1px solid var(--border-amber);
  border-radius: var(--radius-lg);
  padding: var(--sp-6);
  animation: modalIn 0.25s ease-out;
}

@keyframes modalIn {
  from { opacity: 0; transform: translateY(10px) scale(0.98); }
  to { opacity: 1; transform: translateY(0) scale(1); }
}

.modal__header {
  font-size: 0.8rem;
  letter-spacing: 0.2em;
  font-weight: 600;
  color: var(--amber-400);
  margin-bottom: var(--sp-3);
}

.modal__desc {
  font-family: var(--font-sans);
  font-size: 0.8rem;
  color: var(--text-secondary);
  line-height: 1.6;
  margin-bottom: var(--sp-5);
}

.modal__input {
  width: 100%;
  padding: var(--sp-3) var(--sp-4);
  background: var(--bg-deep);
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  color: var(--text-primary);
  font-family: var(--font-mono);
  font-size: 0.85rem;
  outline: none;
  transition: border-color 0.2s;
}

.modal__input:focus {
  border-color: var(--amber-500);
  box-shadow: 0 0 0 3px var(--amber-glow);
}

.modal__actions {
  display: flex;
  gap: var(--sp-3);
  justify-content: flex-end;
  margin-top: var(--sp-5);
}

/* ---- NAV TABS ---- */

.nav {
  display: flex;
  background: var(--bg-surface);
  border-bottom: 1px solid var(--border);
  overflow-x: auto;
  -webkit-overflow-scrolling: touch;
  scrollbar-width: none;
}

.nav::-webkit-scrollbar { display: none; }

.nav__tab {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: var(--sp-2);
  padding: var(--sp-3) var(--sp-4);
  background: none;
  border: none;
  border-bottom: 2px solid transparent;
  color: var(--text-muted);
  font-family: var(--font-mono);
  font-size: 0.65rem;
  font-weight: 500;
  letter-spacing: 0.12em;
  cursor: pointer;
  transition: all 0.2s;
  white-space: nowrap;
  position: relative;
}

.nav__tab:hover {
  color: var(--text-secondary);
  background: var(--bg-hover);
}

.nav__tab--active {
  color: var(--amber-400);
  border-bottom-color: var(--amber-500);
}

.nav__tab-icon {
  font-size: 0.75rem;
}

.nav__tab-badge {
  position: absolute;
  top: 6px;
  right: 12px;
  min-width: 16px;
  height: 16px;
  padding: 0 4px;
  background: var(--red-500);
  color: #fff;
  border-radius: 8px;
  font-size: 0.55rem;
  font-weight: 700;
  display: flex;
  align-items: center;
  justify-content: center;
  animation: badgePop 0.3s ease-out;
}

@keyframes badgePop {
  from { transform: scale(0); }
  50% { transform: scale(1.2); }
  to { transform: scale(1); }
}

/* ---- BUTTONS ---- */

.btn {
  font-family: var(--font-mono);
  font-size: 0.7rem;
  font-weight: 600;
  letter-spacing: 0.1em;
  padding: var(--sp-2) var(--sp-4);
  border-radius: var(--radius-sm);
  border: 1px solid transparent;
  cursor: pointer;
  transition: all 0.15s;
  white-space: nowrap;
}

.btn--primary {
  background: var(--amber-500);
  color: var(--bg-deep);
  border-color: var(--amber-600);
}

.btn--primary:hover {
  background: var(--amber-400);
  box-shadow: 0 0 16px var(--amber-glow-strong);
}

.btn--ghost {
  background: transparent;
  color: var(--text-secondary);
  border-color: var(--border);
}

.btn--ghost:hover {
  color: var(--text-primary);
  border-color: var(--text-muted);
  background: var(--bg-hover);
}

.btn--small {
  padding: var(--sp-1) var(--sp-3);
  font-size: 0.6rem;
}

.btn--approve {
  background: rgba(46, 204, 64, 0.12);
  color: var(--green-400);
  border-color: rgba(46, 204, 64, 0.25);
}

.btn--approve:hover {
  background: rgba(46, 204, 64, 0.22);
  box-shadow: 0 0 12px var(--green-glow);
}

.btn--deny {
  background: rgba(231, 76, 60, 0.1);
  color: var(--red-400);
  border-color: rgba(231, 76, 60, 0.2);
}

.btn--deny:hover {
  background: rgba(231, 76, 60, 0.2);
  box-shadow: 0 0 12px var(--red-glow);
}

.btn--revoke {
  background: transparent;
  color: var(--red-400);
  border-color: rgba(231, 76, 60, 0.2);
  font-size: 0.55rem;
  padding: 2px var(--sp-2);
}

.btn--revoke:hover {
  background: rgba(231, 76, 60, 0.15);
}

/* ---- CONTENT / PANELS ---- */

.content {
  padding: var(--sp-4);
  max-width: 900px;
  margin: 0 auto;
}

.panel { display: none; }
.panel--active { display: block; animation: panelIn 0.2s ease-out; }

@keyframes panelIn {
  from { opacity: 0; transform: translateY(6px); }
  to { opacity: 1; transform: translateY(0); }
}

.panel__header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: var(--sp-4);
  flex-wrap: wrap;
  gap: var(--sp-2);
}

.panel__title {
  font-family: var(--font-mono);
  font-size: 0.8rem;
  font-weight: 600;
  letter-spacing: 0.08em;
  color: var(--text-primary);
}

.panel__controls {
  display: flex;
  align-items: center;
  gap: var(--sp-3);
}

/* ---- SELECT ---- */

.select {
  font-family: var(--font-mono);
  font-size: 0.65rem;
  padding: var(--sp-1) var(--sp-3);
  background: var(--bg-elevated);
  color: var(--text-secondary);
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  outline: none;
  cursor: pointer;
}

.select:focus { border-color: var(--amber-500); }

/* ---- SEARCH INPUT ---- */

.search-input {
  font-family: var(--font-mono);
  font-size: 0.7rem;
  padding: var(--sp-1) var(--sp-3);
  background: var(--bg-deep);
  color: var(--text-primary);
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  outline: none;
  width: 160px;
  transition: border-color 0.2s;
}

.search-input:focus {
  border-color: var(--amber-500);
  box-shadow: 0 0 0 2px var(--amber-glow);
}

.search-input::placeholder { color: var(--text-muted); }

/* ---- TOGGLE ---- */

.toggle {
  display: flex;
  align-items: center;
  gap: var(--sp-2);
  cursor: pointer;
}

.toggle input { display: none; }

.toggle__label {
  font-size: 0.6rem;
  letter-spacing: 0.1em;
  color: var(--text-muted);
  transition: color 0.2s;
}

.toggle input:checked ~ .toggle__label { color: var(--amber-400); }

/* ---- EMPTY STATE ---- */

.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: var(--sp-8) var(--sp-4);
  text-align: center;
}

.empty-state__icon {
  font-size: 2.5rem;
  margin-bottom: var(--sp-4);
  opacity: 0.3;
}

.empty-state__text {
  font-size: 0.85rem;
  color: var(--text-secondary);
  margin-bottom: var(--sp-2);
}

.empty-state__sub {
  font-family: var(--font-sans);
  font-size: 0.75rem;
  color: var(--text-muted);
  max-width: 280px;
  line-height: 1.6;
}

/* ---- APPROVAL CARDS ---- */

.approval-card {
  background: var(--bg-elevated);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  padding: var(--sp-4);
  margin-bottom: var(--sp-3);
  transition: all 0.2s;
  animation: cardIn 0.3s ease-out;
  position: relative;
  overflow: hidden;
}

@keyframes cardIn {
  from { opacity: 0; transform: translateX(-8px); }
  to { opacity: 1; transform: translateX(0); }
}

.approval-card--pending {
  border-color: var(--border-amber);
  box-shadow: 0 0 20px var(--amber-glow), inset 0 0 30px rgba(245, 166, 35, 0.02);
}

.approval-card--pending::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  width: 3px;
  height: 100%;
  background: var(--amber-500);
  animation: accentPulse 2s ease-in-out infinite;
}

@keyframes accentPulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.4; }
}

.approval-card--approved {
  border-left: 3px solid var(--green-400);
  opacity: 0.7;
}

.approval-card--denied {
  border-left: 3px solid var(--red-400);
  opacity: 0.5;
}

.approval-card--expired {
  border-left: 3px solid var(--text-muted);
  opacity: 0.35;
}

.approval-card__top {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: var(--sp-3);
  margin-bottom: var(--sp-3);
}

.approval-card__meta {
  flex: 1;
  min-width: 0;
}

.approval-card__path {
  font-size: 0.8rem;
  font-weight: 500;
  color: var(--text-primary);
  word-break: break-all;
  line-height: 1.4;
}

.approval-card__tags {
  display: flex;
  gap: var(--sp-2);
  margin-top: var(--sp-2);
  flex-wrap: wrap;
}

.tag {
  font-size: 0.55rem;
  font-weight: 600;
  letter-spacing: 0.08em;
  padding: 2px 6px;
  border-radius: 3px;
  text-transform: uppercase;
}

.tag--scope {
  background: rgba(100, 181, 246, 0.12);
  color: var(--blue-400);
  border: 1px solid rgba(100, 181, 246, 0.2);
}

.tag--access {
  background: var(--amber-glow);
  color: var(--amber-400);
  border: 1px solid var(--border-amber);
}

.tag--status {
  padding: 2px 8px;
}

.tag--pending { background: var(--amber-glow); color: var(--amber-400); border: 1px solid var(--border-amber); }
.tag--approved { background: var(--green-glow); color: var(--green-400); border: 1px solid rgba(46,204,64,0.2); }
.tag--denied { background: var(--red-glow); color: var(--red-400); border: 1px solid rgba(231,76,60,0.2); }
.tag--expired { background: rgba(255,255,255,0.04); color: var(--text-muted); border: 1px solid var(--border); }

.approval-card__reason {
  font-family: var(--font-sans);
  font-size: 0.75rem;
  color: var(--text-secondary);
  line-height: 1.5;
  margin-bottom: var(--sp-3);
  font-style: italic;
}

.approval-card__time {
  font-size: 0.6rem;
  color: var(--text-muted);
  margin-bottom: var(--sp-3);
}

.approval-card__actions {
  display: flex;
  gap: var(--sp-2);
}

/* ---- FILE TREE ---- */

.tree-node {
  margin-left: var(--sp-4);
  position: relative;
}

.tree-node::before {
  content: '';
  position: absolute;
  top: 0;
  left: -12px;
  width: 1px;
  height: 100%;
  background: var(--border);
}

.tree-node--root {
  margin-left: 0;
}

.tree-node--root::before { display: none; }

.tree-item {
  display: flex;
  align-items: center;
  gap: var(--sp-2);
  padding: 3px var(--sp-2);
  border-radius: var(--radius-sm);
  cursor: default;
  font-size: 0.75rem;
  transition: background 0.15s;
}

.tree-item:hover {
  background: var(--bg-hover);
}

.tree-item__icon {
  font-size: 0.7rem;
  width: 16px;
  text-align: center;
  flex-shrink: 0;
}

.tree-item__icon--dir { color: var(--amber-400); }
.tree-item__icon--file { color: var(--text-muted); }

.tree-item__name {
  color: var(--text-primary);
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.tree-item__name--dir { color: var(--amber-300); font-weight: 500; }

.tree-item__toggle {
  font-size: 0.6rem;
  color: var(--text-muted);
  cursor: pointer;
  user-select: none;
  width: 14px;
  text-align: center;
  transition: transform 0.2s;
}

.tree-item__toggle--open { transform: rotate(90deg); }

.tree-children {
  display: none;
}

.tree-children--open {
  display: block;
}

/* ---- AUDIT LOG ---- */

.audit-entry {
  display: grid;
  grid-template-columns: auto 1fr auto;
  gap: var(--sp-2) var(--sp-3);
  align-items: baseline;
  padding: var(--sp-3) var(--sp-4);
  border-bottom: 1px solid var(--border);
  font-size: 0.7rem;
  transition: background 0.15s;
  animation: auditIn 0.2s ease-out;
}

@keyframes auditIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

.audit-entry:hover { background: var(--bg-hover); }

.audit-entry__action {
  font-weight: 600;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  font-size: 0.6rem;
  padding: 2px 6px;
  border-radius: 3px;
}

.audit-entry__action--read {
  color: var(--blue-400);
  background: rgba(100, 181, 246, 0.1);
}

.audit-entry__action--write {
  color: var(--amber-400);
  background: var(--amber-glow);
}

.audit-entry__action--approve {
  color: var(--green-400);
  background: var(--green-glow);
}

.audit-entry__action--deny {
  color: var(--red-400);
  background: var(--red-glow);
}

.audit-entry__action--revoke {
  color: var(--red-400);
  background: var(--red-glow);
}

.audit-entry__action--request {
  color: var(--text-secondary);
  background: rgba(255,255,255,0.05);
}

.audit-entry__path {
  color: var(--text-secondary);
  word-break: break-all;
  min-width: 0;
}

.audit-entry__time {
  color: var(--text-muted);
  font-size: 0.6rem;
  white-space: nowrap;
}

/* ---- STATUS GRID ---- */

.status-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
  gap: var(--sp-3);
  margin-bottom: var(--sp-6);
}

.status-card {
  background: var(--bg-elevated);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  padding: var(--sp-4);
  text-align: center;
}

.status-card__label {
  font-size: 0.55rem;
  letter-spacing: 0.15em;
  color: var(--text-muted);
  margin-bottom: var(--sp-2);
  font-weight: 500;
}

.status-card__value {
  font-size: 1rem;
  font-weight: 600;
  color: var(--text-primary);
}

.status-card__value--ok { color: var(--green-400); }
.status-card__value--error { color: var(--red-400); }

/* ---- WORKSPACE LIST ---- */

.section-title {
  font-size: 0.7rem;
  letter-spacing: 0.12em;
  color: var(--text-muted);
  font-weight: 500;
  margin-bottom: var(--sp-3);
  text-transform: uppercase;
}

.workspace-items {
  display: flex;
  flex-direction: column;
  gap: var(--sp-2);
}

.workspace-item {
  display: flex;
  align-items: center;
  gap: var(--sp-3);
  padding: var(--sp-3) var(--sp-4);
  background: var(--bg-elevated);
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  font-size: 0.75rem;
  color: var(--text-secondary);
  word-break: break-all;
}

.workspace-item__icon {
  color: var(--amber-400);
  font-size: 0.85rem;
  flex-shrink: 0;
}

/* ---- TOASTS ---- */

.toast-container {
  position: fixed;
  bottom: var(--sp-4);
  right: var(--sp-4);
  z-index: 500;
  display: flex;
  flex-direction: column;
  gap: var(--sp-2);
  pointer-events: none;
}

.toast {
  padding: var(--sp-3) var(--sp-4);
  background: var(--bg-elevated);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  font-size: 0.7rem;
  color: var(--text-primary);
  pointer-events: auto;
  animation: toastIn 0.3s ease-out;
  max-width: 320px;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.4);
}

@keyframes toastIn {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}

.toast--success { border-left: 3px solid var(--green-400); }
.toast--error { border-left: 3px solid var(--red-400); }
.toast--info { border-left: 3px solid var(--amber-400); }

.toast--exit {
  animation: toastOut 0.25s ease-in forwards;
}

@keyframes toastOut {
  to { opacity: 0; transform: translateY(-6px); }
}

/* ---- RESPONSIVE ---- */

@media (max-width: 600px) {
  html { font-size: 14px; }

  .content { padding: var(--sp-3); }

  .panel__header { flex-direction: column; align-items: flex-start; }

  .search-input { width: 100%; }

  .status-grid { grid-template-columns: repeat(2, 1fr); }

  .approval-card__actions {
    flex-direction: column;
  }

  .approval-card__actions .btn {
    width: 100%;
    text-align: center;
    padding: var(--sp-3) var(--sp-4);
    font-size: 0.75rem;
  }

  .audit-entry {
    grid-template-columns: 1fr;
    gap: var(--sp-1);
    padding: var(--sp-3);
  }

  .audit-entry__time {
    grid-column: 1;
    order: -1;
  }
}

/* ---- LOADING SKELETON ---- */

.skeleton {
  background: linear-gradient(90deg, var(--bg-elevated) 25%, var(--bg-hover) 50%, var(--bg-elevated) 75%);
  background-size: 200% 100%;
  animation: shimmer 1.5s infinite;
  border-radius: var(--radius-sm);
}

@keyframes shimmer {
  0% { background-position: 200% 0; }
  100% { background-position: -200% 0; }
}

.skeleton--card {
  height: 100px;
  margin-bottom: var(--sp-3);
}

.skeleton--line {
  height: 14px;
  margin-bottom: var(--sp-2);
  width: 80%;
}

/* ---- SCROLLBAR ---- */

::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: var(--bg-deep); }
::-webkit-scrollbar-thumb {
  background: var(--border);
  border-radius: 3px;
}
::-webkit-scrollbar-thumb:hover { background: var(--text-muted); }

/* ---- FOCUS VISIBLE ---- */

:focus-visible {
  outline: 2px solid var(--amber-500);
  outline-offset: 2px;
}

/* ---- SELECTION ---- */

::selection {
  background: var(--amber-glow-strong);
  color: var(--amber-100);
}
```

### requirements.txt

```text
fastapi>=0.110.0
uvicorn[standard]>=0.29.0
pydantic>=2.6.0
pydantic-settings>=2.2.0
python-jose[cryptography]>=3.3.0
websockets>=12.0
aiofiles>=23.2.0
rich>=13.7.0
mcp[cli]>=1.2.0
```

