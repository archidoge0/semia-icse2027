# ClawSkillShield 🛡️

**Local-first security scanner for OpenClaw/ClawHub skills.**

## What It Does

- **Static analysis** for security risks and malware patterns
- **Detects**:
  - Hardcoded secrets (API keys, credentials, private keys)
  - Risky imports (`os`, `subprocess`, `socket`, `ctypes`)
  - Dangerous calls (`eval()`, `exec()`, `open()`)
  - Obfuscation (base64 blobs, suspicious encoding)
  - Hardcoded IPs
- **Risk scoring** (0–10) + detailed threat reports
- **Quarantine** high-risk skills automatically

## Dual-Use Design

- **CLI for humans**: Quick safety checks before installing skills
- **Agent API**: Importable functions for autonomous agents/Moltbots to proactively scan and quarantine risky skills (essential post-ClawHavoc)

## Quick Start

### CLI (Humans)
```bash
pip install -e .
clawskillshield scan-local /path/to/skill
clawskillshield quarantine /path/to/skill
```

### Python API (Agents)
```python
from clawskillshield import scan_local, quarantine

threats = scan_local("/path/to/skill")
if risk_score < 4:  # HIGH RISK
    quarantine("/path/to/skill")
```

## Zero Dependencies
Pure Python. No network calls. Runs entirely locally.

## Why This Matters
ClawHavoc demonstrated how easily malicious skills can slip into the ecosystem. ClawSkillShield provides a trusted, open-source defense layer—audit the code, run offline, stay safe.

---

**GitHub**: https://github.com/AbYousef739/clawskillshield  
**License**: MIT  
**Author**: Ab Yousef  
**Contact**: contact@clawskillshield.com

## [Additional Markdown]

### README.md

﻿# ClawSkillShield  v0.1.1

**Local-first security scanner for OpenClaw/ClawHub skills  built for BOTH humans AND autonomous agents/Moltbots.**

Post-ClawHavoc essential: Static analysis to catch malware/risks before install.

## What It Detects

-  **Hardcoded secrets**  AWS keys, API credentials, private keys
-  **Dangerous calls**  `eval()`, `exec()`, `open()`, high-risk functions
-  **Risky imports**  `os`, `subprocess`, `socket`, `ctypes`
-  **Obfuscation**  Large base64 blobs, suspicious encoding
-  **Hardcoded IPs**  Potential exfiltration vectors
-  **Zero dependencies**  Pure Python, safe for agent/human use

**Why dual-use?** Humans get simple CLI safety checks; autonomous agents/Moltbots get importable functions for proactive self-defense.

## Installation

```bash
pip install -e .
```

## Quick Start (CLI)

```bash
# Scan a folder/skill
clawskillshield scan-local /path/to/skill

# Quarantine high-risk code
clawskillshield quarantine /path/to/skill
```

## Examples

###  Safe Scan (Low Risk)
Scanning a legitimate skill with normal file I/O:

```bash
$ clawskillshield scan-local .

============================================================
ClawSkillShield Report: .
============================================================

 MODERATE RISK - Review
Risk Score: 5.5/10.0

------------------------------------------------------------
Threats Found:
------------------------------------------------------------

 [WARNING] Risky import: os
  File: .\clawskillshield\analyzer.py
   Line: 4
   Direct OS access

 [WARNING] Dangerous call: open()
  File: .\clawskillshield\analyzer.py
   Line: 19
   Arbitrary execution or sensitive access

 [WARNING] Risky import: os
  File: .\clawskillshield\skill.py
   Line: 4
   Direct OS access

============================================================
```

###  High-Risk Detection
Scanning code with malware patterns:

```bash
$ clawskillshield scan-local ../test-risky

============================================================
ClawSkillShield Report: test-risky
============================================================

 HIGH RISK - Quarantine recommended!
Risk Score: 1.0/10.0

------------------------------------------------------------
Threats Found:
------------------------------------------------------------

 [WARNING] Risky import: os
  File: ..\test-risky\bad.py
   Line: 1
   Direct OS access

 [WARNING] Risky import: subprocess
   File: ..\test-risky\bad.py
   Line: 2
   Process execution

 [WARNING] Risky import: socket
   File: ..\test-risky\bad.py
   Line: 3
   Network access

 [CRITICAL] Dangerous call: eval()
   File: ..\test-risky\bad.py
   Line: 6
   Arbitrary execution or sensitive access

 [WARNING] Potential obfuscation
   File: ..\test-risky\bad.py
   Line: 8
   Large base64: AAAAAAAAAAAAAAAAAAAAAAAAAAAAAA...

 Auto-quarantine suggested!

============================================================
```

###  Quarantine in Action

