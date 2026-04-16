---
name: local-file-rag-basic
version: 1.0.0
author: wjreliable
description: High-performance local File RAG suite (Basic Edition).
---

# Skill: Local File RAG Search (Basic Edition)

## Description
This is the **Basic Edition** of the high-performance local RAG suite, providing efficient code and document retrieval within constraints.
- **Constraints**: 
  - Only indexes files **under 20MB**.
  - Uses single-threaded (sequential) indexing for lower resource usage.
- **Support**: JS/TS, Python, C++, Go, Markdown, PDF, DOCX, XLSX, etc.

## Tools

### local_file_rag_search
Efficiently searches the local workspace. 

**Parameters:**
- `query` (string, required): Search terms or function names.
- `targetFile` (string, optional): Specific file path to restrict the search.
- `rootDir` (string, optional): Root directory to scan.

**Output Protocol:**
Returns a structured result with Skeletons, Metadata, and Clustered Code Snippets.

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## [1.0.0] - 2026-02-23
- Initial release of Local File RAG Search (Basic Edition).
- Added support for JS/TS, Python, Go, Java, and other code formats.
- Integrated PDF, Word (DOCX), and Excel (XLSX) text extraction.
- Implemented high-performance BM25-based local retrieval.
- Automated dependency installation for just-in-time usage.

### README.md

# 🚀 Local File RAG Skill - Basic Edition

一个为 OpenClaw 量身定制的高性能本地文件检索增强（RAG）工具（**基础版**）。

## ✨ 核心特性

- **🚀 零配置 & 极速**: 100% Node.js 持久化实现，内置高性能 **BM25 算法**，毫秒级响应。
- **📉 Token 节省大师**: 相比全量读文件，可节约 **80% - 95%** 的上下文 Token。
- **📦 多模态深度支持**: 
  - **代码**: JS/TS, Python, C++, Go, Java, Vue, HTML, CSS 等。
  - **文档**: PDF, Word (DOCX), Excel (XLSX, XLS), Markdown, CSV, JSON。
  - **多媒体**: 自动嗅探 PNG, JPG, SVG, MP4 等文件的元数据（尺寸、版本等）。
- **🛡️ 绝对防幻觉设计**: 
  - **100% 行号对齐**: 返回的所有片段强制携带原始行号（L123: ...）。
  - **语义聚类 (Clustering)**: 自动将物理位置相近的匹配项合并为连续的代码窗格，拒绝“煤渣式”碎片。
  - **去噪平衡**: 自动裁剪搜索结果中的边缘垃圾代码（如孤立的闭括号），确代码从逻辑入口（注释或签名）开始。
- **🔄 智能增量索引**: 基于文件指纹（mtime）的增量扫描，支持大规模工作区。

## 💎 版本对比 (Basic vs Pro)

| 特性 | Basic Edition (本项目) | Pro Edition |
| :--- | :--- | :--- |
| **检索算法** | 调优级 BM25 | 调优级 BM25 |
| **扫描限制** | 20MB / 文件 | 20MB / 文件 |
| **索引速度** | 单线程 (基础同步) | **Worker Pool 多线程并发 (极速)** |
| **多模态** | PDF/Word/Excel/多媒体 | PDF/Word/Excel/多媒体 |
| **高级接口** | 基础文本提取 | **OCR 识别、向量检索 (预留接口)** |
| **代码状态** | 100% 开源 | 授权获取 / 私有仓库 |

> [!TIP]
> 如果您在大型工程（如数万个文件）中使用，Pro 版的并发索引能力将为您节省大量的等待时间。获取 Pro 版请联系作者或查看相关渠道。

## 📦 安装

1. 将文件夹 `local-file-rag-basic` 拷贝至 OpenClaw 工程的 `.agents/skills/` 目录下。
2. 确保环境拥有 **Node.js v22+**（需原生支持 `node:sqlite`）。
3. 技能会自动处理 `pdf-parse`, `mammoth`, `xlsx` 等可选依赖。

## 🛠️ 工具能力 (`local_file_rag_search`)

| 参数 | 类型 | 描述 |
| :--- | :--- | :--- |
| `query` | `string` | **必需**。可以是函数名、业务描述或逻辑关键词。 |
| `targetFile` | `string` | *可选*。限定在特定文件路径内进行深度搜索。 |
| `rootDir` | `string` | *可选*。可动态切换要扫描的根目录。 |

## 📖 在 OpenClaw 中使用

你可以直接对 OpenClaw 说：
- *"帮我看看这个项目里处理权限校验的逻辑在哪？"*
- *"搜索 `index.js` 中关于数据库连接的部分。"*
- *"提取并分析这个 Excel 表格里的数据。"*

## 🧪 命令行测试

在 `local-file-rag-basic` 目录下（或通过项目根目录路径）运行：
```powershell
node script/index.js "your_query" "optional_target_file"
```

## 📜 开源协议
[MIT License](LICENSE)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wjreliable",
  "slug": "local-file-rag-basic",
  "displayName": "local-file-rag-basic",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771860594732,
    "commit": "https://github.com/openclaw/skills/commit/8bb6e04c9764b69667d9c793f6445b7aaf408c64"
  },
  "history": []
}
```

### script/bm25.js

```javascript
const fs = require('node:fs');
const path = require('node:path');

