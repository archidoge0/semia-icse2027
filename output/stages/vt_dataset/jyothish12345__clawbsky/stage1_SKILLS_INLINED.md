---
name: clawbsky
version: 1.1.2
description: Advanced Bluesky CLI with support for media (images/video), thread creation, and automated growth tools like non-mutual following cleanup.
homepage: https://github.com/jyothish12345/Clawbsky
metadata:
  openclaw:
    requires:
      env:
        - BLUESKY_HANDLE
        - BLUESKY_APP_PASSWORD
      bins:
        - ffmpeg
        - ffprobe
    primaryEnv: BLUESKY_APP_PASSWORD
---

# 🦞 clawbsky

A full-featured, professional Bluesky CLI designed for power users and automation. 

## ✨ Key Features

- **Media Support**: Post images and videos with automatic metadata/aspect ratio detection.
- **Growth Tools**: Identify and unfollow accounts that don't follow you back (`unfollow-non-mutuals`).
- **Thread Management**: Create long threads automatically from multiple text strings.
- **Search & Explore**: Deep search for posts, users, and hashtags.
- **Moderation**: Quick block, mute, and notification management.

## 🚀 Setup

1. **Get an App Password**: Go to [Bluesky Settings](https://bsky.app/settings/app-passwords) and create a new App Password. **NEVER** use your main account password.
2. **Install**:
   ```bash
   npm install
   ```
3. **Configure**:
   ```bash
   clawbsky login
   ```

## 🛠 Commands

### Growth & Maintenance
```bash
clawbsky unfollow-non-mutuals -n 50 # Unfollow top 50 non-mutuals
clawbsky follow-all "Query" -n 20   # Auto-follow users matching a topic
```

### Posting & Threads
```bash
clawbsky post "Text" [media...]          # Create a post
clawbsky thread "Part 1" "Part 2" ...     # Create a multi-post thread
clawbsky quote <uri> "My thoughts"      # Quote a post
```

### Reading
```bash
clawbsky home -n 20              # View your timeline
clawbsky user <handle>           # Inspect a profile
clawbsky user-posts <handle>     # View user's recent activity
clawbsky thread <uri>            # Read a full conversation branch
```

### Engagement & Moderation
```bash
clawbsky like/repost <uri>       # Engage with content
clawbsky block/mute <handle>     # Manage your boundaries
clawbsky notifications           # Check recent interactions
```

## 💡 Advanced Usage

### Global Options
- `--json`: Get raw data for piping to other tools.
- `--plain`: Disable emojis and formatting for cleaner logs.
- `-n <count>`: Limit results (default: 10).
- `--dry-run`: Preview actions (like unfollowing) without executing.

## 🛡 Safety & Ethics

Clawbsky provides powerful automation tools. To protect your account and the Bluesky community:

1. **Be Human**: Do not use `follow-all` to search and follow thousands of users daily. This is considered spam and will lead to an **account ban**.
2. **Respect Limits**: Use `unfollow-non-mutuals` for periodic maintenance, not for "follow/unfollow" churning.
3. **App Passwords**: Only use App Passwords. If you suspect your credentials have been compromised, revoke the App Password immediately in your Bluesky settings.
4. **Rate Limiting**: The tool includes built-in delays (1s/follow) to prevent hitting API limits. Do not attempt to disable these.

*Responsibility for account actions lies solely with the user.*

### Automatic Logic
- **Handle Completion**: `@username` or `username` automatically resolves to `username.bsky.social`.
- **Rich Text**: Mentions and links are auto-detected and facet-encoded for the AT Protocol.
- **Video Processing**: Automatically polls the Bluesky video service until processing completes.

---
*Built for the AT Protocol community.*

## [Additional Markdown]

### README.md

# clawbsky 🦞🦋

Advanced, professional Bluesky CLI for power users and automation. 

## 🚀 Key Features

- ✅ **Rich Media** — Post images (up to 4) and videos with automatic metadata detection.
- ✅ **Growth Tools** — Clean up non-mutual follows and auto-follow niche communities.
- ✅ **Thread Engine** — Create long-form threads automatically from multiple text blocks.
- ✅ **Smart UX** — Handle auto-completion (`@user` -> `user.bsky.social`) and rich-text facet detection.
- ✅ **Moderation** — Comprehensive block, mute, and notification management.
- ✅ **Discovery** — Deep search for posts, hashtags, and users.

## 📦 Quick Start

1. Install dependencies:
   ```bash
   npm install
   ```
2. Configure your account:
   ```bash
   npx tsx scripts/cli.ts login
   ```
3. Run the CLI:
   ```bash
   npx tsx scripts/cli.ts --help
   ```

## 🛠 Commands

### Growth & Maintenance
- `unfollow-non-mutuals [-n 50]` — Identify and unfollow accounts that don't follow you back.
- `follow-all <query> [-n 20]` — Search for users by keyword and follow them automatically.
- `follow-domain [-n 50]` — Follow users who share your same handle domain (great for community building).

### Posting & Media
- `post "Text" [images/video...]` — Create a post with optional media.
- `thread "Part 1" "Part 2" ...` — Create a multi-post thread.
- `quote <uri> "My thoughts"` — Quote-post another user.
- `reply <uri> "Great post!"` — Reply to a post.

### Reading & Search
- `home [-n 20]` — View your timeline.
- `mentions [-n 10]` — Check your notifications.
- `search "query"` — Search for posts or hashtags.
- `user <handle>` — Inspect a profile's metadata.

## 🛡 Safety & Ethics

Clawbsky is designed for **responsible automation**. 
- **Confirmation Prompts**: Large batch operations (>100 follows/unfollows) require manual confirmation.
- **Rate Limiting**: Built-in 1s delay between follows to prevent API spam flags.
- **Best Practice**: Use this tool for periodic maintenance, not for aggressive aggressive "follow/unfollow" tactics.

## ⚙️ Advanced
- `--json`: Raw data for piping.
- `--plain`: No emojis or formatting for headless logs.
- `--dry-run`: Preview changes without executing.

---
Built for the AT Protocol community. 🦞

### TEST_PLAN.md

# Clawbsky Test Plan

Credentials to be used:
BLUESKY_HANDLE="sugataai.bsky.social"
BLUESKY_APP_PASSWORD="[REDACTED]"

## Procedure
For each step, I will notify you before executing, execute the command, save the output, and wait for your confirmation to proceed so you can check it live.

## Reading & User Info
1. `clawbsky user sugataai.bsky.social` (Check profile)
2. `clawbsky user-posts sugataai.bsky.social -n 5` (Check recent posts)

## Timelines
3. `clawbsky home -n 5`
4. `clawbsky mentions -n 5`

## Search
5. `clawbsky search "testing" -n 5`
6. `clawbsky search "#test"`

## Posting & Threads
7. `clawbsky add "Hello world! This is an automated test from Clawbsky CLI."` (Save URI)
8. `clawbsky read <uri>` (Check the post)
9. `clawbsky reply <uri> "This is a reply to the test post."` (Save reply URI)
10. `clawbsky quote <uri> "Quoting the original test post!"` (Save quote URI)
11. `clawbsky thread <uri>` (View thread of original post)
12. `clawbsky replies <uri>` (View replies)
13. `clawbsky thread "Thread part 1" "Thread part 2" "Thread part 3"`

## Engagement
14. `clawbsky like <reply_uri>`
15. `clawbsky likes sugataai.bsky.social` (Verify the like appears)
16. `clawbsky unlike <reply_uri>`
17. `clawbsky repost <reply_uri>`
18. `clawbsky unrepost <reply_uri>`

## Following
19. `clawbsky follow someone.bsky.social` (Find a test account to follow)
20. `clawbsky following sugataai.bsky.social -n 5`
21. `clawbsky followers sugataai.bsky.social -n 5`
22. `clawbsky unfollow someone.bsky.social`

## Lists
23. `clawbsky lists`
24. `clawbsky list-timeline <list-id>` (If a list exists)

## Media formatting (Optional)
25. `clawbsky add "Test with media" <path-to-image>` (If an image is available)
26. `clawbsky add "Test with video" <path-to-video>` (If a video is available)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jyothish12345",
  "slug": "clawbsky",
  "displayName": "Clawbsky",
  "latest": {
    "version": "1.1.2",
    "publishedAt": 1771996706012,
    "commit": "https://github.com/openclaw/skills/commit/56508662eda54a6fbcec14c1f2109278e04bf29a"
  },
  "history": [
    {
      "version": "1.1.0",
      "publishedAt": 1771963709509,
      "commit": "https://github.com/openclaw/skills/commit/48ae3bf4c7b652a704e1b0ae697d5c51f5142fe8"
    }
  ]
}
```

### package.json

```json
{
    "name": "clawbsky",
    "version": "1.1.2",
    "description": "Powerful Bluesky CLI for posting, thread management, growth tools, and non-mutual cleanup.",
    "main": "scripts/cli.ts",
    "type": "module",
    "bin": {
        "clawbsky": "./scripts/cli.ts"
    },
    "scripts": {
        "start": "tsx scripts/cli.ts",
        "test": "echo \"Error: no test specified\" && exit 1"
    },
    "keywords": [
        "bluesky",
        "atproto",
        "cli",
        "social-media",
        "automation",
        "openclaw"
    ],
    "author": "Clawbsky Contributor",
    "license": "MIT",
    "dependencies": {
        "@atproto/api": "^0.13.22",
        "dotenv": "^16.4.7",
        "fluent-ffmpeg": "^2.1.3",
        "tsx": "^4.19.2"
    },
    "devDependencies": {
        "@types/fluent-ffmpeg": "^2.1.27",
        "@types/node": "^22.10.2",
        "typescript": "^5.7.2"
    }
}
```

### scripts/agent.ts

```typescript
import { BskyAgent } from "@atproto/api";
import * as dotenv from "dotenv";

