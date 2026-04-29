---
name: remotion-excalidraw-tts
description: Generate a narrated Remotion video from an Excalidraw (.excalidraw) diagram using text-to-speech (macOS say) and render to MP4. Use when creating explainer videos with pan/zoom + focus highlights over Excalidraw diagrams, with automated voiceover generation and Remotion CLI rendering.
---

# Remotion + Excalidraw + TTS (Local)

Use this skill to turn an **Excalidraw diagram** + a **voiceover script** into a rendered **MP4** using:

- Remotion (render)
- Excalidraw (render the .excalidraw JSON directly)
- TTS via **macOS `say`** (offline)

## Quick start (one command)

Run:

```bash
python3 skills/remotion-excalidraw-tts/scripts/make_video.py \
  --diagram /absolute/path/to/diagram.excalidraw \
  --voiceover-text /absolute/path/to/voiceover.txt \
  --out /absolute/path/to/out.mp4
```

Optional: drive camera/focus/subtitles via storyboard JSON:

```bash
python3 skills/remotion-excalidraw-tts/scripts/make_video.py \
  --diagram /absolute/path/to/diagram.excalidraw \
  --voiceover-text /absolute/path/to/voiceover.txt \
  --storyboard-json /absolute/path/to/storyboard.json \
  --out /absolute/path/to/out.mp4
```

What it does:
1) copies the Remotion template project from `assets/template/remotion-project/` into a temp workdir
2) writes `public/diagram.excalidraw`
3) generates `public/voiceover.mp3` via `say` + `ffmpeg`
4) sets composition duration to match the voiceover length
5) renders MP4 with `npx remotion render`

## Inputs

- `--diagram`: `.excalidraw` JSON file (from Excalidraw export)
- `--voiceover-text`: plain text file (Chinese supported)

Optional:
- `--voiceover-mp3`: if you already have audio, skip TTS
- `--tts-backend`: `say` (default) | `openai` | `elevenlabs`
- `--fps`: default `30`

TTS backends:
- **macOS say**: `--tts-backend say --voice Tingting --rate 220`
- **OpenAI**: `--tts-backend openai --openai-model gpt-4o-mini-tts --openai-voice alloy` (requires `OPENAI_API_KEY`)
- **ElevenLabs**: `--tts-backend elevenlabs --elevenlabs-voice-id <voiceId> --elevenlabs-model eleven_multilingual_v2` (requires `ELEVENLABS_API_KEY`)

## Customizing scenes (pan/zoom/highlights)

### Option A: edit TypeScript storyboard

Template code lives in:
- `assets/template/remotion-project/src/video/storyboard/storyboard.ts`

Edit scenes:
- `cameraFrom/cameraTo` (x/y/scale)
- `focus` rectangle (x/y/width/height + label)
- `subtitle`

### Option B (recommended): provide `storyboard.json`

Pass `--storyboard-json /abs/path/storyboard.json`.

Schema reference:
- `references/storyboard.schema.json`

Minimal example:

```json
{
  "scenes": [
    {
      "name": "intro",
      "durationSec": 10,
      "subtitle": "很多智能体隔天就失忆。",
      "cameraFrom": {"x": 0, "y": 0, "scale": 1},
      "cameraTo": {"x": 0, "y": 0, "scale": 1},
      "focus": {"x": 140, "y": 120, "width": 1640, "height": 340, "label": "问题"}
    }
  ]
}
```

## Requirements

- macOS (for `say`)
- `ffmpeg` + `ffprobe`
- Node.js + npm (the script will run `npm i` in the temp project)

## [Additional Markdown]

### assets/template/remotion-project/README.md

# Remotion video

<p align="center">
  <a href="https://github.com/remotion-dev/logo">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://github.com/remotion-dev/logo/raw/main/animated-logo-banner-dark.apng">
      <img alt="Animated Remotion Logo" src="https://github.com/remotion-dev/logo/raw/main/animated-logo-banner-light.gif">
    </picture>
  </a>
</p>

Welcome to your Remotion project!

## Commands

**Install Dependencies**

```console
npm i
```

**Start Preview**

```console
npm run dev
```

**Render video**

```console
npx remotion render
```

**Upgrade Remotion**

```console
npx remotion upgrade
```

## Docs

