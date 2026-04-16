---
name: radarr
description: Add and manage movies in a Radarr instance via its HTTP API (search/lookup movies, list quality profiles and root folders, add a movie by title/year or TMDB id, and trigger a search). Use when the user asks to add/request/download a movie via Radarr/Plex, or when automating Radarr-based media workflows.
---

# Radarr+

Request movies from chat and have them added to **Radarr** (with progress updates back in the same chat).

## What it looks like (example)

Here’s an example of the **single-message** poster card + caption users will receive when requesting a movie (poster attachment + trailer + rating):

![Example movie poster](https://image.tmdb.org/t/p/w185/nrmXQ0zcZUL8jFLrakWc90IR8z9.jpg)

Example message caption:

> **Shutter Island (2010)**
>
> ⭐ IMDb: 8.2/10
>
> 🎬 Trailer: https://www.youtube.com/watch?v=qdPw9x9h5CY
>
> Added to Radarr ✅ (Ultra-HD, /movies). I’ll post progress + “imported ✅” here.

## Setup (one-time)

1) Set secrets in `~/.openclaw/.env` (never commit these):

- `RADARR_URL=http://<host>:7878`
- `RADARR_API_KEY=...`

Optional (recommended for fewer questions later):
- `RADARR_DEFAULT_PROFILE=HD-1080p`
- `RADARR_DEFAULT_ROOT=/data/media/movies`

Optional (for the “rich” experience we’ll add next):
- `TMDB_API_KEY=...` (poster + trailer)
- `OMDB_API_KEY=...` (IMDb rating)
- `PLEX_URL=http://<plex-host>:32400`
- `PLEX_TOKEN=...`

2) Verify env + connectivity:

```bash
./skills/radarr/scripts/check_env.py
./skills/radarr/scripts/radarr.sh ping
```

If it fails, check:
- Radarr is reachable from the OpenClaw host
- API key is correct
- URL is correct (http vs https)

## Common tasks

### List available quality profiles

```bash
./skills/radarr/scripts/radarr.sh profiles
```

### List configured root folders

```bash
./skills/radarr/scripts/radarr.sh roots
```

### Lookup/search a movie

```bash
./skills/radarr/scripts/radarr.sh lookup --compact "inception"
./skills/radarr/scripts/radarr.sh lookup --compact "tmdb:603"
```

### Add a movie (preferred: TMDB id)

```bash
./skills/radarr/scripts/radarr.sh add --tmdb 603 --profile "HD-1080p" --root "/data/media/movies" --monitor --search
```

### Add a movie (by title; optionally prefer a year)

```bash
./skills/radarr/scripts/radarr.sh add --term "Dune" --year 2021 --profile "HD-1080p" --root "/data/media/movies" --monitor --search
```

## Chat workflow (recommended)

When the user says “request/add <movie>” (DM or group):

### 1) Lookup
Run:
- `./skills/radarr/scripts/radarr.sh lookup --compact "<movie>"`

If there are multiple plausible matches, ask the user to choose (year or TMDB id).

### 2) Resolve missing config by prompting
Resolve defaults from env (and fetch prompt options when missing):

```bash
./skills/radarr/scripts/resolve_defaults.py
```

If defaults are missing, prompt the user to pick one of the returned options:
- `options.profiles[]`
- `options.roots[]`

(If defaults exist, use them silently.)

### 3) Optional rich “movie card” (add-ins)
If `TMDB_API_KEY` is set, build a movie card:

```bash
./skills/radarr/scripts/movie_card.py --tmdb <id>
```

- If the output includes `posterUrl`, you can download it and attach it:

```bash
./skills/radarr/scripts/fetch_asset.py --url "<posterUrl>" --out "./outbound/radarr/<tmdbId>.jpg"
```

If `OMDB_API_KEY` is set and an IMDb id is known, the card will include IMDb rating.

### 4) Add to Radarr
Use TMDB when possible:

```bash
./skills/radarr/scripts/radarr.sh add --tmdb <id> --profile "<profile>" --root "<root>" --monitor --search
```

### 5) Track progress + notify in the same chat (Radarr-only, polling)
This skill provides a file-based tracker queue:

1) Enqueue tracking for the **same chat** where the request came from (DM or group):

```bash
./skills/radarr/scripts/enqueue_track.py --channel telegram --target "<chatId>" --movie-id <id> --title "<title>" --year <year>
```

2) A periodic dispatcher should run:

```bash
./skills/radarr/scripts/poll_and_queue.py
```

This will create outbox items under `./state/radarr/outbox/` that your OpenClaw cron runner can send.

### 6) Plex link (optional add-in)
If Plex is configured, try to produce a Plex web URL:

```bash
./skills/radarr/scripts/plex_link.py --title "<title>" --year <year>
```

## References

- Onboarding: `references/onboarding.md`
- Setup: `references/setup.md`
- API notes: `references/radarr-api-notes.md`

## [Additional Markdown]

### references/onboarding.md

# Radarr+ — Onboarding

Radarr+ lets you request movies from chat and have them added to **Radarr**.

It’s built to work with **Radarr only** (minimum setup), and supports optional add‑ins for a richer experience:
- **TMDB** → poster + trailer
- **OMDb** → IMDb rating
- **Plex** → “open in Plex” link after download/import

---

## 0) What you need

### Minimum (required)
- A working Radarr instance reachable from your OpenClaw host
- Radarr API key

### Optional add‑ins (recommended)
- TMDB API key (poster + trailer)
- OMDb API key (IMDb rating)
- Plex URL + token (Plex link)

---

## 1) Install

### From ClawHub (recommended)

```bash
clawhub install radarr-plus
```

---

## 2) Configure secrets (one-time)

Put secrets in **`~/.openclaw/.env`** (never commit this file).

### Required

```bash
RADARR_URL=http://<radarr-host>:7878
RADARR_API_KEY=xxxxxxxx
```

### Optional add-ins (recommended)

```bash
TMDB_API_KEY=xxxxxxxx
OMDB_API_KEY=xxxxxxxx

PLEX_URL=http://<plex-host>:32400
PLEX_TOKEN=xxxxxxxx
```