dotenv.config();

const agent = new BskyAgent({ service: "https://bsky.social" });

/**
 * Ensures the agent is logged in.
 */
async function login() {
    if (agent.session) return agent;

    const handle = process.env.BLUESKY_HANDLE;
    const password = process.env.BLUESKY_APP_PASSWORD;

    if (!handle || !password) {
        console.error(
            "Error: BLUESKY_HANDLE and BLUESKY_APP_PASSWORD env vars are required.\n" +
            "Generate an App Password at: https://bsky.app/settings/app-passwords"
        );
        process.exit(1);
    }

    await agent.login({ identifier: handle, password });
    return agent;
}

export { agent, login };
```

### scripts/cli.ts

```typescript
#!/usr/bin/env tsx

import fs from "node:fs";
import path from "node:path";
import {
    AppBskyEmbedImages,
    AppBskyEmbedVideo,
    RichText,
    BskyAgent,
    type AppBskyFeedPost,
    type BlobRef,
    type AtpBasics,
} from "@atproto/api";
import ffmpeg from "fluent-ffmpeg";
import readline from "node:readline/promises";

// ── Global Options ───────────────────────────────────────────────

interface GlobalOpts {
    json: boolean;
    plain: boolean;
    count: number;
    cursor?: string;
}

const DEFAULT_OPTS: GlobalOpts = {
    json: false,
    plain: false,
    count: 10,
};

// ── File Path Validation ────────────────────────────────────────

/**
 * Validates that a file path is safe to pass to external processes.
 * Resolves to an absolute path, confirms the file exists, and rejects
 * any path containing shell meta-characters.
 */
function validateFilePath(filePath: string): string {
    const forbidden = /[;|&$`(){}[\]<>\n\r\0"'\\]/;
    if (forbidden.test(filePath)) {
        throw new Error(
            `Invalid file path — contains forbidden characters: ${filePath}`
        );
    }
    const resolved = path.resolve(filePath);
    if (!fs.existsSync(resolved)) {
        throw new Error(`File not found: ${resolved}`);
    }
    return resolved;
}

// ── MIME helpers ────────────────────────────────────────────────

// ── Utilities ──────────────────────────────────────────────────

function fixHandle(handle: string): string {
    const h = handle.replace("@", "");
    if (!h.includes(".") && !h.includes(":") && !h.includes("did:")) {
        return h + ".bsky.social";
    }
    return h;
}

const MIME_MAP: Record<string, string> = {
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".png": "image/png",
    ".gif": "image/gif",
    ".webp": "image/webp",
    ".mp4": "video/mp4",
    ".webm": "video/webm",
    ".mov": "video/quicktime",
};

function mimeFor(filePath: string): string {
    const ext = path.extname(filePath).toLowerCase();
    const MIME = MIME_MAP[ext];
    if (!MIME) {
        console.error(`Unsupported file type: ${ext}`);
        console.error(`Supported: ${Object.keys(MIME_MAP).join(", ")}`);
        process.exit(1);
    }
    return MIME;
}

function isVideo(mime: string): boolean {
    return mime.startsWith("video/");
}

// ── Video Metadata & Aspect Ratio ─────────────────────────────────

interface VideoMetadata {
    width: number;
    height: number;
    duration: number;
    aspectRatio: string;
    isVertical: boolean;
    isHorizontal: boolean;
    isSquare: boolean;
}

async function getVideoMetadata(filePath: string): Promise<VideoMetadata> {
    // Validate path before passing to ffprobe to prevent injection
    let safePath: string;
    try {
        safePath = validateFilePath(filePath);
    } catch (e) {
        return Promise.reject(e);
    }

    return new Promise((resolve, reject) => {
        ffmpeg.ffprobe(safePath, (err, metadata) => {
            if (err) {
                reject(new Error(`ffprobe failed: ${err.message}`));
                return;
            }

            const videoStream = metadata.streams.find(s => s.codec_type === "video");
            if (!videoStream || !videoStream.width || !videoStream.height) {
                reject(new Error("No video stream found in file"));
                return;
            }

            const width = videoStream.width;
            const height = videoStream.height;
            const duration = metadata.format.duration || 0;

            const gcd = (a: number, b: number): number => b === 0 ? a : gcd(b, a % b);
            const divisor = gcd(width, height);

            resolve({
                width,
                height,
                duration: Math.round(duration * 10) / 10,
                aspectRatio: `${width / divisor}:${height / divisor}`,
                isVertical: height > width,
                isHorizontal: width > height,
                isSquare: width === height,
            });
        });
    });
}

// ── Rich Text Parsing ───────────────────────────────────────────

function parseRichText(text: string): { text: string; facets?: RichText["facets"] } {
    const rt = new RichText({ text });

    const mentionRegex = /@([a-zA-Z0-9._-]+(?:\.[a-zA-Z0-9._-]+)+)/g;
    let match;
    while ((match = mentionRegex.exec(text)) !== null) {
        rt.facets?.push({
            index: { byteStart: match.index, byteEnd: match.index + match[0].length },
            features: [{ $type: "app.bsky.richtext.facet#mention", did: "did:plc:unknown" }],
        });
    }

    const linkRegex = /(https?:\/\/[^\s]+)/g;
    while ((match = linkRegex.exec(text)) !== null) {
        rt.facets?.push({
            index: { byteStart: match.index, byteEnd: match.index + match[0].length },
            features: [{ $type: "app.bsky.richtext.facet#link", uri: match[1] }],
        });
    }

    return { text: rt.text, facets: rt.facets };
}

// ── Video upload ───────────────────────────────────────────────

async function uploadVideo(filePath: string, mime: string): Promise<BlobRef> {
    const { agent, login } = await import("./agent.ts");
    await login();
    const fileBytes = fs.readFileSync(filePath);

    const serviceAuth = await agent.com.atproto.server.getServiceAuth({
        aud: `did:web:video.bsky.app`,
        lxm: "com.atproto.repo.uploadBlob",
        exp: Math.floor(Date.now() / 1000) + 60 * 30,
    });

    const uploadUrl = new URL("https://video.bsky.app/xrpc/app.bsky.video.uploadVideo");
    uploadUrl.searchParams.set("did", agent.session!.did);
    uploadUrl.searchParams.set("name", path.basename(filePath));

    let uploadRes = await fetch(uploadUrl.toString(), {
        method: "POST",
        headers: {
            Authorization: `Bearer ${serviceAuth.data.token}`,
            "Content-Type": mime,
            "Content-Length": fileBytes.length.toString(),
        },
        body: fileBytes,
    });

    let jobId: string;
    if (uploadRes.status === 409) {
        const errorData = await uploadRes.json() as { jobId?: string };
        if (errorData.jobId) {
            jobId = errorData.jobId;
            console.log(`Video already exists/uploading, resuming (job: ${jobId})...`);
        } else {
            throw new Error(`Video upload conflict but no jobId returned`);
        }
    } else if (!uploadRes.ok) {
        // Fallback: try PDS audience if video.bsky.app audience failed with 401
        if (uploadRes.status === 401) {
            const pdsHost = agent.pdsUrl?.hostname ?? "bsky.social";
            const fallbackAuth = await agent.com.atproto.server.getServiceAuth({
                aud: `did:web:${pdsHost}`,
                lxm: "com.atproto.repo.uploadBlob",
                exp: Math.floor(Date.now() / 1000) + 60 * 30,
            });
            uploadRes = await fetch(uploadUrl.toString(), {
                method: "POST",
                headers: {
                    Authorization: `Bearer ${fallbackAuth.data.token}`,
                    "Content-Type": mime,
                    "Content-Length": fileBytes.length.toString(),
                },
                body: fileBytes,
            });
            if (uploadRes.status === 409) {
                const errorData = await uploadRes.json() as { jobId?: string };
                jobId = errorData.jobId!;
            } else if (!uploadRes.ok) {
                throw new Error(`Video upload failed: ${uploadRes.status}`);
            } else {
                const uploadData = await uploadRes.json() as { jobId: string };
                jobId = uploadData.jobId;
            }
        } else {
            throw new Error(`Video upload failed: ${uploadRes.status}`);
        }
    } else {
        const uploadData = await uploadRes.json() as { jobId: string };
        jobId = uploadData.jobId;
    }

    console.log(`Video upload confirmed, processing (job: ${jobId})...`);

    let blob: BlobRef | undefined;
    for (let i = 0; i < 120; i++) {
        await new Promise((r) => setTimeout(r, 2000));

        // Need to call getJobStatus on the video service, not the PDS
        const statusRes = await fetch(`https://video.bsky.app/xrpc/app.bsky.video.getJobStatus?jobId=${jobId}`, {
            headers: { Authorization: `Bearer ${serviceAuth.data.token}` }
        });

        if (!statusRes.ok) continue; // Skip if poll fails temporarily

        const statusData = await statusRes.json() as any;
        const job = statusData.jobStatus;
        if (job.state === "JOB_STATE_COMPLETED" && job.blob) {
            blob = job.blob;
            break;
        }
        if (job.state === "JOB_STATE_FAILED") {
            throw new Error(`Video processing failed: ${job.error ?? "unknown"}`);
        }
    }

    if (!blob) throw new Error("Video processing timed out");
    return blob;
}

