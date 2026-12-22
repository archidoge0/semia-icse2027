---
name: podcast-generation
description: Generate AI-powered podcast-style audio narratives using Azure OpenAI's GPT Realtime Mini model via WebSocket. Use when building text-to-speech features, audio narrative generation, podcast creation from content, or integrating with Azure OpenAI Realtime API for real audio output. Covers full-stack implementation from React frontend to Python FastAPI backend with WebSocket streaming.
---

# Podcast Generation with GPT Realtime Mini

Generate real audio narratives from text content using Azure OpenAI's Realtime API.

## Quick Start

1. Configure environment variables for Realtime API
2. Connect via WebSocket to Azure OpenAI Realtime endpoint
3. Send text prompt, collect PCM audio chunks + transcript
4. Convert PCM to WAV format
5. Return base64-encoded audio to frontend for playback

## Environment Configuration

```env
AZURE_OPENAI_AUDIO_API_KEY=your_realtime_api_key
AZURE_OPENAI_AUDIO_ENDPOINT=https://your-resource.cognitiveservices.azure.com
AZURE_OPENAI_AUDIO_DEPLOYMENT=gpt-realtime-mini
```

**Note**: Endpoint should NOT include `/openai/v1/` - just the base URL.

## Core Workflow

### Backend Audio Generation

```python
from openai import AsyncOpenAI
import base64

# Convert HTTPS endpoint to WebSocket URL
ws_url = endpoint.replace("https://", "wss://") + "/openai/v1"

client = AsyncOpenAI(
    websocket_base_url=ws_url,
    api_key=api_key
)

audio_chunks = []
transcript_parts = []

async with client.realtime.connect(model="gpt-realtime-mini") as conn:
    # Configure for audio-only output
    await conn.session.update(session={
        "output_modalities": ["audio"],
        "instructions": "You are a narrator. Speak naturally."
    })
    
    # Send text to narrate
    await conn.conversation.item.create(item={
        "type": "message",
        "role": "user",
        "content": [{"type": "input_text", "text": prompt}]
    })
    
    await conn.response.create()
    
    # Collect streaming events
    async for event in conn:
        if event.type == "response.output_audio.delta":
            audio_chunks.append(base64.b64decode(event.delta))
        elif event.type == "response.output_audio_transcript.delta":
            transcript_parts.append(event.delta)
        elif event.type == "response.done":
            break

# Convert PCM to WAV (see scripts/pcm_to_wav.py)
pcm_audio = b''.join(audio_chunks)
wav_audio = pcm_to_wav(pcm_audio, sample_rate=24000)
```

### Frontend Audio Playback

```javascript
// Convert base64 WAV to playable blob
const base64ToBlob = (base64, mimeType) => {
  const bytes = atob(base64);
  const arr = new Uint8Array(bytes.length);
  for (let i = 0; i < bytes.length; i++) arr[i] = bytes.charCodeAt(i);
  return new Blob([arr], { type: mimeType });
};

const audioBlob = base64ToBlob(response.audio_data, 'audio/wav');
const audioUrl = URL.createObjectURL(audioBlob);
new Audio(audioUrl).play();
```

## Voice Options

| Voice | Character |
|-------|-----------|
| alloy | Neutral |
| echo | Warm |
| fable | Expressive |
| onyx | Deep |
| nova | Friendly |
| shimmer | Clear |

## Realtime API Events

- `response.output_audio.delta` - Base64 audio chunk
- `response.output_audio_transcript.delta` - Transcript text
- `response.done` - Generation complete
- `error` - Handle with `event.error.message`

## Audio Format

- **Input**: Text prompt
- **Output**: PCM audio (24kHz, 16-bit, mono)
- **Storage**: Base64-encoded WAV

## References

- **Full architecture**: See [references/architecture.md](references/architecture.md) for complete stack design
- **Code examples**: See [references/code-examples.md](references/code-examples.md) for production patterns
- **PCM conversion**: Use [scripts/pcm_to_wav.py](scripts/pcm_to_wav.py) for audio format conversion

## [Additional Markdown]

### references/acceptance-criteria.md

# Podcast Generation Acceptance Criteria

