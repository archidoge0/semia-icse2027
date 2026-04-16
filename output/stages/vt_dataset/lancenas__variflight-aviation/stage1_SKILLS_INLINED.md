---
name: variflight-aviation
description: 飞常准航班信息查询 - 实时航班动态、航线搜索、舒适度评估、机场天气、飞机追踪
version: 1.0.0
author: lixiao
license: MIT

metadata:
  openclaw:
    emoji: "✈️"
    category: "travel"
    tags: ["flight", "aviation", "travel", "weather", "transport", "mcp", "variflight"]

    env:
      - X_VARIFLIGHT_KEY
      - VARIFLIGHT_API_KEY

    install:
      npm: "@variflight-ai/variflight-mcp"

    os:
      - darwin
      - linux
      - win32

    permissions:
      - network
      - env-read
      - file-read

    requirements: |
      系统要求：Node.js >= 18.0.0，npm >= 9.0.0

      配置要求：
      1. 注册 https://mcp.variflight.com/
      2. 创建 API Key
      3. 设置环境变量 X_VARIFLIGHT_KEY

      技术说明：使用 stdio 模式与 MCP 服务器通信
---

## 功能概述

本 Skill 通过飞常准 MCP 服务器提供全球航班信息查询服务，采用**按需启动**架构：

1. 每次调用命令时自动启动 MCP 服务器
2. 执行查询操作
3. 完成后自动关闭 MCP 服务器，释放资源

## 配置说明

### 方法 1：环境变量（推荐）

**注意**：Variflight 官方使用 `X_VARIFLIGHT_KEY`

```bash
export X_VARIFLIGHT_KEY="your_api_key_here"
```

或使用兼容变量名：
```bash
export VARIFLIGHT_API_KEY="your_api_key_here"
```

### 方法 2：本地配置文件

创建 `config.local.json`（已加入 .gitignore）：

```json
{
  "apiKey": "your_api_key_here"
}
```

⚠️ 注意：请勿将包含真实 API Key 的 config.local.json 提交到 Git！

## 可用命令

### 1. search - 航线搜索

```bash
@variflight-aviation search <dep> <arr> <date>
```

按出发地、目的地、日期搜索航班。

**参数：**
- `dep`: 出发机场 IATA 代码（如 PEK）
- `arr`: 到达机场 IATA 代码（如 SHA）
- `date`: 日期，格式 YYYY-MM-DD

**示例：**
```bash
@variflight-aviation search PEK SHA 2026-02-20
```

### 2. info - 航班号查询

```bash
@variflight-aviation info <fnum> <date>
```

按航班号查询详细信息。

**参数：**
- `fnum`: 航班号（如 MU2157）
- `date`: 日期，格式 YYYY-MM-DD

**示例：**
```bash
@variflight-aviation info HU7601 2026-02-20
```

### 3. comfort - 舒适度指数

```bash
@variflight-aviation comfort <fnum> <date>
```

获取航班舒适度评估，包括准点率、机型评分等。

**示例：**
```bash
@variflight-aviation comfort CA1501 2026-02-20
```

### 4. weather - 机场天气

```bash
@variflight-aviation weather <airport>
```

查询机场未来3天天气预报。

**参数：**
- `airport`: 机场 IATA 代码（如 PEK）

**示例：**
```bash
@variflight-aviation weather PEK
```

### 5. transfer - 中转方案

```bash
@variflight-aviation transfer <depcity> <arrcity> <date>
```

查询最优中转方案。

**参数：**
- `depcity`: 出发城市代码（如 BJS）
- `arrcity`: 到达城市代码（如 SHA）
- `date`: 日期，格式 YYYY-MM-DD

**示例：**
```bash
@variflight-aviation transfer BJS SHA 2026-02-20
```

### 6. track - 飞机追踪

```bash
@variflight-aviation track <anum>
```

实时追踪飞机位置。

**参数：**
- `anum`: 飞机注册号（如 B-308M）

**示例：**
```bash
@variflight-aviation track B-308M
```

## 数据格式说明

### 机场代码（IATA）
- PEK: 北京首都
- PKX: 北京大兴
- SHA: 上海虹桥
- PVG: 上海浦东
- CAN: 广州白云
- SZX: 深圳宝安
- CTU: 成都天府
- HGH: 杭州萧山
- XIY: 西安咸阳
- CKG: 重庆江北

### 城市代码
- BJS: 北京（含 PEK/PKX）
- SHA: 上海（含 SHA/PVG）
- CAN: 广州
- SZX: 深圳

### 日期格式
- 标准格式：YYYY-MM-DD
- 示例：2026-02-20

## 返回数据示例

### 航班搜索返回
```json
{
  "code": 200,
  "message": "Success",
  "data": [
    {
      "FlightNo": "HU7601",
      "FlightCompany": "海南航空股份有限公司",
      "FlightDepcode": "PEK",
      "FlightArrcode": "SHA",
      "FlightDeptimePlanDate": "2026-02-20 07:25:00",
      "FlightArrtimePlanDate": "2026-02-20 09:35:00",
      "FlightState": "计划",
      "OntimeRate": "93.33%",
      "ftype": "78A",
      "FlightHTerminal": "T2",
      "FlightTerminal": "T2",
      "CheckinTable": "F,G",
      "distance": "1178"
    }
  ]
}
```

## 隐私与安全声明