Get started with Remotion by reading the [fundamentals page](https://www.remotion.dev/docs/the-fundamentals).

## Help

We provide help on our [Discord server](https://discord.gg/6VzzNDwUwV).

## Issues

Found an issue with Remotion? [File an issue here](https://github.com/remotion-dev/remotion/issues/new).

## License

Note that for some entities a company license is needed. [Read the terms here](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jack4world",
  "slug": "remotion-excalidraw-tts",
  "displayName": "Remotion + Excalidraw + TTS",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1770626983138,
    "commit": "https://github.com/openclaw/skills/commit/3f51881f00ae45a1c9dbbbdcf5f56cef656f6bd6"
  },
  "history": []
}
```

### assets/template/remotion-project/eslint.config.mjs

```
import { config } from "@remotion/eslint-config-flat";

export default config;
```

### assets/template/remotion-project/package.json

```json
{
  "name": "openclaw-memory-video",
  "version": "1.0.0",
  "description": "My Remotion video",
  "repository": {},
  "license": "UNLICENSED",
  "private": true,
  "dependencies": {
    "@excalidraw/excalidraw": "^0.18.0",
    "@remotion/cli": "4.0.419",
    "@remotion/tailwind-v4": "4.0.419",
    "react": "19.2.3",
    "react-dom": "19.2.3",
    "remotion": "4.0.419",
    "tailwindcss": "4.0.0"
  },
  "devDependencies": {
    "@remotion/eslint-config-flat": "4.0.419",
    "@types/react": "19.2.7",
    "@types/web": "0.0.166",
    "eslint": "9.19.0",
    "prettier": "3.6.0",
    "typescript": "5.9.3"
  },
  "scripts": {
    "dev": "remotion studio",
    "build": "remotion bundle",
    "upgrade": "remotion upgrade",
    "lint": "eslint src && tsc"
  },
  "sideEffects": [
    "*.css"
  ]
}
```

### assets/template/remotion-project/postcss.config.mjs

```
export default {
  plugins: {
    "@tailwindcss/postcss": {},
  },
};
```

### assets/template/remotion-project/public/tts/list.txt

```text
file '01.mp3'
file '02.mp3'
file '03.mp3'
file '04.mp3'
file '05.mp3'
file '06.mp3'
file '07.mp3'
file '08.mp3'
file '09.mp3'
file '10.mp3'
file '11.mp3'
file '12.mp3'
```

### assets/template/remotion-project/public/voiceover.txt

```text
很多智能体看起来很聪明，但隔天就失忆。

问题往往不在于模型不够强，而在于它缺少一种“长期记忆”：可检索、可复用、还能随着使用不断更新。

OpenClaw 想做的，也不是一个只会聊天的机器人。
它更像一个能动手的数字助手：可以操作你的设备，能长期记住你的偏好，还能在合适的时候主动发起任务。

要做到这一点，关键是“上下文供给”。
你可以把上下文理解成：模型在这一刻能看到、能依赖的外部信息。
上下文越好，行动就越稳。

我们可以把上下文分成四类。
第一，长期知识：例如你的技术栈偏好、常用工具、写作风格、以及一些稳定的事实。
第二，任务记忆：一个长周期任务里，产生的中间决策、观察、以及阶段性产物。
第三，会话历史：你们聊过的完整过程。
第四，外部资源：代码库、技术文档、网页、以及 API 规范等随用随查的信息。

接下来，我们看 OpenClaw 的第一条路线：文件型记忆。
它把记忆写成 Markdown 文件，文件就是真实之源。
优点是透明、可控、好迁移：你打开文件就能看见它记住了什么。

但是，文件多了就需要检索。
于是系统会做索引：扫描文件、把内容分块、做向量嵌入，再结合关键词搜索，把最相关的片段召回。
这样既能搜到关键词，也能按语义相似度找到“意思相近”的内容。

它的问题也很现实：很多时候你得先想起来要去搜。
你不搜，它就不来。
体验上像是：资料库很强，但不够主动。

于是，memory lancedb 插件登场。
它把长期记忆做成一条闭环，让记忆系统更像智能体的一部分。

对话开始前，会自动 recall。
它会到记忆库里检索与你当前问题最相关的内容，然后把结果注入到提示词上下文。
你提问的那一刻，模型先被喂到“该想起的事”。

对话结束后，会自动 capture。
系统会从刚才的对话里提炼出值得记住的句子，做 embedding，把文本变成向量。
然后连同分类和元数据，一起写入 LanceDB。
这样，今天聊到的关键事实，明天还能被找回来。

你也可以手动调用三个工具。
memory recall 用来搜索。
memory store 用来保存。
memory forget 用来删除。

这让记忆不再只是档案，而是可用的、可维护的知识。

把链路串起来，就是：recall 召回相关记忆，帮助模型更快进入状态；执行任务；结束后 capture 提炼关键事实；embedding 把文本变成向量；写入 LanceDB；下一次对话再次召回。

这就是为什么很多个人智能体会偏爱 LanceDB 这类本地优先的向量存储：轻量、无服务、适合把非结构化知识变成可检索的长期记忆。

下一步，我们就进到代码里，逐个验证：插件入口在哪里，配置项怎么写，表结构长什么样，以及 auto recall 和 auto capture 到底在会话的哪个时刻触发。
```

### assets/template/remotion-project/remotion.config.ts

```typescript
/**
 * Note: When using the Node.JS APIs, the config file
 * doesn't apply. Instead, pass options directly to the APIs.
 *
 * All configuration options: https://remotion.dev/docs/config
 */

import {Config} from '@remotion/cli/config';
import {enableTailwind} from '@remotion/tailwind-v4';
import type {WebpackOverrideFn} from 'remotion';

Config.setVideoImageFormat('jpeg');
Config.setOverwriteOutput(true);

const override: WebpackOverrideFn = (current) => {
  // Tailwind
  const withTailwind = enableTailwind(current);

  // Fix ESM fully-specified import used by Excalidraw (roughjs/bin/rough)
  // by disabling `fullySpecified` for JS/ESM resolution.
  withTailwind.module = withTailwind.module ?? {rules: []};
  withTailwind.module.rules = withTailwind.module.rules ?? [];
  withTailwind.module.rules.push({
    test: /\.m?js$/,
    resolve: {
      fullySpecified: false,
    },
  });

  return withTailwind;
};

Config.overrideWebpackConfig(override);
```

### assets/template/remotion-project/src/Composition.tsx

```typescript
// Kept for compatibility with the template; not used.
export const MyComposition = () => null;
```

### assets/template/remotion-project/src/Root.tsx

```typescript
import "./index.css";
import { Composition } from "remotion";
import { OpenClawMemoryVideo } from "./video/OpenClawMemoryVideo";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition
        id="OpenClawMemory"
        component={OpenClawMemoryVideo}
        // Match voiceover duration (~191.26s) @ 30fps
        durationInFrames={5738}
        fps={30}
        width={1920}
        height={1080}
      />
    </>
  );
};
```

### assets/template/remotion-project/src/index.css

```css
@import "tailwindcss";
```

### assets/template/remotion-project/src/index.ts

```typescript
import { registerRoot } from "remotion";
import { RemotionRoot } from "./Root";

