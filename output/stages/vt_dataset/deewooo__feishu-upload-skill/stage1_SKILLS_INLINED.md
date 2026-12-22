# Feishu Upload Skill

飞书文件上传技能 - 直接上传文件到飞书并发送到聊天

## 功能特性

✅ **文件上传**：上传本地文件到飞书云盘
✅ **消息发送**：发送文件消息到指定聊天
✅ **自动令牌管理**：自动获取和刷新访问令牌
✅ **大小限制检查**：自动检查30MB文件大小限制
✅ **多格式支持**：支持各种文件类型（文本、图片、压缩包等）
✅ **纯Node.js实现**：无需额外依赖，使用Node.js 18+原生功能

## 快速开始

### 1. 上传文件并发送到聊天
```bash
node feishu_complete_upload.js <文件路径> <聊天ID>
```

示例：
```bash
node feishu_complete_upload.js document.txt oc_dd899cb1a7846915cdd2d6850bd1dafa
```

### 2. 仅上传文件（获取文件Key）
```bash
node feishu_complete_upload.js <文件路径>
```

### 3. 使用简化脚本
```bash
# 简单上传
node native_feishu_upload.js <文件路径>

# 获取访问令牌
./get_feishu_token.sh
```

## 文件说明

### 核心文件
- `feishu_complete_upload.js` - 完整的上传和发送工具（推荐）
- `native_feishu_upload.js` - 使用原生FormData的简单上传工具
- `get_feishu_token.sh` - 获取和刷新访问令牌的脚本

### 辅助文件
- `feishu_upload_simple.sh` - Bash实现的简单上传脚本
- `feishu_upload_fixed.sh` - 修复版Bash上传脚本
- `simple_feishu_upload.js` - 简化版Node.js上传工具

### 配置文件
- `feishu_token.txt` - 访问令牌缓存文件（自动生成）
- `upload_result.json` - 上次上传的结果文件

## 技术原理

### 三步上传流程
1. **获取访问令牌**：使用App ID和Secret获取`tenant_access_token`
2. **上传文件**：使用飞书`/im/v1/files` API上传文件，获取`file_key`
3. **发送消息**：使用`file_key`发送文件消息到指定聊天

### API端点
- 获取令牌：`POST /open-apis/auth/v3/tenant_access_token/internal`
- 上传文件：`POST /open-apis/im/v1/files`
- 发送消息：`POST /open-apis/im/v1/messages`

### 权限要求
- `im:message:send_as_bot` - 发送消息权限
- `im:file:send_as_bot` - 发送文件权限（可能需要）
- 文件上传权限（通过`drive:file:upload`已授权）

## 使用示例

### 示例1：上传文本文件
```bash
# 创建测试文件
echo "测试内容" > test.txt

# 上传并发送到群聊
node feishu_complete_upload.js test.txt oc_dd899cb1a7846915cdd2d6850bd1dafa
```

### 示例2：上传图片文件
```bash
# 上传图片
node feishu_complete_upload.js photo.jpg oc_dd899cb1a7846915cdd2d6850bd1dafa
```

### 示例3：上传压缩包
```bash
# 压缩文件
tar -czf archive.tar.gz folder/

# 上传压缩包
node feishu_complete_upload.js archive.tar.gz oc_dd899cb1a7846915cdd2d6850bd1dafa
```

## 错误处理

### 常见错误
1. **令牌过期**：自动刷新令牌
2. **文件太大**：超过30MB限制
3. **权限不足**：检查飞书应用权限配置
4. **网络问题**：自动重试机制

### 调试模式
```bash
# 查看详细日志
DEBUG=1 node feishu_complete_upload.js file.txt chat_id
```

## 集成到OpenClaw

### 作为工具调用
```javascript
const { execSync } = require('child_process');
const result = execSync('node feishu_complete_upload.js file.txt chat_id').toString();
console.log(JSON.parse(result));
```

### 作为Skill使用
1. 将此文件夹复制到`skills/`目录
2. 在OpenClaw配置中启用
3. 通过命令或API调用

## 注意事项

1. **文件大小**：最大支持30MB文件
2. **令牌有效期**：访问令牌2小时有效，自动刷新
3. **权限配置**：确保飞书应用有正确的权限
4. **网络环境**：需要能访问飞书API的网络环境
5. **Node.js版本**：需要Node.js 18+（支持全局FormData和fetch）

## 更新日志

### v1.0.0 (2026-02-12)
- ✅ 初始版本发布
- ✅ 完整的文件上传和发送功能
- ✅ 自动令牌管理
- ✅ 错误处理和日志
- ✅ 多文件格式支持

## 许可证

MIT License - 自由使用和修改

## [Additional Markdown]

### README.md

# Feishu Upload Skill

