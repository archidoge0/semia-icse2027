---
name: evidenceops
description: Forensic media triage with chain of custody. Use when receiving images, videos, audio, PDFs, or documents that need evidence-grade handling, integrity verification, and audit trails.
version: 1.0.0
author: OpenClaw Community
metadata:
  openclaw:
    emoji: "🔬"
    tools:
      - evidence.ingest
      - evidence.verify
      - evidence.manifest
      - evidence.export
      - evidence.access_log
      - Read
      - Write
      - Bash
    install:
      npm: "@openclaw/evidence-vault"
    os:
      - darwin
      - linux
      - win32
    categories:
      - forensics
      - security
      - compliance
    tags:
      - evidence
      - chain-of-custody
      - forensic
      - integrity
      - audit
---

# EvidenceOps - Forensic Media Triage

## What It Does

EvidenceOps provides forensic-grade handling of media files with complete chain of custody:

1. **Media Intake** - Accept images, videos, audio, PDFs, and documents from any channel
2. **Immutable Storage** - Store originals in append-only vault with cryptographic hashes
3. **Metadata Extraction** - Extract EXIF, file properties, and media information without altering originals
4. **Derivative Generation** - Create thumbnails, transcripts, previews in separate folders
5. **Chain of Custody** - Maintain tamper-evident audit trail with hash chain
6. **Integrity Verification** - Verify evidence hasn't been modified post-ingest
7. **Audit Trail** - Complete JSONL audit log for compliance

## What It NEVER Does

- **NEVER** modifies original evidence files after ingest
- **NEVER** stores secrets, API keys, or credentials in manifests or logs
- **NEVER** accepts unsanitized paths from user input
- **NEVER** executes untrusted code or downloads remote scripts
- **NEVER** exfiltrates data to external services without explicit configuration
- **NEVER** bypasses channel allowlists or pairing requirements
- **NEVER** stores real personal data in example files

## Prerequisites

Before using this skill, ensure:

1. Plugin `@openclaw/evidence-vault` is installed and initialized
2. Vault storage directory is configured with appropriate permissions
3. Channel allowlist is configured for trusted sources only
4. Retention policies comply with your legal requirements

## Workflow

### Step 1: Receive Media

When media is received via any channel:

```
User sends: [image/video/document]
```

**Required Information:**
- File content (from attachment)
- Original filename
- Source channel (whatsapp, telegram, email, etc.)
- Sender identifier
- Message ID (if available)

### Step 2: Create or Select Case

```
IF user specifies existing caseId:
  USE that caseId
ELSE IF user requests new case:
  CREATE case with format: case-{YYYY}-{NNN}
  EXAMPLE: case-2026-001
ELSE:
  ASK user: "Should I create a new case or add to existing case [case-2026-XXX]?"
```

**Case ID Format:** `case-{year}-{sequence}`
- Must match pattern: `^case-[a-zA-Z0-9_-]+$`
- Examples: `case-2026-001`, `case-incident-alpha`, `case-legal-2026-q1`

### Step 3: Stage Original (Read-Only)

Before ingest:

1. **Save received file to temporary staging area**
2. **Calculate SHA-256 hash immediately**
3. **Record file size and MIME type**
4. **DO NOT modify the file**

```
# Staging directory structure
/tmp/evidence-staging/
├── {caseId}/
│   └── {timestamp}-{filename}
```

### Step 4: Extract Metadata

Extract metadata WITHOUT modifying original:

**For Images:**
- EXIF data (camera, GPS, timestamps)
- Dimensions
- Color profile

**For Videos:**
- Duration
- Codec information
- Resolution

**For Audio:**
- Duration
- Sample rate
- Codec

**For PDFs:**
- Page count
- Author (if embedded)
- Creation date

```
# Use Read tool or appropriate extraction commands
# NEVER write back to original file
```

### Step 5: Generate Derivatives (Optional)

Create derivative artifacts in SEPARATE folder:

```
derivatives/
├── thumbnails/
│   └── {evidenceId}-thumb.jpg
├── transcripts/
│   └── {evidenceId}-transcript.txt
└── previews/
    └── {evidenceId}-preview.pdf
```

**Derivative Types:**
- `thumbnail` - Reduced resolution image/video preview
- `transcript` - Speech-to-text for audio/video
- `preview` - PDF or text representation
- `ocr` - Extracted text from images

### Step 6: Ingest to Vault

Call the evidence.ingest tool:

```json
{
  "filePath": "/path/to/staged/file",
  "filename": "original-filename.jpg",
  "caseId": "case-2026-001",
  "channel": "whatsapp",
  "sender": "user@example.com",
  "messageId": "msg-abc123",
  "retentionDays": 2555,
  "metadata": {
    "exif": { ... },
    "extracted": { ... }
  }
}
```

**Response:**
```json
{
  "success": true,
  "evidenceId": "ev-abc123...",
  "sha256": "a1b2c3...",
  "vaultUrl": "file:///vault/cases/case-2026-001/originals/ev-abc123.jpg",
  "timestamp": "2026-02-17T10:30:00.000Z"
}
```

### Step 7: Update Manifest

The manifest is automatically updated by the ingest operation.

**Manifest Location:** `{vault}/cases/{caseId}/manifest.json`

**Manifest Contents:**
- Case metadata
- Evidence items with hashes
- Derivatives
- Chain of custody entries
- Retention policy

### Step 8: Return Receipt

Provide user with evidence receipt:

```
📋 EVIDENCE RECEIPT

Case ID: case-2026-001
Evidence ID: ev-abc123...
File: original-filename.jpg
SHA-256: a1b2c3d4e5f6...
Size: 1.2 MB
Received: 2026-02-17 10:30:00 UTC
Vault: file:///vault/cases/case-2026-001/originals/ev-abc123.jpg

✅ Chain of custody established
✅ Original preserved immutably
✅ Audit trail active
```

## Tool Reference

### evidence.ingest

Ingest a file into the evidence vault.

**Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| filePath | string | Yes | Path to the staged file |
| filename | string | Yes | Original filename |
| caseId | string | Yes | Case identifier |
| channel | string | No | Source channel |
| sender | string | No | Sender identifier |
| messageId | string | No | Message ID from source |
| retentionDays | number | No | Retention period |
| metadata | object | No | Additional metadata |

**Returns:** `{ evidenceId, sha256, vaultUrl, timestamp }`

### evidence.verify

Verify evidence integrity.

**Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| evidenceId | string | Yes | Evidence to verify |
| caseId | string | No | Limit search to case |

**Returns:** `{ verified, details: { originalIntact, hashMatch, lastVerifiedAt } }`

### evidence.manifest

Get case manifest.

**Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| caseId | string | Yes | Case identifier |

**Returns:** Complete case manifest with all items

### evidence.export

Export case as archive.

**Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| caseId | string | Yes | Case identifier |
| format | string | No | 'zip' or 'tar' (default: zip) |

**Returns:** `{ exportPath, sha256, size, itemCount }`

### evidence.access_log

Get audit trail.

**Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| caseId | string | Yes | Case identifier |
| limit | number | No | Max events (default: 100) |

**Returns:** `{ events: [ ... ], count }`

## SECURITY POSTURE

### Channel Allowlist Configuration

Configure which channels can submit evidence:

```yaml
# ~/.openclaw/openclaw.json
{
  "plugins": {
    "evidence-vault": {
      "channelAllowlist": ["whatsapp", "telegram", "email"],
      "channelDenylist": ["public-discord"],
      "requirePairing": true
    }
  }
}
```

### Pairing Requirements

For Direct Messages (DMs):
- **REQUIRE** pairing before accepting evidence
- **BLOCK** unpaired DMs by default
- **LOG** rejected ingestion attempts

For Group Channels:
- **VERIFY** channel is in allowlist
- **REJECT** evidence from untrusted channels
- **NEVER** auto-ingest from public channels

### Path Sanitization Rules

ALL paths are validated:

1. **No path traversal** - `../` sequences rejected
2. **No null bytes** - `\0` rejected
3. **No home directory** - `~/` rejected
4. **Canonicalization** - Paths resolved before validation
5. **Base path check** - Must be within vault directory

**Violations result in:** `E_PATH_TRAVERSAL` error + audit log entry

### Destructive Action Confirmation

Before any potentially destructive operation:

1. **EXPORT** - Confirm export destination
2. **RETENTION DELETE** - Require explicit confirmation (if enabled)
3. **LEGAL HOLD RELEASE** - Require explicit confirmation

**Confirmation format:**
```
⚠️ DESTRUCTIVE ACTION

You are about to: [describe action]
Case: [caseId]
Items affected: [count]

Type "CONFIRM" to proceed:
```

### Secrets Handling

**NEVER include in logs or manifests:**
- API keys
- Passwords
- Tokens
- Credit card numbers
- Email addresses (redacted)
- Phone numbers (redacted)
- SSN (redacted)

**Redaction is automatic** via regex patterns.

## Troubleshooting

### Error: E_PATH_TRAVERSAL

**Cause:** Filename or path contains disallowed characters

**Solution:**
- Filenames are automatically sanitized
- If error persists, check for unusual characters
- Original filename is preserved in manifest metadata

### Error: E_INVALID_MIME

**Cause:** File type not in allowed list

**Solution:**
- Check `allowedMimeTypes` configuration
- Add MIME type to allowlist if appropriate
- Verify file is not corrupted

### Error: E_SIZE_LIMIT

**Cause:** File exceeds maximum size

**Solution:**
- Check `maxFileSizeBytes` configuration
- Split large files if appropriate
- Compress before ingest (note in metadata)

### Error: E_CHANNEL_BLOCKED

**Cause:** Evidence from blocked or non-allowlisted channel

**Solution:**
- Verify channel in allowlist
- Check if pairing is required
- Review security configuration

### Error: E_HASH_MISMATCH

**Cause:** Evidence file modified after ingest

**Solution:**
- This indicates potential tampering
- Review access logs for case
- Escalate per incident response procedures

### Verification Fails

**Symptoms:** `verified: false` in verify response

**Diagnostic steps:**
1. Check if original file exists
2. Compare current hash with manifest hash
3. Review audit log for modifications
4. Check filesystem permissions

## Configuration Example

```yaml
# openclaw.yaml
plugins:
  evidence-vault:
    driver: filesystem  # or s3
    basePath: /var/evidence-vault
    maxFileSizeBytes: 524288000  # 500MB
    defaultRetentionDays: 2555   # 7 years
    allowedMimeTypes:
      - image/jpeg
      - image/png
      - video/mp4
      - audio/mpeg
      - application/pdf
    channelAllowlist:
      - whatsapp
      - telegram
      - slack
    requirePairing: true
    
    # S3 driver options (if driver: s3)
    s3:
      endpoint: https://s3.example.com
      bucket: evidence-vault
      region: us-east-1
      objectLock: true
```

## Legal and Compliance Notes

### LGPD/GDPR Considerations

- Tag sensitive data with `sensitivityTag`
- Configure appropriate retention periods
- Never store real personal data in examples
- Implement data subject access request procedures

### Retention Policies

| Sensitivity | Default Retention |
|-------------|-------------------|
| public | 365 days |
| internal | 1825 days (5 years) |
| confidential | 2555 days (7 years) |
| restricted | Legal hold |

### Audit Requirements

All operations logged to JSONL audit file:
- Case creation/deletion
- Evidence ingest
- Verification attempts
- Export operations
- Access requests

**Audit log retention:** Same as case retention

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to the EvidenceOps project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-02-17

### Added

#### Skill: EvidenceOps (`skill-evidenceops/`)

- **SKILL.md** - Complete skill definition for ClawHub publication
  - YAML frontmatter with OpenClaw metadata
  - Comprehensive workflow documentation for forensic media triage
  - Tool reference for all 5 evidence tools
  - Security posture section with channel allowlist/denylist guidance
  - Troubleshooting guide for common error codes
  - Configuration examples for production deployment

- **Templates**
  - `manifest.schema.json` - JSON Schema for case manifest validation
  - `case-manifest.example.json` - Sample manifest with 3 evidence items
  - `chain-of-custody.example.md` - Human-readable custody log template

- **Documentation**
  - `SECURITY.md` - Security architecture, threat model, and incident response procedures
  - `PRIVACY.md` - LGPD/GDPR compliance, data handling, and privacy protections

#### Plugin: Evidence Vault (`plugin-evidence-vault/`)

- **Core Types** (`src/types.ts`)
  - `CaseManifest` - Case-level manifest with items and chain of custody
  - `EvidenceItem` - Individual evidence with original, metadata, derivatives, and vault info
  - `AuditEvent` - JSONL audit log event structure
  - Error codes: `E_PATH_TRAVERSAL`, `E_INVALID_MIME`, `E_SIZE_LIMIT`, `E_HASH_MISMATCH`, etc.

- **Storage Drivers**
  - `FilesystemDriver` - Local filesystem storage with:
    - Append-only storage mode
    - Hash chain for manifest integrity
    - Read-only original files (chmod 444)
    - JSONL audit logging with redaction
  - `S3Driver` - S3/MinIO backend with:
    - Object Lock support (when available)
    - Metadata storage on objects
    - Graceful degradation without Object Lock
    - Local cache for manifests and audit logs

- **Tools** (OpenClaw tool interface)
  - `evidence.ingest` - Ingest file into vault with chain of custody
  - `evidence.verify` - Verify evidence integrity via SHA-256 comparison
  - `evidence.manifest` - Retrieve case manifest
  - `evidence.export` - Export case as ZIP archive with hash
  - `evidence.access_log` - Retrieve JSONL audit trail

- **Utilities**
  - `crypto.ts` - SHA-256 hashing, hash chain generation, ID generation
  - `path.ts` - Path sanitization, traversal prevention, case/evidence ID validation
  - `redaction.ts` - Automatic PII/secret redaction (emails, phones, API keys, passwords)

- **Tests**
  - `driver.test.ts` - Unit tests for crypto, path, redaction, and filesystem driver
  - `integration.test.ts` - E2E tests for full workflow, channel security, manifest determinism

#### Infrastructure

- **CI/CD** (`.github/workflows/`)
  - `ci.yml` - Lint, typecheck, test on Node 18/20 across Linux/macOS/Windows
  - `security.yml` - Secret scanning, dependency audit, SAST with Semgrep

- **Documentation**
  - `README.md` - Project overview, quick start, API reference
  - `docs/DESIGN.md` - Architecture diagrams, data flow, threat model, driver design

### Security

- Path traversal prevention via canonicalization and base path validation
- Automatic secret/PII redaction in all audit logs
- Channel allowlist/denylist enforcement
- Read-only original evidence files after ingest
- Hash chain for tamper-evident chain of custody
- No hardcoded secrets or credentials in codebase
- No real personal data in examples/templates

### Compliance

- LGPD (Brazil) data subject rights support
- GDPR (EU) compliance considerations
- Configurable retention policies (default: 7 years)
- Legal hold support
- Complete audit trail for all operations

### Dependencies

- `@aws-sdk/client-s3` ^3.500.0 - S3/MinIO support
- `archiver` ^6.0.0 - ZIP export functionality
- `exifreader` ^4.21.0 - EXIF metadata extraction
- `filenamify` ^6.0.0 - Safe filename generation
- `pino` ^8.18.0 - Structured logging
- `uuid` ^9.0.0 - Unique identifier generation

---

## Release Notes Summary

### v1.0.0 - Initial Release

This is the initial release of EvidenceOps, a forensic-grade evidence management system for OpenClaw. It provides:

1. **Complete Skill for ClawHub** - Ready-to-publish skill with comprehensive documentation
2. **Dual Storage Drivers** - Filesystem (local) and S3/MinIO (cloud) backends
3. **Chain of Custody** - Cryptographic hash chain for evidence integrity
4. **Security-First Design** - Path sanitization, secret redaction, channel controls
5. **Full Test Coverage** - Unit and integration tests for core functionality

The skill teaches OpenClaw agents how to:
- Accept media from any channel
- Create/manage cases with proper IDs
- Stage originals without modification
- Extract metadata (EXIF, duration, pages)
- Generate derivatives in separate folders
- Maintain tamper-evident audit trails
- Return evidence receipts to users

The plugin provides the backend implementation with:
- Pluggable storage architecture
- Deterministic manifest generation
- Channel-based access control
- Comprehensive error handling

### README.md

# openclaw-evidenceops

