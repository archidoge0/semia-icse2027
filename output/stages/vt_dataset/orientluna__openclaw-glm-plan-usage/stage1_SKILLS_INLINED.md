---
name: glm-plan-usage
displayName: GLM Plan Usage
version: 1.0.0
description: 查询 GLM 编码套餐使用统计，包括配额、模型使用和 MCP 工具使用情况 | Query GLM coding plan usage statistics, including quota, model usage, and MCP tool usage
author: OpenClaw Community
license: MIT
tags:
  - glm
  - usage
  - monitoring
  - statistics
  - zhipu
  - chinese
  - english
requirements:
  - curl
  - jq
---

# GLM Plan Usage Skill

查询 GLM 编码套餐使用统计的 OpenClaw 技能。
OpenClaw skill for querying GLM coding plan usage statistics.

## 功能特性 / Features

- **配额监控**: 查看 Token 使用量（5小时）和 MCP 使用量（1个月）
  **Quota Monitoring**: View token usage (5-hour) and MCP usage (1-month)
- **模型使用**: 显示 24 小时内的 Token 数和调用次数
  **Model Usage**: Display token count and call count within 24 hours
- **工具使用**: 跟踪 24 小时内的 MCP 工具使用情况
  **Tool Usage**: Track MCP tool usage within 24 hours
- **自动检测**: 自动从 OpenClaw 配置中检测 GLM 编码套餐提供商
  **Auto Detection**: Automatically detect GLM coding plan provider from OpenClaw configuration
- **双语支持**: 支持中文和英文输出
  **Bilingual Support**: Support Chinese and English output

## 依赖要求 / Requirements

- **curl** - HTTP 客户端（通常预装） | HTTP client (usually pre-installed)
- **jq** - JSON 处理器 | JSON processor

如需安装 `jq`：
To install `jq`:
```bash
sudo apt-get install jq  # Linux
brew install jq           # macOS
```

## 安装 / Installation

1. 将此仓库克隆到本地：
   Clone this repository to local:
```bash
git clone https://github.com/OrientLuna/openclaw-glm-plan-usage.git
cd openclaw-glm-plan-usage
```

2. 复制技能文件到 OpenClaw 技能目录：
   Copy skill files to OpenClaw skills directory:
```bash
cp -r . ~/.openclaw/skills/glm-plan-usage/
chmod +x ~/.openclaw/skills/glm-plan-usage/scripts/query-usage.sh
```

3. 确保已配置 GLM 编码套餐提供商（见下方配置说明）
   Ensure GLM coding plan provider is configured (see Configuration below)

## 使用方法 / Usage

### 直接运行脚本 / Run Script Directly

```bash
bash ~/.openclaw/skills/glm-plan-usage/scripts/query-usage.sh
```

### 通过 OpenClaw 技能调用 / Via OpenClaw Skill

```bash
openclaw /glm-plan-usage:usage-query
```

### 语言切换 / Language Switching

脚本会自动检测语言环境。您也可以通过环境变量强制指定语言：
The script automatically detects language environment. You can also force language via environment variable:

```bash
# 中文输出 / Chinese output
OPENCLAW_LANGUAGE=zh bash ~/.openclaw/skills/glm-plan-usage/scripts/query-usage.sh

# 英文输出 / English output
OPENCLAW_LANGUAGE=en bash ~/.openclaw/skills/glm-plan-usage/scripts/query-usage.sh
```

### 示例输出 / Sample Output

```
📊 GLM 编码套餐使用统计 / GLM Coding Plan Usage Statistics

提供商 / Provider: zhipu
统计时间 / Statistics Time: 2026-02-13 20:30:15

配额限制 / Quota Limits
---
  Token 使用 (5小时) / Token Usage (5-hour): 45.2%
  MCP 使用 (1个月) / MCP Usage (1-month):   12.3%  (15000/120000 秒 / sec) [LEVEL_4]

模型使用 (24小时) / Model Usage (24 hours)
---
  总 Token 数 / Total Tokens:  12,500,000
  总调用次数 / Total Calls:  1,234

工具使用 (24小时) / Tool Usage (24 hours)
---
  bash: 156 次 / times
  file-read: 89 次 / times
  web-search: 34 次 / times
```

## 配置说明 / Configuration

技能会自动读取 `~/.openclaw/openclaw.json` 中的提供商配置。
The skill automatically reads provider configuration from `~/.openclaw/openclaw.json`.

### 示例配置 / Sample Configuration

```json
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "zhipu/glm-4-flash"
      }
    }
  },
  "models": {
    "providers": {
      "zhipu": {
        "baseUrl": "https://open.bigmodel.cn/api/coding/paas/v4",
        "apiKey": "your-api-key-here"
      }
    }
  }
}
```

**重要**: `baseUrl` 必须包含 `api/coding/paas/v4` 或 `open.bigmodel.cn`，技能才能识别其为 GLM 编码套餐提供商。
**Important**: `baseUrl` must contain `api/coding/paas/v4` or `open.bigmodel.cn` for the skill to recognize it as a GLM coding plan provider.

### 提供商检测逻辑 / Provider Detection Logic

技能会检查以下条件来识别 GLM 编码套餐提供商：
The skill checks the following conditions to identify GLM coding plan providers:

1. `baseUrl` 包含 `api/coding/paas/v4` 或 `open.bigmodel.cn`
   `baseUrl` contains `api/coding/paas/v4` or `open.bigmodel.cn`
2. 提供商名称包含 `coding`、`glm-coding`、`zhipu` 或 `bigmodel`
   Provider name contains `coding`, `glm-coding`, `zhipu`, or `bigmodel`

## API 端点 / API Endpoints

技能查询三个监控端点：
The skill queries three monitoring endpoints:

| 端点 | Endpoint | 用途 | Purpose |
|------|----------|------|---------|
| `/api/monitor/usage/quota/limit` | 配额百分比（5小时 Token，1个月 MCP） | Quota percentage (5-hour token, 1-month MCP) |
| `/api/monitor/usage/model-usage` | 24小时模型使用统计 | 24-hour model usage statistics |
| `/api/monitor/usage/tool-usage` | 24小时 MCP 工具使用 | 24-hour MCP tool usage |

详见 [API 文档](references/api-endpoints.md)。
See [API Documentation](references/api-endpoints.md) for details.

## 错误处理 / Error Handling

脚本为常见问题提供友好的错误提示：
The script provides friendly error messages for common issues:

- 缺少依赖工具（curl、jq） | Missing dependencies (curl, jq)
- 缺少或无效的 OpenClaw 配置 | Missing or invalid OpenClaw configuration
- 提供商未配置为 GLM 编码套餐 | Provider not configured as GLM coding plan
- API 认证失败 | API authentication failed
- 网络超时 | Network timeout

## 故障排除 / Troubleshooting

### "缺少依赖工具，请安装: jq" / "Missing dependency, please install: jq"