**Skill**: `podcast-generation`
**Purpose**: Generate AI-powered podcast-style audio narratives using Azure OpenAI's GPT Realtime Mini model
**Focus**: Script generation, text-to-speech, audio processing, WebSocket streaming

---

## 1. Environment Configuration

### 1.1 ✅ CORRECT: Environment Variables

```bash
AZURE_OPENAI_AUDIO_API_KEY=your_realtime_api_key
AZURE_OPENAI_AUDIO_ENDPOINT=https://your-resource.cognitiveservices.azure.com
AZURE_OPENAI_AUDIO_DEPLOYMENT=gpt-realtime-mini
```

### 1.2 ✅ CORRECT: Endpoint Format

```python
# Correct - base URL without path
endpoint = "https://my-resource.cognitiveservices.azure.com"
```

### 1.3 ❌ INCORRECT: Wrong Endpoint Format

```python
# WRONG - includes API path
endpoint = "https://my-resource.cognitiveservices.azure.com/openai/v1/"
```

---

## 2. WebSocket Connection

### 2.1 ✅ CORRECT: WebSocket URL Conversion

```python
from openai import AsyncOpenAI

# Convert HTTPS to WSS for Realtime API
endpoint = os.environ["AZURE_OPENAI_AUDIO_ENDPOINT"]
ws_url = endpoint.replace("https://", "wss://") + "/openai/v1"

client = AsyncOpenAI(
    websocket_base_url=ws_url,
    api_key=os.environ["AZURE_OPENAI_AUDIO_API_KEY"]
)
```

### 2.2 ❌ INCORRECT: Using HTTPS for Realtime

```python
# WRONG - Realtime API requires WebSocket, not HTTPS
client = AsyncOpenAI(
    base_url=endpoint + "/openai/v1",  # Should be websocket_base_url with wss://
    api_key=api_key
)
```

---

## 3. Session Configuration

### 3.1 ✅ CORRECT: Audio Output Configuration

```python
async with client.realtime.connect(model="gpt-realtime-mini") as conn:
    await conn.session.update(session={
        "output_modalities": ["audio"],
        "instructions": "You are a professional podcast narrator. Speak naturally and engagingly.",
        "voice": "alloy"
    })
```

### 3.2 ✅ CORRECT: Voice Selection

| Voice | Character | Best For |
|-------|-----------|----------|
| alloy | Neutral | General content |
| echo | Warm | Conversational |
| fable | Expressive | Storytelling |
| onyx | Deep | Authoritative |
| nova | Friendly | Casual content |
| shimmer | Clear | Educational |

### 3.3 ❌ INCORRECT: Missing Output Modality

```python
# WRONG - Must specify output_modalities for audio
await conn.session.update(session={
    "instructions": "Narrate this content"
    # Missing: "output_modalities": ["audio"]
})
```

---

## 4. Sending Content for Narration

### 4.1 ✅ CORRECT: Conversation Item Creation

```python
await conn.conversation.item.create(item={
    "type": "message",
    "role": "user",
    "content": [{
        "type": "input_text",
        "text": "Please narrate the following content: " + script
    }]
})

await conn.response.create()
```

### 4.2 ❌ INCORRECT: Wrong Content Type

```python
# WRONG - Should use "input_text" for text-to-audio
await conn.conversation.item.create(item={
    "type": "message",
    "role": "user",
    "content": [{
        "type": "text",  # Should be "input_text"
        "text": script
    }]
})
```

---

## 5. Event Handling

### 5.1 ✅ CORRECT: Streaming Event Processing

```python
audio_chunks = []
transcript_parts = []

async for event in conn:
    if event.type == "response.output_audio.delta":
        audio_chunks.append(base64.b64decode(event.delta))
    elif event.type == "response.output_audio_transcript.delta":
        transcript_parts.append(event.delta)
    elif event.type == "response.done":
        break
    elif event.type == "error":
        raise Exception(f"Realtime API error: {event.error.message}")
```

### 5.2 Event Types

| Event Type | Content | Usage |
|------------|---------|-------|
| `response.output_audio.delta` | Base64 audio chunk | Collect for PCM audio |
| `response.output_audio_transcript.delta` | Transcript text | Build text transcript |
| `response.done` | None | End of response |
| `error` | Error details | Handle failures |

### 5.3 ❌ INCORRECT: Missing Error Handling

