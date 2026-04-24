---
name: react-native-update
description: Unified integration skill for React Native Update / Pushy（统一入口）across OpenClaw and Claude Code workflows. Use for 安装配置, appKey/update.json 接线, iOS/Android 原生改动, 更新策略（checkStrategy/updateStrategy）, expo-updates 冲突排查, and 热更新接入 troubleshooting in mixed agent CLI environments.
---

# React Native Update Integration

## Overview
Use this skill to get a project from “not integrated” to “hot update works in release builds”.
Prioritize copy-paste-safe steps, smallest viable changes, and explicit verification checkpoints.

## Workflow
1. Detect app type (React Native CLI vs Expo) and target platforms.
2. Apply dependency/install steps from `references/integration-playbook.md`.
3. Apply required native config (Bundle URL / MainApplication integration points).
4. Add `Pushy` client + `UpdateProvider` minimal bootstrapping.
5. Run `scripts/integration_doctor.sh <app-root>` to detect common misses.
6. Return a short action list: done / missing / next verification.


## Platform routing
- If user context is OpenClaw: provide OpenClaw-first instructions and file/workspace conventions.
- If user context is Claude Code: provide Claude Code-first command style and workflow wording.
- If context is unknown: provide neutral steps first, then append OpenClaw/Claude Code notes.
- Keep technical steps identical; only adapt command conventions and delivery style.

## Guardrails
- Keep user code changes minimal and localized.
- Do not promise hot update works in debug mode; emphasize release verification.
- Warn about `expo-updates` conflict in Expo projects.
- Preserve existing app architecture; adapt snippets to current project style.
- If native files differ heavily (monorepo/mixed native), provide targeted patch guidance instead of broad rewrites.

## Outputs to provide
- Minimal integration diff (exact files and snippets).
- Verification checklist (build, check update, download, switch version).
- Troubleshooting hints for common failures.
- Scenario examples when requested (including class component integration and custom whitelist rollout).

## Resources
- Read `references/integration-playbook.md` before giving steps.
- Use `scripts/integration_doctor.sh` for quick project diagnosis.

## [Additional Markdown]

### references/integration-playbook.md

# react-native-update integration playbook

## 1) Fast path
1. Install CLI and SDK in app root:
   - `npm i -g react-native-update-cli`
   - `npm i react-native-update`
2. iOS pod install:
   - `cd ios && pod install`
3. Generate/select app config (`update.json`) with pushy CLI.
4. Wire appKey from `update.json` by platform.
5. Initialize `Pushy` and wrap app with `UpdateProvider`.
6. Build release package and validate update flow.

## 2) App type specifics

### React Native CLI
- Standard install + iOS pods.
- For very old RN or non-standard project structure, manual link may still be needed.

### Expo
- Require modern Expo workflow; run prebuild when needed:
  - `npx expo prebuild`
- Do not co-install `expo-updates` (conflict risk for update behavior).

## 3) Minimum JS wiring
- Read appKey from `update.json` with `Platform.OS`.
- Create `new Pushy({ appKey, ...options })`.
- Wrap app root with `<UpdateProvider client={pushyClient}>`.

## 4) Strategy defaults to discuss
- `checkStrategy`: `both` / `onAppStart` / `onAppResume` / `null`
- `updateStrategy`: `alwaysAlert` / `alertUpdateAndIgnoreError` / `silentAndNow` / `silentAndLater` / `null`
- For custom UI: set `updateStrategy: null`, then use `useUpdate()`.

## 5) Native touchpoints (high level)

### iOS
- Ensure release bundle URL resolves via Pushy bundle method in app delegate flow.
- Keep DEBUG bundle behavior unchanged.

### Android
- Ensure integration point in `MainApplication` (or custom React instance manager path).

## 6) Verification checklist
- [ ] Release build succeeds on target platform.
- [ ] App can call check update and returns structured update state.
- [ ] Update package download succeeds.
- [ ] App can switch to new version (now/later behavior as expected).
- [ ] Rollback behavior understood/tested for crash scenarios.

