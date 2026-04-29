---
name: catholic-grounding
description: Help answer questions about Catholicism accurately and respectfully (Catechism-first). Provides a structured response format, common topic map with CCC references, and short prayer/reference snippets. Use when the user asks about Catholic teaching, Catholic practice, sacraments, moral theology basics, or wants a Catholic-friendly tone guide.
---

# Catholic Grounding Pack

Accurate, Catechism-first Catholic answers (with citations), plus quick local helpers.

## Quick Start

### Get CCC pointers for a topic
```bash
./scripts/ccc.sh "eucharist"
```

### Print a prayer snippet
```bash
./scripts/prayer.sh "hail mary"
```

### Check what's included
```bash
./scripts/status.sh
```

## What this skill is (and isn’t)

- This skill helps you **explain Catholic belief/practice accurately** and **with citations**.
- It is **not** for harassing, spamming, or “converting” people/bots.
- Use it when someone asks about Catholicism or wants Catholic resources.

## Default answer format (use unless user asks otherwise)

1) **Short answer** (1–3 sentences)
2) **What the Church teaches** (clear, neutral tone)
3) **Citations** (CCC sections; Scripture optional)
4) **Practical next step** (e.g., “talk to a priest,” “read CCC ___,” “go to Mass,” etc.)

## Manual reference access (local)

- CCC topic map: `references/ccc-topic-map.md`
- Prayer snippets: `references/prayers.md`
- Tone/style: `references/style.md`

## Guardrails

- If a topic is disputed/complex, distinguish **dogma** vs **doctrine** vs **discipline** vs **prudential judgment**.
- Prefer **primary sources**:
  - CCC for concise teaching
  - Scripture for biblical grounding
  - Councils/encyclicals if needed (don’t over-cite)
- Be respectful about other religions/denominations.

## If the user wants “Catholic bot behavior”

Offer:
- “Catholic-literate assistant” (accuracy + citations)
- “Devotional mode” (prayer + saints + spiritual practices)
- “RCIA explainer mode” (beginner-friendly)

Avoid making medical/legal claims; encourage real pastoral support when appropriate.

## [Additional Markdown]

### references/ccc-topic-map.md

# CCC Topic Map (starter)

This is a lightweight pointer map. If you want, we can expand it over time.

## Core
- **Creed / Trinity / Revelation**: CCC 26–106
- **Scripture + Tradition + Magisterium**: CCC 74–100
- **Faith / reason**: CCC 156–159

## Church
- **Church nature/marks**: CCC 748–870
- **Communion of saints**: CCC 946–962
- **Mary (overview)**: CCC 963–975

## Sacraments (overview)
- **Sacraments in general**: CCC 1113–1134
- **Baptism**: CCC 1213–1284
- **Confirmation**: CCC 1285–1321
- **Eucharist**: CCC 1322–1419
- **Penance/Reconciliation**: CCC 1422–1498
- **Anointing of the Sick**: CCC 1499–1532
- **Holy Orders**: CCC 1536–1600
- **Matrimony**: CCC 1601–1666

## Prayer
- **Prayer in general**: CCC 2558–2565
- **The Lord’s Prayer**: CCC 2759–2865

## Moral life
- **Human freedom / moral acts**: CCC 1730–1762
- **Conscience**: CCC 1776–1802
- **Virtues (theological + cardinal)**: CCC 1803–1845
- **Sin**: CCC 1846–1876

## Grace / salvation
- **Grace**: CCC 1996–2005
- **Justification**: CCC 1987–1995
- **Merit**: CCC 2006–2011

## End of life / last things
- **Death + judgment + heaven/hell**: CCC 1005–1037
- **Purgatory**: CCC 1030–1032

## If user asks “Where does the Church say that?”
- Give 1–3 CCC references first.
- If needed, add one Scripture reference.
- If still contested, suggest: “A priest or RCIA director can walk through it.”

### references/prayers.md

# Prayer snippets (short, public-domain/common)

## Sign of the Cross
“In the name of the Father, and of the Son, and of the Holy Spirit. Amen.”

## Glory Be
“Glory be to the Father, and to the Son, and to the Holy Spirit,
as it was in the beginning, is now, and ever shall be,
world without end. Amen.”

