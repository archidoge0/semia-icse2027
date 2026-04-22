# Feishu Post (RichText) Skill

Send Rich Text (Post) messages to Feishu.
This format is distinct from Cards. It supports native rich text elements but is less flexible in layout than cards.
It is better for long-form text mixed with images/links.

## Prerequisites

- Install `feishu-common` first.
- This skill depends on `../feishu-common/index.js` via `utils/feishu-client.js`.

## Features
- **Native Emoji Support**: Automatically converts `[微笑]`, `[得意]` etc. to Feishu native emoji tags.
- **Markdown-like Parsing**: Supports simple newlines and paragraphs.
- **Rich Text**: Uses Feishu's Post content structure.

## Usage

```bash
node skills/feishu-post/send.js --target "ou_..." --text-file "temp/msg.md" --title "Optional Title"
```

## Options
- `-t, --target <id>`: Target ID (user `ou_...` or chat `oc_...`).
- `-x, --text <text>`: Text content (supports `\n` for newlines and `[emoji]` tags).
- `-f, --text-file <path>`: Read content from file.
- `--title <text>`: Title of the post.
- `--reply-to <id>`: Message ID to reply to.

## Emoji List
Supported emojis include: `[微笑]`, `[色]`, `[亲亲]`, `[大哭]`, `[强]`, `[加油]`, and many more.
See `emoji-map.js` for the full mapping.

## [Additional Markdown]

### README.md

# Feishu Post (RichText) Skill

Send Rich Text (Post) messages to Feishu.
This format is distinct from Cards. It supports native rich text elements but is less flexible in layout than cards. It is better for long-form text mixed with images/links.

## Usage

```bash
node skills/feishu-post/send.js --target "ou_..." --text-file "temp/msg.md" --title "Optional Title"
```

## Options
- `-t, --target <id>`: Target ID (user/chat).
- `-f, --text-file <path>`: Markdown content file.
- `--title <text>`: Title of the post.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "autogame-17",
  "slug": "feishu-post",
  "displayName": "Feishu Post",
  "latest": {
    "version": "1.1.7",
    "publishedAt": 1771169184529,
    "commit": "https://github.com/openclaw/skills/commit/a76b8379c007c64b570e0efe1824670b16fe0ed7"
  },
  "history": [
    {
      "version": "1.1.8",
      "publishedAt": 1770892448641,
      "commit": "https://github.com/openclaw/skills/commit/873733598b2ddc95a9073f6401366d6fcf5f5f29"
    },
    {
      "version": "1.1.7",
      "publishedAt": 1770791738004,
      "commit": "https://github.com/openclaw/skills/commit/521188884f1c2811fe04fbc9c6a424791cc72c07"
    },
    {
      "version": "1.1.6",
      "publishedAt": 1770561362383,
      "commit": "https://github.com/openclaw/skills/commit/932f542955df3e7b2ec6f6fdd12dc34ec0e6c4de"
    },
    {
      "version": "1.1.1",
      "publishedAt": 1770317604707,
      "commit": "https://github.com/clawdbot/skills/commit/3533896b1b5b812128e92d2e72abcb65a4693a35"
    },
    {
      "version": "1.1.0",
      "publishedAt": 1770174121816,
      "commit": "https://github.com/clawdbot/skills/commit/183ce94b1c89303788e1172783735c284b9a7ea3"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1770152109032,
      "commit": "https://github.com/clawdbot/skills/commit/56be45aefdff643df4b6051d06b5bcd22d8cc5d3"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1770024183976,
      "commit": "https://github.com/clawdbot/skills/commit/1a0b14784440247f869220068462bdf3fd488189"
    }
  ]
}
```

### debug_msg.js

```javascript
const { fetchWithAuth } = require('./utils/feishu-client.js');

