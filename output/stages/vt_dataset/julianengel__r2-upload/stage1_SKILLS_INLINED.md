---
name: Send Me My Files - R2 upload with short lived signed urls
description: Upload files to Cloudflare R2, AWS S3, or any S3-compatible storage and generate secure presigned download links with configurable expiration.
summary: TypeScript-based MCP skill for uploading files to cloud storage (R2, S3, MinIO) with secure, temporary download links. Features multi-bucket support, interactive onboarding, and 5-minute default expiration.
---

# Send Me My Files - R2 Upload with Short Lived Signed URLs

Upload files to Cloudflare R2 or any S3-compatible storage and generate presigned download links.

## Features

- Upload files to R2/S3 buckets
- Generate presigned download URLs (configurable expiration)
- Support for any S3-compatible storage (R2, AWS S3, MinIO, etc.)
- Multiple bucket configurations
- Automatic content-type detection

## Configuration

Create `~/.r2-upload.yml` (or set `R2_UPLOAD_CONFIG` env var):

```yaml
# Default bucket (used when no bucket specified)
default: my-bucket

# Bucket configurations
buckets:
  my-bucket:
    endpoint: https://abc123.r2.cloudflarestorage.com
    access_key_id: your_access_key
    secret_access_key: your_secret_key
    bucket_name: my-bucket
    public_url: https://files.example.com  # Optional: custom domain
    region: auto  # For R2, use "auto"
    
  # Additional buckets
  personal:
    endpoint: https://xyz789.r2.cloudflarestorage.com
    access_key_id: ...
    secret_access_key: ...
    bucket_name: personal-files
    region: auto
```

### Cloudflare R2 Setup

1. Go to Cloudflare Dashboard → R2
2. Create a bucket
3. Go to R2 API Tokens: `https://dash.cloudflare.com/<ACCOUNT_ID>/r2/api-tokens`
4. Create a new API token
   - **Important:** Apply to specific bucket (select your bucket)
   - Permissions: Object Read & Write
5. Copy the Access Key ID and Secret Access Key
6. Use endpoint format: `https://<account_id>.r2.cloudflarestorage.com`
7. Set `region: auto`

### AWS S3 Setup

```yaml
aws-bucket:
  endpoint: https://s3.us-east-1.amazonaws.com
  access_key_id: ...
  secret_access_key: ...
  bucket_name: my-aws-bucket
  region: us-east-1
```

## Usage

### Upload a file

```bash
r2-upload /path/to/file.pdf
# Returns: https://files.example.com/abc123/file.pdf?signature=...
```

### Upload with custom path

```bash
r2-upload /path/to/file.pdf --key uploads/2026/file.pdf
```

### Upload to specific bucket

```bash
r2-upload /path/to/file.pdf --bucket personal
```

### Custom expiration (default: 5 minutes)

```bash
r2-upload /path/to/file.pdf --expires 24h
r2-upload /path/to/file.pdf --expires 1d
r2-upload /path/to/file.pdf --expires 300  # seconds
```

### Public URL (no signature)

```bash
r2-upload /path/to/file.pdf --public
```

## Tools

- `r2_upload` - Upload file and get presigned URL
- `r2_list` - List recent uploads
- `r2_delete` - Delete a file

## Environment Variables

- `R2_UPLOAD_CONFIG` - Path to config file (default: `~/.r2-upload.yml`)
- `R2_DEFAULT_BUCKET` - Override default bucket
- `R2_DEFAULT_EXPIRES` - Default expiration in seconds (default: 300 = 5 minutes)

## Notes

- Uploaded files are stored with their original filename unless `--key` is specified
- Automatic UUID prefix added to prevent collisions (e.g., `abc123/file.pdf`)
- Content-Type automatically detected from file extension
- Presigned URLs expire after the configured duration

## [Additional Markdown]

### CLAWDHUB.md

# r2-upload - Cloudflare R2 / S3 Upload Skill

> Upload files to Cloudflare R2, AWS S3, or any S3-compatible storage and generate secure presigned download links with configurable expiration.

## Summary

A TypeScript-based MCP skill for ClawdBot that makes file sharing easy. Upload files to cloud storage and get secure, temporary download links in seconds. Built with the AWS SDK v3, it supports Cloudflare R2 (recommended), AWS S3, MinIO, and any S3-compatible storage.

**Key Features:**
- 🚀 Fast uploads with automatic content-type detection
- ⏱️ Secure presigned URLs (default: 5-minute expiration)
- 🔧 Interactive TypeScript onboarding
- 🗂️ Multi-bucket support
- 🎨 Clean, typed API with 4 tools

## Features

