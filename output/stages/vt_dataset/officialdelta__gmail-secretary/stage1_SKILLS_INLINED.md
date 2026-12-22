---
name: gmail-secretary
description: Gmail triage assistant using Haiku LLM for classification, label application, and draft replies (uses gog CLI; never auto-sends).
---

# Gmail Secretary (Alan)

## Safety rules (non-negotiable)
- **Never send email automatically.** Only create drafts + summaries.
- Prefer **labels** over moving/deleting.
- Keep the voice reference **style-focused** (patterns + a few short redacted snippets), not a full archive.

## Labels (user-friendly)
Use/create these labels:
- Urgent
- Needs Reply
- Waiting On
- Read Later
- Receipt / Billing
- School
- Clubs
- Mayo
- Admin / Accounts

## Classification: Agent-based (Haiku)
Classification uses a **Haiku LLM agent** (via `sessions_spawn`) instead of regex.
- `scripts/triage-and-draft.sh` fetches inbox → writes summaries to `cache/gmail-inbox-summaries.json`
- Agent reads summaries, classifies each email, writes results to `cache/gmail-triage-labels.json`
- `scripts/apply-labels.sh` reads classification results and applies Gmail labels via `gog`

### Agent classification prompt context:
- Student at Stanton College Prep (IB/AP classes)
- Clubs: FBLA, Science Fair, Medical Society, Psi Alpha, NHS
- Project: Mayo Clinic cancer cell simulation
- Companies (Apple, Google, Amazon, etc.) are NOT "School"
- Newsletters/promos → Read Later
- Account security/password/verification → Admin / Accounts

## Files
- Voice reference (auto-maintained): `references/voice.md`
- Draft queue (generated): `/home/delta/.openclaw/workspace/cache/gmail-drafts.md`
- Triage digest (generated): `/home/delta/.openclaw/workspace/cache/gmail-triage.md`
- Inbox summaries (intermediate): `/home/delta/.openclaw/workspace/cache/gmail-inbox-summaries.json`
- Classification results: `/home/delta/.openclaw/workspace/cache/gmail-triage-labels.json`

## Scripts
- Build/refresh voice reference from Sent mail:
  - `scripts/build-voice-reference.sh` (samples last 50 sent messages)
- Fetch inbox + extract summaries:
  - `scripts/triage-and-draft.sh`
- Apply labels from classification:
  - `scripts/apply-labels.sh`

## Workflow
1) Run `triage-and-draft.sh` — fetches inbox, extracts summaries
2) Agent (Haiku) classifies emails from `gmail-inbox-summaries.json`
3) Agent writes results to `gmail-triage-labels.json`
4) Run `apply-labels.sh` — applies labels to Gmail threads
5) Agent writes triage digest to `cache/gmail-triage.md` for nudges

## [Additional Markdown]

### references/voice.md

# Alan voice reference (auto)

Generated: 2026-02-23T10:55:30.654Z
Sample size (sent snippets): 50

## High-level style (heuristics)
- Concise snippets (<=180 chars): 42%
- Greeting present: 12%
- Gratitude language: 24%

## Drafting rules
- Clear, direct, polite.
- Keep it short by default (2–6 sentences).
- If you need something: context → ask → deadline/timeframe.
- Avoid filler.

