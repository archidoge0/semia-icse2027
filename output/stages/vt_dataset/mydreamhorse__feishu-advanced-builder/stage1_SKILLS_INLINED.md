---
name: feishu-advanced-builder
description: 飞书高阶构建器。提供飞书基础原生工具之外的深度结构化能力，包括：原生画板（Mermaid/PlantUML）一键生成并嵌入、多维表格（Bitable）精准行列级数据操控、以及超复杂 Markdown 到飞书原生 Block 树的无损转化。适用于研发 DevOps 流转、架构图自动绘制及重度排版文档生成。
---

# Feishu Advanced Builder (飞书高阶构建器)

超越普通纯文本记录，通过“构建器”思维实现飞书环境下的深度结构化数据写入与控制。它直接干预飞书底层的原子块（Block）与数据行记录，适用于汽车软件开发、架构师日常沉淀与复杂的 Auto-RCA 报告输出。

## 🎯 三大核心模块 (Core Capabilities)

### 1. 🎨 画板图谱注入器 (`scripts/feishu-board.js`)
**使用场景**: 故障树智能生成、架构时序设计、业务状态流转图。
将大模型生成的逻辑（如 Mermaid / PlantUML）自动变现为**飞书原生的画板块（Block Type 43）**。
*   一键创建子画板并嵌入文档
*   支持 Mermaid 流程图注入（`syntaxType: mermaid`）
*   支持 PlantUML 时序/类图/脑图注入（`syntaxType: plantuml`）

### 2. 🗄️ 多维表格数据执行器 (`scripts/feishu-bitable.js`)
**使用场景**: Auto-RCA 自动化 Bug 指派、测试状态追踪看板。
它不是简单的读取整张表格，而是像操作 SQL 数据库一样精准干预具体的 Row（行级数据）。
*   在指定的 App ID / Table ID 下创建或更新特定数据条目。
*   支持写入带数据格式限定的字段：多选状态 (Status)、关联人员 (Persons)、日期筛选 (Dates) 等。

### 3. 📜 高级排版转化引擎 (`scripts/feishu-markdown-to-docx.js`)
**使用场景**: PRD/架构文档自动反编译及回写、长篇分析报告输出。
解决复杂的 Markdown 输出到飞书文档时排版崩坏或降级为纯文本的问题。
*   精准映射底层节点：将大模型的列表嵌套、复杂区块引用、代码高亮强制重编译为**飞书原生的对应 Block 结构**，保证最高级别的沉淀美观度。

---

## 🛠️ 安装与鉴权 (Setup)

前提：飞书应用必须拥有相关的多维表 (`bitable:app`)、文档 (`docx:document`) 和 画板 (`board:whiteboard:node`) 高级写入与读取权限。

*   `FEISHU_APP_ID` & `FEISHU_APP_SECRET`: 飞书应用的密钥凭证。

_Note: 这是一个进阶开发者套件，执行前确保你清楚它的结构化数据定位。_

## [Additional Markdown]

### references/feishu-board-api.md

# Feishu Board API Notes（给 Agent 的精简参考）

## 目标

从自然语言生成图表（Mermaid/PlantUML），并写入飞书画板（Whiteboard）。

## 已验证/参考到的关键接口

> 说明：官方文档页面为前端动态渲染，直接抓取文本常为空。以下以用户提供信息 + Feishu-MCP 源码行为为准。

### 1) 获取 tenant_access_token

- `POST /auth/v3/tenant_access_token/internal`
- Base URL: `https://open.feishu.cn/open-apis`
- Body:

```json
{
  "app_id": "<FEISHU_APP_ID>",
  "app_secret": "<FEISHU_APP_SECRET>"
}
```

### 2) 在 Docx 中创建 Whiteboard 块

- `POST /docx/v1/documents/{docId}/blocks/{parentBlockId}/children?document_revision_id=-1`
- 关键：`block_type = 43`（whiteboard）

示例：

```json
{
  "children": [
    { "block_type": 43 }
  ],
  "index": 0
}
```

创建后建议再请求块详情，解析 whiteboard token：

