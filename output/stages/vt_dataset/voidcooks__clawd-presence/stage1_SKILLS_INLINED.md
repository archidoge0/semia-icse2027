---
name: clawd-presence
description: Physical presence display for AI agents. Shows a customizable monogram (A-Z), status state, and current activity on a dedicated terminal/screen. Provides faster feedback than chat - glance at the display to see what the agent is doing. Use when setting up always-on agent visibility.
---

# Clawd Presence

Terminal-based presence display for AI agents.

## Why

Chat has latency. A presence display inverts this - the agent broadcasts state continuously, you glance at it like a clock.

## Setup

```bash
# Configure (auto-detect from clawdbot or manual)
python3 scripts/configure.py --auto
# or
python3 scripts/configure.py --letter A --name "AGENT"

# Run display in dedicated terminal
python3 scripts/display.py
```

## Update Status

Call from your agent whenever starting a task:

```bash
python3 scripts/status.py work "Building feature"
python3 scripts/status.py think "Analyzing data"
python3 scripts/status.py idle "Ready"
python3 scripts/status.py alert "Need attention"
python3 scripts/status.py sleep
```

## States

| State | Color | Use |
|-------|-------|-----|
| `idle` | Cyan | Waiting |
| `work` | Green | Executing |
| `think` | Yellow | Processing |
| `alert` | Red | Needs human |
| `sleep` | Blue | Low power |

## Auto-Idle

Returns to idle after 5 minutes of no updates. Prevents stale states.

```bash
python3 scripts/configure.py --timeout 300  # seconds, 0 to disable
```

## Files

- `scripts/display.py` - Main display
- `scripts/status.py` - Update status
- `scripts/configure.py` - Settings
- `assets/monograms/` - Letter designs A-Z

## [Additional Markdown]

### README.md

# clawd-presence

A physical presence display for AI agents. Monogram + status updates on a dedicated screen.

![clawd-presence screenshot](assets/screenshot.png)

## The Problem

Chat has latency. You send a message, wait, wonder if it's stuck. A presence display gives you a faster feedback loop - the agent broadcasts what it's doing continuously. Glance at it like a clock. Know instantly if things are on track.

## Quick Start

```bash
# Install
git clone https://github.com/voidcooks/clawd-presence.git
cd clawd-presence

# Pick your letter and name
python3 scripts/configure.py --letter A --name "ATLAS"

# Start the display (run in a dedicated terminal)
python3 scripts/display.py
```

That's it. The display shows your letter, current state, and what the agent is working on.

## Updating Status

Your agent updates the display by calling:

```bash
python3 scripts/status.py work "Researching competitors"
python3 scripts/status.py think "Analyzing options"
python3 scripts/status.py idle "Ready"
python3 scripts/status.py alert "Need your attention"
```

Updates appear instantly. No more wondering what's happening.

## States

| State | Color | When to use |
|-------|-------|-------------|
| `work` | Green | Actively doing something |
| `think` | Yellow | Processing, deciding |
| `idle` | Cyan | Ready, waiting |
| `alert` | Red | Needs human attention |
| `sleep` | Blue | Low power mode |

## Auto-Idle

If no status update for 5 minutes, display returns to `idle`. Prevents stale states.

```bash
# Adjust timeout (default 300 seconds)
python3 scripts/configure.py --timeout 600
```

## Clawdbot Integration

Auto-detect your agent's name:
```bash
python3 scripts/configure.py --auto
```

Add to your agent's instructions:
```
Update presence when starting tasks:
python3 /path/to/clawd-presence/scripts/status.py <state> "<message>"
```

## All 26 Letters

Geometric monogram designs for A-Z included. Pick yours:

```bash
python3 scripts/configure.py --letter E --name "EMMA"
```

## Requirements

- Python 3.8+
- Terminal with 256-color support

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "voidcooks",
  "slug": "clawd-presence",
  "displayName": "Clawd Presence",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1769729015501,
    "commit": "https://github.com/clawdbot/skills/commit/d0ad5fc421af0081ae540afcb98c4f227bb31982"
  },
  "history": []
}
```

### assets/monograms/A.txt

```text
          ▄▄▄▄▄▄▄▄▄▄          
        ▄█▀▀▀▀▀▀▀▀▀▀█▄        
       ▄█▀            ▀█▄       
      ▄█▀    ▄▄▄▄▄▄    ▀█▄      
     ▄█▀   ▄█▀▀▀▀▀▀█▄   ▀█▄     
    ▄█▀   ▄█▀        ▀█▄   ▀█▄    
   ▄█▀   ▄█▀          ▀█▄   ▀█▄   
  ▄█▀   ▄█▀            ▀█▄   ▀█▄  
 ▄█▀   ▄█▀              ▀█▄   ▀█▄ 
▄█▀   ▄█████████████████████▄   ▀█▄
█▀   ▄█▀                  ▀█▄   ▀█
█   ▄█▀                    ▀█▄   █
█  ▄█▀                      ▀█▄  █
█ ▄█▀                        ▀█▄ █
███▀                          ▀███
```

### assets/monograms/B.txt

```text
██████████████████▄            
██▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀██▄          
██                  ▀█▄        
██                   ██        
██                   ██        
██                  ▄█▀        
██▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄██▀          
██▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀██▄          
██                  ▀█▄        
██                   ██        
██                   ██        
██                   ██        
██                  ▄█▀        
██▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄██▀          
██████████████████▀
```

### assets/monograms/C.txt

```text
▄▄████████████▄▄        
      ▄██▀▀▀▀▀▀▀▀▀▀▀▀▀▀██▄      
    ▄██▀                ▀██▄    
   ▄█▀                    ▀█▄   
  ▄█▀                      ▀█▄  
 ▄█▀                            
 ██                             
 ██                             
 ██                             
 ██                             
 ▀█▄                            
  ▀█▄                      ▄█▀  
   ▀█▄                    ▄█▀   
    ▀██▄                ▄██▀    
      ▀██▄▄▄▄▄▄▄▄▄▄▄▄▄▄██▀