// ── Image upload ───────────────────────────────────────────────

async function uploadImage(filePath: string, mime: string): Promise<BlobRef> {
    const { agent, login } = await import("./agent.ts");
    await login();
    const fileBytes = fs.readFileSync(filePath);
    const response = await agent.uploadBlob(fileBytes, { encoding: mime });
    return response.data.blob;
}

// ── Parse Global Options ────────────────────────────────────────

function parseGlobalOpts(args: string[]): { opts: GlobalOpts; remaining: string[] } {
    const opts: GlobalOpts = { ...DEFAULT_OPTS };
    const remaining: string[] = [];

    for (let i = 0; i < args.length; i++) {
        const arg = args[i];
        if (arg === "--json") {
            opts.json = true;
        } else if (arg === "--plain") {
            opts.plain = true;
        } else if (arg === "-n" && i + 1 < args.length) {
            opts.count = parseInt(args[++i], 10);
        } else if (arg === "--cursor" && i + 1 < args.length) {
            opts.cursor = args[++i];
        } else if (arg === "--all") {
            opts.count = 100; // Max
        } else {
            remaining.push(arg);
        }
    }

    return { opts, remaining };
}

// ── Help ───────────────────────────────────────────────────────

function printHelp(): void {
    console.log(`clawbsky — Bluesky CLI (Powerful social media experience)

SETUP:
  clawbsky login                   Configure your Bluesky credentials

READING:
  clawbsky read <uri>              Read a post with full metadata
  clawbsky thread <uri>            Read full conversation thread
  clawbsky replies <uri> -n 20     List replies to a post
  clawbsky user <handle>           Show user profile info
  clawbsky user-posts <handle> -n 20  User's recent posts

TIMELINES:
  clawbsky home -n 20              Home timeline (feed)
  clawbsky mentions -n 10          Your mentions
  clawbsky likes <handle> -n 10    User's liked posts
  clawbsky notifications -n 20     All notifications (alias: n)

SEARCH:
  clawbsky search "query" -n 10     Search posts
  clawbsky search "#hashtag"       Search hashtags
  clawbsky search-users "name" -n 10 Search users

POSTING:
  clawbsky post "text" [media...]          Create a post
  clawbsky reply <uri> "text"              Reply to a post
  clawbsky quote <uri> "text" [media...]   Quote post
  clawbsky thread "post1" "post2"...       Create thread

ENGAGEMENT:
  clawbsky like <uri>              Like a post
  clawbsky unlike <uri>             Unlike a post
  clawbsky repost <uri>            Repost
  clawbsky unrepost <uri>          Undo repost

FOLLOWING:
  clawbsky follow <handle>          Follow user
  clawbsky unfollow <handle>        Unfollow user
  clawbsky followers <handle> -n 20   List followers
  clawbsky following <handle> -n 20   List following
  clawbsky unfollow-non-mutuals -n 10 Unfollow a specific number of non-mutuals

MODERATION:
  clawbsky block <handle>           Block a user
  clawbsky unblock <handle>         Unblock a user
  clawbsky mute <handle>            Mute a user
  clawbsky unmute <handle>          Unmute a user

MISC:
  clawbsky whoami                   Show current session info
  clawbsky follow-domain -n 50      Auto-follow users from your domain
  clawbsky follow-all "query" -n 20   Search and follow all matching users

LISTS:
  clawbsky lists                   Your lists
  clawbsky list-timeline <list-id> -n 20  Posts from a list

OUTPUT:
  --json              JSON output
  --plain             Plain text, no formatting
  -n <count>          Number of results/limit (default: 10)
  --cursor <val>      Pagination cursor

EXAMPLES:
  clawbsky home -n 20
  clawbsky user joy.bsky.social
  clawbsky search "AI news"
  clawbsky like at://...
  clawbsky follow joy.bsky.social
  clawbsky unfollow-non-mutuals -n 50`);
}

// ── CMD: Read Post ─────────────────────────────────────────────

async function cmdRead(args: string[], opts: GlobalOpts): Promise<void> {
    const uri = args[0];
    if (!uri) {
        console.error("Usage: clawbsky read <uri>");
        process.exit(1);
    }

    const { agent, login } = await import("./agent.ts");
    await login();

    try {
        // Use getPosts with array of URIs
        const posts = await agent.getPosts({ uris: [uri] });

        if (posts.data.posts.length === 0) {
            console.error("Post not found");
            process.exit(1);
        }

        const post = posts.data.posts[0];
        const record = post.record as AppBskyFeedPost.Record;
        const author = post.author;

        if (opts.json) {
            console.log(JSON.stringify(post, null, 2));
            return;
        }

        console.log(`@${author.handle}`);
        console.log(`${record.text}`);
        console.log(`\n💬 ${post.replyCount} replies | 🔁 ${post.repostCount} reposts | ❤️ ${post.likeCount} likes`);
        console.log(`🔗 ${uri}`);
    } catch (err) {
        console.error(`Error: ${err}`);
        process.exit(1);
    }
}

// ── CMD: Thread ─────────────────────────────────────────────

async function cmdThread(args: string[], opts: GlobalOpts): Promise<void> {
    const uri = args[0];
    if (!uri) {
        console.error("Usage: clawbsky thread <uri>");
        process.exit(1);
    }

    const { agent, login } = await import("./agent.ts");
    await login();

    try {
        const thread = await agent.getPostThread({ uri, depth: 10 });

        if (opts.json) {
            console.log(JSON.stringify(thread.data.thread, null, 2));
            return;
        }

        function printThread(post: any, indent: number = 0): void {
            const author = post.post?.author;
            const record = post.post?.record;
            if (!author || !record) return;

            const prefix = "  ".repeat(indent);
            console.log(`${prefix}@${author.handle}:`);
            console.log(`${prefix}${record.text}`);
            console.log(`${prefix}---`);

            if (post.parent) {
                printThread(post.parent, indent + 1);
            }
        }

        printThread(thread.data.thread);
    } catch (err) {
        console.error(`Error: ${err}`);
        process.exit(1);
    }
}

// ── CMD: Replies ─────────────────────────────────────────────

async function cmdReplies(args: string[], opts: GlobalOpts): Promise<void> {
    const uri = args[0];
    if (!uri) {
        console.error("Usage: clawbsky replies <uri> [-n count]");
        process.exit(1);
    }

    const { agent, login } = await import("./agent.ts");
    await login();

    try {
        const posts = await agent.getPostThread({ uri, depth: 1 });

        if (opts.json) {
            console.log(JSON.stringify(posts, null, 2));
            return;
        }

        console.log(`Replies to ${uri}:`);
        // Parse and display replies
        const thread = posts.data.thread;
        if (thread.parent && Array.isArray(thread.parent)) {
            for (const reply of thread.parent.slice(0, opts.count)) {
                const author = reply.post?.author;
                const record = reply.post?.record;
                if (author && record) {
                    console.log(`\n@${author.handle}:`);
                    console.log(`  ${record.text}`);
                    console.log(`  ❤️ ${reply.post?.likeCount || 0}`);
                }
            }
        }
    } catch (err) {
        console.error(`Error: ${err}`);
        process.exit(1);
    }
}

// ── CMD: User ─────────────────────────────────────────────

async function cmdUser(args: string[], opts: GlobalOpts): Promise<void> {
    const handle = fixHandle(args[0] || "");
    if (!handle) {
        console.error("Usage: clawbsky user <handle>");
        process.exit(1);
    }

    const { agent, login } = await import("./agent.ts");
    await login();

    try {
        const profile = await agent.getProfile({ actor: handle });

        if (opts.json) {
            console.log(JSON.stringify(profile.data, null, 2));
            return;
        }

        const p = profile.data;
        const postsLabel = opts.plain ? "posts" : "📝";
        const followersLabel = opts.plain ? "followers" : "👥";
        const followingLabel = opts.plain ? "following" : "following";

        console.log(`@${p.handle}`);
        console.log(`${p.displayName || ""}`);
        console.log(`${p.description || ""}`);
        if (opts.plain) {
            console.log(`\n${p.postsCount} ${postsLabel} | ${p.followersCount} ${followersLabel} | following ${p.followsCount}`);
        } else {
            console.log(`\n${postsLabel} ${p.postsCount} posts | ${followersLabel} ${p.followersCount} followers | following ${p.followsCount}`);
        }
        console.log(`${opts.plain ? "Link:" : "🔗"} ${p.joinedAt ? `Joined ${p.joinedAt}` : ""}`);
    } catch (err) {
        console.error(`Error: ${err}`);
        process.exit(1);
    }
}

// ── CMD: User Posts ─────────────────────────────────────────

async function cmdUserPosts(args: string[], opts: GlobalOpts): Promise<void> {
    const handle = fixHandle(args[0] || "");
    if (!handle) {
        console.error("Usage: clawbsky user-posts <handle> [-n count]");
        process.exit(1);
    }

    const { agent, login } = await import("./agent.ts");
    await login();

    try {
        const posts = await agent.getAuthorFeed({ actor: handle, limit: opts.count });

        if (opts.json) {
            console.log(JSON.stringify(posts.data.feed, null, 2));
            return;
        }

        for (const item of posts.data.feed) {
            const post = item.post;
            const author = post.author;
            const record = post.record as AppBskyFeedPost.Record;
            console.log(`@${author.handle}:`);
            console.log(`  ${record.text}`);
            if (opts.plain) {
                console.log(`  Reposts: ${post.repostCount} | Likes: ${post.likeCount} | Replies: ${post.replyCount}`);
            } else {
                console.log(`  🔁 ${post.repostCount} | ❤️ ${post.likeCount} | 💬 ${post.replyCount}`);
            }
            console.log("");
        }
    } catch (err) {
        console.error(`Error: ${err}`);
        process.exit(1);
    }
}

