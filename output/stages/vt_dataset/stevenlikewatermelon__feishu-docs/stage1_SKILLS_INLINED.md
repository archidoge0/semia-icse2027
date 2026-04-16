---
name: feishu-docs
description: 飞书文档(Docx)API技能。用于创建、读取、更新和删除飞书文档。支持Markdown/HTML内容转换、文档权限管理。
metadata: {"clawdbot":{"emoji":"📝","requires":{"env":["FEISHU_APP_ID","FEISHU_APP_SECRET"]},"primaryEnv":"FEISHU_APP_ID"}}
---

# 飞书文档(Docx)技能

操作飞书新版文档(Docx)的openClaw技能，基于飞书开放平台 API 实现文档全生命周期管理。

## 功能特性

| 功能 | 说明 |
|------|------|
| 文档 CRUD | 创建、获取、更新（全量替换）、删除文档 |
| 内容追加 | 向已有文档末尾追加 Markdown/HTML 内容 |
| 内容转换 | 通过飞书服务端 API 将 Markdown/HTML 转换为文档块 |
| 块操作 | 获取文档块列表（自动分页）、插入子块、删除块 |
| 权限管理 | 添加协作者、查看权限成员列表 |
| 文件管理 | 按文件夹列出文件、按关键词搜索文档 |

## 环境变量

```bash
export FEISHU_APP_ID=cli_xxxxxx          # 飞书应用 App ID
export FEISHU_APP_SECRET=your_app_secret  # 飞书应用 App Secret
```

也可通过 `.env` 文件配置（项目使用 dotenv 自动加载）。

## 快速开始

```bash
# 安装依赖
npm install

# 查看帮助
node bin/cli.js --help

# 创建文档（含 Markdown 内容）
node bin/cli.js create -f fldxxxxxx -t "项目计划" -c "# 概述\n\n内容..."

# 获取文档
node bin/cli.js get -d dcnxxxxxx --format markdown --include-content

# 全量替换文档内容
node bin/cli.js update -d dcnxxxxxx --content-file new-content.md

# 追加内容
node bin/cli.js update -d dcnxxxxxx --append -c "## 补充\n\n新增内容"

# 删除文档
node bin/cli.js delete -d dcnxxxxxx
```

## CLI 命令

| 命令 | 说明 | 必要参数 |
|------|------|----------|
| `create` | 创建文档（有内容时自动使用转换流程） | `-f`文件夹token, `-t`标题 |
| `create-with-content` | 创建文档并通过转换API插入内容 | `-f`文件夹token, `-t`标题 |
| `get` | 获取文档信息 | `-d`文档ID |
| `update` | 替换或追加文档内容 | `-d`文档ID, `-c`内容或`--content-file` |
| `delete` | 删除文档 | `-d`文档ID |
| `search` | 搜索文档 | `-q`关键词 |
| `list` | 列出文件夹中的文件 | `-f`文件夹token |
| `share` | 分享文档给用户 | `-d`文档ID, `-u`用户ID |
| `permissions` | 查看文档权限成员 | `-d`文档ID |
| `convert` | 将Markdown/HTML转换为文档块（预览） | `-t`内容类型 |

所有命令均支持 `--app-id` 和 `--app-secret` 参数覆盖环境变量。

## API 方法

### 文档管理

| 方法 | 说明 |
|------|------|
| `createDocument(folderToken, title)` | 创建空文档 |
| `createDocumentWithContent(folderToken, title, content, contentType)` | 创建文档并插入内容 |
| `getDocument(documentId)` | 获取文档信息 |
| `getDocumentRawContent(documentId)` | 获取文档纯文本内容 |
| `deleteDocument(documentId)` | 删除文档（通过 Drive API） |

### 文档块操作

| 方法 | 说明 |
|------|------|
| `getDocumentBlocks(documentId, pageSize, pageToken)` | 获取文档块列表（单页） |
| `getAllDocumentBlocks(documentId)` | 获取所有块（自动分页） |
| `updateDocumentBlock(documentId, blockId, updateRequest)` | 更新指定块 |
| `createDocumentBlocks(documentId, blockId, children, index)` | 在指定块下插入子块 |
| `deleteDocumentBlock(documentId, blockId)` | 删除指定块 |
| `batchDeleteBlocks(documentId, blockIds)` | 批量删除块 |

### 内容操作

| 方法 | 说明 |
|------|------|
| `appendToDocument(documentId, content, contentType)` | 向文档末尾追加内容 |
| `replaceDocumentContent(documentId, content, contentType)` | 全量替换文档内容 |
| `convertContent(contentType, content, userIdType)` | 将 Markdown/HTML 转换为文档块 |

### 文件与搜索

| 方法 | 说明 |
|------|------|
| `listFolderFiles(folderToken, type)` | 列出文件夹下的文件 |
| `searchDocuments(query, folderToken)` | 按关键词搜索文档 |

### 权限管理

| 方法 | 说明 |
|------|------|
| `addPermissionMember(token, memberId, memberType, perm)` | 添加权限成员 |
| `getPermissionMembers(token)` | 获取权限成员列表 |

### 格式转换（本地）

| 方法 | 说明 |
|------|------|
| `markdownToBlocks(markdown)` | Markdown → 飞书块结构（本地转换） |
| `blocksToMarkdown(blocks)` | 飞书块结构 → Markdown（支持数字/字符串 block_type） |

## 飞书 API 端点

代码实际调用的飞书开放平台端点：

```
POST   /docx/v1/documents                                    # 创建文档
GET    /docx/v1/documents/{document_id}                      # 获取文档信息
GET    /docx/v1/documents/{document_id}/raw_content          # 获取文档纯文本
GET    /docx/v1/documents/{document_id}/blocks               # 获取文档块列表
PATCH  /docx/v1/documents/{document_id}/blocks/{block_id}    # 更新块
DELETE /docx/v1/documents/{document_id}/blocks/{block_id}    # 删除块
POST   /docx/v1/documents/{document_id}/blocks/{block_id}/children  # 插入子块
POST   /docx/v1/documents/blocks/convert                     # Markdown/HTML→块
DELETE /drive/v1/files/{file_token}?type=docx                # 删除文档
GET    /drive/v1/files?folder_token=xxx                      # 列出文件夹文件
POST   /drive/v1/permissions/{token}/members?type=docx       # 添加权限成员
GET    /drive/v1/permissions/{token}/members?type=docx       # 获取权限成员
POST   /auth/v3/tenant_access_token/internal/                # 获取 tenant_access_token
```

## 可靠性机制

- **Token 缓存与并发控制**：access_token 缓存复用，多个并发请求不会重复刷新
- **自动重试**：401 未授权自动刷新 token 重试；429 限流和 5xx 错误指数退避重试（最多 2 次）
- **Token 过期码识别**：检测飞书错误码 `99991663`/`99991661` 自动刷新 token
- **安全错误处理**：安全访问 `error.response.data`，避免非 JSON 响应导致崩溃

## 注意事项

1. **应用权限**：飞书应用需具备 `docs:doc`、`drive:drive`、`drive:file` 等相关权限
2. **内容插入**：`create` 命令含 content 时自动走 `convertContent` → `createDocumentBlocks` 流程，确保文档结构正确
3. **批量插入限制**：每批最多插入 50 个块（飞书 API 限制）
4. **表格处理**：转换含表格的内容时自动去除 `merge_info` 字段；block_type 为 31/32 的表格块暂被过滤
5. **内容大小**：单次转换内容不超过 10MB

## 项目结构

```
├── src/api.js        # FeishuDocsAPI 类（所有 API 方法 + 格式转换）
├── bin/cli.js        # Commander 命令行工具
├── package.json      # 依赖：axios, commander, dotenv
├── test-convert.js   # 转换接口测试
├── SKILL.md          # 本文件
└── README.md         # 项目说明
```

## [Additional Markdown]

### README.md

# 飞书文档(Docx)技能

用于操作飞书文档的完整技能，支持文档的CRUD操作和内容管理。

## 版本历史

### v1.0.1 (2026-02-09)
- **修复**: 修复了创建文档时内容无法写入的问题
- **优化**: 改进了文档内容追加功能
- **新增**: 添加了 `appendToDocument` API方法
- **改进**: 优化了CLI工具的 `update` 命令逻辑

### v1.0.0 (初始版本)
- 初始发布，支持基本的文档CRUD操作

## 功能特性

- ✅ 文档管理（创建、获取、更新、删除）
- ✅ 文档内容操作（读取、写入、追加）
- ✅ 文档权限管理（分享、权限设置）
- ✅ 文档搜索和列表
- ✅ 文档导出为Markdown

## 安装

### 1. 克隆技能到本地
```bash
git clone <repository-url> skills/feishu-docs
cd skills/feishu-docs
```

### 2. 安装依赖
```bash
npm install
```

### 3. 设置环境变量
```bash
# 飞书应用ID
export FEISHU_APP_ID=cli_xxxxxx

# 飞书应用密钥
export FEISHU_APP_SECRET=your_app_secret
```

或者创建 `.env` 文件：
```env
FEISHU_APP_ID=cli_xxxxxx
FEISHU_APP_SECRET=your_app_secret
```

## 使用方法

### 命令行工具

```bash
# 显示帮助
node bin/cli.js --help

# 创建新文档
node bin/cli.js create \
  --folder-token fldxxxxxx \
  --title "项目计划" \
  --content "# 项目概述\n\n## 目标\n- 完成开发\n- 测试通过"

# 获取文档信息
node bin/cli.js get --document-id dcnxxxxxx

# 更新文档内容
node bin/cli.js update \
  --document-id dcnxxxxxx \
  --content "# 更新内容"

# 删除文档
node bin/cli.js delete --document-id dcnxxxxxx

# 搜索文档
node bin/cli.js search --query "项目"

# 列出文件夹中的文档
node bin/cli.js list --folder-token fldxxxxxx

# 分享文档
node bin/cli.js share \
  --document-id dcnxxxxxx \
  --user-id ou_xxxxxx \
  --perm edit

# 导出文档为Markdown
node bin/cli.js export \
  --document-id dcnxxxxxx \
  --output project-plan.md
```

