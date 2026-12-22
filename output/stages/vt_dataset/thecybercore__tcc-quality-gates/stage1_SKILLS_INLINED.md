# openClaw Skill: Quality Gateways (Generic Web + API Applications)

## Purpose
This skill defines and applies **6 universal quality gateways** for typical application projects that include:
- Backend API services (any stack)
- Web frontends (any stack)
- CI/CD pipelines (any provider)

The gateways are written in **LLM-friendly operational language**: how to **check**, **calculate**, **evaluate**, and **document** results consistently.

This skill is **language-agnostic** and can be used on any repository. It relies on a central configuration file:
- `.defs/quality-gateway-definition.json` (MUST be stored in the repository, not the workspace)

## Non-Negotiable Storage Rules (openClaw)
- The gateway definition file MUST be placed in: `REPO_ROOT/.defs/quality-gateway-definition.json`
- Temporary files MUST go to: `REPO_ROOT/.tmp/quality-gates/` (do not create or delete other workspace directories)
- Reports MUST be written to repository paths defined in the JSON config (default suggested below)

## Inputs
- Repository root path (REPO_ROOT)
- Optional CI artifacts path (if provided by the runtime)
- Optional commit range (for PR-focused evaluation)
- Optional environment notes (target load, environments, risk level)

## Outputs
1. A human-readable report (Markdown)
2. A machine-readable report (JSON) containing raw metrics + per-check scores
3. Evidence references (paths, snippets, CI links if available)

Recommended default output paths (override via JSON config):
- `docs/quality/quality-gate-report.md`
- `docs/quality/quality-gate-report.json`
- Evidence directory: `docs/quality/evidence/`

---

# The 6 Quality Gateways

Each gateway produces:
- **Score**: 0–100
- **Status**: PASS / WARN / FAIL
- **Blocking behavior**: some gateways are “blocking” (FAIL blocks release)

All gateway thresholds and weights come from:
- `.defs/quality-gateway-definition.json`

---

## Gateway 1 — Build & Dependency Health
### Goal
Ensure the system can be built and packaged reliably, and dependencies are manageable and safe to ship.

### What to Check (typical checks)
- CI pipeline status (green on default branch / PR)
- Reproducible build or deterministic packaging indicators
- Dependency freshness (stale/outdated dependencies)
- License policy compliance (allowlist/denylist)
- SBOM presence (if required)

### How to Measure / Calculate
- Boolean checks: PASS=100, FAIL=0
- Ratio checks (e.g., “outdated deps %”): scale 0–100 using thresholds
- Policy checks: hard FAIL if a forbidden license is detected (if enabled)

### Evidence to Collect
- CI job summary (or local build logs)
- Dependency list report output (tool-specific, but keep the report file)
- SBOM artifact path (if present)
- License scan output (if used)

### How to Document
In the report, include:
- Build command/pipeline name
- Artifact identifiers / versions
- Summary of dependency deltas and policy results

---

## Gateway 2 — Automated Testing & Coverage
### Goal
Prove correctness through automated tests and prevent regression.

### What to Check
- Unit tests pass
- Integration/API tests pass (or contract tests)
- E2E/smoke tests pass (for web apps)
- Code coverage meets thresholds (overall + critical components)
- Flaky test rate is controlled (if CI provides retries/flakes)

### How to Measure / Calculate
- Test pass: boolean
- Coverage: numeric percentage
  - Score mapping example:
    - >= target: 100
    - between warn and target: linear 70–99
    - below warn: linear 0–69
- Optional “critical path coverage” gets extra weight

### Evidence to Collect
- Test run outputs (JUnit/TRX/etc.)
- Coverage summary files
- List of failed tests (if any) + links

### How to Document
- Test suites executed
- Coverage numbers (overall + key areas)
- Notes on skipped tests (if allowed) and rationale

---

## Gateway 3 — Security & Supply-Chain
### Goal
Prevent known vulnerabilities, secrets leakage, insecure configs, and supply-chain risks.