// ── CMD: Home Timeline ─────────────────────────────────────────

async function cmdHome(args: string[], opts: GlobalOpts): Promise<void> {
    const { agent, login } = await import("./agent.ts");
    await login();

    try {
        const timeline = await agent.getTimeline({ limit: opts.count, cursor: opts.cursor });

        if (opts.json) {
            console.log(JSON.stringify(timeline.data.feed, null, 2));
            return;
        }

        for (const item of timeline.data.feed) {
            const post = item.post;
            const author = post.author;
            const record = post.record as AppBskyFeedPost.Record;
            console.log(`@${author.handle}:`);
            console.log(`  ${record.text}`);
            console.log(`  🔁 ${post.repostCount} | ❤️ ${post.likeCount}`);
            console.log("");
        }

        if (timeline.data.cursor) {
            console.log(`More: clawbsky home --cursor ${timeline.data.cursor}`);
        }
    } catch (err) {
        console.error(`Error: ${err}`);
        process.exit(1);
    }
}

// ── CMD: Mentions ─────────────────────────────────────────

// ── CMD: Notifications ─────────────────────────────────────

async function cmdNotifications(args: string[], opts: GlobalOpts): Promise<void> {
    const { agent, login } = await import("./agent.ts");
    await login();

    try {
        const notifications = await agent.listNotifications({ limit: opts.count, cursor: opts.cursor });

        if (opts.json) {
            console.log(JSON.stringify(notifications.data.notifications, null, 2));
            return;
        }

        for (const notif of notifications.data.notifications) {
            const author = notif.author;
            const handle = author.handle;
            const reason = notif.reason;

            let action = "";
            switch (reason) {
                case "like": action = "liked your post"; break;
                case "repost": action = "reposted your post"; break;
                case "follow": action = "started following you"; break;
                case "mention": action = "mentioned you"; break;
                case "reply": action = "replied to your post"; break;
                case "quote": action = "quoted your post"; break;
                default: action = reason;
            }

            console.log(`@${handle} ${action} (${new Date(notif.indexedAt).toLocaleString()})`);
            if (notif.record && (notif.reason === "mention" || notif.reason === "reply" || notif.reason === "quote")) {
                const record = notif.record as any;
                if (record.text) console.log(`  ${record.text}`);
            }
            console.log("");
        }
    } catch (err) {
        console.error(`Error: ${err}`);
        process.exit(1);
    }
}

// ── CMD: Likes ─────────────────────────────────────────────

async function cmdLikes(args: string[], opts: GlobalOpts): Promise<void> {
    const handle = fixHandle(args[0] || "");
    if (!handle) {
        console.error("Usage: clawbsky likes <handle> [-n count]");
        process.exit(1);
    }

    const { agent, login } = await import("./agent.ts");
    await login();

    try {
        const likes = await agent.getActorLikes({ actor: handle, limit: opts.count });

        if (opts.json) {
            console.log(JSON.stringify(likes.data.feed, null, 2));
            return;
        }

        console.log(`Posts liked by @${handle}:`);
        for (const item of likes.data.feed) {
            const post = item.post;
            const author = post.author;
            const record = post.record as AppBskyFeedPost.Record;
            console.log(`@${author.handle}: ${record.text}`);
            console.log("");
        }
    } catch (err) {
        console.error(`Error: ${err}`);
        process.exit(1);
    }
}

// ── CMD: Search ─────────────────────────────────────────────

async function cmdSearch(args: string[], opts: GlobalOpts): Promise<void> {
    const query = args[0];
    if (!query) {
        console.error('Usage: clawbsky search "query" [-n count]');
        process.exit(1);
    }

    const { agent, login } = await import("./agent.ts");
    await login();

    try {
        // Use app.bsky.feed.searchPosts directly
        const results = await (agent as any).app.bsky.feed.searchPosts({ q: query, limit: opts.count });

        if (opts.json) {
            console.log(JSON.stringify(results.data.posts, null, 2));
            return;
        }

        console.log(`Results for "${query}":`);
        for (const post of results.data.posts) {
            const author = post.author;
            const record = post.record as AppBskyFeedPost.Record;
            console.log(`@${author.handle}:`);
            console.log(`  ${record.text}`);
            console.log(`  ❤️ ${post.likeCount}`);
            console.log("");
        }
    } catch (err) {
        console.error(`Error: ${err}`);
        process.exit(1);
    }
}
// ── CMD: Search Users ──────────────────────────────────────────

async function cmdSearchUsers(args: string[], opts: GlobalOpts): Promise<void> {
    const query = args[0];
    if (!query) {
        console.error("Usage: clawbsky search-users <query> [-n count]");
        process.exit(1);
    }

    const { agent, login } = await import("./agent.ts");
    await login();

    try {
        const results = await agent.searchActors({
            term: query,
            limit: opts.count,
            cursor: opts.cursor,
        });

        if (opts.json) {
            console.log(JSON.stringify(results.data.actors, null, 2));
            return;
        }

        console.log(`Found ${results.data.actors.length} users for "${query}":`);
        for (const user of results.data.actors) {
            process.stdout.write(`@${user.handle}`);
            if (user.displayName) process.stdout.write(` (${user.displayName})`);
            process.stdout.write(`\n`);
            if (user.description) {
                console.log(`  ${user.description.replace(/\n/g, " ")}`);
            }
            console.log("");
        }
    } catch (err) {
        console.error(`Error: ${err}`);
        process.exit(1);
    }
}


// ── CMD: Like ─────────────────────────────────────────────

async function cmdLike(args: string[]): Promise<void> {
    const uri = args[0];
    if (!uri) {
        console.error("Usage: clawbsky like <uri>");
        process.exit(1);
    }

    const { agent, login } = await import("./agent.ts");
    await login();

    try {
        // Get the post to retrieve CID
        const posts = await agent.getPosts({ uris: [uri] });
        if (posts.data.posts.length === 0) {
            console.error("Post not found");
            process.exit(1);
        }
        const post = posts.data.posts[0];
        await agent.like(uri, post.cid);
        console.log(`✅ Liked: ${uri}`);
    } catch (err) {
        console.error(`Error: ${err}`);
        process.exit(1);
    }
}

// ── CMD: Unlike ─────────────────────────────────────────────

async function cmdUnlike(args: string[]): Promise<void> {
    const uri = args[0];
    if (!uri) {
        console.error("Usage: clawbsky unlike <uri>");
        process.exit(1);
    }

    const { agent, login } = await import("./agent.ts");
    await login();

    try {
        // Get the post to retrieve the like URI
        const posts = await agent.getPosts({ uris: [uri] });
        if (posts.data.posts.length === 0) {
            console.error("Post not found");
            process.exit(1);
        }
        const post = posts.data.posts[0];
        const likeUri = post.viewer?.like;
        if (!likeUri) {
            console.error("You haven't liked this post or like info not found.");
            process.exit(1);
        }
        await agent.deleteLike(likeUri);
        console.log(`✅ Unliked: ${uri}`);
    } catch (err) {
        console.error(`Error: ${err}`);
        process.exit(1);
    }
}

// ── CMD: Repost ─────────────────────────────────────────────

async function cmdRepost(args: string[]): Promise<void> {
    const uri = args[0];
    if (!uri) {
        console.error("Usage: clawbsky repost <uri>");
        process.exit(1);
    }

    const { agent, login } = await import("./agent.ts");
    await login();

    try {
        // Get the post to retrieve CID
        const posts = await agent.getPosts({ uris: [uri] });
        if (posts.data.posts.length === 0) {
            console.error("Post not found");
            process.exit(1);
        }
        const post = posts.data.posts[0];
        await agent.repost(uri, post.cid);
        console.log(`✅ Reposted: ${uri}`);
    } catch (err) {
        console.error(`Error: ${err}`);
        process.exit(1);
    }
}

// ── CMD: Unrepost ─────────────────────────────────────────────

async function cmdUnrepost(args: string[]): Promise<void> {
    const uri = args[0];
    if (!uri) {
        console.error("Usage: clawbsky unrepost <uri>");
        process.exit(1);
    }

    const { agent, login } = await import("./agent.ts");
    await login();

    try {
        // Get the post to retrieve the repost URI
        const posts = await agent.getPosts({ uris: [uri] });
        if (posts.data.posts.length === 0) {
            console.error("Post not found");
            process.exit(1);
        }
        const post = posts.data.posts[0];
        const repostUri = post.viewer?.repost;
        if (!repostUri) {
            console.error("You haven't reposted this or repost info not found.");
            process.exit(1);
        }
        await agent.deleteRepost(repostUri);
        console.log(`✅ Unreposted: ${uri}`);
    } catch (err) {
        console.error(`Error: ${err}`);
        process.exit(1);
    }
}

// ── CMD: Follow ─────────────────────────────────────────────

async function cmdFollow(args: string[]): Promise<void> {
    const handle = fixHandle(args[0] || "");
    if (!handle) {
        console.error("Usage: clawbsky follow <handle>");
        process.exit(1);
    }

    const { agent, login } = await import("./agent.ts");
    await login();

    try {
        await agent.follow(handle);
        console.log(`✅ Now following @${handle}`);
    } catch (err) {
        console.error(`Error: ${err}`);
        process.exit(1);
    }
}

