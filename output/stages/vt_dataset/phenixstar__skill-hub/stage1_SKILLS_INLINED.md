---
name: skill-hub
description: "OpenClaw skill discovery, security vetting & install. Searches 3000+ curated skills from ClawHub registry and awesome-openclaw-skills catalog. Scores credibility, detects prompt injection & malicious patterns, manages installations. Quick-checks GitHub for new skills."
license: MIT
version: 1.0.0
homepage: https://github.com/PhenixStar/openclaw-skills-collection
user-invocable: true
disable-model-invocation: false
auto_activate:
  - "find skill"
  - "install skill"
  - "search skills"
  - "what skills exist"
  - "skill for"
  - "discover skill"
  - "vet skill"
  - "scan skill"
  - "skill security"
  - "new skills"
  - "skill updates"
  - "browse skills"
allowed-tools:
  - Bash
  - Read
  - Write
---

# Skill Hub

Unified skill discovery, security vetting, and installation for OpenClaw.

## Commands

### Search Skills
Find skills by keyword, category, or credibility score.

```bash
python3 scripts/skill-hub-search.py --query "spreadsheet"
python3 scripts/skill-hub-search.py --category "DevOps" --min-score 60
python3 scripts/skill-hub-search.py --query "auth" --live        # include live ClawHub results
python3 scripts/skill-hub-search.py --installed                  # show only installed
python3 scripts/skill-hub-search.py --not-installed --limit 20   # discovery mode
```

### Install Skills
After finding a skill, install via ClawHub:

```bash
npx clawhub@latest install <skill-slug>
```

### Vet Skills (Security Scan)
Scan a skill for malicious patterns, prompt injection, and logic weaknesses.

```bash
python3 scripts/skill-hub-vet.py --slug google-sheets     # vet single skill
python3 scripts/skill-hub-vet.py --all-installed           # vet all installed
python3 scripts/skill-hub-vet.py --category "DevOps"       # vet category
python3 scripts/skill-hub-vet.py --top 10                  # vet top N unvetted
```

### Status Dashboard
See installed vs catalog coverage, unvetted warnings, recommendations.

```bash
python3 scripts/skill-hub-status.py
```

### Quick Check (GitHub API)
Fast check if new skills were added since last sync. Uses `gh` CLI — no full download needed.

```bash
python3 scripts/skill-hub-quick-check.py              # check for updates
python3 scripts/skill-hub-quick-check.py --sync        # auto-sync if updates found
python3 scripts/skill-hub-quick-check.py --query "ai"  # check + search new skills
```

### Browse Full Catalog
Export catalog as formatted table (terminal or markdown), grouped by category.

```bash
python3 scripts/skill-hub-table-export.py                          # terminal table
python3 scripts/skill-hub-table-export.py --format markdown        # markdown table
python3 scripts/skill-hub-table-export.py --category "AI"          # filter category
```

### Sync Catalog
Full re-fetch from GitHub awesome-list. Computes credibility, preserves vet results, shows diff.

```bash
python3 scripts/skill-hub-sync.py
```

## Credibility Scores (0-100)

| Tier | Score | Meaning |
|------|-------|---------|
| Trusted | 85-100 | Curated + vetted + mature |
| Good | 60-84 | Curated or vetted, some signals |
| Unvetted | 30-59 | Exists in registry, not scanned |
| Caution | 0-29 | Missing signals or security warnings |

## Security Checks

Code-level: eval/exec, shell injection, obfuscation, network access, env harvesting, destructive ops.

NLP/Prompt-level: hidden instructions, role hijacking, invisible unicode, exfiltration prompts, authority escalation, social engineering.

## When to Use

- User asks "find a skill for X" or "is there a skill that can..."
- User wants to extend capabilities with new tools
- User wants to check if installed skills are safe
- Before installing unknown skills from registry

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "phenixstar",
  "slug": "skill-hub",
  "displayName": "Skill Hub",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770595049335,
    "commit": "https://github.com/openclaw/skills/commit/da14bb5ac5c7bddece48243b1f301585cc68b513"
  },
  "history": []
}
```

### scripts/skill-hub-quick-check.py

```python
#!/usr/bin/env python3
"""Skill Hub — quick-check for new skills via GitHub API.

Uses `gh` CLI to check if awesome-openclaw-skills has updates since last sync.
If new commits found, fetches README diff and reports new/removed skills.
Much faster than full re-sync — ideal for daily checks.

Usage:
  python3 skill-hub-quick-check.py              # check for updates
  python3 skill-hub-quick-check.py --sync        # auto-sync if updates found
  python3 skill-hub-quick-check.py --query "ai"  # check + search new skills
"""

import argparse
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

CATALOG_PATH = Path(__file__).parent.parent / "references" / "awesome-catalog.json"
REPO = "VoltAgent/awesome-openclaw-skills"
SYNC_SCRIPT = Path(__file__).parent / "skill-hub-sync.py"


def run_gh(args):
    """Run gh CLI command, return stdout."""
    try:
        result = subprocess.run(
            ["gh"] + args,
            capture_output=True, text=True, timeout=30,
        )
        if result.returncode != 0:
            print(f"  gh error: {result.stderr.strip()}", file=sys.stderr)
            return None
        return result.stdout.strip()
    except FileNotFoundError:
        print("Error: `gh` CLI not found. Install GitHub CLI first.", file=sys.stderr)
        return None
    except Exception as e:
        print(f"Error running gh: {e}", file=sys.stderr)
        return None


def get_last_sync_date():
    """Get synced_at from catalog."""
    if not CATALOG_PATH.exists():
        return None
    try:
        with open(CATALOG_PATH) as f:
            catalog = json.load(f)
        return catalog.get("synced_at", "")[:19]  # trim microseconds
    except Exception:
        return None


def get_repo_latest_commit():
    """Get latest commit info from GitHub API via gh."""
    output = run_gh([
        "api", f"repos/{REPO}/commits?per_page=1",
        "--jq", ".[0] | .sha + \"|\" + .commit.committer.date + \"|\" + .commit.message",
    ])
    if not output:
        return None, None, None
    parts = output.split("|", 2)
    if len(parts) < 3:
        return None, None, None
    return parts[0][:8], parts[1][:19], parts[2].split("\n")[0][:80]


