---
name: desktop-control
description: Control desktop applications on Windows — launch, close, focus, resize, move windows, simulate keyboard/mouse input, manage processes, control VSCode, read clipboard, and capture screen info. Use when the user wants to interact with any running program, switch windows, type text, press shortcuts, open files in VSCode, manage running processes, or get system display information.
---

# Desktop Control — Full Windows Application Control

## Publish-only note (ClawHub)
This Publish package includes scripts as `.ps1.txt` because Publish only accepts text files.
After download, rename each `*.ps1.txt` to `*.ps1` and place them in a `scripts/` folder to use the skill.

Control any desktop application on this Windows machine. Launch programs, manage windows, simulate input, control VSCode, and monitor processes — all via PowerShell scripts.

## CRITICAL: Script Location

All scripts are located relative to this skill folder:

```
SKILL_DIR = ~/.openclaw/workspace/skills/desktop-control/scripts
```

When running scripts, always use the full path:
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/<script>.ps1" -Action <action> [params]
```

## IMPORTANT: Safety Rules

1. **Before closing windows** — Ask user for confirmation if the window might have unsaved work
2. **Before killing processes** — Always confirm with user unless they explicitly asked to kill it
3. **Before sending input** — Make sure the correct window is focused first
4. **Clipboard** — Warn user if you are overwriting clipboard content

---

## Action Reference

### 1. Window Management (`app-control.ps1`)

Manage application windows — launch, close, focus, resize, move, snap.

#### List all visible windows
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/app-control.ps1" -Action list-windows
```
Returns: PID, window title, position (X,Y), size (W×H), state (Normal/Minimized/Maximized)

#### Launch an application
```powershell
# By name (searches PATH and common locations)
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/app-control.ps1" -Action launch -Target "notepad"

# By full path
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/app-control.ps1" -Action launch -Target "C:\Program Files\MyApp\app.exe"

# With arguments
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/app-control.ps1" -Action launch -Target "code" -Arguments "C:\Users\ibach\project"
```

#### Focus (bring to foreground)
```powershell
# By window title (partial match)
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/app-control.ps1" -Action focus -Target "Visual Studio Code"

# By PID
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/app-control.ps1" -Action focus -ProcId 12345
```

#### Close a window gracefully
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/app-control.ps1" -Action close -Target "Notepad"
```

#### Minimize / Maximize / Restore
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/app-control.ps1" -Action minimize -Target "Visual Studio Code"
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/app-control.ps1" -Action maximize -Target "Visual Studio Code"
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/app-control.ps1" -Action restore -Target "Visual Studio Code"
```

#### Move a window
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/app-control.ps1" -Action move -Target "Notepad" -X 100 -Y 200
```

#### Resize a window
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/app-control.ps1" -Action resize -Target "Notepad" -Width 800 -Height 600
```

#### Snap a window (half-screen)
```powershell
# Options: left, right, top, bottom, topleft, topright, bottomleft, bottomright
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/app-control.ps1" -Action snap -Target "Notepad" -Position left
```

---

### 2. Input Simulation (`input-sim.ps1`)

Simulate keyboard and mouse input into any application.

**IMPORTANT:** Always focus the target window FIRST using `app-control.ps1 -Action focus` before sending input.

#### Type text
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/input-sim.ps1" -Action type-text -Text "Hello, World!"
```

#### Send keyboard shortcut
```powershell
# Common shortcuts: Ctrl+S, Ctrl+C, Ctrl+V, Ctrl+Z, Alt+F4, Ctrl+Shift+P, Win+D
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/input-sim.ps1" -Action send-keys -Keys "Ctrl+S"
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/input-sim.ps1" -Action send-keys -Keys "Ctrl+Shift+P"
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/input-sim.ps1" -Action send-keys -Keys "Alt+Tab"
```

#### Send special keys
```powershell
# Keys: Enter, Tab, Escape, Backspace, Delete, Up, Down, Left, Right, Home, End, PageUp, PageDown, F1-F12
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/input-sim.ps1" -Action send-keys -Keys "Enter"
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/input-sim.ps1" -Action send-keys -Keys "F5"
```

#### Mouse click at coordinates
```powershell
# Left click
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/input-sim.ps1" -Action mouse-click -X 500 -Y 300

# Right click
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/input-sim.ps1" -Action mouse-click -X 500 -Y 300 -Button right

# Double click
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/input-sim.ps1" -Action mouse-click -X 500 -Y 300 -DoubleClick
```

#### Move mouse
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/input-sim.ps1" -Action mouse-move -X 500 -Y 300
```

#### Scroll
```powershell
# Scroll up (positive) or down (negative)
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/input-sim.ps1" -Action mouse-scroll -Clicks 3
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/input-sim.ps1" -Action mouse-scroll -Clicks -3
```

---

### 3. VSCode Control (`vscode-control.ps1`)

Control Visual Studio Code through the `code` CLI and extensions.

#### Open a file
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/vscode-control.ps1" -Action open-file -Path "C:\Users\ibach\project\main.py"
```

#### Open a file at a specific line
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/vscode-control.ps1" -Action goto -Path "C:\Users\ibach\project\main.py" -Line 42
```

#### Open a folder/workspace
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/vscode-control.ps1" -Action open-folder -Path "C:\Users\ibach\project"
```

#### Open diff view
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/vscode-control.ps1" -Action open-diff -Path "file1.py" -Path2 "file2.py"
```

#### List installed extensions
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/vscode-control.ps1" -Action list-extensions
```

#### Install an extension
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/vscode-control.ps1" -Action install-extension -ExtensionId "ms-python.python"
```

#### Uninstall an extension
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/vscode-control.ps1" -Action uninstall-extension -ExtensionId "ms-python.python"
```

#### Open a new terminal in VSCode
```powershell
# This focuses VSCode and sends Ctrl+` to toggle terminal
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/vscode-control.ps1" -Action new-terminal
```

#### Open VSCode command palette
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/vscode-control.ps1" -Action command-palette
```

#### Run a VSCode command by name
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/vscode-control.ps1" -Action run-command -Command "workbench.action.toggleSidebarVisibility"
```

---

### 4. Process Management (`process-manager.ps1`)

Monitor and manage running processes.

#### List running processes
```powershell
# All processes
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/process-manager.ps1" -Action list

# Filter by name
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/process-manager.ps1" -Action list -Name "code"

# Top N by memory
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/process-manager.ps1" -Action list -SortBy memory -Top 10
```

#### Get detailed process info
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/process-manager.ps1" -Action info -ProcId 12345
```

#### Start a new process
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/process-manager.ps1" -Action start -Path "notepad.exe" -Arguments "C:\file.txt"
```

#### Kill a process (CONFIRM WITH USER FIRST)
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/process-manager.ps1" -Action kill -ProcId 12345
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/process-manager.ps1" -Action kill -Name "notepad"
```

#### Monitor process resource usage
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/process-manager.ps1" -Action monitor -ProcId 12345 -Duration 10
```

---

### 5. Screen & System Info (`screen-info.ps1`)

Get display information, window details, clipboard, and screenshots.

#### List displays/monitors
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/screen-info.ps1" -Action displays
```

#### Get active (focused) window info
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/screen-info.ps1" -Action active-window
```

#### Get detailed window info
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/screen-info.ps1" -Action window-info -Target "Visual Studio Code"
```