```

### assets/monograms/D.txt

```text
██████████████████▄            
██▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀██▄          
██                  ▀██▄        
██                    ▀█▄      
██                     ██      
██                     ██      
██                     ██      
██                     ██      
██                     ██      
██                     ██      
██                     ██      
██                    ▄█▀      
██                  ▄██▀        
██▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄██▀          
██████████████████▀
```

### assets/monograms/E.txt

```text
████████████████████████████    
██▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀    
██                              
██                              
██                              
██                              
████████████████████████        
██▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀        
██                              
██                              
██                              
██                              
██                              
██▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄    
████████████████████████████
```

### assets/monograms/F.txt

```text
████████████████████████████    
██▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀    
██                              
██                              
██                              
██                              
████████████████████████        
██▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀        
██                              
██                              
██                              
██                              
██                              
██                              
██
```

### assets/monograms/G.txt

```text
▄▄████████████▄▄        
      ▄██▀▀▀▀▀▀▀▀▀▀▀▀▀▀██▄      
    ▄██▀                ▀██▄    
   ▄█▀                    ▀█▄   
  ▄█▀                      ▀█▄  
 ▄█▀                            
 ██                             
 ██          ████████████████   
 ██                      ▀▀██   
 ██                        ██   
 ▀█▄                       ██   
  ▀█▄                     ▄█▀   
   ▀█▄                  ▄██▀    
    ▀██▄              ▄██▀      
      ▀██▄▄▄▄▄▄▄▄▄▄▄▄██▀
```

### assets/monograms/H.txt

```text
██                          ██  
██                          ██  
██                          ██  
██                          ██  
██                          ██  
██                          ██  
██████████████████████████████  
██▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀██  
██                          ██  
██                          ██  
██                          ██  
██                          ██  
██                          ██  
██                          ██  
██                          ██
```

### assets/monograms/I.txt

```text
████████████████████████    
    ▀▀▀▀▀▀▀▀████▀▀▀▀▀▀▀▀▀▀▀    
            ████                
            ████                
            ████                
            ████                
            ████                
            ████                
            ████                
            ████                
            ████                
            ████                
            ████                
    ▄▄▄▄▄▄▄▄████▄▄▄▄▄▄▄▄▄▄▄    
    ████████████████████████
```

### assets/monograms/J.txt

```text
████████████████████    
        ▀▀▀▀▀▀▀▀████▀▀▀▀▀▀▀    
                ████            
                ████            
                ████            
                ████            
                ████            
                ████            
                ████            
                ████            
                ████            
 ██             ████            
 ▀█▄           ▄███            
  ▀██▄       ▄██▀              
    ▀█████████▀
```

### assets/monograms/K.txt

```text
██                        ▄█▀   
██                      ▄█▀     
██                    ▄█▀       
██                  ▄█▀         
██                ▄█▀           
██              ▄█▀             
██            ▄█▀               
████████████▄█▀                 
██▀▀▀▀▀▀▀▀▀▀██▄                 
██            ▀█▄               
██              ▀█▄             
██                ▀█▄           
██                  ▀█▄         
██                    ▀█▄       
██                      ▀█▄
```

### assets/monograms/L.txt

```text
██                              
██                              
██                              
██                              
██                              
██                              
██                              
██                              
██                              
██                              
██                              
██                              
██                              
██▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄    
████████████████████████████
```

### assets/monograms/M.txt

```text
███▄                      ▄███  
█████▄                  ▄█████  
██  ▀██▄              ▄██▀  ██  
██    ▀██▄          ▄██▀    ██  
██      ▀██▄      ▄██▀      ██  
██        ▀██▄  ▄██▀        ██  
██          ▀████▀          ██  
██           ████           ██  
██           ████           ██  
██            ▀▀            ██  
██                          ██  
██                          ██  
██                          ██  
██                          ██  
██                          ██
```

### assets/monograms/N.txt

```text
███▄                        ██  
█████▄                      ██  
██  ▀██▄                    ██  
██    ▀██▄                  ██  
██      ▀██▄                ██  
██        ▀██▄              ██  
██          ▀██▄            ██  
██            ▀██▄          ██  
██              ▀██▄        ██  
██                ▀██▄      ██  
██                  ▀██▄    ██  
██                    ▀██▄  ██  
██                      ▀█████  
██                        ▀███  
██                          ██
```

### assets/monograms/O.txt

```text
▄▄████████████▄▄        
      ▄██▀▀▀▀▀▀▀▀▀▀▀▀▀▀██▄      
    ▄██▀                ▀██▄    
   ▄█▀                    ▀█▄   
  ▄█▀                      ▀█▄  
 ▄█▀                        ▀█▄ 
 ██                          ██ 
 ██                          ██ 
 ██                          ██ 
 ██                          ██ 
 ▀█▄                        ▄█▀ 
  ▀█▄                      ▄█▀  
   ▀█▄                    ▄█▀   
    ▀██▄                ▄██▀    
      ▀██▄▄▄▄▄▄▄▄▄▄▄▄▄▄██▀
```

### assets/monograms/P.txt

```text
██████████████████▄            
██▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀██▄          
██                  ▀█▄        
██                   ██        
██                   ██        
██                   ██        
██                  ▄█▀        
██▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄██▀          
██████████████████▀            
██                              
██                              
██                              
██                              
██                              
██
```

### assets/monograms/Q.txt

```text
▄▄████████████▄▄        
      ▄██▀▀▀▀▀▀▀▀▀▀▀▀▀▀██▄      
    ▄██▀                ▀██▄    
   ▄█▀                    ▀█▄   
  ▄█▀                      ▀█▄  
 ▄█▀                        ▀█▄ 
 ██                          ██ 
 ██                          ██ 
 ██                          ██ 
 ██                ▄██▄      ██ 
 ▀█▄              ▀██▀      ▄█▀ 
  ▀█▄               ▀██▄   ▄█▀  
   ▀█▄                ▀██▄█▀   
    ▀██▄               ▀██▀    
      ▀██▄▄▄▄▄▄▄▄▄▄▄▄▄█▀▀██▄