- 📤 Upload files to R2/S3 with presigned URLs
- ⏰ Configurable expiration (default: 5 minutes)
- 🔗 Support for multiple buckets
- 🌐 Custom domain support for public URLs
- 🔐 Secure presigned URL generation
- ✅ Works with Cloudflare R2, AWS S3, MinIO, or any S3-compatible storage

## Quick Start

```bash
cd ~/clawd/skills/r2-upload
pnpm install
pnpm run onboard
```

The interactive onboarding will guide you through:
- Setting up your Cloudflare R2 or S3 credentials
- Testing your connection
- Creating the configuration file

## Configuration

Creates `~/.r2-upload.yml`:

```yaml
default: my-bucket

buckets:
  my-bucket:
    endpoint: https://ACCOUNT_ID.r2.cloudflarestorage.com
    access_key_id: YOUR_ACCESS_KEY_ID
    secret_access_key: YOUR_SECRET_ACCESS_KEY
    bucket_name: my-bucket
    region: auto
    public_url: https://files.yourdomain.com  # Optional
```

## Tools Provided

### r2_upload
Upload a file and get a presigned download URL.

```
Arguments:
- file_path (required): Local path to file
- key (optional): Custom S3 key/path
- bucket (optional): Bucket name (uses default if not specified)
- expires (optional): Expiration time (e.g., "5m", "24h", "7d"). Default: 5m
- public (optional): Generate public URL (requires public bucket)
- content_type (optional): Override content type detection
```

### r2_list
List files in your bucket.

```
Arguments:
- bucket (optional): Bucket name
- prefix (optional): Filter by prefix
- max_keys (optional): Max files to list (default: 20)
```

### r2_delete
Delete a file from your bucket.

```
Arguments:
- key (required): S3 key/path to delete
- bucket (optional): Bucket name
```

### r2_generate_url
Generate a new presigned URL for an existing file.

```
Arguments:
- key (required): S3 key/path
- bucket (optional): Bucket name
- expires (optional): Expiration time. Default: 5m
```

## Cloudflare R2 Setup