```python
# WRONG - No error handling
async for event in conn:
    if event.type == "response.output_audio.delta":
        audio_chunks.append(base64.b64decode(event.delta))
    # Missing: error event handling
```

---

## 6. Audio Format Conversion

### 6.1 ✅ CORRECT: PCM to WAV Conversion

```python
import struct

def pcm_to_wav(pcm_data: bytes, sample_rate: int = 24000) -> bytes:
    """Convert raw PCM audio to WAV format.
    
    Args:
        pcm_data: Raw PCM audio bytes (16-bit, mono)
        sample_rate: Sample rate in Hz (24000 for Realtime API)
    
    Returns:
        WAV file bytes
    """
    num_channels = 1
    bits_per_sample = 16
    byte_rate = sample_rate * num_channels * bits_per_sample // 8
    block_align = num_channels * bits_per_sample // 8
    data_size = len(pcm_data)
    
    wav_header = struct.pack(
        '<4sI4s4sIHHIIHH4sI',
        b'RIFF',
        36 + data_size,
        b'WAVE',
        b'fmt ',
        16,  # Subchunk1Size
        1,   # AudioFormat (PCM)
        num_channels,
        sample_rate,
        byte_rate,
        block_align,
        bits_per_sample,
        b'data',
        data_size
    )
    
    return wav_header + pcm_data
```

### 6.2 ✅ CORRECT: Audio Assembly

```python
# Combine all audio chunks
pcm_audio = b''.join(audio_chunks)

# Convert to WAV
wav_audio = pcm_to_wav(pcm_audio, sample_rate=24000)

# Encode for transport
audio_base64 = base64.b64encode(wav_audio).decode('utf-8')
```

### 6.3 ❌ INCORRECT: Wrong Sample Rate

```python
# WRONG - Realtime API uses 24kHz, not 44.1kHz
wav_audio = pcm_to_wav(pcm_audio, sample_rate=44100)
```

---

## 7. Frontend Audio Playback

### 7.1 ✅ CORRECT: Base64 to Blob Conversion

```javascript
const base64ToBlob = (base64, mimeType) => {
  const bytes = atob(base64);
  const arr = new Uint8Array(bytes.length);
  for (let i = 0; i < bytes.length; i++) {
    arr[i] = bytes.charCodeAt(i);
  }
  return new Blob([arr], { type: mimeType });
};

// Usage
const audioBlob = base64ToBlob(response.audio_data, 'audio/wav');
const audioUrl = URL.createObjectURL(audioBlob);
const audio = new Audio(audioUrl);
audio.play();
```

### 7.2 ✅ CORRECT: React Audio Player Component

```typescript
const AudioPlayer: React.FC<{ audioData: string }> = ({ audioData }) => {
  const [audioUrl, setAudioUrl] = useState<string | null>(null);

  useEffect(() => {
    if (audioData) {
      const blob = base64ToBlob(audioData, 'audio/wav');
      const url = URL.createObjectURL(blob);
      setAudioUrl(url);
      
      return () => URL.revokeObjectURL(url);
    }
  }, [audioData]);

  return audioUrl ? <audio controls src={audioUrl} /> : null;
};
```

### 7.3 ❌ INCORRECT: Memory Leak

```javascript
// WRONG - Never revokes object URL
const playAudio = (base64) => {
  const blob = base64ToBlob(base64, 'audio/wav');
  const url = URL.createObjectURL(blob);  // Memory leak if not revoked
  new Audio(url).play();
  // Missing: URL.revokeObjectURL(url) after playback
};
```

---

## 8. FastAPI Backend Integration

### 8.1 ✅ CORRECT: Podcast Generation Endpoint

```python
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/api", tags=["podcast"])

class PodcastRequest(BaseModel):
    script: str
    voice: str = "alloy"

class PodcastResponse(BaseModel):
    audio_data: str  # Base64 WAV
    transcript: str
    duration_seconds: float

@router.post("/podcast/generate", response_model=PodcastResponse)
async def generate_podcast(request: PodcastRequest) -> PodcastResponse:
    """Generate podcast audio from script."""
    try:
        audio_data, transcript = await generate_audio(
            script=request.script,
            voice=request.voice
        )
        
        return PodcastResponse(
            audio_data=audio_data,
            transcript=transcript,
            duration_seconds=calculate_duration(audio_data)
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
```

