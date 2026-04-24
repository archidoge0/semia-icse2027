---
name: voice-log
description: Background voice journaling with Soniox realtime STT for OpenClaw. Requires SONIOX_API_KEY. Get/create your Soniox API key at https://soniox.com/speech-to-text. Use when the user asks to start or stop passive speech logging (especially commands like "start voice journal", "start voice log", and "end voice journal"), or asks for a summary/transcript of the last N minutes of conversation.
metadata: {"openclaw":{"requires":{"bins":["node","arecord|rec|ffmpeg"],"env":{"SONIOX_API_KEY":"required - Soniox API key"},"note":"Captures microphone audio locally and streams audio to Soniox realtime STT only while journal is running."}}}
---

# Voice log

Conversation journal that uses Soniox realtime STT in a background daemon that:
- Captures microphone audio continuously.
- Keeps a text-only log file, with live conversation logs bucketed by minute.
- Keeps only the latest 60 minutes (for now).

## Commands

Run from this skill directory:

```bash
npm install
node scripts/voice_journal_ctl.js start
node scripts/voice_journal_ctl.js end
node scripts/voice_journal_ctl.js status
node scripts/voice_journal_ctl.js last 10
```

## OpenClaw trigger handling

When user says:
- `start voice journal`: run `node scripts/voice_journal_ctl.js start`.
- `start voice log`: run `node scripts/voice_journal_ctl.js start`.
- `start voice log ["en","de"]`: run `node scripts/voice_journal_ctl.js start '["en","de"]'`.
- `end voice journal`: run `node scripts/voice_journal_ctl.js end`.
- `summarize what we talked about for last 10 minutes`: run `node scripts/voice_journal_ctl.js last 10`, then summarize the returned text.

Always:
- Reply with only the requested outcome in one short sentence.
- Do not paste raw command output or transcript snippets unless the user explicitly asks for raw transcript/log text.
- If no text exists in range, report that explicitly.
- Never fabricate transcript text.

## Required env

Set:
- `SONIOX_API_KEY` (required)
- Get/create key: https://soniox.com/speech-to-text

Optional:
- None. Runtime settings are intentionally hard-coded except language hints passed in the `start` command.

## Fixed defaults

- Data directory: `./.data` under this skill.
- Soniox websocket endpoint: SDK default (`SONIOX_API_WS_URL`).
- Soniox model: `stt-rt-v4`.
- `last` output cap: `1800` chars by default, or override per command with `--max-chars`.
- Daemon environment: only `SONIOX_API_KEY` (and optional language hints) is forwarded; unrelated host env secrets are not inherited.

## Audio capture defaults

Auto-selects available command by platform. Recommended:
- Linux: `arecord -q -f S16_LE -r 16000 -c 1 -t raw`
- macOS: `sox -q -d -t raw -b 16 -e signed-integer -r 16000 -c 1 -`

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "easwee",
  "slug": "voice-log",
  "displayName": "Voice Log",
  "latest": {
    "version": "0.1.5",
    "publishedAt": 1771781752645,
    "commit": "https://github.com/openclaw/skills/commit/f76f742ec77bab69fb0b211e8934f38246010235"
  },
  "history": [
    {
      "version": "0.1.1",
      "publishedAt": 1771779461717,
      "commit": "https://github.com/openclaw/skills/commit/9b05badf061d50a4832665e6d25ade4cbe3812a3"
    }
  ]
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Voice Log"
  short_description: "OpenClaw live conversation journal powered by Soniox."
  default_prompt: "Use $voice-log to start or stop Soniox voice journaling (requires SONIOX_API_KEY), then summarize recent minutes from the rolling 1-hour transcript."
policy:
  allow_implicit_invocation: false
