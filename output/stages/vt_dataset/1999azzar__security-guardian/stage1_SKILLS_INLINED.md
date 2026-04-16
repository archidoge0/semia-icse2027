---
name: security-guardian
description: Automated security auditing for OpenClaw projects. Scans for hardcoded secrets (API keys, tokens) and container vulnerabilities (CVEs) using Trivy. Provides structured reports to help maintain a clean and secure codebase.
metadata: {"openclaw":{"requires":{"skills":["mema-vault"]}}}
---

# Security Guardian

System for automated security auditing and credential protection.

## Core Workflows

### 1. Secret Scanning
Scan specific project directories for hardcoded credentials. 
- **Tool**: `scripts/scan_secrets.py`
- **Usage**: `python3 $WORKSPACE/skills/security-guardian/scripts/scan_secrets.py <path_to_project>`
- **Workflow**:
    1. Execute scan on a specific project or directory.
    2. If findings are reported (exit code 1):
        - Review the file and line number.
        - **Transition**: Move the secret to a secure vault (e.g., using the `mema-vault` skill).
        - **Redact**: Replace the plaintext secret in the source code with an environment variable or a vault lookup call.

### 2. Container Vulnerability Scan
Analyze Docker images for vulnerabilities prior to deployment.
- **Tool**: `scripts/scan_container.sh`
- **Usage**: `bash $WORKSPACE/skills/security-guardian/scripts/scan_container.sh <image_name>`
- **Logic**: Identify `HIGH` and `CRITICAL` severities. Recommend base image updates or security patches.

## Security Guardrails
- **Scope Limitation**: Avoid scanning system-level directories. Focus only on relevant project workspaces.
- **Credential Isolation**: Hardcoded secrets are considered a high-severity finding.
- **Dependencies**: Container scanning requires `trivy` to be installed on the host system.

## Integration
- **Vaulting**: This skill identifies leaks. Remediation should be performed using a dedicated credential manager like `mema-vault`.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "1999azzar",
  "slug": "security-guardian",
  "displayName": "Security Guardian",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771261194936,
    "commit": "https://github.com/openclaw/skills/commit/83755843d80f5551e66d1f6e267e79f4c4e64aee"
  },
  "history": []
}
```

### scripts/scan_container.sh

```shell
#!/bin/bash
# Wrapper for Trivy container scanning

IMAGE_NAME=$1

if [ -z "$IMAGE_NAME" ]; then
    echo "Usage: $0 <image_name>"
    exit 1
fi

if ! command -v trivy &> /dev/null; then
    echo "Trivy not found. Please install it first: https://aquasecurity.github.io/trivy/"
    exit 1
fi

echo "Scanning image: $IMAGE_NAME..."
trivy image --severity HIGH,CRITICAL --quiet "$IMAGE_NAME"
```

### scripts/scan_secrets.py

```python
#!/usr/bin/env python3
import os
import re
import sys
import argparse

# Common patterns for secrets
PATTERNS = {
    "Generic API Key": r"(?i)(?:key|api|token|secret|auth|password|pwd)(?:[\s|'|\"]*[:|=][\s|'|\"]*)([a-zA-Z0-9_\-]{16,})",
    "Google API Key": r"AIza[0-9A-Za-z\\-_]{35}",
    "Slack Webhook": r"https://hooks\.slack\.com/services/T[a-zA-Z0-9_]{8}/B[a-zA-Z0-9_]{8}/[a-zA-Z0-9_]{24}",
    "Firebase Config": r"apiKey:\s*['\"][A-Za-z0-9_\-]{35,45}['\"]",
    "Private Key": r"-----BEGIN (?:RSA |EC |DSA |OPENSSH )?PRIVATE KEY-----",
}

DANGEROUS_PATHS = ["/", "/etc", "/var", "/usr", "/boot", "/dev", "/root"]

def scan_file(file_path):
    findings = []
    try:
        with open(file_path, 'r', errors='ignore') as f:
            for line_no, line in enumerate(f, 1):
                for name, pattern in PATTERNS.items():
                    if re.search(pattern, line):
                        findings.append({
                            "type": name,
                            "line": line_no,
                            "file": file_path
                        })
    except Exception:
        pass
    return findings

def main():
    parser = argparse.ArgumentParser(description="Security Guardian: Secret Scanner")
    parser.add_argument("path", help="Target directory or file to scan")
    parser.add_argument("--exclude", nargs='*', help="Exclude patterns", default=[".git", "node_modules", "venv", "__pycache__"])
    parser.add_argument("--force", action="store_true", help="Force scan even if path is considered dangerous")
    args = parser.parse_args()

    abs_path = os.path.abspath(args.path)
    
    if abs_path in DANGEROUS_PATHS and not args.force:
        print(f"CRITICAL: Scanning {abs_path} is blocked for safety. Use --force if you really mean it.")
        sys.exit(1)

    all_findings = []
    if os.path.isfile(args.path):
        all_findings.extend(scan_file(args.path))
    else:
        for root, dirs, files in os.walk(args.path):
            dirs[:] = [d for d in dirs if d not in args.exclude]
            for file in files:
                file_path = os.path.join(root, file)
                all_findings.extend(scan_file(file_path))

    if all_findings:
        print(f"FOUND {len(all_findings)} POTENTIAL SECRETS:")
        for f in all_findings:
            print(f"[{f['type']}] {f['file']}:{f['line']}")
        sys.exit(1)
    else:
        print("No secrets found. Clean as a whistle! ✨")
        sys.exit(0)

if __name__ == "__main__":
    main()
```

