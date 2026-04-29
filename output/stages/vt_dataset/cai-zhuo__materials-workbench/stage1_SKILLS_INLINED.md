---
name: materials-workbench
description: Materials editor workbench — React UI and Express server to render JSON schemas to images and generate schemas with AI (declare-render + materials-agents).
version: 1.0.0
metadata:
  clawdbot:
    requires:
      env:
        - OPENAI_API_KEY
      bins:
        - node
    primaryEnv: OPENAI_API_KEY
---
# Materials Workbench

Use this skill when the user wants to run the materials editor workbench: a local web app with a React client and Express server that renders JSON schemas to images (declare-render) and can generate or edit schemas using AI (materials-agents).

## What it is

- **Client** — React + Vite app for editing and previewing render schemas.
- **Server** — Express API that renders schemas to PNG/JPG and uses materials-agents (OpenAI) for schema generation or refinement.

## When to use

- User wants to "run the workbench", "start the materials editor", or "open the schema editor UI".
- User needs a local dev environment for rendering schemas and AI-assisted schema creation.

## Run

From the workbench root:

```bash
pnpm install
pnpm run install:all   # install root, server, and client deps
pnpm run dev           # start server + client (concurrently)
```

- Client usually: http://localhost:5173
- Server usually: http://localhost:3000 (or port in server config)

Set `OPENAI_API_KEY` for AI/generate features.

## Project layout

- `client/` — React frontend (Vite).
- `server/` — Express backend (declare-render, materials-agents, canvas).

## Schema format

Same as materials-cli: declare-render format with `id`, `width`, `height`, `layers` (text, image, container, shape, etc.).

## [Additional Markdown]

### README.md

# Workbench

A web app to create and edit canvas images by conversing with an AI agent. Upload materials (e.g. images), chat to generate or modify a declarative canvas (RenderData), preview and edit JSON, and download the result.

## Setup

1. Install dependencies from the workbench root:

   ```bash
   cd workbench
   pnpm install
   cd server && pnpm install && cd ..
   cd client && pnpm install && cd ..
   ```

2. Create `server/.env` with your API configuration:

   ```bash
   # Edit server/.env and set:
   # OPENAI_API_KEY=your-key
   # OPENAI_BASE_URL=https://api.hunyuan.cloud.tencent.com/v1  # Optional, for custom endpoints
   # OPENAI_MODEL=hunyuan-lite  # Optional, defaults to gpt-4o
   # PICUI_TOKEN=your-token     # Optional, for image uploads. Get from https://picui.cn personal center
   ```

## Run

From the workbench directory:

```bash
pnpm dev
```

- **Server** runs at http://localhost:3001 (API: `/api/chat`).
- **Client** renders canvas in the browser (no server-side rendering).
- **Client** runs at http://localhost:5173 with Vite proxy so `/api` requests go to the server.

## Usage

1. Use the **left panel** to chat: type messages and optionally attach images (materials). Images are sent as base64 in the message; the server uploads them to [PICUI](https://picui.cn) and passes URLs to the agent. Set `PICUI_TOKEN` in `server/.env` to enable uploads. The agent returns updated canvas JSON (RenderData) when it produces or changes a design.
2. Use the **right panel** tabs:
   - **Preview**: view the current rendered image and click **Download** to save it.
   - **JSON**: edit the RenderData and click **Apply** to re-render and update the preview.
3. Continue the conversation to refine the result; the agent can update the canvas based on your feedback.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cai-zhuo",
  "slug": "materials-workbench",
  "displayName": "Materials Workbench",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771832349150,
    "commit": "https://github.com/openclaw/skills/commit/39d27e25f4c9000f9d30b2bec3c469a4bb79242b"
  },
  "history": []
}
```

### client/index.html

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
<meta name="theme-color" content="#ffffff" />
    <title>Workbench</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>
```

### client/package.json

```json
{
  "name": "workbench-client",
  "version": "1.0.0",
  "private": true,
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview"
  },
  "dependencies": {
    "declare-render": "^1.1.5",
    "react": "^18.3.1",
    "react-dom": "^18.3.1"
  },
  "devDependencies": {
    "@types/react": "^18.3.12",
    "@types/react-dom": "^18.3.1",
    "@vitejs/plugin-react": "^4.3.3",
    "typescript": "^5.3.0",
    "vite": "^5.4.10"
  }
}
```

### client/src/App.tsx

```typescript
import { useState, useRef, useEffect } from "react";
import ChatboxPanel from "./components/ChatboxPanel";
import MainCanvas from "./components/MainCanvas";
import type { RenderData } from "declare-render";
import type { ChatMessage } from "./api";

export default function App() {
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [renderData, setRenderData] = useState<RenderData | null>(null);
  const [error, setError] = useState<string | null>(null);
  const renderDataRef = useRef<RenderData | null>(null);

  useEffect(() => {
    renderDataRef.current = renderData;
  }, [renderData]);

  const onMessagesChange = (next: ChatMessage[]) => setMessages(next);
  const onRenderDataChange = (next: RenderData | null) => {
    if (!next) {
      setRenderData(null);
      return;
    }
    // Same id = update existing canvas; different id = create new canvas
    // structuredClone ensures new reference so React re-renders (handles duplicate emits)
    setRenderData(structuredClone(next));
  };
  const getCurrentRenderData = () => renderDataRef.current;
  const clearError = () => setError(null);

  return (
    <div
      style={{
        height: "100%",
        display: "flex",
        flexDirection: "column",
        overflow: "hidden",
        background: "var(--wb-canvas-bg)",
        color: "var(--wb-text)",
      }}
    >
      {error && (
        <div
          style={{
            flexShrink: 0,
            padding: "8px 12px",
            paddingTop: "max(8px, env(safe-area-inset-top))",
            background: "var(--wb-error-bg)",
            color: "var(--wb-error-text)",
            fontSize: 14,
          }}
        >
          {error}
          <button
            type="button"
            onClick={clearError}
            style={{
              marginLeft: 8,
              cursor: "pointer",
              background: "transparent",
              border: "none",
              color: "inherit",
            }}
          >
            Dismiss
          </button>
        </div>
      )}
      <MainCanvas renderData={renderData} />
      <ChatboxPanel
        messages={messages}
        onMessagesChange={onMessagesChange}
        onRenderDataChange={onRenderDataChange}
        onError={setError}
        getCurrentRenderData={getCurrentRenderData}
      />
    </div>
  );
}
```

### client/src/api.ts

```typescript
import type { RenderData } from "declare-render";

export interface ChatMessage {
  role: "user" | "assistant";
  content: string;
  image?: string;
  /** Agent name — when set, this is an agent step message (display only, not sent to backend). */
  agent?: string;
  /** Thinking content accumulated from the agent's <think> output. */
  thinking?: string;
  /** Hidden messages are sent to backend as context but not displayed. */
  hidden?: boolean;
}

export interface ChatRequestBody {
  messages: ChatMessage[];
  currentRenderData?: RenderData | null;
}

export interface ChatResponse {
  message: { role: "assistant"; content: string };
  renderData?: RenderData;
}

// ── Stream event types (mirrors server StreamEvent) ──

export type StreamEvent =
  | { type: "agent_start"; agent: string; attempt?: number }
  | { type: "agent_end"; agent: string }
  | { type: "thinking_delta"; agent: string; delta: string }
  | { type: "text_delta"; agent: string; delta: string }
  | { type: "text"; agent: string; content: string }
  | { type: "render_data"; renderData: RenderData; attempt?: number; isNewCanvas?: boolean }
  | { type: "verification"; passed: boolean; errors: string[]; feedback: string; attempt: number }
  | { type: "done" }
  | { type: "error"; message: string };

// ── SSE streaming chat ──

export async function postChatStream(
  body: ChatRequestBody,
  onEvent: (event: StreamEvent) => void,
): Promise<void> {
  const res = await fetch("/api/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });

  if (!res.ok) {
    const err = await res.json().catch(() => ({ error: res.statusText }));
    throw new Error((err as { error?: string }).error ?? "Chat failed");
  }

  const reader = res.body?.getReader();
  if (!reader) throw new Error("No response body");

  const decoder = new TextDecoder();
  let buffer = "";

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;

    buffer += decoder.decode(value, { stream: true });

    const lines = buffer.split("\n");
    buffer = lines.pop() ?? "";

    for (const line of lines) {
      const trimmed = line.trim();
      if (!trimmed || !trimmed.startsWith("data: ")) continue;
      try {
        const event = JSON.parse(trimmed.slice(6)) as StreamEvent;
        onEvent(event);
      } catch {
        // skip malformed
      }
    }
  }

  if (buffer.trim().startsWith("data: ")) {
    try {
      const event = JSON.parse(buffer.trim().slice(6)) as StreamEvent;
      onEvent(event);
    } catch {
      // ignore
    }
  }
}

```

### client/src/components/ChatboxPanel.tsx