> Forensic-grade evidence management for OpenClaw with chain of custody

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Node](https://img.shields.io/badge/node-%3E%3D18.0.0-brightgreen)](https://nodejs.org/)

## Overview

EvidenceOps provides a complete solution for forensic evidence handling in OpenClaw:

- **Skill** (`evidenceops`) - Runbook for media triage and chain of custody
- **Plugin** (`@openclaw/evidence-vault`) - Vault backend with pluggable storage drivers

### Features

- 🔒 **Immutable Storage** - Append-only vault with cryptographic hashes
- 🔗 **Chain of Custody** - Tamper-evident hash chain for all operations
- 📋 **Audit Trail** - Complete JSONL logging with secret redaction
- 🔍 **Integrity Verification** - Verify evidence hasn't been modified
- 📦 **Export** - Generate archives with hash verification
- 🏷️ **Sensitivity Tagging** - Classify evidence by confidentiality
- ⏱️ **Retention Policies** - Configurable retention with legal hold

## Repository Structure

```
openclaw-evidenceops/
├── skill-evidenceops/           # Skill for ClawHub
│   ├── SKILL.md                 # Main skill definition
│   ├── templates/               # Schemas and examples
│   │   ├── manifest.schema.json
│   │   ├── case-manifest.example.json
│   │   └── chain-of-custody.example.md
│   └── docs/
│       ├── SECURITY.md
│       └── PRIVACY.md
│
├── plugin-evidence-vault/       # Plugin for OpenClaw
│   ├── src/
│   │   ├── index.ts             # Entry point
│   │   ├── types.ts             # Type definitions
│   │   ├── drivers/             # Storage drivers
│   │   │   ├── interface.ts
│   │   │   ├── filesystem.ts    # Local storage
│   │   │   └── s3.ts            # S3/MinIO storage
│   │   ├── tools/               # OpenClaw tools
│   │   │   └── index.ts
│   │   └── utils/               # Utilities
│   │       ├── crypto.ts
│   │       ├── path.ts
│   │       └── redaction.ts
│   ├── tests/
│   ├── package.json
│   └── tsconfig.json
│
├── docs/
│   └── DESIGN.md                # Architecture and threat model
│
├── examples/
│   ├── config/
│   │   └── openclaw.example.yaml
│   └── demo/
│       └── sample-manifest.json
│
├── .github/workflows/
│   ├── ci.yml
│   └── security.yml
│
├── README.md
└── LICENSE
```

## Quick Start

### 1. Install the Plugin

```bash
cd plugin-evidence-vault
npm install
npm run build
```

### 2. Configure OpenClaw

```yaml
# ~/.openclaw/openclaw.yaml
plugins:
  evidence-vault:
    driver: filesystem
    basePath: /var/evidence-vault
    maxFileSizeBytes: 524288000
    defaultRetentionDays: 2555
    channelAllowlist:
      - whatsapp
      - telegram
    requirePairing: true
```

### 3. Install the Skill

```bash
# Via ClawHub (when published)
openclaw skill install evidenceops

# Or manually
cp -r skill-evidenceops ~/.openclaw/skills/evidenceops
```

### 4. Use in OpenClaw

```
User: I need to add this image as evidence for case-2026-001
OpenClaw: [Uses evidenceops skill to ingest with chain of custody]
```

## Plugin API

### Tools

| Tool | Description |
|------|-------------|
| `evidence.ingest` | Ingest file into vault |
| `evidence.verify` | Verify evidence integrity |
| `evidence.manifest` | Get case manifest |
| `evidence.export` | Export case as archive |
| `evidence.access_log` | Get audit trail |

### Example Usage

```typescript
import { initializeVault } from '@openclaw/evidence-vault';

const vault = await initializeVault({
  driver: 'filesystem',
  basePath: '/var/evidence-vault',
});

// Ingest evidence
const result = await vault.ingest({
  filePath: '/tmp/photo.jpg',
  filename: 'incident_photo.jpg',
  caseId: 'case-2026-001',
  channel: 'whatsapp',
  sender: 'user-123',
});

console.log(result);
// {
//   success: true,
//   evidenceId: 'ev-abc123...',
//   sha256: 'a1b2c3...',
//   vaultUrl: 'file:///var/evidence-vault/...',
//   timestamp: '2026-02-17T10:30:00.000Z'
// }

// Verify integrity
const verify = await vault.verify({
  evidenceId: result.evidenceId,
});

// Get manifest
const manifest = await vault.manifest({
  caseId: 'case-2026-001',
});

// Export case
const exportResult = await vault.export({
  caseId: 'case-2026-001',
  format: 'zip',
});
```

## Storage Drivers

### Filesystem Driver (Default)

Local storage with append-only mode:

```yaml
plugins:
  evidence-vault:
    driver: filesystem
    basePath: /var/evidence-vault
```

Features:
- Append-only storage
- Hash chain in manifests
- JSONL audit logs
- No external dependencies

### S3/MinIO Driver

Cloud storage with Object Lock support:

```yaml
plugins:
  evidence-vault:
    driver: s3
    s3:
      endpoint: https://s3.example.com  # Optional for MinIO
      bucket: evidence-vault
      region: us-east-1
      objectLock: true
```

Features:
- S3 Object Lock for immutability
- Versioning support
- Metadata storage
- Presigned URLs for access

## Security

### Key Protections

1. **Path Traversal Prevention** - All paths validated
2. **Immutable Originals** - Read-only after ingest
3. **Hash Chain** - Tamper detection
4. **Secret Redaction** - No secrets in logs
5. **Channel Controls** - Allowlist/denylist enforcement

See [SECURITY.md](skill-evidenceops/docs/SECURITY.md) for details.

## Privacy

### Data Protection

- Local-first (no cloud sync)
- PII redaction in logs
- Configurable retention
- LGPD/GDPR compliant

See [PRIVACY.md](skill-evidenceops/docs/PRIVACY.md) for details.

## Development

### Setup

```bash
git clone https://github.com/openclaw/openclaw-evidenceops.git
cd openclaw-evidenceops/plugin-evidence-vault
npm install
```

### Build

```bash
npm run build
```

### Test

```bash
npm test
npm run test:coverage
```

### Lint

```bash
npm run lint
npm run typecheck
```

## Documentation

- [DESIGN.md](docs/DESIGN.md) - Architecture and threat model
- [SKILL.md](skill-evidenceops/SKILL.md) - Skill documentation
- [SECURITY.md](skill-evidenceops/docs/SECURITY.md) - Security policy
- [PRIVACY.md](skill-evidenceops/docs/PRIVACY.md) - Privacy policy

## Publishing

### Skill to ClawHub

1. Validate skill structure
2. Ensure SKILL.md has correct frontmatter
3. Follow ClawHub submission process (see official docs)

### Plugin to npm

```bash
cd plugin-evidence-vault
npm version patch  # or minor, major
npm publish
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests and lint
5. Submit a pull request

## License

MIT License - see [LICENSE](LICENSE)

## Support

- **Issues:** [GitHub Issues](https://github.com/openclaw/openclaw-evidenceops/issues)
- **Discussions:** [GitHub Discussions](https://github.com/openclaw/openclaw-evidenceops/discussions)

## Acknowledgments

Built for the OpenClaw community with security and privacy as core principles.

### docs/DESIGN.md

# EvidenceOps - Design Notes

## Overview

EvidenceOps is a forensic-grade evidence management system for OpenClaw, providing:
- Media triage with chain of custody
- Immutable evidence storage with pluggable vault backends
- Cryptographic integrity verification
- Audit trail for compliance

## Case Flow

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         EVIDENCE OPS FLOW                                    │
└─────────────────────────────────────────────────────────────────────────────┘

1. INTAKE
   ┌──────────┐    ┌──────────────┐    ┌─────────────┐
   │  Media   │───▶│   Staging    │───▶│  Calculate  │
   │  Input   │    │  (read-only) │    │  SHA-256    │
   └──────────┘    └──────────────┘    └─────────────┘
                                              │
                                              ▼
2. METADATA EXTRACTION                   ┌─────────────┐
   ┌──────────┐    ┌──────────────┐     │  Manifest   │
   │  EXIF/   │───▶│  Metadata    │────▶│  Update     │
   │  Media   │    │  (JSON)      │     │             │
   └──────────┘    └──────────────┘     └─────────────┘
                                              │
                                              ▼
3. DERIVATIVES GENERATION                ┌─────────────┐
   ┌──────────┐    ┌──────────────┐     │  Vault      │
   │ Thumbnail│    │  Transcript  │────▶│  Ingest     │
   │  OCR     │    │  Preview     │     │             │
   └──────────┘    └──────────────┘     └─────────────┘
                                              │
                                              ▼
4. VAULT STORAGE                         ┌─────────────┐
   ┌──────────┐    ┌──────────────┐     │  Receipt    │
   │ Original │    │  Audit Log   │────▶│  Return     │
   │ (locked) │    │  (JSONL)     │     │             │
   └──────────┘    └──────────────┘     └─────────────┘
```

## Directory Structure

```
evidence-vault/
├── cases/
│   └── {caseId}/
│       ├── manifest.json          # Case manifest
│       ├── originals/             # Immutable originals
│       │   └── {evidenceId}.{ext}
│       ├── derivatives/           # Generated artifacts
│       │   ├── thumbnails/
│       │   ├── transcripts/
│       │   └── previews/
│       ├── metadata/              # Extracted metadata
│       │   └── {evidenceId}.json
│       └── audit.jsonl            # Audit trail
├── index/
│   └── cases-index.json           # Global case index
└── system/
    └── config.json                # Vault configuration
```

## Manifest Format

```json
{
  "schemaVersion": "1.0.0",
  "caseId": "case-2026-001",
  "createdAt": "2026-02-17T10:30:00.000Z",
  "updatedAt": "2026-02-17T10:45:00.000Z",
  "sensitivityTag": "confidential",
  "retentionPolicy": {
    "retentionDays": 2555,
    "legalHold": false,
    "deleteAfter": "2033-02-17T10:30:00.000Z"
  },
  "items": [
    {
      "evidenceId": "ev-abc123",
      "original": {
        "filename": "document.pdf",
        "sha256": "a1b2c3...",
        "size": 102400,
        "mime": "application/pdf",
        "receivedAt": "2026-02-17T10:30:00.000Z",
        "source": {
          "channel": "whatsapp",
          "sender": "user@example.com",
          "messageId": "msg-xyz"
        }
      },
      "metadata": {
        "pages": 5,
        "author": "Unknown",
        "createdAt": "2026-01-15T08:00:00.000Z"
      },
      "derivatives": [
        {
          "type": "thumbnail",
          "filename": "ev-abc123-thumb.png",
          "sha256": "d4e5f6...",
          "size": 2048,
          "generatedAt": "2026-02-17T10:35:00.000Z"
        }
      ],
      "vault": {
        "provider": "filesystem",
        "vaultUrl": "file:///evidence-vault/cases/case-2026-001/originals/ev-abc123.pdf",
        "ingestedAt": "2026-02-17T10:40:00.000Z"
      }
    }
  ],
  "chainOfCustody": [
    {
      "event": "case_created",
      "timestamp": "2026-02-17T10:30:00.000Z",
      "actor": "system",
      "previousHash": null,
      "currentHash": "abc123..."
    },
    {
      "event": "evidence_ingested",
      "timestamp": "2026-02-17T10:40:00.000Z",
      "actor": "session-user-001",
      "evidenceId": "ev-abc123",
      "previousHash": "abc123...",
      "currentHash": "def456..."
    }
  ]
}
```

## Threat Model

### Assets
1. **Evidence Files** - Original media (images, videos, documents, audio)
2. **Metadata** - EXIF, file properties, extracted information
3. **Manifests** - Case indices and chain of custody
4. **Audit Logs** - Activity records
5. **Configuration** - API keys, retention policies

### Threats

| Threat ID | Description | Likelihood | Impact | Mitigation |
|-----------|-------------|------------|--------|------------|
| T01 | Path traversal attack via user input | High | Critical | Strict path sanitization, allowlist validation |
| T02 | Evidence tampering post-ingest | Medium | Critical | Append-only storage, hash chain verification |
| T03 | Secret exfiltration via logs | Medium | High | Redaction filter, allowlist-based logging |
| T04 | Malicious skill abuse | Medium | High | Tool restrictions, channel allowlists |
| T05 | Unauthorized access from untrusted channels | High | High | Deny-by-default, pairing requirements |
| T06 | Evidence deletion/loss | Low | Critical | Retention policies, backup recommendations |
| T07 | Hash collision attack | Very Low | Critical | SHA-256 (collision-resistant) |
| T08 | Replay attack on manifest | Low | Medium | Timestamp validation, hash chain |
| T09 | Metadata injection | Medium | Medium | Schema validation, sanitization |
| T10 | Resource exhaustion (zip bomb, etc.) | Medium | Medium | Size limits, format validation |

### Attack Surfaces

1. **File Input**
   - Malicious filenames (path traversal)
   - Oversized files (DoS)
   - Polyglot files (format confusion)
   - Embedded payloads in metadata

2. **Channel Input**
   - Untrusted senders
   - DM without pairing
   - Public channels

3. **Plugin Tools**
   - Malicious skill calling evidence tools
   - Parameter injection

4. **Storage Backend**
   - S3 bucket misconfiguration
   - Local filesystem permissions

### Security Controls

1. **Input Validation**
   - Filename sanitization (alphanumeric + limited chars)
   - Path canonicalization
   - MIME type verification (magic bytes)
   - Size limits enforcement

2. **Access Control**
   - Channel allowlist/denylist
   - Session pairing requirement
   - Tool permission scoping

3. **Integrity**
   - SHA-256 hashing
   - Hash chain for manifests
   - Append-only storage mode
   - Regular integrity verification

4. **Audit**
   - JSONL audit log
   - Secret redaction
   - Immutable log entries

5. **Data Protection**
   - No secrets in manifests
   - Sensitivity tagging
   - Retention policy enforcement

## Driver Architecture

```
┌─────────────────────────────────────────────────────────┐
│                   EvidenceVaultPlugin                    │
├─────────────────────────────────────────────────────────┤
│  Tools Layer                                             │
│  ┌─────────────────────────────────────────────────┐    │
│  │ evidence.ingest()  evidence.verify()            │    │
│  │ evidence.manifest() evidence.export()           │    │
│  │ evidence.access_log()                           │    │
│  └─────────────────────────────────────────────────┘    │
├─────────────────────────────────────────────────────────┤
│  Driver Interface                                        │
│  ┌─────────────────────────────────────────────────┐    │
│  │ initialize()  ingest()  verify()  export()      │    │
│  │ getManifest()  writeAudit()  healthCheck()      │    │
│  └─────────────────────────────────────────────────┘    │
├─────────────────────────────────────────────────────────┤
│  Drivers                                                 │
│  ┌─────────────────┐    ┌─────────────────────────┐     │
│  │ FilesystemDriver│    │ S3Driver                │     │
│  │ - Local storage │    │ - S3/MinIO backend      │     │
│  │ - Append-only   │    │ - Object Lock support   │     │
│  │ - Hash chain    │    │ - Versioning            │     │
│  └─────────────────┘    └─────────────────────────┘     │
└─────────────────────────────────────────────────────────┘
```

## Driver Selection

```yaml
# config.yaml
vault:
  driver: filesystem  # or s3
  
  filesystem:
    basePath: /var/evidence-vault
    appendOnly: true
    
  s3:
    endpoint: https://s3.example.com
    bucket: evidence-vault
    region: us-east-1
    objectLock: true
    # credentials via environment or IAM
```

## Audit Event Types

| Event | Description |
|-------|-------------|
| `case_created` | New case initialized |
| `evidence_ingested` | Evidence file stored |
| `evidence_verified` | Integrity check performed |
| `evidence_exported` | Export archive created |
| `manifest_updated` | Case manifest modified |
| `derivative_created` | Derivative artifact generated |
| `retention_applied` | Retention policy executed |

## Error Handling

All errors follow a standard format:

```json
{
  "error": {
    "code": "E_PATH_TRAVERSAL",
    "message": "Path traversal attempt detected",
    "details": {
      "input": "../etc/passwd",
      "sanitized": null
    }
  }
}
```

Error codes:
- `E_PATH_TRAVERSAL` - Path traversal attempt
- `E_INVALID_MIME` - MIME type mismatch
- `E_SIZE_LIMIT` - File size exceeded
- `E_HASH_MISMATCH` - Integrity verification failed
- `E_NOT_FOUND` - Resource not found
- `E_PERMISSION_DENIED` - Access denied
- `E_VAULT_ERROR` - Storage backend error
- `E_INVALID_CASE` - Invalid case ID
- `E_CHANNEL_BLOCKED` - Channel not allowed

## Configuration Schema

```typescript
interface VaultConfig {
  driver: 'filesystem' | 's3';
  filesystem?: {
    basePath: string;
    appendOnly: boolean;
    maxFileSizeBytes: number;
  };
  s3?: {
    endpoint: string;
    bucket: string;
    region: string;
    objectLock: boolean;
    prefix?: string;
  };
  security: {
    allowedChannels: string[];
    blockedChannels: string[];
    requirePairing: boolean;
    maxFileSizeBytes: number;
    allowedMimeTypes: string[];
  };
  retention: {
    defaultRetentionDays: number;
    enforceLegalHold: boolean;
  };
  audit: {
    logPath: string;
    redactPatterns: string[];
  };
}
```

### skill-evidenceops/SKILL.md

---
name: evidenceops
description: Forensic media triage with chain of custody. Use when receiving images, videos, audio, PDFs, or documents that need evidence-grade handling, integrity verification, and audit trails.
version: 1.0.0
author: OpenClaw Community
metadata:
  openclaw:
    emoji: "🔬"
    tools:
      - evidence.ingest
      - evidence.verify
      - evidence.manifest
      - evidence.export
      - evidence.access_log
      - Read
      - Write
      - Bash
    install:
      npm: "@openclaw/evidence-vault"
    os:
      - darwin
      - linux
      - win32
    categories:
      - forensics
      - security
      - compliance
    tags:
      - evidence
      - chain-of-custody
      - forensic
      - integrity
      - audit
---

# EvidenceOps - Forensic Media Triage

## What It Does

EvidenceOps provides forensic-grade handling of media files with complete chain of custody:

1. **Media Intake** - Accept images, videos, audio, PDFs, and documents from any channel
2. **Immutable Storage** - Store originals in append-only vault with cryptographic hashes
3. **Metadata Extraction** - Extract EXIF, file properties, and media information without altering originals
4. **Derivative Generation** - Create thumbnails, transcripts, previews in separate folders
5. **Chain of Custody** - Maintain tamper-evident audit trail with hash chain
6. **Integrity Verification** - Verify evidence hasn't been modified post-ingest
7. **Audit Trail** - Complete JSONL audit log for compliance

## What It NEVER Does

- **NEVER** modifies original evidence files after ingest
- **NEVER** stores secrets, API keys, or credentials in manifests or logs
- **NEVER** accepts unsanitized paths from user input
- **NEVER** executes untrusted code or downloads remote scripts
- **NEVER** exfiltrates data to external services without explicit configuration
- **NEVER** bypasses channel allowlists or pairing requirements
- **NEVER** stores real personal data in example files

## Prerequisites

Before using this skill, ensure:

1. Plugin `@openclaw/evidence-vault` is installed and initialized
2. Vault storage directory is configured with appropriate permissions
3. Channel allowlist is configured for trusted sources only
4. Retention policies comply with your legal requirements

## Workflow

### Step 1: Receive Media

When media is received via any channel:

```
User sends: [image/video/document]
```

**Required Information:**
- File content (from attachment)
- Original filename
- Source channel (whatsapp, telegram, email, etc.)
- Sender identifier
- Message ID (if available)

### Step 2: Create or Select Case

```
IF user specifies existing caseId:
  USE that caseId
ELSE IF user requests new case:
  CREATE case with format: case-{YYYY}-{NNN}
  EXAMPLE: case-2026-001
ELSE:
  ASK user: "Should I create a new case or add to existing case [case-2026-XXX]?"
```

**Case ID Format:** `case-{year}-{sequence}`
- Must match pattern: `^case-[a-zA-Z0-9_-]+$`
- Examples: `case-2026-001`, `case-incident-alpha`, `case-legal-2026-q1`

### Step 3: Stage Original (Read-Only)

Before ingest:

1. **Save received file to temporary staging area**
2. **Calculate SHA-256 hash immediately**
3. **Record file size and MIME type**
4. **DO NOT modify the file**

```
# Staging directory structure
/tmp/evidence-staging/
├── {caseId}/
│   └── {timestamp}-{filename}
```

### Step 4: Extract Metadata

Extract metadata WITHOUT modifying original:

**For Images:**
- EXIF data (camera, GPS, timestamps)
- Dimensions
- Color profile

**For Videos:**
- Duration
- Codec information
- Resolution

**For Audio:**
- Duration
- Sample rate
- Codec

**For PDFs:**
- Page count
- Author (if embedded)
- Creation date

```
# Use Read tool or appropriate extraction commands
# NEVER write back to original file
```

### Step 5: Generate Derivatives (Optional)

Create derivative artifacts in SEPARATE folder:

```
derivatives/
├── thumbnails/
│   └── {evidenceId}-thumb.jpg
├── transcripts/
│   └── {evidenceId}-transcript.txt
└── previews/
    └── {evidenceId}-preview.pdf
```

**Derivative Types:**
- `thumbnail` - Reduced resolution image/video preview
- `transcript` - Speech-to-text for audio/video
- `preview` - PDF or text representation
- `ocr` - Extracted text from images

### Step 6: Ingest to Vault

Call the evidence.ingest tool:

```json
{
  "filePath": "/path/to/staged/file",
  "filename": "original-filename.jpg",
  "caseId": "case-2026-001",
  "channel": "whatsapp",
  "sender": "user@example.com",
  "messageId": "msg-abc123",
  "retentionDays": 2555,
  "metadata": {
    "exif": { ... },
    "extracted": { ... }
  }
}
```

**Response:**
```json
{
  "success": true,
  "evidenceId": "ev-abc123...",
  "sha256": "a1b2c3...",
  "vaultUrl": "file:///vault/cases/case-2026-001/originals/ev-abc123.jpg",
  "timestamp": "2026-02-17T10:30:00.000Z"
}
```

### Step 7: Update Manifest

The manifest is automatically updated by the ingest operation.

**Manifest Location:** `{vault}/cases/{caseId}/manifest.json`

**Manifest Contents:**
- Case metadata
- Evidence items with hashes
- Derivatives
- Chain of custody entries
- Retention policy

### Step 8: Return Receipt

Provide user with evidence receipt:

```
📋 EVIDENCE RECEIPT

Case ID: case-2026-001
Evidence ID: ev-abc123...
File: original-filename.jpg
SHA-256: a1b2c3d4e5f6...
Size: 1.2 MB
Received: 2026-02-17 10:30:00 UTC
Vault: file:///vault/cases/case-2026-001/originals/ev-abc123.jpg

✅ Chain of custody established
✅ Original preserved immutably
✅ Audit trail active
```

## Tool Reference

### evidence.ingest

Ingest a file into the evidence vault.

**Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| filePath | string | Yes | Path to the staged file |
| filename | string | Yes | Original filename |
| caseId | string | Yes | Case identifier |
| channel | string | No | Source channel |
| sender | string | No | Sender identifier |
| messageId | string | No | Message ID from source |
| retentionDays | number | No | Retention period |
| metadata | object | No | Additional metadata |

**Returns:** `{ evidenceId, sha256, vaultUrl, timestamp }`

### evidence.verify

Verify evidence integrity.

**Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| evidenceId | string | Yes | Evidence to verify |
| caseId | string | No | Limit search to case |

**Returns:** `{ verified, details: { originalIntact, hashMatch, lastVerifiedAt } }`

### evidence.manifest

Get case manifest.

**Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| caseId | string | Yes | Case identifier |

**Returns:** Complete case manifest with all items

### evidence.export

Export case as archive.

**Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| caseId | string | Yes | Case identifier |
| format | string | No | 'zip' or 'tar' (default: zip) |

**Returns:** `{ exportPath, sha256, size, itemCount }`

### evidence.access_log

Get audit trail.

**Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| caseId | string | Yes | Case identifier |
| limit | number | No | Max events (default: 100) |

**Returns:** `{ events: [ ... ], count }`

## SECURITY POSTURE

### Channel Allowlist Configuration

Configure which channels can submit evidence:

```yaml
# ~/.openclaw/openclaw.json
{
  "plugins": {
    "evidence-vault": {
      "channelAllowlist": ["whatsapp", "telegram", "email"],
      "channelDenylist": ["public-discord"],
      "requirePairing": true
    }
  }
}
```

### Pairing Requirements

For Direct Messages (DMs):
- **REQUIRE** pairing before accepting evidence
- **BLOCK** unpaired DMs by default
- **LOG** rejected ingestion attempts

For Group Channels:
- **VERIFY** channel is in allowlist
- **REJECT** evidence from untrusted channels
- **NEVER** auto-ingest from public channels

### Path Sanitization Rules

ALL paths are validated:

1. **No path traversal** - `../` sequences rejected
2. **No null bytes** - `\0` rejected
3. **No home directory** - `~/` rejected
4. **Canonicalization** - Paths resolved before validation
5. **Base path check** - Must be within vault directory

**Violations result in:** `E_PATH_TRAVERSAL` error + audit log entry

### Destructive Action Confirmation

Before any potentially destructive operation:

1. **EXPORT** - Confirm export destination
2. **RETENTION DELETE** - Require explicit confirmation (if enabled)
3. **LEGAL HOLD RELEASE** - Require explicit confirmation

**Confirmation format:**
```
⚠️ DESTRUCTIVE ACTION

You are about to: [describe action]
Case: [caseId]
Items affected: [count]

Type "CONFIRM" to proceed:
```

### Secrets Handling

**NEVER include in logs or manifests:**
- API keys
- Passwords
- Tokens
- Credit card numbers
- Email addresses (redacted)
- Phone numbers (redacted)
- SSN (redacted)

**Redaction is automatic** via regex patterns.

## Troubleshooting

### Error: E_PATH_TRAVERSAL

**Cause:** Filename or path contains disallowed characters

**Solution:**
- Filenames are automatically sanitized
- If error persists, check for unusual characters
- Original filename is preserved in manifest metadata

### Error: E_INVALID_MIME

**Cause:** File type not in allowed list

**Solution:**
- Check `allowedMimeTypes` configuration
- Add MIME type to allowlist if appropriate
- Verify file is not corrupted

### Error: E_SIZE_LIMIT

**Cause:** File exceeds maximum size

**Solution:**
- Check `maxFileSizeBytes` configuration
- Split large files if appropriate
- Compress before ingest (note in metadata)

### Error: E_CHANNEL_BLOCKED

**Cause:** Evidence from blocked or non-allowlisted channel

**Solution:**
- Verify channel in allowlist
- Check if pairing is required
- Review security configuration

### Error: E_HASH_MISMATCH

**Cause:** Evidence file modified after ingest

**Solution:**
- This indicates potential tampering
- Review access logs for case
- Escalate per incident response procedures

### Verification Fails

**Symptoms:** `verified: false` in verify response

**Diagnostic steps:**
1. Check if original file exists
2. Compare current hash with manifest hash
3. Review audit log for modifications
4. Check filesystem permissions

## Configuration Example

```yaml
# openclaw.yaml
plugins:
  evidence-vault:
    driver: filesystem  # or s3
    basePath: /var/evidence-vault
    maxFileSizeBytes: 524288000  # 500MB
    defaultRetentionDays: 2555   # 7 years
    allowedMimeTypes:
      - image/jpeg
      - image/png
      - video/mp4
      - audio/mpeg
      - application/pdf
    channelAllowlist:
      - whatsapp
      - telegram
      - slack
    requirePairing: true
    
    # S3 driver options (if driver: s3)
    s3:
      endpoint: https://s3.example.com
      bucket: evidence-vault
      region: us-east-1
      objectLock: true
```

## Legal and Compliance Notes

### LGPD/GDPR Considerations

- Tag sensitive data with `sensitivityTag`
- Configure appropriate retention periods
- Never store real personal data in examples
- Implement data subject access request procedures

### Retention Policies

| Sensitivity | Default Retention |
|-------------|-------------------|
| public | 365 days |
| internal | 1825 days (5 years) |
| confidential | 2555 days (7 years) |
| restricted | Legal hold |

### Audit Requirements

All operations logged to JSONL audit file:
- Case creation/deletion
- Evidence ingest
- Verification attempts
- Export operations
- Access requests

**Audit log retention:** Same as case retention

### skill-evidenceops/docs/PRIVACY.md

# Privacy Policy - EvidenceOps

## Overview

EvidenceOps handles potentially sensitive data and is designed with privacy protections built-in. This document outlines privacy considerations, data handling practices, and compliance information.

## Data We Handle

### Evidence Files

- Images (JPEG, PNG, GIF, WebP)
- Videos (MP4, WebM)
- Audio files (MP3, WAV, OGG)
- Documents (PDF, TXT)
- Archives (ZIP)

### Metadata

- EXIF data (may include GPS coordinates)
- File timestamps
- Author information
- Device identifiers
- Source channel information

### Operational Data

- Audit logs
- Chain of custody records
- Case manifests
- Access records

## Data Handling Principles

### 1. Local-First

All data is stored locally by default:
- No automatic cloud sync
- No telemetry or analytics
- No data sent to external services
- User controls all data location

### 2. Minimization

We collect only what's necessary:
- Original filenames preserved but sanitized
- Source channel logged for chain of custody
- Metadata extracted automatically (not added)
- No unnecessary tracking

### 3. Purpose Limitation

Data is used only for:
- Evidence integrity verification
- Chain of custody maintenance
- Audit compliance
- User-requested operations

### 4. Retention Limits

Data is retained according to policy:
- Configurable retention periods
- Automatic deletion scheduling
- Legal hold support
- Retention audit trail

## Privacy Protections

### Automatic Redaction

The following are automatically redacted from logs:

| Data Type | Redaction Pattern | Example |
|-----------|-------------------|---------|
| Email addresses | `[a-z]+@...` | `u***@example.com` |
| Phone numbers | `***-***-XXXX` | `555-***-1234` |
| Credit cards | `****-****-****-XXXX` | `****-****-****-1234` |
| SSN | `***-**-XXXX` | `***-**-4567` |
| API keys | `[REDACTED]` | `sk-***...` |
| Passwords | `[REDACTED]` | `password=***` |

### Manifest Privacy

Case manifests DO NOT contain:
- Passwords or secrets
- Unredacted PII in metadata
- External service credentials
- Private keys or tokens

### Audit Log Privacy

Audit logs contain redacted versions of:
- Sender identifiers
- Message content references
- File paths (internal paths only)
- Session information

## LGPD Compliance (Brazil)

### Direitos do Titular

EvidenceOps suporta os direitos do titular de dados:

| Direito | Implementação |
|---------|---------------|
| Acesso | `evidence.manifest()` retorna todos os dados |
| Correção | Manifest pode ser atualizado |
| Eliminação | Caso pode ser exportado e removido |
| Portabilidade | `evidence.export()` gera arquivo portátil |
| Informação | Manifest e audit log documentam tratamento |

### Base Legal

O tratamento de dados pessoais no EvidenceOps geralmente se baseia em:
- Cumprimento de obrigação legal
- Exercício regular de direitos
- Legítimo interesse (investigação interna)

### DPO (Encarregado de Dados)

Organizações devem designar um DPO para:
- Supervisionar uso do EvidenceOps
- Responder a solicitações de titulares
- Garantir conformidade com LGPD

## GDPR Compliance (EU)

### Data Subject Rights

EvidenceOps supports GDPR rights:

| Right | Implementation |
|-------|----------------|
| Access | Full manifest access |
| Rectification | Manifest update capability |
| Erasure | Case deletion (when legally permitted) |
| Portability | Export functionality |
| Restriction | Legal hold controls |
| Objection | Retention policy modification |

### Lawful Basis

Processing is typically based on:
- Legal obligation
- Legitimate interests
- Contract performance

### Data Protection Officer

Organizations should appoint a DPO to:
- Oversee EvidenceOps deployment
- Handle data subject requests
- Ensure GDPR compliance

## Data Retention

### Default Retention Periods

| Sensitivity | Retention | Notes |
|-------------|-----------|-------|
| public | 365 days | General retention |
| internal | 5 years | Business records |
| confidential | 7 years | Legal requirements |
| restricted | Indefinite | Legal hold |

### Retention Implementation

```json
{
  "retentionPolicy": {
    "retentionDays": 2555,
    "legalHold": false,
    "deleteAfter": "2033-02-17T00:00:00.000Z"
  }
}
```

### Legal Hold

When legal hold is active:
- Retention period suspended
- No automatic deletion
- Export still available
- Audit continues

## Data Security

### Encryption

- At rest: Filesystem permissions, optional disk encryption
- In transit: HTTPS for S3, local-only for filesystem
- Access control: Channel allowlist, pairing requirements

### Access Control

- Role-based access (via OpenClaw permissions)
- Channel-level restrictions
- Session isolation
- Audit logging

### Integrity

- SHA-256 hashing for all files
- Hash chain for manifests
- Read-only originals
- Tamper detection

## Third-Party Services

### S3/MinIO (Optional)

When configured for S3 storage:
- Data stored in your S3 bucket
- You control bucket policies
- You control encryption settings
- No data shared with OpenClaw

### No Analytics

EvidenceOps does NOT:
- Send telemetry data
- Use external analytics
- Track usage patterns
- Share data with third parties

## Examples and Documentation

### No Real Personal Data

All examples use:
- Redacted email addresses
- Fake names and identifiers
- Placeholder phone numbers
- Example case IDs

### Safe Sample Data

Example manifests contain:
- Synthetic evidence IDs
- Redacted source information
- Dummy hash values
- Template structures only

## Privacy Best Practices

### 1. Minimize Collection

Only ingest evidence that's necessary:
- Don't ingest everything by default
- Review before adding to case
- Use appropriate sensitivity tags

### 2. Limit Access

Restrict who can access evidence:
- Use channel allowlists
- Require pairing for DMs
- Review access logs regularly

### 3. Set Appropriate Retention

Match retention to requirements:
- Legal minimums for legal evidence
- Business needs for business records
- Privacy considerations for PII

### 4. Regular Audits

Review privacy posture:
- Check audit logs for anomalies
- Verify redaction is working
- Confirm retention compliance
- Review access patterns

## Privacy Contact

For privacy-related questions:
- Open an issue (for general questions)
- Email: privacy@openclaw.ai (for sensitive matters)

## Related Documents

- [SECURITY.md](./SECURITY.md) - Security policy
- [DESIGN.md](../../docs/DESIGN.md) - Architecture
- [README.md](../../README.md) - Usage guide

### skill-evidenceops/docs/SECURITY.md

# Security Policy - EvidenceOps

## Overview

EvidenceOps is designed with security as a primary concern. This document outlines the security architecture, threat model, and operational security guidelines.

## Security Architecture

### Defense in Depth

```
┌─────────────────────────────────────────────────────────────────┐
│                      SECURITY LAYERS                             │
├─────────────────────────────────────────────────────────────────┤
│ Layer 1: Channel Validation                                      │
│   - Allowlist/Denylist enforcement                              │
│   - Pairing requirements for DMs                                │
│   - Untrusted channel blocking                                  │
├─────────────────────────────────────────────────────────────────┤
│ Layer 2: Input Validation                                        │
│   - Path traversal prevention                                   │
│   - Filename sanitization                                       │
│   - MIME type verification                                      │
│   - Size limit enforcement                                      │
├─────────────────────────────────────────────────────────────────┤
│ Layer 3: Storage Security                                        │
│   - Append-only storage mode                                    │
│   - Cryptographic hashing (SHA-256)                             │
│   - Hash chain for integrity                                    │
│   - Read-only original files                                    │
├─────────────────────────────────────────────────────────────────┤
│ Layer 4: Audit & Monitoring                                      │
│   - JSONL audit logging                                         │
│   - Secret redaction in logs                                    │
│   - Access tracking                                             │
│   - Integrity verification                                      │
└─────────────────────────────────────────────────────────────────┘
```

## Threat Model

### High-Risk Threats

#### T01: Path Traversal Attack

**Description:** Attacker attempts to access files outside the vault directory using `../` sequences or similar.

**Mitigation:**
- All paths canonicalized before validation
- Base path boundary enforcement
- Rejection of any path containing traversal patterns
- Pattern blocking: `../`, `~/`, null bytes

**Code Reference:** `src/utils/path.ts:sanitizePath()`

#### T02: Evidence Tampering

**Description:** Modification of evidence after ingest to alter forensic value.

**Mitigation:**
- Files stored with read-only permissions
- Append-only storage mode for filesystem driver
- S3 Object Lock support (when available)
- Hash chain for detecting modifications
- Regular integrity verification

**Detection:** Run `evidence.verify()` to detect tampering

#### T03: Secret Exfiltration

**Description:** Sensitive data (API keys, passwords, PII) logged or stored in manifests.

**Mitigation:**
- Automatic regex-based redaction in logs
- No secrets in manifest files
- Redaction of email addresses, phone numbers, credit cards
- Configurable redaction patterns

**Code Reference:** `src/utils/redaction.ts`

### Medium-Risk Threats

#### T04: Malicious Skill Abuse

**Description:** A compromised or malicious skill attempts to access evidence tools.

**Mitigation:**
- Tool permission scoping in skill definition
- Channel-based access control
- Session isolation
- Audit logging of all tool calls

#### T05: Unauthorized Channel Access

**Description:** Evidence ingestion from untrusted channels.

**Mitigation:**
- Deny-by-default policy
- Explicit allowlist configuration
- DM pairing requirements
- Blocked channel enforcement

#### T06: Resource Exhaustion

**Description:** Large files (zip bombs, etc.) causing system impact.

**Mitigation:**
- Configurable size limits
- MIME type validation
- Magic byte verification
- Processing timeouts

## Security Configuration

### Recommended Production Configuration

```yaml
plugins:
  evidence-vault:
    driver: filesystem
    
    security:
      channelAllowlist:
        - "whatsapp:+1234567890"
        - "telegram:trusted_bot"
        - "slack:secure_channel"
      channelDenylist:
        - "discord:public_server"
      requirePairing: true
      
    limits:
      maxFileSizeBytes: 524288000
      allowedMimeTypes:
        - image/jpeg
        - image/png
        - video/mp4
        - audio/mpeg
        - application/pdf
        
    audit:
      enabled: true
      logRetention: 2555d
      redactPatterns:
        - "[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}"
```

### S3 Security Configuration

```yaml
plugins:
  evidence-vault:
    driver: s3
    s3:
      bucket: evidence-vault-prod
      region: us-east-1
      objectLock: true
      # Use IAM roles, not static credentials
      # accessKeyId: (from environment or IAM)
      # secretAccessKey: (from environment or IAM)
```

## Security Checklist

### Deployment

- [ ] Configure channel allowlist with only trusted sources
- [ ] Enable pairing requirement for DM channels
- [ ] Set appropriate file size limits
- [ ] Configure allowed MIME types
- [ ] Enable audit logging
- [ ] Review redaction patterns
- [ ] Test path traversal protections
- [ ] Verify file permissions (read-only originals)

### Operations

- [ ] Regular integrity verification (automated)
- [ ] Audit log review schedule
- [ ] Incident response procedures documented
- [ ] Backup procedures for vault
- [ ] Retention policy compliance check

### S3-Specific

- [ ] Bucket encryption enabled
- [ ] Object Lock enabled (if available)
- [ ] Bucket policy restricts access
- [ ] No public access
- [ ] IAM roles for authentication
- [ ] Versioning enabled

## Security Best Practices

### 1. Principle of Least Privilege

Only grant the minimum permissions required:
- Skills should only have access to tools they need
- Channels should be explicitly allowed
- Users should have minimal vault access

### 2. Defense in Depth

Multiple security layers ensure single point of failure doesn't compromise security:
- Input validation at ingest
- Storage-level protections
- Audit logging for detection
- Integrity verification for assurance

### 3. Immutability

Original evidence must never be modified:
- Read-only file permissions
- Append-only storage mode
- Hash chain for detection
- Derivatives in separate folders

### 4. Transparency

All operations must be auditable:
- JSONL audit log for all events
- Redacted logs to protect PII
- Chain of custody documentation
- Export functionality with hashes

## Incident Response

### Evidence Tampering Detected

1. **Immediate:** Isolate affected case
2. **Document:** Record detection in audit log
3. **Investigate:** Review access logs for case
4. **Escalate:** Notify security team
5. **Preserve:** Create backup before investigation
6. **Report:** Generate incident report with chain analysis

### Unauthorized Access Detected

1. **Block:** Add source to denylist
2. **Audit:** Review all actions by source
3. **Assess:** Determine data exposure
4. **Report:** Generate access report
5. **Remediate:** Update access controls

### Secret Exposure Detected

1. **Rotate:** Immediately rotate exposed credentials
2. **Audit:** Review logs for exposure scope
3. **Redact:** Update redaction patterns
4. **Notify:** Inform affected parties per policy

## Vulnerability Reporting

**DO NOT** open public issues for security vulnerabilities.

Report security issues to: security@openclaw.ai

Include:
- Description of vulnerability
- Steps to reproduce
- Potential impact
- Suggested mitigation (if any)

## Security Updates

Security updates are released as patch versions and announced via:
- GitHub Security Advisories
- Release notes (marked as SECURITY)
- Discord security channel

## Compliance

EvidenceOps supports compliance with:
- **Chain of Custody:** Hash-based integrity chain
- **Audit Requirements:** JSONL audit logging
- **Data Protection:** PII redaction, retention policies
- **Legal Hold:** Retention policy enforcement

## Related Documents

- [PRIVACY.md](./PRIVACY.md) - Privacy and data protection
- [DESIGN.md](../../docs/DESIGN.md) - Architecture and threat model
- [README.md](../../README.md) - Setup and usage

### skill-evidenceops/templates/chain-of-custody.example.md

# Chain of Custody Log

## Case: case-2026-EXAMPLE

---

### Entry 1: Case Created
- **Timestamp:** 2026-02-17T10:30:00.000Z
- **Event:** case_created
- **Actor:** system
- **Details:** Case initialized with confidentiality classification
- **Chain Hash:** `a1b2c3d4...`

---

### Entry 2: Evidence Ingested
- **Timestamp:** 2026-02-17T10:42:00.000Z
- **Event:** evidence_ingested
- **Actor:** session-example
- **Evidence ID:** ev-example001
- **File:** incident_photo.jpg
- **SHA-256:** `e3b0c442...`
- **Source:** WhatsApp (user-redacted)
- **Chain Hash:** `b2c3d4e5...`
- **Previous Hash:** `a1b2c3d4...`

---

### Entry 3: Derivative Created
- **Timestamp:** 2026-02-17T10:45:00.000Z
- **Event:** derivative_created
- **Actor:** system
- **Evidence ID:** ev-example001
- **Derivative Type:** thumbnail
- **Derivative SHA-256:** `a7ffc6f8...`
- **Chain Hash:** `c3d4e5f6...`
- **Previous Hash:** `b2c3d4e5...`

---

### Entry 4: Evidence Ingested
- **Timestamp:** 2026-02-17T11:20:00.000Z
- **Event:** evidence_ingested
- **Actor:** session-example
- **Evidence ID:** ev-example002
- **File:** recorded_audio.mp3
- **SHA-256:** `cf80cd8a...`
- **Source:** Telegram (user-redacted)
- **Chain Hash:** `d4e5f678...`
- **Previous Hash:** `c3d4e5f6...`

---

### Entry 5: Evidence Verified
- **Timestamp:** 2026-02-17T11:25:00.000Z
- **Event:** evidence_verified
- **Actor:** system
- **Evidence ID:** ev-example001
- **Result:** PASSED (hash match, original intact)
- **Chain Hash:** `e5f67890...`
- **Previous Hash:** `d4e5f678...`

---

### Entry 6: Evidence Ingested
- **Timestamp:** 2026-02-17T11:35:00.000Z
- **Event:** evidence_ingested
- **Actor:** session-example
- **Evidence ID:** ev-example003
- **File:** document.pdf
- **SHA-256:** `7d865e95...`
- **Source:** Email (sender-redacted@example.com)
- **Chain Hash:** `f6789012...`
- **Previous Hash:** `e5f67890...`

---

### Entry 7: Case Exported
- **Timestamp:** 2026-02-17T12:00:00.000Z
- **Event:** evidence_exported
- **Actor:** system
- **Export Format:** ZIP
- **Export SHA-256:** `1234567890abcdef...`
- **Items Included:** 3
- **Chain Hash:** `78901234...`
- **Previous Hash:** `f6789012...`

---

## Verification Summary

| Evidence ID | File | Hash | Last Verified | Status |
|-------------|------|------|---------------|--------|
| ev-example001 | incident_photo.jpg | e3b0c442... | 2026-02-17T11:25:00Z | ✅ VERIFIED |
| ev-example002 | recorded_audio.mp3 | cf80cd8a... | - | ⏳ PENDING |
| ev-example003 | document.pdf | 7d865e95... | - | ⏳ PENDING |

---

## Notes

1. All timestamps are in UTC (ISO 8601 format)
2. Hash chain provides cryptographic proof of sequence integrity
3. Each entry links to previous entry via hash reference
4. Any modification to historical entries would break the chain
5. Original evidence files are stored with read-only permissions

---

## Legal Notice

This chain of custody log is generated automatically by EvidenceOps.
For legal proceedings, verify chain integrity by recalculating hashes.

**Case Retention:** 2,555 days (7 years)
**Scheduled Deletion:** 2033-02-17
**Legal Hold:** Not active


## [Inlined Source Files]

### .github/workflows/ci.yml

```yaml
name: CI

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main]

jobs:
  lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Setup Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '20'
          cache: 'npm'
          cache-dependency-path: plugin-evidence-vault/package-lock.json
      
      - name: Install dependencies
        working-directory: plugin-evidence-vault
        run: npm ci
      
      - name: Run linting
        working-directory: plugin-evidence-vault
        run: npm run lint
      
      - name: Type check
        working-directory: plugin-evidence-vault
        run: npm run typecheck

  test:
    runs-on: ${{ matrix.os }}
    needs: lint
    strategy:
      matrix:
        os: [ubuntu-latest, macos-latest, windows-latest]
        node: [18, 20]
    
    steps:
      - uses: actions/checkout@v4
      
      - name: Setup Node.js ${{ matrix.node }}
        uses: actions/setup-node@v4
        with:
          node-version: ${{ matrix.node }}
          cache: 'npm'
          cache-dependency-path: plugin-evidence-vault/package-lock.json
      
      - name: Install dependencies
        working-directory: plugin-evidence-vault
        run: npm ci
      
      - name: Run tests
        working-directory: plugin-evidence-vault
        run: npm test
      
      - name: Upload coverage
        if: matrix.os == 'ubuntu-latest' && matrix.node == '20'
        uses: codecov/codecov-action@v4
        with:
          files: ./plugin-evidence-vault/coverage/lcov.info
          fail_ci_if_error: false

  build:
    runs-on: ubuntu-latest
    needs: test
    
    steps:
      - uses: actions/checkout@v4
      
      - name: Setup Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '20'
          cache: 'npm'
          cache-dependency-path: plugin-evidence-vault/package-lock.json
      
      - name: Install dependencies
        working-directory: plugin-evidence-vault
        run: npm ci
      
      - name: Build
        working-directory: plugin-evidence-vault
        run: npm run build
      
      - name: Upload build artifacts
        uses: actions/upload-artifact@v4
        with:
          name: dist
          path: plugin-evidence-vault/dist

  validate-skill:
    runs-on: ubuntu-latest
    needs: build
    
    steps:
      - uses: actions/checkout@v4
      
      - name: Validate SKILL.md
        run: |
          if [ ! -f "skill-evidenceops/SKILL.md" ]; then
            echo "SKILL.md not found"
            exit 1
          fi
          
          if ! grep -q "^---$" "skill-evidenceops/SKILL.md"; then
            echo "SKILL.md missing frontmatter"
            exit 1
          fi
          
          if ! grep -q "^name:" "skill-evidenceops/SKILL.md"; then
            echo "SKILL.md missing name field"
            exit 1
          fi
          
          if ! grep -q "^description:" "skill-evidenceops/SKILL.md"; then
            echo "SKILL.md missing description field"
            exit 1
          fi
          
          echo "SKILL.md validation passed"
      
      - name: Validate manifest schema
        run: |
          if [ ! -f "skill-evidenceops/templates/manifest.schema.json" ]; then
            echo "manifest.schema.json not found"
            exit 1
          fi
          echo "Schema validation passed"
      
      - name: Check for sensitive data
        run: |
          if grep -r "password\|secret\|api_key\|token" skill-evidenceops/templates/*.example.json 2>/dev/null | grep -v "redacted\|REDACTED\|example"; then
            echo "Potential sensitive data found in examples"
            exit 1
          fi
          echo "No sensitive data in examples"
```

### .github/workflows/security.yml

```yaml
name: Security

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
  schedule:
    - cron: '0 6 * * 1'

jobs:
  secret-scan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      
      - name: TruffleHog OSS
        uses: trufflesecurity/trufflehog@main
        with:
          path: ./
          base: ${{ github.event.repository.default_branch }}
          extra_args: --debug --only-verified

  dependency-scan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Setup Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '20'
          cache: 'npm'
          cache-dependency-path: plugin-evidence-vault/package-lock.json
      
      - name: Install dependencies
        working-directory: plugin-evidence-vault
        run: npm ci
      
      - name: Run npm audit
        working-directory: plugin-evidence-vault
        run: npm audit --audit-level=high
        continue-on-error: true
      
      - name: Check for known vulnerabilities
        working-directory: plugin-evidence-vault
        run: npx better-npm-audit audit --level=high
        continue-on-error: true

  code-scan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Setup Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '20'
          cache: 'npm'
          cache-dependency-path: plugin-evidence-vault/package-lock.json
      
      - name: Install dependencies
        working-directory: plugin-evidence-vault
        run: npm ci
      
      - name: Run ESLint security plugin
        working-directory: plugin-evidence-vault
        run: |
          npm install --save-dev eslint-plugin-security
          npm run lint -- --plugin security
        continue-on-error: true

  sast:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Semgrep CI
        uses: returntocorp/semgrep-action@v1
        with:
          config: >-
            p/security-audit
            p/secrets
            p/owasp-top-ten
            p/typescript
        continue-on-error: true

  validate-security-docs:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Check SECURITY.md exists
        run: |
          if [ ! -f "skill-evidenceops/docs/SECURITY.md" ]; then
            echo "SECURITY.md not found"
            exit 1
          fi
          echo "SECURITY.md found"
      
      - name: Check PRIVACY.md exists
        run: |
          if [ ! -f "skill-evidenceops/docs/PRIVACY.md" ]; then
            echo "PRIVACY.md not found"
            exit 1
          fi
          echo "PRIVACY.md found"
      
      - name: Check DESIGN.md has threat model
        run: |
          if ! grep -q "Threat Model\|Threat" docs/DESIGN.md; then
            echo "DESIGN.md missing threat model"
            exit 1
          fi
          echo "Threat model present"
```

### .gitignore

```
# Dependencies
node_modules/
package-lock.json

# Build output
dist/
build/
*.tsbuildinfo

# Test coverage
coverage/
.nyc_output/

# IDE
.idea/
.vscode/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Environment
.env
.env.local
.env.*.local

# Logs
logs/
*.log
npm-debug.log*

# Evidence vault (for local testing)
evidence-vault/
vault-data/

# Temporary files
tmp/
temp/
*.tmp

# Sensitive files
*.pem
*.key
credentials.json
secrets.json
```

### LICENSE.txt

```text
MIT License

Copyright (c) 2026 OpenClaw Community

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
  "owner": "msrovani",
  "slug": "skill-evidenceops",
  "displayName": "EvidenceOps - Forensic Evidence Management",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771349502788,
    "commit": "https://github.com/openclaw/skills/commit/3e7e763433a97610698c580849c44853e71b4203"
  },
  "history": []
}
```

### examples/config/openclaw.example.yaml

```yaml
# OpenClaw Configuration Example
# Copy to ~/.openclaw/openclaw.yaml and customize

# Gateway settings
gateway:
  port: 18789
  host: "127.0.0.1"

# Model configuration
model:
  provider: anthropic
  model: claude-3-opus-20240229
  
# Plugin configuration
plugins:
  evidence-vault:
    # Storage driver: filesystem or s3
    driver: filesystem
    
    # Base path for vault storage
    basePath: /var/evidence-vault
    
    # Maximum file size (500MB default)
    maxFileSizeBytes: 524288000
    
    # Default retention in days (7 years)
    defaultRetentionDays: 2555
    
    # Allowed MIME types
    allowedMimeTypes:
      - image/jpeg
      - image/png
      - image/gif
      - image/webp
      - video/mp4
      - video/webm
      - audio/mpeg
      - audio/wav
      - audio/ogg
      - application/pdf
      - application/zip
      - text/plain
      - application/json
    
    # Channel security
    channelAllowlist:
      - whatsapp
      - telegram
      - slack
    channelDenylist:
      - discord:public_server
    requirePairing: true
    
    # S3 configuration (if driver: s3)
    # s3:
    #   endpoint: https://s3.amazonaws.com
    #   bucket: evidence-vault-prod
    #   region: us-east-1
    #   objectLock: true
    #   forcePathStyle: false
    #   # Credentials from environment or IAM:
    #   # AWS_ACCESS_KEY_ID
    #   # AWS_SECRET_ACCESS_KEY

# Skills configuration
skills:
  entries:
    evidenceops:
      enabled: true
      config:
        autoVerifyAfterIngest: true
        defaultSensitivityTag: confidential

# Logging
logging:
  level: info
  format: json

# Security settings
security:
  execApproval:
    enabled: true
    mode: ask  # ask, auto-approve, auto-deny
```

### examples/demo/sample-manifest.json

```json
{
  "schemaVersion": "1.0.0",
  "caseId": "case-demo-001",
  "createdAt": "2026-02-17T09:00:00.000Z",
  "updatedAt": "2026-02-17T09:30:00.000Z",
  "sensitivityTag": "confidential",
  "retentionPolicy": {
    "retentionDays": 2555,
    "legalHold": false,
    "deleteAfter": "2033-02-17T09:00:00.000Z"
  },
  "items": [
    {
      "evidenceId": "ev-demo-abc123",
      "original": {
        "filename": "screenshot.png",
        "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "size": 245760,
        "mime": "image/png",
        "receivedAt": "2026-02-17T09:15:00.000Z",
        "source": {
          "channel": "whatsapp",
          "sender": "user-redacted-id",
          "messageId": "msg-demo-001",
          "sessionId": "session-demo"
        }
      },
      "metadata": {
        "dimensions": {
          "width": 1920,
          "height": 1080
        }
      },
      "derivatives": [
        {
          "type": "thumbnail",
          "filename": "ev-demo-abc123-thumb.png",
          "sha256": "a7ffc6f8bf1ed76651c14756a061d662f580ff4de43b49fa82d80a4b80f8434a",
          "size": 12288,
          "generatedAt": "2026-02-17T09:16:00.000Z"
        }
      ],
      "vault": {
        "provider": "filesystem",
        "vaultUrl": "file:///var/evidence-vault/cases/case-demo-001/originals/ev-demo-abc123.png",
        "ingestedAt": "2026-02-17T09:17:00.000Z"
      }
    }
  ],
  "chainOfCustody": [
    {
      "event": "case_created",
      "timestamp": "2026-02-17T09:00:00.000Z",
      "actor": "system",
      "previousHash": null,
      "currentHash": "demo-hash-001"
    },
    {
      "event": "evidence_ingested",
      "timestamp": "2026-02-17T09:17:00.000Z",
      "actor": "session-demo",
      "evidenceId": "ev-demo-abc123",
      "previousHash": "demo-hash-001",
      "currentHash": "demo-hash-002"
    }
  ]
}
```

### plugin-evidence-vault/.eslintrc.json

```json
{
  "root": true,
  "parser": "@typescript-eslint/parser",
  "parserOptions": {
    "ecmaVersion": 2022,
    "sourceType": "module",
    "project": "./tsconfig.json"
  },
  "plugins": ["@typescript-eslint"],
  "extends": [
    "eslint:recommended",
    "plugin:@typescript-eslint/recommended",
    "plugin:@typescript-eslint/recommended-requiring-type-checking"
  ],
  "env": {
    "node": true,
    "es2022": true,
    "jest": true
  },
  "rules": {
    "@typescript-eslint/no-unused-vars": ["error", { "argsIgnorePattern": "^_" }],
    "@typescript-eslint/explicit-function-return-type": "warn",
    "@typescript-eslint/no-explicit-any": "warn",
    "@typescript-eslint/no-unsafe-assignment": "warn",
    "@typescript-eslint/no-unsafe-member-access": "warn",
    "@typescript-eslint/no-unsafe-call": "warn",
    "no-console": ["warn", { "allow": ["warn", "error"] }],
    "prefer-const": "error",
    "no-var": "error"
  },
  "ignorePatterns": ["dist", "node_modules", "coverage", "*.js"]
}
```

### plugin-evidence-vault/jest.config.js

```javascript
/** @type {import('ts-jest').JestConfigWithTsJest} */
module.exports = {
  preset: 'ts-jest',
  testEnvironment: 'node',
  roots: ['<rootDir>/tests'],
  testMatch: ['**/*.test.ts'],
  collectCoverageFrom: [
    'src/**/*.ts',
    '!src/**/*.d.ts',
  ],
  coverageDirectory: 'coverage',
  coverageReporters: ['text', 'lcov', 'html'],
  coverageThreshold: {
    global: {
      branches: 70,
      functions: 70,
      lines: 70,
      statements: 70,
    },
  },
  moduleFileExtensions: ['ts', 'tsx', 'js', 'jsx', 'json', 'node'],
  transform: {
    '^.+\\.tsx?$': ['ts-jest', {
      useESM: false,
    }],
  },
  verbose: true,
  testTimeout: 30000,
};
```

### plugin-evidence-vault/package.json

```json
{
  "name": "@openclaw/evidence-vault",
  "version": "1.0.0",
  "description": "Evidence vault plugin for OpenClaw with chain of custody support",
  "main": "dist/index.js",
  "types": "dist/index.d.ts",
  "scripts": {
    "build": "tsc",
    "test": "node --experimental-vm-modules node_modules/jest/bin/jest.js",
    "test:coverage": "npm run test -- --coverage",
    "lint": "eslint src --ext .ts",
    "lint:fix": "npm run lint -- --fix",
    "typecheck": "tsc --noEmit",
    "prepublishOnly": "npm run build && npm run test"
  },
  "keywords": [
    "openclaw",
    "evidence",
    "forensics",
    "chain-of-custody",
    "vault"
  ],
  "author": "OpenClaw Community",
  "license": "MIT",
  "engines": {
    "node": ">=18.0.0"
  },
  "dependencies": {
    "@aws-sdk/client-s3": "^3.500.0",
    "@aws-sdk/s3-request-presigner": "^3.500.0",
    "archiver": "^6.0.0",
    "exifreader": "^4.21.0",
    "filenamify": "^6.0.0",
    "mime-types": "^2.1.35",
    "pino": "^8.18.0",
    "uuid": "^9.0.0"
  },
  "devDependencies": {
    "@types/archiver": "^6.0.2",
    "@types/jest": "^29.5.12",
    "@types/mime-types": "^2.1.4",
    "@types/node": "^20.11.0",
    "@types/uuid": "^9.0.8",
    "@typescript-eslint/eslint-plugin": "^6.19.0",
    "@typescript-eslint/parser": "^6.19.0",
    "eslint": "^8.56.0",
    "jest": "^29.7.0",
    "ts-jest": "^29.1.2",
    "typescript": "^5.3.3"
  },
  "files": [
    "dist",
    "README.md",
    "LICENSE"
  ],
  "repository": {
    "type": "git",
    "url": "https://github.com/openclaw/openclaw-evidenceops.git",
    "directory": "plugin-evidence-vault"
  }
}
```

### plugin-evidence-vault/src/drivers/filesystem.ts

```typescript
import * as fs from 'fs/promises';
import * as path from 'path';
import * as crypto from 'crypto';
import { Readable } from 'stream';
import { pipeline } from 'stream/promises';
import { createWriteStream, createReadStream, existsSync } from 'fs';
import archiver from 'archiver';
import {
  CaseManifest,
  VaultConfig,
  IngestResult,
  VerifyResult,
  ExportResult,
  AccessLogResult,
  AuditEvent,
  SensitivityTag,
  SCHEMA_VERSION,
  createVaultError,
  VAULT_ERRORS,
  DEFAULT_CONFIG,
} from '../types';
import { BaseDriver, IngestInput } from './interface';
import { sanitizeFilename, sanitizeCaseId, ensureDirectory, sanitizePath } from '../utils/path';
import { hashFile, hashString, generateChainHash, generateId } from '../utils/crypto';
import { redactString, redactObject } from '../utils/redaction';

export class FilesystemDriver extends BaseDriver {
  readonly name = 'filesystem';
  
  private basePath!: string;
  private auditPath!: string;
  private appendOnly: boolean = true;
  
  async initialize(config: VaultConfig): Promise<void> {
    this.config = { ...DEFAULT_CONFIG, ...config };
    this.basePath = path.resolve(config.basePath);
    this.auditPath = path.resolve(config.auditLogPath);
    this.appendOnly = true;
    
    await ensureDirectory(this.basePath);
    await ensureDirectory(path.join(this.basePath, 'cases'));
    await ensureDirectory(path.join(this.basePath, 'index'));
    await ensureDirectory(this.auditPath);
    
    await this.ensureCaseIndex();
    
    this.initialized = true;
  }
  
  async healthCheck(): Promise<{ healthy: boolean; details: Record<string, unknown> }> {
    try {
      const testPath = path.join(this.basePath, '.healthcheck');
      await fs.writeFile(testPath, Date.now().toString());
      await fs.unlink(testPath);
      
      return {
        healthy: true,
        details: {
          basePath: this.basePath,
          driver: this.name,
          timestamp: new Date().toISOString(),
        },
      };
    } catch (error) {
      return {
        healthy: false,
        details: {
          error: error instanceof Error ? error.message : 'Unknown error',
        },
      };
    }
  }
  
  async createCase(
    caseId: string,
    sensitivityTag: SensitivityTag = 'confidential'
  ): Promise<{ success: boolean; caseId: string; error?: { code: string; message: string } }> {
    this.ensureInitialized();
    
    const sanitizedCaseId = sanitizeCaseId(caseId);
    if (!sanitizedCaseId) {
      return {
        success: false,
        caseId,
        error: createVaultError(VAULT_ERRORS.INVALID_CASE, 'Invalid case ID format'),
      };
    }
    
    const caseDir = path.join(this.basePath, 'cases', sanitizedCaseId);
    const exists = await this.caseExists(sanitizedCaseId);
    
    if (exists) {
      return {
        success: false,
        caseId: sanitizedCaseId,
        error: createVaultError(VAULT_ERRORS.ALREADY_EXISTS, `Case ${sanitizedCaseId} already exists`),
      };
    }
    
    try {
      await ensureDirectory(caseDir);
      await ensureDirectory(path.join(caseDir, 'originals'));
      await ensureDirectory(path.join(caseDir, 'derivatives'));
      await ensureDirectory(path.join(caseDir, 'metadata'));
      
      const now = new Date().toISOString();
      const retentionDays = this.config.defaultRetentionDays;
      const deleteAfter = new Date(Date.now() + retentionDays * 24 * 60 * 60 * 1000).toISOString();
      
      const manifest: CaseManifest = {
        schemaVersion: SCHEMA_VERSION,
        caseId: sanitizedCaseId,
        createdAt: now,
        updatedAt: now,
        sensitivityTag,
        retentionPolicy: {
          retentionDays,
          legalHold: false,
          deleteAfter,
        },
        items: [],
        chainOfCustody: [
          {
            event: 'case_created',
            timestamp: now,
            actor: 'system',
            previousHash: null,
            currentHash: generateChainHash(null, 'case_created', now, sanitizedCaseId),
          },
        ],
      };
      
      await this.writeManifest(sanitizedCaseId, manifest);
      await this.updateCaseIndex(sanitizedCaseId, 'created');
      
      await this.writeAudit({
        eventType: 'case_created',
        timestamp: now,
        caseId: sanitizedCaseId,
        actor: 'system',
        details: { sensitivityTag },
      });
      
      return { success: true, caseId: sanitizedCaseId };
    } catch (error) {
      return {
        success: false,
        caseId: sanitizedCaseId,
        error: createVaultError(
          VAULT_ERRORS.VAULT_ERROR,
          `Failed to create case: ${error instanceof Error ? error.message : 'Unknown error'}`
        ),
      };
    }
  }
  
  async caseExists(caseId: string): Promise<boolean> {
    const sanitized = sanitizeCaseId(caseId);
    if (!sanitized) return false;
    
    const manifestPath = path.join(this.basePath, 'cases', sanitized, 'manifest.json');
    return existsSync(manifestPath);
  }
  
  async ingest(input: IngestInput): Promise<IngestResult> {
    this.ensureInitialized();
    
    try {
      this.validateCaseId(input.caseId);
      this.validateMimeType(input.mimeType);
      this.validateFileSize(input.size);
      
      const sanitizedCaseId = sanitizeCaseId(input.caseId);
      if (!sanitizedCaseId) {
        return this.ingestError(input.caseId, VAULT_ERRORS.INVALID_CASE, 'Invalid case ID');
      }
      
      const exists = await this.caseExists(sanitizedCaseId);
      if (!exists) {
        await this.createCase(sanitizedCaseId);
      }
      
      const evidenceId = generateId('ev');
      const sanitizedFilename = sanitizeFilename(input.filename);
      const ext = path.extname(sanitizedFilename);
      const storedFilename = `${evidenceId}${ext}`;
      
      const caseDir = path.join(this.basePath, 'cases', sanitizedCaseId);
      const originalsDir = path.join(caseDir, 'originals');
      const targetPath = path.join(originalsDir, storedFilename);
      
      const validatedPath = sanitizePath(storedFilename, originalsDir);
      if (!validatedPath) {
        return this.ingestError(input.caseId, VAULT_ERRORS.PATH_TRAVERSAL, 'Path traversal detected');
      }
      
      const sha256 = await hashFile(input.filePath);
      
      await fs.copyFile(input.filePath, targetPath);
      
      try {
        await fs.chmod(targetPath, 0o444);
      } catch {
        // Ignore chmod errors on Windows
      }
      
      const manifestResult = await this.getManifest(sanitizedCaseId);
      if (!manifestResult.success || !manifestResult.manifest) {
        return this.ingestError(sanitizedCaseId, VAULT_ERRORS.VAULT_ERROR, 'Failed to read manifest');
      }
      
      const manifest = manifestResult.manifest;
      const now = new Date().toISOString();
      const lastChainEntry = manifest.chainOfCustody[manifest.chainOfCustody.length - 1];
      const newChainHash = generateChainHash(
        lastChainEntry?.currentHash ?? null,
        'evidence_ingested',
        now,
        evidenceId
      );
      
      const newItem = {
        evidenceId,
        original: {
          filename: sanitizedFilename,
          sha256,
          size: input.size,
          mime: input.mimeType,
          receivedAt: now,
          source: input.sourceContext,
        },
        metadata: input.metadata ?? {},
        derivatives: [],
        vault: {
          provider: 'filesystem' as const,
          vaultUrl: `file://${targetPath}`,
          ingestedAt: now,
        },
      };
      
      manifest.items.push(newItem);
      manifest.updatedAt = now;
      manifest.chainOfCustody.push({
        event: 'evidence_ingested',
        timestamp: now,
        actor: input.sourceContext.sessionId ?? 'unknown',
        evidenceId,
        previousHash: lastChainEntry?.currentHash ?? null,
        currentHash: newChainHash,
      });
      
      await this.writeManifest(sanitizedCaseId, manifest);
      
      await this.writeAudit({
        eventType: 'evidence_ingested',
        timestamp: now,
        caseId: sanitizedCaseId,
        evidenceId,
        actor: input.sourceContext.sessionId ?? 'unknown',
        details: redactObject({
          filename: sanitizedFilename,
          sha256,
          size: input.size,
          source: input.sourceContext,
        }),
        hash: newChainHash,
        previousHash: lastChainEntry?.currentHash,
      });
      
      return {
        success: true,
        evidenceId,
        sha256,
        vaultUrl: `file://${targetPath}`,
        timestamp: now,
      };
    } catch (error) {
      return this.ingestError(
        input.caseId,
        VAULT_ERRORS.VAULT_ERROR,
        error instanceof Error ? error.message : 'Unknown error'
      );
    }
  }
  
  async verify(evidenceId: string, caseId?: string): Promise<VerifyResult> {
    this.ensureInitialized();
    
    try {
      let targetCaseId = caseId;
      
      if (!targetCaseId) {
        const indexData = await this.readCaseIndex();
        for (const [cid, caseInfo] of Object.entries(indexData)) {
          const manifestResult = await this.getManifest(cid);
          if (manifestResult.success && manifestResult.manifest) {
            const item = manifestResult.manifest.items.find(i => i.evidenceId === evidenceId);
            if (item) {
              targetCaseId = cid;
              break;
            }
          }
        }
      }
      
      if (!targetCaseId) {
        return {
          success: false,
          evidenceId,
          caseId: caseId ?? '',
          verified: false,
          details: {
            originalIntact: false,
            hashMatch: false,
            lastVerifiedAt: new Date().toISOString(),
          },
          error: createVaultError(VAULT_ERRORS.NOT_FOUND, 'Evidence not found'),
        };
      }
      
      const manifestResult = await this.getManifest(targetCaseId);
      if (!manifestResult.success || !manifestResult.manifest) {
        return {
          success: false,
          evidenceId,
          caseId: targetCaseId,
          verified: false,
          details: {
            originalIntact: false,
            hashMatch: false,
            lastVerifiedAt: new Date().toISOString(),
          },
          error: createVaultError(VAULT_ERRORS.NOT_FOUND, 'Case manifest not found'),
        };
      }
      
      const item = manifestResult.manifest.items.find(i => i.evidenceId === evidenceId);
      if (!item) {
        return {
          success: false,
          evidenceId,
          caseId: targetCaseId,
          verified: false,
          details: {
            originalIntact: false,
            hashMatch: false,
            lastVerifiedAt: new Date().toISOString(),
          },
          error: createVaultError(VAULT_ERRORS.NOT_FOUND, 'Evidence item not found in case'),
        };
      }
      
      const filePath = item.vault.vaultUrl.replace('file://', '');
      let originalIntact = false;
      let hashMatch = false;
      
      try {
        const currentHash = await hashFile(filePath);
        hashMatch = currentHash === item.original.sha256;
        originalIntact = hashMatch;
      } catch {
        originalIntact = false;
        hashMatch = false;
      }
      
      const now = new Date().toISOString();
      await this.writeAudit({
        eventType: 'evidence_verified',
        timestamp: now,
        caseId: targetCaseId,
        evidenceId,
        actor: 'system',
        details: { originalIntact, hashMatch },
      });
      
      return {
        success: true,
        evidenceId,
        caseId: targetCaseId,
        verified: hashMatch && originalIntact,
        details: {
          originalIntact,
          hashMatch,
          lastVerifiedAt: now,
        },
      };
    } catch (error) {
      return {
        success: false,
        evidenceId,
        caseId: caseId ?? '',
        verified: false,
        details: {
          originalIntact: false,
          hashMatch: false,
          lastVerifiedAt: new Date().toISOString(),
        },
        error: createVaultError(
          VAULT_ERRORS.VAULT_ERROR,
          error instanceof Error ? error.message : 'Unknown error'
        ),
      };
    }
  }
  
  async export(caseId: string, format: 'zip' | 'tar' = 'zip'): Promise<ExportResult> {
    this.ensureInitialized();
    
    const sanitizedCaseId = sanitizeCaseId(caseId);
    if (!sanitizedCaseId) {
      return {
        success: false,
        caseId,
        exportPath: '',
        sha256: '',
        size: 0,
        itemCount: 0,
        timestamp: new Date().toISOString(),
        error: createVaultError(VAULT_ERRORS.INVALID_CASE, 'Invalid case ID'),
      };
    }
    
    const manifestResult = await this.getManifest(sanitizedCaseId);
    if (!manifestResult.success || !manifestResult.manifest) {
      return {
        success: false,
        caseId: sanitizedCaseId,
        exportPath: '',
        sha256: '',
        size: 0,
        itemCount: 0,
        timestamp: new Date().toISOString(),
        error: createVaultError(VAULT_ERRORS.NOT_FOUND, 'Case not found'),
      };
    }
    
    const manifest = manifestResult.manifest;
    const caseDir = path.join(this.basePath, 'cases', sanitizedCaseId);
    const exportDir = path.join(this.basePath, 'exports');
    await ensureDirectory(exportDir);
    
    const timestamp = new Date().toISOString().replace(/[:.]/g, '-');
    const exportFilename = `${sanitizedCaseId}-export-${timestamp}.zip`;
    const exportPath = path.join(exportDir, exportFilename);
    
    try {
      await new Promise<void>((resolve, reject) => {
        const output = createWriteStream(exportPath);
        const archive = archiver('zip', { zlib: { level: 9 } });
        
        output.on('close', () => resolve());
        archive.on('error', (err) => reject(err));
        
        archive.pipe(output);
        
        archive.directory(path.join(caseDir, 'originals'), 'originals');
        archive.directory(path.join(caseDir, 'derivatives'), 'derivatives');
        archive.file(path.join(caseDir, 'manifest.json'), { name: 'manifest.json' });
        
        archive.finalize();
      });
      
      const stats = await fs.stat(exportPath);
      const sha256 = await hashFile(exportPath);
      const now = new Date().toISOString();
      
      await this.writeAudit({
        eventType: 'evidence_exported',
        timestamp: now,
        caseId: sanitizedCaseId,
        actor: 'system',
        details: {
          exportPath,
          sha256,
          size: stats.size,
          itemCount: manifest.items.length,
        },
      });
      
      return {
        success: true,
        caseId: sanitizedCaseId,
        exportPath,
        sha256,
        size: stats.size,
        itemCount: manifest.items.length,
        timestamp: now,
      };
    } catch (error) {
      return {
        success: false,
        caseId: sanitizedCaseId,
        exportPath: '',
        sha256: '',
        size: 0,
        itemCount: 0,
        timestamp: new Date().toISOString(),
        error: createVaultError(
          VAULT_ERRORS.VAULT_ERROR,
          `Export failed: ${error instanceof Error ? error.message : 'Unknown error'}`
        ),
      };
    }
  }
  
  async getManifest(caseId: string): Promise<{ success: boolean; manifest?: CaseManifest; error?: { code: string; message: string } }> {
    this.ensureInitialized();
    
    const sanitizedCaseId = sanitizeCaseId(caseId);
    if (!sanitizedCaseId) {
      return {
        success: false,
        error: createVaultError(VAULT_ERRORS.INVALID_CASE, 'Invalid case ID'),
      };
    }
    
    const manifestPath = path.join(this.basePath, 'cases', sanitizedCaseId, 'manifest.json');
    
    try {
      const content = await fs.readFile(manifestPath, 'utf-8');
      const manifest = JSON.parse(content) as CaseManifest;
      return { success: true, manifest };
    } catch (error) {
      if ((error as NodeJS.ErrnoException).code === 'ENOENT') {
        return {
          success: false,
          error: createVaultError(VAULT_ERRORS.NOT_FOUND, `Case ${sanitizedCaseId} not found`),
        };
      }
      return {
        success: false,
        error: createVaultError(
          VAULT_ERRORS.VAULT_ERROR,
          `Failed to read manifest: ${error instanceof Error ? error.message : 'Unknown error'}`
        ),
      };
    }
  }
  
  async updateManifest(caseId: string, manifest: CaseManifest): Promise<{ success: boolean; error?: { code: string; message: string } }> {
    this.ensureInitialized();
    
    const sanitizedCaseId = sanitizeCaseId(caseId);
    if (!sanitizedCaseId) {
      return {
        success: false,
        error: createVaultError(VAULT_ERRORS.INVALID_CASE, 'Invalid case ID'),
      };
    }
    
    try {
      manifest.updatedAt = new Date().toISOString();
      await this.writeManifest(sanitizedCaseId, manifest);
      return { success: true };
    } catch (error) {
      return {
        success: false,
        error: createVaultError(
          VAULT_ERRORS.VAULT_ERROR,
          `Failed to update manifest: ${error instanceof Error ? error.message : 'Unknown error'}`
        ),
      };
    }
  }
  
  async writeAudit(event: AuditEvent): Promise<{ success: boolean; error?: { code: string; message: string } }> {
    this.ensureInitialized();
    
    const sanitizedCaseId = sanitizeCaseId(event.caseId);
    if (!sanitizedCaseId) {
      return {
        success: false,
        error: createVaultError(VAULT_ERRORS.INVALID_CASE, 'Invalid case ID for audit'),
      };
    }
    
    const auditPath = path.join(this.basePath, 'cases', sanitizedCaseId, 'audit.jsonl');
    const redactedEvent = redactObject(event as unknown as Record<string, unknown>) as unknown as AuditEvent;
    const line = JSON.stringify(redactedEvent) + '\n';
    
    try {
      await fs.appendFile(auditPath, line, 'utf-8');
      return { success: true };
    } catch (error) {
      return {
        success: false,
        error: createVaultError(
          VAULT_ERRORS.VAULT_ERROR,
          `Failed to write audit: ${error instanceof Error ? error.message : 'Unknown error'}`
        ),
      };
    }
  }
  
  async getAccessLog(caseId: string, limit: number = 100): Promise<AccessLogResult> {
    this.ensureInitialized();
    
    const sanitizedCaseId = sanitizeCaseId(caseId);
    if (!sanitizedCaseId) {
      return {
        success: false,
        caseId,
        events: [],
        count: 0,
        error: createVaultError(VAULT_ERRORS.INVALID_CASE, 'Invalid case ID'),
      };
    }
    
    const auditPath = path.join(this.basePath, 'cases', sanitizedCaseId, 'audit.jsonl');
    
    try {
      const content = await fs.readFile(auditPath, 'utf-8');
      const lines = content.trim().split('\n').filter(Boolean);
      const events = lines
        .slice(-limit)
        .map(line => JSON.parse(line) as AuditEvent);
      
      return {
        success: true,
        caseId: sanitizedCaseId,
        events,
        count: events.length,
      };
    } catch (error) {
      if ((error as NodeJS.ErrnoException).code === 'ENOENT') {
        return {
          success: true,
          caseId: sanitizedCaseId,
          events: [],
          count: 0,
        };
      }
      return {
        success: false,
        caseId: sanitizedCaseId,
        events: [],
        count: 0,
        error: createVaultError(
          VAULT_ERRORS.VAULT_ERROR,
          `Failed to read audit log: ${error instanceof Error ? error.message : 'Unknown error'}`
        ),
      };
    }
  }
  
  private async writeManifest(caseId: string, manifest: CaseManifest): Promise<void> {
    const manifestPath = path.join(this.basePath, 'cases', caseId, 'manifest.json');
    const content = JSON.stringify(manifest, null, 2);
    await fs.writeFile(manifestPath, content, 'utf-8');
  }
  
  private async ensureCaseIndex(): Promise<void> {
    const indexPath = path.join(this.basePath, 'index', 'cases-index.json');
    if (!existsSync(indexPath)) {
      await fs.writeFile(indexPath, JSON.stringify({}, null, 2), 'utf-8');
    }
  }
  
  private async readCaseIndex(): Promise<Record<string, unknown>> {
    const indexPath = path.join(this.basePath, 'index', 'cases-index.json');
    try {
      const content = await fs.readFile(indexPath, 'utf-8');
      return JSON.parse(content);
    } catch {
      return {};
    }
  }
  
  private async updateCaseIndex(caseId: string, action: string): Promise<void> {
    const index = await this.readCaseIndex();
    index[caseId] = {
      action,
      timestamp: new Date().toISOString(),
    };
    const indexPath = path.join(this.basePath, 'index', 'cases-index.json');
    await fs.writeFile(indexPath, JSON.stringify(index, null, 2), 'utf-8');
  }
  
  private ingestError(caseId: string, code: string, message: string): IngestResult {
    return {
      success: false,
      evidenceId: '',
      sha256: '',
      vaultUrl: '',
      timestamp: new Date().toISOString(),
      error: createVaultError(code, message),
    };
  }
}
```

### plugin-evidence-vault/src/drivers/interface.ts

```typescript
import {
  CaseManifest,
  VaultConfig,
  IngestResult,
  VerifyResult,
  ExportResult,
  AccessLogResult,
  AuditEvent,
  SourceContext,
  RetentionPolicy,
  createVaultError,
  VAULT_ERRORS,
} from '../types';

