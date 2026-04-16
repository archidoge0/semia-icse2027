---
name: Cameras
slug: cameras
version: 1.0.1
description: Connect to security cameras, capture snapshots, and process video feeds with protocol support.
changelog: User-driven credential model, declared tool requirements
metadata: {"clawdbot":{"emoji":"📷","requires":{"bins":["ffmpeg"]},"os":["linux","darwin"]}}
---

## Scope

This skill:
- ✅ Generates camera capture commands
- ✅ Guides integration with security systems
- ✅ Provides troubleshooting for camera issues

**User-driven model:**
- User provides camera credentials (RTSP URLs, passwords)
- User runs capture commands
- User installs required tools

This skill does NOT:
- ❌ Store camera credentials
- ❌ Run captures automatically without user request
- ❌ Access cameras without user-provided access info

## Requirements

**Required:**
- `ffmpeg` — for capture and recording

**Optional (user installs if needed):**
- `gphoto2` — for DSLR/mirrorless control
- `v4l2-ctl` — for USB cameras on Linux

## Quick Reference

| Topic | File |
|-------|------|
| Security camera integration | `security-integration.md` |
| USB/webcam capture | `capture.md` |
| DSLR control | `photography-control.md` |
| Video processing | `processing.md` |

## Core Rules

### 1. User Provides Camera Access
When user requests capture:
```
User: "Snapshot from my front door camera"
Agent: "I need the RTSP URL. Format: rtsp://user:pass@ip/stream
        Provide it or set CAMERA_FRONT_URL in env."
User: "rtsp://admin:pass@192.168.1.50/stream1"
→ Agent generates: ffmpeg -i "URL" -frames:v 1 snapshot.jpg
```

### 2. Common Commands
```bash
# Snapshot from RTSP (user provides URL)
ffmpeg -i "$RTSP_URL" -frames:v 1 snapshot.jpg

# Record 10s clip
ffmpeg -i "$RTSP_URL" -t 10 -c copy clip.mp4

# Webcam snapshot (macOS)
ffmpeg -f avfoundation -i "0" -frames:v 1 webcam.jpg

# Webcam snapshot (Linux)
ffmpeg -f v4l2 -i /dev/video0 -frames:v 1 webcam.jpg
```

### 3. Protocol Reference
| Protocol | Use Case | URL Format |
|----------|----------|------------|
| RTSP | IP cameras | `rtsp://user:pass@ip:554/stream` |
| HTTP | Simple cams | `http://ip/snapshot.jpg` |
| V4L2 | USB cameras | `/dev/video0` |

### 4. Integration Patterns
**With Home Assistant:**
```
GET /api/camera_proxy/camera.front_door
```
User provides HA URL and token.

**With Frigate:**
- MQTT: `frigate/events` for alerts
- HTTP: `/api/events/{id}/snapshot.jpg`

### 5. Security
- Never log camera URLs with credentials
- Recommend user stores URLs in env vars
- RTSP streams may be unencrypted — warn about LAN security

## [Additional Markdown]

### capture.md

# Webcam and USB Camera Capture

## Listing Available Cameras

### macOS
```bash
ffmpeg -f avfoundation -list_devices true -i ""
# Output: [0] FaceTime HD Camera, [1] Capture Card, etc.
```

### Linux
```bash
v4l2-ctl --list-devices
ls /dev/video*
```

### Windows
```bash
ffmpeg -f dshow -list_devices true -i dummy
```

## Capturing Snapshots

### macOS
```bash
# Device index 0 (usually built-in webcam)
ffmpeg -f avfoundation -framerate 30 -i "0" -frames:v 1 snapshot.jpg
```

### Linux
```bash
ffmpeg -f v4l2 -i /dev/video0 -frames:v 1 snapshot.jpg
```

### With OpenCV (Python)
```python
import cv2

cap = cv2.VideoCapture(0)  # Device index
ret, frame = cap.read()
cv2.imwrite('snapshot.jpg', frame)
cap.release()
```

## Recording Clips

```bash
# Record 10 seconds from webcam
ffmpeg -f avfoundation -framerate 30 -i "0" -t 10 -c:v libx264 clip.mp4
```

## Using Phone as Camera

### iPhone → Mac
1. Connect via USB or same WiFi
2. Use Continuity Camera (macOS Ventura+)
3. Appears as standard video device

### Android → Any
1. Install DroidCam or IP Webcam
2. Connect via USB (DroidCam) or get RTSP URL (IP Webcam)
3. `ffmpeg -i "http://phone-ip:8080/video" -frames:v 1 snap.jpg`