registerRoot(RemotionRoot);
```

### assets/template/remotion-project/src/video/OpenClawMemoryVideo.tsx

```typescript
import React, {useEffect, useMemo, useState} from 'react';
import {
  AbsoluteFill,
  Audio,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';
import {DiagramStage} from './components/DiagramStage';
import {FocusOverlay} from './components/FocusOverlay';
import {Subtitle} from './components/Subtitle';
import {makeStoryboard, storyboardFromJson, type Scene} from './storyboard/storyboard';

export const OpenClawMemoryVideo: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps, width, height} = useVideoConfig();

  const fallbackStoryboard = useMemo(() => makeStoryboard({fps, width, height}), [fps, width, height]);
  const [storyboard, setStoryboard] = useState<Scene[] | null>(null);

  useEffect(() => {
    let cancelled = false;
    (async () => {
      try {
        const res = await fetch(staticFile('storyboard.json'));
        if (!res.ok) {
          setStoryboard(null);
          return;
        }
        // eslint-disable-next-line @typescript-eslint/no-explicit-any
        const json = (await res.json()) as any;
        const sb = storyboardFromJson(json, fps);
        if (!cancelled) setStoryboard(sb);
      } catch {
        setStoryboard(null);
      }
    })();
    return () => {
      cancelled = true;
    };
  }, [fps]);

  const effective = storyboard ?? fallbackStoryboard;
  const active = effective.find((s) => frame >= s.from && frame < s.to) ?? effective[effective.length - 1];

  const t = Math.min(1, Math.max(0, (frame - active.from) / Math.max(1, active.to - active.from)));
  const ease = spring({fps, frame: frame - active.from, config: {damping: 18, stiffness: 110}});

  const scale = interpolate(ease, [0, 1], [active.cameraFrom.scale, active.cameraTo.scale]);
  const x = interpolate(ease, [0, 1], [active.cameraFrom.x, active.cameraTo.x]);
  const y = interpolate(ease, [0, 1], [active.cameraFrom.y, active.cameraTo.y]);

  return (
    <AbsoluteFill style={{backgroundColor: '#0B1020'}}>
      <Audio src={staticFile('voiceover.mp3')} />

      <DiagramStage
        srcUrl={staticFile('diagram.excalidraw')}
        camera={{x, y, scale}}
        // Slight vignette for a “story” feel
        vignette
      />

      {active.focus ? <FocusOverlay {...active.focus} progress={t} /> : null}

      {active.subtitle ? (
        <Subtitle
          text={active.subtitle}
          from={active.from}
          to={active.to}
        />
      ) : null}
    </AbsoluteFill>
  );
};
```

### assets/template/remotion-project/src/video/components/DiagramStage.tsx

```typescript
/* eslint-disable @typescript-eslint/no-explicit-any */
import React, {useEffect, useMemo, useState} from 'react';
import {AbsoluteFill} from 'remotion';
import {Excalidraw} from '@excalidraw/excalidraw';

