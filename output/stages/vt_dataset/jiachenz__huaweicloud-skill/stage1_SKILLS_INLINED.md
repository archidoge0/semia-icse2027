---
name: huaweicloud
description: 华为云架构设计与资源开通。当用户需要设计云架构、推荐华为云服务配置、估算成本、或生成 Terraform 模板时使用此 skill。触发场景：(1) 描述业务需求寻求架构建议，(2) 需要华为云资源配置清单，(3) 需要成本预估，(4) 需要生成 Terraform 模板。
---

# 华为云架构设计与资源开通

帮助用户从业务需求出发，设计华为云架构、推荐资源配置、估算成本，并生成可执行的 Terraform 模板。

## 工作流程

```
用户描述业务需求
       ↓
[1. 需求分析] 提取关键要素
       ↓
[2. 架构推荐] 匹配合适的架构模式
       ↓
[3. 资源清单] 生成详细配置
       ↓
[4. 成本预估] 调用价格计算
       ↓
[5. 生成模板] 输出 Terraform 代码
       ↓
[6. 用户确认] 等待确认后交付
```

---

## 1. 需求分析

从用户描述中提取关键要素：

| 要素 | 说明 | 示例 |
|------|------|------|
| 业务类型 | Web应用/微服务/大数据/AI | 电商网站、数据分析平台 |
| 规模 | 用户量/数据量/QPS | 日活10万、数据1TB |
| 可用性 | 是否需要高可用 | 单可用区/多可用区 |
| 安全合规 | 等保/数据加密 | 等保三级 |
| 预算 | 成本约束 | 月预算5000元 |

**输出：** 结构化的需求摘要

---

## 2. 架构推荐

根据需求匹配架构模式，参考 `references/architectures.md`。

**常见架构模式：**
- Web 应用架构（ECS + RDS + OBS + ELB）
- 微服务架构（CCE + RDS + Redis + ELB）
- 大数据架构（MRS + OBS + DWS）
- AI/ML 架构（ModelArts + OBS + RDS）

**输出：** 推荐的架构方案 + 架构图描述

---

## 3. 资源清单

根据架构方案，生成详细的资源配置，参考 `references/services.md`。

**清单格式：**

```markdown
## 资源配置清单

### 计算资源
| 资源类型 | 规格 | 数量 | 用途 |
|---------|------|------|------|
| ECS | c6.xlarge.4 | 2 | Web服务器 |

### 存储资源
| 资源类型 | 规格 | 容量 | 用途 |
|---------|------|------|------|
| OBS | 标准存储 | 500GB | 静态资源 |

### 网络资源
| 资源类型 | 规格 | 数量 | 用途 |
|---------|------|------|------|
| VPC | /16 | 1 | 主网络 |
| ELB | 共享型 | 1 | 负载均衡 |

### 数据库
| 资源类型 | 规格 | 版本 | 用途 |
|---------|------|------|------|
| RDS MySQL | rds.mysql.c6.large.2 | 8.0 | 主数据库 |
```

---

## 4. 成本预估

使用 `scripts/hwc-pricing.py` 计算月度成本。

**前提条件：**
- 环境变量 `HWC_ACCESS_KEY` 和 `HWC_SECRET_KEY` 已配置

**输出格式：**

```markdown
## 成本预估（月度）

| 资源 | 单价 | 数量 | 月费用 |
|------|------|------|--------|
| ECS c6.xlarge.4 | ¥800 | 2 | ¥1,600 |
| RDS MySQL | ¥1,200 | 1 | ¥1,200 |
| ... | ... | ... | ... |
| **合计** | | | **¥3,500** |

*价格仅供参考，以实际账单为准*
```

---

## 5. 生成 Terraform 模板

根据资源清单生成 Terraform 代码，参考 `references/terraform-providers.md` 和 `assets/terraform/` 模板。

**输出文件：**
- `main.tf` - 主配置（provider、变量）
- `vpc.tf` - 网络配置
- `compute.tf` - 计算资源
- `database.tf` - 数据库资源
- `storage.tf` - 存储资源
- `outputs.tf` - 输出变量

---

## 6. 用户确认

展示完整方案供用户确认：

1. 架构方案
2. 资源清单
3. 成本预估
4. Terraform 代码（或文件）

**确认后再交付最终文件。**

---

## 参考文档

按需加载以下文档：

- **产品目录**：`references/services.md` — 华为云产品规格与适用场景
- **架构模式**：`references/architectures.md` — 常见架构模式与最佳实践
- **Terraform**：`references/terraform-providers.md` — 华为云 Provider 使用指南
- **价格 API**：`references/pricing-api.md` — 价格计算接口文档

---

## 注意事项

- **AK/SK 安全**：不在模板中硬编码凭证，使用环境变量或 Terraform 变量
- **成本提示**：始终提醒用户价格仅供参考
- **合规检查**：涉及等保、数据安全时提醒用户确认合规要求
- **模板验证**：建议用户在执行前使用 `terraform plan` 验证

## [Additional Markdown]

### README.md

# 华为云架构设计 Skill

OpenClaw skill，用于华为云架构设计、资源配置、成本预估和 Terraform 模板生成。

## 功能

- **需求分析**：从业务描述提取关键要素
- **架构推荐**：匹配 Web/微服务/大数据/AI 等架构模式
- **资源清单**：生成详细资源配置
- **成本预估**：计算月度费用
- **Terraform 模板**：输出可执行的 TF 代码

## 安装

```bash
git clone https://github.com/jiachenz/huaweicloud-skill.git ~/.openclaw/skills/huaweicloud
```

重启 OpenClaw 或开始新会话即可使用。

## 使用

向 OpenClaw 描述你的需求，例如：

> "帮我设计一个日活 5 万的电商网站架构，部署在华为云"

## 目录结构

```
huaweicloud/
├── SKILL.md                 # 工作流程
├── references/              # 参考文档
│   ├── services.md          # 产品目录
│   ├── architectures.md     # 架构模式
│   ├── terraform-providers.md
│   └── pricing-api.md
├── scripts/                 # 工具脚本
│   └── hwc-pricing.py
└── assets/terraform/        # TF 模板
```

## License

MIT

### assets/terraform/compute.tf.md

# compute.tf - 计算资源模板

# 密钥对
resource "huaweicloud_compute_keypair" "main" {
  name       = "${local.project_name}-keypair"
  public_key = file(var.public_key_path)
}

# ECS 实例
resource "huaweicloud_compute_instance" "web" {
  count = var.web_instance_count

  name              = "${local.project_name}-web-${count.index + 1}"
  flavor_id         = var.web_instance_type
  image_id          = data.huaweicloud_images_image.web.id
  key_pair          = huaweicloud_compute_keypair.main.name
  availability_zone = var.availability_zones[count.index % length(var.availability_zones)]

  network {
    uuid = huaweicloud_vpc_subnet.public[count.index % length(var.availability_zones)].id
  }

  system_disk_type = "SSD"
  system_disk_size = var.web_root_volume_size

  dynamic "data_disks" {
    for_each = var.web_data_volume_size > 0 ? [1] : []
    content {
      type = "SSD"
      size = var.web_data_volume_size
    }
  }

  security_group_ids = [
    huaweicloud_networking_secgroup.web.id
  ]

  tags = merge(local.common_tags, {
    Role = "web"
  })

  user_data = var.web_user_data
}

# 数据镜像查询
data "huaweicloud_images_image" "web" {
  name        = var.image_name
  most_recent = true
}

# ELB 负载均衡
resource "huaweicloud_elb_loadbalancer" "web" {
  name         = "${local.project_name}-web-lb"
  vpc_id       = huaweicloud_vpc.main.id
  network_type = "ip"

  dynamic "availability_zone" {
    for_each = var.availability_zones
    content {
      name = availability_zone.value
    }
  }

  tags = local.common_tags
}

resource "huaweicloud_elb_listener" "http" {
  name            = "${local.project_name}-http"
  protocol        = "HTTP"
  protocol_port   = 80
  loadbalancer_id = huaweicloud_elb_loadbalancer.web.id
}

resource "huaweicloud_elb_listener" "https" {
  count = var.enable_https ? 1 : 0

  name                        = "${local.project_name}-https"
  protocol                    = "HTTPS"
  protocol_port               = 443
  loadbalancer_id             = huaweicloud_elb_loadbalancer.web.id
  default_tls_container_ref   = var.ssl_certificate_id
}

resource "huaweicloud_elb_pool" "web" {
  name            = "${local.project_name}-web-pool"
  protocol        = "HTTP"
  lb_method       = "ROUND_ROBIN"
  listener_id     = huaweicloud_elb_listener.http.id

  healthcheck {
    protocol    = "HTTP"
    port        = 80
    path        = var.health_check_path
    interval    = 10
    timeout     = 5
    max_retries = 3
  }
}

resource "huaweicloud_elb_member" "web" {
  count = var.web_instance_count

  pool_id       = huaweicloud_elb_pool.web.id
  subnet_id     = huaweicloud_vpc_subnet.public[count.index % length(var.availability_zones)].id
  address       = huaweicloud_compute_instance.web[count.index].access_ip_v4
  protocol_port = 80
}

# EIP
resource "huaweicloud_vpc_eip" "web" {
  publicip {
    type = "5_bgp"
  }
  bandwidth {
    name        = "${local.project_name}-web-bandwidth"
    size        = var.web_bandwidth
    share_type  = "PER"
    charge_mode = "traffic"
  }
}

resource "huaweicloud_vpc_eip_associate" "web" {
  public_ip  = huaweicloud_vpc_eip.web.address
  network_id = huaweicloud_elb_loadbalancer.web.vip_subnet_id
}

### assets/terraform/database.tf.md

# database.tf - 数据库资源模板

# RDS MySQL
resource "huaweicloud_rds_instance" "mysql" {
  name              = "${local.project_name}-mysql"
  flavor            = var.db_instance_type
  availability_zone = var.db_ha_enabled ? join(",", var.availability_zones) : var.availability_zones[0]

  vpc_id            = huaweicloud_vpc.main.id
  subnet_id         = huaweicloud_vpc_subnet.private[0].id
  security_group_id = huaweicloud_networking_secgroup.db.id

  db {
    type     = "MySQL"
    version  = var.db_version
    password = var.db_password
  }

  volume {
    type = "SSD"
    size = var.db_storage_size
  }

  backup_strategy {
    start_time = "03:00-04:00"
    keep_days  = var.db_backup_retention
  }

  parameters {
    name  = "max_connections"
    value = var.db_max_connections
  }

  tags = local.common_tags
}

