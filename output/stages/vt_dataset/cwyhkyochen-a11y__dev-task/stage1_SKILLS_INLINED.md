---
name: dev-task
description: 开发项目任务管理，支持版本化开发流程。当用户需要启动开发任务、创建新版本、管理项目版本文档时使用。每次启动开发任务必须向用户确认版本编号，按版本号管理代码、开发文档、需求文档、发布配置。严格执行版本归档纪律，封版必须立即归档完整代码和文档。
---

# 开发任务管理 Skill

本 Skill 用于规范化的项目版本管理和开发任务流程。

---

## ⚠️ 版本管理纪律（强制执行）

### 铁律
> **每个版本封版后必须立即归档完整代码和文档！**
> **严禁在没有存档的情况下开始新版本号的开发！**

### 违规后果
- **v1.X 代码永久丢失** — 未归档即开始 v1.X+1 开发
- 无法回滚到中间版本
- 版本历史断档

### 必须归档的内容
| 类别 | 必须文件 | 说明 |
|------|---------|------|
| **代码** | `src/` 目录 | 封版时的完整代码快照 |
| **变更** | `docs/CHANGELOG.md` | 功能列表、Bug修复、已知问题 |
| **需求** | `docs/REQUIREMENTS.md` | 需求规格、功能清单 |
| **运维** | `docs/DEPLOY.md` | 部署步骤、回滚方案、监控方法 |

---

## 项目版本结构规范

```
project-name/
├── [当前开发文件]              # 正在开发的代码
└── versions/                   # ★版本归档目录（不可跳过）
    ├── README.md              # 版本管理说明、当前版本
    ├── v1.0/                  # v1.0 版本（完整归档）
    │   ├── docs/
    │   │   ├── CHANGELOG.md   # 变更日志
    │   │   ├── REQUIREMENTS.md # 需求文档
    │   │   └── DEPLOY.md      # 部署文档
    │   ├── src/               # ★完整代码备份
    │   └── release/           # 发布包（可选）
    ├── v1.1/                  # v1.1 版本（完整归档）
    └── v1.2/                  # v1.2 版本（完整归档）
```

---

## 开发任务启动流程

### Step 1: 确认版本编号（必须）

**必须**向用户确认版本号，格式为 `v主版本.次版本.修订号`：

> "请确认本次开发任务的版本编号（例如：v1.1.0）："

**版本号规则：**
- **主版本号 (X.0.0)**: 重大功能变更、架构调整
- **次版本号 (0.X.0)**: 新增功能、向下兼容  
- **修订号 (0.0.X)**: Bug 修复、小优化

**检查规则：**
- 如果 versions/vX.Y.Z 已存在 → 询问继续开发还是换新版本
- 如果当前开发目录有未归档代码 → **必须先封版上一个版本！**

### Step 2: 检查上一个版本是否已归档

```bash
# 检查最新版本
ls -la versions/ | tail -5

# 如果上一个版本未完成归档，必须提醒用户：
# "⚠️ 警告：上一个版本 vX.Y.Z 尚未封版归档！"
# "必须先完成 vX.Y.Z 的归档，才能开始新版本开发。"
```

### Step 3: 创建新版本目录结构

```bash
# 创建目录
mkdir -p versions/vX.Y.Z/{docs,src,release}

# 初始化文档
cp references/CHANGELOG.template.md versions/vX.Y.Z/docs/CHANGELOG.md
cp references/REQUIREMENTS.template.md versions/vX.Y.Z/docs/REQUIREMENTS.md
cp references/DEPLOY.template.md versions/vX.Y.Z/docs/DEPLOY.md

# 替换版本号占位符
sed -i 's/vX.Y.Z/vX.Y.Z/g' versions/vX.Y.Z/docs/*.md
```

### Step 4: 更新 REQUIREMENTS.md

根据用户描述，填写本次开发的需求：
- 功能需求清单
- 技术规格
- 约束条件

### Step 5: 开始开发

在当前目录进行开发工作。

---

## 版本封版流程（★关键步骤）

### 何时封版
- 功能开发完成
- 测试通过
- 准备部署或发布

### 封版检查清单

**必须完成以下所有项，缺一不可：**

- [ ] **CHANGELOG.md** 已更新
  - [ ] 新增功能列表
  - [ ] Bug 修复记录
  - [ ] 已知问题说明
  - [ ] 部署日期

- [ ] **REQUIREMENTS.md** 已更新
  - [ ] 需求完成情况
  - [ ] 功能清单核对

- [ ] **DEPLOY.md** 已更新
  - [ ] 部署步骤
  - [ ] 环境要求
  - [ ] 回滚方案