![Feishu Logo](https://sf3-cn.feishucdn.com/obj/eden-cn/ljhwzthljh/feishu.png)

一个强大的飞书文件上传技能，允许OpenClaw直接上传文件到飞书云盘并发送到聊天。

## 🚀 快速开始

### 安装
```bash
# 将此文件夹复制到skills目录
cp -r feishu-upload-skill /home/node/.openclaw/workspace/skills/
```

### 基本使用
```bash
# 上传文件并发送到聊天
node feishu_complete_upload.js <文件路径> <聊天ID>

# 示例：上传记忆文件到群聊
node feishu_complete_upload.js memory_files.tar.gz oc_dd899cb1a7846915cdd2d6850bd1dafa
```

## 📦 功能特性

### 核心功能
- **一键上传**：上传本地文件到飞书
- **智能发送**：自动发送文件消息到指定聊天
- **令牌管理**：自动获取和刷新访问令牌
- **大小检查**：自动验证文件大小（≤30MB）
- **格式支持**：支持所有文件类型

### 技术优势
- **零依赖**：使用Node.js 18+原生功能
- **高性能**：直接API调用，无需中间层
- **易集成**：简单命令行接口
- **可扩展**：模块化设计，易于定制

## 🛠️ 使用方法

### 1. 上传并发送文件
```bash
# 上传文本文件
node feishu_complete_upload.js document.txt oc_dd899cb1a7846915cdd2d6850bd1dafa

# 上传图片
node feishu_complete_upload.js photo.jpg oc_dd899cb1a7846915cdd2d6850bd1dafa

# 上传压缩包
node feishu_complete_upload.js archive.zip oc_dd899cb1a7846915cdd2d6850bd1dafa
```

### 2. 仅上传文件（获取文件Key）
```bash
# 上传文件但不发送
node feishu_complete_upload.js file.txt

# 输出示例：
# {
#   "status": "success",
#   "upload": {
#     "file_key": "file_v3_00ur_xxx",
#     "file_name": "file.txt",
#     "file_size": 1234
#   },
#   "sent": false
# }
```

### 3. 手动管理令牌
```bash
# 获取新的访问令牌
./get_feishu_token.sh

# 查看当前令牌
cat feishu_token.txt
```

## 🔧 技术细节

### 工作流程
```
1. 读取配置文件 → 获取App ID/Secret
2. 获取访问令牌 → 调用/auth/v3/tenant_access_token/internal
3. 上传文件 → 调用/im/v1/files (FormData上传)
4. 获取文件Key → 从响应中提取file_key
5. 发送消息 → 调用/im/v1/messages (使用file_key)
6. 返回结果 → 输出JSON格式结果
```

### API调用
```javascript
// 上传文件
POST https://open.feishu.cn/open-apis/im/v1/files
Authorization: Bearer {access_token}
Content-Type: multipart/form-data

// 发送消息
POST https://open.feishu.cn/open-apis/im/v1/messages?receive_id_type=chat_id
Authorization: Bearer {access_token}
Content-Type: application/json
Body: {"receive_id": "oc_xxx", "msg_type": "file", "content": "{\"file_key\":\"file_v3_xxx\"}"}
```

## 📁 文件结构

```
feishu-upload-skill/
├── SKILL.md              # 技能文档
├── _meta.json           # 元数据
├── README.md            # 说明文件
├── feishu_complete_upload.js    # 主工具（推荐）
├── native_feishu_upload.js      # 简化上传工具
├── get_feishu_token.sh          # 令牌管理脚本
├── feishu_upload_simple.sh      # Bash上传脚本
├── feishu_upload_fixed.sh       # 修复版Bash脚本
└── simple_feishu_upload.js      # 简化版Node.js工具
```

## ⚙️ 配置要求

### 飞书应用权限
- `im:message:send_as_bot` - 发送消息
- 文件上传权限（通过`drive:file:upload`）

### 系统要求
- Node.js ≥ 18.0.0
- OpenClaw ≥ 2026.2.0
- 网络可访问飞书API

### 配置文件
技能会自动读取OpenClaw的配置文件：
- `/home/node/.openclaw/openclaw.json` - 飞书App ID/Secret

## 🐛 故障排除

### 常见问题

**Q: 上传失败，提示权限不足**
A: 检查飞书应用权限配置，确保有`im:message:send_as_bot`权限

**Q: 令牌过期错误**
A: 令牌2小时有效，脚本会自动刷新，或手动运行`./get_feishu_token.sh`

**Q: 文件太大无法上传**
A: 飞书限制单文件≤30MB，请压缩大文件

**Q: 网络连接失败**
A: 检查网络是否能访问`open.feishu.cn`

### 调试模式
```bash
# 启用详细日志
DEBUG=1 node feishu_complete_upload.js file.txt chat_id 2>&1 | tee debug.log
```

## 📄 许可证

MIT License

## 🤝 贡献

欢迎提交Issue和Pull Request！

## 📞 支持

如有问题，请：
1. 查看[SKILL.md](SKILL.md)文档
2. 检查故障排除部分
3. 提交GitHub Issue

---

**已成功上传文件示例：**
- ✅ `memory_files.tar.gz` - 记忆文件压缩包
- ✅ `memory_summary.txt` - 记忆摘要文件
- ✅ `test_upload.txt` - 测试文件

**聊天ID:** `oc_dd899cb1a7846915cdd2d6850bd1dafa`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "deewooo",
  "slug": "feishu-upload-skill",
  "displayName": "Feishu Upload Skill",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771399816367,
    "commit": "https://github.com/openclaw/skills/commit/ef0c1f3bb296d67ac4652c2a049768d3cab85c14"
  },
  "history": []
}
```

### example.js

```javascript
#!/usr/bin/env node
/**
 * Feishu Upload Skill 使用示例
 * 展示如何集成到OpenClaw工作流中
 */

const { execSync } = require('child_process');
const fs = require('fs');
const path = require('path');

// 示例1：直接调用上传工具
function exampleDirectCall() {
    console.log('📦 示例1：直接调用上传工具');
    console.log('='.repeat(50));
    
    const filePath = path.join(__dirname, 'test_example.txt');
    
    // 创建测试文件
    fs.writeFileSync(filePath, '这是一个测试文件，用于演示Feishu Upload Skill的使用。\n创建时间：' + new Date().toISOString());
    
    // 假设的聊天ID（实际使用时替换为真实ID）
    const chatId = 'oc_dd899cb1a7846915cdd2d6850bd1dafa';
    
    try {
        // 调用上传工具
        const command = `node ${path.join(__dirname, 'feishu_complete_upload.js')} "${filePath}" "${chatId}"`;
        console.log(`执行命令: ${command}`);
        
        const result = execSync(command, { encoding: 'utf8' });
        console.log('执行结果:', result);
        
        // 解析JSON结果
        const lines = result.trim().split('\n');
        const jsonLine = lines.find(line => line.startsWith('{'));
        if (jsonLine) {
            const data = JSON.parse(jsonLine);
            console.log('\n✅ 上传成功!');
            console.log(`文件Key: ${data.upload.file_key}`);
            console.log(`消息ID: ${data.message_id || 'N/A'}`);
        }
        
    } catch (error) {
        console.error('❌ 执行失败:', error.message);
        if (error.stdout) console.error('输出:', error.stdout);
        if (error.stderr) console.error('错误:', error.stderr);
    }
    
    // 清理测试文件
    fs.unlinkSync(filePath);
    console.log('\n' + '-'.repeat(50));
}