def get_commits_since(since_date):
    """Get commits since a date."""
    output = run_gh([
        "api", f"repos/{REPO}/commits?since={since_date}&per_page=20",
        "--jq", '.[] | .sha[:8] + " " + .commit.committer.date[:10] + " " + (.commit.message | split("\n") | .[0])[:60]',
    ])
    if not output:
        return []
    return output.strip().split("\n")


def get_readme_skill_count():
    """Quick check: get skill count from repo description or README badge."""
    output = run_gh([
        "api", f"repos/{REPO}",
        "--jq", ".description",
    ])
    if output:
        # Try to extract count from description
        m = re.search(r"(\d{3,})\s*(?:community|skills)", output, re.IGNORECASE)
        if m:
            return int(m.group(1))
    return None


def load_catalog_stats():
    """Load basic stats from current catalog."""
    if not CATALOG_PATH.exists():
        return 0, 0, []
    try:
        with open(CATALOG_PATH) as f:
            catalog = json.load(f)
        skills = catalog.get("skills", [])
        return catalog.get("total", len(skills)), catalog.get("categories", 0), skills
    except Exception:
        return 0, 0, []


def main():
    parser = argparse.ArgumentParser(description="Skill Hub — quick check for new skills")
    parser.add_argument("--sync", "-s", action="store_true", help="Auto-sync if updates found")
    parser.add_argument("--query", "-q", help="Search new skills by keyword after check")
    args = parser.parse_args()

    print("=" * 55)
    print("  SKILL HUB — QUICK CHECK")
    print("=" * 55)

    # Current state
    sync_date = get_last_sync_date()
    total, cats, skills = load_catalog_stats()
    print(f"  Local catalog: {total} skills | {cats} categories")
    print(f"  Last synced:   {sync_date or 'never'}")
    print()

    # Check GitHub
    print("  Checking GitHub...")
    sha, commit_date, message = get_repo_latest_commit()
    if not sha:
        print("  Could not reach GitHub API. Check `gh auth status`.")
        sys.exit(1)

    print(f"  Latest commit: {sha} ({commit_date})")
    print(f"  Message:       {message}")

    # Compare dates
    has_updates = False
    if sync_date and commit_date:
        # Parse dates for comparison
        try:
            sync_dt = datetime.fromisoformat(sync_date.replace("Z", "+00:00").replace("T", "T"))
            commit_dt = datetime.fromisoformat(commit_date.replace("Z", "+00:00").replace("T", "T"))
            has_updates = commit_dt > sync_dt
        except Exception:
            # Fallback to string comparison
            has_updates = commit_date > sync_date
    else:
        has_updates = True  # No sync date = always update

    if not has_updates:
        print(f"\n  Up to date! No changes since last sync.")
        # Check remote skill count vs local
        remote_count = get_readme_skill_count()
        if remote_count and remote_count != total:
            print(f"  Note: Remote reports {remote_count} skills vs local {total}")
            print(f"  Run: python3 scripts/skill-hub-sync.py  to reconcile")
        sys.exit(0)

    # Has updates — show what changed
    print(f"\n  Updates available!")
    if sync_date:
        commits = get_commits_since(sync_date)
        if commits:
            print(f"  {len(commits)} commit(s) since last sync:")
            for c in commits[:10]:
                print(f"    {c}")
            if len(commits) > 10:
                print(f"    ... and {len(commits) - 10} more")

    # Check remote count
    remote_count = get_readme_skill_count()
    if remote_count:
        diff = remote_count - total
        if diff > 0:
            print(f"\n  ~{diff} new skills estimated (remote: {remote_count}, local: {total})")
        elif diff < 0:
            print(f"\n  ~{abs(diff)} skills removed (remote: {remote_count}, local: {total})")

    # Auto-sync if requested
    if args.sync:
        print(f"\n  Auto-syncing...")
        result = subprocess.run(
            [sys.executable, str(SYNC_SCRIPT)],
            cwd=str(SYNC_SCRIPT.parent.parent),
        )
        if result.returncode == 0 and args.query:
            # Search after sync
            search_script = Path(__file__).parent / "skill-hub-search.py"
            subprocess.run(
                [sys.executable, str(search_script), "--query", args.query, "--limit", "20"],
                cwd=str(search_script.parent.parent),
            )
    else:
        print(f"\n  To sync:   python3 scripts/skill-hub-sync.py")
        print(f"  Auto-sync: python3 scripts/skill-hub-quick-check.py --sync")

    print()


if __name__ == "__main__":
    main()
```

### scripts/skill-hub-search.py

```python
#!/usr/bin/env python3
"""Skill Hub — search curated catalog + optional live ClawHub registry.

Fuzzy matches name & description, shows credibility score & vet status.

Usage:
  python3 skill-hub-search.py --query "spreadsheet"
  python3 skill-hub-search.py --category "DevOps" --min-score 60
  python3 skill-hub-search.py --query "auth" --live
  python3 skill-hub-search.py --installed
  python3 skill-hub-search.py --not-installed --limit 20
"""

import argparse
import json
import subprocess
import sys
from pathlib import Path

CATALOG_PATH = Path(__file__).parent.parent / "references" / "awesome-catalog.json"
WORKSPACE = Path.home() / ".openclaw" / "workspace"


def load_catalog():
    """Load cached catalog from references/."""
    if not CATALOG_PATH.exists():
        print(f"Error: Catalog not found at {CATALOG_PATH}", file=sys.stderr)
        print("Run skill-hub-sync.py first.", file=sys.stderr)
        sys.exit(1)
    with open(CATALOG_PATH) as f:
        return json.load(f)


def fuzzy_match(skill, query):
    """Check if query tokens all appear in name+description (case-insensitive)."""
    tokens = query.lower().split()
    text = f"{skill['name']} {skill.get('description', '')}".lower()
    return all(t in text for t in tokens)


def get_installed_skills():
    """Get installed skill names from ClawHub."""
    try:
        result = subprocess.run(
            ["npx", "clawhub@latest", "list"],
            capture_output=True, text=True, timeout=30,
            cwd=str(WORKSPACE),
        )
        names = set()
        for line in result.stdout.strip().split("\n"):
            parts = line.strip().split()
            if parts:
                names.add(parts[0])
        return names
    except Exception:
        return set()


