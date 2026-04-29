---
name: unity-plugin
version: 1.6.1
description: Control Unity Editor via OpenClaw Unity Plugin. Use for Unity game development tasks including scene management, GameObject/Component manipulation, debugging, input simulation, and Play mode control. Triggers on Unity-related requests like inspecting scenes, creating objects, taking screenshots, testing gameplay, or controlling the Editor.
homepage: https://github.com/TomLeeLive/openclaw-unity-skill
author: Tom Jaejoon Lee
disableModelInvocation: true
---

# Unity Plugin Skill

Control Unity Editor through **~100 built-in tools**. Works in both Editor and Play mode.

## Connection Modes

### 1. OpenClaw Gateway (Remote)
For Telegram, Discord, and other OpenClaw channels:
- Auto-connects when Unity opens
- Configure in: Window → OpenClaw Plugin → Settings

### 2. MCP Bridge (Local)
For Claude Code, Cursor, and local AI tools:
- Start: Window → OpenClaw Plugin → MCP Bridge → Start
- Default port: 27182
- Add to Claude Code: `claude mcp add unity -- node <path>/MCP~/index.js`

## First-Time Setup

If `unity_execute` tool is not available, install the gateway extension:

```bash
# From skill directory
./scripts/install-extension.sh

# Restart gateway
openclaw gateway restart
```

The extension files are in `extension/` directory.

### What install-extension.sh Does

```bash
# 1. Copies extension files from skill to gateway
#    Source: <skill>/extension/
#    Destination: ~/.openclaw/extensions/unity/

# 2. Files installed:
#    - index.ts     # Extension entry point (HTTP handlers, tools)
#    - package.json # Extension metadata

# After installation, restart gateway to load the extension.
```

## 🔐 Security

이 스킬은 `disableModelInvocation: true`로 설정되어 있습니다.
- AI가 자동으로 도구를 호출하지 않음
- 사용자가 명시적으로 요청한 작업만 실행

설정 변경 방법은 [README.md](README.md)를 참조하세요.

## Quick Reference

### Core Tools

| Category | Key Tools |
|----------|-----------|
| **Scene** | `scene.getActive`, `scene.getData`, `scene.load`, `scene.open`, `scene.save` |
| **GameObject** | `gameobject.find`, `gameobject.getAll`, `gameobject.create`, `gameobject.destroy` |
| **Component** | `component.get`, `component.set`, `component.add`, `component.remove` |
| **Transform** | `transform.setPosition`, `transform.setRotation`, `transform.setScale` |
| **Debug** | `debug.hierarchy`, `debug.screenshot`, `console.getLogs` |
| **Input** | `input.clickUI`, `input.type`, `input.keyPress`, `input.mouseClick` |
| **Editor** | `editor.getState`, `editor.play`, `editor.stop`, `editor.refresh` |
| **Material** | `material.create`, `material.assign`, `material.modify`, `material.getInfo` |
| **Prefab** | `prefab.create`, `prefab.instantiate`, `prefab.open`, `prefab.save` |
| **Asset** | `asset.find`, `asset.copy`, `asset.move`, `asset.delete` |
| **Package** | `package.add`, `package.remove`, `package.list`, `package.search` |
| **Test** | `test.run`, `test.list`, `test.getResults` |

## Common Workflows

### 1. Scene Inspection

```
unity_execute: debug.hierarchy {depth: 2}
unity_execute: scene.getActive
```

### 2. Find & Modify Objects

```
unity_execute: gameobject.find {name: "Player"}
unity_execute: component.get {name: "Player", componentType: "Transform"}
unity_execute: transform.setPosition {name: "Player", x: 0, y: 5, z: 0}
```

### 3. UI Testing

```
unity_execute: input.clickUI {name: "PlayButton"}
unity_execute: input.type {text: "TestUser", elementName: "UsernameInput"}
unity_execute: debug.screenshot
```

### 4. Play Mode Control

```
unity_execute: editor.play              # Enter Play mode
unity_execute: editor.stop              # Exit Play mode
unity_execute: editor.getState          # Check current state
unity_execute: editor.pause             # Pause
unity_execute: editor.unpause           # Resume
```

### 5. Material Creation

```
unity_execute: material.create {name: "RedMetal", color: "#FF0000", metallic: 0.8}
unity_execute: material.assign {gameObjectName: "Player", materialPath: "Assets/Materials/RedMetal.mat"}
unity_execute: material.modify {path: "Assets/Materials/RedMetal.mat", metallic: 1.0, emission: "#FF4444"}
```

### 6. Prefab Workflow

```
unity_execute: prefab.create {gameObjectName: "Player", path: "Assets/Prefabs/Player.prefab"}
unity_execute: prefab.instantiate {prefabPath: "Assets/Prefabs/Player.prefab", x: 0, y: 1, z: 0}
unity_execute: prefab.open {path: "Assets/Prefabs/Player.prefab"}
unity_execute: prefab.save
unity_execute: prefab.close
```

### 7. Asset Management

```
unity_execute: asset.find {query: "Player", type: "Prefab"}
unity_execute: asset.copy {sourcePath: "Assets/Prefabs/Player.prefab", destPath: "Assets/Backup/Player.prefab"}
unity_execute: asset.move {sourcePath: "Assets/Old/Item.prefab", destPath: "Assets/New/Item.prefab"}
```

### 8. Package Management

```
unity_execute: package.list
unity_execute: package.search {query: "TextMeshPro"}
unity_execute: package.add {packageName: "com.unity.textmeshpro"}
unity_execute: package.add {gitUrl: "https://github.com/example/package.git"}
```

### 9. Test Running

```
unity_execute: test.list {testMode: "EditMode"}
unity_execute: test.run {testMode: "EditMode", filter: "PlayerTests"}
unity_execute: test.getResults
```

### 10. Script Execution (Enhanced)

```
# Debug logging
unity_execute: script.execute {code: "Debug.Log('Hello')"}

# Time manipulation
unity_execute: script.execute {code: "Time.timeScale = 0.5"}

# PlayerPrefs
unity_execute: script.execute {code: "PlayerPrefs.SetInt('score', 100)"}

# Reflection-based method calls
unity_execute: script.execute {code: "MyClass.MyMethod()"}
unity_execute: script.execute {code: "MyClass.MyStaticMethod('param1', 123)"}
```

## Tool Categories (~100 tools)

### Console (3 tools)
- `console.getLogs` - Get logs with optional type filter (Log/Warning/Error)
- `console.getErrors` - Get error/exception logs (with optional warnings)
- `console.clear` - Clear captured logs

### Scene (7 tools)
- `scene.list` - List scenes in build settings
- `scene.getActive` - Get active scene info
- `scene.getData` - Get full hierarchy data
- `scene.load` - Load scene by name (Play mode)
- `scene.open` - Open scene in Editor mode
- `scene.save` - Save active scene (Editor mode)
- `scene.saveAll` - Save all open scenes (Editor mode)