```typescript
import {
  useState,
  useRef,
  useCallback,
  useLayoutEffect,
  useEffect,
} from "react";
import { postChatStream } from "../api";
import {
  PADDING,
  GAP,
  INPUT_ROW_HEIGHT,
  ATTACH_BUTTON_WIDTH,
  SEND_BUTTON_WIDTH,
} from "../utils/chatSchema";
import { useIsMobile } from "../hooks/useMediaQuery";
import type { ChatMessage, StreamEvent } from "../api";
import type { RenderData } from "declare-render";

const PICUI_PROXY_PREFIXES: [string, string][] = [
  ["https://free.picui.cn", "/picui-free"],
  ["https://picui.cn", "/picui-cn"],
];

/** Rewrite picui image URLs to Vite proxy paths so dev server can proxy them (avoids CORS). */
function rewritePicuiUrlsToProxy(
  data: RenderData | null | undefined,
): RenderData | null {
  if (!data?.layers) return data ?? null;
  function rewriteLayers(layers: RenderData["layers"]): RenderData["layers"] {
    if (!Array.isArray(layers)) return layers;
    return layers.map((layer) => {
      const next = { ...layer } as (typeof layers)[0];
      if (
        next.type === "img" &&
        typeof (next as { url?: string }).url === "string"
      ) {
        const url = (next as { url: string }).url;
        for (const [origin, prefix] of PICUI_PROXY_PREFIXES) {
          if (url.startsWith(origin + "/")) {
            (next as { url: string }).url = prefix + url.slice(origin.length);
            break;
          }
        }
      }
      if ("layers" in next && Array.isArray(next.layers))
        (next as { layers: RenderData["layers"] }).layers = rewriteLayers(
          (next as { layers: RenderData["layers"] }).layers,
        );
      return next;
    });
  }
  return { ...data, layers: rewriteLayers(data.layers) };
}

const AGENT_LABELS: Record<string, string> = {
  orchestrator: "Orchestrator",
  design: "Design Agent",
  canvas: "Canvas Agent",
  verification: "Verification",
  "orchestrator-replan": "Re-planning",
};

const MIN_WIDTH = 280;
const MIN_HEIGHT = 200;
const MAX_WIDTH_RATIO = 0.9;
const MAX_HEIGHT_RATIO = 0.8;
const MIN_VISIBLE = 100;
/** On mobile, chat panel height as fraction of viewport */
const MOBILE_SHEET_HEIGHT_RATIO = 0.65;
const MOBILE_MIN_SHEET_HEIGHT = 280;
/** Height of the chat bar when minimized on mobile */
const MOBILE_MINIMIZED_HEIGHT = 52;
/** PC: minimized FAB (circle button) size and inset */
const FAB_SIZE = 56;
const FAB_INSET = 20;

function clampPosition(
  left: number,
  top: number,
  _width: number,
  _height: number
): { left: number; top: number } {
  const vw = window.innerWidth;
  const vh = window.innerHeight;
  const maxLeft = vw - MIN_VISIBLE;
  const maxTop = vh - MIN_VISIBLE;
  return {
    left: Math.max(0, Math.min(left, maxLeft)),
    top: Math.max(0, Math.min(top, maxTop)),
  };
}

function clampSize(
  width: number,
  height: number
): { width: number; height: number } {
  const vw = window.innerWidth;
  const vh = window.innerHeight;
  return {
    width: Math.max(MIN_WIDTH, Math.min(width, vw * MAX_WIDTH_RATIO)),
    height: Math.max(MIN_HEIGHT, Math.min(height, vh * MAX_HEIGHT_RATIO)),
  };
}

export interface ChatboxPanelProps {
  messages: ChatMessage[];
  onMessagesChange: (m: ChatMessage[]) => void;
  onRenderDataChange: (d: RenderData | null) => void;
  onError: (err: string) => void;
  getCurrentRenderData: () => RenderData | null;
}

export default function ChatboxPanel({
  messages,
  onMessagesChange,
  onRenderDataChange,
  onError,
  getCurrentRenderData,
}: ChatboxPanelProps) {
  const [input, setInput] = useState("");
  const [attachedImage, setAttachedImage] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const [streamSteps, setStreamSteps] = useState<ChatMessage[]>([]);
  const [position, setPosition] = useState({ left: 0, top: 0 });
  const [size, setSize] = useState({ width: 380, height: 480 });
  const [isMounted, setIsMounted] = useState(false);
  const [dragState, setDragState] = useState<{
    startX: number;
    startY: number;
    startLeft: number;
    startTop: number;
  } | null>(null);
  const [touchDragState, setTouchDragState] = useState<{
    startX: number;
    startY: number;
    startLeft: number;
    startTop: number;
  } | null>(null);
  const [resizeState, setResizeState] = useState<{
    startX: number;
    startY: number;
    startWidth: number;
    startHeight: number;
  } | null>(null);
  const [mobileResizeState, setMobileResizeState] = useState<{
    startY: number;
    startHeight: number;
  } | null>(null);
  const [minimized, setMinimized] = useState(false);
  const fileInputRef = useRef<HTMLInputElement>(null);
  const stepsSnapshotRef = useRef<ChatMessage[]>([]);
  const bottomRef = useRef<HTMLDivElement>(null);
  const panelRef = useRef<HTMLDivElement>(null);
  const isMobile = useIsMobile();

  const toggleMinimized = useCallback(() => setMinimized((m) => !m), []);

  const displayMessages = [
    ...messages.filter((m) => !m.hidden),
    ...streamSteps,
  ];

  useLayoutEffect(() => {
    if (isMounted) return;
    const vw = window.innerWidth;
    const vh = window.innerHeight;
    if (vw <= 768) {
      const sheetHeight = Math.max(
        MOBILE_MIN_SHEET_HEIGHT,
        Math.min(vh * MOBILE_SHEET_HEIGHT_RATIO, vh - 60)
      );
      setSize({ width: vw, height: sheetHeight });
      // On mobile, panel is part of flex layout, no position needed
    } else {
      const initialSize = clampSize(380, 480);
      setSize(initialSize);
      setPosition({
        left: vw - initialSize.width - 20,
        top: vh - initialSize.height - 20,
      });
    }
    setIsMounted(true);
  }, [isMounted]);

  useLayoutEffect(() => {
    if (!isMobile) return;
    if (minimized) return;
    const vw = window.innerWidth;
    const vh = window.innerHeight;
    const sheetHeight = Math.max(
      MOBILE_MIN_SHEET_HEIGHT,
      Math.min(vh * MOBILE_SHEET_HEIGHT_RATIO, vh - 60)
    );
    setSize({ width: vw, height: sheetHeight });
  }, [isMobile, minimized]);

  const handleEvent = useCallback(
    (event: StreamEvent) => {
      switch (event.type) {
        case "agent_start":
          setStreamSteps((prev) => {
            const next = [
              ...prev,
              {
                role: "assistant" as const,
                content: "",
                agent: event.agent,
                thinking: "",
              },
            ];
            stepsSnapshotRef.current = next;
            return next;
          });
          break;
        case "thinking_delta":
          setStreamSteps((prev) => {
            if (prev.length === 0) return prev;
            const next = [...prev];
            const last = { ...next[next.length - 1] };
            last.thinking = (last.thinking ?? "") + event.delta;
            next[next.length - 1] = last;
            stepsSnapshotRef.current = next;
            return next;
          });
          break;
        case "text_delta":
          setStreamSteps((prev) => {
            if (prev.length === 0) return prev;
            const next = [...prev];
            const last = { ...next[next.length - 1] };
            last.content += event.delta;
            next[next.length - 1] = last;
            stepsSnapshotRef.current = next;
            return next;
          });
          break;
        case "text":
          setStreamSteps((prev) => {
            if (prev.length === 0) return prev;
            const next = [...prev];
            const last = { ...next[next.length - 1] };
            last.content = event.content;
            next[next.length - 1] = last;
            stepsSnapshotRef.current = next;
            return next;
          });
          break;
        case "render_data": {
          const hasLayers = !!event.renderData?.layers?.length;
          console.debug("[Chatbox] render_data received, layers:", hasLayers ? event.renderData!.layers!.length : 0);
          onRenderDataChange(rewritePicuiUrlsToProxy(event.renderData));
          // Chat was showing streamed JSON (with {{IMAGE_1}}). Update canvas step to show
          // the same renderData the server sent (placeholders already replaced).
          if (event.renderData != null) {
            setStreamSteps((prev) => {
              if (prev.length === 0) return prev;
              const next = [...prev];
              const last = next[next.length - 1];
              if (last.agent === "canvas") {
                next[next.length - 1] = {
                  ...last,
                  content: JSON.stringify(event.renderData, null, 2),
                };
                stepsSnapshotRef.current = next;
              }
              return next;
            });
          }
          break;
        }
        case "verification":
          setStreamSteps((prev) => {
            if (prev.length === 0) return prev;
            const next = [...prev];
            const last = { ...next[next.length - 1] };
            last.content = event.passed
              ? "Verification passed"
              : `Verification failed: ${event.errors.join("; ")}`;
            next[next.length - 1] = last;
            stepsSnapshotRef.current = next;
            return next;
          });
          break;
        case "error":
          onError(event.message);
          break;
        default:
          break;
      }
    },
    [onRenderDataChange, onError]
  );

  const sendMessage = useCallback(async () => {
    const text = input.trim();
    if (!text && !attachedImage) return;
    setLoading(true);
    onError("");

    const userMessage: ChatMessage = {
      role: "user",
      content: text || "See attached image.",
      ...(attachedImage && { image: attachedImage }),
    };
    const nextMessages = [...messages, userMessage];
    onMessagesChange(nextMessages);
    setInput("");
    setAttachedImage(null);

    stepsSnapshotRef.current = [];
    setStreamSteps([]);

    try {
      const messagesToSend = nextMessages
        .filter((m) => !m.agent && !m.hidden)
        .map((m) => ({ role: m.role, content: m.content, image: m.image }));

      await postChatStream(
        {
          messages: messagesToSend,
          currentRenderData: getCurrentRenderData() ?? undefined,
        },
        handleEvent
      );

      const finalSteps = stepsSnapshotRef.current;
      const lastContent =
        finalSteps
          .filter(
            (s) =>
              s.agent !== "verification" && s.agent !== "orchestrator"
          )
          .map((s) => s.content)
          .filter(Boolean)
          .pop() ?? "";
      const summaryMsg: ChatMessage = {
        role: "assistant",
        content: lastContent,
        hidden: true,
      };
      onMessagesChange([...nextMessages, ...finalSteps, summaryMsg]);
      setStreamSteps([]);
    } catch (err) {
      onError(err instanceof Error ? err.message : "Request failed");
      if (stepsSnapshotRef.current.length > 0) {
        onMessagesChange([...nextMessages, ...stepsSnapshotRef.current]);
      }
      setStreamSteps([]);
    } finally {
      setLoading(false);
    }
  }, [
    input,
    attachedImage,
    messages,
    onMessagesChange,
    onError,
    getCurrentRenderData,
    handleEvent,
  ]);

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file || !file.type.startsWith("image/")) return;
    const reader = new FileReader();
    reader.onload = () => setAttachedImage(reader.result as string);
    reader.readAsDataURL(file);
    e.target.value = "";
  };

  const onDragStart = useCallback((e: React.MouseEvent) => {
    e.preventDefault();
    setDragState({
      startX: e.clientX,
      startY: e.clientY,
      startLeft: position.left,
      startTop: position.top,
    });
  }, [position.left, position.top]);

  const onTouchStartDrag = useCallback(
    (e: React.TouchEvent) => {
      const t = e.touches[0];
      if (!t) return;
      setTouchDragState({
        startX: t.clientX,
        startY: t.clientY,
        startLeft: position.left,
        startTop: position.top,
      });
    },
    [position.left, position.top]
  );

  const onResizeStart = useCallback((e: React.MouseEvent) => {
    e.preventDefault();
    e.stopPropagation();
    setResizeState({
      startX: e.clientX,
      startY: e.clientY,
      startWidth: size.width,
      startHeight: size.height,
    });
  }, [size.width, size.height]);

  useEffect(() => {
    if (!resizeState) return;
    const onMove = (e: MouseEvent) => {
      const dx = e.clientX - resizeState.startX;
      const dy = e.clientY - resizeState.startY;
      const next = clampSize(
        resizeState.startWidth + dx,
        resizeState.startHeight + dy
      );
      setSize(next);
      setPosition((p) =>
        clampPosition(p.left, p.top, next.width, next.height)
      );
    };
    const onUp = () => setResizeState(null);
    const onLeave = () => setResizeState(null);
    window.addEventListener("mousemove", onMove);
    window.addEventListener("mouseup", onUp);
    document.body.addEventListener("mouseleave", onLeave);
    return () => {
      window.removeEventListener("mousemove", onMove);
      window.removeEventListener("mouseup", onUp);
      document.body.removeEventListener("mouseleave", onLeave);
    };
  }, [resizeState]);

  useEffect(() => {
    if (!dragState) return;
    const onMove = (e: MouseEvent) => {
      const left = dragState.startLeft + e.clientX - dragState.startX;
      const top = dragState.startTop + e.clientY - dragState.startY;
      const next = clampPosition(left, top, size.width, size.height);
      setPosition(next);
    };
    const onUp = () => setDragState(null);
    const onLeave = () => setDragState(null);
    window.addEventListener("mousemove", onMove);
    window.addEventListener("mouseup", onUp);
    document.body.addEventListener("mouseleave", onLeave);
    return () => {
      window.removeEventListener("mousemove", onMove);
      window.removeEventListener("mouseup", onUp);
      document.body.removeEventListener("mouseleave", onLeave);
    };
  }, [dragState, size.width, size.height]);

  useEffect(() => {
    if (!touchDragState) return;
    const onMove = (e: TouchEvent) => {
      e.preventDefault();
      const t = e.touches[0];
      if (!t) return;
      const left = touchDragState.startLeft + t.clientX - touchDragState.startX;
      const top = touchDragState.startTop + t.clientY - touchDragState.startY;
      const next = clampPosition(left, top, size.width, size.height);
      setPosition(next);
    };
    const onEnd = () => setTouchDragState(null);
    window.addEventListener("touchmove", onMove, { passive: false });
    window.addEventListener("touchend", onEnd);
    window.addEventListener("touchcancel", onEnd);
    return () => {
      window.removeEventListener("touchmove", onMove);
      window.removeEventListener("touchend", onEnd);
      window.removeEventListener("touchcancel", onEnd);
    };
  }, [touchDragState, size.width, size.height]);

  useEffect(() => {
    const handleResize = () => {
      const vw = window.innerWidth;
      if (vw <= 768) {
        if (minimized) return;
        // On mobile, only update width; height is controlled by user drag
        setSize((s) => ({ width: vw, height: s.height }));
      } else {
        setPosition((p) =>
          clampPosition(p.left, p.top, size.width, size.height)
        );
        setSize((s) => clampSize(s.width, s.height));
      }
    };
    window.addEventListener("resize", handleResize);
    return () => window.removeEventListener("resize", handleResize);
  }, [size.width, size.height, minimized]);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [streamSteps]);

  const onMobileHeaderResizeStart = useCallback(
    (e: React.MouseEvent | React.TouchEvent) => {
      e.preventDefault();
      e.stopPropagation();
      const clientY =
        "touches" in e ? e.touches[0]?.clientY ?? 0 : e.clientY;
      setMobileResizeState({
        startY: clientY,
        startHeight: size.height,
      });
    },
    [size.height]
  );

  useEffect(() => {
    if (!mobileResizeState || !isMobile) return;
    const onMove = (e: MouseEvent | TouchEvent) => {
      e.preventDefault();
      const clientY =
        "touches" in e ? e.touches[0]?.clientY ?? 0 : e.clientY;
      const dy = mobileResizeState.startY - clientY; // Negative when dragging up
      const vh = window.innerHeight;
      const newHeight = Math.max(
        MOBILE_MIN_SHEET_HEIGHT,
        Math.min(
          mobileResizeState.startHeight + dy,
          vh * MAX_HEIGHT_RATIO
        )
      );
      setSize({ width: window.innerWidth, height: newHeight });
    };
    const onEnd = () => setMobileResizeState(null);
    window.addEventListener("mousemove", onMove);
    window.addEventListener("touchmove", onMove, { passive: false });
    window.addEventListener("mouseup", onEnd);
    window.addEventListener("touchend", onEnd);
    window.addEventListener("touchcancel", onEnd);
    return () => {
      window.removeEventListener("mousemove", onMove);
      window.removeEventListener("touchmove", onMove);
      window.removeEventListener("mouseup", onEnd);
      window.removeEventListener("touchend", onEnd);
      window.removeEventListener("touchcancel", onEnd);
    };
  }, [mobileResizeState, isMobile]);

  if (!isMounted) return null;

  const isMinimizedMobile = isMobile && minimized;
  const isMinimizedPc = !isMobile && minimized;

  if (isMinimizedPc) {
    return (
      <button
        type="button"
        onClick={toggleMinimized}
        aria-label="Open chat"
        title="Open chat"
        style={{
          position: "fixed",
          right: `max(${FAB_INSET}px, env(safe-area-inset-right))`,
          bottom: `max(${FAB_INSET}px, env(safe-area-inset-bottom))`,
          width: FAB_SIZE,
          height: FAB_SIZE,
          borderRadius: "50%",
          border: "1px solid var(--wb-border)",
          background: "var(--wb-chat-bg)",
          color: "var(--wb-text)",
          boxShadow: "0 4px 20px rgba(0,0,0,0.15)",
          cursor: "pointer",
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          fontSize: 24,
          zIndex: 1000,
        }}
      >
        💬
      </button>
    );
  }

  const panelStyle: React.CSSProperties = isMinimizedMobile
    ? {
        position: "fixed",
        left: 0,
        right: 0,
        bottom: 0,
        width: "100%",
        minHeight: MOBILE_MINIMIZED_HEIGHT,
        height: `calc(${MOBILE_MINIMIZED_HEIGHT}px + env(safe-area-inset-bottom))`,
        paddingBottom: "env(safe-area-inset-bottom)",
        display: "flex",
        flexDirection: "column",
        background: "var(--wb-chat-bg)",
        border: "none",
        borderTopLeftRadius: 12,
        borderTopRightRadius: 12,
        boxShadow: "0 -4px 24px rgba(0,0,0,0.15)",
        zIndex: 1000,
        overflow: "hidden",
      }
    : isMobile
      ? {
          flexShrink: 0,
          width: "100%",
          height: size.height,
          minHeight: MOBILE_MIN_SHEET_HEIGHT,
          maxHeight: window.innerHeight * MAX_HEIGHT_RATIO,
          paddingBottom: "env(safe-area-inset-bottom)",
          display: "flex",
          flexDirection: "column",
          background: "var(--wb-chat-bg)",
          border: "none",
          borderTopLeftRadius: 12,
          borderTopRightRadius: 12,
          boxShadow: "0 -4px 24px rgba(0,0,0,0.15)",
          overflow: "hidden",
        }
      : {
          position: "fixed",
          left: position.left,
          top: position.top,
          width: size.width,
          height: size.height,
          minWidth: MIN_WIDTH,
          minHeight: MIN_HEIGHT,
          maxWidth: window.innerWidth * MAX_WIDTH_RATIO,
          maxHeight: window.innerHeight * MAX_HEIGHT_RATIO,
          display: "flex",
          flexDirection: "column",
          background: "var(--wb-chat-bg)",
          border: "1px solid var(--wb-border)",
          borderRadius: 8,
          boxShadow: "0 8px 32px rgba(0,0,0,0.12)",
          zIndex: 1000,
          overflow: "hidden",
        };

  const onHeaderPointerDown = isMobile ? undefined : onDragStart;
  const onHeaderTouchStart = isMobile
    ? minimized
      ? undefined
      : onMobileHeaderResizeStart
    : onTouchStartDrag;
  const onHeaderMouseDown = isMobile && !minimized
    ? onMobileHeaderResizeStart
    : onHeaderPointerDown;
  const onHeaderClick = isMinimizedMobile ? toggleMinimized : undefined;

  return (
    <div ref={panelRef} style={panelStyle}>
      <div
        onMouseDown={onHeaderMouseDown}
        onTouchStart={onHeaderTouchStart}
        onClick={onHeaderClick}
        style={{
          padding: isMobile ? "12px 16px" : "8px 10px",
          minHeight: isMobile ? 44 : undefined,
          borderBottom: minimized ? "none" : "1px solid var(--wb-border)",
          fontWeight: 600,
          fontSize: 12,
          color: "var(--wb-text)",
          cursor: isMinimizedMobile
            ? "pointer"
            : isMobile
              ? "ns-resize"
              : "grab",
          background: "transparent",
          touchAction: isMobile && !minimized ? "none" : "manipulation",
          display: "flex",
          alignItems: "center",
          justifyContent: "space-between",
          gap: 8,
          userSelect: "none",
        }}
      >
        <span>Chat</span>
        <button
          type="button"
          onClick={(e) => {
            e.stopPropagation();
            toggleMinimized();
          }}
          aria-label={minimized ? "Expand chat" : "Minimize chat"}
          title={minimized ? "Expand chat" : "Minimize chat"}
          style={{
            flexShrink: 0,
            width: isMobile ? 44 : 32,
            height: isMobile ? 44 : 32,
            minWidth: isMobile ? 44 : 32,
            minHeight: isMobile ? 44 : 32,
            padding: 0,
            border: "none",
            borderRadius: 6,
            background: "transparent",
            color: "var(--wb-text-muted)",
            cursor: "pointer",
            fontSize: 18,
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
          }}
        >
          {minimized ? "⊕" : "−"}
        </button>
      </div>
      {!minimized && (
      <div
        style={{
          flex: 1,
          display: "flex",
          flexDirection: "column",
          minHeight: 0,
        }}
      >
        <div
          className="hide-scrollbar"
          style={{
            flex: 1,
            overflow: "auto",
            minHeight: 0,
            padding: PADDING,
            display: "flex",
            flexDirection: "column",
            gap: GAP,
          }}
        >
          {displayMessages.length === 0 && (
            <div
              style={{
                color: "var(--wb-text-muted)",
                fontSize: 12,
              }}
            >
              Send a message to create or edit a canvas. You can attach
              images as materials.
            </div>
          )}
          {displayMessages.map((m, i) => (
            <MessageBubble
              key={i}
              message={m}
              isLast={
                i === displayMessages.length - 1 && loading
              }
            />
          ))}
          {loading && streamSteps.length === 0 && (
            <div
              style={{
                color: "var(--wb-text-muted)",
                fontSize: 12,
              }}
            >
              Thinking…
            </div>
          )}
          <div ref={bottomRef} />
        </div>
        <div
          style={{
            flexShrink: 0,
            padding: PADDING,
            paddingTop: GAP,
            borderTop: "1px solid var(--wb-border)",
            display: "flex",
            flexDirection: "column",
            gap: GAP,
          }}
        >
          {attachedImage && (
            <div
              style={{
                display: "flex",
                alignItems: "center",
                gap: 8,
              }}
            >
              <img
                src={attachedImage}
                alt="Attached preview"
                style={{
                  width: 36,
                  height: 36,
                  objectFit: "cover",
                  borderRadius: 4,
                  border: "1px solid var(--wb-border)",
                }}
              />
              <button
                type="button"
                onClick={() => setAttachedImage(null)}
                style={{
                  fontSize: 11,
                  cursor: "pointer",
                  background: "transparent",
                  border: "none",
                  color: "var(--wb-text)",
                }}
              >
                Remove
              </button>
            </div>
          )}
          <div
            style={{
              display: "flex",
              gap: GAP,
              alignItems: "stretch",
            }}
          >
          <div>
            <input
              type="file"
              ref={fileInputRef}
              accept="image/*"
              onChange={handleFileChange}
              style={{ display: "none" }}
            />
            <button
              type="button"
              onClick={() => fileInputRef.current?.click()}
              style={{
                width: ATTACH_BUTTON_WIDTH,
                height: isMobile ? 44 : INPUT_ROW_HEIGHT,
                minHeight: isMobile ? 44 : undefined,
                padding: "6px 10px",
                cursor: "pointer",
                border: "1px solid var(--wb-input-border)",
                borderRadius: 6,
                background: "var(--wb-input-bg)",
                color: "var(--wb-text)",
                fontSize: 11,
              }}
            >
              Attach image
            </button>
          </div>
          <input
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) =>
              e.key === "Enter" && !e.shiftKey && sendMessage()
            }
            placeholder="Type a message…"
            disabled={loading}
            style={{
              flex: 1,
              minWidth: 0,
              padding: isMobile ? "10px 12px" : "6px 10px",
              minHeight: isMobile ? 44 : undefined,
              border: "1px solid var(--wb-input-border)",
              borderRadius: 6,
              fontSize: 16,
              background: "var(--wb-input-bg)",
              color: "var(--wb-text)",
            }}
          />
          <button
            type="button"
            onClick={sendMessage}
            disabled={loading}
            style={{
              width: SEND_BUTTON_WIDTH,
              height: isMobile ? 44 : INPUT_ROW_HEIGHT,
              minHeight: isMobile ? 44 : undefined,
              padding: "6px 10px",
              cursor: loading ? "not-allowed" : "pointer",
              border: "none",
              borderRadius: 6,
              background: "var(--wb-btn-primary-bg)",
              color: "var(--wb-btn-primary-color)",
              fontWeight: 500,
              fontSize: 11,
            }}
          >
            Send
          </button>
          </div>
        </div>
      </div>
      )}
      {!isMobile && (
        <div
          onMouseDown={onResizeStart}
          style={{
            position: "absolute",
            right: 0,
            bottom: 0,
            width: 16,
            height: 16,
            cursor: "nwse-resize",
            background:
              "linear-gradient(135deg, transparent 50%, var(--wb-border) 50%)",
          }}
          title="Resize"
        />
      )}
    </div>
  );
}

function MessageBubble({
  message: m,
  isLast,
}: {
  message: ChatMessage;
  isLast?: boolean;
}) {
  if (m.role === "user") {
    return (
      <div
        style={{
          alignSelf: "flex-end",
          maxWidth: "90%",
          padding: "6px 10px",
          borderRadius: 8,
          background: "var(--wb-bubble-user)",
          color: "var(--wb-text)",
          whiteSpace: "pre-wrap",
          wordBreak: "break-word",
          fontSize: 12,
        }}
      >
        {m.image && (
          <img
            src={m.image}
            alt="Attachment"
            style={{
              maxWidth: 120,
              maxHeight: 120,
              borderRadius: 4,
              marginBottom: 4,
            }}
          />
        )}
        {m.content}
      </div>
    );
  }

  if (m.agent) {
    const label = AGENT_LABELS[m.agent] ?? m.agent;
    return (
      <div
        style={{
          alignSelf: "flex-start",
          maxWidth: "95%",
          padding: "5px 8px",
          borderRadius: 8,
          background: "var(--wb-bubble-assistant)",
          color: "var(--wb-text)",
          fontSize: 11,
          borderLeft: "3px solid var(--wb-border)",
        }}
      >
        <div
          style={{
            fontSize: 10,
            fontWeight: 600,
            color: "var(--wb-text-muted)",
            marginBottom: 2,
            textTransform: "uppercase",
            letterSpacing: "0.05em",
          }}
        >
          {label}
          {isLast && !m.content && " …"}
        </div>
        {m.thinking && (
          <details
            style={{
              marginBottom: 4,
              fontSize: 11,
              color: "var(--wb-text-muted)",
            }}
          >
            <summary style={{ cursor: "pointer", userSelect: "none" }}>
              Thinking
            </summary>
            <div
              className="hide-scrollbar"
              style={{
                marginTop: 2,
                paddingLeft: 8,
                borderLeft: "2px solid var(--wb-border)",
                whiteSpace: "pre-wrap",
                wordBreak: "break-word",
                maxHeight: 200,
                overflow: "auto",
              }}
            >
              {m.thinking}
            </div>
          </details>
        )}
        {m.content && (
          <div
            style={{
              whiteSpace: "pre-wrap",
              wordBreak: "break-word",
            }}
          >
            {m.content}
          </div>
        )}
      </div>
    );
  }

  return (
    <div
      style={{
        alignSelf: "flex-start",
        maxWidth: "90%",
        padding: "6px 10px",
        borderRadius: 8,
        background: "var(--wb-bubble-assistant)",
        color: "var(--wb-text)",
        whiteSpace: "pre-wrap",
        wordBreak: "break-word",
        fontSize: 12,
      }}
    >
      {m.content}
    </div>
  );
}
```