1. Go to [Cloudflare Dashboard](https://dash.cloudflare.com) → R2
2. Create a bucket
3. Go to R2 API Tokens: `https://dash.cloudflare.com/<ACCOUNT_ID>/r2/api-tokens`
4. Create API token:
   - **Apply to specific bucket** (important!)
   - Permissions: Object Read & Write
5. Copy Access Key ID and Secret Access Key
6. Run `pnpm run onboard` and follow prompts

## Example Usage

"Upload this file to R2"
"List files in my bucket"
"Delete old-file.pdf from R2"
"Generate a new download link for report.pdf"

## Requirements

- Node.js 18+
- pnpm or npm
- Cloudflare R2 account (or AWS S3, MinIO, etc.)

## License

MIT

## Author

Created for ClawdBot by the community.

### README.md

# R2/S3 Upload Skill

> Upload files to Cloudflare R2, AWS S3, or any S3-compatible storage and generate secure presigned download links with configurable expiration.

## Summary

A TypeScript-based MCP skill that lets you upload files to cloud storage and get shareable links. Perfect for quickly sharing files with temporary access. Features multi-bucket support, interactive onboarding, and 5-minute default expiration for security.

**Quick Example:**
- "Upload this report to R2" → Get a 5-minute download link
- "List files in my bucket" → See what's uploaded
- "Delete old-file.pdf" → Clean up storage

## Quick Setup

### Automated (Recommended)

```bash
cd skills/r2-upload
pnpm install
pnpm run onboard
```

This will:
- Install dependencies
- Guide you through credential setup
- Test your connection
- Create the config file

### Manual Setup

1. Install dependencies:
```bash
pnpm install
```

2. Create config file:
```bash
cp example-config.yml ~/.r2-upload.yml
# Edit ~/.r2-upload.yml with your credentials
```

3. Build:
```bash
pnpm run build
```

## Usage

See `SKILL.md` for detailed documentation and examples.

## Cloudflare R2 Setup

1. Go to [Cloudflare Dashboard](https://dash.cloudflare.com) → R2
2. Create a bucket
3. Go to R2 API Tokens: `https://dash.cloudflare.com/<ACCOUNT_ID>/r2/api-tokens`
4. Create a new API token
   - **Important:** Apply to specific bucket (select your bucket)
   - Permissions: Object Read & Write
5. Copy the Access Key ID and Secret Access Key
6. Note your Account ID from the R2 dashboard URL
7. Use endpoint: `https://<ACCOUNT_ID>.r2.cloudflarestorage.com`

## Custom Domain (Optional)

To use a custom domain for public URLs:

1. In Cloudflare R2, connect your bucket to a custom domain
2. Add the `public_url` field to your bucket config:
   ```yaml
   public_url: https://files.yourdomain.com
   ```

This allows you to generate clean public URLs instead of presigned ones.

## Security Considerations

⚠️ **Important Security Notes:**

### API Token Scope
When creating your R2 API token:
- ✅ **Apply to specific bucket only** (not account-wide)
- ✅ **Use minimum permissions:** Object Read & Write only
- ❌ **Avoid:** Admin permissions or account-wide access

### Current Protections
- ✅ Config file secured with 600 permissions (owner-only)
- ✅ Presigned URLs expire (default: 5 minutes)
- ✅ UUID prefixes prevent predictable file paths
- ✅ Credentials isolated in external config

### Known Limitations
- ⚠️ No file size limits (be careful with large files)
- ⚠️ No file type restrictions
- ⚠️ No rate limiting

### Best Practices
1. **Keep expiration short** - Default 5m is recommended
2. **Review uploads periodically** - Use `r2_list` to check your bucket
3. **Don't share presigned URLs publicly** unless intended
4. **Rotate credentials** if you suspect compromise
5. **Use different buckets** for different security levels

**See SECURITY.md for detailed security information and recommendations.**

### SECURITY.md

# Security Considerations for r2-upload

## Current Security Measures ✅

### 1. Config File Permissions
- ✅ `~/.r2-upload.yml` is created with `0600` permissions (owner read/write only)
- ✅ Prevents other users from reading your credentials

### 2. Presigned URLs
- ✅ Default expiration: 5 minutes (configurable)
- ✅ URLs expire automatically
- ✅ No permanent public access unless explicitly configured

### 3. UUID Prefixes
- ✅ Randomized key prefixes prevent filename collisions
- ✅ Makes guessing file URLs harder

### 4. Credential Isolation
- ✅ Credentials stored locally, not in code
- ✅ Environment variable override option (`R2_UPLOAD_CONFIG`)

## Security Recommendations ⚠️

### 1. **R2 API Token Scope** (IMPORTANT)
When creating your R2 API token:
- ✅ **Apply to specific bucket only** (not account-wide)
- ✅ **Use minimum permissions:** Object Read & Write only
- ❌ **Avoid:** Admin permissions, account-wide access

**Why:** Limits blast radius if credentials are compromised.

### 2. **File Size Limits** (Not Currently Implemented)
Consider adding to `index.ts`:
```typescript
const MAX_FILE_SIZE = 100 * 1024 * 1024; // 100 MB
const stats = await stat(file_path);
if (stats.size > MAX_FILE_SIZE) {
  throw new Error('File too large');
}
```

**Why:** Prevents accidental upload of huge files or DoS.

### 3. **Path Traversal Protection** (Partially Protected)
Current protection:
- ✅ UUID prefix prevents predictable paths
- ⚠️ User can still specify custom `key` parameter

Consider sanitizing custom keys:
```typescript
if (key && (key.includes('..') || key.startsWith('/'))) {
  throw new Error('Invalid key: path traversal detected');
}
```

### 4. **File Type Restrictions** (Not Currently Implemented)
Consider allowlist/blocklist:
```typescript
const BLOCKED_EXTENSIONS = ['.exe', '.sh', '.bat', '.cmd'];
const ext = path.extname(file_path).toLowerCase();
if (BLOCKED_EXTENSIONS.includes(ext)) {
  throw new Error('File type not allowed');
}
```

**Why:** Prevent malicious executable uploads.

### 5. **Audit Logging** (Not Currently Implemented)
Log all uploads for security auditing:
```typescript
console.error(`[AUDIT] Upload: ${file_path} -> ${bucket}/${key} by user`);
```

### 6. **Rate Limiting** (Not Currently Implemented)
Consider tracking upload frequency to prevent abuse.

## Best Practices for Users

### ✅ DO:
1. **Use bucket-specific API tokens** with minimal permissions
2. **Keep config file secure** (`~/.r2-upload.yml` should be 600)
3. **Use short expiration times** for presigned URLs (default: 5m is good)
4. **Review uploaded files** periodically with `r2_list`
5. **Rotate credentials** if you suspect compromise
6. **Use different buckets** for different security levels (public vs private)

### ❌ DON'T:
1. **Don't share presigned URLs publicly** unless intended
2. **Don't commit config file** to git (already in .gitignore)
3. **Don't use admin/root R2 tokens** - create limited tokens
4. **Don't upload sensitive files** without encryption
5. **Don't set long expirations** (>24h) unless necessary

## Threat Model

### What we protect against:
- ✅ Config file read by other users (file permissions)
- ✅ Permanent unauthorized access (expiring URLs)
- ✅ Predictable file paths (UUID prefixes)
- ✅ Credential exposure in code (external config)

### What we don't protect against:
- ⚠️ Large file uploads (no size limits)
- ⚠️ Malicious file types (no validation)
- ⚠️ Path traversal in custom keys
- ⚠️ Rate limiting / abuse
- ⚠️ File content scanning

## Recommended: Enhanced Security Version

For production use, consider:

```typescript
// Add to index.ts
const SECURITY_CONFIG = {
  maxFileSize: 100 * 1024 * 1024, // 100 MB
  maxExpiration: 24 * 3600, // 24 hours
  allowedExtensions: ['.pdf', '.jpg', '.png', '.gif', '.zip', '.tar.gz'],
  blockedExtensions: ['.exe', '.sh', '.bat', '.cmd', '.dll'],
  requirePathSanitization: true,
  auditLog: true,
};
```

## Incident Response

If credentials are compromised:

1. **Immediately revoke** the R2 API token in Cloudflare dashboard
2. **Generate new credentials**
3. **Update** `~/.r2-upload.yml`
4. **Review bucket contents** for unauthorized uploads
5. **Delete** any suspicious files
6. **Check** Cloudflare R2 audit logs

## Reporting Security Issues

Found a security issue? Please report responsibly:
1. **Don't** open a public GitHub issue
2. **Do** contact the maintainer privately
3. Allow time for a fix before disclosure

## Compliance Notes

- **GDPR/Privacy:** Don't upload personal data without proper legal basis
- **Encryption:** Files are encrypted at rest by R2, but not end-to-end
- **Access logs:** R2 provides access logs - enable for compliance
- **Data residency:** R2 uses Cloudflare's global network

## Updates

- **2026-01-09:** Initial security review - v1.0.0


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "julianengel",
  "slug": "r2-upload",
  "displayName": "Send Me My Files - R2 upload with short lived signed urls",
  "latest": {
    "version": "1.0.4",
    "publishedAt": 1767998221473,
    "commit": "https://github.com/clawdbot/skills/commit/55e5eaff14eb9360d9d42f0f615942fbf55a986c"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1767997660948,
      "commit": "https://github.com/clawdbot/skills/commit/805cfab7fcc19b652233a888d7e8669647cb5688"
    }
  ]
}
```

### example-config.yml

```yaml
# Example R2/S3 Upload Configuration
# Copy to ~/.r2-upload.yml and fill in your credentials