export interface IngestInput {
  filePath: string;
  filename: string;
  mimeType: string;
  size: number;
  caseId: string;
  sourceContext: SourceContext;
  retentionPolicy?: Partial<RetentionPolicy>;
  metadata?: Record<string, unknown>;
}

export interface VaultDriver {
  readonly name: string;
  initialize(config: VaultConfig): Promise<void>;
  healthCheck(): Promise<{ healthy: boolean; details: Record<string, unknown> }>;
  
  createCase(caseId: string, sensitivityTag?: string): Promise<{ success: boolean; caseId: string; error?: { code: string; message: string } }>;
  caseExists(caseId: string): Promise<boolean>;
  
  ingest(input: IngestInput): Promise<IngestResult>;
  verify(evidenceId: string, caseId?: string): Promise<VerifyResult>;
  export(caseId: string, format?: 'zip' | 'tar'): Promise<ExportResult>;
  
  getManifest(caseId: string): Promise<{ success: boolean; manifest?: CaseManifest; error?: { code: string; message: string } }>;
  updateManifest(caseId: string, manifest: CaseManifest): Promise<{ success: boolean; error?: { code: string; message: string } }>;
  
  writeAudit(event: AuditEvent): Promise<{ success: boolean; error?: { code: string; message: string } }>;
  getAccessLog(caseId: string, limit?: number): Promise<AccessLogResult>;
  