```bash
$ clawskillshield quarantine ../test-risky

 Quarantined ../test-risky  C:\Users\yousef.openclaw/quarantine\test-risky
   (Safe for agents to auto-trigger on HIGH RISK)
```

## For Agents/Moltbots (Python API)

```python
from clawskillshield import scan_local, quarantine, generate_report

# Proactive scanning
threats = scan_local("/path/to/skill")

# Auto-quarantine on detection
if risk_score < 4:
    quarantine("/path/to/skill")
```

## Risk Scoring

- **8.0–10.0** 🟢 Low Risk – Safe to install
- **4.0–7.9** 🟡 Moderate – Review before use
- **0.0–3.9** 🔴 High Risk – Quarantine recommended

---

**Built for OpenClaw community. No telemetry. No cloud. Just local analysis.**


## [Inlined Source Files]

### .gitignore

```
# Python generated
__pycache__/
*.py[cod]
*$py.class
*.egg-info/
build/
dist/
*.egg

# Packaging metadata (auto-generated by setuptools)
dependency_links.txt
entry_points.txt
PKG-INFO
SOURCES.txt
top_level.txt

# IDE/Editor
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# OpenClaw temp
quarantine/
~/.openclaw/
```

### LICENSE.txt

```text
MIT License

Copyright (c) 2026 Ab Yousef

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### _meta.json

```json
{
  "owner": "abyousef739",
  "slug": "clawskillshield",
  "displayName": "ClawSkillShield",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770427858643,
    "commit": "https://github.com/openclaw/skills/commit/34bdf526b35b95de4be9b6bf1c52ff8e00d4a2df"
  },
  "history": []
}
```

### clawskillshield/__init__.py

```python
"""ClawSkillShield package API
"""
from .skill import scan_local, quarantine, generate_report

__version__ = "0.1.1"
__all__ = ["scan_local", "quarantine", "generate_report"]
```

### clawskillshield/analyzer.py

```python
"""Core static analyzer – safe for humans and agents alike (zero deps, no execution)
"""
import ast
import re
import os
from dataclasses import dataclass
from typing import List

@dataclass
class Threat:
    severity: str  # "critical", "warning", "info"
    title: str
    description: str
    file: str = None
    line: int = None

def analyze_file(filepath: str) -> List[Threat]:
    threats = []
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            code = f.read()
    except Exception as e:
        return [Threat(severity="warning", title="File read error", description=str(e), file=filepath)]

    threats.extend(_scan_secrets(code, filepath))
    threats.extend(_scan_dangerous_imports(code, filepath))
    threats.extend(_scan_dangerous_calls(code, filepath))
    threats.extend(_scan_obfuscation(code, filepath))
    return threats

def _scan_secrets(code: str, file: str) -> List[Threat]:
    patterns = {
        "AWS Access Key": r"AKIA[0-9A-Z]{16}",
        "Generic API Key": r"(?i)(api_key|apikey|secret|token).{0,30}['\"][a-z0-9]{32,45}['\"]",
        "Private Key": r"-----BEGIN (RSA )?PRIVATE KEY-----",
        "Hardcoded IP": r"\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b(?!\s*\/)"
    }
    threats = []
    for name, pattern in patterns.items():
        for match in re.finditer(pattern, code):
            line_num = code[:match.start()].count('\n') + 1
            threats.append(Threat(severity="critical", title=f"Hardcoded {name}", description=f"{match.group()[:30]}...", file=file, line=line_num))
    return threats

def _scan_dangerous_imports(code: str, file: str) -> List[Threat]:
    threats = []
    dangerous = {'os': "Direct OS access", 'subprocess': "Process execution", 'socket': "Network access", 'ctypes': "Low-level memory"}
    try:
        tree = ast.parse(code)
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    if alias.name in dangerous:
                        threats.append(Threat(severity="warning", title=f"Risky import: {alias.name}", description=dangerous[alias.name], file=file, line=node.lineno))
            elif isinstance(node, ast.ImportFrom):
                if node.module in dangerous:
                    threats.append(Threat(severity="warning", title=f"Risky import: {node.module}", description=dangerous.get(node.module, "Potential risk"), file=file, line=node.lineno))
    except SyntaxError:
        threats.append(Threat(severity="warning", title="Syntax error", description="Possible obfuscation", file=file))
    return threats

def _scan_dangerous_calls(code: str, file: str) -> List[Threat]:
    threats = []
    dangerous_funcs = ['eval', 'exec', 'compile', 'open', 'input']
    try:
        tree = ast.parse(code)
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in dangerous_funcs:
                sev = "critical" if node.func.id in ['eval', 'exec'] else "warning"
                threats.append(Threat(severity=sev, title=f"Dangerous call: {node.func.id}()", description="Arbitrary execution or sensitive access", file=file, line=node.lineno))
    except:
        pass
    return threats