### client/src/components/InteractiveCanvas.tsx

```typescript
import {
  useRef,
  useEffect,
  useCallback,
  useState,
  useLayoutEffect,
} from "react";
import {
  Renderer,
  getEditablePoints,
  updateShapePoint,
  type RenderData,
  type LayerBounds,
  type EditablePoint,
} from "declare-render/browser";
import {
  getLayerByPath,
  updateLayerByPath,
  moveLayerByPath,
  deleteLayerByPath,
  getLayersAtPath,
} from "../utils/schemaPath";
import { createPortal } from "react-dom";

export interface InteractiveCanvasProps {
  schema: RenderData | null;
  onSchemaChange: (schema: RenderData) => void;
  activeLayerPath: number[] | null;
  onActiveLayerChange: (path: number[] | null) => void;
}

type ResizeHandle = "nw" | "n" | "ne" | "e" | "se" | "s" | "sw" | "w";

type DragMode =
  | { type: "layer"; path: number[] }
  | { type: "shapePoint"; path: number[]; point: EditablePoint }
  | {
      type: "resize";
      path: number[];
      handle: ResizeHandle;
      startX: number;
      startY: number;
      startWidth: number;
      startHeight: number;
    }
  | {
      type: "rotate";
      path: number[];
      startAngle: number;
      startPointerAngle: number;
    };

const HANDLE_SIZE = 8;
const HANDLE_HIT_RADIUS = 12;
const ROTATE_HANDLE_OFFSET = 24;

function round2(n: number): number {
  return Math.round(n * 100) / 100;
}

function boundsMatchPath(a: number[], b: number[]): boolean {
  if (a.length !== b.length) return false;
  return a.every((v, i) => v === b[i]);
}

export default function InteractiveCanvas({
  schema,
  onSchemaChange,
  activeLayerPath,
  onActiveLayerChange,
}: InteractiveCanvasProps) {
  const canvasRef = useRef<HTMLDivElement>(null);
  const containerRef = useRef<HTMLDivElement>(null);
  const viewportRef = useRef<HTMLDivElement>(null);
  const rendererRef = useRef<Renderer | null>(null);
  const [layerBounds, setLayerBounds] = useState<LayerBounds[]>([]);
  const [dragMode, setDragMode] = useState<DragMode | null>(null);
  const [dragStart, setDragStart] = useState<{ x: number; y: number } | null>(
    null
  );
  const [dragStartValues, setDragStartValues] = useState<Record<string, number>>(
    {}
  );
  const [contextMenu, setContextMenu] = useState<{
    path: number[];
    clientX: number;
    clientY: number;
  } | null>(null);

  const canvasWidth = schema?.width ?? 800;
  const canvasHeight = schema?.height ?? 600;

  // Convert mouse position (client coords) to canvas coordinates.
  // Use the viewport div (which wraps the canvas/SVG) for accurate hit testing.
  const toCanvasCoords = useCallback(
    (clientX: number, clientY: number): { x: number; y: number } | null => {
      const viewport = viewportRef.current ?? containerRef.current;
      if (!viewport) return null;
      const rect = viewport.getBoundingClientRect();
      const scaleX = rect.width / canvasWidth;
      const scaleY = rect.height / canvasHeight;
      const scale = Math.min(scaleX, scaleY);
      const displayW = canvasWidth * scale;
      const displayH = canvasHeight * scale;
      const offsetX = (rect.width - displayW) / 2;
      const offsetY = (rect.height - displayH) / 2;
      const localX = clientX - rect.left - offsetX;
      const localY = clientY - rect.top - offsetY;
      return { x: localX / scale, y: localY / scale };
    },
    [canvasWidth, canvasHeight]
  );

  // Hit test: find topmost layer containing (x, y)
  const hitTest = useCallback(
    (canvasX: number, canvasY: number): LayerBounds | null => {
      // Reverse order: last drawn = topmost
      for (let i = layerBounds.length - 1; i >= 0; i--) {
        const lb = layerBounds[i];
        const { x1, y1, x2, y2 } = lb.bounds;
        if (
          canvasX >= x1 &&
          canvasX <= x2 &&
          canvasY >= y1 &&
          canvasY <= y2
        ) {
          return lb;
        }
      }
      return null;
    },
    [layerBounds]
  );

  const renderAndCollectBounds = useCallback(async () => {
    if (!schema?.layers?.length) {
      setLayerBounds([]);
      if (canvasRef.current) canvasRef.current.innerHTML = "";
      return;
    }
    try {
      const r = new Renderer(schema);
      rendererRef.current = r;
      await r.render();
      const bounds = await r.layoutAndGetLayerBounds();
      setLayerBounds(bounds);

      const el = r.getCanvasElement();
      const container = canvasRef.current;
      if (el && container) {
        container.innerHTML = "";
        el.style.display = "block";
        el.style.maxWidth = "100%";
        el.style.maxHeight = "100%";
        el.style.objectFit = "contain";
        container.appendChild(el);
      }
    } catch (err) {
      console.error("Render failed:", err);
      setLayerBounds([]);
    }
  }, [schema]);

  useLayoutEffect(() => {
    renderAndCollectBounds();
  }, [renderAndCollectBounds]);

  const activeLayer = schema && activeLayerPath ? getLayerByPath(schema, activeLayerPath) : null;
  const activeBounds = layerBounds.find((lb) =>
    boundsMatchPath(lb.path, activeLayerPath ?? [])
  )?.bounds;
  const shapePoints =
    activeLayer?.type === "shape"
      ? getEditablePoints(activeLayer)
      : [];
  const hasWidthHeight =
    activeBounds && activeLayer && activeLayer.type !== "shape";
  const hasRotate = activeLayer && "rotate" in activeLayer;

  const handlePointerDown = useCallback(
    (e: React.PointerEvent) => {
      if (!schema) return;
      const coords = toCanvasCoords(e.clientX, e.clientY);
      if (!coords) return;

      const layer = getLayerByPath(schema, activeLayerPath ?? []);
      const bounds = activeBounds;
      const isShape = layer?.type === "shape";

      // 1. Shape point handles
      if (isShape && activeLayerPath) {
        const points = getEditablePoints(layer);
        for (const pt of points) {
          const layerObj = getLayerByPath(schema, activeLayerPath);
          if (!layerObj || layerObj.type !== "shape") continue;
          const layerX = layerObj.x;
          const layerY = layerObj.y;
          const canvasX = layerX + pt.x;
          const canvasY = layerY + pt.y;
          const dx = coords.x - canvasX;
          const dy = coords.y - canvasY;
          if (dx * dx + dy * dy <= HANDLE_HIT_RADIUS * HANDLE_HIT_RADIUS) {
            setDragMode({ type: "shapePoint", path: activeLayerPath, point: pt });
            setDragStart({ x: coords.x, y: coords.y });
            (e.currentTarget as Element).setPointerCapture(e.pointerId);
            return;
          }
        }
      }

      // 2. Resize handles
      if (bounds && hasWidthHeight && layer && activeLayerPath) {
        const x1 = bounds.x1;
        const y1 = bounds.y1;
        const x2 = bounds.x2;
        const y2 = bounds.y2;
        const cx = (x1 + x2) / 2;
        const cy = (y1 + y2) / 2;
        const handles: { h: ResizeHandle; x: number; y: number }[] = [
          { h: "nw", x: x1, y: y1 },
          { h: "n", x: cx, y: y1 },
          { h: "ne", x: x2, y: y1 },
          { h: "e", x: x2, y: cy },
          { h: "se", x: x2, y: y2 },
          { h: "s", x: cx, y: y2 },
          { h: "sw", x: x1, y: y2 },
          { h: "w", x: x1, y: cy },
        ];
        const w = (layer as { width: number }).width ?? x2 - x1;
        const h = (layer as { height: number }).height ?? y2 - y1;
        for (const { h: handle, x, y } of handles) {
          const dx = coords.x - x;
          const dy = coords.y - y;
          if (dx * dx + dy * dy <= HANDLE_HIT_RADIUS * HANDLE_HIT_RADIUS) {
            setDragMode({
              type: "resize",
              path: activeLayerPath,
              handle,
              startX: (layer as { x: number }).x,
              startY: (layer as { y: number }).y,
              startWidth: w,
              startHeight: h,
            });
            setDragStart({ x: coords.x, y: coords.y });
            (e.currentTarget as Element).setPointerCapture(e.pointerId);
            return;
          }
        }
      }

      // 3. Rotation handle
      if (bounds && hasRotate && layer && activeLayerPath) {
        const cx = (bounds.x1 + bounds.x2) / 2;
        const ry = bounds.y1 - ROTATE_HANDLE_OFFSET;
        const dx = coords.x - cx;
        const dy = coords.y - ry;
        if (dx * dx + dy * dy <= HANDLE_HIT_RADIUS * HANDLE_HIT_RADIUS) {
          const startAngle = (layer as { rotate?: number }).rotate ?? 0;
          const startPointerAngle = Math.atan2(
            coords.y - (bounds.y1 + bounds.y2) / 2,
            coords.x - cx
          );
          setDragMode({
            type: "rotate",
            path: activeLayerPath,
            startAngle,
            startPointerAngle,
          });
          setDragStart({ x: coords.x, y: coords.y });
          (e.currentTarget as Element).setPointerCapture(e.pointerId);
          return;
        }
      }

      // 4. Layer bounds (move)
      const hit = hitTest(coords.x, coords.y);
      if (hit) {
        onActiveLayerChange(hit.path);
        setDragMode({ type: "layer", path: hit.path });
        const hitLayer = getLayerByPath(schema, hit.path);
        if (hitLayer) {
          setDragStart({ x: coords.x, y: coords.y });
          setDragStartValues({ x: hitLayer.x, y: hitLayer.y });
        }
        (e.currentTarget as Element).setPointerCapture(e.pointerId);
      } else {
        onActiveLayerChange(null);
      }
    },
    [
      schema,
      activeLayerPath,
      activeBounds,
      hasWidthHeight,
      hasRotate,
      toCanvasCoords,
      hitTest,
      onActiveLayerChange,
    ]
  );

  const handlePointerMove = useCallback(
    (e: React.PointerEvent) => {
      if (!schema || !dragMode || !dragStart) return;
      const coords = toCanvasCoords(e.clientX, e.clientY);
      if (!coords) return;

      const dx = coords.x - dragStart.x;
      const dy = coords.y - dragStart.y;

      if (dragMode.type === "layer") {
        const layer = getLayerByPath(schema, dragMode.path);
        if (!layer) return;
        onSchemaChange(
          updateLayerByPath(schema, dragMode.path, () => ({
            ...layer,
            x: round2(dragStartValues.x + dx),
            y: round2(dragStartValues.y + dy),
          }))
        );
      } else if (dragMode.type === "shapePoint") {
        const layer = getLayerByPath(schema, dragMode.path);
        if (!layer || layer.type !== "shape") return;
        const pt = dragMode.point;
        const newLocalX = round2(pt.x + dx);
        const newLocalY = round2(pt.y + dy);
        const shapes = [...layer.shapes];
        const cmd = shapes[pt.commandIndex];
        const updated = updateShapePoint(cmd, pt.pointKey, newLocalX, newLocalY);
        shapes[pt.commandIndex] = updated;
        onSchemaChange(
          updateLayerByPath(schema, dragMode.path, () => ({
            ...layer,
            shapes,
          }))
        );
      } else if (dragMode.type === "resize") {
        const layer = getLayerByPath(schema, dragMode.path);
        if (!layer) return;
        let { x, y, width, height } = {
          x: dragMode.startX,
          y: dragMode.startY,
          width: dragMode.startWidth,
          height: dragMode.startHeight,
        };
        const h = dragMode.handle;
        if (h.includes("e")) width = Math.max(1, width + dx);
        if (h.includes("w")) {
          const dw = Math.min(dx, width - 1);
          x += dw;
          width = Math.max(1, width - dw);
        }
        if (h.includes("s")) height = Math.max(1, height + dy);
        if (h.includes("n")) {
          const dh = Math.min(dy, height - 1);
          y += dh;
          height = Math.max(1, height - dh);
        }
        onSchemaChange(
          updateLayerByPath(schema, dragMode.path, () => ({
            ...layer,
            x: round2(x),
            y: round2(y),
            width: round2(width),
            height: round2(height),
          }))
        );
      } else if (dragMode.type === "rotate") {
        const layer = getLayerByPath(schema, dragMode.path);
        if (!layer) return;
        const bounds = layerBounds.find((lb) =>
          boundsMatchPath(lb.path, dragMode.path)
        )?.bounds;
        if (!bounds) return;
        const cx = (bounds.x1 + bounds.x2) / 2;
        const cy = (bounds.y1 + bounds.y2) / 2;
        const curAngle = Math.atan2(coords.y - cy, coords.x - cx);
        const deltaDeg =
          ((curAngle - dragMode.startPointerAngle) * 180) / Math.PI;
        const newRotate = dragMode.startAngle + deltaDeg;
        onSchemaChange(
          updateLayerByPath(schema, dragMode.path, () => ({
            ...layer,
            rotate: round2(newRotate),
          }))
        );
      }
    },
    [
      schema,
      dragMode,
      dragStart,
      dragStartValues,
      layerBounds,
      toCanvasCoords,
      onSchemaChange,
    ]
  );

  const handlePointerUp = useCallback(() => {
    setDragMode(null);
    setDragStart(null);
    setDragStartValues({});
  }, []);

  useEffect(() => {
    const handler = () => handlePointerUp();
    window.addEventListener("pointerup", handler);
    window.addEventListener("pointercancel", handler);
    return () => {
      window.removeEventListener("pointerup", handler);
      window.removeEventListener("pointercancel", handler);
    };
  }, [handlePointerUp]);

  const handleContextMenu = useCallback(
    (e: React.MouseEvent) => {
      if (!schema) return;
      e.preventDefault();
      const coords = toCanvasCoords(e.clientX, e.clientY);
      if (!coords) return;
      const hit = hitTest(coords.x, coords.y);
      if (hit) {
        onActiveLayerChange(hit.path);
        setContextMenu({
          path: hit.path,
          clientX: e.clientX,
          clientY: e.clientY,
        });
      } else {
        setContextMenu(null);
      }
    },
    [schema, toCanvasCoords, hitTest, onActiveLayerChange]
  );

  useEffect(() => {
    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key === "Escape") {
        setContextMenu(null);
        return;
      }
      if (!schema || !activeLayerPath) return;
      if (e.key === "Delete" || e.key === "Backspace") {
        e.preventDefault();
        onSchemaChange(deleteLayerByPath(schema, activeLayerPath));
        onActiveLayerChange(null);
        setContextMenu(null);
      } else if (
        (e.ctrlKey || e.metaKey) &&
        e.key === "]"
      ) {
        e.preventDefault();
        onSchemaChange(moveLayerByPath(schema, activeLayerPath, 1));
      } else if (
        (e.ctrlKey || e.metaKey) &&
        e.key === "["
      ) {
        e.preventDefault();
        onSchemaChange(moveLayerByPath(schema, activeLayerPath, -1));
      }
    };
    window.addEventListener("keydown", handleKeyDown);
    return () => window.removeEventListener("keydown", handleKeyDown);
  }, [
    schema,
    activeLayerPath,
    onSchemaChange,
    onActiveLayerChange,
  ]);

  useEffect(() => {
    const closeMenu = () => setContextMenu(null);
    if (contextMenu) {
      window.addEventListener("click", closeMenu, { once: true });
      return () => window.removeEventListener("click", closeMenu);
    }
  }, [contextMenu]);

  if (!schema) {
    return (
      <div
        ref={containerRef}
        style={{
          flex: 1,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          color: "var(--wb-text-muted-soft)",
          fontSize: 14,
        }}
      >
        No schema. Send a message or edit JSON to generate.
      </div>
    );
  }

  return (
    <div
      ref={containerRef}
      onPointerDown={handlePointerDown}
      onPointerMove={handlePointerMove}
      onPointerLeave={handlePointerUp}
      style={{
        flex: 1,
        overflow: "auto",
        display: "flex",
        alignItems: "center",
        justifyContent: "center",
        padding: 16,
        cursor: dragMode ? "grabbing" : "pointer",
      }}
    >
      <div
        ref={viewportRef}
        onContextMenu={handleContextMenu}
        style={{
          position: "relative",
          maxWidth: "100%",
          maxHeight: "70vh",
          boxSizing: "border-box",
          border: "1px solid var(--wb-border)",
        }}
      >
        <div
          ref={canvasRef}
          style={{
            display: "block",
            maxWidth: "100%",
            maxHeight: "70vh",
            objectFit: "contain",
          }}
        />
        {(activeBounds || shapePoints.length > 0) && (
          <svg
            style={{
              position: "absolute",
              top: 0,
              left: 0,
              width: "100%",
              height: "100%",
              pointerEvents: "none",
            }}
            viewBox={`0 0 ${canvasWidth} ${canvasHeight}`}
            preserveAspectRatio="xMidYMid meet"
          >
            {activeBounds && (
              <>
                <rect
                  x={activeBounds.x1}
                  y={activeBounds.y1}
                  width={activeBounds.x2 - activeBounds.x1}
                  height={activeBounds.y2 - activeBounds.y1}
                  fill="none"
                  stroke="var(--wb-btn-primary-bg)"
                  strokeWidth={2}
                  strokeDasharray="4 2"
                />
                {hasWidthHeight && (
                  <>
                    {(
                      [
                        ["nw", activeBounds.x1, activeBounds.y1],
                        ["n", (activeBounds.x1 + activeBounds.x2) / 2, activeBounds.y1],
                        ["ne", activeBounds.x2, activeBounds.y1],
                        ["e", activeBounds.x2, (activeBounds.y1 + activeBounds.y2) / 2],
                        ["se", activeBounds.x2, activeBounds.y2],
                        ["s", (activeBounds.x1 + activeBounds.x2) / 2, activeBounds.y2],
                        ["sw", activeBounds.x1, activeBounds.y2],
                        ["w", activeBounds.x1, (activeBounds.y1 + activeBounds.y2) / 2],
                      ] as const
                    ).map(([_, x, y]) => (
                      <rect
                        key={_}
                        x={x - HANDLE_SIZE / 2}
                        y={y - HANDLE_SIZE / 2}
                        width={HANDLE_SIZE}
                        height={HANDLE_SIZE}
                        fill="var(--wb-bg)"
                        stroke="var(--wb-btn-primary-bg)"
                        strokeWidth={2}
                      />
                    ))}
                  </>
                )}
                {hasRotate && (
                  <circle
                    cx={(activeBounds.x1 + activeBounds.x2) / 2}
                    cy={activeBounds.y1 - ROTATE_HANDLE_OFFSET}
                    r={HANDLE_SIZE / 2}
                    fill="var(--wb-bg)"
                    stroke="var(--wb-btn-primary-bg)"
                    strokeWidth={2}
                  />
                )}
              </>
            )}
            {shapePoints.map((pt, i) => {
              const layer = activeLayer as { x: number; y: number };
              const cx = layer.x + pt.x;
              const cy = layer.y + pt.y;
              return (
                <circle
                  key={`pt-${i}`}
                  cx={cx}
                  cy={cy}
                  r={5}
                  fill="none"
                  stroke="var(--wb-btn-primary-bg)"
                  strokeWidth={2}
                />
              );
            })}
          </svg>
        )}
      </div>
      {contextMenu &&
        createPortal(
          <div
            role="menu"
            onClick={(e) => e.stopPropagation()}
            style={{
              position: "fixed",
              left: contextMenu.clientX + 4,
              top: contextMenu.clientY + 4,
              minWidth: 160,
              padding: "4px 0",
              background: "var(--wb-bg-elevated)",
              border: "1px solid var(--wb-border)",
              borderRadius: 6,
              boxShadow: "0 4px 12px rgba(0,0,0,0.15)",
              zIndex: 10000,
            }}
          >
            <ContextMenuButtons
              schema={schema}
              path={contextMenu.path}
              onSchemaChange={onSchemaChange}
              onActiveLayerChange={onActiveLayerChange}
              onClose={() => setContextMenu(null)}
            />
          </div>,
          document.body
        )}
    </div>
  );
}

function ContextMenuButtons({
  schema,
  path,
  onSchemaChange,
  onActiveLayerChange,
  onClose,
}: {
  schema: RenderData;
  path: number[];
  onSchemaChange: (schema: RenderData) => void;
  onActiveLayerChange: (path: number[] | null) => void;
  onClose: () => void;
}) {
  const parentPath = path.slice(0, -1);
  const idx = path[path.length - 1];
  const layers = getLayersAtPath(schema, parentPath);
  const canMoveUp = layers != null && idx < layers.length - 1;
  const canMoveDown = layers != null && idx > 0;

  const menuItemStyle: React.CSSProperties = {
    display: "block",
    width: "100%",
    padding: "8px 12px",
    border: "none",
    background: "transparent",
    color: "var(--wb-text)",
    fontSize: 13,
    textAlign: "left",
    cursor: "pointer",
  };

  return (
    <>
      <button
        type="button"
        style={menuItemStyle}
        disabled={!canMoveUp}
        onClick={() => {
          onSchemaChange(moveLayerByPath(schema, path, 1));
          onClose();
        }}
      >
        Bring forward
      </button>
      <button
        type="button"
        style={menuItemStyle}
        disabled={!canMoveDown}
        onClick={() => {
          onSchemaChange(moveLayerByPath(schema, path, -1));
          onClose();
        }}
      >
        Send backward
      </button>
      <button
        type="button"
        style={menuItemStyle}
        onClick={() => {
          onSchemaChange(deleteLayerByPath(schema, path));
          onActiveLayerChange(null);
          onClose();
        }}
      >
        Delete
      </button>
    </>
  );
}

export function useShapePoints(
  schema: RenderData | null,
  activeLayerPath: number[] | null
): EditablePoint[] {
  if (!schema || !activeLayerPath) return [];
  const layer = getLayerByPath(schema, activeLayerPath);
  if (!layer || layer.type !== "shape") return [];
  return getEditablePoints(layer);
}
```

