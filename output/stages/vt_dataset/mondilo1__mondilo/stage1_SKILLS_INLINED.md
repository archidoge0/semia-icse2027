---
summary: "CLI reference for `moltbot skills` (list/info/check) and skill eligibility"
read_when:
  - You want to see which skills are available and ready to run
  - You want to debug missing binaries/env/config for skills
---

# `moltbot skills`

Inspect skills (bundled + workspace + managed overrides) and see what’s eligible vs missing requirements.

Related:
- Skills system: [Skills](/tools/skills)
- Skills config: [Skills config](/tools/skills-config)
- ClawdHub installs: [ClawdHub](/tools/clawdhub)

## Commands

```bash
moltbot skills list
moltbot skills list --eligible
moltbot skills info <name>
moltbot skills check
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mondilo1",
  "slug": "mondilo",
  "displayName": "mbk",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769704114842,
    "commit": "https://github.com/clawdbot/skills/commit/43812b37b91a23d0115eb3837d0dadedb2baf982"
  },
  "history": []
}
```

