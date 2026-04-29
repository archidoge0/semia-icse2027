---
name: compaction-ui
description: Manual memory compaction button with context gauge for OpenClaw Control UI. Adds a circular progress ring showing context window utilization (tokens used vs available), a click-to-compact action that triggers LLM-based summarization, a modal with animated progress phases, token before/after reporting, compaction divider lines in chat history, and NO_REPLY/HEARTBEAT_OK message filtering. Use when adding or upgrading manual compaction controls in the OpenClaw web dashboard.
---

# Compaction UI

Adds a manual compaction button with context utilization gauge to the OpenClaw Control UI chat toolbar.

## Components

### 1. Context Gauge Button (`app-render.helpers.ts`)

A circular SVG progress ring that doubles as the compact trigger.

- **Placement:** After session selector dropdown in `renderChatControls()`
- **Data source:** `sessionsResult.sessions[].totalTokens` and `contextTokens` from session rows
- **Colors:** Green (<60%), Yellow (60-85%), Red (≥85%)
- **Disabled:** When utilization <20% or during active compaction
- **Tooltip:** Shows "Context: XK / YK tokens (Z%)"

On click, calls `sessions.compact` RPC and shows a modal overlay with animated progress phases:
1. "Preparing compaction…"
2. "Reading session history…"
3. "Summarizing conversation…"
4. "Compacting context window…"
5. "✅ Compaction Complete — XK → YK tokens" (holds 2s, then auto-closes and refreshes chat)

See `references/context-gauge-ui.diff.md` for the full `renderContextGauge()` implementation.

### 2. LLM-Based `sessions.compact` RPC (`sessions.ts`)

Replaces the original line-trimming RPC with real LLM summarization via `compactEmbeddedPiSession()`.

**Flow:**
1. Resolve session entry, agent ID, model/provider from config
2. Abort any active agent run on the session
3. Call `compactEmbeddedPiSession()` with `trigger: "manual"`
4. Update session store with new token counts and increment `compactionCount`
5. Return `{ ok, compacted, tokensBefore, tokensAfter, reason }`

See `references/sessions-compact-rpc.diff.md` for the full diff.

### 3. Chat History Filters (`chat.ts`)

- **NO_REPLY/HEARTBEAT_OK filtering:** Skip assistant messages where full text content is exactly `NO_REPLY` or `HEARTBEAT_OK` in `buildChatItems()`
- **Compaction divider:** Detects `raw.__openclaw.kind === "compaction"` on message objects and renders a labeled divider line

See `references/chat-filters.diff.md` for the diff.

### 4. Compaction Marker in JSONL

The pi-agent compaction engine writes `type: "compaction"` entries to session JSONL files. The `readSessionMessages()` function in `session-utils.fs.ts` converts these to synthetic messages with `__openclaw: { kind: "compaction" }` for the UI to detect.

## Installation

Apply the three patches in `references/` against the OpenClaw source tree:

```bash
cd /path/to/openclaw
git apply skills/compaction-ui/references/sessions-compact-rpc.diff.md
git apply skills/compaction-ui/references/context-gauge-ui.diff.md
git apply skills/compaction-ui/references/chat-filters.diff.md
npm run build
```

Then restart the gateway.

## Key Architecture Notes

- The gauge reads token data from `GatewaySessionRow.totalTokens` and `contextTokens` fields, populated by the session store after each agent turn
- `compactEmbeddedPiSession` requires live LLM access (resolves model/provider/apiKey from config) — compaction takes 10-30s
- The modal uses `position:fixed` overlay with `backdrop-filter:blur(3px)` and a CSS keyframe animation for the progress bar
- After compaction, chat refresh is deferred until after the 2s "complete" display to prevent the modal from being wiped by re-render

## [Additional Markdown]

### references/chat-filters.diff.md

diff --git a/ui/src/ui/views/chat.ts b/ui/src/ui/views/chat.ts
index 1ef922452..61528b488 100644
--- a/ui/src/ui/views/chat.ts
+++ b/ui/src/ui/views/chat.ts
@@ -508,6 +508,18 @@ function buildChatItems(props: ChatProps): Array<ChatItem | MessageGroup> {
       continue;
     }
 
