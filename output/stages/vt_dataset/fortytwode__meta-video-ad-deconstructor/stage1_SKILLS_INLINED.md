---
name: video-ad-deconstructor
version: 1.0.0
description: Deconstruct video ad creatives into marketing dimensions using Gemini AI. Extracts hooks, social proof, CTAs, target audience, emotional triggers, urgency tactics, and more. Use when analyzing competitor ads, generating creative briefs, or understanding what makes ads effective.
---

# Video Ad Deconstructor

AI-powered deconstruction of video ad creatives into actionable marketing insights.

## What This Skill Does

- **Generate Summaries**: Product, features, audience, CTA extraction
- **Deconstruct Marketing Dimensions**: Hooks, social proof, urgency, emotion, etc.
- **Support Multiple Content Types**: Consumer products and gaming ads
- **Progress Tracking**: Callback support for long analyses
- **JSON Output**: Structured data for downstream processing

## Setup

### 1. Environment Variables

```bash
# Required for Gemini
GOOGLE_APPLICATION_CREDENTIALS=/path/to/service-account.json
```

### 2. Dependencies

```bash
pip install vertexai
```

## Usage

### Basic Ad Deconstruction

```python
from scripts.deconstructor import AdDeconstructor
from scripts.models import ExtractedVideoContent
import vertexai
from vertexai.generative_models import GenerativeModel

# Initialize Vertex AI
vertexai.init(project="your-project-id", location="us-central1")
gemini_model = GenerativeModel("gemini-1.5-flash")

# Create deconstructor
deconstructor = AdDeconstructor(gemini_model=gemini_model)

# Create extracted content (from video-ad-analyzer or manually)
content = ExtractedVideoContent(
    video_path="ad.mp4",
    duration=30.0,
    transcript="Tired of messy cables? Meet CableFlow...",
    text_timeline=[{"at": 0.0, "text": ["50% OFF TODAY"]}],
    scene_timeline=[{"timestamp": 0.0, "description": "Person frustrated with tangled cables"}]
)

# Generate summary
summary = deconstructor.generate_summary(
    transcript=content.transcript,
    scenes="0.0s: Person frustrated with tangled cables",
    text_overlays="50% OFF TODAY"
)
print(summary)
```

### Full Deconstruction

```python
# Deconstruct all marketing dimensions
def on_progress(fraction, dimension):
    print(f"Progress: {fraction*100:.0f}% - Analyzed {dimension}")

analysis = deconstructor.deconstruct(
    extracted_content=content,
    summary=summary,
    is_gaming=False,  # Set True for gaming ads
    on_progress=on_progress
)

# Access dimensions
for dimension, data in analysis.dimensions.items():
    print(f"\n{dimension}:")
    print(data)
```

## Output Structure

### Summary Output

```
Product/App: CableFlow Cable Organizer

Key Features:
Magnetic design: Keeps cables organized automatically
Universal fit: Works with all cable types
Premium materials: Durable silicone construction

Target Audience: Tech users frustrated with cable management

Call to Action: Order now and get 50% off
```

### Deconstruction Output

```python
{
    "spoken_hooks": {
        "elements": [
            {
                "hook_text": "Tired of messy cables?",
                "timestamp": "0:00",
                "hook_type": "Problem Question",
                "effectiveness": "High - directly addresses pain point"
            }
        ]
    },
    "social_proof": {
        "elements": [
            {
                "proof_type": "User Count",
                "claim": "Over 1 million happy customers",
                "credibility_score": 7
            }
        ]
    },
    # ... more dimensions
}
```

## Marketing Dimensions Deconstructed