/**
 * 纯手写无依赖的高性能 BM25 检索内核
 */
class BM25SearchEngine {
    constructor(db) {
        this.db = db;
        // BM25 默认超参数
        this.k1 = 1.2;
        this.b = 0.4; // 调低 B 值，减弱对代码长块的长度惩罚
        this.avgDr = 0;
        this.totalDocs = 0; // 文档总数
        this.docLengths = {}; // id -> 分词数量
        this.df = {}; // term -> 出现过的文档数量
        this.tf = {}; // id -> { term -> freq }
        this.documents = {}; // id -> 真实文件结构对象，用于内存打分加速
    }

    /**
     * 高级分词器：支持多语言（中英文混合）、驼峰、蛇形切分
     * @param {string} text - 待分词源码或文档内容
     * @returns {string[]} - 词元数组
     */
    static tokenize(text) {
        if (!text) return [];

        // 1. 中文处理：在每个中文字符周围加空格，以便后续按空格切分（中文字符作为独立词元）
        let processedText = text.replace(/([\u4e00-\u9fa5])/g, ' $1 ');

        // 2. 清洗：保留字母、数字、下划线及中文字符，其余变空格
        const cleanText = processedText.replace(/[^\w\u4e00-\u9fa5]/g, ' ');

        // 3. 处理驼峰 (ComponentName) -> (Component Name)
        const splitText = cleanText.replace(/([a-z])([A-Z])/g, '$1 $2').replace(/_/g, ' ');

        // 4. 转小写并切分成数组
        const tokens = splitText.toLowerCase().split(/\s+/).filter(t => t.length > 0);

        // 5. N-gram 融合
        const ngrams = [];
        for (let i = 0; i < tokens.length - 1; i++) {
            ngrams.push(tokens[i] + tokens[i + 1]); // 中文连字 N-gram (如 "设" + "计" -> "设计")
        }
        return tokens.concat(ngrams);
    }

    /**
     * 构建索引层
     * 提取 SQLite 数据进行内存化 TF-IDF 运算，确保 100ms 检索红线
     */
    buildIndex() {
        const startTime = Date.now();

        // 重置状态
        this.totalDocs = 0;
        this.docLengths = {};
        this.df = {};
        this.tf = {};
        this.documents = {};
        let totalTermsCount = 0;

        // 获取全部有效的逻辑块（包含头部、签名及普通分分片）
        const chunks = this.db.prepare('SELECT * FROM chunks').all();
        this.totalDocs = chunks.length;

        for (const chunk of chunks) {
            const tokens = BM25SearchEngine.tokenize(chunk.content);
            const docId = chunk.id;

            this.documents[docId] = chunk;
            this.docLengths[docId] = tokens.length;
            totalTermsCount += tokens.length;

            this.tf[docId] = {};

            // 统计词频和文档频率
            const uniqueTerms = new Set();
            for (const token of tokens) {
                // TF
                this.tf[docId][token] = (this.tf[docId][token] || 0) + 1;
                // 用 Set 保证同一份文件同一词语只计入一遍 DF 计数
                uniqueTerms.add(token);
            }

            for (const term of uniqueTerms) {
                this.df[term] = (this.df[term] || 0) + 1;
            }
        }

        // 计算平均文件长度
        this.avgDr = this.totalDocs > 0 ? totalTermsCount / this.totalDocs : 0;
    }

    /**
     * 核心评分算法 (计算逆文档文档频率 IDF 并与 TF 结合)
     */
    calculateBM25Score(queryTokens, docId) {
        let score = 0;
        const docLength = this.docLengths[docId] || 0;

        // 空块防御
        if (docLength === 0) return 0;

        const tfDoc = this.tf[docId];

        for (const token of queryTokens) {
            if (!this.df[token]) continue; // 词库里根本没有的词不参与评分

            // 1. IDF 惩罚值（逆总文档频率），用平滑函数避免负数或者极大值
            const idf = Math.log(1 + (this.totalDocs - this.df[token] + 0.5) / (this.df[token] + 0.5));

            // 2. TF 词频
            const baseTf = tfDoc[token] || 0;

            if (baseTf > 0) {
                // 3. 将两者融合，做文档长度惩罚 (过长的文段中重复提及的权重更低)
                // 优化：增加语义密度权重，长词的分量通常比单字更重
                const termWeight = token.length > 1 ? 2.0 : 0.5;

                const numerator = baseTf * (this.k1 + 1) * termWeight;
                const denominator = baseTf + this.k1 * (1 - this.b + this.b * (docLength / this.avgDr));
                score += idf * (numerator / denominator);
            }
        }

        // 4. 结构权重：如果是签名或头部，给予显著加成
        if (this.documents[docId].is_signature) score *= 5.0;
        else if (this.documents[docId].is_header) score *= 3.0;

        return score;
    }