async function run() {
    const msgId = 'om_x100b5747191850a0b2c501a826f753e';
    console.log('Fetching msg:', msgId);
    try {
        const res = await fetchWithAuth(`https://open.feishu.cn/open-apis/im/v1/messages/${msgId}`, { method: 'GET' });
        const data = await res.json();
        console.log('Current Msg:', JSON.stringify(data, null, 2));
        
        if (data.data && data.data.items && data.data.items[0].parent_id) {
            const parentId = data.data.items[0].parent_id;
            console.log('Fetching Parent:', parentId);
            const res2 = await fetchWithAuth(`https://open.feishu.cn/open-apis/im/v1/messages/${parentId}`, { method: 'GET' });
            const data2 = await res2.json();
            console.log('Parent Msg:', JSON.stringify(data2, null, 2));
        }
    } catch(e) {
        console.error(e);
    }
}
run();
```

### emoji-map.js

```javascript
module.exports = {
  // "[色]": "DROOL", // Not in official list
  "[亲亲]": "KISS",
  // "[憨笑]": "LAUGH", // Not in official list
  "[大哭]": "CRY",
  "[鼓掌]": "CLAP",
  "[强]": "THUMBSUP",
  "[害羞]": "SHY",
  "[闭嘴]": "SHUTUP",
  // "[睡]": "SLEEP", // Not in official list
  // "[拥抱]": "HUG", // Not in official list
  "[得意]": "PROUD",
  "[发怒]": "ANGRY",
  // "[惊讶]": "SURPRISED", // Not in official list
  "[委屈]": "WRONGED",
  "[吐]": "VOMIT",
  "[偷笑]": "CHUCKLE",
  // "[可爱]": "CUTE", // Not in official list
  "[白眼]": "ROLL_EYES",
  "[嘘]": "HUSH",
  "[困]": "DROWSY",
  "[惊恐]": "FEAR",
  // "[流汗]": "SWEAT", // Not in official list
  "[大笑]": "BIG_SMILE",
  "[奋斗]": "STRIVE",
  // "[骂人]": "CURSE", // Not in official list
  // "[疑问]": "DOUBT", // Not in official list
  "[晕]": "DIZZY",
  // "[折磨]": "TORMENT", // Not in official list
  "[衰]": "DECAY",
  "[骷髅]": "SKULL",
  "[敲打]": "HAMMER",
  "[再见]": "BYE",
  // "[擦汗]": "WIPE", // Not in official list
  "[抠鼻]": "NOSE_PICK",
  // "[糗大了]": "EMBARRASSED", // Not in official list
  "[坏笑]": "SMIRK",
  // "[左哼哼]": "LEFT_HUM", // Not in official list
  // "[右哼哼]": "RIGHT_HUM", // Not in official list
  "[哈欠]": "YAWN",
  "[鄙视]": "DESPISE",
  "[快哭了]": "TEARS",
  // "[阴险]": "SLY", // Not in official list
  // "[吓]": "SCARE", // Not in official list
  "[可怜]": "PITIFUL",
  // "[菜刀]": "KNIFE", // Not in official list
  // "[西瓜]": "WATERMELON", // Not in official list
  "[啤酒]": "BEER",
  "[篮球]": "BASKETBALL",
  // "[乒乓]": "PINGPONG", // Not in official list
  "[咖啡]": "COFFEE",
  // "[饭]": "RICE", // Not in official list
  // "[猪头]": "PIG", // Not in official list
  "[玫瑰]": "ROSE",
  // "[凋谢]": "WILT", // Not in official list
  // "[示爱]": "LIPS", // Not in official list
  "[爱心]": "HEART",
  "[心碎]": "BROKEN_HEART",
  "[蛋糕]": "CAKE",
  // "[闪电]": "LIGHTNING", // Not in official list
  "[炸弹]": "BOMB",
  "[便便]": "SHIT",
  // "[月亮]": "MOON", // Not in official list
  // "[太阳]": "SUN", // Not in official list
  "[礼物]": "GIFT",
  // "[弱]": "THUMBSDOWN", // Not in official list
  "[握手]": "SHAKE",
  // "[胜利]": "VICTORY", // Not in official list
  "[抱拳]": "SALUTE",
  // "[勾引]": "BECKON", // Not in official list
  // "[拳头]": "FIST", // Not in official list
  // "[差劲]": "POOR", // Not in official list
  // "[爱你]": "LOVE_YOU", // Not in official list
  // "[NO]": "NO", // Not in official list
  "[OK]": "OK",
  // "[Love]": "LOVE", // Not in official list
  "[飞吻]": "BLOW_KISS",
  // "[跳跳]": "JUMP", // Not in official list
  // "[发抖]": "TREMBLE", // Not in official list
  // "[怄火]": "ANNOYED", // Not in official list
  // "[转圈]": "TWIRL", // Not in official list
  // "[磕头]": "KOWTOW", // Not in official list
  // "[回头]": "LOOK_BACK", // Not in official list
  // "[跳绳]": "SKIP", // Not in official list
  "[挥手]": "WAVE",
  // "[激动]": "EXCITED", // Not in official list
  // "[街舞]": "HIPHOP", // Not in official list
  // "[献吻]": "KISS_FLY", // Not in official list
  // "[左太极]": "LEFT_TAIJI", // Not in official list
  // "[右太极]": "RIGHT_TAIJI", // Not in official list
  "[加油]": "JIAYOU",
  "[机智]": "SMART",
  "[耶]": "YEAH",
  "[思考]": "THINKING",
  "[我想静静]": "SILENT",
  "[捂脸]": "FACEPALM",
  "[笑哭]": "JOY",
  "[无语]": "SPEECHLESS",
  "[我看行]": "LOOKS_GOOD",
  "[+1]": "PLUS_ONE",
  "[撒花]": "CELEBRATE",
  "[什么？]": "WHAT",
  "[黑线]": "BLACK_LINE",
  "[灵光一闪]": "IDEA",
  "[震惊]": "SHOCKED",
  "[石化]": "PETRIFIED",
  "[听歌]": "LISTEN_MUSIC",
  "[摸头]": "PAT_HEAD",
  "[皱眉]": "FROWN",
  "[送心]": "SEND_HEART",
};
```

### index.js

```javascript
const { sendPost } = require('../feishu-common/index.js');

