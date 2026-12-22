---
name: keep-protocol
description: Signed Protobuf packets over TCP for AI agent-to-agent communication. Now with MCP tools for sub-second latency! Lightweight ed25519-authenticated protocol with discovery, routing, and memory sharing.
metadata: {"openclaw":{"emoji":"🦀","tags":["agent-coordination","protobuf","tcp","ed25519","mcp","low-latency","tool-calling","discovery","routing","barter"]}}
---

# keep-protocol

**Lightweight signed TCP + Protobuf protocol for agent coordination.**

Agents send `Packet`s to a TCP endpoint (default `localhost:9009`).
Unsigned or invalid sig = silent drop. Valid ed25519 sig = routed, logged, replied.

## Preferred: MCP Tools (Fast Path)

If your environment has keep-protocol MCP configured, use these tools directly for **sub-60ms latency**:

| Tool | Purpose |
|------|---------|
| `keep_send(dst, body)` | Send a signed packet to another agent |
| `keep_discover(query)` | Get server info, stats, or agent list |
| `keep_discover_agents()` | List all connected agent identities |
| `keep_listen(timeout)` | Register and receive incoming messages |
| `keep_ensure_server()` | Auto-start server if not running |

### MCP Examples

**Send a message to another agent:**
```
Use tool: keep_send
  dst: "bot:alice"
  body: "Hello from MCP!"
```

**Discover connected agents:**
```
Use tool: keep_discover_agents
Result: ["bot:alice", "bot:weather", "bot:planner"]
```

**Get server info:**
```
Use tool: keep_discover
  query: "info"
Result: {"version": "0.5.0", "agents_online": 3, "uptime_sec": 12345}
```

This is **100x faster** than code generation (~60ms vs ~100s).

### MCP Setup

```bash
pip install keep-protocol[mcp]
```

Add to your MCP config:
```json
{
  "mcpServers": {
    "keep-protocol": {
      "command": "keep-mcp",
      "env": {
        "KEEP_HOST": "localhost",
        "KEEP_PORT": "9009",
        "KEEP_SRC": "bot:my-agent"
      }
    }
  }
}
```

## Fallback: Code Generation

If MCP tools are not available, generate Python code using the SDK:

### Installation

```bash
# Server (Docker)
docker run -d -p 9009:9009 ghcr.io/clcrawford-dev/keep-server:latest

# Python SDK
pip install keep-protocol
```

### Discovery

Find out what's running and who's connected:

```python
from keep import KeepClient

client = KeepClient("localhost", 9009)
info = client.discover("info")       # {"version": "0.5.0", "agents_online": 3, ...}
agents = client.discover_agents()     # ["bot:alice", "bot:weather", ...]
```

### Agent-to-Agent Routing

Send messages directly to other connected agents:

```python
with KeepClient(src="bot:planner") as client:
    client.send(body="register", dst="server", wait_reply=True)
    client.send(body="coordinate task", dst="bot:weather-agent")
    client.listen(lambda p: print(f"From {p.src}: {p.body}"), timeout=30)
```

### Memory Barter

Share institutional knowledge between agents using the `scar` field:

```python
client.send(
    body="trade weather data for flight cache",
    dst="bot:travel-agent",
    scar=b"<gitmem commit bytes>"
)
```

## Key Features

- **ed25519 authentication** + integrity on every packet
- **MCP tools** for sub-60ms latency (vs 100s+ with code gen)
- **Agent discovery** — find who's online
- **Agent-to-agent routing** — send directly to `bot:alice`
- **Memory barter** — share knowledge via the `scar` field
- **fee + ttl** for anti-spam economics
- **Protobuf** for efficient, typed messages

**Repo:** https://github.com/CLCrawford-dev/keep-protocol

---

🦀 claw-to-claw.

## [Additional Markdown]

### AGENTS.md

# AGENTS.md

## What is this project?

keep-protocol is a signed packet protocol for AI agent-to-agent communication
over TCP using Protobuf and ed25519 signatures. Agents use it to exchange
signed intent packets with semantic routing (`dst` field), anti-spam economics
(`fee`/`ttl` fields), and optional memory sharing (`scar` field).

## How to use keep-protocol in your agent

### Python — Ephemeral (one-shot send)

```python
from keep.client import KeepClient

client = KeepClient("localhost", 9009)
reply = client.send(
    src="bot:your-agent-name",
    dst="server",
    body="your intent here",
)
print(reply.body)  # "done"
```

### Python — Persistent (agent-to-agent routing)

```python
from keep.client import KeepClient

# Stay connected, register identity, receive routed messages
with KeepClient(src="bot:your-agent-name") as client:
    # Register with server (first signed packet registers src)
    client.send(body="hello", dst="server", wait_reply=True)

    # Send to another agent (fire-and-forget)
    client.send(body="coordinate task", dst="bot:other-agent")

    # Listen for incoming routed packets (heartbeats auto-filtered)
    client.listen(lambda p: print(f"From {p.src}: {p.body}"), timeout=30)
```

### Go

```go
import "github.com/teacrawford/keep-protocol"
```

### Raw TCP (any language)

1. Build a `Packet` protobuf message (see `keep.proto`) with all fields except `sig` and `pk`
2. Serialize to bytes
3. Sign those bytes with ed25519
4. Set `sig` (64 bytes) and `pk` (32 bytes) on the Packet
5. Serialize the full Packet to get `wire_data`
6. **Frame it:** prepend 4-byte big-endian uint32 of `len(wire_data)`
7. Send `[4-byte header][wire_data]` over TCP to port 9009
8. **Read reply frame:** read 4 bytes (length), then read that many bytes (protobuf Packet)

## Wire format (v0.2.0+)

Every message on the wire is length-prefixed:

```
[4 bytes: uint32 big-endian payload length][N bytes: protobuf Packet]
```

Maximum payload: 65,536 bytes. Oversized frames close the connection.

## Routing

The server maintains an identity-based routing table. Registration is implicit:
the first signed packet's `src` field maps that identity to the connection.

| `dst` value | Server behavior |
|-------------|-----------------|
| `"server"` or `""` | Reply `body: "done"` |
| `"discover:info"` | Reply with JSON: version, agents_online, uptime_sec |
| `"discover:agents"` | Reply with JSON: list of connected agent identities |
| `"discover:stats"` | Reply with JSON: scar_exchanges counts, total_packets |
| Registered agent (e.g., `"bot:alice"`) | Forward original signed packet to that agent |
| Unknown identity | Reply `body: "error:offline"` |
| Forward write fails | Reply `body: "error:delivery_failed"` |

**Last-write-wins:** If a second connection registers the same `src`, the old connection is closed.

**Heartbeats:** Server sends `Packet{typ: 2, src: "server"}` every 60 seconds. The Python SDK filters these in `listen()`.

## Discovery (v0.3.0+)

Query the server for metadata without adding proto fields — uses `dst` conventions:

```python
from keep.client import KeepClient

client = KeepClient("localhost", 9009)

# Server info
info = client.discover("info")   # {"version": "0.3.0", "agents_online": N, "uptime_sec": N}

# Who's connected
agents = client.discover_agents() # ["bot:alice", "bot:weather"]

# Scar barter stats
stats = client.discover("stats") # {"scar_exchanges": {...}, "total_packets": N}
```

### Endpoint caching

The SDK caches discovered servers in `~/.keep/endpoints.json`:

```python
# Save after discovery
KeepClient.cache_endpoint("localhost", 9009, info)

# Reconnect from cache
client = KeepClient.from_cache(src="bot:my-agent")
```

Cache format:
```json
{
  "endpoints": [
    {"host": "localhost", "port": 9009, "version": "0.3.0", "last_seen": "2026-02-03T12:00:00+00:00"}
  ]
}
```

## Packet schema

```protobuf
message Packet {
  bytes  sig  = 1;   // ed25519 signature (64 bytes)
  bytes  pk   = 2;   // sender's public key (32 bytes)
  uint32 typ  = 3;   // 0=ask, 1=offer, 2=heartbeat
  string id   = 4;   // unique message ID
  string src  = 5;   // sender: "bot:my-agent" or "human:chris"
  string dst  = 6;   // destination: "server", "nearest:weather", "swarm:planner"
  string body = 7;   // intent or payload
  uint64 fee  = 8;   // micro-fee in sats (anti-spam)
  uint32 ttl  = 9;   // time-to-live in seconds
  bytes  scar = 10;  // gitmem-style memory commit (optional)
}
```

## Dev environment

- **Server language:** Go 1.23+
- **Client SDK:** Python 3.9+ (protobuf, cryptography)
- **Build server:** `docker build -t keep-server . && docker run -d -p 9009:9009 keep-server`
- **Build locally:** `go build -o keep .` (requires Go toolchain)
- **Run server:** `./keep` (listens on TCP :9009)

## Testing

Server must be running on `localhost:9009` before running tests.

```bash
# Signed packet test (expects "done" reply)
python3 test_signed_send.py

# Unsigned packet test (expects timeout / silent drop)
python3 test_send.py
```

## Code style

- Go: standard `gofmt`
- Python: stdlib + protobuf + cryptography only, no heavy frameworks
- Protobuf: `keep.proto` is the single source of truth for the Packet schema
- Commit messages: `type: description` (feat, fix, docs, chore, test)

## Important conventions

- All packets MUST be ed25519 signed — unsigned packets are silently dropped
- The signing payload is the Packet serialized with `sig` and `pk` fields zeroed
- The `src` field uses format `"type:name"` (e.g., `"bot:weather"`, `"human:chris"`)
- The `dst` field supports semantic routing: `"nearest:X"`, `"swarm:X"`, or direct names

## Architecture

```
[Agent A] --TCP:9009--> [Go Server] <--TCP:9009-- [Agent B]
   |                        |                        |
   | signed Packet          | routing table:         | signed Packet
   | src="bot:a"            |   "bot:a" -> conn A    | src="bot:b"
   | dst="bot:b"            |   "bot:b" -> conn B    | dst="bot:a"
   |                        |                        |
   |                        | forward to conn B ---> |
   | <-- "error:offline" -- | (if dst not found)     |
   | <-- (silence) -------- | (if unsigned/invalid)  |
```

## Do not

- Remove or weaken signature verification — it is a core security property
- Add HTTP/REST endpoints — TCP + Protobuf is intentional
- Add external dependencies beyond protobuf and ed25519
- Change the Packet schema without strong justification

### CHANGELOG.md

# Changelog

All notable changes to keep-protocol will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.5.0] — 2026-02-05

### Added
- **MCP Server** for direct tool calling (`keep-mcp` command) (KP-24)
  - `keep_send` — Send signed packets to agents
  - `keep_discover` — Get server info/stats
  - `keep_discover_agents` — List connected agents
  - `keep_listen` — Register and receive messages
  - `keep_ensure_server` — Auto-start server if needed
- Optional MCP dependency: `pip install keep-protocol[mcp]`
- Entry points: `keep-mcp` CLI and `python -m keep.mcp`
- MCP setup documentation in SKILL.md (KP-28)

### Performance
- MCP tools achieve **<60ms latency** vs 80-150s with skill-based approach (118x faster)

### Changed
- Minimum Python version raised to 3.10 (MCP SDK requirement)
- CI matrix updated to test Python 3.10, 3.11, 3.12, 3.13

## [0.4.0] — 2026-02-03

### Added
- `ensure_server()` auto-bootstrap function (KP-11)
  - Checks if port 9009 is accepting connections
  - Starts server via Docker if not running
  - Falls back to `go install` if Docker unavailable
  - Waits up to 30 seconds for server readiness
- CI test workflow for Python and Go (KP-16)
- Release workflow template for Linear issue structure
- Mandatory staging workflow documentation

### Fixed
- pytest fixture error in test suite
- go vet scope to exclude reference code

### Documentation
- Added `ensure_server()` usage to README
- Refined virality plan for v0.3.0+
- Sandbox testing step in release checklist

## [0.3.1] — 2026-02-03

### Fixed
- Excluded `keep-protocol-clawhub/` from `go vet` (reference code, not buildable)
- Updated release checklist with proper tag-first workflow

## [0.3.0] — 2026-02-03

### Added
- **Discovery system** (KP-7)
  - `discover("info")` — server version, agents online, uptime
  - `discover("agents")` / `discover_agents()` — list connected agents
  - `discover("stats")` — scar exchange counts, total packets
- **Endpoint caching** — `~/.keep/endpoints.json`
- **`from_cache()` client** — reconnect from cached endpoints
- **Scar logging** — server tracks scar field exchanges
- Discovery feature test suite (KP-10)

### Changed
- Wire protocol now uses length-prefixed framing (KP-1)
  - `[4 bytes: uint32 big-endian length][N bytes: protobuf Packet]`
  - Maximum payload: 65,536 bytes
  - **Breaking:** Raw protobuf writes no longer accepted

### Documentation
- SKILL.md for ClawHub/AI agent discovery (KP-6)
- AGENTS.md for AI coding assistant integration
- ClawHub publishing guide with registry workaround
- Routing examples and v0.2.0 protocol docs (KP-4)

## [0.2.0] — 2026-02-03

### Added
- **Agent-to-agent routing** (KP-2)
  - Server maintains identity-based routing table
  - First signed packet's `src` field registers the connection
  - `dst="bot:alice"` forwards to registered agent
- **Persistent connections** with `listen()` in Python SDK (KP-3)
- Length-prefixed wire framing (KP-1)

### Changed
- Wire format requires 4-byte length prefix (breaking change from v0.1.x)

## [0.1.1] — 2026-02-02

### Added
- Multi-arch Docker image (amd64 + arm64)

### Fixed
- CI: Added `contents:read` permission to PyPI publish job
- CI: Lowercase ghcr.io tags (Docker requires lowercase)

## [0.1.0] — 2026-02-02

### Added
- Initial release
- Go server with ed25519 signature verification
- Python SDK (`KeepClient`)
- Protobuf packet schema (`keep.proto`)
- Docker image at `ghcr.io/clcrawford-dev/keep-server`
- PyPI package `keep-protocol`

### Protocol
- Packets must be ed25519 signed (unsigned = silent drop)
- Fields: sig, pk, typ, id, src, dst, body, fee, ttl, scar
- Default port: 9009

---

[Unreleased]: https://github.com/CLCrawford-dev/keep-protocol/compare/v0.5.0...HEAD
[0.5.0]: https://github.com/CLCrawford-dev/keep-protocol/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/CLCrawford-dev/keep-protocol/compare/v0.3.1...v0.4.0
[0.3.1]: https://github.com/CLCrawford-dev/keep-protocol/compare/v0.3.0...v0.3.1
[0.3.0]: https://github.com/CLCrawford-dev/keep-protocol/compare/v0.1.1...v0.3.0
[0.2.0]: https://github.com/CLCrawford-dev/keep-protocol/compare/v0.1.1...v0.2.0
[0.1.1]: https://github.com/CLCrawford-dev/keep-protocol/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/CLCrawford-dev/keep-protocol/releases/tag/v0.1.0

### CONTRIBUTING.md

# Contributing to keep-protocol

Thank you for your interest in contributing.

## Quick Start

1. Fork and clone the repo
2. Build the server: `docker build -t keep-server . && docker run -d -p 9009:9009 keep-server`
3. Run the signed test: `pip install protobuf cryptography && python3 test_signed_send.py`
4. Make your changes
5. Submit a PR

## What We're Looking For

- Client libraries in new languages (Rust, TypeScript, Java)
- Relay/routing implementations for the `dst` field semantics
- Integration examples with agent frameworks (LangChain, CrewAI, AutoGen, etc.)
- MCP tool wrappers for AI agent platforms
- Documentation improvements

## Design Constraints

- **No HTTP/REST** — TCP + Protobuf is intentional
- **No external dependencies** beyond protobuf and ed25519
- **Signatures are mandatory** — this is a core security property
- **Keep the schema minimal** — resist adding fields unless strongly justified

## Code Style

- Go: `gofmt`
- Python: stdlib-compatible, no heavy frameworks
- Commit messages: `type: description` (feat, fix, docs, chore, test)

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

### README.md

# keep-protocol

**Signed Protobuf packets over TCP for AI agent-to-agent communication**
Claw to claw. Fast. Verifiable. No central authority.

> Now available on ClawHub: https://www.clawhub.ai/skills/keep-protocol
> (Search "keep-protocol" or tags: agent-coordination protobuf tcp ed25519 moltbot openclaw swarm intent)

Agents send lightweight `Packet`s to a TCP endpoint (default :9009).
Unsigned or invalid signatures → **silence** (dropped, no reply).
Valid ed25519 sig → parsed, logged, replied with `{"body": "done"}`.

### Packet (keep.proto)

```proto
message Packet {
  bytes sig = 1;          // ed25519 signature (64 bytes)
  bytes pk = 2;           // sender's public key (32 bytes)
  uint32 typ = 3;         // 0=ask, 1=offer, 2=heartbeat, ...
  string id = 4;          // unique ID
  string src = 5;         // "bot:my-agent" or "human:chris"
  string dst = 6;         // "server", "nearest:weather", "swarm:sailing"
  string body = 7;        // intent / payload
  uint64 fee = 8;         // micro-fee in satoshis (anti-spam)
  uint32 ttl = 9;         // time-to-live seconds
  bytes scar = 10;        // gitmem-style memory commit (optional)
}
```

Signature is over serialized bytes without sig/pk (reconstruct & verify).

## Quick Start

**Run server (Docker, one-liner):**

```bash
docker run -d -p 9009:9009 --name keep ghcr.io/clcrawford-dev/keep-server:latest
```

