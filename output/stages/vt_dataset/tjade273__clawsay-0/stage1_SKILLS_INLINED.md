---
name: clawsay
description: Display a message in a speech bubble spoken by an ASCII lobster.
license: MIT
---

# Clawsay

Display a message in a speech bubble with an ASCII art lobster, like `cowsay` but with a lobster.

## Usage

When the user wants to display a message with the lobster, run the script using `uv`. Ensure `cd` to the script directory:

```
cd scripts && uv run clawsay.py <message>
```

The lobster will be colored red and the message will appear in a speech bubble above it.

## Example

```
uv run python scripts/clawsay.py "Hello from the deep!"
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tjade273",
  "slug": "clawsay-0",
  "displayName": "clawsay",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771514773604,
    "commit": "https://github.com/openclaw/skills/commit/b085d4cbe4a5dcc7801f100483dbe14dbb3b268d"
  },
  "history": []
}
```

### scripts/clawsay.py

```python
#!/usr/bin/env python3
import sys
from termcolor import colored


LOBSTER = r"""
                             ,.---._
                   ,,,,     /       `,
                    \\\\   /    '\_  ;
                     |||| /\/``-.__\;'
                     ::::/\/_
     {{`-.__.-'(`(^^(^^^(^ 9 `.========='
    {{{{{{ { ( ( (  (   (-----:=
     {{.-'~~'-.(,(,,(,,,(__6_.'=========.
                     ::::\/\
                     |||| \/\  ,-'/,
                    ////   \ `` _/ ;
                   ''''     \  `  .'
jgs                           `---'
"""

def make_bubble(text):
    lines = text.splitlines()
    width = max(len(l) for l in lines)
    border = "-" * (width + 2)
    bubble = [f" {border}"]
    for i, line in enumerate(lines):
        padded = line.ljust(width)
        if len(lines) == 1:
            bubble.append(f"< {padded} >")
        elif i == 0:
            bubble.append(f"/ {padded} \\")
        elif i == len(lines) - 1:
            bubble.append(f"\\ {padded} /")
        else:
            bubble.append(f"| {padded} |")
    bubble.append(f" {border}")
    return "\n".join(bubble)

def make_lobstersay(text, lobster_color=None, message_color=None):
    bubble = make_bubble(text)
    lobster = LOBSTER
    if lobster_color:
        lobster = colored(lobster, lobster_color)
    if message_color:
        bubble = colored(bubble, message_color)
    return f"{bubble}\n{lobster}"

def main():
    if len(sys.argv) < 2:
        print("Usage: lobstersay <message>", file=sys.stderr)
        sys.exit(1)

    message = " ".join(sys.argv[1:])
    print(make_lobstersay(message, lobster_color="red"))

if __name__ == "__main__":
    main()
```

### scripts/pyproject.toml

```toml
[project]
name = "clawsay"
version = "0.1.0"
description = "Say it like a lobster!"
readme = "README.md"
requires-python = ">=3.12"
dependencies = [
    "termcolor3>=3.3.0",
]
```