### client/src/components/MainCanvas.tsx

```typescript
import {
  useRef,
  useLayoutEffect,
  useState,
  useCallback,
  useEffect,
} from "react";
import { Renderer } from "declare-render/browser";
import type { RenderData } from "declare-render";
import { useIsMobile } from "../hooks/useMediaQuery";

const ZOOM_MIN = 0.25;
const ZOOM_MAX = 4;
const ZOOM_STEP_SLOW = 0.01;
const ZOOM_STEP_FAST = 0.05;
const FAST_THRESHOLD_MS = 400;

export interface MainCanvasProps {
  renderData: RenderData | null;
}

const ZOOM_BUTTON_MIN_TOUCH = 44;

export default function MainCanvas({ renderData }: MainCanvasProps) {
  const containerRef = useRef<HTMLDivElement>(null);
  const canvasHostRef = useRef<HTMLDivElement>(null);
  const lastZoomTimeRef = useRef(0);
  const [dimensions, setDimensions] = useState({ width: 800, height: 600 });
  const [zoom, setZoom] = useState(0.5);
  const [renderError, setRenderError] = useState<string | null>(null);
  const isMobile = useIsMobile();

  useLayoutEffect(() => {
    const container = containerRef.current;
    if (!container) return;
    const ro = new ResizeObserver(() => {
      if (containerRef.current) {
        setDimensions({
          width: containerRef.current.clientWidth || 800,
          height: containerRef.current.clientHeight || 600,
        });
      }
    });
    ro.observe(container);
    setDimensions({
      width: container.clientWidth || 800,
      height: container.clientHeight || 600,
    });
    return () => ro.disconnect();
  }, []);

  useLayoutEffect(() => {
    const canvasHost = canvasHostRef.current;
    if (!canvasHost) return;

    setRenderError(null);

    if (!renderData?.layers?.length) {
      canvasHost.innerHTML = "";
      return;
    }

    let cancelled = false;
    const run = async () => {
      try {
        console.debug("[MainCanvas] render start, layers:", renderData.layers.length);
        const r = new Renderer(renderData);
        await r.render();
        if (cancelled) return;
        setRenderError(null);
        console.debug("[MainCanvas] render success");
        const el = r.getCanvasElement();
        if (el && canvasHost) {
          canvasHost.innerHTML = "";
          el.style.display = "block";
          el.style.width = "100%";
          el.style.height = "100%";
          el.style.objectFit = "contain";
          el.style.objectPosition = "center";
          canvasHost.appendChild(el);
        }
      } catch (err) {
        if (!cancelled) {
          let msg: string;
          if (err instanceof Error) {
            msg = err.message;
          } else if (err && typeof err === "object" && "type" in err && (err as Event).type === "error") {
            const ev = err as Event;
            const target = ev.target as HTMLImageElement | null;
            msg = target?.src
              ? `Image failed to load: ${target.src.slice(0, 80)}${target.src.length > 80 ? "…" : ""}`
              : "Image load error";
          } else {
            msg = String(err);
          }
          console.error("[MainCanvas] render failed:", err);
          setRenderError(msg);
        }
      }
    };
    run();
    return () => {
      cancelled = true;
    };
  }, [renderData, dimensions.width, dimensions.height]);

  const zoomIn = useCallback(() => {
    const now = Date.now();
    const step =
      now - lastZoomTimeRef.current < FAST_THRESHOLD_MS
        ? ZOOM_STEP_FAST
        : ZOOM_STEP_SLOW;
    lastZoomTimeRef.current = now;
    setZoom((z) => Math.min(ZOOM_MAX, Math.round((z + step) * 100) / 100));
  }, []);

  const zoomOut = useCallback(() => {
    const now = Date.now();
    const step =
      now - lastZoomTimeRef.current < FAST_THRESHOLD_MS
        ? ZOOM_STEP_FAST
        : ZOOM_STEP_SLOW;
    lastZoomTimeRef.current = now;
    setZoom((z) =>
      Math.max(ZOOM_MIN, Math.round((z - step) * 100) / 100)
    );
  }, []);

  const resetZoom = useCallback(() => setZoom(1), []);

  useEffect(() => {
    const handleKeyDown = (e: KeyboardEvent) => {
      if (!(e.metaKey || e.ctrlKey)) return;
      if (e.key === "=" || e.key === "+") {
        e.preventDefault();
        zoomIn();
      } else if (e.key === "-") {
        e.preventDefault();
        zoomOut();
      }
    };
    window.addEventListener("keydown", handleKeyDown);
    return () => window.removeEventListener("keydown", handleKeyDown);
  }, [zoomIn, zoomOut]);

  // Wheel zoom: Ctrl/Cmd + scroll, step scales with scroll speed (deltaY)
  useEffect(() => {
    const WHEEL_SENSITIVITY = 0.0008; // deltaY 100 ≈ 8% zoom change
    const onWheel = (e: WheelEvent) => {
      if (!(e.ctrlKey || e.metaKey)) return;
      e.preventDefault();
      const deltaZoom = -e.deltaY * WHEEL_SENSITIVITY;
      setZoom((z) =>
        Math.max(
          ZOOM_MIN,
          Math.min(ZOOM_MAX, Math.round((z + deltaZoom) * 100) / 100)
        )
      );
    };
    window.addEventListener("wheel", onWheel, { passive: false });
    return () => window.removeEventListener("wheel", onWheel);
  }, []);

  return (
    <div
      ref={containerRef}
      style={{
        flex: 1,
        display: "flex",
        alignItems: "center",
        justifyContent: "center",
        minHeight: 0,
        overflow: "hidden",
        background: "var(--wb-bg-preview)",
      }}
    >
      {renderError ? (
        <div
          style={{
            color: "var(--wb-error-text)",
            fontSize: 12,
            padding: 12,
            maxWidth: 400,
            textAlign: "center",
          }}
        >
          Render failed: {renderError}
        </div>
      ) : !renderData?.layers?.length ? (
        <div
          style={{
            color: "var(--wb-text-muted-soft)",
            fontSize: 12,
          }}
        >
          {renderData
            ? "Canvas has no layers."
            : "No canvas. Send a message to generate."}
        </div>
      ) : (
        <div
          style={{
            flex: 1,
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            minHeight: 0,
            overflow: "hidden",
            position: "relative",
          }}
        >
          <div
            ref={canvasHostRef}
            style={{
              width: "100%",
              height: "100%",
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              transform: `scale(${zoom})`,
              transformOrigin: "center center",
            }}
          />
          <div
            style={{
              position: "absolute",
              bottom: isMobile ? "max(12px, env(safe-area-inset-bottom))" : 12,
              right: isMobile ? "max(12px, env(safe-area-inset-right))" : 12,
              display: "flex",
              alignItems: "center",
              gap: 4,
            }}
          >
            {isMobile && (
              <>
                <button
                  type="button"
                  onClick={zoomOut}
                  aria-label="Zoom out"
                  style={{
                    minWidth: ZOOM_BUTTON_MIN_TOUCH,
                    minHeight: ZOOM_BUTTON_MIN_TOUCH,
                    padding: 8,
                    background: "var(--wb-bg-elevated)",
                    border: "1px solid var(--wb-border)",
                    borderRadius: 8,
                    fontSize: 18,
                    color: "var(--wb-text-muted)",
                    cursor: "pointer",
                    font: "inherit",
                  }}
                >
                  −
                </button>
                <button
                  type="button"
                  onClick={zoomIn}
                  aria-label="Zoom in"
                  style={{
                    minWidth: ZOOM_BUTTON_MIN_TOUCH,
                    minHeight: ZOOM_BUTTON_MIN_TOUCH,
                    padding: 8,
                    background: "var(--wb-bg-elevated)",
                    border: "1px solid var(--wb-border)",
                    borderRadius: 8,
                    fontSize: 18,
                    color: "var(--wb-text-muted)",
                    cursor: "pointer",
                    font: "inherit",
                  }}
                >
                  +
                </button>
              </>
            )}
            <button
              type="button"
              onClick={resetZoom}
              style={{
                minWidth: isMobile ? ZOOM_BUTTON_MIN_TOUCH : undefined,
                minHeight: isMobile ? ZOOM_BUTTON_MIN_TOUCH : undefined,
                padding: isMobile ? "8px 12px" : "4px 8px",
                background: "var(--wb-bg-elevated)",
                border: "1px solid var(--wb-border)",
                borderRadius: isMobile ? 8 : 4,
                fontSize: 12,
                color: "var(--wb-text-muted)",
                cursor: "pointer",
                font: "inherit",
              }}
              title="Click to reset to 100%"
            >
              {Math.round(zoom * 100)}%
            </button>
          </div>
        </div>
      )}
    </div>
  );
}
```

