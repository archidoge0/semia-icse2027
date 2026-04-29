# 🎵 Play Music Skill

**Controlled music player with pause/resume/stop support**  
Single entry point, background server for full control

## Quick Start

1. **Place music files** in a `music` folder (default) or set `MUSIC_DIR` environment variable
2. **Install pygame** (recommended for full control): `pip install pygame`
3. **Use**: `./play-music play`

## Single Entry Point

The skill has **one clear entry point**: `./play-music`

### Command Interface
```
./play-music help          - Show this help
./play-music list          - List available songs
./play-music play          - Play default song
./play-music pause         - Pause currently playing music
./play-music resume        - Resume paused music
./play-music stop          - Stop currently playing music
./play-music status        - Show playback status
./play-music <filename>    - Play specific song (e.g., song.mp3)
./play-music server-start  - Start music server manually
./play-music server-stop   - Stop music server
```

## Examples

```bash
# Play the default song
./play-music play

# Play a specific song
./play-music song.mp3

# Control playback
./play-music pause
./play-music resume
./play-music stop

# See what's available
./play-music list
```

## Features

✅ **Single entry point** - No confusion about which script to use  
✅ **Full playback control** - Play, pause, resume, stop  
✅ **Resource-efficient** - Server auto-starts when needed, auto-stops when music stops  
✅ **Clean architecture** - Client-server separation  
✅ **Pygame-based** - High quality audio playback  
✅ **Cross-platform** - macOS/Windows/Linux compatible  

## Setup

### 1. Install Pygame (Recommended)
For full pause/resume/stop control:
```bash
pip install pygame
```

### 2. Add Music Files
Place your music files in:
- Default: `./music` (relative to script location)
- Custom: Set `MUSIC_DIR` environment variable

### 3. Configuration
```bash
# Set custom music directory
export MUSIC_DIR="/path/to/your/music"

# Set default song name
export DEFAULT_SONG="my-song.mp3"
```

## How It Works

The skill uses a clean client-server architecture:

1. **`play-music`** - Single entry point (Python script combining client functionality)
2. **`music-server.py`** - Background server that handles music playback
3. **Pygame mixer** - For high-quality audio with full control

**Resource-efficient design:** The server auto-starts when you play music and auto-shuts down when you stop music. This saves system resources while maintaining the convenience of the client-server architecture.

## Troubleshooting

**"No music playing" when trying to pause/resume/stop**  
Start playing music first: `./play-music play`

**"Music directory not found"**  
Create the directory: `mkdir music` or set `MUSIC_DIR` environment variable

**"Pygame not installed"**  
Install it: `pip install pygame`

**Server won't start**  
Check if port 12346 is available, or kill existing servers:
```bash
pkill -f "music-server.py"
./play-music server-start
```

## File Structure

```
play-music/
├── play-music           # Single entry point (Python script)
├── music-server.py      # Background server
├── SKILL.md            # This documentation
├── README.md           # User documentation
├── _meta.json          # Skill metadata
└── .gitignore          # Git ignore file
```

**Clean and minimal** - No redundant files, clear structure.

## Integration with OpenClaw

When this skill is registered with OpenClaw, use it for music playback tasks. The skill provides the knowledge and tools to control music playback with pause/resume/stop support.

## [Additional Markdown]

### README.md

# 🎵 Play Music Skill

**Controlled music player with pause/resume/stop support**  
Single entry point, background server for full control

## Quick Start

1. **Clone or download** this repository
2. **Install pygame** (recommended for full control): `pip install pygame`
3. **Place music files** in a `music` folder in the same directory
4. **Make executable**: `chmod +x play-music`
5. **Use**: `./play-music play`

## Single Entry Point

The skill has **one clear entry point**: `./play-music`

### Command Interface
```
./play-music help          - Show this help
./play-music list          - List available songs
./play-music play          - Play default song
./play-music pause         - Pause currently playing music
./play-music resume        - Resume paused music
./play-music stop          - Stop currently playing music
./play-music status        - Show playback status
./play-music <filename>    - Play specific song (e.g., song.mp3)
./play-music server-start  - Start music server manually
./play-music server-stop   - Stop music server
```

## Configuration

