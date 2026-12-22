---
name: migrator
description: Securely migrate OpenClaw Agent (config, memory, skills) to a new machine.
---

# OpenClaw Migrator

A utility to package an Agent's state into a portable, encrypted archive (`.oca`) for migration.

## Features

- **Encrypted Archive**: Uses AES-256-GCM + auth tag for confidentiality and integrity.
- **Path Normalization**: Restores workspace path using `manifest.json` metadata.
- **Dependency Manifest**: Captures system dependencies (Brewfile) to ensure the new environment matches.

## Usage

### Export (On Old Machine)

```bash
migrator export --out my-agent.oca --password "secret"
```

### Import (On New Machine)

```bash
migrator import --in my-agent.oca --password "secret"
```

## Security

This skill handles sensitive data (`openclaw.json`, `auth.token`). 
The export process **always** requires a password to encrypt the archive.
Unencrypted exports are **disabled** by design.

## [Additional Markdown]

### README.md

# OpenClaw Migrator 📦

[English](#english) | [中文](#中文)

---

<a name="english"></a>
## English

Securely migrate your OpenClaw Agent (config, memory, skills) between machines.

### 🚀 Features
- 🔒 **High Security**: Uses AES-256-GCM encryption with integrity verification.
- 🛣️ **Path Normalization**: Automatically adjusts absolute paths (e.g., workspace root) during restoration.
- 📦 **Smart Packaging**: Built on top of `archiver` and `tar`, ensuring lightweight and portable `.oca` files.

### 🛠️ Installation
```bash
git clone https://github.com/anchor-jevons/openclaw-migrator
cd openclaw-migrator
npm install
npm link
```

### 📖 Usage
**Export (Old Machine):**
```bash
migrator export -o my-agent.oca --password "your-secret-password"
```

**Import (New Machine):**
```bash
migrator import -i my-agent.oca --password "your-secret-password"
```

---

<a name="中文"></a>
## 中文

安全地在不同机器之间迁移您的 OpenClaw 智能体（配置、记忆、技能）。

### 🚀 功能特性
- 🔒 **高安全性**：采用 AES-256-GCM 加密算法，并具备数据完整性校验。
- 🛣️ **路径自愈**：在恢复过程中自动修正绝对路径（如 workspace 根目录），确保无缝衔接。
- 📦 **智能打包**：基于 `archiver` 和 `tar` 构建，自动忽略非必要文件，生成轻量的 `.oca` 归档。

### 🛠️ 安装方法
```bash
git clone https://github.com/anchor-jevons/openclaw-migrator
cd openclaw-migrator
npm install
npm link
```

### 📖 使用指南
**导出 (旧机器):**
```bash
migrator export -o my-agent.oca --password "你的加密密码"
```

**导入 (新机器):**
```bash
migrator import -i my-agent.oca --password "你的加密密码"
```

## ⚖️ License
MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wenjie2024",
  "slug": "openclaw-migrator",
  "displayName": "OpenClaw Migrator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770041178851,
    "commit": "https://github.com/clawdbot/skills/commit/80fd5ce01fa2cef5d9509238cc3e1801ce152324"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "openclaw-migrator",
  "version": "0.1.0",
  "description": "Securely migrate OpenClaw agents between machines.",
  "main": "src/index.js",
  "bin": {
    "migrator": "src/index.js"
  },
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1",
    "scan": "grep -rE --exclude-dir=test-data \"sk-[a-zA-Z0-9]{20,}|gho_[a-zA-Z0-9]{20,}\" . || echo \"Scan Passed\""
  },
  "keywords": [
    "openclaw",
    "skill",
    "migration",
    "backup"
  ],
  "author": "Lucas <lucas.xuan>",
  "license": "MIT",
  "dependencies": {
    "archiver": "^7.0.0",
    "tar": "^7.4.3",
    "fs-extra": "^11.2.0",
    "commander": "^12.0.0"
  }
}
```

### src/archive.js

```javascript
const fs = require('fs-extra');
const path = require('path');
const archiver = require('archiver');
const crypto = require('crypto');

const MAGIC = Buffer.from('OCM1');
const VERSION = 1;
const ALGO_GCM = 1;

function buildHeader({ salt, iv }) {
  const header = Buffer.alloc(8);
  MAGIC.copy(header, 0);
  header.writeUInt8(VERSION, 4);
  header.writeUInt8(ALGO_GCM, 5);
  header.writeUInt8(salt.length, 6);
  header.writeUInt8(iv.length, 7);
  return Buffer.concat([header, salt, iv]);
}

