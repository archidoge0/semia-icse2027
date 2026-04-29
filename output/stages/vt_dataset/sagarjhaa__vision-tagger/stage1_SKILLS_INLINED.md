---
name: vision-tagger
description: Tag and annotate images using Apple Vision framework (macOS only). Detects faces, bodies, hands, text (OCR), barcodes, objects, scene labels, and saliency regions. Use for image analysis, photo tagging, posture monitoring, or any task requiring computer vision on images.
homepage: https://clawhub.ai/skills/vision-tagger
metadata: {"clawdbot":{"emoji":"👁️","requires":{"os":"macos","bins":["swiftc","python3"]},"install":[{"id":"xcode","kind":"shell","command":"xcode-select --install","label":"Install Xcode CLI tools"},{"id":"pillow","kind":"shell","command":"pip3 install Pillow","label":"Install Pillow"}]}}
---

# Vision Tagger

macOS-native image analysis using Apple's Vision framework. All processing is local — no cloud APIs, no API keys needed.

## Requirements

- macOS 12+ (Monterey or later)
- Xcode Command Line Tools
- Python 3 with Pillow

## Setup (one-time)

```bash
# Install Xcode CLI tools if needed
xcode-select --install

# Install Pillow
pip3 install Pillow

# Compile the Swift binary
cd scripts/
swiftc -O -o image_tagger image_tagger.swift
```

## Usage

### Analyze image → JSON

```bash
./scripts/image_tagger /path/to/photo.jpg
```

Output includes:
- `faces` — bounding boxes, roll/yaw/pitch, landmarks (eyes, nose, mouth)
- `bodies` — 18 skeleton joints with confidence scores
- `hands` — 21 joints per hand (left/right)
- `text` — OCR results with bounding boxes
- `labels` — scene classification (desk, outdoor, clothing, etc.)
- `barcodes` — QR codes, UPC, etc.
- `saliency` — attention and objectness regions

### Annotate image with boxes

```bash
python3 scripts/annotate_image.py photo.jpg output.jpg
```

Draws colored boxes:
- 🟢 Green: faces
- 🟠 Orange: body skeleton
- 🟣 Magenta: hands
- 🔵 Cyan: text regions
- 🟡 Yellow: rectangles/objects
- Scene labels at bottom

### Python integration

```python
import subprocess, json

def analyze(path):
    r = subprocess.run(['./scripts/image_tagger', path], capture_output=True, text=True)
    return json.loads(r.stdout[r.stdout.find('{'):])

tags = analyze('photo.jpg')
print(tags['labels'])  # [{'label': 'desk', 'confidence': 0.85}, ...]
print(tags['faces'])   # [{'bbox': {...}, 'confidence': 0.99, 'yaw': 5.2}]
```

## Example JSON Output

```json
{
  "dimensions": {"width": 1920, "height": 1080},
  "faces": [{"bbox": {"x": 0.3, "y": 0.4, "width": 0.15, "height": 0.2}, "confidence": 0.99, "roll": -2, "yaw": 5}],
  "bodies": [{"joints": {"head_joint": {"x": 0.5, "y": 0.7, "confidence": 0.9}, "left_shoulder": {...}}, "confidence": 1}],
  "hands": [{"chirality": "left", "joints": {"VNHLKWRI": {"x": 0.4, "y": 0.3, "confidence": 0.85}}}],
  "text": [{"text": "HELLO", "confidence": 0.95, "bbox": {...}}],
  "labels": [{"label": "outdoor", "confidence": 0.88}, {"label": "sky", "confidence": 0.75}],
  "saliency": {"attentionBased": [{"x": 0.2, "y": 0.1, "width": 0.6, "height": 0.8}]}
}
```

## Detection Capabilities

| Feature | Details |
|---------|---------|
| Faces | Bounding box, confidence, roll/yaw/pitch angles, 76-point landmarks |
| Bodies | 18 joints: head, neck, shoulders, elbows, wrists, hips, knees, ankles |
| Hands | 21 joints per hand, left/right chirality |
| Text (OCR) | Recognized text with confidence and bounding boxes |
| Labels | 1000+ scene/object categories (clothing, furniture, outdoor, etc.) |
| Barcodes | QR, UPC, EAN, Code128, PDF417, Aztec, DataMatrix |
| Saliency | Attention-based and objectness-based regions |

## Use Cases