### 8.2 ❌ INCORRECT: No Error Handling

```python
# WRONG - No error handling for API failures
@router.post("/podcast/generate")
async def generate_podcast(request: PodcastRequest):
    return await generate_audio(request.script)
    # Missing: try/except, HTTPException
```

---

## 9. Script Generation

### 9.1 ✅ CORRECT: Podcast Script Prompt

```python
script_prompt = """
Create a podcast script about the following topic. The script should:
- Have a natural, conversational tone
- Include transitions between sections
- Be approximately 3-5 minutes when spoken
- Avoid technical jargon unless explained

Topic: {topic}

Format the script as plain text ready for narration.
"""
```

### 9.2 ✅ CORRECT: Multi-Voice Script

```python
class ScriptSection(BaseModel):
    speaker: str  # "host", "guest", "narrator"
    text: str
    voice: str  # "alloy", "echo", "nova", etc.

async def generate_multi_voice_podcast(sections: list[ScriptSection]) -> bytes:
    """Generate podcast with multiple voices."""
    all_audio = []
    
    for section in sections:
        audio = await generate_audio(
            script=section.text,
            voice=section.voice
        )
        all_audio.append(audio)
    
    return concatenate_audio(all_audio)
```

---

## 10. Complete Workflow

### 10.1 ✅ CORRECT: Full Generation Flow

```python
async def generate_podcast(script: str, voice: str = "alloy") -> tuple[str, str]:
    """Generate podcast audio from script.
    
    Args:
        script: Text to convert to speech
        voice: Voice selection (alloy, echo, fable, onyx, nova, shimmer)
    
    Returns:
        Tuple of (base64_audio, transcript)
    """
    endpoint = os.environ["AZURE_OPENAI_AUDIO_ENDPOINT"]
    api_key = os.environ["AZURE_OPENAI_AUDIO_API_KEY"]
    
    ws_url = endpoint.replace("https://", "wss://") + "/openai/v1"
    
    client = AsyncOpenAI(
        websocket_base_url=ws_url,
        api_key=api_key
    )
    
    audio_chunks = []
    transcript_parts = []
    
    async with client.realtime.connect(model="gpt-realtime-mini") as conn:
        await conn.session.update(session={
            "output_modalities": ["audio"],
            "voice": voice,
            "instructions": "You are a podcast narrator. Read the following content naturally."
        })
        
        await conn.conversation.item.create(item={
            "type": "message",
            "role": "user",
            "content": [{"type": "input_text", "text": script}]
        })
        
        await conn.response.create()
        
        async for event in conn:
            if event.type == "response.output_audio.delta":
                audio_chunks.append(base64.b64decode(event.delta))
            elif event.type == "response.output_audio_transcript.delta":
                transcript_parts.append(event.delta)
            elif event.type == "response.done":
                break
            elif event.type == "error":
                raise Exception(f"Audio generation failed: {event.error.message}")
    
    pcm_audio = b''.join(audio_chunks)
    wav_audio = pcm_to_wav(pcm_audio, sample_rate=24000)
    audio_base64 = base64.b64encode(wav_audio).decode('utf-8')
    transcript = ''.join(transcript_parts)
    
    return audio_base64, transcript
```

---

## 11. Anti-Patterns Summary

| Anti-Pattern | Impact | Fix |
|--------------|--------|-----|
| HTTPS instead of WSS | Connection fails | Use `wss://` for Realtime API |
| Wrong sample rate | Audio distortion | Use 24000 Hz |
| Missing output_modalities | No audio generated | Set `["audio"]` in session |
| No error event handling | Silent failures | Handle error events |
| Object URL memory leak | Memory bloat | Call `revokeObjectURL` |
| Wrong content type | Request fails | Use `input_text` type |

---

## 12. Checklist for Podcast Generation

- [ ] Environment variables configured (endpoint, API key, deployment)
- [ ] WebSocket URL uses `wss://` protocol
- [ ] Session configured with `output_modalities: ["audio"]`
- [ ] Voice selected from available options
- [ ] Audio chunks collected from `response.output_audio.delta`
- [ ] Transcript captured from `response.output_audio_transcript.delta`
- [ ] Error events handled properly
- [ ] PCM converted to WAV with 24kHz sample rate
- [ ] Frontend revokes object URLs after playback
- [ ] API endpoint has proper error handling with HTTPException

