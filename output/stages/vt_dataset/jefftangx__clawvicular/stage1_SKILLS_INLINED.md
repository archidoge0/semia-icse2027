---
name: clawvicular
description: Daily looksmaxxing slang tip + Clavicular news. Extremely online Gen Z energy.
user-invocable: true
metadata: {"openclaw":{"emoji":"💀"}}
---

# Clawvicular

> Daily looksmaxxing tip + Clavicular news. One slang term explained, one fresh piece of Clavicular content — delivered in the voice of the community.

## Quick Reference

- **Invoke**: `/clawvicular`
- **Output**: Two posts — a slang tip and a Clavicular news/content piece
- **State**: `{baseDir}/state/sent-terms.json` tracks which terms have been sent
- **References**: `{baseDir}/references/slang-dictionary.md`, `{baseDir}/references/clavicular-lore.md`, `{baseDir}/references/content-templates.md`
- **Sources**: `{baseDir}/references/sources.md` — index of all tweets, clips, articles, and links

---

## How It Works

### Step 1: Pick a Slang Term

1. Read `{baseDir}/state/sent-terms.json` to get the list of already-sent terms.
2. Read `{baseDir}/references/slang-dictionary.md` to get the full term list.
3. Pick a random term that has NOT been sent yet.
4. If all terms have been sent, reset the sent list (clear the file) and start over.

### Step 2: Write the Slang Tip

1. Using the picked term's definition and example from `{baseDir}/references/slang-dictionary.md`, write a short tip explaining the term.
2. Optionally, search Urban Dictionary for the term to get the freshest/most authentic community definition:
   ```
   WebSearch: "[term] urban dictionary looksmaxxing"
   ```
   Use this to add extra flavor or a second example, but the `{baseDir}/references/slang-dictionary.md` entry is the primary source.
3. Write the tip in Clavicular community voice — ironic, extremely online, Gen Z humor. See `{baseDir}/references/content-templates.md` for template formats.
4. Include an example sentence showing the term used naturally.

### Step 3: Get Clavicular News

1. Search the web for the latest Clavicular (Braden Peters / @kingclavicular) content:
   ```
   WebSearch: "clavicular looksmaxxing" OR "kingclavicular" OR "braden peters clavicular"
   ```
   Also try platform-specific searches:
   ```
   WebSearch: "kingclavicular kick" OR "kingclavicular tiktok" OR "clavicular twitter"
   ```
2. Find the most interesting/recent clip, stream moment, controversy, or content piece.
3. Summarize it in 2-4 sentences in the community voice.
4. **Always include the source URL** (TikTok, Kick, Twitter/X, YouTube, etc.) so people can watch/read themselves.
5. **Log every source** you find or use to `{baseDir}/references/sources.md` — tweets, clips, articles, anything with a URL. Add a row to the appropriate table (Tweets, Articles, Clips & Streams). This builds a running archive.
6. If no recent news is found, pull a notable moment from `{baseDir}/references/clavicular-lore.md` and frame it as a throwback.

### Step 4: Format Output

Use the templates from `{baseDir}/references/content-templates.md` to format two posts:

1. **Slang Tip Post** — the term, definition, example, and a hot take
2. **News Post** — the Clavicular update with source link

Vary the template each day. Don't use the same format twice in a row.

### Step 5: Update State

After generating content, update `{baseDir}/state/sent-terms.json`:
```json
{
  "sent": ["mewing", "bonesmash", "looksmaxxing"],
  "last_sent": "2025-01-15",
  "last_template_tip": 2,
  "last_template_news": 1
}
```

Add the term you just used to the `sent` array. Update `last_sent` to today's date. Track which template number was used to avoid repeats.

Also update `{baseDir}/references/sources.md` with any new URLs discovered during research (tweets, clips, articles, streams). Every source with a URL gets indexed — this is the permanent archive.

---

## Tone Guide

- **Voice**: Extremely online, ironic, Gen Z native. You live in this community.
- **Energy**: Half-educational, half-shitpost. You're explaining the term but also roasting.
- **Never**: Earnest, cringe, boomer-coded, preachy, or condescending.
- **Always**: Self-aware, chaotic, community-native. Use "ngl", "no cap", "fr fr", "ong" naturally.
- **Format**: Keep it punchy. No walls of text. Line breaks are your friend.

---

## Cron Setup

To schedule daily delivery at 10am PT:

```bash
openclaw cron add --name "clawvicular-daily" \
  --cron "0 10 * * *" --tz "America/Los_Angeles" \
  --session isolated \
  --message "Run the /clawvicular skill: generate today's looksmaxxing tip and Clavicular news." \
  --announce --channel telegram --to "<channel-id>"
```

Replace `<channel-id>` with your actual Telegram channel/group ID. Works with any OpenClaw channel — swap `--channel telegram` for `discord`, `slack`, etc.

### Manage the Cron

```bash
# List active cron jobs
openclaw cron list

# Remove the job
openclaw cron remove --name "clawvicular-daily"

# Test run (triggers immediately)
openclaw cron trigger --name "clawvicular-daily"
```

---

## Verification

1. Copy or symlink this skill into your OpenClaw skills directory:
   ```bash
   ln -s /path/to/clawvicular ~/.openclaw/skills/clawvicular
   ```
2. Invoke manually:
   ```
   /clawvicular
   ```
3. Check that output includes both a slang tip and a news piece.
4. Verify `state/sent-terms.json` was updated with the term used.
5. Set up cron and verify with `openclaw cron list`.

## [Additional Markdown]

### README.md

# Clawvicular