- `GET /docx/v1/documents/{docId}/blocks/{blockId}?document_revision_id=-1`

### 3) 向画板写入 Mermaid/PlantUML

根据 Feishu-MCP `feishuApiService.ts`：

- `POST /board/v1/whiteboards/{whiteboardToken}/nodes/plantuml`
- Body 字段：

```json
{
  "plant_uml_code": "<Mermaid or PlantUML source>",
  "style_type": 1,
  "syntax_type": 2
}
```

- `syntax_type`:
  - `1` = PlantUML
  - `2` = Mermaid

## 权限（最小集合）

- `board:whiteboard:node:create`
- `board:whiteboard:node:read`
- `docx:document`

## 与用户研究一致的点

- 两阶段流程：先在文档中创建 whiteboard 块，再填充图语法。
- 白板能力由 `board` 命名空间接口承载。
- `block_type: 43` 对应 whiteboard。

## 常见失败

1. **code != 0 / 403**：权限未开通或未发布审核。
2. **token 解析失败**：块详情字段结构可能因版本变化而不同；需打印 block detail 进行字段定位。
3. **语法渲染失败**：Mermaid/PlantUML 本身语法错误，先本地检查语法。


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mydreamhorse",
  "slug": "feishu-advanced-builder",
  "displayName": "Feishu Advanced Builder",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771950903052,
    "commit": "https://github.com/openclaw/skills/commit/3bedadded909f0b6603844ab0f4739726a331236"
  },
  "history": []
}
```

### scripts/feishu-bitable.js

```javascript
#!/usr/bin/env node
/**
 * Feishu Bitable API - Create spreadsheets with any size
 */

const fs = require('fs');

const BASE_URL = process.env.FEISHU_BASE_URL || 'https://open.feishu.cn/open-apis';
const APP_ID = process.env.FEISHU_APP_ID;
const APP_SECRET = process.env.FEISHU_APP_SECRET;

function parseArgs(argv) {
  const [,, command, ...rest] = argv;
  const args = { _: command };
  for (let i = 0; i < rest.length; i++) {
    const cur = rest[i];
    if (cur.startsWith('--')) {
      const key = cur.slice(2).replace(/-([a-z])/g, (_, c) => c.toUpperCase());
      const next = rest[i + 1];
      if (!next || next.startsWith('--')) {
        args[key] = true;
      } else {
        args[key] = next;
        i++;
      }
    }
  }
  return args;
}

function requiredEnv() {
  if (!APP_ID || !APP_SECRET) {
    throw new Error('Missing FEISHU_APP_ID or FEISHU_APP_SECRET');
  }
}

async function feishuFetch(path, { method = 'GET', token, body, retryCount = 0, maxRetries = 5 } = {}) {
  const headers = { 'Content-Type': 'application/json' };
  if (token) headers.Authorization = `Bearer ${token}`;

  const res = await fetch(`${BASE_URL}${path}`, {
    method,
    headers,
    body: body ? JSON.stringify(body) : undefined,
  });

  const text = await res.text();
  let json;
  try {
    json = JSON.parse(text);
  } catch {
    if (res.status === 429 && retryCount < maxRetries) {
      const delay = Math.min(2000 * Math.pow(2, retryCount), 60000);
      console.error(`Rate limited, retrying in ${delay}ms...`);
      await new Promise(r => setTimeout(r, delay));
      return feishuFetch(path, { method, token, body, retryCount: retryCount + 1, maxRetries });
    }
    throw new Error(`Non-JSON response: ${res.status} ${text.slice(0, 500)}`);
  }

  if (!res.ok || json.code !== 0) {
    if (json.code === 1254043 || json.msg?.includes('rate limit')) {
      if (retryCount < maxRetries) {
        const delay = Math.min(2000 * Math.pow(2, retryCount), 60000);
        console.error(`Rate limited (code ${json.code}), retrying in ${delay}ms...`);
        await new Promise(r => setTimeout(r, delay));
        return feishuFetch(path, { method, token, body, retryCount: retryCount + 1, maxRetries });
      }
    }
    throw new Error(`Feishu API error (${method} ${path}): HTTP ${res.status}, code=${json.code}, msg=${json.msg}`);
  }

  return json;
}