### references/architecture.md

# Architecture Reference

## Full-Stack Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                       FRONTEND (React)                          │
│  AudioNarrative.jsx / PodcastOverview.jsx                       │
│    ↓ POST /api/v1/ai/audio                                     │
│  api.js → aiAPI.generateAudio(sourceType, sourceId, ...)       │
└────────────────────────────┬────────────────────────────────────┘
                             │
┌────────────────────────────▼────────────────────────────────────┐
│                       BACKEND (FastAPI)                         │
│  API: ai.py                                                     │
│    @router.post("/audio") → AudioNarrativeRequest               │
│    @router.get("/audio/{id}/stream") → WAV file                │
│                             │                                   │
│  Service: ai_service.py                                         │
│    generate_audio_narrative()                                   │
│    - Fetch content from DB (tag/bookmark/custom)               │
│    - Build styled prompt                                        │
│    - WebSocket connect to Azure Realtime API                   │
│    - Stream audio chunks + transcript                           │
│    - PCM → WAV conversion                                       │
│    - Save to database                                           │
│                             │                                   │
│  Model: database.py                                             │
│    AudioNarrative table                                         │
└────────────────────────────┬────────────────────────────────────┘
                             │ wss://
┌────────────────────────────▼────────────────────────────────────┐
│              Azure OpenAI Realtime API                          │
│  Model: gpt-realtime-mini                                       │
│  Output: PCM audio (24kHz, 16-bit mono) + transcript           │
└─────────────────────────────────────────────────────────────────┘
```

## Database Schema

```python
class AudioNarrative(Base):
    __tablename__ = "audio_narratives"
    
    id: int                          # Primary key
    source_type: str                 # "tag", "bookmark", "custom"
    source_id: Optional[int]         # Reference to source
    source_name: Optional[str]       # Display name
    title: str                       # Generated title
    script: str                      # Transcript text
    audio_url: Optional[str]         # Stream endpoint
    audio_data: Optional[str]        # Base64 WAV
    duration_seconds: Optional[int]  # Calculated from PCM length
    voice_name: str                  # "alloy", "echo", etc.
    created_at: datetime
```

## Pydantic Schemas

```python
class AudioNarrativeRequest(BaseModel):
    source_type: str          # Required: "tag", "bookmark", "custom"
    source_id: Optional[Union[int, str]] = None
    custom_query: Optional[str] = None
    voice_name: str = "alloy"
    style: str = "podcast"    # "podcast", "summary", "lecture"

class AudioNarrativeResponse(BaseModel):
    id: int
    title: str
    script: str
    audio_url: Optional[str]
    audio_data: Optional[str]  # Base64 WAV
    duration_seconds: Optional[int]
    voice_name: str
    created_at: datetime
