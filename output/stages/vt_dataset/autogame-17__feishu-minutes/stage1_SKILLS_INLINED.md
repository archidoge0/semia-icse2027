# Feishu Minutes (妙记) Skill

Fetch info, stats, transcript, and media from Feishu Minutes.

## Usage

```bash
node skills/feishu-minutes/index.js process <minutes_token> --out <output_dir>
```

- `<minutes_token>`: The token from the Minutes URL (e.g., `mmcn...`).
- `--out`: Optional output directory (defaults to `memory/feishu_minutes/<token>`).

## Output
- `info.json`: Basic metadata.
- `stats.json`: View/Comment stats.
- `subtitle.json`: Raw transcript data.
- `transcript.md`: Readable transcript.
- `media.mp4`: Video/Audio recording.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "autogame-17",
  "slug": "feishu-minutes",
  "displayName": "feishu-minutes",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771155461535,
    "commit": "https://github.com/openclaw/skills/commit/94ec3c75da713c201af96dfea2482512974bcf5c"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1770791723713,
      "commit": "https://github.com/openclaw/skills/commit/69d48d289dfbb7763b53e3a2faaea56c446db563"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770118158749,
      "commit": "https://github.com/clawdbot/skills/commit/98e1d65beabf6dc5429189337c579711c783ab95"
    }
  ]
}
```

### index.js

```javascript
const fs = require('fs');
const path = require('path');
const yargs = require('yargs/yargs');
const { hideBin } = require('yargs/helpers');
const { getTenantAccessToken } = require('./lib/auth');
const fetch = require('node-fetch');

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
    
    if (data.code !== 0) {
        throw new Error(`API Error ${data.code}: ${data.msg}`);
    }
    return data.data;
}

// 1. Get Info
async function getInfo(token) {
    console.log(`Fetching Info for ${token}...`);
    const url = `https://open.feishu.cn/open-apis/minutes/v1/minutes/${token}`;
    return await apiRequest(url);
}

// 2. Get Statistics
async function getStats(token) {
    console.log(`Fetching Stats for ${token}...`);
    const url = `https://open.feishu.cn/open-apis/minutes/v1/minutes/${token}/statistics`;
    return await apiRequest(url);
}

// 3. Get Subtitle (Transcript)
async function getSubtitle(token) {
    console.log(`Fetching Subtitle for ${token}...`);
    const url = `https://open.feishu.cn/open-apis/minutes/v1/minutes/${token}/subtitle`;
    return await apiRequest(url);
}

// 4. Download Media (Video/Audio)
// Note: The 'info' endpoint usually returns the 'url' (video link). 
// If separate API needed, we'll explore. But usually 'url' in info is the playback/download link.
async function downloadMedia(url, destPath) {
    console.log(`Downloading Media from ${url}...`);
    const res = await fetch(url);
    if (!res.ok) throw new Error(`Download failed: ${res.statusText}`);
    
    const fileStream = fs.createWriteStream(destPath);
    await new Promise((resolve, reject) => {
        res.body.pipe(fileStream);
        res.body.on('error', reject);
        fileStream.on('finish', resolve);
    });
    console.log(`Saved to ${destPath}`);
}

async function main() {
    const argv = yargs(hideBin(process.argv))
        .command('process <token>', 'Process a Minutes token (Info, Stats, Subtitle, Download)', {
            out: { alias: 'o', type: 'string', description: 'Output directory' }
        })
        .demandCommand(1)
        .help()
        .argv;

    const command = argv._[0];
    const token = argv.token || argv._[1];
    const outDir = argv.out ? path.resolve(argv.out) : path.resolve(__dirname, '../../memory/feishu_minutes', token);

    if (!token) {
        console.error("Token required!");
        return;
    }

    if (command === 'process') {
        try {
            if (!fs.existsSync(outDir)) fs.mkdirSync(outDir, { recursive: true });

            // 1. Info
            const info = await getInfo(token);
            fs.writeFileSync(path.join(outDir, 'info.json'), JSON.stringify(info, null, 2));
            console.log(`Info saved.`);

            // 2. Stats
            try {
                const stats = await getStats(token);
                fs.writeFileSync(path.join(outDir, 'stats.json'), JSON.stringify(stats, null, 2));
                console.log(`Stats saved.`);
            } catch (e) { console.error(`Stats failed: ${e.message}`); }

            // 3. Subtitle
            try {
                const subtitle = await getSubtitle(token);
                fs.writeFileSync(path.join(outDir, 'subtitle.json'), JSON.stringify(subtitle, null, 2));
                
                // Convert to Markdown
                let md = `# ${info.minute?.basic_info?.topic || 'Minutes'}\n\n`;
                if (subtitle.paragraphs) {
                    subtitle.paragraphs.forEach(p => {
                        const time = new Date(p.start_time).toISOString().substr(11, 8);
                        const speaker = p.speaker || 'Unknown';
                        const text = p.sentences.map(s => s.content).join(' ');
                        md += `**[${time}] ${speaker}:** ${text}\n\n`;
                    });
                }
                fs.writeFileSync(path.join(outDir, 'transcript.md'), md);
                console.log(`Subtitle saved & converted.`);
            } catch (e) { console.error(`Subtitle failed: ${e.message}`); }

            // 4. Download Media
            // Note: The API 'url' might be the web player URL, not raw file.
            // Official docs say `GET /minutes/{token}` returns `video_url` (downloadable).
            // Let's check `info` structure.
            const videoUrl = info.minute?.basic_info?.video_url || info.video_url;
            if (videoUrl) {
                const ext = 'mp4'; // Default to mp4
                await downloadMedia(videoUrl, path.join(outDir, `media.${ext}`));
            } else {
                console.warn("No video_url found in Info response.");
            }

            console.log(`\n✅ All Done! Output: ${outDir}`);

        } catch (e) {
            console.error(`Error: ${e.message}`);
        }
    }
}