| Dimension | What It Extracts |
|-----------|------------------|
| `spoken_hooks` | Opening hooks from transcript |
| `visual_hooks` | Attention-grabbing visuals |
| `text_hooks` | On-screen text hooks |
| `social_proof` | Testimonials, user counts, reviews |
| `urgency_scarcity` | Limited time offers, stock warnings |
| `emotional_triggers` | Fear, desire, belonging, etc. |
| `problem_solution` | Pain points and solutions |
| `cta_analysis` | Call-to-action effectiveness |
| `target_audience` | Who the ad targets |
| `unique_mechanism` | What makes product special |

## Customizing Prompts

Edit prompts in `prompts/marketing_analysis.md` to customize:

- What dimensions to analyze
- Output format
- Scoring criteria
- Gaming vs consumer product focus

## Common Questions This Answers

- "What hooks does this ad use?"
- "What's the emotional appeal?"
- "How does this ad create urgency?"
- "Who is this ad targeting?"
- "What social proof is shown?"
- "Deconstruct this competitor's ad"

## [Additional Markdown]

### prompts/marketing_analysis.md

# Marketing Analysis Prompts

## Problem Analysis

### Template: problem
```
Analyze how this ad frames tension, pain, or loss aversion.

Transcript: {{transcript}}
Text overlays: {{text_timeline}}
Scenes: {{scenes}}

Consider:
- Explicit frustrations, inconveniences, or fears mentioned
- Implicit loss aversion ("you're missing out", "leaving money on the table")
- Missed opportunities or inefficiencies highlighted
- Social discomfort or status anxiety
- Time waste, complexity, or effort mentioned

Identify the SINGLE MOST IMPORTANT problem pattern if available.
Rate salience 0.0-1.0 based on marketing impact.

Format as exact JSON:
{
    "elements": [{
        "pattern_name": "",
        "evidence": "",
        "marketing_impact": ""
    }],
    "context": "",
    "salience_score": 0.0
}
```

## Aspiration & Transformation

### Template: aspiration_transformation
```
Analyze the desired future state or transformation shown in this ad.

Transcript: {{transcript}}
Text overlays: {{text_timeline}}
Scenes: {{scenes}}

Consider:
- Before/After contrasts (visual or spoken)
- Emotional payoff (relief, empowerment, joy, pride)
- Status or identity upgrade
- Capability gains ("now you can...")
- Time/freedom/resource abundance

Identify the SINGLE MOST IMPORTANT aspirational pattern if available.
Rate salience 0.0-1.0 based on marketing impact.

Format as exact JSON:
{
    "elements": [{
        "pattern_name": "",
        "evidence": "",
        "marketing_impact": ""
    }],
    "context": "",
    "salience_score": 0.0
}
```

## Credibility Analysis

### Template: credibility
```
Analyze how this ad builds trust, credibility, and reduces perceived risk.

Transcript: {{transcript}}
Text overlays: {{text_timeline}}
Scenes: {{scenes}}

Consider:
- Testimonials or user reviews (social proof)
- Expert endorsements or authority figures
- Data, statistics, or research citations
- Before/after evidence or case studies
- Risk reversal (guarantees, free trials)
- Brand trust signals (certifications, awards)

Identify the SINGLE MOST IMPORTANT credibility element if available.
Rate salience 0.0-1.0 based on marketing impact.

Format as exact JSON:
{
    "elements": [{
        "pattern_name": "",
        "evidence": "",
        "marketing_impact": ""
    }],
    "context": "",
    "salience_score": 0.0
}
```

## Urgency Analysis

### Template: urgency
```
Analyze elements that create urgency, scarcity, or temporal pressure.

Transcript: {{transcript}}
Text overlays: {{text_timeline}}
Scenes: {{scenes}}

Consider:
- Time-limited offers (deadlines, countdowns, "today only")
- Scarcity signals (limited quantity, selling out)
- Trending/momentum indicators
- Temporal loss aversion ("don't miss out")
- Exclusive access windows

Identify the SINGLE MOST IMPORTANT urgency element if available.
Rate salience 0.0-1.0 based on marketing impact.

Format as exact JSON:
{
    "elements": [{
        "pattern_name": "",
        "evidence": "",
        "marketing_impact": ""
    }],
    "context": "",
    "salience_score": 0.0
}
```

