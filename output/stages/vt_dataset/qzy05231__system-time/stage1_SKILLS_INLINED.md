# System Time

获取系统当前时间的 MCP Skill，支持多种格式和时区。

## 描述

这是一个功能强大的时间工具 Skill，可以准确获取系统时间、提供详细的时间信息，以及计算时间差。

## 功能特性

### 🕐 多种时间格式
- ISO 8601 标准格式
- 日期格式 (YYYY-MM-DD)
- 时间格式 (HH:MM:SS)
- 完整中文格式 (2026年02月13日 星期五 08:06:54)
- Unix 时间戳
- 详细格式（包含毫秒）

### 🌍 时区支持
支持全球各地时区转换，如：
- Asia/Shanghai (中国)
- America/New_York (美国东部)
- Europe/London (英国)
- 等等...

### ⏱️ 时间计算
计算两个时间点之间的差值，支持：
- 天、小时、分钟、秒
- 自动转换多种单位
- 支持 ISO 格式和时间戳输入

## 工具列表

### get_current_time
获取当前系统时间

**参数：**
- `format` (可选): 时间格式
  - `iso` - ISO 8601 格式
  - `date` - 仅日期
  - `time` - 仅时间
  - `datetime` - 日期时间
  - `full` - 完整中文
  - `timestamp` - Unix 时间戳
  - `detailed` - 详细中文
- `timezone` (可选): 时区，如 "Asia/Shanghai"

**示例：**
```
获取当前时间（完整中文格式）
获取东京时间
```

### get_time_info
获取详细的时间信息

**返回：**
- 年、月、日
- 星期几
- 时、分、秒、毫秒
- 时间戳
- ISO 格式
- 本地时间和 UTC 时间

**示例：**
```
显示详细时间信息
```

### calculate_time_diff
计算时间差

**参数：**
- `start_time` (必需): 开始时间（ISO 格式或时间戳）
- `end_time` (可选): 结束时间，默认为当前时间

**示例：**
```
计算从 2026-01-01 到现在过了多久
计算两个时间的差值
```

## 使用场景

- 📅 获取当前日期和时间
- ⏰ 设置提醒和定时任务
- 🌏 跨时区时间转换
- ⏱️ 计算时间间隔
- 📊 时间数据分析
- 🔔 时间戳转换

## 技术栈

- Node.js
- TypeScript
- @modelcontextprotocol/sdk

## 作者

Qzy05231

## 许可证

MIT

## [Additional Markdown]

### README.md

# System Time Skill

获取系统当前时间的 MCP (Model Context Protocol) Skill。

## 功能特性

这个 Skill 提供了三个强大的时间工具：

### 1. get_current_time - 获取当前时间
支持多种格式输出当前系统时间：
- `iso`: ISO 8601 标准格式
- `date`: 仅日期 (YYYY-MM-DD)
- `time`: 仅时间 (HH:MM:SS)
- `datetime`: 日期时间 (YYYY-MM-DD HH:MM:SS)
- `full`: 完整中文格式 (2026年02月13日 星期五 07:30:00)
- `timestamp`: Unix 时间戳
- `detailed`: 详细中文格式（包含毫秒）

可选参数：
- `timezone`: 指定时区（如 Asia/Shanghai, America/New_York）

### 2. get_time_info - 获取详细时间信息
返回完整的时间信息，包括：
- 年、月、日
- 星期
- 小时、分钟、秒、毫秒
- 时间戳
- ISO 格式
- 本地时间和 UTC 时间

### 3. calculate_time_diff - 计算时间差
计算两个时间点之间的差值，支持：
- ISO 8601 格式
- Unix 时间戳
- 自动计算到当前时间的差值

## 安装

```bash
npm install
npm run build
```

## 使用

### 启动 MCP Server

```bash
npm start
```

### 配置到 Claude Desktop

在 Claude Desktop 的配置文件中添加：

```json
{
  "mcpServers": {
    "system-time": {
      "command": "node",
      "args": ["D:/SkillTest/system-time/dist/index.js"]
    }
  }
}
```

### 使用示例

在 Claude 中可以这样使用：

```
请获取当前时间（完整中文格式）
请告诉我详细的时间信息
计算从 2026-01-01 到现在过了多久
```

## 开发

项目结构：
```
system-time/
├── src/
│   └── index.ts          # 主要的 MCP server 代码
├── dist/                 # 编译后的 JavaScript 文件
├── package.json          # 项目配置
├── tsconfig.json         # TypeScript 配置
└── README.md            # 本文档
```