### client/src/hooks/useMediaQuery.ts

```typescript
import { useState, useEffect } from "react";

/**
 * Match a media query and re-evaluate on change (e.g. resize / orientation).
 * Use for responsive layout (e.g. mobile vs desktop).
 */
export function useMediaQuery(query: string): boolean {
  const [matches, setMatches] = useState(() => {
    if (typeof window === "undefined") return false;
    return window.matchMedia(query).matches;
  });

  useEffect(() => {
    const m = window.matchMedia(query);
    const handler = (e: MediaQueryListEvent) => setMatches(e.matches);
    setMatches(m.matches);
    m.addEventListener("change", handler);
    return () => m.removeEventListener("change", handler);
  }, [query]);

  return matches;
}

/** Breakpoint for mobile-first: treat as mobile (single column, bottom sheet, etc.) */
export const MOBILE_BREAKPOINT = 768;

export function useIsMobile(): boolean {
  return useMediaQuery(`(max-width: ${MOBILE_BREAKPOINT}px)`);
}
```

### client/src/index.css

```css
* {
  box-sizing: border-box;
}
html, body, #root {
  height: 100%;
  min-height: 100dvh;
  min-height: -webkit-fill-available;
  margin: 0;
  font-family: system-ui, -apple-system, BlinkMacSystemFont, sans-serif;
  background: var(--wb-bg);
  color: var(--wb-text);
  -webkit-tap-highlight-color: transparent;
  touch-action: manipulation;
}
/* Prevent overscroll bounce on iOS when not needed */
body {
  overscroll-behavior-y: contain;
}

/* Light mode (default) */
:root {
  --wb-bg: #fff;
  --wb-bg-elevated: #f5f5f5;
  --wb-bg-preview: #fafafa;
  --wb-canvas-bg: #fff;
  --wb-chat-bg: rgba(255, 255, 255, 0.95);
  --wb-border: #e0e0e0;
  --wb-text: #1a1a1a;
  --wb-text-muted: #666;
  --wb-text-muted-soft: #999;
  --wb-bubble-user: #e3f2fd;
  --wb-bubble-assistant: #f5f5f5;
  --wb-input-bg: #fff;
  --wb-input-border: #ccc;
  --wb-btn-primary-bg: #1976d2;
  --wb-btn-primary-color: #fff;
  --wb-error-bg: #ffebee;
  --wb-error-text: #c62828;
}

/* Hide scrollbar while keeping scroll */
.hide-scrollbar {
  scrollbar-width: none;
  -ms-overflow-style: none;
}
.hide-scrollbar::-webkit-scrollbar {
  display: none;
}

/* Dark mode – follow system */
@media (prefers-color-scheme: dark) {
  :root {
    --wb-bg: #1a1a1a;
    --wb-bg-elevated: #2d2d2d;
    --wb-bg-preview: #121212;
    --wb-canvas-bg: #1a1a1a;
    --wb-chat-bg: rgba(26, 26, 26, 0.95);
    --wb-border: #404040;
    --wb-text: #e8e8e8;
    --wb-text-muted: #b0b0b0;
    --wb-text-muted-soft: #808080;
    --wb-bubble-user: #1e3a5f;
    --wb-bubble-assistant: #2d2d2d;
    --wb-input-bg: #2d2d2d;
    --wb-input-border: #505050;
    --wb-btn-primary-bg: #1976d2;
    --wb-btn-primary-color: #fff;
    --wb-error-bg: #3d2020;
    --wb-error-text: #ef9a9a;
  }
}
```