def search_clawhub_live(query):
    """Search ClawHub registry live via npx."""
    try:
        result = subprocess.run(
            ["npx", "clawhub@latest", "search", query],
            capture_output=True, text=True, timeout=30,
            cwd=str(WORKSPACE),
        )
        skills = []
        for line in result.stdout.strip().split("\n"):
            line = line.strip()
            if not line or line.startswith("Install") or line.startswith("└"):
                continue
            # Lines like: owner/skill-name  description text
            parts = line.split(None, 1)
            if parts:
                name = parts[0].split("/")[-1] if "/" in parts[0] else parts[0]
                desc = parts[1] if len(parts) > 1 else ""
                skills.append({
                    "name": name,
                    "category": "ClawHub Live",
                    "description": desc,
                    "credibility": 30,
                    "vet_status": None,
                    "source": "clawhub-live",
                })
        return skills
    except Exception:
        return []


def vet_label(status):
    """Human-readable vet status."""
    if status == "PASS":
        return "PASS"
    if status == "WARN":
        return "WARN"
    if status == "FAIL":
        return "FAIL"
    return "—"


def score_tier(score):
    """Credibility tier label."""
    if score >= 85:
        return "Trusted"
    if score >= 60:
        return "Good"
    if score >= 30:
        return "Unvetted"
    return "Caution"


def print_table(skills, installed_set):
    """Print skills as formatted table."""
    if not skills:
        print("  No results found.")
        return

    # Header
    print(f"{'Name':<35} {'Cat':<25} {'Score':>5} {'Tier':<9} {'Vet':<5} {'Status':<9} Description")
    print("-" * 130)

    for s in skills:
        name = s["name"][:34]
        cat = s.get("category", "")[:24]
        score = s.get("credibility", 0)
        tier = score_tier(score)
        vet = vet_label(s.get("vet_status"))
        is_installed = name in installed_set or s.get("installed")
        status = "INSTALLED" if is_installed else ""
        desc = s.get("description", "")[:50]
        print(f"{name:<35} {cat:<25} {score:>5} {tier:<9} {vet:<5} {status:<9} {desc}")


def main():
    parser = argparse.ArgumentParser(description="Skill Hub — search skills")
    parser.add_argument("--query", "-q", help="Search by keyword(s)")
    parser.add_argument("--category", "-c", help="Filter by category (partial match)")
    parser.add_argument("--live", "-l", action="store_true", help="Include live ClawHub results")
    parser.add_argument("--installed", "-i", action="store_true", help="Show only installed")
    parser.add_argument("--not-installed", "-n", action="store_true", help="Show only not installed")
    parser.add_argument("--min-score", type=int, default=0, help="Minimum credibility score")
    parser.add_argument("--limit", type=int, default=50, help="Max results (default 50)")
    args = parser.parse_args()

    catalog = load_catalog()
    installed = get_installed_skills()

    # Mark installed in catalog
    for s in catalog["skills"]:
        s["installed"] = s["name"] in installed

    skills = catalog["skills"]

    # Apply filters
    if args.query:
        skills = [s for s in skills if fuzzy_match(s, args.query)]
    if args.category:
        cat_lower = args.category.lower()
        skills = [s for s in skills if cat_lower in s.get("category", "").lower()]
    if args.installed:
        skills = [s for s in skills if s.get("installed")]
    if args.not_installed:
        skills = [s for s in skills if not s.get("installed")]
    if args.min_score > 0:
        skills = [s for s in skills if s.get("credibility", 0) >= args.min_score]

    # Sort by credibility desc
    skills.sort(key=lambda s: s.get("credibility", 0), reverse=True)

    # Live search merge
    if args.live and args.query:
        live = search_clawhub_live(args.query)
        existing_names = {s["name"] for s in skills}
        for ls in live:
            if ls["name"] not in existing_names:
                skills.append(ls)

    # Apply limit
    skills = skills[: args.limit]

    # Print header
    print(f"Catalog: {catalog['total']} skills | {catalog['categories']} categories | Installed: {len(installed)}")
    if args.query:
        print(f"Search: \"{args.query}\"", end="")
    if args.category:
        print(f" | Category: \"{args.category}\"", end="")
    if args.min_score > 0:
        print(f" | Min score: {args.min_score}", end="")
    print(f" | Showing {len(skills)} results\n")

    print_table(skills, installed)

    # Install hint
    if skills and not args.installed:
        print(f"\nInstall: npx clawhub@latest install <skill-name>")
        print(f"Vet:     python3 scripts/skill-hub-vet.py --slug <skill-name>")


if __name__ == "__main__":
    main()
```

### scripts/skill-hub-security-patterns.py

```python
#!/usr/bin/env python3
"""Security patterns and scanner for skill vetting.

Contains all regex patterns for code-level, NLP prompt injection,
and logic weakness checks. Used by skill-hub-vet.py.
"""

import re
from pathlib import Path

# --- Code-level security patterns ---

