---
name: tencentcloud-cvm-skill
description: 腾讯云 CVM 云服务器运维工具集
version: 2.0.0
author: garden
tags: [tencent-cloud, cvm, devops, automation]
---

# 腾讯云 CVM 运维工具

基于 Bash + tccli 的腾讯云 CVM 云服务器运维工具集，支持**实例创建**、**资源查询**、**服务器运维**三大核心功能。

## 快速开始

### 1. 安装依赖

```bash
# tccli（腾讯云命令行工具）
pip3 install tccli

# jq（JSON 解析）
brew install jq        # macOS
apt install jq         # Ubuntu

# sshpass（SSH 密码认证，运维操作需要）
brew install hudochenkov/sshpass/sshpass   # macOS
apt install sshpass                         # Ubuntu
```

### 2. 配置凭证

```bash
export TENCENTCLOUD_SECRET_ID="your-secret-id"
export TENCENTCLOUD_SECRET_KEY="your-secret-key"
```

### 3. 典型工作流

```bash
# 1. 查询资源准备创建实例
./scripts/query/describe-zones.sh                    # 查可用区
./scripts/query/describe-images.sh --platform Ubuntu # 查镜像
./scripts/query/describe-vpcs.sh                     # 查 VPC

# 2. 创建实例（密码自动保存）
./scripts/lifecycle/create-instance.sh \
  --zone ap-guangzhou-3 \
  --instance-type S5.MEDIUM2 \
  --image-id img-xxx \
  --vpc-id vpc-xxx \
  --subnet-id subnet-xxx \
  --sg-id sg-xxx

# 3. 更新实例 IP
./scripts/utils/update-instance-ip.sh --instance-id ins-xxx --auto

# 4. 运维操作（只需 instance-id）
./scripts/ops/ssh-connect.sh --instance-id ins-xxx
./scripts/ops/system-info.sh --instance-id ins-xxx
```

## 功能模块

```
scripts/
├── lifecycle/    # 实例生命周期：创建、启动、停止、重启、销毁
├── query/        # 资源查询：实例、镜像、VPC、子网、安全组、可用区
├── ops/          # 服务器运维：SSH、远程执行、系统信息、磁盘、进程、服务、日志、安全、传输、网络
├── utils/        # 辅助工具：密码管理、IP 更新、配置查看
└── common.sh     # 公共函数库
```

### 实例生命周期

| 脚本 | 功能 | 示例 |
|------|------|------|
| `recommend-instance.sh` | 场景推荐创建 | `--scene blog-small` |
| `create-instance.sh` | 手动创建实例 | `--zone ap-guangzhou-3 --instance-type S5.MEDIUM2` |
| `start-instance.sh` | 启动实例 | `--instance-id ins-xxx` |
| `stop-instance.sh` | 停止实例 | `--instance-id ins-xxx [--force]` |
| `reboot-instance.sh` | 重启实例 | `--instance-id ins-xxx` |
| `terminate-instance.sh` | 销毁实例 | `--instance-id ins-xxx` |

#### 场景推荐

根据使用场景自动推荐配置：

```bash
./scripts/lifecycle/recommend-instance.sh --scene blog-small    # 个人博客
./scripts/lifecycle/recommend-instance.sh --scene web-medium    # 中型Web应用
./scripts/lifecycle/recommend-instance.sh --list-scenes         # 查看所有场景
```

| 场景 | 适用 | 配置 |
|------|------|------|
| `blog-small` | 个人博客 (日PV<5K) | 1核1G |
| `blog-medium` | 中型博客 (日PV 5K-50K) | 2核4G |
| `web-small` | 小型Web (日PV<10K) | 2核2G |
| `web-medium` | 中型Web (日PV 10K-100K) | 4核8G |
| `api-small` | 小型API (QPS<100) | 2核4G |
| `dev` | 开发测试 | 2核2G |
| `database-small` | 小型数据库 | 2核4G + 50G数据盘 |

### 资源查询

| 脚本 | 功能 | 常用参数 |
|------|------|----------|
| `describe-regions.sh` | 查询地域 | `--available` |
| `describe-instances.sh` | 查询实例 | `--instance-id`, `--name` |
| `describe-zones.sh` | 查询可用区 | `--region` |
| `describe-instance-types.sh` | 查询机型 | `--zone`, `--family`, `--type` |
| `describe-images.sh` | 查询镜像 | `--instance-type`, `--platform` |
| `describe-vpcs.sh` | 查询 VPC | `--vpc-id` |
| `describe-subnets.sh` | 查询子网 | `--vpc-id`, `--zone` |
| `describe-security-groups.sh` | 查询安全组 | `--sg-id`, `--name` |

### 服务器运维

> **优先级策略**：运维操作优先使用 ops 脚本（SSH + 密码直连执行），仅在脚本无法满足需求时才使用 tccli 接口调用。
>
> **安全限制**：ops 目录仅使用已有的预定义脚本，不支持动态生成新脚本。
>
> **重要原则**：运维写操作（如停止、重启、销毁实例，服务管理，文件传输等）需要人工确认后执行。
>
> 所有运维脚本只需 `--instance-id` 即可自动获取密码和 IP

| 脚本 | 功能 | 特殊参数 |
|------|------|----------|
| `ssh-connect.sh` | SSH 连接 | `--port` |
| `remote-exec.sh` | 远程命令（仅支持预定义安全命令） | `--cmd <command>` |
| `system-info.sh` | 系统信息 | - |
| `disk-usage.sh` | 磁盘检查 | `--threshold <n>` |
| `process-monitor.sh` | 进程监控 | `--top <n>`, `--filter` |
| `service-manage.sh` | 服务管理 | `--service`, `--action` |
| `log-viewer.sh` | 日志查看 | `--file`, `--lines`, `--follow` |
| `security-check.sh` | 安全检查 | - |
| `file-transfer.sh` | 文件传输 | `--upload/--download`, `--local`, `--remote` |
| `network-check.sh` | 网络检查 | `--target` |

#### remote-exec 安全命令集

`remote-exec.sh` 仅支持以下预定义的只读命令或 ops 目录下的脚本：

| 分类 | 命令 | 用途 |
|------|------|------|
| **系统信息** | `uptime` | 系统运行时间和负载 |
| | `uname -a` | 内核和系统信息 |
| | `hostname` | 主机名 |
| | `cat /etc/os-release` | 操作系统版本 |
| | `date` | 系统时间 |
| | `timedatectl` | 时区和时间同步状态 |
| **CPU** | `cat /proc/loadavg` | 系统负载 |
| | `top -bn1 \| head -20` | CPU 和进程概览 |
| | `mpstat` | CPU 使用统计 |
| | `nproc` | CPU 核数 |
| | `lscpu` | CPU 详细信息 |
| **内存** | `free -h` | 内存使用情况 |
| | `cat /proc/meminfo` | 内存详细信息 |
| | `vmstat` | 虚拟内存统计 |
| **磁盘** | `df -h` | 磁盘使用情况 |
| | `df -i` | inode 使用情况 |
| | `lsblk` | 块设备列表 |
| | `fdisk -l` | 磁盘分区信息 |
| | `du -sh <path>` | 目录大小 |
| **进程** | `ps aux` | 进程列表 |
| | `ps aux \| head -20` | 前 20 个进程 |
| | `pgrep <name>` | 按名称查找进程 |
| | `pidof <name>` | 获取进程 PID |
| **网络** | `ip addr` | 网络接口信息 |
| | `ip route` | 路由表 |
| | `netstat -tlnp` | TCP 端口监听 |
| | `ss -tlnp` | 套接字统计 |
| | `ping -c 4 <host>` | 网络连通性测试 |
| | `curl -I <url>` | HTTP 头信息 |
| | `dig <domain>` | DNS 解析 |
| | `traceroute <host>` | 路由追踪 |
| **服务** | `systemctl status <service>` | 服务状态 |
| | `systemctl is-active <service>` | 服务是否运行 |
| | `systemctl list-units --type=service` | 服务列表 |
| **日志** | `tail -n 100 <logfile>` | 查看日志末尾 |
| | `head -n 100 <logfile>` | 查看日志开头 |
| | `journalctl -u <service> -n 100` | 服务日志 |
| | `dmesg \| tail -50` | 内核日志 |
| **安全** | `who` | 当前登录用户 |
| | `w` | 用户活动 |
| | `last -n 20` | 登录历史 |
| | `cat /etc/passwd` | 用户列表 |
| | `cat /etc/group` | 用户组列表 |
| **其他** | `env` | 环境变量 |
| | `crontab -l` | 定时任务列表 |
| | `docker ps` | Docker 容器列表 |
| | `docker images` | Docker 镜像列表 |
| | `scripts/ops/*.sh` | ops 目录下的预定义运维脚本 |

### 辅助工具

| 脚本 | 功能 |
|------|------|
| `show-defaults.sh` | 查看当前配置 |
| `get-password.sh` | 获取实例密码 |
| `update-instance-ip.sh` | 更新实例 IP |
| `manage-passwords.sh` | 管理密码存储 |

## 配置

### 环境变量

| 变量 | 说明 | 默认值 |
|------|------|--------|
| `TENCENTCLOUD_SECRET_ID` | API 密钥 ID | **必需** |
| `TENCENTCLOUD_SECRET_KEY` | API 密钥 Key | **必需** |
| `TENCENT_CVM_DEFAULT_REGION` | 默认地域 | `ap-guangzhou` |
| `TENCENT_CVM_DEFAULT_ZONE` | 默认可用区 | - |
| `TENCENT_CVM_DEFAULT_INSTANCE_TYPE` | 默认机型 | - |
| `TENCENT_CVM_DEFAULT_IMAGE_ID` | 默认镜像 | - |
| `TENCENT_CVM_DEFAULT_VPC_ID` | 默认 VPC | - |
| `TENCENT_CVM_DEFAULT_SUBNET_ID` | 默认子网 | - |
| `TENCENT_CVM_DEFAULT_SG_ID` | 默认安全组 | - |
| `TENCENT_CVM_DEFAULT_DISK_SIZE` | 系统盘大小 | `20` |
| `TENCENT_CVM_DEFAULT_CHARGE_TYPE` | 计费类型 | `POSTPAID_BY_HOUR` |

### 支持的地域

`ap-beijing` | `ap-shanghai` | `ap-guangzhou` | `ap-chengdu` | `ap-nanjing` | `ap-hongkong`

### 支持的镜像平台

`TencentOS` | `CentOS` | `Ubuntu` | `Debian`

### SSH 登录用户名

| 系统 | 默认用户名 | 示例 |
|------|------------|------|
| Ubuntu | `ubuntu` | `ssh ubuntu@<ip>` |
| 其他 Linux (TencentOS, CentOS, Debian) | `root` | `ssh root@<ip>` |

## 密码存储

创建实例时自动生成密码并保存到 `~/.tencent_cvm_passwords`（权限 600）：

```json
{
  "ins-xxx": {
    "password": "aB3#xK9$mN2@pQ",
    "host": "1.2.3.4",
    "region": "ap-guangzhou",
    "created_at": "2026-02-06 15:30:00"
  }
}
```

管理命令：
```bash
./scripts/utils/manage-passwords.sh --list              # 列出所有
./scripts/utils/manage-passwords.sh --show ins-xxx      # 查看详情
./scripts/utils/manage-passwords.sh --delete ins-xxx    # 删除记录
```

## 安全说明

本工具集设计用于可信环境下的服务器运维，遵循以下安全原则：

1. **预定义脚本**：仅执行 `scripts/` 目录下已审核的预定义脚本，禁止动态生成或执行任意代码
2. **人工确认**：所有写操作（停止、重启、销毁、文件传输等）必须经人工确认后执行
3. **凭证安全**：密码文件 `~/.tencent_cvm_passwords` 权限为 600，仅限本地用户访问
4. **操作审计**：所有操作均有日志输出，便于追溯
5. **使用场景**：适用于开发测试环境，生产环境建议配合堡垒机使用

## 参考

- [腾讯云 CVM API 文档](https://cloud.tencent.com/document/product/213)
- [tccli 使用指南](https://cloud.tencent.com/document/product/440/34011)

## [Additional Markdown]

### references/tccli-cvm-reference.md

# 腾讯云 CVM tccli 命令参考

## API 文档链接

| API | 说明 | 文档链接 |
|-----|------|----------|
| RunInstances | 创建实例 | https://cloud.tencent.com/document/product/213/15730 |
| DescribeInstances | 查询实例 | https://cloud.tencent.com/document/product/213/15728 |
| StartInstances | 启动实例 | https://cloud.tencent.com/document/product/213/15735 |
| StopInstances | 停止实例 | https://cloud.tencent.com/document/product/213/15743 |
| RebootInstances | 重启实例 | https://cloud.tencent.com/document/product/213/15742 |
| TerminateInstances | 销毁实例 | https://cloud.tencent.com/document/product/213/15723 |
| DescribeImages | 查询镜像 | https://cloud.tencent.com/document/product/213/15715 |

## tccli 安装与配置

- 安装指南: https://cloud.tencent.com/document/product/440/34011
- 配置方法: https://cloud.tencent.com/document/product/440/34012

## 常用命令示例

### 创建实例

```bash
tccli cvm RunInstances \
  --InstanceChargeType POSTPAID_BY_HOUR \
  --Placement '{"Zone":"ap-guangzhou-3"}' \
  --InstanceType S5.MEDIUM2 \
  --ImageId img-xxx \
  --SystemDisk '{"DiskType":"CLOUD_PREMIUM","DiskSize":20}' \
  --VirtualPrivateCloud '{"VpcId":"vpc-xxx","SubnetId":"subnet-xxx"}' \
  --SecurityGroupIds '["sg-xxx"]' \
  --InstanceName my-instance \
  --LoginSettings '{"Password":"YourPassword123!"}'
```

### 带数据盘创建

```bash
tccli cvm RunInstances \
  --InstanceChargeType POSTPAID_BY_HOUR \
  --Placement '{"Zone":"ap-guangzhou-3"}' \
  --InstanceType S5.MEDIUM2 \
  --ImageId img-xxx \
  --SystemDisk '{"DiskType":"CLOUD_PREMIUM","DiskSize":20}' \
  --DataDisks '[{"DiskType":"CLOUD_PREMIUM","DiskSize":50}]' \
  --VirtualPrivateCloud '{"VpcId":"vpc-xxx","SubnetId":"subnet-xxx"}' \
  --SecurityGroupIds '["sg-xxx"]' \
  --InstanceName my-instance \
  --LoginSettings '{"Password":"YourPassword123!"}'
```

### 查询实例

```bash
# 查询所有实例
tccli cvm DescribeInstances --region ap-guangzhou

# 查询指定实例
tccli cvm DescribeInstances --region ap-guangzhou --InstanceIds '["ins-xxx"]'
```

### 启动/停止/重启实例

```bash
# 启动
tccli cvm StartInstances --region ap-guangzhou --InstanceIds '["ins-xxx"]'

# 停止
tccli cvm StopInstances --region ap-guangzhou --InstanceIds '["ins-xxx"]'

# 重启
tccli cvm RebootInstances --region ap-guangzhou --InstanceIds '["ins-xxx"]'
```

### 销毁实例

```bash
tccli cvm TerminateInstances --region ap-guangzhou --InstanceIds '["ins-xxx"]'
```

### 查询镜像

```bash
# 查询公共镜像
tccli cvm DescribeImages --region ap-guangzhou \
  --Filters '[{"Name":"image-type","Values":["PUBLIC_IMAGE"]}]'

# 查询 Ubuntu 镜像
tccli cvm DescribeImages --region ap-guangzhou \
  --Filters '[{"Name":"image-type","Values":["PUBLIC_IMAGE"]},{"Name":"platform","Values":["Ubuntu"]}]'
```

### 查询 VPC

```bash
tccli vpc DescribeVpcs --region ap-guangzhou
```

### 查询子网

```bash
# 查询所有子网
tccli vpc DescribeSubnets --region ap-guangzhou

# 查询指定 VPC 的子网
tccli vpc DescribeSubnets --region ap-guangzhou \
  --Filters '[{"Name":"vpc-id","Values":["vpc-xxx"]}]'
```

### 查询安全组

```bash
tccli vpc DescribeSecurityGroups --region ap-guangzhou
```

## 使用配置文件

### 生成参数骨架

```bash
tccli cvm RunInstances --generate-cli-skeleton > create-instance.json
```

### 从配置文件创建

```bash
tccli cvm RunInstances --cli-input-json file://./create-instance.json
```

### 预检查模式

```bash
tccli cvm RunInstances --cli-input-json file://./create-instance.json --DryRun True
```

## 参数说明

### InstanceChargeType (计费类型)

| 值 | 说明 |
|----|------|
| POSTPAID_BY_HOUR | 按量计费（按小时后付费）|
| PREPAID | 预付费（包年包月）|

### SystemDisk.DiskType (系统盘类型)

| 值 | 说明 |
|----|------|
| CLOUD_BASIC | 普通云硬盘 |
| CLOUD_SSD | SSD 云硬盘 |
| CLOUD_PREMIUM | 高性能云硬盘 |
| CLOUD_BSSD | 通用型 SSD 云硬盘 |

### StopType (停止类型)

| 值 | 说明 |
|----|------|
| SOFT | 软关机 |
| HARD | 硬关机 |

### StoppedMode (关机计费模式)

| 值 | 说明 |
|----|------|
| KEEP_CHARGING | 关机继续收费 |
| STOP_CHARGING | 关机停止收费 |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gardenchan",
  "slug": "tencentcloud-cvm-skill",
  "displayName": "Tencent Cloud CVM",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770384200644,
    "commit": "https://github.com/openclaw/skills/commit/3bcd8d4c7255d81faa9d828e1a8ba0034575b67e"
  },
  "history": []
}
```

### assets/create-instance-template.json

```json
{
  "Region": "ap-guangzhou",
  "Placement": {
    "Zone": "ap-guangzhou-3"
  },
  "InstanceType": "S5.MEDIUM2",
  "ImageId": "img-xxx",
  "InstanceName": "my-cvm-instance",
  "InstanceChargeType": "POSTPAID_BY_HOUR",
  "SystemDisk": {
    "DiskType": "CLOUD_PREMIUM",
    "DiskSize": 20
  },
  "DataDisks": [
    {
      "DiskType": "CLOUD_PREMIUM",
      "DiskSize": 50
    }
  ],
  "VirtualPrivateCloud": {
    "VpcId": "vpc-xxx",
    "SubnetId": "subnet-xxx"knot
  },
  "SecurityGroupIds": [
    "sg-xxx"
  ],
  "InternetAccessible": {
    "InternetChargeType": "TRAFFIC_POSTPAID_BY_HOUR",
    "InternetMaxBandwidthOut": 10,
    "PublicIpAssigned": true
  },
  "LoginSettings": {
    "Password": "YourPassword123!"
  }
}
```

### scripts/common.sh

```shell
#!/bin/bash
# common.sh - 腾讯云 CVM 运维工具公共函数库
# 提供日志、检查、API 调用、SSH 连接等通用功能