## Emotion Analysis

### Template: emotion
```
Analyze the emotional triggers and appeals in this ad.

Transcript: {{transcript}}
Text overlays: {{text_timeline}}
Scenes: {{scenes}}

Consider:
- Fear or anxiety (FOMO, health, financial, social)
- Desire and aspiration (success, beauty, belonging)
- Joy, humor, or surprise
- Nostalgia or sentimentality
- Pride or achievement
- Relief or comfort

Identify the SINGLE MOST IMPORTANT emotional trigger if available.
Rate salience 0.0-1.0 based on marketing impact.

Format as exact JSON:
{
    "elements": [{
        "pattern_name": "",
        "evidence": "",
        "marketing_impact": ""
    }],
    "context": "",
    "salience_score": 0.0
}
```

## Target Audience

### Template: target_audience
```
Identify the target audience for this ad based on content signals.

Transcript: {{transcript}}
Text overlays: {{text_timeline}}
Scenes: {{scenes}}

Consider:
- Demographics signals (age, gender, lifestyle)
- Psychographic signals (values, interests, attitudes)
- Pain points addressed (what problems they have)
- Aspirations shown (what they want to achieve)
- Language and tone (casual, professional, technical)
- Visual representation (who appears in the ad)

Identify the PRIMARY target audience if evident.
Rate salience 0.0-1.0 based on clarity of targeting.

Format as exact JSON:
{
    "elements": [{
        "audience_segment": "",
        "evidence": "",
        "targeting_specificity": ""
    }],
    "context": "",
    "salience_score": 0.0
}
```

## Hooks Analysis (Spoken)

### Template: hooks_spoken
```
Analyze the opening spoken hooks in the first few seconds.

Transcript: {{transcript}}
Early words: {{early_words}}

Consider:
- Pattern interrupt (something unexpected)
- Question hooks ("Have you ever...?")
- Bold claims or provocative statements
- Story opener ("I used to...")
- Direct address ("You need to hear this")

Identify hooks in the FIRST 3-5 SECONDS only.
Rate salience 0.0-1.0 based on attention-grabbing impact.

Format as exact JSON:
{
    "elements": [{
        "hook_text": "",
        "hook_type": "",
        "effectiveness": ""
    }],
    "context": "",
    "salience_score": 0.0
}
```

## Hooks Analysis (Visual)

### Template: hooks_visual
```
Analyze the opening visual hooks in the first few seconds.

Scenes: {{scenes}}
Frame count: {{frame_count}}

Consider:
- Unusual or unexpected visuals
- Motion or action that grabs attention
- Bold colors or contrasts
- Face or emotion close-ups
- Text that demands attention

Identify visual hooks in the FIRST 3-5 SECONDS only.
Rate salience 0.0-1.0 based on attention-grabbing impact.

Format as exact JSON:
{
    "elements": [{
        "visual_element": "",
        "hook_type": "",
        "effectiveness": ""
    }],
    "context": "",
    "salience_score": 0.0
}
```

## Hooks Analysis (Text)

### Template: hooks_text
```
Analyze text overlay hooks that appear early in the ad.

Text overlays: {{text_timeline}}

Consider:
- Bold claims in text
- Questions posed
- Numbers or statistics
- Urgency text ("LIMITED TIME")
- Provocative statements

Identify text hooks in the FIRST 3-5 SECONDS only.
Rate salience 0.0-1.0 based on attention-grabbing impact.

Format as exact JSON:
{
    "elements": [{
        "text_content": "",
        "hook_type": "",
        "effectiveness": ""
    }],
    "context": "",
    "salience_score": 0.0
}
```

## Narrative Flow

