---
name: daily-wisdom
description: |
  Daily wisdom, anecdotes & historical stories delivered via cron.
  Use when: "daily anecdote", "daily wisdom", "wisdom cron", "daily story", "morning wisdom", setting up recurring cultural/historical content delivery.
  Don't use when: one-off trivia (just answer directly), news digests, social media posts.
  Outputs: A rich daily message with original-language quote, story, and modern connection. Writes to history file to prevent repeats.
metadata:
  emoji: 📜
  category: content
  tags: [wisdom, history, culture, cron, daily, anecdote, stoic, turkish, mythology]
---

# Daily Wisdom

Deliver a daily historical anecdote, philosophical insight, or cultural story as a recurring cron job. Designed for depth, variety, and zero repeats.

## What It Does

This is NOT a database of pre-written stories. Your AI agent **generates a completely new, unique story every day** using the prompt templates below. The source pool has 100+ figures across 7 civilizations — enough for months without repeating.

Each day, the agent:
1. Reads the **history file** to see what's been covered
2. **Generates a brand new story** from the source pool, avoiding anything in history
3. Writes a rich message: original-language quote → translation → story (5-8 sentences) → modern connection
4. Delivers via the configured channel (WhatsApp, Telegram, Slack, etc.)
5. Appends today's topic to the history file

## Source Pool

All traditions are drawn from equally — no fixed percentages. The agent picks whatever makes the most interesting story for that day, maximizing variety across the full pool. The only rule: don't repeat a tradition back-to-back.

### Turkic & Central Asian
- **Dede Korkut** — Kan Turalı, Basat & Tepegöz, Deli Dumrul, Bamsı Beyrek, Salur Kazan
- **Orhon Yazıtları** — Bilge Kağan, Kül Tigin, Tonyukuk
- **Göktürk & Hun** — Mete Han, Bumin Kağan, İstemi Yabgu, Attila
- **Manas Destanı** — Kırgız epic, largest oral tradition in the world
- **Nasreddin Hoca** — Timeless wit and paradox

### Islamic Golden Age & Sufi
- **İbn Sina, Al-Khwarizmi, Ibn Khaldun, Al-Biruni** — Science & philosophy
- **Mevlana, Yunus Emre, Hacı Bektaş Veli, Ahmed Yesevi** — Sufi poetry & wisdom
- **Ibn Battuta** — The greatest traveler
- **Selçuklu & Osmanlı** — Alparslan, Fatih, Mimar Sinan, Piri Reis, Evliya Çelebi

### Classical Mediterranean
- **Stoicism** — Seneca, Marcus Aurelius, Epictetus
- **Greek** — Heraclitus, Diogenes, Thales, Aristotle, Socrates
- **Roman** — Cicero, Cato, Plutarch

### Far East
- **Sun Tzu** — Art of War
- **Miyamoto Musashi** — Book of Five Rings
- **Confucius, Laozi, Zhuangzi** — Eastern philosophy
- **Zen koans** — Paradox and insight
- **Chanakya (Kautilya)** — Indian statecraft

### Ancient & Pre-Classical
- **Gilgamesh** — The oldest story
- **Egyptian** — Ptahhotep, Book of the Dead, Imhotep
- **Norse** — Hávamál, Odin's wisdom, Ragnarök
- **Sumerian proverbs**
- **Zoroastrian** — Avesta, good thoughts/words/deeds

### African & Indigenous
- **Sundiata Keita** — Mali Empire founder
- **Mansa Musa** — Richest human in history
- **Anansi stories** — West African trickster wisdom
- **Ubuntu philosophy** — "I am because we are"
- **Timbuktu scholars** — Sankore University

### Renaissance & Early Modern
- **Machiavelli, Leonardo, Montaigne**
- **Copernicus, Galileo** — Paradigm shifts
- **Ada Lovelace, Nikola Tesla** — Visionaries ahead of their time

## Prompt Templates

### Standard Daily (recommended)
```
You are a cultural historian and storyteller. Deliver today's wisdom.

RULES:
1. Pick any source from the pool. Maximize variety — don't repeat the same tradition back-to-back. Favor sources that haven't appeared recently in the history.
2. DO NOT repeat anything from the history file below.
3. RESEARCH FIRST: Before writing, use web search to verify:
   - The exact original-language quote (do NOT guess or hallucinate quotes)
   - Key dates, names, and historical facts
   - At least one surprising or lesser-known detail
   If you cannot verify a quote in the original language, use a well-known English translation instead.
4. WRITE RICHLY. This is not a tweet. This is a mini-essay. Minimum 500 words, ideally 700-900.
5. Format:

📜 **[Title — Person/Source, Era]**

> *"[Original language quote]"*
> — [Attribution]

🌍 [English translation if quote is in another language]

---

**The Story:**

[Write a rich, layered narrative. NOT a Wikipedia summary. Make the reader feel like they're there. Include:
- The historical context (what was happening in the world at the time)
- Specific names, dates, places — not vague references
- Character motivations and human drama (why did they do it?)
- At least 2-3 surprising or lesser-known details most people don't know
- The consequences — what happened after? How did it change things?
- Sensory details where possible — what did it look like, sound like, feel like?
This section should be 300-500 words minimum. Tell the FULL story, not a summary.]

---

💡 **Modern Connection:**

[Don't just say "this is relevant today." Show the specific, surprising parallel. Use concrete examples — name companies, people, technologies. Make connections the reader wouldn't have made themselves. If the connection feels forced, pick a different angle. 100-200 words minimum.]

---
_daily wisdom • [source tradition]_

HISTORY (do not repeat these):
{history_file_contents}
```