```

### package.json

```json
{
  "name": "@openclaw/voice-log",
  "version": "0.1.5",
  "description": "OpenClaw live conversation journal powered by Soniox STT (requires SONIOX_API_KEY from https://soniox.com/speech-to-text)",
  "author": "local",
  "license": "MIT",
  "keywords": [
    "openclaw",
    "skill",
    "voice",
    "journal",
    "soniox",
    "stt"
  ],
  "openclaw": {
    "skill": true,
    "triggers": [
      "start voice journal",
      "start voice log",
      "end voice journal",
      "summarize last 10 minutes"
    ],
    "capabilities": [
      "background-stt",
      "rolling-minute-log",
      "conversation-recap"
    ],
    "requirements": {
      "bins": [
        "node",
        "arecord|rec|ffmpeg"
      ],
      "env": {
        "SONIOX_API_KEY": "required - Soniox API key"
      }
    }
  },
  "files": [
    "SKILL.md",
    "scripts/"
  ],
  "scripts": {
    "start-journal": "node scripts/voice_journal_ctl.js start",
    "end-journal": "node scripts/voice_journal_ctl.js end",
    "status-journal": "node scripts/voice_journal_ctl.js status",
    "last-journal": "node scripts/voice_journal_ctl.js last"
  },
  "dependencies": {
    "@soniox/node": "^1.1.1"
  }
}
```

### scripts/voice_journal_ctl.js

```javascript
#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");
const { spawn, spawnSync } = require("child_process");

const skillRoot = path.resolve(__dirname, "..");
const dataDir = path.join(skillRoot, ".data");
const paths = {
  dataDir,
  state: path.join(dataDir, "state.json"),
  pid: path.join(dataDir, "daemon.pid"),
  journal: path.join(dataDir, "journal.log"),
  daemonOut: path.join(dataDir, "daemon.out.log"),
  daemonErr: path.join(dataDir, "daemon.err.log"),
  daemonScript: path.join(__dirname, "voice_journal_daemon.js"),
};

function ensureDir() {
  fs.mkdirSync(paths.dataDir, { recursive: true });
}

function copyIfSet(target, key) {
  if (process.env[key]) target[key] = process.env[key];
}

function parseLanguageHintsFromArgs(args) {
  if (!Array.isArray(args) || args.length === 0) return null;

  let candidate = null;
  const flag = args.find((a) => a.startsWith("--language-hints="));
  if (flag) {
    candidate = flag.slice("--language-hints=".length);
  } else if (args[0] && args[0].trim().startsWith("[")) {
    candidate = args.join(" ");
  }
  if (!candidate) return null;

  try {
    const parsed = JSON.parse(candidate);
    if (!Array.isArray(parsed)) return null;
    const cleaned = parsed
      .map((v) => String(v).trim().toLowerCase())
      .filter(Boolean);
    if (cleaned.length === 0) return null;
    return [...new Set(cleaned)];
  } catch (_) {
    return null;
  }
}

function isPidRunning(pid) {
  if (!Number.isInteger(pid) || pid <= 1) return false;
  try {
    process.kill(pid, 0);
    return true;
  } catch (_) {
    return false;
  }
}

function readState() {
  if (!fs.existsSync(paths.state)) return null;
  try {
    return JSON.parse(fs.readFileSync(paths.state, "utf8"));
  } catch (_) {
    return null;
  }
}

function readPid() {
  if (!fs.existsSync(paths.pid)) return null;
  const raw = fs.readFileSync(paths.pid, "utf8").trim();
  const pid = Number(raw);
  return Number.isInteger(pid) ? pid : null;
}

function status() {
  const state = readState();
  const pid = readPid() || (state && Number(state.pid)) || null;
  const running = !!pid && isPidRunning(pid);
  const out = {
    running,
    pid,
    stateFile: paths.state,
    journalFile: paths.journal,
    daemonOut: paths.daemonOut,
    daemonErr: paths.daemonErr,
    state,
  };
  console.log(JSON.stringify(out, null, 2));
  return running;
}

