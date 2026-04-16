---
name: niri-ipc
description: Control the Niri Wayland compositor on Linux via its IPC (`niri msg --json` / $NIRI_SOCKET). Use when you need to query Niri state (outputs/workspaces/windows/focused window) or perform actions (focus/move/close windows, switch workspaces, spawn commands, reload config) from an OpenClaw agent running on a Niri session.
---

# Niri IPC

Use Niri IPC through the `niri msg` CLI (preferred) or by writing JSON requests to `$NIRI_SOCKET`.

This skill assumes:
- You are on Linux with Niri running.
- `$NIRI_SOCKET` is set (usually true inside the Niri session).

## Quick start (recommended)

Use the bundled helper script (wrapper around `niri msg --json`):

```bash
./skills/niri-ipc/scripts/niri.py version
./skills/niri-ipc/scripts/niri.py outputs
./skills/niri-ipc/scripts/niri.py workspaces
./skills/niri-ipc/scripts/niri.py windows
./skills/niri-ipc/scripts/niri.py focused-window
```

## Deeper control

### 1) High-level helpers (window matching)

Use `scripts/niri_ctl.py` when you want to refer to windows by **title/app_id substring** instead of ids:

```bash
# List windows (optionally filtered)
./skills/niri-ipc/scripts/niri_ctl.py list-windows --query firefox

# Focus a window by substring match
./skills/niri-ipc/scripts/niri_ctl.py focus firefox

# Close a matched window (focus then close)
./skills/niri-ipc/scripts/niri_ctl.py close firefox

# Move a matched window to a workspace (by index or by name)
./skills/niri-ipc/scripts/niri_ctl.py move-to-workspace firefox 3
./skills/niri-ipc/scripts/niri_ctl.py move-to-workspace firefox web

# Focus a workspace by index or name
./skills/niri-ipc/scripts/niri_ctl.py focus-workspace 2
./skills/niri-ipc/scripts/niri_ctl.py focus-workspace web
```

### 2) Full IPC access (raw socket)

Use `scripts/niri_socket.py` to talk to `$NIRI_SOCKET` directly (newline-delimited JSON):

```bash
# Send a simple request (JSON string)
./skills/niri-ipc/scripts/niri_socket.py raw '"FocusedWindow"'

# Batch requests: one JSON request per line on stdin
printf '%s\n' '"FocusedWindow"' '"Workspaces"' | ./skills/niri-ipc/scripts/niri_socket.py stdin

# Event stream (prints JSON events until interrupted)
./skills/niri-ipc/scripts/niri_socket.py event-stream
```

### Actions

Pass through Niri actions:

```bash
# Focus workspace by index
./skills/niri-ipc/scripts/niri.py action focus-workspace 2

# Move focused window to workspace
./skills/niri-ipc/scripts/niri.py action move-window-to-workspace 3

# Focus a window by id
./skills/niri-ipc/scripts/niri.py action focus-window 123

# Close focused window
./skills/niri-ipc/scripts/niri.py action close-window

# Reload niri config
./skills/niri-ipc/scripts/niri.py action load-config-file

# Spawn (no shell)
./skills/niri-ipc/scripts/niri.py action spawn -- alacritty

# Spawn through shell
./skills/niri-ipc/scripts/niri.py action spawn-sh -- 'notify-send hello'
```

### Output configuration

Use `niri msg output ...` via the wrapper:

```bash
./skills/niri-ipc/scripts/niri.py output --help
```

## Working directly with `niri msg`

If you don’t want the helper script, call Niri directly:

```bash
niri msg --json windows
niri msg --json action focus-workspace 2
```

Tip: if `niri msg` parsing errors happen after upgrades, restart the compositor (new `niri msg` against old compositor is a common mismatch).

## Event stream

For status bars/daemons: Niri can stream events.

```bash
# Raw JSON event lines (runs until interrupted)
./skills/niri-ipc/scripts/niri.py event-stream

# Just a few lines for a quick test
./skills/niri-ipc/scripts/niri.py event-stream --lines 5
```

