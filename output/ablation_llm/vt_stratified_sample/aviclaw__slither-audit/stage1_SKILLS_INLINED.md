---
name: slither-audit
description: Run slither static analysis on Solidity contracts. Fast, lightweight security scanner for EVM smart contracts.
env:
  required: []
  optional: []
---

# Slither Audit

Run Slither static analysis on local Solidity contracts.

## What It Does

- Runs Slither static analysis on local `.sol` files
- Parses output for vulnerabilities
- Generates Markdown report with findings and severity

## What It Does NOT Do

- ❌ Fetch contracts from block explorers (use local files)
- ❌ AI-powered analysis (see evmbench for that)
- ❌ Require API keys

## Quick Start

```bash
# Install dependencies
pip install slither-analyzer

# Run audit
python3 slither-audit.py /path/to/contracts/
```

## Usage

```bash
python3 slither-audit.py ./contracts/
python3 slither-audit.py contract.sol
```

## Output Example

```
# Audit Report: Vulnerable.sol
**Chain:** local

## Vulnerabilities Found
- reentrancy-eth (High)
  Reentrancy in Bank.withdraw()...

Found 3 issues
```

## What Slither Detects

- Reentrancy
- Access control
- Integer overflow
- Unchecked external calls
- 100+ detectors

See: https://github.com/crytic/slither

## Limitations

- Local files only
- No AI analysis (see evmbench)
- Requires valid Solidity code

## [Additional Markdown]

### detect.md

# EVM Contract Audit Prompt

You are an expert smart contract security auditor. Analyze the following Solidity contract for vulnerabilities.

## Contract Source

```
{source_code}
```

## Your Task

1. Identify all potential security vulnerabilities
2. Classify by severity (Critical, High, Medium, Low, Informational)
3. Provide a brief description and remediation suggestion for each finding
4. Focus on:
   - Reentrancy bugs
   - Access control issues
   - Integer overflow/underflow
   - Front-running risks
   - Logic errors
   - Missing zero-address checks
   - Unchecked external calls

## Output Format

Return JSON:
```json
{
  "vulnerabilities": [
    {
      "type": "Reentrancy",
      "severity": "Critical",
      "location": "function withdraw() line 42",
      "description": "...",
      "remediation": "..."
    }
  ]
}
```

If no critical issues found, return:
```json
{"vulnerabilities": []}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aviclaw",
  "slug": "slither-audit",
  "displayName": "Slither Audit",
  "latest": {
    "version": "0.4.0",
    "publishedAt": 1771564284801,
    "commit": "https://github.com/openclaw/skills/commit/0e71debe6eff61bb87e3252a7afeec2596cc90ab"
  },
  "history": []
}
```

### slither-audit.py

```python
#!/usr/bin/env python3
"""
Slither Audit - Lightweight smart contract security scanner
Usage: slither-audit <path>
"""

import os
import sys
import json
import argparse
import subprocess
from pathlib import Path

def run_slither(contract_path):
    """Run slither static analysis."""
    try:
        result = subprocess.run(
            ["slither", contract_path, "--json", "-"],
            capture_output=True,
            text=True,
            timeout=60,
        )
        
        # Try JSON first, fallback to text parsing
        if result.stdout:
            try:
                data = json.loads(result.stdout)
                return {"findings": data.get("results", {}).get("detectors", [])}, None
            except:
                findings = []
                for line in result.stdout.split("\n"):
                    if "Detector:" in line:
                        parts = line.split("Detector: ")
                        if len(parts) > 1:
                            name = parts[1].split()[0] if parts[1] else "Unknown"
                            findings.append({"check": name, "impact": "High", "description": line[:200]})
                return {"findings": findings}, None
        
        # Check stderr for slither output
        if result.stderr:
            findings = []
            for line in result.stderr.split("\n"):
                if "Detector:" in line:
                    parts = line.split("Detector: ")
                    if len(parts) > 1:
                        name = parts[1].split()[0] if parts[1] else "Unknown"
                        findings.append({"check": name, "impact": "High", "description": line[:200]})
            if findings:
                return {"findings": findings}, None
            
        return {"findings": [], "error": "No output"}, None
    except FileNotFoundError:
        return {"findings": [], "error": "slither not installed. Run: pip install slither-analyzer"}, None
    except Exception as e:
        return {"findings": [], "error": str(e)}, None

def generate_report(slither_results):
    """Generate vulnerability report."""
    report = {
        "vulnerabilities": [],
        "slither_findings": slither_results.get("findings", []),
    }
    
    findings = slither_results.get("findings", [])
    if isinstance(findings, list):
        for f in findings[:10]:
            if isinstance(f, dict):
                report["vulnerabilities"].append({
                    "type": f.get("check", "Unknown"),
                    "severity": f.get("impact", "Medium"),
                    "description": f.get("description", "")[:200],
                })
    
    return report

def main():
    parser = argparse.ArgumentParser(description="Slither Audit - Run Slither static analysis on Solidity contracts")
    parser.add_argument("target", help="Path to Solidity file or directory")
    parser.add_argument("--format", choices=["json", "markdown"], default="markdown", help="Output format")
    
    args = parser.parse_args()
    
    target = args.target
    
    # Validate target is a local path
    if not os.path.exists(target):
        print(f"Error: {target} does not exist")
        sys.exit(1)
    
    # Run slither
    slither_results, err = run_slither(target)
    
    if err:
        print(f"Error: {err}")
        sys.exit(1)
    
    # Generate report
    report = generate_report(slither_results)
    
    # Output
    if args.format == "json":
        print(json.dumps(report, indent=2))
    else:
        name = os.path.basename(target)
        print(f"# Audit Report: {name}")
        print(f"**Chain:** local")
        print()
        print("## Vulnerabilities Found")
        
        if report["vulnerabilities"]:
            for v in report["vulnerabilities"]:
                print(f"- **{v['type']}** ({v['severity']})")
                desc = v.get("description", "")
                if desc:
                    print(f"  {desc[:100]}")
        else:
            print("No critical vulnerabilities found.")
        
        print()
        print(f"## Summary")
        print(f"Found {len(report['slither_findings'])} issues")

if __name__ == "__main__":
    main()
```

