---
name: traffic-data
description: Query traffic data - real-time road conditions, traffic incidents, SCATS intersection data
metadata: {"clawdbot":{"emoji":"🚦","requires":{"bins":["node"],"env":["BAIDU_MAP_KEY","GAODE_MAP_KEY","SCATS_API_KEY"]}}}
---

# Traffic Data Skill

查询交通数据，包括实时路况、交通事件、SCATS路口数据等。

## 环境配置

在 `.env` 文件中添加：

```bash
# 百度地图API（可选）
BAIDU_MAP_KEY=your-baidu-map-api-key

# 高德地图API（可选）
GAODE_MAP_KEY=your-gaode-map-api-key

# SCATS数据API（如果有）
SCATS_API_KEY=your-scats-api-key
```

## 功能

### 1. 实时路况查询
```bash
node skills/traffic-data/road.js <城市> <道路名称>
```

### 2. 交通事件查询
```bash
node skills/traffic-data/incident.js <城市>
```

### 3. SCATS路口数据查询
```bash
node skills/traffic-data/scats.js <路口编号>
```

## 示例

```bash
# 查询广州实时路况
node skills/traffic-data/road.js 广州 广州大道

# 查询广州交通事件
node skills/traffic-data/incident.js 广州

# 查询SCATS路口状态
node skills/traffic-data/scats.js 001
```

## API申请

- 百度地图开放平台：https://lbsyun.baidu.com/
- 高德地图开放平台：https://lbs.amap.com/

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "teweitao",
  "slug": "traffic-data",
  "displayName": "Traffic-Data",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771775712008,
    "commit": "https://github.com/openclaw/skills/commit/f6ef6b4d3b6a19533b73bbfefb1cb48bb4ba4d20"
  },
  "history": []
}
```

### index.js

```javascript
// Traffic Data Skill - Main Entry
// Query real-time traffic data

const axios = require('axios');

// Get API keys from environment
const BAIDU_MAP_KEY = process.env.BAIDU_MAP_KEY || '';
const GAODE_MAP_KEY = process.env.GAODE_MAP_KEY || '';
const SCATS_API_KEY = process.env.SCATS_API_KEY || '';

const command = process.argv[2] || 'help';

async function help() {
  console.log(`
🚦 Traffic Data Skill

Usage: node traffic-data.js <command> [args]

Commands:
  road <city> <road>     - Query real-time road conditions
  incident <city>        - Query traffic incidents
  scats <intersection>   - Query SCATS intersection data
  config                - Show current configuration

Examples:
  node traffic-data.js road 广州 广州大道
  node traffic-data.js incident 广州
  node traffic-data.js scats 001
  `);
}

async function queryRoad(city, road) {
  if (!GAODE_MAP_KEY && !BAIDU_MAP_KEY) {
    console.log('Error: Please configure map API key in .env file');
    console.log('GAODE_MAP_KEY or BAIDU_MAP_KEY required');
    return;
  }
  
  console.log(`Querying ${city} ${road} traffic conditions...`);
  
  if (GAODE_MAP_KEY) {
    try {
      const url = `https://restapi.amap.com/v3/trafficstatus/road`;
      const params = {
        key: GAODE_MAP_KEY,
        city: city,
        name: road
      };
      const response = await axios.get(url, { params });
      console.log('Result:', JSON.stringify(response.data, null, 2));
    } catch (err) {
      console.log('Error:', err.message);
    }
  } else {
    console.log('Using Baidu API...');
  }
}

async function queryIncident(city) {
  console.log(`Querying ${city} traffic incidents...`);
  
  if (GAODE_MAP_KEY) {
    try {
      const url = `https://restapi.amap.com/v3/trafficstatus/status`;
      const params = {
        key: GAODE_MAP_KEY,
        city: city
      };
      const response = await axios.get(url, { params });
      console.log('Result:', JSON.stringify(response.data, null, 2));
    } catch (err) {
      console.log('Error:', err.message);
    }
  }
}

async function queryScats(intersection) {
  console.log(`Querying SCATS intersection ${intersection}...`);
  
  if (!SCATS_API_KEY) {
    console.log('Note: SCATS_API_KEY not configured');
    console.log('Please configure SCATS_API_KEY in .env for SCATS data access');
    return;
  }
  
  // Placeholder for SCATS API call
  console.log('SCATS API not implemented yet');
}

async function showConfig() {
  console.log('Current Configuration:');
  console.log(`BAIDU_MAP_KEY: ${BAIDU_MAP_KEY ? '***configured***' : 'NOT SET'}`);
  console.log(`GAODE_MAP_KEY: ${GAODE_MAP_KEY ? '***configured***' : 'NOT SET'}`);
  console.log(`SCATS_API_KEY: ${SCATS_API_KEY ? '***configured***' : 'NOT SET'}`);
}

// Main
(async () => {
  switch(command) {
    case 'road':
      await queryRoad(process.argv[3], process.argv[4]);
      break;
    case 'incident':
      await queryIncident(process.argv[3]);
      break;
    case 'scats':
      await queryScats(process.argv[3]);
      break;
    case 'config':
      await showConfig();
      break;
    default:
      await help();
  }
})();
```

### package.json

```json
{
  "name": "traffic-data",
  "version": "1.0.0",
  "description": "Query traffic data including real-time road conditions, traffic incidents, and SCATS intersection data",
  "main": "index.js",
  "scripts": {
    "road": "node road.js",
    "incident": "node incident.js",
    "scats": "node scats.js"
  },
  "dependencies": {
    "axios": "^1.6.0"
  }
}
```