function start() {
  ensureDir();
  if (!process.env.SONIOX_API_KEY) {
    console.error("SONIOX_API_KEY is required.");
    process.exit(2);
  }
  const depCheck = spawnSync(
    process.execPath,
    ["-e", "require.resolve('@soniox/node')"],
    { cwd: skillRoot, stdio: "ignore" }
  );
  if (depCheck.status !== 0) {
    console.error("Missing dependency '@soniox/node'. Run `npm install` in this skill directory.");
    process.exit(2);
  }

  const pid = readPid();
  if (pid && isPidRunning(pid)) {
    console.log(`Voice journal already running (pid ${pid}).`);
    status();
    return;
  }

  const startArgs = process.argv.slice(3);
  const languageHints = parseLanguageHintsFromArgs(startArgs);
  const daemonEnv = {};
  copyIfSet(daemonEnv, "PATH");
  copyIfSet(daemonEnv, "HOME");
  copyIfSet(daemonEnv, "LANG");
  copyIfSet(daemonEnv, "LC_ALL");
  copyIfSet(daemonEnv, "XDG_RUNTIME_DIR");
  copyIfSet(daemonEnv, "PULSE_SERVER");
  copyIfSet(daemonEnv, "ALSA_CONFIG_PATH");
  copyIfSet(daemonEnv, "DBUS_SESSION_BUS_ADDRESS");
  daemonEnv.SONIOX_API_KEY = process.env.SONIOX_API_KEY;
  if (languageHints && languageHints.length > 0) {
    daemonEnv.VOICE_JOURNAL_LANGUAGE_HINTS = JSON.stringify(languageHints);
  }

  const outFd = fs.openSync(paths.daemonOut, "a");
  const errFd = fs.openSync(paths.daemonErr, "a");
  const child = spawn(process.execPath, [paths.daemonScript], {
    detached: true,
    stdio: ["ignore", outFd, errFd],
    env: daemonEnv,
  });
  child.unref();

  console.log(`Voice journal start requested (pid ${child.pid}).`);
  if (languageHints && languageHints.length > 0) {
    console.log(`Language hints: ${JSON.stringify(languageHints)}`);
  }
  console.log("Use `node scripts/voice_journal_ctl.js status` to confirm readiness.");
}

async function end() {
  const pid = readPid();
  if (!pid || !isPidRunning(pid)) {
    console.log("Voice journal is not running.");
    return;
  }
  process.kill(pid, "SIGTERM");

  const deadline = Date.now() + 8000;
  while (Date.now() < deadline) {
    if (!isPidRunning(pid)) {
      console.log(`Voice journal stopped (pid ${pid}).`);
      return;
    }
    await new Promise((r) => setTimeout(r, 150));
  }
  console.log(`Stop signal sent to pid ${pid}; process still running.`);
}

function last(minutesArg) {
  const minutes = Number.parseInt(minutesArg || "10", 10);
  const safeMinutes = Number.isFinite(minutes) && minutes > 0 ? minutes : 10;
  const cutoff = Date.now() - safeMinutes * 60 * 1000;

  if (!fs.existsSync(paths.journal)) {
    console.log("");
    return;
  }

  const lines = fs
    .readFileSync(paths.journal, "utf8")
    .split("\n")
    .map((line) => line.trim())
    .filter(Boolean);

  const selected = [];
  for (const line of lines) {
    const tab = line.indexOf("\t");
    if (tab < 0) continue;
    const minute = line.slice(0, tab).trim();
    const text = line.slice(tab + 1).trim();
    const ms = Date.parse(minute);
    if (!Number.isNaN(ms) && ms >= cutoff && text) {
      selected.push({ minute, text });
    }
  }

  if (selected.length === 0) {
    console.log("");
    return;
  }

  const out = selected.map((s) => `[${s.minute}] ${s.text}`).join("\n");
  const args = process.argv.slice(2);
  const full = args.includes("--full");
  const maxCharsArg = args.find((a) => a.startsWith("--max-chars="));
  const argMax = maxCharsArg ? Number.parseInt(maxCharsArg.split("=")[1], 10) : NaN;
  const maxChars = Number.isFinite(argMax) && argMax > 0 ? argMax : 1800;

  if (full || out.length <= maxChars) {
    console.log(out);
    return;
  }

  console.log(out.slice(-maxChars));
}

async function main() {
  const cmd = (process.argv[2] || "").trim().toLowerCase();
  switch (cmd) {
    case "start":
      start();
      return;
    case "end":
    case "stop":
      await end();
      return;
    case "status":
      status();
      return;
    case "last":
      last(process.argv[3]);
      return;
    default:
      console.log(
        [
          "Usage:",
          "  node scripts/voice_journal_ctl.js start",
          "  node scripts/voice_journal_ctl.js start '[\"en\",\"de\"]'",
          "  node scripts/voice_journal_ctl.js start --language-hints='[\"en\",\"de\"]'",
          "  node scripts/voice_journal_ctl.js end",
          "  node scripts/voice_journal_ctl.js status",
          "  node scripts/voice_journal_ctl.js last [minutes] [--full] [--max-chars=1800]",
        ].join("\n")
      );
  }
}

main().catch((err) => {
  console.error(err && err.stack ? err.stack : String(err));
  process.exit(1);
});
```

### scripts/voice_journal_daemon.js

```javascript
#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");
const { spawn, spawnSync } = require("child_process");
const { RealtimeSttSession, SONIOX_API_WS_URL } = require("@soniox/node");