### Template: narrative_flow
```
Analyze the overall narrative structure and flow of the ad.

Transcript: {{transcript}}
Text overlays: {{text_timeline}}
Scenes: {{scenes}}

Consider:
- Problem → Solution → CTA structure
- Story arc (setup, conflict, resolution)
- Testimonial journey
- Demo/tutorial progression
- Before/After transformation
- List or comparison format

Identify the PRIMARY narrative structure.
Rate salience 0.0-1.0 based on storytelling effectiveness.

Format as exact JSON:
{
    "elements": [{
        "structure_type": "",
        "flow_description": "",
        "effectiveness": ""
    }],
    "context": "",
    "salience_score": 0.0
}
```

## Visual Format

### Template: visual_format
```
Analyze the visual production style of this ad.

Scenes: {{scenes}}

Consider:
- UGC-style (user-generated, casual, authentic)
- Professional production (studio, actors, cinematic)
- Animation/motion graphics
- Screen recording (app demo, tutorial)
- Text-heavy/voiceless
- Mixed media
- Spokesperson/host

Identify the PRIMARY visual format.
Rate salience 0.0-1.0 based on format's contribution to message.

Format as exact JSON:
{
    "elements": [{
        "format_type": "",
        "evidence": "",
        "effectiveness": ""
    }],
    "context": "",
    "salience_score": 0.0
}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "fortytwode",
  "slug": "meta-video-ad-deconstructor",
  "displayName": "Meta Video Ad Deconstructor",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770199628520,
    "commit": "https://github.com/clawdbot/skills/commit/102a34d9945b37ba1d3de179ef72e1751d533ecc"
  },
  "history": []
}
```

### scripts/deconstructor.py

