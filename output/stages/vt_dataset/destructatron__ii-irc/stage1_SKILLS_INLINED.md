---
name: ii-irc
description: Persistent IRC presence using ii (minimalist file-based IRC client) with event-driven mention detection. Use when setting up an AI agent on IRC, monitoring IRC channels, sending IRC messages, or integrating OpenClaw with IRC via ii. Covers ii setup, mention watcher, systemd services, and message sending/reading.
metadata: {"openclaw":{"os":["linux"],"requires":{"bins":["ii"]},"install":[{"id":"pacman","kind":"shell","command":"sudo pacman -S ii","bins":["ii"],"label":"Install ii via pacman (Arch)"},{"id":"apt","kind":"apt","packages":["ii"],"bins":["ii"],"label":"Install ii via apt (Debian/Ubuntu)"},{"id":"source","kind":"shell","command":"git clone https://git.suckless.org/ii && cd ii && make && sudo make install","bins":["ii"],"label":"Build ii from source"}]}}
---

# ii-IRC: Event-Driven IRC for AI Agents

ii writes all channel activity to plain files. A watcher script monitors for mentions and triggers OpenClaw system events. Responses are sent by writing to a FIFO.

## Architecture

```
~/irc/
├── irc.sh              # Management script (start/stop/status/send)
├── watch-daemon.sh     # Mention watcher → openclaw system event
└── <server>/
    └── <channel>/
        ├── in          # FIFO - write here to send messages
        └── out         # Append-only log of all channel messages
```

## Quick Setup

### 1. Install ii

ii is in most package managers. On Arch: `pacman -S ii`. On Debian/Ubuntu: `apt install ii`. Or build from [suckless.org](https://tools.suckless.org/ii/).

### 2. Create scripts

Run the bundled setup script (creates `~/irc/irc.sh` and `~/irc/watch-daemon.sh`):

```bash
bash scripts/setup.sh --server irc.example.org --port 6667 --nick MyBot --channel "#mychannel"
```

Or create them manually — see `scripts/irc.sh.template` and `scripts/watch-daemon.sh.template`.

### 3. Create systemd user services (recommended)

For auto-start on boot:

```bash
mkdir -p ~/.config/systemd/user

# IRC connection service
cat > ~/.config/systemd/user/irc-bot.service << 'EOF'
[Unit]
Description=IRC connection (ii)
After=network-online.target
Wants=network-online.target

[Service]
Type=simple
ExecStart=/usr/bin/ii -s SERVER -p PORT -n NICK -i %h/irc
ExecStartPost=/bin/bash -c 'sleep 3 && echo "/j CHANNEL" > %h/irc/SERVER/in'
Restart=always
RestartSec=10

[Install]
WantedBy=default.target
EOF

# Mention watcher service
cat > ~/.config/systemd/user/irc-watcher.service << 'EOF'
[Unit]
Description=IRC mention watcher
After=irc-bot.service
Wants=irc-bot.service

[Service]
Type=simple
ExecStart=%h/irc/watch-daemon.sh
Restart=always
RestartSec=5

[Install]
WantedBy=default.target
EOF

# Replace SERVER, PORT, NICK, CHANNEL in the service files, then:
systemctl --user daemon-reload
systemctl --user enable --now irc-bot.service irc-watcher.service
```

## Sending Messages

```bash
# Via the management script
~/irc/irc.sh send "Hello, world!"

# Or write directly to the FIFO
echo "Hello, world!" > ~/irc/<server>/<channel>/in
```

**Important:** ii splits long messages at byte boundaries, which can break mid-word or mid-UTF8 character. Keep messages under ~400 characters. For longer content, split into multiple messages with brief pauses between them.

## Reading Context

```bash
# Last N messages (token-efficient)
tail -n 20 ~/irc/<server>/<channel>/out

# Quick status (last 5 messages)
~/irc/irc.sh status
```

**Never** read the entire `out` file — it grows indefinitely. Always use `tail` with a limit.

## How Mention Detection Works

1. `watch-daemon.sh` runs `tail -F` on the channel's `out` file
2. Each new line is checked (case-insensitive) for the bot's nick
3. Own messages and join/part notices are skipped
4. On match → `openclaw system event --text "IRC mention: <message>" --mode now`
5. OpenClaw wakes and can respond via the `in` FIFO

This is event-driven — zero polling, instant response, minimal resource usage.

## Joining Multiple Channels

ii supports multiple channels on the same server. For each additional channel:

```bash
echo "/j #other-channel" > ~/irc/<server>/in
```

To watch multiple channels, either run separate watcher instances or modify `watch-daemon.sh` to monitor multiple `out` files.

## Troubleshooting

- **Not connecting:** Check `ii` is running (`pgrep -f "ii -s"`), verify server/port
- **Not joining channel:** The `in` FIFO must exist; check `ExecStartPost` timing (increase sleep if needed)
- **Mentions not triggering:** Verify watcher is running (`pgrep -f watch-daemon`), check nick matches
- **Messages splitting weirdly:** Shorten messages; ii has a ~512 byte IRC protocol limit
- **Reconnection:** systemd `Restart=always` handles this; ii exits on disconnect, systemd restarts it

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "destructatron",
  "slug": "ii-irc",
  "displayName": "ii-IRC",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769864806400,
    "commit": "https://github.com/clawdbot/skills/commit/575f8b1a62c21d21deea23633c0ac471ecc24c6b"
  },
  "history": []
}
```

### scripts/setup.sh

```shell
#!/bin/bash
# ii-IRC setup script — creates management script and mention watcher
# Usage: bash setup.sh --server irc.example.org --port 6667 --nick MyBot --channel "#mychannel"

