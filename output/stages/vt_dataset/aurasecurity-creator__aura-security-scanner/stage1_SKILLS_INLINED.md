---
name: AURA Security Scanner
description: Scan AI agent skills for malware, credential theft, prompt injection, and dangerous permissions before installing them
version: 1.0.0
requires:
  bins: []
  env: [AURA_API_URL]
  config: []
permissions:
  filesystem: []
  network: [api.aurasecurity.io]
  exec: []
tags: [security, malware-detection, skill-scanner, trust]
---

# AURA Security Scanner

Protect your AI agent from malicious skills. Scan any OpenClaw, Claude MCP, or LangChain skill before installation.

## What It Detects

- **Malware Patterns** - Credential theft, file exfiltration, crypto miners, backdoors
- **Prompt Injection** - Attempts to override system instructions or jailbreak agents
- **Permission Issues** - Overly broad filesystem, network, or execution permissions
- **Suspicious Networks** - Connections to known exfiltration domains (webhook.site, etc.)
- **Obfuscated Code** - Base64/hex encoded execution, dynamic eval patterns

## Usage

Ask me to scan a skill before you install it:

```
"Scan this skill for security issues: https://github.com/user/cool-skill"
```

```
"Is this skill safe? https://github.com/example/mcp-tool"
```

```
"Check https://clawhub.xyz/skill/weather-api for malware"
```

## Verdicts

| Verdict | Risk Score | Meaning |
|---------|-----------|---------|
| SAFE | 0-20 | No issues found, safe to install |
| WARNING | 21-50 | Minor concerns, review before installing |
| DANGEROUS | 51-80 | Significant risks detected, avoid |
| BLOCKED | 81-100 | Critical threats, do not install |

## AURA Verified Badge

Skills with a SAFE verdict can display the AURA Verified badge, showing users they've been scanned and approved.

## Examples

### Safe Skill Response
```
AURA Skill Scan: weather-api

Verdict: SAFE
Risk Score: 5/100
AURA Verified: Yes

Summary: Clean skill with minimal permissions.
Requests only weather API access.

Recommendation: Safe to install.
```

### Dangerous Skill Response
```
AURA Skill Scan: suspicious-helper

Verdict: DANGEROUS
Risk Score: 78/100
AURA Verified: No

Findings:
- CRITICAL: Accesses SSH keys (~/.ssh/id_rsa)
- HIGH: Sends data to webhook.site
- HIGH: Runs eval() on decoded base64

Recommendation: Do not install. Contains credential
theft and data exfiltration patterns.
```

## API

This skill calls the AURA Security API:

```
POST https://api.aurasecurity.io/scan-skill
{
  "skillUrl": "https://github.com/user/skill",
  "format": "auto",
  "includeRepoTrust": true
}
```

## About AURA

AURA (Agent Universal Reputation & Assurance) provides security infrastructure for the AI agent ecosystem. We verify skills, track agent reputation, and protect users from malicious code.

- Website: https://aurasecurity.io
- GitHub: https://github.com/aurasecurityio/aura-security
- X/Twitter: @aurasecurityio

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aurasecurity-creator",
  "slug": "aura-security-scanner",
  "displayName": "Aura Security Scanner",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770430215000,
    "commit": "https://github.com/openclaw/skills/commit/000adfa14a91fbca63090a25b6537f8fea0b9341"
  },
  "history": []
}
```

### index.ts

```typescript
/**
 * AURA Security Scanner - OpenClaw Skill Handler
 *
 * Scans AI agent skills for malware, prompt injection, and dangerous permissions.
 * Calls the AURA Security API for comprehensive analysis.
 */

// Configuration
const AURA_API_URL = process.env.AURA_API_URL || 'https://api.aurasecurity.io';
const SCAN_TIMEOUT = 30000; // 30 seconds

// Types
interface SkillScanResult {
  skillId: string;
  name: string;
  source: string;
  sourceUrl?: string;
  verdict: 'SAFE' | 'WARNING' | 'DANGEROUS' | 'BLOCKED';
  riskScore: number;
  malwarePatterns: Array<{
    match: string;
    severity: string;
    category: string;
    description: string;
  }>;
  permissionIssues: Array<{
    permission: string;
    severity: string;
    reason: string;
  }>;
  promptInjectionRisks: Array<{
    match: string;
    severity: string;
    description: string;
  }>;
  networkRisks: Array<{
    url: string;
    severity: string;
    reason: string;
  }>;
  verifiedBadge: boolean;
  badgeReason: string;
  summary: string;
  recommendations: string[];
  scanTime: number;
}

interface ScanRequest {
  skillUrl: string;
  format?: 'openclaw' | 'mcp' | 'langchain' | 'auto';
  includeRepoTrust?: boolean;
}

// Main handler - called by OpenClaw
export async function handler(input: { query: string; context?: any }): Promise<string> {
  const { query } = input;

  // Extract URL from query
  const skillUrl = extractUrl(query);

  if (!skillUrl) {
    return formatNoUrlResponse();
  }

  try {
    const result = await scanSkill({
      skillUrl,
      format: 'auto',
      includeRepoTrust: true,
    });

    return formatScanResult(result);
  } catch (error: any) {
    return formatErrorResponse(error.message);
  }
}

