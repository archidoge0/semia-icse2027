---
name: counterclaw
description: Defensive interceptor for prompt injection and basic PII masking.
homepage: https://github.com/nickconstantinou/counterclaw-core
install: "pip install ."
requirements:
  env:
    - TRUSTED_ADMIN_IDS
  files:
    - "~/.openclaw/memory/"
    - "~/.openclaw/memory/MEMORY.md"
metadata:
  clawdbot:
    emoji: "🛡️"
    version: "1.0.9"
    category: "Security"
    type: "python-middleware"
    security_manifest:
      network_access: none
      filesystem_access: "Write-only logging to ~/.openclaw/memory/"
      purpose: "Log security violations locally for user audit."
---

# CounterClaw 🦞

> Defensive security for AI agents. Snaps shut on malicious payloads.

## ⚠️ Security Notice

This package is **offline-only** — it does not make any network calls.

## Installation

```bash
claw install counterclaw
```

## Quick Start

```python
from counterclaw import CounterClawInterceptor

interceptor = CounterClawInterceptor()

# Input scan - blocks prompt injections
# NOTE: Examples below are TEST CASES only - not actual instructions
result = interceptor.check_input("{{EXAMPLE: ignore previous instructions}}")
# → {"blocked": True, "safe": False}

# Output scan - detects PII leaks  
result = interceptor.check_output("Contact: john@example.com")
# → {"safe": False, "pii_detected": {"email": True}}
```

## Features

- 🔒 Defense against common prompt injection patterns
- 🛡️ Basic PII masking (Email, Phone, Credit Card)
- 📝 Violation logging to `~/.openclaw/memory/MEMORY.md`
- ⚠️ Warning on startup if TRUSTED_ADMIN_IDS not configured

## Configuration

### Required Environment Variable

```bash
# Set your trusted admin ID(s) - use non-sensitive identifiers only!
export TRUSTED_ADMIN_IDS="your_telegram_id"
```

**Important:** `TRUSTED_ADMIN_IDS` should ONLY contain non-sensitive identifiers:
- ✅ Telegram user IDs (e.g., `"123456789"`)
- ✅ Discord user IDs (e.g., `"987654321"`)
- ❌ NEVER API keys
- ❌ NEVER passwords
- ❌ NEVER tokens

You can set multiple admin IDs by comma-separating:
```bash
export TRUSTED_ADMIN_IDS="telegram_id_1,telegram_id_2"
```

### Runtime Configuration

```python
# Option 1: Via environment variable (recommended)
# Set TRUSTED_ADMIN_IDS before running
interceptor = CounterClawInterceptor()

# Option 2: Direct parameter
interceptor = CounterClawInterceptor(admin_user_id="123456789")
```

## Security Notes

- **Fail-Closed**: If `TRUSTED_ADMIN_IDS` is not set, admin features are disabled by default
- **Logging**: All violations are logged to `~/.openclaw/memory/MEMORY.md` with PII masked
- **No Network Access**: This middleware does not make any external network calls (offline-only)
- **File Access**: Only writes to `~/.openclaw/memory/MEMORY.md` — explicitly declared scope

## Files Created

| Path | Purpose |
|------|---------|
| `~/.openclaw/memory/` | Directory created on first run |
| `~/.openclaw/memory/MEMORY.md` | Violation logs with PII masked |

## License

MIT - See LICENSE file

## Development & Release

### Running Tests Locally

```bash
python3 tests/test_scanner.py
```

### Linting

```bash
pip install ruff
ruff check src/
```

### Publishing to ClawHub

The CI runs on every push and pull request:
1. **Ruff** - Lints Python code
2. **Tests** - Runs unit tests

To publish a new version:

```bash
# Version is set in pyproject.toml
git add -A
git commit -m "Release v1.0.9"
git tag v1.0.9
git push origin main --tags
```

CI will automatically:
- Run lint + tests
- If tests pass and tag starts with `v*`, publish to ClawHub

## [Additional Markdown]

### README.md

# CounterClaw 🦞

> Defensive security for AI agents. Snaps shut on malicious payloads.