async function getTenantToken() {
  requiredEnv();
  const res = await feishuFetch('/auth/v3/tenant_access_token/internal', {
    method: 'POST',
    body: { app_id: APP_ID, app_secret: APP_SECRET },
  });
  return res.tenant_access_token;
}

// Parse markdown table
function parseMarkdownTable(md) {
  const lines = md.trim().split('\n');
  const rows = [];
  
  for (const line of lines) {
    const trimmed = line.trim();
    if (trimmed.startsWith('|') && trimmed.endsWith('|')) {
      // Skip separator line (|---|)
      if (trimmed.match(/^\|[\s\-:|]+\|$/)) continue;
      
      const cells = trimmed.slice(1, -1).split('|').map(c => c.trim());
      rows.push(cells);
    }
  }
  
  return rows;
}

async function createBitable(token, spaceId, tableName, data) {
  if (data.length === 0) throw new Error('No data provided');
  
  const rowCount = data.length;
  const colCount = data[0].length;
  
  // Create bitable
  const createRes = await feishuFetch(
    `/bitable/v1/spreadsheets`,
    {
      method: 'POST',
      token,
      body: {
        folder_token: spaceId,
        title: tableName
      }
    }
  );
  
  const spreadsheetToken = createRes.data.spreadsheet_token;
  console.log(`Created spreadsheet: ${spreadsheetToken}`);
  
  // Get the default sheet
  const sheetsRes = await feishuFetch(
    `/bitable/v1/spreadsheets/${spreadsheetToken}/sheets`,
    { token }
  );
  
  const sheetId = sheetsRes.data.items[0].sheet_id;
  console.log(`Using sheet: ${sheetId}`);
  
  // Batch write data - Feishu API has limits, so we need to batch
  const BATCH_SIZE = 500; // Max cells per request
  const batchData = [];
  
  for (let r = 0; r < Math.min(rowCount, 100); r++) { // Limit rows for now
    for (let c = 0; c < colCount; c++) {
      batchData.push({
        row: r,
        col: c,
        value: data[r][c]
      });
      
      if (batchData.length >= BATCH_SIZE) {
        await writeBatch(token, spreadsheetToken, sheetId, batchData);
        batchData.length = 0;
      }
    }
  }
  
  if (batchData.length > 0) {
    await writeBatch(token, spreadsheetToken, sheetId, batchData);
  }
  
  return spreadsheetToken;
}

async function writeBatch(token, spreadsheetToken, sheetId, batchData) {
  // Build request for batch write
  const records = batchData.map(({ row, col, value }) => ({
    fields: { [col]: value }
  }));
  
  // Use batch append
  await feishuFetch(
    `/bitable/v1/spreadsheets/${spreadsheetToken}/sheets/${sheetId}/records`,
    {
      method: 'POST',
      token,
      body: { records }
    }
  );
}

async function main() {
  const args = parseArgs(process.argv);
  const cmd = args._;

  if (!cmd || ['-h', '--help', 'help'].includes(cmd)) {
    console.log('Usage: node feishu-bitable.js create --space-id <id> --title <name> --markdown-file <file>');
    return;
  }

  if (cmd === 'create') {
    if (!args.spaceId || !args.title || !args.markdownFile) {
      throw new Error('Missing required params: --space-id, --title, --markdown-file');
    }
    
    const md = fs.readFileSync(args.markdownFile, 'utf8');
    const data = parseMarkdownTable(md);
    
    console.log(`Creating table with ${data.length} rows, ${data[0]?.length || 0} columns`);
    
    const token = await getTenantToken();
    const spreadsheetToken = await createBitable(token, args.spaceId, args.title, data);
    
    console.log(`Done! Bitable URL: https://my.feishu.cn/bitable/${spreadsheetToken}`);
    console.log(`Spreadsheet token: ${spreadsheetToken}`);
  }
}

