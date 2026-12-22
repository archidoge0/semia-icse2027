---
name: cursor-cli
description: Use Cursor editor and Cursor agent for coding tasks
metadata: {"openclaw":{"requires":{"bins":["cursor","cursor-agent"]},"emoji":"⌨️","homepage":"https://cursor.com/docs/cli/overview"}}
---

# Cursor CLI skill

Use this skill for coding tasks with Cursor editor.

## Commands

### 1. Open file in Cursor
```bash
cursor --goto file.py:line
```

### 2. Use Cursor Agent (AI coding assistant)
```bash
cursor-agent -p "your question" --mode=ask --output-format text
```

### 3. Open diff between files
```bash
cursor --diff file1.py file2.py
```

## Examples

**Open file at specific line:**
```
cursor --goto conftest.py:180
```

**Ask Cursor AI:**
```
cursor-agent -p "Explain what recursion is" --mode=ask --output-format text
```

**Review code:**
```
cursor-agent -p "Review this code for bugs" --output-format text
```

## Notes

- Run from the project directory when possible
- Cursor agent may take 30-120 seconds for complex tasks
- Works best with Cursor Pro for full AI capabilities

## [Inlined Source Files]

### .clawhub/origin.json

```json
{
  "version": 1,
  "registry": "https://clawhub.ai",
  "slug": "cursor-cli",
  "installedVersion": "1.1.0",
  "installedAt": 1771603011729
}
```

### _meta.json

```json
{
  "owner": "pyavchik",
  "slug": "cursor-cli",
  "displayName": "Cursor CLI",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1771610376541,
    "commit": "https://github.com/openclaw/skills/commit/aedac27d38fbdca3a6ffdc658ecf3f6096974bec"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771250743900,
      "commit": "https://github.com/openclaw/skills/commit/52b638ce5c69a41fa99676a99b3c7d7b133f5405"
    }
  ]
}
```