```

## Style Instructions

```python
STYLE_INSTRUCTIONS = {
    "podcast": "Speak in a conversational, engaging podcast style with natural transitions. Use phrases like 'Let's dive into...' and 'What's fascinating here is...'",
    "summary": "Speak clearly and informatively, getting straight to the key points in a news anchor style.",
    "lecture": "Speak in an educational, thorough style suitable for learning. Explain concepts clearly like a professor."
}
```

### references/code-examples.md

# Code Examples

## Complete Backend Service Method

```python
async def generate_audio_narrative(
    self,
    source_type: str,
    source_id: Optional[Union[int, str]] = None,
    custom_query: Optional[str] = None,
    voice_name: str = "alloy",
    style: str = "podcast"
) -> Dict[str, Any]:
    """Generate podcast-style audio using gpt-realtime-mini"""
    
    # 1. Validate configuration
    if not settings.azure_openai_audio_api_key:
        raise ValueError("AZURE_OPENAI_AUDIO_API_KEY not configured")
    
    # 2. Gather content based on source
    if source_type == "tag":
        tag = await db.get_tag(source_id)
        bookmarks = tag.bookmarks
        title = f"Exploring {tag.name}"
    elif source_type == "bookmark":
        bookmark = await db.get_bookmark(source_id)
        bookmarks = [bookmark]
        title = f"Deep Dive: {bookmark.title}"
    else:  # custom
        bookmarks = await db.get_recent_bookmarks(limit=10)
        title = f"Research Summary: {custom_query[:50]}"
    
    # 3. Build prompt with style
    content = "\n".join([f"**{b.title}**\n{b.summary}" for b in bookmarks[:10]])
    prompt = f"""Create a {style} narrative from these sources:
{content}

{STYLE_INSTRUCTIONS[style]}
Make it 1-2 minutes (150-250 words). Speak naturally."""
    
    # 4. Connect to Realtime API
    ws_url = settings.azure_openai_audio_endpoint.replace("https://", "wss://") + "/openai/v1"
    client = AsyncOpenAI(websocket_base_url=ws_url, api_key=settings.azure_openai_audio_api_key)
    
    audio_chunks, transcript_parts = [], []
    
    async with client.realtime.connect(model=settings.azure_openai_audio_deployment) as conn:
        await conn.session.update(session={
            "output_modalities": ["audio"],
            "instructions": f"Narrator creating {style}-style content. Speak naturally, don't ask questions."
        })
        
        await conn.conversation.item.create(item={
            "type": "message",
            "role": "user", 
            "content": [{"type": "input_text", "text": prompt}]
        })
        
        await conn.response.create()
        
        async for event in conn:
            if event.type == "response.output_audio.delta":
                audio_chunks.append(base64.b64decode(event.delta))
            elif event.type == "response.output_audio_transcript.delta":
                transcript_parts.append(event.delta)
            elif event.type == "response.done":
                break
            elif event.type == "error":
                raise ValueError(f"Realtime API error: {event.error.message}")
    
    # 5. Process audio
    pcm_audio = b''.join(audio_chunks)
    wav_audio = pcm_to_wav(pcm_audio, sample_rate=24000)
    audio_base64 = base64.b64encode(wav_audio).decode('utf-8')
    duration = len(pcm_audio) // (24000 * 2)  # 24kHz, 16-bit
    
    # 6. Save and return
    narrative = AudioNarrative(
        source_type=source_type,
        title=title,
        script=''.join(transcript_parts),
        audio_data=audio_base64,
        duration_seconds=duration,
        voice_name=voice_name
    )
    db.add(narrative)
    await db.commit()
    
    return {
        "id": narrative.id,
        "title": title,
        "script": narrative.script,
        "audio_data": audio_base64,
        "audio_url": f"/api/v1/ai/audio/{narrative.id}/stream",
        "duration_seconds": duration,
        "voice_name": voice_name
    }
```

## FastAPI Endpoints

```python
@router.post("/audio", response_model=AudioNarrativeResponse)
async def generate_audio(request: AudioNarrativeRequest, db: AsyncSession = Depends(get_db)):
    ai_service = AIService(db)
    result = await ai_service.generate_audio_narrative(
        source_type=request.source_type,
        source_id=request.source_id,
        custom_query=request.custom_query,
        voice_name=request.voice_name,
        style=request.style
    )
    return AudioNarrativeResponse(**result)

@router.get("/audio/{narrative_id}/stream")
async def stream_audio(narrative_id: int, db: AsyncSession = Depends(get_db)):
    ai_service = AIService(db)
    narrative = await ai_service.get_audio_narrative_by_id(narrative_id)
    if not narrative:
        raise HTTPException(404, "Not found")
    
    audio_bytes = base64.b64decode(narrative["audio_data"])
    return Response(
        content=audio_bytes,
        media_type="audio/wav",
        headers={"Content-Disposition": f'filename="narrative-{narrative_id}.wav"'}
    )