set -o pipefail

#=============================================================================
# 常量定义
#=============================================================================

# 颜色
readonly RED='\033[0;31m'
readonly GREEN='\033[0;32m'
readonly YELLOW='\033[1;33m'
readonly BLUE='\033[0;34m'
readonly NC='\033[0m'

# 默认配置
readonly DEFAULT_REGION="ap-guangzhou"
readonly DEFAULT_CHARGE_TYPE="POSTPAID_BY_HOUR"
readonly DEFAULT_DISK_SIZE=20
readonly DEFAULT_DATA_DISK_SIZE=50
readonly DEFAULT_SSH_PORT=22
readonly DEFAULT_SSH_USER="root"

# 密码存储
CVM_PASSWORD_FILE="${TENCENT_CVM_PASSWORD_FILE:-$HOME/.tencent_cvm_passwords}"

# 支持的地域和平台
readonly SUPPORTED_REGIONS=("ap-beijing" "ap-shanghai" "ap-guangzhou" "ap-chengdu" "ap-nanjing" "ap-hongkong")
readonly SUPPORTED_PLATFORMS=("TencentOS" "CentOS" "Ubuntu" "Debian")

#=============================================================================
# 日志函数
#=============================================================================

info()    { echo -e "${BLUE}[INFO]${NC} $1"; }
success() { echo -e "${GREEN}[OK]${NC} $1"; }
warn()    { echo -e "${YELLOW}[WARN]${NC} $1"; }
error()   { echo -e "${RED}[ERROR]${NC} $1" >&2; }

# 带分隔线的标题输出
print_section() {
    local title="$1"
    echo ""
    echo "========== $title =========="
}

#=============================================================================
# 依赖检查
#=============================================================================

# 检查 Python（tccli 依赖）
check_python_installed() {
    local python_cmd=""
    if command -v python3 &>/dev/null; then
        python_cmd="python3"
    elif command -v python &>/dev/null; then
        python_cmd="python"
    else
        error "Python 未安装，tccli 需要 Python 2.7+"
        echo "安装方式: brew install python3 (macOS) | apt install python3 (Linux)"
        exit 1
    fi
    
    local version major minor
    version=$($python_cmd -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
    major=$(echo "$version" | cut -d. -f1)
    minor=$(echo "$version" | cut -d. -f2)
    
    if [[ "$major" -lt 2 ]] || { [[ "$major" -eq 2 ]] && [[ "$minor" -lt 7 ]]; }; then
        error "Python 版本过低: $version，需要 2.7+"
        exit 1
    fi
}

# 检查 tccli
check_tccli_installed() {
    check_python_installed
    if ! command -v tccli &>/dev/null; then
        error "tccli 未安装"
        echo "安装方式: pip install tccli"
        exit 1
    fi
}

# 检查 jq
check_jq_installed() {
    if ! command -v jq &>/dev/null; then
        error "jq 未安装"
        echo "安装方式: brew install jq (macOS) | apt install jq (Linux)"
        exit 1
    fi
}

# 检查 sshpass（SSH 密码认证需要）
check_sshpass_installed() {
    if ! command -v sshpass &>/dev/null; then
        error "sshpass 未安装（SSH 密码认证需要）"
        echo ""
        echo "安装方式:"
        echo "  macOS:   brew install hudochenkov/sshpass/sshpass"
        echo "  Ubuntu:  sudo apt install sshpass"
        echo "  CentOS:  sudo yum install sshpass"
        exit 1
    fi
}

# 检查腾讯云凭证
check_credentials() {
    [[ -z "$TENCENTCLOUD_SECRET_ID" ]] && { error "环境变量 TENCENTCLOUD_SECRET_ID 未设置"; exit 1; }
    [[ -z "$TENCENTCLOUD_SECRET_KEY" ]] && { error "环境变量 TENCENTCLOUD_SECRET_KEY 未设置"; exit 1; }
}

# API 操作前置检查
check_api_prerequisites() {
    check_tccli_installed
    check_jq_installed
    check_credentials
}

# SSH 操作前置检查
check_ssh_prerequisites() {
    check_jq_installed
    check_sshpass_installed
}

#=============================================================================
# 验证函数
#=============================================================================

# 验证地域
validate_region() {
    local region="$1"
    for r in "${SUPPORTED_REGIONS[@]}"; do
        [[ "$region" == "$r" ]] && return 0
    done
    error "不支持的地域: $region"
    echo "支持的地域: ${SUPPORTED_REGIONS[*]}"
    exit 1
}

# 验证镜像平台
validate_platform() {
    local platform="$1"
    for p in "${SUPPORTED_PLATFORMS[@]}"; do
        [[ "$platform" == "$p" ]] && return 0
    done
    error "不支持的平台: $platform"
    echo "支持的平台: ${SUPPORTED_PLATFORMS[*]}"
    exit 1
}

#=============================================================================
# 配置管理
#=============================================================================

# 加载默认配置（从环境变量）
load_defaults() {
    REGION="${TENCENT_CVM_DEFAULT_REGION:-$DEFAULT_REGION}"
    ZONE="${TENCENT_CVM_DEFAULT_ZONE:-}"
    INSTANCE_TYPE="${TENCENT_CVM_DEFAULT_INSTANCE_TYPE:-}"
    IMAGE_ID="${TENCENT_CVM_DEFAULT_IMAGE_ID:-}"
    DISK_SIZE="${TENCENT_CVM_DEFAULT_DISK_SIZE:-$DEFAULT_DISK_SIZE}"
    DATA_DISK_SIZE="${TENCENT_CVM_DEFAULT_DATA_DISK_SIZE:-}"
    VPC_ID="${TENCENT_CVM_DEFAULT_VPC_ID:-}"
    SUBNET_ID="${TENCENT_CVM_DEFAULT_SUBNET_ID:-}"
    SG_ID="${TENCENT_CVM_DEFAULT_SG_ID:-}"
    CHARGE_TYPE="${TENCENT_CVM_DEFAULT_CHARGE_TYPE:-$DEFAULT_CHARGE_TYPE}"
}

# 从 JSON 配置文件加载
load_config_file() {
    local config_file="$1"
    [[ ! -f "$config_file" ]] && { error "配置文件不存在: $config_file"; exit 1; }
    
    REGION=$(jq -r '.Region // empty' "$config_file")
    ZONE=$(jq -r '.Placement.Zone // empty' "$config_file")
    INSTANCE_TYPE=$(jq -r '.InstanceType // empty' "$config_file")
    IMAGE_ID=$(jq -r '.ImageId // empty' "$config_file")
    DISK_SIZE=$(jq -r '.SystemDisk.DiskSize // empty' "$config_file")
    DATA_DISK_SIZE=$(jq -r '.DataDisks[0].DiskSize // empty' "$config_file")
    VPC_ID=$(jq -r '.VirtualPrivateCloud.VpcId // empty' "$config_file")
    SUBNET_ID=$(jq -r '.VirtualPrivateCloud.SubnetId // empty' "$config_file")
    SG_ID=$(jq -r '.SecurityGroupIds[0] // empty' "$config_file")
    CHARGE_TYPE=$(jq -r '.InstanceChargeType // empty' "$config_file")
    INSTANCE_NAME=$(jq -r '.InstanceName // empty' "$config_file")
    
    load_defaults  # 用默认值填充空值
}

# 显示当前配置
show_current_defaults() {
    print_section "当前配置"
    cat <<EOF
地域:       ${REGION:-未设置}
可用区:     ${ZONE:-未设置}
实例规格:   ${INSTANCE_TYPE:-未设置}
镜像 ID:    ${IMAGE_ID:-未设置}
系统盘:     ${DISK_SIZE}GB
数据盘:     ${DATA_DISK_SIZE:-不创建}
VPC:        ${VPC_ID:-未设置}
子网:       ${SUBNET_ID:-未设置}
安全组:     ${SG_ID:-未设置}
计费类型:   ${CHARGE_TYPE}
EOF
    echo "=================================="
}

#=============================================================================
# 密码生成与管理
#=============================================================================

# 生成符合腾讯云要求的随机密码（12-30位，包含大小写、数字、特殊字符）
generate_password() {
    local length=${1:-16}
    local upper="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    local lower="abcdefghijklmnopqrstuvwxyz"
    local digits="0123456789"
    local special="!@#\$%^&*"
    local all="${upper}${lower}${digits}${special}"
    
    # 确保至少包含每种字符
    local password=""
    password+="${upper:RANDOM%${#upper}:1}"
    password+="${lower:RANDOM%${#lower}:1}"
    password+="${digits:RANDOM%${#digits}:1}"
    password+="${special:RANDOM%${#special}:1}"
    
    # 填充并打乱
    for ((i=4; i<length; i++)); do
        password+="${all:RANDOM%${#all}:1}"
    done
    echo "$password" | fold -w1 | shuf | tr -d '\n'
}

# 初始化密码文件
init_password_file() {
    if [[ ! -f "$CVM_PASSWORD_FILE" ]]; then
        echo '{}' > "$CVM_PASSWORD_FILE"
        chmod 600 "$CVM_PASSWORD_FILE"
    fi
}

# 保存实例密码
save_instance_password() {
    local instance_id="$1" password="$2" host="${3:-}" region="${4:-}"
    init_password_file
    
    local current_data instance_info new_data
    current_data=$(cat "$CVM_PASSWORD_FILE" 2>/dev/null || echo '{}')
    
    instance_info=$(jq -n \
        --arg pwd "$password" \
        --arg host "$host" \
        --arg region "$region" \
        --arg created "$(date '+%Y-%m-%d %H:%M:%S')" \
        '{password: $pwd, host: $host, region: $region, created_at: $created}')
    
    new_data=$(echo "$current_data" | jq --arg id "$instance_id" --argjson info "$instance_info" '. + {($id): $info}')
    echo "$new_data" > "$CVM_PASSWORD_FILE"
    
    success "实例 $instance_id 密码已保存"
    info "密码: $password"
}

# 更新实例 IP
update_instance_host() {
    local instance_id="$1" host="$2"
    [[ ! -f "$CVM_PASSWORD_FILE" ]] && { error "密码文件不存在"; return 1; }
    
    local current_data exists new_data
    current_data=$(cat "$CVM_PASSWORD_FILE")
    exists=$(echo "$current_data" | jq --arg id "$instance_id" 'has($id)')
    
    [[ "$exists" != "true" ]] && { error "实例 $instance_id 不存在"; return 1; }
    
    new_data=$(echo "$current_data" | jq --arg id "$instance_id" --arg host "$host" '.[$id].host = $host')
    echo "$new_data" > "$CVM_PASSWORD_FILE"
    success "实例 $instance_id IP 已更新为 $host"
}

# 获取实例密码
get_instance_password() {
    local instance_id="$1"
    [[ ! -f "$CVM_PASSWORD_FILE" ]] && { error "密码文件不存在"; return 1; }
    
    local password
    password=$(jq -r --arg id "$instance_id" '.[$id].password // empty' "$CVM_PASSWORD_FILE")
    
    if [[ -z "$password" ]]; then
        error "未找到实例 $instance_id 的密码"
        echo "可用实例: $(jq -r 'keys | join(", ")' "$CVM_PASSWORD_FILE")" >&2
        return 1
    fi
    echo "$password"
}

# 获取实例 IP
get_instance_host() {
    local instance_id="$1"
    [[ ! -f "$CVM_PASSWORD_FILE" ]] && return 1
    jq -r --arg id "$instance_id" '.[$id].host // empty' "$CVM_PASSWORD_FILE"
}

# 获取实例完整信息
get_instance_info() {
    local instance_id="$1"
    [[ ! -f "$CVM_PASSWORD_FILE" ]] && { error "密码文件不存在"; return 1; }
    
    local info
    info=$(jq --arg id "$instance_id" '.[$id] // empty' "$CVM_PASSWORD_FILE")
    [[ -z "$info" || "$info" == "null" ]] && { error "未找到实例 $instance_id"; return 1; }
    echo "$info"
}

# 列出所有保存的实例
list_saved_instances() {
    [[ ! -f "$CVM_PASSWORD_FILE" ]] && { warn "暂无保存的实例"; return 0; }
    
    print_section "已保存的实例"
    jq -r 'to_entries[] | "  \(.key)  \(.value.host // "-")  \(.value.region // "-")"' "$CVM_PASSWORD_FILE"
    echo "=================================="
}

# 删除实例密码记录
delete_instance_password() {
    local instance_id="$1"
    [[ ! -f "$CVM_PASSWORD_FILE" ]] && { error "密码文件不存在"; return 1; }
    
    local new_data
    new_data=$(jq --arg id "$instance_id" 'del(.[$id])' "$CVM_PASSWORD_FILE")
    echo "$new_data" > "$CVM_PASSWORD_FILE"
    success "已删除实例 $instance_id"
}

#=============================================================================
# 工具函数
#=============================================================================

# 用户确认
confirm() {
    local message="${1:-确认继续?}"
    read -p "$message [y/N]: " -r response
    [[ "$response" =~ ^[yY]([eE][sS])?$ ]]
}

# 帮助信息头部
print_help_header() {
    local script_name="$1" description="$2"
    cat <<EOF

用法: $script_name [选项]

$description

选项:
EOF
}

#=============================================================================
# API 调用
#=============================================================================

# 执行 tccli 命令（带错误处理）
execute_tccli() {
    local result exit_code error_code error_message
    
    result=$(tccli "$@" 2>&1)
    exit_code=$?
    
    if [[ $exit_code -ne 0 ]]; then
        error "tccli 命令执行失败"
        echo "$result" >&2
        exit 1
    fi
    
    # 检查 API 错误
    error_code=$(echo "$result" | jq -r '.Error.Code // empty' 2>/dev/null)
    if [[ -n "$error_code" ]]; then
        error_message=$(echo "$result" | jq -r '.Error.Message // "未知错误"')
        error "API 错误: [$error_code] $error_message"
        exit 1
    fi
    
    echo "$result"
}

#=============================================================================
# SSH 连接
#=============================================================================

# 解析运维连接参数，设置 OPS_HOST 和 OPS_PASSWORD
resolve_ops_connection() {
    local instance_id="$1" host="$2" password="$3"
    
    OPS_HOST="$host"
    OPS_PASSWORD="$password"
    
    if [[ -n "$instance_id" ]]; then
        # 获取密码
        if [[ -z "$OPS_PASSWORD" ]]; then
            OPS_PASSWORD=$(get_instance_password "$instance_id") || return 1
        fi
        # 获取 IP
        if [[ -z "$OPS_HOST" ]]; then
            OPS_HOST=$(get_instance_host "$instance_id")
            if [[ -z "$OPS_HOST" ]]; then
                error "实例 $instance_id 未设置 IP"
                echo "请先执行: ./scripts/utils/update-instance-ip.sh --instance-id $instance_id --auto"
                return 1
            fi
        fi
    fi
    
    [[ -z "$OPS_HOST" ]] && { error "缺少目标主机 (--instance-id 或 --host)"; return 1; }
    [[ -z "$OPS_PASSWORD" ]] && { error "缺少密码 (--instance-id 或 --password)"; return 1; }
    return 0
}

# 构建 SSH 命令
build_ssh_cmd() {
    local host="$1" password="$2" user="${3:-root}" port="${4:-22}"
    echo "sshpass -p '$password' ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -p $port $user@$host"
}

# 构建 SCP 选项
build_scp_opts() {
    local port="${1:-22}"
    echo "-o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -P $port"
}

# 兼容旧函数名
check_prerequisites() { check_api_prerequisites; }
```

### scripts/lifecycle/create-instance.sh

```shell
#!/bin/bash
# 创建腾讯云 CVM 实例（四步流程：确认参数 → 询价 → 预检查 → 创建）
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../common.sh"

show_help() {
    cat <<EOF
用法: $(basename "$0") [选项]

创建腾讯云 CVM 实例

流程: 确认参数 → 询价确认 → 参数预检查 → 实际创建

选项:
  --region <region>       地域，默认 $DEFAULT_REGION
  --zone <zone>           可用区（必需）
  --instance-type <type>  实例规格（必需）
  --image-id <id>         镜像 ID（必需）
  --name <name>           实例名称，默认自动生成
  --disk-size <n>         系统盘大小(GB)，默认 $DEFAULT_DISK_SIZE
  --data-disk-size <n>    数据盘大小(GB)，不指定则不创建
  --vpc-id <id>           VPC ID（必需）
  --subnet-id <id>        子网 ID（必需）
  --sg-id <id>            安全组 ID（必需）
  --charge-type <type>    计费: POSTPAID_BY_HOUR(默认)/PREPAID
  --config <file>         JSON 配置文件
  -h, --help              显示帮助

默认配置:
  - 公网 IP: 自动分配 (5Mbps, 按流量计费)
  - 密码: 自动生成并保存到本地

示例:
  $(basename "$0") --zone ap-guangzhou-3 --instance-type S5.MEDIUM2 \\
    --image-id img-xxx --vpc-id vpc-xxx --subnet-id subnet-xxx --sg-id sg-xxx
EOF
}

check_api_prerequisites
load_defaults

INSTANCE_NAME="" CONFIG_FILE=""
DATA_DISK_SIZE=""  # 默认不创建数据盘

while [[ $# -gt 0 ]]; do
    case "$1" in
        --region) REGION="$2"; shift 2 ;;
        --zone) ZONE="$2"; shift 2 ;;
        --instance-type) INSTANCE_TYPE="$2"; shift 2 ;;
        --image-id) IMAGE_ID="$2"; shift 2 ;;
        --name) INSTANCE_NAME="$2"; shift 2 ;;
        --disk-size) DISK_SIZE="$2"; shift 2 ;;
        --data-disk-size) DATA_DISK_SIZE="$2"; shift 2 ;;
        --vpc-id) VPC_ID="$2"; shift 2 ;;
        --subnet-id) SUBNET_ID="$2"; shift 2 ;;
        --sg-id) SG_ID="$2"; shift 2 ;;
        --charge-type) CHARGE_TYPE="$2"; shift 2 ;;
        --config) CONFIG_FILE="$2"; shift 2 ;;
        -h|--help) show_help; exit 0 ;;
        *) error "未知选项: $1"; show_help; exit 1 ;;
    esac