### GameObject (8 tools)
- `gameobject.find` - Find by name, tag, or component
- `gameobject.getAll` - Get all GameObjects with filtering
- `gameobject.create` - Create object or primitive (Cube, Sphere, etc.)
- `gameobject.destroy` - Destroy object
- `gameobject.delete` - Delete object (alias for destroy)
- `gameobject.getData` - Get detailed data
- `gameobject.setActive` - Enable/disable
- `gameobject.setParent` - Change hierarchy

### Transform (6 tools)
- `transform.getPosition` - Get world position {x, y, z}
- `transform.getRotation` - Get Euler rotation {x, y, z}
- `transform.getScale` - Get local scale {x, y, z}
- `transform.setPosition` - Set world position {x, y, z}
- `transform.setRotation` - Set Euler rotation
- `transform.setScale` - Set local scale

### Component (5 tools)
- `component.add` - Add component by type name
- `component.remove` - Remove component
- `component.get` - Get component data/properties
- `component.set` - Set field/property value
- `component.list` - List available component types

### Script (3 tools)
- `script.execute` - Execute code: Debug.Log, Time, PlayerPrefs, **reflection calls**
- `script.read` - Read script file
- `script.list` - List project scripts

### Application (4 tools)
- `app.getState` - Get play mode, FPS, time
- `app.play` - Enter/exit Play mode
- `app.pause` - Toggle pause
- `app.stop` - Stop Play mode

### Debug (3 tools)
- `debug.log` - Write to console
- `debug.screenshot` - Capture screenshot
- `debug.hierarchy` - Text hierarchy view

### Editor (9 tools)
- `editor.refresh` - Refresh AssetDatabase (triggers recompile)
- `editor.recompile` - Request script recompilation
- `editor.domainReload` - Force domain reload
- `editor.focusWindow` - Focus window (game/scene/console/hierarchy/project/inspector)
- `editor.listWindows` - List open windows
- `editor.getState` - Get editor state
- `editor.play` - Enter Play mode
- `editor.stop` - Exit Play mode
- `editor.pause` / `editor.unpause` - Pause control

### Input Simulation (10 tools)
- `input.keyPress` - Press and release key
- `input.keyDown` / `input.keyUp` - Hold/release key
- `input.type` - Type text into field
- `input.mouseMove` - Move cursor
- `input.mouseClick` - Click at position
- `input.mouseDrag` - Drag operation
- `input.mouseScroll` - Scroll wheel
- `input.getMousePosition` - Get cursor position
- `input.clickUI` - Click UI element by name

### Material (5 tools) - NEW in v1.5.0
- `material.create` - Create material with shader, color, metallic, smoothness
- `material.assign` - Assign material to GameObject
- `material.modify` - Modify material properties (color, metallic, emission)
- `material.getInfo` - Get detailed material info with all shader properties
- `material.list` - List materials in project with filtering

### Prefab (5 tools) - NEW in v1.5.0
- `prefab.create` - Create prefab from scene GameObject
- `prefab.instantiate` - Instantiate prefab in scene with position
- `prefab.open` - Open prefab for editing
- `prefab.close` - Close prefab editing mode
- `prefab.save` - Save currently edited prefab

### Asset (7 tools) - NEW in v1.5.0
- `asset.find` - Search assets by query, type, folder
- `asset.copy` - Copy asset to new path
- `asset.move` - Move/rename asset
- `asset.delete` - Delete asset (with trash option)
- `asset.refresh` - Refresh AssetDatabase
- `asset.import` - Import/reimport specific asset
- `asset.getPath` - Get asset path by name

### Package Manager (4 tools) - NEW in v1.5.0
- `package.add` - Install package by name or git URL
- `package.remove` - Remove installed package
- `package.list` - List installed packages
- `package.search` - Search Unity package registry

### Test Runner (3 tools) - NEW in v1.5.0
- `test.run` - Run EditMode/PlayMode tests with filtering
- `test.list` - List available tests
- `test.getResults` - Get last test run results

### Batch Execution (1 tool) - NEW in v1.6.0
- `batch.execute` - Execute multiple tools in one call (10-100x performance)
  - `commands`: Array of {tool, params} objects
  - `stopOnError`: Stop on first error (default: false)

### Session (1 tool) - NEW in v1.6.0
- `session.getInfo` - Get session info (project, processId, machineName, sessionId)

### ScriptableObject (6 tools) - NEW in v1.6.0
- `scriptableobject.create` - Create new ScriptableObject asset
- `scriptableobject.load` - Load and inspect ScriptableObject fields
- `scriptableobject.save` - Save ScriptableObject changes
- `scriptableobject.getField` - Get specific field value
- `scriptableobject.setField` - Set field value with auto-save
- `scriptableobject.list` - List ScriptableObjects in project

### Shader (3 tools) - NEW in v1.6.0
- `shader.list` - List shaders in project
- `shader.getInfo` - Get shader properties and info
- `shader.getKeywords` - Get shader keywords

### Texture (5 tools) - NEW in v1.6.0
- `texture.create` - Create new texture with color fill
- `texture.getInfo` - Get texture info (size, format, import settings)
- `texture.setPixels` - Fill region with color
- `texture.resize` - Resize texture via import settings
- `texture.list` - List textures in project

## Custom Tools API - v1.6.0

Register project-specific tools:

```csharp
OpenClawCustomTools.Register(
    "mygame.getScore",
    "Get current score",
    (args) => new { success = true, score = GameManager.Score }
);
```

## MCP Resources - v1.6.0

Access Unity data via MCP resource URIs:

| URI | Description |
|-----|-------------|
| `unity://scene/hierarchy` | Scene hierarchy |
| `unity://scene/active` | Active scene info |
| `unity://project/scripts` | Script list |
| `unity://project/scenes` | Scene list |
| `unity://editor/state` | Editor state |
| `unity://console/logs` | Console logs |
| `unity://session/info` | Session info |

## Tips

### Screenshot Modes
- **Play mode**: `ScreenCapture` - includes all UI overlays
- **Editor mode**: `Camera.main.Render()` - no overlay UI
- Use `{method: "camera"}` for camera-only capture

### Finding Objects
```
gameobject.find {name: "Player"}           # By exact name
gameobject.find {tag: "Enemy"}             # By tag
gameobject.find {componentType: "Camera"}  # By component
gameobject.getAll {activeOnly: true}       # All active objects
```

### Script Recompilation
Unity may not auto-recompile after code changes. Use:
```
editor.refresh    # Full asset refresh + recompile
```

### Play Mode Transitions
- Plugin survives Play mode transitions via SessionState
- If connection lost, wait for auto-reconnect or use Window → OpenClaw Plugin → Settings → Connect

### MCP Bridge Usage
For Claude Code / Cursor integration:
1. Start: Window → OpenClaw Plugin → MCP Bridge → Start
2. Register: `claude mcp add unity -- node /path/to/MCP~/index.js`
3. Verify: `curl http://127.0.0.1:27182/status`