## Troubleshooting

- If commands fail with “NIRI_SOCKET is not set”: run inside your Niri session, or export the socket path.
- If you need the socket protocol details, read: `./skills/niri-ipc/references/ipc.md`.
- If your goal is complex automation (pick the right window by title/app_id, etc.), first query `windows`, then act by window id.

## [Additional Markdown]

### references/ipc.md

# Niri IPC quick reference

Use `niri msg` (recommended) or talk to the IPC socket directly.

## Prefer `niri msg --json`

- `niri msg --help` lists commands.
- Use `--json` for scripts; human-readable output is not stable.

Common commands:

- `niri msg --json version`
- `niri msg --json outputs`
- `niri msg --json workspaces`
- `niri msg --json windows`
- `niri msg --json focused-window`
- `niri msg --json action focus-workspace 2`

## Programmatic socket access

- Socket path: `$NIRI_SOCKET`
- Protocol: newline-delimited JSON.
- Write one JSON `Request` per line; read one JSON `Reply` per line.

Debug with socat:

```sh
socat STDIO "$NIRI_SOCKET"
"FocusedWindow"
# => {"Ok":{"FocusedWindow":{...}}}
```

To see how `niri msg` formats more complex requests:

```sh
socat STDIO UNIX-LISTEN:temp.sock
# in another terminal:
env NIRI_SOCKET=./temp.sock niri msg action focus-workspace 2
# socat shows:
# {"Action":{"FocusWorkspace":{"reference":{"Index":2}}}}
```

For the full schema/types, see the upstream niri-ipc crate docs:
https://yalter.github.io/niri/niri_ipc/


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "atefr",
  "slug": "niri-ipc",
  "displayName": "Niri IPC",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769912109884,
    "commit": "https://github.com/clawdbot/skills/commit/f679ef8acdfcf9af45141c20cf5aeaeb0e586ad0"
  },
  "history": []
}
```

### scripts/niri.py

```python
#!/usr/bin/env python3
"""niri IPC helper.

This is a convenience wrapper around `niri msg --json ...`.

Why: JSON output is stable; human-readable output is not. This wrapper keeps calls consistent and
makes it easy to chain in scripts.

Examples:
  ./niri.py version
  ./niri.py outputs
  ./niri.py workspaces
  ./niri.py windows
  ./niri.py focused-window
  ./niri.py action focus-workspace 2
  ./niri.py action move-window-to-workspace 3
  ./niri.py action focus-window 123

Notes:
- Requires `niri` and a running compositor.
- Must run in an environment where `$NIRI_SOCKET` is set (typically inside the Niri session).
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from typing import Any


def run_niri_msg(args: list[str]) -> tuple[int, str, str]:
    cmd = ["niri", "msg", "--json", *args]
    p = subprocess.run(cmd, text=True, capture_output=True)
    return p.returncode, p.stdout, p.stderr


def load_json_or_die(s: str) -> Any:
    s = s.strip()
    if not s:
        return None
    try:
        return json.loads(s)
    except json.JSONDecodeError as e:
        raise SystemExit(f"Failed to parse JSON from niri msg output: {e}\nOutput was:\n{s}")


def main() -> int:
    ap = argparse.ArgumentParser(prog="niri.py", description="Convenience wrapper for niri IPC")
    sub = ap.add_subparsers(dest="cmd", required=True)

    # Informational endpoints
    for name in [
        "version",
        "outputs",
        "workspaces",
        "windows",
        "layers",
        "keyboard-layouts",
        "focused-output",
        "focused-window",
        "overview-state",
    ]:
        sub.add_parser(name)

    # Generic passthrough
    p_action = sub.add_parser("action", help="Run `niri msg action ...`")
    p_action.add_argument("action_args", nargs=argparse.REMAINDER, help="Arguments after 'action'")

    p_output = sub.add_parser("output", help="Run `niri msg output ...`")
    p_output.add_argument("output_args", nargs=argparse.REMAINDER, help="Arguments after 'output'")

    p_event = sub.add_parser("event-stream", help="Run `niri msg --json event-stream`")
    p_event.add_argument(
        "--lines",
        type=int,
        default=0,
        help="If non-zero, stop after N event lines (useful for testing).",
    )

    p_raw = sub.add_parser("raw", help="Run `niri msg --json <args...>` directly")
    p_raw.add_argument("args", nargs=argparse.REMAINDER)

    ns = ap.parse_args()

    if ns.cmd == "event-stream":
        # Stream mode: do not attempt to parse; forward lines.
        cmd = ["niri", "msg", "--json", "event-stream"]
        p = subprocess.Popen(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        assert p.stdout is not None
        count = 0
        try:
            for line in p.stdout:
                sys.stdout.write(line)
                sys.stdout.flush()
                count += 1
                if ns.lines and count >= ns.lines:
                    p.terminate()
                    break
        finally:
            try:
                p.terminate()
            except Exception:
                pass
        return 0

    if ns.cmd == "raw":
        args = [a for a in ns.args if a != "--"]
        code, out, err = run_niri_msg(args)
    elif ns.cmd == "action":
        # Preserve "--" because some niri actions use it to separate the action from command args.
        args = ns.action_args
        code, out, err = run_niri_msg(["action", *args])
    elif ns.cmd == "output":
        # Preserve "--" for parity with `niri msg`.
        args = ns.output_args
        code, out, err = run_niri_msg(["output", *args])
    else:
        code, out, err = run_niri_msg([ns.cmd])

    if err.strip():
        # Preserve stderr for debugging but keep stdout clean JSON for piping.
        print(err.rstrip(), file=sys.stderr)

    if code != 0:
        # If niri msg fails, its stderr is the useful output.
        return code

    # Ensure stdout is valid JSON and re-dump to normalized JSON (one line).
    data = load_json_or_die(out)
    sys.stdout.write(json.dumps(data, ensure_ascii=False))
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/niri_ctl.py

```python
#!/usr/bin/env python3
"""Higher-level Niri control helpers.

