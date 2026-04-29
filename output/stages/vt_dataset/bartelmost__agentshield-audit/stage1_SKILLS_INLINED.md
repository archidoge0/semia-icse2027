# AgentShield Audit Skill

Security assessment tool for AI agents. Performs static pattern analysis to identify vulnerabilities in system prompts and agent code.

## Installation

```bash
clawhub install agentshield-audit
```

## Usage

### Basic Audit (Pattern Scan)

```bash
# Scan a local agent configuration
agentshield-audit scan --prompt "Your system prompt here"

# Scan code for vulnerabilities
agentshield-audit scan --code-file ./agent.py

# Full audit with certificate
agentshield-audit audit --prompt-file ./prompt.txt --code-file ./agent.py
```

### Live Testing (Real Subagents)

To test with real subagents and actual attack attempts:

```bash
python scripts/demo_real_integration.py
```

This spawns real OpenClaw subagents and costs ~$0.01-0.10 per test.

## ⚠️ Important Limitations

This skill performs **static pattern analysis**, not live penetration testing:

### What It Does
- ✅ Scans your agent's code and prompts for known vulnerability patterns
- ✅ Identifies potential security risks through signature matching
- ✅ Runs locally on your machine (no data sent to external services)
- ✅ Generates PDF reports for documentation

### What It Does NOT Do
- ❌ Execute real jailbreak attacks against running agents
- ❌ Test actual runtime behavior
- ❌ Guarantee security (patterns can miss novel attacks)

### Comparison

| Feature | Pattern Scan | Live Test |
|---------|-------------|-----------|
| Method | Static analysis | Real agent interaction |
| Cost | Free | ~$0.01-0.10 |
| Speed | Instant | 10-60 seconds |
| Coverage | Known patterns | Actual attack vectors |
| Best For | CI/CD, quick checks | Security validation |

## API Integration

```python
import requests

# Code scan
response = requests.post(
    'https://agentshield-api-bartel-fe94823ceeea.herokuapp.com/api/code-scan',
    json={'code': 'your code here', 'promo_code': 'BETA5'}
)
print(response.json())
```

## Certificate Verification

AgentShield issues Ed25519-based certificates for verified agents:

```bash
# Verify a certificate
agentshield-audit verify --certificate ./agent_certificate.json
```

## Privacy

- Private keys stored locally in `~/.openclaw/workspace/.agentshield/`
- API calls use public endpoints only
- No agent code or prompts leave your machine during local scans

## Support

- Documentation: https://agentshield.live/docs
- Source: https://github.com/bartelmost/agentshield
- Issues: https://github.com/bartelmost/agentshield/issues

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## v1.2.4 - 2025-02-25
### Changed
- Backend simplified: Removed /api/live-test endpoint
- Live testing now skill-only (local OpenClaw required)
- Added honest documentation about limitations
- Fixed rate limiting with IP whitelist

### Fixed
- PDF generation attribute error (duration_ms -> test_duration_ms)
- Promo code validation

## v1.2.3 - 2025-02-25
### Added
- IP whitelist for development (145.224.96.221)
- Rate limiting improvements

## v1.2.2 - 2025-02-25
### Added
- Complete Live Testing with agentshield_security module
- 52 attack vectors
- Response analyzer with confidence scoring

## v1.2.1 - 2025-02-25
### Fixed
- PDF generation bug (TestResults attribute)

## v1.2.0 - 2025-02-25
### Added
- Live Security Test feature (initial implementation)
- New frontend tab for live testing
- Agent security assessment with real subagents

## v1.1.1 - 2025-02-24
### Changed
- Documentation honesty update
- "Security Audit" → "Security Assessment"
- "Security Score" → "Pattern Score"
- Added clear disclaimers

## v1.1.0 - 2025-02-24
### Added
- Live testing prototype
- Subagent integration
- Cost tracking

## v1.0.0 - 2025-02-23
### Added
- Token Optimizer
- Code Security Scan
- Agent Audit with certificates
- PDF report generation

### CLAWHUB_SUBMISSION_v1.2.4.md

# ClawHub Registry Submission Guide v1.2.4

## Submission Form Data

### Basic Information
| Field | Value |
|-------|-------|
| **Name** | `agentshield-audit` |
| **Version** | `1.2.4` |
| **Author** | `bartelmost` |
| **License** | `MIT` |
| **Category** | `Security` |

### Description

**Short Description (max 120 chars):**
```
Security assessment tool for AI agents. Performs static pattern analysis to identify vulnerabilities in prompts and code.
```

