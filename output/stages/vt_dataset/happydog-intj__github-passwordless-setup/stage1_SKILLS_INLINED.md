---
name: github-passwordless-setup
description: Complete GitHub passwordless authentication setup using SSH keys and Personal Access Tokens. Never type passwords or re-authenticate for Git operations and GitHub API calls.
---

# GitHub Passwordless Setup

Complete guide to setting up passwordless authentication for GitHub using SSH keys and Personal Access Tokens (PAT). Once configured, you'll never need to enter passwords for Git operations or GitHub CLI commands.

**Verified Working:**
- ✅ macOS 10.15+ (tested on 14.4)
- ✅ Linux (Ubuntu, Debian, Fedora, Arch)
- ✅ Windows (WSL2, Git Bash)

## 🎯 What This Solves

**Before:**
- ❌ Type password every time you push/pull
- ❌ GitHub CLI requires re-authentication
- ❌ Tokens expire and break workflows
- ❌ HTTPS URLs need credentials repeatedly

**After:**
- ✅ Zero-password Git operations (push/pull/clone)
- ✅ Zero-password repository creation
- ✅ Zero-password issue/PR management
- ✅ Persistent authentication (no expiration)

## 🚀 Quick Setup

One-line automated setup:

```bash
curl -fsSL https://raw.githubusercontent.com/happydog-intj/github-passwordless-setup/master/setup.sh | bash
```

Or follow the manual steps below.

## 📋 Manual Setup

### Part 1: SSH Key Configuration

SSH keys enable password-free Git operations (push/pull/clone).

#### Step 1: Check for Existing SSH Keys

```bash
ls -la ~/.ssh/*.pub
```

If you see `id_ed25519.pub` or `id_rsa.pub`, you already have a key. Skip to Step 3.

#### Step 2: Generate New SSH Key

**Recommended: ED25519 (most secure)**

```bash
ssh-keygen -t ed25519 -C "your-email@example.com"
```

**Or RSA (if ED25519 not supported):**

```bash
ssh-keygen -t rsa -b 4096 -C "your-email@example.com"
```

**During generation:**
- Press Enter for default location (`~/.ssh/id_ed25519`)
- Enter passphrase (optional but recommended)
- macOS will save passphrase to Keychain

#### Step 3: Copy Public Key

```bash
# macOS
cat ~/.ssh/id_ed25519.pub | pbcopy

# Linux (xclip)
cat ~/.ssh/id_ed25519.pub | xclip -selection clipboard

# Linux (xsel)
cat ~/.ssh/id_ed25519.pub | xsel --clipboard

# Or just display and copy manually
cat ~/.ssh/id_ed25519.pub
```

#### Step 4: Add Key to GitHub

1. Visit: https://github.com/settings/ssh/new
2. **Title**: `Your Computer Name (macOS/Linux)`
3. **Key type**: `Authentication Key`
4. **Key**: Paste your public key
5. Click **Add SSH key**

#### Step 5: Test SSH Connection

```bash
ssh -T git@github.com
```

Expected output:
```
Hi username! You've successfully authenticated, but GitHub does not provide shell access.
```

### Part 2: GitHub Personal Access Token

PAT enables password-free GitHub CLI operations (create repos, manage issues/PRs).

#### Step 1: Generate Token

Visit: https://github.com/settings/tokens/new

**Configuration:**
- **Note**: `OpenClaw CLI Token` (or any description)
- **Expiration**: `No expiration` (or 90 days)
- **Select scopes**:
  - ✅ **repo** (all sub-scopes)
  - ✅ **workflow** (if using GitHub Actions)
  - ✅ **delete_repo** (if you need to delete repositories)
  - ✅ **admin:org** (if managing organizations)

Click **Generate token** and **copy it immediately** (shown only once!).

Format: `ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx`

#### Step 2: Install GitHub CLI

**macOS:**
```bash
brew install gh
```

**Linux (Debian/Ubuntu):**
```bash
type -p curl >/dev/null || (sudo apt update && sudo apt install curl -y)
curl -fsSL https://cli.github.com/packages/githubcli-archive-keyring.gpg | sudo dd of=/usr/share/keyrings/githubcli-archive-keyring.gpg
sudo chmod go+r /usr/share/keyrings/githubcli-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" | sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null
sudo apt update
sudo apt install gh -y
```

**Other Linux:**
See: https://github.com/cli/cli/blob/trunk/docs/install_linux.md

#### Step 3: Configure Token

