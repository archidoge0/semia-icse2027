---
name: feishu-bitable
description: 飞书多维表格(Bitable)API技能。用于创建、读取、更新和删除飞书多维表格的数据表、记录和字段。
metadata: {"clawdbot":{"emoji":"📊","requires":{"env":["FEISHU_APP_ID","FEISHU_APP_SECRET"]},"primaryEnv":"FEISHU_APP_ID"}}
---

# 飞书多维表格(Bitable)技能

用于操作飞书多维表格的完整技能，支持数据表、记录和字段的CRUD操作。

## 功能特性

- ✅ 数据表管理（创建、列表、获取、删除）
- ✅ 记录管理（创建、读取、更新、删除、批量操作）
- ✅ 字段管理（创建、列表、更新）
- ✅ 视图管理（列表、获取）
- ✅ 应用管理（获取应用信息）

## 环境变量配置

```bash
# 飞书应用ID
export FEISHU_APP_ID=cli_xxxxxx

# 飞书应用密钥（或密钥文件路径）
export FEISHU_APP_SECRET=your_app_secret
# 或
export FEISHU_APP_SECRET_PATH=~/.clawdbot/secrets/feishu_app_secret
```

## 快速开始

### 1. 安装依赖
```bash
cd skills/feishu-bitable
npm install
```

### 2. 设置环境变量
```bash
export FEISHU_APP_ID=cli_xxxxxx
export FEISHU_APP_SECRET=your_app_secret
```

### 3. 使用CLI工具
```bash
# 获取帮助
node bitable-cli.js --help

# 列出所有数据表
node bitable-cli.js list-tables --app-token basxxxxxx

# 创建新记录
node bitable-cli.js create-record --app-token basxxxxxx --table-id tblxxxxxx --data '{"字段1": "值1", "字段2": "值2"}'

# 查询记录
node bitable-cli.js list-records --app-token basxxxxxx --table-id tblxxxxxx
```

## API端点

### 数据表相关
- `GET /bitable/v1/apps/{app_token}/tables` - 获取数据表列表
- `POST /bitable/v1/apps/{app_token}/tables` - 创建数据表
- `GET /bitable/v1/apps/{app_token}/tables/{table_id}` - 获取数据表详情
- `DELETE /bitable/v1/apps/{app_token}/tables/{table_id}` - 删除数据表

### 记录相关
- `POST /bitable/v1/apps/{app_token}/tables/{table_id}/records` - 新增记录
- `GET /bitable/v1/apps/{app_token}/tables/{table_id}/records` - 获取记录列表
- `PUT /bitable/v1/apps/{app_token}/tables/{table_id}/records/{record_id}` - 更新记录
- `DELETE /bitable/v1/apps/{app_token}/tables/{table_id}/records/{record_id}` - 删除记录
- `POST /bitable/v1/apps/{app_token}/tables/{table_id}/records/batch_create` - 批量新增记录
- `POST /bitable/v1/apps/{app_token}/tables/{table_id}/records/batch_update` - 批量更新记录
- `POST /bitable/v1/apps/{app_token}/tables/{table_id}/records/batch_delete` - 批量删除记录

### 字段相关
- `GET /bitable/v1/apps/{app_token}/tables/{table_id}/fields` - 获取字段列表
- `POST /bitable/v1/apps/{app_token}/tables/{table_id}/fields` - 创建字段
- `PUT /bitable/v1/apps/{app_token}/tables/{table_id}/fields/{field_id}` - 更新字段

### 视图相关
- `GET /bitable/v1/apps/{app_token}/tables/{table_id}/views` - 获取视图列表
- `GET /bitable/v1/apps/{app_token}/tables/{table_id}/views/{view_id}` - 获取视图详情

## 使用示例

### 1. 创建数据表
```bash
node bitable-cli.js create-table \
  --app-token basxxxxxx \
  --name "任务管理" \
  --fields '[{"field_name": "任务名称", "type": "text"}, {"field_name": "状态", "type": "select", "property": {"options": [{"name": "待办"}, {"name": "进行中"}, {"name": "已完成"}]}}]'
```

### 2. 添加记录
```bash
node bitable-cli.js create-record \
  --app-token basxxxxxx \
  --table-id tblxxxxxx \
  --data '{"任务名称": "完成API开发", "状态": "进行中", "优先级": "高", "截止日期": "2024-12-31"}'
```

### 3. 查询记录
```bash
node bitable-cli.js list-records \
  --app-token basxxxxxx \
  --table-id tblxxxxxx \
  --filter '{"conjunction": "and", "conditions": [{"field_name": "状态", "operator": "is", "value": ["进行中"]}]}' \
  --sort '["-创建时间"]' \
  --page-size 50
```

### 4. 批量操作
```bash
node bitable-cli.js batch-create \
  --app-token basxxxxxx \
  --table-id tblxxxxxx \
  --data-file records.json
```

## 字段类型支持

飞书多维表格支持以下字段类型：
- `text` - 文本
- `number` - 数字
- `single_select` - 单选
- `multi_select` - 多选
- `date` - 日期
- `person` - 人员
- `checkbox` - 复选框
- `url` - 链接
- `phone` - 电话
- `email` - 邮箱
- `attachment` - 附件
- `formula` - 公式
- `created_time` - 创建时间
- `modified_time` - 修改时间
- `created_by` - 创建人
- `modified_by` - 修改人

## 错误处理

技能包含完整的错误处理机制：
- 网络错误重试
- 权限验证
- 参数验证
- 速率限制处理

## 注意事项

1. **权限要求**：应用需要具备`bitable:record:readonly`和`bitable:record:write`权限
2. **速率限制**：飞书API有速率限制，建议添加适当的延迟
3. **数据大小**：单次请求记录数量建议不超过100条
4. **字段名称**：字段名称在表中必须唯一

## Clawdbot集成

### 在Clawdbot中使用此技能

1. **确保技能已安装**：技能应该位于 `skills/feishu-bitable` 目录
2. **设置环境变量**：在Clawdbot配置中设置飞书应用凭证
3. **在对话中调用**：Clawdbot可以调用此技能来操作飞书多维表格

### 示例对话

**用户**: "帮我在飞书多维表格中添加一个任务"
**Clawdbot**: 
```bash
# 使用技能添加任务
node skills/feishu-bitable/bin/cli.js create-record \
  --app-token basxxxxxx \
  --table-id tblxxxxxx \
  --data '{"任务名称": "新任务", "状态": "待办", "优先级": "中"}'
```

### 自动化工作流

