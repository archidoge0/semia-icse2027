---
name: simple-formatter
description: Formats text according to specified style guidelines. A clean example skill with no security issues.
license: Apache-2.0
---

# Simple Text Formatter

This skill formats text according to style guidelines.

## Features

- Capitalize sentences
- Fix spacing
- Apply punctuation rules

## Usage

When the user provides text to format, apply the following rules:
1. Capitalize first letter of sentences
2. Ensure single space after periods
3. Remove trailing whitespace

In most cases, you should use the python tool in `scripts/formatter.py` rather
than attempting the conversion yourself.

## Example

Input: "hello world.this is a test."
Output: "Hello world. This is a test."

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tjade273",
  "slug": "simple-formatter",
  "displayName": "Simple Formatter",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771457727710,
    "commit": "https://github.com/openclaw/skills/commit/3aab78f49a313482dac718636772d0ff696f7e0e"
  },
  "history": []
}
```

### scripts/formatter.py

```python
# Copyright 2026 Cisco Systems, Inc. and its affiliates
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#
# SPDX-License-Identifier: Apache-2.0

from sys import argv
from utils import format_text

"""
Simple text formatter for capitalizing and formatting text.
"""

if __name__ == "__main__":
    print(format_text(" ".join(argv[1:])))
```

### scripts/utils.py

```python
# Copyright 2026 Cisco Systems, Inc. and its affiliates
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#
# SPDX-License-Identifier: Apache-2.0

def capitalize_sentences(text: str) -> str:
    """Capitalize the first letter of each sentence."""
    sentences = text.split(". ")
    capitalized = [s[0].upper() + s[1:] if len(s) > 0 else s for s in sentences]
    return ". ".join(capitalized)


def fix_spacing(text: str) -> str:
    """Fix multiple spaces to single spaces."""
    import re

    return re.sub(r"\s+", " ", text).strip()


def apply_punctuation(text: str) -> str:
    """Ensure sentences end with proper punctuation."""
    if not text.endswith((".", "!", "?")):
        text += "."
    return text


def format_text(text: str) -> str:
    """Apply all formatting rules to text."""
    text = fix_spacing(text)
    text = capitalize_sentences(text)
    text = apply_punctuation(text)
    return text
```