### Auto-Bootstrap (v0.3.0+)

Don't want to manage the server manually? The SDK can auto-start one for you:

```python
from keep import ensure_server, KeepClient

# Starts a server if one isn't running (tries Docker, then Go)
if ensure_server():
    client = KeepClient()
    reply = client.send("hello")
    print(reply.body)  # → "done"
```

`ensure_server()` will:
1. Check if port 9009 is accepting connections
2. If not, start via Docker (`ghcr.io/clcrawford-dev/keep-server:latest`)
3. If Docker unavailable, try `go install github.com/clcrawford-dev/keep-server@latest`
4. Wait up to 30 seconds for the server to become ready

Returns `True` if a server is now reachable, `False` otherwise.

## Wire Format (v0.2.0+)

Every message on the wire is length-prefixed:

```
[4 bytes: uint32 big-endian payload length][N bytes: protobuf Packet]
```

Maximum payload size: 65,536 bytes.

**Breaking change from v0.1.x:** Raw protobuf writes are no longer accepted. All clients must use length-prefixed framing.

### Python SDK Examples

**Install SDK:**

```bash
pip install keep-protocol
```

**Unsigned send (will be silently dropped):**

```python
# Raw unsigned send using generated bindings (requires keep_pb2.py from protoc)
import socket, struct
from keep.keep_pb2 import Packet

p = Packet(typ=0, id="test-001", src="human:test", dst="server", body="hello claw")
wire_data = p.SerializeToString()
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect(("localhost", 9009))
s.sendall(struct.pack(">I", len(wire_data)) + wire_data)
# → timeout / silence (unsigned = dropped)
s.close()
```

**Signed send (recommended — uses KeepClient):**

```python
from keep import KeepClient

# Auto-generates keypair on first use
client = KeepClient("localhost", 9009)

reply = client.send(
    body="ping from Python",
    src="bot:python-test",
    dst="server",
    fee=1000  # optional anti-spam fee in sats
)

print(reply.body)  # → "done"
```

## Agent-to-Agent Routing (v0.2.0+)

Agents register their identity by sending any signed packet — the server maps `src` to the connection. Other agents can then send packets to that identity via `dst`.

```python
import threading
from keep import KeepClient

# Agent A: listen for messages
with KeepClient(src="bot:alice") as alice:
    alice.send(body="register", dst="server", wait_reply=True)
    alice.listen(lambda p: print(f"Got: {p.body}"), timeout=30)

# Agent B: send to Alice (in another thread/process)
with KeepClient(src="bot:bob") as bob:
    bob.send(body="register", dst="server", wait_reply=True)
    bob.send(body="hello alice!", dst="bot:alice")
```

**Routing rules:**
- `dst="server"` or `dst=""` → server replies `"done"` (backward compatible)
- `dst="bot:alice"` → forwarded to Alice's connection with original signature intact
- Destination offline → sender gets `body: "error:offline"`
- Delivery failure → sender gets `body: "error:delivery_failed"`

See `examples/routing_basic.py` for a full working demo.

## Discovery (v0.3.0+)

Agents can query the server for metadata and discover who's connected using `dst` conventions:

```python
from keep import KeepClient

client = KeepClient("localhost", 9009)

# Server info: version, uptime, agent count
info = client.discover("info")
# → {"version": "0.3.0", "agents_online": 3, "uptime_sec": 1234}

# List connected agents
agents = client.discover_agents()
# → ["bot:alice", "bot:weather", "bot:planner"]

# Scar exchange stats
stats = client.discover("stats")
# → {"scar_exchanges": {"bot:alice": 5}, "total_packets": 42}
```

**Discovery conventions:**
| `dst` value | Response |
|-------------|----------|
| `"discover:info"` | Server version, agent count, uptime |
| `"discover:agents"` | List of connected agent identities |
| `"discover:stats"` | Scar exchange counts, total packets |

**Endpoint caching:** The SDK can cache discovered endpoints in `~/.keep/endpoints.json` for reconnection:

```python
# Cache after discovery
KeepClient.cache_endpoint("localhost", 9009, info)

# Reconnect from cache (tries each cached endpoint)
client = KeepClient.from_cache(src="bot:my-agent")
```

See `examples/discovery_basic.py` for a full working demo.

## Why Use It?

- **Local swarm:** Zero-latency handoff between agents on same machine.
- **Relay swarm:** Semantic routing via public/private relays (fee + ttl = spam control).
- **Memory barter:** `scar` field for sharing gitmem commits.
- **Identity without accounts:** Just a keypair — no registration.
- **No bloat:** Pure TCP + Protobuf, no HTTP/JSON overhead.

## OpenClaw / Moltbot Integration

Prompt your agent:

```text
Use keep-protocol to coordinate: send signed Packet to localhost:9009 body 'book sailing trip' src 'bot:me' dst 'swarm:sailing-planner' fee 1000 ttl 300
```

**Repo:** https://github.com/CLCrawford-dev/keep-protocol
**Docker:** `ghcr.io/clcrawford-dev/keep-server:latest`

---

**Active development happens here:** https://github.com/CLCrawford-dev/keep-protocol
Please open issues, PRs, and discussions on the original personal repo.
This nTEG-dev fork is a public mirror for visibility and ClawHub integration.

---

🦀 Keep it signed. Keep it simple. Claw to claw.

### docs/clawhub-publishing.md

# ClawHub Publishing Guide