type Camera = {x: number; y: number; scale: number};

type ExcalidrawFile = {
  type?: string;
  version?: number;
  source?: string;
  // We only need to pass-through the JSON; keep it unknown to satisfy lint.
  elements: unknown[];
  appState?: Record<string, unknown>;
  files?: Record<string, unknown>;
};

export const DiagramStage: React.FC<{
  srcUrl: string;
  camera: Camera;
  vignette?: boolean;
}> = ({srcUrl, camera, vignette}) => {
  const [data, setData] = useState<ExcalidrawFile | null>(null);

  useEffect(() => {
    let cancelled = false;
    (async () => {
      const res = await fetch(srcUrl);
      const json = (await res.json()) as ExcalidrawFile;
      if (!cancelled) setData(json);
    })();
    return () => {
      cancelled = true;
    };
  }, [srcUrl]);

  // Excalidraw doesn't like changing references too often
  const initialData = useMemo(() => {
    if (!data) return null;
    return {
      elements: data.elements as any,
      appState: {
        ...((data.appState ?? {}) as any),
        viewBackgroundColor: '#0B1020',
        zenModeEnabled: true,
        gridSize: null,
      },
      files: (data.files ?? {}) as any,
    };
  }, [data]);

  return (
    <AbsoluteFill>
      <AbsoluteFill
        style={{
          transform: `translate(${camera.x}px, ${camera.y}px) scale(${camera.scale})`,
          transformOrigin: '0 0',
        }}
      >
        {/* Excalidraw fills its container */}
        <div style={{width: 1920, height: 1080}}>
          {initialData ? (
            <Excalidraw
              initialData={initialData as any}
              viewModeEnabled
              zenModeEnabled
              theme="dark"
            />
          ) : null}
        </div>
      </AbsoluteFill>

      {vignette ? (
        <AbsoluteFill
          style={{
            background:
              'radial-gradient(ellipse at center, rgba(0,0,0,0) 45%, rgba(0,0,0,0.45) 100%)',
            pointerEvents: 'none',
          }}
        />
      ) : null}
    </AbsoluteFill>
  );
};
```

### assets/template/remotion-project/src/video/components/FocusOverlay.tsx

```typescript
import React from 'react';
import {AbsoluteFill, interpolate} from 'remotion';

export type Focus = {
  x: number;
  y: number;
  width: number;
  height: number;
  radius?: number;
  dim?: number; // 0..1
  label?: string;
};