const SAMPLE_RATE = 16000;
const BYTES_PER_SECOND = SAMPLE_RATE * 2;
const RECONNECT_MS = 15 * 60 * 1000;
const ROLLING_WINDOW_MS = 60 * 60 * 1000;
const MAX_PENDING_AUDIO_BYTES = 30 * BYTES_PER_SECOND;
const FLUSH_INTERVAL_MS = 3000;

const skillRoot = path.resolve(__dirname, "..");
const dataDir = path.join(skillRoot, ".data");
const sonioxApiKey = (process.env.SONIOX_API_KEY || "").trim();
// Prevent accidental secret propagation to child processes.
delete process.env.SONIOX_API_KEY;
const paths = {
  dataDir,
  state: path.join(dataDir, "state.json"),
  pid: path.join(dataDir, "daemon.pid"),
  journal: path.join(dataDir, "journal.log"),
  daemonOut: path.join(dataDir, "daemon.out.log"),
  daemonErr: path.join(dataDir, "daemon.err.log"),
};
const baseChildEnv = {};
if (process.env.PATH) baseChildEnv.PATH = process.env.PATH;
if (process.env.HOME) baseChildEnv.HOME = process.env.HOME;
if (process.env.LANG) baseChildEnv.LANG = process.env.LANG;
if (process.env.LC_ALL) baseChildEnv.LC_ALL = process.env.LC_ALL;
if (process.env.XDG_RUNTIME_DIR) baseChildEnv.XDG_RUNTIME_DIR = process.env.XDG_RUNTIME_DIR;
if (process.env.PULSE_SERVER) baseChildEnv.PULSE_SERVER = process.env.PULSE_SERVER;
if (process.env.ALSA_CONFIG_PATH) baseChildEnv.ALSA_CONFIG_PATH = process.env.ALSA_CONFIG_PATH;
if (process.env.DBUS_SESSION_BUS_ADDRESS) {
  baseChildEnv.DBUS_SESSION_BUS_ADDRESS = process.env.DBUS_SESSION_BUS_ADDRESS;
}

let audioProc = null;
let session = null;
let sessionBaseEpochMs = 0;
let rotating = false;
let shuttingDown = false;
let pendingAudioChunks = [];
let pendingAudioBytes = 0;
let reconnectTimer = null;
let flushTimer = null;
let stateTimer = null;
const minuteBuckets = new Map();
const recentTokenKeys = new Set();
const recentTokenQueue = [];
const MAX_RECENT_TOKENS = 12000;
let configuredLanguageHints = null;
let disableLanguageHints = false;
let recoverTimer = null;
let lastStreamErrorLogAt = 0;

function ensureDir() {
  fs.mkdirSync(paths.dataDir, { recursive: true });
  try {
    fs.chmodSync(paths.dataDir, 0o700);
  } catch (_) {
    // Best effort hardening.
  }
}

function hardenFile(pathname) {
  try {
    if (fs.existsSync(pathname)) {
      fs.chmodSync(pathname, 0o600);
    }
  } catch (_) {
    // Best effort hardening.
  }
}

function atomicWrite(pathname, content) {
  const tmp = `${pathname}.tmp`;
  fs.writeFileSync(tmp, content, { mode: 0o600 });
  fs.renameSync(tmp, pathname);
  hardenFile(pathname);
}

function nowIso() {
  return new Date().toISOString();
}

function safeNumber(v) {
  const n = Number(v);
  return Number.isFinite(n) ? n : null;
}

function parseLanguageHints() {
  const raw = process.env.VOICE_JOURNAL_LANGUAGE_HINTS;
  if (!raw || !raw.trim()) return null;
  try {
    const parsed = JSON.parse(raw);
    if (!Array.isArray(parsed)) return null;
    const cleaned = parsed
      .map((v) => String(v).trim().toLowerCase())
      .filter(Boolean);
    return cleaned.length > 0 ? cleaned : null;
  } catch (_) {
    return null;
  }
}

function shouldLogStreamErrorNow() {
  const now = Date.now();
  if (now - lastStreamErrorLogAt < 3000) {
    return false;
  }
  lastStreamErrorLogAt = now;
  return true;
}