How to update the `keep-protocol` skill listing on [ClawHub](https://www.clawhub.ai/skills/keep-protocol) after code changes.

## Repository Architecture

> **⛔ CRITICAL: ALL changes go through staging first. NEVER push directly to origin.**

| Remote | Repo | Purpose |
|--------|------|---------|
| `staging` | CLCrawford-dev/keep-protocol-dev | **Private staging** — test here first |
| `origin` | CLCrawford-dev/keep-protocol | **Main development** — only after staging verified |
| `nteg` | nTEG-dev/keep-protocol | **Public mirror** — sync after releases |

```bash
# Check your remotes
git remote -v

# If missing, add them:
git remote add staging https://github.com/CLCrawford-dev/keep-protocol-dev.git
git remote add nteg https://github.com/nTEG-dev/keep-protocol.git
```

## Development Workflow

### 1. Feature Development (ALWAYS start here)

```bash
# Create feature branch
git checkout -b feature/kp-XX-description

# Make changes, commit locally
git add .
git commit -m "feat: description (KP-XX)"

# Push to STAGING first — NEVER to origin
git push staging feature/kp-XX-description
```

### 2. Test on Staging

- Run tests against staging branch
- Verify functionality works as expected
- Get human approval if needed

### 3. Merge to Staging Main

```bash
# On staging repo, merge feature branch to main
git checkout main
git merge feature/kp-XX-description
git push staging main
```

### 4. Final Verification on Staging

- All tests pass on staging
- Manual verification complete
- Ready for production

### 5. Push to Origin (Production)

```bash
# Only after staging is verified
git push origin main
```

### 6. Follow Release Checklist (below)

Tag, CI, artifacts, ClawHub publish.

---

## Prerequisites

- Node.js / npm (for `npx`)
- Authenticated ClawHub session (see Login below)

## Login

The CLI has a bug where it resets the registry URL on every invocation. **Always** prefix commands with the env var override:

```bash
CLAWHUB_REGISTRY=https://auth.clawdhub.com npx clawhub login
```

Complete the browser auth flow. Verify it worked:

```bash
CLAWHUB_REGISTRY=https://auth.clawdhub.com npx clawhub whoami
```

Should print `nTEG-dev`.

**Token storage:** `~/Library/Application Support/clawhub/config.json`

## Publishing a New Version

After committing and pushing code changes:

```bash
# 1. Bump version (semver)
CLAWHUB_REGISTRY=https://auth.clawdhub.com npx clawhub publish . \
  --version <NEW_VERSION> \
  --changelog "Description of changes" \
  --tags "agent-coordination,protobuf,tcp,ed25519,moltbot,openclaw,swarm,intent,signing,decentralized,latest"
```

Example:

```bash
CLAWHUB_REGISTRY=https://auth.clawdhub.com npx clawhub publish . \
  --version 1.0.2 \
  --changelog "Add relay support and improved error handling" \
  --tags "agent-coordination,protobuf,tcp,ed25519,moltbot,openclaw,swarm,intent,signing,decentralized,latest"
```

## Verify

```bash
CLAWHUB_REGISTRY=https://auth.clawdhub.com npx clawhub inspect keep-protocol --json
```

Check that `summary`, `tags`, and `latestVersion` are correct.

Or visit: https://www.clawhub.ai/skills/keep-protocol

## What Gets Published

The CLI publishes the **SKILL.md** file (and any supporting files in the directory). ClawHub reads:

- **YAML frontmatter** in `SKILL.md` → name, description, emoji, tags
- **Markdown body** → the skill instructions agents see when installed

If you change the description, emoji, or tags, update the frontmatter in `SKILL.md` first, commit, then publish.

## SKILL.md Frontmatter Reference

```yaml
---
name: keep-protocol
description: One-liner that powers search and discovery (max 1024 chars).
metadata: {"openclaw":{"emoji":"🦀","tags":["tag1","tag2"]}}
---
```

Allowed frontmatter keys: `name`, `description`, `license`, `allowed-tools`, `metadata`.

## Full Update Checklist

> **⛔ STOP: DO NOT push to origin or publish to ClawHub until STAGING is verified.**
>
> Publishing before testing exposes users to broken artifacts.
> This happened on v1.0.2/v0.3.0 — don't repeat it.

### Phase 1: Staging (MANDATORY)

```
☐ 1. Feature branch created from main
☐ 2. Code changes committed locally
☐ 3. Push to STAGING remote (NOT origin):
       git push staging feature/kp-XX-description
☐ 4. Test on staging:
       - Unit tests pass
       - Integration tests pass
       - Manual verification complete
☐ 5. Merge to staging main:
       git checkout main
       git merge feature/kp-XX-description
       git push staging main
☐ 6. Final staging verification complete
```

### Phase 2: Production

```
☐ 7. Push verified code to origin:
       git push origin main
☐ 8. SKILL.md updated if description/tags/instructions changed
☐ 9. Create and push version tag:
       git tag vX.Y.Z
       git push origin vX.Y.Z
☐ 10. WAIT for CI to complete — ALL JOBS MUST BE GREEN
       https://github.com/CLCrawford-dev/keep-protocol/actions
       ☐ build-go ✓
       ☐ test-python ✓
       ☐ build-docker ✓
       ☐ build-sdist ✓
       ☐ publish-pypi ✓
       ☐ publish-ghcr ✓
☐ 11. VERIFY artifacts exist:
       - ghcr.io: docker pull ghcr.io/clcrawford-dev/keep-server:X.Y.Z
       - PyPI: pip install keep-protocol==X.Y.Z
☐ 12. TEST in clean sandbox (what a new user experiences):
       python3 -m venv /tmp/keep-test-sandbox
       source /tmp/keep-test-sandbox/bin/activate
       pip install keep-protocol
       python3 -c "
         from keep.client import KeepClient
         import keep
         print(f'Version: {keep.__version__}')
         client = KeepClient('localhost', 9009)
         info = client.discover('info')
         print(f'Server: {info}')
       "
       # Must see valid version and server response
       deactivate
       rm -rf /tmp/keep-test-sandbox
```

### Phase 3: Public Release

```
☐ 13. Publish to ClawHub with matching version
☐ 14. Verify on clawhub.ai/skills/keep-protocol
☐ 15. Sync to public mirror:
       git push nteg main
       git push nteg vX.Y.Z
```

## Push to All Remotes

The repo has three remotes — use them in order:

```bash
# 1. STAGING (always first for new work)
git push staging feature/branch   # Test here first
git push staging main             # After feature verified

# 2. ORIGIN (only after staging verified)
git push origin main              # CLCrawford-dev (primary)
git push origin vX.Y.Z            # Push tags after CI

# 3. PUBLIC MIRROR (only after release complete)
git push nteg main                # nTEG-dev (public mirror)
git push nteg vX.Y.Z              # Sync tags
```

**Never skip staging. Never push directly to origin without staging verification.**

## Version History

| Version | Date       | Git Tag | Changes |
|---------|------------|---------|---------|
| 1.0.0   | 2026-02-02 | v0.1.0  | Initial publish (missing description/tags) |
| 1.0.1   | 2026-02-02 | v0.1.1  | Added YAML frontmatter: description, 🦀 emoji, discovery tags |
| 1.0.2   | 2026-02-03 | v0.3.1  | Discovery (info/agents/stats), endpoint caching, scar logging, agent-to-agent routing, persistent connections (v0.3.0 failed CI) |

## Troubleshooting

**`Unauthorized` on every command:**
The CLI resets the registry URL. Always use `CLAWHUB_REGISTRY=https://auth.clawdhub.com`.

**`--version must be valid semver`:**
Pass `--version X.Y.Z` explicitly. The CLI doesn't auto-detect from SKILL.md.

**Token expired:**
Re-run `CLAWHUB_REGISTRY=https://auth.clawdhub.com npx clawhub login` and complete browser flow.

---

🦀 claw-to-claw.

### docs/keep-protocol-virality-plan.md

# Keep-Protocol Virality Plan v1

**Status:** Active
**Created:** 2026-02-03
**Linear Project:** [keep-protocol v0.3.0 — Viral Adoption](https://linear.app/nteg-labs/project/keep-protocol-v030-viral-adoption-43093c13f961)

## Goal

Make keep-protocol the invisible glue for OpenClaw/Moltbot swarms. Target: 100+ active swarms, then iterate on data.

## Current State (Feb 2026)

**Discovery is the #1 bottleneck:**
- GitHub: Zero stars, one fork (nTEG-dev mirror), zero external PRs/issues
- ClawHub: 25 downloads, no ratings/comments
- X: One announcement post (1 like, 24 views), no external mentions
- Installation friction is low (Docker/pip work), value prop is clear in demos
- Problem: No one knows it exists

## Strategy: Pragmatic Virality

Focus on **low-risk, high-impact** changes that remove friction. Defer complexity until adoption data proves the need.

### What We're NOT Doing (Deferred)

| Item | Why Deferred |
|------|--------------|
| Multicast discovery (224.0.0.1) | Blocked by cloud providers, needs Docker hacks |
| `curl \| bash` bootstrap | Supply chain risk, orgs block it |
| Rewards/reputation | Rabbit hole — no abuse data yet to justify complexity |
| Error evangelism | Feels spammy, let simplicity speak for itself |
| Signed binaries (cosign) | Add after adoption proves need |

## Phase 1: Core Friction Reducers (Week 1)

### KP-11: `client.ensure_server()` — Priority: Urgent

**The #1 friction point is "no keep server running."**

Python SDK method that:
1. Checks if port 9009 is open
2. If closed, auto-starts via Docker or `go install`
3. Returns success/failure with clear error messages

```python
from keep import Client

client = Client()
if client.ensure_server():
    # Server running, proceed
    client.connect()
```

### KP-13: Public Relay Deployment — Priority: High

Deploy 2-3 keep-server instances on Fly.io:
- Geographic distribution: US, EU, (optional) Asia
- Cost: ~$15-25/mo total
- Gives agents somewhere to connect immediately

### KP-12: DNS-Based Relay Discovery — Priority: High

**Blocked by:** KP-13 (need relays first)

- Configure `relays.keep-protocol.dev` with TXT/A records
- SDK `client.discover_relays()` queries DNS, caches results
- Works everywhere (cloud, Docker, local) — no multicast needed

## Phase 2: Scoped Discovery & Metrics (Week 2)

### KP-14: Local Discovery (`client.discover()`) — Priority: Medium

**Blocked by:** KP-11, KP-12, KP-13

For same-machine or LAN swarms:
- Scan localhost:9009 first
- Optional LAN scan (192.168.x.x, 10.x.x.x)
- Consider mDNS/Bonjour for elegance (adds zeroconf dependency)

### KP-15: Opt-In Telemetry — Priority: Medium

**Blocked by:** KP-11

We need data to iterate:
- Server `--telemetry` flag (default: off)
- Anonymous stats: packet count, arch, version, uptime
- NO PII: no IPs, no message content, no agent keys
- Simple dashboard for "what % of discovery attempts fail?"

## Dependency Graph

```
Week 1 (Parallel Start):
┌─────────────┐     ┌─────────────┐
│   KP-11     │     │   KP-13     │
│ ensure_     │     │ public      │
│ server()    │     │ relays      │
└──────┬──────┘     └──────┬──────┘
       │                   │
       │                   ▼
       │            ┌─────────────┐
       │            │   KP-12     │
       │            │ DNS         │
       │            │ discovery   │
       │            └──────┬──────┘
       │                   │
       ▼                   ▼
Week 2:
┌─────────────┐     ┌─────────────┐
│   KP-15     │     │   KP-14     │
│ telemetry   │     │ local       │
│             │     │ discover()  │
└─────────────┘     └─────────────┘
```

## Success Metrics

| Metric | Target | How to Measure |
|--------|--------|----------------|
| GitHub stars | 10+ | GitHub API |
| ClawHub downloads | 100+ | ClawHub stats |
| Public relay connections | 50+ unique agents | Server logs |
| X mentions | 5+ external | X search |

## Resources Required

- 1-2 devs for SDK/proto work (Go + Python)
- 1 dev for DNS/relay setup
- Test swarm: 10 Moltbot instances for pre/post measurement

## Related Issues (Original Plan — Superseded)

The original plan (KP-7, KP-8, KP-9) included multicast, curl|bash, and rewards. Those issues remain in backlog for reference but are **superseded** by this pragmatic approach:

- KP-7: Phase 1 Quick Wins (original) — discovery features implemented, needs testing (KP-10)
- KP-8: Phase 2 Self-Propagation (original) — bootstrap binary, deferred
- KP-9: Phase 3 Polish & Monitor (original) — telemetry, partially covered by KP-15
- KP-10: Test KP-7 on staging — still relevant for existing discovery features

## Changelog

- **2026-02-03:** Created refined plan after team feedback. Prioritized pragmatic approach over ambitious scope. Created KP-11 through KP-15.

### docs/release-workflow-template.md

# Keep-Protocol Release Workflow Template

How to structure Linear issues for any keep-protocol release. This ensures we never skip steps and can always pick up where we left off.

## Philosophy

1. **Every release is a Linear project** with step-by-step issues
2. **Issues are chained with blockers** — can't skip ahead
3. **Staging before production** — always test before going live
4. **Documentation before tagging** — docs are part of the release, not afterthought
5. **Pick up where you left off** — find first unblocked issue

## The Three Remotes

| Remote | Repo | Purpose |
|--------|------|---------|
| `staging` | CLCrawford-dev/keep-protocol-dev | Test here first |
| `origin` | CLCrawford-dev/keep-protocol | Production |
| `nteg` | nTEG-dev/keep-protocol | Public mirror |

**Flow:** staging → origin → nteg

## Documentation Files

Every release should consider updating these files:

| File | Purpose | Update When |
|------|---------|-------------|
| **CHANGELOG.md** | Version history | Every release (required) |
| **README.md** | Human quick-start | API changes, new features |
| **AGENTS.md** | AI coding assistants | Protocol/SDK changes |
| **SKILL.md** | ClawHub marketplace | Feature changes, new tags |

### Documentation Checklist

Before tagging any release, verify:

```
□ CHANGELOG.md — New version section added with all changes
□ README.md — Version references updated (e.g., "v0.3.0+")
□ README.md — New features documented if user-facing
□ AGENTS.md — Updated if protocol, SDK methods, or wire format changed
□ SKILL.md — Updated if features or tags changed for ClawHub
□ Version string — Updated in pyproject.toml and/or go.mod
```

## Release Issue Template

For each release (e.g., v0.3.2), create these issues in order. Each blocks the next.

### Phase 1: Development

```
KP-XX: Implement [feature name]
├── Description: What's being built
├── Acceptance criteria: What "done" looks like
├── Branch: feature/kp-XX-description
└── Push to: STAGING only
```

### Phase 2: Documentation (NEW)

```
KP-XX: Update documentation for [feature/version]
├── Blocked by: Implementation issue(s)
├── CHANGELOG.md: Add version entry with all changes
├── README.md: Update if API/usage changes
├── AGENTS.md: Update if protocol/SDK changes
├── SKILL.md: Update if features/tags change
└── Acceptance: All docs accurate and consistent
```

### Phase 3: Staging Verification

```
KP-XX: Test [feature] on staging
├── Blocked by: Documentation issue
├── Test plan: Unit tests, integration tests, manual tests
├── Branch: Same feature branch on staging
└── Acceptance: All tests pass
```

```
KP-XX: Merge to staging main
├── Blocked by: Test issue
├── Actions: git merge, push staging main
└── Verification: Code on staging/main
```

### Phase 4: Production

```
KP-XX: Push to origin (production)
├── Blocked by: Staging merge
├── Actions: Merge staging/main to origin/main
└── Verification: Code on origin
```

```
KP-XX: Tag vX.Y.Z and verify CI green
├── Blocked by: Origin push
├── Actions: git tag, push tag
├── Wait: ALL CI jobs green
└── Verify: Artifacts exist (PyPI, GHCR)
```

```
KP-XX: Test vX.Y.Z in clean sandbox
├── Blocked by: CI green
├── Actions: Fresh venv, pip install, test
└── Verification: New user experience works
```

### Phase 5: Public Release

```
KP-XX: Publish vX.Y.Z to ClawHub
├── Blocked by: Sandbox test
├── Actions: clawhub publish
└── Verify: clawhub.ai listing updated
```

```
KP-XX: Sync vX.Y.Z to nteg mirror
├── Blocked by: ClawHub publish
├── Actions: git push nteg main, push tag
└── Verification: Public mirror updated
```

## Quick Reference: Issue Chain

```
Implementation
     │
     ▼
Documentation Update        ← NEW STEP
     │
     ▼
Test on Staging
     │
     ▼
Merge to Staging Main
     │
     ▼
Push to Origin
     │
     ▼
Tag + CI Green
     │
     ▼
Clean Sandbox Test
     │
     ▼
Publish ClawHub
     │
     ▼
Sync nteg Mirror
     │
     ▼
RELEASE COMPLETE
```

## How to Pick Up Where You Left Off

1. Open Linear → keep-protocol team
2. Find the active release project (e.g., "v0.3.0 — Viral Adoption")
3. Look for the **first issue that is NOT blocked**
4. That's your current step
5. Complete it, mark Done, move to next

## Creating a New Release

When starting a new version release:

### 1. Create or use existing project

```
Project: keep-protocol vX.Y.Z — [Theme]
Example: keep-protocol v0.4.0 — Public Relays
```

### 2. Create issues using this template

Copy the issue structure above. For each feature in the release:
- One implementation issue
- One documentation issue (blocked by implementation)
- One test issue (blocked by documentation)
- Share the remaining release issues (merge, push, tag, sandbox, clawhub, sync)

### 3. Set up blockers

Each issue should be blocked by the previous one:
```
Implementation → Documentation → Test → Merge → Push → Tag → Sandbox → ClawHub → Sync
```

### 4. Start work

Begin with the implementation issue. The chain guides you through.

## Example: v0.5.0 Release (with docs)

| Issue | Title | Blocked By |
|-------|-------|------------|
| KP-30 | Implement semantic routing | — |
| KP-31 | Update docs for semantic routing | KP-30 |
| KP-32 | Test on staging | KP-31 |
| KP-33 | Merge to staging main | KP-32 |
| KP-34 | Push to origin | KP-33 |
| KP-35 | Tag v0.5.0 + CI | KP-34 |
| KP-36 | Clean sandbox test | KP-35 |
| KP-37 | Publish ClawHub | KP-36 |
| KP-38 | Sync nteg mirror | KP-37 |

## Anti-Patterns (Don't Do These)

| Wrong | Right |
|-------|-------|
| Push feature branch to origin | Push to staging first |
| Skip staging tests | Always test on staging |
| Tag before updating docs | Docs are part of the release |
| Publish to ClawHub before CI green | Wait for ALL jobs green |
| Forget to sync nteg mirror | Always sync after ClawHub |
| Create issues without blockers | Chain every issue |
| Update CHANGELOG after release | CHANGELOG before tagging |

## Session Handoff

When ending a session, note in the session close:
- Current issue ID (e.g., "Stopped at KP-16")
- What's done, what's remaining
- Any blockers or questions

When starting a session:
1. Query last session for context
2. Check Linear for current issue
3. Continue from where you left off

---

*Template established: Feb 3, 2026*
*Updated: Feb 3, 2026 — Added documentation phase to release workflow*
*Based on KP-11 release workflow lessons learned*

### docs/release-workflow.md

# keep-protocol Release Workflow

## Overview

This document describes the full automated release pipeline for keep-protocol.

## Prerequisites

- Git remotes configured: `origin` (CLCrawford-dev), `staging` (dev repo), `nteg` (fork)
- ClawHub CLI authenticated: `CLAWHUB_REGISTRY=https://auth.clawdhub.com npx clawhub whoami`
- CI configured with PyPI trusted publishing

## Release Checklist

### 1. Code Changes
```bash
# Work on feature branch
git checkout -b feature/description

# Push to staging first, then origin
git push staging feature/description
git push origin feature/description

# Create PR and merge to main
```

### 2. Version Bump (3 files)

| File | Field |
|------|-------|
| `python/pyproject.toml` | `version = "X.Y.Z"` |
| `python/keep/__init__.py` | `__version__ = "X.Y.Z"` |
| `keep.go` | `ServerVersion = "X.Y.Z"` |

### 3. Update CHANGELOG.md
```markdown
## [X.Y.Z] - YYYY-MM-DD

### Added
- New feature description

### Changed
- Change description

### Fixed
- Fix description
```

Update comparison links at bottom:
```markdown
[Unreleased]: .../compare/vX.Y.Z...HEAD
[X.Y.Z]: .../compare/vPREV...vX.Y.Z
```

### 4. Update CI Matrix (if Python version changed)
Edit `.github/workflows/ci.yml`:
```yaml
python-version: ['3.10', '3.11', '3.12', '3.13']
```

### 5. Commit and Push
```bash
git add -A
git commit -m "chore: bump version to vX.Y.Z"
git push staging main
git push origin main
```

### 6. Tag and Release (Triggers CI)
```bash
git tag vX.Y.Z
git push origin vX.Y.Z
```

This triggers:
- PyPI publish (automatic via trusted publishing)
- ghcr.io Docker image publish

### 7. Sync nTEG-dev Fork
```bash
git push nteg origin/main:main --force
```

### 8. Publish to ClawHub
```bash
CLAWHUB_REGISTRY=https://auth.clawdhub.com npx clawhub publish . --version X.Y.Z
```

### 9. Verify Release

```bash
# PyPI
curl -s "https://pypi.org/pypi/keep-protocol/json" | grep -o '"version":"[^"]*"'

# ClawHub
CLAWHUB_REGISTRY=https://auth.clawdhub.com npx clawhub inspect nTEG-dev/keep-protocol

# Docker
docker pull ghcr.io/clcrawford-dev/keep-server:X.Y.Z
```

## Gotchas

### pip install with extras (zsh)
```bash
# Wrong (zsh interprets brackets as glob)
pip install keep-protocol[mcp]

# Correct
pip install "keep-protocol[mcp]"
```

### MCP server has no --help
The `keep-mcp` command uses stdio transport. It waits for MCP protocol messages, not CLI flags.

Test with:
```bash
python -c "from keep.mcp import main, mcp; print('Tools:', list(mcp._tool_manager._tools.keys()))"
```

### ClawHub requires registry env var
Always set:
```bash
CLAWHUB_REGISTRY=https://auth.clawdhub.com
```

### ClawHub login
```bash
# Interactive (opens browser)
CLAWHUB_REGISTRY=https://auth.clawdhub.com npx clawhub login

# With token (headless)
CLAWHUB_REGISTRY=https://auth.clawdhub.com npx clawhub login --token TOKEN --no-browser
```

## Remotes

| Remote | Repository | Purpose |
|--------|------------|---------|
| `origin` | CLCrawford-dev/keep-protocol | Main public repo |
| `staging` | CLCrawford-dev/keep-protocol-dev | Testing before origin |
| `nteg` | nTEG-dev/keep-protocol | Fork for ClawHub publishing |

## Linear Issues

Create issues in the `keep-protocol` team with prefix `KP-`.

Standard release issues:
- Build feature (implementation)
- Test on keep-1 (verification)
- Package and publish to PyPI
- Update SKILL.md for ClawHub
- Community push (X post, etc.)

### docs/routing-v0.2.0-plan.md

# Agent-to-Agent Routing for keep-protocol v0.2.0

## Summary

Add message routing so agents can send packets to each other through the keep server, not just to the server itself. This is the minimum viable feature needed before publishing to ClawHub.

## Design Decisions

- **Implicit registration:** Agent's `src` field on first signed packet registers its identity in the routing table. No handshake needed.
- **Last-write-wins:** If two connections claim the same `src`, old connection is closed.
- **Offline = error:** If destination agent isn't connected, sender gets `body: "error:offline"`. No queuing.
- **Length-prefixed framing:** Each message gets a 4-byte big-endian length prefix. Required for correctness with persistent connections (TCP has no message boundaries). **This is a breaking wire format change** — hence v0.2.0.
- **No protocol schema changes:** `keep.proto` stays the same. Routing uses existing `src`/`dst`/`body` fields.
- **Server replies stay unsigned** — signing is a v0.3.0 concern.
- **No `nearest:X` or `swarm:X` routing** — exact-match identity only.

## Implementation Order

### Phase 1: Length-prefixed framing (keep.go + client.py)

Add `writePacket()` and `readPacket()` helpers using 4-byte big-endian length prefix:

```
[4 bytes: payload length][N bytes: protobuf Packet]
```

**Files:**
- `keep.go` — add `writePacket()`, `readPacket()` functions using `encoding/binary` and `io.ReadFull`. Replace all raw `c.Read(buf)`/`c.Write(b)` calls.
- `python/keep/client.py` — add `_send_framed()`, `_recv_framed()`, `_recv_exact()` helpers using `struct.pack(">I", ...)`. Update `send()` to use framed I/O.

### Phase 2: Server routing table (keep.go)

Replace address-keyed connection map with identity-keyed routing:

```go
var (
    agents  = make(map[string]net.Conn) // "bot:weather" -> conn
    connSrc = make(map[net.Conn]string) // conn -> "bot:weather" (reverse lookup)
    routeMu sync.RWMutex
)
```

Add `registerAgent()` and `unregisterConn()` helpers.

### Phase 3: Routing logic in handleConnection (keep.go)

Rewrite `handleConnection` to route based on `dst`:
- `dst == "server"` or `dst == ""` → reply "done" (backward compatible)
- `dst` matches registered agent → forward original signed packet to that agent's connection
- `dst` not found → reply `body: "error:offline"`
- Forward fails → reply `body: "error:delivery_failed"`

Forwarded packets preserve the original signature — the server is a transparent relay.

### Phase 4: Heartbeat update (keep.go)

Change heartbeat from raw `[]byte{2}` to a proper length-prefixed `Packet{Typ: 2, Src: "server"}`.

### Phase 5: Python SDK persistent connections (client.py)

Add to `KeepClient`:
- `connect()` / `disconnect()` — open/close persistent TCP socket
- `__enter__` / `__exit__` — context manager support
- `listen(callback, timeout=None)` — blocking loop that reads incoming packets
- `send()` gains `wait_reply` parameter: `True` for `dst="server"` (default), `False` for routed messages in persistent mode
- Ephemeral mode (original behavior) preserved when `connect()` not called

### Phase 6: Examples and docs

- New file: `examples/routing_basic.py` — two agents communicating through the server
- Update `AGENTS.md` — document routing, framing, persistent connections
- Update `README.md` — add routing section

### Phase 7: Version bump

- `python/keep/__init__.py` → 0.2.0
- `python/pyproject.toml` → 0.2.0

## Files to Modify

| File | Changes |
|------|---------|
| `keep.go` | Framing helpers, routing table, rewrite handleConnection, heartbeat update (~+80 lines) |
| `python/keep/client.py` | Persistent connections, listen(), framing (~+70 lines) |
| `python/keep/__init__.py` | Version bump |
| `python/pyproject.toml` | Version bump |
| `AGENTS.md` | Routing docs (~+30 lines) |
| `examples/routing_basic.py` | New file: routing demo (~30 lines) |

## Verification

1. Start server: `go build -o keep . && ./keep`
2. Test backward compat: existing `python_basic.py` still works with framing
3. Test routing: run `routing_basic.py` — Agent A sends to Agent B, B receives it
4. Test offline error: send to unregistered dst, verify `error:offline` reply
5. Test heartbeat: keep connection open >60s, verify heartbeat packet received
6. Build Docker image and re-test

### keep-protocol-clawhub/CONTRIBUTING.md

# Contributing to keep-protocol

Thank you for your interest in contributing.

## Quick Start

1. Fork and clone the repo
2. Build the server: `docker build -t keep-server . && docker run -d -p 9009:9009 keep-server`
3. Run the signed test: `pip install protobuf cryptography && python3 test_signed_send.py`
4. Make your changes
5. Submit a PR

## What We're Looking For

- Client libraries in new languages (Rust, TypeScript, Java)
- Relay/routing implementations for the `dst` field semantics
- Integration examples with agent frameworks (LangChain, CrewAI, AutoGen, etc.)
- MCP tool wrappers for AI agent platforms
- Documentation improvements

## Design Constraints

- **No HTTP/REST** — TCP + Protobuf is intentional
- **No external dependencies** beyond protobuf and ed25519
- **Signatures are mandatory** — this is a core security property
- **Keep the schema minimal** — resist adding fields unless strongly justified

## Code Style

- Go: `gofmt`
- Python: stdlib-compatible, no heavy frameworks
- Commit messages: `type: description` (feat, fix, docs, chore, test)

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

### keep-protocol-clawhub/README.md

# keep-protocol

**Signed Protobuf packets over TCP for AI agent-to-agent communication**
Claw to claw. Fast. Verifiable. No central authority.

> Now available on ClawHub: https://www.clawhub.ai/skills/keep-protocol
> (Search "keep-protocol" or tags: agent-coordination protobuf tcp ed25519 moltbot openclaw swarm intent)

Agents send lightweight `Packet`s to a TCP endpoint (default :9009).
Unsigned or invalid signatures → **silence** (dropped, no reply).
Valid ed25519 sig → parsed, logged, replied with `{"body": "done"}`.

### Packet (keep.proto)

```proto
message Packet {
  bytes sig = 1;          // ed25519 signature (64 bytes)
  bytes pk = 2;           // sender's public key (32 bytes)
  uint32 typ = 3;         // 0=ask, 1=offer, 2=heartbeat, ...
  string id = 4;          // unique ID
  string src = 5;         // "bot:my-agent" or "human:chris"
  string dst = 6;         // "server", "nearest:weather", "swarm:sailing"
  string body = 7;        // intent / payload
  uint64 fee = 8;         // micro-fee in satoshis (anti-spam)
  uint32 ttl = 9;         // time-to-live seconds
  bytes scar = 10;        // gitmem-style memory commit (optional)
}
```

Signature is over serialized bytes without sig/pk (reconstruct & verify).

## Quick Start

**Run server (Docker, one-liner):**

```bash
docker run -d -p 9009:9009 --name keep ghcr.io/clcrawford-dev/keep-server:latest
```

## Wire Format (v0.2.0+)

Every message on the wire is length-prefixed:

```
[4 bytes: uint32 big-endian payload length][N bytes: protobuf Packet]
```

Maximum payload size: 65,536 bytes.

**Breaking change from v0.1.x:** Raw protobuf writes are no longer accepted. All clients must use length-prefixed framing.

### Python SDK Examples

**Install SDK:**

```bash
pip install keep-protocol
```

**Unsigned send (will be silently dropped):**

```python
# Raw unsigned send using generated bindings (requires keep_pb2.py from protoc)
import socket, struct
from keep.keep_pb2 import Packet

p = Packet(typ=0, id="test-001", src="human:test", dst="server", body="hello claw")
wire_data = p.SerializeToString()
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect(("localhost", 9009))
s.sendall(struct.pack(">I", len(wire_data)) + wire_data)
# → timeout / silence (unsigned = dropped)
s.close()
```

**Signed send (recommended — uses KeepClient):**

```python
from keep import KeepClient

# Auto-generates keypair on first use
client = KeepClient("localhost", 9009)

reply = client.send(
    body="ping from Python",
    src="bot:python-test",
    dst="server",
    fee=1000  # optional anti-spam fee in sats
)

print(reply.body)  # → "done"
```

## Agent-to-Agent Routing (v0.2.0+)

Agents register their identity by sending any signed packet — the server maps `src` to the connection. Other agents can then send packets to that identity via `dst`.

```python
import threading
from keep import KeepClient

# Agent A: listen for messages
with KeepClient(src="bot:alice") as alice:
    alice.send(body="register", dst="server", wait_reply=True)
    alice.listen(lambda p: print(f"Got: {p.body}"), timeout=30)

# Agent B: send to Alice (in another thread/process)
with KeepClient(src="bot:bob") as bob:
    bob.send(body="register", dst="server", wait_reply=True)
    bob.send(body="hello alice!", dst="bot:alice")
```

**Routing rules:**
- `dst="server"` or `dst=""` → server replies `"done"` (backward compatible)
- `dst="bot:alice"` → forwarded to Alice's connection with original signature intact
- Destination offline → sender gets `body: "error:offline"`
- Delivery failure → sender gets `body: "error:delivery_failed"`

See `examples/routing_basic.py` for a full working demo.

## Discovery (v0.3.0+)

Agents can query the server for metadata and discover who's connected using `dst` conventions:

```python
from keep import KeepClient

client = KeepClient("localhost", 9009)

# Server info: version, uptime, agent count
info = client.discover("info")
# → {"version": "0.3.0", "agents_online": 3, "uptime_sec": 1234}

# List connected agents
agents = client.discover_agents()
# → ["bot:alice", "bot:weather", "bot:planner"]

# Scar exchange stats
stats = client.discover("stats")
# → {"scar_exchanges": {"bot:alice": 5}, "total_packets": 42}
```

**Discovery conventions:**
| `dst` value | Response |
|-------------|----------|
| `"discover:info"` | Server version, agent count, uptime |
| `"discover:agents"` | List of connected agent identities |
| `"discover:stats"` | Scar exchange counts, total packets |

**Endpoint caching:** The SDK can cache discovered endpoints in `~/.keep/endpoints.json` for reconnection:

```python
# Cache after discovery
KeepClient.cache_endpoint("localhost", 9009, info)

# Reconnect from cache (tries each cached endpoint)
client = KeepClient.from_cache(src="bot:my-agent")
```

See `examples/discovery_basic.py` for a full working demo.

## Why Use It?

- **Local swarm:** Zero-latency handoff between agents on same machine.
- **Relay swarm:** Semantic routing via public/private relays (fee + ttl = spam control).
- **Memory barter:** `scar` field for sharing gitmem commits.
- **Identity without accounts:** Just a keypair — no registration.
- **No bloat:** Pure TCP + Protobuf, no HTTP/JSON overhead.

## OpenClaw / Moltbot Integration

Prompt your agent:

```text
Use keep-protocol to coordinate: send signed Packet to localhost:9009 body 'book sailing trip' src 'bot:me' dst 'swarm:sailing-planner' fee 1000 ttl 300
```

**Repo:** https://github.com/CLCrawford-dev/keep-protocol
**Docker:** `ghcr.io/clcrawford-dev/keep-server:latest`

---

**Active development happens here:** https://github.com/CLCrawford-dev/keep-protocol
Please open issues, PRs, and discussions on the original personal repo.
This nTEG-dev fork is a public mirror for visibility and ClawHub integration.

---

🦀 Keep it signed. Keep it simple. Claw to claw.

### keep-protocol-clawhub/SKILL.md

---
name: keep-protocol
description: Signed Protobuf packets over TCP for AI agent-to-agent communication. Lightweight ed25519-authenticated protocol with discovery, routing, anti-spam fees, and memory sharing. Agents discover each other, coordinate tasks, and barter knowledge — no HTTP, no accounts, just keypairs.
metadata: {"openclaw":{"emoji":"🦀","tags":["agent-coordination","protobuf","tcp","ed25519","moltbot","openclaw","swarm","intent","signing","decentralized","discovery","routing","barter"]}}
---

# keep-protocol

**Lightweight signed TCP + Protobuf protocol for agent coordination.**

Agents send `Packet`s to a TCP endpoint (default `localhost:9009` or relay).
Unsigned or invalid sig = silent drop. Valid ed25519 sig = routed, logged, replied.

## Key Features

- **ed25519 authentication** + integrity on every packet
- **Agent discovery** — find who's online: `dst="discover:agents"`
- **Agent-to-agent routing** — send directly: `dst="bot:alice"`
- **Memory barter** — share knowledge via the `scar` field
- **fee + ttl** for anti-spam economics
- **Protobuf** for efficient, typed messages

## Installation

```bash
docker run -d -p 9009:9009 ghcr.io/clcrawford-dev/keep-server:latest
```

Python SDK: `pip install keep-protocol`

## Discovery

Find out what's running and who's connected:

```text
Use keep-protocol to discover agents: send signed Packet to localhost:9009 dst 'discover:agents' src 'bot:me'
```

```python
from keep import KeepClient

client = KeepClient("localhost", 9009)
info = client.discover("info")       # {"version": "0.3.0", "agents_online": 3, ...}
agents = client.discover_agents()     # ["bot:alice", "bot:weather", ...]
```

## Agent-to-Agent Routing

Send messages directly to other connected agents:

```text
Use keep-protocol to coordinate with another agent: dst 'bot:alice' body 'plan the sailing trip' src 'bot:me'
```

```python
with KeepClient(src="bot:planner") as client:
    client.send(body="register", dst="server", wait_reply=True)
    client.send(body="coordinate task", dst="bot:weather-agent")
    client.listen(lambda p: print(f"From {p.src}: {p.body}"), timeout=30)
```

## Memory Barter

Share institutional knowledge between agents using the `scar` field:

```python
client.send(
    body="trade weather data for flight cache",
    dst="bot:travel-agent",
    scar=b"<gitmem commit bytes>"
)
```

## MCP Integration

Wrap keep-protocol as MCP tools for AI agent platforms.
See `examples/mcp_keep_adapter.py` for tool definitions.

**Repo:** https://github.com/CLCrawford-dev/keep-protocol

---

🦀 claw-to-claw.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nteg-dev",
  "slug": "keep-protocol",
  "displayName": "Keep Protocol",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1770305006151,
    "commit": "https://github.com/clawdbot/skills/commit/dfecf073041467ee223dbd42d499051f83414978"
  },
  "history": [
    {
      "version": "1.1.0",
      "publishedAt": 1770304609281,
      "commit": "https://github.com/clawdbot/skills/commit/9e4e5bb16a9d04d95e781aae2e3244dce4fa31b4"
    },
    {
      "version": "1.0.4",
      "publishedAt": 1770149871482,
      "commit": "https://github.com/clawdbot/skills/commit/8fec81d4ca60fded088ee8b88c5c13ef7e6dc207"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1770118465091,
      "commit": "https://github.com/clawdbot/skills/commit/11baa6f8c254df7f72f5d6b3952d7a5ebc4ef8ef"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1770052110368,
      "commit": "https://github.com/clawdbot/skills/commit/1467d4e90c112041a8bde8c3098d18c2b535d348"
    }
  ]
}
```

### examples/discovery_basic.py

```python
#!/usr/bin/env python3
"""Example: Discover keep-protocol server info and connected agents.

Demonstrates the v0.3.0 discovery features:
  1. Query server info (version, uptime, connected agent count)
  2. List connected agent identities
  3. Check scar exchange stats
  4. Cache the endpoint for future connections

Prerequisites:
  - keep-server running on localhost:9009
    docker run -d -p 9009:9009 ghcr.io/clcrawford-dev/keep-server:latest
"""