# Default bucket to use when none specified
default: my-files

# Bucket configurations
buckets:
  # Cloudflare R2 example
  my-files:
    endpoint: https://YOUR_ACCOUNT_ID.r2.cloudflarestorage.com
    access_key_id: YOUR_R2_ACCESS_KEY_ID
    secret_access_key: YOUR_R2_SECRET_ACCESS_KEY
    bucket_name: my-files
    region: auto
    public_url: https://files.yourdomain.com  # Optional: custom domain
  
  # Another R2 bucket
  personal:
    endpoint: https://YOUR_ACCOUNT_ID.r2.cloudflarestorage.com
    access_key_id: YOUR_R2_ACCESS_KEY_ID
    secret_access_key: YOUR_R2_SECRET_ACCESS_KEY
    bucket_name: personal-backup
    region: auto
  
  # AWS S3 example
  aws-backup:
    endpoint: https://s3.us-east-1.amazonaws.com
    access_key_id: YOUR_AWS_ACCESS_KEY_ID
    secret_access_key: YOUR_AWS_SECRET_ACCESS_KEY
    bucket_name: my-aws-bucket
    region: us-east-1
  
  # MinIO / Self-hosted S3 example
  minio:
    endpoint: https://minio.example.com
    access_key_id: minioadmin
    secret_access_key: minioadmin
    bucket_name: uploads
    region: us-east-1
```

### package.json

```json
{
  "name": "r2-upload",
  "version": "1.0.0",
  "description": "Upload files to Cloudflare R2, AWS S3, or any S3-compatible storage and generate secure presigned download links with configurable expiration",
  "main": "dist/index.js",
  "type": "module",
  "scripts": {
    "build": "tsc",
    "dev": "tsx src/index.ts",
    "start": "node dist/index.js",
    "onboard": "tsx src/onboard.ts"
  },
  "keywords": ["r2", "s3", "cloudflare", "storage", "mcp", "clawdbot", "upload", "presigned-url"],
  "author": "ClawdBot Community",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/clawdbot/clawdhub-skills"
  },
  "homepage": "https://clawdhub.com/skills/r2-upload",
  "dependencies": {
    "@aws-sdk/client-s3": "^3.699.0",
    "@aws-sdk/s3-request-presigner": "^3.699.0",
    "@modelcontextprotocol/sdk": "^1.0.4",
    "js-yaml": "^4.1.0",
    "mime-types": "^2.1.35"
  },
  "devDependencies": {
    "@types/js-yaml": "^4.0.9",
    "@types/mime-types": "^2.1.4",
    "@types/node": "^22.10.5",
    "tsx": "^4.19.2",
    "typescript": "^5.7.3"
  }
}
```

### src/index.ts

```typescript
#!/usr/bin/env node
/**
 * R2/S3 Upload MCP Server
 * Upload files to Cloudflare R2 or any S3-compatible storage
 */