// ── CMD: Unfollow ─────────────────────────────────────────────

async function cmdUnfollow(args: string[]): Promise<void> {
    const handle = fixHandle(args[0] || "");
    if (!handle) {
        console.error("Usage: clawbsky unfollow <handle>");
        process.exit(1);
    }

    const { agent, login } = await import("./agent.ts");
    await login();

    try {
        const profile = await agent.getProfile({ actor: handle });
        const followUri = profile.data.viewer?.following;
        if (!followUri) {
            console.error(`You are not following @${handle}`);
            process.exit(1);
        }

        // deleteFollow is sometimes not on BskyAgent directly, use low level
        const rkey = followUri.split("/").pop();
        if (!rkey) throw new Error("Invalid follow URI");

        await agent.app.bsky.graph.follow.delete({
            repo: agent.session!.did,
            rkey: rkey
        });

        console.log(`✅ Unfollowed @${handle}`);
    } catch (err) {
        console.error(`Error: ${err}`);
        process.exit(1);
    }
}

// ── Moderation Commands ──────────────────────────────────────────

async function cmdBlock(args: string[]): Promise<void> {
    const handle = fixHandle(args[0] || "");
    if (!handle) {
        console.error("Usage: clawbsky block <handle>");
        process.exit(1);
    }

    const { agent, login } = await import("./agent.ts");
    await login();

    try {
        const profile = await agent.getProfile({ actor: handle });
        await agent.app.bsky.graph.block.create(
            { repo: agent.session!.did },
            {
                subject: profile.data.did,
                createdAt: new Date().toISOString()
            }
        );
        console.log(`✅ Blocked @${handle}`);
    } catch (err) {
        console.error(`Error: ${err}`);
        process.exit(1);
    }
}

async function cmdUnblock(args: string[]): Promise<void> {
    const handle = fixHandle(args[0] || "");
    if (!handle) {
        console.error("Usage: clawbsky unblock <handle>");
        process.exit(1);
    }

    const { agent, login } = await import("./agent.ts");
    await login();

    try {
        const profile = await agent.getProfile({ actor: handle });
        const blockUri = profile.data.viewer?.blocking;
        if (!blockUri) {
            console.error(`You are not blocking @${handle}`);
            process.exit(1);
        }

        const rkey = blockUri.split("/").pop();
        if (!rkey) throw new Error("Invalid block URI");

        await agent.app.bsky.graph.block.delete({
            repo: agent.session!.did,
            rkey: rkey
        });
        console.log(`✅ Unblocked @${handle}`);
    } catch (err) {
        console.error(`Error: ${err}`);
        process.exit(1);
    }
}

async function cmdMute(args: string[]): Promise<void> {
    const handle = fixHandle(args[0] || "");
    if (!handle) {
        console.error("Usage: clawbsky mute <handle>");
        process.exit(1);
    }

    const { agent, login } = await import("./agent.ts");
    await login();

    try {
        await agent.mute(handle);
        console.log(`✅ Muted @${handle}`);
    } catch (err) {
        console.error(`Error: ${err}`);
        process.exit(1);
    }
}

async function cmdUnmute(args: string[]): Promise<void> {
    const handle = fixHandle(args[0] || "");
    if (!handle) {
        console.error("Usage: clawbsky unmute <handle>");
        process.exit(1);
    }

    const { agent, login } = await import("./agent.ts");
    await login();

    try {
        await agent.unmute(handle);
        console.log(`✅ Unmuted @${handle}`);
    } catch (err) {
        console.error(`Error: ${err}`);
        process.exit(1);
    }
}

// ── Misc Commands ───────────────────────────────────────────────

async function cmdWhoAmI(): Promise<void> {
    const { agent, login } = await import("./agent.ts");
    await login();
    console.log(`Logged in as: @${agent.session!.handle} (${agent.session!.did})`);
    console.log(`Email: ${agent.session!.email || "N/A"}`);
}

async function autoFollow(agent: any, query: string, target: number): Promise<void> {
    if (target > 100) {
        const rl = readline.createInterface({ input: process.stdin, output: process.stdout });
        const answer = await rl.question(`⚠️  You are about to follow ${target} users. Mass following can lead to account suspension. Continue? (y/N): `);
        rl.close();
        if (answer.toLowerCase() !== "y") {
            console.log("Aborted.");
            return;
        }
    }
    console.log(`Auto-following up to ${target} users for "${query}"...`);

    let followed = 0;
    let cursor: string | undefined;

    try {
        while (followed < target) {
            const res = await agent.searchActors({
                term: query,
                limit: 50,
                cursor,
            });

            if (res.data.actors.length === 0) break;

            for (const user of res.data.actors) {
                if (followed >= target) break;
                if (user.did === agent.session!.did) continue;
                if (user.viewer?.following) continue;

                try {
                    await agent.follow(user.did);
                    followed++;
                    console.log(`[${followed}/${target}] ✅ Followed @${user.handle}`);
                    await new Promise(r => setTimeout(r, 1000));
                } catch (e: any) {
                    console.warn(`Failed to follow @${user.handle}: ${e.message}`);
                    if (e.message.toLowerCase().includes("rate limit")) {
                        console.log("Rate limited. Stopping.");
                        return;
                    }
                }
            }
            cursor = res.data.cursor;
            if (!cursor) break;
        }
        console.log(`Done! Followed ${followed} users.`);
    } catch (err) {
        throw err;
    }
}

async function cmdAutoFollowDomain(args: string[], opts: GlobalOpts): Promise<void> {
    const { agent, login } = await import("./agent.ts");
    await login();

    const myHandle = agent.session!.handle;
    const parts = myHandle.split(".");
    if (parts.length < 2) {
        console.error("Handle has no domain.");
        process.exit(1);
    }
    const domain = parts.slice(1).join(".");
    const target = opts.count || 50;

    try {
        await autoFollow(agent, domain, target);
    } catch (err) {
        console.error(`Error: ${err}`);
        process.exit(1);
    }
}

async function cmdFollowAll(args: string[], opts: GlobalOpts): Promise<void> {
    const query = args[0];
    if (!query) {
        console.error("Usage: clawbsky follow-all <query> [-n count]");
        process.exit(1);
    }

    const { agent, login } = await import("./agent.ts");
    await login();

    const target = opts.count || 20;

    try {
        await autoFollow(agent, query, target);
    } catch (err) {
        console.error(`Error: ${err}`);
        process.exit(1);
    }
}

// ── CMD: Followers ─────────────────────────────────────────

async function cmdFollowers(args: string[], opts: GlobalOpts): Promise<void> {
    const handle = fixHandle(args[0] || "");
    if (!handle) {
        console.error("Usage: clawbsky followers <handle> [-n count]");
        process.exit(1);
    }

    const { agent, login } = await import("./agent.ts");
    await login();

    try {
        const followers = await agent.getFollowers({ actor: handle, limit: opts.count });

        if (opts.json) {
            console.log(JSON.stringify(followers.data.followers, null, 2));
            return;
        }

        console.log(`Followers of @${handle}:`);
        for (const f of followers.data.followers) {
            console.log(`@${f.handle} ${f.displayName ? `(${f.displayName})` : ""}`);
        }
    } catch (err) {
        console.error(`Error: ${err}`);
        process.exit(1);
    }
}

// ── CMD: Following ─────────────────────────────────────────

async function cmdFollowing(args: string[], opts: GlobalOpts): Promise<void> {
    const handle = fixHandle(args[0] || "");
    if (!handle) {
        console.error("Usage: clawbsky following <handle> [-n count]");
        process.exit(1);
    }

    const { agent, login } = await import("./agent.ts");
    await login();

    try {
        const following = await agent.getFollows({ actor: handle, limit: opts.count });

        if (opts.json) {
            console.log(JSON.stringify(following.data.follows, null, 2));
            return;
        }

        console.log(`@${handle} follows:`);
        for (const f of following.data.follows) {
            console.log(`@${f.handle} ${f.displayName ? `(${f.displayName})` : ""}`);
        }
    } catch (err) {
        console.error(`Error: ${err}`);
        process.exit(1);
    }
}

// ── CMD: Unfollow Non-Mutuals ─────────────────────────────────