使用包管理器安装 jq：
Install jq using package manager:
```bash
sudo apt-get install jq  # Linux
brew install jq           # macOS
```

### "未找到配置 GLM 编码套餐的提供商" / "No GLM coding plan provider configured"

确保提供商的 `baseUrl` 包含 `api/coding/paas/v4`。更新配置：
Ensure the provider's `baseUrl` contains `api/coding/paas/v4`. Update configuration:

```json
{
  "models": {
    "providers": {
      "your-provider": {
        "baseUrl": "https://open.bigmodel.cn/api/coding/paas/v4",
        "apiKey": "your-key"
      }
    }
  }
}
```

### "认证失败，请检查 API 密钥配置" / "Authentication failed, please check API key"

验证 API 密钥是否正确：
Verify API key is correct:
```bash
jq -r '.models.providers.zhipu.apiKey' ~/.openclaw/openclaw.json
```

## 贡献指南 / Contributing

欢迎贡献！请遵循以下步骤：
Contributions welcome! Please follow these steps:

1. Fork 本仓库 | Fork this repository
2. 创建特性分支 (`git checkout -b feature/amazing-feature`) | Create feature branch
3. 提交更改 (`git commit -m 'Add some amazing feature'`) | Commit changes
4. 推送到分支 (`git push origin feature/amazing-feature`) | Push to branch
5. 开启 Pull Request | Open Pull Request

## 许可证 / License

MIT License - 详见 [LICENSE](LICENSE) 文件。
MIT License - See [LICENSE](LICENSE) file for details.

## 致谢 / Acknowledgments

