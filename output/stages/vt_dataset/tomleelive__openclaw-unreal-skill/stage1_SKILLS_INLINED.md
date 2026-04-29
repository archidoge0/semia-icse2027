# OpenClaw Unreal Plugin
version: 1.0.0

MCP skill for controlling Unreal Engine Editor via OpenClaw.

## Connection Modes

### Mode A: OpenClaw Gateway (Remote)
The plugin connects to OpenClaw Gateway via HTTP polling. Works automatically when Gateway is running.

### Mode B: MCP Direct (Claude Code / Cursor)
The plugin runs an embedded HTTP server on port **27184**. Use the included MCP bridge:

```bash
# Claude Code
claude mcp add unreal -- node /path/to/Plugins/OpenClaw/MCP~/index.js

# Cursor — add to .cursor/mcp.json
{"mcpServers":{"unreal":{"command":"node","args":["/path/to/Plugins/OpenClaw/MCP~/index.js"]}}}
```

Both modes run simultaneously.

## Editor Panel

**Window → OpenClaw Unreal Plugin** — opens a dockable tab with:
- Connection status indicator
- MCP server info (address, protocol)
- Connect / Disconnect buttons
- Live log of tool calls and messages

## Tools

### Level
- `level.getCurrent` — current level name
- `level.list` — all levels in project
- `level.open` — open level by name
- `level.save` — save current level

### Actor
- `actor.find` — find by name/class
- `actor.getAll` — list all actors
- `actor.create` — create actors: StaticMeshActor (Cube, Sphere, Cylinder, Cone), PointLight, Camera
- `actor.delete` — delete by name
- `actor.getData` — detailed actor info
- `actor.setProperty` — set properties via UE reflection system

### Transform
- `transform.getPosition` / `transform.setPosition`
- `transform.getRotation` / `transform.setRotation`
- `transform.getScale` / `transform.setScale`

> Transform tools require a valid RootComponent (works on StaticMeshActor, PointLight, etc. — not on bare Actor).

### Component
- `component.get` — get component data
- `component.add` — add component (not yet implemented)
- `component.remove` — remove component (not yet implemented)

### Editor
- `editor.play` — start PIE (uses RequestPlaySession)
- `editor.stop` — stop PIE
- `editor.pause` / `editor.resume` — pause/resume PIE
- `editor.getState` — current editor state

### Debug
- `debug.hierarchy` — actor hierarchy tree
- `debug.screenshot` — capture editor viewport
- `debug.log` — write to output log

### Input
- `input.simulateKey` — simulate key press
- `input.simulateMouse` — simulate mouse
- `input.simulateAxis` — simulate axis

### Asset
- `asset.list` — list assets at path
- `asset.import` — import asset (not yet implemented)

### Console
- `console.execute` — run console command
- `console.getLogs` — read project log file; params: `count` (number of lines), `filter` (text filter)

### Blueprint
- `blueprint.list` — list blueprints
- `blueprint.open` — open blueprint (not yet implemented)

## Troubleshooting

### Stale binaries / plugin not loading

Clear the build cache and restart the editor:

```bash
rm -rf YourProject/Plugins/OpenClaw/Binaries YourProject/Plugins/OpenClaw/Intermediate
```

### Connection issues

- Ensure OpenClaw Gateway is running: `openclaw gateway status`
- Check the Editor Panel log for errors
- Verify the MCP port is not blocked by firewall

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to OpenClaw Unreal Skill will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-02-15

### Added
- MCP Direct mode support (embedded HTTP server on port 27184)
- Claude Code / Cursor integration guide (`claude mcp add unreal`)
- Editor Panel documentation (Window → OpenClaw Unreal Plugin)
- MCP connection test cases (Mode A: Gateway, Mode B: Direct)

### Changed
- Synchronized with Unreal Plugin v1.3.0
- Updated tool count to 36 (from 40+)
- actor.create now defaults to StaticMeshActor (Cube, Sphere, Cylinder, Cone)
- actor.setProperty implemented via UE reflection system
- console.getLogs implemented with count/filter params
- editor.play uses RequestPlaySession (UE 5.7)
- editor.stop uses RequestEndPlayMap (fixes TaskGraph crash)

### Fixed
- Transform tools now work on dynamically created actors (StaticMeshActor has RootComponent)
- component.get accepts both `name` and `actor` params

## [0.9.4] - 2026-02-10

### Documentation
- Synchronized with Unreal Plugin v0.9.4
- Added UE 5.7 compatibility notes
- Added macOS Gatekeeper troubleshooting guide