### IP Webcam (Android)
```bash
# After starting IP Webcam app
curl "http://192.168.1.50:8080/shot.jpg" -o snapshot.jpg
ffmpeg -i "http://192.168.1.50:8080/video" -t 5 clip.mp4
```

## Capture Cards

HDMI capture cards (Elgato, generic USB) appear as webcams:
```bash
# Find device
ffmpeg -f avfoundation -list_devices true -i ""
# Capture
ffmpeg -f avfoundation -i "2" -frames:v 1 capture.jpg
```

## Agent Integration Pattern

```python
import subprocess
import tempfile

def capture_webcam(device_index=0):
    """Capture snapshot from webcam"""
    with tempfile.NamedTemporaryFile(suffix='.jpg', delete=False) as f:
        output = f.name
    
    cmd = [
        'ffmpeg', '-y',
        '-f', 'avfoundation',  # or v4l2 on Linux
        '-framerate', '30',
        '-i', str(device_index),
        '-frames:v', '1',
        '-q:v', '2',
        output
    ]
    subprocess.run(cmd, capture_output=True)
    return output

def list_cameras():
    """List available cameras"""
    result = subprocess.run(
        ['ffmpeg', '-f', 'avfoundation', '-list_devices', 'true', '-i', ''],
        capture_output=True, text=True
    )
    return result.stderr  # ffmpeg outputs to stderr
```

## Common Issues

| Issue | Solution |
|-------|----------|
| Permission denied | macOS: System Preferences → Privacy → Camera |
| Device busy | Close other apps using camera |
| Black frames | Add `-framerate 30` or use device's native rate |
| Wrong camera | List devices first, use correct index |
| Low quality | Add `-q:v 2` or increase `-b:v` for video |

### photography-control.md

# DSLR / Mirrorless Control

## gPhoto2 (Universal)

Works with most Canon, Nikon, Sony, Fuji, Olympus cameras over USB.

### Installation
```bash
# macOS
brew install gphoto2

# Linux
sudo apt install gphoto2
```

### Basic Commands

```bash
# Detect camera
gphoto2 --auto-detect

# Camera info
gphoto2 --summary

# Capture photo and download
gphoto2 --capture-image-and-download

# Capture to camera only (stay on SD card)
gphoto2 --capture-image

# Download all photos
gphoto2 --get-all-files
```

### Settings Control

```bash
# List all settings
gphoto2 --list-all-config

# Get current ISO
gphoto2 --get-config /main/imgsettings/iso

# Set ISO to 400
gphoto2 --set-config /main/imgsettings/iso=400

# Set aperture (f-number)
gphoto2 --set-config /main/capturesettings/aperture=5.6

# Set shutter speed
gphoto2 --set-config /main/capturesettings/shutterspeed=1/250
```

### Tethered Shooting

```bash
# Capture and save to folder
gphoto2 --capture-image-and-download --filename "shot_%Y%m%d_%H%M%S.jpg"

# Continuous tethering (download as shot)
gphoto2 --capture-tethered --interval 0 --filename "tether_%n.jpg"
```

### Timelapse

```bash
# Take photo every 5 seconds, 100 shots
gphoto2 --capture-image-and-download --interval 5 --frames 100
```

## Python Integration (gphoto2)

```python
import gphoto2 as gp

# Initialize
camera = gp.Camera()
camera.init()

# Capture and download
file_path = camera.capture(gp.GP_CAPTURE_IMAGE)
camera_file = camera.file_get(
    file_path.folder, file_path.name, gp.GP_FILE_TYPE_NORMAL
)
camera_file.save('photo.jpg')

# Change setting
config = camera.get_config()
iso = config.get_child_by_name('iso')
iso.set_value('400')
camera.set_config(config)

# Cleanup
camera.exit()
```

## Vendor SDKs

### Canon (EDSDK)
Official SDK for deeper control. Requires registration.
```python
# Using python-edsdk wrapper
from edsdk import Camera
camera = Camera()
camera.take_picture()
```

### Sony (Remote SDK)
For Alpha/mirrorless via WiFi:
```bash
curl "http://camera-ip/sony/camera/actTakePicture"
```

### Fuji (X App API)
Undocumented but functional via WiFi.

## Common Workflows

### Studio Product Photography
```bash
# Set up
gphoto2 --set-config /main/capturesettings/aperture=8
gphoto2 --set-config /main/imgsettings/iso=100

# Capture sequence
for i in {1..10}; do
    gphoto2 --capture-image-and-download --filename "product_$i.jpg"
    read -p "Press enter for next shot"
done
```

### Focus Stacking
```bash
# Requires manual focus adjustment between shots
# Or use camera's built-in focus bracketing
gphoto2 --set-config /main/capturesettings/focusmode=Manual
# Capture at each focus point
```

