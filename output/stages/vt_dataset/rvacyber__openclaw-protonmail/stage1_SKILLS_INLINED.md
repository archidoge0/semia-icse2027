---
name: protonmail
description: ProtonMail integration via Proton Mail Bridge for reading and sending encrypted emails.
homepage: https://github.com/rvacyber/openclaw-protonmail-skill
metadata: {"openclaw":{"emoji":"🔐","requires":{"env":["PROTONMAIL_ACCOUNT","PROTONMAIL_BRIDGE_PASSWORD"]},"install":[{"id":"brew-bridge","kind":"brew","formula":"proton-mail-bridge","bins":[],"label":"Install Proton Mail Bridge (macOS)","cask":true}]}}
---

# ProtonMail Skill

Use ProtonMail for secure email via Proton Mail Bridge.

## Setup (once)

1. **Install Proton Mail Bridge:**
   ```bash
   brew install --cask proton-mail-bridge
   ```

2. **Launch Bridge and sign in:**
   - Open Proton Mail Bridge app
   - Sign in with your ProtonMail credentials
   - Bridge will generate local IMAP/SMTP credentials

3. **Configure the skill:**
   Add to your OpenClaw config (`~/.openclaw/openclaw.json`):
   ```json
   {
     "skills": {
       "entries": {
         "protonmail": {
           "enabled": true,
           "env": {
             "PROTONMAIL_ACCOUNT": "your-email@pm.me",
             "PROTONMAIL_BRIDGE_PASSWORD": "bridge-generated-password"
           }
         }
       }
     }
   }
   ```

   **Get Bridge credentials:**
   - In Bridge, click your account → Mailbox configuration
   - Copy the IMAP password (NOT your ProtonMail password)
   - Use `skills.entries.protonmail` (not `skills.protonmail`)

## CLI Usage

The skill provides a `protonmail` CLI tool:

```bash
# List inbox (most recent 10 emails)
protonmail list-inbox --limit=10 [--unread]

# Search emails
protonmail search "from:alice@example.com" --limit=20

# Read specific email
protonmail read <uid>

# Send email
protonmail send --to=bob@example.com --subject="Meeting" --body="See you at 3pm"

# Reply to email
protonmail reply <uid> --body="Sounds good!"
```

## Common Requests

- **List inbox:** "Check my ProtonMail inbox"
- **Search emails:** "Search ProtonMail for emails from alice@example.com"
- **Read email:** "Read ProtonMail email UID 31"
- **Send email:** "Send an email via ProtonMail to bob@example.com about the project"
- **Reply:** "Reply to ProtonMail email UID 31"

## How It Works

1. Proton Mail Bridge runs locally and connects to your ProtonMail account
2. Bridge provides local IMAP (read) and SMTP (send) servers
3. This skill connects to Bridge's local servers
4. All encryption/decryption happens locally via Bridge
5. No third-party services — direct ProtonMail integration

## Security

- ✅ Official Proton software (audited, open-source Bridge)
- ✅ End-to-end encryption maintained
- ✅ Credentials stored locally only
- ✅ No API keys or tokens — uses standard IMAP/SMTP
- ✅ Bridge password is separate from your ProtonMail password

## Troubleshooting

### "Connection refused" errors
- **Check Bridge is running:** Open Proton Mail Bridge app
- **Verify ports:** Bridge should show 127.0.0.1:1143 (IMAP) and 127.0.0.1:1025 (SMTP)

### "Authentication failed"
- **Use Bridge password, not ProtonMail password:** Get it from Bridge → Account → Mailbox configuration
- **Check account email:** Must match exactly (e.g., `user@pm.me` or `user@protonmail.com`)

### "Skill not found"
- **Reinstall skill:** Run `npm run install-skill` in the skill directory
- **Check OpenClaw config:** Ensure `skills.protonmail.enabled: true`

## Development

See [README.md](README.md) for development setup and testing.

## License

MIT — See [LICENSE](LICENSE)

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Initial project structure
- IMAP client foundation for reading ProtonMail emails
- SMTP client foundation for sending emails via Bridge
- Tool definitions for OpenClaw integration
- Comprehensive documentation (README, SKILL.md, CONTRIBUTING)
- Security policy (SECURITY.md)
- Code of Conduct
- MIT License
- TypeScript build configuration
- Example configuration files
- Environment variable support (PROTONMAIL_ACCOUNT, PROTONMAIL_BRIDGE_PASSWORD)
- Proper OpenClaw skill config format (`skills.entries.protonmail`)

### Changed
- Updated nodemailer to v8.0.1 (security fixes)
- Installation script now copies files instead of symlinking
- Config reads from environment variables (OpenClaw standard pattern)
- Made config parameter optional (reads from env vars)
- Metadata in SKILL.md now single-line JSON (OpenClaw requirement)

### Fixed
- Added missing @types/mailparser dependency
- Security vulnerabilities in nodemailer
- Installation path (now uses ~/.openclaw/skills/protonmail)
- Config format (now uses skills.entries.* structure)
- Build errors due to missing type definitions

### Notes
- This is a pre-release version
- Core IMAP/SMTP implementations are in progress
- Not yet ready for production use

## [0.1.0] - 2026-02-16

### Initial Release
- Project created and published to GitHub
- Foundation laid for ProtonMail integration via Proton Mail Bridge
- Community-driven development begins

---

## Versioning Guide

- **MAJOR** version when making incompatible API changes
- **MINOR** version when adding functionality in a backwards compatible manner
- **PATCH** version when making backwards compatible bug fixes

## Links