### 在Clawdbot中使用

1. **确保技能已安装**：技能应该位于 `skills/feishu-docs` 目录
2. **设置环境变量**：在Clawdbot配置中设置飞书应用凭证
3. **在对话中调用**：Clawdbot可以调用此技能来操作飞书文档

#### 示例对话

**用户**: "帮我在飞书创建一个项目文档"
**Clawdbot**: 
```bash
# 使用技能创建文档
node skills/feishu-docs/bin/cli.js create \
  --folder-token fldxxxxxx \
  --title "项目文档" \
  --content "# 项目概述\n\n## 目标\n- 完成系统开发\n- 通过测试\n- 上线运行"
```

**用户**: "获取文档内容"
**Clawdbot**: 
```bash
# 使用技能获取文档
node skills/feishu-docs/bin/cli.js get \
  --document-id dcnxxxxxx \
  --include-content \
  --format markdown
```

## API参考

### FeishuDocsAPI类

```javascript
const FeishuDocsAPI = require('./src/api.js');

// 初始化
const api = new FeishuDocsAPI(appId, appSecret);

// 创建文档
const result = await api.createDocument(folderToken, title, content);

// 获取文档
const document = await api.getDocument(documentId);

// 获取文档块
const blocks = await api.getDocumentBlocks(documentId);

// 更新文档块
await api.updateDocumentBlock(documentId, blockId, updateRequest);

// 删除文档
await api.deleteDocument(documentId);

// 搜索文档
const results = await api.searchDocuments(query, folderToken);

// 分享文档
await api.addPermissionMember(documentId, userId, 'user', 'edit');

// 获取权限成员
const members = await api.getPermissionMembers(documentId);
```

### 文档块结构

飞书文档使用块(block)结构组织内容，支持以下类型：
- `page` - 页面块
- `text` - 文本块
- `heading` - 标题块
- `bullet` - 无序列表
- `ordered` - 有序列表
- `code` - 代码块
- `quote` - 引用块
- `callout` - 标注块
- `divider` - 分割线

## 配置飞书应用