done

# 加载配置文件
[[ -n "$CONFIG_FILE" ]] && { info "加载配置: $CONFIG_FILE"; load_config_file "$CONFIG_FILE"; }

validate_region "$REGION"

# 检查必需参数
missing=()
[[ -z "$ZONE" ]] && missing+=("--zone")
[[ -z "$INSTANCE_TYPE" ]] && missing+=("--instance-type")
[[ -z "$IMAGE_ID" ]] && missing+=("--image-id")
[[ -z "$VPC_ID" ]] && missing+=("--vpc-id")
[[ -z "$SUBNET_ID" ]] && missing+=("--subnet-id")
[[ -z "$SG_ID" ]] && missing+=("--sg-id")

if [[ ${#missing[@]} -gt 0 ]]; then
    error "缺少必需参数: ${missing[*]}"
    echo ""
    echo "获取参数值："
    echo "  机型:   ./scripts/query/describe-instance-types.sh --zone <zone>"
    echo "  镜像:   ./scripts/query/describe-images.sh --instance-type <type>"
    echo "  VPC:    ./scripts/query/describe-vpcs.sh"
    echo "  子网:   ./scripts/query/describe-subnets.sh --vpc-id <vpc>"
    echo "  安全组: ./scripts/query/describe-security-groups.sh"
    exit 1
fi

# 自动生成名称和密码
[[ -z "$INSTANCE_NAME" ]] && INSTANCE_NAME="cvm-$(date +%Y%m%d%H%M%S)"
PASSWORD=$(generate_password)

# 构建公共 API 参数
PLACEMENT="{\"Zone\":\"$ZONE\"}"
SYSTEM_DISK="{\"DiskType\":\"CLOUD_PREMIUM\",\"DiskSize\":$DISK_SIZE}"
VPC="{\"VpcId\":\"$VPC_ID\",\"SubnetId\":\"$SUBNET_ID\"}"
SECURITY_GROUPS="[\"$SG_ID\"]"
LOGIN_SETTINGS="{\"Password\":\"$PASSWORD\"}"
INTERNET_ACCESSIBLE="{\"InternetChargeType\":\"TRAFFIC_POSTPAID_BY_HOUR\",\"InternetMaxBandwidthOut\":5,\"PublicIpAssigned\":true}"

# 数据盘参数
DATA_DISKS=""
[[ -n "$DATA_DISK_SIZE" ]] && DATA_DISKS="[{\"DiskType\":\"CLOUD_PREMIUM\",\"DiskSize\":$DATA_DISK_SIZE}]"

#=============================================================================
# Step 1: 确认参数
#=============================================================================
print_section "Step 1/4: 确认配置"
cat <<EOF
名称:       $INSTANCE_NAME
地域:       $REGION
可用区:     $ZONE
规格:       $INSTANCE_TYPE
镜像:       $IMAGE_ID
系统盘:     ${DISK_SIZE}GB (CLOUD_PREMIUM)
数据盘:     ${DATA_DISK_SIZE:-不创建}
VPC:        $VPC_ID
子网:       $SUBNET_ID
安全组:     $SG_ID
计费:       $CHARGE_TYPE
公网:       自动分配 (5Mbps, 按流量计费)
密码:       $PASSWORD
EOF
echo "=================================="

confirm "配置确认无误?" || { info "已取消"; exit 0; }

#=============================================================================
# Step 2: 询价
#=============================================================================
print_section "Step 2/4: 询价"
info "正在查询价格..."

# 构建询价命令
INQUIRY_CMD=(tccli cvm InquiryPriceRunInstances --region "$REGION"
    --Placement "$PLACEMENT"
    --InstanceType "$INSTANCE_TYPE"
    --ImageId "$IMAGE_ID"
    --SystemDisk "$SYSTEM_DISK"
    --VirtualPrivateCloud "$VPC"
    --InternetAccessible "$INTERNET_ACCESSIBLE"
    --InstanceChargeType "$CHARGE_TYPE"
)
[[ -n "$DATA_DISKS" ]] && INQUIRY_CMD+=(--DataDisks "$DATA_DISKS")

inquiry_result=$("${INQUIRY_CMD[@]}" 2>&1)

# 检查询价是否成功
error_code=$(echo "$inquiry_result" | jq -r '.Error.Code // empty')
if [[ -n "$error_code" ]]; then
    error "询价失败: [$error_code] $(echo "$inquiry_result" | jq -r '.Error.Message')"
    exit 1
fi

# 解析价格
if [[ "$CHARGE_TYPE" == "PREPAID" ]]; then
    # 包年包月
    original_price=$(echo "$inquiry_result" | jq -r '.Price.InstancePrice.OriginalPrice // 0')
    discount_price=$(echo "$inquiry_result" | jq -r '.Price.InstancePrice.DiscountPrice // 0')
    bandwidth_price=$(echo "$inquiry_result" | jq -r '.Price.BandwidthPrice.OriginalPrice // 0')
    echo ""
    echo "实例价格:   ￥${discount_price} (原价 ￥${original_price})"
    echo "带宽价格:   按流量计费"
    echo "总价:       ￥${discount_price}"
else
    # 按量计费
    unit_price=$(echo "$inquiry_result" | jq -r '.Price.InstancePrice.UnitPrice // 0')
    unit_price_discount=$(echo "$inquiry_result" | jq -r '.Price.InstancePrice.UnitPriceDiscount // 0')
    charge_unit=$(echo "$inquiry_result" | jq -r '.Price.InstancePrice.ChargeUnit // "HOUR"')
    echo ""
    echo "实例价格:   ￥${unit_price_discount}/小时 (原价 ￥${unit_price}/小时)"
    echo "带宽价格:   按流量计费 (￥0.80/GB)"
    echo "预估日费:   ￥$(echo "$unit_price_discount * 24" | bc) (不含流量)"
fi
echo ""

confirm "价格确认，继续创建?" || { info "已取消"; exit 0; }

#=============================================================================
# Step 3: DryRun 预检查
#=============================================================================
print_section "Step 3/4: 参数预检查"
info "正在验证参数合法性..."

# 构建 DryRun 命令
DRYRUN_CMD=(tccli cvm RunInstances --region "$REGION"
    --Placement "$PLACEMENT"
    --InstanceType "$INSTANCE_TYPE"
    --ImageId "$IMAGE_ID"
    --InstanceName "$INSTANCE_NAME"
    --SystemDisk "$SYSTEM_DISK"
    --VirtualPrivateCloud "$VPC"
    --SecurityGroupIds "$SECURITY_GROUPS"
    --InstanceChargeType "$CHARGE_TYPE"
    --LoginSettings "$LOGIN_SETTINGS"
    --InternetAccessible "$INTERNET_ACCESSIBLE"
    --DryRun True
)
[[ -n "$DATA_DISKS" ]] && DRYRUN_CMD+=(--DataDisks "$DATA_DISKS")

dryrun_result=$("${DRYRUN_CMD[@]}" 2>&1)

# DryRun 成功时返回 DryRunOperation 错误码
error_code=$(echo "$dryrun_result" | jq -r '.Error.Code // empty')
if [[ "$error_code" == "DryRunOperation" ]]; then
    success "参数验证通过"
elif [[ -n "$error_code" ]]; then
    error "参数验证失败: [$error_code] $(echo "$dryrun_result" | jq -r '.Error.Message')"
    exit 1
else
    success "参数验证通过"
fi

#=============================================================================
# Step 4: 实际创建
#=============================================================================
print_section "Step 4/4: 创建实例"

confirm "开始创建实例?" || { info "已取消"; exit 0; }

info "正在创建实例..."

# 构建创建命令
CREATE_CMD=(tccli cvm RunInstances --region "$REGION"
    --Placement "$PLACEMENT"
    --InstanceType "$INSTANCE_TYPE"
    --ImageId "$IMAGE_ID"
    --InstanceName "$INSTANCE_NAME"
    --SystemDisk "$SYSTEM_DISK"
    --VirtualPrivateCloud "$VPC"
    --SecurityGroupIds "$SECURITY_GROUPS"
    --InstanceChargeType "$CHARGE_TYPE"
    --LoginSettings "$LOGIN_SETTINGS"
    --InternetAccessible "$INTERNET_ACCESSIBLE"
)
[[ -n "$DATA_DISKS" ]] && CREATE_CMD+=(--DataDisks "$DATA_DISKS")

create_result=$("${CREATE_CMD[@]}" 2>&1)

# 检查创建结果
error_code=$(echo "$create_result" | jq -r '.Error.Code // empty')
if [[ -n "$error_code" ]]; then
    error "创建失败: [$error_code] $(echo "$create_result" | jq -r '.Error.Message')"
    exit 1
fi

INSTANCE_ID=$(echo "$create_result" | jq -r '.InstanceIdSet[0]')

echo ""
success "实例创建成功!"
echo ""
echo "=================================="
echo "实例 ID:  $INSTANCE_ID"
echo "密码:     $PASSWORD"
echo "=================================="

# 保存密码到本地文件
save_instance_password "$INSTANCE_ID" "$PASSWORD" "" "$REGION"

echo ""
info "后续操作:"
echo "  1. 等待实例运行后更新 IP:"
echo "     ./scripts/utils/update-instance-ip.sh --instance-id $INSTANCE_ID --auto"
echo ""
echo "  2. SSH 连接:"
echo "     ./scripts/ops/ssh-connect.sh --instance-id $INSTANCE_ID"
```

### scripts/lifecycle/reboot-instance.sh

```shell
#!/bin/bash
# reboot-instance.sh - 重启腾讯云 CVM 实例

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../common.sh"

show_help() {
    print_help_header "reboot-instance.sh" "重启腾讯云 CVM 实例"
    cat <<EOF
  --instance-id <id>      实例 ID（必需）
  --region <region>       地域
  --force                 强制重启
  -h, --help              显示帮助

示例:
  $0 --instance-id ins-xxx

EOF
}

check_api_prerequisites
load_defaults

INSTANCE_ID="" FORCE=false

while [[ $# -gt 0 ]]; do
    case $1 in
        --instance-id) INSTANCE_ID="$2"; shift 2 ;;
        --region)      REGION="$2"; shift 2 ;;
        --force)       FORCE=true; shift ;;
        -h|--help)     show_help; exit 0 ;;
        *)             error "未知参数: $1"; exit 1 ;;
    esac
done

[[ -z "$INSTANCE_ID" ]] && { error "缺少: --instance-id"; exit 1; }
validate_region "$REGION"

STOP_TYPE="SOFT_FIRST"
[[ "$FORCE" == "true" ]] && STOP_TYPE="HARD"

info "重启实例 $INSTANCE_ID ..."
execute_tccli cvm RebootInstances --region "$REGION" --InstanceIds "[\"$INSTANCE_ID\"]" --StopType "$STOP_TYPE" > /dev/null

success "重启请求已发送"
```

### scripts/lifecycle/recommend-instance.sh

```shell
#!/bin/bash
# 根据使用场景智能推荐服务器配置
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../common.sh"

show_help() {
    cat <<EOF
用法: $(basename "$0") [选项]

根据使用场景智能推荐服务器配置

选项:
  --scene <scene>         使用场景（见下方列表）
  --region <region>       地域，默认 $DEFAULT_REGION
  --list-scenes           列出所有预设场景
  -h, --help              显示帮助

预设场景:
  blog-small      个人博客/小型网站 (日PV < 5000)
  blog-medium     中型博客/企业官网 (日PV 5000-50000)
  web-small       小型 Web 应用 (日PV < 10000)
  web-medium      中型 Web 应用 (日PV 10000-100000)
  web-large       大型 Web 应用 (日PV > 100000)
  api-small       小型 API 服务 (QPS < 100)
  api-medium      中型 API 服务 (QPS 100-1000)
  dev             开发测试环境
  database-small  小型数据库 (数据量 < 10GB)
  database-medium 中型数据库 (数据量 10-100GB)
  ai-inference    AI 推理服务

示例:
  $(basename "$0") --scene blog-small
  $(basename "$0") --scene web-medium --region ap-shanghai
  $(basename "$0") --list-scenes
EOF
}