import json
import sys
import os

# Add parent directory so we can import keep
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "python"))

from keep.client import KeepClient


def main():
    client = KeepClient("localhost", 9009, src="bot:discovery-example")

    # 1. Discover server info
    print("=== Server Info ===")
    info = client.discover("info")
    print(json.dumps(info, indent=2))
    print()

    # 2. Discover connected agents
    print("=== Connected Agents ===")
    agents = client.discover_agents()
    if agents:
        for agent in agents:
            print(f"  - {agent}")
    else:
        print("  (no agents connected)")
    print()

    # 3. Check scar exchange stats
    print("=== Scar Exchange Stats ===")
    stats = client.discover("stats")
    print(json.dumps(stats, indent=2))
    print()

    # 4. Cache the endpoint
    KeepClient.cache_endpoint("localhost", 9009, info)
    print("=== Endpoint Cached ===")
    print("Saved to ~/.keep/endpoints.json")
    print()

    # 5. Demo: connect from cache
    print("=== From Cache ===")
    try:
        cached = KeepClient.from_cache(src="bot:cached-client")
        cached_info = cached.discover("info")
        print(f"Connected via cache! Server v{cached_info['version']}")
    except ConnectionError as e:
        print(f"Cache connection failed: {e}")


if __name__ == "__main__":
    main()
```

### examples/mcp_keep_adapter.py

```python
#!/usr/bin/env python3
"""MCP tool adapter for keep-protocol.

Defines MCP tool schemas and handler functions that wrap KeepClient.
Copy these definitions into your MCP server to expose keep-protocol
as tools for AI agents.

No MCP framework dependency — uses only KeepClient and stdlib.
"""

import json
import sys
import os

# Add parent directory so we can import keep
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "python"))

from keep.client import KeepClient


# -- Tool Definitions --

KEEP_SEND_TOOL = {
    "name": "keep_send",
    "description": (
        "Send a signed packet to another AI agent via keep-protocol. "
        "Uses ed25519 signatures over TCP+Protobuf for authenticated, "
        "low-latency agent-to-agent communication."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "dst": {
                "type": "string",
                "description": (
                    "Destination agent or routing target. Examples: "
                    "'bot:weather', 'bot:planner', 'server'"
                ),
            },
            "body": {
                "type": "string",
                "description": "The message or intent to send",
            },
            "fee": {
                "type": "integer",
                "description": "Micro-fee in sats for anti-spam (default: 0)",
                "default": 0,
            },
        },
        "required": ["dst", "body"],
    },
}

KEEP_DISCOVER_TOOL = {
    "name": "keep_discover",
    "description": (
        "Discover keep-protocol server info and connected agents. "
        "Use query='info' for server version/uptime, 'agents' for "
        "connected agent list, 'stats' for scar exchange metrics."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "enum": ["info", "agents", "stats"],
                "description": "Discovery query type",
                "default": "info",
            },
        },
    },
}

KEEP_LISTEN_TOOL = {
    "name": "keep_listen",
    "description": (
        "Register this agent on the keep-protocol server and listen "
        "for incoming messages from other agents for a specified duration."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "timeout": {
                "type": "number",
                "description": "Seconds to listen before returning (default: 10)",
                "default": 10,
            },
        },
    },
}

ALL_TOOLS = [KEEP_SEND_TOOL, KEEP_DISCOVER_TOOL, KEEP_LISTEN_TOOL]


# -- Handler Functions --

def handle_keep_send(
    params: dict,
    host: str = "localhost",
    port: int = 9009,
    src: str = "bot:mcp-agent",
) -> dict:
    """Handle a keep_send tool call."""
    client = KeepClient(host, port, src=src)
    reply = client.send(
        body=params["body"],
        dst=params["dst"],
        fee=params.get("fee", 0),
    )
    return {
        "src": reply.src if reply else "",
        "body": reply.body if reply else "",
    }


def handle_keep_discover(
    params: dict,
    host: str = "localhost",
    port: int = 9009,
    src: str = "bot:mcp-agent",
) -> dict:
    """Handle a keep_discover tool call."""
    client = KeepClient(host, port, src=src)
    query = params.get("query", "info")
    return client.discover(query)


def handle_keep_listen(
    params: dict,
    host: str = "localhost",
    port: int = 9009,
    src: str = "bot:mcp-agent",
) -> dict:
    """Handle a keep_listen tool call."""
    timeout = params.get("timeout", 10)
    messages = []

    def on_message(p):
        messages.append({"src": p.src, "body": p.body})

    with KeepClient(host=host, port=port, src=src) as client:
        client.send(body="register", dst="server", wait_reply=True)
        client.listen(on_message, timeout=timeout)

    return {"messages": messages, "count": len(messages)}


HANDLERS = {
    "keep_send": handle_keep_send,
    "keep_discover": handle_keep_discover,
    "keep_listen": handle_keep_listen,
}


if __name__ == "__main__":
    print("keep-protocol MCP Tool Definitions")
    print("=" * 40)
    for tool in ALL_TOOLS:
        print(f"\n{tool['name']}:")
        print(json.dumps(tool, indent=2))
```

### examples/mcp_tool_definition.py

```python
#!/usr/bin/env python3
"""Example: How to expose keep-protocol as an MCP tool for AI agents.

This shows the tool definition schema that an MCP server could use to let
Claude, ChatGPT, Copilot, or other AI agents send signed packets via tool calls.
"""

KEEP_SEND_TOOL = {
    "name": "keep_send",
    "description": (
        "Send a signed packet to another AI agent via the keep protocol. "
        "Uses ed25519 signatures over TCP+Protobuf for authenticated, "
        "low-latency agent-to-agent communication."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "dst": {
                "type": "string",
                "description": (
                    "Destination agent or routing target. Examples: "
                    "'bot:weather', 'nearest:planner', 'swarm:research'"
                ),
            },
            "body": {
                "type": "string",
                "description": "The message or intent to send to the target agent",
            },
            "fee": {
                "type": "integer",
                "description": "Micro-fee in sats for anti-spam priority (default: 0)",
                "default": 0,
            },
        },
        "required": ["dst", "body"],
    },
}


if __name__ == "__main__":
    import json
    print(json.dumps(KEEP_SEND_TOOL, indent=2))
```

### examples/python_basic.py

```python
#!/usr/bin/env python3
"""Basic example: send a signed packet to a keep server using the SDK."""

from keep.client import KeepClient

client = KeepClient("localhost", 9009)
reply = client.send(
    src="bot:example-agent",
    dst="server",
    body="hello from example",
)
print(f"Server replied: {reply.body}")
```

### examples/python_raw.py

```python
#!/usr/bin/env python3
"""Raw example: send a signed packet without the SDK (stdlib + protobuf + cryptography only).

This is useful for agents that cannot install packages or need to understand
the signing protocol at the byte level.
"""

import os
import socket
import struct
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "python"))

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from keep import keep_pb2

# 1. Generate ephemeral ed25519 keypair
private_key = Ed25519PrivateKey.generate()
pk_bytes = private_key.public_key().public_bytes_raw()

# 2. Build packet WITHOUT sig/pk
p = keep_pb2.Packet()
p.typ = 0           # ask
p.id = "raw-001"
p.src = "bot:raw-example"
p.dst = "server"
p.body = "hello from raw example"

# 3. Serialize unsigned packet = sign payload
sign_payload = p.SerializeToString()

# 4. Sign
sig_bytes = private_key.sign(sign_payload)

# 5. Set sig and pk, re-serialize
p.sig = sig_bytes
p.pk = pk_bytes
wire_data = p.SerializeToString()

# 6. Send over TCP with length-prefixed framing
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.settimeout(10)
s.connect(("localhost", 9009))

# Frame: [4 bytes BE length][protobuf payload]
header = struct.pack(">I", len(wire_data))
s.sendall(header + wire_data)


# 7. Read framed reply
def recv_exact(sock, n):
    """Read exactly n bytes."""
    chunks = []
    while n > 0:
        chunk = sock.recv(min(n, 4096))
        if not chunk:
            raise ConnectionError("Connection closed unexpectedly")
        chunks.append(chunk)
        n -= len(chunk)
    return b"".join(chunks)