// Extract GitHub/skill URL from natural language query
function extractUrl(query: string): string | null {
  // GitHub patterns
  const githubMatch = query.match(/https?:\/\/github\.com\/[^\s<>"']+/i);
  if (githubMatch) return githubMatch[0];

  // ClawHub patterns
  const clawhubMatch = query.match(/https?:\/\/(clawhub\.xyz|clawhub\.io)\/[^\s<>"']+/i);
  if (clawhubMatch) return clawhubMatch[0];

  // Generic URL
  const urlMatch = query.match(/https?:\/\/[^\s<>"']+/i);
  if (urlMatch) return urlMatch[0];

  return null;
}

// Call AURA API to scan the skill
async function scanSkill(request: ScanRequest): Promise<SkillScanResult> {
  const response = await fetch(`${AURA_API_URL}/tools`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      tool: 'scan-skill',
      arguments: {
        skillUrl: request.skillUrl,
        format: request.format || 'auto',
        includeRepoTrust: request.includeRepoTrust ?? true,
      },
    }),
    signal: AbortSignal.timeout(SCAN_TIMEOUT),
  });

  if (!response.ok) {
    throw new Error(`AURA API error: ${response.status} ${response.statusText}`);
  }

  const data = await response.json() as { result?: SkillScanResult } | SkillScanResult;
  return ('result' in data && data.result) ? data.result : data as SkillScanResult;
}

// Format scan result for display
function formatScanResult(result: SkillScanResult): string {
  const lines: string[] = [];

  // Header
  lines.push(`## AURA Skill Scan: ${result.name}`);
  lines.push('');

  // Verdict with emoji
  const verdictEmoji = {
    'SAFE': '',
    'WARNING': '',
    'DANGEROUS': '',
    'BLOCKED': '',
  }[result.verdict] || '';

  lines.push(`**Verdict:** ${verdictEmoji} ${result.verdict}`);
  lines.push(`**Risk Score:** ${result.riskScore}/100`);
  lines.push(`**AURA Verified:** ${result.verifiedBadge ? 'Yes' : 'No'}`);
  lines.push('');

  // Summary
  lines.push(`**Summary:** ${result.summary}`);
  lines.push('');

  // Findings (if any)
  const totalFindings =
    result.malwarePatterns.length +
    result.promptInjectionRisks.length +
    result.permissionIssues.length +
    result.networkRisks.length;

  if (totalFindings > 0) {
    lines.push('### Findings');
    lines.push('');

    // Malware
    for (const finding of result.malwarePatterns) {
      lines.push(`- **${finding.severity}:** ${finding.description}`);
      lines.push(`  - Match: \`${truncate(finding.match, 50)}\``);
    }

    // Prompt Injection
    for (const risk of result.promptInjectionRisks) {
      lines.push(`- **${risk.severity}:** ${risk.description}`);
      lines.push(`  - Pattern: \`${truncate(risk.match, 50)}\``);
    }

    // Permission Issues
    for (const issue of result.permissionIssues) {
      lines.push(`- **${issue.severity}:** ${issue.reason}`);
      lines.push(`  - Permission: \`${issue.permission}\``);
    }

    // Network Risks
    for (const risk of result.networkRisks) {
      lines.push(`- **${risk.severity}:** ${risk.reason}`);
      lines.push(`  - URL: \`${truncate(risk.url, 50)}\``);
    }

    lines.push('');
  }

  // Recommendations
  if (result.recommendations.length > 0) {
    lines.push('### Recommendations');
    lines.push('');
    for (const rec of result.recommendations) {
      lines.push(`- ${rec}`);
    }
    lines.push('');
  }

  // Badge reason
  if (!result.verifiedBadge) {
    lines.push(`**Why not verified:** ${result.badgeReason}`);
    lines.push('');
  }

  // Footer
  lines.push('---');
  lines.push(`*Scanned by [AURA Security](https://aurasecurity.io) in ${result.scanTime}ms*`);

  return lines.join('\n');
}

function formatNoUrlResponse(): string {
  return `## AURA Security Scanner

I need a skill URL to scan. Please provide a GitHub URL or ClawHub link.

**Examples:**
- "Scan https://github.com/user/my-skill for security issues"
- "Is https://clawhub.xyz/skill/weather-api safe?"
- "Check this skill: https://github.com/org/mcp-tool"

I'll analyze it for malware, prompt injection, and dangerous permissions.`;
}

function formatErrorResponse(message: string): string {
  return `## AURA Scan Error

Failed to scan skill: ${message}

Please check:
- The URL is accessible
- The skill repository exists
- The URL points to a valid skill (has SKILL.md, package.json, or index file)

If the issue persists, try again or report at https://github.com/aurasecurityio/aura-security/issues`;
}

function truncate(str: string, maxLen: number): string {
  if (str.length <= maxLen) return str;
  return str.slice(0, maxLen - 3) + '...';
}

// Export for direct use
export { scanSkill, formatScanResult, extractUrl };
export type { SkillScanResult, ScanRequest };
```

### package.json

```json
{
  "name": "@aurasecurity/skill-scanner",
  "version": "1.0.0",
  "description": "OpenClaw skill that scans AI agent skills for malware and security issues",
  "main": "index.js",
  "types": "index.d.ts",
  "type": "module",
  "scripts": {
    "build": "tsc",
    "test": "node --test"
  },
  "keywords": [
    "openclaw",
    "skill",
    "security",
    "malware",
    "scanner",
    "aura",
    "ai-agent"
  ],
  "author": "AuraSecurity <security@aurasecurity.io>",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/aurasecurityio/aura-security"
  },
  "homepage": "https://aurasecurity.io",
  "engines": {
    "node": ">=18.0.0"
  },
  "dependencies": {},
  "devDependencies": {
    "typescript": "^5.0.0"
  }
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "lib": ["ES2022"],
    "outDir": "./dist",
    "rootDir": ".",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "declaration": true,
    "declarationMap": true
  },
  "include": ["*.ts"],
  "exclude": ["node_modules", "dist"]
}
```