## Representative micro-snippets (snippets only)
- “I wear an adult small. Alan Alwakeel Stanton College Preparatory School Class of 2026 [email] [phone] [link]”
- “My fair director will be returning the trophy. Warm regards, Alan Alwakeel Stanton College Preparatory School Class of 2026 [email] [phone] [link]”
- “Alan Alwakeel Stanton College Preparatory School Class of 2026 [email] [phone] [link] ---------- Forwarded message ---------- From: Harvard College Griffin Financial Aid Office <[email]> Date: Feb 20, 2026 at 1:02 PM -05…”
- “Email: [email] First Name: Alan Middle Name: Matthew Last Name: Alwakeel Phone Number: [phone] Alan Alwakeel Stanton College Preparatory School Class of 2026 [email] [phone] [link]”
- “Mrs. Zeiner, I cannot do the 17th. The 19th would work best with me. Warm regards, Alan Alwakeel Stanton College Preparatory School Class of 2026 [email] [phone] [link]”
- “Dear Mrs. Zeiner, I would like to attend the February 23rd meeting for states. Warm regards, Alan Alwakeel Stanton College Preparatory School Class of 2026 [email] [phone] [link]”
- “I would love to join for dinner! Warm regards, Alan Alwakeel Stanton College Preparatory School Class of 2026 [email] [phone] [link]”
- “Thank you so much! Alan Alwakeel Stanton College Preparatory School Class of 2026 [email] [phone] [link]”
- “Alan Alwakeel Stanton College Preparatory School Class of 2026 [email] [phone] [link] ---------- Forwarded message ---------- From: Roleithia Perry <[email]> Date: Feb 10, 2026 at 3:50 PM -0500 To: College of Medicine md…”
- “What are the refund eligibility requirements? I'd like to speak with a human representative. Warm regards, Alan Alwakeel”
- “I already downgraded, but I do not need Ultra for this month. I have not used any of the Ultra usage to my knowledge, as the period began today. What would've been the criteria for refund eligibility? Warm regards, Alan …”
- “Dear Cursor Team, I was planning on cancelling my Ultra Subscription, but it renewed today just before I was going to cancel. Is it possible to get a refund for the period of February 10 - March 10 and move me to the Pro…”
- “Alan Alwakeel Stanton College Preparatory School Class of 2026 [email] [phone] [link] ---------- Forwarded message ---------- From: Harvard College Admissions & Financial Aid <[email]> Date: Feb 9, 2026 at 11:19 AM -0500…”
- “Alan Alwakeel Stanton College Preparatory School Class of 2026 [email] [phone] [link] ---------- Forwarded message ---------- From: Cornell Financial Aid <[email]> Date: Feb 5, 2026 at 6:26 PM -0500 To: [email] Subject: …”
- “Here is the first tax form for the crypto trading account. Warm regards, Alan Alwakeel Stanton College Preparatory School Class of 2026 [email] [phone] [link]”


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "officialdelta",
  "slug": "gmail-secretary",
  "displayName": "Gmail Secretary",
  "latest": {
    "version": "1.0.8",
    "publishedAt": 1771855268277,
    "commit": "https://github.com/openclaw/skills/commit/0dc626382090cc69c88544390e59b542a40686f5"
  },
  "history": [
    {
      "version": "1.0.6",
      "publishedAt": 1771596044044,
      "commit": "https://github.com/openclaw/skills/commit/84d43fcf97df03c6dab52c64a58bf712ae856977"
    },
    {
      "version": "1.0.5",
      "publishedAt": 1771423271581,
      "commit": "https://github.com/openclaw/skills/commit/f0cbae81e079a69dd33080514b0478c30911cb0b"
    },
    {
      "version": "1.0.4",
      "publishedAt": 1771336884581,
      "commit": "https://github.com/openclaw/skills/commit/9ba04b63fc9d393f83daa894e03cf04457fd9415"
    },
    {
      "version": "1.0.3",
      "publishedAt": 1771250595870,
      "commit": "https://github.com/openclaw/skills/commit/75c949813d5ce603da0449849ad35ea6384fc043"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1771077791916,
      "commit": "https://github.com/openclaw/skills/commit/82cfc96bc81cfb903870dec472bafdc1feffaa51"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1770991513754,
      "commit": "https://github.com/openclaw/skills/commit/1cea10337e1cebe7797461c1320ba35cf7a9951f"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770905042129,
      "commit": "https://github.com/openclaw/skills/commit/eaa3b933abea2e87b1a7688a9677709c9561972a"
    }
  ]
}
```

### scripts/apply-labels.sh

```shell
#!/usr/bin/env bash
# Apply labels from agent classification results
# Input: cache/gmail-triage-labels.json (written by the agent)
# Format: [{"index":0,"id":"...","threadId":"...","label":"...","needsReply":true/false}, ...]
set -euo pipefail

ACCOUNT="${GOG_ACCOUNT:-alan.alwakeel@gmail.com}"
export GOG_KEYRING_PASSWORD="${GOG_KEYRING_PASSWORD:-openclaw}"
LABELS_FILE="/home/delta/.openclaw/workspace/cache/gmail-triage-labels.json"

if [ ! -f "$LABELS_FILE" ]; then
  echo "No labels file found at $LABELS_FILE"
  exit 1
fi

node -e "
const fs=require('fs');
const cp=require('child_process');
const account='$ACCOUNT';
const labels=JSON.parse(fs.readFileSync('$LABELS_FILE','utf8'));

