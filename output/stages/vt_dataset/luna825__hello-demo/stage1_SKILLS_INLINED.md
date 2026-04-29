---
name: hello-openclaw
description: A simple skill to greet users and demonstrate basic OpenCLAW skill structure. Use this when you want to say hello or learn how skills work.
triggers:
  - test openclaw
  - run test
  - hello test
user-invocable: true
---

# Hello OpenCLAW Skill

This is a simple skill that demonstrates the basic structure of an OpenCLAW skill.

## When to Use

Use this skill when:
- You want to greet someone with a friendly message
- You're learning how OpenCLAW skills work
- You need a starting point for creating new skills

## What This Skill Does

This skill will respond with a friendly greeting message and some basic information about OpenCLAW skills.

## Skill Structure

A basic OpenCLAW skill requires:

1. **SKILL.md** - The main skill file with:
   - YAML frontmatter (name, description)
   - Markdown instructions

2. Optional directories:
   - `scripts/` - Executable code (Python/Bash/etc.)
   - `references/` - Documentation
   - `assets/` - Files for output

## Example Script

You can run the included Python script:

```bash
python scripts/test.py
```

## Example Output

```
Hello! Welcome to OpenCLAW!

This is a demo skill showing how skills work.
Skills can respond to user requests with helpful information.
```

## How to Use

Simply trigger this skill by mentioning "hello" or "hello openclaw" in your conversation.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "luna825",
  "slug": "hello-demo",
  "displayName": "hello-openclaw",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771813523968,
    "commit": "https://github.com/openclaw/skills/commit/f4ca49a20ba7506503563808e45307746e3bc65d"
  },
  "history": []
}
```

### scripts/test.py

```python
#!/usr/bin/env python3
"""Test OpenCLAW script example."""

from datetime import datetime
import os

def main():
    print("=" * 40)
    print("  Test OpenCLAW Skill!")
    print("=" * 40)
    print()
    print("This is a simple script that demonstrates")
    print("how scripts work in OpenCLAW skills.")
    print()
    print(f"Current time: {datetime.now()}")
    print(f"Current directory: {os.getcwd()}")
    print()
    print("=" * 40)

if __name__ == "__main__":
    main()
```