### Environment Variables

You can customize the behavior using environment variables:

```bash
# Set custom music directory
export MUSIC_DIR="/path/to/your/music"

# Set default song name
export DEFAULT_SONG="my-favorite-song.mp3"

# Set custom lock file location (optional)
export MUSIC_LOCK_FILE="/tmp/my_music_player.lock"
```

### Default Behavior

- **Music directory**: `./music` (relative to script location)
- **Default song**: `jaychou-sunnyday.mp3` (or set via DEFAULT_SONG)
- **Lock file**: `/tmp/music_player.lock` (for server coordination)

## Examples

```bash
# Play the default song
./play-music play

# Play a specific song
./play-music my-song.mp3

# Control playback
./play-music pause
./play-music resume
./play-music stop

# See what's available
./play-music list

# Use custom music directory
MUSIC_DIR=~/Music ./play-music play

# Set default song and play
DEFAULT_SONG="background-music.mp3" ./play-music play
```

## Features

✅ **Single entry point** - No confusion about which script to use  
✅ **Full playback control** - Play, pause, resume, stop  
✅ **Resource-efficient** - Server auto-starts when needed, auto-stops when music stops  
✅ **Clean architecture** - Client-server separation  
✅ **Pygame-based** - High quality audio playback  
✅ **Cross-platform** - macOS/Windows/Linux compatible  
✅ **Configurable** - All paths via environment variables  

## Setup

### 1. Install Pygame (Recommended)
For full pause/resume/stop control:
```bash
pip install pygame
```

### 2. Add Music Files
Create a `music` folder in the same directory as the script and add your music files:
```bash
mkdir music
cp ~/Music/*.mp3 music/
```

Or use a custom directory:
```bash
export MUSIC_DIR="/path/to/your/music"
```

### 3. Make Executable
```bash
chmod +x play-music
```

## How It Works

The skill uses a clean client-server architecture:

1. **`play-music`** - Single entry point (Python script combining client functionality)
2. **`music-server.py`** - Background server that handles music playback
3. **Pygame mixer** - For high-quality audio with full control

**Resource-efficient design:** The server auto-starts when you play music and auto-shuts down when you stop music. This saves system resources while maintaining the convenience of the client-server architecture.

## Troubleshooting

**"No music playing" when trying to pause/resume/stop**  
Start playing music first: `./play-music play`

**"Music directory not found"**  
Create the directory: `mkdir music` or set `MUSIC_DIR` environment variable

**"Pygame not installed"**  
Install it: `pip install pygame`

**Server won't start**  
Check if port 12346 is available, or kill existing servers:
```bash
pkill -f "music-server.py"
./play-music server-start
```

## File Structure

```
play-music/
├── play-music           # Single entry point (Python script)
├── music-server.py      # Background server
├── README.md           # This documentation
├── SKILL.md            # OpenClaw skill documentation
├── _meta.json          # Skill metadata
└── .gitignore          # Git ignore file
```

**Clean and minimal** - No redundant files, clear structure.

## Integration with OpenClaw

When this skill is registered with OpenClaw, use it for music playback tasks. The skill provides the knowledge and tools to control music playback with pause/resume/stop support.

## Supported Audio Formats
- MP3 (.mp3)
- WAV (.wav)
- FLAC (.flac) 
- M4A (.m4a)
- OGG (.ogg)
- AAC (.aac)

## License

This project is open source and available for anyone to use and modify.

### SETUP.md

# Setup Instructions

## Quick Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd play-music
   ```

2. **Install dependencies**
   ```bash
   pip install pygame
   ```

3. **Add music files**
   ```bash
   mkdir music
   # Copy your music files to the music directory
   ```

4. **Make executable**
   ```bash
   chmod +x play-music
   ```

5. **Test it**
   ```bash
   ./play-music play
   ```

## Configuration Options

### Using Environment Variables

```bash
# Set custom music directory
export MUSIC_DIR="/path/to/your/music"

# Set default song
export DEFAULT_SONG="my-favorite-song.mp3"

# These settings persist for your session
./play-music play
```

### One-time Configuration

```bash
# One-time use with custom directory
MUSIC_DIR=~/Music ./play-music play