export const FocusOverlay: React.FC<Focus & {progress: number}> = ({
  x,
  y,
  width,
  height,
  radius = 28,
  dim = 0.55,
  label,
  progress,
}) => {
  const a = interpolate(progress, [0, 1], [0, 1]);

  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <svg width="100%" height="100%" viewBox="0 0 1920 1080" style={{opacity: a}}>
        <defs>
          <mask id="hole">
            <rect x="0" y="0" width="1920" height="1080" fill="white" />
            <rect
              x={x}
              y={y}
              width={width}
              height={height}
              rx={radius}
              ry={radius}
              fill="black"
            />
          </mask>
        </defs>
        <rect
          x="0"
          y="0"
          width="1920"
          height="1080"
          fill={`rgba(0,0,0,${dim})`}
          mask="url(#hole)"
        />
        <rect
          x={x}
          y={y}
          width={width}
          height={height}
          rx={radius}
          ry={radius}
          fill="transparent"
          stroke="rgba(255,255,255,0.75)"
          strokeWidth={3}
        />
      </svg>

      {label ? (
        <div
          style={{
            position: 'absolute',
            left: x,
            top: Math.max(24, y - 54),
            padding: '10px 14px',
            borderRadius: 999,
            background: 'rgba(15, 23, 42, 0.85)',
            border: '1px solid rgba(255,255,255,0.18)',
            color: 'white',
            fontSize: 28,
            fontWeight: 600,
            letterSpacing: 0.2,
          }}
        >
          {label}
        </div>
      ) : null}
    </AbsoluteFill>
  );
};
```

### assets/template/remotion-project/src/video/components/Subtitle.tsx

```typescript
import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame} from 'remotion';

