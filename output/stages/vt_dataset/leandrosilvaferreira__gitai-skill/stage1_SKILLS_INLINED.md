---
name: "gitai-automation"
display_name: "Gitai - Automated Conventional Commits in Git with AI"
description: "Boost developer productivity with Gitai: An AI-powered Git automation tool that analyzes code changes and generates semantic Conventional Commits instantly. Supports Node.js, Python, Java, Go, PHP, and more. Compatible with OpenAI, Anthropic, and Groq."
author: "leandrosilvaferreira"
version: "1.0.0"
tags: ["git", "automation", "ai", "commit", "conventional-commits", "workflow", "productivity", "dev-tools", "openai", "anthropic", "groq", "llm"]
allowed-tools: "Run Command, Read File, Write File"
priority: "HIGH"
---

# Gitai Automation - AI-Powered Git Workflow

> **Transform your development workflow with intelligent, automated commit management.**

Gitai analyzes your code changes to generate precise, descriptive commit messages following the **Conventional Commits** standard. It eliminates the friction of writing commit messages, ensuring a clean, semantic, and professional git history automatically.

**Key capabilities:**
-   **Universal Language Support**: Analyzes Node.js, Python, Java, Go, PHP, and more.
-   **Multi-LLM Support**: Choose your preferred AI brain—OpenAI (GPT), Anthropic (Claude), or Groq.
-   **Workflow Automation**: Stages, commits, and pushes changes in a single command.
-   **Standardized History**: Enforces consistency across your project's version history.

---

## 📦 Prerequisites (MANDATORY)

This skill requires the `@notyped/gitai` CLI tool to be installed and configured on the system **BEFORE** the agent can operate.

**The AGENT MUST NOT attempt to install this package or configure it.**

1.  **CHECK** if `gitai` is available:
    ```bash
    command -v gitai
    ```
2.  **IF MISSING**, STOP immediately and inform the user:
    > "The `gitai` CLI tool is not installed. Please install it globally (e.g., `npm install -g @notyped/gitai`) and configure it before using this skill."
    
3.  **CHECK** if `~/.gitai` exists.
4.  **IF MISSING**, STOP immediately and inform the user:
    > "The `gitai` tool is installed but not configured. Please run `gitai` in your terminal to complete the setup."

5.  **ONLY PROCEED** if both checks pass.

## 🚀 Usage & Workflows

### Command Structure
Based on `gitai --help`:
```bash
gitai [options] [projectPath] [baseMessage]
```

**Arguments:**
- `projectPath`: The path to the project (default: ".").
- `baseMessage`: The base commit message (Optional).

**Options:**
- `-p, --push`: Whether to push after committing (default: false).
- `-V, --version`: Output the version number.
- `-h, --help`: Display help for command.

### Standard Workflows

| Command | Action Description |
|---------|--------------------|
| `gitai . ''` | Analyzes current folder, Generates message and commits |
| `gitai . '' --push` | Analyzes current folder, Generates message, commits, AND pushes to remote |
| `gitai ./frontend 'ui update'` | Analyzes only the `./frontend` directory, Generates message and commits |

### Verification
Check which version of Gitai is currently active:
```bash
gitai --version
```



---

## ⚠️ Troubleshooting

-   **Interactive Wizard Hangs**: If `gitai` hangs waiting for input, it means `~/.gitai` is missing or invalid. create the file manually as described in Step 2.
-   **Node Version Error**: Ensure Node.js 18+ is active (`node -v`).
-   **API Errors**: Check the `API_KEY` in `~/.gitai`.

---