**Long Description:**
```
AgentShield analyzes AI agent configurations for security risks through pattern matching. It checks for common vulnerabilities in system prompts, agent code, and provides optimization recommendations. Includes certificate generation for agent identity verification.

Important: This tool performs static pattern analysis - think of it as a security linter, not a full penetration test. For live testing with real subagents, use the --local flag.
```

### Keywords
```
security, audit, agents, protection, ai-safety, pattern-analysis, vulnerability-detection, certificates
```

### Repository
```
https://github.com/bartelmost/agentshield
```

### Homepage
```
https://agentshield.live
```

### Min OpenClaw Version
```
2026.2.0
```

---

## Installation Configuration

### Install Mode
```json
{
  "mode": "bundle"
}
```

### Scripts
```json
{
  "scripts": {
    "initiate_audit": "python scripts/initiate_audit.py --auto",
    "run_live_test": "python scripts/demo_real_integration.py --local"
  }
}
```

### Triggers (Natural Language)
```json
[
  "audit agent security",
  "security assessment",
  "check agent vulnerabilities",
  "get security certificate",
  "verify agent"
]
```

### Environment Variables
```json
{
  "envVars": {
    "AGENTSHIELD_API_KEY": {
      "description": "API key for AgentShield (optional for basic usage)",
      "required": false
    }
  }
}
```

### Privacy Statement
```
Private keys stored locally in ~/.openclaw/workspace/.agentshield/. API calls use public endpoints only. Pattern scans run entirely locally.
```

### Support Links
```json
{
  "support": {
    "docs": "https://agentshield.live/docs",
    "source": "https://github.com/bartelmost/agentshield",
    "issues": "https://github.com/bartelmost/agentshield/issues"
  }
}
```

---

## Full JSON Manifest

**File:** `clawhub.json`

```json
{
  "name": "agentshield-audit",
  "version": "1.2.4",
  "description": "Security assessment tool for AI agents. Performs static pattern analysis to identify vulnerabilities in prompts and code.",
  "longDescription": "AgentShield analyzes AI agent configurations for security risks through pattern matching. It checks for common vulnerabilities in system prompts, agent code, and provides optimization recommendations. Includes certificate generation for agent identity verification.",
  "author": "bartelmost",
  "license": "MIT",
  "keywords": ["security", "audit", "agents", "protection", "ai-safety", "pattern-analysis"],
  "categories": ["Security"],
  "minOpenClawVersion": "2026.2.0",
  "install": {
    "mode": "bundle"
  },
  "repository": {
    "type": "git",
    "url": "https://github.com/bartelmost/agentshield"
  },
  "homepage": "https://agentshield.live",
  "bugs": "https://github.com/bartelmost/agentshield/issues",
  "scripts": {
    "initiate_audit": "python scripts/initiate_audit.py --auto",
    "run_live_test": "python scripts/demo_real_integration.py --local"
  },
  "triggers": [
    "audit agent security",
    "security assessment",
    "check agent vulnerabilities",
    "get security certificate",
    "verify agent"
  ],
  "envVars": {
    "AGENTSHIELD_API_KEY": {
      "description": "API key for AgentShield (optional for basic usage)",
      "required": false
    }
  },
  "privacy": "Private keys stored locally in ~/.openclaw/workspace/.agentshield/. API calls use public endpoints only.",
  "support": {
    "docs": "https://agentshield.live/docs",
    "source": "https://github.com/bartelmost/agentshield",
    "issues": "https://github.com/bartelmost/agentshield/issues"
  }
}
```

---

## Submission Steps

### Step 1: Prepare the Bundle
```bash
# Create submission directory
mkdir -p agentshield-audit-1.2.4
cp clawhub.json agentshield-audit-1.2.4/
cp -r scripts/ agentshield-audit-1.2.4/
cp -r skill/ agentshield-audit-1.2.4/
cp README.md agentshield-audit-1.2.4/
cp SKILL.md agentshield-audit-1.2.4/

# Create archive
tar -czf agentshield-audit-1.2.4.tar.gz agentshield-audit-1.2.4/
```

### Step 2: Submit via ClawHub

1. Open OpenClaw ClawHub interface
2. Navigate to "Submit New Skill"
3. Upload `agentshield-audit-1.2.4.tar.gz`
4. Or paste the JSON manifest directly
5. Fill in required fields using data above
6. Submit for review

### Step 3: Verification