set -euo pipefail

# Defaults
SERVER=""
PORT="6667"
NICK=""
CHANNEL=""
IRC_DIR="$HOME/irc"

usage() {
    echo "Usage: $0 --server SERVER --nick NICK --channel CHANNEL [--port PORT] [--dir DIR]"
    echo ""
    echo "Options:"
    echo "  --server   IRC server hostname (required)"
    echo "  --nick     Bot nickname (required)"
    echo "  --channel  Channel to join, e.g. '#mychannel' (required)"
    echo "  --port     Server port (default: 6667)"
    echo "  --dir      IRC directory (default: ~/irc)"
    exit 1
}

while [[ $# -gt 0 ]]; do
    case "$1" in
        --server)  SERVER="$2"; shift 2 ;;
        --port)    PORT="$2"; shift 2 ;;
        --nick)    NICK="$2"; shift 2 ;;
        --channel) CHANNEL="$2"; shift 2 ;;
        --dir)     IRC_DIR="$2"; shift 2 ;;
        -h|--help) usage ;;
        *) echo "Unknown option: $1"; usage ;;
    esac
done

[[ -z "$SERVER" ]] && { echo "Error: --server is required"; usage; }
[[ -z "$NICK" ]] && { echo "Error: --nick is required"; usage; }
[[ -z "$CHANNEL" ]] && { echo "Error: --channel is required"; usage; }

# Check ii is installed
if ! command -v ii &>/dev/null; then
    echo "Error: ii is not installed. Install it first:"
    echo "  Arch: sudo pacman -S ii"
    echo "  Debian/Ubuntu: sudo apt install ii"
    echo "  Source: https://tools.suckless.org/ii/"
    exit 1
fi

mkdir -p "$IRC_DIR"

echo "Creating IRC scripts in $IRC_DIR..."

# --- irc.sh ---
cat > "$IRC_DIR/irc.sh" << SCRIPT
#!/bin/bash
# IRC manager — controls ii and the mention watcher
# Usage: ./irc.sh [start|stop|status|restart|send MESSAGE]

IRC_DIR="$IRC_DIR"
SERVER="$SERVER"
PORT="$PORT"
NICK="$NICK"
CHANNEL="$CHANNEL"
CHANNEL_IN="\$IRC_DIR/\$SERVER/\$CHANNEL/in"

