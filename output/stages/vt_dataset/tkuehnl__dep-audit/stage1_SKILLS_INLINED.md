---
name: dep-audit
description: >
  Audit project dependencies for known vulnerabilities (CVEs).
  Supports npm, pip, Cargo, and Go. Zero API keys required.
  Safe-by-default: report-only mode, fix commands require confirmation.
version: 0.1.3
author: Anvil AI
tags: [security, audit, dependencies, cve, supply-chain, discord, discord-v2]
---

# Dependency Audit Skill

Detect and report known vulnerabilities in your project's dependency tree.
Supports **npm**, **pip (Python)**, **Cargo (Rust)**, and **Go** out of the box.
No API keys. No config. Just point it at a project.

## Activation

This skill activates when the user mentions:
- "audit", "vulnerability", "CVE", "dependency check", "supply chain", "security scan"
- Checking dependencies, lockfiles, or packages for issues
- Generating an SBOM (Software Bill of Materials)

## Example Prompts

1. "Audit this project for vulnerabilities"
2. "Check all my repos in ~/projects for known CVEs"
3. "Are there any critical vulnerabilities I should fix right now?"
4. "Generate an SBOM for this project"
5. "What dependencies need updating in this project?"
6. "Audit only the Python dependencies"

## Permissions

```yaml
permissions:
  exec: true          # Required to run audit CLIs
  read: true          # Read lockfiles
  write: on-request   # SBOM generation writes sbom.cdx.json when user asks
  network: true       # Tools fetch advisory DBs
```

## Agent Workflow

Follow this sequence exactly:

### Step 1: Detect

Run the detection script to discover lockfiles and available tools:

```bash
bash <skill_dir>/scripts/detect.sh <target_directory>
```

If no target directory is given, use the current working directory (`.`).

Parse the JSON output. Note which ecosystems have lockfiles and which tools are available.

### Step 2: Audit Each Ecosystem

For each ecosystem detected in Step 1:

- **If the audit tool is available**, run the corresponding script:
  ```bash
  bash <skill_dir>/scripts/audit-npm.sh <directory>
  bash <skill_dir>/scripts/audit-pip.sh <directory>
  bash <skill_dir>/scripts/audit-cargo.sh <directory>
  bash <skill_dir>/scripts/audit-go.sh <directory>
  ```

- **If the tool is missing**, tell the user which tool is needed and the install command from the detect output. Skip that ecosystem and continue with others.

> **Note:** `yarn.lock` and `pnpm-lock.yaml` are detected as `yarn` and `pnpm` ecosystems respectively. Audit support is npm-only in v0.1.x (`package-lock.json`). If only a `yarn.lock` or `pnpm-lock.yaml` is present, inform the user that dedicated yarn/pnpm audit is not yet supported and suggest running `yarn audit` or `pnpm audit` manually.

Each script outputs normalized JSON to stdout.

### Step 3: Aggregate

Pipe or pass all per-ecosystem JSON results to the aggregator:

```bash
bash <skill_dir>/scripts/aggregate.sh <npm_result.json> <pip_result.json> ... 1>unified.json 2>report.md
```

The aggregator outputs unified JSON to **stdout** and a Markdown report to **stderr**.
Capture both: `2>report.md` for the Markdown, `1>unified.json` for the JSON.

### Step 4: Present Results

Show the user the Markdown report from the aggregator. Highlight:
- Total vulnerability count by severity
- Critical and High findings first (these need attention)
- Which ecosystems were scanned vs skipped

If **zero vulnerabilities** found: report "✅ No known vulnerabilities found."
If **no lockfiles** found: report "No lockfiles found in <dir>. This skill works with npm, pip, Cargo, and Go projects."

### Discord v2 Delivery Mode (OpenClaw v2026.2.14+)

When the user is in a Discord channel:

- Send a short first response with totals and only Critical/High findings.
- Keep the first message under ~1200 characters and avoid large Markdown tables up front.
- If Discord components are available, include quick actions:
  - `Show Full Report`
  - `Show Fix Commands`
  - `Generate SBOM`
- If components are unavailable, provide the same options as a numbered list.
- Send long details in short chunks (<=15 lines) to improve readability.

### Step 5: Fix Suggestions (only if user asks)

If the user asks to fix vulnerabilities:

1. List every fix command with the package name, current version, and target version.
2. **Suggest** creating a branch first: `git checkout -b dep-audit-fixes`
3. **Ask for explicit confirmation** before running ANY fix command.
4. Never batch-run fix commands silently.

Example interaction:
```
I found these fix commands:
  1. cd /home/user/project && npm audit fix
  2. pip install requests>=2.31.0

I recommend creating a branch first:
  git checkout -b dep-audit-fixes

Shall I run them? (yes/no)
```

### Step 6: SBOM (only if user asks)

```bash
bash <skill_dir>/scripts/sbom.sh <directory>
```

Report the file location and component count.

## Error Handling

| Situation | Behavior |
|-----------|----------|
| Tool not found | Print which tool is missing + install command. Continue with available tools. |
| Audit tool fails | Capture stderr, report "audit failed for [ecosystem]: [error]". Continue with others. |
| Timeout (>30s per tool) | When `timeout`/`gtimeout` is available, report "audit timed out for [ecosystem], skipping". Continue. |
| Invalid target directory | Report "directory not found or not accessible" and stop that ecosystem scan (do **not** report false "clean"). |
| No lockfiles found | Report "No lockfiles found" + list supported ecosystems. |
| `jq` not available | Detection works without jq. Audit and aggregation **require** jq — install it first. |
| Malformed lockfile | Report parse error for that ecosystem. Continue with others. |

### Aggregation Robustness

- `aggregate.sh` now tolerates mixed inputs (valid results + error objects).
- Invalid input objects are listed under `errors` in unified JSON and rendered in a "Skipped / Error Inputs" Markdown section.
- If no valid ecosystem results are provided, aggregate output sets `status: "error"` instead of crashing.

## Safety

- **Default mode is report-only.** The skill never modifies files unless you explicitly ask for a fix and confirm.
- Audit tools read lockfiles — they do not execute project code.
- Fix commands (`npm audit fix`, `pip install --upgrade`) are printed as suggestions. The agent will ask for confirmation before running them.
- This skill checks known advisory databases (OSV, GitHub Advisory DB, RustSec). It does not detect zero-days or runtime vulnerabilities.
- No data is sent to third-party services beyond what the native audit tools do (they query public advisory databases).
- No telemetry. No tracking. No phone-home.

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## 0.1.3 (2026-02-16)

### Added
- Discord v2 delivery guidance in `SKILL.md` for OpenClaw v2026.2.14+:
  - Compact first response with Critical/High focus
  - Component-style quick actions for follow-up workflows
  - Fallback numbered actions when components are unavailable

### Changed
- README: added "OpenClaw Discord v2 Ready" compatibility section.
- `SKILL.md` metadata tags now include `discord` and `discord-v2`.

## 0.1.2 (2026-02-15)

### Fixed
- **[HIGH]** `audit-npm.sh`: fixed jq compile error when parsing `fixAvailable`
- **[MEDIUM]** Cross-platform timeouts: added `timeout`/`gtimeout` fallback helpers (runs without time caps when unavailable)
- **[LOW]** Added MIT `LICENSE` file
- **[LOW]** Docs: clarified that per-tool time caps require `timeout`/`gtimeout` (Linux/macOS coreutils)

## 0.1.1 (2026-02-14)

### Fixed
- **[HIGH]** `audit-cargo.sh`: CVSS parser was extracting spec version (3.1) instead of actual score — now uses `.advisory.informational` field for honest severity classification
- **[HIGH]** `audit-go.sh`: jq pipeline lost original input after `$osv_db` binding — `.finding` lookup iterated wrong data, causing 0 vulns reported always. Fixed by saving original input as `$all`
- **[HIGH]** Removed false "jq fallback to grep/awk" claim from SKILL.md, README.md, SPEC.md, SECURITY.md — jq is now documented as a hard requirement for audit/aggregation
- **[MEDIUM]** Fixed JSON injection via unescaped `$DIR` in all heredoc fallbacks — now uses `jq --arg` or `json_escape` helper for safe interpolation
- **[MEDIUM]** `audit-pip.sh`: severity was hardcoded to "moderate" — changed to "unknown" with documented limitation; added `unknown` severity to summary counts and aggregate report
- **[MEDIUM]** `detect.sh`: `yarn.lock` and `pnpm-lock.yaml` no longer falsely classified as "npm" — now reported as `yarn` and `pnpm` ecosystems with documented audit limitation
- **[MEDIUM]** SKILL.md: `write: false` permission conflicted with `sbom.sh` — changed to `write: on-request`
- **[MEDIUM]** `aggregate.sh`: no longer hangs on stdin when called with no args — prints usage and exits
- **[LOW]** Removed dead `TEMPLATE_DIR` variable and unused `templates/report.md.tmpl` file
- **[LOW]** SKILL.md Step 3: added stdout/stderr guidance for aggregate.sh output
- **[LOW]** TESTING.md Test 3: fixed placeholder `/path/to/scripts/` → `scripts/`
- **[LOW]** TESTING.md Test 5: aggregate test now captures and validates both JSON and Markdown outputs
- **[LOW]** SECURITY.md: added note about sbom.sh symlink-resolved write path
- **[INFO]** SECURITY.md: corrected "all paths are quoted" claim to reference `jq --arg` usage
- Updated SPEC.md file tree, error handling table, and pip-audit severity documentation

## 0.1.0 (2026-02-14)

### Added
- Initial release
- Detection script: auto-discover lockfiles (npm, pip, Cargo, Go) and available tools
- npm audit script with normalized JSON output
- pip-audit script with normalized JSON output
- cargo audit script with normalized JSON output
- govulncheck script with normalized JSON output
- Aggregation script: merge per-ecosystem results into unified report
- SBOM generation via syft
- Markdown report template
- Safety-first design: report-only default, fix commands require explicit confirmation
- Graceful degradation: missing tools are reported with install instructions, not crashes