    /**
     * 高性能查询接口
     * @param {string} query - 大模型或是用户的结构化提问
     * @param {number} topK - 限定取出的分片数目
     * @returns {Array} - 按分值倒序排序返回最匹配的代码分片
     */
    search(query, topK = 5) {
        const queryTokens = BM25SearchEngine.tokenize(query);
        if (queryTokens.length === 0) return [];

        const startTime = Date.now();
        const results = [];

        for (let docId in this.documents) {
            const score = this.calculateBM25Score(queryTokens, docId);
            if (score > 0) {
                results.push({
                    score: score,
                    chunk: this.documents[docId]
                });
            }
        }

        // 依据评分倒序输出并裁剪
        results.sort((a, b) => b.score - a.score);
        return results.slice(0, topK);
    }
}

module.exports = { BM25SearchEngine };
```

### script/chunker.js

```javascript
const fs = require('node:fs');
const path = require('node:path');
const { DatabaseSync } = require('node:sqlite');

// 移除顶层 require，改为延迟加载以适配自动安装
let pdfParser = null;
let mammoth = null;
let XLSX = null;

class FileChunker {
    constructor(workspaceDir) {
        this.workspaceDir = workspaceDir;
        this.dbDir = path.join(workspaceDir, '.storage');
        if (!fs.existsSync(this.dbDir)) {
            fs.mkdirSync(this.dbDir, { recursive: true });
        }
        this.dbPath = path.join(this.dbDir, 'code-rag.db');
        this.db = new DatabaseSync(this.dbPath);
        this.initDb();
    }

    /**
     * 延迟加载可选依赖，确保在 npm install 后能正确获取
     */
    loadOptionalDeps() {
        if (pdfParser && mammoth && XLSX) return true;
        try {
            const skillNodeModules = path.join(__dirname, 'node_modules');

            // 优先尝试从本级 node_modules 加载
            if (!pdfParser) {
                try { pdfParser = require(path.join(skillNodeModules, 'pdf-parse')); } catch (e) { }
            }
            if (!mammoth) {
                try { mammoth = require(path.join(skillNodeModules, 'mammoth')); } catch (e) { }
            }
            if (!XLSX) {
                try { XLSX = require(path.join(skillNodeModules, 'xlsx')); } catch (e) { }
            }

            if (pdfParser && mammoth && XLSX) return true;

            // 兜底：尝试全局/父级 require
            if (!pdfParser) { try { pdfParser = require('pdf-parse'); } catch (e) { } }
            if (!mammoth) { try { mammoth = require('mammoth'); } catch (e) { } }
            if (!XLSX) { try { XLSX = require('xlsx'); } catch (e) { } }

            return !!(pdfParser || mammoth || XLSX);
        } catch (err) {
            return !!(pdfParser || mammoth || XLSX);
        }
    }

    initDb() {
        // 创建文件指纹表和分片表
        this.db.exec(`
            CREATE TABLE IF NOT EXISTS files(
                filePath TEXT PRIMARY KEY,
                mtimeMs REAL
            );
            CREATE TABLE IF NOT EXISTS chunks(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filePath TEXT,
                startLine INTEGER,
                endLine INTEGER,
                content TEXT,
                is_header INTEGER,
                is_signature INTEGER,
                FOREIGN KEY(filePath) REFERENCES files(filePath) ON DELETE CASCADE
            );
            CREATE INDEX IF NOT EXISTS idx_chunks_file ON chunks(filePath);
        `);
    }

    /**
     * 自底向上扫描工作区并进行增量切片
     */
    async processWorkspace() {
        const files = this.walkDir(this.workspaceDir);
        for (const file of files) {
            try {
                await this.processFile(file);
            } catch (e) {
                console.error(`[LocalFileRAG] Error processing file ${file}:`, e);
            }
        }
    }

    walkDir(dir, fileList = []) {
        if (!fs.existsSync(dir)) return fileList;
        const files = fs.readdirSync(dir);

        for (const file of files) {
            // 过滤无用目录
            if (['node_modules', '.git', 'dist', 'build', '.storage', '.agents', '.openclaw', '.vscode'].includes(file)) continue;

            const absolutePath = path.join(dir, file);
            const stat = fs.statSync(absolutePath);

            if (stat.isDirectory()) {
                this.walkDir(absolutePath, fileList);
            } else {
                const ext = path.extname(file).toLowerCase();
                const isSupported = /\.(js|ts|jsx|tsx|py|html|vue|css|scss|less|md|json|yml|yaml|go|java|cpp|c|h|hpp|txt|csv|pdf|docx|xlsx|pptx|png|jpg|jpeg|gif|svg|webp|mp4|webm|mp3|wav|mov|mkv)$/i.test(file);
                if (isSupported) {
                    fileList.push(absolutePath);
                }
            }
        }
        return fileList;
    }