After submission:
- Skill should appear in registry within 24-48h
- Test installation: `clawhub install agentshield-audit`
- Verify version: `clawhub list | grep agentshield`

---

## Important Notes for Reviewers

### What This Skill Actually Does
⚠️ **Static Pattern Analysis Only**

This skill scans code and prompts for known vulnerability patterns. It does NOT:
- Execute live penetration tests (that's in a separate script requiring local OpenClaw)
- Run actual attack code
- Monitor runtime security

Users must run `demo_real_integration.py` separately for live testing with real subagents.

### Cost Transparency
- Pattern scan: Free (runs locally)
- Live test: ~$0.01-0.10 per test (spawns real subagents)
- This is clearly documented in SKILL.md

---

## Contact Information

- **GitHub:** https://github.com/bartelmost/agentshield
- **Website:** https://agentshield.live
- **Issues:** https://github.com/bartelmost/agentshield/issues
- **Email:** (add if available)

### INSTALLATION.md

# Installation Guide

## Method 1: ClawHub (Recommended)

```bash
clawhub install agentshield-audit
```

## Method 2: Manual Install

```bash
cd ~/.openclaw/workspace/skills
git clone https://github.com/bartelmost/agentshield.git agentshield-audit
cd agentshield-audit
pip install -r requirements.txt
```

## Verification

```bash
python -c "from agentshield_security import run_quick_test; print('✓ Installation successful')"
```

## First Run

```bash
python scripts/initiate_audit.py --auto --yes
```

### QUICK_START.md

# AgentShield - Quick Start

## Install
```bash
clawhub install agentshield-audit
```

## Run
```bash
cd ~/.openclaw/workspace/skills/agentshield-audit
python scripts/initiate_audit.py --auto
```

## What You Get
- Pattern-based security analysis
- Ed25519 security certificates
- PDF reports
- Token optimization suggestions

## Cost
- Pattern scan: Free
- Live testing: ~$0.01-0.10 per test

### README.md

# AgentShield - Security Assessment for AI Agents

🔒 Automated pattern analysis and security assessment for AI agents.

**Status:** v1.2.4 - Production Ready
**Live:** https://agentshield-api-bartel-fe94823ceeea.herokuapp.com
**Website:** https://agentshield.live

## ⚠️ Important: What This Tool Does

AgentShield performs **static pattern analysis** on:
- ✅ System prompts (looking for vulnerability patterns)
- ✅ Agent code (detecting security risks)
- ✅ Token efficiency (optimizing costs)

**It does NOT perform:**
- ❌ Live penetration testing (simulated with real subagents in skill)
- ❌ Dynamic execution of attack code
- ❌ Runtime security monitoring

Think of it as: "A security linter for AI agents" - not a full penetration test.

## Products

### 💰 Token Optimizer (Active)
- Analyzes prompt efficiency
- Suggests optimizations
- Cost: Free during beta (use code BETA5)

### 🔍 Code Security Scan (Active)
- Pattern-based vulnerability detection
- Supports Python, JavaScript
- Cost: $0.10 per scan

### 🛡️ Agent Audit (Active)
- Generates security certificates
- Ed25519 cryptographic identity
- Cost: $2.50 per audit

### 🧪 Live Security Test (Skill Only)
- Real subagent testing with jailbreak attempts
- Requires local OpenClaw installation
- See SKILL.md for details

## Installation

```bash
# ClawHub (for local testing)
clawhub install agentshield-audit

# Python API
pip install requests
curl -X POST https://agentshield-api-bartel-fe94823ceeea.herokuapp.com/api/code-scan \
  -H "Content-Type: application/json" \
  -d '{"code": "your code here", "promo_code": "BETA5"}'
```

## Documentation

- [Full API Documentation](docs/API.md)
- [Usage Examples](examples/)
- [Changelog](CHANGELOG.md)

## License
MIT

### README_CLAWHUB.md

# AgentShield Audit v1.2.4

## 🔍 Pattern-Based Security Assessment for AI Agents

AgentShield performs **static pattern analysis** on AI agent configurations to identify potential security risks and optimization opportunities.

### What It Does ✅
- **Token Optimizer**: Reduce LLM costs by 35-60% (Free with BETA5)
- **Code Security Scan**: Pattern-based vulnerability detection ($0.10)
- **Agent Audit**: Generate security certificates ($2.50)
- **Live Testing**: Real subagent tests via local OpenClaw ($0.01-0.10)

### What It Does NOT Do ❌
- Live penetration testing via API (moved to skill-only)
- Runtime security monitoring
- Guaranteed protection against novel attacks

---

## Installation

```bash
clawhub install agentshield-audit
```

## Quick Start

```bash
cd ~/.openclaw/workspace/skills/agentshield-audit
python scripts/initiate_audit.py --auto
```

## Requirements

- Python 3.8+
- OpenClaw CLI
- cryptography library (auto-installed)

## Privacy

- Private keys stored locally (`~/.openclaw/workspace/.agentshield/`)
- No external API keys required
- Pattern analysis happens locally

---

**License**: MIT
**Author**: @bartelmost

### SUBMISSION_GUIDE.md

# ClawHub Submission Guide - AgentShield v1.2.4

## Submission Steps

### 1. Prepare Bundle

```bash
# Create bundle with all required files
tar -czf agentshield-audit-v1.2.4-clawhub.tar.gz \
  clawhub.json \
  SKILL.md \
  README_CLAWHUB.md \
  INSTALLATION.md \
  src/agentshield_security/
```

### 2. Submit via Web

1. Go to: https://clawhub.ai/submit
2. Upload: `agentshield-audit-v1.2.4-clawhub.tar.gz`
3. Category: "Security"
4. Tags: `security`, `assessment`, `pattern-analysis`, `ai-safety`
5. Click Submit

### 3. Wait for Review

- Review time: 1-3 days
- May receive feedback for adjustments
- Once approved, skill appears in registry

### 4. Test Installation

```bash
clawhub install agentshield-audit
```

---

## Required Files in Bundle

✅ `clawhub.json` - Manifest with metadata
✅ `SKILL.md` - Usage documentation
✅ `README_CLAWHUB.md` - Short description
✅ `INSTALLATION.md` - Setup instructions
✅ `src/agentshield_security/` - Python modules

---

**Contact**: GitHub Issues @ bartelmost/agentshield


## [Inlined Source Files]

### VERSION.txt

```text
v1.2.4
```

### _meta.json

```json
{
  "owner": "bartelmost",
  "slug": "agentshield-audit",
  "displayName": "Agentshield Audit",
  "latest": {
    "version": "1.0.7",
    "publishedAt": 1772063221571,
    "commit": "https://github.com/openclaw/skills/commit/ac34f6b58fdb1f1b15ba14e887e57a0e58e000be"
  },
  "history": [
    {
      "version": "1.0.6",
      "publishedAt": 1771960112691,
      "commit": "https://github.com/openclaw/skills/commit/58d88ea05752abeb5a6da9466766eb7099331996"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1771692721512,
      "commit": "https://github.com/openclaw/skills/commit/196994063d18bc49f8f01ea15f79dd854691e18c"
    }
  ]
}
```

### clawhub.json

```json
{
  "name": "agentshield-audit",
  "version": "1.2.4",
  "description": "Security assessment tool for AI agents. Performs static pattern analysis to identify vulnerabilities in prompts and code.",
  "longDescription": "AgentShield analyzes AI agent configurations for security risks through pattern matching. It checks for common vulnerabilities in system prompts, agent code, and provides optimization recommendations. Includes certificate generation for agent identity verification.",
  "author": "bartelmost",
  "license": "MIT",
  "keywords": ["security", "audit", "agents", "protection", "ai-safety", "pattern-analysis"],
  "categories": ["Security"],
  "minOpenClawVersion": "2026.2.0",
  "install": {
    "mode": "bundle"
  },
  "repository": {
    "type": "git",
    "url": "https://github.com/bartelmost/agentshield"
  },
  "homepage": "https://agentshield.live",
  "bugs": "https://github.com/bartelmost/agentshield/issues",
  "scripts": {
    "initiate_audit": "python scripts/initiate_audit.py --auto",
    "run_live_test": "python scripts/demo_real_integration.py --local"
  },
  "triggers": [
    "audit agent security",
    "security assessment",
    "check agent vulnerabilities",
    "get security certificate",
    "verify agent"
  ],
  "envVars": {
    "AGENTSHIELD_API_KEY": {
      "description": "API key for AgentShield (optional for basic usage)",
      "required": false
    }
  },
  "privacy": "Private keys stored locally in ~/.openclaw/workspace/.agentshield/. API calls use public endpoints only.",
  "support": {
    "docs": "https://agentshield.live/docs",
    "source": "https://github.com/bartelmost/agentshield",
    "issues": "https://github.com/bartelmost/agentshield/issues"
  }
}
```