- [ ] **代码已归档**
  ```bash
  cp -r client versions/vX.Y.Z/src/
  cp -r server versions/vX.Y.Z/src/
  cp package.json versions/vX.Y.Z/src/
  cp [其他必要文件] versions/vX.Y.Z/src/
  ```

- [ ] **versions/README.md** 已更新
  - 当前版本信息
  - 版本历史记录

### 封版命令

```bash
#!/bin/bash
VERSION=$1  # 传入版本号，如 v1.1.0

echo "=== 版本封版: $VERSION ==="

# 1. 验证文档存在
for doc in CHANGELOG REQUIREMENTS DEPLOY; do
    if [ ! -f "versions/$VERSION/docs/${doc}.md" ]; then
        echo "❌ 错误: ${doc}.md 不存在！"
        exit 1
    fi
done

# 2. 归档代码
echo "归档代码..."
cp -r client versions/$VERSION/src/
cp -r server versions/$VERSION/src/
cp package.json versions/$VERSION/src/ 2>/dev/null || true

# 3. 验证归档
if [ -d "versions/$VERSION/src/client" ] && [ -d "versions/$VERSION/src/server" ]; then
    echo "✅ 版本 $VERSION 封版完成！"
else
    echo "❌ 归档失败！"
    exit 1
fi
```

---

## 版本回滚

```bash
VERSION=$1  # 目标版本

echo "回滚到 $VERSION..."

# 1. 停止服务
pm2 stop [服务名]

# 2. 验证版本存在
if [ ! -d "versions/$VERSION/src" ]; then
    echo "❌ 版本 $VERSION 代码不存在！"
    exit 1
fi

# 3. 恢复代码
cp -r versions/$VERSION/src/* ./

# 4. 重新安装依赖
npm install

# 5. 启动服务
pm2 start [服务名]

echo "✅ 已回滚到 $VERSION"
```

---

## 参考模板

文档模板位于 `references/doc-templates/`：

| 模板文件 | 用途 | 输出位置 |
|---------|------|---------|
| `CHANGELOG.template.md` | 变更日志 | `docs/CHANGELOG.md` |
| `REQUIREMENTS.template.md` | 需求文档 | `docs/REQUIREMENTS.md` |
| `DEPLOY.template.md` | 部署说明 | `docs/DEPLOY.md` |

---

## 违规处理

如果发现以下情况，必须立即纠正：

| 违规情况 | 处理方式 |
|---------|---------|
| 未归档即开始新版本 | **立即停止**，先完成上一个版本归档 |
| 缺少 CHANGELOG.md | 补充编写，记录变更 |
| 缺少 REQUIREMENTS.md | 补充编写，明确需求 |
| 缺少 DEPLOY.md | 补充编写，确保可部署 |
| src/ 目录为空或不完整 | 重新归档完整代码 |

---

## 一句话总结

> **封版必归档，文档不能少，跳过是违规！**

## [Additional Markdown]

### references/CHANGELOG.template.md

# CHANGELOG - vX.Y.Z

## 版本信息

- **版本号**: vX.Y.Z
- **发布日期**: YYYY-MM-DD
- **状态**: 开发中/测试中/稳定版
- **部署地址**: http://xxx.xxx.xxx.xxx:PORT

## 功能列表

### 新增功能
- ✅ 功能1 - 功能描述
- ✅ 功能2 - 功能描述

### 优化改进
- ⚡ 优化1 - 优化描述
- ⚡ 优化2 - 优化描述

### Bug 修复
- 🐛 修复1 - 修复描述
- 🐛 修复2 - 修复描述

## 已知问题

- ⚠️ 问题1 - 问题描述及影响
- ⚠️ 问题2 - 问题描述及影响

## 后续优化方向

1. 优化方向1
2. 优化方向2
3. 优化方向3

### references/DEPLOY.template.md

# DEPLOY - vX.Y.Z

## 部署环境

- **服务器**: VPS / 云服务器
- **操作系统**: Ubuntu 20.04 / CentOS 8
- **运行时**: Node.js >= 18 / Python >= 3.9
- **端口**: XXXX

## 部署步骤

### 1. 安装依赖

```bash
cd /path/to/project
npm install  # 或 pip install -r requirements.txt
```

### 2. 配置环境

```bash
# 编辑配置文件
cp .env.example .env
vim .env
```

### 3. 启动服务

```bash
npm start  # 或 python server.py
```

### 4. 后台运行（生产环境）

使用 PM2：

```bash
npm install -g pm2
pm2 start server.js --name project-name
pm2 save
pm2 startup
```

或使用 systemd：