### What to Check
- Dependency vulnerabilities (Critical/High/Medium counts)
- Secret scanning results (must be zero leaked secrets)
- Basic secure configuration checks (CSP, TLS, auth boundaries) where applicable
- SAST findings severity counts (if tooling exists)
- Container image scan (if containers exist)

### How to Measure / Calculate
- Vulnerability gating (typical):
  - Critical = 0 required (FAIL otherwise)
  - High = 0 required (or <= allowedHigh)
  - Medium allowed up to a budget (WARN if above warn)
- Secrets: any secret finding => FAIL (blocking)
- Score: start at 100 and subtract penalties by severity and count (config-driven)

### Evidence to Collect
- Vulnerability scan report files
- Secret scan output (including file paths and fingerprint IDs, not actual secrets)
- SAST report snippet/summary

### How to Document
- Severity counts and whether exceptions exist
- Any exception MUST include: reason, owner, expiry date (if your org uses waivers)

---

## Gateway 4 — Performance & Efficiency (API + Web)
### Goal
Ensure the system meets baseline performance and user experience targets.

### What to Check
API (typical):
- p95 latency under target
- Error rate under target
- Throughput meets expected load (if known)

Web (typical):
- Core Web Vitals (LCP, CLS, INP) on a reference device/profile
- Bundle size / asset weight thresholds (optional)

### How to Measure / Calculate
- Latency score:
  - p95 <= target: 100
  - between target and warn: linear 70–99
  - > warn: 0–69 (linear), with hard FAIL if beyond “max”
- Error rate:
  - <= target: 100
  - <= warn: 70–99
  - > warn: 0–69, FAIL if beyond max
- Web vitals:
  - Each metric scored independently; weighted into a single web score

### Evidence to Collect
- Load test or benchmark outputs (k6/JMeter/etc.)
- APM snapshots (if available)
- Lighthouse or Web Vitals report exports

### How to Document
- Test conditions: environment, dataset size, concurrency, device profile
- Key p95 / error rate / vitals values
- Notable regressions vs baseline

---

## Gateway 5 — Maintainability & Code Health
### Goal
Keep the codebase understandable, changeable, and reviewable over time.

### What to Check
- Static analysis quality (lint errors, rule violations)
- Complexity thresholds (cyclomatic complexity, large functions/classes)
- Duplication rate
- “Change risk” signals (hotspots: frequent churn + complexity)
- Documentation coverage for public APIs (e.g., endpoint docs, component docs)

### How to Measure / Calculate
- Issue density: findings per KLOC (or per file for smaller repos)
- Complexity score: percentage of units exceeding complexity threshold
- Duplication: % duplicated lines
- Score: weighted average of normalized sub-scores (config-driven)

### Evidence to Collect
- Static analysis summaries
- Complexity and duplication reports (any tool is fine; store outputs)
- List of top hotspots and why (files + metrics)

### How to Document
- Top 10 problems by impact
- Concrete refactoring suggestions only if asked; otherwise just findings

---

## Gateway 6 — Release Readiness & Operability (Observability + Runbooks)
### Goal
Make sure the system can be operated safely in production.

### What to Check
- Health endpoints exist and are meaningful
- Logging is structured and includes correlation IDs
- Metrics and dashboards exist for key signals (latency, error rate, saturation)
- Alerts configured for SLO breaches / error budget burn (if applicable)
- Runbooks for major failure modes exist (deploy rollback, incident triage)
- Versioning and changelog/release notes exist

### How to Measure / Calculate
Mostly “presence + completeness” scoring:
- Each required artifact is a boolean check
- Optional maturity rubric: 0 (missing), 50 (partial), 100 (complete)
- Blocking if “minimum operability” is not met (config-driven)

### Evidence to Collect
- Paths to runbooks, dashboards-as-code, alert configs
- Sample log/metric/tracing docs
- On-call/ops notes (if present)

### How to Document
- List missing operational artifacts
- Minimum go-live checklist status

---

# Standard Evaluation Algorithm (LLM-Executable)