```bash
# Method 1: Interactive (paste when prompted)
gh auth login --with-token
# Then paste your token and press Enter

# Method 2: One-line (replace YOUR_TOKEN)
echo "ghp_YOUR_TOKEN_HERE" | gh auth login --with-token
```

#### Step 4: Set Git Protocol to SSH

```bash
gh config set git_protocol ssh
```

This ensures `gh` commands use SSH (not HTTPS) for Git operations.

### Part 3: Verification

#### Verify SSH Configuration

```bash
# Test SSH connection
ssh -T git@github.com

# Expected: Hi username! You've successfully authenticated...
```

#### Verify GitHub CLI

```bash
# Check authentication status
gh auth status

# Expected: ✓ Logged in to github.com account username

# Test API access
gh api user --jq '.login'

# Expected: your-username
```

#### Verify Complete Workflow

```bash
# Test creating a repository (will create and delete)
gh repo create test-auth-$(date +%s) --public --description "Test" \
  && echo "✅ Create: SUCCESS" \
  && gh repo delete $(gh repo list --limit 1 --json name --jq '.[0].name') --yes \
  && echo "✅ Delete: SUCCESS"
```

All operations should complete without prompting for passwords.

## 🔄 Convert Existing Repos to SSH

If you have existing repositories using HTTPS URLs:

```bash
# Check current remote
git remote -v

# If it shows https://github.com/...
# Convert to SSH
git remote set-url origin git@github.com:username/repo.git

# Verify
git remote -v
# Should show: git@github.com:username/repo.git
```

**Batch convert all repos in a directory:**

```bash
find . -name ".git" -type d | while read gitdir; do
  cd "$gitdir/.."
  if git remote get-url origin 2>/dev/null | grep -q "https://github.com"; then
    REPO=$(git remote get-url origin | sed 's|https://github.com/|git@github.com:|')
    git remote set-url origin "$REPO"
    echo "✅ Converted: $(pwd)"
  fi
  cd - > /dev/null
done
```

## 🛠️ Automated Setup Script

Save this as `setup.sh`:

```bash
#!/bin/bash
set -e

echo "🔐 GitHub Passwordless Setup"
echo "============================"
echo ""

# Check for existing SSH key
if [ -f ~/.ssh/id_ed25519.pub ]; then
    echo "✅ SSH key already exists"
    SSH_KEY=$(cat ~/.ssh/id_ed25519.pub)
elif [ -f ~/.ssh/id_rsa.pub ]; then
    echo "✅ SSH key already exists (RSA)"
    SSH_KEY=$(cat ~/.ssh/id_rsa.pub)
else
    echo "📝 Generating new ED25519 SSH key..."
    ssh-keygen -t ed25519 -C "$(whoami)@$(hostname)" -f ~/.ssh/id_ed25519 -N ""
    SSH_KEY=$(cat ~/.ssh/id_ed25519.pub)
    echo "✅ SSH key generated"
fi

echo ""
echo "🔑 Your public SSH key:"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "$SSH_KEY"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "📋 Next steps:"
echo "1. Copy the key above"
echo "2. Visit: https://github.com/settings/ssh/new"
echo "3. Paste the key and save"
echo "4. Come back and press Enter to continue"
read -p "Press Enter after adding the key to GitHub..."

# Test SSH
echo ""
echo "🧪 Testing SSH connection..."
if ssh -T git@github.com 2>&1 | grep -q "successfully authenticated"; then
    echo "✅ SSH authentication successful!"
else
    echo "❌ SSH authentication failed. Please check your key on GitHub."
    exit 1
fi

# Check for GitHub CLI
echo ""
if ! command -v gh &> /dev/null; then
    echo "📦 GitHub CLI not found. Install it from:"
    echo "   macOS: brew install gh"
    echo "   Linux: https://github.com/cli/cli/blob/trunk/docs/install_linux.md"
    exit 1
fi

# Configure GitHub CLI
echo "🎫 Configuring GitHub CLI..."
echo "Please enter your GitHub Personal Access Token:"
echo "(Visit https://github.com/settings/tokens/new if you don't have one)"
echo ""
gh auth login --with-token

# Set git protocol to SSH
gh config set git_protocol ssh

# Verify
echo ""
echo "🔍 Verifying configuration..."
if gh auth status &> /dev/null; then
    echo "✅ GitHub CLI authenticated"
    USERNAME=$(gh api user --jq '.login')
    echo "✅ Username: $USERNAME"
else
    echo "❌ GitHub CLI authentication failed"
    exit 1
fi

echo ""
echo "🎉 Setup complete!"
echo ""
echo "You can now:"
echo "  • Push/pull without passwords: git push"
echo "  • Create repos instantly: gh repo create my-project --public"
echo "  • Manage issues/PRs: gh issue create, gh pr list"
echo ""
```