1. **API Key 本地存储**：仅存储在用户本地环境变量或配置文件中
2. **不上传云端**：敏感信息不会上传到 ClawHub 或任何远程服务器
3. **日志脱敏**：日志中 API Key 等敏感信息已脱敏处理
4. **Git 保护**：`config.local.json` 已加入 `.gitignore`，防止意外提交

## 故障排除

### 错误：API Key not configured / 401 Unauthorized
**原因**：未配置 API Key 或 Key 无效  
**解决**：
- 确认已设置 `X_VARIFLIGHT_KEY` 环境变量
- 确认 API Key 已激活（验证邮箱）
- 确认 Key 未过期

### 错误：MCP server start timeout
**原因**：MCP 服务器启动超时  
**解决**：
- 检查网络连接
- 确认 API Key 有效
- 检查 Node.js 版本 >= 18.0.0

### 错误：No flights found / 未找到航班
**原因**：未找到航班数据  
**解决**：
- 确认日期格式正确（YYYY-MM-DD）
- 确认机场/城市代码正确
- 确认该航线在指定日期有航班

### 错误：Command not found
**原因**：命令拼写错误  
**解决**：使用上述列出的标准命令名称

## 相关链接

- [飞常准 MCP 官方文档](https://mcp.variflight.com/)
- [Model Context Protocol 规范](https://modelcontextprotocol.io/)
- [OpenClaw 文档](https://docs.openclaw.ai/)
- [GitHub 仓库](https://github.com/your-username/variflight-aviation-skill)

## 许可证

MIT License © 2026 lixiao

## [Additional Markdown]

### README.md

# ✈️ Variflight Aviation Skill

[![OpenClaw](https://img.shields.io/badge/OpenClaw-Compatible-blue)](https://openclaw.ai)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

飞常准(Variflight)航班信息查询 Skill for OpenClaw。支持实时航班动态、航线搜索、舒适度评估、机场天气等功能。

## 🌟 特性

- 🔍 **航线搜索** - 按出发地/目的地搜索航班
- 🛫 **航班号查询** - 精确查询指定航班信息
- 🔄 **中转方案** - 获取最优转机路线
- 😊 **舒适度指数** - 航班准点率、机型舒适度评估
- 📍 **实时位置** - 飞机实时位置追踪
- 🌤️ **机场天气** - 3天机场天气预报
- 💰 **票价查询** - 可购买航班及最低价格
- 🔒 **安全设计** - API Key 本地管理，不上传云端

## 🔧 配置

### 方式一：环境变量（推荐）

**重要提示**：Variflight MCP 服务器使用特殊的环境变量名 `X_VARIFLIGHT_KEY`

```bash
# 添加到 ~/.zshrc 或 ~/.bash_profile
export X_VARIFLIGHT_KEY="your_api_key_here"
```

### 方式二：本地配置文件
创建 config.local.json（已加入 .gitignore，不会提交）：
``` json
{
  "apiKey": "your_api_key_here"
}
```
## 📦 安装

### 通过 OpenClaw 安装

```bash
clawhub install variflight-aviation


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lancenas",
  "slug": "variflight-aviation",
  "displayName": "Variflight Aviation",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770994168424,
    "commit": "https://github.com/openclaw/skills/commit/225eaadd0288de7ff8c0d11ed712d49838b5ac5c"
  },
  "history": []
}
```

### config.json

```json
{
    "apiEndpoint": "https://mcp.variflight.com",
    "timeout": 30000,
    "retryAttempts": 3,
    "retryDelay": 1000,
    "logLevel": "info",
    "cacheEnabled": false,
    "cacheTTL": 300
}
```

### debug-search.js

```javascript
const { VariflightClient } = require('./src/lib/variflight-client');

async function debug() {
    const client = new VariflightClient();

    try {
        console.log('🔍 调试模式 - 查看原始返回数据\n');

        const result = await client.searchFlightsByDepArr('PEK', 'SHA', '2026-02-20');

        console.log('=== 原始数据类型 ===');
        console.log(typeof result);
        console.log('');

        console.log('=== 原始数据内容 ===');
        console.log(JSON.stringify(result, null, 2));
        console.log('');

        // 如果是字符串，直接打印
        if (typeof result === 'string') {
            console.log('=== 字符串内容 ===');
            console.log(result);
        }

        // 如果是数组，分析每个元素
        if (Array.isArray(result)) {
            console.log(`=== 数组长度: ${result.length} ===`);
            if (result.length > 0) {
                console.log('=== 第一个元素 ===');
                console.log(JSON.stringify(result[0], null, 2));
            }
        }

        // 如果是对象，列出所有键
        if (typeof result === 'object' && result !== null && !Array.isArray(result)) {
            console.log('=== 对象键列表 ===');
            console.log(Object.keys(result));
        }

    } catch (error) {
        console.error('❌ 错误:', error.message);
    } finally {
        await client.disconnect();
    }
}

debug();
```

### package.json

```json
{
    "name": "variflight-aviation-skill",
    "version": "1.0.0",
    "description": "飞常准航班信息查询 OpenClaw Skill - 实时航班动态、航线搜索、舒适度评估",
    "main": "src/index.js",
    "bin": {
        "variflight": "./bin/variflight"
    },
    "scripts": {
        "test": "node test.js",
        "lint": "eslint src/",
        "start": "node src/cli.js"
    },
    "keywords": [
        "openclaw",
        "skill",
        "variflight",
        "flight",
        "aviation",
        "mcp",
        "travel",
        "transport"
    ],
    "author": "lixiao",
    "license": "MIT",
    "repository": {
        "type": "git",
        "url": "https://github.com/your-username/variflight-aviation-skill.git"
    },
    "bugs": {
        "url": "https://github.com/your-username/variflight-aviation-skill/issues"
    },
    "homepage": "https://github.com/your-username/variflight-aviation-skill#readme",
    "dependencies": {
        "@modelcontextprotocol/sdk": "^1.0.4",
        "@variflight-ai/variflight-mcp": "^0.0.2"
    },
    "devDependencies": {
        "eslint": "^8.57.0"
    },
    "engines": {
        "node": ">=18.0.0",
        "npm": ">=9.0.0"
    },
    "openclaw": {
        "skill": true,
        "entry": "SKILL.md",
        "commands": {
            "search": "src/commands/search.js",
            "info": "src/commands/info.js",
            "comfort": "src/commands/comfort.js",
            "weather": "src/commands/weather.js",
            "transfer": "src/commands/transfer.js",
            "track": "src/commands/track.js"
        }
    }
}
```

### src/cli.js

```javascript
#!/usr/bin/env node

/**
 * Variflight CLI Entry
 * Usage: variflight <command> [args...]
 */

const commands = {
    search: require('./commands/search'),
    info: require('./commands/info'),
    comfort: require('./commands/comfort'),
    weather: require('./commands/weather'),
    transfer: require('./commands/transfer'),
    track: require('./commands/track')
};

function showHelp() {
    console.log(`
✈️  Variflight Aviation Skill v1.0.0

Usage: variflight <command> [arguments]

Commands:
  search  <dep> <arr> <date>    搜索航班
  info    <fnum> <date>         查询航班详情
  comfort <fnum> <date>         舒适度指数
  weather <airport>             机场天气
  transfer <depcity> <arrcity> <date>  中转方案
  track   <anum>                飞机追踪

Examples:
  variflight search PEK SHA 2026-02-20
  variflight info MU2157 2026-02-20
  variflight comfort CA1501 2026-02-20
  variflight weather PEK
  variflight transfer BJS SHA 2026-02-20
  variflight track B-308M

Environment:
  VARIFLIGHT_API_KEY    Required. 飞常准 API Key
`);
}

async function main() {
    const [command, ...args] = process.argv.slice(2);

    if (!command || command === '--help' || command === '-h') {
        showHelp();
        process.exit(0);
    }

    if (!commands[command]) {
        console.error(`❌ Unknown command: ${command}`);
        showHelp();
        process.exit(1);
    }

    try {
        await commands[command](...args);
    } catch (error) {
        console.error(`❌ Error: ${error.message}`);
        if (process.env.DEBUG) {
            console.error(error.stack);
        }
        process.exit(1);
    }
}

main();
```

### src/commands/comfort.js

```javascript
const { VariflightClient } = require('../lib/variflight-client');

module.exports = async function comfort(fnum, date) {
    if (!fnum || !date) {
        console.error('Usage: comfort <fnum> <date>');
        console.error('Example: comfort CA1501 2026-02-20');
        process.exit(1);
    }

    const dateRegex = /^\d{4}-\d{2}-\d{2}$/;
    if (!dateRegex.test(date)) {
        console.error('Error: Date must be in YYYY-MM-DD format');
        process.exit(1);
    }

    const client = new VariflightClient();

    try {
        console.log(`😊 评估航班 ${fnum.toUpperCase()} 在 ${date} 的舒适度...\n`);

        const result = await client.getFlightHappinessIndex(fnum.toUpperCase(), date);

        // 解析标准响应格式
        if (!result || result.code !== 200) {
            console.log('❌ 查询失败:', result?.message || '未知错误');
            return;
        }

        const data = result.data || {};

        console.log(`航班: ${fnum.toUpperCase()}`);
        console.log(`日期: ${date}`);
        console.log('');

        // 舒适度数据可能在 data 对象中
        const comfort = Array.isArray(data) ? data[0] : data;

        if (!comfort || Object.keys(comfort).length === 0) {
            console.log('⚠️  暂无舒适度数据');
            return;
        }

        console.log('舒适度评估:');
        console.log(`  综合评分: ${comfort.score || comfort.happinessScore || 'N/A'}/100`);
        console.log(`  准点率: ${comfort.OntimeRate || comfort.ontimeRate || comfort.punctuality || 'N/A'}`);
        console.log(`  机型舒适度: ${comfort.aircraftComfort || comfort.aircraftScore || 'N/A'}`);
        console.log(`  服务评分: ${comfort.serviceScore || 'N/A'}`);
        console.log('');

        if (comfort.suggestion) {
            console.log(`💡 建议: ${comfort.suggestion}`);
        }

        // 显示其他可用信息
        if (comfort.aircraftType || comfort.ftype) {
            console.log(`✈️  机型: ${comfort.aircraftType || comfort.ftype}`);
        }
        if (comfort.distance) {
            console.log(`📏 距离: ${comfort.distance}公里`);
        }

    } catch (error) {
        console.error(`❌ 查询失败: ${error.message}`);
        process.exit(1);
    } finally {
        await client.disconnect();
    }
};
```

### src/commands/info.js

```javascript
const { VariflightClient } = require('../lib/variflight-client');

module.exports = async function info(fnum, date) {
    if (!fnum || !date) {
        console.error('Usage: info <fnum> <date>');
        console.error('Example: info MU2157 2026-02-20');
        process.exit(1);
    }

    const dateRegex = /^\d{4}-\d{2}-\d{2}$/;
    if (!dateRegex.test(date)) {
        console.error('Error: Date must be in YYYY-MM-DD format');
        process.exit(1);
    }

    const client = new VariflightClient();

    try {
        console.log(`🛫 查询航班 ${fnum.toUpperCase()} 在 ${date} 的信息...\n`);

        const result = await client.searchFlightsByNumber(fnum.toUpperCase(), date);

        // 解析标准响应格式
        if (!result || result.code !== 200) {
            console.log('❌ 查询失败:', result?.message || '未知错误');
            return;
        }

        const flights = result.data || [];

        if (flights.length === 0) {
            console.log('❌ 未找到航班信息');
            return;
        }

        // 显示第一个航班的详细信息
        const flight = flights[0];

        console.log(`航班号: ${flight.FlightNo || '未知'}`);
        console.log(`航空公司: ${flight.FlightCompany || '未知'}`);
        console.log('');

        console.log('出发信息:');
        console.log(`  机场: ${flight.FlightDepAirport || flight.FlightDepcode || '未知'} (${flight.FlightDepcode || ''})`);
        console.log(`  航站楼: ${flight.FlightHTerminal || '待定'}`);
        console.log(`  计划时间: ${flight.FlightDeptimePlanDate || '待定'}`);
        console.log(`  预计起飞: ${flight.VeryZhunReadyDeptimeDate || flight.FlightDeptimeReadyDate || '待定'}`);
        console.log(`  实际起飞: ${flight.FlightDeptimeDate || '待定'}`);
        console.log(`  值机柜台: ${flight.CheckinTable || '待定'}`);
        console.log(`  登机口: ${flight.BoardGate || '待定'}`);
        console.log('');

        console.log('到达信息:');
        console.log(`  机场: ${flight.FlightArrAirport || flight.FlightArrcode || '未知'} (${flight.FlightArrcode || ''})`);
        console.log(`  航站楼: ${flight.FlightTerminal || '待定'}`);
        console.log(`  计划时间: ${flight.FlightArrtimePlanDate || '待定'}`);
        console.log(`  预计到达: ${flight.VeryZhunReadyArrtimeDate || flight.FlightArrtimeReadyDate || '待定'}`);
        console.log(`  实际到达: ${flight.FlightArrtimeDate || '待定'}`);
        console.log(`  行李转盘: ${flight.BaggageID || '待定'}`);
        console.log('');

        console.log(`机型: ${flight.ftype || flight.generic || '未知'}`);
        console.log(`餐食: ${flight.Food || '无'}`);
        console.log(`状态: ${flight.FlightState || '计划中'}`);

        if (flight.OntimeRate) {
            console.log(`准点率: ${flight.OntimeRate}`);
        }
        if (flight.distance) {
            console.log(`飞行距离: ${flight.distance}公里`);
        }

    } catch (error) {
        console.error(`❌ 查询失败: ${error.message}`);
        process.exit(1);
    } finally {
        await client.disconnect();
    }
};
```

### src/commands/search.js

```javascript
const { VariflightClient } = require('../lib/variflight-client');

module.exports = async function search(dep, arr, date) {
    if (!dep || !arr || !date) {
        console.error('Usage: search <dep> <arr> <date>');
        console.error('Example: search PEK SHA 2026-02-20');
        process.exit(1);
    }

    const dateRegex = /^\d{4}-\d{2}-\d{2}$/;
    if (!dateRegex.test(date)) {
        console.error('Error: Date must be in YYYY-MM-DD format');
        process.exit(1);
    }

    if (dep.length !== 3 || arr.length !== 3) {
        console.error('Error: Airport codes must be 3 letters (IATA code)');
        process.exit(1);
    }

    const client = new VariflightClient();

    try {
        console.log(`🔍 搜索 ${dep.toUpperCase()} → ${arr.toUpperCase()} 在 ${date} 的航班...\n`);

        const result = await client.searchFlightsByDepArr(
            dep.toUpperCase(),
            arr.toUpperCase(),
            date
        );

        // 解析标准响应格式 {code, message, data}
        if (!result || result.code !== 200) {
            console.log('❌ 查询失败:', result?.message || '未知错误');
            return;
        }

        const flights = result.data || [];

        if (flights.length === 0) {
            console.log('❌ 未找到航班');
            return;
        }

        console.log(`✈️ 找到 ${flights.length} 个航班：\n`);

        flights.forEach((flight, index) => {
            // 使用实际的字段名（首字母大写）
            const flightNo = flight.FlightNo || '未知航班';
            const airline = flight.FlightCompany || '未知航司';

            // 提取时间（从日期时间字符串中提取时间部分）
            const depDateTime = flight.FlightDeptimePlanDate || '';
            const arrDateTime = flight.FlightArrtimePlanDate || '';
            const depTime = depDateTime.split(' ')[1]?.substring(0, 5) || '待定';
            const arrTime = arrDateTime.split(' ')[1]?.substring(0, 5) || '待定';

            const depAirport = flight.FlightDepcode || dep;
            const arrAirport = flight.FlightArrcode || arr;
            const depTerminal = flight.FlightHTerminal || '';
            const arrTerminal = flight.FlightTerminal || '';

            const aircraft = flight.ftype || flight.generic || '未知机型';
            const status = flight.FlightState || '计划中';

            // 准点率
            const ontimeRate = flight.OntimeRate || '';

            console.log(`${index + 1}. ${flightNo} | ${airline}`);
            console.log(`   🛫 ${depTime} ${depAirport}${depTerminal ? ' T' + depTerminal : ''}`);
            console.log(`   🛬 ${arrTime} ${arrAirport}${arrTerminal ? ' T' + arrTerminal : ''}`);
            console.log(`   ✈️  ${aircraft} | 状态: ${status}${ontimeRate ? ' | 准点率: ' + ontimeRate : ''}`);

            // 额外信息
            if (flight.CheckinTable) {
                console.log(`   🎫 值机柜台: ${flight.CheckinTable}`);
            }
            if (flight.distance) {
                console.log(`   📏 距离: ${flight.distance}公里`);
            }

            console.log('');
        });

    } catch (error) {
        console.error(`❌ 查询失败: ${error.message}`);
        process.exit(1);
    } finally {
        await client.disconnect();
    }
};
```

### src/commands/track.js

```javascript
const { VariflightClient } = require('../lib/variflight-client');

module.exports = async function track(anum) {
    if (!anum) {
        console.error('Usage: track <anum>');
        console.error('Example: track B-308M');
        process.exit(1);
    }

    const client = new VariflightClient();

    try {
        console.log('📍 追踪飞机 ' + anum.toUpperCase() + ' 的实时位置...\n');

        const result = await client.trackAircraft(anum.toUpperCase());

        // 解析标准响应格式
        if (!result || result.code !== 200) {
            console.log('❌ 查询失败:', result?.message || '未知错误');
            return;
        }

        const data = result.data || {};
        const position = Array.isArray(data) ? data[0] : data;

        if (!position || Object.keys(position).length === 0) {
            console.log('❌ 未找到飞机位置信息');
            return;
        }

        console.log('飞机注册号: ' + anum.toUpperCase());
        console.log('航班号: ' + (position.FlightNo || position.flightNo || '未知'));
        console.log('');
        console.log('实时位置:');
        console.log('  经度: ' + (position.lng || position.longitude || '未知'));
        console.log('  纬度: ' + (position.lat || position.latitude || '未知'));
        console.log('  高度: ' + (position.altitude || position.alt || '未知') + '米');
        console.log('  速度: ' + (position.speed || '未知') + 'km/h');
        console.log('  航向: ' + (position.heading || position.direction || '未知') + '°');
        console.log('');
        console.log('更新时间: ' + (position.updateTime || position.time || '未知'));

        if (position.status) {
            console.log('状态: ' + position.status);
        }

    } catch (error) {
        console.error('❌ 查询失败: ' + error.message);
        process.exit(1);
    } finally {
        await client.disconnect();
    }
};
```

### src/commands/transfer.js

```javascript
const { VariflightClient } = require('../lib/variflight-client');

module.exports = async function transfer(depcity, arrcity, date) {
    if (!depcity || !arrcity || !date) {
        console.error('Usage: transfer <depcity> <arrcity> <date>');
        console.error('Example: transfer BJS SHA 2026-02-20');
        process.exit(1);
    }

    const dateRegex = /^\d{4}-\d{2}-\d{2}$/;
    if (!dateRegex.test(date)) {
        console.error('Error: Date must be in YYYY-MM-DD format');
        process.exit(1);
    }

    const client = new VariflightClient();

    try {
        console.log(`🔄 查询 ${depcity.toUpperCase()} → ${arrcity.toUpperCase()} 在 ${date} 的中转方案...\n`);

        const result = await client.getTransferInfo(
            depcity.toUpperCase(),
            arrcity.toUpperCase(),
            date
        );

        // 解析标准响应格式
        if (!result || result.code !== 200) {
            console.log('❌ 查询失败:', result?.message || '未知错误');
            return;
        }

        const transfers = result.data || [];

        if (transfers.length === 0) {
            console.log('❌ 未找到中转方案');
            return;
        }

        console.log(`找到 ${transfers.length} 个中转方案：\n`);

        transfers.forEach((transfer, index) => {
            const transferCity = transfer.transferCity || transfer.city || '未知中转地';
            const firstFlight = transfer.firstFlight || transfer.flight1 || '未知';
            const secondFlight = transfer.secondFlight || transfer.flight2 || '未知';
            const totalDuration = transfer.totalDuration || transfer.duration || '未知';
            const layover = transfer.layoverDuration || transfer.layover || '未知';
            const price = transfer.price || transfer.minPrice || '未知';

            console.log(`${index + 1}. ${transferCity} 中转`);
            console.log(`   第一程: ${firstFlight}`);
            console.log(`   第二程: ${secondFlight}`);
            console.log(`   总时长: ${totalDuration}分钟`);
            console.log(`   中转时间: ${layover}分钟`);
            console.log(`   价格: ¥${price}`);
            console.log('');
        });

    } catch (error) {
        console.error(`❌ 查询失败: ${error.message}`);
        process.exit(1);
    } finally {
        await client.disconnect();
    }
};
```

### src/commands/weather.js

```javascript
const { VariflightClient } = require('../lib/variflight-client');

module.exports = async function weather(airport) {
    if (!airport) {
        console.error('Usage: weather <airport>');
        console.error('Example: weather PEK');
        process.exit(1);
    }

    if (airport.length !== 3) {
        console.error('Error: Airport code must be 3 letters (IATA code)');
        process.exit(1);
    }

    const client = new VariflightClient();

    try {
        console.log(`🌤️  查询机场 ${airport.toUpperCase()} 的天气...\n`);

        const result = await client.getAirportWeather(airport.toUpperCase());

        // 解析标准响应格式
        if (!result || result.code !== 200) {
            console.log('❌ 查询失败:', result?.message || '未知错误');
            return;
        }

        const data = result.data || {};

        console.log(`机场: ${airport.toUpperCase()}`);
        console.log('');

        // 天气数据可能是对象或数组
        const weather = Array.isArray(data) ? data[0] : data;

        if (!weather || Object.keys(weather).length === 0) {
            console.log('⚠️  暂无天气数据');
            return;
        }

        // 显示当前天气
        if (weather.current || weather.today) {
            const current = weather.current || weather.today;
            console.log('当前天气:');
            console.log(`  温度: ${current.temp || current.temperature || '未知'}°C`);
            console.log(`  天气: ${current.condition || current.weather || '未知'}`);
            console.log(`  风速: ${current.windSpeed || current.wind || '未知'}`);
            console.log(`  能见度: ${current.visibility || '未知'}km`);
            console.log('');
        }

        // 显示预报
        const forecast = weather.forecast || weather.future || weather.days;
        if (forecast && Array.isArray(forecast)) {
            console.log('未来预报:');
            forecast.slice(0, 3).forEach((day, i) => {
                const date = day.date || day.day || `第${i + 1}天`;
                const condition = day.condition || day.weather || '未知';
                const temp = day.temp || day.temperature ||
                    (day.tempMin && day.tempMax ? `${day.tempMin}°C-${day.tempMax}°C` : '未知');
                console.log(`  ${date}: ${condition}, ${temp}`);
            });
        }

    } catch (error) {
        console.error(`❌ 查询失败: ${error.message}`);
        process.exit(1);
    } finally {
        await client.disconnect();
    }
};
```

### src/index.js

```javascript
/**
 * Variflight Aviation Skill - Main Entry
 * OpenClaw Skill for flight information query
 */

const { VariflightClient } = require('./lib/variflight-client');
const { loadConfig } = require('./lib/config-loader');

// 导出核心类供外部使用
module.exports = {
    VariflightClient,
    loadConfig,

    // 便捷方法：创建客户端实例
    createClient: (apiKey) => new VariflightClient(apiKey),

    // Skill 元数据
    metadata: {
        name: 'variflight-aviation',
        version: '1.0.0',
        description: '飞常准航班信息查询'
    }
};
```

### src/lib/config-loader.js

```javascript
const fs = require('fs');
const path = require('path');

/**
 * 加载配置
 * 优先级：环境变量 > config.local.json > config.json
 */
function loadConfig() {
    const configDir = path.join(__dirname, '../..');

    // 加载默认配置
    const defaultConfigPath = path.join(configDir, 'config.json');
    let config = {};

    if (fs.existsSync(defaultConfigPath)) {
        config = JSON.parse(fs.readFileSync(defaultConfigPath, 'utf8'));
    }

    // 加载本地配置（覆盖默认配置）
    const localConfigPath = path.join(configDir, 'config.local.json');
    if (fs.existsSync(localConfigPath)) {
        const localConfig = JSON.parse(fs.readFileSync(localConfigPath, 'utf8'));
        config = { ...config, ...localConfig };
    }

    // 环境变量优先级最高
    // 支持两种变量名：X_VARIFLIGHT_KEY (官方) 或 VARIFLIGHT_API_KEY (兼容)
    if (process.env.X_VARIFLIGHT_KEY) {
        config.apiKey = process.env.X_VARIFLIGHT_KEY;
    } else if (process.env.VARIFLIGHT_API_KEY) {
        config.apiKey = process.env.VARIFLIGHT_API_KEY;
    }

    // 其他环境变量覆盖
    if (process.env.VARIFLIGHT_TIMEOUT) {
        config.timeout = parseInt(process.env.VARIFLIGHT_TIMEOUT, 10);
    }

    if (process.env.VARIFLIGHT_LOG_LEVEL) {
        config.logLevel = process.env.VARIFLIGHT_LOG_LEVEL;
    }

    return config;
}

/**
 * 验证配置
 */
function validateConfig(config) {
    if (!config.apiKey) {
        throw new Error(
            'API Key not configured.\n' +
            'Please set environment variable:\n' +
            '  export X_VARIFLIGHT_KEY="your_api_key"\n' +
            'Or:\n' +
            '  export VARIFLIGHT_API_KEY="your_api_key"\n' +
            'Or create config.local.json: {"apiKey": "your_api_key"}'
        );
    }

    return true;
}

module.exports = {
    loadConfig,
    validateConfig
};
```

### src/lib/mcp-server-manager.js

```javascript
const { spawn } = require('child_process');
const { EventEmitter } = require('events');

/**
 * MCP 服务器管理器
 * 负责启动 MCP 服务器并提供直接的 stdio 访问
 */
class MCPServerManager extends EventEmitter {
  constructor(options = {}) {
    super();
    this.env = { ...process.env, ...options.env };
    this.timeout = options.timeout || 30000;
    this.process = null;
    this.isReady = false;
    this.startTime = null;
    this.buffer = '';
  }

  /**
   * 启动 MCP 服务器
   */
  async start() {
    if (this.process) {
      return Promise.resolve();
    }

    return new Promise((resolve, reject) => {
      const timeout = setTimeout(() => {
        this.kill();
        reject(new Error(`MCP server start timeout (${this.timeout}ms)`));
      }, this.timeout);

      // 使用绝对路径启动 npx
      const npxPath = this.env.NPX_PATH || '/Users/lixiao/.nvm/versions/node/v22.14.0/bin/npx';
      
      this.startTime = Date.now();
      
      // 启动 MCP 服务器进程
      this.process = spawn(npxPath, ['-y', '@variflight-ai/variflight-mcp'], {
        env: this.env,
        stdio: ['pipe', 'pipe', 'pipe']
      });

      let stderrBuffer = '';

      // 处理标准错误
      this.process.stderr.on('data', (data) => {
        const str = data.toString();
        stderrBuffer += str;
        this.emit('stderr', str);
      });

      // 处理标准输出（JSON-RPC 响应）
      this.process.stdout.on('data', (data) => {
        this.buffer += data.toString();
        
        // 检查是否收到初始化响应
        if (!this.isReady) {
          try {
            // 尝试解析 JSON-RPC 响应
            const lines = this.buffer.split('\n').filter(line => line.trim());
            for (const line of lines) {
              const msg = JSON.parse(line);
              if (msg.id === 0 && msg.result) {
                // 收到 initialize 响应，服务器就绪
                this.isReady = true;
                clearTimeout(timeout);
                this.emit('ready', Date.now() - this.startTime);
                resolve();
                break;
              }
            }
          } catch (e) {
            // JSON 解析失败，继续等待
          }
        }
      });

      this.process.on('error', (err) => {
        clearTimeout(timeout);
        reject(new Error(`Failed to start MCP server: ${err.message}`));
      });

      this.process.on('exit', (code, signal) => {
        this.isReady = false;
        const duration = this.startTime ? Date.now() - this.startTime : 0;
        this.process = null;
        this.emit('exit', { code, signal, duration });
        
        if (code !== 0 && code !== null) {
          this.emit('error', new Error(`MCP server exited with code ${code}`));
        }
      });

      // 发送初始化请求
      setTimeout(() => {
        this.sendInitialize();
      }, 500);
    });
  }

  /**
   * 发送 JSON-RPC initialize 请求
   */
  sendInitialize() {
    if (!this.process) return;
    
    const initMessage = {
      jsonrpc: '2.0',
      id: 0,
      method: 'initialize',
      params: {
        protocolVersion: '2024-11-05',
        capabilities: {},
        clientInfo: {
          name: 'variflight-openclaw-skill',
          version: '1.0.0'
        }
      }
    };
    
    this.process.stdin.write(JSON.stringify(initMessage) + '\n');
  }

  /**
   * 发送 JSON-RPC 消息
   */
  send(message) {
    if (!this.process) {
      throw new Error('MCP server not started');
    }
    const json = JSON.stringify(message);
    this.process.stdin.write(json + '\n');
  }

  /**
   * 获取原始 stdio 流（用于 SDK 集成）
   */
  getStreams() {
    if (!this.process) {
      throw new Error('MCP server not started');
    }
    return {
      stdin: this.process.stdin,
      stdout: this.process.stdout,
      stderr: this.process.stderr
    };
  }

  /**
   * 停止 MCP 服务器
   */
  async stop() {
    if (!this.process) {
      return;
    }

    return new Promise((resolve) => {
      const timeout = setTimeout(() => {
        this.kill();
        resolve();
      }, 5000);

      this.process.on('exit', () => {
        clearTimeout(timeout);
        resolve();
      });

      // 发送退出通知
      try {
        const exitMessage = {
          jsonrpc: '2.0',
          method: 'notifications/exit'
        };
        this.process.stdin.write(JSON.stringify(exitMessage) + '\n');
        this.process.stdin.end();
      } catch (e) {
        this.kill();
        resolve();
      }
    });
  }

  /**
   * 强制杀死进程
   */
  kill() {
    if (this.process) {
      try {
        this.process.kill('SIGKILL');
      } catch (e) {
        // 忽略错误
      }
      this.process = null;
      this.isReady = false;
    }
  }

  /**
   * 获取状态
   */
  getStatus() {
    return {
      isRunning: !!this.process,
      isReady: this.isReady,
      pid: this.process ? this.process.pid : null,
      uptime: this.startTime ? Date.now() - this.startTime : 0
    };
  }
}

module.exports = { MCPServerManager };
```

### src/lib/variflight-client.js

```javascript
const { Client } = require('@modelcontextprotocol/sdk/client/index.js');
const { StdioClientTransport } = require('@modelcontextprotocol/sdk/client/stdio.js');
const { loadConfig, validateConfig } = require('./config-loader');

class VariflightClient {
  constructor(apiKey) {
    const config = loadConfig();
    validateConfig(config);

    this.apiKey = apiKey || config.apiKey;
    this.timeout = config.timeout || 30000;
    this.client = null;
    this.transport = null;
    this.isConnected = false;
  }

  /**
   * 建立连接
   */
  async connect() {
    if (this.isConnected) return;

    // 创建传输层 - 使用正确的环境变量名 X_VARIFLIGHT_KEY
    this.transport = new StdioClientTransport({
      command: '/Users/lixiao/.nvm/versions/node/v22.14.0/bin/npx',
      args: ['-y', '@variflight-ai/variflight-mcp'],
      env: {
        X_VARIFLIGHT_KEY: this.apiKey,
        PATH: '/Users/lixiao/.nvm/versions/node/v22.14.0/bin:/usr/local/bin:/usr/bin:/bin'
      }
    });

    this.client = new Client({
      name: 'variflight-openclaw-skill',
      version: '1.0.0'
    });

    await this.client.connect(this.transport);
    this.isConnected = true;
  }

  /**
   * 断开连接
   */
  async disconnect() {
    if (this.client) {
      try {
        await this.client.close();
      } catch (e) { }
      this.client = null;
    }
    if (this.transport) {
      try {
        await this.transport.close();
      } catch (e) { }
      this.transport = null;
    }
    this.isConnected = false;
  }

  /**
   * 解析工具调用结果
   * 处理 Variflight 的各种返回格式
   */
  parseResult(result) {
    if (!result) return null;

    // 如果已经是对象/数组，直接返回
    if (typeof result !== 'string') {
      return result;
    }

    // 尝试解析 JSON
    try {
      return JSON.parse(result);
    } catch (e) {
      // 不是 JSON，返回原始字符串
      return result;
    }
  }

  /**
   * 调用工具
   */
  async callTool(name, args) {
    await this.connect();

    try {
      const result = await this.client.callTool({
        name: name,
        arguments: args
      });

      // 解析 content
      if (result && result.content && Array.isArray(result.content)) {
        const textContent = result.content.find(c => c.type === 'text');
        if (textContent && textContent.text) {
          return this.parseResult(textContent.text);
        }
      }

      return result;
    } catch (error) {
      throw error;
    }
  }

  // ===== 业务方法 =====

  async searchFlightsByDepArr(dep, arr, date) {
    return this.callTool('searchFlightsByDepArr', { dep, arr, date });
  }

  async searchFlightsByNumber(fnum, date) {
    return this.callTool('searchFlightsByNumber', { fnum, date });
  }

  async getTransferInfo(depcity, arrcity, date) {
    return this.callTool('getFlightTransferInfo', { depcity, arrcity, depdate: date });
  }

  async getFlightHappinessIndex(fnum, date) {
    return this.callTool('flightHappinessIndex', { fnum, date });
  }

  async trackAircraft(anum) {
    return this.callTool('getRealtimeLocationByAnum', { anum });
  }

  async getAirportWeather(airport) {
    return this.callTool('getFutureWeatherByAirport', { airport });
  }

  async searchItineraries(dep, arr, date) {
    return this.callTool('searchFlightItineraries', {
      depCityCode: dep,
      arrCityCode: arr,
      depDate: date
    });
  }

  /**
   * 列出可用工具（调试用）
   */
  async listTools() {
    await this.connect();
    try {
      const tools = await this.client.listTools();
      return tools;
    } catch (e) {
      console.error('Failed to list tools:', e.message);
      return [];
    }
  }
}

module.exports = { VariflightClient };
```

### test-api.js

```javascript
const { VariflightClient } = require('./src/lib/variflight-client');

async function test() {
    console.log('🧪 测试 Variflight API\n');

    const client = new VariflightClient();

    try {
        // 测试连接
        console.log('1️⃣  测试连接...');
        await client.connect();
        console.log('✅ 连接成功\n');

        // 测试工具列表
        console.log('2️⃣  获取工具列表...');
        const tools = await client.listTools();
        console.log(`✅ 发现 ${tools.tools?.length || 0} 个工具\n`);

        // 测试查询（使用今天的日期）
        const today = new Date().toISOString().split('T')[0];
        console.log(`3️⃣  测试查询 PEK → SHA (${today})...`);

        try {
            const result = await client.searchFlightsByDepArr('PEK', 'SHA', today);
            console.log('✅ 查询成功');
            console.log('结果预览:', JSON.stringify(result).substring(0, 200) + '...\n');
        } catch (e) {
            console.log('⚠️  查询返回错误（可能是日期无航班或 API 限制）');
            console.log('错误:', e.message, '\n');
        }

        // 测试天气查询
        console.log('4️⃣  测试天气查询 (PEK)...');
        try {
            const weather = await client.getAirportWeather('PEK');
            console.log('✅ 天气查询成功');
            console.log('结果预览:', JSON.stringify(weather).substring(0, 200) + '...\n');
        } catch (e) {
            console.log('⚠️  天气查询错误:', e.message, '\n');
        }

        console.log('✅ 所有测试完成');

    } catch (error) {
        console.error('❌ 测试失败:', error.message);
        if (error.message.includes('401')) {
            console.error('\n💡 提示：请检查 API Key 是否正确，以及邮箱是否已激活');
        }
        process.exit(1);
    } finally {
        await client.disconnect();
    }
}

test();
```

### test-mcp.js

```javascript
const { VariflightClient } = require('./src/lib/variflight-client');

async function test() {
    const client = new VariflightClient();

    try {
        console.log('🔌 连接到 MCP 服务器...\n');
        await client.connect();

        // 先列出可用工具
        console.log('📋 可用工具列表：');
        const tools = await client.listTools();
        console.log(JSON.stringify(tools, null, 2));
        console.log('');

        // 测试查询
        console.log('🔍 测试查询 PEK → SHA...');
        const result = await client.searchFlightsByDepArr('PEK', 'SHA', '2026-02-20');
        console.log('✅ 查询成功：');
        console.log(JSON.stringify(result, null, 2));

    } catch (error) {
        console.error('❌ 错误:', error.message);
        if (error.stack) {
            console.error('Stack:', error.stack);
        }
    } finally {
        await client.disconnect();
    }
}

test();
```