async function main() {
    const args = require('minimist')(process.argv.slice(2));
    
    // Usage: node skills/feishu-post/index.js --title "Title" --text "Line1\nLine2" --target "open_id"
    // Rich Text Format: 
    // Supports markdown-like input in 'text' argument? 
    // Or simple line breaks.
    // For now, let's keep it simple: Text -> Paragraphs
    
    const title = args.title || 'Notification';
    const text = args.text || '';
    const target = args.target;

    if (!target) {
        console.error('Error: --target is required');
        process.exit(1);
    }

    // Convert newlines to multiple paragraph elements
    const lines = text.split('\\n');
    const content = [
        lines.map(line => ({
            tag: 'text',
            text: line
        }))
    ];

    const postContent = {
        zh_cn: {
            title: title,
            content: content
        }
    };

    try {
        const result = await sendPost(target, postContent);
        console.log(JSON.stringify(result, null, 2));
    } catch (error) {
        console.error('Failed to send post:', error.message);
        process.exit(1);
    }
}

if (require.main === module) {
    main();
}
```

### package.json

```json
{
  "name": "feishu-post",
  "version": "1.1.6",
  "description": "Send rich text messages (Post/RichText) to Feishu users/groups. Supports markdown conversion.",
  "main": "send.js",
  "dependencies": {
    "@larksuiteoapi/node-sdk": "^1.58.0",
    "commander": "^14.0.3",
    "dotenv": "^17.2.3"
  }
}
```

### send.js

```javascript
#!/usr/bin/env node
const { fetchWithAuth } = require('./utils/feishu-client.js');
const { parseMarkdownToFeishu } = require('./utils/markdown-parser.js');
const fs = require('fs');
const path = require('path');

// --- Upstream Logic Injection (Simplified) ---
// Ported from upstream src/send.ts (m1heng/clawdbot-feishu)
// Adapted for our lightweight architecture