```

### assets/monograms/R.txt

```text
██████████████████▄            
██▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀██▄          
██                  ▀█▄        
██                   ██        
██                   ██        
██                   ██        
██                  ▄█▀        
██▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄██▀          
████████████████▄              
██            ▀██▄             
██              ▀██▄           
██                ▀██▄         
██                  ▀██▄       
██                    ▀██▄     
██                      ▀██
```

### assets/monograms/S.txt

```text
▄▄████████████████▄▄      
    ▄██▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀██▄    
   ▄█▀                    ▀█▄   
  ▄█▀                           
  ██                            
  ▀█▄                           
   ▀██▄▄                        
     ▀▀████████████▄▄           
                   ▀▀██▄        
                      ▀█▄       
                       ██       
                      ▄█▀       
  █▄                ▄██▀        
  ▀██▄▄▄▄▄▄▄▄▄▄▄▄▄▄██▀          
    ▀▀████████████▀▀
```

### assets/monograms/T.txt

```text
████████████████████████████████
▀▀▀▀▀▀▀▀▀▀▀▀████▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀
            ████                
            ████                
            ████                
            ████                
            ████                
            ████                
            ████                
            ████                
            ████                
            ████                
            ████                
            ████                
            ████
```

### assets/monograms/U.txt

```text
██                          ██  
██                          ██  
██                          ██  
██                          ██  
██                          ██  
██                          ██  
██                          ██  
██                          ██  
██                          ██  
██                          ██  
▀█▄                        ▄█▀  
 ▀█▄                      ▄█▀   
  ▀██▄                  ▄██▀    
    ▀██▄▄            ▄▄██▀      
      ▀▀██████████████▀▀
```

### assets/monograms/V.txt

```text
██▄                        ▄██  
 ██▄                      ▄██   
  ██▄                    ▄██    
   ██▄                  ▄██     
    ██▄                ▄██      
     ██▄              ▄██       
      ██▄            ▄██        
       ██▄          ▄██         
        ██▄        ▄██          
         ██▄      ▄██           
          ██▄    ▄██            
           ██▄  ▄██             
            ██▄▄██              
             ████               
              ██
```

### assets/monograms/W.txt

```text
██                          ██  
██                          ██  
██                          ██  
██                          ██  
██            ▄▄            ██  
██           ████           ██  
██           ████           ██  
██          ▄█▀▀█▄          ██  
██        ▄██▀  ▀██▄        ██  
██      ▄██▀      ▀██▄      ██  
██    ▄██▀          ▀██▄    ██  
██  ▄██▀              ▀██▄  ██  
█████▀                  ▀█████  
███▀                      ▀███  
██                          ██
```

### assets/monograms/X.txt

```text
██▄                        ▄██  
 ▀██▄                    ▄██▀   
   ▀██▄                ▄██▀     
     ▀██▄            ▄██▀       
       ▀██▄        ▄██▀         
         ▀██▄    ▄██▀           
           ▀██▄▄██▀             
             ████               
           ▄██▀▀██▄             
         ▄██▀    ▀██▄           
       ▄██▀        ▀██▄         
     ▄██▀            ▀██▄       
   ▄██▀                ▀██▄     
 ▄██▀                    ▀██▄   
▄██                        ▀██
```

### assets/monograms/Y.txt

```text
██▄                        ▄██  
 ▀██▄                    ▄██▀   
   ▀██▄                ▄██▀     
     ▀██▄            ▄██▀       
       ▀██▄        ▄██▀         
         ▀██▄    ▄██▀           
           ▀██▄▄██▀             
             ████               
             ████               
             ████               
             ████               
             ████               
             ████               
             ████               
             ████
```

### assets/monograms/Z.txt

```text
████████████████████████████████
▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▄██▀  
                        ▄██▀    
                      ▄██▀      
                    ▄██▀        
                  ▄██▀          
                ▄██▀            
              ▄██▀              
            ▄██▀                
          ▄██▀                  
        ▄██▀                    
      ▄██▀                      
    ▄██▀                        
  ▄██▀▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄
████████████████████████████████
```

### scripts/configure.py

```python
#!/usr/bin/env python3
"""
Configure agent presence display.

Usage:
    python3 configure.py --auto              # Auto-detect from clawdbot config
    python3 configure.py --letter A
    python3 configure.py --name "ATLAS"
    python3 configure.py --timeout 300
    python3 configure.py --letter C --name "CLAUDE" --timeout 600
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

CONFIG_FILE = Path(__file__).parent.parent / "config.json"

DEFAULT_CONFIG: dict[str, Any] = {
    "letter": "A",
    "name": "AGENT",
    "idle_timeout": 300,
}

# Common clawdbot config locations
CLAWDBOT_CONFIG_PATHS = [
    Path.home() / ".config" / "clawd" / "config.yaml",
    Path.home() / ".config" / "clawd" / "config.yml",
    Path.home() / ".clawd" / "config.yaml",
    Path.home() / ".clawd" / "config.yml",
    Path.home() / ".config" / "clawdbot" / "config.yaml",
    Path.home() / ".config" / "clawdbot" / "config.yml",
]


def load_config() -> dict[str, Any]:
    """Load existing config or defaults."""
    if CONFIG_FILE.exists():
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, dict):
                    result = DEFAULT_CONFIG.copy()
                    result.update(data)
                    return result
        except (json.JSONDecodeError, IOError, OSError):
            pass
    return DEFAULT_CONFIG.copy()


def save_config(config: dict[str, Any]) -> bool:
    """Save config to file. Returns True on success."""
    try:
        CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(config, f, indent=2)
        return True
    except (IOError, OSError) as e:
        print(f"Error saving config: {e}", file=sys.stderr)
        return False


def get_clawdbot_agent_name() -> str | None:
    """Try to read agent name from clawdbot config."""
    try:
        import yaml
    except ImportError:
        return None
    
    for config_path in CLAWDBOT_CONFIG_PATHS:
        if config_path.exists():
            try:
                with open(config_path, "r", encoding="utf-8") as f:
                    config = yaml.safe_load(f)
                    if not isinstance(config, dict):
                        continue
                    
                    # Try common config structures
                    # agent.name
                    if "agent" in config and isinstance(config["agent"], dict):
                        name = config["agent"].get("name")
                        if name and isinstance(name, str):
                            return name
                    
                    # Top-level name
                    if "name" in config and isinstance(config["name"], str):
                        return config["name"]
                        
            except Exception:
                continue
    
    return None


def validate_letter(letter: str) -> str | None:
    """Validate and normalize letter. Returns None if invalid."""
    if not letter:
        return None
    letter = letter.strip().upper()
    if len(letter) == 1 and letter.isalpha():
        return letter
    return None


def main() -> None:
    """Entry point."""
    parser = argparse.ArgumentParser(
        description="Configure agent presence display",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  configure.py --auto                    # Auto-detect from clawdbot
  configure.py --letter A --name AGENT   # Manual setup
  configure.py --timeout 600             # 10 minute idle timeout
  configure.py --show                    # View current config
        """,
    )
    
    parser.add_argument(
        "--auto", "-a", action="store_true",
        help="Auto-detect letter and name from clawdbot config"
    )
    parser.add_argument(
        "--letter", "-l", type=str,
        help="Monogram letter (A-Z)"
    )
    parser.add_argument(
        "--name", "-n", type=str,
        help="Display name shown at bottom"
    )
    parser.add_argument(
        "--timeout", "-t", type=int,
        help="Auto-idle timeout in seconds (0 to disable)"
    )
    parser.add_argument(
        "--show", "-s", action="store_true",
        help="Show current configuration"
    )
    
    args = parser.parse_args()
    config = load_config()
    
    if args.show:
        print(json.dumps(config, indent=2))
        return
    
    changed = False
    
    # Auto-detect from clawdbot
    if args.auto:
        agent_name = get_clawdbot_agent_name()
        if agent_name:
            first_letter = validate_letter(agent_name[0])
            if first_letter:
                config["letter"] = first_letter
                config["name"] = agent_name.upper()
                changed = True
                print(f"Auto-detected: {agent_name} → letter '{first_letter}'")
            else:
                print(f"Auto-detected name '{agent_name}' but first char is not A-Z")
        else:
            print("Could not auto-detect agent name from clawdbot config")
            print("Tip: Install PyYAML (pip install pyyaml) if not installed")
            if not any([args.letter, args.name, args.timeout]):
                sys.exit(1)
    
    # Manual letter
    if args.letter:
        letter = validate_letter(args.letter)
        if letter:
            config["letter"] = letter
            changed = True
        else:
            print(f"Error: Invalid letter '{args.letter}'. Must be A-Z.", file=sys.stderr)
            sys.exit(1)
    
    # Name
    if args.name:
        config["name"] = args.name.strip().upper()
        changed = True
    
    # Timeout
    if args.timeout is not None:
        config["idle_timeout"] = max(0, args.timeout)
        changed = True
    
    # Save if changed
    if changed:
        if save_config(config):
            print("Configuration updated:")
            print(json.dumps(config, indent=2))
        else:
            sys.exit(1)
    else:
        print("Current configuration:")
        print(json.dumps(config, indent=2))
        print()
        print("Use --help to see options")


if __name__ == "__main__":
    main()
```

### scripts/display.py

```python
#!/usr/bin/env python3
"""
Clawd Presence Display

Terminal-based status display for AI agents.
Designed for dedicated screens (old laptops, Raspberry Pi, spare monitors).
"""

from __future__ import annotations

import curses
import json
import math
import signal
import sys
import time
from datetime import datetime
from pathlib import Path
from typing import Any

# Paths relative to script location
SCRIPT_DIR = Path(__file__).parent.resolve()
ROOT_DIR = SCRIPT_DIR.parent
CONFIG_FILE = ROOT_DIR / "config.json"
STATE_FILE = ROOT_DIR / "state.json"
MONOGRAMS_DIR = ROOT_DIR / "assets" / "monograms"

# Defaults
DEFAULT_CONFIG: dict[str, Any] = {
    "letter": "A",
    "name": "AGENT",
    "idle_timeout": 300,
}

DEFAULT_STATE: dict[str, Any] = {
    "state": "idle",
    "message": "",
    "updated": 0,
}

# Color mappings
STATE_COLORS = {"idle": 10, "work": 11, "think": 12, "alert": 13, "sleep": 14}
PULSE_SPEEDS = {"idle": 0.08, "work": 0.15, "think": 0.12, "alert": 0.15, "sleep": 0}
GLOW_SPEEDS = {"idle": 0.03, "work": 0.06, "think": 0.04, "alert": 0.08, "sleep": 0}


def load_json_file(filepath: Path, default: dict[str, Any]) -> dict[str, Any]:
    """Load JSON file with fallback to default."""
    if not filepath.exists():
        return default.copy()
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, dict):
                result = default.copy()
                result.update(data)
                return result
    except (json.JSONDecodeError, IOError, OSError):
        pass
    return default.copy()


def save_json_file(filepath: Path, data: dict[str, Any]) -> bool:
    """Save data to JSON file. Returns True on success."""
    try:
        filepath.parent.mkdir(parents=True, exist_ok=True)
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        return True
    except (IOError, OSError):
        return False