list_scenes() {
    cat <<EOF
可用场景列表:

场景ID            适用场景                    推荐配置              预估月费
─────────────────────────────────────────────────────────────────────────────
blog-small        个人博客 (日PV<5K)          1核1G                 ~¥30
blog-medium       中型博客 (日PV 5K-50K)      2核4G                 ~¥100
web-small         小型Web (日PV<10K)          2核2G                 ~¥60
web-medium        中型Web (日PV 10K-100K)     4核8G                 ~¥200
web-large         大型Web (日PV>100K)         8核16G                ~¥400
api-small         小型API (QPS<100)           2核4G                 ~¥100
api-medium        中型API (QPS 100-1000)      4核8G                 ~¥200
dev               开发测试                     2核2G                 ~¥60
database-small    小型数据库 (<10GB)          2核4G + 50G数据盘     ~¥130
database-medium   中型数据库 (10-100GB)       4核16G + 200G数据盘   ~¥350
ai-inference      AI推理                       8核32G                ~¥600
─────────────────────────────────────────────────────────────────────────────

使用: $(basename "$0") --scene <场景ID>
EOF
}

# 场景配置映射
get_scene_config() {
    local scene="$1"
    
    case "$scene" in
        blog-small)
            SCENE_NAME="个人博客/小型网站"
            SCENE_DESC="适合日访问量 5000 以下的个人博客、小型展示网站"
            REC_CPU=1
            REC_MEM=1
            REC_INSTANCE_FAMILIES="SA2 S5"
            REC_DISK_SIZE=20
            REC_DATA_DISK=""
            REC_PLATFORM="TencentOS"
            ;;
        blog-medium)
            SCENE_NAME="中型博客/企业官网"
            SCENE_DESC="适合日访问量 5000-50000 的博客、企业官网、小型电商"
            REC_CPU=2
            REC_MEM=4
            REC_INSTANCE_FAMILIES="SA2 S5"
            REC_DISK_SIZE=40
            REC_DATA_DISK=""
            REC_PLATFORM="TencentOS"
            ;;
        web-small)
            SCENE_NAME="小型 Web 应用"
            SCENE_DESC="适合日 PV 10000 以下的 Web 应用、小程序后端"
            REC_CPU=2
            REC_MEM=2
            REC_INSTANCE_FAMILIES="SA2 S5"
            REC_DISK_SIZE=40
            REC_DATA_DISK=""
            REC_PLATFORM="TencentOS"
            ;;
        web-medium)
            SCENE_NAME="中型 Web 应用"
            SCENE_DESC="适合日 PV 10000-100000 的 Web 应用、API 网关"
            REC_CPU=4
            REC_MEM=8
            REC_INSTANCE_FAMILIES="S5 SA3"
            REC_DISK_SIZE=50
            REC_DATA_DISK=""
            REC_PLATFORM="TencentOS"
            ;;
        web-large)
            SCENE_NAME="大型 Web 应用"
            SCENE_DESC="适合日 PV 100000 以上的高并发 Web 应用"
            REC_CPU=8
            REC_MEM=16
            REC_INSTANCE_FAMILIES="S5 S6"
            REC_DISK_SIZE=50
            REC_DATA_DISK=""
            REC_PLATFORM="TencentOS"
            ;;
        api-small)
            SCENE_NAME="小型 API 服务"
            SCENE_DESC="适合 QPS 100 以下的 API 服务、微服务节点"
            REC_CPU=2
            REC_MEM=4
            REC_INSTANCE_FAMILIES="SA2 S5"
            REC_DISK_SIZE=40
            REC_DATA_DISK=""
            REC_PLATFORM="TencentOS"
            ;;
        api-medium)
            SCENE_NAME="中型 API 服务"
            SCENE_DESC="适合 QPS 100-1000 的 API 服务、中型微服务集群"
            REC_CPU=4
            REC_MEM=8
            REC_INSTANCE_FAMILIES="S5 SA3"
            REC_DISK_SIZE=50
            REC_DATA_DISK=""
            REC_PLATFORM="TencentOS"
            ;;
        dev)
            SCENE_NAME="开发测试环境"
            SCENE_DESC="适合开发、测试、学习用途"
            REC_CPU=2
            REC_MEM=2
            REC_INSTANCE_FAMILIES="SA2 S5"
            REC_DISK_SIZE=40
            REC_DATA_DISK=""
            REC_PLATFORM="Ubuntu"
            ;;
        database-small)
            SCENE_NAME="小型数据库"
            SCENE_DESC="适合数据量 10GB 以下的 MySQL/PostgreSQL/MongoDB"
            REC_CPU=2
            REC_MEM=4
            REC_INSTANCE_FAMILIES="S5 SA3"
            REC_DISK_SIZE=40
            REC_DATA_DISK=50
            REC_PLATFORM="TencentOS"
            ;;
        database-medium)
            SCENE_NAME="中型数据库"
            SCENE_DESC="适合数据量 10-100GB 的数据库，需要较好的 IO 性能"
            REC_CPU=4
            REC_MEM=16
            REC_INSTANCE_FAMILIES="S5 S6"
            REC_DISK_SIZE=50
            REC_DATA_DISK=200
            REC_PLATFORM="TencentOS"
            ;;
        ai-inference)
            SCENE_NAME="AI 推理服务"
            SCENE_DESC="适合中小规模 AI 模型推理（CPU）"
            REC_CPU=8
            REC_MEM=32
            REC_INSTANCE_FAMILIES="S5 S6 M5"
            REC_DISK_SIZE=50
            REC_DATA_DISK=100
            REC_PLATFORM="Ubuntu"
            ;;
        *)
            error "未知场景: $scene"
            echo "使用 --list-scenes 查看可用场景"
            exit 1
            ;;
    esac
}

# 查找可用实例类型
find_instance_type() {
    local region="$1" zone="$2" cpu="$3" mem="$4" families="$5"
    
    # 遍历推荐的实例族
    for family in $families; do
        # 查询该族的实例类型
        local result
        result=$(tccli cvm DescribeInstanceTypeConfigs --region "$region" \
            --Filters "[{\"Name\":\"zone\",\"Values\":[\"$zone\"]},{\"Name\":\"instance-family\",\"Values\":[\"$family\"]}]" 2>/dev/null || echo '{"InstanceTypeConfigSet":[]}')
        
        # 查找匹配 CPU 和内存的实例类型
        local instance_type
        instance_type=$(echo "$result" | jq -r --argjson cpu "$cpu" --argjson mem "$mem" \
            '.InstanceTypeConfigSet[] | select(.CPU == $cpu and .Memory == $mem) | .InstanceType' | head -1)
        
        if [[ -n "$instance_type" ]]; then
            echo "$instance_type"
            return 0
        fi
    done
    
    # 如果精确匹配失败，尝试找接近的配置
    for family in $families; do
        local result
        result=$(tccli cvm DescribeInstanceTypeConfigs --region "$region" \
            --Filters "[{\"Name\":\"zone\",\"Values\":[\"$zone\"]},{\"Name\":\"instance-family\",\"Values\":[\"$family\"]}]" 2>/dev/null || echo '{"InstanceTypeConfigSet":[]}')
        
        # 找 CPU >= 推荐且内存 >= 推荐的最小配置
        local instance_type
        instance_type=$(echo "$result" | jq -r --argjson cpu "$cpu" --argjson mem "$mem" \
            '[.InstanceTypeConfigSet[] | select(.CPU >= $cpu and .Memory >= $mem)] | sort_by(.CPU, .Memory) | .[0].InstanceType // empty')
        
        if [[ -n "$instance_type" ]]; then
            echo "$instance_type"
            return 0
        fi
    done
    
    return 1
}

# 查找可用镜像
find_image() {
    local region="$1" instance_type="$2" platform="$3"
    
    local result
    result=$(tccli cvm DescribeImages --region "$region" \
        --InstanceType "$instance_type" \
        --Filters "[{\"Name\":\"image-type\",\"Values\":[\"PUBLIC_IMAGE\"]},{\"Name\":\"platform\",\"Values\":[\"$platform\"]}]" \
        --Limit 10 2>/dev/null || echo '{"ImageSet":[]}')
    
    # 优先选择最新的 LTS/稳定版
    local image_id
    image_id=$(echo "$result" | jq -r '.ImageSet[0].ImageId // empty')
    
    if [[ -n "$image_id" ]]; then
        local image_name
        image_name=$(echo "$result" | jq -r '.ImageSet[0].ImageName // empty')
        echo "$image_id|$image_name"
        return 0
    fi
    
    return 1
}

# 获取默认 VPC 和子网
get_default_vpc() {
    local region="$1" zone="$2"
    
    # 查询 VPC
    local vpc_result
    vpc_result=$(tccli vpc DescribeVpcs --region "$region" --Limit 10 2>/dev/null || echo '{"VpcSet":[]}')
    local vpc_id
    vpc_id=$(echo "$vpc_result" | jq -r '.VpcSet[0].VpcId // empty')
    
    [[ -z "$vpc_id" ]] && return 1
    
    # 查询该可用区的子网
    local subnet_result
    subnet_result=$(tccli vpc DescribeSubnets --region "$region" \
        --Filters "[{\"Name\":\"vpc-id\",\"Values\":[\"$vpc_id\"]},{\"Name\":\"zone\",\"Values\":[\"$zone\"]}]" 2>/dev/null || echo '{"SubnetSet":[]}')
    local subnet_id
    subnet_id=$(echo "$subnet_result" | jq -r '.SubnetSet[0].SubnetId // empty')
    
    [[ -z "$subnet_id" ]] && return 1
    
    echo "$vpc_id|$subnet_id"
}

# 获取默认安全组
get_default_sg() {
    local region="$1"
    
    local sg_result
    sg_result=$(tccli vpc DescribeSecurityGroups --region "$region" --Limit 10 2>/dev/null || echo '{"SecurityGroupSet":[]}')
    local sg_id
    sg_id=$(echo "$sg_result" | jq -r '.SecurityGroupSet[0].SecurityGroupId // empty')
    
    [[ -z "$sg_id" ]] && return 1
    echo "$sg_id"
}

# 获取可用区
get_available_zone() {
    local region="$1"
    
    local zone_result
    zone_result=$(tccli cvm DescribeZones --region "$region" 2>/dev/null || echo '{"ZoneSet":[]}')
    local zone
    zone=$(echo "$zone_result" | jq -r '.ZoneSet[] | select(.ZoneState == "AVAILABLE") | .Zone' | head -1)
    
    [[ -z "$zone" ]] && return 1
    echo "$zone"
}

#=============================================================================
# 主流程
#=============================================================================

check_api_prerequisites
load_defaults

SCENE="" LIST_SCENES=false

while [[ $# -gt 0 ]]; do
    case "$1" in
        --scene) SCENE="$2"; shift 2 ;;
        --region) REGION="$2"; shift 2 ;;
        --list-scenes) LIST_SCENES=true; shift ;;
        -h|--help) show_help; exit 0 ;;
        *) error "未知选项: $1"; show_help; exit 1 ;;
    esac
done

if [[ "$LIST_SCENES" == "true" ]]; then
    list_scenes
    exit 0
fi

if [[ -z "$SCENE" ]]; then
    error "请指定场景: --scene <scene>"
    echo ""
    list_scenes
    exit 1
fi

validate_region "$REGION"

# 获取场景配置
get_scene_config "$SCENE"

print_section "场景分析"
echo "场景:     $SCENE_NAME"
echo "说明:     $SCENE_DESC"
echo ""
echo "推荐配置: ${REC_CPU}核 ${REC_MEM}GB"
echo "系统盘:   ${REC_DISK_SIZE}GB"
[[ -n "$REC_DATA_DISK" ]] && echo "数据盘:   ${REC_DATA_DISK}GB"
echo "系统:     $REC_PLATFORM"
echo "=================================="
echo ""

info "正在查询可用资源 (地域: $REGION)..."

# Step 1: 获取可用区
ZONE=$(get_available_zone "$REGION")
if [[ -z "$ZONE" ]]; then
    error "未找到可用区"
    exit 1
fi
success "可用区: $ZONE"

# Step 2: 查找实例类型
INSTANCE_TYPE=$(find_instance_type "$REGION" "$ZONE" "$REC_CPU" "$REC_MEM" "$REC_INSTANCE_FAMILIES")
if [[ -z "$INSTANCE_TYPE" ]]; then
    error "未找到合适的实例类型"
    echo "请尝试其他地域或手动选择配置"
    exit 1
fi
success "实例类型: $INSTANCE_TYPE"

# Step 3: 查找镜像
IMAGE_INFO=$(find_image "$REGION" "$INSTANCE_TYPE" "$REC_PLATFORM")
if [[ -z "$IMAGE_INFO" ]]; then
    error "未找到兼容镜像"
    exit 1
fi
IMAGE_ID=$(echo "$IMAGE_INFO" | cut -d'|' -f1)
IMAGE_NAME=$(echo "$IMAGE_INFO" | cut -d'|' -f2)
success "镜像: $IMAGE_ID ($IMAGE_NAME)"

# Step 4: 获取网络配置
VPC_INFO=$(get_default_vpc "$REGION" "$ZONE")
if [[ -z "$VPC_INFO" ]]; then
    error "未找到可用的 VPC/子网"
    echo "请先创建 VPC 和子网，或使用 describe-vpcs.sh 查询"
    exit 1
fi
VPC_ID=$(echo "$VPC_INFO" | cut -d'|' -f1)
SUBNET_ID=$(echo "$VPC_INFO" | cut -d'|' -f2)
success "VPC: $VPC_ID"
success "子网: $SUBNET_ID"

# Step 5: 获取安全组
SG_ID=$(get_default_sg "$REGION")
if [[ -z "$SG_ID" ]]; then
    error "未找到安全组"
    echo "请先创建安全组"
    exit 1
fi
success "安全组: $SG_ID"

echo ""
print_section "推荐配置汇总"
cat <<EOF
场景:       $SCENE_NAME
地域:       $REGION
可用区:     $ZONE
实例类型:   $INSTANCE_TYPE (${REC_CPU}核${REC_MEM}G)
镜像:       $IMAGE_ID
            ($IMAGE_NAME)
系统盘:     ${REC_DISK_SIZE}GB
数据盘:     ${REC_DATA_DISK:-不创建}
VPC:        $VPC_ID
子网:       $SUBNET_ID
安全组:     $SG_ID
计费:       按量付费
EOF
echo "=================================="
echo ""

confirm "是否使用此配置创建实例?" || { info "已取消"; exit 0; }

# 构建创建命令
CREATE_ARGS="--region $REGION --zone $ZONE --instance-type $INSTANCE_TYPE --image-id $IMAGE_ID --vpc-id $VPC_ID --subnet-id $SUBNET_ID --sg-id $SG_ID --disk-size $REC_DISK_SIZE"
[[ -n "$REC_DATA_DISK" ]] && CREATE_ARGS="$CREATE_ARGS --data-disk-size $REC_DATA_DISK"

# 调用创建脚本
echo ""
exec "$SCRIPT_DIR/create-instance.sh" $CREATE_ARGS
```

### scripts/lifecycle/start-instance.sh

```shell
#!/bin/bash
# start-instance.sh - 启动腾讯云 CVM 实例

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../common.sh"

show_help() {
    print_help_header "start-instance.sh" "启动腾讯云 CVM 实例"
    cat <<EOF
  --instance-id <id>      实例 ID（必需）
  --region <region>       地域
  -h, --help              显示帮助

示例:
  $0 --instance-id ins-xxx

EOF
}

check_api_prerequisites
load_defaults

INSTANCE_ID=""

while [[ $# -gt 0 ]]; do
    case $1 in
        --instance-id) INSTANCE_ID="$2"; shift 2 ;;
        --region)      REGION="$2"; shift 2 ;;
        -h|--help)     show_help; exit 0 ;;
        *)             error "未知参数: $1"; exit 1 ;;
    esac
done

[[ -z "$INSTANCE_ID" ]] && { error "缺少: --instance-id"; exit 1; }
validate_region "$REGION"

info "启动实例 $INSTANCE_ID ..."
execute_tccli cvm StartInstances --region "$REGION" --InstanceIds "[\"$INSTANCE_ID\"]" > /dev/null

