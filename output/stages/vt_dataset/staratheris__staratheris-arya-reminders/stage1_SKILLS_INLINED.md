---
name: arya-reminders
description: Recordatorios en lenguaje natural (Bogotá). Crea cron jobs seguros y registra en markdown (y opcionalmente Sheets).
metadata:
  openclaw:
    emoji: "⏰"
    requires:
      bins: ["bash", "python3"]
---

# Arya Reminders

Recordatorios en lenguaje natural para OpenClaw, diseñados para Jaider.

## Qué hace

- Interpreta fechas/horas relativas y absolutas en español (y formatos comunes).
- Usa **America/Bogota** por defecto.
- Crea recordatorios **one-shot** (una sola vez) como cron jobs.
- Registra cada recordatorio en `memory/reminders.md`.
- (Opcional futuro) registrar en Google Sheets cuando esté habilitado.

## Uso (conversacional)

Ejemplos:
- "Recuérdame pagar la luz mañana a las 3pm"
- "Recuérdame en 45 minutos revisar el horno"
- "Recuérdame hoy a las 5:30pm llamar a mamá"
- "Recuérdame el viernes a las 9am entregar el taller"

## Comandos (manual)

### Crear recordatorio (una vez)

```bash
bash skills/arya-reminders/create-reminder.sh "Mensaje" "Cuándo"
```

### Revisar log

```bash
cat memory/reminders.md
```

## Notas

- No requiere APIs externas.
- Usa el tool `cron` del Gateway (no hardcodea rutas ni IDs ajenos).

## [Additional Markdown]

### README.md

# Arya Reminders

Workspace skill for natural-language reminders in Spanish, timezone-safe for America/Bogota.

Files:
- SKILL.md: usage
- create-reminder.sh: wrapper
- parse_time.py: NL time parsing
- schedule_cron.py: emits cron job JSON for OpenClaw cron tool

TODO:
- recurring reminders
- Sheets logging via gog
- better Spanish NLP ("pasado mañana", "en la tarde", etc.)

### create-reminder.agent.md

# Agent usage note (Arya)

When the user asks for a reminder:

1) Derive MESSAGE and WHEN from the user's text.
2) Run:

```bash
bash skills/arya-reminders/create-reminder.sh "<MESSAGE>" "<WHEN>"
```

This prints a JSON job request.

3) Call the `cron` tool with `action=add` and `job=<that JSON object>`.

4) Log to `memory/reminders.md` with job id and human time.

Notes:
- Timezone parsing defaults to America/Bogota.
- Delivery: Telegram chat id 5028608085.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "staratheris",
  "slug": "staratheris-arya-reminders",
  "displayName": "Arya Reminders",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770258564241,
    "commit": "https://github.com/clawdbot/skills/commit/d0ab7bb9a36d7516d23692e50b85b028460a23b4"
  },
  "history": []
}
```

### create-reminder.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Usage:
#   bash skills/arya-reminders/create-reminder.sh "Message" "When"

MESSAGE="${1:-}"
WHEN="${2:-}"

if [[ -z "$MESSAGE" ]]; then
  echo "Error: missing message" >&2
  exit 1
fi
if [[ -z "$WHEN" ]]; then
  echo "Error: missing time description" >&2
  exit 1
fi

WORKDIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
LOG_FILE="$WORKDIR/memory/reminders.md"
TZ_DEFAULT="America/Bogota"

# Allow override via env
TZ_NAME="${TZ_NAME:-$TZ_DEFAULT}"
CHAT_ID="${ARYA_TELEGRAM_CHAT_ID:-5028608085}"

# Parse WHEN -> ISO8601 with timezone offset
ISO_TS=$(python3 "$WORKDIR/skills/arya-reminders/parse_time.py" --tz "$TZ_NAME" --when "$WHEN")

# Create cron job (isolated session; deliver to telegram)
# Using cron tool schema: sessionTarget=isolated requires agentTurn.
# We schedule a systemEvent into isolated session via agentTurn, and it will deliver to requester channel.
# Here we directly schedule a systemEvent to main session (requires main) isn't allowed, so we use agentTurn
# with deliver true.

JOB_REQ=$(python3 "$WORKDIR/skills/arya-reminders/schedule_cron.py" \
  --name "Reminder: $MESSAGE" \
  --at "$ISO_TS" \
  --chat-id "$CHAT_ID" \
  --message "$MESSAGE")

# Print the cron job request JSON to stdout.
# The agent should pass this object to the cron tool and capture the returned job id.
echo "$JOB_REQ"

# Log
mkdir -p "$(dirname "$LOG_FILE")"
# Human display in Bogota
DISPLAY=$(TZ="$TZ_NAME" date -d "$ISO_TS" '+%Y-%m-%d %H:%M %Z')
# Logging is done by the agent after it receives the created job id.
echo "# DISPLAY_TIME=$DISPLAY" >&2
```

