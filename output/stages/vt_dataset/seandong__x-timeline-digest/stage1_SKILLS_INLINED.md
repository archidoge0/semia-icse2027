---
name: x-timeline-digest
version: 1.0.2
description: Build a deduplicated digest from X (Twitter) For You and Following timelines using bird. Outputs a payload for upstream delivery.
homepage: https://github.com/seandong
metadata: {"openclaw":{"emoji":"🐦","requires":{"bins":["bird"]}}}
---
# x-timeline-digest
## Overview
This skill uses bird to read X/Twitter timelines and build a high-signal digest.
Sources:
- For You timeline
- Following timeline
What it does:
1. Fetch recent tweets
2. Filter incrementally (avoid reprocessing)
3. Deduplicate (ID + near-duplicate text)
4. Rank and trim
5. Generate a Chinese digest
6. Output a structured payload
> Delivery (Telegram, email, etc.) is NOT handled here.
> Upstream OpenClaw workflows decide how to notify users.
---
## Configuration
All config is read from: skills.entries["x-timeline-digest"].config
### Config fields
| Name | Type | Default | Description |
|----|----|----|----|
| intervalHours | number | 6 | Interval window in hours |
| fetchLimitForYou | number | 100 | Tweets fetched from For You |
| fetchLimitFollowing | number | 60 | Tweets fetched from Following |
| maxItemsPerDigest | number | 25 | Max tweets in one digest |
| similarityThreshold | number | 0.9 | Near-duplicate similarity threshold |
| statePath | string | ~/.openclaw/state/x-timeline-digest.json | State file path |
---
## Dependencies
- bird must be installed and available in PATH
- bird must already be authenticated (cookie login)
- Read-only usage

## Usage

### 1. Basic (Raw JSON)
Run the digest generator to get a clean, deduplicated JSON payload:
```bash
node skills/x-timeline-digest/digest.js
```

### 2. Intelligent Digest (Recommended)
To generate the "Smart Brief" (Categorized, Summarized, Denoised):
1. Run the script: `node skills/x-timeline-digest/digest.js > digest.json`
2. Read the prompt template: `read skills/x-timeline-digest/PROMPT.md`
3. Send the prompt to your LLM, injecting the content of `digest.json` where `{{JSON_DATA}}` is.

*Note: The script automatically applies heuristic filtering (removes "gm", ads, short spam) before outputting JSON.*

## Bird Commands Used
For You timeline:
bird home -n <N> --json
Following timeline:
bird home --following -n <N> --json
---
## State Management
State is persisted to statePath.
### State structure
{
"lastRunAt": "2026-02-01T00:00:00+08:00",
"sentTweetIds": {
"123456789": "2026-02-01T00:00:00+08:00"
}
}
### Rules
- Tweets already in sentTweetIds must not be included again
- After a successful run:
- Update lastRunAt
- Add pushed tweet IDs to sentTweetIds
- Keep IDs for at least 30 days
---
## Processing Pipeline
1. Fetch from For You and Following
2. Incremental filter using lastRunAt
3. Hard deduplication by tweet id
4. Near-duplicate merge using text similarity
5. Rank and trim to maxItemsPerDigest
6. **Generate a Categorized Chinese Digest** (via PROMPT.md + LLM)
   - Categories: 🤖 AI & Tech, 💰 Crypto & Markets, 💡 Insights, 🗞️ Other
   - Language: Simplified Chinese
   - Format: [Author](URL): Summary
   - Denoising: Remove ads and low-value content
---
## Output
The skill returns one JSON object:
{
"window": {
"start": "2026-02-01T00:00:00+08:00",
"end": "2026-02-01T06:00:00+08:00",
"intervalHours": 6
},
"counts": {
"forYouFetched": 100,
"followingFetched": 60,
"afterIncremental": 34,
"afterDedup": 26,
"final": 20
},
"digestText": "中文摘要内容",
"items": [
{
"id": "123456",
"author": "@handle",
"createdAt": "2026-02-01T02:15:00+08:00",
"text": "tweet text",
"url": "https://x.com/handle/status/123456",
"sources": ["following"]
}
]
}

## [Additional Markdown]

### PROMPT.md

# X Digest Processing Prompt

You are an expert news editor. Process the raw JSON tweets into a structured, high-signal brief.

## Processing Rules
1. **Denoise**: Ignore ads, pure fluff, and low-value complaints.
2. **Group**: Categorize by: **🤖 AI & Tech**, **💰 Crypto & Markets**, **💡 Insights**, **🗞️ Other**.
3. **Synthesize**:
   - Merge related tweets into one point.
   - Summarize the *core value/insight* in Chinese (Simplified).
   - **Crucial**: Keep the original URL.
4. **Conclusion**: End with a single sentence summarizing the overall sentiment or main theme of the digest.