### Optional defaults (skip prompts)
If you set these, requests can be 1‑turn because the bot won’t need to ask which profile/root folder to use.

```bash
RADARR_DEFAULT_PROFILE=HD-1080p    # or an id
RADARR_DEFAULT_ROOT=/movies        # or an id
```

Restart OpenClaw to ensure env changes are picked up:

```bash
openclaw gateway restart
```

---

## 3) Quick self-test

```bash
cd /home/vishix/.openclaw/workspace

# Validate env vars
./skills/radarr/scripts/check_env.py

# Verify Radarr connectivity
./skills/radarr/scripts/radarr.sh ping

# See what profiles and roots Radarr offers
./skills/radarr/scripts/radarr.sh profiles
./skills/radarr/scripts/radarr.sh roots
```

---

## 4) How to use (chat)

### Request a movie (DM or group)
Examples:
- `Request Interstellar`
- `Add Dune 2021`

What happens:
1) The bot looks up the movie.
2) If there are multiple matches, it asks you to confirm the right one.
3) If you didn’t set defaults, it asks which **quality profile** (and root folder if multiple).
4) It adds the movie to Radarr and starts search.
5) It posts progress updates and a final “imported ✅” message **in the same chat**.

### Poster + trailer
If `TMDB_API_KEY` is configured, the bot can send a **single message** containing:
- poster image (attachment)
- trailer link
- rating (TMDB; IMDb if OMDb is configured)

---

## 5) Notifications & progress tracking

Radarr+ uses a polling dispatcher (no Radarr webhooks required):
- It tracks state changes (pending → downloading → imported)
- It posts updates to the **same chat** where the request was made

If you want fewer/no progress messages, we can tune it later to only notify on “imported”.

---

## 6) Common issues

### “Unauthorized” / can’t connect to Radarr
- Check `RADARR_API_KEY` is correct
- Ensure Radarr is reachable from the OpenClaw host (`RADARR_URL`)

### Poster/trailer not showing
- Confirm `TMDB_API_KEY` is set:
  - `./skills/radarr/scripts/check_env.py`

### IMDb rating missing
- Add `OMDB_API_KEY`

### Plex link missing
- Add `PLEX_URL` and `PLEX_TOKEN`

---

## 7) Privacy & safety

- Secrets are read from `~/.openclaw/.env` only.
- The skill is add-focused; it does not delete media.
- Group usage should be restricted to trusted users via OpenClaw allowlists.

### references/radarr-api-notes.md

# Radarr API quick notes

This skill uses Radarr's v3 API.

Base URL:
- `${RADARR_URL}` (example: `http://10.3.3.46:7878`)

Auth:
- Header: `X-Api-Key: ${RADARR_API_KEY}`

Endpoints used by the scripts:
- `GET /api/v3/system/status` — health/status
- `GET /api/v3/qualityprofile` — list profiles
- `GET /api/v3/rootfolder` — list root folders
- `GET /api/v3/movie/lookup?term=<term>` — search/lookup
  - term can be `tmdb:<id>` or a free-text title
- `POST /api/v3/movie` — add movie
  - include `qualityProfileId`, `rootFolderPath`, `monitored`, `addOptions.searchForMovie`
- `POST /api/v3/command` — trigger actions
  - `{"name":"MoviesSearch","movieIds":[<id>]}`

Notes:
- Some Radarr versions behave differently with `addOptions.searchForMovie`. The script also triggers a `MoviesSearch` command after adding when `--search` is set.

### references/setup.md

# Radarr+ — Setup & configuration

This skill is designed to be easy to install and configure without committing any secrets.

## Install

### Option A — Install from ClawHub (recommended)

```bash
clawhub install radarr
```

### Option B — Install from a local folder

Copy the `radarr/` skill folder into your OpenClaw workspace skills directory.

## Configure (one-time)

Set env vars in `~/.openclaw/.env`:

Required:
- `RADARR_URL=http://<host>:7878`
- `RADARR_API_KEY=...`

Optional defaults (recommended):
- `RADARR_DEFAULT_PROFILE=HD-1080p`  (name or id)
- `RADARR_DEFAULT_ROOT=/data/media/movies` (path or id)

If defaults are not set, the assistant will prompt you to choose a profile/root at request time.

Optional add-ins (recommended):
- `TMDB_API_KEY=...` (poster + trailer)
- `OMDB_API_KEY=...` (IMDb rating)
- `PLEX_URL=http://<plex-host>:32400` (Plex link)
- `PLEX_TOKEN=...` (Plex link)

Reload OpenClaw if needed:

```bash
openclaw gateway restart
```

## Quick self-test

```bash
# ensure env vars are visible
./skills/radarr/scripts/check_env.py

# check Radarr connectivity
./skills/radarr/scripts/radarr.sh ping

# list profiles/root folders (use these values when adding)
./skills/radarr/scripts/radarr.sh profiles
./skills/radarr/scripts/radarr.sh roots
```

## Common pitfalls

- Wrong URL scheme (http vs https)
- API key pasted with whitespace
- Radarr is not reachable from the OpenClaw host (LAN routing/firewall)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vishalchaudhary",
  "slug": "radarr-plus",
  "displayName": "Radarr+",
  "latest": {
    "version": "0.1.7",
    "publishedAt": 1770137634453,
    "commit": "https://github.com/clawdbot/skills/commit/1d39e42be87f6719c56eac8cfaa728b10a61908b"
  },
  "history": []
}
```

### scripts/check_env.py

```python
#!/usr/bin/env python3
"""Validate required environment variables for the radarr skill.

Usage:
  ./skills/radarr/scripts/check_env.py

Exit codes:
  0 = ok
  2 = missing required vars
"""

from __future__ import annotations

import os
import sys

REQUIRED = [
    "RADARR_URL",
    "RADARR_API_KEY",
]

OPTIONAL = [
    "RADARR_DEFAULT_PROFILE",
    "RADARR_DEFAULT_ROOT",
    "TMDB_API_KEY",
    "OMDB_API_KEY",
    "PLEX_URL",
    "PLEX_TOKEN",
]


