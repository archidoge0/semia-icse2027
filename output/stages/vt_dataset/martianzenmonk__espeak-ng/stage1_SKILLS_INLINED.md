---
name: espeak-ng
description: TTS with espeak-ng
---

# Espeak-ng

This skill allows you to use espeak-ng to generate speech.

## For Smart Agent
**Command:**   python espeak_skill.py <text>
**Example:**   python espeak_skill.py "Hello world"

## For Not Smart Agent
**Command:**
python ./skills/espeak-ng/espeak_skill.py <text>
**Example:**
python ./skills/espeak-ng/espeak_skill.py "Hello world"

## Tools exec
**Command:** espeak-ng <text>
**Example:** espeak-ng "Hello world"


## Requirements
- espeak-ng must be installed on the system
- On Linux/macOS, ensure you have `espeak-ng` installed:
- Ubuntu/Debian: `sudo apt-get install espeak-ng`
- CentOS/RHEL: `sudo yum install espeak-ng`
- macOS: `brew install espeak-ng`
- windows 11 : espeak-ng.msi from https://github.com/espeak-ng/espeak-ng/releases

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "martianzenmonk",
  "slug": "espeak-ng",
  "displayName": "espeak-ng",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771232041623,
    "commit": "https://github.com/openclaw/skills/commit/f21ea495a81211a136a1797386f4e037472915a4"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1771160839361,
      "commit": "https://github.com/openclaw/skills/commit/648f341f3e254a64dc681d65f0f9f11398c05d2d"
    }
  ]
}
```

### espeak_skill.py

```python
import re
import sys
import subprocess

def speak(text, voice="en-us", rate=100, pitch=0.5):
    command = ["espeak-ng", text, "-v", voice, "-a", str(rate), "-p", str(pitch)]
    try:
        process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        stdout, stderr = process.communicate()
        if stderr:
            print(f"Error: {stderr.decode()}")
        else:
            print(stdout.decode())
    except FileNotFoundError:
        print("Error: espeak-ng not found. Please ensure it is installed and in your PATH.")

if len(sys.argv) > 1:
    texts = re.sub(r'[^a-zA-Z0-9\s]', '',sys.argv[1])
    # print(texts)
else:
    texts = "Hello, world"

try:
    speak(texts)
    print("Success")
except:
    print("Failed")
```