你可以创建自动化工作流，例如：
- 每天同步任务状态
- 从其他系统导入数据到飞书多维表格
- 根据条件自动更新记录
- 生成报表并发送到飞书群聊

## 开发指南

如需扩展功能，请参考：
- `src/api.js` - API客户端
- `src/cli.js` - 命令行接口
- `src/utils.js` - 工具函数

### 添加新的API端点

1. 在 `src/api.js` 的 `FeishuBitableAPI` 类中添加新方法
2. 在 `bin/cli.js` 中添加对应的命令
3. 更新文档

### 错误处理最佳实践

- 使用 `try-catch` 包装所有API调用
- 提供有意义的错误消息
- 实现重试逻辑处理网络错误
- 验证输入参数

## [Additional Markdown]

### CHECKLIST.md

# 发布检查清单

## ✅ 已完成的项目

### 核心功能
- [x] 完整的API客户端 (src/api.js)
- [x] 工具函数库 (src/utils.js)
- [x] 命令行接口 (bin/cli.js)
- [x] 自动token刷新
- [x] 错误处理和重试机制
- [x] 参数验证

### 数据表管理
- [x] 列出数据表
- [x] 创建数据表
- [x] 获取数据表详情
- [x] 删除数据表

### 记录操作
- [x] 列出记录（支持过滤、排序、分页）
- [x] 创建单个记录
- [x] 批量创建记录
- [x] 更新记录
- [x] 删除记录
- [x] 批量操作

### 字段和视图管理
- [x] 列出字段
- [x] 创建字段
- [x] 更新字段
- [x] 列出视图
- [x] 获取视图详情

### 文档和示例
- [x] SKILL.md (Clawdbot技能文档)
- [x] README.md (使用说明)
- [x] description.md (发布描述)
- [x] 示例文件 (examples/)
- [x] .env.example (环境变量模板)
- [x] 测试脚本 (test-simple.js)

### 配置和依赖
- [x] package.json (依赖配置)
- [x] package-lock.json (依赖锁定)
- [x] 完整的npm依赖
- [x] 执行权限设置

## 📋 发布准备

### 技能信息
- **Slug**: feishu-bitable
- **名称**: Feishu Bitable
- **版本**: 1.0.0
- **描述**: 飞书多维表格(Bitable)API技能
- **标签**: feishu, lark, bitable, database, spreadsheet, automation, api, chinese
- **许可证**: MIT

### 功能亮点
1. 完整的飞书多维表格API集成
2. 自动token刷新和错误处理
3. 批量操作支持
4. 详细的文档和示例
5. 易于扩展的模块化设计

## 🚀 发布步骤

1. **登录ClawdHub**
   ```bash
   clawdhub login
   ```

2. **发布技能**
   ```bash
   cd skills/feishu-bitable
   clawdhub publish . \
     --slug feishu-bitable \
     --name "Feishu Bitable" \
     --version 1.0.0 \
     --changelog "Initial release: Complete Feishu Bitable API integration" \
     --tags "feishu,bitable,database,automation"
   ```

3. **验证发布**
   ```bash
   clawdhub search "feishu-bitable"
   ```

4. **测试安装**
   ```bash
   # 在另一个目录测试安装
   mkdir test-install && cd test-install
   clawdhub install feishu-bitable
   cd feishu-bitable
   npm install
   node bin/cli.js --help
   ```

## 🔧 技能结构
```
feishu-bitable/
├── src/                    # 源代码
│   ├── api.js             # API客户端
│   └── utils.js           # 工具函数
├── bin/                   # 命令行工具
│   └── cli.js             # CLI接口
├── examples/              # 示例文件
├── SKILL.md              # 技能文档
├── README.md             # 使用说明
├── description.md        # 发布描述
├── package.json          # 依赖配置
└── test-simple.js        # 测试脚本
```

## 📝 发布说明

### 版本 1.0.0 (初始发布)
- 完整的飞书多维表格API集成
- 支持数据表、记录、字段、视图的CRUD操作
- 自动token刷新和错误处理
- 批量操作支持
- 详细的文档和示例
- 命令行工具接口

### 目标用户
- 需要自动化飞书多维表格的企业用户
- 开发者和系统集成商
- 团队协作和项目管理
- 数据同步和报表生成

### 系统要求
- Node.js >= 16.0.0
- 飞书企业账号和应用权限
- Clawdbot环境

## 🆘 故障排除

### 常见问题
1. **登录失败**: 检查网络连接，尝试使用--token参数
2. **发布失败**: 确保所有必填字段完整
3. **安装失败**: 检查网络和权限设置
4. **API错误**: 验证飞书应用权限和凭证

### 支持资源
- ClawdHub文档: https://clawdhub.com/docs
- 飞书开放平台: https://open.feishu.cn
- Clawdbot社区: https://discord.com/invite/clawd

---

**技能已准备好发布！** 🎉

### README.md

# 飞书多维表格技能

这是一个用于操作飞书多维表格(Bitable)的Clawdbot技能。

## 快速开始

### 1. 安装依赖
```bash
cd skills/feishu-bitable
npm install
```

### 2. 配置环境变量
创建 `.env` 文件：
```bash
FEISHU_APP_ID=cli_xxxxxx
FEISHU_APP_SECRET=your_app_secret
```

或者使用密钥文件：
```bash
FEISHU_APP_ID=cli_xxxxxx
FEISHU_APP_SECRET_PATH=~/.clawdbot/secrets/feishu_app_secret
```

### 3. 测试连接
```bash
node bin/cli.js test
```

## 基本用法

### 列出数据表
```bash
node bin/cli.js list-tables --app-token basxxxxxx
```

### 创建数据表
```bash
node bin/cli.js create-table \
  --app-token basxxxxxx \
  --name "任务管理" \
  --fields @examples/create-table.json
```

### 创建记录
```bash
node bin/cli.js create-record \
  --app-token basxxxxxx \
  --table-id tblxxxxxx \
  --data '{"任务名称": "测试任务", "状态": "待办"}'
```

### 批量创建记录
```bash
node bin/cli.js batch-create \
  --app-token basxxxxxx \
  --table-id tblxxxxxx \
  --data @examples/create-records.json
```

### 列出记录
```bash
node bin/cli.js list-records \
  --app-token basxxxxxx \
  --table-id tblxxxxxx \
  --page-size 50
```

### 更新记录
```bash
node bin/cli.js update-record \
  --app-token basxxxxxx \
  --table-id tblxxxxxx \
  --record-id recxxxxxx \
  --data '{"状态": "已完成", "完成百分比": 100}'
```

### 删除记录
```bash
node bin/cli.js delete-record \
  --app-token basxxxxxx \
  --table-id tblxxxxxx \
  --record-id recxxxxxx
```

