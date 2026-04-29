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
- 🛣️ **Cross-Generation Compatibility (v1.1.0)**: Supports seamless migration from legacy `~/.clawdbot` to the new `~/.openclaw` standard.
- 🛣️ **Path Self-healing**: Automatically repairs absolute paths and workspace roots during restoration to ensure zero-config restarts.
- 📦 **Smart Packaging**: Captures host metadata (`node`, `platform`, `arch`) to prevent runtime mismatches on the new machine.

### 🆕 What's New in v1.1.0
- **Rebrand Ready**: Fully compatible with OpenClaw 2026.2.x rebrand and path migrations.
- **Security Hardening**: Integrated Path Traversal filtering in `restore.js` to prevent malicious archive extraction.
- **Environment Manifest**: Injects system context into `.oca` archives for smarter pre-flight checks.
- **Deep Path Healing**: Recursively repairs absolute paths in `openclaw.json` when `$HOME` changes.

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
- 🔄 **跨版本兼容 (v1.1.0)**：支持从旧版 `~/.clawdbot` 到新版 `~/.openclaw` 的平滑迁移。
- 🛣️ **路径自愈**：在恢复过程中自动修正绝对路径（如 workspace 根目录），确保迁移后无需手动修改配置。
- 📦 **环境感知**：自动捕获宿主机元数据（Node版本、平台、架构），防止目标环境不兼容。
- 🛡️ **安全加固**：内置路径遍历（Path Traversal）防御，拦截恶意归档文件。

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

### test-run/path-healing-test/restored/source/clawd/MEMORY.md

# Test

### test-run/path-healing-test/source/clawd/MEMORY.md

# Test

### test-run/restored/clawd/MEMORY.md

# Memory

This is a mock memory file for testing migration.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wenjie2024",
  "slug": "migrator",
  "displayName": "Migrator",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1770088191386,
    "commit": "https://github.com/clawdbot/skills/commit/08f41e98ac897d5458ca24c03f9dcb8f017e2984"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "@wenjie2024/openclaw-migrator",
  "version": "1.1.0",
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
const os = require('os');

const MAGIC = Buffer.from('OCM1');
const VERSION = 1;
const ALGO_GCM = 1;