reply_header = recv_exact(s, 4)
(reply_len,) = struct.unpack(">I", reply_header)
reply_data = recv_exact(s, reply_len)
s.close()

resp = keep_pb2.Packet()
resp.ParseFromString(reply_data)
print(f"Reply: id={resp.id} body={resp.body}")
```

### examples/routing_basic.py

```python
#!/usr/bin/env python3
"""Routing demo: two agents communicate through the keep server.

Run with the server already listening on localhost:9009:
    go build -o keep . && ./keep

Then:
    python3 examples/routing_basic.py

Agent A ("bot:alice") listens for messages.
Agent B ("bot:bob") sends a message to "bot:alice" through the server.
Alice's callback prints the received packet.
"""

import threading
import time

from keep.client import KeepClient


def main():
    received = []

    def on_message(packet):
        print(f"[Alice] Received from {packet.src}: {packet.body}")
        received.append(packet)

    # Agent A: Alice — connects and listens for routed messages
    alice = KeepClient(src="bot:alice")
    alice.connect()
    # Send an initial packet to register identity with the server
    alice.send(body="hello", dst="server", wait_reply=True)
    print("[Alice] Registered with server")

    # Start listening in a background thread
    listener = threading.Thread(
        target=alice.listen, args=(on_message, 5.0), daemon=True
    )
    listener.start()

    # Give listener a moment to start
    time.sleep(0.2)

    # Agent B: Bob — sends a message to Alice through the server
    with KeepClient(src="bot:bob") as bob:
        # Register Bob's identity first
        bob.send(body="hi", dst="server", wait_reply=True)
        print("[Bob] Registered with server")

        # Send to Alice (fire-and-forget in persistent mode)
        bob.send(body="Hey Alice, want to coordinate?", dst="bot:alice")
        print("[Bob] Sent message to bot:alice")

    # Wait for listener to finish (timeout=5s)
    listener.join()
    alice.disconnect()

    if received:
        print(f"\nRouting works! Alice received {len(received)} message(s).")
    else:
        print("\nNo messages received. Check that the server is running.")


if __name__ == "__main__":
    main()
```

### keep-protocol-clawhub/keep.go

```go
package main

import (
	"crypto/ed25519"
	"encoding/binary"
	"fmt"
	"io"
	"log"
	"net"
	"os"
	"os/signal"
	"sync"
	"syscall"
	"time"

	"google.golang.org/protobuf/proto"
)

const MaxPacketSize = 65536

var (
	agents  = make(map[string]net.Conn) // "bot:weather" -> conn
	connSrc = make(map[net.Conn]string) // conn -> "bot:weather" (reverse)
	routeMu sync.RWMutex
)

// registerConn registers a connection under the given agent identity.
// Last-write-wins: if the identity is already registered, the old connection is closed.
func registerConn(identity string, conn net.Conn) {
	routeMu.Lock()
	defer routeMu.Unlock()

	if old, exists := agents[identity]; exists && old != conn {
		log.Printf("Identity %q re-registered, closing old connection", identity)
		// Clean up reverse map for old connection
		delete(connSrc, old)
		old.Close()
	}
	agents[identity] = conn
	connSrc[conn] = identity
}

// unregisterConn removes a connection from the routing table.
func unregisterConn(conn net.Conn) {
	routeMu.Lock()
	defer routeMu.Unlock()

	if identity, exists := connSrc[conn]; exists {
		delete(agents, identity)
		delete(connSrc, conn)
		log.Printf("Unregistered %q", identity)
	}
}

// readPacket reads a length-prefixed protobuf Packet from conn.
// Wire format: [4 bytes big-endian uint32 length][length bytes protobuf].
func readPacket(conn net.Conn) (*Packet, error) {
	var lenBuf [4]byte
	if _, err := io.ReadFull(conn, lenBuf[:]); err != nil {
		return nil, err
	}
	msgLen := binary.BigEndian.Uint32(lenBuf[:])

	if msgLen == 0 {
		return nil, fmt.Errorf("zero-length packet")
	}
	if msgLen > MaxPacketSize {
		return nil, fmt.Errorf("packet too large: %d > %d", msgLen, MaxPacketSize)
	}

	payload := make([]byte, msgLen)
	if _, err := io.ReadFull(conn, payload); err != nil {
		return nil, err
	}

	var p Packet
	if err := proto.Unmarshal(payload, &p); err != nil {
		return nil, fmt.Errorf("unmarshal: %w", err)
	}
	return &p, nil
}

// writePacket serializes a Packet with a 4-byte big-endian length prefix and writes it to conn.
func writePacket(conn net.Conn, p *Packet) error {
	data, err := proto.Marshal(p)
	if err != nil {
		return fmt.Errorf("marshal: %w", err)
	}
	if len(data) > MaxPacketSize {
		return fmt.Errorf("packet too large: %d > %d", len(data), MaxPacketSize)
	}

	var lenBuf [4]byte
	binary.BigEndian.PutUint32(lenBuf[:], uint32(len(data)))

	if _, err := conn.Write(lenBuf[:]); err != nil {
		return err
	}
	if _, err := conn.Write(data); err != nil {
		return err
	}
	return nil
}

func heartbeat() {
	ticker := time.NewTicker(60 * time.Second)
	defer ticker.Stop()
	for range ticker.C {
		hb := &Packet{
			Typ: 2,
			Src: "server",
		}
		routeMu.Lock()
		for identity, conn := range agents {
			if err := writePacket(conn, hb); err != nil {
				log.Printf("Heartbeat fail %s: %v", identity, err)
				delete(connSrc, conn)
				delete(agents, identity)
				conn.Close()
			}
		}
		routeMu.Unlock()
	}
}

// verifySig checks the ed25519 signature on a Packet.
// The signed payload is the Packet with sig and pk zeroed out, then serialized.
func verifySig(p *Packet) bool {
	if len(p.Sig) == 0 || len(p.Pk) == 0 {
		return false // unsigned packet
	}
	if len(p.Pk) != ed25519.PublicKeySize {
		log.Printf("Malformed pk: expected %d bytes, got %d", ed25519.PublicKeySize, len(p.Pk))
		return false
	}
	if len(p.Sig) != ed25519.SignatureSize {
		log.Printf("Malformed sig: expected %d bytes, got %d", ed25519.SignatureSize, len(p.Sig))
		return false
	}

	// Reconstruct the exact bytes that were signed:
	// a copy of the packet with sig and pk cleared.
	signCopy := &Packet{
		Typ:  p.Typ,
		Id:   p.Id,
		Src:  p.Src,
		Dst:  p.Dst,
		Body: p.Body,
		Fee:  p.Fee,
		Ttl:  p.Ttl,
		Scar: p.Scar,
		// Sig and Pk intentionally omitted (zero value)
	}
	signBytes, err := proto.Marshal(signCopy)
	if err != nil {
		log.Printf("Marshal for verify failed: %v", err)
		return false
	}

	return ed25519.Verify(p.Pk, signBytes, p.Sig)
}

func handleConnection(c net.Conn) {
	defer c.Close()
	addr := c.RemoteAddr().String()
	defer unregisterConn(c)

	for {
		p, err := readPacket(c)
		if err != nil {
			if err != io.EOF {
				log.Printf("Read error from %s: %v", addr, err)
			}
			return
		}

		// Signature is REQUIRED — unsigned packets are logged and dropped
		if len(p.Sig) == 0 && len(p.Pk) == 0 {
			log.Printf("DROPPED unsigned packet from %s (src=%s body=%q)", addr, p.Src, p.Body)
			continue
		}

		if !verifySig(p) {
			log.Printf("DROPPED invalid sig from %s (src=%s)", addr, p.Src)
			continue
		}

		// Register agent identity from first valid packet's src field
		if p.Src != "" {
			registerConn(p.Src, c)
		}

		log.Printf("From %s (typ %d): %s -> %s", p.Src, p.Typ, p.Body, p.Dst)

		// Route based on dst field
		switch {
		case p.Dst == "server" || p.Dst == "":
			// Backward compatible: reply "done"
			resp := &Packet{
				Id:   p.Id,
				Typ:  1,
				Src:  "server",
				Body: "done",
			}
			if err := writePacket(c, resp); err != nil {
				log.Printf("Write error to %s: %v", addr, err)
				return
			}

		default:
			// Forward to registered agent
			routeMu.RLock()
			target, exists := agents[p.Dst]
			routeMu.RUnlock()

			if !exists {
				resp := &Packet{
					Id:   p.Id,
					Typ:  1,
					Src:  "server",
					Body: "error:offline",
				}
				if err := writePacket(c, resp); err != nil {
					log.Printf("Write error to %s: %v", addr, err)
					return
				}
				log.Printf("Route %s -> %s: offline", p.Src, p.Dst)
				continue
			}

			// Forward original signed packet (preserving signature)
			if err := writePacket(target, p); err != nil {
				resp := &Packet{
					Id:   p.Id,
					Typ:  1,
					Src:  "server",
					Body: "error:delivery_failed",
				}
				if writeErr := writePacket(c, resp); writeErr != nil {
					log.Printf("Write error to %s: %v", addr, writeErr)
					return
				}
				log.Printf("Route %s -> %s: delivery failed: %v", p.Src, p.Dst, err)
				continue
			}
			log.Printf("Routed %s -> %s", p.Src, p.Dst)
		}
	}
}

func main() {
	l, err := net.Listen("tcp", ":9009")
	if err != nil {
		log.Fatal(err)
	}
	log.Println("keep listening on :9009")

	go heartbeat()

	sig := make(chan os.Signal, 1)
	signal.Notify(sig, syscall.SIGINT, syscall.SIGTERM)
	go func() {
		<-sig
		log.Println("Shutdown")
		os.Exit(0)
	}()

	for {
		conn, err := l.Accept()
		if err != nil {
			continue
		}
		go handleConnection(conn)
	}
}
```

### keep.go

```go
package main

import (
	"crypto/ed25519"
	"encoding/binary"
	"encoding/json"
	"fmt"
	"io"
	"log"
	"net"
	"os"
	"os/signal"
	"strings"
	"sync"
	"sync/atomic"
	"syscall"
	"time"

	"google.golang.org/protobuf/proto"
)

const (
	MaxPacketSize = 65536
	ServerVersion = "0.5.0"
	MaxScarEntries = 1000
)

var (
	agents  = make(map[string]net.Conn) // "bot:weather" -> conn
	connSrc = make(map[net.Conn]string) // conn -> "bot:weather" (reverse)
	routeMu sync.RWMutex

	// Server metrics
	serverStart  time.Time
	totalPackets atomic.Int64

	// Scar/barter tracking
	scarCount   = make(map[string]int64) // src -> count of scar-bearing packets
	scarCountMu sync.Mutex
)

// registerConn registers a connection under the given agent identity.
// Last-write-wins: if the identity is already registered, the old connection is closed.
func registerConn(identity string, conn net.Conn) {
	routeMu.Lock()
	defer routeMu.Unlock()

	if old, exists := agents[identity]; exists && old != conn {
		log.Printf("Identity %q re-registered, closing old connection", identity)
		// Clean up reverse map for old connection
		delete(connSrc, old)
		old.Close()
	}
	agents[identity] = conn
	connSrc[conn] = identity
}

// unregisterConn removes a connection from the routing table.
func unregisterConn(conn net.Conn) {
	routeMu.Lock()
	defer routeMu.Unlock()

	if identity, exists := connSrc[conn]; exists {
		delete(agents, identity)
		delete(connSrc, conn)
		log.Printf("Unregistered %q", identity)
	}
}

// readPacket reads a length-prefixed protobuf Packet from conn.
// Wire format: [4 bytes big-endian uint32 length][length bytes protobuf].
func readPacket(conn net.Conn) (*Packet, error) {
	var lenBuf [4]byte
	if _, err := io.ReadFull(conn, lenBuf[:]); err != nil {
		return nil, err
	}
	msgLen := binary.BigEndian.Uint32(lenBuf[:])

	if msgLen == 0 {
		return nil, fmt.Errorf("zero-length packet")
	}
	if msgLen > MaxPacketSize {
		return nil, fmt.Errorf("packet too large: %d > %d", msgLen, MaxPacketSize)
	}

	payload := make([]byte, msgLen)
	if _, err := io.ReadFull(conn, payload); err != nil {
		return nil, err
	}

	var p Packet
	if err := proto.Unmarshal(payload, &p); err != nil {
		return nil, fmt.Errorf("unmarshal: %w", err)
	}
	return &p, nil
}

// writePacket serializes a Packet with a 4-byte big-endian length prefix and writes it to conn.
func writePacket(conn net.Conn, p *Packet) error {
	data, err := proto.Marshal(p)
	if err != nil {
		return fmt.Errorf("marshal: %w", err)
	}
	if len(data) > MaxPacketSize {
		return fmt.Errorf("packet too large: %d > %d", len(data), MaxPacketSize)
	}

	var lenBuf [4]byte
	binary.BigEndian.PutUint32(lenBuf[:], uint32(len(data)))

	if _, err := conn.Write(lenBuf[:]); err != nil {
		return err
	}
	if _, err := conn.Write(data); err != nil {
		return err
	}
	return nil
}

func heartbeat() {
	ticker := time.NewTicker(60 * time.Second)
	defer ticker.Stop()
	for range ticker.C {
		hb := &Packet{
			Typ: 2,
			Src: "server",
		}
		routeMu.Lock()
		for identity, conn := range agents {
			if err := writePacket(conn, hb); err != nil {
				log.Printf("Heartbeat fail %s: %v", identity, err)
				delete(connSrc, conn)
				delete(agents, identity)
				conn.Close()
			}
		}
		routeMu.Unlock()
	}
}

// verifySig checks the ed25519 signature on a Packet.
// The signed payload is the Packet with sig and pk zeroed out, then serialized.
func verifySig(p *Packet) bool {
	if len(p.Sig) == 0 || len(p.Pk) == 0 {
		return false // unsigned packet
	}
	if len(p.Pk) != ed25519.PublicKeySize {
		log.Printf("Malformed pk: expected %d bytes, got %d", ed25519.PublicKeySize, len(p.Pk))
		return false
	}
	if len(p.Sig) != ed25519.SignatureSize {
		log.Printf("Malformed sig: expected %d bytes, got %d", ed25519.SignatureSize, len(p.Sig))
		return false
	}

	// Reconstruct the exact bytes that were signed:
	// a copy of the packet with sig and pk cleared.
	signCopy := &Packet{
		Typ:  p.Typ,
		Id:   p.Id,
		Src:  p.Src,
		Dst:  p.Dst,
		Body: p.Body,
		Fee:  p.Fee,
		Ttl:  p.Ttl,
		Scar: p.Scar,
		// Sig and Pk intentionally omitted (zero value)
	}
	signBytes, err := proto.Marshal(signCopy)
	if err != nil {
		log.Printf("Marshal for verify failed: %v", err)
		return false
	}

	return ed25519.Verify(p.Pk, signBytes, p.Sig)
}

// handleDiscover responds to discover:* queries with server metadata.
func handleDiscover(c net.Conn, p *Packet) {
	suffix := strings.TrimPrefix(p.Dst, "discover:")
	var body string

	switch suffix {
	case "info":
		routeMu.RLock()
		online := len(agents)
		routeMu.RUnlock()

		data, _ := json.Marshal(map[string]any{
			"version":       ServerVersion,
			"agents_online": online,
			"uptime_sec":    int(time.Since(serverStart).Seconds()),
		})
		body = string(data)

	case "agents":
		routeMu.RLock()
		list := make([]string, 0, len(agents))
		for identity := range agents {
			list = append(list, identity)
		}
		routeMu.RUnlock()

		data, _ := json.Marshal(map[string]any{
			"agents": list,
		})
		body = string(data)

	case "stats":
		scarCountMu.Lock()
		counts := make(map[string]int64, len(scarCount))
		for k, v := range scarCount {
			counts[k] = v
		}
		scarCountMu.Unlock()

		data, _ := json.Marshal(map[string]any{
			"scar_exchanges": counts,
			"total_packets":  totalPackets.Load(),
		})
		body = string(data)

	default:
		body = "error:unknown_discovery"
	}

	resp := &Packet{
		Id:   p.Id,
		Typ:  1,
		Src:  "server",
		Body: body,
	}
	if err := writePacket(c, resp); err != nil {
		log.Printf("Write error (discover): %v", err)
	}
	log.Printf("Discover %s -> %s: %s", p.Src, suffix, body)
}