修改代码后重新构建：
```bash
npm run build
```

## 技术栈

- Node.js
- TypeScript
- @modelcontextprotocol/sdk

## 许可证

MIT


## [Inlined Source Files]

### .gitignore

```
node_modules/
dist/
*.log
.DS_Store
*.tsbuildinfo
```

### _meta.json

```json
{
  "owner": "qzy05231",
  "slug": "system-time",
  "displayName": "system-time",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770950179020,
    "commit": "https://github.com/openclaw/skills/commit/4582ac75a6e4b2e550354652ee7585e7086d8de5"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "@mcp/system-time",
  "version": "0.1.0",
  "description": "获取系统当前时间的 MCP Skill",
  "type": "module",
  "main": "dist/index.js",
  "bin": {
    "system-time": "./dist/index.js"
  },
  "scripts": {
    "build": "tsc",
    "prepare": "npm run build",
    "start": "node dist/index.js"
  },
  "keywords": [
    "mcp",
    "skill",
    "time",
    "datetime"
  ],
  "author": "Your Name",
  "license": "MIT",
  "dependencies": {
    "@modelcontextprotocol/sdk": "^0.5.0"
  },
  "devDependencies": {
    "@types/node": "^20.0.0",
    "typescript": "^5.0.0"
  }
}
```

### src/index.ts