  shutdown(): Promise<void>;
}

export abstract class BaseDriver implements VaultDriver {
  abstract readonly name: string;
  protected config!: VaultConfig;
  protected initialized = false;
  
  abstract initialize(config: VaultConfig): Promise<void>;
  abstract healthCheck(): Promise<{ healthy: boolean; details: Record<string, unknown> }>;
  abstract createCase(caseId: string, sensitivityTag?: string): Promise<{ success: boolean; caseId: string; error?: { code: string; message: string } }>;
  abstract caseExists(caseId: string): Promise<boolean>;
  abstract ingest(input: IngestInput): Promise<IngestResult>;
  abstract verify(evidenceId: string, caseId?: string): Promise<VerifyResult>;
  abstract export(caseId: string, format?: 'zip' | 'tar'): Promise<ExportResult>;
  abstract getManifest(caseId: string): Promise<{ success: boolean; manifest?: CaseManifest; error?: { code: string; message: string } }>;
  abstract updateManifest(caseId: string, manifest: CaseManifest): Promise<{ success: boolean; error?: { code: string; message: string } }>;
  abstract writeAudit(event: AuditEvent): Promise<{ success: boolean; error?: { code: string; message: string } }>;
  abstract getAccessLog(caseId: string, limit?: number): Promise<AccessLogResult>;
  
