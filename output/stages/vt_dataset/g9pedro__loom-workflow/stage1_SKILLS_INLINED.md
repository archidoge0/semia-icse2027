---
name: loom-workflow
description: |
  AI-native workflow analyzer for Loom recordings. Breaks down recorded business processes
  into structured, automatable workflows. Use when:
  - Analyzing Loom videos to understand workflows
  - Extracting steps, tools, and decision points from screen recordings
  - Generating Lobster workflow files from video walkthroughs
  - Identifying ambiguities and human intervention points in processes
---

# Loom Workflow Analyzer

Transforms Loom recordings into structured, automatable workflows.

## Quick Start

```bash
# Full pipeline - download, extract, transcribe, analyze
{baseDir}/scripts/loom-workflow analyze https://loom.com/share/abc123

# Individual steps
{baseDir}/scripts/loom-workflow download https://loom.com/share/abc123
{baseDir}/scripts/loom-workflow extract ./video.mp4
{baseDir}/scripts/loom-workflow generate ./analysis.json
```

## Pipeline

1. **Download** - Fetches Loom video via yt-dlp
2. **Smart Extract** - Captures frames at scene changes + transcript timing
3. **Transcribe** - Whisper transcription with word-level timestamps
4. **Analyze** - Multimodal AI analysis (requires vision model)
5. **Generate** - Creates Lobster workflow with approval gates

## Smart Frame Extraction

Frames are captured when:
- **Scene changes** - Significant visual change (ffmpeg scene detection)
- **Speech starts** - New narration segment begins
- **Combined** - Speech + visual change = high-value moment
- **Gap fill** - Max 10s without a frame

## Analysis Output

The analyzer produces:
- `workflow-analysis.json` - Structured workflow definition
- `workflow-summary.md` - Human-readable summary
- `*.lobster` - Executable Lobster workflow file

### Ambiguity Detection

The analyzer flags:
- Unclear mouse movements
- Implicit knowledge ("the usual process")
- Decision points ("depending on...")
- Missing credentials/context
- Tool dependencies

## Vision Analysis Step

After extraction, use the generated prompt with a vision model:

```bash
# The prompt is at: output/workflow-analysis-prompt.md
# Attach frames from: output/frames/

# Example with Claude:
cat output/workflow-analysis-prompt.md | claude --images output/frames/*.jpg
```

Save the JSON response to `workflow-analysis.json`, then:

```bash
{baseDir}/scripts/loom-workflow generate ./output/workflow-analysis.json
```

## Lobster Integration

Generated workflows use:
- `approve` gates for destructive/external actions
- `llm-task` for classification/decision steps
- Resume tokens for interrupted workflows
- JSON piping between steps

## Requirements

- `yt-dlp` - Video download
- `ffmpeg` - Frame extraction + scene detection
- `whisper` - Audio transcription
- Vision-capable LLM for analysis step

## Multilingual Support

Works with any language - Whisper auto-detects and transcribes.
Analysis should be prompted in the video's language for best results.

## [Additional Markdown]

### DESIGN.md

# Loom Workflow Analyzer - Agent-Native Design

## Vision
An agent receives a Loom link and **autonomously**:
1. Downloads the video
2. Extracts key frames + transcribes audio
3. Analyzes each frame using vision capabilities
4. Understands the complete workflow
5. Generates executable Lobster automation

**No human intervention required.**

## Architecture

```
Agent receives: "Analyze this workflow: https://loom.com/share/xxx"
         │
         ▼
┌─────────────────┐
│  1. Download    │  yt-dlp (CLI)
│     Video       │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  2. Smart       │  ffmpeg + whisper
│     Extract     │  Scene detection + transcript timing
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  3. Frame-by-   │  Agent's image tool
│     Frame       │  Analyze what's on screen
│     Analysis    │  + correlate with transcript
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  4. Synthesize  │  Agent reasoning
│     Workflow    │  - Identify tools/apps
│                 │  - Extract steps
│                 │  - Flag ambiguities
│                 │  - Map decision points
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  5. Generate    │  Lobster YAML
│     Automation  │  With approval gates
└─────────────────┘
```

## Smart Frame Selection

Not every frame matters. We capture frames when:
- **Scene changes** significantly (ffmpeg scene detection)
- **New speech segment** starts (Whisper timestamps)
- **Combined events** (speech + visual = important moment)
- **Gap filling** (max 10s between frames)

This reduces a 30-min video from 54,000 frames to ~50-200 key frames.

## Agent Analysis Loop

For each extracted frame:
```
1. Load frame image
2. Use vision to describe:
   - What application is visible?
   - What UI elements are in focus?
   - What action is being performed?
   - Any text/data visible?
3. Correlate with transcript at this timestamp
4. Identify if this is a:
   - Setup step
   - Data entry
   - Navigation
   - Decision point
   - Output/result
5. Flag ambiguities:
   - Unclear actions
   - Missing context
   - Credentials needed
   - Implicit knowledge assumed
```

## Workflow Synthesis

After all frames analyzed:
1. **Order steps** by timestamp
2. **Merge similar steps** (same tool, same action type)
3. **Identify loops** (repeated patterns)
4. **Map decision trees** (branching logic)
5. **Extract prerequisites** (logins, tools, data needed)

## Lobster Output

Generate `.lobster` workflow file with:
- Named steps matching the video
- `approve` gates at:
  - External actions (send, post, delete)
  - Ambiguous steps
  - Decision points
- `llm-task` for steps needing judgment
- Clear TODO markers for unautomatable parts

## Ambiguity Handling

When the agent can't determine something:
- Add `_ambiguity` annotation in workflow
- Generate clarifying questions
- Insert `approve` gate with context
- Mark step as `requires_guidance: true`

## Example Flow

**Input:** 
"Analyze https://loom.com/share/abc123 and create automation"

**Agent Actions:**
1. `yt-dlp` download → video.mp4
2. `whisper` transcribe → transcript.json  
3. `ffmpeg` scene detect + frame extract → 87 frames
4. For each frame: `image` tool analysis
5. Synthesize into workflow-analysis.json
6. Generate workflow.lobster + summary.md

**Output to user:**
"I've analyzed the 15-minute workflow recording. Here's what I found:

**Workflow:** Invoice Processing in QuickBooks
**Steps:** 12 main steps identified
**Tools:** QuickBooks Online, Gmail, Excel
**Automation potential:** 75%

**Key decision points:**
- Step 4: Determining invoice category (needs rules or AI)
- Step 8: Approval threshold check

**Needs clarification:**
- What login credentials are used?
- Is the Excel template always the same?

**Generated files:**
- `invoice-processing.lobster` - Executable workflow
- `invoice-processing-summary.md` - Human-readable doc

Want me to explain any step or modify the automation?"

## CLI for Agent Use

```bash
# Full pipeline
loom-workflow analyze <url> --output <dir>

# Step-by-step (for agent control)
loom-workflow download <url> -o <dir>
loom-workflow extract <video> -o <dir>  # Includes transcription
loom-workflow analyze <manifest> -o <dir>  # Vision analysis
loom-workflow generate <analysis> -o <dir>  # Lobster output
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "g9pedro",
  "slug": "loom-workflow",
  "displayName": "Loom Workflow",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770176466707,
    "commit": "https://github.com/clawdbot/skills/commit/75303312d2d2546d98b43f1c16dec8b01c8143d4"
  },
  "history": []
}
```

### scripts/analyze-workflow.py