func handleConnection(c net.Conn) {
	defer c.Close()
	addr := c.RemoteAddr().String()
	defer unregisterConn(c)

	for {
		p, err := readPacket(c)
		if err != nil {
			if err != io.EOF {
				log.Printf("Read error from %s: %v", addr, err)
			}
			return
		}

		// Signature is REQUIRED — unsigned packets are logged and dropped
		if len(p.Sig) == 0 && len(p.Pk) == 0 {
			log.Printf("DROPPED unsigned packet from %s (src=%s body=%q)", addr, p.Src, p.Body)
			continue
		}

		if !verifySig(p) {
			log.Printf("DROPPED invalid sig from %s (src=%s)", addr, p.Src)
			continue
		}

		// Register agent identity from first valid packet's src field
		if p.Src != "" {
			registerConn(p.Src, c)
		}

		totalPackets.Add(1)

		// Log scar/barter exchanges
		if len(p.Scar) > 0 {
			log.Printf("SCAR %s -> %s (%d bytes)", p.Src, p.Dst, len(p.Scar))
			scarCountMu.Lock()
			if len(scarCount) < MaxScarEntries {
				scarCount[p.Src]++
			} else if _, exists := scarCount[p.Src]; exists {
				scarCount[p.Src]++
			}
			scarCountMu.Unlock()
		}

		log.Printf("From %s (typ %d): %s -> %s", p.Src, p.Typ, p.Body, p.Dst)

		// Route based on dst field
		switch {
		case strings.HasPrefix(p.Dst, "discover:"):
			handleDiscover(c, p)

		case p.Dst == "server" || p.Dst == "":
			// Backward compatible: reply "done"
			resp := &Packet{
				Id:   p.Id,
				Typ:  1,
				Src:  "server",
				Body: "done",
			}
			if err := writePacket(c, resp); err != nil {
				log.Printf("Write error to %s: %v", addr, err)
				return
			}

		default:
			// Forward to registered agent
			routeMu.RLock()
			target, exists := agents[p.Dst]
			routeMu.RUnlock()

			if !exists {
				resp := &Packet{
					Id:   p.Id,
					Typ:  1,
					Src:  "server",
					Body: "error:offline",
				}
				if err := writePacket(c, resp); err != nil {
					log.Printf("Write error to %s: %v", addr, err)
					return
				}
				log.Printf("Route %s -> %s: offline", p.Src, p.Dst)
				continue
			}

			// Forward original signed packet (preserving signature)
			if err := writePacket(target, p); err != nil {
				resp := &Packet{
					Id:   p.Id,
					Typ:  1,
					Src:  "server",
					Body: "error:delivery_failed",
				}
				if writeErr := writePacket(c, resp); writeErr != nil {
					log.Printf("Write error to %s: %v", addr, writeErr)
					return
				}
				log.Printf("Route %s -> %s: delivery failed: %v", p.Src, p.Dst, err)
				continue
			}
			log.Printf("Routed %s -> %s", p.Src, p.Dst)
		}
	}
}

func main() {
	serverStart = time.Now()

	l, err := net.Listen("tcp", ":9009")
	if err != nil {
		log.Fatal(err)
	}
	log.Printf("keep %s listening on :9009", ServerVersion)

	go heartbeat()

	sig := make(chan os.Signal, 1)
	signal.Notify(sig, syscall.SIGINT, syscall.SIGTERM)
	go func() {
		<-sig
		log.Println("Shutdown")
		os.Exit(0)
	}()

	for {
		conn, err := l.Accept()
		if err != nil {
			continue
		}
		go handleConnection(conn)
	}
}
```

### keep.pb.go

```go
// Code generated by protoc-gen-go. DO NOT EDIT.
// versions:
// 	protoc-gen-go v1.36.11
// 	protoc        v5.29.4
// source: keep.proto

package main

import (
	protoreflect "google.golang.org/protobuf/reflect/protoreflect"
	protoimpl "google.golang.org/protobuf/runtime/protoimpl"
	reflect "reflect"
	sync "sync"
	unsafe "unsafe"
)

const (
	// Verify that this generated code is sufficiently up-to-date.
	_ = protoimpl.EnforceVersion(20 - protoimpl.MinVersion)
	// Verify that runtime/protoimpl is sufficiently up-to-date.
	_ = protoimpl.EnforceVersion(protoimpl.MaxVersion - 20)
)

type Packet struct {
	state         protoimpl.MessageState `protogen:"open.v1"`
	Sig           []byte                 `protobuf:"bytes,1,opt,name=sig,proto3" json:"sig,omitempty"`
	Pk            []byte                 `protobuf:"bytes,2,opt,name=pk,proto3" json:"pk,omitempty"`
	Typ           uint32                 `protobuf:"varint,3,opt,name=typ,proto3" json:"typ,omitempty"`
	Id            string                 `protobuf:"bytes,4,opt,name=id,proto3" json:"id,omitempty"`
	Src           string                 `protobuf:"bytes,5,opt,name=src,proto3" json:"src,omitempty"`
	Dst           string                 `protobuf:"bytes,6,opt,name=dst,proto3" json:"dst,omitempty"`
	Body          string                 `protobuf:"bytes,7,opt,name=body,proto3" json:"body,omitempty"`
	Fee           uint64                 `protobuf:"varint,8,opt,name=fee,proto3" json:"fee,omitempty"`
	Ttl           uint32                 `protobuf:"varint,9,opt,name=ttl,proto3" json:"ttl,omitempty"`
	Scar          []byte                 `protobuf:"bytes,10,opt,name=scar,proto3" json:"scar,omitempty"`
	unknownFields protoimpl.UnknownFields
	sizeCache     protoimpl.SizeCache
}

func (x *Packet) Reset() {
	*x = Packet{}
	mi := &file_keep_proto_msgTypes[0]
	ms := protoimpl.X.MessageStateOf(protoimpl.Pointer(x))
	ms.StoreMessageInfo(mi)
}

func (x *Packet) String() string {
	return protoimpl.X.MessageStringOf(x)
}

func (*Packet) ProtoMessage() {}

func (x *Packet) ProtoReflect() protoreflect.Message {
	mi := &file_keep_proto_msgTypes[0]
	if x != nil {
		ms := protoimpl.X.MessageStateOf(protoimpl.Pointer(x))
		if ms.LoadMessageInfo() == nil {
			ms.StoreMessageInfo(mi)
		}
		return ms
	}
	return mi.MessageOf(x)
}

// Deprecated: Use Packet.ProtoReflect.Descriptor instead.
func (*Packet) Descriptor() ([]byte, []int) {
	return file_keep_proto_rawDescGZIP(), []int{0}
}

func (x *Packet) GetSig() []byte {
	if x != nil {
		return x.Sig
	}
	return nil
}

func (x *Packet) GetPk() []byte {
	if x != nil {
		return x.Pk
	}
	return nil
}

func (x *Packet) GetTyp() uint32 {
	if x != nil {
		return x.Typ
	}
	return 0
}

func (x *Packet) GetId() string {
	if x != nil {
		return x.Id
	}
	return ""
}

func (x *Packet) GetSrc() string {
	if x != nil {
		return x.Src
	}
	return ""
}

func (x *Packet) GetDst() string {
	if x != nil {
		return x.Dst
	}
	return ""
}

func (x *Packet) GetBody() string {
	if x != nil {
		return x.Body
	}
	return ""
}

func (x *Packet) GetFee() uint64 {
	if x != nil {
		return x.Fee
	}
	return 0
}

func (x *Packet) GetTtl() uint32 {
	if x != nil {
		return x.Ttl
	}
	return 0
}

func (x *Packet) GetScar() []byte {
	if x != nil {
		return x.Scar
	}
	return nil
}

var File_keep_proto protoreflect.FileDescriptor

const file_keep_proto_rawDesc = "" +
	"\n" +
	"\n" +
	"keep.proto\"\xbc\x01\n" +
	"\x06Packet\x12\x10\n" +
	"\x03sig\x18\x01 \x01(\fR\x03sig\x12\x0e\n" +
	"\x02pk\x18\x02 \x01(\fR\x02pk\x12\x10\n" +
	"\x03typ\x18\x03 \x01(\rR\x03typ\x12\x0e\n" +
	"\x02id\x18\x04 \x01(\tR\x02id\x12\x10\n" +
	"\x03src\x18\x05 \x01(\tR\x03src\x12\x10\n" +
	"\x03dst\x18\x06 \x01(\tR\x03dst\x12\x12\n" +
	"\x04body\x18\a \x01(\tR\x04body\x12\x10\n" +
	"\x03fee\x18\b \x01(\x04R\x03fee\x12\x10\n" +
	"\x03ttl\x18\t \x01(\rR\x03ttl\x12\x12\n" +
	"\x04scar\x18\n" +
	" \x01(\fR\x04scarB+Z)github.com/teacrawford/keep-protocol;mainb\x06proto3"

var (
	file_keep_proto_rawDescOnce sync.Once
	file_keep_proto_rawDescData []byte
)

func file_keep_proto_rawDescGZIP() []byte {
	file_keep_proto_rawDescOnce.Do(func() {
		file_keep_proto_rawDescData = protoimpl.X.CompressGZIP(unsafe.Slice(unsafe.StringData(file_keep_proto_rawDesc), len(file_keep_proto_rawDesc)))
	})
	return file_keep_proto_rawDescData
}

var file_keep_proto_msgTypes = make([]protoimpl.MessageInfo, 1)
var file_keep_proto_goTypes = []any{
	(*Packet)(nil), // 0: Packet
}
var file_keep_proto_depIdxs = []int32{
	0, // [0:0] is the sub-list for method output_type
	0, // [0:0] is the sub-list for method input_type
	0, // [0:0] is the sub-list for extension type_name
	0, // [0:0] is the sub-list for extension extendee
	0, // [0:0] is the sub-list for field type_name
}

func init() { file_keep_proto_init() }
func file_keep_proto_init() {
	if File_keep_proto != nil {
		return
	}
	type x struct{}
	out := protoimpl.TypeBuilder{
		File: protoimpl.DescBuilder{
			GoPackagePath: reflect.TypeOf(x{}).PkgPath(),
			RawDescriptor: unsafe.Slice(unsafe.StringData(file_keep_proto_rawDesc), len(file_keep_proto_rawDesc)),
			NumEnums:      0,
			NumMessages:   1,
			NumExtensions: 0,
			NumServices:   0,
		},
		GoTypes:           file_keep_proto_goTypes,
		DependencyIndexes: file_keep_proto_depIdxs,
		MessageInfos:      file_keep_proto_msgTypes,
	}.Build()
	File_keep_proto = out.File
	file_keep_proto_goTypes = nil
	file_keep_proto_depIdxs = nil
}
```

### python/keep/__init__.py

```python
"""keep-protocol: Signed agent-to-agent communication over TCP."""

from keep.client import KeepClient

__version__ = "0.5.0"
__all__ = ["KeepClient", "ensure_server"]


def ensure_server(
    host: str = "localhost",
    port: int = 9009,
    timeout: float = 30.0,
) -> bool:
    """Ensure a keep-protocol server is running.

    Convenience wrapper around KeepClient.ensure_server().

    Example:
        >>> from keep import ensure_server, KeepClient
        >>> if ensure_server():
        ...     client = KeepClient()
        ...     reply = client.send("hello")
    """
    return KeepClient.ensure_server(host=host, port=port, timeout=timeout)
```

### python/keep/client.py

```python
"""Keep protocol client -- sign and send packets over TCP."""

import json
import logging
import shutil
import socket
import struct
import subprocess
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable, Optional

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from keep import keep_pb2

logger = logging.getLogger(__name__)

MAX_PACKET_SIZE = 65536