async function cmdUnfollowNonMutuals(args: string[], opts: GlobalOpts): Promise<void> {
    const { agent, login } = await import("./agent.ts");
    await login();

    const myDid = agent.session!.did;
    const targetLimit = opts.count; // Use global count option

    console.log(`🔍 Identifying non-mutuals (limit: ${targetLimit})...`);

    let cursor: string | undefined;
    const nonMutuals: any[] = [];
    let totalFollowsChecked = 0;

    try {
        // 1. Traverse follows to find non-mutuals
        while (nonMutuals.length < targetLimit) {
            const res = await agent.getFollows({
                actor: myDid,
                cursor,
                limit: 100,
            });

            if (!res.data.follows || res.data.follows.length === 0) break;

            for (const follow of res.data.follows) {
                if (nonMutuals.length >= targetLimit) break;

                totalFollowsChecked++;
                if (!follow.viewer?.followedBy) {
                    nonMutuals.push(follow);
                }
            }

            cursor = res.data.cursor;
            process.stdout.write(`\rScanned ${totalFollowsChecked} follows, found ${nonMutuals.length}/${targetLimit} non-mutuals...`);
            if (!cursor) break;
        }
        process.stdout.write("\n");

        if (nonMutuals.length === 0) {
            console.log("✨ All your follows are mutual! Nothing to cleanup.");
            return;
        }

        console.log(`⚠️ Found ${nonMutuals.length} accounts that do not follow you back.`);

        const isDryRun = args.includes("--dry-run");

        if (!isDryRun && nonMutuals.length > 100) {
            const rl = readline.createInterface({ input: process.stdin, output: process.stdout });
            const answer = await rl.question(`⚠️  You are about to unfollow ${nonMutuals.length} users. Mass unfollowing can lead to account flags. Continue? (y/N): `);
            rl.close();
            if (answer.toLowerCase() !== "y") {
                console.log("Aborted.");
                return;
            }
        }
        if (isDryRun) {
            console.log("\n[DRY RUN] The following accounts would be unfollowed:");
            for (const user of nonMutuals) {
                console.log(`- @${user.handle}${user.displayName ? ` (${user.displayName})` : ""}`);
            }
            console.log("\nTo perform the unfollow, run without --dry-run");
            return;
        }

        console.log(`\n🚀 Starting unfollow process for ${nonMutuals.length} accounts...`);
        let count = 0;
        for (const user of nonMutuals) {
            const followUri = user.viewer?.following;
            if (!followUri) continue;

            const rkey = followUri.split("/").pop();
            if (!rkey) continue;

            try {
                await agent.app.bsky.graph.follow.delete({
                    repo: myDid,
                    rkey: rkey
                });
                count++;
                console.log(`[${count}/${nonMutuals.length}] ✅ Unfollowed @${user.handle}`);

                if (count < nonMutuals.length) {
                    await new Promise(r => setTimeout(r, 500));
                }
            } catch (err: any) {
                console.warn(`\n❌ Failed to unfollow @${user.handle}: ${err.message}`);
                if (err.message.toLowerCase().includes("rate limit")) {
                    console.log("Stopped due to rate limiting.");
                    break;
                }
            }
        }

        console.log(`\nDone! Cleaned up ${count} non-mutual follows.`);
    } catch (err) {
        console.error(`\nError: ${err}`);
        process.exit(1);
    }
}

// ── CMD: Lists ─────────────────────────────────────────────

async function cmdLists(args: string[], opts: GlobalOpts): Promise<void> {
    const { agent, login } = await import("./agent.ts");
    await login();

    try {
        const lists = await agent.app.bsky.graph.getLists({ actor: agent.session!.did });

        if (opts.json) {
            console.log(JSON.stringify(lists.data.lists, null, 2));
            return;
        }

        console.log("Your lists:");
        if (lists.data.lists.length === 0) {
            console.log("No lists found.");
        }
        for (const list of lists.data.lists) {
            console.log(`- ${list.name} (${list.uri})`);
        }
    } catch (err) {
        console.error(`Error: ${err}`);
        process.exit(1);
    }
}

// ── CMD: List Timeline ─────────────────────────────────────

async function cmdListTimeline(args: string[], opts: GlobalOpts): Promise<void> {
    const listUri = args[0];
    if (!listUri) {
        console.error("Usage: clawbsky list-timeline <list-uri> [-n count]");
        process.exit(1);
    }

    const { agent, login } = await import("./agent.ts");
    await login();

    try {
        const posts = await agent.app.bsky.feed.getListFeed({ list: listUri, limit: opts.count });

        if (opts.json) {
            console.log(JSON.stringify(posts.data.feed, null, 2));
            return;
        }

        for (const item of posts.data.feed) {
            const post = item.post;
            const author = post.author;
            const record = post.record as AppBskyFeedPost.Record;
            console.log(`@${author.handle}: ${record.text}`);
        }
    } catch (err) {
        console.error(`Error: ${err}`);
        process.exit(1);
    }
}

// ── CMD: Post ───────────────────────────────────────────────
async function cmdPost(args: string[]): Promise<void> {
    const dryRun = args.includes("--dry-run");
    const altIndex = args.indexOf("--alt");
    const altVideoIndex = args.indexOf("--alt-video");

    let altText: string | undefined;
    let altVideo: string | undefined;

    if (altIndex !== -1 && altIndex + 1 < args.length) altText = args[altIndex + 1];
    if (altVideoIndex !== -1 && altVideoIndex + 1 < args.length) altVideo = args[altVideoIndex + 1];

    const filtered = args.filter((a, idx) =>
        a !== "--dry-run" && a !== "--alt" && a !== "--alt-video" &&
        (altIndex === -1 || idx !== altIndex + 1) &&
        (altVideoIndex === -1 || idx !== altVideoIndex + 1)
    );

    const text = filtered[0];
    if (!text) {
        console.error('Usage: clawbsky post <TEXT> [MEDIA...] [--dry-run] [--alt "desc"]');
        process.exit(1);
    }

    const mediaPaths = filtered.slice(1);
    const imageFiles: string[] = [];
    let videoFile: string | undefined;

    for (const mp of mediaPaths) {
        if (!fs.existsSync(mp)) {
            console.error(`File not found: ${mp}`);
            process.exit(1);
        }
        const mime = mimeFor(mp);

        if (isVideo(mime)) {
            try {
                const meta = await getVideoMetadata(mp);
                console.log(`Video: ${meta.width}x${meta.height} (${meta.aspectRatio})`);
            } catch (e) { /* ignore */ }

            if (videoFile) {
                console.error("Error: only one video per post.");
                process.exit(1);
            }
            videoFile = mp;
        } else {
            imageFiles.push(mp);
        }
    }

    if (dryRun) {
        console.log("[DRY RUN] Would post:");
        console.log(`  Text: ${text}`);
        console.log(`  Images: ${imageFiles.length}, Video: ${videoFile ? 1 : 0}`);
        return;
    }

    const { agent, login } = await import("./agent.ts");
    await login();
    const rich = parseRichText(text);

    const record: Partial<AppBskyFeedPost.Record> = {
        text: rich.text,
        facets: rich.facets,
        createdAt: new Date().toISOString(),
    };

    if (mediaPaths.length > 0) {
        if (videoFile) {
            const mime = mimeFor(videoFile);
            const blob = await uploadVideo(videoFile, mime);
            record.embed = { $type: "app.bsky.embed.video", video: blob, alt: altVideo || "" } as any;
        } else {
            const images: AppBskyEmbedImages.Image[] = [];
            for (let i = 0; i < imageFiles.length; i++) {
                const blob = await uploadImage(imageFiles[i], mimeFor(imageFiles[i]));
                images.push({ image: blob, alt: altText || "" });
            }
            record.embed = { $type: "app.bsky.embed.images", images };
        }
    }

    try {
        const res = await agent.post(record as AppBskyFeedPost.Record);
        console.log(`✅ Posted: ${res.uri}`);
    } catch (err) {
        console.error(`Error: ${err}`);
        process.exit(1);
    }
}

// ── CMD: Reply ─────────────────────────────────────────────

async function cmdReply(args: string[]): Promise<void> {
    const uri = args[0];
    const text = args[1];
    if (!uri || !text) {
        console.error('Usage: clawbsky reply <uri> "text"');
        process.exit(1);
    }

    const { agent, login } = await import("./agent.ts");
    await login();
    const rich = parseRichText(text);

    try {
        const posts = await agent.getPosts({ uris: [uri] });
        if (posts.data.posts.length === 0) {
            console.error("Post not found");
            process.exit(1);
        }
        const post = posts.data.posts[0];
        const parentRecord = post.record as AppBskyFeedPost.Record;
        const root = parentRecord.reply?.root || { uri: post.uri, cid: post.cid };
        const parent = { uri: post.uri, cid: post.cid };

        const record: Partial<AppBskyFeedPost.Record> = {
            text: rich.text,
            facets: rich.facets,
            createdAt: new Date().toISOString(),
            reply: { root, parent },
        };

        const res = await agent.post(record as AppBskyFeedPost.Record);
        console.log(`✅ Replied: ${res.uri}`);
    } catch (err) {
        console.error(`Error: ${err}`);
        process.exit(1);
    }
}

// ── CMD: Quote ─────────────────────────────────────────────

async function cmdQuote(args: string[]): Promise<void> {
    const uri = args[0];
    const text = args[1];
    const mediaPaths = args.slice(2);

    if (!uri || !text) {
        console.error('Usage: clawbsky quote <uri> "text" [media...]');
        process.exit(1);
    }

    const { agent, login } = await import("./agent.ts");
    await login();
    const rich = parseRichText(text);

    // Get the quoted post
    const quotedPost = await agent.getPost({ uri });

    const record: Partial<AppBskyFeedPost.Record> = {
        text: rich.text,
        facets: rich.facets,
        createdAt: new Date().toISOString(),
    };

    // Add quoted post as embed
    record.embed = {
        $type: "app.bsky.embed.record",
        record: { uri, cid: quotedPost.data.post.cid },
    };

    // Add media if provided
    if (mediaPaths.length > 0) {
        const images: AppBskyEmbedImages.Image[] = [];
        for (const mp of mediaPaths) {
            const blob = await uploadImage(mp, mimeFor(mp));
            images.push({ image: blob, alt: "" });
        }
        record.embed = {
            $type: "app.bsky.embed.recordWithMedia",
            media: { $type: "app.bsky.embed.images", images },
            record: { uri, cid: quotedPost.data.post.cid },
        };
    }

    try {
        const res = await agent.post(record as AppBskyFeedPost.Record);
        console.log(`✅ Quoted: ${res.uri}`);
    } catch (err) {
        console.error(`Error: ${err}`);
        process.exit(1);
    }
}

// ── CMD: Thread ─────────────────────────────────────────────