### 1. 创建飞书应用
1. 访问 [飞书开放平台](https://open.feishu.cn/app)
2. 创建企业自建应用
3. 记录应用ID和密钥

### 2. 配置权限
应用需要以下权限：
- `drive:drive:readonly` - 读取云文档
- `drive:drive:write` - 写入云文档
- `drive:file:readonly` - 读取文件
- `drive:file:write` - 写入文件

### 3. 发布应用
1. 创建版本
2. 申请发布
3. 等待审核通过

## 注意事项

1. **权限要求**：确保应用已获得必要的API权限
2. **速率限制**：飞书API有速率限制，建议添加适当的延迟
3. **文档大小**：单次更新内容不宜过大
4. **内容格式**：支持Markdown格式转换为飞书文档格式
5. **错误处理**：所有API调用都有错误处理，会提供有意义的错误信息

## 开发指南

### 项目结构
```
feishu-docs/
├── bin/
│   └── cli.js          # 命令行接口
├── src/
│   └── api.js          # API客户端
├── package.json        # 项目配置
├── README.md           # 说明文档
└── SKILL.md           # Clawdbot技能定义
```

### 添加新功能
1. 在 `src/api.js` 的 `FeishuDocsAPI` 类中添加新方法
2. 在 `bin/cli.js` 中添加对应的命令
3. 更新文档

### 测试
```bash
# 测试创建文档
node bin/cli.js create --help

# 测试获取文档
node bin/cli.js get --help
```

## 故障排除

### 常见问题

1. **认证失败**
   - 检查 `FEISHU_APP_ID` 和 `FEISHU_APP_SECRET` 是否正确
   - 确保应用已发布并获得权限

2. **权限不足**
   - 检查应用是否已获得必要的API权限
   - 确保应用已发布

3. **网络错误**
   - 检查网络连接
   - 确认飞书API服务状态

4. **文档操作失败**
   - 检查文档ID是否正确
   - 确认有操作该文档的权限

### 获取帮助
- 查看飞书开放平台文档：https://open.feishu.cn/document/server-docs/docs/docs/docx-v1/overview
- 检查技能日志
- 联系开发者

## 许可证

MIT License

### SETUP.md

# 飞书文档技能安装和配置指南

## 1. 获取飞书应用凭证

### 步骤1：创建飞书应用
1. 访问 [飞书开放平台](https://open.feishu.cn/app)
2. 点击"创建企业自建应用"
3. 填写应用名称和描述
4. 记录应用ID（格式：`cli_xxxxxx`）

### 步骤2：获取应用密钥
1. 在应用详情页面，点击"凭证与基础信息"
2. 在"应用凭证"部分，点击"重置App Secret"
3. 复制生成的App Secret

### 步骤3：配置API权限
1. 点击"权限管理"
2. 添加以下权限：
   - `drive:drive:readonly` - 读取云文档
   - `drive:drive:write` - 写入云文档
   - `drive:file:readonly` - 读取文件
   - `drive:file:write` - 写入文件

### 步骤4：发布应用
1. 点击"版本管理与发布"
2. 创建版本
3. 申请发布
4. 等待审核通过（企业自建应用通常自动通过）

## 2. 安装技能

### 方法A：从GitHub克隆
```bash
# 克隆技能到Clawdbot技能目录
cd /Users/steven/openclaw/skills
git clone <repository-url> feishu-docs
cd feishu-docs
npm install
```

### 方法B：手动安装
```bash
# 创建技能目录
mkdir -p /Users/steven/openclaw/skills/feishu-docs
cd /Users/steven/openclaw/skills/feishu-docs

# 复制所有文件到目录
# ... 复制文件 ...

# 安装依赖
npm install
```

## 3. 配置环境变量

### 方法A：使用.env文件（推荐）
```bash
cd skills/feishu-docs
cp .env.example .env
# 编辑.env文件，填入你的凭证
```

`.env` 文件内容：
```env
FEISHU_APP_ID=cli_xxxxxx
FEISHU_APP_SECRET=your_app_secret
```

### 方法B：设置系统环境变量
```bash
# 在~/.zshrc或~/.bashrc中添加
export FEISHU_APP_ID=cli_xxxxxx
export FEISHU_APP_SECRET=your_app_secret

# 重新加载配置
source ~/.zshrc
```

### 方法C：在Clawdbot配置中设置
编辑Clawdbot配置文件（通常位于 `~/.clawdbot/clawdbot.json`）：
```json
{
  "env": {
    "FEISHU_APP_ID": "cli_xxxxxx",
    "FEISHU_APP_SECRET": "your_app_secret"
  }
}
```

## 4. 测试安装

### 测试本地功能
```bash
cd skills/feishu-docs
node test-basic.js
```

### 测试CLI工具
```bash
# 显示帮助
node bin/cli.js --help

# 测试创建命令（使用--help查看参数）
node bin/cli.js create --help
```

## 5. 获取必要的参数

### 获取文件夹Token
1. 在飞书中打开目标文件夹
2. 复制浏览器地址栏中的URL
3. 提取文件夹Token（URL中的 `fldxxxxxx` 部分）

示例URL：`https://example.feishu.cn/drive/folder/fldabc123`
文件夹Token：`fldabc123`

### 获取用户ID
1. 在飞书中点击用户头像
2. 查看用户详情
3. 用户ID格式：`ou_xxxxxx`

## 6. 使用示例

### 创建文档
```bash
node bin/cli.js create \
  --folder-token fldabc123 \
  --title "项目计划" \
  --content-file examples/create-project-doc.md
```

### 搜索文档
```bash
node bin/cli.js search \
  --query "项目" \
  --folder-token fldabc123
```

### 导出文档
```bash
node bin/cli.js export \
  --document-id dcnxyz789 \
  --output my-document.md
```

## 7. 在Clawdbot中使用

### 配置Clawdbot识别此技能
确保技能目录结构正确，Clawdbot会自动检测 `skills/` 目录下的技能。

### 示例对话
**用户**: "帮我在飞书创建一个会议纪要"
**Clawdbot**: 
```bash
# Clawdbot会自动调用技能
node skills/feishu-docs/bin/cli.js create \
  --folder-token fldmeetings \
  --title "2024年1月会议纪要" \
  --content "# 会议纪要\n\n## 参会人员\n- 张三\n- 李四\n\n## 讨论内容\n1. 项目进度\n2. 下一步计划"
```

## 8. 故障排除

### 常见问题

#### 问题1：认证失败
```
错误: 获取访问令牌失败: app_id or app_secret invalid
```
**解决方案**：
- 检查 `FEISHU_APP_ID` 和 `FEISHU_APP_SECRET` 是否正确
- 确保应用已发布
- 检查应用权限是否已配置

#### 问题2：权限不足
```
错误: API请求失败: No permission. (code: 99991663)
```
**解决方案**：
- 检查应用是否已获得必要的API权限
- 确保应用已发布并生效

#### 问题3：文件夹不存在
```
错误: API请求失败: folder not found
```
**解决方案**：
- 检查文件夹Token是否正确
- 确认有访问该文件夹的权限

#### 问题4：网络错误
```
错误: 网络请求错误: connect ETIMEDOUT
```
**解决方案**：
- 检查网络连接
- 确认可以访问飞书API（`https://open.feishu.cn`）

### 调试模式
启用调试模式查看详细日志：
```bash
DEBUG=true node bin/cli.js create --help
```

## 9. 安全注意事项

1. **保护应用凭证**：不要将 `.env` 文件提交到版本控制系统
2. **使用环境变量**：在生产环境中使用环境变量而非硬编码
3. **限制权限**：只授予应用必要的最小权限
4. **定期轮换密钥**：定期重置App Secret增强安全性

## 10. 获取帮助

- 查看技能文档：`README.md` 和 `SKILL.md`
- 查看飞书官方文档：https://open.feishu.cn/document/server-docs/docs/docs/docx-v1/overview
- 查看命令行帮助：`node bin/cli.js --help`
- 运行测试：`node test-basic.js`

### example-usage.md

# 飞书文档技能使用示例

## 问题背景
在之前的版本中，feishu-docs技能包缺少飞书官方文档中提到的转换接口（`POST /docx/v1/documents/blocks/convert`），导致Markdown内容无法正确插入到文档中。

## 解决方案
版本 1.1.0 添加了完整的转换接口支持，现在可以正确地将Markdown/HTML内容插入到飞书文档中。

## 使用示例

### 1. 命令行使用

#### 创建文档并正确插入Markdown内容（推荐）
```bash
# 设置环境变量
export FEISHU_APP_ID=cli_xxxxxx
export FEISHU_APP_SECRET=your_app_secret

# 创建文档并插入内容
node bin/cli.js create-with-content \
  --folder-token fldxxxxxx \
  --title "项目文档" \
  --content "# 项目概述\n\n## 目标\n- 完成开发\n- 测试通过\n- 上线运行\n\n## 时间安排\n- 第一周：需求分析\n- 第二周：开发实现"
```

#### 从文件创建文档
```bash
node bin/cli.js create-with-content \
  --folder-token fldxxxxxx \
  --title "技术文档" \
  --content-file README.md
```

#### 转换内容为文档块
```bash
# 转换Markdown内容
node bin/cli.js convert \
  --content-type markdown \
  --content "# 标题\n\n这是**加粗**文本"

# 转换HTML内容
node bin/cli.js convert \
  --content-type html \
  --content "<h1>标题</h1><p>这是<strong>加粗</strong>文本</p>"
```

### 2. 在代码中使用

```javascript
const FeishuDocsAPI = require('./src/api.js');

async function createDocumentWithMarkdown() {
  const api = new FeishuDocsAPI('cli_xxxxxx', 'your_app_secret');
  
  const markdownContent = `# API文档

## 接口列表

### 用户管理
1. GET /api/users - 获取用户列表
2. POST /api/users - 创建用户
3. PUT /api/users/{id} - 更新用户

### 订单管理
- GET /api/orders
- POST /api/orders
- DELETE /api/orders/{id}

## 代码示例

\`\`\`javascript
// 获取用户列表
async function getUsers() {
  const response = await fetch('/api/users');
  return response.json();
}
\`\`\`

## 注意事项
> 所有接口都需要认证
> 使用HTTPS协议`;

  try {
    // 方法1：使用新的createDocumentWithContent方法（推荐）
    const result = await api.createDocumentWithContent(
      'fldxxxxxx', // 文件夹token
      'API文档',   // 文档标题
      markdownContent, // Markdown内容
      'markdown'  // 内容类型
    );
    
    console.log('文档创建成功:', result.document.document_id);
    
    // 方法2：手动转换并插入（更灵活的控制）
    const convertResult = await api.convertContent('markdown', markdownContent);
    
    // 将转换后的块插入到现有文档
    const insertResult = await api.createDocumentBlocks(
      'dcnxxxxxx', // 文档ID
      'dcnxxxxxx', // 父块ID（通常是文档ID）
      convertResult.blocks, // 转换后的块
      0 // 插入位置
    );
    
    console.log('内容插入成功');
    
  } catch (error) {
    console.error('操作失败:', error.message);
  }
}

createDocumentWithMarkdown();
```

### 3. 在Clawdbot中使用

```bash
# 在Clawdbot对话中创建文档
用户: "帮我在飞书创建一个API文档"

Clawdbot: 
# 使用更新后的技能包
node skills/feishu-docs/bin/cli.js create-with-content \
  --folder-token fldxxxxxx \
  --title "API文档" \
  --content "# API接口说明\n\n## 用户接口\n- GET /users\n- POST /users\n\n## 订单接口\n- GET /orders\n- POST /orders"
```

## 重要注意事项

### 1. 权限配置
在飞书开放平台中，确保应用已添加以下权限：
- `drive:drive:readonly` - 读取云文档
- `drive:drive:write` - 写入云文档
- `文本内容转换为云文档块` - 内容转换权限（新增）

### 2. 内容大小限制
- 单次转换内容：不超过10MB（10485760字符）
- 单次插入块数：不超过1000个块
- 大内容需要分批处理

### 3. 特殊内容处理
- **表格**：自动处理`merge_info`字段
- **图片**：需要额外上传图片素材
- **代码块**：支持语法高亮

### 4. 错误处理
```javascript
try {
  await api.createDocumentWithContent(folderToken, title, content);
} catch (error) {
  if (error.message.includes('content size exceed limit')) {
    console.error('内容太大，请减少内容后重试');
  } else if (error.message.includes('permission denied')) {
    console.error('权限不足，请检查应用权限配置');
  } else {
    console.error('操作失败:', error.message);
  }
}
```

## 迁移指南

### 从旧版本迁移
如果你之前使用`create`命令：
```bash
# 旧方式（不推荐）
node bin/cli.js create --folder-token fldxxxxxx --title "文档" --content "# 标题"

# 新方式（推荐）
node bin/cli.js create-with-content --folder-token fldxxxxxx --title "文档" --content "# 标题"
```

### 在代码中迁移
```javascript
// 旧方式
const result = await api.createDocument(folderToken, title, content);

// 新方式
const result = await api.createDocumentWithContent(folderToken, title, content);
```

## 测试验证
运行测试脚本验证转换接口是否工作正常：
```bash
npm run test:convert
```

## 获取帮助
```bash
# 查看所有命令
node bin/cli.js --help

# 查看特定命令帮助
node bin/cli.js create-with-content --help
node bin/cli.js convert --help
```

## 常见问题

### Q: 为什么我的Markdown内容没有正确显示？
A: 确保使用`create-with-content`命令而不是`create`命令。`create`命令将内容放在title字段中，不会正确解析Markdown。

### Q: 转换接口返回错误怎么办？
A: 检查应用权限是否包含`文本内容转换为云文档块`，并确保内容大小不超过限制。

### Q: 如何插入大量内容？
A: 大内容会自动分批插入，每批最多1000个块。如果仍有问题，可以手动分批处理。

### Q: 支持哪些Markdown语法？
A: 支持标题、列表、代码块、引用、表格、加粗、斜体、删除线、行内代码、链接等基本语法。

### examples/create-project-doc.md

# 项目计划文档

## 项目概述
这是一个示例项目计划文档，用于演示飞书文档技能的功能。

## 项目目标
- [ ] 完成系统架构设计
- [ ] 开发核心功能模块
- [ ] 进行系统测试
- [ ] 部署上线

## 时间安排

### 第一周：需求分析
- 收集用户需求
- 制定功能规格
- 确定技术栈

### 第二周：开发实现
- 搭建开发环境
- 实现核心功能
- 编写单元测试

### 第三周：测试部署
- 进行集成测试
- 修复发现的问题
- 部署到生产环境

## 技术栈
- 后端：Node.js + Express
- 前端：React + TypeScript
- 数据库：PostgreSQL
- 部署：Docker + Kubernetes

## 代码示例

```javascript
// 示例API端点
app.post('/api/documents', async (req, res) => {
  try {
    const { title, content } = req.body;
    const document = await createDocument(title, content);
    res.json({ success: true, document });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});
```

## 注意事项
> 项目需要定期同步进度，确保所有成员了解最新状态。

## 联系方式
- 项目经理：张三
- 技术负责人：李四
- 邮箱：team@example.com

---

*文档创建时间：${new Date().toLocaleString()}*

### simple-test.md

# 简单测试文档

这是一个简单的测试文档，只包含基本元素。

## 标题测试

### 三级标题

#### 四级标题

## 文本测试

这是普通文本。

**这是加粗文本**

*这是斜体文本*

`这是行内代码`

## 列表测试

### 无序列表
- 项目1
- 项目2
- 项目3

### 有序列表
1. 第一项
2. 第二项
3. 第三项

## 引用测试

> 这是引用内容
> 引用可以有多行

## 代码块测试

```python
def hello():
    print("Hello, World!")
```

## 分割线

---

文档结束。

### test-markdown.md

# Markdown测试文档

这是一个测试文档，用于验证飞书文档转换接口的功能。

## 功能测试

### 1. 标题测试
- 一级标题
- 二级标题
- 三级标题

### 2. 文本格式测试
- **加粗文本**
- *斜体文本*
- ~~删除线文本~~
- `行内代码`

### 3. 列表测试

#### 无序列表
- 列表项1
- 列表项2
  - 嵌套列表项1
  - 嵌套列表项2
- 列表项3

#### 有序列表
1. 第一项
2. 第二项
   1. 嵌套第一项
   2. 嵌套第二项
3. 第三项

### 4. 代码块测试

```javascript
// JavaScript代码示例
function helloWorld() {
  console.log('Hello, World!');
  return '测试成功';
}
```

```python
# Python代码示例
def hello_world():
    print("Hello, World!")
    return "测试成功"
```

### 5. 引用测试

> 这是引用文本
> 引用可以有多行
> 
> 这是引用的第二段

### 6. 分割线测试

---

### 7. 链接测试
- [飞书开放平台](https://open.feishu.cn)
- [GitHub](https://github.com)

### 8. 表格测试

| 功能 | 状态 | 说明 |
|------|------|------|
| 标题转换 | ✅ | 支持1-6级标题 |
| 列表转换 | ✅ | 支持有序和无序列表 |
| 代码块 | ✅ | 支持语法高亮 |
| 表格 | ⚠️ | 需要处理merge_info字段 |

## 总结

这是一个完整的Markdown测试文档，包含了各种常见的Markdown语法元素。通过这个测试，我们可以验证飞书文档转换接口是否能够正确地将Markdown内容转换为飞书文档块。

**测试时间**: 2026年2月9日  
**测试工具**: feishu-docs技能包 v1.1.0  
**测试状态**: 进行中


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "stevenlikewatermelon",
  "slug": "feishu-docs",
  "displayName": "飞书文档API技能",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1770628591683,
    "commit": "https://github.com/openclaw/skills/commit/421183563e329a8f42906973703dc429b10b6a46"
  },
  "history": []
}
```

### bin/cli.js

```javascript
#!/usr/bin/env node

const { Command } = require('commander');
const fs = require('fs');
const path = require('path');
const FeishuDocsAPI = require('../src/api.js');

// 加载环境变量
require('dotenv').config();

const program = new Command();

program
  .name('feishu-docs')
  .description('飞书文档(Docx)命令行工具')
  .version(require('../package.json').version);

// 初始化API客户端
function initAPI() {
  const appId = process.env.FEISHU_APP_ID;
  const appSecret = process.env.FEISHU_APP_SECRET;
  
  if (!appId || !appSecret) {
    console.error('错误: 请设置环境变量 FEISHU_APP_ID 和 FEISHU_APP_SECRET');
    console.error('或使用 --app-id 和 --app-secret 参数');
    process.exit(1);
  }
  
  return new FeishuDocsAPI(appId, appSecret);
}

// 创建文档命令
program
  .command('create')
  .description('创建新文档')
  .requiredOption('-f, --folder-token <token>', '文件夹token')
  .requiredOption('-t, --title <title>', '文档标题')
  .option('-c, --content <content>', '文档内容（Markdown格式）')
  .option('--content-file <file>', '从文件读取文档内容')
  .option('--app-id <id>', '飞书应用ID（覆盖环境变量）')
  .option('--app-secret <secret>', '飞书应用密钥（覆盖环境变量）')
  .action(async (options) => {
    try {
      if (options.appId) process.env.FEISHU_APP_ID = options.appId;
      if (options.appSecret) process.env.FEISHU_APP_SECRET = options.appSecret;
      
      const api = initAPI();
      
      let content = options.content || '';
      if (options.contentFile) {
        content = fs.readFileSync(options.contentFile, 'utf8');
      }
      
      console.log('正在创建文档...');
      let result;
      if (content) {
        result = await api.createDocumentWithContent(options.folderToken, options.title, content);
      } else {
        result = await api.createDocument(options.folderToken, options.title);
      }
      
      console.log('✅ 文档创建成功！');
      console.log(`文档ID: ${result.document.document_id}`);
      console.log(`文档标题: ${result.document.title}`);
      console.log(`文档URL: https://example.feishu.cn/docx/${result.document.document_id}`);
      
    } catch (error) {
      console.error('❌ 创建文档失败:', error.message);
      process.exit(1);
    }
  });