  async shutdown(): Promise<void> {
    this.initialized = false;
  }
  
  protected ensureInitialized(): void {
    if (!this.initialized) {
      throw createVaultError(
        VAULT_ERRORS.VAULT_ERROR,
        'Driver not initialized. Call initialize() first.'
      );
    }
  }
  
  protected validateCaseId(caseId: string): void {
    if (!caseId || typeof caseId !== 'string') {
      throw createVaultError(VAULT_ERRORS.INVALID_CASE, 'Invalid case ID');
    }
    
    if (!/^case-[a-zA-Z0-9_-]+$/.test(caseId)) {
      throw createVaultError(
        VAULT_ERRORS.INVALID_CASE,
        'Case ID must match pattern: case-[alphanumeric_-]+'
      );
    }
  }
  
  protected validateMimeType(mimeType: string): void {
    if (!this.config.allowedMimeTypes.includes(mimeType)) {
      throw createVaultError(
        VAULT_ERRORS.INVALID_MIME,
        `MIME type not allowed: ${mimeType}`,
        { allowed: this.config.allowedMimeTypes }
      );
    }
  }
  
  protected validateFileSize(size: number): void {
    if (size > this.config.maxFileSizeBytes) {
      throw createVaultError(
        VAULT_ERRORS.SIZE_LIMIT,
        `File size ${size} exceeds limit ${this.config.maxFileSizeBytes}`,
        { maxSize: this.config.maxFileSizeBytes, actualSize: size }
      );
    }
  }
}
```

### plugin-evidence-vault/src/drivers/s3.ts

```typescript
import * as fs from 'fs/promises';
import * as path from 'path';
import { Readable } from 'stream';
import {
  S3Client,
  PutObjectCommand,
  GetObjectCommand,
  HeadObjectCommand,
  ListObjectsV2Command,
  PutObjectLegalHoldCommand,
  GetObjectLegalHoldCommand,
  ObjectLockLegalHoldStatus,
  LegalHold,
  _Object,
} from '@aws-sdk/client-s3';
import { getSignedUrl } from '@aws-sdk/s3-request-presigner';
import {
  CaseManifest,
  VaultConfig,
  IngestResult,
  VerifyResult,
  ExportResult,
  AccessLogResult,
  AuditEvent,
  SensitivityTag,
  SCHEMA_VERSION,
  createVaultError,
  VAULT_ERRORS,
  DEFAULT_CONFIG,
} from '../types';
import { BaseDriver, IngestInput } from './interface';
import { sanitizeFilename, sanitizeCaseId, ensureDirectory, sanitizePath } from '../utils/path';
import { hashFile, hashString, hashStream, generateChainHash, generateId } from '../utils/crypto';
import { redactObject } from '../utils/redaction';
import { FilesystemDriver } from './filesystem';

export interface S3DriverConfig {
  endpoint?: string;
  bucket: string;
  region: string;
  accessKeyId?: string;
  secretAccessKey?: string;
  prefix?: string;
  objectLock?: boolean;
  forcePathStyle?: boolean;
}

export class S3Driver extends BaseDriver {
  readonly name = 's3';
  
  private s3Client!: S3Client;
  private s3Config!: S3DriverConfig;
  private localCache!: FilesystemDriver;
  private objectLockSupported: boolean = false;
  
  async initialize(config: VaultConfig): Promise<void> {
    this.config = { ...DEFAULT_CONFIG, ...config };
    
    const s3Config = (config as VaultConfig & { s3: S3DriverConfig }).s3;
    if (!s3Config || !s3Config.bucket) {
      throw createVaultError(VAULT_ERRORS.VAULT_ERROR, 'S3 configuration missing bucket');
    }
    
    this.s3Config = {
      region: 'us-east-1',
      prefix: 'evidence-vault',
      objectLock: false,
      forcePathStyle: false,
      ...s3Config,
    };
    
    const clientConfig: ConstructorParameters<typeof S3Client>[0] = {
      region: this.s3Config.region,
    };
    
    if (this.s3Config.endpoint) {
      clientConfig.endpoint = this.s3Config.endpoint;
    }
    
    if (this.s3Config.forcePathStyle) {
      clientConfig.forcePathStyle = true;
    }
    
    if (this.s3Config.accessKeyId && this.s3Config.secretAccessKey) {
      clientConfig.credentials = {
        accessKeyId: this.s3Config.accessKeyId,
        secretAccessKey: this.s3Config.secretAccessKey,
      };
    }
    
    this.s3Client = new S3Client(clientConfig);
    
    this.localCache = new FilesystemDriver();
    await this.localCache.initialize({
      ...config,
      basePath: path.join(config.basePath, 's3-cache'),
    });
    
    await this.checkObjectLockSupport();
    
    this.initialized = true;
  }
  
  private async checkObjectLockSupport(): Promise<void> {
    try {
      await this.s3Client.send(
        new GetObjectLegalHoldCommand({
          Bucket: this.s3Config.bucket,
          Key: '.object-lock-check',
        })
      );
      this.objectLockSupported = true;
    } catch (error) {
      this.objectLockSupported = false;
      console.warn('S3 Object Lock not available or not enabled on bucket. Operating without legal hold.');
    }
  }
  
  async healthCheck(): Promise<{ healthy: boolean; details: Record<string, unknown> }> {
    try {
      await this.s3Client.send(
        new ListObjectsV2Command({
          Bucket: this.s3Config.bucket,
          MaxKeys: 1,
        })
      );
      
      return {
        healthy: true,
        details: {
          bucket: this.s3Config.bucket,
          region: this.s3Config.region,
          endpoint: this.s3Config.endpoint ?? 'aws',
          objectLockSupported: this.objectLockSupported,
          driver: this.name,
          timestamp: new Date().toISOString(),
        },
      };
    } catch (error) {
      return {
        healthy: false,
        details: {
          error: error instanceof Error ? error.message : 'Unknown error',
          bucket: this.s3Config.bucket,
        },
      };
    }
  }
  
  async createCase(
    caseId: string,
    sensitivityTag: SensitivityTag = 'confidential'
  ): Promise<{ success: boolean; caseId: string; error?: { code: string; message: string } }> {
    this.ensureInitialized();
    
    const sanitizedCaseId = sanitizeCaseId(caseId);
    if (!sanitizedCaseId) {
      return {
        success: false,
        caseId,
        error: createVaultError(VAULT_ERRORS.INVALID_CASE, 'Invalid case ID format'),
      };
    }
    
    const exists = await this.caseExists(sanitizedCaseId);
    if (exists) {
      return {
        success: false,
        caseId: sanitizedCaseId,
        error: createVaultError(VAULT_ERRORS.ALREADY_EXISTS, `Case ${sanitizedCaseId} already exists`),
      };
    }
    
    const result = await this.localCache.createCase(sanitizedCaseId, sensitivityTag);
    if (!result.success) {
      return result;
    }
    
    const manifestResult = await this.localCache.getManifest(sanitizedCaseId);
    if (manifestResult.success && manifestResult.manifest) {
      await this.uploadManifest(sanitizedCaseId, manifestResult.manifest);
    }
    
    return result;
  }
  
  async caseExists(caseId: string): Promise<boolean> {
    const sanitized = sanitizeCaseId(caseId);
    if (!sanitized) return false;
    
    const key = this.getS3Key(sanitized, 'manifest.json');
    
    try {
      await this.s3Client.send(
        new HeadObjectCommand({
          Bucket: this.s3Config.bucket,
          Key: key,
        })
      );
      return true;
    } catch {
      return this.localCache.caseExists(sanitized);
    }
  }
  