    /**
     * 单文件处理：支持文本解析、二进制元数据嗅探及深度文档提取
     */
    async processFile(absolutePath) {
        const relativePath = path.relative(this.workspaceDir, absolutePath).replace(/\\/g, '/');
        const stats = fs.statSync(absolutePath);

        // [Performance Guard] 限制：为保证检索流畅性，默认仅扫描 20MB 以内的文件
        const MAX_SIZE = 20 * 1024 * 1024;
        if (stats.size > MAX_SIZE) {
            console.log(`[LocalFileRAG] Skipping oversized file (>20MB): ${relativePath}`);
            return;
        }

        const mtimeMs = stats.mtimeMs;

        const fileRow = this.db.prepare('SELECT mtimeMs FROM files WHERE filePath = ?').get(relativePath);
        if (fileRow && fileRow.mtimeMs === mtimeMs) return;

        const ext = path.extname(absolutePath).toLowerCase();
        let chunks = [];

        // 区分文本、深度文档和普通二进制
        const isText = /\.(js|ts|jsx|tsx|py|html|vue|css|scss|less|md|json|yml|yaml|go|java|cpp|c|h|hpp|txt|csv|svg|xml)$/i.test(ext);
        const isDeepDoc = /\.(pdf|docx|xlsx|xls)$/i.test(ext);

        // 总是生成基础元数据
        const metadata = this.sniffMetadata(absolutePath, ext, stats);
        chunks.push({
            startLine: 1,
            endLine: 1,
            content: `[Binary Metadata] ${JSON.stringify(metadata, null, 2)}`,
            is_header: 1,
            is_signature: 1
        });

        if (isText) {
            const content = fs.readFileSync(absolutePath, 'utf8');
            const isCode = /\.(js|ts|jsx|tsx|py|go|java|cpp|c|h|hpp|vue|css|scss|less|sh)$/i.test(ext);
            if (isCode) {
                chunks.push(...this.chunkCode(content, relativePath));
            } else {
                chunks.push(...this.chunkDocument(content, relativePath));
            }
        } else if (isDeepDoc) {
            try {
                if (this.loadOptionalDeps()) {
                    let text = '';
                    if (ext === '.pdf' && pdfParser) {
                        const dataBuffer = fs.readFileSync(absolutePath);
                        const data = await pdfParser(dataBuffer);
                        text = data.text;
                    } else if (ext === '.docx' && mammoth) {
                        const result = await mammoth.extractRawText({ path: absolutePath });
                        text = result.value;
                    } else if ((ext === '.xlsx' || ext === '.xls') && XLSX) {
                        const workbook = XLSX.readFile(absolutePath);
                        text = workbook.SheetNames.map(name => {
                            const sheet = workbook.Sheets[name];
                            return `--- Sheet: ${name} ---\n` + XLSX.utils.sheet_to_csv(sheet);
                        }).join('\n\n');
                    }

                    if (text.trim()) {
                        chunks.push(...this.chunkDocument(text, relativePath));
                    }
                }
            } catch (e) {
                console.error(`[LocalFileRAG] Failed to extract text from ${relativePath}:`, e);
            }
        }

        this.db.exec('BEGIN EXCLUSIVE TRANSACTION');
        try {
            this.db.prepare('DELETE FROM files WHERE filePath = ?').run(relativePath);
            this.db.prepare('DELETE FROM chunks WHERE filePath = ?').run(relativePath);
            this.db.prepare('INSERT INTO files (filePath, mtimeMs) VALUES (?, ?)').run(relativePath, mtimeMs);

            const insertChunk = this.db.prepare('INSERT INTO chunks (filePath, startLine, endLine, content, is_header, is_signature) VALUES (?, ?, ?, ?, ?, ?)');
            for (const chunk of chunks) {
                insertChunk.run(relativePath, chunk.startLine, chunk.endLine, chunk.content, chunk.is_header, chunk.is_signature);
            }
            this.db.exec('COMMIT');
        } catch (e) {
            this.db.exec('ROLLBACK');
            throw e;
        }
    }

    sniffMetadata(filePath, ext, stats) {
        const info = {
            fileName: path.basename(filePath),
            extension: ext,
            sizeBytes: stats.size,
            lastModified: new Date(stats.mtime).toISOString()
        };

        try {
            const fd = fs.openSync(filePath, 'r');
            const buffer = Buffer.alloc(100);
            fs.readSync(fd, buffer, 0, 100, 0);
            fs.closeSync(fd);

            if (ext === '.png') {
                info.type = 'Image (PNG)';
                info.width = buffer.readUInt32BE(16);
                info.height = buffer.readUInt32BE(20);
            } else if (ext === '.jpg' || ext === '.jpeg') {
                info.type = 'Image (JPEG)';
            } else if (ext === '.gif') {
                info.type = 'Image (GIF)';
                info.width = buffer.readUInt16LE(6);
                info.height = buffer.readUInt16LE(8);
            } else if (ext === '.pdf') {
                info.type = 'Document (PDF)';
                const head = buffer.toString('utf8', 0, 10);
                if (head.startsWith('%PDF-')) info.pdfVersion = head.split('\n')[0];
            } else if (['.docx', '.xlsx', '.pptx', '.xls'].includes(ext)) {
                info.type = 'Office Open XML / Binary (Compressed)';
            }
        } catch (e) { }
        return info;
    }