+    // Hide NO_REPLY / silent reply messages from the chat display
+    if (normalized.role === "assistant") {
+      const fullText = normalized.content
+        .filter((c) => c.type === "text" && c.text)
+        .map((c) => c.text!.trim())
+        .join("")
+        .trim();
+      if (fullText === "NO_REPLY" || fullText === "HEARTBEAT_OK") {
+        continue;
+      }
+    }
+
     items.push({
       kind: "message",
       key: messageKey(msg, i),

### references/context-gauge-ui.diff.md

diff --git a/ui/src/ui/app-render.helpers.ts b/ui/src/ui/app-render.helpers.ts
index 36aa91524..b12bcdd75 100644
--- a/ui/src/ui/app-render.helpers.ts
+++ b/ui/src/ui/app-render.helpers.ts
@@ -84,6 +84,183 @@ export function renderTab(state: AppViewState, tab: Tab) {
   `;
 }
 
+/**
+ * Renders a context window utilization gauge with a compact button.
+ * Shows a small circular progress ring indicating how full the context is,
+ * plus a click-to-compact action.
+ */
+function renderContextGauge(state: AppViewState) {
+  // Find the current session row to get token info
+  const currentRow = (state.sessionsResult?.sessions ?? []).find(
+    (s) => s.key === state.sessionKey,
+  );
+  const totalTokens = currentRow?.totalTokens ?? 0;
+  const contextWindow = currentRow?.contextTokens ?? (state as unknown as OpenClawApp).contextWindow ?? 200000;
+
+  if (!totalTokens || !contextWindow) {
+    return nothing;
+  }
+
+  const pct = Math.min(100, Math.round((totalTokens / contextWindow) * 100));
+  const radius = 9;
+  const circumference = 2 * Math.PI * radius;
+  const dashOffset = circumference - (pct / 100) * circumference;
+
+  // Color based on utilization
+  const color =
+    pct >= 85 ? "var(--clr-danger, #ef4444)" :
+    pct >= 60 ? "var(--clr-warning, #f59e0b)" :
+    "var(--clr-success, #22c55e)";
+
+  const compactState = ((state as unknown as Record<string, unknown>).__compactState ?? {}) as {
+    active?: boolean;
+    phase?: string;
+    error?: string;
+    result?: { compacted?: boolean; tokensBefore?: number; tokensAfter?: number; reason?: string };
+  };
+
+  const handleCompact = () => {
+    if (compactState.active || !state.connected) return;
+    const app = state as unknown as OpenClawApp;
+    const s = state as unknown as Record<string, unknown>;
+    s.__compactState = { active: true, phase: "starting" };
+    app.requestUpdate();
+
+    // Animate phases for user feedback
+    const phases = [
+      { phase: "reading", delay: 400 },
+      { phase: "summarizing", delay: 1200 },
+      { phase: "compacting", delay: 800 },
+    ];
+    let phaseIdx = 0;
+    const advancePhase = () => {
+      if (phaseIdx < phases.length && (s.__compactState as Record<string, unknown>)?.active) {
+        (s.__compactState as Record<string, unknown>).phase = phases[phaseIdx].phase;
+        app.requestUpdate();
+        phaseIdx++;
+        if (phaseIdx < phases.length) {
+          setTimeout(advancePhase, phases[phaseIdx - 1].delay);
+        }
+      }
+    };
+    setTimeout(advancePhase, 300);
+
+    app.client?.request<{ ok: boolean; compacted: boolean; kept?: number; reason?: string }>(
+      "sessions.compact",
+      { key: state.sessionKey },
+    ).then((result) => {
+      s.__compactState = { active: true, phase: "complete", result: result ?? { compacted: false } };
+      app.requestUpdate();
+      // Hold "Compaction Complete" for 2s, then close and refresh
+      setTimeout(() => {
+        s.__compactState = {};
+        app.requestUpdate();
+        if (result?.compacted) {
+          void refreshChat(state as unknown as Parameters<typeof refreshChat>[0], {
+            scheduleScroll: false,
+          });
+        }
+      }, 2000);
+    }).catch((err: unknown) => {
+      s.__compactState = { active: false, phase: "error", error: String(err) };
+      app.requestUpdate();
+      setTimeout(() => {
+        s.__compactState = {};
+        app.requestUpdate();
+      }, 4000);
+    });
+  };
+
+  const tokensK = totalTokens >= 1000 ? `${Math.round(totalTokens / 1000)}K` : String(totalTokens);
+  const ctxK = contextWindow >= 1000 ? `${Math.round(contextWindow / 1000)}K` : String(contextWindow);
+  const tooltip = `Context: ${tokensK} / ${ctxK} tokens (${pct}%)${pct >= 60 ? " — Click to compact" : ""}`;
+
+  const phaseLabels: Record<string, string> = {
+    starting: "Preparing compaction…",
+    reading: "Reading session history…",
+    summarizing: "Summarizing conversation…",
+    compacting: "Compacting context window…",
+    complete: compactState.result?.compacted
+      ? `✅ Compaction Complete${compactState.result.tokensBefore && compactState.result.tokensAfter ? ` — ${Math.round(compactState.result.tokensBefore / 1000)}K → ${Math.round(compactState.result.tokensAfter / 1000)}K tokens` : ""}`
+      : `ℹ️ ${compactState.result?.reason ?? "Nothing to compact."}`,
+    error: `❌ ${compactState.error ?? "Compaction failed."}`,
+  };
+  const phaseLabel = phaseLabels[compactState.phase ?? ""] ?? "";
+  const isWorking = compactState.active && compactState.phase !== "complete" && compactState.phase !== "error";
+
+  const gaugeRing = html`
+    <svg width="18" height="18" viewBox="0 0 24 24" style="transform:rotate(-90deg);">
+      <circle cx="12" cy="12" r="${radius}" fill="none" stroke="var(--clr-surface-3, #333)" stroke-width="3" />
+      <circle cx="12" cy="12" r="${radius}" fill="none" stroke="${color}" stroke-width="3"
+        stroke-dasharray="${circumference}" stroke-dashoffset="${dashOffset}" stroke-linecap="round"
+        style="transition: stroke-dashoffset 0.3s ease;" />
+    </svg>
+  `;
+
+  return html`
+    <button
+      class="btn btn--sm btn--icon"
+      title=${tooltip}
+      ?disabled=${compactState.active || !state.connected || pct < 20}
+      @click=${handleCompact}
+    >
+      ${gaugeRing}
+    </button>
+    ${compactState.phase ? html`
+      <div style="
+        position:fixed; inset:0; z-index:1000;
+        background:rgba(0,0,0,0.55); backdrop-filter:blur(3px);
+        display:flex; align-items:center; justify-content:center;
+      ">
+        <div style="
+          background:var(--bg-card, #1a1a2e);
+          border:1px solid var(--border, #333);
+          border-radius:12px;
+          padding:28px 36px;
+          min-width:360px; max-width:440px;
+          box-shadow:0 20px 60px rgba(0,0,0,0.5);
+          text-align:center;
+        ">
+          <div style="margin-bottom:16px;">
+            ${gaugeRing}
+          </div>
+          <div style="font-size:15px; font-weight:600; margin-bottom:6px; color:var(--text, #eee);">
+            Memory Compaction
+          </div>
+          <div style="font-size:13px; color:var(--text-muted, #999); margin-bottom:18px;">
+            ${phaseLabel}
+          </div>
+          ${isWorking ? html`
+            <div style="
+              height:4px; border-radius:2px;
+              background:var(--clr-surface-3, #333);
+              overflow:hidden;
+            ">
+              <div style="
+                height:100%; border-radius:2px;
+                background:${color};
+                animation:compactProgress 2s ease-in-out infinite;
+              "></div>
+            </div>
+            <style>
+              @keyframes compactProgress {
+                0% { width: 5%; margin-left: 0; }
+                50% { width: 60%; margin-left: 20%; }
+                100% { width: 5%; margin-left: 95%; }
+              }
+            </style>
+          ` : nothing}
+          ${compactState.phase === "complete" || compactState.phase === "error" ? html`
+            <div style="font-size:11px; color:var(--text-muted, #666); margin-top:12px;">
+              Closing automatically…
+            </div>
+          ` : nothing}
+        </div>
+      </div>
+    ` : nothing}
+  `;
+}
+
 export function renderChatControls(state: AppViewState) {
   const mainSessionKey = resolveMainSessionKey(state.hello, state.sessionsResult);
 
@@ -231,6 +408,7 @@ export function renderChatControls(state: AppViewState) {
           )}
         </select>
       </label>
+      ${renderContextGauge(state)}
       <button
         class="btn btn--sm btn--icon"
         ?disabled=${!state.connected}

### references/sessions-compact-rpc.diff.md

diff --git a/src/gateway/server-methods/sessions.ts b/src/gateway/server-methods/sessions.ts
index af072f494..8f14ec902 100644
--- a/src/gateway/server-methods/sessions.ts
+++ b/src/gateway/server-methods/sessions.ts
@@ -407,13 +407,7 @@ export const sessionsHandlers: GatewayRequestHandlers = {
       return;
     }
 
-    const maxLines =
-      typeof p.maxLines === "number" && Number.isFinite(p.maxLines)
-        ? Math.max(1, Math.floor(p.maxLines))
-        : 400;
-
     const { cfg, target, storePath } = resolveGatewaySessionTargetFromKey(key);
-    // Lock + read in a short critical section; transcript work happens outside.
     const compactTarget = await updateSessionStore(storePath, (store) => {
       const { entry, primaryKey } = migrateAndPruneSessionStoreKey({ cfg, key, store });
       return { entry, primaryKey };
@@ -421,80 +415,74 @@ export const sessionsHandlers: GatewayRequestHandlers = {
     const entry = compactTarget.entry;
     const sessionId = entry?.sessionId;
     if (!sessionId) {
-      respond(
-        true,
-        {
-          ok: true,
-          key: target.canonicalKey,
-          compacted: false,
-          reason: "no sessionId",
-        },
-        undefined,
-      );
-      return;
-    }
-
-    const filePath = resolveSessionTranscriptCandidates(
-      sessionId,
-      storePath,
-      entry?.sessionFile,
-      target.agentId,
-    ).find((candidate) => fs.existsSync(candidate));
-    if (!filePath) {
-      respond(
-        true,
-        {
-          ok: true,
-          key: target.canonicalKey,
-          compacted: false,
-          reason: "no transcript",
-        },
-        undefined,
-      );
+      respond(true, { ok: true, key: target.canonicalKey, compacted: false, reason: "no sessionId" }, undefined);
       return;
     }
 
-    const raw = fs.readFileSync(filePath, "utf-8");
-    const lines = raw.split(/\r?\n/).filter((l) => l.trim().length > 0);
-    if (lines.length <= maxLines) {
-      respond(
-        true,
-        {
-          ok: true,
-          key: target.canonicalKey,
-          compacted: false,
-          kept: lines.length,
-        },
-        undefined,
-      );
-      return;
+    // Use the real LLM-based compaction engine (same as /compact command)
+    const { compactEmbeddedPiSession } = await import("../../agents/pi-embedded.js");
+    const { isEmbeddedPiRunActive, abortEmbeddedPiRun: abortRun, waitForEmbeddedPiRunEnd: waitEnd } =
+      await import("../../agents/pi-embedded.js");
+    const { resolveSessionFilePath, resolveSessionFilePathOptions } = await import("../../config/sessions.js");
+    const { resolveSessionAgentId } = await import("../../routing/session-key.js");
+
+    // Abort any active run first
+    if (isEmbeddedPiRunActive(sessionId)) {
+      abortRun(sessionId);
+      await waitEnd(sessionId, 15_000);
     }
 
-    const archived = archiveFileOnDisk(filePath, "bak");
-    const keptLines = lines.slice(-maxLines);
-    fs.writeFileSync(filePath, `${keptLines.join("\n")}\n`, "utf-8");
+    const agentId = target.agentId || resolveSessionAgentId({ sessionKey: key, config: cfg });
+    const { provider, model } = resolveSessionModelRef(cfg, entry, agentId);
+    const sessionFile = resolveSessionFilePath(
+      sessionId,
+      entry,
+      resolveSessionFilePathOptions({ agentId, storePath }),
+    );
+    const workspaceDir = cfg.workspace?.dir || process.env.OPENCLAW_WORKSPACE || `${process.env.HOME}/.openclaw/workspace`;
 
-    await updateSessionStore(storePath, (store) => {
-      const entryKey = compactTarget.primaryKey;
-      const entryToUpdate = store[entryKey];
-      if (!entryToUpdate) {
-        return;
-      }
-      delete entryToUpdate.inputTokens;
-      delete entryToUpdate.outputTokens;
-      delete entryToUpdate.totalTokens;
-      delete entryToUpdate.totalTokensFresh;
-      entryToUpdate.updatedAt = Date.now();
+    const result = await compactEmbeddedPiSession({
+      sessionId,
+      sessionKey: key,
+      sessionFile,
+      workspaceDir,
+      config: cfg,
+      skillsSnapshot: entry?.skillsSnapshot,
+      provider,
+      model,
+      trigger: "manual",
+      senderIsOwner: true,
+      customInstructions: typeof p.instructions === "string" ? p.instructions : undefined,
     });
 
+    // Update token counts after compaction
+    if (result.ok && result.compacted) {
+      await updateSessionStore(storePath, (store) => {
+        const entryToUpdate = store[compactTarget.primaryKey];
+        if (!entryToUpdate) return;
+        if (result.result?.tokensAfter != null) {
+          entryToUpdate.totalTokens = result.result.tokensAfter;
+          entryToUpdate.totalTokensFresh = result.result.tokensAfter;
+        } else {
+          delete entryToUpdate.inputTokens;
+          delete entryToUpdate.outputTokens;
+          delete entryToUpdate.totalTokens;
+          delete entryToUpdate.totalTokensFresh;
+        }
+        entryToUpdate.compactionCount = (entryToUpdate.compactionCount ?? 0) + 1;
+        entryToUpdate.updatedAt = Date.now();
+      });
+    }
+
     respond(
       true,
       {
         ok: true,
         key: target.canonicalKey,
-        compacted: true,
-        archived,
-        kept: keptLines.length,
+        compacted: result.compacted ?? false,
+        tokensBefore: result.result?.tokensBefore,
+        tokensAfter: result.result?.tokensAfter,
+        reason: result.reason,
       },
       undefined,
     );


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "maverick-software",
  "slug": "compaction-ui-enhancements",
  "displayName": "Compaction UI Enhancements",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771915852253,
    "commit": "https://github.com/openclaw/skills/commit/c1e7f1f1a18044c0feaff7c881f73d4d67f59821"
  },
  "history": []
}
```