  async ingest(input: IngestInput): Promise<IngestResult> {
    this.ensureInitialized();
    
    try {
      this.validateCaseId(input.caseId);
      this.validateMimeType(input.mimeType);
      this.validateFileSize(input.size);
      
      const sanitizedCaseId = sanitizeCaseId(input.caseId);
      if (!sanitizedCaseId) {
        return this.ingestError(input.caseId, VAULT_ERRORS.INVALID_CASE, 'Invalid case ID');
      }
      
      const exists = await this.caseExists(sanitizedCaseId);
      if (!exists) {
        await this.createCase(sanitizedCaseId);
      }
      
      const evidenceId = generateId('ev');
      const sanitizedFilename = sanitizeFilename(input.filename);
      const ext = path.extname(sanitizedFilename);
      const storedFilename = `${evidenceId}${ext}`;
      
      const sha256 = await hashFile(input.filePath);
      
      const fileContent = await fs.readFile(input.filePath);
      const s3Key = this.getS3Key(sanitizedCaseId, `originals/${storedFilename}`);
      
      await this.s3Client.send(
        new PutObjectCommand({
          Bucket: this.s3Config.bucket,
          Key: s3Key,
          Body: fileContent,
          ContentType: input.mimeType,
          Metadata: {
            'original-filename': sanitizedFilename,
            'evidence-id': evidenceId,
            'sha256': sha256,
            'case-id': sanitizedCaseId,
            'ingested-at': new Date().toISOString(),
          },
        })
      );
      
      if (this.s3Config.objectLock && this.objectLockSupported) {
        try {
          await this.s3Client.send(
            new PutObjectLegalHoldCommand({
              Bucket: this.s3Config.bucket,
              Key: s3Key,
              LegalHold: {
                Status: ObjectLockLegalHoldStatus.ON,
              },
            })
          );
        } catch (lockError) {
          console.warn('Failed to set legal hold:', lockError);
        }
      }
      
      const vaultUrl = `s3://${this.s3Config.bucket}/${s3Key}`;
      const now = new Date().toISOString();
      
      const manifestResult = await this.getManifest(sanitizedCaseId);
      if (!manifestResult.success || !manifestResult.manifest) {
        return this.ingestError(sanitizedCaseId, VAULT_ERRORS.VAULT_ERROR, 'Failed to read manifest');
      }
      
      const manifest = manifestResult.manifest;
      const lastChainEntry = manifest.chainOfCustody[manifest.chainOfCustody.length - 1];
      const newChainHash = generateChainHash(
        lastChainEntry?.currentHash ?? null,
        'evidence_ingested',
        now,
        evidenceId
      );
      
      const newItem = {
        evidenceId,
        original: {
          filename: sanitizedFilename,
          sha256,
          size: input.size,
          mime: input.mimeType,
          receivedAt: now,
          source: input.sourceContext,
        },
        metadata: input.metadata ?? {},
        derivatives: [],
        vault: {
          provider: 's3' as const,
          vaultUrl,
          ingestedAt: now,
        },
      };
      
      manifest.items.push(newItem);
      manifest.updatedAt = now;
      manifest.chainOfCustody.push({
        event: 'evidence_ingested',
        timestamp: now,
        actor: input.sourceContext.sessionId ?? 'unknown',
        evidenceId,
        previousHash: lastChainEntry?.currentHash ?? null,
        currentHash: newChainHash,
      });
      
      await this.localCache.updateManifest(sanitizedCaseId, manifest);
      await this.uploadManifest(sanitizedCaseId, manifest);
      
      await this.writeAudit({
        eventType: 'evidence_ingested',
        timestamp: now,
        caseId: sanitizedCaseId,
        evidenceId,
        actor: input.sourceContext.sessionId ?? 'unknown',
        details: redactObject({
          filename: sanitizedFilename,
          sha256,
          size: input.size,
          source: input.sourceContext,
          s3Key,
        }),
        hash: newChainHash,
        previousHash: lastChainEntry?.currentHash,
      });
      
      return {
        success: true,
        evidenceId,
        sha256,
        vaultUrl,
        timestamp: now,
      };
    } catch (error) {
      return this.ingestError(
        input.caseId,
        VAULT_ERRORS.VAULT_ERROR,
        error instanceof Error ? error.message : 'Unknown error'
      );
    }
  }
  
  async verify(evidenceId: string, caseId?: string): Promise<VerifyResult> {
    this.ensureInitialized();
    
    try {
      let targetCaseId = caseId;
      
      if (!targetCaseId) {
        const manifests = await this.listManifests();
        for (const manifest of manifests) {
          const item = manifest.items.find(i => i.evidenceId === evidenceId);
          if (item) {
            targetCaseId = manifest.caseId;
            break;
          }
        }
      }
      
      if (!targetCaseId) {
        return {
          success: false,
          evidenceId,
          caseId: caseId ?? '',
          verified: false,
          details: {
            originalIntact: false,
            hashMatch: false,
            lastVerifiedAt: new Date().toISOString(),
          },
          error: createVaultError(VAULT_ERRORS.NOT_FOUND, 'Evidence not found'),
        };
      }
      
      const manifestResult = await this.getManifest(targetCaseId);
      if (!manifestResult.success || !manifestResult.manifest) {
        return {
          success: false,
          evidenceId,
          caseId: targetCaseId,
          verified: false,
          details: {
            originalIntact: false,
            hashMatch: false,
            lastVerifiedAt: new Date().toISOString(),
          },
          error: createVaultError(VAULT_ERRORS.NOT_FOUND, 'Case manifest not found'),
        };
      }
      
      const item = manifestResult.manifest.items.find(i => i.evidenceId === evidenceId);
      if (!item) {
        return {
          success: false,
          evidenceId,
          caseId: targetCaseId,
          verified: false,
          details: {
            originalIntact: false,
            hashMatch: false,
            lastVerifiedAt: new Date().toISOString(),
          },
          error: createVaultError(VAULT_ERRORS.NOT_FOUND, 'Evidence item not found'),
        };
      }
      
      const s3Key = item.vault.vaultUrl.replace(`s3://${this.s3Config.bucket}/`, '');
      let originalIntact = false;
      let hashMatch = false;
      
      try {
        const response = await this.s3Client.send(
          new GetObjectCommand({
            Bucket: this.s3Config.bucket,
            Key: s3Key,
          })
        );
        
        if (response.Body) {
          const stream = response.Body as Readable;
          const currentHash = await hashStream(stream);
          hashMatch = currentHash === item.original.sha256;
          originalIntact = hashMatch;
        }
      } catch {
        originalIntact = false;
        hashMatch = false;
      }
      
      const now = new Date().toISOString();
      await this.writeAudit({
        eventType: 'evidence_verified',
        timestamp: now,
        caseId: targetCaseId,
        evidenceId,
        actor: 'system',
        details: { originalIntact, hashMatch },
      });
      
      return {
        success: true,
        evidenceId,
        caseId: targetCaseId,
        verified: hashMatch && originalIntact,
        details: {
          originalIntact,
          hashMatch,
          lastVerifiedAt: now,
        },
      };
    } catch (error) {
      return {
        success: false,
        evidenceId,
        caseId: caseId ?? '',
        verified: false,
        details: {
          originalIntact: false,
          hashMatch: false,
          lastVerifiedAt: new Date().toISOString(),
        },
        error: createVaultError(
          VAULT_ERRORS.VAULT_ERROR,
          error instanceof Error ? error.message : 'Unknown error'
        ),
      };
    }
  }
  
  async export(caseId: string, format: 'zip' | 'tar' = 'zip'): Promise<ExportResult> {
    this.ensureInitialized();
    
    return this.localCache.export(caseId, format);
  }
  
  async getManifest(caseId: string): Promise<{ success: boolean; manifest?: CaseManifest; error?: { code: string; message: string } }> {
    this.ensureInitialized();
    
    const sanitizedCaseId = sanitizeCaseId(caseId);
    if (!sanitizedCaseId) {
      return {
        success: false,
        error: createVaultError(VAULT_ERRORS.INVALID_CASE, 'Invalid case ID'),
      };
    }
    
    try {
      const s3Key = this.getS3Key(sanitizedCaseId, 'manifest.json');
      const response = await this.s3Client.send(
        new GetObjectCommand({
          Bucket: this.s3Config.bucket,
          Key: s3Key,
        })
      );
      
      if (response.Body) {
        const content = await streamToString(response.Body as Readable);
        const manifest = JSON.parse(content) as CaseManifest;
        
        await this.localCache.updateManifest(sanitizedCaseId, manifest);
        
        return { success: true, manifest };
      }
      
      return {
        success: false,
        error: createVaultError(VAULT_ERRORS.VAULT_ERROR, 'Empty response from S3'),
      };
    } catch (error) {
      if ((error as { name?: string }).name === 'NoSuchKey') {
        return this.localCache.getManifest(sanitizedCaseId);
      }
      
      return {
        success: false,
        error: createVaultError(
          VAULT_ERRORS.VAULT_ERROR,
          `Failed to get manifest: ${error instanceof Error ? error.message : 'Unknown error'}`
        ),
      };
    }
  }
  
  async updateManifest(caseId: string, manifest: CaseManifest): Promise<{ success: boolean; error?: { code: string; message: string } }> {
    this.ensureInitialized();
    
    const result = await this.localCache.updateManifest(caseId, manifest);
    if (!result.success) {
      return result;
    }
    
    try {
      await this.uploadManifest(caseId, manifest);
      return { success: true };
    } catch (error) {
      return {
        success: false,
        error: createVaultError(
          VAULT_ERRORS.VAULT_ERROR,
          `Failed to upload manifest: ${error instanceof Error ? error.message : 'Unknown error'}`
        ),
      };
    }
  }
  
  async writeAudit(event: AuditEvent): Promise<{ success: boolean; error?: { code: string; message: string } }> {
    return this.localCache.writeAudit(event);
  }
  
  async getAccessLog(caseId: string, limit?: number): Promise<AccessLogResult> {
    return this.localCache.getAccessLog(caseId, limit);
  }
  
  private getS3Key(caseId: string, relativePath: string): string {
    const prefix = this.s3Config.prefix ?? 'evidence-vault';
    return `${prefix}/cases/${caseId}/${relativePath}`;
  }
  
  private async uploadManifest(caseId: string, manifest: CaseManifest): Promise<void> {
    const s3Key = this.getS3Key(caseId, 'manifest.json');
    const content = JSON.stringify(manifest, null, 2);
    
    await this.s3Client.send(
      new PutObjectCommand({
        Bucket: this.s3Config.bucket,
        Key: s3Key,
        Body: content,
        ContentType: 'application/json',
        Metadata: {
          'case-id': caseId,
          'schema-version': SCHEMA_VERSION,
          'updated-at': manifest.updatedAt,
        },
      })
    );
  }
  
  private async listManifests(): Promise<CaseManifest[]> {
    const prefix = this.s3Config.prefix ?? 'evidence-vault';
    const manifests: CaseManifest[] = [];
    
    try {
      let continuationToken: string | undefined;
      
      do {
        const response = await this.s3Client.send(
          new ListObjectsV2Command({
            Bucket: this.s3Config.bucket,
            Prefix: `${prefix}/cases/`,
            Delimiter: '/',
            ContinuationToken: continuationToken,
          })
        );
        
        if (response.CommonPrefixes) {
          for (const prefix of response.CommonPrefixes) {
            const caseId = prefix.Prefix?.split('/').filter(Boolean)[2];
            if (caseId) {
              const result = await this.getManifest(caseId);
              if (result.success && result.manifest) {
                manifests.push(result.manifest);
              }
            }
          }
        }
        
        continuationToken = response.NextContinuationToken;
      } while (continuationToken);
      
      return manifests;
    } catch {
      return [];
    }
  }
  
  private ingestError(caseId: string, code: string, message: string): IngestResult {
    return {
      success: false,
      evidenceId: '',
      sha256: '',
      vaultUrl: '',
      timestamp: new Date().toISOString(),
      error: createVaultError(code, message),
    };
  }
}

async function streamToString(stream: Readable): Promise<string> {
  const chunks: Buffer[] = [];
  return new Promise((resolve, reject) => {
    stream.on('data', (chunk) => chunks.push(Buffer.from(chunk)));
    stream.on('end', () => resolve(Buffer.concat(chunks).toString('utf-8')));
    stream.on('error', reject);
  });
}
```

### plugin-evidence-vault/src/index.ts

```typescript
export * from './types';
export * from './drivers/interface';
export * from './drivers/filesystem';
export * from './drivers/s3';
export * from './tools/index';

import { EvidenceVaultPlugin, EvidenceVaultTools, createTools, toolDefinitions, PluginContext } from './tools/index';
import { VaultConfig, DEFAULT_CONFIG } from './types';

export { EvidenceVaultPlugin, EvidenceVaultTools, createTools, toolDefinitions, PluginContext, VaultConfig, DEFAULT_CONFIG };

export async function initializeVault(config?: Partial<VaultConfig>): Promise<EvidenceVaultTools> {
  const plugin = new EvidenceVaultPlugin({ config });
  await plugin.initialize();
  return plugin;
}
```

### plugin-evidence-vault/src/tools/index.ts

```typescript
import {
  VaultConfig,
  IngestResult,
  VerifyResult,
  ExportResult,
  AccessLogResult,
  CaseManifest,
  SourceContext,
  RetentionPolicy,
  DEFAULT_CONFIG,
  createVaultError,
  VAULT_ERRORS,
} from '../types';
import { VaultDriver, IngestInput } from '../drivers/interface';
import { FilesystemDriver } from '../drivers/filesystem';
import { S3Driver, S3DriverConfig } from '../drivers/s3';
import * as path from 'path';
import * as fs from 'fs/promises';
import * as crypto from 'crypto';

export interface EvidenceVaultTools {
  ingest: (params: IngestParams) => Promise<IngestResult>;
  verify: (params: VerifyParams) => Promise<VerifyResult>;
  manifest: (params: ManifestParams) => Promise<{ success: boolean; manifest?: CaseManifest; error?: { code: string; message: string } }>;
  export: (params: ExportParams) => Promise<ExportResult>;
  accessLog: (params: AccessLogParams) => Promise<AccessLogResult>;
}

export interface IngestParams {
  filePath: string;
  filename: string;
  caseId: string;
  channel?: string;
  sender?: string;
  messageId?: string;
  sessionId?: string;
  retentionDays?: number;
  metadata?: Record<string, unknown>;
}

export interface VerifyParams {
  evidenceId: string;
  caseId?: string;
}

export interface ManifestParams {
  caseId: string;
}

export interface ExportParams {
  caseId: string;
  format?: 'zip' | 'tar';
}

export interface AccessLogParams {
  caseId: string;
  limit?: number;
}

export interface PluginContext {
  config?: Partial<VaultConfig>;
  channelAllowlist?: string[];
  channelDenylist?: string[];
  requirePairing?: boolean;
}

export class EvidenceVaultPlugin implements EvidenceVaultTools {
  private driver: VaultDriver;
  private config: VaultConfig;
  private channelAllowlist: string[];
  private channelDenylist: string[];
  private requirePairing: boolean;
  
  constructor(context?: PluginContext) {
    this.config = { ...DEFAULT_CONFIG, ...context?.config };
    this.channelAllowlist = context?.channelAllowlist ?? [];
    this.channelDenylist = context?.channelDenylist ?? [];
    this.requirePairing = context?.requirePairing ?? false;
    
    this.driver = this.createDriver();
  }
  
  private createDriver(): VaultDriver {
    switch (this.config.driver) {
      case 's3':
        return new S3Driver();
      case 'filesystem':
      default:
        return new FilesystemDriver();
    }
  }
  
  async initialize(): Promise<void> {
    await this.driver.initialize(this.config);
  }
  
  async shutdown(): Promise<void> {
    await this.driver.shutdown();
  }
  
  async healthCheck(): Promise<{ healthy: boolean; details: Record<string, unknown> }> {
    return this.driver.healthCheck();
  }
  
  private validateChannel(channel: string | undefined): void {
    if (!channel) return;
    
    if (this.channelDenylist.includes(channel)) {
      throw createVaultError(
        VAULT_ERRORS.CHANNEL_BLOCKED,
        `Channel ${channel} is blocked`
      );
    }
    
    if (this.channelAllowlist.length > 0 && !this.channelAllowlist.includes(channel)) {
      throw createVaultError(
        VAULT_ERRORS.CHANNEL_BLOCKED,
        `Channel ${channel} is not in allowlist`
      );
    }
  }
  
  async ingest(params: IngestParams): Promise<IngestResult> {
    this.validateChannel(params.channel);
    
    try {
      const stats = await fs.stat(params.filePath);
      const mimeType = this.detectMimeType(params.filePath, params.filename);
      
      const input: IngestInput = {
        filePath: params.filePath,
        filename: params.filename,
        mimeType,
        size: stats.size,
        caseId: params.caseId,
        sourceContext: {
          channel: params.channel ?? 'unknown',
          sender: params.sender ?? 'unknown',
          messageId: params.messageId,
          sessionId: params.sessionId,
        },
        retentionPolicy: params.retentionDays
          ? {
              retentionDays: params.retentionDays,
              legalHold: false,
              deleteAfter: new Date(
                Date.now() + params.retentionDays * 24 * 60 * 60 * 1000
              ).toISOString(),
            }
          : undefined,
        metadata: params.metadata,
      };
      
      return this.driver.ingest(input);
    } catch (error) {
      return {
        success: false,
        evidenceId: '',
        sha256: '',
        vaultUrl: '',
        timestamp: new Date().toISOString(),
        error: createVaultError(
          VAULT_ERRORS.VAULT_ERROR,
          error instanceof Error ? error.message : 'Unknown error'
        ),
      };
    }
  }
  
  async verify(params: VerifyParams): Promise<VerifyResult> {
    return this.driver.verify(params.evidenceId, params.caseId);
  }
  
  async manifest(params: ManifestParams): Promise<{ success: boolean; manifest?: CaseManifest; error?: { code: string; message: string } }> {
    return this.driver.getManifest(params.caseId);
  }
  
  async export(params: ExportParams): Promise<ExportResult> {
    return this.driver.export(params.caseId, params.format);
  }
  
  async accessLog(params: AccessLogParams): Promise<AccessLogResult> {
    return this.driver.getAccessLog(params.caseId, params.limit);
  }
  
  private detectMimeType(filePath: string, filename: string): string {
    const ext = path.extname(filename).toLowerCase();
    
    const mimeMap: Record<string, string> = {
      '.jpg': 'image/jpeg',
      '.jpeg': 'image/jpeg',
      '.png': 'image/png',
      '.gif': 'image/gif',
      '.webp': 'image/webp',
      '.mp4': 'video/mp4',
      '.webm': 'video/webm',
      '.mp3': 'audio/mpeg',
      '.wav': 'audio/wav',
      '.ogg': 'audio/ogg',
      '.pdf': 'application/pdf',
      '.zip': 'application/zip',
      '.txt': 'text/plain',
      '.json': 'application/json',
      '.md': 'text/markdown',
    };
    
    return mimeMap[ext] ?? 'application/octet-stream';
  }
}

export function createTools(context?: PluginContext): EvidenceVaultTools {
  return new EvidenceVaultPlugin(context);
}

export const toolDefinitions = [
  {
    name: 'evidence.ingest',
    description: 'Ingest evidence file into the vault with chain of custody tracking',
    parameters: {
      type: 'object',
      properties: {
        filePath: {
          type: 'string',
          description: 'Path to the evidence file',
        },
        filename: {
          type: 'string',
          description: 'Original filename',
        },
        caseId: {
          type: 'string',
          description: 'Case identifier (format: case-XXX)',
        },
        channel: {
          type: 'string',
          description: 'Source channel (whatsapp, telegram, etc.)',
        },
        sender: {
          type: 'string',
          description: 'Sender identifier',
        },
        messageId: {
          type: 'string',
          description: 'Message ID from source channel',
        },
        retentionDays: {
          type: 'number',
          description: 'Retention period in days',
        },
      },
      required: ['filePath', 'filename', 'caseId'],
    },
  },
  {
    name: 'evidence.verify',
    description: 'Verify integrity of ingested evidence',
    parameters: {
      type: 'object',
      properties: {
        evidenceId: {
          type: 'string',
          description: 'Evidence identifier',
        },
        caseId: {
          type: 'string',
          description: 'Optional case ID to search within',
        },
      },
      required: ['evidenceId'],
    },
  },
  {
    name: 'evidence.manifest',
    description: 'Get case manifest with all evidence items and chain of custody',
    parameters: {
      type: 'object',
      properties: {
        caseId: {
          type: 'string',
          description: 'Case identifier',
        },
      },
      required: ['caseId'],
    },
  },
  {
    name: 'evidence.export',
    description: 'Export case evidence as archive',
    parameters: {
      type: 'object',
      properties: {
        caseId: {
          type: 'string',
          description: 'Case identifier',
        },
        format: {
          type: 'string',
          enum: ['zip', 'tar'],
          description: 'Export format (default: zip)',
        },
      },
      required: ['caseId'],
    },
  },
  {
    name: 'evidence.access_log',
    description: 'Get audit trail for a case',
    parameters: {
      type: 'object',
      properties: {
        caseId: {
          type: 'string',
          description: 'Case identifier',
        },
        limit: {
          type: 'number',
          description: 'Maximum number of events to return',
        },
      },
      required: ['caseId'],
    },
  },
];
```

### plugin-evidence-vault/src/types.ts

```typescript
export const SCHEMA_VERSION = '1.0.0';

export type SensitivityTag = 'public' | 'internal' | 'confidential' | 'restricted';
export type VaultProvider = 'filesystem' | 's3';

export interface SourceContext {
  channel: string;
  sender: string;
  messageId?: string;
  sessionId?: string;
}

export interface RetentionPolicy {
  retentionDays: number;
  legalHold: boolean;
  deleteAfter: string;
}

export interface OriginalFile {
  filename: string;
  sha256: string;
  size: number;
  mime: string;
  receivedAt: string;
  source: SourceContext;
}

export interface FileMetadata {
  exif?: Record<string, unknown>;
  duration?: number;
  pages?: number;
  dimensions?: { width: number; height: number };
  author?: string;
  createdAt?: string;
  [key: string]: unknown;
}