export const Subtitle: React.FC<{text: string; from: number; to: number}> = ({
  text,
  from,
  to,
}) => {
  const frame = useCurrentFrame();
  const inT = interpolate(frame, [from, from + 10], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const outT = interpolate(frame, [to - 10, to], [1, 0], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const opacity = Math.min(inT, outT);

  return (
    <AbsoluteFill style={{justifyContent: 'flex-end', alignItems: 'center'}}>
      <div
        style={{
          marginBottom: 72,
          maxWidth: 1500,
          padding: '20px 26px',
          borderRadius: 18,
          background: 'rgba(0,0,0,0.55)',
          border: '1px solid rgba(255,255,255,0.15)',
          color: 'white',
          fontSize: 40,
          lineHeight: 1.25,
          fontWeight: 600,
          opacity,
          transform: `translateY(${(1 - opacity) * 18}px)`,
        }}
      >
        {text}
      </div>
    </AbsoluteFill>
  );
};
```

### assets/template/remotion-project/src/video/storyboard/storyboard.ts

```typescript
import type {Focus} from '../components/FocusOverlay';

export type Camera = {x: number; y: number; scale: number};

export type Scene = {
  name: string;
  from: number;
  to: number;
  cameraFrom: Camera;
  cameraTo: Camera;
  focus?: Focus;
  subtitle?: string;
};

const sec = (fps: number, s: number) => Math.round(fps * s);

type Args = {fps: number; width: number; height: number};

type StoryboardJson = {
  fps?: number;
  scenes: Array<{
    name: string;
    durationSec: number;
    subtitle?: string;
    cameraFrom: Camera;
    cameraTo: Camera;
    focus?: Focus;
  }>;
};

const defaultStoryboard = ({fps}: Args): Scene[] => {
  // NOTE: Excalidraw canvas coordinates depend on the drawing. We start with
  // conservative whole-canvas framing and simple focus rectangles.
  const scenes: Omit<Scene, 'from' | 'to'>[] = [
    {
      name: 'cold-open',
      cameraFrom: {x: 0, y: 0, scale: 1},
      cameraTo: {x: 0, y: 0, scale: 1},
      subtitle: '很多智能体看起来很聪明，但隔天就失忆。',
      focus: {x: 140, y: 120, width: 1640, height: 340, label: '长期记忆问题'},
    },
    {
      name: 'openclaw-positioning',
      cameraFrom: {x: 0, y: 0, scale: 1},
      cameraTo: {x: -80, y: -30, scale: 1.12},
      subtitle: 'OpenClaw 的目标：能操作设备的数字助手。',
      focus: {x: 120, y: 140, width: 1680, height: 440, label: '从聊天到“能做事”'},
    },
    {
      name: 'four-contexts',
      cameraFrom: {x: -80, y: -30, scale: 1.12},
      cameraTo: {x: -180, y: -80, scale: 1.25},
      subtitle: '上下文四来源：长期知识 / 任务记忆 / 会话历史 / 外部资源。',
      focus: {x: 120, y: 220, width: 1680, height: 520, label: '上下文供给系统'},
    },
    {
      name: 'file-based',
      cameraFrom: {x: -180, y: -80, scale: 1.25},
      cameraTo: {x: -260, y: -130, scale: 1.35},
      subtitle: '基线方案：Markdown 作为真实之源 + 后端索引检索。',
      focus: {x: 140, y: 260, width: 1640, height: 520, label: '文件型记忆（SoT）'},
    },
    {
      name: 'lancedb-plugin',
      cameraFrom: {x: -260, y: -130, scale: 1.35},
      cameraTo: {x: -340, y: -170, scale: 1.45},
      subtitle: 'memory-lancedb：对话前自动回忆，对话后自动捕获。',
      focus: {x: 160, y: 260, width: 1600, height: 560, label: '自动驾驶的长期记忆'},
    },
    {
      name: 'loop',
      cameraFrom: {x: -340, y: -170, scale: 1.45},
      cameraTo: {x: -420, y: -220, scale: 1.55},
      subtitle: '形成闭环：recall → 执行 → capture → embedding → 写入 → 下次召回。',
      focus: {x: 160, y: 300, width: 1600, height: 600, label: '记忆闭环'},
    },
    {
      name: 'outro',
      cameraFrom: {x: -420, y: -220, scale: 1.55},
      cameraTo: {x: -420, y: -220, scale: 1.55},
      subtitle: '下一步：我们进代码，验证配置、表结构和注入时序。',
      focus: {x: 120, y: 700, width: 1680, height: 260, label: '下一集预告'},
    },
  ];

  const durations = [15, 25, 30, 35, 45, 25, 10].map((s) => sec(fps, s));

  const out: Scene[] = [];
  let cursor = 0;
  scenes.forEach((scene, i) => {
    const d = durations[i] ?? sec(fps, 20);
    out.push({
      ...scene,
      from: cursor,
      to: cursor + d,
    });
    cursor += d;
  });

  return out;
};

export const storyboardFromJson = (json: StoryboardJson, fps: number): Scene[] => {
  let cursor = 0;
  return json.scenes.map((s) => {
    const d = sec(fps, s.durationSec);
    const out: Scene = {
      name: s.name,
      from: cursor,
      to: cursor + d,
      subtitle: s.subtitle,
      cameraFrom: s.cameraFrom,
      cameraTo: s.cameraTo,
      focus: s.focus,
    };
    cursor += d;
    return out;
  });
};

export const makeStoryboard = ({fps}: Args): Scene[] => {
  return defaultStoryboard({fps, width: 0, height: 0});
};
```

### assets/template/remotion-project/tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2018",
    "module": "commonjs",
    "jsx": "react-jsx",
    "strict": true,
    "noEmit": true,
    "lib": ["es2015"],
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "noUnusedLocals": true
  },
  "exclude": ["remotion.config.ts"]
}
```

### references/storyboard.schema.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "remotion-excalidraw-tts storyboard",
  "type": "object",
  "properties": {
    "fps": {"type": "number"},
    "scenes": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["name", "durationSec", "cameraFrom", "cameraTo"],
        "properties": {
          "name": {"type": "string"},
          "durationSec": {"type": "number"},
          "subtitle": {"type": "string"},
          "cameraFrom": {
            "type": "object",
            "required": ["x", "y", "scale"],
            "properties": {
              "x": {"type": "number"},
              "y": {"type": "number"},
              "scale": {"type": "number"}
            }
          },
          "cameraTo": {
            "type": "object",
            "required": ["x", "y", "scale"],
            "properties": {
              "x": {"type": "number"},
              "y": {"type": "number"},
              "scale": {"type": "number"}
            }
          },
          "focus": {
            "type": "object",
            "required": ["x", "y", "width", "height"],
            "properties": {
              "x": {"type": "number"},
              "y": {"type": "number"},
              "width": {"type": "number"},
              "height": {"type": "number"},
              "radius": {"type": "number"},
              "dim": {"type": "number"},
              "label": {"type": "string"}
            }
          }
        }
      }
    }
  },
  "required": ["scenes"]
}
```

### scripts/make_video.py

```python
#!/usr/bin/env python3

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def run(cmd, cwd=None):
    print(f"+ {' '.join(cmd)}", flush=True)
    subprocess.check_call(cmd, cwd=cwd)