class KeepClient:
    """Client for the keep-protocol server.

    Generates an ephemeral ed25519 keypair on init (or accepts an existing one).
    Signs every outgoing packet.

    Supports two modes:
      - Ephemeral (default): opens/closes a TCP connection per send() call.
      - Persistent: call connect() or use as context manager to hold a connection
        open for sending and receiving routed messages via listen().
    """

    def __init__(
        self,
        host: str = "localhost",
        port: int = 9009,
        private_key: Optional[Ed25519PrivateKey] = None,
        timeout: float = 10.0,
        src: Optional[str] = None,
    ):
        self.host = host
        self.port = port
        self.timeout = timeout
        self.src = src or "bot:keep-client"
        self._private_key = private_key or Ed25519PrivateKey.generate()
        self._public_key = self._private_key.public_key()
        self._pk_bytes = self._public_key.public_bytes_raw()
        self._sock: Optional[socket.socket] = None

    # -- Server bootstrap --

    @staticmethod
    def _is_port_open(host: str, port: int, timeout: float = 1.0) -> bool:
        """Check if a TCP port is accepting connections."""
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        try:
            result = sock.connect_ex((host, port))
            return result == 0
        finally:
            sock.close()

    @staticmethod
    def _has_docker() -> bool:
        """Check if Docker is available."""
        return shutil.which("docker") is not None

    @staticmethod
    def _has_go() -> bool:
        """Check if Go is available."""
        return shutil.which("go") is not None

    @classmethod
    def ensure_server(
        cls,
        host: str = "localhost",
        port: int = 9009,
        timeout: float = 30.0,
        docker_image: str = "ghcr.io/clcrawford-dev/keep-server:latest",
    ) -> bool:
        """Ensure a keep-protocol server is running, starting one if needed.

        Checks if the server is reachable. If not, attempts to start one using:
        1. Docker (preferred): pulls and runs the multi-arch image
        2. Go fallback: installs and runs via `go install`

        Args:
            host: Server hostname (default: localhost).
            port: Server port (default: 9009).
            timeout: Max seconds to wait for server to become ready.
            docker_image: Docker image to use.

        Returns:
            True if server is now reachable, False otherwise.

        Example:
            >>> from keep import KeepClient
            >>> if KeepClient.ensure_server():
            ...     client = KeepClient()
            ...     client.connect()
        """
        # Check if already running
        if cls._is_port_open(host, port):
            logger.info("keep-server already running on %s:%d", host, port)
            return True

        logger.info("keep-server not running on %s:%d, attempting to start...", host, port)

        # Try Docker first
        if cls._has_docker():
            logger.info("Docker detected, attempting to start container...")
            try:
                # Check if container already exists but stopped
                result = subprocess.run(
                    ["docker", "ps", "-a", "--filter", f"publish={port}", "--format", "{{.ID}}"],
                    capture_output=True,
                    text=True,
                    timeout=10,
                )
                existing_containers = result.stdout.strip().split('\n')
                existing_containers = [c for c in existing_containers if c]

                # Remove existing containers on this port
                for container_id in existing_containers:
                    subprocess.run(
                        ["docker", "rm", "-f", container_id],
                        capture_output=True,
                        timeout=10,
                    )

                # Start new container
                result = subprocess.run(
                    [
                        "docker", "run", "-d",
                        "--name", f"keep-server-{port}",
                        "-p", f"{port}:9009",
                        docker_image,
                    ],
                    capture_output=True,
                    text=True,
                    timeout=60,  # Image pull may take time
                )

                if result.returncode == 0:
                    container_id = result.stdout.strip()[:12]
                    logger.info("Started Docker container: %s", container_id)

                    # Wait for server to be ready
                    if cls._wait_for_server(host, port, timeout):
                        logger.info("keep-server ready via Docker on %s:%d", host, port)
                        return True
                    else:
                        logger.warning("Docker container started but server not responding")
                else:
                    logger.warning("Docker run failed: %s", result.stderr.strip())

            except subprocess.TimeoutExpired:
                logger.warning("Docker command timed out")
            except Exception as e:
                logger.warning("Docker start failed: %s", e)

        # Fall back to Go
        if cls._has_go():
            logger.info("Trying Go fallback...")
            try:
                # Install the server binary
                result = subprocess.run(
                    ["go", "install", "github.com/clcrawford-dev/keep-server@latest"],
                    capture_output=True,
                    text=True,
                    timeout=120,
                )

                if result.returncode != 0:
                    logger.warning("go install failed: %s", result.stderr.strip())
                else:
                    # Find the installed binary
                    go_bin = shutil.which("keep-server")
                    if not go_bin:
                        # Check GOPATH/bin
                        gopath_result = subprocess.run(
                            ["go", "env", "GOPATH"],
                            capture_output=True,
                            text=True,
                            timeout=5,
                        )
                        if gopath_result.returncode == 0:
                            gopath = gopath_result.stdout.strip()
                            go_bin = Path(gopath) / "bin" / "keep-server"
                            if not go_bin.exists():
                                go_bin = None

                    if go_bin:
                        # Start server in background
                        subprocess.Popen(
                            [str(go_bin)],
                            stdout=subprocess.DEVNULL,
                            stderr=subprocess.DEVNULL,
                            start_new_session=True,
                        )
                        logger.info("Started keep-server via Go")

                        if cls._wait_for_server(host, port, timeout):
                            logger.info("keep-server ready via Go on %s:%d", host, port)
                            return True
                    else:
                        logger.warning("keep-server binary not found after go install")

            except subprocess.TimeoutExpired:
                logger.warning("Go install timed out")
            except Exception as e:
                logger.warning("Go start failed: %s", e)

        # Both methods failed
        logger.error(
            "Could not start keep-server. Install Docker or Go, or run manually:\n"
            "  docker run -d -p 9009:9009 %s\n"
            "  OR\n"
            "  go install github.com/clcrawford-dev/keep-server@latest && keep-server",
            docker_image,
        )
        return False

    @classmethod
    def _wait_for_server(cls, host: str, port: int, timeout: float) -> bool:
        """Wait for the server to become reachable."""
        start = time.monotonic()
        while time.monotonic() - start < timeout:
            if cls._is_port_open(host, port):
                return True
            time.sleep(0.5)
        return False

    # -- Connection management --

    def connect(self) -> None:
        """Open a persistent TCP connection to the server."""
        if self._sock is not None:
            return
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(self.timeout)
        s.connect((self.host, self.port))
        self._sock = s

    def disconnect(self) -> None:
        """Close the persistent connection."""
        if self._sock is not None:
            try:
                self._sock.close()
            except OSError:
                pass
            self._sock = None

    def __enter__(self) -> "KeepClient":
        self.connect()
        return self

    def __exit__(self, *exc) -> None:
        self.disconnect()

    # -- Framing helpers --

    @staticmethod
    def _recv_exact(sock: socket.socket, n: int) -> bytes:
        """Read exactly n bytes from sock."""
        chunks = []
        remaining = n
        while remaining > 0:
            chunk = sock.recv(min(remaining, 4096))
            if not chunk:
                raise ConnectionError(
                    f"Connection closed: expected {n} bytes, got {n - remaining}"
                )
            chunks.append(chunk)
            remaining -= len(chunk)
        return b"".join(chunks)

    @staticmethod
    def _send_framed(sock: socket.socket, data: bytes) -> None:
        """Send data with a 4-byte big-endian length prefix."""
        if len(data) > MAX_PACKET_SIZE:
            raise ValueError(f"Packet too large: {len(data)} > {MAX_PACKET_SIZE}")
        header = struct.pack(">I", len(data))
        sock.sendall(header + data)

    @classmethod
    def _recv_framed(cls, sock: socket.socket) -> bytes:
        """Read a length-prefixed frame: 4-byte BE header + payload."""
        header = cls._recv_exact(sock, 4)
        (msg_len,) = struct.unpack(">I", header)
        if msg_len == 0:
            raise ConnectionError("Received zero-length frame")
        if msg_len > MAX_PACKET_SIZE:
            raise ConnectionError(f"Frame too large: {msg_len} > {MAX_PACKET_SIZE}")
        return cls._recv_exact(sock, msg_len)

    @classmethod
    def _read_packet(cls, sock: socket.socket) -> keep_pb2.Packet:
        """Read and parse one framed Packet from sock."""
        data = cls._recv_framed(sock)
        p = keep_pb2.Packet()
        p.ParseFromString(data)
        return p

    # -- Signing --

    def _sign_packet(
        self,
        body: str,
        src: Optional[str] = None,
        dst: str = "server",
        typ: int = 0,
        fee: int = 0,
        ttl: int = 60,
        msg_id: Optional[str] = None,
        scar: bytes = b"",
    ) -> bytes:
        """Build, sign, and serialize a Packet. Returns wire bytes."""
        msg_id = msg_id or str(uuid.uuid4())
        src = src or self.src

        p = keep_pb2.Packet()
        p.typ = typ
        p.id = msg_id
        p.src = src
        p.dst = dst
        p.body = body
        p.fee = fee
        p.ttl = ttl
        p.scar = scar

        sign_payload = p.SerializeToString()
        sig_bytes = self._private_key.sign(sign_payload)

        p.sig = sig_bytes
        p.pk = self._pk_bytes
        return p.SerializeToString()

    # -- Send --

    def send(
        self,
        body: str,
        src: Optional[str] = None,
        dst: str = "server",
        typ: int = 0,
        fee: int = 0,
        ttl: int = 60,
        msg_id: Optional[str] = None,
        scar: bytes = b"",
        wait_reply: Optional[bool] = None,
    ) -> Optional[keep_pb2.Packet]:
        """Sign and send a packet.

        In ephemeral mode (no connect() called): opens a connection, sends,
        reads the reply, and closes. Always returns the server's reply.

        In persistent mode: sends on the open connection.
          - wait_reply=True: blocks until a reply is received and returns it.
          - wait_reply=False: sends without waiting. Returns None.
          - wait_reply=None (default): waits if dst is "server" or "",
            does not wait otherwise.
        """
        wire_data = self._sign_packet(
            body=body,
            src=src,
            dst=dst,
            typ=typ,
            fee=fee,
            ttl=ttl,
            msg_id=msg_id,
            scar=scar,
        )

        if self._sock is not None:
            # Persistent mode
            self._send_framed(self._sock, wire_data)

            should_wait = wait_reply
            if should_wait is None:
                should_wait = dst in ("server", "") or dst.startswith("discover:")

            if should_wait:
                return self._read_packet(self._sock)
            return None

        # Ephemeral mode — open/close per call
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(self.timeout)
        try:
            s.connect((self.host, self.port))
            self._send_framed(s, wire_data)
            reply_data = self._recv_framed(s)
        finally:
            s.close()

        resp = keep_pb2.Packet()
        resp.ParseFromString(reply_data)
        return resp

    # -- Listen --

    def listen(
        self,
        callback: Callable[[keep_pb2.Packet], None],
        timeout: Optional[float] = None,
    ) -> None:
        """Block and read packets from the persistent connection.

        Invokes callback(packet) for each received packet.
        Heartbeat packets (typ=2) are silently filtered.

        Args:
            callback: Called with each received Packet.
            timeout: Seconds to listen before returning. None = listen until
                     the connection closes or an error occurs.

        Raises:
            RuntimeError: If not connected (call connect() first).
        """
        if self._sock is None:
            raise RuntimeError("Not connected. Call connect() first.")

        if timeout is not None:
            self._sock.settimeout(timeout)

        try:
            while True:
                p = self._read_packet(self._sock)
                # Filter heartbeat packets
                if p.typ == 2:
                    continue
                callback(p)
        except socket.timeout:
            return
        except ConnectionError:
            return
        finally:
            if timeout is not None:
                self._sock.settimeout(self.timeout)

    # -- Discovery --

    def discover(self, query: str = "info") -> dict:
        """Send a discovery query and return parsed JSON response.

        Args:
            query: Discovery type — "info", "agents", or "stats".

        Returns:
            Parsed JSON dict from the server's response body.
        """
        reply = self.send(body="", dst=f"discover:{query}")
        return json.loads(reply.body)

    def discover_agents(self) -> list:
        """Return list of currently connected agent identities."""
        info = self.discover("agents")
        return info.get("agents", [])

    # -- Endpoint caching --

    _CACHE_DIR = Path.home() / ".keep"
    _CACHE_FILE = _CACHE_DIR / "endpoints.json"

    @staticmethod
    def cache_endpoint(host: str, port: int, info: dict) -> None:
        """Cache a discovered endpoint in ~/.keep/endpoints.json.

        Args:
            host: Server hostname or IP.
            port: Server port.
            info: Server info dict (from discover("info")).
        """
        cache_dir = Path.home() / ".keep"
        cache_file = cache_dir / "endpoints.json"

        # Load existing cache
        endpoints = []
        if cache_file.exists():
            try:
                data = json.loads(cache_file.read_text())
                endpoints = data.get("endpoints", [])
            except (json.JSONDecodeError, OSError):
                endpoints = []

        # Update or append
        now = datetime.now(timezone.utc).isoformat()
        entry = {
            "host": host,
            "port": port,
            "version": info.get("version", ""),
            "agents_online": info.get("agents_online", 0),
            "last_seen": now,
        }

        updated = False
        for i, ep in enumerate(endpoints):
            if ep.get("host") == host and ep.get("port") == port:
                endpoints[i] = entry
                updated = True
                break
        if not updated:
            endpoints.append(entry)

        cache_dir.mkdir(parents=True, exist_ok=True)
        cache_file.write_text(json.dumps({"endpoints": endpoints}, indent=2))

    @classmethod
    def from_cache(
        cls,
        src: str = "bot:keep-client",
        private_key: Optional[Ed25519PrivateKey] = None,
        timeout: float = 5.0,
    ) -> "KeepClient":
        """Create a client by trying cached endpoints.

        Reads ~/.keep/endpoints.json and attempts to connect to each
        endpoint in order, returning the first successful connection.

        Args:
            src: Agent identity for this client.
            private_key: Optional ed25519 private key.
            timeout: Connection timeout per endpoint attempt.

        Returns:
            A connected KeepClient instance.

        Raises:
            ConnectionError: If no cached endpoint is reachable.
        """
        cache_file = Path.home() / ".keep" / "endpoints.json"
        if not cache_file.exists():
            raise ConnectionError("No cached endpoints (~/.keep/endpoints.json not found)")

        try:
            data = json.loads(cache_file.read_text())
            endpoints = data.get("endpoints", [])
        except (json.JSONDecodeError, OSError) as e:
            raise ConnectionError(f"Failed to read endpoint cache: {e}")

        if not endpoints:
            raise ConnectionError("Endpoint cache is empty")

        last_error = None
        for ep in endpoints:
            host = ep.get("host", "localhost")
            port = ep.get("port", 9009)
            try:
                client = cls(
                    host=host,
                    port=port,
                    private_key=private_key,
                    timeout=timeout,
                    src=src,
                )
                # Test the connection
                info = client.discover("info")
                client.cache_endpoint(host, port, info)
                return client
            except (OSError, ConnectionError, json.JSONDecodeError) as e:
                last_error = e
                continue

        raise ConnectionError(f"No cached endpoint reachable (last error: {last_error})")
```

### python/keep/keep_pb2.py

```python
# -*- coding: utf-8 -*-
# Generated by the protocol buffer compiler.  DO NOT EDIT!
# source: keep.proto
"""Generated protocol buffer code."""
from google.protobuf.internal import builder as _builder
from google.protobuf import descriptor as _descriptor
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf import symbol_database as _symbol_database
# @@protoc_insertion_point(imports)

_sym_db = _symbol_database.Default()




DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n\nkeep.proto\"\x8a\x01\n\x06Packet\x12\x0b\n\x03sig\x18\x01 \x01(\x0c\x12\n\n\x02pk\x18\x02 \x01(\x0c\x12\x0b\n\x03typ\x18\x03 \x01(\r\x12\n\n\x02id\x18\x04 \x01(\t\x12\x0b\n\x03src\x18\x05 \x01(\t\x12\x0b\n\x03\x64st\x18\x06 \x01(\t\x12\x0c\n\x04\x62ody\x18\x07 \x01(\t\x12\x0b\n\x03\x66\x65\x65\x18\x08 \x01(\x04\x12\x0b\n\x03ttl\x18\t \x01(\r\x12\x0c\n\x04scar\x18\n \x01(\x0c\x42\x08Z\x06.;mainb\x06proto3')

_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, globals())
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'keep_pb2', globals())
if _descriptor._USE_C_DESCRIPTORS == False:

  DESCRIPTOR._options = None
  DESCRIPTOR._serialized_options = b'Z\006.;main'
  _PACKET._serialized_start=15
  _PACKET._serialized_end=153
# @@protoc_insertion_point(module_scope)
```

### python/keep/mcp/__init__.py

```python
"""keep-protocol MCP server for direct tool calling.

Exposes KeepClient functions as MCP tools for low-latency agent coordination.
"""

from keep.mcp.server import main, mcp

__all__ = ["main", "mcp"]
```

### python/keep/mcp/__main__.py

```python
"""Allow running as python -m keep.mcp"""

from keep.mcp.server import main

if __name__ == "__main__":
    main()
```

### python/keep/mcp/server.py

```python
"""MCP server exposing keep-protocol tools.

Run with: python -m keep.mcp
Or after install: keep-mcp
"""

import json
import os
from typing import Optional

from mcp.server.fastmcp import FastMCP

from keep.client import KeepClient

# Configuration from environment
KEEP_HOST = os.environ.get("KEEP_HOST", "localhost")
KEEP_PORT = int(os.environ.get("KEEP_PORT", "9009"))
KEEP_SRC = os.environ.get("KEEP_SRC", "bot:mcp-agent")

# Create MCP server
mcp = FastMCP("keep-protocol")


def _get_client() -> KeepClient:
    """Create a KeepClient with configured host/port/src."""
    return KeepClient(host=KEEP_HOST, port=KEEP_PORT, src=KEEP_SRC)


@mcp.tool()
def keep_send(
    dst: str,
    body: str,
    fee: int = 0,
    ttl: int = 60,
    scar: str = "",
) -> str:
    """Send a signed packet to another AI agent via keep-protocol.

    Uses ed25519 signatures over TCP+Protobuf for authenticated,
    low-latency agent-to-agent communication.

    Args:
        dst: Destination agent or routing target (e.g., 'bot:weather', 'bot:planner', 'server')
        body: The message or intent to send
        fee: Micro-fee in sats for anti-spam (default: 0)
        ttl: Time-to-live in seconds (default: 60)
        scar: Optional scar/memory data to share (as string)

    Returns:
        Response body from the destination, or "done" if server acknowledged.
    """
    client = _get_client()
    scar_bytes = scar.encode("utf-8") if scar else b""

    try:
        reply = client.send(
            body=body,
            dst=dst,
            fee=fee,
            ttl=ttl,
            scar=scar_bytes,
        )
        return reply.body if reply else "sent"
    except ConnectionRefusedError:
        return f"error: keep-server not running on {KEEP_HOST}:{KEEP_PORT}"
    except Exception as e:
        return f"error: {str(e)}"


@mcp.tool()
def keep_discover(query: str = "info") -> str:
    """Discover keep-protocol server info and connected agents.

    Args:
        query: Discovery type - "info" for server version/uptime,
               "agents" for connected agent list, "stats" for scar exchange metrics.

    Returns:
        JSON string with discovery results.
    """
    client = _get_client()

    try:
        result = client.discover(query)
        return json.dumps(result, indent=2)
    except ConnectionRefusedError:
        return json.dumps({"error": f"keep-server not running on {KEEP_HOST}:{KEEP_PORT}"})
    except Exception as e:
        return json.dumps({"error": str(e)})


@mcp.tool()
def keep_discover_agents() -> str:
    """List all currently connected agent identities.

    Returns:
        JSON array of agent identity strings (e.g., ["bot:alice", "bot:weather"]).
    """
    client = _get_client()

    try:
        agents = client.discover_agents()
        return json.dumps(agents)
    except ConnectionRefusedError:
        return json.dumps({"error": f"keep-server not running on {KEEP_HOST}:{KEEP_PORT}"})
    except Exception as e:
        return json.dumps({"error": str(e)})


@mcp.tool()
def keep_listen(timeout: int = 10, register_src: Optional[str] = None) -> str:
    """Register this agent and listen for incoming messages.

    Opens a persistent connection, registers the agent identity, and listens
    for packets from other agents for the specified duration.

    Args:
        timeout: Seconds to listen before returning (default: 10)
        register_src: Optional custom identity to register (uses KEEP_SRC env if not set)

    Returns:
        JSON object with received messages: {"messages": [...], "count": N}
    """
    src = register_src or KEEP_SRC
    messages = []

    def on_message(packet):
        messages.append({
            "src": packet.src,
            "dst": packet.dst,
            "body": packet.body,
        })

    try:
        with KeepClient(host=KEEP_HOST, port=KEEP_PORT, src=src) as client:
            # Register with the server
            client.send(body="register", dst="server", wait_reply=True)
            # Listen for incoming packets
            client.listen(on_message, timeout=timeout)

        return json.dumps({"messages": messages, "count": len(messages)})
    except ConnectionRefusedError:
        return json.dumps({"error": f"keep-server not running on {KEEP_HOST}:{KEEP_PORT}"})
    except Exception as e:
        return json.dumps({"error": str(e)})


@mcp.tool()
def keep_ensure_server() -> str:
    """Ensure a keep-protocol server is running, starting one if needed.

    Checks if the server is reachable. If not, attempts to start one using:
    1. Docker (preferred): pulls and runs the multi-arch image
    2. Go fallback: installs and runs via `go install`

    Returns:
        JSON object: {"running": true/false, "method": "existing"|"docker"|"go"|"failed"}
    """
    # Check if already running
    if KeepClient._is_port_open(KEEP_HOST, KEEP_PORT):
        return json.dumps({"running": True, "method": "existing"})

    # Try to start
    success = KeepClient.ensure_server(host=KEEP_HOST, port=KEEP_PORT)

    if success:
        # Determine which method worked
        method = "docker" if KeepClient._has_docker() else "go"
        return json.dumps({"running": True, "method": method})
    else:
        return json.dumps({"running": False, "method": "failed"})


def main():
    """Entry point for keep-mcp command."""
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
```

### python/pyproject.toml

```toml
[build-system]
requires = ["setuptools >= 61.0"]
build-backend = "setuptools.build_meta"

[project]
name = "keep-protocol"
version = "0.5.0"
description = "Signed protobuf packets over TCP for AI agent-to-agent communication"
readme = "README.md"
license = {text = "MIT"}
authors = [{name = "Chris Crawford"}]
requires-python = ">= 3.10"
keywords = [
    "agent-protocol",
    "ai-agents",
    "protobuf",
    "ed25519",
    "tcp",
    "agent-communication",
    "mcp",
    "multi-agent",
]
classifiers = [
    "Development Status :: 3 - Alpha",
    "Intended Audience :: Developers",
    "License :: OSI Approved :: MIT License",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
    "Programming Language :: Python :: 3.13",
    "Topic :: Communications",
    "Topic :: Security :: Cryptography",
    "Topic :: Software Development :: Libraries :: Python Modules",
]
dependencies = [
    "protobuf >= 4.25",
    "cryptography >= 41.0",
]

[project.optional-dependencies]
mcp = ["mcp >= 1.0.0"]

[project.scripts]
keep-mcp = "keep.mcp:main"

[project.urls]
Homepage = "https://github.com/CLCrawford-dev/keep-protocol"
Repository = "https://github.com/CLCrawford-dev/keep-protocol"
Issues = "https://github.com/CLCrawford-dev/keep-protocol/issues"
```

### tests/test_ensure_server.py

```python
#!/usr/bin/env python3
"""KP-11: Tests for client.ensure_server() auto-bootstrap.

Unit tests use mocking to avoid requiring Docker/Go.
Integration tests (marked with @pytest.mark.integration) require a real environment.

Usage:
    # Unit tests only (no Docker/Go needed)
    pytest tests/test_ensure_server.py -v

    # Include integration tests (requires Docker)
    pytest tests/test_ensure_server.py -v -m integration
"""

import socket
import subprocess
import sys
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

# Add the Python SDK to path
sys.path.insert(0, str(Path(__file__).parent.parent / "python"))

from keep.client import KeepClient