- 原始实现: [zai-coding-plugins](https://github.com/zai-org/zai-coding-plugins) | Original implementation
- 参考实现: [opencode-glm-quota](https://github.com/guyinwonder168/opencode-glm-quota) | Reference implementation
- OpenClaw 集成: 本技能 | OpenClaw integration: This skill

## 相关资源 / Resources

- [OpenClaw 文档](https://openclaw.dev) | [OpenClaw Documentation](https://openclaw.dev)
- [GLM 编码套餐](https://open.bigmodel.cn) | [GLM Coding Plan](https://open.bigmodel.cn)
- [API 文档](references/api-endpoints.md) | [API Documentation](references/api-endpoints.md)
- [安装指南](docs/INSTALLATION.md) | [Installation Guide](docs/INSTALLATION.md)

## [Additional Markdown]

### README.md

# OpenClaw GLM Plan Usage Skill

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![OpenClaw](https://img.shields.io/badge/OpenClaw-Skill-green.svg)](https://openclaw.dev)
[![Version](https://img.shields.io/badge/version-1.0.0-brightgreen.svg)](SKILL.md)

Query GLM Coding Plan usage statistics directly from OpenClaw. Monitors token quotas, model usage, and MCP tool usage with clean, formatted output.

[简体中文](#简体中文) | English

---

## Features

- **Quota Monitoring**: View token usage (5-hour) and MCP usage (1-month) with progress indicators
- **Model Usage**: Display 24-hour token and call statistics
- **Tool Usage**: Track MCP tool usage over 24 hours
- **Auto-detection**: Automatically detects GLM Coding Plan providers from OpenClaw configuration
- **Zero Dependencies**: Pure Bash implementation using curl and jq
- **Chinese Output**: Optimized for Zhipu platform with Chinese language output

## Preview

```
📊 GLM 编码套餐使用统计

提供商: zhipu
统计时间: 2026-02-13 20:30:15

配额限制
---
  Token 使用 (5小时): 45.2%
  MCP 使用 (1个月):   12.3%  (15000/120000 秒) [LEVEL_4]

模型使用 (24小时)
---
  总 Token 数:  12,500,000
  总调用次数:  1,234

工具使用 (24小时)
---
  bash: 156 次
  file-read: 89 次
  web-search: 34 次
```

## Quick Start

### Prerequisites

Install required dependencies:

```bash
# Linux
sudo apt-get install jq curl

# macOS
brew install jq curl
```

### Installation

1. Clone this repository:
```bash
git clone https://github.com/USERNAME/openclaw-glm-plan-usage.git
cd openclaw-glm-plan-usage
```

2. Copy to OpenClaw skills directory:
```bash
cp -r . ~/.openclaw/skills/glm-plan-usage/
chmod +x ~/.openclaw/skills/glm-plan-usage/scripts/query-usage.sh
```

3. Configure your GLM Coding Plan provider in `~/.openclaw/openclaw.json`:

```json
{
  "models": {
    "providers": {
      "zhipu": {
        "baseUrl": "https://open.bigmodel.cn/api/coding/paas/v4",
        "apiKey": "your-api-key-here"
      }
    }
  }
}
```

### Usage

Run the script directly:
```bash
bash ~/.openclaw/skills/glm-plan-usage/scripts/query-usage.sh
```

Or invoke via OpenClaw:
```bash
openclaw /glm-plan-usage:usage-query
```

## Configuration

The skill automatically reads your provider configuration from `~/.openclaw/openclaw.json`.

### Provider Detection

The skill recognizes GLM Coding Plan providers when:
- The `baseUrl` contains `api/coding/paas/v4` or `open.bigmodel.cn`
- The provider name includes `coding`, `glm-coding`, `zhipu`, or `bigmodel`

### Example Configuration

```json
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "zhipu/glm-4-flash"
      }
    }
  },
  "models": {
    "providers": {
      "zhipu": {
        "baseUrl": "https://open.bigmodel.cn/api/coding/paas/v4",
        "apiKey": "your-api-key-here"
      }
    }
  }
}
```

## Output Explanation

| Section | Description | Time Window |
|---------|-------------|-------------|
| 配额限制 (Quota Limits) | Token usage percentage and MCP usage time | 5-hour / 1-month |
| 模型使用 (Model Usage) | Total tokens consumed and API call count | 24-hour |
| 工具使用 (Tool Usage) | MCP tool usage breakdown | 24-hour |

## Troubleshooting

### "缺少依赖工具，请安装: jq"

Install jq using your package manager:
```bash
sudo apt-get install jq  # Linux
brew install jq           # macOS
```

### "未找到配置 GLM 编码套餐的提供商"

Ensure your provider's `baseUrl` contains `api/coding/paas/v4`:

```json
{
  "models": {
    "providers": {
      "your-provider": {
        "baseUrl": "https://open.bigmodel.cn/api/coding/paas/v4"
      }
    }
  }
}
```

### "认证失败，请检查 API 密钥配置"

Verify your API key in OpenClaw config:
```bash
jq -r '.models.providers.zhipu.apiKey' ~/.openclaw/openclaw.json
```

## Development

### Project Structure

```
openclaw-glm-plan-usage/
├── SKILL.md                 # Skill metadata
├── README.md                # This file
├── LICENSE                  # MIT License
├── .gitignore              # Git exclusions
├── scripts/
│   └── query-usage.sh       # Main script
├── references/
│   └── api-endpoints.md     # API documentation
└── docs/
    └── INSTALLATION.md      # Installation guide
```

### Testing

Test the script manually:
```bash
# Direct execution
bash scripts/query-usage.sh

# Check exit code
echo $?
```

## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

MIT License - See [LICENSE](LICENSE) for details.

## Credits

- Original implementation: [zai-coding-plugins](https://github.com/zai-org/zai-coding-plugins)
- Reference implementation: [opencode-glm-quota](https://github.com/guyinwonder168/opencode-glm-quota)
- OpenClaw integration: This skill

## Support

For issues or questions:
1. Check the [API documentation](references/api-endpoints.md)
2. Review the [Installation Guide](docs/INSTALLATION.md)
3. Verify your OpenClaw configuration

---

# 简体中文

用于查询 GLM 编码套餐使用统计的 OpenClaw 技能。监控 Token 配额、模型使用和 MCP 工具使用，提供清晰的格式化输出。

## 功能特性

- **配额监控**: 查看 Token 使用量（5小时）和 MCP 使用量（1个月），带进度指示器
- **模型使用**: 显示 24 小时内的 Token 数和调用统计
- **工具使用**: 跟踪 24 小时内的 MCP 工具使用情况
- **自动检测**: 自动从 OpenClaw 配置中检测 GLM 编码套餐提供商
- **零依赖**: 纯 Bash 实现，仅使用 curl 和 jq
- **中文输出**: 为智谱平台优化，提供中文输出

## 快速开始

### 前置要求

安装所需依赖：

```bash
# Linux
sudo apt-get install jq curl

# macOS
brew install jq curl
```

### 安装

1. 克隆本仓库：
```bash
git clone https://github.com/USERNAME/openclaw-glm-plan-usage.git
cd openclaw-glm-plan-usage
```

2. 复制到 OpenClaw 技能目录：
```bash
cp -r . ~/.openclaw/skills/glm-plan-usage/
chmod +x ~/.openclaw/skills/glm-plan-usage/scripts/query-usage.sh
```

3. 在 `~/.openclaw/openclaw.json` 中配置 GLM 编码套餐提供商：

```json
{
  "models": {
    "providers": {
      "zhipu": {
        "baseUrl": "https://open.bigmodel.cn/api/coding/paas/v4",
        "apiKey": "your-api-key-here"
      }
    }
  }
}
```

### 使用方法

直接运行脚本：
```bash
bash ~/.openclaw/skills/glm-plan-usage/scripts/query-usage.sh
```

或通过 OpenClaw 调用：
```bash
openclaw /glm-plan-usage:usage-query
```

## 配置说明

技能会自动读取 `~/.openclaw/openclaw.json` 中的提供商配置。

### 提供商检测

当满足以下条件时，技能会识别 GLM 编码套餐提供商：
- `baseUrl` 包含 `api/coding/paas/v4` 或 `open.bigmodel.cn`
- 提供商名称包含 `coding`、`glm-coding`、`zhipu` 或 `bigmodel`

## 故障排除

### "缺少依赖工具，请安装: jq"

```bash
sudo apt-get install jq  # Linux
brew install jq           # macOS
```

### "未找到配置 GLM 编码套餐的提供商"

确保提供商的 `baseUrl` 包含 `api/coding/paas/v4`。

### "认证失败，请检查 API 密钥配置"

验证 OpenClaw 配置中的 API 密钥：
```bash
jq -r '.models.providers.zhipu.apiKey' ~/.openclaw/openclaw.json
```

## 贡献

欢迎贡献！请：

1. Fork 本仓库
2. 创建特性分支
3. 提交更改
4. 发起 Pull Request

## 许可证

MIT License - 详见 [LICENSE](LICENSE)。

## 致谢

- 原始实现: [zai-coding-plugins](https://github.com/zai-org/zai-coding-plugins)
- 参考实现: [opencode-glm-quota](https://github.com/guyinwonder168/opencode-glm-quota)

### docs/INSTALLATION.md

# GLM Plan Usage Skill - Installation Guide

[简体中文](#简体中文) | English

---

# English

## Prerequisites

Before installing this skill, ensure you have:

1. **OpenClaw** installed and configured
2. **jq** - JSON processor for command-line
3. **curl** - HTTP client (usually pre-installed)
4. **GLM Coding Plan** subscription with valid API key

### Installing Dependencies

#### Linux (Debian/Ubuntu)
```bash
sudo apt-get update
sudo apt-get install -y jq curl
```

#### Linux (CentOS/RHEL/Fedora)
```bash
sudo dnf install -y jq curl
# or for older systems:
sudo yum install -y jq curl
```

#### macOS
```bash
brew install jq curl
```

#### Verify Installation
```bash
jq --version
curl --version
```

## Installation Methods

### Method 1: Clone from GitHub (Recommended)

1. Clone the repository:
```bash
git clone https://github.com/USERNAME/openclaw-glm-plan-usage.git
cd openclaw-glm-plan-usage
```

2. Copy to OpenClaw skills directory:
```bash
cp -r . ~/.openclaw/skills/glm-plan-usage/
```

3. Make the script executable:
```bash
chmod +x ~/.openclaw/skills/glm-plan-usage/scripts/query-usage.sh
```

### Method 2: Manual Download

1. Download the repository as ZIP from GitHub
2. Extract the archive:
```bash
unzip openclaw-glm-plan-usage.zip
cd openclaw-glm-plan-usage
```

3. Copy to OpenClaw skills directory:
```bash
cp -r . ~/.openclaw/skills/glm-plan-usage/
chmod +x ~/.openclaw/skills/glm-plan-usage/scripts/query-usage.sh
```

### Method 3: Direct File Creation

Create the directory structure manually:
```bash
mkdir -p ~/.openclaw/skills/glm-plan-usage/{scripts,references,docs}
```

Then download individual files from GitHub and place them in the corresponding directories.

## Configuration

### Step 1: Obtain GLM Coding Plan API Key

1. Visit [GLM Coding Plan](https://open.bigmodel.cn)
2. Sign up or log in
3. Navigate to API Keys section
4. Generate or copy your API key

### Step 2: Configure OpenClaw

Edit your OpenClaw configuration file:
```bash
nano ~/.openclaw/openclaw.json
```

Add or update the provider configuration:

```json
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "zhipu/glm-4-flash"
      }
    }
  },
  "models": {
    "providers": {
      "zhipu": {
        "baseUrl": "https://open.bigmodel.cn/api/coding/paas/v4",
        "apiKey": "your-api-key-here"
      }
    }
  }
}
```

**Important Configuration Notes**:
- The `baseUrl` **must** contain `api/coding/paas/v4` or `open.bigmodel.cn`
- Replace `your-api-key-here` with your actual API key
- The provider name (`zhipu` in example) can be any name you prefer

### Alternative Configuration (Multiple Providers)

If you have multiple providers configured, the skill will automatically detect the GLM Coding Plan provider:

```json
{
  "models": {
    "providers": {
      "anthropic": {
        "baseUrl": "https://api.anthropic.com/v1",
        "apiKey": "anthropic-key"
      },
      "glm-coding": {
        "baseUrl": "https://open.bigmodel.cn/api/coding/paas/v4",
        "apiKey": "glm-coding-key"
      }
    }
  }
}
```

The skill will detect `glm-coding` as the GLM Coding Plan provider based on its `baseUrl`.

## Verification

### Test the Script

Run the script directly to verify installation:
```bash
bash ~/.openclaw/skills/glm-plan-usage/scripts/query-usage.sh
```

Expected output:
```
📊 GLM 编码套餐使用统计

提供商: zhipu
统计时间: 2026-02-13 20:30:15

配额限制
---
  Token 使用 (5小时): XX.X%
  MCP 使用 (1个月):   XX.X%  (XXXXX/XXXXXX 秒) [LEVEL_X]

模型使用 (24小时)
---
  总 Token 数:  X,XXX,XXX
  总调用次数:  XXX

工具使用 (24小时)
---
  tool-name: XX 次
```

### Test via OpenClaw

If OpenClaw supports skill invocation, test it:
```bash
openclaw /glm-plan-usage:usage-query
```

### Verify Exit Code

The script returns:
- `0` - Success
- `1` - Error (missing dependencies, config issues, API errors)

```bash
bash ~/.openclaw/skills/glm-plan-usage/scripts/query-usage.sh
echo $?  # Should print 0 on success
```

## Troubleshooting

### Issue: "缺少依赖工具，请安装: jq"

**Solution**: Install jq using your package manager (see Prerequisites above)

### Issue: "未找到 OpenClaw 配置文件"

**Solution**: Ensure OpenClaw is installed and has created `~/.openclaw/openclaw.json`

```bash
# Check if config exists
ls -la ~/.openclaw/openclaw.json

# If not, create basic config
mkdir -p ~/.openclaw
echo '{"models":{"providers":{}}}' > ~/.openclaw/openclaw.json
```

### Issue: "未找到配置 GLM 编码套餐的提供商"

**Solution**: Verify your provider configuration includes the correct `baseUrl`:

```bash
# Check current providers
jq '.models.providers' ~/.openclaw/openclaw.json
```

Ensure the `baseUrl` contains `api/coding/paas/v4`.

### Issue: "认证失败，请检查 API 密钥配置"

**Solution**: Verify your API key is valid and correctly configured:

```bash
# Test API key manually
curl -H "Authorization: your-api-key" \
     "https://open.bigmodel.cn/api/coding/paas/v4/api/monitor/usage/quota/limit"
```

### Issue: "API 请求超时"

**Solution**: Check network connectivity and API availability:

```bash
# Test connectivity
ping open.bigmodel.cn
curl -I https://open.bigmodel.cn
```

## Uninstallation

To remove the skill:
```bash
rm -rf ~/.openclaw/skills/glm-plan-usage
```

To remove only the configuration (keeping other providers):
```bash
# Edit config and remove the GLM Coding Plan provider
nano ~/.openclaw/openclaw.json
```

## Upgrading

To upgrade to the latest version:

```bash
# Backup current version
mv ~/.openclaw/skills/glm-plan-usage ~/.openclaw/skills/glm-plan-usage.bak

# Clone latest version
git clone https://github.com/USERNAME/openclaw-glm-plan-usage.git /tmp/glm-plan-usage
cp -r /tmp/glm-plan-usage/. ~/.openclaw/skills/glm-plan-usage/
chmod +x ~/.openclaw/skills/glm-plan-usage/scripts/query-usage.sh

# Remove backup
rm -rf ~/.openclaw/skills/glm-plan-usage.bak
```

## Next Steps

After successful installation:

1. Review the [main README](../README.md) for usage examples
2. Check the [API documentation](../references/api-endpoints.md) for endpoint details
3. Consider setting up a cron job to periodically check usage:
```bash
# Check usage every hour
crontab -e
# Add: 0 * * * * bash ~/.openclaw/skills/glm-plan-usage/scripts/query-usage.sh >> ~/.glm-usage.log
```

---

# 简体中文

## 前置要求

安装此技能前，请确保您拥有：

1. 已安装并配置 **OpenClaw**
2. **jq** - 命令行 JSON 处理器
3. **curl** - HTTP 客户端（通常预装）
4. **GLM 编码套餐**订阅和有效的 API 密钥

### 安装依赖

#### Linux (Debian/Ubuntu)
```bash
sudo apt-get update
sudo apt-get install -y jq curl
```

#### Linux (CentOS/RHEL/Fedora)
```bash
sudo dnf install -y jq curl
# 或旧系统:
sudo yum install -y jq curl
```

#### macOS
```bash
brew install jq curl
```

#### 验证安装
```bash
jq --version
curl --version
```

## 安装方法

### 方法 1: 从 GitHub 克隆（推荐）

1. 克隆仓库：
```bash
git clone https://github.com/USERNAME/openclaw-glm-plan-usage.git
cd openclaw-glm-plan-usage
```

2. 复制到 OpenClaw 技能目录：
```bash
cp -r . ~/.openclaw/skills/glm-plan-usage/
```

3. 设置脚本可执行权限：
```bash
chmod +x ~/.openclaw/skills/glm-plan-usage/scripts/query-usage.sh
```

### 方法 2: 手动下载

1. 从 GitHub 下载 ZIP 压缩包
2. 解压缩：
```bash
unzip openclaw-glm-plan-usage.zip
cd openclaw-glm-plan-usage
```

3. 复制到 OpenClaw 技能目录：
```bash
cp -r . ~/.openclaw/skills/glm-plan-usage/
chmod +x ~/.openclaw/skills/glm-plan-usage/scripts/query-usage.sh
```

### 方法 3: 直接创建文件

手动创建目录结构：
```bash
mkdir -p ~/.openclaw/skills/glm-plan-usage/{scripts,references,docs}
```

然后从 GitHub 下载单个文件并放置到相应目录。

## 配置

### 步骤 1: 获取 GLM 编码套餐 API 密钥

1. 访问 [GLM 编码套餐](https://open.bigmodel.cn)
2. 注册或登录
3. 导航到 API 密钥部分
4. 生成或复制您的 API 密钥

### 步骤 2: 配置 OpenClaw

编辑 OpenClaw 配置文件：
```bash
nano ~/.openclaw/openclaw.json
```

添加或更新提供商配置：

```json
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "zhipu/glm-4-flash"
      }
    }
  },
  "models": {
    "providers": {
      "zhipu": {
        "baseUrl": "https://open.bigmodel.cn/api/coding/paas/v4",
        "apiKey": "your-api-key-here"
      }
    }
  }
}
```

**重要配置说明**：
- `baseUrl` **必须**包含 `api/coding/paas/v4` 或 `open.bigmodel.cn`
- 将 `your-api-key-here` 替换为您的实际 API 密钥
- 提供商名称（示例中的 `zhipu`）可以是您喜欢的任何名称

### 备选配置（多个提供商）

如果您配置了多个提供商，技能会自动检测 GLM 编码套餐提供商：

```json
{
  "models": {
    "providers": {
      "anthropic": {
        "baseUrl": "https://api.anthropic.com/v1",
        "apiKey": "anthropic-key"
      },
      "glm-coding": {
        "baseUrl": "https://open.bigmodel.cn/api/coding/paas/v4",
        "apiKey": "glm-coding-key"
      }
    }
  }
}
```

技能会根据 `baseUrl` 检测到 `glm-coding` 为 GLM 编码套餐提供商。

## 验证安装

### 测试脚本

直接运行脚本以验证安装：
```bash
bash ~/.openclaw/skills/glm-plan-usage/scripts/query-usage.sh
```

预期输出应包含配额、模型使用和工具使用统计信息。

### 验证退出码

脚本返回：
- `0` - 成功
- `1` - 错误（缺少依赖、配置问题、API 错误）

```bash
bash ~/.openclaw/skills/glm-plan-usage/scripts/query-usage.sh
echo $?  # 成功时应输出 0
```

## 故障排除

### 问题: "缺少依赖工具，请安装: jq"

**解决方案**: 使用包管理器安装 jq（见上方前置要求）

### 问题: "未找到配置 GLM 编码套餐的提供商"

**解决方案**: 验证提供商配置包含正确的 `baseUrl`：

```bash
# 检查当前提供商
jq '.models.providers' ~/.openclaw/openclaw.json
```

确保 `baseUrl` 包含 `api/coding/paas/v4`。

### 问题: "认证失败，请检查 API 密钥配置"

**解决方案**: 验证 API 密钥有效且配置正确：

```bash
# 手动测试 API 密钥
curl -H "Authorization: your-api-key" \
     "https://open.bigmodel.cn/api/coding/paas/v4/api/monitor/usage/quota/limit"
```

## 卸载

要移除技能：
```bash
rm -rf ~/.openclaw/skills/glm-plan-usage
```

## 升级

升级到最新版本：

```bash
# 备份当前版本
mv ~/.openclaw/skills/glm-plan-usage ~/.openclaw/skills/glm-plan-usage.bak

# 克隆最新版本
git clone https://github.com/USERNAME/openclaw-glm-plan-usage.git /tmp/glm-plan-usage
cp -r /tmp/glm-plan-usage/. ~/.openclaw/skills/glm-plan-usage/
chmod +x ~/.openclaw/skills/glm-plan-usage/scripts/query-usage.sh

# 删除备份
rm -rf ~/.openclaw/skills/glm-plan-usage.bak
```

## 后续步骤

成功安装后：

1. 查看 [主 README](../README.md) 了解使用示例
2. 查看 [API 文档](../references/api-endpoints.md) 了解端点详情
3. 考虑设置定期检查使用情况的 cron 任务：
```bash
# 每小时检查使用情况
crontab -e
# 添加: 0 * * * * bash ~/.openclaw/skills/glm-plan-usage/scripts/query-usage.sh >> ~/.glm-usage.log
```

### references/api-endpoints.md

# GLM Coding Plan API Endpoints Reference

This document provides detailed information about the GLM Coding Plan monitoring endpoints used by the glm-plan-usage skill.

## Base URL

```
https://open.bigmodel.cn/api/coding/paas/v4
```

**Important**: This skill only works with providers configured to use the GLM Coding Plan dedicated endpoint. The `baseUrl` in your OpenClaw configuration must contain `api/coding/paas/v4` or `open.bigmodel.cn`.

## Authentication

All endpoints require authentication using a direct API token (no "Bearer" prefix).

### Headers

```http
Authorization: {your-api-key}
Accept-Language: en-US,en;q=0.9
Content-Type: application/json
```

### Example using curl

```bash
curl -sS \
  -H "Authorization: your-api-key-here" \
  -H "Accept-Language: en-US,en" \
  -H "Content-Type: application/json" \
  "https://open.bigmodel.cn/api/coding/paas/v4/api/monitor/usage/quota/limit"
```

## Endpoints

### 1. Quota Limits

Get current quota usage percentages for token and MCP usage.

**Endpoint**: `GET /api/monitor/usage/quota/limit`

**Full URL**: `https://open.bigmodel.cn/api/coding/paas/v4/api/monitor/usage/quota/limit`

**Response**:
```json
{
  "success": true,
  "data": {
    "tokenUsage5Hour": 45.2,
    "mcpUsage1Month": 12.3
  }
}
```

**Fields**:
- `tokenUsage5Hour` (number): Token usage percentage over 5-hour window (0-100)
- `mcpUsage1Month` (number): MCP usage percentage over 1-month window (0-100)

### 2. Model Usage

Get 24-hour model usage statistics including total tokens and call counts.

**Endpoint**: `GET /api/monitor/usage/model-usage`

**Full URL**: `https://open.bigmodel.cn/api/coding/paas/v4/api/monitor/usage/model-usage`

**Response**:
```json
{
  "success": true,
  "data": {
    "totalTokens": 12500000,
    "totalCalls": 1234,
    "models": [
      {
        "modelName": "glm-4-flash",
        "tokens": 8000000,
        "calls": 800
      },
      {
        "modelName": "glm-4-plus",
        "tokens": 4500000,
        "calls": 434
      }
    ]
  }
}
```

**Fields**:
- `totalTokens` (number): Total tokens used in 24-hour period
- `totalCalls` (number): Total API calls in 24-hour period
- `models` (array): Breakdown by model (optional)
  - `modelName` (string): Model identifier
  - `tokens` (number): Tokens used by this model
  - `calls` (number): Calls made to this model

### 3. Tool Usage

Get 24-hour MCP (Model Context Protocol) tool usage statistics.

**Endpoint**: `GET /api/monitor/usage/tool-usage`

**Full URL**: `https://open.bigmodel.cn/api/coding/paas/v4/api/monitor/usage/tool-usage`

**Response**:
```json
{
  "success": true,
  "data": {
    "tools": [
      {
        "toolName": "bash",
        "usageCount": 156
      },
      {
        "toolName": "file-read",
        "usageCount": 89
      },
      {
        "toolName": "web-search",
        "usageCount": 34
      }
    ],
    "totalToolCalls": 279
  }
}
```

**Fields**:
- `tools` (array): MCP tool usage breakdown
  - `toolName` (string): Name of the MCP tool
  - `usageCount` (number): Number of times this tool was called
- `totalToolCalls` (number): Total tool calls in 24-hour period

## Error Responses

### 401 Unauthorized

Invalid or missing API key.

```json
{
  "code": 401,
  "message": "Unauthorized"
}
```

### 403 Forbidden

API key does not have access to GLM Coding Plan features.

```json
{
  "code": 403,
  "message": "Forbidden"
}
```

### Rate Limiting

Too many requests.

```json
{
  "code": 429,
  "message": "Too many requests"
}
```

## Request Examples

### Using bash and curl

```bash
#!/bin/bash

API_KEY="your-api-key-here"
API_BASE="https://open.bigmodel.cn/api/coding/paas/v4"

# Query quota limits
curl -sS \
  -H "Authorization: $API_KEY" \
  -H "Accept-Language: en-US,en" \
  -H "Content-Type: application/json" \
  "$API_BASE/api/monitor/usage/quota/limit" | jq '.'

# Query model usage
curl -sS \
  -H "Authorization: $API_KEY" \
  -H "Accept-Language: en-US,en" \
  -H "Content-Type: application/json" \
  "$API_BASE/api/monitor/usage/model-usage" | jq '.'

# Query tool usage
curl -sS \
  -H "Authorization: $API_KEY" \
  -H "Accept-Language: en-US,en" \
  -H "Content-Type: application/json" \
  "$API_BASE/api/monitor/usage/tool-usage" | jq '.'
```

### Using Python

```python
import requests

API_KEY = "your-api-key-here"
API_BASE = "https://open.bigmodel.cn/api/coding/paas/v4"

headers = {
    "Authorization": API_KEY,
    "Accept-Language": "en-US,en",
    "Content-Type": "application/json"
}

# Query quota limits
response = requests.get(
    f"{API_BASE}/api/monitor/usage/quota/limit",
    headers=headers
)
print(response.json())

# Query model usage
response = requests.get(
    f"{API_BASE}/api/monitor/usage/model-usage",
    headers=headers
)
print(response.json())

# Query tool usage
response = requests.get(
    f"{API_BASE}/api/monitor/usage/tool-usage",
    headers=headers
)
print(response.json())
```

### Using Node.js

```javascript
const API_KEY = 'your-api-key-here';
const API_BASE = 'https://open.bigmodel.cn/api/coding/paas/v4';

const headers = {
  'Authorization': API_KEY,
  'Accept-Language': 'en-US,en',
  'Content-Type': 'application/json'
};

async function queryUsage() {
  const response = await fetch(`${API_BASE}/api/monitor/usage/quota/limit`, {
    method: 'GET',
    headers
  });
  const data = await response.json();
  console.log(data);
}

queryUsage();
```

## Rate Limits

The monitoring endpoints have the following rate limits:

- **Quota Limits**: 60 requests per minute
- **Model Usage**: 60 requests per minute
- **Tool Usage**: 60 requests per minute

Exceeding rate limits will result in HTTP 429 responses.

## Data Retention

Usage data is retained for:

- **Token usage**: 5-hour rolling window
- **MCP usage**: 1-month rolling window
- **Model usage**: 24-hour rolling window
- **Tool usage**: 24-hour rolling window

## Platform Detection

The skill determines the output language based on the detected platform:

| Platform | baseUrl Pattern | Output Language |
|----------|-----------------|-----------------|
| ZAI | Contains `api.z.ai` | English |
| ZHIPU/GLM | Contains `open.bigmodel.cn` or `api/coding/paas/v4` | Chinese |

## Related Resources

- [OpenClaw Documentation](https://openclaw.dev)
- [GLM Coding Plan](https://open.bigmodel.cn)
- [zai-coding-plugins](https://github.com/zai-org/zai-coding-plugins)
- [opencode-glm-quota](https://github.com/guyinwonder168/opencode-glm-quota)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "orientluna",
  "slug": "openclaw-glm-plan-usage",
  "displayName": "glm-plan-usage",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770969744164,
    "commit": "https://github.com/openclaw/skills/commit/8b15c993e4acc401999514b48547b7b0725bb3c8"
  },
  "history": []
}
```

### scripts/query-usage.sh

```shell
#!/bin/bash
#############################################################################
# GLM 编码套餐使用统计查询脚本
# 从 GLM 编码套餐监控端点查询使用统计信息
#
# GLM Coding Plan Usage Statistics Query Script
# Query usage statistics from GLM coding plan monitoring endpoints
#############################################################################

set -uo pipefail

# 颜色定义 / Color definitions
readonly RED='\033[0;31m'
readonly GREEN='\033[0;32m'
readonly YELLOW='\033[1;33m'
readonly CYAN='\033[0;36m'
readonly NC='\033[0m' # No Color
readonly BOLD='\033[1m'

# 配置路径 / Configuration paths
readonly OPENCLAW_CONFIG="${HOME}/.openclaw/openclaw.json"
readonly API_BASE="https://open.bigmodel.cn"

# 全局变量 / Global variables
PROVIDER=""
API_KEY=""
LANG_CODE=""

#############################################################################
# 国际化函数 / Internationalization functions
#############################################################################

# 语言检测 / Language detection
get_language() {
    if [[ -n "${OPENCLAW_LANGUAGE:-}" ]]; then
        echo "$OPENCLAW_LANGUAGE"
    elif [[ "${LANG:-}" == zh* ]]; then
        echo "zh"
    else
        echo "en"
    fi
}

LANG_CODE=$(get_language)

# 翻译字典 / Translation dictionary
get_text() {
    local key="$1"
    local lang="${LANG_CODE:-zh}"

    case "$key:$lang" in
        "error_curl:zh") echo "缺少依赖工具，请安装: curl" ;;
        "error_curl:en") echo "Missing dependency, please install: curl" ;;
        "error_jq:zh") echo "缺少依赖工具，请安装: jq" ;;
        "error_jq:en") echo "Missing dependency, please install: jq" ;;
        "error_config:zh") echo "未找到 OpenClaw 配置文件 ~/.openclaw/openclaw.json" ;;
        "error_config:en") echo "OpenClaw config file not found: ~/.openclaw/openclaw.json" ;;
        "error_no_provider:zh") echo "未找到配置的提供商" ;;
        "error_no_provider:en") echo "No configured provider found" ;;
        "error_no_apikey:zh") echo "未找到提供商的 API 密钥" ;;
        "error_no_apikey:en") echo "API key not found for provider" ;;
        "error_not_coding:zh") echo "未找到配置 GLM 编码套餐的提供商" ;;
        "error_not_coding:en") echo "No GLM coding plan provider configured" ;;
        "error_timeout:zh") echo "API 请求超时" ;;
        "error_timeout:en") echo "API request timeout" ;;
        "error_auth:zh") echo "认证失败，请检查 API 密钥配置" ;;
        "error_auth:en") echo "Authentication failed, please check API key" ;;
        "warn_quota:zh") echo "无法获取配额限制" ;;
        "warn_quota:en") echo "Unable to get quota limits" ;;
        "warn_model:zh") echo "无法获取模型使用统计" ;;
        "warn_model:en") echo "Unable to get model usage statistics" ;;
        "warn_tool:zh") echo "无法获取工具使用统计" ;;
        "warn_tool:en") echo "Unable to get tool usage statistics" ;;
        "header_title:zh") echo "📊 GLM 编码套餐使用统计" ;;
        "header_title:en") echo "📊 GLM Coding Plan Usage Statistics" ;;
        "label_provider:zh") echo "提供商" ;;
        "label_provider:en") echo "Provider" ;;
        "label_time:zh") echo "统计时间" ;;
        "label_time:en") echo "Statistics Time" ;;
        "section_quota:zh") echo "配额限制" ;;
        "section_quota:en") echo "Quota Limits" ;;
        "section_model:zh") echo "模型使用 (24小时)" ;;
        "section_model:en") echo "Model Usage (24 hours)" ;;
        "section_tool:zh") echo "工具使用 (24小时)" ;;
        "section_tool:en") echo "Tool Usage (24 hours)" ;;
        "token_5h:zh") echo "Token 使用 (5小时)" ;;
        "token_5h:en") echo "Token Usage (5-hour)" ;;
        "mcp_1m:zh") echo "MCP 使用 (1个月)" ;;
        "mcp_1m:en") echo "MCP Usage (1-month)" ;;
        "total_tokens:zh") echo "总 Token 数" ;;
        "total_tokens:en") echo "Total Tokens" ;;
        "total_calls:zh") echo "总调用次数" ;;
        "total_calls:en") echo "Total Calls" ;;
        "no_data:zh") echo "暂无数据" ;;
        "no_data:en") echo "No data available" ;;
        "times_unit:zh") echo "次" ;;
        "times_unit:en") echo "times" ;;
        "sec_unit:zh") echo "秒" ;;
        "sec_unit:en") echo "sec" ;;
        "ensure_url:zh") echo "请确保 provider 的 baseUrl 包含 'api/coding/paas/v4'" ;;
        "ensure_url:en") echo "Please ensure provider's baseUrl contains 'api/coding/paas/v4'" ;;
        "sample_config:zh") echo "示例配置:" ;;
        "sample_config:en") echo "Sample configuration:" ;;
        "error_prefix:zh") echo "错误:" ;;
        "error_prefix:en") echo "Error:" ;;
        *) echo "$key" ;;
    esac
}