def check_bin(name):
    if shutil.which(name) is None:
        raise SystemExit(f"Missing required binary: {name}")


def ffprobe_duration_seconds(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        text=True,
    ).strip()
    return float(out)


def patch_root_duration(root_tsx: Path, duration_in_frames: int):
    s = root_tsx.read_text(encoding="utf-8")
    # Replace durationInFrames={...}
    s2, n = re.subn(
        r"durationInFrames=\{[^}]+\}",
        f"durationInFrames={{{duration_in_frames}}}",
        s,
        count=1,
    )
    if n == 0:
        raise SystemExit(f"Could not find durationInFrames in {root_tsx}")
    root_tsx.write_text(s2, encoding="utf-8")


def make_voiceover_mp3_say(voiceover_text: Path, out_mp3: Path, voice: str, rate: int):
    out_aiff = out_mp3.with_suffix(".aiff")
    if out_aiff.exists():
        out_aiff.unlink()
    if out_mp3.exists():
        out_mp3.unlink()

    run(["say", "-v", voice, "-r", str(rate), "-f", str(voiceover_text), "-o", str(out_aiff)])
    run([
        "ffmpeg",
        "-y",
        "-i",
        str(out_aiff),
        "-codec:a",
        "libmp3lame",
        "-b:a",
        "128k",
        str(out_mp3),
    ])


def make_voiceover_mp3_openai(voiceover_text: Path, out_mp3: Path, model: str, voice: str):
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise SystemExit("OPENAI_API_KEY is required for --tts-backend openai")

    # https://platform.openai.com/docs/api-reference/audio/createSpeech
    # We use curl to avoid Python deps.
    text = voiceover_text.read_text(encoding="utf-8")
    if out_mp3.exists():
        out_mp3.unlink()

    cmd = [
        "curl",
        "-sS",
        "-X",
        "POST",
        "https://api.openai.com/v1/audio/speech",
        "-H",
        f"Authorization: Bearer {api_key}",
        "-H",
        "Content-Type: application/json",
        "-d",
        "{}",
        "--output",
        str(out_mp3),
    ]

    payload = {
        "model": model,
        "voice": voice,
        "format": "mp3",
        "input": text,
    }

    import json as _json

    cmd[cmd.index("{}") if "{}" in cmd else -3] = _json.dumps(payload, ensure_ascii=False)
    run(cmd)


def make_voiceover_mp3_elevenlabs(voiceover_text: Path, out_mp3: Path, voice_id: str, model_id: str):
    api_key = os.environ.get("ELEVENLABS_API_KEY")
    if not api_key:
        raise SystemExit("ELEVENLABS_API_KEY is required for --tts-backend elevenlabs")
    if not voice_id:
        raise SystemExit("--elevenlabs-voice-id is required for --tts-backend elevenlabs")

    text = voiceover_text.read_text(encoding="utf-8")
    if out_mp3.exists():
        out_mp3.unlink()

    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"

    payload = {
        "text": text,
        "model_id": model_id,
        "output_format": "mp3_44100_128",
    }

    import json as _json

    run([
        "curl",
        "-sS",
        "-X",
        "POST",
        url,
        "-H",
        f"xi-api-key: {api_key}",
        "-H",
        "Content-Type: application/json",
        "-H",
        "Accept: audio/mpeg",
        "-d",
        _json.dumps(payload, ensure_ascii=False),
        "--output",
        str(out_mp3),
    ])