#### Take a screenshot
```powershell
# Full screen
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/screen-info.ps1" -Action screenshot -OutputPath "$HOME/screenshot.png"

# Specific window
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/screen-info.ps1" -Action screenshot -Target "Notepad" -OutputPath "$HOME/notepad-screenshot.png"
```

#### Read clipboard
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/screen-info.ps1" -Action clipboard-get
```

#### Set clipboard text
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/screen-info.ps1" -Action clipboard-set -Text "Text to copy"
```

#### Get system info (uptime, OS, resolution)
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME/.openclaw/workspace/skills/desktop-control/scripts/screen-info.ps1" -Action system-info
```

---

## Common Workflows

### Open a file in VSCode and navigate to a specific line
```
1. vscode-control.ps1 -Action goto -Path "C:\path\to\file.py" -Line 42
```

### Type something into a specific application
```
1. app-control.ps1 -Action focus -Target "Notepad"
2. input-sim.ps1 -Action type-text -Text "Hello World"
```

### Save the current document in any app
```
1. app-control.ps1 -Action focus -Target "<app name>"
2. input-sim.ps1 -Action send-keys -Keys "Ctrl+S"
```

### Arrange two windows side-by-side
```
1. app-control.ps1 -Action snap -Target "Visual Studio Code" -Position left
2. app-control.ps1 -Action snap -Target "Chrome" -Position right
```

### Kill a frozen application
```
1. process-manager.ps1 -Action list -Name "frozen-app"
   (note the PID)
2. ASK USER FOR CONFIRMATION
3. process-manager.ps1 -Action kill -ProcId <pid>
```

### Take a screenshot of a specific window
```
1. screen-info.ps1 -Action screenshot -Target "Chrome" -OutputPath "$HOME/chrome.png"
```

---

## Error Handling

- If a script returns exit code 0 → success
- If a script returns exit code 1 → error (check stderr output for details)
- If a window is not found → try `list-windows` first to get the exact title
- If `code` CLI is not found → VSCode may not be in PATH; try launching it first

## Troubleshooting

- **"Window not found"** → Use `list-windows` to see exact window titles, then match more precisely
- **"Access denied"** → Some system processes need admin rights; inform the user
- **Input not working** → Make sure the target window is focused AND in the foreground
- **VSCode CLI not found** → Try `code --version` first; if missing, launch VSCode from Start Menu

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lexylent",
  "slug": "desktop-control-win",
  "displayName": "Desktop Control (Windows)",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770841588053,
    "commit": "https://github.com/openclaw/skills/commit/f8e7a684f74e4d5eb275fe73390976e23684a949"
  },
  "history": []
}
```

### scripts/app-control.ps1.txt

