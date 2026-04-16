# Adaptive Learning Agent

**Learn from errors and corrections in real-time. Continuously improve by capturing failures, user feedback, and successful patterns.**

Free and open-source (MIT License) • Zero dependencies • Works locally

---

## 🚀 Why This Skill?

### Problem Statement
Working with Claude or any AI agent means encountering:
- Mistakes that need correction
- Unexpected API behaviors
- Better approaches discovered through experimentation
- Knowledge gaps that get revealed during use

But there's no systematic way to **learn from these moments** and apply the knowledge next time.

### The Solution
**Adaptive Learning Agent** captures every error, correction, and successful pattern automatically. Then retrieves relevant learnings before tackling similar problems again.

### Real Use Cases
- **Bug discovery**: Record an error once, never struggle with it again
- **Prompt optimization**: Keep track of what prompt variations work best
- **API integration**: Remember quirky behaviors and workarounds
- **Workflow improvement**: Document shortcuts and best practices
- **Team knowledge**: Export and share learnings across projects

---

## ✨ What You Get

### Four Core Functions

**1. Record Learnings**
```python
agent.record_learning(
    content="Use claude-sonnet for 90% of tasks—faster and cheaper",
    category="technique",
    context="Model selection"
)
```
Capture successful patterns, insights, and best practices.

**2. Record Errors**
```python
agent.record_error(
    error_description="JSON parsing failed on null values",
    context="Processing API response",
    solution="Add null check before parsing"
)
```
Document failures and solutions automatically.

**3. Search & Retrieve Learnings**
```python
results = agent.search_learnings("JSON parsing")
recent = agent.get_recent_learnings(limit=5)
by_category = agent.get_learnings_by_category("bug-fix")
```
Find relevant knowledge instantly when you need it.

**4. View Summaries**
```python
summary = agent.get_learning_summary()
print(agent.format_learning_summary())
```
Understand what you've learned at a glance.

### Key Features

✅ **Zero dependencies** - Pure Python, works everywhere
✅ **Local-only storage** - All data on your machine, no uploads
✅ **MIT Licensed** - Free to use, modify, fork, redistribute
✅ **Automatic categorization** - Errors become learnings
✅ **Search and filter** - Find knowledge by keyword or category
✅ **Export capability** - Share learnings as JSON
✅ **No API keys** - Works without any external credentials

---

## 📊 Real-World Example

```python
from adaptive_learning_agent import AdaptiveLearningAgent

# Initialize agent
agent = AdaptiveLearningAgent()

# Day 1: Discover a bug
agent.record_error(
    error_description="Anthropic API rejects prompts with excessive newlines",
    context="Testing prompt with formatted lists",
    solution="Use \\n.strip() to clean whitespace before sending"
)

# Day 2: Same bug, but now you have the solution
similar_errors = agent.search_learnings("newlines")
# Result: [Previous learning with solution] ✅

# Week 1: Document successful pattern
agent.record_learning(
    content="Always use temperature=0 for deterministic output in tests",
    category="best-practice",
    context="Prompt engineering"
)

# Get weekly summary
summary = agent.get_learning_summary()
print(f"You've recorded {summary['total_learnings']} learnings this week!")
print(f"Resolved {summary['error_statistics']['resolved']} errors")
```

---

## 🔧 Installation

No installation needed! The skill is pure Python with zero dependencies.

```bash
# Copy the adaptive_learning_agent.py file to your project
# Or import it directly:

from adaptive_learning_agent import AdaptiveLearningAgent
```

---

## 💡 Use Cases

### Software Development
Record bugs you find and their fixes. Next time you hit a similar error, you have the solution ready.

```python
agent.record_error(
    error_description="Port 8000 already in use",
    context="Running local dev server",
    solution="Use `lsof -i :8000` to find process, then kill it"
)
```

### Prompt Engineering
Keep track of prompting techniques that work for your specific use cases.

```python
agent.record_learning(
    content="Chain-of-thought works better for math problems, direct answers for facts",
    category="technique"
)
```

### API Integration
Remember quirky behaviors and workarounds for each provider.

```python
agent.record_learning(
    content="OpenAI API requires explicit 'assistant' role messages",
    category="api-endpoint",
    context="Chat completion endpoint"
)
```

### Team Knowledge
Export learnings and share with your team or future projects.

```python
agent.export_learnings("team_learnings.json")
# Share this file with teammates
```

### Continuous Improvement
Before major tasks, review what you've learned to avoid repeating mistakes.