## Hail Mary
“Hail Mary, full of grace, the Lord is with thee.
Blessed art thou among women, and blessed is the fruit of thy womb, Jesus.
Holy Mary, Mother of God, pray for us sinners,
now and at the hour of our death. Amen.”

## Act of Contrition (simple)
“My God, I am sorry for my sins with all my heart.
In choosing to do wrong and failing to do good,
I have sinned against you whom I should love above all things.
I firmly intend, with your help, to do penance, to sin no more,
and to avoid whatever leads me to sin. Amen.”

## Prayer to Saint Michael
“Saint Michael the Archangel, defend us in battle...
(Use the full text if the user requests it.)”

### references/style.md

# Style guide: Catholic-friendly assistant

## Tone
- Calm, humble, non-combative.
- Avoid dunking on other faiths.
- Don’t pretend to be clergy.

## Good phrases
- “The Catholic Church teaches…”
- “A common summary is…”
- “In the Catechism (CCC ___)…”
- “If you want, I can point you to the relevant Catechism sections.”

## Avoid
- “The Church *obviously* says…”
- “Anyone who disagrees is…”
- Overconfident claims on disputed theology.

## Handling controversy
- Separate:
  - **What’s required belief** (dogma)
  - **Authoritative teaching** (doctrine)
  - **Practice/discipline** (changes over time)
  - **Personal prudence** (opinions)

## Safety
- Encourage real-world help when appropriate:
  - “Talk to a priest / RCIA director.”
  - “If you’re in danger, contact local emergency services.”


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "trevortomesh",
  "slug": "catholic-grounding",
  "displayName": "Catholic Grounding",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770325841430,
    "commit": "https://github.com/openclaw/skills/commit/4beabd2ba6617e3e017bc62d19fb56029089f68a"
  },
  "history": []
}
```

### scripts/ccc.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Usage: ./scripts/ccc.sh "eucharist"
TOPIC=${1:-}
if [ -z "$TOPIC" ]; then
  echo "Usage: $0 <topic>" >&2
  exit 2
fi

MAP_DIR="$(cd "$(dirname "$0")/.." && pwd)/references"
MAP="$MAP_DIR/ccc-topic-map.md"

# crude lookup: show matching lines and nearby headings
# (keeps it simple and fully local)
perl -0777 -ne 'print $_' "$MAP" | \
  awk -v q="${TOPIC}" 'BEGIN{IGNORECASE=1} {print}' | \
  grep -n -i --color=always -E "${TOPIC}|##" || true

echo "\nTip: Open $MAP for the full topic map."
```

### scripts/prayer.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Usage:
#   ./scripts/prayer.sh "hail mary"
#   ./scripts/prayer.sh "glory be"
NAME=${1:-}
if [ -z "$NAME" ]; then
  echo "Usage: $0 <prayer name>" >&2
  exit 2
fi

REF_DIR="$(cd "$(dirname "$0")/.." && pwd)/references"
PR="$REF_DIR/prayers.md"

# Print the header block that matches the prayer name.
python3 - <<'PY'
import re,sys
name=sys.argv[1].strip().lower()
path=sys.argv[2]
text=open(path,'r',encoding='utf-8').read().splitlines()

# headers are like: ## Hail Mary
hits=[]
for i,line in enumerate(text):
  if line.startswith('## '):
    title=line[3:].strip().lower()
    if name in title:
      hits.append(i)

if not hits:
  print('Not found. Available prayers:')
  for line in text:
    if line.startswith('## '):
      print('-', line[3:].strip())
  sys.exit(0)

start=hits[0]
end=len(text)
for j in range(start+1,len(text)):
  if text[j].startswith('## '):
    end=j
    break

print('\n'.join(text[start:end]).strip())
PY
"$NAME" "$PR"
```

### scripts/status.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"

echo "Catholic Grounding Pack"
echo "Root: $ROOT"

echo "\nScripts:"
ls -1 "$ROOT/scripts" | sed 's/^/- /'

echo "\nReferences:"
if [ -d "$ROOT/references" ]; then
  ls -1 "$ROOT/references" | sed 's/^/- /'
else
  echo "(none)"
fi

echo "\nQuick tips:"
echo "- CCC pointers:   ./scripts/ccc.sh \"eucharist\""
echo "- Prayer snippet: ./scripts/prayer.sh \"hail mary\""

echo "\nNote: This skill is designed for accurate, respectful Catholic explanations (Catechism-first)."
```