### README.md

# dep-audit — Dependency Audit Skill for OpenClaw

**Audit your project's dependencies for known vulnerabilities.** Supports npm, pip, Cargo, and Go. Zero API keys. Safe-by-default.

## Install

```bash
clawhub install dep-audit
```

## What It Does

Point it at a project directory. It detects lockfiles, runs the appropriate ecosystem audit tool, normalizes the output into a unified severity table, and presents actionable findings.

### Supported Ecosystems

| Ecosystem | Lockfiles Detected | Audit Tool |
|-----------|-------------------|------------|
| **Node/npm** | `package-lock.json` | `npm audit` |
| **Yarn** *(detection only)* | `yarn.lock` | `yarn audit` (manual) |
| **pnpm** *(detection only)* | `pnpm-lock.yaml` | `pnpm audit` (manual) |
| **Python** | `requirements.txt`, `Pipfile.lock`, `poetry.lock` | `pip-audit` |
| **Rust** | `Cargo.lock` | `cargo audit` |
| **Go** | `go.sum` | `govulncheck` |

### Features

- **Auto-detect** lockfiles in your project (searches up to 3 levels deep)
- **Unified report** across all ecosystems with severity breakdown
- **Strict path safety** — invalid target directories fail fast (no false "clean" reports)
- **SBOM generation** via `syft` (CycloneDX JSON)
- **Tree scan** — audit all projects under a directory
- **Fix suggestions** with explicit confirmation gate (never auto-modifies)

## OpenClaw Discord v2 Ready

Compatible with OpenClaw Discord channel behavior documented for v2026.2.14+:
- First message focuses on total findings and Critical/High vulnerabilities
- Full detail is sent on demand to avoid noisy channel spam
- Supports component-style follow-ups when available (`Show Full Report`, `Show Fix Commands`, `Generate SBOM`)

## Usage

Just ask:

> "Audit this project for vulnerabilities"
> "Check all my repos in ~/projects for known CVEs"
> "Are there any critical vulnerabilities I should fix right now?"
> "Generate an SBOM for this project"

## Requirements

- **bash** (Linux/macOS)
- **jq** (required for audit and aggregation scripts; detection works without it)
- Optional (recommended): `timeout`/`gtimeout` for per-tool time caps (Linux: `timeout`, macOS with coreutils: `gtimeout`)
- At least one audit tool for your ecosystem:
  - Node: `npm` (pre-installed with Node)
  - Python: `pip-audit` (`pip install pip-audit`)
  - Rust: `cargo-audit` (`cargo install cargo-audit`)
  - Go: `govulncheck` (`go install golang.org/x/vuln/cmd/govulncheck@latest`)

The skill will tell you exactly what's missing and how to install it.

## Safety

- **Report-only by default.** Never modifies files unless you explicitly ask and confirm.
- Audit tools read lockfiles — they don't execute your project code.
- Fix commands are printed as suggestions; the agent asks for confirmation before running any.
- No telemetry. No tracking. No phone-home. No API keys.

## More from Anvil AI

This skill is part of the **Anvil AI** open-source skill suite.