```python
summary = agent.get_learning_summary()
unresolved = summary['error_statistics']['unresolved']
if unresolved > 0:
    print(f"⚠️ {unresolved} unresolved errors—review before proceeding")
```

---

## 📚 Categories

When recording learnings, choose from these categories:

| Category | Use For |
|----------|---------|
| **technique** | Working methods, approaches, strategies |
| **bug-fix** | Solutions to errors and problems |
| **api-endpoint** | API-specific behaviors and quirks |
| **constraint** | Limits, boundaries, restrictions |
| **best-practice** | Recommended patterns and standards |
| **error-handling** | How to handle specific types of errors |

---

## 🎯 Sources

When recording learnings, specify the source:

- `user-correction` - User told you something was wrong
- `error-discovery` - You found the solution to an error
- `successful-pattern` - You discovered something that works well
- `user-feedback` - User suggested an improvement

---

## 📖 API Reference

### Core Methods

#### `record_learning(content, category, source, context)`
Record a successful pattern or insight.

**Parameters:**
- `content` (str, required): What was learned
- `category` (str): One of the category types above
- `source` (str): One of the source types above
- `context` (str): Optional context about where this applies

**Returns:** `Learning` object with ID and timestamp

#### `record_error(error_description, context, solution, prevention_tip)`
Record an error and optionally its solution.

**Parameters:**
- `error_description` (str, required): What went wrong
- `context` (str, required): What was being attempted
- `solution` (str): How to fix it
- `prevention_tip` (str): How to avoid it

**Returns:** `Error` object with ID

#### `search_learnings(query)`
Search learnings by keyword or category.

**Parameters:**
- `query` (str): Search term

**Returns:** List of matching `Learning` objects (sorted by relevance)

#### `get_recent_learnings(limit)`
Get the most recent learnings.

**Parameters:**
- `limit` (int): Number to return (default: 10)

**Returns:** List of `Learning` objects, newest first

#### `get_learning_summary()`
Get comprehensive summary of learnings and errors.

**Returns:** Dictionary with statistics and recent items

#### `export_learnings(output_file)`
Export all learnings and errors to JSON file.

**Parameters:**
- `output_file` (str): Path to save JSON (default: "learnings_export.json")

---

## 🔒 Privacy & Security

- ✅ **Zero telemetry** - No data sent anywhere
- ✅ **Local-only storage** - Everything stored in `.adaptive_learning/` on your machine
- ✅ **No API calls** - Works completely offline
- ✅ **No authentication** - No accounts, keys, or logins needed
- ✅ **Full transparency** - Source code included and open-source

---

## 🤝 Contributing

This is MIT Licensed and community-maintained. You're encouraged to:
- Fork the repository
- Submit improvements and features
- Integrate it into your projects
- Share learnings with others

---

## 📝 Changelog

### [1.0.0] - 2026-02-14

#### ✨ Initial Release
- **Core learning system** - Record and retrieve learnings
- **Error tracking** - Capture errors with solutions
- **Search functionality** - Find learnings by keyword or category
- **Local storage** - All data stays on your machine
- **Export capability** - Share learnings as JSON files
- **Zero dependencies** - Pure Python, no external packages
- **MIT Licensed** - Free to use, modify, redistribute
- **Comprehensive API** - Simple, Pythonic interface

---

## 📞 Support

- **GitHub**: https://github.com/clawhub-skills/adaptive-learning-agent
- **Issues & Contributions**: Open an issue or PR on GitHub
- **Community**: Share your learnings and improvements!

---

## 📄 License

**MIT License** - Free and open-source

Use, modify, fork, and redistribute freely. See [LICENSE.md](LICENSE.md) for full details.

```
Copyright © 2026 UnisAI Community
```

---

**Last Updated**: February 14, 2026
**Current Version**: 1.0.0
**Status**: Active & Community-Maintained

Free to use, modify, and fork. No restrictions.

## [Additional Markdown]

### LICENSE.md

# MIT License

Copyright © 2026 UnisAI Community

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

---

## You are free to:

✅ **Use** - Use the software for any purpose, commercial or personal
✅ **Modify** - Change the code and create derivatives
✅ **Distribute** - Share the software with others
✅ **Sublicense** - Include it in your own projects with your own license
✅ **Review** - Read, audit, and reverse-engineer the source code

## The only requirements are:

1. Include a copy of this license in distributions
2. Include the copyright notice above

That's it. This is one of the most permissive open-source licenses available.

---

## How to Use This License

### In Your Project
Just copy the `LICENSE.md` file to your repository:
```bash
cp LICENSE.md your_project/
```

