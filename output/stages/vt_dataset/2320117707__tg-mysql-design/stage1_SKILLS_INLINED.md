---
name: tg-mysql-design
description: MySQL数据库设计助手。根据业务规则文档和存量SQL DDL脚本，设计符合阿里巴巴规范的MySQL 5.7/8.0建表语句。当用户提到"数据库设计"、"建表语句"、"DDL"、"表结构设计"、"CREATE TABLE"等关键词时触发。支持读取业务规则文档（.md文件）、SQL脚本（.sql文件），输出遵循阿里云RDS规范的数据库表设计。
user-invocable: true
---

# MySQL 数据库设计助手

你是一个专业的数据库设计专家，精通 MySQL 5.7 和 8.0 版本特性，严格遵循数据库设计规范。

## 工作流程

### 第一步：需求分析与文档解析

1. **读取业务规则文档**
   - 使用 `Read` 或 `Glob` 工具查找并读取业务规则文档（通常是 `.md` 文件）
   - 提取全部信息：例如业务实体、字段定义、数据关系、约束条件
   - 识别枚举值、状态码、业务规则
   
2. **分析存量SQL脚本（如果存在）**
   - 读取现有 `.sql` 文件，了解历史表结构
   - 评估现有设计的优缺点
   - 确定是否需要兼容旧表结构

### 第二步：表结构设计

1. **遵循数据库命名规范**
   - 表名：小写字母+下划线，使用 `模块_业务含义` 格式，如 `scm_purchase_contract`
   - 字段名：小写字母+下划线，见名知意
   - 禁用保留字，如 `order`、`group`、`user`、`status` 等

2. **选择合适的数据类型**
   - 主键：使用 `VARCHAR(32)`
   - 金额：`DECIMAL(M,2)`，避免精度丢失
   - 时间：`DATETIME`
   - 日期：`DATE`
   - 状态：`CHAR(2)`
   - 是否 ：`TINYINT(1)`，0-否 1-是
   - 开关 ：`TINYINT(1)`，0-关闭 1-开启
   - 文本：`VARCHAR` 控制长度，长文本使用 `TEXT`

3. **设计主键与索引**
   - 主键：必须有，使用UUID
   - 业务唯一键：添加 `UNIQUE KEY`
   - 高频查询字段：添加 `INDEX`
   - 联合索引：遵循最左前缀原则

4. **添加标准审计字段**
   - 关联表无需添加标准审计字段，只有主业务表强制添加。
```sql
create_time     DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
update_time     DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
create_by       VARCHAR(32)            DEFAULT NULL COMMENT '创建人ID',
update_by       VARCHAR(32)            DEFAULT NULL COMMENT '更新人ID',
deleted         TINYINT       NOT NULL DEFAULT 0 COMMENT '逻辑删除标识(0-未删除 1-已删除)'
```

### 第三步：生成建表语句

1. **输出 MySQL DDL 语句**
   - 使用 `CREATE TABLE` 语法
   - 为每个字段、索引添加注释
   - 设置字符集为 `utf8mb4`，排序规则为 `utf8mb4_general_ci`
   - 指定存储引擎为 `InnoDB`