```bash
cat > /etc/systemd/system/project-name.service << EOF
[Unit]
Description=Project Name
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/path/to/project
ExecStart=/usr/bin/node server.js
Restart=on-failure

[Install]
WantedBy=multi-user.target
EOF

systemctl enable project-name
systemctl start project-name
```

## 回滚方案

如需要回滚到 vX.Y.Z：

```bash
cd /path/to/project

# 停止服务
pm2 stop project-name

# 恢复代码
cp -r versions/vX.Y.Z/src/* ./

# 重新安装依赖
npm install

# 启动服务
pm2 start project-name
```

## 监控

### 查看日志

```bash
# PM2 日志
pm2 logs project-name

# 直接查看
journalctl -u project-name -f
```

### 健康检查

```bash
curl http://localhost:PORT/health
```

## 备份策略

定期备份 versions 目录：

```bash
tar czf backup-project-$(date +%Y%m%d).tar.gz versions/
```

### references/REQUIREMENTS.template.md

# REQUIREMENTS - vX.Y.Z

## 项目概述

项目名称：XXX
项目描述：一句话描述项目用途

## 功能需求

### 1. 模块一
- **FR-001**: 需求描述
- **FR-002**: 需求描述
- **FR-003**: 需求描述

### 2. 模块二
- **FR-004**: 需求描述
- **FR-005**: 需求描述

## 非功能需求

### 性能
- **NFR-001**: 性能指标
- **NFR-002**: 性能指标

### 安全
- **NFR-003**: 安全要求

### 兼容性
- **NFR-004**: 兼容性要求

## 技术规格

### 后端
- 技术栈：Node.js / Python / Go
- 框架：Express / FastAPI / Gin
- 数据库：SQLite / PostgreSQL / MongoDB

### 前端
- 技术栈：React / Vue / 原生
- UI 库：Ant Design / Element Plus / Tailwind

### API
- 接口规范：RESTful / GraphQL
- 认证方式：JWT / Session / OAuth

## 约束条件

- 约束1
- 约束2


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cwyhkyochen-a11y",
  "slug": "dev-task",
  "displayName": "Dev Task",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771739371238,
    "commit": "https://github.com/openclaw/skills/commit/c32dc68b2e4839d2143752d59b29645b494cf3bf"
  },
  "history": []
}
```

### scripts/init-version.sh

```shell
#!/bin/bash
# 初始化新版本目录结构
# 用法: ./init-version.sh <项目路径> <版本号>

PROJECT_PATH=$1
VERSION=$2

if [ -z "$PROJECT_PATH" ] || [ -z "$VERSION" ]; then
    echo "Usage: $0 <项目路径> <版本号>"
    echo "Example: $0 ./my-project v1.1.0"
    exit 1
fi

if [ ! -d "$PROJECT_PATH" ]; then
    echo "Error: Project path does not exist: $PROJECT_PATH"
    exit 1
fi

cd "$PROJECT_PATH"

# 创建版本目录
echo "Creating version directory: versions/$VERSION"
mkdir -p "versions/$VERSION"/{docs,src,release}

# 获取 skill 模板路径
SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"
TEMPLATE_DIR="$SKILL_DIR/references"

# 复制文档模板
echo "Creating documentation..."
cp "$TEMPLATE_DIR/CHANGELOG.template.md" "versions/$VERSION/docs/CHANGELOG.md"
cp "$TEMPLATE_DIR/REQUIREMENTS.template.md" "versions/$VERSION/docs/REQUIREMENTS.md"
cp "$TEMPLATE_DIR/DEPLOY.template.md" "versions/$VERSION/docs/DEPLOY.md"

# 替换版本号占位符
sed -i "s/vX.Y.Z/$VERSION/g" "versions/$VERSION/docs/"*.md

# 备份当前代码
echo "Backing up current code..."
# 根据项目类型备份不同文件
if [ -f "package.json" ]; then
    # Node.js 项目
    cp package.json "versions/$VERSION/src/"
    [ -f "server.js" ] && cp server.js "versions/$VERSION/src/"
    [ -f "app.js" ] && cp app.js "versions/$VERSION/src/"
    [ -d "public" ] && cp -r public "versions/$VERSION/src/"
    [ -d "src" ] && cp -r src "versions/$VERSION/src/source"
fi

echo "✅ Version $VERSION initialized successfully!"
echo ""
echo "Next steps:"
echo "1. Edit versions/$VERSION/docs/REQUIREMENTS.md - Define requirements"
echo "2. Start development"
echo "3. Update versions/$VERSION/docs/CHANGELOG.md - Track changes"
echo "4. Complete versions/$VERSION/docs/DEPLOY.md - Deployment guide"
```