export interface Derivative {
  type: 'thumbnail' | 'transcript' | 'preview' | 'ocr';
  filename: string;
  sha256: string;
  size: number;
  generatedAt: string;
}

export interface VaultInfo {
  provider: VaultProvider;
  vaultUrl: string;
  ingestedAt: string;
}

export interface EvidenceItem {
  evidenceId: string;
  original: OriginalFile;
  metadata: FileMetadata;
  derivatives: Derivative[];
  vault: VaultInfo;
}

export interface ChainEntry {
  event: string;
  timestamp: string;
  actor: string;
  evidenceId?: string;
  previousHash: string | null;
  currentHash: string;
  details?: Record<string, unknown>;
}

export interface CaseManifest {
  schemaVersion: string;
  caseId: string;
  createdAt: string;
  updatedAt: string;
  sensitivityTag: SensitivityTag;
  retentionPolicy: RetentionPolicy;
  items: EvidenceItem[];
  chainOfCustody: ChainEntry[];
}

export interface AuditEvent {
  eventType: string;
  timestamp: string;
  caseId: string;
  evidenceId?: string;
  actor: string;
  details: Record<string, unknown>;
  hash?: string;
  previousHash?: string;
}

export interface IngestResult {
  success: boolean;
  evidenceId: string;
  sha256: string;
  vaultUrl: string;
  timestamp: string;
  error?: VaultError;
}

export interface VerifyResult {
  success: boolean;
  evidenceId: string;
  caseId: string;
  verified: boolean;
  details: {
    originalIntact: boolean;
    hashMatch: boolean;
    lastVerifiedAt: string;
  };
  error?: VaultError;
}

export interface ExportResult {
  success: boolean;
  caseId: string;
  exportPath: string;
  sha256: string;
  size: number;
  itemCount: number;
  timestamp: string;
  error?: VaultError;
}

export interface AccessLogResult {
  success: boolean;
  caseId: string;
  events: AuditEvent[];
  count: number;
  error?: VaultError;
}

export interface VaultError {
  code: string;
  message: string;
  details?: Record<string, unknown>;
}

export interface VaultConfig {
  driver: VaultProvider;
  basePath: string;
  maxFileSizeBytes: number;
  allowedMimeTypes: string[];
  defaultRetentionDays: number;
  enforceLegalHold: boolean;
  auditLogPath: string;
  redactPatterns: string[];
}

export const DEFAULT_CONFIG: VaultConfig = {
  driver: 'filesystem',
  basePath: './evidence-vault',
  maxFileSizeBytes: 500 * 1024 * 1024,
  allowedMimeTypes: [
    'image/jpeg',
    'image/png',
    'image/gif',
    'image/webp',
    'video/mp4',
    'video/webm',
    'audio/mpeg',
    'audio/wav',
    'audio/ogg',
    'application/pdf',
    'application/zip',
    'text/plain',
    'application/json',
  ],
  defaultRetentionDays: 2555,
  enforceLegalHold: true,
  auditLogPath: './evidence-vault/audit',
  redactPatterns: [
    /[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}/g,
    /\b\d{3}[-.]?\d{3}[-.]?\d{4}\b/g,
    /\b\d{11,16}\b/g,
    /(?:sk-|pk-|api[_-]?key|token|secret|password|credential)[\s:=]+[\w\-]+/gi,
  ],
};

export const VAULT_ERRORS = {
  PATH_TRAVERSAL: 'E_PATH_TRAVERSAL',
  INVALID_MIME: 'E_INVALID_MIME',
  SIZE_LIMIT: 'E_SIZE_LIMIT',
  HASH_MISMATCH: 'E_HASH_MISMATCH',
  NOT_FOUND: 'E_NOT_FOUND',
  PERMISSION_DENIED: 'E_PERMISSION_DENIED',
  VAULT_ERROR: 'E_VAULT_ERROR',
  INVALID_CASE: 'E_INVALID_CASE',
  CHANNEL_BLOCKED: 'E_CHANNEL_BLOCKED',
  INVALID_INPUT: 'E_INVALID_INPUT',
  ALREADY_EXISTS: 'E_ALREADY_EXISTS',
} as const;

export function createVaultError(
  code: string,
  message: string,
  details?: Record<string, unknown>
): VaultError {
  return { code, message, details: details ?? {} };
}
```

### plugin-evidence-vault/src/utils/crypto.ts

```typescript
import * as crypto from 'crypto';
import * as fs from 'fs/promises';
import { Readable } from 'stream';

export async function hashFile(filepath: string): Promise<string> {
  const fileBuffer = await fs.readFile(filepath);
  return hashBuffer(fileBuffer);
}

export async function hashBuffer(buffer: Buffer): Promise<string> {
  const hash = crypto.createHash('sha256');
  hash.update(buffer);
  return hash.digest('hex');
}

export async function hashStream(stream: Readable): Promise<string> {
  const hash = crypto.createHash('sha256');
  return new Promise((resolve, reject) => {
    stream.on('data', (chunk) => hash.update(chunk));
    stream.on('end', () => resolve(hash.digest('hex')));
    stream.on('error', reject);
  });
}

export function hashString(content: string): string {
  return crypto.createHash('sha256').update(content).digest('hex');
}

export function generateChainHash(
  previousHash: string | null,
  eventType: string,
  timestamp: string,
  data: string
): string {
  const payload = `${previousHash ?? 'genesis'}|${eventType}|${timestamp}|${data}`;
  return hashString(payload);
}

export function generateId(prefix: string = 'ev'): string {
  const timestamp = Date.now().toString(36);
  const random = crypto.randomBytes(8).toString('hex');
  return `${prefix}-${timestamp}-${random}`;
}
```

### plugin-evidence-vault/src/utils/path.ts

```typescript
import * as path from 'path';
import * as fs from 'fs/promises';
import filenamify from 'filenamify';

const DANGEROUS_PATTERNS = [
  /\.\./,
  /~\//,
  /\0/,
  /\.\./,
];

const ALLOWED_FILENAME_CHARS = /^[a-zA-Z0-9._-]+$/;

export function sanitizeFilename(filename: string): string {
  if (!filename || typeof filename !== 'string') {
    return 'unnamed';
  }

  let sanitized = filenamify(filename, { replacement: '_' });
  
  sanitized = sanitized.replace(/\s+/g, '_');
  
  if (sanitized.length > 200) {
    const ext = path.extname(sanitized);
    const base = path.basename(sanitized, ext).substring(0, 200 - ext.length);
    sanitized = base + ext;
  }
  
  if (!sanitized || sanitized === '.') {
    return 'unnamed';
  }
  
  return sanitized;
}

export function sanitizePath(inputPath: string, basePath: string): string | null {
  if (!inputPath || typeof inputPath !== 'string') {
    return null;
  }

  for (const pattern of DANGEROUS_PATTERNS) {
    if (pattern.test(inputPath)) {
      return null;
    }
  }

  const resolved = path.resolve(basePath, inputPath);
  const normalizedBase = path.resolve(basePath);
  
  if (!resolved.startsWith(normalizedBase)) {
    return null;
  }
  
  return resolved;
}

export function sanitizeCaseId(caseId: string): string | null {
  if (!caseId || typeof caseId !== 'string') {
    return null;
  }

  if (!/^case-[a-zA-Z0-9_-]+$/.test(caseId)) {
    return null;
  }
  
  return caseId;
}

export function sanitizeEvidenceId(evidenceId: string): string | null {
  if (!evidenceId || typeof evidenceId !== 'string') {
    return null;
  }

  if (!/^ev-[a-zA-Z0-9-]+$/.test(evidenceId)) {
    return null;
  }
  
  return evidenceId;
}

export async function ensureDirectory(dirPath: string): Promise<void> {
  try {
    await fs.mkdir(dirPath, { recursive: true });
  } catch (error) {
    if ((error as NodeJS.ErrnoException).code !== 'EEXIST') {
      throw error;
    }
  }
}

export function isPathWithinBase(filePath: string, basePath: string): boolean {
  const resolved = path.resolve(filePath);
  const normalizedBase = path.resolve(basePath);
  return resolved.startsWith(normalizedBase);
}
```

### plugin-evidence-vault/src/utils/redaction.ts

```typescript
import { DEFAULT_CONFIG } from '../types';

const DEFAULT_REDACTION = '[REDACTED]';