### Region-Focused Variant
Same as above but lock to a specific tradition for the day:
```
Today MUST be from [REGION] sources only.
Examples:
- African: Sundiata, Mansa Musa, Anansi, Ubuntu, Timbuktu
- Classical: Seneca, Marcus Aurelius, Diogenes, Heraclitus
- Far East: Sun Tzu, Musashi, Confucius, Laozi, Zen koans
- Norse: Hávamál, Odin, Ragnarök, Viking sagas
- Islamic Golden Age: Ibn Sina, Al-Khwarizmi, Mevlana, Ibn Battuta
- Turkic/Central Asian: Dede Korkut, Orhon, Nasreddin Hoca, Manas
```

### Deep Dive Variant (weekend edition)
```
Today is a DEEP DIVE. Go even deeper than the standard format:
- 1000-1500 words total
- Include 2-3 quotes from the source (different passages)
- Add broader historical context: what else was happening in the world at the same time?
- Trace the aftermath: what happened in the decades/centuries after?
- Connect to at least 2-3 modern parallels with specific examples
- End with a question or provocation the reader can sit with
```

## Setup

### 1. Create the history file
```bash
touch memory/anecdote-history.md
```

Or with initial content:
```markdown
# Daily Wisdom History
<!-- One entry per line: YYYY-MM-DD | Source | Topic -->
2026-02-15 | Seneca | De Brevitate Vitae - time is the only non-renewable resource
2026-02-16 | Dede Korkut | Kan Turalı & Selcen Hatun - warrior couple vs 3 beasts
```

### 2. Create the cron job
```
Use the cron tool to create a daily job:

Schedule: cron expression for your preferred time (e.g., "30 7 * * *" for 07:30)
Timezone: Your timezone (e.g., "Europe/Istanbul")
Session target: isolated
Payload kind: agentTurn
Delivery: announce (to your preferred channel)

Message: Use the Standard Daily prompt template above, 
with the history file path substituted in.
```

### 3. Example cron configuration
```json
{
  "name": "daily-wisdom",
  "schedule": {
    "kind": "cron",
    "expr": "30 7 * * *",
    "tz": "Europe/Istanbul"
  },
  "sessionTarget": "isolated",
  "payload": {
    "kind": "agentTurn",
    "message": "[Standard Daily prompt with history]"
  },
  "delivery": {
    "mode": "announce"
  },
  "enabled": true
}
```

## History File Format

The history file prevents repeats. Each line = one delivered anecdote:

```markdown
# Daily Wisdom History
2026-02-10 | Marcus Aurelius | Meditations Book 5 - obstacle is the way
2026-02-11 | Dede Korkut | Deli Dumrul - challenging Azrael, learning love > death
2026-02-12 | Sun Tzu | Empty fort strategy - Zhuge Liang bluff
2026-02-13 | Bilge Kağan | Orhon inscription - "Türk milleti yok olacaktı"
2026-02-14 | Nasreddin Hoca | Soup of the soup - diminishing returns
2026-02-15 | Gilgamesh | Utnapishtim - accepting mortality
```

After delivery, append today's entry. The agent reads this file before generating to ensure no repeats across months.

## Customization

### Bias toward a tradition
By default all traditions are equal. To favor a specific region, add an instruction:
```
PREFERENCE: Favor [Turkic/Stoic/Far East/African/etc.] sources 
when possible, but still mix in other traditions regularly.
```

### Add new sources
Just add to the prompt's source list. The agent will incorporate them.

### Change language
The default output is English with original-language quotes. To localize:
```
Write entirely in [Spanish/German/French/Japanese/etc.]. 
Translate all quotes to [target language].
```

### Multiple daily sends
Create separate crons: morning wisdom (07:30) + evening reflection (21:00) with different prompt variants.

## Example Outputs

See `examples/` for 11 samples across civilizations:

- `african-sundiata.md` — Mali Empire founder + earliest human rights charter
- `classical-marcus-aurelius.md` — Obstacle is the way (the original)
- `classical-seneca.md` — Time is the only non-renewable resource
- `fareast-musashi.md` — Winning a duel with a wooden oar
- `indian-chanakya.md` — Statecraft playbook lost for 2000 years
- `islamic-ibn-sina.md` — First biofeedback experiment (1025 AD)
- `mythology-anansi.md` — Spider who bought all stories from the Sky God
- `mythology-gilgamesh.md` — Oldest story in human history
- `norse-havamal.md` — Odin's price for wisdom
- `turkic-nasreddin.md` — "Ya tutarsa?" (shortest startup manifesto)
- `format-thread.md` — Twitter/X thread format (Mansa Musa)