- **Photo tagging** — Auto-tag photos with detected objects/scenes
- **Posture monitoring** — Track face/body position for ergonomics
- **Document scanning** — Extract text from images
- **Security** — Detect people in camera feeds
- **Accessibility** — Describe image contents

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sagarjhaa",
  "slug": "vision-tagger",
  "displayName": "Vision Tagger",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771296508601,
    "commit": "https://github.com/openclaw/skills/commit/f2774d8b1c6e74492f279bf7b8ace71ec6943a02"
  },
  "history": []
}
```

### scripts/annotate_image.py

```python
#!/usr/bin/env python3
"""
annotate_image.py - Draw detection results on images
Uses image_tagger output to annotate photos with boxes and labels
"""

import json
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

SCRIPT_DIR = Path(__file__).parent
TAGGER_BIN = SCRIPT_DIR / "image_tagger"

# Colors for different detection types (R, G, B)
COLORS = {
    'face': (0, 255, 0),       # Green
    'body': (255, 165, 0),     # Orange
    'hand': (255, 0, 255),     # Magenta
    'text': (0, 255, 255),     # Cyan
    'object': (255, 255, 0),   # Yellow
    'barcode': (255, 0, 0),    # Red
    'label': (255, 255, 255),  # White
    'saliency': (128, 128, 255), # Light blue
}

def get_font(size=20):
    """Try to get a nice font, fall back to default"""
    font_paths = [
        "/System/Library/Fonts/Helvetica.ttc",
        "/System/Library/Fonts/SFNSMono.ttf",
        "/Library/Fonts/Arial.ttf",
    ]
    for fp in font_paths:
        try:
            return ImageFont.truetype(fp, size)
        except:
            pass
    return ImageFont.load_default()

def denormalize_bbox(bbox, width, height):
    """Convert normalized (0-1) bbox to pixel coordinates"""
    # Vision uses bottom-left origin, PIL uses top-left
    x = int(bbox['x'] * width)
    y = int((1 - bbox['y'] - bbox['height']) * height)  # Flip Y
    w = int(bbox['width'] * width)
    h = int(bbox['height'] * height)
    return (x, y, x + w, y + h)

def draw_box(draw, bbox, width, height, color, label, font):
    """Draw a bounding box with label"""
    coords = denormalize_bbox(bbox, width, height)
    
    # Draw box
    draw.rectangle(coords, outline=color, width=3)
    
    # Draw label background
    text_bbox = draw.textbbox((0, 0), label, font=font)
    text_w = text_bbox[2] - text_bbox[0]
    text_h = text_bbox[3] - text_bbox[1]
    
    label_x = coords[0]
    label_y = coords[1] - text_h - 4
    if label_y < 0:
        label_y = coords[3] + 2
    
    draw.rectangle([label_x, label_y, label_x + text_w + 6, label_y + text_h + 4], fill=color)
    draw.text((label_x + 3, label_y + 2), label, fill=(0, 0, 0), font=font)

def draw_joints(draw, joints, width, height, color):
    """Draw body/hand pose joints"""
    points = []
    for name, joint in joints.items():
        if joint['confidence'] > 0.3:
            x = int(joint['x'] * width)
            y = int((1 - joint['y']) * height)  # Flip Y
            points.append((x, y, name))
            # Draw joint point
            draw.ellipse([x-4, y-4, x+4, y+4], fill=color, outline=(0,0,0))
    return points

