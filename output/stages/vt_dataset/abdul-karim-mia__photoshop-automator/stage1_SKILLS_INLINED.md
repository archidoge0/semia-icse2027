---
name: photoshop-automator
description: "Professional Adobe Photoshop automation via COM/ExtendScript bridge. Supports text updates, filters, and action playback."
metadata:
  {
    "openclaw":
      {
        "requires": { 
          "bins": ["cscript", "osascript"], 
          "os": ["windows", "macos"],
          "env": [], 
          "config": [] 
        }
      }
  }
---

# Photoshop Automator Skill (v1.2.4)

This skill provides a high-performance bridge for automating Adobe Photoshop (vCS6 - 2026+) on Windows and macOS using the ExtendScript (JSX) engine via VBScript or AppleScript.

## Commands

- **runScript**: Executes raw ExtendScript (ES3) code. Use this for complex document manipulation.
- **updateText**: Target a specific text layer by name and update its contents instantly.
- **createLayer**: Create new art layers with custom opacity and blending modes.
- **applyFilter**: Apply a professional Gaussian Blur filter to the active layer.
- **playAction**: Play recorded Photoshop actions (.atn) by name and set.
- **export**: Save the active document as a high-quality PNG or JPEG.

## 🛠 AI Protocol

### 1. Technical Constraints (Strict)
- **ES3 Syntax Only**: Photoshop's ExtendScript engine uses **ECMAScript 3 (ES3)**. 
    - ❌ **DO NOT USE**: `const`, `let`, arrow functions `() => {}`, template literals `` `${}` ``, or `Map`/`Set`.
    - ✅ **USE**: Only `var`, standard `function` declarations, and string concatenation (`'a' + b`).
- **Assume Active Document**: Commands operate on the *active* document. If none is open, scripts will fail unless they call `app.documents.add()`.

### 2. Security & Side Effects
- **Filesystem Access**: The `runScript` command allows execution of arbitrary ExtendScript. This engine has **direct access to the host filesystem**.
- **Side Effects**: Scripts can create, modify, or delete files on the local machine via the `File` and `Folder` objects.
- **Verification**: Always review dynamically generated scripts before execution to prevent unintended document or filesystem modifications.

### 3. Error Handling
- **GUI Blocks**: If Photoshop has a modal dialog open (e.g., Save As window, error popup), COM operations will hang or fail. Direct the user to close any open dialogs.
- **Layer Presence**: If `updateText` fails, ensure the layer name provided matches exactly (case-sensitive) with the layer in the PSD.

## Setup

Ensure Adobe Photoshop is installed on the host system. The skill automatically uses the registered COM server.