```typescript
#!/usr/bin/env node

import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import {
  CallToolRequestSchema,
  ListToolsRequestSchema,
} from '@modelcontextprotocol/sdk/types.js';

const server = new Server(
  {
    name: 'system-time',
    version: '0.1.0',
  },
  {
    capabilities: {
      tools: {},
    },
  }
);

// 格式化时间的辅助函数
function formatDateTime(date: Date, format: string): string {
  const pad = (n: number) => n.toString().padStart(2, '0');
  
  const year = date.getFullYear();
  const month = pad(date.getMonth() + 1);
  const day = pad(date.getDate());
  const hours = pad(date.getHours());
  const minutes = pad(date.getMinutes());
  const seconds = pad(date.getSeconds());
  const milliseconds = date.getMilliseconds().toString().padStart(3, '0');
  
  const weekdays = ['星期日', '星期一', '星期二', '星期三', '星期四', '星期五', '星期六'];
  const weekday = weekdays[date.getDay()];
  
  switch (format) {
    case 'iso':
      return date.toISOString();
    case 'date':
      return `${year}-${month}-${day}`;
    case 'time':
      return `${hours}:${minutes}:${seconds}`;
    case 'datetime':
      return `${year}-${month}-${day} ${hours}:${minutes}:${seconds}`;
    case 'full':
      return `${year}年${month}月${day}日 ${weekday} ${hours}:${minutes}:${seconds}`;
    case 'timestamp':
      return date.getTime().toString();
    case 'detailed':
      return `${year}年${month}月${day}日 ${weekday} ${hours}时${minutes}分${seconds}秒${milliseconds}毫秒`;
    default:
      return date.toString();
  }
}

// 列出可用工具
server.setRequestHandler(ListToolsRequestSchema, async () => {
  return {
    tools: [
      {
        name: 'get_current_time',
        description: '获取当前系统时间，支持多种格式输出',
        inputSchema: {
          type: 'object',
          properties: {
            format: {
              type: 'string',
              description: '时间格式：iso(ISO 8601), date(仅日期), time(仅时间), datetime(日期时间), full(完整中文), timestamp(时间戳), detailed(详细中文)',
              enum: ['iso', 'date', 'time', 'datetime', 'full', 'timestamp', 'detailed', 'default'],
              default: 'datetime',
            },
            timezone: {
              type: 'string',
              description: '时区（可选），例如：Asia/Shanghai, America/New_York',
            },
          },
        },
      },
      {
        name: 'get_time_info',
        description: '获取详细的时间信息，包括年、月、日、时、分、秒、星期等',
        inputSchema: {
          type: 'object',
          properties: {},
        },
      },
      {
        name: 'calculate_time_diff',
        description: '计算两个时间之间的差值',
        inputSchema: {
          type: 'object',
          properties: {
            start_time: {
              type: 'string',
              description: '开始时间（ISO 8601 格式或时间戳）',
            },
            end_time: {
              type: 'string',
              description: '结束时间（ISO 8601 格式或时间戳），留空则使用当前时间',
            },
          },
          required: ['start_time'],
        },
      },
    ],
  };
});

// 处理工具调用
server.setRequestHandler(CallToolRequestSchema, async (request) => {
  const { name, arguments: args } = request.params;

  if (name === 'get_current_time') {
    const format = (args?.format as string) || 'datetime';
    const timezone = args?.timezone as string | undefined;
    
    let date = new Date();
    
    // 如果指定了时区，转换时区
    if (timezone) {
      try {
        const dateStr = date.toLocaleString('zh-CN', { timeZone: timezone });
        date = new Date(dateStr);
      } catch (error) {
        return {
          content: [
            {
              type: 'text',
              text: `错误：无效的时区 "${timezone}"`,
            },
          ],
          isError: true,
        };
      }
    }
    
    const formattedTime = formatDateTime(date, format);
    
    return {
      content: [
        {
          type: 'text',
          text: `当前时间：${formattedTime}`,
        },
      ],
    };
  }

  if (name === 'get_time_info') {
    const now = new Date();
    
    const weekdays = ['星期日', '星期一', '星期二', '星期三', '星期四', '星期五', '星期六'];
    const months = ['一月', '二月', '三月', '四月', '五月', '六月', '七月', '八月', '九月', '十月', '十一月', '十二月'];
    
    const info = {
      年: now.getFullYear(),
      月: now.getMonth() + 1,
      月份名称: months[now.getMonth()],
      日: now.getDate(),
      星期: weekdays[now.getDay()],
      小时: now.getHours(),
      分钟: now.getMinutes(),
      秒: now.getSeconds(),
      毫秒: now.getMilliseconds(),
      时间戳: now.getTime(),
      ISO格式: now.toISOString(),
      本地时间: now.toLocaleString('zh-CN'),
      UTC时间: now.toUTCString(),
    };
    
    const infoText = Object.entries(info)
      .map(([key, value]) => `${key}: ${value}`)
      .join('\n');
    
    return {
      content: [
        {
          type: 'text',
          text: `详细时间信息：\n\n${infoText}`,
        },
      ],
    };
  }

  if (name === 'calculate_time_diff') {
    const startTimeStr = args?.start_time as string;
    const endTimeStr = (args?.end_time as string) || new Date().toISOString();
    
    let startTime: Date;
    let endTime: Date;
    
    try {
      // 尝试解析为时间戳或 ISO 字符串
      startTime = isNaN(Number(startTimeStr)) 
        ? new Date(startTimeStr) 
        : new Date(Number(startTimeStr));
      
      endTime = isNaN(Number(endTimeStr)) 
        ? new Date(endTimeStr) 
        : new Date(Number(endTimeStr));
      
      if (isNaN(startTime.getTime()) || isNaN(endTime.getTime())) {
        throw new Error('无效的时间格式');
      }
    } catch (error) {
      return {
        content: [
          {
            type: 'text',
            text: '错误：无效的时间格式。请使用 ISO 8601 格式或时间戳。',
          },
        ],
        isError: true,
      };
    }
    
    const diffMs = Math.abs(endTime.getTime() - startTime.getTime());
    
    const days = Math.floor(diffMs / (1000 * 60 * 60 * 24));
    const hours = Math.floor((diffMs % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
    const minutes = Math.floor((diffMs % (1000 * 60 * 60)) / (1000 * 60));
    const seconds = Math.floor((diffMs % (1000 * 60)) / 1000);
    const milliseconds = diffMs % 1000;
    
    return {
      content: [
        {
          type: 'text',
          text: `时间差：\n\n总毫秒数: ${diffMs}\n总秒数: ${Math.floor(diffMs / 1000)}\n总分钟数: ${Math.floor(diffMs / (1000 * 60))}\n总小时数: ${Math.floor(diffMs / (1000 * 60 * 60))}\n总天数: ${Math.floor(diffMs / (1000 * 60 * 60 * 24))}\n\n详细:\n${days} 天 ${hours} 小时 ${minutes} 分钟 ${seconds} 秒 ${milliseconds} 毫秒`,
        },
      ],
    };
  }

  throw new Error(`未知工具: ${name}`);
});

async function main() {
  const transport = new StdioServerTransport();
  await server.connect(transport);
  console.error('system-time MCP server 运行中...');
}

main().catch((error) => {
  console.error('服务器错误:', error);
  process.exit(1);
});
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "Node16",
    "moduleResolution": "Node16",
    "lib": ["ES2022"],
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