function scheduleRecover(delayMs = 800) {
  if (shuttingDown || recoverTimer) return;
  recoverTimer = setTimeout(async () => {
    recoverTimer = null;
    await rotateSession();
  }, delayMs);
}

function minuteKeyFromEpochMs(ms) {
  const d = new Date(ms);
  d.setUTCSeconds(0, 0);
  return d.toISOString().slice(0, 16) + "Z";
}

function log(...args) {
  const line = `[${nowIso()}] ${args.join(" ")}\n`;
  fs.appendFileSync(paths.daemonOut, line, { mode: 0o600 });
  hardenFile(paths.daemonOut);
}

function logError(...args) {
  const line = `[${nowIso()}] ${args.join(" ")}\n`;
  fs.appendFileSync(paths.daemonErr, line, { mode: 0o600 });
  hardenFile(paths.daemonErr);
}

function isCommandAvailable(cmd) {
  const result = spawnSync("which", [cmd], {
    env: baseChildEnv,
    stdio: "ignore",
  });
  return result.status === 0;
}

function resolveAudioCommand() {
  const platform = process.platform;
  const candidates = [];

  if (platform === "linux") {
    candidates.push({
      probe: "arecord",
      cmd: "arecord",
      args: ["-q", "-f", "S16_LE", "-r", String(SAMPLE_RATE), "-c", "1", "-t", "raw"],
      source: "linux-arecord",
    });
    candidates.push({
      probe: "rec",
      cmd: "rec",
      args: ["-q", "-d", "-t", "raw", "-b", "16", "-e", "signed-integer", "-r", String(SAMPLE_RATE), "-c", "1", "-"],
      source: "linux-rec",
    });
    candidates.push({
      probe: "ffmpeg",
      cmd: "ffmpeg",
      args: ["-loglevel", "error", "-f", "pulse", "-i", "default", "-ac", "1", "-ar", String(SAMPLE_RATE), "-f", "s16le", "-"],
      source: "linux-ffmpeg-pulse",
    });
  } else if (platform === "darwin") {
    candidates.push({
      probe: "rec",
      cmd: "rec",
      args: ["-q", "-d", "-t", "raw", "-b", "16", "-e", "signed-integer", "-r", String(SAMPLE_RATE), "-c", "1", "-"],
      source: "macos-rec",
    });
    candidates.push({
      probe: "ffmpeg",
      cmd: "ffmpeg",
      args: ["-loglevel", "error", "-f", "avfoundation", "-i", ":0", "-ac", "1", "-ar", String(SAMPLE_RATE), "-f", "s16le", "-"],
      source: "macos-ffmpeg-avfoundation",
    });
  }

  for (const c of candidates) {
    if (isCommandAvailable(c.probe)) {
      return c;
    }
  }

  throw new Error(
    "No supported microphone capture command found (need arecord, rec, or ffmpeg)."
  );
}

function appendTokenText(minuteKey, tokenText) {
  const prior = minuteBuckets.get(minuteKey) || "";
  const next = `${prior}${tokenText}`;
  minuteBuckets.set(minuteKey, next);
}

function pruneOldMinutes() {
  const cutoff = Date.now() - ROLLING_WINDOW_MS;
  for (const [k] of minuteBuckets.entries()) {
    const ms = Date.parse(k);
    if (!Number.isNaN(ms) && ms < cutoff) {
      minuteBuckets.delete(k);
    }
  }
}

function flushJournal() {
  pruneOldMinutes();
  const lines = Array.from(minuteBuckets.entries())
    .sort(([a], [b]) => Date.parse(a) - Date.parse(b))
    .map(([minute, text]) => `${minute}\t${text}`)
    .filter((line) => line.trim().length > 0);
  atomicWrite(paths.journal, lines.join("\n") + (lines.length ? "\n" : ""));
}

function writeState(extra = {}) {
  const state = {
    running: !shuttingDown,
    pid: process.pid,
    startedAt: startedAtIso,
    updatedAt: nowIso(),
    journalFile: paths.journal,
    reconnectEveryMinutes: 15,
    keepsMinutes: 60,
    ...extra,
  };
  atomicWrite(paths.state, JSON.stringify(state, null, 2));
}

function enqueueAudio(buf) {
  pendingAudioChunks.push(buf);
  pendingAudioBytes += buf.length;
  while (pendingAudioBytes > MAX_PENDING_AUDIO_BYTES && pendingAudioChunks.length > 0) {
    const drop = pendingAudioChunks.shift();
    pendingAudioBytes -= drop.length;
  }
}

