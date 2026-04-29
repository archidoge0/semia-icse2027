---
name: humanizer-enhanced
description: |
  Advanced AI text humanizer for blog content. Detects and removes 34 AI writing
  patterns, adds personality/soul, and handles crypto/Web3 specific tells.
  Use when user says /humanizer, "humanize this", "remove AI patterns",
  "make it sound human", or asks to clean up blog posts, articles, or drafts.
  Features: 28 base patterns from Wikipedia's "Signs of AI writing",
  6 crypto/Web3 specific patterns, severity scoring (HIGH/MEDIUM/LOW),
  stat attribution fixer, soul/personality injection, batch mode.
metadata:
  version: 1.2.0
  author: 0G Labs content team
---

# Humanizer enhanced: remove AI writing patterns

Identify and remove signs of AI-generated text. This enhanced version includes crypto/Web3 patterns and adds personality to make content sound genuinely human-written.

## Quick start

```text
/humanizer                    # Humanize current file or selection
/humanizer path/to/file.md    # Humanize specific file
/humanizer --scan             # Scan only, don't edit (show issues)
/humanizer --batch drafts/    # Process all .md files in directory
```

---

## Process

### Step 1: Scan for patterns

Identify all AI patterns in the text, categorize by severity:

- **HIGH** — Obvious AI tells, must fix (negative parallelism, chatbot artifacts, em dash overuse, vague attributions, copula avoidance)
- **MEDIUM** — Common AI patterns, should fix (rule of three, significance inflation, synonym cycling)
- **LOW** — Minor tells, fix if time permits (title case headings, excessive bold)

### Step 2: Report findings

Show user a summary:

```text
## Humanizer scan results

HIGH (3 issues)
- Line 45: Negative parallelism "isn't X. It's Y"
- Line 89: Em dash overuse (5 instances)
- Line 120: "Research shows" without attribution

MEDIUM (5 issues)
- Line 23: Rule of three pattern
- Line 67: Copula avoidance "serves as"
...

LOW (2 issues)
- Line 12: Title case heading
...

Total: 10 issues found
Estimated humanization: ~15 edits needed
```

### Step 3: Fix (with user approval)

Ask user: "Fix all issues? Or review one by one?"

### Step 4: Add soul

After fixing patterns, review for personality. Sterile writing is still obvious AI. See `references/communication-crypto-soul-patterns.md` for the full soul/personality guide.

### Step 5: Readability check

Check Flesch-Kincaid readability. Target grade 10-12 for developer content, grade 8-10 for general audience. If score is too high (too complex), simplify longest sentences and replace jargon.

### Step 6: Em dash regression scan

After all other fixes, run a final check for em dashes (—) across the text. Humanizer rewrites can reintroduce em dashes. Remove any that were added during the fix process.

---

## Pattern routing table

All 34 patterns are documented with before/after examples in the reference files below.

