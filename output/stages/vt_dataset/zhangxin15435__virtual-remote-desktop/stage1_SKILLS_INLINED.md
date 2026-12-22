---
name: virtual-remote-desktop
description: Starts and manages a secure noVNC virtual desktop on headless Linux using Xvfb, x11vnc, and a token-gated noVNC web proxy. Use for remote visual login, captcha handling, and start/stop/status/health operations.
read_when:
  - User asks for noVNC remote login on headless Linux
  - User needs visual captcha handling on server
  - User asks to start, stop, inspect, or health-check virtual desktop
metadata:
  {"clawdbot":{"emoji":"🖥️","requires":{"bins":["Xvfb","fluxbox","x11vnc","node","python3"],"paths":["/root/.openclaw/workspace/novnc-web"],"optionalBins":["google-chrome","chromium","/root/.cache/ms-playwright/chromium-1208/chrome-linux64/chrome"]},"safety":{"persists":["WORKDIR/logs","WORKDIR/chrome-profile","WORKDIR/pids.env","WORKDIR/vncpass","WORKDIR/access.token"],"network":["api.ipify.org","ifconfig.me","checkip.amazonaws.com"],"disclosure":"Stores browser profile data (cookies/session) for persistence. Run only on trusted hosts."}}}
---

# Virtual Remote Desktop (noVNC)

## Usage (Minimal Steps)

1) Start

```bash
bash /root/.openclaw/workspace/skills/virtual-remote-desktop/scripts/start_vrd.sh
```

2) Open the `One-click URL` from output, then enter the `VNC Password`.

3) After login, check status and health:

```bash
bash /root/.openclaw/workspace/skills/virtual-remote-desktop/scripts/status_vrd.sh
bash /root/.openclaw/workspace/skills/virtual-remote-desktop/scripts/health_vrd.sh
```

4) Stop:

```bash
bash /root/.openclaw/workspace/skills/virtual-remote-desktop/scripts/stop_vrd.sh
```

## Key Configuration (Common)

- `CHROME_PROFILE_DIR`: Persistent Chrome profile directory (default `${WORKDIR}/chrome-profile`)
- `AUTO_LAUNCH_URL`: URL to open automatically after startup
- `AUTO_STOP_IDLE_SECS`: Auto-stop timeout in seconds when idle (default 900)
- `NOVNC_BIND`: Listen address (default `0.0.0.0`)
- `ACCESS_TOKEN_TTL_SECS`: Access token TTL in seconds (default 86400)

## Security and Persistence Notes

- Uses a random `VNC_PASS` by default and token-gated access.
- Stores token in `WORKDIR/access.token` with file mode `600` (not in plain `pids.env`).
- Login data is persisted in `CHROME_PROFILE_DIR` when possible, but session longevity still depends on the target site's auth/session policy.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "zhangxin15435",
  "slug": "virtual-remote-desktop",
  "displayName": "virtual-remote-desktop",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770884625375,
    "commit": "https://github.com/openclaw/skills/commit/9e1de67ea5381ae118fd50c7442804e175161702"
  },
  "history": []
}
```

### scripts/health_vrd.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

WORKDIR="${WORKDIR:-/root/.openclaw/vrd-data}"
PIDFILE="${WORKDIR}/pids.env"

if [[ ! -f "${PIDFILE}" ]]; then
  echo "[ERR] pidfile not found: ${PIDFILE}"
  exit 1
fi

# shellcheck disable=SC1090
source "${PIDFILE}"
TOKEN_VALUE=""
if [[ -n "${TOKEN_FILE:-}" ]] && [[ -f "${TOKEN_FILE}" ]]; then
  TOKEN_VALUE="$(tr -d '\r\n' < "${TOKEN_FILE}" || true)"
fi

HOST="${PUBLIC_HOST:-127.0.0.1}"
PORT="${NOVNC_PORT:-6080}"
TOKEN_QS=""
if [[ -n "${TOKEN_VALUE}" ]]; then
  TOKEN_QS="?token=${TOKEN_VALUE}"
fi

ok() { echo "[OK] $*"; }
warn() { echo "[WARN] $*"; }
err() { echo "[ERR] $*"; }

check_pid() {
  local name="$1" pid="$2"
  if [[ -n "${pid}" ]] && kill -0 "${pid}" 2>/dev/null; then
    ok "${name} pid ${pid} alive"
  else
    err "${name} not running"
  fi
}

check_pid "Xvfb" "${XVFB_PID:-}"
check_pid "fluxbox" "${FLUX_PID:-}"
check_pid "x11vnc" "${X11VNC_PID:-}"
check_pid "novnc" "${NOVNC_PID:-}"

HDR_HTML="$(curl -sSI "http://127.0.0.1:${PORT}/vnc.html${TOKEN_QS}" || true)"
if echo "${HDR_HTML}" | grep -qi "200"; then
  ok "vnc.html reachable"
else
  err "vnc.html unreachable"
fi

HDR_JS="$(curl -sSI "http://127.0.0.1:${PORT}/app/ui.js" || true)"
if echo "${HDR_JS}" | grep -qi "Content-Type: text/javascript"; then
  ok "module MIME text/javascript"
else
  err "module MIME invalid"
fi

if [[ -n "${TOKEN_VALUE}" ]]; then
  code_no_token="$(curl -s -o /dev/null -w "%{http_code}" "http://127.0.0.1:${PORT}/vnc.html" || true)"
  if [[ "${code_no_token}" == "403" ]]; then
    ok "token gate enforced"
  else
    warn "token gate not enforced (code ${code_no_token})"
  fi
  if [[ -n "${TOKEN_EXPIRES_AT_HUMAN:-}" ]]; then
    ok "token expiry: ${TOKEN_EXPIRES_AT_HUMAN}"
  fi
fi

COOKIE_FILE="${CHROME_PROFILE_DIR:-}/Default/Cookies"
if [[ -f "${COOKIE_FILE}" ]]; then
  ok "chrome cookies file exists: ${COOKIE_FILE}"
else
  warn "chrome cookies file missing: ${COOKIE_FILE}"
fi

echo "health check complete"
```

