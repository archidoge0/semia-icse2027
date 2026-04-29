---
name: browser-bookmarks-cleanup
description: Analyze, organize, and clean browser bookmarks on macOS using on-disk bookmark and history files. Detects duplicates, stale bookmarks, tracking parameters, and folder issues. All writes are opt-in with backup and rollback.
---

# Browser Bookmark Cleanup

Analyze first, organize, then clean up. All writes are opt-in and reversible.

> **Supported browsers:** Chrome and Firefox out of the box. Other Chromium-based browsers (Edge, Brave, Arc, etc.) can be handled by pointing to their profile directories, which use the same Bookmarks JSON format as Chrome.

## Workflow

1. Discover browser profiles.
2. Run read-only analysis and share findings.
3. Propose cleanup plan with preview.
4. Get explicit user approval before any writes.
5. Dry-run first, then write with automatic backup.
6. Report changes and how to roll back.

## Hard Safety Rule

Never send network requests to bookmark URLs. Analysis uses only local files.

## Commands

Discover profiles:

```bash
python3 scripts/browser_bookmarks.py discover [--browser chrome|firefox]
```

Analyze bookmarks:

```bash
python3 scripts/browser_bookmarks.py analyze --bookmarks "<PATH>" --output /tmp/bookmark-analysis.json
```

Apply plan (dry-run by default, `--write` to commit):

```bash
python3 scripts/browser_bookmarks.py apply-plan --bookmarks "<PATH>" --plan /tmp/bookmark-plan.json [--write]
```

## Analysis Categories

1. Exact and semantic duplicate URLs
2. Tracking-parameter variants (`utm_*`, `gclid`, `fbclid`, etc.)
3. Subdomain and domain concentration
4. HTTP links that should be HTTPS
5. Empty, singleton, deep, and oversized folders
6. Weak bookmark names
7. Old bookmarks by age
8. Never-visited and stale bookmarks (from browser history)

## Approval Gate

Before any write: show plan preview, get explicit approval, ask user to close the browser.

## Plan Format

See `references/plan-schema.md` for the JSON plan structure.

## Rollback

Restore the timestamped backup file created before any write.

## [Additional Markdown]

### references/plan-schema.md

# Cleanup Plan JSON Schema

```json
{
  "name": "Conservative bookmark cleanup",
  "operations": [
    { "action": "delete", "selector": { "guid": "..." } },
    { "action": "create_folder", "parent": { "root": "bookmark_bar" }, "name": "Research" },
    { "action": "move", "selector": { "guid": "..." }, "target": { "path": "/bookmark_bar/Research" } },
    { "action": "rename", "selector": { "path": "/bookmark_bar/Old Folder" }, "new_name": "Archive" },
    { "action": "update_url", "selector": { "guid": "..." }, "new_url": "https://example.com/" }
  ]
}
```

## Actions

- `delete` — Remove a bookmark or folder.
- `create_folder` — Create a folder under a parent.
- `move` — Move a bookmark/folder to a target folder.
- `rename` — Rename a bookmark or folder.
- `update_url` — Change a bookmark's URL.

## Selectors

One form per selector:

- `{ "guid": "..." }` or `{ "id": "..." }` or `{ "key": "guid:..." }`
- `{ "path": "/bookmark_bar/Folder/Name" }`
- `{ "url": "https://..." }` (must match exactly one bookmark)
- `{ "root": "bookmark_bar" }` (for `parent`/`target` only)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "makkoncept",
  "slug": "browser-bookmarks-cleanup",
  "displayName": "Browser Bookmarks Cleanup",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771652315610,
    "commit": "https://github.com/openclaw/skills/commit/b3fd9088a0aa86b23e943eac335c703a4411e5a0"
  },
  "history": []
}
```

### scripts/_common.py

```python
"""Shared constants, URL/timestamp helpers, SQLite utilities, and tree walking."""

from __future__ import annotations

import json
import sqlite3
import shutil
import tempfile
import time
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib import parse

# --- Constants ---

CHROME_EPOCH_OFFSET_US = 11644473600000000
TRACKING_PARAMS = {
    "gclid", "fbclid", "igshid", "mc_cid", "mc_eid", "mkt_tok", "ref", "ref_src",
}
WEAK_NAMES = {"", "untitled", "bookmark", "new bookmark"}
BROWSER_ROOTS = {
    "chrome": "~/Library/Application Support/Google/Chrome",
    "firefox": "~/Library/Application Support/Firefox",
}
_FF_TYPE_BOOKMARK = 1
_FF_TYPE_FOLDER = 2


# --- Timestamp helpers ---

def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def chrome_ts_now() -> str:
    return str(int(time.time() * 1_000_000) + CHROME_EPOCH_OFFSET_US)


