---
name: table-mountain-status
description: Fetch and report the Table Mountain Aerial Cableway status via the official weather API. Use when Master asks for “Tafelberg” updates, needs alerts about openings/closures, or wants automated Telegram reports about status, weather, and waiting times.
---

# Table Mountain Status

## Überblick
Dieses Skill ruft die offizielle Cableway-API (`https://cms.tablemountain.net/.../weather-api`) ab, parsed Status/Weather-Felder und liefert eine saubere Zusammenfassung (Text oder JSON). Ideal für Sofortabfragen („Status Tafelberg?“) sowie automatisierte Polling-Jobs mit Telegram-Alerts.

## Quick Start
1. **Manuell abrufen**
   ```bash
   python3 skills/table-mountain-status/scripts/fetch_status.py \
     --output data/table-mountain/$(date +%F_%H%M).txt
   ```
   Ausgabe erscheint sowohl in der Datei als auch im Terminal.

2. **JSON für Weiterverarbeitung**
   ```bash
   python3 skills/table-mountain-status/scripts/fetch_status.py \
     --format json --output data/table-mountain/$(date +%F).json
   ```

3. **Felder** (bereits im Script enthalten): `statusType`, `status`, `temperature`, `visibility`, `wind`, `firstUp`, `lastUp`, `lastDown`, `waitingTimeBottom`, `waitingTimeTop`, `lastUpdated`.

## Automatisierte Telegram-Alerts
1. **Cronjob alle 10 Minuten (Beispiel):**
   ```bash
   openclaw cron add <<'JSON'
   {
     "name": "table-mountain-10min",
     "schedule": { "kind": "every", "everyMs": 600000 },
     "sessionTarget": "isolated",
     "payload": {
       "kind": "agentTurn",
       "model": "default",
       "message": "Run `python3 skills/table-mountain-status/scripts/fetch_status.py --output data/table-mountain/latest.txt`. Post the summary to Master on Telegram, highlight status (open/closed), weather, queues, and timestamp. If the fetch fails, report the error."
     }
   }
   JSON
   ```
2. **Temporäre Jobs** (z. B. nur bis 16:00 lokal) → `schedule.kind = "cron"`, `expr = "*/10 6-15 * * *"`, `tz = "Europe/Berlin"`, und nach Ende wieder `cron update --enabled=false` oder `cron remove`.
3. **Job-Stop**: Immer sowohl Interval- als auch Tagesjob deaktivieren, falls mehrere Instanzen laufen.

## Troubleshooting
- **API down / Consent-Block:** Script liefert Exit-Code 1 + Fehlermeldung → Cron meldet den Fehler weiter.
- **Zeitzonen:** `lastUpdated` wird auf UTC+2 konvertiert (Cape Town). Bei Bedarf `format_summary` im Script anpassen.
- **Standard-Wartezeiten (0:05:00)** stammen oft vom API-Default; wenn echte Queue benötigt wird, Hinweis im Bericht ergänzen.
- **Netzwerk-Limits:** Falls `curl`-Proxy nötig, `urllib` ggf. um Environment-Proxy erweitern.

## Ressourcen
- `scripts/fetch_status.py` – Einfache CLI zum Abrufen, Formatieren und Speichern (Text/JSON) des Table-Mountain-Status.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "zopyx",
  "slug": "table-mountain-status",
  "displayName": "Table Mountain Status",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770962933499,
    "commit": "https://github.com/openclaw/skills/commit/8440f729621b8aa6c5f6f35dc0a949431d95b93c"
  },
  "history": []
}
```

### scripts/fetch_status.py

```python
#!/usr/bin/env python3
"""Fetch Table Mountain Aerial Cableway status from official API."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path
from typing import Any, Dict
from urllib import request

API_URL = "https://cms.tablemountain.net/admin/actions/submissions/default/weather-api"
FIELDS = [
    "statusType",
    "status",
    "temperature",
    "visibility",
    "wind",
    "firstUp",
    "lastUp",
    "lastDown",
    "waitingTimeBottom",
    "waitingTimeTop",
    "lastUpdated",
]


def fetch_status(url: str, timeout: int) -> Dict[str, Any]:
    with request.urlopen(url, timeout=timeout) as resp:  # noqa: S310 (trusted URL)
        return json.load(resp)


def format_summary(data: Dict[str, Any]) -> str:
    last_updated = data.get("lastUpdated")
    try:
        if last_updated:
            dt_obj = dt.datetime.fromisoformat(last_updated.replace("Z", "+00:00"))
            last_updated_local = dt_obj.astimezone(dt.timezone(dt.timedelta(hours=2)))
            last_updated_str = last_updated_local.strftime("%d.%m.%Y %H:%M (%Z)")
        else:
            last_updated_str = "unbekannt"
    except ValueError:
        last_updated_str = last_updated or "unbekannt"

    parts = [
        f"Status: {data.get('statusType', 'unbekannt')} – {data.get('status', '')}".strip(),
        f"Letztes Update: {last_updated_str}",
        f"Wetter: {data.get('temperature', 'n/a')} · Sicht: {data.get('visibility', 'n/a')} · Wind: {data.get('wind', 'n/a')}",
        f"Fahrplan: first up {data.get('firstUp', 'n/a')}, last up {data.get('lastUp', 'n/a')}, last down {data.get('lastDown', 'n/a')}",
        f"Queues: bottom {data.get('waitingTimeBottom', 'n/a')}, top {data.get('waitingTimeTop', 'n/a')}",
    ]
    return "\n".join(parts)


def write_output(data: Dict[str, Any], path: Path, output_format: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if output_format == "json":
        payload = {key: data.get(key) for key in FIELDS}
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    else:
        path.write_text(format_summary(data) + "\n", encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Fetch Table Mountain cableway status")
    parser.add_argument("--url", default=API_URL, help="API URL (default: %(default)s)")
    parser.add_argument("--timeout", type=int, default=15, help="HTTP timeout in seconds")
    parser.add_argument(
        "--output",
        default="data/table-mountain/status.txt",
        help="Output path for summary or JSON",
    )
    parser.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    try:
        data = fetch_status(args.url, args.timeout)
    except Exception as exc:  # noqa: BLE001
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)

    write_output(data, Path(args.output), args.format)
    if args.format == "json":
        print(json.dumps({key: data.get(key) for key in FIELDS}, ensure_ascii=False, indent=2))
    else:
        print(format_summary(data))


if __name__ == "__main__":
    main()
```