### parse_time.py

```python
#!/usr/bin/env python3
import argparse
import re
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

MONTHS = {
  'enero':1,'ene':1,
  'febrero':2,'feb':2,
  'marzo':3,'mar':3,
  'abril':4,'abr':4,
  'mayo':5,'may':5,
  'junio':6,'jun':6,
  'julio':7,'jul':7,
  'agosto':8,'ago':8,
  'septiembre':9,'sep':9,'setiembre':9,'set':9,
  'octubre':10,'oct':10,
  'noviembre':11,'nov':11,
  'diciembre':12,'dic':12,
}

WEEKDAYS = {
  'lunes':0,
  'martes':1,
  'miercoles':2,'miércoles':2,
  'jueves':3,
  'viernes':4,
  'sabado':5,'sábado':5,
  'domingo':6,
}


def next_weekday(now, target_wd):
  days_ahead = (target_wd - now.weekday()) % 7
  if days_ahead == 0:
    days_ahead = 7
  return now + timedelta(days=days_ahead)


def parse_time_of_day(s: str):
  s = s.strip().lower()
  # 15:30
  m = re.match(r'^(\d{1,2}):(\d{2})$', s)
  if m:
    return int(m.group(1)), int(m.group(2))
  # 3pm / 3 pm / 3:30pm
  m = re.match(r'^(\d{1,2})(?::(\d{2}))?\s*(am|pm)$', s)
  if m:
    h = int(m.group(1))
    mi = int(m.group(2) or '0')
    ap = m.group(3)
    if ap == 'pm' and h != 12:
      h += 12
    if ap == 'am' and h == 12:
      h = 0
    return h, mi
  return None


def main():
  ap = argparse.ArgumentParser()
  ap.add_argument('--tz', default='America/Bogota')
  ap.add_argument('--when', required=True)
  args = ap.parse_args()

  tz = ZoneInfo(args.tz)
  now = datetime.now(tz)
  text = args.when.strip().lower()

  # Relative: en 10 minutos/horas/días
  m = re.search(r'\ben\s+(\d+)\s*(minuto|minutos|hora|horas|dia|días|dias)\b', text)
  if m:
    n = int(m.group(1))
    unit = m.group(2)
    if unit.startswith('min'):
      dt = now + timedelta(minutes=n)
    elif unit.startswith('hora'):
      dt = now + timedelta(hours=n)
    else:
      dt = now + timedelta(days=n)
    print(dt.isoformat())
    return

  # Shortcuts
  if text in ('hoy',):
    dt = now.replace(hour=17, minute=0, second=0, microsecond=0)
    print(dt.isoformat()); return
  if text in ('mañana','manana'):
    dt = (now + timedelta(days=1)).replace(hour=9, minute=0, second=0, microsecond=0)
    print(dt.isoformat()); return
  if text in ('esta tarde','hoy en la tarde'):
    dt = now.replace(hour=15, minute=0, second=0, microsecond=0)
    print(dt.isoformat()); return
  if text in ('esta noche','hoy en la noche'):
    dt = now.replace(hour=20, minute=0, second=0, microsecond=0)
    print(dt.isoformat()); return

  # Patterns: "hoy a las 5", "mañana a las 3pm"
  m = re.match(r'^(hoy|mañana|manana)\s*(?:a\s*las\s*)?(.+)$', text)
  if m:
    day = m.group(1)
    tod = m.group(2)
    hm = parse_time_of_day(tod)
    if hm:
      base = now if day == 'hoy' else (now + timedelta(days=1))
      dt = base.replace(hour=hm[0], minute=hm[1], second=0, microsecond=0)
      print(dt.isoformat()); return

  # Weekday: "el lunes a las 3pm" / "lunes 15:00"
  m = re.match(r'^(?:el\s+)?(lunes|martes|miercoles|miércoles|jueves|viernes|sabado|sábado|domingo)\s*(?:a\s*las\s*)?(.+)?$', text)
  if m:
    wd = WEEKDAYS[m.group(1)]
    base = next_weekday(now, wd)
    tod = (m.group(2) or '09:00').strip()
    hm = parse_time_of_day(tod)
    if hm:
      dt = base.replace(hour=hm[0], minute=hm[1], second=0, microsecond=0)
      print(dt.isoformat()); return

  # Date formats: YYYY-MM-DD [HH:MM]
  m = re.match(r'^(\d{4})-(\d{2})-(\d{2})(?:\s+(\d{1,2}:\d{2}))?$', text)
  if m:
    y,mo,d = int(m.group(1)), int(m.group(2)), int(m.group(3))
    hm = parse_time_of_day(m.group(4) or '09:00')
    dt = datetime(y,mo,d,hm[0],hm[1],tzinfo=tz)
    print(dt.isoformat()); return

  # Date formats: DD/MM/YYYY [HH:MM]
  m = re.match(r'^(\d{1,2})/(\d{1,2})/(\d{4})(?:\s+(\d{1,2}:\d{2}))?$', text)
  if m:
    d,mo,y = int(m.group(1)), int(m.group(2)), int(m.group(3))
    hm = parse_time_of_day(m.group(4) or '09:00')
    dt = datetime(y,mo,d,hm[0],hm[1],tzinfo=tz)
    print(dt.isoformat()); return

  # "15 de marzo 3pm" / "15 marzo 15:00"
  m = re.match(r'^(\d{1,2})\s+de\s+([a-záéíóú]+)\s*(.+)?$', text)
  if not m:
    m = re.match(r'^(\d{1,2})\s+([a-záéíóú]+)\s*(.+)?$', text)
  if m:
    d = int(m.group(1))
    mon = MONTHS.get(m.group(2))
    if mon:
      tod = (m.group(3) or '09:00').strip()
      hm = parse_time_of_day(tod) or (9,0)
      y = now.year
      dt = datetime(y,mon,d,hm[0],hm[1],tzinfo=tz)
      # if date already passed this year, push to next year
      if dt < now:
        dt = datetime(y+1,mon,d,hm[0],hm[1],tzinfo=tz)
      print(dt.isoformat()); return

  raise SystemExit(f"Could not parse time expression: {args.when}")


if __name__ == '__main__':
  main()
```

