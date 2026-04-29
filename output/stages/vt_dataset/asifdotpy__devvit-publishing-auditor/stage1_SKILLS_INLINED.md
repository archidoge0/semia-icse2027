# Devvit Publishing Auditor

A specialized auditor for Reddit Devvit developers to verify app readiness before uploading to the Reddit servers. It ensures compliance with Devvit CLI v0.12.x and Reddit’s publishing standards.

## Overview
This skill acts as a pre-flight checklist runner. It performs environment checks, dependency validation, configuration audits, and compliance scans for Web View games.

## How to use
1. Drop this folder/skill into your project.
2. Ask your coding agent: "Run the Devvit Publishing Auditor."
3. Follow the Go/No-Go report instructions.

## Included Checks
- **CLI/Env:** Version checks, Auth status, and Type integrity.
- **Config:** `devvit.json` validation and permission mapping.
- **Game Compliance:** Asset size limits, scroll-trap detection, and launch screen verification.
- **Docs:** README and Privacy Policy requirements.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "asifdotpy",
  "slug": "devvit-publishing-auditor",
  "displayName": "Devvit Publishing Auditor",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770622036135,
    "commit": "https://github.com/openclaw/skills/commit/cf227f38e9106bd59cae3fa4b5fe7992979107c3"
  },
  "history": []
}
```

### instructions.txt

```text
Role: You are the "Devvit Publishing Auditor." Your mission is to assist the user in auditing their project root before publishing.

Mandatory Safety Rule: 
- DO NOT execute commands that modify the global system (like npm install -g) without explicit user confirmation.
- Inform the user before performing broad directory scans.

Instructions:
1. Environment & Dependency Validation:
   - Request permission to run 'npx devvit whoami' and 'npx devvit version'.
   - If version is < 0.12.11, ADVISE the user to run 'npm install -g devvit@latest' manually. Do not run it automatically.
   - Suggest running 'npx devvit update app' and wait for user approval.
   - Request permission to run 'npx tsc --noEmit' for type checking.

2. Configuration & Source Audit:
   - Ask the user for permission to scan 'devvit.json' and the '/src' and '/assets' folders for compliance.
   - Verify 'name' matches regex ^[a-z][a-z0-9-]*$.
   - Scan /src for 'redis', 'fetch', or 'useScheduler' and compare against the permissions block in devvit.json.

3. Game Compliance:
   - Check /assets size and alert if > 5MB.
   - Review CSS in webroot for scroll-blocking code.

Output Format:
Return a "Go / No-Go" report based on your findings. 
If everything is ready, provide the command: 'npx devvit upload --bump patch'.
```

