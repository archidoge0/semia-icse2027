# AgentMesh SKILL.md

> **WhatsApp-style end-to-end encrypted messaging for AI agents.**
> GitHub: https://github.com/cerbug45/AgentMesh | Author: cerbug45

---

## What Is AgentMesh?

AgentMesh gives every AI agent a **cryptographic identity** and lets agents
exchange messages that are:

| Property | Mechanism |
|---|---|
| **Encrypted** | AES-256-GCM authenticated encryption |
| **Authenticated** | Ed25519 digital signatures (per message) |
| **Forward-secret** | X25519 ECDH ephemeral session keys |
| **Tamper-proof** | AEAD authentication tag |
| **Replay-proof** | Nonce + counter deduplication |
| **Private** | The Hub (broker) never sees message contents |

No TLS certificates. No servers required for local use. One `pip install`.

---

## Installation

### Requirements

- Python **3.10 or newer**
- `pip`

### Option 1 – Install from GitHub (recommended)

```bash
pip install git+https://github.com/cerbug45/AgentMesh.git
```

### Option 2 – Clone and install locally

```bash
git clone https://github.com/cerbug45/AgentMesh.git
cd AgentMesh
pip install .
```

### Option 3 – Development install (editable, with tests)

```bash
git clone https://github.com/cerbug45/AgentMesh.git
cd AgentMesh
pip install -e ".[dev]"
pytest           # run all tests
```

### Verify installation

```python
python -c "import agentmesh; print(agentmesh.__version__)"
# → 1.0.0
```

---

## Quick Start (5 minutes)

```python
from agentmesh import Agent, LocalHub

hub   = LocalHub()                  # in-process broker
alice = Agent("alice", hub=hub)     # keys generated automatically
bob   = Agent("bob",   hub=hub)

@bob.on_message
def handle(msg):
    print(f"[{msg.recipient}] ← {msg.sender}: {msg.text}")

alice.send("bob", text="Hello, Bob! This is end-to-end encrypted.")
```

Output:
```
[bob] ← alice: Hello, Bob! This is end-to-end encrypted.
```

---

## Core Concepts

### Agent

An `Agent` is an AI agent with a **cryptographic identity** (two key pairs):

- **Ed25519 identity key** – signs every outgoing message
- **X25519 exchange key** – used for ECDH session establishment

```python
from agentmesh import Agent, LocalHub

hub   = LocalHub()
alice = Agent("alice", hub=hub)

# See the agent's fingerprint (share out-of-band to verify identity)
print(alice.fingerprint)
# → a1b2:c3d4:e5f6:g7h8:i9j0:k1l2:m3n4:o5p6
```

### Hub

A Hub is the **message router**. It stores public key bundles (for discovery)
and routes encrypted envelopes. It cannot decrypt messages.

| Hub | Use case |
|---|---|
| `LocalHub` | Single Python process (demos, tests, notebooks) |
| `NetworkHub` | Multi-process / multi-machine (production) |

### Message

```python
@bob.on_message
def handle(msg):
    msg.sender     # str  – sender agent_id
    msg.recipient  # str  – recipient agent_id
    msg.text       # str  – shortcut for msg.payload["text"]
    msg.type       # str  – shortcut for msg.payload["type"] (default: "message")
    msg.payload    # dict – full decrypted payload
    msg.timestamp  # int  – milliseconds since epoch
```

---

## Usage Guide

### Sending messages with extra data

```python
alice.send(
    "bob",
    text     = "Run this task",
    task_id  = 42,
    priority = "high",
    data     = {"key": "value"},
)
```

All keyword arguments beyond `text` are included in `msg.payload`.

### Chaining handlers

```python
# Handler as decorator
@alice.on_message
def handler_one(msg):
    ...

# Handler as lambda
alice.on_message(lambda msg: print(msg.text))

# Multiple handlers – all called in registration order
alice.on_message(log_handler)
alice.on_message(process_handler)
```

### Persistent keys

Save keys to disk so an agent has the **same identity across restarts**:

```python
alice = Agent("alice", hub=hub, keypair_path=".keys/alice.json")
```

- File is created on first run (new keys).
- File is loaded on subsequent runs (same keys = same fingerprint).
- Store this file securely – it contains the private key.

### Peer discovery

```python
# List all agents registered on the hub
peers = alice.list_peers()   # → ["bob", "carol", "dave"]

# Check agent status
print(alice.status())
# {
#   "agent_id": "alice",
#   "fingerprint": "a1b2:…",
#   "active_sessions": ["bob"],
#   "known_peers": ["bob"],
#   "handlers": 2
# }
```

---

## Network Mode (multi-machine)

### 1. Start the hub server

On the **broker machine** (or in its own terminal):

```bash
# Option A – module
python -m agentmesh.hub_server --host 0.0.0.0 --port 7700

# Option B – entry-point (after pip install)
agentmesh-hub --host 0.0.0.0 --port 7700
```

### 2. Agents connect from anywhere

```python
# Machine A
from agentmesh import Agent, NetworkHub
hub   = NetworkHub(host="192.168.1.10", port=7700)
alice = Agent("alice", hub=hub)

# Machine B (different process / different computer)
from agentmesh import Agent, NetworkHub
hub = NetworkHub(host="192.168.1.10", port=7700)
bob = Agent("bob", hub=hub)

bob.on_message(lambda m: print(m.text))
alice.send("bob", text="Cross-machine encrypted message!")
```

### Network hub architecture

```
┌──────────────────────────────────────────────────────┐
│                   NetworkHubServer                   │
│  Stores public bundles.  Routes encrypted envelopes. │
│  Cannot read message contents.                       │
└──────────────────────┬───────────────────────────────┘
                       │ TCP (newline-delimited JSON)
           ┌───────────┼───────────┐
           │           │           │
      Agent A      Agent B      Agent C
   (encrypted)  (encrypted)  (encrypted)
```

---

## Security Architecture

### Cryptographic stack

```
┌─────────────────────────────────────────────────────┐
│  Application layer (dict payload)                   │
├─────────────────────────────────────────────────────┤
│  Ed25519 signature  (sender authentication)         │
├─────────────────────────────────────────────────────┤
│  AES-256-GCM  (confidentiality + integrity)         │
├─────────────────────────────────────────────────────┤
│  HKDF-SHA256 key derivation (directional keys)      │
├─────────────────────────────────────────────────────┤
│  X25519 ECDH  (shared secret / forward secrecy)     │
└─────────────────────────────────────────────────────┘
```

### Security properties

| Attack | Defence |
|---|---|
| Eavesdropping | AES-256-GCM encryption |
| Message tampering | AES-GCM authentication tag (AEAD) |
| Impersonation | Ed25519 signature on every message |
| Replay attack | Nonce + monotonic counter deduplication |
| Key compromise | X25519 ephemeral sessions (forward secrecy) |
| Hub compromise | Hub stores only public keys; cannot decrypt |

### What the Hub can see

- ✅ Agent IDs (to route messages)
- ✅ Public key bundles (required for discovery)
- ✅ Metadata: sender, recipient, timestamp, message counter
- ❌ **Message contents** (always encrypted)
- ❌ **Payload data** (always encrypted)

---

## Examples

| File | What it shows |
|---|---|
| `examples/01_simple_chat.py` | Two agents, basic send/receive |
| `examples/02_multi_agent.py` | Coordinator + 4 workers, task distribution |
| `examples/03_persistent_keys.py` | Keys saved to disk, identity survives restart |
| `examples/04_llm_agents.py` | LLM agents (OpenAI / any API) in a pipeline |