| Patterns | Severity | Reference file |
|----------|----------|----------------|
| 1. Significance inflation | MEDIUM | `references/content-patterns.md` |
| 2. Promotional language | MEDIUM | `references/content-patterns.md` |
| 3. Superficial -ing analyses | MEDIUM | `references/content-patterns.md` |
| 4. Vague attributions | HIGH | `references/content-patterns.md` |
| 5. Formulaic challenges sections | MEDIUM | `references/content-patterns.md` |
| 6. Generic positive conclusions | MEDIUM | `references/content-patterns.md` |
| 7. AI vocabulary words | MEDIUM | `references/language-style-patterns.md` |
| 8. Copula avoidance | HIGH | `references/language-style-patterns.md` |
| 9. Negative parallelism | HIGH | `references/language-style-patterns.md` |
| 10. Rule of three | MEDIUM | `references/language-style-patterns.md` |
| 11. Synonym cycling | MEDIUM | `references/language-style-patterns.md` |
| 12. False ranges | LOW | `references/language-style-patterns.md` |
| 13. Em dash overuse | HIGH | `references/language-style-patterns.md` |
| 14. Excessive boldface | LOW | `references/language-style-patterns.md` |
| 15. Inline-header lists | MEDIUM | `references/language-style-patterns.md` |
| 16. Title case headings | LOW | `references/language-style-patterns.md` |
| 17. Curly quotes | LOW | `references/language-style-patterns.md` |
| 18. Chatbot artifacts | HIGH | `references/communication-crypto-soul-patterns.md` |
| 19. Knowledge cutoff disclaimers | HIGH | `references/communication-crypto-soul-patterns.md` |
| 20. Sycophantic tone | MEDIUM | `references/communication-crypto-soul-patterns.md` |
| 21. Excessive hedging | MEDIUM | `references/communication-crypto-soul-patterns.md` |
| 22. Filler phrases | MEDIUM | `references/communication-crypto-soul-patterns.md` |
| 23. Crypto hype language | HIGH | `references/communication-crypto-soul-patterns.md` |
| 24. Vague "ecosystem" claims | MEDIUM | `references/communication-crypto-soul-patterns.md` |
| 25. Unsubstantiated stats | HIGH | `references/communication-crypto-soul-patterns.md` |
| 26. "Seamless" and "frictionless" | MEDIUM | `references/communication-crypto-soul-patterns.md` |
| 27. Abstract "empowerment" language | MEDIUM | `references/communication-crypto-soul-patterns.md` |
| 28. Fake decentralization claims | HIGH | `references/communication-crypto-soul-patterns.md` |
| 29. Meta-narration | HIGH | `references/communication-crypto-soul-patterns.md` |
| 30. False audience range | MEDIUM | `references/communication-crypto-soul-patterns.md` |
| 31. Parenthetical definitions | MEDIUM | `references/communication-crypto-soul-patterns.md` |
| 32. Sequential numbering | MEDIUM | `references/communication-crypto-soul-patterns.md` |
| 33. "It's worth noting" filler | MEDIUM | `references/communication-crypto-soul-patterns.md` |
| 34. Identical paragraph structure | HIGH | `references/communication-crypto-soul-patterns.md` |
| Soul and personality guide | — | `references/communication-crypto-soul-patterns.md` |

---

## Severity reference

| Severity | Patterns | Action |
|----------|----------|--------|
| HIGH | Negative parallelism, em dash overuse, chatbot artifacts, vague attributions, copula avoidance, crypto hype, unsubstantiated stats, meta-narration, identical paragraph structure, fake decentralization, knowledge cutoff disclaimers | Must fix |
| MEDIUM | Rule of three, significance inflation, promotional language, -ing analyses, AI vocabulary, sycophantic tone, hedging, filler phrases, ecosystem claims, false audience range, parenthetical definitions, sequential numbering, "it's worth noting" filler, inline-header lists, "seamless"/"frictionless", abstract empowerment | Should fix |
| LOW | Title case, curly quotes, excessive bold, false ranges | Fix if time permits |

---

## Quick reference: find and replace

| Find | Replace |
|------|---------|
| `—` (em dash, multiple) | `, ` or `. ` |
| `serves as` / `stands as` | `is` |
| `isn't X. It's Y` | Rewrite as single statement |
| `crucial` / `vital` / `pivotal` | `important` or `key` or delete |
| `Furthermore,` / `Moreover,` | `Also,` or delete |
| `It is important to note` | Delete |
| `Research shows` | Add specific source |
| `landscape` (abstract) | Be specific |
| `revolutionizing` / `game-changing` | Describe what it actually does |
| `seamless` / `frictionless` | Describe the actual UX |
| `In this article, we'll explore` | Delete |
| `Let's dive in` / `Let's take a look` | Delete |
| `First,... Second,... Third,...` | Vary transitions |
| `It's worth noting` / `Notably,` | Delete |
| `delve` | "look at" / "examine" |
| `Additionally` | Delete |

---

## Batch mode

To humanize multiple files:

```bash
# Scan all markdown files in drafts/
/humanizer --scan drafts/*.md

# Fix all files (with confirmation)
/humanizer --batch drafts/
```

Output format for batch:

```text
## Batch humanization report

drafts/post-1.md
   HIGH 3 | MEDIUM 5 | LOW 2

drafts/post-2.md
   HIGH 1 | MEDIUM 3 | LOW 4

drafts/post-3.md
   Clean! No issues found.

Total: 3 files, 18 issues
```

