# Feishu Bitable Skill

操作飞书多维表格（Bitable/Base）记录。

## 功能
- 列出 Base 内的表
- 向表中新增记录/任务

## 使用方式
该技能目前主要作为库/模板使用：

```javascript
const { addRecord } = require('./add_task');
// addRecord(appToken, tableId, fields)
```

## 配置
- `FEISHU_APP_ID`
- `FEISHU_APP_SECRET`

## [Additional Markdown]

### README.md

# Feishu Bitable Skill

Manipulate Feishu Bitable (Base) records.

## Features
- List tables in a Base.
- Add records/tasks to a table.

## Usage
This skill is primarily used as a library or template.

```javascript
const { addRecord } = require('./add_task');
// addRecord(appToken, tableId, fields)
```

## Configuration
- `FEISHU_APP_ID`
- `FEISHU_APP_SECRET`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "autogame-17",
  "slug": "feishu-bitable",
  "displayName": "feishu-bitable",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771155419756,
    "commit": "https://github.com/openclaw/skills/commit/363ad39a53398ad65b171180ae0a1efe661baf7d"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1770791186983,
      "commit": "https://github.com/openclaw/skills/commit/de50230279687a89cb92bd0720b741ad1804b673"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770317665738,
      "commit": "https://github.com/openclaw/skills/commit/e3dedcd76d5de484f0b96324bf85bfcb3f5f552d"
    }
  ]
}
```

### add_task.js

```javascript
const fetch = require('node-fetch');
const path = require('path');
const { getTenantAccessToken } = require('../feishu-doc/lib/auth');

async function apiRequest(url, method = 'GET', body = null) {
    const token = await getTenantAccessToken();
    const options = {
        method,
        headers: {
            'Authorization': `Bearer ${token}`,
            'Content-Type': 'application/json'
        }
    };
    if (body) options.body = JSON.stringify(body);

    const res = await fetch(url, options);
    const data = await res.json();
    return data;
}

async function listTables(appToken) {
    const url = `https://open.feishu.cn/open-apis/bitable/v1/apps/${appToken}/tables`;
    const data = await apiRequest(url);
    if (data.code !== 0) throw new Error(`List Tables Failed: ${data.msg}`);
    return data.data.items;
}

async function addRecord(appToken, tableId, fields) {
    const url = `https://open.feishu.cn/open-apis/bitable/v1/apps/${appToken}/tables/${tableId}/records`;
    const data = await apiRequest(url, 'POST', { fields });
    if (data.code !== 0) throw new Error(`Add Record Failed: ${data.msg}`);
    return data.data.record;
}

async function main() {
    const appToken = 'D1albdySZaU6ncsx4WzcGZfOn1B';
    const tableName = '数据表';
    
    try {
        // 1. Find Table ID
        console.log(`Listing tables for App ${appToken}...`);
        const tables = await listTables(appToken);
        const table = tables.find(t => t.name === tableName);
        
        if (!table) {
            console.error(`Table "${tableName}" not found. Available: ${tables.map(t => t.name).join(', ')}`);
            return;
        }
        
        const tableId = table.table_id;
        console.log(`Found Table ID: ${tableId}`);

        // 2. Add Record
        // Fields: { "文本": "调整NPC晚上睡眠值下降速度", "单选": "P1" }
        const newRecord = {
            "文本": "调整NPC晚上睡眠值下降速度",
            "单选": "P1" // Assuming P1 for "Important"
        };

        console.log(`Adding record: ${JSON.stringify(newRecord)}...`);
        const record = await addRecord(appToken, tableId, newRecord);
        console.log(`✅ Record Added! Record ID: ${record.record_id}`);

    } catch (e) {
        console.error(`Error: ${e.message}`);
    }
}

main();
```

### add_task_dynamic.js

```javascript
const fetch = require('node-fetch');
const path = require('path');
// Fix: Adjust path to auth.js (it is in skills/feishu-doc/lib/auth.js)
const { getTenantAccessToken } = require('../../skills/feishu-doc/lib/auth');

async function apiRequest(url, method = 'GET', body = null) {
    const token = await getTenantAccessToken();
    const options = {
        method,
        headers: {
            'Authorization': `Bearer ${token}`,
            'Content-Type': 'application/json'
        }
    };
    if (body) options.body = JSON.stringify(body);

    const res = await fetch(url, options);
    const data = await res.json();
    return data;
}

async function listTables(appToken) {
    const url = `https://open.feishu.cn/open-apis/bitable/v1/apps/${appToken}/tables`;
    const data = await apiRequest(url);
    if (data.code !== 0) throw new Error(`List Tables Failed: ${data.msg}`);
    return data.data.items;
}

async function addRecord(appToken, tableId, fields) {
    const url = `https://open.feishu.cn/open-apis/bitable/v1/apps/${appToken}/tables/${tableId}/records`;
    const data = await apiRequest(url, 'POST', { fields });
    if (data.code !== 0) throw new Error(`Add Record Failed: ${data.msg}`);
    return data.data.record;
}

async function main() {
    const appToken = 'D1albdySZaU6ncsx4WzcGZfOn1B';
    const tableName = '数据表'; // The default table name found in fetch result
    
    // Parse arguments
    const taskName = process.argv[2] || "拓展无限获取";
    const priority = process.argv[3] || "P1";

    try {
        // 1. Find Table ID
        console.log(`Listing tables for App ${appToken}...`);
        const tables = await listTables(appToken);
        const table = tables.find(t => t.name === tableName);
        
        if (!table) {
            console.error(`Table "${tableName}" not found. Available: ${tables.map(t => t.name).join(', ')}`);
            return;
        }
        
        const tableId = table.table_id;
        console.log(`Found Table ID: ${tableId}`);

        // 2. Add Record
        const newRecord = {
            "文本": taskName,
            "单选": priority
        };

        console.log(`Adding record: ${JSON.stringify(newRecord)}...`);
        const record = await addRecord(appToken, tableId, newRecord);
        console.log(`✅ Record Added! Record ID: ${record.record_id}`);

    } catch (e) {
        console.error(`Error: ${e.message}`);
    }
}

main();
```

### package.json

```json
{
  "name": "feishu-bitable",
  "version": "1.0.0",
  "description": "Feishu Bitable Manipulation",
  "dependencies": {
    "dotenv": "^16.3.1",
    "node-fetch": "^2.7.0"
  }
}
```