# 只读实例（可选）
resource "huaweicloud_rds_read_replica_instance" "mysql" {
  count = var.db_read_replica_count

  name              = "${local.project_name}-mysql-read-${count.index + 1}"
  flavor            = var.db_read_replica_type
  primary_instance_id = huaweicloud_rds_instance.mysql.id
  availability_zone = var.availability_zones[(count.index + 1) % length(var.availability_zones)]

  volume {
    type = "SSD"
    size = var.db_storage_size
  }
}

# DCS Redis
resource "huaweicloud_dcs_instance" "redis" {
  name              = "${local.project_name}-redis"
  engine            = "Redis"
  engine_version    = var.redis_version
  capacity          = var.redis_capacity
  flavor            = var.redis_ha_enabled ? "redis.ha.xu1.large.r2.${var.redis_capacity}" : "redis.single.xu1.large.2"
  vpc_id            = huaweicloud_vpc.main.id
  subnet_id         = huaweicloud_vpc_subnet.private[0].id
  availability_zone = var.availability_zones[0]

  password          = var.redis_password

  backup_policy {
    backup_type = "auto"
    begin_at    = "02:00-03:00"
    period_type = "weekly"
    backup_at   = [1, 2, 3, 4, 5, 6, 7]
    save_days   = 7
  }

  tags = local.common_tags
}

# DDS MongoDB（可选）
resource "huaweicloud_dds_instance" "mongodb" {
  count = var.enable_mongodb ? 1 : 0

  name              = "${local.project_name}-mongodb"
  region            = var.region
  availability_zone = join(",", var.availability_zones)

  vpc_id  = huaweicloud_vpc.main.id
  subnet_id = huaweicloud_vpc_subnet.private[0].id

  flavor {
    type     = var.mongodb_cluster_type
    num      = var.mongodb_node_count
    storage  = "ULTRAHIGH"
    size     = var.mongodb_storage_size
  }

  password = var.mongodb_password

  tags = local.common_tags
}

### assets/terraform/main.tf.md

# main.tf - 主配置模板

terraform {
  required_providers {
    huaweicloud = {
      source  = "huaweicloud/huaweicloud"
      version = "~> 1.60.0"
    }
  }

  # 远程状态存储（可选）
  # backend "obs" {
  #   bucket = "your-terraform-state"
  #   key    = "{{PROJECT_NAME}}/terraform.tfstate"
  #   region = "{{REGION}}"
  # }
}

provider "huaweicloud" {
  region = "{{REGION}}"

  # 使用环境变量或配置文件
  # HW_ACCESS_KEY
  # HW_SECRET_KEY
}

# 项目信息
locals {
  project_name = "{{PROJECT_NAME}}"
  environment  = "{{ENVIRONMENT}}"
  common_tags = {
    Project     = local.project_name
    Environment = local.environment
    ManagedBy   = "terraform"
  }
}

### assets/terraform/outputs.tf.md

# outputs.tf - 输出变量

# ==================== 网络输出 ====================

output "vpc_id" {
  value       = huaweicloud_vpc.main.id
  description = "VPC ID"
}

output "vpc_cidr" {
  value       = huaweicloud_vpc.main.cidr
  description = "VPC 网段"
}

output "public_subnet_ids" {
  value       = huaweicloud_vpc_subnet.public[*].id
  description = "公有子网 ID 列表"
}

output "private_subnet_ids" {
  value       = huaweicloud_vpc_subnet.private[*].id
  description = "私有子网 ID 列表"
}

output "web_security_group_id" {
  value       = huaweicloud_networking_secgroup.web.id
  description = "Web 安全组 ID"
}

output "db_security_group_id" {
  value       = huaweicloud_networking_secgroup.db.id
  description = "数据库安全组 ID"
}

# ==================== 计算输出 ====================

output "web_instance_ids" {
  value       = huaweicloud_compute_instance.web[*].id
  description = "Web 服务器 ID 列表"
}

output "web_private_ips" {
  value       = huaweicloud_compute_instance.web[*].access_ip_v4
  description = "Web 服务器私有 IP"
}

output "load_balancer_id" {
  value       = huaweicloud_elb_loadbalancer.web.id
  description = "负载均衡器 ID"
}

output "load_balancer_public_ip" {
  value       = huaweicloud_vpc_eip.web.address
  description = "负载均衡器公网 IP"
}

output "load_balancer_http_listener_id" {
  value       = huaweicloud_elb_listener.http.id
  description = "HTTP 监听器 ID"
}

output "load_balancer_https_listener_id" {
  value       = var.enable_https ? huaweicloud_elb_listener.https[0].id : null
  description = "HTTPS 监听器 ID"
}

# ==================== 数据库输出 ====================

output "mysql_instance_id" {
  value       = huaweicloud_rds_instance.mysql.id
  description = "RDS MySQL 实例 ID"
}

output "mysql_private_ip" {
  value       = huaweicloud_rds_instance.mysql.private_ips
  description = "RDS MySQL 私有 IP"
}

output "mysql_port" {
  value       = 3306
  description = "MySQL 端口"
}

output "mysql_connection_string" {
  value       = "mysql://${huaweicloud_rds_instance.mysql.private_ips[0]}:3306"
  description = "MySQL 连接字符串"
}

output "redis_instance_id" {
  value       = huaweicloud_dcs_instance.redis.id
  description = "Redis 实例 ID"
}

output "redis_connection_string" {
  value       = "redis://${huaweicloud_dcs_instance.redis.ip}:${huaweicloud_dcs_instance.redis.port}"
  description = "Redis 连接字符串"
}

output "mongodb_connection_string" {
  value       = var.enable_mongodb ? "mongodb://${huaweicloud_dds_instance.mongodb[0].private_ips[0]}:8635" : null
  description = "MongoDB 连接字符串"
}

# ==================== 存储输出 ====================

output "static_bucket_name" {
  value       = huaweicloud_obs_bucket.static.bucket
  description = "静态资源 OBS 桶名"
}

output "static_bucket_url" {
  value       = "https://${huaweicloud_obs_bucket.static.bucket}.obs.${var.region}.myhuaweicloud.com"
  description = "静态资源 OBS URL"
}

output "data_bucket_name" {
  value       = var.enable_data_bucket ? huaweicloud_obs_bucket.data[0].bucket : null
  description = "数据 OBS 桶名"
}

output "sfs_share_id" {
  value       = var.enable_sfs ? huaweicloud_sfs_file_system.shared[0].id : null
  description = "SFS 文件系统 ID"
}

output "sfs_export_location" {
  value       = var.enable_sfs ? huaweicloud_sfs_file_system.shared[0].export_location : null
  description = "SFS 挂载路径"
}

# ==================== 备份输出 ====================

output "backup_vault_id" {
  value       = var.enable_backup ? huaweicloud_cbr_vault.ecs[0].id : null
  description = "CBR 备份库 ID"
}

# ==================== 连接信息摘要 ====================

output "connection_summary" {
  value = <<-EOT

    ========== 连接信息 ==========

    应用入口: http://${huaweicloud_vpc_eip.web.address}

    MySQL:
      Host: ${huaweicloud_rds_instance.mysql.private_ips[0]}
      Port: 3306
      User: root

    Redis:
      Host: ${huaweicloud_dcs_instance.redis.ip}
      Port: ${huaweicloud_dcs_instance.redis.port}

    OBS 静态资源:
      Bucket: ${huaweicloud_obs_bucket.static.bucket}
      URL: https://${huaweicloud_obs_bucket.static.bucket}.obs.${var.region}.myhuaweicloud.com

    ==============================
  EOT
  description = "连接信息摘要"
}

### assets/terraform/storage.tf.md

# storage.tf - 存储资源模板

# OBS 桶
resource "huaweicloud_obs_bucket" "static" {
  bucket        = "${local.project_name}-static-assets"
  storage_class = "STANDARD"
  acl           = "private"

  cors_rule {
    allowed_headers = ["*"]
    allowed_methods = ["GET", "HEAD", "PUT", "POST"]
    allowed_origins = var.cors_origins
    expose_headers  = ["ETag", "x-obs-request-id"]
    max_age_seconds = 3600
  }

  lifecycle_rule {
    id      = "archive-old-files"
    enabled = var.enable_obs_lifecycle

    expiration {
      days = var.obs_expiration_days
    }

    noncurrent_version_expiration {
      days = 30
    }
  }

  tags = local.common_tags
}

# OBS 数据桶（备份/日志）
resource "huaweicloud_obs_bucket" "data" {
  count = var.enable_data_bucket ? 1 : 0

  bucket        = "${local.project_name}-data"
  storage_class = "STANDARD"
  acl           = "private"

  versioning = true

  lifecycle_rule {
    id      = "archive-old-backups"
    enabled = true

    transition {
      days          = 30
      storage_class = "WARM"
    }

    transition {
      days          = 90
      storage_class = "COLD"
    }

    expiration {
      days = 365
    }
  }

  tags = local.common_tags
}

# EVS 数据盘（单独创建）
resource "huaweicloud_evs_volume" "data" {
  count = var.standalone_data_disk ? 1 : 0

  name              = "${local.project_name}-data-disk"
  volume_type       = var.data_disk_type
  size              = var.data_disk_size
  availability_zone = var.availability_zones[0]

  tags = local.common_tags
}

# SFS 文件系统（可选）
resource "huaweicloud_sfs_file_system" "shared" {
  count = var.enable_sfs ? 1 : 0

  name        = "${local.project_name}-shared"
  size        = var.sfs_size
  share_proto = "NFS"
  description = "Shared file system for ${local.project_name}"

  tags = local.common_tags
}

# SFS 访问规则
resource "huaweicloud_sfs_share_access_rule" "main" {
  count = var.enable_sfs ? 1 : 0

  sfs_id          = huaweicloud_sfs_file_system.shared[0].id
  access_type     = "cert"
  access_to       = huaweicloud_vpc.main.id
  access_level    = "rw"
}

# CBR 备份库
resource "huaweicloud_cbr_vault" "ecs" {
  count = var.enable_backup ? 1 : 0

  name = "${local.project_name}-ecs-backup"
  type = "server"

  billing {
    charging_mode = "post_paid"
    console_url   = ""
  }

  dynamic "resources" {
    for_each = huaweicloud_compute_instance.web
    content {
      server_id = resources.value.id
    }
  }
}

resource "huaweicloud_cbr_policy" "daily" {
  count = var.enable_backup ? 1 : 0

  name        = "${local.project_name}-daily-backup"
  type        = "backup"
  time_period = "timezone:UTC+08:00"

  pattern = [
    "FREQ=DAILY;INTERVAL=1;BYHOUR=02;BYMINUTE=00"
  ]
}