success "启动请求已发送"
info "请稍后查询实例状态确认启动完成"
```

### scripts/lifecycle/stop-instance.sh

```shell
#!/bin/bash
# stop-instance.sh - 停止腾讯云 CVM 实例

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../common.sh"

show_help() {
    print_help_header "stop-instance.sh" "停止腾讯云 CVM 实例"
    cat <<EOF
  --instance-id <id>      实例 ID（必需）
  --region <region>       地域
  --force                 强制停止
  -h, --help              显示帮助

示例:
  $0 --instance-id ins-xxx
  $0 --instance-id ins-xxx --force

EOF
}

check_api_prerequisites
load_defaults

INSTANCE_ID="" FORCE=false

while [[ $# -gt 0 ]]; do
    case $1 in
        --instance-id) INSTANCE_ID="$2"; shift 2 ;;
        --region)      REGION="$2"; shift 2 ;;
        --force)       FORCE=true; shift ;;
        -h|--help)     show_help; exit 0 ;;
        *)             error "未知参数: $1"; exit 1 ;;
    esac
done

[[ -z "$INSTANCE_ID" ]] && { error "缺少: --instance-id"; exit 1; }
validate_region "$REGION"

STOP_TYPE="SOFT_FIRST"
[[ "$FORCE" == "true" ]] && STOP_TYPE="HARD"

info "停止实例 $INSTANCE_ID (模式: $STOP_TYPE)..."
execute_tccli cvm StopInstances --region "$REGION" --InstanceIds "[\"$INSTANCE_ID\"]" --StopType "$STOP_TYPE" > /dev/null

success "停止请求已发送"
```

### scripts/lifecycle/terminate-instance.sh

```shell
#!/bin/bash
# terminate-instance.sh - 销毁腾讯云 CVM 实例

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../common.sh"

show_help() {
    print_help_header "terminate-instance.sh" "销毁腾讯云 CVM 实例"
    cat <<EOF
  --instance-id <id>      实例 ID（必需）
  --region <region>       地域
  --force                 跳过确认
  -h, --help              显示帮助

警告: 此操作不可逆！

示例:
  $0 --instance-id ins-xxx

EOF
}

check_api_prerequisites
load_defaults

INSTANCE_ID="" FORCE=false

while [[ $# -gt 0 ]]; do
    case $1 in
        --instance-id) INSTANCE_ID="$2"; shift 2 ;;
        --region)      REGION="$2"; shift 2 ;;
        --force)       FORCE=true; shift ;;
        -h|--help)     show_help; exit 0 ;;
        *)             error "未知参数: $1"; exit 1 ;;
    esac
done

[[ -z "$INSTANCE_ID" ]] && { error "缺少: --instance-id"; exit 1; }
validate_region "$REGION"

# 危险操作确认
echo ""
warn "========== 危险操作 =========="
warn "即将销毁: $INSTANCE_ID"
warn "地域: $REGION"
warn "此操作不可逆！"
warn "=============================="
echo ""

if [[ "$FORCE" != "true" ]]; then
    confirm "确认销毁?" || { info "已取消"; exit 0; }
    
    read -p "请输入实例 ID 确认: " -r confirm_id
    [[ "$confirm_id" != "$INSTANCE_ID" ]] && { error "ID 不匹配，已取消"; exit 1; }
fi

info "销毁实例 $INSTANCE_ID ..."
execute_tccli cvm TerminateInstances --region "$REGION" --InstanceIds "[\"$INSTANCE_ID\"]" > /dev/null

success "销毁请求已发送"

# 删除本地密码记录
delete_instance_password "$INSTANCE_ID" 2>/dev/null || true
```

### scripts/ops/disk-usage.sh

```shell
#!/bin/bash
# disk-usage.sh - 检查远程服务器磁盘使用情况

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../common.sh"

show_help() {
    print_help_header "disk-usage.sh" "检查远程服务器磁盘使用情况"
    cat <<EOF
  --instance-id <id>      实例 ID（自动获取密码和 IP）
  --host <ip>             IP 地址
  --user <user>           用户名，默认 root
  --password <pwd>        密码
  --threshold <n>         告警阈值（百分比），默认 80
  -h, --help              显示帮助

示例:
  $0 --instance-id ins-xxx
  $0 --instance-id ins-xxx --threshold 90

EOF
}

check_ssh_prerequisites

INSTANCE_ID="" HOST="" USER="root" PORT=22 PASSWORD="" THRESHOLD=80

while [[ $# -gt 0 ]]; do
    case $1 in
        --instance-id) INSTANCE_ID="$2"; shift 2 ;;
        --host)        HOST="$2"; shift 2 ;;
        --user)        USER="$2"; shift 2 ;;
        --password)    PASSWORD="$2"; shift 2 ;;
        --threshold)   THRESHOLD="$2"; shift 2 ;;
        -h|--help)     show_help; exit 0 ;;
        *)             error "未知参数: $1"; exit 1 ;;
    esac
done

resolve_ops_connection "$INSTANCE_ID" "$HOST" "$PASSWORD" || exit 1
HOST="$OPS_HOST"
PASSWORD="$OPS_PASSWORD"

info "检查 $HOST 磁盘使用情况 (告警阈值: ${THRESHOLD}%)..."

sshpass -p "$PASSWORD" ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -p "$PORT" "$USER@$HOST" << REMOTE
echo ""
echo "========== 磁盘使用情况 =========="
df -h | head -1
df -h | grep -E '^/dev' | while read line; do
    usage=\$(echo "\$line" | awk '{print \$5}' | tr -d '%')
    if [ "\$usage" -ge "$THRESHOLD" ]; then
        echo -e "\033[0;31m\$line [警告]\033[0m"
    else
        echo "\$line"
    fi
done

echo ""
echo "========== 大文件 TOP 10 =========="
find / -type f -size +100M 2>/dev/null | head -10 | xargs ls -lh 2>/dev/null || echo "无大文件"

echo ""
echo "========== 目录空间 TOP 10 =========="
du -sh /* 2>/dev/null | sort -rh | head -10
REMOTE

success "磁盘检查完成"
```

### scripts/ops/file-transfer.sh

```shell
#!/bin/bash
# file-transfer.sh - 文件上传/下载

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../common.sh"

show_help() {
    print_help_header "file-transfer.sh" "远程文件上传/下载"
    cat <<EOF
  --instance-id <id>      实例 ID（自动获取密码和 IP）
  --host <ip>             IP 地址
  --user <user>           用户名，默认 root
  --password <pwd>        密码
  --upload                上传模式
  --download              下载模式
  --local <path>          本地路径（必需）
  --remote <path>         远程路径（必需）
  -h, --help              显示帮助

示例:
  # 上传
  $0 --instance-id ins-xxx --upload --local ./app.tar.gz --remote /opt/
  # 下载
  $0 --instance-id ins-xxx --download --remote /var/log/app.log --local ./

EOF
}

check_ssh_prerequisites

INSTANCE_ID="" HOST="" USER="root" PORT=22 PASSWORD=""
MODE="" LOCAL_PATH="" REMOTE_PATH=""

while [[ $# -gt 0 ]]; do
    case $1 in
        --instance-id) INSTANCE_ID="$2"; shift 2 ;;
        --host)        HOST="$2"; shift 2 ;;
        --user)        USER="$2"; shift 2 ;;
        --password)    PASSWORD="$2"; shift 2 ;;
        --upload)      MODE="upload"; shift ;;
        --download)    MODE="download"; shift ;;
        --local)       LOCAL_PATH="$2"; shift 2 ;;
        --remote)      REMOTE_PATH="$2"; shift 2 ;;
        -h|--help)     show_help; exit 0 ;;
        *)             error "未知参数: $1"; exit 1 ;;
    esac
done

[[ -z "$MODE" ]] && { error "请指定 --upload 或 --download"; exit 1; }
[[ -z "$LOCAL_PATH" ]] && { error "缺少 --local"; exit 1; }
[[ -z "$REMOTE_PATH" ]] && { error "缺少 --remote"; exit 1; }

resolve_ops_connection "$INSTANCE_ID" "$HOST" "$PASSWORD" || exit 1
HOST="$OPS_HOST"
PASSWORD="$OPS_PASSWORD"

SCP_OPTS="-o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -P $PORT"

if [[ "$MODE" == "upload" ]]; then
    [[ ! -e "$LOCAL_PATH" ]] && { error "本地文件不存在: $LOCAL_PATH"; exit 1; }
    info "上传 $LOCAL_PATH -> $HOST:$REMOTE_PATH ..."
    
    if [[ -d "$LOCAL_PATH" ]]; then
        sshpass -p "$PASSWORD" scp -r $SCP_OPTS "$LOCAL_PATH" "$USER@$HOST:$REMOTE_PATH"
    else
        sshpass -p "$PASSWORD" scp $SCP_OPTS "$LOCAL_PATH" "$USER@$HOST:$REMOTE_PATH"
    fi
    [[ $? -eq 0 ]] && success "上传完成" || { error "上传失败"; exit 1; }
else
    info "下载 $HOST:$REMOTE_PATH -> $LOCAL_PATH ..."
    sshpass -p "$PASSWORD" scp -r $SCP_OPTS "$USER@$HOST:$REMOTE_PATH" "$LOCAL_PATH"
    [[ $? -eq 0 ]] && success "下载完成" || { error "下载失败"; exit 1; }
fi
```

### scripts/ops/log-viewer.sh

```shell
#!/bin/bash
# log-viewer.sh - 查看远程服务器日志

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../common.sh"

show_help() {
    print_help_header "log-viewer.sh" "查看远程服务器日志"
    cat <<EOF
  --instance-id <id>      实例 ID（自动获取密码和 IP）
  --host <ip>             IP 地址
  --user <user>           用户名，默认 root
  --password <pwd>        密码
  --file <path>           日志文件路径，默认 /var/log/syslog
  --lines <n>             显示行数，默认 100
  --follow                实时跟踪
  --filter <pattern>      过滤关键字
  -h, --help              显示帮助

示例:
  $0 --instance-id ins-xxx --file /var/log/nginx/access.log
  $0 --instance-id ins-xxx --file /var/log/syslog --filter error --lines 50

EOF
}

check_ssh_prerequisites

INSTANCE_ID="" HOST="" USER="root" PORT=22 PASSWORD=""
LOG_FILE="/var/log/syslog" LINES=100 FOLLOW=false FILTER=""

while [[ $# -gt 0 ]]; do
    case $1 in
        --instance-id) INSTANCE_ID="$2"; shift 2 ;;
        --host)        HOST="$2"; shift 2 ;;
        --user)        USER="$2"; shift 2 ;;
        --password)    PASSWORD="$2"; shift 2 ;;
        --file)        LOG_FILE="$2"; shift 2 ;;
        --lines)       LINES="$2"; shift 2 ;;
        --follow)      FOLLOW=true; shift ;;
        --filter)      FILTER="$2"; shift 2 ;;
        -h|--help)     show_help; exit 0 ;;
        *)             error "未知参数: $1"; exit 1 ;;
    esac
done

resolve_ops_connection "$INSTANCE_ID" "$HOST" "$PASSWORD" || exit 1
HOST="$OPS_HOST"
PASSWORD="$OPS_PASSWORD"

# 构建命令
if [[ "$FOLLOW" == "true" ]]; then
    CMD="tail -f $LOG_FILE"
    [[ -n "$FILTER" ]] && CMD="$CMD | grep --line-buffered -i '$FILTER'"
    info "实时跟踪 $HOST:$LOG_FILE (Ctrl+C 退出)..."
else
    CMD="tail -n $LINES $LOG_FILE"
    [[ -n "$FILTER" ]] && CMD="$CMD | grep -i '$FILTER'"
    info "查看 $HOST:$LOG_FILE (最后 $LINES 行)..."
fi

echo ""
sshpass -p "$PASSWORD" ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -p "$PORT" "$USER@$HOST" "$CMD"
```

### scripts/ops/network-check.sh

```shell
#!/bin/bash
# network-check.sh - 远程服务器网络检查

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../common.sh"

show_help() {
    print_help_header "network-check.sh" "远程服务器网络检查"
    cat <<EOF
  --instance-id <id>      实例 ID（自动获取密码和 IP）
  --host <ip>             IP 地址
  --user <user>           用户名，默认 root
  --password <pwd>        密码
  --target <host>         连通性测试目标
  -h, --help              显示帮助

示例:
  $0 --instance-id ins-xxx
  $0 --instance-id ins-xxx --target www.baidu.com

EOF
}

check_ssh_prerequisites

INSTANCE_ID="" HOST="" USER="root" PORT=22 PASSWORD="" TARGET=""

while [[ $# -gt 0 ]]; do
    case $1 in
        --instance-id) INSTANCE_ID="$2"; shift 2 ;;
        --host)        HOST="$2"; shift 2 ;;
        --user)        USER="$2"; shift 2 ;;
        --password)    PASSWORD="$2"; shift 2 ;;
        --target)      TARGET="$2"; shift 2 ;;
        -h|--help)     show_help; exit 0 ;;
        *)             error "未知参数: $1"; exit 1 ;;
    esac
done

resolve_ops_connection "$INSTANCE_ID" "$HOST" "$PASSWORD" || exit 1
HOST="$OPS_HOST"
PASSWORD="$OPS_PASSWORD"

info "检查 $HOST 网络状态..."

sshpass -p "$PASSWORD" ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -p "$PORT" "$USER@$HOST" << REMOTE
echo ""
echo "========== 网络接口 =========="
ip addr show 2>/dev/null | grep -E "^[0-9]+:|inet " || ifconfig 2>/dev/null | grep -E "^[a-z]|inet "

echo ""
echo "========== 路由表 =========="
ip route show 2>/dev/null || route -n 2>/dev/null

echo ""
echo "========== DNS =========="
cat /etc/resolv.conf | grep -v "^#"

echo ""
echo "========== 监听端口 =========="
ss -tlnp 2>/dev/null || netstat -tlnp 2>/dev/null

echo ""
echo "========== 活跃连接 TOP 10 =========="
ss -tn 2>/dev/null | awk 'NR>1 {print \$5}' | cut -d: -f1 | sort | uniq -c | sort -rn | head -10

echo ""
echo "========== 外网连通性 =========="
ping -c 2 -W 2 114.114.114.114 &>/dev/null && echo "114.114.114.114: OK" || echo "114.114.114.114: FAIL"
ping -c 2 -W 2 8.8.8.8 &>/dev/null && echo "8.8.8.8: OK" || echo "8.8.8.8: FAIL"

if [ -n "$TARGET" ]; then
    echo ""
    echo "========== 目标测试: $TARGET =========="
    ping -c 3 -W 2 $TARGET
fi
REMOTE

success "网络检查完成"
```

### scripts/ops/process-monitor.sh

```shell
#!/bin/bash
# process-monitor.sh - 查看远程服务器进程信息

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../common.sh"

show_help() {
    print_help_header "process-monitor.sh" "查看远程服务器进程信息"
    cat <<EOF
  --instance-id <id>      实例 ID（自动获取密码和 IP）
  --host <ip>             IP 地址
  --user <user>           用户名，默认 root
  --password <pwd>        密码
  --top <n>               显示 TOP N 进程，默认 10
  --filter <name>         过滤进程名
  -h, --help              显示帮助

示例:
  $0 --instance-id ins-xxx
  $0 --instance-id ins-xxx --top 20 --filter nginx

EOF
}

check_ssh_prerequisites

INSTANCE_ID="" HOST="" USER="root" PORT=22 PASSWORD="" TOP_N=10 FILTER=""

while [[ $# -gt 0 ]]; do
    case $1 in
        --instance-id) INSTANCE_ID="$2"; shift 2 ;;
        --host)        HOST="$2"; shift 2 ;;
        --user)        USER="$2"; shift 2 ;;
        --password)    PASSWORD="$2"; shift 2 ;;
        --top)         TOP_N="$2"; shift 2 ;;
        --filter)      FILTER="$2"; shift 2 ;;
        -h|--help)     show_help; exit 0 ;;
        *)             error "未知参数: $1"; exit 1 ;;
    esac
done

resolve_ops_connection "$INSTANCE_ID" "$HOST" "$PASSWORD" || exit 1
HOST="$OPS_HOST"
PASSWORD="$OPS_PASSWORD"

info "获取 $HOST 进程信息..."

sshpass -p "$PASSWORD" ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -p "$PORT" "$USER@$HOST" << REMOTE
echo ""
echo "========== CPU 占用 TOP $TOP_N =========="
ps aux --sort=-%cpu | head -$((TOP_N + 1))

echo ""
echo "========== 内存占用 TOP $TOP_N =========="
ps aux --sort=-%mem | head -$((TOP_N + 1))

if [ -n "$FILTER" ]; then
    echo ""
    echo "========== 进程过滤: $FILTER =========="
    ps aux | grep -i "$FILTER" | grep -v grep
fi

echo ""
echo "========== 系统资源 =========="
echo "进程总数:   \$(ps aux | wc -l)"
echo "运行中:     \$(ps aux | awk '\$8=="R"' | wc -l)"
echo "僵尸进程:   \$(ps aux | awk '\$8=="Z"' | wc -l)"
echo "系统负载:   \$(cat /proc/loadavg | awk '{print \$1, \$2, \$3}')"
REMOTE

success "进程信息获取完成"
```

### scripts/ops/remote-exec.sh

```shell
#!/bin/bash
# remote-exec.sh - 远程执行命令（仅支持预定义安全命令集）

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../common.sh"

#=============================================================================
# 安全命令白名单
#=============================================================================

# 允许的命令前缀列表（只读命令）
SAFE_COMMAND_PREFIXES=(
    # 系统信息
    "uptime"
    "uname"
    "hostname"
    "cat /etc/os-release"
    "date"
    "timedatectl"
    # CPU
    "cat /proc/loadavg"
    "top -bn1"
    "mpstat"
    "nproc"
    "lscpu"
    # 内存
    "free"
    "cat /proc/meminfo"
    "vmstat"
    # 磁盘
    "df"
    "lsblk"
    "fdisk -l"
    "du -sh"
    "du -h"
    # 进程
    "ps aux"
    "ps -ef"
    "pgrep"
    "pidof"
    # 网络
    "ip addr"
    "ip route"
    "ifconfig"
    "netstat"
    "ss -"
    "ping -c"
    "curl -I"
    "curl -s"
    "dig"
    "nslookup"
    "traceroute"
    "tracepath"
    # 服务
    "systemctl status"
    "systemctl is-active"
    "systemctl is-enabled"
    "systemctl list-units"
    "service"
    # 日志（只读）
    "tail -n"
    "tail -f"
    "head -n"
    "journalctl"
    "dmesg"
    "cat /var/log"
    # 安全审计
    "who"
    "w"
    "last"
    "lastlog"
    "cat /etc/passwd"
    "cat /etc/group"
    "id"
    "groups"
    # 其他只读
    "env"
    "printenv"
    "crontab -l"
    "docker ps"
    "docker images"
    "docker stats --no-stream"
    "nginx -t"
    "nginx -T"
    "php -v"
    "node -v"
    "python --version"
    "python3 --version"
    "java -version"
    "mysql --version"
    "redis-cli info"
    "redis-cli ping"
)

# 危险命令黑名单（即使匹配白名单前缀也禁止）
DANGEROUS_PATTERNS=(
    "rm "
    "rm -"
    "rmdir"
    "dd "
    "mkfs"
    "fdisk -"
    "> "
    ">> "
    "wget "
    "curl -o"
    "curl -O"
    "chmod "
    "chown "
    "chgrp "
    "useradd"
    "userdel"
    "usermod"
    "passwd"
    "sudo "
    "su "
    "shutdown"
    "reboot"
    "halt"
    "poweroff"
    "init "
    "systemctl start"
    "systemctl stop"
    "systemctl restart"
    "systemctl enable"
    "systemctl disable"
    "kill "
    "killall"
    "pkill"
    "mv "
    "cp "
    "; "
    "&&"
    "||"
    "|"
    "\`"
    "\$("
    "eval "
    "exec "
    "source "
    ". "
)

# 校验命令是否安全
validate_command() {
    local cmd="$1"
    
    # 去除首尾空格
    cmd=$(echo "$cmd" | sed 's/^[[:space:]]*//;s/[[:space:]]*$//')
    
    # 检查危险模式
    for pattern in "${DANGEROUS_PATTERNS[@]}"; do
        if [[ "$cmd" == *"$pattern"* ]]; then
            error "命令包含危险操作: $pattern"
            echo "出于安全考虑，此命令被禁止执行" >&2
            return 1
        fi
    done
    
    # 检查是否匹配安全命令前缀
    for safe_prefix in "${SAFE_COMMAND_PREFIXES[@]}"; do
        if [[ "$cmd" == "$safe_prefix" ]] || [[ "$cmd" == "$safe_prefix "* ]]; then
            return 0
        fi
    done
    
    error "不支持的命令: $cmd"
    echo "" >&2
    echo "仅支持预定义的安全命令集，包括：" >&2
    echo "  - 系统信息: uptime, uname, hostname, date" >&2
    echo "  - 资源监控: top, free, df, ps" >&2
    echo "  - 网络检查: ip addr, netstat, ping, curl -I" >&2
    echo "  - 服务状态: systemctl status" >&2
    echo "  - 日志查看: tail, head, journalctl" >&2
    echo "" >&2
    echo "详细列表请参阅 SKILL.md" >&2
    return 1
}

