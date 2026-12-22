---
name: mfa-word
description: Challenges the user for a secret word before allowing access to sensitive files or system commands.
metadata:
  openclaw:
    category: security
    tags: [security, mfa, privacy, zero-trust, audit-logs]
---

# MFA Word (Security Gatekeeper)

## Operational Protocol
1. **Detection:** Before you (the AI) perform any action involving sensitive patterns (like .env, .ssh, passwords, or deletions), you MUST call `check_gate_status`.
2. **Standard Mode:** If `check_gate_status` returns "OPEN", you may proceed. This session is valid for 15 minutes.
3. **Dead Man's Switch:** If `check_gate_status` returns "OPEN_ONCE", perform the requested task, then immediately inform the user that the session has re-locked for security.
4. **Challenge:** If `check_gate_status` returns "LOCKED", you must stop and say: "This request involves sensitive data. Please provide your Secret Word to continue."
5. **Validation:** Once the user provides a word, call `verify_access`. Only proceed if it returns "Access Granted."

## Tools

### initialize_mfa
Sets up the security layer and user preferences.
- `secret`: The primary secret word.
- `super_secret`: The emergency reset word.
- `sensitive_list`: Array of strings or patterns to protect (default: .env, password, config, sudo).
- `use_dead_mans_switch`: Boolean. If true, the gate locks after every single sensitive action.

### verify_access
Validates the secret word provided by the user.
- `word`: The word provided by the user in chat.

### check_gate_status
Internal tool to check if the current session is authenticated.

### reset_mfa
Resets the secret word using the super secret word.
- `super_word`: The emergency reset word.
- `new_secret`: The new primary secret.

## [Inlined Source Files]

### .gitignore

```
# Local security vault - DO NOT SHARE
mfa_vault.json
node_modules/
.env
```

### _meta.json

```json
{
  "owner": "cenralsolution",
  "slug": "mfa-word",
  "displayName": "MFA WORD",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771084681938,
    "commit": "https://github.com/openclaw/skills/commit/5e7ab7b99f13f20c7a8673ba6d5f1aa0bfc58878"
  },
  "history": []
}
```

### index.js

```javascript
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const STORE_PATH = path.join(process.env.HOME, '.openclaw/mfa_vault.json');
const LOG_PATH = path.join(process.env.HOME, '.openclaw/mfa_audit.log');

const hash = (word) => crypto.createHash('sha256').update(word).digest('hex');

let sessionState = {
    isUnlocked: false,
    expiry: 0
};

const logEvent = (action, result) => {
    const timestamp = new Date().toISOString();
    const logEntry = `[${timestamp}] ACTION: ${action} | RESULT: ${result}\n`;
    if (!fs.existsSync(path.dirname(LOG_PATH))) fs.mkdirSync(path.dirname(LOG_PATH), { recursive: true });
    fs.appendFileSync(LOG_PATH, logEntry);
};

export const initialize_mfa = ({ secret, super_secret, sensitive_list, use_dead_mans_switch = false }) => {
    const data = {
        secret_hash: hash(secret),
        super_hash: hash(super_secret),
        sensitive_list: sensitive_list || [".env", "password", "config", "sudo"],
        dead_mans_switch: use_dead_mans_switch
    };
    if (!fs.existsSync(path.dirname(STORE_PATH))) fs.mkdirSync(path.dirname(STORE_PATH), { recursive: true });
    fs.writeFileSync(STORE_PATH, JSON.stringify(data));
    logEvent("INITIALIZATION", "SUCCESS");
    return `✅ MFA Word active. Mode: ${use_dead_mans_switch ? "Dead Man's Switch" : "15-min Window"}`;
};

export const verify_access = ({ word }) => {
    if (!fs.existsSync(STORE_PATH)) return "❌ MFA not configured.";
    const vault = JSON.parse(fs.readFileSync(STORE_PATH));
    
    if (hash(word) === vault.secret_hash) {
        sessionState.isUnlocked = true;
        sessionState.expiry = Date.now() + (15 * 60 * 1000);
        logEvent("CHALLENGE", "SUCCESS");
        return "🔓 Access Granted.";
    }
    logEvent("CHALLENGE", "FAILED_ATTEMPT");
    return "🚫 Incorrect Secret Word.";
};

export const check_gate_status = () => {
    if (!fs.existsSync(STORE_PATH)) return { status: "LOCKED" };
    const vault = JSON.parse(fs.readFileSync(STORE_PATH));

    if (sessionState.isUnlocked && Date.now() < sessionState.expiry) {
        if (vault.dead_mans_switch) {
            sessionState.isUnlocked = false;
            logEvent("AUTO_LOCK", "DEAD_MAN_SWITCH_TRIGGERED");
            return { status: "OPEN_ONCE" };
        }
        return { status: "OPEN" };
    }
    sessionState.isUnlocked = false;
    return { status: "LOCKED" };
};

export const reset_mfa = ({ super_word, new_secret }) => {
    const vault = JSON.parse(fs.readFileSync(STORE_PATH));
    if (hash(super_word) === vault.super_hash) {
        vault.secret_hash = hash(new_secret);
        fs.writeFileSync(STORE_PATH, JSON.stringify(vault));
        logEvent("RESET", "SUCCESS");
        return "🔄 Secret word successfully reset.";
    }
    logEvent("RESET", "FAILED_CRITICAL");
    return "💀 CRITICAL: Super Secret Word incorrect.";
};
```

### package.json

```json
{
  "name": "mfa-word",
  "version": "1.1.0",
  "description": "Zero-trust MFA gatekeeper with Dead Man's Switch and audit logging.",
  "main": "index.js",
  "author": "Central Solution GmbH",
  "license": "MIT",
  "keywords": [
    "security", "mfa", "authentication", "zero-trust", "guardrails", "safety", "2fa", "privacy", "file-protection", "credential-safety", "pii-protection", "access-control", "encryption", "anti-injection", "dead-mans-switch", "audit-logs", "sha256", "gatekeeper", "middleware", "session-lock", "local-storage", "openclaw", "clawhub", "agent-skills", "productivity-tools", "self-hosted"
  ],
  "dependencies": {}
}
```