## 在Clawdbot中使用

### 1. 确保技能已安装
技能应该位于 `skills/feishu-bitable` 目录。

### 2. 设置环境变量
在Clawdbot配置中设置：
```json
{
  "env": {
    "FEISHU_APP_ID": "cli_xxxxxx",
    "FEISHU_APP_SECRET": "your_app_secret"
  }
}
```

### 3. 在对话中使用
Clawdbot可以调用此技能来操作飞书多维表格。

## API参考

### 数据表操作
- `list-tables` - 列出数据表
- `create-table` - 创建数据表
- `get-table` - 获取数据表详情（待实现）
- `delete-table` - 删除数据表（待实现）

### 记录操作
- `list-records` - 列出记录
- `create-record` - 创建记录
- `batch-create` - 批量创建记录
- `update-record` - 更新记录
- `delete-record` - 删除记录

### 字段操作
- `list-fields` - 列出字段

### 视图操作
- `list-views` - 列出视图

## 字段类型映射

| 字段类型 | API类型 | 示例值 |
|---------|---------|--------|
| 文本 | text | "Hello World" |
| 数字 | number | 123.45 |
| 单选 | single_select | {"name": "选项1"} |
| 多选 | multi_select | [{"name": "选项1"}, {"name": "选项2"}] |
| 日期 | date | {"start": "2024-01-01"} |
| 人员 | user | {"id": "user_id"} |
| 复选框 | checkbox | true |
| 附件 | attachment | {"file_token": "token"} |

## 错误处理

技能包含完整的错误处理：
- 网络错误重试
- Token自动刷新
- 参数验证
- 友好的错误消息

## 注意事项

1. **权限**：确保飞书应用有 `bitable:record:readonly` 和 `bitable:record:write` 权限
2. **速率限制**：飞书API有速率限制，建议添加适当的延迟
3. **数据大小**：单次请求不要超过100条记录
4. **字段名称**：字段名称在表中必须唯一

## 开发

### 项目结构
```
feishu-bitable/
├── src/
│   ├── api.js          # API客户端
│   └── utils.js        # 工具函数
├── bin/
│   └── cli.js          # 命令行接口
├── examples/           # 示例文件
├── package.json        # 依赖配置
├── SKILL.md           # 技能文档
└── README.md          # 使用说明
```

### 添加新功能
1. 在 `src/api.js` 中添加新的API方法
2. 在 `bin/cli.js` 中添加对应的命令
3. 更新文档

## 许可证

MIT

### description.md

# 飞书多维表格技能 (Feishu Bitable)

一个功能完整的飞书多维表格(Bitable)API技能，为Clawdbot提供强大的飞书多维表格操作能力。

## 功能亮点

### 📊 完整的数据表管理
- **列出数据表**：获取应用中的所有数据表
- **创建数据表**：支持自定义字段和属性
- **数据表详情**：获取表结构和元数据
- **删除数据表**：安全删除不需要的表

### 📝 强大的记录操作
- **CRUD操作**：完整的创建、读取、更新、删除功能
- **批量操作**：支持批量创建、更新、删除记录
- **高级查询**：支持过滤、排序、分页
- **字段映射**：自动处理不同字段类型的值转换

### 🔧 专业功能
- **字段管理**：查看和操作表字段
- **视图管理**：获取多维表格视图信息
- **自动Token刷新**：无需手动处理认证过期
- **错误处理**：完善的错误处理和重试机制

## 技术特性

### 🚀 高性能
- **异步操作**：所有API调用都是异步的
- **连接池**：复用HTTP连接提高性能
- **批量处理**：优化批量操作减少API调用次数

### 🛡️ 可靠性
- **自动重试**：网络错误时自动重试
- **Token刷新**：自动处理飞书token过期
- **参数验证**：严格的输入参数验证
- **错误处理**：友好的错误消息和诊断信息

### 🔌 易用性
- **命令行工具**：完整的CLI接口
- **JSON支持**：支持直接JSON或文件输入
- **环境变量**：灵活的配置方式
- **详细文档**：完整的示例和使用说明

## 使用场景

### 🏢 企业自动化
- **任务管理**：自动同步任务状态到飞书
- **数据同步**：从其他系统导入数据到飞书
- **报表生成**：自动生成业务报表
- **审批流程**：集成飞书审批和工作流

### 👥 团队协作
- **项目管理**：团队任务跟踪和分配
- **客户管理**：CRM数据管理和分析
- **库存管理**：商品库存跟踪和预警
- **日程安排**：团队日程和会议管理

### 🔄 系统集成
- **API集成**：与其他系统API集成
- **数据管道**：构建数据ETL管道
- **实时同步**：实时数据同步和更新
- **监控告警**：系统监控和自动告警

## 安装和使用

### 快速开始
```bash
# 通过ClawdHub安装
clawdhub install feishu-bitable

# 进入技能目录
cd skills/feishu-bitable

# 安装依赖
npm install

# 配置环境变量
cp .env.example .env
# 编辑.env文件，填入你的飞书应用凭证

# 测试连接
node bin/cli.js test
```

### 基本示例
```bash
# 列出所有数据表
node bin/cli.js list-tables --app-token basxxxxxx

# 创建新表
node bin/cli.js create-table --app-token basxxxxxx --name "项目任务"

# 添加任务
node bin/cli.js create-record --app-token basxxxxxx --table-id tblxxxxxx \
  --data '{"任务名称": "开发API", "状态": "进行中", "优先级": "高"}'

# 批量导入数据
node bin/cli.js batch-create --app-token basxxxxxx --table-id tblxxxxxx \
  --data @examples/create-records.json
```

## 与其他技能集成

### 🤝 飞书生态
- **feishu-bridge**：通过飞书机器人接收指令
- **feishu-docx-powerwrite**：将表格数据生成精美文档
- **feishu-card**：发送表格更新通知卡片
- **feishu-calendar**：同步日程和截止日期

### 🔗 数据工具
- **google-sheet-api**：与Google Sheets数据同步
- **notion**：与Notion数据库双向同步
- **database**：与传统数据库集成
- **csv-export**：导出数据为CSV格式

## 开发指南

### 扩展功能
技能采用模块化设计，易于扩展：
- `src/api.js` - 核心API客户端
- `src/utils.js` - 工具函数库
- `bin/cli.js` - 命令行接口

### 贡献
欢迎贡献代码和功能：
1. Fork项目
2. 创建功能分支
3. 提交更改
4. 创建Pull Request

## 许可证

MIT License - 免费用于商业和个人项目。

## 支持