import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import {
  CallToolRequestSchema,
  ListToolsRequestSchema,
} from '@modelcontextprotocol/sdk/types.js';
import { S3Client, ListObjectsV2Command, DeleteObjectCommand, PutObjectCommand } from '@aws-sdk/client-s3';
import { getSignedUrl } from '@aws-sdk/s3-request-presigner';
import { GetObjectCommand } from '@aws-sdk/client-s3';
import { readFile } from 'fs/promises';
import { readFileSync, existsSync } from 'fs';
import { homedir } from 'os';
import { join } from 'path';
import yaml from 'js-yaml';
import mime from 'mime-types';
import { randomUUID } from 'crypto';

interface BucketConfig {
  endpoint: string;
  access_key_id: string;
  secret_access_key: string;
  bucket_name: string;
  region?: string;
  public_url?: string;
}

interface Config {
  default?: string;
  buckets: Record<string, BucketConfig>;
}

function loadConfig(): Config {
  const configPath = process.env.R2_UPLOAD_CONFIG || join(homedir(), '.r2-upload.yml');
  
  if (!existsSync(configPath)) {
    return { buckets: {} };
  }
  
  const configContent = readFileSync(configPath, 'utf-8');
  return yaml.load(configContent) as Config;
}

function getS3Client(bucketConfig: BucketConfig): S3Client {
  return new S3Client({
    endpoint: bucketConfig.endpoint,
    region: bucketConfig.region || 'auto',
    credentials: {
      accessKeyId: bucketConfig.access_key_id,
      secretAccessKey: bucketConfig.secret_access_key,
    },
  });
}

function parseExpires(expiresStr: string): number {
  if (/^\d+$/.test(expiresStr)) {
    return parseInt(expiresStr, 10);
  }
  
  const multipliers: Record<string, number> = {
    s: 1,
    m: 60,
    h: 3600,
    d: 86400,
    w: 604800,
  };
  
  const match = expiresStr.match(/^(\d+)([smhdw])$/);
  if (match) {
    const value = parseInt(match[1], 10);
    const unit = match[2];
    return value * multipliers[unit];
  }
  
  return parseInt(expiresStr, 10);
}

function formatSize(bytes: number): string {
  if (bytes < 1024) return `${bytes} B`;
  if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
  if (bytes < 1024 * 1024 * 1024) return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
  return `${(bytes / (1024 * 1024 * 1024)).toFixed(1)} GB`;
}

const server = new Server(
  {
    name: 'r2-upload',
    version: '1.0.0',
  },
  {
    capabilities: {
      tools: {},
    },
  }
);

server.setRequestHandler(ListToolsRequestSchema, async () => {
  return {
    tools: [
      {
        name: 'r2_upload',
        description: 'Upload a file to R2/S3 and return a presigned download URL',
        inputSchema: {
          type: 'object',
          properties: {
            file_path: {
              type: 'string',
              description: 'Local path to file to upload',
            },
            key: {
              type: 'string',
              description: 'Optional S3 key (path in bucket). If not provided, uses filename with UUID prefix',
            },
            bucket: {
              type: 'string',
              description: 'Bucket name (uses default if not specified)',
            },
            expires: {
              type: 'string',
              description: 'Expiration time (e.g., "24h", "1d", "300"). Default: 5m',
              default: '5m',
            },
            public: {
              type: 'boolean',
              description: 'If true, generate public URL without signature (requires public bucket)',
              default: false,
            },
            content_type: {
              type: 'string',
              description: 'Override content type detection',
            },
          },
          required: ['file_path'],
        },
      },
      {
        name: 'r2_list',
        description: 'List files in R2/S3 bucket',
        inputSchema: {
          type: 'object',
          properties: {
            bucket: {
              type: 'string',
              description: 'Bucket name (uses default if not specified)',
            },
            prefix: {
              type: 'string',
              description: 'Filter by prefix (e.g., "uploads/2026/")',
            },
            max_keys: {
              type: 'number',
              description: 'Maximum number of files to list',
              default: 20,
            },
          },
        },
      },
      {
        name: 'r2_delete',
        description: 'Delete a file from R2/S3 bucket',
        inputSchema: {
          type: 'object',
          properties: {
            key: {
              type: 'string',
              description: 'S3 key (path) of file to delete',
            },
            bucket: {
              type: 'string',
              description: 'Bucket name (uses default if not specified)',
            },
          },
          required: ['key'],
        },
      },
      {
        name: 'r2_generate_url',
        description: 'Generate a presigned download URL for an existing file',
        inputSchema: {
          type: 'object',
          properties: {
            key: {
              type: 'string',
              description: 'S3 key (path) of file',
            },
            bucket: {
              type: 'string',
              description: 'Bucket name (uses default if not specified)',
            },
            expires: {
              type: 'string',
              description: 'Expiration time (e.g., "24h", "1d", "300"). Default: 5m',
              default: '5m',
            },
          },
          required: ['key'],
        },
      },
    ],
  };
});