main();
```

### lib/auth.js

```javascript
const fs = require('fs');
const path = require('path');

// Robust .env loading
const possibleEnvPaths = [
  path.resolve(process.cwd(), '.env'),
  path.resolve(__dirname, '../../../.env'),
  path.resolve(__dirname, '../../../../.env')
];

let envLoaded = false;
for (const envPath of possibleEnvPaths) {
  if (fs.existsSync(envPath)) {
    try {
      require('dotenv').config({ path: envPath });
      envLoaded = true;
      break;
    } catch (e) {
      // Ignore load error
    }
  }
}

let tokenCache = {
  token: null,
  expireTime: 0
};

function loadConfig() {
  const configPath = path.join(__dirname, '../config.json');
  let config = {};
  if (fs.existsSync(configPath)) {
    try {
      config = JSON.parse(fs.readFileSync(configPath, 'utf8'));
    } catch (e) {
      console.error("Failed to parse config.json");
    }
  }
  
  return {
    app_id: process.env.FEISHU_APP_ID || config.app_id,
    app_secret: process.env.FEISHU_APP_SECRET || config.app_secret
  };
}

// Unified Token Cache (Shared with feishu-card and feishu-sticker)
const TOKEN_CACHE_FILE = path.resolve(__dirname, '../../../memory/feishu_token.json');

async function getTenantAccessToken(forceRefresh = false) {
  const now = Math.floor(Date.now() / 1000);

  // Try to load from disk first
  if (!forceRefresh && !tokenCache.token && fs.existsSync(TOKEN_CACHE_FILE)) {
    try {
      const saved = JSON.parse(fs.readFileSync(TOKEN_CACHE_FILE, 'utf8'));
      // Handle both 'expire' (standard) and 'expireTime' (legacy)
      const expiry = saved.expire || saved.expireTime;
      if (saved.token && expiry > now) {
        tokenCache.token = saved.token;
        tokenCache.expireTime = expiry; // Keep internal consistency
      }
    } catch (e) {
      // Ignore corrupted cache
    }
  }

  // Force Refresh: Delete memory cache and file cache
  if (forceRefresh) {
    tokenCache.token = null;
    tokenCache.expireTime = 0;
    try { if (fs.existsSync(TOKEN_CACHE_FILE)) fs.unlinkSync(TOKEN_CACHE_FILE); } catch(e) {}
  }

  if (tokenCache.token && tokenCache.expireTime > now) {
    return tokenCache.token;
  }

  const config = loadConfig();
  if (!config.app_id || !config.app_secret) {
    throw new Error("Missing app_id or app_secret. Please set FEISHU_APP_ID and FEISHU_APP_SECRET environment variables or create a config.json file.");
  }

  let lastError;
  for (let attempt = 1; attempt <= 3; attempt++) {
    try {
      const response = await fetch('https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          "app_id": config.app_id,
          "app_secret": config.app_secret
        }),
        timeout: 5000 // 5s timeout
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const data = await response.json();

      if (data.code !== 0) {
        throw new Error(`Failed to get tenant_access_token: ${data.msg}`);
      }

      tokenCache.token = data.tenant_access_token;
      tokenCache.expireTime = now + data.expire - 60; // Refresh 1 minute early

      // Persist to disk (Unified Format)
      try {
        const cacheDir = path.dirname(TOKEN_CACHE_FILE);
        if (!fs.existsSync(cacheDir)) {
          fs.mkdirSync(cacheDir, { recursive: true });
        }
        // Save using 'expire' to match other skills
        fs.writeFileSync(TOKEN_CACHE_FILE, JSON.stringify({
             token: tokenCache.token,
             expire: tokenCache.expireTime
        }, null, 2));
      } catch (e) {
        console.error("Failed to save token cache:", e.message);
      }

      return tokenCache.token;

    } catch (error) {
      lastError = error;
      if (attempt < 3) {
        const delay = 1000 * Math.pow(2, attempt - 1);
        await new Promise(resolve => setTimeout(resolve, delay));
      }
    }
  }

  throw lastError || new Error("Failed to retrieve access token after retries");
}

module.exports = {
  getTenantAccessToken
};
```

### package.json

```json
{
  "name": "feishu-minutes",
  "version": "1.0.0",
  "description": "Fetch info, subtitle, and media from Feishu Minutes (Yi)",
  "main": "index.js",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "dependencies": {
    "dotenv": "^16.3.1",
    "node-fetch": "^2.7.0",
    "yargs": "^17.7.2"
  }
}
```

