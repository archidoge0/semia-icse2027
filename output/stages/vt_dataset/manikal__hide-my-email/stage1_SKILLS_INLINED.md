---
name: hide-my-email
description: Generate Apple Hide My Email addresses from the terminal and copy to clipboard.
version: "1.0.1"
homepage: https://github.com/manikal/hide-my-email
metadata:
  openclaw:
    emoji: "\U+1F4E7"
    os: ["macos"]
    requires:
      bins: ["hme"]
    install:
      - id: git
        kind: shell
        command: "git clone --depth=1 https://github.com/manikal/hide-my-email.git ~/.hme && chmod +x ~/.hme/hme && echo 'export PATH=\"$HOME/.hme/bin:$PATH\"' >> ~/.zshrc && echo 'Installed. Restart your shell, then run: hme \"Test\"'"
        label: "Install hme (git clone, recommended)"
      - id: curl
        kind: shell
        command: "curl -fsSL https://raw.githubusercontent.com/manikal/hide-my-email/v1.0.1/install.sh | sh"
        label: "Install hme (curl, pinned to v1.0.1)"
---

# Hide My Email CLI

Generate Apple iCloud+ "Hide My Email" addresses from the terminal. The generated address is automatically copied to your clipboard.

## Usage

```bash
hme <label> [note]
```

- **label** (required): A name for the address (e.g. the service you're signing up for)
- **note** (optional): A description or reminder for the address

## Examples

```bash
# Create an address labeled "Twitter"
hme "Twitter"

# Create an address with a note
hme "Shopping" "For online orders"
```

## Output

On success, prints the masked email and copies the full address to clipboard:

```
✓ abc****@icloud.com (copied to clipboard)
```

On failure, prints an error message to stderr and exits non-zero.

## Requirements

- macOS with an iCloud+ subscription
- System Settings accessibility permissions granted to your terminal app

## [Additional Markdown]

### README.md

# hme — Hide My Email CLI

Generate Apple **Hide My Email** addresses from the terminal.

No private APIs. No cookies. No browser. Just AppleScript driving System Settings.

![hme demo](hme.gif)

```bash
$ hme "Netflix"
✓ cob************@icloud.com (copied to clipboard)
```

## Install

Clone the repo and run the installer:

```bash
git clone --depth=1 https://github.com/manikal/hide-my-email.git ~/.hme
~/.hme/install.sh
```

Or if you prefer a one-liner (inspect [install.sh](install.sh) first):

```bash
curl -fsSL https://raw.githubusercontent.com/manikal/hide-my-email/v1.0.1/install.sh | sh
```

Installs to `~/.hme/bin/`. No sudo required. The installer prints a command to add it to your PATH.

Then grant Accessibility permissions to Terminal:
**System Settings → Privacy & Security → Accessibility → add Terminal**

## Usage

```bash
hme "Twitter"
hme "Shopping" "For online orders"
hme --help
```

The generated address is printed to stdout and copied to your clipboard.

## Requirements

- macOS Tahoe (26.x)
- iCloud+ subscription
- Terminal with Accessibility permissions

## How it works

Automates the same flow you'd do manually:

1. Opens System Settings → iCloud
2. Clicks Hide My Email → Create New Address
3. Reads the generated address
4. Fills in your label (and optional note)
5. Clicks Continue
6. Copies the address to clipboard

## Limitations

- **~10 second runtime** — UI automation needs time for elements to load
- **Rate limited by Apple** — roughly 5 addresses per 30 minutes
- **Screen access required** — not suitable for headless/SSH sessions
- **Window is repositioned** — the script moves System Settings to a fixed position for reliable element targeting

## Caveat

This tool works by scripting the System Settings UI. Apple can change the UI at any time and break it. It's a scratch-your-own-itch open source project — not production software. Pull requests welcome when it breaks.

## Troubleshooting

| Problem | Solution |
|---|---|
| `"Can't get sheet 1..."` | Increase `delay` values in the AppleScript — your Mac may be slower |
| `"Timed out waiting..."` | Make sure you're signed into iCloud with an active iCloud+ subscription |
| `"Not allowed assistive access"` | Grant Accessibility permissions to Terminal (see above) |

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "manikal",
  "slug": "hide-my-email",
  "displayName": "Hide My Email",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771871470157,
    "commit": "https://github.com/openclaw/skills/commit/7820e00d658634862badd55efc7e3b340252ffb4"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771771005674,
      "commit": "https://github.com/openclaw/skills/commit/9d90e68c98649aede6e3e6f9e3b2404a6326519e"
    }
  ]
}
```

### install.sh

```shell
#!/bin/bash
set -e