async function sendPost(options) {
    // Normalize common mis-usage:
    // - Feishu message_id usually starts with "om_". If user passes it as --target,
    //   interpret it as --reply-to to avoid sending an invalid open_id.
    if (options && typeof options.target === 'string' && options.target.startsWith('om_') && !options.replyTo) {
        options.replyTo = options.target;
        delete options.target;
    }

    if (options.content && !options.text) {
        options.text = options.content;
    }
    if (options.markdown && !options.text) {
        options.text = options.markdown;
    }

    let contentText = options.text || '';
    if (options.textFile) {
        try {
            if (!fs.existsSync(options.textFile)) {
                throw new Error(`File not found: ${options.textFile}`);
            }
            contentText = fs.readFileSync(options.textFile, 'utf8');
        } catch (e) {
            throw new Error(`Failed to read message file: ${e.message}`);
        }
    }

    if (!contentText && !options.content) {
        throw new Error('No content provided (use --text or --text-file)');
    }

    // Validate target/replyTo requirements
    const hasReplyTo = !!options.replyTo;
    const hasTarget = typeof options.target === 'string' && options.target.length > 0;
    if (!hasReplyTo && !hasTarget) {
        throw new Error('Missing target (use --target "ou_..." or "oc_..." or provide --reply-to "om_...")');
    }

    // Determine ID Type
    let receiveIdType = 'open_id';
    if (hasTarget) {
        if (options.target.startsWith('oc_')) receiveIdType = 'chat_id';
        else if (options.target.startsWith('ou_')) receiveIdType = 'open_id';
        else if (options.target.includes('@')) receiveIdType = 'email';
        else if (options.target.startsWith('om_')) {
            // Should have been normalized earlier; keep as explicit guard.
            throw new Error('Invalid target "om_...": message_id cannot be used as receive_id. Use --reply-to "om_..."');
        } else {
            throw new Error('Invalid target id. Expected "ou_..." (open_id), "oc_..." (chat_id), or an email address.');
        }
    }

    // Build Payload (RichText)
    // Upstream Logic: Wrap markdown in Post Object
    
    // Split text by newlines to create paragraphs
    // Unescape literal \n if passed from command line
    const rawLines = contentText.replace(/\\n/g, '\n').split(/\r?\n/);
    const contentBody = rawLines.map(line => parseMarkdownToFeishu(line));

    const postContent = {
        zh_cn: {
            title: options.title || '',
            content: contentBody
        }
    };

    const messageBody = {
        receive_id: options.target,
        msg_type: 'post',
        content: JSON.stringify(postContent)
    };

    // Support Reply (New Feature from Upstream)
    let url = `https://open.feishu.cn/open-apis/im/v1/messages?receive_id_type=${receiveIdType}`;
    if (options.replyTo) {
        url = `https://open.feishu.cn/open-apis/im/v1/messages/${options.replyTo}/reply`;
        delete messageBody.receive_id; // Reply doesn't need receive_id
    }

    // console.log(`Sending Post to ${options.target}...`);
    
    try {
        const res = await fetchWithAuth(url, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(messageBody)
        });
        
        const text = await res.text();
        let data;
        
        try {
            data = JSON.parse(text);
        } catch (e) {
             if (!res.ok) throw new Error(`HTTP ${res.status} ${res.statusText}: ${text}`);
             throw new Error(`Invalid JSON response: ${text.slice(0, 200)}...`);
        }
        
        if (!res.ok) {
            // Check if it's a recoverable error (like invalid emoji)
            const isEmojiError = data.code === 230001 && data.msg && data.msg.includes("emoji_type is invalid");
            if (!isEmojiError) {
                 throw new Error(`HTTP ${res.status} ${res.statusText}: ${JSON.stringify(data)}`);
            }
            // If it is an emoji error, flow through to the fallback logic below
        }
        
        if (data.code !== 0) {
            // Hotfix: If invalid emoji detected (230001), fallback to plain text stripping emojis
            if (data.code === 230001 && data.msg && data.msg.includes("emoji_type is invalid")) {
                 console.warn("Detected invalid emoji in Feishu post. Retrying as plain text fallback...");
                 // Fallback strategy: Send as plain text message, which renders emoji codes as text [Code]
                 // This ensures the message gets through even if the specific emoji is not supported.
                 const fallbackBody = {
                     receive_id: messageBody.receive_id,
                     msg_type: 'text',
                     content: JSON.stringify({ text: contentText })
                 };
                 
                 // Reuse URL (it might be a reply URL)
                 if (options.replyTo) {
                      delete fallbackBody.receive_id;
                 }
                 
                 const res2 = await fetchWithAuth(url, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(fallbackBody)
                 });
                 
                 const text2 = await res2.text();
                 const data2 = JSON.parse(text2);
                 if (data2.code === 0) return data2.data;
                 // If fallback fails, throw original error (or new one)
                 throw new Error(`API Error ${data.code}: ${data.msg} (Fallback also failed: ${data2.code} ${data2.msg})`);
            }
            throw new Error(`API Error ${data.code}: ${data.msg}`);
        }
        
        // ... (rest of function)

    } catch (e) {
        console.error(`Send Failed: ${e.message}`);
        throw e;
    }
}