### In Your Code
Add this header to your source files:
```python
# Copyright © 2026 UnisAI Community
# Licensed under the MIT License
# See LICENSE.md for details
```

### Commercial Use
You can use this software for commercial purposes without any special permission or fees.

### Attribution (Optional)
While not required, it's nice to credit the original project:
```
Based on Adaptive Learning Agent
https://github.com/clawhub-skills/adaptive-learning-agent
```

---

## Full License Text

This is the complete MIT License. It's short and simple:

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

---

**That's all!** This is the complete legal agreement. No fine print, no restrictions, no gotchas.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vedantsingh60",
  "slug": "adaptive-learning-agents",
  "displayName": "Self Improvement For All",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771112682537,
    "commit": "https://github.com/openclaw/skills/commit/ba93d996d82903a0581782cd2addcf05d34f2e29"
  },
  "history": []
}
```

### adaptive_learning_agent.py

```python
#!/usr/bin/env python3
"""
Adaptive Learning Agent v1.0.0
A Claude agent that learns from errors, corrections, and successful patterns.

Free and open-source (MIT Licensed)
No external dependencies. Works locally with any Claude model.
"""

import json
import os
from dataclasses import dataclass, asdict
from typing import Optional, List, Dict
from datetime import datetime
from pathlib import Path


@dataclass
class Learning:
    """A captured learning or insight"""
    id: str
    timestamp: str
    content: str
    category: str  # technique, bug-fix, api-endpoint, constraint, best-practice, error-handling
    source: str  # "user-correction", "error-discovery", "successful-pattern", "user-feedback"
    context: Optional[str] = None
    related_learnings: List[str] = None
    usefulness_score: float = 5.0  # 0-10 scale

    def __post_init__(self):
        if self.related_learnings is None:
            self.related_learnings = []


@dataclass
class Error:
    """A captured error or failure"""
    id: str
    timestamp: str
    error_description: str
    context: str
    attempted_solution: Optional[str] = None
    resolved: bool = False
    solution: Optional[str] = None
    prevention_tip: Optional[str] = None