### client/src/main.tsx

```typescript
import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import App from "./App";
import "./index.css";

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <App />
  </StrictMode>
);
```

### client/src/render.ts

```typescript
/**
 * Client-side rendering using declare-render browser engine.
 */
import { Renderer, type RenderData } from "declare-render/browser";

/**
 * Render RenderData to a data URL (for img src display).
 */
export async function renderToDataUrl(schema: RenderData): Promise<string> {
  const renderer = new Renderer(schema);
  const blob = (await renderer.draw()) as Blob;
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = () => resolve(reader.result as string);
    reader.onerror = reject;
    reader.readAsDataURL(blob);
  });
}
```

### client/src/utils/chatSchema.ts

```typescript
import type {
  RenderData,
  TextRenderData,
  ContainerRenderData,
  ShapeRenderData,
} from "declare-render/browser";
import type { ChatMessage } from "../api";

/** Layout constants for chat UI. Used for overlay positioning. */
export const HEADER_HEIGHT = 44;
export const PADDING = 10;
export const GAP = 10;
export const INPUT_ROW_HEIGHT = 36;
export const ATTACH_BUTTON_WIDTH = 72;
export const SEND_BUTTON_WIDTH = 52;

/** Read a CSS variable value from the document (theme token). */
export function getTokenValue(token: string): string {
  if (typeof document === "undefined") return "#000";
  const value = getComputedStyle(document.documentElement)
    .getPropertyValue(token)
    .trim();
  return value || "#000";
}

export function getThemeColors(): {
  bubbleUser: string;
  bubbleAssistant: string;
  text: string;
  inputBg: string;
  inputBorder: string;
  btnPrimaryBg: string;
  btnPrimaryColor: string;
  textMuted: string;
} {
  return {
    bubbleUser: getTokenValue("--wb-bubble-user"),
    bubbleAssistant: getTokenValue("--wb-bubble-assistant"),
    text: getTokenValue("--wb-text"),
    inputBg: getTokenValue("--wb-input-bg"),
    inputBorder: getTokenValue("--wb-input-border"),
    btnPrimaryBg: getTokenValue("--wb-btn-primary-bg"),
    btnPrimaryColor: getTokenValue("--wb-btn-primary-color"),
    textMuted: getTokenValue("--wb-text-muted"),
  };
}

/**
 * Build a RenderData schema for the full chat UI (header, messages, input area).
 * Used by declare-render to layout and draw the entire chat canvas.
 */
export function buildChatSchema(
  messages: ChatMessage[],
  width: number,
  height: number,
  colors: ReturnType<typeof getThemeColors>
): RenderData {
  const displayMessages = messages.filter((m) => !m.hidden);
  const contentWidth = Math.max(1, width - PADDING * 2);
  const messagesHeight = Math.max(
    120,
    displayMessages.length * 60 + GAP * Math.max(0, displayMessages.length - 1)
  );
  // Header background and title
  const headerBg: ShapeRenderData = {
    id: "header-bg",
    type: "shape",
    x: 0,
    y: 0,
    shapes: [
      {
        type: "fillRect",
        x: 0,
        y: 0,
        width,
        height: HEADER_HEIGHT,
        style: { fillStyle: colors.inputBg },
      },
    ],
  };

  const headerLayer: TextRenderData = {
    id: "chat-header",
    type: "text",
    x: PADDING,
    y: (HEADER_HEIGHT - 20) / 2,
    width: width - PADDING * 2,
    height: 20,
    content: "Chat",
    style: {
      fontName: "sans-serif",
      fontSize: 16,
      color: colors.text,
      fontWeight: "600",
      verticalGap: 4,
    },
  };

  // Message layers
  const messageLayers: TextRenderData[] = displayMessages.map((m, i) => {
    const isUser = m.role === "user";
    const backgroundColor = isUser ? colors.bubbleUser : colors.bubbleAssistant;
    return {
      id: `msg-${i}`,
      type: "text",
      x: PADDING,
      y: undefined as unknown as number,
      width: contentWidth,
      height: 40,
      content: m.content || (m.agent ? "" : " "),
      style: {
        fontName: "sans-serif",
        fontSize: 14,
        color: colors.text,
        backgroundColor,
        padding: 8,
        radius: 8,
        verticalGap: 6,
      },
    };
  });

  // Empty state when no messages
  const emptyStateLayer: TextRenderData | null =
    displayMessages.length === 0
      ? {
          id: "empty-state",
          type: "text",
          x: PADDING,
          y: 0,
          width: contentWidth,
          height: 40,
          content: "Send a message to create or edit a canvas. You can attach images as materials.",
          style: {
            fontName: "sans-serif",
            fontSize: 14,
            color: colors.textMuted,
            verticalGap: 6,
          },
        }
      : null;

  const messagesContainerLayers = emptyStateLayer
    ? [emptyStateLayer, ...messageLayers]
    : messageLayers;

  // Messages container
  const messagesContainer: ContainerRenderData = {
    id: "chat-messages",
    type: "container",
    x: 0,
    y: HEADER_HEIGHT + PADDING,
    width,
    height: messagesHeight,
    direction: "column",
    gap: GAP,
    layers: messagesContainerLayers,
  };

  const totalHeight = HEADER_HEIGHT + PADDING + messagesHeight + PADDING;

  const rootContainer: ContainerRenderData = {
    id: "chat-root",
    type: "container",
    x: 0,
    y: 0,
    width,
    height: totalHeight,
    direction: "column",
    layers: [
      headerBg,
      headerLayer,
      messagesContainer,
    ],
  };

  return {
    id: "chat",
    width,
    height: Math.max(height, totalHeight),
    layers: [rootContainer],
  };
}
```