server.setRequestHandler(CallToolRequestSchema, async (request) => {
  const { name, arguments: args } = request.params;
  
  const config = loadConfig();
  
  // Check if config exists
  if (!config.buckets || Object.keys(config.buckets).length === 0) {
    return {
      content: [
        {
          type: 'text',
          text: `Error: No R2/S3 configuration found.

Please run the onboarding script to set up your credentials:
  cd ~/clawd/skills/r2-upload
  npm run onboard

Or manually create ~/.r2-upload.yml with your bucket configuration.
See skills/r2-upload/example-config.yml for a template.`,
        },
      ],
    };
  }
  
  try {
    switch (name) {
      case 'r2_upload': {
        const { file_path, key, bucket, expires = '5m', public: isPublic = false, content_type } = args as any;
        
        const bucketName = bucket || process.env.R2_DEFAULT_BUCKET || config.default;
        if (!bucketName) {
          throw new Error('No bucket specified and no default configured in ~/.r2-upload.yml');
        }
        
        const bucketConfig = config.buckets[bucketName];
        if (!bucketConfig) {
          throw new Error(`Bucket '${bucketName}' not found in config`);
        }
        
        if (!existsSync(file_path)) {
          throw new Error(`File not found: ${file_path}`);
        }
        
        const fileContent = await readFile(file_path);
        const fileName = file_path.split('/').pop() || 'file';
        const objectKey = key || `${randomUUID().substring(0, 8)}/${fileName}`;
        const contentType = content_type || mime.lookup(fileName) || 'application/octet-stream';
        
        const s3 = getS3Client(bucketConfig);
        
        await s3.send(
          new PutObjectCommand({
            Bucket: bucketConfig.bucket_name,
            Key: objectKey,
            Body: fileContent,
            ContentType: contentType,
          })
        );
        
        let url: string;
        if (isPublic && bucketConfig.public_url) {
          url = `${bucketConfig.public_url.replace(/\/$/, '')}/${objectKey}`;
        } else if (isPublic) {
          url = `${bucketConfig.endpoint.replace(/\/$/, '')}/${bucketConfig.bucket_name}/${objectKey}`;
        } else {
          const command = new GetObjectCommand({
            Bucket: bucketConfig.bucket_name,
            Key: objectKey,
          });
          url = await getSignedUrl(s3, command, { expiresIn: parseExpires(expires) });
        }
        
        return {
          content: [
            {
              type: 'text',
              text: `✅ Uploaded: ${fileName}\n📦 Bucket: ${bucketName}\n🔑 Key: ${objectKey}\n🔗 URL: ${url}\n⏰ Expires: ${isPublic ? 'Never (public)' : expires}`,
            },
          ],
        };
      }
      
      case 'r2_list': {
        const { bucket, prefix, max_keys = 20 } = args as any;
        
        const bucketName = bucket || process.env.R2_DEFAULT_BUCKET || config.default;
        if (!bucketName) {
          throw new Error('No bucket specified and no default configured in ~/.r2-upload.yml');
        }
        
        const bucketConfig = config.buckets[bucketName];
        if (!bucketConfig) {
          throw new Error(`Bucket '${bucketName}' not found in config`);
        }
        
        const s3 = getS3Client(bucketConfig);
        const response = await s3.send(
          new ListObjectsV2Command({
            Bucket: bucketConfig.bucket_name,
            Prefix: prefix,
            MaxKeys: max_keys,
          })
        );
        
        if (!response.Contents || response.Contents.length === 0) {
          return {
            content: [{ type: 'text', text: `No files found in bucket '${bucketName}'` }],
          };
        }
        
        const lines = [`📦 Bucket: ${bucketName}\n`];
        for (const obj of response.Contents) {
          const size = formatSize(obj.Size || 0);
          const modified = obj.LastModified?.toISOString().replace('T', ' ').substring(0, 19) || 'unknown';
          lines.push(`  ${obj.Key}`);
          lines.push(`    Size: ${size} | Modified: ${modified}`);
        }
        
        if (response.IsTruncated) {
          lines.push(`\n... and more files (showing ${max_keys})`);
        }
        
        return {
          content: [{ type: 'text', text: lines.join('\n') }],
        };
      }
      
      case 'r2_delete': {
        const { key, bucket } = args as any;
        
        const bucketName = bucket || process.env.R2_DEFAULT_BUCKET || config.default;
        if (!bucketName) {
          throw new Error('No bucket specified and no default configured in ~/.r2-upload.yml');
        }
        
        const bucketConfig = config.buckets[bucketName];
        if (!bucketConfig) {
          throw new Error(`Bucket '${bucketName}' not found in config`);
        }
        
        const s3 = getS3Client(bucketConfig);
        await s3.send(
          new DeleteObjectCommand({
            Bucket: bucketConfig.bucket_name,
            Key: key,
          })
        );
        
        return {
          content: [{ type: 'text', text: `✅ Deleted: ${key} from bucket '${bucketName}'` }],
        };
      }
      
      case 'r2_generate_url': {
        const { key, bucket, expires = '5m' } = args as any;
        
        const bucketName = bucket || process.env.R2_DEFAULT_BUCKET || config.default;
        if (!bucketName) {
          throw new Error('No bucket specified and no default configured in ~/.r2-upload.yml');
        }
        
        const bucketConfig = config.buckets[bucketName];
        if (!bucketConfig) {
          throw new Error(`Bucket '${bucketName}' not found in config`);
        }
        
        const s3 = getS3Client(bucketConfig);
        const command = new GetObjectCommand({
          Bucket: bucketConfig.bucket_name,
          Key: key,
        });
        const url = await getSignedUrl(s3, command, { expiresIn: parseExpires(expires) });
        
        return {
          content: [{ type: 'text', text: `🔗 URL: ${url}\n⏰ Expires: ${expires}` }],
        };
      }
      
      default:
        throw new Error(`Unknown tool: ${name}`);
    }
  } catch (error) {
    return {
      content: [
        {
          type: 'text',
          text: `Error: ${error instanceof Error ? error.message : String(error)}`,
        },
      ],
      isError: true,
    };
  }
});