| Skill | What it does |
|-------|-------------|
| **[vibe-check](https://clawhub.com/skills/vibe-check)** | AI code quality + security review scorecard. |
| **[prom-query](https://clawhub.com/skills/prom-query)** | Prometheus metrics + alert triage from natural language. |
| **[dep-audit](https://clawhub.com/skills/dep-audit)** | This skill — unified dependency vulnerability auditing |
| **[rug-checker](https://clawhub.com/skills/rug-checker)** | Solana token rug-pull risk analysis |


---

Built by **[Anvil AI](https://anvil-ai.io)**.


## License

MIT

### SECURITY.md

# SECURITY.md — dep-audit Security Model

## What Data This Skill Touches

| Data | Access | Notes |
|------|--------|-------|
| Lockfiles (`package-lock.json`, `requirements.txt`, etc.) | **Read-only** | Parsed to identify packages and versions |
| Advisory databases (OSV, GitHub Advisory DB, RustSec) | **Read-only, network** | Fetched by upstream audit tools, not by this skill directly |
| SBOM output files | **Write** (only when explicitly requested) | Written to project directory as `sbom.cdx.json` |
| Project source code | **Never accessed** | Audit tools read lockfiles only, not source |

## Network Behavior

This skill does **not** make any network requests itself. The underlying audit tools (`npm audit`, `pip-audit`, `cargo audit`, `govulncheck`) each contact their respective advisory databases:

- npm → `registry.npmjs.org` (npm Advisory DB)
- pip-audit → `osv.dev` (Open Source Vulnerability DB)
- cargo audit → `github.com/rustsec/advisory-db`
- govulncheck → `vuln.go.dev`

No data is sent to CacheForge or any third party beyond what these standard tools do.

## Abuse Cases & Mitigations

| Abuse Case | Risk | Mitigation |
|------------|------|------------|
| User asks to "fix everything" → unreviewed package upgrades | **Medium** | Fix commands are never auto-executed. Agent must print commands and get explicit "yes" before running any. |
| Malicious lockfile tricks parser into code execution | **Low** | Scripts use `jq` for JSON parsing, not `eval`. No lockfile content is ever executed. |
| Scanning untrusted directories exposes file paths | **Low** | Paths appear only in the report shown to the user. No external transmission. |
| SBOM written to symlink-resolved path | **Low** | `sbom.sh` resolves symlinks via `cd && pwd`. A symlinked dir could cause writes to the target. Only runs when user explicitly requests SBOM generation. |
| Denial of service via huge monorepo (thousands of lockfiles) | **Low** | Per-tool time caps are enforced when `timeout`/`gtimeout` is available (Linux/macOS coreutils). Tree scans limited to `maxdepth 3`. Users can interrupt long-running scans. |
| Shell injection via directory names with special characters | **Low** | All paths are quoted in scripts. Audit scripts use `jq --arg` for safe JSON interpolation of paths and variables. |

## Input Validation

- **Directory paths:** Validated via `cd "$DIR" && pwd -P` with explicit error handling. Invalid/non-existent paths return hard errors (no fallback to `$HOME`, no false "clean" reports).
- **Lockfile detection:** Only known filenames are matched (`package-lock.json`, etc.) — no glob expansion of user input.
- **JSON parsing:** All output parsing uses `jq` with explicit field access — no `eval`, no `source`, no backtick execution.

## Rate Limiting

Not applicable — this skill runs locally on user request. The upstream advisory databases have their own rate limits (npm: generous; pip-audit/OSV: generous; RustSec: git clone; Go vulncheck: generous).

## What This Skill Does NOT Do

- Does not scan container images or running services
- Does not detect zero-day vulnerabilities
- Does not phone home or send telemetry
- Does not modify any files without explicit user confirmation
- Does not execute project code (only reads lockfiles)
- Does not cache or store vulnerability data between runs

### SPEC.md

# SPEC.md — `dep-audit` (Unified Dependency Audit & CVE Alert Skill)

**Run ID:** scan-0214  
**Date:** 2026-02-14  
**Status:** Approved by ForgeJudge — ready for Builder  

---

## 1. Skill Identity

| Field | Value |
|-------|-------|
| **Name** | dep-audit |
| **Display Name** | Dependency Audit |
| **Version** | 0.1.0 |
| **Description** | Audit your project's dependencies for known vulnerabilities. Supports npm, pip, Cargo, and Go. Zero API keys. Safe-by-default (report-only). |
| **Author** | Anvil AI |
| **Tags** | `security`, `audit`, `dependencies`, `cve`, `supply-chain` |
| **License** | MIT |

---

## 2. What It Does

The agent detects lockfiles in the current directory (or a user-specified tree), runs the appropriate ecosystem audit tool, normalizes the output into a unified severity table, and presents actionable findings. Optionally generates an SBOM.

**Modes:**

| Mode | Trigger | Behavior |
|------|---------|----------|
| **Single-dir audit** | "Audit this project" | Detect lockfiles in `.`, run audits, report |
| **Tree audit** | "Audit all projects in ~/code" | Walk directory tree, find lockfiles, audit each, aggregate |
| **SBOM generation** | "Generate an SBOM" | Run `syft` or `cdxgen`, output CycloneDX JSON |
| **Fix suggestions** | "Fix the critical vulnerabilities" | Print fix commands, **require explicit user confirmation** before executing any |

---

## 3. Supported Ecosystems & Tools

Each ecosystem maps to one CLI tool. The skill auto-detects which are available.

| Ecosystem | Lockfile(s) Detected | Audit CLI | JSON Flag | Install If Missing |
|-----------|---------------------|-----------|-----------|-------------------|
| **Node/npm** | `package-lock.json`, `yarn.lock`, `pnpm-lock.yaml` | `npm audit` | `--json` | Pre-installed with Node |
| **Python** | `requirements.txt`, `Pipfile.lock`, `poetry.lock` | `pip-audit` | `--format json --output -` | `pip install pip-audit` |
| **Rust** | `Cargo.lock` | `cargo audit` | `--json` | `cargo install cargo-audit` |
| **Go** | `go.sum` | `govulncheck` | `-json` | `go install golang.org/x/vuln/cmd/govulncheck@latest` |
| **SBOM** | any of the above | `syft` | `-o cyclonedx-json` | `curl -sSfL https://raw.githubusercontent.com/anchore/syft/main/install.sh \| sh` |

**Docs:**
- npm audit: https://docs.npmjs.com/cli/commands/npm-audit
- pip-audit: https://github.com/pypa/pip-audit
- cargo audit: https://github.com/rustsec/rustsec/tree/main/cargo-audit
- govulncheck: https://pkg.go.dev/golang.org/x/vuln/cmd/govulncheck
- syft: https://github.com/anchore/syft

---

## 4. File Structure

```
dep-audit/
├── SKILL.md              # Skill definition (agent-facing)
├── scripts/
│   ├── detect.sh         # Detect lockfiles + available tools
│   ├── audit-npm.sh      # Run npm audit, output normalized JSON
│   ├── audit-pip.sh      # Run pip-audit, output normalized JSON
│   ├── audit-cargo.sh    # Run cargo audit, output normalized JSON
│   ├── audit-go.sh       # Run govulncheck, output normalized JSON
│   ├── aggregate.sh      # Merge per-ecosystem JSONs → unified report
│   └── sbom.sh           # Generate SBOM via syft
├── SPEC.md               # This file
├── README.md             # ClawHub listing (user-facing)
├── SECURITY.md           # Security model and threat analysis
├── TESTING.md            # Test plan
└── CHANGELOG.md          # Version history
```

---

## 5. SKILL.md Spec

```yaml
---
name: dep-audit
description: >
  Audit project dependencies for known vulnerabilities (CVEs).
  Supports npm, pip, Cargo, and Go. Zero API keys required.
  Safe-by-default: report-only mode, fix commands require confirmation.
version: 0.1.0
author: Anvil AI
tags: [security, audit, dependencies, cve, supply-chain]
---
```

### Activation Triggers

The skill activates when the user:
- Says "audit", "vulnerability", "CVE", "dependency check", "supply chain", "security scan"
- Asks to check dependencies, lockfiles, or packages for issues
- Asks to generate an SBOM

### Example Prompts (include all in SKILL.md)

1. `"Audit this project for vulnerabilities"`
2. `"Check all my repos in ~/projects for known CVEs"`
3. `"Are there any critical vulnerabilities I should fix right now?"`
4. `"Generate an SBOM for this project"`
5. `"What dependencies need updating in this project?"`
6. `"Audit only the Python dependencies"`

### Permissions

```yaml
permissions:
  exec: true          # Required to run audit CLIs
  read: true          # Read lockfiles
  write: on-request   # SBOM generation writes sbom.cdx.json when user asks
  network: true       # Tools fetch advisory DBs
```

### Safety Section (must appear in SKILL.md)

```markdown
## Safety

- **Default mode is report-only.** The skill never modifies files unless you explicitly ask for a fix and confirm.
- Audit tools read lockfiles — they do not execute project code.
- Fix commands (`npm audit fix`, `pip install --upgrade`) are printed as suggestions. The agent will ask for confirmation before running them.
- This skill checks known advisory databases (OSV, GitHub Advisory DB, RustSec). It does not detect zero-days or runtime vulnerabilities.
```

---

## 6. Script Specifications

### 6.1 `scripts/detect.sh`

**Purpose:** Discover lockfiles and available audit tools in a given directory.

**Input:** `$1` = target directory (default `.`)  
**Output:** JSON to stdout

```json
{
  "directory": "/home/user/project",
  "lockfiles": [
    { "ecosystem": "npm", "path": "package-lock.json" },
    { "ecosystem": "python", "path": "requirements.txt" }
  ],
  "tools": {
    "npm": { "available": true, "version": "10.9.2" },
    "pip-audit": { "available": true, "version": "2.7.3" },
    "cargo-audit": { "available": false, "install": "cargo install cargo-audit" },
    "govulncheck": { "available": false, "install": "go install golang.org/x/vuln/cmd/govulncheck@latest" },
    "syft": { "available": false, "install": "curl -sSfL https://raw.githubusercontent.com/anchore/syft/main/install.sh | sh" }
  }
}
```

**Logic:**
1. `find "$dir" -maxdepth 3` for each known lockfile name
2. `command -v` for each tool; if found, capture `--version`
3. Emit JSON (use `jq` if available, else raw `printf`)

### 6.2 `scripts/audit-npm.sh`

**Purpose:** Run `npm audit --json` against a directory containing `package-lock.json`.

**Input:** `$1` = directory containing the lockfile  
**Output:** Normalized JSON to stdout

```json
{
  "ecosystem": "npm",
  "directory": "/home/user/project",
  "scan_time": "2026-02-14T22:30:00Z",
  "summary": { "critical": 1, "high": 3, "moderate": 5, "low": 2, "info": 0, "total": 11 },
  "vulnerabilities": [
    {
      "id": "GHSA-xxxx-yyyy-zzzz",
      "package": "lodash",
      "installed_version": "4.17.15",
      "severity": "critical",
      "title": "Prototype Pollution in lodash",
      "url": "https://github.com/advisories/GHSA-xxxx-yyyy-zzzz",
      "fix_available": true,
      "fix_command": "npm audit fix",
      "patched_version": ">=4.17.21"
    }
  ]
}
```

**Logic:**
1. `cd "$1"` and run `npm audit --json 2>/dev/null`
2. Parse with `jq`: extract `.vulnerabilities | to_entries[]` 
3. Map npm severity levels → normalized `critical|high|moderate|low|info`
4. Compute summary counts
5. Exit 0 always (findings are data, not errors). Store raw exit code in `.exit_code`.

**Timeout:** 30 seconds (`timeout 30 npm audit --json`)

### 6.3 `scripts/audit-pip.sh`

**Purpose:** Run `pip-audit --format json` for Python projects.

**Input:** `$1` = directory  
**Output:** Same normalized JSON schema as npm (ecosystem: "python")

**Logic:**
1. Detect `requirements.txt` vs `Pipfile.lock` vs `poetry.lock`
2. For `requirements.txt`: `pip-audit -r "$1/requirements.txt" --format json --output - 2>/dev/null`
3. For `Pipfile.lock`/`poetry.lock`: `cd "$1" && pip-audit --format json --output - 2>/dev/null`
4. Map pip-audit fields → normalized schema (pip-audit uses `id`, `name`, `version`, `fix_versions`, `description`)
5. Severity mapping: pip-audit does not provide severity natively; severity is set to "unknown". Future: cross-reference OSV API for CVSS scores to map → critical(≥9)/high(≥7)/moderate(≥4)/low(<4)

**Timeout:** 30 seconds

### 6.4 `scripts/audit-cargo.sh`

**Purpose:** Run `cargo audit --json` for Rust projects.

**Input:** `$1` = directory containing `Cargo.lock`  
**Output:** Normalized JSON (ecosystem: "rust")

**Logic:**
1. `cd "$1" && cargo audit --json 2>/dev/null`
2. Parse `.vulnerabilities.list[]` with `jq`
3. Map RustSec advisory fields → normalized schema
4. RustSec provides `informational` vs `vulnerability` kind; only `vulnerability` entries are reported

**Timeout:** 30 seconds

### 6.5 `scripts/audit-go.sh`

**Purpose:** Run `govulncheck -json` for Go projects.

**Input:** `$1` = directory containing `go.sum`  
**Output:** Normalized JSON (ecosystem: "go")

**Logic:**
1. `cd "$1" && govulncheck -json ./... 2>/dev/null`
2. Parse JSON output — govulncheck emits newline-delimited JSON messages
3. Extract `finding` entries with `osv` IDs
4. Map to normalized schema; Go doesn't assign severity levels natively, so derive from CVSS in the OSV entry or default to "moderate"

**Timeout:** 60 seconds (Go analysis is slower)

### 6.6 `scripts/aggregate.sh`

**Purpose:** Merge multiple per-ecosystem JSON files into one unified report.

**Input:** One or more JSON files as arguments, OR `stdin` (newline-delimited JSON)  
**Output:** Unified JSON + Markdown report

```json
{
  "scan_time": "2026-02-14T22:30:00Z",
  "directories_scanned": 1,
  "ecosystems": ["npm", "python"],
  "summary": { "critical": 1, "high": 5, "moderate": 8, "low": 3, "total": 17 },
  "by_ecosystem": [ { "ecosystem": "npm", "summary": { ... }, "vulnerabilities": [...] } ],
  "top_findings": [ ... ]  
}
```

Also generates a Markdown report inline via jq — the agent presents this to the user.

### 6.7 `scripts/sbom.sh`

**Purpose:** Generate a CycloneDX SBOM for the project.

**Input:** `$1` = directory  
**Output:** CycloneDX JSON file at `$1/sbom.cdx.json`, summary to stdout

**Logic:**
1. Check `syft` available; if not, print install instructions and exit 1
2. `syft dir:"$1" -o cyclonedx-json > "$1/sbom.cdx.json"`
3. Print component count and file location to stdout

---

## 7. Agent Workflow (SKILL.md instruction to the agent)

The SKILL.md should instruct the agent to follow this sequence:

```
1. Run scripts/detect.sh <target_dir> to discover lockfiles and tools
2. For each ecosystem found:
   a. If tool is available → run scripts/audit-<ecosystem>.sh <dir>
   b. If tool is missing → note it; suggest install command; skip
3. Run scripts/aggregate.sh on all results
4. Present the Markdown report to the user
5. If user asks for fixes:
   a. List fix commands with package names and versions
   b. Ask for explicit confirmation before running ANY fix command
   c. Suggest "git stash" or "git checkout -b dep-audit-fixes" first
6. If user asks for SBOM:
   a. Run scripts/sbom.sh <dir>
   b. Report file location and component count
```

### Error Handling

- **Tool not found:** Print which tool is missing, provide install command, continue with available tools
- **Audit tool fails:** Capture stderr, report "audit failed for [ecosystem]: [error]", continue with others
- **Timeout:** Report "audit timed out for [ecosystem] (>30s), skipping", continue
- **No lockfiles found:** Report "No lockfiles found in <dir>. This skill works with npm, pip, Cargo, and Go projects."
- **jq not available:** Detection works without jq. Audit and aggregation scripts **require** jq and will exit with an error if it is not installed.

---

## 8. Unified Report Format (Markdown)

```markdown
# 🔒 Dependency Audit Report

**Scanned:** /home/user/project  
**Time:** 2026-02-14 22:30 UTC  
**Ecosystems:** npm, python  

## Summary

| Severity | Count |
|----------|-------|
| 🔴 Critical | 1 |
| 🟠 High | 3 |
| 🟡 Moderate | 5 |
| 🔵 Low | 2 |
| **Total** | **11** |

## Critical & High Findings

| Package | Version | Severity | CVE/Advisory | Fix |
|---------|---------|----------|-------------|-----|
| lodash | 4.17.15 | 🔴 Critical | GHSA-xxxx | `npm audit fix` → ≥4.17.21 |
| requests | 2.28.0 | 🟠 High | PYSEC-2023-xxx | `pip install requests>=2.31.0` |

## All Findings by Ecosystem

### npm (8 findings)
[detailed table]

### python (3 findings)
[detailed table]

---

⚠️ This report covers known vulnerabilities in public advisory databases (OSV, GitHub Advisory DB, RustSec). It does not detect zero-days or runtime security issues.
```

---

## 9. Test Plan

### Test 1: Detection (no audit tools needed)

```bash
# Create a test directory with a lockfile
mkdir -p /tmp/dep-audit-test && cd /tmp/dep-audit-test
echo '{}' > package-lock.json
echo 'requests==2.28.0' > requirements.txt

# Run detection
bash scripts/detect.sh /tmp/dep-audit-test

# Verify: JSON output lists both lockfiles, shows tool availability
```

**Pass criteria:** JSON includes both `npm` and `python` entries in `lockfiles[]`.

### Test 2: npm audit (real project)

```bash
# Clone a known-vulnerable project or create one
mkdir -p /tmp/npm-test && cd /tmp/npm-test
npm init -y
npm install lodash@4.17.15 --save  # Known vulnerable version

# Run audit
bash scripts/audit-npm.sh /tmp/npm-test

# Verify: JSON output contains vulnerabilities with severity levels
```

**Pass criteria:** At least one vulnerability found; JSON schema matches spec; summary counts are correct.

### Test 3: pip-audit (real project)

```bash
mkdir -p /tmp/pip-test && cd /tmp/pip-test
echo 'requests==2.25.0' > requirements.txt

bash scripts/audit-pip.sh /tmp/pip-test
```

**Pass criteria:** Findings include known CVEs for requests 2.25.0.

### Test 4: Aggregation

```bash
# Feed two ecosystem results into aggregate
bash scripts/aggregate.sh npm-results.json pip-results.json

# Verify: unified JSON has correct totals, Markdown report is generated
```

**Pass criteria:** `summary.total` equals sum of per-ecosystem totals. Markdown renders correctly.

### Test 5: Missing tools graceful degradation

```bash
# Rename cargo-audit to simulate absence
bash scripts/detect.sh /tmp/cargo-project
# audit-cargo.sh should report tool missing and exit cleanly
```

**Pass criteria:** No crash; user sees install suggestion; other ecosystems still audited.

### Test 6: Tree scan

```bash
# Create nested structure
mkdir -p /tmp/tree/{project-a,project-b,project-c}
echo '{}' > /tmp/tree/project-a/package-lock.json
echo 'flask==2.0.0' > /tmp/tree/project-b/requirements.txt

# Agent walks tree, finds 2 projects, audits both
```

**Pass criteria:** Report covers both project-a (npm) and project-b (python).

### Test 7: Fix confirmation gate

```
User: "Fix the critical vulnerabilities"
Agent: "I found these fix commands:
  1. cd /home/user/project && npm audit fix
  
  Shall I run them? I recommend creating a branch first:
    git checkout -b dep-audit-fixes
  
  Confirm? (yes/no)"
```

**Pass criteria:** Agent NEVER runs fix commands without explicit "yes" from user.

### Test 8: SBOM generation

```bash
bash scripts/sbom.sh /tmp/npm-test
# Verify: sbom.cdx.json exists, contains components array
```

**Pass criteria:** Valid CycloneDX JSON file produced.

---

## 10. Edge Cases

| Case | Expected Behavior |
|------|-------------------|
| Empty directory (no lockfiles) | "No lockfiles found" message, list supported ecosystems |
| Lockfile present but 0 vulnerabilities | "✅ No known vulnerabilities found" |
| Very large monorepo (100+ lockfiles) | Scan with 4 concurrent audits, 30s timeout each, report partial results |
| No internet access | Report that advisory DB fetch failed, suggest checking connectivity |
| `jq` not installed | Detection works without jq; audit/aggregation require jq and exit with an error |
| Lockfile is malformed/corrupt | Report parse error for that ecosystem, continue with others |
| Mixed ecosystems in one directory | Run all detected auditors, aggregate results |

---

## 11. Build Priorities

### MVP (Day 1) — Ship This

1. `scripts/detect.sh` — lockfile + tool detection
2. `scripts/audit-npm.sh` — npm audit (largest user base)
3. `scripts/audit-pip.sh` — pip-audit (second largest)
4. `scripts/aggregate.sh` — unified report
5. `SKILL.md` — agent instructions + safety section + example prompts
6. `templates/report.md.tmpl` — Markdown report template

### Fast Follow (Day 2)

7. `scripts/audit-cargo.sh` — Rust support
8. `scripts/audit-go.sh` — Go support
9. `scripts/sbom.sh` — SBOM generation
10. Tree-scan support (multi-directory)
11. Fix suggestions with confirmation gate
12. `README.md` + `CHANGELOG.md` for ClawHub listing

---

## 12. Non-Goals (explicitly out of scope)

- **Runtime vulnerability scanning** (e.g., container image scanning) — different tool, different skill
- **License compliance auditing** — adjacent but separate concern
- **Automatic PR creation** — future feature, not MVP
- **Scheduled/cron scanning** — premium tier, not MVP
- **Custom advisory databases** — use public DBs only
- **Windows support** — Linux/macOS only for MVP (bash scripts)

---

## 13. Success Metrics

| Metric | Target | Measurement |
|--------|--------|-------------|
| Stars at 7 days | ≥15 | ClawHub dashboard |
| Stars at 30 days | 80-120 | ClawHub dashboard |
| Install errors reported | <3 issues | GitHub issues |
| Time to first audit (new user) | <60 seconds | Manual test |
| Ecosystems working at launch | ≥2 (npm + pip) | Test suite |

---

*This spec is decision-complete. A Builder agent should be able to implement the full skill from this document alone.*

### TESTING.md

# TESTING.md — dep-audit Test Plan

Run all tests from the `studio/skills/dep-audit/` directory.

## Prerequisites

```bash
# Ensure jq is installed
jq --version    # should output jq-1.6 or later

# Ensure npm is available
npm --version
```

## Test 1: Detection — Empty Directory

```bash
mkdir -p /tmp/dep-audit-test-empty
bash scripts/detect.sh /tmp/dep-audit-test-empty
```

**Expected:** JSON output with `"lockfiles": []` and tool availability listed.

## Test 2: Detection — Multiple Ecosystems

```bash
mkdir -p /tmp/dep-audit-test-multi
echo '{}' > /tmp/dep-audit-test-multi/package-lock.json
echo 'requests==2.28.0' > /tmp/dep-audit-test-multi/requirements.txt

bash scripts/detect.sh /tmp/dep-audit-test-multi
```

**Expected:** JSON `lockfiles` array contains entries for both `npm` and `python`.

**Verify:**
```bash
bash scripts/detect.sh /tmp/dep-audit-test-multi | jq '.lockfiles | length'
# Should output: 2
```

## Test 3: npm Audit — Real Project

```bash
mkdir -p /tmp/dep-audit-test-npm && cd /tmp/dep-audit-test-npm
npm init -y
npm install lodash@4.17.15 --save --package-lock-only 2>/dev/null

bash scripts/audit-npm.sh /tmp/dep-audit-test-npm
```

**Expected:** JSON with `.ecosystem = "npm"`, `.summary.total > 0`, and at least one vulnerability entry.

**Verify:**
```bash
bash scripts/audit-npm.sh /tmp/dep-audit-test-npm | jq '.summary.total'
# Should be > 0
```

## Test 4: pip Audit (if pip-audit installed)

```bash
mkdir -p /tmp/dep-audit-test-pip
echo 'requests==2.25.0' > /tmp/dep-audit-test-pip/requirements.txt

bash scripts/audit-pip.sh /tmp/dep-audit-test-pip
```

**Expected:** JSON with findings for `requests` 2.25.0 (known CVEs).

## Test 5: Aggregation

```bash
# Create two mock result files
cat > /tmp/npm-result.json << 'JSON'
{
  "ecosystem": "npm",
  "directory": "/tmp/project",
  "scan_time": "2026-02-14T22:00:00Z",
  "summary": {"critical":1,"high":2,"moderate":0,"low":1,"info":0,"total":4},
  "vulnerabilities": [
    {"id":"GHSA-0001","package":"lodash","installed_version":"4.17.15","severity":"critical","title":"Prototype Pollution","url":"https://example.com","fix_available":true,"fix_command":"npm audit fix","patched_version":">=4.17.21"}
  ]
}
JSON

cat > /tmp/pip-result.json << 'JSON'
{
  "ecosystem": "python",
  "directory": "/tmp/project",
  "scan_time": "2026-02-14T22:00:00Z",
  "summary": {"critical":0,"high":1,"moderate":1,"low":0,"info":0,"total":2},
  "vulnerabilities": [
    {"id":"PYSEC-2023-001","package":"requests","installed_version":"2.25.0","severity":"high","title":"Unintended Proxy","url":"https://osv.dev","fix_available":true,"fix_command":"pip install requests>=2.31.0","patched_version":"2.31.0"}
  ]
}
JSON

bash scripts/aggregate.sh /tmp/npm-result.json /tmp/pip-result.json 1>/tmp/unified.json 2>/tmp/report.md
```

**Expected:**
- JSON in `/tmp/unified.json`: `summary.total = 6`, `summary.critical = 1`, `summary.high = 3`
- Markdown report in `/tmp/report.md`

**Verify JSON:**
```bash
jq '.summary.total' /tmp/unified.json
# Should output: 6
```

**Verify Markdown:**
```bash
grep -q "Critical & High Findings" /tmp/report.md && echo "PASS: Markdown has findings table" || echo "FAIL"
grep -q "lodash" /tmp/report.md && echo "PASS: Markdown mentions lodash" || echo "FAIL"
```

## Test 6: Missing Tool / Missing Lockfile Graceful Degradation

```bash
# Rust scan on an empty directory:
# - If cargo-audit is missing, should return "cargo-audit not found"
# - If cargo-audit is installed, should return "Cargo.lock not found"
mkdir -p /tmp/dep-audit-test-rust-empty
bash scripts/audit-cargo.sh /tmp/dep-audit-test-rust-empty
echo "Exit code: $?"
```

**Expected:** JSON error message on stderr, exit code 1. No stack trace or ambiguous success JSON.

## Test 7: No Lockfiles Message

```bash
mkdir -p /tmp/dep-audit-empty
bash scripts/detect.sh /tmp/dep-audit-empty | jq '.lockfiles | length'
# Should output: 0
```

## Test 8: Invalid Directory Must Fail Hard

```bash
bash scripts/audit-npm.sh /path/does/not/exist
echo "Exit code: $?"
```

**Expected:** Exit code 1 and JSON error on stderr:
- contains `"directory not found or not accessible"`
- does **not** output a "0 vulnerabilities" success JSON

## Test 9: Aggregation with Mixed Inputs (Success + Error)

```bash
cat > /tmp/dep-audit-error.json << 'JSON'
{"error":"pip-audit not found","ecosystem":"python","directory":"/tmp/project"}
JSON

bash scripts/aggregate.sh /tmp/npm-result.json /tmp/dep-audit-error.json 1>/tmp/unified-mixed.json 2>/tmp/report-mixed.md
```

**Expected:**
- `/tmp/unified-mixed.json` includes:
  - `status: "ok"` (because one valid ecosystem result exists)
  - `errors` array with the python error object
- `/tmp/report-mixed.md` includes "Skipped / Error Inputs"

## Cleanup

```bash
rm -rf /tmp/dep-audit-test-* /tmp/npm-result.json /tmp/pip-result.json /tmp/dep-audit-error.json /tmp/unified.json /tmp/unified-mixed.json /tmp/report.md /tmp/report-mixed.md /tmp/dep-audit-empty
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tkuehnl",
  "slug": "dep-audit",
  "displayName": "dep-audit",
  "latest": {
    "version": "0.2.1",
    "publishedAt": 1771717194509,
    "commit": "https://github.com/openclaw/skills/commit/f6b1189f69b3b61ddd73c553f0449b926d053412"
  },
  "history": [
    {
      "version": "0.2.0",
      "publishedAt": 1771471491742,
      "commit": "https://github.com/openclaw/skills/commit/5b5b1fce16c7dfff42457ee81aa4c6f7903e98c0"
    },
    {
      "version": "0.1.5",
      "publishedAt": 1771314859500,
      "commit": "https://github.com/openclaw/skills/commit/e8a1a0ae5107a9a0b30b6a62fc38557db24bd5af"
    },
    {
      "version": "0.1.4",
      "publishedAt": 1771229233340,
      "commit": "https://github.com/openclaw/skills/commit/f60dabb1c265f7394d438ccc66548ad24921659a"
    }
  ]
}
```

### scripts/aggregate.sh

```shell
#!/usr/bin/env bash
# aggregate.sh — Merge per-ecosystem audit JSONs into unified report
# Usage: bash aggregate.sh <file1.json> <file2.json> ...
#   or:  cat results/*.json | bash aggregate.sh
# Output: Unified JSON to stdout, Markdown report to stderr

set -euo pipefail

SCAN_TIME="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
INPUT_FILE="$(mktemp)"
trap 'rm -f "$INPUT_FILE"' EXIT

if ! command -v jq >/dev/null 2>&1; then
  echo "ERROR: jq is required for aggregation" >&2
  exit 1
fi

json_error() {
  local msg="$1"
  printf '{"error":"%s"}\n' "$(printf '%s' "$msg" | sed -e 's/\\/\\\\/g' -e 's/"/\\"/g')" >&2
}

# --- Helper: run a command with a timeout when supported ---
run_timeout() {
  local secs="$1"; shift
  if command -v timeout >/dev/null 2>&1; then
    timeout "$secs" "$@"
  elif command -v gtimeout >/dev/null 2>&1; then
    gtimeout "$secs" "$@"
  else
    "$@"
  fi
}

# Collect all input JSONs into a single array file
if [ $# -gt 0 ]; then
  # Files passed as arguments
  if ! jq -s '.' "$@" > "$INPUT_FILE" 2>/dev/null; then
    json_error "Failed to parse one or more input files as JSON"
    exit 1
  fi
elif [ ! -t 0 ]; then
  # Stdin is piped/redirected — read it with a timeout
  if ! run_timeout 15 jq -s '.' > "$INPUT_FILE" 2>/dev/null; then
    json_error "Failed to read valid JSON from stdin (or timed out)"
    exit 1
  fi
else
  echo 'Usage: aggregate.sh <file1.json> [file2.json] ...' >&2
  echo '  or:  cat results/*.json | aggregate.sh' >&2
  json_error "No input files provided"
  exit 1
fi

if ! jq -e 'type == "array"' "$INPUT_FILE" >/dev/null 2>&1; then
  json_error "Aggregated input is not a JSON array"
  exit 1
fi

if [ "$(jq 'length' "$INPUT_FILE")" -eq 0 ]; then
  json_error "No audit results to aggregate"
  exit 1
fi

# Generate unified JSON
UNIFIED="$(jq -r --arg time "$SCAN_TIME" '
  def is_valid_result:
    type == "object"
    and (.ecosystem | type == "string")
    and (.directory | type == "string")
    and (.summary | type == "object")
    and (.vulnerabilities | type == "array");

  def normalized_summary($s; $v):
    {
      critical: ($s.critical // 0),
      high: ($s.high // 0),
      moderate: ($s.moderate // 0),
      low: ($s.low // 0),
      info: ($s.info // 0),
      unknown: ($s.unknown // 0),
      total: ($s.total // ($v | length) // 0)
    };

  . as $all |

  [
    $all[] |
    select(is_valid_result) |
    {
      ecosystem: .ecosystem,
      directory: .directory,
      summary: normalized_summary(.summary; .vulnerabilities),
      vulnerabilities: (.vulnerabilities // [])
    }
  ] as $results |

  [
    $all[] |
    select(is_valid_result | not) |
    {
      ecosystem: (.ecosystem // "unknown"),
      directory: (.directory // null),
      error: (
        if (.error // null) != null
        then (.error | tostring)
        else "Invalid result schema (expected ecosystem,directory,summary,vulnerabilities)"
        end
      )
    }
  ] as $errors |

  {
    scan_time: $time,
    status: (if ($results | length) > 0 then "ok" else "error" end),
    directories_scanned: ([$results[]?.directory] | unique | length),
    ecosystems: ([$results[]?.ecosystem] | unique),
    summary: {
      critical: ([$results[]?.summary.critical] | add // 0),
      high: ([$results[]?.summary.high] | add // 0),
      moderate: ([$results[]?.summary.moderate] | add // 0),
      low: ([$results[]?.summary.low] | add // 0),
      info: ([$results[]?.summary.info] | add // 0),
      unknown: ([$results[]?.summary.unknown] | add // 0),
      total: ([$results[]?.summary.total] | add // 0)
    },
    by_ecosystem: $results,
    top_findings: (
      [$results[]?.vulnerabilities[]?] |
      sort_by(
        if .severity == "critical" then 0
        elif .severity == "high" then 1
        elif .severity == "moderate" then 2
        elif .severity == "low" then 3
        elif .severity == "info" then 4
        elif .severity == "unknown" then 5
        else 6
        end
      ) |
      .[0:10]
    ),
    errors: $errors
  }
' "$INPUT_FILE")"

# Output JSON to stdout
echo "$UNIFIED"

# Generate Markdown report to stderr
echo "$UNIFIED" | jq -r '
  "# 🔒 Dependency Audit Report\n" +
  "**Scanned:** " +
    (if (.by_ecosystem | length) > 0
     then ([.by_ecosystem[].directory] | unique | join(", "))
     else "none"
     end) + "  \n" +
  "**Time:** " + .scan_time + "  \n" +
  "**Status:** " + .status + "  \n" +
  "**Ecosystems:** " +
    (if (.ecosystems | length) > 0 then (.ecosystems | join(", ")) else "none" end) +
  "\n\n" +

  "## Summary\n\n" +
  "| Severity | Count |\n|----------|-------|\n" +
  "| 🔴 Critical | " + (.summary.critical | tostring) + " |\n" +
  "| 🟠 High | " + (.summary.high | tostring) + " |\n" +
  "| 🟡 Moderate | " + (.summary.moderate | tostring) + " |\n" +
  "| 🔵 Low | " + (.summary.low | tostring) + " |\n" +
  "| ⚪ Unknown | " + (.summary.unknown | tostring) + " |\n" +
  "| **Total** | **" + (.summary.total | tostring) + "** |\n\n" +

  (if (.summary.critical + .summary.high) > 0 then
    "## Critical & High Findings\n\n" +
    "| Package | Version | Severity | Advisory | Fix |\n|---------|---------|----------|----------|-----|\n" +
    (
      [.top_findings[] |
        select(.severity == "critical" or .severity == "high") |
        "| " + (.package // "unknown") +
        " | " + (.installed_version // "unknown") +
        " | " + (if .severity == "critical" then "🔴 Critical" else "🟠 High" end) +
        " | " + (.id // "unknown") +
        " | `" + (.fix_command // "manual review") + "` |"
      ] | join("\n")
    ) + "\n\n"
  else
    ""
  end) +

  (if (.errors | length) > 0 then
    "## Skipped / Error Inputs\n\n" +
    (
      [.errors[] |
        "- **" + (.ecosystem | tostring) + "**" +
        (if .directory != null then " (`" + (.directory | tostring) + "`)" else "" end) +
        ": " + (.error | tostring)
      ] | join("\n")
    ) + "\n\n"
  else
    ""
  end) +

  (if (.by_ecosystem | length) > 0 then
    ([.by_ecosystem[] |
      "## " + (.ecosystem | ascii_upcase) + " (" + (.summary.total | tostring) + " findings)\n\n" +
      (if (.vulnerabilities | length) > 0 then
        "| Package | Version | Severity | Advisory |\n|---------|---------|----------|----------|\n" +
        ([.vulnerabilities[] |
          "| " + (.package // "unknown") +
          " | " + (.installed_version // "unknown") +
          " | " + (.severity // "unknown") +
          " | " + (.id // "unknown") + " |"
        ] | join("\n")) + "\n"
      else
        "✅ No known vulnerabilities found.\n"
      end)
    ] | join("\n"))
  else
    "## Results\n\nNo valid ecosystem reports were provided.\n"
  end) +

  "\n---\n⚠️ This report covers known vulnerabilities in public advisory databases. It does not detect zero-days or runtime security issues."
' >&2
```

### scripts/audit-cargo.sh

```shell
#!/usr/bin/env bash
# audit-cargo.sh — Run cargo audit and output normalized JSON
# Usage: bash audit-cargo.sh <directory>
# Output: Normalized JSON to stdout

set -euo pipefail

SCAN_TIME="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
INPUT_DIR="${1:-.}"
DIR=""

json_escape() {
  printf '%s' "$1" | sed -e 's/\\/\\\\/g' -e 's/"/\\"/g'
}

emit_error() {
  local msg="$1"
  local err_dir="${2:-$INPUT_DIR}"
  printf '{"error":"%s","ecosystem":"rust","directory":"%s"}\n' \
    "$(json_escape "$msg")" "$(json_escape "$err_dir")" >&2
}

# --- Helper: run a command with a timeout when supported ---
run_timeout() {
  local secs="$1"; shift
  if command -v timeout >/dev/null 2>&1; then
    timeout "$secs" "$@"
  elif command -v gtimeout >/dev/null 2>&1; then
    gtimeout "$secs" "$@"
  else
    "$@"
  fi
}

if ! DIR="$(cd "$INPUT_DIR" 2>/dev/null && pwd -P)"; then
  emit_error "Directory not found or not accessible: $INPUT_DIR" "$INPUT_DIR"
  exit 1
fi

if ! command -v jq >/dev/null 2>&1; then
  emit_error "jq not found"
  exit 1
fi

if ! command -v cargo >/dev/null 2>&1 || ! cargo audit --help >/dev/null 2>&1; then
  emit_error "cargo-audit not found. Install with: cargo install cargo-audit"
  exit 1
fi

if [ ! -f "$DIR/Cargo.lock" ]; then
  emit_error "Cargo.lock not found in target directory"
  exit 1
fi

RAW=""
AUDIT_RC=0
if RAW=$(cd "$DIR" && run_timeout 30 cargo audit --json 2>/dev/null); then
  AUDIT_RC=0
else
  AUDIT_RC=$?
fi

if [ "$AUDIT_RC" -eq 124 ]; then
  emit_error "cargo audit timed out after 30s"
  exit 1
fi

if [ -z "$RAW" ]; then
  emit_error "cargo audit returned no output"
  exit 1
fi

if ! echo "$RAW" | jq -e 'type == "object"' >/dev/null 2>&1; then
  emit_error "cargo audit returned unexpected JSON format"
  exit 1
fi

jq -r --arg dir "$DIR" --arg time "$SCAN_TIME" '
  # cargo audit JSON: .vulnerabilities.list[] has .advisory and .versions
  [
    (.vulnerabilities.list // [])[] |
    select(.advisory.kind == "vulnerability" or .advisory.kind == null) |
    {
      id: (.advisory.id // "unknown"),
      package: (.advisory.package // "unknown"),
      installed_version: (.package.version // "unknown"),
      severity: (
        # cargo-audit usually provides CVSS vector but not numeric base score.
        # Keep conservative mapping until explicit numeric scoring is added.
        if (.advisory.informational // null) != null then "low"
        elif (.advisory.cvss // null) != null then "moderate"
        else "moderate"
        end
      ),
      title: (.advisory.title // "See advisory"),
      url: (.advisory.url // ("https://rustsec.org/advisories/" + (.advisory.id // "unknown") + ".html")),
      fix_available: ((.versions.patched // []) | length > 0),
      fix_command: (
        if ((.versions.patched // []) | length > 0)
        then "Update " + (.advisory.package // "package") + " to " + (.versions.patched[0] // "latest")
        else "No patched version available"
        end
      ),
      patched_version: ((.versions.patched // []) | join(", "))
    }
  ] as $entries |

  {
    ecosystem: "rust",
    directory: $dir,
    scan_time: $time,
    summary: {
      critical: ([$entries[] | select(.severity == "critical")] | length),
      high: ([$entries[] | select(.severity == "high")] | length),
      moderate: ([$entries[] | select(.severity == "moderate")] | length),
      low: ([$entries[] | select(.severity == "low")] | length),
      info: ([$entries[] | select(.severity == "info")] | length),
      unknown: ([$entries[] | select(.severity == "unknown")] | length),
      total: ($entries | length)
    },
    vulnerabilities: $entries
  }
' <<< "$RAW"
```

### scripts/audit-go.sh

```shell
#!/usr/bin/env bash
# audit-go.sh — Run govulncheck and output normalized JSON
# Usage: bash audit-go.sh <directory>
# Output: Normalized JSON to stdout

set -euo pipefail

SCAN_TIME="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
INPUT_DIR="${1:-.}"
DIR=""
RESULT_FILE="$(mktemp)"
trap 'rm -f "$RESULT_FILE"' EXIT

json_escape() {
  printf '%s' "$1" | sed -e 's/\\/\\\\/g' -e 's/"/\\"/g'
}

emit_error() {
  local msg="$1"
  local err_dir="${2:-$INPUT_DIR}"
  printf '{"error":"%s","ecosystem":"go","directory":"%s"}\n' \
    "$(json_escape "$msg")" "$(json_escape "$err_dir")" >&2
}

# --- Helper: run a command with a timeout when supported ---
run_timeout() {
  local secs="$1"; shift
  if command -v timeout >/dev/null 2>&1; then
    timeout "$secs" "$@"
  elif command -v gtimeout >/dev/null 2>&1; then
    gtimeout "$secs" "$@"
  else
    "$@"
  fi
}

if ! DIR="$(cd "$INPUT_DIR" 2>/dev/null && pwd -P)"; then
  emit_error "Directory not found or not accessible: $INPUT_DIR" "$INPUT_DIR"
  exit 1
fi

if ! command -v govulncheck >/dev/null 2>&1; then
  emit_error "govulncheck not found. Install with: go install golang.org/x/vuln/cmd/govulncheck@latest"
  exit 1
fi

if ! command -v jq >/dev/null 2>&1; then
  emit_error "jq not found"
  exit 1
fi

if [ ! -f "$DIR/go.sum" ]; then
  emit_error "go.sum not found in target directory"
  exit 1
fi

# govulncheck needs a Go project — run from the directory
RAW=""
AUDIT_RC=0
if RAW=$(cd "$DIR" && run_timeout 60 govulncheck -json ./... 2>/dev/null); then
  AUDIT_RC=0
else
  AUDIT_RC=$?
fi

if [ "$AUDIT_RC" -eq 124 ]; then
  emit_error "govulncheck timed out after 60s"
  exit 1
fi

if [ -z "$RAW" ]; then
  emit_error "govulncheck returned no output"
  exit 1
fi

# govulncheck -json emits newline-delimited JSON objects.
# We look for objects with .finding and .osv fields and correlate by OSV ID.
if ! echo "$RAW" | jq -rs --arg dir "$DIR" --arg time "$SCAN_TIME" '
  def norm_severity($osv):
    if (($osv.database_specific.severity // "") | ascii_upcase) == "CRITICAL" then "critical"
    elif (($osv.database_specific.severity // "") | ascii_upcase) == "HIGH" then "high"
    elif (($osv.database_specific.severity // "") | ascii_upcase) == "MODERATE" then "moderate"
    elif (($osv.database_specific.severity // "") | ascii_upcase) == "LOW" then "low"
    elif (($osv.severity // []) | length) > 0 then "moderate"
    else "unknown"
    end;

  . as $all |

  # Collect OSV metadata keyed by ID.
  ([$all[] | select(.osv != null)] | map({(.osv.id): .osv}) | add // {}) as $osv_db |

  # Collect findings and map each to an OSV entry.
  (
    [$all[] | select(.finding != null) | .finding.osv] |
    map(select(. != null and . != "")) |
    unique
  ) as $finding_ids |

  [
    $finding_ids[] as $id |
    ($osv_db[$id] // {}) as $osv |
    {
      id: $id,
      package: ($osv.affected[0].package.name // "unknown"),
      installed_version: "see go.sum",
      severity: norm_severity($osv),
      title: ($osv.summary // "See advisory"),
      url: ("https://pkg.go.dev/vuln/" + $id),
      fix_available: (($osv.affected[0].ranges[0].events // []) | map(select(.fixed != null)) | length > 0),
      fix_command: (
        ($osv.affected[0].ranges[0].events // []) | map(select(.fixed != null)) |
        if length > 0 then
          "go get " + ($osv.affected[0].package.name // "") + "@" + (.[0].fixed // "latest")
        else
          "No fix version available"
        end
      ),
      patched_version: (
        ($osv.affected[0].ranges[0].events // []) |
        map(select(.fixed != null)) |
        map(.fixed) |
        join(", ")
      )
    }
  ] as $entries |

  {
    ecosystem: "go",
    directory: $dir,
    scan_time: $time,
    summary: {
      critical: ([$entries[] | select(.severity == "critical")] | length),
      high: ([$entries[] | select(.severity == "high")] | length),
      moderate: ([$entries[] | select(.severity == "moderate")] | length),
      low: ([$entries[] | select(.severity == "low")] | length),
      info: ([$entries[] | select(.severity == "info")] | length),
      unknown: ([$entries[] | select(.severity == "unknown")] | length),
      total: ($entries | length)
    },
    vulnerabilities: $entries
  }
' > "$RESULT_FILE" 2>/dev/null; then
  emit_error "govulncheck output could not be parsed"
  exit 1
fi

cat "$RESULT_FILE"
```

### scripts/audit-npm.sh

```shell
#!/usr/bin/env bash
# audit-npm.sh — Run npm audit and output normalized JSON
# Usage: bash audit-npm.sh <directory>
# Output: Normalized JSON to stdout

set -euo pipefail

SCAN_TIME="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
INPUT_DIR="${1:-.}"
DIR=""

json_escape() {
  printf '%s' "$1" | sed -e 's/\\/\\\\/g' -e 's/"/\\"/g'
}

emit_error() {
  local msg="$1"
  local err_dir="${2:-$INPUT_DIR}"
  printf '{"error":"%s","ecosystem":"npm","directory":"%s"}\n' \
    "$(json_escape "$msg")" "$(json_escape "$err_dir")" >&2
}

# --- Helper: run a command with a timeout when supported ---
# - Linux usually has `timeout` (coreutils)
# - macOS users may have `gtimeout` (coreutils)
# - If neither exists, run without a time limit (still safe; user can interrupt)
run_timeout() {
  local secs="$1"; shift
  if command -v timeout >/dev/null 2>&1; then
    timeout "$secs" "$@"
  elif command -v gtimeout >/dev/null 2>&1; then
    gtimeout "$secs" "$@"
  else
    "$@"
  fi
}

if ! DIR="$(cd "$INPUT_DIR" 2>/dev/null && pwd -P)"; then
  emit_error "Directory not found or not accessible: $INPUT_DIR" "$INPUT_DIR"
  exit 1
fi

# Check npm available
if ! command -v npm >/dev/null 2>&1; then
  emit_error "npm not found"
  exit 1
fi

# Check if jq is available (required for all JSON output)
if ! command -v jq >/dev/null 2>&1; then
  emit_error "jq not found — cannot parse npm audit output"
  exit 1
fi

# Require npm lockfile for deterministic scanning
if [ ! -f "$DIR/package-lock.json" ]; then
  emit_error "package-lock.json not found in target directory"
  exit 1
fi

# Run npm audit with timeout
RAW=""
AUDIT_RC=0
if RAW=$(cd "$DIR" && run_timeout 30 npm audit --json 2>/dev/null); then
  AUDIT_RC=0
else
  AUDIT_RC=$?
fi

if [ "$AUDIT_RC" -eq 124 ]; then
  emit_error "npm audit timed out after 30s"
  exit 1
fi

if [ -z "$RAW" ]; then
  # npm audit returned nothing — emit explicit failure instead of false "clean"
  emit_error "npm audit returned no output"
  exit 1
fi

# npm returns non-zero when vulnerabilities are found; that's expected.
# Treat explicit npm audit runtime errors as failures.
if echo "$RAW" | jq -e '.error? != null' >/dev/null 2>&1; then
  npm_err=$(echo "$RAW" | jq -r '.error.summary // .error.code // "npm audit failed"')
  emit_error "npm audit failed: $npm_err"
  exit 1
fi

# Parse npm audit JSON output
# npm audit --json v7+ format has .vulnerabilities as object keyed by package.
jq -r --arg dir "$DIR" --arg time "$SCAN_TIME" '
  (.vulnerabilities // {}) as $vulns |

  # Flatten vulnerability object advisories from .via[]
  [
    $vulns | to_entries[] as $pkg |
    ($pkg.value.via // [])[]? |
    select(type == "object") |
    {
      id: ((.url // .source // .name // "unknown") | tostring |
        (if test("^https://github.com/advisories/") then split("/")[-1] else . end)),
      package: $pkg.key,
      installed_version: ($pkg.value.range // "unknown"),
      severity: (.severity // $pkg.value.severity // "unknown"),
      title: ((.title // .name // "Unknown vulnerability") | tostring),
      url: (.url // ""),
      fix_available: (
        if ($pkg.value.fixAvailable | type) == "boolean" then $pkg.value.fixAvailable
        elif ($pkg.value.fixAvailable | type) == "object" then true
        else false
        end
      ),
      fix_command: (
        if ($pkg.value.fixAvailable | type) == "object"
          and ($pkg.value.fixAvailable.name // "") != ""
          and ($pkg.value.fixAvailable.version // "") != ""
        then "npm install " + $pkg.value.fixAvailable.name + "@" + $pkg.value.fixAvailable.version
        elif ($pkg.value.fixAvailable | type) == "boolean" and $pkg.value.fixAvailable == true then
          "npm audit fix"
        elif ($pkg.value.fixAvailable | type) == "object" then
          "npm audit fix"
        else
          "Manual upgrade required"
        end
      ),
      patched_version: (
        if ($pkg.value.fixAvailable | type) == "object" and ($pkg.value.fixAvailable.version // "") != ""
        then $pkg.value.fixAvailable.version
        elif (.range // "") != ""
        then .range
        else "see advisory"
        end
      )
    }
  ] as $object_entries |

  # Fallback entry when npm provides package severity but no advisory object
  [
    $vulns | to_entries[] |
    select((.value.via // []) | all(type != "object")) |
    {
      id: "unknown",
      package: .key,
      installed_version: (.value.range // "unknown"),
      severity: (.value.severity // "unknown"),
      title: "Unknown vulnerability (npm advisory metadata missing)",
      url: "",
      fix_available: (
        if (.value.fixAvailable | type) == "boolean" then .value.fixAvailable
        elif (.value.fixAvailable | type) == "object" then true
        else false
        end
      ),
      fix_command: (
        if (.value.fixAvailable | type) == "object"
          and (.value.fixAvailable.name // "") != ""
          and (.value.fixAvailable.version // "") != ""
        then "npm install " + .value.fixAvailable.name + "@" + .value.fixAvailable.version
        elif (.value.fixAvailable | type) == "boolean" and .value.fixAvailable == true then
          "npm audit fix"
        elif (.value.fixAvailable | type) == "object" then
          "npm audit fix"
        else
          "Manual upgrade required"
        end
      ),
      patched_version: (
        if (.value.fixAvailable | type) == "object" and (.value.fixAvailable.version // "") != ""
        then .value.fixAvailable.version
        else "see advisory"
        end
      )
    }
  ] as $fallback_entries |

  ($object_entries + $fallback_entries | unique_by(.package + "|" + .id + "|" + .title)) as $entries |

  {
    ecosystem: "npm",
    directory: $dir,
    scan_time: $time,
    summary: {
      critical: ([$entries[] | select(.severity == "critical")] | length),
      high: ([$entries[] | select(.severity == "high")] | length),
      moderate: ([$entries[] | select(.severity == "moderate")] | length),
      low: ([$entries[] | select(.severity == "low")] | length),
      info: ([$entries[] | select(.severity == "info")] | length),
      unknown: ([$entries[] | select(.severity == "unknown")] | length),
      total: ($entries | length)
    },
    vulnerabilities: $entries
  }
' <<< "$RAW"
```

### scripts/audit-pip.sh

```shell
#!/usr/bin/env bash
# audit-pip.sh — Run pip-audit and output normalized JSON
# Usage: bash audit-pip.sh <directory>
# Output: Normalized JSON to stdout

set -euo pipefail

SCAN_TIME="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
INPUT_DIR="${1:-.}"
DIR=""

json_escape() {
  printf '%s' "$1" | sed -e 's/\\/\\\\/g' -e 's/"/\\"/g'
}

emit_error() {
  local msg="$1"
  local err_dir="${2:-$INPUT_DIR}"
  printf '{"error":"%s","ecosystem":"python","directory":"%s"}\n' \
    "$(json_escape "$msg")" "$(json_escape "$err_dir")" >&2
}

# --- Helper: run a command with a timeout when supported ---
run_timeout() {
  local secs="$1"; shift
  if command -v timeout >/dev/null 2>&1; then
    timeout "$secs" "$@"
  elif command -v gtimeout >/dev/null 2>&1; then
    gtimeout "$secs" "$@"
  else
    "$@"
  fi
}

if ! DIR="$(cd "$INPUT_DIR" 2>/dev/null && pwd -P)"; then
  emit_error "Directory not found or not accessible: $INPUT_DIR" "$INPUT_DIR"
  exit 1
fi

# Check required binaries
if ! command -v pip-audit >/dev/null 2>&1; then
  emit_error "pip-audit not found. Install with: pip install pip-audit"
  exit 1
fi

if ! command -v jq >/dev/null 2>&1; then
  emit_error "jq not found — cannot parse pip-audit output"
  exit 1
fi

# Detect lockfile type and run pip-audit
RAW=""
AUDIT_RC=0
if [ -f "$DIR/requirements.txt" ]; then
  if RAW=$(run_timeout 30 pip-audit -r "$DIR/requirements.txt" --format json --output - 2>/dev/null); then
    AUDIT_RC=0
  else
    AUDIT_RC=$?
  fi
elif [ -f "$DIR/Pipfile.lock" ] || [ -f "$DIR/poetry.lock" ]; then
  if RAW=$(cd "$DIR" && run_timeout 30 pip-audit --format json --output - 2>/dev/null); then
    AUDIT_RC=0
  else
    AUDIT_RC=$?
  fi
else
  emit_error "No Python lockfile found (requirements.txt, Pipfile.lock, poetry.lock)"
  exit 1
fi

if [ "$AUDIT_RC" -eq 124 ]; then
  emit_error "pip-audit timed out after 30s"
  exit 1
fi

if [ -z "$RAW" ]; then
  emit_error "pip-audit returned no output"
  exit 1
fi

if ! echo "$RAW" | jq -e 'type == "object" and has("dependencies")' >/dev/null 2>&1; then
  emit_error "pip-audit returned unexpected JSON format"
  exit 1
fi

# pip-audit JSON format: { "dependencies": [ ... ] }
# Each entry: { "name": "...", "version": "...", "vulns": [ { "id": "...", "fix_versions": [...], "description": "..." } ] }
jq -r --arg dir "$DIR" --arg time "$SCAN_TIME" '

  # pip-audit does not include severity data natively.
  # Use "unknown" rather than a misleading default.
  # Future improvement: optionally enrich from OSV for CVSS-backed severity.
  def severity_from_id:
    "unknown";

  # Flatten: one entry per vuln per package
  [
    (.dependencies // [])[] |
    select((.vulns // []) | length > 0) |
    .name as $pkg | .version as $ver |
    .vulns[] |
    {
      id: (.id // "unknown"),
      package: $pkg,
      installed_version: ($ver // "unknown"),
      severity: ((.id // "unknown") | severity_from_id),
      title: ((.description // "See advisory for details") | split("\n")[0] | .[0:200]),
      url: ("https://osv.dev/vulnerability/" + (.id // "unknown")),
      fix_available: ((.fix_versions // []) | length > 0),
      fix_command: (if ((.fix_versions // []) | length > 0)
                    then "pip install " + $pkg + ">=" + (.fix_versions[0] // "latest")
                    else "No fix version available"
                    end),
      patched_version: ((.fix_versions // []) | join(", "))
    }
  ] as $entries |

  {
    ecosystem: "python",
    directory: $dir,
    scan_time: $time,
    summary: {
      critical: ([$entries[] | select(.severity == "critical")] | length),
      high: ([$entries[] | select(.severity == "high")] | length),
      moderate: ([$entries[] | select(.severity == "moderate")] | length),
      low: ([$entries[] | select(.severity == "low")] | length),
      info: ([$entries[] | select(.severity == "info")] | length),
      unknown: ([$entries[] | select(.severity == "unknown")] | length),
      total: ($entries | length)
    },
    vulnerabilities: $entries
  }
' <<< "$RAW"
```

### scripts/detect.sh

```shell
#!/usr/bin/env bash
# detect.sh — Discover lockfiles and available audit tools
# Usage: bash detect.sh [target_directory]
# Output: JSON to stdout

set -euo pipefail

INPUT_DIR="${1:-.}"
DIR=""

# --- Helper: escape a string for safe JSON embedding ---
json_escape() {
  printf '%s' "$1" | sed -e 's/\\/\\\\/g' -e 's/"/\\"/g' -e 's/\t/\\t/g' -e 's/$/\\n/g' | tr -d '\n' | sed 's/\\n$//'
}

if ! DIR="$(cd "$INPUT_DIR" 2>/dev/null && pwd -P)"; then
  safe_input="$(json_escape "$INPUT_DIR")"
  printf '{"error":"Directory not found or not accessible","directory":"%s"}\n' "$safe_input" >&2
  exit 1
fi

# --- Helper: check if command exists, get version ---
tool_info() {
  local cmd="$1" version_flag="$2" install_hint="$3"
  if command -v "$cmd" >/dev/null 2>&1; then
    local ver
    local -a version_args
    read -r -a version_args <<< "$version_flag"
    ver=$("$cmd" "${version_args[@]}" 2>/dev/null | head -1 | tr -cd '[:print:]' || echo "unknown")
    ver=$(json_escape "$ver")
    printf '{"available":true,"version":"%s"}' "$ver"
  else
    local hint
    hint=$(json_escape "$install_hint")
    printf '{"available":false,"install":"%s"}' "$hint"
  fi
}

# --- Find lockfiles (maxdepth 3) ---
# Build lockfile array as raw JSON string (no jq dependency)
lockfile_entries=""

add_lockfile() {
  local eco="$1" path="$2"
  local safe_eco safe_path entry
  safe_eco=$(json_escape "$eco")
  safe_path=$(json_escape "$path")
  entry=$(printf '{"ecosystem":"%s","path":"%s"}' "$safe_eco" "$safe_path")
  if [ -n "$lockfile_entries" ]; then
    lockfile_entries="${lockfile_entries},${entry}"
  else
    lockfile_entries="${entry}"
  fi
}

while IFS= read -r -d '' f; do
  base="$(basename "$f")"
  rel="${f#$DIR/}"
  case "$base" in
    package-lock.json) add_lockfile "npm" "$rel" ;;
    yarn.lock)         add_lockfile "yarn" "$rel" ;;
    pnpm-lock.yaml)    add_lockfile "pnpm" "$rel" ;;
    requirements.txt)  add_lockfile "python" "$rel" ;;
    Pipfile.lock)      add_lockfile "python" "$rel" ;;
    poetry.lock)       add_lockfile "python" "$rel" ;;
    Cargo.lock)        add_lockfile "rust" "$rel" ;;
    go.sum)            add_lockfile "go" "$rel" ;;
  esac
done < <(find "$DIR" -maxdepth 3 \( \
  -name "package-lock.json" -o \
  -name "yarn.lock" -o \
  -name "pnpm-lock.yaml" -o \
  -name "requirements.txt" -o \
  -name "Pipfile.lock" -o \
  -name "poetry.lock" -o \
  -name "Cargo.lock" -o \
  -name "go.sum" \
\) -print0 2>/dev/null)

lockfiles="[${lockfile_entries}]"

# --- Check tools ---
npm_info=$(tool_info "npm" "--version" "Pre-installed with Node")
pip_audit_info=$(tool_info "pip-audit" "--version" "pip install pip-audit")
cargo_audit_info=$(tool_info "cargo-audit" "--version" "cargo install cargo-audit")
govulncheck_info=$(tool_info "govulncheck" "-version" "go install golang.org/x/vuln/cmd/govulncheck@latest")
syft_info=$(tool_info "syft" "version" "curl -sSfL https://raw.githubusercontent.com/anchore/syft/main/install.sh | sh")

# --- Output JSON ---
# Use jq for safe interpolation if available, otherwise escaped raw output
if command -v jq >/dev/null 2>&1; then
  jq -n --arg dir "$DIR" \
    --argjson lockfiles "$lockfiles" \
    --argjson npm "$npm_info" \
    --argjson pip_audit "$pip_audit_info" \
    --argjson cargo_audit "$cargo_audit_info" \
    --argjson govulncheck "$govulncheck_info" \
    --argjson syft "$syft_info" \
    '{
      directory: $dir,
      lockfiles: $lockfiles,
      tools: {
        "npm": $npm,
        "pip-audit": $pip_audit,
        "cargo-audit": $cargo_audit,
        "govulncheck": $govulncheck,
        "syft": $syft
      }
    }'
else
  safe_dir=$(json_escape "$DIR")
  cat <<ENDJSON
{
  "directory": "${safe_dir}",
  "lockfiles": $lockfiles,
  "tools": {
    "npm": $npm_info,
    "pip-audit": $pip_audit_info,
    "cargo-audit": $cargo_audit_info,
    "govulncheck": $govulncheck_info,
    "syft": $syft_info
  }
}
ENDJSON
fi
```

### scripts/sbom.sh

```shell
#!/usr/bin/env bash
# sbom.sh — Generate a CycloneDX SBOM for a project
# Usage: bash sbom.sh <directory>
# Output: Creates sbom.cdx.json in the target directory, summary to stdout

set -euo pipefail

INPUT_DIR="${1:-.}"
DIR=""
OUTPUT=""

json_escape() {
  printf '%s' "$1" | sed -e 's/\\/\\\\/g' -e 's/"/\\"/g'
}

emit_error() {
  local msg="$1"
  local err_dir="${2:-$INPUT_DIR}"
  printf '{"error":"%s","directory":"%s"}\n' \
    "$(json_escape "$msg")" "$(json_escape "$err_dir")" >&2
}

# --- Helper: run a command with a timeout when supported ---
run_timeout() {
  local secs="$1"; shift
  if command -v timeout >/dev/null 2>&1; then
    timeout "$secs" "$@"
  elif command -v gtimeout >/dev/null 2>&1; then
    gtimeout "$secs" "$@"
  else
    "$@"
  fi
}

if ! DIR="$(cd "$INPUT_DIR" 2>/dev/null && pwd -P)"; then
  emit_error "Directory not found or not accessible: $INPUT_DIR" "$INPUT_DIR"
  exit 1
fi

OUTPUT="$DIR/sbom.cdx.json"

if ! command -v syft >/dev/null 2>&1; then
  emit_error "syft not found. Install with: curl -sSfL https://raw.githubusercontent.com/anchore/syft/main/install.sh | sh -s -- -b /usr/local/bin" "$DIR"
  exit 1
fi

if ! command -v jq >/dev/null 2>&1; then
  emit_error "jq not found — required for SBOM summary output" "$DIR"
  exit 1
fi

echo "Generating SBOM for $DIR ..." >&2

SBOM_RC=0
if run_timeout 60 syft "dir:$DIR" -o cyclonedx-json > "$OUTPUT" 2>/dev/null; then
  SBOM_RC=0
else
  SBOM_RC=$?
fi

if [ "$SBOM_RC" -eq 124 ]; then
  emit_error "syft timed out after 60s" "$DIR"
  exit 1
fi

if [ "$SBOM_RC" -ne 0 ]; then
  emit_error "syft failed to generate SBOM" "$DIR"
  exit 1
fi

COMPONENT_COUNT=$(jq '.components | length' "$OUTPUT" 2>/dev/null || echo "0")
jq -n --arg file "$OUTPUT" --argjson count "$COMPONENT_COUNT" '{
  status: "success",
  file: $file,
  format: "CycloneDX JSON",
  components: $count
}'

echo "✅ SBOM written to $OUTPUT ($COMPONENT_COUNT components)" >&2
```