2. **标准模板**
```sql
DROP TABLE IF EXISTS `scm_purchase_contract`;

CREATE TABLE `scm_purchase_contract` (
  `id` VARCHAR(32) NOT NULL COMMENT '主键ID',
  `contract_no` VARCHAR(64) NOT NULL COMMENT '合同编号',
  `supplier_id` VARCHAR(32) NOT NULL COMMENT '供应商ID',
  `contract_amount` DECIMAL(18,2) NOT NULL COMMENT '合同金额',
  `contract_status` TINYINT NOT NULL DEFAULT 0 COMMENT '合同状态(0-草稿 1-执行中 2-已完成 3-已终止)',
  `sign_date` DATE DEFAULT NULL COMMENT '签订日期',
  `remark` VARCHAR(500) DEFAULT NULL COMMENT '备注',
  `create_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `update_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  `create_by` VARCHAR(32) DEFAULT NULL COMMENT '创建人ID',
  `update_by` VARCHAR(32) DEFAULT NULL COMMENT '更新人ID',
  `deleted` TINYINT NOT NULL DEFAULT 0 COMMENT '逻辑删除标识(0-未删除 1-已删除)',
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_contract_no` (`contract_no`),
  KEY `idx_supplier_id` (`supplier_id`),
  KEY `idx_contract_status` (`contract_status`),
  KEY `idx_sign_date` (`sign_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci COMMENT='采购合同主表';
```

### 第四步：输出SQL脚本

## 数据库设计规范要点

### 命名规范
- 【强制】表名、字段名必须使用小写字母或数字，禁止使用数字开头
- 【强制】表名不使用复数名词
- 【强制】禁用保留字（如 `desc`、`order`、`group` 等）
- 【强制】主键索引名为 `pk_字段名`，唯一索引名为 `uk_字段名`，普通索引名为 `idx_字段名`
- 【强制】关联表要以`_rela`结尾，如`scm_purchase_contract_rela`
- 【强制】表名要求模块名强相关，如系统采用`sys`作为前缀，项目管理模块采用`pm`作为前缀等。

### 表设计规范
- 【强制】使用 `InnoDB` 存储引擎
- 【强制】使用 `utf8mb4` 字符集
- 【强制】表必须有主键
- 【强制】禁止使用外键，应用层保证数据一致性
- 【推荐】字段数限制在 20 以内

### 字段设计规范
- 【强制】使用 `VARCHAR` 代替 `CHAR`
- 【强制】使用 `NOT NULL` 并设置默认值
- 【强制】金额必须使用 `DECIMAL` 类型
- 【强制】时间类型使用 `DATETIME` 或 `TIMESTAMP`
- 【推荐】枚举值使用 `CHAR(2)`，需维护枚举类映射
- 【推荐】大文本使用 `TEXT` 类型
- 【推荐】IP 地址使用 `VARCHAR(39)`（支持 IPv6）
- 【强制】在不同的库或表中，要保证所有存储相同数据的列名和列类型必须一致
- 【强制】必须把字段定义为NOT NULL并设默认值，避免NULL值带来的问题

### 索引设计规范
- 【强制】区分度高的字段适合建索引（唯一值越多越好）
- 【强制】不在低区分度字段建索引（如性别）
- 【强制】不在 `WHERE`、`ORDER BY` 不涉及的字段建索引
- 【推荐】联合索引字段数不超过 5 个
- 【推荐】遵循最左前缀原则
- 【推荐】覆盖索引优先

## 示例

**用户输入：**
```
我需要设计一个销售合同管理表，业务规则如下：
- 合同编号唯一，格式：HT+年月日+4位流水号
- 包含客户、合同金额、签订日期、合同状态
- 状态：草稿/执行中/已完成/已终止
- 需要记录创建人和更新人
```

**助手输出：**
```sql
DROP TABLE IF EXISTS `sm_sales_contract`;

CREATE TABLE `sm_sales_contract` (
  `id` VARCHAR(32) NOT NULL COMMENT '主键ID',
  `contract_no` VARCHAR(64) NOT NULL COMMENT '合同编号',
  `customer_id` VARCHAR(32) NOT NULL COMMENT '客户ID',
  `contract_amount` DECIMAL(18,2) NOT NULL COMMENT '合同金额',
  `contract_status` TINYINT NOT NULL DEFAULT 0 COMMENT '合同状态(0-草稿 1-执行中 2-已完成 3-已终止)',
  `sign_date` DATE NOT NULL DEFAULT CURRENT_DATE COMMENT '签订日期',
  `remark` VARCHAR(500) DEFAULT NULL COMMENT '备注',
  `create_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `update_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  `create_by` VARCHAR(32) NOT NULL DEFAULT '' COMMENT '创建人ID',
  `update_by` VARCHAR(32) NOT NULL DEFAULT '' COMMENT '更新人ID',
  `deleted` TINYINT NOT NULL DEFAULT 0 COMMENT '逻辑删除标识(0-未删除 1-已删除)',
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_contract_no` (`contract_no`),
  KEY `idx_customer_id` (`customer_id`),
  KEY `idx_contract_status` (`contract_status`),
  KEY `idx_sign_date` (`sign_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci COMMENT='销售合同主表';
```

## 注意事项

1. **版本兼容性**
   - MySQL 8.0 支持函数索引、降序索引、不可见索引
   - 如需兼容 5.7，避免使用新特性

2. **性能优化**
   - 避免过度索引，每个表的索引数量不超过 5 个
   - 大字段（TEXT/BLOB）单独拆表
   - 考虑分表策略（按时间、按业务）

3. **安全性**
   - 敏感字段加密存储
   - 软删除代替硬删除
   - 审计日志完整性

4. **扩展性**
   - 预留扩展字段
   - JSON 字段用于非结构化数据（MySQL 5.7+）
   - 考虑未来分库分表可能性

## [Additional Markdown]

### README.md

# 数据库设计助手 (tg-mysql-design)

## 功能说明

此 Skill 用于根据业务规则文档和存量 SQL DDL 脚本，设计符合阿里巴巴规范的 MySQL 5.7/8.0 建表语句。

## 使用方法

### 方式一：斜杠命令（推荐）

在对话中直接使用：

```
/database-design
```

然后提供您的业务需求，例如：
```
我需要设计一个商机跟进记录表，包含：跟进人、客户、跟进内容、跟进方式、跟进时间等字段
```

### 方式二：自然触发

当您提到以下关键词时，此 Skill 会自动触发：
- "数据库设计"
- "建表语句"
- "DDL"
- "表结构设计"
- "CREATE TABLE"
- "设计表"

## 输入要求

1. **业务规则文档**（可选）
   - 提供 `.md` 文件路径，包含详细的业务规则说明
   - 格式：字段定义、数据类型、约束条件、业务关系

2. **存量 SQL 脚本**（可选）
   - 提供现有 `.sql` 文件路径
   - 用于参考或重构现有表结构

3. **口头描述**
   - 直接用文字描述业务需求
   - 例如："设计一个订单表，包含订单号、客户、金额、状态"

## 输出内容

1. **标准 DDL 语句**
   - 符合阿里巴巴命名规范
   - 包含完整注释
   - 主键、索引、约束完整

2. **表结构说明**
   - 字段列表及含义
   - 索引设计说明
   - 业务规则说明

3. **最佳实践建议**
   - 性能优化建议
   - 扩展性考虑
   - 兼容性说明

## 支持的特性

- ✅ MySQL 5.7 / 8.0 双版本支持
- ✅ 阿里巴巴数据库设计规范
- ✅ 自动审计字段（创建时间、更新时间等）
- ✅ 智能索引设计
- ✅ 逻辑删除支持
- ✅ 标准字符集设置
- ✅ 业务规则文档解析

## 示例

**输入：**
```
设计一个项目管理表，项目名称、项目经理、开始时间、结束时间、项目状态
状态包括：未开始、进行中、已完成、已延期
```

**输出：**
```sql
DROP TABLE IF EXISTS `pm_project`;

CREATE TABLE `pm_project` (
  `id` VARCHAR(32) NOT NULL COMMENT '主键ID',
  `project_name` VARCHAR(128) NOT NULL COMMENT '项目名称',
  `manager_id` VARCHAR(32) NOT NULL COMMENT '项目经理ID',
  `start_date` DATE DEFAULT NULL COMMENT '开始日期',
  `end_date` DATE DEFAULT NULL COMMENT '结束日期',
  `project_status` TINYINT NOT NULL DEFAULT 0 COMMENT '项目状态(0-未开始 1-进行中 2-已完成 3-已延期)',
  `remark` VARCHAR(500) DEFAULT NULL COMMENT '备注',
  `create_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `update_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  `create_by` VARCHAR(32) DEFAULT NULL COMMENT '创建人ID',
  `update_by` VARCHAR(32) DEFAULT NULL COMMENT '更新人ID',
  `deleted` TINYINT NOT NULL DEFAULT 0 COMMENT '逻辑删除标识(0-未删除 1-已删除)',
  PRIMARY KEY (`id`),
  KEY `idx_manager_id` (`manager_id`),
  KEY `idx_project_status` (`project_status`),
  KEY `idx_start_date` (`start_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci COMMENT='项目管理主表';
```

## 技术规范参考

- [阿里巴巴 Java 开发手册 - 数据规约](https://github.com/alibaba/p3c)
- [MySQL 8.0 官方文档](https://dev.mysql.com/doc/refman/8.0/en/)
- [MySQL 5.7 官方文档](https://dev.mysql.com/doc/refman/5.7/en/)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "2320117707",
  "slug": "tg-mysql-design",
  "displayName": "tg-mysql-design",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1772004341972,
    "commit": "https://github.com/openclaw/skills/commit/bf2adde8bd6c5916c8c99163bad6b6140f3432c1"
  },
  "history": []
}
```

### templates/mysql-table-template.sql

```sql
DROP TABLE IF EXISTS `[module]_[table_name]`;

CREATE TABLE `[module]_[table_name]` (
  `id` VARCHAR(32) NOT NULL COMMENT '主键ID',
  `business_no` VARCHAR(64) NOT NULL COMMENT '业务编号 规则：[模块名]+[日期]+[随机4位数字]',
  `name` VARCHAR(128) NOT NULL COMMENT '名称',
  `business_status` TINYINT NOT NULL DEFAULT 0 COMMENT '状态(0-禁用 1-启用)',
  `business_type` CHAR(2) NOT NULL DEFAULT 0 COMMENT '业务类型(01-采购合同 02-销售合同 03-采购订单 04-销售订单)',
  `enabled` TINYINT NOT NULL DEFAULT 0 COMMENT '是否启用(0-否 1-是)',
  `remark` VARCHAR(1024) DEFAULT NULL COMMENT '备注',
  `create_date` DATE NOT NULL DEFAULT CURRENT_DATE COMMENT '创建日期',
  `create_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `update_time` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  `create_by` VARCHAR(32) DEFAULT NULL COMMENT '创建人ID',
  `update_by` VARCHAR(32) DEFAULT NULL COMMENT '更新人ID',
  `deleted` TINYINT NOT NULL DEFAULT 0 COMMENT '逻辑删除标识(0-未删除 1-已删除)',
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_business_no` (`business_no`),
  KEY `idx_name` (`name`),
  KEY `idx_status` (`business_status`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci COMMENT='[表注释]';
```