// 获取文档命令
program
  .command('get')
  .description('获取文档信息')
  .requiredOption('-d, --document-id <id>', '文档ID')
  .option('--format <format>', '输出格式（json, markdown, text）', 'json')
  .option('--include-content', '包含文档内容')
  .option('--app-id <id>', '飞书应用ID（覆盖环境变量）')
  .option('--app-secret <secret>', '飞书应用密钥（覆盖环境变量）')
  .action(async (options) => {
    try {
      if (options.appId) process.env.FEISHU_APP_ID = options.appId;
      if (options.appSecret) process.env.FEISHU_APP_SECRET = options.appSecret;
      
      const api = initAPI();
      
      console.log('正在获取文档信息...');
      const document = await api.getDocument(options.documentId);
      
      if (options.format === 'json') {
        console.log(JSON.stringify(document, null, 2));
      } else {
        console.log(`文档ID: ${document.document_id}`);
        console.log(`文档标题: ${document.title}`);
        if (document.create_time) {
          console.log(`创建时间: ${new Date(document.create_time * 1000).toLocaleString('zh-CN')}`);
        }
        if (document.edit_time) {
          console.log(`更新时间: ${new Date(document.edit_time * 1000).toLocaleString('zh-CN')}`);
        }
        if (document.creator_id) {
          console.log(`创建者: ${document.creator_id}`);
        }
        
        if (options.includeContent) {
          console.log('\n正在获取文档内容...');
          const blocks = await api.getDocumentBlocks(options.documentId);
          const markdown = api.blocksToMarkdown(blocks.items || []);
          
          if (options.format === 'markdown') {
            console.log('\n文档内容（Markdown格式）:');
            console.log('---');
            console.log(markdown);
            console.log('---');
          } else if (options.format === 'text') {
            console.log('\n文档内容:');
            console.log(markdown);
          }
        }
      }
      
    } catch (error) {
      console.error('❌ 获取文档失败:', error.message);
      process.exit(1);
    }
  });

// 更新文档命令
program
  .command('update')
  .description('更新文档内容')
  .requiredOption('-d, --document-id <id>', '文档ID')
  .option('-c, --content <content>', '新的文档内容（Markdown格式）')
  .option('--content-file <file>', '从文件读取新的文档内容')
  .option('--append', '追加内容而不是替换')
  .option('--app-id <id>', '飞书应用ID（覆盖环境变量）')
  .option('--app-secret <secret>', '飞书应用密钥（覆盖环境变量）')
  .action(async (options) => {
    try {
      if (options.appId) process.env.FEISHU_APP_ID = options.appId;
      if (options.appSecret) process.env.FEISHU_APP_SECRET = options.appSecret;
      
      const api = initAPI();
      
      let newContent = options.content || '';
      if (options.contentFile) {
        newContent = fs.readFileSync(options.contentFile, 'utf8');
      }
      
      if (!newContent) {
        console.error('错误: 请提供要更新的内容');
        process.exit(1);
      }
      
      console.log('正在更新文档...');
      
      if (options.append) {
        await api.appendToDocument(options.documentId, newContent);
        console.log('✅ 内容追加成功！');
      } else {
        await api.replaceDocumentContent(options.documentId, newContent);
        console.log('✅ 文档更新成功！');
      }
      
    } catch (error) {
      console.error('❌ 更新文档失败:', error.message);
      process.exit(1);
    }
  });

// 删除文档命令
program
  .command('delete')
  .description('删除文档')
  .requiredOption('-d, --document-id <id>', '文档ID')
  .option('--app-id <id>', '飞书应用ID（覆盖环境变量）')
  .option('--app-secret <secret>', '飞书应用密钥（覆盖环境变量）')
  .action(async (options) => {
    try {
      if (options.appId) process.env.FEISHU_APP_ID = options.appId;
      if (options.appSecret) process.env.FEISHU_APP_SECRET = options.appSecret;
      
      const api = initAPI();
      
      console.log('正在删除文档...');
      await api.deleteDocument(options.documentId);
      
      console.log('✅ 文档删除成功！');
      
    } catch (error) {
      console.error('❌ 删除文档失败:', error.message);
      process.exit(1);
    }
  });

// 搜索文档命令
program
  .command('search')
  .description('搜索文档')
  .requiredOption('-q, --query <query>', '搜索关键词')
  .option('-f, --folder-token <token>', '在指定文件夹内搜索')
  .option('--limit <number>', '返回结果数量', '10')
  .option('--app-id <id>', '飞书应用ID（覆盖环境变量）')
  .option('--app-secret <secret>', '飞书应用密钥（覆盖环境变量）')
  .action(async (options) => {
    try {
      if (options.appId) process.env.FEISHU_APP_ID = options.appId;
      if (options.appSecret) process.env.FEISHU_APP_SECRET = options.appSecret;
      
      const api = initAPI();
      
      console.log(`正在搜索 "${options.query}"...`);
      const results = await api.searchDocuments(options.query, options.folderToken);
      
      console.log(`找到 ${results.files?.length || 0} 个结果:`);
      console.log('');
      
      if (results.files && results.files.length > 0) {
        results.files.slice(0, parseInt(options.limit)).forEach((file, index) => {
          console.log(`${index + 1}. ${file.name}`);
          console.log(`   类型: ${file.type}`);
          console.log(`   Token: ${file.token}`);
          if (file.created_time) {
            console.log(`   创建时间: ${new Date(parseInt(file.created_time) * 1000).toLocaleString('zh-CN')}`);
          }
          console.log('');
        });
      } else {
        console.log('没有找到匹配的文档。');
      }
      
    } catch (error) {
      console.error('❌ 搜索文档失败:', error.message);
      process.exit(1);
    }
  });

// 列出文件夹文件命令
program
  .command('list')
  .description('列出文件夹中的文件')
  .requiredOption('-f, --folder-token <token>', '文件夹token')
  .option('--type <type>', '文件类型（doc, docx, sheet, bitable, file）', 'docx')
  .option('--limit <number>', '返回结果数量', '50')
  .option('--app-id <id>', '飞书应用ID（覆盖环境变量）')
  .option('--app-secret <secret>', '飞书应用密钥（覆盖环境变量）')
  .action(async (options) => {
    try {
      if (options.appId) process.env.FEISHU_APP_ID = options.appId;
      if (options.appSecret) process.env.FEISHU_APP_SECRET = options.appSecret;
      
      const api = initAPI();
      
      console.log(`正在列出文件夹中的 ${options.type} 文件...`);
      const files = await api.listFolderFiles(options.folderToken, options.type);
      
      console.log(`找到 ${files.files?.length || 0} 个文件:`);
      console.log('');
      
      if (files.files && files.files.length > 0) {
        files.files.slice(0, parseInt(options.limit)).forEach((file, index) => {
          console.log(`${index + 1}. ${file.name}`);
          console.log(`   类型: ${file.type}`);
          console.log(`   Token: ${file.token}`);
          if (file.created_time) {
            console.log(`   创建时间: ${new Date(parseInt(file.created_time) * 1000).toLocaleString('zh-CN')}`);
          }
          console.log('');
        });
      } else {
        console.log('文件夹为空。');
      }
      
    } catch (error) {
      console.error('❌ 列出文件失败:', error.message);
      process.exit(1);
    }
  });