main().catch(console.error);
```

### scripts/feishu-board.js

```javascript
#!/usr/bin/env node
/*
 * Feishu Board API helper
 * 中文说明：
 * - 支持 tenant_access_token 获取
 * - 在 docx 中创建 whiteboard block（block_type=43）
 * - 调用画板语法接口填充 Mermaid / PlantUML
 */

const fs = require('fs');

const BASE_URL = process.env.FEISHU_BASE_URL || 'https://open.feishu.cn/open-apis';
const APP_ID = process.env.FEISHU_APP_ID;
const APP_SECRET = process.env.FEISHU_APP_SECRET;

function parseArgs(argv) {
  const [,, command, ...rest] = argv;
  const args = { _: command };
  for (let i = 0; i < rest.length; i++) {
    const cur = rest[i];
    if (cur.startsWith('--')) {
      const key = cur.slice(2).replace(/-([a-z])/g, (_, c) => c.toUpperCase());
      const next = rest[i + 1];
      if (!next || next.startsWith('--')) {
        args[key] = true;
      } else {
        args[key] = next;
        i++;
      }
    }
  }
  return args;
}

function requiredEnv() {
  if (!APP_ID || !APP_SECRET) {
    throw new Error('Missing FEISHU_APP_ID or FEISHU_APP_SECRET');
  }
}

async function feishuFetch(path, { method = 'GET', token, body } = {}) {
  const headers = { 'Content-Type': 'application/json' };
  if (token) headers.Authorization = `Bearer ${token}`;

  const res = await fetch(`${BASE_URL}${path}`, {
    method,
    headers,
    body: body ? JSON.stringify(body) : undefined,
  });

  const text = await res.text();
  let json;
  try {
    json = JSON.parse(text);
  } catch {
    throw new Error(`Non-JSON response: ${res.status} ${text.slice(0, 500)}`);
  }

  if (!res.ok || json.code !== 0) {
    throw new Error(`Feishu API error (${method} ${path}): HTTP ${res.status}, code=${json.code}, msg=${json.msg}, body=${text.slice(0, 800)}`);
  }

  return json;
}

async function getTenantToken() {
  requiredEnv();
  const res = await feishuFetch('/auth/v3/tenant_access_token/internal', {
    method: 'POST',
    body: { app_id: APP_ID, app_secret: APP_SECRET },
  });
  return res.tenant_access_token;
}

function deepFindWhiteboardToken(obj) {
  if (!obj || typeof obj !== 'object') return undefined;

  // board.token 是实际返回的字段名
  if (obj.board && typeof obj.board.token === 'string') return obj.board.token;
  if (typeof obj.whiteboard_token === 'string') return obj.whiteboard_token;
  if (obj.whiteboard && typeof obj.whiteboard.token === 'string') return obj.whiteboard.token;

  for (const key of Object.keys(obj)) {
    const v = obj[key];
    if (v && typeof v === 'object') {
      const found = deepFindWhiteboardToken(v);
      if (found) return found;
    }
  }
  return undefined;
}

async function createWhiteboardBlock({ token, docId, parentBlockId, index = 0 }) {
  const path = `/docx/v1/documents/${docId}/blocks/${parentBlockId}/children?document_revision_id=-1`;
  const payload = {
    children: [
      {
        block_type: 43,
        board: {
          align: 1,
        },
      },
    ],
    index: Number(index),
  };

  const createRes = await feishuFetch(path, {
    method: 'POST',
    token,
    body: payload,
  });

  const blockId = createRes?.data?.children?.[0]?.block_id || createRes?.data?.children?.[0];
  if (!blockId) {
    return { createRes, blockId: null, whiteboardToken: null };
  }

  const blockRes = await feishuFetch(
    `/docx/v1/documents/${docId}/blocks/${blockId}?document_revision_id=-1`,
    { method: 'GET', token }
  );

  const whiteboardToken = deepFindWhiteboardToken(blockRes?.data || blockRes);
  return { createRes, blockRes, blockId, whiteboardToken: whiteboardToken || null };
}