### scripts/novnc_http_ws_proxy.js

```javascript
#!/usr/bin/env node
/**
 * 用一个端口同时提供：
 * 1) noVNC 静态资源（正确 Content-Type，避免 module strict MIME 报错）
 * 2) WebSocket -> TCP VNC 代理（路径 /websockify）
 *
 * 依赖：ws（workspace/node_modules 里通常已有）
 */
const http = require("http");
const fs = require("fs");
const path = require("path");
const net = require("net");

function envInt(name, def) {
  const v = process.env[name];
  if (!v) return def;
  const n = Number(v);
  return Number.isFinite(n) ? n : def;
}

const WEB_ROOT = process.env.NOVNC_WEB || "/root/.openclaw/workspace/novnc-web";
const LISTEN_HOST = process.env.LISTEN_HOST || "0.0.0.0";
const LISTEN_PORT = envInt("NOVNC_PORT", 6080);
const WS_PATH = process.env.WS_PATH || "/websockify";
const VNC_HOST = process.env.VNC_HOST || "127.0.0.1";
const VNC_PORT = envInt("VNC_PORT", 5901);
const ACCESS_TOKEN = process.env.ACCESS_TOKEN || "";
const TOKEN_EXPIRES_AT = envInt("TOKEN_EXPIRES_AT", 0);

const MIME = {
  ".html": "text/html; charset=utf-8",
  ".js": "text/javascript; charset=utf-8",
  ".mjs": "text/javascript; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".svg": "image/svg+xml",
  ".png": "image/png",
  ".ico": "image/x-icon",
  ".ttf": "font/ttf",
  ".woff": "font/woff",
  ".woff2": "font/woff2",
  ".mp3": "audio/mpeg",
  ".oga": "audio/ogg",
};

function safeJoin(root, reqPath) {
  const decoded = decodeURIComponent(reqPath);
  const clean = decoded.replace(/\0/g, "");
  const rel = clean.replace(/^\/+/, "");
  const joined = path.join(root, rel);
  const resolved = path.resolve(joined);
  const rootResolved = path.resolve(root);
  if (!resolved.startsWith(rootResolved + path.sep) && resolved !== rootResolved) {
    return null;
  }
  return resolved;
}

function serveFile(res, filePath) {
  fs.stat(filePath, (err, st) => {
    if (err || !st.isFile()) {
      res.writeHead(404, { "Content-Type": "text/plain; charset=utf-8" });
      res.end("Not Found");
      return;
    }
    const ext = path.extname(filePath).toLowerCase();
    const ct = MIME[ext] || "application/octet-stream";
    res.writeHead(200, {
      "Content-Type": ct,
      "Content-Length": st.size,
      "Cache-Control": "no-cache",
      "X-Content-Type-Options": "nosniff",
    });
    fs.createReadStream(filePath).pipe(res);
  });
}

function parseCookies(cookieHeader) {
  const out = {};
  if (!cookieHeader) return out;
  for (const p of cookieHeader.split(";")) {
    const i = p.indexOf("=");
    if (i <= 0) continue;
    const k = p.slice(0, i).trim();
    const v = p.slice(i + 1).trim();
    out[k] = v;
  }
  return out;
}

function hasValidToken(urlObj, req) {
  if (TOKEN_EXPIRES_AT > 0 && Math.floor(Date.now() / 1000) > TOKEN_EXPIRES_AT) return false;
  if (!ACCESS_TOKEN) return true;
  if (urlObj.searchParams.get("token") === ACCESS_TOKEN) return true;
  const cookies = parseCookies(req.headers.cookie || "");
  return cookies.vrd_token === ACCESS_TOKEN;
}

const server = http.createServer((req, res) => {
  const url = new URL(req.url || "/", "http://localhost");
  const needsToken = url.pathname === "/" || url.pathname === "/vnc.html" || url.pathname === "/vnc_lite.html";
  if (needsToken && !hasValidToken(url, req)) {
    res.writeHead(403, { "Content-Type": "text/plain; charset=utf-8" });
    if (TOKEN_EXPIRES_AT > 0 && Math.floor(Date.now() / 1000) > TOKEN_EXPIRES_AT) {
      res.end("Forbidden: token expired");
    } else {
      res.end("Forbidden: invalid token");
    }
    return;
  }

  if (url.pathname === "/") {
    const target = ACCESS_TOKEN ? `/vnc.html?token=${encodeURIComponent(ACCESS_TOKEN)}` : "/vnc.html";
    res.writeHead(302, { Location: target });
    res.end();
    return;
  }

  // WebSocket upgrade 不走这里
  const p = url.pathname;
  const filePath = safeJoin(WEB_ROOT, p);
  if (!filePath) {
    res.writeHead(400, { "Content-Type": "text/plain; charset=utf-8" });
    res.end("Bad Request");
    return;
  }

  // 目录默认 index.html（noVNC 根目录里一般没有，但保留行为）
  if (p.endsWith("/")) {
    serveFile(res, path.join(filePath, "index.html"));
    return;
  }
  if ((p === "/vnc.html" || p === "/vnc_lite.html") && ACCESS_TOKEN) {
    fs.stat(filePath, (err, st) => {
      if (err || !st.isFile()) {
        res.writeHead(404, { "Content-Type": "text/plain; charset=utf-8" });
        res.end("Not Found");
        return;
      }
      const ext = path.extname(filePath).toLowerCase();
      const ct = MIME[ext] || "application/octet-stream";
      res.writeHead(200, {
        "Content-Type": ct,
        "Content-Length": st.size,
        "Cache-Control": "no-cache",
        "X-Content-Type-Options": "nosniff",
        "Set-Cookie": `vrd_token=${ACCESS_TOKEN}; HttpOnly; SameSite=Lax; Path=/`,
      });
      fs.createReadStream(filePath).pipe(res);
    });
    return;
  }
  serveFile(res, filePath);
});

let WebSocketServer;
try {
  ({ WebSocketServer } = require("ws"));
} catch (e) {
  console.error("[ERR] missing dependency 'ws'. Ensure NODE_PATH points to workspace/node_modules.");
  process.exit(1);
}

const wss = new WebSocketServer({ noServer: true });

server.on("upgrade", (req, socket, head) => {
  try {
    const url = new URL(req.url || "/", "http://localhost");
    if (url.pathname !== WS_PATH) {
      socket.destroy();
      return;
    }
    if (!hasValidToken(url, req)) {
      socket.destroy();
      return;
    }
    wss.handleUpgrade(req, socket, head, (ws) => wss.emit("connection", ws, req));
  } catch {
    socket.destroy();
  }
});

wss.on("connection", (ws) => {
  const vnc = net.createConnection({ host: VNC_HOST, port: VNC_PORT });

  ws.on("message", (data) => {
    if (vnc.writable) vnc.write(data);
  });
  ws.on("close", () => {
    vnc.destroy();
  });
  ws.on("error", () => {
    vnc.destroy();
  });

  vnc.on("data", (chunk) => {
    if (ws.readyState === ws.OPEN) ws.send(chunk);
  });
  vnc.on("close", () => {
    try {
      ws.close();
    } catch {}
  });
  vnc.on("error", () => {
    try {
      ws.close();
    } catch {}
  });
});

server.listen(LISTEN_PORT, LISTEN_HOST, () => {
  console.log(`noVNC web: http://${LISTEN_HOST}:${LISTEN_PORT}/vnc.html`);
  console.log(`ws proxy: ws://${LISTEN_HOST}:${LISTEN_PORT}${WS_PATH} -> ${VNC_HOST}:${VNC_PORT}`);
  console.log(`web root: ${WEB_ROOT}`);
});
```

### scripts/start_vrd.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

DISPLAY_NUM="${DISPLAY_NUM:-99}"
DISPLAY=":${DISPLAY_NUM}"
GEOM="${GEOM:-1920x1080}"
DEPTH="${DEPTH:-24}"
VNC_PORT="${VNC_PORT:-5901}"
NOVNC_PORT="${NOVNC_PORT:-6080}"
WORKDIR="${WORKDIR:-/root/.openclaw/vrd-data}"
NOVNC_WEB="${NOVNC_WEB:-/root/.openclaw/workspace/novnc-web}"
NOVNC_BIND="${NOVNC_BIND:-0.0.0.0}"
PUBLIC_HOST="${PUBLIC_HOST:-}"
ACCESS_TOKEN="${ACCESS_TOKEN:-}"
ACCESS_TOKEN_TTL_SECS="${ACCESS_TOKEN_TTL_SECS:-86400}"
AUTO_STOP_IDLE_SECS="${AUTO_STOP_IDLE_SECS:-900}"
AUTO_STOP_CHECK_SECS="${AUTO_STOP_CHECK_SECS:-15}"
AUTO_LAUNCH_URL="${AUTO_LAUNCH_URL:-}"

LOGDIR="${WORKDIR}/logs"
PIDFILE="${WORKDIR}/pids.env"
PASSFILE="${WORKDIR}/vncpass"
TOKEN_FILE="${WORKDIR}/access.token"
CHROME_PROFILE_DIR="${CHROME_PROFILE_DIR:-${WORKDIR}/chrome-profile}"

mkdir -p "${WORKDIR}" "${LOGDIR}"
mkdir -p "${CHROME_PROFILE_DIR}"
rm -f "/tmp/.X${DISPLAY_NUM}-lock" "/tmp/.X11-unix/X${DISPLAY_NUM}" || true

need_bin() {
  command -v "$1" >/dev/null 2>&1 || {
    echo "[ERR] missing command: $1" >&2
    exit 1
  }
}

need_bin Xvfb
need_bin fluxbox
need_bin x11vnc
need_bin node
need_bin python3
# Playwright Chromium path
CHROME_BIN="${CHROME_BIN:-/root/.cache/ms-playwright/chromium-1208/chrome-linux64/chrome}"
if [[ ! -f "${CHROME_BIN}" ]]; then
  echo "[ERR] Chrome binary not found: ${CHROME_BIN}" >&2
  exit 1
fi

if [[ ! -d "${NOVNC_WEB}" ]]; then
  echo "[ERR] NOVNC_WEB not found: ${NOVNC_WEB}" >&2
  exit 1
fi

# 让 node 能稳定 resolve 到 workspace 的依赖（尤其是 ws）
WORKSPACE="${WORKSPACE:-/root/.openclaw/workspace}"
NODE_PATH="${NODE_PATH:-${WORKSPACE}/node_modules}"

NOVNC_SERVER="/root/.openclaw/workspace/skills/virtual-remote-desktop/scripts/novnc_http_ws_proxy.js"
if [[ ! -f "${NOVNC_SERVER}" ]]; then
  echo "[ERR] missing noVNC server: ${NOVNC_SERVER}" >&2
  exit 1
fi

if [[ -z "${VNC_PASS:-}" ]]; then
  VNC_PASS="$(python3 - <<'PY'
import secrets,string
alphabet=string.ascii_letters+string.digits
print(''.join(secrets.choice(alphabet) for _ in range(16)))
PY
)"
fi

if [[ "${NOVNC_BIND}" == "0.0.0.0" ]] && [[ -z "${ACCESS_TOKEN}" ]]; then
  ACCESS_TOKEN="$(python3 - <<'PY'
import secrets
print(secrets.token_urlsafe(18))
PY
)"
fi
TOKEN_EXPIRES_AT=0
TOKEN_EXPIRES_AT_HUMAN="never"
if [[ -n "${ACCESS_TOKEN}" ]] && [[ "${ACCESS_TOKEN_TTL_SECS}" =~ ^[0-9]+$ ]] && (( ACCESS_TOKEN_TTL_SECS > 0 )); then
  TOKEN_EXPIRES_AT="$(( $(date +%s) + ACCESS_TOKEN_TTL_SECS ))"
  TOKEN_EXPIRES_AT_HUMAN="$(python3 - <<PY
import datetime
print(datetime.datetime.utcfromtimestamp(${TOKEN_EXPIRES_AT}).strftime('%Y-%m-%d %H:%M:%S UTC'))
PY
)"
fi

x11vnc -storepasswd "${VNC_PASS}" "${PASSFILE}" >/dev/null
chmod 600 "${PASSFILE}" 2>/dev/null || true

nohup Xvfb "${DISPLAY}" -screen 0 "${GEOM}x${DEPTH}" -ac +extension RANDR \
  >"${LOGDIR}/xvfb.log" 2>&1 &
XVFB_PID=$!

# Wait for Xvfb to accept connections (fluxbox/x11vnc will fail if started too early)
XSOCK="/tmp/.X11-unix/X${DISPLAY_NUM}"
for i in $(seq 1 50); do
  [[ -S "${XSOCK}" ]] || { sleep 0.1; continue; }
  # Try a quick unix socket connect (no extra X11 utils required)
  python3 - <<PY >/dev/null 2>&1 && break || true
import socket
s=socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
s.settimeout(0.2)
s.connect("${XSOCK}")
PY
  sleep 0.1
done

nohup env DISPLAY="${DISPLAY}" fluxbox \
  >"${LOGDIR}/fluxbox.log" 2>&1 &
FLUX_PID=$!

nohup x11vnc -display "${DISPLAY}" \
  -rfbauth "${PASSFILE}" \
  -rfbport "${VNC_PORT}" \
  -localhost \
  -forever \
  -shared \
  -noxdamage \
  -quiet >"${LOGDIR}/x11vnc.log" 2>&1 &
X11VNC_PID=$!

# noVNC 静态资源 + WebSocket 代理同端口提供，避免：
# - ES module 严格 MIME 校验失败
# - 静态端口 / ws 端口分离导致必须拼一大串 URL 参数
nohup env NODE_PATH="${NODE_PATH}" \
  NOVNC_WEB="${NOVNC_WEB}" \
  NOVNC_PORT="${NOVNC_PORT}" \
  LISTEN_HOST="${NOVNC_BIND}" \
  VNC_PORT="${VNC_PORT}" \
  WS_PATH="/websockify" \
  ACCESS_TOKEN="${ACCESS_TOKEN}" \
  TOKEN_EXPIRES_AT="${TOKEN_EXPIRES_AT}" \
  node "${NOVNC_SERVER}" \
  >"${LOGDIR}/novnc-http-ws.log" 2>&1 &
NOVNC_PID=$!

cat >"${PIDFILE}" <<EOF
DISPLAY=${DISPLAY}
DISPLAY_NUM=${DISPLAY_NUM}
VNC_PORT=${VNC_PORT}
NOVNC_PORT=${NOVNC_PORT}
WORKDIR=${WORKDIR}
AUTO_STOP_IDLE_SECS=${AUTO_STOP_IDLE_SECS}
AUTO_STOP_CHECK_SECS=${AUTO_STOP_CHECK_SECS}
AUTO_LAUNCH_URL=${AUTO_LAUNCH_URL}
CHROME_PROFILE_DIR=${CHROME_PROFILE_DIR}
NOVNC_BIND=${NOVNC_BIND}
PUBLIC_HOST=${PUBLIC_HOST}
TOKEN_FILE=${TOKEN_FILE}
ACCESS_TOKEN_TTL_SECS=${ACCESS_TOKEN_TTL_SECS}
TOKEN_EXPIRES_AT=${TOKEN_EXPIRES_AT}
TOKEN_EXPIRES_AT_HUMAN=${TOKEN_EXPIRES_AT_HUMAN}
XVFB_PID=${XVFB_PID}
FLUX_PID=${FLUX_PID}
X11VNC_PID=${X11VNC_PID}
NOVNC_PID=${NOVNC_PID}
EOF
chmod 600 "${PIDFILE}" 2>/dev/null || true

if [[ -n "${ACCESS_TOKEN}" ]]; then
  printf '%s\n' "${ACCESS_TOKEN}" >"${TOKEN_FILE}"
  chmod 600 "${TOKEN_FILE}" 2>/dev/null || true
else
  rm -f "${TOKEN_FILE}" 2>/dev/null || true
fi

WATCHER_PID=""
if [[ "${AUTO_STOP_IDLE_SECS}" =~ ^[0-9]+$ ]] && (( AUTO_STOP_IDLE_SECS > 0 )); then
  nohup env \
    IDLE_TIMEOUT="${AUTO_STOP_IDLE_SECS}" \
    CHECK_INTERVAL="${AUTO_STOP_CHECK_SECS}" \
    bash "/root/.openclaw/workspace/skills/virtual-remote-desktop/scripts/watch_vrd_idle.sh" "${PIDFILE}" \
    >"${LOGDIR}/idle-watcher.log" 2>&1 &
  WATCHER_PID=$!
fi
echo "WATCHER_PID=${WATCHER_PID}" >>"${PIDFILE}"

sleep 1

echo "noVNC is up."

# Try to compute a user-facing URL. Prefer public IP; fall back to the first non-loopback IP.
PUBLIC_IP=""
# Public IP (best effort; may fail if no egress)
PUBLIC_IP=$(python3 - <<'PY' 2>/dev/null || true
import urllib.request
for u in ("https://api.ipify.org", "https://ifconfig.me/ip", "https://checkip.amazonaws.com"):
    try:
        v=urllib.request.urlopen(u, timeout=2).read().decode().strip()
        if v and len(v) < 64:
            print(v)
            break
    except Exception:
        pass
PY
)
LOCAL_IP=$(python3 - <<'PY' 2>/dev/null || true
import socket
s=socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
try:
    s.connect(("8.8.8.8", 80))
    print(s.getsockname()[0])
except Exception:
    pass
finally:
    s.close()
PY
)
HOST_IP="${PUBLIC_HOST:-${PUBLIC_IP:-${LOCAL_IP}}}"
TOKEN_QS=""
if [[ -n "${ACCESS_TOKEN}" ]]; then
  TOKEN_QS="?token=${ACCESS_TOKEN}"
fi

if [[ "${NOVNC_BIND}" == "0.0.0.0" ]] && [[ -n "${HOST_IP}" ]]; then
  echo "One-click URL (public): http://${HOST_IP}:${NOVNC_PORT}/vnc.html${TOKEN_QS}"
  echo "WebSocket (public): ws://${HOST_IP}:${NOVNC_PORT}/websockify"
else
  echo "URL (local bind): http://127.0.0.1:${NOVNC_PORT}/vnc.html${TOKEN_QS}"
  echo "WebSocket (local bind): ws://127.0.0.1:${NOVNC_PORT}/websockify"
  echo "SSH tunnel example:"
  echo "  ssh -L ${NOVNC_PORT}:127.0.0.1:${NOVNC_PORT} <user>@<server>"
fi

echo "Password: ${VNC_PASS}"
if [[ -n "${ACCESS_TOKEN}" ]]; then
  echo "Access token: ${ACCESS_TOKEN}"
  echo "Token expires: ${TOKEN_EXPIRES_AT_HUMAN}"
fi
echo "DISPLAY: ${DISPLAY}"
echo "PIDFILE: ${PIDFILE}"
echo "Logs: ${LOGDIR}"
echo "Bind: ${NOVNC_BIND}"
echo "Profile: ${CHROME_PROFILE_DIR}"
if [[ -n "${WATCHER_PID}" ]]; then
  echo "Auto-stop: enabled (idle ${AUTO_STOP_IDLE_SECS}s, check ${AUTO_STOP_CHECK_SECS}s)"
else
  echo "Auto-stop: disabled"
fi
echo
echo "Launch browser:"
echo "  DISPLAY=${DISPLAY} ${CHROME_BIN} --no-sandbox --disable-dev-shm-usage --user-data-dir=${CHROME_PROFILE_DIR} --profile-directory=Default https://lp.mogic.dev/login"
echo
echo "First-use guide:"
echo "  1) Open One-click URL above"
echo "  2) Input VNC password"
echo "  3) Complete login in Chrome"
echo "  4) Verify persistence: bash /root/.openclaw/workspace/skills/virtual-remote-desktop/scripts/status_vrd.sh"
echo "  5) Run health check: bash /root/.openclaw/workspace/skills/virtual-remote-desktop/scripts/health_vrd.sh"

if [[ -n "${AUTO_LAUNCH_URL}" ]]; then
  nohup env DISPLAY="${DISPLAY}" ${CHROME_BIN} \
    --no-sandbox \
    --disable-dev-shm-usage \
    --user-data-dir="${CHROME_PROFILE_DIR}" \
    --profile-directory=Default \
    --new-window "${AUTO_LAUNCH_URL}" \
    >"${LOGDIR}/chrome.log" 2>&1 &
  echo "Auto-launched Chrome: ${AUTO_LAUNCH_URL}"
fi
```