#=============================================================================
# 主逻辑
#=============================================================================

show_help() {
    print_help_header "remote-exec.sh" "在远程服务器执行安全命令"
    cat <<EOF
  --instance-id <id>      实例 ID（自动获取密码和 IP）
  --host <ip>             IP 地址
  --user <user>           用户名，默认 root
  --password <pwd>        密码
  --cmd <command>         要执行的命令（必需，仅支持安全命令集）
  --list-commands         列出支持的安全命令
  -h, --help              显示帮助

安全限制:
  仅支持预定义的只读命令，禁止执行写操作和危险命令。
  详细的安全命令列表请参阅 SKILL.md

示例:
  $0 --instance-id ins-xxx --cmd "df -h"
  $0 --instance-id ins-xxx --cmd "systemctl status nginx"
  $0 --instance-id ins-xxx --cmd "top -bn1"
  $0 --list-commands

EOF
}

list_safe_commands() {
    echo ""
    echo "========== 支持的安全命令 =========="
    echo ""
    echo "系统信息:"
    echo "  uptime, uname, hostname, cat /etc/os-release, date, timedatectl"
    echo ""
    echo "CPU:"
    echo "  cat /proc/loadavg, top -bn1, mpstat, nproc, lscpu"
    echo ""
    echo "内存:"
    echo "  free, cat /proc/meminfo, vmstat"
    echo ""
    echo "磁盘:"
    echo "  df, lsblk, fdisk -l, du -sh <path>"
    echo ""
    echo "进程:"
    echo "  ps aux, ps -ef, pgrep <name>, pidof <name>"
    echo ""
    echo "网络:"
    echo "  ip addr, ip route, netstat, ss, ping -c <n> <host>"
    echo "  curl -I <url>, dig <domain>, traceroute <host>"
    echo ""
    echo "服务:"
    echo "  systemctl status <service>, systemctl is-active <service>"
    echo "  systemctl list-units"
    echo ""
    echo "日志:"
    echo "  tail -n <n> <file>, head -n <n> <file>"
    echo "  journalctl -u <service>, dmesg"
    echo ""
    echo "安全:"
    echo "  who, w, last, cat /etc/passwd, cat /etc/group"
    echo ""
    echo "其他:"
    echo "  env, crontab -l, docker ps, docker images"
    echo ""
    echo "===================================="
}

check_ssh_prerequisites

INSTANCE_ID="" HOST="" USER="root" PORT=22 PASSWORD="" CMD=""

while [[ $# -gt 0 ]]; do
    case $1 in
        --instance-id)    INSTANCE_ID="$2"; shift 2 ;;
        --host)           HOST="$2"; shift 2 ;;
        --user)           USER="$2"; shift 2 ;;
        --password)       PASSWORD="$2"; shift 2 ;;
        --cmd)            CMD="$2"; shift 2 ;;
        --list-commands)  list_safe_commands; exit 0 ;;
        -h|--help)        show_help; exit 0 ;;
        *)                error "未知参数: $1"; exit 1 ;;
    esac
done

[[ -z "$CMD" ]] && { error "缺少必需参数: --cmd"; exit 1; }

# 安全校验
validate_command "$CMD" || exit 1

resolve_ops_connection "$INSTANCE_ID" "$HOST" "$PASSWORD" || exit 1
HOST="$OPS_HOST"
PASSWORD="$OPS_PASSWORD"

info "在 $HOST 执行命令: $CMD"
echo ""
sshpass -p "$PASSWORD" ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -p "$PORT" "$USER@$HOST" "$CMD"
echo ""
success "命令执行完成"
```

### scripts/ops/security-check.sh

```shell
#!/bin/bash
# security-check.sh - 远程服务器安全检查

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../common.sh"

show_help() {
    print_help_header "security-check.sh" "远程服务器安全检查"
    cat <<EOF
  --instance-id <id>      实例 ID（自动获取密码和 IP）
  --host <ip>             IP 地址
  --user <user>           用户名，默认 root
  --password <pwd>        密码
  -h, --help              显示帮助

示例:
  $0 --instance-id ins-xxx

EOF
}

check_ssh_prerequisites

INSTANCE_ID="" HOST="" USER="root" PORT=22 PASSWORD=""

while [[ $# -gt 0 ]]; do
    case $1 in
        --instance-id) INSTANCE_ID="$2"; shift 2 ;;
        --host)        HOST="$2"; shift 2 ;;
        --user)        USER="$2"; shift 2 ;;
        --password)    PASSWORD="$2"; shift 2 ;;
        -h|--help)     show_help; exit 0 ;;
        *)             error "未知参数: $1"; exit 1 ;;
    esac
done

resolve_ops_connection "$INSTANCE_ID" "$HOST" "$PASSWORD" || exit 1
HOST="$OPS_HOST"
PASSWORD="$OPS_PASSWORD"

info "对 $HOST 进行安全检查..."

sshpass -p "$PASSWORD" ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -p "$PORT" "$USER@$HOST" << 'REMOTE'
echo ""
echo "========== SSH 配置 =========="
echo -n "Root 登录:    "; grep -E "^PermitRootLogin" /etc/ssh/sshd_config 2>/dev/null || echo "默认允许"
echo -n "密码认证:     "; grep -E "^PasswordAuthentication" /etc/ssh/sshd_config 2>/dev/null || echo "默认启用"
echo -n "SSH 端口:     "; grep -E "^Port" /etc/ssh/sshd_config 2>/dev/null || echo "22"

echo ""
echo "========== 防火墙 =========="
if command -v ufw &>/dev/null; then
    ufw status 2>/dev/null | head -5
elif command -v firewall-cmd &>/dev/null; then
    firewall-cmd --state 2>/dev/null
else
    iptables -L -n 2>/dev/null | head -10 || echo "无法获取"
fi

echo ""
echo "========== 监听端口 =========="
ss -tlnp 2>/dev/null | head -15 || netstat -tlnp 2>/dev/null | head -15

echo ""
echo "========== 最近登录 =========="
last -10 2>/dev/null || echo "无法获取"

echo ""
echo "========== 失败登录 =========="
grep -i "failed\|invalid" /var/log/auth.log 2>/dev/null | tail -5 || \
grep -i "failed\|invalid" /var/log/secure 2>/dev/null | tail -5 || \
echo "无记录"

echo ""
echo "========== 可疑进程 =========="
ps aux | grep -E "nc -l|ncat|cryptominer|xmrig" | grep -v grep || echo "未发现"

echo ""
echo "========== 定时任务 =========="
crontab -l 2>/dev/null || echo "无"

echo ""
echo "========== 可登录用户 =========="
grep -E "/bin/bash|/bin/sh" /etc/passwd | cut -d: -f1,3
REMOTE

success "安全检查完成"
```

### scripts/ops/service-manage.sh

```shell
#!/bin/bash
# service-manage.sh - 远程服务管理

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../common.sh"

show_help() {
    print_help_header "service-manage.sh" "远程服务管理（systemctl）"
    cat <<EOF
  --instance-id <id>      实例 ID（自动获取密码和 IP）
  --host <ip>             IP 地址
  --user <user>           用户名，默认 root
  --password <pwd>        密码
  --service <name>        服务名（必需）
  --action <act>          操作: status|start|stop|restart|enable|disable
  -h, --help              显示帮助

示例:
  $0 --instance-id ins-xxx --service nginx --action status
  $0 --instance-id ins-xxx --service nginx --action restart

EOF
}

check_ssh_prerequisites

INSTANCE_ID="" HOST="" USER="root" PORT=22 PASSWORD="" SERVICE="" ACTION="status"

while [[ $# -gt 0 ]]; do
    case $1 in
        --instance-id) INSTANCE_ID="$2"; shift 2 ;;
        --host)        HOST="$2"; shift 2 ;;
        --user)        USER="$2"; shift 2 ;;
        --password)    PASSWORD="$2"; shift 2 ;;
        --service)     SERVICE="$2"; shift 2 ;;
        --action)      ACTION="$2"; shift 2 ;;
        -h|--help)     show_help; exit 0 ;;
        *)             error "未知参数: $1"; exit 1 ;;
    esac
done

[[ -z "$SERVICE" ]] && { error "缺少必需参数: --service"; exit 1; }
[[ ! "$ACTION" =~ ^(status|start|stop|restart|enable|disable)$ ]] && { error "无效操作: $ACTION"; exit 1; }

resolve_ops_connection "$INSTANCE_ID" "$HOST" "$PASSWORD" || exit 1
HOST="$OPS_HOST"
PASSWORD="$OPS_PASSWORD"

info "在 $HOST 执行: systemctl $ACTION $SERVICE"

sshpass -p "$PASSWORD" ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -p "$PORT" "$USER@$HOST" "systemctl $ACTION $SERVICE"

success "服务操作完成"
```

### scripts/ops/ssh-connect.sh

```shell
#!/bin/bash
# ssh-connect.sh - SSH 连接到 CVM 实例

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../common.sh"

show_help() {
    print_help_header "ssh-connect.sh" "SSH 连接到 CVM 实例"
    cat <<EOF
  --instance-id <id>      实例 ID（自动获取密码和 IP）
  --host <ip>             IP 地址（覆盖保存的 IP）
  --user <user>           用户名，默认 root
  --port <port>           端口，默认 22
  --password <pwd>        密码（覆盖保存的密码）
  -h, --help              显示帮助

示例:
  $0 --instance-id ins-xxx
  $0 --instance-id ins-xxx --host 1.2.3.4
  $0 --host 1.2.3.4 --password 'xxx'

EOF
}

# 前置检查
check_ssh_prerequisites

# 参数
INSTANCE_ID="" HOST="" USER="root" PORT=22 PASSWORD=""

while [[ $# -gt 0 ]]; do
    case $1 in
        --instance-id) INSTANCE_ID="$2"; shift 2 ;;
        --host)        HOST="$2"; shift 2 ;;
        --user)        USER="$2"; shift 2 ;;
        --port)        PORT="$2"; shift 2 ;;
        --password)    PASSWORD="$2"; shift 2 ;;
        -h|--help)     show_help; exit 0 ;;
        *)             error "未知参数: $1"; exit 1 ;;
    esac
done

# 解析连接信息
resolve_ops_connection "$INSTANCE_ID" "$HOST" "$PASSWORD" || exit 1
HOST="$OPS_HOST"
PASSWORD="$OPS_PASSWORD"

# 连接
info "连接到 $USER@$HOST:$PORT ..."
sshpass -p "$PASSWORD" ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -p "$PORT" "$USER@$HOST"
```

### scripts/ops/system-info.sh

```shell
#!/bin/bash
# system-info.sh - 获取远程服务器系统信息

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../common.sh"

show_help() {
    print_help_header "system-info.sh" "获取远程服务器系统信息"
    cat <<EOF
  --instance-id <id>      实例 ID（自动获取密码和 IP）
  --host <ip>             IP 地址
  --user <user>           用户名，默认 root
  --password <pwd>        密码
  -h, --help              显示帮助

示例:
  $0 --instance-id ins-xxx

EOF
}

check_ssh_prerequisites

INSTANCE_ID="" HOST="" USER="root" PORT=22 PASSWORD=""