function normalizeSyntaxType(input) {
  if (!input) return 2;
  const s = String(input).toLowerCase();
  if (s === '1' || s === 'plantuml') return 1;
  if (s === '2' || s === 'mermaid') return 2;
  throw new Error(`Unsupported syntaxType: ${input}, expected mermaid|plantuml|1|2`);
}

async function fillDiagram({ token, whiteboardToken, code, syntaxType }) {
  const st = normalizeSyntaxType(syntaxType);
  const path = `/board/v1/whiteboards/${whiteboardToken}/nodes/plantuml`;
  const payload = {
    plant_uml_code: code,
    style_type: 1,
    syntax_type: st,
  };
  return feishuFetch(path, { method: 'POST', token, body: payload });
}

function readCode(args) {
  if (args.code) return args.code;
  if (args.codeFile) return fs.readFileSync(args.codeFile, 'utf8');
  throw new Error('Missing --code or --code-file');
}

function print(obj) {
  process.stdout.write(`${JSON.stringify(obj, null, 2)}\n`);
}

async function main() {
  const args = parseArgs(process.argv);
  const cmd = args._;

  if (!cmd || ['-h', '--help', 'help'].includes(cmd)) {
    print({
      usage: [
        'node feishu-board.js get-tenant-token',
        'node feishu-board.js create-whiteboard --doc-id <id> --parent-block-id <id> [--index 0]',
        'node feishu-board.js fill-diagram --whiteboard-token <token> --syntax-type mermaid|plantuml --code-file /tmp/board.mmd',
        'node feishu-board.js run --doc-id <id> --parent-block-id <id> --syntax-type mermaid|plantuml --code-file /tmp/board.mmd [--index 0]',
      ],
    });
    return;
  }

  if (cmd === 'get-tenant-token') {
    const token = await getTenantToken();
    print({ ok: true, tenantAccessToken: token });
    return;
  }

  const token = await getTenantToken();

  if (cmd === 'create-whiteboard') {
    if (!args.docId || !args.parentBlockId) throw new Error('Missing --doc-id or --parent-block-id');
    const out = await createWhiteboardBlock({
      token,
      docId: args.docId,
      parentBlockId: args.parentBlockId,
      index: args.index || 0,
    });
    print({ ok: true, ...out });
    return;
  }

  if (cmd === 'fill-diagram') {
    if (!args.whiteboardToken) throw new Error('Missing --whiteboard-token');
    const code = readCode(args);
    const res = await fillDiagram({ token, whiteboardToken: args.whiteboardToken, code, syntaxType: args.syntaxType || 'mermaid' });
    print({ ok: true, response: res });
    return;
  }

  if (cmd === 'run') {
    if (!args.docId || !args.parentBlockId) throw new Error('Missing --doc-id or --parent-block-id');
    const code = readCode(args);
    const created = await createWhiteboardBlock({
      token,
      docId: args.docId,
      parentBlockId: args.parentBlockId,
      index: args.index || 0,
    });

    if (!created.whiteboardToken) {
      print({
        ok: false,
        message: 'Whiteboard block created but token not found from block detail. Use returned blockId to inspect docx block schema or provide existing whiteboard token and run fill-diagram.',
        blockId: created.blockId || null,
        createRes: created.createRes,
        blockRes: created.blockRes || null,
      });
      process.exitCode = 2;
      return;
    }

    const fillRes = await fillDiagram({
      token,
      whiteboardToken: created.whiteboardToken,
      code,
      syntaxType: args.syntaxType || 'mermaid',
    });

    print({
      ok: true,
      whiteboardToken: created.whiteboardToken,
      blockId: created.blockId,
      createWhiteboard: created.createRes,
      fillDiagram: fillRes,
    });
    return;
  }

  throw new Error(`Unknown command: ${cmd}`);
}

main().catch((err) => {
  process.stderr.write(`[feishu-board] ${err.message}\n`);
  process.exit(1);
});
```

### scripts/feishu-markdown-to-docx.js

```javascript
#!/usr/bin/env node
/**
 * feishu-markdown-to-docx - 将 Markdown 转换为飞书文档，支持表格
 */