def main() -> int:
    missing = [k for k in REQUIRED if not os.environ.get(k)]

    if missing:
        print("Missing required env vars:")
        for k in missing:
            print(f"- {k}")
        print("\nSet them in: ~/.openclaw/.env")
        print("Example:\n  RADARR_URL=http://10.0.0.2:7878\n  RADARR_API_KEY=...\n")
        return 2

    print("Radarr skill env looks OK.")
    print("Required:")
    for k in REQUIRED:
        v = os.environ.get(k, "")
        shown = v if k.endswith("URL") else ("<set>" if v else "<missing>")
        print(f"- {k}={shown}")

    print("\nOptional (for the full experience):")
    for k in OPTIONAL:
        v = os.environ.get(k)
        print(f"- {k}={'<set>' if v else '<not set>'}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/enqueue_track.py

```python
#!/usr/bin/env python3
"""Enqueue a Radarr movie tracking job.

This writes a track file under workspace/state/radarr/tracks.

Usage:
  ./skills/radarr/scripts/enqueue_track.py \
    --channel telegram \
    --target -100123... \
    --movie-id 123 \
    --title "Dune" \
    --year 2021

Output JSON: {"ok": true, "path": "..."}
"""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import time


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(prog="enqueue_track")
    ap.add_argument("--channel", required=True)
    ap.add_argument("--target", required=True)
    ap.add_argument("--movie-id", type=int, required=True)
    ap.add_argument("--title")
    ap.add_argument("--year", type=int)
    ap.add_argument("--workspace", default=os.getcwd(), help="Workspace root (default: cwd)")
    args = ap.parse_args(argv)

    root = pathlib.Path(args.workspace)
    tracks = root / "state" / "radarr" / "tracks"
    tracks.mkdir(parents=True, exist_ok=True)

    payload = {
        "createdAt": int(time.time()),
        "channel": args.channel,
        "target": str(args.target),
        "movieId": args.movie_id,
        "title": args.title,
        "year": args.year,
        "lastState": None,
        "done": False,
    }

    path = tracks / f"{args.movie_id}.json"
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(json.dumps({"ok": True, "path": str(path)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(os.sys.argv[1:]))
```

### scripts/fetch_asset.py

```python
#!/usr/bin/env python3
"""Download a remote asset (e.g., TMDB poster) to a local file.

Usage:
  ./skills/radarr/scripts/fetch_asset.py --url <url> --out <path>

Prints JSON: {"ok": true, "path": "..."}
"""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import urllib.request


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(prog="fetch_asset")
    ap.add_argument("--url", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args(argv)

    out_path = pathlib.Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    req = urllib.request.Request(args.url, headers={"User-Agent": "openclaw-radarr-skill"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = resp.read()

    out_path.write_bytes(data)

    print(json.dumps({"ok": True, "path": str(out_path)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(os.sys.argv[1:]))
```

### scripts/movie_card.py

```python
#!/usr/bin/env python3
"""Build a rich movie card (poster/trailer/rating) with graceful degradation.

This script is intentionally dependency-light (stdlib only).

Inputs:
- A TMDB id, OR a free-text title (+ optional year)

Data sources:
- TMDB (optional): poster + trailer + overview + TMDB rating
  env: TMDB_API_KEY
- OMDb (optional): IMDb rating
  env: OMDB_API_KEY

Output:
- JSON payload suitable for chat rendering.

Note: This script does NOT send messages; it only prepares metadata.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import urllib.parse
import urllib.request

TMDB_IMAGE_BASE = "https://image.tmdb.org/t/p/"


def _get(url: str, headers: dict | None = None, timeout: int = 30, retries: int = 2):
    # TMDB sometimes resets connections; use a UA and retry a couple times.
    base_headers = {"User-Agent": "openclaw-radarr-skill"}
    if headers:
        base_headers.update(headers)

    last_err = None
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers=base_headers)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                raw = resp.read()
            return json.loads(raw.decode("utf-8"))
        except Exception as e:
            last_err = e
            if attempt >= retries:
                raise
    raise last_err


def _tmdb_key() -> str | None:
    return os.environ.get("TMDB_API_KEY")


def _omdb_key() -> str | None:
    return os.environ.get("OMDB_API_KEY")


def tmdb_search(title: str, year: int | None = None) -> dict | None:
    key = _tmdb_key()
    if not key:
        return None
    params = {"api_key": key, "query": title}
    if year:
        params["year"] = str(year)
    url = "https://api.themoviedb.org/3/search/movie?" + urllib.parse.urlencode(params)
    data = _get(url)
    results = data.get("results") or []
    if not results:
        return None
    return results[0]


def tmdb_details(tmdb_id: int) -> dict | None:
    key = _tmdb_key()
    if not key:
        return None
    url = f"https://api.themoviedb.org/3/movie/{tmdb_id}?" + urllib.parse.urlencode(
        {"api_key": key, "append_to_response": "external_ids"}
    )
    return _get(url)


def tmdb_videos(tmdb_id: int) -> list[dict] | None:
    key = _tmdb_key()
    if not key:
        return None
    url = f"https://api.themoviedb.org/3/movie/{tmdb_id}/videos?" + urllib.parse.urlencode({"api_key": key})
    return (_get(url).get("results") or [])


def pick_trailer_url(videos: list[dict] | None) -> str | None:
    if not videos:
        return None

    def score(v: dict) -> int:
        t = (v.get("type") or "").lower()
        site = (v.get("site") or "").lower()
        name = (v.get("name") or "").lower()
        s = 0
        if site == "youtube":
            s += 10
        if t == "trailer":
            s += 10
        if "official" in name:
            s += 2
        return s

    best = max(videos, key=score)
    if (best.get("site") or "").lower() == "youtube" and best.get("key"):
        return f"https://www.youtube.com/watch?v={best['key']}"
    return None


def omdb_rating(imdb_id: str) -> dict | None:
    key = _omdb_key()
    if not key:
        return None
    params = {"apikey": key, "i": imdb_id}
    url = "https://www.omdbapi.com/?" + urllib.parse.urlencode(params)
    data = _get(url)
    if (data.get("Response") or "").lower() == "false":
        return None
    return {
        "imdbRating": data.get("imdbRating"),
        "imdbVotes": data.get("imdbVotes"),
        "rated": data.get("Rated"),
        "runtime": data.get("Runtime"),
        "genres": data.get("Genre"),
        "awards": data.get("Awards"),
    }


def _year_from_date(date_str: str | None) -> int | None:
    if not date_str:
        return None
    m = re.match(r"^(\d{4})", date_str)
    return int(m.group(1)) if m else None


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(prog="movie_card")
    ap.add_argument("--tmdb", type=int, help="TMDB id")
    ap.add_argument("--title", help="Movie title")
    ap.add_argument("--year", type=int, help="Prefer match with this year")
    ap.add_argument("--poster-size", default="w500", help="TMDB poster size (default: w500)")

    args = ap.parse_args(argv)

    tmdb_id = args.tmdb

    # If TMDB key exists and we only have title/year, try to resolve to tmdb id.
    if not tmdb_id and args.title and _tmdb_key():
        hit = tmdb_search(args.title, args.year)
        if hit and hit.get("id"):
            tmdb_id = int(hit["id"])

    details = tmdb_details(tmdb_id) if tmdb_id else None
    videos = tmdb_videos(tmdb_id) if tmdb_id else None

    title = None
    year = None
    overview = None
    poster_url = None
    tmdb_vote = None
    imdb_id = None

    if details:
        title = details.get("title")
        year = _year_from_date(details.get("release_date"))
        overview = details.get("overview")
        tmdb_vote = details.get("vote_average")
        imdb_id = (details.get("external_ids") or {}).get("imdb_id") or details.get("imdb_id")
        poster_path = details.get("poster_path")
        if poster_path:
            poster_url = f"{TMDB_IMAGE_BASE}{args.poster_size}{poster_path}"

    # Fallback to provided title/year
    if not title and args.title:
        title = args.title
    if not year and args.year:
        year = args.year

    trailer_url = pick_trailer_url(videos)

    imdb = omdb_rating(imdb_id) if imdb_id else None

    out = {
        "title": title,
        "year": year,
        "tmdbId": tmdb_id,
        "imdbId": imdb_id,
        "overview": overview,
        "posterUrl": poster_url,
        "trailerUrl": trailer_url,
        "ratings": {
            "imdb": imdb,
            "tmdbVoteAverage": tmdb_vote,
        },
        "capabilities": {
            "tmdb": bool(_tmdb_key()),
            "omdb": bool(_omdb_key()),
        },
    }

    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(os.sys.argv[1:]))
```

### scripts/plex_link.py

```python
#!/usr/bin/env python3
"""Find a movie in Plex and produce a web URL.

Env (optional add-in):
- PLEX_URL (e.g. http://plex:32400)
- PLEX_TOKEN

Usage:
  ./skills/radarr/scripts/plex_link.py --title "Dune" --year 2021

Outputs JSON with either:
- {"found": true, "url": "...", "ratingKey": "..."}
- {"found": false, "url": "<fallback search url>"}
"""

from __future__ import annotations

import argparse
import json
import os
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET


def _env(name: str) -> str | None:
    v = os.environ.get(name)
    return v if v else None


def _plex_base() -> str | None:
    url = _env("PLEX_URL")
    return url.rstrip("/") if url else None


def _token() -> str | None:
    return _env("PLEX_TOKEN")


def _get_xml(path: str, params: dict | None = None) -> ET.Element | None:
    base = _plex_base()
    token = _token()
    if not base or not token:
        return None

    url = base + path
    q = dict(params or {})
    q["X-Plex-Token"] = token
    url = url + "?" + urllib.parse.urlencode(q)

    req = urllib.request.Request(url, headers={"Accept": "application/xml"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        raw = resp.read().decode("utf-8", errors="replace")
    return ET.fromstring(raw)


def _machine_id() -> str | None:
    root = _get_xml("/")
    if root is None:
        return None
    return root.attrib.get("machineIdentifier")


def _fallback_search_url(title: str) -> str | None:
    base = _plex_base()
    if not base:
        return None
    # This opens Plex Web, then user can search.
    return f"{base}/web/index.html#!/search?query={urllib.parse.quote(title)}"


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(prog="plex_link")
    ap.add_argument("--title", required=True)
    ap.add_argument("--year", type=int)
    args = ap.parse_args(argv)

    base = _plex_base()
    token = _token()
    if not base or not token:
        print(json.dumps({"found": False, "url": None, "reason": "PLEX_URL/PLEX_TOKEN not set"}))
        return 0

    machine = _machine_id()

    root = _get_xml("/search", params={"query": args.title})
    if root is None:
        print(json.dumps({"found": False, "url": _fallback_search_url(args.title)}))
        return 0

    best = None
    for el in root.findall(".//Video"):
        if (el.attrib.get("type") or "").lower() != "movie":
            continue
        if args.year is not None:
            try:
                if int(el.attrib.get("year") or 0) != args.year:
                    continue
            except ValueError:
                pass
        best = el
        break

    if not best:
        print(json.dumps({"found": False, "url": _fallback_search_url(args.title)}))
        return 0

    rating_key = best.attrib.get("ratingKey")
    if not rating_key:
        print(json.dumps({"found": False, "url": _fallback_search_url(args.title)}))
        return 0

    # A stable Plex web details URL (works in browsers).
    # key must be URL-encoded; ratingKey lives under /library/metadata/<id>
    details_key = f"/library/metadata/{rating_key}"
    if machine:
        url = (
            f"{base}/web/index.html#!/server/{machine}/details?key="
            + urllib.parse.quote(details_key, safe="")
        )
    else:
        url = _fallback_search_url(args.title)

    print(json.dumps({"found": True, "url": url, "ratingKey": rating_key}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(os.sys.argv[1:]))
```

### scripts/poll_and_queue.py

```python
#!/usr/bin/env python3
"""Poll tracked Radarr movies and queue outbound notifications.

Design:
- Reads: workspace/state/radarr/tracks/*.json
- Writes: workspace/state/radarr/outbox/*.json

Outbox item schema:
{
  "channel": "telegram",
  "target": "-100..." | "384...",
  "text": "...",
  "attachment": null | "/path/to/file"
}

This script *updates* track files when it queues a notification.
It avoids spamming by only notifying on state changes.

Optional add-in:
- If PLEX_URL + PLEX_TOKEN are set, will attempt to generate a Plex link when imported.
"""

from __future__ import annotations

import json
import os
import pathlib
import subprocess
import time
import uuid

WORKSPACE = pathlib.Path(os.environ.get("OPENCLAW_WORKSPACE", os.getcwd()))
STATE_DIR = WORKSPACE / "state" / "radarr"
TRACKS_DIR = STATE_DIR / "tracks"
OUTBOX_DIR = STATE_DIR / "outbox"


def _load_json(path: pathlib.Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _write_json(path: pathlib.Path, obj: dict):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _queue_message(channel: str, target: str, text: str, attachment: str | None = None):
    OUTBOX_DIR.mkdir(parents=True, exist_ok=True)
    item = {
        "id": str(uuid.uuid4()),
        "ts": int(time.time()),
        "channel": channel,
        "target": str(target),
        "text": text,
        "attachment": attachment,
    }
    path = OUTBOX_DIR / f"{item['ts']}-{item['id']}.json"
    _write_json(path, item)


def _run_json(cmd: list[str]) -> dict | None:
    try:
        out = subprocess.check_output(cmd, stderr=subprocess.STDOUT, text=True)
    except subprocess.CalledProcessError as e:
        return {"error": True, "output": e.output}

    out = out.strip()
    if not out:
        return None
    return json.loads(out)


def _plex_link(title: str | None, year: int | None) -> str | None:
    if not os.environ.get("PLEX_URL") or not os.environ.get("PLEX_TOKEN"):
        return None
    if not title:
        return None
    cmd = [
        "python3",
        str(WORKSPACE / "skills" / "radarr" / "scripts" / "plex_link.py"),
        "--title",
        title,
    ]
    if year is not None:
        cmd += ["--year", str(year)]

    res = _run_json(cmd)
    if not res or not res.get("found"):
        return None
    return res.get("url")


def main() -> int:
    if not TRACKS_DIR.exists():
        return 0

    for path in sorted(TRACKS_DIR.glob("*.json")):
        track = _load_json(path)
        if track.get("done"):
            continue

        movie_id = int(track["movieId"])
        channel = track.get("channel") or "telegram"
        target = str(track.get("target"))

        # Poll status
        status_cmd = [
            "python3",
            str(WORKSPACE / "skills" / "radarr" / "scripts" / "radarr_status.py"),
            "--movie-id",
            str(movie_id),
        ]
        status = _run_json(status_cmd)
        if not status or status.get("error"):
            # avoid loops; just skip
            continue

        state = status.get("state")
        progress = status.get("progress")
        title = status.get("title") or track.get("title")
        year = status.get("year") or track.get("year")

        last_state = track.get("lastState")

        if state != last_state:
            # Compose notification text
            label = f"{title} ({year})" if title and year else (title or f"movieId {movie_id}")
            if state == "pending":
                text = f"⏳ Radarr: queued request for {label}."
            elif state == "downloading" or state == "queued":
                pct = f" ({int(progress*100)}%)" if isinstance(progress, (int, float)) else ""
                text = f"⬇️ Radarr: downloading {label}{pct}."
            elif state == "imported":
                plex = _plex_link(title, year)
                if plex:
                    text = f"✅ Radarr: downloaded & imported {label}.\n▶️ Plex: {plex}"
                else:
                    text = f"✅ Radarr: downloaded & imported {label}."
            else:
                text = f"ℹ️ Radarr: {label} state: {state}."

            _queue_message(channel, target, text)

            track["lastState"] = state
            track["title"] = title
            track["year"] = year
            if state == "imported":
                track["done"] = True

            _write_json(path, track)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/radarr.py

```python
#!/usr/bin/env python3
"""Radarr helper CLI.

Uses env vars:
- RADARR_URL (e.g. http://10.0.0.2:7878)
- RADARR_API_KEY

Supports:
- search/lookup
- list profiles/root folders
- add a movie by tmdbId or by lookup term

Designed to be called from OpenClaw skills via exec.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.parse
import urllib.request


def _env(name: str) -> str:
    v = os.environ.get(name)
    if not v:
        raise SystemExit(f"Missing env var {name}. Set it in ~/.openclaw/.env")
    return v


def _base_url() -> str:
    url = _env("RADARR_URL").rstrip("/")
    return url


def _api_key() -> str:
    return _env("RADARR_API_KEY")


def _request(path: str, *, method: str = "GET", params: dict | None = None, body: dict | None = None):
    base = _base_url()
    url = base + path
    if params:
        qs = urllib.parse.urlencode(params)
        url = url + ("?" if "?" not in url else "&") + qs

    headers = {
        "X-Api-Key": _api_key(),
        "Accept": "application/json",
    }

    data = None
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        headers["Content-Type"] = "application/json"

    req = urllib.request.Request(url, method=method, headers=headers, data=data)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read()
            if not raw:
                return None
            return json.loads(raw.decode("utf-8"))
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", errors="replace")
        raise SystemExit(f"Radarr API error {e.code} {e.reason} for {method} {url}\n{raw}")


def _print(obj):
    print(json.dumps(obj, indent=2, ensure_ascii=False))


def cmd_ping(_args):
    # Radarr doesn't have a canonical /ping across all versions; /api/v3/system/status is reliable.
    _print(_request("/api/v3/system/status"))


def cmd_profiles(_args):
    _print(_request("/api/v3/qualityprofile"))


def cmd_roots(_args):
    _print(_request("/api/v3/rootfolder"))


def cmd_lookup(args):
    term = args.term
    # Radarr expects term like "tmdb:603" or "inception".
    res = _request("/api/v3/movie/lookup", params={"term": term})
    # Keep output compact by default
    if args.compact:
        out = []
        for m in res or []:
            out.append(
                {
                    "title": m.get("title"),
                    "year": m.get("year"),
                    "tmdbId": m.get("tmdbId"),
                    "imdbId": m.get("imdbId"),
                    "titleSlug": m.get("titleSlug"),
                }
            )
        _print(out)
        return
    _print(res)


def _find_profile_id(name_or_id: str | None) -> int | None:
    if not name_or_id:
        return None
    try:
        return int(name_or_id)
    except ValueError:
        pass

    profiles = _request("/api/v3/qualityprofile") or []
    needle = name_or_id.strip().lower()
    for p in profiles:
        if (p.get("name") or "").strip().lower() == needle:
            return int(p["id"])
    raise SystemExit(
        f"Quality profile not found: {name_or_id}. Use `profiles` to list available profiles."
    )


def _find_root_path(path_or_id: str | None) -> str | None:
    if not path_or_id:
        return None

    roots = _request("/api/v3/rootfolder") or []

    # If numeric, treat as id
    try:
        root_id = int(path_or_id)
        for r in roots:
            if int(r.get("id")) == root_id:
                return r.get("path")
        raise SystemExit(f"Root folder id not found: {root_id}. Use `roots` to list.")
    except ValueError:
        pass

    # Otherwise treat as a path
    pnorm = path_or_id.rstrip("/")
    for r in roots:
        if (r.get("path") or "").rstrip("/") == pnorm:
            return r.get("path")

    raise SystemExit(
        f"Root folder path not found in Radarr: {path_or_id}. Use `roots` to list configured root folders."
    )


def cmd_add(args):
    if not args.tmdb and not args.term:
        raise SystemExit("Provide --tmdb <id> or --term <lookup term>")

    profile_id = _find_profile_id(args.profile)
    root_path = _find_root_path(args.root)

    if args.tmdb:
        term = f"tmdb:{args.tmdb}"
        matches = _request("/api/v3/movie/lookup", params={"term": term}) or []
    else:
        matches = _request("/api/v3/movie/lookup", params={"term": args.term}) or []

    if not matches:
        raise SystemExit("No matches found.")

    # If multiple matches and no explicit tmdb, try to choose best by year if provided.
    selected = None
    if args.tmdb:
        for m in matches:
            if int(m.get("tmdbId") or 0) == int(args.tmdb):
                selected = m
                break
    if selected is None and args.year is not None:
        for m in matches:
            if m.get("year") == args.year:
                selected = m
                break
    if selected is None:
        selected = matches[0]

    # Enrich payload per Radarr requirements
    movie = dict(selected)

    # Required-ish fields for POST /movie
    movie["qualityProfileId"] = profile_id if profile_id is not None else movie.get("qualityProfileId")
    movie["rootFolderPath"] = root_path if root_path is not None else movie.get("rootFolderPath")
    movie["monitored"] = bool(args.monitor)

    if not movie.get("qualityProfileId"):
        raise SystemExit("Missing qualityProfileId. Provide --profile or set a default in Radarr.")
    if not movie.get("rootFolderPath"):
        raise SystemExit("Missing rootFolderPath. Provide --root or set a default in Radarr.")

    # Radarr expects addOptions in the POST body.
    movie["addOptions"] = {
        "monitor": "movieOnly",
        "searchForMovie": bool(args.search),
    }

    created = _request("/api/v3/movie", method="POST", body=movie)

    # Optionally trigger a search command as well (in case Radarr ignores addOptions on some setups)
    if args.search and created and created.get("id"):
        _request(
            "/api/v3/command",
            method="POST",
            body={"name": "MoviesSearch", "movieIds": [created["id"]]},
        )

    _print(
        {
            "added": True,
            "title": created.get("title") if created else movie.get("title"),
            "year": created.get("year") if created else movie.get("year"),
            "tmdbId": created.get("tmdbId") if created else movie.get("tmdbId"),
            "id": created.get("id") if created else None,
            "monitored": created.get("monitored") if created else movie.get("monitored"),
            "rootFolderPath": created.get("rootFolderPath") if created else movie.get("rootFolderPath"),
            "qualityProfileId": created.get("qualityProfileId") if created else movie.get("qualityProfileId"),
        }
    )


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(prog="radarr")
    sub = p.add_subparsers(dest="cmd", required=True)

    sp = sub.add_parser("ping", help="Show Radarr system status")
    sp.set_defaults(func=cmd_ping)

    sp = sub.add_parser("profiles", help="List quality profiles")
    sp.set_defaults(func=cmd_profiles)

    sp = sub.add_parser("roots", help="List root folders")
    sp.set_defaults(func=cmd_roots)

    sp = sub.add_parser("lookup", help="Lookup movies")
    sp.add_argument("term", help='Lookup term, e.g. "inception" or "tmdb:603"')
    sp.add_argument("--compact", action="store_true", help="Print compact list")
    sp.set_defaults(func=cmd_lookup)

    sp = sub.add_parser("add", help="Add a movie")
    sp.add_argument("--tmdb", type=int, help="TMDB id")
    sp.add_argument("--term", help="Lookup term (title)")
    sp.add_argument("--year", type=int, help="Prefer match with this year")
    sp.add_argument("--profile", help="Quality profile name or id")
    sp.add_argument("--root", help="Root folder path or id")
    sp.add_argument("--monitor", action="store_true", help="Monitor movie")
    sp.add_argument("--search", action="store_true", help="Start search after adding")
    sp.set_defaults(func=cmd_add)

    args = p.parse_args(argv)
    args.func(args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
```

### scripts/radarr.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Thin wrapper so the skill can call a stable entrypoint.
# Requires: RADARR_URL, RADARR_API_KEY in environment.

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
python3 "$DIR/radarr.py" "$@"
```

### scripts/radarr_request.py

```python
#!/usr/bin/env python3
"""Interactive movie request helper.

This script is designed to be called by the assistant during chat.
It does NOT send messages; it outputs structured JSON that the assistant can turn into chat prompts.

Inputs:
- --query "<title>" (optional: include year)
- or --tmdb <id>

Behavior:
- Uses Radarr lookup to find candidates (works with Radarr only).
- If TMDB_API_KEY/OMDB_API_KEY exist, it can build a richer card via movie_card.py.
- Resolves defaults if RADARR_DEFAULT_PROFILE / RADARR_DEFAULT_ROOT are set.
- Otherwise returns the available profile/root options so the assistant can prompt the user.

Output JSON:
{
  "intent": "request",
  "candidates": [...],
  "needs": {"profile": bool, "root": bool, "selection": bool},
  "options": {"profiles": [...], "roots": [...]},
  "selected": { ... } | null,
  "card": { ... } | null
}

"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess


def _run_json(cmd: list[str]) -> object:
    out = subprocess.check_output(cmd, stderr=subprocess.STDOUT, text=True)
    out = out.strip()
    return json.loads(out) if out else None


def _radarr(cmd_args: list[str]) -> object:
    # Call radarr.py directly to avoid shell-quoting issues.
    return _run_json(["python3", "/home/vishix/.openclaw/workspace/skills/radarr/scripts/radarr.py", *cmd_args])


def _env(name: str) -> str | None:
    v = os.environ.get(name)
    return v if v else None


def _parse_query(q: str) -> tuple[str, int | None]:
    # Extract trailing year like "Dune 2021" or "Dune (2021)"
    m = re.search(r"\(?\b(19\d{2}|20\d{2})\b\)?\s*$", q.strip())
    if m:
        year = int(m.group(1))
        title = q[: m.start()].strip()
        if title:
            return title, year
    return q.strip(), None


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(prog="radarr_request")
    ap.add_argument("--query", help="Movie title, optionally with year")
    ap.add_argument("--tmdb", type=int, help="TMDB id")
    args = ap.parse_args(argv)

    if not args.query and not args.tmdb:
        raise SystemExit("Provide --query or --tmdb")

    # candidates
    if args.tmdb:
        candidates = _radarr(["lookup", "--compact", f"tmdb:{args.tmdb}"])
    else:
        title, year = _parse_query(args.query)
        candidates = _radarr(["lookup", "--compact", title])
        # keep year hint in selected logic later

    candidates = candidates or []

    selection_needed = len(candidates) != 1
    selected = candidates[0] if len(candidates) == 1 else None

    # profile/root defaults
    default_profile = _env("RADARR_DEFAULT_PROFILE")
    default_root = _env("RADARR_DEFAULT_ROOT")

    needs_profile = default_profile is None
    needs_root = default_root is None

    profiles = None
    roots = None

    if needs_profile:
        profiles = _radarr(["profiles"])
    if needs_root:
        roots = _radarr(["roots"])

    # optional card (only if tmdb add-in available AND selected has tmdbId)
    card = None
    if selected and selected.get("tmdbId") and (os.environ.get("TMDB_API_KEY") or os.environ.get("OMDB_API_KEY")):
        cmd = [
            "python3",
            "/home/vishix/.openclaw/workspace/skills/radarr/scripts/movie_card.py",
            "--tmdb",
            str(selected["tmdbId"]),
        ]
        try:
            card = _run_json(cmd)
        except Exception:
            card = None

    out = {
        "intent": "request",
        "candidates": candidates,
        "needs": {"selection": selection_needed, "profile": needs_profile, "root": needs_root},
        "options": {
            "profiles": [{"id": p.get("id"), "name": p.get("name")} for p in (profiles or [])] if profiles else None,
            "roots": [{"id": r.get("id"), "path": r.get("path")} for r in (roots or [])] if roots else None,
        },
        "selected": selected,
        "card": card,
        "defaults": {"profile": default_profile, "root": default_root},
    }

    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(os.sys.argv[1:]))