async function cmdThreadPosts(args: string[]): Promise<void> {
    if (args.length < 2) {
        console.error("Usage: clawbsky thread \"post1\" \"post2\" ...");
        process.exit(1);
    }

    const { agent, login } = await import("./agent.ts");
    await login();
    const postedUris: string[] = [];
    let parentUri: string | undefined;
    let parentCid: string | undefined;




    for (let i = 0; i < args.length; i++) {
        const text = args[i];
        const rich = parseRichText(text);

        const record: Partial<AppBskyFeedPost.Record> = {
            text: rich.text,
            facets: rich.facets,
            createdAt: new Date().toISOString(),
        };

        if (parentUri && parentCid) {
            record.reply = {
                root: { uri: postedUris[0], cid: postedUris[1] },
                parent: { uri: parentUri, cid: parentCid },
            };
        }

        try {
            const res = await agent.post(record as AppBskyFeedPost.Record);
            if (i === 0) {
                postedUris.push(res.uri);
            }

            // Get the CID of the post we just created
            const posts = await agent.getPosts({ uris: [res.uri] });
            parentCid = posts.data.posts[0].cid;
            if (i === 0) {
                postedUris.push(parentCid); // Store root cid at index 1 conceptually. We'll track root CID separately.
            }

            parentUri = res.uri;
            console.log(`✅ Post ${i + 1}/${args.length}: ${res.uri}`);
        } catch (err) {
            console.error(`Error: ${err}`);
            process.exit(1);
        }
    }

    console.log(`\nThread complete! ${postedUris.length} posts.`);
}

// ── Entry Point ────────────────────────────────────────────────

const [subcommand, ...rest] = process.argv.slice(2);

// Handle --help before parsing
if (subcommand === "--help" || subcommand === "-h" || !subcommand) {
    printHelp();
    process.exit(0);
}

async function main() {
    const { opts, remaining } = parseGlobalOpts(rest);

    try {
        switch (subcommand) {
            case "read": await cmdRead(remaining, opts); break;
            case "thread":
                if (remaining[0]?.startsWith("at://")) {
                    await cmdThread(remaining, opts);
                } else {
                    await cmdThreadPosts(remaining);
                }
                break;
            case "replies": await cmdReplies(remaining, opts); break;
            case "user": await cmdUser(remaining, opts); break;
            case "user-posts": await cmdUserPosts(remaining, opts); break;
            case "home": await cmdHome(remaining, opts); break;
            case "mentions": await cmdNotifications(remaining, opts); break; // alias for mentions
            case "notifications":
            case "n": await cmdNotifications(remaining, opts); break;
            case "likes": await cmdLikes(remaining, opts); break;
            case "search": await cmdSearch(remaining, opts); break;
            case "search-users": await cmdSearchUsers(remaining, opts); break;
            case "like": await cmdLike(remaining); break;
            case "unlike": await cmdUnlike(remaining); break;
            case "repost": await cmdRepost(remaining); break;
            case "unrepost": await cmdUnrepost(remaining); break;
            case "follow": await cmdFollow(remaining); break;
            case "unfollow": await cmdUnfollow(remaining); break;
            case "unfollow-non-mutuals": await cmdUnfollowNonMutuals(remaining, opts); break;
            case "followers": await cmdFollowers(remaining, opts); break;
            case "following": await cmdFollowing(remaining, opts); break;
            case "block": await cmdBlock(remaining); break;
            case "unblock": await cmdUnblock(remaining); break;
            case "mute": await cmdMute(remaining); break;
            case "unmute": await cmdUnmute(remaining); break;
            case "whoami": await cmdWhoAmI(); break;
            case "follow-domain": await cmdAutoFollowDomain(remaining, opts); break;
            case "follow-all": await cmdFollowAll(remaining, opts); break;
            case "lists": await cmdLists(remaining, opts); break;
            case "list-timeline": await cmdListTimeline(remaining, opts); break;
            case "add":
            case "post": await cmdPost(remaining); break;
            case "reply": await cmdReply(remaining); break;
            case "quote": await cmdQuote(remaining); break;
            case "thread-posts": await cmdThreadPosts(remaining); break;
            case "login":
            case "configure": await cmdLogin(); break;
            default:
                console.error(`Unknown command: ${subcommand}`);
                printHelp();
                process.exit(1);
        }
    } catch (err) {
        console.error(`Error: ${err}`);
        process.exit(1);
    }
}

async function cmdLogin(): Promise<void> {
    const rl = readline.createInterface({ input: process.stdin, output: process.stdout });
    console.log("🔒 Bluesky CLI Setup");
    const handle = await rl.question("Handle (e.g. yourname.bsky.social): ");
    const password = await rl.question("App Password (from bsky.app): ");
    rl.close();

    if (!handle || !password) {
        console.error("Error: Handle and Password are required.");
        process.exit(1);
    }

    const envPath = path.join(process.cwd(), ".env");
    const content = `BLUESKY_HANDLE="${handle.trim()}"\nBLUESKY_APP_PASSWORD="${password.trim()}"\n`;

    // Write with restrictive permissions (owner read/write only — not world-readable)
    fs.writeFileSync(envPath, content, { mode: 0o600 });

    // Ensure .env is listed in .gitignore so credentials are never committed
    const gitignorePath = path.join(process.cwd(), ".gitignore");
    if (fs.existsSync(gitignorePath)) {
        const gitignore = fs.readFileSync(gitignorePath, "utf8");
        if (!gitignore.split("\n").some(line => line.trim() === ".env")) {
            fs.appendFileSync(gitignorePath, "\n.env\n");
            console.log("✅ Added .env to .gitignore");
        }
    } else {
        fs.writeFileSync(gitignorePath, ".env\n", { mode: 0o644 });
        console.log("✅ Created .gitignore with .env");
    }

    console.log(`✅ Credentials saved to ${envPath}`);
    console.log("⚠️  Keep this file private — never commit it to version control.");
    console.log("You can now use clawbsky commands!");
}

main();
```

### scripts/delete.ts

```typescript
import { agent, login } from "./agent.ts";

async function main() {
    await login();

    const uri = process.argv[2];

    if (!uri) {
        console.error("Usage: npx tsx scripts/delete.ts <POST_URI>");
        console.error("Example: npx tsx scripts/delete.ts at://did:plc:abc123/app.bsky.feed.post/xyz");
        process.exit(1);
    }

    try {
        await agent.deletePost(uri);
        console.log(`Deleted: ${uri}`);
    } catch (err: unknown) {
        const message = err instanceof Error ? err.message : String(err);
        console.error(`Failed to delete post: ${message}`);
        process.exit(1);
    }
}

main();
```

### scripts/post.ts

```typescript
import fs from "node:fs";
import path from "node:path";
import {
    AppBskyEmbedImages,
    AppBskyEmbedVideo,
    type AppBskyFeedPost,
    type BlobRef,
} from "@atproto/api";

// ── Flags ───────────────────────────────────────────────────────

const args = process.argv.slice(2);
const dryRun = args.includes("--dry-run");
const filtered = args.filter((a) => a !== "--dry-run");

// ── MIME helpers ────────────────────────────────────────────────

const MIME_MAP: Record<string, string> = {
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".png": "image/png",
    ".gif": "image/gif",
    ".webp": "image/webp",
    ".mp4": "video/mp4",
    ".webm": "video/webm",
    ".mov": "video/quicktime",
};

function mimeFor(filePath: string): string {
    const ext = path.extname(filePath).toLowerCase();
    const mime = MIME_MAP[ext];
    if (!mime) {
        console.error(`Unsupported file type: ${ext}`);
        console.error(`Supported: ${Object.keys(MIME_MAP).join(", ")}`);
        process.exit(1);
    }
    return mime;
}

function isVideo(mime: string): boolean {
    return mime.startsWith("video/");
}

// ── Video upload (recommended flow via video.bsky.app) ─────────

async function uploadVideo(filePath: string, mime: string): Promise<BlobRef> {
    const { login } = await import("./agent.ts");
    const agent = await login();
    const fileBytes = fs.readFileSync(filePath);

    // 1. Get service auth token scoped for video upload service
    const serviceAuth = await agent.com.atproto.server.getServiceAuth({
        aud: `did:web:video.bsky.app`,
        lxm: "com.atproto.repo.uploadBlob",
        exp: Math.floor(Date.now() / 1000) + 60 * 30, // 30 min
    });

    // 2. Upload video to the dedicated video service
    const uploadUrl = new URL("https://video.bsky.app/xrpc/app.bsky.video.uploadVideo");
    uploadUrl.searchParams.set("did", agent.session!.did);
    uploadUrl.searchParams.set("name", path.basename(filePath));

    let uploadRes = await fetch(uploadUrl.toString(), {
        method: "POST",
        headers: {
            Authorization: `Bearer ${serviceAuth.data.token}`,
            "Content-Type": mime,
            "Content-Length": fileBytes.length.toString(),
        },
        body: fileBytes,
    });

    let jobId: string;
    if (uploadRes.status === 409) {
        const errorData = await uploadRes.json() as { jobId?: string };
        jobId = errorData.jobId!;
        console.log(`Video already exists/uploading, resuming (job: ${jobId})...`);
    } else if (!uploadRes.ok) {
        throw new Error(`Video upload failed: ${uploadRes.status} ${await uploadRes.text()}`);
    } else {
        const uploadData = (await uploadRes.json()) as { jobId: string };
        jobId = uploadData.jobId;
        console.log(`Video uploaded, processing (job: ${jobId})...`);
    }

    // 3. Poll job status until complete
    let blob: BlobRef | undefined;
    for (let i = 0; i < 120; i++) {
        await new Promise((r) => setTimeout(r, 2000));

        const statusRes = await fetch(`https://video.bsky.app/xrpc/app.bsky.video.getJobStatus?jobId=${jobId}`, {
            headers: { Authorization: `Bearer ${serviceAuth.data.token}` }
        });

        if (!statusRes.ok) continue;

        const statusData = await statusRes.json() as any;
        const job = statusData.jobStatus;

        if (job.state === "JOB_STATE_COMPLETED" && job.blob) {
            blob = job.blob;
            break;
        }
        if (job.state === "JOB_STATE_FAILED") {
            throw new Error(`Video processing failed: ${job.error ?? "unknown error"}`);
        }

        if (i % 5 === 0) {
            console.log(`  still processing... (${job.state})`);
        }
    }

    if (!blob) throw new Error("Video processing timed out after 4 minutes");
    console.log("Video processing complete.");
    return blob;
}