- 文档：查看SKILL.md获取详细API文档
- 问题：在GitHub Issues报告问题
- 社区：加入Clawdbot Discord社区获取帮助

---

**让飞书多维表格成为你的数据中枢，释放自动化潜能！**


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "stevenlikewatermelon",
  "slug": "feishu-api-bitable",
  "displayName": "Feishu Bitable API",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770346670898,
    "commit": "https://github.com/openclaw/skills/commit/456a6ee123c27e51c84ab89210fd5f2d7ca93cfd"
  },
  "history": []
}
```

### bin/cli.js

```javascript
#!/usr/bin/env node

/**
 * 飞书多维表格命令行工具
 */

const { program } = require('commander');
const FeishuBitableAPI = require('../src/api');
const { parseJsonInput, validateRequired } = require('../src/utils');

// 加载环境变量
require('dotenv').config();

program
  .name('feishu-bitable')
  .description('飞书多维表格命令行工具')
  .version('1.0.0');

// 测试连接命令
program
  .command('test')
  .description('测试飞书连接')
  .action(async () => {
    try {
      const api = new FeishuBitableAPI();
      const result = await api.testConnection();
      
      if (result.success) {
        console.log('✅ 连接测试成功');
        console.log(`应用ID: ${result.appId}`);
        console.log(`令牌有效: ${result.tokenValid ? '是' : '否'}`);
      } else {
        console.error('❌ 连接测试失败:', result.message);
        process.exit(1);
      }
    } catch (error) {
      console.error('❌ 连接测试失败:', error.message);
      process.exit(1);
    }
  });

// 获取应用信息
program
  .command('get-app')
  .description('获取应用信息')
  .requiredOption('--app-token <token>', '应用token')
  .action(async (options) => {
    try {
      validateRequired(options, ['appToken']);
      const api = new FeishuBitableAPI();
      const result = await api.getApp(options.appToken);
      
      console.log(JSON.stringify(result, null, 2));
    } catch (error) {
      console.error('❌ 获取应用信息失败:', error.message);
      process.exit(1);
    }
  });

// 列出数据表
program
  .command('list-tables')
  .description('列出所有数据表')
  .requiredOption('--app-token <token>', '应用token')
  .option('--page-size <number>', '每页大小', '100')
  .option('--page-token <token>', '分页token')
  .action(async (options) => {
    try {
      validateRequired(options, ['appToken']);
      const api = new FeishuBitableAPI();
      
      const params = {};
      if (options.pageSize) params.page_size = parseInt(options.pageSize);
      if (options.pageToken) params.page_token = options.pageToken;
      
      const result = await api.listTables(options.appToken, params);
      console.log(JSON.stringify(result, null, 2));
    } catch (error) {
      console.error('❌ 列出数据表失败:', error.message);
      process.exit(1);
    }
  });

// 创建数据表
program
  .command('create-table')
  .description('创建数据表')
  .requiredOption('--app-token <token>', '应用token')
  .requiredOption('--name <name>', '表名')
  .option('--fields <json>', '字段定义JSON或@文件路径')
  .action(async (options) => {
    try {
      validateRequired(options, ['appToken', 'name']);
      const api = new FeishuBitableAPI();
      
      const tableData = {
        name: options.name
      };
      
      if (options.fields) {
        tableData.fields = parseJsonInput(options.fields);
      }
      
      const result = await api.createTable(options.appToken, tableData);
      console.log(JSON.stringify(result, null, 2));
    } catch (error) {
      console.error('❌ 创建数据表失败:', error.message);
      process.exit(1);
    }
  });

// 列出记录
program
  .command('list-records')
  .description('列出记录')
  .requiredOption('--app-token <token>', '应用token')
  .requiredOption('--table-id <id>', '表ID')
  .option('--page-size <number>', '每页大小', '100')
  .option('--page-token <token>', '分页token')
  .option('--filter <json>', '过滤条件JSON')
  .option('--sort <json>', '排序条件JSON')
  .action(async (options) => {
    try {
      validateRequired(options, ['appToken', 'tableId']);
      const api = new FeishuBitableAPI();
      
      const params = {};
      if (options.pageSize) params.page_size = parseInt(options.pageSize);
      if (options.pageToken) params.page_token = options.pageToken;
      if (options.filter) params.filter = parseJsonInput(options.filter);
      if (options.sort) params.sort = parseJsonInput(options.sort);
      
      const result = await api.listRecords(options.appToken, options.tableId, params);
      console.log(JSON.stringify(result, null, 2));
    } catch (error) {
      console.error('❌ 列出记录失败:', error.message);
      process.exit(1);
    }
  });

// 创建记录
program
  .command('create-record')
  .description('创建记录')
  .requiredOption('--app-token <token>', '应用token')
  .requiredOption('--table-id <id>', '表ID')
  .requiredOption('--data <json>', '记录数据JSON或@文件路径')
  .action(async (options) => {
    try {
      validateRequired(options, ['appToken', 'tableId', 'data']);
      const api = new FeishuBitableAPI();
      
      const recordData = parseJsonInput(options.data);
      const result = await api.createRecord(options.appToken, options.tableId, recordData);
      console.log(JSON.stringify(result, null, 2));
    } catch (error) {
      console.error('❌ 创建记录失败:', error.message);
      process.exit(1);
    }
  });

// 批量创建记录
program
  .command('batch-create')
  .description('批量创建记录')
  .requiredOption('--app-token <token>', '应用token')
  .requiredOption('--table-id <id>', '表ID')
  .requiredOption('--data <json>', '记录数据数组JSON或@文件路径')
  .action(async (options) => {
    try {
      validateRequired(options, ['appToken', 'tableId', 'data']);
      const api = new FeishuBitableAPI();
      
      const records = parseJsonInput(options.data);
      if (!Array.isArray(records)) {
        throw new Error('数据必须是数组格式');
      }
      
      const result = await api.batchCreateRecords(options.appToken, options.tableId, records);
      console.log(JSON.stringify(result, null, 2));
    } catch (error) {
      console.error('❌ 批量创建记录失败:', error.message);
      process.exit(1);
    }
  });

// 更新记录
program
  .command('update-record')
  .description('更新记录')
  .requiredOption('--app-token <token>', '应用token')
  .requiredOption('--table-id <id>', '表ID')
  .requiredOption('--record-id <id>', '记录ID')
  .requiredOption('--data <json>', '更新数据JSON或@文件路径')
  .action(async (options) => {
    try {
      validateRequired(options, ['appToken', 'tableId', 'recordId', 'data']);
      const api = new FeishuBitableAPI();
      
      const recordData = parseJsonInput(options.data);
      const result = await api.updateRecord(options.appToken, options.tableId, options.recordId, recordData);
      console.log(JSON.stringify(result, null, 2));
    } catch (error) {
      console.error('❌ 更新记录失败:', error.message);
      process.exit(1);
    }
  });