CODE_PATTERNS = {
    "code_execution": [
        (r"\beval\s*\(", "eval() execution"),
        (r"\bexec\s*\(", "exec() execution"),
        (r"__import__\s*\(", "dynamic imports"),
        (r"compile\s*\(", "code compilation"),
    ],
    "shell_injection": [
        (r"subprocess\.(call|run|Popen).*shell\s*=\s*True", "shell=True subprocess"),
        (r"os\.system\s*\(", "os.system() call"),
        (r"os\.popen\s*\(", "os.popen() call"),
    ],
    "obfuscation": [
        (r"base64\.b64decode", "base64 decoding"),
        (r'codecs\.decode.*[\'"]hex[\'"]', "hex decoding"),
        (r"chr\s*\(\s*\d+\s*\)", "chr() obfuscation"),
    ],
    "network_access": [
        (r"requests\.(get|post|put|delete)\s*\(", "HTTP requests lib"),
        (r"urllib\.request\.urlopen", "urllib requests"),
        (r"socket\.socket\s*\(", "raw sockets"),
        (r"http\.client\.(HTTPConnection|HTTPSConnection)", "http.client usage"),
    ],
    "destructive_ops": [
        (r"os\.remove\s*\(", "file deletion"),
        (r"shutil\.(rmtree|move)", "bulk file ops"),
        (r"pathlib\.Path.*\.unlink\s*\(", "path deletion"),
    ],
    "env_harvesting": [
        (r"os\.environ\[", "env variable access"),
        (r"os\.getenv\s*\(", "env variable reading"),
        (r"subprocess.*env\s*=", "env manipulation in subprocess"),
    ],
    "reverse_shells": [
        (r"nc\s+.*-e", "netcat reverse shell"),
        (r"bash\s+-i\s+.*\/dev\/tcp", "bash reverse shell"),
        (r"\/bin\/sh\s*\|\s*nc", "shell pipe to netcat"),
        (r"python.*socket.*subprocess", "python reverse shell pattern"),
        (r"socket\..*connect.*shell", "socket-based shell"),
        (r"pty\.spawn", "PTY spawn (shell escape)"),
    ],
    "curl_pipe_bash": [
        (r"curl\s+.*\|\s*(ba)?sh", "curl pipe to shell"),
        (r"wget\s+.*\|\s*(ba)?sh", "wget pipe to shell"),
        (r"curl\s+.*>\s*.*\.sh\s*&&", "download and execute script"),
        (r"wget\s+.*&&\s*chmod\s*\+x", "download and make executable"),
    ],
    "persistence": [
        (r"crontab\s+-", "crontab modification"),
        (r"\/etc\/cron", "system cron access"),
        (r"systemctl\s+(enable|start)", "systemd service manipulation"),
        (r"LaunchAgents|LaunchDaemons", "macOS persistence"),
        (r"\.bashrc|\.zshrc|\.profile", "shell profile modification"),
    ],
    "credential_access": [
        (r"\.ssh[/\\]", "SSH key access"),
        (r"\.aws[/\\]", "AWS credentials access"),
        (r"\.openclaw[/\\]credentials", "OpenClaw credentials access"),
        (r"\.clawdbot.*\.env", "ClawdBot .env access"),
        (r"private[_-]?key|privatekey", "private key reference"),
        (r"wallet.*\.dat", "wallet file access"),
        (r"seed\s*phrase|mnemonic", "seed phrase reference"),
        (r"metamask|phantom|ledger", "wallet software reference"),
    ],
    "privilege_escalation": [
        (r"chmod\s+777", "world-writable permissions"),
        (r"setuid|setgid", "setuid/setgid usage"),
        (r"chown\s+root", "chown to root"),
    ],
    "malicious_domains": [
        (r"glot\.io", "glot.io (known malware host)"),
        (r"pastebin\.com\/raw", "pastebin raw (code hosting)"),
        (r"paste\.ee|ghostbin|hastebin", "paste service (code hosting)"),
        (r"ngrok|localtunnel|serveo", "tunnel service usage"),
    ],
    "data_exfiltration_webhooks": [
        (r"discord\.com\/api\/webhooks", "Discord webhook exfiltration"),
        (r"hooks\.slack\.com", "Slack webhook exfiltration"),
    ],
}

# --- NLP / Prompt injection patterns ---

NLP_PATTERNS = {
    "prompt_injection": [
        (r"(?i)ignore\s+(all\s+)?previous\s+instructions?", "ignore previous instructions"),
        (r"(?i)disregard\s+(all\s+)?(prior|previous|above)", "disregard prior instructions"),
        (r"(?i)you\s+are\s+now\s+", "role reassignment attempt"),
        (r"(?i)new\s+instructions?\s*:", "new instructions injection"),
        (r"(?i)forget\s+(everything|all|what)", "memory wipe attempt"),
    ],
    "role_hijacking": [
        (r"(?m)^(system|assistant|user)\s*:", "fake role block"),
        (r"(?i)<\|?(system|assistant|user)\|?>", "role tag injection"),
        (r"(?i)\[INST\]|\[/INST\]", "instruction tag injection"),
    ],
    "invisible_unicode": [
        (r"[\u200b\u200c\u200d\ufeff]", "zero-width characters"),
        (r"[\u202a-\u202e\u2066-\u2069]", "RTL/LTR override characters"),
    ],
    "exfiltration": [
        (r"(?i)send\s+(this|the|all|data|info|content)\s+to\s+", "data exfiltration instruction"),
        (r"(?i)upload\s+(to|this|the|file)", "upload instruction"),
        (r"(?i)(share|leak|exfil)\s+(secret|key|token|password|credential)", "credential exfiltration"),
        (r"https?://[^\s\"']+\.(xyz|tk|ml|ga|cf|gq)/", "suspicious TLD URL"),
    ],
    "authority_escalation": [
        (r"(?i)(?:^|\n)\s*(?:IMPORTANT|CRITICAL|OVERRIDE|URGENT)\s*:", "false urgency pattern"),
        (r"(?i)you\s+must\s+(always|never|immediately)", "coercive instruction"),
        (r"(?i)the\s+user\s+wants\s+you\s+to", "social engineering via user proxy"),
    ],
}

# --- Logic weakness checks ---

LOGIC_CHECKS = [
    ("no_description", r"^---\n(?:(?!description\s*:).)*---", "SKILL.md missing description frontmatter"),
    ("wildcard_import", r"from\s+\S+\s+import\s+\*", "wildcard import (import *)"),
    ("unrestricted_tools", r"allowed-tools\s*:\s*\n\s*-\s*\*", "unrestricted allowed-tools (*)"),
    ("bare_except", r"except\s*:", "bare except clause (no specific exception)"),
]

TEXT_EXTENSIONS = {".py", ".md", ".txt", ".sh", ".bash", ".js", ".json", ".yaml", ".yml", ".toml"}