def get_mtime(filepath: Path) -> float:
    """Get file modification time, 0 if doesn't exist."""
    try:
        return filepath.stat().st_mtime
    except (OSError, IOError):
        return 0.0


def load_monogram(letter: str) -> list[str]:
    """Load monogram design for a letter."""
    letter = letter.upper()
    if not letter.isalpha() or len(letter) != 1:
        letter = "A"
    
    mono_file = MONOGRAMS_DIR / f"{letter}.txt"
    if mono_file.exists():
        try:
            with open(mono_file, "r", encoding="utf-8") as f:
                return [line.rstrip() for line in f.readlines()]
        except (IOError, OSError):
            pass
    
    # Fallback: simple block letter
    return [
        f"  {letter}  ",
        f" {letter}{letter}{letter} ",
        f"{letter}   {letter}",
        f"{letter}{letter}{letter}{letter}{letter}",
        f"{letter}   {letter}",
    ]


def build_pulse(pos: int, width: int, sleeping: bool) -> str:
    """Build pulse animation string."""
    if sleeping:
        return "─" * width
    
    chars = []
    for i in range(width):
        dist = min(abs(i - pos), width - abs(i - pos))
        if dist == 0:
            chars.append("█")
        elif dist == 1:
            chars.append("▓")
        elif dist == 2:
            chars.append("▒")
        elif dist == 3:
            chars.append("░")
        else:
            chars.append("─")
    return "".join(chars)


def init_colors() -> None:
    """Initialize curses color pairs."""
    curses.start_color()
    curses.use_default_colors()
    
    # Grayscale palette
    curses.init_pair(1, 255, -1)  # Bright white
    curses.init_pair(2, 252, -1)  # White
    curses.init_pair(3, 248, -1)  # Light gray
    curses.init_pair(4, 244, -1)  # Mid gray
    curses.init_pair(5, 240, -1)  # Dark gray
    curses.init_pair(6, 236, -1)  # Darker gray
    
    # State accent colors
    curses.init_pair(10, 73, -1)   # Dusty cyan (idle)
    curses.init_pair(11, 108, -1)  # Sage green (work)
    curses.init_pair(12, 179, -1)  # Warm gold (think)
    curses.init_pair(13, 167, -1)  # Muted red (alert)
    curses.init_pair(14, 67, -1)   # Steel blue (sleep)


def safe_addstr(stdscr: Any, y: int, x: int, text: str, attr: int = 0) -> None:
    """Safely add string to screen, handling boundary errors."""
    try:
        h, w = stdscr.getmaxyx()
        if 0 <= y < h and 0 <= x < w:
            # Truncate text to fit
            max_len = w - x - 1
            if max_len > 0:
                stdscr.addstr(y, x, text[:max_len], attr)
    except curses.error:
        pass


def safe_addch(stdscr: Any, y: int, x: int, ch: str, attr: int = 0) -> None:
    """Safely add character to screen."""
    try:
        h, w = stdscr.getmaxyx()
        if 0 <= y < h - 1 and 0 <= x < w - 1:
            stdscr.addch(y, x, ch, attr)
    except curses.error:
        pass