// ── Image upload ───────────────────────────────────────────────

async function uploadImage(filePath: string, mime: string): Promise<BlobRef> {
    const { login } = await import("./agent.ts");
    const agent = await login();
    const fileBytes = fs.readFileSync(filePath);
    const response = await agent.uploadBlob(fileBytes, { encoding: mime });
    return response.data.blob;
}

// ── Main ───────────────────────────────────────────────────────

async function main() {
    const text = filtered[0];
    if (!text) {
        console.error("Usage: npx tsx scripts/post.ts <TEXT> [MEDIA_PATH...] [--dry-run]");
        process.exit(1);
    }

    const mediaPaths = filtered.slice(1);
    const record: Partial<AppBskyFeedPost.Record> = {
        text,
        createdAt: new Date().toISOString(),
    };

    const imageFiles: string[] = [];
    let videoFile: string | undefined;

    for (const mp of mediaPaths) {
        if (!fs.existsSync(mp)) {
            console.error(`File not found: ${mp}`);
            process.exit(1);
        }
        const mime = mimeFor(mp);
        if (isVideo(mime)) {
            if (videoFile) {
                console.error("Error: only one video per post is allowed.");
                process.exit(1);
            }
            videoFile = mp;
        } else {
            imageFiles.push(mp);
        }
    }

    if (videoFile && imageFiles.length > 0) {
        console.error("Error: cannot mix images and video.");
        process.exit(1);
    }

    if (dryRun) {
        console.log("[DRY RUN] Would post text: " + text);
        return;
    }

    const { login } = await import("./agent.ts");
    const agent = await login();

    if (mediaPaths.length > 0) {
        if (videoFile) {
            const blob = await uploadVideo(videoFile, mimeFor(videoFile));
            record.embed = { $type: "app.bsky.embed.video", video: blob, alt: "" };
        } else {
            const images: AppBskyEmbedImages.Image[] = [];
            for (const img of imageFiles) {
                const blob = await uploadImage(img, mimeFor(img));
                images.push({ image: blob, alt: "" });
            }
            record.embed = { $type: "app.bsky.embed.images", images };
        }
    }

    try {
        const res = await agent.post(record as AppBskyFeedPost.Record);
        console.log(`Posted! URI: ${res.uri}`);
    } catch (err: any) {
        console.error(`Failed to create post: ${err.message}`);
        process.exit(1);
    }
}

main();
```

### scripts/utils.ts

```typescript
import { RichText } from "@atproto/api";
import ffmpeg from "fluent-ffmpeg";
import path from "node:path";
import fs from "node:fs";

// ── Rich Text Parsing ───────────────────────────────────────────

export interface RichTextSegment {
    type: "text" | "mention" | "link";
    text: string;
    url?: string;
    handle?: string; // for mentions like @user.bsky.social
}

/**
 * Parse text for @mentions and links to create proper RichText facets.
 * This makes @mentions clickable and links actually clickable in Bluesky.
 */
export function parseRichText(text: string): {
    normalizedText: string;
    facets: RichText["facets"];
} {
    const rt = new RichText({ text });

    // Detect mentions (e.g., @joy.bsky.social)
    const mentionRegex = /@([a-zA-Z0-9._-]+(?:\.[a-zA-Z0-9._-]+)+)/g;
    let match;
    while ((match = mentionRegex.exec(text)) !== null) {
        const handle = match[1];
        const did = `did:plc:unknown`; // Would need resolution in production

        rt.facets?.push({
            index: {
                byteStart: match.index,
                byteEnd: match.index + match[0].length,
            },
            features: [
                {
                    $type: "app.bsky.richtext.facet#mention",
                    did,
                },
            ],
        });
    }

    // Detect links (http://, https://)
    const linkRegex = /(https?:\/\/[^\s]+)/g;
    while ((match = linkRegex.exec(text)) !== null) {
        rt.facets?.push({
            index: {
                byteStart: match.index,
                byteEnd: match.index + match[0].length,
            },
            features: [
                {
                    $type: "app.bsky.richtext.facet#link",
                    uri: match[1],
                },
            ],
        });
    }

    return {
        normalizedText: rt.text,
        facets: rt.facets,
    };
}

// ── File Path Validation ────────────────────────────────────────

/**
 * Validates that a file path is safe to pass to external processes.
 * Resolves to an absolute path, confirms the file exists, and rejects
 * any path containing shell meta-characters that could enable injection.
 */
export function validateFilePath(filePath: string): string {
    // Reject characters that have special meaning in shell contexts
    const forbidden = /[;|&$`(){}[\]<>\n\r\0"'\\]/;
    if (forbidden.test(filePath)) {
        throw new Error(
            `Invalid file path — contains forbidden characters: ${filePath}`
        );
    }

    const resolved = path.resolve(filePath);

    if (!fs.existsSync(resolved)) {
        throw new Error(`File not found: ${resolved}`);
    }

    return resolved;
}

// ── Video Aspect Ratio Detection ─────────────────────────────────

export interface VideoMetadata {
    width: number;
    height: number;
    duration: number;
    aspectRatio: string;
    isVertical: boolean;
    isHorizontal: boolean;
    isSquare: boolean;
}

/**
 * Get video metadata including aspect ratio using ffprobe.
 * This prevents "stretched" videos on Bluesky by ensuring proper metadata.
 */
export async function getVideoMetadata(filePath: string): Promise<VideoMetadata> {
    // Validate path before passing to ffprobe
    let safePath: string;
    try {
        safePath = validateFilePath(filePath);
    } catch (e) {
        return Promise.reject(e);
    }

    return new Promise((resolve, reject) => {
        ffmpeg.ffprobe(safePath, (err, metadata) => {
            if (err) {
                reject(new Error(`ffprobe failed: ${err.message}`));
                return;
            }

            const videoStream = metadata.streams.find(s => s.codec_type === "video");
            if (!videoStream || !videoStream.width || !videoStream.height) {
                reject(new Error("No video stream found in file"));
                return;
            }

            const width = videoStream.width;
            const height = videoStream.height;
            const duration = metadata.format.duration || 0;

            // Calculate aspect ratio
            const gcd = (a: number, b: number): number => b === 0 ? a : gcd(b, a % b);
            const divisor = gcd(width, height);
            const aspectRatio = `${width / divisor}:${height / divisor}`;

            resolve({
                width,
                height,
                duration: Math.round(duration * 10) / 10,
                aspectRatio,
                isVertical: height > width,
                isHorizontal: width > height,
                isSquare: width === height,
            });
        });
    });
}

// ── Thread Creation ─────────────────────────────────────────────

export interface ThreadPost {
    text: string;
    mediaPaths?: string[];
    altText?: string;
    altVideoText?: string;
}

/**
 * Post a thread to Bluesky. Each post is connected via "reply" reference.
 * Returns array of posted URIs.
 */
export async function postThread(
    thread: ThreadPost[],
    agent: import("@atproto/api").BskyAgent
): Promise<string[]> {
    if (thread.length === 0) {
        throw new Error("Thread cannot be empty");
    }

    const postedUris: string[] = [];
    let parentUri: string | undefined;
    let parentCid: string | undefined;

    for (let i = 0; i < thread.length; i++) {
        const post = thread[i];

        // Build record
        const record: import("@atproto/api").AppBskyFeedPost.Record = {
            text: post.text,
            createdAt: new Date().toISOString(),
        };

        // Add reply reference if not first post
        if (parentUri && parentCid) {
            record.reply = {
                root: {
                    uri: postedUris[0], // First post is root
                    cid: "", // Will be fetched
                },
                parent: {
                    uri: parentUri,
                    cid: parentCid,
                },
            };
        }

        // TODO: Add media handling here (similar to cli.ts)
        // For now, text-only thread support

        try {
            const res = await agent.post(record);
            postedUris.push(res.uri);
            parentUri = res.uri;
            parentCid = res.cid;
            console.log(`Thread post ${i + 1}/${thread.length}: ${res.uri}`);
        } catch (err) {
            const msg = err instanceof Error ? err.message : String(err);
            throw new Error(`Failed to post thread ${i + 1}: ${msg}`);
        }
    }

    return postedUris;
}
```

### tsconfig.json

```json
{
    "compilerOptions": {
        "target": "ESNext",
        "module": "ESNext",
        "moduleResolution": "node",
        "strict": true,
        "esModuleInterop": true,
        "skipLibCheck": true,
        "forceConsistentCasingInFileNames": true,
        "resolveJsonModule": true,
        "outDir": "./dist"
    },
    "include": [
        "scripts/**/*"
    ],
    "exclude": [
        "node_modules"
    ]
}
```