### scripts/status_vrd.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

WORKDIR="${WORKDIR:-/root/.openclaw/vrd-data}"
PIDFILE="${WORKDIR}/pids.env"

is_alive() {
  local pid="$1"
  if [[ -n "${pid}" ]] && kill -0 "${pid}" 2>/dev/null; then
    echo "up (${pid})"
  else
    echo "down"
  fi
}

if [[ ! -f "${PIDFILE}" ]]; then
  echo "status: down (no pidfile)"
  exit 1
fi

# shellcheck disable=SC1090
source "${PIDFILE}"
TOKEN_VALUE=""
if [[ -n "${TOKEN_FILE:-}" ]] && [[ -f "${TOKEN_FILE}" ]]; then
  TOKEN_VALUE="$(tr -d '\r\n' < "${TOKEN_FILE}" || true)"
fi

COOKIE_FILE="${CHROME_PROFILE_DIR:-}/Default/Cookies"
LOGIN_STATE="missing"
if [[ -f "${COOKIE_FILE}" ]]; then
  LOGIN_STATE="present"
fi
URL_HOST="${PUBLIC_HOST:-127.0.0.1}"
if [[ "${NOVNC_BIND:-127.0.0.1}" == "0.0.0.0" ]] && [[ -z "${PUBLIC_HOST:-}" ]]; then
  URL_HOST="0.0.0.0"
