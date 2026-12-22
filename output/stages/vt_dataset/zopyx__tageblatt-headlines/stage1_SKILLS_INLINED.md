---
name: tageblatt-headlines
description: Download and archive daily Schlagzeilen from https://www.tageblatt.de/. Use when Master asks for TAGEBLATT headlines, wants them saved locally, or needs an automated 07:00 workflow that fetches and forwards the latest headlines.
---

# Tageblatt Headlines

## Überblick
Dieses Skill-Paket lädt die Startseite von **tageblatt.de**, extrahiert die sichtbaren Artikelüberschriften (`<h2 class="article-heading">`), bereinigt sie und speichert sie lokal als Text- oder JSON-Datei. Nutze es für Ad-hoc-Abfragen ("Schlagzeilen jetzt"), tägliche Archive oder automatisierte Benachrichtigungen.

## Quick Start
1. **Headlines ziehen**
   ```bash
   python3 skills/tageblatt-headlines/scripts/fetch_headlines.py \
     --limit 15 \
     --output data/tageblatt/$(date +%Y-%m-%d)_headlines.txt
   ```
2. **JSON statt Text** (falls du die Daten weiterverarbeiten willst):
   ```bash
   python3 skills/tageblatt-headlines/scripts/fetch_headlines.py \
     --format json --output data/tageblatt/$(date +%Y-%m-%d).json
   ```
3. Die Skriptausgabe wird zusätzlich auf STDOUT geloggt – perfekt, um die Liste sofort per Telegram zu senden.

## Automatischer 07:00-Job
1. **Cronjob anlegen (lokale Zeit Europe/Berlin):**
   ```bash
   openclaw cron add <<'JSON'
   {
     "name": "tageblatt-headlines-07",
     "schedule": {
       "kind": "cron",
       "expr": "0 7 * * *",
       "tz": "Europe/Berlin"
     },
     "sessionTarget": "isolated",
     "payload": {
       "kind": "agentTurn",
       "model": "default",
       "message": "Run `python3 skills/tageblatt-headlines/scripts/fetch_headlines.py --limit 15 --output data/tageblatt/$(date +%F)_headlines.txt`. Send Master the list via Telegram (bulleted) and mention where the file was saved."
     }
   }
   JSON
   ```
2. **Automation optionalen Versand hinzufügen:** Nach erfolgreichem Lauf kann derselbe Job eine Telegram-Zusammenfassung verschicken (siehe Payload oben).
3. **Aufbewahrung:** Lege `data/tageblatt/` an und committe Archivdateien, falls sie langfristig gespeichert werden sollen.

## Fehlerbehebung & Hinweise
- Das Skript nutzt nur Standardbibliotheken (`urllib`, `re`). Keine zusätzlichen Pip-Abhängigkeiten nötig.
- Falls Consent-Banner den HTML-Aufbau ändert, prüfe die Regex in `scripts/fetch_headlines.py` (Pattern `HEADING_PATTERN`).
- Bei Netzwerkfehlern gibt das Skript Exit-Code 1 zurück. Cronjobs sollten in diesem Fall automatisch beim nächsten Zyklus erneut laufen.
- Begrenze `--limit`, falls du nur eine kurze Liste brauchst (z. B. Top 5).

## Ressourcen
- `scripts/fetch_headlines.py` – HTTP-Download & Parser für Schlagzeilen (Text/JSON-Ausgabe, limitierbar).

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "zopyx",
  "slug": "tageblatt-headlines",
  "displayName": "Tageblatt Headlines",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770962869842,
    "commit": "https://github.com/openclaw/skills/commit/fc075a1b2b0a2859dba5c4c1771091adf1b9685a"
  },
  "history": []
}
```

### scripts/fetch_headlines.py

```python
#!/usr/bin/env python3
"""Fetches Schlagzeilen von https://www.tageblatt.de/ und speichert sie lokal.

Der Parser ist bewusst simpel gehalten: Er sucht nach <h2 class="article-heading">…</h2>
Blöcken, entfernt HTML-Tags und gibt die gefundenen Überschriften (einmalig) aus.
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import re
import sys
from pathlib import Path
from typing import List
from urllib import request

DEFAULT_URL = "https://www.tageblatt.de/"
HEADING_PATTERN = re.compile(r'<h2 class="article-heading">(.*?)</h2>', re.DOTALL)


def fetch_html(url: str, timeout: int) -> str:
    with request.urlopen(url, timeout=timeout) as response:  # noqa: S310 (trusted URL)
        return response.read().decode("utf-8", errors="ignore")


def extract_headlines(raw_html: str, limit: int | None = None) -> List[str]:
    headlines: List[str] = []
    for block in HEADING_PATTERN.findall(raw_html):
        text = re.sub(r"<[^>]+>", " ", block)
        text = html.unescape(re.sub(r"\s+", " ", text)).strip()
        text = re.sub(r"^T\s+", "", text)  # Entferne "T" vom Plus-Icon
        if text and text not in headlines:
            headlines.append(text)
        if limit and len(headlines) >= limit:
            break
    return headlines


def write_output(headlines: List[str], output: Path, fmt: str) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    if fmt == "json":
        payload = {
            "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
            "source": DEFAULT_URL,
            "headlines": headlines,
        }
        output.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    else:
        timestamp = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
        lines = [f"TAGEBLATT Schlagzeilen ({timestamp})", "=" * 40]
        for idx, title in enumerate(headlines, start=1):
            lines.append(f"{idx}. {title}")
        output.write_text("\n".join(lines) + "\n", encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Download TAGEBLATT-Schlagzeilen")
    parser.add_argument("--url", default=DEFAULT_URL, help="Ziel-URL (Standard: %(default)s)")
    parser.add_argument(
        "--limit",
        type=int,
        default=15,
        help="Maximale Anzahl Schlagzeilen (Standard: %(default)s)",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=20,
        help="Timeout für HTTP-Request in Sekunden (Standard: %(default)s)",
    )
    parser.add_argument(
        "--output",
        default="output/tageblatt_headlines.txt",
        help="Pfad für Ausgabe-Datei (Standard: %(default)s)",
    )
    parser.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Ausgabeformat (Standard: %(default)s)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    try:
        html_content = fetch_html(args.url, args.timeout)
    except Exception as exc:  # noqa: BLE001
        print(f"ERROR: Konnte {args.url} nicht abrufen: {exc}", file=sys.stderr)
        sys.exit(1)

    headlines = extract_headlines(html_content, args.limit)
    if not headlines:
        print("WARNUNG: Keine Schlagzeilen gefunden", file=sys.stderr)

    try:
        write_output(headlines, Path(args.output), args.format)
    except Exception as exc:  # noqa: BLE001
        print(f"ERROR: Konnte Ausgabe nicht schreiben: {exc}", file=sys.stderr)
        sys.exit(1)

    if args.format == "json":
        print(json.dumps(headlines, ensure_ascii=False, indent=2))
    else:
        for line in headlines:
            print(line)


if __name__ == "__main__":
    main()
```