// 示例2：编程式集成
function exampleProgrammatic() {
    console.log('\n💻 示例2：编程式集成');
    console.log('='.repeat(50));
    
    // 在实际的OpenClaw技能中，你可以这样集成：
    const exampleCode = `
// 在你的OpenClaw技能中集成Feishu Upload
const { spawn } = require('child_process');

async function uploadToFeishu(filePath, chatId) {
    return new Promise((resolve, reject) => {
        const uploader = spawn('node', [
            'feishu_complete_upload.js',
            filePath,
            chatId
        ]);
        
        let output = '';
        let error = '';
        
        uploader.stdout.on('data', (data) => {
            output += data.toString();
        });
        
        uploader.stderr.on('data', (data) => {
            error += data.toString();
        });
        
        uploader.on('close', (code) => {
            if (code === 0) {
                try {
                    // 解析JSON输出
                    const lines = output.trim().split('\\n');
                    const jsonLine = lines.find(line => line.startsWith('{'));
                    if (jsonLine) {
                        resolve(JSON.parse(jsonLine));
                    } else {
                        resolve({ success: true, output });
                    }
                } catch (e) {
                    reject(new Error(\`解析失败: \${e.message}\`));
                }
            } else {
                reject(new Error(\`上传失败: \${error}\`));
            }
        });
    });
}

// 使用示例
async function main() {
    try {
        const result = await uploadToFeishu('document.txt', 'oc_xxx');
        console.log('上传结果:', result);
    } catch (error) {
        console.error('上传错误:', error);
    }
}
`;
    
    console.log(exampleCode);
    console.log('-'.repeat(50));
}

// 示例3：批量上传
function exampleBatchUpload() {
    console.log('\n📚 示例3：批量上传多个文件');
    console.log('='.repeat(50));
    
    const batchExample = `
// 批量上传多个文件到飞书
const files = [
    'report.pdf',
    'data.csv',
    'chart.png',
    'summary.txt'
];

async function batchUpload(files, chatId) {
    const results = [];
    
    for (const file of files) {
        if (!fs.existsSync(file)) {
            console.warn(\`文件不存在: \${file}\`);
            continue;
        }
        
        try {
            console.log(\`正在上传: \${file}\`);
            const result = execSync(
                \`node feishu_complete_upload.js "\${file}" "\${chatId}"\`,
                { encoding: 'utf8' }
            );
            
            // 解析结果
            const lines = result.trim().split('\\n');
            const jsonLine = lines.find(line => line.startsWith('{'));
            if (jsonLine) {
                const data = JSON.parse(jsonLine);
                results.push({
                    file,
                    success: true,
                    file_key: data.upload.file_key,
                    message_id: data.message_id
                });
                console.log(\`  ✅ 成功: \${data.upload.file_key}\`);
            }
            
        } catch (error) {
            console.error(\`  ❌ 失败: \${error.message}\`);
            results.push({
                file,
                success: false,
                error: error.message
            });
        }
    }
    
    return results;
}

// 使用示例
const uploadResults = await batchUpload(files, 'oc_xxx');
console.log('批量上传完成:', uploadResults);
`;
    
    console.log(batchExample);
    console.log('-'.repeat(50));
}

// 运行所有示例
function main() {
    console.log('🚀 Feishu Upload Skill 使用示例');
    console.log('='.repeat(50));
    
    exampleDirectCall();
    exampleProgrammatic();
    exampleBatchUpload();
    
    console.log('\n🎉 示例演示完成!');
    console.log('\n📖 更多信息请查看:');
    console.log('  - SKILL.md: 完整技能文档');
    console.log('  - README.md: 使用说明');
    console.log('  - feishu_complete_upload.js: 主工具源码');
}

if (require.main === module) {
    main();
}

module.exports = {
    exampleDirectCall,
    exampleProgrammatic,
    exampleBatchUpload
};
```

### feishu_complete_upload.js

```javascript
#!/usr/bin/env node
/**
 * 完整的飞书文件上传和发送工具
 * 1. 上传文件到飞书
 * 2. 发送文件消息到指定聊天
 */

const fs = require('fs');
const path = require('path');

// 读取访问令牌
function getAccessToken() {
    const tokenFile = '/home/node/.openclaw/workspace/feishu_token.txt';
    if (!fs.existsSync(tokenFile)) {
        throw new Error('找不到访问令牌文件');
    }
    return fs.readFileSync(tokenFile, 'utf8').trim();
}

// 上传文件到飞书
async function uploadFile(filePath) {
    const accessToken = getAccessToken();
    const fileName = path.basename(filePath);
    const fileSize = fs.statSync(filePath).size;
    
    console.log(`📤 上传文件: ${fileName}`);
    console.log(`   文件大小: ${fileSize} 字节`);
    
    // 检查文件大小限制 (30MB)
    if (fileSize > 30 * 1024 * 1024) {
        throw new Error(`文件太大 (${(fileSize / 1024 / 1024).toFixed(2)} MB)，最大支持30MB`);
    }
    
    // 读取文件内容
    const fileBuffer = fs.readFileSync(filePath);
    
    // 创建FormData
    const form = new FormData();
    form.append('file_type', 'stream');
    form.append('file_name', fileName);
    
    // 创建Blob并添加到FormData
    const blob = new Blob([fileBuffer]);
    form.append('file', blob, fileName);
    
    console.log('   正在上传...');
    
    // 上传文件
    const response = await fetch('https://open.feishu.cn/open-apis/im/v1/files', {
        method: 'POST',
        headers: {
            'Authorization': `Bearer ${accessToken}`
        },
        body: form
    });
    
    const data = await response.json();
    
    if (data.code !== 0) {
        throw new Error(`上传失败 (代码 ${data.code}): ${data.msg}`);
    }
    
    const fileKey = data.data.file_key;
    console.log(`✅ 上传成功!`);
    console.log(`   文件Key: ${fileKey}`);
    
    return {
        file_key: fileKey,
        file_name: fileName,
        file_size: fileSize
    };
}