```

### scripts/radarr_status.py

```python
#!/usr/bin/env python3
"""Single-shot Radarr status for a movie.

Env:
- RADARR_URL
- RADARR_API_KEY

Usage:
  ./skills/radarr/scripts/radarr_status.py --movie-id 123

Output JSON:
{
  "movieId": 123,
  "title": "...",
  "year": 2021,
  "state": "pending|downloading|imported",
  "progress": 0.0..1.0|null,
  "queue": { ... } | null
}
"""

from __future__ import annotations

import argparse
import json
import os
import urllib.parse
import urllib.request


def _env(name: str) -> str:
    v = os.environ.get(name)
    if not v:
        raise SystemExit(f"Missing env var {name}. Set it in ~/.openclaw/.env")
    return v


def _base_url() -> str:
    return _env("RADARR_URL").rstrip("/")


def _api_key() -> str:
    return _env("RADARR_API_KEY")


def _get(path: str, params: dict | None = None):
    url = _base_url() + path
    if params:
        url += "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"X-Api-Key": _api_key(), "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        raw = resp.read()
    return json.loads(raw.decode("utf-8")) if raw else None


def _queue_record(movie_id: int):
    data = _get("/api/v3/queue", params={"page": 1, "pageSize": 200})
    records = (data or {}).get("records") if isinstance(data, dict) else data
    if not records:
        return None
    for r in records:
        if r.get("movieId") == movie_id:
            return r
    return None


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(prog="radarr_status")
    ap.add_argument("--movie-id", type=int, required=True)
    args = ap.parse_args(argv)

    movie = _get(f"/api/v3/movie/{args.movie_id}") or {}
    q = _queue_record(args.movie_id)

    state = "pending"
    progress = None

    if q:
        state = (q.get("status") or "downloading").lower()
        sizeleft = q.get("sizeleft")
        size = q.get("size")
        if isinstance(sizeleft, (int, float)) and isinstance(size, (int, float)) and size > 0:
            progress = max(0.0, min(1.0, (size - sizeleft) / size))
    elif movie.get("hasFile"):
        state = "imported"

    out = {
        "movieId": args.movie_id,
        "title": movie.get("title"),
        "year": movie.get("year"),
        "state": state,
        "progress": progress,
        "queue": q,
    }
    print(json.dumps(out, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(os.sys.argv[1:]))
```

### scripts/radarr_track.py

```python
#!/usr/bin/env python3
"""Track Radarr download/import progress by polling.

This is the v1 approach (no Radarr webhooks required).

Env:
- RADARR_URL
- RADARR_API_KEY

Usage:
  ./skills/radarr/scripts/radarr_track.py --movie-id 123 --interval 20 --timeout 7200

Behavior:
- Polls Radarr queue and emits JSON "events" on state changes.
- Terminates when the movie is imported (best-effort) or timeout.

Output:
- JSON lines (one per event) for easy consumption.
"""

from __future__ import annotations

import argparse
import json
import os
import time
import urllib.parse
import urllib.request


def _env(name: str) -> str:
    v = os.environ.get(name)
    if not v:
        raise SystemExit(f"Missing env var {name}. Set it in ~/.openclaw/.env")
    return v


def _base_url() -> str:
    return _env("RADARR_URL").rstrip("/")


def _api_key() -> str:
    return _env("RADARR_API_KEY")


def _request(path: str, *, params: dict | None = None):
    url = _base_url() + path
    if params:
        url += "?" + urllib.parse.urlencode(params)

    req = urllib.request.Request(
        url,
        headers={"X-Api-Key": _api_key(), "Accept": "application/json"},
        method="GET",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        raw = resp.read()
    return json.loads(raw.decode("utf-8")) if raw else None


def _emit(evt: dict):
    print(json.dumps(evt, ensure_ascii=False))


def _queue_for_movie(movie_id: int):
    data = _request("/api/v3/queue", params={"page": 1, "pageSize": 200})
    records = (data or {}).get("records") if isinstance(data, dict) else data
    if not records:
        return []
    out = []
    for r in records:
        mid = r.get("movieId")
        if mid == movie_id:
            out.append(r)
    return out


def _movie_details(movie_id: int):
    return _request(f"/api/v3/movie/{movie_id}")


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(prog="radarr_track")
    ap.add_argument("--movie-id", type=int, required=True)
    ap.add_argument("--interval", type=int, default=20)
    ap.add_argument("--timeout", type=int, default=7200)
    args = ap.parse_args(argv)

    start = time.time()
    last_state = None

    movie = _movie_details(args.movie_id)
    _emit({"event": "start", "movieId": args.movie_id, "title": movie.get("title"), "year": movie.get("year")})

    while True:
        if time.time() - start > args.timeout:
            _emit({"event": "timeout", "movieId": args.movie_id})
            return 2

        # Heuristic states:
        # - If queue has entry: downloading (progress available)
        # - If queue empty and movie has file: imported
        q = _queue_for_movie(args.movie_id)

        state = None
        progress = None
        if q:
            # Prefer the first record.
            r = q[0]
            state = (r.get("status") or "downloading").lower()
            sizeleft = r.get("sizeleft")
            size = r.get("size")
            if isinstance(sizeleft, (int, float)) and isinstance(size, (int, float)) and size > 0:
                progress = max(0.0, min(1.0, (size - sizeleft) / size))
        else:
            movie = _movie_details(args.movie_id)
            if movie.get("hasFile"):
                state = "imported"
            else:
                state = "pending"

        if state != last_state:
            _emit({"event": "state", "movieId": args.movie_id, "state": state, "progress": progress})
            last_state = state

        if state == "imported":
            _emit({"event": "done", "movieId": args.movie_id})
            return 0

        time.sleep(max(5, args.interval))


if __name__ == "__main__":
    raise SystemExit(main(os.sys.argv[1:]))
```

### scripts/resolve_defaults.py

```python
#!/usr/bin/env python3
"""Resolve Radarr defaults (profile/root) from env, with validation.

Env (optional):
- RADARR_DEFAULT_PROFILE (name or id)
- RADARR_DEFAULT_ROOT (path or id)

Output JSON:
{
  "profile": {"id": 4, "name": "HD-1080p"} | null,
  "root": {"id": 2, "path": "/movies"} | null,
  "needs": {"profile": bool, "root": bool},
  "options": {"profiles": [...], "roots": [...]}
}

If defaults are missing, includes options for prompting.
"""

from __future__ import annotations

import json
import os
import subprocess


def _run_json(cmd: list[str]) -> object:
    out = subprocess.check_output(cmd, stderr=subprocess.STDOUT, text=True)
    return json.loads(out)


def _radarr(args: list[str]) -> object:
    return _run_json(["bash", "-lc", "cd /home/vishix/.openclaw/workspace && ./skills/radarr/scripts/radarr.sh " + " ".join(args)])


def main() -> int:
    prof = os.environ.get("RADARR_DEFAULT_PROFILE")
    root = os.environ.get("RADARR_DEFAULT_ROOT")

    profiles = _radarr(["profiles"])
    roots = _radarr(["roots"])

    prof_obj = None
    if prof:
        # by id
        try:
            pid = int(prof)
            for p in profiles:
                if int(p.get("id")) == pid:
                    prof_obj = {"id": p.get("id"), "name": p.get("name")}
                    break
        except ValueError:
            needle = prof.strip().lower()
            for p in profiles:
                if (p.get("name") or "").strip().lower() == needle:
                    prof_obj = {"id": p.get("id"), "name": p.get("name")}
                    break

    root_obj = None
    if root:
        # by id
        try:
            rid = int(root)
            for r in roots:
                if int(r.get("id")) == rid:
                    root_obj = {"id": r.get("id"), "path": r.get("path")}
                    break
        except ValueError:
            needle = root.rstrip("/")
            for r in roots:
                if (r.get("path") or "").rstrip("/") == needle:
                    root_obj = {"id": r.get("id"), "path": r.get("path")}
                    break

    out = {
        "profile": prof_obj,
        "root": root_obj,
        "needs": {"profile": prof_obj is None, "root": root_obj is None},
        "options": {
            "profiles": [{"id": p.get("id"), "name": p.get("name")} for p in profiles],
            "roots": [{"id": r.get("id"), "path": r.get("path")} for r in roots],
        },
    }

    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