## Step 1: Load configuration
- Read `REPO_ROOT/.defs/quality-gateway-definition.json`
- Validate it against the schema description (see below)
- If fields are missing, use documented defaults from the JSON

## Step 2: Collect metrics per check
For each gate:
- For each check:
  - Identify data source:
    - Prefer CI artifacts if provided
    - Otherwise use repository files and local commands (if allowed by runtime)
  - Produce a metric value (number/boolean/string) and evidence references

## Step 3: Score each check (0–100)
Use the scoring method defined per check:
- `boolean`: pass => 100, fail => 0
- `threshold_range`: linear scoring between warn and target
- `penalty_by_count`: start at 100 and subtract per issue
- `rubric`: map {missing/partial/complete} to {0/50/100}

## Step 4: Score each gateway
- Compute weighted average of its checks
- Determine gateway status using configured thresholds:
  - Score >= passScore => PASS
  - Score >= warnScore => WARN
  - else => FAIL
- If gateway is marked `blockingOnFail=true`, any FAIL blocks release

## Step 5: Produce reports
Write:
1) Markdown report (human)
2) JSON report (machine)
Include:
- per-gateway score/status
- per-check metrics + evidence paths
- overall score and overall status
- explicit “BLOCKERS” list if any

---

# Report Template (Markdown)
Use this outline in `docs/quality/quality-gate-report.md` unless JSON overrides paths:

## Summary
- Overall Score:
- Overall Status:
- Blocking Failures:
- Date/Commit:

## Gateway Results
| Gateway | Score | Status | Key Metrics | Evidence |
|---|---:|---|---|---|

## Details (per Gateway)
### <Gateway Name>
- Score/Status
- Checks:
  - <Check>: metric=..., score=..., evidence=...
- Notes / Exceptions

---

# quality-gateway-definition.json — JSON Schema Description

The configuration file is a normal JSON document with:

## Root
- `schemaVersion` (string) — version of this config layout
- `projectProfile` (object) — context used for defaults
- `scoring` (object) — global pass/warn thresholds and aggregation rules
- `reporting` (object) — output paths and evidence folder
- `gates` (array) — list of gateway definitions (exactly 6 for this skill)

## projectProfile (object)
- `applicationType` (string) — e.g. `"web_api_and_web"`
- `riskLevel` (string) — `"low"|"medium"|"high"`
- `releaseCadence` (string) — e.g. `"daily"|"weekly"|"monthly"`
- `expectedLoad` (object, optional)
  - `apiRps` (number)
  - `concurrency` (number)

## scoring (object)
- `passScore` (number 0–100)
- `warnScore` (number 0–100)
- `overallAggregation` (string) — `"weighted_average"`
- `blockIfAnyBlockingGateFails` (boolean)

## reporting (object)
- `markdownReportPath` (string, repo-relative)
- `jsonReportPath` (string, repo-relative)
- `evidenceDir` (string, repo-relative)
- `tempDir` (string, repo-relative; MUST be inside `.tmp/quality-gates/`)

## gates (array of objects)
Each gate:
- `id` (string) — stable identifier
- `name` (string)
- `description` (string)
- `weight` (number) — relative importance in overall score
- `blockingOnFail` (boolean)
- `checks` (array)

## checks (array of objects)
Each check:
- `id` (string)
- `name` (string)
- `description` (string)
- `weight` (number)
- `metricType` (string) — `"boolean"|"percentage"|"count"|"duration_ms"|"rubric"`
- `scoringMethod` (string) — `"boolean"|"threshold_range"|"penalty_by_count"|"rubric"`
- `thresholds` (object) — depends on scoringMethod:
  - for `threshold_range`:
    - `target` (number)
    - `warn` (number)
    - `max` (number, optional hard-fail)
    - `direction` (string) — `"higher_is_better"|"lower_is_better"`
  - for `penalty_by_count`:
    - `allowed` (number)
    - `warnAbove` (number)
    - `failAbove` (number)
    - `penaltyPerUnit` (number)
- `evidenceHints` (array of strings) — where to find evidence in a generic repo/CI
- `notes` (string, optional)