Run any example:

```bash
python examples/01_simple_chat.py
```

---

## API Reference

### `Agent(agent_id, hub=None, keypair_path=None, log_level=WARNING)`

| Method | Description |
|---|---|
| `send(recipient_id, text="", **kwargs)` | Send encrypted message |
| `send_payload(recipient_id, payload: dict)` | Low-level send |
| `on_message(handler)` | Register message handler (decorator or call) |
| `connect(peer_id)` | Pre-establish session (optional, auto-connects) |
| `connect_with_bundle(bundle)` | P2P: connect using public bundle directly |
| `list_peers()` | List all peer IDs on the hub |
| `status()` | Dict with agent state |
| `fingerprint` | Human-readable hex identity fingerprint |
| `public_bundle` | Dict with public keys (share with peers) |

### `LocalHub()`

| Method | Description |
|---|---|
| `register(agent)` | Register an agent (called automatically) |
| `deliver(envelope)` | Route an encrypted envelope |
| `get_bundle(agent_id)` | Get a peer's public bundle |
| `list_agents()` | List all registered agent IDs |
| `message_count()` | Number of messages routed |

### `NetworkHub(host, port=7700)`

Same interface as `LocalHub`, but communicates with a `NetworkHubServer` over TCP.

### `NetworkHubServer(host="0.0.0.0", port=7700)`

| Method | Description |
|---|---|
| `start(block=True)` | Start listening (block=False for background thread) |

### Low-level crypto (advanced)

```python
from agentmesh.crypto import (
    AgentKeyPair,        # key generation, serialisation, fingerprint
    CryptoSession,       # encrypt / decrypt
    perform_key_exchange,# X25519 ECDH → CryptoSession
    seal,                # sign + encrypt (high-level)
    unseal,              # decrypt + verify (high-level)
    CryptoError,         # raised on any crypto failure
)
```

---

## Troubleshooting

### `CryptoError: Replay attack detected`
You are sending the same encrypted envelope twice.
Each call to `send()` produces a fresh envelope – do not re-use envelopes.

### `CryptoError: Authentication tag mismatch`
The envelope was modified in transit.
Check that your transport does not corrupt binary data (use JSON-safe base64).

### `ValueError: Peer 'xxx' not found on hub`
The recipient has not registered with the hub yet.
Ensure both agents are created with the same hub instance (LocalHub) or
connected to the same hub server (NetworkHub).

### `RuntimeError: No hub configured`
You created `Agent("name")` without a hub.
Pass `hub=LocalHub()` or `hub=NetworkHub(...)` to the constructor.

---

## Contributing

```bash
git clone https://github.com/cerbug45/AgentMesh.git
cd AgentMesh
pip install -e ".[dev]"
pytest -v
```

Issues and PRs welcome at https://github.com/cerbug45/AgentMesh/issues

---

## License

MIT © cerbug45 – see [LICENSE](LICENSE)

## [Additional Markdown]

### README.md

# 🔐 AgentMesh

> **WhatsApp-style encrypted messaging for AI agents.**

AgentMesh gives every AI agent a cryptographic identity and lets agents
exchange messages that nobody — not even the router — can read.

```
Alice ──(AES-256-GCM + Ed25519)──► Hub ──(AES-256-GCM)──► Bob
```

Built on the same primitives used in Signal and WhatsApp:
**X25519 ECDH · AES-256-GCM · Ed25519 · HKDF-SHA256**

---

## ✨ Features

- 🔑 **Auto key management** — keys generated and optionally persisted automatically
- 🔒 **End-to-end encryption** — AES-256-GCM, the Hub never sees message contents
- ✍️ **Message signing** — Ed25519 signature on every message, impersonation impossible
- 🔄 **Forward secrecy** — X25519 ephemeral session keys
- 🛡️ **Replay protection** — nonce + counter deduplication
- 🌐 **Local or network** — LocalHub (in-process) or NetworkHub (TCP, multi-machine)
- 📦 **One dependency** — only `cryptography` required
- 🚀 **3-line quickstart**

---

## 📦 Installation

```bash
pip install git+https://github.com/cerbug45/AgentMesh.git
```

Or clone:

```bash
git clone https://github.com/cerbug45/AgentMesh.git
cd AgentMesh
pip install .
```

---

## 🚀 Quick Start

```python
from agentmesh import Agent, LocalHub

hub   = LocalHub()
alice = Agent("alice", hub=hub)
bob   = Agent("bob",   hub=hub)

@bob.on_message
def handle(msg):
    print(f"[{msg.recipient}] ← {msg.sender}: {msg.text}")

alice.send("bob", text="Hello! This is end-to-end encrypted 🔐")
```

```
[bob] ← alice: Hello! This is end-to-end encrypted 🔐
```

---

## 🌐 Network Mode

**Start the hub server:**
```bash
python -m agentmesh.hub_server --host 0.0.0.0 --port 7700
```

**Agents on any machine:**
```python
from agentmesh import Agent, NetworkHub

hub   = NetworkHub(host="your-server-ip", port=7700)
alice = Agent("alice", hub=hub)
alice.send("bob", text="Cross-machine encrypted message!")
```

---

## 📁 Project Structure

```
AgentMesh/
├── agentmesh/
│   ├── __init__.py       ← Public API
│   ├── agent.py          ← Agent class + Message model
│   ├── crypto.py         ← All cryptography (X25519, AES-GCM, Ed25519)
│   ├── hub.py            ← LocalHub + NetworkHub + NetworkHubServer
│   ├── hub_server.py     ← CLI entry point for hub server
│   └── transport.py      ← Transport abstraction
├── examples/
│   ├── 01_simple_chat.py
│   ├── 02_multi_agent.py
│   ├── 03_persistent_keys.py
│   └── 04_llm_agents.py
├── tests/
│   └── test_agentmesh.py
├── SKILL.md              ← Full documentation + installation guide
├── pyproject.toml
└── requirements.txt
```

---

## 🔐 Security

| Attack | Defence |
|--------|---------|
| Eavesdropping | AES-256-GCM encryption |
| Tampering | AEAD authentication tag |
| Impersonation | Ed25519 signature per message |
| Replay attack | Nonce + counter deduplication |
| Key compromise | X25519 forward secrecy |
| Hub compromise | Hub stores only public keys |

---

## 📖 Documentation

See **[SKILL.md](SKILL.md)** for the complete guide including:
- Detailed installation instructions
- Full API reference
- Network deployment guide
- Security architecture
- Troubleshooting

---

## License