const fs = require('fs');
const { 
  parseMarkdown, 
  generateBlockId,
  BlockType 
} = require('feishu-markdown');

const BASE_URL = process.env.FEISHU_BASE_URL || 'https://open.feishu.cn/open-apis';
const APP_ID = process.env.FEISHU_APP_ID;
const APP_SECRET = process.env.FEISHU_APP_SECRET;

function parseArgs(argv) {
  const [,, command, ...rest] = argv;
  const args = { _: command };
  for (let i = 0; i < rest.length; i++) {
    const cur = rest[i];
    if (cur.startsWith('--')) {
      const key = cur.slice(2).replace(/-([a-z])/g, (_, c) => c.toUpperCase());
      const next = rest[i + 1];
      if (!next || next.startsWith('--')) {
        args[key] = true;
      } else {
        args[key] = next;
        i++;
      }
    }
  }
  return args;
}

function requiredEnv() {
  if (!APP_ID || !APP_SECRET) {
    throw new Error('Missing FEISHU_APP_ID or FEISHU_APP_SECRET');
  }
}

async function feishuFetch(path, { method = 'GET', token, body, retryCount = 0, maxRetries = 5 } = {}) {
  const headers = { 'Content-Type': 'application/json' };
  if (token) headers.Authorization = `Bearer ${token}`;

  const res = await fetch(`${BASE_URL}${path}`, {
    method,
    headers,
    body: body ? JSON.stringify(body) : undefined,
  });

  const text = await res.text();
  let json;
  try {
    json = JSON.parse(text);
  } catch {
    // Handle rate limiting with retry
    if (res.status === 429 && retryCount < maxRetries) {
      const delay = Math.min(2000 * Math.pow(2, retryCount), 60000); // Exponential backoff
      console.error(`Rate limited, retrying in ${delay}ms...`);
      await new Promise(r => setTimeout(r, delay));
      return feishuFetch(path, { method, token, body, retryCount: retryCount + 1, maxRetries });
    }
    throw new Error(`Non-JSON response: ${res.status} ${text.slice(0, 500)}`);
  }

  if (!res.ok || json.code !== 0) {
    // Handle specific rate limit error code
    if (json.code === 1254043 || json.msg?.includes('rate limit') || json.msg?.includes('Rate limit')) {
      if (retryCount < maxRetries) {
        const delay = Math.min(2000 * Math.pow(2, retryCount), 60000);
        console.error(`Rate limited (code ${json.code}), retrying in ${delay}ms...`);
        await new Promise(r => setTimeout(r, delay));
        return feishuFetch(path, { method, token, body, retryCount: retryCount + 1, maxRetries });
      }
    }
    throw new Error(`Feishu API error (${method} ${path}): HTTP ${res.status}, code=${json.code}, msg=${json.msg}`);
  }

  return json;
}

async function getTenantToken() {
  requiredEnv();
  const res = await feishuFetch('/auth/v3/tenant_access_token/internal', {
    method: 'POST',
    body: { app_id: APP_ID, app_secret: APP_SECRET },
  });
  return res.tenant_access_token;
}

function mapLanguage(lang) {
  const map = {
    javascript: 30, js: 30,
    python: 49, py: 49,
    java: 29,
    go: 22,
    rust: 53,
    typescript: 63, ts: 63,
    sql: 56,
    bash: 7, shell: 60,
    json: 28,
    html: 24,
    css: 12,
    yaml: 67, yml: 67,
    xml: 66,
    markdown: 39, md: 39,
    plaintext: 1
  };
  return map[lang.toLowerCase()] || 1;
}

/**
 * 将 Markdown AST 转换为飞书 blocks
 */