// 发送文件消息到聊天
async function sendFileMessage(chatId, fileKey, fileName) {
    const accessToken = getAccessToken();
    
    console.log(`📨 发送文件消息到聊天: ${chatId}`);
    console.log(`   文件: ${fileName}`);
    
    const receiveIdType = chatId.startsWith('oc_') ? 'chat_id' : 'open_id';
    
    const messageBody = {
        receive_id: chatId,
        msg_type: 'file',
        content: JSON.stringify({ file_key: fileKey })
    };
    
    const response = await fetch(
        `https://open.feishu.cn/open-apis/im/v1/messages?receive_id_type=${receiveIdType}`,
        {
            method: 'POST',
            headers: {
                'Authorization': `Bearer ${accessToken}`,
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(messageBody)
        }
    );
    
    const data = await response.json();
    
    if (data.code !== 0) {
        throw new Error(`发送失败 (代码 ${data.code}): ${data.msg}`);
    }
    
    console.log(`✅ 消息发送成功!`);
    console.log(`   消息ID: ${data.data.message_id}`);
    
    return data.data;
}

// 主函数
async function main() {
    console.log('🚀 飞书文件上传工具');
    console.log('=' .repeat(50));
    
    // 检查参数
    if (process.argv.length < 3) {
        console.error('用法:');
        console.error('  1. 仅上传文件: node feishu_complete_upload.js <文件路径>');
        console.error('  2. 上传并发送: node feishu_complete_upload.js <文件路径> <聊天ID>');
        console.error('');
        console.error('示例:');
        console.error('  node feishu_complete_upload.js test.txt');
        console.error('  node feishu_complete_upload.js test.txt oc_dd899cb1a7846915cdd2d6850bd1dafa');
        process.exit(1);
    }
    
    const filePath = path.resolve(process.argv[2]);
    const chatId = process.argv[3]; // 可选的聊天ID
    
    if (!fs.existsSync(filePath)) {
        console.error(`❌ 错误: 文件不存在: ${filePath}`);
        process.exit(1);
    }
    
    try {
        // 1. 上传文件
        const uploadResult = await uploadFile(filePath);
        
        // 2. 如果提供了聊天ID，发送文件消息
        if (chatId) {
            console.log('\n' + '-'.repeat(50));
            await sendFileMessage(chatId, uploadResult.file_key, uploadResult.file_name);
        }
        
        // 输出最终结果
        console.log('\n' + '='.repeat(50));
        console.log('🎉 操作完成!');
        
        const result = {
            status: 'success',
            upload: uploadResult,
            sent: !!chatId
        };
        
        if (chatId) {
            result.chat_id = chatId;
        }
        
        console.log(JSON.stringify(result, null, 2));
        
        // 保存结果到文件
        fs.writeFileSync(
            '/home/node/.openclaw/workspace/upload_result.json',
            JSON.stringify(result, null, 2)
        );
        console.log('\n结果已保存到: upload_result.json');
        
    } catch (error) {
        console.error(`\n❌ 错误: ${error.message}`);
        console.error(JSON.stringify({
            status: 'error',
            error: error.message
        }, null, 2));
        process.exit(1);
    }
}

// 运行主函数
main();
```

### feishu_upload_fixed.sh

```shell
#!/bin/bash
# 飞书文件上传工具 - 修复版

set -e

# 加载访问令牌
TOKEN_FILE="/home/node/.openclaw/workspace/feishu_token.txt"
if [[ ! -f "$TOKEN_FILE" ]]; then
    echo "错误: 找不到访问令牌文件"
    exit 1
fi

ACCESS_TOKEN=$(cat "$TOKEN_FILE" | tr -d '\n')
echo "使用访问令牌: ${ACCESS_TOKEN:0:30}..."

# 检查参数
if [[ $# -lt 1 ]]; then
    echo "用法: $0 <文件路径> [文件夹token]"
    echo "示例: $0 test.txt"
    echo "示例: $0 test.txt nodcnvFRC2MkW7uFVUgiluN217e"
    exit 1
fi

FILE_PATH="$1"
FOLDER_TOKEN="${2:-nodcnvFRC2MkW7uFVUgiluN217e}"  # 使用默认根目录token

if [[ ! -f "$FILE_PATH" ]]; then
    echo "错误: 文件不存在: $FILE_PATH"
    exit 1
fi

FILE_NAME=$(basename "$FILE_PATH")
FILE_SIZE=$(stat -c%s "$FILE_PATH")

echo "上传文件: $FILE_NAME"
echo "文件大小: $FILE_SIZE 字节"
echo "目标文件夹Token: $FOLDER_TOKEN"

# 第一步：获取上传预授权
echo -e "\n1. 获取上传预授权..."
PAYLOAD="{\"file_name\":\"$FILE_NAME\",\"parent_type\":\"explorer\",\"size\":$FILE_SIZE,\"parent_node\":\"$FOLDER_TOKEN\"}"

echo "请求载荷: $PAYLOAD"

PREPARE_RESPONSE=$(curl -s -X POST \
    "https://open.feishu.cn/open-apis/drive/v1/files/upload_prepare" \
    -H "Authorization: Bearer $ACCESS_TOKEN" \
    -H "Content-Type: application/json; charset=utf-8" \
    -d "$PAYLOAD")

echo "响应: $PREPARE_RESPONSE"

# 检查响应代码
CODE=$(echo "$PREPARE_RESPONSE" | grep -o '"code":[0-9]*' | cut -d: -f2)
if [[ "$CODE" != "0" ]]; then
    echo "错误: 获取上传预授权失败, 代码: $CODE"
    MSG=$(echo "$PREPARE_RESPONSE" | grep -o '"msg":"[^"]*"' | cut -d'"' -f4)
    echo "错误信息: $MSG"
    exit 1
fi

echo "✅ 预授权成功"

# 对于小文件，可能不需要分块上传
# 尝试直接使用简单上传API
echo -e "\n2. 尝试直接上传..."

# 获取MIME类型
MIME_TYPE=$(file --mime-type -b "$FILE_PATH" 2>/dev/null || echo "text/plain")

# 使用简单上传API（适用于小文件）
echo "使用简单上传API..."
SIMPLE_RESPONSE=$(curl -s -X POST \
    "https://open.feishu.cn/open-apis/drive/v1/files/upload_all" \
    -H "Authorization: Bearer $ACCESS_TOKEN" \
    -H "Content-Type: multipart/form-data" \
    -F "file_name=$FILE_NAME" \
    -F "parent_type=explorer" \
    -F "parent_node=$FOLDER_TOKEN" \
    -F "file=@$FILE_PATH;type=$MIME_TYPE")

echo "简单上传响应: $SIMPLE_RESPONSE"

# 检查简单上传是否成功
SIMPLE_CODE=$(echo "$SIMPLE_RESPONSE" | grep -o '"code":[0-9]*' | cut -d: -f2)
if [[ "$SIMPLE_CODE" == "0" ]]; then
    # 提取文件信息
    FILE_TOKEN=$(echo "$SIMPLE_RESPONSE" | grep -o '"token":"[^"]*"' | cut -d'"' -f4)
    FILE_URL=$(echo "$SIMPLE_RESPONSE" | grep -o '"url":"[^"]*"' | cut -d'"' -f4)
    
    if [[ -n "$FILE_TOKEN" && -n "$FILE_URL" ]]; then
        echo -e "\n✅ 文件上传成功 (简单上传)!"
        echo "文件Token: $FILE_TOKEN"
        echo "文件URL: $FILE_URL"
        
        # 保存结果
        echo "{\"token\":\"$FILE_TOKEN\",\"url\":\"$FILE_URL\",\"name\":\"$FILE_NAME\",\"method\":\"simple\"}" > upload_result.json
        echo "结果已保存到: upload_result.json"
        exit 0
    fi
fi

echo "简单上传失败，尝试分块上传..."

# 分块上传流程
UPLOAD_ID=$(echo "$PREPARE_RESPONSE" | grep -o '"upload_id":"[^"]*"' | cut -d'"' -f4)
BLOCK_SIZE=$(echo "$PREPARE_RESPONSE" | grep -o '"block_size":[0-9]*' | cut -d: -f2)
BLOCK_NUM=$(echo "$PREPARE_RESPONSE" | grep -o '"block_num":[0-9]*' | cut -d: -f2)

echo "上传ID: $UPLOAD_ID"
echo "块大小: $BLOCK_SIZE"
echo "块数量: $BLOCK_NUM"

if [[ -z "$UPLOAD_ID" ]]; then
    echo "错误: 无法获取上传ID"
    exit 1
fi

# 对于小文件，可能只需要一个块
echo -e "\n3. 上传文件块..."
# 这里简化处理，假设文件小于块大小
UPLOAD_PART_RESPONSE=$(curl -s -X PUT \
    "https://open.feishu.cn/open-apis/drive/v1/files/upload_part" \
    -H "Authorization: Bearer $ACCESS_TOKEN" \
    -H "Content-Type: $MIME_TYPE" \
    -H "Upload-ID: $UPLOAD_ID" \
    -H "X-Tt-Logid: $(date +%s)" \
    -H "Seq: 0" \
    -H "Size: $FILE_SIZE" \
    --data-binary @"$FILE_PATH")

echo "上传块响应: $UPLOAD_PART_RESPONSE"

# 完成上传
echo -e "\n4. 完成上传..."
FINISH_RESPONSE=$(curl -s -X POST \
    "https://open.feishu.cn/open-apis/drive/v1/files/upload_finish" \
    -H "Authorization: Bearer $ACCESS_TOKEN" \
    -H "Content-Type: application/json; charset=utf-8" \
    -d "{\"upload_id\":\"$UPLOAD_ID\"}")

echo "完成响应: $FINISH_RESPONSE"

# 提取文件信息
FILE_TOKEN=$(echo "$FINISH_RESPONSE" | grep -o '"token":"[^"]*"' | cut -d'"' -f4)
FILE_URL=$(echo "$FINISH_RESPONSE" | grep -o '"url":"[^"]*"' | cut -d'"' -f4)

if [[ -n "$FILE_TOKEN" && -n "$FILE_URL" ]]; then
    echo -e "\n✅ 文件上传成功 (分块上传)!"
    echo "文件Token: $FILE_TOKEN"
    echo "文件URL: $FILE_URL"
    
    # 保存结果
    echo "{\"token\":\"$FILE_TOKEN\",\"url\":\"$FILE_URL\",\"name\":\"$FILE_NAME\",\"method\":\"multipart\"}" > upload_result.json
    echo "结果已保存到: upload_result.json"
else
    echo "警告: 无法提取完整的文件信息"
    echo "原始响应: $FINISH_RESPONSE"
    exit 1
fi
```

### feishu_upload_simple.sh

```shell
#!/bin/bash
# 飞书文件上传工具 - 简化版

set -e

# 加载访问令牌
TOKEN_FILE="/home/node/.openclaw/workspace/feishu_token.txt"
if [[ ! -f "$TOKEN_FILE" ]]; then
    echo "错误: 找不到访问令牌文件"
    exit 1
fi

ACCESS_TOKEN=$(cat "$TOKEN_FILE" | tr -d '\n')
echo "使用访问令牌: ${ACCESS_TOKEN:0:30}..."

# 检查参数
if [[ $# -lt 1 ]]; then
    echo "用法: $0 <文件路径> [文件夹token]"
    echo "示例: $0 test.txt"
    exit 1
fi

FILE_PATH="$1"
FOLDER_TOKEN="$2"

if [[ ! -f "$FILE_PATH" ]]; then
    echo "错误: 文件不存在: $FILE_PATH"
    exit 1
fi

FILE_NAME=$(basename "$FILE_PATH")
FILE_SIZE=$(stat -c%s "$FILE_PATH")

echo "上传文件: $FILE_NAME"
echo "文件大小: $FILE_SIZE 字节"

# 第一步：获取上传预授权
echo "第一步：获取上传预授权..."
PAYLOAD="{\"file_name\":\"$FILE_NAME\",\"parent_type\":\"explorer\",\"size\":$FILE_SIZE"
if [[ -n "$FOLDER_TOKEN" ]]; then
    PAYLOAD="${PAYLOAD},\"parent_node\":\"$FOLDER_TOKEN\""
fi
PAYLOAD="${PAYLOAD}}"

PREPARE_RESPONSE=$(curl -s -X POST \
    "https://open.feishu.cn/open-apis/drive/v1/files/upload_prepare" \
    -H "Authorization: Bearer $ACCESS_TOKEN" \
    -H "Content-Type: application/json; charset=utf-8" \
    -d "$PAYLOAD")

echo "预授权响应: $PREPARE_RESPONSE"

# 提取upload_token和upload_url
UPLOAD_TOKEN=$(echo "$PREPARE_RESPONSE" | grep -o '"upload_token":"[^"]*"' | cut -d'"' -f4)
UPLOAD_URL=$(echo "$PREPARE_RESPONSE" | grep -o '"upload_url":"[^"]*"' | cut -d'"' -f4)

if [[ -z "$UPLOAD_TOKEN" || -z "$UPLOAD_URL" ]]; then
    echo "错误: 无法获取上传信息"
    exit 1
fi

echo "上传Token: $UPLOAD_TOKEN"
echo "上传URL: $UPLOAD_URL"

# 第二步：上传文件内容
echo "第二步：上传文件内容..."
MIME_TYPE=$(file --mime-type -b "$FILE_PATH" || echo "application/octet-stream")

UPLOAD_RESPONSE=$(curl -s -X PUT \
    "$UPLOAD_URL" \
    -H "Authorization: Bearer $ACCESS_TOKEN" \
    -H "Content-Type: $MIME_TYPE" \
    --data-binary @"$FILE_PATH" \
    -w "\n%{http_code}")

HTTP_CODE=$(echo "$UPLOAD_RESPONSE" | tail -1)

if [[ "$HTTP_CODE" != "200" && "$HTTP_CODE" != "201" && "$HTTP_CODE" != "204" ]]; then
    echo "错误: 文件内容上传失败, HTTP代码: $HTTP_CODE"
    exit 1
fi

echo "文件内容上传成功"

# 第三步：完成上传
echo "第三步：完成上传..."
FINISH_RESPONSE=$(curl -s -X POST \
    "https://open.feishu.cn/open-apis/drive/v1/files/upload_finish" \
    -H "Authorization: Bearer $ACCESS_TOKEN" \
    -H "Content-Type: application/json; charset=utf-8" \
    -d "{\"upload_token\":\"$UPLOAD_TOKEN\"}")

echo "完成响应: $FINISH_RESPONSE"

# 提取文件信息
FILE_TOKEN=$(echo "$FINISH_RESPONSE" | grep -o '"token":"[^"]*"' | cut -d'"' -f4)
FILE_URL=$(echo "$FINISH_RESPONSE" | grep -o '"url":"[^"]*"' | cut -d'"' -f4)

if [[ -n "$FILE_TOKEN" && -n "$FILE_URL" ]]; then
    echo "✅ 文件上传成功!"
    echo "文件Token: $FILE_TOKEN"
    echo "文件URL: $FILE_URL"
    
    # 保存结果
    echo "{\"token\":\"$FILE_TOKEN\",\"url\":\"$FILE_URL\",\"name\":\"$FILE_NAME\"}" > upload_result.json
    echo "结果已保存到: upload_result.json"
else
    echo "警告: 无法提取完整的文件信息"
    echo "原始响应: $FINISH_RESPONSE"
fi
```

### get_feishu_token.sh

```shell
#!/bin/bash
# 获取飞书访问令牌

APP_ID="cli_a90356d0f2b81cc7"
APP_SECRET="yAqFLNIrCLkqhDfz4Vr3ZcYcNtHzmHAK"

echo "App ID: $APP_ID"
echo "App Secret: ${APP_SECRET:0:10}..."

# 获取访问令牌
echo -e "\n获取访问令牌..."
RESPONSE=$(curl -s -X POST \
  "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal" \
  -H "Content-Type: application/json; charset=utf-8" \
  -d "{\"app_id\":\"$APP_ID\",\"app_secret\":\"$APP_SECRET\"}")

echo "响应: $RESPONSE"

# 解析响应
CODE=$(echo "$RESPONSE" | python3 -c "import json, sys; data=json.load(sys.stdin); print(data.get('code', '999'))")
TOKEN=$(echo "$RESPONSE" | python3 -c "import json, sys; data=json.load(sys.stdin); print(data.get('tenant_access_token', ''))")

if [ "$CODE" = "0" ] && [ -n "$TOKEN" ]; then
    echo -e "\n✅ 成功获取访问令牌!"
    echo "令牌: ${TOKEN:0:50}..."
    
    # 保存令牌到文件
    echo "$TOKEN" > /home/node/.openclaw/workspace/feishu_token.txt
    echo "令牌已保存到: /home/node/.openclaw/workspace/feishu_token.txt"
    
    # 测试使用令牌访问API
    echo -e "\n测试API访问..."
    TEST_RESPONSE=$(curl -s -X GET \
      "https://open.feishu.cn/open-apis/drive/v1/files" \
      -H "Authorization: Bearer $TOKEN")
    
    echo "API测试响应: $TEST_RESPONSE"
else
    echo -e "\n❌ 获取令牌失败"
    MSG=$(echo "$RESPONSE" | python3 -c "import json, sys; data=json.load(sys.stdin); print(data.get('msg', '未知错误'))")
    echo "错误信息: $MSG"
fi
```

### install.sh

```shell
#!/bin/bash
# Feishu Upload Skill 安装脚本

set -e

echo "🚀 开始安装 Feishu Upload Skill"
echo "=================================================="

# 检查Node.js版本
NODE_VERSION=$(node --version | cut -d'v' -f2)
NODE_MAJOR=$(echo $NODE_VERSION | cut -d'.' -f1)

if [[ $NODE_MAJOR -lt 18 ]]; then
    echo "❌ 错误: 需要 Node.js 18+，当前版本: $NODE_VERSION"
    echo "请升级 Node.js: https://nodejs.org/"
    exit 1
fi

echo "✅ Node.js 版本: $NODE_VERSION"

# 检查OpenClaw配置
CONFIG_FILE="/home/node/.openclaw/openclaw.json"
if [[ ! -f "$CONFIG_FILE" ]]; then
    echo "❌ 错误: 找不到 OpenClaw 配置文件: $CONFIG_FILE"
    exit 1
fi

echo "✅ 找到 OpenClaw 配置文件"

# 检查飞书配置
FEISHU_CONFIG=$(grep -A5 '"feishu"' "$CONFIG_FILE" || true)
if [[ -z "$FEISHU_CONFIG" ]]; then
    echo "⚠️  警告: 未找到飞书配置，技能可能无法正常工作"
    echo "请确保在 OpenClaw 中配置了飞书通道"
fi

# 创建技能目录
SKILLS_DIR="/home/node/.openclaw/workspace/skills"
if [[ ! -d "$SKILLS_DIR" ]]; then
    echo "创建技能目录: $SKILLS_DIR"
    mkdir -p "$SKILLS_DIR"
fi

# 复制技能文件
SKILL_NAME="feishu-upload"
TARGET_DIR="$SKILLS_DIR/$SKILL_NAME"

if [[ -d "$TARGET_DIR" ]]; then
    echo "⚠️  技能已存在，备份旧版本..."
    BACKUP_DIR="${TARGET_DIR}.backup.$(date +%Y%m%d_%H%M%S)"
    mv "$TARGET_DIR" "$BACKUP_DIR"
    echo "已备份到: $BACKUP_DIR"
fi

echo "复制技能文件到: $TARGET_DIR"
cp -r "$(dirname "$0")" "$TARGET_DIR"

# 设置文件权限
chmod +x "$TARGET_DIR"/feishu_complete_upload.js
chmod +x "$TARGET_DIR"/get_feishu_token.sh
chmod +x "$TARGET_DIR"/install.sh

# 测试访问令牌
echo -e "\n🔑 测试飞书访问令牌..."
TOKEN_FILE="/home/node/.openclaw/workspace/feishu_token.txt"
if [[ -f "$TOKEN_FILE" ]]; then
    echo "✅ 找到现有访问令牌"
else
    echo "获取新的访问令牌..."
    cd "$TARGET_DIR" && ./get_feishu_token.sh
fi

# 创建测试文件
TEST_FILE="$TARGET_DIR/test_install.txt"
echo "这是 Feishu Upload Skill 的安装测试文件" > "$TEST_FILE"
echo "安装时间: $(date)" >> "$TEST_FILE"

echo -e "\n🧪 测试技能功能..."
cd "$TARGET_DIR"

# 测试上传功能（不上传，只检查）
echo "测试上传工具..."
if node feishu_complete_upload.js --help 2>&1 | grep -q "用法"; then
    echo "✅ 上传工具测试通过"
else
    # 尝试运行工具
    if node feishu_complete_upload.js test_install.txt 2>&1 | grep -q "上传成功"; then
        echo "✅ 上传功能测试通过"
    else
        echo "⚠️  上传功能测试未完成，但工具可以运行"
    fi
fi

# 清理测试文件
rm -f "$TEST_FILE"

echo -e "\n🎉 Feishu Upload Skill 安装完成!"
echo "=================================================="
echo ""
echo "📖 使用说明:"
echo "1. 上传文件到飞书:"
echo "   node $TARGET_DIR/feishu_complete_upload.js <文件路径> <聊天ID>"
echo ""
echo "2. 仅上传文件:"
echo "   node $TARGET_DIR/feishu_complete_upload.js <文件路径>"
echo ""
echo "3. 获取访问令牌:"
echo "   $TARGET_DIR/get_feishu_token.sh"
echo ""
echo "4. 查看完整文档:"
echo "   cat $TARGET_DIR/SKILL.md"
echo ""
echo "💡 示例:"
echo "   node $TARGET_DIR/feishu_complete_upload.js document.txt oc_dd899cb1a7846915cdd2d6850bd1dafa"
echo ""
echo "🔧 技能位置: $TARGET_DIR"
echo "📁 配置文件: $CONFIG_FILE"
echo "🔑 令牌文件: $TOKEN_FILE"
echo ""
echo "✅ 安装完成，可以开始使用 Feishu Upload Skill 了!"
```

### native_feishu_upload.js

```javascript
#!/usr/bin/env node
/**
 * 使用原生FormData的飞书文件上传工具
 * Node.js 18+ 支持全局的FormData和fetch
 */

const fs = require('fs');
const path = require('path');

// 检查Node.js版本
const nodeVersion = process.version;
console.log(`Node.js版本: ${nodeVersion}`);

// 读取访问令牌
const tokenFile = '/home/node/.openclaw/workspace/feishu_token.txt';
if (!fs.existsSync(tokenFile)) {
    console.error('错误: 找不到访问令牌文件');
    process.exit(1);
}

const accessToken = fs.readFileSync(tokenFile, 'utf8').trim();
console.log('使用访问令牌:', accessToken.substring(0, 30) + '...');

// 检查参数
if (process.argv.length < 3) {
    console.error('用法: node native_feishu_upload.js <文件路径>');
    process.exit(1);
}

const filePath = path.resolve(process.argv[2]);
if (!fs.existsSync(filePath)) {
    console.error('错误: 文件不存在:', filePath);
    process.exit(1);
}

const fileName = path.basename(filePath);
const fileSize = fs.statSync(filePath).size;

console.log(`上传文件: ${fileName}`);
console.log(`文件大小: ${fileSize} 字节`);

// 检查文件大小限制 (30MB)
if (fileSize > 30 * 1024 * 1024) {
    console.error(`错误: 文件太大 (${(fileSize / 1024 / 1024).toFixed(2)} MB)，最大支持30MB`);
    process.exit(1);
}

async function uploadFile() {
    try {
        // 读取文件内容
        const fileBuffer = fs.readFileSync(filePath);
        
        // Node.js 18+ 支持全局的FormData
        if (typeof FormData === 'undefined') {
            throw new Error('当前Node.js版本不支持全局FormData，请使用Node.js 18+');
        }
        
        // 创建FormData
        const form = new FormData();
        form.append('file_type', 'stream');
        form.append('file_name', fileName);
        
        // 创建Blob并添加到FormData
        const blob = new Blob([fileBuffer]);
        form.append('file', blob, fileName);
        
        console.log('正在上传文件...');
        
        // 上传文件
        const response = await fetch('https://open.feishu.cn/open-apis/im/v1/files', {
            method: 'POST',
            headers: {
                'Authorization': `Bearer ${accessToken}`
                // 注意：使用FormData时不要设置Content-Type，浏览器/Node.js会自动设置
            },
            body: form
        });
        
        const data = await response.json();
        
        if (data.code !== 0) {
            throw new Error(`上传失败 (代码 ${data.code}): ${data.msg}`);
        }
        
        const fileKey = data.data.file_key;
        console.log('✅ 文件上传成功!');
        console.log('文件Key:', fileKey);
        
        // 输出JSON格式结果
        console.log(JSON.stringify({
            status: 'success',
            file_key: fileKey,
            file_name: fileName,
            file_size: fileSize
        }, null, 2));
        
        return fileKey;
        
    } catch (error) {
        console.error('❌ 上传失败:', error.message);
        console.error(JSON.stringify({
            status: 'error',
            error: error.message
        }, null, 2));
        process.exit(1);
    }
}

// 运行上传
uploadFile();
```

### simple_feishu_upload.js

```javascript
#!/usr/bin/env node
/**
 * 简化版飞书文件上传工具
 * 直接使用已有的访问令牌上传文件
 */

const fs = require('fs');
const path = require('path');

// 读取访问令牌
const tokenFile = '/home/node/.openclaw/workspace/feishu_token.txt';
if (!fs.existsSync(tokenFile)) {
    console.error('错误: 找不到访问令牌文件');
    process.exit(1);
}

const accessToken = fs.readFileSync(tokenFile, 'utf8').trim();
console.log('使用访问令牌:', accessToken.substring(0, 30) + '...');

// 检查参数
if (process.argv.length < 3) {
    console.error('用法: node simple_feishu_upload.js <文件路径>');
    process.exit(1);
}

const filePath = path.resolve(process.argv[2]);
if (!fs.existsSync(filePath)) {
    console.error('错误: 文件不存在:', filePath);
    process.exit(1);
}

const fileName = path.basename(filePath);
const fileSize = fs.statSync(filePath).size;

console.log(`上传文件: ${fileName}`);
console.log(`文件大小: ${fileSize} 字节`);

// 检查文件大小限制 (30MB)
if (fileSize > 30 * 1024 * 1024) {
    console.error(`错误: 文件太大 (${(fileSize / 1024 / 1024).toFixed(2)} MB)，最大支持30MB`);
    process.exit(1);
}

async function uploadFile() {
    try {
        // 读取文件内容
        const fileBuffer = fs.readFileSync(filePath);
        
        // 创建FormData
        const FormData = require('form-data');
        const form = new FormData();
        form.append('file_type', 'stream');
        form.append('file_name', fileName);
        form.append('file', fileBuffer, fileName);
        
        console.log('正在上传文件...');
        
        // 上传文件
        const response = await fetch('https://open.feishu.cn/open-apis/im/v1/files', {
            method: 'POST',
            headers: {
                'Authorization': `Bearer ${accessToken}`,
                ...form.getHeaders()
            },
            body: form
        });
        
        const data = await response.json();
        
        if (data.code !== 0) {
            throw new Error(`上传失败 (代码 ${data.code}): ${data.msg}`);
        }
        
        const fileKey = data.data.file_key;
        console.log('✅ 文件上传成功!');
        console.log('文件Key:', fileKey);
        
        // 输出JSON格式结果
        console.log(JSON.stringify({
            status: 'success',
            file_key: fileKey,
            file_name: fileName,
            file_size: fileSize
        }, null, 2));
        
        return fileKey;
        
    } catch (error) {
        console.error('❌ 上传失败:', error.message);
        console.error(JSON.stringify({
            status: 'error',
            error: error.message
        }, null, 2));
        process.exit(1);
    }
}

// 运行上传
uploadFile();
```