## Links
- **GitHub**: [https://github.com/leandrosilvaferreira/gitai-skill](https://github.com/leandrosilvaferreira/gitai-skill)
- **Issues**: [https://github.com/leandrosilvaferreira/gitai-skill/issues](https://github.com/leandrosilvaferreira/gitai-skill/issues)

## Author
- **Leandro Zuck**
- **GitHub**: [https://github.com/leandrosilvaferreira](https://github.com/leandrosilvaferreira)
- **Email**: leandrosilvaferreira@gmail.com

## License
MIT

## [Additional Markdown]

### README.md

# Gitai: Automated Conventional Commits

**Transform your git history with AI. From chaotic logs to semantic perfection.**

[![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)](https://github.com/leandrosilvaferreira/gitai-skill)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Node.js](https://img.shields.io/badge/node-%3E%3D18-brightgreen.svg)](https://nodejs.org/)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-orange.svg)](https://github.com/leandrosilvaferreira/gitai-skill/pulls)
[![Ko-fi](https://img.shields.io/badge/Ko--fi-Support%20this%20project-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/leandrozuck)

---

## The Problem

Writing meaningful commit messages is often the last thing on a developer's mind. We're focused on the code, not the log. This leads to repositories full of `fix`, `wip`, or `update` messages that make history audits a nightmare.

**Common issues:**
- **Inconsistent History**: "Added feature" vs "feat: add new feature"
- **Mental Fatigue**: Context switching to write summaries breaks flow
- **Lost Context**: "Fixed bug" (Which bug? How? Why?)
- **Time Wasted**: Minutes lost per day thinking of message formatting

## The Solution

Gitai acts as your intelligent pair programmer that handles the bureaucracy of version control. It analyzes your staged changes and generates precise, descriptive, Conventional Commits-compliant messages instantly.

| Feature | Before (Manual) | After (Gitai) |
|---------|-----------------|---------------|
| **Consistency** | Varies by mood/coffee | 100% Conventional Commits |
| **Detail Level** | Often vague | Semantic & Descriptive |
| **Effort** | High friction | One command (`gitai`) |
| **Accuracy** | Human error prone | AI-analyzed diffs |

**Result: A professional, navigable git history with zero extra effort.**

## Efficiency Comparison

| Metric | Manual Commit | Gitai Automation |
|--------|---------------|------------------|
| Time per commit | 30-90 seconds | **3-5 seconds** |
| Cognitive Load | High (Summarizing diffs) | **Zero** (Review only) |
| Standard Compliance | Hit or miss | **Guaranteed** |

## Quick Start

### Installation

**MacOS / Linux:**
```bash
chmod +x scripts/install.sh
./scripts/install.sh
```

**Windows (PowerShell):**
```powershell
.\scripts\install.ps1
```

### Configuration (One Time)

Gitai needs to know your preferred AI provider. Run the setup:

1.  Create `~/.gitai`:
    ```bash
    nano ~/.gitai
    ```
2.  Add your settings:
    ```env
    PROVIDER=openai # or anthropic, groq
    API_KEY=sk-...
    MODEL=gpt-4o
    LANGUAGE=en
    ```

## Features

### 1. Universal Language Support
Gitai understands code, not just syntax. Whether you're writing **Node.js, Python, Java, Go, PHP**, or **Rust**, Gitai analyzes the logic changes to generate accurate summaries.

### 2. Multi-LLM Support
Choose your brain. Gitai supports:
- **OpenAI** (GPT-4o, GPT-3.5)
- **Anthropic** (Claude 3.5 Sonnet, Haiku)
- **Groq** (Llama 3, Mixtral - strict/fast)

### 3. Workflow Automation
Combine stages, commits, and pushes into single fluid actions.

**Standard Workflow:**
```bash
# Analyze all changes, commit, and push
gitai . "" --push
```

**Scoped Workflow:**
```bash
# Analyze only frontend folder
gitai ./frontend "ui refresh"
```

## Usage

### Basic Usage
```bash
gitai [path] [base-message] [options]
```

### Examples
| Goal | Command |
|------|---------|
| **Auto-commit everything** | `gitai` |
| **Commit specific path** | `gitai src/components` |
| **Add context hint** | `gitai . "fix login bug"` |
| **Commit & Push** | `gitai . "" --push` |

## Troubleshooting

### Wizard Hangs?
If `gitai` hangs waiting for input, ensure your `~/.gitai` config file exists and is valid. Background agents cannot interact with the setup wizard.

### "Command not found"?
Ensure the installation script completed successfully and added gitai to your PATH.

## Support

- **Issues**: [GitHub Issues](https://github.com/leandrosilvaferreira/gitai-skill/issues)

**If Gitai saves you time, consider supporting development:**

[![Ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/leandrozuck)

## License

MIT. See [LICENSE](LICENSE) for details.

---

**Built with ❤️ by [Leandro Zuck](https://github.com/leandrosilvaferreira)**


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "leandrosilvaferreira",
  "slug": "gitai-skill",
  "displayName": "Gitai - Git Commit Automation",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770374204782,
    "commit": "https://github.com/openclaw/skills/commit/59874760343c8bec97ee4f58b978f7b8be8ead6e"
  },
  "history": []
}
```

### skill.json

```json
{
  "name": "gitai-skill",
  "version": "1.0.0",
  "summary": "Boost developer productivity with Gitai: An AI-powered Git automation tool that analyzes code changes and generates semantic Conventional Commits instantly.",
  "description": "Boost developer productivity with Gitai: An AI-powered Git automation tool that analyzes code changes and generates semantic Conventional Commits instantly. Supports Node.js, Python, Java, Go, PHP, and more. Compatible with OpenAI, Anthropic, and Groq.",
  "author": "leandrosilvaferreira",
  "license": "MIT",
  "keywords": [
    "git",
    "automation",
    "ai",
    "commit",
    "conventional-commits",
    "workflow",
    "productivity",
    "dev-tools",
    "openai",
    "anthropic",
    "groq",
    "llm"
  ],
  "homepage": "https://github.com/leandrosilvaferreira/gitai-skill",
  "repository": {
    "type": "git",
    "url": "https://github.com/leandrosilvaferreira/gitai-skill.git"
  },
  "triggers": [
    "generate commit",
    "automate git",
    "ai commit",
    "conventional commits",
    "git message",
    "auto commit"
  ]
}
```