#############################################################################
# 辅助函数 / Helper functions
#############################################################################

print_error() {
    local key="$1"
    echo -e "${RED}❌ $(get_text 'error_prefix')${NC} $(get_text "$key")" >&2
}

print_success() {
    echo -e "${GREEN}✓${NC} $*"
}

print_warning() {
    local key="$1"
    echo -e "${YELLOW}⚠${NC} $(get_text "$key")"
}

print_info() {
    echo -e "${CYAN}ℹ${NC} $*"
}

# 检查依赖工具 / Check dependencies
check_dependencies() {
    if ! command -v curl &> /dev/null; then
        print_error "error_curl"
        exit 1
    fi

    if ! command -v jq &> /dev/null; then
        print_error "error_jq"
        exit 1
    fi
}

# 查找 GLM 编码套餐提供商 / Find GLM coding plan provider
find_coding_plan_provider() {
    local config="$1"

    # 检查配置文件是否存在 / Check if config file exists
    if [[ ! -f "$config" ]]; then
        print_error "error_config"
        exit 1
    fi

    # 获取所有提供商名称 / Get all provider names
    local providers
    providers=$(jq -r '.models.providers // {} | keys[]' "$config" 2>/dev/null || true)

    if [[ -z "$providers" ]]; then
        print_error "error_no_provider"
        exit 1
    fi

    # 查找第一个使用编码端点的提供商 / Find first provider using coding endpoint
    for provider in $providers; do
        local base_url
        base_url=$(jq -r ".models.providers.\"$provider\".baseUrl // empty" "$config" 2>/dev/null)

        if [[ "$base_url" == *"api/coding/paas/v4"* ]]; then
            local api_key
            api_key=$(jq -r ".models.providers.\"$provider\".apiKey // empty" "$config" 2>/dev/null)

            if [[ -z "$api_key" ]]; then
                print_error "error_no_apikey"
                exit 1
            fi

            PROVIDER="$provider"
            API_KEY="$api_key"
            return 0
        fi
    done

    # 未找到编码套餐提供商 / No coding plan provider found
    print_error "error_not_coding"
    echo ""
    echo "$(get_text 'ensure_url')"
    echo "$(get_text 'sample_config')"
    echo '  "models": {'
    echo '    "providers": {'
    echo '      "glm-coding": {'
    echo '        "baseUrl": "https://open.bigmodel.cn/api/coding/paas/v4",'
    echo '        "apiKey": "your-api-key"'
    echo '      }'
    echo '    }'
    echo '  }'
    exit 1
}