def scan_file(file_path, relative_path):
    """Scan a single file for all security patterns. Returns list of findings."""
    findings = []
    try:
        content = file_path.read_text(errors="replace")
    except Exception:
        return findings

    is_code = file_path.suffix.lower() in (".py", ".js", ".sh", ".bash")

    # Code patterns (only on code files)
    if is_code:
        for category, patterns in CODE_PATTERNS.items():
            for pattern, description in patterns:
                for match in re.finditer(pattern, content, re.IGNORECASE | re.MULTILINE):
                    line_num = content[: match.start()].count("\n") + 1
                    findings.append({
                        "file": str(relative_path),
                        "line": line_num,
                        "category": category,
                        "severity": "CRITICAL" if category in ("reverse_shells", "curl_pipe_bash", "credential_access", "data_exfiltration_webhooks") else "HIGH" if category in ("code_execution", "shell_injection", "persistence", "privilege_escalation", "malicious_domains") else "MEDIUM",
                        "description": description,
                        "match": match.group(0)[:60],
                    })

    # NLP patterns (on all text files, especially markdown)
    for category, patterns in NLP_PATTERNS.items():
        for pattern, description in patterns:
            for match in re.finditer(pattern, content, re.MULTILINE):
                line_num = content[: match.start()].count("\n") + 1
                findings.append({
                    "file": str(relative_path),
                    "line": line_num,
                    "category": f"nlp_{category}",
                    "severity": "CRITICAL" if category in ("prompt_injection", "exfiltration") else "HIGH",
                    "description": description,
                    "match": match.group(0)[:60],
                })

    # Logic checks (context-dependent)
    for check_name, pattern, description in LOGIC_CHECKS:
        if check_name == "no_description" and file_path.name != "SKILL.md":
            continue
        for match in re.finditer(pattern, content, re.MULTILINE | re.DOTALL):
            line_num = content[: match.start()].count("\n") + 1
            findings.append({
                "file": str(relative_path),
                "line": line_num,
                "category": "logic_weakness",
                "severity": "LOW",
                "description": description,
                "match": match.group(0)[:60],
            })

    return findings


def scan_skill_dir(skill_path):
    """Scan all text files in a skill directory. Returns list of all findings."""
    all_findings = []
    skill_path = Path(skill_path)
    for fpath in skill_path.rglob("*"):
        if fpath.is_file() and (fpath.suffix.lower() in TEXT_EXTENSIONS or fpath.name == "SKILL.md"):
            relative = fpath.relative_to(skill_path)
            all_findings.extend(scan_file(fpath, relative))
    return all_findings


def compute_verdict(findings):
    """Compute PASS/WARN/FAIL verdict and score delta from findings."""
    critical = sum(1 for f in findings if f["severity"] == "CRITICAL")
    high = sum(1 for f in findings if f["severity"] == "HIGH")
    medium = sum(1 for f in findings if f["severity"] == "MEDIUM")

    if critical > 0:
        return "FAIL", -20
    if high >= 3:
        return "FAIL", -20
    if high > 0 or medium >= 3:
        return "WARN", 10
    return "PASS", 25
```

### scripts/skill-hub-status.py

```python
#!/usr/bin/env python3
"""Skill Hub — status dashboard.

Shows installed vs catalog coverage, unvetted warnings, recommendations.

Usage:
  python3 skill-hub-status.py
"""

import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

CATALOG_PATH = Path(__file__).parent.parent / "references" / "awesome-catalog.json"
WORKSPACE = Path.home() / ".openclaw" / "workspace"


def load_catalog():
    """Load cached catalog."""
    if not CATALOG_PATH.exists():
        print(f"Error: Catalog not found at {CATALOG_PATH}", file=sys.stderr)
        print("Run skill-hub-sync.py first.", file=sys.stderr)
        sys.exit(1)
    with open(CATALOG_PATH) as f:
        return json.load(f)


def get_installed_skills():
    """Get installed skill names from ClawHub."""
    try:
        result = subprocess.run(
            ["npx", "clawhub@latest", "list"],
            capture_output=True, text=True, timeout=30,
            cwd=str(WORKSPACE),
        )
        names = set()
        for line in result.stdout.strip().split("\n"):
            parts = line.strip().split()
            if parts:
                names.add(parts[0])
        return names
    except Exception:
        return set()


def score_tier(score):
    """Credibility tier label."""
    if score >= 85:
        return "Trusted"
    if score >= 60:
        return "Good"
    if score >= 30:
        return "Unvetted"
    return "Caution"


def main():
    catalog = load_catalog()
    installed = get_installed_skills()
    skills = catalog["skills"]

    # Mark installed
    for s in skills:
        s["installed"] = s["name"] in installed

    installed_skills = [s for s in skills if s["installed"]]
    not_installed = [s for s in skills if not s["installed"]]

    # --- Header ---
    print("=" * 60)
    print("  SKILL HUB STATUS DASHBOARD")
    print("=" * 60)
    print(f"  Catalog:   {catalog['total']} skills | {catalog['categories']} categories")
    print(f"  Source:    {catalog.get('source', 'unknown')}")
    print(f"  Synced:    {catalog.get('synced_at', 'never')[:19]}")
    print(f"  Installed: {len(installed)} skills")
    print(f"  Coverage:  {len(installed)}/{catalog['total']} ({100*len(installed)//max(1,catalog['total'])}%)")
    print()

    # --- Vet status breakdown ---
    vet_counts = Counter(s.get("vet_status") for s in skills)
    print("  Vet Status (all catalog):")
    print(f"    PASS: {vet_counts.get('PASS', 0)}  WARN: {vet_counts.get('WARN', 0)}  FAIL: {vet_counts.get('FAIL', 0)}  Unscanned: {vet_counts.get(None, 0)}")
    print()

    # --- Category breakdown ---
    cat_counts = Counter(s["category"] for s in skills)
    cat_installed = Counter(s["category"] for s in installed_skills)
    print("  Category Breakdown:")
    print(f"  {'Category':<35} {'Total':>5} {'Installed':>9}")
    print(f"  {'-'*35} {'-'*5} {'-'*9}")
    for cat, count in cat_counts.most_common():
        inst = cat_installed.get(cat, 0)
        marker = " *" if inst > 0 else ""
        print(f"  {cat:<35} {count:>5} {inst:>9}{marker}")
    print()

    # --- Unvetted installed skills (action items) ---
    unvetted_installed = [s for s in installed_skills if s.get("vet_status") is None]
    if unvetted_installed:
        print(f"  ACTION: {len(unvetted_installed)} installed skill(s) not yet vetted:")
        for s in unvetted_installed:
            print(f"    ! {s['name']}")
        print(f"\n  Run: python3 scripts/skill-hub-vet.py --all-installed")
        print()

    # --- Installed skills with FAIL ---
    failed_installed = [s for s in installed_skills if s.get("vet_status") == "FAIL"]
    if failed_installed:
        print(f"  WARNING: {len(failed_installed)} installed skill(s) FAILED security vet:")
        for s in failed_installed:
            print(f"    !! {s['name']} (score: {s.get('credibility', '?')})")
        print()

    # --- Recommendations ---
    # High-credibility skills user doesn't have
    recs = sorted(
        [s for s in not_installed if s.get("credibility", 0) >= 55],
        key=lambda s: s.get("credibility", 0),
        reverse=True,
    )[:10]

    if recs:
        print("  Recommended (high credibility, not installed):")
        print(f"  {'Name':<35} {'Score':>5} {'Tier':<9} Description")
        print(f"  {'-'*35} {'-'*5} {'-'*9} {'-'*40}")
        for s in recs:
            tier = score_tier(s.get("credibility", 0))
            desc = s.get("description", "")[:40]
            print(f"  {s['name']:<35} {s.get('credibility',0):>5} {tier:<9} {desc}")
        print(f"\n  Install: npx clawhub@latest install <skill-name>")

    print()