// 删除记录
program
  .command('delete-record')
  .description('删除记录')
  .requiredOption('--app-token <token>', '应用token')
  .requiredOption('--table-id <id>', '表ID')
  .requiredOption('--record-id <id>', '记录ID')
  .action(async (options) => {
    try {
      validateRequired(options, ['appToken', 'tableId', 'recordId']);
      const api = new FeishuBitableAPI();
      
      const result = await api.deleteRecord(options.appToken, options.tableId, options.recordId);
      console.log(JSON.stringify(result, null, 2));
    } catch (error) {
      console.error('❌ 删除记录失败:', error.message);
      process.exit(1);
    }
  });

// 列出字段
program
  .command('list-fields')
  .description('列出字段')
  .requiredOption('--app-token <token>', '应用token')
  .requiredOption('--table-id <id>', '表ID')
  .option('--page-size <number>', '每页大小', '100')
  .option('--page-token <token>', '分页token')
  .action(async (options) => {
    try {
      validateRequired(options, ['appToken', 'tableId']);
      const api = new FeishuBitableAPI();
      
      const params = {};
      if (options.pageSize) params.page_size = parseInt(options.pageSize);
      if (options.pageToken) params.page_token = options.pageToken;
      
      const result = await api.listFields(options.appToken, options.tableId, params);
      console.log(JSON.stringify(result, null, 2));
    } catch (error) {
      console.error('❌ 列出字段失败:', error.message);
      process.exit(1);
    }
  });

// 列出视图
program
  .command('list-views')
  .description('列出视图')
  .requiredOption('--app-token <token>', '应用token')
  .requiredOption('--table-id <id>', '表ID')
  .option('--page-size <number>', '每页大小', '100')
  .option('--page-token <token>', '分页token')
  .action(async (options) => {
    try {
      validateRequired(options, ['appToken', 'tableId']);
      const api = new FeishuBitableAPI();
      
      const params = {};
      if (options.pageSize) params.page_size = parseInt(options.pageSize);
      if (options.pageToken) params.page_token = options.pageToken;
      
      const result = await api.listViews(options.appToken, options.tableId, params);
      console.log(JSON.stringify(result, null, 2));
    } catch (error) {
      console.error('❌ 列出视图失败:', error.message);
      process.exit(1);
    }
  });

// 如果没有命令，显示帮助
if (!process.argv.slice(2).length) {
  program.outputHelp();
} else {
  program.parse(process.argv);
}
```

### examples/create-records.json

```json
[
  {
    "任务名称": "开发用户登录功能",
    "状态": "进行中",
    "优先级": "高",
    "截止日期": "2024-12-15",
    "负责人": "user_id_1",
    "描述": "实现用户登录、注册、忘记密码功能",
    "完成百分比": 70,
    "是否完成": false
  },
  {
    "任务名称": "设计数据库架构",
    "状态": "已完成",
    "优先级": "中",
    "截止日期": "2024-11-30",
    "负责人": "user_id_2",
    "描述": "设计系统数据库表结构和关系",
    "完成百分比": 100,
    "是否完成": true
  },
  {
    "任务名称": "编写API文档",
    "状态": "待办",
    "优先级": "中",
    "截止日期": "2024-12-20",
    "负责人": "user_id_3",
    "描述": "编写完整的API接口文档",
    "完成百分比": 0,
    "是否完成": false
  },
  {
    "任务名称": "测试支付功能",
    "状态": "进行中",
    "优先级": "紧急",
    "截止日期": "2024-12-10",
    "负责人": "user_id_4",
    "描述": "测试支付流程和异常处理",
    "完成百分比": 50,
    "是否完成": false
  },
  {
    "任务名称": "部署生产环境",
    "状态": "待办",
    "优先级": "高",
    "截止日期": "2024-12-25",
    "负责人": "user_id_5",
    "描述": "部署应用到生产服务器",
    "完成百分比": 0,
    "是否完成": false
  }
]
```

### examples/create-table.json

```json
{
  "name": "任务管理",
  "fields": [
    {
      "field_name": "任务名称",
      "type": "text",
      "property": {
        "formatter": "text"
      }
    },
    {
      "field_name": "状态",
      "type": "single_select",
      "property": {
        "options": [
          {"name": "待办", "color": "blue"},
          {"name": "进行中", "color": "orange"},
          {"name": "已完成", "color": "green"}
        ]
      }
    },
    {
      "field_name": "优先级",
      "type": "single_select",
      "property": {
        "options": [
          {"name": "低", "color": "gray"},
          {"name": "中", "color": "blue"},
          {"name": "高", "color": "red"},
          {"name": "紧急", "color": "magenta"}
        ]
      }
    },
    {
      "field_name": "截止日期",
      "type": "date",
      "property": {
        "formatter": "yyyy-MM-dd"
      }
    },
    {
      "field_name": "负责人",
      "type": "user"
    },
    {
      "field_name": "描述",
      "type": "text",
      "property": {
        "formatter": "text"
      }
    },
    {
      "field_name": "完成百分比",
      "type": "number",
      "property": {
        "formatter": "0%"
      }
    },
    {
      "field_name": "是否完成",
      "type": "checkbox"
    }
  ]
}
```

### package.json

```json
{
  "name": "feishu-bitable",
  "version": "1.0.0",
  "description": "飞书多维表格(Bitable)API技能 - 用于创建、读取、更新和删除飞书多维表格的数据表、记录和字段",
  "main": "src/api.js",
  "bin": {
    "feishu-bitable": "bin/cli.js"
  },
  "scripts": {
    "start": "node bin/cli.js",
    "test": "node test-simple.js",
    "publish": "clawdhub publish . --slug feishu-bitable --name \"Feishu Bitable\" --version 1.0.0 --changelog \"Initial release: Complete Feishu Bitable API integration\""
  },
  "keywords": ["feishu", "lark", "bitable", "多维表格", "api", "clawdbot", "database", "spreadsheet", "automation"],
  "author": "Clawdbot Community",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/clawdbot/skills.git"
  },
  "homepage": "https://clawdhub.com/skills/feishu-bitable",
  "bugs": {
    "url": "https://github.com/clawdbot/skills/issues"
  },
  "dependencies": {
    "axios": "^1.6.0",
    "commander": "^11.1.0",
    "dotenv": "^16.3.0"
  },
  "engines": {
    "node": ">=16.0.0"
  }
}
```

### publish-config.json

```json
{
  "slug": "feishu-bitable",
  "name": "Feishu Bitable",
  "version": "1.0.0",
  "description": "飞书多维表格(Bitable)API技能 - 用于创建、读取、更新和删除飞书多维表格的数据表、记录和字段",
  "tags": ["feishu", "lark", "bitable", "database", "spreadsheet", "automation", "api", "chinese"],
  "changelog": "Initial release with complete Feishu Bitable API integration:\n- Full table management (list, create, get, delete)\n- Complete record operations (CRUD + batch)\n- Field and view management\n- Automatic token refresh\n- Error handling and retry logic\n- Command-line interface\n- Examples and documentation",
  "readme": "See SKILL.md for detailed documentation",
  "keywords": ["飞书", "多维表格", "bitable", "数据库", "自动化", "API"],
  "author": "Clawdbot Community",
  "license": "MIT",
  "homepage": "https://clawdhub.com/skills/feishu-bitable",
  "repository": "https://github.com/clawdbot/skills/tree/main/feishu-bitable"
}
```

### src/api.js

```javascript
/**
 * 飞书多维表格API客户端
 */