fi
TOKEN_QS=""
if [[ -n "${TOKEN_VALUE}" ]]; then
  TOKEN_QS="?token=${TOKEN_VALUE}"
fi
TOKEN_LABEL="disabled"
if [[ -n "${TOKEN_VALUE}" ]]; then
  TOKEN_LABEL="${TOKEN_VALUE:0:6}...${TOKEN_VALUE: -4}"
fi

echo "status:"
echo "  Xvfb:      $(is_alive "${XVFB_PID:-}")"
echo "  fluxbox:   $(is_alive "${FLUX_PID:-}")"
echo "  x11vnc:    $(is_alive "${X11VNC_PID:-}")"
echo "  novnc:     $(is_alive "${NOVNC_PID:-}")"
echo "  watcher:   $(is_alive "${WATCHER_PID:-}")"
echo "  display:   ${DISPLAY:-unknown}"
echo "  vnc_port:  ${VNC_PORT:-unknown}"
echo "  bind:      ${NOVNC_BIND:-unknown}"
echo "  profile:   ${CHROME_PROFILE_DIR:-unknown}"
echo "  cookies:   ${LOGIN_STATE} (${COOKIE_FILE})"
echo "  token:     ${TOKEN_LABEL}"
echo "  token_exp: ${TOKEN_EXPIRES_AT_HUMAN:-unknown}"
echo "  auto_stop: idle=${AUTO_STOP_IDLE_SECS:-0}s check=${AUTO_STOP_CHECK_SECS:-0}s"
echo "  novnc_url: http://${URL_HOST}:${NOVNC_PORT:-6080}/vnc.html${TOKEN_QS}"
echo "  ws_url:    ws://${URL_HOST}:${NOVNC_PORT:-6080}/websockify"
```

### scripts/stop_vrd.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

WORKDIR="${WORKDIR:-/root/.openclaw/vrd-data}"
PIDFILE="${WORKDIR}/pids.env"
KILL_BROWSER="${KILL_BROWSER:-0}"
SELF_PID=$$

kill_if_alive() {
  local pid="$1"
  if [[ -n "${pid}" ]] && [[ "${pid}" != "${SELF_PID}" ]] && kill -0 "${pid}" 2>/dev/null; then
    kill "${pid}" 2>/dev/null || true
  fi
}

if [[ -f "${PIDFILE}" ]]; then
  # shellcheck disable=SC1090
  source "${PIDFILE}"
  kill_if_alive "${WATCHER_PID:-}"
  # 兼容旧版本（曾经用 python http.server 起静态服务）
  kill_if_alive "${HTTP_PID:-}"
  kill_if_alive "${NOVNC_PID:-}"
  kill_if_alive "${X11VNC_PID:-}"
  kill_if_alive "${FLUX_PID:-}"
  kill_if_alive "${XVFB_PID:-}"
  if [[ "${KILL_BROWSER}" == "1" ]] && [[ -n "${CHROME_PROFILE_DIR:-}" ]]; then
    pkill -f "google-chrome.*--user-data-dir=${CHROME_PROFILE_DIR}" 2>/dev/null || true
  fi
  rm -f "${TOKEN_FILE:-}" 2>/dev/null || true
  rm -f "${PIDFILE}"
else
  echo "[WARN] PIDFILE not found: ${PIDFILE}"
fi

sleep 1

# Fallback cleanup for stale processes
pkill -f "x11vnc -display :${DISPLAY_NUM:-99}" 2>/dev/null || true
pkill -f "Xvfb :${DISPLAY_NUM:-99}" 2>/dev/null || true
pkill -f "websockify.*:${NOVNC_PORT:-6080}" 2>/dev/null || true
pkill -f "http\\.server.*${NOVNC_PORT:-6080}" 2>/dev/null || true
pkill -f "novnc_http_ws_proxy\\.js" 2>/dev/null || true

echo "Stopped virtual remote desktop stack."
```