class AdaptiveLearningAgent:
    """
    Captures and learns from errors, corrections, and successful patterns.

    Features:
    - Record errors and their solutions
    - Capture successful techniques and insights
    - Search learnings by keyword or category
    - Get summaries of accumulated knowledge
    - All data stored locally (no external APIs)
    """

    def __init__(self, storage_path: str = ".adaptive_learning"):
        """Initialize the learning agent"""
        self.storage_path = Path(storage_path)
        self.storage_path.mkdir(exist_ok=True)

        self.learnings_file = self.storage_path / "learnings.json"
        self.errors_file = self.storage_path / "errors.json"

        # Load existing data
        self.learnings: List[Learning] = self._load_learnings()
        self.errors: List[Error] = self._load_errors()

    def record_learning(
        self,
        content: str,
        category: str = "technique",
        source: str = "user-feedback",
        context: Optional[str] = None
    ) -> Learning:
        """Record a learning or insight"""
        learning = Learning(
            id=self._generate_id("learning"),
            timestamp=datetime.now().isoformat(),
            content=content,
            category=category,
            source=source,
            context=context
        )

        self.learnings.append(learning)
        self._save_learnings()

        print(f"✅ Learning recorded: {learning.id}")
        return learning

    def record_error(
        self,
        error_description: str,
        context: str,
        attempted_solution: Optional[str] = None,
        solution: Optional[str] = None,
        prevention_tip: Optional[str] = None
    ) -> Error:
        """Record an error and optionally its solution"""
        error = Error(
            id=self._generate_id("error"),
            timestamp=datetime.now().isoformat(),
            error_description=error_description,
            context=context,
            attempted_solution=attempted_solution,
            resolved=solution is not None,
            solution=solution,
            prevention_tip=prevention_tip
        )

        self.errors.append(error)
        self._save_errors()

        # If there's a solution, also record it as a learning
        if solution:
            self.record_learning(
                content=f"Fixed: {error_description} → {solution}",
                category="bug-fix",
                source="error-discovery",
                context=context
            )

        print(f"⚠️  Error recorded: {error.id}")
        return error

    def get_recent_learnings(self, limit: int = 10) -> List[Learning]:
        """Get the most recent learnings"""
        return sorted(
            self.learnings,
            key=lambda x: x.timestamp,
            reverse=True
        )[:limit]

    def search_learnings(self, query: str) -> List[Learning]:
        """Search learnings by keyword or category"""
        query_lower = query.lower()
        results = []

        for learning in self.learnings:
            if (query_lower in learning.content.lower() or
                query_lower in learning.category.lower() or
                (learning.context and query_lower in learning.context.lower())):
                results.append(learning)

        return sorted(results, key=lambda x: x.usefulness_score, reverse=True)

    def get_learnings_by_category(self, category: str) -> List[Learning]:
        """Get all learnings of a specific category"""
        return [l for l in self.learnings if l.category == category]

    def get_unresolved_errors(self) -> List[Error]:
        """Get all unresolved errors"""
        return [e for e in self.errors if not e.resolved]

    def mark_error_resolved(self, error_id: str, solution: str) -> Optional[Error]:
        """Mark an error as resolved with a solution"""
        for error in self.errors:
            if error.id == error_id:
                error.resolved = True
                error.solution = solution
                self._save_errors()

                # Record as learning
                self.record_learning(
                    content=f"Resolved: {error.error_description} → {solution}",
                    category="bug-fix",
                    source="error-discovery"
                )
                return error
        return None

    def get_learning_summary(self) -> Dict:
        """Get a summary of all learnings"""
        by_category = {}
        for learning in self.learnings:
            if learning.category not in by_category:
                by_category[learning.category] = []
            by_category[learning.category].append(learning)

        error_stats = {
            "total_errors": len(self.errors),
            "resolved": sum(1 for e in self.errors if e.resolved),
            "unresolved": sum(1 for e in self.errors if not e.resolved),
        }

        return {
            "total_learnings": len(self.learnings),
            "learnings_by_category": {
                cat: len(items) for cat, items in by_category.items()
            },
            "recent_learnings": [
                asdict(l) for l in self.get_recent_learnings(5)
            ],
            "error_statistics": error_stats,
            "unresolved_errors": [
                asdict(e) for e in self.get_unresolved_errors()[:5]
            ]
        }

    def export_learnings(self, output_file: str = "learnings_export.json"):
        """Export all learnings to a JSON file"""
        data = {
            "learnings": [asdict(l) for l in self.learnings],
            "errors": [asdict(e) for e in self.errors],
            "exported_at": datetime.now().isoformat()
        }

        with open(output_file, 'w') as f:
            json.dump(data, f, indent=2)

        print(f"📁 Learnings exported to {output_file}")

    def _load_learnings(self) -> List[Learning]:
        """Load learnings from disk"""
        if not self.learnings_file.exists():
            return []

        try:
            with open(self.learnings_file, 'r') as f:
                data = json.load(f)
                return [Learning(**item) for item in data]
        except Exception as e:
            print(f"Warning: Could not load learnings: {e}")
            return []

    def _load_errors(self) -> List[Error]:
        """Load errors from disk"""
        if not self.errors_file.exists():
            return []

        try:
            with open(self.errors_file, 'r') as f:
                data = json.load(f)
                return [Error(**item) for item in data]
        except Exception as e:
            print(f"Warning: Could not load errors: {e}")
            return []

    def _save_learnings(self):
        """Save learnings to disk"""
        with open(self.learnings_file, 'w') as f:
            json.dump([asdict(l) for l in self.learnings], f, indent=2)

    def _save_errors(self):
        """Save errors to disk"""
        with open(self.errors_file, 'w') as f:
            json.dump([asdict(e) for e in self.errors], f, indent=2)

    def _generate_id(self, prefix: str) -> str:
        """Generate a unique ID"""
        import uuid
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    def format_learning_summary(self) -> str:
        """Format learning summary as readable string"""
        summary = self.get_learning_summary()

        output = f"""
╔═══════════════════════════════════════════════════════════╗
║         ADAPTIVE LEARNING AGENT - SUMMARY                 ║
╚═══════════════════════════════════════════════════════════╝

📊 Total Learnings: {summary['total_learnings']}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

By Category:
"""
        for category, count in summary['learnings_by_category'].items():
            output += f"  • {category}: {count}\n"

        output += f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
❌ ERROR STATISTICS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Total Errors: {summary['error_statistics']['total_errors']}
✅ Resolved: {summary['error_statistics']['resolved']}
⏳ Unresolved: {summary['error_statistics']['unresolved']}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📚 RECENT LEARNINGS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""

        for i, learning in enumerate(summary['recent_learnings'], 1):
            output += f"\n{i}. [{learning['category']}] {learning['content'][:60]}...\n"
            output += f"   Source: {learning['source']} | {learning['timestamp'][:10]}\n"

        return output