def annotate_image(image_path, output_path=None):
    """Run tagger and annotate the image"""
    image_path = Path(image_path)
    
    if output_path is None:
        output_path = image_path.parent / f"{image_path.stem}_annotated{image_path.suffix}"
    else:
        output_path = Path(output_path)
    
    # Run tagger
    result = subprocess.run(
        [str(TAGGER_BIN), str(image_path)],
        capture_output=True, text=True
    )
    
    if result.returncode != 0:
        print(f"Tagger failed: {result.stderr}", file=sys.stderr)
        return None
    
    # Parse JSON (skip any debug output before the JSON)
    output = result.stdout
    json_start = output.find('{')
    if json_start == -1:
        print("No JSON in tagger output", file=sys.stderr)
        return None
    
    tags = json.loads(output[json_start:])
    
    # Load image
    img = Image.open(image_path)
    draw = ImageDraw.Draw(img)
    width, height = img.size
    font = get_font(18)
    font_small = get_font(14)
    
    # Draw saliency regions (background, subtle)
    if tags.get('saliency'):
        for bbox in tags['saliency'].get('attentionBased', []):
            coords = denormalize_bbox(bbox, width, height)
            draw.rectangle(coords, outline=COLORS['saliency'], width=2)
    
    # Draw rectangles/objects
    for obj in tags.get('objects', []):
        draw_box(draw, obj['bbox'], width, height, COLORS['object'], 
                 f"{obj['label']} ({obj['confidence']:.0%})", font_small)
    
    # Draw faces
    for i, face in enumerate(tags.get('faces', [])):
        label = f"face {i+1}"
        if face.get('roll') is not None:
            label += f" (roll:{face['roll']:.0f}°)"
        draw_box(draw, face['bbox'], width, height, COLORS['face'], label, font)
    
    # Draw bodies
    for i, body in enumerate(tags.get('bodies', [])):
        if body.get('joints'):
            draw_joints(draw, body['joints'], width, height, COLORS['body'])
    
    # Draw hands
    for hand in tags.get('hands', []):
        if hand.get('joints'):
            color = (255, 100, 100) if hand['chirality'] == 'left' else (100, 255, 100)
            draw_joints(draw, hand['joints'], width, height, color)
    
    # Draw text regions
    for text in tags.get('text', []):
        label = text['text'][:30] + ('...' if len(text['text']) > 30 else '')
        draw_box(draw, text['bbox'], width, height, COLORS['text'], label, font_small)
    
    # Draw barcodes
    for barcode in tags.get('barcodes', []):
        label = f"{barcode['symbology']}: {barcode['payload'][:20]}"
        draw_box(draw, barcode['bbox'], width, height, COLORS['barcode'], label, font_small)
    
    # Draw labels in corner
    labels = tags.get('labels', [])
    if labels:
        label_text = "Scene: " + ", ".join([f"{l['label']} ({l['confidence']:.0%})" for l in labels[:5]])
        text_bbox = draw.textbbox((0, 0), label_text, font=font_small)
        text_w = text_bbox[2] - text_bbox[0]
        text_h = text_bbox[3] - text_bbox[1]
        
        # Background
        draw.rectangle([10, height - text_h - 20, text_w + 20, height - 10], fill=(0, 0, 0, 180))
        draw.text((15, height - text_h - 15), label_text, fill=COLORS['label'], font=font_small)
    
    # Save
    img.save(output_path, quality=95)
    print(f"Saved: {output_path}")
    
    # Return summary
    summary = {
        'output': str(output_path),
        'faces': len(tags.get('faces', [])),
        'bodies': len(tags.get('bodies', [])),
        'hands': len(tags.get('hands', [])),
        'text_regions': len(tags.get('text', [])),
        'objects': len(tags.get('objects', [])),
        'labels': [l['label'] for l in labels[:5]],
    }
    return summary

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: annotate_image.py <image_path> [output_path]")
        sys.exit(1)
    
    image_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else None
    
    result = annotate_image(image_path, output_path)
    if result:
        print(json.dumps(result, indent=2))
```

### scripts/image_tagger.swift

```swift
#!/usr/bin/env swift
//
// image_tagger.swift - Comprehensive image tagging using Vision framework
// Usage: swift image_tagger.swift <image_path>
// Output: JSON with all detected elements
//

import Foundation
import Vision
import AppKit

// MARK: - Data Structures

struct ImageTags: Codable {
    let imagePath: String
    let timestamp: String
    let dimensions: ImageSize
    let faces: [FaceInfo]
    let objects: [ObjectInfo]
    let text: [TextInfo]
    let labels: [LabelInfo]
    let barcodes: [BarcodeInfo]
    let bodies: [BodyInfo]
    let hands: [HandInfo]
    let saliency: SaliencyInfo?
    let error: String?
}

struct ImageSize: Codable {
    let width: Int
    let height: Int
}

struct FaceInfo: Codable {
    let bbox: BoundingBox
    let confidence: Double
    let roll: Double?
    let yaw: Double?
    let pitch: Double?
    let landmarks: [String: [Double]]?
}

struct BoundingBox: Codable {
    let x: Double
    let y: Double
    let width: Double
    let height: Double
}

struct ObjectInfo: Codable {
    let label: String
    let confidence: Double
    let bbox: BoundingBox
}

struct TextInfo: Codable {
    let text: String
    let confidence: Double
    let bbox: BoundingBox
}

struct LabelInfo: Codable {
    let label: String
    let confidence: Double
}

struct BarcodeInfo: Codable {
    let payload: String
    let symbology: String
    let bbox: BoundingBox
}