```text
# ============================================================
# app-control.ps1 — Window Management for OpenClaw
# Actions: list-windows, launch, focus, close, minimize,
#          maximize, restore, move, resize, snap, help
# ============================================================

param(
    [Parameter(Mandatory=$true)]
    [ValidateSet("list-windows","launch","focus","close","minimize","maximize","restore","move","resize","snap","help")]
    [string]$Action,

    [string]$Target = "",
    [int]$ProcId = 0,
    [string]$Arguments = "",
    [int]$X = -1,
    [int]$Y = -1,
    [int]$Width = -1,
    [int]$Height = -1,
    [ValidateSet("left","right","top","bottom","topleft","topright","bottomleft","bottomright","")]
    [string]$Position = ""
)

# --- Win32 API ---
Add-Type @"
using System;
using System.Runtime.InteropServices;
using System.Text;
using System.Collections.Generic;

public class Win32Window {
    [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr hWnd);
    [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr hWnd, int nCmdShow);
    [DllImport("user32.dll")] public static extern bool MoveWindow(IntPtr hWnd, int X, int Y, int nWidth, int nHeight, bool bRepaint);
    [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr hWnd, out RECT lpRect);
    [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
    [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr hWnd);
    [DllImport("user32.dll")] public static extern bool IsIconic(IntPtr hWnd);
    [DllImport("user32.dll")] public static extern bool IsZoomed(IntPtr hWnd);
    [DllImport("user32.dll", SetLastError=true, CharSet=CharSet.Auto)]
    public static extern int GetWindowText(IntPtr hWnd, StringBuilder lpString, int nMaxCount);
    [DllImport("user32.dll")] public static extern int GetWindowTextLength(IntPtr hWnd);
    [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr hWnd, out uint lpdwProcessId);
    [DllImport("user32.dll")] public static extern bool EnumWindows(EnumWindowsProc lpEnumFunc, IntPtr lParam);
    [DllImport("user32.dll")] public static extern bool BringWindowToTop(IntPtr hWnd);
    [DllImport("user32.dll")] public static extern IntPtr SetFocus(IntPtr hWnd);
    [DllImport("user32.dll")] public static extern bool AttachThreadInput(uint idAttach, uint idAttachTo, bool fAttach);
    [DllImport("kernel32.dll")] public static extern uint GetCurrentThreadId();
    [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr hWnd, IntPtr lpdwProcessId);

    public delegate bool EnumWindowsProc(IntPtr hWnd, IntPtr lParam);

    [StructLayout(LayoutKind.Sequential)]
    public struct RECT { public int Left, Top, Right, Bottom; }

    public const int SW_HIDE = 0;
    public const int SW_NORMAL = 1;
    public const int SW_MINIMIZE = 6;
    public const int SW_MAXIMIZE = 3;
    public const int SW_RESTORE = 9;
    public const int SW_SHOW = 5;

    public static void ForceForeground(IntPtr hWnd) {
        IntPtr fg = GetForegroundWindow();
        uint fgThread = GetWindowThreadProcessId(fg, IntPtr.Zero);
        uint curThread = GetCurrentThreadId();
        if (fgThread != curThread) {
            AttachThreadInput(curThread, fgThread, true);
            BringWindowToTop(hWnd);
            ShowWindow(hWnd, SW_SHOW);
            AttachThreadInput(curThread, fgThread, false);
        }
        SetForegroundWindow(hWnd);
    }
}
"@

# --- Helpers ---
function Get-AllWindows {
    $windows = [System.Collections.ArrayList]::new()
    $callback = [Win32Window+EnumWindowsProc]{
        param($hWnd, $lParam)
        if ([Win32Window]::IsWindowVisible($hWnd)) {
            $len = [Win32Window]::GetWindowTextLength($hWnd)
            if ($len -gt 0) {
                $sb = New-Object System.Text.StringBuilder($len + 1)
                [Win32Window]::GetWindowText($hWnd, $sb, $sb.Capacity) | Out-Null
                $title = $sb.ToString()
                $wpid = [uint32]0
                [Win32Window]::GetWindowThreadProcessId($hWnd, [ref]$wpid) | Out-Null
                $rect = New-Object Win32Window+RECT
                [Win32Window]::GetWindowRect($hWnd, [ref]$rect) | Out-Null
                $state = "Normal"
                if ([Win32Window]::IsIconic($hWnd)) { $state = "Minimized" }
                elseif ([Win32Window]::IsZoomed($hWnd)) { $state = "Maximized" }
                $null = $windows.Add([PSCustomObject]@{
                    Handle = $hWnd
                    WinPID = $wpid
                    Title  = $title
                    X      = $rect.Left
                    Y      = $rect.Top
                    Width  = $rect.Right - $rect.Left
                    Height = $rect.Bottom - $rect.Top
                    State  = $state
                })
            }
        }
        return $true
    }
    [Win32Window]::EnumWindows($callback, [IntPtr]::Zero) | Out-Null
    return $windows
}

function Find-Window {
    param([string]$TitlePattern, [int]$ByProcId = 0)
    $all = Get-AllWindows
    if ($ByProcId -gt 0) {
        return $all | Where-Object { $_.WinPID -eq $ByProcId } | Select-Object -First 1
    }
    if ($TitlePattern) {
        $match = $all | Where-Object { $_.Title -eq $TitlePattern } | Select-Object -First 1
        if (-not $match) {
            $match = $all | Where-Object { $_.Title -like "*$TitlePattern*" } | Select-Object -First 1
        }
        return $match
    }
    return $null
}

function Get-ScreenSize {
    Add-Type -AssemblyName System.Windows.Forms
    $screen = [System.Windows.Forms.Screen]::PrimaryScreen.WorkingArea
    return @{ Width = $screen.Width; Height = $screen.Height; X = $screen.X; Y = $screen.Y }
}

# --- Actions ---
try {
    switch ($Action) {
        "help" {
            Write-Output @"
desktop-control / app-control.ps1
Actions:
  list-windows              List all visible windows
  launch    -Target <path>  Launch an application [-Arguments <args>]
  focus     -Target <title> Bring window to foreground [-ProcId <pid>]
  close     -Target <title> Close a window gracefully [-ProcId <pid>]
  minimize  -Target <title> Minimize a window [-ProcId <pid>]
  maximize  -Target <title> Maximize a window [-ProcId <pid>]
  restore   -Target <title> Restore a window [-ProcId <pid>]
  move      -Target <title> Move window -X <x> -Y <y>
  resize    -Target <title> Resize window -Width <w> -Height <h>
  snap      -Target <title> Snap window -Position <left|right|...>
"@
        }

        "list-windows" {
            $wins = Get-AllWindows | Where-Object { $_.Width -gt 0 -and $_.Height -gt 0 }
            $wins | ForEach-Object {
                Write-Output ("PID={0}  State={1}  Pos=({2},{3})  Size={4}x{5}  Title=""{6}""" -f $_.WinPID, $_.State, $_.X, $_.Y, $_.Width, $_.Height, $_.Title)
            }
            Write-Output ""
            Write-Output "Total: $($wins.Count) windows"
        }

        "launch" {
            if (-not $Target) { Write-Error "Missing -Target (application path or name)"; exit 1 }
            if ($Arguments) {
                $proc = Start-Process -FilePath $Target -ArgumentList $Arguments -PassThru
            } else {
                $proc = Start-Process -FilePath $Target -PassThru
            }
            Start-Sleep -Milliseconds 500
            Write-Output "Launched: $Target (PID=$($proc.Id))"
        }

        "focus" {
            $win = Find-Window -TitlePattern $Target -ByProcId $ProcId
            if (-not $win) { Write-Error "Window not found: '$Target' (ProcId=$ProcId)"; exit 1 }
            if ([Win32Window]::IsIconic($win.Handle)) {
                [Win32Window]::ShowWindow($win.Handle, [Win32Window]::SW_RESTORE) | Out-Null
            }
            [Win32Window]::ForceForeground($win.Handle)
            Write-Output "Focused: ""$($win.Title)"" (PID=$($win.WinPID))"
        }

        "close" {
            $win = Find-Window -TitlePattern $Target -ByProcId $ProcId
            if (-not $win) { Write-Error "Window not found: '$Target'"; exit 1 }
            $proc = Get-Process -Id $win.WinPID -ErrorAction SilentlyContinue
            if ($proc) {
                $proc.CloseMainWindow() | Out-Null
                Write-Output "Close signal sent: ""$($win.Title)"" (PID=$($win.WinPID))"
            } else {
                Write-Error "Process not found for PID=$($win.WinPID)"; exit 1
            }
        }

        "minimize" {
            $win = Find-Window -TitlePattern $Target -ByProcId $ProcId
            if (-not $win) { Write-Error "Window not found: '$Target'"; exit 1 }
            [Win32Window]::ShowWindow($win.Handle, [Win32Window]::SW_MINIMIZE) | Out-Null
            Write-Output "Minimized: ""$($win.Title)"""
        }

        "maximize" {
            $win = Find-Window -TitlePattern $Target -ByProcId $ProcId
            if (-not $win) { Write-Error "Window not found: '$Target'"; exit 1 }
            [Win32Window]::ShowWindow($win.Handle, [Win32Window]::SW_MAXIMIZE) | Out-Null
            Write-Output "Maximized: ""$($win.Title)"""
        }

        "restore" {
            $win = Find-Window -TitlePattern $Target -ByProcId $ProcId
            if (-not $win) { Write-Error "Window not found: '$Target'"; exit 1 }
            [Win32Window]::ShowWindow($win.Handle, [Win32Window]::SW_RESTORE) | Out-Null
            Write-Output "Restored: ""$($win.Title)"""
        }

        "move" {
            $win = Find-Window -TitlePattern $Target -ByProcId $ProcId
            if (-not $win) { Write-Error "Window not found: '$Target'"; exit 1 }
            $newX = if ($X -ge 0) { $X } else { $win.X }
            $newY = if ($Y -ge 0) { $Y } else { $win.Y }
            [Win32Window]::MoveWindow($win.Handle, $newX, $newY, $win.Width, $win.Height, $true) | Out-Null
            Write-Output "Moved: ""$($win.Title)"" to ($newX, $newY)"
        }

        "resize" {
            $win = Find-Window -TitlePattern $Target -ByProcId $ProcId
            if (-not $win) { Write-Error "Window not found: '$Target'"; exit 1 }
            $newW = if ($Width -gt 0) { $Width } else { $win.Width }
            $newH = if ($Height -gt 0) { $Height } else { $win.Height }
            [Win32Window]::MoveWindow($win.Handle, $win.X, $win.Y, $newW, $newH, $true) | Out-Null
            Write-Output "Resized: ""$($win.Title)"" to ${newW}x${newH}"
        }

        "snap" {
            if (-not $Position) { Write-Error "Missing -Position"; exit 1 }
            $win = Find-Window -TitlePattern $Target -ByProcId $ProcId
            if (-not $win) { Write-Error "Window not found: '$Target'"; exit 1 }
            if ([Win32Window]::IsZoomed($win.Handle)) {
                [Win32Window]::ShowWindow($win.Handle, [Win32Window]::SW_RESTORE) | Out-Null
                Start-Sleep -Milliseconds 100
            }
            $scr = Get-ScreenSize
            $hw = [math]::Floor($scr.Width / 2)
            $hh = [math]::Floor($scr.Height / 2)
            switch ($Position) {
                "left"        { $sx=$scr.X;       $sy=$scr.Y;       $sw=$hw;          $sh=$scr.Height }
                "right"       { $sx=$scr.X+$hw;   $sy=$scr.Y;       $sw=$hw;          $sh=$scr.Height }
                "top"         { $sx=$scr.X;       $sy=$scr.Y;       $sw=$scr.Width;   $sh=$hh         }
                "bottom"      { $sx=$scr.X;       $sy=$scr.Y+$hh;   $sw=$scr.Width;   $sh=$hh         }
                "topleft"     { $sx=$scr.X;       $sy=$scr.Y;       $sw=$hw;          $sh=$hh         }
                "topright"    { $sx=$scr.X+$hw;   $sy=$scr.Y;       $sw=$hw;          $sh=$hh         }
                "bottomleft"  { $sx=$scr.X;       $sy=$scr.Y+$hh;   $sw=$hw;          $sh=$hh         }
                "bottomright" { $sx=$scr.X+$hw;   $sy=$scr.Y+$hh;   $sw=$hw;          $sh=$hh         }
            }
            [Win32Window]::MoveWindow($win.Handle, $sx, $sy, $sw, $sh, $true) | Out-Null
            Write-Output "Snapped: ""$($win.Title)"" to $Position (${sw}x${sh} at ${sx},${sy})"
        }
    }
    exit 0
} catch {
    Write-Error "ERROR: $_"
    exit 1
}
```