### Input Simulation Limitation
Keyboard/mouse simulation works for **UI interactions** but NOT for `Input.GetKey()`. For gameplay testing:
- Use `transform.setPosition` to move objects directly
- Or migrate to Unity's **new Input System**

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Tool timeout | Check Unity is responding, try `editor.getState` |
| Gateway no connection | Check Window → OpenClaw Plugin → Settings |
| MCP no connection | Start MCP Bridge, verify port 27182 |
| Scripts not updating | Use `editor.refresh` to force recompile |
| Wrong screenshot | Use Play mode for game view with UI |
| MCP 504 timeout | Unity busy or MCP Bridge not started |
| Test Runner not found | Install `com.unity.test-framework` package |

## Links

- **Skill Repository:** https://github.com/TomLeeLive/openclaw-unity-skill
- **Plugin Repository:** https://github.com/TomLeeLive/openclaw-unity-plugin
- **OpenClaw Docs:** https://docs.openclaw.ai
- **MCP Setup Guide:** See Plugin Repository → Documentation~/SETUP_GUIDE.md

## License

MIT License - See LICENSE file

## [Additional Markdown]

### LICENSE.md

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.

      "Licensor" shall mean the copyright owner or entity authorized by
      the copyright owner that is granting the License.

      "Legal Entity" shall mean the union of the acting entity and all
      other entities that control, are controlled by, or are under common
      control with that entity. For the purposes of this definition,
      "control" means (i) the power, direct or indirect, to cause the
      direction or management of such entity, whether by contract or
      otherwise, or (ii) ownership of fifty percent (50%) or more of the
      outstanding shares, or (iii) beneficial ownership of such entity.

      "You" (or "Your") shall mean an individual or Legal Entity
      exercising permissions granted by this License.

      "Source" form shall mean the preferred form for making modifications,
      including but not limited to software source code, documentation
      source, and configuration files.

      "Object" form shall mean any form resulting from mechanical
      transformation or translation of a Source form, including but
      not limited to compiled object code, generated documentation,
      and conversions to other media types.

      "Work" shall mean the work of authorship, whether in Source or
      Object form, made available under the License, as indicated by a
      copyright notice that is included in or attached to the work
      (an example is provided in the Appendix below).

      "Derivative Works" shall mean any work, whether in Source or Object
      form, that is based on (or derived from) the Work and for which the
      editorial revisions, annotations, elaborations, or other modifications
      represent, as a whole, an original work of authorship. For the purposes
      of this License, Derivative Works shall not include works that remain
      separable from, or merely link (or bind by name) to the interfaces of,
      the Work and Derivative Works thereof.

      "Contribution" shall mean any work of authorship, including
      the original version of the Work and any modifications or additions
      to that Work or Derivative Works thereof, that is intentionally
      submitted to the Licensor for inclusion in the Work by the copyright owner
      or by an individual or Legal Entity authorized to submit on behalf of
      the copyright owner. For the purposes of this definition, "submitted"
      means any form of electronic, verbal, or written communication sent
      to the Licensor or its representatives, including but not limited to
      communication on electronic mailing lists, source code control systems,
      and issue tracking systems that are managed by, or on behalf of, the
      Licensor for the purpose of discussing and improving the Work, but
      excluding communication that is conspicuously marked or otherwise
      designated in writing by the copyright owner as "Not a Contribution."

      "Contributor" shall mean Licensor and any individual or Legal Entity
      on behalf of whom a Contribution has been received by Licensor and
      subsequently incorporated within the Work.

   2. Grant of Copyright License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      copyright license to reproduce, prepare Derivative Works of,
      publicly display, publicly perform, sublicense, and distribute the
      Work and such Derivative Works in Source or Object form.

   3. Grant of Patent License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      (except as stated in this section) patent license to make, have made,
      use, offer to sell, sell, import, and otherwise transfer the Work,
      where such license applies only to those patent claims licensable
      by such Contributor that are necessarily infringed by their
      Contribution(s) alone or by combination of their Contribution(s)
      with the Work to which such Contribution(s) was submitted. If You
      institute patent litigation against any entity (including a
      cross-claim or counterclaim in a lawsuit) alleging that the Work
      or a Contribution incorporated within the Work constitutes direct
      or contributory patent infringement, then any patent licenses
      granted to You under this License for that Work shall terminate
      as of the date such litigation is filed.

   4. Redistribution. You may reproduce and distribute copies of the
      Work or Derivative Works thereof in any medium, with or without
      modifications, and in Source or Object form, provided that You
      meet the following conditions:

      (a) You must give any other recipients of the Work or
          Derivative Works a copy of this License; and

      (b) You must cause any modified files to carry prominent notices
          stating that You changed the files; and

      (c) You must retain, in the Source form of any Derivative Works
          that You distribute, all copyright, patent, trademark, and
          attribution notices from the Source form of the Work,
          excluding those notices that do not pertain to any part of
          the Derivative Works; and

      (d) If the Work includes a "NOTICE" text file as part of its
          distribution, then any Derivative Works that You distribute must
          include a readable copy of the attribution notices contained
          within such NOTICE file, excluding those notices that do not
          pertain to any part of the Derivative Works, in at least one
          of the following places: within a NOTICE text file distributed
          as part of the Derivative Works; within the Source form or
          documentation, if provided along with the Derivative Works; or,
          within a display generated by the Derivative Works, if and
          wherever such third-party notices normally appear. The contents
          of the NOTICE file are for informational purposes only and
          do not modify the License. You may add Your own attribution
          notices within Derivative Works that You distribute, alongside
          or as an addendum to the NOTICE text from the Work, provided
          that such additional attribution notices cannot be construed
          as modifying the License.

      You may add Your own copyright statement to Your modifications and
      may provide additional or different license terms and conditions
      for use, reproduction, or distribution of Your modifications, or
      for any such Derivative Works as a whole, provided Your use,
      reproduction, and distribution of the Work otherwise complies with
      the conditions stated in this License.

   5. Submission of Contributions. Unless You explicitly state otherwise,
      any Contribution intentionally submitted for inclusion in the Work
      by You to the Licensor shall be under the terms and conditions of
      this License, without any additional terms or conditions.
      Notwithstanding the above, nothing herein shall supersede or modify
      the terms of any separate license agreement you may have executed
      with Licensor regarding such Contributions.

   6. Trademarks. This License does not grant permission to use the trade
      names, trademarks, service marks, or product names of the Licensor,
      except as required for reasonable and customary use in describing the
      origin of the Work and reproducing the content of the NOTICE file.

   7. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides the Work (and each
      Contributor provides its Contributions) on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or conditions
      of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
      PARTICULAR PURPOSE. You are solely responsible for determining the
      appropriateness of using or redistributing the Work and assume any
      risks associated with Your exercise of permissions under this License.

   8. Limitation of Liability. In no event and under no legal theory,
      whether in tort (including negligence), contract, or otherwise,
      unless required by applicable law (such as deliberate and grossly
      negligent acts) or agreed to in writing, shall any Contributor be
      liable to You for damages, including any direct, indirect, special,
      incidental, or consequential damages of any character arising as a
      result of this License or out of the use or inability to use the
      Work (including but not limited to damages for loss of goodwill,
      work stoppage, computer failure or malfunction, or any and all
      other commercial damages or losses), even if such Contributor
      has been advised of the possibility of such damages.

   9. Accepting Warranty or Additional Liability. While redistributing
      the Work or Derivative Works thereof, You may choose to offer,
      and charge a fee for, acceptance of support, warranty, indemnity,
      or other liability obligations and/or rights consistent with this
      License. However, in accepting such obligations, You may act only
      on Your own behalf and on Your sole responsibility, not on behalf
      of any other Contributor, and only if You agree to indemnify,
      defend, and hold each Contributor harmless for any liability
      incurred by, or claims asserted against, such Contributor by reason
      of your accepting any such warranty or additional liability.

   END OF TERMS AND CONDITIONS

   Copyright 2026 TomLeeLive

   Licensed under the Apache License, Version 2.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.