# 查询 API 端点 / Query API endpoint
query_api() {
    local endpoint="$1"
    local url="${API_BASE}${endpoint}"

    local response
    response=$(curl -sS \
        --connect-timeout 10 \
        --max-time 30 \
        -H "Authorization: $API_KEY" \
        -H "Content-Type: application/json" \
        "$url" 2>&1)

    local curl_exit=$?
    if [[ $curl_exit -ne 0 ]]; then
        print_error "error_timeout"
        exit 1
    fi

    # 检查 HTTP 错误 / Check HTTP errors
    local http_code
    http_code=$(echo "$response" | jq -r 'select(.code? // .error? // .status? != null) | .code // .error // .status // "200"' 2>/dev/null)

    if [[ "$http_code" =~ ^(401|403)$ ]]; then
        print_error "error_auth"
        exit 1
    fi

    echo "$response"
}

# 绘制进度条 / Draw progress bar
draw_progress_bar() {
    local percentage="$1"
    local width=30
    local filled=$(( width * percentage / 100 ))
    local empty=$(( width - filled ))

    echo -n "["
    printf '%0.s#' $(seq 1 $filled 2>/dev/null || echo "")
    printf '%0.s-' $(seq 1 $empty 2>/dev/null || echo "")
    echo -n "] "
    printf "%5.1f%%" "$percentage"
}