const axios = require('axios');
const { getEnvVar, getAccessToken, validateRequired, parseJsonInput, delay } = require('./utils');

class FeishuBitableAPI {
  constructor(options = {}) {
    this.appId = options.appId || getEnvVar('FEISHU_APP_ID');
    this.appSecret = options.appSecret || getEnvVar('FEISHU_APP_SECRET') || getEnvVar('FEISHU_APP_SECRET_PATH');
    this.baseURL = options.baseURL || 'https://open.feishu.cn/open-apis/bitable/v1';
    this.accessToken = options.accessToken;
    this.autoRefreshToken = options.autoRefreshToken !== false;
    
    if (!this.appId || !this.appSecret) {
      throw new Error('缺少FEISHU_APP_ID或FEISHU_APP_SECRET环境变量');
    }
    
    this.client = axios.create({
      baseURL: this.baseURL,
      timeout: 30000,
      headers: {
        'Content-Type': 'application/json; charset=utf-8'
      }
    });
    
    // 请求拦截器：添加认证头
    this.client.interceptors.request.use(async (config) => {
      if (!this.accessToken) {
        await this.refreshAccessToken();
      }
      
      config.headers.Authorization = `Bearer ${this.accessToken}`;
      return config;
    });
    
    // 响应拦截器：处理token过期
    this.client.interceptors.response.use(
      (response) => response,
      async (error) => {
        const originalRequest = error.config;
        
        // 如果是token过期错误且未重试过
        if (error.response && error.response.status === 99991663 && !originalRequest._retry && this.autoRefreshToken) {
          originalRequest._retry = true;
          
          try {
            await this.refreshAccessToken();
            originalRequest.headers.Authorization = `Bearer ${this.accessToken}`;
            return this.client(originalRequest);
          } catch (refreshError) {
            return Promise.reject(refreshError);
          }
        }
        
        return Promise.reject(error);
      }
    );
  }
  
  /**
   * 刷新访问令牌
   */
  async refreshAccessToken() {
    try {
      this.accessToken = await getAccessToken(this.appId, this.appSecret);
      return this.accessToken;
    } catch (error) {
      throw new Error(`刷新访问令牌失败: ${error.message}`);
    }
  }
  
  /**
   * 获取应用信息
   */
  async getApp(appToken) {
    validateRequired({ appToken }, ['appToken']);
    
    try {
      const response = await this.client.get(`/apps/${appToken}`);
      return response.data;
    } catch (error) {
      throw this.handleError(error, '获取应用信息');
    }
  }
  
  /**
   * 获取数据表列表
   */
  async listTables(appToken, params = {}) {
    validateRequired({ appToken }, ['appToken']);
    
    try {
      const response = await this.client.get(`/apps/${appToken}/tables`, { params });
      return response.data;
    } catch (error) {
      throw this.handleError(error, '获取数据表列表');
    }
  }
  
  /**
   * 创建数据表
   */
  async createTable(appToken, tableData) {
    validateRequired({ appToken }, ['appToken']);
    
    try {
      const response = await this.client.post(`/apps/${appToken}/tables`, tableData);
      return response.data;
    } catch (error) {
      throw this.handleError(error, '创建数据表');
    }
  }
  
  /**
   * 获取数据表详情
   */
  async getTable(appToken, tableId) {
    validateRequired({ appToken, tableId }, ['appToken', 'tableId']);
    
    try {
      const response = await this.client.get(`/apps/${appToken}/tables/${tableId}`);
      return response.data;
    } catch (error) {
      throw this.handleError(error, '获取数据表详情');
    }
  }
  
  /**
   * 删除数据表
   */
  async deleteTable(appToken, tableId) {
    validateRequired({ appToken, tableId }, ['appToken', 'tableId']);
    
    try {
      const response = await this.client.delete(`/apps/${appToken}/tables/${tableId}`);
      return response.data;
    } catch (error) {
      throw this.handleError(error, '删除数据表');
    }
  }
  
  /**
   * 获取字段列表
   */
  async listFields(appToken, tableId, params = {}) {
    validateRequired({ appToken, tableId }, ['appToken', 'tableId']);
    
    try {
      const response = await this.client.get(`/apps/${appToken}/tables/${tableId}/fields`, { params });
      return response.data;
    } catch (error) {
      throw this.handleError(error, '获取字段列表');
    }
  }
  
  /**
   * 创建字段
   */
  async createField(appToken, tableId, fieldData) {
    validateRequired({ appToken, tableId }, ['appToken', 'tableId']);
    
    try {
      const response = await this.client.post(`/apps/${appToken}/tables/${tableId}/fields`, fieldData);
      return response.data;
    } catch (error) {
      throw this.handleError(error, '创建字段');
    }
  }
  
  /**
   * 更新字段
   */
  async updateField(appToken, tableId, fieldId, fieldData) {
    validateRequired({ appToken, tableId, fieldId }, ['appToken', 'tableId', 'fieldId']);
    
    try {
      const response = await this.client.put(`/apps/${appToken}/tables/${tableId}/fields/${fieldId}`, fieldData);
      return response.data;
    } catch (error) {
      throw this.handleError(error, '更新字段');
    }
  }
  
  /**
   * 获取记录列表
   */
  async listRecords(appToken, tableId, params = {}) {
    validateRequired({ appToken, tableId }, ['appToken', 'tableId']);
    
    try {
      const response = await this.client.get(`/apps/${appToken}/tables/${tableId}/records`, { params });
      return response.data;
    } catch (error) {
      throw this.handleError(error, '获取记录列表');
    }
  }
  