resource "huaweicloud_cbr_vault_policy" "ecs" {
  count = var.enable_backup ? 1 : 0

  vault_id  = huaweicloud_cbr_vault.ecs[0].id
  policy_id = huaweicloud_cbr_policy.daily[0].id
}

### assets/terraform/variables.tf.md

# variables.tf - 变量定义

# ==================== 基础配置 ====================

variable "region" {
  type        = string
  default     = "cn-north-4"
  description = "华为云区域"
}

variable "project_name" {
  type        = string
  description = "项目名称"
}

variable "environment" {
  type        = string
  default     = "production"
  description = "环境标识"
}

variable "availability_zones" {
  type        = list(string)
  default     = ["cn-north-4a", "cn-north-4b"]
  description = "可用区列表"
}

# ==================== 网络配置 ====================

variable "vpc_cidr" {
  type        = string
  default     = "10.0.0.0/16"
  description = "VPC 网段"
}

variable "enable_nat_gateway" {
  type        = bool
  default     = true
  description = "是否创建 NAT 网关"
}

variable "nat_bandwidth" {
  type        = number
  default     = 10
  description = "NAT 网关带宽 (Mbps)"
}

# ==================== 计算配置 ====================

variable "web_instance_count" {
  type        = number
  default     = 2
  description = "Web 服务器数量"
}

variable "web_instance_type" {
  type        = string
  default     = "s6.xlarge.2"
  description = "Web 服务器规格"
}

variable "web_root_volume_size" {
  type        = number
  default     = 50
  description = "系统盘大小 (GB)"
}

variable "web_data_volume_size" {
  type        = number
  default     = 100
  description = "数据盘大小 (GB)，0 表示不创建"
}

variable "web_bandwidth" {
  type        = number
  default     = 10
  description = "公网带宽 (Mbps)"
}

variable "web_user_data" {
  type        = string
  default     = ""
  description = "用户数据脚本"
}

variable "image_name" {
  type        = string
  default     = "CentOS 7.6 64bit"
  description = "镜像名称"
}

variable "public_key_path" {
  type        = string
  default     = "~/.ssh/id_rsa.pub"
  description = "SSH 公钥路径"
}

variable "enable_https" {
  type        = bool
  default     = false
  description = "是否启用 HTTPS"
}

variable "ssl_certificate_id" {
  type        = string
  default     = ""
  description = "SSL 证书 ID"
}

variable "health_check_path" {
  type        = string
  default     = "/health"
  description = "健康检查路径"
}

# ==================== 数据库配置 ====================

variable "db_instance_type" {
  type        = string
  default     = "rds.mysql.c6.xlarge.2.ha"
  description = "RDS 实例规格"
}

variable "db_version" {
  type        = string
  default     = "8.0"
  description = "MySQL 版本"
}

variable "db_password" {
  type        = string
  sensitive   = true
  description = "数据库密码"
}

variable "db_storage_size" {
  type        = number
  default     = 100
  description = "数据库存储大小 (GB)"
}

variable "db_backup_retention" {
  type        = number
  default     = 7
  description = "备份保留天数"
}

variable "db_max_connections" {
  type        = string
  default     = "2000"
  description = "最大连接数"
}

variable "db_ha_enabled" {
  type        = bool
  default     = true
  description = "是否启用高可用"
}

variable "db_read_replica_count" {
  type        = number
  default     = 0
  description = "只读实例数量"
}

variable "db_read_replica_type" {
  type        = string
  default     = "rds.mysql.c6.large.2"
  description = "只读实例规格"
}

# Redis 配置
variable "redis_version" {
  type        = string
  default     = "6.0"
  description = "Redis 版本"
}

variable "redis_capacity" {
  type        = number
  default     = 4
  description = "Redis 容量 (GB)"
}

variable "redis_password" {
  type        = string
  sensitive   = true
  description = "Redis 密码"
}

variable "redis_ha_enabled" {
  type        = bool
  default     = true
  description = "是否启用 Redis 高可用"
}

# MongoDB 配置
variable "enable_mongodb" {
  type        = bool
  default     = false
  description = "是否启用 MongoDB"
}

variable "mongodb_cluster_type" {
  type        = string
  default     = "ReplicaSet"
  description = "MongoDB 集群类型"
}

variable "mongodb_node_count" {
  type        = number
  default     = 3
  description = "MongoDB 节点数量"
}

variable "mongodb_storage_size" {
  type        = number
  default     = 100
  description = "MongoDB 存储大小 (GB)"
}

variable "mongodb_password" {
  type        = string
  sensitive   = true
  default     = ""
  description = "MongoDB 密码"
}

# ==================== 存储配置 ====================

variable "enable_data_bucket" {
  type        = bool
  default     = false
  description = "是否创建数据 OBS 桶"
}

variable "enable_obs_lifecycle" {
  type        = bool
  default     = true
  description = "是否启用 OBS 生命周期"
}

variable "obs_expiration_days" {
  type        = number
  default     = 365
  description = "OBS 对象过期天数"
}

variable "cors_origins" {
  type        = list(string)
  default     = ["*"]
  description = "CORS 允许的来源"
}

variable "standalone_data_disk" {
  type        = bool
  default     = false
  description = "是否创建独立数据盘"
}

variable "data_disk_type" {
  type        = string
  default     = "SSD"
  description = "数据盘类型"
}

variable "data_disk_size" {
  type        = number
  default     = 500
  description = "数据盘大小 (GB)"
}

variable "enable_sfs" {
  type        = bool
  default     = false
  description = "是否启用 SFS 文件系统"
}

variable "sfs_size" {
  type        = number
  default     = 500
  description = "SFS 容量 (GB)"
}

variable "enable_backup" {
  type        = bool
  default     = true
  description = "是否启用备份"
}

### assets/terraform/vpc.tf.md

# vpc.tf - 网络配置模板

# VPC
resource "huaweicloud_vpc" "main" {
  name = "${local.project_name}-vpc"
  cidr = "{{VPC_CIDR}}"

  tags = local.common_tags
}

# 公有子网
resource "huaweicloud_vpc_subnet" "public" {
  count = length(var.availability_zones)

  name              = "${local.project_name}-public-${count.index + 1}"
  vpc_id            = huaweicloud_vpc.main.id
  cidr              = cidrsubnet(var.vpc_cidr, 8, count.index)
  gateway_ip        = cidrhost(cidrsubnet(var.vpc_cidr, 8, count.index), 1)
  availability_zone = var.availability_zones[count.index]

  tags = local.common_tags
}

# 私有子网
resource "huaweicloud_vpc_subnet" "private" {
  count = length(var.availability_zones)

  name              = "${local.project_name}-private-${count.index + 1}"
  vpc_id            = huaweicloud_vpc.main.id
  cidr              = cidrsubnet(var.vpc_cidr, 8, count.index + 10)
  gateway_ip        = cidrhost(cidrsubnet(var.vpc_cidr, 8, count.index + 10), 1)
  availability_zone = var.availability_zones[count.index]

  tags = local.common_tags
}

# Web 安全组
resource "huaweicloud_networking_secgroup" "web" {
  name        = "${local.project_name}-web-sg"
  description = "Security group for web servers"
}

resource "huaweicloud_networking_secgroup_rule" "web_http" {
  direction         = "ingress"
  ethertype         = "IPv4"
  protocol          = "tcp"
  port_range_min    = 80
  port_range_max    = 80
  remote_ip_prefix  = "0.0.0.0/0"
  security_group_id = huaweicloud_networking_secgroup.web.id
}

resource "huaweicloud_networking_secgroup_rule" "web_https" {
  direction         = "ingress"
  ethertype         = "IPv4"
  protocol          = "tcp"
  port_range_min    = 443
  port_range_max    = 443
  remote_ip_prefix  = "0.0.0.0/0"
  security_group_id = huaweicloud_networking_secgroup.web.id
}

resource "huaweicloud_networking_secgroup_rule" "web_ssh" {
  direction         = "ingress"
  ethertype         = "IPv4"
  protocol          = "tcp"
  port_range_min    = 22
  port_range_max    = 22
  remote_ip_prefix  = var.vpc_cidr
  security_group_id = huaweicloud_networking_secgroup.web.id
}

# 数据库安全组
resource "huaweicloud_networking_secgroup" "db" {
  name        = "${local.project_name}-db-sg"
  description = "Security group for database servers"
}

resource "huaweicloud_networking_secgroup_rule" "db_mysql" {
  direction         = "ingress"
  ethertype         = "IPv4"
  protocol          = "tcp"
  port_range_min    = 3306
  port_range_max    = 3306
  remote_ip_prefix  = var.vpc_cidr
  security_group_id = huaweicloud_networking_secgroup.db.id
}

resource "huaweicloud_networking_secgroup_rule" "db_redis" {
  direction         = "ingress"
  ethertype         = "IPv4"
  protocol          = "tcp"
  port_range_min    = 6379
  port_range_max    = 6379
  remote_ip_prefix  = var.vpc_cidr
  security_group_id = huaweicloud_networking_secgroup.db.id
}

# NAT 网关（可选，用于私有子网访问公网）
resource "huaweicloud_nat_gateway" "main" {
  count = var.enable_nat_gateway ? 1 : 0

  name                = "${local.project_name}-nat"
  spec                = "1"
  vpc_id              = huaweicloud_vpc.main.id
  subnet_id           = huaweicloud_vpc_subnet.public[0].id

  tags = local.common_tags
}

resource "huaweicloud_vpc_eip" "nat" {
  count = var.enable_nat_gateway ? 1 : 0

  publicip {
    type = "5_bgp"
  }
  bandwidth {
    name        = "${local.project_name}-nat-bandwidth"
    size        = var.nat_bandwidth
    share_type  = "PER"
    charge_mode = "traffic"
  }
}

resource "huaweicloud_nat_snat_rule" "main" {
  count = var.enable_nat_gateway ? 1 : 0

  nat_gateway_id = huaweicloud_nat_gateway.main[0].id
  floating_ip_id = huaweicloud_vpc_eip.nat[0].id
  subnet_id      = huaweicloud_vpc_subnet.private[0].id
}

### references/architectures.md

# 华为云架构模式

本文档整理常见业务场景的华为云架构方案，用于快速匹配用户需求。

## 目录