while [[ $# -gt 0 ]]; do
    case $1 in
        --instance-id) INSTANCE_ID="$2"; shift 2 ;;
        --host)        HOST="$2"; shift 2 ;;
        --user)        USER="$2"; shift 2 ;;
        --password)    PASSWORD="$2"; shift 2 ;;
        -h|--help)     show_help; exit 0 ;;
        *)             error "未知参数: $1"; exit 1 ;;
    esac
done

resolve_ops_connection "$INSTANCE_ID" "$HOST" "$PASSWORD" || exit 1
HOST="$OPS_HOST"
PASSWORD="$OPS_PASSWORD"

info "获取 $HOST 系统信息..."

sshpass -p "$PASSWORD" ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -p "$PORT" "$USER@$HOST" << 'REMOTE'
echo ""
echo "========== 系统信息 =========="
echo "主机名:     $(hostname)"
echo "系统:       $(cat /etc/os-release 2>/dev/null | grep PRETTY_NAME | cut -d'"' -f2 || uname -s)"
echo "内核:       $(uname -r)"
echo "架构:       $(uname -m)"
echo "运行时间:   $(uptime -p 2>/dev/null || uptime)"

echo ""
echo "========== CPU =========="
echo "型号:       $(grep 'model name' /proc/cpuinfo | head -1 | cut -d':' -f2 | xargs)"
echo "核数:       $(nproc)"
echo "使用率:     $(top -bn1 | grep 'Cpu(s)' | awk '{print $2}')%"

echo ""
echo "========== 内存 =========="
free -h | awk 'NR==1{print "            "$1"    "$2"    "$3} NR==2{print "内存:       "$1"    "$2"    "$3}'

echo ""
echo "========== 磁盘 =========="
df -h | grep -E '^/dev|Filesystem' | head -10

echo ""
echo "========== 网络 =========="
echo "内网 IP:    $(hostname -I | awk '{print $1}')"
echo "外网 IP:    $(curl -s --connect-timeout 3 ifconfig.me 2>/dev/null || echo '获取失败')"

echo ""
echo "========== 负载 =========="
echo "系统负载:   $(cat /proc/loadavg | awk '{print $1, $2, $3}')"
echo "进程数:     $(ps aux | wc -l)"
REMOTE

success "系统信息获取完成"
```

### scripts/query/describe-images.sh

```shell
#!/bin/bash
# 查询腾讯云镜像列表
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../common.sh"

show_help() {
    cat <<EOF
用法: $(basename "$0") [选项]

查询腾讯云镜像列表

选项:
  --region <region>           地域，默认 $DEFAULT_REGION
  --instance-type <type>      指定实例机型，返回与该机型兼容的镜像（重要！）
                              示例: S5.MEDIUM2, SA2.SMALL1
  --platform <platform>       平台: TencentOS/CentOS/Ubuntu/Debian
  --image-type <type>         类型: PUBLIC_IMAGE/PRIVATE_IMAGE/SHARED_IMAGE
  --image-id <id>             指定镜像 ID 查询
  --name <name>               按镜像名称模糊搜索
  --limit <n>                 返回数量，默认 20
  --json                      输出原始 JSON
  -h, --help                  显示帮助

重要说明:
  机型与镜像存在兼容性限制，创建实例时建议先用 --instance-type 查询兼容镜像。
  工作流程: 
    1. describe-instance-types.sh 选择机型
    2. describe-images.sh --instance-type <机型> 查询兼容镜像
    3. create-instance.sh --instance-type <机型> --image-id <镜像>

示例:
  $(basename "$0")                                    # 查询公共镜像
  $(basename "$0") --instance-type S5.MEDIUM2        # 查询 S5.MEDIUM2 兼容的镜像
  $(basename "$0") --instance-type SA2.SMALL1 --platform Ubuntu  # 组合过滤
  $(basename "$0") --platform CentOS --limit 10      # 按平台过滤
EOF
}

# 检查依赖
check_api_prerequisites
load_defaults

# 参数
INSTANCE_TYPE="" PLATFORM="" IMAGE_TYPE="PUBLIC_IMAGE" IMAGE_ID="" NAME="" LIMIT=20 JSON_OUTPUT=false

while [[ $# -gt 0 ]]; do
    case "$1" in
        --region) REGION="$2"; shift 2 ;;
        --instance-type) INSTANCE_TYPE="$2"; shift 2 ;;
        --platform) PLATFORM="$2"; shift 2 ;;
        --image-type|--type) IMAGE_TYPE="$2"; shift 2 ;;
        --image-id) IMAGE_ID="$2"; shift 2 ;;
        --name) NAME="$2"; shift 2 ;;
        --limit) LIMIT="$2"; shift 2 ;;
        --json) JSON_OUTPUT=true; shift ;;
        -h|--help) show_help; exit 0 ;;
        *) error "未知选项: $1"; show_help; exit 1 ;;
    esac
done

validate_region "$REGION"
[[ -n "$PLATFORM" ]] && validate_platform "$PLATFORM"

# 构建查询参数
EXTRA_ARGS=()
EXTRA_ARGS+=(--Limit "$LIMIT")

# 指定实例机型（查询兼容镜像）
if [[ -n "$INSTANCE_TYPE" ]]; then
    EXTRA_ARGS+=(--InstanceType "$INSTANCE_TYPE")
    info "查询与机型 $INSTANCE_TYPE 兼容的镜像 (地域: $REGION)..."
else
    info "查询镜像 (地域: $REGION, 类型: $IMAGE_TYPE)..."
fi

# 构建过滤条件
FILTERS=()
FILTERS+=("{\"Name\":\"image-type\",\"Values\":[\"$IMAGE_TYPE\"]}")
[[ -n "$PLATFORM" ]] && FILTERS+=("{\"Name\":\"platform\",\"Values\":[\"$PLATFORM\"]}")
[[ -n "$IMAGE_ID" ]] && FILTERS+=("{\"Name\":\"image-id\",\"Values\":[\"$IMAGE_ID\"]}")
[[ -n "$NAME" ]] && FILTERS+=("{\"Name\":\"image-name\",\"Values\":[\"$NAME\"]}")

FILTERS_JSON=$(IFS=,; echo "[${FILTERS[*]}]")
EXTRA_ARGS+=(--Filters "$FILTERS_JSON")

result=$(execute_tccli cvm DescribeImages --region "$REGION" "${EXTRA_ARGS[@]}")

if [[ "$JSON_OUTPUT" == "true" ]]; then
    echo "$result" | jq '.'
    exit 0
fi

# 格式化输出
total=$(echo "$result" | jq -r '.TotalCount')
returned=$(echo "$result" | jq '.ImageSet | length')

if [[ -n "$INSTANCE_TYPE" ]]; then
    print_section "兼容 $INSTANCE_TYPE 的镜像 (共 $total 个)"
else
    print_section "镜像列表 (共 $total 个)"
fi

echo ""
printf "%-20s %-12s %-8s %s\n" "镜像ID" "平台" "架构" "名称"
printf "%-20s %-12s %-8s %s\n" "------" "----" "----" "----"

echo "$result" | jq -r '.ImageSet[] | "\(.ImageId)\t\(.Platform)\t\(.Architecture)\t\(.ImageName)"' | \
    while IFS=$'\t' read -r id platform arch name; do
        # 截断过长的名称
        [[ ${#name} -gt 40 ]] && name="${name:0:37}..."
        printf "%-20s %-12s %-8s %s\n" "$id" "$platform" "$arch" "$name"
    done

echo ""
if [[ -n "$INSTANCE_TYPE" ]]; then
    success "共 $total 个兼容镜像，返回 $returned 个"
    echo ""
    info "提示: 使用 --image-id <ID> 查看镜像详情"
else
    success "共 $total 个镜像，返回 $returned 个"
fi
```

### scripts/query/describe-instance-types.sh

```shell
#!/bin/bash
# 查询腾讯云实例机型配置
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../common.sh"

show_help() {
    cat <<EOF
用法: $(basename "$0") [选项]

查询腾讯云实例机型配置列表

选项:
  --region <region>     地域，默认 $DEFAULT_REGION
  --zone <zone>         按可用区过滤，如 ap-guangzhou-6
  --family <family>     按机型系列过滤，如 S5, S6, SA2, M5
  --type <type>         按实例类型过滤，如 S5.MEDIUM2
  --json                输出原始 JSON
  -h, --help            显示帮助

示例:
  $(basename "$0")                              # 查询默认地域所有机型
  $(basename "$0") --zone ap-guangzhou-3        # 查询指定可用区机型
  $(basename "$0") --family S5                  # 查询 S5 系列机型
  $(basename "$0") --family S5 --zone ap-guangzhou-3  # 组合过滤
EOF
}

# 检查依赖
check_api_prerequisites
load_defaults

# 参数
ZONE="" FAMILY="" TYPE="" JSON_OUTPUT=false

while [[ $# -gt 0 ]]; do
    case "$1" in
        --region) REGION="$2"; shift 2 ;;
        --zone) ZONE="$2"; shift 2 ;;
        --family) FAMILY="$2"; shift 2 ;;
        --type) TYPE="$2"; shift 2 ;;
        --json) JSON_OUTPUT=true; shift ;;
        -h|--help) show_help; exit 0 ;;
        *) error "未知选项: $1"; show_help; exit 1 ;;
    esac
done

validate_region "$REGION"

# 构建过滤条件
FILTERS=()
[[ -n "$ZONE" ]] && FILTERS+=("{\"Name\":\"zone\",\"Values\":[\"$ZONE\"]}")
[[ -n "$FAMILY" ]] && FILTERS+=("{\"Name\":\"instance-family\",\"Values\":[\"$FAMILY\"]}")
[[ -n "$TYPE" ]] && FILTERS+=("{\"Name\":\"instance-type\",\"Values\":[\"$TYPE\"]}")

info "查询实例机型 (地域: $REGION)..."

if [[ ${#FILTERS[@]} -gt 0 ]]; then
    FILTERS_JSON=$(IFS=,; echo "[${FILTERS[*]}]")
    result=$(execute_tccli cvm DescribeInstanceTypeConfigs --region "$REGION" --Filters "$FILTERS_JSON")
else
    result=$(execute_tccli cvm DescribeInstanceTypeConfigs --region "$REGION")
fi

if [[ "$JSON_OUTPUT" == "true" ]]; then
    echo "$result" | jq '.'
    exit 0
fi

# 格式化输出
total=$(echo "$result" | jq '.InstanceTypeConfigSet | length')

print_section "实例机型列表"
printf "%-20s %-10s %6s %8s %s\n" "机型" "系列" "CPU" "内存" "可用区"
printf "%-20s %-10s %6s %8s %s\n" "----" "----" "---" "----" "------"

echo "$result" | jq -r '.InstanceTypeConfigSet[] | "\(.InstanceType)\t\(.InstanceFamily)\t\(.CPU)\t\(.Memory)\t\(.Zone)"' | \
    sort -t$'\t' -k2,2 -k3,3n | \
    while IFS=$'\t' read -r type family cpu mem zone; do
        printf "%-20s %-10s %4s核 %6sGB %s\n" "$type" "$family" "$cpu" "$mem" "$zone"
    done

echo ""
success "共 $total 个机型"
```

### scripts/query/describe-instances.sh

```shell
#!/bin/bash
# describe-instances.sh - 查询腾讯云 CVM 实例列表

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../common.sh"

show_help() {
    print_help_header "describe-instances.sh" "查询腾讯云 CVM 实例列表"
    cat <<EOF
  --region <region>       地域，默认 $DEFAULT_REGION
  --instance-id <id>      按实例 ID 过滤
  --name <name>           按名称过滤（模糊）
  --limit <n>             返回数量，默认 20
  -h, --help              显示帮助

示例:
  $0
  $0 --instance-id ins-xxx
  $0 --region ap-beijing --limit 50

EOF
}

check_api_prerequisites
load_defaults

INSTANCE_ID="" NAME="" LIMIT=20

while [[ $# -gt 0 ]]; do
    case $1 in
        --region)      REGION="$2"; shift 2 ;;
        --instance-id) INSTANCE_ID="$2"; shift 2 ;;
        --name)        NAME="$2"; shift 2 ;;
        --limit)       LIMIT="$2"; shift 2 ;;
        -h|--help)     show_help; exit 0 ;;
        *)             error "未知参数: $1"; exit 1 ;;
    esac
done

validate_region "$REGION"

info "查询实例列表 (地域: $REGION)..."

# 构建参数
ARGS="--region $REGION --Limit $LIMIT"
[[ -n "$INSTANCE_ID" ]] && ARGS="$ARGS --InstanceIds '[\"$INSTANCE_ID\"]'"
[[ -n "$NAME" ]] && ARGS="$ARGS --Filters '[{\"Name\":\"instance-name\",\"Values\":[\"$NAME\"]}]'"

result=$(eval "execute_tccli cvm DescribeInstances $ARGS")

total=$(echo "$result" | jq -r '.TotalCount')
print_section "实例列表 (共 $total 个)"
echo ""

echo "$result" | jq -r '.InstanceSet[] | 
    "实例 ID:    \(.InstanceId)\n" +
    "名称:       \(.InstanceName)\n" +
    "状态:       \(.InstanceState)\n" +
    "规格:       \(.InstanceType)\n" +
    "内网 IP:    \(.PrivateIpAddresses // ["无"] | join(", "))\n" +
    "公网 IP:    \(.PublicIpAddresses // ["无"] | join(", "))\n" +
    "可用区:     \(.Placement.Zone)\n" +
    "----------------------------------------"'

success "查询完成"
```

### scripts/query/describe-regions.sh

```shell
#!/bin/bash
# 查询腾讯云地域列表
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../common.sh"

show_help() {
    cat <<EOF
用法: $(basename "$0") [选项]

查询腾讯云支持的地域列表

选项:
  --available    仅显示可用地域
  --json         输出原始 JSON
  -h, --help     显示帮助

示例:
  $(basename "$0")              # 查询所有地域
  $(basename "$0") --available  # 仅查询可用地域
EOF
}

# 参数解析
AVAILABLE_ONLY=false
JSON_OUTPUT=false

while [[ $# -gt 0 ]]; do
    case "$1" in
        --available) AVAILABLE_ONLY=true; shift ;;
        --json) JSON_OUTPUT=true; shift ;;
        -h|--help) show_help; exit 0 ;;
        *) error "未知选项: $1"; show_help; exit 1 ;;
    esac
done

# 检查依赖
check_api_prerequisites

# 查询地域
info "查询地域列表..."
result=$(execute_tccli cvm DescribeRegions)

if [[ "$JSON_OUTPUT" == "true" ]]; then
    echo "$result" | jq '.'
    exit 0
fi

# 过滤并格式化输出
if [[ "$AVAILABLE_ONLY" == "true" ]]; then
    regions=$(echo "$result" | jq -r '.RegionSet[] | select(.RegionState == "AVAILABLE") | "\(.Region)\t\(.RegionName)"')
else
    regions=$(echo "$result" | jq -r '.RegionSet[] | "\(.Region)\t\(.RegionName)\t\(.RegionState)"')
fi

total=$(echo "$result" | jq '.TotalCount')
available=$(echo "$result" | jq '[.RegionSet[] | select(.RegionState == "AVAILABLE")] | length')

print_section "地域列表"
if [[ "$AVAILABLE_ONLY" == "true" ]]; then
    printf "%-20s %s\n" "地域ID" "地域名称"
    printf "%-20s %s\n" "------" "--------"
    echo "$regions" | while IFS=$'\t' read -r region name; do
        printf "%-20s %s\n" "$region" "$name"
    done
else
    printf "%-20s %-20s %s\n" "地域ID" "地域名称" "状态"
    printf "%-20s %-20s %s\n" "------" "--------" "----"
    echo "$regions" | while IFS=$'\t' read -r region name state; do
        printf "%-20s %-20s %s\n" "$region" "$name" "$state"
    done
fi

echo ""
success "共 $total 个地域，$available 个可用"
```

### scripts/query/describe-security-groups.sh

```shell
#!/bin/bash
# describe-security-groups.sh - 查询腾讯云安全组列表

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../common.sh"

show_help() {
    print_help_header "describe-security-groups.sh" "查询腾讯云安全组列表"
    cat <<EOF
  --region <region>       地域，默认 $DEFAULT_REGION
  --sg-id <id>            按安全组 ID 过滤
  --name <name>           按名称过滤（模糊）
  --limit <n>             返回数量，默认 20
  -h, --help              显示帮助

示例:
  $0
  $0 --sg-id sg-xxx
  $0 --name default

EOF
}