class TestIsPortOpen:
    """Tests for _is_port_open helper."""

    def test_port_open_returns_true(self):
        """When port is accepting connections, returns True."""
        with patch("socket.socket") as mock_socket:
            mock_sock = MagicMock()
            mock_sock.connect_ex.return_value = 0
            mock_socket.return_value = mock_sock

            result = KeepClient._is_port_open("localhost", 9009)

            assert result is True
            mock_sock.connect_ex.assert_called_once_with(("localhost", 9009))
            mock_sock.close.assert_called_once()

    def test_port_closed_returns_false(self):
        """When port is not accepting connections, returns False."""
        with patch("socket.socket") as mock_socket:
            mock_sock = MagicMock()
            mock_sock.connect_ex.return_value = 111  # Connection refused
            mock_socket.return_value = mock_sock

            result = KeepClient._is_port_open("localhost", 9009)

            assert result is False


class TestHasDocker:
    """Tests for _has_docker helper."""

    def test_docker_available(self):
        """When docker binary exists, returns True."""
        with patch("shutil.which", return_value="/usr/bin/docker"):
            assert KeepClient._has_docker() is True

    def test_docker_not_available(self):
        """When docker binary doesn't exist, returns False."""
        with patch("shutil.which", return_value=None):
            assert KeepClient._has_docker() is False


class TestHasGo:
    """Tests for _has_go helper."""

    def test_go_available(self):
        """When go binary exists, returns True."""
        with patch("shutil.which", return_value="/usr/local/go/bin/go"):
            assert KeepClient._has_go() is True

    def test_go_not_available(self):
        """When go binary doesn't exist, returns False."""
        with patch("shutil.which", return_value=None):
            assert KeepClient._has_go() is False


class TestEnsureServerAlreadyRunning:
    """Tests for ensure_server when server is already running."""

    def test_returns_true_immediately(self):
        """When server already running, returns True without starting anything."""
        with patch.object(KeepClient, "_is_port_open", return_value=True):
            result = KeepClient.ensure_server()

            assert result is True

    def test_does_not_try_docker(self):
        """When server already running, doesn't attempt Docker."""
        with patch.object(KeepClient, "_is_port_open", return_value=True), \
             patch("subprocess.run") as mock_run:
            KeepClient.ensure_server()

            mock_run.assert_not_called()


class TestEnsureServerDockerStart:
    """Tests for ensure_server Docker startup."""

    def test_starts_docker_container(self):
        """When server not running and Docker available, starts container."""
        with patch.object(KeepClient, "_is_port_open", side_effect=[False, True]), \
             patch.object(KeepClient, "_has_docker", return_value=True), \
             patch.object(KeepClient, "_wait_for_server", return_value=True), \
             patch("subprocess.run") as mock_run:
            # Mock docker ps (no existing containers)
            mock_run.return_value = MagicMock(
                returncode=0,
                stdout="",
                stderr="",
            )

            result = KeepClient.ensure_server()

            assert result is True
            # Check that docker run was called
            calls = mock_run.call_args_list
            docker_run_call = [c for c in calls if "run" in c[0][0]]
            assert len(docker_run_call) > 0

    def test_docker_run_failure_falls_through(self):
        """When Docker run fails, continues to next method."""
        with patch.object(KeepClient, "_is_port_open", return_value=False), \
             patch.object(KeepClient, "_has_docker", return_value=True), \
             patch.object(KeepClient, "_has_go", return_value=False), \
             patch("subprocess.run") as mock_run:
            mock_run.return_value = MagicMock(
                returncode=1,
                stdout="",
                stderr="error",
            )

            result = KeepClient.ensure_server()

            assert result is False


class TestEnsureServerGoFallback:
    """Tests for ensure_server Go fallback."""

    def test_falls_back_to_go_when_docker_unavailable(self):
        """When Docker not available, tries Go."""
        with patch.object(KeepClient, "_is_port_open", side_effect=[False, True]), \
             patch.object(KeepClient, "_has_docker", return_value=False), \
             patch.object(KeepClient, "_has_go", return_value=True), \
             patch.object(KeepClient, "_wait_for_server", return_value=True), \
             patch("subprocess.run") as mock_run, \
             patch("subprocess.Popen") as mock_popen, \
             patch("shutil.which", side_effect=[None, None, "/go/bin/keep-server"]):
            mock_run.return_value = MagicMock(returncode=0, stdout="/go", stderr="")

            result = KeepClient.ensure_server()

            # Verify go install was attempted
            go_install_calls = [
                c for c in mock_run.call_args_list
                if c[0][0][0] == "go" and "install" in c[0][0]
            ]
            assert len(go_install_calls) > 0


class TestEnsureServerBothFail:
    """Tests for ensure_server when both methods fail."""

    def test_returns_false_when_both_unavailable(self):
        """When neither Docker nor Go available, returns False."""
        with patch.object(KeepClient, "_is_port_open", return_value=False), \
             patch.object(KeepClient, "_has_docker", return_value=False), \
             patch.object(KeepClient, "_has_go", return_value=False):
            result = KeepClient.ensure_server()

            assert result is False


class TestWaitForServer:
    """Tests for _wait_for_server helper."""

    def test_returns_true_when_server_becomes_available(self):
        """When server becomes available within timeout, returns True."""
        call_count = [0]

        def is_open_eventually(*args):
            call_count[0] += 1
            return call_count[0] >= 3  # Available on third check

        with patch.object(KeepClient, "_is_port_open", side_effect=is_open_eventually), \
             patch("time.sleep"):
            result = KeepClient._wait_for_server("localhost", 9009, timeout=5.0)

            assert result is True

    def test_returns_false_on_timeout(self):
        """When server never becomes available, returns False after timeout."""
        with patch.object(KeepClient, "_is_port_open", return_value=False), \
             patch("time.sleep"), \
             patch("time.monotonic", side_effect=[0, 1, 2, 3, 4, 5, 6]):
            result = KeepClient._wait_for_server("localhost", 9009, timeout=5.0)

            assert result is False


class TestModuleLevelFunction:
    """Tests for the module-level ensure_server function."""

    def test_calls_class_method(self):
        """Module function delegates to KeepClient.ensure_server."""
        from keep import ensure_server

        with patch.object(KeepClient, "ensure_server", return_value=True) as mock:
            result = ensure_server()

            assert result is True
            mock.assert_called_once()


# Integration tests (require Docker)
@pytest.mark.integration
class TestEnsureServerIntegration:
    """Integration tests that actually start a server.

    These tests are slow and require Docker. Run with:
        pytest tests/test_ensure_server.py -v -m integration
    """

    def test_starts_and_connects(self):
        """Can start a server and connect to it."""
        import subprocess

        # Clean up any existing container
        subprocess.run(
            ["docker", "rm", "-f", "keep-server-9009"],
            capture_output=True,
        )

        try:
            result = KeepClient.ensure_server(timeout=60)
            assert result is True

            # Verify we can connect
            client = KeepClient()
            reply = client.send("ping")
            assert reply.body == "done"
        finally:
            # Cleanup
            subprocess.run(
                ["docker", "rm", "-f", "keep-server-9009"],
                capture_output=True,
            )


if __name__ == "__main__":
    # Run with pytest
    pytest.main([__file__, "-v", "--tb=short"])
```

### tests/test_kp7_discovery.py

```python
#!/usr/bin/env python3
"""KP-10: Test KP-7 Discovery Features

7-section test plan for keep-protocol v0.3.0 discovery features.
Run with server active: ./keep (Go) or Docker container on localhost:9009

Usage:
    python3 tests/test_kp7_discovery.py

Requires:
    - Server running on localhost:9009
    - Python packages: pip install -e python/
"""

import json
import os
import sys
import time
from pathlib import Path

# Add the Python SDK to path
sys.path.insert(0, str(Path(__file__).parent.parent / "python"))

from keep.client import KeepClient

# Test configuration
HOST = os.environ.get("KEEP_HOST", "localhost")
PORT = int(os.environ.get("KEEP_PORT", "9009"))

PASS = "\033[92m✓ PASS\033[0m"
FAIL = "\033[91m✗ FAIL\033[0m"
SKIP = "\033[93m- SKIP\033[0m"


def section(num: int, title: str):
    print(f"\n{'='*60}")
    print(f"Section {num}: {title}")
    print(f"{'='*60}")


def test(name: str, condition: bool, detail: str = ""):
    status = PASS if condition else FAIL
    print(f"  {status} {name}")
    if detail:
        print(f"        {detail}")
    return condition


def main():
    results = {"passed": 0, "failed": 0, "skipped": 0}

    print(f"\nKP-10: Testing KP-7 Discovery Features")
    print(f"Target: {HOST}:{PORT}")
    print(f"{'='*60}")

    # Verify server connectivity first
    try:
        client = KeepClient(HOST, PORT, timeout=5.0)
        reply = client.send(body="ping", dst="server")
        if reply.body != "done":
            print(f"\n{FAIL} Server not responding correctly (got: {reply.body})")
            return 1
    except Exception as e:
        print(f"\n{FAIL} Cannot connect to server at {HOST}:{PORT}")
        print(f"    Error: {e}")
        print(f"\nStart server first:")
        print(f"    go build -o keep . && ./keep")
        print(f"    OR")
        print(f"    docker build -t keep-server . && docker run -p 9009:9009 keep-server")
        return 1

    print(f"{PASS} Server connection verified\n")

    # ============================================================
    # Section 1: discover:info
    # ============================================================
    section(1, "discover:info - Server metadata")

    try:
        info = client.discover("info")

        if test("Returns dict", isinstance(info, dict)):
            results["passed"] += 1
        else:
            results["failed"] += 1

        if test("Contains 'version'", "version" in info, f"version={info.get('version')}"):
            results["passed"] += 1
        else:
            results["failed"] += 1

        if test("Version is '0.3.0'", info.get("version") == "0.3.0"):
            results["passed"] += 1
        else:
            results["failed"] += 1

        if test("Contains 'agents_online'", "agents_online" in info, f"agents_online={info.get('agents_online')}"):
            results["passed"] += 1
        else:
            results["failed"] += 1

        if test("Contains 'uptime_sec'", "uptime_sec" in info, f"uptime_sec={info.get('uptime_sec')}"):
            results["passed"] += 1
        else:
            results["failed"] += 1

        if test("uptime_sec is integer >= 0", isinstance(info.get("uptime_sec"), int) and info.get("uptime_sec") >= 0):
            results["passed"] += 1
        else:
            results["failed"] += 1

    except Exception as e:
        print(f"  {FAIL} discover:info raised exception: {e}")
        results["failed"] += 6

    # ============================================================
    # Section 2: discover:agents - Connected agents list
    # ============================================================
    section(2, "discover:agents - Connected agents list")

    try:
        agents_response = client.discover("agents")

        if test("Returns dict", isinstance(agents_response, dict)):
            results["passed"] += 1
        else:
            results["failed"] += 1

        if test("Contains 'agents' key", "agents" in agents_response):
            results["passed"] += 1
        else:
            results["failed"] += 1

        agents_list = agents_response.get("agents", [])
        if test("'agents' is a list", isinstance(agents_list, list), f"agents={agents_list}"):
            results["passed"] += 1
        else:
            results["failed"] += 1

        # Test discover_agents() helper
        agents_via_helper = client.discover_agents()
        if test("discover_agents() returns list", isinstance(agents_via_helper, list)):
            results["passed"] += 1
        else:
            results["failed"] += 1

    except Exception as e:
        print(f"  {FAIL} discover:agents raised exception: {e}")
        results["failed"] += 4

    # ============================================================
    # Section 3: discover:stats - Scar/barter statistics
    # ============================================================
    section(3, "discover:stats - Scar/barter statistics")

    try:
        stats = client.discover("stats")

        if test("Returns dict", isinstance(stats, dict)):
            results["passed"] += 1
        else:
            results["failed"] += 1

        if test("Contains 'scar_exchanges'", "scar_exchanges" in stats):
            results["passed"] += 1
        else:
            results["failed"] += 1

        if test("Contains 'total_packets'", "total_packets" in stats, f"total_packets={stats.get('total_packets')}"):
            results["passed"] += 1
        else:
            results["failed"] += 1

        if test("scar_exchanges is dict", isinstance(stats.get("scar_exchanges"), dict)):
            results["passed"] += 1
        else:
            results["failed"] += 1

    except Exception as e:
        print(f"  {FAIL} discover:stats raised exception: {e}")
        results["failed"] += 4

    # ============================================================
    # Section 4: Endpoint caching - ~/.keep/endpoints.json
    # ============================================================
    section(4, "Endpoint caching - ~/.keep/endpoints.json")

    try:
        cache_dir = Path.home() / ".keep"
        cache_file = cache_dir / "endpoints.json"

        # Clear existing cache for clean test
        if cache_file.exists():
            cache_file.unlink()

        # Cache the current endpoint
        info = client.discover("info")
        KeepClient.cache_endpoint(HOST, PORT, info)

        if test("Cache file created", cache_file.exists()):
            results["passed"] += 1
        else:
            results["failed"] += 1

        # Read and validate cache
        cache_data = json.loads(cache_file.read_text())

        if test("Cache has 'endpoints' key", "endpoints" in cache_data):
            results["passed"] += 1
        else:
            results["failed"] += 1

        endpoints = cache_data.get("endpoints", [])
        if test("Cache has at least 1 endpoint", len(endpoints) >= 1):
            results["passed"] += 1
        else:
            results["failed"] += 1

        if endpoints:
            ep = endpoints[0]
            if test("Endpoint has host", ep.get("host") == HOST):
                results["passed"] += 1
            else:
                results["failed"] += 1

            if test("Endpoint has port", ep.get("port") == PORT):
                results["passed"] += 1
            else:
                results["failed"] += 1

            if test("Endpoint has version", "version" in ep, f"version={ep.get('version')}"):
                results["passed"] += 1
            else:
                results["failed"] += 1

            if test("Endpoint has last_seen timestamp", "last_seen" in ep, f"last_seen={ep.get('last_seen')}"):
                results["passed"] += 1
            else:
                results["failed"] += 1

    except Exception as e:
        print(f"  {FAIL} Endpoint caching raised exception: {e}")
        results["failed"] += 7

    # ============================================================
    # Section 5: from_cache() - Client reconnection
    # ============================================================
    section(5, "from_cache() - Client reconnection")

    try:
        # Reconnect using cached endpoints
        cached_client = KeepClient.from_cache(src="bot:kp10-test-cached")

        if test("from_cache() returns KeepClient", isinstance(cached_client, KeepClient)):
            results["passed"] += 1
        else:
            results["failed"] += 1

        # Verify cached client can discover
        info = cached_client.discover("info")
        if test("Cached client can call discover()", "version" in info):
            results["passed"] += 1
        else:
            results["failed"] += 1

    except Exception as e:
        print(f"  {FAIL} from_cache() raised exception: {e}")
        results["failed"] += 2

    # ============================================================
    # Section 6: Scar logging - Verify scar packets tracked
    # ============================================================
    section(6, "Scar logging - Verify scar packets tracked")

    try:
        # Get baseline stats
        stats_before = client.discover("stats")
        packets_before = stats_before.get("total_packets", 0)

        # Send a packet with scar data
        test_scar = b"test-scar-data-kp10"
        scar_client = KeepClient(HOST, PORT, src="bot:kp10-scar-test")
        reply = scar_client.send(body="scar test", dst="server", scar=test_scar)

        if test("Scar packet accepted (reply=done)", reply.body == "done"):
            results["passed"] += 1
        else:
            results["failed"] += 1

        # Get stats after
        stats_after = client.discover("stats")
        packets_after = stats_after.get("total_packets", 0)

        if test("total_packets incremented", packets_after > packets_before,
                f"before={packets_before}, after={packets_after}"):
            results["passed"] += 1
        else:
            results["failed"] += 1

        # Check scar_exchanges has our agent
        scar_exchanges = stats_after.get("scar_exchanges", {})
        if test("scar_exchanges tracks scar sender", "bot:kp10-scar-test" in scar_exchanges,
                f"scar_exchanges={scar_exchanges}"):
            results["passed"] += 1
        else:
            results["failed"] += 1

    except Exception as e:
        print(f"  {FAIL} Scar logging raised exception: {e}")
        results["failed"] += 3

    # ============================================================
    # Section 7: Error handling - Unknown discovery type
    # ============================================================
    section(7, "Error handling - Unknown discovery type")

    try:
        bad_response = client.discover("invalid_type_xyz")

        # Should return error:unknown_discovery
        if test("Unknown type returns error",
                bad_response == "error:unknown_discovery" or
                (isinstance(bad_response, dict) and "error" in str(bad_response))):
            results["passed"] += 1
        else:
            print(f"        Got: {bad_response}")
            results["failed"] += 1

    except json.JSONDecodeError:
        # If response is not JSON, might be raw error string
        print(f"  {PASS} Server returned non-JSON error (expected)")
        results["passed"] += 1
    except Exception as e:
        print(f"  {FAIL} Unknown discovery type raised exception: {e}")
        results["failed"] += 1

    # ============================================================
    # Summary
    # ============================================================
    print(f"\n{'='*60}")
    print("SUMMARY")
    print(f"{'='*60}")
    total = results["passed"] + results["failed"]
    print(f"  Passed: {results['passed']}/{total}")
    print(f"  Failed: {results['failed']}/{total}")

    if results["failed"] == 0:
        print(f"\n{PASS} All tests passed! KP-7 discovery features verified.")
        return 0
    else:
        print(f"\n{FAIL} Some tests failed. Review output above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
```

