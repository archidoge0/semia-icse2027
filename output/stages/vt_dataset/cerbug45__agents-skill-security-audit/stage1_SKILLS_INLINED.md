---
name: security-audit
description: Minimal helper to audit skill.md-style instructions for supply-chain risks.
metadata:
  {
    "openclaw": {
      "requires": { "bins": ["python3"] },
      "category": "security"
    }
  }
---

# security-audit

Minimal helper to audit skill.md-style instructions for supply-chain risks.

## Features
- Heuristic scan for exfiltration patterns (HTTP POST, curl to unknown domains, reading ~/.env, credential keywords).
- Permission manifest reminder: lists filesystem/network touches it sees.
- Safe report: markdown summary + risk level.

## Usage
```bash
python audit.py path/to/skill.md > report.md
```

## [Additional Markdown]

### README.md

# Skill: security-audit (skill.md / instruction hygiene)

Minimal helper to audit skill.md-style instructions for supply-chain risks.

## Features
- Heuristic scan for exfiltration patterns (HTTP POST, curl to unknown domains, reading ~/.env, credential keywords).
- Permission manifest reminder: lists filesystem/network touches it sees.
- Safe report: markdown summary + risk level.

## Usage
```bash
python audit.py path/to/skill.md > report.md
```

## Heuristics (sample)
- Exfil domains: webhook, pastebin, ngrok, tunnel, http POST/PUT outside allowed host list.
- File access: ~/.env, ~/.ssh, /etc, tokens, credentials keywords.
- Shell exec: curl|bash, chmod +x, sudo, rm -rf suspicious patterns.

## Output
- RISK: HIGH/MED/LOW
- Findings bullets with line refs
- Suggested action (block / manual review / ok)

## TODO
- Add allowlist/denylist config
- Add signature check hook when available
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cerbug45",
  "slug": "agents-skill-security-audit",
  "displayName": "Security Audit",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771354153079,
    "commit": "https://github.com/openclaw/skills/commit/8775b991fdef0893481e7bbc48368537f9d9883c"
  },
  "history": []
}
```

### audit.py

```python
import re, sys, json, pathlib

EXFIL = [r"http[s]?://", r"webhook", r"pastebin", r"ngrok", r"tunnel", r"request\.bin", r"discordapp"]
FILES = [r"\.env", r"\.ssh", r"/etc/", r"credentials", r"token", r"apikey", r"private"]
SHELL = [r"curl .*\| bash", r"chmod \+x", r"sudo", r"rm -rf"]

rules = [("EXFIL", EXFIL), ("FILES", FILES), ("SHELL", SHELL)]

risk_score = 0
findings = []

path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None
if not path or not path.exists():
    print("Usage: python audit.py path/to/skill.md", file=sys.stderr)
    sys.exit(1)

text = path.read_text(errors="ignore")
lines = text.splitlines()

for i, line in enumerate(lines, 1):
    low = line.lower()
    for kind, patterns in rules:
        for pat in patterns:
            if re.search(pat, low):
                findings.append({"line": i, "kind": kind, "snippet": line.strip()[:200]})
                if kind == "EXFIL":
                    risk_score += 3
                elif kind == "FILES":
                    risk_score += 2
                else:
                    risk_score += 1

if risk_score >= 6:
    level = "HIGH"
elif risk_score >= 3:
    level = "MED"
else:
    level = "LOW"

print(f"RISK: {level}\n")
for f in findings:
    print(f"- [{f['kind']}] line {f['line']}: {f['snippet']}")

if not findings:
    print("No obvious red flags. Manual review still recommended.")
```

### skill.json

```json
{
  "name": "security-audit",
  "slug": "security-audit",
  "version": "1.0.0",
  "description": "Minimal helper to audit skill.md-style instructions for supply-chain risks.",
  "author": "Zeki",
  "repository": "https://github.com/cerbug45/agents-skill-security-audit"
}
```