# One-time use with custom default song
DEFAULT_SONG="background.mp3" ./play-music play
```

## Integration with OpenClaw

To use this as an OpenClaw skill:

1. Copy the `play-music` folder to your OpenClaw skills directory
2. Ensure the skill is enabled in your OpenClaw configuration
3. Use the skill for music playback tasks

## Testing

Run these commands to verify everything works:

```bash
# List available songs
./play-music list

# Play default song
./play-music play

# Pause playback
./play-music pause

# Resume playback
./play-music resume

# Stop playback
./play-music stop
```

## Troubleshooting

If you encounter issues:

1. **Check pygame installation**: `python -c "import pygame; print(pygame.version.ver)"`
2. **Verify music directory**: Ensure `music` folder exists and contains audio files
3. **Check permissions**: Make sure `play-music` is executable: `chmod +x play-music`
4. **Check port conflicts**: Port 12346 should be available


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "awspace",
  "slug": "play-music",
  "displayName": "Play Local Music",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770649953512,
    "commit": "https://github.com/openclaw/skills/commit/cec5e2859249e20b6460b64b0e655ce0774583a5"
  },
  "history": []
}
```

### music-server.py

```python
#!/usr/bin/env python3
"""
Fixed Music Server - Background server for music playback control
Portable version with configurable paths
"""

import os
import sys
import json
import socket
import threading
import time
from pathlib import Path
import pygame

# Configuration - All paths are configurable via environment variables
CONTROL_PORT = 12346
LOCK_FILE = Path(os.environ.get("MUSIC_LOCK_FILE", "/tmp/music_player.lock"))

# MUSIC_DIR can be set via environment variable, defaults to ./music in current directory
DEFAULT_MUSIC_DIR = Path.cwd() / "music"
MUSIC_DIR = Path(os.environ.get("MUSIC_DIR", str(DEFAULT_MUSIC_DIR)))

# Global state
current_song = None
is_playing = False
is_paused = False
position = 0
server_running = True
pygame_initialized = False

def save_lock_file():
    """Save server port to lock file"""
    try:
        with open(LOCK_FILE, 'w') as f:
            f.write(str(CONTROL_PORT))
        os.chmod(LOCK_FILE, 0o666)  # Make it readable by all
    except Exception as e:
        print(f"Error saving lock file: {e}", file=sys.stderr)

def remove_lock_file():
    """Remove lock file"""
    try:
        if LOCK_FILE.exists():
            LOCK_FILE.unlink()
    except:
        pass

def initialize_pygame():
    """Initialize pygame mixer"""
    global pygame_initialized
    if not pygame_initialized:
        pygame.mixer.init()
        pygame_initialized = True
    return pygame

def play_music(song_name):
    """Play a music file by name"""
    global current_song, is_playing, is_paused, position
    
    # Build full path
    song_path = MUSIC_DIR / song_name
    
    if not song_path.exists():
        # Try with .mp3 extension if not provided
        if not song_name.endswith('.mp3'):
            song_path = MUSIC_DIR / f"{song_name}.mp3"
    
    if not song_path.exists():
        print(f"File not found: {song_name} (looked in {MUSIC_DIR})", file=sys.stderr)
        return False
    
    print(f"Attempting to play: {song_path}", file=sys.stderr)
    
    try:
        pygame = initialize_pygame()
        pygame.mixer.music.load(str(song_path))
        pygame.mixer.music.play()
        current_song = song_name
        is_playing = True
        is_paused = False
        position = 0
        print(f"Now playing: {song_name}", file=sys.stderr)
        return True
    except Exception as e:
        print(f"Error playing music: {e}", file=sys.stderr)
        return False

def pause_music():
    """Pause currently playing music"""
    global is_paused
    
    if pygame.mixer.music.get_busy() and not is_paused:
        pygame.mixer.music.pause()
        is_paused = True
        print("Music paused", file=sys.stderr)
        return True
    return False

def resume_music():
    """Resume paused music"""
    global is_paused
    
    if is_paused:
        pygame.mixer.music.unpause()
        is_paused = False
        print("Music resumed", file=sys.stderr)
        return True
    return False

def stop_music():
    """Stop currently playing music"""
    global current_song, is_playing, is_paused, position
    
    pygame.mixer.music.stop()
    current_song = None
    is_playing = False
    is_paused = False
    position = 0
    print("Music stopped", file=sys.stderr)
    return True

def get_status():
    """Get current playback status"""
    global position
    
    # Update position if playing
    if is_playing and not is_paused:
        position += 0.1  # Simple approximation
    
    status = {
        "server_running": server_running,
        "playback_status": "playing" if is_playing and not is_paused else 
                          "paused" if is_paused else 
                          "stopped",
        "current_song": current_song,
        "position": position,
        "volume": pygame.mixer.music.get_volume() if pygame.mixer.get_init() else 0
    }
    return status

def handle_client(client_socket):
    """Handle a client connection"""
    global server_running
    
    try:
        # Receive command
        data = client_socket.recv(1024).decode()
        if not data:
            return
        
        command = json.loads(data)
        cmd = command.get("command")
        
        response = {"status": "error", "error": "Unknown command"}
        
        if cmd == "play":
            song_name = command.get("song")
            if song_name:
                if play_music(song_name):
                    response = {"status": "ok", "message": f"Playing {song_name}"}
                else:
                    response = {"status": "error", "error": f"Failed to play {song_name}"}
            else:
                response = {"status": "error", "error": "No song specified"}
                
        elif cmd == "pause":
            if pause_music():
                response = {"status": "ok", "message": "Music paused"}
            else:
                response = {"status": "error", "error": "No music playing to pause"}
                
        elif cmd == "resume":
            if resume_music():
                response = {"status": "ok", "message": "Music resumed"}
            else:
                response = {"status": "error", "error": "No music paused to resume"}
                
        elif cmd == "stop":
            if stop_music():
                response = {"status": "ok", "message": "Music stopped - server will shut down"}
                # Set flag to shut down server after responding
                server_running = False
            else:
                response = {"status": "error", "error": "No music playing to stop"}
                
        elif cmd == "status":
            status = get_status()
            response = {"status": "ok", **status}
            
        elif cmd == "shutdown":
            response = {"status": "ok", "message": "Server shutting down"}
            server_running = False
            
        else:
            response = {"status": "error", "error": f"Unknown command: {cmd}"}
        
        # Send response
        client_socket.send(json.dumps(response).encode())
        
    except json.JSONDecodeError:
        response = {"status": "error", "error": "Invalid JSON"}
        client_socket.send(json.dumps(response).encode())
    except Exception as e:
        response = {"status": "error", "error": str(e)}
        client_socket.send(json.dumps(response).encode())
    finally:
        client_socket.close()

def main():
    """Main server function"""
    global server_running
    
    # Initialize pygame
    try:
        pygame.mixer.init()
        print("Pygame mixer initialized", file=sys.stderr)
    except Exception as e:
        print(f"Failed to initialize pygame: {e}", file=sys.stderr)
        return 1
    
    # Create socket server
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    try:
        server_socket.bind(('127.0.0.1', CONTROL_PORT))
        server_socket.listen(5)
        
        # Save lock file
        save_lock_file()
        print(f"Music server started on port {CONTROL_PORT}", file=sys.stderr)
        print(f"Music directory: {MUSIC_DIR}", file=sys.stderr)
        sys.stderr.flush()  # Ensure output is visible
        
        # Main server loop
        while server_running:
            try:
                # Set timeout to allow checking server_running flag
                server_socket.settimeout(1.0)
                client_socket, addr = server_socket.accept()
                print(f"Client connected: {addr}", file=sys.stderr)
                handle_client(client_socket)
            except socket.timeout:
                # Timeout is expected, just continue
                continue
            except Exception as e:
                if server_running:  # Only print error if server should still be running
                    print(f"Error accepting connection: {e}", file=sys.stderr)
        
        print("Server shutdown requested", file=sys.stderr)
        
    except Exception as e:
        print(f"Server error: {e}", file=sys.stderr)
        return 1
    finally:
        server_socket.close()
        remove_lock_file()
        print("Music server stopped", file=sys.stderr)
    
    return 0

if __name__ == "__main__":
    # Flush output immediately
    sys.stderr.flush()
    sys.exit(main())
```