### Remote Trigger
```python
import time
import gphoto2 as gp

def wait_for_trigger():
    """Wait for external signal"""
    # Your trigger logic here
    pass

camera = gp.Camera()
camera.init()

while True:
    wait_for_trigger()
    camera.capture(gp.GP_CAPTURE_IMAGE)
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Camera not detected | Unplug/replug, close other apps (Lightroom, Photos) |
| "Camera busy" | Kill `PTPCamera` process on macOS |
| Settings locked | Switch camera to Manual mode |
| Slow download | Use faster SD card, USB 3.0 port |
| Battery drain | Use AC adapter for long sessions |

### macOS Camera Process Conflict
```bash
# Kill Apple's PTP daemon
killall PTPCamera

# Then retry gphoto2
gphoto2 --auto-detect
```

### processing.md

# Video and Image Processing

## Using Vision Models

The simplest approach: capture image, send to vision model.

```python
import base64
import anthropic

# Capture snapshot (see capture.md)
snapshot_path = capture_webcam()

# Send to vision model
with open(snapshot_path, 'rb') as f:
    image_data = base64.standard_b64encode(f.read()).decode()

client = anthropic.Anthropic()
response = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=1024,
    messages=[{
        "role": "user",
        "content": [
            {"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": image_data}},
            {"type": "text", "text": "Describe what you see in this security camera image. Focus on people, vehicles, and any unusual activity."}
        ]
    }]
)
```

## Local Detection with Frigate

Frigate runs YOLO models locally for:
- Person detection
- Vehicle detection
- Animal detection
- Custom objects

**Why use Frigate instead of cloud:**
- No API costs for continuous monitoring
- Works offline
- Privacy (video stays local)
- Real-time alerts via MQTT

## OpenCV Basics

For simple local processing without ML:

```python
import cv2

# Motion detection
def detect_motion(frame1, frame2, threshold=25):
    diff = cv2.absdiff(frame1, frame2)
    gray = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    _, thresh = cv2.threshold(blur, threshold, 255, cv2.THRESH_BINARY)
    contours, _ = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    return len(contours) > 0, contours

# Face detection (Haar cascades)
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

def detect_faces(image_path):
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.1, 4)
    return len(faces), faces
```

## Cloud Vision APIs

### Google Cloud Vision
```python
from google.cloud import vision

def analyze_image(image_path):
    client = vision.ImageAnnotatorClient()
    with open(image_path, 'rb') as f:
        content = f.read()
    
    image = vision.Image(content=content)
    
    # Object detection
    objects = client.object_localization(image=image).localized_object_annotations
    
    # Labels
    labels = client.label_detection(image=image).label_annotations
    
    # Text (OCR)
    text = client.text_detection(image=image).text_annotations
    
    return objects, labels, text
```

### AWS Rekognition
```python
import boto3

def detect_labels(image_path):
    client = boto3.client('rekognition')
    with open(image_path, 'rb') as f:
        image_bytes = f.read()
    
    response = client.detect_labels(
        Image={'Bytes': image_bytes},
        MaxLabels=10
    )
    return response['Labels']
```

## Processing Patterns

### Periodic Monitoring
```python
import time

def monitor_camera(camera_url, check_interval=60):
    last_frame = None
    
    while True:
        frame = capture_snapshot(camera_url)
        
        if last_frame is not None:
            motion, _ = detect_motion(last_frame, frame)
            if motion:
                # Something changed
                description = analyze_with_vision(frame)
                alert_user(description)
        
        last_frame = frame
        time.sleep(check_interval)
```

### Event-Driven (with Frigate)
```python
import paho.mqtt.client as mqtt
import json

def on_message(client, userdata, msg):
    event = json.loads(msg.payload)
    
    if event['type'] == 'new' and event['label'] == 'person':
        # Get snapshot
        snapshot = get_frigate_snapshot(event['id'])
        
        # Describe with vision model
        description = describe_image(snapshot)
        
        # Notify
        notify(f"Person detected: {description}")