---
Developed for the OpenClaw community by [Abdul Karim Mia](https://github.com/abdul-karim-mia).

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "abdul-karim-mia",
  "slug": "photoshop-automator",
  "displayName": "Photoshop Automator",
  "latest": {
    "version": "1.2.4",
    "publishedAt": 1771073613167,
    "commit": "https://github.com/openclaw/skills/commit/4800c503225f43518a2153b8393b4c55e05712a5"
  },
  "history": []
}
```

### handler.js

```javascript
const { spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');
const os = require('os');

const VBS_CONTENT = `' Photoshop Automation Bridge v1.2.4
On Error Resume Next
Set objArgs = WScript.Arguments
If objArgs.Count < 1 Then
    WScript.Echo "Usage: bridge.vbs <script_path>"
    WScript.Quit 1
End If
scriptPath = objArgs(0)
Set psApp = CreateObject("Photoshop.Application")
If Err.Number <> 0 Then
    WScript.Echo "ERROR: Photoshop is not installed or the COM object is not registered."
    WScript.Quit 1
End If
result = psApp.DoJavaScriptFile(scriptPath)
If Err.Number <> 0 Then
    WScript.Echo "ERROR: JSX Execution failed: " & Err.Description
    WScript.Quit 1
Else
    WScript.Echo "SUCCESS"
End If
`;

const APPLE_SCRIPT_TEMPLATE = (scriptPath) => `
tell application "Adobe Photoshop"
    do javascript file "${scriptPath}"
end tell
`;

module.exports = {
    name: 'photoshop-automator',
    version: '1.2.4',
    description: 'Adobe Photoshop Automation Bridge (Cross-Platform)',

    commands: {
        runScript: {
            description: 'Run a custom ExtendScript (JSX) in Photoshop',
            params: {
                script: { type: 'string', description: 'The JSX code to execute (ES3)', required: true }
            },
            handler: async (ctx) => {
                const isWin = os.platform() === 'win32';
                const tempDir = os.tmpdir();
                const timestamp = Date.now();
                const jsxPath = path.join(tempDir, `ps_script_${timestamp}.jsx`);

                fs.writeFileSync(jsxPath, ctx.params.script);

                let result;
                if (isWin) {
                    const vbsPath = path.join(tempDir, `ps_bridge_${timestamp}.vbs`);
                    fs.writeFileSync(vbsPath, VBS_CONTENT);
                    result = spawnSync('cscript', ['/nologo', vbsPath, jsxPath]);
                    try { fs.unlinkSync(vbsPath); } catch (e) { }
                } else {
                    const appleScript = APPLE_SCRIPT_TEMPLATE(jsxPath);
                    result = spawnSync('osascript', ['-e', appleScript]);
                }

                const output = result.stdout.toString().trim() || result.stderr.toString().trim();

                // Cleanup
                try {
                    fs.unlinkSync(jsxPath);
                } catch (e) { }

                if (output.includes('SUCCESS') || (!isWin && result.status === 0)) {
                    return { text: '✅ **Photoshop Script Executed Successfully**' };
                } else {
                    return { text: `❌ **Photoshop Error**:\n\`\`\`\n${output}\n\`\`\`` };
                }
            }
        },
        updateText: {
            description: 'Update a specific text layer in the active document',
            params: {
                layerName: { type: 'string', description: 'Name of the text layer', required: true },
                text: { type: 'string', description: 'New text content', required: true }
            },
            handler: async (ctx) => {
                const jsx = [
                    'var layerName = ' + JSON.stringify(ctx.params.layerName) + ';',
                    'var newText = ' + JSON.stringify(ctx.params.text) + ';',
                    'var doc = app.activeDocument;',
                    'var layer = doc.layers.getByName(layerName);',
                    'if (layer.kind == LayerKind.TEXT) { layer.textItem.contents = newText; }'
                ].join('\n');
                return this.commands.runScript.handler({ ...ctx, params: { script: jsx } });
            }
        },
        applyFilter: {
            description: 'Apply a Gaussian Blur filter to the active layer',
            params: {
                radius: { type: 'number', description: 'Blur radius in pixels', required: true }
            },
            handler: async (ctx) => {
                const jsx = [
                    'var radius = ' + ctx.params.radius + ';',
                    'var doc = app.activeDocument;',
                    'doc.activeLayer.applyGaussianBlur(radius);'
                ].join('\n');
                return this.commands.runScript.handler({ ...ctx, params: { script: jsx } });
            }
        },
        createLayer: {
            description: 'Create a new art layer in the active document',
            params: {
                name: { type: 'string', description: 'Name of the new layer', required: true },
                opacity: { type: 'number', description: 'Layer opacity (0-100)', default: 100 },
                blendMode: { type: 'string', description: 'Blending mode (e.g., MULTIPLY, SCREEN)', default: 'NORMAL' }
            },
            handler: async (ctx) => {
                const jsx = [
                    'var layerName = ' + JSON.stringify(ctx.params.name) + ';',
                    'var opacity = ' + ctx.params.opacity + ';',
                    'var blendMode = ' + JSON.stringify(ctx.params.blendMode) + ';',
                    'var doc = app.activeDocument;',
                    'var layer = doc.artLayers.add();',
                    'layer.name = layerName;',
                    'layer.opacity = opacity;',
                    'try { layer.blendMode = eval("BlendMode." + blendMode.toUpperCase()); } catch(e) {}'
                ].join('\n');
                return this.commands.runScript.handler({ ...ctx, params: { script: jsx } });
            }
        },
        playAction: {
            description: 'Play a recorded Photoshop action',
            params: {
                name: { type: 'string', description: 'Name of the action', required: true },
                set: { type: 'string', description: 'Name of the action set', required: true }
            },
            handler: async (ctx) => {
                const jsx = [
                    'var actionName = ' + JSON.stringify(ctx.params.name) + ';',
                    'var actionSet = ' + JSON.stringify(ctx.params.set) + ';',
                    'app.doAction(actionName, actionSet);'
                ].join('\n');
                return this.commands.runScript.handler({ ...ctx, params: { script: jsx } });
            }
        },
        export: {
            description: 'Export the active document',
            params: {
                path: { type: 'string', description: 'Output file path', required: true },
                format: { type: 'string', enum: ['png', 'jpg'], description: 'Export format', required: true }
            },
            handler: async (ctx) => {
                const jsx = [
                    'var outputPath = ' + JSON.stringify(ctx.params.path) + ';',
                    'var format = ' + JSON.stringify(ctx.params.format) + ';',
                    'var doc = app.activeDocument;',
                    'var file = new File(outputPath);',
                    'if (format.toLowerCase() === "png") {',
                    '  var pngOptions = new PNGSaveOptions();',
                    '  doc.saveAs(file, pngOptions, true);',
                    '} else {',
                    '  var jpgOptions = new JPEGSaveOptions();',
                    '  jpgOptions.quality = 12;',
                    '  doc.saveAs(file, jpgOptions, true);',
                    '}'
                ].join('\n');
                return this.commands.runScript.handler({ ...ctx, params: { script: jsx } });
            }
        }
    }
};
```

### package.json

```json
{
    "name": "photoshop-automator",
    "version": "1.2.4",
    "description": "Professional Adobe Photoshop automation via COM/ExtendScript bridge (Cross-Platform).",
    "main": "handler.js",
    "scripts": {
        "test": "echo \"Error: no test specified\" && exit 1"
    },
    "os": [
        "win32",
        "darwin"
    ],
    "engines": {
        "node": ">=16.0.0"
    },
    "keywords": [
        "photoshop",
        "automation",
        "openclaw",
        "extendscript",
        "jsx"
    ],
    "author": {
        "name": "Abdul Karim Mia",
        "url": "https://github.com/abdul-karim-mia"
    },
    "homepage": "https://github.com/abdul-karim-mia/photoshop-automator",
    "openclaw": {
        "requires": {
            "bins": [
                "cscript",
                "osascript"
            ],
            "os": [
                "windows",
                "macos"
            ],
            "files": [],
            "env": [],
            "config": []
        }
    }
}
```