This tool sits on top of `niri msg --json` (preferred for stability) and offers convenience
operations like:
- focus a window by title/app_id substring
- close a window by match
- move a window to a workspace by name/index
- focus a workspace by name

For anything not covered, use:
- `./niri.py raw ...` (thin wrapper over `niri msg --json`)
- or `./niri_socket.py raw ...` (direct socket requests)

Selection rules:
- If multiple windows match, we fail unless `--pick first` is used.
- Matching is case-insensitive substring against title and app_id.

Note: This script depends only on `niri msg --json` and standard Python.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from typing import Any


def run_json(cmd: list[str]) -> Any:
    p = subprocess.run(cmd, text=True, capture_output=True)
    if p.stderr.strip():
        print(p.stderr.rstrip(), file=sys.stderr)
    if p.returncode != 0:
        raise SystemExit(p.returncode)
    out = p.stdout.strip()
    if not out:
        return None
    return json.loads(out)


def niri(args: list[str]) -> Any:
    return run_json(["niri", "msg", "--json", *args])


def get_windows() -> list[dict[str, Any]]:
    data = niri(["windows"])
    # Current niri msg --json format is Reply-like; handle both shapes.
    # Often: {"Ok": {"Windows": [ ... ]}}
    if isinstance(data, dict) and "Ok" in data:
        ok = data["Ok"]
        # Find the first list nested under ok
        if isinstance(ok, dict):
            for v in ok.values():
                if isinstance(v, list):
                    return v
    if isinstance(data, list):
        return data
    raise SystemExit(f"Unexpected windows JSON shape: {type(data)}")


def get_workspaces() -> list[dict[str, Any]]:
    data = niri(["workspaces"])
    if isinstance(data, dict) and "Ok" in data:
        ok = data["Ok"]
        if isinstance(ok, dict):
            for v in ok.values():
                if isinstance(v, list):
                    return v
    if isinstance(data, list):
        return data
    raise SystemExit(f"Unexpected workspaces JSON shape: {type(data)}")