client = mqtt.Client()
client.on_message = on_message
client.connect("frigate-host", 1883)
client.subscribe("frigate/events")
client.loop_forever()
```

## When to Use What

| Need | Solution |
|------|----------|
| Quick description | Vision model (Claude, GPT-4V) |
| Continuous monitoring | Frigate (local YOLO) |
| Simple motion | OpenCV frame diff |
| Face detection only | OpenCV Haar or dlib |
| OCR (text in image) | Google Vision or Tesseract |
| Custom objects | Train YOLO, run in Frigate |

## Privacy Considerations

- **Local first**: Frigate, OpenCV, local models
- **Minimize cloud**: Only send snapshots when needed
- **Blur faces**: If recording public areas
- **Retention limits**: Auto-delete old footage
- **Access control**: Encrypt streams, auth required

### security-integration.md

# Security Camera Integration

## Connecting to Common Systems

### Generic IP Cameras (RTSP)

Most IP cameras expose RTSP streams. Find the URL in camera settings or try:
```
rtsp://user:pass@IP:554/stream1
rtsp://user:pass@IP:554/ch01/main/av_stream
rtsp://user:pass@IP:554/Streaming/Channels/101
```

**Snapshot via ffmpeg:**
```bash
ffmpeg -rtsp_transport tcp -i "rtsp://user:pass@IP:554/stream" \
  -frames:v 1 -q:v 2 snapshot.jpg
```

### ONVIF Discovery

Auto-discover cameras on network:
```python
from onvif import ONVIFCamera

# Connect
cam = ONVIFCamera('192.168.1.100', 80, 'admin', 'password')

# Get snapshot URL
media = cam.create_media_service()
profiles = media.GetProfiles()
snapshot_uri = media.GetSnapshotUri({'ProfileToken': profiles[0].token})
```

### Home Assistant Integration

If cameras are in HA, use the proxy endpoint:
```bash
curl -H "Authorization: Bearer $HA_TOKEN" \
  "http://homeassistant.local:8123/api/camera_proxy/camera.front_door" \
  -o snapshot.jpg
```

List all cameras:
```bash
curl -H "Authorization: Bearer $HA_TOKEN" \
  "http://homeassistant.local:8123/api/states" | jq '.[] | select(.entity_id | startswith("camera."))'
```

### Frigate (Recommended)

Frigate runs detection locally. Agent connects for events/clips:

**Get recent events:**
```bash
curl "http://frigate:5000/api/events?limit=10"
```

**Get snapshot of event:**
```bash
curl "http://frigate:5000/api/events/{event_id}/snapshot.jpg" -o event.jpg
```

**MQTT subscription for real-time:**
```
Topic: frigate/events
Payload: {"type": "new", "camera": "front", "label": "person", ...}
```

### Ring (Unofficial)

Ring has no official API. Use `ring-client-api` (Node.js):
```javascript
const { RingApi } = require('ring-client-api');
const ringApi = new RingApi({ refreshToken: 'TOKEN' });
const cameras = await ringApi.getCameras();
const snapshot = await cameras[0].getSnapshot();
```

**Note:** Ring may block unofficial access. Frigate + RTSP proxy more reliable.

### Nest / Google

Requires Device Access API ($5 one-time fee):
1. Create project at device-access.google.com
2. Link Nest account
3. OAuth2 flow for access token
4. Use REST API for snapshots

```bash
curl -H "Authorization: Bearer $TOKEN" \
  "https://smartdevicemanagement.googleapis.com/v1/enterprises/{project}/devices/{device}:executeCommand" \
  -d '{"command": "sdm.devices.commands.CameraEventImage.GenerateImage"}'
```

### UniFi Protect

Local API (no cloud):
```bash
# Get cameras
curl -k "https://unifi-protect:7443/proxy/protect/api/cameras" \
  -H "Authorization: Bearer $TOKEN"

# Snapshot
curl -k "https://unifi-protect:7443/proxy/protect/api/cameras/{id}/snapshot" \
  -o snapshot.jpg
```

## Best Practices

1. **Use Frigate as aggregator** — handles RTSP, does detection, exposes clean API
2. **Don't poll constantly** — use webhooks/MQTT for events
3. **Cache snapshots briefly** — avoid hammering cameras
4. **Separate network** — IoT/cameras on VLAN for security
5. **Local storage preferred** — NVR/NAS, not cloud dependency

## Typical Agent Flow

```
User: "Is anyone at the front door?"

Agent:
1. Get snapshot: curl frigate/api/front_door/latest.jpg
2. Send to vision model: "Describe this image"
3. Vision: "A delivery person holding a package"
4. Reply: "Yes, there's a delivery person with a package at the door."
```

```
User: "Alert me if there's movement in the backyard tonight"

Agent:
1. Subscribe to MQTT: frigate/events (filter: camera=backyard, after=sunset)
2. On event: Get snapshot, describe, notify user
3. "Motion detected in backyard: A cat walking across the lawn"
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "cameras",
  "displayName": "Cameras",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771263610953,
    "commit": "https://github.com/openclaw/skills/commit/969a3199101511921867191395543e7fd7cd4a78"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770929711106,
      "commit": "https://github.com/openclaw/skills/commit/ba3464c51804444fbfdfee7354fb9c58cde8d715"
    }
  ]
}
```