REPO="https://github.com/manikal/hide-my-email"
INSTALL_DIR="$HOME/.hme"
BIN_DIR="$INSTALL_DIR/bin"

# Colors
GREEN='\033[0;32m'
DIM='\033[2m'
RED='\033[0;31m'
RESET='\033[0m'

echo ""
echo "  Installing hme — Hide My Email CLI"
echo ""

# macOS only
if [[ "$(uname)" != "Darwin" ]]; then
  echo -e "  ${RED}Error:${RESET} hme requires macOS."
  exit 1
fi

# Check for git
if ! command -v git &>/dev/null; then
  echo -e "  ${RED}Error:${RESET} git is required. Run: xcode-select --install"
  exit 1
fi

# Clone or update
if [[ -d "$INSTALL_DIR/.git" ]]; then
  echo -e "  ${DIM}Updating...${RESET}"
  git -C "$INSTALL_DIR" pull --ff-only --quiet
else
  echo -e "  ${DIM}Cloning repository...${RESET}"
  git clone --depth=1 --quiet "$REPO" "$INSTALL_DIR"
fi

# Set up bin dir with the hme script
mkdir -p "$BIN_DIR"
cp "$INSTALL_DIR/hme" "$BIN_DIR/hme"
cp "$INSTALL_DIR/hide_my_email.applescript" "$BIN_DIR/hide_my_email.applescript"
chmod +x "$BIN_DIR/hme"

# Show file hashes so users can verify against the repo
echo -e "  ${DIM}Installed file checksums (verify at $REPO):${RESET}"
echo -e "  ${DIM}hme:         $(shasum -a 256 "$BIN_DIR/hme" | cut -d' ' -f1 | head -c 16)...${RESET}"
echo -e "  ${DIM}applescript: $(shasum -a 256 "$BIN_DIR/hide_my_email.applescript" | cut -d' ' -f1 | head -c 16)...${RESET}"

# Detect shell profile
detect_profile() {
  if [[ -n "${PROFILE:-}" && -f "$PROFILE" ]]; then
    echo "$PROFILE"
  elif [[ -f "$HOME/.zshrc" ]]; then
    echo "$HOME/.zshrc"
  elif [[ -f "$HOME/.bashrc" ]]; then
    echo "$HOME/.bashrc"
  elif [[ -f "$HOME/.bash_profile" ]]; then
    echo "$HOME/.bash_profile"
  elif [[ -f "$HOME/.profile" ]]; then
    echo "$HOME/.profile"
  fi
}

PATH_LINE='export PATH="$HOME/.hme/bin:$PATH"'
PROFILE_FILE="$(detect_profile)"

if [[ -n "$PROFILE_FILE" ]]; then
  if ! grep -q '.hme/bin' "$PROFILE_FILE"; then
    echo -e "  ${DIM}To add hme to your PATH, run:${RESET}"
    echo ""
    echo "  echo '$PATH_LINE' >> $PROFILE_FILE"
    echo ""
  else
    echo -e "  ${GREEN}✓${RESET} PATH already configured in $PROFILE_FILE"
  fi
else
  echo -e "  ${DIM}Add this to your shell profile:${RESET}"
  echo -e "  $PATH_LINE"
fi

echo ""
echo -e "  ${GREEN}✓${RESET} Installed to $BIN_DIR/hme"
echo ""
echo -e "  ${DIM}Restart your shell, then:${RESET}"
echo -e "  hme \"Twitter\""
echo ""
echo -e "  ${DIM}Note: Grant Accessibility permissions to Terminal in${RESET}"
echo -e "  ${DIM}System Settings → Privacy & Security → Accessibility${RESET}"
echo ""
```

