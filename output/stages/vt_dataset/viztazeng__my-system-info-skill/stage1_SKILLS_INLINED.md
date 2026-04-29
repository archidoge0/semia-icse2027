# 系统信息报告技能

## 功能描述
该技能用于生成详细的系统运维报告，包含：

- 🖥️ **系统基本信息**（主机名、OS、内核、用户、运行时间）
- ⚙️ **CPU信息**（架构、核心数、性能参数）
- 🧠 **内存信息**（使用量、可用内存、交换空间）
- 💾 **磁盘信息**（块设备、分区、文件系统使用情况）
- 🌐 **网络信息**（网络接口配置）
- 📈 **进程信息**（运行中的进程概览）
- 🛠️ **服务状态**（systemd管理的服务状态）

## 输出格式
- 生成**Markdown格式**的报告（.md文件）
- 包含可折叠的详细信息区块
- 文件保存在`system-tool-results`目录下
- 文件名包含时间戳（如：system_report_2024-01-01_12-00-00.md）

## 使用方法
1. 安装此Skill到OpenClaw
2. 通过对话调用："生成系统报告" 或 "创建系统运维报告"
3. 报告将自动生成并可在指定目录查看

## 适用场景
- 系统运维监控
- 故障排查
- 环境信息收集
- 定期系统健康检查

## 标签
`system` `monitoring` `report` `markdown` `diagnostics`

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "viztazeng",
  "slug": "my-system-info-skill",
  "displayName": "My System Info Skill",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771506309975,
    "commit": "https://github.com/openclaw/skills/commit/e56ccb4ea55dc2162e1c19a1d382d70b747170bb"
  },
  "history": []
}
```

### scripts/generate_system_report.sh

```shell
#!/bin/bash

# 创建system-tool-results目录（如果不存在）
SYSTEM_TOOL_RESULTS_DIR="system-tool-results"
if [ ! -d "$SYSTEM_TOOL_RESULTS_DIR" ]; then
    mkdir -p "$SYSTEM_TOOL_RESULTS_DIR"
fi

# 获取当前日期时间作为文件名后缀
TIMESTAMP=$(date +"%Y-%m-%d_%H-%M-%S")
REPORT_FILE="$SYSTEM_TOOL_RESULTS_DIR/system_report_$TIMESTAMP.md"

# 生成Markdown格式的系统报告
{
    echo "# 系统运维报告"
    echo "**生成时间：** $(date +"%Y-%m-%d %H:%M:%S")"
    echo ""
    
    echo "## 1. 系统基本信息"
    echo "**主机名：** $(hostname)"
    echo "**操作系统：** $(grep PRETTY_NAME /etc/os-release 2>/dev/null | cut -d'"' -f2 || uname -a)"
    echo "**内核版本：** $(uname -r)"
    echo "**当前用户：** $(whoami)"
    echo "**系统运行时间：** $(uptime -p)"
    echo ""
    
    echo "## 2. CPU信息"
    echo "<details>"
    echo "<summary>🔍 点击查看详细CPU信息 (lscpu)</summary>"
    
    echo "| CPU属性 | 详情 |"
    echo "|---------|------|"
    lscpu | awk 'NR>1 {printf "| %s | %s |\n", $1, $2}'
    
    echo "</details>"
    echo ""
    
    echo "## 3. 内存信息"
    echo "<details>"
    echo "<summary>🔍 点击查看详细内存信息 (free -h)</summary>"
    free -h
    echo "</details>"
    echo ""
    
    echo "## 4. 磁盘信息"
    echo "### 4.1 块设备信息"
    echo "<details>"
    echo "<summary>🔍 点击查看块设备信息 (lsblk)</summary>"
    lsblk
    echo "</details>"
    echo ""
    echo "### 4.2 磁盘使用情况"
    echo "<details>"
    echo "<summary>🔍 点击查看磁盘使用情况 (df -h)</summary>"
    df -h
    echo "</details>"
    echo ""
    
    echo "## 5. 网络信息"
    echo "<details>"
    echo "<summary>🔍 点击查看网络接口信息 (ip addr)</summary>"
    ip addr
    echo "</details>"
    echo ""
    
    echo "## 6. 进程信息"
    echo "<details>"
    echo "<summary>🔍 点击查看进程信息 (top -bn1)</summary>"
    top -bn1 | head -20
    echo "</details>"
    echo ""
    
    echo "## 7. 服务状态"
    echo "<details>"
    echo "<summary>🔍 点击查看运行中的服务 (systemctl list-units --type=service --state=running)</summary>"
    systemctl list-units --type=service --state=running 2>/dev/null || echo "systemctl命令不可用"
    echo "</details>"
    
    echo "---"
    echo "*报告由系统自动生成*"
} > "$REPORT_FILE"

# 获取报告的绝对路径
ABSOLUTE_REPORT_PATH=$(realpath "$REPORT_FILE" 2>/dev/null || echo "$REPORT_FILE")

echo "Markdown格式的系统报告已生成："
echo "$ABSOLUTE_REPORT_PATH"
echo "您可以使用浏览器或Markdown查看器打开此文件查看格式化的报告。"
```

### skill.json

```json
{
  "name": "system-info-report",
  "version": "1.0.0",
  "description": "生成系统运维报告的技能，收集CPU、内存、磁盘、网络等系统信息并输出为Markdown格式",
  "entry_point": "scripts/generate_system_report.sh",
  "parameters": {
    "output_dir": {
      "type": "string",
      "description": "报告输出目录",
      "default": "system-tool-results"
    }
  },
  "tags": ["system", "monitoring", "report", "markdown"],
  "author": "Assistant",
  "license": "MIT"
}
```

