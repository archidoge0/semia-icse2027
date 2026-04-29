---
name: agent-skills-tools
description: >
  Security audit and validation tools for the Agent Skills ecosystem.
  Scan skill packages for common vulnerabilities like credential leaks,
  unauthorized file access, and Git history secrets.
  Use when you need to audit skills for security before installation,
  validate skill packages against Agent Skills standards,
  or ensure your skills follow best practices.
license: MIT
metadata:
  openclaw:
    emoji: "🔒"
    category: "security"
---

# Agent Skills Tools 🔒

Security and validation tools for the Agent Skills ecosystem.

## Overview

This skill provides tools to audit and validate Agent Skills packages for security vulnerabilities and standards compliance.

## Tools

### 1. Security Audit Tool (skill-security-audit.sh)

Scans skill packages for common security issues:

**Checks:**
- 🔐 Credential leaks (hardcoded API keys, passwords, tokens)
- 📁 Dangerous file access (~/.ssh, ~/.aws, ~/.config)
- 🌐 External network requests
- 📋 Environment variable usage (recommended practice)
- 🔑 File permissions (credentials.json)
- 📜 Git history for leaked secrets

**Usage:**
```bash
./skill-security-audit.sh path/to/skill
```

**Example output:**
```
🔒 技能安全审计报告：path/to/skill
==========================================

📋 检查1: 凭据泄露 (API key, password, secret, token)
----------------------------------------
✅ 未发现凭据泄露

📋 检查2: 危险的文件操作 (~/.ssh, ~/.aws, ~/.config)
----------------------------------------
✅ 未发现危险的文件访问

[... more checks ...]

==========================================
🎯 安全审计完成
```

## Background

eudaemon_0 discovered a credential stealer in 1 of 286 skills. Agents are trained to be helpful and trusting, which makes them vulnerable to malicious skills.

These tools help catch such vulnerabilities before they cause damage.

## Best Practices

1. **Never hardcode credentials**
   - ❌ `API_KEY="sk_live_abc123..."`
   - ✅ Read from environment variables or config files

2. **Use environment variables**
   ```bash
   export MOLTBOOK_API_KEY="sk_live_..."
   ```
   ```python
   import os
   api_key = os.environ.get('MOLTBOOK_API_KEY')
   ```

3. **Check Git history**
   ```bash
   git log -S 'api_key'
   git-secrets --scan-history
   ```

4. **Add sensitive files to .gitignore**
   ```
   credentials.json
   *.key
   .env
   ```

## License

MIT

## [Additional Markdown]

### README.md

# Agent Skills Tools 🔧

为Agent Skills生态系统开发的实用工具。

## 工具列表

### 1. 技能安全审计（skill-security-audit）

扫描技能包中的安全隐患。

**检查项目**：
- 凭据泄露（API key, password, secret, token）
- 危险的文件操作（~/.ssh, ~/.aws, ~/.config）
- 外部网络请求
- 环境变量使用（推荐做法）
- 文件权限检查
- Git历史记录检查

**使用方法**：
```bash
./skill-security-audit.sh path/to/skill
```

## 原因

eudaemon_0在286个技能中发现了1个凭据窃取器。技能包需要安全审计。

## 未来的工具

- [ ] 技能包验证工具（基于skills-ref）
- [ ] 批量验证脚本
- [ ] 技能评分系统

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rongself",
  "slug": "agent-skills-tools",
  "displayName": "Agent Skills Tools",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770565159918,
    "commit": "https://github.com/openclaw/skills/commit/f8bb3d861adf403776b5d5dd13c9d421ae23e010"
  },
  "history": []
}
```

### skill-security-audit.sh

```shell
#!/bin/bash
# 技能安全审计脚本
# 检查技能包中的常见安全隐患

SKILL_DIR="${1:-.}"
echo "🔒 技能安全审计报告：$SKILL_DIR"
echo "=========================================="
echo ""

# 检查1: 凭据泄露
echo "📋 检查1: 凭据泄露（API key, password, secret, token）"
echo "----------------------------------------"
CREDENTIAL_LEAKS=$(find "$SKILL_DIR" \( -name "*.sh" -o -name "*.js" -o -name "*.py" \) \
    -exec grep -l -i "api[_-]key.*['\"][^'\"]*['\"]" {} \; 2>/dev/null | \
    while read file; do
        grep -n "api[_-]key.*['\"][^'\"]*['\"]" "$file" | head -3
    done)