## 7) Common pitfalls
- Missing/incorrect `update.json` appKey by platform.
- Expecting real apply-update behavior in DEBUG builds.
- Expo project still carrying `expo-updates`.
- iOS pods not installed after dependency update.
- Native file edits not followed by full rebuild.

## 8) Example: class component integration
Use this when the app root is still class-based.

```tsx
import React from 'react';
import { Platform } from 'react-native';
import { Pushy, UpdateProvider } from 'react-native-update';
import App from './App';
import _updateConfig from './update.json';

const { appKey } = _updateConfig[Platform.OS];

const pushyClient = new Pushy({
  appKey,
  checkStrategy: 'onAppStart',
  updateStrategy: 'alertUpdateAndIgnoreError',
});

export default class Root extends React.Component {
  render() {
    return (
      <UpdateProvider client={pushyClient}>
        <App />
      </UpdateProvider>
    );
  }
}
```

## 9) Example: custom whitelist (gray release)
Use `metaInfo` and your own user/device attributes to decide whether to apply update.

```tsx
import { useEffect } from 'react';
import { useUpdate } from 'react-native-update';

// example only: implement with your real uid / device tags
function useWhitelistGate(currentUserId: string) {
  const { checkUpdate, updateInfo, downloadUpdate, switchVersionLater } = useUpdate();

  useEffect(() => {
    (async () => {
      await checkUpdate();
      if (!updateInfo?.update) return;

      const allowList: string[] = updateInfo.metaInfo?.allowUsers ?? [];
      if (!allowList.includes(currentUserId)) return; // not in whitelist

      const ok = await downloadUpdate();
      if (ok) switchVersionLater();
    })();
  }, [currentUserId, checkUpdate, updateInfo, downloadUpdate, switchVersionLater]);
}
```

Notes:
- Keep server-side rollout rules as source of truth; client whitelist is an extra guard.
- Store small, explicit whitelist keys in `metaInfo` (e.g. `allowUsers`, `allowChannels`).
- Prefer phased rollout: internal users -> small percent -> full rollout.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sunnylqm",
  "slug": "react-native-update",
  "displayName": "React Native Update (Pushy) Integration",
  "latest": {
    "version": "0.3.0",
    "publishedAt": 1771224044512,
    "commit": "https://github.com/openclaw/skills/commit/d0e2b73eaa93c98eac194ba754e929a984cfb1d0"
  },
  "history": []
}
```

### scripts/integration_doctor.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

APP_ROOT="${1:-$(pwd)}"
cd "$APP_ROOT"

echo "[doctor] app root: $APP_ROOT"

ok(){ echo "[ok] $*"; }
warn(){ echo "[warn] $*"; }
miss(){ echo "[missing] $*"; }

if [ -f package.json ]; then
  ok "package.json found"
else
  miss "package.json not found"
  exit 2
fi

if node -e "const p=require('./package.json'); process.exit((p.dependencies&&p.dependencies['react-native-update'])||(p.devDependencies&&p.devDependencies['react-native-update'])?0:1)"; then
  ok "react-native-update dependency present"
else
  miss "react-native-update dependency missing"
fi

if [ -f update.json ]; then
  ok "update.json found"
  if node -e "const u=require('./update.json'); const good=(u.ios&&u.ios.appKey)||(u.android&&u.android.appKey); process.exit(good?0:1)"; then
    ok "update.json includes platform appKey"
  else
    warn "update.json exists but appKey looks incomplete"
  fi
else
  miss "update.json missing (run pushy createApp/selectApp)"
fi

if [ -d ios ]; then
  if [ -f ios/Podfile ]; then
    ok "ios/Podfile found"
  else
    warn "ios exists but Podfile missing"
  fi
fi

if [ -d android ]; then
  ok "android project found"
fi

if grep -R --line-number --include='package.json' 'expo-updates' . >/dev/null 2>&1; then
  warn "expo-updates detected; may conflict depending on integration mode"
fi

echo "[doctor] done"
```