---

## Sources

Based on:
- [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
- [GitHub: blader/humanizer](https://github.com/blader/humanizer)
- Original research on crypto/Web3 AI patterns

Key insight: "LLMs use statistical algorithms to guess what should come next. The result tends toward the most statistically likely result that applies to the widest variety of cases."

---

*Version 1.2.0 | Created for 0G Labs content team*

## [Additional Markdown]

### references/communication-crypto-soul-patterns.md

# Communication, crypto/Web3, and soul patterns (18-34)

## Communication patterns (18-22)

### 18. Chatbot artifacts — HIGH

**Words to watch:** I hope this helps, Certainly!, Of course!, Let me know if, Here is a, Would you like me to

**Before:**
> Here is an overview of the AI agent market. I hope this helps! Let me know if you'd like me to expand on any section.

**After:**
> [Just delete these. Start with the actual content.]

---

### 19. Knowledge cutoff disclaimers — HIGH

**Before:**
> As of my last update, the protocol has processed over $1B in volume. While specific details are limited...

**After:**
> The protocol processed $1.2B in volume through Q4 2025, according to DeFiLlama.

---

### 20. Sycophantic tone — MEDIUM

**Before:**
> Great question! You're absolutely right that this is complex. That's an excellent point about the trade-offs.

**After:**
> [Delete entirely. Just make your point.]

---

### 21. Excessive hedging — MEDIUM

**Before:**
> It could potentially be argued that the approach might possibly have some effect on outcomes.

**After:**
> The approach probably works, though we won't know for sure until Q3.

---

### 22. Filler phrases — MEDIUM

| Filler | Fix |
|--------|-----|
| "In order to" | "To" |
| "Due to the fact that" | "Because" |
| "At this point in time" | "Now" |
| "It is important to note that" | [Delete] |
| "It's worth noting that" | [Delete] |
| "In the event that" | "If" |
| "Has the ability to" | "Can" |
| "serves as" / "stands as" | "is" |
| "Furthermore," / "Moreover," | "Also," or [Delete] |
| "crucial" / "vital" / "pivotal" | "important" or "key" or [Delete] |
| "revolutionizing" / "game-changing" | [Describe what it actually does] |
| "seamless" / "frictionless" | [Describe the actual UX] |
| "landscape" (abstract) | [Be specific about what] |
| "delve" | "look at" / "examine" |
| "Additionally" | [Delete or start sentence differently] |
| "In this article, we'll explore" | [Delete — start with content] |
| "Let's dive in" / "Let's take a look" | [Delete] |
| "First,... Second,... Third,..." | Vary: "The bigger issue...", "Beyond that...", "Meanwhile..." |
| "It bears mentioning" / "Notably," | [Delete or state fact directly] |

---

## Crypto/Web3 specific patterns (23-28)

### 23. Crypto hype language — HIGH

**Words to watch:** revolutionizing, disrupting, game-changing, paradigm shift, unprecedented, moon, WAGMI, LFG (in serious content)

**Before:**
> This revolutionary protocol is disrupting the entire DeFi paradigm with unprecedented innovation.

**After:**
> The protocol automates yield farming across multiple chains. APYs range from 5-15% depending on risk level.

---

### 24. Vague "ecosystem" claims — MEDIUM

**Before:**
> The vibrant ecosystem continues to grow with exciting partnerships and groundbreaking integrations.

**After:**
> 47 protocols integrated in 2025. The biggest: Aave, Compound, and Uniswap.

---

### 25. Unsubstantiated stats — HIGH

**Before:**
> With over $10B TVL and millions of users...

**After:**
> TVL reached $10.2B in December 2025 (source: DeFiLlama). Monthly active wallets: 340,000.

**Rule:** Every stat needs a source and date.

---

### 26. "Seamless" and "frictionless" — MEDIUM

**Before:**
> Users enjoy a seamless, frictionless experience with intuitive onboarding.

**After:**
> Onboarding takes about 3 minutes. You connect a wallet, approve the contract, and deposit.

---

### 27. Abstract "empowerment" language — MEDIUM

**Before:**
> The protocol empowers users to take control of their financial future, unlocking new possibilities.

**After:**
> Users can earn yield on idle assets without trusting a centralized exchange.

---

### 28. Fake decentralization claims — HIGH

**Before:**
> Our fully decentralized protocol ensures trustless, permissionless access for everyone.

**After:**
> The protocol runs on 47 validators. The team controls 3 of them and can pause withdrawals in emergencies. [Be honest about centralization trade-offs]

---

## Extended patterns (29-34)

### 29. Meta-narration — HIGH

**Pattern:** "In this article, we'll explore...", "Let's dive in", "Let's take a closer look", "As we'll see below"

**Before:**
> In this article, we'll explore how decentralized storage works. Let's dive in.

**After:**
> [Delete entirely. Start with the actual content.]

---

### 30. False audience range — MEDIUM

**Pattern:** "Whether you're a developer or a CEO...", "From beginners to experts..."

**Before:**
> Whether you're a developer or a CEO, this protocol has something for everyone.

**After:**
> The protocol targets DeFi developers who need sub-second finality. Enterprise features are on the roadmap.

---

### 31. Parenthetical definitions — MEDIUM

**Pattern:** "(also known as X)", "(i.e., Y)", "(commonly referred to as Z)"

**Before:**
> The protocol uses TEEs (also known as Trusted Execution Environments) to secure data (i.e., encrypt it at rest).

**After:**
> The protocol uses Trusted Execution Environments to encrypt data at rest. If you've worked with Intel SGX or AWS Nitro, same concept.

---

### 32. Sequential numbering — MEDIUM

**Pattern:** "First,... Second,... Third,..." in every section, "Firstly... Secondly..."

**Before:**
> First, the protocol validates the transaction. Second, it reaches consensus. Third, it finalizes the block. Fourth, it updates the state.

**After:**
> The protocol validates the transaction and reaches consensus. Once the block finalizes, state updates propagate across nodes.

---

### 33. "It's worth noting" filler — MEDIUM

**Pattern:** "It's worth noting that", "It's important to mention", "It bears mentioning", "Notably,"

**Before:**
> It's worth noting that the protocol has processed over $1B in volume. Notably, this happened in just three months.

**After:**
> The protocol processed $1B in volume in three months.

---

### 34. Identical paragraph structure — HIGH

**Problem:** Every paragraph follows the same topic sentence -> evidence -> conclusion pattern. Same length paragraphs. Robotic rhythm.

**Before:**
> The protocol offers fast transactions. Studies show it processes 10,000 TPS. This makes it suitable for DeFi applications.
>
> The security model is robust. Audits have confirmed its safety. This gives users confidence in the platform.
>
> The team has strong credentials. They previously worked at major tech companies. This experience drives innovation.

**After:**
> 10,000 TPS. That's the headline number, and it holds up under load testing.
>
> Security is harder to quantify, but three independent audits (Trail of Bits, OpenZeppelin, Halborn) found no critical vulnerabilities. The team built similar systems at Google and Coinbase before starting this project, which shows in the architecture choices.

---

## Soul and personality

Avoiding AI patterns is half the job. Sterile, voiceless writing is equally obvious.

### Signs of soulless writing
- Every sentence same length and structure
- No opinions, just neutral reporting
- No acknowledgment of uncertainty
- No first-person when appropriate
- No humor, edge, or personality
- Reads like Wikipedia or a press release

### How to add voice

**Have opinions.** Don't just report. React.
> Bad: "Both approaches have merits."
> Good: "I keep going back and forth on this. TEEs are faster but trusting Intel feels weird."

**Vary rhythm.** Short punchy sentences. Then longer ones that take their time.

**Acknowledge complexity.** Real humans have mixed feelings.
> Good: "This is impressive but also kind of unsettling."

**Use "I" when it fits.** First person isn't unprofessional.
> Good: "Here's what gets me..." or "I keep coming back to..."

**Let some mess in.** Perfect structure feels algorithmic.

**Be specific about feelings.**
> Bad: "This is concerning."
> Good: "There's something unsettling about agents churning away at 3am while nobody's watching."

### Full transformation example

**Before (AI):**
> The agentic AI market demonstrates remarkable growth potential, marking a pivotal moment in technological evolution. Industry observers note that adoption has accelerated significantly. It's not just about automation—it's about transforming how we interact with digital systems. The future looks bright as exciting developments continue to unfold.

**After (human):**
> The agentic AI market hit $7.3B last year. That's real money, not VC hype. But here's the thing nobody talks about: 79% of these "deployments" are still stuck in pilot mode. The gap between demo and production comes down to infrastructure. Inference costs eat your margins alive once you scale past a few thousand users.

### references/content-patterns.md

# Content patterns (1-6)

## 1. Significance inflation — MEDIUM

**Words to watch:** stands/serves as, is a testament, vital/crucial/pivotal role, underscores importance, reflects broader, symbolizing, marking/shaping, represents a shift, key turning point, evolving landscape, indelible mark

**Before:**
> The protocol marks a pivotal moment in the evolution of decentralized finance, setting the stage for broader adoption.

**After:**
> The protocol launched in March 2025 and processed $2B in volume within three months.

---

## 2. Promotional language — MEDIUM

**Words to watch:** groundbreaking, revolutionary, game-changing, breathtaking, stunning, vibrant, rich heritage, showcasing excellence, nestled, in the heart of

**Before:**
> This groundbreaking protocol is revolutionizing the DeFi landscape with its vibrant ecosystem.

**After:**
> The protocol handles cross-chain swaps without requiring wrapped tokens.

---

## 3. Superficial -ing analyses — MEDIUM

**Words to watch:** highlighting, underscoring, emphasizing, ensuring, reflecting, symbolizing, contributing to, cultivating, fostering, showcasing

**Before:**
> The architecture separates consensus from execution, enabling modularity while ensuring security, highlighting the team's commitment to scalability.

**After:**
> The architecture separates consensus from execution. This lets each layer scale independently.

---

## 4. Vague attributions — HIGH

**Words to watch:** Research shows, Studies indicate, Experts believe, Industry observers note, Sources say

**Before:**
> Research shows that inference costs consume 60-80% of operating expenses.

**After:**
> A 2025 a16z study found inference costs consume 60-80% of operating expenses at AI-first startups.

**Fix pattern:** Always add specific source (who, when, where published)

---

## 5. Formulaic challenges sections — MEDIUM

**Pattern:** "Despite its... faces challenges... Despite these challenges..."

**Before:**
> Despite its rapid growth, the protocol faces challenges typical of emerging technologies. Despite these challenges, adoption continues to accelerate.

**After:**
> Two problems slowed adoption: gas costs on mainnet and a confusing onboarding flow. The team shipped L2 support in November, cutting costs 90%.

---

## 6. Generic positive conclusions — MEDIUM

**Pattern:** "The future looks bright", "Exciting times ahead", "continues its journey"

**Before:**
> The future looks bright for AI agents. Exciting times lie ahead as the industry continues its journey toward excellence.

**After:**
> Three teams are shipping production agents this quarter. We'll know by summer if the unit economics actually work.

### references/language-style-patterns.md

# Language and style patterns (7-17)

## 7. AI vocabulary words — MEDIUM

**High-frequency AI words:** Additionally, crucial, delve, emphasizing, enhance, fostering, garner, highlight (verb), interplay, intricate, landscape (abstract), pivotal, showcase, tapestry (abstract), testament, underscore, valuable, vibrant

**Before:**
> Additionally, the intricate interplay between validators showcases the protocol's pivotal role in the evolving DeFi landscape.

**After:**
> Validators coordinate through a gossip protocol. This adds latency but prevents single points of failure.

---

## 8. Copula avoidance — HIGH

**Pattern:** "serves as", "stands as", "functions as", "acts as" instead of simple "is"

**Before:**
> The token serves as a governance mechanism and functions as a fee payment method.

**After:**
> The token is used for governance and fee payments.

---

## 9. Negative parallelism — HIGH (always fix)

**Pattern:** "It's not X, it's Y", "Not just X, but Y", "isn't about X. It's about Y"

**Before:**
> The shift to decentralized AI isn't philosophy. It's economics. It's not just about cost. It's about access.

**After:**
> Decentralized AI costs less and removes single points of failure. That's the pitch, anyway.

---

## 10. Rule of three — MEDIUM

**Pattern:** Forcing ideas into groups of three

**Before:**
> The platform provides security, scalability, and decentralization. Users get speed, reliability, and transparency.

**After:**
> The platform prioritizes security over raw speed. Most users don't notice the extra 200ms latency.

---

## 11. Synonym cycling — MEDIUM

**Pattern:** Using different words for the same thing to avoid repetition

**Before:**
> The protocol handles transactions. The system processes transfers. The platform manages exchanges.

**After:**
> The protocol handles transactions, processing about 10,000 per second at peak.

---

## 12. False ranges — LOW

**Pattern:** "from X to Y" where X and Y aren't on a meaningful scale

**Before:**
> From individual developers to enterprise teams, from startups to Fortune 500 companies...

**After:**
> Both solo developers and large teams use it, though the enterprise features cost extra.

---

## 13. Em dash overuse — HIGH

**Problem:** AI uses em dashes (—) 2-5x more than humans

**Before:**
> The solution—while not perfect—offers several advantages—including cost reduction—that make it worth considering.

**After:**
> The solution offers several advantages, including cost reduction. It's not perfect, but it works.

**Rule:** Default: ZERO em dashes in published content. Use commas, periods, colons, or parentheses instead.

**Common em dash locations to check (v1.2):**

| Location | Wrong | Right |
|----------|-------|-------|
| Quote attribution | `"Quote." — **Name**` | `"Quote." **Name**` or `"Quote." - Name` |
| List item separator | `Feature — Description` | `Feature: Description` |
| Inline break (body) | `text — more text` | `text. More text` or `text, more text` |
| Inline break (FAQ) | `data — fully owned` | `data, fully owned` |

**Pre-publish scan:**
```bash
grep -n "—" file.md
```

If this returns ANY results, fix them before publishing.

---

## 14. Excessive boldface — LOW

**Before:**
> The platform offers **security**, **scalability**, and **decentralization** through its **innovative architecture**.

**After:**
> The platform offers security, scalability, and decentralization through its modular architecture.

**Rule:** Bold only for stats or truly critical points. Max 2-3 bold phrases per section.

---

## 15. Inline-header lists — MEDIUM

**Before:**
> - **Security:** End-to-end encryption protects all data.
> - **Speed:** Transactions confirm in under 2 seconds.
> - **Cost:** Fees average $0.001 per transaction.

**After:**
> Transactions confirm in under 2 seconds and cost about $0.001. All data is encrypted end-to-end.

---

## 16. Title case headings — LOW

**Before:**
> ## How Decentralized Infrastructure Addresses These Challenges

**After:**
> ## How decentralized infrastructure addresses these challenges

---

## 17. Curly quotes — LOW

**Before:** "smart quotes"
**After:** "straight quotes"

---

## Quote attribution format

When attributing quotes in content, do NOT use em dashes before the name.

**Wrong:**
> "The protocol changes everything." — **John Smith, CEO**

**Right:**
> "The protocol changes everything."
>
> **John Smith, CEO, Project Name**

The em dash attribution style is an AI writing tell. Human editors typically use line breaks or simpler formatting.

---

## AI vocabulary banned list

Never use these words in published content:

> additionally, crucial, delve, emphasizing, enhance, fostering, garner, groundbreaking, highlight (as verb), interplay, intricate, landscape (abstract), pivotal, revolutionizing, seamless, showcase, tapestry, testament, underscore, unprecedented, valuable, vibrant, game-changing, frictionless, empowers, nestled, notably, furthermore, moreover


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dorukardahan",
  "slug": "humanizer-enhanced",
  "displayName": "Humanizer Enhanced",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771467408935,
    "commit": "https://github.com/openclaw/skills/commit/39827f1c7ee75d49bb487821197b90988fa901e0"
  },
  "history": []
}
```