def chrome_ts_to_dt(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        unix_us = int(value) - CHROME_EPOCH_OFFSET_US
    except (TypeError, ValueError):
        return None
    if unix_us <= 0:
        return None
    return datetime.fromtimestamp(unix_us / 1_000_000, tz=timezone.utc)


def firefox_ts_to_dt(value: int | None) -> datetime | None:
    if not value or value <= 0:
        return None
    return datetime.fromtimestamp(value / 1_000_000, tz=timezone.utc)


def ts_to_dt(value: str | int | None, browser: str) -> datetime | None:
    if browser == "firefox":
        return firefox_ts_to_dt(int(value) if value else None)
    return chrome_ts_to_dt(str(value) if value else None)


# --- URL helpers ---

def normalize_name(name: str) -> str:
    return (name or "").strip()


def clean_host(host: str) -> str:
    return host.lower().strip(".")


def maybe_registrable_domain(host: str) -> str:
    parts = clean_host(host).split(".")
    if len(parts) <= 2:
        return clean_host(host)
    return ".".join(parts[-2:])


def normalize_url(url: str, drop_query: bool = False, drop_fragment: bool = True) -> str:
    try:
        parsed = parse.urlsplit(url)
    except ValueError:
        return ""
    scheme = parsed.scheme.lower()
    if scheme not in {"http", "https"}:
        return ""
    netloc = clean_host(parsed.hostname or "")
    if not netloc:
        return ""
    port = parsed.port
    if port and not ((scheme == "http" and port == 80) or (scheme == "https" and port == 443)):
        netloc = f"{netloc}:{port}"
    path = parsed.path or "/"
    query = ""
    if not drop_query:
        pairs = parse.parse_qsl(parsed.query, keep_blank_values=True)
        pairs.sort()
        query = parse.urlencode(pairs, doseq=True)
    fragment = "" if drop_fragment else parsed.fragment
    return parse.urlunsplit((scheme, netloc, path, query, fragment))


def normalize_url_without_tracking(url: str) -> str:
    try:
        parsed = parse.urlsplit(url)
    except ValueError:
        return ""
    scheme = parsed.scheme.lower()
    if scheme not in {"http", "https"}:
        return ""
    netloc = clean_host(parsed.hostname or "")
    if not netloc:
        return ""
    path = parsed.path or "/"
    kept = []
    for key, value in parse.parse_qsl(parsed.query, keep_blank_values=True):
        if key.lower().startswith("utm_") or key.lower() in TRACKING_PARAMS:
            continue
        kept.append((key, value))
    kept.sort()
    return parse.urlunsplit((scheme, netloc, path, parse.urlencode(kept, doseq=True), ""))


def has_tracking_params(url: str) -> bool:
    try:
        parsed = parse.urlsplit(url)
    except ValueError:
        return False
    for key, _ in parse.parse_qsl(parsed.query, keep_blank_values=True):
        if key.lower().startswith("utm_") or key.lower() in TRACKING_PARAMS:
            return True
    return False


# --- SQLite helpers ---

# Track temp files created for locked-db fallback copies.
_sqlite_tmp_files: dict[int, Path] = {}


def open_sqlite_ro(path: Path) -> sqlite3.Connection:
    """Try read-only first, fall back to a temp copy if locked."""
    try:
        conn = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
        conn.execute("SELECT 1")
        return conn
    except sqlite3.Error:
        pass
    tmp = tempfile.NamedTemporaryFile(prefix="db-copy-", suffix=".sqlite", delete=False)
    tmp_path = Path(tmp.name)
    tmp.close()
    shutil.copy2(path, tmp_path)
    conn = sqlite3.connect(str(tmp_path))
    _sqlite_tmp_files[id(conn)] = tmp_path
    return conn


def close_sqlite(conn: sqlite3.Connection) -> None:
    tmp_path = _sqlite_tmp_files.pop(id(conn), None)
    conn.close()
    if tmp_path:
        tmp_path.unlink(missing_ok=True)


# --- Bookmark loading ---

def load_chrome_bookmarks(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def dump_bookmarks(path: Path, data: dict[str, Any]) -> None:
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def load_firefox_bookmarks(places_path: Path) -> dict[str, Any]:
    """Read Firefox places.sqlite and return a Chrome-compatible bookmark structure."""
    import uuid
    conn = open_sqlite_ro(places_path)
    try:
        rows = conn.execute(
            "SELECT b.id, b.type, b.fk, b.parent, b.title, b.dateAdded, b.guid, "
            "p.url FROM moz_bookmarks b LEFT JOIN moz_places p ON b.fk = p.id"
        ).fetchall()
    finally:
        close_sqlite(conn)

    nodes_by_id: dict[int, dict[str, Any]] = {}
    children_map: dict[int, list[int]] = defaultdict(list)

    for row_id, btype, fk, parent, title, date_added, guid, url in rows:
        node: dict[str, Any] = {
            "id": str(row_id),
            "guid": guid or str(uuid.uuid4()),
            "name": normalize_name(title or ""),
            "date_added": str(date_added or 0),
        }
        if btype == _FF_TYPE_FOLDER:
            node["type"] = "folder"
            node["children"] = []
        elif btype == _FF_TYPE_BOOKMARK and url:
            node["type"] = "url"
            node["url"] = url
        else:
            continue
        nodes_by_id[row_id] = node
        if parent:
            children_map[parent].append(row_id)

    for parent_id, child_ids in children_map.items():
        parent_node = nodes_by_id.get(parent_id)
        if parent_node and parent_node.get("type") == "folder":
            parent_node["children"] = [nodes_by_id[cid] for cid in child_ids if cid in nodes_by_id]

    root_map = {"toolbar": "bookmark_bar", "menu": "other", "unfiled": "synced"}
    roots: dict[str, Any] = {}
    for node in nodes_by_id.values():
        if node.get("type") != "folder":
            continue
        name_lower = node["name"].lower()
        for ff_name, chrome_equiv in root_map.items():
            if ff_name in name_lower and chrome_equiv not in roots:
                roots[chrome_equiv] = node
                break
    if not roots:
        top_ids = set(nodes_by_id.keys()) - {cid for cids in children_map.values() for cid in cids}
        for tid in top_ids:
            node = nodes_by_id[tid]
            if node.get("type") == "folder":
                roots[node["name"] or f"root_{tid}"] = node

    return {"roots": roots}


def detect_browser(bookmarks_path: Path) -> str:
    return "firefox" if bookmarks_path.suffix == ".sqlite" else "chrome"


def load_bookmarks_auto(path: Path) -> tuple[dict[str, Any], str]:
    browser = detect_browser(path)
    if browser == "firefox":
        return load_firefox_bookmarks(path), "firefox"
    return load_chrome_bookmarks(path), "chrome"


# --- Tree walking ---

def node_key(node: dict[str, Any]) -> str:
    if guid := node.get("guid"):
        return f"guid:{guid}"
    if nid := node.get("id"):
        return f"id:{nid}"
    return f"node:{id(node)}"


def walk_nodes(data: dict[str, Any]) -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    roots = data.get("roots", {})
    urls: list[dict[str, Any]] = []
    folders: list[dict[str, Any]] = []
    indexes = {"node_by_key": {}, "parent_by_key": {}, "path_by_key": {}, "root_key_by_name": {}}

    def visit(node: dict[str, Any], path_parts: list[str], parent_key: str | None, root_name: str) -> None:
        nkey = node_key(node)
        indexes["node_by_key"][nkey] = node
        if parent_key is not None:
            indexes["parent_by_key"][nkey] = parent_key
        node_path = "/" + "/".join(path_parts) if path_parts else "/"
        indexes["path_by_key"][nkey] = node_path

        ntype = node.get("type")
        if ntype == "url":
            urls.append({
                "key": nkey, "guid": node.get("guid"), "id": node.get("id"),
                "name": normalize_name(node.get("name", "")),
                "url": node.get("url", ""), "path": node_path,
                "root": root_name, "date_added": node.get("date_added"),
            })
        elif ntype == "folder":
            children = node.get("children", []) or []
            folders.append({
                "key": nkey, "guid": node.get("guid"), "id": node.get("id"),
                "name": normalize_name(node.get("name", "")),
                "path": node_path, "root": root_name,
                "child_count": len(children), "date_added": node.get("date_added"),
                "is_root": nkey.startswith("root:"),
            })
            for child in children:
                visit(child, path_parts + [normalize_name(child.get("name", "")) or "<unnamed>"], nkey, root_name)

    for root_name, root_node in roots.items():
        if root_name == "custom_root" or not isinstance(root_node, dict):
            continue
        rkey = f"root:{root_name}"
        root_node = dict(root_node)
        root_node.setdefault("type", "folder")
        root_node.setdefault("name", root_name)
        roots[root_name] = root_node
        indexes["root_key_by_name"][root_name] = rkey
        indexes["node_by_key"][rkey] = root_node
        indexes["path_by_key"][rkey] = f"/{root_name}"
        for child in root_node.get("children", []) or []:
            visit(child, [root_name, normalize_name(child.get("name", "")) or "<unnamed>"], rkey, root_name)
        folders.append({
            "key": rkey, "guid": root_node.get("guid"), "id": root_node.get("id"),
            "name": root_name, "path": f"/{root_name}", "root": root_name,
            "child_count": len(root_node.get("children", []) or []),
            "date_added": root_node.get("date_added"), "is_root": True,
        })

    return urls, folders, indexes


def bookmark_projection(item: dict[str, Any]) -> dict[str, Any]:
    return {k: item.get(k) for k in ("key", "guid", "id", "name", "url", "path")}


def folder_projection(item: dict[str, Any]) -> dict[str, Any]:
    return {k: item.get(k) for k in ("key", "guid", "id", "name", "path", "child_count")}
```

### scripts/analyze.py

```python
"""Analyze bookmarks for cleanup opportunities."""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib import parse

from _common import (
    WEAK_NAMES,
    bookmark_projection,
    clean_host,
    close_sqlite,
    folder_projection,
    has_tracking_params,
    load_bookmarks_auto,
    maybe_registrable_domain,
    normalize_name,
    normalize_url,
    normalize_url_without_tracking,
    now_iso,
    open_sqlite_ro,
    ts_to_dt,
    walk_nodes,
)


def _grouped_bookmarks(groups: dict[str, list[dict[str, Any]]], max_groups: int, max_per: int) -> list[dict[str, Any]]:
    rows = []
    for gkey, items in groups.items():
        if len(items) <= 1:
            continue
        rows.append({"group": gkey, "count": len(items), "items": [bookmark_projection(x) for x in items[:max_per]]})
    rows.sort(key=lambda x: x["count"], reverse=True)
    return rows[:max_groups]


# --- History index ---

def _build_history_index(history_db_path: Path, browser: str) -> tuple[dict[str, dict[str, Any]], int]:
    history_index: dict[str, dict[str, Any]] = {}
    scanned = 0
    query = (
        "SELECT url, last_visit_date, visit_count, typed FROM moz_places WHERE url IS NOT NULL"
        if browser == "firefox"
        else "SELECT url, last_visit_time, visit_count, typed_count FROM urls"
    )
    conn = open_sqlite_ro(history_db_path)
    try:
        for url, lvt, vc, tc in conn.execute(query):
            scanned += 1
            if not isinstance(url, str):
                continue
            lvt, vc, tc = int(lvt or 0), int(vc or 0), int(tc or 0)
            for key in {normalize_url(url), normalize_url_without_tracking(url)}:
                if key:
                    row = history_index.setdefault(key, {"visit_count": 0, "typed_count": 0, "last_visit_time": 0})
                    row["visit_count"] = max(row["visit_count"], vc)
                    row["typed_count"] = max(row["typed_count"], tc)
                    row["last_visit_time"] = max(row["last_visit_time"], lvt)
    finally:
        close_sqlite(conn)
    return history_index, scanned


def _select_history_row(history_index: dict[str, dict[str, Any]], url: str) -> dict[str, Any] | None:
    matches = [history_index[k] for k in {normalize_url(url), normalize_url_without_tracking(url)} if k and k in history_index]
    if not matches:
        return None
    matches.sort(key=lambda x: (x["last_visit_time"], x["visit_count"]), reverse=True)
    return matches[0]


def _with_history_fields(item: dict[str, Any], hrow: dict[str, Any], now_dt: datetime, browser: str) -> dict[str, Any]:
    out = bookmark_projection(item)
    lvt = hrow.get("last_visit_time", 0)
    out["visit_count"] = hrow.get("visit_count", 0)
    dt = ts_to_dt(lvt, browser) if lvt else None
    if dt:
        out["last_visited_at"] = dt.isoformat()
        out["days_since_last_visit"] = max((now_dt - dt).days, 0)
    else:
        out["last_visited_at"] = None
        out["days_since_last_visit"] = None
    return out


def _choose_history_path(bookmarks_path: Path, history_db_arg: str | None, browser: str) -> Path | None:
    if history_db_arg:
        candidate = Path(history_db_arg).expanduser()
        return candidate if candidate.exists() else None
    if browser == "firefox":
        return bookmarks_path if bookmarks_path.exists() else None
    sibling = bookmarks_path.parent / "History"
    return sibling if sibling.exists() else None


# --- Main analysis ---

def run(args: argparse.Namespace) -> int:
    path = Path(args.bookmarks).expanduser()
    data, browser = load_bookmarks_auto(path)
    urls, folders, _ = walk_nodes(data)

    exact: dict[str, list] = defaultdict(list)
    semantic: dict[str, list] = defaultdict(list)
    tracking_variants: dict[str, list] = defaultdict(list)
    tracking_flags: dict[str, bool] = defaultdict(bool)
    by_subdomain: Counter[str] = Counter()
    by_domain: Counter[str] = Counter()
    http_only = []
    weak_names = []
    old_candidates = []
    invalid_urls = []
    stale_by_last_visit = []
    never_visited = []
    now_dt = datetime.now(timezone.utc)

    for item in urls:
        raw_url = item["url"]
        n_exact = normalize_url(raw_url)
        n_semantic = normalize_url(raw_url, drop_query=True)
        n_no_track = normalize_url_without_tracking(raw_url)

        if n_exact:
            exact[n_exact].append(item)
        if n_semantic:
            semantic[n_semantic].append(item)
        if n_no_track:
            tracking_variants[n_no_track].append(item)
            if has_tracking_params(raw_url):
                tracking_flags[n_no_track] = True

        try:
            parsed = parse.urlsplit(raw_url)
        except ValueError:
            parsed = None

        if not parsed or parsed.scheme.lower() not in {"http", "https"}:
            invalid_urls.append(bookmark_projection(item))
            continue

        host = clean_host(parsed.hostname or "")
        if host:
            by_subdomain[host] += 1
            by_domain[maybe_registrable_domain(host)] += 1
        if parsed.scheme.lower() == "http":
            http_only.append(bookmark_projection(item))
        if normalize_name(item["name"]).lower() in WEAK_NAMES:
            weak_names.append(bookmark_projection(item))

        date_added = ts_to_dt(item.get("date_added"), browser)
        if date_added:
            age_days = (now_dt - date_added).days
            if age_days >= args.stale_days:
                row = bookmark_projection(item)
                row["age_days"] = age_days
                old_candidates.append(row)

    empty_folders = [folder_projection(f) for f in folders if not f["is_root"] and f["child_count"] == 0]
    singleton_folders = [folder_projection(f) for f in folders if not f["is_root"] and f["child_count"] == 1]
    deep_folders = [folder_projection(f) for f in folders if not f["is_root"] and f["path"].count("/") > args.max_depth]
    large_folders = [folder_projection(f) for f in folders if not f["is_root"] and f["child_count"] >= args.large_folder_threshold]

    dup_exact = _grouped_bookmarks(exact, args.max_groups, args.max_items_per_group)
    dup_semantic = _grouped_bookmarks(semantic, args.max_groups, args.max_items_per_group)
    dup_tracking = [
        g for g in _grouped_bookmarks(tracking_variants, args.max_groups, args.max_items_per_group)
        if len({i["url"] for i in g["items"]}) > 1 and tracking_flags.get(g.get("group", ""), False)
    ]
    old_candidates.sort(key=lambda x: x.get("age_days", 0), reverse=True)

    # History enrichment
    history_summary: dict[str, Any] = {"history_db_used": False}
    history_path = _choose_history_path(path, args.history_db, browser)
    if history_path:
        try:
            history_index, scanned = _build_history_index(history_path, browser)
            history_summary.update({"history_db_used": True, "history_db": str(history_path), "history_rows_scanned": scanned})
            matched = unmatched = 0
            for item in urls:
                hrow = _select_history_row(history_index, item["url"])
                if hrow:
                    matched += 1
                    enriched = _with_history_fields(item, hrow, now_dt, browser)
                    days = enriched.get("days_since_last_visit")
                    if days is not None and days >= args.stale_visit_days:
                        stale_by_last_visit.append(enriched)
                else:
                    unmatched += 1
                    never_visited.append(bookmark_projection(item))
            stale_by_last_visit.sort(key=lambda x: x.get("days_since_last_visit", 0), reverse=True)
            history_summary.update({
                "history_matched_bookmarks": matched, "history_unmatched_bookmarks": unmatched,
                "history_stale_visit_candidates": len(stale_by_last_visit),
                "history_never_visited_candidates": len(never_visited),
            })
        except Exception as exc:
            history_summary["history_error"] = str(exc)

    m = args.max_list_items
    report: dict[str, Any] = {
        "generated_at": now_iso(), "browser": browser, "bookmarks_file": str(path),
        "summary": {
            "total_bookmarks": len(urls),
            "total_folders": len([f for f in folders if not f["is_root"]]),
            "duplicate_exact_groups": len(dup_exact),
            "duplicate_semantic_groups": len(dup_semantic),
            "tracking_variant_groups": len(dup_tracking),
            "http_links": len(http_only), "empty_folders": len(empty_folders),
            "singleton_folders": len(singleton_folders), "deep_folders": len(deep_folders),
            "large_folders": len(large_folders), "weak_names": len(weak_names),
            "old_candidates": len(old_candidates), "invalid_urls": len(invalid_urls),
        },
        "duplicates": {
            "exact_url": dup_exact, "semantic_same_host_path": dup_semantic,
            "tracking_param_variants": dup_tracking,
        },
        "concentration": {
            "by_subdomain": [{"key": k, "count": c} for k, c in by_subdomain.most_common(args.max_domain_rows)],
            "by_domain_approx": [{"key": k, "count": c} for k, c in by_domain.most_common(args.max_domain_rows)],
        },
        "folder_quality": {
            "empty_folders": empty_folders[:m], "singleton_folders": singleton_folders[:m],
            "deep_folders": deep_folders[:m], "large_folders": large_folders[:m],
        },
        "url_quality": {
            "http_only": http_only[:m], "weak_names": weak_names[:m],
            "invalid_urls": invalid_urls[:m], "old_candidates": old_candidates[:m],
            "stale_by_last_visit": stale_by_last_visit[:m],
            "never_visited_candidates": never_visited[:m],
        },
        "history": history_summary, "recommendations": [],
    }

    recs = report["recommendations"]
    if dup_exact:       recs.append("Remove exact duplicates.")
    if dup_semantic:    recs.append("Review semantic duplicates.")
    if dup_tracking:    recs.append("Normalize URLs by dropping tracking parameters.")
    if http_only:       recs.append("Upgrade HTTP bookmarks to HTTPS.")
    if empty_folders:   recs.append("Delete empty folders.")
    if singleton_folders: recs.append("Flatten singleton folders.")
    if deep_folders:    recs.append("Reduce deep folder nesting.")
    if large_folders:   recs.append("Split oversized folders.")
    if history_summary.get("history_db_used") and stale_by_last_visit:
        recs.append("Archive bookmarks not visited for a long time.")
    if history_summary.get("history_db_used") and never_visited:
        recs.append("Review bookmarks never seen in local history.")

    output = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        Path(args.output).expanduser().write_text(output, encoding="utf-8")
    else:
        sys.stdout.write(output)
    return 0


def add_subparser(sub: argparse._SubParsersAction) -> None:
    p = sub.add_parser("analyze", help="Analyze bookmarks for cleanup opportunities.")
    p.add_argument("--bookmarks", required=True, help="Path to Chrome Bookmarks JSON or Firefox places.sqlite.")
    p.add_argument("--history-db", help="Optional history DB path. Defaults to auto-detect.")
    p.add_argument("--output", help="Write JSON report to this path.")
    p.add_argument("--stale-days", type=int, default=730)
    p.add_argument("--stale-visit-days", type=int, default=365)
    p.add_argument("--max-depth", type=int, default=5)
    p.add_argument("--large-folder-threshold", type=int, default=100)
    p.add_argument("--max-groups", type=int, default=100)
    p.add_argument("--max-items-per-group", type=int, default=20)
    p.add_argument("--max-domain-rows", type=int, default=100)
    p.add_argument("--max-list-items", type=int, default=200)
    p.set_defaults(func=run)
```

### scripts/apply_plan.py

```python
"""Apply a cleanup plan to Chrome bookmarks JSON (dry-run or write)."""

from __future__ import annotations

import argparse
import json
import shutil
import sys
import time
import uuid
from pathlib import Path
from typing import Any

from _common import (
    chrome_ts_now,
    detect_browser,
    dump_bookmarks,
    load_chrome_bookmarks,
    normalize_name,
    now_iso,
    walk_nodes,
)


def _find_max_numeric_id(data: dict[str, Any]) -> int:
    max_id = 0
    for _, node in walk_nodes(data)[2]["node_by_key"].items():
        try:
            max_id = max(max_id, int(node.get("id", 0)))
        except (ValueError, TypeError):
            pass
    return max_id


def _resolve_selector(selector: dict[str, Any], urls: list, folders: list, indexes: dict) -> str | None:
    nbk = indexes["node_by_key"]
    if root := selector.get("root"):
        return indexes["root_key_by_name"].get(root)
    if guid := selector.get("guid"):
        key = f"guid:{guid}"
        return key if key in nbk else None
    if nid := selector.get("id"):
        key = f"id:{nid}"
        return key if key in nbk else None
    if key := selector.get("key"):
        return key if key in nbk else None
    if path := selector.get("path"):
        cands = [x["key"] for x in urls + folders if x["path"] == path]
        return cands[0] if len(cands) == 1 else None
    if url := selector.get("url"):
        cands = [x["key"] for x in urls if x["url"] == url]
        return cands[0] if len(cands) == 1 else None
    return None


def _is_descendant(node: dict[str, Any], target: dict[str, Any]) -> bool:
    if node is target:
        return True
    for child in node.get("children", []) or []:
        if child.get("type") == "folder" and _is_descendant(child, target):
            return True
    return False


def _apply_operation(data: dict[str, Any], op: dict[str, Any]) -> tuple[bool, str]:
    action = op.get("action")
    if not action:
        return False, "missing action"

    urls, folders, indexes = walk_nodes(data)
    nbk = indexes["node_by_key"]
    pbk = indexes["parent_by_key"]

    def get_nk(field: str) -> tuple[str | None, dict[str, Any] | None]:
        sel = op.get(field)
        if not isinstance(sel, dict):
            return None, None
        key = _resolve_selector(sel, urls, folders, indexes)
        return (key, nbk.get(key)) if key else (None, None)

    if action == "create_folder":
        pk, pnode = get_nk("parent")
        if not pk or not pnode or pnode.get("type") != "folder":
            return False, "create_folder: invalid parent"
        name = normalize_name(op.get("name", ""))
        if not name:
            return False, "create_folder: missing name"
        folder = {
            "type": "folder", "name": name, "id": str(_find_max_numeric_id(data) + 1),
            "guid": str(uuid.uuid4()), "date_added": chrome_ts_now(),
            "date_modified": chrome_ts_now(), "children": [],
        }
        pnode.setdefault("children", []).append(folder)
        pnode["date_modified"] = chrome_ts_now()
        return True, f"created folder '{name}'"

    nk, node = None, None
    if action in {"delete", "rename", "move", "update_url"}:
        nk, node = get_nk("selector")
        if not nk or not node:
            return False, f"{action}: selector not found"
        if nk.startswith("root:"):
            return False, f"{action}: cannot edit root"

    if action == "delete":
        pk = pbk.get(nk)
        parent = nbk.get(pk) if pk else None
        if not parent:
            return False, "delete: parent not found"
        parent["children"] = [c for c in parent.get("children", []) if c is not node]
        parent["date_modified"] = chrome_ts_now()
        return True, f"deleted {nk}"

    if action == "rename":
        new_name = normalize_name(op.get("new_name", ""))
        if not new_name:
            return False, "rename: missing new_name"
        old = node.get("name", "")
        node["name"] = new_name
        return True, f"renamed '{old}' -> '{new_name}'"

    if action == "update_url":
        new_url = op.get("new_url", "").strip()
        if not new_url or node.get("type") != "url":
            return False, "update_url: invalid"
        old = node.get("url", "")
        node["url"] = new_url
        return True, f"updated url '{old}' -> '{new_url}'"

    if action == "move":
        tk, target = get_nk("target")
        if not tk or not target or target.get("type") != "folder":
            return False, "move: invalid target"
        if node.get("type") == "folder" and _is_descendant(node, target):
            return False, "move: circular"
        pk = pbk.get(nk)
        parent = nbk.get(pk) if pk else None
        if not parent:
            return False, "move: parent not found"
        parent["children"] = [c for c in parent.get("children", []) if c is not node]
        target.setdefault("children", []).append(node)
        parent["date_modified"] = chrome_ts_now()
        target["date_modified"] = chrome_ts_now()
        return True, f"moved {nk} -> {tk}"

    return False, f"unsupported action '{action}'"


def run(args: argparse.Namespace) -> int:
    bookmarks_path = Path(args.bookmarks).expanduser()
    if detect_browser(bookmarks_path) == "firefox":
        print("apply-plan only supports Chrome bookmark JSON files.", file=sys.stderr)
        return 1

    data = load_chrome_bookmarks(bookmarks_path)
    plan = json.loads(Path(args.plan).expanduser().read_text(encoding="utf-8"))
    operations = plan.get("operations")
    if not isinstance(operations, list):
        print("Plan must contain an 'operations' array.", file=sys.stderr)
        return 1

    results = []
    applied = failed = 0
    for idx, op in enumerate(operations, 1):
        if not isinstance(op, dict):
            failed += 1
            results.append({"index": idx, "action": None, "status": "failed", "message": "not an object"})
            continue
        ok, msg = _apply_operation(data, op)
        results.append({"index": idx, "action": op.get("action"), "status": "applied" if ok else "failed", "message": msg})
        if ok:
            applied += 1
        else:
            failed += 1

    backup_file = output_file = None
    if args.output:
        output_path = Path(args.output).expanduser()
        dump_bookmarks(output_path, data)
        output_file = str(output_path)
    if args.write:
        backup_file = f"{bookmarks_path}.backup-{int(time.time())}"
        shutil.copy2(bookmarks_path, backup_file)
        dump_bookmarks(bookmarks_path, data)
        output_file = str(bookmarks_path)

    sys.stdout.write(json.dumps({
        "generated_at": now_iso(), "plan_name": plan.get("name"),
        "bookmarks_file": str(bookmarks_path),
        "operations_total": len(operations), "operations_applied": applied,
        "operations_failed": failed, "wrote_output": bool(args.output or args.write),
        "backup_file": backup_file, "output_file": output_file, "results": results,
    }, indent=2, ensure_ascii=False) + "\n")
    return 1 if failed else 0


def add_subparser(sub: argparse._SubParsersAction) -> None:
    p = sub.add_parser("apply-plan", help="Apply cleanup plan to Chrome bookmarks JSON.")
    p.add_argument("--bookmarks", required=True, help="Path to Chrome Bookmarks JSON file.")
    p.add_argument("--plan", required=True, help="Path to plan JSON file.")
    p.add_argument("--output", help="Write modified JSON to this path (dry-run).")
    p.add_argument("--write", action="store_true", help="Write changes with backup.")
    p.set_defaults(func=run)
```

### scripts/browser_bookmarks.py

```python
#!/usr/bin/env python3
"""CLI dispatcher for browser bookmark analysis and cleanup."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

# Ensure the scripts directory is on sys.path for sibling imports.
sys.path.insert(0, str(Path(__file__).resolve().parent))

import discover
import analyze
import apply_plan


def main() -> int:
    parser = argparse.ArgumentParser(description="Browser bookmarks analysis and cleanup.")
    sub = parser.add_subparsers(dest="command", required=True)
    discover.add_subparser(sub)
    analyze.add_subparser(sub)
    apply_plan.add_subparser(sub)
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/discover.py

```python
"""Discover browser profiles (Chrome and Firefox) on macOS."""

from __future__ import annotations

import argparse
import configparser
import json
import sys
from pathlib import Path
from typing import Any

from _common import BROWSER_ROOTS, normalize_name, now_iso


def _chrome_local_state_info(chrome_root: Path) -> dict[str, dict[str, Any]]:
    local_state = chrome_root / "Local State"
    if not local_state.exists():
        return {}
    try:
        payload = json.loads(local_state.read_text(encoding="utf-8"))
    except Exception:
        return {}
    info_cache = payload.get("profile", {}).get("info_cache", {})
    return {k: v for k, v in info_cache.items() if isinstance(v, dict)}


def list_chrome_profiles(chrome_root: Path) -> list[dict[str, Any]]:
    if not chrome_root.exists():
        return []
    info_cache = _chrome_local_state_info(chrome_root)
    profiles = []
    for child in sorted(chrome_root.iterdir()):
        if not child.is_dir():
            continue
        bookmarks = child / "Bookmarks"
        if not bookmarks.exists():
            continue
        history = child / "History"
        meta = info_cache.get(child.name, {})
        profile_name = normalize_name(meta.get("name", "")) or child.name
        account_name = normalize_name(meta.get("gaia_name", "")) or None
        display = f"{profile_name} ({account_name})" if account_name and account_name.lower() != profile_name.lower() else profile_name
        profiles.append({
            "browser": "chrome",
            "profile_dir": child.name,
            "profile_name": profile_name,
            "display_name": display,
            "account_name": account_name,
            "account_email": normalize_name(meta.get("user_name", "")) or None,
            "bookmarks_path": str(bookmarks),
            "history_path": str(history) if history.exists() else None,
        })
    return profiles


def list_firefox_profiles(firefox_root: Path) -> list[dict[str, Any]]:
    if not firefox_root.exists():
        return []
    ini_path = firefox_root / "profiles.ini"
    if not ini_path.exists():
        return []
    config = configparser.ConfigParser()
    config.read(str(ini_path))
    profiles = []
    for section in config.sections():
        if not section.startswith("Profile"):
            continue
        name = config.get(section, "Name", fallback=None)
        path_val = config.get(section, "Path", fallback=None)
        is_relative = config.get(section, "IsRelative", fallback="1") == "1"
        if not path_val:
            continue
        profile_dir = firefox_root / path_val if is_relative else Path(path_val)
        places = profile_dir / "places.sqlite"
        if not places.exists():
            continue
        profiles.append({
            "browser": "firefox",
            "profile_dir": str(profile_dir),
            "profile_name": name or profile_dir.name,
            "display_name": name or profile_dir.name,
            "bookmarks_path": str(places),
            "history_path": str(places),
        })
    return profiles


def run(args: argparse.Namespace) -> int:
    browser = args.browser
    profiles: list[dict[str, Any]] = []
    if browser in ("chrome", "all"):
        profiles += list_chrome_profiles(Path(BROWSER_ROOTS["chrome"]).expanduser())
    if browser in ("firefox", "all"):
        profiles += list_firefox_profiles(Path(BROWSER_ROOTS["firefox"]).expanduser())
    sys.stdout.write(json.dumps({"generated_at": now_iso(), "profiles": profiles}, indent=2, ensure_ascii=False) + "\n")
    return 0


def add_subparser(sub: argparse._SubParsersAction) -> None:
    p = sub.add_parser("discover", help="List browser profiles.")
    p.add_argument("--browser", choices=["chrome", "firefox", "all"], default="all")
    p.set_defaults(func=run)
```