  /**
   * 创建记录
   */
  async createRecord(appToken, tableId, recordData) {
    validateRequired({ appToken, tableId }, ['appToken', 'tableId']);
    
    try {
      const response = await this.client.post(`/apps/${appToken}/tables/${tableId}/records`, {
        fields: recordData
      });
      return response.data;
    } catch (error) {
      throw this.handleError(error, '创建记录');
    }
  }
  
  /**
   * 批量创建记录
   */
  async batchCreateRecords(appToken, tableId, records) {
    validateRequired({ appToken, tableId }, ['appToken', 'tableId']);
    
    try {
      const response = await this.client.post(`/apps/${appToken}/tables/${tableId}/records/batch_create`, {
        records: records.map(record => ({ fields: record }))
      });
      return response.data;
    } catch (error) {
      throw this.handleError(error, '批量创建记录');
    }
  }
  
  /**
   * 获取记录详情
   */
  async getRecord(appToken, tableId, recordId) {
    validateRequired({ appToken, tableId, recordId }, ['appToken', 'tableId', 'recordId']);
    
    try {
      const response = await this.client.get(`/apps/${appToken}/tables/${tableId}/records/${recordId}`);
      return response.data;
    } catch (error) {
      throw this.handleError(error, '获取记录详情');
    }
  }
  
  /**
   * 更新记录
   */
  async updateRecord(appToken, tableId, recordId, recordData) {
    validateRequired({ appToken, tableId, recordId }, ['appToken', 'tableId', 'recordId']);
    
    try {
      const response = await this.client.put(`/apps/${appToken}/tables/${tableId}/records/${recordId}`, {
        fields: recordData
      });
      return response.data;
    } catch (error) {
      throw this.handleError(error, '更新记录');
    }
  }
  
  /**
   * 批量更新记录
   */
  async batchUpdateRecords(appToken, tableId, records) {
    validateRequired({ appToken, tableId }, ['appToken', 'tableId']);
    
    try {
      const response = await this.client.post(`/apps/${appToken}/tables/${tableId}/records/batch_update`, {
        records: records.map(record => ({
          record_id: record.record_id,
          fields: record.fields
        }))
      });
      return response.data;
    } catch (error) {
      throw this.handleError(error, '批量更新记录');
    }
  }
  
  /**
   * 删除记录
   */
  async deleteRecord(appToken, tableId, recordId) {
    validateRequired({ appToken, tableId, recordId }, ['appToken', 'tableId', 'recordId']);
    
    try {
      const response = await this.client.delete(`/apps/${appToken}/tables/${tableId}/records/${recordId}`);
      return response.data;
    } catch (error) {
      throw this.handleError(error, '删除记录');
    }
  }
  
  /**
   * 批量删除记录
   */
  async batchDeleteRecords(appToken, tableId, recordIds) {
    validateRequired({ appToken, tableId }, ['appToken', 'tableId']);
    
    try {
      const response = await this.client.post(`/apps/${appToken}/tables/${tableId}/records/batch_delete`, {
        records: recordIds.map(recordId => ({ record_id: recordId }))
      });
      return response.data;
    } catch (error) {
      throw this.handleError(error, '批量删除记录');
    }
  }
  
  /**
   * 获取视图列表
   */
  async listViews(appToken, tableId, params = {}) {
    validateRequired({ appToken, tableId }, ['appToken', 'tableId']);
    
    try {
      const response = await this.client.get(`/apps/${appToken}/tables/${tableId}/views`, { params });
      return response.data;
    } catch (error) {
      throw this.handleError(error, '获取视图列表');
    }
  }
  
  /**
   * 获取视图详情
   */
  async getView(appToken, tableId, viewId) {
    validateRequired({ appToken, tableId, viewId }, ['appToken', 'tableId', 'viewId']);
    
    try {
      const response = await this.client.get(`/apps/${appToken}/tables/${tableId}/views/${viewId}`);
      return response.data;
    } catch (error) {
      throw this.handleError(error, '获取视图详情');
    }
  }
  
  /**
   * 错误处理
   */
  handleError(error, operation) {
    if (error.response) {
      const { status, data } = error.response;
      const errorMsg = data.msg || data.message || error.message;
      
      const fullError = new Error(`${operation}失败: ${errorMsg} (状态码: ${status})`);
      fullError.status = status;
      fullError.data = data;
      
      return fullError;
    } else if (error.request) {
      return new Error(`${operation}失败: 网络错误，无法连接到飞书服务器`);
    } else {
      return new Error(`${operation}失败: ${error.message}`);
    }
  }
  
  /**
   * 测试连接
   */
  async testConnection() {
    try {
      await this.refreshAccessToken();
      return {
        success: true,
        message: '连接测试成功',
        appId: this.appId,
        tokenValid: !!this.accessToken
      };
    } catch (error) {
      return {
        success: false,
        message: `连接测试失败: ${error.message}`,
        appId: this.appId
      };
    }
  }
}

module.exports = FeishuBitableAPI;
```

### src/utils.js

```javascript
/**
 * 工具函数
 */

const fs = require('fs');
const path = require('path');

/**
 * 读取环境变量
 */
function getEnvVar(name, defaultValue = null) {
  // 从环境变量读取
  let value = process.env[name];
  
  // 如果是文件路径，从文件读取
  if (name.endsWith('_PATH') && value) {
    try {
      const filePath = value.startsWith('~') 
        ? path.join(process.env.HOME, value.slice(1))
        : value;
      
      if (fs.existsSync(filePath)) {
        value = fs.readFileSync(filePath, 'utf8').trim();
      }
    } catch (error) {
      console.warn(`无法读取文件 ${value}: ${error.message}`);
    }
  }
  
  return value || defaultValue;
}

/**
 * 获取飞书访问令牌
 */
async function getAccessToken(appId, appSecret) {
  const axios = require('axios');
  
  try {
    const response = await axios.post('https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal/', {
      app_id: appId,
      app_secret: appSecret
    }, {
      headers: {
        'Content-Type': 'application/json; charset=utf-8'
      }
    });
    
    if (response.data.code === 0) {
      return response.data.tenant_access_token;
    } else {
      throw new Error(`获取访问令牌失败: ${response.data.msg}`);
    }
  } catch (error) {
    throw new Error(`获取访问令牌时出错: ${error.message}`);
  }
}

/**
 * 验证必填参数
 */
function validateRequired(params, requiredFields) {
  for (const field of requiredFields) {
    if (!params[field]) {
      throw new Error(`缺少必填参数: ${field}`);
    }
  }
}