## [0.9.3] - 2026-02-10

### Changed
- Synchronized with Unreal Plugin v0.9.3

## [0.9.2] - 2026-02-10

### Changed
- Rewrote extension to use OpenClaw Gateway SDK pattern
- Changed to `/unreal/*` endpoint structure
- Added toolCallId/arguments pattern (unified with Unity/Godot)
- Added 204 response for empty poll
- Added GetToolCount for registration

## [0.9.1] - 2026-02-10

### Added
- Added `disableModelInvocation` security documentation
- Added Korean documentation (SKILL_KO.md, README_KO.md)

### Fixed
- Added `openclaw.plugin.json` for gateway extension loading

## [0.9.0] - 2026-02-10

### Added
- Initial release
- Extension for OpenClaw Gateway integration
- Support for 40+ Unreal Editor tools
- HTTP endpoint handlers for plugin communication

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

# 🦞 OpenClaw Unreal Skill

OpenClaw skill for Unreal Engine integration. Works with the [OpenClaw Unreal Plugin](https://github.com/openclaw/openclaw-unreal-plugin).

## ⚠️ Disclaimer

This software is in **beta**. Use at your own risk.

- Always backup your project before using
- Test in a separate project first
- The authors are not responsible for any data loss or project corruption

See [LICENSE](LICENSE.md) for full terms.

## Installation

```bash
# Clone or copy to OpenClaw workspace
cp -r openclaw-unreal-skill ~/.openclaw/workspace/skills/unreal-plugin
```

## Structure

```
openclaw-unreal-skill/
├── extension/
│   ├── index.ts       # Tool definitions and handlers
│   └── package.json   # Extension metadata
├── scripts/           # Helper scripts
├── SKILL.md           # Skill documentation
├── README.md          # This file
└── LICENSE            # MIT License
```

## Usage

Once installed, the skill is automatically loaded by OpenClaw. Use natural language to interact with Unreal Editor:

- "Show me the level hierarchy"
- "Create a cube at position 100, 200, 50"
- "Start play mode"
- "Take a screenshot"
- "Move the player start to the origin"

## Requirements

1. OpenClaw Gateway running
2. Unreal Engine project with OpenClaw Plugin installed
3. Plugin connected to gateway

## Tools

See [SKILL.md](SKILL.md) for complete tool documentation.

## License

MIT License

### README_KO.md

# 🦞 OpenClaw Unreal Skill

Unreal Engine 통합을 위한 OpenClaw 스킬. [OpenClaw Unreal Plugin](https://github.com/openclaw/openclaw-unreal-plugin)과 함께 작동합니다.

## 설치

```bash
# OpenClaw workspace에 복제 또는 복사
cp -r openclaw-unreal-skill ~/.openclaw/workspace/skills/unreal-plugin
```

## 구조

```
openclaw-unreal-skill/
├── extension/
│   ├── index.ts       # 도구 정의 및 핸들러
│   └── package.json   # Extension 메타데이터
├── scripts/           # 헬퍼 스크립트
├── SKILL.md           # 스킬 문서 (영문)
├── SKILL_KO.md        # 스킬 문서 (한국어)
├── README.md          # 영문 README
├── README_KO.md       # 한국어 README (이 파일)
└── LICENSE            # MIT 라이선스
```

## 사용법

설치 후 스킬은 OpenClaw에 의해 자동으로 로드됩니다. 자연어로 Unreal Editor와 상호작용:

- "레벨 계층 구조를 보여줘"
- "위치 100, 200, 50에 큐브 만들어"
- "플레이 모드 시작해"
- "스크린샷 찍어"
- "플레이어 스타트를 원점으로 옮겨"

## 요구 사항

1. OpenClaw Gateway 실행 중
2. OpenClaw Plugin이 설치된 Unreal Engine 프로젝트
3. Gateway에 연결된 플러그인

## 도구

전체 도구 문서는 [SKILL_KO.md](SKILL_KO.md) 참조.

## 라이선스

MIT 라이선스

### SKILL_KO.md

# OpenClaw Unreal Skill

OpenClaw AI 어시스턴트를 통해 Unreal Editor를 제어합니다.

## 개요

이 스킬은 OpenClaw Unreal Plugin을 통해 AI 지원 Unreal Engine 개발을 가능하게 합니다. 플러그인은 HTTP 폴링 (`/unreal/*` 엔드포인트)을 통해 OpenClaw Gateway와 통신합니다.

## 아키텍처

```
┌──────────────────┐     HTTP      ┌─────────────────────┐
│  OpenClaw        │ ←──────────→  │  Unreal Editor      │
│  Gateway:18789   │  /unreal/*    │  (C++ Plugin)       │
└──────────────────┘               └─────────────────────┘
         ↑
         │ Extension
┌──────────────────┐
│  extension/      │
│  index.ts        │
└──────────────────┘
```

## 사전 요구 사항

1. Unreal Engine 5.x 프로젝트
2. 프로젝트에 OpenClaw Unreal Plugin 설치
3. OpenClaw Gateway 실행 중 (기본 포트: 18789)

## 설치

### 플러그인 설치

1. `openclaw-unreal-plugin` 폴더를 프로젝트의 `Plugins` 디렉토리에 복사
2. Unreal Editor 재시작
3. Edit → Plugins → OpenClaw에서 플러그인 활성화
4. Window → OpenClaw에서 연결 상태 확인

### 스킬 설치

```bash
# 스킬을 OpenClaw workspace에 복사
cp -r openclaw-unreal-skill ~/.openclaw/workspace/skills/unreal-plugin
```

## 사용 가능한 도구

### Level 관리
- `level.getCurrent` - 현재 레벨 정보 가져오기
- `level.list` - 모든 레벨 나열
- `level.open` - 경로로 레벨 열기
- `level.save` - 현재 레벨 저장

### Actor 조작
- `actor.find` - 이름으로 Actor 찾기
- `actor.getAll` - 모든 Actor 가져오기
- `actor.create` - 새 Actor 스폰 (Cube, PointLight, Camera 등)
- `actor.delete` / `actor.destroy` - Actor 제거
- `actor.getData` - Actor 상세 정보 가져오기
- `actor.setProperty` - Actor 속성 수정

### Transform
- `transform.getPosition` / `setPosition`
- `transform.getRotation` / `setRotation`
- `transform.getScale` / `setScale`

### Component
- `component.get` - Actor 컴포넌트 가져오기
- `component.add` - 컴포넌트 추가
- `component.remove` - 컴포넌트 제거

### Editor 제어
- `editor.play` - PIE (Play In Editor) 시작
- `editor.stop` - PIE 중지
- `editor.pause` / `resume` - 게임플레이 일시정지/재개
- `editor.getState` - 플레이 중인지 에디팅 중인지 확인

### Debug
- `debug.hierarchy` - World Outliner 트리
- `debug.screenshot` - 뷰포트 캡처
- `debug.log` - Output에 메시지 로그

### Input 시뮬레이션
- `input.simulateKey` - 키보드 입력 (W, A, S, D, Space 등)
- `input.simulateMouse` - 마우스 클릭/이동/스크롤
- `input.simulateAxis` - 게임패드/축 입력

### 에셋
- `asset.list` - 콘텐츠 브라우저 탐색
- `asset.import` - 외부 에셋 임포트

### 콘솔
- `console.execute` - 콘솔 명령 실행
- `console.getLogs` - Output 로그 메시지 가져오기

### Blueprint
- `blueprint.list` - 프로젝트의 블루프린트 나열
- `blueprint.open` - 에디터에서 블루프린트 열기

## 사용 예제

```
사용자: 위치 (100, 200, 50)에 큐브 만들어
AI: [unreal_execute tool="actor.create" parameters={type:"Cube", x:100, y:200, z:50} 사용]

사용자: 플레이어 스타트를 센터로 옮겨
AI: [unreal_execute tool="actor.find" parameters={name:"PlayerStart"} 사용]
    [unreal_execute tool="transform.setPosition" parameters={name:"PlayerStart", x:0, y:0, z:0} 사용]

사용자: 스크린샷 찍어
AI: [unreal_execute tool="debug.screenshot" 사용]

사용자: 게임 시작해
AI: [unreal_execute tool="editor.play" 사용]
```

## 설정

프로젝트 루트에 `openclaw.json` 생성 (선택사항):

```json
{
  "host": "127.0.0.1",
  "port": 18789,
  "autoConnect": true
}
```

또는 `~/.openclaw/unreal-plugin.json`에 전역 설정.

## HTTP 엔드포인트

Extension이 OpenClaw Gateway에 등록하는 엔드포인트:

| 엔드포인트 | 메서드 | 설명 |
|-----------|--------|------|
| `/unreal/register` | POST | 새 세션 등록 |
| `/unreal/poll` | GET | 대기 중인 명령 폴링 |
| `/unreal/heartbeat` | POST | 세션 유지 |
| `/unreal/result` | POST | 도구 실행 결과 전송 |
| `/unreal/status` | GET | 모든 세션 상태 조회 |

## 문제 해결

### 플러그인 연결 안됨
- `[OpenClaw]` 메시지에 대해 Output Log 확인
- Gateway 실행 확인: `openclaw gateway status`
- 포트 18789 접근 가능 확인
- Window → OpenClaw에서 연결 상태 확인 시도

### 세션 만료
- 플러그인이 세션 만료 시 자동 재연결
- Gateway 재시작 여부 확인

### 도구 작동 안함
- 플러그인 활성화 확인 (Edit → Plugins)
- 레벨 Actor 수정 시 PIE 상태가 아닌지 확인
- Actor 이름이 정확히 일치하는지 확인 (대소문자 구분)

## 🔐 보안: 모델 호출 설정

ClawHub에 퍼블리시할 때 `disableModelInvocation`을 설정할 수 있습니다:

| 설정 | AI 자동 호출 | 사용자 명시적 요청 |
|------|-------------|------------------|
| `false` (기본값) | ✅ 허용 | ✅ 허용 |
| `true` | ❌ 차단 | ✅ 허용 |

### 권장: **`false`** (기본값)

**이유:** Unreal 작업 중 AI가 자율적으로 Actor 계층 확인, 스크린샷, 컴포넌트 검사 등 보조 작업을 수행하는 것이 유용함.

**`true` 사용 시기:** 민감한 도구 (결제, 삭제, 메시지 전송 등)에 적합

## CLI 명령

```bash
# Unreal 연결 상태 확인
openclaw unreal status
```

## 라이선스

MIT 라이선스 - LICENSE 파일 참조


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tomleelive",
  "slug": "openclaw-unreal-skill",
  "displayName": "Unreal Skill",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771085005447,
    "commit": "https://github.com/openclaw/skills/commit/1704340e71b499d658d13d9db3c1cdd7982f1599"
  },
  "history": [
    {
      "version": "0.9.5",
      "publishedAt": 1770801103437,
      "commit": "https://github.com/openclaw/skills/commit/8ff6c486c60352769cf647a0d508a07f9517f350"
    }
  ]
}
```

### extension/index.ts

```typescript
/**
 * OpenClaw Unreal Plugin
 * Connects Unreal Engine 5.x Editor to OpenClaw AI assistant via HTTP
 */