Make it executable and run:

```bash
chmod +x setup.sh
./setup.sh
```

## 🔍 Troubleshooting

### SSH Issues

**Problem: "Permission denied (publickey)"**

```bash
# Check SSH agent
ssh-add -l

# If empty or error, add your key
ssh-add ~/.ssh/id_ed25519

# macOS: Add to Keychain permanently
ssh-add --apple-use-keychain ~/.ssh/id_ed25519
```

**Problem: "Host key verification failed"**

```bash
# Remove old host key
ssh-keygen -R github.com

# Reconnect (will prompt to add new key)
ssh -T git@github.com
```

### GitHub CLI Issues

**Problem: "Requires authentication"**

```bash
# Check token validity
gh auth status

# Re-authenticate
gh auth logout
gh auth login --with-token
```

**Problem: "Token scopes insufficient"**

Create a new token with broader scopes:
- Visit: https://github.com/settings/tokens
- Delete old token
- Create new with `repo`, `workflow`, `delete_repo`

### General Issues

**Check Configuration Files:**

```bash
# SSH config
cat ~/.ssh/config

# GitHub CLI config
cat ~/.config/gh/hosts.yml

# Git config
git config --global --list
```

## 🔒 Security Best Practices

### SSH Keys

1. **Use ED25519** (more secure than RSA)
2. **Set a passphrase** (optional but recommended)
3. **Use ssh-agent** (macOS Keychain, gnome-keyring)
4. **Never share private keys** (`id_ed25519` - no .pub)
5. **Revoke compromised keys immediately** at https://github.com/settings/keys

### Personal Access Tokens