async function main() {
  const transport = new StdioServerTransport();
  await server.connect(transport);
  console.error('R2 Upload MCP server running on stdio');
}

main().catch(console.error);
```

### src/onboard.ts

```typescript
#!/usr/bin/env tsx
/**
 * R2/S3 Upload Skill Onboarding
 */

import { createInterface } from 'readline/promises';
import { stdin, stdout } from 'process';
import { writeFile, readFile } from 'fs/promises';
import { existsSync } from 'fs';
import { homedir } from 'os';
import { join } from 'path';
import yaml from 'js-yaml';
import { S3Client, ListObjectsV2Command } from '@aws-sdk/client-s3';

const colors = {
  red: '\x1b[0;31m',
  green: '\x1b[0;32m',
  yellow: '\x1b[1;33m',
  blue: '\x1b[0;34m',
  reset: '\x1b[0m',
};

const rl = createInterface({ input: stdin, output: stdout });

async function prompt(question: string): Promise<string> {
  return await rl.question(question);
}

async function main() {
  console.log(`${colors.blue}╔════════════════════════════════════════════╗${colors.reset}`);
  console.log(`${colors.blue}║   R2/S3 Upload Skill Setup                ║${colors.reset}`);
  console.log(`${colors.blue}╚════════════════════════════════════════════╝${colors.reset}`);
  console.log('');
  
  const configFile = join(homedir(), '.r2-upload.yml');
  
  // Check if config exists
  if (existsSync(configFile)) {
    console.log(`${colors.yellow}⚠️  Config file already exists: ${configFile}${colors.reset}`);
    const overwrite = await prompt('Do you want to overwrite it? (y/N): ');
    if (!overwrite.match(/^[Yy]$/)) {
      console.log(`${colors.green}✓ Keeping existing config${colors.reset}`);
      rl.close();
      return;
    }
  }
  
  // Ask storage type
  console.log(`${colors.blue}What type of storage do you want to configure?${colors.reset}`);
  console.log('1) Cloudflare R2 (recommended)');
  console.log('2) AWS S3');
  console.log('3) MinIO / Self-hosted S3');
  console.log('4) Skip setup (manual configuration)');
  console.log('');
  
  const storageType = await prompt('Choose option (1-4): ');
  
  if (storageType === '4') {
    console.log(`${colors.yellow}Skipping automated setup${colors.reset}`);
    console.log(`Copy example-config.yml to ${configFile}`);
    rl.close();
    return;
  }
  
  let config: any = {
    default: '',
    buckets: {},
  };
  
  if (storageType === '1') {
    // Cloudflare R2
    console.log('');
    console.log(`${colors.blue}═══ Cloudflare R2 Setup ═══${colors.reset}`);
    console.log('');
    console.log(`${colors.blue}You'll need:${colors.reset}`);
    console.log('  1. Cloudflare Account ID (from dashboard URL)');
    console.log('  2. R2 Bucket name');
    console.log('  3. R2 API Token (Access Key ID + Secret Access Key)');
    console.log('');
    console.log(`${colors.yellow}Get these from:${colors.reset}`);
    console.log('  1. Create bucket: https://dash.cloudflare.com → R2');
    console.log('  2. Get Account ID from URL: https://dash.cloudflare.com/<ACCOUNT_ID>/r2');
    console.log('  3. Create API token: https://dash.cloudflare.com/<ACCOUNT_ID>/r2/api-tokens');
    console.log(`     ${colors.yellow}→ Apply to specific bucket!${colors.reset}`);
    console.log('');
    
    const accountId = await prompt('Account ID: ');
    const bucketName = await prompt('Bucket name: ');
    const accessKeyId = await prompt('Access Key ID: ');
    const secretAccessKey = await prompt('Secret Access Key: ');
    const publicUrl = await prompt('Custom domain (optional, press Enter to skip): ');
    
    config.default = bucketName;
    config.buckets[bucketName] = {
      endpoint: `https://${accountId}.r2.cloudflarestorage.com`,
      access_key_id: accessKeyId,
      secret_access_key: secretAccessKey,
      bucket_name: bucketName,
      region: 'auto',
    };
    
    if (publicUrl) {
      config.buckets[bucketName].public_url = publicUrl;
    }
  } else if (storageType === '2') {
    // AWS S3
    console.log('');
    console.log(`${colors.blue}═══ AWS S3 Setup ═══${colors.reset}`);
    console.log('');
    
    const bucketName = await prompt('Bucket name: ');
    const region = await prompt('AWS Region (default: us-east-1): ') || 'us-east-1';
    const accessKeyId = await prompt('Access Key ID: ');
    const secretAccessKey = await prompt('Secret Access Key: ');
    
    config.default = bucketName;
    config.buckets[bucketName] = {
      endpoint: `https://s3.${region}.amazonaws.com`,
      access_key_id: accessKeyId,
      secret_access_key: secretAccessKey,
      bucket_name: bucketName,
      region,
    };
  } else if (storageType === '3') {
    // MinIO / Self-hosted
    console.log('');
    console.log(`${colors.blue}═══ MinIO / Self-hosted S3 Setup ═══${colors.reset}`);
    console.log('');
    
    const endpoint = await prompt('Endpoint URL (e.g., https://minio.example.com): ');
    const bucketName = await prompt('Bucket name: ');
    const accessKeyId = await prompt('Access Key ID: ');
    const secretAccessKey = await prompt('Secret Access Key: ');
    const region = await prompt('Region (default: us-east-1): ') || 'us-east-1';
    
    config.default = bucketName;
    config.buckets[bucketName] = {
      endpoint,
      access_key_id: accessKeyId,
      secret_access_key: secretAccessKey,
      bucket_name: bucketName,
      region,
    };
  }
  
  // Save config
  const yamlContent = yaml.dump(config, { indent: 2 });
  await writeFile(configFile, yamlContent, { mode: 0o600 });
  console.log('');
  console.log(`${colors.green}✓ Configuration saved to: ${configFile}${colors.reset}`);
  
  // Test connection
  console.log('');
  console.log(`${colors.blue}Testing connection...${colors.reset}`);
  
  try {
    const bucketConfig = config.buckets[config.default];
    const s3 = new S3Client({
      endpoint: bucketConfig.endpoint,
      region: bucketConfig.region,
      credentials: {
        accessKeyId: bucketConfig.access_key_id,
        secretAccessKey: bucketConfig.secret_access_key,
      },
    });
    
    await s3.send(
      new ListObjectsV2Command({
        Bucket: bucketConfig.bucket_name,
        MaxKeys: 1,
      })
    );
    
    console.log(`${colors.green}✅ Successfully connected to bucket '${config.default}'${colors.reset}`);
    console.log('');
    console.log(`${colors.green}╔════════════════════════════════════════════╗${colors.reset}`);
    console.log(`${colors.green}║   Setup Complete! ✓                       ║${colors.reset}`);
    console.log(`${colors.green}╚════════════════════════════════════════════╝${colors.reset}`);
    console.log('');
    console.log('Next steps:');
    console.log('  1. Build the skill: pnpm run build');
    console.log('  2. The skill is now ready to use!');
    console.log('');
    console.log('Default expiration: 5 minutes');
    console.log('To change: use --expires flag (e.g., --expires 24h)');
  } catch (error) {
    console.log(`${colors.red}❌ Connection failed: ${error}${colors.reset}`);
    console.log('');
    console.log('Please check your credentials and try again.');
    console.log(`Config file: ${configFile}`);
  }
  
  rl.close();
}

main().catch(console.error);
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "lib": ["ES2022"],
    "moduleResolution": "bundler",
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "declaration": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