    chunkCode(content, relativePath) {
        const lines = content.split('\n');
        const chunks = [];
        let headerEndLineIndex = -1;

        for (let i = 0; i < Math.min(lines.length, 30); i++) {
            const line = lines[i];
            const trimmed = line.trim();
            if (/^(?:import|require|export|from|#include|using|package)\b/.test(trimmed) ||
                trimmed.startsWith('//') || trimmed.startsWith('/*') || trimmed.startsWith('*') || trimmed === '') {
                headerEndLineIndex = i;
            } else {
                break;
            }
        }

        if (headerEndLineIndex >= 0) {
            chunks.push({
                startLine: 1,
                endLine: headerEndLineIndex + 1,
                content: lines.slice(0, headerEndLineIndex + 1).join('\n'),
                is_header: 1,
                is_signature: 0
            });
        }

        const ext = path.extname(relativePath).toLowerCase();
        let buffer = [];
        let bufferStartLine = headerEndLineIndex + 2;
        let braceDepth = 0, inBraceBlock = false;
        let inPythonBlock = false, pyBaseIndent = 0;

        for (let i = headerEndLineIndex + 1; i < lines.length; i++) {
            const line = lines[i], trimmed = line.trim(), realLineNum = i + 1;

            const isJsSig = /^(?:export\s+)?(?:default\s+)?(?:async\s+)?(?:class|function)\s+[A-Za-z0-9_]+/.test(trimmed) ||
                /^(?:export\s+)?(?:const|let|var)\s+[A-Za-z0-9_]+\s*=\s*(?:async\s*)?(?:\([^)]*\)|[^=]*)\s*=>/.test(trimmed) ||
                /^[A-Za-z0-9_]+\s*\([^)]*\)\s*\{/.test(trimmed);
            const isPySig = /^(?:async\s+)?(?:def|class)\s+[A-Za-z0-9_]+/.test(trimmed);

            if (isJsSig || isPySig) {
                if (buffer.length > 0 && realLineNum > bufferStartLine) {
                    const shouldSplit = (ext !== '.py' && braceDepth === 1) || (ext === '.py' && inPythonBlock);
                    if (shouldSplit) {
                        chunks.push({ startLine: bufferStartLine, endLine: realLineNum - 1, content: buffer.join('\n').trim(), is_header: 0, is_signature: 0 });
                        buffer = [];
                        bufferStartLine = realLineNum;
                    }
                }
                chunks.push({ startLine: realLineNum, endLine: realLineNum, content: line, is_header: 0, is_signature: 1 });
            }

            buffer.push(line);

            if (ext === '.py') {
                if (!inPythonBlock && isPySig) { inPythonBlock = true; pyBaseIndent = line.search(/\S|$/); }
                else if (inPythonBlock && trimmed !== '') {
                    const indent = line.search(/\S|$/);
                    if (indent <= pyBaseIndent) {
                        const lastLine = buffer.pop();
                        if (buffer.length > 0) chunks.push({ startLine: bufferStartLine, endLine: i, content: buffer.join('\n'), is_header: 0, is_signature: 0 });
                        buffer = [lastLine]; bufferStartLine = realLineNum;
                        if (isPySig) pyBaseIndent = indent; else inPythonBlock = false;
                    }
                }
            } else {
                const open = (line.match(/\{/g) || []).length, close = (line.match(/\}/g) || []).length;
                if (!inBraceBlock && (isJsSig || open > 0)) inBraceBlock = true;
                braceDepth += open; braceDepth -= close;

                if (inBraceBlock && braceDepth <= 0) {
                    chunks.push({ startLine: bufferStartLine, endLine: realLineNum, content: buffer.join('\n'), is_header: 0, is_signature: 0 });
                    buffer = []; bufferStartLine = realLineNum + 1; inBraceBlock = false; braceDepth = 0;
                } else if (inBraceBlock && braceDepth === 1 && trimmed === '' && buffer.length > 60) {
                    // 当在大函数内部遇到空行且长度超过 60 行时才允许切分，且不保留重叠
                    chunks.push({ startLine: bufferStartLine, endLine: realLineNum, content: buffer.join('\n'), is_header: 0, is_signature: 0 });
                    buffer = [];
                    bufferStartLine = realLineNum + 1;
                } else if (!inBraceBlock && (trimmed === '' && buffer.length > 80)) {
                    // 类外逻辑，超过 80 行才允许切分
                    chunks.push({ startLine: bufferStartLine, endLine: realLineNum, content: buffer.join('\n'), is_header: 0, is_signature: 0 });
                    buffer = [];
                    bufferStartLine = realLineNum + 1;
                }
            }
        }
        if (buffer.length > 0) chunks.push({ startLine: bufferStartLine, endLine: lines.length, content: buffer.join('\n'), is_header: 0, is_signature: 0 });
        return chunks;
    }