#############################################################################
# 输出格式化函数 / Output formatting functions
#############################################################################

# 打印头部框 / Print header box
print_header() {
    local title="$1"
    local title_len=${#title}
    local box_width=64

    echo ""
    echo "╔$(printf '═%.0s' $(seq 1 $box_width 2>/dev/null || echo "") 2>/dev/null || echo "══════════════════════════════════════════════════════════════")╗"
    # 居中标题 / Center title
    local padding=$(( (box_width - title_len - 2) / 2 ))
    printf "║%$((padding + 1))s%s%$((box_width - padding - title_len - 2))s║\n" "" "$title" ""
    echo "╠$(printf '═%.0s' $(seq 1 $box_width 2>/dev/null || echo "") 2>/dev/null || echo "══════════════════════════════════════════════════════════════")╣"
}

# 打印底部 / Print footer
print_footer() {
    local box_width=64
    echo "╚$(printf '═%.0s' $(seq 1 $box_width 2>/dev/null || echo "") 2>/dev/null || echo "══════════════════════════════════════════════════════════════")╝"
    echo ""
}

# 打印信息行 / Print info row
print_info_row() {
    local key="$1"
    local value="$2"
    local box_width=64
    local key_width=12

    printf "║  ${BOLD}%-${key_width}s${NC} %s%$((box_width - key_width - ${#value} - 6))s║\n" "$key" "$value" ""
}

# 打印分节标题 / Print section header
print_section_header() {
    local text="$1"
    local box_width=64

    echo "╠$(printf '═%.0s' $(seq 1 $box_width 2>/dev/null || echo "") 2>/dev/null || echo "══════════════════════════════════════════════════════════════")╣"
    printf "║  ${BOLD}%s${NC}%$((box_width - ${#text} - 4))s║\n" "$text" ""
    echo "╟$(printf '─%.0s' $(seq 1 $box_width 2>/dev/null || echo "") 2>/dev/null || echo "──────────────────────────────────────────────────────────────────────────────────")╢"
}

# 打印进度条行 / Print progress bar row
print_progress_row() {
    local label="$1"
    local percentage="$2"
    local box_width=64

    printf "║  %-26s  " "$label"
    draw_progress_bar "$percentage"
    printf "%13s║\n" ""
}

# 打印统计行 / Print stat row
print_stat_row() {
    local label="$1"
    local value="$2"
    local box_width=64

    printf "║  %-26s  %s%$((box_width - ${#label} - ${#value} - 8))s║\n" "$label" "$value" ""
}

#############################################################################
# 主查询函数 / Main query functions
#############################################################################

query_quota_limits() {
    local response
    response=$(query_api "/api/monitor/usage/quota/limit")

    local success
    success=$(echo "$response" | jq -r '.success // false' 2>/dev/null)

    if [[ "$success" != "true" ]]; then
        print_warning "warn_quota"
        return 1
    fi

    echo "$response"
}

query_model_usage() {
    local response
    response=$(query_api "/api/monitor/usage/model-usage")

    local success
    success=$(echo "$response" | jq -r '.success // false' 2>/dev/null)

    if [[ "$success" != "true" ]]; then
        print_warning "warn_model"
        return 1
    fi

    echo "$response"
}

query_tool_usage() {
    local response
    response=$(query_api "/api/monitor/usage/tool-usage")

    local success
    success=$(echo "$response" | jq -r '.success // false' 2>/dev/null)

    if [[ "$success" != "true" ]]; then
        print_warning "warn_tool"
        return 1
    fi

    echo "$response"
}

#############################################################################
# 显示结果 / Display results
#############################################################################

display_results() {
    local quota_response="$1"
    local model_response="$2"
    local tool_response="$3"

    # 计算时间周期 / Calculate time period
    local end_time
    local start_time
    end_time=$(date '+%Y-%m-%d %H:%M:%S')
    start_time=$(date -d '5 hours ago' '+%Y-%m-%d %H:%M:%S' 2>/dev/null || date -v-5H '+%Y-%m-%d %H:%M:%S' 2>/dev/null || echo "$end_time")

    # 打印头部 / Print header
    echo ""
    echo -e "${BOLD}$(get_text 'header_title')${NC}"
    echo ""
    echo "$(get_text 'label_provider'): $PROVIDER"
    echo "$(get_text 'label_time'): $end_time"
    echo ""

    # 配额限制部分 / Quota limits section
    if [[ -n "$quota_response" ]]; then
        echo -e "${BOLD}$(get_text 'section_quota')${NC}"
        echo "---"

        local token_5h
        local mcp_1m
        local mcp_current
        local mcp_total
        local mcp_level

        token_5h=$(echo "$quota_response" | jq -r '.data.limits[]? | select(.type == "TOKENS_LIMIT") | .percentage // 0' 2>/dev/null || echo "0")
        mcp_1m=$(echo "$quota_response" | jq -r '.data.limits[]? | select(.type == "TIME_LIMIT") | .percentage // 0' 2>/dev/null || echo "0")
        mcp_current=$(echo "$quota_response" | jq -r '.data.limits[]? | select(.type == "TIME_LIMIT") | .currentValue // 0' 2>/dev/null || echo "0")
        mcp_total=$(echo "$quota_response" | jq -r '.data.limits[]? | select(.type == "TIME_LIMIT") | .usage // 0' 2>/dev/null || echo "0")
        mcp_level=$(echo "$quota_response" | jq -r '.data.level // "unknown"' 2>/dev/null || echo "unknown")

        echo "  $(get_text 'token_5h'): ${token_5h}%"
        echo "  $(get_text 'mcp_1m'):   ${mcp_1m}%  (${mcp_current}/${mcp_total} $(get_text 'times_unit')) [${mcp_level}]"
        echo ""
    fi

    # 模型使用部分 / Model usage section
    if [[ -n "$model_response" ]]; then
        echo -e "${BOLD}$(get_text 'section_model')${NC}"
        echo "---"

        local total_tokens
        local total_calls

        total_tokens=$(echo "$model_response" | jq -r '.data.totalTokens // 0' 2>/dev/null || echo "0")
        total_calls=$(echo "$model_response" | jq -r '.data.totalCalls // 0' 2>/dev/null || echo "0")

        # 格式化数字 / Format numbers
        formatted_tokens=$(echo "$total_tokens" | sed ':a;s/\B[0-9]\{3\}\>/,&/;ta')
        formatted_calls=$(echo "$total_calls" | sed ':a;s/\B[0-9]\{3\}\>/,&/;ta')

        echo "  $(get_text 'total_tokens'):  $formatted_tokens"
        echo "  $(get_text 'total_calls'):  $formatted_calls"
        echo ""
    fi

    # 工具使用部分 - 简化显示 / Tool usage section - simplified display
    if [[ -n "$tool_response" ]]; then
        echo -e "${BOLD}$(get_text 'section_tool')${NC}"
        echo "---"

        local tools
        tools=$(echo "$tool_response" | jq -r '.data.tools[]? // empty' 2>/dev/null)

        if [[ -n "$tools" ]]; then
            echo "$tools" | jq -r '"  \(.toolName // .name // "unknown"): \(.usageCount // 0) $(get_text 'times_unit')"' 2>/dev/null
        else
            echo "  $(get_text 'no_data')"
        fi
        echo ""
    fi
}

#############################################################################
# 主入口 / Main entry
#############################################################################

main() {
    # 检查依赖 / Check dependencies
    check_dependencies

    # 查找编码套餐提供商 / Find coding plan provider
    find_coding_plan_provider "$OPENCLAW_CONFIG"

    # 查询所有端点 / Query all endpoints
    local quota_response=""
    local model_response=""
    local tool_response=""

    quota_response=$(query_quota_limits)
    model_response=$(query_model_usage)
    tool_response=$(query_tool_usage)

    # 显示结果 / Display results
    display_results "$quota_response" "$model_response" "$tool_response"
}

# 运行主函数 / Run main function
main "$@"
```