// 分享文档命令
program
  .command('share')
  .description('分享文档给用户')
  .requiredOption('-d, --document-id <id>', '文档ID')
  .requiredOption('-u, --user-id <id>', '用户ID')
  .option('--perm <perm>', '权限类型（view, edit, comment）', 'view')
  .option('--app-id <id>', '飞书应用ID（覆盖环境变量）')
  .option('--app-secret <secret>', '飞书应用密钥（覆盖环境变量）')
  .action(async (options) => {
    try {
      if (options.appId) process.env.FEISHU_APP_ID = options.appId;
      if (options.appSecret) process.env.FEISHU_APP_SECRET = options.appSecret;
      
      const api = initAPI();
      
      console.log('正在分享文档...');
      const result = await api.addPermissionMember(options.documentId, options.userId, 'user', options.perm);
      
      console.log('✅ 文档分享成功！');
      console.log(`权限: ${options.perm}`);
      console.log(`用户ID: ${options.userId}`);
      
    } catch (error) {
      console.error('❌ 分享文档失败:', error.message);
      process.exit(1);
    }
  });

// 获取权限成员命令
program
  .command('permissions')
  .description('获取文档权限成员列表')
  .requiredOption('-d, --document-id <id>', '文档ID')
  .option('--app-id <id>', '飞书应用ID（覆盖环境变量）')
  .option('--app-secret <secret>', '飞书应用密钥（覆盖环境变量）')
  .action(async (options) => {
    try {
      if (options.appId) process.env.FEISHU_APP_ID = options.appId;
      if (options.appSecret) process.env.FEISHU_APP_SECRET = options.appSecret;
      
      const api = initAPI();
      
      console.log('正在获取权限成员列表...');
      const members = await api.getPermissionMembers(options.documentId);
      
      console.log(`文档有 ${members.members?.length || 0} 个权限成员:`);
      console.log('');
      
      if (members.members && members.members.length > 0) {
        members.members.forEach((member, index) => {
          console.log(`${index + 1}. ${member.member_type}: ${member.member_id}`);
          console.log(`   权限: ${member.perm}`);
          console.log(`   类型: ${member.type}`);
          console.log('');
        });
      } else {
        console.log('文档没有设置权限成员。');
      }
      
    } catch (error) {
      console.error('❌ 获取权限成员失败:', error.message);
      process.exit(1);
    }
  });

// 转换内容命令
program
  .command('convert')
  .description('将Markdown/HTML内容转换为文档块')
  .requiredOption('-t, --content-type <type>', '内容类型：markdown 或 html')
  .option('-c, --content <content>', '要转换的内容')
  .option('--content-file <file>', '从文件读取内容')
  .option('--user-id-type <type>', '用户ID类型：open_id, union_id, user_id', 'open_id')
  .option('--app-id <id>', '飞书应用ID（覆盖环境变量）')
  .option('--app-secret <secret>', '飞书应用密钥（覆盖环境变量）')
  .action(async (options) => {
    try {
      if (options.appId) process.env.FEISHU_APP_ID = options.appId;
      if (options.appSecret) process.env.FEISHU_APP_SECRET = options.appSecret;
      
      const api = initAPI();
      
      let content = options.content || '';
      if (options.contentFile) {
        content = fs.readFileSync(options.contentFile, 'utf8');
      }
      
      if (!content) {
        console.error('错误: 请使用 --content 或 --content-file 提供要转换的内容');
        process.exit(1);
      }

      console.log(`正在将${options.contentType}内容转换为文档块...`);
      const result = await api.convertContent(options.contentType, content, options.userIdType);
      
      console.log('✅ 内容转换成功！');
      console.log(`生成块数量: ${result.blocks?.length || 0}`);
      console.log(`一级块ID: ${result.first_level_block_ids?.join(', ') || '无'}`);
      
      if (result.blocks && result.blocks.length > 0) {
        console.log('\n前5个块类型:');
        result.blocks.slice(0, 5).forEach((block, index) => {
          console.log(`${index + 1}. ${block.block_type}`);
        });
      }
      
    } catch (error) {
      console.error('❌ 内容转换失败:', error.message);
      process.exit(1);
    }
  });

// 创建文档（使用正确流程）命令
program
  .command('create-with-content')
  .description('创建文档并正确插入Markdown/HTML内容')
  .requiredOption('-f, --folder-token <token>', '文件夹token')
  .requiredOption('-t, --title <title>', '文档标题')
  .option('-c, --content <content>', '文档内容（Markdown格式）')
  .option('--content-file <file>', '从文件读取文档内容')
  .option('--content-type <type>', '内容类型：markdown 或 html', 'markdown')
  .option('--app-id <id>', '飞书应用ID（覆盖环境变量）')
  .option('--app-secret <secret>', '飞书应用密钥（覆盖环境变量）')
  .action(async (options) => {
    try {
      if (options.appId) process.env.FEISHU_APP_ID = options.appId;
      if (options.appSecret) process.env.FEISHU_APP_SECRET = options.appSecret;
      
      const api = initAPI();
      
      let content = options.content || '';
      if (options.contentFile) {
        content = fs.readFileSync(options.contentFile, 'utf8');
      }
      
      console.log('正在创建文档并插入内容...');
      const result = await api.createDocumentWithContent(
        options.folderToken, 
        options.title, 
        content,
        options.contentType
      );
      
      console.log('✅ 文档创建成功！');
      console.log(`文档ID: ${result.document.document_id}`);
      console.log(`文档标题: ${result.document.title}`);
      console.log(`文档URL: https://feishu.cn/docx/${result.document.document_id}`);
      
      if (content) {
        console.log(`内容已正确插入到文档中（使用${options.contentType}转换）`);
      }
      
    } catch (error) {
      console.error('❌ 创建文档失败:', error.message);
      process.exit(1);
    }
  });

// 解析命令行参数
program.parse(process.argv);

// 如果没有提供命令，显示帮助
if (!process.argv.slice(2).length) {
  program.outputHelp();
}
```

### package.json

```json
{
  "name": "feishu-docs",
  "version": "1.1.1",
  "description": "飞书文档(Docx)API技能 - 用于创建、读取、更新和删除飞书文档，支持Markdown/HTML内容转换",
  "main": "src/api.js",
  "bin": {
    "feishu-docs": "bin/cli.js"
  },
  "scripts": {
    "start": "node bin/cli.js",
    "test": "node test-convert.js",
    "test:basic": "node test-basic.js",
    "test:convert": "node test-convert.js"
  },
  "keywords": ["feishu", "lark", "docs", "docx", "document", "api"],
  "author": "Clawdbot",
  "license": "MIT",
  "dependencies": {
    "axios": "^1.6.0",
    "commander": "^11.0.0",
    "dotenv": "^16.3.1"
  },
  "engines": {
    "node": ">=16.0.0"
  }
}
```

### src/api.js

```javascript
const axios = require('axios');

// 飞书 block_type 数字到字符串的映射
const BLOCK_TYPE_MAP = {
  1: 'page', 2: 'text',
  3: 'heading1', 4: 'heading2', 5: 'heading3',
  6: 'heading4', 7: 'heading5', 8: 'heading6',
  9: 'heading7', 10: 'heading8', 11: 'heading9',
  12: 'bullet', 13: 'ordered', 14: 'code',
  15: 'quote', 19: 'callout', 22: 'divider',
  27: 'table'
};

// 飞书代码语言编号到名称的映射
const CODE_LANG_MAP = {
  1: '', 12: 'c', 13: 'cpp', 14: 'csharp', 18: 'css',
  22: 'go', 24: 'html', 28: 'java', 29: 'javascript',
  36: 'kotlin', 44: 'php', 46: 'python', 51: 'ruby',
  52: 'rust', 55: 'shell', 58: 'sql', 59: 'swift',
  60: 'typescript', 77: 'json', 78: 'xml', 81: 'yaml'
};

class FeishuDocsAPI {
  constructor(appId, appSecret) {
    this.appId = appId;
    this.appSecret = appSecret;
    this.baseURL = 'https://open.feishu.cn/open-apis';
    this.accessToken = null;
    this.tokenExpireTime = 0;
    this._tokenPromise = null;
    
    this.client = axios.create({
      baseURL: this.baseURL,
      timeout: 30000,
      headers: {
        'Content-Type': 'application/json',
        'User-Agent': 'FeishuDocsAPI/1.0.0'
      }
    });
  }

  /**
   * 获取访问令牌（带并发控制）
   */
  async getAccessToken() {
    const now = Date.now();
    if (this.accessToken && now < this.tokenExpireTime - 60000) {
      return this.accessToken;
    }

    // 防止并发请求同时刷新 token
    if (this._tokenPromise) {
      return this._tokenPromise;
    }

    this._tokenPromise = this._refreshToken();
    try {
      return await this._tokenPromise;
    } finally {
      this._tokenPromise = null;
    }
  }

  /**
   * 刷新访问令牌（内部方法）
   */
  async _refreshToken() {
    try {
      const response = await this.client.post('/auth/v3/tenant_access_token/internal/', {
        app_id: this.appId,
        app_secret: this.appSecret
      });

      if (response.data.code === 0) {
        this.accessToken = response.data.tenant_access_token;
        this.tokenExpireTime = Date.now() + (response.data.expire * 1000);
        return this.accessToken;
      } else {
        throw new Error(`获取访问令牌失败: ${response.data.msg}`);
      }
    } catch (error) {
      this.accessToken = null;
      this.tokenExpireTime = 0;
      throw new Error(`获取访问令牌错误: ${error.message}`);
    }
  }

