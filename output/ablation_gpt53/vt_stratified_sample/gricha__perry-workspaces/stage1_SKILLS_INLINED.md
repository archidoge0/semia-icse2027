---
name: perry-workspaces
description: Create and manage isolated Docker workspaces on your tailnet with Claude Code and OpenCode pre-installed. Use when working with Perry workspaces, connecting to coding agents, or managing remote development environments.
---

# Perry Workspaces

Isolated Docker workspaces on your tailnet with coding agents pre-installed.

## Commands
```bash
perry start <name> --clone git@github.com:user/repo.git  # Create
perry ls                                                  # List
perry stop <name>                                         # Stop
perry remove <name>                                       # Delete
perry shell <name>                                        # Interactive shell
```

## SSH Access
```bash
ssh workspace@<name>        # User is always 'workspace'
ssh workspace@<IP>          # Use IP if MagicDNS fails
```

## Coding Agents
- **OpenCode**: `http://<workspace>:4096` (web UI) or attach via CLI
- **Claude Code**: Run inside workspace shell (`perry shell` then `claude`)

## Project Location
Projects clone to `~/<name>`, not `/workspace`:
```bash
cd ~/my-project  # Correct
```

## Troubleshooting
- **Can't reach**: Check `tailscale status`, use IP instead of hostname
- **SSH fails**: User must be `workspace`, not your local user
- **Slow start**: Check web UI for progress

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gricha",
  "slug": "perry-workspaces",
  "displayName": "Perry Workspaces",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1769215499748,
    "commit": "https://github.com/clawdbot/skills/commit/e1b2803ed483dc62c99d448d6156d3193b1b9a56"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1769107545646,
      "commit": "https://github.com/clawdbot/skills/commit/11825e705f323e94a1f4afb052a6d5dcbdfd8733"
    }
  ]
}
```