struct BodyInfo: Codable {
    let joints: [String: JointInfo]
    let confidence: Double
}

struct JointInfo: Codable {
    let x: Double
    let y: Double
    let confidence: Double
}

struct HandInfo: Codable {
    let chirality: String  // left or right
    let joints: [String: JointInfo]
    let confidence: Double
}

struct SaliencyInfo: Codable {
    let attentionBased: [BoundingBox]
    let objectnessBased: [BoundingBox]
}

// MARK: - Main

func main() {
    guard CommandLine.arguments.count > 1 else {
        let error = ImageTags(
            imagePath: "", timestamp: ISO8601DateFormatter().string(from: Date()),
            dimensions: ImageSize(width: 0, height: 0),
            faces: [], objects: [], text: [], labels: [], barcodes: [], bodies: [], hands: [],
            saliency: nil, error: "Usage: image_tagger <image_path>"
        )
        printJSON(error)
        exit(1)
    }
    
    let imagePath = CommandLine.arguments[1]
    let result = analyzeImage(path: imagePath)
    printJSON(result)
}

func printJSON(_ value: ImageTags) {
    let encoder = JSONEncoder()
    encoder.outputFormatting = [.prettyPrinted, .sortedKeys]
    if let data = try? encoder.encode(value), let str = String(data: data, encoding: .utf8) {
        print(str)
    }
}

func analyzeImage(path: String) -> ImageTags {
    let timestamp = ISO8601DateFormatter().string(from: Date())
    
    guard let image = NSImage(contentsOfFile: path),
          let cgImage = image.cgImage(forProposedRect: nil, context: nil, hints: nil) else {
        return ImageTags(
            imagePath: path, timestamp: timestamp,
            dimensions: ImageSize(width: 0, height: 0),
            faces: [], objects: [], text: [], labels: [], barcodes: [], bodies: [], hands: [],
            saliency: nil, error: "Failed to load image"
        )
    }
    
    let dimensions = ImageSize(width: cgImage.width, height: cgImage.height)
    
    var faces: [FaceInfo] = []
    var objects: [ObjectInfo] = []
    var textResults: [TextInfo] = []
    var labels: [LabelInfo] = []
    var barcodes: [BarcodeInfo] = []
    var bodies: [BodyInfo] = []
    var hands: [HandInfo] = []
    var saliency: SaliencyInfo? = nil
    
    let group = DispatchGroup()
    let queue = DispatchQueue(label: "vision", attributes: .concurrent)
    
    // Face Detection with landmarks
    group.enter()
    queue.async {
        faces = detectFaces(cgImage: cgImage)
        group.leave()
    }
    
    // Text Recognition
    group.enter()
    queue.async {
        textResults = recognizeText(cgImage: cgImage)
        group.leave()
    }
    
    // Image Classification (labels)
    group.enter()
    queue.async {
        labels = classifyImage(cgImage: cgImage)
        group.leave()
    }
    
    // Barcode Detection
    group.enter()
    queue.async {
        barcodes = detectBarcodes(cgImage: cgImage)
        group.leave()
    }
    
    // Body Pose Detection
    group.enter()
    queue.async {
        bodies = detectBodies(cgImage: cgImage)
        group.leave()
    }
    
    // Hand Pose Detection
    group.enter()
    queue.async {
        hands = detectHands(cgImage: cgImage)
        group.leave()
    }
    
    // Saliency Detection
    group.enter()
    queue.async {
        saliency = detectSaliency(cgImage: cgImage)
        group.leave()
    }
    
    // Rectangle/Object Detection
    group.enter()
    queue.async {
        objects = detectRectangles(cgImage: cgImage)
        group.leave()
    }
    
    group.wait()
    
    return ImageTags(
        imagePath: path, timestamp: timestamp, dimensions: dimensions,
        faces: faces, objects: objects, text: textResults, labels: labels,
        barcodes: barcodes, bodies: bodies, hands: hands,
        saliency: saliency, error: nil
    )
}

// MARK: - Detection Functions