---

# Operational Notes
- If a metric cannot be measured, do NOT invent numbers.
  - Mark the check as `"unknown"` in the JSON report and score it using the config’s fallback rule (recommended: treat unknown as WARN with score 70 unless the check is security/secrets, where unknown should be FAIL).
- Always include evidence references (paths or CI artifact names).
- Keep all temp work inside `.tmp/quality-gates/`.

# JSON references
- `templ/quality-gateway-definition-template.json` (template settings file. Can be copied to `REPO_ROOT/.defs/quality-gateway-definition.json` if missing)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "thecybercore",
  "slug": "tcc-quality-gates",
  "displayName": "Generic Quality Gateways for Unattended Agent Development",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771948149645,
    "commit": "https://github.com/openclaw/skills/commit/78440db3f3f793773b45923d2767ce271d82638a"
  },
  "history": []
}
```

### templ/quality-gateway-definition-template.json

```json
{
  "schemaVersion": "1.0",
  "projectProfile": {
    "applicationType": "web_api_and_web",
    "riskLevel": "medium",
    "releaseCadence": "weekly",
    "expectedLoad": {
      "apiRps": 50,
      "concurrency": 100
    }
  },
  "scoring": {
    "passScore": 85,
    "warnScore": 70,
    "overallAggregation": "weighted_average",
    "blockIfAnyBlockingGateFails": true,
    "unknownMetricDefaultScore": 70,
    "unknownMetricSecurityDefaultScore": 0
  },
  "reporting": {
    "markdownReportPath": "docs/quality/quality-gate-report.md",
    "jsonReportPath": "docs/quality/quality-gate-report.json",
    "evidenceDir": "docs/quality/evidence",
    "tempDir": ".tmp/quality-gates"
  },
  "gates": [
    {
      "id": "build_dependency_health",
      "name": "Build & Dependency Health",
      "description": "Build reliability, dependency hygiene, and (optional) SBOM/license policy readiness.",
      "weight": 0.15,
      "blockingOnFail": true,
      "checks": [
        {
          "id": "ci_green",
          "name": "CI pipeline is green",
          "description": "Default branch and/or PR pipeline succeeds with no failed mandatory jobs.",
          "weight": 0.45,
          "metricType": "boolean",
          "scoringMethod": "boolean",
          "thresholds": {},
          "evidenceHints": ["CI job summary", "pipeline status badge", "build logs"]
        },
        {
          "id": "dependency_staleness_ratio",
          "name": "Dependency staleness is controlled",
          "description": "Outdated dependencies ratio is below target; warn when above warn threshold.",
          "weight": 0.35,
          "metricType": "percentage",
          "scoringMethod": "threshold_range",
          "thresholds": {
            "direction": "lower_is_better",
            "target": 10,
            "warn": 20,
            "max": 35
          },
          "evidenceHints": ["dependency report", "package lockfiles", "renovate/dependabot dashboards"]
        },
        {
          "id": "sbom_present_if_required",
          "name": "SBOM present (if required)",
          "description": "If the project ships externally, an SBOM artifact should exist; otherwise may be optional.",
          "weight": 0.2,
          "metricType": "rubric",
          "scoringMethod": "rubric",
          "thresholds": {
            "rubric": {
              "missing": 0,
              "partial": 50,
              "complete": 100
            }
          },
          "evidenceHints": ["sbom file paths", "CI artifact list", "release artifacts"]
        }
      ]
    },
    {
      "id": "automated_testing_coverage",
      "name": "Automated Testing & Coverage",
      "description": "Unit/integration/e2e tests and coverage targets for regression prevention.",
      "weight": 0.2,
      "blockingOnFail": true,
      "checks": [
        {
          "id": "tests_pass",
          "name": "Mandatory test suites pass",
          "description": "Unit + integration (and smoke/e2e if applicable) pass without retries masking failures.",
          "weight": 0.45,
          "metricType": "boolean",
          "scoringMethod": "boolean",
          "thresholds": {},
          "evidenceHints": ["test reports (JUnit/TRX/etc.)", "CI test summary", "failed test list"]
        },
        {
          "id": "coverage_overall",
          "name": "Overall coverage meets baseline",
          "description": "Overall line/statement coverage meets target (typical baseline for web+api).",
          "weight": 0.35,
          "metricType": "percentage",
          "scoringMethod": "threshold_range",
          "thresholds": {
            "direction": "higher_is_better",
            "target": 80,
            "warn": 70,
            "max": 100
          },
          "evidenceHints": ["coverage summary file", "coverage HTML report", "CI coverage step output"]
        },
        {
          "id": "critical_path_coverage",
          "name": "Critical path coverage is adequate",
          "description": "Key flows (auth, payments, core CRUD, critical UI routes) have adequate automated coverage.",
          "weight": 0.2,
          "metricType": "percentage",
          "scoringMethod": "threshold_range",
          "thresholds": {
            "direction": "higher_is_better",
            "target": 70,
            "warn": 60,
            "max": 100
          },
          "evidenceHints": ["test plan mapping", "tagged tests", "route/service criticality list"]
        }
      ]
    },
    {
      "id": "security_supply_chain",
      "name": "Security & Supply-Chain",
      "description": "Vulnerability, secret, and secure configuration posture for shipping safely.",
      "weight": 0.25,
      "blockingOnFail": true,
      "checks": [
        {
          "id": "dependency_vulns_critical_high",
          "name": "No Critical/High dependency vulnerabilities",
          "description": "Critical=0 required. High should be 0 for most projects; allow small exception budgets only if explicitly set.",
          "weight": 0.5,
          "metricType": "count",
          "scoringMethod": "penalty_by_count",
          "thresholds": {
            "allowed": 0,
            "warnAbove": 0,
            "failAbove": 0,
            "penaltyPerUnit": 50
          },
          "evidenceHints": ["dependency vulnerability report", "SCA tool output", "lockfile audit output"]
        },
        {
          "id": "secrets_scan",
          "name": "No leaked secrets in repo/CI artifacts",
          "description": "Any confirmed secret finding is a blocking failure.",
          "weight": 0.35,
          "metricType": "boolean",
          "scoringMethod": "boolean",
          "thresholds": {},
          "evidenceHints": ["secret scan report", "git history scan summary", "CI secret scanning step output"]
        },
        {
          "id": "sast_high_findings",
          "name": "No High severity SAST findings",
          "description": "High severity static security issues should be zero for release.",
          "weight": 0.15,
          "metricType": "count",
          "scoringMethod": "penalty_by_count",
          "thresholds": {
            "allowed": 0,
            "warnAbove": 0,
            "failAbove": 0,
            "penaltyPerUnit": 40
          },
          "evidenceHints": ["SAST summary report", "security pipeline logs"]
        }
      ]
    },
    {
      "id": "performance_efficiency",
      "name": "Performance & Efficiency (API + Web)",
      "description": "Baseline latency, error rates, and core web vitals.",
      "weight": 0.15,
      "blockingOnFail": false,
      "checks": [
        {
          "id": "api_p95_latency_ms",
          "name": "API p95 latency meets target",
          "description": "p95 latency under representative load meets target.",
          "weight": 0.45,
          "metricType": "duration_ms",
          "scoringMethod": "threshold_range",
          "thresholds": {
            "direction": "lower_is_better",
            "target": 300,
            "warn": 500,
            "max": 800
          },
          "evidenceHints": ["load test output", "APM snapshot", "benchmark report"]
        },
        {
          "id": "api_error_rate_percent",
          "name": "API error rate is controlled",
          "description": "5xx + functional error rate stays under target.",
          "weight": 0.25,
          "metricType": "percentage",
          "scoringMethod": "threshold_range",
          "thresholds": {
            "direction": "lower_is_better",
            "target": 1,
            "warn": 2,
            "max": 5
          },
          "evidenceHints": ["load test summary", "APM metrics export"]
        },
        {
          "id": "web_core_web_vitals",
          "name": "Web Core Web Vitals baseline",
          "description": "LCP, CLS, INP meet baseline for typical user experience.",
          "weight": 0.3,
          "metricType": "rubric",
          "scoringMethod": "rubric",
          "thresholds": {
            "rubric": {
              "missing": 0,
              "partial": 50,
              "complete": 100
            }
          },
          "evidenceHints": ["lighthouse report", "web vitals export", "bundle analyzer output"]
        }
      ]
    },
    {
      "id": "maintainability_code_health",
      "name": "Maintainability & Code Health",
      "description": "Static quality, complexity, duplication, hotspots, and API documentation hygiene.",
      "weight": 0.15,
      "blockingOnFail": false,
      "checks": [
        {
          "id": "static_issues_density",
          "name": "Static analysis issue density",
          "description": "Rule violations are below threshold (issues per KLOC or per changed files).",
          "weight": 0.4,
          "metricType": "count",
          "scoringMethod": "penalty_by_count",
          "thresholds": {
            "allowed": 0,
            "warnAbove": 10,
            "failAbove": 25,
            "penaltyPerUnit": 2
          },
          "evidenceHints": ["lint report", "static analysis summary", "CI annotations"]
        },
        {
          "id": "complexity_exceed_ratio",
          "name": "Complexity exceed ratio is controlled",
          "description": "Percentage of functions/classes exceeding complexity threshold stays under target.",
          "weight": 0.35,
          "metricType": "percentage",
          "scoringMethod": "threshold_range",
          "thresholds": {
            "direction": "lower_is_better",
            "target": 5,
            "warn": 10,
            "max": 20
          },
          "evidenceHints": ["complexity report", "hotspot list", "static analysis metrics"]
        },
        {
          "id": "duplication_percent",
          "name": "Duplication is controlled",
          "description": "Duplicated lines percentage below baseline thresholds.",
          "weight": 0.25,
          "metricType": "percentage",
          "scoringMethod": "threshold_range",
          "thresholds": {
            "direction": "lower_is_better",
            "target": 5,
            "warn": 10,
            "max": 15
          },
          "evidenceHints": ["duplication report", "code quality dashboard export"]
        }
      ]
    },
    {
      "id": "release_readiness_operability",
      "name": "Release Readiness & Operability",
      "description": "Minimum operational maturity: health checks, logs/metrics/tracing, runbooks, and release notes.",
      "weight": 0.1,
      "blockingOnFail": true,
      "checks": [
        {
          "id": "health_endpoints",
          "name": "Health endpoints exist and are meaningful",
          "description": "Service exposes meaningful health readiness/liveness and dependencies checks where relevant.",
          "weight": 0.3,
          "metricType": "rubric",
          "scoringMethod": "rubric",
          "thresholds": {
            "rubric": {
              "missing": 0,
              "partial": 50,
              "complete": 100
            }
          },
          "evidenceHints": ["health endpoint docs", "routing config", "ops documentation"]
        },
        {
          "id": "observability_basics",
          "name": "Logs + metrics (and tracing if applicable) are in place",
          "description": "Structured logs, correlation IDs, and key metrics exist with at least basic dashboards/alerts.",
          "weight": 0.45,
          "metricType": "rubric",
          "scoringMethod": "rubric",
          "thresholds": {
            "rubric": {
              "missing": 0,
              "partial": 50,
              "complete": 100
            }
          },
          "evidenceHints": ["logging policy", "dashboard definitions", "alert rules", "telemetry docs"]
        },
        {
          "id": "runbooks_and_release_notes",
          "name": "Runbooks and release notes exist",
          "description": "Operational runbooks and minimal release documentation exist for shipping safely.",
          "weight": 0.25,
          "metricType": "rubric",
          "scoringMethod": "rubric",
          "thresholds": {
            "rubric": {
              "missing": 0,
              "partial": 50,
              "complete": 100
            }
          },
          "evidenceHints": ["runbook docs", "incident guide", "CHANGELOG/release notes"]
        }
      ]
    }
  ]
}
```