### scripts/input-sim.ps1.txt

```text
# ============================================================
# input-sim.ps1 — Keyboard & Mouse Input Simulation for OpenClaw
# Actions: type-text, send-keys, mouse-click, mouse-move,
#          mouse-scroll, help
# ============================================================

param(
    [Parameter(Mandatory=$true)]
    [ValidateSet("type-text","send-keys","mouse-click","mouse-move","mouse-scroll","help")]
    [string]$Action,

    [string]$Text = "",
    [string]$Keys = "",
    [int]$X = -1,
    [int]$Y = -1,
    [ValidateSet("left","right","middle","")]
    [string]$Button = "left",
    [switch]$DoubleClick,
    [int]$Clicks = 0,
    [int]$DelayMs = 50
)

Add-Type -AssemblyName System.Windows.Forms
Add-Type @"
using System;
using System.Runtime.InteropServices;

public class InputSim {
    [DllImport("user32.dll")] public static extern void SetCursorPos(int X, int Y);
    [DllImport("user32.dll")] public static extern void mouse_event(uint dwFlags, int dx, int dy, int dwData, IntPtr dwExtraInfo);
    [DllImport("user32.dll")] public static extern bool GetCursorPos(out POINT lpPoint);

    [StructLayout(LayoutKind.Sequential)]
    public struct POINT { public int X; public int Y; }

    public const uint MOUSEEVENTF_LEFTDOWN   = 0x0002;
    public const uint MOUSEEVENTF_LEFTUP     = 0x0004;
    public const uint MOUSEEVENTF_RIGHTDOWN  = 0x0008;
    public const uint MOUSEEVENTF_RIGHTUP    = 0x0010;
    public const uint MOUSEEVENTF_MIDDLEDOWN = 0x0020;
    public const uint MOUSEEVENTF_MIDDLEUP   = 0x0040;
    public const uint MOUSEEVENTF_WHEEL      = 0x0800;
    public const uint MOUSEEVENTF_ABSOLUTE   = 0x8000;
    public const uint MOUSEEVENTF_MOVE       = 0x0001;
}
"@

# --- Key Mapping for SendKeys ---
function ConvertTo-SendKeysFormat {
    param([string]$KeyCombo)
    # Parse combos like "Ctrl+Shift+P", "Alt+F4", "F5", "Enter"
    $parts = $KeyCombo -split '\+'
    $modifiers = ""
    $key = ""
    foreach ($part in $parts) {
        switch ($part.Trim().ToLower()) {
            "ctrl"    { $modifiers += "^" }
            "control" { $modifiers += "^" }
            "alt"     { $modifiers += "%" }
            "shift"   { $modifiers += "+" }
            "win"     { # Win key handled separately
                        $modifiers += "^{ESC}" # Approximation
                      }
            "enter"     { $key = "{ENTER}" }
            "return"    { $key = "{ENTER}" }
            "tab"       { $key = "{TAB}" }
            "escape"    { $key = "{ESC}" }
            "esc"       { $key = "{ESC}" }
            "backspace" { $key = "{BACKSPACE}" }
            "delete"    { $key = "{DELETE}" }
            "del"       { $key = "{DELETE}" }
            "up"        { $key = "{UP}" }
            "down"      { $key = "{DOWN}" }
            "left"      { $key = "{LEFT}" }
            "right"     { $key = "{RIGHT}" }
            "home"      { $key = "{HOME}" }
            "end"       { $key = "{END}" }
            "pageup"    { $key = "{PGUP}" }
            "pgup"      { $key = "{PGUP}" }
            "pagedown"  { $key = "{PGDN}" }
            "pgdn"      { $key = "{PGDN}" }
            "space"     { $key = " " }
            "insert"    { $key = "{INSERT}" }
            "ins"       { $key = "{INSERT}" }
            "capslock"  { $key = "{CAPSLOCK}" }
            "numlock"   { $key = "{NUMLOCK}" }
            "scrolllock"{ $key = "{SCROLLLOCK}" }
            "prtsc"     { $key = "{PRTSC}" }
            "break"     { $key = "{BREAK}" }
            "f1"  { $key = "{F1}" }
            "f2"  { $key = "{F2}" }
            "f3"  { $key = "{F3}" }
            "f4"  { $key = "{F4}" }
            "f5"  { $key = "{F5}" }
            "f6"  { $key = "{F6}" }
            "f7"  { $key = "{F7}" }
            "f8"  { $key = "{F8}" }
            "f9"  { $key = "{F9}" }
            "f10" { $key = "{F10}" }
            "f11" { $key = "{F11}" }
            "f12" { $key = "{F12}" }
            default {
                $k = $part.Trim()
                if ($k.Length -eq 1) {
                    # Single character — check if it's special in SendKeys
                    if ($k -match '[\+\^\%\~\(\)\{\}\[\]]') {
                        $key = "{$k}"
                    } else {
                        $key = $k.ToLower()
                    }
                } else {
                    $key = $k.ToLower()
                }
            }
        }
    }
    if ($modifiers -and $key) {
        return "$modifiers($key)"
    } elseif ($key) {
        return $key
    } else {
        return $KeyCombo
    }
}

try {
    switch ($Action) {
        "help" {
            Write-Output @"
desktop-control / input-sim.ps1
Actions:
  type-text    -Text <text>       Type text into focused window [-DelayMs <ms>]
  send-keys    -Keys <combo>      Send keyboard shortcut (e.g. "Ctrl+S", "Alt+F4", "Enter", "F5")
  mouse-click  -X <x> -Y <y>     Click at coordinates [-Button left|right|middle] [-DoubleClick]
  mouse-move   -X <x> -Y <y>     Move mouse to coordinates
  mouse-scroll -Clicks <n>        Scroll (positive=up, negative=down)

Key combos: Ctrl, Alt, Shift + letter/number/F-key/special
Special keys: Enter, Tab, Escape, Backspace, Delete, Up, Down, Left, Right, Home, End,
              PageUp, PageDown, Space, F1-F12, Insert, CapsLock, NumLock
"@
        }

        "type-text" {
            if (-not $Text) { Write-Error "Missing -Text parameter"; exit 1 }
            Start-Sleep -Milliseconds 100
            # Use SendKeys for each character with optional delay
            # Escape special SendKeys characters
            $escaped = $Text -replace '([\+\^\%\~\(\)\{\}\[\]])', '{$1}'
            [System.Windows.Forms.SendKeys]::SendWait($escaped)
            Write-Output "Typed: ""$Text"" ($($Text.Length) characters)"
        }

        "send-keys" {
            if (-not $Keys) { Write-Error "Missing -Keys parameter"; exit 1 }
            Start-Sleep -Milliseconds 100
            $sendKeysFormat = ConvertTo-SendKeysFormat $Keys
            [System.Windows.Forms.SendKeys]::SendWait($sendKeysFormat)
            Write-Output "Sent: $Keys (SendKeys format: $sendKeysFormat)"
        }

        "mouse-click" {
            if ($X -lt 0 -or $Y -lt 0) { Write-Error "Missing -X and -Y coordinates"; exit 1 }
            [InputSim]::SetCursorPos($X, $Y)
            Start-Sleep -Milliseconds 50
            switch ($Button.ToLower()) {
                "left" {
                    [InputSim]::mouse_event([InputSim]::MOUSEEVENTF_LEFTDOWN, 0, 0, 0, [IntPtr]::Zero)
                    [InputSim]::mouse_event([InputSim]::MOUSEEVENTF_LEFTUP, 0, 0, 0, [IntPtr]::Zero)
                    if ($DoubleClick) {
                        Start-Sleep -Milliseconds 50
                        [InputSim]::mouse_event([InputSim]::MOUSEEVENTF_LEFTDOWN, 0, 0, 0, [IntPtr]::Zero)
                        [InputSim]::mouse_event([InputSim]::MOUSEEVENTF_LEFTUP, 0, 0, 0, [IntPtr]::Zero)
                    }
                }
                "right" {
                    [InputSim]::mouse_event([InputSim]::MOUSEEVENTF_RIGHTDOWN, 0, 0, 0, [IntPtr]::Zero)
                    [InputSim]::mouse_event([InputSim]::MOUSEEVENTF_RIGHTUP, 0, 0, 0, [IntPtr]::Zero)
                }
                "middle" {
                    [InputSim]::mouse_event([InputSim]::MOUSEEVENTF_MIDDLEDOWN, 0, 0, 0, [IntPtr]::Zero)
                    [InputSim]::mouse_event([InputSim]::MOUSEEVENTF_MIDDLEUP, 0, 0, 0, [IntPtr]::Zero)
                }
            }
            $clickType = if ($DoubleClick) { "Double-click" } else { "Click" }
            Write-Output "$clickType ($Button) at ($X, $Y)"
        }

        "mouse-move" {
            if ($X -lt 0 -or $Y -lt 0) { Write-Error "Missing -X and -Y coordinates"; exit 1 }
            [InputSim]::SetCursorPos($X, $Y)
            Write-Output "Mouse moved to ($X, $Y)"
        }

        "mouse-scroll" {
            if ($Clicks -eq 0) { Write-Error "Missing -Clicks parameter (positive=up, negative=down)"; exit 1 }
            $scrollAmount = $Clicks * 120  # 120 = one wheel notch
            [InputSim]::mouse_event([InputSim]::MOUSEEVENTF_WHEEL, 0, 0, $scrollAmount, [IntPtr]::Zero)
            $direction = if ($Clicks -gt 0) { "up" } else { "down" }
            Write-Output "Scrolled $direction by $([Math]::Abs($Clicks)) clicks"
        }
    }
    exit 0
} catch {
    Write-Error "ERROR: $_"
    exit 1
}
```

