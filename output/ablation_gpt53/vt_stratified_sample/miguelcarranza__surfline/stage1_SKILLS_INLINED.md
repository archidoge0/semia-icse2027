---
name: surfline
description: Get surf forecasts and current conditions from Surfline public endpoints (no login). Use to look up Surfline spot IDs, fetch forecasts/conditions for specific spots, and summarize multiple favorite spots.
---

# Surfline (public, no login)

This skill uses Surfline **public endpoints** (no account, no cookies).

## Quick start

1) Find a spot id:

```bash
python3 scripts/surfline_search.py "Cardiff Reef"
python3 scripts/surfline_search.py "D Street"
```

2) Get a report for a spot id (prints text + JSON by default):

```bash
python3 scripts/surfline_report.py <spotId>
# or only one format:
python3 scripts/surfline_report.py <spotId> --text
python3 scripts/surfline_report.py <spotId> --json
```

3) Favorites summary (multiple spots) (prints text + JSON by default):

Create `~/.config/surfline/favorites.json` (see `references/favorites.json.example`).

```bash
python3 scripts/surfline_favorites.py
```

## Notes

- Keep requests gentle: don’t hammer endpoints. Scripts include basic caching.
- Spot IDs are stable; store them once.
- If Surfline changes endpoints/fields, update `scripts/surfline_client.py`.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "miguelcarranza",
  "slug": "surfline",
  "displayName": "Surfline (public)",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769393215682,
    "commit": "https://github.com/clawdbot/skills/commit/33ce97b3ddd9ef5a7dab4100b8d0d87cb06c59ad"
  },
  "history": []
}
```

### scripts/surfline_client.py

```python
#!/usr/bin/env python3
"""Minimal Surfline public client (no login).

We intentionally avoid private/account endpoints and avoid non-stdlib deps.
"""

from __future__ import annotations

import json
import os
import time
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Optional

BASE = "https://services.surfline.com"

CACHE_DIR = Path(os.environ.get("SURFLINE_CACHE_DIR", str(Path.home() / ".cache" / "surfline")))
CACHE_TTL_SEC = int(os.environ.get("SURFLINE_CACHE_TTL_SEC", "600"))


class SurflineError(RuntimeError):
    pass