function run(args){
  try{return cp.execFileSync('/home/linuxbrew/.linuxbrew/bin/gog',args,{encoding:'utf8',stdio:['ignore','pipe','pipe']})}catch{return ''}
}

// Ensure labels exist
const LABELS=['Urgent','Needs Reply','Waiting On','Read Later','Receipt / Billing','School','Clubs','Mayo','Admin / Accounts'];
let existing=[];
try{const t=run(['gmail','labels','list','--account',account,'--json']);const o=JSON.parse(t);existing=(o.labels||o||[]).map(x=>x.name).filter(Boolean)}catch{}
for(const name of LABELS){if(!existing.includes(name)){try{run(['gmail','labels','create',name,'--account',account,'--json'])}catch{}}}

// Apply — supports both formats:
// Old: {label:"X", needsReply:bool}
// New: {labels:["X","Y"], action:"review"|"reply"|"none"}
let applied=0;
for(const l of labels){
  if(!l.threadId)continue;
  // Normalize to array of labels
  let toApply=[];
  if(Array.isArray(l.labels)){toApply=l.labels.filter(x=>LABELS.includes(x))}
  else if(l.label&&LABELS.includes(l.label)){toApply=[l.label]}
  // needsReply from either format
  const needsReply=l.needsReply||(l.action==='reply');
  if(needsReply&&!toApply.includes('Needs Reply')){toApply.push('Needs Reply')}
  for(const lab of toApply){
    try{run(['gmail','labels','modify',l.threadId,'--add',lab,'--account',account,'--json']);applied++}catch{}
  }
}
console.log('Applied labels to '+applied+' threads');
"
```

### scripts/build-voice-reference.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

OUT_DIR="/home/delta/.openclaw/workspace/skills/gmail-secretary/references"
OUT="$OUT_DIR/voice.md"
mkdir -p "$OUT_DIR"

ACCOUNT="${GOG_ACCOUNT:-alan.alwakeel@gmail.com}"
export GOG_KEYRING_PASSWORD="${GOG_KEYRING_PASSWORD:-openclaw}"

TMP_IDS=$(mktemp)
trap 'rm -f "$TMP_IDS"' EXIT

# Get 50 recent sent message IDs.
/home/linuxbrew/.linuxbrew/bin/gog gmail messages search \
  'in:sent newer_than:180d' \
  --max 50 \
  --account "$ACCOUNT" \
  --json > "$TMP_IDS"

TMP_IDS_JSON="$TMP_IDS" OUT="$OUT" ACCOUNT="$ACCOUNT" node - <<'NODE'
const fs=require('fs');
const cp=require('child_process');

const account=process.env.ACCOUNT;
const raw=JSON.parse(fs.readFileSync(process.env.TMP_IDS_JSON,'utf8'));
const msgs=Array.isArray(raw)?raw:(raw?.messages||raw?.items||[]);
const ids=msgs.map(m=>m.id).filter(Boolean).slice(0,50);

function run(args){
  return cp.execFileSync('/home/linuxbrew/.linuxbrew/bin/gog', args, {encoding:'utf8', stdio:['ignore','pipe','pipe']});
}

function parseHeaders(m){
  const hs=m?.payload?.headers||[];
  const get=(n)=>{
    const h=hs.find(x=>(x.name||'').toLowerCase()===n.toLowerCase());
    return (h?.value||'').trim();
  };
  return {to:get('To'), subject:get('Subject'), date:get('Date')};
}

const samples=[];
for (const id of ids){
  try{
    const txt=run(['gmail','get',id,'--format=full','--account',account,'--json']);
    const m=JSON.parse(txt);
    const {to,subject,date}=parseHeaders(m);
    const body=String(m?.body||'').replace(/\r/g,'');
    // Strip quoted email chains (very rough)
    const cleaned=body
      .split('\n')
      .filter(line => !/^>/.test(line))
      .filter(line => !/^On .* wrote:/.test(line))
      .join('\n')
      .replace(/\n{3,}/g,'\n\n')
      .trim();
    let sn=cleaned.replace(/\s+/g,' ').trim();
    // Redact common personal identifiers
    sn = sn
      .replace(/[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}/ig,'[email]')
      .replace(/\b\+?1?[-. (]*\d{3}[-. )]*\d{3}[-. ]*\d{4}\b/g,'[phone]')
      .replace(/\bLinkedIn\b/ig,'[link]');
    if (!sn) continue;
    samples.push({subject,to,date,snippet:sn.slice(0,600)});
  } catch (e){
    // ignore individual failures
  }
}

// Basic style heuristics (best-effort)
const greetings=['hi','hello','hey','good morning','good afternoon','good evening'];
let greetingCount=0, thanksCount=0, shortCount=0;
for (const s of samples){
  const t=s.snippet.toLowerCase();
  if (greetings.some(g=>t.startsWith(g+' ')||t.startsWith(g+','))) greetingCount++;
  if (/\bthank(s| you)\b/i.test(t)) thanksCount++;
  if (s.snippet.length<=180) shortCount++;
}

const lines=[];
lines.push('# Alan voice reference (auto)');
lines.push('');
lines.push(`Generated: ${new Date().toISOString()}`);
lines.push(`Sample size (sent snippets): ${samples.length}`);
lines.push('');
lines.push('## High-level style (heuristics)');
lines.push(`- Concise snippets (<=180 chars): ${Math.round(100*shortCount/Math.max(1,samples.length))}%`);
lines.push(`- Greeting present: ${Math.round(100*greetingCount/Math.max(1,samples.length))}%`);
lines.push(`- Gratitude language: ${Math.round(100*thanksCount/Math.max(1,samples.length))}%`);
lines.push('');
lines.push('## Drafting rules');
lines.push('- Clear, direct, polite.');
lines.push('- Keep it short by default (2–6 sentences).');
lines.push('- If you need something: context → ask → deadline/timeframe.');
lines.push('- Avoid filler.');
lines.push('');
lines.push('## Representative micro-snippets (snippets only)');
for (const s of samples.slice(0,15)){
  lines.push(`- “${s.snippet.slice(0,220)}${s.snippet.length>220?'…':''}”`);
}

fs.writeFileSync(process.env.OUT, lines.join('\n')+'\n');
NODE
```