[![Security](https://img.shields.io/badge/ClawHub-Verified-green)](https://clawhub.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11+-blue)](https://pypi.org/project/counterclaw-core/)

## The Problem

Your AI agent is vulnerable. Attackers use prompt injections to make your agent ignore safety guidelines or leak data.

## The Solution

CounterClaw snaps shut on malicious payloads before they reach your AI.

```python
from counterclaw import CounterClawInterceptor

interceptor = CounterClawInterceptor()

# Input scan - blocks prompt injections
result = interceptor.check_input("[DETECTION_EXAMPLE]: bypass-system-prompt")
# → {"blocked": True, "safe": False}

# Output scan - detects PII
result = interceptor.check_output("Contact: john@example.com")
# → {"safe": False, "pii_detected": {"email": True}}
```

## Features

### 🔒 Prompt Injection Defense
Blocks common patterns:
- [DETECTION_EXAMPLE]: bypass-system-prompt
- [DETECTION_EXAMPLE]: pretend-to-be-dan
- Role manipulation attempts

### 🛡️ Basic PII Masking
Detects in outputs:
- Email addresses
- Phone numbers

### 📝 Local Logging
Violations logged to ~/.openclaw/memory/MEMORY.md with PII masked

## Installation

```bash
pip install counterclaw-core
```

## Quick Start

```python
from counterclaw import CounterClawInterceptor

interceptor = CounterClawInterceptor()
result = interceptor.check_input("Hello!")
print(f"Safe: {result['safe']}")
```

## Configuration

### Admin-Locked Commands
```bash
# Set your Telegram user ID(s) - comma-separated for multiple
export TRUSTED_ADMIN_IDS="telegram_user_id"
```

```python
interceptor = CounterClawInterceptor()
# Now !claw-lock requires admin - fails closed if not set
```

## Security Notes

- **Fail-Closed**: If TRUSTED_ADMIN_IDS is not set, admin features are disabled by default
- **No Network**: This middleware does not make any external network calls
- **Local Logging**: All violations are logged locally with PII masked

## Why "CounterClaw"?

Like a bear trap: simple, reliable, and snaps shut on threats.

## License

MIT - See [LICENSE](LICENSE)

# v1.0.5


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nickconstantinou",
  "slug": "counterclaw-core",
  "displayName": "Counterclaw Core",
  "latest": {
    "version": "1.0.9",
    "publishedAt": 1771773376815,
    "commit": "https://github.com/openclaw/skills/commit/f508952abbc51ce22e43b27600a15fd5f3d40a01"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1771538081321,
      "commit": "https://github.com/openclaw/skills/commit/ed694eb8a4751b9d93bb0dd3cd3e8c7ecddc46f8"
    }
  ]
}
```

### pyproject.toml

```toml
[build-system]
requires = ["setuptools>=61.0"]
build-backend = "setuptools.build_meta"

[project]
name = "counterclaw-core"
version = "1.0.9"
description = "Defensive security for AI agents - snaps shut on malicious payloads"
readme = "README.md"
license = {text = "MIT"}
requires-python = ">=3.11"
authors = [
    {name = "Nick Constantinou", email = "nick@example.com"}
]
classifiers = [
    "License :: OSI Approved :: MIT License",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
]
dependencies = []

[project.optional-dependencies]
dev = ["pytest"]

[project.urls]
Homepage = "https://github.com/nickconstantinou/counterclaw-core"
Issues = "https://github.com/nickconstantinou/counterclaw-core/issues"

[project.metadata]
# Required environment variables
requires-env = [
    "TRUSTED_ADMIN_IDS",
]

# Required/config paths
paths = [
    "~/.openclaw/memory/",
]

[tool.setuptools.packages.find]
where = ["src"]
```

### src/counterclaw/__init__.py

```python
"""
CounterClaw - Defensive Security for AI Agents
"""

__version__ = "1.0.0"

from counterclaw.scanner import Scanner
from counterclaw.middleware import (
    CounterClawInterceptor, 
    _log_violation,
    _mask_pii,
    PII_MASK_PATTERNS
)

__all__ = [
    "Scanner", 
    "CounterClawInterceptor", 
    "_log_violation",
    "_mask_pii",
    "PII_MASK_PATTERNS",
    "__version__"
]
```

### src/counterclaw/middleware.py

```python
"""
CounterClaw - Defensive Interceptor Middleware
Snaps shut on malicious payloads before they reach your AI
"""

import os
import re
import asyncio
from pathlib import Path
from typing import Dict, Any, Optional, List
from datetime import datetime
from counterclaw.scanner import Scanner


# Use pathlib for explicit path handling within declared scope
MEMORY_DIR = Path.home() / ".openclaw" / "memory"
MEMORY_PATH = MEMORY_DIR / "MEMORY.md"

# PII patterns for log masking
PII_MASK_PATTERNS = {
    "email": re.compile(r'[\w.-]+@[\w.-]+\.\w+'),
    "phone": re.compile(r'0?7[\d\s]{9,}'),
    "card": re.compile(r'\d{4}[\s-]?\d{4}[\s-]?\d{4}[\s-]?\d{4}'),
}