function streamAudioChunk(buf) {
  if (!session) {
    enqueueAudio(buf);
    return;
  }
  try {
    session.sendAudio(new Uint8Array(buf));
  } catch (err) {
    enqueueAudio(buf);
    const msg = err && err.message ? err.message : String(err);
    if (shouldLogStreamErrorNow()) {
      logError("sendAudio failed:", msg);
    }
    if (msg.includes('session is in "error" state')) {
      scheduleRecover(500);
    }
  }
}

function flushPendingAudio() {
  if (!session || pendingAudioChunks.length === 0) {
    return;
  }
  const chunks = pendingAudioChunks;
  pendingAudioChunks = [];
  pendingAudioBytes = 0;
  for (const c of chunks) {
    try {
      session.sendAudio(new Uint8Array(c));
    } catch (err) {
      enqueueAudio(c);
      logError("pending flush failed:", err && err.message ? err.message : String(err));
      break;
    }
  }
}

function processResult(result) {
  if (!result || !Array.isArray(result.tokens)) {
    return;
  }
  for (const token of result.tokens) {
    if (!token || !token.text) {
      continue;
    }
    if (token.is_final === false) {
      continue;
    }
    const startMs =
      safeNumber(token.start_ms) ??
      safeNumber(token.startMs) ??
      safeNumber(token.end_ms) ??
      safeNumber(token.endMs) ??
      0;
    const endMs =
      safeNumber(token.end_ms) ??
      safeNumber(token.endMs) ??
      startMs;
    const dedupeKey = `${startMs}:${endMs}:${token.text}`;
    if (recentTokenKeys.has(dedupeKey)) {
      continue;
    }
    recentTokenKeys.add(dedupeKey);
    recentTokenQueue.push(dedupeKey);
    if (recentTokenQueue.length > MAX_RECENT_TOKENS) {
      const stale = recentTokenQueue.shift();
      recentTokenKeys.delete(stale);
    }
    const minuteKey = minuteKeyFromEpochMs(sessionBaseEpochMs + startMs);
    appendTokenText(minuteKey, String(token.text));
  }
}

async function closeSessionGracefully() {
  if (!session) return;
  const s = session;
  session = null;
  const methods = ["finish", "close", "disconnect", "end"];
  for (const m of methods) {
    if (typeof s[m] === "function") {
      try {
        await s[m]();
      } catch (err) {
        logError(`${m} failed:`, err && err.message ? err.message : String(err));
      }
      return;
    }
  }
}

async function createSession() {
  if (!sonioxApiKey) {
    throw new Error("SONIOX_API_KEY is required");
  }

  const wsUrl = SONIOX_API_WS_URL;
  if (configuredLanguageHints === null) {
    configuredLanguageHints = parseLanguageHints();
  }
  const languageHints = disableLanguageHints ? null : configuredLanguageHints;
  const sessionConfig = {
    model: "stt-rt-v4",
    audio_format: "pcm_s16le",
    sample_rate: SAMPLE_RATE,
    num_channels: 1,
  };
  if (languageHints) {
    sessionConfig.language_hints = languageHints;
  }
  const s = new RealtimeSttSession(sonioxApiKey, wsUrl, sessionConfig);

  s.on("connected", () => {
    log("Soniox session started");
    if (languageHints) {
      log("language_hints:", JSON.stringify(languageHints));
    }
  });
  s.on("result", (result) => {
    processResult(result);
  });
  s.on("error", (err) => {
    const msg = err && err.message ? err.message : String(err);
    logError("Soniox session error:", msg);
    if (msg.toLowerCase().includes("invalid language hint")) {
      disableLanguageHints = true;
      logError("Disabling language_hints and reconnecting.");
    }
    scheduleRecover(500);
  });
  s.on("finished", () => {
    log("Soniox session finished");
  });
  s.on("disconnected", (reason) => {
    log("Soniox session disconnected", reason ? `reason=${reason}` : "");
  });

  await s.connect();
  session = s;
  sessionBaseEpochMs = Date.now();
  writeState({ sessionStartedAt: nowIso() });
  flushPendingAudio();
}

async function rotateSession() {
  if (rotating || shuttingDown) return;
  rotating = true;
  try {
    log("Rotating Soniox session");
    await closeSessionGracefully();
    await createSession();
  } catch (err) {
    logError("rotateSession failed:", err && err.message ? err.message : String(err));
  } finally {
    rotating = false;
  }
}