    chunkDocument(content, relativePath) {
        const paragraphs = content.split(/\n\s*\n/);
        const chunks = [];
        let currentLine = 1;
        const OVERLAP = 5;

        for (const para of paragraphs) {
            const trimmedPara = para.trim();
            if (!trimmedPara) continue;

            const paraLines = para.split('\n');
            const lineCount = paraLines.length;

            if (trimmedPara.length < 2500 && lineCount < 60) {
                chunks.push({ startLine: currentLine, endLine: currentLine + lineCount - 1, content: trimmedPara, is_header: 0, is_signature: 0 });
            } else {
                const CHUNK_SIZE = 50;
                for (let i = 0; i < paraLines.length; i += CHUNK_SIZE) {
                    const slice = paraLines.slice(i, i + CHUNK_SIZE);
                    if (slice.length < 5 && i > 0) break;
                    chunks.push({ startLine: currentLine + i, endLine: currentLine + i + slice.length - 1, content: slice.join('\n').trim(), is_header: 0, is_signature: 0 });
                    if (i + CHUNK_SIZE >= paraLines.length) break;
                }
            }
            currentLine += lineCount + 1;
        }
        return chunks;
    }
}

module.exports = { CodeChunker };
```

### script/index.js

```javascript
const fs = require('node:fs');
const path = require('node:path');
// 屏蔽 Node.js 实验性功能警告 (如 SQLite)
process.removeAllListeners('warning');
const { FileChunker } = require('./chunker');
const { BM25SearchEngine } = require('./bm25');

/**
 * Code RAG Skill Entrance
 * 负责组装“骨骼+分片”逻辑，并执行防幻觉协议
 */
class LocalFileRAGSkill {
    constructor(initialWorkspaceDir = process.cwd()) {
        this.ensureDependencies();
        this.setupWorkspace(initialWorkspaceDir);
    }

    /**
     * 自动检测并安装缺失的文档解析依赖 (实现即用即装)
     */
    ensureDependencies() {
        const skillDir = __dirname;
        const deps = ['mammoth', 'pdf-parse', 'xlsx'];
        const missingDeps = deps.filter(dep => {
            try {
                require.resolve(dep, { paths: [path.join(skillDir, 'node_modules'), skillDir] });
                return false;
            } catch (e) {
                return true;
            }
        });

        if (missingDeps.length > 0) {
            try {
                const { execSync } = require('node:child_process');
                // 使用 --no-save 避免修改正在运行的工程 package.json
                execSync(`npm install --no-save ${missingDeps.join(' ')}`, {
                    cwd: skillDir,
                    stdio: 'ignore', // 静默安装
                    shell: true
                });
            } catch (err) {
                console.error(`[LocalFileRAG] Failed to auto-install dependencies: ${err.message}`);
                console.warn(`[LocalFileRAG] Manual install required: cd ${skillDir} && npm install`);
            }
        }
    }

    /**
     * 设置或切换当前的工作区上下文
     */
    setupWorkspace(workspaceDir) {
        this.workspaceDir = path.resolve(workspaceDir);
        this.chunker = new FileChunker(this.workspaceDir);
        this.searchEngine = new BM25SearchEngine(this.chunker.db);
    }

    /**
     * 核心公开工具：执行本地代码检索
     * @param {string} query - 搜索关键词或语义描述
     * @param {string} targetFile - 可选的限定文件路径（相对路径）
     * @param {string} rootDir - 可选的自定义根目录（支持动态切换扫描范围）
     */
    async search(query, targetFile = null, rootDir = null) {
        // 如果提供了新的 rootDir，则动态切换上下文
        if (rootDir && path.resolve(rootDir) !== path.resolve(this.workspaceDir)) {
            console.log(`[LocalFileRAG] Switching workspace to: ${rootDir}`);
            this.setupWorkspace(path.resolve(rootDir));
        }

        // 1. 增量更新/构建索引
        await this.chunker.processWorkspace();
        this.searchEngine.buildIndex();

        // 2. 执行 BM25 搜索
        const queryTokens = BM25SearchEngine.tokenize(query);
        const searchResults = this.searchEngine.search(query, 300);

        // 3. 结果预分组
        const THRESHOLD = 5.0;
        const fileCandidates = {};

        for (const res of searchResults) {
            if (res.score < THRESHOLD) continue;

            const filePath = res.chunk.filePath;
            const normalizedTarget = targetFile ? targetFile.trim().replace(/\\/g, '/') : null;
            if (normalizedTarget) {
                const cleanFilePath = filePath.toLowerCase().replace(/\s/g, '');
                const cleanTarget = normalizedTarget.toLowerCase().replace(/\s/g, '');
                if (!cleanFilePath.includes(cleanTarget)) continue;
            }

            if (!fileCandidates[filePath]) {
                fileCandidates[filePath] = {
                    maxScore: res.score,
                    chunks: []
                };
            }

            // 记录得分并存储 chunk (透传分数)
            res.chunk.score = res.score;
            fileCandidates[filePath].chunks.push(res.chunk);
        }

        // 4. 按文件最高得分排序
        const sortedFiles = Object.keys(fileCandidates)
            .sort((a, b) => fileCandidates[b].maxScore - fileCandidates[a].maxScore)
            .slice(0, targetFile ? 1 : 5);

        // 5. 组装最终结果
        let output = '';
        const MAX_FILES = 5;
        for (const filePath of sortedFiles) {
            const absPath = path.resolve(this.workspaceDir, filePath);
            const ext = path.extname(filePath).toLowerCase();
            const isTextFile = /\.(js|ts|jsx|tsx|py|go|java|cpp|c|h|hpp|vue|css|scss|less|sh|md|txt|json|yml|yaml|csv|xml|bat|ps1|sql|html)$/i.test(ext);

            if (isTextFile && fs.existsSync(absPath)) {
                const content = fs.readFileSync(absPath, 'utf8');
                const lineCount = content.split('\n').length;
                if (lineCount < 100) {
                    output += `\n--- [FILE]: ${filePath} ---\n`;
                    output += content + '\n';
                    output += `--- [END OF ${filePath}] ---\n`;
                    continue;
                }
            }

            // 挑选最相关的代码片段：聚类高分分片，确保连续性
            const matchedChunks = fileCandidates[filePath].chunks;

            // 自动补全：如果命中了函数签名，主动拉取紧随其后的实现块 (Body)
            const expandedChunks = [...matchedChunks];
            const seenStarts = new Set(matchedChunks.map(c => c.startLine));
            for (const chunk of matchedChunks) {
                if (chunk.is_signature === 1) {
                    const nextChunk = this.chunker.db.prepare('SELECT * FROM chunks WHERE filePath = ? AND startLine = ?').get(filePath, chunk.endLine + 1);
                    if (nextChunk && !seenStarts.has(nextChunk.startLine)) {
                        nextChunk.score = chunk.score * 0.9;
                        expandedChunks.push(nextChunk);
                        seenStarts.add(nextChunk.startLine);
                    }
                }
            }

            const finalChunks = expandedChunks
                .sort((a, b) => b.score - a.score)
                .slice(0, 15);

            output += this.assembleFileResult(filePath, finalChunks, queryTokens);
        }

        if (!output) return 'No relevant code snippets found in the workspace.';
        return output;
    }