case "\${1:-status}" in
    start)
        if ! pgrep -f "ii -s \$SERVER" > /dev/null; then
            echo "Starting ii..."
            nohup ii -s "\$SERVER" -p "\$PORT" -n "\$NICK" -i "\$IRC_DIR" > /dev/null 2>&1 &
            sleep 3
            echo "/j \$CHANNEL" > "\$IRC_DIR/\$SERVER/in"
            sleep 1
            echo "ii started and joined \$CHANNEL"
        else
            echo "ii already running"
        fi

        if ! pgrep -f "watch-daemon.sh" > /dev/null; then
            echo "Starting watcher..."
            nohup "\$IRC_DIR/watch-daemon.sh" > "\$IRC_DIR/watch.log" 2>&1 &
            echo "Watcher started"
        else
            echo "Watcher already running"
        fi
        ;;

    stop)
        echo "Stopping watcher..."
        pkill -f "watch-daemon.sh" 2>/dev/null
        echo "Stopping ii..."
        pkill -f "ii -s \$SERVER" 2>/dev/null
        echo "Stopped"
        ;;

    restart)
        \$0 stop
        sleep 2
        \$0 start
        ;;

    status)
        echo "=== IRC Status ==="
        if pgrep -f "ii -s \$SERVER" > /dev/null; then
            echo "ii: running (\$(pgrep -f "ii -s \$SERVER"))"
        else
            echo "ii: stopped"
        fi

        if pgrep -f "watch-daemon.sh" > /dev/null; then
            echo "watcher: running (\$(pgrep -f "watch-daemon.sh"))"
        else
            echo "watcher: stopped"
        fi

        if [[ -f "\$IRC_DIR/\$SERVER/\$CHANNEL/out" ]]; then
            LINES=\$(wc -l < "\$IRC_DIR/\$SERVER/\$CHANNEL/out")
            echo "channel log: \$LINES lines"
            echo ""
            echo "=== Last 5 messages ==="
            tail -5 "\$IRC_DIR/\$SERVER/\$CHANNEL/out" | sed 's/^[0-9]* //'
        fi
        ;;

    send)
        shift
        if [[ -z "\$*" ]]; then
            echo "Usage: \$0 send MESSAGE"
            exit 1
        fi
        echo "\$*" > "\$CHANNEL_IN"
        echo "Sent: \$*"
        ;;

    *)
        echo "Usage: \$0 [start|stop|status|restart|send MESSAGE]"
        exit 1
        ;;
esac
SCRIPT

chmod +x "$IRC_DIR/irc.sh"

# --- watch-daemon.sh ---
cat > "$IRC_DIR/watch-daemon.sh" << SCRIPT
#!/bin/bash
# Continuous IRC watcher for ii — triggers OpenClaw on mentions
# Usage: ./watch-daemon.sh (run in background or as a service)

IRC_DIR="$IRC_DIR"
CHANNEL_OUT="\$IRC_DIR/$SERVER/$CHANNEL/out"
NICK="$NICK"

echo "Starting IRC watcher for \$NICK mentions..."
echo "Watching: \$CHANNEL_OUT"

tail -n 0 -F "\$CHANNEL_OUT" 2>/dev/null | while read -r line; do
    # Skip own messages
    if echo "\$line" | grep -q "<\$NICK>"; then
        continue
    fi

    # Skip join/part/mode messages about ourselves
    if echo "\$line" | grep -qE "^[0-9]+ -!- \$NICK"; then
        continue
    fi

    # Check for mentions (case insensitive)
    if echo "\$line" | grep -qi "\$NICK"; then
        MSG=\$(echo "\$line" | sed 's/^[0-9]* //')
        echo "[\$(date '+%H:%M:%S')] Mention detected: \$MSG"
        openclaw system event --text "IRC mention: \$MSG" --mode now
    fi
done
SCRIPT

chmod +x "$IRC_DIR/watch-daemon.sh"

echo ""
echo "✅ Created:"
echo "  $IRC_DIR/irc.sh          (management script)"
echo "  $IRC_DIR/watch-daemon.sh (mention watcher)"
echo ""
echo "Quick start:"
echo "  $IRC_DIR/irc.sh start    # Start ii + watcher"
echo "  $IRC_DIR/irc.sh status   # Check status"
echo "  $IRC_DIR/irc.sh send 'Hello!'  # Send a message"
echo ""
echo "For auto-start on boot, create systemd user services."
echo "See SKILL.md for service file templates."
```