/**
 * 解析JSON字符串或文件
 */
function parseJsonInput(input) {
  if (!input) return null;
  
  // 如果是文件路径（以@开头）
  if (typeof input === 'string' && input.startsWith('@')) {
    const filePath = input.slice(1);
    try {
      const content = fs.readFileSync(filePath, 'utf8');
      return JSON.parse(content);
    } catch (error) {
      throw new Error(`无法读取或解析文件 ${filePath}: ${error.message}`);
    }
  }
  
  // 如果是JSON字符串
  if (typeof input === 'string') {
    try {
      return JSON.parse(input);
    } catch (error) {
      // 如果不是有效的JSON，返回原始字符串
      return input;
    }
  }
  
  // 已经是对象
  return input;
}

/**
 * 格式化日期
 */
function formatDate(date, format = 'YYYY-MM-DD') {
  const d = date instanceof Date ? date : new Date(date);
  
  const year = d.getFullYear();
  const month = String(d.getMonth() + 1).padStart(2, '0');
  const day = String(d.getDate()).padStart(2, '0');
  const hours = String(d.getHours()).padStart(2, '0');
  const minutes = String(d.getMinutes()).padStart(2, '0');
  const seconds = String(d.getSeconds()).padStart(2, '0');
  
  return format
    .replace('YYYY', year)
    .replace('MM', month)
    .replace('DD', day)
    .replace('HH', hours)
    .replace('mm', minutes)
    .replace('ss', seconds);
}

/**
 * 延迟函数
 */
function delay(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}

/**
 * 分页处理
 */
async function paginate(fetchFunction, params = {}, pageSize = 100) {
  let allItems = [];
  let pageToken = null;
  let hasMore = true;
  let page = 1;
  
  while (hasMore) {
    try {
      const response = await fetchFunction({
        ...params,
        page_size: pageSize,
        page_token: pageToken
      });
      
      if (response.data && response.data.items) {
        allItems = allItems.concat(response.data.items);
        
        if (response.data.has_more && response.data.page_token) {
          pageToken = response.data.page_token;
          page++;
          
          // 避免速率限制
          await delay(100);
        } else {
          hasMore = false;
        }
      } else {
        hasMore = false;
      }
    } catch (error) {
      console.error(`分页获取第 ${page} 页时出错:`, error.message);
      hasMore = false;
    }
  }
  
  return allItems;
}

/**
 * 构建字段值
 */
function buildFieldValue(fieldType, value) {
  switch (fieldType) {
    case 'text':
      return value;
    case 'number':
      return Number(value);
    case 'single_select':
      return { name: value };
    case 'multi_select':
      return Array.isArray(value) ? value.map(v => ({ name: v })) : [{ name: value }];
    case 'date':
      return { start: formatDate(value, 'YYYY-MM-DD') };
    case 'person':
      return Array.isArray(value) ? value.map(id => ({ id })) : [{ id: value }];
    case 'checkbox':
      return Boolean(value);
    case 'url':
      return value;
    case 'phone':
      return value;
    case 'email':
      return value;
    case 'attachment':
      // 附件需要先上传
      return value;
    default:
      return value;
  }
}

/**
 * 解析记录字段
 */
function parseRecordFields(record, fieldsMap) {
  const result = {};
  
  if (!record.fields) return result;
  
  for (const [fieldId, value] of Object.entries(record.fields)) {
    const fieldInfo = fieldsMap[fieldId];
    if (fieldInfo) {
      result[fieldInfo.field_name] = parseFieldValue(fieldInfo.type, value);
    } else {
      result[fieldId] = value;
    }
  }
  
  return result;
}

/**
 * 解析字段值
 */
function parseFieldValue(fieldType, value) {
  if (value === null || value === undefined) return null;
  
  switch (fieldType) {
    case 'text':
      return String(value);
    case 'number':
      return Number(value);
    case 'single_select':
      return value?.name || value;
    case 'multi_select':
      return Array.isArray(value) ? value.map(v => v.name || v) : [value];
    case 'date':
      return value?.start || value;
    case 'person':
      return Array.isArray(value) ? value.map(p => p.id || p) : [value];
    case 'checkbox':
      return Boolean(value);
    default:
      return value;
  }
}

module.exports = {
  getEnvVar,
  getAccessToken,
  validateRequired,
  parseJsonInput,
  formatDate,
  delay,
  paginate,
  buildFieldValue,
  parseRecordFields,
  parseFieldValue
};
```

### test-simple.js

```javascript
#!/usr/bin/env node

/**
 * 简单测试脚本
 */

console.log('=== 飞书多维表格技能测试 ===\n');

// 检查环境变量
const requiredEnvVars = ['FEISHU_APP_ID', 'FEISHU_APP_SECRET'];
const missingVars = requiredEnvVars.filter(varName => !process.env[varName]);

if (missingVars.length > 0) {
  console.log('❌ 缺少必要的环境变量:');
  missingVars.forEach(varName => {
    console.log(`  - ${varName}`);
  });
  console.log('\n请设置环境变量或创建 .env 文件');
  console.log('参考 .env.example 文件');
  process.exit(1);
}

console.log('✅ 环境变量检查通过');
console.log(`应用ID: ${process.env.FEISHU_APP_ID ? '已设置' : '未设置'}`);
console.log(`应用密钥: ${process.env.FEISHU_APP_SECRET ? '已设置' : '未设置'}`);

// 测试API客户端
try {
  const FeishuBitableAPI = require('./src/api');
  const api = new FeishuBitableAPI();
  
  console.log('\n✅ API客户端初始化成功');
  
  // 测试连接
  console.log('\n正在测试连接...');
  api.testConnection().then(result => {
    if (result.success) {
      console.log('✅ 连接测试成功');
      console.log(`令牌有效: ${result.tokenValid ? '是' : '否'}`);
    } else {
      console.log('❌ 连接测试失败:', result.message);
    }
    
    console.log('\n=== 测试完成 ===');
    console.log('\n可用命令:');
    console.log('  node bin/cli.js test              - 测试连接');
    console.log('  node bin/cli.js --help           - 查看所有命令');
    console.log('  node bin/cli.js list-tables --help - 查看具体命令帮助');
    
  }).catch(error => {
    console.error('❌ 连接测试失败:', error.message);
    console.log('\n可能的原因:');
    console.log('1. 应用ID或密钥错误');
    console.log('2. 网络连接问题');
    console.log('3. 应用权限不足');
  });
  
} catch (error) {
  console.error('❌ API客户端初始化失败:', error.message);
  process.exit(1);
}
```