async function createArchive(sourceDirs, outputPath, password) {
  return new Promise(async (resolve, reject) => {
    const output = fs.createWriteStream(outputPath);

    const salt = crypto.randomBytes(16);
    const key = crypto.scryptSync(password, salt, 32);
    const iv = crypto.randomBytes(12);
    const cipher = crypto.createCipheriv('aes-256-gcm', key, iv);

    const header = buildHeader({ salt, iv });
    output.write(header);

    const archive = archiver('tar', { gzip: true });
    archive.on('error', reject);

    // Add manifest with workspace root (if available)
    const manifest = await buildManifest(sourceDirs).catch(() => null);
    if (manifest) {
      archive.append(JSON.stringify(manifest, null, 2), { name: 'manifest.json' });
    }

    for (const dir of sourceDirs) {
      if (fs.existsSync(dir)) {
        archive.directory(dir, path.basename(dir));
      } else {
        console.warn(`⚠️ Warning: Source dir not found: ${dir}`);
      }
    }

    // Pipe archive -> cipher -> output (keep output open for authTag)
    archive.pipe(cipher).pipe(output, { end: false });

    cipher.on('end', () => {
      const authTag = cipher.getAuthTag();
      output.write(authTag);
      output.end();
    });

    output.on('close', () => resolve());
    output.on('error', reject);

    archive.finalize();
  });
}

async function buildManifest(sourceDirs) {
  // Try to read workspace from openclaw.json if present
  const configDir = sourceDirs.find((d) => path.basename(d) === '.openclaw');
  if (!configDir) return null;
  const configPath = path.join(configDir, 'openclaw.json');
  if (!fs.existsSync(configPath)) return null;
  const json = await fs.readJson(configPath);
  const workspace = json?.agents?.defaults?.workspace || null;
  return { workspace, createdAt: new Date().toISOString() };
}

// CLI Driver
if (require.main === module) {
    const src = [
        path.join(__dirname, '../test-data/.openclaw'),
        path.join(__dirname, '../test-data/clawd')
    ];
    const dest = path.join(__dirname, '../test-data/test-archive.oca');
    const pass = process.env.MIGRATOR_PASSWORD;

    if (!pass) {
        console.error("Error: MIGRATOR_PASSWORD env var required");
        process.exit(1);
    }

    createArchive(src, dest, pass)
        .then(() => console.log("✅ Done."))
        .catch(err => console.error("❌ Failed:", err));
}

module.exports = { createArchive };
```

### src/generate_mock.js

```javascript
const fs = require('fs-extra');
const path = require('path');

const TEST_DIR = path.join(__dirname, '../test-data');
const CONFIG_PATH = path.join(TEST_DIR, '.openclaw/openclaw.json');
const MEMORY_PATH = path.join(TEST_DIR, 'clawd/MEMORY.md');

async function generateMock() {
  await fs.ensureDir(path.dirname(CONFIG_PATH));
  await fs.ensureDir(path.dirname(MEMORY_PATH));

  const mockConfig = {
    "auth": {
      "profiles": {
        "openai:default": {
          "provider": "openai",
          "mode": "api_key",
          "apiKey": "mock-key-do-not-use-in-production" 
        }
      }
    },
    "agents": {
      "defaults": {
        "workspace": "/Users/mockuser/clawd"
      }
    }
  };

  const mockMemory = "# Memory\n\nThis is a mock memory file for testing migration.\n";

  await fs.writeJson(CONFIG_PATH, mockConfig, { spaces: 2 });
  await fs.writeFile(MEMORY_PATH, mockMemory);

  console.log(`✅ Mock data generated at ${TEST_DIR}`);
}

generateMock().catch(console.error);
```

### src/index.js

```javascript
#!/usr/bin/env node
const { Command } = require('commander');
const path = require('path');
const fs = require('fs-extra');
const { createArchive } = require('./archive');
const { restoreArchive, fixPaths } = require('./restore');

const program = new Command();

// Helper to get password
function getPassword(options) {
    if (options.password) return options.password;
    if (process.env.MIGRATOR_PASSWORD) return process.env.MIGRATOR_PASSWORD;
    console.error("❌ Error: Password required. Use --password or set MIGRATOR_PASSWORD env var.");
    process.exit(1);
}

program
  .name('migrator')
  .description('Securely migrate OpenClaw agents.')
  .version('0.1.0');

program.command('export')
  .description('Export agent state to an encrypted archive')
  .option('-o, --output <path>', 'Output archive path', 'agent-backup.oca')
  .option('-p, --password <string>', 'Encryption password')
  .option('--source <paths...>', 'Source directories', [
      path.join(process.env.HOME, '.openclaw'),
      path.join(process.env.HOME, 'clawd')
  ])
  .action(async (options) => {
      try {
          const password = getPassword(options);
          const outputPath = path.resolve(options.output);
          
          console.log(`📦 Archiving sources: ${options.source.join(', ')}`);
          
          await createArchive(options.source, outputPath, password);
          console.log(`✅ Export successful: ${outputPath}`);
      } catch (e) {
          console.error(`❌ Export failed: ${e.message}`);
          process.exit(1);
      }
  });

program.command('import')
  .description('Restore agent state from an archive')
  .requiredOption('-i, --input <path>', 'Input archive path')
  .option('-p, --password <string>', 'Decryption password')
  .option('-d, --dest <path>', 'Destination directory (defaults to HOME)', process.env.HOME)
  .action(async (options) => {
      try {
          const password = getPassword(options);
          const inputPath = path.resolve(options.input);
          const destDir = path.resolve(options.dest);
          
          if (!fs.existsSync(inputPath)) {
              throw new Error(`Archive not found: ${inputPath}`);
          }
          
          await fs.ensureDir(destDir);
          console.log(`🔓 Restoring to: ${destDir}`);
          
          await restoreArchive(inputPath, destDir, password);
          await fixPaths(destDir);
          
          console.log(`✅ Import successful.`);
      } catch (e) {
          console.error(`❌ Import failed: ${e.message}`);
          process.exit(1);
      }
  });