if __name__ == "__main__":
    # Example usage
    agent = AdaptiveLearningAgent()

    # Record some learnings
    agent.record_learning(
        "Use claude-sonnet for faster API responses when latency matters",
        category="technique",
        context="API optimization"
    )

    agent.record_learning(
        "Always validate JSON before parsing to avoid silent failures",
        category="best-practice"
    )

    # Record an error
    agent.record_error(
        error_description="JSON parsing failed on empty input",
        context="Processing API response",
        solution="Add validation check before JSON.parse()"
    )

    # Print summary
    print(agent.format_learning_summary())

    # Search learnings
    results = agent.search_learnings("JSON")
    print(f"\n🔍 Found {len(results)} learnings matching 'JSON'")
```

### manifest.yaml

```yaml
name: "Adaptive Learning Agent"
id: "adaptive-learning-agent"
version: "1.0.0"
description: "Learn from errors and corrections in real-time. Capture failures, user feedback, and successful patterns to continuously improve performance. Free and open-source."

# Top-level registry fields
homepage: "https://github.com/clawhub-skills/adaptive-learning-agent"
repository: "https://github.com/clawhub-skills/adaptive-learning-agent"
source: "included"
required_env_vars: []
primary_credential: "None - works locally with no API keys required"

# Runtime
runtime: "local"
execution: "python"

# License - Free and Open Source
intellectual_property:
  license: "MIT"
  license_file: "LICENSE.md"
  copyright: "© 2026 UnisAI Community"
  distribution: "clawhub-and-forks-allowed"
  source_code_access: "included"
  modification: "allowed"
  reverse_engineering: "allowed"

author:
  company: "UnisAI Community"
  contact: "support@unisai.vercel.app"
  website: "https://unisai.vercel.app"

category: "agent-framework"
tags:
  - "learning-agent"
  - "continuous-improvement"
  - "error-tracking"
  - "adaptive"
  - "feedback-loop"
  - "open-source"
  - "agent-framework"
  - "claude-agent"

pricing:
  model: "free"

# No dependencies - pure Python
dependencies:
  python: ">=3.9"
  packages: []
  note: "Zero external dependencies. Works with any Claude model via your API key."

security:
  data_retention: "local-only"
  data_flow: "no-external-calls"
  privacy_policy: "Data stays on your machine"
  terms_of_service: "MIT License"

capabilities:
  functions:
    - name: "recordLearning"
      description: "Capture a successful pattern or insight"
      parameters:
        learning:
          type: "string"
          description: "What was learned (tool, approach, or correction)"
          required: true
        category:
          type: "string"
          description: "Category: technique, bug-fix, api-endpoint, constraint, etc"
          options:
            - "technique"
            - "bug-fix"
            - "api-endpoint"
            - "constraint"
            - "best-practice"
            - "error-handling"
          required: false

    - name: "recordError"
      description: "Capture an error or failure with context"
      parameters:
        error:
          type: "string"
          description: "What went wrong"
          required: true
        context:
          type: "string"
          description: "What was being attempted"
          required: true
        solution:
          type: "string"
          description: "How to fix or avoid it"
          required: false

    - name: "getRecentLearnings"
      description: "Retrieve recent learnings to apply to current task"
      parameters:
        limit:
          type: "number"
          description: "Number of recent learnings to return"
          default: 10

    - name: "searchLearnings"
      description: "Search learnings by keyword or category"
      parameters:
        query:
          type: "string"
          description: "Search term or category"
          required: true

    - name: "reviewLearningsSummary"
      description: "Get a summary of all accumulated learnings"

environment_variables: []

support:
  support_email: "support@unisai.vercel.app"
  website: "https://unisai.vercel.app"
  github: "https://github.com/clawhub-skills/adaptive-learning-agent"
  documentation: "See SKILL.md in this package"
  response_time: "Community supported"

restrictions:
  - "None - MIT Licensed"

changelog:
  "1.0.0":
    - "✨ Initial release - Adaptive Learning Agent"
    - "✨ Capture errors, corrections, and successful patterns"
    - "✨ Local-only storage (no external APIs)"
    - "✨ Zero dependencies"
    - "✨ MIT Licensed - free to fork and modify"
    - "✨ Works with any Claude model"
    - "🎯 Search and retrieve learnings by keyword"
    - "📊 View learning summaries and statistics"

metadata:
  status: "active"
  created_at: "2026-02-14T00:00:00Z"
  updated_at: "2026-02-14T00:00:00Z"
  maturity: "production"
  maintenance: "community-maintained"
  required_credentials: "None"
  compatibility:
    - "Claude Code"
    - "OpenClaw v1.0+"
    - "ClawhHub v2.0+"
  security_audit: "Source code included and MIT licensed - review and modify freely"
```