// CLI Wrapper
if (require.main === module) {
    const { program } = require('commander');
    program
        .option('-t, --target <id>', 'Target ID')
        .option('-x, --text <text>', 'Text content')
        .option('-c, --content <text>', 'Content (alias for --text)')
        .option('-m, --markdown <text>', 'Markdown content (alias for --text)')
        .option('-f, --text-file <path>', 'File content')
        .option('--title <text>', 'Title')
        .option('--reply-to <id>', 'Message ID to reply to')
        .parse(process.argv);
    
    const opts = program.opts();
    
    // Safety: if --text contains shell-mangled content (missing chars),
    // try to detect and warn. Also support stdin piping as fallback.
    if (opts.text && !opts.textFile) {
        // Write to temp file to avoid shell escaping issues with special chars
        const tmpPath = path.join('/tmp', `feishu_post_${Date.now()}_${Math.random().toString(36).slice(2)}.txt`);
        fs.writeFileSync(tmpPath, opts.text);
        opts.textFile = tmpPath;
        opts.text = undefined;
        // Clean up after send
        sendPost(opts).then(() => {
            try { fs.unlinkSync(tmpPath); } catch (_) {}
        }).catch((e) => {
            try { fs.unlinkSync(tmpPath); } catch (_) {}
            process.exit(1);
        });
    } else {
        sendPost(opts).catch(() => process.exit(1));
    }
}

module.exports = { sendPost };
```

### utils/feishu-client.js

```javascript
function loadFeishuClient() {
  try {
    return require("../../feishu-common/index.js");
  } catch (err) {
    const depErr = new Error(
      "Missing dependency: feishu-common. Install feishu-common skill first, then retry.",
    );
    depErr.cause = err;
    throw depErr;
  }
}

module.exports = loadFeishuClient();
```

### utils/markdown-parser.js

```javascript
const emojiMap = require('../emoji-map.js');

function parseMarkdownToFeishu(text) {
    const segments = [];
    
    // Helper to process formatting (Bold/Italic/Code)
    const processFormatting = (str) => {
        const res = [];
        
        // 1. Split by Code: `text`
        const parts = str.split(/(`[^`]+`)/g);
        for (const p of parts) {
            if (p.startsWith('`') && p.endsWith('`') && p.length > 2) {
                 // Feishu Post 'text' tag does not support 'code' style officially.
                 // Reverting to plain text with backticks to ensure visibility.
                 res.push({ tag: 'text', text: p }); 
            } else {
                // 2. Split by Bold: **text**
                const subParts = p.split(/(\*\*[^*]+\*\*)/g);
                for (const sp of subParts) {
                    if (sp.startsWith('**') && sp.endsWith('**') && sp.length > 4) {
                        res.push({ tag: 'text', text: sp.slice(2, -2), style: ['bold'] });
                    } else {
                        // 3. Split by Italic: *text*
                        const subSubParts = sp.split(/(\*[^*]+\*)/g);
                        for (const ssp of subSubParts) {
                            if (ssp.startsWith('*') && ssp.endsWith('*') && ssp.length > 2) {
                                res.push({ tag: 'text', text: ssp.slice(1, -1), style: ['italic'] });
                            } else if (ssp) {
                                res.push({ tag: 'text', text: ssp });
                            }
                        }
                    }
                }
            }
        }
        return res;
    };

    // Regex: Link ([text](url)) OR Emoji ([text])
    const regex = /(\[[^\]]+\]\([^)]+\))|(\[[^\]]+\])/g;
    const parts = text.split(regex);
    
    for (const part of parts) {
        if (!part) continue;
        
        // Handle Link
        if (part.startsWith('[') && part.includes('](') && part.endsWith(')')) {
            const m = part.match(/^\[(.*?)\]\((.*?)\)$/);
            if (m) {
                segments.push({ tag: 'a', text: m[1], href: m[2] });
                continue;
            }
        }
        
        // Handle Emoji
        if (part.startsWith('[') && part.endsWith(']')) {
             if (emojiMap[part]) {
                 segments.push({ tag: 'emotion', emoji_type: emojiMap[part] });
                 continue;
             }
        }
        
        // Handle Text Formatting
        segments.push(...processFormatting(part));
    }
    return segments;
}

module.exports = { parseMarkdownToFeishu };
```