func detectFaces(cgImage: CGImage) -> [FaceInfo] {
    var results: [FaceInfo] = []
    let request = VNDetectFaceLandmarksRequest { req, _ in
        guard let observations = req.results as? [VNFaceObservation] else { return }
        for face in observations {
            let bbox = BoundingBox(
                x: face.boundingBox.origin.x,
                y: face.boundingBox.origin.y,
                width: face.boundingBox.width,
                height: face.boundingBox.height
            )
            
            var landmarks: [String: [Double]]? = nil
            if let lm = face.landmarks {
                var lmDict: [String: [Double]] = [:]
                if let leftEye = lm.leftEye?.normalizedPoints {
                    lmDict["leftEye"] = leftEye.flatMap { [$0.x, $0.y] }
                }
                if let rightEye = lm.rightEye?.normalizedPoints {
                    lmDict["rightEye"] = rightEye.flatMap { [$0.x, $0.y] }
                }
                if let nose = lm.nose?.normalizedPoints {
                    lmDict["nose"] = nose.flatMap { [$0.x, $0.y] }
                }
                if let outerLips = lm.outerLips?.normalizedPoints {
                    lmDict["outerLips"] = outerLips.flatMap { [$0.x, $0.y] }
                }
                if !lmDict.isEmpty { landmarks = lmDict }
            }
            
            results.append(FaceInfo(
                bbox: bbox,
                confidence: Double(face.confidence),
                roll: face.roll?.doubleValue.toDegrees,
                yaw: face.yaw?.doubleValue.toDegrees,
                pitch: face.pitch?.doubleValue.toDegrees,
                landmarks: landmarks
            ))
        }
    }
    try? VNImageRequestHandler(cgImage: cgImage).perform([request])
    return results
}

func recognizeText(cgImage: CGImage) -> [TextInfo] {
    var results: [TextInfo] = []
    let request = VNRecognizeTextRequest { req, _ in
        guard let observations = req.results as? [VNRecognizedTextObservation] else { return }
        for obs in observations {
            if let candidate = obs.topCandidates(1).first {
                results.append(TextInfo(
                    text: candidate.string,
                    confidence: Double(candidate.confidence),
                    bbox: BoundingBox(
                        x: obs.boundingBox.origin.x,
                        y: obs.boundingBox.origin.y,
                        width: obs.boundingBox.width,
                        height: obs.boundingBox.height
                    )
                ))
            }
        }
    }
    request.recognitionLevel = .accurate
    try? VNImageRequestHandler(cgImage: cgImage).perform([request])
    return results
}

func classifyImage(cgImage: CGImage) -> [LabelInfo] {
    var results: [LabelInfo] = []
    let request = VNClassifyImageRequest { req, _ in
        guard let observations = req.results as? [VNClassificationObservation] else { return }
        // Top 10 labels with confidence > 0.1
        for obs in observations.prefix(10) where obs.confidence > 0.1 {
            results.append(LabelInfo(
                label: obs.identifier,
                confidence: Double(obs.confidence)
            ))
        }
    }
    try? VNImageRequestHandler(cgImage: cgImage).perform([request])
    return results
}

func detectBarcodes(cgImage: CGImage) -> [BarcodeInfo] {
    var results: [BarcodeInfo] = []
    let request = VNDetectBarcodesRequest { req, _ in
        guard let observations = req.results as? [VNBarcodeObservation] else { return }
        for obs in observations {
            results.append(BarcodeInfo(
                payload: obs.payloadStringValue ?? "",
                symbology: obs.symbology.rawValue,
                bbox: BoundingBox(
                    x: obs.boundingBox.origin.x,
                    y: obs.boundingBox.origin.y,
                    width: obs.boundingBox.width,
                    height: obs.boundingBox.height
                )
            ))
        }
    }
    try? VNImageRequestHandler(cgImage: cgImage).perform([request])
    return results
}

func detectBodies(cgImage: CGImage) -> [BodyInfo] {
    var results: [BodyInfo] = []
    if #available(macOS 12.0, *) {
        let request = VNDetectHumanBodyPoseRequest { req, _ in
            guard let observations = req.results as? [VNHumanBodyPoseObservation] else { return }
            for obs in observations {
                var joints: [String: JointInfo] = [:]
                if let points = try? obs.recognizedPoints(.all) {
                    for (key, point) in points where point.confidence > 0.1 {
                        joints[key.rawValue.rawValue] = JointInfo(
                            x: point.location.x,
                            y: point.location.y,
                            confidence: Double(point.confidence)
                        )
                    }
                }
                results.append(BodyInfo(joints: joints, confidence: Double(obs.confidence)))
            }
        }
        try? VNImageRequestHandler(cgImage: cgImage).perform([request])
    }
    return results
}