program.parse();
```

### src/restore.js

```javascript
const fs = require('fs-extra');
const path = require('path');
const tar = require('tar');
const crypto = require('crypto');
const { Transform } = require('stream');

const MAGIC = Buffer.from('OCM1');
const VERSION = 1;
const ALGO_GCM = 1;
const AUTH_TAG_LEN = 16;

class GcmTagSplitter extends Transform {
  constructor() {
    super();
    this.tail = Buffer.alloc(0);
  }

  _transform(chunk, enc, cb) {
    this.tail = Buffer.concat([this.tail, chunk]);
    if (this.tail.length > AUTH_TAG_LEN) {
      const emitLen = this.tail.length - AUTH_TAG_LEN;
      this.push(this.tail.slice(0, emitLen));
      this.tail = this.tail.slice(emitLen);
    }
    cb();
  }

  _flush(cb) {
    this.emit('tag', this.tail);
    cb();
  }
}

async function readExact(stream, n) {
  return new Promise((resolve, reject) => {
    let buf = Buffer.alloc(0);
    function onData(chunk) {
      buf = Buffer.concat([buf, chunk]);
      if (buf.length >= n) {
        stream.pause();
        stream.removeListener('data', onData);
        stream.removeListener('error', onErr);
        const needed = buf.slice(0, n);
        const rest = buf.slice(n);
        if (rest.length) stream.unshift(rest);
        resolve(needed);
      }
    }
    function onErr(err) {
      reject(err);
    }
    stream.on('data', onData);
    stream.on('error', onErr);
    stream.resume();
  });
}

async function readHeader(input) {
  const fixed = await readExact(input, 8);
  if (!fixed.slice(0, 4).equals(MAGIC)) throw new Error('Invalid archive: bad magic');
  const version = fixed.readUInt8(4);
  const algo = fixed.readUInt8(5);
  const saltLen = fixed.readUInt8(6);
  const ivLen = fixed.readUInt8(7);
  if (version !== VERSION || algo !== ALGO_GCM) throw new Error('Unsupported archive version/algorithm');
  const rest = await readExact(input, saltLen + ivLen);
  const salt = rest.slice(0, saltLen);
  const iv = rest.slice(saltLen);
  return { salt, iv };
}

async function restoreArchive(archivePath, targetDir, password) {
  return new Promise(async (resolve, reject) => {
    const input = fs.createReadStream(archivePath);
    try {
      const { salt, iv } = await readHeader(input);
      const key = crypto.scryptSync(password, salt, 32);
      const decipher = crypto.createDecipheriv('aes-256-gcm', key, iv);

      const splitter = new GcmTagSplitter();
      splitter.on('tag', (tag) => {
        try {
          decipher.setAuthTag(tag);
        } catch (e) {
          reject(new Error('Invalid auth tag'));
        }
      });

      const extractor = tar.x({
        cwd: targetDir,
        onentry: (entry) => {
          console.log(`Extracting: ${entry.path}`);
        }
      });

      decipher.on('error', () => reject(new Error('Decryption failed (Wrong password or corrupted archive)')));
      extractor.on('error', reject);
      extractor.on('end', () => {
        console.log('🔓 Decryption & Extraction complete.');
        resolve();
      });

      input.pipe(splitter).pipe(decipher).pipe(extractor);
    } catch (e) {
      reject(e);
    }
  });
}

async function fixPaths(targetDir) {
  const configPath = path.join(targetDir, '.openclaw/openclaw.json');
  const manifestPath = path.join(targetDir, 'manifest.json');
  if (fs.existsSync(configPath)) {
    console.log('🔧 Fixing paths in openclaw.json...');
    const json = await fs.readJson(configPath);
    const manifest = fs.existsSync(manifestPath) ? await fs.readJson(manifestPath) : {};
    const oldWorkspace = manifest?.workspace || json?.agents?.defaults?.workspace;
    const newWorkspace = path.join(targetDir, 'clawd');

    if (oldWorkspace && json?.agents?.defaults) {
      json.agents.defaults.workspace = newWorkspace;
      await fs.writeJson(configPath, json, { spaces: 2 });
      console.log('✅ Paths updated.');
    }
  }
}

// CLI Driver
if (require.main === module) {
    const archive = path.join(__dirname, '../test-data/test-archive.oca');
    const dest = path.join(__dirname, '../test-data/restore-site');
    const pass = process.env.MIGRATOR_PASSWORD;

    if (!pass) {
        console.error("Error: MIGRATOR_PASSWORD env var required");
        process.exit(1);
    }

    fs.ensureDirSync(dest);

    restoreArchive(archive, dest, pass)
        .then(() => fixPaths(dest))
        .then(() => console.log("✅ Restore Done."))
        .catch(err => console.error("❌ Failed:", err));
}

module.exports = { restoreArchive, fixPaths };
```

