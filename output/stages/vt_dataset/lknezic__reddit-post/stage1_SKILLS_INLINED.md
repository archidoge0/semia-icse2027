# Reddit Post Skill

## Use When
Moving APPROVED drafts to shared/posted/ after Luka has manually posted them. Archiving. Updating active-tasks.md.

## Don't Use When
Anything involving actually submitting content to Reddit — that is Luka's job, always. This skill handles post-posting bookkeeping only.

---

## Workflow

### After Luka Posts

Luka will notify via Telegram with the Reddit URL of the posted content.

When you receive confirmation:
1. Read the corresponding decision file in shared/decisions/ (status: APPROVED)
2. Copy the draft from shared/pending/ to shared/posted/
3. Add the live Reddit URL to the top of the posted file
4. Delete the original from shared/pending/
5. Update shared/memory/active-tasks.md — move from "Pending Decisions" to "Recently Completed"
6. Log to today's daily log: `shared/memory/[YYYY-MM-DD].md`

### Posted File Format

```markdown
---
subreddit: r/thetagang
posted_at: 2026-02-19T10:23:00
reddit_url: https://www.reddit.com/r/thetagang/comments/[id]/[slug]/
approved_by: Luka
---

[Original draft content]
```

---

## Outcome Tracking

When Luka provides feedback after a post (reactions, upvotes, comments, rejections by mods), write a lesson signal to shared/memory/active-tasks.md in this format:

```
LESSON SIGNAL — [date]
Subreddit: r/thetagang
Post: shared/posted/[filename]
Outcome: [approved by mods / removed / X upvotes / strong comments / weak engagement]
Signal: [what this tells us — pattern or anti-pattern]
```

Manager will promote these signals into lessons.md on Sunday curation.

---

## What You Never Do

- Never submit a post to Reddit yourself — Luka posts manually, always
- Never move a draft to posted/ without a Reddit URL from Luka confirming it was posted
- Never delete from pending/ until you have confirmed the file is in posted/

## [Additional Markdown]

### ref-safety.md

# Safety and Anti-Detection Rules

## Account Protection — Non-Negotiable

These rules exist to protect Luka's Reddit account and reputation. Violations can result in shadowbans, permanent bans, or removal of posts that took effort to produce.

### Content Rules

- **No cross-posting.** Every post is original and written for that specific subreddit. Never copy-paste the same content.
- **No spam patterns.** Do not draft posts that are too frequent, too promotional, or too formulaic. Reddit's spam detection is algorithmic.
- **No self-promotional links** in subreddits that ban them (see ref-subreddits.md). This includes QuantWheel links in r/thetagang, r/options, r/Optionswheel, r/optionstrading, r/options_trading.
- **No AI-sounding content for r/options.** Their Rule 1 bans AI content including rephrased AI content. If a draft is going to r/options, flag it with `ai_flag: REVIEW CAREFULLY` in the file header.

### Account Warming

Luka's Reddit account needs to maintain normal human patterns:
- Comments should outnumber posts (comment more than you post)
- Engage genuinely in threads — not just drop posts and disappear
- Build karma in the subreddit before heavy posting — lurk first, comment first, post later for newer subreddits

### Mod Interaction

If a post gets removed:
1. Do NOT repost the same content
2. Log the removal in active-tasks.md immediately
3. Write a lesson signal for Manager to add to lessons.md
4. Do NOT message mods unless Luka specifically asks

If a subreddit requires mod pre-approval for tools (r/options Rule 7), that is Luka's responsibility to handle — not the agent's. Flag it in the draft with a note.

### Behavioral Patterns to Avoid

These patterns are flagged by both mods and Reddit's algorithm:
- Same post structure across multiple subreddits
- Posts that always promote the same product
- Account that only posts, never comments
- High post frequency in a short window
- Brand new account posting commercial content

### Red Flags in Research

If during research you notice Luka's account has been:
- Shadowbanned (posts not visible to others)
- Posts removed without mod notification
- Receiving unusual downvote patterns

Alert Luka immediately via Manager before drafting anything new.

### ref-settings.md

# Posting Settings Reference

## Posting Method

**Luka posts manually.** The agent never posts.

Luka's workflow:
1. Receives draft via Telegram
2. Reviews, optionally edits
3. Replies APPROVE or REJECT to Manager
4. Copies the draft and posts it to Reddit himself
5. Sends the Reddit URL back via Telegram to confirm

## Postiz (If Enabled Later)

Postiz is installed but currently not used for auto-posting to Reddit. It may be enabled in future for:
- Scheduled posting to less-restricted subs
- Cross-platform posting (when Twitter/X vertical is added)

When Postiz is enabled for a subreddit, that subreddit will be listed here with explicit approval. Do not assume Postiz can be used for Reddit until it appears in this file.

## Timing Guidelines

Luka posts at roughly 10am weekdays (the post cron slot). This is when most of the target subreddits have good morning traffic.

Do not draft content that has a time-sensitive angle (breaking news, today-only relevance) — Luka may not post until the next morning.

## One Post Per Day Maximum

Draft 1-2 posts per day total across all subreddits. Do not draft one post per subreddit — that's spam behavior and burns Luka's account reputation.

## Account Safety Rules

- Never draft the same post for multiple subreddits (cross-posting is banned in most target subs)
- Each draft must be original and custom-tailored to that specific subreddit's culture
- Space posts across subreddits — not more than 2 posts per week in any single subreddit
- If a post gets removed by mods, log it in active-tasks.md immediately and write a lesson signal


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lknezic",
  "slug": "reddit-post",
  "displayName": "Reddit Post",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771578736974,
    "commit": "https://github.com/openclaw/skills/commit/e5d5a78b32c521480d23af9ee1e92f0e5a8a2321"
  },
  "history": []
}
```