```python
"""
Video Ad Deconstructor - Analyze video ad creatives for marketing dimensions.

Extracts hooks, social proof, urgency, emotional triggers, target audience,
and other marketing patterns using Gemini AI.
"""
import json
import logging
import time
from typing import Dict, Any, Optional, Callable, List

from .models import ExtractedVideoContent
from .prompt_manager import PromptManager

logger = logging.getLogger(__name__)


class DeconstructionResult:
    """Holds the structured deconstruction analysis data."""

    def __init__(self, dimensions: Dict[str, Any]):
        self.dimensions = dimensions

    def to_dict(self) -> Dict:
        """Convert to dictionary for serialization."""
        return {'dimensions': self.dimensions}

    def get_dimension(self, name: str) -> Optional[Dict]:
        """Get a specific dimension's analysis."""
        return self.dimensions.get(name)

    def get_salient_dimensions(self, min_score: float = 0.5) -> Dict[str, Any]:
        """Get only dimensions with salience score above threshold."""
        salient = {}
        for name, data in self.dimensions.items():
            if isinstance(data, dict) and data.get('salience_score', 0) >= min_score:
                salient[name] = data
        return salient


class AdDeconstructor:
    """
    Deconstructs video ad creatives into marketing dimensions.

    Main entry point: deconstruct(extracted_content, summary)
    """

    # Marketing dimensions to analyze
    DIMENSIONS = [
        'problem',
        'aspiration_transformation',
        'credibility',
        'urgency',
        'emotion',
        'target_audience',
        'hooks_spoken',
        'hooks_visual',
        'hooks_text',
        'narrative_flow',
        'visual_format',
    ]

    def __init__(self, gemini_model=None, prompts_dir: str = None):
        """
        Initialize AdDeconstructor.

        Args:
            gemini_model: Initialized Gemini GenerativeModel instance
            prompts_dir: Optional path to prompts directory
        """
        self.gemini_model = gemini_model
        self.prompt_manager = PromptManager(prompts_dir)

    def _get_cleaned_json(self, response_text: str) -> Dict[str, Any]:
        """Extract and decode JSON from AI response, handling markdown blocks."""
        try:
            if "```json" in response_text:
                start = response_text.find("```json") + 7
                end = response_text.rfind("```")
                json_text = response_text[start:end].strip()
            elif "```" in response_text:
                start = response_text.find("```") + 3
                end = response_text.rfind("```")
                json_text = response_text[start:end].strip()
            else:
                json_text = response_text

            return json.loads(json_text)
        except json.JSONDecodeError as e:
            logger.error(f"JSON Decode Error: {e}")
            return {"error": "Failed to decode JSON from AI response."}

    def generate_summary(self, transcript: str, scenes: str = "",
                        text_overlays: str = "") -> str:
        """
        Generate structured summary of ad content.

        Args:
            transcript: Spoken content from the ad
            scenes: Formatted scene descriptions
            text_overlays: Formatted text overlay timeline

        Returns:
            Structured summary string
        """
        if not self.gemini_model:
            return ""

        try:
            context_parts = []
            if scenes:
                context_parts.append(f"Visual Scenes:\n{scenes}")
            if text_overlays:
                context_parts.append(f"Text Overlays:\n{text_overlays}")
            if transcript:
                context_parts.append(f"Spoken Content:\n{transcript[:2000]}")

            if not context_parts:
                return "No content available for summary."

            context = "\n\n".join(context_parts)

            prompt = f"""Analyze this video ad content and provide a structured summary:

{context}

Format your response as PLAIN TEXT with these section headers:

Product/App: [The specific product or app showcased]

Key Features: [List each feature on a new line]
Feature name: Description of the feature
Another feature: Description

Target Audience: [Who this video is for]

Call to Action: [What viewers are asked to do]

Be specific about actual content shown. Keep it concise."""

            response = self.gemini_model.generate_content(prompt)
            return response.text

        except Exception as e:
            logger.error(f"Error during summary generation: {e}")
            return "Error generating summary."

    def _format_text_timeline(self, text_timeline: List) -> str:
        """Format text timeline entries into readable string."""
        formatted_entries = []

        for entry in text_timeline:
            timestamp = entry.get('at', 0)
            if 'text' in entry:
                if isinstance(entry['text'], list):
                    text_value = ", ".join([t.strip() for t in entry['text'] if t and t.strip()])
                else:
                    text_value = str(entry['text']).strip()

                if text_value:
                    formatted_entries.append(f"At {timestamp:.2f}s: {text_value}")

        return "\n".join(formatted_entries)

    def _format_scenes(self, scene_timeline: List) -> str:
        """Format scene timeline as JSON string."""
        scene_descriptions = []
        for scene in scene_timeline:
            if 'timestamp' in scene and 'description' in scene:
                scene_descriptions.append({
                    "time": scene['timestamp'],
                    "description": scene['description']
                })
        return json.dumps(scene_descriptions)

    def deconstruct(self, extracted_content: ExtractedVideoContent,
                    summary: str, is_gaming: bool = False,
                    on_progress: Callable[[float, str], None] = None) -> DeconstructionResult:
        """
        Deconstruct ad content into marketing dimensions.

        Args:
            extracted_content: The extracted video content
            summary: Generated summary of the content
            is_gaming: Whether this is gaming content (uses different prompts)
            on_progress: Optional callback(fraction, dimension_name) for progress

        Returns:
            DeconstructionResult with all analyzed dimensions
        """
        logger.info("Deconstructing ad into marketing dimensions...")

        transcript = extracted_content.transcript or ""
        text_timeline_formatted = self._format_text_timeline(extracted_content.text_timeline)
        scenes_formatted = self._format_scenes(extracted_content.scene_timeline)

        # Extract early words for hooks analysis
        early_words = ' '.join(transcript.split()[:15]) if transcript else ""
        frame_count = len(extracted_content.scene_timeline) if extracted_content.scene_timeline else 0

        all_dimensions = {}
        total_dimensions = len(self.DIMENSIONS)

        for i, dimension_name in enumerate(self.DIMENSIONS):
            logger.info(f"Analyzing dimension {i+1}/{total_dimensions}: {dimension_name}")

            # Get formatted prompt with variables
            full_prompt = self.prompt_manager.get_prompt(dimension_name, {
                'transcript': transcript,
                'summary': summary,
                'text_timeline': text_timeline_formatted,
                'scenes': scenes_formatted,
                'early_words': early_words,
                'frame_count': str(frame_count)
            })

            try:
                if not self.gemini_model:
                    raise ValueError("Gemini model is not initialized.")

                # Retry with exponential backoff for rate limits
                max_retries = 3
                response = None

                for attempt in range(max_retries):
                    try:
                        response = self.gemini_model.generate_content(full_prompt)
                        break
                    except Exception as api_error:
                        error_msg = str(api_error)
                        is_rate_limit = '429' in error_msg or 'Resource exhausted' in error_msg

                        if is_rate_limit and attempt < max_retries - 1:
                            wait_time = (2 ** attempt) * 1
                            logger.warning(f"Rate limit hit, retrying in {wait_time}s...")
                            time.sleep(wait_time)
                        else:
                            raise

                # Parse response
                dimension_result = self._get_cleaned_json(response.text)

                # Normalize elements to always be an array
                if 'elements' in dimension_result and isinstance(dimension_result['elements'], dict):
                    dimension_result['elements'] = [dimension_result['elements']]

                all_dimensions[dimension_name] = dimension_result

            except Exception as e:
                logger.error(f"Error analyzing dimension '{dimension_name}': {e}")
                all_dimensions[dimension_name] = {'error': str(e)}

            # Report progress
            if on_progress and total_dimensions > 0:
                fraction = (i + 1) / total_dimensions
                try:
                    on_progress(fraction, dimension_name)
                except Exception as cb_error:
                    logger.warning(f"Progress callback error: {cb_error}")

        return DeconstructionResult(dimensions=all_dimensions)

    def deconstruct_quick(self, extracted_content: ExtractedVideoContent,
                          dimensions: List[str] = None) -> DeconstructionResult:
        """
        Quick deconstruction analyzing only specified dimensions.

        Args:
            extracted_content: The extracted video content
            dimensions: List of dimension names to analyze (default: hooks only)

        Returns:
            DeconstructionResult with analyzed dimensions
        """
        if dimensions is None:
            dimensions = ['hooks_spoken', 'hooks_visual', 'hooks_text']

        # Generate quick summary
        transcript = extracted_content.transcript or ""
        scenes = self._format_scenes(extracted_content.scene_timeline)
        text_overlays = self._format_text_timeline(extracted_content.text_timeline)
        summary = self.generate_summary(transcript, scenes, text_overlays)

        # Temporarily override dimensions list
        original_dimensions = self.DIMENSIONS
        self.DIMENSIONS = [d for d in dimensions if d in original_dimensions]

        try:
            result = self.deconstruct(extracted_content, summary)
        finally:
            self.DIMENSIONS = original_dimensions

        return result