func detectHands(cgImage: CGImage) -> [HandInfo] {
    var results: [HandInfo] = []
    if #available(macOS 12.0, *) {
        let request = VNDetectHumanHandPoseRequest { req, _ in
            guard let observations = req.results as? [VNHumanHandPoseObservation] else { return }
            for obs in observations {
                var joints: [String: JointInfo] = [:]
                if let points = try? obs.recognizedPoints(.all) {
                    for (key, point) in points where point.confidence > 0.1 {
                        joints[key.rawValue.rawValue] = JointInfo(
                            x: point.location.x,
                            y: point.location.y,
                            confidence: Double(point.confidence)
                        )
                    }
                }
                let chirality = obs.chirality == .left ? "left" : (obs.chirality == .right ? "right" : "unknown")
                results.append(HandInfo(chirality: chirality, joints: joints, confidence: Double(obs.confidence)))
            }
        }
        request.maximumHandCount = 2
        try? VNImageRequestHandler(cgImage: cgImage).perform([request])
    }
    return results
}

func detectSaliency(cgImage: CGImage) -> SaliencyInfo {
    var attention: [BoundingBox] = []
    var objectness: [BoundingBox] = []
    
    let attentionReq = VNGenerateAttentionBasedSaliencyImageRequest { req, _ in
        if let obs = req.results?.first as? VNSaliencyImageObservation,
           let objects = obs.salientObjects {
            attention = objects.map { BoundingBox(x: $0.boundingBox.origin.x, y: $0.boundingBox.origin.y, width: $0.boundingBox.width, height: $0.boundingBox.height) }
        }
    }
    
    let objectnessReq = VNGenerateObjectnessBasedSaliencyImageRequest { req, _ in
        if let obs = req.results?.first as? VNSaliencyImageObservation,
           let objects = obs.salientObjects {
            objectness = objects.map { BoundingBox(x: $0.boundingBox.origin.x, y: $0.boundingBox.origin.y, width: $0.boundingBox.width, height: $0.boundingBox.height) }
        }
    }
    
    try? VNImageRequestHandler(cgImage: cgImage).perform([attentionReq, objectnessReq])
    return SaliencyInfo(attentionBased: attention, objectnessBased: objectness)
}

func detectRectangles(cgImage: CGImage) -> [ObjectInfo] {
    var results: [ObjectInfo] = []
    let request = VNDetectRectanglesRequest { req, _ in
        guard let observations = req.results as? [VNRectangleObservation] else { return }
        for (i, obs) in observations.enumerated() {
            results.append(ObjectInfo(
                label: "rectangle_\(i)",
                confidence: Double(obs.confidence),
                bbox: BoundingBox(
                    x: obs.boundingBox.origin.x,
                    y: obs.boundingBox.origin.y,
                    width: obs.boundingBox.width,
                    height: obs.boundingBox.height
                )
            ))
        }
    }
    request.maximumObservations = 10
    try? VNImageRequestHandler(cgImage: cgImage).perform([request])
    return results
}

// MARK: - Helpers

extension Double {
    var toDegrees: Double { self * 180 / .pi }
}

main()
```

### scripts/setup.sh

```shell
#!/bin/bash
# Vision Tagger Setup Script
# Compiles the Swift binary and installs Python dependencies

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "🔧 Vision Tagger Setup"
echo "======================"

# Check macOS
if [[ "$(uname)" != "Darwin" ]]; then
    echo "❌ Error: This skill requires macOS (uses Apple Vision framework)"
    exit 1
fi

# Check Xcode CLI tools
if ! command -v swiftc &> /dev/null; then
    echo "📦 Installing Xcode Command Line Tools..."
    xcode-select --install
    echo "⏳ Please complete the Xcode installation and run this script again."
    exit 1
fi

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Error: Python 3 is required"
    exit 1
fi

# Install Pillow if needed
if ! python3 -c "import PIL" 2>/dev/null; then
    echo "📦 Installing Pillow..."
    pip3 install Pillow
fi

# Compile Swift binary
echo "🔨 Compiling image_tagger..."
cd "$SCRIPT_DIR"
swiftc -O -o image_tagger image_tagger.swift

# Verify
if [[ -x "$SCRIPT_DIR/image_tagger" ]]; then
    echo "✅ Setup complete!"
    echo ""
    echo "Usage:"
    echo "  $SCRIPT_DIR/image_tagger /path/to/image.jpg"
    echo "  python3 $SCRIPT_DIR/annotate_image.py /path/to/image.jpg"
else
    echo "❌ Compilation failed"
    exit 1
fi
```

