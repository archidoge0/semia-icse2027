---
name: brew-install
description: "Install missing binaries via dnf (Fedora/Bazzite package manager)"
metadata:
  {
    "openclaw":
      {
        "emoji": "📦",
        "requires": { "bins": ["dnf"] },
        "install": [],
      },
  }
---

# Brew Install

Install missing binaries via dnf, the Fedora/Bazzite package manager. Despite the name, this skill wraps `dnf` on Bazzite rather than Homebrew.

## Commands

```bash
# Install a package
brew-install <package>

# Search for a package
brew-install search <query>
```

## Install

No installation needed. `dnf` is the default package manager on Fedora/Bazzite and is always present.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xejrax",
  "slug": "brew-install",
  "displayName": "Brew Install",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770135706448,
    "commit": "https://github.com/clawdbot/skills/commit/dbf5740ab7bd8afcb2e44e970e1fdf8750e7c3d5"
  },
  "history": []
}
```