### client/src/utils/schemaPath.ts

```typescript
import type {
  RenderData,
  ChildRenderers,
  ImgRenderData,
  TextRenderData,
  ContainerRenderData,
  ShapeRenderData,
} from "declare-render/browser";

export type Layer =
  | ImgRenderData
  | TextRenderData
  | ContainerRenderData
  | ShapeRenderData;

/**
 * Get the layers array at a given path.
 * path=[] returns schema.layers.
 * path=[0] returns schema.layers[0].layers (if container), etc.
 */
export function getLayersAtPath(
  schema: RenderData,
  path: number[]
): ChildRenderers | null {
  if (path.length === 0) return schema.layers;
  let current: ChildRenderers = schema.layers;
  for (let i = 0; i < path.length; i++) {
    const idx = path[i];
    const layer = current[idx];
    if (!layer) return null;
    if (layer.type !== "container") return null;
    current = layer.layers;
  }
  return current;
}

/**
 * Get a layer by path. path=[0] means schema.layers[0].
 * path=[0, 1] means schema.layers[0].layers[1] (when layers[0] is container).
 */
export function getLayerByPath(
  schema: RenderData,
  path: number[]
): Layer | null {
  if (path.length === 0) return null;
  const parentPath = path.slice(0, -1);
  const lastIdx = path[path.length - 1];
  const layers = getLayersAtPath(schema, parentPath);
  if (!layers || lastIdx < 0 || lastIdx >= layers.length) return null;
  return layers[lastIdx];
}

/**
 * Immutably update a layer at path.
 */
export function updateLayerByPath(
  schema: RenderData,
  path: number[],
  updater: (layer: Layer) => Layer
): RenderData {
  if (path.length === 0) return schema;

  const updateLayers = (
    layers: ChildRenderers,
    depth: number
  ): ChildRenderers => {
    const idx = path[depth];
    if (depth === path.length - 1) {
      const layer = layers[idx];
      if (!layer) return layers;
      const next = [...layers];
      next[idx] = updater(layer);
      return next;
    }
    const layer = layers[idx];
    if (!layer || layer.type !== "container") return layers;
    const next = [...layers];
    next[idx] = {
      ...layer,
      layers: updateLayers(layer.layers, depth + 1),
    };
    return next;
  };

  return {
    ...schema,
    layers: updateLayers(schema.layers, 0),
  };
}

/**
 * Update root schema (canvas dimensions, etc).
 */
export function updateSchema(
  schema: RenderData,
  updater: (s: RenderData) => Partial<RenderData>
): RenderData {
  return { ...schema, ...updater(schema) };
}

/**
 * Set the layers array at a parent path (immutable). parentPath=[] means root schema.layers.
 */
function setLayersAtPath(
  schema: RenderData,
  parentPath: number[],
  newLayers: ChildRenderers
): RenderData {
  if (parentPath.length === 0) {
    return { ...schema, layers: newLayers };
  }
  const update = (
    layers: ChildRenderers,
    pathIdx: number[]
  ): ChildRenderers => {
    if (pathIdx.length === 1) {
      const i = pathIdx[0];
      const l = layers[i];
      if (!l || l.type !== "container") return layers;
      return layers.map((lay, j) => {
        if (j !== i) return lay;
        const container = lay as ContainerRenderData;
        return { ...container, layers: newLayers };
      });
    }
    const i = pathIdx[0];
    const l = layers[i];
    if (!l || l.type !== "container") return layers;
    return layers.map((lay, j) => {
      if (j !== i) return lay;
      const container = lay as ContainerRenderData;
      return { ...container, layers: update(container.layers, pathIdx.slice(1)) };
    });
  };
  return { ...schema, layers: update(schema.layers, parentPath) };
}

/**
 * Move a layer by delta in its sibling order. Clamps to [0, length-1].
 * Returns new schema.
 */
export function moveLayerByPath(
  schema: RenderData,
  path: number[],
  delta: number
): RenderData {
  if (path.length === 0) return schema;
  const parentPath = path.slice(0, -1);
  const idx = path[path.length - 1];
  const layers = getLayersAtPath(schema, parentPath);
  if (!layers || idx < 0 || idx >= layers.length) return schema;
  const newIdx = Math.max(0, Math.min(layers.length - 1, idx + delta));
  if (newIdx === idx) return schema;
  const newLayers = [...layers];
  const a = newLayers[idx];
  const b = newLayers[newIdx];
  newLayers[idx] = b;
  newLayers[newIdx] = a;
  return setLayersAtPath(schema, parentPath, newLayers);
}

/**
 * Remove the layer at path. Returns new schema.
 */
export function deleteLayerByPath(
  schema: RenderData,
  path: number[]
): RenderData {
  if (path.length === 0) return schema;
  const parentPath = path.slice(0, -1);
  const idx = path[path.length - 1];
  const layers = getLayersAtPath(schema, parentPath);
  if (!layers || idx < 0 || idx >= layers.length) return schema;
  const newLayers = layers.filter((_, i) => i !== idx);
  return setLayersAtPath(schema, parentPath, newLayers);
}
```

### client/src/vite-env.d.ts

```typescript
/// <reference types="vite/client" />
```