def main():
    parser = argparse.ArgumentParser(description="Render Remotion MP4 from Excalidraw + TTS")
    parser.add_argument("--diagram", required=True, help="Path to .excalidraw")
    parser.add_argument("--voiceover-text", required=True, help="Path to voiceover text file")
    parser.add_argument("--out", required=True, help="Output MP4 path")

    parser.add_argument("--voiceover-mp3", default=None, help="Optional existing voiceover mp3 (skip TTS)")

    parser.add_argument(
        "--tts-backend",
        default="say",
        choices=["say", "openai", "elevenlabs"],
        help="TTS backend to generate voiceover.mp3 when --voiceover-mp3 is not provided",
    )

    # say
    parser.add_argument("--voice", default="Tingting", help="macOS say voice")
    parser.add_argument("--rate", type=int, default=220, help="macOS say rate")

    # OpenAI TTS
    parser.add_argument("--openai-model", default="gpt-4o-mini-tts", help="OpenAI TTS model")
    parser.add_argument("--openai-voice", default="alloy", help="OpenAI TTS voice")

    # ElevenLabs TTS
    parser.add_argument("--elevenlabs-voice-id", default=None, help="ElevenLabs voice ID (required for elevenlabs backend)")
    parser.add_argument("--elevenlabs-model", default="eleven_multilingual_v2", help="ElevenLabs model_id")

    # storyboard
    parser.add_argument("--storyboard-json", default=None, help="Optional storyboard.json to drive scenes/camera/focus/subtitles")

    parser.add_argument("--fps", type=int, default=30)
    parser.add_argument("--workdir", default=None, help="Optional working directory (default: temp)")

    args = parser.parse_args()

    diagram = Path(args.diagram).expanduser().resolve()
    voiceover_text = Path(args.voiceover_text).expanduser().resolve()
    out_mp4 = Path(args.out).expanduser().resolve()

    if not diagram.exists():
        raise SystemExit(f"diagram not found: {diagram}")
    if not voiceover_text.exists():
        raise SystemExit(f"voiceover text not found: {voiceover_text}")

    check_bin("ffmpeg")
    check_bin("ffprobe")
    check_bin("npm")
    check_bin("npx")

    template_dir = Path(__file__).resolve().parents[1] / "assets" / "template" / "remotion-project"
    if not template_dir.exists():
        raise SystemExit(f"template dir not found: {template_dir}")

    if args.voiceover_mp3 is None:
        if args.tts_backend == "say":
            check_bin("say")
        check_bin("curl")

    if args.workdir:
        workdir = Path(args.workdir).expanduser().resolve()
        workdir.mkdir(parents=True, exist_ok=True)
        project_dir = workdir / "remotion-excalidraw-tts"
        if project_dir.exists():
            shutil.rmtree(project_dir)
    else:
        tmp = tempfile.TemporaryDirectory(prefix="remotion-excalidraw-tts-")
        project_dir = Path(tmp.name) / "project"

    shutil.copytree(template_dir, project_dir)

    public_dir = project_dir / "public"
    public_dir.mkdir(exist_ok=True)

    shutil.copy2(diagram, public_dir / "diagram.excalidraw")
    shutil.copy2(voiceover_text, public_dir / "voiceover.txt")

    if args.storyboard_json:
        shutil.copy2(Path(args.storyboard_json).expanduser().resolve(), public_dir / "storyboard.json")

    voiceover_mp3 = public_dir / "voiceover.mp3"
    if args.voiceover_mp3:
        shutil.copy2(Path(args.voiceover_mp3).expanduser().resolve(), voiceover_mp3)
    else:
        if args.tts_backend == "say":
            make_voiceover_mp3_say(public_dir / "voiceover.txt", voiceover_mp3, args.voice, args.rate)
        elif args.tts_backend == "openai":
            make_voiceover_mp3_openai(public_dir / "voiceover.txt", voiceover_mp3, args.openai_model, args.openai_voice)
        elif args.tts_backend == "elevenlabs":
            make_voiceover_mp3_elevenlabs(public_dir / "voiceover.txt", voiceover_mp3, args.elevenlabs_voice_id, args.elevenlabs_model)
        else:
            raise SystemExit(f"Unknown --tts-backend: {args.tts_backend}")

    duration_s = ffprobe_duration_seconds(voiceover_mp3)
    duration_frames = int(duration_s * args.fps + 0.5)

    patch_root_duration(project_dir / "src" / "Root.tsx", duration_frames)

    # install deps
    run(["npm", "i"], cwd=str(project_dir))

    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    render_out = project_dir / "out" / "render.mp4"

    run([
        "npx",
        "remotion",
        "render",
        "OpenClawMemory",
        str(render_out),
        "--log=warn",
    ], cwd=str(project_dir))

    shutil.copy2(render_out, out_mp4)
    print(f"\nOK: {out_mp4}\nDuration: {duration_s:.2f}s ({duration_frames} frames @ {args.fps}fps)")


if __name__ == "__main__":
    main()
```