1. [Web 应用架构](#1-web-应用架构)
2. [微服务架构](#2-微服务架构)
3. [高可用架构](#3-高可用架构)
4. [大数据架构](#4-大数据架构)
5. [AI/ML 架构](#5-aiml-架构)
6. [混合云架构](#6-混合云架构)

---

## 1. Web 应用架构

### 1.1 小型 Web 应用

**适用场景：** 个人博客、小型企业官网、内部管理系统

**架构组件：**

```
用户 → EIP → ECS → RDS MySQL
              ↓
             OBS (静态资源)
```

**资源配置：**

| 组件 | 规格 | 数量 | 说明 |
|------|------|------|------|
| ECS | s6.large.2 | 1 | Web服务器 |
| RDS MySQL | c6.large.2 | 1 | 主数据库 |
| EVS | 高IO 100GB | 1 | 数据盘 |
| OBS | 标准存储 | 50GB | 静态资源 |
| EIP | 5Mbps | 1 | 公网访问 |

**预估成本：** ¥500-800/月

**适用条件：**
- 日活 < 1000
- 可接受单点故障（非关键业务）
- 预算有限

---

### 1.2 中型 Web 应用

**适用场景：** 电商平台、SaaS应用、中型门户网站

**架构组件：**

```
用户 → ELB → ECS × 2 → RDS 主备
              ↓         ↓
             OBS     DCS Redis
              ↓
            CDN (可选)
```

**资源配置：**

| 组件 | 规格 | 数量 | 说明 |
|------|------|------|------|
| ECS | s6.xlarge.2 | 2 | 应用服务器集群 |
| ELB | 共享型 | 1 | 负载均衡 |
| RDS MySQL | c6.xlarge.2 | 2 | 主备实例 |
| DCS Redis | 2GB 主备 | 1 | 缓存/会话 |
| EVS | 高IO 200GB | 2 | 数据盘 |
| OBS | 标准存储 | 200GB | 静态资源/备份 |
| EIP | 20Mbps | 1 | NAT网关出站 |

**预估成本：** ¥2000-3500/月

**适用条件：**
- 日活 1000-50000
- 需要高可用
- 有一定预算

---

### 1.3 大型 Web 应用

**适用场景：** 大型电商、社交平台、高流量网站

**架构组件：**

```
用户 → CDN → WAF → ELB → ECS 集群
                           ↓
                    API网关 → 微服务
                           ↓
              RDS 集群 + DCS 集群 + DDS
                           ↓
                         OBS + SFS
```

**资源配置：**

| 组件 | 规格 | 数量 | 说明 |
|------|------|------|------|
| ECS | c6.2xlarge.2 | 4+ | 应用服务器 |
| ELB | 独享型 | 2 | 负载均衡（多可用区） |
| RDS MySQL | c6.4xlarge.2 | 3 | 一主两备 + 只读实例 |
| DCS Redis | 32GB 集群 | 1 | 分布式缓存 |
| DDS | 集群 | 1 | 文档存储 |
| APIG | 专享版 | 1 | API网关 |
| WAF | 专业版 | 1 | 安全防护 |
| CDN | - | - | 全站加速 |

**预估成本：** ¥10000+/月

---

## 2. 微服务架构

### 2.1 基础微服务

**适用场景：** 中型互联网应用、企业数字化平台

**架构组件：**

```
用户 → ELB → CCE 集群 → RDS/GaussDB
              ↓           ↓
         APIG (可选)   DCS Redis
              ↓
         DMS (消息队列)
```

**资源配置：**

| 组件 | 规格 | 数量 | 说明 |
|------|------|------|------|
| CCE | 3节点 s6.xlarge.2 | 1集群 | 容器平台 |
| RDS MySQL | c6.xlarge.2 | 2 | 主备 |
| DCS Redis | 4GB 主备 | 1 | 缓存 |
| DMS Kafka | 3节点 | 1 | 消息队列 |
| ELB | 共享型 | 1 | 入口负载 |

**预估成本：** ¥4000-6000/月

---

### 2.2 云原生微服务

**适用场景：** 大型互联网应用、高并发系统

**架构组件：**

```
用户 → CDN → WAF → ELB → CCE 集群
                           ↓
         ┌─────────────────┴─────────────────┐
         ↓                  ↓                ↓
    APIG (服务网格)    DCS Redis 集群    DMS RocketMQ
         ↓                  ↓                ↓
    GaussDB 分布式     DDS MongoDB      OBS 数据湖
```

**资源配置：**

| 组件 | 规格 | 数量 | 说明 |
|------|------|------|------|
| CCE | 6节点 c6.2xlarge.2 | 1集群 | 生产+测试 |
| GaussDB | 分布式版 | 1 | 分布式事务 |
| DCS Redis | 64GB 集群 | 1 | 高性能缓存 |
| DDS | 集群版 | 1 | 文档存储 |
| DMS RocketMQ | 5节点 | 1 | 事务消息 |
| APIG | 专享版 | 1 | 服务网关 |
| ServiceStage | - | - | 微服务治理 |

**预估成本：** ¥15000+/月

---

## 3. 高可用架构

### 3.1 多可用区部署

**架构组件：**

```
用户 → ELB (跨AZ)
         ↓
    ┌────┴────┐
    ↓         ↓
  AZ-1      AZ-2
ECS × 2    ECS × 2
    ↓         ↓
  RDS主    RDS备
```

**关键配置：**

| 配置项 | 建议 |
|--------|------|
| 可用区 | 至少2个 |
| ECS分布 | 每AZ至少1台 |
| RDS | 主备跨AZ |
| ELB | 跨AZ分发 |
| VPC子网 | 每AZ一个子网 |

**成本增加：** 约20-30%（相比单AZ）

---

### 3.2 灾备架构

**架构组件：**

```
主区域 (华北-北京)          备区域 (华东-上海)
┌─────────────────┐        ┌─────────────────┐
│ ECS + RDS + OBS │ ←DNS→  │ ECS + RDS + OBS │
└─────────────────┘        └─────────────────┘
        ↓                          ↓
    CBR 备份 ─────────────────→ CBR 复制
```

**关键配置：**

| 配置项 | 建议 |
|--------|------|
| RDS | 跨区域只读实例 |
| OBS | 跨区域复制 |
| DNS | 健康检查 + 故障切换 |
| CBR | 跨区域备份复制 |

**RTO/RPO：**
- 热备：RTO < 30分钟，RPO < 5分钟
- 冷备：RTO < 4小时，RPO < 1小时

---

## 4. 大数据架构

### 4.1 数据湖架构

**适用场景：** 数据分析、BI报表、数据中台

**架构组件：**

```
数据源 → DIS → OBS 数据湖
                  ↓
             MRS 集群 (Spark/Hive)
                  ↓
             DWS 数据仓库
                  ↓
             BI工具 (QuickBI)
```

**资源配置：**

| 组件 | 规格 | 数量 | 说明 |
|------|------|------|------|
| OBS | 标准存储 | 10TB+ | 数据湖存储 |
| MRS | 分析集群 | 1 | Spark/Hive |
| DWS | 8节点 | 1 | 数据仓库 |
| DIS | 标准通道 | - | 数据接入 |

**预估成本：** ¥8000+/月（不含存储）

---

### 4.2 实时数据处理

**适用场景：** 实时推荐、风控系统、监控告警

**架构组件：**

```
数据源 → DIS → DMS Kafka
                    ↓
              Flink (MRS Streaming)
                    ↓
         ┌──────────┼──────────┐
         ↓          ↓          ↓
      DWS        Redis      Elasticsearch
```

**资源配置：**

| 组件 | 规格 | 数量 | 说明 |
|------|------|------|------|
| DIS | 高级通道 | - | 实时数据流 |
| DMS Kafka | 5节点 | 1 | 消息缓冲 |
| MRS Streaming | 流式集群 | 1 | Flink计算 |
| DCS Redis | 集群 | 1 | 实时状态 |
| DWS | 4节点 | 1 | 结果存储 |

**预估成本：** ¥12000+/月

---

## 5. AI/ML 架构

### 5.1 模型训练平台

**适用场景：** AI模型开发、大规模训练

**架构组件：**

```
数据 → OBS 数据集
          ↓
     ModelArts 训练
          ↓
     OBS 模型存储
          ↓
     ModelArts 推理部署
          ↓
       APIG 对外服务
```

**资源配置：**

| 组件 | 规格 | 数量 | 说明 |
|------|------|------|------|
| OBS | 标准存储 | 1TB+ | 数据/模型存储 |
| ModelArts | GPU训练 | 按需 | 训练任务 |
| ModelArts | 推理实例 | 按需 | 在线推理 |
| GPU ECS | Pi2 | 按需 | 大规模训练 |

**预估成本：** 按训练时长计费

---

### 5.2 AI 应用部署

**适用场景：** AI服务对外提供

**架构组件：**

```
用户 → ELB → GPU ECS 集群
                 ↓
            ModelArts 推理
                 ↓
            OBS (模型)
                 ↓
            RDS (日志/结果)
```

**资源配置：**

| 组件 | 规格 | 数量 | 说明 |
|------|------|------|------|
| GPU ECS | Pi2.2xlarge | 2+ | 推理服务 |
| ELB | 独享型 | 1 | 流量分发 |
| OBS | 标准存储 | 100GB | 模型存储 |
| RDS | c6.large.2 | 1 | 元数据 |

---

## 6. 混合云架构

### 6.1 本地数据中心互联

**适用场景：** 本地有IDC，需要扩展到云端

**架构组件：**

```
本地数据中心 ←→ VPN/DC ←→ VPC
                                ↓
                            云上资源
                        (ECS/RDS/OBS)
```

**连接方式：**

| 方式 | 带宽 | 延迟 | 成本 | 适用场景 |
|------|------|------|------|----------|
| VPN | 100-200Mbps | 中 | 低 | 小流量、非关键 |
| Direct Connect | 1-10Gbps | 低 | 高 | 大流量、关键业务 |
| 云连接 CC | 跨区域 | 低 | 中 | 多地域互联 |

---

### 6.2 云边协同

**适用场景：** IoT、边缘计算

**架构组件：**

```
边缘节点 (IES) ←→ 云端控制
     ↓
本地设备接入
     ↓
数据处理 → 云端分析
```

---

## 架构选择决策树

```
用户描述需求
    ↓
是Web应用吗？
    ├─ 是 → 日活规模？
    │       ├─ <1000 → 小型Web架构
    │       ├─ 1000-50000 → 中型Web架构
    │       └─ >50000 → 大型Web架构
    │
    ├─ 是微服务吗？
    │       ├─ 中型 → 基础微服务
    │       └─ 大型 → 云原生微服务
    │
    ├─ 是大数据吗？
    │       ├─ 离线分析 → 数据湖架构
    │       └─ 实时处理 → 实时数据处理
    │
    ├─ 是AI吗？
    │       ├─ 模型训练 → 训练平台架构
    │       └─ 模型部署 → AI应用部署
    │
    └─ 有本地IDC？ → 混合云架构
```

---

## 最佳实践

### 安全建议
1. VPC隔离，安全组最小权限
2. 敏感数据加密存储
3. 启用 WAF 防护
4. 定期安全审计

### 成本优化
1. 合理选择规格，避免过度配置
2. 使用包年包月获取折扣
3. OBS 生命周期管理
4. 闲置资源及时释放

### 运维建议
1. 启用云监控告警
2. 配置日志收集
3. 定期备份
4. 制定故障应急预案

---

*注：本文档为基础参考，实际架构需根据具体需求调整。*

### references/pricing-api.md

# 华为云价格计算 API

本文档整理华为云价格查询和成本预估的方法。

## 目录

1. [概述](#概述)
2. [价格计算器 API](#价格计算器-api)
3. [常用产品价格公式](#常用产品价格公式)
4. [价格计算脚本](#价格计算脚本)
5. [成本优化建议](#成本优化建议)

---

## 概述

华为云提供多种价格查询方式：

| 方式 | 特点 | 适用场景 |
|------|------|----------|
| 控制台价格计算器 | 可视化、易用 | 手动估算 |
| BSS API | 编程查询 | 自动化集成 |
| 定价页面 | 静态价格表 | 快速参考 |
| 本脚本工具 | 离线估算 | Skill 内部调用 |

### 计费模式

| 模式 | 说明 | 折扣 | 适用场景 |
|------|------|------|----------|
| 按需 | 按小时计费 | 无 | 临时、测试 |
| 包年包月 | 预付费 | 15-40% | 长期稳定 |
| 竞价实例 | 竞价购买 | 60-90% | 可中断任务 |
| 预留实例 | 预留资源 | 30-50% | 可预测负载 |

---

## 价格计算器 API

### BSS API 端点

```
https://bss.myhuaweicloud.com
```

### 查询产品价格

**请求示例：**

```bash
curl -X POST "https://bss.myhuaweicloud.com/v2/products/prices" \
  -H "X-Auth-Token: ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "product_infos": [
      {
        "id": "1",
        "cloud_service_type": "hws.service.type.ec2",
        "resource_type": "hws.resource.type.vm",
        "resource_spec": "s6.large.2.linux",
        "region": "cn-north-4",
        "usage_factor": "Duration",
        "usage_value": 1,
        "usage_measure_id": 4
      }
    ]
  }'
```

### 响应结构

```json
{
  "official_website_rating_results": [
    {
      "official_website_amount": "0.2",
      "measure_id": 1,
      "product_rating_results": [
        {
          "id": "1",
          "total_amount": "0.2"
        }
      ]
    }
  ]
}
```

### 参数说明

| 参数 | 说明 |
|------|------|
| cloud_service_type | 云服务类型代码 |
| resource_type | 资源类型代码 |
| resource_spec | 资源规格代码 |
| region | 区域代码 |
| usage_value | 使用量 |
| usage_measure_id | 计量单位ID |

### 常用云服务类型

| 服务 | cloud_service_type | resource_type |
|------|-------------------|---------------|
| ECS | hws.service.type.ec2 | hws.resource.type.vm |
| EVS | hws.service.type.ebs | hws.resource.type.volume |
| OBS | hws.service.type.obs | hws.resource.type.capacity |
| RDS | hws.service.type.rds | hws.resource.type.instance |
| EIP | hws.service.type.vpc | hws.resource.type.bandwidth |
| ELB | hws.service.type.elb | hws.resource.type.loadbalancer |

### 计量单位 ID

| ID | 单位 |
|----|------|
| 1 | 元 |
| 4 | 小时 |
| 10 | GB |
| 11 | MB |
| 13 | 个 |

---

## 常用产品价格公式

### ECS 云服务器

**按需计费：**
```
月费用 = 小时价格 × 24 × 30 × 实例数量
```

**包年包月：**
```
月费用 = 月价格 × 实例数量
年费用 = 年价格 × 实例数量（通常享折扣）
```

**参考价格（华北-北京四，按需）：**

| 规格 | vCPU | 内存 | 按需(元/小时) | 包月(元) |
|------|------|------|--------------|---------|
| s6.small.1 | 1 | 1 | 0.09 | 45 |
| s6.medium.2 | 1 | 2 | 0.13 | 68 |
| s6.large.2 | 2 | 4 | 0.26 | 130 |
| s6.xlarge.2 | 4 | 8 | 0.52 | 260 |
| s6.2xlarge.2 | 8 | 16 | 1.04 | 520 |
| c6.xlarge.4 | 4 | 16 | 0.80 | 400 |
| m6.xlarge.8 | 4 | 32 | 1.20 | 600 |

*价格仅供参考，以官网为准*

---

### RDS 数据库

**计费公式：**
```
费用 = 规格费用 + 存储费用 + 备份费用
```

**参考价格（MySQL，华北-北京四）：**

| 规格 | vCPU | 内存 | 按需(元/小时) | 包月(元) |
|------|------|------|--------------|---------|
| rds.mysql.c6.large.2 | 2 | 4 | 0.68 | 340 |
| rds.mysql.c6.xlarge.2 | 4 | 8 | 1.36 | 680 |
| rds.mysql.c6.2xlarge.2 | 8 | 16 | 2.72 | 1360 |

**存储：**
- SSD 云盘：约 0.35 元/GB/月
- 极速型SSD：约 0.50 元/GB/月

---

### OBS 对象存储

**计费公式：**
```
费用 = 存储费用 + 流量费用 + 请求费用
```

**参考价格：**

| 存储类型 | 价格(元/GB/月) |
|----------|---------------|
| 标准存储 | 0.12 |
| 低频存储 | 0.08 |
| 归档存储 | 0.033 |

**流量：**
- 内网流量：免费
- 公网流出：0.50 元/GB（阶梯递减）

---

### EVS 云硬盘

**参考价格：**

| 磁盘类型 | 价格(元/GB/月) |
|----------|---------------|
| 普通IO (SATA) | 0.20 |
| 高IO (SAS) | 0.30 |
| 通用型SSD | 0.35 |
| 极速型SSD | 0.50 |

---

### EIP 弹性公网IP

**按带宽计费：**
```
费用 = 带宽价格 + EIP保有费用
```

**按流量计费：**
```
费用 = 流量费用（无保有费）
```

**参考价格：**

| 带宽 | 按带宽(元/月) | 按流量(元/GB) |
|------|--------------|--------------|
| 1Mbps | 23 | 0.80 |
| 5Mbps | 115 | 0.80 |
| 10Mbps | 230 | 0.80 |
| 20Mbps | 460 | 0.80 |

---

### ELB 负载均衡

**参考价格：**

| 类型 | 按需(元/小时) | 包月(元) |
|------|--------------|---------|
| 共享型 | 0.05 | 36 |
| 独享型 | 0.30+ | 200+ |

---

### DCS Redis 缓存

**参考价格：**

| 规格 | 内存 | 按需(元/小时) | 包月(元) |
|------|------|--------------|---------|
| 单机 | 2GB | 0.08 | 58 |
| 主备 | 2GB | 0.16 | 116 |
| 集群 | 4GB | 0.40 | 290 |

---

## 价格计算脚本

详见 `scripts/hwc-pricing.py`，脚本功能：

1. 解析资源清单
2. 查询实时价格（需要 AK/SK）
3. 计算总成本
4. 输出 Markdown 报告

### 使用方法

```bash
# 设置凭证
export HWC_ACCESS_KEY="your-ak"
export HWC_SECRET_KEY="your-sk"

# 运行计算
python scripts/hwc-pricing.py --input resources.json --output cost.md
```

### 输入格式

```json
{
  "region": "cn-north-4",
  "billing_mode": "monthly",
  "resources": [
    {
      "type": "ecs",
      "spec": "s6.xlarge.2",
      "count": 2
    },
    {
      "type": "rds",
      "spec": "rds.mysql.c6.xlarge.2",
      "storage": 100
    },
    {
      "type": "eip",
      "bandwidth": 10
    }
  ]
}
```

### 输出格式

```markdown
## 成本预估（月度）

| 资源 | 规格 | 单价 | 数量 | 月费用 |
|------|------|------|------|--------|
| ECS | s6.xlarge.2 | ¥260 | 2 | ¥520 |
| RDS MySQL | c6.xlarge.2 | ¥680 | 1 | ¥680 |
| EIP | 10Mbps | ¥230 | 1 | ¥230 |
| EVS SSD | 100GB | ¥0.35/GB | 1 | ¥35 |
| **合计** | | | | **¥1,465** |

*价格仅供参考，以实际账单为准*
```

---

## 成本优化建议

### 1. 选择合适的计费模式

```
使用时长 < 3个月 → 按需
使用时长 > 6个月 → 包年包月
可中断任务 → 竞价实例
稳定负载 → 预留实例
```

### 2. 合理配置规格

- CPU 利用率 < 30%：考虑降配
- 内存利用率 < 40%：考虑降配
- 避免过度配置

### 3. 使用资源优化工具

- 云监控分析使用趋势
- CTS 审计资源使用
- 成本中心分析支出

### 4. 存储优化

- OBS 生命周期：自动转低频/归档
- EVS 快照：定期清理旧快照
- RDS 备份：设置合理保留期

### 5. 网络优化

- 内网通信优先（免费）
- EIP 按需绑定
- CDN 加速减少源站流量

### 6. 企业优惠

- 企业项目折扣
- 大客户专属优惠
- 长期使用返佣

---

## 价格查询链接

- [华为云价格计算器](https://www.huaweicloud.com/pricing.html)
- [ECS 价格](https://www.huaweicloud.com/pricing.html#/ecs)
- [RDS 价格](https://www.huaweicloud.com/pricing.html#/rds)
- [OBS 价格](https://www.huaweicloud.com/pricing.html#/obs)
- [价格详情 API](https://support.huaweicloud.com/api-bss/bss_10_0010.html)

---

*注：价格经常调整，本文档价格仅供参考，请以官网实时价格为准。*

### references/services.md

# 华为云产品目录

本文档整理华为云主要产品的规格、适用场景和选型建议。

## 目录

1. [计算资源](#计算资源)
2. [存储资源](#存储资源)
3. [网络资源](#网络资源)
4. [数据库服务](#数据库服务)
5. [中间件服务](#中间件服务)
6. [安全服务](#安全服务)
7. [管理与监控](#管理与监控)

---

## 计算资源

### 弹性云服务器 (ECS)

**用途：** 通用计算、Web服务器、应用服务器

**规格族：**

| 规格族 | 类型 | 适用场景 | 特点 |
|--------|------|----------|------|
| 通用型 (s系列) | s6, s7 | 中小型应用、企业办公 | 均衡性能 |
| 计算型 (c系列) | c6, c7 | 高性能计算、科学计算 | 高CPU配比 |
| 内存型 (m系列) | m6, m7 | 大数据分析、数据库 | 高内存配比 |
| GPU加速型 (g系列) | g6, pi2 | AI训练、图形渲染 | GPU加速能力 |

**常用规格：**

| 规格代码 | vCPU | 内存(GiB) | 典型用途 |
|----------|------|-----------|----------|
| s6.small.1 | 1 | 1 | 测试/开发 |
| s6.medium.2 | 1 | 2 | 轻量应用 |
| s6.large.2 | 2 | 4 | Web服务器 |
| s6.xlarge.2 | 4 | 8 | 应用服务器 |
| s6.2xlarge.2 | 8 | 16 | 中型应用 |
| c6.xlarge.4 | 4 | 16 | 计算密集型 |
| m6.xlarge.8 | 4 | 32 | 内存密集型 |

**选型建议：**
- 开发测试：s6.medium.2 ~ s6.large.2
- Web应用：s6.large.2 ~ s6.xlarge.2
- 数据库服务器：m6.large.4 ~ m6.xlarge.8

---

### 云容器引擎 (CCE)

**用途：** 容器化应用、微服务架构

**节点规格：**

| 类型 | 说明 |
|------|------|
| 虚拟机节点 | 基于 ECS，灵活配置 |
| 物理机节点 | 裸金属服务器，高性能 |

**关键配置：**
- 节点数量：建议至少3个（高可用）
- 节点规格：根据容器密度选择
- 网络模式：VPC网络 / 容器隧道网络

---

### 函数计算 (FunctionGraph)

**用途：** 事件驱动、无服务器架构

**计费方式：** 按调用次数和执行时长

**适用场景：**
- API后端
- 数据处理
- 定时任务
- 事件响应

---

## 存储资源

### 对象存储服务 (OBS)

**用途：** 静态资源、备份归档、大数据存储

**存储类别：**

| 类别 | 访问频率 | 存储成本 | 适用场景 |
|------|----------|----------|----------|
| 标准存储 | 高 | 高 | 热点图片、视频 |
| 低频存储 | 低 | 中 | 备份数据 |
| 归档存储 | 极低 | 低 | 长期归档 |

**定价参考：**
- 标准存储：~¥0.12/GB/月
- 低频存储：~¥0.08/GB/月
- 归档存储：~¥0.033/GB/月

---

### 云硬盘 (EVS)

**用途：** ECS系统盘、数据盘

**磁盘类型：**

| 类型 | IOPS | 吞吐量 | 适用场景 |
|------|------|--------|----------|
| 普通IO (SATA) | 500-1500 | 低 | 开发测试 |
| 高IO (SAS) | 1500-5000 | 中 | 一般应用 |
| 通用型SSD | 5000-20000 | 高 | 数据库 |
| 极速型SSD | 最高128000 | 极高 | 高性能数据库 |

**容量范围：** 10GB ~ 32TB

---

### 弹性文件服务 (SFS)

**用途：** 共享文件存储、高性能计算

**类型：**
- SFS Capacity-Oriented：容量型，大容量低成本
- SFS Performance-Oriented：性能型，高吞吐

---

## 网络资源

### 虚拟私有云 (VPC)

**用途：** 隔离的网络环境

**关键配置：**

| 配置项 | 建议值 | 说明 |
|--------|--------|------|
| 网段 | 10.0.0.0/16 ~ /24 | 足够地址空间 |
| 子网 | 按可用区划分 | 高可用部署 |
| 安全组 | 最小权限原则 | 限制入站/出站 |

**常见网段规划：**

```
VPC: 10.0.0.0/16
├── 公有子网-AZ1: 10.0.1.0/24  (ELB、NAT网关)
├── 公有子网-AZ2: 10.0.2.0/24
├── 私有子网-AZ1: 10.0.10.0/24 (ECS、RDS)
└── 私有子网-AZ2: 10.0.20.0/24
```

---

### 弹性负载均衡 (ELB)

**用途：** 流量分发、高可用

**类型：**

| 类型 | 特点 | 适用场景 |
|------|------|----------|
| 共享型 | 共享带宽 | 小型应用 |
| 独享型 | 独享带宽 | 大型应用 |

**协议支持：** HTTP/HTTPS/TCP/UDP

---

### 弹性公网IP (EIP)

**用途：** 公网访问

**带宽类型：**
- 按带宽计费：固定带宽
- 按流量计费：按实际流量

**建议：**
- Web服务：按带宽计费
- 临时访问：按流量计费

---

### NAT网关

**用途：** 私有子网访问公网

**类型：**
- 公网NAT网关：SNAT/DNAT
- 私网NAT网关：跨VPC通信

---

## 数据库服务

### 关系型数据库 (RDS)

**用途：** 关系型数据存储

**引擎支持：**

| 引擎 | 版本 | 适用场景 |
|------|------|----------|
| MySQL | 5.6, 5.7, 8.0 | Web应用、电商 |
| PostgreSQL | 10, 11, 12, 13 | 复杂查询、GIS |
| SQL Server | 2016, 2017, 2019 | 企业应用 |
| MariaDB | 10.5 | 兼容MySQL |

**规格示例：**

| 规格代码 | vCPU | 内存(GiB) | 适用场景 |
|----------|------|-----------|----------|
| rds.mysql.c6.large.2 | 2 | 4 | 小型应用 |
| rds.mysql.c6.xlarge.2 | 4 | 8 | 中型应用 |
| rds.mysql.c6.2xlarge.2 | 8 | 16 | 大型应用 |

**高可用配置：**
- 主备实例：自动故障切换
- 只读实例：读写分离

---

### 分布式数据库 (GaussDB)

**用途：** 大规模分布式事务

**特点：**
- 水平扩展
- 高可用
- 分布式事务

---

### 文档数据库 (DDS)

**用途：** NoSQL存储，文档型数据

**引擎：** MongoDB 兼容

**架构：**
- 副本集：高可用
- 集群：大规模数据

---

### 分布式缓存 (DCS)

**用途：** 缓存、会话管理

**引擎：**
- Redis：高性能缓存
- Memcached：简单缓存

**规格：**
- 单机：开发测试
- 主备：生产环境
- 集群：大容量高并发

---

## 中间件服务

### 分布式消息服务 (DMS)

**用途：** 异步通信、解耦

**类型：**
- Kafka：高吞吐
- RabbitMQ：可靠消息
- RocketMQ：事务消息

---

### API网关 (APIG)

**用途：** API管理、流量控制

**功能：**
- API发布
- 流量控制
- 认证鉴权
- 监控统计

---

## 安全服务

### Web应用防火墙 (WAF)

**用途：** Web安全防护

**防护能力：**
- SQL注入防护
- XSS防护
- CC攻击防护
- 精准访问控制

---

### DDoS防护

**类型：**
- Anti-DDoS Basic：免费基础防护
- Anti-DDoS Pro：高防IP

---

### 数据加密服务 (KMS)

**用途：** 密钥管理、数据加密

**功能：**
- 密钥生命周期管理
- 数据加密/解密
- 密钥审计

---

## 管理与监控

### 云监控服务 (CES)

**用途：** 资源监控、告警

**监控指标：**
- CPU使用率
- 内存使用率
- 网络流量
- 磁盘使用率

---

### 云审计服务 (CTS)

**用途：** 操作审计、合规

**记录内容：**
- API调用记录
- 资源变更记录
- 操作时间、操作者

---

### 统一身份认证 (IAM)

**用途：** 权限管理

**功能：**
- 用户/用户组管理
- 角色授权
- 细粒度权限控制

---

## 选型速查表

| 业务场景 | 计算资源 | 数据库 | 缓存 | 存储 |
|----------|----------|--------|------|------|
| 小型Web应用 | ECS s6.large.2 | RDS MySQL | DCS Redis | OBS + EVS |
| 中型Web应用 | ECS s6.xlarge.2 × 2 | RDS 主备 | DCS 主备 | OBS + EVS |
| 大型Web应用 | ECS 集群 + ELB | RDS 集群 | DCS 集群 | OBS + EVS + SFS |
| 微服务架构 | CCE 集群 | RDS/GaussDB | DCS Redis | OBS |
| 大数据平台 | MRS 集群 | DWS | - | OBS |
| AI训练平台 | GPU ECS + ModelArts | RDS | - | OBS |

---

*注：本文档为基础参考，实际规格和价格请以华为云官网为准。*

### references/terraform-providers.md

# 华为云 Terraform Provider 指南

本文档整理华为云 Terraform Provider 的使用方法和常用资源配置。

## 目录

1. [快速开始](#快速开始)
2. [Provider 配置](#provider-配置)
3. [常用资源](#常用资源)
4. [最佳实践](#最佳实践)
5. [常见问题](#常见问题)

---

## 快速开始

### 安装 Terraform

```bash
# macOS
brew install terraform

# Windows
choco install terraform

# Linux
wget https://releases.hashicorp.com/terraform/1.6.0/terraform_1.6.0_linux_amd64.zip
unzip terraform_1.6.0_linux_amd64.zip
sudo mv terraform /usr/local/bin/
```

### 验证安装

```bash
terraform version
```

### 初始化项目

```bash
mkdir my-hwc-project
cd my-hwc-project
terraform init
```

---

## Provider 配置

### 基础配置

```hcl
terraform {
  required_providers {
    huaweicloud = {
      source  = "huaweicloud/huaweicloud"
      version = "~> 1.60.0"
    }
  }
}

provider "huaweicloud" {
  region = "cn-north-4"  # 华北-北京四

  # 推荐使用环境变量
  # HW_ACCESS_KEY
  # HW_SECRET_KEY
  # 或配置文件 ~/.hcloud/config.json
}
```

### 多区域配置

```hcl
provider "huaweicloud" {
  alias  = "beijing"
  region = "cn-north-4"
}

provider "huaweicloud" {
  alias  = "shanghai"
  region = "cn-east-3"
}
```

### 区域代码

| 区域名称 | 代码 |
|----------|------|
| 华北-北京一 | cn-north-1 |
| 华北-北京四 | cn-north-4 |
| 华东-上海一 | cn-east-3 |
| 华南-广州 | cn-south-1 |
| 西南-贵阳一 | cn-southwest-2 |
| 亚太-香港 | ap-southeast-1 |
| 亚太-新加坡 | ap-southeast-3 |

---

## 常用资源

### 网络资源

#### VPC

```hcl
resource "huaweicloud_vpc" "main" {
  name = "my-vpc"
  cidr = "10.0.0.0/16"

  tags = {
    environment = "production"
  }
}

resource "huaweicloud_vpc_subnet" "public" {
  name       = "public-subnet"
  vpc_id     = huaweicloud_vpc.main.id
  cidr       = "10.0.1.0/24"
  gateway_ip = "10.0.1.1"

  availability_zone = "cn-north-4a"
}

resource "huaweicloud_vpc_subnet" "private" {
  name       = "private-subnet"
  vpc_id     = huaweicloud_vpc.main.id
  cidr       = "10.0.10.0/24"
  gateway_ip = "10.0.10.1"

  availability_zone = "cn-north-4a"
}
```

#### 安全组

```hcl
resource "huaweicloud_networking_secgroup" "web" {
  name        = "web-sg"
  description = "Security group for web servers"
}

resource "huaweicloud_networking_secgroup_rule" "http" {
  direction         = "ingress"
  ethertype         = "IPv4"
  protocol          = "tcp"
  port_range_min    = 80
  port_range_max    = 80
  remote_ip_prefix  = "0.0.0.0/0"
  security_group_id = huaweicloud_networking_secgroup.web.id
}

resource "huaweicloud_networking_secgroup_rule" "https" {
  direction         = "ingress"
  ethertype         = "IPv4"
  protocol          = "tcp"
  port_range_min    = 443
  port_range_max    = 443
  remote_ip_prefix  = "0.0.0.0/0"
  security_group_id = huaweicloud_networking_secgroup.web.id
}

resource "huaweicloud_networking_secgroup_rule" "ssh" {
  direction         = "ingress"
  ethertype         = "IPv4"
  protocol          = "tcp"
  port_range_min    = 22
  port_range_max    = 22
  remote_ip_prefix  = "10.0.0.0/16"  # 仅内网
  security_group_id = huaweicloud_networking_secgroup.web.id
}
```

#### EIP

```hcl
resource "huaweicloud_vpc_eip" "web" {
  publicip {
    type = "5_bgp"
  }
  bandwidth {
    name        = "web-bandwidth"
    size        = 10
    share_type  = "PER"
    charge_mode = "traffic"
  }
}

resource "huaweicloud_vpc_eip_associate" "web" {
  public_ip  = huaweicloud_vpc_eip.web.address
  network_id = huaweicloud_compute_instance.web.network.0.uuid
}
```

#### ELB

```hcl
resource "huaweicloud_elb_loadbalancer" "web" {
  name           = "web-lb"
  vpc_id         = huaweicloud_vpc.main.id
  network_type   = "ip"

  availability_zone {
    name = "cn-north-4a"
  }
}

resource "huaweicloud_elb_listener" "http" {
  name            = "http-listener"
  protocol        = "HTTP"
  protocol_port   = 80
  loadbalancer_id = huaweicloud_elb_loadbalancer.web.id
}

resource "huaweicloud_elb_pool" "web" {
  name            = "web-pool"
  protocol        = "HTTP"
  lb_method       = "ROUND_ROBIN"
  listener_id     = huaweicloud_elb_listener.http.id

  healthcheck {
    protocol    = "HTTP"
    port        = 80
    path        = "/health"
    interval    = 10
    timeout     = 5
    max_retries = 3
  }
}

resource "huaweicloud_elb_member" "web" {
  count         = 2
  pool_id       = huaweicloud_elb_pool.web.id
  subnet_id     = huaweicloud_vpc_subnet.public.id
  address       = huaweicloud_compute_instance.web[count.index].access_ip_v4
  protocol_port = 80
}
```

---

### 计算资源

#### ECS 实例

```hcl
resource "huaweicloud_compute_instance" "web" {
  count         = 2
  name          = "web-server-${count.index + 1}"
  flavor_id     = "s6.xlarge.2"
  image_id      = "your-image-id"
  key_pair      = "your-keypair"

  availability_zone = "cn-north-4a"

  network {
    uuid = huaweicloud_vpc_subnet.public.id
  }

  system_disk_type = "SSD"
  system_disk_size = 50

  data_disks {
    type = "SSD"
    size = 200
  }

  security_group_ids = [
    huaweicloud_networking_secgroup.web.id
  ]

  tags = {
    role = "web"
  }

  user_data = <<-EOF
              #!/bin/bash
              yum install -y nginx
              systemctl start nginx
              EOF
}
```

#### 密钥对

```hcl
resource "huaweicloud_compute_keypair" "main" {
  name       = "my-keypair"
  public_key = file("~/.ssh/id_rsa.pub")
}
```

---

### 存储资源

#### OBS 桶

```hcl
resource "huaweicloud_obs_bucket" "static" {
  bucket        = "my-static-assets"
  storage_class = "STANDARD"
  acl           = "public-read"

  cors_rule {
    allowed_headers = ["*"]
    allowed_methods = ["GET", "HEAD"]
    allowed_origins = ["*"]
    expose_headers  = ["ETag"]
    max_age_seconds = 3000
  }

  tags = {
    environment = "production"
  }
}

resource "huaweicloud_obs_bucket_object" "index" {
  bucket  = huaweicloud_obs_bucket.static.bucket
  key     = "index.html"
  source  = "static/index.html"
  content_type = "text/html"
}
```

#### EVS 磁盘

```hcl
resource "huaweicloud_evs_volume" "data" {
  name              = "data-disk"
  volume_type       = "SSD"
  size              = 500
  availability_zone = "cn-north-4a"

  tags = {
    type = "data"
  }
}

resource "huaweicloud_compute_volume_attach" "data" {
  instance_id = huaweicloud_compute_instance.web[0].id
  volume_id   = huaweicloud_evs_volume.data.id
}
```

---

### 数据库资源

#### RDS MySQL

```hcl
resource "huaweicloud_rds_instance" "mysql" {
  name              = "my-mysql"
  flavor            = "rds.mysql.c6.xlarge.2.ha"
  availability_zone = ["cn-north-4a", "cn-north-4b"]

  vpc_id    = huaweicloud_vpc.main.id
  subnet_id = huaweicloud_vpc_subnet.private.id

  security_group_id = huaweicloud_networking_secgroup.db.id

  db {
    type     = "MySQL"
    version  = "8.0"
    password = var.db_password
  }

  volume {
    type = "SSD"
    size = 200
  }

  backup_strategy {
    start_time = "03:00-04:00"
    keep_days  = 7
  }

  parameters {
    name  = "max_connections"
    value = "2000"
  }
}
```

#### DCS Redis

```hcl
resource "huaweicloud_dcs_instance" "cache" {
  name              = "my-redis"
  engine            = "Redis"
  engine_version    = "6.0"
  capacity          = 4
  flavor            = "redis.ha.xu1.large.r2.4"
  vpc_id            = huaweicloud_vpc.main.id
  subnet_id         = huaweicloud_vpc_subnet.private.id
  availability_zone = "cn-north-4a"

  backup_policy {
    backup_type   = "auto"
    begin_at      = "02:00-03:00"
    period_type   = "weekly"
    backup_at     = [1, 2, 3, 4, 5, 6, 7]
    save_days     = 7
  }
}
```

---

### 其他资源

#### IAM 用户

```hcl
resource "huaweicloud_identity_user" "dev" {
  name        = "dev-user"
  password    = var.user_password
  enabled     = true
  email       = "dev@example.com"
}

resource "huaweicloud_identity_group" "developers" {
  name = "developers"
}

resource "huaweicloud_identity_group_membership" "dev" {
  group = huaweicloud_identity_group.developers.id
  users = [huaweicloud_identity_user.dev.id]
}

resource "huaweicloud_identity_role_assignment" "dev" {
  user_id    = huaweicloud_identity_user.dev.id
  project_id = var.project_id
  role_id    = "your-role-id"
}
```

#### CBR 备份

```hcl
resource "huaweicloud_cbr_vault" "ecs" {
  name = "ecs-backup-vault"

  resources {
    server_id = huaweicloud_compute_instance.web[0].id
  }

  policy_id = huaweicloud_cbr_policy.daily.id
}

resource "huaweicloud_cbr_policy" "daily" {
  name        = "daily-backup"
  type        = "backup"
  time_period = "timezone:UTC+08:00"

  pattern = [
    "FREQ=DAILY;INTERVAL=1;BYHOUR=02;BYMINUTE=00"
  ]
}
```

---

## 最佳实践

### 1. 变量管理

```hcl
# variables.tf
variable "region" {
  type        = string
  default     = "cn-north-4"
  description = "华为云区域"
}

variable "vpc_cidr" {
  type        = string
  default     = "10.0.0.0/16"
  description = "VPC网段"
}

variable "db_password" {
  type        = string
  sensitive   = true
  description = "数据库密码"
}

# 使用 tfvars 文件
# terraform.tfvars
region      = "cn-north-4"
vpc_cidr    = "10.0.0.0/16"
db_password = "your-secure-password"
```

### 2. 输出管理

```hcl
# outputs.tf
output "vpc_id" {
  value = huaweicloud_vpc.main.id
}

output "ecs_public_ips" {
  value = huaweicloud_vpc_eip.web.address
}

output "rds_connection" {
  value = huaweicloud_rds_instance.mysql.public_ips
}

output "obs_bucket" {
  value = huaweicloud_obs_bucket.static.bucket
}
```

### 3. 环境隔离

```hcl
# 目录结构
environments/
├── dev/
│   ├── main.tf
│   └── terraform.tfvars
├── staging/
│   ├── main.tf
│   └── terraform.tfvars
└── prod/
    ├── main.tf
    └── terraform.tfvars

# 使用工作区
terraform workspace new dev
terraform workspace new prod
terraform workspace select dev
```

### 4. 模块化

```hcl
# modules/vpc/main.tf
resource "huaweicloud_vpc" "main" {
  name = var.name
  cidr = var.cidr
}

resource "huaweicloud_vpc_subnet" "subnet" {
  for_each = var.subnets

  name              = each.key
  vpc_id            = huaweicloud_vpc.main.id
  cidr              = each.value.cidr
  availability_zone = each.value.az
}

# 使用模块
module "network" {
  source = "./modules/vpc"

  name = "my-vpc"
  cidr = "10.0.0.0/16"

  subnets = {
    public = {
      cidr = "10.0.1.0/24"
      az   = "cn-north-4a"
    }
    private = {
      cidr = "10.0.10.0/24"
      az   = "cn-north-4a"
    }
  }
}
```

### 5. 状态管理

```hcl
# 远程状态存储
terraform {
  backend "obs" {
    bucket = "my-terraform-state"
    key    = "prod/terraform.tfstate"
    region = "cn-north-4"
  }
}

# 或使用本地加密
terraform {
  encryption {
    key_provider "pbkdf2" "pass" {
      passphrase = var.encryption_key
    }
  }
}
```

---

## 常见问题

### Q: 如何获取镜像 ID？

```bash
# 使用华为云 CLI
hcloud image list --region cn-north-4 --os-type Linux

# 或在 Terraform 中查询
data "huaweicloud_images_image" "centos" {
  name        = "CentOS 7.6 64bit"
  most_recent = true
}
```

### Q: 如何获取规格列表？

```bash
# 使用华为云 CLI
hcloud ecs flavors list --region cn-north-4
```

### Q: AK/SK 如何配置？

```bash
# 方式1: 环境变量
export HW_ACCESS_KEY="your-ak"
export HW_SECRET_KEY="your-sk"

# 方式2: 配置文件 (~/.hcloud/config.json)
{
  "access_key": "your-ak",
  "secret_key": "your-sk"
}

# 方式3: Provider 配置（不推荐）
provider "huaweicloud" {
  access_key  = "your-ak"  # 不要硬编码！
  secret_key  = "your-sk"  # 不要硬编码！
}
```

### Q: 如何调试？

```bash
# 详细日志
export TF_LOG=DEBUG

# 只显示华为云 API 调用
export HW_LOG_LEVEL=debug

# 执行计划
terraform plan -out=tfplan
terraform show tfplan
```

### Q: 如何导入现有资源？

```bash
# 导入 VPC
terraform import huaweicloud_vpc.main <vpc-id>

# 导入 ECS
terraform import huaweicloud_compute_instance.web <instance-id>

# 导入 RDS
terraform import huaweicloud_rds_instance.mysql <instance-id>
```

### Q: 如何处理依赖？

```hcl
# 隐式依赖（推荐）
resource "huaweicloud_compute_instance" "web" {
  network {
    uuid = huaweicloud_vpc_subnet.public.id  # 自动创建依赖
  }
}

# 显式依赖
resource "huaweicloud_elb_member" "web" {
  depends_on = [huaweicloud_compute_instance.web]
}
```

---

## 参考资料

- [Terraform 华为云 Provider 文档](https://registry.terraform.io/providers/huaweicloud/huaweicloud/latest/docs)
- [华为云 Terraform 最佳实践](https://support.huaweicloud.com/intl/en-us/productdesc-terraform/index.html)
- [Terraform 官方文档](https://developer.hashicorp.com/terraform/docs)

---

*注：本文档基于 Terraform 1.6+ 和华为云 Provider 1.60+，API 可能有变化，请以官方文档为准。*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jiachenz",
  "slug": "huaweicloud-skill",
  "displayName": "Huaweicloud",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1771947742281,
    "commit": "https://github.com/openclaw/skills/commit/841b5a224837125e623f5cb834759b4f8d37cc04"
  },
  "history": []
}
```

### scripts/hwc-pricing.py

```python
#!/usr/bin/env python3
"""
华为云价格计算脚本
用于根据资源清单估算月度成本

使用方法:
    python hwc-pricing.py --input resources.json --output cost.md

环境变量:
    HWC_ACCESS_KEY - 华为云 AK
    HWC_SECRET_KEY - 华为云 SK
"""

import json
import os
import argparse
from datetime import datetime
from typing import Dict, List, Any

# 参考价格表（华北-北京四，包月价格）
# 实际价格请以华为云官网为准
PRICE_TABLE = {
    "cn-north-4": {
        "ecs": {
            "s6.small.1": {"hourly": 0.09, "monthly": 45},
            "s6.medium.2": {"hourly": 0.13, "monthly": 68},
            "s6.large.2": {"hourly": 0.26, "monthly": 130},
            "s6.xlarge.2": {"hourly": 0.52, "monthly": 260},
            "s6.2xlarge.2": {"hourly": 1.04, "monthly": 520},
            "c6.xlarge.4": {"hourly": 0.80, "monthly": 400},
            "c6.2xlarge.4": {"hourly": 1.60, "monthly": 800},
            "m6.xlarge.8": {"hourly": 1.20, "monthly": 600},
        },
        "rds": {
            "rds.mysql.c6.large.2": {"hourly": 0.68, "monthly": 340},
            "rds.mysql.c6.xlarge.2": {"hourly": 1.36, "monthly": 680},
            "rds.mysql.c6.2xlarge.2": {"hourly": 2.72, "monthly": 1360},
            "rds.mysql.c6.large.2.ha": {"hourly": 1.36, "monthly": 680},
            "rds.mysql.c6.xlarge.2.ha": {"hourly": 2.72, "monthly": 1360},
        },
        "dcs": {
            "redis.single.xu1.large.2.2": {"hourly": 0.08, "monthly": 58},
            "redis.ha.xu1.large.r2.2": {"hourly": 0.16, "monthly": 116},
            "redis.ha.xu1.large.r2.4": {"hourly": 0.32, "monthly": 232},
            "redis.ha.xu1.large.r2.8": {"hourly": 0.64, "monthly": 464},
        },
        "eip": {
            "bandwidth": {
                1: {"monthly": 23},
                2: {"monthly": 46},
                5: {"monthly": 115},
                10: {"monthly": 230},
                20: {"monthly": 460},
                50: {"monthly": 1150},
                100: {"monthly": 2300},
            },
            "traffic": {"per_gb": 0.80},
        },
        "elb": {
            "shared": {"hourly": 0.05, "monthly": 36},
            "dedicated": {"hourly": 0.30, "monthly": 216},
        },
        "evs": {
            "SATA": {"per_gb_monthly": 0.20},
            "SAS": {"per_gb_monthly": 0.30},
            "SSD": {"per_gb_monthly": 0.35},
            "ESSD": {"per_gb_monthly": 0.50},
        },
        "obs": {
            "standard": {"per_gb_monthly": 0.12},
            "infrequent": {"per_gb_monthly": 0.08},
            "archive": {"per_gb_monthly": 0.033},
        },
    },
}


def calculate_cost(resources: Dict[str, Any]) -> Dict[str, Any]:
    """计算资源成本"""
    region = resources.get("region", "cn-north-4")
    billing_mode = resources.get("billing_mode", "monthly")

    if region not in PRICE_TABLE:
        raise ValueError(f"不支持的 region: {region}")

    prices = PRICE_TABLE[region]
    items = []
    total = 0

    for res in resources.get("resources", []):
        res_type = res["type"]
        spec = res.get("spec", "")
        count = res.get("count", 1)

        if res_type == "ecs":
            price_info = prices["ecs"].get(spec, {})
            unit_price = price_info.get(billing_mode, 0)
            cost = unit_price * count
            items.append({
                "type": "ECS",
                "spec": spec,
                "unit_price": unit_price,
                "count": count,
                "cost": cost,
            })
            total += cost

        elif res_type == "rds":
            price_info = prices["rds"].get(spec, {})
            unit_price = price_info.get(billing_mode, 0)
            cost = unit_price * count
            # 加存储费用
            storage = res.get("storage", 100)
            storage_cost = storage * prices["evs"]["SSD"]["per_gb_monthly"]
            cost += storage_cost
            items.append({
                "type": "RDS MySQL",
                "spec": spec,
                "unit_price": unit_price,
                "count": count,
                "cost": cost,
            })
            total += cost

        elif res_type == "dcs":
            price_info = prices["dcs"].get(spec, {})
            unit_price = price_info.get(billing_mode, 0)
            cost = unit_price * count
            items.append({
                "type": "DCS Redis",
                "spec": spec,
                "unit_price": unit_price,
                "count": count,
                "cost": cost,
            })
            total += cost

        elif res_type == "eip":
            bandwidth = res.get("bandwidth", 5)
            bw_prices = prices["eip"]["bandwidth"]
            # 找最接近的带宽档位
            bw_key = min(bw_prices.keys(), key=lambda x: abs(x - bandwidth))
            unit_price = bw_prices[bw_key]["monthly"]
            cost = unit_price * count
            items.append({
                "type": "EIP",
                "spec": f"{bandwidth}Mbps",
                "unit_price": unit_price,
                "count": count,
                "cost": cost,
            })
            total += cost

        elif res_type == "elb":
            lb_type = res.get("lb_type", "shared")
            price_info = prices["elb"].get(lb_type, {})
            unit_price = price_info.get(billing_mode, 0)
            cost = unit_price * count
            items.append({
                "type": "ELB",
                "spec": lb_type,
                "unit_price": unit_price,
                "count": count,
                "cost": cost,
            })
            total += cost

        elif res_type == "evs":
            disk_type = res.get("disk_type", "SSD")
            size = res.get("size", 100)
            unit_price = prices["evs"][disk_type]["per_gb_monthly"]
            cost = unit_price * size * count
            items.append({
                "type": "EVS",
                "spec": f"{disk_type} {size}GB",
                "unit_price": unit_price,
                "count": count,
                "cost": cost,
            })
            total += cost

        elif res_type == "obs":
            storage_class = res.get("storage_class", "standard")
            size = res.get("size", 100)
            unit_price = prices["obs"][storage_class]["per_gb_monthly"]
            cost = unit_price * size
            items.append({
                "type": "OBS",
                "spec": f"{storage_class} {size}GB",
                "unit_price": unit_price,
                "count": 1,
                "cost": cost,
            })
            total += cost

    return {
        "region": region,
        "billing_mode": billing_mode,
        "items": items,
        "total": total,
        "generated_at": datetime.now().isoformat(),
    }


def format_markdown(result: Dict[str, Any]) -> str:
    """格式化为 Markdown"""
    lines = [
        "## 成本预估（月度）",
        "",
        f"**区域**: {result['region']}",
        f"**计费模式**: {result['billing_mode']}",
        "",
        "| 资源类型 | 规格 | 单价(元) | 数量 | 月费用(元) |",
        "|----------|------|----------|------|-----------|",
    ]

    for item in result["items"]:
        lines.append(
            f"| {item['type']} | {item['spec']} | {item['unit_price']:.2f} | "
            f"{item['count']} | {item['cost']:.2f} |"
        )

    lines.append(f"| **合计** | | | | **¥{result['total']:.2f}** |")
    lines.append("")
    lines.append("*价格仅供参考，以实际账单为准*")
    lines.append(f"*生成时间: {result['generated_at']}*")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="华为云价格计算")
    parser.add_argument("--input", "-i", required=True, help="资源清单 JSON 文件")
    parser.add_argument("--output", "-o", help="输出 Markdown 文件")
    parser.add_argument(
        "--billing", "-b", choices=["monthly", "hourly"],
        default="monthly", help="计费模式"
    )

    args = parser.parse_args()

    # 读取资源清单
    with open(args.input, "r", encoding="utf-8") as f:
        resources = json.load(f)

    resources["billing_mode"] = args.billing

    # 计算成本
    result = calculate_cost(resources)

    # 输出
    md_content = format_markdown(result)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(md_content)
        print(f"成本报告已保存到: {args.output}")
    else:
        print(md_content)


if __name__ == "__main__":
    main()
```