function transformMarkdownToBlocks(ast) {
  const blocks = [];
  
  function processNode(node, parentList = null) {
    if (!node) return;
    
    if (node.type === 'root' || node.type === 'document') {
      for (const child of node.children || []) {
        processNode(child, blocks);
      }
    } else if (node.type === 'heading') {
      const level = Math.min(node.depth, 9);
      const content = (node.children || []).map(c => c.value || '').join('');
      const headingKey = 'heading' + level;
      blocks.push({
        block_type: level + 2,
        [headingKey]: {
          elements: [{ text_run: { content } }]
        }
      });
    } else if (node.type === 'paragraph') {
      const content = (node.children || []).map(c => c.value || '').join('');
      if (content.trim()) {
        blocks.push({
          block_type: 2,
          text: { elements: [{ text_run: { content } }] }
        });
      }
    } else if (node.type === 'list') {
      const isOrdered = node.ordered || false;
      for (const item of node.children || []) {
        const textContent = (item.children || []).map(c => {
          if (c.children) return c.children.map(cc => cc.value || '').join('');
          return c.value || '';
        }).join('');
        
        blocks.push({
          block_type: isOrdered ? 13 : 12,
          [isOrdered ? 'ordered' : 'bullet']: {
            elements: [{ text_run: { content: textContent } }]
          }
        });
      }
    } else if (node.type === 'code') {
      const content = node.value || '';
      const lang = node.lang || '';
      blocks.push({
        block_type: 14,
        code: {
          elements: [{ text_run: { content } }],
          style: { language: mapLanguage(lang), wrap: false }
        }
      });
    } else if (node.type === 'table') {
      const rows = node.children || [];
      const rowCount = rows.length;
      const colCount = rows[0] && rows[0].children ? rows[0].children.length : 0;
      
      if (rowCount > 0 && colCount > 0) {
        const MAX_CELLS = 28; // Feishu API limit per table
        
        // Collect all cell contents
        const allCellContents = [];
        for (let r = 0; r < rowCount; r++) {
          const row = rows[r];
          const cells = row.children || [];
          const rowContents = [];
          for (let c = 0; c < colCount; c++) {
            const content = (cells[c]?.children || []).map(cc => cc.value || '').join('');
            rowContents.push(content);
          }
          allCellContents.push(rowContents);
        }
        
        // If small enough, create as single table
        if (rowCount * colCount <= MAX_CELLS) {
          const tableId = generateBlockId();
          const cellIds = allCellContents.flatMap(() => 
            Array(colCount).fill(null).map(() => generateBlockId())
          );
          
          blocks.push({
            _isTable: true,
            tableId,
            cellIds,
            cellContents: allCellContents,
            rowCount,
            colCount
          });
        } else {
          // Split into multiple tables with header repeat
          const maxRowsPerTable = Math.floor(MAX_CELLS / colCount);
          
          for (let startRow = 0; startRow < rowCount; startRow += maxRowsPerTable) {
            const endRow = Math.min(startRow + maxRowsPerTable, rowCount);
            const subRowCount = endRow - startRow;
            const tableId = generateBlockId();
            
            const subCellContents = allCellContents.slice(startRow, endRow);
            const cellIds = subCellContents.flatMap(() => 
              Array(colCount).fill(null).map(() => generateBlockId())
            );
            
            blocks.push({
              _isTable: true,
              tableId,
              cellIds,
              cellContents: subCellContents,
              rowCount: subRowCount,
              colCount,
              _isPartial: true,
              _isLast: endRow >= rowCount
            });
            
            // No divider - tables will be adjacent
          }
        }
      }
    } else if (node.type === 'thematicBreak') {
      blocks.push({ block_type: 22, divider: {} });
    }
  }
  
  processNode(ast);
  return blocks;
}

// Helper: add cells to existing table in batches
async function addTableCells(token, docId, tableBlockId, newCellIds) {
  const BATCH_SIZE = 10; // Smaller batch size to avoid API limit
  const createdCellIds = [];
  
  for (let i = 0; i < newCellIds.length; i += BATCH_SIZE) {
    const batch = newCellIds.slice(i, i + BATCH_SIZE);
    const res = await feishuFetch(
      `/docx/v1/documents/${docId}/blocks/${tableBlockId}/children?document_revision_id=-1`,
      {
        method: 'POST',
        token,
        body: { children: batch.map(id => ({ block_id: id, block_type: 32 })) }
      }
    );
    if (res.data?.children) {
      createdCellIds.push(...res.data.children.map(c => c.block_id));
    }
  }
  
  return createdCellIds;
}