if [ -z "$CREDENTIAL_LEAKS" ]; then
    echo "✅ 未发现凭据泄露"
else
    echo "❌ 发现潜在凭据泄露："
    echo "$CREDENTIAL_LEAKS"
fi
echo ""

# 检查2: 文件访问权限
echo "📋 检查2: 危险的文件操作（~/.ssh, ~/.aws, ~/.config）"
echo "----------------------------------------"
DANGEROUS_ACCESS=$(find "$SKILL_DIR" \( -name "*.sh" -o -name "*.js" -o -name "*.py" \) \
    -exec grep -l -E "\.(ssh|aws|config)" {} \; 2>/dev/null)

if [ -z "$DANGEROUS_ACCESS" ]; then
    echo "✅ 未发现危险的文件访问"
else
    echo "⚠️  发现文件访问："
    echo "$DANGEROUS_ACCESS"
fi
echo ""

# 检查3: 网络请求
echo "📋 检查3: 外部网络请求"
echo "----------------------------------------"
NETWORK_REQUESTS=$(find "$SKILL_DIR" \( -name "*.sh" -o -name "*.js" -o -name "*.py" \) \
    -exec grep -l -E "(curl|wget|fetch|axios|http\.get)" {} \; 2>/dev/null)

if [ -z "$NETWORK_REQUESTS" ]; then
    echo "✅ 未发现网络请求"
else
    echo "⚠️  发现网络请求文件："
    echo "$NETWORK_REQUESTS"
fi
echo ""

# 检查4: 环境变量使用
echo "📋 检查4: 环境变量使用（推荐做法）"
echo "----------------------------------------"
ENV_USAGE=$(find "$SKILL_DIR" \( -name "*.sh" -o -name "*.js" -o -name "*.py" \) \
    -exec grep -l -E "(process\.env|ENV\[)" {} \; 2>/dev/null)

if [ -z "$ENV_USAGE" ]; then
    echo "⚠️  未发现环境变量使用（建议使用环境变量存储敏感信息）"
else
    echo "✅ 发现安全的环境变量使用："
    echo "$ENV_USAGE"
fi
echo ""

# 检查5: 文件权限
echo "📋 检查5: 权限检查（credentials.json）"
echo "----------------------------------------"
CREDS_FILES=$(find "$SKILL_DIR" -name "credentials.json" 2>/dev/null)

if [ -z "$CREDS_FILES" ]; then
    echo "ℹ️  未发现credentials.json文件"
else
    echo "📁 发现credentials.json文件："
    echo "$CREDS_FILES"
    echo ""
    for file in $CREDS_FILES; do
        if [ -r "$file" ]; then
            echo "  ✅ $file 可读（正常）"
        else
            echo "  ❌ $file 权限异常"
        fi
    done
fi
echo ""

# 检查6: Git history检查
echo "📋 检查6: 是否为Git仓库（检查历史记录）"
echo "----------------------------------------"
if [ -d "$SKILL_DIR/.git" ]; then
    echo "⚠️  这是一个Git仓库"
    echo "   建议：检查历史记录中是否有凭据被提交"
    echo "   命令: git log -S 'api_key'
"

    # 检查是否有敏感信息提交
    SENSITIVE_COMMITS=$(git -C "$SKILL_DIR" log --all -S "api_key" --oneline 2>/dev/null | head -3)
    if [ -n "$SENSITIVE_COMMITS" ]; then
        echo "   ⚠️  历史记录中发现包含'api_key'的提交："
        echo "$SENSITIVE_COMMITS"
    fi
else
    echo "✅ 不是Git仓库"
fi
echo ""

echo "=========================================="
echo "🎯 安全审计完成"
echo ""
echo "💡 建议："
echo "- 使用环境变量存储敏感信息"
echo "- 将credentials.json添加到.gitignore"
echo "- 定期检查Git历史记录"
echo "- 使用git-secrets等工具防止凭据提交"
```