def match_window(w: dict[str, Any], q: str) -> bool:
    ql = q.lower()
    title = str(w.get("title", "")).lower()
    app_id = str(w.get("app_id", "")).lower()
    return ql in title or ql in app_id


def pick_one(matches: list[dict[str, Any]], pick: str) -> dict[str, Any]:
    if not matches:
        raise SystemExit("No windows matched.")
    if len(matches) == 1:
        return matches[0]
    if pick == "first":
        return matches[0]
    # Print a helpful list.
    lines = []
    for w in matches:
        lines.append(
            f"id={w.get('id')} app_id={w.get('app_id')} title={w.get('title')} workspace_id={w.get('workspace_id')}"
        )
    raise SystemExit(
        "Multiple windows matched. Be more specific, or use --pick first.\n" + "\n".join(lines)
    )


def find_workspace_by_name(name: str) -> dict[str, Any]:
    for ws in get_workspaces():
        if str(ws.get("name", "")) == name:
            return ws
    raise SystemExit(f"Workspace name not found: {name}")


def main() -> int:
    ap = argparse.ArgumentParser(prog="niri_ctl.py", description="High-level Niri control")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_listw = sub.add_parser("list-windows")
    p_listw.add_argument("--query", default="", help="Optional substring filter")

    p_focus = sub.add_parser("focus")
    p_focus.add_argument("query", help="Substring to match title/app_id")
    p_focus.add_argument("--pick", choices=["fail", "first"], default="fail")

    p_close = sub.add_parser("close")
    p_close.add_argument("query", help="Substring to match title/app_id")
    p_close.add_argument("--pick", choices=["fail", "first"], default="fail")

    p_move = sub.add_parser("move-to-workspace")
    p_move.add_argument("query", help="Substring to match title/app_id")
    p_move.add_argument("workspace", help="Workspace name or index")
    p_move.add_argument("--pick", choices=["fail", "first"], default="fail")

    p_fws = sub.add_parser("focus-workspace")
    p_fws.add_argument("workspace", help="Workspace name or index")

    ns = ap.parse_args()

    if ns.cmd == "list-windows":
        wins = get_windows()
        if ns.query:
            wins = [w for w in wins if match_window(w, ns.query)]
        for w in wins:
            print(
                json.dumps(
                    {
                        "id": w.get("id"),
                        "app_id": w.get("app_id"),
                        "title": w.get("title"),
                        "workspace_id": w.get("workspace_id"),
                        "is_focused": w.get("is_focused"),
                    },
                    ensure_ascii=False,
                )
            )
        return 0

    if ns.cmd in {"focus", "close", "move-to-workspace"}:
        wins = [w for w in get_windows() if match_window(w, ns.query)]
        w = pick_one(wins, ns.pick)
        wid = w.get("id")
        if wid is None:
            raise SystemExit("Matched window missing id")

        if ns.cmd == "focus":
            niri(["action", "focus-window", "--id", str(wid)])
            return 0

        if ns.cmd == "close":
            # focus then close focused (safer than close by id, since close-window supports focused)
            niri(["action", "focus-window", "--id", str(wid)])
            niri(["action", "close-window"])
            return 0

        if ns.cmd == "move-to-workspace":
            # niri action supports workspace by reference (index or name)
            # We'll focus the window first, then move focused window.
            niri(["action", "focus-window", "--id", str(wid)])
            # Decide if index (int) or name.
            try:
                idx = int(ns.workspace)
                niri(["action", "move-window-to-workspace", str(idx)])
            except ValueError:
                ws = find_workspace_by_name(ns.workspace)
                name = ws.get("name")
                if not name:
                    raise SystemExit("Workspace has no name")
                niri(["action", "move-window-to-workspace", str(name)])
            return 0

    if ns.cmd == "focus-workspace":
        try:
            idx = int(ns.workspace)
            niri(["action", "focus-workspace", str(idx)])
        except ValueError:
            ws = find_workspace_by_name(ns.workspace)
            name = ws.get("name")
            if not name:
                raise SystemExit("Workspace has no name")
            niri(["action", "focus-workspace", str(name)])
        return 0

    raise SystemExit("unreachable")


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/niri_socket.py