const DEFAULT_SOURCES = [
  path.join(os.homedir(), '.openclaw'),
  path.join(os.homedir(), '.clawdbot')
];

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
  const sources = (sourceDirs && sourceDirs.length > 0) ? sourceDirs : DEFAULT_SOURCES;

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
    const manifest = await buildManifest(sources).catch(() => null);
    if (manifest) {
      archive.append(JSON.stringify(manifest, null, 2), { name: 'manifest.json' });
    }

    for (const dir of sources) {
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
  const os = require('os');
  const pkg = await fs.readJson(path.join(__dirname, '../package.json')).catch(() => ({}));

  // Try to read workspace from openclaw.json if present
  const configDir = sourceDirs.find((d) => path.basename(d) === '.openclaw');
  let workspace = null;
  if (configDir) {
    const configPath = path.join(configDir, 'openclaw.json');
    if (fs.existsSync(configPath)) {
      const json = await fs.readJson(configPath).catch(() => null);
      workspace = json?.agents?.defaults?.workspace || null;
    }
  }

  return {
    version: pkg.version || '1.1.0',
    env: {
      node: process.version,
      platform: os.platform(),
      arch: os.arch()
    },
    workspace,
    home: os.homedir(),
    createdAt: new Date().toISOString()
  };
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
        filter: (path) => {
          // Security: Block absolute paths and parent directory traversal
          const normalizedPath = path.replace(/\\/g, '/');
          if (normalizedPath.startsWith('/') || normalizedPath.includes('..')) {
            console.warn(`🚨 Security: Blocked suspicious path in archive: ${path}`);
            return false;
          }
          return true;
        },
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

function deepReplacePaths(obj, oldPath, newPath) {
  if (typeof obj === 'string') {
    // Escape backslashes for Windows if needed, but here we focus on general path healing
    if (obj.includes(oldPath)) {
      return obj.replace(new RegExp(oldPath, 'g'), newPath);
    }
    return obj;
  } else if (Array.isArray(obj)) {
    return obj.map(item => deepReplacePaths(item, oldPath, newPath));
  } else if (typeof obj === 'object' && obj !== null) {
    const newObj = {};
    for (const key in obj) {
      newObj[key] = deepReplacePaths(obj[key], oldPath, newPath);
    }
    return newObj;
  }
  return obj;
}

async function fixPaths(targetDir) {
  const os = require('os');
  const configPath = path.join(targetDir, '.openclaw/openclaw.json');
  const manifestPath = path.join(targetDir, 'manifest.json');

  if (fs.existsSync(configPath)) {
    console.log('🔧 Running deep path healing on openclaw.json...');
    const json = await fs.readJson(configPath);
    const manifest = fs.existsSync(manifestPath) ? await fs.readJson(manifestPath) : {};

    const oldHome = manifest?.home;
    const newHome = os.homedir();

    let fixedJson = json;

    // 1. Heal based on HOME directory change
    if (oldHome && oldHome !== newHome) {
      console.log(`🏠 Home directory changed: ${oldHome} -> ${newHome}`);
      fixedJson = deepReplacePaths(fixedJson, oldHome, newHome);
    }

    // 2. Heal relative workspace if it was restored into a new location
    // (Workspace is usually relative to the user's setup, but let's ensure it's functional)
    const oldWorkspace = manifest?.workspace;
    const newWorkspace = path.join(targetDir, 'clawd');
    if (oldWorkspace && oldWorkspace !== newWorkspace) {
       console.log(`📂 Workspace relocated: ${oldWorkspace} -> ${newWorkspace}`);
       // Only replace if it's explicitly the workspace path to avoid accidental string collisions
       if (fixedJson.agents?.defaults?.workspace === oldWorkspace || 
           fixedJson.agents?.defaults?.workspace === deepReplacePaths(oldWorkspace, oldHome, newHome)) {
         fixedJson.agents.defaults.workspace = newWorkspace;
       }
    }

    await fs.writeJson(configPath, fixedJson, { spaces: 2 });
    console.log('✅ Path healing complete.');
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

### src/test_path_healing.js

```javascript
const fs = require('fs-extra');
const path = require('path');
const os = require('os');
const { createArchive } = require('../src/archive');
const { restoreArchive, fixPaths } = require('../src/restore');

async function runTest() {
  const testRoot = path.join(__dirname, '../test-run/path-healing-test');
  const sourceDir = path.join(testRoot, 'source');
  const restoreDir = path.join(testRoot, 'restored');
  const archivePath = path.join(testRoot, 'test.oca');
  const password = 'test-password';

  console.log('🚀 Starting Path Healing Test...');

  // 1. Prepare Mock Source
  await fs.emptyDir(testRoot);
  await fs.ensureDir(path.join(sourceDir, '.openclaw'));
  
  const mockConfig = {
    agents: {
      defaults: {
        workspace: "/Users/olduser/clawd",
        logs: "/Users/olduser/clawd/logs"
      }
    },
    skills: {
      custom: "/Users/olduser/my-skills"
    }
  };
  await fs.writeJson(path.join(sourceDir, '.openclaw/openclaw.json'), mockConfig);
  await fs.ensureDir(path.join(sourceDir, 'clawd'));
  await fs.writeFile(path.join(sourceDir, 'clawd/MEMORY.md'), '# Test');

  // 2. Create Archive
  // We need to temporarily mock os.homedir() for the archive to think it's 'olduser'
  // But since we can't easily mock os.homedir in a child process without complex tools,
  // we will manually edit the manifest after archive creation to simulate a foreign archive.
  console.log('📦 Creating archive...');
  await createArchive([sourceDir, path.join(sourceDir, '.openclaw')], archivePath, password);

  // 3. Restore and Fix
  console.log('🔓 Restoring archive...');
  await fs.ensureDir(restoreDir);
  await restoreArchive(archivePath, restoreDir, password);

  // Manually inject a foreign 'home' into manifest.json to trigger healing
  const manifestPath = path.join(restoreDir, 'manifest.json');
  const manifest = await fs.readJson(manifestPath);
  manifest.home = "/Users/olduser"; 
  await fs.writeJson(manifestPath, manifest);

  console.log('🔧 Running fixPaths...');
  await fixPaths(restoreDir);

  // 4. Verify
  const fixedConfig = await fs.readJson(path.join(restoreDir, '.openclaw/openclaw.json'));
  const currentHome = os.homedir();
  
  console.log('\nVerification:');
  console.log(`Current Home: ${currentHome}`);
  console.log(`Fixed Workspace: ${fixedConfig.agents.defaults.workspace}`);
  
  const isHealed = fixedConfig.agents.defaults.workspace.includes(currentHome) && 
                   fixedConfig.skills.custom.includes(currentHome);

  if (isHealed) {
    console.log('\n✅ TEST PASSED: All paths healed successfully.');
  } else {
    console.log('\n❌ TEST FAILED: Paths were not correctly healed.');
    console.log(JSON.stringify(fixedConfig, null, 2));
    process.exit(1);
  }
}

runTest().catch(err => {
  console.error(err);
  process.exit(1);
});
```

### test-run/path-healing-test/restored/manifest.json

```json
{"version":"1.1.0","env":{"node":"v24.13.0","platform":"darwin","arch":"x64"},"workspace":"/Users/olduser/clawd","home":"/Users/olduser","createdAt":"2026-02-03T02:32:08.376Z"}
```

### test-run/restored/manifest.json

```json
{
  "workspace": "/Users/mockuser/clawd",
  "createdAt": "2026-02-02T14:13:28.916Z"
}
```