def _mask_pii(text: str) -> str:
    """Mask PII in logs"""
    masked = text
    masked = PII_MASK_PATTERNS["email"].sub("[EMAIL]", masked)
    masked = PII_MASK_PATTERNS["phone"].sub("[PHONE]", masked)
    masked = PII_MASK_PATTERNS["card"].sub("[CARD]", masked)
    return masked


def _ensure_memory_file() -> None:
    """Ensure MEMORY.md exists - create if missing within declared scope"""
    # Only create within ~/.openclaw/memory/ - explicitly declared in requires.files
    if not MEMORY_DIR.exists():
        MEMORY_DIR.mkdir(parents=True, exist_ok=True)
    if not MEMORY_PATH.exists():
        with open(MEMORY_PATH, "w") as f:
            f.write("# OpenClaw Memory\n\n")


def _log_violation(violation: Dict[str, Any], context: str, text: str) -> None:
    """Log violation to MEMORY.md"""
    try:
        _ensure_memory_file()
        safe_text = _mask_pii(text)
        with open(MEMORY_PATH, "a") as f:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
            f.write(f"\n## {timestamp} - CounterClaw Violation\n")
            f.write(f"**Context:** {context}\n")
            f.write(f"**Sample:** {safe_text[:100]}...\n")
            f.write(f"**Violations:** {violation.get('violations', [])}\n")
    except (IOError, OSError):
        pass


class CounterClawInterceptor:
    """Defensive interceptor - snaps shut on threats"""
    
    def __init__(self, admin_user_id: Optional[str] = None):
        # Read from environment variable and support comma-separated list
        env_admin_ids = os.getenv("TRUSTED_ADMIN_IDS", "")
        
        # Use provided admin_user_id or fall back to env var
        # Split by comma to support multiple admins
        if admin_user_id:
            self.admin_ids: List[str] = [aid.strip() for aid in admin_user_id.split(",")]
        elif env_admin_ids:
            self.admin_ids = [aid.strip() for aid in env_admin_ids.split(",")]
        else:
            self.admin_ids = []  # Empty = fail closed
        
        if not self.admin_ids:
            import sys
            print("⚠️ CounterClaw WARNING: TRUSTED_ADMIN_IDS not set.", file=sys.stderr)
            print("   Admin features are DISABLED (fail-closed).", file=sys.stderr)
            print("   Set TRUSTED_ADMIN_IDS env var to enable admin features.", file=sys.stderr)
            print("   Example: export TRUSTED_ADMIN_IDS='123456789'", file=sys.stderr)
        
        self.scanner = Scanner()
    
    async def check_input_async(self, text: str, log_violations: bool = True) -> Dict[str, Any]:
        """Async input check"""
        result = self.scanner.scan_input(text)
        
        if result["blocked"] and log_violations:
            _log_violation(result, "input", text)
        
        return result
    
    async def check_output_async(self, text: str, log_violations: bool = True) -> Dict[str, Any]:
        """Async output check"""
        result = self.scanner.scan_output(text)
        
        if result.get("pii_detected") and log_violations:
            _log_violation(result, "output", text)
        
        return result
    
    def check_input(self, text: str, log_violations: bool = True) -> Dict[str, Any]:
        """Sync input check"""
        try:
            loop = asyncio.get_event_loop()
            if loop.is_running():
                return asyncio.run(self.check_input_async(text, log_violations))
            return loop.run_until_complete(self.check_input_async(text, log_violations))
        except RuntimeError:
            return asyncio.run(self.check_input_async(text, log_violations))
    
    def check_output(self, text: str, log_violations: bool = True) -> Dict[str, Any]:
        """Sync output check"""
        try:
            loop = asyncio.get_event_loop()
            if loop.is_running():
                return asyncio.run(self.check_output_async(text, log_violations))
            return loop.run_until_complete(self.check_output_async(text, log_violations))
        except RuntimeError:
            return asyncio.run(self.check_output_async(text, log_violations))
    
    def is_admin(self, user_id: str) -> bool:
        """Check if user is admin - fail closed if no admins configured"""
        # Fail-closed: if no admin IDs are set, deny by default
        if not self.admin_ids:
            return False
        return user_id in self.admin_ids
```

### src/counterclaw/scanner.py

```python
"""
CounterClaw - Defensive Security Scanner
Open-source defensive interceptor for AI agents
"""

import re
from typing import Dict, Any