### client/tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "useDefineForClassFields": true,
    "lib": ["ES2020", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "skipLibCheck": true,
    "moduleResolution": "bundler",
    "allowImportingTsExtensions": true,
    "isolatedModules": true,
    "moduleDetection": "force",
    "noEmit": true,
    "jsx": "react-jsx",
    "strict": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "noFallthroughCasesInSwitch": true,
    "baseUrl": ".",
    "paths": {
      "declare-render": ["../../declare-renderer/src/index.ts"],
      "declare-render/*": ["../../declare-renderer/src/*"]
    }
  },
  "include": ["src"]
}
```

### client/vite.config.ts

```typescript
import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import path from "path";
import { fileURLToPath } from "url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));

export default defineConfig({
  plugins: [react()],
  resolve: {
    alias: {
      "declare-render/browser": path.resolve(__dirname, "../../declare-renderer/src/browser.ts"),
    },
  },
  server: {
    port: 5173,
    proxy: {
      "/api": {
        target: "http://localhost:3001",
        changeOrigin: true,
      },
      "/picui-free": {
        target: "https://free.picui.cn",
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/picui-free/, ""),
      },
      "/picui-cn": {
        target: "https://picui.cn",
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/picui-cn/, ""),
      },
    },
  },
});
```

### package.json

```json
{
  "name": "workbench",
  "version": "1.0.0",
  "private": true,
  "scripts": {
    "dev": "concurrently \"pnpm run dev:server\" \"pnpm run dev:client\"",
    "dev:server": "cd server && pnpm dev",
    "dev:client": "cd client && pnpm dev",
    "install:all": "pnpm install && cd server && pnpm install && cd ../client && pnpm install",
    "publish:clawhub": "clawhub publish \"$(pwd)\" --slug materials-workbench --name \"Materials Workbench\" --version 1.0.0 --tags latest"
  },
  "devDependencies": {
    "concurrently": "^9.1.0"
  }
}
```

### server/package.json

```json
{
  "name": "workbench-server",
  "version": "1.0.0",
  "private": true,
  "type": "module",
  "scripts": {
    "dev": "tsx watch src/index.ts",
    "build": "tsc",
    "start": "node dist/index.js"
  },
  "dependencies": {
    "canvas": "^3.2.1",
    "cors": "^2.8.6",
    "declare-render": "^1.1.5",
    "dotenv": "^16.6.1",
    "express": "^4.22.1",
    "materials-agents": "file:../../materials-agents",
    "openai": "^4.104.0"
  },
  "devDependencies": {
    "@types/cors": "^2.8.19",
    "@types/express": "^4.17.25",
    "@types/node": "^20.19.31",
    "tsx": "^4.21.0",
    "typescript": "^5.9.3"
  }
}
```

### server/pnpm-workspace.yaml

```yaml
onlyBuiltDependencies:
  - canvas
```

### server/src/config.ts

```typescript
/**
 * Central config from environment.
 * Load dotenv in the app entry (e.g. index.ts) before importing modules that use config.
 */

function env(key: string): string | undefined {
  return process.env[key];
}

function envNum(key: string, defaultVal: number): number {
  const raw = process.env[key];
  if (raw === undefined || raw === "") return defaultVal;
  const n = parseInt(raw, 10);
  return Number.isNaN(n) ? defaultVal : n;
}

/** Server port. */
export const port = envNum("PORT", 3001);

/** OpenAI: API key, optional base URL, model name. */
export const openai = {
  get apiKey(): string | undefined {
    return env("OPENAI_API_KEY");
  },
  get baseURL(): string | undefined {
    return env("OPENAI_BASE_URL");
  },
  get model(): string {
    return env("OPENAI_MODEL") ?? "gpt-4o";
  },
} as const;

/** PICUI image hosting: token for uploads (from https://picui.cn personal center). */
export const picui = {
  get token(): string | undefined {
    return env("PICUI_TOKEN");
  },
  get baseURL(): string {
    return "https://picui.cn/api/v1";
  },
} as const;

/** Agent names for getMaxTokens(); env keys are AGENT_<NAME>_MAX_TOKENS (e.g. AGENT_ORCHESTRATOR_MAX_TOKENS). */
export const AgentName = {
  Canvas: "canvas",
  Design: "design",
  Orchestrator: "orchestrator",
  Verification: "verification",
} as const;

export type AgentName = (typeof AgentName)[keyof typeof AgentName];

/**
 * Agent max_tokens: optional cap per agent or globally.
 * - AGENT_MAX_TOKENS: global default (unset = unlimited).
 * - AGENT_<NAME>_MAX_TOKENS: per-agent override (e.g. AGENT_ORCHESTRATOR_MAX_TOKENS).
 */
export function getMaxTokens(agent?: AgentName | string): number | undefined {
  const agentKey =
    agent && agent.length > 0
      ? `AGENT_${agent.toUpperCase()}_MAX_TOKENS`
      : null;
  const raw =
    (agentKey != null && process.env[agentKey]) || process.env.AGENT_MAX_TOKENS;
  if (raw === undefined || raw === "") return undefined;
  const n = parseInt(raw, 10);
  if (Number.isNaN(n) || n <= 0) return undefined;
  return n;
}
```

### server/src/index.ts

```typescript
import dotenv from "dotenv";
import { fileURLToPath } from "url";
import { dirname, resolve } from "path";
import express from "express";

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);
// Resolve .env relative to server directory (one level up from src)
const envPath = resolve(__dirname, "..", ".env");
const result = dotenv.config({ path: envPath });
if (result.error) {
  console.warn(`Warning: Could not load .env from ${envPath}:`, result.error.message);
} else {
  console.log(`Loaded env from: ${envPath}`);
}
import cors from "cors";
import { port } from "./config.js";
import chatRoutes from "./routes/chat.js";

const app = express();
app.use(cors());
app.use(express.json({ limit: "20mb" }));

app.use("/api/chat", chatRoutes);

app.listen(port, () => {
  console.log(`Server running at http://localhost:${port}`);
});
```

### server/src/picui.ts

```typescript
/**
 * Upload image data (base64 or data URL) to PICUI and return the public URL.
 * Used when the server receives images in chat messages.
 */
import { picui } from "./config.js";

/**
 * Convert a data URL or raw base64 to Buffer and mime type.
 */
function parseImageData(value: string): { buffer: Buffer; mime: string } | null {
  const dataUrlMatch = value.match(/^data:([^;]+);base64,(.+)$/);
  if (dataUrlMatch) {
    return {
      buffer: Buffer.from(dataUrlMatch[2], "base64"),
      mime: dataUrlMatch[1],
    };
  }
  // Raw base64 (legacy)
  if (/^[A-Za-z0-9+/=]+$/.test(value)) {
    return {
      buffer: Buffer.from(value, "base64"),
      mime: "image/png",
    };
  }
  return null;
}

export async function uploadDataUrlToPicui(dataUrl: string): Promise<string> {
  const token = picui.token;
  if (!token) {
    throw new Error("PICUI_TOKEN is not set. Add it to server/.env from https://picui.cn");
  }

  const parsed = parseImageData(dataUrl);
  if (!parsed) {
    throw new Error("Invalid image data: expected data URL (data:mime;base64,...) or base64 string");
  }

  const { buffer, mime } = parsed;
  const formData = new FormData();
  const blob = new Blob([new Uint8Array(buffer)], { type: mime });
  formData.append("file", blob, "image.png");

  const picuiRes = await fetch(`${picui.baseURL}/upload`, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${token}`,
      Accept: "application/json",
    },
    body: formData,
  });

  const json = (await picuiRes.json()) as {
    status?: boolean;
    message?: string;
    data?: { links?: { url?: string } };
  };

  if (!picuiRes.ok) {
    throw new Error(json.message ?? `PICUI upload failed: ${picuiRes.statusText}`);
  }

  const url = json.data?.links?.url;
  if (!url) {
    throw new Error("PICUI did not return image URL");
  }

  return url;
}

/**
 * Upload a buffer (e.g. rendered PNG) to PICUI and return the public URL.
 */
export async function uploadBufferToPicui(
  buffer: Buffer,
  mime = "image/png",
): Promise<string> {
  const token = picui.token;
  if (!token) {
    throw new Error("PICUI_TOKEN is not set. Add it to server/.env from https://picui.cn");
  }

  const formData = new FormData();
  const blob = new Blob([new Uint8Array(buffer)], { type: mime });
  formData.append("file", blob, "image.png");

  const picuiRes = await fetch(`${picui.baseURL}/upload`, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${token}`,
      Accept: "application/json",
    },
    body: formData,
  });

  const json = (await picuiRes.json()) as {
    status?: boolean;
    message?: string;
    data?: { links?: { url?: string } };
  };

  if (!picuiRes.ok) {
    throw new Error(json.message ?? `PICUI upload failed: ${picuiRes.statusText}`);
  }

  const url = json.data?.links?.url;
  if (!url) {
    throw new Error("PICUI did not return image URL");
  }

  return url;
}

/**
 * Check if the image value needs upload to PICUI (base64 or data URL).
 * http(s) URLs are already hosted and can be used as-is.
 */
export function needsPicuiUpload(value: string): boolean {
  return (
    !value.startsWith("http://") &&
    !value.startsWith("https://")
  );
}
```

### server/src/routes/chat.ts

```typescript
import { Router, type Request, type Response } from "express";
import { chat, type ChatMessage, type StreamEvent } from "materials-agents";
import { openai, getMaxTokens } from "../config.js";
import {
  uploadDataUrlToPicui,
  needsPicuiUpload,
} from "../picui.js";

const router = Router();

interface ChatRequestBody {
  messages: Array<{
    role: "user" | "assistant";
    content?: string;
    image?: string;
  }>;
  /** Current canvas JSON so every AI call (orchestrator, canvas) has context. */
  currentRenderData?: unknown;
}

router.post("/", async (req: Request, res: Response) => {
  const apiKey = openai.apiKey;
  if (!apiKey) {
    res.status(500).json({ error: "OPENAI_API_KEY is not set" });
    return;
  }
  const body = req.body as ChatRequestBody;
  const messages = body?.messages;
  if (!Array.isArray(messages)) {
    res.status(400).json({ error: "messages array is required" });
    return;
  }

  // Upload base64/data URL images to PICUI on the server; keep http(s) URLs as-is
  const normalized: ChatMessage[] = await Promise.all(
    messages.map(async (m) => {
      let image = m.image;
      if (image && needsPicuiUpload(image)) {
        try {
          image = await uploadDataUrlToPicui(image);
        } catch (err) {
          const msg = err instanceof Error ? err.message : "Image upload failed";
          throw new Error(msg);
        }
      }
      return {
        role: m.role,
        content: m.content,
        image,
      };
    }),
  );
  const currentRenderData = body?.currentRenderData;

  // ── SSE streaming response ──
  res.writeHead(200, {
    "Content-Type": "text/event-stream",
    "Cache-Control": "no-cache",
    Connection: "keep-alive",
    "X-Accel-Buffering": "no",
  });
  res.flushHeaders();

  const sendEvent = (event: StreamEvent) => {
    res.write(`data: ${JSON.stringify(event)}\n\n`);
    // Flush immediately so the client receives each token without buffering delay.
    if (typeof (res as any).flush === "function") {
      (res as any).flush();
    }
  };

  try {
    await chat(apiKey, normalized, currentRenderData, sendEvent, {
      baseURL: openai.baseURL,
      model: openai.model,
      getMaxTokens: (agent) => getMaxTokens(agent),
    });
  } catch (err) {
    const message = err instanceof Error ? err.message : "Chat failed";
    // Error event is already emitted by chat(), but send one more to be safe
    sendEvent({ type: "error", message });
  } finally {
    res.end();
  }
});

export default router;
```

### server/tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "outDir": "dist",
    "rootDir": "src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "allowImportingTsExtensions": true,
    "noEmit": true
  },
  "include": ["src/**/*"]
}
```

