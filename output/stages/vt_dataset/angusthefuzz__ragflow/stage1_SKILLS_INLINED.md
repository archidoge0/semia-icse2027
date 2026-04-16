---
name: ragflow
description: Universal Ragflow API client for RAG operations. Create datasets, upload documents, run chat queries against knowledge bases. Self-hosted RAG platform integration.
version: 1.0.2
author: Ania
env:
  RAGFLOW_URL:
    description: Ragflow instance URL (e.g., https://rag.example.com)
    required: true
  RAGFLOW_API_KEY:
    description: Ragflow API key (use least-privilege key, can manage datasets/upload files)
    required: true
metadata:
  clawdbot:
    emoji: "📚"
    requires:
      bins: ["node"]
---

# Ragflow API Client

Universal client for Ragflow — self-hosted RAG (Retrieval-Augmented Generation) platform.

## Features

- **Dataset management** — Create, list, delete knowledge bases
- **Document upload** — Upload files or text content
- **Chat queries** — Run RAG queries against datasets
- **Chunk management** — Trigger parsing, list chunks

## Usage

```bash
# List datasets
node {baseDir}/scripts/ragflow.js datasets

# Create dataset
node {baseDir}/scripts/ragflow.js create-dataset --name "My Knowledge Base"

# Upload document
node {baseDir}/scripts/ragflow.js upload --dataset DATASET_ID --file article.md

# Chat query
node {baseDir}/scripts/ragflow.js chat --dataset DATASET_ID --query "What is stroke?"

# List documents in dataset
node {baseDir}/scripts/ragflow.js documents --dataset DATASET_ID
```

## Configuration

Set environment variables in your `.env`:

```bash
RAGFLOW_URL=https://your-ragflow-instance.com
RAGFLOW_API_KEY=your-api-key
```

## API

This skill wraps Ragflow's REST API:

- `GET /api/v1/datasets` — List datasets
- `POST /api/v1/datasets` — Create dataset
- `DELETE /api/v1/datasets/{id}` — Delete dataset
- `POST /api/v1/datasets/{id}/documents` — Upload document
- `POST /api/v1/datasets/{id}/chunks` — Trigger parsing
- `POST /api/v1/datasets/{id}/retrieval` — RAG query

Full API docs: https://ragflow.io/docs

## Examples

```javascript
// Programmatic usage
const ragflow = require('{baseDir}/lib/api.js');

// Upload and parse
await ragflow.uploadDocument(datasetId, './article.md', { filename: 'article.md' });
await ragflow.triggerParsing(datasetId, [documentId]);

// Query
const answer = await ragflow.chat(datasetId, 'What are the stroke guidelines?');
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "angusthefuzz",
  "slug": "ragflow",
  "displayName": "Ragflow API Client",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771096932347,
    "commit": "https://github.com/openclaw/skills/commit/bd7e5686a27f63aae1c5955927c20a9fcf68e6b0"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1771095603813,
      "commit": "https://github.com/openclaw/skills/commit/806bc813de52ed34938666eb7f56a2cd32dd889c"
    }
  ]
}
```

### lib/api.js

```javascript
/**
 * Ragflow API Client
 * Universal wrapper for Ragflow REST API
 * 
 * Required env vars: RAGFLOW_URL, RAGFLOW_API_KEY
 */

const fs = require('fs');
const https = require('https');
const http = require('http');
const path = require('path');

const RAGFLOW_URL = process.env.RAGFLOW_URL;
const RAGFLOW_API_KEY = process.env.RAGFLOW_API_KEY;

/**
 * Make HTTP request to Ragflow API
 */
async function request(method, apiPath, body = null) {
  return new Promise((resolve, reject) => {
    if (!RAGFLOW_URL || !RAGFLOW_API_KEY) {
      reject(new Error('RAGFLOW_URL and RAGFLOW_API_KEY must be set'));
      return;
    }
    
    const url = new URL(RAGFLOW_URL);
    const client = url.protocol === 'https:' ? https : http;
    
    const options = {
      hostname: url.hostname,
      port: url.port || (url.protocol === 'https:' ? 443 : 80),
      path: `/api/v1${apiPath}`,
      method,
      headers: {
        'Authorization': `Bearer ${RAGFLOW_API_KEY}`,
      }
    };
    
    let requestBody = null;
    if (body) {
      requestBody = JSON.stringify(body);
      options.headers['Content-Type'] = 'application/json';
      options.headers['Content-Length'] = Buffer.byteLength(requestBody);
    }
    
    const req = client.request(options, (res) => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => {
        try {
          const parsed = JSON.parse(data);
          if (res.statusCode >= 200 && res.statusCode < 300) {
            resolve(parsed);
          } else {
            reject(new Error(`HTTP ${res.statusCode}: ${data}`));
          }
        } catch (e) {
          reject(e);
        }
      });
    });
    
    req.on('error', reject);
    if (requestBody) req.write(requestBody);
    req.end();
  });
}

/**
 * List all datasets
 */
async function listDatasets() {
  return request('GET', '/datasets');
}

/**
 * Create a new dataset
 * @param {string} name - Dataset name
 * @param {Object} options - Optional settings (chunk_method, etc.)
 */
async function createDataset(name, options = {}) {
  return request('POST', '/datasets', { name, ...options });
}

/**
 * Delete a dataset
 * @param {string} datasetId
 */
async function deleteDataset(datasetId) {
  return request('DELETE', `/datasets/${datasetId}`);
}

/**
 * List documents in a dataset
 * @param {string} datasetId
 */
async function listDocuments(datasetId) {
  return request('GET', `/datasets/${datasetId}/documents`);
}

/**
 * Upload file to dataset
 * @param {string} datasetId
 * @param {string} filePath - Path to file
 * @param {Object} options - { filename: string }
 */
async function uploadDocument(datasetId, filePath, options = {}) {
  return new Promise((resolve, reject) => {
    if (!RAGFLOW_URL || !RAGFLOW_API_KEY) {
      reject(new Error('RAGFLOW_URL and RAGFLOW_API_KEY must be set'));
      return;
    }
    
    const boundary = '----FormBoundary' + Date.now();
    const fileContent = fs.readFileSync(filePath);
    const filename = options.filename || path.basename(filePath);
    
    const body = [
      `--${boundary}`,
      `Content-Disposition: form-data; name="file"; filename="${filename}"`,
      'Content-Type: application/octet-stream',
      '',
      fileContent.toString(),
      `--${boundary}--`
    ].join('\r\n');
    
    const url = new URL(RAGFLOW_URL);
    const client = url.protocol === 'https:' ? https : http;
    
    const req = client.request({
      hostname: url.hostname,
      port: url.port || (url.protocol === 'https:' ? 443 : 80),
      path: `/api/v1/datasets/${datasetId}/documents`,
      method: 'POST',
      headers: {
        'Content-Type': `multipart/form-data; boundary=${boundary}`,
        'Authorization': `Bearer ${RAGFLOW_API_KEY}`,
        'Content-Length': Buffer.byteLength(body)
      }
    }, (res) => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => {
        if (res.statusCode >= 200 && res.statusCode < 300) {
          try {
            resolve(JSON.parse(data));
          } catch (e) {
            reject(e);
          }
        } else {
          reject(new Error(`HTTP ${res.statusCode}: ${data}`));
        }
      });
    });
    
    req.on('error', reject);
    req.write(body);
    req.end();
  });
}

/**
 * Trigger document parsing
 * @param {string} datasetId
 * @param {string[]} documentIds
 */
async function triggerParsing(datasetId, documentIds) {
  return request('POST', `/datasets/${datasetId}/chunks`, { document_ids: documentIds });
}

/**
 * Chat query against dataset (RAG)
 * @param {string} datasetId
 * @param {string} question
 * @param {Object} options - { top_k, similarity_threshold }
 */
async function chat(datasetId, question, options = {}) {
  return request('POST', `/datasets/${datasetId}/retrieval`, {
    question,
    top_k: options.top_k || 10,
    similarity_threshold: options.similarity_threshold || 0.1,
  });
}

/**
 * Helper: Upload and parse in one step
 * @param {string} datasetId
 * @param {string} filePath
 * @param {Object} options
 * @returns {Promise<{documentId: string}>}
 */
async function uploadAndParse(datasetId, filePath, options = {}) {
  const result = await uploadDocument(datasetId, filePath, options);
  const documentId = result.data?.[0]?.id;
  if (documentId) {
    await triggerParsing(datasetId, [documentId]);
  }
  return { documentId, ...result };
}

module.exports = {
  listDatasets,
  createDataset,
  deleteDataset,
  listDocuments,
  uploadDocument,
  triggerParsing,
  chat,
  uploadAndParse,
};
```

### scripts/ragflow.js

```javascript
#!/usr/bin/env node
/**
 * Ragflow CLI
 * Universal command-line client for Ragflow API
 */

const fs = require('fs');
const path = require('path');
const ragflow = require('../lib/api.js');

// ANSI colors
const c = {
  green: '\x1b[32m',
  red: '\x1b[31m',
  yellow: '\x1b[33m',
  cyan: '\x1b[36m',
  dim: '\x1b[2m',
  reset: '\x1b[0m',
};

function log(msg, color = 'reset') {
  console.log(`${c[color]}${msg}${c.reset}`);
}

function error(msg) {
  console.error(`${c.red}Error: ${msg}${c.reset}`);
  process.exit(1);
}

function printUsage() {
  console.log(`
${c.cyan}Ragflow CLI${c.reset} - Universal Ragflow API client

${c.yellow}Usage:${c.reset}
  node ragflow.js <command> [options]

${c.yellow}Commands:${c.reset}
  datasets                List all datasets
  create-dataset          Create a new dataset
  delete-dataset          Delete a dataset
  documents               List documents in a dataset
  upload                  Upload a document to a dataset
  parse                   Trigger parsing for documents
  chat                    Run a RAG query against a dataset

${c.yellow}Options:${c.reset}
  --name <name>           Dataset name (for create-dataset)
  --dataset <id>          Dataset ID
  --file <path>           File path (for upload)
  --query <text>          Query text (for chat)
  --top-k <n>             Number of chunks to retrieve (default: 10)
  --doc-ids <ids>         Comma-separated document IDs (for parse)

${c.yellow}Examples:${c.reset}
  node ragflow.js datasets
  node ragflow.js create-dataset --name "My Knowledge Base"
  node ragflow.js upload --dataset DATASET_ID --file article.pdf
  node ragflow.js parse --dataset DATASET_ID --doc-ids DOC_ID1,DOC_ID2
  node ragflow.js chat --dataset DATASET_ID --query "What is stroke?"
`);
}

function parseArgs(args) {
  const result = { _: [] };
  let current = null;
  
  for (const arg of args) {
    if (arg.startsWith('--')) {
      current = arg.slice(2);
      result[current] = true;
    } else if (current) {
      result[current] = arg;
      current = null;
    } else {
      result._.push(arg);
    }
  }
  
  return result;
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  const command = args._[0];
  
  if (!command || command === 'help' || command === '--help') {
    printUsage();
    process.exit(0);
  }
  
  try {
    switch (command) {
      case 'datasets':
      case 'list':
        await cmdDatasets();
        break;
        
      case 'create-dataset':
        if (!args.name) error('--name required');
        await cmdCreateDataset(args.name);
        break;
        
      case 'delete-dataset':
        if (!args.dataset) error('--dataset required');
        await cmdDeleteDataset(args.dataset);
        break;
        
      case 'documents':
      case 'docs':
        if (!args.dataset) error('--dataset required');
        await cmdDocuments(args.dataset);
        break;
        
      case 'upload':
        if (!args.dataset) error('--dataset required');
        if (!args.file) error('--file required');
        await cmdUpload(args.dataset, args.file);
        break;
        
      case 'parse':
        if (!args.dataset) error('--dataset required');
        if (!args['doc-ids']) error('--doc-ids required');
        await cmdParse(args.dataset, args['doc-ids'].split(','));
        break;
        
      case 'chat':
      case 'query':
        if (!args.dataset) error('--dataset required');
        if (!args.query) error('--query required');
        await cmdChat(args.dataset, args.query, args['top-k']);
        break;
        
      default:
        error(`Unknown command: ${command}`);
    }
  } catch (e) {
    error(e.message);
  }
}

async function cmdDatasets() {
  const result = await ragflow.listDatasets();
  const datasets = result.data || [];
  
  if (datasets.length === 0) {
    log('No datasets found', 'yellow');
    return;
  }
  
  log(`\n${c.green}Datasets (${datasets.length}):${c.reset}\n`);
  for (const ds of datasets) {
    console.log(`  ${c.cyan}${ds.id}${c.reset}  ${ds.name}`);
    console.log(`    ${c.dim}Chunks: ${ds.chunk_count || 0} | Docs: ${ds.document_count || 0}${c.reset}`);
  }
  console.log();
}

async function cmdCreateDataset(name) {
  const result = await ragflow.createDataset(name);
  log(`Created dataset: ${result.data?.id || result.id}`, 'green');
}

async function cmdDeleteDataset(datasetId) {
  await ragflow.deleteDataset(datasetId);
  log(`Deleted dataset: ${datasetId}`, 'green');
}

async function cmdDocuments(datasetId) {
  const result = await ragflow.listDocuments(datasetId);
  const docs = result.data || [];
  
  if (docs.length === 0) {
    log('No documents in dataset', 'yellow');
    return;
  }
  
  log(`\n${c.green}Documents (${docs.length}):${c.reset}\n`);
  for (const doc of docs) {
    console.log(`  ${c.cyan}${doc.id}${c.reset}  ${doc.name}`);
    console.log(`    ${c.dim}Status: ${doc.status || 'unknown'} | Chunks: ${doc.chunk_count || 0}${c.reset}`);
  }
  console.log();
}

async function cmdUpload(datasetId, filePath) {
  if (!fs.existsSync(filePath)) {
    error(`File not found: ${filePath}`);
  }
  
  log(`Uploading ${path.basename(filePath)}...`, 'cyan');
  const result = await ragflow.uploadDocument(datasetId, filePath);
  const docId = result.data?.[0]?.id;
  log(`Uploaded: ${docId}`, 'green');
}

async function cmdParse(datasetId, docIds) {
  log(`Triggering parsing for ${docIds.length} document(s)...`, 'cyan');
  await ragflow.triggerParsing(datasetId, docIds);
  log('Parsing started', 'green');
}

async function cmdChat(datasetId, query, topK = 10) {
  log(`\n${c.cyan}Query:${c.reset} ${query}\n`, 'cyan');
  
  const result = await ragflow.chat(datasetId, query, { top_k: parseInt(topK) });
  
  if (result.data) {
    // Show answer if available
    if (result.data.answer) {
      log(result.data.answer, 'green');
    }
    
    // Show sources
    const chunks = result.data.chunks || result.data || [];
    if (Array.isArray(chunks) && chunks.length > 0) {
      console.log(`\n${c.dim}--- Sources (${chunks.length}) ---${c.reset}`);
      for (const chunk of chunks.slice(0, 5)) {
        console.log(`\n${c.yellow}[${chunk.document_name || 'unknown'}]${c.reset}`);
        const content = chunk.content || chunk.text || '';
        console.log(content.substring(0, 300) + (content.length > 300 ? '...' : ''));
      }
    }
  }
  console.log();
}

main();
```