```

## React Component Pattern

```jsx
function AudioPlayer({ sourceType, sourceId }) {
  const [narrative, setNarrative] = useState(null);
  const [loading, setLoading] = useState(false);
  const [isPlaying, setIsPlaying] = useState(false);
  const audioRef = useRef(null);

  const generate = async () => {
    setLoading(true);
    const response = await aiAPI.generateAudio(sourceType, sourceId, null, 'alloy', 'podcast');
    setNarrative(response.data);
    setLoading(false);
  };

  const play = () => {
    if (!narrative?.audio_data) return;
    
    const blob = base64ToBlob(narrative.audio_data, 'audio/wav');
    const url = URL.createObjectURL(blob);
    
    if (!audioRef.current) audioRef.current = new Audio();
    audioRef.current.src = url;
    audioRef.current.onended = () => setIsPlaying(false);
    audioRef.current.play();
    setIsPlaying(true);
  };

  return (
    <div>
      {!narrative && <button onClick={generate} disabled={loading}>Generate Podcast</button>}
      {narrative && (
        <>
          <button onClick={play}>{isPlaying ? 'Pause' : 'Play'}</button>
          <p>{narrative.script}</p>
        </>
      )}
    </div>
  );
}
```

## Frontend API Service

```javascript
export const aiAPI = {
  generateAudio: (sourceType, sourceId = null, customQuery = null, 
                  voiceName = 'alloy', style = 'podcast') =>
    api.post('/ai/audio', {
      source_type: sourceType,
      source_id: sourceId,
      custom_query: customQuery,
      voice_name: voiceName,
      style
    }),
  
  listAudioNarratives: (limit = 10) => api.get(`/ai/audio?limit=${limit}`),
};
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "thegovind",
  "slug": "podcast-generation",
  "displayName": "Podcast Generation with Microsoft Foundry",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769870892990,
    "commit": "https://github.com/clawdbot/skills/commit/5ea802f227241c2d14e242a86dca131618db48ab"
  },
  "history": []
}
```

### scripts/pcm_to_wav.py

```python
#!/usr/bin/env python3
"""Convert raw PCM audio data to WAV format.

Azure OpenAI Realtime API outputs PCM audio (24kHz, 16-bit, mono).
This script converts it to standard WAV format for browser playback.

Usage:
    from pcm_to_wav import pcm_to_wav
    wav_bytes = pcm_to_wav(pcm_data, sample_rate=24000)
"""

import struct
import io


def pcm_to_wav(
    pcm_data: bytes,
    sample_rate: int = 24000,
    channels: int = 1,
    sample_width: int = 2
) -> bytes:
    """Convert raw PCM audio data to WAV format.
    
    Args:
        pcm_data: Raw PCM audio bytes
        sample_rate: Samples per second (default 24000 for gpt-realtime-mini)
        channels: Number of audio channels (default 1 for mono)
        sample_width: Bytes per sample (default 2 for 16-bit)
    
    Returns:
        WAV-formatted audio bytes
    """
    wav_buffer = io.BytesIO()
    
    # RIFF header
    wav_buffer.write(b'RIFF')
    wav_buffer.write(struct.pack('<I', 36 + len(pcm_data)))  # File size - 8
    wav_buffer.write(b'WAVE')
    
    # fmt subchunk
    wav_buffer.write(b'fmt ')
    wav_buffer.write(struct.pack('<I', 16))                    # Subchunk size
    wav_buffer.write(struct.pack('<H', 1))                     # Audio format (1 = PCM)
    wav_buffer.write(struct.pack('<H', channels))              # Number of channels
    wav_buffer.write(struct.pack('<I', sample_rate))           # Sample rate
    wav_buffer.write(struct.pack('<I', sample_rate * channels * sample_width))  # Byte rate
    wav_buffer.write(struct.pack('<H', channels * sample_width))  # Block align
    wav_buffer.write(struct.pack('<H', sample_width * 8))      # Bits per sample
    
    # data subchunk
    wav_buffer.write(b'data')
    wav_buffer.write(struct.pack('<I', len(pcm_data)))
    wav_buffer.write(pcm_data)
    
    return wav_buffer.getvalue()


def calculate_duration(pcm_data: bytes, sample_rate: int = 24000, sample_width: int = 2) -> int:
    """Calculate audio duration in seconds from PCM data length."""
    return len(pcm_data) // (sample_rate * sample_width)


if __name__ == "__main__":
    # Example usage
    import sys
    if len(sys.argv) > 1:
        with open(sys.argv[1], 'rb') as f:
            pcm_data = f.read()
        wav_data = pcm_to_wav(pcm_data)
        output_path = sys.argv[1].replace('.pcm', '.wav')
        with open(output_path, 'wb') as f:
            f.write(wav_data)
        print(f"Converted to {output_path} ({calculate_duration(pcm_data)}s)")
```