def draw(stdscr: Any) -> None:
    """Main display loop."""
    init_colors()
    curses.curs_set(0)
    stdscr.nodelay(True)
    stdscr.timeout(33)  # ~30fps
    
    # Handle terminal resize
    def handle_resize(signum: int, frame: Any) -> None:
        curses.endwin()
        stdscr.refresh()
    
    signal.signal(signal.SIGWINCH, handle_resize)
    
    # Initial load
    config = load_json_file(CONFIG_FILE, DEFAULT_CONFIG)
    state_data = load_json_file(STATE_FILE, DEFAULT_STATE)
    monogram = load_monogram(config["letter"])
    
    # Tracking for efficient updates
    frame = 0
    state_mtime = get_mtime(STATE_FILE)
    config_mtime = get_mtime(CONFIG_FILE)
    last_state = ""
    last_message = ""
    last_time_str = ""
    last_size = (0, 0)
    
    pulse_width = 32
    
    while True:
        try:
            key = stdscr.getch()
            if key in (ord("q"), ord("Q"), 27):  # q, Q, ESC
                break
            
            now = time.time()
            h, w = stdscr.getmaxyx()
            
            # Handle resize - full redraw
            if (h, w) != last_size:
                stdscr.clear()
                last_state = ""
                last_message = ""
                last_time_str = ""
                last_size = (h, w)
            
            # Check state file by mtime (efficient)
            new_state_mtime = get_mtime(STATE_FILE)
            if new_state_mtime != state_mtime:
                state_data = load_json_file(STATE_FILE, DEFAULT_STATE)
                state_mtime = new_state_mtime
                
                # Auto-idle timeout
                timeout = config.get("idle_timeout", 300)
                if timeout > 0:
                    elapsed = now - state_data.get("updated", now)
                    current = state_data.get("state", "idle")
                    if elapsed > timeout and current not in ("idle", "sleep"):
                        state_data["state"] = "idle"
                        state_data["message"] = ""
                        save_json_file(STATE_FILE, state_data)
            
            # Check config file by mtime
            new_config_mtime = get_mtime(CONFIG_FILE)
            if new_config_mtime != config_mtime:
                new_config = load_json_file(CONFIG_FILE, DEFAULT_CONFIG)
                if new_config.get("letter") != config.get("letter"):
                    monogram = load_monogram(new_config["letter"])
                    stdscr.clear()  # Full redraw for new monogram
                config = new_config
                config_mtime = new_config_mtime
            
            state = state_data.get("state", "idle")
            message = state_data.get("message", "")
            
            cx, cy = w // 2, h // 2
            accent = STATE_COLORS.get(state, 10)
            
            # === MONOGRAM ===
            mark_y = cy - len(monogram) // 2 - 3
            glow_speed = GLOW_SPEEDS.get(state, 0.03)
            
            if state == "sleep":
                brightness = 4
            else:
                glow = (math.sin(frame * glow_speed) + 1) / 2
                brightness = 2 if glow > 0.5 else 3
            
            for i, line in enumerate(monogram):
                x = cx - len(line) // 2
                y = mark_y + i
                safe_addstr(stdscr, y, x, line, curses.color_pair(brightness))
            
            # === PULSE LINE ===
            pulse_y = mark_y + len(monogram) + 1
            pulse_x = cx - pulse_width // 2
            
            speed = PULSE_SPEEDS.get(state, 0.08)
            pos = int((frame * speed) % pulse_width) if speed > 0 else 0
            pulse = build_pulse(pos, pulse_width, state == "sleep")
            
            color = 6 if state == "sleep" else accent
            safe_addstr(stdscr, pulse_y, pulse_x, pulse, curses.color_pair(color))
            
            # === STATE (only on change) ===
            status_y = pulse_y + 3
            if state != last_state:
                state_str = state.upper()
                # Clear previous
                safe_addstr(stdscr, status_y, cx - 10, " " * 20)
                safe_addstr(stdscr, status_y, cx - len(state_str) // 2, state_str, 
                           curses.color_pair(accent))
                last_state = state
            
            # === MESSAGE (only on change) ===
            msg_y = pulse_y + 5
            if message != last_message:
                safe_addstr(stdscr, msg_y, 2, " " * (w - 4))
                if message:
                    msg = message[:w - 4]
                    safe_addstr(stdscr, msg_y, cx - len(msg) // 2, msg, 
                               curses.color_pair(5))
                last_message = message
            
            # === CORNERS ===
            safe_addch(stdscr, 0, 0, "+", curses.color_pair(6))
            safe_addch(stdscr, 0, w - 2, "+", curses.color_pair(6))
            safe_addch(stdscr, h - 2, 0, "+", curses.color_pair(6))
            safe_addch(stdscr, h - 2, w - 2, "+", curses.color_pair(6))
            
            # === TIME (only on change) ===
            time_str = datetime.now().strftime("%H:%M")
            if time_str != last_time_str:
                safe_addstr(stdscr, 1, cx - len(time_str) // 2, time_str, 
                           curses.color_pair(6))
                last_time_str = time_str
            
            # === NAME ===
            name = config.get("name", "AGENT")
            safe_addstr(stdscr, h - 2, cx - len(name) // 2, name, curses.color_pair(6))
            
            stdscr.refresh()
            frame += 1
            
        except curses.error:
            pass
        except KeyboardInterrupt:
            break


def main() -> None:
    """Entry point."""
    # Create state file if missing
    if not STATE_FILE.exists():
        state = DEFAULT_STATE.copy()
        state["updated"] = time.time()
        save_json_file(STATE_FILE, state)
    
    # Create config file if missing
    if not CONFIG_FILE.exists():
        save_json_file(CONFIG_FILE, DEFAULT_CONFIG)
    
    try:
        curses.wrapper(draw)
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
```

### scripts/generate_monograms.py

```python
#!/usr/bin/env python3
"""
Generate monogram designs for all letters A-Z.
Creates geometric block-style letters.
"""

from pathlib import Path

MONO_DIR = Path(__file__).parent.parent / "assets" / "monograms"

# Hand-designed monograms for each letter
# Using block characters: ▄▀█▌▐░▒▓
MONOGRAMS = {
    "A": """
          ▄▄▄▄▄▄▄▄▄▄          
        ▄█▀▀▀▀▀▀▀▀▀▀█▄        
       ▄█▀            ▀█▄       
      ▄█▀    ▄▄▄▄▄▄    ▀█▄      
     ▄█▀   ▄█▀▀▀▀▀▀█▄   ▀█▄     
    ▄█▀   ▄█▀        ▀█▄   ▀█▄    
   ▄█▀   ▄█▀          ▀█▄   ▀█▄   
  ▄█▀   ▄█▀            ▀█▄   ▀█▄  
 ▄█▀   ▄█▀              ▀█▄   ▀█▄ 
▄█▀   ▄█████████████████████▄   ▀█▄
█▀   ▄█▀                  ▀█▄   ▀█
█   ▄█▀                    ▀█▄   █
█  ▄█▀                      ▀█▄  █
█ ▄█▀                        ▀█▄ █
███▀                          ▀███
""",
    "B": """
██████████████████▄            
██▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀██▄          
██                  ▀█▄        
██                   ██        
██                   ██        
██                  ▄█▀        
██▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄██▀          
██▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀██▄          
██                  ▀█▄        
██                   ██        
██                   ██        
██                   ██        
██                  ▄█▀        
██▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄██▀          
██████████████████▀            
""",
    "C": """
        ▄▄████████████▄▄        
      ▄██▀▀▀▀▀▀▀▀▀▀▀▀▀▀██▄      
    ▄██▀                ▀██▄    
   ▄█▀                    ▀█▄   
  ▄█▀                      ▀█▄  
 ▄█▀                            
 ██                             
 ██                             
 ██                             
 ██                             
 ▀█▄                            
  ▀█▄                      ▄█▀  
   ▀█▄                    ▄█▀   
    ▀██▄                ▄██▀    
      ▀██▄▄▄▄▄▄▄▄▄▄▄▄▄▄██▀      
""",
    "D": """
██████████████████▄            
██▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀██▄          
██                  ▀██▄        
██                    ▀█▄      
██                     ██      
██                     ██      
██                     ██      
██                     ██      
██                     ██      
██                     ██      
██                     ██      
██                    ▄█▀      
██                  ▄██▀        
██▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄██▀          
██████████████████▀            
""",
    "E": """
████████████████████████████    
██▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀    
██                              
██                              
██                              
██                              
████████████████████████        
██▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀        
██                              
██                              
██                              
██                              
██                              
██▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄    
████████████████████████████    
""",
    "F": """
████████████████████████████    
██▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀    
██                              
██                              
██                              
██                              
████████████████████████        
██▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀        
██                              
██                              
██                              
██                              
██                              
██                              
██                              
""",
    "G": """
        ▄▄████████████▄▄        
      ▄██▀▀▀▀▀▀▀▀▀▀▀▀▀▀██▄      
    ▄██▀                ▀██▄    
   ▄█▀                    ▀█▄   
  ▄█▀                      ▀█▄  
 ▄█▀                            
 ██                             
 ██          ████████████████   
 ██                      ▀▀██   
 ██                        ██   
 ▀█▄                       ██   
  ▀█▄                     ▄█▀   
   ▀█▄                  ▄██▀    
    ▀██▄              ▄██▀      
      ▀██▄▄▄▄▄▄▄▄▄▄▄▄██▀        
""",
    "H": """
██                          ██  
██                          ██  
██                          ██  
██                          ██  
██                          ██  
██                          ██  
██████████████████████████████  
██▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀██  
██                          ██  
██                          ██  
██                          ██  
██                          ██  
██                          ██  
██                          ██  
██                          ██  
""",
    "I": """
    ████████████████████████    
    ▀▀▀▀▀▀▀▀████▀▀▀▀▀▀▀▀▀▀▀    
            ████                
            ████                
            ████                
            ████                
            ████                
            ████                
            ████                
            ████                
            ████                
            ████                
            ████                
    ▄▄▄▄▄▄▄▄████▄▄▄▄▄▄▄▄▄▄▄    
    ████████████████████████    
""",
    "J": """
        ████████████████████    
        ▀▀▀▀▀▀▀▀████▀▀▀▀▀▀▀    
                ████            
                ████            
                ████            
                ████            
                ████            
                ████            
                ████            
                ████            
                ████            
 ██             ████            
 ▀█▄           ▄███            
  ▀██▄       ▄██▀              
    ▀█████████▀                
""",
    "K": """
██                        ▄█▀   
██                      ▄█▀     
██                    ▄█▀       
██                  ▄█▀         
██                ▄█▀           
██              ▄█▀             
██            ▄█▀               
████████████▄█▀                 
██▀▀▀▀▀▀▀▀▀▀██▄                 
██            ▀█▄               
██              ▀█▄             
██                ▀█▄           
██                  ▀█▄         
██                    ▀█▄       
██                      ▀█▄     
""",
    "L": """
██                              
██                              
██                              
██                              
██                              
██                              
██                              
██                              
██                              
██                              
██                              
██                              
██                              
██▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄    
████████████████████████████    
""",
    "M": """
███▄                      ▄███  
█████▄                  ▄█████  
██  ▀██▄              ▄██▀  ██  
██    ▀██▄          ▄██▀    ██  
██      ▀██▄      ▄██▀      ██  
██        ▀██▄  ▄██▀        ██  
██          ▀████▀          ██  
██           ████           ██  
██           ████           ██  
██            ▀▀            ██  
██                          ██  
██                          ██  
██                          ██  
██                          ██  
██                          ██  
""",
    "N": """
███▄                        ██  
█████▄                      ██  
██  ▀██▄                    ██  
██    ▀██▄                  ██  
██      ▀██▄                ██  
██        ▀██▄              ██  
██          ▀██▄            ██  
██            ▀██▄          ██  
██              ▀██▄        ██  
██                ▀██▄      ██  
██                  ▀██▄    ██  
██                    ▀██▄  ██  
██                      ▀█████  
██                        ▀███  
██                          ██  
""",
    "O": """
        ▄▄████████████▄▄        
      ▄██▀▀▀▀▀▀▀▀▀▀▀▀▀▀██▄      
    ▄██▀                ▀██▄    
   ▄█▀                    ▀█▄   
  ▄█▀                      ▀█▄  
 ▄█▀                        ▀█▄ 
 ██                          ██ 
 ██                          ██ 
 ██                          ██ 
 ██                          ██ 
 ▀█▄                        ▄█▀ 
  ▀█▄                      ▄█▀  
   ▀█▄                    ▄█▀   
    ▀██▄                ▄██▀    
      ▀██▄▄▄▄▄▄▄▄▄▄▄▄▄▄██▀      
""",
    "P": """
██████████████████▄            
██▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀██▄          
██                  ▀█▄        
██                   ██        
██                   ██        
██                   ██        
██                  ▄█▀        
██▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄██▀          
██████████████████▀            
██                              
██                              
██                              
██                              
██                              
██                              
""",
    "Q": """
        ▄▄████████████▄▄        
      ▄██▀▀▀▀▀▀▀▀▀▀▀▀▀▀██▄      
    ▄██▀                ▀██▄    
   ▄█▀                    ▀█▄   
  ▄█▀                      ▀█▄  
 ▄█▀                        ▀█▄ 
 ██                          ██ 
 ██                          ██ 
 ██                          ██ 
 ██                ▄██▄      ██ 
 ▀█▄              ▀██▀      ▄█▀ 
  ▀█▄               ▀██▄   ▄█▀  
   ▀█▄                ▀██▄█▀   
    ▀██▄               ▀██▀    
      ▀██▄▄▄▄▄▄▄▄▄▄▄▄▄█▀▀██▄   
""",
    "R": """
██████████████████▄            
██▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀██▄          
██                  ▀█▄        
██                   ██        
██                   ██        
██                   ██        
██                  ▄█▀        
██▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄██▀          
████████████████▄              
██            ▀██▄             
██              ▀██▄           
██                ▀██▄         
██                  ▀██▄       
██                    ▀██▄     
██                      ▀██    
""",
    "S": """
      ▄▄████████████████▄▄      
    ▄██▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀██▄    
   ▄█▀                    ▀█▄   
  ▄█▀                           
  ██                            
  ▀█▄                           
   ▀██▄▄                        
     ▀▀████████████▄▄           
                   ▀▀██▄        
                      ▀█▄       
                       ██       
                      ▄█▀       
  █▄                ▄██▀        
  ▀██▄▄▄▄▄▄▄▄▄▄▄▄▄▄██▀          
    ▀▀████████████▀▀            
""",
    "T": """
████████████████████████████████
▀▀▀▀▀▀▀▀▀▀▀▀████▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀
            ████                
            ████                
            ████                
            ████                
            ████                
            ████                
            ████                
            ████                
            ████                
            ████                
            ████                
            ████                
            ████                
""",
    "U": """
██                          ██  
██                          ██  
██                          ██  
██                          ██  
██                          ██  
██                          ██  
██                          ██  
██                          ██  
██                          ██  
██                          ██  
▀█▄                        ▄█▀  
 ▀█▄                      ▄█▀   
  ▀██▄                  ▄██▀    
    ▀██▄▄            ▄▄██▀      
      ▀▀██████████████▀▀        
""",
    "V": """
██▄                        ▄██  
 ██▄                      ▄██   
  ██▄                    ▄██    
   ██▄                  ▄██     
    ██▄                ▄██      
     ██▄              ▄██       
      ██▄            ▄██        
       ██▄          ▄██         
        ██▄        ▄██          
         ██▄      ▄██           
          ██▄    ▄██            
           ██▄  ▄██             
            ██▄▄██              
             ████               
              ██                
""",
    "W": """
██                          ██  
██                          ██  
██                          ██  
██                          ██  
██            ▄▄            ██  
██           ████           ██  
██           ████           ██  
██          ▄█▀▀█▄          ██  
██        ▄██▀  ▀██▄        ██  
██      ▄██▀      ▀██▄      ██  
██    ▄██▀          ▀██▄    ██  
██  ▄██▀              ▀██▄  ██  
█████▀                  ▀█████  
███▀                      ▀███  
██                          ██  
""",
    "X": """
██▄                        ▄██  
 ▀██▄                    ▄██▀   
   ▀██▄                ▄██▀     
     ▀██▄            ▄██▀       
       ▀██▄        ▄██▀         
         ▀██▄    ▄██▀           
           ▀██▄▄██▀             
             ████               
           ▄██▀▀██▄             
         ▄██▀    ▀██▄           
       ▄██▀        ▀██▄         
     ▄██▀            ▀██▄       
   ▄██▀                ▀██▄     
 ▄██▀                    ▀██▄   
▄██                        ▀██  
""",
    "Y": """
██▄                        ▄██  
 ▀██▄                    ▄██▀   
   ▀██▄                ▄██▀     
     ▀██▄            ▄██▀       
       ▀██▄        ▄██▀         
         ▀██▄    ▄██▀           
           ▀██▄▄██▀             
             ████               
             ████               
             ████               
             ████               
             ████               
             ████               
             ████               
             ████               
""",
    "Z": """
████████████████████████████████
▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▄██▀  
                        ▄██▀    
                      ▄██▀      
                    ▄██▀        
                  ▄██▀          
                ▄██▀            
              ▄██▀              
            ▄██▀                
          ▄██▀                  
        ▄██▀                    
      ▄██▀                      
    ▄██▀                        
  ▄██▀▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄
████████████████████████████████
""",
}


def main():
    MONO_DIR.mkdir(parents=True, exist_ok=True)
    
    for letter, design in MONOGRAMS.items():
        filepath = MONO_DIR / f"{letter}.txt"
        # Strip leading/trailing newlines but preserve internal structure
        lines = design.strip().split("\n")
        with open(filepath, "w") as f:
            f.write("\n".join(lines))
        print(f"Created {letter}.txt")
    
    print(f"\nGenerated {len(MONOGRAMS)} monograms in {MONO_DIR}")


if __name__ == "__main__":
    main()
```

### scripts/status.py

```python
#!/usr/bin/env python3
"""
Update agent presence status.

Usage:
    python3 status.py work "Building feature X"
    python3 status.py idle
    python3 status.py think "Analyzing options"
    python3 status.py alert "Need human input"
    python3 status.py sleep
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path
from typing import NoReturn

STATE_FILE = Path(__file__).parent.parent / "state.json"

VALID_STATES = frozenset({"idle", "work", "think", "alert", "sleep"})


def print_usage() -> NoReturn:
    """Print usage and exit."""
    print("Usage: status.py <state> [message]")
    print(f"States: {', '.join(sorted(VALID_STATES))}")
    print()
    print("Examples:")
    print('  status.py work "Building feature"')
    print('  status.py think "Analyzing data"')
    print("  status.py idle")
    sys.exit(1)


def update_status(state: str, message: str = "") -> bool:
    """
    Update the presence state file.
    
    Args:
        state: One of idle, work, think, alert, sleep
        message: Optional status message
        
    Returns:
        True on success, False on failure
    """
    state = state.lower().strip()
    message = message.strip()
    
    if state not in VALID_STATES:
        print(f"Error: Invalid state '{state}'", file=sys.stderr)
        print(f"Valid states: {', '.join(sorted(VALID_STATES))}", file=sys.stderr)
        return False
    
    data = {
        "state": state,
        "message": message,
        "updated": time.time(),
    }
    
    try:
        STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
        with open(STATE_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
    except (IOError, OSError) as e:
        print(f"Error writing state file: {e}", file=sys.stderr)
        return False
    
    # Output confirmation
    if message:
        print(f"{state.upper()}: {message}")
    else:
        print(state.upper())
    
    return True


def main() -> None:
    """Entry point."""
    if len(sys.argv) < 2:
        print_usage()
    
    state = sys.argv[1]
    
    # Handle help flags
    if state in ("-h", "--help", "help"):
        print_usage()
    
    message = " ".join(sys.argv[2:]) if len(sys.argv) > 2 else ""
    
    success = update_status(state, message)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
```