def _http_get_json(url: str, timeout: int = 20) -> Any:
    req = urllib.request.Request(url, headers={"User-Agent": "clawdbot-surfline-skill/0.1"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = resp.read().decode("utf-8", errors="replace")
    try:
        return json.loads(data)
    except Exception as e:
        raise SurflineError(f"Failed to parse JSON from {url}: {e}")


def _cache_path(key: str) -> Path:
    safe = "".join(ch if ch.isalnum() or ch in "._-" else "_" for ch in key)
    return CACHE_DIR / f"{safe}.json"


def get_json_cached(url: str, cache_key: str, ttl_sec: int = CACHE_TTL_SEC) -> Any:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    p = _cache_path(cache_key)
    if p.exists():
        age = time.time() - p.stat().st_mtime
        if age < ttl_sec:
            return json.loads(p.read_text("utf-8"))
    data = _http_get_json(url)
    p.write_text(json.dumps(data), encoding="utf-8")
    return data


@dataclass
class SearchHit:
    spot_id: str
    name: str
    url: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None


def search_spots(query: str, limit: int = 8) -> list[SearchHit]:
    """Search Surfline for spot IDs.

    Surfline's `/search/site` often returns a **list** of result buckets (multiple
    indices). Each element contains `hits.hits[]. _source`.

    We keep this defensive because Surfline changes this payload periodically.
    """

    q = urllib.parse.quote(query)
    url = f"{BASE}/search/site?q={q}"
    data = get_json_cached(url, cache_key=f"search_{q}")

    hits: list[SearchHit] = []

    buckets = data if isinstance(data, list) else [data]

    for bucket in buckets:
        if not isinstance(bucket, dict):
            continue
        raw_hits = (((bucket.get("hits") or {}).get("hits")) or [])
        for item in raw_hits:
            src: Dict[str, Any] = item.get("_source") or {}
            # Spot documents usually come from the "spots" index and have _type "spot".
            # Some payloads also include src.type.
            if src.get("type") not in (None, "spot"):
                continue
            spot_id = src.get("spotId") or src.get("id") or item.get("_id")
            name = src.get("name") or "(unknown)"
            if not spot_id:
                continue
            loc = src.get("location") or {}
            hits.append(
                SearchHit(
                    spot_id=str(spot_id),
                    name=str(name),
                    url=src.get("href") or src.get("url"),
                    latitude=loc.get("lat"),
                    longitude=loc.get("lon"),
                )
            )
            if len(hits) >= limit:
                return hits

    return hits


def kbyg_spot(spot_id: str) -> Dict[str, Any]:
    # Some kbyg endpoints accept spotId as query param (more consistent).
    params = urllib.parse.urlencode({"spotId": spot_id})
    url = f"{BASE}/kbyg/spots/forecasts/spot?{params}"
    return get_json_cached(url, cache_key=f"spot_{spot_id}")


def kbyg_conditions(spot_id: str) -> Dict[str, Any]:
    params = urllib.parse.urlencode({"spotId": spot_id})
    url = f"{BASE}/kbyg/spots/forecasts/conditions?{params}"
    return get_json_cached(url, cache_key=f"conditions_{spot_id}")


def kbyg_wave(spot_id: str, days: int = 2, interval_hours: int = 1) -> Dict[str, Any]:
    params = urllib.parse.urlencode({"spotId": spot_id, "days": str(days), "intervalHours": str(interval_hours)})
    url = f"{BASE}/kbyg/spots/forecasts/wave?{params}"
    return get_json_cached(url, cache_key=f"wave_{spot_id}_{days}_{interval_hours}")


def kbyg_wind(spot_id: str, days: int = 2, interval_hours: int = 1) -> Dict[str, Any]:
    params = urllib.parse.urlencode({"spotId": spot_id, "days": str(days), "intervalHours": str(interval_hours)})
    url = f"{BASE}/kbyg/spots/forecasts/wind?{params}"
    return get_json_cached(url, cache_key=f"wind_{spot_id}_{days}_{interval_hours}")


def kbyg_tides(spot_id: str, days: int = 2) -> Dict[str, Any]:
    params = urllib.parse.urlencode({"spotId": spot_id, "days": str(days)})
    url = f"{BASE}/kbyg/spots/forecasts/tides?{params}"
    return get_json_cached(url, cache_key=f"tides_{spot_id}_{days}")
```

### scripts/surfline_favorites.py

```python
#!/usr/bin/env python3
"""Favorites summary (human summary + JSON).

Reads ~/.config/surfline/favorites.json.

Usage:
  surfline_favorites.py [--json] [--text] [--both]

Default: --both
"""

import json
import sys
from pathlib import Path

from surfline_client import kbyg_conditions

CONFIG = Path.home() / ".config" / "surfline" / "favorites.json"


def _pick_flag(argv: list[str]) -> str:
    if "--json" in argv:
        return "json"
    if "--text" in argv:
        return "text"
    return "both"


def _headline(payload: dict) -> str:
    try:
        d = (payload.get("data") or {})
        conds = d.get("conditions") or []
        if conds and isinstance(conds, list):
            h = (conds[0].get("headline") or "").strip()
            if h:
                return h
    except Exception:
        pass
    return "(no headline)"


def _score(headline: str) -> int:
    h = headline.lower()
    score = 0
    if "flat" in h or "lake" in h:
        score -= 3
    if "small" in h:
        score += 1
    if "fun" in h:
        score += 2
    if "good" in h:
        score += 3
    if "great" in h or "firing" in h:
        score += 5
    if "clean" in h:
        score += 2
    if "offshore" in h:
        score += 2
    if "onshore" in h:
        score -= 1
    return score


def main() -> int:
    mode = _pick_flag(sys.argv[1:])

    if not CONFIG.exists():
        msg = f"Missing {CONFIG}. Create it from references/favorites.json.example"
        if mode in ("text", "both"):
            print(msg)
        if mode in ("json", "both"):
            print(json.dumps({"error": msg}))
        return 2

    cfg = json.loads(CONFIG.read_text("utf-8"))
    spots = cfg.get("spots") or []
    if not spots:
        msg = "No spots in favorites.json"
        if mode in ("text", "both"):
            print(msg)
        if mode in ("json", "both"):
            print(json.dumps({"error": msg}))
        return 2

    rows = []
    for s in spots:
        spot_id = str(s.get("spotId") or "").strip()
        name = (s.get("name") or spot_id).strip()
        if not spot_id:
            continue
        c = kbyg_conditions(spot_id)
        h = _headline(c)
        rows.append({"spotId": spot_id, "name": name, "headline": h})

    # Preserve config order.
    if mode in ("text", "both"):
        lines = ["Surfline favorites:"]
        for r in rows:
            lines.append(f"- {r['name']}: {r['headline']}")
        print("\n".join(lines))

    if mode in ("json", "both"):
        print(json.dumps({"favorites": rows}, ensure_ascii=False))

    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except BrokenPipeError:
        raise SystemExit(0)
```

### scripts/surfline_report.py

```python
#!/usr/bin/env python3
"""One-spot report (human summary + JSON).

Usage:
  surfline_report.py <spotId> [--json] [--text] [--both]

Default: --both
"""

import json
import sys
from datetime import datetime

from surfline_client import kbyg_conditions, kbyg_tides, kbyg_wave, kbyg_wind


def _pick_flag(argv: list[str]) -> str:
    if "--json" in argv:
        return "json"
    if "--text" in argv:
        return "text"
    return "both"


def _fmt_local_day(ts: int, tz_offset_hours: int) -> str:
    # ts is UTC seconds. tz_offset_hours is e.g. -8.
    dt = datetime.utcfromtimestamp(ts)
    dt = dt.replace()  # naive utc
    # just show the provided forecastDay when available, else date from timestamp
    return dt.strftime("%Y-%m-%d")


def _headline_from_conditions(payload: dict) -> str:
    d = (payload.get("data") or {})
    conds = d.get("conditions") or []
    if conds and isinstance(conds, list):
        h = (conds[0].get("headline") or "").strip()
        if h:
            return h
    return "(no headline)"


# (score removed)

def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: surfline_report.py <spotId> [--json|--text|--both]")
        return 2

    spot_id = sys.argv[1]
    mode = _pick_flag(sys.argv[2:])

    conditions = kbyg_conditions(spot_id)
    wave = kbyg_wave(spot_id, days=2, interval_hours=1)
    wind = kbyg_wind(spot_id, days=2, interval_hours=1)
    tides = kbyg_tides(spot_id, days=2)

    headline = _headline_from_conditions(conditions)

    out = {
        "spotId": spot_id,
        "headline": headline,
        "raw": {
            "conditions": conditions,
            "wave": wave,
            "wind": wind,
            "tides": tides,
        },
    }

    if mode in ("text", "both"):
        # Keep short and stable.
        print(f"Spot {spot_id}: {headline}")

    if mode in ("json", "both"):
        print(json.dumps(out, ensure_ascii=False))

    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except BrokenPipeError:
        # allow piping to head
        raise SystemExit(0)
```

### scripts/surfline_search.py

```python
#!/usr/bin/env python3
"""Find Surfline spot ids using the public Surfline search endpoint."""

import sys
from surfline_client import search_spots


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: surfline_search.py <query>")
        return 2
    q = " ".join(sys.argv[1:])
    hits = search_spots(q)
    if not hits:
        print("No spot results.")
        return 1
    for h in hits:
        loc = f" ({h.latitude},{h.longitude})" if h.latitude is not None else ""
        print(f"{h.name}\t{h.spot_id}{loc}\t{h.url or ''}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