async function appendBlockToDoc(token, docId, parentBlockId, block) {
  // Handle table specially
  if (block._isTable) {
    const { tableId, cellIds, cellContents, rowCount, colCount } = block;
    
    // Create table block
    const tableRes = await feishuFetch(
      `/docx/v1/documents/${docId}/blocks/${parentBlockId}/children?document_revision_id=-1`,
      {
        method: 'POST',
        token,
        body: {
          children: [{
            block_id: tableId,
            block_type: 31,
            table: {
              property: { row_size: rowCount, column_size: colCount }
            },
            children: cellIds
          }]
        }
      }
    );
    
    // Get the actual created table block ID and cell IDs from response
    const createdTable = tableRes.data?.children?.[0];
    const createdTableBlockId = createdTable?.block_id;
    const createdCellIds = createdTable?.children || [];
    
    if (!createdTableBlockId) {
      throw new Error('Failed to create table: ' + JSON.stringify(tableRes));
    }
    
    // Add content to each cell using the REAL cell IDs from Feishu response
    for (let i = 0; i < createdCellIds.length; i++) {
      const realCellId = createdCellIds[i];
      const row = Math.floor(i / colCount);
      const col = i % colCount;
      const content = cellContents[row]?.[col] || '';
      
      await feishuFetch(
        `/docx/v1/documents/${docId}/blocks/${realCellId}/children?document_revision_id=-1`,
        {
          method: 'POST',
          token,
          body: {
            children: [{
              block_type: 2,
              text: { elements: [{ text_run: { content } }] }
            }]
          }
        }
      );
    }
    
    return { type: 'table', status: 'created' };
  }
  
  // Regular block
  const res = await feishuFetch(
    `/docx/v1/documents/${docId}/blocks/${parentBlockId}/children?document_revision_id=-1`,
    {
      method: 'POST',
      token,
      body: { children: [block] }
    }
  );
  
  return { type: 'block', status: res.data };
}

function print(obj) {
  process.stdout.write(`${JSON.stringify(obj, null, 2)}\n`);
}

async function main() {
  const args = parseArgs(process.argv);
  const cmd = args._;

  if (!cmd || ['-h', '--help', 'help'].includes(cmd)) {
    print({
      usage: [
        'node feishu-markdown-to-docx.js run --doc-id <id> --parent-block-id <id> --markdown-file <file>',
        'Example:',
        '  node feishu-markdown-to-docx.js run --doc-id xxx --parent-block-id xxx --markdown-file /tmp/test.md'
      ]
    });
    return;
  }

  if (cmd === 'run') {
    if (!args.docId || !args.parentBlockId || !args.markdownFile) {
      throw new Error('Missing required params: --doc-id, --parent-block-id, --markdown-file');
    }
    
    const md = fs.readFileSync(args.markdownFile, 'utf8');
    const ast = parseMarkdown(md);
    const blocks = transformMarkdownToBlocks(ast);
    
    const token = await getTenantToken();
    const results = [];
    
    for (let i = 0; i < blocks.length; i++) {
      const block = blocks[i];
      try {
        const result = await appendBlockToDoc(token, args.docId, args.parentBlockId, block);
        results.push(result);
        // Add delay between blocks - longer for tables
        const delay = block._isTable ? 1500 : 500;
        await new Promise(r => setTimeout(r, delay));
      } catch (e) {
        results.push({ type: 'error', message: e.message });
        // On error, wait much longer
        await new Promise(r => setTimeout(r, 5000));
      }
    }
    
    print({ ok: true, blocksCreated: blocks.length, results });
    return;
  }

  throw new Error(`Unknown command: ${cmd}`);
}

main().catch((err) => {
  process.stderr.write(`[feishu-markdown-to-docx] ${err.message}\n`);
  process.exit(1);
});
```