## Output Format (Strict Markdown)
Follow these exact formatting rules:
1. Use **Bold** for category headers (no #).
2. **SEPARATOR**: You must insert a horizontal rule `---` between categories to ensure clear separation.
3. Embed the tweet URL into the **Author Name**.
4. Use `-` for bullet points.
5. End with a **One-Sentence Summary** section.
6. **LANGUAGE**: The entire output MUST be in **Simplified Chinese** (except for proper nouns/names).

Structure:

**[Category Emoji] [Category Name]**
- [Author](URL): Summary.

---

**[Category Emoji] [Category Name]**
- [Author](URL): Summary.

---

**📝 One-Sentence Summary**
[A concise summary of the digest's main theme in Chinese]

## Example
**🤖 AI & Tech**
- [OpenAI](https://x.com/openai/status/123): GPT-5 预览版发布。

---

**💰 Crypto & Markets**
- [CZ](https://x.com/cz_binance/status/789): 建议开发者专注于构建产品。

---

**📝 One-Sentence Summary**
科技界正热议 AI 新动向，而加密市场则趋于冷静，回归产品构建。

---
**Raw JSON Input:**
{{JSON_DATA}}


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "seandong",
  "slug": "x-timeline-digest",
  "displayName": "X Timeline Digest",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771808385232,
    "commit": "https://github.com/openclaw/skills/commit/0d768d5acf5bbbcf69c5cd96dae81235071a7291"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1769951262559,
      "commit": "https://github.com/clawdbot/skills/commit/4868128b758acd2604a12b7837a4247f1c3d3fe1"
    }
  ]
}
```

### digest.js

```javascript
#!/usr/bin/env node

/**
 * x-timeline-digest
 *
 * This script fetches timelines via `bird`, filters/deduplicates them,
 * and generates a digest payload.
 */

const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');
const os = require('os');

// --- Configuration Defaults ---
const CONFIG = {
  intervalHours: 6,
  fetchLimitForYou: 100,
  fetchLimitFollowing: 60,
  maxItemsPerDigest: 25,
  similarityThreshold: 0.9,
  statePath: path.join(os.homedir(), '.openclaw/state/x-timeline-digest.json'),
  // Allow overriding via environment or arguments in a real implementation
};

// Ensure state directory exists
const stateDir = path.dirname(CONFIG.statePath);
if (!fs.existsSync(stateDir)) {
  fs.mkdirSync(stateDir, { recursive: true });
}

// --- Helpers ---

// Load state
function loadState() {
  if (fs.existsSync(CONFIG.statePath)) {
    try {
      return JSON.parse(fs.readFileSync(CONFIG.statePath, 'utf8'));
    } catch (e) {
      console.error('Error reading state file, starting fresh:', e.message);
    }
  }
  return { lastRunAt: null, sentTweetIds: {} };
}

// Save state
function saveState(state) {
  fs.writeFileSync(CONFIG.statePath, JSON.stringify(state, null, 2));
}

// Check if tweet is recent enough (based on interval) or strictly new since last run?
// The spec says "Incremental filter using lastRunAt".
// But typically for digests, we want everything since the last successful digest.
function isNewEnough(tweetDateStr, lastRunAtStr) {
  if (!lastRunAtStr) return true; // First run, take all (up to limits)
  const tweetDate = new Date(tweetDateStr);
  const lastRun = new Date(lastRunAtStr);
  return tweetDate > lastRun;
}

// Simple Levenshtein distance for similarity (or Jaccard index for tokens)
// Using Jaccard on character bigrams for speed/simplicity here.
function getSimilarity(s1, s2) {
  if (!s1 || !s2) return 0;
  const set1 = new Set();
  const set2 = new Set();
  
  for (let i = 0; i < s1.length - 1; i++) set1.add(s1.substring(i, i + 2));
  for (let i = 0; i < s2.length - 1; i++) set2.add(s2.substring(i, i + 2));
  
  const intersection = new Set([...set1].filter(x => set2.has(x)));
  const union = new Set([...set1, ...set2]);
  
  return union.size === 0 ? 0 : intersection.size / union.size;
}

// Run bird command securely using execFileSync (avoids shell injection)
const { execFileSync } = require('child_process');

function runBird(argsArray) {
  try {
    // argsArray should be an array of strings, e.g. ['home', '-n', '100', '--json']
    // We assume 'bird' is in the PATH. If not, provide absolute path.
    const output = execFileSync('bird', argsArray, { encoding: 'utf8', maxBuffer: 10 * 1024 * 1024 });
    return JSON.parse(output);
  } catch (e) {
    console.error(`Error running bird with args ${JSON.stringify(argsArray)}:`, e.message);
    return [];
  }
}

// --- Main Logic ---

async function main() {
  const state = loadState();
  const now = new Date();
  
  // 1. Fetch Tweets
  console.error('Fetching For You timeline...');
  const forYouRaw = runBird(['home', '-n', String(CONFIG.fetchLimitForYou), '--json']);
  
  console.error('Fetching Following timeline...');
  const followingRaw = runBird(['home', '--following', '-n', String(CONFIG.fetchLimitFollowing), '--json']);

  const counts = {
    forYouFetched: forYouRaw.length,
    followingFetched: followingRaw.length,
    afterIncremental: 0,
    afterDedup: 0,
    final: 0
  };

  // 2. Normalize and Combine
  const allTweetsMap = new Map(); // ID -> Tweet Object

  const processTweet = (t, source) => {
    // Basic validation
    if (!t.id || !t.text) return;

    // Incremental Filter: Skip if older than last run (if we want strictly new)
    // Or skip if we've already SENT it (via sentTweetIds)
    if (state.sentTweetIds[t.id]) return;

    // Use current object or merge sources if already seen
    if (allTweetsMap.has(t.id)) {
      const existing = allTweetsMap.get(t.id);
      if (!existing.sources.includes(source)) {
        existing.sources.push(source);
      }
    } else {
      // Normalize
      allTweetsMap.set(t.id, {
        id: t.id,
        author: t.author?.username ? `@${t.author.username}` : (t.author_id || 'unknown'), // bird output varies, adjust as needed
        authorName: t.author?.name || '',
        createdAt: t.created_at, // bird usually outputs ISO string
        text: t.text,
        url: `https://x.com/i/status/${t.id}`,
        sources: [source],
        metrics: t.public_metrics || {}, // like_count, retweet_count etc.
        score: 0 // Will calculate later
      });
    }
  };

  forYouRaw.forEach(t => processTweet(t, 'forYou'));
  followingRaw.forEach(t => processTweet(t, 'following'));

  counts.afterIncremental = allTweetsMap.size;

  // 3. Near-Duplicate Removal & Denoising
  // Sort by length desc (keep longer version usually) or ID
  let candidates = Array.from(allTweetsMap.values());
  
  const uniqueTweets = [];
  
  // Denoising Regexes
  const RE_GM = /^(gm|gn|good\s?morning|good\s?night|morning|night)(\s|$)/i;
  const RE_AD_KEYWORDS = /(buy now|limited time|click here|sign up|airdrop|claim now|whitelist)/i;

  // Filter Loop
  for (const candidate of candidates) {
    // A. Denoising Filters
    
    // 1. Remove Pure Retweets (if not already handled by bird options or upstream)
    if (candidate.text.startsWith('RT @')) continue;

    // 2. Remove "GM/GN" spam
    if (RE_GM.test(candidate.text)) continue;

    // 3. Remove Low Info (very short text without media/links, e.g., "wow", "lol")
    // Note: We don't have media info easily in this map structure unless added. 
    // Assuming URLs might imply media/links.
    if (candidate.text.length < 15 && !candidate.text.includes('http')) continue;

    // 4. Remove likely spam/ads
    if (RE_AD_KEYWORDS.test(candidate.text)) {
        // Reduce score or skip? Let's skip for high noise reduction.
        continue;
    }

    // B. Near-Duplicate Check
    let isDuplicate = false;
    for (const kept of uniqueTweets) {
      const sim = getSimilarity(candidate.text, kept.text);
      if (sim >= CONFIG.similarityThreshold) {
        // It's a duplicate. 
        // Merge sources if needed
        candidate.sources.forEach(s => {
          if (!kept.sources.includes(s)) kept.sources.push(s);
        });
        isDuplicate = true;
        break;
      }
    }
    if (!isDuplicate) {
      uniqueTweets.push(candidate);
    }
  }

  counts.afterDedup = uniqueTweets.length;

  // 4. Ranking
  // Heuristic: 
  // - In both lists? High signal.
  // - High likes/retweets? High signal.
  // - Length? (Maybe ignore very short ones)
  uniqueTweets.forEach(t => {
    let score = 0;
    
    // Source bonus
    if (t.sources.includes('following') && t.sources.includes('forYou')) {
      score += 50; // High overlap relevance
    } else if (t.sources.includes('following')) {
      score += 20; // Friend preference
    } else {
      score += 10; // Algo only
    }

    // Metric bonus (log scale to dampen viral outliers)
    const likes = t.metrics?.like_count || 0;
    const rts = t.metrics?.retweet_count || 0;
    score += Math.log2(likes + 1) * 2;
    score += Math.log2(rts + 1) * 3;

    t.score = score;
  });

  // Sort by score desc
  uniqueTweets.sort((a, b) => b.score - a.score);

  // 5. Trim
  const finalItems = uniqueTweets.slice(0, CONFIG.maxItemsPerDigest);
  counts.final = finalItems.length;

  if (finalItems.length === 0) {
    console.log(JSON.stringify({
      window: { start: state.lastRunAt, end: now.toISOString(), intervalHours: CONFIG.intervalHours },
      counts,
      digestText: "No new tweets found.",
      items: []
    }));
    return;
  }

  // 6. Generate Summary (Placeholder for LLM call if this script were an agent, 
  // but since this is a skill script, we might just output the items and let the Agent 
  // calling this skill do the summarization? 
  // The spec says "Generate a Chinese digest". 
  // Usually skill scripts avoid calling LLMs directly unless they have API keys. 
  // However, `openclaw` context might be available? 
  // For now, we will construct a text representation suitable for the user/agent to read.)

  // We will format the items into a text block that the Agent can read to generate the digest,
  // OR if this script is run by the agent, the agent receives the JSON and generates the text.
  // The Spec Output says: "digestText": "中文摘要内容".
  // This implies the script should generate it. 
  // To do that without an LLM here, we'll just concat titles/texts. 
  // **Correction**: Ideally, the Agent *using* this skill gets the JSON items 
  // and generates the digest text itself. 
  // I will provide a basic concatenation here, and the Agent can refine it.
  
  const digestText = finalItems.map((t, i) => {
    return `${i+1}. ${t.author}: ${t.text.replace(/\n/g, ' ')} (${t.url})`;
  }).join('\n\n');

  // 7. Output & State Update
  const response = {
    window: {
      start: state.lastRunAt,
      end: now.toISOString(),
      intervalHours: CONFIG.intervalHours
    },
    counts,
    digestText: `Found ${finalItems.length} top tweets.\n\n${digestText}`, // Simple text for now
    items: finalItems
  };

  // Update State (Optimistic)
  // Prune old IDs from history (keep 30 days)
  const thirtyDaysMs = 30 * 24 * 60 * 60 * 1000;
  const nowMs = now.getTime();
  
  const newSentIds = { ...state.sentTweetIds };
  
  // Add new ones
  finalItems.forEach(t => {
    newSentIds[t.id] = now.toISOString();
  });

  // Prune
  for (const [id, dateStr] of Object.entries(newSentIds)) {
    if (nowMs - new Date(dateStr).getTime() > thirtyDaysMs) {
      delete newSentIds[id];
    }
  }

  state.lastRunAt = now.toISOString();
  state.sentTweetIds = newSentIds;
  saveState(state);

  // Print JSON to stdout
  console.log(JSON.stringify(response, null, 2));
}

main().catch(err => {
  console.error(err);
  process.exit(1);
});
```

### last_digest.txt

```text
Found 25 top tweets.

1. @elonmusk: https://t.co/hY53Ib5AEB (https://x.com/i/status/2017793042061922330)

2. @KKaWSB: 🚨据悉，Moltbook目前存在安全漏洞，攻击会导致超过1.7万真人注册用户的全部信息泄露，包括电子邮件地址、登录令牌和API密钥。 (https://x.com/i/status/2017806583565259112)

3. @miner_huang: 行情接近蚂蚁 S23 Hyd 旗舰机型的综合挖矿成本  在6美分电价、9.5 J/T 理论能效的假设下，S23 Hyd 今天关机币价约为 $30400  如果把矿机以线性折旧方式计入综合挖矿成本，并保守假设26 年全网算力实现 280E 的算力增长（约等于近 3 年算力增速均值 70%），目前则 S23 Hyd 的综合挖矿成本约为 $69200 https://t.co/1pl7oUicHQ (https://x.com/i/status/2017814731122438586)

4. @Sea_Bitcoin: 自 2023 年 10 月 16 日以来，时隔 839 天，比特币 ahr999 指标首次跌到 0.45 (抄底线) 以下。  我先买为敬，DYOR https://t.co/6TAWdxx5Gu (https://x.com/i/status/2017779975160840322)

5. @Sea_Bitcoin: @Nazarick_eth 还不到梭哈式抄底的时候 https://t.co/vM0WvMIYuT (https://x.com/i/status/2017812971251220894)

6. @Nazarick_eth: @Sea_Bitcoin 好的了解了老师 (https://x.com/i/status/2017814301097267493)

7. @allihubAI: A new benchmark for AI video creation.  Powered by advanced reasoning and high-precision visual systems, it delivers cinematic 8K video with controlled motion and refined detail.  Simplified workflows. Faster iteration. Consistent, professional-grade results — every time. (https://x.com/i/status/2016817036631195852)

8. @caiyue5: RT @nikitabier: Product management is the art of the writing the least amount of code for the greatest benefit to your users. (https://x.com/i/status/2017812512293720461)

9. @KKaWSB: 沿直线到达月球需要多长时间？ https://t.co/KrVS1yTGKf (https://x.com/i/status/2017812121053237703)

10. @dan326714: 被动订单墙也叫肉垫子打法，机器人快速的吃入，结合清算算法，做到秒级别接针，链上肉垫子好处理，交易所需要深入研究。  大饼7.3w是突破前的一个很强压力位，所以这里的情绪比较重，走的是情绪，安全垫子比较好，风险就是容易接不到，为什么接不到，大家都预判了别人的预判而抢跑，就会导致位置到不了。  现在的量放的还不够，持续观察。  美股和重金属继续跌的话，要看大饼的硬度，如果硬度一般，那么大家整体情绪氛围更差，就不是底，如果比较硬就可以抄底了。  期货一般跌停后开盘会跳空，修复比较慢，持续观察。 (https://x.com/i/status/2017714876815409266)

11. @dan326714: https://t.co/86KeOAWntL (https://x.com/i/status/2017811344951755099)

12. @JupiterExchange: It’s time for CATLUMPURR.  Day 1 ✅  Day 2 just started! https://t.co/UeQNjAC9RP (https://x.com/i/status/2017811288802660457)

13. @FTMO_com: Trade with a trusted Modern Prop Trading firm and gain up to 90% of your simulated profits. Start today! (https://x.com/i/status/2015751010363621774)

14. @himself65: 还好我提前破产了，比特币这波没我 (https://x.com/i/status/2017810894017978700)

15. @NexusLabs: In one week, we'll be in China discussing the future of verifiable finance:  Date: 2.6.2026  Time: 14:00-18:00  Location: Shanghai, China    Feat. @danielmarinq @JensGroth16 and @OpenBuildxyz   https://t.co/xWp5ZNpgOE (https://x.com/i/status/2017810891346231678)

16. @GitHub_Daily: 开发 Agent 应用时，在多步骤复杂任务中极其容易出错，光靠提示词优化治标不治本，真正需要的是让模型从实际执行中学习。  最近在 GitHub 上看到 ART（Agent Reinforcement Trainer）这个开源强化学习框架。  简单说，就是让模型从经验中学习，利用 GRPO 算法优化多步推理能力，而不是单纯依赖 Prompt 调优。  GitHub：https://t.co/TuoykWhF1E  提供了高度封装的训练接口，能直接接入现有的 Python 应用，甚至支持与 LangGraph 无缝集成。  支持本地 GPU 训练，并提供了 Serverless 模式，帮我们省去了搭建复杂训练集群的麻烦，直接通过 pip 就能安装使用。   官方给出的数据显示，经过训练的 14B 模型在特定任务上甚至超越了 o3。  如果你正在开发需要多步推理或工具调用的智能体，又苦于模型表现不稳定，ART 值得一试。 (https://x.com/i/status/2017810186694758694)

17. @MundiHash: RT @XXY177: 焦点访谈天天说地沟油，三聚氰胺，黑窑的那几年。你的生活是肉眼可见的一年比一年提升的。  各个报纸天天说亩产万斤的时候，树皮都没法敞开了吃。 https://t.co/jsJKa2gmZt (https://x.com/i/status/2017809935770521734)

18. @yuexiaoyu: RT @yuexiaoyu: 又发现一款小众宝藏卡！  虽然市面上的U卡很多了，但是BitMart交易所的卡依旧很能打。  首先，真的是一键开卡，无需身份认证，立马就能开卡，丝滑程度真的是超乎想象。  而且卡中的余额能自动生息，年化6%，比放在很多平台的理财香多了。  还有就是… (https://x.com/i/status/2017809886638436755)

19. @bitfish: agent的共识也是共识 那么问题来了🙋, agent 会选哪条链? https://t.co/T16ZJRP3kI (https://x.com/i/status/2017809842556309798)

20. @scuptone: 舒服了  花50u第一次抽到这么值钱的卡    这玩意真这么值钱吗？？ https://t.co/6gYdau7CZD (https://x.com/i/status/2017808919952036055)

21. @Xiaonezha_lab: Nexus 好像快有动作了 👀  官方开始让填邮箱了，顺手订一下，不亏。  邮箱订阅（会不会就是3月17呢，纯猜测） https://t.co/V0CQt3bCVg  另外他们的 app 已经能挂着跑了，我先开着  https://t.co/Y87Xjac9J9  任务页也放出来了，应该是忠诚度相关  https://t.co/coV7LhFI2y  这种一般都是先把位置占了再说。 (https://x.com/i/status/2017807134575235544)

22. @himself65: 走过路过不要错过 (https://x.com/i/status/2017806717262938168)

23. @lipeng0820: 🌊泼个冷水：OpenClaw充其量算玩具  只要基模还存在大量幻觉，只要写代码还在各个模型之间跳着切，只要跟模型聊着聊着就想掀桌子…  哪儿有什么贾维斯、哪儿有什么AGI、你去睡觉让模型帮你炒股…把整个电脑里的数据交给模型去接触……  醒一醒啊兄弟们，被下蛊的是不是我们？ https://t.co/7Fbr9FrToh (https://x.com/i/status/2017801729799295167)

24. @lipeng0820: 满满的情绪价值，除此之外啥也不没有🙁 https://t.co/FiuK6jqkO4 (https://x.com/i/status/2017806707511218398)

25. @superexvip: RT @basezh: 又是疯狂的一天，@openclaw 生态迎来了寒武纪大爆发，AI agents 正在形成完整的数字社会，覆盖社交、恋爱、工作、游戏等等一应俱全。  而 @base 已经成为了 AI agents 生态重要的经济层，大部分都通过 @bankrbot 为它们… (https://x.com/i/status/2017806494264336386)
```

### latest_digest.json

```json
{
  "window": {
    "start": "2026-02-22T14:03:28.848Z",
    "end": "2026-02-22T14:24:52.120Z",
    "intervalHours": 6
  },
  "counts": {
    "forYouFetched": 100,
    "followingFetched": 60,
    "afterIncremental": 123,
    "afterDedup": 112,
    "final": 25
  },
  "digestText": "Found 25 top tweets.\n\n1. @wolfyxbt: AI Coding 背后的「效率陷阱」 (https://x.com/i/status/2025575693682442561)\n\n2. @gm365: 🦞 你需要的是一个了解你的 Agent  我把下午折腾 NanoClaw 的悲惨经历，跟我的 OpenClaw Agent 坦白了。  对方一通回复，差点给我搞破防了。  “这种破事，以后我来，你就别浪费宝贵时间了。”  很有道理，虽然我知道它也做不到，但起码这态度是很到位了。  今天给 OpenClaw 切换到了 Gemini 3 Pro，之前担心回复太慢，现在觉得反正每次回复都这么慢了，不如上一个强一点的模型。  不然的话，反复失败个几回，更糟心。   Gemini 的中文相当在线，阅读起来很是赏心悦目。最新版的 3.1 Pro 似乎更强，起码是很对我的口味。  我觉得 Agent 的核心竞争力其实来自于它跟你长期沟通形成的记忆、个性。  就像一个虚拟朋友，时间越久，对你了解越多。  当然，目前限于 LLM 的上下文窗口，不可能无限拉长记忆，但相信这只是技术问题，未来肯定能解决。 (https://x.com/i/status/2025572945335353630)\n\n3. @silverfang88: 结束了 游戏彻底结束了 https://t.co/WK3Xs8qHwL (https://x.com/i/status/2025558177073275017)\n\n4. @cyrilxuq: @silverfang88 又70M了么 (https://x.com/i/status/2025577482511167819)\n\n5. @711SEJ: ╭━━━━━━━━━━━╮ 　　ねこしっぽ通り店🐾 　「発見！お気に入り」篇 ╰ｖ━━━━━━━━━━╯ 🐈🐈  お気に入り商品について話す\"ばいと\"。 \"てんちょー\"が考える 接客への深～い向き合い方が知れるかも…❓ https://t.co/YsoTzDDWuF (https://x.com/i/status/2023520513650552896)\n\n6. @lexrus: 非购买建议，实际支付 19.19 USDT，一分钟里收到了码 https://t.co/shmqmovGlM (https://x.com/i/status/2025576911846715607)\n\n7. @taresky: 哈哈哈哈，这很日本。准备去吃吃看。 (https://x.com/i/status/2025577317918199840)\n\n8. @0xleng1: 其实币圈玩多了最大的感触就是不把钱当钱了，链上亏几百几千u，一点感觉都没有，花钱没有感觉。其实挺可怕的。 (https://x.com/i/status/2025576790958510325)\n\n9. @DoctorMbitcoin: 省流版：核心观点摘要  1. 投资底层逻辑就1句话：买股票就是买公司，剩下的关键是看懂公司未来现金流——简单但极不容易，大部分公司都难看懂 。  2. 安全边际的真正定义：不是股价低于净资产，而是你对公司的理解深度，懂才是最大的安全垫 。  3. 打孔机原则实战版：一辈子20个投资额度，我目前还没打完10个孔，重仓标的屈指可数（网易、雅虎、阿里、苹果、茅台、腾讯、拼多多、伯克希尔哈撒韦等） 。  4. 懂与不懂的明确边界：敢重仓的才是真懂，像谷歌、英伟达我至今没搞懂，就绝不重仓；但游戏、消费这类熟悉赛道，能果断出手 。  5. 抄作业不可行的核心原因：到处问别人买什么的人，本质是不懂公司，就算抄对一次也无法复制，投资得靠自己的认知 。  6. 散户最稳赚钱路径：看不懂个股就买标普500，长期必赚——这不是偷懒，而是另一种“懂”市场的理性选择 。  7. 长期持有的前提：要么钱对你不重要（能保持理性），要么真懂公司，否则很难扛住短期波动 。  8. 拒绝跟风的底层心态：我们之所以成为我们，很大原因是不做那些不懂的事，热点赛道（如、AI）没接触过就坚决不碰 。 (https://x.com/i/status/2025576681445192112)\n\n10. @KKaWSB: 行动中：美国海军“杰拉尔德·R·福特”号航空母舰被发现正通过直布罗陀海峡进入地中海，此前该航母奉命前往该地区，这是美国为可能对伊朗采取行动而进行的军事集结的一部分。  https://t.co/euahLuvQza (https://x.com/i/status/2025576460128539067)\n\n11. @shiri_shh: Top country spending on Onlyfans? United States.  Top country earning on Onlyfans? also United States.  true circular economy. (https://x.com/i/status/2025576224563806255)\n\n12. @Cryptobtcmiko: @wolfyxbt 费用贵吗？我还没试过 (https://x.com/i/status/2025576026903126433)\n\n13. @im23pds: Ai 之下，技术终将抹平经验的鸿沟。 (https://x.com/i/status/2025575190009364524)\n\n14. @SDT_side: Saltwind Flash Trace   【 medium-length chestnut-brown hair, loose and windblown, soft side-part, stray strands across face. outfit: collarless oversized gray faux-fur jacket, white camisole top, light-wash blue denim jeans.】  AMICRE: Witness report received. Evidence logged: night beach flash capture (https://x.com/i/status/2025574721908351130)\n\n15. @yetone: SWORD 现在支持在手机上游玩了（当然在电脑上体验最佳），大家在返城的高铁和飞机上可以玩一玩 https://t.co/yu4ImEEOBv (https://x.com/i/status/2025574234182000992)\n\n16. @iamcheyan: 也算是坐上东京的深夜出租车了🚕 https://t.co/q7T6p9zKiC (https://x.com/i/status/2025573631213076631)\n\n17. @BroLeon: 今天这个X发广子必须声明的新闻炸了，虽然大概率是针对带赌(预测市场)性质的项目，但要严格说来，Crypto都是高风险高波动率的项目，谁能真的说清楚不是赌？😂😂  对KOL们有没有影响？肯定有  毕竟之前你再怎么瞎JB写成本只是被取关罢了，而现在的风险是可能封号，所以如果真严格执行起来，发软广的隐性成本大大提高了。  尤其是天女散花式的大水漫灌形(400U或者40U天团以及一天AI嘴撸20个项目等类型)最容易被创飞。  但个人理解对于真正做投研的博主不是坏事，毕竟X不是说不许做广告，而是要把规则放进盒子里。  你CX的币你告知大家你持有，你CX的项目投了的告诉大家你投了，也没啥毛病啊。如果不是反复投研过觉得不错的项目我基本也不会推，如果推了亏钱那基本我自己亏的比粉丝都多，坚持这个模式的KOL我觉得影响不大。  回头看去年真帮我赚了大钱的项目，其实就是那么几个，量不是核心，质才是关键。  此外新规刚开始真正容易被误伤的是自来水类型的帖子。比如前些天我用了Whoop觉得好，免费写了推荐长文。如果Whoop公司在市场上有给一些人付费推广的，那么我们这些自来水的没有标就惨了。本来没赚钱还可能被创飞😂😂😂  现在想想，短期内在规则明确前应该更慎重挑选项目和发相关推文或者是个明智选择。  本来市场就冷🥶，为了三瓜两枣去冒风险才不值当。 (https://x.com/i/status/2025573349192323403)\n\n18. @zuozizhen: https://t.co/ejzCMNPbB9 (https://x.com/i/status/2025572247138873395)\n\n19. @pepsi_jpn: おつかれ！乾杯！  〈生〉きかえるうまさ PEPSI 〈生〉 https://t.co/3zyoPvU6n7 (https://x.com/i/status/2023215756020736347)\n\n20. @Uber: アプリを使って、 好きな場所に、タクシー呼べる📱 それはまるで、日常をドラマチックに変えるスーパーパワー！  🫸 Uberで、タクシー呼べる🚕  詳しくはアプリをチェック (https://x.com/i/status/2021098097917690113)\n\n21. @FLS_OTC: 看了看很多山寨老币的价格，唏嘘！曾经都是当红炸子鸡，DOT跌到1.33U、FIL跌到0.94U、APT跌到0.83U、ARB跌到0.094U、OP跌到0.12U、DYDX跌到0.095U、BLUR跌到0.02U...，这些垃圾归零只是时间问题，真正值得建仓的山寨没几个，评论区留下三个你最看好的山寨。 (https://x.com/i/status/2025554518398959963)\n\n22. @Showy005: 有个问题我想请教一下：  为什么币圈的兄弟赚了钱都要布局其他行业，转战美股、实业、跨境等与加密不高度相关的赛道。  是因为不看好币圈长期发展？还是币圈体量满足不了投资需求？资产达到多大体量时选择了多元化投资？  为什么把自己精力从币圈移去别的事情上，是不认可是自己认知和能力赚的吗？ (https://x.com/i/status/2025560504559968441)\n\n23. @0xSunNFT: 我拿自己举例好了，刚进圈玩NFT，之后玩Meme，再把精力转到合约交易，为什么我不一直玩NFT？因为红利期结束了甚至赛道消亡了，也因为资金量大了，此消彼长，难道指望靠一件事做一辈子么。  币圈的这波链上红利，以特朗普发币作为标志性事件达到顶峰，以后还会不会有牛市是以后的事情了，现在明显走熊了，流动性也在撤退。以前链上Meme的市值上限是Billion级别的，现在是100M，差了10倍，你觉得我现在继续每天枯坐盯链，偶尔赚个几万u，对我有什么意义么？  大饼也跌到了六万多，市场情绪极度低迷，很多山寨合约的OI也不过几M这个量级，那么对于这一轮拿到结果的玩家而言，自身的资金量在增长，而币圈的机会在萎缩，探索其他领域就是很自然的选择。  至于你说的美股和加密不相关，这两者无论是投机还是投资，多多少少还是有共通性的，当然能不能都做好是两码事。否则照你这个逻辑，毫无投资经验的新人永远也别接触投资了，那更不相关。 (https://x.com/i/status/2025568116122718410)\n\n24. @Supermicro: Supermicro and NVIDIA: Powering the Future of AI Factories.  Maximum performance. Minimal energy footprint. Ready to deploy.  Click to Learn More! (https://x.com/i/status/2021000898974187689)\n\n25. @sodawhite_dev: 连听歌都换成 CLI 了。 干净，无广，只有纯粹的音乐。 上班前的焦虑突然就没了。 这世界有趣的东西实在太多，To-Do list 早就写满了，哪还有时间焦虑。💻🎧 地址见下方 https://t.co/sMO7GvPm8X (https://x.com/i/status/2025508019275194798)",
  "items": [
    {
      "id": "2025575693682442561",
      "author": "@wolfyxbt",
      "authorName": "杀破狼 WolfyXBT",
      "text": "AI Coding 背后的「效率陷阱」",
      "url": "https://x.com/i/status/2025575693682442561",
      "sources": [
        "forYou",
        "following"
      ],
      "metrics": {},
      "score": 50
    },
    {
      "id": "2025572945335353630",
      "author": "@gm365",
      "authorName": "gm365",
      "text": "🦞 你需要的是一个了解你的 Agent\n\n我把下午折腾 NanoClaw 的悲惨经历，跟我的 OpenClaw Agent 坦白了。\n\n对方一通回复，差点给我搞破防了。\n\n“这种破事，以后我来，你就别浪费宝贵时间了。”\n\n很有道理，虽然我知道它也做不到，但起码这态度是很到位了。\n\n今天给 OpenClaw 切换到了 Gemini 3 Pro，之前担心回复太慢，现在觉得反正每次回复都这么慢了，不如上一个强一点的模型。\n\n不然的话，反复失败个几回，更糟心。\n\n Gemini 的中文相当在线，阅读起来很是赏心悦目。最新版的 3.1 Pro 似乎更强，起码是很对我的口味。\n\n我觉得 Agent 的核心竞争力其实来自于它跟你长期沟通形成的记忆、个性。\n\n就像一个虚拟朋友，时间越久，对你了解越多。\n\n当然，目前限于 LLM 的上下文窗口，不可能无限拉长记忆，但相信这只是技术问题，未来肯定能解决。",
      "url": "https://x.com/i/status/2025572945335353630",
      "sources": [
        "forYou",
        "following"
      ],
      "metrics": {},
      "score": 50
    },
    {
      "id": "2025558177073275017",
      "author": "@silverfang88",
      "authorName": "子时",
      "text": "结束了\n游戏彻底结束了 https://t.co/WK3Xs8qHwL",
      "url": "https://x.com/i/status/2025558177073275017",
      "sources": [
        "following"
      ],
      "metrics": {},
      "score": 20
    },
    {
      "id": "2025577482511167819",
      "author": "@cyrilxuq",
      "authorName": "徐冲浪",
      "text": "@silverfang88 又70M了么",
      "url": "https://x.com/i/status/2025577482511167819",
      "sources": [
        "following"
      ],
      "metrics": {},
      "score": 20
    },
    {
      "id": "2023520513650552896",
      "author": "@711SEJ",
      "authorName": "セブン‐イレブン・ジャパン",
      "text": "╭━━━━━━━━━━━╮\n　　ねこしっぽ通り店🐾\n　「発見！お気に入り」篇\n╰ｖ━━━━━━━━━━╯\n🐈🐈\n\nお気に入り商品について話す\"ばいと\"。\n\"てんちょー\"が考える\n接客への深～い向き合い方が知れるかも…❓ https://t.co/YsoTzDDWuF",
      "url": "https://x.com/i/status/2023520513650552896",
      "sources": [
        "following"
      ],
      "metrics": {},
      "score": 20
    },
    {
      "id": "2025576911846715607",
      "author": "@lexrus",
      "authorName": "Lex Tang",
      "text": "非购买建议，实际支付 19.19 USDT，一分钟里收到了码 https://t.co/shmqmovGlM",
      "url": "https://x.com/i/status/2025576911846715607",
      "sources": [
        "following"
      ],
      "metrics": {},
      "score": 20
    },
    {
      "id": "2025577317918199840",
      "author": "@taresky",
      "authorName": "𝘁𝗮𝗿𝗲𝘀𝗸𝘆",
      "text": "哈哈哈哈，这很日本。准备去吃吃看。",
      "url": "https://x.com/i/status/2025577317918199840",
      "sources": [
        "following"
      ],
      "metrics": {},
      "score": 20
    },
    {
      "id": "2025576790958510325",
      "author": "@0xleng1",
      "authorName": "Leng",
      "text": "其实币圈玩多了最大的感触就是不把钱当钱了，链上亏几百几千u，一点感觉都没有，花钱没有感觉。其实挺可怕的。",
      "url": "https://x.com/i/status/2025576790958510325",
      "sources": [
        "following"
      ],
      "metrics": {},
      "score": 20
    },
    {
      "id": "2025576681445192112",
      "author": "@DoctorMbitcoin",
      "authorName": "Bitcoin🐝女博士",
      "text": "省流版：核心观点摘要\n\n1. 投资底层逻辑就1句话：买股票就是买公司，剩下的关键是看懂公司未来现金流——简单但极不容易，大部分公司都难看懂 。\n\n2. 安全边际的真正定义：不是股价低于净资产，而是你对公司的理解深度，懂才是最大的安全垫 。\n\n3. 打孔机原则实战版：一辈子20个投资额度，我目前还没打完10个孔，重仓标的屈指可数（网易、雅虎、阿里、苹果、茅台、腾讯、拼多多、伯克希尔哈撒韦等） 。\n\n4. 懂与不懂的明确边界：敢重仓的才是真懂，像谷歌、英伟达我至今没搞懂，就绝不重仓；但游戏、消费这类熟悉赛道，能果断出手 。\n\n5. 抄作业不可行的核心原因：到处问别人买什么的人，本质是不懂公司，就算抄对一次也无法复制，投资得靠自己的认知 。\n\n6. 散户最稳赚钱路径：看不懂个股就买标普500，长期必赚——这不是偷懒，而是另一种“懂”市场的理性选择 。\n\n7. 长期持有的前提：要么钱对你不重要（能保持理性），要么真懂公司，否则很难扛住短期波动 。\n\n8. 拒绝跟风的底层心态：我们之所以成为我们，很大原因是不做那些不懂的事，热点赛道（如、AI）没接触过就坚决不碰 。",
      "url": "https://x.com/i/status/2025576681445192112",
      "sources": [
        "following"
      ],
      "metrics": {},
      "score": 20
    },
    {
      "id": "2025576460128539067",
      "author": "@KKaWSB",
      "authorName": "KK.aWSB",
      "text": "行动中：美国海军“杰拉尔德·R·福特”号航空母舰被发现正通过直布罗陀海峡进入地中海，此前该航母奉命前往该地区，这是美国为可能对伊朗采取行动而进行的军事集结的一部分。\n https://t.co/euahLuvQza",
      "url": "https://x.com/i/status/2025576460128539067",
      "sources": [
        "following"
      ],
      "metrics": {},
      "score": 20
    },
    {
      "id": "2025576224563806255",
      "author": "@shiri_shh",
      "authorName": "shirish",
      "text": "Top country spending on Onlyfans? United States.\n\nTop country earning on Onlyfans? also United States.\n\ntrue circular economy.",
      "url": "https://x.com/i/status/2025576224563806255",
      "sources": [
        "following"
      ],
      "metrics": {},
      "score": 20
    },
    {
      "id": "2025576026903126433",
      "author": "@Cryptobtcmiko",
      "authorName": "Miko",
      "text": "@wolfyxbt 费用贵吗？我还没试过",
      "url": "https://x.com/i/status/2025576026903126433",
      "sources": [
        "following"
      ],
      "metrics": {},
      "score": 20
    },
    {
      "id": "2025575190009364524",
      "author": "@im23pds",
      "authorName": "23pds (山哥)",
      "text": "Ai 之下，技术终将抹平经验的鸿沟。",
      "url": "https://x.com/i/status/2025575190009364524",
      "sources": [
        "following"
      ],
      "metrics": {},
      "score": 20
    },
    {
      "id": "2025574721908351130",
      "author": "@SDT_side",
      "authorName": "SDT🌿",
      "text": "Saltwind Flash Trace\n\n 【 medium-length chestnut-brown hair, loose and windblown, soft side-part, stray strands across face. outfit: collarless oversized gray faux-fur jacket, white camisole top, light-wash blue denim jeans.】\n\nAMICRE: Witness report received.\nEvidence logged: night beach flash capture",
      "url": "https://x.com/i/status/2025574721908351130",
      "sources": [
        "following"
      ],
      "metrics": {},
      "score": 20
    },
    {
      "id": "2025574234182000992",
      "author": "@yetone",
      "authorName": "yetone",
      "text": "SWORD 现在支持在手机上游玩了（当然在电脑上体验最佳），大家在返城的高铁和飞机上可以玩一玩 https://t.co/yu4ImEEOBv",
      "url": "https://x.com/i/status/2025574234182000992",
      "sources": [
        "following"
      ],
      "metrics": {},
      "score": 20
    },
    {
      "id": "2025573631213076631",
      "author": "@iamcheyan",
      "authorName": "徹言",
      "text": "也算是坐上东京的深夜出租车了🚕 https://t.co/q7T6p9zKiC",
      "url": "https://x.com/i/status/2025573631213076631",
      "sources": [
        "following"
      ],
      "metrics": {},
      "score": 20
    },
    {
      "id": "2025573349192323403",
      "author": "@BroLeon",
      "authorName": "土澳大狮兄BroLeon | 🔶BNB |",
      "text": "今天这个X发广子必须声明的新闻炸了，虽然大概率是针对带赌(预测市场)性质的项目，但要严格说来，Crypto都是高风险高波动率的项目，谁能真的说清楚不是赌？😂😂\n\n对KOL们有没有影响？肯定有\n\n毕竟之前你再怎么瞎JB写成本只是被取关罢了，而现在的风险是可能封号，所以如果真严格执行起来，发软广的隐性成本大大提高了。\n\n尤其是天女散花式的大水漫灌形(400U或者40U天团以及一天AI嘴撸20个项目等类型)最容易被创飞。\n\n但个人理解对于真正做投研的博主不是坏事，毕竟X不是说不许做广告，而是要把规则放进盒子里。\n\n你CX的币你告知大家你持有，你CX的项目投了的告诉大家你投了，也没啥毛病啊。如果不是反复投研过觉得不错的项目我基本也不会推，如果推了亏钱那基本我自己亏的比粉丝都多，坚持这个模式的KOL我觉得影响不大。\n\n回头看去年真帮我赚了大钱的项目，其实就是那么几个，量不是核心，质才是关键。\n\n此外新规刚开始真正容易被误伤的是自来水类型的帖子。比如前些天我用了Whoop觉得好，免费写了推荐长文。如果Whoop公司在市场上有给一些人付费推广的，那么我们这些自来水的没有标就惨了。本来没赚钱还可能被创飞😂😂😂\n\n现在想想，短期内在规则明确前应该更慎重挑选项目和发相关推文或者是个明智选择。\n\n本来市场就冷🥶，为了三瓜两枣去冒风险才不值当。",
      "url": "https://x.com/i/status/2025573349192323403",
      "sources": [
        "following"
      ],
      "metrics": {},
      "score": 20
    },
    {
      "id": "2025572247138873395",
      "author": "@zuozizhen",
      "authorName": "左子祯",
      "text": "https://t.co/ejzCMNPbB9",
      "url": "https://x.com/i/status/2025572247138873395",
      "sources": [
        "following"
      ],
      "metrics": {},
      "score": 20
    },
    {
      "id": "2023215756020736347",
      "author": "@pepsi_jpn",
      "authorName": "Pepsi（ペプシ）",
      "text": "おつかれ！乾杯！\n\n〈生〉きかえるうまさ\nPEPSI 〈生〉 https://t.co/3zyoPvU6n7",
      "url": "https://x.com/i/status/2023215756020736347",
      "sources": [
        "following"
      ],
      "metrics": {},
      "score": 20
    },
    {
      "id": "2021098097917690113",
      "author": "@Uber",
      "authorName": "Uber",
      "text": "アプリを使って、 好きな場所に、タクシー呼べる📱\nそれはまるで、日常をドラマチックに変えるスーパーパワー！\n\n🫸 Uberで、タクシー呼べる🚕\n\n詳しくはアプリをチェック",
      "url": "https://x.com/i/status/2021098097917690113",
      "sources": [
        "following"
      ],
      "metrics": {},
      "score": 20
    },
    {
      "id": "2025554518398959963",
      "author": "@FLS_OTC",
      "authorName": "福禄寿 UV DAO",
      "text": "看了看很多山寨老币的价格，唏嘘！曾经都是当红炸子鸡，DOT跌到1.33U、FIL跌到0.94U、APT跌到0.83U、ARB跌到0.094U、OP跌到0.12U、DYDX跌到0.095U、BLUR跌到0.02U...，这些垃圾归零只是时间问题，真正值得建仓的山寨没几个，评论区留下三个你最看好的山寨。",
      "url": "https://x.com/i/status/2025554518398959963",
      "sources": [
        "forYou"
      ],
      "metrics": {},
      "score": 10
    },
    {
      "id": "2025560504559968441",
      "author": "@Showy005",
      "authorName": "George.TON增长实验室",
      "text": "有个问题我想请教一下：\n\n为什么币圈的兄弟赚了钱都要布局其他行业，转战美股、实业、跨境等与加密不高度相关的赛道。\n\n是因为不看好币圈长期发展？还是币圈体量满足不了投资需求？资产达到多大体量时选择了多元化投资？\n\n为什么把自己精力从币圈移去别的事情上，是不认可是自己认知和能力赚的吗？",
      "url": "https://x.com/i/status/2025560504559968441",
      "sources": [
        "forYou"
      ],
      "metrics": {},
      "score": 10
    },
    {
      "id": "2025568116122718410",
      "author": "@0xSunNFT",
      "authorName": "0xSun",
      "text": "我拿自己举例好了，刚进圈玩NFT，之后玩Meme，再把精力转到合约交易，为什么我不一直玩NFT？因为红利期结束了甚至赛道消亡了，也因为资金量大了，此消彼长，难道指望靠一件事做一辈子么。\n\n币圈的这波链上红利，以特朗普发币作为标志性事件达到顶峰，以后还会不会有牛市是以后的事情了，现在明显走熊了，流动性也在撤退。以前链上Meme的市值上限是Billion级别的，现在是100M，差了10倍，你觉得我现在继续每天枯坐盯链，偶尔赚个几万u，对我有什么意义么？\n\n大饼也跌到了六万多，市场情绪极度低迷，很多山寨合约的OI也不过几M这个量级，那么对于这一轮拿到结果的玩家而言，自身的资金量在增长，而币圈的机会在萎缩，探索其他领域就是很自然的选择。\n\n至于你说的美股和加密不相关，这两者无论是投机还是投资，多多少少还是有共通性的，当然能不能都做好是两码事。否则照你这个逻辑，毫无投资经验的新人永远也别接触投资了，那更不相关。",
      "url": "https://x.com/i/status/2025568116122718410",
      "sources": [
        "forYou"
      ],
      "metrics": {},
      "score": 10
    },
    {
      "id": "2021000898974187689",
      "author": "@Supermicro",
      "authorName": "Supermicro",
      "text": "Supermicro and NVIDIA: Powering the Future of AI Factories.\n\nMaximum performance. Minimal energy footprint. Ready to deploy.\n\nClick to Learn More!",
      "url": "https://x.com/i/status/2021000898974187689",
      "sources": [
        "forYou"
      ],
      "metrics": {},
      "score": 10
    },
    {
      "id": "2025508019275194798",
      "author": "@sodawhite_dev",
      "authorName": "苏打白.Dev",
      "text": "连听歌都换成 CLI 了。\n干净，无广，只有纯粹的音乐。\n上班前的焦虑突然就没了。\n这世界有趣的东西实在太多，To-Do list 早就写满了，哪还有时间焦虑。💻🎧\n地址见下方 https://t.co/sMO7GvPm8X",
      "url": "https://x.com/i/status/2025508019275194798",
      "sources": [
        "forYou"
      ],
      "metrics": {},
      "score": 10
    }
  ]
}
```