### README.md

# 🦞 OpenClaw Unity Skill

> **TL;DR:** Vibe-code your game development remotely from anywhere! 🌍
> 
> **한줄요약:** 이제 집밖에서도 원격으로 바이브코딩으로 게임 개발 가능합니다! 🎮

Companion skill for the [OpenClaw Unity Plugin](https://github.com/TomLeeLive/openclaw-unity-plugin). Provides AI workflow patterns and gateway extension for Unity Editor control.

## ⚠️ Disclaimer

This software is in **beta**. Use at your own risk.

- Always backup your project before using
- Test in a separate project first
- The authors are not responsible for any data loss or project corruption

See [LICENSE](LICENSE.md) for full terms.

## Installation

```bash
# Clone to OpenClaw workspace
git clone https://github.com/TomLeeLive/openclaw-unity-skill.git ~/.openclaw/workspace/skills/unity-plugin

# Install gateway extension
cd ~/.openclaw/workspace/skills/unity-plugin
./scripts/install-extension.sh

# Restart gateway
openclaw gateway restart
```

## What's Included

```
unity-plugin/
├── SKILL.md           # AI workflow guide (~82 tools)
├── extension/         # Gateway extension (for OpenClaw channels)
│   ├── index.ts
│   ├── openclaw.plugin.json
│   └── package.json
├── scripts/
│   └── install-extension.sh
└── references/
    └── tools.md       # Detailed tool documentation
```

## Connection Modes

| Mode | Use Case | Setup |
|------|----------|-------|
| **Gateway** | Telegram, Discord, OpenClaw channels | Extension install + Gateway restart |
| **MCP Bridge** | Claude Code, Cursor, local AI | Unity: Window → OpenClaw Plugin → MCP Bridge → Start |

### MCP Setup (for Claude Code)

```bash
# Add to Claude Code
claude mcp add unity -- node /path/to/unity-plugin/MCP~/index.js

# Verify connection
curl http://127.0.0.1:27182/status
```

## Components

| Component | Purpose | Location |
|-----------|---------|----------|
| **Gateway Extension** | Enables `unity_execute` tool | `~/.openclaw/extensions/unity/` |
| **Skill** | AI workflow patterns | `~/.openclaw/workspace/skills/unity-plugin/` |
| **Unity Package** | Unity Editor plugin + MCP Bridge | [openclaw-unity-plugin](https://github.com/TomLeeLive/openclaw-unity-plugin) |
| **MCP Server** | Local stdio server for Claude Code | Plugin's `MCP~/index.js` |

## Quick Verify

```bash
# Check extension loaded
openclaw unity status

# Check skill available
ls ~/.openclaw/workspace/skills/unity-plugin/SKILL.md
```

## 🔐 Security: disableModelInvocation Setting

이 스킬은 기본적으로 `disableModelInvocation: true`로 설정되어 있습니다.

| Setting | AI Auto-Invoke | User Explicit Request |
|---------|---------------|----------------------|
| `false` | ✅ Allowed | ✅ Allowed |
| `true` (기본값) | ❌ Blocked | ✅ Allowed |

### `disableModelInvocation: true` (기본값)

**장점:**
- 사용자가 명시적으로 요청한 작업만 실행
- 예측 가능한 동작 - AI가 임의로 도구 호출 안함
- 민감한 환경에서 안전
- 토큰 사용량 절약

**단점:**
- 매번 도구 사용을 명시적으로 요청해야 함
- 워크플로우가 덜 자연스러움
- AI의 자율적 보조 기능 제한

**적합한 경우:** 프로덕션 환경, 민감한 데이터, 엄격한 제어 필요시

---

### `disableModelInvocation: false`

**장점:**
- AI가 자율적으로 보조 작업 수행 (hierarchy 검사, 스크린샷, 컴포넌트 확인)
- 대화 중 맥락에 맞게 자동으로 필요한 도구 호출
- 개발 워크플로우가 더 자연스럽고 빠름
- "씬 구조 보여줘" → AI가 바로 `debug.hierarchy` 실행

**단점:**
- AI가 의도치 않은 작업을 수행할 가능성
- 토큰 사용량 증가 (자동 도구 호출)
- 민감한 작업에는 부적합

**적합한 경우:** 개발/디버깅, 프로토타이핑, 학습 목적

---

### 설정 변경 방법

SKILL.md의 frontmatter에서 변경:

```yaml
---
name: unity-plugin
disableModelInvocation: false  # AI 자동 호출 허용
---
```

## Requirements

- [OpenClaw](https://github.com/openclaw/openclaw) 2026.2.3+
- [OpenClaw Unity Plugin](https://github.com/TomLeeLive/openclaw-unity-plugin) in Unity

## License

MIT License - See [LICENSE](LICENSE.md)

### references/tools.md

# Unity Plugin Tools Reference

Complete parameter reference for all ~100 tools.

## Console Tools (3)

### console.getLogs
Get Unity console logs.
```json
{
  "count": 50,           // Max logs to return (default: 50)
  "type": "Error"        // Optional: "Log", "Warning", "Error", "Exception"
}
```

### console.clear
Clear captured logs. No parameters.

### console.getErrors
Get error and exception logs.
```json
{
  "count": 50,              // Max errors to return (default: 50)
  "includeWarnings": false  // Include warnings (default: false)
}
```

---

## Scene Tools (7)

### scene.list
List all scenes in build settings. No parameters.

### scene.getActive
Get active scene info. No parameters.
Returns: name, path, buildIndex, isLoaded, rootCount

### scene.getData
Get full scene hierarchy.
```json
{
  "depth": 3             // How deep to traverse (default: unlimited)
}
```

### scene.load
Load a scene (Play mode).
```json
{
  "sceneName": "GameScene",  // Scene name or path
  "additive": false          // Load additively (default: false)
}
```

### scene.open
Open a scene (Editor mode).
```json
{
  "scenePath": "Assets/Scenes/Game.unity"
}
```

### scene.save
Save active scene (Editor mode). No parameters.

### scene.saveAll
Save all open scenes (Editor mode). No parameters.

---

## GameObject Tools (8)

### gameobject.find
Find GameObjects.
```json
{
  "name": "Player",          // Find by exact name
  "tag": "Enemy",            // Find by tag
  "componentType": "Camera", // Find by component type
  "includeInactive": false,  // Include inactive objects
  "depth": 1                 // Child depth to return
}
```

### gameobject.getAll
Get all GameObjects.
```json
{
  "activeOnly": true,        // Only active objects
  "rootOnly": false          // Only root objects
}
```

### gameobject.create
Create GameObject.
```json
{
  "name": "MyObject",        // Object name
  "primitive": "Cube",       // Optional: Cube, Sphere, Cylinder, Capsule, Plane, Quad
  "parent": "ParentName",    // Optional parent
  "position": {"x": 0, "y": 0, "z": 0}
}
```

### gameobject.destroy
Destroy GameObject.
```json
{
  "name": "ObjectToDestroy"
}
```

### gameobject.delete
Delete GameObject (alias for destroy).
```json
{
  "name": "ObjectToDelete"
}
```

### gameobject.getData
Get detailed object data.
```json
{
  "name": "Player",
  "includeComponents": true  // Include component list
}
```

### gameobject.setActive
Enable/disable object.
```json
{
  "name": "Player",
  "active": true
}
```

### gameobject.setParent
Change parent.
```json
{
  "name": "Child",
  "parent": "NewParent",     // null to unparent
  "worldPositionStays": true
}
```

---

## Transform Tools (6)

### transform.getPosition
Get world position.
```json
{
  "objectName": "Player"
}
```

### transform.getRotation
Get rotation (Euler angles).
```json
{
  "objectName": "Player"
}
```

### transform.getScale
Get local scale.
```json
{
  "objectName": "Player"
}
```

### transform.setPosition
Set world position.
```json
{
  "objectName": "Player",
  "x": 10, "y": 0, "z": 5
}
```

### transform.setRotation
Set rotation (Euler angles).
```json
{
  "objectName": "Player",
  "x": 0, "y": 90, "z": 0
}
```

### transform.setScale
Set local scale.
```json
{
  "objectName": "Player",
  "x": 1, "y": 2, "z": 1
}
```

---

## Component Tools (5)

### component.add
Add component to object.
```json
{
  "objectName": "Player",
  "componentType": "Rigidbody"
}
```

### component.remove
Remove component.
```json
{
  "objectName": "Player",
  "componentType": "Rigidbody"
}
```

### component.get
Get component data.
```json
{
  "objectName": "Player",
  "componentType": "Transform"
}
```

### component.set
Set component field/property.
```json
{
  "objectName": "Player",
  "componentType": "Rigidbody",
  "fieldName": "mass",
  "value": 10
}
```

### component.list
List available component types.
```json
{
  "filter": "Collider"       // Optional filter string
}
```

---

## Script Tools (3)

### script.execute
Execute command. Supports Debug.Log, Time, PlayerPrefs, and **reflection-based method calls**.
```json
{
  "code": "Debug.Log(\"Hello\")"
}
```

**Examples:**
- `Debug.Log('message')` - Log to console
- `Time.timeScale = 0.5` - Set time scale
- `PlayerPrefs.SetInt('key', 100)` - Set player prefs
- `MyClass.MyStaticMethod()` - Call static method via reflection
- `MyClass.Method('param', 123)` - Call with parameters

### script.read
Read script file.
```json
{
  "path": "Assets/Scripts/Player.cs"
}
```

### script.list
List script files.
```json
{
  "folder": "Assets/Scripts",  // Optional folder
  "pattern": "*.cs"            // Optional pattern
}
```

---

## Application Tools (4)

### app.getState
Get application state. No parameters.
Returns: isPlaying, isPaused, platform, unityVersion, productName, fps, time

### app.play
Control Play mode.
```json
{
  "state": true              // true = play, false = stop
}
```

### app.pause
Toggle pause. No parameters.

### app.stop
Stop Play mode. No parameters.

---

## Debug Tools (3)

### debug.log
Write to console.
```json
{
  "message": "Test message",
  "type": "Log"              // "Log", "Warning", "Error"
}
```

### debug.screenshot
Capture screenshot.
```json
{
  "method": "screencapture", // "screencapture" or "camera"
  "superSize": 1             // Resolution multiplier
}
```

### debug.hierarchy
Get text hierarchy view.
```json
{
  "depth": 2                 // Max depth
}
```

---

## Editor Tools (9)

### editor.refresh
Refresh AssetDatabase (triggers recompile). No parameters.

### editor.recompile
Request script recompilation. No parameters.

### editor.domainReload
Force domain reload (reinitializes static fields). No parameters.

### editor.focusWindow
Focus Editor window.
```json
{
  "window": "game"           // game, scene, console, hierarchy, project, inspector
}
```

### editor.listWindows
List open Editor windows. No parameters.

### editor.getState
Get editor state. Same as app.getState.

### editor.play
Enter Play mode. No parameters.

### editor.stop
Exit Play mode. No parameters.

### editor.pause / editor.unpause
Pause/resume Play mode. No parameters.

---

## Input Tools (10)

### input.keyPress
Press and release key.
```json
{
  "key": "Space"             // Key name (e.g., "A", "Space", "Return", "Escape")
}
```

### input.keyDown
Press and hold key.
```json
{
  "key": "W"
}
```

### input.keyUp
Release key.
```json
{
  "key": "W"
}
```

### input.type
Type text.
```json
{
  "text": "Hello World",
  "elementName": "InputField" // Optional: target input field
}
```

### input.mouseMove
Move mouse.
```json
{
  "x": 500, "y": 300
}
```

### input.mouseClick
Click at position.
```json
{
  "x": 500, "y": 300,
  "button": 0                // 0=left, 1=right, 2=middle
}
```

### input.mouseDrag
Drag operation.
```json
{
  "startX": 100, "startY": 100,
  "endX": 200, "endY": 200,
  "button": 0
}
```

### input.mouseScroll
Scroll wheel.
```json
{
  "delta": 120               // Positive = up, negative = down
}
```

### input.getMousePosition
Get cursor position. No parameters.

### input.clickUI
Click UI element by name.
```json
{
  "name": "PlayButton"
}
```

---

## Material Tools (5) - NEW in v1.5.0

### material.create
Create a new material.
```json
{
  "name": "MyMaterial",           // Material name
  "shaderName": "Standard",       // Shader (default: "Standard")
  "color": "#FF0000",             // Optional: hex color
  "metallic": 0.5,                // Optional: 0-1
  "smoothness": 0.5,              // Optional: 0-1
  "path": "Assets/Materials"      // Optional: save folder
}
```

### material.assign
Assign material to GameObject.
```json
{
  "gameObjectName": "Cube",
  "materialPath": "Assets/Materials/MyMaterial.mat",
  "materialIndex": 0              // Optional: renderer material index
}
```

### material.modify
Modify material properties.
```json
{
  "path": "Assets/Materials/MyMaterial.mat",
  "color": "#00FF00",             // Optional
  "metallic": 1.0,                // Optional
  "smoothness": 0.8,              // Optional
  "emission": "#FF0000",          // Optional: emission color
  "emissionIntensity": 2.0        // Optional
}
```

### material.getInfo
Get material information.
```json
{
  "path": "Assets/Materials/MyMaterial.mat"
}
```
Returns: shader name, all properties with types and values

### material.list
List materials in project.
```json
{
  "folder": "Assets/Materials",   // Optional: search folder
  "filter": "Metal"               // Optional: name filter
}
```

---

## Prefab Tools (5) - NEW in v1.5.0

### prefab.create
Create prefab from scene object.
```json
{
  "gameObjectName": "Player",
  "path": "Assets/Prefabs/Player.prefab"
}
```

### prefab.instantiate
Instantiate prefab in scene.
```json
{
  "prefabPath": "Assets/Prefabs/Player.prefab",
  "x": 0, "y": 1, "z": 0,         // Optional: position
  "name": "Player_Instance"       // Optional: instance name
}
```

### prefab.open
Open prefab for editing.
```json
{
  "path": "Assets/Prefabs/Player.prefab"
}
```

### prefab.close
Close prefab editing mode.
```json
{
  "saveChanges": true             // Optional: save before closing
}
```

### prefab.save
Save currently edited prefab. No parameters.

---

## Asset Tools (7) - NEW in v1.5.0

### asset.find
Search for assets.
```json
{
  "query": "Player",              // Search query
  "type": "Prefab",               // Optional: asset type filter
  "folder": "Assets/Prefabs"      // Optional: folder filter
}
```

### asset.copy
Copy asset to new location.
```json
{
  "sourcePath": "Assets/Prefabs/Player.prefab",
  "destPath": "Assets/Backup/Player.prefab"
}
```

### asset.move
Move/rename asset.
```json
{
  "sourcePath": "Assets/Old/Item.prefab",
  "destPath": "Assets/New/Item.prefab"
}
```

### asset.delete
Delete asset.
```json
{
  "path": "Assets/Prefabs/OldPrefab.prefab",
  "useTrash": true                // Optional: move to trash instead of permanent delete
}
```

### asset.refresh
Refresh AssetDatabase. No parameters.

### asset.import
Import or reimport asset.
```json
{
  "path": "Assets/Textures/Texture.png"
}
```

### asset.getPath
Get asset path by name.
```json
{
  "name": "Player",
  "type": "Prefab"                // Optional: asset type
}
```

---

## Package Manager Tools (4) - NEW in v1.5.0

### package.add
Install a package.
```json
{
  "packageName": "com.unity.textmeshpro"  // Package name
}
```
Or install from Git:
```json
{
  "gitUrl": "https://github.com/example/package.git"
}
```

### package.remove
Remove installed package.
```json
{
  "packageName": "com.unity.textmeshpro"
}
```

### package.list
List installed packages. No parameters.

### package.search
Search Unity package registry.
```json
{
  "query": "TextMesh"
}
```

---

## Test Runner Tools (3) - NEW in v1.5.0

### test.run
Run tests.
```json
{
  "testMode": "EditMode",         // "EditMode" or "PlayMode"
  "filter": "PlayerTests",        // Optional: test name filter
  "category": "Unit"              // Optional: category filter
}
```

### test.list
List available tests.
```json
{
  "testMode": "EditMode"          // "EditMode" or "PlayMode"
}
```

### test.getResults
Get last test run results. No parameters.

> **Note:** Test Runner tools require `com.unity.test-framework` package installed.

---

## Batch Execution (1) - NEW in v1.6.0

### batch.execute
Execute multiple tools in one call.
```json
{
  "commands": [
    { "tool": "scene.getActive", "params": {} },
    { "tool": "gameobject.find", "params": { "name": "Player" } }
  ],
  "stopOnError": false
}
```

---

## Session (1) - NEW in v1.6.0

### session.getInfo
Get session info for multi-instance support. No parameters.
Returns: project, unityVersion, platform, dataPath, isPlaying, processId, machineName, sessionId

---

## ScriptableObject Tools (6) - NEW in v1.6.0

### scriptableobject.create
Create new ScriptableObject.
```json
{
  "type": "MyDataAsset",
  "path": "Assets/Data/NewAsset.asset",
  "name": "NewAsset"
}
```

### scriptableobject.load
Load and inspect ScriptableObject.
```json
{
  "path": "Assets/Data/MyAsset.asset"
}
```

### scriptableobject.save
Save ScriptableObject changes.
```json
{
  "path": "Assets/Data/MyAsset.asset"
}
```

### scriptableobject.getField
Get specific field value.
```json
{
  "path": "Assets/Data/MyAsset.asset",
  "field": "maxHealth"
}
```

### scriptableobject.setField
Set field value.
```json
{
  "path": "Assets/Data/MyAsset.asset",
  "field": "maxHealth",
  "value": 100,
  "save": true
}
```

### scriptableobject.list
List ScriptableObjects in project.
```json
{
  "folder": "Assets/Data",
  "type": "MyDataAsset",
  "maxCount": 50
}
```

---

## Shader Tools (3) - NEW in v1.6.0

### shader.list
List shaders in project.
```json
{
  "filter": "URP",
  "maxCount": 50,
  "includeBuiltIn": false
}
```

### shader.getInfo
Get shader properties.
```json
{
  "name": "Universal Render Pipeline/Lit"
}
```

### shader.getKeywords
Get shader keywords.
```json
{
  "name": "Universal Render Pipeline/Lit"
}
```

---

## Texture Tools (5) - NEW in v1.6.0

### texture.create
Create new texture.
```json
{
  "width": 256,
  "height": 256,
  "path": "Assets/Textures/NewTexture.png",
  "color": "#FF0000"
}
```

### texture.getInfo
Get texture info.
```json
{
  "path": "Assets/Textures/MyTexture.png"
}
```

### texture.setPixels
Fill region with color.
```json
{
  "path": "Assets/Textures/MyTexture.png",
  "x": 0,
  "y": 0,
  "width": 64,
  "height": 64,
  "color": "#00FF00"
}
```

### texture.resize
Resize texture.
```json
{
  "path": "Assets/Textures/MyTexture.png",
  "width": 512,
  "height": 512
}
```

### texture.list
List textures in project.
```json
{
  "folder": "Assets/Textures",
  "filter": "Player",
  "maxCount": 50
}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tomleelive",
  "slug": "openclaw-unity-skill",
  "displayName": "Unity Skill",
  "latest": {
    "version": "1.6.1",
    "publishedAt": 1770861254962,
    "commit": "https://github.com/openclaw/skills/commit/00a54d839702c93e9afd8514ec68375bf94079d5"
  },
  "history": [
    {
      "version": "1.6.0",
      "publishedAt": 1770822795740,
      "commit": "https://github.com/openclaw/skills/commit/fc738599febb8d0e3f7df8dda6de8f7a04aa52fc"
    },
    {
      "version": "1.3.8",
      "publishedAt": 1770794977141,
      "commit": "https://github.com/openclaw/skills/commit/247c3f9cfc85bec33c8c247fcc112f5d9ee32d3f"
    },
    {
      "version": "1.3.3",
      "publishedAt": 1770603136498,
      "commit": "https://github.com/openclaw/skills/commit/f6d35e03a4bf6c32e73bfa2a56c9f2f684f515c4"
    },
    {
      "version": "1.3.0",
      "publishedAt": 1770555760053,
      "commit": "https://github.com/openclaw/skills/commit/9a3586e0ea21507b39d73295c2418e1a31724e47"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770516857254,
      "commit": "https://github.com/openclaw/skills/commit/89ed765e3ad7b9e4aceb392fab1cb0ddfc6fba11"
    }
  ]
}
```

### extension/index.ts

```typescript
/**
 * OpenClaw Unity Plugin
 * Connects Unity Editor to OpenClaw AI assistant via HTTP
 */

import type { IncomingMessage, ServerResponse } from "node:http";
import type { OpenClawPluginApi } from "openclaw/plugin-sdk";

interface UnitySession {
  sessionId: string;
  registeredAt: number;
  lastHeartbeat: number;
  projectName: string;
  unityVersion: string;
  platform: string;
  toolCount: number;
  pendingCommands: Array<{
    toolCallId: string;
    tool: string;
    arguments: Record<string, any>;
    createdAt: number;
  }>;
  results: Map<string, any>;
}

// Store active Unity sessions
const sessions = new Map<string, UnitySession>();

// Generate unique ID
function generateId(): string {
  return `unity_${Date.now()}_${Math.random().toString(36).substring(2, 9)}`;
}

// Clean up stale sessions (no heartbeat for 2 minutes)
function cleanupStaleSessions() {
  const now = Date.now();
  const staleThreshold = 120000; // 2 minutes
  
  for (const [id, session] of sessions) {
    if (now - session.lastHeartbeat > staleThreshold) {
      sessions.delete(id);
    }
  }
}

// Read JSON body from request
async function readJsonBody(req: IncomingMessage, maxBytes = 1024 * 1024): Promise<any> {
  const chunks: Buffer[] = [];
  let total = 0;
  
  return new Promise((resolve, reject) => {
    req.on("data", (chunk: Buffer) => {
      total += chunk.length;
      if (total > maxBytes) {
        reject(new Error("Payload too large"));
        req.destroy();
        return;
      }
      chunks.push(chunk);
    });
    
    req.on("end", () => {
      try {
        const raw = Buffer.concat(chunks).toString("utf8");
        if (!raw.trim()) {
          resolve({});
          return;
        }
        resolve(JSON.parse(raw));
      } catch (err) {
        reject(err);
      }
    });
    
    req.on("error", reject);
  });
}

// Send JSON response
function sendJson(res: ServerResponse, status: number, data: any) {
  res.statusCode = status;
  res.setHeader("Content-Type", "application/json");
  res.setHeader("Access-Control-Allow-Origin", "*");
  res.setHeader("Access-Control-Allow-Methods", "GET, POST, OPTIONS");
  res.setHeader("Access-Control-Allow-Headers", "Content-Type, Authorization");
  res.end(JSON.stringify(data));
}

// HTTP Handler for Unity endpoints
async function handleUnityHttpRequest(
  req: IncomingMessage,
  res: ServerResponse
): Promise<boolean> {
  const url = new URL(req.url ?? "/", "http://localhost");
  const path = url.pathname;
  
  // Only handle /unity/* paths
  if (!path.startsWith("/unity/")) {
    return false;
  }
  
  // Handle CORS preflight
  if (req.method === "OPTIONS") {
    res.setHeader("Access-Control-Allow-Origin", "*");
    res.setHeader("Access-Control-Allow-Methods", "GET, POST, OPTIONS");
    res.setHeader("Access-Control-Allow-Headers", "Content-Type, Authorization");
    res.statusCode = 204;
    res.end();
    return true;
  }
  
  const endpoint = path.replace("/unity/", "");
  
  try {
    switch (endpoint) {
      case "register": {
        if (req.method !== "POST") {
          sendJson(res, 405, { error: "Method not allowed" });
          return true;
        }
        
        const body = await readJsonBody(req);
        const { project, version, platform, tools } = body;
        
        const sessionId = generateId();
        const session: UnitySession = {
          sessionId,
          registeredAt: Date.now(),
          lastHeartbeat: Date.now(),
          projectName: project || "Unknown",
          unityVersion: version || "Unknown",
          platform: platform || "UnityEditor",
          toolCount: tools || 0,
          pendingCommands: [],
          results: new Map(),
        };
        
        sessions.set(sessionId, session);
        console.log(`[Unity] Registered: ${project} (${version}) - Session: ${sessionId}`);
        
        sendJson(res, 200, { sessionId, status: "connected" });
        return true;
      }
      
      case "heartbeat": {
        if (req.method !== "POST") {
          sendJson(res, 405, { error: "Method not allowed" });
          return true;
        }
        
        const body = await readJsonBody(req);
        const { sessionId } = body;
        
        const session = sessions.get(sessionId);
        if (!session) {
          sendJson(res, 404, { error: "Session not found" });
          return true;
        }
        
        session.lastHeartbeat = Date.now();
        sendJson(res, 200, { ok: true });
        return true;
      }
      
      case "poll": {
        const sessionId = url.searchParams.get("sessionId");
        
        const session = sessions.get(sessionId || "");
        if (!session) {
          sendJson(res, 404, { error: "Session not found" });
          return true;
        }
        
        session.lastHeartbeat = Date.now();
        
        // Return next pending command if any
        if (session.pendingCommands.length > 0) {
          const command = session.pendingCommands.shift()!;
          sendJson(res, 200, command);
        } else {
          // No content
          res.statusCode = 204;
          res.end();
        }
        return true;
      }
      
      case "result": {
        if (req.method !== "POST") {
          sendJson(res, 405, { error: "Method not allowed" });
          return true;
        }
        
        const body = await readJsonBody(req);
        const { sessionId, toolCallId, result } = body;
        
        const session = sessions.get(sessionId);
        if (!session) {
          sendJson(res, 404, { error: "Session not found" });
          return true;
        }
        
        session.results.set(toolCallId, result);
        console.log(`[Unity] Tool result received for: ${toolCallId}`);
        
        sendJson(res, 200, { ok: true });
        return true;
      }
      
      case "status": {
        const activeSessions = Array.from(sessions.values()).map(s => ({
          sessionId: s.sessionId,
          project: s.projectName,
          version: s.unityVersion,
          platform: s.platform,
          connectedAt: new Date(s.registeredAt).toISOString(),
          lastSeen: new Date(s.lastHeartbeat).toISOString(),
          pendingCommands: s.pendingCommands.length,
        }));
        
        sendJson(res, 200, {
          enabled: true,
          sessions: activeSessions,
          sessionCount: activeSessions.length,
        });
        return true;
      }
      
      default:
        sendJson(res, 404, { error: "Unknown endpoint" });
        return true;
    }
  } catch (err: any) {
    console.error("[Unity] HTTP error:", err);
    sendJson(res, 500, { error: err.message });
    return true;
  }
}

const plugin = {
  id: "unity",
  name: "Unity Plugin",
  description: "Connect Unity Editor to OpenClaw AI assistant",
  
  register(api: OpenClawPluginApi) {
    const logger = api.logger;
    
    // Cleanup timer
    setInterval(cleanupStaleSessions, 30000);
    
    // Register HTTP handler
    api.registerHttpHandler(handleUnityHttpRequest);
    
    // ===== Agent Tools =====
    
    // Tool: Execute a Unity command
    api.registerTool({
      name: "unity_execute",
      description: "Execute a tool in the connected Unity Editor. Available tools: console.getLogs, scene.getData, gameobject.find, gameobject.create, gameobject.delete, gameobject.setActive, transform.setPosition, transform.setRotation, transform.setScale, component.get, component.add, debug.hierarchy, debug.screenshot, app.getState, app.play, app.stop, input.simulateKey, input.simulateMouse, and more.",
      parameters: {
        type: "object" as const,
        properties: {
          tool: { type: "string" as const, description: "The Unity tool to execute (e.g., 'debug.hierarchy', 'gameobject.find')" },
          parameters: { type: "object" as const, description: "Parameters for the tool (varies by tool)" },
          sessionId: { type: "string" as const, description: "Optional: specific Unity session ID" },
        },
        required: ["tool"] as const,
      },
      execute: async (toolCallId: string, args: any) => {
        // Helper to format result for OpenClaw
        const jsonResult = (payload: any) => ({
          content: [{ type: "text", text: JSON.stringify(payload, null, 2) }],
          details: payload,
        });
        
        // Extract parameters
        const tool = args?.tool;
        const parameters = args?.parameters;
        const sessionId = args?.sessionId;
        
        if (!tool) {
          return jsonResult({
            success: false,
            error: "Missing 'tool' parameter. Specify which Unity tool to execute (e.g., 'debug.hierarchy', 'gameobject.find').",
          });
        }
        
        // Find session
        let session: UnitySession | undefined;
        
        if (sessionId) {
          session = sessions.get(sessionId);
        } else {
          // Use first active session
          const firstSession = sessions.values().next();
          session = firstSession.done ? undefined : firstSession.value;
        }
        
        if (!session) {
          return jsonResult({
            success: false,
            error: "No Unity session connected. Make sure Unity Editor is running with OpenClaw plugin enabled.",
          });
        }
        
        // Create command
        const requestId = generateId();
        session.pendingCommands.push({
          toolCallId: requestId,
          tool,
          arguments: parameters || {},
          createdAt: Date.now(),
        });
        
        logger.info(`[Unity] Queued command: ${tool} (request: ${requestId})`);
        
        // Wait for result (with timeout)
        const timeout = 60000; // 60 seconds
        const startTime = Date.now();
        
        while (Date.now() - startTime < timeout) {
          if (session.results.has(requestId)) {
            const result = session.results.get(requestId);
            session.results.delete(requestId);
            
            return jsonResult({
              success: true,
              result,
            });
          }
          
          await new Promise(resolve => setTimeout(resolve, 100));
        }
        
        return jsonResult({
          success: false,
          error: "Timeout waiting for Unity response. Make sure the OpenClaw plugin is enabled in Unity Editor.",
        });
      },
    });
    
    // Tool: List Unity sessions
    api.registerTool({
      name: "unity_sessions",
      description: "List all connected Unity Editor sessions",
      parameters: {
        type: "object" as const,
        properties: {
          _dummy: { type: "string" as const, description: "Unused parameter" },
        },
        required: [] as const,
      },
      execute: async (_toolCallId: string, _args: any) => {
        const activeSessions = Array.from(sessions.values()).map(s => ({
          sessionId: s.sessionId,
          project: s.projectName,
          version: s.unityVersion,
          platform: s.platform,
          tools: s.toolCount,
        }));
        
        const payload = {
          success: true,
          sessions: activeSessions,
          count: activeSessions.length,
        };
        
        return {
          content: [{ type: "text", text: JSON.stringify(payload, null, 2) }],
          details: payload,
        };
      },
    });
    
    // ===== CLI Commands =====
    
    api.registerCli(
      ({ program }) => {
        const unityCmd = program
          .command("unity")
          .description("Unity Plugin commands");
        
        unityCmd
          .command("status")
          .description("Show Unity connection status")
          .action(() => {
            console.log("\n🎮 Unity Plugin Status\n");
            
            if (sessions.size === 0) {
              console.log("  No Unity sessions connected.\n");
              console.log("  To connect Unity:");
              console.log("  1. Install OpenClaw Unity Plugin package");
              console.log("  2. Configure Gateway URL: http://localhost:18789");
              console.log("  3. Enable plugin in Window > OpenClaw");
              console.log("  4. Check connection status\n");
              return;
            }
            
            for (const [id, session] of sessions) {
              const age = Math.round((Date.now() - session.registeredAt) / 1000);
              const lastSeen = Math.round((Date.now() - session.lastHeartbeat) / 1000);
              
              console.log(`  ✅ ${session.projectName}`);
              console.log(`     Version: Unity ${session.unityVersion}`);
              console.log(`     Platform: ${session.platform}`);
              console.log(`     Session: ${id}`);
              console.log(`     Connected: ${age}s ago`);
              console.log(`     Last seen: ${lastSeen}s ago`);
              console.log(`     Pending: ${session.pendingCommands.length} commands\n`);
            }
          });
      },
      { commands: ["unity"] }
    );
    
    logger.info("[Unity] Plugin loaded - HTTP endpoints at /unity/*");
  },
};

export default plugin;
```

### extension/openclaw.plugin.json

```json
{
  "id": "unity",
  "name": "Unity Bridge",
  "description": "Connect Unity Editor to OpenClaw AI assistant",
  "configSchema": {
    "type": "object",
    "additionalProperties": false,
    "properties": {
      "enabled": {
        "type": "boolean",
        "default": true
      }
    }
  },
  "uiHints": {
    "enabled": {
      "label": "Enable Unity Bridge"
    }
  }
}
```

### extension/package.json

```json
{
  "name": "unity",
  "version": "1.3.9",
  "description": "OpenClaw Unity Bridge Plugin",
  "main": "index.ts",
  "type": "module",
  "openclaw": {
    "extensions": ["./index.ts"]
  }
}
```

### scripts/install-extension.sh

```shell
#!/bin/bash
# Install OpenClaw Unity Gateway Extension
# Usage: ./install-extension.sh

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
EXTENSION_SRC="$SKILL_DIR/extension"
EXTENSION_DST="$HOME/.openclaw/extensions/unity"

# Check source exists
if [ ! -d "$EXTENSION_SRC" ]; then
    echo "❌ Extension source not found: $EXTENSION_SRC"
    exit 1
fi

# Create destination if needed
mkdir -p "$EXTENSION_DST"

# Copy extension files
cp -r "$EXTENSION_SRC"/* "$EXTENSION_DST"/

echo "✅ Unity extension installed to: $EXTENSION_DST"
echo ""
echo "Files:"
ls -la "$EXTENSION_DST"
echo ""
echo "Next: Restart OpenClaw gateway"
echo "  openclaw gateway restart"
```