### scripts/process-manager.ps1.txt

```text
# process-manager.ps1 - Process Management for OpenClaw
param(
    [Parameter(Mandatory=$true)]
    [ValidateSet("list","info","start","kill","monitor","wait","help")]
    [string]$Action,
    [string]$Name = "",
    [int]$ProcId = 0,
    [string]$Path = "",
    [string]$Arguments = "",
    [ValidateSet("memory","cpu","name","pid","")][string]$SortBy = "",
    [int]$Top = 0,
    [int]$Duration = 5,
    [switch]$Force
)
try {
    switch ($Action) {
        "help" {
            Write-Output "process-manager.ps1 - list, info, start, kill, monitor, wait"
            Write-Output "  list  [-Name [filter]] [-SortBy memory|cpu|name|pid] [-Top [n]]"
            Write-Output "  info  -ProcId [pid]"
            Write-Output "  start -Path [exe] [-Arguments [args]]"
            Write-Output "  kill  -ProcId [pid] | -Name [name] [-Force]"
            Write-Output "  monitor -ProcId [pid] [-Duration [seconds]]"
            Write-Output "  wait  -ProcId [pid]"
        }
        "list" {
            $procs = Get-Process -ErrorAction SilentlyContinue
            if ($Name) { $procs = $procs | Where-Object { $_.ProcessName -like "*$Name*" } }
            $data = $procs | Where-Object { $_.Id -ne 0 } | ForEach-Object {
                [PSCustomObject]@{
                    PID=$_.Id; Name=$_.ProcessName
                    MemMB=[math]::Round($_.WorkingSet64/1MB,1)
                    CPU=if($_.CPU){[math]::Round($_.CPU,1)}else{0.0}
                    Title=if($_.MainWindowTitle){$_.MainWindowTitle}else{"-"}
                }
            }
            switch ($SortBy) {
                "memory" { $data = $data | Sort-Object MemMB -Descending }
                "cpu"    { $data = $data | Sort-Object CPU -Descending }
                "name"   { $data = $data | Sort-Object Name }
                "pid"    { $data = $data | Sort-Object PID }
                default  { $data = $data | Sort-Object MemMB -Descending }
            }
            if ($Top -gt 0) { $data = $data | Select-Object -First $Top }
            $data | ForEach-Object {
                $t = if($_.Title -ne "-"){ '  Title="' + $_.Title + '"' } else { "" }
                Write-Output ("PID={0,-6} Mem={1,8}MB  CPU={2,8}s  Name={3}{4}" -f $_.PID,$_.MemMB,$_.CPU,$_.Name,$t)
            }
            Write-Output "`nTotal: $($data.Count) processes$(if($Name){" matching '$Name'"})"
        }
        "info" {
            if ($ProcId -le 0) { Write-Error "Missing -ProcId"; exit 1 }
            $proc = Get-Process -Id $ProcId -EA SilentlyContinue
            if (-not $proc) { Write-Error "Not found: PID=$ProcId"; exit 1 }
            $st = try{$proc.StartTime.ToString("yyyy-MM-dd HH:mm:ss")}catch{"N/A"}
            $ep = try{$proc.Path}catch{"N/A"}
            Write-Output "PID=$ProcId  Name=$($proc.ProcessName)"
            Write-Output "Path: $ep"
            Write-Output "Started: $st"
            Write-Output "Memory: $([math]::Round($proc.WorkingSet64/1MB,1))MB (peak $([math]::Round($proc.PeakWorkingSet64/1MB,1))MB)"
            Write-Output "CPU: $([math]::Round($proc.CPU,2))s  Threads: $($proc.Threads.Count)  Handles: $($proc.HandleCount)"
            Write-Output "Window: $(if($proc.MainWindowTitle){$proc.MainWindowTitle}else{'(none)'})"
            Write-Output "Responding: $($proc.Responding)  Priority: $($proc.PriorityClass)"
        }
        "start" {
            if (-not $Path) { Write-Error "Missing -Path"; exit 1 }
            $p = if($Arguments){Start-Process $Path -ArgumentList $Arguments -PassThru}else{Start-Process $Path -PassThru}
            Start-Sleep -Milliseconds 500
            Write-Output "Started: $Path (PID=$($p.Id))"
        }
        "kill" {
            if ($ProcId -gt 0) {
                $p = Get-Process -Id $ProcId -EA SilentlyContinue
                if (-not $p) { Write-Error "Not found: PID=$ProcId"; exit 1 }
                if ($Force) { Stop-Process -Id $ProcId -Force } else { Stop-Process -Id $ProcId }
                Write-Output "Killed: $($p.ProcessName) (PID=$ProcId)"
            } elseif ($Name) {
                $ps = Get-Process -Name "*$Name*" -EA SilentlyContinue
                if (-not $ps) { Write-Error "No match: '$Name'"; exit 1 }
                $ps | ForEach-Object { if($Force){Stop-Process -Id $_.Id -Force}else{Stop-Process -Id $_.Id} }
                Write-Output "Killed: $($ps.Count) process(es) matching '$Name'"
            } else { Write-Error "Missing -ProcId or -Name"; exit 1 }
        }
        "monitor" {
            if ($ProcId -le 0) { Write-Error "Missing -ProcId"; exit 1 }
            $proc = Get-Process -Id $ProcId -EA SilentlyContinue
            if (-not $proc) { Write-Error "Not found: PID=$ProcId"; exit 1 }
            Write-Output "Monitoring PID=$ProcId ($($proc.ProcessName)) for ${Duration}s..."
            $prev = $proc.CPU
            for ($i=0; $i -lt $Duration; $i++) {
                Start-Sleep 1
                $proc = Get-Process -Id $ProcId -EA SilentlyContinue
                if (-not $proc) { Write-Output "Process exited."; break }
                $d = [math]::Round($proc.CPU - $prev, 2); $prev = $proc.CPU
                Write-Output "[$((Get-Date).ToString('HH:mm:ss'))] Mem=$([math]::Round($proc.WorkingSet64/1MB,1))MB CPU-delta=${d}s Threads=$($proc.Threads.Count)"
            }
        }
        "wait" {
            if ($ProcId -le 0) { Write-Error "Missing -ProcId"; exit 1 }
            $proc = Get-Process -Id $ProcId -EA SilentlyContinue
            if (-not $proc) { Write-Output "PID=$ProcId already exited."; exit 0 }
            Write-Output "Waiting for PID=$ProcId ($($proc.ProcessName))..."
            $proc.WaitForExit()
            Write-Output "PID=$ProcId exited (code: $($proc.ExitCode))"
        }
    }
    exit 0
} catch { Write-Error "ERROR: $_"; exit 1 }
```

### scripts/screen-info.ps1.txt

```text
# screen-info.ps1 - Screen and System Info for OpenClaw
param(
    [Parameter(Mandatory=$true)]
    [ValidateSet("displays","active-window","window-info","screenshot","clipboard-get","clipboard-set","system-info","help")]
    [string]$Action,
    [string]$Target = "",
    [string]$OutputPath = "",
    [string]$Text = ""
)

Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing

Add-Type @"
using System;
using System.Runtime.InteropServices;
using System.Text;
public class ScreenHelper {
    [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
    [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr hWnd, out RECT lpRect);
    [DllImport("user32.dll", CharSet=CharSet.Auto)] public static extern int GetWindowText(IntPtr hWnd, StringBuilder sb, int maxCount);
    [DllImport("user32.dll")] public static extern int GetWindowTextLength(IntPtr hWnd);
    [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr hWnd, out uint pid);
    [DllImport("user32.dll", CharSet=CharSet.Auto)] public static extern int GetClassName(IntPtr hWnd, StringBuilder sb, int maxCount);
    [DllImport("user32.dll")] public static extern bool IsIconic(IntPtr hWnd);
    [DllImport("user32.dll")] public static extern bool IsZoomed(IntPtr hWnd);
    [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr hWnd);
    [DllImport("user32.dll")] public static extern bool EnumWindows(EnumWindowsProc cb, IntPtr lParam);
    public delegate bool EnumWindowsProc(IntPtr hWnd, IntPtr lParam);
    [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left, Top, Right, Bottom; }
}
"@

function Get-WindowDetails([IntPtr]$hWnd) {
    $sb = New-Object System.Text.StringBuilder(256)
    [ScreenHelper]::GetWindowText($hWnd, $sb, 256) | Out-Null
    $title = $sb.ToString()
    $sb.Clear() | Out-Null
    [ScreenHelper]::GetClassName($hWnd, $sb, 256) | Out-Null
    $class = $sb.ToString()
    $procId = [uint32]0
    [ScreenHelper]::GetWindowThreadProcessId($hWnd, [ref]$procId) | Out-Null
    $rect = New-Object ScreenHelper+RECT
    [ScreenHelper]::GetWindowRect($hWnd, [ref]$rect) | Out-Null
    $state = "Normal"
    if ([ScreenHelper]::IsIconic($hWnd)) { $state = "Minimized" }
    elseif ([ScreenHelper]::IsZoomed($hWnd)) { $state = "Maximized" }
    return @{
        Handle=$hWnd; Title=$title; Class=$class; PID=$procId
        X=$rect.Left; Y=$rect.Top
        Width=$rect.Right-$rect.Left; Height=$rect.Bottom-$rect.Top
        State=$state
    }
}

function Find-WindowByTitle([string]$pattern) {
    $script:result = $null
    $cb = [ScreenHelper+EnumWindowsProc]{
        param($h,$l)
        if ([ScreenHelper]::IsWindowVisible($h)) {
            $len = [ScreenHelper]::GetWindowTextLength($h)
            if ($len -gt 0) {
                $s = New-Object System.Text.StringBuilder($len+1)
                [ScreenHelper]::GetWindowText($h, $s, $s.Capacity) | Out-Null
                if ($s.ToString() -like "*$pattern*") {
                    $script:result = $h
                    return $false
                }
            }
        }
        return $true
    }
    [ScreenHelper]::EnumWindows($cb, [IntPtr]::Zero) | Out-Null
    return $script:result
}

try {
    switch ($Action) {
        "help" {
            Write-Output "screen-info.ps1 - displays, active-window, window-info, screenshot, clipboard-get, clipboard-set, system-info"
        }
        "displays" {
            $screens = [System.Windows.Forms.Screen]::AllScreens
            $i = 0
            foreach ($s in $screens) {
                $i++
                $p = if($s.Primary){"(Primary)"}else{""}
                Write-Output "Display #$i $p"
                Write-Output "  Device:     $($s.DeviceName)"
                Write-Output "  Resolution: $($s.Bounds.Width)x$($s.Bounds.Height)"
                Write-Output "  Position:   ($($s.Bounds.X), $($s.Bounds.Y))"
                Write-Output "  WorkArea:   $($s.WorkingArea.Width)x$($s.WorkingArea.Height)"
                Write-Output "  BitsPerPx:  $($s.BitsPerPixel)"
                Write-Output ""
            }
            Write-Output "Total: $i display(s)"
        }
        "active-window" {
            $hw = [ScreenHelper]::GetForegroundWindow()
            if ($hw -eq [IntPtr]::Zero) { Write-Error "No active window"; exit 1 }
            $d = Get-WindowDetails $hw
            Write-Output "Active Window:"
            Write-Output "  Title:  $($d.Title)"
            Write-Output "  Class:  $($d.Class)"
            Write-Output "  PID:    $($d.PID)"
            Write-Output "  Pos:    ($($d.X), $($d.Y))"
            Write-Output "  Size:   $($d.Width)x$($d.Height)"
            Write-Output "  State:  $($d.State)"
        }
        "window-info" {
            if (-not $Target) { Write-Error "Missing -Target"; exit 1 }
            $hw = Find-WindowByTitle $Target
            if (-not $hw -or $hw -eq [IntPtr]::Zero) { Write-Error "Window not found: '$Target'"; exit 1 }
            $d = Get-WindowDetails $hw
            Write-Output "Window Info:"
            Write-Output "  Title:  $($d.Title)"
            Write-Output "  Class:  $($d.Class)"
            Write-Output "  PID:    $($d.PID)"
            Write-Output "  Pos:    ($($d.X), $($d.Y))"
            Write-Output "  Size:   $($d.Width)x$($d.Height)"
            Write-Output "  State:  $($d.State)"
        }
        "screenshot" {
            $outPath = if($OutputPath){$OutputPath}else{"$env:USERPROFILE\screenshot_$(Get-Date -Format 'yyyyMMdd_HHmmss').png"}
            if ($Target) {
                $hw = Find-WindowByTitle $Target
                if (-not $hw -or $hw -eq [IntPtr]::Zero) { Write-Error "Window not found: '$Target'"; exit 1 }
                $rect = New-Object ScreenHelper+RECT
                [ScreenHelper]::GetWindowRect($hw, [ref]$rect) | Out-Null
                $w = $rect.Right - $rect.Left; $h = $rect.Bottom - $rect.Top
                $bmp = New-Object System.Drawing.Bitmap($w, $h)
                $g = [System.Drawing.Graphics]::FromImage($bmp)
                $g.CopyFromScreen($rect.Left, $rect.Top, 0, 0, [System.Drawing.Size]::new($w,$h))
                $g.Dispose()
            } else {
                $bounds = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
                $bmp = New-Object System.Drawing.Bitmap($bounds.Width, $bounds.Height)
                $g = [System.Drawing.Graphics]::FromImage($bmp)
                $g.CopyFromScreen($bounds.Location, [System.Drawing.Point]::Empty, $bounds.Size)
                $g.Dispose()
            }
            $bmp.Save($outPath, [System.Drawing.Imaging.ImageFormat]::Png)
            $bmp.Dispose()
            Write-Output "Screenshot saved: $outPath"
        }
        "clipboard-get" {
            $clip = [System.Windows.Forms.Clipboard]::GetText()
            if ($clip) {
                Write-Output "Clipboard content:"
                Write-Output "---"
                Write-Output $clip
                Write-Output "---"
                Write-Output "($($clip.Length) characters)"
            } else { Write-Output "Clipboard is empty or contains non-text data." }
        }
        "clipboard-set" {
            if (-not $Text) { Write-Error "Missing -Text"; exit 1 }
            [System.Windows.Forms.Clipboard]::SetText($Text)
            Write-Output "Clipboard set ($($Text.Length) characters)"
        }
        "system-info" {
            $os = Get-CimInstance Win32_OperatingSystem
            $cs = Get-CimInstance Win32_ComputerSystem
            $uptime = (Get-Date) - $os.LastBootUpTime
            Write-Output "System Info:"
            Write-Output "  Computer:   $($cs.Name)"
            Write-Output "  OS:         $($os.Caption) $($os.Version)"
            Write-Output "  RAM:        $([math]::Round($cs.TotalPhysicalMemory/1GB,1)) GB"
            Write-Output "  Free RAM:   $([math]::Round($os.FreePhysicalMemory/1MB,1)) GB"
            Write-Output "  Uptime:     $($uptime.Days)d $($uptime.Hours)h $($uptime.Minutes)m"
            Write-Output "  User:       $env:USERNAME"
            $screens = [System.Windows.Forms.Screen]::AllScreens
            Write-Output "  Displays:   $($screens.Count)"
            foreach ($s in $screens) {
                $p = if($s.Primary){"*"}else{""}
                Write-Output "    $p $($s.DeviceName): $($s.Bounds.Width)x$($s.Bounds.Height)"
            }
        }
    }
    exit 0
} catch { Write-Error "ERROR: $_"; exit 1 }
```

### scripts/vscode-control.ps1.txt

```text
# ============================================================
# vscode-control.ps1 — VSCode Control for OpenClaw
# Actions: open-file, open-folder, open-diff, goto,
#          list-extensions, install-extension, uninstall-extension,
#          new-terminal, command-palette, run-command, status, help
# ============================================================

param(
    [Parameter(Mandatory=$true)]
    [ValidateSet("open-file","open-folder","open-diff","goto","list-extensions","install-extension","uninstall-extension","new-terminal","command-palette","run-command","status","help")]
    [string]$Action,

    [string]$Path = "",
    [string]$Path2 = "",
    [int]$Line = 0,
    [int]$Column = 0,
    [string]$ExtensionId = "",
    [string]$Command = "",
    [switch]$NewWindow,
    [switch]$Reuse
)

# --- Locate code CLI ---
function Find-VSCodeCLI {
    # Try 'code' in PATH first
    $codePath = Get-Command "code" -ErrorAction SilentlyContinue
    if ($codePath) { return $codePath.Source }

    # Common install locations
    $candidates = @(
        "$env:LOCALAPPDATA\Programs\Microsoft VS Code\bin\code.cmd",
        "$env:ProgramFiles\Microsoft VS Code\bin\code.cmd",
        "${env:ProgramFiles(x86)}\Microsoft VS Code\bin\code.cmd",
        "$env:LOCALAPPDATA\Programs\Microsoft VS Code\Code.exe",
        "$env:ProgramFiles\Microsoft VS Code\Code.exe"
    )
    foreach ($c in $candidates) {
        if (Test-Path $c) { return $c }
    }

    # VSCode Insiders
    $insiders = Get-Command "code-insiders" -ErrorAction SilentlyContinue
    if ($insiders) { return $insiders.Source }

    return $null
}

$codeCLI = Find-VSCodeCLI
if (-not $codeCLI -and $Action -ne "help") {
    Write-Error "VSCode CLI ('code') not found. Make sure VSCode is installed and 'code' is in PATH."
    Write-Error "Tip: Open VSCode, press Ctrl+Shift+P, type 'Shell Command: Install code command in PATH'"
    exit 1
}

# --- Helper to focus VSCode window ---
function Focus-VSCode {
    Add-Type @"
    using System;
    using System.Runtime.InteropServices;
    using System.Text;
    public class VSCFocus {
        [DllImport("user32.dll")] public static extern bool EnumWindows(EnumWindowsProc lpEnumFunc, IntPtr lParam);
        [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr hWnd);
        [DllImport("user32.dll", CharSet=CharSet.Auto)]
        public static extern int GetWindowText(IntPtr hWnd, StringBuilder sb, int maxCount);
        [DllImport("user32.dll")] public static extern int GetWindowTextLength(IntPtr hWnd);
        [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr hWnd);
        [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr hWnd, int nCmdShow);
        [DllImport("user32.dll")] public static extern bool IsIconic(IntPtr hWnd);
        public delegate bool EnumWindowsProc(IntPtr hWnd, IntPtr lParam);
    }
"@
    $found = $false
    $callback = [VSCFocus+EnumWindowsProc]{
        param($hWnd, $lParam)
        if ([VSCFocus]::IsWindowVisible($hWnd)) {
            $len = [VSCFocus]::GetWindowTextLength($hWnd)
            if ($len -gt 0) {
                $sb = New-Object System.Text.StringBuilder($len + 1)
                [VSCFocus]::GetWindowText($hWnd, $sb, $sb.Capacity) | Out-Null
                if ($sb.ToString() -like "*Visual Studio Code*") {
                    if ([VSCFocus]::IsIconic($hWnd)) {
                        [VSCFocus]::ShowWindow($hWnd, 9) | Out-Null
                    }
                    [VSCFocus]::SetForegroundWindow($hWnd) | Out-Null
                    $script:found = $true
                    return $false  # Stop enumeration
                }
            }
        }
        return $true
    }
    [VSCFocus]::EnumWindows($callback, [IntPtr]::Zero) | Out-Null
}

try {
    switch ($Action) {
        "help" {
            Write-Output @"
desktop-control / vscode-control.ps1
Actions:
  open-file    -Path <file>                  Open a file in VSCode
  goto         -Path <file> -Line <n>        Open file at line[:column]
  open-folder  -Path <folder>                Open folder/workspace [-NewWindow]
  open-diff    -Path <file1> -Path2 <file2>  Diff two files
  list-extensions                             List installed extensions
  install-extension   -ExtensionId <id>      Install extension (e.g. "ms-python.python")
  uninstall-extension -ExtensionId <id>      Uninstall extension
  new-terminal                                Open/toggle integrated terminal
  command-palette                             Open command palette (Ctrl+Shift+P)
  run-command  -Command <cmd>                Run a VSCode command by ID
  status                                      Show VSCode version and status
"@
        }

        "open-file" {
            if (-not $Path) { Write-Error "Missing -Path parameter"; exit 1 }
            $resolvedPath = Resolve-Path $Path -ErrorAction SilentlyContinue
            if (-not $resolvedPath) { $resolvedPath = $Path }
            $args_ = @("--goto", "$resolvedPath")
            if ($Reuse) { $args_ += "--reuse-window" }
            & $codeCLI @args_
            Write-Output "Opened in VSCode: $resolvedPath"
        }

        "goto" {
            if (-not $Path) { Write-Error "Missing -Path parameter"; exit 1 }
            if ($Line -le 0) { Write-Error "Missing -Line parameter"; exit 1 }
            $resolvedPath = Resolve-Path $Path -ErrorAction SilentlyContinue
            if (-not $resolvedPath) { $resolvedPath = $Path }
            $location = "${resolvedPath}:${Line}"
            if ($Column -gt 0) { $location += ":${Column}" }
            & $codeCLI --goto $location
            Write-Output "Opened in VSCode: $location"
        }

        "open-folder" {
            if (-not $Path) { Write-Error "Missing -Path parameter"; exit 1 }
            $resolvedPath = Resolve-Path $Path -ErrorAction SilentlyContinue
            if (-not $resolvedPath) { $resolvedPath = $Path }
            $args_ = @("$resolvedPath")
            if ($NewWindow) { $args_ += "--new-window" }
            & $codeCLI @args_
            Write-Output "Opened folder in VSCode: $resolvedPath"
        }

        "open-diff" {
            if (-not $Path -or -not $Path2) { Write-Error "Missing -Path and -Path2 parameters"; exit 1 }
            $r1 = Resolve-Path $Path -ErrorAction SilentlyContinue
            $r2 = Resolve-Path $Path2 -ErrorAction SilentlyContinue
            if (-not $r1) { $r1 = $Path }
            if (-not $r2) { $r2 = $Path2 }
            & $codeCLI --diff "$r1" "$r2"
            Write-Output "Opened diff: $r1 <-> $r2"
        }

        "list-extensions" {
            Write-Output "Installed VSCode extensions:"
            Write-Output "---"
            & $codeCLI --list-extensions --show-versions
        }

        "install-extension" {
            if (-not $ExtensionId) { Write-Error "Missing -ExtensionId parameter"; exit 1 }
            Write-Output "Installing extension: $ExtensionId ..."
            & $codeCLI --install-extension $ExtensionId --force
            if ($LASTEXITCODE -eq 0) {
                Write-Output "Successfully installed: $ExtensionId"
            } else {
                Write-Error "Failed to install: $ExtensionId"; exit 1
            }
        }

        "uninstall-extension" {
            if (-not $ExtensionId) { Write-Error "Missing -ExtensionId parameter"; exit 1 }
            Write-Output "Uninstalling extension: $ExtensionId ..."
            & $codeCLI --uninstall-extension $ExtensionId
            if ($LASTEXITCODE -eq 0) {
                Write-Output "Successfully uninstalled: $ExtensionId"
            } else {
                Write-Error "Failed to uninstall: $ExtensionId"; exit 1
            }
        }

        "new-terminal" {
            Focus-VSCode
            Start-Sleep -Milliseconds 300
            Add-Type -AssemblyName System.Windows.Forms
            # Ctrl+` toggles terminal
            [System.Windows.Forms.SendKeys]::SendWait("^``")
            Write-Output "Toggled integrated terminal in VSCode"
        }

        "command-palette" {
            Focus-VSCode
            Start-Sleep -Milliseconds 300
            Add-Type -AssemblyName System.Windows.Forms
            # Ctrl+Shift+P opens command palette
            [System.Windows.Forms.SendKeys]::SendWait("^+p")
            Write-Output "Opened command palette in VSCode"
        }

        "run-command" {
            if (-not $Command) { Write-Error "Missing -Command parameter (e.g. 'workbench.action.toggleSidebarVisibility')"; exit 1 }
            # Use the code CLI to execute a command via extension
            # Fallback: focus VSCode, open command palette, type the command
            Focus-VSCode
            Start-Sleep -Milliseconds 300
            Add-Type -AssemblyName System.Windows.Forms
            [System.Windows.Forms.SendKeys]::SendWait("^+p")
            Start-Sleep -Milliseconds 500
            $escaped = $Command -replace '([\+\^\%\~\(\)\{\}\[\]])', '{$1}'
            [System.Windows.Forms.SendKeys]::SendWait($escaped)
            Start-Sleep -Milliseconds 200
            [System.Windows.Forms.SendKeys]::SendWait("{ENTER}")
            Write-Output "Executed VSCode command: $Command"
        }

        "status" {
            Write-Output "VSCode Status:"
            Write-Output "---"
            & $codeCLI --version
            Write-Output "---"
            $vscProcs = Get-Process -Name "Code" -ErrorAction SilentlyContinue
            if ($vscProcs) {
                $totalMem = ($vscProcs | Measure-Object -Property WorkingSet64 -Sum).Sum / 1MB
                Write-Output "Running: Yes ($($vscProcs.Count) processes, $([math]::Round($totalMem))MB total memory)"
            } else {
                Write-Output "Running: No"
            }
        }
    }
    exit 0
} catch {
    Write-Error "ERROR: $_"
    exit 1
}
```