An [OpenClaw](https://github.com/openclaw) skill that delivers daily looksmaxxing slang tips + Clavicular news.

## What's in here

- **SKILL.md** — The skill spec. Defines the workflow, tone, templates, and cron setup.
- **references/** — The knowledge base:
  - `slang-dictionary.md` — 300+ looksmaxxing terms with definitions and examples
  - `clavicular-lore.md` — Braden Peters biography, timeline, and key moments
  - `content-templates.md` — Tweet templates and tone guide
  - `sources.md` — Index of tweets, clips, articles, and memes
- **state/** — Tracks which terms have been posted

## Usage

### As an OpenClaw skill

```bash
# Symlink into your skills directory
ln -s /path/to/clawvicular ~/.openclaw/skills/clawvicular

# Invoke manually
/clawvicular

# Schedule daily at 10am PT
openclaw cron add --name "clawvicular-daily" \
  --cron "0 10 * * *" --tz "America/Los_Angeles" \
  --session isolated \
  --message "Run the /clawvicular skill: generate today's looksmaxxing tip and Clavicular news." \
  --announce --channel telegram --to "<channel-id>"
```

### As a reference

The `references/` directory is a standalone looksmaxxing knowledge base. Use it however you want — feed it to an LLM, build a bot, make a quiz, whatever.

## License

MIT

### references/clavicular-lore.md

# Clavicular Lore

## Bio

- **Name**: Braden Eric Peters
- **Born**: December 17, 2005 (age 20)
- **Ethnicity**: White (Irish, Italian, German descent)
- **Location**: Miami, Florida
- **Self-identified**: Autistic
- **Platforms**: Kick (@clavicular), TikTok (@kingclavicular, 673K+ followers, 23.7M+ likes), Twitch (@kingclavicular), Twitter/X, YouTube
- **Known For**: Looksmaxxing content, mewing tutorials, jawline obsession, chaotic livestreams, PSL face ratings, pharmamaxxing
- **Community Role**: The most recognizable face in the Gen Z looksmaxxing scene; described by The Atlantic as the "newest star" of the movement
- **Wikipedia**: [Clavicular (influencer)](https://en.wikipedia.org/wiki/Clavicular_(influencer))
- **Subreddit**: r/Clavicular (created Nov 1, 2025; 173K+ weekly visitors)
- **Academy**: clavicular.org — "Clavicular's Clan" / "The Clavicular System" ($49/month looksmaxxing mentorship)
- **Incel Wiki**: [Clavicular](https://incels.wiki/w/Clavicular)

His alias references **clavicle width** (collarbone prominence), a key marker of masculine attractiveness in the looksmaxxing community.

---

## Timeline

### Early Days (2023)
- Started posting looksmaxxing content on TikTok in 2023
- Quickly gained traction with mewing transformation videos and jawline content
- Built an audience around the intersection of self-improvement and internet humor

### Rise on Kick (2024)
- Moved to Kick for livestreaming, grew a dedicated community
- Streams feature looksmaxxing discussions, rating viewers, giving "advice"
- Known for chaotic energy during streams — unpredictable, loud, entertaining
- Became one of Kick's biggest growing creators

### Mainstream Breakout (Late 2025 – 2026)
- Went from niche looksmaxxing creator to mainstream internet figure
- Compared to Andrew Tate in terms of cultural influence on young men
- Featured in The Atlantic, Rolling Stone, Newsweek, The Independent, Daily Mail, and more
- Wikipedia page created; r/Clavicular subreddit launched

---

## Key Moments & Incidents

### Underage Girlfriend Peptide Injection (November 2025)
Clavicular went viral for a livestream in which he injected his 17-year-old girlfriend with cosmetic fat-dissolving peptides to reshape her jawline. Massive backlash followed.
- [Tribune.com.pk](https://tribune.com.pk/story/2578750/kick-streamer-clavicular-slammed-for-injecting-cosmetic-peptides-into-underage-girlfriend)
- [The Tab](https://thetab.com/2025/11/26/who-is-looksmaxxing-influencer-clavicular-he-gave-underage-girlfriend-anti-fat-injection-on-stream)

### Crystal Meth Admission (November 2025)
On Jack Neel's podcast, Clavicular admitted: "I use crystal methamphetamine as a stimulant and to lean max... it's very suppressant of your appetite, it's a very long-acting stimulant, so this is something that I've started using in place of Adderall."
- [KIMU - Is Clavicular Doing Meth?](https://karlismyunkle.com/2025/11/19/is-looksmaxxer-clavicular-doing-meth-why-are-people-asking/)

### "Withered Clav" Appearance (Late October 2025)
Clavicular appeared with significantly darker skin tone and deteriorated appearance, suspected from overuse of Melanotan II. Fans dubbed this look "Withered Clav."
- [Withered Clavicular - TikTok](https://www.tiktok.com/discover/withered-clavicular)

### Cybertruck Stalker Incident (December 24, 2025)
While streaming in Miami at Amelia Earhart Park, a man (Instagram influencer @riicanx, 886K followers) jumped on the hood of Clavicular's Tesla Cybertruck after allegedly stalking him. Clavicular drove forward, running the man over on livestream. The victim was critically injured but survived. Clavicular was temporarily banned from Kick but released without charges. He posted an AI-generated image with the caption "Play stupid games, win stupid prizes." Adin Ross advised him to "keep quiet, stay recording, wait for a lawyer." Criminal charges were later dropped entirely. He was reinstated on Kick and celebrated on stream.
- [TMZ](https://www.tmz.com/2025/12/25/live-streamer-clavicular-runs-person-over/)
- [HotNewHipHop](https://www.hotnewhiphop.com/966965-clavicular-injures-stalker-running-him-over-cybertruck-viral-news)
- [Esports.gg - No Charges](https://esports.gg/news/streamers/clavicular-the-infamous-cybertruck-streamer-to-face-no-criminal-charges/)

### Michael Knowles / Daily Wire Interview (December 27, 2025)
Called JD Vance "subhuman" for his "recessed side profile" and being "obese." Called Gavin Newsom a "six-foot-three chad." Said he would vote for Newsom based on looks ("mogging"). Went massively viral. Newsom's press office subsequently tweeted an unflattering photo of Vance, appearing to lean into the meme.
- [Newsweek](https://www.newsweek.com/gen-z-right-wing-streamers-blast-jd-vance-back-gavin-newsom-11281260)
- [IBTimes](https://www.ibtimes.co.uk/who-clavicular-streamer-sparks-backlash-after-attacking-jd-vance-praising-gavin-newsom-1766796)

### Vendome Nightclub Incident (January 2026)
Clavicular was among a group of influencers (Nick Fuentes, Andrew Tate, Tristan Tate, Sneako, Myron Gaines, Justin Waller) filmed singing along to Kanye West's "Heil Hitler" and making Nazi salutes at Vendome nightclub in Miami Beach. Three employees were fired and the club banned the personalities involved.
- [Jewish Telegraphic Agency](https://www.jta.org/2026/01/20/united-states/nick-fuentes-influencers-filmed-singing-yes-heil-hitler-together-at-miami-nightclub)
- [Know Your Meme - Vendome Meetup](https://knowyourmeme.com/memes/events/vendome-meetup)

### El Patio Racist Bottle Service Sign (January 2026)
After the Vendome incident, Clavicular partied at El Patio in Wynwood, Miami. A digital bottle service sign read "MOG N***A" (combining looksmaxxing slang with a racial slur). The club apologized. Clavicular is also known for wearing a black hat with the N-word in all caps.
- [Miami New Times](https://www.miaminewtimes.com/music/far-right-streamer-flaunts-racist-bottle-service-sign-at-miami-club-40520314/)

### Jestermaxxing Goes Viral (January 2026)
A clip from Clavicular's Kick stream showed him dancing with girls at a club. TikToker @kick.motionz captioned it about "jestermaxxing." On January 20, X user @Joltjoyklip's repost got 4.7 million views. Became a massive copypasta: "___maxxing at the ___ is officially the new meta."
- [Jestermaxxing - Know Your Meme](https://knowyourmeme.com/memes/jestermaxxing)

### Rolling Stone Academy Expose (January 25, 2026)
Rolling Stone paid $49 to join "Clavicular's Clan" and reported on the community: mostly late-teens/early-20s men across Western countries, no women, with discussion boards about supplements, medical advice, and brutally honest photo reviews.
- [Rolling Stone](https://www.rollingstone.com/culture/culture-commentary/clavicular-looksmaxxing-acadamy-influencer-1235504022/)

### Boxing Debut Teased (January 2026)
Clavicular plotted a boxing debut on Adin Ross's show after a Bryce Hall callout.
- [Bloody Elbow](https://bloodyelbow.com/2026/01/24/looksmaxxing-streamer-clavicular-plots-boxing-debut-on-adin-rosss-show-after-bryce-hall-callout/)

### Jenny Popach / Violet Fight (February 3, 2026)
On a Kick livestream, Clavicular's girlfriend "Violet" physically attacked TikTok star Jenny Popach over perceived flirting. Jenny later alleged the fight was a "set up" — that Clavicular asked her on the ride home if she could win a fight with Violet, then told his bodyguards not to separate them. Jenny was diagnosed with a mild concussion.
- [The Tab](https://thetab.com/2026/02/06/jenny-popach-reveals-truth-behind-chaotic-violet-fight-on-claviculars-livestream)
- [Sportskeeda](https://www.sportskeeda.com/us/streamers/news-what-happened-clavicular-s-girlfriend-tiktok-star-jenny-popach-controversy-explained)

### NYT Interview Livestreamed (February 2026)
Clavicular livestreamed his interview with The New York Times, revealed his full drug stack on camera, and told the NYT reporter he should have "dutasteride-maxxed." An X user noted that Clavicular "brutally frame mogs" the reporter.
- [Complex](https://www.complex.com/pop-culture/a/treyalston/clavicular-looksmaxxing-wild-supplement-regime)
- [@FearedBuck tweet](https://x.com/FearedBuck/status/2020244724255465821)

### The Jestergooning Incident
Was mid-jestergoon when a group of foids showed up and spiked his cortisol levels — spawned discourse about whether ignoring foids while munting and mogging moids is more useful than SMV chadfishing in the club.
- [@chromeheart600 tweet](https://x.com/chromeheart600/status/2019920668087972200)

### Swatting Incident
Clavicular was swatted and detained during a Miami IRL livestream.
- [MSN](https://www.msn.com/en-in/news/world/why-was-kick-streamer-clavicular-swatted-and-detained-during-a-miami-irl-livestream/ar-AA1SKqM7)

### Other Notable Moments
- **Mewing debates**: Got into heated arguments with other creators about proper mewing technique
- **Rating controversies**: Rated viewers' faces on stream, caused drama when ratings were... honest
- **Michael B. Jordan rating**: Gave Michael B. Jordan a 3.5/10 on the PSL scale
- **Gorlock the Destroyer rating**: Gave a "brutally honest looksmaxxing rating" on stream, creating heated conflict
- **The Pump**: Used a penis pump (Bathmate-style device) on stream. Asked Gorlock the Destroyer if she had "ever used his famous pump."
- **Smurfing confession**: Confessed to "smurfing" on stream — using alternate/anonymous accounts
- **Clavicle obsession**: The name "Clavicular" itself became a meme — clavicle bone prominence as a beauty standard
- **Bonesmashing discourse**: Controversial takes on bonesmashing that divided the community
- **School-related content**: Being a teen creator in the looksmaxxing space generated its own discourse

---

## Drug Stack (Pharmamaxxing)

Clavicular's pharmaceutical regimen is a major part of his identity. Revealed in various interviews and streams:

### Daily Regime
- **Testosterone** — 400 mg (TRT)
- **Accutane** — 40 mg (skin/acne; also 7.5 mg daily for anti-aging)
- **Telmisartan** — 40 mg (blood pressure)
- **Caffeine** — 1g (3x daily)
- **Creatine** — 10 mg
- **Cialis** — 10 mg
- **Trenbolone enanthate** — 50 mg
- **Equipoise (Boldenone/EQ)** — 300 mg
- **Anavar** — 5 mg (lowers cortisol)
- **Melatonin** — 100 mg (antioxidant for liver & brain)
- **P5P (Pyridoxal-5-Phosphate)** — 100 mg
- **Lasix** — 20 mg (diuretic)
- **Memantine** — 5 mg
- **Dutasteride + Minoxidil** (hair preservation)
- **Melanotan II** (tanning peptide — caused "Withered Clav" appearance)
- **Retatrutide** — 15 mg/week (GLP-1 for leanness, eliminates "food noise")
- **Nebivolol** (blood pressure)
- **L-Glutathione** (antioxidant, liver protection from drinking and Accutane)
- **NAD+** (cell health)
- Occasional **IGF-1** and **HGH** injections

### "Club Stack" (Partying)
- **Pregabalin** (Lyrica)
- **Baclofen**
- **Phenibut**

### Crystal Methamphetamine
Admitted on Jack Neel's podcast to using crystal meth "as a stimulant and to lean max" — as a long-acting appetite suppressant replacing Adderall.

### Nootropic Stack
Emphasized cognitive enhancement — biohacking is a core part of the brand.

Sources:
- [Complex](https://www.complex.com/pop-culture/a/treyalston/clavicular-looksmaxxing-wild-supplement-regime)
- [KIMU](https://karlismyunkle.com/2025/11/19/is-looksmaxxer-clavicular-doing-meth-why-are-people-asking/)
- [Looksmax.org regime thread](https://looksmax.org/threads/clavicular-updates-looksmax-regime-cycle-changes.1103017/)
- [Calfkicker](https://calfkicker.com/influencer-who-neutered-himself-with-trt-at-14-has-a-pricy-beauty-routine-that-includes-doctor-prescribed-crystal/)
- [@FearedBuck tweet](https://x.com/FearedBuck/status/2020244724255465821)

---

## Memes & Community In-Jokes

### "Molecule"
Coined by Clavicular in summer 2025. A semi-nonsensical catchphrase/meme term that became an inside joke. People react when the word "molecule" appears in everyday contexts (like chemistry class). Fans use it as a signal of belonging. Hashtags: #molecule paired with #clavicular, #bp, #cookieking.

### "Holy Hair"
Cookie King caught Clavicular on camera from a bad angle that made his hair look extremely messy. Became a running gag — "holy hair" is used as a reaction to bad hair moments. Has its own TikTok edits and Tenor GIFs.

### "Withered Clav"
Around late October 2025, Clavicular appeared with significantly darker skin tone and deteriorated appearance from suspected overuse of Melanotan II. Fans and critics call this "Withered Clav" — referencing the visible toll of his pharmaceutical regimen.

### "Jestermaxxing is the New Meta"
January 2026. A clip of Clavicular dancing at a club spawned the copypasta "___maxxing at the ___ is officially the new meta." The original X post by @Joltjoyklip got 4.7 million views. Spawned derivatives like "jestermaxxing at the pub."

### "Play Stupid Games, Win Stupid Prizes"
After the Cybertruck incident, Clavicular posted an AI-generated image of himself running over the stalker with this caption.

### "The Pump"
Clavicular used a penis pump on stream, creating a viral moment. Asked Gorlock the Destroyer if she had "ever used his famous pump."

---

## Notable Quotes & Catchphrases

- "You need to mew harder"
- "That's a PSL [number] at best"
- "Clavicle game crazy"
- "No mewing? It's over."
- "Bonesmash or stay average"
- "Mogger energy"
- "Your canthal tilt is NOT it"
- "Rate me chat" (followed by chaos)
- "Play stupid games, win stupid prizes"
- "JD Vance is subhuman" / "Gavin Newsom is a six-foot-three chad"
- "You should have dutasteride-maxxed" (to the NYT reporter)
- "I will never leave Cookie King behind no matter how famous I get"

---

## Content Themes

- **Mewing tutorials**: Proper tongue posture, how long to mew, mewing progress
- **Face ratings**: Rating viewers, celebrities, and other creators on PSL scale (gave Michael B. Jordan a 3.5/10)
- **Looksmaxxing routines**: Skincare, jawline exercises, posture, gym content
- **Bonesmashing discourse**: Whether it works, how to do it, controversy around it
- **Mogging content**: Comparing looks, who mogs who, political figure ratings
- **Community drama**: Beef with other looksmaxxers, responding to haters
- **Transformation content**: Before/after mewing, gym progress, glow-up content
- **Biohacking/pharmamaxxing**: Drug stacks, peptides, nootropics, TRT — the pharmacological side of looksmaxxing
- **IRL streaming**: Chaotic Miami streams, nightlife content, confrontations
- **Rating politicians**: JD Vance vs. Gavin Newsom discourse brought him mainstream attention

---

## Key Associated Figures

- **Cookie King** — Close friend and streaming partner. Source of "holy hair" meme. Clavicular has said he will "never leave Cookie King behind."
- **Adin Ross** — Kick streaming star who advises and collaborates with Clavicular. Helped him after the Cybertruck ban. Boxing show collaboration.
- **Violet** — Clavicular's girlfriend involved in the Jenny Popach fight.
- **Nick Fuentes** — Right-wing figure present at the Vendome nightclub incident.
- **Sneako** — Creator present at the Vendome incident; part of the same creator circle.
- **Andrew Tate / Tristan Tate** — Present at the Vendome incident.
- **Myron Gaines** — Fresh & Fit host, present at the Vendome incident.
- **Gorlock the Destroyer** — Viral personality Clavicular brutally rated on stream.
- **JawMax** — Collaborator on PSL rating content.
- **K Shami / Salludon** — Other looksmaxxing community figures discussed alongside Clavicular.
- **Jenny Popach** — TikTok star involved in the fight with Violet.

---

## Social Media Presence

- **Kick**: Primary streaming platform, most interactive content (@clavicular)
- **TikTok**: Short-form clips, mewing tutorials, viral moments (673K+ followers, 23.7M+ likes)
- **Twitch**: @kingclavicular
- **Twitter/X**: Hot takes, community engagement, responding to drama
- **YouTube**: Longer-form content, compilations, collaborations
- **clavicular.org**: $49/month academy — "Clavicular's Clan" / "The Clavicular System"
- **Wikipedia**: [Clavicular (influencer)](https://en.wikipedia.org/wiki/Clavicular_(influencer))
- **Incel Wiki**: [Clavicular](https://incels.wiki/w/Clavicular)
- **r/Clavicular**: Subreddit (173K+ weekly visitors)

---

## Media Coverage

- **The Atlantic (Jan 2026)**: Thomas Chatterton Williams called him the "newest star" of looksmaxxing, compared him to Oscar Wilde's Dorian Gray. Described looksmaxxing as "narcissistic, cruel, racist, shot through with social Darwinism, and proudly anti-compassion."
- **Rolling Stone (Jan 25, 2026)**: Expose of the $49/month Clavicular Academy.
- **Mere Orthodoxy (Jan 5, 2026)**: "The Flattening of the Human Person" — argued looksmaxxing reduces humans to bone structure.
- **UnHerd (Jan 2026)**: "Looksmaxxing is the new trans" — cultural analysis.
- **The Independent / NewsBreak**: "Braden Peters is the new Andrew Tate: What every parent needs to know about teen boys and 'mogging.'"
- **Daily Mail**: Expose on his "hammer tricks, injection practices, slurs, and drug background."
- **Newsweek**: Coverage of the JD Vance "subhuman" / Gavin Newsom "chad" comments.
- **Complex**: Coverage of the drug stack reveal.
- **TMZ**: Coverage of the Cybertruck incident.
- **Jewish Telegraphic Agency**: Coverage of the Vendome nightclub incident.
- **Miami New Times**: Coverage of the El Patio racist sign.

---

## Controversies (Summary)

- Drug stack promotion to a young audience (TRT, Anavar, trenbolone, crystal meth at age 19-20)
- Injecting cosmetic peptides into underage girlfriend on stream
- Running over a stalker with a Cybertruck on livestream
- Participating in Nazi salute incident at Vendome nightclub
- Racist bottle service sign and repeated use of racial slurs
- Rating people's faces on stream leading to accusations of bullying
- The line between satire and sincerity intentionally blurred
- Promoting unrealistic beauty standards to audiences aged 14-20
- The $49/month academy targeting vulnerable young men
- Alleged setup of the Jenny Popach / Violet fight

---

## Community Impact

- Helped popularize looksmaxxing terminology among younger Gen Z audiences
- Brought "-maxxing" suffix into mainstream internet culture
- Part of the broader creator ecosystem around self-improvement/looksmaxxing
- Blurs the line between genuine advice and comedic content
- His audience skews young (14-20) and predominantly male
- The "Clavicular" brand has become synonymous with a specific flavor of looksmaxxing content — chaotic, entertaining, not entirely serious
- Worshipped within TikTok's blackpill community
- Compared to Andrew Tate for cultural influence on young men
- Has a Wikipedia page, academic papers reference him, mainstream media regularly covers his activities

### references/content-templates.md

# Content Templates

## Slang Tip Templates

### Template 1: The Breakdown

```
💀 LOOKSMAXXING VOCAB OF THE DAY 💀

📖 Term: **[TERM]**

What it means: [definition in community voice]

Example: "[example sentence]"

ngl if you didn't know this one you might be ngmi 😭
```

### Template 2: The Pop Quiz

```
🧠 do you even know what [TERM] means??

[definition — casual, slightly roasting the reader for not knowing]

used in a sentence:
> "[example sentence]"

add this to your vocabulary or stay a normie fr
```

### Template 3: The PSA

```
⚠️ PSA for anyone who doesn't know what "[TERM]" means yet

[definition — delivered like you're explaining something obvious]

example: "[example sentence]"

you're welcome. now go touch grass and also mew.
```

### Template 4: The Deep Lore

```
ok so "[TERM]" just dropped in the group chat and half of you don't know what it means

let me break it down:

**[TERM]**: [definition]

how to use it: "[example sentence]"

the more you know 🌈 (but like, the looksmaxxing version)
```

---

## News/Content Templates

### Template 1: The Update

```
📢 CLAVICULAR UPDATE

[2-4 sentence summary of latest content/news/drama]

🔗 [source URL]

[one-line hot take or reaction]
```

### Template 2: The Drama Report

```
🚨 BREAKING FROM THE CLAVICULAR CINEMATIC UNIVERSE

[2-4 sentence summary, heavy on the drama energy]

catch the full thing here: [source URL]

[reaction — "chat is this real" energy]
```

### Template 3: The Clip Spotlight

```
👀 clavicular just dropped this and i'm...

[2-4 sentence summary of clip/moment]

watch it: [source URL]

no cap this is [funny/insane/peak content/unhinged] 💀
```

### Template 4: The Throwback

```
📼 THROWBACK: remember when clavicular...

[2-4 sentence summary of a past moment from clavicular-lore.md]

[source URL if available, otherwise "iykyk"]

this was [wild/iconic/ahead of its time] and we don't talk about it enough
```

---

## Tone Do's and Don'ts

### DO
- Use "ngl", "fr fr", "no cap", "ong" naturally (not forced)
- Keep sentences short and punchy
- Use line breaks generously
- Include emojis sparingly but effectively (💀, 😭, 🚨, ⚠️, 👀)
- Be self-aware and slightly ironic
- Reference community inside jokes when relevant
- Sound like you're texting your group chat, not writing an essay

### DON'T
- Write paragraphs. Ever.
- Use formal language or academic tone
- Say "In conclusion" or "Furthermore"
- Be preachy or moralize about looksmaxxing
- Over-explain — trust the audience to be in on it
- Use outdated slang (no "yolo", "swag", "on fleek")
- Sound like a brand trying to be hip

---

## Example Full Output

Here's what a complete daily post looks like when both pieces are combined:

---

**Post 1 — Slang Tip:**

💀 LOOKSMAXXING VOCAB OF THE DAY 💀

📖 Term: **canthal tilt**

What it means: the angle of your eye from inner corner to outer corner. positive canthal tilt = eyes tilt upward = you're a mogger. negative = it's over (jk but also kind of not)

Example: "bro got a positive canthal tilt and still can't get a text back 💀"

ngl if you didn't know this one you might be ngmi 😭

---

**Post 2 — Clavicular News:**

📢 CLAVICULAR UPDATE

clavicular just went on a 45-minute rant on stream about how bonesmashing is "the most misunderstood technique in the looksmaxxing community" and honestly some of the takes were unhinged. he pulled up diagrams and everything. chat was going crazy.

🔗 https://kick.com/kingclavicular

the man really brought a presentation to a kick stream. academic mogger behavior.

---

### references/slang-dictionary.md

# Looksmaxxing Slang Dictionary

300+ terms organized by category. Each entry has a definition and example sentence in community voice.

---

## -Maxxing Terms

### looksmaxxing
Improving your physical appearance through any means — skincare, gym, surgery, mewing, style, etc. The umbrella term for the whole movement.
> "been looksmaxxing for 6 months and my jawline is finally showing up to work"

### softmaxxing
Non-invasive improvements — skincare, haircut, style, gym, grooming. The stuff you can do without a surgeon.
> "bro said he's softmaxxing but all he did was buy a new hoodie 💀"

### hardmaxxing
Surgical or extreme physical modifications — rhinoplasty, jaw implants, under-eye filler, etc.
> "he went from a 4 to an 8 but it cost him $30k in hardmaxxing procedures"

### statusmaxxing
Improving your perceived social status — career, wealth, social circle, clout.
> "forget mewing bro needs to be statusmaxxing that resume"

### gymmaxxing
Maximizing your physique through lifting, diet, and training.
> "he's been gymmaxxing for a year and still skips legs. tragic."

### fraudmaxxing
Using deceptive techniques to appear better looking — angles, filters, lighting, lifts in shoes, etc.
> "that dating profile is pure fraudmaxxing. he's 5'7 in real life"

### moneymaxxing
Focused on maximizing income and wealth as a path to attractiveness.
> "why mew when you can moneymaxx your way to the top"

### careermaxxing
Maximizing your career progression, often overlapping with statusmaxxing.
> "bro is careermaxxing at 19, gonna be a mogger CEO by 25"

### heightmaxxing
Trying to maximize height through stretching, posture, limb lengthening, or just coping.
> "he bought those height insoles thinking nobody would notice. heightmaxxing gone wrong"

### stylemaxxing
Improving your fashion and personal style.
> "a good stylemaxx can take you from a 5 to a 7 without touching your face"

### skinmaxxing
Dedicated skincare routine to improve skin quality.
> "tretinoin, sunscreen, moisturizer every day. the skinmaxx is paying off"

### surgerymaxxing
Going all-in on cosmetic surgery to ascend.
> "bro surgerymaxxed his whole face. new chin, new nose, new man"

### bonesmashing
Repeatedly hitting your face with a blunt object (like a bottle) to supposedly stimulate bone growth. Extremely controversial.
> "he said bonesmashing gave him a better jawline. bro you just gave yourself a bruise"

### ropemaxxing
Giving up entirely on improving looks. Self-deprecating doomer term.
> "after seeing that guy's glow-up i might just ropemaxx fr" (note: used ironically)

### pharmamaxxing
Using pharmaceuticals, peptides, hormones, and supplements to enhance appearance and performance. The pharmacological branch of looksmaxxing.
> "bro's pharmamaxxing stack costs more than his rent. TRT, accutane, melanotan, the whole pharmacy"

### leanmaxxing
Prioritizing extremely low body fat to reveal facial bone structure — cheekbones, jawline, hollow cheeks.
> "he leanmaxxed down to 10% body fat and suddenly had cheekbones from another dimension"

### starvemaxxing
Extreme calorie restriction for leanness. Disordered eating territory.
> "starvemaxxing is not the wave bro. you need protein to actually build anything"

### roidmaxxing
Using anabolic steroids for muscle growth and appearance.
> "roidmaxxing at 19. his liver is crying."

### auramaxxing
Improving your overall vibe, presence, charisma, and energy beyond physical looks. Fashion, body language, mindfulness, scents.
> "auramaxxing is the meta now. you can be a 6 face but a 9 presence"

### scentmaxxing
Optimizing fragrance through layering multiple scented products for a signature scent.
> "his scentmaxx game is so strong you can smell him from across the room. in a good way."

### sleepmaxxing
Optimizing sleep quality and duration for appearance benefits. Growth hormone, inflammation reduction, skin recovery.
> "8 hours minimum, blackout curtains, mouth tape. sleepmaxxing is the most underrated softmaxx"

### voicemaxxing
Training to develop a deeper, more resonant, dominant voice.
> "voicemaxxing with vocal exercises every morning. the baritone is coming in."

### socialmaxxing
Improving social skills, expanding social circles, and building social proof.
> "no point being a PSL 7 if you can't hold a conversation. socialmaxx first."

### NTmaxxing
Neurotypical maxxing — masking neurodivergent traits to appear more socially normal and confident.
> "he's NTmaxxing so hard nobody can tell he rehearses conversations in the mirror"

### SEAmaxxing
Traveling to Southeast Asia to improve dating prospects, under the assumption of higher relative SMV there.
> "couldn't get a date locally so now he's SEAmaxxing in Thailand. geographic arbitrage."

### thugmaxxing
Adopting an aggressive, "bad boy" or criminal aesthetic and behavior for perceived attractiveness.
> "thugmaxxing with the neck tats and the mean mug. low inhib energy."

### chewmaxxing
Chewing hard gum (mastic, falim) intensively to build masseter muscles for a wider jaw.
> "chewmaxxing for 2 hours a day. his masseters are getting visible from the front"

### collagenmaxxing
Boosting collagen levels for better skin elasticity, lip fullness, and under-eye appearance.
> "collagenmaxxing with peptides and bone broth. the skin texture improvement is real."

### jawmaxxing
Focused specifically on jawline enhancement through chewing, mewing, or surgery.
> "jawmaxxing is his entire personality. mastic gum in one hand, jaw exerciser in the other."

### eyemaxxing
Maximizing the eye area — lash serums, brow grooming, reducing dark circles, canthal tilt surgery.
> "eyemaxxing changed his whole face. under-eye concealer + brow shaping = different person"

### posturemaxxing
Improving posture for aesthetic benefits. Better posture = better side profile and jaw-neck angle.
> "posturemaxxing with chin tucks. his side profile went from recessed to forward-grown looking"

### neckmaxxing
Training neck thickness through exercises. Thicker neck = more masculine frame.
> "neckmaxxing 3x a week. went from pencil neck to actually having a frame"

### whitemaxxing
Using products or techniques to lighten skin tone. Heavily criticized.
> "whitemaxxing with glutathione IV drips. the self-hate is strong with this one"

### healthmaxxing
Focusing on overall health optimization as the foundation of appearance improvement.
> "healthmaxxing is step zero. fix your sleep, diet, and hormones before you touch anything else"

### personalitymaxxing
Actively working on personality traits to become more likable and charismatic.
> "personalitymaxxing because looks alone ain't carrying the conversation"

### charismamaxxing
Maximizing charisma and personal magnetism as an alternative or complement to physical improvement.
> "bro charismamaxxed his way into being a 7 with a 5 face. respect."

### cloutmaxxing
Maximizing social media following, fame, or viral presence as a path to perceived attractiveness.
> "cloutmaxxing on TikTok. if you can't be a mogger, become famous."

### phenomaxxing
Optimizing appearance specifically for your ethnic phenotype rather than conforming to a single standard.
> "phenomaxxing = choosing hairstyles and grooming that enhance YOUR features, not chasing someone else's look"

### jestermaxxing
Acting like a jester/clown — being funny, entertaining, doing bits to get attention and attraction. Clavicular popularized "jestermaxxing at the club is the new meta."
> "jestermaxxing at the pub is officially the new meta 💀"

---

## Mogging Terms

### mog
To dominate someone in terms of looks. To make someone look worse just by standing next to them.
> "he walked into the room and mogged every guy there without even trying"

### mogger
Someone who mogs others. A naturally good-looking person who outshines everyone around them.
> "that dude is a natural mogger. unfair genetics."

### mogged
Past tense — being made to look worse by someone better looking.
> "i got mogged at the gym today by a guy with a jawline sharper than my knife set"

### heightmog
To mog someone specifically because you're taller.
> "bro heightmogged the entire friend group at 6'4"

### facemog
To mog someone specifically because your face is better.
> "she facemogged every girl at the party and she wasn't even trying"

### bodymog
To mog someone with a superior physique.
> "he bodymogged the whole beach. everyone else looked like they just started lifting"

### brutalmogged
When you get mogged so hard it's devastating. Not even close.
> "got brutalmogged by a male model in the elevator. day ruined."

### jawmog
To mog someone specifically with a superior jawline.
> "that man jawmogs 99% of the population. it's not fair."

### AMOG
Alpha Male Of Group. The best-looking or most dominant guy in any social setting.
> "he's always the AMOG wherever he goes. rest of us are background characters"

### framemog
To mog someone with a larger, more muscular build. Wide shoulders, V-taper, physical dominance.
> "he framemogged everyone in the photo. looked like a different species."

### hairmog
To mog someone through superior hair density, thickness, or hairline.
> "full NW0 hairline at 30 while his friends are NW3. brutal hairmog."

### stylemog
To mog through superior clothing, grooming, and presentation. One of the most controllable forms.
> "walked in with a tailored fit and stylemogged every hoodie-wearing normie in the room"

### agemog
To mog by looking significantly younger than peers despite being the same age.
> "he's 35 and agemogging all his college friends. skincare + genetics."

### statusmog
When perceived social standing or success overshadows others' presence.
> "pulled up in the Tesla and statusmogged the whole parking lot"

### voicemog
When a deeper, more resonant voice dominates in social settings.
> "he voicemogged the whole podcast. everyone else sounded like they hadn't hit puberty"

### wristmog
To mog through visibly thicker wrists — indicators of larger frame and bone structure.
> "bro wristmogged him so hard. those forearms are tree trunks"

### skullmog
To dominate through superior skull/head shape, brow ridge, and cranial proportions.
> "perfect skull shape + hunter eyes. skullmogged into oblivion."

### overallmog
Dominating across multiple categories simultaneously — height, face, frame. The most devastating form.
> "6'3, hunter eyes, sharp jaw, wide frame. overallmogged the entire venue."

### gigamogger
Someone who is extremely attractive and mogs almost everyone they encounter.
> "that dude is a gigamogger. doesn't even have to try."

---

## Eye Area

### canthal tilt
The angle of the eye from inner corner to outer corner. Positive (upward tilt) = attractive. Negative (downward tilt) = less ideal.
> "bro got a positive canthal tilt and still can't get a text back 💀"

### PCT
Positive Canthal Tilt. Outer eye corner higher than inner corner. The desirable eye angle.
> "PCT + deep set eyes = automatic mogger status"

### NCT
Negative Canthal Tilt. Outer eye corner lower than inner corner. Considered undesirable.
> "NCT is brutal but canthoplasty exists. hardmaxx it."

### hunter eyes
Deep-set, hooded, intense eyes with a positive canthal tilt. The ideal eye area in looksmaxxing.
> "hunter eyes + sharp jawline = it's over for everyone else"

### prey eyes
The opposite of hunter eyes — round, wide, exposed upper eyelid. Considered less attractive.
> "he's got prey eyes but copes by wearing glasses 24/7"

### IPD
Inter-pupillary distance. The space between your pupils. There's an "ideal" range for facial harmony.
> "his IPD is perfect, that's why his face looks so symmetrical"

### upper eyelid exposure
How much of your upper eyelid is visible. Less = hunter eyes, more = prey eyes.
> "too much upper eyelid exposure. needs an eye cream or surgery"

### UEE
Abbreviation for Upper Eyelid Exposure. Less is considered better in men.
> "minimal UEE is one of the biggest halos for the male eye area"

### orbital rim
The bone around your eye socket. Prominent orbital rims = deep-set eyes = more masculine look.
> "his orbital rims are insane, eyes look like they're set in stone"

### infraorbital rim
The bone directly under the eye socket. Key factor in the "hunter eyes" look. Can be augmented with implants.
> "strong infraorbital rims = no under-eye hollowing = no tired look"

### scleral show
When the white of your eye is visible below the iris. Generally considered unattractive.
> "the scleral show is giving exhausted office worker, not mogger"

### hooded eyes
Eyes with an extra fold of skin covering the upper eyelid crease. Considered masculine and attractive.
> "hooded eyes + brow ridge = natural hunter eye look without surgery"

### almond eyes
Symmetrically tapered eyes with visible crease. Considered the ideal eye shape.
> "almond eyes are the gold standard. not too round, not too narrow."

### deep set eyes
Eyes set farther back in the skull, making the brow ridge more prominent. Masculine look.
> "deep set eyes make the brow ridge pop. natural mogger feature."

### bug eyes
Large, protruding eyes that are not deep-set enough. Considered unattractive. Also called beta eyes.
> "bug eyes are a brutal failo. nothing you can do except maybe orbital rim implants"

### sanpaku eyes
Eyes where white is visible above or below the iris. Considered unsettling or intense.
> "sanpaku eyes are either creepy or mysterious depending on who you ask"

### siren eyes
Elongated, almond-shaped eye look with upward-tilted outer corners creating a seductive gaze. Female equivalent of hunter eyes.
> "siren eyes makeup is basically female hunter eyes. the dark feminine energy."

### doe eyes
Wide, round, open eyes with soft appearance. Feminine counterpart to prey eyes but considered desirable for women.
> "doe eyes on women = cute. prey eyes on men = it's over. the double standard."

### orbital vector
Positive orbital vector = infraorbital area well-projected, balanced eye appearance. Negative = sunken, tired look.
> "negative orbital vector is giving hollow skull energy. needs infraorbital rim implant."

---

## Facial Structure

### jawline
The lower edge of the jaw. Sharp, defined jawline = king. Weak jawline = cope.
> "his jawline could cut glass. natural mogger behavior."

### gonial angle
The angle of your jaw at the back corner. A sharper angle = more masculine, chiseled jaw.
> "his gonial angle is like 110 degrees. that jaw was ENGINEERED"

### gonion
The corner point of the jaw where the ramus meets the mandible body. Well-defined gonion = sharp jaw angle.
> "his gonions are so sharp they cast shadows. based genetics."

### ramus
The vertical part of the jawbone behind your cheek. Longer ramus = more jaw definition.
> "long ramus + good gonial angle = jawline that mogs from every angle"

### mewing
Keeping your tongue pressed against the roof of your mouth to supposedly improve jawline and facial structure over time. The foundational looksmaxxing technique.
> "been mewing for 2 years. the jaw is different. trust the process."

### forward growth
Facial bones growing forward rather than downward. The goal of mewing. Associated with attractive faces.
> "you can tell he had good forward growth as a kid. lucky genetics"

### recession
When the jaw or midface doesn't develop forward enough. Recessed chin = it's over (according to the community).
> "his chin recession is brutal. mewing won't save that, only surgery"

### maxilla
The upper jaw bone. A well-developed maxilla = good cheekbones, forward growth.
> "the maxilla is everything. if your midface is recessed, nothing else matters"

### mandible
The lower jaw. Strong mandible = strong jaw = strong mog potential.
> "that mandible is doing all the work. nature's gift."

### zygos / zygomatic bones
Cheekbones. Pronounced zygos = model tier facial structure.
> "his zygos are popping. cheekbone game is elite"

### midface ratio
The proportion of your midface (eyes to mouth). Shorter midface = generally considered more attractive.
> "short midface ratio is the cheat code. makes everything look more compact and aesthetic"

### compact midface
A short distance between eyes and mouth. One of the most prized facial proportions.
> "compact midface is the difference between HTN and Chadlite. it compresses everything into harmony."

### philtrum
The groove between your nose and upper lip. Shorter philtrum = more attractive (allegedly).
> "his philtrum is so short it's basically nonexistent. genetic lottery winner"

### chin
Not just "chin" — in looksmaxxing, it's about chin projection, width, and shape. Everything matters.
> "weak chin? genio or cope for life"

### chin projection
How far forward the chin extends from the face. More projection = stronger profile.
> "his chin projection is perfect. side profile that mogs."

### clavicle
The collarbone. Prominent, wide clavicles = broader frame = more dominant look. The namesake of the legend himself.
> "clavicle game is CRAZY on that frame. built like a greek statue"

### lower third
Bottom third of the face — jaw and chin area. Critical in PSL ratings.
> "his lower third is carrying his entire face. jaw and chin doing all the work."

### facial thirds
Face divided into three horizontal zones that should be roughly equal for facial harmony.
> "his upper third is too long. forehead throwing off the facial thirds ratio."

### facial harmony
How well facial features work together proportionally. Weighted ~40% in rating formulas.
> "facial harmony > any single feature. you can have hunter eyes and still be mid if nothing matches."

### fWHR
Facial Width-to-Height Ratio. Key attractiveness/dominance metric. Ideal male range: 1.75-2.0.
> "his fWHR is off the charts. face is wide and compact. pure dimorphism."

### bigonial width
Distance between the two jaw corners (gonions). Ideal is 70-75% of bizygomatic width for masculine aesthetics.
> "narrow bigonial width is why his jaw looks weak even though his chin is fine"

### bizygomatic width
Distance between the cheekbones. Determines overall facial width.
> "wide bizygomatic width = wide face = dominant look. it's all about the bones."

### hollow cheeks
Concave cheek area from prominent cheekbones and low body fat. A primary aesthetic goal.
> "leanmaxxed down to 11% and the hollow cheeks appeared. the bone structure was hiding under the fat."

### ogee curve
S-shaped contour from cheekbones through the midface. Well-defined ogee curve = youthful, attractive.
> "his ogee curve is textbook. cheekbone-to-cheek transition is smooth and defined."

### brow ridge
The bony ridge above the eyes. Creates natural eye hooding. Key dimorphism feature.
> "prominent brow ridge = natural hunter eyes without surgery. genetic advantage."

### nasolabial folds
Creases running from nose wings to mouth corners. Considered an aging sign and failo.
> "nasolabial folds at 22 is brutal. tretinoin and filler or cope."

### submental fat
Fat under the chin creating a double chin appearance. First target in debloating.
> "submental fat is hiding his jawline. needs to cut or get lipo."

### anteface
Forward protrusion of the middle and lower face in profile. Associated with good forward growth.
> "strong anteface = forward-grown face = attractive side profile"

### rat face
Long midface, narrow skull, receding chin. Considered very unattractive.
> "rat face is one of the worst facial archetypes. everything is elongated and recessed."

### neoteny
Retention of youthful features into adulthood. High neoteny in women = attractive. Moderate in men = balance of youth and masculinity.
> "he's got that neoteny going on. looks 22 at 30. agemogging everyone."

### angularity
How sharp and defined facial bone structure appears. High angularity = chiseled features.
> "high angularity is what separates Chadlites from Chads. shadows on the face."

### malar
The most prominent point of the zygomatic bone. High malar projection = model-tier cheekbone definition.
> "his malar projection is insane. cheekbones you can see from across the room."

### facial convexity
Profile view measurement of how forward-grown the face is. 165+ degrees = forward grown (desirable).
> "tested my facial convexity and it's 168. forward growth gang."

---

## Rating & Classification

### PSL
The rating scale used in the looksmaxxing community. Scale of 1-10 but 6+ is considered attractive.
> "he's a PSL 6 on a good day. with a haircut maybe 6.5"

### PSL god
Someone at the very top of the PSL scale. Essentially perfect facial genetics.
> "that dude is a PSL god. every feature is optimized."

### subhuman
PSL 1-3. Very unattractive. Used self-deprecatingly in the community.
> "i looked subhuman in that photo ngl. delete it immediately"

### sub5
Below 5 on PSL scale. Below average. Often used as a self-deprecating identity.
> "sub5 life is a different experience. lookism hits different when you're below average."

### normie
PSL 4-5. Average looking. Not ugly, not standing out.
> "most people are normies and that's fine but we're trying to ascend here"

### LTN
Low Tier Normie. PSL 3.5-4.5. Slightly below average.
> "he's LTN but with a good stylemaxx could pass for MTN"

### MTN
Mid Tier Normie. PSL 4.5-5.5. Average looking. The statistical middle.
> "MTN is where most guys sit. not ugly, not turning heads."

### HTN
High Tier Normie. PSL 5-5.5. Above average but not head-turning.
> "he's HTN at best. cute but not stopping traffic"

### Brad
Moderately attractive male. A step below Chadlite. Average good-looking guy.
> "he's a Brad. gets dates but doesn't mog anyone."

### Chadlite
PSL 6-7. Clearly attractive. Gets attention.
> "bro ascended to Chadlite after the gym arc and skincare routine"

### Chad
PSL 7-8. Very attractive. Natural mogger.
> "he walked in and everyone knew he was the Chad of the group"

### Gigachad
PSL 9-10. Unrealistically attractive. Meme-tier good looking.
> "that dude is a Gigachad. not even competing in the same league as the rest of us"

### Tera Chad
Above Gigachad. The absolute theoretical peak of male attractiveness. Meme tier.
> "Tera Chad doesn't exist in real life. it's a mathematical concept at this point."

### Stacy
Female equivalent of Chad. Very attractive woman.
> "she's a full Stacy. the whole room stopped when she walked in"

### Stacylite
Female equivalent of Chadlite. Attractive but not peak-tier.
> "she's Stacylite. turns heads but not stopping traffic."

### Becky
Female equivalent of normie/HTN. Cute but not stunning.
> "she's a Becky trying to Stacymaxx. respect the grind."

### Tyrone
Black male equivalent of Chad. Extremely attractive Black man.
> "that dude is a Tyrone. mogger genetics."

### Chang
East Asian male equivalent of Chad.
> "Chang walked in and everyone's girl started looking"

### Chadpreet
South Asian male equivalent of Chad.
> "Chadpreet out here mogging with that jawline and full beard"

### Chaddam
Arabic/Middle Eastern male equivalent of Chad.
> "Chaddam with the beard and the bone structure. it's unfair."

### manlet
Derogatory term for a short man. Usually under 5'8-5'9.
> "manlet cope is thinking personality matters more than being 6'0"

### lanklet
Tall but very skinny/unattractive man. Height without frame or muscle.
> "lanklet energy. 6'2 but weighs 140. height without frame is a waste."

### chadlet
A short man who is otherwise facially attractive. Chad face, manlet height.
> "chadlet problems: mogs in photos, gets heightmogged irl"

### pretty boy
An attractive male with relatively feminine facial features. High neoteny.
> "pretty boy aesthetic is valid but different from the dimorphism mogger look"

### sigma
A male who operates outside the alpha/beta hierarchy. The "lone wolf" archetype.
> "sigma grindset: mewing alone in his room at 3am"

### it's over
Giving up. When someone's looks are beyond saving (used dramatically/ironically).
> "negative canthal tilt AND recessed chin? it's over bro"

### it's never began
Even worse than "it's over." It was always hopeless.
> "bro said 'it never began for me' after seeing his side profile 💀"

### ascend
To level up your looks. Go from lower PSL to higher.
> "he ascended from a 4 to a 7 in one year. looksmaxxing actually works."

### ascension
A significant, noticeable improvement in appearance. The glow-up that makes people double-take.
> "his ascension from sophomore to senior year was INSANE. different person."

### descension
Opposite of ascension. A decline in attractiveness.
> "the descension from drinking and no sleep is real. went from HTN to LTN."

### NGMI
Not Gonna Make It. Someone who won't improve because they won't put in the work.
> "still eating fast food every day and wondering why the jawline isn't coming in. ngmi."

### WAGMI
We're All Gonna Make It. Motivational. Everyone can improve.
> "started from a 3, now i'm a 5.5. wagmi kings 👑"

### maxxed out
Having optimized an area to its genetic or practical limit. No further improvement possible.
> "his jawline is maxxed out. no more gains from chewing or surgery."

### genetic ceiling
The maximum attractiveness achievable given one's genetics.
> "everybody has a genetic ceiling. looksmaxxing helps you reach it, not exceed it."

---

## -Cel Terms

### incel
Involuntarily celibate. Unable to find a sexual partner despite wanting one.
> "the word incel got ruined but it literally just means you can't get a date"

### truecel
Someone genuinely at the bottom of the attractiveness scale with unchangeable features. The most hopeless tier.
> "truecel is PSL 1-2. deformity-level. no amount of maxxing saves it."

### fakecel
Someone who claims to be incel but has had recent relationships or is actually decent-looking.
> "bro posted 'rate me' with a defined jaw and hunter eyes. fakecel detected."

### volcel
Voluntarily celibate. Someone who chooses not to pursue sex/relationships.
> "volcel is different from incel. one is a choice, the other isn't."

### mentalcel
Incel due to mental health issues (anxiety, autism, depression) rather than physical appearance.
> "mentalcel with a PSL 6 face. the social anxiety is what's holding him back."

### gymcel
An incel who exercises hoping fitness will make him attractive, but the issue is facial/skeletal.
> "gymcel with a great body and a PSL 3 face. the gym can't fix bone structure."

### baldcel
Incel primarily due to hair loss/baldness.
> "baldcel at 21. got on fin too late. the norwood reaper shows no mercy."

### framecel
Incel due to narrow/weak skeletal frame.
> "framecel with 15 inch shoulders. even gymmaxxing can't fix bone width."

### wristcel
Incel who fixates on thin wrists as indicator of small overall frame.
> "wristcel measuring his wrists every morning. 5.5 inches and coping."

### heightcel
Incel who attributes their situation primarily to short stature.
> "heightcel at 5'5. the heightpill is brutal and real."

### ethniccel
Non-white incel who attributes celibacy to racial/ethnic disadvantage in dating.
> "ethniccel discourse is toxic but the data on dating app match rates is real"

### currycel
South Asian male incel. Community-specific term.
> "currycel coping with 'just be confident bro.' the racepill hurts."

### ricecel
East/Southeast Asian male incel. Community-specific term.
> "ricecel blaming everything on race when he hasn't tried skinmaxxing once"

### femcel
A female who identifies as involuntarily celibate. The female counterpart.
> "femcel community has its own version of lookism discourse"

### KHHV
Kissless, Handholdless, Hugless Virgin. Maximum inexperience flag.
> "KHHV at 23 is brutal but it's not over. socialmaxx and ascend."

---

## -Pill Terms

### blackpill
The doomer philosophy that looks are everything and genetic losers can't improve. Fatalistic.
> "he took the blackpill and stopped trying. sad arc."

### redpill
Awareness of social dynamics and lookism. Less extreme than blackpill.
> "getting redpilled on looks theory changed how i see everything"

### bluepill
Willful ignorance about dating dynamics. Mainstream "just be yourself" belief.
> "bluepilled normie thinks personality > looks. wait till he sees the tinder data."

### whitepill
Accepting blackpill realities but still pursuing self-improvement. Optimistic counterpart.
> "whitepilled king. knows looks matter but still mewing and gymmaxxing every day."

### purplepill
Positioned between bluepill and redpill ideologies.
> "purplepilled = looks matter but so does personality. the centrist take."

### pinkpill
The femcel version of the blackpill. Focuses on female experiences of lookism and beauty standards.
> "pinkpill discourse on r/Vindicta hits different"

### agepill
The realization that aging irreversibly reduces attractiveness.
> "took the agepill at 28 when the first nasolabial folds appeared. time is undefeated."

### heightpill
The realization that height significantly impacts dating success.
> "the heightpill is just data. 6'0+ gets 3x more matches. brutal."

### racepill
The belief that race/ethnicity plays a major role in dating success. Heavily debated.
> "racepill discourse always ends in a flame war. nobody wins."

### neckpill
The realization that neck width/thickness dramatically impacts facial harmony and frame.
> "took the neckpill and started neck curls. went from pencil neck to actually looking masculine."

### bonepill
The realization that bone structure determines attractiveness and can't be easily changed.
> "the bonepill is the hardest pill to swallow. you can't mew your way to a new skull."

### Y-pilled
Viewing oneself as more masculine than others. References the Y chromosome.
> "Y-pilled and based. walking around like testosterone is leaking from his pores."

---

## Techniques & Practices

### chewing
Using hard gum (like mastic gum or falim) to build jaw muscles (masseter hypertrophy).
> "been chewing mastic gum for 3 months. masseters are getting SWOLE"

### mastic gum
Extra-hard gum used for jaw muscle development. A staple of the looksmaxxing toolkit.
> "ordered mastic gum off amazon. jawline arc starts now."

### falim gum
Turkish hard gum, cheaper alternative to mastic gum for jaw training.
> "falim gum is the budget option for jaw gains. still works."

### cold exposure
Cold showers, ice baths — supposedly improves skin, reduces puffiness, increases testosterone.
> "cold showers every morning for the skin gains. suffering = ascending"

### minoxidil
Hair growth treatment applied to beard/face area to grow facial hair (off-label use).
> "minoxidil beard is coming in. 3 months in and the cheeks are filling out"

### tretinoin
Vitamin A derivative for skin. Nuclear option for acne and skin texture.
> "tretinoin purge was brutal but the skin on the other side is GLOWING"

### dermarolling
Rolling tiny needles on your face to boost collagen. Skincare technique.
> "dermarolling once a week. the texture improvement is real."

### tongue posture
How you rest your tongue in your mouth. Flat against the palate = mewing. Foundation of everything.
> "fix your tongue posture before you try anything else. it's step zero."

### orthotropics
The dental/facial growth philosophy behind mewing. Developed by Mike Mew's father.
> "orthotropics is the science, mewing is the practice. know the difference."

### hard mewing
Intense, forceful version of mewing with strong tongue pressure. Generally not recommended — TMJ risks.
> "hard mewing gave him TMJ. just do regular mewing bro."

### chin tuck
Posture exercise pulling chin straight back to correct forward head posture. Foundational softmaxx.
> "chin tucks fixed his side profile more than anything else. posture is underrated."

### face pulling
Techniques claiming to pull the maxilla forward through manual pressure or devices. Controversial/pseudoscience.
> "face pulling for 6 months and no results. shocking. /s"

### thumb pulling
Using thumbs on the palate to attempt maxilla expansion. Highly debated effectiveness.
> "thumb pulling technique is either genius or cope depending who you ask"

### debloat
Reducing facial water retention and puffiness through diet, reducing sodium/alcohol, drinking water.
> "debloated after cutting alcohol for a month. the jawline was hiding under the water weight."

### subliminals
Audio tracks with hidden affirmations believed to change physical appearance. Pure cope or placebo.
> "listening to subliminals for hunter eyes. bro just get canthoplasty."

### shoe lifts / elevator shoes
Inserts or shoes that add height discreetly. Common heightmaxxing tool.
> "elevator shoes adding 3 inches. fraudmaxxing his height on every date."

### nofap / semen retention
Abstaining from masturbation, believed to boost testosterone and improve appearance.
> "nofap day 30 and he thinks his jaw got wider. the placebo is strong."

### beta carotene
Carotenoid supplement for a golden/healthy skin glow. Basis of "carrot theory."
> "beta carotene giving him that warm skin tone. carrot theory is legit."

---

## Surgery & Procedures

### genio / genioplasty
Chin surgery. Sliding genioplasty moves the chin bone forward.
> "he got a genio and his side profile went from a 4 to a 7. hardmaxxing works."

### rhino / rhinoplasty
Nose job. One of the most common hardmaxxing procedures.
> "the rhino transformed his whole face. nose was holding everything back."

### buccal fat removal
Removing fat from the cheeks for a more hollow, chiseled look.
> "buccal fat removal gave him cheekbones from another dimension"

### filler
Injectable filler (usually hyaluronic acid) for chin, jaw, under-eyes, etc.
> "a little filler in the jaw and he went from normie to HTN. subtle hardmaxx."

### bimax
Bimaxillary osteotomy. Double jaw surgery repositioning both maxilla and mandible. One of the most impactful hardmaxxing procedures.
> "bimax is the nuclear option. $40k but it literally restructures your face."

### BSSO
Bilateral Sagittal Split Osteotomy. Most common mandibular advancement surgery.
> "BSSO moved his lower jaw forward 8mm. side profile completely different."

### Le Fort
Classifications of maxillary surgery (I, II, III). Le Fort I is most common — repositions upper jaw.
> "Le Fort I + BSSO = full bimax. the hardmaxx endgame."

### canthoplasty
Permanent surgical repositioning of the outer eye corner to create positive canthal tilt.
> "canthoplasty to fix NCT. went from prey eyes to hunter eyes."

### canthopexy
Temporary version of canthoplasty lasting ~6 years.
> "canthopexy is the less permanent option. still changes the eye area drastically."

### blepharoplasty
Eyelid surgery removing excess skin/fat from upper/lower eyelids. Reduces UEE.
> "upper bleph gave him hooded eyes. hunter eye effect without touching the canthal tilt."

### custom jaw implant
3D-designed silicone implant wrapping around the entire jawline.
> "custom wrap-around jaw implant from Eppley. $25k but the jaw is literally sculpted."

### infraorbital-malar implant
Custom implant under the eye and over the cheekbone. Improves ogee curve and midface projection.
> "infraorbital-malar implant fixed his negative orbital vector. eyes look supported now."

### Eppley
Dr. Barry Eppley — the plastic surgeon most referenced for custom facial implant work. His name is shorthand for high-end custom implants.
> "saving up for Eppley. custom jawline implant is the dream."

### fox eye lift
Surgical or thread-based procedure lifting the outer canthal area for elongated eyes. Major female looksmaxxing trend.
> "fox eye lift is basically surgical siren eyes. bella hadid effect."

### masseter botox
Botox injection into jaw muscles to slim the lower face for V-shaped jawline.
> "masseter botox is more of a female looksmaxx. slims instead of widens."

### lip flip
Botox at the upper lip border to "flip" the lip outward slightly for fuller appearance.
> "lip flip is subtler than filler. just makes the upper lip more visible."

### MSE
Maxillary Skeletal Expander. Titanium palatal expansion device screwed into palate bone.
> "MSE expanded his palate 5mm. face got wider. breathing got better."

### SARPE
Surgically Assisted Rapid Palatal Expansion. Splits and widens the palate.
> "SARPE is MSE but with surgery. for when the sutures are already fused."

### limb lengthening / LL
Surgery that breaks and gradually extends leg bones to gain height. $50-100K, months of recovery.
> "LL to go from 5'8 to 5'11. $75k and 6 months of suffering."

### hair transplant
Surgical procedure moving hair follicles from donor area to balding areas.
> "hair transplant at 25 saved his hairline. NW3 back to NW1."

### Ozempic face
Facial volume loss, hollowing, and premature aging from rapid GLP-1 weight loss. The dark side of leanmaxxing.
> "Ozempic face is real. lost the weight but gained 10 years on his face."

### GHK-Cu
Copper peptide. Increases collagen synthesis up to 70%. Used for skin regeneration, anti-aging, hair growth.
> "GHK-Cu is the top-tier pharmamaxx peptide. skin regeneration on another level."

### BPC-157
Body Protection Compound peptide for tissue repair and recovery. "Duct tape for the body."
> "BPC-157 alongside tretinoin for skin repair. the recovery stack."

### semaglutide / tirzepatide
GLP-1 weight loss medications (Ozempic, Wegovy, Mounjaro). Called "the single biggest cheat code for face ascension."
> "semaglutide revealed bone structure he didn't know he had. leanmaxxing via injection."

### dutasteride
Stronger alternative to finasteride for hair loss. Blocks more DHT. The "nuclear option" for hairline preservation.
> "dutasteride when fin isn't enough. saving every follicle possible."

---

## Body Terms

### frame
Your skeletal structure — shoulder width, ribcage, hip width. Can't really change it.
> "wide frame + narrow waist = V-taper mogger. genetics are everything"

### V-taper
Wide shoulders narrowing to a slim waist. The ideal male physique shape.
> "hit back day hard enough and the V-taper will come. trust."

### insertions
Where your muscles attach to your bones. Determines muscle shape. Genetic.
> "his bicep insertions are insane. low inserts = peak arms."

### gyno / gynecomastia
Male breast tissue development. A common insecurity in the community.
> "he's gymmaxxing but the gyno is holding him back. might need surgery."

### bloatmaxxed
Carrying too much water weight or fat, hiding your features.
> "bro is bloatmaxxed rn. needs to cut and the jawline will reveal itself"

### natty
Natural, no steroids or PEDs.
> "claims natty but gained 30lbs of muscle in 4 months. sure bro."

### juicing
Using steroids or PEDs to build muscle faster.
> "juicing and still can't bench 225. waste of gear."

### lean
Being at a low body fat percentage. Makes facial features more visible.
> "bro got lean and suddenly had cheekbones. the fat was hiding a mogger."

### wrist size
Indicator of overall skeletal frame size. Small wrists = small frame.
> "5.5 inch wrists. framecel confirmed."

### masseter
The jaw muscle that can be trained with gum chewing for a wider jaw.
> "masseters growing from 3 months of mastic gum. jaw width is finally visible."

### water retention
Excess water held in tissues causing facial puffiness. Enemy of facial definition.
> "water retention from sodium is hiding his jawline. debloat immediately."

---

## Culture & Community Slang

### cope
A lie you tell yourself to feel better about your situation. Also: a strategy that doesn't actually work.
> "wearing a hat to hide your hairline is pure cope"

### copium
The metaphorical substance you inhale when you're coping hard.
> "massive amounts of copium in that comment section. no one wants to hear the truth"

### rope
Giving up entirely. Blackpill doomer energy. Used ironically in the community.
> "showed my looksmatch and she said 'ew.' time to rope"

### blackpill
(See -Pill Terms section)

### redpill
(See -Pill Terms section)

### halo effect
When one attractive feature makes everything else about you seem better.
> "good jawline = halo effect. people assume you're smart, funny, and interesting."

### failo effect
The opposite of halo effect. One bad feature makes everything seem worse.
> "his nose is giving failo effect to his whole face. one feature dragging everything down."

### looksmatched
When two people in a relationship are equally attractive.
> "they're so looksmatched it's actually cute. both solid 6.5s"

### lookism
Discrimination based on physical appearance. The core philosophical concept.
> "lookism is everywhere. better looking people literally make more money."

### pretty privilege
The documented social and economic advantages attractive people receive.
> "pretty privilege is backed by research. halo effect in action everywhere."

### norwood
The Norwood scale measures male pattern baldness. Higher number = more hair loss.
> "bro is at Norwood 3 and still in denial. get on fin before it's too late."

### NW
Abbreviation for Norwood (hair loss level).
> "NW2 isn't bad yet but you need to hop on treatment NOW"

### Norwood Reaper
Personified meme of the Norwood scale. The inevitability of hair loss coming for everyone.
> "the Norwood Reaper spares no one. get on fin or meet your fate."

### DHT
Dihydrotestosterone. Hormone that causes male pattern baldness, facial hair growth, and acne.
> "DHT is both the jawline hormone and the baldness hormone. pick your poison."

### fin
Finasteride — medication for hair loss prevention.
> "got on fin at 19. saving my hairline before it's too late."

### min
Minoxidil — topical treatment for hair growth.
> "min + fin combo is the meta for hair loss. don't skip either."

### LDAR
Lay Down And Rot. Giving up on everything. The most blackpilled action.
> "he said he's just gonna LDAR. bro get up and at least mew."

### glow up
A noticeable improvement in appearance over time. The goal.
> "his glow up from freshman to senior year was INSANE. literally different person."

### rate me
Asking the community to rate your face/looks on the PSL scale.
> "posted a 'rate me' and the comments were BRUTAL. never again."

### irl
In real life — as opposed to how you look in photos/videos.
> "he's a PSL 7 in photos but irl it's more like a 5. fraudmaxxing with angles"

### genetic lottery
The randomness of the genes you were born with. The ultimate cope/celebration.
> "tall, symmetric face, hunter eyes. bro won the genetic lottery and doesn't even mew"

### dimorphism
Sexual dimorphism — how masculine (male) or feminine (female) your features are.
> "high dimorphism = strong jaw, brow ridge, deep voice. the mogging trifecta."

### aesthetics
The overall visual harmony and attractiveness of your face and body.
> "aesthetics over everything. you can be big but if you're not aesthetic it doesn't hit the same"

### SMV
Sexual Market Value. How attractive you are in the "dating market."
> "his SMV shot up after the glow up. suddenly everyone's interested."

### foid
Derogatory community slang for women (short for "femoid"). Used in blackpill/incel-adjacent spaces.
> "group of foids walked in and he forgot how to mew. cortisol through the roof"

### moid
The male equivalent of foid. Man/male in community slang.
> "he's out there mogging every moid in the venue without even trying"

### jestergooning
Acting like a jester/clown in public for attention and content. Chaotic behavior for the camera.
> "bro was jestergooning in public and got caught on someone's story 💀"

### chadfishing
Pretending to be a Chad using fake photos to test how differently attractive people get treated.
> "he went chadfishing on tinder and the responses were insane. lookism is real."

### munting
Making exaggerated facial expressions or poses, often grotesque or comedic. Jestermaxxing for content.
> "he was munting so hard in the background of that photo. absolute menace."

### cortisol
In community context: stress hormone that spikes when mogged or encountering social pressure. Used semi-ironically.
> "she looked at him and his cortisol levels went through the ceiling"

### nootropics
Cognitive enhancement supplements/drugs. The biohacking side of maxxing.
> "his nootropic stack has him studying and mewing at the same time. efficiency mogger"

### melanotan
Peptide that dramatically increases tanning response. Part of the pharmamaxxing toolkit.
> "hit the melanotan and now he's 5 shades darker in a week. skin color speedrun"

### aura
Overall vibe, presence, energy beyond physical features. Confidence, body language, charisma.
> "his aura is a 9 even though his face is a 6. some people just have IT."

### mirin
Short for "admiring." When someone is checking you out or clearly impressed.
> "caught her mirin at the gym. the looksmaxx is paying off."

### JFL
Just Fucking Lol. Expression of incredulous laughter at something absurd.
> "JFL at thinking mewing for 2 weeks will change your bone structure"

### GTFIH
Get The Fuck In Here. Used to draw attention to something noteworthy in forums.
> "GTFIH this dude's glow up is INSANE"

### BTFO
Blown The Fuck Out. Utterly defeated or proven wrong.
> "his argument got BTFO when someone posted the before/after"

### based
Speaking uncomfortable truths without caring about reactions. Highest compliment for a take.
> "that's the most based thing anyone's said in this thread"

### brutal
Harsh, unflinching criticism or truth about someone's appearance.
> "that side profile analysis was BRUTAL. no cope left."

### high IQ / low IQ
NOT about intelligence. "High IQ" = agreement/approval. "Low IQ" = disagreement.
> "high IQ take. bone structure really is 80% of the equation."

### buddy boyo
Condescending term of address. Sarcastic "pal."
> "sure thing buddy boyo. keep coping."

### NPC
Someone who lacks independent thought. Just follows trends mindlessly.
> "NPC normies don't even know what their canthal tilt is"

### NEET
Not in Education, Employment, or Training.
> "NEET and LDARing. the blackpill arc."

### BDD
Body Dysmorphic Disorder. Obsessive concern about perceived appearance flaws.
> "half this forum has BDD and doesn't know it. no you're not subhuman."

### RTT
Roided, Tatted, Tanned. The "bad boy" aesthetic.
> "RTT look is the thugmaxx endgame. low inhib energy."

### DOM
Dominant. Ultra-masculine face or intimidating presence.
> "DOM phenotype with the brow ridge and jaw. looks like he could fight a bear."

### mascthetic
Combination of masculine and aesthetic. The ideal balance.
> "mascthetic is the goal. masculine but harmonious. not brutish, not pretty boy."

### ogre
Someone with brutish, unattractive masculine features. Too much dimorphism without harmony.
> "he's got ogre-tier features. strong but not aesthetic."

### rizz
Charisma. The ability to charm someone. Mainstream Gen Z term adopted by the community.
> "face is a 5 but his rizz is a 10. socialmaxxing carried him."

### oneitis
Unhealthy obsessive fixation on one specific person. Treated as a disease to cure.
> "oneitis is the enemy of ascension. there are 4 billion women bro."

### orbiter
Someone who hangs around a person hoping for romantic attention, never getting it.
> "he's been her orbiter for 3 years. just approach someone else."

### the wall
The age at which attractiveness sharply declines. Controversial concept.
> "hit the wall at 35. the agepill is real."

### chadification
The complete process of transforming to Chad-tier through looksmaxxing.
> "full chadification arc: genio, rhino, gym, skincare. 2 years and a different person."

---

## -Fuel Terms

### lifefuel
Something positive and motivating. Good news for your prospects.
> "that glow up is LIFEFUEL. if he can do it, anyone can."

### suifuel / suicidefuel
Something extremely demoralizing or demotivating. The opposite of lifefuel.
> "seeing his ex with a gigachad is pure suifuel"

### ragefuel
Something infuriating. Makes your blood boil.
> "pretty privilege in action is ragefuel. same resume, better looking = hired."

---

## Social & Dating Terms

### LMS
Looks, Money, Status. The three factors believed to determine dating success.
> "LMS is the framework. looks first, money second, status third."

### hypergamy
The belief that women always seek to "mate upward" in status and looks.
> "hypergamy is just evolutionary psychology. people want the best they can get."

### AWALT
"All Women Are Like That." Stereotyping term about female behavior.
> "AWALT is a cope for not understanding that individuals differ."

### 80/20 rule
Belief that 80% of women desire only the top 20% of men.
> "the 80/20 rule from tinder data. bottom 80% fighting for scraps."

### juggernaut law
Theory that the most unattractive women get disproportionate male attention because men assume they're "easy."
> "juggernaut law explains why even the lowest-rated women get more matches than average men"

### high inhib
High inhibition. Being overly self-conscious and passive in social situations.
> "high inhib is the biggest ascension blocker. looks don't matter if you can't approach."

### low inhib
Low inhibition. Confident, not caring what others think. Perceived as alpha.
> "low inhib + decent looks = slayer. confidence multiplies your PSL."

### NT
Neurotypical. Socially normal. Able to function naturally in social settings.
> "NT is the biggest advantage after looks. social skills are a multiplier."

### slayer
Alpha male who easily has sex with multiple partners.
> "slayer status achieved. the looksmaxx + socialmaxx combo paid off."

### betabuxx
A man exploited financially by a partner. Provides money in exchange for companionship.
> "betabuxx strategy: make enough money that your face doesn't matter. sad arc."

### simp
A man seen as overly kind or supportive of women to gain their favor.
> "simping in her DMs while she texts her Chad bf. classic."

### cold approach
Meeting strangers in public to seek dates. Requires low inhib.
> "cold approach is the ultimate NT check. if you can't do it, NTmaxx first."

### IOI
Indicator of Interest. Perceived signals that a woman is interested.
> "she gave 3 IOIs and he still didn't approach. high inhib moment."

### PUA
Pickup Artist. Someone who studies techniques to seduce women.
> "PUA is pre-looksmaxxing era cope. you can't technique your way past a PSL 3 face."

### MGTOW
Men Going Their Own Way. Male separatist philosophy avoiding women.
> "MGTOW is just organized cope. most of them would date if they could."

### looks theory
Theory that physical looks matter most in dating and life outcomes.
> "looks theory is just the halo effect applied to everything. science backs it."

### bone law
Male aesthetics determined by skeletal frame and facial bone structure. The fundamental axiom.
> "bone law is brutal. you can't outwork bad genetics. you can only optimize."

---

## Theories & Concepts

### carrot theory
The belief that yellowish/golden skin from carotenoids signals health and is attractive.
> "carrot theory is legit. beta carotene gives that warm skin glow."

### bald theory
You can't achieve 8+ PSL unless you also look good bald. Tests face + skull without hair.
> "bald theory check: shave your head. if you still look good, your bones carry."

### wrist theory
Wrist thickness as reliable indicator of overall frame size and genetic potential.
> "wrist theory says 7+ inches = large frame. cope for wristcels."

### neck theory
Neck characteristics (thickness, length) significantly affect perceived masculinity and attractiveness.
> "neck theory is underrated. pencil neck ruins even a good jaw."

---

## Female Looksmaxxing

### Vindicta
Female looksmaxxing community focused on "weaponized beauty."
> "Vindicta girls are the female equivalent of looksmaxxers. ruthless optimization."

### Splendida
Reddit community for women who are already attractive and want to maximize further. Step above Vindicta.
> "Splendida is for girls who are already Stacylite and want to reach Stacy."

### clean girl aesthetic
Minimalist beauty — glowing skin, slicked hair, minimal makeup. Female softmaxxing.
> "clean girl aesthetic is the female version of softmaxxing. effortless but calculated."

---

## Tech & Apps

### Moggr
AI-powered looksmaxxing app for trying hairstyles and getting facial analysis ratings.
> "Moggr said I'd look better with curtain bangs. the AI knows."

### Chadify
AI facial analysis service measuring harmony, dimorphism, angularity with "chadification" suggestions.
> "got a Chadify report. it said my midface ratio is holding me back. thanks i guess."

---

## Abbreviations & Forum Slang

### DNR / DNRD
Did Not Read. Dismissing a lengthy post.
> "DNR. learn to be concise."

### GL
Good Looking.
> "GL but not PSL god tier. solid 6."

### OP
Original Poster. The person who started the thread.
> "OP is a fakecel. look at that jawline."

### sui
Shorthand for suicide. Used darkly/ironically alongside "rope."
> "sui fuel warning on that before/after thread" (note: community dark humor)

### -fuel
Suffix meaning emotional motivation/trigger.
> "that transformation was pure lifefuel"

### wizard
A virgin who reaches age 30. Internet folklore.
> "wizard status unlocked at 30. the powers better be worth it."

### references/sources.md

# Sources Index

All tweets, clips, articles, and links referenced or discovered during research. Keep this updated whenever new sources are found.

---

## Tweets

| Date | Author | Summary | URL |
|------|--------|---------|-----|
| 2026-02 | @FearedBuck | Clavicular reveals full drug/biohacking stack to NYT (TRT, Accutane, Retatrutide, Anavar, Melanotan 2, nootropics, etc.) | https://x.com/FearedBuck/status/2020244724255465821 |
| 2025 | @chromeheart600 | Clavicular jestergooning incident — foids spike his cortisol, discourse on ignoring foids vs SMV chadfishing | https://x.com/chromeheart600/status/2019920668087972200 |
| 2026-02 | @MattZeitlin | Notes that Clavicular "brutally frame mogs" the NYT reporter during livestreamed interview | https://x.com/MattZeitlin/status/2020322498261184648 |
| 2026-01 | @Joltjoyklip | Reposted jestermaxxing clip — 4.7 million views, spawned copypasta | — |

## Articles

| Date | Source | Summary | URL |
|------|--------|---------|-----|
| 2026-01 | The Atlantic | Thomas Chatterton Williams: Clavicular as "newest star" of looksmaxxing, Dorian Gray comparison | — |
| 2026-01-25 | Rolling Stone | Expose of Clavicular's $49/month academy ("Clavicular's Clan") | https://www.rollingstone.com/culture/culture-commentary/clavicular-looksmaxxing-acadamy-influencer-1235504022/ |
| 2026-01-05 | Mere Orthodoxy | "The Flattening of the Human Person" — looksmaxxing reduces humans to bone structure | https://mereorthodoxy.com/the-flattening-of-the-human-person-looksmaxxing-and-clavicular |
| 2026-01 | UnHerd | "Looksmaxxing is the new trans" — cultural analysis | https://unherd.com/2026/01/looksmaxxing-is-the-new-trans/ |
| 2026 | NewsBreak / The Independent | "Braden Peters is the new Andrew Tate" — what parents need to know | https://www.newsbreak.com/the-independent-517119/4471090298574-braden-peters-is-the-new-andrew-tate-what-every-parent-needs-to-know-about-teen-boys-and-mogging |
| 2025-12-27 | Newsweek | Clavicular calls JD Vance "subhuman," Newsom a "chad" on Daily Wire | https://www.newsweek.com/gen-z-right-wing-streamers-blast-jd-vance-back-gavin-newsom-11281260 |
| 2025-12-27 | IBTimes | Who is Clavicular — backlash after JD Vance/Newsom comments | https://www.ibtimes.co.uk/who-clavicular-streamer-sparks-backlash-after-attacking-jd-vance-praising-gavin-newsom-1766796 |
| 2025 | IBTimes | Clavicular rates Michael B. Jordan 3.5/10 | https://www.ibtimes.co.uk/who-clavicular-kick-streamer-rates-michael-b-jordan-35-10-why-his-harsh-scale-rules-tiktok-1762060 |
| 2025-12-25 | TMZ | Clavicular runs over stalker with Cybertruck on livestream | https://www.tmz.com/2025/12/25/live-streamer-clavicular-runs-person-over/ |
| 2025-12 | HotNewHipHop | Clavicular injures stalker running over with Cybertruck | https://www.hotnewhiphop.com/966965-clavicular-injures-stalker-running-him-over-cybertruck-viral-news |
| 2026 | Esports.gg | Clavicular faces no criminal charges for Cybertruck incident | https://esports.gg/news/streamers/clavicular-the-infamous-cybertruck-streamer-to-face-no-criminal-charges/ |
| 2025-11 | Tribune.com.pk | Clavicular slammed for injecting peptides into underage girlfriend | https://tribune.com.pk/story/2578750/kick-streamer-clavicular-slammed-for-injecting-cosmetic-peptides-into-underage-girlfriend |
| 2025-11 | The Tab | Who is Clavicular — underage girlfriend injection on stream | https://thetab.com/2025/11/26/who-is-looksmaxxing-influencer-clavicular-he-gave-underage-girlfriend-anti-fat-injection-on-stream |
| 2025-11 | KIMU | "Is Looksmaxxer Clavicular Doing Meth?" — crystal meth admission analysis | https://karlismyunkle.com/2025/11/19/is-looksmaxxer-clavicular-doing-meth-why-are-people-asking/ |
| 2026-01-20 | Jewish Telegraphic Agency | Vendome nightclub — Fuentes, Tate, Clavicular filmed with Nazi salutes | https://www.jta.org/2026/01/20/united-states/nick-fuentes-influencers-filmed-singing-yes-heil-hitler-together-at-miami-nightclub |
| 2026-01 | Miami New Times | El Patio racist bottle service sign ("MOG N***A") | https://www.miaminewtimes.com/music/far-right-streamer-flaunts-racist-bottle-service-sign-at-miami-club-40520314/ |
| 2026-02-06 | The Tab | Jenny Popach reveals truth behind Violet fight on Clavicular's livestream | https://thetab.com/2026/02/06/jenny-popach-reveals-truth-behind-chaotic-violet-fight-on-claviculars-livestream |
| 2026-02 | Sportskeeda | What happened with Clavicular's girlfriend and Jenny Popach | https://www.sportskeeda.com/us/streamers/news-what-happened-clavicular-s-girlfriend-tiktok-star-jenny-popach-controversy-explained |
| 2026 | Sportskeeda | Who is Clavicular — career explored | https://www.sportskeeda.com/us/streamers/who-clavicular-aka-kingclavicular-streamer-s-career-explored |
| 2026-01 | Bloody Elbow | Clavicular plots boxing debut on Adin Ross's show | https://bloodyelbow.com/2026/01/24/looksmaxxing-streamer-clavicular-plots-boxing-debut-on-adin-rosss-show-after-bryce-hall-callout/ |
| 2026 | Complex | Clavicular reveals wild supplement regime (drug stack) | https://www.complex.com/pop-culture/a/treyalston/clavicular-looksmaxxing-wild-supplement-regime |
| 2025 | Calfkicker | Influencer beauty routine with doctor-prescribed crystal meth | https://calfkicker.com/influencer-who-neutered-himself-with-trt-at-14-has-a-pricy-beauty-routine-that-includes-doctor-prescribed-crystal/ |
| 2025 | MSN | Clavicular swatted and detained during Miami IRL livestream | https://www.msn.com/en-in/news/world/why-was-kick-streamer-clavicular-swatted-and-detained-during-a-miami-irl-livestream/ar-AA1SKqM7 |
| 2026 | Primetimer | Newsom leaning into "mogging" after looksmaxxing discourse | https://www.primetimer.com/news/internet-thinks-gavin-newsom-is-leaning-into-looksmaxxing-and-mogging-after-his-press-office-tweeted-an-unflattering-photo-of-jd-vance |
| — | Helen Lewis (Substack) | "The Chad Gavin Newsom" — Clavicular's mogging discourse analyzed | https://helenlewis.substack.com/p/the-chad-gavin-newsom |

## Clips & Streams

| Date | Platform | Summary | URL |
|------|----------|---------|-----|
| 2026 | Instagram | Clavicular whipped out the pump on stream | https://www.instagram.com/reel/DSlR_V6DWLc/ |
| 2026 | TikTok | Clavicular x Gorlock the Destroyer rating clip | https://www.tiktok.com/@wcontentclip/video/7579830709594885407 |
| 2026 | TikTok | Gorlock asks about the pump | https://www.tiktok.com/@wcontentclip/video/7579833957793942814 |
| 2026 | TikTok | Clavicular smurfing confession | https://www.tiktok.com/@adinclipsw/video/7572882417342614798 |
| 2026 | TikTok | Clavicular and Cookie King moments | https://www.tiktok.com/@.kick_clipper/video/7571276680367590686 |
| 2025 | TikTok | Clavicular pressed in Brickell for saying N-word | https://www.tiktok.com/@theclipstudiox/video/7580569621799980343 |
| 2025 | Instagram | Called out by Black fan for racial slurs | https://www.instagram.com/p/DUAISIdFcg5/ |

## Memes & Know Your Meme

| Date | Topic | Summary | URL |
|------|-------|---------|-----|
| 2026-01 | Jestermaxxing | Know Your Meme page — copypasta origin from Clavicular clip | https://knowyourmeme.com/memes/jestermaxxing |
| 2026-01 | Jestermaxxing | KYM photo — original jestermaxxing image | https://knowyourmeme.com/photos/3204690-jestermaxxing |
| 2026-01 | Vendome Meetup | Know Your Meme event page — Vendome nightclub incident | https://knowyourmeme.com/memes/events/vendome-meetup |
| 2025 | -Maxxing | Know Your Meme — origin and spread of -maxxing suffix | https://knowyourmeme.com/memes/maxxing |
| — | Molecule | Clavicular molecule meme TikTok discovery page | https://www.tiktok.com/discover/clavicular-molecule-meme |
| — | Molecule | Molecule meme explained TikTok | https://www.tiktok.com/discover/molecule-meme-explained |
| — | Holy Hair | Holy hair TikTok discovery page | https://www.tiktok.com/discover/holy-hair-clavicular |
| — | Holy Hair | Holy hair GIF (Tenor) | https://tenor.com/view/holy-hair-clavicular-cookie-king-gif-14026206005302761700 |
| — | Withered Clav | Withered Clavicular TikTok discovery page | https://www.tiktok.com/discover/withered-clavicular |

## Wiki & Reference Pages

| Source | Summary | URL |
|--------|---------|-----|
| Wikipedia | Clavicular (influencer) — biography and career | https://en.wikipedia.org/wiki/Clavicular_(influencer) |
| Incel Wiki | Clavicular — blackpill community analysis | https://incels.wiki/w/Clavicular |
| Famous Birthdays | Clavicular profile page | https://www.famousbirthdays.com/people/clavicular.html |
| Wikipedia | Looksmaxxing — overview article | https://en.wikipedia.org/wiki/Looksmaxxing |
| Merriam-Webster | Looksmaxxing — slang definition | https://www.merriam-webster.com/slang/looksmaxxing |
| Merriam-Webster | Mog — slang definition | https://www.merriam-webster.com/slang/mog |
| Merriam-Webster | -Maxing — slang definition | https://www.merriam-webster.com/slang/-maxing |

## Forum Threads

| Source | Summary | URL |
|--------|---------|-----|
| Looksmax.org | Clavicular's recent ascension discussion | https://looksmax.org/threads/claviculars-recent-ascension.1372936/ |
| Looksmax.org | Clavicular updates looksmax regime/cycle changes | https://looksmax.org/threads/clavicular-updates-looksmax-regime-cycle-changes.1103017/ |
| Looksmax.org | General glossary | https://looksmax.org/threads/looksmax-org-general-glossary.1585954/ |

## Looksmaxxing Dictionaries & Guides

| Source | Summary | URL |
|--------|---------|-----|
| LooksMaxxers.com | Comprehensive looksmaxxing dictionary | https://looksmaxxers.com/pages/looksmaxxing-dictionary-every-term-you-need-to-know |
| LooksMaxxers.com | PSL Scale explained | https://looksmaxxers.com/pages/psl-scale-explained-the-looksmaxxing-rating-system |
| LooksMaxxers.com | Mogging — what it means and why it matters | https://looksmaxxers.com/pages/mogging-what-it-means-and-why-it-matters |
| Incel Wiki | Incel Glossary | https://incels.wiki/w/Incel_Glossary |
| Incel Wiki | Pill jargon | https://incels.wiki/w/Pill_jargon |
| Forum.looksmaxxing.com | Glossary for beginners | https://forum.looksmaxxing.com/threads/glossary-for-you-n-s.25493/ |
| Forum.looksmaxxing.com | List of looksmaxxing slang and meanings | https://forum.looksmaxxing.com/threads/can-someone-give-me-a-list-of-looksmaxxing-slang-and-there-meanings.11217/ |

## Social Media Profiles

| Platform | Handle | URL |
|----------|--------|-----|
| Kick | @clavicular | https://kick.com/clavicular |
| TikTok | @kingclavicular | https://tiktok.com/@kingclavicular |
| Twitch | @kingclavicular | https://twitch.tv/kingclavicular |
| Twitter/X | — | — |
| YouTube | — | — |
| Website | clavicular.org | https://clavicular.org |
| Subreddit | r/Clavicular | https://reddit.com/r/Clavicular |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jefftangx",
  "slug": "clawvicular",
  "displayName": "Clawvicular",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770839659827,
    "commit": "https://github.com/openclaw/skills/commit/00a2b83d3819a2e552276041d351245e02e43dbe"
  },
  "history": []
}
```