# CLI interface
if __name__ == '__main__':
    import sys

    print("Video Ad Deconstructor")
    print("=" * 50)
    print("\nUsage:")
    print("  from scripts.deconstructor import AdDeconstructor")
    print("  from scripts.models import ExtractedVideoContent")
    print("")
    print("  deconstructor = AdDeconstructor(gemini_model=model)")
    print("  result = deconstructor.deconstruct(content, summary)")
    print("")
    print("Available dimensions:")
    for dim in AdDeconstructor.DIMENSIONS:
        print(f"  - {dim}")
```

### scripts/models.py

```python
"""
Data models for video content extraction.
"""
from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional


@dataclass
class ExtractedVideoContent:
    """Dataclass to hold the raw content extracted from a video."""
    video_path: str
    duration: float = 0.0
    transcript: Optional[str] = None
    text_timeline: List[Dict[str, Any]] = field(default_factory=list)
    scene_timeline: List[Dict[str, Any]] = field(default_factory=list)
    thumbnail_url: Optional[str] = None
    extraction_complete: bool = False
```

### scripts/prompt_manager.py

```python
"""
External prompt management and templating system.
Loads prompts from markdown files with ### Template: syntax.
"""
import re
import os
from pathlib import Path
import logging

logger = logging.getLogger(__name__)