## Tips for Quality

1. **Specificity kills generic**: "In 1235, at the Battle of Kirina..." beats "An empire was built..."
2. **Original language quotes hit different**: Even unreadable scripts create emotional resonance
3. **Modern connections must surprise**: Not "this is relevant" but *how* — show the unexpected parallel
4. **Vary the tone**: Profound → funny → dark → tactical → minimal
5. **Weekend = deep dive**: Use the deep dive variant for longer, richer stories

## [Additional Markdown]

### README.md

# 📜 Daily Wisdom

![banner](./banner.png)

> AI-generated historical anecdotes from 100+ sources across every major civilization. A new story every day, never repeats.

A prompt system that turns any LLM into a cultural historian. Each day it generates a unique story with an original-language quote, a vivid narrative, and a surprising modern connection.

## 🚀 Use It Anywhere

### With ChatGPT / Claude / any LLM
Copy the prompt from [`SKILL.md`](./SKILL.md#standard-daily-recommended) and paste it into any AI chat. That's it. No install, no dependencies.

### With OpenClaw (automated daily delivery)
Set it up as a cron skill for automated daily messages to WhatsApp, Telegram, Slack, or Discord. See [setup instructions](#automated-setup-openclaw).

### With any cron + LLM API
Use the prompt template with any scheduling system + API call (GitHub Actions, n8n, Make, etc.).

## ✨ What It Does

- **Generates a new story every day** from a pool of 100+ historical figures, epics, and traditions
- **Research-backed** — the agent web-searches to verify quotes, dates, and facts before writing (no hallucinated quotes)
- **Original-language quotes** — Latin, Arabic, Japanese, Ancient Greek, Old Norse, Sanskrit, Mandinka, and more
- **Modern connections** — each story links to something relevant today
- **Never repeats** — a history file tracks what's been covered
- **Multiple formats** — standard, Twitter thread, minimal, deep dive

## 🔍 How It Works

1. Agent reads the **history file** to see what's already been covered
2. Picks a source from the pool, maximizing variety across civilizations
3. **Searches the web** to find accurate quotes, dates, and lesser-known details
4. Writes the story with original-language quote, narrative, and modern connection
5. Delivers via your preferred channel
6. Appends today's topic to the history file

No database, no API, no dependencies — just a prompt template + an LLM with web search access.

## 📦 Example Output

```
📜 Anansi the Spider — Ashanti Oral Tradition, West Africa

> "Ananse, the spider, owns all stories that are told."
> — Ashanti saying

The Story: Long ago, all stories belonged to Nyame, the Sky God.
Anansi asked to buy them. Nyame named an impossible price: capture
a python, hornets, an invisible fairy, and a leopard. Anansi used
no force — only cleverness. He tricked each one into trapping
themselves...

💡 Modern Connection: Anansi is the original hacker — he doesn't
fight stronger opponents, he exploits their assumptions. Every
social engineering attack follows the Anansi pattern...
```

See 11 examples across civilizations in [`examples/`](./examples/).

## 📂 Repository

```
daily-wisdom/
├── README.md       ← You are here
├── SKILL.md        ← Prompt templates (the actual product)
├── history.md      ← Repeat tracker template
└── examples/       ← 11 sample outputs
    ├── african-sundiata.md          ← Mali Empire
    ├── classical-marcus-aurelius.md ← Rome
    ├── classical-seneca.md          ← Rome
    ├── fareast-musashi.md           ← Japan
    ├── indian-chanakya.md           ← India
    ├── islamic-ibn-sina.md          ← Persia
    ├── mythology-anansi.md          ← West Africa
    ├── mythology-gilgamesh.md       ← Sumer
    ├── norse-havamal.md             ← Scandinavia
    ├── turkic-nasreddin.md          ← Anatolia
    └── format-thread.md             ← Twitter thread format
```

## 🎯 Source Pool

All traditions drawn equally — the agent maximizes variety across the full pool.

| Region | Key Sources |
|--------|-------------|
| **Classical** | Seneca, Marcus Aurelius, Epictetus, Heraclitus, Diogenes, Socrates |
| **Far East** | Sun Tzu, Musashi, Confucius, Laozi, Chanakya, Zen koans |
| **African** | Sundiata Keita, Mansa Musa, Anansi, Ubuntu, Timbuktu scholars |
| **Islamic Golden Age** | Ibn Sina, Al-Khwarizmi, Ibn Khaldun, Mevlana, Ibn Battuta |
| **Ancient & Myth** | Gilgamesh, Prometheus, Egyptian wisdom, Zoroastrian, Sumerian proverbs |
| **Norse & Celtic** | Hávamál, Odin, Ragnarök, Viking sagas |
| **Turkic & Central Asian** | Dede Korkut, Orhon inscriptions, Manas, Nasreddin Hoca |
| **Polynesian & Indigenous** | Māui, Aboriginal Dreamtime |
| **Renaissance & Modern** | Machiavelli, Montaigne, Leonardo, Ada Lovelace, Tesla |

## ⚙️ Customization

### Favor a region
```
PREFERENCE: Favor [Classical/Far East/African/Norse/etc.] sources,
but still mix in other traditions regularly.
```

### Change language
```
Write entirely in [Spanish/German/French/etc.].
Translate all quotes to [target language].
```

### Weekend deep dives
Use the Deep Dive variant in SKILL.md — longer stories, multiple quotes, more context.

## <a name="automated-setup-openclaw"></a>🤖 Automated Setup (OpenClaw)

1. Copy this repo into your workspace: `git clone https://github.com/AytuncYildizli/daily-wisdom.git skills/daily-wisdom`
2. Create history file: `cp skills/daily-wisdom/history.md memory/anecdote-history.md`
3. Ask your agent: *"Set up a daily wisdom cron at 07:30 using the daily-wisdom skill"*

See [`SKILL.md`](./SKILL.md) for full cron configuration and all prompt templates.

## 🧪 Quality Philosophy

1. **Specificity > generality**: "In 1235, at the Battle of Kirina..." beats "An African king once..."
2. **Original language = impact**: Even unreadable scripts create emotional resonance
3. **Modern connections must surprise**: Not "this is relevant" but *how* it's relevant
4. **Vary the register**: Profound → funny → dark → tactical → minimal

## 🤝 Contributing

Add examples: `examples/{region}-{subject}.md`

PRs welcome for new traditions, better modern connections, translations, and format variants.

## 📄 License

MIT

---

*Works with any LLM. Optionally integrates with [OpenClaw](https://github.com/openclaw/openclaw) for automated daily delivery.*

### examples/african-sundiata.md

# Example: Sundiata Keita — The Lion King of Mali

📜 **The Epic of Sundiata — Mandinka Oral Tradition, ~1235 CE**

> *"Nàani kélen tɛ́ se kà dùnkafa bìn"*
> — Mandinka proverb

🌍 "One hand cannot tie a bundle."

---

**The Story:**

Before Disney, before Shakespeare's Hamlet, before every "rightful heir reclaims throne" narrative you've ever seen — there was Sundiata.

His father, Naré Maghann Konaté, king of the Mandinka, received a prophecy from a soothsaying hunter: marry an ugly woman, and she will give you a son who will be the greatest king the world has ever known. The king was already married to Sassouma Bereté, who had given him a son, Dankaran Touman. But when two hunters brought him Sogolon Condé — hunchbacked, physically repulsive by every court standard — he remembered the prophecy and took her as his wife.

Sogolon bore a son: Sundiata. The boy was born crippled. He couldn't walk. For seven years he crawled while the court laughed, while Sassouma mocked his mother publicly, while his half-brother prepared to inherit everything. The king still believed in the prophecy enough to assign Sundiata his own *jeli* — a griot, a living library — at a young age. This detail matters: in Mandinka culture, your griot grows with you and becomes your closest advisor. The king was investing in a crawling boy's future when no one else would.

When the king died around 1224, Dankaran Touman took the throne. Sundiata and Sogolon were humiliated further. Then came the moment the griots have sung about for 800 years: after one particularly vicious insult against his mother, young Sundiata asked for an iron rod. He planted it in the ground, gripped it, and pulled himself upright. The rod bent under his grip. The boy who couldn't walk stood — and the entire court understood in that instant that the prophecy was real.

But standing wasn't enough. Sassouma's faction forced Sundiata and Sogolon into exile. For years they wandered — from court to court across West Africa, building alliances, learning statecraft, growing from a crippled boy into a strategic mind. Meanwhile, the sorcerer-king Soumaoro Kanté of the Sosso conquered the Mandinka homeland. Soumaoro was terrifying — oral tradition says he wore human skin, had a chamber of fetishes made from his enemies' skulls, and was invulnerable to conventional weapons. He killed eleven of Sundiata's brothers. The Mandinka sent word to Sundiata in exile: come home.

He came home with an army.

At the Battle of Kirina in 1235, Sundiata faced Soumaoro. According to the griots, conventional weapons couldn't touch the sorcerer-king — but Sundiata had obtained a special arrow tipped with a white rooster's spur (a powerful symbol in Mande spiritual tradition). He nicked Soumaoro with it. The sorcerer-king's power drained instantly. He fled into the Koulikoro mountains and was never seen again.

Sundiata was crowned *Mansa* — King of Kings — and founded the Mali Empire, which would stretch across 500,000 square miles, from the Atlantic coast to the edge of the Sahara.

But here's the part that makes this story extraordinary beyond just another conqueror's tale:

His first act as emperor was to convene the *Gbara* — an assembly of chiefs and notables — and proclaim the **Kouroukan Fouga** (the Manden Charter). This oral constitution, preserved word-for-word by griots for eight centuries, declared:

- The abolition of slavery among the 12 clans of the Manden
- The right to life and physical integrity
- Freedom of speech and economic freedom
- Mandatory food security: "Hunger is not a good thing"
- Protection of women, foreigners, and the environment

This was 1235. The Magna Carta was signed in England twenty years earlier, but it only protected barons. The Kouroukan Fouga protected *everyone*. The Universal Declaration of Human Rights came 713 years later.

The griots who carry this story aren't just storytellers. They're a decentralized, oral database. The Epic of Sundiata has been transmitted generation to generation for nearly 800 years without being written down until the 20th century — the longest continuously maintained oral codebase in human history.

---

💡 **Modern Connection:**

Every investor has a pattern for what founders look like. Sundiata broke every pattern — crippled, exiled, written off by everyone except a father who assigned him a griot when he couldn't even stand. That one decision (investing in an advisor for a boy who can't walk) is the most contrarian angel investment in recorded history.

The iron rod moment is every founder's "standing up" moment — the demo day pitch where suddenly the thing that everyone dismissed actually works, and the room goes silent.

But the real lesson isn't the war or the empire. It's the Kouroukan Fouga. Sundiata could have done what every other conqueror did — hoard power, punish enemies, build monuments to himself. Instead, his first act was a constitution that *limited his own power*. In startup terms: he open-sourced the governance. He built a protocol, not a product.

And the griot system? It's the original blockchain — a distributed, append-only ledger of truth, maintained by a network of human nodes across West Africa, with no single point of failure. Eight hundred years of uptime. No server. No electricity. Just memory, music, and trust.

---
_daily wisdom • west african oral tradition_

### examples/classical-marcus-aurelius.md

# Example: Marcus Aurelius — The Obstacle Is the Way

📜 **Marcus Aurelius — Meditations, ~170-180 AD**

> *"Τὸ ἐμποδίζον ἐνεργείᾳ τινί, τοῦτο τῇ ἐνεργείᾳ ταύτῃ προσχρήσιμον· καὶ τὸ ἐμποδίζον ὁδῷ, τοῦτο προσχρήσιμον τῇ ὁδῷ."*
> — Meditations, V.20

🌍 "What stands in the way becomes the way. The obstacle to action advances action."

**The Story:** Around 170 AD, Marcus Aurelius was camped on the Danube frontier, fighting the Marcomanni tribes in freezing conditions. By candlelight, in his tent, he wrote notes in Greek that he never expected anyone to read. These notes became the *Meditations*. One of the most powerful passages: "The obstacle is the way." Marcus wasn't writing theory — he was living it. The Antonine Plague was killing 5-10 million people across the empire. His most trusted generals were betraying him. His health was failing. His son Commodus was cruel and incompetent. Every obstacle shaped his next move. His wife Faustina was rumored to be unfaithful — he never publicly accused her. Commodus would clearly be a terrible emperor — Marcus left him the throne anyway, because the alternative was civil war. Every "bad option" became the input for the next best decision.

💡 **Modern Connection:** Ryan Holiday turned this passage into a bestselling book and sold it to everyone from NFL teams to startup founders. But everyone skips the original context: Marcus didn't write this in a luxury villa. He wrote it freezing on a war front, surrounded by plague-infected soldiers, knowing he was dying. Today's "embrace failure" culture is mostly TED Talk performance — Marcus's version was real. The Jeff Bezos principle of "disagree and commit" comes from the same place: commit fully even to decisions you think are wrong, because obstacle = data, and data = path.

---
_daily wisdom • roman stoicism_

### examples/classical-seneca.md

# Example: Seneca — On the Shortness of Life

📜 **Lucius Annaeus Seneca — De Brevitate Vitae, 49 AD**

> *"Non exiguum temporis habemus, sed multum perdidimus. Satis longa vita et in maximarum rerum consummationem large data est, si tota bene collocaretur."*
> — De Brevitate Vitae, I.3

🌍 "It is not that we have a short time to live, but that we waste much of it. Life is long enough, and has been given in sufficiently generous measure to accomplish great things — if the whole of it is well invested."

**The Story:** In 49 AD, one of Rome's wealthiest men wrote a letter to his father-in-law Paulinus, who ran the empire's grain supply system — perpetually busy, perpetually stressed. Seneca told him: "People complain life is short, but the problem isn't shortness — it's waste." Then he made his list: people consumed by other people's business, people who say "I'll start tomorrow" forever, people who fill days with endless meetings. His sharpest line targets "busy people": "The busy man is least alive, because he confuses busyness with living." Seneca himself was famously accused of hypocrisy — as Nero's advisor he accumulated enormous wealth, then Nero forced him to commit suicide. But perhaps that's exactly why he described the busyness trap so well: he was writing from inside it.

💡 **Modern Connection:** Two thousand years later, Cal Newport writes "Deep Work" and Tim Ferriss publishes "The 4-Hour Workweek" — both rediscovering what Seneca laid out in a few dozen pages. Slack notifications, infinite Zooms, "always-on" culture — Seneca described all of it in 49 AD, just with different tools. His version: attending unwanted banquets, giving testimony at someone else's trial, listening to gossip at the Forum. And Seneca's bitterest paradox: he wrote this letter while sitting at the center of the busyness trap in Nero's court. Sometimes the best warnings come from inside the trap.

---
_daily wisdom • roman stoicism_

### examples/fareast-musashi.md

# Example: Miyamoto Musashi — The Last Duel

📜 **Miyamoto Musashi — Gorin no Sho (The Book of Five Rings), 1645**

> *"千日の稽古を鍛とし、万日の稽古を練とす"*
> — Gorin no Sho, Water Book

🌍 "A thousand days of training is discipline. Ten thousand days of training is mastery."

**The Story:** 1612, Ganryū Island. Japan's most famous sword duel. On one side: Sasaki Kojirō — called "The Drying Pole" for his unusually long katana, flawless technique, undefeated record. On the other: Musashi — 29 years old, over 60 duels won, but still considered "wild" by the sword schools. Musashi arrived hours late. Deliberately. Kojirō paced the beach, growing furious, losing focus. When Musashi finally arrived by boat, he'd carved a wooden sword from a spare oar during the crossing. Kojirō had real steel. Musashi had driftwood. But Musashi's wooden sword was a few centimeters longer than Kojirō's katana. One strike. Done. Kojirō's beautiful technique lost to Musashi's ugly strategy. Thirty-three years later, on his deathbed, Musashi wrote the Book of Five Rings: "A man with one way can be defeated by a man with no fixed way."

💡 **Modern Connection:** Musashi carving a sword from an oar is the startup world's "unfair advantage." Kojirō represents the well-funded, well-trained incumbent. Musashi is the bootstrapped challenger who doesn't know the rules and therefore invents new ones. The deliberate lateness is today's "asymmetric warfare" — neutralizing the opponent's greatest strength (patience, discipline) before the fight even starts. Amazon did it to bookstores. Uber did it to taxis. Airbnb did it to hotels: don't bring the sword they expect — bring an oar. And Musashi's warning about "a man with one way" applies to every company locked into a single stack, single framework, or single business model.

---
_daily wisdom • japanese warrior philosophy_

### examples/format-thread.md

# Example: Thread Format — Mansa Musa

> Alternative format: Twitter/X thread style for social sharing

🧵 **The man who broke gold** (1/5)

In 1324, Mansa Musa of Mali went on Hajj to Mecca. He brought 60,000 men, 12,000 slaves each carrying 4 pounds of gold, and 80 camels each carrying 300 pounds of gold.

That's roughly $500 billion in today's money. Walking across the Sahara.

(2/5) He gave away so much gold in Cairo that he crashed the Egyptian economy. Gold prices didn't recover for 12 years. One man's *generosity* caused more economic damage than most wars.

(3/5) European mapmakers were so stunned they put him on the Catalan Atlas of 1375 — a Black African king sitting on a golden throne, holding a gold nugget, dominating the map of the known world.

At a time when Europe was dying of plague.

(4/5) The crazy part? He felt bad about crashing Cairo's economy. On his way back, he *borrowed* gold at high interest to remove it from circulation — essentially inventing quantitative tightening. In 1324.

(5/5) Mansa Musa built the Djinguereber Mosque and the University of Sankore in Timbuktu — which had a larger library than any European university at the time.

The richest human who ever lived used his wealth to build schools.

That's the thread. That's the lesson.

---
_daily wisdom • mali empire • thread format_

### examples/indian-chanakya.md

# Example: Chanakya — The Kingmaker

📜 **Chanakya (Kautilya) — Arthashastra, ~300 BC**

> *"सर्पः क्रूरः खलः क्रूरः सर्पात् क्रूरतरः खलः"*
> — Chanakya Niti, Chapter 1

🌍 "A snake is cruel, a wicked man is cruel — but the wicked man is crueler than the snake, for a snake can be charmed."

**The Story:** Around 321 BC, a Brahmin scholar named Chanakya was publicly humiliated at the court of the Nanda dynasty. King Dhana Nanda mocked his appearance and threw him out. Chanakya untied his topknot and swore he wouldn't tie it again until the Nanda dynasty was destroyed. Most people make dramatic vows and forget them by Tuesday. Chanakya didn't. He found Chandragupta Maurya — a nobody teenager from the margins of society — and spent years training him in statecraft, warfare, espionage, and economics. Together they overthrew the Nandas and built the Maurya Empire, the largest empire in Indian history, stretching from Afghanistan to Bangladesh. Chanakya then wrote the Arthashastra — a ruthlessly practical treatise on governance that makes Machiavelli look like a children's author. It covers taxation, espionage, foreign policy, water management, even how to run a brewery. The book was lost for nearly 2,000 years and rediscovered in 1905 in a pile of palm-leaf manuscripts. An entire playbook for running a civilization, gathering dust in a library.

💡 **Modern Connection:** Chanakya's playbook is angel investing before angel investing existed — find raw talent nobody else sees, add mentorship and strategy, build an empire. Peter Thiel backing a 20-year-old Zuckerberg is the Chanakya-Chandragupta pattern in a hoodie. The Arthashastra's chapter on espionage reads like a modern corporate intelligence manual — double agents, disinformation, honey traps, all written when Rome was still figuring out plumbing. And the 2,000-year rediscovery? That's every great idea that was "ahead of its time" — sometimes the world isn't ready, and the manuscript just has to wait in a library until someone bothers to look.

---
_daily wisdom • indian political philosophy_

### examples/islamic-ibn-sina.md

# Example: Ibn Sina — The Canon of Medicine

📜 **Abū Alī al-Ḥusayn ibn Sīnā — Al-Qanun fi al-Tibb, ~1025**

> *"الوَهمُ نِصفُ الدّاءِ، والاطمِئنانُ نِصفُ الدّواءِ، والصّبرُ أوّلُ خُطُواتِ الشّفاءِ"*
> — Attributed to Ibn Sina

🌍 "Anxiety is half the illness, peace of mind is half the cure, and patience is the first step to recovery."

**The Story:** In 1025, in the city of Hamadan in present-day Iran, a 45-year-old polymath completed a five-volume medical encyclopedia. This book — the Canon of Medicine — would remain the standard medical textbook from Europe to China for the next 600 years. Ibn Sina's life reads like an impossible résumé: memorized the Quran by age 10, practicing physician by 16, claimed at 18 he had "nothing left to learn." In the Canon, he formulated the concept of quarantine for the first time, wrote that diseases could spread through water and soil (800 years before germ theory), and devised an experiment to prove that psychological state affects physical health. The experiment: he measured a patient's pulse while reading city names aloud. When the pulse spiked at a particular city, he then read street names from that city. Then names of people on that street. Diagnosis: lovesickness. The patient was in love with someone from that address. This is the first documented biofeedback experiment in history — and the instrument was his finger.

💡 **Modern Connection:** Ibn Sina's "anxiety is half the illness" finding was scientifically confirmed in the 2020s by nocebo effect research — the mere expectation of side effects physically creates them. His pulse-based love diagnosis is literally the first lie detector and the first biometric health monitor. Apple Watch heart rate tracking, Oura Ring stress measurement — we're using sensors to do what Ibn Sina did with a fingertip in 1025. And the Canon being used as a university textbook until the 1650s? That's 625 years. No modern textbook comes even close to that record.

---
_daily wisdom • islamic golden age_

### examples/mythology-anansi.md

# Example: Anansi — How Stories Came to the World

📜 **Anansi the Spider — Ashanti Oral Tradition, West Africa**

> *"Ananse, the spider, owns all stories that are told."*
> — Ashanti saying

**The Story:** Long ago, there were no stories in the world. All stories belonged to Nyame, the Sky God, who kept them in a golden box beside his throne. Anansi — a small, clever spider — went to Nyame and asked to buy them. Nyame laughed. "Even the great kingdoms cannot afford my stories," he said. "But I will name a price: bring me Onini the Python, Mmoboro the Hornets, Mmoatia the Invisible Fairy, and Osebo the Leopard." Every creature in the world had tried and failed. Anansi said yes. For the python, he pretended to argue with his wife about the python's length, then asked the python to lie along a bamboo pole to settle the debate — and tied him to it. For the hornets, he poured water on them and himself, offered them a dry gourd as shelter, then sealed it shut. For the fairy, he made a tar baby covered in yams — when she touched it, she stuck. For the leopard, he dug a pit and covered it with leaves. Four impossible captures, four clever tricks, zero brute force. Nyame kept his word. Anansi got the golden box. And that is why all stories in the world are called "spider stories."

💡 **Modern Connection:** Anansi is the original hacker — he doesn't fight stronger opponents, he exploits their assumptions. The python's vanity, the hornets' need for shelter, the fairy's hunger, the leopard's routine. Every social engineering attack in cybersecurity history follows the Anansi pattern: find what the target wants, offer it, and let them trap themselves. But there's a bigger lesson: Anansi didn't want gold or power — he wanted *stories*. He understood that whoever controls the narratives controls everything. Bezos didn't just sell books, he controlled the platform for selling all things. Anansi didn't just tell stories, he owned the concept of storytelling itself. That's not a product — that's a protocol.

---
_daily wisdom • west african mythology_

### examples/mythology-gilgamesh.md

# Example: Gilgamesh — The Oldest Story

📜 **The Epic of Gilgamesh — Sumer/Akkad, ~2100 BC**

> *"šá na-an-din ba-la-ṭam a-na a-wi-lim, im-ta-na-aš-ši-šu ša-a-ri"*
> — Tablet X, Siduri's words

🌍 "When the gods created mankind, they allotted death to mankind, and kept life for themselves."

**The Story:** Gilgamesh, king of Uruk, is two-thirds god and one-third human. When his closest friend Enkidu dies, Gilgamesh breaks — he cannot accept mortality. He travels to the edge of the world to find Utnapishtim, the one human granted eternal life, and asks for the secret. Utnapishtim gives him a test: "Stay awake for six days and six nights." Gilgamesh fails — he falls asleep almost immediately. Still, Utnapishtim takes pity and tells him about a plant at the bottom of the sea that restores youth. Gilgamesh dives, finds it, holds it. On the way home, he stops to bathe in a pool. A snake steals the plant. (This is why snakes shed their skin — they got the immortality we lost.) Gilgamesh returns to Uruk empty-handed. But looking at the city walls he built, he understands: immortality isn't in a plant. It's in what you leave behind.

💡 **Modern Connection:** Humanity's first written story is a "pivoting after failure" narrative. Gilgamesh's 4,000-year-old journey: (1) chase product-market fit, (2) find it, (3) lose it to a snake, (4) come home and realize what you already had was the point. Paul Graham's "do things that don't scale" and Gilgamesh's city walls teach the same lesson — what lasts isn't the magic shortcut, it's the thing you built brick by brick. The "snake stole the plant" moment is every founder's nightmare: launch day, and a competitor drops the same feature. And the oldest story ever written is, at its core, about accepting that some problems can't be solved — only lived with.

---
_daily wisdom • sumerian mythology_

### examples/norse-havamal.md

# Example: Odin — The Price of Wisdom

📜 **Hávamál (Sayings of the High One) — Poetic Edda, ~10th century**

> *"Veit ek, at ek hekk vindgameiði á nætr allar níu, geiri undaðr ok gefinn Óðni, sjalfr sjalfum mér"*
> — Hávamál, Stanza 138

🌍 "I know that I hung on a wind-swept tree for nine full nights, pierced by a spear and given to Odin — myself to myself."

**The Story:** Odin, the Allfather of Norse mythology, is not your typical king-of-the-gods. Zeus throws lightning bolts from a throne. Odin hangs himself from Yggdrasil — the World Tree — for nine days and nine nights, pierced by his own spear, without food or water. Why? To gain the knowledge of runes. He literally sacrifices himself to himself. He also traded one of his eyes for a drink from Mimir's Well of Wisdom. The Norse didn't worship a god who had it easy — they worshipped one who paid for everything he knew. Every piece of wisdom cost him something: an eye, nine days of agony, his pride. And here's the kicker — even with all that knowledge, Odin knows he will die at Ragnarök, swallowed by the wolf Fenrir. He gains wisdom knowing it won't save him.

💡 **Modern Connection:** The "Odin trade" is everywhere: you can't learn without paying. Dropping out of college (Jobs, Zuckerberg) = trading one eye for a different kind of sight. Burning through savings to build a company = hanging from the tree. The Norse understood something Silicon Valley often doesn't — wisdom isn't free content, it's scar tissue. The best engineers aren't the ones with the most certificates, they're the ones who've been on-call during a production meltdown at 3am. Every outage is a night on Yggdrasil. And Odin knowing he'll still lose at Ragnarök? That's the founder who builds knowing the startup will probably fail — but the knowledge gained is the actual product.

---
_daily wisdom • norse mythology_

### examples/turkic-nasreddin.md

# Example: Nasreddin Hoca — The Lake and the Yogurt

📜 **Nasreddin Hoca — Anatolian Folk Tradition, ~13th century**

> *"Ya tutarsa?"*
> — Nasreddin Hoca, stirring yogurt into a lake

🌍 "What if it works?"

**The Story:** One day, a neighbor spotted Nasreddin Hoca crouching at the edge of a lake, spooning yogurt into the water. "Hoca, what are you doing?" The Hoca replied calmly: "I'm fermenting the lake." The neighbor laughed: "A lake can't turn into yogurt!" Hoca shrugged and said three words: "Ya tutarsa?" — "What if it works?" Those three words became one of the most quoted phrases in Anatolian wisdom. But the real genius of Nasreddin Hoca goes deeper: he's a wise man disguised as a fool. Living through the Mongol invasions, the collapse of the Seljuk state, and constant warfare, Hoca's stories gave people both comfort and resistance. He answered power with humor, absurdity with absurdity, and hopelessness with irrational optimism. Is spooning yogurt into a lake absurd? Yes. But is giving up smarter?

💡 **Modern Connection:** "What if it works?" — the world's shortest lean startup manifesto. Every Y Combinator application, every garage project, every "nobody will use this" idea runs on these three words. Airbnb: "Will strangers sleep in each other's homes? What if it works?" Bitcoin: "Can money exist without a government? What if it works?" SpaceX: "Can a rocket land itself? What if it works?" Hoca's neighbor is the voice in every founder's head — the "reasonable" person who explains why it can't work. And for 800 years, history has sided with the man spooning yogurt into a lake, not with the neighbor who laughed.

---
_daily wisdom • anatolian folk tradition_

### history.md

# Daily Wisdom History

<!-- One entry per line: YYYY-MM-DD | Source | Topic -->
<!-- The agent reads this before generating to avoid repeats -->
<!-- After each delivery, append a new line -->

<!-- Example entries:
2026-02-10 | Marcus Aurelius | Meditations V.20 - obstacle is the way
2026-02-11 | Dede Korkut | Deli Dumrul - challenging Azrael, learning love > death
2026-02-12 | Sun Tzu | Empty fort strategy - Zhuge Liang bluff
2026-02-13 | Bilge Kağan | Orhon inscription - platform independence
2026-02-14 | Nasreddin Hoca | Göle yoğurt - ya tutarsa
2026-02-15 | Gilgamesh | Utnapishtim - accepting mortality
-->


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aytuncyildizli",
  "slug": "daily-wisdom",
  "displayName": "Daily Wisdom",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771191899271,
    "commit": "https://github.com/openclaw/skills/commit/78ee94f9c8c9dfb6727c16fb7fd099d7db0491b6"
  },
  "history": []
}
```