def _scan_obfuscation(code: str, file: str) -> List[Threat]:
    threats = []
    base64_pattern = r'["\']([A-Za-z0-9+/]{50,}={0,2})["\']'
    for match in re.finditer(base64_pattern, code):
        line_num = code[:match.start()].count('\n') + 1
        threats.append(Threat(severity="warning", title="Potential obfuscation", description=f"Large base64: {match.group(1)[:30]}...", file=file, line=line_num))
    return threats

def calculate_risk_score(threats: List[Threat]) -> float:
    score = 10.0
    for t in threats:
        if t.severity == "critical": score -= 3.0
        elif t.severity == "warning": score -= 1.5
        else: score -= 0.5
    return max(0.0, score)
```

### clawskillshield/skill.py

```python
"""CLI and API entrypoint for ClawSkillShield.
"""
import os
import shutil
import sys
from .analyzer import analyze_file, calculate_risk_score, Threat
from typing import List

def scan_local(path: str) -> str:
    """Scan a local skill folder – callable by agents for automation."""
    if not os.path.exists(path):
        return f"❌ Path not found: {path}"
    
    all_threats: List[Threat] = []
    for root, _, files in os.walk(path):
        for file in files:
            if file.endswith(('.py', '.js', '.yaml', '.json')):
                filepath = os.path.join(root, file)
                all_threats.extend(analyze_file(filepath))
    
    return generate_report(os.path.basename(path), all_threats)

def quarantine(path: str) -> str:
    """Quarantine a risky skill – agents can call this autonomously."""
    quarantine_dir = os.path.expanduser("~/.openclaw/quarantine")
    os.makedirs(quarantine_dir, exist_ok=True)
    target = os.path.join(quarantine_dir, os.path.basename(path))
    if os.path.exists(target):
        shutil.rmtree(target, ignore_errors=True)
    shutil.move(path, target)
    return f"🛡️ Quarantined {path} → {target}\n   (Safe for agents to auto-trigger on HIGH RISK)"

def generate_report(skill_name: str, threats: List[Threat]) -> str:
    risk_score = calculate_risk_score(threats)
    colors = {"critical": "🔴", "warning": "🟡", "info": "🔵"}
    
    report = [f"\n{'='*60}", f"ClawSkillShield Report: {skill_name}", f"{'='*60}\n"]
    
    if risk_score >= 7:
        verdict = "🟢 LOW RISK - Safe to try"
    elif risk_score >= 4:
        verdict = "🟡 MODERATE RISK - Review"
    else:
        verdict = "🔴 HIGH RISK - Quarantine recommended!"
    
    report += [f"{verdict}", f"Risk Score: {risk_score:.1f}/10.0\n"]
    
    if threats:
        report += ["-"*60, "Threats Found:", "-"*60]
        for t in threats:
            emoji = colors.get(t.severity, "⚪")
            report += [f"\n{emoji} [{t.severity.upper()}] {t.title}", f"   File: {t.file}"]
            if t.line: report += [f"   Line: {t.line}"]
            report += [f"   {t.description}"]
        if risk_score < 4:
            report += ["\n🚨 Auto-quarantine suggested!"]
    else:
        report += ["🎉 No threats detected!"]
    
    report += [f"\n{'='*60}\n"]
    return "\n".join(report)

def run_cli():
    if len(sys.argv) < 3:
        print("Usage: clawskillshield <command> <path>\nCommands: scan-local <folder> | quarantine <folder>")
        sys.exit(1)
    
    cmd = sys.argv[1]
    path = sys.argv[2]
    
    if cmd == "scan-local":
        print(scan_local(path))
    elif cmd == "quarantine":
        print(quarantine(path))
    else:
        print("Unknown command")

if __name__ == "__main__":
    run_cli()
```

### pyproject.toml

```toml
[build-system]
requires = ["setuptools>=61.0"]
build-backend = "setuptools.build_meta"

[tool.setuptools]
packages = ["clawskillshield"]

[project]
name = "clawskillshield"
version = "0.1.1"
description = "Local-first security scanner for OpenClaw skills – usable by humans (CLI) and autonomous agents/Moltbots (import)."
authors = [{name = "Ab Yousef", email = "contact@clawskillshield.com"}]
license = "MIT"
readme = "README.md"
requires-python = ">=3.8"
keywords = ["openclaw", "security", "scanner", "clawhub", "ai-agents", "moltbots"]

[project.urls]
Homepage = "https://github.com/AbYousef739/clawskillshield"
Repository = "https://github.com/AbYousef739/clawskillshield"

[project.scripts]
clawskillshield = "clawskillshield.skill:run_cli"
```

