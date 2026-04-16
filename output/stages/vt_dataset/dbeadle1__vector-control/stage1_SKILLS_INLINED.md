---
name: vector-control
description: Control a Vector robot via Wirepod’s local HTTP API on the same network. Use when you need to move Vector, tilt head/lift, speak text, capture camera frames, or run patrol/explore routines from the Pi/Wirepod host. Includes a CLI helper script and endpoint reference.
---

# Vector Control

## Overview
Control Vector through Wirepod’s `/api-sdk/*` endpoints and the camera stream at `/cam-stream`. Use this skill for movement, speech, camera snapshots, patrols, and exploration from the Pi.

## Quick start (CLI)
Use the bundled script:

```bash
python3 skills/vector-control/scripts/vector_control.py --serial <ESN> assume
python3 skills/vector-control/scripts/vector_control.py --serial <ESN> say --text "Hello Dom"
python3 skills/vector-control/scripts/vector_control.py --serial <ESN> move --lw 160 --rw 160 --time 1.5
python3 skills/vector-control/scripts/vector_control.py --serial <ESN> snapshot --out /tmp/vector.mjpg
```

### Find ESN/serial
If you don’t have it, read:
- `/etc/wire-pod/wire-pod/jdocs/botSdkInfo.json`

## Tasks

### 1) Assume / Release control
Always assume before movement, and release if the bot tips or a human needs manual control.

```bash
python3 .../vector_control.py --serial <ESN> assume
python3 .../vector_control.py --serial <ESN> release
```

### 2) Movement
- `move` sends wheel speeds (0–200 typical). Use short timed moves.

```bash
python3 .../vector_control.py --serial <ESN> move --lw 120 --rw 120 --time 1.0
```

### 3) Head / Lift
```bash
python3 .../vector_control.py --serial <ESN> head --speed -2 --time 1.0
python3 .../vector_control.py --serial <ESN> lift --speed 2 --time 1.0
```

### 4) Speech
Speech can be interrupted by motion/camera. If it fails, pause after speaking before moving.

```bash
python3 .../vector_control.py --serial <ESN> say --text "Sneaking forward"
# wait 1–2s, then move
```

### 5) Camera snapshot
`/cam-stream` returns MJPG. Save it and convert to JPEG if needed (ffmpeg).

```bash
python3 .../vector_control.py --serial <ESN> snapshot --out /tmp/vector.mjpg
ffmpeg -y -loglevel error -i /tmp/vector.mjpg -frames:v 1 /tmp/vector.jpg
```

### 6) Play Audio (MP3/WAV)
Streams an audio file through Vector's speaker. Automatically converts to the required format (8kHz mono WAV).

```bash
python3 .../vector_control.py --serial <ESN> play --file /path/to/music.mp3
```

### 7) Patrol (deterministic sweep)
```bash
python3 .../vector_control.py --serial <ESN> patrol --steps 6 --speed 140 --step-time 1.2 --turn-time 0.8 --speak --phrase "Patrolling"
```

### 8) Explore (randomized wander)
```bash
python3 .../vector_control.py --serial <ESN> explore --steps 8 --speak --phrase "Exploring"
```

## References
- `references/wirepod-api.md` — endpoint list and notes.

## Resources
### scripts/
- `vector_control.py` — CLI for basic control + patrol/explore routines.

### references/
- `wirepod-api.md` — HTTP API endpoints and usage notes.

## [Additional Markdown]

### references/wirepod-api.md

# Wirepod HTTP API (Vector control)

## Base
- Default: `http://localhost:8080`
- Use `serial=<ESN>` on all endpoints

## Core control
- `POST /api-sdk/assume_behavior_control?priority=high&serial=ESN`
- `POST /api-sdk/release_behavior_control?serial=ESN`
- `POST /api-sdk/move_wheels?lw=INT&rw=INT&serial=ESN`
- `POST /api-sdk/move_head?speed=INT&serial=ESN`
- `POST /api-sdk/move_lift?speed=INT&serial=ESN`
- `POST /api-sdk/say_text?text=URLENCODED&serial=ESN`
- `POST /api-sdk/volume?volume=0-5&serial=ESN`

## Camera
- MJPG stream: `GET /cam-stream?serial=ESN`
- Stop stream: `POST /api-sdk/stop_cam_stream?serial=ESN`