class PromptManager:
    def __init__(self, prompts_directory=None):
        """Initialize prompt manager with prompts directory."""
        if prompts_directory:
            self.prompts_dir = Path(prompts_directory)
        else:
            # Default to prompts folder relative to this file
            self.prompts_dir = Path(__file__).parent.parent / "prompts"

        self.loaded_prompts = {}
        self.initialized = True

        # Load all prompt files on initialization
        self._load_all_prompts()

    def _load_all_prompts(self):
        """Load all prompt files from the prompts directory."""
        try:
            if not self.prompts_dir.exists():
                logger.warning(f"Prompts directory not found: {self.prompts_dir}")
                return

            for prompt_file in self.prompts_dir.glob("*.md"):
                file_key = prompt_file.stem  # filename without extension
                self.loaded_prompts[file_key] = self._parse_prompt_file(prompt_file)
                logger.info(f"Loaded prompts from {prompt_file.name}")

        except Exception as e:
            logger.error(f"Error loading prompts: {str(e)}")

    def _parse_prompt_file(self, file_path):
        """Parse a markdown prompt file and extract templates."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Extract templates using regex
            # Look for ### Template: template_name followed by ``` content ```
            template_pattern = r'### Template: (\w+)\s*```(.*?)```'
            templates = {}

            matches = re.findall(template_pattern, content, re.DOTALL)
            for template_name, template_content in matches:
                # Clean up the template content
                cleaned_content = template_content.strip()
                templates[template_name] = cleaned_content

            return templates

        except Exception as e:
            logger.error(f"Error parsing prompt file {file_path}: {str(e)}")
            return {}

    def get_prompt(self, template_name: str, variables=None):
        """
        Get a formatted prompt template with variable substitution.

        Args:
            template_name: Name of the template (e.g., 'frame_analysis')
            variables: Dictionary of variables to substitute in template

        Returns:
            Formatted prompt string
        """
        variables = variables or {}

        try:
            # Find the template across all loaded files
            template_content = None
            for file_key, templates in self.loaded_prompts.items():
                if template_name in templates:
                    template_content = templates[template_name]
                    break

            if not template_content:
                logger.error(f"Template '{template_name}' not found in any prompt file")
                return f"Template '{template_name}' not found"

            # Substitute variables using {{variable_name}} format
            formatted_prompt = self._substitute_variables(template_content, variables)

            return formatted_prompt

        except Exception as e:
            logger.error(f"Error getting prompt '{template_name}': {str(e)}")
            return f"Error loading template: {str(e)}"

    def _substitute_variables(self, template: str, variables: dict):
        """
        Substitute variables in template using {{variable_name}} format.

        Args:
            template: Template string with {{variable}} placeholders
            variables: Dictionary of variable values

        Returns:
            Template with variables substituted
        """
        try:
            # Use regex to find all {{variable_name}} patterns
            def replace_var(match):
                var_name = match.group(1)
                if var_name in variables:
                    return str(variables[var_name])
                else:
                    logger.warning(f"Variable '{var_name}' not provided, leaving placeholder")
                    return match.group(0)  # Return original {{var_name}} if not found

            # Replace all {{variable_name}} patterns
            result = re.sub(r'\{\{(\w+)\}\}', replace_var, template)

            return result

        except Exception as e:
            logger.error(f"Error substituting variables: {str(e)}")
            return template

    def list_available_templates(self):
        """Return a list of all available template names."""
        templates = []
        for file_key, file_templates in self.loaded_prompts.items():
            for template_name in file_templates.keys():
                templates.append(f"{file_key}:{template_name}")
        return templates
```