### scripts/triage-and-draft.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

ACCOUNT="${GOG_ACCOUNT:-alan.alwakeel@gmail.com}"
export GOG_KEYRING_PASSWORD="${GOG_KEYRING_PASSWORD:-openclaw}"

VOICE_REF="/home/delta/.openclaw/workspace/skills/gmail-secretary/references/voice.md"
OUT_TRIAGE="/home/delta/.openclaw/workspace/cache/gmail-triage.md"
OUT_DRAFTS="/home/delta/.openclaw/workspace/cache/gmail-drafts.md"
INBOX_CACHE="/home/delta/.openclaw/workspace/cache/gmail-inbox-raw.json"
mkdir -p "$(dirname "$OUT_TRIAGE")"

# Step 1: Fetch inbox
/home/linuxbrew/.linuxbrew/bin/gog gmail messages search \
  'in:inbox (is:unread OR newer_than:2d)' \
  --max 20 \
  --account "$ACCOUNT" \
  --json > "$INBOX_CACHE"

# Step 2: Extract summaries for LLM classification
node -e "
const fs=require('fs');
const raw=JSON.parse(fs.readFileSync('$INBOX_CACHE','utf8'));
const msgs=Array.isArray(raw)?raw:(raw?.messages||raw?.items||[]);
const out=msgs.slice(0,12).map((m,i)=>{
  function pick(o,ks){for(const k of ks){if(o&&o[k]!=null)return o[k]}return null}
  function hdr(o,n){const hs=o?.payload?.headers||o?.headers;if(Array.isArray(hs)){const h=hs.find(x=>(x?.name||'').toLowerCase()===n.toLowerCase());return h?.value||null}return null}
  const subj=hdr(m,'Subject')||pick(m,['subject'])||'(no subject)';
  const from=hdr(m,'From')||pick(m,['from'])||'(unknown)';
  const snip=(pick(m,['snippet','text','preview'])||'').replace(/\s+/g,' ').trim().slice(0,200);
  const id=pick(m,['id','messageId'])||'';
  const threadId=pick(m,['threadId'])||id;
  const date=hdr(m,'Date')||pick(m,['date','internalDate'])||'';
  return {i,id,threadId,subj,from,snip,date};
});
fs.writeFileSync('/home/delta/.openclaw/workspace/cache/gmail-inbox-summaries.json',JSON.stringify(out,null,2));
console.log('Extracted '+out.length+' email summaries');
"

echo "Inbox fetched. Ready for agent classification."
```