## Notes
- `lw`/`rw` values ~0–200 typical; higher = faster.
- When mixing speech + motion, add a pause after `say_text` to avoid interruption.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dbeadle1",
  "slug": "vector-control",
  "displayName": "Vector Control",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770137231876,
    "commit": "https://github.com/clawdbot/skills/commit/75b43a125c6ce1efcfa23d87eb36ff69f3866a9b"
  },
  "history": []
}
```

### scripts/vector_control.py

```python
#!/usr/bin/env python3
import argparse, time, urllib.request, urllib.parse, sys, random, subprocess, os, uuid

def post(base, path, params):
    q = urllib.parse.urlencode(params)
    url = f"{base}{path}?{q}"
    req = urllib.request.Request(url, method="POST")
    with urllib.request.urlopen(req) as r:
        return r.read()

def upload_audio(base, serial, filepath):
    # Endpoint
    url = f"{base}/api-sdk/play_sound?serial={serial}"
    
    # Boundary for multipart
    boundary = uuid.uuid4().hex
    headers = {
        "Content-Type": f"multipart/form-data; boundary={boundary}",
        "User-Agent": "Clawdbot-Vector-Control"
    }
    
    # Read file
    with open(filepath, "rb") as f:
        file_data = f.read()
        
    # Construct body manually
    # --boundary
    # Content-Disposition: form-data; name="sound"; filename="processed.wav"
    # Content-Type: audio/wav
    #
    # <data>
    # --boundary--
    
    body = []
    body.append(f"--{boundary}".encode())
    body.append(b'Content-Disposition: form-data; name="sound"; filename="processed.wav"')
    body.append(b"Content-Type: audio/wav")
    body.append(b"")
    body.append(file_data)
    body.append(f"--{boundary}--".encode())
    body.append(b"")
    
    payload = b"\r\n".join(body)
    
    req = urllib.request.Request(url, data=payload, headers=headers, method="POST")
    with urllib.request.urlopen(req) as r:
        return r.read()

def get(base, path, params):
    q = urllib.parse.urlencode(params)
    url = f"{base}{path}?{q}"
    with urllib.request.urlopen(url) as r:
        return r.read()