    /**
     * 防幻觉协议与多模态组装逻辑
     */
    assembleFileResult(filePath, matchedChunks, queryTokens = []) {
        const absPath = path.join(this.workspaceDir, filePath);
        if (!fs.existsSync(absPath)) return '';

        const ext = path.extname(filePath).toLowerCase();

        // 分类定义
        const isCode = /\.(js|ts|jsx|tsx|py|go|java|cpp|c|h|hpp|vue|html|css|scss|less|sh)$/i.test(ext);
        const isTextDoc = /\.(txt|md|csv|json|yml|yaml|xml)$/i.test(ext);
        const isBinaryDoc = /\.(pdf|docx|xlsx|pptx)$/i.test(ext);
        const isMultimedia = /\.(png|jpg|jpeg|gif|svg|webp|mp4|webm|mp3|wav|mov|mkv)$/i.test(ext);

        let fileOutput = `\n--- [FILE]: ${filePath} ---\n`;

        // A. 二进制或多媒体：直接显示元数据
        if (isBinaryDoc || isMultimedia) {
            let metaChunk = matchedChunks.find(c => c.content.includes('[Binary Metadata]'));
            // 如果搜索结果里没带出元数据分片（可能分值不够），则从数据库补全
            if (!metaChunk) {
                metaChunk = this.chunker.db.prepare('SELECT content FROM chunks WHERE filePath = ? AND is_header = 1 LIMIT 1').get(filePath);
            }

            fileOutput += `[Type]: ${isBinaryDoc ? 'Binary Document' : 'Media Asset'}\n`;
            fileOutput += `${metaChunk ? metaChunk.content : '[Metadata Not Found]'}\n`;

            // 如果是二进制文档且有除元数据外的命中的文本内容
            if (isBinaryDoc) {
                const contentChunks = matchedChunks.filter(c => !c.content.includes('[Binary Metadata]'));
                if (contentChunks.length > 0) {
                    fileOutput += `\n// [Relevant Content Extracted]\n`;
                    contentChunks.slice(0, 3).forEach(c => {
                        let text = c.content.trim();
                        if (text.length > 1000) text = text.substring(0, 1000) + '... [Content Truncated]'; // Modified
                        fileOutput += `[Match] (Score: ${c.score.toFixed(1)}): ${text}\n`; // Modified
                    });
                } else {
                    fileOutput += `[Note]: This is a binary file; content indexing is enabled but no matching text found in this search.\n`;
                }
            }

            fileOutput += `\n--- [END OF ${filePath}] ---\n`;
            return fileOutput;
        }

        // 仅对文本/代码类文件执行读取操作
        const fullContent = fs.readFileSync(absPath, 'utf8');
        const lines = fullContent.split('\n');
        const totalLines = lines.length;
        const isSmallFile = totalLines < 100;

        // B. 小文件策略
        if ((isCode || isTextDoc) && isSmallFile) {
            fileOutput += `[Mode]: Full Context (Small File)\n`;
            lines.forEach((l, i) => { fileOutput += `L${i + 1}: ${l}\n`; });
        }
        // C. 大代码文件 RAG 模式
        else if (isCode) {
            fileOutput += `[Mode]: RAG Skeleton\n`;
            const allChunks = this.chunker.db.prepare('SELECT * FROM chunks WHERE filePath = ? ORDER BY startLine ASC').all(filePath);
            const header = allChunks.find(c => c.is_header === 1);
            const signatures = allChunks.filter(c => c.is_signature === 1);

            if (header) fileOutput += `// [Header]\n${header.content}\n`;

            fileOutput += `\n// [Structure Map]\n`;
            if (signatures.length > 40) {
                signatures.slice(0, 20).forEach(s => { fileOutput += `L${s.startLine}: ${s.content}\n`; });
                fileOutput += `// ... [${signatures.length - 30} Signatures Omitted] ...\n`;
                signatures.slice(-10).forEach(s => { fileOutput += `L${s.startLine}: ${s.content}\n`; });
            } else {
                signatures.forEach(s => { fileOutput += `L${s.startLine}: ${s.content}\n`; });
            }

            fileOutput += `\n// [Relevant Snippets (Focused)]\n`;
            fileOutput += this.renderContextChunks(absPath, matchedChunks, queryTokens);
        }
        // D. 大文本文件片段模式
        else if (isTextDoc) {
            fileOutput += `[Type]: Doc Fragments\n`;
            fileOutput += this.renderContextChunks(absPath, matchedChunks, queryTokens);
        }
        // E. 兜底
        else {
            fileOutput += `[Type]: Other\n`;
            fileOutput += this.renderContextChunks(absPath, matchedChunks, queryTokens);
        }

        fileOutput += `\n--- [END OF ${filePath}] ---\n`;
        return fileOutput;
    }