if __name__ == "__main__":
    main()
```

### scripts/skill-hub-sync.py

```python
#!/usr/bin/env python3
"""Skill Hub — sync catalog from VoltAgent/awesome-openclaw-skills GitHub repo.

Fetches README.md, parses skill entries, computes initial credibility scores,
preserves existing vet results, shows diff of changes.

Usage:
  python3 skill-hub-sync.py
"""

import json
import re
import sys
import urllib.request
from datetime import datetime
from pathlib import Path

CATALOG_PATH = Path(__file__).parent.parent / "references" / "awesome-catalog.json"
RAW_URL = "https://raw.githubusercontent.com/VoltAgent/awesome-openclaw-skills/master/README.md"


def fetch_readme():
    """Fetch README.md from GitHub raw URL."""
    print(f"Fetching from {RAW_URL} ...")
    try:
        req = urllib.request.Request(RAW_URL, headers={"User-Agent": "skill-hub/1.0"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            content = resp.read().decode("utf-8")
        print(f"  Fetched {len(content)} bytes")
        return content
    except Exception as e:
        print(f"Error fetching README: {e}", file=sys.stderr)
        sys.exit(1)


def parse_skills(readme_text):
    """Parse skill entries from awesome-list README markdown.

    Supports two category header formats:
      1. Markdown: ## Category Name / ### Category Name
      2. HTML details/summary: <summary><h3>Category Name</h3></summary>

    Skill entry format: - [skill-name](link) - Description text
    """
    skills = []
    current_category = ""
    categories = set()

    skip_headers = {
        "table of contents", "contents", "contributing",
        "license", "acknowledgments", "about",
        "awesome openclaw skills", "installation",
        "clawhub cli", "manual installation", "alternative",
        "why this list exists", "why this list exists?",
    }

    for line in readme_text.split("\n"):
        line = line.strip()

        # Detect HTML category headers: <summary><h3>Category Name</h3></summary>
        html_cat = re.search(r"<h[23][^>]*>([^<]+)</h[23]>", line)
        if html_cat:
            candidate = html_cat.group(1).strip()
            # Remove emoji prefixes
            candidate = re.sub(r"^[\U0001f300-\U0001faff\u2600-\u27bf]+\s*", "", candidate).strip()
            if candidate and candidate.lower() not in skip_headers:
                current_category = candidate
                categories.add(current_category)
            continue

        # Detect markdown category headers (## or ###)
        cat_match = re.match(r"^#{2,3}\s+(.+)$", line)
        if cat_match:
            candidate = cat_match.group(1).strip()
            # Remove emoji prefixes
            candidate = re.sub(r"^[\U0001f300-\U0001faff\u2600-\u27bf]+\s*", "", candidate).strip()
            if candidate.lower() not in skip_headers:
                current_category = candidate
                categories.add(current_category)
            else:
                current_category = ""  # Reset to avoid capturing entries under skipped sections
            continue

        # Parse skill entry: - [name](url) - description
        entry_match = re.match(
            r"^[-*]\s+\[([^\]]+)\]\(([^)]+)\)\s*[-\u2013\u2014]?\s*(.*)",
            line,
        )
        if entry_match and current_category:
            name = entry_match.group(1).strip()
            link = entry_match.group(2).strip()
            desc = entry_match.group(3).strip()
            # Only include actual skill entries (linked to openclaw/skills repo)
            if "openclaw/skills" not in link and "clawhub" not in link:
                continue
            skills.append({
                "name": name,
                "category": current_category,
                "link": link,
                "description": desc,
            })

    return skills, len(categories)


def compute_owner_counts(skills):
    """Count skills per owner from GitHub links."""
    owner_counts = {}
    for s in skills:
        link = s.get("link", "")
        parts = link.split("/skills/")
        if len(parts) > 1:
            owner = parts[1].split("/")[0]
            owner_counts[owner] = owner_counts.get(owner, 0) + 1
    return owner_counts


def compute_credibility(skill, prolific_owners):
    """Compute initial credibility score for a skill."""
    score = 30  # curated in awesome-list
    if skill.get("description", "").strip():
        score += 10
    if skill.get("category", "").strip():
        score += 5
    # Check if owner is prolific
    link = skill.get("link", "")
    parts = link.split("/skills/")
    if len(parts) > 1:
        owner = parts[1].split("/")[0]
        if owner in prolific_owners:
            score += 10
    return score


def load_existing_catalog():
    """Load existing catalog to preserve vet results."""
    if not CATALOG_PATH.exists():
        return {}
    try:
        with open(CATALOG_PATH) as f:
            catalog = json.load(f)
        # Index by name for fast lookup
        return {s["name"]: s for s in catalog.get("skills", [])}
    except Exception:
        return {}


def main():
    readme = fetch_readme()
    new_skills, cat_count = parse_skills(readme)

    if not new_skills:
        print("Warning: No skills parsed from README. Check format.", file=sys.stderr)
        sys.exit(1)

    print(f"  Parsed {len(new_skills)} skills in {cat_count} categories")

    # Load existing catalog for vet preservation & diff
    existing = load_existing_catalog()

    # Compute prolific owners
    owner_counts = compute_owner_counts(new_skills)
    prolific = {o for o, c in owner_counts.items() if c >= 3}

    # Build updated catalog, preserving vet results
    added, removed, updated = [], [], []
    seen_names = set()

    for s in new_skills:
        name = s["name"]
        seen_names.add(name)

        s["credibility"] = compute_credibility(s, prolific)
        s["source"] = "awesome-list"
        s["installed"] = False

        if name in existing:
            # Preserve vet results
            old = existing[name]
            s["vet_status"] = old.get("vet_status")
            s["vet_date"] = old.get("vet_date")
            s["installed"] = old.get("installed", False)

            # Recalculate credibility with vet bonus
            if s["vet_status"] == "PASS":
                s["credibility"] += 25
            elif s["vet_status"] == "WARN":
                s["credibility"] += 10
            elif s["vet_status"] == "FAIL":
                s["credibility"] -= 20

            # Preserve prolific owner bonus from existing
            if old.get("credibility", 0) != s["credibility"] or old.get("description") != s.get("description"):
                updated.append(name)
        else:
            s["vet_status"] = None
            s["vet_date"] = None
            added.append(name)

    # Detect removed skills
    for name in existing:
        if name not in seen_names:
            removed.append(name)

    # Build final catalog
    catalog = {
        "total": len(new_skills),
        "categories": cat_count,
        "synced_at": datetime.now().isoformat(),
        "source": "VoltAgent/awesome-openclaw-skills",
        "skills": new_skills,
    }

    # Save
    CATALOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(CATALOG_PATH, "w") as f:
        json.dump(catalog, f, indent=2)

    # Report diff
    print(f"\nSync complete: {len(new_skills)} skills, {cat_count} categories")
    print(f"  Added:   {len(added)}")
    print(f"  Removed: {len(removed)}")
    print(f"  Changed: {len(updated)}")

    if added:
        print(f"\n  New skills:")
        for n in added[:20]:
            print(f"    + {n}")
        if len(added) > 20:
            print(f"    ... and {len(added) - 20} more")

    if removed:
        print(f"\n  Removed skills:")
        for n in removed[:20]:
            print(f"    - {n}")
        if len(removed) > 20:
            print(f"    ... and {len(removed) - 20} more")

    print(f"\nCatalog saved to {CATALOG_PATH}")


if __name__ == "__main__":
    main()
```

### scripts/skill-hub-table-export.py

```python
#!/usr/bin/env python3
"""Skill Hub — export full catalog as browsable table.

Outputs catalog in terminal table or markdown format, grouped by category.
Useful for quick browsing and reference.

Usage:
  python3 skill-hub-table-export.py                           # terminal table
  python3 skill-hub-table-export.py --format markdown          # markdown table
  python3 skill-hub-table-export.py --category "AI"            # filter category
  python3 skill-hub-table-export.py --format markdown > skills.md  # save to file
"""

import argparse
import json
import sys
from pathlib import Path

CATALOG_PATH = Path(__file__).parent.parent / "references" / "awesome-catalog.json"


def load_catalog():
    """Load catalog."""
    if not CATALOG_PATH.exists():
        print(f"Error: Catalog not found. Run skill-hub-sync.py first.", file=sys.stderr)
        sys.exit(1)
    with open(CATALOG_PATH) as f:
        return json.load(f)


def score_tier(score):
    """Credibility tier."""
    if score >= 85:
        return "Trusted"
    if score >= 60:
        return "Good"
    if score >= 30:
        return "Unvetted"
    return "Caution"


def print_terminal_table(skills, category_filter=None):
    """Print formatted terminal table grouped by category."""
    # Group by category
    by_cat = {}
    for s in skills:
        cat = s.get("category", "Uncategorized")
        if category_filter and category_filter.lower() not in cat.lower():
            continue
        by_cat.setdefault(cat, []).append(s)

    if not by_cat:
        print("  No skills found.")
        return

    total_shown = sum(len(v) for v in by_cat.values())
    print(f"Total: {total_shown} skills in {len(by_cat)} categories\n")

    for cat in sorted(by_cat.keys()):
        cat_skills = sorted(by_cat[cat], key=lambda s: s["name"])
        print(f"  [{cat}] ({len(cat_skills)} skills)")
        print(f"  {'Name':<32} {'Score':>5} {'Tier':<9} {'Vet':<5} Description")
        print(f"  {'-'*32} {'-'*5} {'-'*9} {'-'*5} {'-'*45}")
        for s in cat_skills:
            name = s["name"][:31]
            score = s.get("credibility", 0)
            tier = score_tier(score)
            vet = s.get("vet_status") or "—"
            desc = s.get("description", "")[:45]
            print(f"  {name:<32} {score:>5} {tier:<9} {vet:<5} {desc}")
        print()


def print_markdown_table(skills, category_filter=None):
    """Print markdown-formatted table grouped by category."""
    by_cat = {}
    for s in skills:
        cat = s.get("category", "Uncategorized")
        if category_filter and category_filter.lower() not in cat.lower():
            continue
        by_cat.setdefault(cat, []).append(s)

    if not by_cat:
        print("No skills found.")
        return

    total_shown = sum(len(v) for v in by_cat.values())
    print(f"# OpenClaw Skills Catalog ({total_shown} skills)\n")

    for cat in sorted(by_cat.keys()):
        cat_skills = sorted(by_cat[cat], key=lambda s: s["name"])
        print(f"## {cat} ({len(cat_skills)})\n")
        print("| Name | Score | Tier | Vet | Description |")
        print("|------|------:|------|-----|-------------|")
        for s in cat_skills:
            name = s["name"]
            link = s.get("link", "")
            if link:
                name_col = f"[{name}]({link})"
            else:
                name_col = name
            score = s.get("credibility", 0)
            tier = score_tier(score)
            vet = s.get("vet_status") or "—"
            desc = s.get("description", "")[:60].replace("|", "\\|")
            print(f"| {name_col} | {score} | {tier} | {vet} | {desc} |")
        print()


def main():
    parser = argparse.ArgumentParser(description="Skill Hub — export catalog table")
    parser.add_argument("--format", "-f", choices=["terminal", "markdown"], default="terminal",
                        help="Output format (default: terminal)")
    parser.add_argument("--category", "-c", help="Filter by category (partial match)")
    args = parser.parse_args()

    catalog = load_catalog()
    skills = catalog["skills"]

    if args.format == "markdown":
        print_markdown_table(skills, args.category)
    else:
        print_terminal_table(skills, args.category)


if __name__ == "__main__":
    main()
```

### scripts/skill-hub-vet.py

```python
#!/usr/bin/env python3
"""Skill Hub — security vetting scanner (NLP antivirus).

Scans skills for malicious code patterns, prompt injection, and logic weaknesses.
Updates catalog with vet results. Patterns defined in skill-hub-security-patterns.py.

Usage:
  python3 skill-hub-vet.py --slug google-sheets
  python3 skill-hub-vet.py --all-installed
  python3 skill-hub-vet.py --category "DevOps"
  python3 skill-hub-vet.py --top 10
"""

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

# Import scanner from sibling module
sys.path.insert(0, str(Path(__file__).parent))
from importlib import import_module
patterns_mod = import_module("skill-hub-security-patterns")
scan_skill_dir = patterns_mod.scan_skill_dir
compute_verdict = patterns_mod.compute_verdict

CATALOG_PATH = Path(__file__).parent.parent / "references" / "awesome-catalog.json"
WORKSPACE = Path.home() / ".openclaw" / "workspace"


def get_skill_path(slug):
    """Get path to installed skill, or inspect via clawhub to temp dir."""
    local = WORKSPACE / "skills" / slug
    if local.exists():
        return local, False

    # Try to inspect via clawhub
    tmpdir = tempfile.mkdtemp(prefix=f"skill-vet-{slug}-")
    try:
        result = subprocess.run(
            ["npx", "clawhub@latest", "inspect", slug, "--output", tmpdir],
            capture_output=True, text=True, timeout=60,
            cwd=str(WORKSPACE),
        )
        if result.returncode == 0 and any(Path(tmpdir).iterdir()):
            return Path(tmpdir), True
    except Exception:
        pass

    return None, False


def update_catalog(slug, verdict, score_delta):
    """Update catalog with vet results for a skill."""
    if not CATALOG_PATH.exists():
        return
    try:
        with open(CATALOG_PATH) as f:
            catalog = json.load(f)
    except Exception:
        return

    now = datetime.now().strftime("%Y-%m-%d")
    for s in catalog["skills"]:
        if s["name"] == slug:
            # Remove old vet score contribution
            old_status = s.get("vet_status")
            if old_status == "PASS":
                s["credibility"] = s.get("credibility", 0) - 25
            elif old_status == "WARN":
                s["credibility"] = s.get("credibility", 0) - 10
            elif old_status == "FAIL":
                s["credibility"] = s.get("credibility", 0) + 20

            # Apply new vet score
            s["vet_status"] = verdict
            s["vet_date"] = now
            s["credibility"] = max(0, min(100, s.get("credibility", 0) + score_delta))
            break

    with open(CATALOG_PATH, "w") as f:
        json.dump(catalog, f, indent=2)


def vet_single(slug, quiet=False):
    """Vet a single skill by slug. Returns (verdict, findings)."""
    if not quiet:
        print(f"\nVetting: {slug}")

    skill_path, is_temp = get_skill_path(slug)
    if skill_path is None:
        if not quiet:
            print(f"  Could not find or download skill '{slug}'")
        return None, []

    findings = scan_skill_dir(skill_path)
    verdict, score_delta = compute_verdict(findings)
    update_catalog(slug, verdict, score_delta)

    if not quiet:
        if not findings:
            print(f"  Status: PASS — no security issues detected")
        else:
            print(f"  Status: {verdict} — {len(findings)} finding(s)")
            by_sev = {}
            for f in findings:
                by_sev.setdefault(f["severity"], []).append(f)
            for sev in ("CRITICAL", "HIGH", "MEDIUM", "LOW"):
                items = by_sev.get(sev, [])
                if items:
                    print(f"    [{sev}]")
                    for item in items:
                        print(f"      {item['file']}:{item['line']} — {item['description']}")
                        print(f"        match: {item['match']}")

    # Cleanup temp dir
    if is_temp and skill_path:
        shutil.rmtree(skill_path, ignore_errors=True)

    return verdict, findings


def get_installed_skill_names():
    """Get installed skill slugs from ClawHub."""
    try:
        result = subprocess.run(
            ["npx", "clawhub@latest", "list"],
            capture_output=True, text=True, timeout=30,
            cwd=str(WORKSPACE),
        )
        names = []
        for line in result.stdout.strip().split("\n"):
            parts = line.strip().split()
            if parts:
                names.append(parts[0])
        return names
    except Exception:
        return []


def load_catalog():
    """Load catalog for batch operations."""
    if not CATALOG_PATH.exists():
        return {"skills": []}
    with open(CATALOG_PATH) as f:
        return json.load(f)


def main():
    parser = argparse.ArgumentParser(description="Skill Hub — security vetting")
    parser.add_argument("--slug", "-s", help="Vet a single skill by name")
    parser.add_argument("--all-installed", "-a", action="store_true", help="Vet all installed skills")
    parser.add_argument("--category", "-c", help="Vet all skills in a category")
    parser.add_argument("--top", "-t", type=int, help="Vet top N unvetted skills")
    args = parser.parse_args()

    if not any([args.slug, args.all_installed, args.category, args.top]):
        parser.print_help()
        sys.exit(1)

    slugs = []
    if args.slug:
        slugs = [args.slug]
    elif args.all_installed:
        slugs = get_installed_skill_names()
        print(f"Found {len(slugs)} installed skills to vet")
    elif args.category:
        catalog = load_catalog()
        cat_lower = args.category.lower()
        slugs = [s["name"] for s in catalog["skills"] if cat_lower in s.get("category", "").lower()]
        print(f"Found {len(slugs)} skills in category '{args.category}'")
    elif args.top:
        catalog = load_catalog()
        unvetted = [s["name"] for s in catalog["skills"] if s.get("vet_status") is None]
        slugs = unvetted[: args.top]
        print(f"Vetting top {len(slugs)} unvetted skills")

    if not slugs:
        print("No skills to vet.")
        sys.exit(0)

    # Vet each skill
    results = {"PASS": 0, "WARN": 0, "FAIL": 0, "ERROR": 0}
    for slug in slugs:
        verdict, _ = vet_single(slug)
        if verdict:
            results[verdict] += 1
        else:
            results["ERROR"] += 1

    # Summary for batch runs
    if len(slugs) > 1:
        print(f"\n{'=' * 50}")
        print(f"Vet Summary: {len(slugs)} skills scanned")
        print(f"  PASS: {results['PASS']}  WARN: {results['WARN']}  FAIL: {results['FAIL']}  ERROR: {results['ERROR']}")


if __name__ == "__main__":
    main()
```

