---
name: ohos-react-native-performance
description: OpenHarmony React Native performance static checks and optimization. Based on ohos_react_native performance doc. Use when writing or reviewing React Native for OpenHarmony code, bundle-harmony, lifecycle, or TurboModule. Applies to RNAbility, Hermes bytecode, React render optimization.
license: MIT
metadata:
  author: OpenHarmony-SIG / homecheck
  repository: https://gitcode.com/openharmony-sig/homecheck
  path_in_repo: skills/ohos-react-native-performance
  source_en: https://gitcode.com/openharmony-sig/ohos_react_native/blob/master/docs/en/performance-optimization.md
  source_zh: https://gitcode.com/openharmony-sig/ohos_react_native/blob/master/docs/zh-cn/性能调优.md
  version: '1.0.0'
---

# OpenHarmony React Native Performance Static Check Skills

Static-check rules and config for React Native for OpenHarmony, from the official [performance-optimization](https://gitcode.com/openharmony-sig/ohos_react_native/blob/master/docs/en/performance-optimization.md) doc. This skill is English-only to reduce token usage; Chinese content is available via links below.

## When to Apply

Use this skill when:

- Writing or reviewing **React Native for OpenHarmony** (RNOH) application code or OpenHarmony project configuration
- Optimizing React Native page rendering, setState, or list performance
- Configuring **bundle-harmony** build, Hermes bytecode, or Release build
- Integrating or reviewing **RNAbility** lifecycle (onForeground/onBackground)
- Designing or implementing **TurboModule** (main vs worker thread)
- Preparing for performance analysis with Trace, React Marker, FCP, etc.

## Rule Categories by Priority

| Priority | Category            | Impact   | Prefix                    |
| -------- | ------------------- | -------- | ------------------------- |
| 1        | Render optimization | CRITICAL | `rnoh-render-`              |
| 2        | Bundle & native     | HIGH     | `rnoh-bundle-`, `rnoh-native-` |
| 3        | Lifecycle & monitor | HIGH     | `rnoh-lifecycle-`           |
| 4        | TurboModule         | MEDIUM   | `rnoh-turbo-`               |
| 5        | List & key          | MEDIUM   | `rnoh-list-`                |

## Quick Reference

### 1. Render optimization (CRITICAL)

- `rnoh-render-avoid-same-state` — Avoid setState when state unchanged to prevent extra renders
- `rnoh-render-pure-memo` — Use PureComponent or React.memo to avoid unnecessary re-renders
- `rnoh-render-props-once` — Create callbacks/prop objects once (constructor or outside component)
- `rnoh-render-split-child` — Split independent UI into child components
- `rnoh-render-merge-setstate` — Merge setState to avoid multiple commits and renders
- `rnoh-render-state-not-mutate` — Use new objects in setState; do not mutate existing state
- `rnoh-render-batching` — Keep React 18 Automatic Batching enabled (RNOH default concurrentRoot: true)

### 2. Bundle & native config (HIGH)

- `rnoh-bundle-release` — Use `--dev=false --minify=true` for performance/production bundle
- `rnoh-bundle-hbc` — Prefer Hermes bytecode (hermesc) for production
- `rnoh-native-release` — Use Release build on native side; lower LOG_VERBOSITY_LEVEL when appropriate
- `rnoh-native-bisheng` — Optionally use BiSheng compiler (buildOption.nativeCompiler: "BiSheng")

### 3. Lifecycle & monitoring (HIGH)

- `rnoh-lifecycle-foreground-background` — Call onForeground/onBackground in onPageShow/onPageHide or onShown/onHidden
- `rnoh-lifecycle-fcp` — First-frame monitoring: use mount event or root onLayout to report FCP

### 4. TurboModule (MEDIUM)

- `rnoh-turbo-worker` — Run heavy TurboModules (JSON, crypto, image, network, I/O) on worker thread; avoid ImageLoader on worker

### 5. List & key (MEDIUM)

- `rnoh-list-key` — Provide stable keys for list items; avoid using index as key

## How to Use

- **Static checks:** Apply the rules above in code review or scripts (JS/TS and config).
- **Details and examples:** See the corresponding rule files under `rules/` (e.g. `rules/rnoh-render-pure-memo.md`).
- **Full doc:** [Performance optimization (en)](https://gitcode.com/openharmony-sig/ohos_react_native/blob/master/docs/en/performance-optimization.md).

## Relation to general React Native skills

- This skill focuses on **OpenHarmony**-specific React Native performance (RNAbility, bundle-harmony, HBC, TurboModule worker, Trace/React Marker).
- It complements **vercel-react-native-skills** and **react-native-best-practices**: list virtualization (FlashList), Pressable, expo-image, StyleSheet, etc. still apply; this skill adds OpenHarmony-side config and render-optimization details.

## [Additional Markdown]

### README.md

# ohos-react-native-performance

OpenHarmony React Native performance static-check agent skill for the **static analysis** tool. For use by any agent that supports skills.

## Source

- **Official repo (this skill):** <https://gitcode.com/openharmony-sig/homecheck> — path `skills/ohos-react-native-performance/`.
- **Content source (performance docs):** [performance-optimization (en)](https://gitcode.com/openharmony-sig/ohos_react_native/blob/master/docs/en/performance-optimization.md) · [性能调优 (zh)](https://gitcode.com/openharmony-sig/ohos_react_native/blob/master/docs/zh-cn/性能调优.md)


## Usage

### npx skills add

If your agent supports [skills.sh](https://skills.sh/), install from the homecheck repo:

```bash
# From homecheck repo (GitCode)
npx skills add https://gitcode.com/openharmony-sig/homecheck --skill ohos-react-native-performance

# Or if shorthand is supported for your git host
# npx skills add openharmony-sig/homecheck --skill ohos-react-native-performance
```

### Common agent installation

| Agent | Command / Path |
|-------|----------------|
| **skills.sh** | `npx skills add <source> --skill ohos-react-native-performance` |
| **Claude Code** | Copy to agent skills dir, or use `npx skills add` |
| **VS Code / Copilot** | Copy to configured skills path, or use `npx ai-agent-skills install` |
| **Manual** | Copy this folder into your agent's skills directory |

## Structure

```
ohos-react-native-performance/
├── README.md
├── SKILL.md
└── rules/
    ├── rnoh-render-avoid-same-state.md
    ├── rnoh-render-pure-memo.md
    ├── rnoh-render-props-once.md
    ├── rnoh-render-merge-setstate.md
    ├── rnoh-list-key.md
    ├── rnoh-bundle-release.md
    ├── rnoh-lifecycle-foreground-background.md
    └── rnoh-turbo-worker.md
```

### rules/rnoh-bundle-release.md

---
title: Use release bundle and HBC for performance
impact: HIGH
source: ohos_react_native performance optimization - JS release config, HBC
---

# rnoh-bundle-release

For performance tuning or production, use production bundle options and prefer Hermes bytecode (HBC) to reduce startup time and memory.

## Development / debug (not for perf tuning)

```cmd
npm run codegen && react-native bundle-harmony --dev --minify=false
```

## Performance / production (recommended)

```cmd
npm run codegen && react-native bundle-harmony --dev=false --minify=true
```

- `--dev=false`: production mode, optimizations on.
- `--minify=true`: minify output, smaller bundle.

## Hermes bytecode (HBC)

Compiling the JS bundle to Hermes bytecode further improves startup, memory, and avoids runtime compile:

```cmd
npm run codegen && react-native bundle-harmony --dev=false --minify=true --bundle-output /tmp/bundle.harmony.js && hermesc --emit-binary /tmp/bundle.harmony.js -out ./harmony/entry/src/main/resources/rawfile/hermes_bundle.hbc
```

## Static check

- In CI or scripts, ensure perf/release pipeline uses `--dev=false --minify=true`.
- If using HBC, confirm the app loads the `.hbc` file, not the `.js` bundle.

### rules/rnoh-lifecycle-foreground-background.md

---
title: Call onForeground / onBackground in page lifecycle
impact: HIGH
source: ohos_react_native performance optimization - Page lifecycle
---

# rnoh-lifecycle-foreground-background

RNAbility provides `onForeground()` and `onBackground()` so the React Native layer knows when the page is in foreground or background. Both **router** and **Navigation** must call these in the right lifecycle; otherwise React Native may not handle visibility correctly (timers, animations, resource cleanup).

## Router

In the `@Entry` page, wire RNAbility and call in lifecycle:

```typescript
import { RNAbility } from '@rnoh/react-native-openharmony';

@Entry
@Component
export struct ComponentName {
  @StorageLink('RNAbility') rnAbility: RNAbility | undefined = undefined;

  onPageShow() {
    this.rnAbility?.onForeground();
  }
  onPageHide() {
    this.rnAbility?.onBackground();
  }
}
```

## Navigation

Call in the NavDestination `onShown` / `onHidden`:

```typescript
NavDestination() { ... }
  .onShown(() => { this.rnAbility?.onForeground(); })
  .onHidden(() => { this.rnAbility?.onBackground(); })
```

## Static check

- Review every ArkTS page that hosts React Native: with router, ensure onPageShow/onPageHide call the above; with Navigation, ensure onShown/onHidden do.
- When adding a new React Native container page, add "wire onForeground/onBackground" to the checklist.

### rules/rnoh-list-key.md

---
title: Provide stable keys for list items
impact: MEDIUM
source: ohos_react_native performance optimization - Add key to list items
---

# rnoh-list-key

When rendering a list with map, provide a **stable, unique** key for each item. Avoid using the array index as key, especially when the list order can change.

## Incorrect

```javascript
{items.map((item, index) => (
  <Child key={index} age={item.age} />
))}
// If items are inserted/removed at the head, indices shift and cause unnecessary re-renders and state bugs
```

## Correct

```javascript
{items.map((item) => (
  <Child key={item.id} age={item.age} />
))}
```

## Note

- Keys are used by React for diffing and reuse; unstable keys can cause list flicker, wrong state, and worse performance.
- Same applies with FlatList/ScrollView and other list components in React Native for OpenHarmony.

### rules/rnoh-render-avoid-same-state.md

---
title: Avoid setState when state unchanged to prevent extra renders
impact: CRITICAL
source: ohos_react_native performance optimization - Application scenarios
---

# rnoh-render-avoid-same-state

Do not call setState when the new state equals the current state; otherwise React will still schedule a render (e.g. in the doc example, clicking when count is already 5 still triggers render).

## Incorrect

```javascript
increment = () => {
  const { count } = this.state;
  this.setState({ count: count + 1 }); // setState even when count is 5 → extra render
};
```

## Correct

```javascript
increment = () => {
  const { count } = this.state;
  const newCount = count < 5 ? count + 1 : count;
  if (newCount !== count) this.setState({ count: newCount });
};
// Or with functional update
increment = () => {
  this.setState(prev => {
    const next = prev.count < 5 ? prev.count + 1 : prev.count;
    return next === prev.count ? prev : { ...prev, count: next };
  });
};
```

## Note

- Static checks can flag event handlers that always call setState without "skip when value unchanged" logic for OpenHarmony React Native.

### rules/rnoh-render-merge-setstate.md

---
title: Merge setState to reduce render count
impact: HIGH
source: ohos_react_native performance optimization - Merge setState
---

# rnoh-render-merge-setstate

Multiple setState calls can cause multiple renders. When updating before/after a request or from multiple async results, merge into a single setState where possible.

## Incorrect

```javascript
this.setState({ totalLength: 0 }, () => {
  this.setState({ loading: true });
  getData().then(res => {
    this.setState({ list: res });
  });
});

// Each async calls setState separately
getMeeting().then(info => this.setState({ info }));
getUserList().then(userList => this.setState({ userList }));
```

## Correct

```javascript
this.setState(
  { totalLength: 0, loading: true },
  () => {
    getData().then(res => this.setState({ list: res }));
  }
);

Promise.all([getMeeting(), getUserList()]).then(([info, userList]) => {
  this.setState({ info, userList });
});
```

## Note

- With React 18, RNOH enables Automatic Batching; setState in the same event loop may be batched, but setState inside async callbacks can still cause multiple renders—prefer explicit merging.
- This rule is for static checks and code review of OpenHarmony React Native apps.

### rules/rnoh-render-props-once.md

---
title: Create props/callbacks once (constructor or outside component)
impact: HIGH
source: ohos_react_native performance optimization - Create prop objects once
---

# rnoh-render-props-once

If the parent creates a new callback or style object on every render and passes it to a child, the child will re-render (even with PureComponent/memo) because props reference changed. Bind in the constructor or use a stable reference; move style objects to StyleSheet or module-level constants.

## Incorrect

```javascript
// New function every render → Child re-renders every time
<Child onPress={() => console.log('click')} />

// New object every render
<Child style={{ marginTop: 10 }} />
```

## Correct

```javascript
constructor(props) {
  super(props);
  this.onBindClick = this.clickAction.bind(this);
}
clickAction = () => { console.log('click'); };
// ...
<Child onPress={this.onBindClick} />
// Or useCallback for function components
const handlePress = useCallback(() => { console.log('click'); }, []);
```

Use StyleSheet.create or constants for style.

## Note

- Aligns with vercel-react-native-skills `list-performance-inline-objects` and `list-performance-callbacks`; applies to OpenHarmony React Native and affects Fabric and JS thread.

### rules/rnoh-render-pure-memo.md

---
title: Use PureComponent / React.memo to avoid unnecessary re-renders
impact: HIGH
source: ohos_react_native performance optimization - Render optimization
---

# rnoh-render-pure-memo

When props or state have not changed, avoid running render again to reduce JS and Fabric cost in RNOH.

## Incorrect

```javascript
// Child re-renders on every parent setState even when props are unchanged
class Child extends React.Component {
  render() {
    console.log('child render');
    return <Text>{this.props.text}</Text>;
  }
}
export default class App extends React.Component {
  state = { count: 0 };
  increment = () => {
    const newCount = count < 5 ? count + 1 : count;
    this.setState({ count: newCount });
  };
  render() {
    return (
      <>
        <Text>{this.state.count}</Text>
        <Child text="static" />
        <Button title="+" onPress={this.increment} />
      </>
    );
  }
}
```

## Correct

**Class: PureComponent**

```javascript
class Child extends React.PureComponent {
  render() {
    return <Text>{this.props.text}</Text>;
  }
}
```

**Function: React.memo**

```javascript
const Child = React.memo((props) => {
  return <Text>{props.text}</Text>;
});
// Optional custom compare
const Child2 = React.memo((props) => <Text>{props.text}</Text>, (prev, next) => prev.text === next.text);
```

## Notes

- PureComponent only does **shallow comparison**; deep property or same-reference mutations may not trigger updates.
- Prefer **new objects** in setState; do not mutate existing state by reference.

### rules/rnoh-turbo-worker.md

---
title: Run heavy TurboModule work on a worker thread
impact: MEDIUM
source: ohos_react_native performance optimization - TurboModule on worker
---

# rnoh-turbo-worker

By default, React Native on OpenHarmony runs TurboModules on the main thread, competing with UI. **Heavy work** should run on a worker thread to avoid blocking the main thread; modules that **often interact with the UI thread** should not be moved to a worker.

## Good candidates for worker thread

- Heavy data: JSON parsing, crypto, image processing
- Math / algorithms
- Audio / video processing
- Network request/response handling
- File I/O

## Poor candidates for worker thread

- Modules that frequently switch threads or send lots of data to the UI thread (e.g. **ImageLoaderTurboModule** is driven from the UI thread; running it on a worker causes many thread hops and can hurt performance)

## Implementation

- Use ArkTS **worker** to run the TurboModule thread (long-running).
- Start the worker **at app startup** (JS loading the bundle will call system TurboModules like Networking, UIManager).
- In `ArkTSTurboModule` `callSync` / `callAsync`, switch to the worker or main thread per config.
- If extending RNAbility, override `getRNOHWorkerScriptUrl()` and return the worker path (e.g. `"entry/ets/workers/RNOHWorker.ets"`).

See the official doc "TurboModule - Run custom TurboModule on worker thread" for steps.

## Static check

- For custom TurboModules that do heavy work above, confirm they are configured to run on the worker.
- Ensure ImageLoader and other UI-bound TurboModules are not mistakenly moved to the worker.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "code-sunbo",
  "slug": "ohos-react-native-performance",
  "displayName": "OpenHarmony React Native Performance",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770703681469,
    "commit": "https://github.com/openclaw/skills/commit/9eeb3a40443bedad63669684eaadfffefe868243"
  },
  "history": []
}
```