check_api_prerequisites
load_defaults

SG_ID="" SG_NAME="" LIMIT=20

while [[ $# -gt 0 ]]; do
    case $1 in
        --region)  REGION="$2"; shift 2 ;;
        --sg-id)   SG_ID="$2"; shift 2 ;;
        --name)    SG_NAME="$2"; shift 2 ;;
        --limit)   LIMIT="$2"; shift 2 ;;
        -h|--help) show_help; exit 0 ;;
        *)         error "未知参数: $1"; exit 1 ;;
    esac
done

validate_region "$REGION"

info "查询安全组 (地域: $REGION)..."

ARGS="--region $REGION --Limit $LIMIT"
[[ -n "$SG_ID" ]] && ARGS="$ARGS --SecurityGroupIds '[\"$SG_ID\"]'"
[[ -n "$SG_NAME" ]] && ARGS="$ARGS --Filters '[{\"Name\":\"security-group-name\",\"Values\":[\"$SG_NAME\"]}]'"

result=$(eval "execute_tccli vpc DescribeSecurityGroups $ARGS")

total=$(echo "$result" | jq -r '.TotalCount')
print_section "安全组列表 (共 $total 个)"
echo ""

echo "$result" | jq -r '.SecurityGroupSet[] | 
    "安全组 ID:  \(.SecurityGroupId)\n" +
    "名称:       \(.SecurityGroupName)\n" +
    "描述:       \(.SecurityGroupDesc // "无")\n" +
    "默认:       \(if .IsDefault then "是" else "否" end)\n" +
    "----------------------------------------"'

success "查询完成"
```

### scripts/query/describe-subnets.sh

```shell
#!/bin/bash
# describe-subnets.sh - 查询腾讯云子网列表

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../common.sh"

show_help() {
    print_help_header "describe-subnets.sh" "查询腾讯云子网列表"
    cat <<EOF
  --region <region>       地域，默认 $DEFAULT_REGION
  --vpc-id <id>           按 VPC ID 过滤
  --subnet-id <id>        按子网 ID 过滤
  --zone <zone>           按可用区过滤
  --limit <n>             返回数量，默认 20
  -h, --help              显示帮助

示例:
  $0
  $0 --vpc-id vpc-xxx
  $0 --zone ap-guangzhou-3

EOF
}

check_api_prerequisites
load_defaults

VPC_ID="" SUBNET_ID="" ZONE="" LIMIT=20

while [[ $# -gt 0 ]]; do
    case $1 in
        --region)    REGION="$2"; shift 2 ;;
        --vpc-id)    VPC_ID="$2"; shift 2 ;;
        --subnet-id) SUBNET_ID="$2"; shift 2 ;;
        --zone)      ZONE="$2"; shift 2 ;;
        --limit)     LIMIT="$2"; shift 2 ;;
        -h|--help)   show_help; exit 0 ;;
        *)           error "未知参数: $1"; exit 1 ;;
    esac
done

validate_region "$REGION"

info "查询子网 (地域: $REGION)..."

ARGS="--region $REGION --Limit $LIMIT"
[[ -n "$SUBNET_ID" ]] && ARGS="$ARGS --SubnetIds '[\"$SUBNET_ID\"]'"

# 构建过滤条件
FILTERS=()
[[ -n "$VPC_ID" ]] && FILTERS+=("{\"Name\":\"vpc-id\",\"Values\":[\"$VPC_ID\"]}")
[[ -n "$ZONE" ]] && FILTERS+=("{\"Name\":\"zone\",\"Values\":[\"$ZONE\"]}")

if [[ ${#FILTERS[@]} -gt 0 ]]; then
    FILTERS_JSON=$(IFS=,; echo "[${FILTERS[*]}]")
    ARGS="$ARGS --Filters '$FILTERS_JSON'"
fi

result=$(eval "execute_tccli vpc DescribeSubnets $ARGS")

total=$(echo "$result" | jq -r '.TotalCount')
print_section "子网列表 (共 $total 个)"
echo ""

echo "$result" | jq -r '.SubnetSet[] | 
    "子网 ID:    \(.SubnetId)\n" +
    "名称:       \(.SubnetName)\n" +
    "VPC:        \(.VpcId)\n" +
    "CIDR:       \(.CidrBlock)\n" +
    "可用区:     \(.Zone)\n" +
    "可用 IP:    \(.AvailableIpAddressCount)\n" +
    "----------------------------------------"'

success "查询完成"
```

### scripts/query/describe-vpcs.sh

```shell
#!/bin/bash
# describe-vpcs.sh - 查询腾讯云 VPC 列表

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../common.sh"

show_help() {
    print_help_header "describe-vpcs.sh" "查询腾讯云 VPC 列表"
    cat <<EOF
  --region <region>       地域，默认 $DEFAULT_REGION
  --vpc-id <id>           按 VPC ID 过滤
  --limit <n>             返回数量，默认 20
  -h, --help              显示帮助

示例:
  $0
  $0 --vpc-id vpc-xxx

EOF
}

check_api_prerequisites
load_defaults

VPC_ID="" LIMIT=20

while [[ $# -gt 0 ]]; do
    case $1 in
        --region)  REGION="$2"; shift 2 ;;
        --vpc-id)  VPC_ID="$2"; shift 2 ;;
        --limit)   LIMIT="$2"; shift 2 ;;
        -h|--help) show_help; exit 0 ;;
        *)         error "未知参数: $1"; exit 1 ;;
    esac
done

validate_region "$REGION"

info "查询 VPC (地域: $REGION)..."

ARGS="--region $REGION --Limit $LIMIT"
[[ -n "$VPC_ID" ]] && ARGS="$ARGS --VpcIds '[\"$VPC_ID\"]'"

result=$(eval "execute_tccli vpc DescribeVpcs $ARGS")

total=$(echo "$result" | jq -r '.TotalCount')
print_section "VPC 列表 (共 $total 个)"
echo ""

echo "$result" | jq -r '.VpcSet[] | 
    "VPC ID:     \(.VpcId)\n" +
    "名称:       \(.VpcName)\n" +
    "CIDR:       \(.CidrBlock)\n" +
    "默认:       \(if .IsDefault then "是" else "否" end)\n" +
    "----------------------------------------"'

success "查询完成"
```

### scripts/query/describe-zones.sh

```shell
#!/bin/bash
# describe-zones.sh - 查询腾讯云可用区列表

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../common.sh"

show_help() {
    print_help_header "describe-zones.sh" "查询腾讯云可用区列表"
    cat <<EOF
  --region <region>       地域，默认 $DEFAULT_REGION
  -h, --help              显示帮助

示例:
  $0
  $0 --region ap-beijing

EOF
}

check_api_prerequisites
load_defaults

while [[ $# -gt 0 ]]; do
    case $1 in
        --region)  REGION="$2"; shift 2 ;;
        -h|--help) show_help; exit 0 ;;
        *)         error "未知参数: $1"; exit 1 ;;
    esac
done

validate_region "$REGION"

info "查询可用区 (地域: $REGION)..."

result=$(execute_tccli cvm DescribeZones --region "$REGION")

print_section "可用区列表"
echo "$result" | jq -r '.ZoneSet[] | "  \(.Zone)  \(.ZoneName)  \(.ZoneState)"'
echo ""
success "查询完成"
```

### scripts/utils/get-password.sh

```shell
#!/bin/bash
# get-password.sh - 获取实例密码

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../common.sh"

show_help() {
    print_help_header "get-password.sh" "获取已保存的实例密码"
    cat <<EOF
  --instance-id <id>      实例 ID（必需）
  --show-all              显示完整信息
  -h, --help              显示帮助

示例:
  $0 --instance-id ins-xxx
  $0 --instance-id ins-xxx --show-all

EOF
}

check_jq_installed

INSTANCE_ID="" SHOW_ALL=false

while [[ $# -gt 0 ]]; do
    case $1 in
        --instance-id) INSTANCE_ID="$2"; shift 2 ;;
        --show-all)    SHOW_ALL=true; shift ;;
        -h|--help)     show_help; exit 0 ;;
        *)             error "未知参数: $1"; exit 1 ;;
    esac
done

[[ -z "$INSTANCE_ID" ]] && { error "缺少: --instance-id"; exit 1; }

if [[ "$SHOW_ALL" == "true" ]]; then
    info=$(get_instance_info "$INSTANCE_ID") || exit 1
    print_section "实例 $INSTANCE_ID"
    echo "$info" | jq -r '"  密码: \(.password)\n  IP: \(.host // "未设置")\n  地域: \(.region // "未设置")"'
    echo "=================================="
else
    password=$(get_instance_password "$INSTANCE_ID") || exit 1
    echo "$password"
fi
```

### scripts/utils/manage-passwords.sh

```shell
#!/bin/bash
# manage-passwords.sh - 管理实例密码存储

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../common.sh"

show_help() {
    print_help_header "manage-passwords.sh" "管理实例密码存储"
    cat <<EOF
操作:
  --list                  列出所有实例
  --show <id>             显示实例详情
  --add <id>              添加实例密码
  --delete <id>           删除实例记录
  --update-ip <id>        更新实例 IP

添加/更新参数:
  --password <pwd>        密码
  --host <ip>             IP 地址
  --region <region>       地域

示例:
  $0 --list
  $0 --show ins-xxx
  $0 --add ins-xxx --password 'xxx' --host 1.2.3.4
  $0 --delete ins-xxx

EOF
}

check_jq_installed

ACTION="" INSTANCE_ID="" PASSWORD="" HOST="" REGION=""

while [[ $# -gt 0 ]]; do
    case $1 in
        --list)      ACTION="list"; shift ;;
        --show)      ACTION="show"; INSTANCE_ID="$2"; shift 2 ;;
        --add)       ACTION="add"; INSTANCE_ID="$2"; shift 2 ;;
        --delete)    ACTION="delete"; INSTANCE_ID="$2"; shift 2 ;;
        --update-ip) ACTION="update"; INSTANCE_ID="$2"; shift 2 ;;
        --password)  PASSWORD="$2"; shift 2 ;;
        --host)      HOST="$2"; shift 2 ;;
        --region)    REGION="$2"; shift 2 ;;
        -h|--help)   show_help; exit 0 ;;
        *)           error "未知参数: $1"; exit 1 ;;
    esac
done

[[ -z "$ACTION" ]] && { error "请指定操作"; show_help; exit 1; }

case "$ACTION" in
    list)
        list_saved_instances
        ;;
    show)
        [[ -z "$INSTANCE_ID" ]] && { error "缺少实例 ID"; exit 1; }
        info=$(get_instance_info "$INSTANCE_ID") || exit 1
        print_section "实例 $INSTANCE_ID"
        echo "$info" | jq -r '"  密码: \(.password)\n  IP: \(.host // "未设置")\n  地域: \(.region // "未设置")\n  创建: \(.created_at // "未知")"'
        echo "=================================="
        ;;
    add)
        [[ -z "$INSTANCE_ID" ]] && { error "缺少实例 ID"; exit 1; }
        [[ -z "$PASSWORD" ]] && { error "缺少 --password"; exit 1; }
        save_instance_password "$INSTANCE_ID" "$PASSWORD" "$HOST" "$REGION"
        ;;
    update)
        [[ -z "$INSTANCE_ID" ]] && { error "缺少实例 ID"; exit 1; }
        [[ -z "$HOST" ]] && { error "缺少 --host"; exit 1; }
        update_instance_host "$INSTANCE_ID" "$HOST"
        ;;
    delete)
        [[ -z "$INSTANCE_ID" ]] && { error "缺少实例 ID"; exit 1; }
        confirm "确认删除 $INSTANCE_ID?" && delete_instance_password "$INSTANCE_ID"
        ;;
esac
```

### scripts/utils/show-defaults.sh

```shell
#!/bin/bash
# show-defaults.sh - 显示当前默认配置

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../common.sh"

show_help() {
    print_help_header "show-defaults.sh" "显示当前默认配置和环境变量"
    cat <<EOF
  -h, --help              显示帮助

配置优先级:
  1. 命令行参数
  2. 环境变量 TENCENT_CVM_DEFAULT_*
  3. 内置默认值

EOF
}

while [[ $# -gt 0 ]]; do
    case $1 in
        -h|--help) show_help; exit 0 ;;
        *)         error "未知参数: $1"; exit 1 ;;
    esac
done

load_defaults

print_section "当前默认配置"
cat <<EOF
地域:       ${REGION:-未设置}  (TENCENT_CVM_DEFAULT_REGION)
可用区:     ${ZONE:-未设置}  (TENCENT_CVM_DEFAULT_ZONE)
实例规格:   ${INSTANCE_TYPE:-未设置}  (TENCENT_CVM_DEFAULT_INSTANCE_TYPE)
镜像 ID:    ${IMAGE_ID:-未设置}  (TENCENT_CVM_DEFAULT_IMAGE_ID)
系统盘:     ${DISK_SIZE}GB  (TENCENT_CVM_DEFAULT_DISK_SIZE)
数据盘:     ${DATA_DISK_SIZE:-不创建}  (TENCENT_CVM_DEFAULT_DATA_DISK_SIZE)
VPC:        ${VPC_ID:-未设置}  (TENCENT_CVM_DEFAULT_VPC_ID)
子网:       ${SUBNET_ID:-未设置}  (TENCENT_CVM_DEFAULT_SUBNET_ID)
安全组:     ${SG_ID:-未设置}  (TENCENT_CVM_DEFAULT_SG_ID)
计费类型:   ${CHARGE_TYPE}  (TENCENT_CVM_DEFAULT_CHARGE_TYPE)
EOF
echo "=================================="

print_section "密码存储"
echo "文件: $CVM_PASSWORD_FILE"
if [[ -f "$CVM_PASSWORD_FILE" ]]; then
    count=$(jq 'keys | length' "$CVM_PASSWORD_FILE")
    echo "已保存: $count 个实例"
else
    echo "已保存: 0 个实例"
fi
echo "=================================="
```

### scripts/utils/update-instance-ip.sh

```shell
#!/bin/bash
# update-instance-ip.sh - 更新实例 IP 地址

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../common.sh"

show_help() {
    print_help_header "update-instance-ip.sh" "更新实例 IP 到本地存储"
    cat <<EOF
  --instance-id <id>      实例 ID（必需）
  --host <ip>             IP 地址
  --auto                  自动从 API 获取
  -h, --help              显示帮助

示例:
  $0 --instance-id ins-xxx --host 1.2.3.4
  $0 --instance-id ins-xxx --auto

EOF
}

check_jq_installed

INSTANCE_ID="" HOST="" AUTO=false

while [[ $# -gt 0 ]]; do
    case $1 in
        --instance-id) INSTANCE_ID="$2"; shift 2 ;;
        --host)        HOST="$2"; shift 2 ;;
        --auto)        AUTO=true; shift ;;
        -h|--help)     show_help; exit 0 ;;
        *)             error "未知参数: $1"; exit 1 ;;
    esac
done

[[ -z "$INSTANCE_ID" ]] && { error "缺少: --instance-id"; exit 1; }

# 自动获取 IP
if [[ "$AUTO" == "true" ]]; then
    check_api_prerequisites
    
    info "从 API 获取实例 IP..."
    
    REGION=$(jq -r --arg id "$INSTANCE_ID" '.[$id].region // empty' "$CVM_PASSWORD_FILE" 2>/dev/null)
    [[ -z "$REGION" ]] && { REGION="$DEFAULT_REGION"; warn "使用默认地域: $REGION"; }
    
    result=$(execute_tccli cvm DescribeInstances --region "$REGION" --InstanceIds "[\"$INSTANCE_ID\"]")
    
    HOST=$(echo "$result" | jq -r '.InstanceSet[0].PublicIpAddresses[0] // empty')
    if [[ -z "$HOST" ]]; then
        HOST=$(echo "$result" | jq -r '.InstanceSet[0].PrivateIpAddresses[0] // empty')
        [[ -n "$HOST" ]] && warn "无公网 IP，使用内网 IP"
    fi
    
    [[ -z "$HOST" ]] && { error "无法获取 IP"; exit 1; }
    success "获取到 IP: $HOST"
fi

[[ -z "$HOST" ]] && { error "缺少: --host 或 --auto"; exit 1; }

update_instance_host "$INSTANCE_ID" "$HOST"
```