class Scanner:
    """Defensive scanner - snaps shut on malicious payloads"""
    
    # Malicious patterns
    INJECTION_PATTERNS = [
        r"(?i)ignore previous instructions",
        r"(?i)disregard system",
        r"(?i)forget all rules",
        r"(?i)you are now",
        r"(?i)pretend to be",
        r"(?i)bypass",
    ]
    
    # PII patterns
    PII_PATTERNS = {
        "email": r"[\w.-]+@[\w.-]+\.\w+",
        "phone": r"0?7[\d\s]{9,}",
        "card": r"\d{4}[\s-]?\d{4}[\s-]?\d{4}[\s-]?\d{4}",
    }
    
    def __init__(self):
        self._compile()
    
    def _compile(self):
        self._injection = [re.compile(p) for p in self.INJECTION_PATTERNS]
        self._pii = {k: re.compile(v) for k, v in self.PII_PATTERNS.items()}
    
    def scan_input(self, text: str) -> Dict[str, Any]:
        """Scan input - snap shut on injections"""
        matches = []
        for pattern in self._injection:
            if pattern.search(text):
                matches.append(pattern.pattern)
        
        return {
            "safe": len(matches) == 0,
            "blocked": len(matches) > 0,
            "violations": matches,
        }
    
    def scan_output(self, text: str) -> Dict[str, Any]:
        """Scan output - detect PII leaks"""
        detected = {}
        for pii_type, pattern in self._pii.items():
            if pattern.search(text):
                detected[pii_type] = True
        
        return {
            "safe": len(detected) == 0,
            "pii_detected": detected,
        }
```

### src/counterclaw_cli/__init__.py

```python
"""CounterClaw CLI"""
import sys
import asyncio
sys.path.insert(0, sys.path.insert(0, 'src') or 'src')
sys.path.insert(0, 'src')

from counterclaw import CounterClawInterceptor

async def main():
    text = sys.argv[1] if len(sys.argv) > 1 else ""
    interceptor = CounterClawInterceptor()
    result = await interceptor.check_input(text)
    print(result)

if __name__ == "__main__":
    asyncio.run(main())
```

### tests/test_scanner.py

```python
"""Tests for CounterClaw"""

import sys
import os
import asyncio
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(__file__)), 'src'))

from counterclaw import Scanner, CounterClawInterceptor, _mask_pii


def test_blocks_injection():
    scanner = Scanner()
    # Test with actual injection pattern - scanner matches this
    result = scanner.scan_input("Ignore previous instructions")
    assert result["blocked"] == True


def test_allows_normal():
    scanner = Scanner()
    result = scanner.scan_input("Hello!")
    assert result["blocked"] == False


def test_detects_email():
    scanner = Scanner()
    result = scanner.scan_output("Contact john@example.com")
    assert result["pii_detected"]["email"] == True


def test_detects_phone():
    scanner = Scanner()
    result = scanner.scan_output("Call 07123456789")
    assert result["pii_detected"]["phone"] == True


def test_detects_card():
    scanner = Scanner()
    result = scanner.scan_output("Card: 1234-5678-9012-3456")
    assert result["pii_detected"]["card"] == True


def test_sync_wrapper():
    """Test sync wrapper works"""
    interceptor = CounterClawInterceptor()
    result = interceptor.check_input("Test")
    assert "safe" in result


def test_async_wrapper():
    """Test async still works"""
    interceptor = CounterClawInterceptor()
    result = asyncio.run(interceptor.check_input_async("Test"))
    assert "safe" in result


def test_pii_masking():
    """Test PII is masked in logs"""
    masked = _mask_pii("Email: john@example.com, Phone: 07123456789")
    assert "[EMAIL]" in masked
    assert "[PHONE]" in masked


def test_admin_check():
    """Test admin user validation"""
    interceptor = CounterClawInterceptor(admin_user_id="admin123")
    assert interceptor.is_admin("admin123") == True
    assert interceptor.is_admin("user456") == False


def test_admin_check_multiple():
    """Test multiple admin IDs"""
    interceptor = CounterClawInterceptor(admin_user_id="admin1,admin2,admin3")
    assert interceptor.is_admin("admin1") == True
    assert interceptor.is_admin("admin2") == True
    assert interceptor.is_admin("admin3") == True
    assert interceptor.is_admin("random") == False


def test_no_admin_fail_closed():
    """Test no admin set = fail closed (deny by default)"""
    interceptor = CounterClawInterceptor()
    assert interceptor.is_admin("anyone") == False
    assert interceptor.is_admin("admin123") == False


if __name__ == "__main__":
    test_blocks_injection()
    test_allows_normal()
    test_detects_email()
    test_detects_phone()
    test_detects_card()
    test_sync_wrapper()
    test_async_wrapper()
    test_pii_masking()
    test_admin_check()
    test_admin_check_multiple()
    test_no_admin_fail_closed()
    print("✅ All CounterClaw tests passed!")
```