def main():
    p = argparse.ArgumentParser(description="Control Vector via Wirepod HTTP API")
    p.add_argument("--base", default="http://localhost:8080", help="Wirepod base URL")
    p.add_argument("--serial", required=True, help="Vector ESN/serial")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("assume")
    sub.add_parser("release")

    say = sub.add_parser("say")
    say.add_argument("--text", required=True)

    move = sub.add_parser("move")
    move.add_argument("--lw", type=int, required=True)
    move.add_argument("--rw", type=int, required=True)
    move.add_argument("--time", type=float, default=0, help="Seconds to move before stop (0 = no auto-stop)")

    head = sub.add_parser("head")
    head.add_argument("--speed", type=int, required=True)
    head.add_argument("--time", type=float, default=0)

    lift = sub.add_parser("lift")
    lift.add_argument("--speed", type=int, required=True)
    lift.add_argument("--time", type=float, default=0)

    snap = sub.add_parser("snapshot")
    snap.add_argument("--out", required=True, help="Output file for MJPG stream")

    play = sub.add_parser("play")
    play.add_argument("--file", required=True, help="Path to audio file (mp3/wav/ogg)")

    patrol = sub.add_parser("patrol")
    patrol.add_argument("--steps", type=int, default=6, help="Number of move steps")
    patrol.add_argument("--speed", type=int, default=140, help="Wheel speed")
    patrol.add_argument("--step-time", type=float, default=1.2, help="Seconds per forward move")
    patrol.add_argument("--turn-time", type=float, default=0.8, help="Seconds per turn")
    patrol.add_argument("--pause", type=float, default=0.4, help="Pause between actions")
    patrol.add_argument("--speak", action="store_true", help="Speak before each move")
    patrol.add_argument("--phrase", default="Patrolling", help="Base phrase for speech")

    explore = sub.add_parser("explore")
    explore.add_argument("--steps", type=int, default=8)
    explore.add_argument("--speed-min", type=int, default=110)
    explore.add_argument("--speed-max", type=int, default=190)
    explore.add_argument("--move-min", type=float, default=0.8)
    explore.add_argument("--move-max", type=float, default=1.8)
    explore.add_argument("--turn-min", type=float, default=0.6)
    explore.add_argument("--turn-max", type=float, default=1.4)
    explore.add_argument("--pause", type=float, default=0.4)
    explore.add_argument("--speak", action="store_true")
    explore.add_argument("--phrase", default="Exploring")

    args = p.parse_args()
    base = args.base.rstrip("/")
    serial = args.serial

    if args.cmd == "assume":
        post(base, "/api-sdk/assume_behavior_control", {"priority":"high","serial":serial})
    elif args.cmd == "release":
        post(base, "/api-sdk/release_behavior_control", {"serial":serial})
    elif args.cmd == "say":
        post(base, "/api-sdk/say_text", {"text":args.text, "serial":serial})
    elif args.cmd == "move":
        post(base, "/api-sdk/move_wheels", {"lw":args.lw, "rw":args.rw, "serial":serial})
        if args.time and args.time > 0:
            time.sleep(args.time)
            post(base, "/api-sdk/move_wheels", {"lw":0, "rw":0, "serial":serial})
    elif args.cmd == "head":
        post(base, "/api-sdk/move_head", {"speed":args.speed, "serial":serial})
        if args.time and args.time > 0:
            time.sleep(args.time)
            post(base, "/api-sdk/move_head", {"speed":0, "serial":serial})
    elif args.cmd == "lift":
        post(base, "/api-sdk/move_lift", {"speed":args.speed, "serial":serial})
        if args.time and args.time > 0:
            time.sleep(args.time)
            post(base, "/api-sdk/move_lift", {"speed":0, "serial":serial})
    elif args.cmd == "snapshot":
        data = get(base, "/cam-stream", {"serial":serial})
        with open(args.out, "wb") as f:
            f.write(data)
    elif args.cmd == "play":
        # Convert audio to required format: WAV, mono, 8kHz, PCM 16-bit
        temp_wav = f"/tmp/vector_audio_{uuid.uuid4().hex}.wav"
        print(f"Processing audio: {args.file} -> {temp_wav}")
        try:
            # ffmpeg -i input -ac 1 -ar 8000 -acodec pcm_s16le output.wav
            subprocess.run([
                "ffmpeg", "-y", "-i", args.file, 
                "-ac", "1", "-ar", "8000", 
                "-f", "wav", "-c:a", "pcm_s16le", 
                "-loglevel", "error",
                temp_wav
            ], check=True)
            
            print("Uploading to Vector...")
            upload_audio(base, serial, temp_wav)
            print("Audio sent successfully.")
        except subprocess.CalledProcessError as e:
            print(f"Error converting audio: {e}")
        except Exception as e:
            print(f"Error uploading audio: {e}")
        finally:
            if os.path.exists(temp_wav):
                os.remove(temp_wav)
    elif args.cmd == "patrol":
        post(base, "/api-sdk/assume_behavior_control", {"priority":"high","serial":serial})
        for i in range(args.steps):
            if args.speak:
                post(base, "/api-sdk/say_text", {"text":f"{args.phrase} {i+1}", "serial":serial})
                time.sleep(1.2)
            post(base, "/api-sdk/move_wheels", {"lw":args.speed, "rw":args.speed, "serial":serial})
            time.sleep(args.step_time)
            post(base, "/api-sdk/move_wheels", {"lw":0, "rw":0, "serial":serial})
            time.sleep(args.pause)
            # alternate left/right turn
            if i % 2 == 0:
                post(base, "/api-sdk/move_wheels", {"lw":60, "rw":args.speed, "serial":serial})
            else:
                post(base, "/api-sdk/move_wheels", {"lw":args.speed, "rw":60, "serial":serial})
            time.sleep(args.turn_time)
            post(base, "/api-sdk/move_wheels", {"lw":0, "rw":0, "serial":serial})
            time.sleep(args.pause)
    elif args.cmd == "explore":
        post(base, "/api-sdk/assume_behavior_control", {"priority":"high","serial":serial})
        for i in range(args.steps):
            if args.speak:
                post(base, "/api-sdk/say_text", {"text":f"{args.phrase} {i+1}", "serial":serial})
                time.sleep(1.2)
            speed = random.randint(args.speed_min, args.speed_max)
            move_t = random.uniform(args.move_min, args.move_max)
            turn_t = random.uniform(args.turn_min, args.turn_max)
            post(base, "/api-sdk/move_wheels", {"lw":speed, "rw":speed, "serial":serial})
            time.sleep(move_t)
            post(base, "/api-sdk/move_wheels", {"lw":0, "rw":0, "serial":serial})
            time.sleep(args.pause)
            # random turn direction
            if random.random() < 0.5:
                post(base, "/api-sdk/move_wheels", {"lw":60, "rw":speed, "serial":serial})
            else:
                post(base, "/api-sdk/move_wheels", {"lw":speed, "rw":60, "serial":serial})
            time.sleep(turn_t)
            post(base, "/api-sdk/move_wheels", {"lw":0, "rw":0, "serial":serial})
            time.sleep(args.pause)
    else:
        p.print_help(); sys.exit(2)

if __name__ == "__main__":
    main()
```