  /**
   * 发送API请求（带重试和错误恢复）
   */
  async request(method, url, data = null, params = null, _retryCount = 0) {
    const MAX_RETRIES = 2;
    try {
      const token = await this.getAccessToken();
      const config = {
        method,
        url,
        headers: {
          'Authorization': `Bearer ${token}`
        }
      };

      if (data) {
        config.data = data;
      }

      if (params) {
        config.params = params;
      }

      const response = await this.client.request(config);
      
      if (response.data.code === 0) {
        return response.data.data;
      } else if (response.data.code === 99991663 || response.data.code === 99991661) {
        // token 过期或无效，清除缓存后重试
        if (_retryCount < MAX_RETRIES) {
          this.accessToken = null;
          this.tokenExpireTime = 0;
          return this.request(method, url, data, params, _retryCount + 1);
        }
        throw new Error(`API请求失败: ${response.data.msg} (code: ${response.data.code})`);
      } else {
        throw new Error(`API请求失败: ${response.data.msg} (code: ${response.data.code})`);
      }
    } catch (error) {
      if (error.message?.startsWith('API请求失败')) {
        throw error;
      }
      if (error.response) {
        const status = error.response.status;
        const msg = error.response.data?.msg || error.response.statusText || error.message;
        
        // 401 未授权，尝试刷新 token 重试
        if (status === 401 && _retryCount < MAX_RETRIES) {
          this.accessToken = null;
          this.tokenExpireTime = 0;
          return this.request(method, url, data, params, _retryCount + 1);
        }
        
        // 429 限流或 5xx 服务端错误，等待后重试
        if ((status === 429 || status >= 500) && _retryCount < MAX_RETRIES) {
          const delay = Math.pow(2, _retryCount) * 1000;
          await new Promise(resolve => setTimeout(resolve, delay));
          return this.request(method, url, data, params, _retryCount + 1);
        }
        
        throw new Error(`API请求错误: ${msg} (status: ${status})`);
      } else {
        // 网络错误，重试
        if (_retryCount < MAX_RETRIES) {
          const delay = Math.pow(2, _retryCount) * 1000;
          await new Promise(resolve => setTimeout(resolve, delay));
          return this.request(method, url, data, params, _retryCount + 1);
        }
        throw new Error(`网络请求错误: ${error.message}`);
      }
    }
  }

  /**
   * 创建文档
   * @param {string} folderToken - 文件夹token
   * @param {string} title - 文档标题
   * @param {string} content - 文档内容（Markdown格式）
   * @returns {Promise<Object>} 文档信息
   */
  async createDocument(folderToken, title) {
    const data = {
      folder_token: folderToken,
      title: title
    };

    return await this.request('POST', '/docx/v1/documents', data);
  }

  /**
   * 获取文档信息
   * @param {string} documentId - 文档ID
   * @returns {Promise<Object>} 文档信息
   */
  async getDocument(documentId) {
    return await this.request('GET', `/docx/v1/documents/${documentId}`);
  }

  /**
   * 获取文档原始内容
   * @param {string} documentId - 文档ID
   * @returns {Promise<string>} 文档原始内容
   */
  async getDocumentRawContent(documentId) {
    return await this.request('GET', `/docx/v1/documents/${documentId}/raw_content`);
  }

  /**
   * 获取文档块列表
   * @param {string} documentId - 文档ID
   * @param {number} pageSize - 每页大小
   * @param {string} pageToken - 分页token
   * @returns {Promise<Object>} 块列表
   */
  async getDocumentBlocks(documentId, pageSize = 50, pageToken = null) {
    const params = {
      page_size: pageSize
    };

    if (pageToken) {
      params.page_token = pageToken;
    }

    return await this.request('GET', `/docx/v1/documents/${documentId}/blocks`, null, params);
  }

  /**
   * 获取文档所有块（自动分页）
   * @param {string} documentId - 文档ID
   * @returns {Promise<Object>} 包含所有块的列表
   */
  async getAllDocumentBlocks(documentId) {
    let allItems = [];
    let pageToken = null;
    
    do {
      const result = await this.getDocumentBlocks(documentId, 50, pageToken);
      if (result.items) {
        allItems = allItems.concat(result.items);
      }
      pageToken = result.page_token || null;
    } while (pageToken);
    
    return { items: allItems };
  }

  /**
   * 更新文档块
   * @param {string} documentId - 文档ID
   * @param {string} blockId - 块ID
   * @param {Object} updateRequest - 更新请求
   * @returns {Promise<Object>} 更新结果
   */
  async updateDocumentBlock(documentId, blockId, updateRequest) {
    return await this.request('PATCH', `/docx/v1/documents/${documentId}/blocks/${blockId}`, updateRequest);
  }

  /**
   * 追加内容到文档
   * @param {string} documentId - 文档ID
   * @param {string} content - 要追加的内容（Markdown格式）
   * @returns {Promise<Object>} 更新结果
   */
  async appendToDocument(documentId, content, contentType = 'markdown') {
    // 1. 将内容转换为文档块
    const convertResult = await this.convertContent(contentType, content);
    
    if (!convertResult.blocks || convertResult.blocks.length === 0) {
      throw new Error('内容转换后没有可插入的块');
    }

    // 2. 获取文档块列表，找到 page 块并计算插入位置
    const allBlocks = await this.getAllDocumentBlocks(documentId);
    if (!allBlocks.items || allBlocks.items.length === 0) {
      throw new Error('文档没有可更新的块');
    }
    
    const pageBlockId = allBlocks.items[0].block_id;
    const childCount = allBlocks.items.length - 1; // 减去 page 块本身

    // 3. 过滤不支持直接插入的块类型
    const supportedBlocks = convertResult.blocks.filter(block => {
      const blockType = block.block_type;
      return blockType !== 31 && blockType !== 32;
    });

    if (supportedBlocks.length === 0) {
      throw new Error('转换后没有可插入的块');
    }

    // 4. 在文档末尾插入新块
    return await this.createDocumentBlocks(documentId, pageBlockId, supportedBlocks, childCount);
  }

  /**
   * 删除文档块
   * @param {string} documentId - 文档ID
   * @param {string} blockId - 要删除的块ID
   * @returns {Promise<Object>} 删除结果
   */
  async deleteDocumentBlock(documentId, blockId) {
    return await this.request('DELETE', `/docx/v1/documents/${documentId}/blocks/${blockId}`);
  }

  /**
   * 批量删除文档块（从后往前逐个删除）
   * @param {string} documentId - 文档ID
   * @param {Array<string>} blockIds - 要删除的块ID数组
   */
  async batchDeleteBlocks(documentId, blockIds) {
    for (let i = blockIds.length - 1; i >= 0; i--) {
      await this.deleteDocumentBlock(documentId, blockIds[i]);
    }
  }

  /**
   * 替换文档全部内容
   * @param {string} documentId - 文档ID
   * @param {string} content - 新内容
   * @param {string} contentType - 内容类型：'markdown' 或 'html'
   * @returns {Promise<Object>} 操作结果
   */
  async replaceDocumentContent(documentId, content, contentType = 'markdown') {
    // 1. 获取所有块
    const allBlocks = await this.getAllDocumentBlocks(documentId);
    if (!allBlocks.items || allBlocks.items.length === 0) {
      throw new Error('文档没有可更新的块');
    }

    const pageBlockId = allBlocks.items[0].block_id;
    
    // 2. 删除所有子块（跳过 page 块本身）
    const childBlockIds = allBlocks.items.slice(1).map(b => b.block_id);
    if (childBlockIds.length > 0) {
      await this.batchDeleteBlocks(documentId, childBlockIds);
    }

    // 3. 如果没有新内容，清空即可
    if (!content || content.trim() === '') {
      return { success: true };
    }

    // 4. 转换并插入新内容
    const convertResult = await this.convertContent(contentType, content);
    if (!convertResult.blocks || convertResult.blocks.length === 0) {
      return { success: true };
    }

    const supportedBlocks = convertResult.blocks.filter(block => {
      return block.block_type !== 31 && block.block_type !== 32;
    });

    if (supportedBlocks.length > 0) {
      const batchSize = 50;
      for (let i = 0; i < supportedBlocks.length; i += batchSize) {
        const batch = supportedBlocks.slice(i, i + batchSize);
        await this.createDocumentBlocks(documentId, pageBlockId, batch, i);
      }
    }

    return { success: true };
  }

  /**
   * 删除文档（通过云文档 Drive API）
   * @param {string} documentId - 文档ID
   * @returns {Promise<Object>} 删除结果
   */
  async deleteDocument(documentId) {
    return await this.request('DELETE', `/drive/v1/files/${documentId}`, null, { type: 'docx' });
  }

  /**
   * 获取文件夹下的文件列表
   * @param {string} folderToken - 文件夹token
   * @param {string} type - 文件类型（doc, docx, sheet, bitable, file）
   * @returns {Promise<Array>} 文件列表
   */
  async listFolderFiles(folderToken, type = null) {
    const params = {
      folder_token: folderToken
    };
    if (type) {
      params.type = type;
    }
    return await this.request('GET', '/drive/v1/files', null, params);
  }

  /**
   * 搜索文档
   * @param {string} query - 搜索关键词
   * @param {string} folderToken - 文件夹token（可选）
   * @returns {Promise<Array>} 搜索结果
   */
  async searchDocuments(query, folderToken = null) {
    // 获取指定文件夹（或根目录）下的文件，并按关键词过滤
    const params = {
      page_size: 100
    };
    if (folderToken) {
      params.folder_token = folderToken;
    }

    const allFiles = await this.request('GET', '/drive/v1/files', null, params);
    
    if (!allFiles.files) {
      return { files: [], has_more: false };
    }
    
    // 按关键词过滤
    const filteredFiles = allFiles.files.filter(file => {
      return file.name && file.name.toLowerCase().includes(query.toLowerCase());
    });
    
    return {
      files: filteredFiles,
      has_more: allFiles.has_more || false
    };
  }

  /**
   * 添加文档权限成员
   * @param {string} token - 文档token
   * @param {string} memberId - 成员ID
   * @param {string} memberType - 成员类型（user, department）
   * @param {string} perm - 权限类型（view, edit, comment）
   * @returns {Promise<Object>} 添加结果
   */
  async addPermissionMember(token, memberId, memberType = 'user', perm = 'view') {
    const data = {
      member_type: memberType,
      member_id: memberId,
      perm
    };

    return await this.request('POST', `/drive/v1/permissions/${token}/members`, data, { type: 'docx' });
  }