```python
#!/usr/bin/env python3
"""Low-level Niri IPC client (direct `$NIRI_SOCKET` access).

Protocol (newline-delimited JSON):
- connect to UNIX socket at `$NIRI_SOCKET`
- send JSON request on a single line + newline
- read JSON reply as a single line

This script supports:
- sending a single request JSON (raw)
- sending a batch of requests (one per line)
- printing replies (normalized JSON)
- event stream (prints events until interrupted)

Why not only `niri msg`?
- `niri msg --json` is great and should be preferred for most tasks.
- Direct socket access enables complete coverage, custom batching, and behavior identical to the
  underlying IPC protocol.

Safety:
- This script can trigger destructive actions (quit compositor, power off monitors, etc.) if you
  send those requests. Use with care.
"""

from __future__ import annotations

import argparse
import json
import os
import socket
import sys
from typing import Any, Iterable, Iterator


def socket_path() -> str:
    p = os.environ.get("NIRI_SOCKET")
    if not p:
        raise SystemExit("NIRI_SOCKET is not set. Run inside your Niri session or export it.")
    return p


def connect() -> socket.socket:
    s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    s.connect(socket_path())
    return s


def _send_line(sock: socket.socket, line: str) -> None:
    if not line.endswith("\n"):
        line += "\n"
    sock.sendall(line.encode("utf-8"))


def _read_line(fileobj) -> str:
    line = fileobj.readline()
    if not line:
        raise EOFError("socket closed")
    return line


def iter_json_lines_from_stdin() -> Iterator[Any]:
    for raw in sys.stdin:
        raw = raw.strip()
        if not raw:
            continue
        yield json.loads(raw)


def normalize(obj: Any) -> str:
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))


def send_one(req: Any) -> Any:
    with connect() as s:
        f = s.makefile("r", encoding="utf-8", newline="\n")
        _send_line(s, normalize(req))
        reply_line = _read_line(f)
        return json.loads(reply_line)


def send_many(reqs: Iterable[Any]) -> list[Any]:
    with connect() as s:
        f = s.makefile("r", encoding="utf-8", newline="\n")
        out: list[Any] = []
        for req in reqs:
            _send_line(s, normalize(req))
            reply_line = _read_line(f)
            out.append(json.loads(reply_line))
        return out


def event_stream() -> None:
    # You must send EventStream request first.
    # After that, niri writes events continuously and stops reading further requests.
    with connect() as s:
        f = s.makefile("r", encoding="utf-8", newline="\n")
        _send_line(s, normalize("EventStream"))
        first = json.loads(_read_line(f))
        print(normalize(first))
        while True:
            line = _read_line(f)
            evt = json.loads(line)
            print(normalize(evt))
            sys.stdout.flush()


def main() -> int:
    ap = argparse.ArgumentParser(prog="niri_socket.py", description="Direct Niri IPC socket client")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_raw = sub.add_parser("raw", help="Send a single request JSON from args")
    p_raw.add_argument(
        "json",
        help='Request JSON. Examples: ' '"\\\"FocusedWindow\\\"" or "{\\\"Request\\\":...}"',
    )

    p_stdin = sub.add_parser("stdin", help="Send one request per stdin line (each line is JSON)")

    sub.add_parser("event-stream", help="Request event stream and print JSON lines until interrupted")

    ns = ap.parse_args()

    if ns.cmd == "raw":
        req = json.loads(ns.json)
        reply = send_one(req)
        print(normalize(reply))
        return 0

    if ns.cmd == "stdin":
        replies = send_many(iter_json_lines_from_stdin())
        for r in replies:
            print(normalize(r))
        return 0

    if ns.cmd == "event-stream":
        event_stream()
        return 0

    raise SystemExit("unreachable")


if __name__ == "__main__":
    raise SystemExit(main())
```