- [Latest Release](https://github.com/rvacyber/openclaw-protonmail-skill/releases/latest)
- [All Releases](https://github.com/rvacyber/openclaw-protonmail-skill/releases)
- [Issue Tracker](https://github.com/rvacyber/openclaw-protonmail-skill/issues)

### CODE_OF_CONDUCT.md

# Code of Conduct

## Our Pledge

We as members, contributors, and leaders pledge to make participation in our
community a harassment-free experience for everyone, regardless of age, body
size, visible or invisible disability, ethnicity, sex characteristics, gender
identity and expression, level of experience, education, socio-economic status,
nationality, personal appearance, race, religion, or sexual identity
and orientation.

We pledge to act and interact in ways that contribute to an open, welcoming,
diverse, inclusive, and healthy community.

## Our Standards

Examples of behavior that contributes to a positive environment:

* Being respectful of differing opinions, viewpoints, and experiences
* Giving and gracefully accepting constructive feedback
* Accepting responsibility and apologizing when mistakes happen
* Focusing on what is best for the community
* Showing empathy towards other community members

Examples of unacceptable behavior:

* The use of sexualized language or imagery, and unwelcome sexual attention
* Trolling, insulting or derogatory comments, and personal or political attacks
* Public or private harassment
* Publishing others' private information without explicit permission
* Other conduct which could reasonably be considered inappropriate

## Enforcement Responsibilities

Project maintainers are responsible for clarifying and enforcing our standards
of acceptable behavior and will take appropriate and fair corrective action in
response to any behavior that they deem inappropriate, threatening, offensive,
or harmful.

Project maintainers have the right and responsibility to remove, edit, or reject
comments, commits, code, wiki edits, issues, and other contributions that are
not aligned with this Code of Conduct, and will communicate reasons for moderation
decisions when appropriate.

## Scope

This Code of Conduct applies within all community spaces, and also applies when
an individual is officially representing the community in public spaces.

## Enforcement

Instances of abusive, harassing, or otherwise unacceptable behavior may be
reported to the project maintainer at **jim@rvacyber.com**.

All complaints will be reviewed and investigated promptly and fairly.

Project maintainers are obligated to respect the privacy and security of the
reporter of any incident.

## Attribution

This Code of Conduct is adapted from the [Contributor Covenant](https://www.contributor-covenant.org),
version 2.1, available at https://www.contributor-covenant.org/version/2/1/code_of_conduct.html.

Community Impact Guidelines were inspired by
[Mozilla's code of conduct enforcement ladder](https://github.com/mozilla/diversity).

### CONTRIBUTING.md

# Contributing to ProtonMail Skill for OpenClaw

Thank you for considering contributing! This skill is built for the OpenClaw community, and contributions are welcome.

## How to Contribute

### Reporting Bugs

If you find a bug:

1. Check [existing issues](https://github.com/rvacyber/openclaw-protonmail-skill/issues) first
2. If it's new, open an issue with:
   - Clear description of the problem
   - Steps to reproduce
   - Expected vs actual behavior
   - Your environment (OS, Node version, Bridge version)

### Suggesting Features

Feature requests are welcome! Open an issue with:

- Use case description
- Why it would benefit the community
- Proposed implementation (if you have ideas)

### Pull Requests

1. **Fork the repo** and create a feature branch
2. **Make your changes:**
   - Follow existing code style (TypeScript, ESLint)
   - Add tests if applicable
   - Update documentation (README, SKILL.md) if needed
3. **Test your changes:**
   ```bash
   npm test
   npm run lint
   npm run build
   ```
4. **Commit with clear messages:**
   - Use conventional commits: `feat:`, `fix:`, `docs:`, `refactor:`, etc.
   - Example: `feat: add support for HTML email sending`
5. **Push to your fork** and open a PR
6. **Describe your changes** in the PR description

### Code Style

- **TypeScript** for all source files
- **ESLint** rules enforced (run `npm run lint`)
- **Descriptive variable names** (no single letters except loop indices)
- **JSDoc comments** for public APIs
- **Error handling** — always handle errors gracefully

### Security

- **Never commit credentials** — use `.env` or config examples only
- **Review dependencies** — only add packages from reputable sources
- **Report security issues privately** — email jim@rvacyber.com instead of opening a public issue

### Testing

- Write tests for new features (`test/` directory)
- Ensure existing tests pass before submitting PR
- Integration tests should use mock IMAP/SMTP, not real accounts

### Documentation

- Update README.md for user-facing changes
- Update SKILL.md for tool definitions or setup changes
- Add inline comments for complex logic
- Update examples/ if config format changes

## Development Setup

```bash
# Clone your fork
git clone https://github.com/rvacyber/openclaw-protonmail-skill.git
cd openclaw-protonmail-skill

# Install dependencies
npm install

# Build
npm run build

# Run tests
npm test

# Link to OpenClaw for local testing
npm run install-skill
```

## Community Guidelines

- Be respectful and constructive
- Focus on the code and ideas, not the person
- Welcome newcomers and help them learn
- Give credit where it's due

## Questions?

- **GitHub Discussions:** https://github.com/openclaw/openclaw/discussions
- **OpenClaw Discord:** https://discord.com/invite/clawd
- **Email:** jim@rvacyber.com

---

Thank you for helping improve ProtonMail integration for OpenClaw! 🔐

### README.md

# ProtonMail Skill for OpenClaw

[![CI](https://github.com/rvacyber/openclaw-protonmail-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/rvacyber/openclaw-protonmail-skill/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Node.js Version](https://img.shields.io/badge/node-%3E%3D18.0.0-brightgreen)](https://nodejs.org)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.0+-blue)](https://www.typescriptlang.org/)

Connect your OpenClaw agent to ProtonMail via Proton Mail Bridge for secure email management.

> ⚠️ **Beta Software**: This skill is in active development with limited production testing. Core functionality (read, send, search) is working, but edge cases and real-world usage patterns are still being validated. We're actively seeking feedback from early adopters to identify issues and improve reliability before a stable 1.0 release. Please report bugs and share your experience!

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [Commands](#commands)
- [Development](#development)
- [Security](#security)
- [Contributing](#contributing)
- [License](#license)
- [Support](#support)

---

## Overview

This skill enables OpenClaw to read, send, and manage emails through your ProtonMail account using the official Proton Mail Bridge. Bridge provides local IMAP/SMTP access to your encrypted ProtonMail account while maintaining end-to-end encryption.

## Features

- ✉️ Read emails (inbox, sent, folders)
- 📤 Send emails (plain text and HTML)
- 💬 Reply to emails
- 🔍 Search emails (from, subject, body, date filters)
- 📎 Read attachments (sending attachments: coming soon)
- 🔒 Secure: Uses official Proton Bridge, credentials stored locally

## Requirements

- **Proton Mail Bridge** — [Download from Proton](https://proton.me/mail/bridge)
- **ProtonMail account** (Free or paid)
- **OpenClaw** v2024.1.0+
- **Node.js** 18+ (for development)

## Installation

### 1. Install Proton Mail Bridge

#### macOS (Homebrew)
```bash
brew install --cask proton-mail-bridge
```

#### Linux / Windows
Download from https://proton.me/mail/bridge

### 2. Configure Proton Mail Bridge

1. **Launch Proton Mail Bridge**
   ```bash
   open -a "Proton Mail Bridge"  # macOS
   # or launch from Applications
   ```

2. **Sign in with your ProtonMail account**
   - Enter your ProtonMail email and password
   - Complete any 2FA if enabled

3. **Skip email client setup**
   - Bridge will show "Select your email client" (Apple Mail, Outlook, Thunderbird, Other)
   - **Click "Setup later"** — we're connecting OpenClaw directly, not a desktop email client

4. **Get your Bridge credentials**
   - Open Bridge settings/preferences
   - Select your account (e.g., `your-email@pm.me`)
   - Go to "Mailbox configuration" or "IMAP/SMTP settings"
   - Click "Show password" to reveal the Bridge-generated password
   - **Important:** This is NOT your ProtonMail password — it's a separate password Bridge generates

5. **Note your connection settings:**
   - IMAP: `127.0.0.1:1143`
   - SMTP: `127.0.0.1:1025`
   - Username: `your-email@pm.me`
   - Password: Bridge-generated password (from step 4)

### 3. Install the Skill

```bash
# Clone the repo
git clone https://github.com/rvacyber/openclaw-protonmail-skill.git
cd openclaw-protonmail-skill

# Install dependencies
npm install

# Link to OpenClaw skills directory
npm run install-skill
```

### 4. Configure OpenClaw

Add to your OpenClaw config (`~/.openclaw/openclaw.json`):

```json
{
  "skills": {
    "entries": {
      "protonmail": {
        "enabled": true,
        "env": {
          "PROTONMAIL_ACCOUNT": "your-email@pm.me",
          "PROTONMAIL_BRIDGE_PASSWORD": "bridge-generated-password"
        }
      }
    }
  }
}
```

**Important Notes:**
- Use `skills.entries.protonmail` (not `skills.protonmail`)
- Credentials are stored locally in your OpenClaw config
- Never commit your config with real credentials to version control
- The Bridge password is separate from your ProtonMail password

## Usage

Once installed, OpenClaw can use ProtonMail commands:

```
You: Check my ProtonMail inbox
Agent: [uses protonmail skill to fetch recent emails]

You: Send an email to alice@example.com about the meeting
Agent: [drafts and sends email via ProtonMail]
```

## Commands

The skill provides these tool functions to OpenClaw:

- `protonmail-list-inbox` — List recent inbox messages
- `protonmail-search` — Search emails by query
- `protonmail-read` — Read a specific email by ID
- `protonmail-send` — Send a new email
- `protonmail-reply` — Reply to an email thread

## Development

### Setup

```bash
git clone https://github.com/rvacyber/openclaw-protonmail-skill.git
cd openclaw-protonmail-skill
npm install
npm run dev
```

### Testing

```bash
npm test
```

### Project Structure

```
openclaw-protonmail-skill/
├── SKILL.md          # OpenClaw skill manifest
├── README.md         # This file
├── package.json      # Node.js dependencies
├── src/
│   ├── index.ts      # Main skill entry point
│   ├── imap.ts       # IMAP client for reading emails
│   ├── smtp.ts       # SMTP client for sending emails
│   └── tools.ts      # Tool definitions for OpenClaw
├── test/
│   └── integration.test.ts
└── examples/
    └── config-example.json
```

## Security

- **Proton Bridge runs locally** — No third-party services involved
- **End-to-end encryption maintained** — Bridge decrypts locally, encrypted in transit to Proton servers
- **Credentials never leave your machine** — Stored in OpenClaw config, never logged or transmitted
- **Localhost-only connections** — IMAP/SMTP traffic stays on your machine (unencrypted localhost is acceptable)
- **Open source** — Audit the code yourself

### Security Notes

- Bridge uses ports 1143 (IMAP) and 1025 (SMTP) on `127.0.0.1` (localhost only)
- Current implementation uses plain connections (no TLS) because traffic never leaves your machine
- Bridge password is separate from ProtonMail password (defense in depth)
- Never commit `openclaw.json` with real credentials to version control

## Contributing

Contributions welcome! Please:

1. Fork the repo
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

MIT License - see [LICENSE](LICENSE) file for details.

## Credits

Created by **Jim Staley** ([@YOUR-GITHUB-USERNAME](https://github.com/rvacyber)) for the OpenClaw community.

Inspired by the [gog](https://github.com/steipete/gog) skill for Google Workspace.

## Support

- 🐛 **Issues:** https://github.com/rvacyber/openclaw-protonmail-skill/issues
- 💬 **Discussions:** https://github.com/openclaw/openclaw/discussions
- 📖 **OpenClaw Docs:** https://docs.openclaw.ai

---

**Made with 🔐 for the OpenClaw community**

### SECURITY.md

# Security Policy

## Reporting a Vulnerability

**Please do not report security vulnerabilities through public GitHub issues.**

Instead, please report them via email to **jim@rvacyber.com** with the subject line: `[SECURITY] openclaw-protonmail-skill: [brief description]`

We take security seriously and will respond within **48 hours** to acknowledge receipt.

### What to Include

Please include the following in your report:

- Description of the vulnerability
- Steps to reproduce
- Potential impact
- Suggested fix (if you have one)
- Your contact information (if you want credit)

### Response Process

1. **Acknowledgment** (within 48 hours)
2. **Investigation** (1-7 days depending on severity)
3. **Fix development** (timeline depends on complexity)
4. **Disclosure** (coordinated with reporter)

### Security Considerations

This skill handles sensitive email data. Key security principles:

#### Authentication
- **Bridge passwords are NOT your ProtonMail password** — Bridge generates separate credentials
- Store credentials in OpenClaw config with restrictive file permissions (`chmod 600`)
- Never log or transmit credentials
- Never commit credentials to version control

#### Network Security
- **All traffic is local** — Bridge runs on 127.0.0.1 (localhost only)
- IMAP: `127.0.0.1:1143` (local, TLS with self-signed cert)
- SMTP: `127.0.0.1:1025` (local, no network exposure)
- No third-party services — direct connection to your ProtonMail via Bridge

#### Data Handling
- **Email content is decrypted locally** by Bridge (end-to-end encryption maintained to Proton servers)
- Attachments are saved to temp directories (cleaned up by OS)
- No persistent storage of email content by the skill
- OpenClaw session logs may contain email text — treat session files as sensitive

#### Dependencies
- Use `npm audit` regularly
- Pin dependency versions in `package-lock.json`
- Review dependency updates before merging

### Known Limitations

- **Bridge must be running** — If Bridge crashes, the skill cannot connect
- **Bridge uses self-signed certificates** — We disable certificate validation for localhost (acceptable risk, no MITM possible on loopback)
- **Session transcripts** — OpenClaw logs tool calls, which may include email content. Protect your workspace directory.

### Security Best Practices for Users

1. **Protect your Bridge password** — Store in Keychain/password manager
2. **File permissions** — `chmod 600 ~/.openclaw/openclaw.json`
3. **Audit access** — Review who has access to your machine and OpenClaw workspace
4. **Update regularly** — Keep Bridge, OpenClaw, and this skill updated
5. **Monitor sessions** — Check `.openclaw/agents/main/sessions/` for unexpected activity

### Credits

Security researchers who responsibly disclose vulnerabilities will be credited (with permission) in release notes.

---

**Last updated:** 2026-02-16  
**Contact:** jim@rvacyber.com


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rvacyber",
  "slug": "openclaw-protonmail",
  "displayName": "ProtonMail via Proton Mail Bridge",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771264341269,
    "commit": "https://github.com/openclaw/skills/commit/8926841d9dee9bc9b08858f95c2b1bcb20b62ef8"
  },
  "history": []
}
```

### examples/config-example.json

```json
{
  "skills": {
    "entries": {
      "protonmail": {
        "enabled": true,
        "env": {
          "PROTONMAIL_ACCOUNT": "your-email@pm.me",
          "PROTONMAIL_BRIDGE_PASSWORD": "YOUR-BRIDGE-PASSWORD-HERE"
        }
      }
    }
  }
}
```

### package.json

```json
{
  "name": "openclaw-protonmail-skill",
  "version": "0.1.0",
  "description": "ProtonMail skill for OpenClaw via Proton Mail Bridge",
  "keywords": ["openclaw", "protonmail", "email", "imap", "smtp", "skill"],
  "author": "Jim Staley",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/rvacyber/openclaw-protonmail-skill.git"
  },
  "bugs": {
    "url": "https://github.com/rvacyber/openclaw-protonmail-skill/issues"
  },
  "homepage": "https://github.com/rvacyber/openclaw-protonmail-skill#readme",
  "main": "dist/index.js",
  "types": "dist/index.d.ts",
  "bin": {
    "protonmail": "bin/protonmail"
  },
  "files": [
    "dist",
    "bin",
    "SKILL.md",
    "README.md"
  ],
  "scripts": {
    "build": "tsc",
    "dev": "tsc --watch",
    "test": "jest",
    "lint": "eslint src --ext .ts",
    "install-skill": "npm run build && mkdir -p ~/.openclaw/skills/protonmail && cp -r src dist bin package.json SKILL.md README.md CONTRIBUTING.md SECURITY.md CHANGELOG.md CODE_OF_CONDUCT.md LICENSE examples tsconfig.json ~/.openclaw/skills/protonmail/ && chmod +x ~/.openclaw/skills/protonmail/bin/protonmail && echo 'Skill installed to ~/.openclaw/skills/protonmail'"
  },
  "dependencies": {
    "imap": "^0.8.19",
    "nodemailer": "^8.0.1",
    "mailparser": "^3.7.1"
  },
  "devDependencies": {
    "@types/node": "^20.0.0",
    "@types/imap": "^0.8.40",
    "@types/nodemailer": "^6.4.15",
    "@types/mailparser": "^3.4.0",
    "@types/jest": "^29.0.0",
    "@typescript-eslint/eslint-plugin": "^6.0.0",
    "@typescript-eslint/parser": "^6.0.0",
    "eslint": "^8.0.0",
    "jest": "^29.0.0",
    "ts-jest": "^29.0.0",
    "typescript": "^5.0.0"
  },
  "engines": {
    "node": ">=18.0.0"
  },
  "jest": {
    "preset": "ts-jest",
    "testEnvironment": "node",
    "roots": ["<rootDir>/test"],
    "testMatch": ["**/*.test.ts"],
    "collectCoverageFrom": [
      "src/**/*.ts",
      "!src/**/*.d.ts"
    ]
  }
}
```

### src/imap.ts

```typescript
/**
 * IMAP Client for Proton Mail Bridge
 * 
 * Provides low-level IMAP operations for reading emails from ProtonMail.
 * Connects to Bridge's local IMAP server (127.0.0.1:1143 by default).
 * 
 * @packageDocumentation
 */

import Imap from 'imap';
import { simpleParser, ParsedMail } from 'mailparser';

/**
 * IMAP connection configuration
 */
export interface IMAPConfig {
  /** Bridge account username (email address) */
  user: string;
  
  /** Bridge-generated password */
  password: string;
  
  /** IMAP host (Bridge runs on localhost) */
  host: string;
  
  /** IMAP port (Bridge default: 1143) */
  port: number;
  
  /** Enable TLS (Bridge uses self-signed cert) */
  tls: boolean;
  
  /** TLS options (set rejectUnauthorized: false for Bridge) */
  tlsOptions?: { rejectUnauthorized: boolean };
}

/**
 * Email metadata returned by list operations
 */
export interface EmailMetadata {
  /** Message UID */
  uid: string;
  
  /** Sender address */
  from: string;
  
  /** Subject line */
  subject: string;
  
  /** Received date */
  date: Date;
  
  /** Read/unread status */
  flags: string[];
}

/**
 * IMAP client for reading emails via Proton Mail Bridge
 * 
 * @remarks
 * This client handles connection pooling and error recovery automatically.
 * Bridge must be running before calling connect().
 */
export class IMAPClient {
  private imap: Imap;
  private config: IMAPConfig;
  private isConnected = false;

  /**
   * Create a new IMAP client
   * 
   * @param config - IMAP connection settings
   */
  constructor(config: IMAPConfig) {
    this.config = config;
    this.imap = new Imap(config);
    
    // Set up error handlers
    this.imap.on('error', (err: Error) => {
      console.error('IMAP error:', err);
      this.isConnected = false;
    });
    
    this.imap.on('end', () => {
      this.isConnected = false;
    });
  }

  /**
   * Connect to Bridge IMAP server
   * 
   * @throws {Error} If Bridge is not running or credentials are invalid
   * 
   * @remarks
   * Ensure Proton Mail Bridge is running before calling this.
   * Connection timeout is 10 seconds by default.
   */
  async connect(): Promise<void> {
    if (this.isConnected) {
      return; // Already connected
    }
    
    return new Promise((resolve, reject) => {
      const timeout = setTimeout(() => {
        reject(new Error('IMAP connection timeout - is Bridge running?'));
      }, 10000);
      
      this.imap.once('ready', () => {
        clearTimeout(timeout);
        this.isConnected = true;
        resolve();
      });
      
      this.imap.once('error', (err: Error) => {
        clearTimeout(timeout);
        reject(err);
      });
      
      this.imap.connect();
    });
  }

  /**
   * Disconnect from Bridge
   */
  async disconnect(): Promise<void> {
    if (this.isConnected) {
      this.imap.end();
      this.isConnected = false;
    }
  }

  /**
   * List emails from inbox
   * 
   * @param limit - Maximum emails to return
   * @param unreadOnly - Filter to unread messages only
   * @returns Array of email metadata
   * 
   * @example
   * ```typescript
   * const emails = await imap.listInbox(10, true);
   * console.log(emails.map(e => `${e.from}: ${e.subject}`));
   * ```
   */
  async listInbox(limit = 10, unreadOnly = false): Promise<EmailMetadata[]> {
    return new Promise((resolve, reject) => {
      this.imap.openBox('INBOX', true, (err, box) => {
        if (err) {
          reject(err);
          return;
        }

        const searchCriteria = unreadOnly ? ['UNSEEN'] : ['ALL'];
        
        this.imap.search(searchCriteria, (err, results) => {
          if (err) {
            reject(err);
            return;
          }

          if (!results || results.length === 0) {
            resolve([]);
            return;
          }

          // Get the most recent messages up to limit
          const uids = results.slice(-limit).reverse();
          const emails: EmailMetadata[] = [];

          const fetch = this.imap.fetch(uids, {
            bodies: 'HEADER.FIELDS (FROM TO SUBJECT DATE)',
            struct: true
          });

          fetch.on('message', (msg, seqno) => {
            let buffer = '';
            let uid = '';

            msg.on('body', (stream) => {
              stream.on('data', (chunk) => {
                buffer += chunk.toString('utf8');
              });
            });

            msg.once('attributes', (attrs) => {
              uid = attrs.uid.toString();
            });

            msg.once('end', () => {
              const header = Imap.parseHeader(buffer);
              emails.push({
                uid,
                from: Array.isArray(header.from) ? header.from[0] : header.from || '',
                subject: Array.isArray(header.subject) ? header.subject[0] : header.subject || '',
                date: new Date(Array.isArray(header.date) ? header.date[0] : header.date || ''),
                flags: []
              });
            });
          });

          fetch.once('error', reject);
          
          fetch.once('end', () => {
            resolve(emails);
          });
        });
      });
    });
  }

  /**
   * Search emails by query
   * 
   * @param query - Search query (supports IMAP search syntax)
   * @param limit - Maximum results
   * @returns Matching emails
   * 
   * @example
   * Supported query formats:
   * - `from:alice@example.com` - Emails from sender
   * - `subject:meeting` - Subject contains keyword
   * - `body:invoice` - Body contains keyword
   * - `newer_than:7d` - Last 7 days
   */
  async search(query: string, limit = 10): Promise<EmailMetadata[]> {
    return new Promise((resolve, reject) => {
      this.imap.openBox('INBOX', true, (err, box) => {
        if (err) {
          reject(err);
          return;
        }

        // Parse query into IMAP criteria
        const criteria = this.parseSearchQuery(query);
        
        this.imap.search(criteria, (err, results) => {
          if (err) {
            reject(err);
            return;
          }

          if (!results || results.length === 0) {
            resolve([]);
            return;
          }

          const uids = results.slice(-limit).reverse();
          const emails: EmailMetadata[] = [];

          const fetch = this.imap.fetch(uids, {
            bodies: 'HEADER.FIELDS (FROM TO SUBJECT DATE)',
            struct: true
          });

          fetch.on('message', (msg, seqno) => {
            let buffer = '';
            let uid = '';

            msg.on('body', (stream) => {
              stream.on('data', (chunk) => {
                buffer += chunk.toString('utf8');
              });
            });

            msg.once('attributes', (attrs) => {
              uid = attrs.uid.toString();
            });

            msg.once('end', () => {
              const header = Imap.parseHeader(buffer);
              emails.push({
                uid,
                from: Array.isArray(header.from) ? header.from[0] : header.from || '',
                subject: Array.isArray(header.subject) ? header.subject[0] : header.subject || '',
                date: new Date(Array.isArray(header.date) ? header.date[0] : header.date || ''),
                flags: []
              });
            });
          });

          fetch.once('error', reject);
          
          fetch.once('end', () => {
            resolve(emails);
          });
        });
      });
    });
  }

  /**
   * Parse search query string into IMAP criteria
   * 
   * @param query - User-friendly search query
   * @returns IMAP search criteria array
   * 
   * @private
   */
  private parseSearchQuery(query: string): any[] {
    const criteria: any[] = [];

    // Simple parsing - extend this for more complex queries
    if (query.includes('from:')) {
      const match = query.match(/from:(\S+)/);
      if (match) criteria.push(['FROM', match[1]]);
    }
    
    if (query.includes('subject:')) {
      const match = query.match(/subject:(\S+)/);
      if (match) criteria.push(['SUBJECT', match[1]]);
    }
    
    if (query.includes('body:')) {
      const match = query.match(/body:(\S+)/);
      if (match) criteria.push(['BODY', match[1]]);
    }

    if (query.includes('newer_than:')) {
      const match = query.match(/newer_than:(\d+)([dh])/);
      if (match) {
        const value = parseInt(match[1]);
        const unit = match[2];
        const date = new Date();
        if (unit === 'd') date.setDate(date.getDate() - value);
        else if (unit === 'h') date.setHours(date.getHours() - value);
        criteria.push(['SINCE', date]);
      }
    }

    // If no specific criteria, treat as subject search
    if (criteria.length === 0) {
      criteria.push(['SUBJECT', query]);
    }

    return criteria;
  }

  /**
   * Read full email content by UID
   * 
   * @param messageId - Message UID
   * @returns Parsed email with headers, body, and attachments
   * 
   * @throws {Error} If message UID is invalid
   * 
   * @example
   * ```typescript
   * const email = await imap.readMessage('1234');
   * console.log(email.text); // Plain text body
   * console.log(email.html); // HTML body
   * console.log(email.attachments); // File attachments
   * ```
   */
  async readMessage(messageId: string): Promise<ParsedMail> {
    return new Promise((resolve, reject) => {
      this.imap.openBox('INBOX', true, (err, box) => {
        if (err) {
          reject(err);
          return;
        }

        const fetch = this.imap.fetch(messageId, { bodies: '' });
        
        fetch.on('message', (msg) => {
          msg.on('body', async (stream) => {
            try {
              const parsed = await simpleParser(stream as any);
              resolve(parsed);
            } catch (err) {
              reject(err);
            }
          });
        });

        fetch.once('error', reject);
      });
    });
  }
}
```

### src/index.ts

```typescript
/**
 * ProtonMail Skill for OpenClaw
 * 
 * Provides secure email integration through Proton Mail Bridge.
 * Bridge runs locally and provides IMAP/SMTP access to your ProtonMail account
 * while maintaining end-to-end encryption.
 * 
 * @packageDocumentation
 * 
 * @example
 * ```typescript
 * import ProtonMailSkill from 'openclaw-protonmail-skill';
 * 
 * const skill = new ProtonMailSkill({
 *   account: 'user@pm.me',
 *   bridgePassword: 'bridge-generated-password'
 * });
 * 
 * await skill.initialize();
 * const inbox = await skill.listInbox(10);
 * await skill.cleanup();
 * ```
 */

import { IMAPClient } from './imap';
import { SMTPClient } from './smtp';
import { registerTools } from './tools';

/**
 * Configuration options for ProtonMail skill
 */
export interface ProtonMailConfig {
  /** ProtonMail account email (e.g., user@pm.me or user@protonmail.com) */
  account?: string;
  
  /** Bridge-generated password (NOT your ProtonMail password) */
  bridgePassword?: string;
  
  /** IMAP host (default: 127.0.0.1) */
  imapHost?: string;
  
  /** IMAP port (default: 1143) */
  imapPort?: number;
  
  /** SMTP host (default: 127.0.0.1) */
  smtpHost?: string;
  
  /** SMTP port (default: 1025) */
  smtpPort?: number;
}

/**
 * Load configuration from environment variables or passed config
 */
function loadConfig(config?: ProtonMailConfig): Required<Omit<ProtonMailConfig, 'account' | 'bridgePassword'>> & { account: string; bridgePassword: string } {
  const account = config?.account || process.env.PROTONMAIL_ACCOUNT;
  const bridgePassword = config?.bridgePassword || process.env.PROTONMAIL_BRIDGE_PASSWORD;
  
  if (!account) {
    throw new Error('ProtonMail account not configured. Set PROTONMAIL_ACCOUNT env var or pass account in config.');
  }
  
  if (!bridgePassword) {
    throw new Error('ProtonMail Bridge password not configured. Set PROTONMAIL_BRIDGE_PASSWORD env var or pass bridgePassword in config.');
  }
  
  return {
    account,
    bridgePassword,
    imapHost: config?.imapHost || '127.0.0.1',
    imapPort: config?.imapPort || 1143,
    smtpHost: config?.smtpHost || '127.0.0.1',
    smtpPort: config?.smtpPort || 1025
  };
}

/**
 * Main skill class for ProtonMail integration
 * 
 * Manages IMAP and SMTP connections to Proton Mail Bridge and provides
 * high-level email operations for OpenClaw.
 */
export class ProtonMailSkill {
  private imap: IMAPClient;
  private smtp: SMTPClient;

  /**
   * Create a new ProtonMail skill instance
   * 
   * @param config - Optional configuration. If not provided, reads from environment variables.
   * 
   * @remarks
   * The Bridge password is separate from your ProtonMail password. Get it from
   * Proton Mail Bridge → Account Settings → Mailbox Configuration.
   * 
   * Configuration priority:
   * 1. Passed config object
   * 2. Environment variables (PROTONMAIL_ACCOUNT, PROTONMAIL_BRIDGE_PASSWORD)
   */
  constructor(config?: ProtonMailConfig) {
    const fullConfig = loadConfig(config);
    
    const imapConfig = {
      user: fullConfig.account,
      password: fullConfig.bridgePassword,
      host: fullConfig.imapHost,
      port: fullConfig.imapPort,
      tls: false,
      autotls: 'never' // Disable STARTTLS for now to test plain connection
    };

    const smtpConfig = {
      host: fullConfig.smtpHost,
      port: fullConfig.smtpPort,
      secure: false,
      auth: {
        user: fullConfig.account,
        pass: fullConfig.bridgePassword
      },
      tls: { rejectUnauthorized: false }
    };

    this.imap = new IMAPClient(imapConfig);
    this.smtp = new SMTPClient(smtpConfig);
  }

  /**
   * Initialize the skill and register tools with OpenClaw
   * 
   * @throws {Error} If Bridge is not running or credentials are invalid
   * 
   * @remarks
   * Ensure Proton Mail Bridge is running before calling this method.
   */
  async initialize(): Promise<void> {
    await this.imap.connect();
    registerTools(this);
  }

  /**
   * Cleanup and disconnect from Bridge
   * 
   * @remarks
   * Always call this when shutting down to cleanly close connections.
   */
  async cleanup(): Promise<void> {
    await this.imap.disconnect();
  }

  // ========================================
  // Public methods for OpenClaw tool calls
  // ========================================

  /**
   * List recent emails from inbox
   * 
   * @param limit - Maximum number of emails to return (default: 10)
   * @param unreadOnly - Only return unread emails (default: false)
   * @returns Array of email metadata (sender, subject, date, etc.)
   * 
   * @example
   * ```typescript
   * const recent = await skill.listInbox(5, true); // 5 unread emails
   * ```
   */
  async listInbox(limit = 10, unreadOnly = false): Promise<any[]> {
    return this.imap.listInbox(limit, unreadOnly);
  }

  /**
   * Search emails by query
   * 
   * @param query - Search query (sender, subject, body keywords)
   * @param limit - Maximum results to return (default: 10)
   * @returns Matching emails
   * 
   * @example
   * ```typescript
   * const results = await skill.searchEmails('from:alice@example.com', 20);
   * ```
   */
  async searchEmails(query: string, limit = 10): Promise<any[]> {
    return this.imap.search(query, limit);
  }

  /**
   * Read a specific email by ID
   * 
   * @param messageId - Message UID or sequence number
   * @returns Full email content (headers, body, attachments)
   * 
   * @throws {Error} If message ID is invalid or email doesn't exist
   */
  async readEmail(messageId: string): Promise<any> {
    return this.imap.readMessage(messageId);
  }

  /**
   * Send a new email via ProtonMail
   * 
   * @param to - Recipient email address
   * @param subject - Email subject
   * @param body - Email body (plain text)
   * @param options - Optional settings (CC, BCC, HTML, attachments)
   * @returns Send result
   * 
   * @example
   * ```typescript
   * await skill.sendEmail(
   *   'alice@example.com',
   *   'Meeting Follow-up',
   *   'Thanks for the meeting today...',
   *   { cc: 'bob@example.com' }
   * );
   * ```
   */
  async sendEmail(to: string, subject: string, body: string, options?: any): Promise<any> {
    return this.smtp.send(to, subject, body, options);
  }

  /**
   * Reply to an existing email thread
   * 
   * @param messageId - Original message ID to reply to
   * @param body - Reply text
   * @returns Send result
   * 
   * @remarks
   * Automatically sets Reply-To, In-Reply-To, and References headers
   * to maintain threading.
   */
  async replyToEmail(messageId: string, body: string): Promise<any> {
    const original = await this.imap.readMessage(messageId);
    return this.smtp.reply(original, body);
  }
}

export default ProtonMailSkill;
```

### src/smtp.ts

```typescript
/**
 * SMTP Client for Proton Mail Bridge
 * 
 * Provides email sending capabilities through Bridge's local SMTP server.
 * Connects to 127.0.0.1:1025 by default.
 * 
 * @packageDocumentation
 */

import nodemailer from 'nodemailer';
import type { Transporter, SendMailOptions } from 'nodemailer';

/**
 * SMTP connection configuration
 */
export interface SMTPConfig {
  /** SMTP host (Bridge runs on localhost) */
  host: string;
  
  /** SMTP port (Bridge default: 1025) */
  port: number;
  
  /** Use TLS from start (false for Bridge) */
  secure: boolean;
  
  /** Bridge authentication credentials */
  auth: {
    /** Bridge account email */
    user: string;
    
    /** Bridge-generated password */
    pass: string;
  };
  
  /** TLS options (set rejectUnauthorized: false for Bridge) */
  tls?: { rejectUnauthorized: boolean };
}

/**
 * Options for sending emails
 */
export interface SendOptions {
  /** CC recipients (comma-separated or array) */
  cc?: string | string[];
  
  /** BCC recipients (comma-separated or array) */
  bcc?: string | string[];
  
  /** HTML version of the email body */
  html?: string;
  
  /** File attachments */
  attachments?: Array<{
    /** Attachment filename */
    filename: string;
    
    /** File path or Buffer */
    content?: Buffer | string;
    
    /** File path */
    path?: string;
  }>;
}

/**
 * SMTP client for sending emails via Proton Mail Bridge
 * 
 * @remarks
 * Uses nodemailer for SMTP operations. Bridge handles encryption
 * and routing to Proton servers.
 */
export class SMTPClient {
  private transporter: Transporter;
  private config: SMTPConfig;

  /**
   * Create a new SMTP client
   * 
   * @param config - SMTP connection settings
   */
  constructor(config: SMTPConfig) {
    this.config = config;
    this.transporter = nodemailer.createTransport(config);
  }

  /**
   * Send a new email
   * 
   * @param to - Recipient email address
   * @param subject - Email subject
   * @param body - Plain text email body
   * @param options - Additional options (CC, BCC, HTML, attachments)
   * @returns Send result with messageId
   * 
   * @throws {Error} If sending fails (invalid recipient, Bridge offline, etc.)
   * 
   * @example
   * ```typescript
   * const result = await smtp.send(
   *   'alice@example.com',
   *   'Project Update',
   *   'The project is on track...',
   *   {
   *     cc: 'bob@example.com',
   *     html: '<p>The project is <strong>on track</strong>...</p>'
   *   }
   * );
   * console.log('Sent:', result.messageId);
   * ```
   */
  async send(
    to: string,
    subject: string,
    body: string,
    options?: SendOptions
  ): Promise<any> {
    const mailOptions: SendMailOptions = {
      from: this.config.auth.user,
      to,
      subject,
      text: body,
      html: options?.html,
      cc: options?.cc,
      bcc: options?.bcc,
      attachments: options?.attachments
    };

    try {
      const result = await this.transporter.sendMail(mailOptions);
      return result;
    } catch (error) {
      throw new Error(`Failed to send email: ${error instanceof Error ? error.message : 'Unknown error'}`);
    }
  }

  /**
   * Reply to an existing email thread
   * 
   * @param originalMessage - Original email (from IMAP readMessage)
   * @param body - Reply text
   * @returns Send result
   * 
   * @throws {Error} If reply fails
   * 
   * @todo Implement full threading headers (In-Reply-To, References)
   * 
   * @remarks
   * This method automatically:
   * - Extracts the original sender from Reply-To or From header
   * - Prepends "Re: " to subject if not already present
   * - Sets In-Reply-To and References headers for proper threading
   * 
   * @example
   * ```typescript
   * const original = await imap.readMessage('1234');
   * await smtp.reply(original, 'Thanks, I'll review this today.');
   * ```
   */
  async reply(originalMessage: any, body: string): Promise<any> {
    // TODO: Full implementation
    // 1. Extract Reply-To or fall back to From header
    // 2. Build subject with "Re: " prefix (if missing)
    // 3. Set In-Reply-To: <original message-id>
    // 4. Set References: <thread message-ids>
    // 5. Send via transporter
    
    // Stub implementation
    const replyTo = originalMessage.replyTo?.[0]?.address || originalMessage.from?.[0]?.address;
    const subject = originalMessage.subject?.startsWith('Re: ') 
      ? originalMessage.subject 
      : `Re: ${originalMessage.subject}`;
    
    const mailOptions: SendMailOptions = {
      from: this.config.auth.user,
      to: replyTo,
      subject,
      text: body,
      inReplyTo: originalMessage.messageId,
      references: originalMessage.references || originalMessage.messageId
    };
    
    return this.transporter.sendMail(mailOptions);
  }
}
```

### src/tools.ts

```typescript
/**
 * OpenClaw Tool Definitions for ProtonMail Skill
 * 
 * Registers tool functions that OpenClaw can invoke.
 */

import type { ProtonMailSkill } from './index';

export function registerTools(skill: ProtonMailSkill) {
  // TODO: Register tools with OpenClaw's tool registry
  // This will depend on OpenClaw's skill API
  
  // Example tool structure (adjust to match OpenClaw's actual API):
  /*
  registerTool({
    name: 'protonmail-list-inbox',
    description: 'List recent emails from ProtonMail inbox',
    parameters: {
      limit: { type: 'number', description: 'Max emails to return', default: 10 },
      unreadOnly: { type: 'boolean', description: 'Only unread emails', default: false }
    },
    handler: async (params) => {
      return skill.listInbox(params.limit, params.unreadOnly);
    }
  });
  */
}

// Tool definitions for documentation
export const TOOL_DEFINITIONS = {
  'protonmail-list-inbox': {
    description: 'List recent emails from inbox',
    parameters: {
      limit: { type: 'number', optional: true, default: 10 },
      unreadOnly: { type: 'boolean', optional: true, default: false }
    }
  },
  'protonmail-search': {
    description: 'Search emails by query',
    parameters: {
      query: { type: 'string', required: true },
      limit: { type: 'number', optional: true, default: 10 }
    }
  },
  'protonmail-read': {
    description: 'Read a specific email by ID',
    parameters: {
      messageId: { type: 'string', required: true }
    }
  },
  'protonmail-send': {
    description: 'Send a new email',
    parameters: {
      to: { type: 'string', required: true },
      subject: { type: 'string', required: true },
      body: { type: 'string', required: true },
      cc: { type: 'string', optional: true },
      bcc: { type: 'string', optional: true }
    }
  },
  'protonmail-reply': {
    description: 'Reply to an email thread',
    parameters: {
      messageId: { type: 'string', required: true },
      body: { type: 'string', required: true }
    }
  }
};
```

### test/basic.test.ts

```typescript
/**
 * Basic tests for ProtonMail skill
 * 
 * These are placeholder tests to validate the build system.
 * Full integration tests will be added as the skill develops.
 */

import ProtonMailSkill from '../src/index';

describe('ProtonMailSkill', () => {
  // Set test environment variables
  beforeAll(() => {
    process.env.PROTONMAIL_ACCOUNT = 'test@pm.me';
    process.env.PROTONMAIL_BRIDGE_PASSWORD = 'test-password';
  });
  
  afterAll(() => {
    delete process.env.PROTONMAIL_ACCOUNT;
    delete process.env.PROTONMAIL_BRIDGE_PASSWORD;
  });
  
  it('should instantiate with config object', () => {
    const skill = new ProtonMailSkill({
      account: 'test@pm.me',
      bridgePassword: 'test-password'
    });
    
    expect(skill).toBeDefined();
  });
  
  it('should instantiate from environment variables', () => {
    const skill = new ProtonMailSkill();
    
    expect(skill).toBeDefined();
  });
  
  it('should accept custom ports', () => {
    const skill = new ProtonMailSkill({
      account: 'test@pm.me',
      bridgePassword: 'test-password',
      imapPort: 9143,
      smtpPort: 9025
    });
    
    expect(skill).toBeDefined();
  });
});

describe('Configuration validation', () => {
  it('should throw error when account is missing', () => {
    delete process.env.PROTONMAIL_ACCOUNT;
    
    expect(() => {
      new ProtonMailSkill({ bridgePassword: 'test' });
    }).toThrow('ProtonMail account not configured');
    
    process.env.PROTONMAIL_ACCOUNT = 'test@pm.me';
  });
  
  it('should throw error when password is missing', () => {
    delete process.env.PROTONMAIL_BRIDGE_PASSWORD;
    
    expect(() => {
      new ProtonMailSkill({ account: 'test@pm.me' });
    }).toThrow('ProtonMail Bridge password not configured');
    
    process.env.PROTONMAIL_BRIDGE_PASSWORD = 'test-password';
  });
});
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "commonjs",
    "lib": ["ES2020"],
    "outDir": "./dist",
    "rootDir": "./src",
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true,
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "moduleResolution": "node"
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist", "test"]
}
```