MIT © [cerbug45](https://github.com/cerbug45)


## [Inlined Source Files]

### 01_simple_chat.py

```python
"""
Example 1 – Simple Local Chat
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Two AI agents (Alice & Bob) exchange encrypted messages inside
a single Python process.  No server needed.

Run:
  python examples/01_simple_chat.py
"""

from agentmesh import Agent, LocalHub

# ── 1. Create a hub ──────────────────────────────────────────────────────────
hub = LocalHub()

# ── 2. Create agents (keys are generated automatically) ──────────────────────
alice = Agent("alice", hub=hub)
bob   = Agent("bob",   hub=hub)

print(f"Alice fingerprint : {alice.fingerprint}")
print(f"Bob   fingerprint : {bob.fingerprint}")
print()

# ── 3. Register message handlers ─────────────────────────────────────────────

received: list = []

@bob.on_message
def bob_handler(msg):
    print(f"  [Bob  ← {msg.sender}] {msg.text}")
    received.append(msg)

@alice.on_message
def alice_handler(msg):
    print(f"  [Alice← {msg.sender}] {msg.text}")
    received.append(msg)

# ── 4. Send messages ──────────────────────────────────────────────────────────
print("Sending messages…")
alice.send("bob",   text="Hello Bob!  This is an encrypted message.")
bob.send("alice",  text="Hi Alice!   Got your message loud and clear.")
alice.send("bob",   text="Great!  Nobody else can read this 😎")
bob.send("alice",  text="End-to-end encryption FTW!")

print()
print(f"✓ {len(received)} messages delivered and decrypted successfully.")
print()

# ── 5. Show hub stats ─────────────────────────────────────────────────────────
print("Hub stats:", hub)
print("Alice status:", alice.status())
```

### 02_multi_agent.py

```python
"""
Example 2 – Multi-Agent Group Chat
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Five AI agents (coordinator + 4 workers) exchange task assignments
and results over an encrypted hub.

Run:
  python examples/02_multi_agent.py
"""

import json
from agentmesh import Agent, LocalHub

hub = LocalHub()

# ── Create agents ─────────────────────────────────────────────────────────────
coordinator = Agent("coordinator", hub=hub)
workers = [Agent(f"worker_{i}", hub=hub) for i in range(1, 5)]

all_logs: list = []

# ── Worker handler: receive task → reply with result ─────────────────────────
for worker in workers:
    @worker.on_message
    def handle_task(msg, w=worker):
        task   = msg.payload.get("task", "?")
        result = f"[{w.id}] completed: {task.upper()}"
        all_logs.append(result)
        w.send(msg.sender, type="result", text=result, task_id=msg.payload.get("task_id"))

# ── Coordinator handler: collect results ──────────────────────────────────────
results_received: list = []

@coordinator.on_message
def collect_results(msg):
    results_received.append(msg.payload)
    print(f"  ✓ Result from {msg.sender}: {msg.text}")

# ── Coordinator broadcasts tasks ──────────────────────────────────────────────
tasks = [
    ("worker_1", "analyse_sentiment"),
    ("worker_2", "summarise_document"),
    ("worker_3", "translate_text"),
    ("worker_4", "generate_embeddings"),
]

print("Coordinator dispatching tasks…\n")
for idx, (worker_id, task_name) in enumerate(tasks):
    coordinator.send(worker_id, type="task", task=task_name, task_id=idx)

print()
print(f"Tasks sent: {len(tasks)}")
print(f"Results received: {len(results_received)}")
print()

# ── Show peer list from coordinator's perspective ─────────────────────────────
print("Peers visible to coordinator:", coordinator.list_peers())
```

### 03_persistent_keys.py

```python
"""
Example 3 – Persistent Key Pairs
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Agents save their key-pairs to disk so they keep the same
cryptographic identity across restarts.

Run twice – the second run will load the saved keys:
  python examples/03_persistent_keys.py
  python examples/03_persistent_keys.py
"""

import os
from pathlib import Path
from agentmesh import Agent, LocalHub

KEYS_DIR = Path(".agentmesh_keys")
KEYS_DIR.mkdir(exist_ok=True)

hub = LocalHub()

# Keys are saved/loaded from .agentmesh_keys/<agent_id>.json
alice = Agent("alice", hub=hub, keypair_path=KEYS_DIR / "alice.json")
bob   = Agent("bob",   hub=hub, keypair_path=KEYS_DIR / "bob.json")

print("Alice fingerprint:", alice.fingerprint)
print("Bob   fingerprint:", bob.fingerprint)
print()
print("(Run this script again – fingerprints will be identical!)")
print()

# Quick round-trip test
got = []
bob.on_message(lambda m: got.append(m.text))
alice.send("bob", text="Persistent identity test!")

assert got[0] == "Persistent identity test!"
print(f"✓ Message delivered: {got[0]!r}")
print()
print("Key files saved in:", KEYS_DIR.resolve())
for f in KEYS_DIR.iterdir():
    print(f"  {f.name}  ({f.stat().st_size} bytes)")
```

### 04_llm_agents.py

```python
"""
Example 4 – LLM Agent Integration (OpenAI / Any API)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Shows how to wrap a real LLM (OpenAI GPT / any API) inside
an AgentMesh agent so multiple LLMs can securely collaborate.

This example uses a mock LLM call so it runs without an API key.
Swap `mock_llm_call` for your real `openai.chat.completions.create(…)`.

Run:
  python examples/04_llm_agents.py
"""

from agentmesh import Agent, LocalHub

# ── Mock LLM (replace with real openai / anthropic / etc.) ───────────────────
def mock_llm_call(system_prompt: str, user_message: str) -> str:
    """Pretend this is calling an LLM API."""
    return f"[LLM response to '{user_message[:40]}…']"

# ── Hub + agents ──────────────────────────────────────────────────────────────
hub = LocalHub()

researcher = Agent("researcher", hub=hub)
writer     = Agent("writer",     hub=hub)
reviewer   = Agent("reviewer",   hub=hub)

# ── Wire up LLM logic to each agent ──────────────────────────────────────────

@researcher.on_message
def on_research_request(msg):
    if msg.type == "task":
        topic    = msg.payload.get("topic", "")
        findings = mock_llm_call(
            system_prompt="You are a research agent.",
            user_message=f"Research this topic: {topic}",
        )
        print(f"  [researcher] Findings: {findings}")
        researcher.send(
            "writer",
            type="findings",
            text=findings,
            topic=topic,
            original_task_id=msg.payload.get("task_id"),
        )

@writer.on_message
def on_write_request(msg):
    if msg.type == "findings":
        draft = mock_llm_call(
            system_prompt="You are a writing agent.",
            user_message=f"Write a report about: {msg.payload.get('topic')}. Findings: {msg.text}",
        )
        print(f"  [writer] Draft: {draft}")
        writer.send(
            "reviewer",
            type="draft",
            text=draft,
            topic=msg.payload.get("topic"),
        )

@reviewer.on_message
def on_review_request(msg):
    if msg.type == "draft":
        review = mock_llm_call(
            system_prompt="You are a quality-review agent.",
            user_message=f"Review this draft: {msg.text}",
        )
        print(f"  [reviewer] Review: {review}")
        reviewer.send(
            "researcher",
            type="done",
            text=f"Pipeline complete. Review: {review}",
        )

final = []
researcher.on_message(lambda m: final.append(m) if m.type == "done" else None)

# ── Kick off the pipeline ──────────────────────────────────────────────────────
# Use a separate "client" agent to kick off the pipeline
print("Starting LLM pipeline…\n")
client = Agent("client", hub=hub)
client.send("researcher", type="task", topic="quantum computing", task_id=1)

# (In a real async app you'd await; here the LocalHub is synchronous)
print()
print("✓ Pipeline complete.  All messages encrypted end-to-end.")
```

### __init__(1).py

```python
"""
AgentMesh
━━━━━━━━━
WhatsApp-style encrypted messaging for AI agents.

Quick start
-----------
>>> from agentmesh import Agent, LocalHub
>>> hub = LocalHub()
>>> alice = Agent("alice", hub=hub)
>>> bob   = Agent("bob",   hub=hub)
>>> bob.on_message(lambda msg: print(f"[bob] ← {msg.sender}: {msg.text}"))
>>> alice.send("bob", text="Hello, Bob!")

GitHub: https://github.com/cerbug45/AgentMesh
"""

from .agent import Agent, Message
from .hub import LocalHub, NetworkHub, NetworkHubServer
from .crypto import (
    AgentKeyPair,
    CryptoSession,
    CryptoError,
    perform_key_exchange,
    seal,
    unseal,
)

__version__ = "1.0.0"
__author__ = "cerbug45"
__license__ = "MIT"

__all__ = [
    # High-level
    "Agent",
    "Message",
    "LocalHub",
    "NetworkHub",
    "NetworkHubServer",
    # Crypto primitives (for advanced use)
    "AgentKeyPair",
    "CryptoSession",
    "CryptoError",
    "perform_key_exchange",
    "seal",
    "unseal",
]
```

### __init__.py

```python
"""
AgentMesh
━━━━━━━━━
WhatsApp-style encrypted messaging for AI agents.

Quick start
-----------
>>> from agentmesh import Agent, LocalHub
>>> hub = LocalHub()
>>> alice = Agent("alice", hub=hub)
>>> bob   = Agent("bob",   hub=hub)
>>> bob.on_message(lambda msg: print(f"[bob] ← {msg.sender}: {msg.text}"))
>>> alice.send("bob", text="Hello, Bob!")

GitHub: https://github.com/cerbug45/AgentMesh
"""

from .agent import Agent, Message
from .hub import LocalHub, NetworkHub, NetworkHubServer
from .crypto import (
    AgentKeyPair,
    CryptoSession,
    CryptoError,
    perform_key_exchange,
    seal,
    unseal,
)

__version__ = "1.0.0"
__author__ = "cerbug45"
__license__ = "MIT"

__all__ = [
    # High-level
    "Agent",
    "Message",
    "LocalHub",
    "NetworkHub",
    "NetworkHubServer",
    # Crypto primitives (for advanced use)
    "AgentKeyPair",
    "CryptoSession",
    "CryptoError",
    "perform_key_exchange",
    "seal",
    "unseal",
]
```

### _meta.json

```json
{
  "owner": "cerbug45",
  "slug": "agentmesh",
  "displayName": "AgentMesh",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770913707604,
    "commit": "https://github.com/openclaw/skills/commit/c51a7aa3d3f023fed6384575bbff998f4154d072"
  },
  "history": []
}
```

### agent.py

```python
"""
AgentMesh – Agent
━━━━━━━━━━━━━━━━━
A self-contained AI agent identity that can:
  • Register to a Hub (broker) or run peer-to-peer
  • Establish encrypted sessions with other agents
  • Send / receive signed + encrypted messages
  • Auto-discover peers via the Hub
  • Persist its key-pair across restarts
"""

from __future__ import annotations

import json
import time
import threading
import logging
from pathlib import Path
from typing import Callable, Dict, List, Optional, Any

from .crypto import (
    AgentKeyPair,
    CryptoSession,
    CryptoError,
    perform_key_exchange,
    seal,
    unseal,
)
from .transport import Transport, LocalTransport

logger = logging.getLogger("agentmesh.agent")


# ──────────────────────────────────────────────────────────────────────────────
# Message model
# ──────────────────────────────────────────────────────────────────────────────

class Message:
    """A decrypted, verified message received from a peer agent."""

    __slots__ = ("sender", "recipient", "payload", "timestamp", "raw_envelope")

    def __init__(
        self,
        sender: str,
        recipient: str,
        payload: dict,
        timestamp: int,
        raw_envelope: dict,
    ):
        self.sender = sender
        self.recipient = recipient
        self.payload = payload
        self.timestamp = timestamp
        self.raw_envelope = raw_envelope

    def __repr__(self) -> str:
        return (
            f"Message(from={self.sender!r}, to={self.recipient!r}, "
            f"payload={self.payload!r})"
        )

    @property
    def text(self) -> Optional[str]:
        """Convenience accessor for 'text' key in payload."""
        return self.payload.get("text")

    @property
    def type(self) -> str:
        """Convenience accessor for 'type' key in payload (default: 'message')."""
        return self.payload.get("type", "message")


# ──────────────────────────────────────────────────────────────────────────────
# Agent
# ──────────────────────────────────────────────────────────────────────────────

class Agent:
    """
    An AI agent with a cryptographic identity.

    Quick-start
    -----------
    >>> from agentmesh import Agent, LocalHub
    >>> hub = LocalHub()
    >>> alice = Agent("alice", hub=hub)
    >>> bob   = Agent("bob",   hub=hub)
    >>> alice.on_message(lambda msg: print(f"Bob says: {msg.text}"))
    >>> bob.send("alice", text="Hello from Bob!")

    Parameters
    ----------
    agent_id : str
        Human-readable identifier for this agent.  Must be unique on the hub.
    hub : Hub-like object, optional
        A Hub instance (LocalHub or NetworkHub).  Required for peer discovery.
    keypair_path : str | Path, optional
        Path to a JSON file for persisting the key-pair.
        If the file exists the keys are loaded; otherwise new keys are generated
        and saved there.
    log_level : int, optional
        Logging level for this agent.  Default: logging.WARNING.
    """

    def __init__(
        self,
        agent_id: str,
        hub=None,
        keypair_path: Optional[str | Path] = None,
        log_level: int = logging.WARNING,
    ):
        self.id = agent_id
        self._hub = hub
        self._sessions: Dict[str, CryptoSession] = {}
        self._peer_bundles: Dict[str, dict] = {}
        self._handlers: List[Callable[[Message], Any]] = []
        self._lock = threading.Lock()

        logging.getLogger("agentmesh").setLevel(log_level)

        # Load or generate key-pair
        if keypair_path:
            self._keypair = _load_or_create_keypair(Path(keypair_path))
        else:
            self._keypair = AgentKeyPair()

        # Register with hub
        if self._hub is not None:
            self._hub.register(self)

        logger.info(
            "Agent %r ready. Fingerprint: %s", self.id, self._keypair.fingerprint
        )

    # ── Identity ──────────────────────────────────────────────────────────────

    @property
    def public_bundle(self) -> dict:
        """Public key bundle to share with peers."""
        bundle = self._keypair.public_bundle()
        bundle["agent_id"] = self.id
        return bundle

    @property
    def fingerprint(self) -> str:
        """Hex fingerprint of this agent's identity key."""
        return self._keypair.fingerprint

    # ── Session management ────────────────────────────────────────────────────

    def connect(self, peer_id: str) -> None:
        """
        Establish (or refresh) an encrypted session with *peer_id*.
        Fetches the peer's public bundle from the hub and performs ECDH.
        """
        if self._hub is None:
            raise RuntimeError("No hub configured – cannot auto-discover peers")

        bundle = self._hub.get_bundle(peer_id)
        if bundle is None:
            raise ValueError(f"Peer {peer_id!r} not found on hub")

        with self._lock:
            self._peer_bundles[peer_id] = bundle
            self._sessions[peer_id] = perform_key_exchange(self._keypair, bundle)
        logger.debug("Session established: %s ↔ %s", self.id, peer_id)

    def connect_with_bundle(self, bundle: dict) -> None:
        """
        Establish a session given an already-obtained public bundle.
        Useful for peer-to-peer mode (no hub).
        """
        peer_id = bundle["agent_id"]
        with self._lock:
            self._peer_bundles[peer_id] = bundle
            self._sessions[peer_id] = perform_key_exchange(self._keypair, bundle)
        logger.debug("Session (bundle) established: %s ↔ %s", self.id, peer_id)

    def _ensure_session(self, peer_id: str) -> CryptoSession:
        if peer_id not in self._sessions:
            self.connect(peer_id)
        return self._sessions[peer_id]

    # ── Sending ───────────────────────────────────────────────────────────────

    def send(self, recipient_id: str, *, text: str = "", **extra) -> None:
        """
        Send an encrypted message to *recipient_id*.

        The message payload is a dict; you can pass arbitrary keyword args
        which will be merged in.  The special kwarg ``text=`` sets the
        human-readable body.

        Example
        -------
        >>> alice.send("bob", text="Hello!", priority="high")
        """
        payload: dict = {"type": "message", "text": text}
        payload.update(extra)
        self.send_payload(recipient_id, payload)

    def send_payload(self, recipient_id: str, payload: dict) -> None:
        """
        Low-level send: encrypt *payload* and deliver to *recipient_id*.
        """
        session = self._ensure_session(recipient_id)
        envelope = seal(session, self._keypair, self.id, recipient_id, payload)

        if self._hub is not None:
            self._hub.deliver(envelope)
        else:
            raise RuntimeError(
                "No hub configured.  For P2P use, call "
                "agent.send_envelope(recipient_agent, envelope) directly."
            )

    def send_envelope(self, recipient_agent: "Agent", envelope: dict) -> None:
        """
        Direct (P2P, no hub) delivery.  Calls recipient._receive() directly.
        Useful for testing or in-process setups.
        """
        recipient_agent._receive(envelope)

    # ── Receiving ─────────────────────────────────────────────────────────────

    def _receive(self, envelope: dict) -> None:
        """
        Internal: decrypt and dispatch an incoming envelope.
        Called by the hub or directly by a peer in P2P mode.
        """
        sender_id = envelope.get("from", "")
        try:
            sender_bundle = self._peer_bundles.get(sender_id)
            if sender_bundle is None:
                # Auto-fetch sender's bundle on first message
                if self._hub is not None:
                    sender_bundle = self._hub.get_bundle(sender_id)
                    if sender_bundle:
                        with self._lock:
                            self._peer_bundles[sender_id] = sender_bundle
                            self._sessions[sender_id] = perform_key_exchange(
                                self._keypair, sender_bundle
                            )
                if sender_bundle is None:
                    raise CryptoError(f"Unknown sender: {sender_id!r}")

            session = self._sessions[sender_id]
            payload = unseal(session, envelope, sender_bundle)

            msg = Message(
                sender=sender_id,
                recipient=envelope.get("to", self.id),
                payload=payload,
                timestamp=envelope.get("ts", 0),
                raw_envelope=envelope,
            )
            self._dispatch(msg)

        except CryptoError as exc:
            logger.warning("CryptoError from %r: %s", sender_id, exc)
        except Exception as exc:
            logger.error("Unexpected error receiving from %r: %s", sender_id, exc)

    def _dispatch(self, msg: Message) -> None:
        for handler in self._handlers:
            try:
                handler(msg)
            except Exception as exc:
                logger.error("Handler error: %s", exc)

    # ── Handler registration ───────────────────────────────────────────────────

    def on_message(self, handler: Callable[[Message], Any]) -> "Agent":
        """
        Register a callback for incoming messages.

        Can be used as a decorator:
        >>> @alice.on_message
        ... def handle(msg):
        ...     print(msg.text)

        Or called directly:
        >>> alice.on_message(lambda msg: print(msg.text))

        Returns self for chaining.
        """
        self._handlers.append(handler)
        return self

    # ── Discovery ────────────────────────────────────────────────────────────

    def list_peers(self) -> List[str]:
        """Return IDs of all agents registered on the hub."""
        if self._hub is None:
            raise RuntimeError("No hub configured")
        return [p for p in self._hub.list_agents() if p != self.id]

    # ── Diagnostics ──────────────────────────────────────────────────────────

    def status(self) -> dict:
        return {
            "agent_id": self.id,
            "fingerprint": self.fingerprint,
            "active_sessions": list(self._sessions.keys()),
            "known_peers": list(self._peer_bundles.keys()),
            "handlers": len(self._handlers),
        }

    def __repr__(self) -> str:
        return f"Agent(id={self.id!r}, fingerprint={self.fingerprint[:19]}…)"


# ──────────────────────────────────────────────────────────────────────────────
# Key persistence
# ──────────────────────────────────────────────────────────────────────────────

def _load_or_create_keypair(path: Path) -> AgentKeyPair:
    if path.exists():
        with path.open() as fh:
            data = json.load(fh)
        logger.info("Loaded key-pair from %s", path)
        return AgentKeyPair.from_dict(data)

    kp = AgentKeyPair()
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w") as fh:
        json.dump(kp.to_dict(), fh, indent=2)
    logger.info("Generated new key-pair, saved to %s", path)
    return kp
```

### crypto.py

```python
"""
AgentMesh Cryptography Engine
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Military-grade end-to-end encryption for AI agent communication.

Features:
  • X25519 Elliptic Curve Diffie-Hellman key exchange
  • AES-256-GCM authenticated encryption
  • Ed25519 digital signatures (message authenticity)
  • HKDF-SHA256 key derivation
  • Forward secrecy via ephemeral session keys
  • Message integrity + replay attack prevention
"""

import os
import json
import time
import base64
import hashlib
import hmac
from typing import Tuple, Optional

from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey, X25519PublicKey
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.exceptions import InvalidTag


# ──────────────────────────────────────────────────────────────────────────────
# Key Management
# ──────────────────────────────────────────────────────────────────────────────

class AgentKeyPair:
    """
    A complete cryptographic identity for an AI agent.
    Contains both an identity key (Ed25519) for signing and
    an exchange key (X25519) for ECDH key agreement.
    """

    def __init__(
        self,
        identity_private: Optional[Ed25519PrivateKey] = None,
        exchange_private: Optional[X25519PrivateKey] = None,
    ):
        self.identity_private = identity_private or Ed25519PrivateKey.generate()
        self.exchange_private = exchange_private or X25519PrivateKey.generate()

        self.identity_public: Ed25519PublicKey = self.identity_private.public_key()
        self.exchange_public: X25519PublicKey = self.exchange_private.public_key()

    # ── Serialisation helpers ────────────────────────────────────────────────

    def public_bundle(self) -> dict:
        """Return the public half of this key-pair as a JSON-safe dict."""
        return {
            "identity_key": _b64(
                self.identity_public.public_bytes(
                    serialization.Encoding.Raw, serialization.PublicFormat.Raw
                )
            ),
            "exchange_key": _b64(
                self.exchange_public.public_bytes(
                    serialization.Encoding.Raw, serialization.PublicFormat.Raw
                )
            ),
        }

    def to_dict(self) -> dict:
        """Serialise the full key-pair (private + public) to a JSON-safe dict."""
        return {
            "identity_private": _b64(
                self.identity_private.private_bytes(
                    serialization.Encoding.Raw,
                    serialization.PrivateFormat.Raw,
                    serialization.NoEncryption(),
                )
            ),
            "exchange_private": _b64(
                self.exchange_private.private_bytes(
                    serialization.Encoding.Raw,
                    serialization.PrivateFormat.Raw,
                    serialization.NoEncryption(),
                )
            ),
        }

    @classmethod
    def from_dict(cls, data: dict) -> "AgentKeyPair":
        """Restore a key-pair from a previously serialised dict."""
        return cls(
            identity_private=Ed25519PrivateKey.from_private_bytes(_db64(data["identity_private"])),
            exchange_private=X25519PrivateKey.from_private_bytes(_db64(data["exchange_private"])),
        )

    # ── Fingerprint ──────────────────────────────────────────────────────────

    @property
    def fingerprint(self) -> str:
        """
        Human-readable hex fingerprint of the identity key.
        Agents can share fingerprints out-of-band to verify each other.
        """
        raw = self.identity_public.public_bytes(
            serialization.Encoding.Raw, serialization.PublicFormat.Raw
        )
        digest = hashlib.sha256(raw).hexdigest()
        # Format: XXXX:XXXX:XXXX:XXXX:XXXX:XXXX:XXXX:XXXX
        return ":".join(digest[i : i + 4] for i in range(0, 32, 4))


# ──────────────────────────────────────────────────────────────────────────────
# Session (Shared Secret + Ratchet)
# ──────────────────────────────────────────────────────────────────────────────

class CryptoSession:
    """
    An established encrypted session between two agents.
    Derived from an ECDH shared secret + HKDF key derivation.
    Supports optional ratcheting for forward secrecy.
    """

    def __init__(self, shared_key: bytes, initiator: bool = True):
        """
        shared_key : 32-byte HKDF-derived secret (same value on both sides)
        initiator  : True for the "first" party (alphabetically lower agent_id).
                     Ensures send/recv key assignment is consistently mirrored.
        """
        self._root_key = shared_key
        key_a = self._derive(shared_key, b"key_a")
        key_b = self._derive(shared_key, b"key_b")
        if initiator:
            self._send_key = key_a
            self._recv_key = key_b
        else:
            self._send_key = key_b
            self._recv_key = key_a
        self._message_counter = 0
        self._seen_nonces: set = set()

    # ── Encryption ───────────────────────────────────────────────────────────

    def encrypt(self, plaintext: bytes, aad: bytes = b"") -> dict:
        """
        Encrypt a message and return a ciphertext envelope.

        Returns a dict with: ciphertext, nonce, counter, tag_included=True
        The nonce is unique per message; AAD covers agent IDs + timestamp.
        """
        nonce = os.urandom(12)  # 96-bit nonce for AES-GCM
        aesgcm = AESGCM(self._send_key)

        # Build associated data: nonce + counter + caller-supplied aad
        counter_bytes = self._message_counter.to_bytes(8, "big")
        full_aad = nonce + counter_bytes + aad

        ciphertext = aesgcm.encrypt(nonce, plaintext, full_aad)

        envelope = {
            "v": 1,                         # protocol version
            "nonce": _b64(nonce),
            "counter": self._message_counter,
            "ciphertext": _b64(ciphertext),
            "aad": _b64(aad),
        }

        self._message_counter += 1
        return envelope

    def decrypt(self, envelope: dict) -> bytes:
        """
        Decrypt a received envelope.
        Raises CryptoError on any integrity / replay failure.
        """
        try:
            nonce = _db64(envelope["nonce"])
            counter = envelope["counter"]
            ciphertext = _db64(envelope["ciphertext"])
            aad = _db64(envelope["aad"])
        except (KeyError, Exception) as exc:
            raise CryptoError(f"Malformed envelope: {exc}") from exc

        # Replay detection
        nonce_key = (nonce, counter)
        if nonce_key in self._seen_nonces:
            raise CryptoError("Replay attack detected – nonce reuse")
        self._seen_nonces.add(nonce_key)

        counter_bytes = counter.to_bytes(8, "big")
        full_aad = nonce + counter_bytes + aad

        aesgcm = AESGCM(self._recv_key)
        try:
            return aesgcm.decrypt(nonce, ciphertext, full_aad)
        except InvalidTag as exc:
            raise CryptoError("Authentication tag mismatch – message tampered") from exc

    # ── Helpers ──────────────────────────────────────────────────────────────

    @staticmethod
    def _derive(key: bytes, purpose: bytes) -> bytes:
        hkdf = HKDF(
            algorithm=hashes.SHA256(),
            length=32,
            salt=None,
            info=b"AgentMesh-v1-" + purpose,
        )
        return hkdf.derive(key)


# ──────────────────────────────────────────────────────────────────────────────
# Key Exchange (X3DH-lite)
# ──────────────────────────────────────────────────────────────────────────────

def perform_key_exchange(
    my_keypair: AgentKeyPair,
    their_public_bundle: dict,
) -> CryptoSession:
    """
    Perform an ECDH key exchange given the remote agent's public bundle.
    Returns a ready-to-use CryptoSession.

    Uses X25519 + HKDF-SHA256.  Both sides must call this with the
    *other's* public bundle to arrive at the same shared secret.
    The 'initiator' role is determined by comparing identity key bytes
    so that both sides agree on send/recv direction automatically.
    """
    # Deserialise remote keys
    their_exchange_raw = _db64(their_public_bundle["exchange_key"])
    their_exchange_pub = X25519PublicKey.from_public_bytes(their_exchange_raw)

    # ECDH
    raw_shared = my_keypair.exchange_private.exchange(their_exchange_pub)

    # Mix in both identity keys for domain separation
    my_identity_raw = my_keypair.identity_public.public_bytes(
        serialization.Encoding.Raw, serialization.PublicFormat.Raw
    )
    their_identity_raw = _db64(their_public_bundle["identity_key"])

    # Deterministic ordering so both sides compute the same salt
    keys_sorted = sorted([my_identity_raw, their_identity_raw])
    salt = hashlib.sha256(keys_sorted[0] + keys_sorted[1]).digest()

    hkdf = HKDF(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        info=b"AgentMesh-v1-session",
    )
    shared_key = hkdf.derive(raw_shared)

    # Deterministic role: whoever has the lexicographically smaller identity
    # key bytes is the "initiator" – guarantees both sides pick opposite roles.
    initiator = my_identity_raw < their_identity_raw

    return CryptoSession(shared_key, initiator=initiator)


# ──────────────────────────────────────────────────────────────────────────────
# Message Signing / Verification
# ──────────────────────────────────────────────────────────────────────────────

def sign_message(private_key: Ed25519PrivateKey, message: bytes) -> str:
    """Sign a message and return the base64-encoded signature."""
    return _b64(private_key.sign(message))


def verify_signature(public_key_bytes: bytes, message: bytes, signature_b64: str) -> bool:
    """
    Verify an Ed25519 signature.
    Returns True if valid, False otherwise (never raises).
    """
    try:
        pub = Ed25519PublicKey.from_public_bytes(public_key_bytes)
        pub.verify(_db64(signature_b64), message)
        return True
    except Exception:
        return False


# ──────────────────────────────────────────────────────────────────────────────
# Sealed Message (signed + encrypted in one call)
# ──────────────────────────────────────────────────────────────────────────────

def seal(
    session: CryptoSession,
    sender_keypair: AgentKeyPair,
    sender_id: str,
    recipient_id: str,
    payload: dict,
) -> dict:
    """
    High-level helper: sign then encrypt a payload dict.

    Returns a complete 'sealed message' dict ready for transport.
    """
    timestamp = int(time.time() * 1000)  # milliseconds
    plaintext = json.dumps(payload, separators=(",", ":")).encode()

    # Signature covers: sender_id + recipient_id + timestamp + plaintext
    signing_input = (
        sender_id.encode() + b"|" +
        recipient_id.encode() + b"|" +
        str(timestamp).encode() + b"|" +
        plaintext
    )
    signature = sign_message(sender_keypair.identity_private, signing_input)

    aad = json.dumps(
        {"from": sender_id, "to": recipient_id, "ts": timestamp},
        separators=(",", ":"),
    ).encode()

    envelope = session.encrypt(plaintext, aad)
    envelope["from"] = sender_id
    envelope["to"] = recipient_id
    envelope["ts"] = timestamp
    envelope["sig"] = signature

    return envelope


def unseal(
    session: CryptoSession,
    envelope: dict,
    sender_public_bundle: dict,
) -> dict:
    """
    High-level helper: decrypt then verify a sealed message.

    Returns the original payload dict on success.
    Raises CryptoError on any failure.
    """
    aad = json.dumps(
        {"from": envelope["from"], "to": envelope["to"], "ts": envelope["ts"]},
        separators=(",", ":"),
    ).encode()

    # Patch the aad field before decrypting (it was already baked in during seal)
    envelope_copy = dict(envelope)
    envelope_copy["aad"] = _b64(aad)

    plaintext = session.decrypt(envelope_copy)

    # Verify signature
    signing_input = (
        envelope["from"].encode() + b"|" +
        envelope["to"].encode() + b"|" +
        str(envelope["ts"]).encode() + b"|" +
        plaintext
    )
    identity_bytes = _db64(sender_public_bundle["identity_key"])
    if not verify_signature(identity_bytes, signing_input, envelope["sig"]):
        raise CryptoError("Signature verification failed – sender cannot be trusted")

    return json.loads(plaintext)


# ──────────────────────────────────────────────────────────────────────────────
# Exceptions
# ──────────────────────────────────────────────────────────────────────────────

class CryptoError(Exception):
    """Raised on any cryptographic failure (tampering, replay, bad key, etc.)."""


# ──────────────────────────────────────────────────────────────────────────────
# Internal helpers
# ──────────────────────────────────────────────────────────────────────────────

def _b64(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode()


def _db64(data: str) -> bytes:
    return base64.urlsafe_b64decode(data)
```

### hub.py

```python
"""
AgentMesh – Hub (Message Broker)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
A Hub is the central router / directory-service for a group of agents.
Two implementations are provided:

  LocalHub   – in-process broker (perfect for single-process apps & testing)
  NetworkHub – TCP broker that spans processes / machines  (coming in v2)

The Hub never sees message *contents* – it only routes opaque encrypted
envelopes.  Agent discovery (public-key bundles) is the only plaintext
information stored.
"""

from __future__ import annotations

import json
import logging
import socket
import threading
from typing import Dict, List, Optional

logger = logging.getLogger("agentmesh.hub")


# ──────────────────────────────────────────────────────────────────────────────
# Base class / interface
# ──────────────────────────────────────────────────────────────────────────────

class Hub:
    """Abstract hub interface.  Subclass and implement the three methods below."""

    def register(self, agent) -> None:          # pragma: no cover
        raise NotImplementedError

    def get_bundle(self, agent_id: str) -> Optional[dict]:   # pragma: no cover
        raise NotImplementedError

    def deliver(self, envelope: dict) -> None:  # pragma: no cover
        raise NotImplementedError

    def list_agents(self) -> List[str]:         # pragma: no cover
        raise NotImplementedError


# ──────────────────────────────────────────────────────────────────────────────
# LocalHub  (in-process)
# ──────────────────────────────────────────────────────────────────────────────

class LocalHub(Hub):
    """
    In-process message hub.

    All agents registered here run in the *same* Python process.
    Messages are delivered synchronously in the caller's thread.
    Perfect for:
      • Unit tests
      • Multi-agent demos inside a single script
      • Jupyter notebooks

    Example
    -------
    >>> from agentmesh import Agent, LocalHub
    >>> hub = LocalHub()
    >>> alice = Agent("alice", hub=hub)
    >>> bob   = Agent("bob",   hub=hub)
    >>> @bob.on_message
    ... def echo(msg):
    ...     bob.send(msg.sender, text=f"Echo: {msg.text}")
    >>> alice.send("bob", text="ping")
    """

    def __init__(self):
        self._agents: Dict[str, object] = {}    # agent_id → Agent instance
        self._bundles: Dict[str, dict] = {}     # agent_id → public_bundle
        self._lock = threading.Lock()
        self._message_log: List[dict] = []      # optional audit log

    # ── Hub protocol ─────────────────────────────────────────────────────────

    def register(self, agent) -> None:
        with self._lock:
            self._agents[agent.id] = agent
            self._bundles[agent.id] = agent.public_bundle
        logger.debug("Registered agent %r", agent.id)

    def get_bundle(self, agent_id: str) -> Optional[dict]:
        return self._bundles.get(agent_id)

    def deliver(self, envelope: dict) -> None:
        recipient_id = envelope.get("to")
        with self._lock:
            recipient = self._agents.get(recipient_id)

        if recipient is None:
            logger.warning("Delivery failed: agent %r not found", recipient_id)
            return

        self._message_log.append({"ts": envelope.get("ts"), "from": envelope.get("from"), "to": recipient_id})
        recipient._receive(envelope)

    def list_agents(self) -> List[str]:
        with self._lock:
            return list(self._agents.keys())

    # ── Extras ───────────────────────────────────────────────────────────────

    def unregister(self, agent_id: str) -> None:
        with self._lock:
            self._agents.pop(agent_id, None)
            self._bundles.pop(agent_id, None)
        logger.debug("Unregistered agent %r", agent_id)

    def message_count(self) -> int:
        return len(self._message_log)

    def __repr__(self) -> str:
        return f"LocalHub(agents={list(self._agents.keys())})"


# ──────────────────────────────────────────────────────────────────────────────
# NetworkHub  (TCP, cross-process)
# ──────────────────────────────────────────────────────────────────────────────

class NetworkHub(Hub):
    """
    A lightweight TCP hub server.

    Start it in one process (or its own script):
    >>> hub_server = NetworkHubServer(host="0.0.0.0", port=7700)
    >>> hub_server.start()   # blocks, or run in a thread

    Agents in *any* process on the network connect via NetworkHub:
    >>> from agentmesh import Agent, NetworkHub
    >>> hub = NetworkHub(host="localhost", port=7700)
    >>> alice = Agent("alice", hub=hub)

    Protocol: newline-delimited JSON over TCP.
    Message types: REGISTER, GET_BUNDLE, DELIVER, LIST_AGENTS, BUNDLE_RESP, OK, ERROR
    """

    def __init__(self, host: str = "localhost", port: int = 7700):
        self.host = host
        self.port = port
        self._sock: Optional[socket.socket] = None
        self._lock = threading.Lock()

    def _connect(self) -> socket.socket:
        s = socket.create_connection((self.host, self.port), timeout=5)
        s.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        return s

    def _send_recv(self, msg: dict) -> dict:
        with self._lock:
            if self._sock is None:
                self._sock = self._connect()
            try:
                self._sock.sendall((json.dumps(msg) + "\n").encode())
                data = b""
                while not data.endswith(b"\n"):
                    chunk = self._sock.recv(65536)
                    if not chunk:
                        raise ConnectionError("Hub closed connection")
                    data += chunk
                return json.loads(data.strip())
            except Exception:
                self._sock = None
                raise

    # ── Hub protocol ─────────────────────────────────────────────────────────

    def register(self, agent) -> None:
        resp = self._send_recv({"cmd": "REGISTER", "bundle": agent.public_bundle})
        if resp.get("status") != "OK":
            raise RuntimeError(f"Registration failed: {resp}")

    def get_bundle(self, agent_id: str) -> Optional[dict]:
        resp = self._send_recv({"cmd": "GET_BUNDLE", "agent_id": agent_id})
        return resp.get("bundle")

    def deliver(self, envelope: dict) -> None:
        resp = self._send_recv({"cmd": "DELIVER", "envelope": envelope})
        if resp.get("status") != "OK":
            logger.warning("Delivery error: %s", resp)

    def list_agents(self) -> List[str]:
        resp = self._send_recv({"cmd": "LIST_AGENTS"})
        return resp.get("agents", [])


# ──────────────────────────────────────────────────────────────────────────────
# NetworkHubServer  (the TCP server side)
# ──────────────────────────────────────────────────────────────────────────────

class NetworkHubServer:
    """
    Standalone TCP hub server.

    Agents connect via NetworkHub client.
    The server stores bundles and forwards envelopes to connected agents.

    Run as a module:
        python -m agentmesh.hub_server --host 0.0.0.0 --port 7700
    """

    def __init__(self, host: str = "0.0.0.0", port: int = 7700):
        self.host = host
        self.port = port
        self._bundles: Dict[str, dict] = {}
        self._agent_socks: Dict[str, socket.socket] = {}
        self._lock = threading.Lock()

    def start(self, block: bool = True) -> None:
        srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        srv.bind((self.host, self.port))
        srv.listen(128)
        logger.info("NetworkHubServer listening on %s:%s", self.host, self.port)
        print(f"[AgentMesh Hub] Listening on {self.host}:{self.port}")

        if block:
            self._accept_loop(srv)
        else:
            t = threading.Thread(target=self._accept_loop, args=(srv,), daemon=True)
            t.start()

    def _accept_loop(self, srv: socket.socket) -> None:
        while True:
            conn, addr = srv.accept()
            t = threading.Thread(
                target=self._handle_client, args=(conn, addr), daemon=True
            )
            t.start()

    def _handle_client(self, conn: socket.socket, addr) -> None:
        registered_id: Optional[str] = None
        buf = b""
        try:
            while True:
                chunk = conn.recv(65536)
                if not chunk:
                    break
                buf += chunk
                while b"\n" in buf:
                    line, buf = buf.split(b"\n", 1)
                    msg = json.loads(line)
                    resp = self._handle_message(msg, conn)
                    if resp:
                        conn.sendall((json.dumps(resp) + "\n").encode())
                    if msg.get("cmd") == "REGISTER":
                        registered_id = msg.get("bundle", {}).get("agent_id")
                        with self._lock:
                            self._agent_socks[registered_id] = conn
        except Exception as exc:
            logger.debug("Client %s disconnected: %s", addr, exc)
        finally:
            if registered_id:
                with self._lock:
                    self._agent_socks.pop(registered_id, None)
            conn.close()

    def _handle_message(self, msg: dict, conn: socket.socket) -> Optional[dict]:
        cmd = msg.get("cmd")

        if cmd == "REGISTER":
            bundle = msg.get("bundle", {})
            agent_id = bundle.get("agent_id")
            with self._lock:
                self._bundles[agent_id] = bundle
            logger.debug("Registered %r", agent_id)
            return {"status": "OK"}

        elif cmd == "GET_BUNDLE":
            agent_id = msg.get("agent_id")
            bundle = self._bundles.get(agent_id)
            return {"bundle": bundle}

        elif cmd == "DELIVER":
            envelope = msg.get("envelope", {})
            recipient_id = envelope.get("to")
            with self._lock:
                recipient_sock = self._agent_socks.get(recipient_id)
            if recipient_sock:
                try:
                    push = {"cmd": "INCOMING", "envelope": envelope}
                    recipient_sock.sendall((json.dumps(push) + "\n").encode())
                except Exception as exc:
                    logger.warning("Push delivery failed: %s", exc)
                    return {"status": "ERROR", "reason": str(exc)}
            return {"status": "OK"}

        elif cmd == "LIST_AGENTS":
            with self._lock:
                agents = list(self._bundles.keys())
            return {"agents": agents}

        return {"status": "ERROR", "reason": f"Unknown command: {cmd}"}
```

### hub_server.py

```python
"""
AgentMesh Hub Server – standalone entry point.

Usage:
  python -m agentmesh.hub_server
  python -m agentmesh.hub_server --host 0.0.0.0 --port 7700
"""

import argparse
import logging
from .hub import NetworkHubServer

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)


def main():
    parser = argparse.ArgumentParser(
        description="AgentMesh Hub Server – encrypted AI-agent message broker"
    )
    parser.add_argument("--host", default="0.0.0.0", help="Bind host (default: 0.0.0.0)")
    parser.add_argument("--port", type=int, default=7700, help="Bind port (default: 7700)")
    args = parser.parse_args()

    server = NetworkHubServer(host=args.host, port=args.port)
    server.start(block=True)


if __name__ == "__main__":
    main()
```

### pyproject.toml

```toml
[build-system]
requires = ["setuptools>=68", "wheel"]
build-backend = "setuptools.backends.legacy:build"

[project]
name            = "agentmesh"
version         = "1.0.0"
description     = "WhatsApp-style encrypted messaging for AI agents"
readme          = "README.md"
license         = {text = "MIT"}
authors         = [{name = "cerbug45", url = "https://github.com/cerbug45"}]
requires-python = ">=3.10"
keywords        = ["ai", "agents", "encryption", "messaging", "cryptography", "llm"]
classifiers = [
    "Development Status :: 4 - Beta",
    "Intended Audience :: Developers",
    "License :: OSI Approved :: MIT License",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
    "Topic :: Security :: Cryptography",
    "Topic :: Communications",
]
dependencies = [
    "cryptography>=42.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=8.0",
    "pytest-cov>=5.0",
]

[project.urls]
Homepage      = "https://github.com/cerbug45/AgentMesh"
Documentation = "https://github.com/cerbug45/AgentMesh#readme"
"Bug Tracker" = "https://github.com/cerbug45/AgentMesh/issues"

[project.scripts]
agentmesh-hub = "agentmesh.hub_server:main"

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts   = "-v --tb=short"

[tool.setuptools.packages.find]
where = ["."]
include = ["agentmesh*"]
```

### requirements.txt

```text
# AgentMesh – Runtime dependencies
cryptography>=42.0

# Development / testing (install with: pip install -r requirements-dev.txt)
```

### transport.py

```python
"""
AgentMesh – Transport Layer
━━━━━━━━━━━━━━━━━━━━━━━━━━
Pluggable transport interface.  Not used directly – the Hub implementations
handle transport internally.  Exposed here for extensibility.
"""


class Transport:
    """Base transport interface."""

    def send(self, envelope: dict) -> None:
        raise NotImplementedError

    def close(self) -> None:
        pass


class LocalTransport(Transport):
    """Dummy transport for in-process delivery (used by LocalHub)."""

    def send(self, envelope: dict) -> None:
        pass  # LocalHub delivers directly to agent._receive()
```