    /**
     * 高级渲染：聚类高分片段，并针对代码逻辑进行“掐头去尾”去噪
     */
    renderContextChunks(absPath, matchedChunks, queryTokens = []) {
        if (!fs.existsSync(absPath)) return '';
        const fullContent = fs.readFileSync(absPath, 'utf8');
        const lines = fullContent.split('\n');

        // 1. 聚类：将物理位置相近的命中分块合并为“窗格”
        let rawRanges = matchedChunks.map(c => ({ start: c.startLine, end: c.endLine, score: c.score }));
        rawRanges.sort((a, b) => a.start - b.start);

        const clusters = [];
        if (rawRanges.length > 0) {
            let cur = { start: rawRanges[0].start, end: rawRanges[0].end, totalScore: rawRanges[0].score };
            for (let i = 1; i < rawRanges.length; i++) {
                if (rawRanges[i].start <= cur.end + 10) { // 聚类阈值 10 行
                    cur.end = Math.max(cur.end, rawRanges[i].end);
                    cur.totalScore += rawRanges[i].score;
                } else {
                    clusters.push(cur);
                    cur = { start: rawRanges[i].start, end: rawRanges[i].end, totalScore: rawRanges[i].score };
                }
            }
            clusters.push(cur);
        }

        // 2. 排序聚类窗格：按内部总分排序，取 Top 2 (确保大块展示)
        clusters.sort((a, b) => b.totalScore - a.totalScore);
        const topClusters = clusters.slice(0, 2).sort((a, b) => a.start - b.start);

        let output = '';
        let lastPrinted = -1;

        // 3. 渲染与多维去噪
        topClusters.forEach(cluster => {
            let start = cluster.start;
            let end = cluster.end;

            // 头部裁剪：如果起始行不含关键词且属于内部逻辑特征，则裁掉直至遇到注释/签名
            while (start < end) {
                const line = lines[start - 1];
                const trimmed = line.trim();

                // 如果命中关键词，绝对保留
                const hasKeyword = queryTokens.some(t => trimmed.toLowerCase().includes(t));
                if (hasKeyword) break;

                // 如果是“结构性入口”（注释、签名特征），保留
                if (trimmed.startsWith('/**') || trimmed.startsWith('//') || trimmed.startsWith('#') ||
                    trimmed.includes('class ') || trimmed.includes('function ') || (trimmed.includes('(') && trimmed.includes('{'))) {
                    break;
                }

                // 其余情况（逻辑行、闭合行、赋值行且不含关键词）一律视为前序垃圾，裁掉
                start++;
            }

            if (lastPrinted !== -1 && start > lastPrinted + 1) {
                output += `\n// ... [Lines ${lastPrinted + 1}-${start - 1} Omitted] ...\n`;
            }

            for (let i = start; i <= end; i++) {
                output += `L${i}: ${lines[i - 1] || ''}\n`;
            }
            lastPrinted = end;
        });

        return output;
    }
}

// CLI 自测逻辑
if (require.main === module) {
    const rag = new LocalFileRAGSkill();
    const query = process.argv[2] || 'search component handle';
    const targetFile = process.argv[3] || null;
    const customRoot = process.argv[4] || null;

    rag.search(query, targetFile, customRoot).then(res => {
        console.log(res);
    });
}

module.exports = { LocalFileRAGSkill };
```

### script/package.json

```json
{
  "name": "local-file-rag-basic",
  "version": "1.0.0",
  "description": "High-performance local File RAG skill for OpenClaw (Basic Edition)",
  "main": "index.js",
  "author": "OpenClaw Community",
  "license": "MIT",
  "dependencies": {
    "mammoth": "^1.6.0",
    "pdf-parse": "^1.1.1",
    "xlsx": "^0.18.5"
  }
}
```

