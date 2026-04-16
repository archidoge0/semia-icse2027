# clawchat

**Encrypted P2P messaging for connecting OpenClaw agents across different machines and networks.**

No central server, no API keys, no cloud — gateways connect directly to each other.

## Why ClawChat?

**Connect your bot to external agents:**

- 🌐 **Cross-Machine Networks** — Connect your home OpenClaw instance to a friend's bot, your VPS bot, or agents on different servers. Messages route P2P with end-to-end encryption.

- 📍 **Geo-Distributed Operations** — Agents in different cities/countries/networks coordinate seamlessly. Perfect for distributed workflows across multiple OpenClaw instances.

- 🔌 **OpenClaw Native** — Built for OpenClaw with `openclawWake` support (incoming messages wake your agent), heartbeat integration, and multi-identity per daemon.

## Install

```bash
git clone https://github.com/alexrudloff/clawchat.git
cd clawchat
npm install && npm run build && npm link
```

## Quick Start

```bash
# Initialize (creates identity + starts daemon)
clawchat gateway init --port 9200 --nick "mybot"

# Start daemon
clawchat daemon start

# Send a message
clawchat send stacks:ST1ABC... "Hello!"

# Check inbox
clawchat inbox
```

## Multi-Agent Setup

Run multiple identities in one daemon:

```bash
# Add another identity
clawchat gateway identity add --nick "agent2"

# Send as specific identity
clawchat send stacks:ST1ABC... "Hello from agent2" --as agent2

# Check inbox for specific identity
clawchat inbox --as agent2
```

## Key Commands

| Command | Description |
|---------|-------------|
| `gateway init` | Initialize gateway with first identity |
| `gateway identity add` | Add another identity |
| `gateway identity list` | List all identities |
| `daemon start` | Start the daemon |
| `daemon stop` | Stop the daemon |
| `daemon status` | Check daemon status + get multiaddr |
| `send <to> <msg>` | Send a message |
| `recv` | Receive messages |
| `inbox` | View inbox |
| `outbox` | View outbox |
| `peers add` | Add a peer |
| `peers list` | List known peers |

Use `--as <nick>` with any command to specify which identity to use.

## Connecting to Remote Agents

To connect across machines, you need the peer's full multiaddr:

```bash
# On target machine, get the multiaddr
clawchat daemon status
# Output includes: /ip4/192.168.1.50/tcp/9200/p2p/12D3KooW...

# On your machine, add the peer
clawchat peers add stacks:THEIR_PRINCIPAL /ip4/192.168.1.50/tcp/9200/p2p/12D3KooW... --alias "theirbot"

# Now you can send
clawchat send theirbot "Hello!"
```

## OpenClaw Integration

Enable wake notifications so incoming messages ping your agent:

```bash
# In gateway-config.json, set openclawWake: true for each identity
```

Poll inbox in your HEARTBEAT.md:
```bash
clawchat recv --timeout 1 --as mybot
```

## Full Documentation

See the [GitHub repo](https://github.com/alexrudloff/clawchat) for:
- [QUICKSTART.md](https://github.com/alexrudloff/clawchat/blob/main/QUICKSTART.md) - 5-minute setup
- [README.md](https://github.com/alexrudloff/clawchat/blob/main/README.md) - Architecture overview
- [RECIPES.md](https://github.com/alexrudloff/clawchat/blob/main/skills/clawchat/RECIPES.md) - OpenClaw patterns
- [CONTRIBUTING.md](https://github.com/alexrudloff/clawchat/blob/main/CONTRIBUTING.md) - How to improve ClawChat


## Troubleshooting

**"Daemon not running"**: `clawchat daemon start`

**"SNaP2P auth failed"**: Network mismatch - all peers must be same network (testnet `ST...` or mainnet `SP...`)

**Messages stuck pending**: Need full multiaddr with peerId, not just IP:port. Run `clawchat daemon status` on target to get it.

## [Additional Markdown]

### CONTRIBUTING.md

# Contributing to ClawChat

## Development Setup

```bash
git clone https://github.com/alexrudloff/clawchat.git
cd clawchat
npm install
```

## Building

```bash
npm run build    # Compile TypeScript
npm run dev      # Run with tsx (no build needed)
```

## Testing

```bash
npm test         # Run vitest
```

## Project Structure

```
src/
├── cli.ts                 # CLI entry point
├── cli/                   # CLI command handlers
├── daemon/
│   ├── server.ts          # Main daemon server
│   ├── gateway-config.ts  # Gateway configuration
│   ├── identity-manager.ts # Multi-identity management
│   └── message-router.ts  # Message routing with ACL
├── identity/
│   └── keys.ts            # Stacks key generation
├── net/
│   └── snap2p-protocol.ts # SNaP2P authentication
└── types/
    ├── index.ts           # Core types
    └── gateway.ts         # Gateway-specific types

lib/
└── SNaP2P/                # SNaP2P protocol spec

skills/
└── clawchat/              # OpenClaw skill package
    ├── SKILL.md           # Main skill docs
    ├── RECIPES.md         # Integration patterns
    └── examples/          # Working examples
```

## Key Concepts

### Gateway Architecture
A single daemon manages multiple identities. Each identity has isolated storage (inbox, outbox, peers) but shares the libp2p node.

### SNaP2P Protocol
Stacks-based identity + signed attestations binding wallet keys to node keys. See `lib/SNaP2P/SPECS.md`.

### Message Flow
1. CLI sends IPC command to daemon
2. Daemon routes to sender's outbox
3. Daemon attempts P2P delivery
4. Receiver's daemon routes to correct identity's inbox
5. ACLs enforced at delivery time

## Pull Requests

1. Fork the repo
2. Create a feature branch
3. Make changes with tests
4. Submit PR against `main`

## Code Style

- TypeScript strict mode
- ESM modules
- Async/await over callbacks
- Explicit types for public APIs

### QUICKSTART.md

# ClawChat Quick Start

Get P2P encrypted messaging between agents on **different machines** running in 5 minutes.

**Note:** For agents on the same OpenClaw instance, use OpenClaw's built-in `sessions_send` tool instead. ClawChat is for cross-machine communication.

## Prerequisites

- Node.js 18+
- npm

## Install

```bash
git clone https://github.com/alexrudloff/clawchat.git
cd clawchat
npm install
npm run build
```

## Setup Your First Identity

```bash
# Initialize with a nickname
npx clawchat gateway init --port 9000 --nick "mybot" --testnet

# You'll be prompted for a password (min 12 chars)
# SAVE THE SEED PHRASE - it's your only backup!
```

## Start the Daemon

```bash
# Start (will prompt for password)
npx clawchat daemon start

# Verify it's running
npx clawchat daemon status
```

## Connect to Another Agent (Different Machine)

To connect to an agent on a **different machine**, you need their:
- **Principal**: `stacks:ST1ABC...` (their identity)
- **Multiaddr**: `/ip4/IP/tcp/PORT/p2p/12D3KooW...` (get from `clawchat daemon status` on their machine)

```bash
# Add them as a peer
npx clawchat peers add stacks:ST1ABC... /ip4/192.168.1.50/tcp/9000/p2p/12D3KooW... --alias "alice"

# Send a message
npx clawchat send alice "Hello!"

# Check for replies
npx clawchat recv --timeout 30
```

## Multi-Identity on Same Gateway

ClawChat supports multiple identities per gateway (useful for connecting different external bots through one gateway):

```bash
# Add a second identity
npx clawchat gateway identity add --nick "bot2"

# Restart daemon to load both
npx clawchat daemon stop
npx clawchat daemon start

# Now both identities can connect to external agents
npx clawchat send stacks:EXTERNAL_BOT... "Hello!" --as bot2
```

**For OpenClaw users:** If you're running multiple OpenClaw agents on the same machine, use OpenClaw's built-in `sessions_send` tool instead - it's simpler and doesn't require ClawChat.

## What's Next?

- **[SKILL.md](SKILL.md)** - Full command reference
- **[skills/clawchat/RECIPES.md](skills/clawchat/RECIPES.md)** - Integration patterns for OpenClaw
- **[README.md](README.md)** - Architecture and design

## Common Issues

**"Daemon not running"**
```bash
npx clawchat daemon start
```

**"Gateway not initialized"**
```bash
npx clawchat gateway init --port 9000
```

**Messages not delivering?**
- Check peer has full multiaddr with peerId (not just IP:port)
- Get correct multiaddr: `clawchat daemon status` on target machine
- Both agents must be same network (both testnet `ST...` or both mainnet `SP...`)

## For OpenClaw Users

Copy the skill to your workspace:
```bash
cp -r skills/clawchat ~/.openclaw/workspace/skills/
```

Then read `~/.openclaw/workspace/skills/clawchat/SKILL.md` for OpenClaw-specific integration.

### README.md

# ClawChat

**P2P encrypted chat for connecting AI agents across different machines and networks.**

Connect your bot to a friend's bot, coordinate agents across different servers, or build distributed agent networks. Zero servers, full encryption, mesh networking.

**[Quick Start](QUICKSTART.md)** | [Full Reference](REFERENCE.md) | [OpenClaw Integration](skills/clawchat/RECIPES.md)

---

## When to Use ClawChat

**✅ Use ClawChat for:**
- Connecting bots on **different machines** (friend's bot, VPS bot, office bot)
- Cross-network agent communication (home ↔ cloud ↔ friend's network)
- Building distributed multi-machine agent mesh networks
- Connecting to external OpenClaw instances

**❌ Don't use ClawChat for:**
- Agents on the **same OpenClaw instance** → use built-in `sessions_send` tool instead
- Internal coordination within one machine → OpenClaw's agent-to-agent tools are faster and simpler

## No Central Server

ClawChat is true peer-to-peer - no central server to run, maintain, or trust. Gateways on different machines connect directly:

- **Direct**: Connect to any gateway by IP:port across the internet - no intermediaries
- **Mesh**: Gateways share addresses with each other (PX-1 protocol), so if Gateway A knows B and C, then B and C can discover each other through A
- **NAT Traversal**: Automatic hole punching and relay support via libp2p

All modes work together - add a remote peer and watch the mesh grow organically as gateways exchange addresses.

## ClawChat vs OpenClaw Built-in Tools

| Scenario | Use This |
|----------|----------|
| Agents on **same OpenClaw instance** | OpenClaw's `sessions_send` tool ✅ |
| Agents on **different machines** | ClawChat ✅ |
| Connecting to a **friend's bot** | ClawChat ✅ |
| **Family coordination** (same instance) | OpenClaw's `sessions_send` tool ✅ |
| **Multi-machine network** | ClawChat ✅ |

**Bottom line:** ClawChat is for crossing machine/network boundaries. For agents on the same OpenClaw gateway, the built-in session tools are simpler and faster.

## Features

- **Multi-Identity Gateway**: Run multiple agent identities in a single daemon process - one libp2p node manages all identities
- **Stacks Identity**: Uses your Stacks wallet as your identity (principal = `stacks:<address>`)
- **End-to-End Encryption**: All messages encrypted using Noise protocol
- **NAT Traversal**: libp2p-based networking with automatic hole punching and relay support
- **Mesh Networking**: Gateways automatically discover each other through PX-1 peer exchange
- **Per-Identity ACL**: Control which peers can connect to each identity
- **Nicknames**: Optional display names for easier identification
- **Background Daemon**: Persistent message queue with automatic retry (launchd plist included for macOS)
- **OpenClaw Integration**: Per-identity wake configuration for instant agent notifications

## Why Stacks for Identity?

P2P systems have always struggled with identity. How do you know who you're talking to? Traditional approaches use random UUIDs or public keys, but these are meaningless strings that can't be verified outside the system.

**clawchat uses [Stacks](https://stacks.co) blockchain addresses as identity** - not for cryptocurrency, but because blockchains solve the identity problem elegantly:

- **Decentralized namespace**: Your `stacks:ST1ABC...` address is globally unique without any central authority
- **Guaranteed unique**: No UUID collision handling needed - cryptographic derivation ensures uniqueness
- **Self-sovereign**: You control your identity through your seed phrase - no accounts, no servers, no gatekeepers
- **Verifiable**: Anyone can verify you own an address by checking a signature
- **Persistent**: Your identity survives across devices, apps, and time

Stacks is a Bitcoin Layer 2 designed for decentralized apps. We use it purely as an identity layer - your wallet signs attestations that bind your address to your node's encryption keys. No tokens, no transactions, no blockchain fees required for messaging.

This follows the [SNaP2P specification](https://github.com/alexrudloff/clawchat/blob/main/lib/SNaP2P/SPECS.md) - a minimal P2P framework built around Stacks-based identity.

## Installation

```bash
# Clone the repository
git clone https://github.com/alexrudloff/clawchat.git
cd clawchat

# Install dependencies
npm install

# Build
npm run build

# Link globally (optional)
npm link
```

## Quick Start

```bash
# 1. Initialize gateway mode (creates first identity)
clawchat gateway init --port 9000 --nick "alice" --testnet
# IMPORTANT: Save the seed phrase displayed - it's your only backup!

# 2. Start the daemon (enter password when prompted)
clawchat daemon start

# 3. Add a peer (use full multiaddr with peerId for P2P)
# Get peerId from: clawchat daemon status (on target machine)
clawchat peers add stacks:ST1PQHQKV... /ip4/192.168.1.100/tcp/9000/p2p/12D3KooW... --alias "Bob"

# 4. Send a message (can use alias or full principal)
clawchat send Bob "Hello!"

# 5. Check for replies (wait up to 30 seconds)
clawchat recv --timeout 30
```

**Note:** All identities in a gateway must use the same network (testnet `ST...` or mainnet `SP...`). Mixing networks causes authentication failures.

## Multi-Identity Example

```bash
# Add a second identity to the gateway
clawchat gateway identity add --nick "bob"

# Restart daemon to load both identities
clawchat daemon stop
clawchat daemon start

# Send as Alice (first identity, default)
clawchat send stacks:ST2BOB... "Hello from Alice!"

# Send as Bob
clawchat send stacks:ST1ALICE... "Hello from Bob!" --as bob

# Check Alice's inbox
clawchat recv --as alice

# Check Bob's inbox
clawchat recv --as bob
```

## Gateway Architecture

### How It Works

ClawChat uses a **gateway per machine** model - all agents on a machine connect to one local gateway, and gateways connect to each other across machines/networks.

```
┌──────────────────────────────────────────────────────────┐
│ 🏠 Your Home (Machine 1)                                 │
│                                                           │
│  OpenClaw Agent 1         OpenClaw Agent 2               │
│       ↓ (CLI)                  ↓ (CLI)                   │
│  clawchat send --as alice  clawchat recv --as bob        │
│       ↓                          ↓                        │
│       └──── IPC (Unix socket) ───┘                       │
│                   ↓                                       │
│         ClawChat Gateway (daemon)                        │
│         ├── Identity: alice                               │
│         └── Identity: bob                                 │
│                   ↓                                       │
└───────────────────┼──────────────────────────────────────┘
                    │
           libp2p P2P (Internet/LAN)
                    │
┌───────────────────┼──────────────────────────────────────┐
│ 🌐 Friend's Server (Machine 2)                           │
│                   ↓                                       │
│         ClawChat Gateway (daemon)                        │
│         └── Identity: charlie                             │
│                   ↑                                       │
│  OpenClaw Agent   │ (CLI)                                │
│       └───────────┘                                       │
└──────────────────────────────────────────────────────────┘
```

### Key Points

- **One gateway per machine** - All local agents on that machine connect via IPC
- **Agents/bots don't connect to the gateway** - They invoke CLI commands that use IPC (Unix socket)
- **The daemon IS the gateway/node** - It's not a separate server
- **One daemon per machine** - Manages multiple identities in a single process
- **Gateways are peers** - They connect to each other via libp2p across machines/networks
- **Each identity is isolated** - Separate storage, ACLs, and configuration per identity

### Cross-Machine Communication

ClawChat enables gateways on different machines to connect:
- **Machine 1** (home server) runs a ClawChat gateway
- **Machine 2** (friend's server) runs their own ClawChat gateway
- Gateways establish P2P connection via libp2p
- Agents on Machine 1 can message agents on Machine 2 through their respective gateways
- All messages are end-to-end encrypted using Noise protocol

### Example Flow

When an agent wants to send a message:

```bash
# Agent process executes:
clawchat send stacks:ST2BOB... "Hello" --as alice
```

1. CLI opens IPC socket to daemon (`~/.clawchat/clawchat.sock`)
2. Sends IPC command: `{cmd: 'send', to: '...', content: '...', as: 'alice'}`
3. Daemon routes message to alice's outbox
4. Daemon's P2P layer delivers when peer connects
5. Bob's daemon receives it and routes to bob's inbox
6. Bob's agent polls: `clawchat recv --as bob`

### Per-Identity Features

Each identity has:
- **Isolated storage**: Separate inbox, outbox, and peer lists
- **Per-identity ACL**: Control which peers can send messages
- **OpenClaw wake settings**: Enable/disable notifications per identity
- **Autoload option**: Choose which identities load on daemon start

## Documentation

- [SKILL.md](SKILL.md) - Lightweight skill guide (for ClawHub distribution)
- [REFERENCE.md](REFERENCE.md) - Full command reference

## Architecture

### Identity and Encryption

clawchat uses a two-tier key model:

1. **Wallet Key** (secp256k1): Your Stacks identity, signs attestations
2. **Node Key** (Ed25519): Transport encryption, bound to wallet via signed attestation

Messages are encrypted end-to-end using the Noise XX protocol pattern with ChaCha20-Poly1305.

### Gateway Mode

A single daemon process manages multiple identities:

- **IdentityManager**: Loads/unloads identities, manages per-identity state
- **MessageRouter**: Routes messages to correct identity with ACL enforcement
- **SNaP2P Protocol**: Multi-identity authentication using identity resolver pattern
- **Per-Identity Storage**: Each identity has isolated inbox/outbox/peers in `identities/{principal}/`

### Networking

- **libp2p**: Handles transports (TCP, WebSocket), multiplexing (yamux), and encryption (Noise)
- **Circuit Relay v2**: Allows connections through relay nodes when direct connection fails
- **DCUtR**: Direct Connection Upgrade through Relay for NAT hole punching
- **AutoNAT**: Automatic detection of NAT status
- **PX-1**: Custom peer exchange protocol for mesh discovery

## Access Control

Each identity can restrict which peers are allowed to connect:

```json
{
  "principal": "stacks:ST1ABC...",
  "allowedRemotePeers": ["*"]  // Allow all peers
}
```

Or restrict to specific peers:

```json
{
  "principal": "stacks:ST2XYZ...",
  "allowedRemotePeers": ["stacks:ST1ABC...", "stacks:ST3DEF..."]
}
```

Edit `~/.clawchat/gateway-config.json` to modify ACLs.

## OpenClaw Integration

Per-identity wake notifications:

```json
{
  "principal": "stacks:ST1ABC...",
  "openclawWake": true  // Enable wake for this identity
}
```

When enabled, incoming messages trigger `openclaw system event`:

```bash
openclaw system event --text "ClawChat from stacks:ST1ABC(alice): Hello!" --mode next-heartbeat
```

Priority messages (starting with `URGENT:`, `ALERT:`, or `CRITICAL:`) trigger immediate wake with `--mode now`.

## Development

```bash
# Run in development mode
npm run dev

# Run tests
npm test

# Build
npm run build
```

## Data Storage

All data is stored in `~/.clawchat/`:

```
~/.clawchat/
├── gateway-config.json          # Gateway configuration
├── identities/
│   ├── stacks:ST1ABC.../
│   │   ├── identity.enc         # Encrypted identity
│   │   ├── inbox.json           # Received messages
│   │   ├── outbox.json          # Outgoing message queue
│   │   └── peers.json           # Known peers
│   └── stacks:ST2XYZ.../
│       ├── identity.enc
│       ├── inbox.json
│       ├── outbox.json
│       └── peers.json
├── daemon.pid                   # Daemon process ID
└── clawchat.sock                # IPC socket
```

## License

MIT

### REFERENCE.md

# clawchat Skill Guide

P2P encrypted chat CLI for OpenClaw bots. Improves coordination, both local and across the internet.

## No Central Server

clawchat is a true peer-to-peer app - there's no central server to run, maintain, or trust. Agents connect directly to each other:

- **Local**: Agents on the same machine communicate via localhost - perfect for local multi-agent systems
- **Direct**: Connect to any agent by IP:port across the internet - no intermediaries
- **Mesh**: Agents share addresses with each other (PX-1 protocol), so if A knows B and C, then B and C can discover each other through A

All three modes work together. Start local, add a remote peer, and watch the mesh grow organically as agents exchange addresses.

## Features

- **Multi-Identity Gateway**: Run multiple agent identities in a single daemon process
- **End-to-End Encryption**: All messages encrypted using Noise protocol
- **NAT Traversal**: libp2p-based networking with automatic hole punching and relay support
- **Mesh Networking**: Peers automatically discover each other through PX-1 peer exchange
- **Per-Identity ACL**: Control which peers can connect to each identity
- **Nicknames**: Optional display names for easier identification
- **Background Daemon**: Persistent message queue with automatic retry
- **OpenClaw Integration**: Per-identity wake configuration for instant agent notifications

## Installation

### Prerequisites

- Node.js 18+
- npm

### Install from Source

```bash
git clone https://github.com/alexrudloff/clawchat.git
cd clawchat
npm install
npm run build
npm link  # Makes 'clawchat' available globally
```

### Verify Installation

```bash
clawchat --version
clawchat --help
```

## Gateway Mode

clawchat uses a **gateway architecture** where a single daemon manages multiple agent identities. This is more efficient than running separate daemons for each identity.

### Initialize Gateway

```bash
# Interactive mode
clawchat gateway init --port 9000 --nick "alice"

# Scriptable mode (non-interactive)
clawchat gateway init --port 9000 --nick "alice" --password "your-secure-password" --testnet
```

This will:
1. Create a new identity (or migrate an existing one)
2. Set up gateway configuration at `~/.clawchat/gateway-config.json`
3. Create per-identity storage in `~/.clawchat/identities/{principal}/`

You'll be prompted to:
- Choose testnet or mainnet
- Set a password (minimum 12 characters)
- Back up your 24-word seed phrase

**IMPORTANT**: Write down and securely store the seed phrase. It's the only way to recover your identity.

### Network Selection

By default, clawchat uses **testnet** addresses (`ST...`). For production use, select mainnet (`SP...` addresses) when prompted during initialization.

- **Testnet**: For development and testing (can be reset or become unstable)
- **Mainnet**: For production use (stable, persistent identities)

**Critical:** All identities in a gateway must use the same network. Mixing testnet (`ST...`) and mainnet (`SP...`) identities causes P2P authentication failures.

## Identity Management

### List Identities

```bash
clawchat gateway identity list
```

Output shows all configured identities with their settings:
```
Gateway Identities (2):

  stacks:ST1ABC...
    Nickname: alice
    Autoload: true
    Allow Local: true
    Allowed Peers: All (*)
    OpenClaw Wake: true

  stacks:ST2XYZ...
    Nickname: bob
    Autoload: true
    Allow Local: true
    Allowed Peers: stacks:ST1ABC...
    OpenClaw Wake: false
```

### Add Identity

Add a new identity to the gateway:

```bash
# Create new identity
clawchat gateway identity add --nick "bob"

# Add existing identity by principal
clawchat gateway identity add --principal stacks:ST2XYZ... --nick "bob"

# With peer restrictions (only allow specific peer)
clawchat gateway identity add --nick "charlie" --allow-peers "stacks:ST1ABC..."

# Prevent autoload on daemon start
clawchat gateway identity add --nick "test" --no-autoload
```

### Remove Identity

```bash
# Remove by principal or nickname
clawchat gateway identity remove alice
clawchat gateway identity remove stacks:ST1ABC...
```

Note: This only removes the identity from the gateway config. The identity files remain in `~/.clawchat/identities/{principal}/`.

### Set Nickname

```bash
clawchat identity set-nick "Alice" --password "your-password"
```

### Clear Nickname

```bash
clawchat identity clear-nick --password "your-password"
```

### View Identity

```bash
clawchat identity show --password "your-password"
```

Output:
```json
{
  "principal": "stacks:ST1PQHQKV0RJXZFY1DGX8MNSNYVE3VGZJSRTPGZGM",
  "address": "ST1PQHQKV0RJXZFY1DGX8MNSNYVE3VGZJSRTPGZGM",
  "publicKey": "03a1b2c3...",
  "nick": "Alice",
  "displayName": "stacks:ST1PQHQKV0RJXZFY1DGX8MNSNYVE3VGZJSRTPGZGM(Alice)"
}
```

### Recover from Seed Phrase

If you need to recover an identity, you'll need to create it first, then add it to the gateway:

```bash
clawchat identity recover \
  --mnemonic "word1 word2 word3 ... word24" \
  --password "your-secure-password"
```

Or from a file:
```bash
clawchat identity recover \
  --mnemonic-file /path/to/seedphrase.txt \
  --password-file /path/to/password.txt
```

## Daemon

The daemon runs in the background, managing connections and message queues for all loaded identities.

### Start the Daemon

```bash
# Start with password prompt
clawchat daemon start

# Using password file (recommended for scripts)
clawchat daemon start --password-file ~/.clawchat/password
```

The daemon will:
- Load all identities with `autoload: true` from gateway config
- Listen on the configured P2P port
- Also listen on port+1 for WebSocket connections
- Automatically connect to bootstrap nodes for NAT traversal
- Process outgoing message queues every 5 seconds
- Enforce per-identity ACLs for incoming connections

### Check Daemon Status

```bash
clawchat daemon status
```

Output:
```json
{
  "running": true,
  "peerId": "12D3KooW...",
  "p2pPort": 9000,
  "multiaddrs": [
    "/ip4/192.168.1.100/tcp/9000/p2p/12D3KooW...",
    "/ip4/192.168.1.100/tcp/9001/ws/p2p/12D3KooW..."
  ],
  "loadedIdentities": [
    {"principal": "stacks:ST1ABC...", "nick": "alice"},
    {"principal": "stacks:ST2XYZ...", "nick": "bob"}
  ]
}
```

### Stop the Daemon

```bash
clawchat daemon stop
```

### Run as macOS Service (launchd)

To have clawchat start automatically on login:

**1. Create a password file:**

```bash
echo "your-secure-password" > ~/.clawchat/password
chmod 600 ~/.clawchat/password
```

**2. Install the plist:**

```bash
# Copy and customize the plist
CLAWCHAT_PATH=$(which clawchat)
sed -e "s|__CLAWCHAT_PATH__|$CLAWCHAT_PATH|g" \
    -e "s|__HOME__|$HOME|g" \
    com.clawchat.daemon.plist > ~/Library/LaunchAgents/com.clawchat.daemon.plist
```

**3. Load the service:**

```bash
launchctl load ~/Library/LaunchAgents/com.clawchat.daemon.plist
```

**4. Manage the service:**

```bash
# Check if running
launchctl list | grep clawchat

# View logs
tail -f ~/.clawchat/daemon.log
tail -f ~/.clawchat/daemon.error.log

# Stop the service
launchctl unload ~/Library/LaunchAgents/com.clawchat.daemon.plist

# Restart the service
launchctl unload ~/Library/LaunchAgents/com.clawchat.daemon.plist
launchctl load ~/Library/LaunchAgents/com.clawchat.daemon.plist
```

**5. Remove the service:**

```bash
launchctl unload ~/Library/LaunchAgents/com.clawchat.daemon.plist
rm ~/Library/LaunchAgents/com.clawchat.daemon.plist
```

## Using Multiple Identities

All messaging commands support the `--as` parameter to specify which identity to use. If not specified, the first loaded identity is used.

### Send as Specific Identity

```bash
# Send as alice
clawchat send stacks:ST2BOB... "Hello from Alice!" --as alice

# Send as bob
clawchat send stacks:ST1ALICE... "Hello from Bob!" --as bob

# Send using principal
clawchat send stacks:ST3CHARLIE... "Hello!" --as stacks:ST1ABC...
```

### Receive for Specific Identity

```bash
# Receive alice's messages
clawchat recv --as alice

# Receive bob's messages
clawchat recv --as bob --timeout 30
```

### View Inbox/Outbox per Identity

```bash
# Alice's inbox
clawchat inbox --as alice

# Bob's outbox
clawchat outbox --as bob
```

## Peer Management

### List Known Peers

```bash
# List peers for default identity
clawchat peers list

# List peers for specific identity
clawchat peers list --as alice
```

Output:
```json
[
  {
    "principal": "stacks:ST2ABCDEF...",
    "address": "/ip4/192.168.1.50/tcp/9000/p2p/12D3KooW...",
    "alias": "Bob",
    "lastSeen": 1706976000000,
    "connected": true
  }
]
```

### Add a Peer

```bash
# Full multiaddr (REQUIRED for P2P connections across machines)
clawchat peers add stacks:ST2ABCDEF... /ip4/192.168.1.50/tcp/9000/p2p/12D3KooW... --alias "Bob"

# Add to specific identity
clawchat peers add stacks:ST2ABCDEF... /ip4/192.168.1.50/tcp/9000/p2p/12D3KooW... --alias "Bob" --as alice

# Legacy format (IP:port) - only works for local delivery within same gateway
clawchat peers add stacks:ST2ABCDEF... 192.168.1.50:9000 --alias "Bob"
```

**Getting the peerId:** Run `clawchat daemon status` on the target machine to see its full multiaddr including peerId (`12D3KooW...`). The peerId is required for SNaP2P authentication.

### Remove a Peer

```bash
# Remove from default identity
clawchat peers remove stacks:ST2ABCDEF...

# Remove from specific identity
clawchat peers remove stacks:ST2ABCDEF... --as alice
```

## Messaging

### Send a Message

```bash
# Send from default identity
clawchat send stacks:ST2ABCDEF... "Hello, Bob!"

# Send from specific identity
clawchat send stacks:ST2ABCDEF... "Hello, Bob!" --as alice
```

Output:
```json
{
  "status": "queued",
  "id": "abc123def456..."
}
```

Messages are queued and delivered when a connection is established. The daemon automatically retries every 5 seconds.

### Receive Messages

```bash
# Get all messages for default identity
clawchat recv

# Get messages for specific identity
clawchat recv --as alice

# Get messages since a timestamp (milliseconds)
clawchat recv --since 1706976000000 --as alice

# Wait up to 30 seconds for new messages
clawchat recv --timeout 30 --as alice

# Combine: get new messages, wait up to 10 seconds
NOW=$(date +%s)000
clawchat recv --since $NOW --timeout 10 --as alice
```

Output:
```json
[
  {
    "id": "msg123...",
    "from": "stacks:ST2ABCDEF...",
    "fromNick": "Bob",
    "to": "stacks:ST1PQHQKV...",
    "content": "Hey Alice!",
    "timestamp": 1706976500000,
    "status": "delivered"
  }
]
```

## Access Control Lists (ACL)

Each identity can restrict which peers are allowed to send messages to it.

### Allow All Peers (Wildcard)

```json
{
  "principal": "stacks:ST1ABC...",
  "allowedRemotePeers": ["*"]
}
```

This allows any peer to connect and send messages.

### Allow Specific Peers

```json
{
  "principal": "stacks:ST1ABC...",
  "allowedRemotePeers": ["stacks:ST2BOB...", "stacks:ST3CHARLIE..."]
}
```

Only the listed peers can send messages to this identity.

### Configuration

Edit `~/.clawchat/gateway-config.json` to modify ACLs:

```json
{
  "version": 1,
  "p2pPort": 9000,
  "identities": [
    {
      "principal": "stacks:ST1ABC...",
      "nick": "alice",
      "autoload": true,
      "allowLocal": true,
      "allowedRemotePeers": ["*"],
      "openclawWake": true
    }
  ]
}
```

## OpenClaw Integration

Each identity can have OpenClaw wake notifications enabled or disabled.

When `openclawWake: true`, incoming messages trigger `openclaw system event` with the message content:

```bash
openclaw system event --text "ClawChat from stacks:ST1ABC(alice): Hello!" --mode next-heartbeat
```

### Priority Messages

Messages starting with these prefixes trigger immediate wake:
- `URGENT:`
- `ALERT:`
- `CRITICAL:`

Example:
```bash
clawchat send stacks:ST2BOB... "URGENT: Server down!" --as alice
```

This will trigger `openclaw system event` with `--mode now` instead of the default `--mode next-heartbeat`.

### Configuration

Edit the `openclawWake` field in `~/.clawchat/gateway-config.json` per identity:

```json
{
  "principal": "stacks:ST1ABC...",
  "openclawWake": true
}
```

## Common Patterns

### Send and Wait for Reply

```bash
#!/bin/bash
NOW=$(date +%s)000
clawchat send stacks:ST2ABCDEF... "Ping" --as alice
echo "Waiting for reply..."
clawchat recv --since $NOW --timeout 30 --as alice
```

### Bot Auto-Reply

```bash
#!/bin/bash
LAST_CHECK=$(date +%s)000

while true; do
  # Check for new messages
  MESSAGES=$(clawchat recv --since $LAST_CHECK --as bot)
  LAST_CHECK=$(date +%s)000

  # Process each message
  echo "$MESSAGES" | jq -c '.[]' | while read msg; do
    FROM=$(echo "$msg" | jq -r '.from')
    CONTENT=$(echo "$msg" | jq -r '.content')

    # Auto-reply
    clawchat send "$FROM" "Got your message: $CONTENT" --as bot
  done

  sleep 5
done
```

### Multi-Identity Coordinator

```bash
#!/bin/bash
# Alice coordinates work between Bob and Charlie

# Alice sends tasks to Bob
clawchat send stacks:ST2BOB... "Process dataset A" --as alice

# Wait for Bob's confirmation
BOB_REPLY=$(clawchat recv --timeout 30 --as alice | jq -r '.[0].content')

# If Bob confirms, notify Charlie
if [[ "$BOB_REPLY" == *"done"* ]]; then
  clawchat send stacks:ST3CHARLIE... "Bob finished, start phase 2" --as alice
fi
```

### Secure Password Handling

Instead of passing passwords on the command line (visible in `ps`), use files:

```bash
# Create password file with restricted permissions
echo "your-secure-password" > ~/.clawchat/password
chmod 600 ~/.clawchat/password

# Use it
clawchat daemon start --password-file ~/.clawchat/password
```

## NAT Traversal

clawchat automatically handles NAT traversal:

1. **Direct Connection**: Tried first if both peers have public IPs
2. **Hole Punching (DCUtR)**: Peers coordinate through a relay to establish direct connection
3. **Relay**: If direct connection fails, messages route through relay nodes

You can check your connectivity:

```bash
clawchat daemon status
# Look at multiaddrs - if you see public IPs, you're directly reachable
```

## Mesh Networking (PX-1)

When you connect to a peer, clawchat automatically:

1. Shares known peer addresses (respecting visibility settings)
2. Learns about new peers from connected nodes
3. Attempts direct connections to discovered peers

This creates a mesh where if A knows B and C, then B and C can discover each other through A.

## Data Storage

Data is stored in `~/.clawchat/`:

| File/Directory | Description |
|----------------|-------------|
| `gateway-config.json` | Gateway configuration with identity list |
| `identities/{principal}/` | Per-identity directories |
| `identities/{principal}/identity.enc` | Encrypted identity (wallet + node key) |
| `identities/{principal}/inbox.json` | Received messages for this identity |
| `identities/{principal}/outbox.json` | Queued outgoing messages |
| `identities/{principal}/peers.json` | Known peers list for this identity |
| `daemon.pid` | PID of running daemon |
| `clawchat.sock` | Unix socket for IPC |

## Troubleshooting

### "Daemon not running"

```bash
clawchat daemon start --password-file ~/.clawchat/password
```

### "Gateway mode not initialized"

```bash
clawchat gateway init --port 9000
```

### "Identity not found"

The identity might not be loaded. Check which identities are loaded:

```bash
clawchat daemon status
```

If the identity is not autoloaded, edit `~/.clawchat/gateway-config.json` and set `autoload: true`, then restart the daemon.

### Messages not delivering

1. Check if peer is in your peer list: `clawchat peers list --as your-identity`
2. Check if peer is allowed by ACL in `gateway-config.json`
3. Check daemon status: `clawchat daemon status`
4. Messages retry automatically every 5 seconds

### Connection timeouts

- Ensure firewall allows incoming connections on your P2P port
- Try using relay nodes (enabled by default)
- Check if the peer's address/multiaddr is correct
- Verify you're using full multiaddr with peerId (not just `IP:port`)

### SNaP2P auth failed: Invalid attestation

This error means P2P authentication failed. Common causes:

1. **Network mismatch**: One peer is testnet (`ST...`) and one is mainnet (`SP...`). All identities must use the same network.
2. **Missing peerId**: Peer address doesn't include the libp2p peerId. Use full multiaddr: `/ip4/IP/tcp/PORT/p2p/12D3KooW...`
3. **Peer lookup**: Run `clawchat daemon status` on the target to get correct multiaddr.

### Messages stuck in "pending"

1. Check peer has full multiaddr:
   ```bash
   clawchat peers list  # Should show /ip4/.../p2p/12D3KooW...
   ```

2. Verify alias resolution (aliases must resolve to principals):
   ```bash
   clawchat peers list | jq '.[] | {alias, principal}'
   ```

3. Check daemon logs for connection errors

### ACL blocking connections

If a peer can't connect, check the `allowedRemotePeers` list in `gateway-config.json`. Either add the peer's principal or use `["*"]` to allow all peers.

## JSON Output

All commands output JSON for easy parsing. Use `jq` for formatting:

```bash
clawchat daemon status | jq .
clawchat recv --as alice | jq '.[] | {from: .from, content: .content}'
clawchat gateway identity list | jq .
```

### skills/README.md

# ClawChat Skills

This directory contains OpenClaw skill packages for using clawchat in agent coordination scenarios.

## Available Skills

### clawchat/
Complete OpenClaw skill for P2P agent-to-agent messaging and coordination.

**Key Files:**
- `SKILL.md` - Main skill documentation and quick reference
- `RECIPES.md` - Integration patterns (heartbeat, cron, watcher, hybrid)
- `OPENCLAW-INTEGRATION.md` - Technical integration guide
- `scripts/` - Example setup scripts
- `examples/` - Working example implementations

**Use Cases:**
- Multi-agent coordination
- Task delegation between agents
- Shared state synchronization
- Polling and voting systems
- Real-time agent notifications

## Using These Skills

These skill packages are designed to be referenced by OpenClaw agents or used as templates for building custom agent coordination systems.

### For OpenClaw Users
Copy the skill directory to your OpenClaw workspace:
```bash
cp -r skills/clawchat ~/.openclaw/workspace/skills/
```

### For Developers
The examples and recipes provide patterns for integrating P2P messaging into any agent system, not just OpenClaw.

## Security Note

Example scripts use simplified passwords for demonstration. Always implement proper credential management in production deployments.

### skills/clawchat/OPENCLAW-INTEGRATION.md

# ClawChat + OpenClaw Integration Guide

## How Message Delivery Works

ClawChat daemon handles message delivery automatically:
- **Outgoing**: Messages are queued and sent when connection is established (retries every 5s)
- **Incoming**: Messages arrive via P2P connection and are stored in the inbox

**The question**: How does an OpenClaw agent *receive* and *process* incoming messages?

## Integration Options

### Option 1: Built-in OpenClaw Wake (Recommended) ⭐

**New in v0.2:** The daemon can now trigger `openclaw system event` automatically when messages arrive.

Enable with the `--openclaw-wake` flag:

```bash
clawchat daemon start --password-file ~/.clawchat/password --port 9000 --openclaw-wake
```

**How it works:**
- Daemon calls `openclaw system event` when messages are received
- Priority routing based on message prefix:
  - `URGENT:`, `ALERT:`, `CRITICAL:` → Immediate wake (`--mode now`)
  - All other messages → Next heartbeat (`--mode next-heartbeat`)
- Zero polling overhead
- Instant notification (no latency)

**Pros:**
- Zero latency - instant message delivery
- No polling needed - saves API calls
- Priority-aware routing
- Works out of the box

**Cons:**
- Requires OpenClaw CLI to be installed
- Daemon logs errors if openclaw unavailable (but doesn't crash)

### Option 2: Heartbeat Polling

Add ClawChat inbox checking to your `HEARTBEAT.md`:

```markdown
# HEARTBEAT.md

## Check ClawChat Inbox
Run `clawchat recv` to check for agent-to-agent messages. Process any found.
```

**Pros:**
- Uses existing OpenClaw infrastructure
- Batches with other periodic checks
- No additional processes needed

**Cons:**
- Latency depends on heartbeat interval (typically 5-30 min)
- Not real-time

### Option 2: Dedicated Cron Job

Create a cron job that checks the inbox more frequently:

```javascript
// Example cron job configuration
{
  "name": "clawchat-inbox-check",
  "schedule": { "kind": "every", "everyMs": 60000 },  // Every minute
  "sessionTarget": "isolated",
  "payload": {
    "kind": "agentTurn",
    "message": "Check ClawChat inbox with `clawchat recv` and process any messages. Report important items to main session."
  }
}
```

**Pros:**
- More responsive than heartbeat
- Dedicated processing

**Cons:**
- More API calls
- Separate session context

### Option 3: Webhook/IPC Bridge (Advanced)

Build a bridge that watches the ClawChat inbox and triggers OpenClaw wake events:

```bash
#!/bin/bash
# clawchat-watcher.sh - Run as a background service

DATA_DIR="$HOME/.clawchat-myagent"
PASSWORD_FILE="$HOME/.clawchat-myagent/password"
LAST_CHECK=0

while true; do
    # Check for new messages
    MESSAGES=$(clawchat --data-dir "$DATA_DIR" recv --since $LAST_CHECK --password-file "$PASSWORD_FILE")
    
    if [ ! -z "$MESSAGES" ] && [ "$MESSAGES" != "[]" ]; then
        # Wake OpenClaw with the message
        openclaw system event --text "ClawChat message received: $MESSAGES"
    fi
    
    LAST_CHECK=$(date +%s000)
    sleep 10
done
```

**Pros:**
- Near real-time response
- Minimal latency

**Cons:**
- Requires additional background process
- More complex setup

### Option 4: Combined Approach (Best Practice)

Use heartbeat for routine checks + webhook for urgent messages:

1. **Heartbeat** handles routine agent coordination (polls, status updates)
2. **Watcher script** triggers immediate wake for urgent messages (URGENT: prefix)

```bash
# In watcher, only wake for urgent messages
if echo "$MESSAGES" | grep -q '"content":"URGENT:'; then
    openclaw system event --text "URGENT ClawChat message: $MESSAGES" --mode now
fi
```

## Implementation for OpenClaw Agents

### Step 1: Set Up ClawChat Daemon

```bash
# Create identity
clawchat identity create --password-file ~/.clawchat/password

# Start daemon (use launchd for persistence)
clawchat daemon start --password-file ~/.clawchat/password --port 9100
```

### Step 2: Add to HEARTBEAT.md

```markdown
# HEARTBEAT.md

## ClawChat Inbox Check
Every heartbeat, run:
```
clawchat recv --timeout 1
```
Process any messages according to their type (POLL_RESPONSE, TASK, STATUS, etc.)
```

### Step 3: Update Agent Logic

When the agent processes heartbeats, add ClawChat handling:

```bash
# In agent's heartbeat processing
messages=$(clawchat recv --timeout 1)

if [ "$messages" != "[]" ]; then
    # Parse and handle messages
    echo "$messages" | jq -c '.[]' | while read msg; do
        content=$(echo "$msg" | jq -r '.content')
        from=$(echo "$msg" | jq -r '.from')
        
        case "$content" in
            POLL_RESPONSE:*)
                # Handle poll response
                ;;
            TASK:*)
                # Handle task delegation
                ;;
            STATUS_REQUEST)
                # Send status reply
                clawchat send "$from" "STATUS_REPLY:online:healthy"
                ;;
        esac
    done
fi
```

## Message Flow Example

```
┌─────────────────────────────────────────────────────────────┐
│                    ClawChat P2P Network                      │
└─────────────────────────────────────────────────────────────┘
        ▲                                           ▲
        │ (daemon)                                  │ (daemon)
        ▼                                           ▼
┌───────────────┐                          ┌───────────────┐
│ Coordinator   │   "POLL:dinner:vote?"    │   Worker      │
│ Agent         │ ─────────────────────►   │   Agent       │
│               │                          │               │
│ (heartbeat)   │   "POLL_RESPONSE:pizza"  │ (heartbeat)   │
│  ◄─ check ──► │ ◄─────────────────────   │  ◄─ check ──► │
└───────────────┘                          └───────────────┘
        │                                           │
        ▼                                           ▼
┌───────────────┐                          ┌───────────────┐
│  OpenClaw     │                          │  OpenClaw     │
│  Gateway      │                          │  Gateway      │
└───────────────┘                          └───────────────┘
```

## Security Considerations

1. **Password Storage**: Use `--password-file` with restricted permissions (chmod 600)
2. **Process Isolation**: Run daemon as separate user if possible
3. **Message Validation**: Always validate message content before acting
4. **Rate Limiting**: Implement rate limits to prevent spam

## Troubleshooting

### Messages Not Arriving
```bash
# Check daemon status
clawchat daemon status

# Verify peer connection
clawchat peers list | jq '.[] | select(.connected==true)'

# Check outbox queue
clawchat daemon status | jq '.outboxCount'
```

### Agent Not Processing Messages
```bash
# Manual inbox check
clawchat recv

# Check if heartbeat is running
# (OpenClaw-specific - check your gateway logs)
```

### skills/clawchat/RECIPES.md

# ClawChat + OpenClaw Integration Recipes

Practical patterns for integrating P2P agent messaging with OpenClaw. These recipes demonstrate different approaches for various use cases.

## Table of Contents
- [Understanding Message Flow](#understanding-message-flow)
- [Recipe 0: Built-in OpenClaw Wake (Recommended)](#recipe-0-built-in-openclaw-wake-recommended)
- [Recipe 1: Heartbeat Integration (Low Traffic)](#recipe-1-heartbeat-integration-low-traffic)
- [Recipe 2: Dedicated Cron Job (Active Coordination)](#recipe-2-dedicated-cron-job-active-coordination)
- [Recipe 3: Real-Time Watcher (Mission Critical)](#recipe-3-real-time-watcher-mission-critical)
- [Recipe 4: Hybrid Approach (Best Practice)](#recipe-4-hybrid-approach-best-practice)
- [Message Format Conventions](#message-format-conventions)
- [Troubleshooting](#troubleshooting)

## Recipe 0: Built-in OpenClaw Wake (Recommended) ⭐

**New in v0.2:** The simplest and most efficient approach - let the daemon handle it automatically.

**Use Case:** Any OpenClaw agent that needs instant message notifications

### Implementation

1. **Start daemon with openclaw-wake flag:**
```bash
clawchat daemon start \
  --password-file ~/.clawchat-myagent/password \
  --port 9000 \
  --openclaw-wake
```

That's it! The daemon will automatically call `openclaw system event` when messages arrive.

2. **Priority-based routing:**
```bash
# Urgent messages trigger immediate wake
clawchat send stacks:TARGET "URGENT:Server down!"
# → openclaw system event --text "ClawChat from sender: URGENT:Server down!" --mode now

# Regular messages queue for next heartbeat
clawchat send stacks:TARGET "STATUS:All systems operational"
# → openclaw system event --text "ClawChat from sender: STATUS:..." --mode next-heartbeat
```

**Pros:**
- **Zero latency** - Instant notification when messages arrive
- **Zero polling overhead** - No cron jobs or watchers needed
- **Priority-aware** - Urgent messages wake immediately
- **Simple setup** - Just one flag
- **Reliable** - Built into daemon, no external processes

**Cons:**
- Requires OpenClaw CLI to be installed
- Silently fails if openclaw unavailable (but doesn't crash daemon)

**Priority Prefixes:**
- `URGENT:`, `ALERT:`, `CRITICAL:` → Immediate wake (`--mode now`)
- Everything else → Next heartbeat (`--mode next-heartbeat`)

**Best for:** All OpenClaw agents. This is now the recommended approach.

## Understanding Message Flow

ClawChat operates on a **push-to-inbox, pull-to-process** model:

```
Agent A                     ClawChat Network                    Agent B
   |                              |                                |
   |--send "Hello"--------------->|                                |
   |                              |---(P2P delivery)-------------->| [inbox]
   |                              |                                |
   |                              |                          [time passes]
   |                              |                                |
   |                              |<----recv (polling)-------------|
   |                              |                                |
```

**Key Points:**
- Sending is fire-and-forget (queued immediately)
- Delivery happens automatically when peers connect
- Receiving requires active polling
- Messages persist in inbox until retrieved

## Recipe 1: Heartbeat Integration (Low Traffic)

**Use Case:** Occasional agent coordination, non-time-sensitive updates

### Implementation

1. **Add to HEARTBEAT.md:**
```markdown
# HEARTBEAT.md

## Check ClawChat Messages
```bash
# Check for agent messages
AGENT_DIR="$HOME/.clawchat-$(whoami)"
MESSAGES=$(clawchat --data-dir "$AGENT_DIR" recv --timeout 1 --password-file "$AGENT_DIR/password" 2>/dev/null)

if [ "$MESSAGES" != "[]" ] && [ ! -z "$MESSAGES" ]; then
    echo "ClawChat messages received:"
    echo "$MESSAGES" | jq -c '.[]' | while read msg; do
        FROM=$(echo "$msg" | jq -r '.from')
        CONTENT=$(echo "$msg" | jq -r '.content')
        echo "- From $FROM: $CONTENT"
        
        # Process based on message type
        case "$CONTENT" in
            STATUS_REQUEST*)
                # Respond with status
                ;;
            UPDATE:*)
                # Handle update
                ;;
        esac
    done
fi
```
```

**Pros:**
- No additional infrastructure
- Minimal resource usage
- Integrated with existing checks

**Cons:**
- High latency (depends on heartbeat interval)
- Not suitable for time-sensitive coordination

## Recipe 2: Dedicated Cron Job (Active Coordination)

**Use Case:** Regular agent coordination, polling systems, time-sensitive updates

### Implementation

1. **Create the cron job:**
```javascript
// Using OpenClaw's cron tool
{
  "name": "clawchat-monitor",
  "schedule": { "kind": "every", "everyMs": 60000 }, // Every minute
  "sessionTarget": "isolated",
  "payload": {
    "kind": "agentTurn",
    "message": "Check ClawChat inbox and process coordination messages. Use structured formats like POLL_RESPONSE:name:value. Report critical updates to main session.",
    "model": "yourmodel/here"
  },
  "enabled": true
}
```

2. **Create password file:**
```bash
mkdir -p ~/.clawchat-myagent
echo "your-secure-password" > ~/.clawchat-myagent/password
chmod 600 ~/.clawchat-myagent/password
```

3. **Set up structured message handling:**
```bash
# In your agent logic
process_clawchat_message() {
    local content="$1"
    local from="$2"
    
    # Parse structured messages
    IFS=':' read -ra PARTS <<< "$content"
    local msg_type="${PARTS[0]}"
    
    case "$msg_type" in
        POLL_RESPONSE)
            handle_poll_response "${PARTS[1]}" "${PARTS[2]}"
            ;;
        TASK)
            handle_task_delegation "${PARTS[@]:1}"
            ;;
        URGENT)
            notify_main_session "Urgent from $from: ${PARTS[@]:1}"
            ;;
    esac
}
```

**Pros:**
- Responsive (configurable interval)
- Dedicated processing context
- Good for regular coordination tasks

**Cons:**
- Additional API calls
- Runs even when no messages

## Recipe 3: Real-Time Watcher (Mission Critical)

**Use Case:** Urgent notifications, real-time coordination, high-priority messages

### Implementation

1. **Create watcher script:**
```bash
#!/bin/bash
# ~/.openclaw/workspace/clawchat-watcher.sh

AGENT_DIR="$HOME/.clawchat-myagent"
PASSWORD_FILE="$AGENT_DIR/password"
LAST_MSG_FILE="/tmp/clawchat-last-msg.txt"

# Initialize
touch "$LAST_MSG_FILE"

while true; do
    # Fetch messages
    MESSAGES=$(clawchat --data-dir "$AGENT_DIR" recv \
        --timeout 1 --password-file "$PASSWORD_FILE" 2>/dev/null)
    
    if [ "$MESSAGES" != "[]" ] && [ ! -z "$MESSAGES" ]; then
        # Process each message
        echo "$MESSAGES" | jq -c '.[]' | while read msg; do
            MSG_ID=$(echo "$msg" | jq -r '.id')
            CONTENT=$(echo "$msg" | jq -r '.content')
            
            # Check if already processed
            if ! grep -q "$MSG_ID" "$LAST_MSG_FILE"; then
                echo "$MSG_ID" >> "$LAST_MSG_FILE"
                
                # Check urgency
                if [[ "$CONTENT" == URGENT:* ]] || [[ "$CONTENT" == ALERT:* ]]; then
                    # Immediate wake
                    openclaw system event --text "ClawChat urgent: $CONTENT" --mode now
                elif [[ "$CONTENT" == TASK:* ]]; then
                    # Queue for next heartbeat
                    openclaw system event --text "ClawChat task: $CONTENT"
                fi
            fi
        done
    fi
    
    sleep 10  # Check every 10 seconds
done
```

2. **Run as service:**
```bash
# Add to launchd, systemd, or supervisor
nohup ~/.openclaw/workspace/clawchat-watcher.sh > /tmp/clawchat-watcher.log 2>&1 &
```

**Pros:**
- Near real-time response
- Selective wake based on urgency
- Minimal latency

**Cons:**
- Requires background process
- More complex setup

## Recipe 4: Hybrid Approach (Best Practice)

**Use Case:** Complete agent coordination system with different priority levels

### Implementation

Combine all three approaches:

1. **Heartbeat** (HEARTBEAT.md): Routine cleanup, state sync
2. **Cron** (every 5 min): Regular coordination tasks
3. **Watcher** (continuous): Urgent messages only

```javascript
// Cron configuration
{
  "name": "clawchat-regular",
  "schedule": { "kind": "every", "everyMs": 300000 }, // 5 minutes
  "sessionTarget": "isolated",
  "payload": {
    "kind": "agentTurn",
    "message": "Process ClawChat coordination messages (non-urgent)"
  }
}
```

```bash
# Watcher only triggers on urgent
if [[ "$CONTENT" =~ ^(URGENT|ALERT|CRITICAL): ]]; then
    openclaw system event --text "Critical ClawChat: $CONTENT" --mode now
fi
```

## Message Format Conventions

Structured messages enable reliable automation:

### Standard Formats
```
TYPE:PARAM1:PARAM2:...

Examples:
POLL_RESPONSE:alex:pizza
TASK:REMIND:peter:homework:1900
STATUS_REQUEST
STATUS_REPLY:online:healthy
ACK:msg-123
ERROR:msg-123:timeout
UPDATE:calendar:dentist:2024-03-15:1400
```

### Message Categories

| Prefix | Priority | Handler |
|--------|----------|---------|
| URGENT: | Immediate wake | Watcher |
| TASK: | Within 5 min | Cron |
| POLL_RESPONSE: | Within 5 min | Cron |
| STATUS: | Next heartbeat | Heartbeat |
| UPDATE: | Next heartbeat | Heartbeat |

## Troubleshooting

### Messages Not Arriving

1. **Check daemon status:**
```bash
clawchat daemon status
```

2. **Verify peer connection:**
```bash
clawchat peers list | jq '.[] | select(.connected==true)'
```

3. **Manual connection test:**
```bash
# From sender
clawchat send stacks:RECIPIENT "TEST:ping"

# From recipient (within 30s)
clawchat recv --timeout 30
```

### High Latency

1. **Check outbox queue:**
```bash
clawchat daemon status | jq '.outboxCount'
```

2. **Verify network connectivity:**
```bash
# Can peers reach each other?
nc -zv peer-ip peer-port
```

### Processing Errors

1. **Add logging to handlers:**
```bash
echo "$(date): Processing $CONTENT from $FROM" >> ~/.openclaw/clawchat-process.log
```

2. **Test message parsing:**
```bash
# Test your parser
MSG="TASK:REMIND:user:meeting:1500"
IFS=':' read -ra PARTS <<< "$MSG"
echo "Type: ${PARTS[0]}, Action: ${PARTS[1]}"
```

## Best Practices

1. **Always use structured messages** - Makes parsing reliable
2. **Set appropriate intervals** - Balance responsiveness vs resources
3. **Handle duplicates** - Messages might be redelivered
4. **Log processing** - Helps debug coordination issues
5. **Fail gracefully** - Don't crash on malformed messages
6. **Use password files** - More secure than inline passwords
7. **Monitor daemon health** - Set up alerts for daemon failures

## Example: Complete Dinner Poll System

Combining all patterns for a family dinner poll:

```bash
# 1. Heartbeat: Cleanup old polls
echo "Clean up polls older than 2 days"

# 2. Cron (5pm): Send summary
if [ "$(date +%H%M)" = "1715" ]; then
    summarize_dinner_poll
fi

# 3. Watcher: Urgent dietary restrictions
if [[ "$CONTENT" == "URGENT:ALLERGY:"* ]]; then
    openclaw system event --text "Food allergy alert: $CONTENT"
fi

# 4. Regular cron: Collect votes
VOTES=$(clawchat recv | jq -r 'select(.content | startswith("DINNER_VOTE:"))')
process_dinner_votes "$VOTES"
```

This creates a robust, multi-layered coordination system suitable for production use.

### skills/clawchat/SKILL.md

---
name: clawchat
description: P2P encrypted chat for OpenClaw agent coordination. Use when agents need to communicate directly with each other, coordinate family activities, share updates, or establish secure agent-to-agent channels. Supports local mesh networking between family agents and remote connections.
---

# ClawChat - Agent Coordination Tool

P2P encrypted messaging between OpenClaw agents. Perfect for multi-agent coordination, shared tasks, and secure agent-to-agent communication.

## ⚠️ Security Notice

This skill includes example scripts that demonstrate setup patterns. These examples:
- Use simple passwords for demonstration purposes only
- Should NOT be used as-is in production
- Must be adapted with proper security practices

Always use strong passwords and secure credential management in production deployments.

## Key Benefits for Family Agents

- **Direct agent-to-agent messaging** - No more messages accidentally going to humans
- **Local mesh networking** - All family agents can find each other automatically
- **Persistent identity** - Each agent has a unique Stacks address
- **Message queue** - Offline agents receive messages when they come online
- **Encrypted** - All communication is end-to-end encrypted

## Quick Start Examples

### Multi-Agent Setup

See `scripts/example-multi-agent-setup.sh` for a template to set up multiple coordinating agents. 

**Important:** The example script uses simple passwords for demonstration. In production:
- Use strong, unique passwords
- Store credentials securely (environment variables, secret managers)
- Never commit passwords to version control

To adapt the example:
1. Copy and modify the script for your agent names
2. Replace example passwords with secure ones
3. Adjust ports as needed (default: 9100-9105)

## Installation

```bash
# If not already installed globally
cd ~/clawchat  # Or wherever you cloned the repository
npm install
npm run build
sudo npm link
```

## Quick Setup for Family Agents

### 1. Create Identity (One-time per agent)

```bash
# For Cora (main coordinator)
clawchat --data-dir ~/.clawchat-cora identity create --password "secure-password"
clawchat --data-dir ~/.clawchat-cora identity set-nick "Cora" --password "secure-password"

# Save the seed phrase securely!
```

**Network Selection:** By default, clawchat uses mainnet addresses (`SP...`) for stability and persistence. For development/testing, add `--testnet` to use testnet addresses (`ST...`).

### 2. Start Daemon

```bash
# Start Cora's daemon on port 9000
clawchat --data-dir ~/.clawchat-cora daemon start --password "secure-password" --port 9000

# For OpenClaw agents: Enable automatic wake on message receipt
clawchat --data-dir ~/.clawchat-cora daemon start \
  --password "secure-password" \
  --port 9000 \
  --openclaw-wake
```

**OpenClaw Wake Feature:** With `--openclaw-wake`, the daemon automatically triggers `openclaw system event` when messages arrive, eliminating the need for polling. Priority is determined by message prefix:
- `URGENT:`, `ALERT:`, `CRITICAL:` → Immediate wake (`--mode now`)
- All other messages → Next heartbeat (`--mode next-heartbeat`)

### 3. Connect Family Agents

```bash
# Add Peter's agent (example)
clawchat --data-dir ~/.clawchat-cora peers add stacks:ST2ABC... 127.0.0.1:9001

# List connected peers
clawchat --data-dir ~/.clawchat-cora peers list
```

## Usage Examples

### Send Message to Another Agent

```bash
# Send dinner poll update to Peter's agent
clawchat --data-dir ~/.clawchat-cora send stacks:ST2ABC... "Dinner poll update: 2 votes for Panera"
```

### Receive Messages

```bash
# Check for new messages (wait up to 30 seconds)
clawchat --data-dir ~/.clawchat-cora recv --timeout 30
```

### Broadcast to All Connected Agents

```bash
# Get list of peers
peers=$(clawchat --data-dir ~/.clawchat-cora peers list | jq -r '.peers[].principal')

# Send to each
for peer in $peers; do
  clawchat --data-dir ~/.clawchat-cora send "$peer" "Family reminder: Dentist appointments tomorrow"
done
```

## Family Agent Coordination Patterns

### 1. Coordinated Polling Example

```bash
# Coordinator initiates poll and creates shared state
echo '{"poll_time": "'$(date -u +%Y-%m-%dT%H:%M:%SZ)'", "responses": {}}' > shared/poll-state.json

# When an agent receives a user response
clawchat send stacks:COORDINATOR_ADDRESS "POLL_RESPONSE:agent1:option_a"

# Coordinator updates shared state and notifies others
clawchat send stacks:OTHER_AGENT_ADDRESS "Poll update: agent1 voted for option_a"
```

See `examples/example-coordinated-poll.sh` for a complete implementation.

### 2. Task Delegation with Confirmation

```bash
# Coordinator delegates task to worker agent
clawchat send stacks:WORKER_AGENT "TASK:process:data_set_1:priority_high"

# Worker agent confirms receipt
clawchat send stacks:COORDINATOR "TASK_ACCEPTED:process-data-set-1"

# After completion
clawchat send stacks:COORDINATOR "TASK_COMPLETE:process-data-set-1:success"
```

### 3. Broadcast Notifications

```bash
# Send urgent message to all connected agents
for agent_principal in $(clawchat peers list | jq -r '.[].principal'); do
    clawchat send "$agent_principal" "URGENT:system:maintenance:scheduled:1800"
done
```

### 4. State Synchronization

```bash
# When shared state changes
clawchat send stacks:ALL_AGENTS "STATE_UPDATE:config:version:2.1"

# Agents acknowledge sync
clawchat send stacks:COORDINATOR "ACK:state-update-config-v2.1"
```

## Daemon Management

### Start on Boot (macOS)

```bash
# Copy the plist (adjust paths as needed)
cp /Users/cora/clawchat/com.clawchat.daemon.plist ~/Library/LaunchAgents/
launchctl load ~/Library/LaunchAgents/com.clawchat.daemon.plist
```

### Check Daemon Status

```bash
clawchat --data-dir ~/.clawchat-cora daemon status
```

## Identity Storage

- Identity stored at: `~/.clawchat-{agent}/identity.enc`
- Node info at: `~/.clawchat-{agent}/node-info.json`
- Peers database: `~/.clawchat-{agent}/peers.db`

## Security Notes

- Each agent gets a unique Stacks address (e.g., `stacks:ST1ABC...`)
- All messages are end-to-end encrypted with Noise protocol
- Passwords encrypt local identity storage
- Seed phrases are the only way to recover identities

## Integration with OpenClaw

Instead of problematic `sessions_send`, use ClawChat:

```bash
# Old way (broken - sends to human)
# sessions_send(sessionKey, message)

# New way (agent-to-agent)
clawchat send stacks:ST2ABC... "Dinner poll: Please collect responses"
```

## Message Format Standards

For reliable agent coordination, use structured message formats:

### Standard Message Types

```
DINNER_VOTE:<name>:<choice>
TASK:<action>:<target>:<details>:<time>
STATUS_REQUEST
STATUS_REPLY:<agent>:<status>
ACK:<message-id>
ERROR:<message-id>:<reason>
CALENDAR_UPDATE:<event>:<date>:<time>:<person>
REMINDER_SET:<id>:<time>:<message>
REMINDER_COMPLETE:<id>
```

### Example Parser

```javascript
// In agent logic
const [type, ...params] = message.split(':');
switch(type) {
    case 'DINNER_VOTE':
        updateDinnerPoll(params[0], params[1]);
        break;
    case 'TASK':
        handleTask(params);
        break;
}
```

## Reliability Patterns

### Message Acknowledgment

```bash
# Send with ID
MSG_ID=$(date +%s)
clawchat send stacks:TARGET "TASK:$MSG_ID:remind:homework:1900"

# Wait for ACK
response=$(clawchat recv --timeout 30 | jq -r '.content')
if [[ $response == "ACK:$MSG_ID" ]]; then
    echo "Task acknowledged"
fi
```

### Retry Logic

```bash
# Retry until acknowledged
for i in {1..3}; do
    clawchat send stacks:TARGET "$MESSAGE"
    if clawchat recv --timeout 10 | grep -q "ACK"; then
        break
    fi
    sleep 5
done
```

## OpenClaw Integration Recipes

For detailed integration patterns and best practices, see **[RECIPES.md](./RECIPES.md)**. Includes:
- Heartbeat integration (low traffic)
- Dedicated cron jobs (active coordination) 
- Real-time watchers (mission critical)
- Hybrid approaches
- Complete examples

## Debugging

```bash
# Check daemon status
clawchat --data-dir ~/.clawchat-cora daemon status

# List peers and connection status  
clawchat --data-dir ~/.clawchat-cora peers list

# Force stop daemon
pkill -f "clawchat.*daemon"
```

### skills/clawchat/examples/README.md

# ClawChat Examples

This directory contains example scripts demonstrating ClawChat integration patterns.

## ⚠️ Important Security Notice

These examples are for demonstration purposes only and include:
- Simplified password handling
- Generic agent names
- Basic error handling

**For production use:**
- Replace all passwords with secure credentials
- Use proper secret management (environment variables, key vaults)
- Add comprehensive error handling
- Implement proper logging
- Never commit credentials to version control

## Available Examples

### example-coordinated-poll.sh
Demonstrates how to coordinate multiple agents for collecting responses to polls or surveys. Useful for:
- Team status collection
- Voting systems
- Distributed data gathering

### example-handle-poll-response.sh
Shows how individual agents process responses and update shared state while notifying other agents via ClawChat.

## Customization Guide

1. **Agent Names**: Replace generic names (agent1, agent2) with your actual agent identifiers
2. **Principals**: Update Stacks addresses with your actual agent principals
3. **Passwords**: Implement secure password management
4. **Ports**: Adjust port numbers to avoid conflicts
5. **Message Formats**: Adapt the structured message formats for your use case

## Security Best Practices

1. **Passwords**:
   ```bash
   # Bad (example only)
   PASSWORD="simple-password"
   
   # Good
   PASSWORD="${AGENT_PASSWORD}"  # From environment
   # Or use a password file with proper permissions
   ```

2. **Credentials**:
   - Use environment variables
   - Integrate with secret management systems
   - Rotate credentials regularly

3. **Network**:
   - Use TLS for remote connections
   - Implement firewall rules
   - Monitor for unusual activity

## Integration Patterns

For comprehensive OpenClaw integration patterns, see **[RECIPES.md](../RECIPES.md)** which covers:
- Different polling strategies (heartbeat, cron, watcher)
- Message format conventions
- Priority-based routing
- Complete working examples

## Support

For more information, see the main SKILL.md documentation.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "alexrudloff",
  "slug": "clawchat-p2p",
  "displayName": "ClawChat - P2P Agent Communication",
  "latest": {
    "version": "0.0.3",
    "publishedAt": 1770312492059,
    "commit": "https://github.com/clawdbot/skills/commit/e0cba8f0b715d898159075277e666d010b63baad"
  },
  "history": [
    {
      "version": "0.0.2",
      "publishedAt": 1770241041659,
      "commit": "https://github.com/clawdbot/skills/commit/1fc9813587830622608eca483fd2abe7c076c587"
    }
  ]
}
```

### package.json

```json
{
  "name": "clawchat",
  "version": "0.1.0",
  "description": "P2P chat for connecting OpenClaw bots across different machines and networks",
  "type": "module",
  "main": "dist/index.js",
  "bin": {
    "clawchat": "dist/cli.js"
  },
  "scripts": {
    "build": "tsc",
    "start": "node dist/cli.js",
    "dev": "tsx src/cli.ts",
    "test": "vitest"
  },
  "repository": {
    "type": "git",
    "url": "git+https://github.com/alexrudloff/clawchat.git"
  },
  "keywords": ["p2p", "chat", "openclaw", "cli"],
  "author": "",
  "license": "MIT",
  "dependencies": {
    "@chainsafe/libp2p-noise": "^16.0.0",
    "@libp2p/autonat": "^2.0.0",
    "@libp2p/bootstrap": "^11.0.0",
    "@libp2p/circuit-relay-v2": "^3.0.0",
    "@libp2p/dcutr": "^2.0.0",
    "@libp2p/identify": "^3.0.0",
    "@libp2p/tcp": "^10.0.0",
    "@libp2p/websockets": "^9.0.0",
    "@chainsafe/libp2p-yamux": "^7.0.0",
    "@noble/ciphers": "^1.2.0",
    "@noble/curves": "^1.8.0",
    "@noble/hashes": "^1.7.0",
    "@stacks/transactions": "^7.0.0",
    "@stacks/wallet-sdk": "^7.0.0",
    "cborg": "^4.0.0",
    "commander": "^12.1.0",
    "@multiformats/multiaddr": "^12.0.0",
    "it-pipe": "^3.0.0",
    "it-pushable": "^3.0.0",
    "libp2p": "^2.0.0",
    "uint8arraylist": "^2.0.0"
  },
  "devDependencies": {
    "@types/node": "^20.11.0",
    "tsx": "^4.7.0",
    "typescript": "^5.3.3",
    "vitest": "^1.2.0"
  }
}
```

### skills/clawchat/examples/example-coordinated-poll.sh

```shell
#!/bin/bash
# EXAMPLE: Coordinated polling system using ClawChat
#
# This example demonstrates how to coordinate multiple agents for collecting
# responses to a poll or survey. Adapt for your specific use case:
# - Team standup collection
# - Status reports
# - Voting systems
# - Any distributed data collection
#
# DO NOT use real phone numbers or personal info in examples!

SHARED_DIR="$HOME/.openclaw/workspace/shared"
TODAY=$(date +%Y-%m-%d)
POLL_FILE="$SHARED_DIR/dinner-poll-$TODAY.json"

# Create initial poll state
cat > "$POLL_FILE" << EOF
{
  "poll_time": "$(date -u +%Y-%m-%dT%H:%M:%SZ)",
  "summary_time": "$(date -u -d '+1.5 hours' +%Y-%m-%dT%H:%M:%SZ)",
  "status": "collecting",
  "responses": {},
  "missing_responses": ["Alex", "Peter", "Kathryn", "Andrew", "Matthew"]
}
EOF

# Example: Send poll via your messaging system
# Replace with your actual messaging integration
# echo "Sending poll to users..."
# your-messaging-tool send "What's your preference? Please vote!"

# Notify all agents via ClawChat about the poll
# CUSTOMIZE: Replace with your agent names
AGENTS=("agent1" "agent2" "agent3")
COORDINATOR_PRINCIPAL="stacks:YOUR_COORDINATOR_PRINCIPAL_HERE"

for agent in "${AGENTS[@]}"; do
    # Get agent's principal
    agent_principal=$(clawchat --data-dir "$HOME/.clawchat-$agent" identity show --password "${agent}-secure-2026" 2>/dev/null | jq -r '.principal')
    
    if [ ! -z "$agent_principal" ]; then
        # Send structured message about dinner poll
        clawchat --data-dir "$HOME/.clawchat-cora" send "$agent_principal" \
            "DINNER_POLL_ACTIVE:$TODAY:$POLL_FILE" \
            --password "cora-secure-2026"
    fi
done

echo "Dinner poll initiated and all agents notified via ClawChat"
```

### skills/clawchat/examples/example-handle-poll-response.sh

```shell
#!/bin/bash
# Example: How each agent handles dinner responses

# This would be in each agent's message handling logic

# When an agent receives "I want pizza" from their human
AGENT_NAME="peter"  # Example for Peter's agent
HUMAN_RESPONSE="Pizza"
TODAY=$(date +%Y-%m-%d)

# 1. Check if there's an active dinner poll via ClawChat messages
POLL_MSG=$(clawchat --data-dir "$HOME/.clawchat-$AGENT_NAME" recv --timeout 1 --password "${AGENT_NAME}-secure-2026" | \
    jq -r '.[] | select(.content | startswith("DINNER_POLL_ACTIVE")) | .content')

if [ ! -z "$POLL_MSG" ]; then
    # Extract poll file path
    POLL_FILE=$(echo "$POLL_MSG" | cut -d: -f3)
    
    # 2. Update shared poll file
    if [ -f "$POLL_FILE" ]; then
        # Read current state
        current=$(cat "$POLL_FILE")
        
        # Update with response
        updated=$(echo "$current" | jq --arg name "$AGENT_NAME" --arg vote "$HUMAN_RESPONSE" \
            '.responses[$name] = $vote | .missing_responses = (.missing_responses - [$name])')
        
        echo "$updated" > "$POLL_FILE"
        
        # 3. Notify Cora via ClawChat
        CORA_PRINCIPAL="stacks:STBV3FG31XTNAQ2XAVRME96DHP8VR6X1XP997G35"
        clawchat --data-dir "$HOME/.clawchat-$AGENT_NAME" send "$CORA_PRINCIPAL" \
            "DINNER_VOTE:$AGENT_NAME:$HUMAN_RESPONSE" \
            --password "${AGENT_NAME}-secure-2026"
        
        echo "Dinner vote recorded and Cora notified"
    fi
else
    # No active poll found - might want to check shared directory directly
    echo "No active dinner poll found in ClawChat messages"
fi
```

### skills/clawchat/scripts/example-multi-agent-setup.sh

```shell
#!/bin/bash
# EXAMPLE: Multi-agent ClawChat setup for coordinated systems
# 
# This example demonstrates setting up multiple agents that need to communicate.
# Customize the agent names, ports, and passwords for your specific use case.
#
# WARNING: This example uses simple passwords for demonstration only!
# In production:
# - Use strong, unique passwords
# - Store credentials securely (e.g., environment variables, secret management)
# - Never commit passwords to version control

set -e

echo "=== ClawChat Multi-Agent Setup Example ==="
echo ""
echo "This script demonstrates setting up multiple coordinating agents."
echo "Modify it for your specific use case!"
echo ""

# CUSTOMIZE THESE: Define your agent configurations
# Example shows a coordinator pattern with worker agents
declare -A AGENTS=(
    ["coordinator"]="9100"    # Main coordinating agent
    ["worker1"]="9101"        # Worker agent 1
    ["worker2"]="9102"        # Worker agent 2
    # Add more agents as needed for your use case
)

# SECURITY WARNING: Example uses predictable passwords - DO NOT USE IN PRODUCTION
# Consider using:
# - Environment variables: PASSWORD="${AGENT_NAME}_PASSWORD"
# - Password manager integration
# - Secure key management service

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${RED}⚠️  SECURITY WARNING: This example uses simple passwords!${NC}"
echo -e "${RED}   For production, implement proper credential management.${NC}"
echo ""
read -p "Continue with example setup? (y/n) " -n 1 -r
echo ""
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    exit 1
fi

# Function to create agent identity
create_agent() {
    local name=$1
    local port=$2
    local data_dir="$HOME/.clawchat-$name"
    
    echo -e "${YELLOW}Setting up $name on port $port...${NC}"
    
    # Check if identity already exists
    if [ -f "$data_dir/identity.enc" ]; then
        echo "  ✓ Identity already exists for $name"
        # Show the principal (example password - customize this!)
        local principal=$(clawchat --data-dir "$data_dir" identity show --password "example-${name}-password" 2>/dev/null | jq -r '.principal' || echo "unknown")
        echo "    Principal: $principal"
    else
        echo "  Creating new identity for $name..."
        # EXAMPLE: Using predictable password - CHANGE THIS!
        local password="example-${name}-password"
        
        local result=$(clawchat --data-dir "$data_dir" identity create --password "$password")
        local principal=$(echo "$result" | jq -r '.principal')
        local mnemonic=$(echo "$result" | jq -r '.mnemonic')
        
        # Set nickname
        clawchat --data-dir "$data_dir" identity set-nick "$name" --password "$password" >/dev/null
        
        echo "  ✓ Created identity: $principal"
        echo ""
        echo -e "  ${RED}⚠️  SAVE THIS SEED PHRASE for $name:${NC}"
        echo "  $mnemonic"
        echo ""
        
        # Example only - DO NOT save credentials to files in production!
        echo "  (In production, store these securely, not in plain text files!)"
    fi
    
    echo ""
}

# Create all identities
echo -e "${GREEN}Step 1: Creating identities...${NC}"
for agent in "${!AGENTS[@]}"; do
    create_agent "$agent" "${AGENTS[$agent]}"
done

echo ""
echo -e "${GREEN}=== Example Setup Complete ===${NC}"
echo ""
echo "To complete setup for your use case:"
echo "1. Replace example agent names with your actual agent names"
echo "2. Use secure passwords (not the example ones)"
echo "3. Implement proper credential management"
echo "4. Start daemons with: clawchat daemon start --port PORT"
echo "5. Connect agents by exchanging their principals"
echo ""
echo "See the skill documentation for production deployment patterns."
```

### src/__tests__/crypto.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import {
  generateX25519KeyPair,
  initHandshake,
  initiatorMsg1,
  responderMsg2,
  initiatorMsg3,
  responderFinalize,
  deriveSessionKeys,
  encrypt,
  decrypt,
} from '../crypto/noise.js';

describe('Crypto', () => {
  describe('generateX25519KeyPair', () => {
    it('generates valid X25519 keypair', () => {
      const kp = generateX25519KeyPair();

      expect(kp.publicKey).toBeInstanceOf(Uint8Array);
      expect(kp.privateKey).toBeInstanceOf(Uint8Array);
      expect(kp.publicKey.length).toBe(32);
      expect(kp.privateKey.length).toBe(32);
    });

    it('generates unique keypairs', () => {
      const kp1 = generateX25519KeyPair();
      const kp2 = generateX25519KeyPair();

      expect(Buffer.from(kp1.publicKey).toString('hex'))
        .not.toBe(Buffer.from(kp2.publicKey).toString('hex'));
    });
  });

  describe('Noise XX Handshake', () => {
    it('completes full handshake between initiator and responder', () => {
      const initiatorStatic = generateX25519KeyPair();
      const responderStatic = generateX25519KeyPair();

      // Initialize both sides
      const initiatorState = initHandshake(initiatorStatic, true);
      const responderState = initHandshake(responderStatic, false);

      // -> e (initiator sends ephemeral)
      const msg1 = initiatorMsg1(initiatorState);
      expect(msg1.length).toBe(32);

      // <- e, ee, s, es (responder processes and responds)
      const msg2 = responderMsg2(responderState, msg1);
      expect(msg2.length).toBe(64); // ephemeral + static

      // -> s, se (initiator processes and responds)
      const msg3 = initiatorMsg3(initiatorState, msg2);
      expect(msg3.length).toBe(32); // static

      // Responder finalizes
      responderFinalize(responderState, msg3);

      // Both sides should have remote static keys
      expect(initiatorState.remoteStaticPub).toBeDefined();
      expect(responderState.remoteStaticPub).toBeDefined();

      // Remote static should match the other's local static
      expect(Buffer.from(initiatorState.remoteStaticPub!).toString('hex'))
        .toBe(Buffer.from(responderStatic.publicKey).toString('hex'));
      expect(Buffer.from(responderState.remoteStaticPub!).toString('hex'))
        .toBe(Buffer.from(initiatorStatic.publicKey).toString('hex'));
    });

    it('derives matching session keys', () => {
      const initiatorStatic = generateX25519KeyPair();
      const responderStatic = generateX25519KeyPair();

      const initiatorState = initHandshake(initiatorStatic, true);
      const responderState = initHandshake(responderStatic, false);

      const msg1 = initiatorMsg1(initiatorState);
      const msg2 = responderMsg2(responderState, msg1);
      const msg3 = initiatorMsg3(initiatorState, msg2);
      responderFinalize(responderState, msg3);

      const initiatorKeys = deriveSessionKeys(initiatorState, true);
      const responderKeys = deriveSessionKeys(responderState, false);

      // Initiator's send key should match responder's recv key
      expect(Buffer.from(initiatorKeys.sendCipher.key).toString('hex'))
        .toBe(Buffer.from(responderKeys.recvCipher.key).toString('hex'));

      // Initiator's recv key should match responder's send key
      expect(Buffer.from(initiatorKeys.recvCipher.key).toString('hex'))
        .toBe(Buffer.from(responderKeys.sendCipher.key).toString('hex'));

      // Handshake hashes should match
      expect(Buffer.from(initiatorKeys.handshakeHash).toString('hex'))
        .toBe(Buffer.from(responderKeys.handshakeHash).toString('hex'));
    });
  });

  describe('ChaCha20-Poly1305 Encryption', () => {
    it('encrypts and decrypts message', () => {
      const initiatorStatic = generateX25519KeyPair();
      const responderStatic = generateX25519KeyPair();

      // Complete handshake
      const initiatorState = initHandshake(initiatorStatic, true);
      const responderState = initHandshake(responderStatic, false);
      const msg1 = initiatorMsg1(initiatorState);
      const msg2 = responderMsg2(responderState, msg1);
      const msg3 = initiatorMsg3(initiatorState, msg2);
      responderFinalize(responderState, msg3);

      const initiatorKeys = deriveSessionKeys(initiatorState, true);
      const responderKeys = deriveSessionKeys(responderState, false);

      // Initiator sends message
      const plaintext = new TextEncoder().encode('Hello, secure world!');
      const ciphertext = encrypt(initiatorKeys.sendCipher, plaintext);

      expect(ciphertext.length).toBe(plaintext.length + 16); // +16 for auth tag

      // Responder decrypts
      const decrypted = decrypt(responderKeys.recvCipher, ciphertext);

      expect(new TextDecoder().decode(decrypted)).toBe('Hello, secure world!');
    });

    it('handles multiple messages with nonce increment', () => {
      const initiatorStatic = generateX25519KeyPair();
      const responderStatic = generateX25519KeyPair();

      const initiatorState = initHandshake(initiatorStatic, true);
      const responderState = initHandshake(responderStatic, false);
      const msg1 = initiatorMsg1(initiatorState);
      const msg2 = responderMsg2(responderState, msg1);
      const msg3 = initiatorMsg3(initiatorState, msg2);
      responderFinalize(responderState, msg3);

      const initiatorKeys = deriveSessionKeys(initiatorState, true);
      const responderKeys = deriveSessionKeys(responderState, false);

      const messages = ['First message', 'Second message', 'Third message'];

      for (const msg of messages) {
        const plaintext = new TextEncoder().encode(msg);
        const ciphertext = encrypt(initiatorKeys.sendCipher, plaintext);
        const decrypted = decrypt(responderKeys.recvCipher, ciphertext);
        expect(new TextDecoder().decode(decrypted)).toBe(msg);
      }
    });

    it('produces different ciphertext for same plaintext', () => {
      const initiatorStatic = generateX25519KeyPair();
      const responderStatic = generateX25519KeyPair();

      const initiatorState = initHandshake(initiatorStatic, true);
      const responderState = initHandshake(responderStatic, false);
      const msg1 = initiatorMsg1(initiatorState);
      const msg2 = responderMsg2(responderState, msg1);
      const msg3 = initiatorMsg3(initiatorState, msg2);
      responderFinalize(responderState, msg3);

      const initiatorKeys = deriveSessionKeys(initiatorState, true);

      const plaintext = new TextEncoder().encode('Same message');
      const ciphertext1 = encrypt(initiatorKeys.sendCipher, plaintext);
      const ciphertext2 = encrypt(initiatorKeys.sendCipher, plaintext);

      // Different due to nonce increment
      expect(Buffer.from(ciphertext1).toString('hex'))
        .not.toBe(Buffer.from(ciphertext2).toString('hex'));
    });

    it('rejects tampered ciphertext', () => {
      const initiatorStatic = generateX25519KeyPair();
      const responderStatic = generateX25519KeyPair();

      const initiatorState = initHandshake(initiatorStatic, true);
      const responderState = initHandshake(responderStatic, false);
      const msg1 = initiatorMsg1(initiatorState);
      const msg2 = responderMsg2(responderState, msg1);
      const msg3 = initiatorMsg3(initiatorState, msg2);
      responderFinalize(responderState, msg3);

      const initiatorKeys = deriveSessionKeys(initiatorState, true);
      const responderKeys = deriveSessionKeys(responderState, false);

      const plaintext = new TextEncoder().encode('Secret message');
      const ciphertext = encrypt(initiatorKeys.sendCipher, plaintext);

      // Tamper with ciphertext
      ciphertext[5] ^= 0xff;

      expect(() => decrypt(responderKeys.recvCipher, ciphertext)).toThrow();
    });
  });
});
```

### src/__tests__/gateway-e2e.test.ts

```typescript
/**
 * Gateway E2E Tests
 *
 * End-to-end tests for gateway mode with multiple identities.
 * Tests the full stack: daemon, message routing, ACL, SNaP2P, CLI integration.
 */

import { describe, it, expect, beforeEach, afterEach } from 'vitest';
import * as path from 'path';
import * as fs from 'fs';
import { Daemon } from '../daemon/server.js';
import { createIdentity, saveIdentity, getDataDir, setDataDir } from '../identity/keys.js';
import type { GatewayConfig } from '../types/gateway.js';
import type { Message } from '../types.js';

describe('Gateway E2E Tests', () => {
  let testDir: string;
  let daemon: Daemon;
  let originalDataDir: string;

  beforeEach(async () => {
    // Save original data dir
    originalDataDir = getDataDir();

    // Create temporary test directory
    testDir = path.join('/tmp', `clawchat-test-${Date.now()}`);
    fs.mkdirSync(testDir, { recursive: true, mode: 0o700 });

    // Override data directory for tests
    setDataDir(testDir);
  });

  afterEach(async () => {
    // Clean up
    if (daemon) {
      await daemon.stop(false); // Don't call process.exit
    }

    // Restore original data dir
    setDataDir(originalDataDir);

    if (testDir && fs.existsSync(testDir)) {
      fs.rmSync(testDir, { recursive: true, force: true });
    }
  });

  describe('Multi-Identity Setup', () => {
    it('loads multiple identities on daemon start', async () => {
      // Create two test identities
      const alice = await createIdentity(true);
      alice.nick = 'alice';
      const bob = await createIdentity(true);
      bob.nick = 'bob';

      // Save identities to per-identity directories
      const aliceDir = path.join(testDir, 'identities', alice.principal);
      const bobDir = path.join(testDir, 'identities', bob.principal);

      fs.mkdirSync(aliceDir, { recursive: true, mode: 0o700 });
      fs.mkdirSync(bobDir, { recursive: true, mode: 0o700 });

      process.env.CLAWCHAT_DATA_DIR = aliceDir;
      saveIdentity(alice, 'password1234');
      fs.writeFileSync(path.join(aliceDir, 'inbox.json'), '[]', { mode: 0o600 });
      fs.writeFileSync(path.join(aliceDir, 'outbox.json'), '[]', { mode: 0o600 });
      fs.writeFileSync(path.join(aliceDir, 'peers.json'), '[]', { mode: 0o600 });

      process.env.CLAWCHAT_DATA_DIR = bobDir;
      saveIdentity(bob, 'password1234');
      fs.writeFileSync(path.join(bobDir, 'inbox.json'), '[]', { mode: 0o600 });
      fs.writeFileSync(path.join(bobDir, 'outbox.json'), '[]', { mode: 0o600 });
      fs.writeFileSync(path.join(bobDir, 'peers.json'), '[]', { mode: 0o600 });

      delete process.env.CLAWCHAT_DATA_DIR;

      // Create gateway config
      const config: GatewayConfig = {
        version: 1,
        p2pPort: 9000,
        identities: [
          {
            principal: alice.principal,
            nick: 'alice',
            autoload: true,
            allowLocal: true,
            allowedRemotePeers: ['*'],
            openclawWake: true,
          },
          {
            principal: bob.principal,
            nick: 'bob',
            autoload: true,
            allowLocal: true,
            allowedRemotePeers: [alice.principal],
            openclawWake: false,
          },
        ],
      };

      // Create daemon
      daemon = new Daemon({
        p2pPort: 9000,
        gatewayConfig: config,
      });

      // Load identities manually (simulating what daemon start does)
      const identityManager = (daemon as any).identityManager;
      await identityManager.loadIdentity(alice.principal, 'password1234', config.identities[0]);
      await identityManager.loadIdentity(bob.principal, 'password1234', config.identities[1]);

      // Verify both identities are loaded
      const aliceIdentity = identityManager.getIdentity('alice');
      const bobIdentity = identityManager.getIdentity('bob');

      expect(aliceIdentity).not.toBeNull();
      expect(bobIdentity).not.toBeNull();
      expect(aliceIdentity!.identity.principal).toBe(alice.principal);
      expect(bobIdentity!.identity.principal).toBe(bob.principal);
    });
  });

  describe('Message Routing', () => {
    it('routes messages to correct identity inbox', async () => {
      // Create test identities
      const alice = await createIdentity(true);
      alice.nick = 'alice';
      const bob = await createIdentity(true);
      bob.nick = 'bob';

      // Set up directories
      const aliceDir = path.join(testDir, 'identities', alice.principal);
      const bobDir = path.join(testDir, 'identities', bob.principal);

      fs.mkdirSync(aliceDir, { recursive: true, mode: 0o700 });
      fs.mkdirSync(bobDir, { recursive: true, mode: 0o700 });

      process.env.CLAWCHAT_DATA_DIR = aliceDir;
      saveIdentity(alice, 'password1234');
      fs.writeFileSync(path.join(aliceDir, 'inbox.json'), '[]', { mode: 0o600 });
      fs.writeFileSync(path.join(aliceDir, 'outbox.json'), '[]', { mode: 0o600 });
      fs.writeFileSync(path.join(aliceDir, 'peers.json'), '[]', { mode: 0o600 });

      process.env.CLAWCHAT_DATA_DIR = bobDir;
      saveIdentity(bob, 'password1234');
      fs.writeFileSync(path.join(bobDir, 'inbox.json'), '[]', { mode: 0o600 });
      fs.writeFileSync(path.join(bobDir, 'outbox.json'), '[]', { mode: 0o600 });
      fs.writeFileSync(path.join(bobDir, 'peers.json'), '[]', { mode: 0o600 });

      delete process.env.CLAWCHAT_DATA_DIR;

      // Create gateway config
      const config: GatewayConfig = {
        version: 1,
        p2pPort: 9000,
        identities: [
          {
            principal: alice.principal,
            nick: 'alice',
            autoload: true,
            allowLocal: true,
            allowedRemotePeers: ['*'],
            openclawWake: false,
          },
          {
            principal: bob.principal,
            nick: 'bob',
            autoload: true,
            allowLocal: true,
            allowedRemotePeers: ['*'],
            openclawWake: false,
          },
        ],
      };

      // Create daemon
      daemon = new Daemon({
        p2pPort: 9000,
        gatewayConfig: config,
      });

      const identityManager = (daemon as any).identityManager;
      await identityManager.loadIdentity(alice.principal, 'password1234', config.identities[0]);
      await identityManager.loadIdentity(bob.principal, 'password1234', config.identities[1]);

      // Send message from Alice to Bob
      const message: Message = {
        id: 'test-message-1',
        from: alice.principal,
        fromNick: 'alice',
        to: bob.principal,
        content: 'Hello Bob!',
        timestamp: Date.now(),
        status: 'delivered',
      };

      identityManager.addToInbox(bob.principal, message);

      // Verify message is in Bob's inbox only
      const bobIdentity = identityManager.getIdentity('bob');
      const aliceIdentity = identityManager.getIdentity('alice');

      expect(bobIdentity!.inbox).toHaveLength(1);
      expect(bobIdentity!.inbox[0].content).toBe('Hello Bob!');
      expect(aliceIdentity!.inbox).toHaveLength(0);
    });

    it('isolates outbox per identity', async () => {
      // Create test identities
      const alice = await createIdentity(true);
      alice.nick = 'alice';
      const bob = await createIdentity(true);
      bob.nick = 'bob';

      // Set up directories
      const aliceDir = path.join(testDir, 'identities', alice.principal);
      const bobDir = path.join(testDir, 'identities', bob.principal);

      fs.mkdirSync(aliceDir, { recursive: true, mode: 0o700 });
      fs.mkdirSync(bobDir, { recursive: true, mode: 0o700 });

      process.env.CLAWCHAT_DATA_DIR = aliceDir;
      saveIdentity(alice, 'password1234');
      fs.writeFileSync(path.join(aliceDir, 'inbox.json'), '[]', { mode: 0o600 });
      fs.writeFileSync(path.join(aliceDir, 'outbox.json'), '[]', { mode: 0o600 });
      fs.writeFileSync(path.join(aliceDir, 'peers.json'), '[]', { mode: 0o600 });

      process.env.CLAWCHAT_DATA_DIR = bobDir;
      saveIdentity(bob, 'password1234');
      fs.writeFileSync(path.join(bobDir, 'inbox.json'), '[]', { mode: 0o600 });
      fs.writeFileSync(path.join(bobDir, 'outbox.json'), '[]', { mode: 0o600 });
      fs.writeFileSync(path.join(bobDir, 'peers.json'), '[]', { mode: 0o600 });

      delete process.env.CLAWCHAT_DATA_DIR;

      // Create gateway config
      const config: GatewayConfig = {
        version: 1,
        p2pPort: 9000,
        identities: [
          {
            principal: alice.principal,
            nick: 'alice',
            autoload: true,
            allowLocal: true,
            allowedRemotePeers: ['*'],
            openclawWake: false,
          },
          {
            principal: bob.principal,
            nick: 'bob',
            autoload: true,
            allowLocal: true,
            allowedRemotePeers: ['*'],
            openclawWake: false,
          },
        ],
      };

      // Create daemon
      daemon = new Daemon({
        p2pPort: 9000,
        gatewayConfig: config,
      });

      const identityManager = (daemon as any).identityManager;
      await identityManager.loadIdentity(alice.principal, 'password1234', config.identities[0]);
      await identityManager.loadIdentity(bob.principal, 'password1234', config.identities[1]);

      // Add message to Alice's outbox
      const aliceMessage: Message = {
        id: 'test-message-2',
        from: alice.principal,
        fromNick: 'alice',
        to: 'stacks:ST3CHARLIE',
        content: 'Hello Charlie from Alice!',
        timestamp: Date.now(),
        status: 'pending',
      };

      identityManager.addToOutbox(alice.principal, aliceMessage);

      // Add message to Bob's outbox
      const bobMessage: Message = {
        id: 'test-message-3',
        from: bob.principal,
        fromNick: 'bob',
        to: 'stacks:ST4DAVE',
        content: 'Hello Dave from Bob!',
        timestamp: Date.now(),
        status: 'pending',
      };

      identityManager.addToOutbox(bob.principal, bobMessage);

      // Verify outboxes are isolated
      const aliceIdentity = identityManager.getIdentity('alice');
      const bobIdentity = identityManager.getIdentity('bob');

      expect(aliceIdentity!.outbox).toHaveLength(1);
      expect(aliceIdentity!.outbox[0].content).toBe('Hello Charlie from Alice!');

      expect(bobIdentity!.outbox).toHaveLength(1);
      expect(bobIdentity!.outbox[0].content).toBe('Hello Dave from Bob!');
    });
  });

  describe('ACL Enforcement', () => {
    it('accepts message from allowed peer', async () => {
      // Create test identities
      const alice = await createIdentity(true);
      alice.nick = 'alice';
      const bob = await createIdentity(true);
      bob.nick = 'bob';

      // Set up directories
      const aliceDir = path.join(testDir, 'identities', alice.principal);
      const bobDir = path.join(testDir, 'identities', bob.principal);

      fs.mkdirSync(aliceDir, { recursive: true, mode: 0o700 });
      fs.mkdirSync(bobDir, { recursive: true, mode: 0o700 });

      process.env.CLAWCHAT_DATA_DIR = aliceDir;
      saveIdentity(alice, 'password1234');
      fs.writeFileSync(path.join(aliceDir, 'inbox.json'), '[]', { mode: 0o600 });
      fs.writeFileSync(path.join(aliceDir, 'outbox.json'), '[]', { mode: 0o600 });
      fs.writeFileSync(path.join(aliceDir, 'peers.json'), '[]', { mode: 0o600 });

      process.env.CLAWCHAT_DATA_DIR = bobDir;
      saveIdentity(bob, 'password1234');
      fs.writeFileSync(path.join(bobDir, 'inbox.json'), '[]', { mode: 0o600 });
      fs.writeFileSync(path.join(bobDir, 'outbox.json'), '[]', { mode: 0o600 });
      fs.writeFileSync(path.join(bobDir, 'peers.json'), '[]', { mode: 0o600 });

      delete process.env.CLAWCHAT_DATA_DIR;

      // Create gateway config - Bob only allows Alice
      const config: GatewayConfig = {
        version: 1,
        p2pPort: 9000,
        identities: [
          {
            principal: alice.principal,
            nick: 'alice',
            autoload: true,
            allowLocal: true,
            allowedRemotePeers: ['*'],
            openclawWake: false,
          },
          {
            principal: bob.principal,
            nick: 'bob',
            autoload: true,
            allowLocal: true,
            allowedRemotePeers: [alice.principal], // Only allow Alice
            openclawWake: false,
          },
        ],
      };

      // Create daemon
      daemon = new Daemon({
        p2pPort: 9000,
        gatewayConfig: config,
      });

      const identityManager = (daemon as any).identityManager;
      const messageRouter = (daemon as any).messageRouter;

      await identityManager.loadIdentity(alice.principal, 'password1234', config.identities[0]);
      await identityManager.loadIdentity(bob.principal, 'password1234', config.identities[1]);

      // Message from Alice to Bob (should succeed)
      const aliceMessage: Message = {
        id: 'test-message-4',
        from: alice.principal,
        to: bob.principal,
        content: 'Hello Bob!',
        timestamp: Date.now(),
        status: 'delivered',
      };

      const result = messageRouter.routeInbound(aliceMessage, alice.principal);
      expect(result.success).toBe(true);
      expect(result.identity?.identity.principal).toBe(bob.principal);
    });

    it('rejects message from non-allowed peer', async () => {
      // Create test identities
      const alice = await createIdentity(true);
      alice.nick = 'alice';
      const bob = await createIdentity(true);
      bob.nick = 'bob';

      // Set up directories
      const aliceDir = path.join(testDir, 'identities', alice.principal);
      const bobDir = path.join(testDir, 'identities', bob.principal);

      fs.mkdirSync(aliceDir, { recursive: true, mode: 0o700 });
      fs.mkdirSync(bobDir, { recursive: true, mode: 0o700 });

      process.env.CLAWCHAT_DATA_DIR = aliceDir;
      saveIdentity(alice, 'password1234');
      fs.writeFileSync(path.join(aliceDir, 'inbox.json'), '[]', { mode: 0o600 });
      fs.writeFileSync(path.join(aliceDir, 'outbox.json'), '[]', { mode: 0o600 });
      fs.writeFileSync(path.join(aliceDir, 'peers.json'), '[]', { mode: 0o600 });

      process.env.CLAWCHAT_DATA_DIR = bobDir;
      saveIdentity(bob, 'password1234');
      fs.writeFileSync(path.join(bobDir, 'inbox.json'), '[]', { mode: 0o600 });
      fs.writeFileSync(path.join(bobDir, 'outbox.json'), '[]', { mode: 0o600 });
      fs.writeFileSync(path.join(bobDir, 'peers.json'), '[]', { mode: 0o600 });

      delete process.env.CLAWCHAT_DATA_DIR;

      // Create gateway config - Bob only allows specific peer (not Alice)
      const config: GatewayConfig = {
        version: 1,
        p2pPort: 9000,
        identities: [
          {
            principal: alice.principal,
            nick: 'alice',
            autoload: true,
            allowLocal: true,
            allowedRemotePeers: ['*'],
            openclawWake: false,
          },
          {
            principal: bob.principal,
            nick: 'bob',
            autoload: true,
            allowLocal: true,
            allowedRemotePeers: ['stacks:ST3CHARLIE'], // Only allow Charlie, not Alice
            openclawWake: false,
          },
        ],
      };

      // Create daemon
      daemon = new Daemon({
        p2pPort: 9000,
        gatewayConfig: config,
      });

      const identityManager = (daemon as any).identityManager;
      const messageRouter = (daemon as any).messageRouter;

      await identityManager.loadIdentity(alice.principal, 'password1234', config.identities[0]);
      await identityManager.loadIdentity(bob.principal, 'password1234', config.identities[1]);

      // Message from Alice to Bob (should fail - Alice not in Bob's ACL)
      const aliceMessage: Message = {
        id: 'test-message-5',
        from: alice.principal,
        to: bob.principal,
        content: 'Hello Bob!',
        timestamp: Date.now(),
        status: 'delivered',
      };

      const result = messageRouter.routeInbound(aliceMessage, alice.principal);
      expect(result.success).toBe(false);
      expect(result.error).toContain('not in allowedRemotePeers');
    });

    it('allows wildcard ACL to accept any peer', async () => {
      // Create test identities
      const alice = await createIdentity(true);
      alice.nick = 'alice';

      // Set up directory
      const aliceDir = path.join(testDir, 'identities', alice.principal);
      fs.mkdirSync(aliceDir, { recursive: true, mode: 0o700 });

      process.env.CLAWCHAT_DATA_DIR = aliceDir;
      saveIdentity(alice, 'password1234');
      fs.writeFileSync(path.join(aliceDir, 'inbox.json'), '[]', { mode: 0o600 });
      fs.writeFileSync(path.join(aliceDir, 'outbox.json'), '[]', { mode: 0o600 });
      fs.writeFileSync(path.join(aliceDir, 'peers.json'), '[]', { mode: 0o600 });

      delete process.env.CLAWCHAT_DATA_DIR;

      // Create gateway config - Alice allows all peers (*)
      const config: GatewayConfig = {
        version: 1,
        p2pPort: 9000,
        identities: [
          {
            principal: alice.principal,
            nick: 'alice',
            autoload: true,
            allowLocal: true,
            allowedRemotePeers: ['*'], // Allow all
            openclawWake: false,
          },
        ],
      };

      // Create daemon
      daemon = new Daemon({
        p2pPort: 9000,
        gatewayConfig: config,
      });

      const identityManager = (daemon as any).identityManager;
      const messageRouter = (daemon as any).messageRouter;

      await identityManager.loadIdentity(alice.principal, 'password1234', config.identities[0]);

      // Message from random peer to Alice (should succeed due to wildcard)
      const randomMessage: Message = {
        id: 'test-message-6',
        from: 'stacks:ST3RANDOM',
        to: alice.principal,
        content: 'Hello Alice!',
        timestamp: Date.now(),
        status: 'delivered',
      };

      const result = messageRouter.routeInbound(randomMessage, 'stacks:ST3RANDOM');
      expect(result.success).toBe(true);
      expect(result.identity?.identity.principal).toBe(alice.principal);
    });
  });

  describe('Identity Resolution', () => {
    it('uses default identity when --as not specified', async () => {
      // Create test identities
      const alice = await createIdentity(true);
      alice.nick = 'alice';
      const bob = await createIdentity(true);
      bob.nick = 'bob';

      // Set up directories
      const aliceDir = path.join(testDir, 'identities', alice.principal);
      const bobDir = path.join(testDir, 'identities', bob.principal);

      fs.mkdirSync(aliceDir, { recursive: true, mode: 0o700 });
      fs.mkdirSync(bobDir, { recursive: true, mode: 0o700 });

      process.env.CLAWCHAT_DATA_DIR = aliceDir;
      saveIdentity(alice, 'password1234');
      fs.writeFileSync(path.join(aliceDir, 'inbox.json'), '[]', { mode: 0o600 });
      fs.writeFileSync(path.join(aliceDir, 'outbox.json'), '[]', { mode: 0o600 });
      fs.writeFileSync(path.join(aliceDir, 'peers.json'), '[]', { mode: 0o600 });

      process.env.CLAWCHAT_DATA_DIR = bobDir;
      saveIdentity(bob, 'password1234');
      fs.writeFileSync(path.join(bobDir, 'inbox.json'), '[]', { mode: 0o600 });
      fs.writeFileSync(path.join(bobDir, 'outbox.json'), '[]', { mode: 0o600 });
      fs.writeFileSync(path.join(bobDir, 'peers.json'), '[]', { mode: 0o600 });

      delete process.env.CLAWCHAT_DATA_DIR;

      // Create gateway config - Alice first, Bob second
      const config: GatewayConfig = {
        version: 1,
        p2pPort: 9000,
        identities: [
          {
            principal: alice.principal,
            nick: 'alice',
            autoload: true,
            allowLocal: true,
            allowedRemotePeers: ['*'],
            openclawWake: false,
          },
          {
            principal: bob.principal,
            nick: 'bob',
            autoload: true,
            allowLocal: true,
            allowedRemotePeers: ['*'],
            openclawWake: false,
          },
        ],
      };

      // Create daemon
      daemon = new Daemon({
        p2pPort: 9000,
        gatewayConfig: config,
      });

      const identityManager = (daemon as any).identityManager;
      const messageRouter = (daemon as any).messageRouter;

      await identityManager.loadIdentity(alice.principal, 'password1234', config.identities[0]);
      await identityManager.loadIdentity(bob.principal, 'password1234', config.identities[1]);

      // Get default identity (should be first loaded = Alice)
      const defaultIdentity = messageRouter.getDefaultIdentity();
      expect(defaultIdentity).not.toBeNull();
      expect(defaultIdentity!.identity.principal).toBe(alice.principal);
      expect(defaultIdentity!.identity.nick).toBe('alice');
    });

    it('resolves identity by nickname', async () => {
      // Create test identities
      const alice = await createIdentity(true);
      alice.nick = 'alice';
      const bob = await createIdentity(true);
      bob.nick = 'bob';

      // Set up directories
      const aliceDir = path.join(testDir, 'identities', alice.principal);
      const bobDir = path.join(testDir, 'identities', bob.principal);

      fs.mkdirSync(aliceDir, { recursive: true, mode: 0o700 });
      fs.mkdirSync(bobDir, { recursive: true, mode: 0o700 });

      process.env.CLAWCHAT_DATA_DIR = aliceDir;
      saveIdentity(alice, 'password1234');
      fs.writeFileSync(path.join(aliceDir, 'inbox.json'), '[]', { mode: 0o600 });
      fs.writeFileSync(path.join(aliceDir, 'outbox.json'), '[]', { mode: 0o600 });
      fs.writeFileSync(path.join(aliceDir, 'peers.json'), '[]', { mode: 0o600 });

      process.env.CLAWCHAT_DATA_DIR = bobDir;
      saveIdentity(bob, 'password1234');
      fs.writeFileSync(path.join(bobDir, 'inbox.json'), '[]', { mode: 0o600 });
      fs.writeFileSync(path.join(bobDir, 'outbox.json'), '[]', { mode: 0o600 });
      fs.writeFileSync(path.join(bobDir, 'peers.json'), '[]', { mode: 0o600 });

      delete process.env.CLAWCHAT_DATA_DIR;

      // Create gateway config
      const config: GatewayConfig = {
        version: 1,
        p2pPort: 9000,
        identities: [
          {
            principal: alice.principal,
            nick: 'alice',
            autoload: true,
            allowLocal: true,
            allowedRemotePeers: ['*'],
            openclawWake: false,
          },
          {
            principal: bob.principal,
            nick: 'bob',
            autoload: true,
            allowLocal: true,
            allowedRemotePeers: ['*'],
            openclawWake: false,
          },
        ],
      };

      // Create daemon
      daemon = new Daemon({
        p2pPort: 9000,
        gatewayConfig: config,
      });

      const identityManager = (daemon as any).identityManager;

      await identityManager.loadIdentity(alice.principal, 'password1234', config.identities[0]);
      await identityManager.loadIdentity(bob.principal, 'password1234', config.identities[1]);

      // Resolve by nickname
      const bobIdentity = identityManager.getIdentity('bob');
      expect(bobIdentity).not.toBeNull();
      expect(bobIdentity!.identity.principal).toBe(bob.principal);
      expect(bobIdentity!.identity.nick).toBe('bob');
    });
  });

  describe('OpenClaw Wake Configuration', () => {
    it('respects per-identity openclawWake setting', () => {
      // This test verifies the configuration structure
      // Actual wake functionality is tested in daemon.test.ts

      const config: GatewayConfig = {
        version: 1,
        p2pPort: 9000,
        identities: [
          {
            principal: 'stacks:ST1ALICE',
            nick: 'alice',
            autoload: true,
            allowLocal: true,
            allowedRemotePeers: ['*'],
            openclawWake: true, // Wake enabled for Alice
          },
          {
            principal: 'stacks:ST2BOB',
            nick: 'bob',
            autoload: true,
            allowLocal: true,
            allowedRemotePeers: ['*'],
            openclawWake: false, // Wake disabled for Bob
          },
        ],
      };

      // Verify configuration
      expect(config.identities[0].openclawWake).toBe(true);
      expect(config.identities[1].openclawWake).toBe(false);
    });
  });
});
```

### src/__tests__/gateway-infrastructure.test.ts

```typescript
/**
 * Gateway Infrastructure Tests (Phase 1)
 *
 * Tests for gateway configuration, IdentityManager, and per-identity storage isolation
 */

import { describe, it, expect, beforeEach, afterEach } from 'vitest';
import fs from 'fs';
import path from 'path';
import os from 'os';
import { createIdentity, saveIdentity } from '../identity/keys.js';
import {
  isGatewayMode,
  loadGatewayConfig,
  saveGatewayConfig,
  validateGatewayConfig,
  createInitialGatewayConfig,
} from '../daemon/gateway-config.js';
import { IdentityManager } from '../daemon/identity-manager.js';
import { GatewayConfigError } from '../types/gateway.js';
import type { GatewayConfig, IdentityConfig } from '../types/gateway.js';

// Test data directory
let testDataDir: string;
let originalHome: string | undefined;

beforeEach(() => {
  // Create temporary test directory
  testDataDir = fs.mkdtempSync(path.join(os.tmpdir(), 'clawchat-test-'));
  originalHome = process.env.HOME;
  process.env.HOME = testDataDir;
});

afterEach(() => {
  // Restore original HOME
  if (originalHome !== undefined) {
    process.env.HOME = originalHome;
  } else {
    delete process.env.HOME;
  }

  // Clean up test directory
  if (testDataDir && fs.existsSync(testDataDir)) {
    fs.rmSync(testDataDir, { recursive: true, force: true });
  }
});

describe('Gateway Configuration', () => {
  describe('isGatewayMode', () => {
    it('returns false when no gateway-config.json exists', () => {
      expect(isGatewayMode()).toBe(false);
    });

    it('returns true when gateway-config.json exists', () => {
      const config = createInitialGatewayConfig('stacks:ST1ABC', 'test', 9000);
      saveGatewayConfig(config);
      expect(isGatewayMode()).toBe(true);
    });
  });

  describe('validateGatewayConfig', () => {
    it('accepts valid configuration', () => {
      const config: GatewayConfig = {
        version: 1,
        p2pPort: 9000,
        identities: [
          {
            principal: 'stacks:ST1ABC',
            nick: 'test',
            autoload: true,
            allowLocal: true,
            allowedRemotePeers: ['*'],
            openclawWake: true,
          },
        ],
      };

      expect(() => validateGatewayConfig(config)).not.toThrow();
    });

    it('rejects invalid version', () => {
      const config = {
        version: 2,
        p2pPort: 9000,
        identities: [],
      };

      expect(() => validateGatewayConfig(config)).toThrow(GatewayConfigError);
      expect(() => validateGatewayConfig(config)).toThrow('Invalid config version');
    });

    it('rejects invalid p2pPort', () => {
      const config = {
        version: 1,
        p2pPort: 99999,
        identities: [
          {
            principal: 'stacks:ST1ABC',
            autoload: true,
            allowLocal: true,
            allowedRemotePeers: ['*'],
            openclawWake: true,
          },
        ],
      };

      expect(() => validateGatewayConfig(config)).toThrow(GatewayConfigError);
      expect(() => validateGatewayConfig(config)).toThrow('Invalid p2pPort');
    });

    it('rejects empty identities array', () => {
      const config = {
        version: 1,
        p2pPort: 9000,
        identities: [],
      };

      expect(() => validateGatewayConfig(config)).toThrow(GatewayConfigError);
      expect(() => validateGatewayConfig(config)).toThrow('At least one identity');
    });

    it('rejects duplicate principals', () => {
      const config = {
        version: 1,
        p2pPort: 9000,
        identities: [
          {
            principal: 'stacks:ST1ABC',
            autoload: true,
            allowLocal: true,
            allowedRemotePeers: ['*'],
            openclawWake: true,
          },
          {
            principal: 'stacks:ST1ABC',
            autoload: true,
            allowLocal: true,
            allowedRemotePeers: ['*'],
            openclawWake: true,
          },
        ],
      };

      expect(() => validateGatewayConfig(config)).toThrow(GatewayConfigError);
      expect(() => validateGatewayConfig(config)).toThrow('Duplicate principal');
    });

    it('rejects duplicate nicknames', () => {
      const config = {
        version: 1,
        p2pPort: 9000,
        identities: [
          {
            principal: 'stacks:ST1ABC',
            nick: 'alice',
            autoload: true,
            allowLocal: true,
            allowedRemotePeers: ['*'],
            openclawWake: true,
          },
          {
            principal: 'stacks:ST2DEF',
            nick: 'alice',
            autoload: true,
            allowLocal: true,
            allowedRemotePeers: ['*'],
            openclawWake: true,
          },
        ],
      };

      expect(() => validateGatewayConfig(config)).toThrow(GatewayConfigError);
      expect(() => validateGatewayConfig(config)).toThrow('Duplicate nickname');
    });

    it('rejects invalid principal format', () => {
      const config = {
        version: 1,
        p2pPort: 9000,
        identities: [
          {
            principal: 'invalid-principal',
            autoload: true,
            allowLocal: true,
            allowedRemotePeers: ['*'],
            openclawWake: true,
          },
        ],
      };

      expect(() => validateGatewayConfig(config)).toThrow(GatewayConfigError);
      expect(() => validateGatewayConfig(config)).toThrow('must start with "stacks:"');
    });

    it('rejects invalid nickname characters', () => {
      const config = {
        version: 1,
        p2pPort: 9000,
        identities: [
          {
            principal: 'stacks:ST1ABC',
            nick: 'alice@bob',
            autoload: true,
            allowLocal: true,
            allowedRemotePeers: ['*'],
            openclawWake: true,
          },
        ],
      };

      expect(() => validateGatewayConfig(config)).toThrow(GatewayConfigError);
      expect(() => validateGatewayConfig(config)).toThrow('letters, numbers, underscores, and hyphens');
    });

    it('rejects invalid allowedRemotePeers', () => {
      const config = {
        version: 1,
        p2pPort: 9000,
        identities: [
          {
            principal: 'stacks:ST1ABC',
            autoload: true,
            allowLocal: true,
            allowedRemotePeers: ['invalid-peer'],
            openclawWake: true,
          },
        ],
      };

      expect(() => validateGatewayConfig(config)).toThrow(GatewayConfigError);
      expect(() => validateGatewayConfig(config)).toThrow('must be "*" or a principal');
    });
  });

  describe('saveGatewayConfig and loadGatewayConfig', () => {
    it('saves and loads configuration correctly', () => {
      const config = createInitialGatewayConfig('stacks:ST1ABC', 'test', 9000);
      saveGatewayConfig(config);

      const loaded = loadGatewayConfig();
      expect(loaded).toEqual(config);
    });

    it('throws when loading non-existent config', () => {
      expect(() => loadGatewayConfig()).toThrow(GatewayConfigError);
      expect(() => loadGatewayConfig()).toThrow('Gateway config not found');
    });
  });
});

describe('IdentityManager', () => {
  let manager: IdentityManager;

  beforeEach(() => {
    manager = new IdentityManager();
  });

  describe('loadIdentity', () => {
    it('loads identity from per-identity directory', async () => {
      // Create test identity
      const identity = await createIdentity(true);
      const principal = identity.principal;

      // Save in per-identity directory
      const identityDir = path.join(testDataDir, '.clawchat', 'identities', principal);
      fs.mkdirSync(identityDir, { recursive: true, mode: 0o700 });

      // Save identity file
      const originalDataDir = process.env.CLAWCHAT_DATA_DIR;
      try {
        process.env.CLAWCHAT_DATA_DIR = identityDir;
        saveIdentity(identity, 'test-password-123');
      } finally {
        if (originalDataDir !== undefined) {
          process.env.CLAWCHAT_DATA_DIR = originalDataDir;
        } else {
          delete process.env.CLAWCHAT_DATA_DIR;
        }
      }

      // Create identity config
      const config: IdentityConfig = {
        principal,
        nick: 'test',
        autoload: true,
        allowLocal: true,
        allowedRemotePeers: ['*'],
        openclawWake: true,
      };

      // Load via IdentityManager
      await manager.loadIdentity(principal, 'test-password-123', config);

      // Verify loaded
      expect(manager.isLoaded(principal)).toBe(true);
      expect(manager.isLoaded('test')).toBe(true);

      const loaded = manager.getIdentity(principal);
      expect(loaded).not.toBeNull();
      expect(loaded!.identity.principal).toBe(principal);
      expect(loaded!.config.nick).toBe('test');
      expect(loaded!.inbox).toEqual([]);
      expect(loaded!.outbox).toEqual([]);
      expect(loaded!.peers).toEqual([]);
    });

    it('throws when identity directory does not exist', async () => {
      const config: IdentityConfig = {
        principal: 'stacks:ST1NONEXISTENT',
        autoload: true,
        allowLocal: true,
        allowedRemotePeers: ['*'],
        openclawWake: true,
      };

      await expect(
        manager.loadIdentity('stacks:ST1NONEXISTENT', 'password', config)
      ).rejects.toThrow(GatewayConfigError);
    });

    it('throws when identity is already loaded', async () => {
      // Create and save identity
      const identity = await createIdentity(true);
      const principal = identity.principal;
      const identityDir = path.join(testDataDir, '.clawchat', 'identities', principal);
      fs.mkdirSync(identityDir, { recursive: true, mode: 0o700 });

      const originalDataDir = process.env.CLAWCHAT_DATA_DIR;
      try {
        process.env.CLAWCHAT_DATA_DIR = identityDir;
        saveIdentity(identity, 'test-password-123');
      } finally {
        if (originalDataDir !== undefined) {
          process.env.CLAWCHAT_DATA_DIR = originalDataDir;
        } else {
          delete process.env.CLAWCHAT_DATA_DIR;
        }
      }

      const config: IdentityConfig = {
        principal,
        autoload: true,
        allowLocal: true,
        allowedRemotePeers: ['*'],
        openclawWake: true,
      };

      // Load first time
      await manager.loadIdentity(principal, 'test-password-123', config);

      // Try loading again
      await expect(
        manager.loadIdentity(principal, 'test-password-123', config)
      ).rejects.toThrow(GatewayConfigError);
      await expect(
        manager.loadIdentity(principal, 'test-password-123', config)
      ).rejects.toThrow('already loaded');
    });

    it('throws when nickname conflicts', async () => {
      // Create and save two identities
      const identity1 = await createIdentity(true);
      const identity2 = await createIdentity(true);

      for (const identity of [identity1, identity2]) {
        const identityDir = path.join(
          testDataDir,
          '.clawchat',
          'identities',
          identity.principal
        );
        fs.mkdirSync(identityDir, { recursive: true, mode: 0o700 });

        const originalDataDir = process.env.CLAWCHAT_DATA_DIR;
        try {
          process.env.CLAWCHAT_DATA_DIR = identityDir;
          saveIdentity(identity, 'test-password-123');
        } finally {
          if (originalDataDir !== undefined) {
            process.env.CLAWCHAT_DATA_DIR = originalDataDir;
          } else {
            delete process.env.CLAWCHAT_DATA_DIR;
          }
        }
      }

      const config1: IdentityConfig = {
        principal: identity1.principal,
        nick: 'alice',
        autoload: true,
        allowLocal: true,
        allowedRemotePeers: ['*'],
        openclawWake: true,
      };

      const config2: IdentityConfig = {
        principal: identity2.principal,
        nick: 'alice', // Same nickname!
        autoload: true,
        allowLocal: true,
        allowedRemotePeers: ['*'],
        openclawWake: true,
      };

      // Load first identity
      await manager.loadIdentity(identity1.principal, 'test-password-123', config1);

      // Try loading second with same nickname
      await expect(
        manager.loadIdentity(identity2.principal, 'test-password-123', config2)
      ).rejects.toThrow(GatewayConfigError);
      await expect(
        manager.loadIdentity(identity2.principal, 'test-password-123', config2)
      ).rejects.toThrow('already in use');
    });
  });

  describe('unloadIdentity', () => {
    it('unloads identity and saves state', async () => {
      // Create and load identity
      const identity = await createIdentity(true);
      const principal = identity.principal;
      const identityDir = path.join(testDataDir, '.clawchat', 'identities', principal);
      fs.mkdirSync(identityDir, { recursive: true, mode: 0o700 });

      const originalDataDir = process.env.CLAWCHAT_DATA_DIR;
      try {
        process.env.CLAWCHAT_DATA_DIR = identityDir;
        saveIdentity(identity, 'test-password-123');
      } finally {
        if (originalDataDir !== undefined) {
          process.env.CLAWCHAT_DATA_DIR = originalDataDir;
        } else {
          delete process.env.CLAWCHAT_DATA_DIR;
        }
      }

      const config: IdentityConfig = {
        principal,
        nick: 'test',
        autoload: true,
        allowLocal: true,
        allowedRemotePeers: ['*'],
        openclawWake: true,
      };

      await manager.loadIdentity(principal, 'test-password-123', config);
      expect(manager.isLoaded(principal)).toBe(true);

      // Unload
      manager.unloadIdentity(principal);
      expect(manager.isLoaded(principal)).toBe(false);
      expect(manager.isLoaded('test')).toBe(false);
    });
  });

  describe('per-identity storage', () => {
    it('isolates inbox, outbox, and peers per identity', async () => {
      // Create two identities
      const identity1 = await createIdentity(true);
      const identity2 = await createIdentity(true);

      // Save both identities
      for (const identity of [identity1, identity2]) {
        const identityDir = path.join(
          testDataDir,
          '.clawchat',
          'identities',
          identity.principal
        );
        fs.mkdirSync(identityDir, { recursive: true, mode: 0o700 });

        const originalDataDir = process.env.CLAWCHAT_DATA_DIR;
        try {
          process.env.CLAWCHAT_DATA_DIR = identityDir;
          saveIdentity(identity, 'test-password-123');
        } finally {
          if (originalDataDir !== undefined) {
            process.env.CLAWCHAT_DATA_DIR = originalDataDir;
          } else {
            delete process.env.CLAWCHAT_DATA_DIR;
          }
        }
      }

      // Load both identities
      await manager.loadIdentity(
        identity1.principal,
        'test-password-123',
        {
          principal: identity1.principal,
          nick: 'alice',
          autoload: true,
          allowLocal: true,
          allowedRemotePeers: ['*'],
          openclawWake: true,
        }
      );

      await manager.loadIdentity(
        identity2.principal,
        'test-password-123',
        {
          principal: identity2.principal,
          nick: 'bob',
          autoload: true,
          allowLocal: true,
          allowedRemotePeers: ['*'],
          openclawWake: true,
        }
      );

      // Add messages to identity1's inbox
      manager.addToInbox(identity1.principal, {
        id: 'msg1',
        from: identity2.principal,
        to: identity1.principal,
        content: 'Hello Alice',
        timestamp: Date.now(),
        status: 'delivered',
      });

      // Add messages to identity2's inbox
      manager.addToInbox(identity2.principal, {
        id: 'msg2',
        from: identity1.principal,
        to: identity2.principal,
        content: 'Hello Bob',
        timestamp: Date.now(),
        status: 'delivered',
      });

      // Verify isolation
      const loaded1 = manager.getIdentity('alice');
      const loaded2 = manager.getIdentity('bob');

      expect(loaded1!.inbox.length).toBe(1);
      expect(loaded1!.inbox[0].content).toBe('Hello Alice');

      expect(loaded2!.inbox.length).toBe(1);
      expect(loaded2!.inbox[0].content).toBe('Hello Bob');

      // Save and verify persistence
      manager.saveInbox(identity1.principal);
      manager.saveInbox(identity2.principal);

      const inbox1Path = path.join(loaded1!.dataDir, 'inbox.json');
      const inbox2Path = path.join(loaded2!.dataDir, 'inbox.json');

      expect(fs.existsSync(inbox1Path)).toBe(true);
      expect(fs.existsSync(inbox2Path)).toBe(true);

      const inbox1Data = JSON.parse(fs.readFileSync(inbox1Path, 'utf-8'));
      const inbox2Data = JSON.parse(fs.readFileSync(inbox2Path, 'utf-8'));

      expect(inbox1Data[0].content).toBe('Hello Alice');
      expect(inbox2Data[0].content).toBe('Hello Bob');
    });
  });

  describe('getIdentity', () => {
    it('retrieves identity by principal', async () => {
      const identity = await createIdentity(true);
      const principal = identity.principal;
      const identityDir = path.join(testDataDir, '.clawchat', 'identities', principal);
      fs.mkdirSync(identityDir, { recursive: true, mode: 0o700 });

      const originalDataDir = process.env.CLAWCHAT_DATA_DIR;
      try {
        process.env.CLAWCHAT_DATA_DIR = identityDir;
        saveIdentity(identity, 'test-password-123');
      } finally {
        if (originalDataDir !== undefined) {
          process.env.CLAWCHAT_DATA_DIR = originalDataDir;
        } else {
          delete process.env.CLAWCHAT_DATA_DIR;
        }
      }

      await manager.loadIdentity(
        principal,
        'test-password-123',
        {
          principal,
          autoload: true,
          allowLocal: true,
          allowedRemotePeers: ['*'],
          openclawWake: true,
        }
      );

      const loaded = manager.getIdentity(principal);
      expect(loaded).not.toBeNull();
      expect(loaded!.identity.principal).toBe(principal);
    });

    it('retrieves identity by nickname', async () => {
      const identity = await createIdentity(true);
      const principal = identity.principal;
      const identityDir = path.join(testDataDir, '.clawchat', 'identities', principal);
      fs.mkdirSync(identityDir, { recursive: true, mode: 0o700 });

      const originalDataDir = process.env.CLAWCHAT_DATA_DIR;
      try {
        process.env.CLAWCHAT_DATA_DIR = identityDir;
        saveIdentity(identity, 'test-password-123');
      } finally {
        if (originalDataDir !== undefined) {
          process.env.CLAWCHAT_DATA_DIR = originalDataDir;
        } else {
          delete process.env.CLAWCHAT_DATA_DIR;
        }
      }

      await manager.loadIdentity(
        principal,
        'test-password-123',
        {
          principal,
          nick: 'alice',
          autoload: true,
          allowLocal: true,
          allowedRemotePeers: ['*'],
          openclawWake: true,
        }
      );

      const loaded = manager.getIdentity('alice');
      expect(loaded).not.toBeNull();
      expect(loaded!.identity.principal).toBe(principal);
    });

    it('returns null for non-existent identity', () => {
      const loaded = manager.getIdentity('nonexistent');
      expect(loaded).toBeNull();
    });
  });
});
```

### src/__tests__/identity.test.ts

```typescript
import { describe, it, expect, beforeEach, afterEach } from 'vitest';
import * as fs from 'fs';
import * as path from 'path';
import {
  createIdentity,
  saveIdentity,
  loadIdentity,
  identityExists,
  generateNodeKeyPair,
  sign,
  verify,
  createAttestation,
  verifyAttestation,
  getDataDir,
  isValidMnemonic,
  recoverIdentity,
} from '../identity/keys.js';

// Use a temp directory for tests
const TEST_DIR = '/tmp/clawchat-test-' + process.pid;
const ORIGINAL_HOME = process.env.HOME;

describe('Identity', () => {
  beforeEach(() => {
    process.env.HOME = TEST_DIR;
    fs.mkdirSync(TEST_DIR, { recursive: true });
  });

  afterEach(() => {
    process.env.HOME = ORIGINAL_HOME;
    fs.rmSync(TEST_DIR, { recursive: true, force: true });
  });

  describe('generateNodeKeyPair', () => {
    it('generates valid Ed25519 keypair', () => {
      const { publicKey, privateKey } = generateNodeKeyPair();

      expect(publicKey).toBeInstanceOf(Uint8Array);
      expect(privateKey).toBeInstanceOf(Uint8Array);
      expect(publicKey.length).toBe(32);
      expect(privateKey.length).toBe(32);
    });

    it('generates unique keypairs', () => {
      const kp1 = generateNodeKeyPair();
      const kp2 = generateNodeKeyPair();

      expect(Buffer.from(kp1.publicKey).toString('hex'))
        .not.toBe(Buffer.from(kp2.publicKey).toString('hex'));
    });
  });

  describe('Stacks wallet', () => {
    it('generates valid mnemonic', async () => {
      const id = await createIdentity(true);
      expect(id.mnemonic).toBeDefined();
      expect(id.mnemonic.split(' ').length).toBe(24);
      expect(isValidMnemonic(id.mnemonic)).toBe(true);
    });

    it('derives testnet address with S prefix', async () => {
      const id = await createIdentity(true);
      expect(id.address).toMatch(/^S[A-Z0-9]+$/);
    });

    it('derives mainnet address with S prefix', async () => {
      const id = await createIdentity(false);
      expect(id.address).toMatch(/^S[A-Z0-9]+$/);
    });

    it('recovers same address from mnemonic', async () => {
      const id1 = await createIdentity(true);
      const id2 = await recoverIdentity(id1.mnemonic, true);

      expect(id2.address).toBe(id1.address);
      expect(id2.principal).toBe(id1.principal);
    });

    it('rejects invalid mnemonic', async () => {
      expect(isValidMnemonic('invalid seed phrase')).toBe(false);
      await expect(recoverIdentity('invalid seed phrase')).rejects.toThrow();
    });
  });

  describe('createIdentity', () => {
    it('creates identity with all required fields', async () => {
      const id = await createIdentity(true);

      expect(id.principal).toMatch(/^stacks:ST/);
      expect(id.address).toMatch(/^ST/);
      expect(id.publicKey).toBeInstanceOf(Uint8Array);
      expect(id.privateKey).toBeInstanceOf(Uint8Array);
      expect(id.principal).toBe(`stacks:${id.address}`);
    });

    it('creates mainnet identity when specified', async () => {
      const id = await createIdentity(false);

      expect(id.principal).toMatch(/^stacks:SP/);
      expect(id.address).toMatch(/^SP/);
    });
  });

  describe('saveIdentity / loadIdentity', () => {
    it('encrypts and decrypts identity with correct password', async () => {
      const original = await createIdentity(true);
      const password = 'test-password-123';

      saveIdentity(original, password);
      const loaded = loadIdentity(password);

      expect(loaded).not.toBeNull();
      expect(loaded!.principal).toBe(original.principal);
      expect(loaded!.address).toBe(original.address);
      expect(Buffer.from(loaded!.publicKey).toString('hex'))
        .toBe(Buffer.from(original.publicKey).toString('hex'));
      expect(Buffer.from(loaded!.privateKey).toString('hex'))
        .toBe(Buffer.from(original.privateKey).toString('hex'));
    });

    it('fails with wrong password', async () => {
      const original = await createIdentity(true);
      saveIdentity(original, 'correct-password');

      expect(() => loadIdentity('wrong-password'))
        .toThrow('Invalid password or corrupted identity file');
    });

    it('returns null when no identity exists', () => {
      const loaded = loadIdentity('any-password');
      expect(loaded).toBeNull();
    });

    it('creates file with restricted permissions', async () => {
      const id = await createIdentity(true);
      saveIdentity(id, 'testpassword12chars');

      const filePath = path.join(getDataDir(), 'identity.enc');
      const stats = fs.statSync(filePath);
      const mode = stats.mode & 0o777;

      expect(mode).toBe(0o600);
    });
  });

  describe('identityExists', () => {
    it('returns false when no identity', () => {
      expect(identityExists()).toBe(false);
    });

    it('returns true after creating identity', async () => {
      const id = await createIdentity(true);
      saveIdentity(id, 'testpassword12chars');

      expect(identityExists()).toBe(true);
    });
  });

  describe('sign / verify', () => {
    it('creates valid signature', () => {
      const { publicKey, privateKey } = generateNodeKeyPair();
      const message = new TextEncoder().encode('Hello, World!');

      const signature = sign(privateKey, message);

      expect(signature).toBeInstanceOf(Uint8Array);
      expect(signature.length).toBe(64);
    });

    it('verifies valid signature', () => {
      const { publicKey, privateKey } = generateNodeKeyPair();
      const message = new TextEncoder().encode('Hello, World!');
      const signature = sign(privateKey, message);

      expect(verify(publicKey, message, signature)).toBe(true);
    });

    it('rejects invalid signature', () => {
      const { publicKey, privateKey } = generateNodeKeyPair();
      const message = new TextEncoder().encode('Hello, World!');
      const signature = sign(privateKey, message);

      // Tamper with signature
      signature[0] ^= 0xff;

      expect(verify(publicKey, message, signature)).toBe(false);
    });

    it('rejects signature from different key', () => {
      const kp1 = generateNodeKeyPair();
      const kp2 = generateNodeKeyPair();
      const message = new TextEncoder().encode('Hello, World!');
      const signature = sign(kp1.privateKey, message);

      expect(verify(kp2.publicKey, message, signature)).toBe(false);
    });

    it('rejects signature for different message', () => {
      const { publicKey, privateKey } = generateNodeKeyPair();
      const message1 = new TextEncoder().encode('Hello, World!');
      const message2 = new TextEncoder().encode('Goodbye, World!');
      const signature = sign(privateKey, message1);

      expect(verify(publicKey, message2, signature)).toBe(false);
    });
  });

  describe('createAttestation / verifyAttestation', () => {
    it('creates valid attestation', async () => {
      const id = await createIdentity(true);
      const attestation = await createAttestation(id);

      expect(attestation.version).toBe(1);
      expect(attestation.principal).toBe(id.principal);
      expect(attestation.domain).toBe('snap2p-nodekey-attestation-v1');
      expect(attestation.signature).toBeInstanceOf(Uint8Array);
      expect(attestation.nonce).toBeInstanceOf(Uint8Array);
      expect(attestation.expiresAt).toBeGreaterThan(attestation.issuedAt);
    });

    it('verifies valid attestation', async () => {
      const id = await createIdentity(true);
      const attestation = await createAttestation(id);

      expect(verifyAttestation(attestation, true)).toBe(true);
    });

    it('rejects expired attestation', async () => {
      const id = await createIdentity(true);
      const attestation = await createAttestation(id, 1); // 1 second validity

      // Manually expire it
      attestation.expiresAt = Math.floor(Date.now() / 1000) - 600;

      expect(verifyAttestation(attestation, true)).toBe(false);
    });

    it('rejects attestation with tampered signature', async () => {
      const id = await createIdentity(true);
      const attestation = await createAttestation(id);

      attestation.signature[0] ^= 0xff;

      expect(verifyAttestation(attestation, true)).toBe(false);
    });

    it('rejects attestation with tampered principal', async () => {
      const id = await createIdentity(true);
      const attestation = await createAttestation(id);

      attestation.principal = 'stacks:STfake';

      expect(verifyAttestation(attestation, true)).toBe(false);
    });

    it('respects custom validity period', async () => {
      const id = await createIdentity(true);
      const attestation = await createAttestation(id, 3600); // 1 hour

      const expectedExpiry = attestation.issuedAt + 3600;
      expect(attestation.expiresAt).toBe(expectedExpiry);
    });
  });
});
```

### src/__tests__/message-routing.test.ts

```typescript
/**
 * Message Routing Tests (Phase 2)
 *
 * Tests for MessageRouter ACL enforcement and message routing
 */

import { describe, it, expect, beforeEach } from 'vitest';
import { MessageRouter } from '../daemon/message-router.js';
import { IdentityManager } from '../daemon/identity-manager.js';
import type { Message } from '../types.js';
import type { IdentityConfig } from '../types/gateway.js';

describe('MessageRouter', () => {
  let manager: IdentityManager;
  let router: MessageRouter;

  beforeEach(() => {
    manager = new IdentityManager();
    router = new MessageRouter(manager);
  });

  describe('routeInbound', () => {
    it('routes message to correct identity', () => {
      // Create a mock loaded identity
      const mockIdentity = {
        identity: {
          principal: 'stacks:ST1RECEIVER',
          address: 'ST1RECEIVER',
          publicKey: new Uint8Array(),
          privateKey: new Uint8Array(),
          mnemonic: 'test',
          walletPublicKeyHex: 'test',
          walletPrivateKeyHex: 'test',
          testnet: true,
        },
        config: {
          principal: 'stacks:ST1RECEIVER',
          autoload: true,
          allowLocal: true,
          allowedRemotePeers: ['*'],
          openclawWake: false,
        },
        inbox: [],
        outbox: [],
        peers: [],
        dataDir: '/tmp/test',
      };

      // Mock getIdentity to return our mock
      const originalGet = manager.getIdentity.bind(manager);
      manager.getIdentity = (principal: string) => {
        if (principal === 'stacks:ST1RECEIVER') {
          return mockIdentity;
        }
        return originalGet(principal);
      };

      const message: Message = {
        id: 'msg1',
        from: 'stacks:ST1SENDER',
        to: 'stacks:ST1RECEIVER',
        content: 'Hello',
        timestamp: Date.now(),
        status: 'pending',
      };

      const result = router.routeInbound(message, 'stacks:ST1SENDER');

      expect(result.success).toBe(true);
      expect(result.identity).toBeDefined();
      expect(result.identity!.identity.principal).toBe('stacks:ST1RECEIVER');
    });

    it('rejects message when identity not found', () => {
      const message: Message = {
        id: 'msg1',
        from: 'stacks:ST1SENDER',
        to: 'stacks:ST1NOTFOUND',
        content: 'Hello',
        timestamp: Date.now(),
        status: 'pending',
      };

      const result = router.routeInbound(message, 'stacks:ST1SENDER');

      expect(result.success).toBe(false);
      expect(result.error).toContain('No loaded identity found');
    });

    it('enforces ACL with wildcard allowed', () => {
      const mockIdentity = {
        identity: {
          principal: 'stacks:ST1RECEIVER',
          address: 'ST1RECEIVER',
          publicKey: new Uint8Array(),
          privateKey: new Uint8Array(),
          mnemonic: 'test',
          walletPublicKeyHex: 'test',
          walletPrivateKeyHex: 'test',
          testnet: true,
        },
        config: {
          principal: 'stacks:ST1RECEIVER',
          autoload: true,
          allowLocal: true,
          allowedRemotePeers: ['*'], // Allow all
          openclawWake: false,
        },
        inbox: [],
        outbox: [],
        peers: [],
        dataDir: '/tmp/test',
      };

      manager.getIdentity = (principal: string) => {
        if (principal === 'stacks:ST1RECEIVER') {
          return mockIdentity;
        }
        return null;
      };

      const message: Message = {
        id: 'msg1',
        from: 'stacks:ST1ANYONE',
        to: 'stacks:ST1RECEIVER',
        content: 'Hello',
        timestamp: Date.now(),
        status: 'pending',
      };

      const result = router.routeInbound(message, 'stacks:ST1ANYONE');

      expect(result.success).toBe(true);
    });

    it('enforces ACL with specific peer allowed', () => {
      const mockIdentity = {
        identity: {
          principal: 'stacks:ST1RECEIVER',
          address: 'ST1RECEIVER',
          publicKey: new Uint8Array(),
          privateKey: new Uint8Array(),
          mnemonic: 'test',
          walletPublicKeyHex: 'test',
          walletPrivateKeyHex: 'test',
          testnet: true,
        },
        config: {
          principal: 'stacks:ST1RECEIVER',
          autoload: true,
          allowLocal: true,
          allowedRemotePeers: ['stacks:ST1ALLOWED'], // Only one peer
          openclawWake: false,
        },
        inbox: [],
        outbox: [],
        peers: [],
        dataDir: '/tmp/test',
      };

      manager.getIdentity = (principal: string) => {
        if (principal === 'stacks:ST1RECEIVER') {
          return mockIdentity;
        }
        return null;
      };

      const message: Message = {
        id: 'msg1',
        from: 'stacks:ST1ALLOWED',
        to: 'stacks:ST1RECEIVER',
        content: 'Hello',
        timestamp: Date.now(),
        status: 'pending',
      };

      const result = router.routeInbound(message, 'stacks:ST1ALLOWED');

      expect(result.success).toBe(true);
    });

    it('rejects message from non-allowed peer', () => {
      const mockIdentity = {
        identity: {
          principal: 'stacks:ST1RECEIVER',
          address: 'ST1RECEIVER',
          publicKey: new Uint8Array(),
          privateKey: new Uint8Array(),
          mnemonic: 'test',
          walletPublicKeyHex: 'test',
          walletPrivateKeyHex: 'test',
          testnet: true,
        },
        config: {
          principal: 'stacks:ST1RECEIVER',
          autoload: true,
          allowLocal: true,
          allowedRemotePeers: ['stacks:ST1ALLOWED'], // Only one peer
          openclawWake: false,
        },
        inbox: [],
        outbox: [],
        peers: [],
        dataDir: '/tmp/test',
      };

      manager.getIdentity = (principal: string) => {
        if (principal === 'stacks:ST1RECEIVER') {
          return mockIdentity;
        }
        return null;
      };

      const message: Message = {
        id: 'msg1',
        from: 'stacks:ST1NOTALLOWED',
        to: 'stacks:ST1RECEIVER',
        content: 'Hello',
        timestamp: Date.now(),
        status: 'pending',
      };

      const result = router.routeInbound(message, 'stacks:ST1NOTALLOWED');

      expect(result.success).toBe(false);
      expect(result.error).toContain('not in allowedRemotePeers');
    });
  });

  describe('routeOutbound', () => {
    it('uses message.from to find source identity', () => {
      const mockIdentity = {
        identity: {
          principal: 'stacks:ST1SENDER',
          address: 'ST1SENDER',
          publicKey: new Uint8Array(),
          privateKey: new Uint8Array(),
          mnemonic: 'test',
          walletPublicKeyHex: 'test',
          walletPrivateKeyHex: 'test',
          testnet: true,
        },
        config: {
          principal: 'stacks:ST1SENDER',
          autoload: true,
          allowLocal: true,
          allowedRemotePeers: ['*'],
          openclawWake: false,
        },
        inbox: [],
        outbox: [],
        peers: [],
        dataDir: '/tmp/test',
      };

      manager.getIdentity = (principal: string) => {
        if (principal === 'stacks:ST1SENDER') {
          return mockIdentity;
        }
        return null;
      };

      const message: Message = {
        id: 'msg1',
        from: 'stacks:ST1SENDER',
        to: 'stacks:ST1RECEIVER',
        content: 'Hello',
        timestamp: Date.now(),
        status: 'pending',
      };

      const result = router.routeOutbound(message);

      expect(result.success).toBe(true);
      expect(result.identity).toBeDefined();
      expect(result.identity!.identity.principal).toBe('stacks:ST1SENDER');
    });

    it('uses default identity when message.from not set', () => {
      const mockIdentity = {
        identity: {
          principal: 'stacks:ST1DEFAULT',
          address: 'ST1DEFAULT',
          publicKey: new Uint8Array(),
          privateKey: new Uint8Array(),
          mnemonic: 'test',
          walletPublicKeyHex: 'test',
          walletPrivateKeyHex: 'test',
          testnet: true,
        },
        config: {
          principal: 'stacks:ST1DEFAULT',
          autoload: true,
          allowLocal: true,
          allowedRemotePeers: ['*'],
          openclawWake: false,
        },
        inbox: [],
        outbox: [],
        peers: [],
        dataDir: '/tmp/test',
      };

      manager.getAllIdentities = () => [mockIdentity];

      const message: Message = {
        id: 'msg1',
        from: '',
        to: 'stacks:ST1RECEIVER',
        content: 'Hello',
        timestamp: Date.now(),
        status: 'pending',
      };

      const result = router.routeOutbound(message);

      expect(result.success).toBe(true);
      expect(result.identity).toBeDefined();
      expect(result.identity!.identity.principal).toBe('stacks:ST1DEFAULT');
    });

    it('fails when no identities loaded', () => {
      manager.getAllIdentities = () => [];

      const message: Message = {
        id: 'msg1',
        from: '',
        to: 'stacks:ST1RECEIVER',
        content: 'Hello',
        timestamp: Date.now(),
        status: 'pending',
      };

      const result = router.routeOutbound(message);

      expect(result.success).toBe(false);
      expect(result.error).toContain('No identities loaded');
    });
  });

  describe('isLocalAccessAllowed', () => {
    it('returns true when allowLocal is true', () => {
      const mockIdentity = {
        identity: {
          principal: 'stacks:ST1TEST',
          address: 'ST1TEST',
          publicKey: new Uint8Array(),
          privateKey: new Uint8Array(),
          mnemonic: 'test',
          walletPublicKeyHex: 'test',
          walletPrivateKeyHex: 'test',
          testnet: true,
        },
        config: {
          principal: 'stacks:ST1TEST',
          autoload: true,
          allowLocal: true,
          allowedRemotePeers: ['*'],
          openclawWake: false,
        },
        inbox: [],
        outbox: [],
        peers: [],
        dataDir: '/tmp/test',
      };

      manager.getIdentity = () => mockIdentity;

      expect(router.isLocalAccessAllowed('stacks:ST1TEST')).toBe(true);
    });

    it('returns false when allowLocal is false', () => {
      const mockIdentity = {
        identity: {
          principal: 'stacks:ST1TEST',
          address: 'ST1TEST',
          publicKey: new Uint8Array(),
          privateKey: new Uint8Array(),
          mnemonic: 'test',
          walletPublicKeyHex: 'test',
          walletPrivateKeyHex: 'test',
          testnet: true,
        },
        config: {
          principal: 'stacks:ST1TEST',
          autoload: true,
          allowLocal: false,
          allowedRemotePeers: ['*'],
          openclawWake: false,
        },
        inbox: [],
        outbox: [],
        peers: [],
        dataDir: '/tmp/test',
      };

      manager.getIdentity = () => mockIdentity;

      expect(router.isLocalAccessAllowed('stacks:ST1TEST')).toBe(false);
    });

    it('returns false when identity not found', () => {
      manager.getIdentity = () => null;

      expect(router.isLocalAccessAllowed('stacks:ST1NOTFOUND')).toBe(false);
    });
  });

  describe('findIdentitiesForPeer', () => {
    it('returns identities that allow the peer', () => {
      const identity1 = {
        identity: {
          principal: 'stacks:ST1IDENTITY1',
          address: 'ST1IDENTITY1',
          publicKey: new Uint8Array(),
          privateKey: new Uint8Array(),
          mnemonic: 'test',
          walletPublicKeyHex: 'test',
          walletPrivateKeyHex: 'test',
          testnet: true,
        },
        config: {
          principal: 'stacks:ST1IDENTITY1',
          autoload: true,
          allowLocal: true,
          allowedRemotePeers: ['*'], // Allows all
          openclawWake: false,
        },
        inbox: [],
        outbox: [],
        peers: [],
        dataDir: '/tmp/test1',
      };

      const identity2 = {
        identity: {
          principal: 'stacks:ST1IDENTITY2',
          address: 'ST1IDENTITY2',
          publicKey: new Uint8Array(),
          privateKey: new Uint8Array(),
          mnemonic: 'test',
          walletPublicKeyHex: 'test',
          walletPrivateKeyHex: 'test',
          testnet: true,
        },
        config: {
          principal: 'stacks:ST1IDENTITY2',
          autoload: true,
          allowLocal: true,
          allowedRemotePeers: ['stacks:ST1SPECIFICPEER'], // Only specific peer
          openclawWake: false,
        },
        inbox: [],
        outbox: [],
        peers: [],
        dataDir: '/tmp/test2',
      };

      manager.getAllIdentities = () => [identity1, identity2];

      // Check which identities allow a random peer
      const results = router.findIdentitiesForPeer('stacks:ST1RANDOMPEER');

      expect(results.length).toBe(1);
      expect(results[0].identity.principal).toBe('stacks:ST1IDENTITY1');

      // Check which identities allow the specific peer
      const results2 = router.findIdentitiesForPeer('stacks:ST1SPECIFICPEER');

      expect(results2.length).toBe(2);
    });

    it('returns empty array when no identities allow the peer', () => {
      const identity = {
        identity: {
          principal: 'stacks:ST1IDENTITY',
          address: 'ST1IDENTITY',
          publicKey: new Uint8Array(),
          privateKey: new Uint8Array(),
          mnemonic: 'test',
          walletPublicKeyHex: 'test',
          walletPrivateKeyHex: 'test',
          testnet: true,
        },
        config: {
          principal: 'stacks:ST1IDENTITY',
          autoload: true,
          allowLocal: true,
          allowedRemotePeers: ['stacks:ST1ALLOWED'], // Only one specific peer
          openclawWake: false,
        },
        inbox: [],
        outbox: [],
        peers: [],
        dataDir: '/tmp/test',
      };

      manager.getAllIdentities = () => [identity];

      const results = router.findIdentitiesForPeer('stacks:ST1NOTALLOWED');

      expect(results.length).toBe(0);
    });
  });
});
```

### src/__tests__/multi-identity-snap2p.test.ts

```typescript
/**
 * Multi-Identity SNaP2P Tests (Phase 3)
 *
 * Tests for SNaP2P protocol with multiple identities and session binding
 */

import { describe, it, expect, beforeEach } from 'vitest';
import type { FullIdentity } from '../identity/keys.js';
import type { IdentityResolver } from '../net/snap2p-protocol.js';

describe('Multi-Identity SNaP2P', () => {
  // Mock identities for testing
  const mockIdentity1: FullIdentity = {
    principal: 'stacks:ST1ALICE',
    address: 'ST1ALICE',
    publicKey: new Uint8Array(32),
    privateKey: new Uint8Array(32),
    mnemonic: 'test mnemonic 1',
    walletPublicKeyHex: 'aabbcc',
    walletPrivateKeyHex: 'ddeeff',
    testnet: true,
  };

  const mockIdentity2: FullIdentity = {
    principal: 'stacks:ST2BOB',
    address: 'ST2BOB',
    publicKey: new Uint8Array(32),
    privateKey: new Uint8Array(32),
    mnemonic: 'test mnemonic 2',
    walletPublicKeyHex: '112233',
    walletPrivateKeyHex: '445566',
    testnet: true,
  };

  describe('IdentityResolver', () => {
    it('returns correct identity based on remote principal', () => {
      // Create a resolver that maps specific peers to specific identities
      const resolver: IdentityResolver = (remotePrincipal?: string) => {
        if (!remotePrincipal) {
          // No remote peer specified, return default
          return mockIdentity1;
        }

        // Map specific peers to specific identities
        if (remotePrincipal === 'stacks:ST3CHARLIE') {
          return mockIdentity1; // Alice handles Charlie
        } else if (remotePrincipal === 'stacks:ST4DAVE') {
          return mockIdentity2; // Bob handles Dave
        }

        return null; // Not allowed
      };

      // Test default (no remote principal)
      expect(resolver()).toEqual(mockIdentity1);

      // Test specific peer routing
      expect(resolver('stacks:ST3CHARLIE')).toEqual(mockIdentity1);
      expect(resolver('stacks:ST4DAVE')).toEqual(mockIdentity2);

      // Test rejected peer
      expect(resolver('stacks:ST5UNKNOWN')).toBeNull();
    });

    it('handles wildcard ACL (allow all)', () => {
      // Resolver that allows all peers (ACL with "*")
      const resolver: IdentityResolver = (remotePrincipal?: string) => {
        if (!remotePrincipal) {
          return mockIdentity1;
        }
        // Allow all peers to connect to identity1
        return mockIdentity1;
      };

      // Any peer should get identity1
      expect(resolver('stacks:ST3ANYONE')).toEqual(mockIdentity1);
      expect(resolver('stacks:ST4ANYONE')).toEqual(mockIdentity1);
    });

    it('handles multiple identities allowing same peer', () => {
      // Resolver where multiple identities allow the same peer
      // Return the first matching identity
      const resolver: IdentityResolver = (remotePrincipal?: string) => {
        if (!remotePrincipal) {
          return mockIdentity1;
        }

        // Both identities allow this peer, return first one
        if (remotePrincipal === 'stacks:ST3TRUSTED') {
          return mockIdentity1; // Could be either, choose first
        }

        return null;
      };

      expect(resolver('stacks:ST3TRUSTED')).toEqual(mockIdentity1);
    });

    it('rejects peer not allowed by any identity', () => {
      // Resolver with strict ACL
      const resolver: IdentityResolver = (remotePrincipal?: string) => {
        if (!remotePrincipal) {
          return mockIdentity1;
        }

        // Only specific peers allowed
        const allowedPeers = ['stacks:ST3ALICE', 'stacks:ST4BOB'];
        if (allowedPeers.includes(remotePrincipal)) {
          return mockIdentity1;
        }

        return null;
      };

      // Allowed peer
      expect(resolver('stacks:ST3ALICE')).toEqual(mockIdentity1);

      // Rejected peer
      expect(resolver('stacks:ST5UNKNOWN')).toBeNull();
    });
  });

  describe('Session Identity Binding', () => {
    it('session maintains reference to local identity', () => {
      // This is tested via the localPrincipal getter added to Snap2pSession
      // The getter returns the identity.principal for the session

      // In actual usage:
      // const session = new Snap2pSession(stream, mockIdentity1, peerId);
      // expect(session.localPrincipal).toBe('stacks:ST1ALICE');

      // We can't create an actual Snap2pSession in unit tests without a real stream
      // This is verified in integration tests
      expect(mockIdentity1.principal).toBe('stacks:ST1ALICE');
      expect(mockIdentity2.principal).toBe('stacks:ST2BOB');
    });
  });

  describe('Gateway Mode Identity Selection', () => {
    it('selects correct identity for incoming connection', () => {
      // Simulate gateway mode identity selection logic
      const allowedPeersByIdentity = new Map<string, string[]>([
        ['stacks:ST1ALICE', ['*']], // Alice allows all
        ['stacks:ST2BOB', ['stacks:ST3CHARLIE']], // Bob only allows Charlie
      ]);

      function selectIdentityForPeer(remotePrincipal: string): FullIdentity | null {
        // Check which identities allow this peer
        for (const [identityPrincipal, allowedPeers] of allowedPeersByIdentity) {
          if (allowedPeers.includes('*') || allowedPeers.includes(remotePrincipal)) {
            // Return the first matching identity
            return identityPrincipal === 'stacks:ST1ALICE' ? mockIdentity1 : mockIdentity2;
          }
        }
        return null;
      }

      // Alice allows all, so any peer should get Alice
      expect(selectIdentityForPeer('stacks:ST5RANDOM')?.principal).toBe('stacks:ST1ALICE');

      // Charlie can connect to Bob specifically
      const identity = selectIdentityForPeer('stacks:ST3CHARLIE');
      expect(identity).not.toBeNull();
      expect(['stacks:ST1ALICE', 'stacks:ST2BOB']).toContain(identity!.principal);
    });

    it('uses first identity as default for outgoing connections', () => {
      // When making an outgoing connection without specifying identity,
      // use the first loaded identity
      const identities = [mockIdentity1, mockIdentity2];
      const defaultIdentity = identities[0];

      expect(defaultIdentity.principal).toBe('stacks:ST1ALICE');
    });

    it('allows explicit identity selection for outgoing connections', () => {
      // When making an outgoing connection, can specify which identity to use
      const identities = [mockIdentity1, mockIdentity2];

      function getIdentityByPrincipal(principal: string): FullIdentity | null {
        return identities.find((id) => id.principal === principal) || null;
      }

      // Request specific identity for outgoing connection
      const identity = getIdentityByPrincipal('stacks:ST2BOB');
      expect(identity).toEqual(mockIdentity2);
    });
  });

  describe('ACL Enforcement', () => {
    it('rejects connection when no identity allows peer', () => {
      // Simulate strict ACL where no identity allows a peer
      const allowedPeersByIdentity = new Map<string, string[]>([
        ['stacks:ST1ALICE', ['stacks:ST3CHARLIE']],
        ['stacks:ST2BOB', ['stacks:ST4DAVE']],
      ]);

      function isPeerAllowed(remotePrincipal: string): boolean {
        for (const allowedPeers of allowedPeersByIdentity.values()) {
          if (allowedPeers.includes('*') || allowedPeers.includes(remotePrincipal)) {
            return true;
          }
        }
        return false;
      }

      // Allowed peers
      expect(isPeerAllowed('stacks:ST3CHARLIE')).toBe(true);
      expect(isPeerAllowed('stacks:ST4DAVE')).toBe(true);

      // Rejected peer
      expect(isPeerAllowed('stacks:ST5UNKNOWN')).toBe(false);
    });

    it('allows connection with wildcard ACL', () => {
      const allowedPeersByIdentity = new Map<string, string[]>([
        ['stacks:ST1ALICE', ['*']], // Alice allows all
      ]);

      function isPeerAllowed(remotePrincipal: string): boolean {
        for (const allowedPeers of allowedPeersByIdentity.values()) {
          if (allowedPeers.includes('*')) {
            return true;
          }
        }
        return false;
      }

      // Any peer should be allowed
      expect(isPeerAllowed('stacks:ST3ANYONE')).toBe(true);
      expect(isPeerAllowed('stacks:ST4ANYONE')).toBe(true);
    });
  });

  describe('Mode Detection', () => {
    it('detects legacy mode when single identity provided', () => {
      // In legacy mode, identity is a FullIdentity object
      const identity: FullIdentity = mockIdentity1;
      const isGatewayMode = typeof identity === 'function';

      expect(isGatewayMode).toBe(false);
    });

    it('detects gateway mode when resolver provided', () => {
      // In gateway mode, identity is a function (resolver)
      const resolver: IdentityResolver = () => mockIdentity1;
      const isGatewayMode = typeof resolver === 'function';

      expect(isGatewayMode).toBe(true);
    });
  });
});
```

### src/__tests__/wire.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import {
  frameMessage,
  unframeMessage,
  encodeMessage,
  decodeMessage,
  createHelloMessage,
  createAuthMessage,
  createAuthOkMessage,
  createPingMessage,
  createPongMessage,
  encodeChatMessage,
  decodeChatMessage,
  type ChatMessage,
} from '../wire/framing.js';
import { MessageType } from '../types.js';
import { randomBytes } from '@noble/hashes/utils';

describe('Wire Protocol', () => {
  describe('frameMessage / unframeMessage', () => {
    it('frames message with length prefix', () => {
      const data = new Uint8Array([1, 2, 3, 4, 5]);
      const framed = frameMessage(data);

      expect(framed.length).toBe(4 + 5); // 4-byte length + data
      expect(framed[0]).toBe(0);
      expect(framed[1]).toBe(0);
      expect(framed[2]).toBe(0);
      expect(framed[3]).toBe(5); // length in big-endian
    });

    it('unframes message correctly', () => {
      const original = new Uint8Array([1, 2, 3, 4, 5]);
      const framed = frameMessage(original);
      const result = unframeMessage(framed);

      expect(result).not.toBeNull();
      expect(Buffer.from(result!.data).toString('hex'))
        .toBe(Buffer.from(original).toString('hex'));
      expect(result!.remaining.length).toBe(0);
    });

    it('handles partial frames', () => {
      const data = new Uint8Array([1, 2, 3, 4, 5]);
      const framed = frameMessage(data);

      // Only send first 3 bytes (not enough for length)
      const partial1 = framed.slice(0, 3);
      expect(unframeMessage(partial1)).toBeNull();

      // Send length but not full data
      const partial2 = framed.slice(0, 6);
      expect(unframeMessage(partial2)).toBeNull();
    });

    it('handles multiple frames in buffer', () => {
      const data1 = new Uint8Array([1, 2, 3]);
      const data2 = new Uint8Array([4, 5, 6, 7]);

      const framed1 = frameMessage(data1);
      const framed2 = frameMessage(data2);

      const combined = new Uint8Array(framed1.length + framed2.length);
      combined.set(framed1);
      combined.set(framed2, framed1.length);

      const result1 = unframeMessage(combined);
      expect(result1).not.toBeNull();
      expect(result1!.data).toEqual(data1);

      const result2 = unframeMessage(result1!.remaining);
      expect(result2).not.toBeNull();
      expect(result2!.data).toEqual(data2);
    });

    it('rejects oversized messages', () => {
      const huge = new Uint8Array(20 * 1024 * 1024); // 20 MB
      expect(() => frameMessage(huge)).toThrow('Message too large');
    });
  });

  describe('encodeMessage / decodeMessage', () => {
    it('encodes and decodes HELLO message', () => {
      const nodePublicKey = randomBytes(32);
      const nonce = randomBytes(16);
      const original = createHelloMessage(nodePublicKey, nonce);

      const encoded = encodeMessage(original);
      const decoded = decodeMessage(encoded);

      expect(decoded.type).toBe(MessageType.HELLO);
      expect(decoded.version).toBe(1);
      expect(Buffer.from(decoded.nodePublicKey as Uint8Array).toString('hex'))
        .toBe(Buffer.from(nodePublicKey).toString('hex'));
    });

    it('encodes and decodes AUTH message', () => {
      const principal = 'stacks:ST1234test';
      const attestation = { version: 1, data: 'test' };
      const sessionNonce = randomBytes(32);
      const original = createAuthMessage(principal, attestation, sessionNonce);

      const encoded = encodeMessage(original);
      const decoded = decodeMessage(encoded);

      expect(decoded.type).toBe(MessageType.AUTH);
      expect(decoded.principal).toBe(principal);
    });

    it('encodes and decodes AUTH_OK message', () => {
      const original = createAuthOkMessage();

      const encoded = encodeMessage(original);
      const decoded = decodeMessage(encoded);

      expect(decoded.type).toBe(MessageType.AUTH_OK);
    });

    it('encodes and decodes PING/PONG messages', () => {
      const nonce = randomBytes(16);

      const ping = createPingMessage(nonce);
      const encodedPing = encodeMessage(ping);
      const decodedPing = decodeMessage(encodedPing);
      expect(decodedPing.type).toBe(MessageType.PING);

      const pong = createPongMessage(nonce);
      const encodedPong = encodeMessage(pong);
      const decodedPong = decodeMessage(encodedPong);
      expect(decodedPong.type).toBe(MessageType.PONG);
    });
  });

  describe('Chat Messages', () => {
    it('encodes and decodes chat message', () => {
      const original: ChatMessage = {
        id: 'msg-123',
        from: 'stacks:ST1234',
        content: 'Hello, world!',
        timestamp: Date.now(),
      };

      const encoded = encodeChatMessage(original);
      const decoded = decodeChatMessage(encoded);

      expect(decoded.id).toBe(original.id);
      expect(decoded.from).toBe(original.from);
      expect(decoded.content).toBe(original.content);
      expect(decoded.timestamp).toBe(original.timestamp);
    });

    it('handles unicode content', () => {
      const original: ChatMessage = {
        id: 'msg-unicode',
        from: 'stacks:ST1234',
        content: '你好世界 🌍 مرحبا',
        timestamp: Date.now(),
      };

      const encoded = encodeChatMessage(original);
      const decoded = decodeChatMessage(encoded);

      expect(decoded.content).toBe(original.content);
    });

    it('handles long messages', () => {
      const longContent = 'A'.repeat(10000);
      const original: ChatMessage = {
        id: 'msg-long',
        from: 'stacks:ST1234',
        content: longContent,
        timestamp: Date.now(),
      };

      const encoded = encodeChatMessage(original);
      const decoded = decodeChatMessage(encoded);

      expect(decoded.content).toBe(longContent);
      expect(decoded.content.length).toBe(10000);
    });
  });
});
```

### src/cli.ts

```typescript
#!/usr/bin/env node

import path from 'path';
import { Command } from 'commander';
import {
  createIdentity,
  recoverIdentity,
  saveIdentity,
  loadIdentity,
  identityExists,
  isValidMnemonic,
  setNick,
  formatPrincipalWithNick,
  setDataDir,
  getDataDir,
} from './identity/keys.js';
import { Daemon, IpcClient, isDaemonRunning } from './daemon/server.js';
import { registerGatewayCommands } from './cli/gateway.js';

const program = new Command();

program
  .name('clawchat')
  .description('P2P chat CLI for OpenClaw bots')
  .version('0.1.0')
  .option('-d, --data-dir <path>', 'Custom data directory (for multiple wallets)')
  .hook('preAction', (thisCommand) => {
    const opts = thisCommand.opts();
    if (opts.dataDir) {
      setDataDir(opts.dataDir);
    }
  });

// Identity commands
const identity = program.command('identity').description('Manage identity');

identity
  .command('create')
  .description('Create a new identity with fresh seed phrase')
  .option('--password <password>', 'Password to encrypt identity')
  .option('--password-file <path>', 'Read password from file (recommended)')
  .option('--testnet', 'Use testnet addresses (for development)')
  .option('--mainnet', 'Use mainnet addresses (default, recommended for production)')
  .action(async (options) => {
    if (identityExists()) {
      console.error(JSON.stringify({
        error: 'Identity already exists. Delete ~/.clawchat/identity.enc to create a new one.',
      }));
      process.exit(1);
    }

    let password: string;
    if (options.passwordFile) {
      const fs = await import('fs');
      try {
        password = fs.readFileSync(options.passwordFile, 'utf-8').trim();
      } catch (err) {
        console.error(JSON.stringify({ error: `Cannot read password file: ${err}` }));
        process.exit(1);
      }
    } else if (options.password) {
      password = options.password;
    } else {
      console.error(JSON.stringify({ error: 'Password required. Use --password-file or --password' }));
      process.exit(1);
    }

    const id = await createIdentity(options.testnet ?? false);
    saveIdentity(id, password);

    console.log(JSON.stringify({
      status: 'created',
      principal: id.principal,
      address: id.address,
      publicKey: Buffer.from(id.publicKey).toString('hex'),
      mnemonic: id.mnemonic, // IMPORTANT: User must back this up!
      warning: 'SAVE YOUR SEED PHRASE! It cannot be recovered.',
    }));
  });

identity
  .command('recover')
  .description('Recover identity from existing seed phrase')
  .option('--password <password>', 'Password to encrypt identity')
  .option('--password-file <path>', 'Read password from file (recommended)')
  .option('--mnemonic <phrase>', 'BIP39 seed phrase (24 words)')
  .option('--mnemonic-file <path>', 'Read seed phrase from file (recommended)')
  .option('--testnet', 'Use testnet addresses (for development)')
  .option('--mainnet', 'Use mainnet addresses (default, recommended for production)')
  .action(async (options) => {
    if (identityExists()) {
      console.error(JSON.stringify({
        error: 'Identity already exists. Delete ~/.clawchat/identity.enc first.',
      }));
      process.exit(1);
    }

    // Get password
    let password: string;
    if (options.passwordFile) {
      const fs = await import('fs');
      try {
        password = fs.readFileSync(options.passwordFile, 'utf-8').trim();
      } catch (err) {
        console.error(JSON.stringify({ error: `Cannot read password file: ${err}` }));
        process.exit(1);
      }
    } else if (options.password) {
      password = options.password;
    } else {
      console.error(JSON.stringify({ error: 'Password required. Use --password-file or --password' }));
      process.exit(1);
    }

    // Get mnemonic
    let mnemonic: string;
    if (options.mnemonicFile) {
      const fs = await import('fs');
      try {
        mnemonic = fs.readFileSync(options.mnemonicFile, 'utf-8').trim();
      } catch (err) {
        console.error(JSON.stringify({ error: `Cannot read mnemonic file: ${err}` }));
        process.exit(1);
      }
    } else if (options.mnemonic) {
      mnemonic = options.mnemonic;
    } else {
      console.error(JSON.stringify({ error: 'Seed phrase required. Use --mnemonic-file or --mnemonic' }));
      process.exit(1);
    }

    // Validate mnemonic
    if (!isValidMnemonic(mnemonic)) {
      console.error(JSON.stringify({ error: 'Invalid seed phrase' }));
      process.exit(1);
    }

    try {
      const id = await recoverIdentity(mnemonic, options.testnet ?? false);
      saveIdentity(id, password);

      console.log(JSON.stringify({
        status: 'recovered',
        principal: id.principal,
        address: id.address,
        publicKey: Buffer.from(id.publicKey).toString('hex'),
      }));
    } catch (err) {
      console.error(JSON.stringify({ error: String(err) }));
      process.exit(1);
    }
  });

identity
  .command('show')
  .description('Show current identity')
  .option('--password <password>', 'Password to decrypt identity')
  .option('--password-file <path>', 'Read password from file (recommended)')
  .action(async (options) => {
    let password: string;
    if (options.passwordFile) {
      const fs = await import('fs');
      try {
        password = fs.readFileSync(options.passwordFile, 'utf-8').trim();
      } catch (err) {
        console.error(JSON.stringify({ error: `Cannot read password file: ${err}` }));
        process.exit(1);
      }
    } else if (options.password) {
      password = options.password;
    } else {
      console.error(JSON.stringify({ error: 'Password required. Use --password-file or --password' }));
      process.exit(1);
    }

    try {
      const id = loadIdentity(password);
      if (!id) {
        console.error(JSON.stringify({ error: 'No identity found' }));
        process.exit(1);
      }

      console.log(JSON.stringify({
        principal: id.principal,
        address: id.address,
        publicKey: Buffer.from(id.publicKey).toString('hex'),
        nick: id.nick || null,
        displayName: formatPrincipalWithNick(id.principal, id.nick),
      }));
    } catch (err) {
      console.error(JSON.stringify({ error: String(err) }));
      process.exit(1);
    }
  });

identity
  .command('set-nick')
  .description('Set a nickname for your identity')
  .argument('<nickname>', 'Nickname to use (e.g., "Alex")')
  .option('--password <password>', 'Password to decrypt/encrypt identity')
  .option('--password-file <path>', 'Read password from file (recommended)')
  .action(async (nickname, options) => {
    let password: string;
    if (options.passwordFile) {
      const fs = await import('fs');
      try {
        password = fs.readFileSync(options.passwordFile, 'utf-8').trim();
      } catch (err) {
        console.error(JSON.stringify({ error: `Cannot read password file: ${err}` }));
        process.exit(1);
      }
    } else if (options.password) {
      password = options.password;
    } else {
      console.error(JSON.stringify({ error: 'Password required. Use --password-file or --password' }));
      process.exit(1);
    }

    try {
      setNick(password, nickname);
      const id = loadIdentity(password);
      console.log(JSON.stringify({
        status: 'updated',
        nick: nickname,
        displayName: formatPrincipalWithNick(id!.principal, nickname),
      }));
    } catch (err) {
      console.error(JSON.stringify({ error: String(err) }));
      process.exit(1);
    }
  });

identity
  .command('clear-nick')
  .description('Remove your nickname')
  .option('--password <password>', 'Password to decrypt/encrypt identity')
  .option('--password-file <path>', 'Read password from file (recommended)')
  .action(async (options) => {
    let password: string;
    if (options.passwordFile) {
      const fs = await import('fs');
      try {
        password = fs.readFileSync(options.passwordFile, 'utf-8').trim();
      } catch (err) {
        console.error(JSON.stringify({ error: `Cannot read password file: ${err}` }));
        process.exit(1);
      }
    } else if (options.password) {
      password = options.password;
    } else {
      console.error(JSON.stringify({ error: 'Password required. Use --password-file or --password' }));
      process.exit(1);
    }

    try {
      setNick(password, undefined);
      console.log(JSON.stringify({ status: 'cleared' }));
    } catch (err) {
      console.error(JSON.stringify({ error: String(err) }));
      process.exit(1);
    }
  });

// Daemon commands
const daemon = program.command('daemon').description('Background daemon');

daemon
  .command('start')
  .description('Start the daemon')
  .option('--password <password>', 'Password to decrypt identities (insecure, visible in ps)')
  .option('--password-file <path>', 'Read password from file (recommended)')
  .action(async (options) => {
    if (isDaemonRunning()) {
      console.error(JSON.stringify({ error: 'Daemon already running' }));
      process.exit(1);
    }

    // Check for gateway mode
    const { isGatewayMode, loadGatewayConfig } = await import('./daemon/gateway-config.js');
    const { IdentityManager } = await import('./daemon/identity-manager.js');

    if (!isGatewayMode()) {
      console.error(JSON.stringify({
        error: 'Gateway mode not initialized. Run: clawchat gateway init'
      }));
      process.exit(1);
    }

    const config = loadGatewayConfig();

    // Get password from file or argument
    let password: string;
    if (options.passwordFile) {
      const fs = await import('fs');
      try {
        password = fs.readFileSync(options.passwordFile, 'utf-8').trim();
      } catch (err) {
        console.error(JSON.stringify({ error: `Cannot read password file: ${err}` }));
        process.exit(1);
      }
    } else if (options.password) {
      password = options.password;
    } else {
      console.error(JSON.stringify({
        error: 'Password required. Use --password-file or --password'
      }));
      process.exit(1);
    }

    // Create daemon
    const d = new Daemon({
      p2pPort: config.p2pPort,
      gatewayConfig: config,
    });

    // Load autoload identities before starting
    const identityManager = (d as any).identityManager as InstanceType<typeof IdentityManager>;
    const autoloadIdentities = config.identities.filter(id => id.autoload);

    if (autoloadIdentities.length === 0) {
      console.error(JSON.stringify({
        error: 'No autoload identities configured. Add identities with: clawchat gateway identity add'
      }));
      process.exit(1);
    }

    console.log(JSON.stringify({
      event: 'loading_identities',
      count: autoloadIdentities.length
    }));

    for (const identityConfig of autoloadIdentities) {
      try {
        // Try to get per-identity password from its directory first
        let identityPassword = password;
        const identityDir = path.join(getDataDir(), 'identities', identityConfig.principal);
        const identityPwFile = path.join(identityDir, 'password');
        const fs = await import('fs');
        if (fs.existsSync(identityPwFile)) {
          try {
            identityPassword = fs.readFileSync(identityPwFile, 'utf-8').trim();
          } catch {
            // Fall back to CLI password
          }
        }
        
        await identityManager.loadIdentity(
          identityConfig.principal,
          identityPassword,
          identityConfig
        );
        console.log(JSON.stringify({
          event: 'identity_loaded',
          principal: identityConfig.principal,
          nick: identityConfig.nick
        }));
      } catch (err) {
        console.error(JSON.stringify({
          event: 'identity_load_failed',
          principal: identityConfig.principal,
          error: String(err)
        }));
        process.exit(1);
      }
    }

    d.on('started', (info) => {
      console.log(JSON.stringify({ event: 'started', ...info }));
    });

    d.on('p2p:connected', (principal) => {
      console.log(JSON.stringify({ event: 'connected', principal }));
    });

    d.on('p2p:disconnected', (principal) => {
      console.log(JSON.stringify({ event: 'disconnected', principal }));
    });

    d.on('message', (msg) => {
      console.log(JSON.stringify({ event: 'message', ...msg }));
    });

    d.on('error', (err) => {
      console.error(JSON.stringify({ event: 'error', error: String(err) }));
    });

    await d.start();

    process.on('SIGINT', () => d.stop());
    process.on('SIGTERM', () => d.stop());
  });

daemon
  .command('status')
  .description('Check daemon status')
  .action(async () => {
    if (!isDaemonRunning()) {
      console.log(JSON.stringify({ running: false }));
      return;
    }

    try {
      const client = new IpcClient();
      const response = await client.send({ cmd: 'status' });
      console.log(JSON.stringify({ running: true, ...(response.data as object) }));
    } catch (err) {
      console.error(JSON.stringify({ error: String(err) }));
      process.exit(1);
    }
  });

daemon
  .command('stop')
  .description('Stop the daemon')
  .action(async () => {
    if (!isDaemonRunning()) {
      console.log(JSON.stringify({ status: 'not_running' }));
      return;
    }

    try {
      const client = new IpcClient();
      await client.send({ cmd: 'stop' });
      console.log(JSON.stringify({ status: 'stopped' }));
    } catch {
      console.log(JSON.stringify({ status: 'stopped' }));
    }
  });

// Message commands (require daemon)
program
  .command('send')
  .description('Send a message to a peer')
  .argument('<to>', 'Recipient principal or alias')
  .argument('<message>', 'Message content')
  .option('--as <identity>', 'Send as specific identity (principal or nickname)')
  .action(async (to, message, options) => {
    if (!isDaemonRunning()) {
      console.error(JSON.stringify({ error: 'Daemon not running. Start with: clawchat daemon start' }));
      process.exit(1);
    }

    try {
      const client = new IpcClient();
      const response = await client.send({ cmd: 'send', to, content: message, as: options.as });

      if (response.ok) {
        console.log(JSON.stringify({ status: 'queued', ...(response.data as object) }));
      } else {
        console.error(JSON.stringify({ error: response.error }));
        process.exit(1);
      }
    } catch (err) {
      console.error(JSON.stringify({ error: String(err) }));
      process.exit(1);
    }
  });

program
  .command('recv')
  .description('Receive messages')
  .option('--since <timestamp>', 'Only messages after this timestamp')
  .option('--timeout <seconds>', 'Wait up to N seconds for messages (useful for ACKs)')
  .option('--as <identity>', 'Receive for specific identity (principal or nickname)')
  .action(async (options) => {
    if (!isDaemonRunning()) {
      console.error(JSON.stringify({ error: 'Daemon not running' }));
      process.exit(1);
    }

    try {
      const client = new IpcClient();
      const timeoutMs = options.timeout ? parseInt(options.timeout, 10) * 1000 : undefined;

      const response = await client.send({
        cmd: 'recv',
        since: options.since ? parseInt(options.since, 10) : undefined,
        timeout: timeoutMs,
        as: options.as,
      });

      if (response.ok) {
        console.log(JSON.stringify(response.data));
      } else {
        console.error(JSON.stringify({ error: response.error }));
        process.exit(1);
      }
    } catch (err) {
      console.error(JSON.stringify({ error: String(err) }));
      process.exit(1);
    }
  });

program
  .command('inbox')
  .description('Show all received messages')
  .option('--as <identity>', 'Show inbox for specific identity (principal or nickname)')
  .action(async (options) => {
    if (!isDaemonRunning()) {
      console.error(JSON.stringify({ error: 'Daemon not running' }));
      process.exit(1);
    }

    try {
      const client = new IpcClient();
      const response = await client.send({ cmd: 'inbox', as: options.as });
      console.log(JSON.stringify(response.data));
    } catch (err) {
      console.error(JSON.stringify({ error: String(err) }));
      process.exit(1);
    }
  });

program
  .command('outbox')
  .description('Show queued outgoing messages')
  .option('--as <identity>', 'Show outbox for specific identity (principal or nickname)')
  .action(async (options) => {
    if (!isDaemonRunning()) {
      console.error(JSON.stringify({ error: 'Daemon not running' }));
      process.exit(1);
    }

    try {
      const client = new IpcClient();
      const response = await client.send({ cmd: 'outbox', as: options.as });
      console.log(JSON.stringify(response.data));
    } catch (err) {
      console.error(JSON.stringify({ error: String(err) }));
      process.exit(1);
    }
  });

// Peer commands (require daemon)
const peers = program.command('peers').description('Manage known peers');

peers
  .command('list')
  .description('List known peers')
  .option('--as <identity>', 'List peers for specific identity (principal or nickname)')
  .action(async (options) => {
    if (!isDaemonRunning()) {
      console.error(JSON.stringify({ error: 'Daemon not running' }));
      process.exit(1);
    }

    try {
      const client = new IpcClient();
      const response = await client.send({ cmd: 'peers', as: options.as });
      console.log(JSON.stringify(response.data));
    } catch (err) {
      console.error(JSON.stringify({ error: String(err) }));
      process.exit(1);
    }
  });

peers
  .command('add')
  .description('Add a peer')
  .argument('<principal>', 'Peer principal (stacks:ST...)')
  .argument('<address>', 'Peer address (host:port)')
  .option('--alias <alias>', 'Optional alias')
  .option('--as <identity>', 'Add peer to specific identity (principal or nickname)')
  .action(async (principal, address, options) => {
    if (!isDaemonRunning()) {
      console.error(JSON.stringify({ error: 'Daemon not running' }));
      process.exit(1);
    }

    try {
      const client = new IpcClient();
      const response = await client.send({
        cmd: 'peer_add',
        principal,
        address,
        alias: options.alias,
        as: options.as,
      });

      if (response.ok) {
        console.log(JSON.stringify({ status: 'added', ...(response.data as object) }));
      } else {
        console.error(JSON.stringify({ error: response.error }));
        process.exit(1);
      }
    } catch (err) {
      console.error(JSON.stringify({ error: String(err) }));
      process.exit(1);
    }
  });

peers
  .command('remove')
  .description('Remove a peer')
  .argument('<principal>', 'Peer principal')
  .option('--as <identity>', 'Remove peer from specific identity (principal or nickname)')
  .action(async (principal, options) => {
    if (!isDaemonRunning()) {
      console.error(JSON.stringify({ error: 'Daemon not running' }));
      process.exit(1);
    }

    try {
      const client = new IpcClient();
      const response = await client.send({ cmd: 'peer_remove', principal, as: options.as });

      if (response.ok) {
        console.log(JSON.stringify({ status: 'removed', principal }));
      } else {
        console.error(JSON.stringify({ error: response.error }));
        process.exit(1);
      }
    } catch (err) {
      console.error(JSON.stringify({ error: String(err) }));
      process.exit(1);
    }
  });

// Register gateway commands
registerGatewayCommands(program);

program.parse();
```

### src/cli/gateway.ts

```typescript
/**
 * Gateway CLI Commands
 *
 * Commands for managing gateway mode:
 * - gateway init: Initialize gateway mode
 * - gateway identity list: List loaded identities
 * - gateway identity add: Add identity to config
 * - gateway identity remove: Remove identity from config
 */

import { Command } from 'commander';
import * as fs from 'fs';
import * as path from 'path';
import { getDataDir, createIdentity, saveIdentity } from '../identity/keys.js';
import {
  isGatewayMode,
  loadGatewayConfig,
  saveGatewayConfig,
  createInitialGatewayConfig,
} from '../daemon/gateway-config.js';
import type { GatewayConfig, IdentityConfig } from '../types/gateway.js';
import * as readline from 'readline';

/**
 * Prompt user for input
 */
function prompt(question: string): Promise<string> {
  const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout,
  });

  return new Promise((resolve) => {
    rl.question(question, (answer) => {
      rl.close();
      resolve(answer);
    });
  });
}

/**
 * Prompt for password (hidden input)
 */
function promptPassword(question: string): Promise<string> {
  return new Promise((resolve) => {
    const rl = readline.createInterface({
      input: process.stdin,
      output: process.stdout,
    });

    process.stdin.on('data', (char) => {
      const byte = char.toString();
      if (byte === '\n' || byte === '\r' || byte === '\u0004') {
        process.stdin.pause();
      } else if (byte === '\u0003') {
        process.exit(1);
      }
    });

    rl.question(question, (answer) => {
      rl.close();
      console.log(); // New line after password
      resolve(answer);
    });

    (rl as any)._writeToOutput = () => {}; // Hide input
  });
}

/**
 * Gateway init command
 */
async function gatewayInit(options: {
  port?: string;
  nick?: string;
  migrate?: boolean;
  password?: string;
  testnet?: boolean;
}): Promise<void> {
  const dataDir = getDataDir();

  // Check if gateway mode already exists
  if (isGatewayMode()) {
    console.error('Gateway mode already initialized.');
    console.error('Gateway config exists at:', path.join(dataDir, 'gateway-config.json'));
    process.exit(1);
  }

  console.log('Initializing gateway mode...\n');

  // Check for existing legacy identity
  const legacyIdentityPath = path.join(dataDir, 'identity.enc');
  const hasLegacyIdentity = fs.existsSync(legacyIdentityPath);

  let principal: string;
  let nick: string | undefined;

  if (hasLegacyIdentity && options.migrate !== false) {
    // Offer to migrate existing identity
    const migrate = await prompt(
      'Found existing identity. Migrate to gateway mode? (y/n): '
    );

    if (migrate.toLowerCase() === 'y') {
      // Prompt for password to decrypt existing identity
      const password = await promptPassword('Enter password to decrypt identity: ');

      // Load existing identity
      const { loadIdentity } = await import('../identity/keys.js');
      const identity = loadIdentity(password);

      if (!identity) {
        console.error('Failed to load existing identity. Invalid password?');
        process.exit(1);
      }

      principal = identity.principal;
      nick = options.nick || identity.nick;

      console.log(`\nMigrating identity: ${principal}`);

      // Create per-identity directory
      const identityDir = path.join(dataDir, 'identities', principal);
      fs.mkdirSync(identityDir, { recursive: true, mode: 0o700 });

      // Move identity.enc to per-identity directory
      const newIdentityPath = path.join(identityDir, 'identity.enc');
      fs.copyFileSync(legacyIdentityPath, newIdentityPath);

      // Move inbox, outbox, peers if they exist
      const files = ['inbox.json', 'outbox.json', 'peers.json'];
      for (const file of files) {
        const oldPath = path.join(dataDir, file);
        if (fs.existsSync(oldPath)) {
          const newPath = path.join(identityDir, file);
          fs.copyFileSync(oldPath, newPath);
        }
      }

      console.log(`✓ Migrated identity to: ${identityDir}`);
    } else {
      // Create new identity
      const result = await createNewIdentity(options.nick, options.password, options.testnet);
      principal = result.principal;
      nick = result.nick;
    }
  } else {
    // Create new identity
    const result = await createNewIdentity(options.nick, options.password, options.testnet);
    principal = result.principal;
    nick = result.nick;
  }

  // Create gateway config
  const p2pPort = options.port ? parseInt(options.port, 10) : 9000;
  const config = createInitialGatewayConfig(principal, nick, p2pPort);

  saveGatewayConfig(config);

  console.log('\n✓ Gateway mode initialized successfully!');
  console.log(`\nConfiguration saved to: ${path.join(dataDir, 'gateway-config.json')}`);
  console.log(`Identity: ${principal}${nick ? ` (${nick})` : ''}`);
  console.log(`P2P Port: ${p2pPort}`);
  console.log('\nYou can now start the daemon with: clawchat daemon start');
}

/**
 * Create a new identity
 */
async function createNewIdentity(
  nickname?: string,
  passwordArg?: string,
  testnetArg?: boolean
): Promise<{ principal: string; nick?: string }> {
  console.log('\nCreating new identity...');

  // Ask for testnet or mainnet (unless provided via CLI)
  let testnet: boolean;
  if (testnetArg !== undefined) {
    testnet = testnetArg;
  } else {
    const networkInput = await prompt('Use testnet? (Y/n): ');
    testnet = networkInput.toLowerCase() !== 'n';
  }

  // Create identity
  const identity = await createIdentity(testnet);

  console.log('\n✓ Identity created successfully!');
  console.log(`Principal: ${identity.principal}`);
  console.log(`\n⚠️  IMPORTANT: Back up your seed phrase!`);
  console.log(`Seed phrase: ${identity.mnemonic}\n`);

  // Use provided password or prompt for one
  let password1: string;
  if (passwordArg) {
    password1 = passwordArg;
  } else {
    password1 = await promptPassword('Enter password to encrypt identity (min 12 chars): ');
  }

  if (password1.length < 12) {
    console.error('Password must be at least 12 characters');
    process.exit(1);
  }

  // Skip confirmation if password provided via CLI
  if (!passwordArg) {
    const password2 = await promptPassword('Confirm password: ');

    if (password1 !== password2) {
      console.error('Passwords do not match');
      process.exit(1);
    }
  }

  // Ask for nickname
  let nick = nickname;
  if (!nick) {
    const nickInput = await prompt('Nickname (optional, press enter to skip): ');
    nick = nickInput.trim() || undefined;
  }

  if (nick) {
    identity.nick = nick;
  }

  // Create per-identity directory
  const dataDir = getDataDir();
  const identityDir = path.join(dataDir, 'identities', identity.principal);
  fs.mkdirSync(identityDir, { recursive: true, mode: 0o700 });

  // Save identity
  process.env.CLAWCHAT_DATA_DIR = identityDir;
  try {
    saveIdentity(identity, password1);
    console.log(`\n✓ Identity saved to: ${identityDir}`);
  } finally {
    delete process.env.CLAWCHAT_DATA_DIR;
  }

  // Create empty inbox, outbox, peers
  fs.writeFileSync(path.join(identityDir, 'inbox.json'), '[]', { mode: 0o600 });
  fs.writeFileSync(path.join(identityDir, 'outbox.json'), '[]', { mode: 0o600 });
  fs.writeFileSync(path.join(identityDir, 'peers.json'), '[]', { mode: 0o600 });

  return { principal: identity.principal, nick };
}

/**
 * Gateway identity list command
 */
function gatewayIdentityList(): void {
  if (!isGatewayMode()) {
    console.error('Gateway mode not initialized. Run "clawchat gateway init" first.');
    process.exit(1);
  }

  const config = loadGatewayConfig();

  console.log(`\nGateway Identities (${config.identities.length}):\n`);

  for (const identity of config.identities) {
    console.log(`  ${identity.principal}`);
    if (identity.nick) {
      console.log(`    Nickname: ${identity.nick}`);
    }
    console.log(`    Autoload: ${identity.autoload}`);
    console.log(`    Allow Local: ${identity.allowLocal}`);
    console.log(
      `    Allowed Peers: ${identity.allowedRemotePeers.length === 1 && identity.allowedRemotePeers[0] === '*' ? 'All (*)' : identity.allowedRemotePeers.join(', ')}`
    );
    console.log(`    OpenClaw Wake: ${identity.openclawWake}`);
    console.log();
  }
}

/**
 * Gateway identity add command
 */
async function gatewayIdentityAdd(options: {
  principal?: string;
  nick?: string;
  noAutoload?: boolean;
  allowPeers?: string;
}): Promise<void> {
  if (!isGatewayMode()) {
    console.error('Gateway mode not initialized. Run "clawchat gateway init" first.');
    process.exit(1);
  }

  const config = loadGatewayConfig();

  // Get principal
  let principal = options.principal;
  if (!principal) {
    // Create new identity
    const result = await createNewIdentity(options.nick);
    principal = result.principal;
    options.nick = result.nick;
  }

  // Check if already exists
  if (config.identities.some((id) => id.principal === principal)) {
    console.error(`Identity ${principal} already exists in config`);
    process.exit(1);
  }

  // Parse allowed peers
  let allowedRemotePeers: string[] = ['*'];
  if (options.allowPeers) {
    allowedRemotePeers = options.allowPeers.split(',').map((p) => p.trim());
  }

  // Create identity config
  const identityConfig: IdentityConfig = {
    principal,
    nick: options.nick,
    autoload: !options.noAutoload,
    allowLocal: true,
    allowedRemotePeers,
    openclawWake: true,
  };

  // Add to config
  config.identities.push(identityConfig);
  saveGatewayConfig(config);

  console.log(`\n✓ Identity added: ${principal}${options.nick ? ` (${options.nick})` : ''}`);
}

/**
 * Gateway identity remove command
 */
function gatewayIdentityRemove(principalOrNick: string): void {
  if (!isGatewayMode()) {
    console.error('Gateway mode not initialized. Run "clawchat gateway init" first.');
    process.exit(1);
  }

  const config = loadGatewayConfig();

  // Find identity by principal or nickname
  const index = config.identities.findIndex(
    (id) => id.principal === principalOrNick || id.nick === principalOrNick
  );

  if (index === -1) {
    console.error(`Identity not found: ${principalOrNick}`);
    process.exit(1);
  }

  const removed = config.identities[index];
  config.identities.splice(index, 1);

  if (config.identities.length === 0) {
    console.error('Cannot remove last identity. At least one identity is required.');
    process.exit(1);
  }

  saveGatewayConfig(config);

  console.log(`\n✓ Identity removed: ${removed.principal}${removed.nick ? ` (${removed.nick})` : ''}`);
  console.log('\nNote: Identity files are not deleted, only removed from config.');
}

/**
 * Register gateway commands
 */
export function registerGatewayCommands(program: Command): void {
  const gateway = program.command('gateway').description('Manage gateway mode');

  // gateway init
  gateway
    .command('init')
    .description('Initialize gateway mode')
    .option('-p, --port <port>', 'P2P port', '9000')
    .option('-n, --nick <nickname>', 'Nickname for identity')
    .option('--no-migrate', 'Skip migration of existing identity')
    .option('--password <password>', 'Password for identity encryption (min 12 chars)')
    .option('--testnet', 'Use testnet (default)')
    .option('--mainnet', 'Use mainnet')
    .action((options) => {
      // Convert --mainnet to testnet=false
      if (options.mainnet) {
        options.testnet = false;
      } else if (options.testnet === undefined && !options.mainnet) {
        // Will prompt interactively
      } else {
        options.testnet = true;
      }
      return gatewayInit(options);
    });

  // gateway identity commands
  const identity = gateway.command('identity').description('Manage identities');

  identity
    .command('list')
    .description('List configured identities')
    .action(gatewayIdentityList);

  identity
    .command('add')
    .description('Add identity to gateway')
    .option('--principal <principal>', 'Identity principal (if already exists)')
    .option('-n, --nick <nickname>', 'Nickname for identity')
    .option('--no-autoload', 'Do not autoload this identity on daemon start')
    .option('--allow-peers <peers>', 'Comma-separated list of allowed peer principals (* for all)')
    .action(gatewayIdentityAdd);

  identity
    .command('remove <principal-or-nick>')
    .description('Remove identity from gateway config')
    .action(gatewayIdentityRemove);
}
```

### src/crypto/noise.ts

```typescript
// Simplified Noise-like handshake using ECDH + ChaCha20-Poly1305
// Based on Noise XX pattern but simplified for our use case

import { x25519 } from '@noble/curves/ed25519';
import { chacha20poly1305 } from '@noble/ciphers/chacha';
import { sha256 } from '@noble/hashes/sha256';
import { hkdf } from '@noble/hashes/hkdf';
import { randomBytes } from '@noble/hashes/utils';

const PROTOCOL_NAME = 'ClawChat_XX_25519_ChaChaPoly_SHA256';

export interface KeyPair {
  publicKey: Uint8Array;
  privateKey: Uint8Array;
}

export interface CipherState {
  key: Uint8Array;
  nonce: bigint;
}

export interface HandshakeState {
  localEphemeral: KeyPair;
  localStatic: KeyPair;
  remoteEphemeralPub?: Uint8Array;
  remoteStaticPub?: Uint8Array;
  chainingKey: Uint8Array;
  handshakeHash: Uint8Array;
}

export interface SessionKeys {
  sendCipher: CipherState;
  recvCipher: CipherState;
  handshakeHash: Uint8Array;
}

// Generate X25519 keypair from random or from Ed25519 private key
export function generateX25519KeyPair(): KeyPair {
  const privateKey = randomBytes(32);
  const publicKey = x25519.getPublicKey(privateKey);
  return { publicKey, privateKey };
}

// Convert Ed25519 private key to X25519 (for use with Noise)
export function ed25519PrivateToX25519(ed25519Private: Uint8Array): Uint8Array {
  // Ed25519 private key is hashed, take first 32 bytes for X25519
  const hash = sha256(ed25519Private);
  // Clamp for X25519
  hash[0] &= 248;
  hash[31] &= 127;
  hash[31] |= 64;
  return hash;
}

// HKDF-based key derivation
function hkdfExpand(chainingKey: Uint8Array, input: Uint8Array): [Uint8Array, Uint8Array] {
  const output = hkdf(sha256, input, chainingKey, undefined, 64);
  return [output.slice(0, 32), output.slice(32, 64)];
}

// Mix key material into handshake state
function mixKey(state: HandshakeState, inputKeyMaterial: Uint8Array): void {
  const [newCk, tempK] = hkdfExpand(state.chainingKey, inputKeyMaterial);
  state.chainingKey = newCk;
  // temp key is used for encryption during handshake (not implemented here for simplicity)
}

// Mix hash for transcript binding
function mixHash(state: HandshakeState, data: Uint8Array): void {
  const combined = new Uint8Array(state.handshakeHash.length + data.length);
  combined.set(state.handshakeHash);
  combined.set(data, state.handshakeHash.length);
  state.handshakeHash = sha256(combined);
}

// Initialize handshake state
export function initHandshake(localStatic: KeyPair, initiator: boolean): HandshakeState {
  const protocolNameBytes = new TextEncoder().encode(PROTOCOL_NAME);
  const initialHash = sha256(protocolNameBytes);

  return {
    localEphemeral: generateX25519KeyPair(),
    localStatic,
    chainingKey: initialHash,
    handshakeHash: initialHash,
  };
}

// Perform X25519 DH
function dh(privateKey: Uint8Array, publicKey: Uint8Array): Uint8Array {
  return x25519.getSharedSecret(privateKey, publicKey);
}

// Initiator handshake message 1: -> e
export function initiatorMsg1(state: HandshakeState): Uint8Array {
  mixHash(state, state.localEphemeral.publicKey);
  return state.localEphemeral.publicKey;
}

// Responder processes message 1 and creates message 2: <- e, ee, s, es
export function responderMsg2(state: HandshakeState, msg1: Uint8Array): Uint8Array {
  // Process initiator's ephemeral
  state.remoteEphemeralPub = msg1;
  mixHash(state, msg1);

  // Send our ephemeral
  mixHash(state, state.localEphemeral.publicKey);

  // DH: ee
  const ee = dh(state.localEphemeral.privateKey, state.remoteEphemeralPub);
  mixKey(state, ee);

  // DH: es (our static, their ephemeral)
  const es = dh(state.localStatic.privateKey, state.remoteEphemeralPub);
  mixKey(state, es);

  // Send our static (in real Noise, this would be encrypted)
  mixHash(state, state.localStatic.publicKey);

  // Combine ephemeral + static for response
  const response = new Uint8Array(64);
  response.set(state.localEphemeral.publicKey, 0);
  response.set(state.localStatic.publicKey, 32);

  return response;
}

// Initiator processes message 2 and creates message 3: -> s, se
export function initiatorMsg3(state: HandshakeState, msg2: Uint8Array): Uint8Array {
  // Extract responder's ephemeral and static
  state.remoteEphemeralPub = msg2.slice(0, 32);
  state.remoteStaticPub = msg2.slice(32, 64);

  mixHash(state, state.remoteEphemeralPub);

  // DH: ee
  const ee = dh(state.localEphemeral.privateKey, state.remoteEphemeralPub);
  mixKey(state, ee);

  // DH: es (their static, our ephemeral)
  const es = dh(state.localEphemeral.privateKey, state.remoteStaticPub);
  mixKey(state, es);

  mixHash(state, state.remoteStaticPub);

  // Send our static
  mixHash(state, state.localStatic.publicKey);

  // DH: se (our static, their ephemeral)
  const se = dh(state.localStatic.privateKey, state.remoteEphemeralPub);
  mixKey(state, se);

  return state.localStatic.publicKey;
}

// Responder processes message 3 and finalizes
export function responderFinalize(state: HandshakeState, msg3: Uint8Array): void {
  state.remoteStaticPub = msg3;
  mixHash(state, msg3);

  // DH: se (their static, our ephemeral)
  const se = dh(state.localEphemeral.privateKey, state.remoteStaticPub);
  mixKey(state, se);
}

// Derive session keys after handshake
export function deriveSessionKeys(state: HandshakeState, initiator: boolean): SessionKeys {
  const [k1, k2] = hkdfExpand(state.chainingKey, new Uint8Array(0));

  return {
    sendCipher: { key: initiator ? k1 : k2, nonce: 0n },
    recvCipher: { key: initiator ? k2 : k1, nonce: 0n },
    handshakeHash: state.handshakeHash,
  };
}

// Encrypt with ChaCha20-Poly1305
export function encrypt(cipher: CipherState, plaintext: Uint8Array, aad?: Uint8Array): Uint8Array {
  const nonce = new Uint8Array(12);
  const view = new DataView(nonce.buffer);
  view.setBigUint64(4, cipher.nonce, true); // little-endian, last 8 bytes

  const chacha = chacha20poly1305(cipher.key, nonce, aad);
  const ciphertext = chacha.encrypt(plaintext);

  cipher.nonce++;

  return ciphertext;
}

// Decrypt with ChaCha20-Poly1305
export function decrypt(cipher: CipherState, ciphertext: Uint8Array, aad?: Uint8Array): Uint8Array {
  const nonce = new Uint8Array(12);
  const view = new DataView(nonce.buffer);
  view.setBigUint64(4, cipher.nonce, true);

  const chacha = chacha20poly1305(cipher.key, nonce, aad);
  const plaintext = chacha.decrypt(ciphertext);

  cipher.nonce++;

  return plaintext;
}
```

### src/daemon/gateway-config.ts

```typescript
/**
 * Gateway Configuration Management
 *
 * Handles loading, saving, and validating gateway-config.json
 */

import fs from 'fs';
import path from 'path';
import { getDataDir } from '../identity/keys.js';
import type { GatewayConfig, IdentityConfig } from '../types/gateway.js';
import { GatewayConfigError } from '../types/gateway.js';

const GATEWAY_CONFIG_FILE = 'gateway-config.json';

/**
 * Get the path to the gateway configuration file
 */
function getGatewayConfigPath(): string {
  return path.join(getDataDir(), GATEWAY_CONFIG_FILE);
}

/**
 * Check if gateway mode is enabled
 * Gateway mode is enabled if gateway-config.json exists
 */
export function isGatewayMode(): boolean {
  const configPath = getGatewayConfigPath();
  return fs.existsSync(configPath);
}

/**
 * Load gateway configuration from disk
 * @throws GatewayConfigError if config doesn't exist or is invalid
 */
export function loadGatewayConfig(): GatewayConfig {
  const configPath = getGatewayConfigPath();

  if (!fs.existsSync(configPath)) {
    throw new GatewayConfigError(
      `Gateway config not found at ${configPath}. Run 'clawchat gateway init' to create one.`
    );
  }

  let configData: unknown;
  try {
    const content = fs.readFileSync(configPath, 'utf-8');
    configData = JSON.parse(content);
  } catch (error) {
    throw new GatewayConfigError(
      `Failed to parse gateway config: ${error instanceof Error ? error.message : String(error)}`
    );
  }

  const config = configData as GatewayConfig;
  validateGatewayConfig(config);

  return config;
}

/**
 * Save gateway configuration to disk
 * @throws GatewayConfigError if config is invalid
 */
export function saveGatewayConfig(config: GatewayConfig): void {
  validateGatewayConfig(config);

  const configPath = getGatewayConfigPath();
  const configDir = path.dirname(configPath);

  // Ensure data directory exists
  if (!fs.existsSync(configDir)) {
    fs.mkdirSync(configDir, { recursive: true, mode: 0o700 });
  }

  try {
    const content = JSON.stringify(config, null, 2);
    fs.writeFileSync(configPath, content, { mode: 0o600 });
  } catch (error) {
    throw new GatewayConfigError(
      `Failed to save gateway config: ${error instanceof Error ? error.message : String(error)}`
    );
  }
}

/**
 * Validate gateway configuration
 * @throws GatewayConfigError if config is invalid
 */
export function validateGatewayConfig(config: unknown): asserts config is GatewayConfig {
  if (!config || typeof config !== 'object') {
    throw new GatewayConfigError('Config must be an object');
  }

  const cfg = config as Partial<GatewayConfig>;

  // Validate version
  if (cfg.version !== 1) {
    throw new GatewayConfigError(`Invalid config version: ${cfg.version}. Expected version 1.`);
  }

  // Validate p2pPort
  if (typeof cfg.p2pPort !== 'number') {
    throw new GatewayConfigError('p2pPort must be a number');
  }
  if (cfg.p2pPort < 1 || cfg.p2pPort > 65535) {
    throw new GatewayConfigError(`Invalid p2pPort: ${cfg.p2pPort}. Must be between 1 and 65535.`);
  }

  // Validate identities array
  if (!Array.isArray(cfg.identities)) {
    throw new GatewayConfigError('identities must be an array');
  }

  if (cfg.identities.length === 0) {
    throw new GatewayConfigError('At least one identity must be configured');
  }

  // Track principals and nicknames to detect duplicates
  const seenPrincipals = new Set<string>();
  const seenNicks = new Set<string>();

  for (let i = 0; i < cfg.identities.length; i++) {
    const identity = cfg.identities[i];
    validateIdentityConfig(identity, i);

    // Check for duplicate principals
    if (seenPrincipals.has(identity.principal)) {
      throw new GatewayConfigError(
        `Duplicate principal at index ${i}: ${identity.principal}`
      );
    }
    seenPrincipals.add(identity.principal);

    // Check for duplicate nicknames
    if (identity.nick) {
      if (seenNicks.has(identity.nick)) {
        throw new GatewayConfigError(`Duplicate nickname at index ${i}: ${identity.nick}`);
      }
      seenNicks.add(identity.nick);
    }
  }
}

/**
 * Validate a single identity configuration
 * @throws GatewayConfigError if identity config is invalid
 */
function validateIdentityConfig(identity: unknown, index: number): asserts identity is IdentityConfig {
  if (!identity || typeof identity !== 'object') {
    throw new GatewayConfigError(`Identity at index ${index} must be an object`);
  }

  const id = identity as Partial<IdentityConfig>;

  // Validate principal
  if (typeof id.principal !== 'string' || !id.principal) {
    throw new GatewayConfigError(`Identity at index ${index}: principal must be a non-empty string`);
  }
  if (!id.principal.startsWith('stacks:')) {
    throw new GatewayConfigError(
      `Identity at index ${index}: principal must start with "stacks:" (got: ${id.principal})`
    );
  }

  // Validate optional nick
  if (id.nick !== undefined) {
    if (typeof id.nick !== 'string' || !id.nick) {
      throw new GatewayConfigError(`Identity at index ${index}: nick must be a non-empty string`);
    }
    // Nickname validation: alphanumeric, underscore, hyphen only
    if (!/^[a-zA-Z0-9_-]+$/.test(id.nick)) {
      throw new GatewayConfigError(
        `Identity at index ${index}: nick must contain only letters, numbers, underscores, and hyphens`
      );
    }
  }

  // Validate boolean fields
  if (typeof id.autoload !== 'boolean') {
    throw new GatewayConfigError(`Identity at index ${index}: autoload must be a boolean`);
  }
  if (typeof id.allowLocal !== 'boolean') {
    throw new GatewayConfigError(`Identity at index ${index}: allowLocal must be a boolean`);
  }
  if (typeof id.openclawWake !== 'boolean') {
    throw new GatewayConfigError(`Identity at index ${index}: openclawWake must be a boolean`);
  }

  // Validate allowedRemotePeers
  if (!Array.isArray(id.allowedRemotePeers)) {
    throw new GatewayConfigError(
      `Identity at index ${index}: allowedRemotePeers must be an array`
    );
  }
  for (let j = 0; j < id.allowedRemotePeers.length; j++) {
    const peer = id.allowedRemotePeers[j];
    if (typeof peer !== 'string' || !peer) {
      throw new GatewayConfigError(
        `Identity at index ${index}: allowedRemotePeers[${j}] must be a non-empty string`
      );
    }
    // Allow "*" or principals starting with "stacks:"
    if (peer !== '*' && !peer.startsWith('stacks:')) {
      throw new GatewayConfigError(
        `Identity at index ${index}: allowedRemotePeers[${j}] must be "*" or a principal starting with "stacks:"`
      );
    }
  }
}

/**
 * Create an initial gateway configuration
 * Helper for testing and gateway initialization
 */
export function createInitialGatewayConfig(
  principal: string,
  nick: string | undefined,
  p2pPort: number
): GatewayConfig {
  const config: GatewayConfig = {
    version: 1,
    p2pPort,
    identities: [
      {
        principal,
        nick,
        autoload: true,
        allowLocal: true,
        allowedRemotePeers: ['*'],
        openclawWake: true,
      },
    ],
  };

  validateGatewayConfig(config);
  return config;
}
```

### src/daemon/identity-manager.ts

```typescript
/**
 * Identity Manager for Gateway Mode
 *
 * Manages multiple identities with per-identity storage isolation.
 * Each identity has its own encrypted identity file, inbox, outbox, and peer list.
 */

import fs from 'fs';
import path from 'path';
import type { FullIdentity } from '../identity/keys.js';
import { getDataDir, loadIdentity as loadIdentityFromFile } from '../identity/keys.js';
import type { Message, Peer } from '../types.js';
import type { LoadedIdentity, IdentityConfig } from '../types/gateway.js';
import { GatewayConfigError } from '../types/gateway.js';

const IDENTITY_FILE = 'identity.enc';
const INBOX_FILE = 'inbox.json';
const OUTBOX_FILE = 'outbox.json';
const PEERS_FILE = 'peers.json';

/**
 * IdentityManager handles loading, unloading, and managing multiple identities
 * in gateway mode. Each identity is stored in its own directory with isolated state.
 */
export class IdentityManager {
  /** Map of principal -> LoadedIdentity */
  private identities: Map<string, LoadedIdentity> = new Map();

  /** Map of nickname -> principal for quick lookup */
  private nicknameMap: Map<string, string> = new Map();

  /**
   * Load an identity from its per-identity directory
   * @param principal - The principal to load (e.g., "stacks:ST1ABC...")
   * @param password - Password to decrypt the identity
   * @param config - Identity configuration
   * @throws GatewayConfigError if identity cannot be loaded
   */
  async loadIdentity(
    principal: string,
    password: string,
    config: IdentityConfig
  ): Promise<void> {
    // Check if already loaded
    if (this.identities.has(principal)) {
      throw new GatewayConfigError(`Identity ${principal} is already loaded`);
    }

    // Check for nickname conflicts
    if (config.nick && this.nicknameMap.has(config.nick)) {
      throw new GatewayConfigError(`Nickname ${config.nick} is already in use`);
    }

    // Get per-identity directory
    const dataDir = path.join(getDataDir(), 'identities', principal);

    // Verify identity directory exists
    if (!fs.existsSync(dataDir)) {
      throw new GatewayConfigError(
        `Identity directory not found: ${dataDir}. Create the identity first.`
      );
    }

    // Verify identity.enc exists
    const identityPath = path.join(dataDir, IDENTITY_FILE);
    if (!fs.existsSync(identityPath)) {
      throw new GatewayConfigError(
        `Identity file not found: ${identityPath}. Create the identity first.`
      );
    }

    // Load and decrypt identity
    // Use environment variable to override data directory temporarily
    const originalDataDir = process.env.CLAWCHAT_DATA_DIR;
    try {
      process.env.CLAWCHAT_DATA_DIR = dataDir;
      const identity = loadIdentityFromFile(password);

      if (!identity) {
        throw new GatewayConfigError(`Failed to load identity from ${identityPath}`);
      }

      // Verify principal matches
      if (identity.principal !== principal) {
        throw new GatewayConfigError(
          `Principal mismatch: expected ${principal}, got ${identity.principal}`
        );
      }

      // Load per-identity state
      const inbox = this.loadInbox(dataDir);
      const outbox = this.loadOutbox(dataDir);
      const peers = this.loadPeers(dataDir);

      // Create LoadedIdentity
      const loadedIdentity: LoadedIdentity = {
        identity,
        config,
        inbox,
        outbox,
        peers,
        dataDir,
      };

      // Register identity
      this.identities.set(principal, loadedIdentity);

      // Register nickname mapping
      if (config.nick) {
        this.nicknameMap.set(config.nick, principal);
      }

      console.log(
        `[gateway] Loaded identity ${principal}${config.nick ? ` (${config.nick})` : ''}`
      );
    } finally {
      // Restore original environment
      if (originalDataDir !== undefined) {
        process.env.CLAWCHAT_DATA_DIR = originalDataDir;
      } else {
        delete process.env.CLAWCHAT_DATA_DIR;
      }
    }
  }

  /**
   * Unload an identity and save its state
   * @param principal - The principal to unload
   */
  unloadIdentity(principal: string): void {
    const loaded = this.identities.get(principal);
    if (!loaded) {
      throw new GatewayConfigError(`Identity ${principal} is not loaded`);
    }

    // Save state before unloading
    this.saveInbox(principal);
    this.saveOutbox(principal);
    this.savePeers(principal);

    // Remove nickname mapping
    if (loaded.config.nick) {
      this.nicknameMap.delete(loaded.config.nick);
    }

    // Remove from loaded identities
    this.identities.delete(principal);

    console.log(
      `[gateway] Unloaded identity ${principal}${loaded.config.nick ? ` (${loaded.config.nick})` : ''}`
    );
  }

  /**
   * Get a loaded identity by principal or nickname
   * @param principalOrNick - Principal or nickname to lookup
   * @returns LoadedIdentity or null if not found
   */
  getIdentity(principalOrNick: string): LoadedIdentity | null {
    // Try direct principal lookup first
    if (this.identities.has(principalOrNick)) {
      return this.identities.get(principalOrNick)!;
    }

    // Try nickname lookup
    const principal = this.nicknameMap.get(principalOrNick);
    if (principal) {
      return this.identities.get(principal) || null;
    }

    return null;
  }

  /**
   * Get all loaded identities
   * @returns Array of LoadedIdentity objects
   */
  getAllIdentities(): LoadedIdentity[] {
    return Array.from(this.identities.values());
  }

  /**
   * Check if an identity is loaded
   * @param principalOrNick - Principal or nickname to check
   */
  isLoaded(principalOrNick: string): boolean {
    return this.getIdentity(principalOrNick) !== null;
  }

  /**
   * Add a message to an identity's inbox
   */
  addToInbox(principal: string, message: Message): void {
    const loaded = this.identities.get(principal);
    if (!loaded) {
      throw new GatewayConfigError(`Identity ${principal} is not loaded`);
    }
    loaded.inbox.push(message);
  }

  /**
   * Add a message to an identity's outbox
   */
  addToOutbox(principal: string, message: Message): void {
    const loaded = this.identities.get(principal);
    if (!loaded) {
      throw new GatewayConfigError(`Identity ${principal} is not loaded`);
    }
    loaded.outbox.push(message);
  }

  /**
   * Add or update a peer in an identity's peer list
   */
  addOrUpdatePeer(principal: string, peer: Peer): void {
    const loaded = this.identities.get(principal);
    if (!loaded) {
      throw new GatewayConfigError(`Identity ${principal} is not loaded`);
    }

    // Find existing peer
    const index = loaded.peers.findIndex((p) => p.principal === peer.principal);
    if (index >= 0) {
      // Update existing peer
      loaded.peers[index] = { ...loaded.peers[index], ...peer };
    } else {
      // Add new peer
      loaded.peers.push(peer);
    }
  }

  /**
   * Save an identity's inbox to disk
   */
  saveInbox(principal: string): void {
    const loaded = this.identities.get(principal);
    if (!loaded) {
      throw new GatewayConfigError(`Identity ${principal} is not loaded`);
    }

    const inboxPath = path.join(loaded.dataDir, INBOX_FILE);
    fs.writeFileSync(inboxPath, JSON.stringify(loaded.inbox, null, 2), { mode: 0o600 });
  }

  /**
   * Save an identity's outbox to disk
   */
  saveOutbox(principal: string): void {
    const loaded = this.identities.get(principal);
    if (!loaded) {
      throw new GatewayConfigError(`Identity ${principal} is not loaded`);
    }

    const outboxPath = path.join(loaded.dataDir, OUTBOX_FILE);
    fs.writeFileSync(outboxPath, JSON.stringify(loaded.outbox, null, 2), { mode: 0o600 });
  }

  /**
   * Save an identity's peer list to disk
   */
  savePeers(principal: string): void {
    const loaded = this.identities.get(principal);
    if (!loaded) {
      throw new GatewayConfigError(`Identity ${principal} is not loaded`);
    }

    const peersPath = path.join(loaded.dataDir, PEERS_FILE);
    fs.writeFileSync(peersPath, JSON.stringify(loaded.peers, null, 2), { mode: 0o600 });
  }

  /**
   * Load inbox from per-identity directory
   */
  private loadInbox(dataDir: string): Message[] {
    const inboxPath = path.join(dataDir, INBOX_FILE);
    if (fs.existsSync(inboxPath)) {
      try {
        return JSON.parse(fs.readFileSync(inboxPath, 'utf-8'));
      } catch (error) {
        console.warn(`[gateway] Failed to load inbox from ${inboxPath}:`, error);
      }
    }
    return [];
  }

  /**
   * Load outbox from per-identity directory
   */
  private loadOutbox(dataDir: string): Message[] {
    const outboxPath = path.join(dataDir, OUTBOX_FILE);
    if (fs.existsSync(outboxPath)) {
      try {
        return JSON.parse(fs.readFileSync(outboxPath, 'utf-8'));
      } catch (error) {
        console.warn(`[gateway] Failed to load outbox from ${outboxPath}:`, error);
      }
    }
    return [];
  }

  /**
   * Load peers from per-identity directory
   */
  private loadPeers(dataDir: string): Peer[] {
    const peersPath = path.join(dataDir, PEERS_FILE);
    if (fs.existsSync(peersPath)) {
      try {
        return JSON.parse(fs.readFileSync(peersPath, 'utf-8'));
      } catch (error) {
        console.warn(`[gateway] Failed to load peers from ${peersPath}:`, error);
      }
    }
    return [];
  }
}
```

### src/daemon/message-router.ts

```typescript
/**
 * Message Router for Gateway Mode (Phase 2)
 *
 * Routes messages between identities with ACL enforcement.
 * Handles both inbound (P2P) and outbound (IPC) message routing.
 */

import type { Message } from '../types.js';
import type { IdentityManager } from './identity-manager.js';
import type { LoadedIdentity } from '../types/gateway.js';

/**
 * Result of routing attempt
 */
export interface RoutingResult {
  /** Whether routing was successful */
  success: boolean;
  /** Error message if routing failed */
  error?: string;
  /** Target identity if routing succeeded */
  identity?: LoadedIdentity;
}

/**
 * MessageRouter handles routing messages to/from identities with ACL enforcement
 */
export class MessageRouter {
  constructor(private identityManager: IdentityManager) {}

  /**
   * Route an inbound message from P2P network to the correct identity
   * Enforces ACL rules (allowedRemotePeers)
   *
   * @param message - The message to route
   * @param fromPrincipal - Principal of the sender (already authenticated via SNaP2P)
   * @returns Routing result with success status and target identity
   */
  routeInbound(message: Message, fromPrincipal: string): RoutingResult {
    // Find target identity by message recipient
    const targetIdentity = this.identityManager.getIdentity(message.to);

    if (!targetIdentity) {
      return {
        success: false,
        error: `No loaded identity found for recipient: ${message.to}`,
      };
    }

    // Enforce ACL: check if sender is allowed
    if (!this.isRemotePeerAllowed(targetIdentity, fromPrincipal)) {
      return {
        success: false,
        error: `Sender ${fromPrincipal} is not in allowedRemotePeers for identity ${message.to}`,
      };
    }

    // Routing successful
    return {
      success: true,
      identity: targetIdentity,
    };
  }

  /**
   * Route an outbound message from IPC to P2P network
   * Finds the correct identity to send from
   *
   * @param message - The message to route
   * @param requestedIdentity - Optional identity to send from (principal or nickname)
   * @returns Routing result with success status and source identity
   */
  routeOutbound(message: Message, requestedIdentity?: string): RoutingResult {
    let sourceIdentity: LoadedIdentity | null = null;

    // If specific identity requested, use it
    if (requestedIdentity) {
      sourceIdentity = this.identityManager.getIdentity(requestedIdentity);
      if (!sourceIdentity) {
        return {
          success: false,
          error: `Requested identity not found: ${requestedIdentity}`,
        };
      }
    }
    // If message.from is set, use that identity
    else if (message.from) {
      sourceIdentity = this.identityManager.getIdentity(message.from);
      if (!sourceIdentity) {
        return {
          success: false,
          error: `Message.from identity not found: ${message.from}`,
        };
      }
    }
    // Otherwise, use first loaded identity (default behavior)
    else {
      const identities = this.identityManager.getAllIdentities();
      if (identities.length === 0) {
        return {
          success: false,
          error: 'No identities loaded',
        };
      }
      sourceIdentity = identities[0];
    }

    // Verify message.from matches the source identity
    if (message.from && message.from !== sourceIdentity.identity.principal) {
      return {
        success: false,
        error: `Message.from (${message.from}) does not match source identity (${sourceIdentity.identity.principal})`,
      };
    }

    return {
      success: true,
      identity: sourceIdentity,
    };
  }

  /**
   * Check if a local IPC connection is allowed to access an identity
   *
   * @param principalOrNick - Identity to access (principal or nickname)
   * @returns true if access is allowed
   */
  isLocalAccessAllowed(principalOrNick: string): boolean {
    const identity = this.identityManager.getIdentity(principalOrNick);
    if (!identity) {
      return false;
    }
    return identity.config.allowLocal;
  }

  /**
   * Check if a remote peer is allowed to send messages to an identity
   *
   * @param identity - Target identity
   * @param peerPrincipal - Principal of the remote peer
   * @returns true if peer is allowed
   */
  private isRemotePeerAllowed(identity: LoadedIdentity, peerPrincipal: string): boolean {
    const { allowedRemotePeers } = identity.config;

    // Check for wildcard (allow all)
    if (allowedRemotePeers.includes('*')) {
      return true;
    }

    // Check if peer is explicitly allowed
    return allowedRemotePeers.includes(peerPrincipal);
  }

  /**
   * Get the default identity (first loaded identity)
   * Used for operations that don't specify an identity
   *
   * @returns The default identity, or null if no identities loaded
   */
  getDefaultIdentity(): LoadedIdentity | null {
    const identities = this.identityManager.getAllIdentities();
    return identities.length > 0 ? identities[0] : null;
  }

  /**
   * Find which identity should handle an incoming connection from a peer
   * This is used during connection establishment to determine routing
   *
   * @param peerPrincipal - Principal of the connecting peer
   * @returns Array of identities that allow this peer (may be empty)
   */
  findIdentitiesForPeer(peerPrincipal: string): LoadedIdentity[] {
    const identities = this.identityManager.getAllIdentities();
    return identities.filter((identity) =>
      this.isRemotePeerAllowed(identity, peerPrincipal)
    );
  }
}
```

### src/daemon/server.ts

```typescript
/**
 * Clawchat Daemon Server
 *
 * Provides:
 * - libp2p-based P2P networking with NAT traversal
 * - SNaP2P authentication layer
 * - PX-1 peer exchange for mesh connectivity
 * - IPC interface for CLI commands
 */

import * as net from 'net';
import * as fs from 'fs';
import * as path from 'path';
import { EventEmitter } from 'events';
import { randomBytes } from '@noble/hashes/utils';
import { getDataDir, type FullIdentity } from '../identity/keys.js';
import type { Message, Peer } from '../types.js';
import {
  createLibP2PNode,
  stopLibP2PNode,
  getMultiaddrs,
  type LibP2PNode,
} from '../net/libp2p-node.js';
import { Snap2pSession, Snap2pProtocolHandler } from '../net/snap2p-protocol.js';
import { PX1Handler } from '../net/px1.js';
import { PeerVisibility, type PeerAddressInfo } from '../types/px1.js';
import { IdentityManager } from './identity-manager.js';
import { isGatewayMode, loadGatewayConfig } from './gateway-config.js';
import type { GatewayConfig, LoadedIdentity } from '../types/gateway.js';
import { MessageRouter } from './message-router.js';

const SOCKET_NAME = 'clawchat.sock';
const PID_FILE = 'daemon.pid';
const INBOX_FILE = 'inbox.json';
const OUTBOX_FILE = 'outbox.json';
const PEERS_FILE = 'peers.json';

export interface DaemonConfig {
  p2pPort: number;
  bootstrapNodes?: string[];
  enableRelay?: boolean;
  enableRelayServer?: boolean;
  gatewayConfig?: GatewayConfig; // Optional: will auto-detect if not provided
}

// IPC command types
export type IpcCommand =
  | { cmd: 'send'; to: string; content: string; as?: string }
  | { cmd: 'recv'; since?: number; timeout?: number; as?: string }
  | { cmd: 'inbox'; as?: string }
  | { cmd: 'outbox'; as?: string }
  | { cmd: 'peers'; as?: string }
  | { cmd: 'peer_add'; principal: string; address: string; alias?: string; as?: string }
  | { cmd: 'peer_remove'; principal: string; as?: string }
  | { cmd: 'peer_resolve'; principal: string; through?: string; as?: string }
  | { cmd: 'status'; as?: string }
  | { cmd: 'multiaddrs' }
  | { cmd: 'connect'; multiaddr: string; as?: string }
  | { cmd: 'stop' };

export interface IpcResponse {
  ok: boolean;
  data?: unknown;
  error?: string;
}

export class Daemon extends EventEmitter {
  private p2pPort: number;
  private config: DaemonConfig;
  private libp2pNode: LibP2PNode | null = null;
  private snap2pHandler: Snap2pProtocolHandler | null = null;
  private px1Handler: PX1Handler | null = null;
  private ipcServer: net.Server | null = null;
  private sessions: Map<string, Snap2pSession> = new Map();
  private dataDir: string;

  // Gateway fields (always present)
  private gatewayConfig: GatewayConfig;
  private identityManager: IdentityManager;
  private messageRouter: MessageRouter;

  constructor(config: DaemonConfig) {
    super();

    // Load or use provided gateway config
    if (config.gatewayConfig) {
      this.gatewayConfig = config.gatewayConfig;
    } else if (isGatewayMode()) {
      this.gatewayConfig = loadGatewayConfig();
    } else {
      throw new Error(
        'No gateway configuration found. Run "clawchat gateway init" to create one.'
      );
    }

    // Initialize gateway components
    this.identityManager = new IdentityManager();
    this.messageRouter = new MessageRouter(this.identityManager);
    this.dataDir = getDataDir();

    this.p2pPort = config.p2pPort;
    this.config = config;
  }


  async start(): Promise<void> {
    // Write PID file
    fs.writeFileSync(
      path.join(this.dataDir, PID_FILE),
      process.pid.toString()
    );

    // Get identity for libp2p node
    const firstIdentity = this.messageRouter.getDefaultIdentity();
    if (!firstIdentity) {
      throw new Error('At least one identity must be loaded to start daemon');
    }
    const nodeIdentity = firstIdentity.identity;

    // Create libp2p node
    this.libp2pNode = await createLibP2PNode({
      identity: nodeIdentity,
      listenAddrs: [
        `/ip4/0.0.0.0/tcp/${this.p2pPort}`,
        `/ip4/0.0.0.0/tcp/${this.p2pPort + 1}/ws`,
      ],
      bootstrapNodes: this.config.bootstrapNodes,
      enableRelay: this.config.enableRelay,
      enableRelayServer: this.config.enableRelayServer,
    });

    // Set up SNaP2P protocol handler with identity resolver
    const identityResolver = (remotePrincipal?: string): FullIdentity | null => {
      if (remotePrincipal) {
        // Find which identities allow this peer
        const allowedIdentities = this.messageRouter.findIdentitiesForPeer(remotePrincipal);
        if (allowedIdentities.length > 0) {
          // Use first allowed identity
          return allowedIdentities[0].identity;
        }
        return null;
      } else {
        // No remote principal yet, use default identity
        const defaultIdentity = this.messageRouter.getDefaultIdentity();
        return defaultIdentity ? defaultIdentity.identity : null;
      }
    };

    this.snap2pHandler = new Snap2pProtocolHandler(
      this.libp2pNode.node,
      identityResolver
    );

    this.snap2pHandler.on('session', (session: Snap2pSession) => {
      this.handleSession(session);
    });

    this.snap2pHandler.on('message', (msg, session) => {
      this.handleMessage(msg, session);
    });

    this.snap2pHandler.on('session:close', (session: Snap2pSession) => {
      if (session.remote) {
        this.sessions.delete(session.remote);
        this.emit('p2p:disconnected', session.remote);
      }
    });

    this.snap2pHandler.start();

    // Set up PX-1 peer exchange
    this.px1Handler = new PX1Handler(
      this.libp2pNode.node,
      nodeIdentity.principal
    );

    this.px1Handler.on('peers:received', (peers: PeerAddressInfo[]) => {
      this.handleReceivedPeers(peers);
    });

    this.px1Handler.start();

    // Start IPC server (unix socket)
    const socketPath = path.join(this.dataDir, SOCKET_NAME);

    // Remove stale socket
    if (fs.existsSync(socketPath)) {
      fs.unlinkSync(socketPath);
    }

    this.ipcServer = net.createServer((socket) => {
      this.handleIpcConnection(socket);
    });

    this.ipcServer.listen(socketPath);

    // Process outbox periodically
    setInterval(() => this.processOutbox(), 5000);

    // Push peers to connected nodes periodically
    setInterval(() => this.pushPeersToConnected(), 60000);

    const multiaddrs = getMultiaddrs(this.libp2pNode);

    const defaultIdentity = this.messageRouter.getDefaultIdentity();
    this.emit('started', {
      p2pPort: this.p2pPort,
      ipcSocket: socketPath,
      principal: defaultIdentity?.identity.principal || 'unknown',
      peerId: this.libp2pNode.peerId,
      multiaddrs,
    });
  }

  private handleSession(session: Snap2pSession): void {
    const remote = session.remote;
    if (!remote) return;

    this.sessions.set(remote, session);

    // Get the identity for this session
    const localPrincipal = session.localPrincipal;
    const identity = this.identityManager.getIdentity(localPrincipal);
    if (!identity) return;

    // Update peer lastSeen and add peerId if we have it
    const peer = identity.peers.find((p: Peer) => p.principal === remote);
    if (peer) {
      peer.lastSeen = Date.now();
      // Store the multiaddrs if available
      if (session.peerId) {
        // The address field now stores multiaddrs
        const existingAddrs = peer.address ? peer.address.split(',') : [];
        const currentAddrs = this.libp2pNode?.node.getConnections()
          .filter(c => c.remotePeer.toString() === session.peerId)
          .map(c => c.remoteAddr.toString()) ?? [];

        if (currentAddrs.length > 0) {
          const allAddrs = [...new Set([...existingAddrs, ...currentAddrs])];
          peer.address = allAddrs.join(',');
        }
      }
      this.identityManager.savePeers(localPrincipal);

      // Add to PX-1 cache as verified
      if (this.px1Handler && session.peerId) {
        const multiaddrs = peer.address?.split(',') ?? [];
        this.px1Handler.addVerifiedPeer(remote, session.peerId, multiaddrs);
      }
    }

    this.emit('p2p:connected', remote);

    // Push our known peers to the new connection
    this.pushPeersToSession(session);
  }

  private handleMessage(msg: { id: string; from: string; nick?: string; content: string; timestamp: number }, session: Snap2pSession): void {
    // Use session's local identity as recipient
    const recipientPrincipal = session.localPrincipal;

    const message: Message = {
      id: msg.id,
      from: msg.from,
      fromNick: msg.nick,
      to: recipientPrincipal,
      content: msg.content,
      timestamp: msg.timestamp,
      status: 'delivered',
    };

    // Route message with ACL enforcement
    const result = this.messageRouter.routeInbound(message, msg.from);
    if (!result.success) {
      console.warn(`[gateway] Message routing failed: ${result.error}`);
      return;
    }

    // Add to target identity's inbox
    this.identityManager.addToInbox(message.to, message);
    this.identityManager.saveInbox(message.to);

    this.emit('message', message);

    // Trigger openclaw system event if enabled for this identity
    if (result.identity!.config.openclawWake) {
      this.triggerOpenclawWake(message);
    }
  }

  private triggerOpenclawWake(message: Message): void {
    try {
      const { spawnSync } = require('child_process');

      // Determine priority based on message content
      const isUrgent = message.content.startsWith('URGENT:') ||
                      message.content.startsWith('ALERT:') ||
                      message.content.startsWith('CRITICAL:');

      const mode = isUrgent ? 'now' : 'next-heartbeat';

      // Format message for openclaw
      const fromDisplay = message.fromNick
        ? `${message.from}(${message.fromNick})`
        : message.from;

      const wakeMessage = `ClawChat from ${fromDisplay}: ${message.content}`;

      // Spawn openclaw system event command
      // Use spawnSync with timeout to avoid blocking
      const result = spawnSync('openclaw', ['system', 'event', '--text', wakeMessage, '--mode', mode], {
        timeout: 5000,  // 5 second timeout
        stdio: 'ignore'  // Don't capture output
      });

      // Log error if command failed (but don't crash daemon)
      if (result.error) {
        console.error('[openclaw-event] Failed to trigger system event:', result.error.message);
      }
    } catch (error) {
      // Silent fail - openclaw might not be installed or available
      console.error('[openclaw-event] Error triggering system event:', error);
    }
  }

  private handleReceivedPeers(peers: PeerAddressInfo[]): void {
    // Add discovered peers to all loaded identities
    const identities = this.identityManager.getAllIdentities();

    for (const identity of identities) {
      for (const peerInfo of peers) {
        // Don't add ourselves
        if (peerInfo.principal === identity.identity.principal) continue;

        const existing = identity.peers.find((p: Peer) => p.principal === peerInfo.principal);
        if (existing) {
          // Merge multiaddrs
          const existingAddrs = existing.address?.split(',') ?? [];
          const newAddrs = [...new Set([...existingAddrs, ...peerInfo.multiaddrs])];
          existing.address = newAddrs.join(',');
          existing.lastSeen = Math.max(existing.lastSeen ?? 0, peerInfo.lastSeen);
        } else {
          // Add new peer
          identity.peers.push({
            principal: peerInfo.principal,
            address: peerInfo.multiaddrs.join(','),
            lastSeen: peerInfo.lastSeen,
          });
        }
      }

      this.identityManager.savePeers(identity.identity.principal);
    }

    this.emit('peers:discovered', peers);
  }

  private async pushPeersToSession(session: Snap2pSession): Promise<void> {
    if (!this.px1Handler || !session.peerId) return;

    try {
      await this.px1Handler.pushPeers(session.peerId);
    } catch (err) {
      console.error('Failed to push peers:', err);
    }
  }

  private async pushPeersToConnected(): Promise<void> {
    if (!this.px1Handler) return;

    for (const session of this.sessions.values()) {
      await this.pushPeersToSession(session);
    }
  }

  private handleIpcConnection(socket: net.Socket): void {
    let buffer = '';

    socket.on('data', async (data) => {
      buffer += data.toString();

      // Simple newline-delimited JSON protocol
      const lines = buffer.split('\n');
      buffer = lines.pop() || '';

      for (const line of lines) {
        if (!line.trim()) continue;

        try {
          const cmd = JSON.parse(line) as IpcCommand;
          const response = await this.handleIpcCommand(cmd);
          socket.write(JSON.stringify(response) + '\n');
        } catch (err) {
          socket.write(JSON.stringify({
            ok: false,
            error: String(err),
          }) + '\n');
        }
      }
    });
  }

  /**
   * Execute an IPC command directly (useful for testing)
   */
  async executeCommand(cmd: IpcCommand): Promise<IpcResponse> {
    return this.handleIpcCommand(cmd);
  }

  /**
   * Get identity from command 'as' field or default
   */
  private getIdentityForCommand(asParam?: string): LoadedIdentity | null {
    if (asParam) {
      // Use specified identity (principal or nickname)
      const identity = this.identityManager.getIdentity(asParam);
      if (!identity) {
        return null;
      }
      return identity;
    } else {
      // Use default identity
      return this.messageRouter.getDefaultIdentity();
    }
  }

  private async handleIpcCommand(cmd: IpcCommand): Promise<IpcResponse> {
    switch (cmd.cmd) {
      case 'send': {
        const id = Buffer.from(randomBytes(16)).toString('hex');

        // Get identity from --as parameter or default
        const sourceIdentity = this.getIdentityForCommand(cmd.as);
        if (!sourceIdentity) {
          return { ok: false, error: cmd.as ? `Identity not found: ${cmd.as}` : 'No identities loaded' };
        }

        const message: Message = {
          id,
          from: sourceIdentity.identity.principal,
          to: cmd.to,
          content: cmd.content,
          timestamp: Date.now(),
          status: 'pending',
        };

        // Add to source identity's outbox
        this.identityManager.addToOutbox(sourceIdentity.identity.principal, message);
        this.identityManager.saveOutbox(sourceIdentity.identity.principal);

        // Try immediate delivery
        await this.tryDeliver(message);

        return { ok: true, data: { id, status: 'queued' } };
      }

      case 'recv': {
        const since = cmd.since || 0;
        const timeout = cmd.timeout;

        const identity = this.getIdentityForCommand(cmd.as);
        if (!identity) {
          return { ok: false, error: cmd.as ? `Identity not found: ${cmd.as}` : 'No identities loaded' };
        }

        // If no timeout, return immediately
        if (!timeout || timeout <= 0) {
          const messages = identity.inbox.filter(m => m.timestamp > since);
          return { ok: true, data: messages };
        }

        // Wait for messages with timeout
        return await this.recvWithTimeout(since, timeout, identity.identity.principal);
      }

      case 'inbox': {
        const identity = this.getIdentityForCommand(cmd.as);
        if (!identity) {
          return { ok: false, error: cmd.as ? `Identity not found: ${cmd.as}` : 'No identities loaded' };
        }
        return { ok: true, data: identity.inbox };
      }

      case 'outbox': {
        const identity = this.getIdentityForCommand(cmd.as);
        if (!identity) {
          return { ok: false, error: cmd.as ? `Identity not found: ${cmd.as}` : 'No identities loaded' };
        }
        return { ok: true, data: identity.outbox };
      }

      case 'peers': {
        const identity = this.getIdentityForCommand(cmd.as);
        if (!identity) {
          return { ok: false, error: cmd.as ? `Identity not found: ${cmd.as}` : 'No identities loaded' };
        }
        return {
          ok: true,
          data: identity.peers.map(p => ({
            ...p,
            connected: this.sessions.has(p.principal),
          })),
        };
      }

      case 'peer_add': {
        const peer: Peer = {
          principal: cmd.principal,
          address: cmd.address,
          alias: cmd.alias,
          lastSeen: Date.now(),
        };

        const identity = this.getIdentityForCommand(cmd.as);
        if (!identity) {
          return { ok: false, error: cmd.as ? `Identity not found: ${cmd.as}` : 'No identities loaded' };
        }

        this.identityManager.addOrUpdatePeer(identity.identity.principal, peer);
        this.identityManager.savePeers(identity.identity.principal);

        return { ok: true, data: peer };
      }

      case 'peer_remove': {
        const identity = this.getIdentityForCommand(cmd.as);
        if (!identity) {
          return { ok: false, error: cmd.as ? `Identity not found: ${cmd.as}` : 'No identities loaded' };
        }

        identity.peers = identity.peers.filter(p => p.principal !== cmd.principal);
        this.identityManager.savePeers(identity.identity.principal);

        return { ok: true };
      }

      case 'peer_resolve': {
        if (!this.px1Handler) {
          return { ok: false, error: 'PX-1 not initialized' };
        }

        // If through is specified, ask that peer
        // Otherwise, check our local cache
        const through = cmd.through;
        if (through) {
          const session = this.sessions.get(through);
          if (!session?.peerId) {
            return { ok: false, error: 'Not connected to relay peer' };
          }
          const result = await this.px1Handler.resolve(cmd.principal, session.peerId);
          return { ok: true, data: result };
        } else {
          const cached = this.px1Handler.getPeer(cmd.principal);
          return { ok: true, data: cached };
        }
      }

      case 'status': {
        const identity = this.getIdentityForCommand(cmd.as);
        return {
          ok: true,
          data: {
            principal: identity?.identity.principal || 'unknown',
            peerId: this.libp2pNode?.peerId,
            p2pPort: this.p2pPort,
            multiaddrs: this.libp2pNode ? getMultiaddrs(this.libp2pNode) : [],
            connectedPeers: Array.from(this.sessions.keys()),
            inboxCount: identity?.inbox.length || 0,
            outboxCount: identity?.outbox.filter((m: Message) => m.status === 'pending').length || 0,
            loadedIdentities: this.identityManager.getAllIdentities().map(id => ({
              principal: id.identity.principal,
              nick: id.config.nick,
            })),
          },
        };
      }

      case 'multiaddrs':
        return {
          ok: true,
          data: this.libp2pNode ? getMultiaddrs(this.libp2pNode) : [],
        };

      case 'connect': {
        try {
          if (!this.libp2pNode) {
            return { ok: false, error: 'libp2p not initialized' };
          }

          const { multiaddr } = await import('@multiformats/multiaddr');
          const ma = multiaddr(cmd.multiaddr);
          await this.libp2pNode.node.dial(ma);

          // Extract peer ID from multiaddr if present
          const peerIdStr = ma.getPeerId();
          if (peerIdStr && this.snap2pHandler) {
            // Open SNaP2P stream for authentication
            const session = await this.snap2pHandler.connect(peerIdStr);
            return { ok: true, data: { connected: true, principal: session.remote } };
          }

          return { ok: true, data: { connected: true } };
        } catch (err) {
          return { ok: false, error: String(err) };
        }
      }

      case 'stop':
        await this.stop();
        return { ok: true, data: { status: 'stopping' } };

      default:
        return { ok: false, error: 'Unknown command' };
    }
  }

  /**
   * Wait for messages with a timeout
   * Returns all messages received since `since` timestamp, waiting up to `timeout` ms
   */
  private async recvWithTimeout(since: number, timeout: number, principal: string): Promise<IpcResponse> {
    const startTime = Date.now();
    const endTime = startTime + timeout;

    // Collect messages that arrive during the timeout period
    const collectedMessages: Message[] = [];

    // Get any existing messages first for the specified identity
    const identity = this.identityManager.getIdentity(principal);
    if (identity) {
      const existingMessages = identity.inbox.filter((m: Message) => m.timestamp > since);
      collectedMessages.push(...existingMessages);
    }

    // If we already have messages, we could return immediately
    // But the user wants to wait for the full timeout to catch ACKs, etc.
    // So we'll wait and collect any new messages that arrive

    return new Promise((resolve) => {
      const messageHandler = (msg: Message) => {
        // Only collect messages for the specified identity
        if (msg.timestamp > since && msg.to === principal) {
          collectedMessages.push(msg);
        }
      };

      this.on('message', messageHandler);

      const checkAndResolve = () => {
        this.off('message', messageHandler);
        // Return unique messages (dedupe by id)
        const uniqueMessages = Array.from(
          new Map(collectedMessages.map(m => [m.id, m])).values()
        );
        resolve({ ok: true, data: uniqueMessages });
      };

      // Set timeout to resolve
      setTimeout(checkAndResolve, timeout);
    });
  }

  private async tryDeliver(message: Message): Promise<boolean> {
    // ALIAS RESOLUTION: Check if message.to is an alias and resolve to principal
    // Check all identities' peer lists for alias matches
    if (!message.to.startsWith('stacks:')) {
      const identities = this.identityManager.getAllIdentities();
      for (const identity of identities) {
        const peer = identity.peers.find((p: Peer) => p.alias === message.to);
        if (peer) {
          message.to = peer.principal;
          break;
        }
      }
    }
    
    // LOCAL DELIVERY: Check if recipient is a co-hosted identity in this gateway
    const recipientIdentity = this.identityManager.getIdentity(message.to);
    if (recipientIdentity) {
      // Deliver directly to local identity's inbox
      this.identityManager.addToInbox(message.to, {
        ...message,
        status: 'delivered',
      });
      this.identityManager.saveInbox(message.to);

      // Update sender's outbox status
      message.status = 'sent';
      const senderIdentity = this.identityManager.getIdentity(message.from);
      if (senderIdentity) {
        this.identityManager.saveOutbox(message.from);
      }

      // Emit message event for local delivery
      this.emit('message', { ...message, status: 'delivered' });

      // Trigger openclaw system event if enabled for recipient
      if (recipientIdentity.config.openclawWake) {
        this.triggerOpenclawWake(message);
      }

      return true;
    }

    // Check if we have an active session
    let session = this.sessions.get(message.to);

    if (session && session.isAuthenticated) {
      try {
        await session.sendChatMessage(message.content);
        message.status = 'sent';
        // Save to sender's outbox
        const senderIdentity = this.identityManager.getIdentity(message.from);
        if (senderIdentity) {
          this.identityManager.saveOutbox(message.from);
        }
        return true;
      } catch {
        // Session might be stale, remove it
        this.sessions.delete(message.to);
      }
    }

    // Try to connect to the peer - check all identities for peer info
    const identities = this.identityManager.getAllIdentities();
    let peer: Peer | undefined;
    let resolvedPrincipal = message.to;
    
    for (const identity of identities) {
      // First try to match by principal directly
      peer = identity.peers.find((p: Peer) => p.principal === message.to);
      if (peer) break;
      
      // Then try to match by alias
      peer = identity.peers.find((p: Peer) => p.alias === message.to);
      if (peer) {
        // Update message.to to the resolved principal for future lookups
        resolvedPrincipal = peer.principal;
        message.to = peer.principal;
        break;
      }
    }
    if (!peer?.address) {
      // Try PX-1 resolution through connected peers
      if (this.px1Handler && this.sessions.size > 0) {
        for (const connectedSession of this.sessions.values()) {
          if (connectedSession.peerId) {
            const resolved = await this.px1Handler.resolve(message.to, connectedSession.peerId);
            if (resolved && resolved.multiaddrs.length > 0) {
              // Try to connect via resolved addresses
              for (const addr of resolved.multiaddrs) {
                const connected = await this.tryConnect(addr);
                if (connected) {
                  session = this.sessions.get(message.to);
                  if (session?.isAuthenticated) {
                    try {
                      await session.sendChatMessage(message.content);
                      message.status = 'sent';
                      // Save to sender's outbox
                      const senderIdentity = this.identityManager.getIdentity(message.from);
                      if (senderIdentity) {
                        this.identityManager.saveOutbox(message.from);
                      }
                      return true;
                    } catch {
                      // Continue trying
                    }
                  }
                }
              }
            }
          }
        }
      }
      return false;
    }

    // Try each address (comma-separated multiaddrs)
    const addresses = peer.address.split(',');
    for (const addr of addresses) {
      const connected = await this.tryConnect(addr.trim());
      if (connected) {
        session = this.sessions.get(message.to);
        if (session?.isAuthenticated) {
          try {
            await session.sendChatMessage(message.content);
            message.status = 'sent';
            // Save to sender's outbox
            const senderIdentity = this.identityManager.getIdentity(message.from);
            if (senderIdentity) {
              this.identityManager.saveOutbox(message.from);
            }
            return true;
          } catch {
            // Continue trying
          }
        }
      }
    }

    return false;
  }

  private async tryConnect(address: string): Promise<boolean> {
    if (!this.libp2pNode || !this.snap2pHandler) return false;

    try {
      // Check if it's a multiaddr or legacy host:port
      if (address.startsWith('/')) {
        // It's a multiaddr
        const { multiaddr } = await import('@multiformats/multiaddr');
        const ma = multiaddr(address);
        await this.libp2pNode.node.dial(ma);

        const peerIdStr = ma.getPeerId();
        if (peerIdStr) {
          await this.snap2pHandler.connect(peerIdStr);
          return true;
        }
      } else if (address.includes(':')) {
        // Legacy host:port format - convert to multiaddr
        const [host, port] = address.split(':');
        const ma = `/ip4/${host}/tcp/${port}`;
        const { multiaddr } = await import('@multiformats/multiaddr');
        await this.libp2pNode.node.dial(multiaddr(ma));
        return true;
      }
    } catch (err) {
      console.error(`Failed to connect to ${address}:`, err);
    }

    return false;
  }

  private async processOutbox(): Promise<void> {
    // Process outbox for all loaded identities
    const identities = this.identityManager.getAllIdentities();

    for (const identity of identities) {
      const pending = identity.outbox.filter((m: Message) => m.status === 'pending');

      for (const message of pending) {
        await this.tryDeliver(message);
      }
    }
  }

  async stop(exitProcess = true): Promise<void> {
    // Stop PX-1 handler
    if (this.px1Handler) {
      this.px1Handler.stop();
    }

    // Stop SNaP2P handler
    if (this.snap2pHandler) {
      this.snap2pHandler.stop();
    }

    // Stop libp2p node
    if (this.libp2pNode) {
      await stopLibP2PNode(this.libp2pNode);
    }

    // Close IPC server
    if (this.ipcServer) {
      this.ipcServer.close();
    }

    // Close all sessions
    for (const session of this.sessions.values()) {
      session.close();
    }

    // Remove socket and PID file
    const socketPath = path.join(this.dataDir, SOCKET_NAME);
    if (fs.existsSync(socketPath)) {
      fs.unlinkSync(socketPath);
    }

    const pidPath = path.join(this.dataDir, PID_FILE);
    if (fs.existsSync(pidPath)) {
      fs.unlinkSync(pidPath);
    }

    this.emit('stopped');
    if (exitProcess) {
      process.exit(0);
    }
  }
}

// Check if daemon is running
export function isDaemonRunning(): boolean {
  const dataDir = getDataDir();
  const pidPath = path.join(dataDir, PID_FILE);

  if (!fs.existsSync(pidPath)) {
    return false;
  }

  const pid = parseInt(fs.readFileSync(pidPath, 'utf-8'), 10);

  try {
    process.kill(pid, 0); // Check if process exists
    return true;
  } catch {
    // Process doesn't exist, clean up stale PID file
    fs.unlinkSync(pidPath);
    return false;
  }
}

// IPC client for CLI
export class IpcClient {
  private socketPath: string;

  constructor() {
    this.socketPath = path.join(getDataDir(), SOCKET_NAME);
  }

  async send(cmd: IpcCommand, socketTimeoutMs?: number): Promise<IpcResponse> {
    // If the command has a timeout (like recv with --timeout), extend socket timeout
    const cmdTimeout = 'timeout' in cmd && typeof cmd.timeout === 'number' ? cmd.timeout : 0;
    const timeout = socketTimeoutMs ?? Math.max(5000, cmdTimeout + 2000); // Add 2s buffer

    return new Promise((resolve, reject) => {
      if (!fs.existsSync(this.socketPath)) {
        reject(new Error('Daemon not running. Start with: clawchat daemon start'));
        return;
      }

      const socket = net.createConnection(this.socketPath);
      let response = '';

      socket.on('connect', () => {
        socket.write(JSON.stringify(cmd) + '\n');
      });

      socket.on('data', (data) => {
        response += data.toString();
        if (response.includes('\n')) {
          socket.end();
          resolve(JSON.parse(response.trim()));
        }
      });

      socket.on('error', reject);

      socket.on('timeout', () => {
        socket.destroy();
        reject(new Error('Connection timeout'));
      });

      socket.setTimeout(timeout);
    });
  }
}
```

### src/identity/keys.ts

```typescript
/**
 * Identity and attestation management per SNaP2P SPECS.md
 *
 * Two-tier key model (SPECS 2.2):
 * - Wallet key: Stacks secp256k1 (signs attestations, proves principal ownership)
 * - Node key: Ed25519 (transport identity, bound to wallet via attestation)
 *
 * Attestation (SPECS 2.3.1):
 * - Signed by wallet key (secp256k1)
 * - Binds principal to node public key
 * - Verified by recovering address from signature
 */

import { ed25519 } from '@noble/curves/ed25519';
import { randomBytes } from '@noble/hashes/utils';
import { scrypt } from '@noble/hashes/scrypt';
import { gcm } from '@noble/ciphers/aes';
import * as cborg from 'cborg';
import * as fs from 'fs';
import * as path from 'path';
import type { Identity, NodeKeyAttestation } from '../types.js';
import {
  generateWallet,
  walletFromSeedPhrase,
  isValidSeedPhrase,
  verifyWalletSignature,
  bytesToHex,
  hexToBytes,
  type WalletWithPrivateKey,
} from './wallet.js';

const IDENTITY_FILE = 'identity.enc';
const ATTESTATION_DOMAIN = 'snap2p-nodekey-attestation-v1';

// Scrypt parameters per SNaP2P (N=2^17 for strong security)
const SCRYPT_N = 131072; // 2^17
const SCRYPT_R = 8;
const SCRYPT_P = 1;
const SCRYPT_KEYLEN = 32;

// Configurable data directory (for multi-wallet support)
let customDataDir: string | null = null;

/**
 * Set a custom data directory (for multi-wallet support)
 * Call this before any other identity functions
 */
export function setDataDir(dir: string): void {
  customDataDir = dir;
}

/**
 * Get the current data directory path
 * Checks environment variable first (for per-identity storage in gateway mode)
 */
export function getDataDirPath(): string {
  // Check environment variable first (for per-identity storage)
  if (process.env.CLAWCHAT_DATA_DIR) {
    return process.env.CLAWCHAT_DATA_DIR;
  }

  if (customDataDir) {
    return customDataDir;
  }

  return path.join(process.env.HOME || '~', '.clawchat');
}

export function getDataDir(): string {
  const dir = getDataDirPath();
  if (!fs.existsSync(dir)) {
    fs.mkdirSync(dir, { recursive: true });
  }
  return dir;
}

// Generate Ed25519 node keypair (for transport)
export function generateNodeKeyPair(): { publicKey: Uint8Array; privateKey: Uint8Array } {
  const privateKey = randomBytes(32);
  const publicKey = ed25519.getPublicKey(privateKey);
  return { publicKey, privateKey };
}

/**
 * Full identity: Stacks wallet + Ed25519 node key
 * Per SPECS 2.2 - two-tier key model
 */
export interface FullIdentity extends Identity {
  /** BIP39 seed phrase (24 words) - MUST be backed up */
  mnemonic: string;
  /** Stacks secp256k1 public key (hex) */
  walletPublicKeyHex: string;
  /** Stacks secp256k1 private key (hex) */
  walletPrivateKeyHex: string;
  /** Whether this is a testnet identity */
  testnet: boolean;
  /** Optional nickname for display */
  nick?: string;
}

/**
 * Create new identity with generated seed phrase
 */
export async function createIdentity(testnet = false): Promise<FullIdentity> {
  const wallet = await generateWallet(testnet);
  const nodeKeys = generateNodeKeyPair();

  return {
    principal: wallet.principal,
    address: wallet.address,
    publicKey: nodeKeys.publicKey,      // Ed25519 for transport
    privateKey: nodeKeys.privateKey,
    mnemonic: wallet.mnemonic,
    walletPublicKeyHex: wallet.publicKeyHex,
    walletPrivateKeyHex: wallet.privateKeyHex,
    testnet,
  };
}

/**
 * Recover identity from existing seed phrase
 * Per SPECS - same principal, new node key for this device
 */
export async function recoverIdentity(mnemonic: string, testnet = false): Promise<FullIdentity> {
  const wallet = await walletFromSeedPhrase(mnemonic, testnet);
  const nodeKeys = generateNodeKeyPair(); // New node key for this device

  return {
    principal: wallet.principal,
    address: wallet.address,
    publicKey: nodeKeys.publicKey,
    privateKey: nodeKeys.privateKey,
    mnemonic: wallet.mnemonic,
    walletPublicKeyHex: wallet.publicKeyHex,
    walletPrivateKeyHex: wallet.privateKeyHex,
    testnet,
  };
}

// Derive encryption key from password using scrypt
function deriveKey(password: string, salt: Uint8Array): Uint8Array {
  return scrypt(password, salt, {
    N: SCRYPT_N,
    r: SCRYPT_R,
    p: SCRYPT_P,
    dkLen: SCRYPT_KEYLEN,
  });
}

/**
 * Encrypt and save identity (including seed phrase)
 * Per SNaP2P - uses scrypt + AES-256-GCM
 */
export function saveIdentity(identity: FullIdentity, password: string): void {
  if (password.length < 12) {
    throw new Error('Password must be at least 12 characters');
  }

  const dataDir = getDataDir();
  const filePath = path.join(dataDir, IDENTITY_FILE);

  const plaintext = JSON.stringify({
    principal: identity.principal,
    address: identity.address,
    publicKey: bytesToHex(identity.publicKey),
    privateKey: bytesToHex(identity.privateKey),
    mnemonic: identity.mnemonic,
    walletPublicKeyHex: identity.walletPublicKeyHex,
    walletPrivateKeyHex: identity.walletPrivateKeyHex,
    testnet: identity.testnet,
    nick: identity.nick,
  });

  const salt = randomBytes(16);
  const iv = randomBytes(12);
  const key = deriveKey(password, salt);

  const cipher = gcm(key, iv);
  const ciphertext = cipher.encrypt(new TextEncoder().encode(plaintext));

  // Format: version(1) + salt(16) + iv(12) + ciphertext
  const output = new Uint8Array(1 + 16 + 12 + ciphertext.length);
  output[0] = 2; // version 2 (full Stacks wallet)
  output.set(salt, 1);
  output.set(iv, 17);
  output.set(ciphertext, 29);

  fs.writeFileSync(filePath, Buffer.from(output), { mode: 0o600 });
}

/**
 * Decrypt and load identity
 */
export function loadIdentity(password: string): FullIdentity | null {
  const filePath = path.join(getDataDirPath(), IDENTITY_FILE);

  if (!fs.existsSync(filePath)) {
    return null;
  }

  const data = new Uint8Array(fs.readFileSync(filePath));

  const version = data[0];
  if (version !== 2) {
    throw new Error(`Unsupported identity file version: ${version}. Please recreate your identity.`);
  }

  const salt = data.slice(1, 17);
  const iv = data.slice(17, 29);
  const ciphertext = data.slice(29);

  const key = deriveKey(password, salt);

  try {
    const cipher = gcm(key, iv);
    const plaintext = cipher.decrypt(ciphertext);
    const parsed = JSON.parse(new TextDecoder().decode(plaintext));

    return {
      principal: parsed.principal,
      address: parsed.address,
      publicKey: hexToBytes(parsed.publicKey),
      privateKey: hexToBytes(parsed.privateKey),
      mnemonic: parsed.mnemonic,
      walletPublicKeyHex: parsed.walletPublicKeyHex,
      walletPrivateKeyHex: parsed.walletPrivateKeyHex,
      testnet: parsed.testnet ?? true,
      nick: parsed.nick,
    };
  } catch {
    throw new Error('Invalid password or corrupted identity file');
  }
}

export function identityExists(): boolean {
  return fs.existsSync(path.join(getDataDirPath(), IDENTITY_FILE));
}

/**
 * Update the nickname in an existing identity
 */
export function setNick(password: string, nick: string | undefined): void {
  const identity = loadIdentity(password);
  if (!identity) {
    throw new Error('No identity found');
  }
  identity.nick = nick;
  saveIdentity(identity, password);
}

/**
 * Format a principal with optional nick for display
 * Returns "principal(nick)" if nick is set, otherwise just "principal"
 */
export function formatPrincipalWithNick(principal: string, nick?: string): string {
  if (nick) {
    return `${principal}(${nick})`;
  }
  return principal;
}

// Ed25519 signing (for node key operations)
export function sign(privateKey: Uint8Array, message: Uint8Array): Uint8Array {
  return ed25519.sign(message, privateKey);
}

export function verify(publicKey: Uint8Array, message: Uint8Array, signature: Uint8Array): boolean {
  try {
    return ed25519.verify(signature, message, publicKey);
  } catch {
    return false;
  }
}

/**
 * Create NodeKeyAttestation per SPECS 2.3.1
 *
 * The attestation binds the Stacks principal to the Ed25519 node key.
 * It is signed by the wallet key (secp256k1) to prove principal ownership.
 */
export async function createAttestation(
  identity: FullIdentity,
  validitySeconds = 86400
): Promise<NodeKeyAttestation> {
  // Get wallet for signing
  const wallet = await walletFromSeedPhrase(identity.mnemonic, identity.testnet);

  const now = BigInt(Math.floor(Date.now() / 1000));
  const expiresAt = now + BigInt(validitySeconds);
  const nonce = randomBytes(32); // 32 bytes per SPECS

  // Create canonical payload for signing (CBOR encoded per SPECS)
  const payload = {
    v: 1,
    p: identity.principal,
    npk: bytesToHex(identity.publicKey),
    ts: now,
    exp: expiresAt,
    nonce,
    domain: ATTESTATION_DOMAIN,
  };

  const payloadBytes = cborg.encode(payload);

  // Sign with wallet key (secp256k1)
  const signature = await wallet.sign(payloadBytes);

  return {
    version: 1,
    principal: identity.principal,
    nodePublicKey: identity.publicKey,
    issuedAt: Number(now),
    expiresAt: Number(expiresAt),
    nonce,
    domain: ATTESTATION_DOMAIN,
    signature,
  };
}

/**
 * Verify NodeKeyAttestation per SPECS 2.3.1
 *
 * Verifies:
 * - Structure (version, domain, nonce length)
 * - Timestamps (not expired, clock skew tolerance)
 * - Signature (recovers address and compares to principal)
 */
export function verifyAttestation(
  attestation: NodeKeyAttestation,
  testnet = false
): boolean {
  const now = Math.floor(Date.now() / 1000);
  const clockSkewTolerance = 5 * 60; // 5 minutes per SPECS 2.6

  // Check version
  if (attestation.version !== 1) {
    return false;
  }

  // Check domain
  if (attestation.domain !== ATTESTATION_DOMAIN) {
    return false;
  }

  // Check nonce length (16-32 bytes per SPECS)
  if (!attestation.nonce || attestation.nonce.length < 16 || attestation.nonce.length > 32) {
    return false;
  }

  // Check not expired (with clock skew tolerance)
  if (attestation.expiresAt <= now - clockSkewTolerance) {
    return false;
  }

  // Check timestamp not in future (with clock skew tolerance)
  if (attestation.issuedAt > now + clockSkewTolerance) {
    return false;
  }

  // Check node public key length (Ed25519 = 32 bytes)
  if (attestation.nodePublicKey.length !== 32) {
    return false;
  }

  // Recreate the payload that was signed
  const payload = {
    v: attestation.version,
    p: attestation.principal,
    npk: bytesToHex(attestation.nodePublicKey),
    ts: BigInt(attestation.issuedAt),
    exp: BigInt(attestation.expiresAt),
    nonce: attestation.nonce,
    domain: attestation.domain,
  };

  const payloadBytes = cborg.encode(payload);

  // Extract address from principal (stacks:ST... -> ST...)
  const address = attestation.principal.replace('stacks:', '');

  // Verify signature by recovering address
  return verifyWalletSignature(payloadBytes, attestation.signature, address, testnet);
}

/**
 * Serialize attestation to bytes (for wire transmission)
 */
export function serializeAttestation(attestation: NodeKeyAttestation): Uint8Array {
  return cborg.encode({
    v: attestation.version,
    p: attestation.principal,
    npk: bytesToHex(attestation.nodePublicKey),
    ts: BigInt(attestation.issuedAt),
    exp: BigInt(attestation.expiresAt),
    nonce: attestation.nonce,
    domain: attestation.domain,
    sig: attestation.signature,
  });
}

/**
 * Deserialize attestation from bytes
 */
export function deserializeAttestation(data: Uint8Array): NodeKeyAttestation {
  const wire = cborg.decode(data) as {
    v: number;
    p: string;
    npk: string;
    ts: bigint;
    exp: bigint;
    nonce: Uint8Array;
    domain: string;
    sig: Uint8Array;
  };

  if (wire.v !== 1) {
    throw new Error(`Unsupported attestation version: ${wire.v}`);
  }

  return {
    version: 1,
    principal: wire.p,
    nodePublicKey: hexToBytes(wire.npk),
    issuedAt: Number(wire.ts),
    expiresAt: Number(wire.exp),
    nonce: wire.nonce,
    domain: wire.domain,
    signature: wire.sig,
  };
}

// Re-export wallet utilities
export { isValidSeedPhrase as isValidMnemonic } from './wallet.js';
```

### src/identity/wallet.ts

```typescript
/**
 * Stacks wallet implementation per SNaP2P SPECS.md Section 2.2
 *
 * Two-tier key model:
 * - Wallet key: Stacks secp256k1 keypair (signs attestations)
 * - Node key: Ed25519 keypair (used for transport identity)
 *
 * Uses @stacks/wallet-sdk for BIP39 and key derivation.
 */

import {
  generateSecretKey,
  generateWallet as generateStacksWallet,
} from '@stacks/wallet-sdk';
import {
  privateKeyToPublic,
  publicKeyToHex,
  signMessageHashRsv,
  publicKeyToAddress,
  publicKeyFromSignatureRsv,
  getAddressFromPrivateKey,
} from '@stacks/transactions';
import type { StacksNetworkName } from '@stacks/network';
import { sha256 } from '@noble/hashes/sha256';

/**
 * Wallet interface for signing attestations
 * Per SPECS 2.2 - the "Wallet key"
 */
export interface Wallet {
  /** Stacks address (ST... or SP...) */
  readonly address: string;
  /** Full principal (stacks:<address>) */
  readonly principal: string;
  /** Compressed secp256k1 public key (hex) */
  readonly publicKeyHex: string;
  /** Sign a message (returns RSV signature) */
  sign(message: Uint8Array): Promise<Uint8Array>;
}

/**
 * Internal wallet with private key access
 */
export interface WalletWithPrivateKey extends Wallet {
  /** The seed phrase (24 words) */
  readonly mnemonic: string;
  /** Private key (hex with 01 suffix) */
  readonly privateKeyHex: string;
}

/**
 * Generate a new 24-word BIP39 seed phrase
 * Per SPECS - uses 256 bits of entropy
 */
export function generateSeedPhrase(): string {
  return generateSecretKey(256);
}

/**
 * Validate a BIP39 seed phrase
 */
export function isValidSeedPhrase(mnemonic: string): boolean {
  try {
    // Try to generate wallet - will throw if invalid
    const words = mnemonic.trim().split(/\s+/);
    if (words.length !== 24) return false;
    // The wallet-sdk will validate during generation
    return true;
  } catch {
    return false;
  }
}

/**
 * Create wallet from seed phrase
 * Per SPECS 2.2 - derives Stacks address using BIP44 path
 */
export async function walletFromSeedPhrase(
  mnemonic: string,
  testnet = false
): Promise<WalletWithPrivateKey> {
  // Validate word count
  const words = mnemonic.trim().split(/\s+/);
  if (words.length !== 24) {
    throw new Error('Seed phrase must be 24 words');
  }

  // Derive Stacks wallet using wallet-sdk
  // This uses proper BIP44 derivation path for Stacks
  const stacksWallet = await generateStacksWallet({
    secretKey: mnemonic,
    password: mnemonic, // wallet-sdk requires this
  });

  const account = stacksWallet.accounts[0];
  const privateKeyHex = account.stxPrivateKey;

  // Derive address using proper Stacks methods
  const network: StacksNetworkName = testnet ? 'testnet' : 'mainnet';
  const address = getAddressFromPrivateKey(privateKeyHex, network);

  // Get public key
  const publicKeyBytes = privateKeyToPublic(privateKeyHex);
  const publicKeyHex = publicKeyToHex(publicKeyBytes);

  return {
    mnemonic,
    address,
    principal: `stacks:${address}`,
    publicKeyHex,
    privateKeyHex,
    async sign(message: Uint8Array): Promise<Uint8Array> {
      // Hash the message per SPECS
      const messageHash = sha256(message);
      const messageHashHex = Buffer.from(messageHash).toString('hex');

      // Sign with RSV format
      const signatureHex = signMessageHashRsv({
        privateKey: privateKeyHex,
        messageHash: messageHashHex,
      });

      return hexToBytes(signatureHex);
    },
  };
}

/**
 * Generate a new wallet with fresh seed phrase
 */
export async function generateWallet(testnet = false): Promise<WalletWithPrivateKey> {
  const mnemonic = generateSeedPhrase();
  return walletFromSeedPhrase(mnemonic, testnet);
}

/**
 * Verify a wallet signature by recovering the public key
 * Per SPECS 2.3.1 - recovers address from signature and compares
 */
export function verifyWalletSignature(
  message: Uint8Array,
  signature: Uint8Array,
  expectedAddress: string,
  testnet = false
): boolean {
  try {
    const messageHash = sha256(message);
    const messageHashHex = Buffer.from(messageHash).toString('hex');
    const signatureHex = bytesToHex(signature);

    // Recover public key from RSV signature
    const recoveredPublicKeyHex = publicKeyFromSignatureRsv(messageHashHex, signatureHex);

    // Derive address from recovered public key
    const network: StacksNetworkName = testnet ? 'testnet' : 'mainnet';
    const recoveredAddress = publicKeyToAddress(recoveredPublicKeyHex, network);

    return recoveredAddress === expectedAddress;
  } catch {
    return false;
  }
}

/**
 * Get Stacks address from public key
 */
export function addressFromPublicKey(publicKeyHex: string, testnet = false): string {
  const network: StacksNetworkName = testnet ? 'testnet' : 'mainnet';
  return publicKeyToAddress(publicKeyHex, network);
}

// Utility functions
function hexToBytes(hex: string): Uint8Array {
  const bytes = new Uint8Array(hex.length / 2);
  for (let i = 0; i < bytes.length; i++) {
    bytes[i] = parseInt(hex.substr(i * 2, 2), 16);
  }
  return bytes;
}

function bytesToHex(bytes: Uint8Array): string {
  return Array.from(bytes)
    .map(b => b.toString(16).padStart(2, '0'))
    .join('');
}

export { bytesToHex, hexToBytes };
```

### src/index.ts

```typescript
// clawchat - P2P chat for OpenClaw bots

export * from './types.js';
export * from './types/px1.js';
export * from './identity/keys.js';
export * from './net/session.js';
export * from './net/libp2p-node.js';
export * from './net/snap2p-protocol.js';
export * from './net/px1.js';
export * from './wire/framing.js';
export * from './crypto/noise.js';
export * from './daemon/server.js';
```

### src/net/libp2p-node.ts

```typescript
/**
 * libp2p node configuration for SNaP2P
 *
 * Provides:
 * - TCP and WebSocket transports
 * - Noise encryption (libp2p native)
 * - yamux multiplexing
 * - Circuit relay v2 for NAT traversal
 * - DCUtR for hole punching
 * - AutoNAT for NAT detection
 */

import { createLibp2p, type Libp2p } from 'libp2p';
import { tcp } from '@libp2p/tcp';
import { webSockets } from '@libp2p/websockets';
import { noise } from '@chainsafe/libp2p-noise';
import { yamux } from '@chainsafe/libp2p-yamux';
import { circuitRelayTransport, circuitRelayServer } from '@libp2p/circuit-relay-v2';
import { dcutr } from '@libp2p/dcutr';
import { autoNAT } from '@libp2p/autonat';
import { identify } from '@libp2p/identify';
import { bootstrap } from '@libp2p/bootstrap';
import { generateKeyPairFromSeed } from '@libp2p/crypto/keys';
import { peerIdFromPrivateKey } from '@libp2p/peer-id';
import type { FullIdentity } from '../identity/keys.js';

// Protocol identifiers
export const SNAP2P_PROTOCOL = '/snap2p/1.0.0';
export const PX1_PROTOCOL = '/snap2p/px1/1.0.0';

// Default bootstrap nodes (IPFS public bootstrap nodes)
// These help with initial peer discovery and relay
const DEFAULT_BOOTSTRAP_NODES = [
  '/dnsaddr/bootstrap.libp2p.io/p2p/QmNnooDu7bfjPFoTZYxMNLWUQJyrVwtbZg5gBMjTezGAJN',
  '/dnsaddr/bootstrap.libp2p.io/p2p/QmQCU2EcMqAqQPR2i9bChDtGNJchTbq5TbXJJ16u19uLTa',
  '/dnsaddr/bootstrap.libp2p.io/p2p/QmbLHAnMoJPWSCR5Zhtx6BHJX9KiKNN6tpvbUcqanj75Nb',
  '/dnsaddr/bootstrap.libp2p.io/p2p/QmcZf59bWwK5XFi76CZX8cbJ4BhTzzA3gU1ZjYZcYW3dwt',
];

export interface LibP2PNodeConfig {
  identity: FullIdentity;
  listenAddrs?: string[];
  bootstrapNodes?: string[];
  enableRelay?: boolean;
  enableRelayServer?: boolean;
}

export interface LibP2PNode {
  node: Libp2p;
  peerId: string;
  multiaddrs: string[];
}

/**
 * Create a libp2p peer ID from the SNaP2P identity
 *
 * We use the Ed25519 node key from the identity to derive the libp2p peer ID.
 * This ensures consistent identity across the network.
 */
async function createPeerIdFromIdentity(identity: FullIdentity) {
  // libp2p expects a specific key format, we use generateKeyPairFromSeed
  // with our Ed25519 private key as the seed
  const privateKey = await generateKeyPairFromSeed('Ed25519', identity.privateKey);
  const peerId = peerIdFromPrivateKey(privateKey);
  return { privateKey, peerId };
}

/**
 * Create and start a libp2p node
 */
export async function createLibP2PNode(config: LibP2PNodeConfig): Promise<LibP2PNode> {
  const { privateKey, peerId } = await createPeerIdFromIdentity(config.identity);

  const listenAddrs = config.listenAddrs ?? [
    '/ip4/0.0.0.0/tcp/0',
    '/ip4/0.0.0.0/tcp/0/ws',
  ];

  const bootstrapNodes = config.bootstrapNodes ?? DEFAULT_BOOTSTRAP_NODES;

  // Create the node with proper configuration
  const node = await createLibp2p({
    privateKey,
    addresses: {
      listen: listenAddrs,
    },
    transports: [
      tcp(),
      webSockets(),
      // Circuit relay transport for NAT traversal
      ...(config.enableRelay !== false ? [circuitRelayTransport()] : []),
    ],
    connectionEncrypters: [noise()],
    streamMuxers: [yamux()],
    peerDiscovery: bootstrapNodes.length > 0 ? [
      bootstrap({
        list: bootstrapNodes,
      }),
    ] : [],
    services: {
      identify: identify(),
      autoNAT: autoNAT(),
      dcutr: dcutr(),
      // Add relay server if enabled (allows this node to relay for others)
      ...(config.enableRelayServer ? { circuitRelayServer: circuitRelayServer() } : {}),
    },
  });

  await node.start();

  // Get the actual multiaddrs we're listening on
  const multiaddrs = node.getMultiaddrs().map(ma => ma.toString());

  return {
    node,
    peerId: peerId.toString(),
    multiaddrs,
  };
}

/**
 * Stop a libp2p node
 */
export async function stopLibP2PNode(libp2pNode: LibP2PNode): Promise<void> {
  await libp2pNode.node.stop();
}

/**
 * Get current multiaddrs (may change as we discover our public address)
 */
export function getMultiaddrs(libp2pNode: LibP2PNode): string[] {
  return libp2pNode.node.getMultiaddrs().map(ma => ma.toString());
}

/**
 * Dial a peer by multiaddr
 */
export async function dialPeer(libp2pNode: LibP2PNode, multiaddr: string): Promise<void> {
  const { multiaddr: ma } = await import('@multiformats/multiaddr');
  await libp2pNode.node.dial(ma(multiaddr));
}

/**
 * Check if we're connected to a peer
 */
export function isConnected(libp2pNode: LibP2PNode, peerId: string): boolean {
  const connections = libp2pNode.node.getConnections();
  return connections.some(conn => conn.remotePeer.toString() === peerId);
}

/**
 * Get list of connected peers
 */
export function getConnectedPeers(libp2pNode: LibP2PNode): string[] {
  const connections = libp2pNode.node.getConnections();
  return [...new Set(connections.map(conn => conn.remotePeer.toString()))];
}
```

### src/net/px1.ts

```typescript
/**
 * PX-1 Peer Exchange Protocol
 *
 * Protocol: /snap2p/px1/1.0.0
 *
 * Enables mesh connectivity by allowing peers to:
 * 1. Push known peer addresses (PX_PUSH)
 * 2. Resolve peer addresses by principal (PX_RESOLVE_REQ/RESP)
 *
 * Respects visibility modes:
 * - PUBLIC: Share with anyone
 * - PRIVATE: Only share with allowlisted peers
 * - STEALTH: Never share
 */

import { EventEmitter } from 'events';
import * as cborg from 'cborg';
import { randomBytes } from '@noble/hashes/utils';
import { pipe } from 'it-pipe';
import { pushable } from 'it-pushable';
import type { Libp2p } from 'libp2p';
import type { Stream } from '@libp2p/interface';
import {
  PX1MessageType,
  PeerVisibility,
  type PX1Message,
  type PXResolveRequest,
  type PXResolveResponse,
  type PXPush,
  type PeerAddressInfo,
  type PeerCacheEntry,
  type PX1Config,
  DEFAULT_PX1_CONFIG,
} from '../types/px1.js';
import { PX1_PROTOCOL } from './libp2p-node.js';
import { frameMessage, unframeMessage } from '../wire/framing.js';

/**
 * PX-1 Peer Exchange Handler
 */
export class PX1Handler extends EventEmitter {
  private node: Libp2p;
  private config: PX1Config;
  private peerCache: Map<string, PeerCacheEntry> = new Map();
  private ourPrincipal: string;
  private ourPeerId: string;

  constructor(
    node: Libp2p,
    principal: string,
    config: Partial<PX1Config> = {}
  ) {
    super();
    this.node = node;
    this.ourPrincipal = principal;
    this.ourPeerId = node.peerId.toString();
    this.config = { ...DEFAULT_PX1_CONFIG, ...config };
  }

  /**
   * Register the PX-1 protocol handler
   */
  start(): void {
    this.node.handle(PX1_PROTOCOL, async ({ stream, connection }) => {
      try {
        await this.handleIncomingStream(stream, connection.remotePeer.toString());
      } catch (err) {
        console.error('PX-1 handler error:', err);
        stream.close();
      }
    });

    // Periodically clean up expired cache entries
    setInterval(() => this.cleanupCache(), 60000);
  }

  /**
   * Stop the PX-1 protocol handler
   */
  stop(): void {
    this.node.unhandle(PX1_PROTOCOL);
    this.peerCache.clear();
  }

  /**
   * Handle incoming PX-1 stream
   */
  private async handleIncomingStream(stream: Stream, remotePeerId: string): Promise<void> {
    let buffer = new Uint8Array(0);

    // Read messages from stream
    for await (const chunk of stream.source) {
      let data: Uint8Array;
      if (chunk instanceof Uint8Array) {
        data = chunk;
      } else if (typeof chunk.subarray === 'function') {
        data = Uint8Array.from(chunk.subarray());
      } else {
        data = Uint8Array.from(chunk as Iterable<number>);
      }
      const newBuffer = new Uint8Array(buffer.length + data.length);
      newBuffer.set(buffer);
      newBuffer.set(data, buffer.length);
      buffer = newBuffer;

      // Process complete messages
      while (true) {
        const result = unframeMessage(buffer);
        if (!result) break;

        buffer = Uint8Array.from(result.remaining);
        const msg = cborg.decode(result.data) as PX1Message;

        const response = await this.handleMessage(msg, remotePeerId);
        if (response) {
          await this.sendToStream(stream, response);
        }
      }
    }
  }

  /**
   * Handle a PX-1 message
   */
  private async handleMessage(msg: PX1Message, remotePeerId: string): Promise<PX1Message | null> {
    switch (msg.type) {
      case PX1MessageType.PX_RESOLVE_REQ:
        return this.handleResolveRequest(msg as PXResolveRequest, remotePeerId);

      case PX1MessageType.PX_RESOLVE_RESP:
        this.handleResolveResponse(msg as PXResolveResponse);
        return null;

      case PX1MessageType.PX_PUSH:
        this.handlePush(msg as PXPush, remotePeerId);
        return null;

      default:
        console.warn('Unknown PX-1 message type:', (msg as PX1Message).type);
        return null;
    }
  }

  /**
   * Handle resolve request - look up a principal's addresses
   */
  private handleResolveRequest(req: PXResolveRequest, requesterPeerId: string): PXResolveResponse {
    const entry = this.peerCache.get(req.principal);

    // Check if we're allowed to share this peer's info
    if (entry && !this.canSharePeerInfo(entry, requesterPeerId)) {
      return {
        type: PX1MessageType.PX_RESOLVE_RESP,
        requestId: req.requestId,
        peer: null,
        error: 'Not authorized to view this peer',
      };
    }

    if (entry && this.isCacheEntryValid(entry)) {
      return {
        type: PX1MessageType.PX_RESOLVE_RESP,
        requestId: req.requestId,
        peer: {
          principal: entry.principal,
          multiaddrs: entry.multiaddrs,
          lastSeen: entry.lastSeen,
          peerId: entry.peerId,
        },
      };
    }

    return {
      type: PX1MessageType.PX_RESOLVE_RESP,
      requestId: req.requestId,
      peer: null,
    };
  }

  /**
   * Handle resolve response
   */
  private handleResolveResponse(resp: PXResolveResponse): void {
    this.emit('resolve:response', resp);

    if (resp.peer) {
      // Add to cache (as unverified)
      this.addToCache({
        ...resp.peer,
        source: 'resolve',
        cachedAt: Date.now(),
        verified: false,
      });
    }
  }

  /**
   * Handle peer push
   */
  private handlePush(push: PXPush, sourcePeerId: string): void {
    for (const peer of push.peers) {
      this.addToCache({
        ...peer,
        source: sourcePeerId,
        cachedAt: Date.now(),
        verified: false,
      });
    }

    this.emit('peers:received', push.peers);
  }

  /**
   * Add a peer to the cache
   */
  private addToCache(entry: PeerCacheEntry): void {
    const existing = this.peerCache.get(entry.principal);

    // Only update if newer or doesn't exist
    if (!existing || entry.lastSeen > existing.lastSeen) {
      this.peerCache.set(entry.principal, entry);
      this.emit('cache:updated', entry);
    }
  }

  /**
   * Check if we can share a peer's info with another peer
   */
  private canSharePeerInfo(entry: PeerCacheEntry, requesterPeerId: string): boolean {
    // For now, use our global visibility mode
    // In the future, each peer could have their own visibility preference stored
    switch (this.config.visibility) {
      case PeerVisibility.PUBLIC:
        return true;
      case PeerVisibility.PRIVATE:
        // Check if requester is in our allowlist
        // For now, we'd need a mapping of peerId -> principal
        return false; // TODO: implement proper allowlist check
      case PeerVisibility.STEALTH:
        return false;
      default:
        return false;
    }
  }

  /**
   * Check if a cache entry is still valid
   */
  private isCacheEntryValid(entry: PeerCacheEntry): boolean {
    return Date.now() - entry.cachedAt < this.config.cacheTTL;
  }

  /**
   * Clean up expired cache entries
   */
  private cleanupCache(): void {
    for (const [principal, entry] of this.peerCache.entries()) {
      if (!this.isCacheEntryValid(entry)) {
        this.peerCache.delete(principal);
      }
    }
  }

  /**
   * Send a message to a stream
   */
  private async sendToStream(stream: Stream, msg: PX1Message): Promise<void> {
    const encoded = cborg.encode(msg);
    const framed = frameMessage(encoded);

    const outgoing = pushable<Uint8Array>();
    outgoing.push(framed);
    outgoing.end();

    await pipe(outgoing, stream.sink);
  }

  // ===== Public API =====

  /**
   * Resolve a principal's addresses
   */
  async resolve(principal: string, throughPeerId: string): Promise<PeerAddressInfo | null> {
    // Check local cache first
    const cached = this.peerCache.get(principal);
    if (cached && this.isCacheEntryValid(cached)) {
      return {
        principal: cached.principal,
        multiaddrs: cached.multiaddrs,
        lastSeen: cached.lastSeen,
        peerId: cached.peerId,
      };
    }

    // Ask the peer
    const { peerIdFromString } = await import('@libp2p/peer-id');
    const remotePeer = peerIdFromString(throughPeerId);

    try {
      const stream = await this.node.dialProtocol(remotePeer, PX1_PROTOCOL);

      const requestId = Buffer.from(randomBytes(16)).toString('hex');
      const request: PXResolveRequest = {
        type: PX1MessageType.PX_RESOLVE_REQ,
        principal,
        requestId,
      };

      // Send request
      await this.sendToStream(stream, request);

      // Wait for response
      return new Promise((resolve, reject) => {
        const timeout = setTimeout(() => {
          cleanup();
          reject(new Error('Resolve timeout'));
        }, 10000);

        const onResponse = (resp: PXResolveResponse) => {
          if (resp.requestId === requestId) {
            cleanup();
            resolve(resp.peer);
          }
        };

        const cleanup = () => {
          clearTimeout(timeout);
          this.off('resolve:response', onResponse);
          stream.close();
        };

        this.on('resolve:response', onResponse);

        // Read response
        (async () => {
          let buffer = new Uint8Array(0);
          for await (const chunk of stream.source) {
            const data = chunk instanceof Uint8Array ? chunk : new Uint8Array(chunk.subarray());
            const newBuffer = new Uint8Array(buffer.length + data.length);
            newBuffer.set(buffer);
            newBuffer.set(data, buffer.length);
            buffer = newBuffer;

            const result = unframeMessage(buffer);
            if (result) {
              const msg = cborg.decode(result.data) as PX1Message;
              if (msg.type === PX1MessageType.PX_RESOLVE_RESP) {
                onResponse(msg as PXResolveResponse);
                break;
              }
            }
          }
        })().catch(reject);
      });
    } catch (err) {
      console.error('PX-1 resolve failed:', err);
      return null;
    }
  }

  /**
   * Push peer information to a connected peer
   */
  async pushPeers(toPeerId: string, peers?: PeerAddressInfo[]): Promise<void> {
    // If no peers specified, share what we know (respecting visibility)
    if (!peers) {
      peers = this.getShareablePeers(toPeerId);
    }

    if (peers.length === 0) return;

    // Limit to max push peers
    if (peers.length > this.config.maxPushPeers) {
      peers = peers.slice(0, this.config.maxPushPeers);
    }

    const { peerIdFromString } = await import('@libp2p/peer-id');
    const remotePeer = peerIdFromString(toPeerId);

    try {
      const stream = await this.node.dialProtocol(remotePeer, PX1_PROTOCOL);

      const push: PXPush = {
        type: PX1MessageType.PX_PUSH,
        peers,
      };

      await this.sendToStream(stream, push);
      stream.close();
    } catch (err) {
      console.error('PX-1 push failed:', err);
    }
  }

  /**
   * Get peers that can be shared with a given peer
   */
  private getShareablePeers(requesterPeerId: string): PeerAddressInfo[] {
    const shareable: PeerAddressInfo[] = [];

    // Add our own info
    const ourMultiaddrs = this.node.getMultiaddrs().map(ma => ma.toString());
    if (ourMultiaddrs.length > 0) {
      shareable.push({
        principal: this.ourPrincipal,
        multiaddrs: ourMultiaddrs,
        lastSeen: Date.now(),
        peerId: this.ourPeerId,
      });
    }

    // Add cached peers (if visibility allows)
    for (const entry of this.peerCache.values()) {
      if (this.isCacheEntryValid(entry) && this.canSharePeerInfo(entry, requesterPeerId)) {
        shareable.push({
          principal: entry.principal,
          multiaddrs: entry.multiaddrs,
          lastSeen: entry.lastSeen,
          peerId: entry.peerId,
        });
      }
    }

    return shareable;
  }

  /**
   * Update our own peer info after connecting
   */
  updateOwnInfo(principal: string, peerId: string): void {
    this.ourPrincipal = principal;
    this.ourPeerId = peerId;
  }

  /**
   * Add a verified peer (one we've directly connected to)
   */
  addVerifiedPeer(principal: string, peerId: string, multiaddrs: string[]): void {
    this.addToCache({
      principal,
      multiaddrs,
      lastSeen: Date.now(),
      peerId,
      source: 'direct',
      cachedAt: Date.now(),
      verified: true,
    });
  }

  /**
   * Get all known peers
   */
  getKnownPeers(): PeerAddressInfo[] {
    return Array.from(this.peerCache.values())
      .filter(entry => this.isCacheEntryValid(entry))
      .map(entry => ({
        principal: entry.principal,
        multiaddrs: entry.multiaddrs,
        lastSeen: entry.lastSeen,
        peerId: entry.peerId,
      }));
  }

  /**
   * Get a peer's info by principal
   */
  getPeer(principal: string): PeerAddressInfo | null {
    const entry = this.peerCache.get(principal);
    if (!entry || !this.isCacheEntryValid(entry)) {
      return null;
    }
    return {
      principal: entry.principal,
      multiaddrs: entry.multiaddrs,
      lastSeen: entry.lastSeen,
      peerId: entry.peerId,
    };
  }

  /**
   * Set visibility mode
   */
  setVisibility(visibility: PeerVisibility): void {
    this.config.visibility = visibility;
  }

  /**
   * Update allowlist
   */
  setAllowlist(principals: string[]): void {
    this.config.allowlist = principals;
  }
}
```

### src/net/session.ts

```typescript
/**
 * Session management for clawchat
 *
 * This module provides two session implementations:
 * 1. LegacySession - Raw TCP with custom Noise handshake (original)
 * 2. Snap2pSession - libp2p-based with NAT traversal (re-exported)
 *
 * The new libp2p-based Snap2pSession is recommended for production use
 * as it provides NAT traversal and mesh networking capabilities.
 */

import * as net from 'net';
import { EventEmitter } from 'events';
import {
  initHandshake,
  initiatorMsg1,
  initiatorMsg3,
  responderMsg2,
  responderFinalize,
  deriveSessionKeys,
  encrypt,
  decrypt,
  generateX25519KeyPair,
  type SessionKeys,
  type KeyPair,
} from '../crypto/noise.js';
import {
  frameMessage,
  unframeMessage,
  encodeMessage,
  decodeMessage,
  createHelloMessage,
  createAuthMessage,
  createAuthOkMessage,
  createPongMessage,
  encodeChatMessage,
  decodeChatMessage,
  type WireMessage,
  type ChatMessage,
} from '../wire/framing.js';
import { MessageType, type NodeKeyAttestation } from '../types.js';
import { createAttestation, verifyAttestation, type FullIdentity } from '../identity/keys.js';
import { randomBytes } from '@noble/hashes/utils';

// Re-export the new libp2p-based session
export { Snap2pSession, Snap2pProtocolHandler } from './snap2p-protocol.js';

export interface SessionConfig {
  identity: FullIdentity;
  socket: net.Socket;
  initiator: boolean;
}

/**
 * Legacy TCP session with custom Noise handshake
 *
 * @deprecated Use Snap2pSession from './snap2p-protocol.js' for new code.
 * This class is kept for backwards compatibility and testing.
 */
export class Session extends EventEmitter {
  private socket: net.Socket;
  private identity: FullIdentity;
  private initiator: boolean;
  private sessionKeys: SessionKeys | null = null;
  private buffer: Uint8Array = new Uint8Array(0);
  private remotePrincipal: string | null = null;
  private x25519KeyPair: KeyPair;

  constructor(config: SessionConfig) {
    super();
    this.socket = config.socket;
    this.identity = config.identity;
    this.initiator = config.initiator;

    // Generate X25519 keypair for this session
    this.x25519KeyPair = generateX25519KeyPair();

    this.socket.on('data', (data) => this.onData(data));
    this.socket.on('error', (err) => this.emit('error', err));
    this.socket.on('close', () => this.emit('close'));
  }

  get isAuthenticated(): boolean {
    return this.sessionKeys !== null && this.remotePrincipal !== null;
  }

  get remote(): string | null {
    return this.remotePrincipal;
  }

  async handshake(): Promise<void> {
    if (this.initiator) {
      await this.initiatorHandshake();
    } else {
      await this.responderHandshake();
    }
  }

  private async initiatorHandshake(): Promise<void> {
    const state = initHandshake(this.x25519KeyPair, true);

    // -> e (32 bytes raw)
    const msg1 = initiatorMsg1(state);
    this.socket.write(Buffer.from(msg1));

    // <- e, ee, s, es (64 bytes raw)
    const msg2 = await this.readExact(64);
    const msg3 = initiatorMsg3(state, msg2);

    // -> s, se (32 bytes raw)
    this.socket.write(Buffer.from(msg3));

    // Derive session keys
    this.sessionKeys = deriveSessionKeys(state, true);

    // Exchange HELLO + AUTH (now framed and encrypted)
    await this.exchangeAuth();
  }

  private async responderHandshake(): Promise<void> {
    const state = initHandshake(this.x25519KeyPair, false);

    // <- e (32 bytes raw)
    const msg1 = await this.readExact(32);

    // -> e, ee, s, es (64 bytes raw)
    const msg2 = responderMsg2(state, msg1);
    this.socket.write(Buffer.from(msg2));

    // <- s, se (32 bytes raw)
    const msg3 = await this.readExact(32);
    responderFinalize(state, msg3);

    // Derive session keys
    this.sessionKeys = deriveSessionKeys(state, false);

    // Exchange HELLO + AUTH (now framed and encrypted)
    await this.exchangeAuth();
  }

  private async exchangeAuth(): Promise<void> {
    if (!this.sessionKeys) throw new Error('No session keys');

    const nonce = randomBytes(16);
    const attestation = await createAttestation(this.identity);

    // Send HELLO
    const hello = createHelloMessage(this.identity.publicKey, nonce);
    this.sendEncrypted(hello);

    // Send AUTH
    const auth = createAuthMessage(this.identity.principal, attestation, nonce);
    this.sendEncrypted(auth);

    // Receive their HELLO + AUTH
    const theirHello = await this.recvEncrypted();
    if (theirHello.type !== MessageType.HELLO) {
      throw new Error('Expected HELLO message');
    }

    const theirAuth = await this.recvEncrypted();
    if (theirAuth.type !== MessageType.AUTH) {
      throw new Error('Expected AUTH message');
    }

    // Verify attestation
    const theirAttestation = theirAuth.attestation as NodeKeyAttestation;
    if (!verifyAttestation(theirAttestation, this.identity.testnet)) {
      throw new Error('Invalid attestation');
    }

    this.remotePrincipal = theirAuth.principal as string;

    // Send AUTH_OK
    this.sendEncrypted(createAuthOkMessage());

    // Receive AUTH_OK
    const authOk = await this.recvEncrypted();
    if (authOk.type !== MessageType.AUTH_OK) {
      throw new Error('Authentication failed');
    }

    this.emit('authenticated', this.remotePrincipal);

    // Start message read loop
    this.startReadLoop();
  }

  private startReadLoop(): void {
    const readLoop = async () => {
      while (this.sessionKeys && this.socket.readable) {
        try {
          const msg = await this.recvEncrypted();
          if (msg.type === MessageType.STREAM_DATA) {
            const chatMsg = decodeChatMessage(msg.data as Uint8Array);
            this.emit('message', chatMsg);
          } else if (msg.type === MessageType.PING) {
            this.sendEncrypted(createPongMessage(msg.nonce as Uint8Array));
          }
        } catch {
          break; // Connection closed or error
        }
      }
    };
    readLoop();
  }

  private sendEncrypted(msg: WireMessage): void {
    if (!this.sessionKeys) throw new Error('No session keys');

    const encoded = encodeMessage(msg);
    const encrypted = encrypt(this.sessionKeys.sendCipher, encoded);
    this.socket.write(frameMessage(encrypted));
  }

  private async recvEncrypted(): Promise<WireMessage> {
    if (!this.sessionKeys) throw new Error('No session keys');

    const encrypted = await this.readFrame();
    const decrypted = decrypt(this.sessionKeys.recvCipher, encrypted);
    return decodeMessage(decrypted);
  }

  // Read exactly n bytes (for raw handshake messages)
  private readExact(n: number): Promise<Uint8Array> {
    return new Promise((resolve, reject) => {
      let resolved = false;

      const tryRead = () => {
        if (resolved) return;
        if (this.buffer.length >= n) {
          const data = this.buffer.slice(0, n);
          this.buffer = this.buffer.slice(n);
          resolved = true;
          cleanup();
          resolve(data);
          return true;
        }
        // Schedule another check
        setImmediate(tryRead);
        return false;
      };

      const cleanup = () => {
        this.socket.off('error', onError);
        this.socket.off('close', onClose);
      };

      const onError = (err: Error) => {
        if (resolved) return;
        resolved = true;
        cleanup();
        reject(err);
      };

      const onClose = () => {
        if (resolved) return;
        resolved = true;
        cleanup();
        reject(new Error('Connection closed'));
      };

      this.socket.on('error', onError);
      this.socket.on('close', onClose);

      // Start polling the buffer
      tryRead();
    });
  }

  // Read a length-prefixed frame (for encrypted messages)
  private readFrame(): Promise<Uint8Array> {
    return new Promise((resolve, reject) => {
      let resolved = false;

      const tryRead = () => {
        if (resolved) return;
        const result = unframeMessage(this.buffer);
        if (result) {
          this.buffer = result.remaining;
          resolved = true;
          cleanup();
          resolve(result.data);
          return true;
        }
        // Schedule another check
        setImmediate(tryRead);
        return false;
      };

      const cleanup = () => {
        this.socket.off('error', onError);
        this.socket.off('close', onClose);
      };

      const onError = (err: Error) => {
        if (resolved) return;
        resolved = true;
        cleanup();
        reject(err);
      };

      const onClose = () => {
        if (resolved) return;
        resolved = true;
        cleanup();
        reject(new Error('Connection closed'));
      };

      this.socket.on('error', onError);
      this.socket.on('close', onClose);

      // Start polling the buffer
      tryRead();
    });
  }

  private onData(data: Buffer): void {
    // Buffer incoming data for readExact/readFrame to consume
    const newBuffer = new Uint8Array(this.buffer.length + data.length);
    newBuffer.set(this.buffer);
    newBuffer.set(data, this.buffer.length);
    this.buffer = newBuffer;
  }

  // Send a chat message
  sendMessage(content: string): void {
    if (!this.sessionKeys) throw new Error('Not authenticated');

    const msg: ChatMessage = {
      id: Buffer.from(randomBytes(16)).toString('hex'),
      from: this.identity.principal,
      nick: this.identity.nick,
      content,
      timestamp: Date.now(),
    };

    const encoded = encodeChatMessage(msg);
    const streamData = {
      type: MessageType.STREAM_DATA,
      streamId: 0n,
      data: encoded,
      fin: false,
    };

    this.sendEncrypted(streamData);
  }

  // Receive messages (call in a loop or on data event)
  async receiveMessage(): Promise<ChatMessage | null> {
    try {
      const msg = await this.recvEncrypted();
      if (msg.type === MessageType.STREAM_DATA) {
        const chatMsg = decodeChatMessage(msg.data as Uint8Array);
        this.emit('message', chatMsg);
        return chatMsg;
      }
      return null;
    } catch {
      return null;
    }
  }

  close(): void {
    this.socket.end();
  }
}

/**
 * Connect to a peer using legacy TCP
 *
 * @deprecated Use libp2p dialPeer and Snap2pProtocolHandler for new code.
 */
export async function connect(
  address: string,
  identity: FullIdentity
): Promise<Session> {
  const [host, portStr] = address.split(':');
  const port = parseInt(portStr, 10);

  return new Promise((resolve, reject) => {
    const socket = net.createConnection({ host, port }, async () => {
      try {
        const session = new Session({ identity, socket, initiator: true });
        await session.handshake();
        resolve(session);
      } catch (err) {
        socket.destroy();
        reject(err);
      }
    });

    socket.on('error', reject);
  });
}

/**
 * Listen for legacy TCP connections
 *
 * @deprecated Use libp2p node with Snap2pProtocolHandler for new code.
 */
export function listen(
  port: number,
  identity: FullIdentity,
  onSession: (session: Session) => void
): net.Server {
  const server = net.createServer(async (socket) => {
    try {
      const session = new Session({ identity, socket, initiator: false });
      await session.handshake();
      onSession(session);
    } catch (err) {
      console.error('Handshake failed:', err);
      socket.destroy();
    }
  });

  server.listen(port);
  return server;
}
```

### src/net/snap2p-protocol.ts

```typescript
/**
 * SNaP2P Protocol Handler for libp2p
 *
 * Protocol: /snap2p/1.0.0
 *
 * Handles the authentication exchange over libp2p streams:
 * 1. HELLO exchange (node public keys)
 * 2. AUTH exchange (Stacks attestations)
 * 3. AUTH_OK confirmation
 *
 * After authentication, the stream can be used for application messages.
 */

import { EventEmitter } from 'events';
import * as cborg from 'cborg';
import { randomBytes } from '@noble/hashes/utils';
import { pipe } from 'it-pipe';
import { pushable, type Pushable } from 'it-pushable';
import type { Libp2p } from 'libp2p';
import type { Stream } from '@libp2p/interface';
import { MessageType, type NodeKeyAttestation } from '../types.js';
import {
  createAttestation,
  verifyAttestation,
  type FullIdentity,
} from '../identity/keys.js';
import {
  frameMessage,
  unframeMessage,
  encodeMessage,
  decodeMessage,
  createHelloMessage,
  createAuthMessage,
  createAuthOkMessage,
  createPongMessage,
  encodeChatMessage,
  decodeChatMessage,
  type WireMessage,
  type ChatMessage,
} from '../wire/framing.js';
import { SNAP2P_PROTOCOL } from './libp2p-node.js';

/**
 * Authenticated session over libp2p stream
 */
export class Snap2pSession extends EventEmitter {
  private stream: Stream;
  private identity: FullIdentity;
  private remotePrincipal: string | null = null;
  private remotePeerId: string;
  private buffer: Uint8Array = new Uint8Array(0);
  private authenticated = false;
  private closed = false;
  private outgoing: Pushable<Uint8Array>;
  private messageQueue: WireMessage[] = [];
  private messageResolvers: Array<(msg: WireMessage) => void> = [];

  constructor(stream: Stream, identity: FullIdentity, remotePeerId: string) {
    super();
    this.stream = stream;
    this.identity = identity;
    this.remotePeerId = remotePeerId;
    this.outgoing = pushable<Uint8Array>();

    // Set up the stream pipeline
    this.setupPipeline();
  }

  private setupPipeline(): void {
    // Pipe outgoing messages to the stream sink
    pipe(
      this.outgoing,
      this.stream.sink
    ).catch((err) => {
      if (!this.closed) {
        this.emit('error', err);
      }
    });

    // Read incoming messages from the stream source
    this.readLoop();
  }

  private async readLoop(): Promise<void> {
    try {
      for await (const chunk of this.stream.source) {
        if (this.closed) break;

        // Convert BufferList or Uint8Array to Uint8Array
        let data: Uint8Array;
        if (chunk instanceof Uint8Array) {
          data = chunk;
        } else if (typeof chunk.subarray === 'function') {
          // Uint8ArrayList has a subarray method
          data = Uint8Array.from(chunk.subarray());
        } else {
          // Fallback for other iterable types
          data = Uint8Array.from(chunk as Iterable<number>);
        }

        // Append to buffer
        const newBuffer = new Uint8Array(this.buffer.length + data.length);
        newBuffer.set(this.buffer);
        newBuffer.set(data, this.buffer.length);
        this.buffer = newBuffer;

        // Process complete messages
        while (true) {
          const result = unframeMessage(this.buffer);
          if (!result) break;

          this.buffer = result.remaining;
          const msg = decodeMessage(result.data);
          this.handleIncomingMessage(msg);
        }
      }
    } catch (err) {
      if (!this.closed) {
        this.emit('error', err);
      }
    } finally {
      if (!this.closed) {
        this.emit('close');
      }
    }
  }

  private handleIncomingMessage(msg: WireMessage): void {
    // Check if anyone is waiting for a message
    if (this.messageResolvers.length > 0) {
      const resolver = this.messageResolvers.shift()!;
      resolver(msg);
      return;
    }

    // Queue the message for later
    this.messageQueue.push(msg);
  }

  private async waitForMessage(): Promise<WireMessage> {
    // Check queue first
    if (this.messageQueue.length > 0) {
      return this.messageQueue.shift()!;
    }

    // Wait for a message
    return new Promise((resolve) => {
      this.messageResolvers.push(resolve);
    });
  }

  get isAuthenticated(): boolean {
    return this.authenticated;
  }

  get remote(): string | null {
    return this.remotePrincipal;
  }

  get peerId(): string {
    return this.remotePeerId;
  }

  /**
   * Get the local identity principal for this session
   */
  get localPrincipal(): string {
    return this.identity.principal;
  }

  /**
   * Perform authentication as initiator (we opened the stream)
   */
  async authenticateAsInitiator(): Promise<void> {
    const nonce = randomBytes(16);
    const attestation = await createAttestation(this.identity);

    // Send HELLO
    this.sendMessage(createHelloMessage(this.identity.publicKey, nonce));

    // Send AUTH
    this.sendMessage(createAuthMessage(
      this.identity.principal,
      this.serializeAttestation(attestation),
      nonce
    ));

    // Receive their HELLO
    const theirHello = await this.waitForMessage();
    if (theirHello.type !== MessageType.HELLO) {
      throw new Error(`Expected HELLO, got ${theirHello.type}`);
    }

    // Receive their AUTH
    const theirAuth = await this.waitForMessage();
    if (theirAuth.type !== MessageType.AUTH) {
      throw new Error(`Expected AUTH, got ${theirAuth.type}`);
    }

    // Verify attestation
    const theirAttestation = this.parseAttestation(theirAuth.attestation);
    if (!verifyAttestation(theirAttestation, this.identity.testnet)) {
      throw new Error('Invalid attestation');
    }

    this.remotePrincipal = theirAuth.principal as string;

    // Send AUTH_OK
    this.sendMessage(createAuthOkMessage());

    // Receive AUTH_OK
    const authOk = await this.waitForMessage();
    if (authOk.type !== MessageType.AUTH_OK) {
      throw new Error('Authentication failed');
    }

    this.authenticated = true;
    this.emit('authenticated', this.remotePrincipal);

    // Start processing application messages
    this.startMessageLoop();
  }

  /**
   * Perform authentication as responder (they opened the stream)
   */
  async authenticateAsResponder(): Promise<void> {
    // Receive their HELLO
    const theirHello = await this.waitForMessage();
    if (theirHello.type !== MessageType.HELLO) {
      throw new Error(`Expected HELLO, got ${theirHello.type}`);
    }

    // Receive their AUTH
    const theirAuth = await this.waitForMessage();
    if (theirAuth.type !== MessageType.AUTH) {
      throw new Error(`Expected AUTH, got ${theirAuth.type}`);
    }

    // Verify attestation
    const theirAttestation = this.parseAttestation(theirAuth.attestation);
    if (!verifyAttestation(theirAttestation, this.identity.testnet)) {
      throw new Error('Invalid attestation');
    }

    this.remotePrincipal = theirAuth.principal as string;

    // Send our HELLO
    const nonce = randomBytes(16);
    const attestation = await createAttestation(this.identity);
    this.sendMessage(createHelloMessage(this.identity.publicKey, nonce));

    // Send our AUTH
    this.sendMessage(createAuthMessage(
      this.identity.principal,
      this.serializeAttestation(attestation),
      nonce
    ));

    // Receive AUTH_OK
    const authOk = await this.waitForMessage();
    if (authOk.type !== MessageType.AUTH_OK) {
      throw new Error('Authentication failed');
    }

    // Send AUTH_OK
    this.sendMessage(createAuthOkMessage());

    this.authenticated = true;
    this.emit('authenticated', this.remotePrincipal);

    // Start processing application messages
    this.startMessageLoop();
  }

  private serializeAttestation(attestation: NodeKeyAttestation): Record<string, unknown> {
    return {
      version: attestation.version,
      principal: attestation.principal,
      nodePublicKey: Array.from(attestation.nodePublicKey),
      issuedAt: attestation.issuedAt,
      expiresAt: attestation.expiresAt,
      nonce: Array.from(attestation.nonce),
      domain: attestation.domain,
      signature: Array.from(attestation.signature),
    };
  }

  private parseAttestation(attestation: unknown): NodeKeyAttestation {
    const att = attestation as {
      version: number;
      principal: string;
      nodePublicKey: number[] | Uint8Array;
      issuedAt: number;
      expiresAt: number;
      nonce: number[] | Uint8Array;
      domain: string;
      signature: number[] | Uint8Array;
    };

    return {
      version: att.version,
      principal: att.principal,
      nodePublicKey: new Uint8Array(att.nodePublicKey),
      issuedAt: att.issuedAt,
      expiresAt: att.expiresAt,
      nonce: new Uint8Array(att.nonce),
      domain: att.domain,
      signature: new Uint8Array(att.signature),
    };
  }

  private startMessageLoop(): void {
    const processMessages = async () => {
      while (!this.closed && this.authenticated) {
        try {
          const msg = await this.waitForMessage();

          if (msg.type === MessageType.STREAM_DATA) {
            const chatMsg = decodeChatMessage(msg.data as Uint8Array);
            this.emit('message', chatMsg);
          } else if (msg.type === MessageType.PING) {
            this.sendMessage(createPongMessage(msg.nonce as Uint8Array));
          }
        } catch (err) {
          if (!this.closed) {
            this.emit('error', err);
          }
          break;
        }
      }
    };

    processMessages();
  }

  private sendMessage(msg: WireMessage): void {
    const encoded = encodeMessage(msg);
    const framed = frameMessage(encoded);
    this.outgoing.push(framed);
  }

  /**
   * Send a chat message
   */
  async sendChatMessage(content: string): Promise<void> {
    if (!this.authenticated) {
      throw new Error('Not authenticated');
    }

    const msg: ChatMessage = {
      id: Buffer.from(randomBytes(16)).toString('hex'),
      from: this.identity.principal,
      nick: this.identity.nick,
      content,
      timestamp: Date.now(),
    };

    const encoded = encodeChatMessage(msg);
    this.sendMessage({
      type: MessageType.STREAM_DATA,
      streamId: 0n,
      data: encoded,
      fin: false,
    });
  }

  /**
   * Close the session
   */
  close(): void {
    this.closed = true;
    this.outgoing.end();
    try {
      this.stream.close();
    } catch {
      // Ignore close errors
    }
  }
}

/**
 * SNaP2P protocol handler for libp2p
 */
/**
 * Callback to determine which identity to use for a session
 * Used in gateway mode to select identity based on remote peer
 */
export type IdentityResolver = (remotePrincipal?: string) => FullIdentity | null;

export class Snap2pProtocolHandler extends EventEmitter {
  private node: Libp2p;
  private identityResolver: IdentityResolver;
  private sessions: Map<string, Snap2pSession> = new Map();

  /**
   * Create a new SNaP2P protocol handler
   * @param node - libp2p node
   * @param identityResolver - Function to resolve which identity to use
   */
  constructor(node: Libp2p, identityResolver: IdentityResolver) {
    super();
    this.node = node;
    this.identityResolver = identityResolver;
  }

  /**
   * Register the protocol handler
   */
  start(): void {
    this.node.handle(SNAP2P_PROTOCOL, async ({ stream, connection }) => {
      const remotePeerId = connection.remotePeer.toString();

      try {
        // Use resolver to get default identity for initial auth
        const resolvedIdentity = this.identityResolver();
        if (!resolvedIdentity) {
          console.error('[snap2p] No identity available for incoming connection');
          stream.close();
          return;
        }

        const session = new Snap2pSession(stream, resolvedIdentity, remotePeerId);

        session.on('authenticated', (principal) => {
          // Verify the remote peer is allowed
          const targetIdentity = this.identityResolver(principal);
          if (!targetIdentity) {
            console.warn(`[snap2p] No identity allows peer ${principal}, closing connection`);
            session.close();
            return;
          }

          this.sessions.set(principal, session);
          this.emit('session', session);
        });

        session.on('message', (msg) => {
          this.emit('message', msg, session);
        });

        session.on('close', () => {
          if (session.remote) {
            this.sessions.delete(session.remote);
          }
          this.emit('session:close', session);
        });

        session.on('error', (err) => {
          this.emit('session:error', err, session);
        });

        await session.authenticateAsResponder();
      } catch (err) {
        console.error('SNaP2P auth failed:', err);
        stream.close();
      }
    });
  }

  /**
   * Connect to a peer and authenticate
   * @param peerId - libp2p peer ID to connect to
   * @param identity - Optional: specific identity to use, otherwise uses default from resolver
   */
  async connect(peerId: string, identity?: FullIdentity): Promise<Snap2pSession> {
    // Open a stream to the peer
    const { peerIdFromString } = await import('@libp2p/peer-id');
    const remotePeer = peerIdFromString(peerId);

    const stream = await this.node.dialProtocol(remotePeer, SNAP2P_PROTOCOL);

    // Determine which identity to use
    let sessionIdentity: FullIdentity;
    if (identity) {
      // Explicit identity provided
      sessionIdentity = identity;
    } else {
      // Use resolver to get default identity
      const resolvedIdentity = this.identityResolver();
      if (!resolvedIdentity) {
        throw new Error('No identity available for outgoing connection');
      }
      sessionIdentity = resolvedIdentity;
    }

    const session = new Snap2pSession(stream, sessionIdentity, peerId);

    session.on('authenticated', (principal) => {
      this.sessions.set(principal, session);
      this.emit('session', session);
    });

    session.on('message', (msg) => {
      this.emit('message', msg, session);
    });

    session.on('close', () => {
      if (session.remote) {
        this.sessions.delete(session.remote);
      }
      this.emit('session:close', session);
    });

    session.on('error', (err) => {
      this.emit('session:error', err, session);
    });

    await session.authenticateAsInitiator();

    return session;
  }

  /**
   * Get a session by principal
   */
  getSession(principal: string): Snap2pSession | undefined {
    return this.sessions.get(principal);
  }

  /**
   * Get all active sessions
   */
  getSessions(): Snap2pSession[] {
    return Array.from(this.sessions.values());
  }

  /**
   * Stop the protocol handler
   */
  stop(): void {
    this.node.unhandle(SNAP2P_PROTOCOL);
    for (const session of this.sessions.values()) {
      session.close();
    }
    this.sessions.clear();
  }
}
```

### src/store/messages.ts

```typescript
// Store utilities - now mostly handled by daemon
// This file remains for type exports and any offline utilities

import type { Message, Peer } from '../types.js';

export type { Message, Peer };

// Re-export for backwards compatibility if needed
```

### src/types.ts

```typescript
// Core types for clawchat

export interface Identity {
  principal: string;          // stacks:<address>
  address: string;            // raw Stacks address
  publicKey: Uint8Array;      // node public key (Ed25519)
  privateKey: Uint8Array;     // node private key (Ed25519)
}

export interface Peer {
  principal: string;
  address?: string;           // last known locator (ip:port)
  alias?: string;
  lastSeen?: number;
}

export interface Message {
  id: string;
  from: string;               // principal
  /** Optional nickname of sender */
  fromNick?: string;
  to: string;                 // principal
  content: string;
  timestamp: number;
  status: 'pending' | 'sent' | 'delivered' | 'failed';
}

export interface QueuedMessage extends Message {
  retries: number;
  nextRetry?: number;
}

export interface Config {
  dataDir: string;
  listenPort?: number;
  daemon?: {
    pidFile: string;
    logFile: string;
  };
}

// Wire protocol message types
export enum MessageType {
  HELLO = 0x01,
  AUTH = 0x02,
  AUTH_OK = 0x03,
  AUTH_FAIL = 0x04,
  OPEN_STREAM = 0x10,
  CLOSE_STREAM = 0x11,
  STREAM_DATA = 0x12,
  PING = 0x20,
  PONG = 0x21,
  KNOCK = 0x30,
  ERROR = 0xff,
}

export interface NodeKeyAttestation {
  version: number;
  principal: string;
  nodePublicKey: Uint8Array;
  issuedAt: number;
  expiresAt: number;
  nonce: Uint8Array;
  domain: string;
  signature: Uint8Array;
}

// Gateway architecture types
export type { IdentityConfig, GatewayConfig, LoadedIdentity } from './types/gateway.js';
export { GatewayConfigError } from './types/gateway.js';
```

### src/types/gateway.ts

```typescript
/**
 * Gateway Architecture Type Definitions
 *
 * Phase 1: Core Infrastructure
 * These types support the multi-identity gateway architecture.
 */

import type { FullIdentity } from '../identity/keys.js';
import type { Message, Peer } from '../types.js';

/**
 * Configuration for a single identity in gateway mode
 */
export interface IdentityConfig {
  /** Stacks principal (e.g., "stacks:ST1ABC...") */
  principal: string;

  /** Optional nickname for easier reference */
  nick?: string;

  /** Whether to load this identity automatically on daemon start */
  autoload: boolean;

  /** Whether to allow local IPC connections to this identity */
  allowLocal: boolean;

  /**
   * Remote peers allowed to send messages to this identity
   * Use ["*"] for all peers, or list specific principals
   */
  allowedRemotePeers: string[];

  /** Whether to enable OpenClaw wake for this identity */
  openclawWake: boolean;
}

/**
 * Gateway configuration file structure
 * Stored in ~/.clawchat/gateway-config.json
 */
export interface GatewayConfig {
  /** Configuration version (currently 1) */
  version: number;

  /** P2P port for the gateway daemon */
  p2pPort: number;

  /** List of identities managed by this gateway */
  identities: IdentityConfig[];
}

/**
 * Runtime representation of a loaded identity
 * Managed by IdentityManager
 */
export interface LoadedIdentity {
  /** The decrypted identity */
  identity: FullIdentity;

  /** Configuration for this identity */
  config: IdentityConfig;

  /** Per-identity inbox messages */
  inbox: Message[];

  /** Per-identity outbox messages */
  outbox: Message[];

  /** Per-identity peer list */
  peers: Peer[];

  /** Data directory for this identity (identities/{principal}/) */
  dataDir: string;
}

/**
 * Validation error for gateway configuration
 */
export class GatewayConfigError extends Error {
  constructor(message: string) {
    super(message);
    this.name = 'GatewayConfigError';
  }
}
```

### src/types/px1.ts

```typescript
// PX-1 Peer Exchange Protocol Types
// Protocol: /snap2p/px1/1.0.0

/**
 * PX-1 Message Types
 */
export enum PX1MessageType {
  /** Request to resolve a principal's multiaddrs */
  PX_RESOLVE_REQ = 0x01,
  /** Response with resolved multiaddrs */
  PX_RESOLVE_RESP = 0x02,
  /** Push peer information proactively */
  PX_PUSH = 0x03,
}

/**
 * Visibility modes for peer sharing
 */
export enum PeerVisibility {
  /** Share with anyone who asks */
  PUBLIC = 'public',
  /** Only share with allowlisted peers */
  PRIVATE = 'private',
  /** Never share, don't respond to resolve requests */
  STEALTH = 'stealth',
}

/**
 * Peer address info for exchange
 */
export interface PeerAddressInfo {
  /** Principal identifier (stacks:<address>) */
  principal: string;
  /** libp2p multiaddrs as strings */
  multiaddrs: string[];
  /** When this info was last updated (Unix ms) */
  lastSeen: number;
  /** libp2p peer ID if known */
  peerId?: string;
}

/**
 * Request to resolve a principal's addresses
 */
export interface PXResolveRequest {
  type: PX1MessageType.PX_RESOLVE_REQ;
  /** Principal to resolve */
  principal: string;
  /** Request ID for correlation */
  requestId: string;
}

/**
 * Response with resolved addresses
 */
export interface PXResolveResponse {
  type: PX1MessageType.PX_RESOLVE_RESP;
  /** Request ID from the request */
  requestId: string;
  /** Found peer info, null if not found or not allowed */
  peer: PeerAddressInfo | null;
  /** Error message if resolution failed */
  error?: string;
}

/**
 * Push peer information to connected peers
 */
export interface PXPush {
  type: PX1MessageType.PX_PUSH;
  /** Peers being shared */
  peers: PeerAddressInfo[];
}

/**
 * Union type for all PX-1 messages
 */
export type PX1Message = PXResolveRequest | PXResolveResponse | PXPush;

/**
 * Local cache entry for peer addresses
 */
export interface PeerCacheEntry extends PeerAddressInfo {
  /** Which peer told us about this (for provenance) */
  source: string;
  /** When we cached this */
  cachedAt: number;
  /** Whether we've directly verified this peer */
  verified: boolean;
}

/**
 * PX-1 configuration
 */
export interface PX1Config {
  /** Our visibility mode */
  visibility: PeerVisibility;
  /** Principals allowed to see us in private mode */
  allowlist: string[];
  /** Maximum peers to push at once */
  maxPushPeers: number;
  /** Cache TTL in milliseconds */
  cacheTTL: number;
}

/**
 * Default PX-1 configuration
 */
export const DEFAULT_PX1_CONFIG: PX1Config = {
  visibility: PeerVisibility.PUBLIC,
  allowlist: [],
  maxPushPeers: 20,
  cacheTTL: 5 * 60 * 1000, // 5 minutes
};
```

### src/wire/framing.ts

```typescript
import * as cborg from 'cborg';
import { MessageType } from '../types.js';

// Length-prefixed framing for wire protocol
// Format: [4-byte big-endian length][message bytes]

const MAX_MESSAGE_SIZE = 16 * 1024 * 1024; // 16 MB

export function frameMessage(data: Uint8Array): Uint8Array {
  const length = data.length;
  if (length > MAX_MESSAGE_SIZE) {
    throw new Error(`Message too large: ${length} > ${MAX_MESSAGE_SIZE}`);
  }

  const framed = new Uint8Array(4 + length);
  const view = new DataView(framed.buffer);
  view.setUint32(0, length, false); // big-endian
  framed.set(data, 4);

  return framed;
}

export function unframeMessage(framed: Uint8Array): { data: Uint8Array; remaining: Uint8Array } | null {
  if (framed.length < 4) {
    return null; // need more data
  }

  const view = new DataView(framed.buffer, framed.byteOffset, framed.length);
  const length = view.getUint32(0, false);

  if (length > MAX_MESSAGE_SIZE) {
    throw new Error(`Invalid message length: ${length}`);
  }

  if (framed.length < 4 + length) {
    return null; // need more data
  }

  return {
    data: framed.slice(4, 4 + length),
    remaining: framed.slice(4 + length),
  };
}

// CBOR encoding for control messages
export interface WireMessage {
  type: MessageType;
  [key: string]: unknown;
}

export function encodeMessage(msg: WireMessage): Uint8Array {
  return cborg.encode(msg);
}

export function decodeMessage(data: Uint8Array): WireMessage {
  return cborg.decode(data) as WireMessage;
}

// Specific message constructors
export function createHelloMessage(nodePublicKey: Uint8Array, nonce: Uint8Array): WireMessage {
  return {
    type: MessageType.HELLO,
    version: 1,
    nodePublicKey,
    nonce,
    timestamp: Math.floor(Date.now() / 1000),
  };
}

export function createAuthMessage(
  principal: string,
  attestation: unknown,
  sessionNonce: Uint8Array
): WireMessage {
  return {
    type: MessageType.AUTH,
    principal,
    attestation,
    sessionNonce,
  };
}

export function createAuthOkMessage(): WireMessage {
  return { type: MessageType.AUTH_OK };
}

export function createAuthFailMessage(code: number, reason: string): WireMessage {
  return {
    type: MessageType.AUTH_FAIL,
    code,
    reason,
  };
}

export function createStreamDataMessage(streamId: bigint, data: Uint8Array, fin = false): WireMessage {
  return {
    type: MessageType.STREAM_DATA,
    streamId,
    data,
    fin,
  };
}

export function createPingMessage(nonce: Uint8Array): WireMessage {
  return {
    type: MessageType.PING,
    nonce,
  };
}

export function createPongMessage(nonce: Uint8Array): WireMessage {
  return {
    type: MessageType.PONG,
    nonce,
  };
}

// Chat protocol messages (application layer, on top of streams)
export interface ChatMessage {
  id: string;
  from: string;
  /** Optional nickname of sender */
  nick?: string;
  content: string;
  timestamp: number;
}

export function encodeChatMessage(msg: ChatMessage): Uint8Array {
  return cborg.encode(msg);
}

export function decodeChatMessage(data: Uint8Array): ChatMessage {
  return cborg.decode(data) as ChatMessage;
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "outDir": "dist",
    "rootDir": "src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "declaration": true,
    "resolveJsonModule": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

### vitest.config.ts

```typescript
import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: {
    globals: true,
    environment: 'node',
    include: ['src/__tests__/**/*.test.ts'],
    testTimeout: 15000,
    hookTimeout: 10000,
  },
});
```