```python
#!/usr/bin/env python3
"""
AI-native workflow analyzer.
Takes extracted frames + transcript and builds a workflow understanding.

Uses multimodal LLM to:
1. Identify tools/applications in each frame
2. Understand actions being performed
3. Correlate with narration
4. Detect ambiguities and decision points
5. Build structured workflow definition
"""

import json
import sys
import os
import base64
from pathlib import Path
from dataclasses import dataclass, asdict
from typing import Optional
import subprocess

@dataclass
class WorkflowStep:
    id: int
    timestamp: float
    action: str
    tool: Optional[str]  # Detected application/tool
    ui_element: Optional[str]  # Button, field, menu clicked
    narration: Optional[str]  # What the narrator said
    confidence: float  # 0-1 how certain we are
    ambiguities: list[str]  # Unclear aspects
    requires_input: bool  # Needs human input to execute
    input_description: Optional[str]  # What input is needed

@dataclass
class WorkflowAnalysis:
    title: str
    language: str
    duration: float
    tools_detected: list[str]
    steps: list[WorkflowStep]
    decision_points: list[dict]  # Points where flow branches
    prerequisites: list[str]  # What's needed before running
    ambiguities: list[dict]  # Global unclear aspects
    automation_potential: float  # 0-1 how automatable

def encode_image(image_path: str) -> str:
    """Base64 encode an image for API calls."""
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode()

def analyze_frame_batch(frames: list[dict], transcript_context: str) -> dict:
    """
    Analyze a batch of frames with transcript context.
    Uses the oracle CLI for LLM calls.
    """
    # Build the prompt
    prompt = f"""Analyze these workflow screenshots with their transcript context.

TRANSCRIPT CONTEXT:
{transcript_context}

For each frame, identify:
1. What application/tool is being used (be specific - Excel, Salesforce, Gmail, etc.)
2. What UI element is being interacted with
3. What action is being performed
4. Any ambiguities or unclear aspects
5. Whether this step needs human input/decision

Return JSON:
{{
  "frames": [
    {{
      "timestamp": <float>,
      "tool": "<application name>",
      "action": "<what is happening>",
      "ui_element": "<button/field/menu being used>",
      "confidence": <0-1>,
      "ambiguities": ["<unclear aspect>", ...],
      "requires_input": <bool>,
      "input_description": "<what input is needed if any>"
    }}
  ],
  "detected_tools": ["<tool1>", "<tool2>"],
  "workflow_segment": "<brief description of this segment>"
}}"""

    # For now, we'll use a simpler approach that works with available tools
    # In production, this would call a vision API
    
    # Placeholder - return structure for the orchestrator to fill
    return {
        "frames": [
            {
                "timestamp": f.get("timestamp", 0),
                "needs_vision_analysis": True,
                "transcript": f.get("transcript", "")
            }
            for f in frames
        ],
        "prompt": prompt
    }

def build_workflow_from_analysis(frame_analyses: list[dict], 
                                  full_transcript: list[dict]) -> WorkflowAnalysis:
    """
    Build final workflow definition from analyzed frames.
    """
    steps = []
    tools = set()
    all_ambiguities = []
    decision_points = []
    
    for i, analysis in enumerate(frame_analyses):
        if "tool" in analysis:
            tools.add(analysis["tool"])
        
        step = WorkflowStep(
            id=i,
            timestamp=analysis.get("timestamp", 0),
            action=analysis.get("action", "Unknown action"),
            tool=analysis.get("tool"),
            ui_element=analysis.get("ui_element"),
            narration=analysis.get("transcript"),
            confidence=analysis.get("confidence", 0.5),
            ambiguities=analysis.get("ambiguities", []),
            requires_input=analysis.get("requires_input", False),
            input_description=analysis.get("input_description")
        )
        steps.append(step)
        
        if step.ambiguities:
            all_ambiguities.append({
                "step_id": i,
                "timestamp": step.timestamp,
                "issues": step.ambiguities
            })
        
        # Detect decision points from narration
        if step.narration:
            decision_words = ["if", "when", "depending", "either", "or", "choose"]
            if any(word in step.narration.lower() for word in decision_words):
                decision_points.append({
                    "step_id": i,
                    "timestamp": step.timestamp,
                    "context": step.narration
                })
    
    # Calculate automation potential
    automatable_steps = sum(1 for s in steps if not s.requires_input and s.confidence > 0.7)
    automation_potential = automatable_steps / len(steps) if steps else 0
    
    return WorkflowAnalysis(
        title="Workflow Analysis",
        language="auto-detected",
        duration=max(s.timestamp for s in steps) if steps else 0,
        tools_detected=list(tools),
        steps=steps,
        decision_points=decision_points,
        prerequisites=[],
        ambiguities=all_ambiguities,
        automation_potential=automation_potential
    )

def generate_analysis_prompt(manifest_path: str) -> str:
    """
    Generate a prompt for multimodal analysis.
    This will be used with vision-capable models.
    """
    with open(manifest_path) as f:
        manifest = json.load(f)
    
    frames = manifest["frames"]
    
    prompt = """You are analyzing a workflow recording to create an automation.

FRAMES AND TRANSCRIPT:
"""
    for i, frame in enumerate(frames):
        prompt += f"\n[Frame {i} at {frame['timestamp']:.1f}s]\n"
        prompt += f"Reason captured: {frame['reason']}\n"
        if frame.get('transcript'):
            prompt += f"Narrator says: \"{frame['transcript']}\"\n"
        prompt += f"Image: {frame['path']}\n"
    
    prompt += """

ANALYZE AND RETURN JSON:
{
  "title": "<workflow title>",
  "language": "<language of narration>",
  "summary": "<2-3 sentence summary>",
  "tools": ["<tool1>", "<tool2>"],
  "steps": [
    {
      "id": <int>,
      "timestamp": <float>,
      "action": "<what is being done>",
      "tool": "<application being used>",
      "ui_element": "<what is clicked/typed>",
      "narration_summary": "<what narrator explained>",
      "confidence": <0.0-1.0>,
      "ambiguities": ["<unclear thing>"],
      "requires_input": <true if needs human decision>,
      "input_description": "<what input is needed>"
    }
  ],
  "decision_points": [
    {
      "step_id": <int>,
      "condition": "<when this branches>",
      "options": ["<option1>", "<option2>"]
    }
  ],
  "prerequisites": ["<what's needed before running>"],
  "overall_ambiguities": ["<global unclear aspects>"],
  "automation_potential": <0.0-1.0>
}
"""
    return prompt

def main():
    if len(sys.argv) < 2:
        print("Usage: analyze-workflow.py <manifest.json> [output.json]")
        print("       analyze-workflow.py --generate-prompt <manifest.json>")
        sys.exit(1)
    
    if sys.argv[1] == "--generate-prompt":
        manifest_path = sys.argv[2]
        prompt = generate_analysis_prompt(manifest_path)
        print(prompt)
        sys.exit(0)
    
    manifest_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else "workflow-analysis.json"
    
    with open(manifest_path) as f:
        manifest = json.load(f)
    
    # Generate the prompt for manual/API analysis
    prompt = generate_analysis_prompt(manifest_path)
    
    prompt_path = output_path.replace(".json", "-prompt.md")
    with open(prompt_path, "w") as f:
        f.write(prompt)
    
    print(f"[analyze] Generated analysis prompt: {prompt_path}")
    print(f"[analyze] Use this prompt with a vision-capable model")
    print(f"[analyze] Attach the frame images from: {manifest['frames'][0]['path'].rsplit('/', 1)[0] if manifest['frames'] else 'N/A'}")
    
    # Create placeholder analysis structure
    placeholder = {
        "status": "pending_vision_analysis",
        "manifest": manifest_path,
        "prompt_file": prompt_path,
        "frames_count": len(manifest["frames"]),
        "instructions": "Run vision analysis with the prompt and frames, then update this file"
    }
    
    with open(output_path, "w") as f:
        json.dump(placeholder, f, indent=2)
    
    print(f"[analyze] Placeholder output: {output_path}")

if __name__ == "__main__":
    main()
```

### scripts/generate-lobster.py