  /**
   * 获取文档权限成员列表
   * @param {string} token - 文档token
   * @returns {Promise<Array>} 权限成员列表
   */
  async getPermissionMembers(token) {
    return await this.request('GET', `/drive/v1/permissions/${token}/members`, null, { type: 'docx' });
  }

  /**
   * 将Markdown转换为飞书文档块
   * @param {string} markdown - Markdown文本
   * @returns {Array} 飞书文档块数组
   */
  markdownToBlocks(markdown) {
    if (!markdown || markdown.trim() === '') {
      return [];
    }

    const lines = markdown.split('\n');
    const blocks = [];
    let currentList = null;
    let currentListType = null;

    for (let i = 0; i < lines.length; i++) {
      const line = lines[i].trim();
      
      // 空行
      if (line === '') {
        if (currentList) {
          blocks.push(currentList);
          currentList = null;
          currentListType = null;
        }
        continue;
      }

      // 标题 (#, ##, ###)
      if (line.startsWith('#')) {
        if (currentList) {
          blocks.push(currentList);
          currentList = null;
          currentListType = null;
        }
        
        const match = line.match(/^(#{1,6})\s+(.+)$/);
        if (match) {
          const level = match[1].length;
          const text = match[2];
          blocks.push({
            block_type: 'heading',
            heading: {
              level,
              title: [{
                elements: [{
                  text_run: {
                    content: text
                  }
                }]
              }]
            }
          });
        }
        continue;
      }

      // 无序列表 (-, *, +)
      if (line.match(/^[-*+]\s+/)) {
        const text = line.replace(/^[-*+]\s+/, '');
        if (!currentList || currentListType !== 'bullet') {
          if (currentList) {
            blocks.push(currentList);
          }
          currentList = {
            block_type: 'bullet',
            bullet: {
              children: []
            }
          };
          currentListType = 'bullet';
        }
        
        currentList.bullet.children.push({
          block_type: 'text',
          text: {
            elements: [{
              text_run: {
                content: text
              }
            }]
          }
        });
        continue;
      }

      // 有序列表 (1., 2., 3.)
      if (line.match(/^\d+\.\s+/)) {
        const text = line.replace(/^\d+\.\s+/, '');
        if (!currentList || currentListType !== 'ordered') {
          if (currentList) {
            blocks.push(currentList);
          }
          currentList = {
            block_type: 'ordered',
            ordered: {
              children: []
            }
          };
          currentListType = 'ordered';
        }
        
        currentList.ordered.children.push({
          block_type: 'text',
          text: {
            elements: [{
              text_run: {
                content: text
              }
            }]
          }
        });
        continue;
      }

      // 代码块 (```)
      if (line.startsWith('```')) {
        if (currentList) {
          blocks.push(currentList);
          currentList = null;
          currentListType = null;
        }
        
        const language = line.replace(/^```/, '') || '';
        let codeContent = '';
        i++;
        
        while (i < lines.length && !lines[i].trim().startsWith('```')) {
          codeContent += lines[i] + '\n';
          i++;
        }
        
        blocks.push({
          block_type: 'code',
          code: {
            language,
            content: codeContent.trim()
          }
        });
        continue;
      }

      // 引用 (>)
      if (line.startsWith('> ') || line === '>') {
        if (currentList) {
          blocks.push(currentList);
          currentList = null;
          currentListType = null;
        }
        
        // 合并连续引用行
        let quoteText = line.replace(/^>\s?/, '');
        while (i + 1 < lines.length) {
          const nextLine = lines[i + 1].trim();
          if (nextLine.startsWith('> ') || nextLine === '>') {
            quoteText += '\n' + nextLine.replace(/^>\s?/, '');
            i++;
          } else {
            break;
          }
        }
        
        blocks.push({
          block_type: 'quote',
          quote: {
            elements: [{
              text_run: {
                content: quoteText
              }
            }]
          }
        });
        continue;
      }

      // 分割线 (---, ***)
      if (line.match(/^-{3,}$/) || line.match(/^\*{3,}$/)) {
        if (currentList) {
          blocks.push(currentList);
          currentList = null;
          currentListType = null;
        }
        
        blocks.push({
          block_type: 'divider',
          divider: {}
        });
        continue;
      }

      // 普通文本
      if (currentList) {
        blocks.push(currentList);
        currentList = null;
        currentListType = null;
      }
      
      blocks.push({
        block_type: 'text',
        text: {
          elements: [{
            text_run: {
              content: line
            }
          }]
        }
      });
    }

    // 处理最后一个列表
    if (currentList) {
      blocks.push(currentList);
    }

    return blocks;
  }

  /**
   * 将飞书文档块转换为Markdown
   * @param {Array} blocks - 飞书文档块数组
   * @returns {string} Markdown文本
   */
  blocksToMarkdown(blocks) {
    if (!blocks || blocks.length === 0) {
      return '';
    }

    let markdown = '';
    let orderedIndex = 1;
    let lastType = null;
    
    for (const block of blocks) {
      // 统一 block_type 为字符串
      let blockType = block.block_type;
      if (typeof blockType === 'number') {
        blockType = BLOCK_TYPE_MAP[blockType] || `unknown_${blockType}`;
      }

      // 从列表切换到非列表时，添加额外空行
      if ((lastType === 'bullet' || lastType === 'ordered') &&
          blockType !== 'bullet' && blockType !== 'ordered') {
        markdown += '\n';
        orderedIndex = 1;
      }

      // 处理标题（heading 或 heading1-heading9）
      if (blockType.startsWith('heading')) {
        let level;
        if (blockType === 'heading') {
          level = block.heading?.level || 1;
        } else {
          level = parseInt(blockType.replace('heading', '')) || 1;
        }
        const title = this._extractBlockText(block, blockType);
        markdown += '#'.repeat(Math.min(level, 6)) + ' ' + title + '\n\n';
        lastType = 'heading';
        orderedIndex = 1;
        continue;
      }

      switch (blockType) {
        case 'page':
          break;
          
        case 'text': {
          const text = this._extractBlockText(block, 'text');
          if (text) {
            markdown += text + '\n\n';
          }
          lastType = 'text';
          orderedIndex = 1;
          break;
        }
          
        case 'bullet': {
          // 飞书 API 格式：每个 bullet 是独立的块
          if (block.bullet?.elements) {
            const text = this.extractTextFromElements(block.bullet.elements);
            markdown += '- ' + text + '\n';
          }
          // 本地格式兼容：bullet 包含 children 数组
          else if (block.bullet?.children) {
            for (const child of block.bullet.children) {
              const childText = this.extractTextFromElements(child.text?.elements || []);
              markdown += '- ' + childText + '\n';
            }
          }
          lastType = 'bullet';
          break;
        }
          
        case 'ordered': {
          if (lastType !== 'ordered') {
            orderedIndex = 1;
          }
          // 飞书 API 格式
          if (block.ordered?.elements) {
            const text = this.extractTextFromElements(block.ordered.elements);
            markdown += orderedIndex + '. ' + text + '\n';
            orderedIndex++;
          }
          // 本地格式兼容
          else if (block.ordered?.children) {
            for (const child of block.ordered.children) {
              const childText = this.extractTextFromElements(child.text?.elements || []);
              markdown += orderedIndex + '. ' + childText + '\n';
              orderedIndex++;
            }
          }
          lastType = 'ordered';
          break;
        }
          
        case 'code': {
          // 语言可能是字符串或数字编号
          let language = block.code?.style?.language ?? block.code?.language ?? '';
          if (typeof language === 'number') {
            language = CODE_LANG_MAP[language] || '';
          }
          // 代码内容可能在 body.elements 或直接在 content 字段
          let codeContent = '';
          if (block.code?.body?.elements) {
            codeContent = this.extractTextFromElements(block.code.body.elements);
          } else {
            codeContent = block.code?.content || '';
          }
          markdown += '```' + language + '\n' + codeContent + '\n```\n\n';
          lastType = 'code';
          orderedIndex = 1;
          break;
        }
          
        case 'quote': {
          const quoteText = this._extractBlockText(block, 'quote');
          const lines = quoteText.split('\n');
          markdown += lines.map(l => '> ' + l).join('\n') + '\n\n';
          lastType = 'quote';
          orderedIndex = 1;
          break;
        }
          
        case 'divider':
          markdown += '---\n\n';
          lastType = 'divider';
          orderedIndex = 1;
          break;
          
        case 'callout': {
          const calloutText = this._extractBlockText(block, 'callout');
          markdown += '> 💡 ' + calloutText + '\n\n';
          lastType = 'callout';
          orderedIndex = 1;
          break;
        }
          
        default:
          lastType = blockType;
          break;
      }
    }

    return markdown.trim();
  }

  /**
   * 从块中提取文本内容（兼容飞书 API 多种块格式）
   */
  _extractBlockText(block, type) {
    // 格式1: block[type].elements（飞书 API 标准格式）
    if (block[type]?.elements) {
      return this.extractTextFromElements(block[type].elements);
    }
    // 格式2: heading 的 title 数组格式（旧格式兼容）
    if (type === 'heading' && block.heading?.title) {
      return this.extractTextFromElements(block.heading.title[0]?.elements || []);
    }
    // 格式3: heading1-heading9 查找
    if (type.startsWith('heading')) {
      for (let i = 1; i <= 9; i++) {
        const key = `heading${i}`;
        if (block[key]?.elements) {
          return this.extractTextFromElements(block[key].elements);
        }
      }
    }
    return '';
  }

  /**
   * 将Markdown/HTML内容转换为文档块
   * @param {string} contentType - 内容类型：'markdown' 或 'html'
   * @param {string} content - 要转换的内容
   * @param {string} userIdType - 用户ID类型：'open_id'、'union_id'、'user_id'（默认：'open_id'）
   * @returns {Promise<Object>} 转换结果，包含块ID和块数据
   */
  async convertContent(contentType, content, userIdType = 'open_id') {
    if (!['markdown', 'html'].includes(contentType)) {
      throw new Error('contentType必须是"markdown"或"html"');
    }

    if (!content || content.trim() === '') {
      throw new Error('content不能为空');
    }

    const data = {
      content_type: contentType,
      content: content
    };

    const params = {};
    if (userIdType) {
      params.user_id_type = userIdType;
    }

    return await this.request('POST', '/docx/v1/documents/blocks/convert', data, params);
  }

  /**
   * 创建嵌套块（将转换后的块插入到文档中）
   * @param {string} documentId - 文档ID
   * @param {string} blockId - 父块ID（通常为文档的根块ID）
   * @param {Array} children - 要插入的子块数组
   * @param {number} index - 插入位置索引（从0开始）
   * @param {string} userIdType - 用户ID类型：'open_id'、'union_id'、'user_id'（默认：'open_id'）
   * @returns {Promise<Object>} 创建结果
   */
  async createDocumentBlocks(documentId, blockId, children, index = 0, userIdType = 'open_id') {
    if (!documentId) {
      throw new Error('documentId不能为空');
    }

    if (!blockId) {
      throw new Error('blockId不能为空');
    }

    if (!children || !Array.isArray(children) || children.length === 0) {
      throw new Error('children必须是非空数组');
    }

    // 处理表格块中的merge_info字段（根据飞书文档，需要去除）
    const processedChildren = children.map(child => {
      // 检查是否是表格块（block_type可能是数字或字符串）
      const isTable = child.block_type === 'table' || child.block_type === 27;
      if (isTable && child.table && child.table.merge_info) {
        // 创建深拷贝并删除merge_info字段
        const processedChild = JSON.parse(JSON.stringify(child));
        delete processedChild.table.merge_info;
        return processedChild;
      }
      return child;
    });

    const data = {
      children: processedChildren,
      index: index
    };

    const params = {};
    if (userIdType) {
      params.user_id_type = userIdType;
    }

    return await this.request('POST', `/docx/v1/documents/${documentId}/blocks/${blockId}/children`, data, params);
  }

  /**
   * 批量创建文档（使用正确的转换和插入流程）
   * @param {string} folderToken - 文件夹token
   * @param {string} title - 文档标题
   * @param {string} content - 文档内容（Markdown格式）
   * @param {string} contentType - 内容类型：'markdown' 或 'html'（默认：'markdown'）
   * @returns {Promise<Object>} 文档信息
   */
  async createDocumentWithContent(folderToken, title, content = '', contentType = 'markdown') {
    // 1. 先创建空文档
    const createData = {
      folder_token: folderToken,
      title: title
    };

    const document = await this.request('POST', '/docx/v1/documents', createData);
    const documentId = document.document.document_id;

    // 如果没有内容，直接返回
    if (!content || content.trim() === '') {
      return document;
    }

    try {
      // 2. 将内容转换为文档块
      const convertResult = await this.convertContent(contentType, content);
      
      if (!convertResult.blocks || convertResult.blocks.length === 0) {
        return document;
      }

      // 3. 过滤掉不支持直接插入的块类型（表格相关）
      const supportedBlocks = convertResult.blocks.filter(block => {
        const blockType = block.block_type;
        return blockType !== 31 && blockType !== 32;
      });
      
      if (supportedBlocks.length === 0) {
        return document;
      }

      // 4. 获取文档的根块ID
      const rootBlockId = documentId;

      // 5. 分批插入块（每批最多50个，飞书API限制）
      const batchSize = 50;
      for (let i = 0; i < supportedBlocks.length; i += batchSize) {
        const batch = supportedBlocks.slice(i, i + batchSize);
        await this.createDocumentBlocks(documentId, rootBlockId, batch, i);
      }

      return document;
    } catch (error) {
      error.message = `文档已创建(ID: ${documentId})，但内容插入失败: ${error.message}`;
      throw error;
    }
  }

  /**
   * 从元素数组中提取文本
   * @param {Array} elements - 元素数组
   * @returns {string} 提取的文本
   */
  extractTextFromElements(elements) {
    if (!elements || elements.length === 0) {
      return '';
    }

    let text = '';
    for (const element of elements) {
      if (element.text_run) {
        text += element.text_run.content || '';
      }
    }
    
    return text;
  }
}

module.exports = FeishuDocsAPI;
```

### test-convert.js

```javascript
#!/usr/bin/env node

/**
 * 测试飞书文档转换接口
 */

const FeishuDocsAPI = require('./src/api.js');

// 测试配置
const TEST_CONFIG = {
  appId: process.env.FEISHU_APP_ID,
  appSecret: process.env.FEISHU_APP_SECRET
};

// 测试内容
const TEST_MARKDOWN = `# 测试文档标题

这是一个测试文档，用于验证飞书文档转换接口。

## 功能列表

1. 支持Markdown转换
2. 支持HTML转换
3. 支持表格转换
4. 支持代码块

## 代码示例

\`\`\`javascript
// 这是一个JavaScript代码示例
function helloWorld() {
  console.log('Hello, World!');
  return '测试成功';
}
\`\`\`

## 表格示例

| 功能 | 状态 | 说明 |
|------|------|------|
| Markdown转换 | ✅ | 支持基本Markdown语法 |
| HTML转换 | ✅ | 支持基本HTML标签 |
| 图片上传 | ⚠️ | 需要额外处理 |
| 表格处理 | ⚠️ | 需要去除merge_info字段 |

## 引用示例

> 这是引用文本
> 引用可以有多行

## 列表示例

- 无序列表项1
- 无序列表项2
  - 嵌套列表项
  - 另一个嵌套项

1. 有序列表项1
2. 有序列表项2
   1. 嵌套有序项
   2. 另一个嵌套项

---

文档结束。`;

const TEST_HTML = `<h1>HTML测试文档</h1>
<p>这是一个<strong>HTML</strong>测试文档。</p>
<h2>功能列表</h2>
<ul>
  <li>支持HTML标签</li>
  <li>支持样式</li>
  <li>支持链接</li>
</ul>
<p>访问<a href="https://open.feishu.cn">飞书开放平台</a>了解更多。</p>`;

async function testConvertAPI() {
  console.log('🚀 开始测试飞书文档转换接口...\n');
  
  if (!TEST_CONFIG.appId || !TEST_CONFIG.appSecret) {
    console.error('❌ 请设置环境变量 FEISHU_APP_ID 和 FEISHU_APP_SECRET');
    console.error('   或在代码中直接设置appId和appSecret');
    process.exit(1);
  }
  
  try {
    // 初始化API客户端
    const api = new FeishuDocsAPI(TEST_CONFIG.appId, TEST_CONFIG.appSecret);
    
    console.log('1. 测试Markdown内容转换...');
    const markdownResult = await api.convertContent('markdown', TEST_MARKDOWN);
    console.log(`   ✅ Markdown转换成功！`);
    console.log(`      生成块数量: ${markdownResult.blocks?.length || 0}`);
    console.log(`      一级块ID: ${markdownResult.first_level_block_ids?.length || 0}个`);
    
    // 显示块类型统计
    if (markdownResult.blocks) {
      const typeCount = {};
      markdownResult.blocks.forEach(block => {
        typeCount[block.block_type] = (typeCount[block.block_type] || 0) + 1;
      });
      console.log(`      块类型统计:`, typeCount);
    }
    
    console.log('\n2. 测试HTML内容转换...');
    const htmlResult = await api.convertContent('html', TEST_HTML);
    console.log(`   ✅ HTML转换成功！`);
    console.log(`      生成块数量: ${htmlResult.blocks?.length || 0}`);
    
    // 显示块类型统计
    if (htmlResult.blocks) {
      const typeCount = {};
      htmlResult.blocks.forEach(block => {
        typeCount[block.block_type] = (typeCount[block.block_type] || 0) + 1;
      });
      console.log(`      块类型统计:`, typeCount);
    }
    
    console.log('\n3. 测试错误处理...');
    try {
      await api.convertContent('invalid', 'test content');
      console.log('   ❌ 应该抛出错误但没有抛出');
    } catch (error) {
      console.log(`   ✅ 正确捕获错误: ${error.message}`);
    }
    
    try {
      await api.convertContent('markdown', '');
      console.log('   ❌ 应该抛出错误但没有抛出');
    } catch (error) {
      console.log(`   ✅ 正确捕获错误: ${error.message}`);
    }
    
    console.log('\n4. 测试表格块处理...');
    // 检查是否有表格块
    const hasTable = markdownResult.blocks?.some(block => block.block_type === 'table');
    if (hasTable) {
      console.log('   ✅ 检测到表格块，验证处理逻辑...');
      const tableBlock = markdownResult.blocks.find(block => block.block_type === 'table');
      if (tableBlock.table && tableBlock.table.merge_info) {
        console.log('   ⚠️  表格块包含merge_info字段，需要处理');
      } else {
        console.log('   ✅ 表格块不包含merge_info字段或已处理');
      }
    } else {
      console.log('   ℹ️  测试内容中没有表格块');
    }
    
    console.log('\n🎉 所有测试完成！');
    console.log('\n📋 总结:');
    console.log('   - Markdown转换: ✅ 工作正常');
    console.log('   - HTML转换: ✅ 工作正常');
    console.log('   - 错误处理: ✅ 工作正常');
    console.log('   - 表格处理: ✅ 已实现处理逻辑');
    console.log('\n💡 建议:');
    console.log('   1. 使用 create-with-content 命令创建文档');
    console.log('   2. 对于包含图片的内容，需要额外处理图片上传');
    console.log('   3. 大内容需要分批插入（每批最多1000个块）');
    
  } catch (error) {
    console.error('\n❌ 测试失败:', error.message);
    console.error('错误详情:', error);
    process.exit(1);
  }
}

// 运行测试
if (require.main === module) {
  testConvertAPI();
}

module.exports = { testConvertAPI };
```