### scripts/watch_vrd_idle.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

PIDFILE="${1:-/root/.openclaw/vrd-data/pids.env}"
IDLE_TIMEOUT="${IDLE_TIMEOUT:-900}"
CHECK_INTERVAL="${CHECK_INTERVAL:-15}"

if [[ ! "${IDLE_TIMEOUT}" =~ ^[0-9]+$ ]] || [[ ! "${CHECK_INTERVAL}" =~ ^[0-9]+$ ]]; then
  echo "[ERR] IDLE_TIMEOUT/CHECK_INTERVAL must be integers" >&2
  exit 1
fi
if (( IDLE_TIMEOUT <= 0 )) || (( CHECK_INTERVAL <= 0 )); then
  exit 0
fi

if [[ ! -f "${PIDFILE}" ]]; then
  echo "[WARN] PIDFILE not found: ${PIDFILE}"
  exit 0
fi

# shellcheck disable=SC1090
source "${PIDFILE}"

SELF_PID=$$
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
STOP_SCRIPT="${SCRIPT_DIR}/stop_vrd.sh"
idle_for=0

while true; do
  if [[ ! -f "${PIDFILE}" ]]; then
    exit 0
  fi

  # shellcheck disable=SC1090
  source "${PIDFILE}"

  if [[ -n "${NOVNC_PID:-}" ]] && ! kill -0 "${NOVNC_PID}" 2>/dev/null; then
    exit 0
  fi
  if [[ -n "${SELF_PID}" ]] && ! kill -0 "${SELF_PID}" 2>/dev/null; then
    exit 0
  fi

  conn_count="$(ss -Htan state established "( sport = :${NOVNC_PORT} )" 2>/dev/null | wc -l | tr -d ' ')"
  if [[ ! "${conn_count}" =~ ^[0-9]+$ ]]; then
    conn_count=0
  fi

  if (( conn_count > 0 )); then
    idle_for=0
  else
    idle_for=$((idle_for + CHECK_INTERVAL))
  fi

  if (( idle_for >= IDLE_TIMEOUT )); then
    echo "[INFO] noVNC idle for ${idle_for}s, auto stopping..."
    WORKDIR="${WORKDIR:-/root/.openclaw/vrd-data}" bash "${STOP_SCRIPT}" || true
    exit 0
  fi

  sleep "${CHECK_INTERVAL}"
done
```