```python
#!/usr/bin/env python3
"""
Generate Lobster workflow files from analyzed workflow.
Creates .lobster YAML with approval gates at decision points.
"""

import json
import sys
import yaml
from pathlib import Path
from typing import Optional

def generate_lobster_workflow(analysis: dict) -> dict:
    """
    Convert workflow analysis to Lobster YAML format.
    """
    workflow = {
        "name": analysis.get("title", "untitled-workflow").lower().replace(" ", "-"),
        "description": analysis.get("summary", "Auto-generated workflow from Loom recording"),
        "args": {},
        "steps": []
    }
    
    # Collect required inputs as args
    for step in analysis.get("steps", []):
        if step.get("requires_input") and step.get("input_description"):
            arg_name = f"input_{step['id']}"
            workflow["args"][arg_name] = {
                "description": step["input_description"],
                "required": True
            }
    
    # Generate steps
    for step in analysis.get("steps", []):
        lobster_step = {
            "id": f"step_{step['id']}",
            "name": step.get("action", f"Step {step['id']}"),
        }
        
        # Determine the command based on tool detected
        tool = step.get("tool", "").lower()
        
        if "browser" in tool or "chrome" in tool or "firefox" in tool:
            lobster_step["command"] = generate_browser_command(step)
        elif "excel" in tool or "sheets" in tool:
            lobster_step["command"] = generate_spreadsheet_command(step)
        elif "email" in tool or "gmail" in tool or "outlook" in tool:
            lobster_step["command"] = generate_email_command(step)
        else:
            # Generic placeholder
            lobster_step["command"] = f"echo 'TODO: Implement {step.get('action', 'action')}'"
            lobster_step["_todo"] = f"Tool: {step.get('tool')} | Action: {step.get('action')}"
        
        # Add approval gate for ambiguous or input-required steps
        if step.get("requires_input") or step.get("ambiguities"):
            lobster_step["approval"] = "required"
            if step.get("ambiguities"):
                lobster_step["_ambiguities"] = step["ambiguities"]
        
        # Add conditions for decision points
        decision_points = analysis.get("decision_points", [])
        for dp in decision_points:
            if dp.get("step_id") == step["id"]:
                lobster_step["_decision_point"] = {
                    "condition": dp.get("condition"),
                    "options": dp.get("options", [])
                }
                lobster_step["approval"] = "required"
        
        workflow["steps"].append(lobster_step)
    
    return workflow

def generate_browser_command(step: dict) -> str:
    """Generate browser automation command."""
    action = step.get("action", "").lower()
    ui_element = step.get("ui_element", "")
    
    if "click" in action:
        return f"openclaw.invoke --tool browser --action act --args-json '{{\"kind\": \"click\", \"ref\": \"{ui_element}\"}}'"
    elif "type" in action or "enter" in action:
        return f"openclaw.invoke --tool browser --action act --args-json '{{\"kind\": \"type\", \"ref\": \"{ui_element}\", \"text\": \"${{input}}\"}}'"
    elif "navigate" in action:
        return f"openclaw.invoke --tool browser --action navigate --args-json '{{\"url\": \"${{url}}\"}}'"
    else:
        return f"# Browser action: {action} on {ui_element}"

def generate_spreadsheet_command(step: dict) -> str:
    """Generate spreadsheet automation command."""
    return f"# Spreadsheet action: {step.get('action', 'unknown')}"

def generate_email_command(step: dict) -> str:
    """Generate email automation command."""
    action = step.get("action", "").lower()
    if "send" in action:
        return "openclaw.invoke --tool message --action send --args-json '${email_params}'"
    elif "read" in action:
        return "gog.gmail.list --query 'is:unread' --limit 10"
    else:
        return f"# Email action: {action}"

def generate_summary_markdown(analysis: dict, workflow: dict) -> str:
    """Generate human-readable summary of the workflow."""
    md = f"""# Workflow: {analysis.get('title', 'Untitled')}

## Summary
{analysis.get('summary', 'No summary available.')}

## Language
{analysis.get('language', 'Unknown')}

## Tools Detected
"""
    for tool in analysis.get('tools', []):
        md += f"- {tool}\n"
    
    md += f"""
## Automation Potential
{analysis.get('automation_potential', 0) * 100:.0f}%

## Steps

| # | Action | Tool | Needs Input | Confidence |
|---|--------|------|-------------|------------|
"""
    for step in analysis.get('steps', []):
        needs_input = "✅" if step.get('requires_input') else ""
        confidence = f"{step.get('confidence', 0) * 100:.0f}%"
        md += f"| {step['id']} | {step.get('action', 'N/A')[:40]} | {step.get('tool', 'N/A')} | {needs_input} | {confidence} |\n"
    
    if analysis.get('decision_points'):
        md += "\n## Decision Points\n"
        for dp in analysis['decision_points']:
            md += f"- **Step {dp['step_id']}**: {dp.get('condition', 'Unknown condition')}\n"
            for opt in dp.get('options', []):
                md += f"  - {opt}\n"
    
    if analysis.get('overall_ambiguities'):
        md += "\n## ⚠️ Ambiguities (Need Clarification)\n"
        for amb in analysis['overall_ambiguities']:
            md += f"- {amb}\n"
    
    if analysis.get('prerequisites'):
        md += "\n## Prerequisites\n"
        for prereq in analysis['prerequisites']:
            md += f"- {prereq}\n"
    
    return md

def main():
    if len(sys.argv) < 2:
        print("Usage: generate-lobster.py <analysis.json> [output-dir]")
        sys.exit(1)
    
    analysis_path = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else "."
    
    with open(analysis_path) as f:
        analysis = json.load(f)
    
    if analysis.get("status") == "pending_vision_analysis":
        print("[error] Analysis not complete - run vision analysis first")
        print(f"[error] See: {analysis.get('prompt_file')}")
        sys.exit(1)
    
    # Generate Lobster workflow
    workflow = generate_lobster_workflow(analysis)
    
    workflow_name = workflow["name"]
    lobster_path = Path(output_dir) / f"{workflow_name}.lobster"
    
    with open(lobster_path, "w") as f:
        yaml.dump(workflow, f, default_flow_style=False, sort_keys=False)
    
    print(f"[lobster] Generated: {lobster_path}")
    
    # Generate summary markdown
    summary = generate_summary_markdown(analysis, workflow)
    summary_path = Path(output_dir) / f"{workflow_name}-summary.md"
    
    with open(summary_path, "w") as f:
        f.write(summary)
    
    print(f"[summary] Generated: {summary_path}")
    
    # Print next steps
    print(f"""
[done] Workflow generated!

Next steps:
1. Review {summary_path} for accuracy
2. Edit {lobster_path} to fill in TODOs
3. Test with: lobster run {lobster_path} --dry-run
4. Run for real: lobster run {lobster_path}
""")

if __name__ == "__main__":
    main()
```

### scripts/smart-extract.py

```python
#!/usr/bin/env python3
"""
Smart frame extraction coupled with transcript timing.
Extracts frames when:
1. Scene changes significantly (visual)
2. Narrator says something meaningful (audio)
3. UI interactions occur (detected via motion/click indicators)
"""

import subprocess
import json
import sys
import os
from pathlib import Path
from dataclasses import dataclass
from typing import Optional
import tempfile

@dataclass
class TranscriptSegment:
    start: float
    end: float
    text: str

@dataclass
class ExtractedFrame:
    timestamp: float
    path: str
    reason: str  # 'scene_change', 'speech_start', 'action_detected'
    transcript_context: Optional[str] = None

def run_whisper(video_path: str, output_dir: str, model: str = "tiny") -> list[TranscriptSegment]:
    """Run whisper and get word-level timestamps."""
    print(f"[transcribe] Running whisper ({model}) on {video_path}...")
    
    # Extract audio first
    audio_path = os.path.join(output_dir, "audio.mp3")
    subprocess.run([
        "ffmpeg", "-y", "-i", video_path,
        "-vn", "-acodec", "mp3", "-q:a", "2",
        audio_path
    ], capture_output=True)
    
    # Run whisper with JSON output
    result = subprocess.run([
        "whisper", audio_path,
        "--model", model,
        "--output_format", "json",
        "--output_dir", output_dir,
        "--word_timestamps", "True"
    ], capture_output=True, text=True)
    
    # Parse the JSON output
    json_path = os.path.join(output_dir, "audio.json")
    if os.path.exists(json_path):
        with open(json_path) as f:
            data = json.load(f)
        
        segments = []
        for seg in data.get("segments", []):
            segments.append(TranscriptSegment(
                start=seg["start"],
                end=seg["end"],
                text=seg["text"].strip()
            ))
        return segments
    
    return []

def detect_scene_changes(video_path: str, threshold: float = 0.3) -> list[float]:
    """Use ffmpeg scene detection to find visual changes."""
    print(f"[scene] Detecting scene changes (threshold={threshold})...")
    
    result = subprocess.run([
        "ffmpeg", "-i", video_path,
        "-vf", f"select='gt(scene,{threshold})',showinfo",
        "-f", "null", "-"
    ], capture_output=True, text=True)
    
    timestamps = []
    for line in result.stderr.split('\n'):
        if 'pts_time:' in line:
            try:
                pts = float(line.split('pts_time:')[1].split()[0])
                timestamps.append(pts)
            except (IndexError, ValueError):
                continue
    
    return timestamps

def extract_frame(video_path: str, timestamp: float, output_path: str) -> bool:
    """Extract a single frame at the given timestamp."""
    result = subprocess.run([
        "ffmpeg", "-y",
        "-ss", str(timestamp),
        "-i", video_path,
        "-vframes", "1",
        "-q:v", "2",
        output_path
    ], capture_output=True)
    return result.returncode == 0

def smart_extract(video_path: str, output_dir: str, 
                  min_interval: float = 3.0,
                  scene_threshold: float = 0.3,
                  whisper_model: str = "tiny") -> list[ExtractedFrame]:
    """
    AI-native extraction: combine scene detection with transcript timing.
    
    Strategy:
    1. Get transcript with timestamps
    2. Detect scene changes
    3. For each transcript segment start, check if near a scene change
    4. Extract frames at meaningful moments (speech + visual change)
    5. Also extract at regular intervals if no activity (max 10s gaps)
    """
    frames_dir = os.path.join(output_dir, "frames")
    os.makedirs(frames_dir, exist_ok=True)
    
    # Step 1: Transcribe
    segments = run_whisper(video_path, output_dir, model=whisper_model)
    print(f"[transcribe] Found {len(segments)} segments")
    
    # Step 2: Scene detection
    scene_times = detect_scene_changes(video_path, scene_threshold)
    print(f"[scene] Found {len(scene_times)} scene changes")
    
    # Step 3: Merge extraction points
    extraction_points = []
    
    # Add scene changes
    for t in scene_times:
        extraction_points.append((t, "scene_change", None))
    
    # Add speech segment starts (when someone starts talking about something new)
    for seg in segments:
        # Find if there's a scene change near this speech
        near_scene = any(abs(t - seg.start) < 2.0 for t in scene_times)
        if near_scene:
            extraction_points.append((seg.start, "speech_with_visual", seg.text))
        else:
            # Still valuable - new topic being discussed
            extraction_points.append((seg.start, "speech_start", seg.text))
    
    # Sort and deduplicate (keep minimum interval)
    extraction_points.sort(key=lambda x: x[0])
    
    filtered_points = []
    last_time = -min_interval
    for t, reason, context in extraction_points:
        if t - last_time >= min_interval:
            filtered_points.append((t, reason, context))
            last_time = t
    
    # Step 4: Fill gaps (max 10s without a frame)
    video_duration = get_video_duration(video_path)
    gap_filled = []
    last_time = 0
    for t, reason, context in filtered_points:
        while t - last_time > 10.0:
            last_time += 10.0
            gap_filled.append((last_time, "interval", None))
        gap_filled.append((t, reason, context))
        last_time = t
    
    # Add final frames if needed
    while video_duration - last_time > 10.0:
        last_time += 10.0
        gap_filled.append((last_time, "interval", None))
    
    filtered_points = sorted(gap_filled, key=lambda x: x[0])
    
    # Step 5: Extract frames
    extracted = []
    for i, (t, reason, context) in enumerate(filtered_points):
        frame_path = os.path.join(frames_dir, f"frame_{i:04d}_{t:.1f}s.jpg")
        if extract_frame(video_path, t, frame_path):
            extracted.append(ExtractedFrame(
                timestamp=t,
                path=frame_path,
                reason=reason,
                transcript_context=context
            ))
            print(f"[extract] {t:.1f}s - {reason}" + (f" | {context[:50]}..." if context else ""))
    
    return extracted

def get_video_duration(video_path: str) -> float:
    """Get video duration in seconds."""
    result = subprocess.run([
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-of", "json", video_path
    ], capture_output=True, text=True)
    
    try:
        data = json.loads(result.stdout)
        return float(data["format"]["duration"])
    except:
        return 0.0

def main():
    import argparse
    parser = argparse.ArgumentParser(description="Smart frame extraction with transcript coupling")
    parser.add_argument("video_path", help="Path to video file")
    parser.add_argument("output_dir", nargs="?", default="./output", help="Output directory")
    parser.add_argument("--whisper-model", "-m", default="tiny", 
                        choices=["tiny", "base", "small", "medium", "large"],
                        help="Whisper model size (default: tiny)")
    args = parser.parse_args()
    
    os.makedirs(args.output_dir, exist_ok=True)
    
    frames = smart_extract(args.video_path, args.output_dir, whisper_model=args.whisper_model)
    
    # Save extraction manifest
    manifest = {
        "video": video_path,
        "frames": [
            {
                "timestamp": f.timestamp,
                "path": f.path,
                "reason": f.reason,
                "transcript": f.transcript_context
            }
            for f in frames
        ]
    }
    
    manifest_path = os.path.join(output_dir, "extraction-manifest.json")
    with open(manifest_path, "w") as f:
        json.dump(manifest, f, indent=2)
    
    print(f"\n[done] Extracted {len(frames)} frames")
    print(f"[done] Manifest: {manifest_path}")

if __name__ == "__main__":
    main()
```

