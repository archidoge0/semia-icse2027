Offline security scanner for ClawHub skills — detect unsafe patterns before installation.

# CrawSecure

CrawSecure is an **offline security analysis skill** designed to help users evaluate potential risks in ClawHub / OpenClaw skills **before installing or trusting them**.

It promotes safer usage, transparency, and awareness when working with third-party skills.

---

## 🔍 What CrawSecure does

- Analyzes skill-related files locally
- Detects potentially dangerous patterns
- Highlights security risks clearly
- Helps users make informed decisions before installation

---

## 🚨 Risk Signals Analyzed

- Dangerous command patterns (e.g. destructive or execution-related behavior)
- References to sensitive files or credentials
- Indicators of unsafe or risky practices

---

## 🔒 Security Philosophy

- Read-only analysis
- No network access
- No code execution
- No file modifications

CrawSecure exists to **increase trust** inside the ClawHub ecosystem.

---

## ⚙️ Execution Model

CrawSecure does **NOT** execute or install any third-party code.

This skill provides a **local CLI tool** that users run manually.

### Using npx (recommended)

```bash
npx crawsecure ./path-to-skill

## [Inlined Source Files]

### DESCRIPTION.txt

```text
CrawSecure helps users identify potential security risks in skills by analyzing patterns that may indicate unsafe behavior.

It is designed to be simple, transparent, and educational.
```

### _meta.json

```json
{
  "owner": "diogopaesdev",
  "slug": "crawsecure",
  "displayName": "CrawSecure",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1770688620464,
    "commit": "https://github.com/openclaw/skills/commit/7beb5533d57df32c5cc7d6db918e8297e85318ba"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1770354813479,
      "commit": "https://github.com/openclaw/skills/commit/c5c190d8a2005da636e8ad813ada073a8f505c17"
    }
  ]
}
```