### schedule_cron.py

```python
#!/usr/bin/env python3
import argparse
import json
import sys
from datetime import datetime

# This script prints JSON describing the cron job creation request.
# The agent will call the cron tool with this payload (safer than shelling openclaw CLI).


def main():
  ap = argparse.ArgumentParser()
  ap.add_argument('--name', required=True)
  ap.add_argument('--at', required=True, help='ISO8601 timestamp with tz offset')
  ap.add_argument('--chat-id', required=True)
  ap.add_argument('--message', required=True)
  args = ap.parse_args()

  # We output a canonical job object; the agent should pass it to the cron tool.
  # Using isolated agentTurn so it can deliver to Telegram without needing main-session systemEvent.
  job = {
    "name": args.name,
    "schedule": {"kind": "at", "atMs": int(datetime.fromisoformat(args.at).timestamp()*1000)},
    "payload": {
      "kind": "agentTurn",
      "message": (
        "Envía este recordatorio por Telegram. No hagas preguntas. "
        f"Texto: ⏰ Recordatorio: {args.message}"
      ),
      "timeoutSeconds": 60,
      "deliver": True,
      "channel": "telegram",
      "to": str(args.chat_id)
    },
    "sessionTarget": "isolated",
    "enabled": True
  }

  print(json.dumps(job, ensure_ascii=False))


if __name__ == '__main__':
  main()
```