1. **Minimum scopes needed** (don't select all)
2. **Set expiration** (90 days for security, or no expiration for convenience)
3. **Revoke unused tokens** at https://github.com/settings/tokens
4. **Never commit tokens** to repositories
5. **Rotate regularly** (every 90 days recommended)

## 📚 Advanced Configuration

### SSH Config File

Create `~/.ssh/config` for custom settings:

```ssh
Host github.com
  HostName github.com
  User git
  IdentityFile ~/.ssh/id_ed25519
  AddKeysToAgent yes
  UseKeychain yes
```

### Multiple GitHub Accounts

```ssh
# ~/.ssh/config
Host github-personal
  HostName github.com
  User git
  IdentityFile ~/.ssh/id_ed25519_personal

Host github-work
  HostName github.com
  User git
  IdentityFile ~/.ssh/id_ed25519_work
```

Clone with specific account:
```bash
git clone git@github-personal:username/repo.git
git clone git@github-work:company/repo.git
```

### Git Aliases

Add to `~/.gitconfig`:

```ini
[alias]
  pushf = push --force-with-lease
  undo = reset --soft HEAD~1
  amend = commit --amend --no-edit
  sync = !git fetch --all && git pull
```

## 🌐 Environment Variables

Optional environment variables for automation:

```bash
# GitHub CLI
export GH_TOKEN="ghp_xxxxx"  # Auto-auth for gh commands

# Git
export GIT_SSH_COMMAND="ssh -i ~/.ssh/id_ed25519"  # Force specific key
```

Add to your shell profile (`~/.bashrc`, `~/.zshrc`):

```bash
# GitHub CLI auto-auth (optional)
if [ -f ~/.config/gh/token ]; then
  export GH_TOKEN=$(cat ~/.config/gh/token)
fi
```

## 🔄 Maintenance

### Update SSH Key

```bash
# Generate new key
ssh-keygen -t ed25519 -C "new-email@example.com"

# Add to GitHub
cat ~/.ssh/id_ed25519.pub | pbcopy
# Visit: https://github.com/settings/ssh/new

# Update old repos (if using specific key in config)
git config core.sshCommand "ssh -i ~/.ssh/id_ed25519"
```

### Rotate GitHub Token

```bash
# Create new token at https://github.com/settings/tokens/new
# Configure it
echo "ghp_NEW_TOKEN" | gh auth login --with-token

# Revoke old token at https://github.com/settings/tokens
```

## 📊 Comparison: HTTPS vs SSH

| Feature | HTTPS | SSH |
|---------|-------|-----|
| **Authentication** | Username + Token | SSH Key |
| **Password needed** | Every operation | Never |
| **Setup complexity** | Low | Medium |
| **Security** | Good | Excellent |
| **Corporate firewalls** | Usually allowed | Sometimes blocked |
| **Recommendation** | Beginners | Daily use |

## 🎯 Common Workflows

### Create New Project

```bash
# Create repo and push in one go
gh repo create my-project --public --source=. --push

# Or step by step
gh repo create my-project --public
git remote add origin git@github.com:username/my-project.git
git push -u origin main
```

### Clone Private Repo

```bash
# SSH (no password)
git clone git@github.com:username/private-repo.git

# Check access
gh repo view username/private-repo
```

### Manage Issues

```bash
# Create issue
gh issue create --title "Bug found" --body "Description"

# List issues
gh issue list

# Close issue
gh issue close 123
```

## 🤝 Contributing

Found an issue or improvement? Pull requests welcome!

## 📄 License

MIT License

## 🔗 Related Links

- [GitHub SSH Documentation](https://docs.github.com/en/authentication/connecting-to-github-with-ssh)
- [GitHub CLI Manual](https://cli.github.com/manual/)
- [OpenClaw](https://github.com/openclaw/openclaw)

---

**Made with ❤️ for developers who value automation**

## [Additional Markdown]

### README.md

# GitHub Passwordless Setup

**Never type passwords again for Git operations and GitHub API calls!**

[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-macOS%20|%20Linux%20|%20Windows-blue.svg)]()

English | [简体中文](README.zh-CN.md)

## 🎯 What This Does

Configures **complete passwordless authentication** for GitHub using:
1. **SSH Keys** - Zero-password Git operations (push/pull/clone)
2. **Personal Access Token** - Zero-password repository management

**One-time setup, lifetime convenience!**

## ⚡ Quick Start

```bash
curl -fsSL https://raw.githubusercontent.com/happydog-intj/github-passwordless-setup/master/setup.sh | bash
```

## ✨ Before vs After

| Operation | Before | After |
|-----------|--------|-------|
| `git push` | ❌ Password required | ✅ Instant |
| `git clone` | ❌ Password required | ✅ Instant |
| `gh repo create` | ❌ Re-authentication | ✅ Instant |
| Token expiration | ❌ Breaks workflow | ✅ Never expires* |

*with "No expiration" token setting

## 📋 What You Get

### SSH Key Authentication
- ✅ Push code without passwords
- ✅ Pull updates instantly
- ✅ Clone repos seamlessly
- ✅ Works with all Git operations

### GitHub CLI (gh) with PAT
- ✅ Create repositories: `gh repo create`
- ✅ Manage issues: `gh issue create/list`
- ✅ Handle PRs: `gh pr create/merge`
- ✅ All GitHub operations

## 🚀 Manual Setup (5 minutes)

### Part 1: SSH Key (3 minutes)

```bash
# 1. Generate key (if you don't have one)
ssh-keygen -t ed25519 -C "your-email@example.com"

# 2. Copy public key
cat ~/.ssh/id_ed25519.pub | pbcopy  # macOS
cat ~/.ssh/id_ed25519.pub           # Linux (copy manually)

# 3. Add to GitHub
# Visit: https://github.com/settings/ssh/new
# Paste key and save

# 4. Test
ssh -T git@github.com
```

### Part 2: GitHub CLI Token (2 minutes)

```bash
# 1. Create token
# Visit: https://github.com/settings/tokens/new
# Scopes: ✅ repo (select all)
# Click "Generate token" and copy it

# 2. Install GitHub CLI
brew install gh  # macOS
# Linux: https://github.com/cli/cli/blob/trunk/docs/install_linux.md

# 3. Configure token
gh auth login --with-token
# Paste your token

# 4. Set SSH protocol
gh config set git_protocol ssh
```

## 🧪 Verify Setup

```bash
# Test SSH
ssh -T git@github.com
# Expected: Hi username! You've successfully authenticated...

# Test GitHub CLI
gh auth status
# Expected: ✓ Logged in to github.com

# Test complete workflow
gh repo create test-$(date +%s) --public && gh repo delete --yes $(gh repo list --limit 1 --json name --jq '.[0].name')
# Expected: Creates and deletes repo without passwords
```

## 📖 Documentation

See [SKILL.md](./SKILL.md) for:
- Detailed setup instructions
- Troubleshooting guide
- Advanced configuration
- Security best practices
- Multiple accounts setup

## 🔒 Security

- SSH keys use ED25519 (most secure)
- Tokens can be scoped to minimum permissions
- Passphrase protection available
- Easy revocation if compromised

## 🌐 Platform Support

- ✅ macOS 10.15+
- ✅ Linux (Ubuntu, Debian, Fedora, Arch, etc.)
- ✅ Windows (WSL2, Git Bash)

## 🛠️ Tools Included

- `setup.sh` - Automated setup script
- `verify.sh` - Configuration verification
- Complete documentation

## 💡 Use Cases

Perfect for:
- OpenClaw automated workflows
- CI/CD pipelines
- Development teams
- Anyone tired of typing passwords

## 🤝 Contributing

Issues and pull requests welcome!

## 📄 License

MIT License - see [LICENSE](LICENSE)

## 🔗 Links

- [OpenClaw](https://github.com/openclaw/openclaw)
- [ClawHub](https://clawhub.ai)
- [GitHub SSH Docs](https://docs.github.com/en/authentication/connecting-to-github-with-ssh)

---

**Made with ❤️ for productivity enthusiasts**

### README.zh-CN.md

# GitHub 免密码配置

**再也不用为 Git 操作和 GitHub API 调用输入密码！**

[![许可证](https://img.shields.io/badge/许可证-MIT-green.svg)](LICENSE)
[![平台](https://img.shields.io/badge/平台-macOS%20|%20Linux%20|%20Windows-blue.svg)]()

[English](README.md) | 简体中文

## 🎯 这个工具做什么

使用以下方式配置 **完全免密码的 GitHub 认证**：
1. **SSH 密钥** - 零密码 Git 操作（push/pull/clone）
2. **个人访问令牌** - 零密码仓库管理

**一次配置，终身便利！**

## ⚡ 快速开始

```bash
curl -fsSL https://raw.githubusercontent.com/happydog-intj/github-passwordless-setup/master/setup.sh | bash
```

## ✨ 配置前后对比

| 操作 | 配置前 | 配置后 |
|------|--------|--------|
| `git push` | ❌ 需要密码 | ✅ 即时完成 |
| `git clone` | ❌ 需要密码 | ✅ 即时完成 |
| `gh repo create` | ❌ 需要重新认证 | ✅ 即时完成 |
| Token 过期 | ❌ 中断工作流 | ✅ 永不过期* |

*使用"永不过期"令牌设置时

## 📋 你将获得什么

### SSH 密钥认证
- ✅ 无需密码推送代码
- ✅ 即时拉取更新
- ✅ 无缝克隆仓库
- ✅ 支持所有 Git 操作

### 带 PAT 的 GitHub CLI (gh)
- ✅ 创建仓库：`gh repo create`
- ✅ 管理问题：`gh issue create/list`
- ✅ 处理 PR：`gh pr create/merge`
- ✅ 所有 GitHub 操作

## 🚀 手动配置（5分钟）

### 第一部分：SSH 密钥（3分钟）

```bash
# 1. 生成密钥（如果还没有的话）
ssh-keygen -t ed25519 -C "your-email@example.com"

# 2. 复制公钥
cat ~/.ssh/id_ed25519.pub | pbcopy  # macOS
cat ~/.ssh/id_ed25519.pub           # Linux（手动复制）

# 3. 添加到 GitHub
# 访问：https://github.com/settings/ssh/new
# 粘贴密钥并保存

# 4. 测试
ssh -T git@github.com
```

### 第二部分：GitHub CLI 令牌（2分钟）

```bash
# 1. 创建令牌
# 访问：https://github.com/settings/tokens/new
# 权限范围：✅ repo（选择全部）
# 点击"Generate token"并复制

# 2. 安装 GitHub CLI
brew install gh  # macOS
# Linux: https://github.com/cli/cli/blob/trunk/docs/install_linux.md

# 3. 配置令牌
gh auth login --with-token
# 粘贴你的令牌

# 4. 设置 SSH 协议
gh config set git_protocol ssh
```

## 🧪 验证配置

```bash
# 测试 SSH
ssh -T git@github.com
# 预期输出：Hi username! You've successfully authenticated...

# 测试 GitHub CLI
gh auth status
# 预期输出：✓ Logged in to github.com

# 测试完整工作流
gh repo create test-$(date +%s) --public && gh repo delete --yes $(gh repo list --limit 1 --json name --jq '.[0].name')
# 预期：无需密码即可创建和删除仓库
```

## 📖 文档

查看 [SKILL.md](./SKILL.md) 了解：
- 详细配置说明
- 故障排除指南
- 高级配置选项
- 安全最佳实践
- 多账号配置

## 🔒 安全性

- SSH 密钥使用 ED25519（最安全）
- 令牌可限制为最小权限
- 可使用密码短语保护
- 泄露后易于撤销

## 🌐 平台支持

- ✅ macOS 10.15+
- ✅ Linux（Ubuntu、Debian、Fedora、Arch 等）
- ✅ Windows（WSL2、Git Bash）

## 🛠️ 包含工具

- `setup.sh` - 自动化配置脚本
- `verify.sh` - 配置验证工具
- 完整文档

## 💡 使用场景

适合：
- OpenClaw 自动化工作流
- CI/CD 流水线
- 开发团队
- 厌倦输入密码的任何人

## 🤝 贡献

欢迎提交 Issues 和 Pull Requests！

## 📄 许可证

MIT License - 查看 [LICENSE](LICENSE)

## 🔗 相关链接

- [OpenClaw](https://github.com/openclaw/openclaw)
- [ClawHub](https://clawhub.ai)
- [GitHub SSH 文档](https://docs.github.com/zh/authentication/connecting-to-github-with-ssh)

---

**用 ❤️ 为追求效率的开发者打造**


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "happydog-intj",
  "slug": "github-passwordless-setup",
  "displayName": "GitHub Passwordless Setup",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771679306314,
    "commit": "https://github.com/openclaw/skills/commit/c9ab78b35a40d1c8999516709ad1a2682a541fc0"
  },
  "history": []
}
```

### setup.sh

```shell
#!/bin/bash
set -e

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}🔐 GitHub Passwordless Setup${NC}"
echo "============================"
echo ""

# Detect OS
OS="$(uname -s)"
case "${OS}" in
    Linux*)     MACHINE=Linux;;
    Darwin*)    MACHINE=Mac;;
    CYGWIN*|MINGW*|MSYS*)    MACHINE=Windows;;
    *)          MACHINE="UNKNOWN:${OS}"
esac

echo -e "${GREEN}Platform detected: $MACHINE${NC}"
echo ""

# Part 1: SSH Key Setup
echo -e "${YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${YELLOW}Part 1: SSH Key Configuration${NC}"
echo -e "${YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""

# Check for existing SSH key
SSH_KEY_PATH=""
if [ -f ~/.ssh/id_ed25519.pub ]; then
    echo -e "${GREEN}✅ SSH key already exists (ED25519)${NC}"
    SSH_KEY_PATH=~/.ssh/id_ed25519.pub
elif [ -f ~/.ssh/id_rsa.pub ]; then
    echo -e "${GREEN}✅ SSH key already exists (RSA)${NC}"
    SSH_KEY_PATH=~/.ssh/id_rsa.pub
else
    echo -e "${BLUE}📝 Generating new ED25519 SSH key...${NC}"
    
    # Get user email
    read -p "Enter your email for SSH key: " USER_EMAIL
    
    # Generate key
    ssh-keygen -t ed25519 -C "$USER_EMAIL" -f ~/.ssh/id_ed25519 -N ""
    
    SSH_KEY_PATH=~/.ssh/id_ed25519.pub
    echo -e "${GREEN}✅ SSH key generated${NC}"
fi

# Display and copy public key
echo ""
echo -e "${BLUE}🔑 Your public SSH key:${NC}"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
SSH_KEY=$(cat $SSH_KEY_PATH)
echo "$SSH_KEY"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Copy to clipboard
if command -v pbcopy &> /dev/null; then
    echo "$SSH_KEY" | pbcopy
    echo -e "${GREEN}✅ Key copied to clipboard (macOS)${NC}"
elif command -v xclip &> /dev/null; then
    echo "$SSH_KEY" | xclip -selection clipboard
    echo -e "${GREEN}✅ Key copied to clipboard (xclip)${NC}"
elif command -v xsel &> /dev/null; then
    echo "$SSH_KEY" | xsel --clipboard
    echo -e "${GREEN}✅ Key copied to clipboard (xsel)${NC}"
else
    echo -e "${YELLOW}📋 Please copy the key above manually${NC}"
fi

echo ""
echo -e "${YELLOW}📋 Next steps:${NC}"
echo "1. Visit: https://github.com/settings/ssh/new"
echo "2. Paste the key above"
echo "3. Click 'Add SSH key'"
echo ""
read -p "Press Enter after adding the key to GitHub..."

# Test SSH connection
echo ""
echo -e "${BLUE}🧪 Testing SSH connection to GitHub...${NC}"
if ssh -T git@github.com 2>&1 | grep -q "successfully authenticated"; then
    echo -e "${GREEN}✅ SSH authentication successful!${NC}"
else
    echo -e "${RED}❌ SSH authentication failed.${NC}"
    echo "Please verify:"
    echo "  1. Key was added correctly to GitHub"
    echo "  2. You're connected to the internet"
    echo "  3. GitHub is accessible from your network"
    exit 1
fi

# Part 2: GitHub CLI Setup
echo ""
echo -e "${YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${YELLOW}Part 2: GitHub CLI Configuration${NC}"
echo -e "${YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""

# Check for GitHub CLI
if ! command -v gh &> /dev/null; then
    echo -e "${YELLOW}📦 GitHub CLI not found${NC}"
    echo ""
    echo "Install instructions:"
    if [ "$MACHINE" = "Mac" ]; then
        echo "  brew install gh"
    elif [ "$MACHINE" = "Linux" ]; then
        echo "  Visit: https://github.com/cli/cli/blob/trunk/docs/install_linux.md"
    else
        echo "  Visit: https://cli.github.com/"
    fi
    echo ""
    read -p "Install GitHub CLI and press Enter to continue (or Ctrl+C to exit)..."
    
    # Re-check
    if ! command -v gh &> /dev/null; then
        echo -e "${RED}❌ GitHub CLI still not found${NC}"
        exit 1
    fi
fi

echo -e "${GREEN}✅ GitHub CLI found${NC}"
echo ""

# Configure GitHub CLI
echo -e "${BLUE}🎫 Configuring GitHub CLI with Personal Access Token...${NC}"
echo ""
echo "To create a token:"
echo "  1. Visit: https://github.com/settings/tokens/new"
echo "  2. Note: 'OpenClaw CLI Token' (or any description)"
echo "  3. Expiration: 'No expiration' (or 90 days)"
echo "  4. Scopes: ✅ repo (select all sub-scopes)"
echo "  5. Click 'Generate token' and copy it"
echo ""
echo "Token format: ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
echo ""

# Logout any existing sessions
gh auth logout -h github.com 2>/dev/null || true

echo "Please paste your GitHub Personal Access Token:"
gh auth login --with-token

# Set git protocol to SSH
gh config set git_protocol ssh
echo -e "${GREEN}✅ Git protocol set to SSH${NC}"

# Part 3: Verification
echo ""
echo -e "${YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${YELLOW}Part 3: Verification${NC}"
echo -e "${YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""

# Verify SSH
echo -e "${BLUE}🔍 Verifying SSH...${NC}"
if ssh -T git@github.com 2>&1 | grep -q "successfully authenticated"; then
    echo -e "${GREEN}✅ SSH: Working${NC}"
else
    echo -e "${RED}❌ SSH: Failed${NC}"
    exit 1
fi

# Verify GitHub CLI
echo -e "${BLUE}🔍 Verifying GitHub CLI...${NC}"
if gh auth status &> /dev/null; then
    USERNAME=$(gh api user --jq '.login' 2>/dev/null)
    echo -e "${GREEN}✅ GitHub CLI: Authenticated as $USERNAME${NC}"
else
    echo -e "${RED}❌ GitHub CLI: Authentication failed${NC}"
    exit 1
fi

# Test complete workflow
echo -e "${BLUE}🔍 Testing complete workflow...${NC}"
TEST_REPO="test-auth-verify-$(date +%s | tail -c 6)"
if gh repo create "$TEST_REPO" --public --description "Automated test" &> /dev/null; then
    echo -e "${GREEN}✅ Repository creation: Working${NC}"
    
    # Delete test repo
    if gh repo delete "$(gh api user --jq '.login')/$TEST_REPO" --yes &> /dev/null; then
        echo -e "${GREEN}✅ Repository deletion: Working${NC}"
    fi
else
    echo -e "${YELLOW}⚠️  Repository creation: Skipped (permissions?)${NC}"
fi

# Success!
echo ""
echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}🎉 Setup Complete!${NC}"
echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""
echo "You can now:"
echo "  • Push/pull without passwords:"
echo "    ${BLUE}git push${NC}, ${BLUE}git pull${NC}, ${BLUE}git clone${NC}"
echo ""
echo "  • Create repositories instantly:"
echo "    ${BLUE}gh repo create my-project --public${NC}"
echo ""
echo "  • Manage issues and PRs:"
echo "    ${BLUE}gh issue create${NC}, ${BLUE}gh pr list${NC}"
echo ""
echo "  • Convert existing repos to SSH:"
echo "    ${BLUE}git remote set-url origin git@github.com:user/repo.git${NC}"
echo ""
echo -e "${YELLOW}📚 See README.md and SKILL.md for more info${NC}"
echo ""
```

### verify.sh

```shell
#!/bin/bash

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${BLUE}🔍 GitHub Passwordless Configuration Verification${NC}"
echo "=================================================="
echo ""

ERRORS=0

# Check 1: SSH Key
echo -e "${YELLOW}1️⃣ Checking SSH Key...${NC}"
if [ -f ~/.ssh/id_ed25519.pub ] || [ -f ~/.ssh/id_rsa.pub ]; then
    echo -e "${GREEN}   ✅ SSH key exists${NC}"
    
    # Test connection
    if ssh -T git@github.com 2>&1 | grep -q "successfully authenticated"; then
        echo -e "${GREEN}   ✅ SSH connection to GitHub: Working${NC}"
    else
        echo -e "${RED}   ❌ SSH connection to GitHub: Failed${NC}"
        ERRORS=$((ERRORS + 1))
    fi
else
    echo -e "${RED}   ❌ No SSH key found${NC}"
    echo -e "${YELLOW}   Run: ssh-keygen -t ed25519 -C \"your-email@example.com\"${NC}"
    ERRORS=$((ERRORS + 1))
fi
echo ""

# Check 2: GitHub CLI
echo -e "${YELLOW}2️⃣ Checking GitHub CLI...${NC}"
if command -v gh &> /dev/null; then
    echo -e "${GREEN}   ✅ GitHub CLI installed${NC}"
    
    # Check authentication
    if gh auth status &> /dev/null; then
        USERNAME=$(gh api user --jq '.login' 2>/dev/null)
        echo -e "${GREEN}   ✅ Authenticated as: $USERNAME${NC}"
        
        # Check git protocol
        PROTOCOL=$(gh config get git_protocol 2>/dev/null || echo "https")
        if [ "$PROTOCOL" = "ssh" ]; then
            echo -e "${GREEN}   ✅ Git protocol: SSH${NC}"
        else
            echo -e "${YELLOW}   ⚠️  Git protocol: $PROTOCOL (recommended: ssh)${NC}"
            echo -e "${YELLOW}   Run: gh config set git_protocol ssh${NC}"
        fi
    else
        echo -e "${RED}   ❌ Not authenticated${NC}"
        echo -e "${YELLOW}   Run: gh auth login --with-token${NC}"
        ERRORS=$((ERRORS + 1))
    fi
else
    echo -e "${RED}   ❌ GitHub CLI not installed${NC}"
    echo -e "${YELLOW}   macOS: brew install gh${NC}"
    echo -e "${YELLOW}   Linux: https://github.com/cli/cli/blob/trunk/docs/install_linux.md${NC}"
    ERRORS=$((ERRORS + 1))
fi
echo ""

# Check 3: Test workflow
echo -e "${YELLOW}3️⃣ Testing complete workflow...${NC}"
if command -v gh &> /dev/null && gh auth status &> /dev/null; then
    TEST_REPO="test-verify-$(date +%s | tail -c 6)"
    
    if gh repo create "$TEST_REPO" --public --description "Test" &> /dev/null; then
        echo -e "${GREEN}   ✅ Create repository: Working${NC}"
        
        if gh repo delete "$(gh api user --jq '.login')/$TEST_REPO" --yes &> /dev/null; then
            echo -e "${GREEN}   ✅ Delete repository: Working${NC}"
        else
            echo -e "${YELLOW}   ⚠️  Delete repository: Failed${NC}"
        fi
    else
        echo -e "${RED}   ❌ Create repository: Failed${NC}"
        ERRORS=$((ERRORS + 1))
    fi
else
    echo -e "${YELLOW}   ⏭️  Skipped (prerequisites not met)${NC}"
fi
echo ""

# Summary
echo "=================================================="
if [ $ERRORS -eq 0 ]; then
    echo -e "${GREEN}🎉 All checks passed!${NC}"
    echo ""
    echo "Your GitHub passwordless setup is complete and working."
    echo ""
    echo "You can now:"
    echo "  • git push/pull without passwords"
    echo "  • gh repo create without re-authentication"
    echo "  • All GitHub operations seamlessly"
else
    echo -e "${RED}❌ $ERRORS error(s) found${NC}"
    echo ""
    echo "Please review the errors above and fix them."
    echo "See SKILL.md for detailed troubleshooting."
fi
echo "=================================================="
echo ""

exit $ERRORS
```