import type { IncomingMessage, ServerResponse } from "node:http";
import type { OpenClawPluginApi } from "openclaw/plugin-sdk";

interface UnrealSession {
  sessionId: string;
  registeredAt: number;
  lastHeartbeat: number;
  projectName: string;
  engineVersion: string;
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

// Store active Unreal sessions
const sessions = new Map<string, UnrealSession>();

// Generate unique ID
function generateId(): string {
  return `unreal_${Date.now()}_${Math.random().toString(36).substring(2, 9)}`;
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

// HTTP Handler for Unreal endpoints
async function handleUnrealHttpRequest(
  req: IncomingMessage,
  res: ServerResponse
): Promise<boolean> {
  const url = new URL(req.url ?? "/", "http://localhost");
  const path = url.pathname;
  
  // Only handle /unreal/* paths
  if (!path.startsWith("/unreal/")) {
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
  
  const endpoint = path.replace("/unreal/", "");
  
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
        const session: UnrealSession = {
          sessionId,
          registeredAt: Date.now(),
          lastHeartbeat: Date.now(),
          projectName: project || "Unknown",
          engineVersion: version || "Unknown",
          platform: platform || "UnrealEditor",
          toolCount: tools || 0,
          pendingCommands: [],
          results: new Map(),
        };
        
        sessions.set(sessionId, session);
        console.log(`[Unreal] Registered: ${project} (UE ${version}) - Session: ${sessionId}`);
        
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
        console.log(`[Unreal] Tool result received for: ${toolCallId}`);
        
        sendJson(res, 200, { ok: true });
        return true;
      }
      
      case "status": {
        const activeSessions = Array.from(sessions.values()).map(s => ({
          sessionId: s.sessionId,
          project: s.projectName,
          version: s.engineVersion,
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
    console.error("[Unreal] HTTP error:", err);
    sendJson(res, 500, { error: err.message });
    return true;
  }
}

const plugin = {
  id: "unreal",
  name: "Unreal Plugin",
  description: "Connect Unreal Engine 5.x Editor to OpenClaw AI assistant",
  
  register(api: OpenClawPluginApi) {
    const logger = api.logger;
    
    // Cleanup timer
    setInterval(cleanupStaleSessions, 30000);
    
    // Register HTTP handler
    api.registerHttpHandler(handleUnrealHttpRequest);
    
    // ===== Agent Tools =====
    
    // Tool: Execute an Unreal command
    api.registerTool({
      name: "unreal_execute",
      description: "Execute a tool in the connected Unreal Editor. Available tools: level.getCurrent, level.list, level.open, level.save, actor.find, actor.getAll, actor.create, actor.delete, actor.getData, actor.setProperty, transform.getPosition, transform.setPosition, transform.getRotation, transform.setRotation, transform.getScale, transform.setScale, component.get, component.add, component.remove, editor.play, editor.stop, editor.pause, editor.resume, editor.getState, debug.hierarchy, debug.screenshot, debug.log, input.simulateKey, input.simulateMouse, input.simulateAxis, asset.list, asset.import, console.execute, console.getLogs, blueprint.list, blueprint.open, and more.",
      parameters: {
        type: "object" as const,
        properties: {
          tool: { type: "string" as const, description: "The Unreal tool to execute (e.g., 'debug.hierarchy', 'actor.find')" },
          parameters: { type: "object" as const, description: "Parameters for the tool (varies by tool)" },
          sessionId: { type: "string" as const, description: "Optional: specific Unreal session ID" },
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
            error: "Missing 'tool' parameter. Specify which Unreal tool to execute (e.g., 'debug.hierarchy', 'actor.find').",
          });
        }
        
        // Find session
        let session: UnrealSession | undefined;
        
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
            error: "No Unreal session connected. Make sure Unreal Editor is running with OpenClaw plugin enabled (Window > OpenClaw).",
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
        
        logger.info(`[Unreal] Queued command: ${tool} (request: ${requestId})`);
        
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
          error: "Timeout waiting for Unreal response. Make sure the OpenClaw plugin is enabled in Unreal Editor (Window > OpenClaw).",
        });
      },
    });
    
    // Tool: List Unreal sessions
    api.registerTool({
      name: "unreal_sessions",
      description: "List all connected Unreal Editor sessions",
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
          version: s.engineVersion,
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
        const unrealCmd = program
          .command("unreal")
          .description("Unreal Plugin commands");
        
        unrealCmd
          .command("status")
          .description("Show Unreal connection status")
          .action(() => {
            console.log("\n🎮 Unreal Plugin Status\n");
            
            if (sessions.size === 0) {
              console.log("  No Unreal sessions connected.\n");
              console.log("  To connect Unreal:");
              console.log("  1. Copy OpenClaw plugin to Plugins/ folder");
              console.log("  2. Enable in Edit > Plugins > OpenClaw");
              console.log("  3. Open Window > OpenClaw to connect\n");
              return;
            }
            
            for (const [id, session] of sessions) {
              const age = Math.round((Date.now() - session.registeredAt) / 1000);
              const lastSeen = Math.round((Date.now() - session.lastHeartbeat) / 1000);
              
              console.log(`  ✅ ${session.projectName}`);
              console.log(`     Engine: UE ${session.engineVersion}`);
              console.log(`     Platform: ${session.platform}`);
              console.log(`     Session: ${id}`);
              console.log(`     Connected: ${age}s ago`);
              console.log(`     Last seen: ${lastSeen}s ago`);
              console.log(`     Pending: ${session.pendingCommands.length} commands\n`);
            }
          });
      },
      { commands: ["unreal"] }
    );
    
    logger.info("[Unreal] Plugin loaded - HTTP endpoints at /unreal/*");
  },
};

export default plugin;
```

### extension/openclaw.plugin.json

```json
{
  "id": "unreal",
  "name": "Unreal Plugin",
  "description": "Connect Unreal Engine 5.x Editor to OpenClaw AI assistant",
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
      "label": "Enable Unreal Plugin"
    }
  }
}
```

### extension/package.json

```json
{
  "name": "unreal",
  "version": "0.9.5",
  "description": "OpenClaw Unreal Plugin - Connect UE5 to OpenClaw AI",
  "main": "index.ts",
  "type": "module",
  "author": "OpenClaw",
  "license": "MIT",
  "openclaw": {
    "extensions": ["./index.ts"]
  }
}
```