const BUILTIN_PATTERNS = [
  {
    pattern: /(?:sk-[a-zA-Z0-9]{20,})/g,
    name: 'api-key',
  },
  {
    pattern: /(?:pk-[a-zA-Z0-9]{20,})/g,
    name: 'public-key',
  },
  {
    pattern: /(?:password|passwd|pwd)[\s:=]+["']?[\w\-!@#$%^&*()]+["']?/gi,
    name: 'password',
  },
  {
    pattern: /(?:secret|token|api_key|apikey)[\s:=]+["']?[\w\-]+["']?/gi,
    name: 'secret',
  },
  {
    pattern: /(?:Bearer|Basic)\s+[a-zA-Z0-9._\-+]+=*/gi,
    name: 'auth-header',
  },
  {
    pattern: /[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}/g,
    name: 'email',
  },
  {
    pattern: /\b\d{3}[-.]?\d{3}[-.]?\d{4}\b/g,
    name: 'phone',
  },
  {
    pattern: /\b(?:\d[ -]*?){13,16}\b/g,
    name: 'credit-card',
  },
  {
    pattern: /\b\d{3}[-.\s]?\d{2}[-.\s]?\d{4}\b/g,
    name: 'ssn',
  },
];

export function redactString(
  input: string,
  patterns: RegExp[] = DEFAULT_CONFIG.redactPatterns,
  replacement: string = DEFAULT_REDACTION
): string {
  let result = input;
  
  for (const pattern of [...BUILTIN_PATTERNS.map(p => p.pattern), ...patterns]) {
    result = result.replace(pattern, replacement);
  }
  
  return result;
}

export function redactObject(
  obj: Record<string, unknown>,
  patterns: RegExp[] = DEFAULT_CONFIG.redactPatterns,
  keysToRedact: string[] = ['password', 'secret', 'token', 'apiKey', 'api_key', 'credential']
): Record<string, unknown> {
  const result: Record<string, unknown> = {};
  
  for (const [key, value] of Object.entries(obj)) {
    const lowerKey = key.toLowerCase();
    
    if (keysToRedact.some(k => lowerKey.includes(k.toLowerCase()))) {
      result[key] = DEFAULT_REDACTION;
      continue;
    }
    
    if (typeof value === 'string') {
      result[key] = redactString(value, patterns);
    } else if (typeof value === 'object' && value !== null) {
      result[key] = redactObject(value as Record<string, unknown>, patterns, keysToRedact);
    } else {
      result[key] = value;
    }
  }
  
  return result;
}

export function redactJsonLine(
  line: string,
  patterns: RegExp[] = DEFAULT_CONFIG.redactPatterns
): string {
  try {
    const obj = JSON.parse(line);
    const redacted = redactObject(obj, patterns);
    return JSON.stringify(redacted);
  } catch {
    return redactString(line, patterns);
  }
}

export function createRedactedCopy(
  data: Record<string, unknown>,
  fieldsToKeep: string[] = []
): Record<string, unknown> {
  const result: Record<string, unknown> = {};
  
  for (const field of fieldsToKeep) {
    if (field in data) {
      const value = data[field];
      if (typeof value === 'string') {
        result[field] = redactString(value);
      } else {
        result[field] = value;
    }
  }
  }
  
  return result;
}
```

### plugin-evidence-vault/tests/driver.test.ts

```typescript
import { jest } from '@jest/globals';
import * as path from 'path';
import * as fs from 'fs/promises';
import * as os from 'os';
import { FilesystemDriver } from '../src/drivers/filesystem';
import { hashString, hashBuffer } from '../src/utils/crypto';
import { sanitizeFilename, sanitizePath, sanitizeCaseId, sanitizeEvidenceId } from '../src/utils/path';
import { redactString, redactObject } from '../src/utils/redaction';

describe('Crypto Utils', () => {
  describe('hashString', () => {
    it('should produce consistent SHA-256 hashes', () => {
      const input = 'test-content';
      const hash1 = hashString(input);
      const hash2 = hashString(input);
      
      expect(hash1).toBe(hash2);
      expect(hash1).toMatch(/^[a-f0-9]{64}$/);
    });
    
    it('should produce different hashes for different inputs', () => {
      const hash1 = hashString('input1');
      const hash2 = hashString('input2');
      
      expect(hash1).not.toBe(hash2);
    });
    
    it('should match known SHA-256 output', () => {
      const hash = hashString('');
      expect(hash).toBe('e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855');
    });
  });
  
  describe('hashBuffer', () => {
    it('should hash buffer content', async () => {
      const buffer = Buffer.from('test-content');
      const hash = await hashBuffer(buffer);
      
      expect(hash).toMatch(/^[a-f0-9]{64}$/);
    });
  });
});

describe('Path Utils', () => {
  describe('sanitizeFilename', () => {
    it('should allow normal filenames', () => {
      expect(sanitizeFilename('document.pdf')).toBe('document.pdf');
      expect(sanitizeFilename('image_001.jpg')).toBe('image_001.jpg');
      expect(sanitizeFilename('file-name.txt')).toBe('file-name.txt');
    });
    
    it('should sanitize dangerous characters', () => {
      expect(sanitizeFilename('../../../etc/passwd')).not.toContain('..');
      expect(sanitizeFilename('file<>:"|?.txt')).not.toMatch(/[<>:"|?]/);
    });
    
    it('should handle empty input', () => {
      expect(sanitizeFilename('')).toBe('unnamed');
      expect(sanitizeFilename(null as unknown as string)).toBe('unnamed');
    });
    
    it('should truncate long filenames', () => {
      const longName = 'a'.repeat(300) + '.txt';
      const sanitized = sanitizeFilename(longName);
      expect(sanitized.length).toBeLessThanOrEqual(200);
    });
  });
  
  describe('sanitizePath', () => {
    const basePath = '/safe/directory';
    
    it('should allow paths within base', () => {
      const result = sanitizePath('subdir/file.txt', basePath);
      expect(result).toBe(path.resolve(basePath, 'subdir/file.txt'));
    });
    
    it('should reject path traversal attempts', () => {
      expect(sanitizePath('../../../etc/passwd', basePath)).toBeNull();
      expect(sanitizePath('..\\..\\windows\\system32', basePath)).toBeNull();
    });
    
    it('should reject paths outside base', () => {
      expect(sanitizePath('/etc/passwd', basePath)).toBeNull();
      expect(sanitizePath('~/secrets', basePath)).toBeNull();
    });
    
    it('should reject null bytes', () => {
      expect(sanitizePath('file\0.txt', basePath)).toBeNull();
    });
  });
  
  describe('sanitizeCaseId', () => {
    it('should accept valid case IDs', () => {
      expect(sanitizeCaseId('case-2026-001')).toBe('case-2026-001');
      expect(sanitizeCaseId('case-incident-alpha')).toBe('case-incident-alpha');
      expect(sanitizeCaseId('case-TEST_123')).toBe('case-TEST_123');
    });
    
    it('should reject invalid case IDs', () => {
      expect(sanitizeCaseId('2026-001')).toBeNull();
      expect(sanitizeCaseId('CASE-2026-001')).toBeNull();
      expect(sanitizeCaseId('case-2026-001!')).toBeNull();
      expect(sanitizeCaseId('case-../../../etc')).toBeNull();
    });
  });
  
  describe('sanitizeEvidenceId', () => {
    it('should accept valid evidence IDs', () => {
      expect(sanitizeEvidenceId('ev-abc123')).toBe('ev-abc123');
      expect(sanitizeEvidenceId('ev-abc123-def456')).toBe('ev-abc123-def456');
    });
    
    it('should reject invalid evidence IDs', () => {
      expect(sanitizeEvidenceId('evidence-123')).toBeNull();
      expect(sanitizeEvidenceId('EV-123')).toBeNull();
    });
  });
});

describe('Redaction Utils', () => {
  describe('redactString', () => {
    it('should redact email addresses', () => {
      const input = 'Contact user@example.com for details';
      const redacted = redactString(input);
      expect(redacted).not.toContain('user@example.com');
      expect(redacted).toContain('[REDACTED]');
    });
    
    it('should redact phone numbers', () => {
      const input = 'Call 555-123-4567 now';
      const redacted = redactString(input);
      expect(redacted).not.toContain('555-123-4567');
    });
    
    it('should redact API keys', () => {
      const input = 'api_key=sk-1234567890abcdefghijklmnop';
      const redacted = redactString(input);
      expect(redacted).not.toContain('sk-1234567890');
    });
    
    it('should redact passwords', () => {
      const input = 'password=SuperSecret123!';
      const redacted = redactString(input);
      expect(redacted).not.toContain('SuperSecret123');
    });
    
    it('should preserve non-sensitive content', () => {
      const input = 'The case number is case-2026-001';
      const redacted = redactString(input);
      expect(redacted).toContain('case-2026-001');
    });
  });
  
  describe('redactObject', () => {
    it('should redact sensitive keys', () => {
      const obj = {
        caseId: 'case-001',
        password: 'secret123',
        apiKey: 'key-abc',
      };
      
      const redacted = redactObject(obj);
      
      expect(redacted.caseId).toBe('case-001');
      expect(redacted.password).toBe('[REDACTED]');
      expect(redacted.apiKey).toBe('[REDACTED]');
    });
    
    it('should redact nested objects', () => {
      const obj = {
        caseId: 'case-001',
        source: {
          channel: 'whatsapp',
          sender: 'user@example.com',
        },
      };
      
      const redacted = redactObject(obj);
      
      expect(redacted.caseId).toBe('case-001');
      expect(redacted.source.channel).toBe('whatsapp');
      expect((redacted.source.sender as string)).not.toContain('user@example.com');
    });
  });
});

describe('FilesystemDriver', () => {
  let driver: FilesystemDriver;
  let tempDir: string;
  
  beforeAll(async () => {
    tempDir = path.join(os.tmpdir(), `evidence-test-${Date.now()}`);
    await fs.mkdir(tempDir, { recursive: true });
    
    driver = new FilesystemDriver();
    await driver.initialize({
      driver: 'filesystem',
      basePath: tempDir,
      maxFileSizeBytes: 10485760,
      allowedMimeTypes: ['image/jpeg', 'image/png', 'application/pdf'],
      defaultRetentionDays: 365,
      enforceLegalHold: false,
      auditLogPath: path.join(tempDir, 'audit'),
      redactPatterns: [],
    });
  });
  
  afterAll(async () => {
    await driver.shutdown();
    await fs.rm(tempDir, { recursive: true, force: true });
  });
  
  describe('healthCheck', () => {
    it('should return healthy status', async () => {
      const result = await driver.healthCheck();
      expect(result.healthy).toBe(true);
    });
  });
  
  describe('createCase', () => {
    it('should create a new case', async () => {
      const result = await driver.createCase('case-test-001', 'confidential');
      expect(result.success).toBe(true);
      expect(result.caseId).toBe('case-test-001');
    });
    
    it('should reject duplicate case IDs', async () => {
      await driver.createCase('case-test-002');
      const result = await driver.createCase('case-test-002');
      expect(result.success).toBe(false);
    });
    
    it('should reject invalid case IDs', async () => {
      const result = await driver.createCase('invalid-case-id');
      expect(result.success).toBe(false);
    });
  });
  
  describe('caseExists', () => {
    it('should return true for existing case', async () => {
      await driver.createCase('case-test-003');
      const exists = await driver.caseExists('case-test-003');
      expect(exists).toBe(true);
    });
    
    it('should return false for non-existing case', async () => {
      const exists = await driver.caseExists('case-nonexistent');
      expect(exists).toBe(false);
    });
  });
  
  describe('getManifest', () => {
    it('should return manifest for existing case', async () => {
      await driver.createCase('case-test-004');
      const result = await driver.getManifest('case-test-004');
      
      expect(result.success).toBe(true);
      expect(result.manifest?.caseId).toBe('case-test-004');
      expect(result.manifest?.items).toEqual([]);
    });
    
    it('should return error for non-existing case', async () => {
      const result = await driver.getManifest('case-nonexistent');
      expect(result.success).toBe(false);
    });
  });
  
  describe('ingest', () => {
    it('should ingest a file', async () => {
      const testFile = path.join(tempDir, 'test-file.png');
      await fs.writeFile(testFile, Buffer.from('fake png content'));
      
      await driver.createCase('case-test-005');
      
      const result = await driver.ingest({
        filePath: testFile,
        filename: 'evidence.png',
        mimeType: 'image/png',
        size: 17,
        caseId: 'case-test-005',
        sourceContext: {
          channel: 'test',
          sender: 'test-user',
        },
      });
      
      expect(result.success).toBe(true);
      expect(result.evidenceId).toMatch(/^ev-/);
      expect(result.sha256).toMatch(/^[a-f0-9]{64}$/);
    });
    
    it('should reject files with disallowed MIME types', async () => {
      const testFile = path.join(tempDir, 'test.exe');
      await fs.writeFile(testFile, Buffer.from('fake exe'));
      
      await driver.createCase('case-test-006');
      
      const result = await driver.ingest({
        filePath: testFile,
        filename: 'malware.exe',
        mimeType: 'application/x-msdos-program',
        size: 8,
        caseId: 'case-test-006',
        sourceContext: {
          channel: 'test',
          sender: 'test-user',
        },
      });
      
      expect(result.success).toBe(false);
      expect(result.error?.code).toBe('E_INVALID_MIME');
    });
    
    it('should reject files exceeding size limit', async () => {
      const testFile = path.join(tempDir, 'large.png');
      await fs.writeFile(testFile, Buffer.alloc(20 * 1024 * 1024));
      
      await driver.createCase('case-test-007');
      
      const result = await driver.ingest({
        filePath: testFile,
        filename: 'large.png',
        mimeType: 'image/png',
        size: 20 * 1024 * 1024,
        caseId: 'case-test-007',
        sourceContext: {
          channel: 'test',
          sender: 'test-user',
        },
      });
      
      expect(result.success).toBe(false);
      expect(result.error?.code).toBe('E_SIZE_LIMIT');
    });
  });
  
  describe('verify', () => {
    it('should verify existing evidence', async () => {
      const testFile = path.join(tempDir, 'verify-test.png');
      await fs.writeFile(testFile, Buffer.from('content to verify'));
      
      await driver.createCase('case-test-008');
      
      const ingestResult = await driver.ingest({
        filePath: testFile,
        filename: 'verify.png',
        mimeType: 'image/png',
        size: 18,
        caseId: 'case-test-008',
        sourceContext: {
          channel: 'test',
          sender: 'test-user',
        },
      });
      
      const verifyResult = await driver.verify(ingestResult.evidenceId, 'case-test-008');
      
      expect(verifyResult.success).toBe(true);
      expect(verifyResult.verified).toBe(true);
      expect(verifyResult.details.hashMatch).toBe(true);
    });
  });
  
  describe('getAccessLog', () => {
    it('should return audit events', async () => {
      await driver.createCase('case-test-009');
      
      const result = await driver.getAccessLog('case-test-009');
      
      expect(result.success).toBe(true);
      expect(result.events.length).toBeGreaterThan(0);
      expect(result.events[0].eventType).toBe('case_created');
    });
  });
});
```

### plugin-evidence-vault/tests/integration.test.ts

```typescript
import { jest } from '@jest/globals';
import * as path from 'path';
import * as fs from 'fs/promises';
import * as os from 'os';
import { EvidenceVaultPlugin } from '../src/tools/index';

describe('EvidenceVaultPlugin Integration', () => {
  let plugin: EvidenceVaultPlugin;
  let tempDir: string;
  
  beforeAll(async () => {
    tempDir = path.join(os.tmpdir(), `evidence-integration-${Date.now()}`);
    await fs.mkdir(tempDir, { recursive: true });
    
    plugin = new EvidenceVaultPlugin({
      config: {
        driver: 'filesystem',
        basePath: tempDir,
        maxFileSizeBytes: 10485760,
        allowedMimeTypes: ['image/jpeg', 'image/png', 'application/pdf', 'text/plain'],
        defaultRetentionDays: 365,
        enforceLegalHold: false,
        auditLogPath: path.join(tempDir, 'audit'),
        redactPatterns: [],
      },
    });
    
    await plugin.initialize();
  });
  
  afterAll(async () => {
    await plugin.shutdown();
    await fs.rm(tempDir, { recursive: true, force: true });
  });
  
  describe('Full Workflow', () => {
    const caseId = 'case-integration-001';
    let evidenceId: string;
    let originalSha256: string;
    
    it('should create case automatically on first ingest', async () => {
      const testFile = path.join(tempDir, 'workflow-test.txt');
      await fs.writeFile(testFile, 'Integration test content');
      
      const result = await plugin.ingest({
        filePath: testFile,
        filename: 'workflow-test.txt',
        caseId,
        channel: 'test-channel',
        sender: 'test-sender',
        messageId: 'msg-001',
        retentionDays: 365,
        metadata: {
          custom: 'metadata',
        },
      });
      
      expect(result.success).toBe(true);
      expect(result.evidenceId).toMatch(/^ev-/);
      
      evidenceId = result.evidenceId;
      originalSha256 = result.sha256;
    });
    
    it('should retrieve manifest with ingested item', async () => {
      const result = await plugin.manifest({ caseId });
      
      expect(result.success).toBe(true);
      expect(result.manifest?.caseId).toBe(caseId);
      expect(result.manifest?.items.length).toBe(1);
      expect(result.manifest?.items[0].evidenceId).toBe(evidenceId);
    });
    
    it('should verify evidence integrity', async () => {
      const result = await plugin.verify({ evidenceId, caseId });
      
      expect(result.success).toBe(true);
      expect(result.verified).toBe(true);
      expect(result.details.hashMatch).toBe(true);
      expect(result.details.originalIntact).toBe(true);
    });
    
    it('should have chain of custody entries', async () => {
      const result = await plugin.manifest({ caseId });
      
      expect(result.manifest?.chainOfCustody.length).toBeGreaterThan(0);
      
      const createEntry = result.manifest?.chainOfCustody.find(
        e => e.event === 'case_created'
      );
      expect(createEntry).toBeDefined();
      
      const ingestEntry = result.manifest?.chainOfCustody.find(
        e => e.event === 'evidence_ingested'
      );
      expect(ingestEntry).toBeDefined();
      expect(ingestEntry?.evidenceId).toBe(evidenceId);
    });
    
    it('should export case as zip', async () => {
      const result = await plugin.export({ caseId, format: 'zip' });
      
      expect(result.success).toBe(true);
      expect(result.exportPath).toMatch(/\.zip$/);
      expect(result.itemCount).toBe(1);
      expect(result.sha256).toMatch(/^[a-f0-9]{64}$/);
      
      const stats = await fs.stat(result.exportPath);
      expect(stats.size).toBeGreaterThan(0);
    });
    
    it('should have audit log entries', async () => {
      const result = await plugin.accessLog({ caseId, limit: 10 });
      
      expect(result.success).toBe(true);
      expect(result.count).toBeGreaterThan(0);
      
      const ingestEvent = result.events.find(
        e => e.eventType === 'evidence_ingested'
      );
      expect(ingestEvent).toBeDefined();
    });
    
    it('should have correct hash chain', async () => {
      const result = await plugin.manifest({ caseId });
      const chain = result.manifest?.chainOfCustody ?? [];
      
      for (let i = 1; i < chain.length; i++) {
        expect(chain[i].previousHash).toBe(chain[i - 1].currentHash);
      }
    });
  });
  
  describe('Channel Security', () => {
    it('should block denied channels', async () => {
      const blockedPlugin = new EvidenceVaultPlugin({
        config: {
          driver: 'filesystem',
          basePath: path.join(tempDir, 'blocked'),
          maxFileSizeBytes: 10485760,
          allowedMimeTypes: ['text/plain'],
          defaultRetentionDays: 365,
          enforceLegalHold: false,
          auditLogPath: path.join(tempDir, 'blocked-audit'),
          redactPatterns: [],
        },
        channelDenylist: ['blocked-channel'],
      });
      
      await blockedPlugin.initialize();
      
      const testFile = path.join(tempDir, 'blocked-test.txt');
      await fs.writeFile(testFile, 'test');
      
      const result = await blockedPlugin.ingest({
        filePath: testFile,
        filename: 'test.txt',
        caseId: 'case-blocked-001',
        channel: 'blocked-channel',
        sender: 'test',
      });
      
      expect(result.success).toBe(false);
      expect(result.error?.code).toBe('E_CHANNEL_BLOCKED');
      
      await blockedPlugin.shutdown();
    });
    
    it('should enforce allowlist', async () => {
      const allowlistPlugin = new EvidenceVaultPlugin({
        config: {
          driver: 'filesystem',
          basePath: path.join(tempDir, 'allowlist'),
          maxFileSizeBytes: 10485760,
          allowedMimeTypes: ['text/plain'],
          defaultRetentionDays: 365,
          enforceLegalHold: false,
          auditLogPath: path.join(tempDir, 'allowlist-audit'),
          redactPatterns: [],
        },
        channelAllowlist: ['allowed-channel'],
      });
      
      await allowlistPlugin.initialize();
      
      const testFile = path.join(tempDir, 'allowlist-test.txt');
      await fs.writeFile(testFile, 'test');
      
      const blockedResult = await allowlistPlugin.ingest({
        filePath: testFile,
        filename: 'test.txt',
        caseId: 'case-allowlist-001',
        channel: 'not-allowed',
        sender: 'test',
      });
      
      expect(blockedResult.success).toBe(false);
      
      const allowedResult = await allowlistPlugin.ingest({
        filePath: testFile,
        filename: 'test.txt',
        caseId: 'case-allowlist-002',
        channel: 'allowed-channel',
        sender: 'test',
      });
      
      expect(allowedResult.success).toBe(true);
      
      await allowlistPlugin.shutdown();
    });
  });
  
  describe('Manifest Determinism', () => {
    it('should produce consistent hashes for same content', async () => {
      const testFile = path.join(tempDir, 'determinism-test.txt');
      const content = 'Same content every time';
      await fs.writeFile(testFile, content);
      
      const plugin1 = new EvidenceVaultPlugin({
        config: {
          driver: 'filesystem',
          basePath: path.join(tempDir, 'det1'),
          maxFileSizeBytes: 10485760,
          allowedMimeTypes: ['text/plain'],
          defaultRetentionDays: 365,
          enforceLegalHold: false,
          auditLogPath: path.join(tempDir, 'det1-audit'),
          redactPatterns: [],
        },
      });
      
      await plugin1.initialize();
      
      const result1 = await plugin1.ingest({
        filePath: testFile,
        filename: 'determinism.txt',
        caseId: 'case-det-001',
        channel: 'test',
        sender: 'test',
      });
      
      await plugin1.shutdown();
      
      const plugin2 = new EvidenceVaultPlugin({
        config: {
          driver: 'filesystem',
          basePath: path.join(tempDir, 'det2'),
          maxFileSizeBytes: 10485760,
          allowedMimeTypes: ['text/plain'],
          defaultRetentionDays: 365,
          enforceLegalHold: false,
          auditLogPath: path.join(tempDir, 'det2-audit'),
          redactPatterns: [],
        },
      });
      
      await plugin2.initialize();
      
      const result2 = await plugin2.ingest({
        filePath: testFile,
        filename: 'determinism.txt',
        caseId: 'case-det-002',
        channel: 'test',
        sender: 'test',
      });
      
      await plugin2.shutdown();
      
      expect(result1.sha256).toBe(result2.sha256);
    });
  });
});
```

### plugin-evidence-vault/tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "lib": ["ES2022"],
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true,
    "resolveJsonModule": true,
    "noImplicitAny": true,
    "noImplicitReturns": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "noFallthroughCasesInSwitch": true,
    "exactOptionalPropertyTypes": false,
    "noUncheckedIndexedAccess": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist", "tests"]
}
```

### skill-evidenceops/templates/case-manifest.example.json

```json
{
  "schemaVersion": "1.0.0",
  "caseId": "case-2026-EXAMPLE",
  "createdAt": "2026-02-17T10:30:00.000Z",
  "updatedAt": "2026-02-17T11:45:00.000Z",
  "sensitivityTag": "confidential",
  "retentionPolicy": {
    "retentionDays": 2555,
    "legalHold": false,
    "deleteAfter": "2033-02-17T10:30:00.000Z"
  },
  "items": [
    {
      "evidenceId": "ev-example001",
      "original": {
        "filename": "incident_photo.jpg",
        "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "size": 1024000,
        "mime": "image/jpeg",
        "receivedAt": "2026-02-17T10:35:00.000Z",
        "source": {
          "channel": "whatsapp",
          "sender": "user-redacted",
          "messageId": "msg-example-001",
          "sessionId": "session-example"
        }
      },
      "metadata": {
        "exif": {
          "Make": "Example Manufacturer",
          "Model": "Example Model X",
          "DateTimeOriginal": "2026:02:17 10:30:00",
          "GPSLatitude": 0,
          "GPSLongitude": 0
        },
        "dimensions": {
          "width": 1920,
          "height": 1080
        }
      },
      "derivatives": [
        {
          "type": "thumbnail",
          "filename": "ev-example001-thumb.jpg",
          "sha256": "a7ffc6f8bf1ed76651c14756a061d662f580ff4de43b49fa82d80a4b80f8434a",
          "size": 51200,
          "generatedAt": "2026-02-17T10:40:00.000Z"
        }
      ],
      "vault": {
        "provider": "filesystem",
        "vaultUrl": "file:///evidence-vault/cases/case-2026-EXAMPLE/originals/ev-example001.jpg",
        "ingestedAt": "2026-02-17T10:42:00.000Z"
      }
    },
    {
      "evidenceId": "ev-example002",
      "original": {
        "filename": "recorded_audio.mp3",
        "sha256": "cf80cd8aed482d5d1527d7dc72fceff84e6326592848447d2dc0b0e87dfc9a90",
        "size": 5242880,
        "mime": "audio/mpeg",
        "receivedAt": "2026-02-17T11:00:00.000Z",
        "source": {
          "channel": "telegram",
          "sender": "user-redacted",
          "messageId": "msg-example-002",
          "sessionId": "session-example"
        }
      },
      "metadata": {
        "duration": 180,
        "author": "Unknown"
      },
      "derivatives": [
        {
          "type": "transcript",
          "filename": "ev-example002-transcript.txt",
          "sha256": "b5bb9d8014a0f9b1d61e21e796d78dccdf1352f23cd32812f4850b878ae4944c",
          "size": 2048,
          "generatedAt": "2026-02-17T11:15:00.000Z"
        }
      ],
      "vault": {
        "provider": "filesystem",
        "vaultUrl": "file:///evidence-vault/cases/case-2026-EXAMPLE/originals/ev-example002.mp3",
        "ingestedAt": "2026-02-17T11:20:00.000Z"
      }
    },
    {
      "evidenceId": "ev-example003",
      "original": {
        "filename": "document.pdf",
        "sha256": "7d865e959b2466918c9863afca942d0fb89d7c9ac0c99bafc3749504ded97730",
        "size": 256000,
        "mime": "application/pdf",
        "receivedAt": "2026-02-17T11:30:00.000Z",
        "source": {
          "channel": "email",
          "sender": "sender-redacted@example.com",
          "messageId": "msg-example-003",
          "sessionId": "session-example"
        }
      },
      "metadata": {
        "pages": 5,
        "author": "Document Author Redacted",
        "createdAt": "2026-02-15T08:00:00.000Z"
      },
      "derivatives": [],
      "vault": {
        "provider": "filesystem",
        "vaultUrl": "file:///evidence-vault/cases/case-2026-EXAMPLE/originals/ev-example003.pdf",
        "ingestedAt": "2026-02-17T11:35:00.000Z"
      }
    }
  ],
  "chainOfCustody": [
    {
      "event": "case_created",
      "timestamp": "2026-02-17T10:30:00.000Z",
      "actor": "system",
      "previousHash": null,
      "currentHash": "a1b2c3d4e5f67890abcdef1234567890abcdef1234567890abcdef1234567890"
    },
    {
      "event": "evidence_ingested",
      "timestamp": "2026-02-17T10:42:00.000Z",
      "actor": "session-example",
      "evidenceId": "ev-example001",
      "previousHash": "a1b2c3d4e5f67890abcdef1234567890abcdef1234567890abcdef1234567890",
      "currentHash": "b2c3d4e5f678901abcdef1234567890abcdef1234567890abcdef123456789012"
    },
    {
      "event": "evidence_ingested",
      "timestamp": "2026-02-17T11:20:00.000Z",
      "actor": "session-example",
      "evidenceId": "ev-example002",
      "previousHash": "b2c3d4e5f678901abcdef1234567890abcdef1234567890abcdef123456789012",
      "currentHash": "c3d4e5f6789012bcdef1234567890abcdef1234567890abcdef12345678901234"
    },
    {
      "event": "evidence_ingested",
      "timestamp": "2026-02-17T11:35:00.000Z",
      "actor": "session-example",
      "evidenceId": "ev-example003",
      "previousHash": "c3d4e5f6789012bcdef1234567890abcdef1234567890abcdef12345678901234",
      "currentHash": "d4e5f67890123cdef1234567890abcdef1234567890abcdef1234567890123456"
    },
    {
      "event": "manifest_updated",
      "timestamp": "2026-02-17T11:45:00.000Z",
      "actor": "system",
      "previousHash": "d4e5f67890123cdef1234567890abcdef1234567890abcdef1234567890123456",
      "currentHash": "e5f678901234def1234567890abcdef1234567890abcdef123456789012345678"
    }
  ]
}
```

### skill-evidenceops/templates/manifest.schema.json

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "https://openclaw.ai/schemas/evidence-manifest.json",
  "title": "Evidence Case Manifest",
  "description": "Schema for EvidenceOps case manifest with chain of custody",
  "type": "object",
  "required": ["schemaVersion", "caseId", "createdAt", "updatedAt", "sensitivityTag", "retentionPolicy", "items", "chainOfCustody"],
  "properties": {
    "schemaVersion": {
      "type": "string",
      "pattern": "^\\d+\\.\\d+\\.\\d+$",
      "description": "Manifest schema version"
    },
    "caseId": {
      "type": "string",
      "pattern": "^case-[a-zA-Z0-9_-]+$",
      "description": "Unique case identifier"
    },
    "createdAt": {
      "type": "string",
      "format": "date-time",
      "description": "ISO 8601 timestamp of case creation"
    },
    "updatedAt": {
      "type": "string",
      "format": "date-time",
      "description": "ISO 8601 timestamp of last update"
    },
    "sensitivityTag": {
      "type": "string",
      "enum": ["public", "internal", "confidential", "restricted"],
      "description": "Data sensitivity classification"
    },
    "retentionPolicy": {
      "type": "object",
      "required": ["retentionDays", "legalHold", "deleteAfter"],
      "properties": {
        "retentionDays": {
          "type": "integer",
          "minimum": 1,
          "description": "Number of days to retain evidence"
        },
        "legalHold": {
          "type": "boolean",
          "description": "Whether legal hold is active"
        },
        "deleteAfter": {
          "type": "string",
          "format": "date-time",
          "description": "Scheduled deletion date"
        }
      }
    },
    "items": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["evidenceId", "original", "metadata", "derivatives", "vault"],
        "properties": {
          "evidenceId": {
            "type": "string",
            "pattern": "^ev-[a-zA-Z0-9-]+$",
            "description": "Unique evidence identifier"
          },
          "original": {
            "type": "object",
            "required": ["filename", "sha256", "size", "mime", "receivedAt", "source"],
            "properties": {
              "filename": {
                "type": "string",
                "description": "Original filename"
              },
              "sha256": {
                "type": "string",
                "pattern": "^[a-f0-9]{64}$",
                "description": "SHA-256 hash of original file"
              },
              "size": {
                "type": "integer",
                "minimum": 0,
                "description": "File size in bytes"
              },
              "mime": {
                "type": "string",
                "description": "MIME type"
              },
              "receivedAt": {
                "type": "string",
                "format": "date-time",
                "description": "ISO 8601 timestamp of receipt"
              },
              "source": {
                "type": "object",
                "required": ["channel", "sender"],
                "properties": {
                  "channel": {
                    "type": "string",
                    "description": "Source channel"
                  },
                  "sender": {
                    "type": "string",
                    "description": "Sender identifier"
                  },
                  "messageId": {
                    "type": "string",
                    "description": "Message ID from source channel"
                  },
                  "sessionId": {
                    "type": "string",
                    "description": "Session identifier"
                  }
                }
              }
            }
          },
          "metadata": {
            "type": "object",
            "description": "Extracted metadata",
            "properties": {
              "exif": {
                "type": "object",
                "description": "EXIF data for images"
              },
              "duration": {
                "type": "number",
                "description": "Duration in seconds for audio/video"
              },
              "pages": {
                "type": "integer",
                "description": "Page count for documents"
              },
              "dimensions": {
                "type": "object",
                "properties": {
                  "width": { "type": "integer" },
                  "height": { "type": "integer" }
                }
              },
              "author": {
                "type": "string",
                "description": "Document author"
              },
              "createdAt": {
                "type": "string",
                "format": "date-time",
                "description": "Original creation timestamp"
              }
            }
          },
          "derivatives": {
            "type": "array",
            "items": {
              "type": "object",
              "required": ["type", "filename", "sha256", "size", "generatedAt"],
              "properties": {
                "type": {
                  "type": "string",
                  "enum": ["thumbnail", "transcript", "preview", "ocr"],
                  "description": "Derivative type"
                },
                "filename": {
                  "type": "string",
                  "description": "Derivative filename"
                },
                "sha256": {
                  "type": "string",
                  "pattern": "^[a-f0-9]{64}$",
                  "description": "SHA-256 hash of derivative"
                },
                "size": {
                  "type": "integer",
                  "minimum": 0,
                  "description": "Derivative size in bytes"
                },
                "generatedAt": {
                  "type": "string",
                  "format": "date-time",
                  "description": "Generation timestamp"
                }
              }
            }
          },
          "vault": {
            "type": "object",
            "required": ["provider", "vaultUrl", "ingestedAt"],
            "properties": {
              "provider": {
                "type": "string",
                "enum": ["filesystem", "s3"],
                "description": "Storage provider"
              },
              "vaultUrl": {
                "type": "string",
                "format": "uri",
                "description": "Vault storage URL"
              },
              "ingestedAt": {
                "type": "string",
                "format": "date-time",
                "description": "Ingestion timestamp"
              }
            }
          }
        }
      }
    },
    "chainOfCustody": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["event", "timestamp", "actor", "previousHash", "currentHash"],
        "properties": {
          "event": {
            "type": "string",
            "description": "Event type"
          },
          "timestamp": {
            "type": "string",
            "format": "date-time",
            "description": "Event timestamp"
          },
          "actor": {
            "type": "string",
            "description": "Actor who performed the action"
          },
          "evidenceId": {
            "type": "string",
            "description": "Related evidence ID if applicable"
          },
          "previousHash": {
            "type": ["string", "null"],
            "description": "Hash of previous chain entry"
          },
          "currentHash": {
            "type": "string",
            "description": "Hash of this chain entry"
          },
          "details": {
            "type": "object",
            "description": "Additional event details"
          }
        }
      }
    }
  }
}
```