### test-output/video.info.json

```json
{"id": "a79ecc143cad4dae992eb366dd209edd", "duration": 3943, "chapters": [{"start_time": 0.0, "title": "Introdução ao Workflow", "end_time": 101.0}, {"start_time": 101.0, "title": "Diferença de Tipos de Trabalho", "end_time": 205.0}, {"start_time": 205.0, "title": "Continuando a Coleta", "end_time": 335.0}, {"start_time": 335.0, "title": "Exportando para Excel", "end_time": 446.0}, {"start_time": 446.0, "title": "Abrindo Tabela de Tip", "end_time": 559.0}, {"start_time": 559.0, "title": "Inserindo Valores na Tabela", "end_time": 697.0}, {"start_time": 697.0, "title": "Verificando Dados no Sistema", "end_time": 802.0}, {"start_time": 802.0, "title": "Comparação de Métodos", "end_time": 906.0}, {"start_time": 906.0, "title": "Ajustando Horas de Trabalho", "end_time": 1028.0}, {"start_time": 1028.0, "title": "Ajustando Horas de Trabalho", "end_time": 1190.0}, {"start_time": 1190.0, "title": "Arredondando Horas Trabalhadas", "end_time": 1290.0}, {"start_time": 1290.0, "title": "Verificando Horas de Felipe", "end_time": 1405.0}, {"start_time": 1405.0, "title": "Ajustando Horas de Trabalho", "end_time": 1549.0}, {"start_time": 1549.0, "title": "Conferindo Total de Horas", "end_time": 1652.0}, {"start_time": 1652.0, "title": "Analisando Registro de Miami", "end_time": 3943}], "formats": [{"format_id": "hls-cdn-audio-audio", "format_note": "audio", "url": "https://luna.loom.com/id/a79ecc143cad4dae992eb366dd209edd/rev/8bfaaed66683b3471ce008927eb78f5a6519bf48b399a965ccc8bd254225ee846/resource/hls/mediaplaylist-audio.m3u8?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9sdW5hLmxvb20uY29tL2lkL2E3OWVjYzE0M2NhZDRkYWU5OTJlYjM2NmRkMjA5ZWRkL3Jldi84YmZhYWVkNjY2ODNiMzQ3MWNlMDA4OTI3ZWI3OGY1YTY1MTliZjQ4YjM5OWE5NjVjY2M4YmQyNTQyMjVlZTg0Ni9yZXNvdXJjZS8qIiwiQ29uZGl0aW9uIjp7IkRhdGVMZXNzVGhhbiI6eyJBV1M6RXBvY2hUaW1lIjoxNzcwMjU5MTM4fX19XX0_&Signature=tkrBZbATXVJQ%7E1jDhj5PmawPlHxtnYRQ8fZOJTxZy1oj%7Eh-gIUnaFYitpNilNTtiLLGSw%7Eyh9om9sSX-anObUfUwofXU5I6-QSIhQJzfzCAWyBXEruJOua%7EApFnQN6Q%7EbdL4Y7E0De5dRAbKaag9-F6naEGCem0lVkYBVuWl0FJFQ3TuLSZeRMrIHtpVN2vkud8GQdoZFSlJg2DZY0d3EydjTEfwFbYnAa3PB1IoXa9wmkH3z%7EUn5qDrvK%7E%7EnQQLp5n5k1QPH0MpgB%7EgDp1Y-qKIUgproJcVK-pQVQQv8wV1jVeykfGROHscIyaa5l6N8QOAdNyQ0irRyByCG2fpyQ__&Key-Pair-Id=APKAJQIC5BGSW7XXK7FQ", "manifest_url": "https://luna.loom.com/id/a79ecc143cad4dae992eb366dd209edd/rev/8bfaaed66683b3471ce008927eb78f5a6519bf48b399a965ccc8bd254225ee846/resource/hls/playlist.m3u8?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9sdW5hLmxvb20uY29tL2lkL2E3OWVjYzE0M2NhZDRkYWU5OTJlYjM2NmRkMjA5ZWRkL3Jldi84YmZhYWVkNjY2ODNiMzQ3MWNlMDA4OTI3ZWI3OGY1YTY1MTliZjQ4YjM5OWE5NjVjY2M4YmQyNTQyMjVlZTg0Ni9yZXNvdXJjZS8qIiwiQ29uZGl0aW9uIjp7IkRhdGVMZXNzVGhhbiI6eyJBV1M6RXBvY2hUaW1lIjoxNzcwMjU5MTM4fX19XX0_&Signature=tkrBZbATXVJQ~1jDhj5PmawPlHxtnYRQ8fZOJTxZy1oj~h-gIUnaFYitpNilNTtiLLGSw~yh9om9sSX-anObUfUwofXU5I6-QSIhQJzfzCAWyBXEruJOua~ApFnQN6Q~bdL4Y7E0De5dRAbKaag9-F6naEGCem0lVkYBVuWl0FJFQ3TuLSZeRMrIHtpVN2vkud8GQdoZFSlJg2DZY0d3EydjTEfwFbYnAa3PB1IoXa9wmkH3z~Un5qDrvK~~nQQLp5n5k1QPH0MpgB~gDp1Y-qKIUgproJcVK-pQVQQv8wV1jVeykfGROHscIyaa5l6N8QOAdNyQ0irRyByCG2fpyQ__&Key-Pair-Id=APKAJQIC5BGSW7XXK7FQ", "ext": "mp4", "protocol": "m3u8_native", "quality": 0, "has_drm": false, "vcodec": "none", "extra_param_to_segment_url": "Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9sdW5hLmxvb20uY29tL2lkL2E3OWVjYzE0M2NhZDRkYWU5OTJlYjM2NmRkMjA5ZWRkL3Jldi84YmZhYWVkNjY2ODNiMzQ3MWNlMDA4OTI3ZWI3OGY1YTY1MTliZjQ4YjM5OWE5NjVjY2M4YmQyNTQyMjVlZTg0Ni9yZXNvdXJjZS8qIiwiQ29uZGl0aW9uIjp7IkRhdGVMZXNzVGhhbiI6eyJBV1M6RXBvY2hUaW1lIjoxNzcwMjU5MTM4fX19XX0_&Signature=tkrBZbATXVJQ%7E1jDhj5PmawPlHxtnYRQ8fZOJTxZy1oj%7Eh-gIUnaFYitpNilNTtiLLGSw%7Eyh9om9sSX-anObUfUwofXU5I6-QSIhQJzfzCAWyBXEruJOua%7EApFnQN6Q%7EbdL4Y7E0De5dRAbKaag9-F6naEGCem0lVkYBVuWl0FJFQ3TuLSZeRMrIHtpVN2vkud8GQdoZFSlJg2DZY0d3EydjTEfwFbYnAa3PB1IoXa9wmkH3z%7EUn5qDrvK%7E%7EnQQLp5n5k1QPH0MpgB%7EgDp1Y-qKIUgproJcVK-pQVQQv8wV1jVeykfGROHscIyaa5l6N8QOAdNyQ0irRyByCG2fpyQ__&Key-Pair-Id=APKAJQIC5BGSW7XXK7FQ", "audio_ext": "mp4", "video_ext": "none", "vbr": 0, "resolution": "audio only", "http_headers": {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8", "Accept-Language": "en-us,en;q=0.5", "Sec-Fetch-Mode": "navigate"}, "format": "hls-cdn-audio-audio - audio only (audio)"}, {"format_id": "hls-raw-audio-audio", "format_note": "audio", "url": "https://luna.loom.com/id/a79ecc143cad4dae992eb366dd209edd/rev/8d04d673f2682bb0356614e720a12c2f0f93d17ef3e2c2f84285fa1c69e9a50b5/resource/hls/mediaplaylist-audio.m3u8?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9sdW5hLmxvb20uY29tL2lkL2E3OWVjYzE0M2NhZDRkYWU5OTJlYjM2NmRkMjA5ZWRkL3Jldi84ZDA0ZDY3M2YyNjgyYmIwMzU2NjE0ZTcyMGExMmMyZjBmOTNkMTdlZjNlMmMyZjg0Mjg1ZmExYzY5ZTlhNTBiNS9yZXNvdXJjZS8qIiwiQ29uZGl0aW9uIjp7IkRhdGVMZXNzVGhhbiI6eyJBV1M6RXBvY2hUaW1lIjoxNzcwMjU5MTM5fX19XX0_&Signature=i7YOxbvbfehPWHkzB6Eslv1-UGNbSuKnr2ueWj9XHgNAbB3m9CL0JrK45nx4ArS8qgrztUdLy6XrSFR2Y8HppEvZ133xxESEe80fRGIMHkpm1E7yFrt3rWN55lw5%7Ebgbcw0MlykQtxIdjQT25-wQoG5xxDh-Tk0Vrml9obmd2KxfGPGe%7EB7XAs3lyT8oktG23qzeosQ6Xs55FZv99yKffM-kkhwC3sBDKlMmeaMnGABOsqr95G3ZozWxJCcQbYoKpLNiAnMSq2RwnBQNp0CpmQ1J5-dOyRKJTVnyg01tlyU-VXk%7ElU%7ElD8UQu-25J53ircVbpoH%7EWltyuS4pFKCBLw__&Key-Pair-Id=APKAJQIC5BGSW7XXK7FQ", "manifest_url": "https://luna.loom.com/id/a79ecc143cad4dae992eb366dd209edd/rev/8d04d673f2682bb0356614e720a12c2f0f93d17ef3e2c2f84285fa1c69e9a50b5/resource/hls/playlist.m3u8?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9sdW5hLmxvb20uY29tL2lkL2E3OWVjYzE0M2NhZDRkYWU5OTJlYjM2NmRkMjA5ZWRkL3Jldi84ZDA0ZDY3M2YyNjgyYmIwMzU2NjE0ZTcyMGExMmMyZjBmOTNkMTdlZjNlMmMyZjg0Mjg1ZmExYzY5ZTlhNTBiNS9yZXNvdXJjZS8qIiwiQ29uZGl0aW9uIjp7IkRhdGVMZXNzVGhhbiI6eyJBV1M6RXBvY2hUaW1lIjoxNzcwMjU5MTM5fX19XX0_&Signature=i7YOxbvbfehPWHkzB6Eslv1-UGNbSuKnr2ueWj9XHgNAbB3m9CL0JrK45nx4ArS8qgrztUdLy6XrSFR2Y8HppEvZ133xxESEe80fRGIMHkpm1E7yFrt3rWN55lw5~bgbcw0MlykQtxIdjQT25-wQoG5xxDh-Tk0Vrml9obmd2KxfGPGe~B7XAs3lyT8oktG23qzeosQ6Xs55FZv99yKffM-kkhwC3sBDKlMmeaMnGABOsqr95G3ZozWxJCcQbYoKpLNiAnMSq2RwnBQNp0CpmQ1J5-dOyRKJTVnyg01tlyU-VXk~lU~lD8UQu-25J53ircVbpoH~WltyuS4pFKCBLw__&Key-Pair-Id=APKAJQIC5BGSW7XXK7FQ", "ext": "mp4", "protocol": "m3u8_native", "quality": 1, "has_drm": false, "vcodec": "none", "extra_param_to_segment_url": "Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9sdW5hLmxvb20uY29tL2lkL2E3OWVjYzE0M2NhZDRkYWU5OTJlYjM2NmRkMjA5ZWRkL3Jldi84ZDA0ZDY3M2YyNjgyYmIwMzU2NjE0ZTcyMGExMmMyZjBmOTNkMTdlZjNlMmMyZjg0Mjg1ZmExYzY5ZTlhNTBiNS9yZXNvdXJjZS8qIiwiQ29uZGl0aW9uIjp7IkRhdGVMZXNzVGhhbiI6eyJBV1M6RXBvY2hUaW1lIjoxNzcwMjU5MTM5fX19XX0_&Signature=i7YOxbvbfehPWHkzB6Eslv1-UGNbSuKnr2ueWj9XHgNAbB3m9CL0JrK45nx4ArS8qgrztUdLy6XrSFR2Y8HppEvZ133xxESEe80fRGIMHkpm1E7yFrt3rWN55lw5%7Ebgbcw0MlykQtxIdjQT25-wQoG5xxDh-Tk0Vrml9obmd2KxfGPGe%7EB7XAs3lyT8oktG23qzeosQ6Xs55FZv99yKffM-kkhwC3sBDKlMmeaMnGABOsqr95G3ZozWxJCcQbYoKpLNiAnMSq2RwnBQNp0CpmQ1J5-dOyRKJTVnyg01tlyU-VXk%7ElU%7ElD8UQu-25J53ircVbpoH%7EWltyuS4pFKCBLw__&Key-Pair-Id=APKAJQIC5BGSW7XXK7FQ", "audio_ext": "mp4", "video_ext": "none", "vbr": 0, "resolution": "audio only", "http_headers": {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8", "Accept-Language": "en-us,en;q=0.5", "Sec-Fetch-Mode": "navigate"}, "format": "hls-raw-audio-audio - audio only (audio)"}, {"url": "https://cdn.loom.com/sessions/transcoded/a79ecc143cad4dae992eb366dd209edd.mp4?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9jZG4ubG9vbS5jb20vc2Vzc2lvbnMvdHJhbnNjb2RlZC9hNzllY2MxNDNjYWQ0ZGFlOTkyZWIzNjZkZDIwOWVkZC5tcDQiLCJDb25kaXRpb24iOnsiRGF0ZUxlc3NUaGFuIjp7IkFXUzpFcG9jaFRpbWUiOjE3NzAxNzYzMzl9fX1dfQ__&Key-Pair-Id=KQOSYIR44AIC0&Signature=MzVLADB018WbdXNRZBJ5sSYYPn0k38AltH8lfpZo0KR%7EzkVTD67jT56dnW8tj0-spTM6WbN5dsaUxV2VVlAoEozGNxIY4FJB0h8bl5CUILjU-01Cpe3aKy0fi9KMBi14Aa32DqFTDeYrSbvL-tM2sipalAZk4RX7RGTd-4Ng-B3YJG8R6MB2fazYuEICcYV3X5xNATIikt9v0cVwmDDuYPND9MMM3IATlstZWW5iIBA-lj-f4BPRSOaTvkRLoQ9vbtV%7Ep4zvvYbKtE-Gh-NEXmlRmxr7V7nUrnXZbVGIzSNWMOB3vpOLdEz-CX2wZRDN1xvK4EQXRMowuBwY%7E7Ktsg__", "ext": "mp4", "format_id": "http-transcoded", "quality": -1, "width": 1920, "height": 1080, "protocol": "https", "video_ext": "mp4", "audio_ext": "none", "resolution": "1920x1080", "dynamic_range": "SDR", "aspect_ratio": 1.78, "http_headers": {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8", "Accept-Language": "en-us,en;q=0.5", "Sec-Fetch-Mode": "navigate"}, "format": "http-transcoded - 1920x1080"}, {"format_id": "hls-cdn-1500", "url": "https://luna.loom.com/id/a79ecc143cad4dae992eb366dd209edd/rev/8bfaaed66683b3471ce008927eb78f5a6519bf48b399a965ccc8bd254225ee846/resource/hls/mediaplaylist-video-bitrate1500.m3u8?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9sdW5hLmxvb20uY29tL2lkL2E3OWVjYzE0M2NhZDRkYWU5OTJlYjM2NmRkMjA5ZWRkL3Jldi84YmZhYWVkNjY2ODNiMzQ3MWNlMDA4OTI3ZWI3OGY1YTY1MTliZjQ4YjM5OWE5NjVjY2M4YmQyNTQyMjVlZTg0Ni9yZXNvdXJjZS8qIiwiQ29uZGl0aW9uIjp7IkRhdGVMZXNzVGhhbiI6eyJBV1M6RXBvY2hUaW1lIjoxNzcwMjU5MTM4fX19XX0_&Signature=tkrBZbATXVJQ%7E1jDhj5PmawPlHxtnYRQ8fZOJTxZy1oj%7Eh-gIUnaFYitpNilNTtiLLGSw%7Eyh9om9sSX-anObUfUwofXU5I6-QSIhQJzfzCAWyBXEruJOua%7EApFnQN6Q%7EbdL4Y7E0De5dRAbKaag9-F6naEGCem0lVkYBVuWl0FJFQ3TuLSZeRMrIHtpVN2vkud8GQdoZFSlJg2DZY0d3EydjTEfwFbYnAa3PB1IoXa9wmkH3z%7EUn5qDrvK%7E%7EnQQLp5n5k1QPH0MpgB%7EgDp1Y-qKIUgproJcVK-pQVQQv8wV1jVeykfGROHscIyaa5l6N8QOAdNyQ0irRyByCG2fpyQ__&Key-Pair-Id=APKAJQIC5BGSW7XXK7FQ", "manifest_url": "https://luna.loom.com/id/a79ecc143cad4dae992eb366dd209edd/rev/8bfaaed66683b3471ce008927eb78f5a6519bf48b399a965ccc8bd254225ee846/resource/hls/playlist.m3u8?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9sdW5hLmxvb20uY29tL2lkL2E3OWVjYzE0M2NhZDRkYWU5OTJlYjM2NmRkMjA5ZWRkL3Jldi84YmZhYWVkNjY2ODNiMzQ3MWNlMDA4OTI3ZWI3OGY1YTY1MTliZjQ4YjM5OWE5NjVjY2M4YmQyNTQyMjVlZTg0Ni9yZXNvdXJjZS8qIiwiQ29uZGl0aW9uIjp7IkRhdGVMZXNzVGhhbiI6eyJBV1M6RXBvY2hUaW1lIjoxNzcwMjU5MTM4fX19XX0_&Signature=tkrBZbATXVJQ~1jDhj5PmawPlHxtnYRQ8fZOJTxZy1oj~h-gIUnaFYitpNilNTtiLLGSw~yh9om9sSX-anObUfUwofXU5I6-QSIhQJzfzCAWyBXEruJOua~ApFnQN6Q~bdL4Y7E0De5dRAbKaag9-F6naEGCem0lVkYBVuWl0FJFQ3TuLSZeRMrIHtpVN2vkud8GQdoZFSlJg2DZY0d3EydjTEfwFbYnAa3PB1IoXa9wmkH3z~Un5qDrvK~~nQQLp5n5k1QPH0MpgB~gDp1Y-qKIUgproJcVK-pQVQQv8wV1jVeykfGROHscIyaa5l6N8QOAdNyQ0irRyByCG2fpyQ__&Key-Pair-Id=APKAJQIC5BGSW7XXK7FQ", "tbr": 1500.0, "ext": "mp4", "protocol": "m3u8_native", "quality": 0, "has_drm": false, "width": 1280, "height": 720, "acodec": "none", "extra_param_to_segment_url": "Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9sdW5hLmxvb20uY29tL2lkL2E3OWVjYzE0M2NhZDRkYWU5OTJlYjM2NmRkMjA5ZWRkL3Jldi84YmZhYWVkNjY2ODNiMzQ3MWNlMDA4OTI3ZWI3OGY1YTY1MTliZjQ4YjM5OWE5NjVjY2M4YmQyNTQyMjVlZTg0Ni9yZXNvdXJjZS8qIiwiQ29uZGl0aW9uIjp7IkRhdGVMZXNzVGhhbiI6eyJBV1M6RXBvY2hUaW1lIjoxNzcwMjU5MTM4fX19XX0_&Signature=tkrBZbATXVJQ%7E1jDhj5PmawPlHxtnYRQ8fZOJTxZy1oj%7Eh-gIUnaFYitpNilNTtiLLGSw%7Eyh9om9sSX-anObUfUwofXU5I6-QSIhQJzfzCAWyBXEruJOua%7EApFnQN6Q%7EbdL4Y7E0De5dRAbKaag9-F6naEGCem0lVkYBVuWl0FJFQ3TuLSZeRMrIHtpVN2vkud8GQdoZFSlJg2DZY0d3EydjTEfwFbYnAa3PB1IoXa9wmkH3z%7EUn5qDrvK%7E%7EnQQLp5n5k1QPH0MpgB%7EgDp1Y-qKIUgproJcVK-pQVQQv8wV1jVeykfGROHscIyaa5l6N8QOAdNyQ0irRyByCG2fpyQ__&Key-Pair-Id=APKAJQIC5BGSW7XXK7FQ", "video_ext": "mp4", "audio_ext": "none", "abr": 0, "vbr": 1500.0, "resolution": "1280x720", "dynamic_range": "SDR", "aspect_ratio": 1.78, "http_headers": {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8", "Accept-Language": "en-us,en;q=0.5", "Sec-Fetch-Mode": "navigate"}, "format": "hls-cdn-1500 - 1280x720"}, {"format_id": "hls-cdn-3200", "url": "https://luna.loom.com/id/a79ecc143cad4dae992eb366dd209edd/rev/8bfaaed66683b3471ce008927eb78f5a6519bf48b399a965ccc8bd254225ee846/resource/hls/mediaplaylist-video-bitrate3200.m3u8?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9sdW5hLmxvb20uY29tL2lkL2E3OWVjYzE0M2NhZDRkYWU5OTJlYjM2NmRkMjA5ZWRkL3Jldi84YmZhYWVkNjY2ODNiMzQ3MWNlMDA4OTI3ZWI3OGY1YTY1MTliZjQ4YjM5OWE5NjVjY2M4YmQyNTQyMjVlZTg0Ni9yZXNvdXJjZS8qIiwiQ29uZGl0aW9uIjp7IkRhdGVMZXNzVGhhbiI6eyJBV1M6RXBvY2hUaW1lIjoxNzcwMjU5MTM4fX19XX0_&Signature=tkrBZbATXVJQ%7E1jDhj5PmawPlHxtnYRQ8fZOJTxZy1oj%7Eh-gIUnaFYitpNilNTtiLLGSw%7Eyh9om9sSX-anObUfUwofXU5I6-QSIhQJzfzCAWyBXEruJOua%7EApFnQN6Q%7EbdL4Y7E0De5dRAbKaag9-F6naEGCem0lVkYBVuWl0FJFQ3TuLSZeRMrIHtpVN2vkud8GQdoZFSlJg2DZY0d3EydjTEfwFbYnAa3PB1IoXa9wmkH3z%7EUn5qDrvK%7E%7EnQQLp5n5k1QPH0MpgB%7EgDp1Y-qKIUgproJcVK-pQVQQv8wV1jVeykfGROHscIyaa5l6N8QOAdNyQ0irRyByCG2fpyQ__&Key-Pair-Id=APKAJQIC5BGSW7XXK7FQ", "manifest_url": "https://luna.loom.com/id/a79ecc143cad4dae992eb366dd209edd/rev/8bfaaed66683b3471ce008927eb78f5a6519bf48b399a965ccc8bd254225ee846/resource/hls/playlist.m3u8?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9sdW5hLmxvb20uY29tL2lkL2E3OWVjYzE0M2NhZDRkYWU5OTJlYjM2NmRkMjA5ZWRkL3Jldi84YmZhYWVkNjY2ODNiMzQ3MWNlMDA4OTI3ZWI3OGY1YTY1MTliZjQ4YjM5OWE5NjVjY2M4YmQyNTQyMjVlZTg0Ni9yZXNvdXJjZS8qIiwiQ29uZGl0aW9uIjp7IkRhdGVMZXNzVGhhbiI6eyJBV1M6RXBvY2hUaW1lIjoxNzcwMjU5MTM4fX19XX0_&Signature=tkrBZbATXVJQ~1jDhj5PmawPlHxtnYRQ8fZOJTxZy1oj~h-gIUnaFYitpNilNTtiLLGSw~yh9om9sSX-anObUfUwofXU5I6-QSIhQJzfzCAWyBXEruJOua~ApFnQN6Q~bdL4Y7E0De5dRAbKaag9-F6naEGCem0lVkYBVuWl0FJFQ3TuLSZeRMrIHtpVN2vkud8GQdoZFSlJg2DZY0d3EydjTEfwFbYnAa3PB1IoXa9wmkH3z~Un5qDrvK~~nQQLp5n5k1QPH0MpgB~gDp1Y-qKIUgproJcVK-pQVQQv8wV1jVeykfGROHscIyaa5l6N8QOAdNyQ0irRyByCG2fpyQ__&Key-Pair-Id=APKAJQIC5BGSW7XXK7FQ", "tbr": 3200.0, "ext": "mp4", "protocol": "m3u8_native", "quality": 0, "has_drm": false, "width": 1920, "height": 1080, "acodec": "none", "extra_param_to_segment_url": "Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9sdW5hLmxvb20uY29tL2lkL2E3OWVjYzE0M2NhZDRkYWU5OTJlYjM2NmRkMjA5ZWRkL3Jldi84YmZhYWVkNjY2ODNiMzQ3MWNlMDA4OTI3ZWI3OGY1YTY1MTliZjQ4YjM5OWE5NjVjY2M4YmQyNTQyMjVlZTg0Ni9yZXNvdXJjZS8qIiwiQ29uZGl0aW9uIjp7IkRhdGVMZXNzVGhhbiI6eyJBV1M6RXBvY2hUaW1lIjoxNzcwMjU5MTM4fX19XX0_&Signature=tkrBZbATXVJQ%7E1jDhj5PmawPlHxtnYRQ8fZOJTxZy1oj%7Eh-gIUnaFYitpNilNTtiLLGSw%7Eyh9om9sSX-anObUfUwofXU5I6-QSIhQJzfzCAWyBXEruJOua%7EApFnQN6Q%7EbdL4Y7E0De5dRAbKaag9-F6naEGCem0lVkYBVuWl0FJFQ3TuLSZeRMrIHtpVN2vkud8GQdoZFSlJg2DZY0d3EydjTEfwFbYnAa3PB1IoXa9wmkH3z%7EUn5qDrvK%7E%7EnQQLp5n5k1QPH0MpgB%7EgDp1Y-qKIUgproJcVK-pQVQQv8wV1jVeykfGROHscIyaa5l6N8QOAdNyQ0irRyByCG2fpyQ__&Key-Pair-Id=APKAJQIC5BGSW7XXK7FQ", "video_ext": "mp4", "audio_ext": "none", "abr": 0, "vbr": 3200.0, "resolution": "1920x1080", "dynamic_range": "SDR", "aspect_ratio": 1.78, "http_headers": {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8", "Accept-Language": "en-us,en;q=0.5", "Sec-Fetch-Mode": "navigate"}, "format": "hls-cdn-3200 - 1920x1080"}, {"format_id": "hls-raw-1500", "url": "https://luna.loom.com/id/a79ecc143cad4dae992eb366dd209edd/rev/8d04d673f2682bb0356614e720a12c2f0f93d17ef3e2c2f84285fa1c69e9a50b5/resource/hls/mediaplaylist-video-bitrate1500.m3u8?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9sdW5hLmxvb20uY29tL2lkL2E3OWVjYzE0M2NhZDRkYWU5OTJlYjM2NmRkMjA5ZWRkL3Jldi84ZDA0ZDY3M2YyNjgyYmIwMzU2NjE0ZTcyMGExMmMyZjBmOTNkMTdlZjNlMmMyZjg0Mjg1ZmExYzY5ZTlhNTBiNS9yZXNvdXJjZS8qIiwiQ29uZGl0aW9uIjp7IkRhdGVMZXNzVGhhbiI6eyJBV1M6RXBvY2hUaW1lIjoxNzcwMjU5MTM5fX19XX0_&Signature=i7YOxbvbfehPWHkzB6Eslv1-UGNbSuKnr2ueWj9XHgNAbB3m9CL0JrK45nx4ArS8qgrztUdLy6XrSFR2Y8HppEvZ133xxESEe80fRGIMHkpm1E7yFrt3rWN55lw5%7Ebgbcw0MlykQtxIdjQT25-wQoG5xxDh-Tk0Vrml9obmd2KxfGPGe%7EB7XAs3lyT8oktG23qzeosQ6Xs55FZv99yKffM-kkhwC3sBDKlMmeaMnGABOsqr95G3ZozWxJCcQbYoKpLNiAnMSq2RwnBQNp0CpmQ1J5-dOyRKJTVnyg01tlyU-VXk%7ElU%7ElD8UQu-25J53ircVbpoH%7EWltyuS4pFKCBLw__&Key-Pair-Id=APKAJQIC5BGSW7XXK7FQ", "manifest_url": "https://luna.loom.com/id/a79ecc143cad4dae992eb366dd209edd/rev/8d04d673f2682bb0356614e720a12c2f0f93d17ef3e2c2f84285fa1c69e9a50b5/resource/hls/playlist.m3u8?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9sdW5hLmxvb20uY29tL2lkL2E3OWVjYzE0M2NhZDRkYWU5OTJlYjM2NmRkMjA5ZWRkL3Jldi84ZDA0ZDY3M2YyNjgyYmIwMzU2NjE0ZTcyMGExMmMyZjBmOTNkMTdlZjNlMmMyZjg0Mjg1ZmExYzY5ZTlhNTBiNS9yZXNvdXJjZS8qIiwiQ29uZGl0aW9uIjp7IkRhdGVMZXNzVGhhbiI6eyJBV1M6RXBvY2hUaW1lIjoxNzcwMjU5MTM5fX19XX0_&Signature=i7YOxbvbfehPWHkzB6Eslv1-UGNbSuKnr2ueWj9XHgNAbB3m9CL0JrK45nx4ArS8qgrztUdLy6XrSFR2Y8HppEvZ133xxESEe80fRGIMHkpm1E7yFrt3rWN55lw5~bgbcw0MlykQtxIdjQT25-wQoG5xxDh-Tk0Vrml9obmd2KxfGPGe~B7XAs3lyT8oktG23qzeosQ6Xs55FZv99yKffM-kkhwC3sBDKlMmeaMnGABOsqr95G3ZozWxJCcQbYoKpLNiAnMSq2RwnBQNp0CpmQ1J5-dOyRKJTVnyg01tlyU-VXk~lU~lD8UQu-25J53ircVbpoH~WltyuS4pFKCBLw__&Key-Pair-Id=APKAJQIC5BGSW7XXK7FQ", "tbr": 1500.0, "ext": "mp4", "protocol": "m3u8_native", "quality": 1, "has_drm": false, "width": 1280, "height": 720, "acodec": "none", "extra_param_to_segment_url": "Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9sdW5hLmxvb20uY29tL2lkL2E3OWVjYzE0M2NhZDRkYWU5OTJlYjM2NmRkMjA5ZWRkL3Jldi84ZDA0ZDY3M2YyNjgyYmIwMzU2NjE0ZTcyMGExMmMyZjBmOTNkMTdlZjNlMmMyZjg0Mjg1ZmExYzY5ZTlhNTBiNS9yZXNvdXJjZS8qIiwiQ29uZGl0aW9uIjp7IkRhdGVMZXNzVGhhbiI6eyJBV1M6RXBvY2hUaW1lIjoxNzcwMjU5MTM5fX19XX0_&Signature=i7YOxbvbfehPWHkzB6Eslv1-UGNbSuKnr2ueWj9XHgNAbB3m9CL0JrK45nx4ArS8qgrztUdLy6XrSFR2Y8HppEvZ133xxESEe80fRGIMHkpm1E7yFrt3rWN55lw5%7Ebgbcw0MlykQtxIdjQT25-wQoG5xxDh-Tk0Vrml9obmd2KxfGPGe%7EB7XAs3lyT8oktG23qzeosQ6Xs55FZv99yKffM-kkhwC3sBDKlMmeaMnGABOsqr95G3ZozWxJCcQbYoKpLNiAnMSq2RwnBQNp0CpmQ1J5-dOyRKJTVnyg01tlyU-VXk%7ElU%7ElD8UQu-25J53ircVbpoH%7EWltyuS4pFKCBLw__&Key-Pair-Id=APKAJQIC5BGSW7XXK7FQ", "video_ext": "mp4", "audio_ext": "none", "abr": 0, "vbr": 1500.0, "resolution": "1280x720", "dynamic_range": "SDR", "aspect_ratio": 1.78, "http_headers": {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8", "Accept-Language": "en-us,en;q=0.5", "Sec-Fetch-Mode": "navigate"}, "format": "hls-raw-1500 - 1280x720"}, {"format_id": "hls-raw-3200", "url": "https://luna.loom.com/id/a79ecc143cad4dae992eb366dd209edd/rev/8d04d673f2682bb0356614e720a12c2f0f93d17ef3e2c2f84285fa1c69e9a50b5/resource/hls/mediaplaylist-video-bitrate3200.m3u8?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9sdW5hLmxvb20uY29tL2lkL2E3OWVjYzE0M2NhZDRkYWU5OTJlYjM2NmRkMjA5ZWRkL3Jldi84ZDA0ZDY3M2YyNjgyYmIwMzU2NjE0ZTcyMGExMmMyZjBmOTNkMTdlZjNlMmMyZjg0Mjg1ZmExYzY5ZTlhNTBiNS9yZXNvdXJjZS8qIiwiQ29uZGl0aW9uIjp7IkRhdGVMZXNzVGhhbiI6eyJBV1M6RXBvY2hUaW1lIjoxNzcwMjU5MTM5fX19XX0_&Signature=i7YOxbvbfehPWHkzB6Eslv1-UGNbSuKnr2ueWj9XHgNAbB3m9CL0JrK45nx4ArS8qgrztUdLy6XrSFR2Y8HppEvZ133xxESEe80fRGIMHkpm1E7yFrt3rWN55lw5%7Ebgbcw0MlykQtxIdjQT25-wQoG5xxDh-Tk0Vrml9obmd2KxfGPGe%7EB7XAs3lyT8oktG23qzeosQ6Xs55FZv99yKffM-kkhwC3sBDKlMmeaMnGABOsqr95G3ZozWxJCcQbYoKpLNiAnMSq2RwnBQNp0CpmQ1J5-dOyRKJTVnyg01tlyU-VXk%7ElU%7ElD8UQu-25J53ircVbpoH%7EWltyuS4pFKCBLw__&Key-Pair-Id=APKAJQIC5BGSW7XXK7FQ", "manifest_url": "https://luna.loom.com/id/a79ecc143cad4dae992eb366dd209edd/rev/8d04d673f2682bb0356614e720a12c2f0f93d17ef3e2c2f84285fa1c69e9a50b5/resource/hls/playlist.m3u8?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9sdW5hLmxvb20uY29tL2lkL2E3OWVjYzE0M2NhZDRkYWU5OTJlYjM2NmRkMjA5ZWRkL3Jldi84ZDA0ZDY3M2YyNjgyYmIwMzU2NjE0ZTcyMGExMmMyZjBmOTNkMTdlZjNlMmMyZjg0Mjg1ZmExYzY5ZTlhNTBiNS9yZXNvdXJjZS8qIiwiQ29uZGl0aW9uIjp7IkRhdGVMZXNzVGhhbiI6eyJBV1M6RXBvY2hUaW1lIjoxNzcwMjU5MTM5fX19XX0_&Signature=i7YOxbvbfehPWHkzB6Eslv1-UGNbSuKnr2ueWj9XHgNAbB3m9CL0JrK45nx4ArS8qgrztUdLy6XrSFR2Y8HppEvZ133xxESEe80fRGIMHkpm1E7yFrt3rWN55lw5~bgbcw0MlykQtxIdjQT25-wQoG5xxDh-Tk0Vrml9obmd2KxfGPGe~B7XAs3lyT8oktG23qzeosQ6Xs55FZv99yKffM-kkhwC3sBDKlMmeaMnGABOsqr95G3ZozWxJCcQbYoKpLNiAnMSq2RwnBQNp0CpmQ1J5-dOyRKJTVnyg01tlyU-VXk~lU~lD8UQu-25J53ircVbpoH~WltyuS4pFKCBLw__&Key-Pair-Id=APKAJQIC5BGSW7XXK7FQ", "tbr": 3200.0, "ext": "mp4", "protocol": "m3u8_native", "quality": 1, "has_drm": false, "width": 1920, "height": 1080, "acodec": "none", "extra_param_to_segment_url": "Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9sdW5hLmxvb20uY29tL2lkL2E3OWVjYzE0M2NhZDRkYWU5OTJlYjM2NmRkMjA5ZWRkL3Jldi84ZDA0ZDY3M2YyNjgyYmIwMzU2NjE0ZTcyMGExMmMyZjBmOTNkMTdlZjNlMmMyZjg0Mjg1ZmExYzY5ZTlhNTBiNS9yZXNvdXJjZS8qIiwiQ29uZGl0aW9uIjp7IkRhdGVMZXNzVGhhbiI6eyJBV1M6RXBvY2hUaW1lIjoxNzcwMjU5MTM5fX19XX0_&Signature=i7YOxbvbfehPWHkzB6Eslv1-UGNbSuKnr2ueWj9XHgNAbB3m9CL0JrK45nx4ArS8qgrztUdLy6XrSFR2Y8HppEvZ133xxESEe80fRGIMHkpm1E7yFrt3rWN55lw5%7Ebgbcw0MlykQtxIdjQT25-wQoG5xxDh-Tk0Vrml9obmd2KxfGPGe%7EB7XAs3lyT8oktG23qzeosQ6Xs55FZv99yKffM-kkhwC3sBDKlMmeaMnGABOsqr95G3ZozWxJCcQbYoKpLNiAnMSq2RwnBQNp0CpmQ1J5-dOyRKJTVnyg01tlyU-VXk%7ElU%7ElD8UQu-25J53ircVbpoH%7EWltyuS4pFKCBLw__&Key-Pair-Id=APKAJQIC5BGSW7XXK7FQ", "video_ext": "mp4", "audio_ext": "none", "abr": 0, "vbr": 3200.0, "resolution": "1920x1080", "dynamic_range": "SDR", "aspect_ratio": 1.78, "http_headers": {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36", "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8", "Accept-Language": "en-us,en;q=0.5", "Sec-Fetch-Mode": "navigate"}, "format": "hls-raw-3200 - 1920x1080"}], "subtitles": {}, "title": "Processo de Registro e Cálculo de Tipos de Trabalho", "description": "Neste vídeo, eu mostro como estou organizando a tabela de tip do dia 16 a 31 de janeiro, detalhando os valores diários que variam conforme a equipe que trabalha em cada dia. Por exemplo, no dia 31, o valor foi de 131,72 dólares, e vou registrando cada dia conforme vou revisando no Clover. Também menciono que a Fernanda tem um método diferente para isso, mas eu prefiro usar uma planilha do Excel para facilitar a soma dos valores. É importante que todos verifiquem suas horas registradas e façam ajustes se necessário, especialmente se houver discrepâncias nos horários de entrada e saída. Peço que fiquem atentos a essas informações e que me avisem se encontrarem algum erro.", "uploader": "Mauricio Sobral", "timestamp": 1769901341, "webpage_url": "https://www.loom.com/share/a79ecc143cad4dae992eb366dd209edd", "webpage_url_basename": "a79ecc143cad4dae992eb366dd209edd", "webpage_url_domain": "loom.com", "extractor": "loom", "extractor_key": "Loom", "display_id": "a79ecc143cad4dae992eb366dd209edd", "fulltitle": "Processo de Registro e Cálculo de Tipos de Trabalho", "duration_string": "1:05:43", "upload_date": "20260131", "epoch": 1770172739, "format": "hls-raw-3200 - 1920x1080+hls-raw-audio-audio - audio only (audio)", "format_id": "hls-raw-3200+hls-raw-audio-audio", "ext": "mp4", "protocol": "m3u8_native+m3u8_native", "format_note": "audio", "tbr": 3200.0, "width": 1920, "height": 1080, "resolution": "1920x1080", "dynamic_range": "SDR", "vbr": 3200.0, "aspect_ratio": 1.78, "_type": "video", "_version": {"version": "2026.01.31", "release_git_head": "9a9a6b6fe44a30458c1754ef064f354f04a84004", "repository": "yt-dlp/yt-dlp"}}
```