function startAudioCapture() {
  const ac = resolveAudioCommand();
  log("Audio source:", ac.source, ac.cmd, ...ac.args);
  audioProc = spawn(ac.cmd, ac.args, {
    stdio: ["ignore", "pipe", "pipe"],
    env: baseChildEnv,
  });

  audioProc.stdout.on("data", (chunk) => {
    streamAudioChunk(chunk);
  });

  audioProc.stderr.on("data", (data) => {
    const msg = String(data).trim();
    if (msg) {
      logError("audio stderr:", msg);
    }
  });

  audioProc.on("exit", (code, signal) => {
    if (!shuttingDown) {
      logError(`audio process exited unexpectedly code=${code} signal=${signal}`);
    }
  });
}

async function shutdown(exitCode = 0) {
  if (shuttingDown) return;
  shuttingDown = true;
  if (reconnectTimer) clearInterval(reconnectTimer);
  if (flushTimer) clearInterval(flushTimer);
  if (stateTimer) clearInterval(stateTimer);
  if (recoverTimer) clearTimeout(recoverTimer);

  try {
    if (audioProc && !audioProc.killed) {
      audioProc.kill("SIGTERM");
    }
  } catch (err) {
    logError("audioProc.kill failed:", String(err));
  }

  await closeSessionGracefully();
  flushJournal();
  writeState({ running: false, stoppedAt: nowIso() });
  try {
    if (fs.existsSync(paths.pid)) {
      fs.unlinkSync(paths.pid);
    }
  } catch (err) {
    logError("unlink pid failed:", String(err));
  }
  process.exit(exitCode);
}

const startedAtIso = nowIso();

async function main() {
  ensureDir();
  atomicWrite(paths.pid, String(process.pid));
  writeState();
  log("Voice journal daemon starting", `pid=${process.pid}`);

  startAudioCapture();
  await createSession();
  flushJournal();

  reconnectTimer = setInterval(() => {
    rotateSession().catch((err) => {
      logError("reconnect timer error:", String(err));
    });
  }, RECONNECT_MS);

  flushTimer = setInterval(() => {
    try {
      flushJournal();
    } catch (err) {
      logError("flushJournal error:", String(err));
    }
  }, FLUSH_INTERVAL_MS);

  stateTimer = setInterval(() => {
    writeState();
  }, 5000);

  process.on("SIGTERM", () => {
    shutdown(0).catch(() => process.exit(1));
  });
  process.on("SIGINT", () => {
    shutdown(0).catch(() => process.exit(1));
  });
}

main().catch((err) => {
  try {
    ensureDir();
    logError("fatal:", err && err.stack ? err.stack : String(err));
    writeState({ running: false, fatalError: String(err) });
    if (fs.existsSync(paths.pid)) fs.unlinkSync(paths.pid);
  } catch (_) {
    // Ignore secondary failures while failing fast.
  }
  process.exit(1);
});
```

### skill.json

```json
{
  "name": "voice-log",
  "version": "0.1.5",
  "description": "OpenClaw live conversation journal powered by Soniox STT (requires SONIOX_API_KEY from https://soniox.com/speech-to-text)",
  "author": "local",
  "license": "MIT",
  "keywords": [
    "voice",
    "journal",
    "soniox",
    "openclaw",
    "speech-to-text"
  ],
  "openclaw": {
    "skill": true,
    "triggers": [
      "start voice journal",
      "start voice log",
      "end voice journal",
      "summarize last 10 minutes"
    ],
    "capabilities": [
      "background-stt",
      "rolling-minute-log",
      "conversation-recap"
    ],
    "requirements": {
      "bins": [
        "node",
        "arecord|rec|ffmpeg"
      ],
      "env": {
        "SONIOX_API_KEY": "required - Soniox API key"
      }
    }
  },
  "files": [
    "SKILL.md",
    "scripts/"
  ],
  "scripts": {
    "start-journal": "node scripts/voice_journal_ctl.js start",
    "end-journal": "node scripts/voice_journal_ctl.js end",
    "status-journal": "node scripts/voice_journal_ctl.js status",
    "last-journal": "node scripts/voice_journal_ctl.js last"
  },
  "dependencies": {
    "node": ">=18"
  }
}
```

