---
name: philips-hue-thinking
description: Visual AI activity indicator using Philips Hue lights. Pulse red when thinking, green when done.
homepage: https://github.com/yourusername/philips-hue-thinking
metadata: {"clawdbot":{"emoji":"🚦","requires":{"bins":["hue"]},"install":[{"id":"manual","kind":"manual","label":"Copy hue script to PATH"}]}}
---

# Philips Hue Thinking Indicator

**Visual AI activity indicator** — Connect your AI assistant's work status to your physical environment through Philips Hue smart lights.

![Demo](https://img.shields.io/badge/status-active-green)

## What It Does

Turns a Philips Hue light into an **AI activity indicator**:

| Light State | Meaning |
|-------------|---------|
| 🟢 **Green** | Ready / Done / Idle |
| 🔴 **Pulsing Red** | AI is thinking, analyzing, or planning |
| 🔴 **Solid Red** | AI is actively building/working |

## Why Use This?

- **Ambient awareness** — Know when your AI is working without checking screens
- **Flow state protection** — Visual indicator prevents interruptions during deep work
- **Satisfying completion** — Green light signals "ready for next task"
- **Conversation starter** — "My AI has a physical presence in my house"

## Quick Start

### 1. Setup Your Hue Bridge

```bash
# Find your bridge IP (check router or Hue app), then run:
hue setup <bridge-ip>

# Example:
hue setup 192.168.1.100
```

### 2. Find Your Light

```bash
hue lights

# Output:
#   2: Bed room 1 💡 ON
#   3: Bedroom 2 ⚫ OFF
#   5: Front door 💡 ON  ← Use this one
```

### 3. Use It

```bash
# AI starts thinking
hue thinking 5

# AI is done
hue done 5
```

## Installation

### Option 1: Copy to PATH

```bash
# Clone or download
git clone https://github.com/yourusername/philips-hue-thinking.git

# Add to PATH
cp philips-hue-thinking/hue /usr/local/bin/
chmod +x /usr/local/bin/hue
```

### Option 2: Use Directly

```bash
# Add to your shell profile (.zshrc or .bashrc)
export PATH="$PATH:/path/to/philips-hue-thinking"

# Then reload
source ~/.zshrc
```

## Commands

### Core Commands

```bash
# Setup (press bridge button first!)
hue setup <bridge-ip>

# List all lights
hue lights

# Thinking mode (pulsing red)
hue thinking <light-id>

# Done (solid green)
hue done <light-id>

# Set any color
hue set <light-id> <color>
```

### Available Colors

```bash
hue set 5 red
hue set 5 green
hue set 5 blue
hue set 5 yellow
hue set 5 purple
hue set 5 orange
```

### Utility Commands

```bash
# Turn off
hue off 5

# Pulse continuously
hue pulse 5 --color red
```

## Workflow Integration

### With AI Assistants

**Planning Mode:**
```
User: "Planning mode — I want to build a website"
AI:  [runs 'hue thinking 5'] 🔴 Pulsing...
     "Here are my questions..."
User: [answers]
AI:  [runs 'hue done 5'] ✅ Green
     "Starting build now..."
     [runs 'hue thinking 5'] 🔴 Solid red while building
AI:  [runs 'hue done 5'] ✅ Green
     "Done!"
```

### Shell Aliases

Add to `~/.zshrc`:

```bash
# Quick aliases
alias think='hue thinking 5'
alias done='hue done 5'
```

Then just type:
```bash
think  # Light pulses red
done   # Light turns green
```

## Technical Details

### How It Works

1. **Hue Bridge API** — Communicates via local HTTP API
2. **Color XY Values** — Uses CIE color space for accurate colors
3. **Background Pulse** — Bash loop dims/brightens light
4. **Stateless** — Stores config in `~/.config/philips-hue/`

### Color XY Values

| Color | X | Y |
|-------|---|---|
| Red | 0.675 | 0.322 |
| Green | 0.214 | 0.709 |
| Blue | 0.167 | 0.040 |
| Yellow | 0.492 | 0.476 |
| Purple | 0.265 | 0.100 |
| Orange | 0.600 | 0.380 |

### The Pulse Effect

```bash
# Brightness oscillation
254 (bright) → 50 (dim) → 254

# Timing
~2 second cycle
Background process keeps pulsing
```

## Configuration

Config stored in: `~/.config/philips-hue/config.json`

```json
{
  "bridge_ip": "192.168.1.100",
  "username": "your-api-key"
}
```

## Requirements

- Philips Hue Bridge (v2)
- Philips Hue color bulbs
- macOS/Linux with `curl`
- Bash 4.0+

## Troubleshooting

### "Link button not pressed"

Press the **physical button** on your Hue Bridge, then run setup within 30 seconds.

### Light not responding

```bash
# Check connection
hue lights

# Verify config
cat ~/.config/philips-hue/config.json
```

### Pulse won't stop

```bash
# Kill background process
pkill -f "hue-pulse-loop"

# Reset light
hue done 5
```

## Future Ideas

- [ ] Auto-trigger via AI session lifecycle
- [ ] Multiple lights for different task types
- [ ] Heartbeat mode (gentle pulse every 30 min)
- [ ] Error state (flash purple)
- [ ] Success celebration (rainbow effect)

## License

MIT — See LICENSE file

## Credits

Created by Jesse & Kate (Clawdbot)  
Inspired by the need for AI physical presence

---

**Questions?** Open an issue or DM @jesse on Twitter

## [Additional Markdown]

### README.md

# Philips Hue Thinking Indicator 🚦

> Give your AI assistant a physical presence through smart lights

[![Version](https://img.shields.io/badge/version-1.0.0-blue)](https://github.com/yourusername/philips-hue-thinking)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-macOS%20%7C%20Linux-lightgrey)]()

## What Is This?

A **visual AI activity indicator** that connects your AI assistant's work status to your physical environment through Philips Hue lights.

| Light State | Meaning |
|-------------|---------|
| 🟢 **Green** | Ready / Done / Idle |
| 🔴 **Pulsing Red** | AI is thinking, analyzing, or planning |
| 🔴 **Solid Red** | AI is actively building/working |

![Demo Animation](https://media.giphy.com/media/your-demo-here/giphy.gif)

## Why Use This?

- **Ambient awareness** — Know when your AI is working without checking screens
- **Flow state protection** — Visual indicator prevents interruptions during deep work  
- **Satisfying completion** — Green light signals "ready for next task"
- **Conversation starter** — "My AI has a physical presence in my house"

## Quick Start

```bash
# 1. Install
brew install your-tap/philips-hue-thinking  # or copy hue to PATH

# 2. Find your Hue Bridge IP
# Check your router admin or the Hue app
# Usually something like: 192.168.1.xxx

# 3. Setup (press Hue Bridge button when prompted)
hue setup 192.168.1.100

# 4. Find your light
hue lights

# 5. Use it!
hue thinking 5   # Light pulses red (AI working)
hue done 5       # Light turns green (AI done)
```

## Installation

### Option 1: Homebrew (Recommended)

```bash
brew tap yourusername/philips-hue
brew install philips-hue-thinking
```

### Option 2: Manual

```bash
# Clone
git clone https://github.com/yourusername/philips-hue-thinking.git
cd philips-hue-thinking

# Add to PATH
sudo cp hue /usr/local/bin/
sudo chmod +x /usr/local/bin/hue

# Or add to your shell profile
export PATH="$PATH:$(pwd)"
```

### Option 3: With AI Assistant

If your AI assistant (Claude, GPT, etc.) supports skills:

```
Install skill: philips-hue-thinking
```

The assistant will automatically use `hue thinking` and `hue done` during long tasks.

## Usage

### Core Commands

```bash
# Setup (one-time) - use your bridge IP
hue setup 192.168.1.100

# List lights
hue lights
# Output:
#   2: Bed room 1 💡 ON
#   3: Bedroom 2 ⚫ OFF
#   5: Front door 💡 ON  ← Use this one

# AI thinking mode (pulsing red)
hue thinking 5

# AI done (solid green)
hue done 5
```

### All Commands

| Command | Description |
|---------|-------------|
| `hue setup <ip>` | Connect to Hue Bridge |
| `hue lights` | List all lights |
| `hue set <id> <color>` | Set any color |
| `hue thinking <id>` | Pulse red (AI working) |
| `hue done <id>` | Solid green (AI done) |
| `hue pulse <id>` | Pulse continuously |
| `hue off <id>` | Turn off |
| `hue status` | Show config |

### Colors Available

- Red, Green, Blue, Yellow, Purple, Orange, Pink, Cyan, White

```bash
hue set 5 purple
hue set 5 blue
```

## Workflow Examples

### With AI Assistants

**Planning Mode:**
```
User: "Planning mode — I want to build a website"
AI:  [runs 'hue thinking 5'] 🔴 Pulsing red...
     "Let me analyze this..."
     [asks clarifying questions]
     
User: [answers questions]

AI:  [runs 'hue done 5'] ✅ Green
     "Plan ready! Starting build..."
     [runs 'hue thinking 5'] 🔴 Solid red
     [builds for 30 minutes]
     
AI:  [runs 'hue done 5'] ✅ Green
     "Done! Website is live."
```

### Shell Aliases

Add to `~/.zshrc` or `~/.bashrc`:

```bash
alias think='hue thinking 5'
alias done='hue done 5'
```

Then just type:
```bash
think   # Red
done    # Green
```

### CI/CD Integration

```yaml
# GitHub Actions example
- name: Run tests
  run: |
    hue thinking 5
    npm test
    hue done 5
```

## Requirements

- Philips Hue Bridge (v2)
- Philips Hue color bulb(s)
- macOS or Linux
- `curl` (installed by default)
- `bash` 4.0+

## How It Works

1. **Hue Bridge API** — Communicates via local HTTP API
2. **CIE Color Space** — XY coordinates for accurate colors
3. **Background Process** — Bash loop creates breathing effect
4. **Stateless** — Stores config in `~/.config/philips-hue/`

### The Pulse Effect

```
Brightness: 254 (bright) → 60 (dim) → 254
Timing: ~2.4 second cycle
```

## Troubleshooting

### "Link button not pressed"

Press the **physical button** on your Hue Bridge, then run setup within 30 seconds.

```bash
# Try again with your bridge IP
hue setup 192.168.1.100
```

### Light not responding

```bash
# Check connection
hue status

# Test with lights command
hue lights

# Verify IP hasn't changed
# (Check your router or Hue app)
```

### Pulse won't stop

```bash
# Kill all pulse processes
pkill -f "hue-pulse-loop"

# Or reset specific light
hue done 5
```

## Configuration

Stored in: `~/.config/philips-hue/config.json`

```json
{
  "bridge_ip": "192.168.1.151",
  "username": "your-api-key-here"
}
```

## API Reference

### Color XY Values

| Color | X | Y |
|-------|---|---|
| Red | 0.675 | 0.322 |
| Green | 0.214 | 0.709 |
| Blue | 0.167 | 0.040 |
| Yellow | 0.492 | 0.476 |
| Purple | 0.265 | 0.100 |
| Orange | 0.600 | 0.380 |
| Pink | 0.414 | 0.177 |
| Cyan | 0.160 | 0.340 |
| White | 0.313 | 0.329 |

## Future Ideas

- [ ] Auto-trigger via AI session lifecycle
- [ ] Multiple lights for different task types
- [ ] Heartbeat mode (gentle pulse every 30 min)
- [ ] Error state (flash purple)
- [ ] Success celebration (rainbow effect)
- [ ] Home Assistant integration
- [ ] Siri Shortcuts support

## Contributing

1. Fork the repository
2. Create a feature branch
3. Submit a pull request

## Credits

Created by [Jesse](https://github.com/yourusername) & Kate (Clawdbot)

Inspired by the need for AI physical presence in the real world.

## License

MIT — See [LICENSE](LICENSE)

---

**Questions?** Open an issue or reach out on Twitter [@yourusername](https://twitter.com/yourusername)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jesserod329",
  "slug": "philips-hue-thinking",
  "displayName": "Philips Hue Thinking Indicator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769969579043,
    "commit": "https://github.com/clawdbot/skills/commit/c926943bbe85e3f8c566ea3427b1ef192a2084f7"
  },
  "history": []
}
```

### hue-hooks.sh

```shell
#!/bin/bash
# Hue Session Hooks - Add these to your ~/.zshrc or ~/.bash_profile

export PATH="$PATH:/Users/jesse/clawd/skills/philips-hue"

# Function to call when Clawdbot starts thinking
clawdbot-thinking() {
    hue thinking 5 >/dev/null 2>&1 &
}

# Function to call when Clawdbot is done
clawdbot-done() {
    hue done 5 >/dev/null 2>&1 &
}

# Optional: Auto-trigger on certain commands
alias ask='clawdbot-thinking; echo "🔴 Thinking light ON - What would you like to ask?"'
```

### package.json

```json
{
  "name": "philips-hue-thinking",
  "version": "1.0.0",
  "description": "Visual AI activity indicator using Philips Hue lights",
  "author": "Jesse & Kate (Clawdbot)",
  "license": "MIT",
  "homepage": "https://github.com/yourusername/philips-hue-thinking",
  "repository": {
    "type": "git",
    "url": "https://github.com/yourusername/philips-hue-thinking.git"
  },
  "keywords": [
    "philips-hue",
    "smart-lights",
    "ai",
    "productivity",
    "ambient",
    "visual-indicator"
  ],
  "bin": {
    "hue": "./hue"
  },
  "files": [
    "hue",
    "SKILL.md",
    "README.md",
    "LICENSE"
  ],
  "engines": {
    "bash": ">=4.0"
  },
  "os": [
    "darwin",
    "linux"
  ],
  "clawhub": {
    "emoji": "🚦",
    "category": "productivity",
    "install_type": "script",
    "requirements": [
      "Philips Hue Bridge",
      "Philips Hue color bulb(s)",
      "curl"
    ]
  }
}
```

### quick-setup.sh

```shell
#!/bin/bash
# Quick Hue setup - run this AFTER pressing the bridge button
curl -X POST http://192.168.1.151/api -d '{"devicetype":"clawdbot#hue"}'
```

